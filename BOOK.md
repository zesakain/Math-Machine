# Math-Machine — Naskah matematika monolitik

*Naskah dalam pengembangan. Lima domain matematika; komputasi ditunda.*

[Kurikulum](CURRICULUM.md) · [Register referensi](REFERENCES.md)

Urutan: Basic Math → Precalculus → Calculus I → Linear Algebra → Calculus II. Bagian yang belum ditulis diberi status yang eksplisit.

## Basic Math

[Peta domain](books/basic-math/README.md)

### Bab 0.1 — Dari menghitung hingga bilangan bulat

*Jilid I: Basic Mathematics & Elementary Algebra. Landasan sebelum aljabar simbolis.*

#### Mengapa buku ini dimulai dari bilangan?

Kita akan mempelajari matematika sebelum berbicara tentang compiler, grafis, atau bahasa pemrograman. Karena tujuan akhirnya adalah engineering, mungkin kamu bertanya: mengapa harus kembali membahas angka 0, 1, 2, dan −1? Bukankah semua orang sudah mengenalnya?

Mengetahui cara membaca angka tidak sama dengan memahami objek yang diwakili angka. Memahami objek itu pun berbeda dari memahami aturan operasi yang berlaku di antaranya. Saat mempelajari compiler, kita akan membutuhkan ketelitian tentang bilangan, representasi, batas, dan makna operasi. Saat mempelajari grafik, kita akan membutuhkan titik asal, satuan, arah, dan hubungan antarposisi. Semua gagasan itu dimulai di sini.

Serge Lang memulai *Basic Mathematics* dengan bilangan bulat dan interpretasinya pada garis bilangan. Ellis dan Burzynski memulai *Elementary Algebra* dengan pengulangan aritmetika, sebelum memperkenalkan sifat bilangan real. Kita menggabungkan gagasan fondasi tersebut dalam urutan belajar yang menekankan intuisi, sejarah istilah, definisi, dan alasan. [R1, Bab 1 §1, hlm. 5–8](REFERENCES.md#r1); [R2, Bab 1 §1.1–1.2, hlm. 7–8](REFERENCES.md#r2).

Bab ini ditulis untuk pembaca yang mungkin sudah dapat menghitung tetapi ingin memahami aritmetika dari awal. Tidak ada kalkulus, tidak ada kode yang perlu dipahami, dan belum ada rumus aljabar yang harus dihafal.

##### Tujuan bagian ini

Setelah menyelesaikannya, kamu mampu:

1. Membeda-bedakan bilangan, simbol bilangan, jumlah, dan pengukuran.
2. Menjelaskan peran nol, bilangan cacah dan bilangan bulat.
3. Menggambar garis bilangan dari definisi titik asal, unit, dan arah.
4. Menafsirkan tanda positif/negatif, lawan suatu bilangan, dan posisi relatif.
5. Menjumlahkan serta mengurangi bilangan bulat dengan alasan.
6. Membedakan posisi, perpindahan, jarak, banyaknya benda, dan tanda yang digunakan untuk menyatakannya.
7. Menjelaskan dengan contoh mengapa suatu operasi menyebabkan kita perlu memperluas kumpulan bilangan.

Belajar dengan kertas. Ketika angka muncul, gambarkan maknanya, terutama tanda minus. Bila contoh tampak terlalu mudah, coba jelaskan dengan kata-katamu sendiri mengapa jawabannya benar. Ini standar berbeda dari menghitung cepat.

#### 1. Bilangan bukan benda yang sedang dihitung

##### 1.1 Pertanyaan dari dunia nyata

Letakkan di atas meja tiga pensil dan ambil tiga batu. Benda-benda itu berbeda dalam bentuk, ukuran, bahan dan kegunaan. Akan tetapi, bila pertanyaannya hanya “berapa banyak?”, kita memberi jawaban yang sama.

Tidak setiap sifat pensil dan batu perlu dibawa ke dalam perhitungan. Kita dapat memisahkan salah satu sifat, yaitu banyaknya.

Inilah yang kita maksud dengan **abstraksi**.

##### Kartu istilah pertama

| Istilah | Pembentukan atau akar kata | Makna yang dipakai dalam bab |
|---|---|---|
| Aritmetika (arithmetic) | Berasal dari bahasa Yunani arithmos, bilangan, melalui istilah tentang seni menghitung | Kajian cara beroperasi dengan bilangan dasar |
| Bilangan (number) | Keluarga kata Latin numerus melalui bahasa Prancis dan Inggris | Objek matematika yang dapat merepresentasikan jumlah, ukuran, atau hubungan |
| Abstraksi (abstraction) | Berakar pada Latin abstrahere, menarik atau memisahkan | Memilih sifat yang relevan dan tidak membawa semua detail benda |
| Lambang bilangan (numeral) | Keluarga kata numerus, terkait bilangan | Bentuk tulisan atau simbol yang menyatakan sebuah bilangan |
| Kuantitas (quantity) | Berhubungan dengan Latin quantus, berapa banyak | Besaran yang hendak dinyatakan atau diukur |

Etimologi membantu kita mengingat alasan suatu kata cocok, tetapi definisi teknis menentukan maknanya. Kita tidak membuktikan suatu sifat bilangan berdasarkan arti bahasa Latin atau Yunani.

Misalnya bilangan 3 dapat ditulis “3”, “tiga”, atau “III”. Bentuk tulisan berubah; banyaknya benda yang diwakili tidak berubah. Angka 3 juga tidak terbuat dari kayu seperti pensil. Ia merupakan abstraksi.

Jika ada dua wadah kosong, keduanya mempunyai nol objek di dalamnya. Kesamaan jumlah tidak membuat wadah itu benda yang sama. Kita hanya menyatakan satu kesamaan dalam aspek tertentu.

##### 1.2 Menghitung berarti menyocokkan

Bayangkan satu baris berisi lima kartu. Hitunglah satu per satu:

- kartu pertama: satu;
- kartu kedua: dua;
- kartu ketiga: tiga;
- kartu keempat: empat;
- kartu kelima: lima.

Kita memasangkan setiap kartu dengan satu label hitung secara berurutan. Dengan syarat setiap kartu dihitung tepat sekali, bilangan terakhir menunjukkan banyaknya kartu.

Jika kamu tanpa sengaja menghitung satu kartu dua kali, hasil hitung tidak lagi mewakili banyaknya kartu. Jika satu kartu terlewat, hasilnya juga salah. Kesalahan tersebut bukan karena bilangan lima tidak berfungsi. Kesalahannya adalah prosedur menghitung dan observasi benda.

**Korespondensi (correspondence)** adalah hubungan pencocokan; kata ini terbentuk dari gagasan *correspond*, saling bersesuaian. Kelak kita akan memformalkan satu-ke-satu dalam teori fungsi. Di sini intuisi yang dibutuhkan sederhana: jangan menghitung dua kartu dengan satu label, dan jangan memakai dua label untuk kartu yang sama.

##### 1.3 Bilangan urutan dan bilangan jumlah

“Ini kartu kelima” menjawab pertanyaan tentang posisi dalam urutan. “Ada lima kartu” menjawab pertanyaan tentang banyaknya.

Keduanya menggunakan kata lima, tetapi pertanyaannya berbeda. Kamu bisa memindahkan kartu kelima ke posisi pertama tanpa mengubah jumlah kartu.

- **Kardinal (cardinal):** kata yang berhubungan dengan Latin cardinalis, sesuatu yang menjadi pokok. Dalam konteks menghitung, bilangan kardinal menunjukkan banyaknya anggota kumpulan.
- **Ordinal:** dari Latin ordinalis yang berhubungan dengan ordo, urutan. Bilangan ordinal menunjukkan posisi dalam suatu urutan.

Perbedaan ini penting untuk programmer: elemen pada indeks 0 mungkin merupakan elemen pertama, tetapi jumlah elemen bukan 0. Nanti kita akan membahas konvensi indeks dan batas array dalam jilid C.

**Pemeriksaan konsep.** Dalam serangkaian enam lampu, lampu ketiga padam. Cardinal untuk banyak lampu masih enam; ordinal yang menyatakan posisi lampu padam ialah ketiga. Jika ingin menghitung lampu yang memang menyala, kita harus mengubah kumpulan benda yang dihitung.

*Landasan konsep:* [R1, Bab 1 §1, hlm. 5–6](REFERENCES.md#r1). Analogi kartu dan konteks indeks adalah pengembangan baru untuk buku ini.

#### 2. Nol dan penamaan kumpulan bilangan

##### 2.1 Mengapa kita memerlukan nol?

Jika kita hanya mengenal 1, 2, 3, dan seterusnya, kita tidak bisa memberikan nilai hitung pada sebuah kotak dengan isi kosong. Kita membutuhkan bilangan nol.

Nol bukan berarti “tidak ada bilangan”. Nol adalah sebuah bilangan yang dapat merepresentasikan jumlah kosong, suatu posisi awal, atau tidak adanya perubahan, tergantung konteks.

**Nol (zero).** Riwayat kata Eropa menuju *zero* terkait istilah Arab ṣifr yang mengandung arti kosong. Lambang dan sistem penamaan nol mempunyai sejarah panjang yang tidak akan disederhanakan menjadi satu cerita penemu. Baca [MacTutor: Sejarah notasi bilangan](https://mathshistory.st-andrews.ac.uk/HistTopics/Arabic_numerals/) untuk konteks sejarah. Sebagai objek matematika, nol memiliki sifat khusus yang akan kita nyatakan di bawah.

Perhatikan tiga kalimat:

- Ada nol paket di meja.
- Titik asal koordinat berada pada posisi nol.
- Perubahan posisi selama interval tertentu adalah nol.

Kalimat pertama menyatakan banyaknya objek. Kalimat kedua menetapkan titik referensi. Kalimat ketiga menyatakan bahwa perpindahan bersih tidak ada. Sebuah karakter dapat berjalan pergi dan kembali pada posisi awal; perpindahan bersih nol, walaupun jarak total yang ditempuh tidak nol.

Jadi jangan langsung menyamakan semua konteks nol dengan “tidak terjadi apa-apa”.

##### 2.2 Bilangan cacah dan bilangan asli

Untuk menghitung benda utuh, kita gunakan kumpulan:

```math
0,1,2,3,4,\ldots
```

Tanda tiga titik berarti pola dilanjutkan. Tidak menunjukkan ada bilangan terakhir bernama “…”.

**Himpunan (set)** adalah kumpulan objek yang ditentukan dengan jelas. Kita gunakan kurung kurawal untuk menunjukkan anggotanya. Contoh {0,1,2} berisi tiga anggota.

**Bilangan cacah (whole numbers)** adalah 0 dan bilangan bulat positif. Kita menggunakan notasi:

```math
\mathbb W=\{0,1,2,3,\ldots\}.
```

**Bilangan asli (natural numbers).** Kata natural berkaitan dengan Latin naturalis, sesuatu yang sesuai dengan sifat asalnya. Penggunaan matematisnya menunjuk bilangan hitung. Akan tetapi, ada dua konvensi yang sah: sebagian buku memasukkan nol, sebagian tidak.

Ini bukan detail sepele. Kedua referensi utama kita memakai konvensi berbeda:

- Lang, *Basic Mathematics*, Bab 1 §1, hlm. 5, memasukkan 0 bersama bilangan positif ke dalam bilangan asli.
- Ellis–Burzynski, *Elementary Algebra*, §2.3, hlm. 56, menggunakan natural numbers untuk 1,2,3,… dan whole numbers untuk 0,1,2,3,…

Karena kedua buku berbeda dalam penamaan, **Math-Machine menetapkan konvensi eksplisit**. Kita tulis:

```math
\mathbb N_0=\{0,1,2,3,\ldots\},\qquad
\mathbb N_+=\{1,2,3,\ldots\}.
```

Bila hanya menulis bilangan asli N dalam pembahasan lain, kita memberitahukan apakah nol disertakan. Tidak ada perbedaan pada bilangan itu sendiri; yang berbeda hanya nama kumpulannya.

Ini latihan epistemologi pertama. Jika dua buku menggunakan simbol berbeda, jangan terburu-buru mengatakan salah satunya salah. Periksa definisi dan konvensinya.

*Kredit sumber langsung:* [R1, Bab 1 §1, hlm. 5](REFERENCES.md#r1); [R2, §2.3.3, hlm. 56](REFERENCES.md#r2). Notasi N₀/N₊ adalah pilihan editorial untuk menghindari ambiguitas.

##### 2.3 Tidak ada bilangan cacah terbesar

Bayangkan seseorang mengklaim bilangan cacah terbesar adalah 1.000.000. Tambahkan satu: 1.000.001 masih merupakan bilangan cacah dan lebih besar. Maka klaimnya salah.

Jika seseorang memilih bilangan yang jauh lebih besar, jawaban kita sama: berapa pun n yang diajukan, n+1 masih termasuk bilangan cacah dan lebih besar.

Ini bukan argumen bahwa sebuah komputer memiliki memori tanpa batas. Kita sedang membicarakan objek matematika, bukan jumlah nilai yang dapat direpresentasikan dengan jumlah bit tertentu.

Istilah **tak berhingga (infinite)** berkaitan dengan Latin infinitus, tanpa batas yang selesai. Di sini kita hanya memerlukan gagasan tidak ada elemen terakhir. Kita belum membahas definisi formal tak hingga, kardinalitas, atau limit.

#### 3. Garis bilangan: ruang untuk angka

##### 3.1 Membangun garis perlahan

Kita tidak membutuhkan grafik komputer. Ambillah penggaris atau kertas.

1. Gambarkan garis mendatar.
2. Pilih satu titik pada garis, beri label 0.
3. Tentukan panjang tertentu untuk menjadi satu unit. Misalnya satu sentimeter pada kertas mewakili satu unit dalam model.
4. Dari 0, beri tanda sejauh satu unit ke kanan: 1. Tandai lagi sejauh satu unit: 2, dan seterusnya.
5. Jangan mengubah panjang unit di tengah gambar.

```text
    0       1       2       3       4
    |-------|-------|-------|-------|---->
```

Arah ke kanan dipilih sebagai arah positif. Ini konvensi. Dalam suatu sistem vertikal, kita mungkin memilih atas sebagai positif. Yang penting adalah menyatakannya dan menjaga konsistensinya.

##### 3.2 Kartu istilah geometri

**Garis bilangan (number line).** Gabungan kata number dan line. Ia merupakan representasi koordinat bilangan pada sebuah garis. Gambar garis di layar hanyalah ilustrasi untuk objek matematis yang ideal.

**Asal, atau origin.** Berakar pada Latin origo, sumber atau titik mula. Origin adalah titik yang ditetapkan sebagai referensi nol.

**Unit.** Berhubungan dengan Latin unus, satu. Unit merupakan ukuran yang digunakan berulang untuk memberikan arti pada besaran. Dua langkah pada penggaris dengan besar langkah berbeda tidak berarti jarak fisiknya sama.

**Koordinat (coordinate).** Dari unsur co- dan keluarga kata order, berkaitan dengan penempatan dalam suatu tatanan bersama. Di sini koordinat memberi posisi terhadap origin dalam unit dan arah yang dipilih.

**Orientasi (orientation).** Keluarga kata orient yang secara historis terkait arah matahari terbit. Kita memakainya untuk penetapan arah. Ini pengantar sederhana; definisi transformasi orientasi ruang akan dikembangkan lebih lanjut di linear algebra.

Jika origin atau unit berubah, angka koordinat suatu titik fisik dapat ikut berubah. Titiknya sendiri tidak harus bergerak. Inilah awal gagasan perbedaan antara objek fisik dan representasi koordinat.

*Kredit sumber langsung:* [R1, Bab 1 §1, hlm. 5–7](REFERENCES.md#r1); [R2, §2.3.2, hlm. 55–56](REFERENCES.md#r2).

##### 3.3 Mengapa angka negatif muncul?

Bayangkan karakter berdiri di titik nol dan hanya boleh bergerak pada satu jalan lurus. Kita ingin membedakan dua posisi berjarak tiga unit dari origin: satu di kanan, satu di kiri.

Jika kita memberi keduanya label 3 saja, informasi arah hilang. Kita dapat menyatakan posisi kiri dengan tanda minus.

```text
         -4     -3     -2     -1      0      1      2      3      4
    <-----|------|------|------|------|------|------|------|------|---->
                                      O
```

Bilangan -3 bukan “jumlah negatif tiga benda”. Ia dapat berarti posisi tiga unit ke arah yang dipilih negatif, perubahan kuantitas sebesar penurunan tiga, ataupun suatu nilai di bawah titik referensi. Makna fisik bergantung pada model yang didefinisikan.

**Bilangan bulat (integer)** berasal dari Latin integer, utuh atau tidak terbagi. Kumpulan bilangan bulat mencakup bilangan bulat negatif, nol, dan bilangan bulat positif:

```math
\mathbb Z=\{\ldots,-3,-2,-1,0,1,2,3,\ldots\}.
```

Notasi Z secara historis berhubungan dengan kata Jerman Zahl/Zahlen, angka atau bilangan. Kita memakai notasi tersebut sebagai kesepakatan modern.

Dengan perluasan ini, pengurangan 2−5 tidak lagi memaksa kita keluar dari kumpulan bilangan bulat. Hasilnya adalah −3. Sebelumnya, hasil tersebut tidak dapat direpresentasikan sebagai bilangan cacah.

**Catatan sejarah dan etimologi.** Label *negative* berhubungan dengan negare, menyangkal atau meniadakan. Dalam matematika, negatif mempunyai definisi urutan yang tepat: bilangan negatif lebih kecil dari nol. Tanda minus di depan suatu ekspresi tidak selalu berarti hasilnya negatif; kita akan melihat hal ini segera.

##### 3.4 Apa yang berarti lebih besar?

Dalam representasi garis bilangan dengan arah kanan positif, suatu bilangan yang terletak lebih ke kanan lebih besar daripada bilangan yang terletak lebih ke kiri.

Tanda “>” dibaca lebih besar daripada; tanda “<” dibaca lebih kecil daripada.

```math
4>2,\qquad -1>-4,\qquad -6<0.
```

Kesalahan umum: “−8 lebih besar dari −3 karena delapan lebih besar dari tiga”. Ini mencampur besar jarak dengan urutan posisi. −8 berada lebih jauh dari nol ke kiri, sehingga nilai −8 lebih kecil daripada −3.

Ketika kita tidak memedulikan arah dan hanya ingin mengetahui jarak bilangan dari nol, kita memakai nilai mutlak. Contoh: jarak −8 dari nol adalah 8 dan jarak +8 dari nol adalah 8. Nilai mutlak akan didefinisikan lebih formal di Bab 2; sementara ini sebutlah sebagai jarak terhadap origin.

Nol berada di antara semua bilangan bulat positif dan negatif. Nol sendiri bukan positif atau negatif.

##### 3.5 Posisi, perpindahan, dan jarak bukan konsep yang sama

Misalkan karakter bergerak dari posisi −4 ke posisi +2 pada garis.

- Posisi awal: −4.
- Posisi akhir: +2.
- Perpindahan: perubahan posisi dari awal ke akhir. Karena bergerak 6 unit ke kanan, perpindahannya +6.
- Jarak tempuh: 6 unit jika gerakannya langsung tanpa berbalik.

Jika karakter bergerak dari −4 ke 0, lalu kembali ke −4, perpindahan bersihnya nol, tetapi jarak tempuhnya 8 unit. Empat unit pergi dan empat unit kembali.

Perhatikan tanda positif dan negatif menyatakan arah perpindahan pada model satu dimensi. Jarak sebagai magnitudo tidak negatif.

**Perpindahan (displacement).** Bentuk kata yang menunjuk perubahan tempat. **Jarak (distance)** berkaitan dengan pemisahan dua posisi. Dalam fisika dan geometri keduanya memiliki definisi dan cara ukur berbeda; kita akan mendalaminya pada kalkulus dan linear algebra.

Kesalahan menggabungkan posisi dan perpindahan adalah salah satu sumber masalah pemodelan gerak. Jika origin berada di lokasi berbeda dari yang kamu perkirakan, koordinat berubah meskipun posisi relatif antarobjek tetap.

#### 4. Penjumlahan: bergerak pada garis bilangan

##### 4.1 Istilah dan arti pertama

**Penjumlahan (addition)** berasal dari keluarga Latin addere, menambahkan. Dalam konteks hitung, penjumlahan dapat menggabungkan banyaknya dua kelompok benda tanpa tumpang tindih. Pada garis bilangan, penjumlahan bilangan bulat dapat diinterpretasikan sebagai perpindahan yang digabungkan.

**Suku yang dijumlahkan (addend)** merupakan penamaan untuk bilangan yang menjadi masukan penjumlahan. **Jumlah (sum)** adalah nilai yang dihasilkan. Sum terkait Latin summa yang berkaitan dengan total.

Pertama, hitung 4+3 sebagai langkah:

1. Mulai di posisi 4.
2. Karena yang ditambahkan +3, bergerak tiga unit ke kanan.
3. Unit pertama tiba di 5, unit kedua 6, unit ketiga 7.

Hasil 4+3=7.

Jika kita melakukan 4+0, tidak ada perpindahan. Posisi akhir tetap 4.

Maka nol berfungsi sebagai unsur yang tidak mengubah nilai dalam penjumlahan. Nama formal unsur identitas akan dijelaskan di Bab 1.2.

##### 4.2 Menambahkan bilangan negatif

Sekarang hitung 4+(−6).

1. Mulai di posisi 4.
2. Tanda negatif pada −6 berarti bergerak enam unit ke kiri dalam model.
3. Urutan posisi: 3, 2, 1, 0, −1, −2.
4. Tiba di −2.

```math
4+(-6)=-2.
```

Karena melintasi nol, hasil menjadi negatif. Kita tidak mengubah aturan penjumlahan hanya karena hasilnya berada di kiri origin.

Contoh kedua: −3+8. Mulai di −3, bergerak 8 unit ke kanan. Setelah 3 langkah tiba di 0, sisa 5 langkah menuju +5. Maka −3+8=5.

Contoh ketiga: −4+(−7). Mulai di −4, bergerak tujuh unit lagi ke kiri, sampai di −11.

*Kredit konsep:* [R1, Bab 1 §1, hlm. 6–8](REFERENCES.md#r1); [R2, Bab 3 §3.4, tercantum sebagai pembahasan addition of signed numbers dalam daftar isi](REFERENCES.md#r2). Penjelasan kasus di atas merupakan contoh baru, bukan latihan yang disalin dari sumber.

##### 4.3 Lawan atau invers aditif

Dari titik 0, +5 adalah lima unit ke kanan; −5 lima unit ke kiri. Gerakan +5 dilanjutkan −5 mengembalikan kita ke posisi semula. Ekspresinya:

```math
5+(-5)=0.
```

Untuk bilangan bulat a, kita menggunakan −a sebagai lawan aditif a. Definisi kerja:

```math
a+(-a)=0.
```

Istilah **invers aditif (additive inverse)** akan menjadi sangat penting dalam aljabar. Inverse berhubungan dengan Latin invertere, membalikkan; additive berkaitan dengan penambahan. Jadi invers aditif adalah kuantitas yang mengembalikan hasil penjumlahan ke nol.

Pikirkan −a bukan sebagai label “bilangan negatif a”, melainkan lawan dari a. Jika a=-5, lawannya +5. Notasi tambahan belum diperlukan; gambar garis sudah cukup.

Perhatikan −(−4): pertama simbol di dalam kurung menyatakan posisi −4. Tanda minus di luar meminta lawan dari bilangan itu. Lawan −4 adalah +4.

```math
-(-4)=4.
```

Argumen lebih umum tentang keunikan invers dan lawan dari lawan akan dibuktikan di Bab 1.2. Di sini kita telah membangun intuisi yang digunakan dalam bukti tersebut.

*Kredit langsung:* [R1, Bab 1 §1, hlm. 7–8](REFERENCES.md#r1). Lang secara khusus membedakan “minus a” dari asumsi bahwa −a selalu merupakan bilangan negatif.

##### 4.4 Menyusun langkah lebih dari dua

Misalkan posisi awal −2, perpindahan +5, kemudian −3.

- Mulai −2.
- Tambahkan 5: hasil +3.
- Tambahkan −3: hasil 0.

```math
(-2+5)+(-3)=3-3=0.
```

Jika kita jumlahkan perpindahan dahulu, 5+(−3)=2, lalu tambahkan 2 terhadap posisi awal −2; hasilnya juga nol.

Kita melihat sesuatu yang kelak dinamai asosiativitas penjumlahan. Belum diperlukan definisi formal di sini. Perhatikan bahwa kita hanya mengubah kelompok perhitungan, bukan cerita tentang berapa kali gerakan benar-benar terjadi atau jarak total yang ditempuh.

Dua perubahan posisi yang menghasilkan perpindahan bersih 2 unit tidak harus memiliki jarak tempuh total 2 unit, karena sebagian gerakan mungkin saling meniadakan. Jangan kehilangan informasi yang sebenarnya ingin diukur.

#### 5. Pengurangan: perubahan dan lawan

##### 5.1 Definisi kerja

**Pengurangan (subtraction)** berkaitan dengan Latin subtrahere, menarik atau mengambil. Sebagai konsep hitung awal, mengurangi tiga benda dari tujuh benda menyisakan empat. Pada bilangan bulat, kita memperluas pengurangan dengan mengartikan a−b sebagai a+(−b).

```math
a-b=a+(-b).
```

Misalnya 7−3 = 7+(−3)=4.

Manfaat definisi ini terlihat ketika b negatif. Apa arti 7−(−3)? Kita menambahkan lawan dari −3, yaitu +3.

```math
7-(-3)=7+3=10.
```

Jangan menghafal “dua minus jadi plus” tanpa mengerti struktur. Minus yang pertama dalam 7−(−3) merupakan operasi pengurangan. Minus yang kedua ada pada bilangan yang dikurangkan. Yang kita lakukan adalah menambahkan invers aditif dari bilangan −3.

##### 5.2 Dua tanda minus yang berbeda peran

Bandingkan:

- −5−2: mulai dari −5 dan tambahkan −2; hasil −7.
- −5−(−2): mulai dari −5 dan tambahkan +2; hasil −3.

Kedua bentuk memiliki simbol minus lebih dari satu. Namun “ada dua atau tiga minus” bukan alasan untuk menggabungkannya menjadi tanda tertentu. Lihat struktur ekspresi: bilangan awal mana, operasi pengurangan mana, dan bilangan yang dikurangi apa.

##### 5.3 Selisih sebagai perubahan posisi

Jika karakter mulai dari posisi −6 dan berakhir di −1, perubahan posisi adalah akhir dikurangi awal:

```math
(-1)-(-6)=-1+6=5.
```

Hasil positif, berarti perpindahan bersih lima unit ke arah kanan.

Jika karakter mulai dari −1 dan berakhir di −6:

```math
(-6)-(-1)=-6+1=-5.
```

Hasil negatif, berarti perpindahan bersih lima unit ke arah kiri.

Perhatikan kedua arah memberikan besar perpindahan yang sama, tetapi tandanya berlawanan. Karena itu pengurangan umumnya tidak dapat dibalik urutannya tanpa mengubah hasil.

##### 5.4 Diagram berarah dengan satuan

Bayangkan kamera bergerak pada satu rel yang menggunakan sentimeter. Posisi awal 30 cm relatif origin. Posisi akhir −10 cm.

Perubahan posisi:

```math
-10\ \text{cm}-30\ \text{cm}=-40\ \text{cm}.
```

Angka negatif menyatakan arah yang dipilih; satuan tetap sentimeter. Pada pergerakan langsung, jarak tempuh adalah 40 cm.

Jika ingin menyatakan delta posisi dalam meter, 40 cm = 0,4 m. Jadi perpindahan −0,4 m. Tanda tetap. Kita mengganti satuan, bukan arah gerakan.

**Delta (Δ).** Huruf Yunani delta, sering dipakai dalam notasi matematika untuk menyatakan perubahan nilai. Tidak setiap delta dalam matematika mempunyai arti yang sama; bila kita memperkenalkan Δp untuk perubahan posisi p, definisikan terlebih dahulu Δp = p_akhir − p_awal.

Penggunaan simbol delta ini merupakan jembatan yang akan muncul lagi dalam kalkulus.

#### 6. Mengenali pola tanpa mengklaim terlalu banyak

Kita telah melihat:

- 4+3 dan 3+4 bernilai sama.
- 2+(−5) dan −5+2 bernilai sama.
- (2+5)+(−1) dan 2+(5−1) bernilai sama.

Contoh-contoh ini membuat kita menduga bahwa urutan dan pengelompokan penjumlahan dapat diubah. Nanti hukum komutatif dan asosiatif akan menyatakan sifat itu secara formal.

Tetapi jika kita mencoba:

```math
7-2\quad\text{dan}\quad 2-7,
```

hasilnya berbeda: 5 dan −5. Kita menemukan contoh yang membantah dugaan bahwa pengurangan dapat ditukar secara umum.

**Contoh penyangkal (counterexample).** Gabungan counter-, melawan, dan example, contoh. Jika seseorang mengklaim sebuah sifat berlaku untuk semua anggota suatu himpunan, cukup ditemukan satu anggota yang sah dan tidak memenuhi klaim itu untuk menolaknya.

Ini tidak berarti setiap contoh dapat membuktikan hukum untuk seluruh bilangan. Lang menggunakan aturan operasi dasar secara eksplisit lalu menurunkan konsekuensinya; kita akan mengikuti struktur epistemologis itu. [R1, Bab 1 §2, hlm. 8–11](REFERENCES.md#r1).

#### 7. Penerapan kecil: hitung state secara konsisten

Ada sebuah sistem sederhana: jumlah item tersedia awalnya 6. Ketika aksi pemain dilakukan, sistem menambah 4 item, kemudian mengonsumsi 7.

```math
6+4-7=10-7=3.
```

Dalam model inventory, n negatif biasanya tidak sah sebagai jumlah item yang tersedia. Jika perangkat lunak mencoba mengonsumsi 8 item lagi, penghitungan matematika 3−8=−5 memang sah di bilangan bulat, tetapi keadaan sistem “−5 item tersedia” melanggar aturan domain inventory yang kita tetapkan. Ada beberapa pilihan desain: menolak aksi, meminta input perbaikan, atau memperkenalkan konsep hutang terpisah. Itu keputusan model, bukan aturan penjumlahan.

Sekarang bandingkan dengan posisi karakter. Posisi −5 dapat sah jika origin telah ditentukan dan karakter berada di kiri.

Dengan demikian:

| Variabel model | Nilai −5 masuk akal? | Alasan |
|---|---|---|
| Jumlah item utuh tersedia | Tidak, dalam model ini | Domain jumlah tersedia tidak negatif |
| Posisi pada garis dari origin | Ya | Tanda menyatakan arah relatif |
| Perpindahan bersih | Ya | Perpindahan dapat ke arah negatif |
| Jarak tempuh | Tidak | Ukuran panjang lintasan tidak negatif |

Satu representasi bilangan dapat memiliki makna yang berbeda. Engineer harus mendefinisikan aturan penggunaan data, bukan sekadar tipe datanya.

#### 8. Latihan

##### A. Bilangan, representasi, konvensi

1. Sebutkan tiga representasi berbeda dari bilangan 5.
2. Apakah sebuah kotak kosong membuktikan bahwa nol tidak ada sebagai bilangan? Jelaskan.
3. Dalam daftar tujuh kartu, kartu kedua rusak. Tentukan kardinal kumpulan kartu dan ordinal kartu rusak.
4. Tuliskan enam anggota pertama N₀ dan N₊. Jelaskan perbedaannya.
5. Mengapa tidak ada bilangan cacah terbesar?
6. Apakah Lang dan Ellis berbeda tentang nilai nol, atau tentang penamaan kumpulan bilangan asli? Jelaskan.

##### B. Garis bilangan dan tanda

7. Gambar garis bilangan −5 hingga 5; lingkari −3, 0, 2.
8. Pilih tanda <, =, atau > untuk −7 dan −2.
9. Urutkan −9, 4, 0, −1, 5, −4 dari terkecil.
10. Tentukan jarak −6 terhadap origin dan jarak +6 terhadap origin. Apakah koordinatnya sama?
11. Tentukan lawan aditif 11, −8, dan 0.
12. Apa perbedaan perpindahan dan jarak tempuh ketika karakter pergi lalu kembali ke origin?

##### C. Penjumlahan dan pengurangan

13. Hitung 8+(−5) dengan interpretasi langkah.
14. Hitung −7+10.
15. Hitung −5+(−9).
16. Hitung 3−11.
17. Hitung −4−6.
18. Hitung 6−(−2).
19. Hitung −9−(−12).
20. Hitung −(−15).
21. Mulai dari −4, lakukan perpindahan +7, −5, +2: berapa posisi akhir?
22. Apakah a−b=b−a untuk semua bilangan bulat? Gunakan contoh penyangkal baru.

##### D. Aplikasi nyata

23. Posisi awal kamera −12 cm, posisi akhir +8 cm. Tentukan perpindahannya.
24. Kamera bergerak dari origin ke +6 m dan kembali ke origin. Tentukan perpindahan dan jarak tempuh.
25. Suhu −3 derajat naik 8 derajat, lalu turun 4 derajat. Berapa suhu akhir?
26. Inventory mulai 4 item, menerima 3 dan mengeluarkan 5. Berapa jumlah akhir? Lalu jelaskan apa yang terjadi dalam model jika sistem mengeluarkan 3 item tambahan.
27. Tentukan perubahan posisi pada garis dari +9 unit ke −7 unit. Beri interpretasi tanda.
28. Jelaskan dengan kata-katamu sendiri mengapa angka −1 dapat sah sebagai posisi tetapi tidak sebagai jumlah item yang tersedia.

#### 9. Pembahasan latihan

1. 5, lima, V (Romawi).
2. Tidak. Nol adalah bilangan yang menyatakan banyak benda pada kumpulan kosong.
3. Kardinal tujuh; ordinal kedua.
4. N₀: 0,1,2,3,4,5. N₊: 1,2,3,4,5,6; yang pertama memasukkan nol.
5. Berapa pun bilangan cacah n yang dipilih, n+1 juga bilangan cacah dan lebih besar.
6. Konvensi penamaan. Lang memasukkan 0; Ellis membedakan natural dan whole number.
7. Ketiga titik ditempatkan dari kiri ke kanan: −3, 0, 2, pada tanda berjarak unit sama.
8. −7 < −2, karena −7 berada lebih kiri.
9. −9, −4, −1, 0, 4, 5.
10. Jarak masing-masing 6 unit; koordinat berbeda karena berada di sisi origin yang berbeda.
11. −11, +8, 0.
12. Perpindahan bersih nol; jarak tempuh dapat positif karena menghitung panjang perjalanan.
13. Mulai 8, lima langkah ke kiri sampai 3.
14. 3.
15. −14.
16. 3+(−11)=−8.
17. −4+(−6)=−10.
18. 6+2=8.
19. −9+12=3.
20. 15.
21. −4+7−5+2=3−5+2=−2+2=0.
22. Tidak. Misalnya 6−4=2 sedangkan 4−6=−2.
23. 8−(−12)=+20 cm, ke arah positif.
24. Perpindahan 0 m; jarak tempuh 12 m.
25. −3+8−4=1 derajat.
26. 4+3−5=2. Mengeluarkan tiga lagi memberi −1 secara matematika, tetapi melanggar domain jumlah tersedia; aplikasi harus memiliki aturan menangani transaksi itu.
27. −7−9=−16 unit. Berpindah 16 unit ke arah negatif.
28. Posisi memakai tanda untuk membedakan arah terhadap origin, jumlah item utuh yang tersedia tidak dapat kurang dari nol dengan definisi model tersebut.

#### 10. Evaluasi penguasaan

Kerjakan tanpa melihat pembahasan sebelumnya. Jelaskan alasan.

1. Uraikan perbedaan bilangan dan lambang bilangan. Beri contoh yang berbeda dari materi.
2. Apa fungsi nol dalam konteks hitung, posisi, dan perubahan?
3. Jelaskan perbedaan notasi N₀ dan N₊ dan mengapa sumber dapat berbeda tanpa bertentangan.
4. Gambarkan garis bilangan dari −6 ke 6. Tunjukkan mengapa −5 < −2.
5. Hitung −8−(−3)+11, dengan menceritakan arah setiap perpindahan.
6. Dari −12 m seorang objek bergerak 5 m ke kanan, lalu 9 m ke kiri. Hitung posisi akhir, perpindahan bersih, dan jarak tempuh.
7. Tunjukkan alasan mengapa bilangan cacah tidak tertutup terhadap pengurangan dan mengapa sistem bilangan bulat diperlukan.
8. Jelaskan contoh model yang mengizinkan −4 dan model yang tidak mengizinkannya, dan bedakan klaim matematika dengan aturan model.

Target penguasaan: sedikitnya enam jawaban sah, termasuk soal 3, 6 dan 7. Bila keliru pada tanda atau pembedaan jarak/perpindahan, gambar kembali garis bilangannya dan ulang dengan angka baru.

#### 11. Rujukan bagian ini

- **R1 — Serge Lang**, *Basic Mathematics*, Addison-Wesley, 1971, Bab 1 “Numbers”, §1, hlm. 5–8 dan awal §2 hlm. 8–11. Kredit: struktur pembahasan bilangan bulat, nol, origin, garis bilangan, penjumlahan bertanda, lawan aditif, dan peralihan dari aturan ke pembuktian.
- **R2 — Wade Ellis dan Denny Burzynski**, *Elementary Algebra*, Connexions, Rice University, koleksi 2010, §1.1–1.2 hlm. 7–8 dan §2.3.2–2.3.3 hlm. 55–57; juga daftar isi §3.3–3.6 untuk perencanaan materi. Kredit: penekanan pada arithmetic review, terminologi garis bilangan, konvensi klasifikasi natural/whole/integer, dan urutan latihan.
- **H1 — MacTutor**, [Arabic numerals](https://mathshistory.st-andrews.ac.uk/HistTopics/Arabic_numerals/); kredit untuk konteks sejarah notasi bilangan dan asal istilah yang terkait nol. Tidak dipakai untuk menyatakan hukum aritmetika.
- **Catatan editorial:** semua contoh, penjelasan, diagram ASCII, latihan, pembahasan, evaluasi, dan skenario engineering adalah tulis ulang orisinal untuk Math-Machine. Sumber referensi digunakan untuk menetapkan lingkup, definisi, konvensi, dan kedalaman; etimologi leksikal yang riwayat teknisnya belum lengkap dijelaskan secara terbatas, bukan sebagai legenda sejarah yang pasti.

[Lihat register referensi](REFERENCES.md).

#### 12. Ke mana kita melangkah?

Bagian 0.2 membahas perkalian, faktor dan hasil kali, pangkat sebagai perkalian berulang, pembagian bilangan bulat, kelipatan, faktor prima, FPB dan KPK. Bagian 0.3 akan membangun pecahan, desimal, persen, bilangan rasional, dan pengantar bilangan real. Setelah itu kita masuk ke Bab 1, bahasa dan struktur aljabar, dengan semua bahan yang diperlukan telah diperkenalkan secara eksplisit.

### Bab 0.2 — Perkalian, pembagian, faktor dan bilangan prima

*Basic Math: dari penjumlahan berulang menuju struktur bilangan bulat.*

#### 1. Dari benda yang berulang menjadi sebuah operasi

Ada empat rak. Setiap rak berisi enam buku. Ketika semua buku hendak dihitung, kita dapat memulai dengan enam, menambahkan enam lagi, kemudian dua kali lagi. Tetapi apabila rak itu berjumlah seratus, cara tersebut melelahkan. Kita membutuhkan satu operasi yang menyatakan banyak kelompok dengan ukuran sama.

Perhatikan bahwa pertanyaan awalnya bukan “mengapa empat kali enam adalah dua puluh empat?” melainkan “apa yang sedang dihitung oleh operasi kali?”. Aritmetika memiliki makna sebelum memiliki prosedur.

Prasyarat bab ini adalah [Bab 0.1](books/basic-math/ch00-01-numbers.md), terutama bilangan bulat, lawan, penjumlahan dan pengurangan. Kita akan menggunakan huruf untuk mewakili bilangan; jika belum nyaman, selalu ganti huruf tersebut dengan satu angka setelah membaca contoh. Penggunaan huruf yang lebih sistematis akan datang pada Bab 1.1 dan 1.2.

**Sasaran.** Setelah belajar, kamu dapat membangun perkalian dari penjumlahan dan menerangkan hukum operasi, menurunkan aturan tanda, membaca pangkat dengan cakupan yang tepat, membedakan pembagian tepat dan pembagian bersisa, menggunakan keterbagian dalam sebuah bukti, memahami prima dan komposit, menguraikan bilangan ke dalam faktor prima, menentukan FPB/KPK, dan menjelaskan kesetaraan sisa ketika sebuah proses berulang.

Kredit pendekatan: [R1, Bab 1 §3–4, hlm. 14–26 sebelum judul §5](REFERENCES.md#r1) menyusun sifat perkalian dan keterbagian secara deduktif; [R2, §1.2–1.4, hlm. 7–18 sebelum §1.5](REFERENCES.md#r2) menyediakan urutan pengenalan faktor, pangkat, prima dan KPK. Kita memperlambat fase yang di R2 merupakan pengulangan aritmetika, dan membuat model, contoh, dan latihan baru.

##### 1.1 Kamus dasar

| Istilah Indonesia / Inggris | Akar leksikal | Makna teknis |
|---|---|---|
| Perkalian / multiplication | Latin multiplicare, melalui keluarga multiplex (berlipat). | Operasi yang dilambangkan dengan ×, titik tengah · atau penjajaran huruf; menghasilkan hasil kali. |
| Faktor / factor | Latin facere, membuat; factor, pembuat. | Komponen yang dikalikan; dalam keterbagian berarti bilangan positif yang membagi tepat bilangan tertentu. |
| Hasil kali / product | Latin productum, sesuatu yang dihasilkan. | Nilai dari operasi perkalian, bukan jumlah faktor. |
| Pangkat / power | Melalui Prancis lama poer, dari keluarga Latin posse (mampu). | Hasil mengalikan basis dengan dirinya sesuai eksponen bulat positif pada bab ini. |
| Basis / base | Yunani basis melalui Latin, sesuatu yang menjadi tumpuan. | Ekspresi yang diulang sebagai faktor. |
| Eksponen / exponent | Latin exponere, menyatakan atau mengemukakan, dari ponere, menempatkan. | Bilangan pada posisi atas yang menentukan banyak faktor basis, dalam kasus eksponen positif. |

Kredit etimologi: [H6, Merriam-Webster, entri multiply, factor, product, base, exponent](REFERENCES.md#h6). Asal kata membantu mengingat, bukan membuktikan definisi. Istilah pangkat/power di sini diberi makna matematis; riwayat penerjemahan istilah ke bahasa Indonesia tidak diasumsikan.

##### 1.2 Menggambar perkalian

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

#### 2. Mengapa hukum perkalian bekerja?

Pada bilangan bulat kita bekerja dengan sistem sifat aritmetika. Untuk a, b, c bilangan bulat, sifat berikut berlaku. Sifat mana yang boleh kita gunakan tanpa pembuktian pada tahap model ini disebut aturan dasar; pernyataan baru yang diturunkan darinya disebut teorema.

| Nama | Pernyataan | Peran |
|---|---|---|
| Ketertutupan | ab adalah bilangan bulat | Hasil operasi tetap di sistem yang sama. |
| Komutatif | ab = ba | Boleh menukar urutan faktor. |
| Asosiatif | (ab)c = a(bc) | Boleh memindah pengelompokan, tanpa mengubah urutan. |
| Identitas perkalian | 1a = a | Faktor satu tidak mengubah nilai. |
| Distributif | a(b + c) = ab + ac | Operasi kali berkaitan dengan operasi tambah. |

Komutatif berasal dari keluarga Latin commutare (menukar), asosiatif dari associare (menghubungkan), distributif dari distribuere (membagikan); hubungan historis istilah serta pembuktian lengkap dikembangkan di [Bab 1.2](books/basic-math/ch01-02-operation-laws.md). **Identitas** di sini unsur yang tidak mengubah hasil operasi pada anggota mana pun; berbeda dari identitas sebagai persamaan selalu benar. Ketertutupan bukan klaim bahwa setiap persamaan mempunyai solusi bulat.

Contoh: 6 · 17. Kita dapat menulis 17 = 10 + 7. Menggunakan distribusi,

```math
6(10+7)=6\cdot10+6\cdot7=60+42=102.
```

Cara ini bukan perkiraan; kesetaraan dijaga oleh hukum distribusi. Untuk perkalian angka yang lebih besar, pemecahan berdasarkan nilai tempat bekerja dengan prinsip yang sama.

Contoh aljabar sederhana: (4a)(-3b). Asosiatif memungkinkan kita membaca seluruh urutan empat faktor. Komutatif memungkinkan menggeser -3 melewati a. Lalu kumpulkan 4 · (-3) menjadi -12 dan sisakan ab. Jadi hasilnya -12ab. Kita tidak menambah a dengan b, karena yang terhubung adalah faktor. Jika a = 2 dan b = 5, produk asli adalah 8 · (-15) = -120, dan bentuk baru -12 · 2 · 5 juga -120. Pemeriksaan ini menegaskan satu kasus; hukumlah yang menjamin kesetaraan untuk semua a,b.

Distributif kanan dapat diturunkan dari distributif kiri: (b+c)a = a(b+c) = ab+ac = ba+ca. Baris pertama komutativitas, berikutnya distributivitas, terakhir komutativitas pada tiap produk. Menuliskan langkah seperti ini mencegah memakai “pindah ruas” sebagai mantra.

##### 2.1 Mengapa kali nol selalu nol?

Gunakan 0+0=0. Dari distribusi:

```math
a(0+0)=a0+a0.
```

Sisi kiri sama dengan a0, jadi a0 = a0 + a0. Tambahkan lawan dari a0 pada kedua sisi. Menggunakan sifat penjumlahan dari Bab 0.1, didapat 0 = a0. Kita telah **menurunkan** sifat nol dari identitas penjumlahan, distribusi, dan lawan, bukan menghafal daftar contoh. Dengan komutativitas 0a = a0 juga nol.

Catatan: persamaan a0 = 0 tidak mengatakan “a pasti nol”. Ambil a = 900; tetap benar. Arah kesimpulan penting dalam setiap bukti.

##### 2.2 Mengapa dua tanda negatif menghasilkan positif?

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

#### 3. Pangkat: menghitung berapa kali kita mengalikan

Dalam 5 + 5 + 5 ada tiga suku. Dalam 5 · 5 · 5 ada tiga faktor. Kedua pengulangan berbeda: pertama adalah 3 · 5 = 15, kedua 5³ = 125.

**Definisi.** Bila a bulat dan n bulat positif, aⁿ didefinisikan sebagai hasil kali n buah faktor a. n = 1 memberi a; eksponen 2 disebut kuadrat (square), eksponen 3 kubik (cube). Mengapa nama geometris? Persegi dengan sisi a positif memiliki a² unit persegi sebagai luas, kubus bersisi a memiliki a³ unit kubik sebagai volume apabila a diukur dalam satuan panjang. Persegi dan kubus bukan pangkat itu sendiri; model geometris memotivasi nama. Etimologi: square berakar pada Latin quadrare (membuat persegi), melalui Prancis; cube dari Latin cubus, yang berasal dari Yunani kybos (dadu/kubus). Lihat H6. Konsep luas dan volume akan diperinci dalam geometri 6.2/9.1.

##### 3.1 Basis menentukan batas operasi

Bandingkan:

- (-4)² = (-4)(-4) = 16.
- -4² = -(4²) = -16. Basis pangkatnya hanya 4; minus di luar pangkat.
- (3a)² = (3a)(3a) = 3 · 3 · a · a = 9a².
- 3a² = 3 · a · a, koefisien 3 tidak terulang.

Pangkat melekat pada ekspresi yang menjadi basis. Tanda kurung menjadikan seluruh isi sebagai satu basis. Jangan mengubah 3a² menjadi (3a)² tanpa alasan. Contoh penyangkal: untuk a = 2, bentuk kiri 12 dan bentuk kanan 36. Kedua ekspresi kebetulan sama ketika a = 0, tetapi tidak menjadi identitas.

Untuk menyingkat hasil kali 4 · 4 · 7 · 7 · 7 · x · x, tulis 4² · 7³ · x². Sebaliknya, ketika ingin mengembangkan (2x)³ tanpa pangkat, tulis (2x)(2x)(2x). Mengembangkan di sini berarti menampilkan setiap faktor agar cakupan terbaca, bukan menjumlahkan suku.

##### 3.2 Tiga hukum dari definisi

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

##### 3.3 Dari kuadrat ke pangkat tiga dan empat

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

##### 3.4 Perubahan yang berulang

Bayangkan ada 7 kartu di meja, dan setiap ronde mekanisme menggandakan jumlah kartu menjadi tiga kali semula. Pada ronde awal (belum ada perubahan), 7. Ronde 1: 7 · 3 = 21. Ronde 2: 7 · 3 · 3 = 63. Ronde 3: 189. Untuk n ronde positif, N = 7 · 3ⁿ. Ini **model**: asumsi pengali tepat tiga tiap ronde. Dunia nyata tidak otomatis mematuhi asumsi itu. Jangan mengganti n ronde dengan n kali penambahan 3. Pada ronde 4, jumlah 567, bukan 7 + 12. Untuk n=0, kita tahu N=7 dari keadaan awal, belum perlu hukum pangkat nol.

Kredit §3: R1 §3 hlm. 18–22 sampai sebelum §4 (ketiga hukum, identitas tingkat dua, perkalian tiga ekspresi, latihan ekspansi kubik/tingkat empat, pertumbuhan berulang); R2 §1.2 hlm. 8–10 dan §2.5 hlm. 71–79 (cakupan basis, mengembangkan produk, kontra-contoh dan urutan operasi). Semua derivasi dan angka latihan merupakan pengembangan orisinal.

#### 4. Pembagian bukan sekadar tanda ÷

Sebuah toko memiliki 35 kelereng yang ingin dimasukkan ke kantong dengan masing-masing 7. Berapa kantong penuh? Lima, karena 7 · 5 = 35. Jika sudah diketahui ada lima kantong berisi sama, pembagian 35 ÷ 5 = 7 menjawab pertanyaan ukuran setiap kantong. Cerita berbeda, tapi relasi perkalian yang sama.

##### 4.1 Pembagian tepat dan batas di bilangan bulat

**Definisi:** jika b ≠ 0 dan ada c sehingga bc = a, c disebut hasil bagi a oleh b. Dalam sistem bilangan bulat, hasil bagi tepat ada hanya bila c bulat. Kita menulis a ÷ b = c.

| Istilah | Akar leksikal | Makna |
|---|---|---|
| Pembagian / division | Latin dividere, memisahkan. | Menemukan faktor yang hilang dari hasil dan faktor yang diketahui. |
| Bilangan yang dibagi / dividend | Latin dividendus, yang harus dibagi, dari dividere. | a dalam a ÷ b. |
| Pembagi / divisor | Keluarga kata divide; sejarah leksikal khusus divisor tidak diverifikasi terpisah. | b, bilangan yang membagi, dengan b bukan nol saat operasi pembagian. |
| Hasil bagi / quotient | Latin quotiens, berapa kali. | c jika bc=a; atau q pada pembagian dengan sisa. |
| Sisa / remainder | Kata Inggris dari remain, tinggal atau tersisa. | Banyak yang belum masuk ke kelompok lengkap; r pada a=bq+r. |

Kredit asal istilah: [H6](REFERENCES.md#h6), entri divide, dividend, divisor, quotient, remainder. Periksa tanda operasi melalui relasi perkalian, bukan dengan mencari posisi tanda minus secara visual.

Untuk -45 ÷ (-9), tanyakan: bilangan c apa yang membuat (-9)c=-45? Jika c=5 maka benar. Jika c=-5 maka hasil +45, salah. Maka quotient positif.

Untuk 54 ÷ (-6), hasil -9, karena (-6)(-9)=54. Untuk 0 ÷ (-8), hasil 0. Jika b nol ada dua kegagalan: apabila a ≠ 0 semua produk 0c selalu nol, sehingga tidak ada c; apabila a = 0 semua c memenuhi, sehingga hasil tidak unik. "Tak terdefinisi" bukan artinya hasil nol, bukan juga “tak hingga”. Operasi harus mempunyai nilai tunggal di domain yang dimaksud.

Apakah 19 ÷ 4 = 4? Tidak, sebab 4 · 4 = 16, bukan 19. Tidak ada solusi bulat untuk 4c = 19. Pada bab 0.3 kita mengizinkan c sebagai bilangan rasional; pembagian akan menjadi operasi pada domain yang lebih luas. Di sini, kita boleh membagi dengan sisa sebagai operasi lain yang berbeda.

Kapan tanda hasil bagi diketahui? Jika keduanya nonnol, tanda sama menghasilkan positif, tanda berbeda menghasilkan negatif: karena c harus memiliki tanda yang ketika dikalikan tanda b menghasilkan tanda a. Ketika a=0, quotient 0 tanpa tanda positif atau negatif. Syarat b bukan nol tetap berlaku.

##### 4.2 Pembagian dengan sisa dan alasan keunikan

Untuk setiap bilangan bulat a dan pembagi bulat positif d ada pasangan bulat q dan r yang unik sehingga

```math
a=dq+r,\qquad 0\le r<d.
```

q adalah hasil bagi bulat, r sisa. Ini teorema pembagian Euclidean. Kata Euclidean merujuk Euclid; relasi pembagi dan sisa menjadi dasar algoritme Euclid. Istilah pembagian Euclidean di sini tidak mengklaim notasi modern ini ditulis persis seperti itu oleh Euclid. Untuk contoh 19 dan 4: 19=4·4+3, q=4, r=3. Mengapa tidak q=3, r=7? Karena 7 masih dapat dibuat satu kelompok 4; sisa yang sah harus lebih kecil dari d.

**Alasan keberadaan.** Pada garis bilangan, tandai semua kelipatan d: …,-2d,-d,0,d,2d,…. Jarak antara kelipatan berurutan tepat d. Karena d positif, semua bilangan bulat terletak di tepat satu interval dari dq sampai sebelum d(q+1). a-dq adalah jarak bilangan bulat dalam interval itu. Ketika a negatif, aturan yang sama tetap ada: -19=4(-5)+1. Perhatikan -19 bukan 4(-4)-3 dalam konvensi sisa nonnegatif, meskipun persamaan terakhir benar. Kita sengaja menetapkan batas sisa agar representasi tunggal. Dasar keberadaan interval ini ialah bahwa kelipatan positif dan negatif berkembang tanpa batas, sifat garis bilangan bulat yang telah dibangun pada Bab 0.1.

**Alasan keunikan.** Andaikan a=dq+r=dq'+r' dengan r dan r' keduanya di antara nol dan d-1. Kurangkan:

```math
d(q-q')=r'-r.
```

Sisi kanan bernilai di antara -d dan d secara ketat. Kelipatan d satu-satunya di interval tersebut adalah nol. Maka r'-r=0; karena d positif, q-q'=0. Jadi pasangan sama. Inilah mengapa kita tidak menetapkan sisa secara sembarang.

Kredit §4: R1 §4 hlm. 24–26 untuk keterbagian pada semua bilangan bulat; R2 §3.6 hlm. 147–152 untuk pembagian tanda, penggantian nilai dan evaluasi ekspresi. Teorema dengan sisa dan penjelasan keunikan adalah perluasan orisinal, dengan dasar sejarah [H7](REFERENCES.md#h7).

##### 4.3 Urutan operasi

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

#### 5. Faktor, kelipatan, dan keterbagian

Perhatikan 42 = 6 · 7. Dari satu persamaan ini kita bisa mengatakan 6 adalah faktor 42; 42 adalah kelipatan 6; 6 membagi 42. Ketiga kalimat memiliki arah hubungan yang perlu dijaga.

**Definisi.** Untuk d bulat positif dan n bulat, d membagi n apabila ada k bulat sehingga n=dk. Notasi: d | n. Jika tidak, tulis d ∤ n. Garis vertikal di tengah bukan tanda pembagian biasa dan bukan nilai mutlak. Pernyataan d | n bernilai benar atau salah, bukan hasil bagi.

Contoh n=-42: 7 | -42 benar karena -42=7(-6). 4 ∤ 42, karena 42=4·10+2. Setiap d positif membagi nol (0=d·0), 1 membagi setiap bilangan bulat, dan setiap n positif membagi dirinya. Ini tidak menyatakan 0 membagi bilangan, sebab pembagi d telah disyaratkan positif. Kelipatan dalam konvensi umum kita boleh negatif dan nol; daftar kelipatan positif digunakan bila masalah memerlukan waktu atau banyak objek positif.

##### 5.1 Daftar faktor yang lengkap

Untuk 48, mulai dari d=1, cari pasangan faktor hingga dua faktor saling mendekat.

| Faktor pertama | Pasangan | Produk |
|---:|---:|---:|
| 1 | 48 | 48 |
| 2 | 24 | 48 |
| 3 | 16 | 48 |
| 4 | 12 | 48 |
| 6 | 8 | 48 |

5 tidak membagi 48; 7 tidak membagi 48. Berhenti sebelum d mencapai 7 karena 7·7=49>48. Bila kedua faktor lebih dari akar kuadrat 48, produk akan lebih dari 48. Maka setiap pasangan mesti memiliki sedikitnya satu faktor tidak melebihi akar kuadratnya. Daftar lengkap ialah 1,2,3,4,6,8,12,16,24,48. Keterbagian diuji dengan hasil bagi dan sisa, bukan dengan menebak pola angka.

##### 5.2 Tiga sifat keterbagian

Jika d | u dan d | v, tulis u=dk, v=dl dengan k,l bulat. Maka u+v=d(k+l) dan u-v=d(k-l); keduanya kelipatan d. Jika d | u dan t bulat, tu=d(tk), sehingga d | tu. Ini alasan mengapa faktor persekutuan dapat bertahan setelah kombinasi penjumlahan dan pengurangan.

Jika d | e dan e | n (d,e positif), maka e=dh dan n=ek, sehingga n=d(hk); dengan demikian d | n. Ini sifat transitif (Latin transire, melintas; hubungan d→e→n, H6). Secara teknis ia adalah akibat perkalian, bukan hukum bahwa setiap relasi pasti transitif.

Kredit §5: R1 §4 hlm. 24–26; R2 §1.2 hlm. 8–10. Keluarga kata divisible berasal dari divide (H6). Istilah kelipatan dibentuk dari lipat; yang dimaksud adalah hasil dari bilangan tersebut dikalikan bilangan bulat.

#### 6. Genap, ganjil, dan bukti tentang kelas sisa

Untuk sebuah bilangan bulat n, sisa pembagian oleh 2 hanya mungkin 0 atau 1. Jika sisa 0, n disebut **genap** (even): n=2k. Jika sisa 1, ia **ganjil** (odd): n=2k+1. Dua kelas ini menutup semua bilangan bulat, termasuk negatif dan nol. Paritas (parity, Latin paritas dari par, sama) adalah keterangan apakah bilangan bulat genap atau ganjil. 0 genap karena 0=2·0; -7 ganjil karena -7=2(-4)+1. Genap atau ganjil tidak menjelaskan tanda.

##### 6.1 Penjumlahan berdasarkan paritas

Misalkan u dan v genap, u=2k dan v=2l. Jumlah u+v=2(k+l), sehingga genap. Jika u genap v ganjil, u+v=2k+2l+1=2(k+l)+1, ganjil. Jika keduanya ganjil, u+v=(2k+1)+(2l+1)=2(k+l+1), genap. Penjumlahan bersifat komutatif sehingga kasus ganjil + genap sama dengan genap + ganjil. Ringkasannya:

| + | Genap | Ganjil |
|---|---|---|
| Genap | Genap | Ganjil |
| Ganjil | Ganjil | Genap |

Produk genap dengan bilangan apa pun genap, karena jika u=2k, maka uv=2(kv). Produk dua ganjil adalah (2k+1)(2l+1)=4kl+2k+2l+1=2(2kl+k+l)+1, jadi ganjil. Tabel perkalian berbeda dari tabel penjumlahan.

##### 6.2 Kuadrat dan kebalikan pernyataan

Jika n genap, n=2k, maka n²=4k²=2(2k²) genap. Jika n ganjil, n²=(2k+1)²=4k²+4k+1=2(2k²+2k)+1 ganjil.

Ini dua implikasi. Apakah kebalikannya juga benar? Misalkan n² genap. Andaikan n ganjil, maka hasil yang baru dibuktikan mengatakan n² ganjil. Ini bertentangan dengan sisa pembagian n² yang unik. Karena setiap n hanya genap atau ganjil, n genap. Dengan alasan serupa n² ganjil mengharuskan n ganjil. Kita boleh mengatakan n genap **jika dan hanya jika** n² genap. Tidak semua teorema boleh dibalik otomatis; keberhasilan di sini bertumpu pada kedua kasus yang lengkap.

Untuk kubik dan pangkat positif lain, jika n genap maka satu faktor 2 sudah cukup membuat produknya genap; jika n ganjil, ulangi fakta produk dua ganjil hingga semua faktor digabung (induksi formal pada Bab 14.1). Karena (-1)²=1, jika eksponen positif m genap, kelompokkan semua -1 berpasangan menghasilkan 1. Bila m ganjil, tinggal satu -1, hasil -1.

Kredit §6.1–6.2: R1 §4 hlm. 22–25, definisi paritas, teorema penjumlahan, kuadrat, konvers, produk dan pangkat. Kita memperluas cakupan dari contoh positif ke semua bilangan bulat memakai teorema pembagian. Paritas: H6.

##### 6.3 Kongruensi modulo sebagai keterbagian selisih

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

**Bukti dengan semua kasus sisa.** Jika 3 membagi n², tunjukkan bahwa 3 membagi n. Ada tepat tiga kemungkinan sisa n modulo 3, yaitu 0,1,2. Mengkuadratkan sisa menghasilkan 0,1,4, dengan sisa modulo 3 masing-masing 0,1,1. Hanya kasus pertama dapat menghasilkan sisa 0. Jadi n≡0 (mod 3), sehingga 3 | n. Kita tidak menguji banyak angka; tiga kasus menutupi semua bilangan, termasuk bilangan negatif. Contoh ini mengembangkan jenis pembuktian yang sama untuk modulus lain, misalnya apakah 4 dapat membagi n² bila n ganjil.

Kredit §6.3: R1 §4, latihan terakhir hlm. 26 sebelum §5 (kongruensi, pelestarian jumlah/produk, bukti dengan sisa). Model siklus, bukti aljabar dan contoh pembatalan ditulis ulang sebagai penurunan orisinal, tidak mengulang soal sumber.

#### 7. Bilangan prima dan komposit: atom dalam perkalian

Setiap bilangan positif mempunyai faktor 1 dan dirinya. Sebagian bilangan tidak dapat diuraikan sebagai produk dua bilangan positif yang keduanya lebih dari 1.

- Bilangan prima (prime number): bulat p>1 yang faktor positifnya hanya 1 dan p.
- Bilangan komposit (composite number): bulat n>1 yang mempunyai faktor positif lain selain 1 dan n.
- 1 bukan prima dan bukan komposit. Nol serta bilangan negatif berada di luar klasifikasi ini.

Etimologi prime dari Latin primus (pertama), composite dari compositus/componere (menyatukan bagian). Kredit [H6](REFERENCES.md#h6). Ini tidak berarti prima harus kecil atau merupakan bilangan yang paling pertama. 97 prima; 9 tidak prima. Ada tepat dua faktor positif pada prima. Contoh n=2 faktornya 1,2; karena setiap genap yang lebih dari 2 dapat ditulis 2k dengan k>1, 2 satu-satunya prima genap.

##### 7.1 Menguji prima dengan alasan berhenti

Apakah 101 prima? Jika komposit, ia memiliki pasangan faktor, dengan salah satu faktor paling kecil tidak lebih dari akar 101 (sedikit lebih besar dari 10 karena 10²=100 dan 11²=121). Faktor itu sendiri memiliki pembagi prima yang tidak lebih besar darinya, karena menguraikan faktor komposit terus menurunkan bilangan positif (lihat bukti keberadaan pada §7.3). Cukup uji prima 2,3,5,7; keempatnya tidak membagi 101 (sisa masing-masing 1,2,1,3). Maka 101 prima.

Apakah 143 prima? 12²=144, jadi batasnya kurang dari 12. Tidak habis oleh 2,3,5,7, tetapi 143=11·13; komposit. Kita tidak perlu memeriksa sampai 142. Alasan penghentian merupakan bagian penting prosedur, bukan hanya efisiensi.

##### 7.2 Dekomposisi prima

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

Untuk 360, 360=2·180=2²·90=2³·45=2³·3·15=2³·3²·5. Diperoleh tiga faktor 2, dua faktor 3 dan satu faktor 5. Pangkat terbesar dari 2 yang membagi 360 adalah 2³=8, karena sisa quotient 45 ganjil. Pangkat terbesar dari 3 adalah 3²=9, karena quotient 40 tak terbagi 3. Untuk 1, tidak ada faktor prima yang perlu dikalikan. Dalam pembukuan dekomposisi, hasil kali tanpa faktor ditetapkan 1, identitas perkalian. Ini bukan faktorisasi prima dua atau lebih faktor; 1 bukan anggota daftar prima.

##### 7.3 Mengapa cara memfaktorkan tidak boleh menghasilkan struktur berbeda?

**Teorema fundamental aritmetika:** setiap bilangan bulat n>1 dapat dinyatakan sebagai hasil kali bilangan prima dan multiset faktor prima itu unik, terlepas dari urutan faktor. Multiset terbentuk dari multi (banyak) dan set (himpunan); di sini berarti kumpulan yang juga mencatat banyak kemunculan; misalnya dua faktor 2 tidak boleh dihitung sebagai satu.

Bagian keberadaan bisa kita pahami sekarang. Jika n prima, daftar terdiri dari n saja. Jika komposit, n=ab dengan 1<a<n dan 1<b<n. Lakukan hal yang sama untuk faktor komposit. Setiap cabang turun ke bilangan positif yang lebih kecil, sehingga tidak dapat berlanjut selamanya. Pada akhirnya semua ujung berupa prima.

Keunikan tidak terbukti oleh contoh 420. Ia secara umum memerlukan **lema Euclid**: prima yang membagi produk dua bilangan bulat pasti membagi sedikitnya satu faktor. Lema (lemma, dari Yunani lēmma, sesuatu yang diambil sebagai premis, H6) adalah hasil pendukung untuk teorema lain. Kita memberi bukti setelah mempelajari FPB di §8.4. Bila p merupakan faktor prima dari dekomposisi pertama n, p membagi produk di dekomposisi kedua, jadi p membagi salah satu faktor prima di sana. Karena faktor itu prima pula, ia harus sama dengan p. Batalkan pasangan faktor p yang tak nol; terus ulangi. Semua faktor harus cocok, karena jika satu sisi habis sementara sisi lain masih mempunyai prima, 1 akan sama dengan produk yang lebih besar dari 1. Itulah keunikan, bersyarat pada lema yang akan dibuktikan.

Kredit §7: R2 §1.3 hlm. 11–14 sebelum §1.4, definisi prima, komposit, teorema fundamental dan pembagian berulang. R2 memakai prosedur kelas untuk komposit; kita menggunakan definisi teorema umum untuk n>1, termasuk prima sebagai produk satu faktor, dan mengecualikan nol. Lihat [H7, Euclid Buku VII, Proposisi 30](REFERENCES.md#h7) untuk lema klasik.

#### 8. FPB dan KPK: dua pertanyaan yang hampir berlawanan

Ada 84 ubin biru dan 126 ubin putih. Kita hendak membuat sebanyak mungkin paket identik berisi kedua warna, tanpa ubin tersisa. Jika dibuat g paket, maka g membagi 84 dan 126. Kita mencari g yang terbesar.

Di sisi lain ada dua lampu, yang pertama menyala setiap 84 detik, kedua setiap 126 detik. Keduanya menyala sekarang. Pada waktu positif t berikutnya keduanya menyala bersama, waktu t harus kelipatan kedua periode. Kali ini kita mencari t positif yang terkecil. Kedua persoalan sama-sama memakai 84 dan 126, tetapi arah relasi keterbagiannya terbalik.

##### 8.1 Definisi

FPB (faktor persekutuan terbesar; greatest common divisor/GCD): untuk dua bilangan bulat positif a,b, cari pembagi positif bersama terbesar. KPK (kelipatan persekutuan terkecil; least common multiple/LCM): cari bilangan bulat positif paling kecil yang merupakan kelipatan a dan b. Kata persekutuan berarti milik bersama; greatest/least menyatakan ekstrem secara urutan; divisor dan multiple berasal dari divide dan multiply (H6). FPB disebut juga greatest common factor (GCF) ketika dipakai untuk faktor.

Perhatikan kata **positif** dalam KPK. Jika nol diperbolehkan sebagai kelipatan umum, nol memenuhi kedua keterbagian dan selalu lebih kecil dari semua kelipatan positif. KPK sengaja melarang nol sebagai kandidat. Kita membatasi kedua input positif pada bab ini; generalisasi dengan nol atau tanda diberikan kelak jika diperlukan.

Keberadaan FPB: 1 membagi kedua input, dan pembagi positif tidak dapat melebihi input positifnya. Daftar kandidat berhingga dan tidak kosong, sehingga ada maksimum. KPK juga ada karena ab adalah kelipatan positif bersama; di antara 1 sampai ab yang memenuhi syarat, ada yang terendah. Kedua definisi memberi hasil unik karena maksimum/minimum pada bilangan terurut adalah unik.

##### 8.2 Cara pertama: daftar kecil

Untuk 18 dan 24:

- Pembagi 18: 1,2,3,6,9,18.
- Pembagi 24: 1,2,3,4,6,8,12,24.
- Pembagi bersama: 1,2,3,6; yang terbesar 6.

Kelipatan positif 18: 18,36,54,72,…; kelipatan positif 24: 24,48,72,… . KPK=72. Untuk memvisualisasikan, bayangkan dua baris tanda pada garis 0–72 pada posisi 18,36,54,72 dan 24,48,72: tumpukan pertama setelah nol terjadi tepat di 72. Daftar ini menjadi metode praktis pada bilangan kecil, tetapi daftar kelipatan tidak efisien jika angka sangat besar. Gagasan yang akan dipakai berikutnya adalah informasi banyaknya setiap faktor prima.

##### 8.3 Mengapa FPB mengambil minimum, KPK maksimum?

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

##### 8.4 Cara kedua: algoritme Euclid dan bukti lema

Algoritme adalah prosedur langkah terhingga untuk menghasilkan jawaban; istilah algorithm berhubungan dengan bentuk Latin nama al-Khwarizmi, lihat [H2](REFERENCES.md#h2). Algoritme ini tidak membutuhkan faktorisasi prima.

Jika a=bq+r, pembagi bersama a dan b juga membagi r=a-bq menurut §5.2. Sebaliknya pembagi bersama b dan r juga membagi a=bq+r. Maka pasangan (a,b) dan (b,r) memiliki **himpunan pembagi bersama yang sama**, sehingga FPB keduanya sama. Ulangi pembagian dengan sisa sampai sisanya nol. Sisa positif menurun ketat setiap langkah, jadi prosedur berhenti. Pembagi positif terakhir adalah FPB, sebab FPB(d,0)=d untuk d positif: d membagi keduanya dan tidak ada pembagi d yang melebihi d.

Contoh: cari FPB(252,198).

```math
252=198\cdot1+54,\quad
198=54\cdot3+36,\quad
54=36\cdot1+18,\quad
36=18\cdot2+0.
```

Hasil 18. Kita dapat cek 252=18·14 dan 198=18·11. Untuk bukti bahwa tidak ada yang lebih besar, jejak kesetaraan himpunan pembagi bersama tadi sudah cukup. Tidak diperlukan dugaan tentang prima.

**Sisipan rigor (boleh istirahat sebelum membacanya).** Setiap sisa dapat dinyatakan sebagai kombinasi bulat dua bilangan awal. Contohnya, 18=54-36, dan 36=198-3·54. Maka 18=4·54-198. Karena 54=252-198, didapat 18=4·252-5·198. Pola aljabarnya selalu sama: sisa baru = bilangan sebelumnya dikurangi hasil kali bilangan lainnya dengan quotient bulat. Mulai dari dua bilangan awal, setiap operasi mempertahankan bentuk sa+tb dengan s,t bulat. Jadi FPB(a,b) dapat dinyatakan sebagai sa+tb (identitas Bézout, nama matematikawan Étienne Bézout; lihat H7). Tanda dan besar s,t boleh berbeda.

Sekarang buktikan lema Euclid yang dipakai dalam §7.3. Misal p prima dan p | ab, dengan a,b positif. Jika p membagi a, kesimpulan sudah tercapai. Jika tidak, pembagi bersama positif a dan p hanya 1, sebab p prima. Maka ada bilangan bulat s,t dengan sa+tp=1. Kalikan b: sab+tpb=b. Kedua suku sisi kiri kelipatan p: yang pertama karena p|ab, yang kedua karena ada p. Maka b juga kelipatan p. Ini membuktikan lema. Dengan demikian alasan keunikan faktorisasi di §7.3 tidak lagi sekadar pernyataan yang dipinjam dari sumber. Untuk faktor negatif, ambil nilai mutlak; kasus faktor nol langsung memenuhi karena p|0.

Kredit sejarah: [H7, Euclid, Elements Buku VII Proposisi 2 dan 30](REFERENCES.md#h7). Versi yang memakai pembagian bersisa dan kombinasi bulat adalah presentasi modern dengan derivasi sendiri.

#### 9. Lokakarya pemahaman: sebelum beralih ke pecahan

Seseorang punya 105 lembar kuning dan 140 lembar hijau. Mereka ingin membuat paket identik sebanyak mungkin yang menghabiskan semuanya. Ada pula proses pembaruan dua berkas setiap 105 dan 140 menit. Tentukan dua hasil dengan alasan lengkap.

Langkah 1: tentukan objek yang ditanya. Paket = pembagi bersama, momen pembaruan = kelipatan bersama positif.
Langkah 2: faktorkan 105=3·5·7, 140=2²·5·7.
Langkah 3: irisan hitungan faktor untuk FPB=5·7=35. Maka per paket 3 kuning, 4 hijau.
Langkah 4: gabungan hitungan maksimum untuk KPK=2²·3·5·7=420. Maka 420/105=4, 420/140=3.
Langkah 5: cek. 35·420=14700 dan 105·140=14700. Ini bukan pengganti argumen minimum/maksimum, melainkan pemeriksaan hasil.

Di pecahan, kita akan menggunakan FPB untuk mereduksi dua bagian yang berbagi faktor dan KPK untuk menyelaraskan penyebut. Kedua prosedur lahir dari struktur keterbagian yang baru kita bangun.

#### 10. Latihan bertingkat

Kerjakan tanpa melihat bagian berikutnya. Tuliskan alasan, setidaknya satu persamaan yang memeriksa tiap jawaban. Soal seluruhnya orisinal.

##### A. Operasi dan tanda

1. Sebuah lemari mempunyai 8 laci berisi masing-masing 6 kartu. Tulis bentuk penjumlahan berulang dan perkalian.
2. Hitung 9·23 dengan membagi 23 menjadi puluhan dan satuan; beri nama sifatnya.
3. Hitung (-7)·12, (-7)(-12), 7(-12), (-7)·0.
4. Tentukan tanda dan nilai (-2)(-5)(-6)(-1).
5. Dari distribusi dan lawan, jelaskan mengapa (-a)b=-(ab) tanpa mengambil a=bilangan tertentu.
6. Sederhanakan (5x)(-4y)(3x) dengan menjelaskan hukum mana yang dipakai.

##### B. Pangkat dan cakupan

7. Tulis 6·6·6·11·11·t·t·t sebagai produk berpangkat.
8. Kembangkan (3xy²)² tanpa eksponen, lalu kumpulkan.
9. Sederhanakan 2⁵·2² dan (2²)⁵. Mengapa hasil berbeda?
10. Hitung -5², (-5)², (-5)³.
11. Beri satu kontra-contoh terhadap (x+y)²=x²+y² dan tentukan syarat kesetaraan tersebut pada bilangan bulat.
12. Ekspansikan (x-4)(x+2)(x+3).
13. Turunkan ekspansi (a-b)⁴ dari (a+b)⁴; hitung (2-1)⁴ untuk cek.
14. Suatu populasi model awal 12 berlipat dua tiap ronde. Tulis jumlah ronde 1,2,3 dan rumus ronde n positif.

##### C. Pembagian, keterbagian dan paritas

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

##### D. Prima, FPB, dan KPK

28. Klasifikasikan 1,2,25,89,91,0 sebagai prima/komposit/bukan keduanya. Jelaskan.
29. Temukan faktorisasi prima 540 dan pangkat terbesar dari 2 dan dari 3 yang membaginya.
30. Dengan faktor prima, tentukan FPB dan KPK dari 72 dan 108.
31. Tentukan FPB dan KPK dari 20, 28, 42.
32. Gunakan pembagian bersisa untuk FPB(462,330); berikan representasi hasil sebagai kombinasi dua input.
33. Kamu memiliki 96 kartu merah dan 144 biru. Berapa paket campuran identik maksimum dan isi setiap paket?
34. Dua tanda berbunyi pada interval 28 detik dan 42 detik. Bila keduanya berbunyi serentak pada t=0, kapan kembali serentak? Apa yang salah jika menggunakan FPB?
35. Dua input positif memiliki FPB 12. Yang pertama 36, yang kedua 60. Apakah data konsisten? Tentukan KPK dan verifikasi.
36. Empat pita memiliki panjang 18, 30, 44, 66 cm. Cari panjang kelipatan bersama positif terkecil dan faktor panjang bersama terbesar dengan alasan eksponen.

#### 11. Pembahasan latihan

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

#### 12. Evaluasi penguasaan tanpa kunci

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

#### 13. Apa yang kita ketahui sekarang?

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

Kredit keseluruhan: [R1 Lang, Basic Mathematics, 1971, Bab 1 §3–4, hlm. 14–26 pada batas heading](REFERENCES.md#r1); [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009, PDF 2010, §1.2–1.4 hlm. 7–18, §2.5 hlm. 71–79 dan §3.6 hlm. 144–152](REFERENCES.md#r2); [H2, H6 dan H7](REFERENCES.md). Seluruh latihan, penurunan, skenario dan tabel naskah ini disusun orisinal; bagian R2 2.5 dan 3.6 dikembangkan lebih lanjut di 0.3/2.1/2.3, tidak dinyatakan lengkap pada tahap ini.

### Bab 0.3 — Pecahan, desimal, persen dan bilangan rasional

*Prasyarat: Bab 0.1–0.2, terutama hukum operasi, keterbagian, faktor prima, FPB dan KPK. Bab ini merupakan perluasan dari bilangan bulat menuju bilangan rasional; pembahasan sistem real secara lengkap ada di Bab 2.1.*

#### 1. Mengapa bilangan bulat belum cukup?

Empat orang hendak membagi tiga liter air sama rata. Kita dapat menulis persoalan itu sebagai $4x=3$. Jika $x$ harus bilangan bulat, tidak ada pilihan yang memenuhi. Dengan $x=0$, jumlah air yang dibagikan nol. Dengan $x=1$, diperlukan empat liter. Kita tidak kekurangan keterampilan berhitung: sistem bilangan bulat memang tidak memiliki solusi untuk soal ini.

Ubah cara pandang. Satu liter dibagi menjadi empat bagian yang sama. Masing-masing orang memperoleh satu bagian dari setiap liter, yaitu tiga bagian seperempat liter. Dari sini muncul objek baru: tiga per empat.

```math
x=\frac34,\qquad 4\cdot\frac34=3.
```

Dalam bab sebelumnya kita mengenal pembagian dengan sisa: $3=4\cdot0+3$. Itu menyajikan pembagian tiga benda diskret yang belum bisa dibagikan utuh. Sekarang kita ingin hasil bagi yang **tepat**, memakai unit yang dapat dibagi. Keduanya menjawab pertanyaan berbeda. Kita tidak mengganti aturan sisa oleh pecahan secara sembarangan.

##### 1.1 Pembilang dan penyebut

Pilih sebuah unit dengan ukuran 1. Bagi secara sama besar menjadi $b$ bagian, dengan $b$ bilangan bulat positif. Setiap bagian memiliki ukuran $1/b$. Mengambil $a$ bagian menghasilkan $a/b$.

- **Pecahan** (*fraction*). Akar kata Inggris berasal dari Latin *frangere* melalui *fractio*, terkait pemecahan menjadi bagian. Dalam matematika, bentuk pecahan adalah notasi hasil bagi; bukan sekadar benda fisik yang sudah dipotong.
- **Pembilang** (*numerator*). Kata Latin *numerare* berarti menghitung. Pembilang mengatakan berapa kali unit bagian tersebut diambil. Pembilang 11 dibolehkan meskipun penyebutnya hanya 8: boleh ada lebih dari satu unit utuh.
- **Penyebut** (*denominator*). Berkaitan dengan *denominate*, memberi nama. Penyebut 8 menentukan unit yang diberi nama seperdelapan. Penyebut bukan jumlah benda yang pasti terlihat dalam gambar.

Contoh $11/8$ adalah satu unit penuh dan tiga kedelapan unit. Bentuk demikian biasa disebut pecahan tak wajar (*improper fraction*, *improper* dari Latin *improprius*, tidak sesuai bentuk biasa), yaitu pecahan nonnegatif dengan pembilang tidak lebih kecil dari penyebut positif. Nilainya tetap sah. Sebaliknya pecahan wajar (*proper fraction*) memiliki pembilang nonnegatif yang lebih kecil dari penyebut positif. Bentuk $1\frac38$ disebut bilangan campuran (*mixed number*): konvensi penulisan jumlah bilangan bulat dan pecahan. Dalam konteks campuran, $1\frac38$ berarti $1+3/8$, bukan $1\cdot3/8$.

Perhatikan tanda: $-1\frac38$ menurut konvensi bilangan campuran berarti $-(1+3/8)=-11/8$. Agar tidak ambigu, tuliskan tanda kurung dalam ekspresi aljabar.

**Noncontoh:** enam potongan sembarang dari kue yang dibelah menjadi delapan bagian tidak otomatis merupakan $6/8$ dari kuantitas kue. Bagian harus berukuran sama untuk interpretasi hitungan bagian. Enam potongan yang masing-masing besar dan dua yang kecil menghasilkan proporsi yang lain.

##### 1.2 Garis bilangan, arah, dan pembagian tepat

Pada garis bilangan, tandai 0 dan 1. Untuk penyebut 5, bagi ruasnya menjadi lima jarak sama. Titik ketiga setelah nol adalah $3/5$. Teruskan langkah sama melewati 1: titik keenam adalah $6/5$ dan titik ketujuh $7/5$. Bergerak ke arah berlawanan menghasilkan $-3/5$ pada jarak tiga perlima dari nol.

Pecahan dapat menjadi ukuran jarak (selalu nonnegatif), posisi relatif terhadap nol (dapat negatif), rasio dua ukuran, atau hasil bagi murni. Makna konteks tidak mengubah nilai bilangannya.

**Definisi.** Bilangan rasional adalah bilangan yang dapat dinyatakan oleh pasangan bilangan bulat $a,b$ dengan $b\ne0$, melalui notasi $a/b$. Himpunan semua bilangan ini diberi lambang $\mathbb Q$.

```math
\mathbb{Q}=\left\{\frac ab:a,b\in\mathbb{Z},\ b\ne0\right\}.
```

Tanda kurung kurawal berarti kumpulan objek yang memenuhi syarat setelah titik dua. $\mathbb Z$ adalah himpunan bulat dari Bab 0.1. Simbol $\mathbb Q$ merupakan konvensi, digunakan untuk himpunan hasil bagi (*quotients*); tidak perlu menebak nilai bilangan dari bentuk hurufnya.

*Rational* berasal dari Latin *rationalis* dan berkaitan dengan *ratio*, perhitungan atau perbandingan. Secara matematika, kata itu berarti keterwakilan sebagai hasil bagi dua bilangan bulat. Bukan penilaian terhadap pemilik angka sebagai orang yang berpikir rasional.

Setiap bulat $a$ termuat di dalam $\mathbb Q$ melalui $a/1$. Yang baru bukan bahwa bilangan bulat menghilang, melainkan bahwa pembagian nonnol bisa diselesaikan.

**Dasar pengetahuan:** penggunaan gambar merupakan intuisi dan model untuk kasus penyebut positif, bukan konstruksi logis lengkap. Untuk membangun rasional secara konsisten, kita menetapkan kapan dua pasangan bulat mewakili nilai yang sama, lalu menentukan operasi sehingga nilainya tidak tergantung pada penulisan yang dipilih. Ini sejalan dengan R1, yang memulai dari aturan perbandingan silang dan kemudian menurunkannya lagi menggunakan invers.

*Kredit: [R1 Lang, Basic Mathematics, 1971, Bab 1 §5, hlm. 26–28](REFERENCES.md#r1); [R2 Ellis–Burzynski, Elementary Algebra, §1.5, hlm. 18–20](REFERENCES.md#r2); sejarah leksikal istilah [H8](REFERENCES.md#h8).*

#### 2. Dua bentuk tulisan, satu bilangan

Misalkan satu kertas diberi tanda pada setengah panjangnya. Jika kamu membagi panjang yang sama menjadi 12 bagian, tanda itu jatuh tepat pada batas bagian keenam. Jadi $1/2$ dan $6/12$ adalah dua nama untuk satu posisi. Bentuk-bentuk itu disebut pecahan senilai (*equivalent fractions*). Kata *equivalent* berkaitan dengan Latin *aequivalere*, mempunyai nilai atau daya yang setara.

##### 2.1 Uji kesetaraan

Untuk bulat $a,b,c,d$ dengan $b,d\ne0$, tetapkan kriteria:

```math
\frac ab=\frac cd\quad\Longleftrightarrow\quad ad=bc.
```

Lambang $\Longleftrightarrow$ berarti berlaku kedua arah: jika kiri benar maka kanan benar, dan jika kanan benar maka kiri benar. Uji ini disebut perkalian silang (*cross-multiplication*) karena kita menghubungkan pembilang pecahan pertama ke penyebut kedua, dan sebaliknya. Persamaan hasil kali bulat mempunyai makna yang sudah tersedia sebelum operasi rasional dibangun.

Contoh: apakah $14/21=22/33$? Hitung $14\cdot33=462$ dan $21\cdot22=462$. Ya. Bentuk $14/21$ tidak harus disederhanakan dulu untuk menerapkan tes.

Noncontoh: $5/9$ dan $8/12$ bukan senilai meskipun selisih pembilang dan penyebut masing-masing empat. Sebab $5\cdot12=60$ tetapi $9\cdot8=72$.

Mengapa kita memilih kriteria itu? Untuk penyebut positif, kedua unit dapat diukur dengan bagian yang lebih kecil, berukuran $1/(bd)$. Pecahan pertama mempunyai $ad$ bagian kecil; pecahan kedua $bc$. Mereka berimpit bila hitungan bagian sama. Untuk penyebut bertanda, aturan yang sama konsisten secara aljabar.

Konsistensi bukan sekadar gambar. Setiap pasangan sama dengan dirinya sendiri: $ab=ba$. Jika $ad=bc$, juga $cb=da$; kesetaraan berlaku dua arah. Jika $ad=bc$ dan $cf=de$ dengan $b,d,f\ne0$, maka kalikan persamaan pertama dengan $f$, persamaan kedua dengan $b$:

```math
adf=bcf=bde.
```

Faktor $d$ nonnol dapat dicoret dengan hukum keterbagian/produk nol pada bulat, sehingga $af=be$. Jadi pasangan pertama senilai dengan pasangan ketiga. Ketiga sifat itu menjaga penggunaan tanda sama dengan: kesetaraan bersifat refleksif, simetris, dan transitif. Istilah-istilah tersebut akan diperdalam di 1.4; di sini maknanya adalah sama dengan diri sendiri, dapat dibalik, dan dapat dirantai.

##### 2.2 Mengubah bentuk tanpa mengubah nilai

Untuk bilangan bulat $k\ne0$, $b\ne0$,

```math
\frac{ka}{kb}=\frac{a}{b}.
```

Bukti dengan uji silang: $(ka)b=a(kb)$ karena asosiativitas dan komutativitas. Kita boleh membagi pembilang dan penyebut dengan faktor bersama yang bukan nol, atau mengalikan keduanya dengan faktor nonnol yang sama. Istilah *cancellation* atau pencoretan berarti menghilangkan faktor yang sudah terbukti dapat ditiadakan, bukan mencoret simbol yang tampak serupa.

Contoh naik penyebut: $7/15$ hendak ditulis dengan penyebut 90. Faktor yang dibutuhkan $90/15=6$, sehingga $7/15=42/90$. Jika penyebut target 20, apakah bisa dengan pembilang bulat? Persamaan $7\cdot20=15m$ memberi $m=140/15=28/3$, bukan bulat. Jadi tidak ada representasi berpenyebut 20 dan berpembilang bulat. Ini bukan kegagalan rumus, tetapi batas target bentuk.

Contoh mencari penyebut: $9/14=27/n$. Syarat $n\ne0$ dan $9n=14\cdot27$, sehingga $n=42$; periksa ulang $27/42=9/14$.

Noncontoh: dari $8/13$, menambah 5 pada pembilang dan penyebut memperoleh $13/18$, bukan bilangan sama. Kita tidak mengalikan keduanya dengan faktor yang sama, dan $8\cdot18\ne13\cdot13$.

##### 2.3 Tanda dan bentuk kanonik

Dengan memilih $k=-1$, kita memperoleh

```math
\frac{-a}{-b}=\frac ab,\qquad
\frac{a}{-b}=\frac{-a}{b}.
```

Satu tanda negatif memberikan nilai negatif bila pembilang dan penyebut asal positif. Dua tanda negatif memberi positif. Untuk menyatakan setiap bilangan rasional, kita sepakat memilih penyebut positif. Tanda negatif dipindahkan ke pembilang bila dibutuhkan. Dengan begitu $a/b>0$ persis ketika $a>0$ (dengan $b>0$). Nol dapat diwakili oleh $0/b$ untuk setiap $b\ne0$, karena $0\cdot1=0\cdot b$.

Bentuk paling sederhana (*lowest terms*) mempunyai penyebut positif dan FPB magnitudo pembilang dengan penyebut sama dengan 1. Ini disebut bentuk baku atau kanonik (*canonical*, berkaitan dengan kanon, yaitu aturan yang menjadi standar), yaitu bentuk yang ditetapkan oleh satu aturan pilihan. Bilangan nonnol memiliki penyebut dan pembilang dengan besar sekecil mungkin dalam konvensi tersebut.

**Teorema keberadaan.** Setiap rasional memiliki bentuk baku. Untuk $a/b$, ambil $b>0$ terlebih dahulu dan letakkan $g=\operatorname{FPB}(|a|,b)$. Karena $g$ benar-benar membagi keduanya, tulis $a=gu$ dan $b=gv$. Maka $a/b=u/v$. Jika $u,v$ masih memiliki faktor bersama $h>1$, maka $gh$ adalah pembagi bersama $a,b$ yang lebih besar daripada $g$. Ini bertentangan dengan definisi FPB. Untuk $a=0$, pilih $0/1$.

**Teorema keunikan.** Jika $u/v=w/z$ dengan $v,z>0$, $\operatorname{FPB}(|u|,v)=\operatorname{FPB}(|w|,z)=1$, maka $uz=wv$. Karena $v$ membagi $uz$ dan tidak berbagi faktor prima dengan $u$, semua faktor prima $v$ beserta eksponennya harus termuat dalam $z$ (keunikan faktorisasi dari 0.2). Jadi $v\mid z$. Secara simetris $z\mid v$. Kedua penyebut positif, sehingga $v=z$, lalu $u=w$. Jika pembilang nol, bentuk baku kedua sisi langsung $0/1$.

Contoh $-168/252$: $168=2^3\cdot3\cdot7$ dan $252=2^2\cdot3^2\cdot7$. Faktor bersama terbesar $2^2\cdot3\cdot7=84$. Bagi kedua suku melalui faktor 84; hasil $-2/3$. Metode faktor prima dan algoritme Euclid dari 0.2 sama-sama memungkinkan kita menemukan FPB.

Konsekuensi yang akan sangat penting: pembilang dan penyebut bentuk baku tidak mungkin keduanya genap. Bila keduanya genap, 2 merupakan faktor bersama, bertentangan dengan bentuk baku. Kita belum menggunakan fakta itu sebagai asumsi; ini konsekuensi definisi yang telah dibuktikan keberadaan dan keunikannya.

*Kredit: [R1 §5, hlm. 27–31](REFERENCES.md#r1), pembuktian reduksi dan interpretasi kesetaraan; [R2 §1.5, hlm. 18–22 sampai sebelum §1.6](REFERENCES.md#r2), reduksi lewat faktor prima, target pembilang dan penyebut. Pembuktian keunikan dan contoh di sini dikembangkan secara orisinal.*

#### 3. Menjumlahkan berarti menyamakan ukuran unit

Bayangkan memperoleh tujuh seperdua belas meter tali, kemudian lima seperdua belas meter lagi. Kamu memiliki dua belas bagian seperdua belas; artinya satu meter. Model tidak memberi dua puluh empat bagian sebagai penyebut baru, karena ukuran setiap potongan tidak berubah.

```math
\frac ab+\frac cb=\frac{a+c}{b},\qquad b\ne0.
```

Untuk mengurangi, tambahkan lawan bilangan kedua: $a/b-c/b=(a-c)/b$. Dengan tanda berbeda, penjumlahan dua bilangan negatif menghasilkan negatif, dan penjumlahan positif menghasilkan positif. Campuran tanda bergantung magnitudo.

Jika unit bagian berbeda, samakan penyebut. Ada pilihan yang selalu berhasil: produk penyebut. Untuk $b,d\ne0$,

```math
\frac ab+\frac cd
=\frac{ad}{bd}+\frac{bc}{bd}
=\frac{ad+bc}{bd}.
```

Demikian pula $a/b-c/d=(ad-bc)/(bd)$. Formula tidak mengatakan bahwa setiap hasil harus memiliki penyebut produk. Hasil dapat direduksi, atau sejak awal kita memilih penyebut bersama yang lebih kecil.

##### 3.1 KPK sebagai penyebut bersama terkecil

*Least common denominator* (LCD) adalah KPK dari penyebut positif dalam bentuk pecahan yang sedang dipakai. Kita menggunakan KPK karena penyebut target harus merupakan kelipatan masing-masing penyebut agar ekspansi memakai faktor bulat. Penyebut terkecil bukan FPB: FPB membagi angka asal, sedangkan penyebut bersama diperlukan untuk membuat partisi yang cukup halus untuk keduanya.

Contoh $11/18-5/24+7/36$. Faktorkan $18=2\cdot3^2$, $24=2^3\cdot3$, $36=2^2\cdot3^2$. KPK 72. Kalikan pecahan pertama dengan $4/4$, kedua dengan $3/3$, ketiga dengan $2/2$. Hitung:

```math
\begin{aligned}
\frac{11}{18}-\frac5{24}+\frac7{36}
&=\frac{44}{72}-\frac{15}{72}+\frac{14}{72}\\
&=\frac{43}{72}.
\end{aligned}
```

Mengapa tidak $11-5+7$ di atas $18-24+36$? Karena pembilang-pembilang semula menghitung unit berlainan. Satu delapan belas tidak sama panjang dengan satu dua puluh empat. Penyebut baru juga bukan hasil operasi pada hitungan unit, melainkan pilihan ukuran unit bersama.

##### 3.2 Nol, lawan, sifat operasi dan urutan

Untuk semua rasional $q=a/b$, $q+0=(a+b\cdot0)/b=q$. Lawan aditifnya adalah $-a/b$, karena jumlah dua pembilang nol. Jika $q+r=0$, tambahkan $-q$ ke kedua sisi, maka $r=-q$. Jadi lawan unik. Kita mengenali argumen yang sama dari bilangan bulat karena hukum operasinya juga berlaku di rasional.

Komutativitas penjumlahan dapat dicek dari formula: $ad+bc=cb+da$ dan $bd=db$. Asosiativitas bisa dibuktikan dengan menyamakan penyebut tiga pecahan. Untuk $b,d,f$ nonnol dan pembilang $a,c,e$, kedua cara pengelompokan memberi $(adf+bcf+bde)/(bdf)$. Distribusi dapat dicek secara serupa di bagian 4. Ini menjelaskan mengapa teknik menjumlahkan dengan lawan yang digunakan di 0.1 tetap valid.

Untuk membandingkan pecahan, pilih penyebut positif yang sama. $7/12$ versus $5/8$: penyebut bersama 24, pembilang 14 dan 15, sehingga yang pertama lebih kecil. Aturan silang untuk urutan $a/b<c/d$ jika $ad<bc$ hanya berlaku langsung bila $b,d>0$. Jangan gunakan pertidaksamaan silang sembarangan dengan penyebut negatif: rapikan tanda terlebih dahulu. Kesetaraan silang tidak mempunyai pembatasan tanda tersebut.

Jika ingin titik di antara dua rasional berbeda, ambil rata-rata keduanya. Misalkan $r<s$. Maka $r < (r+s)/2 <s$ karena selisih pada masing-masing sisi $(s-r)/2$ positif. Nilai tengah ini juga rasional. Jadi tidak ada rasional yang tepat menjadi bilangan rasional berikutnya. Berbeda dari bulat, kita dapat menyisipkan bilangan rasional lain antara pasangan mana pun yang berbeda.

**Epistemologi:** penjumlahan rasional dibangun melalui rumus produk penyebut. Hukum yang diwariskan dari bulat diperiksa, bukan hanya disalin dari intuisi potongan kue. Sifat urutan formal dan sifat real diperluas di 2.1–2.2.

*Kredit: [R1 §5, hlm. 30–34](REFERENCES.md#r1); [R2 §1.6, hlm. 25–28 sebelum §1.7](REFERENCES.md#r2).*

#### 4. Perkalian: bagian dari suatu bagian

Jika setengah dari sebuah persegi panjang diwarnai, lalu tiga per lima dari bagian yang berwarna dipilih, berapa bagian dari seluruh persegi panjang yang terpilih? Bagi satu arah menjadi dua dan arah lain lima sehingga terbentuk sepuluh persegi panjang kecil yang sama. Empat? Bukan. Setengah memilih satu dari dua kolom, tiga perlima memilih tiga dari lima baris pada kolom itu; terpilih tiga dari sepuluh sel.

```math
\frac ab\cdot\frac cd=\frac{ac}{bd},\qquad b,d\ne0.
```

Untuk pembilang/penyebut positif, model luas menampakkan pengalian jumlah sel yang dipilih dan jumlah sel total. Formula yang sama ditetapkan dengan tanda dan bilangan bulat; aturan tanda berasal dari 0.2.

Kita perlu memastikan rumus tidak bergantung pada bentuk pecahan yang dipilih. Misalnya $a/b=A/B$ dan $c/d=C/D$, sehingga $aB=bA$ dan $cD=dC$. Kalikan kedua persamaan: $acBD=bdAC$. Inilah kesetaraan silang $ac/(bd)=AC/(BD)$. Untuk penjumlahan, gunakan kesetaraan yang sama: $(ad+bc)BD=(AD+BC)bd$ setelah distribusi, dengan mengganti $aB$ menjadi $bA$ dan $cD$ menjadi $dC$. Kedua operasi benar-benar operasi atas nilai rasional, bukan pilihan pasangan tulisan.

Sebagai pemeriksaan distribusi, misalkan $r=a/b,s=c/d,t=e/f$. $r(s+t)$ menghasilkan $a(cf+de)/(bdf)$, yaitu $(acf+ade)/(bdf)$. Untuk $rs+rt$, samakan penyebut $bd$ dan $bf$ dengan $bdf$; hasilnya juga $(acf+ade)/(bdf)$. Asosiativitas perkalian mengikuti pengelompokan tiga pembilang bulat dan tiga penyebut bulat; komutativitas dari pertukaran faktornya. Unsur satu memenuhi $(a/b)(1/1)=a/b$, sedangkan unsur nol memenuhi $(a/b)(0/1)=0$.

##### 4.1 Hemat kerja dengan mencoret faktor

Hitung $(-14/45)(27/49)(35/18)$. Jika langsung dikalikan, angka pembilang dan penyebut membesar. Susun produk sebagai satu pecahan:

```math
\frac{-14\cdot27\cdot35}{45\cdot49\cdot18}
=\frac{-(2\cdot7)(3^3)(5\cdot7)}
{(3^2\cdot5)(7^2)(2\cdot3^2)}
=-\frac13.
```

Setiap pembatalan menghilangkan faktor yang benar-benar terdapat pada seluruh pembilang dan seluruh penyebut. Kalau pembilang berbentuk $x+5$, kita tidak bisa mencoret $x$ dengan $x$ di penyebut. Sebagai penyangkal, $(2+5)/2=7/2$, tidak sama dengan $1+5=6$. Yang dapat dicoret adalah faktor, bukan suku yang terhubung dengan penjumlahan.

##### 4.2 Pangkat positif dari pecahan

Untuk $k$ bulat positif,

```math
\left(\frac ab\right)^k
=\frac{a^k}{b^k}\quad(b\ne0).
```

Sebab pangkat adalah perkalian berulang sebanyak $k$ faktor yang sama, dan tiap perkalian rasional mengalikan pembilang dan penyebut. Contoh $(-3/5)^4=81/625$. Jika minus di luar kurung, $-(3/5)^4=-81/625$; bedanya adalah cakupan pangkat.

Karena hukum operasi bulat telah diwariskan, identitas seperti $(r+s)^2=r^2+2rs+s^2$ berlaku juga ketika $r,s$ rasional. Ambil $r=1/3,s=1/2$: kiri $25/36$; kanan $1/9+1/3+1/4=(4+12+9)/36=25/36$. Cek ini hanya contoh; alasan universalnya adalah rumus berasal dari distribusi dan komutativitas yang telah ditunjukkan.

*Kredit: [R1 §5, hlm. 34–38](REFERENCES.md#r1); [R2 §1.6, hlm. 22–24](REFERENCES.md#r2), perkalian beberapa faktor dan reduksi sebelum menghitung.*

#### 5. Invers perkalian dan hasil bagi

Jika seseorang mengatakan "kembalikan bilangan 7 menjadi 1 dengan perkalian", kita mencari $x$ yang memenuhi $7x=1$. Jawabannya $1/7$. Bilangan itu adalah **invers perkalian** (*multiplicative inverse*), disebut juga kebalikan (*reciprocal*). *Inverse* berkaitan dengan Latin *invertere*, membalik; *reciprocal* dengan *reciprocus*, berbalik kembali. Makna teknis bukan membalik setiap tulisan, melainkan mengembalikan hasil operasi ke unsur netral yang ditentukan.

**Definisi dan teorema:** untuk $q=a/b\ne0$ dengan $a,b$ bulat, invers perkalian $q^{-1}$ adalah $b/a$, karena

```math
q\,q^{-1}=\frac{ab}{ba}=1.
```

Invers itu unik. Jika $qx=1$, kalikan kedua sisi oleh $q^{-1}$ dan gunakan asosiativitas: $x=q^{-1}$. Jika $q=0$, tidak ada $x$ dengan $qx=1$ karena $0x=0$ untuk semua $x$. Invers aditif $-q$ berbeda dari invers perkalian $q^{-1}$. Misalnya untuk $q=-3/8$, lawannya $3/8$, sedangkan invers perkaliannya $-8/3$.

##### 5.1 Mengapa pembagian berarti mengalikan kebalikan

Bagaimana membagi $5/6$ dengan $7/9$? Artinya mencari $y$ yang ketika dikalikan dengan $7/9$ menghasilkan $5/6$. Kalikan persamaan itu dengan $9/7$:

```math
\frac79 y=\frac56
\ \Longrightarrow\
y=\frac56\cdot\frac97=\frac{15}{14}.
```

Cek: $(15/14)(7/9)=5/6$. Ini menurunkan aturan pembagian, bukan sekadar menghafal "balik lalu kali". Secara umum, untuk $q,r$ rasional dan $r\ne0$, $q/r=q\,r^{-1}$. Maka untuk bentuk pecahan $a/b$ dan $c/d$, dengan $b,d,c\ne0$,

```math
\frac{a/b}{c/d}=\frac ab\cdot\frac dc=\frac{ad}{bc}.
```

Pembilang $a$ boleh nol. Pembagi $c/d$ tidak boleh nol; jika $c=0$, kebalikannya tidak ada. Pecahan bertingkat berarti setiap garis pecahan memiliki pembilang dan penyebut yang bisa merupakan ekspresi lengkap. Contoh

```math
\frac{(7/8)-(1/3)}{(2/5)+(1/10)}
=\frac{13/24}{1/2}=\frac{13}{12}.
```

Kerjakan bagian atas dan bawah terlebih dahulu; cek bahwa bawah $1/2\ne0$. Barulah lakukan pembagian akhir. Garis pecahan bukan dekorasi, ia mengelompokkan operasi.

Apa arti $0/0$? Persamaan $0x=0$ memiliki banyak solusi, sehingga tidak menentukan satu hasil bagi. Sedangkan $8/0$ menuntut $0x=8$, tidak mungkin. Keduanya tidak didefinisikan sebagai rasional, walaupun sebabnya berbeda. Tidak boleh menulis $0/0=1$ menggunakan pencoretan: faktor yang hendak dicoret ialah nol.

##### 5.2 Hukum pencoretan dan hasil kali nol

Bila $qr=qs$ dan $q\ne0$, kalikan kedua sisi dengan $q^{-1}$, sehingga $r=s$. Jika $q=0$, premis berlaku bagi semua $r,s$ dan kesimpulan tidak harus benar. Ini adalah hukum pencoretan perkalian, dengan syarat nonnol yang tidak boleh dihilangkan.

Bila $qr=0$ dan $q\ne0$, kalikan oleh invers untuk memperoleh $r=0$. Jika $q=0$, kesimpulan bahwa setidaknya satu faktor nol sudah benar. Jadi

```math
qr=0\quad\Longleftrightarrow\quad q=0\ \text{atau}\ r=0.
```

Kedua arah benar karena faktor nol memberi hasil nol. Ini akan menjadi dasar metode menyelesaikan persamaan dengan faktorisasi.

Sekarang uji perkalian silang berlaku bahkan ketika $a,b,c,d$ sendiri rasional, bukan hanya bulat. Untuk $b,d\ne0$, jika $a/b=c/d$, kalikan kedua ruas dengan $bd$; dengan definisi pembagian dan invers didapat $ad=bc$. Sebaliknya jika $ad=bc$, kalikan dengan invers dari $bd$, sehingga $a/b=c/d$. Karena rasional nonnol memiliki invers, produk $bd$ juga nonnol (hukum hasil kali nol). Tidak ada langkah yang kehilangan solusi sepanjang syaratnya dihormati.

**Contoh.** Persamaan $({x+2})/({x-3})=5/2$ hanya mempunyai makna untuk $x\ne3$. Perkalian silang menghasilkan $2(x+2)=5(x-3)$, maka $2x+4=5x-15$, $x=19/3$. Nilai ini tidak melanggar batas. Substitusi: $(25/3)/(10/3)=5/2$.

**Noncontoh.** $x/(x-4)=4/(x-4)$. Setelah perkalian silang mendapat $x(x-4)=4(x-4)$, dan karenanya $(x-4)^2=0$. Kandidat $x=4$ gagal syarat penyebut. Kesimpulan tidak ada solusi, bukan “solusinya 4”.

Kita akan kembali ke ekspresi pecahan dengan penyebut variabel dan pembuktian identitas secara lengkap pada bab 1.3 dan 4.1–4.2. Untuk sekarang, kenali aturan: catat batas sebelum mengubah persamaan; periksa semua kandidat pada bentuk semula.

*Kredit: [R1 §6 hlm. 42–46](REFERENCES.md#r1), invers unik, pencoretan, produk nol dan uji silang umum; [R2 §1.6 hlm. 23–28](REFERENCES.md#r2), kebalikan dan pembagian.*

#### 6. Desimal: mengubah unit bagian menjadi pangkat sepuluh

Pecahan desimal (*decimal fraction*) berpenyebut pangkat sepuluh, dan dapat ditulis dengan notasi nilai tempat. *Decimal* berasal dari jalur Latin *decem/decimus*, sepuluh/sepersepuluh. Mengapa pangkat sepuluh? Sistem angka kita memakai basis sepuluh; posisi di kiri pemisah memuat satuan, puluhan, ratusan dan seterusnya; posisi di kanan pemisah memuat sepersepuluh, seperseratus, seperseribu dan seterusnya.

Naskah ini menggunakan titik sebagai pemisah desimal dalam rumus, misalnya $17.042$; dalam kebiasaan Indonesia angka yang sama lazim ditulis 17,042.

```math
17.042=10+7+\frac0{10}+\frac4{100}+\frac2{1000}
=\frac{17042}{1000}=\frac{8521}{500}.
```

Angka 0 pada posisi persepuluhan tidak boleh dihapus, karena $17.42$ tidak sama dengan $17.042$. Nol ekor boleh ditambahkan: $8.3=8.30=8.300$, sesuai kesetaraan $83/10=830/100=8300/1000$. Nol di depan digit penting untuk memastikan skala, misalnya $0.006=6/1000$.

##### 6.1 Operasi desimal berhingga

**Tambah atau kurang.** $4.027+13.8-2.195$: jadikan semua satuan seperseribu, yakni $4027/1000+13800/1000-2195/1000$. Hitung $4027+13800-2195=15632$, hasil $15.632$. Dalam cara bersusun, kita menyejajarkan titik desimal:

```math
\begin{array}{r}
4.027\\
+13.800\\
-2.195\\ \hline
15.632
\end{array}
```

Mengapa titik wajib sejajar? Karena angka di setiap kolom menghitung unit bernilai sama. Menyejajarkan digit terakhir tanpa melengkapi nol menyebabkan persepuluh ditempatkan sebagai perseribu.

**Kali.** $0.036\cdot1.25=(36/1000)(125/100)=4500/100000=0.045$. Tiga tempat desimal ditambah dua menghasilkan lima tempat pada produk $0.04500$, sebelum menghapus nol ekor. Secara umum bila dua bilangan berturut-turut ditulis $m/10^i,n/10^j$, hasilnya $mn/10^{i+j}$. Jadi "hitung banyak posisi desimal" merupakan akibat aturan pangkat 0.2, bukan trik yang berlaku tanpa sebab.

**Bagi.** $0.0846/0.018$. Penyebut memiliki tiga posisi desimal. Kalikan pembilang dan penyebut dengan $1000$ sehingga hasil bagi $84.6/18=4.7$. Cek $4.7\cdot0.018=0.0846$. Jangan hanya memindahkan titik pada penyebut; itu mengubah nilainya. Dalam pembagian bersusun, pembagi dijadikan bulat, lalu pembilang mendapat pergeseran yang sama; tanda desimal pada hasil berada tepat saat bagian bulat pembilang selesai dibagi.

**Pergeseran posisi.** $0.00724\cdot1000=7.24$, dan $105.42/1000=0.10542$. Jika harus menambah nol, lakukan; alasannya setiap posisi berubah faktor sepuluh. Pada bilangan negatif, aturan posisi sama dan tanda diproses menggunakan aturan tanda.

##### 6.2 Dari pecahan ke desimal: algoritme sisa

Untuk $11/32$, pembagian bulat awal memberi 0 dengan sisa 11. Pada setiap digit berikutnya, kalikan sisa lama dengan 10, bagi oleh 32, catat quotient berupa digit, dan ulang dengan sisa baru.

| Langkah | 10 kali sisa sebelumnya | Digit | Sisa |
|---|---:|---:|---:|
| 1 | 110 | 3 | 14 |
| 2 | 140 | 4 | 12 |
| 3 | 120 | 3 | 24 |
| 4 | 240 | 7 | 16 |
| 5 | 160 | 5 | 0 |

Hasil $0.34375$. Ketika sisa nol, semua digit berikutnya nol. Cek $0.34375=34375/100000=11/32$.

Untuk $5/12$, $50=4\cdot12+2$, kemudian $20=1\cdot12+8$, lalu $80=6\cdot12+8$. Sisa 8 muncul lagi, sehingga setelah itu digit 6 terus berulang. Kita gunakan notasi $0.41\overline6$: garis di atas angka 6 menunjukkan bagian yang berulang. Karena sisa setelah pembagian dengan penyebut positif hanya mungkin $0,1,\ldots,b-1$, proses pada akhirnya mencapai nol atau mengulang sisa. Begitu sisa ulang, langkah-langkah berikutnya sama, karena prosedur tidak mempunyai pilihan baru. Jadi rasional memiliki desimal berhenti atau berulang setelah sejumlah digit awal. Ini adalah argumen dari keterbatasan jumlah sisa, tidak bergantung pada kalkulator.

Desimal berhenti dapat diuji tanpa pembagian panjang. Jika $a/b$ sudah baku, $b>0$, ia mempunyai representasi berhenti jika dan hanya jika $b=2^u5^v$ dengan $u,v$ bilangan bulat nonnegatif.

Bukti: jika representasi berhenti, ada $a/b=m/10^k$. Karena pembilang dan penyebut $a,b$ koprima (tidak memiliki faktor bersama selain 1), $b$ membagi $10^k=2^k5^k$, sehingga hanya 2 dan 5 yang mungkin menjadi faktor prima penyebut. Sebaliknya, bila $b=2^u5^v$, pilih $k=\max(u,v)$ dan kalikan pembilang/penyebut dengan $2^{k-u}5^{k-v}$. Penyebut menjadi $10^k$, persis bentuk desimal berhenti.

Contoh $15/42$ perlu diringkas dulu menjadi $5/14$. Penyebut baku memuat 7, sehingga tidak berhenti. Namun $21/42=1/2$ berhenti: uji faktor harus dilakukan **sesudah** reduksi.

##### 6.3 Desimal berulang, kecermatan, dan pembulatan

Notasi periodik menyingkat digit yang berulang; *period* berasal dari Yunani *periodos*, lintasan yang kembali, dan menyatakan pola yang berulang. Untuk $x=0.\overline{27}$, $100x=27.\overline{27}$. Maka $100x-x=27$ dan $x=27/99=3/11$. Penggeseran menghapus ekor yang identik. Langkah ini menggunakan aritmetika real; legitimasi formal representasi desimal tak hingga akan dijelaskan lagi di 2.1 dan kalkulus saat mempelajari limit. Pemaknaan sekolahnya: pola 27 yang tidak pernah berhenti merepresentasikan hasil bagi 3/11, bukan angka hasil potong dua tempat.

Jika hanya membutuhkan tiga posisi desimal, $3/11\simeq0.273$, tidak sama persis. *Approximation* (aproksimasi) berkaitan dengan Latin *approximare*, mendekat. Untuk membulatkan ke tiga tempat, bandingkan dua kelipatan seperseribu yang mengapit bilangan. Di sini $0.272<3/11<0.273$ dan selisihnya dibandingkan dengan setengah dari 0.001. Karena $3/11=0.272727\ldots$, angka keempat 7 memberi pembulatan naik. Kita pilih aturan separuh menjauh dari nol jika tepat di tengah; untuk negatif bulatkan magnitudonya lalu pasang kembali minus. Aturan ikatan lain bisa dipakai, tetapi harus dinyatakan konsisten.

Memotong desimal pada tiga tempat memberi $0.272$, berbeda dari pembulatan. Jika ketelitian yang diminta hanya dua posisi, $3/11\simeq0.27$ (digit ketiga 2); jumlah tempat yang diminta menentukan skala pembulatan. Jangan mengulangi pembulatan terlalu dini di perhitungan lanjutan; simpan pecahan eksak jika memungkinkan lalu bulatkan hanya hasil akhir. Jika nilai dibulatkan pada $n$ tempat desimal ke kelipatan terdekat $10^{-n}$, galat mutlak tidak lebih dari setengah $1/10^n$. Ini dapat dilihat dari pembagian interval sama besar ke titik terdekat.

##### 6.4 Bentuk campuran desimal

Kadang ditemukan notasi desimal historis seperti “$0.28$ dan tambahan $3/4$ dari seperseratus”, atau ditulis $0.28\frac34$ dalam konteks *complex decimal* di R2. Ini bukan $0.28+3/4$, melainkan $(28+3/4)/100=(115/4)/100=115/400=23/80=0.2875$. Supaya tidak ambigu, tulis lengkap faktor $1/100$ atau gunakan pecahan biasa; istilah tersebut tidak berarti bilangan kompleks dalam pengertian domain bilangan kompleks nanti.

Bilangan campuran $8\frac{7}{16}$ dapat diubah dengan membagi $7/16=0.4375$, sehingga $8.4375$. Contoh negatif $-8\frac{7}{16}=-8.4375$. Kita mempertahankan arti tanda sebagai lawan dari seluruh bilangan campuran.

*Kredit: [R2 §1.7, hlm. 28–36 sampai sebelum §1.8](REFERENCES.md#r2), nilai tempat, empat algoritme, konversi, pembulatan, bilangan campuran dan desimal campuran; [R1 §5 hlm. 26, 35–36](REFERENCES.md#r1). Pengujian penyebut dan argumen sisa berulang dikembangkan dari metode faktor dan pembagian pada 0.2.*

#### 7. Persen dan rasio: menetapkan pembanding

Rasio (*ratio*) berhubungan dengan Latin *ratio*, perhitungan; membandingkan dua kuantitas dengan pembagian. Jika gambar selebar 18 cm dan setinggi 12 cm, rasio lebar terhadap tinggi adalah $18:12$, atau $18/12=3/2$. Mengganti ukuran menjadi 27 cm dan 18 cm mempertahankan rasio. Perbandingan antara dua kuantitas yang memakai unit sama merupakan angka tanpa unit. Jika unit berbeda, misalnya meter per detik, hasil bagi membawa unit baru.

Proporsi (*proportion*, dari Latin *proportio*, hubungan ukuran antarbagian) adalah kesetaraan dua rasio. Misalnya panjang 18 cm terhadap panjang gambar sebenarnya 60 cm sama dengan panjang 9 cm terhadap 30 cm. Uji silang membenarkan kedua rasio.

Kata *percent* berasal dari ungkapan Latin *per centum*, per seratus; simbol % merupakan singkatan satu perseratus. Persen tidak menambahkan jenis bilangan baru.

```math
p\%=\frac{p}{100}.
```

Jadi $0.35=35\%$, $4.2=420\%$, dan $0.007\%=0.00007$. Nilai persentase dapat melebihi 100 jika perbandingan lebih dari satu. Tidak sah berasumsi semua persen berada di 0 sampai 100 tanpa mengetahui konteks. Persentase bagian dari keseluruhan yang nonnegatif memang dibatasi 0 sampai 100 selama bagian tidak melebihi keseluruhan.

##### 7.1 Tiga arah konversi

1. Pecahan → persen: kalikan nilai dengan 100 untuk mendapatkan angka yang mengiringi %, misalnya $13/16=81.25\%$ karena $13\cdot100/16=81.25$.
2. Desimal → persen: $0.0048\cdot100=0.48$, sehingga $0.0048=0.48\%$. Ini perpindahan titik dua posisi ke kanan **pada angka pengiring simbol**.
3. Persen → desimal atau pecahan: ganti % dengan $1/100$, misalnya $6.25\%=6.25/100=0.0625=1/16$.

Kalimat "$0.0048$ dikali 100 sama dengan $0.48\%$" keliru jika dimaknai sebagai persamaan nilai. Yang benar, $0.0048=0.48\%$ dan $100\cdot0.0048=0.48$. Yang berubah adalah representasinya, bukan nilainya.

Apabila persentase berulang, misalnya $2/7$, angka persennya $200/7=28.571428\ldots$. Kita boleh menulis $28.57\%$ setelah pembulatan dua posisi, dengan $\simeq$ untuk menandai ketidaktepatan. Jangan menyatakan hasil bulat itu sebagai kesamaan eksak.

##### 7.2 Persentase dari apa?

Dari 240 halaman, sudah dibaca 54. Rasio bagian terhadap keseluruhan $54/240=9/40$. Persentase dibaca $22.5\%$. Jika bertanya berapa sisa halaman, jawab $240-54=186$, dan persentasenya $77.5\%$.

Rumus umum ialah $\text{bagian}= (\text{angka persen}/100)\cdot\text{keseluruhan}$. Bila diketahui bagian 45 adalah 12.5% dari keseluruhan, selesaikan $(1/8)T=45$, sehingga $T=360$.

Jika gaji imajiner naik dari 200 ke 250 satuan, perubahan relatif terhadap asal $(250-200)/200=1/4=25\%$. Jika turun dari 250 kembali ke 200, penurunannya $(250-200)/250=1/5=20\%$. Dua perubahan berbagi besarnya selisih 50, bukan basis. Persen perubahan tidak dapat dibalik hanya dengan mengganti tanda.

Persentase yang semula 20% lalu menjadi 30% berubah 10 **poin persentase**, sedangkan perubahan relatif terhadap besaran persentase semula adalah $(30-20)/20=50\%$. Poin persentase adalah selisih antara dua angka pengiring %, bukan perubahan relatif.

##### 7.3 Pertumbuhan atau penyusutan berulang

Setiap ronde suatu model mempertahankan 80% dari jumlah semula pada ronde itu. Dari 1250 unit, setelah satu ronde tersisa $1250(4/5)=1000$. Setelah dua ronde $1250(4/5)^2=800$, bukan $1250(1-2/5)=750$, karena yang hilang pada ronde kedua adalah 20% dari **1000**, bukan 20% dari 1250.

Setelah $n$ ronde tersisa $1250(4/5)^n$. Dengan tiga ronde 640, empat 512. Untuk pertama kali kurang atau sama dengan separuh awal ($625$), bandingkan $640>625$ dan $512<625$; jawaban empat ronde. Karena faktor antara 0 dan 1, jumlah positif terus berkurang; untuk menemukan batas pertama kita tidak perlu menguji semua ronde yang lebih besar. Jika faktor tetap $6/5$ (naik 20% tiap ronde), jumlah meningkat; dari $100$, empat ronde menjadi $207.36$, sedangkan tiga $172.8$, maka pertama kali lebih dari dua kali lipat ialah ronde keempat.

**Epistemologi model:** persamaan jumlah berulang mengikuti asumsi bahwa tiap periode memiliki rasio yang sama; bukan jaminan mengenai objek nyata. Bila kuantitas berupa jumlah barang diskret, hasil perhitungan pecahan mungkin perlu interpretasi pembulatan atau asumsi model jumlah rata-rata. Jika model ukuran kontinu, misalnya ukuran cairan, bilangan pecahan tetap masuk akal.

*Kredit: [R2 §1.8, hlm. 36–40](REFERENCES.md#r2); [R1 §5 hlm. 35 dan 41](REFERENCES.md#r1), rasio perubahan dan ambang periode; [H8](REFERENCES.md#h8) untuk istilah. Model lain dengan satu peubah, seperti campuran, perjalanan, dan satuan fisika, dilanjutkan di 1.3.*

#### 8. Batas rasional: mengapa kita memerlukan real?

Bagaimana bila persamaan yang kita hadapi adalah $x^2=2$? Tidak ada bulat positif yang cocok karena $1^2=1$ dan $2^2=4$. Namun mungkin pecahan bisa menyelesaikannya? Kita perlu memisahkan dugaan, pendekatan numerik, dan bukti.

##### 8.1 Pendekatan digit demi digit

Untuk bilangan positif, $u<v$ menyebabkan $u^2<v^2$ sebab $v^2-u^2=(v-u)(v+u)>0$. Jadi, jika ada akar positif dari 2, ia berada di antara 1 dan 2. Coba calon berjarak sepersepuluh; $1.4^2=1.96<2<2.25=1.5^2$. Persempit satu digit: $1.41^2=1.9881<2<2.0164=1.42^2$. Kemudian $1.414^2=1.999396<2<2.002225=1.415^2$. Setiap saat kita mempunyai selang yang mengapit kandidat akar.

Kecermatan akar tidak sama dengan kecermatan kuadrat. Jika diminta bilangan $t$ sehingga $|t^2-2|<0.0001$, kandidat $1.414$ belum cukup karena selisih $0.000604$. $1.4142^2=1.99996164$, yang memenuhi toleransi. Dengan menyebutkan toleransi, kita tidak menyamarkan pendekatan sebagai kesetaraan. Untuk pangkat tiga positif, monotonitas juga benar karena $v^3-u^3=(v-u)(v^2+uv+u^2)>0$. Cari aproksimasi kubik dengan cara sama: $1.442^3=2.998442888<3<3.004685307=1.443^3$; untuk selisih kuadrat/kubik yang lebih kecil, tambah digit.

Kita belum membuktikan akar itu ada di sistem real, tetapi prosedur selang memberi deskripsi yang akan memperoleh dasar eksistensi dari sifat kelengkapan real. Banyak angka desimal berhingga mendekati suatu nilai tidak membuktikan bahwa targetnya rasional.

##### 8.2 Bukti kontradiksi: tidak ada rasional berkuadrat dua

Andaikan $a/b$ positif, dalam bentuk baku, dan $(a/b)^2=2$. Maka $a^2=2b^2$. Jadi $a^2$ genap. Dari Bab 0.2, kuadrat bulat genap memaksa angka asal genap. Tulis $a=2k$. Substitusi:

```math
4k^2=2b^2\quad\Longrightarrow\quad b^2=2k^2.
```

Sekarang $b^2$ genap, sehingga $b$ genap. Tetapi $a,b$ berada dalam bentuk baku, sehingga tidak mungkin keduanya habis dibagi 2. Asumsi kita menghasilkan pertentangan: tidak ada rasional positif dengan kuadrat 2. Rasional negatif juga tidak mungkin: jika $r<0$ mempunyai kuadrat 2, maka $-r>0$ memiliki kuadrat yang sama. Nol juga bukan solusi.

Ini bentuk **bukti dengan kontradiksi** (*proof by contradiction*): andaikan negasi dari klaim, gunakan aturan yang sah, dan turunkan pertentangan. Kata kontradiksi berkaitan dengan Latin *contradicere*, berkata menentang. Secara teknis yang ditentang bukan selera pengamat, melainkan kondisi logis yang tidak dapat sekaligus benar.

Untuk $a^3=2$ atau $a^4=2$ dengan $a$ rasional, kita dapat memakai keunikan faktorisasi: jika $(m/n)^k=2$, $m^k=2n^k$. Eksponen prima 2 di sisi kiri kelipatan $k$, sedangkan sisi kanan satu lebih dari kelipatan $k$. Untuk $k=3$ atau 4, tidak mungkin sama. Argumen ini berlaku juga untuk $k=2$; bukti genap tadi memperlihatkan langkah elementernya secara konkret.

Bagaimana dengan $\sqrt3$? Jika $(m/n)^2=3$, faktorisasi prima 3 juga bertentangan ($2u=1+2v$). Sebagai alternatif, setiap bulat memiliki sisa 0,1,2 ketika dibagi 3. Kuadrat sisanya 0,1,1 modulo 3. Jadi bila 3 membagi kuadrat, 3 membagi bilangan asal. Gunakan pola dari bukti akar 2. Penting untuk dapat memindahkan metode ke kasus baru, bukan menghafal khusus angka 2.

##### 8.3 Real, irasional, dan hubungan antarhimpunan

Bilangan **irasional** (*irrational*) adalah bilangan real yang tidak rasional; awalan *ir-* meniadakan sifat rasional. Akar kuadrat positif 2 dan 3 merupakan contoh; kita telah membuktikan bahwa tidak mungkin berbentuk hasil bagi dua bulat, sedangkan keberadaannya dalam real akan dibahas pada 2.1 dan 3.3. Bukan setiap ekspresi “akar” irasional: $\sqrt{49}=7$ rasional, dan $\sqrt{9/16}=3/4$ rasional.

Bilangan real mencakup semua bilangan yang mewakili titik pada garis bilangan ideal. Kata *real* berakar pada Latin *res* (benda atau fakta), bukan berarti angka lain palsu; nama historis itu dibedakan dari bilangan kompleks yang akan muncul jauh kemudian. Kita menulis $\mathbb Z\subset\mathbb Q\subset\mathbb R$, artinya setiap bulat rasional, setiap rasional real, tetapi ada rasional bukan bulat dan real bukan rasional. Real menuntut pembahasan lebih jauh: kepastian bahwa proses pengapitan memiliki nilai dalam sistem, dan bagaimana operasi serta urutan real dibenarkan. Di bab ini kita tidak mengklaim sudah membangun seluruh teori real dari pecahan.

*Kredit: [R1 §5, hlm. 35–37, 39–41](REFERENCES.md#r1), pendekatan digit untuk akar, bukti irasionalitas dan latihan pangkat/akar; [H8](REFERENCES.md#h8), akar leksikal rasional dan aproksimasi.*

#### 9. Lokakarya mini: produk berurutan dan pilihan

Dari pangkat dan pecahan muncul bentuk baru yang akan sering kita gunakan jauh kemudian dalam jumlah dan aljabar. Untuk $n$ bulat positif, definisikan faktorial (*factorial*) sebagai hasil kali semua bulat positif dari 1 sampai $n$:

```math
n!=1\cdot2\cdot3\cdots n,\qquad 0!=1.
```

MacTutor menelusuri kata Inggris *factorial* ke istilah Prancis *factorielle* yang dipakai Arbogast. Penetapan $0!=1$ adalah konvensi produk kosong, konsisten dengan $1!=1\cdot0!$. Bukan $0!=0$: nilai itu merusak relasi faktorial.

Contoh: $5!=120$, $6!=720$, $7!=5040$, $8!=40320$. Jika ada delapan kartu berbeda, berapa cara memilih tiga kartu tanpa memperhatikan urutan? Untuk memilih tiga secara berurutan, ada $8\cdot7\cdot6=336$ pilihan. Setiap himpunan tiga kartu terhitung $3!=6$ kali. Jadi ada 56 pilihan tanpa memperhatikan urutan. Bentuk umum untuk memilih $k$ dari $n$ objek berbeda:

```math
\binom nk=\frac{n!}{k!(n-k)!},\qquad 0\le k\le n.
```

Faktor $n-k$ menyatakan jumlah objek yang tidak dipilih. Ini disebut koefisien binomial (*binomial coefficient*; *bi-* dua, binomial memiliki dua suku). Nama itu terkait dengan koefisien yang timbul saat mengekspansi $(x+y)^n$. Ketika memilih $k$ faktor $y$ dari $n$ faktor $(x+y)$, kontribusi menghasilkan $x^{n-k}y^k$. Rumus faktorial menghitung berapa kali kontribusi tersebut terjadi. Bukan operasi pembagian atas label yang mirip pecahan: $\binom83$ bukan $8/3$.

Dua hukum penting:

```math
\binom nk=\binom n{n-k},\qquad
\binom nk+\binom n{k-1}=\binom{n+1}{k}
\quad(1\le k\le n).
```

Yang pertama dari simetri faktor penyebut; memilih $k$ objek ekuivalen dengan memilih komplemen $n-k$. Yang kedua dari memilih $k$ objek ketika ada satu objek khusus di antara $n+1$: jika tidak dipilih gunakan $\binom nk$, jika dipilih tinggal memilih $k-1$ dari $n$ sisanya. Kedua kasus tidak tumpang tindih. Secara aljabar, samakan penyebut $k!(n+1-k)!$: pembilang pertama menjadi $n!(n+1-k)$, kedua $n!k$. Jumlah $(n+1)n!=(n+1)!$. Jadi kedua interpretasi memberi hukum yang sama. Kelak kita akan menyusun bukti identitas binomial dan induksi di 14.1.

*Kredit: [R1 §5, latihan bertopik faktorial dan koefisien binomial, hlm. 39–40](REFERENCES.md#r1); [H9](REFERENCES.md#h9). Latihan memilih kartu dan pembuktian kombinatorial di sini disusun sebagai pengantar tersendiri.*

#### 10. Latihan bertingkat

Kerjakan sebelum melihat pembahasan. Gunakan bentuk baku bila diminta. Desimal di sini menggunakan titik; lambang $\simeq$ berarti pendekatan.

**A. Memahami unit dan representasi**

1. Gambarkan garis dari -1 sampai 2 dengan jarak $1/4$. Tandai $-3/4,5/4,7/4$.
2. Ubah $3\frac{5}{12}$ dan $-2\frac{7}{9}$ menjadi satu pecahan. Jelaskan makna tanda negatif.
3. Apakah $21/35$ dan $33/55$ senilai? Gunakan uji silang.
4. Sederhanakan $-225/375$ melalui faktor prima; sederhanakan $84/(-126)$ melalui FPB.
5. Temukan pembilang $m$ pada $11/18=m/126$ dan penyebut $n$ pada $5/12=35/n$.
6. Apakah $7/12$ memiliki representasi dengan penyebut 15 dan pembilang bulat? Jelaskan.
7. Buktikan $0/(-8)=0/7=0/1$ tanpa membagi nol.
8. Beri penyangkal terhadap aturan keliru $(a+k)/(b+k)=a/b$ untuk semua $k$.

**B. Operasi tepat**

9. Hitung $13/17-9/17+4/17$.
10. Hitung $7/20+11/30-3/8$ dengan LCD, lalu reduksi.
11. Bandingkan $-7/9$ dengan $-11/15$ dan tunjukkan alasan.
12. Hitung $(-18/35)(49/27)(15/14)$ dengan pencoretan sebelum mengalikan.
13. Hitung $(2/3)^5$ dan $(-3/4)^3$.
14. Hitung $(-21/32)\div(7/12)$.
15. Hitung $[1-(2/7)]/[(5/6)-(1/3)]$.
16. Temukan invers perkalian setiap bilangan: $-13/5, 6,0, -1$ jika ada.
17. Jika $ab=ac$ dengan $a\ne0$, berikan bukti $b=c$; buat penyangkal bila syaratnya dibuang.
18. Jika $xy=0$ untuk rasional, mengapa salah satunya harus 0? Apakah keduanya wajib 0?
19. Temukan $x$ dari $5x/8=7/12$. Cek dengan memasukkannya kembali.
20. Temukan domain dan solusi $(x+4)/(x-5)=3/2$. Uji kandidat.
21. Pecahan $x/(x+2)=-2/(x+2)$ mempunyai kandidat $x=-2$. Apakah solusi sah? Jelaskan.

**C. Desimal dan persen**

22. Hitung $8.0067-2.093+0.482$ dengan posisi sejajar.
23. Hitung $0.0046\cdot3.5$ dan $0.00072/0.024$.
24. Ubah $12.0056$ menjadi pecahan baku.
25. Tentukan desimal $7/40$ melalui pembagian sisa.
26. Bulatkan $13/27$ ke tiga posisi desimal, tandai bahwa hasil pendekatan.
27. Tanpa pembagian panjang, tentukan apakah $3/80$, $4/15$, dan $27/60$ berhenti. Jelaskan.
28. Ubah $0.\overline{36}$ menjadi pecahan baku.
29. Tuliskan $0.04275$ sebagai persen, $7/32$ sebagai persen, dan $0.008\%$ sebagai pecahan baku.
30. Ubah $6\frac5{32}$ menjadi desimal; ubah 0.53 ditambah seperlima dari seperseratus menjadi desimal biasa.
31. Suatu stok memiliki 180 unit, 63 sudah dipakai. Berapa persen yang tersisa? Jika 63 dianggap 35%, berapa basisnya?
32. Harga model naik 20% lalu turun 20%; awal 150. Hitung nilai akhir dan persen perubahan terhadap awal.

**D. Mencari alasan dan menggunakan pola**

33. Buktikan bentuk baku tidak dapat mempunyai pembilang dan penyebut yang sama-sama kelipatan 3.
34. Dalam model 243 liter air, setiap ronde menyisakan $2/3$ volume sebelumnya. Hitung sesudah empat ronde; pada ronde ke berapa untuk pertama kali kurang dari 60 liter?
35. Dari 500 unit, bertambah dengan faktor $5/4$ tiap ronde. Tentukan ronde pertama ketika jumlahnya melebihi tiga kali awal.
36. Berikan dua rasional positif yang mengapit akar kubik 2 dengan selisih 0.001. Hitung kubik keduanya untuk menunjukkan selang; kira-kira apakah salah satunya memiliki galat kubik <0.0005?
37. Buktikan bahwa tidak ada rasional berkuadrat 5 menggunakan eksponen prima; beri satu contoh akar kuadrat rasional.
38. Hitung $7!/5!$, $\binom92$, dan $\binom64$ tanpa mengalikan angka yang tidak diperlukan.
39. Buktikan $\binom83+\binom82=\binom93$ dengan formula, kemudian jelaskan secara interpretasi pilihan.
40. Temukan rasional di antara $-3/5$ dan $-7/12$, serta verifikasi kedua pertidaksamaan.

#### 11. Pembahasan latihan

**A1.** Tanda untuk $-3/4$ adalah tiga langkah $1/4$ ke kiri nol; $5/4$ satu langkah ke kanan dari 1; $7/4$ tiga langkah ke kanan dari 1. Jarak antarpenanda yang diminta berturut-turut $8/4=2$ dan $2/4=1/2$. Skala harus tetap.

**A2.** $3\frac{5}{12}=(36+5)/12=41/12$, dan $-2\frac79=-(18+7)/9=-25/9$. Tanda negatif meliputi bagian bulat dan pecahan sekaligus.

**A3.** $21\cdot55=1155$ dan $35\cdot33=1155$. Keduanya senilai, yakni 3/5.

**A4.** $225=3^2 5^2$, $375=3\cdot5^3$, FPB 75; hasil $-3/5$. $84=2\cdot42$, $126=3\cdot42$ sehingga hasil $-2/3$.

**A5.** $126/18=7$, jadi $m=77$. $35/5=7$, sehingga $n=84$. Kedua penyebut nonnol, jadi uji silang berlaku.

**A6.** Dari $7\cdot15=12m$, $m=105/12=35/4$ bukan bulat. Tidak mungkin.

**A7.** Setiap pembilang nol dikali penyebut nonnol tetap nol; uji silang dengan $0/1$ memberi kesamaan. Tidak ada pembagi nol.

**A8.** Misalnya $a=2,b=7,k=1$: $3/8\ne2/7$ karena $21\ne16$. Menambah sama bukan mengalikan sama.

**B9.** $(13-9+4)/17=8/17$. Penyebut tetap.

**B10.** $20=2^2\cdot5$, $30=2\cdot3\cdot5$, $8=2^3$, LCD 120. Hasil $(42+44-45)/120=41/120$.

**B11.** Penyebut bersama 45: $-35/45<-33/45$, sehingga $-7/9<-11/15$.

**B12.** Produk $-(2\cdot3^2)(7^2)(3\cdot5)/[(5\cdot7)(3^3)(2\cdot7)] = -1$. Pencoretan terjadi pada faktor dari keseluruhan produk.

**B13.** $(2/3)^5=32/243$, $(-3/4)^3=-27/64$. Pangkat ganjil dari bilangan negatif negatif.

**B14.** $(-21/32)(12/7)=-36/32=-9/8$. Cek dengan mengalikan hasil oleh pembagi memperoleh $-21/32$.

**B15.** Bagian atas $5/7$, bawah $1/2\ne0$, sehingga $(5/7)\cdot2=10/7$.

**B16.** Inversnya $-5/13$, $1/6$, tidak ada, dan $-1$. Hasil kali setiap pasangan yang sah adalah 1.

**B17.** Kalikan $ab=ac$ dengan invers $a^{-1}$, kemudian pengelompokan ulang. Bila $a=0$, $b=2,c=3$ menghasilkan kesetaraan $0=0$, tetapi $2\ne3$.

**B18.** Jika $x=0$ klaim terbukti. Jika $x\ne0$, kalikan $xy=0$ dengan invers; $y=0$. Kedua faktor tidak wajib nol, misalnya $0\cdot8=0$.

**B19.** $x=(7/12)(8/5)=56/60=14/15$. Cek $5(14/15)/8=14/24=7/12$.

**B20.** Batas $x\ne5$. $2(x+4)=3(x-5)$, sehingga $2x+8=3x-15$, $x=23$. Cek $27/18=3/2$.

**B21.** Domain melarang $x=-2$. Untuk $x\ne-2$, kalikan dengan $x+2$ memberi $x=-2$. Kandidat tunggal dilarang, jadi tidak ada solusi.

**C22.** $8.0067-2.0930+0.4820=(80067-20930+4820)/10000=6.3957$.

**C23.** $46\cdot35=1610$ dengan lima tempat desimal, $0.01610=0.0161$. Untuk pembagian, skala 1000 menghasilkan $0.72/24=0.03$. Cek $0.03\cdot0.024=0.00072$.

**C24.** $120056/10000=15007/1250$ setelah bagi 8. Penyebut hanya faktor 2 dan 5, pembilang bukan kelipatan salah satu.

**C25.** Sisa 7 menghasilkan digit 1 dan sisa 30; 300 dibagi 40 memberi digit 7 sisa 20; 200 memberi digit 5 sisa nol. Hasil $0.175$.

**C26.** $13/27=0.\overline{481}$, digit keempat 4, sehingga $\simeq0.481$.

**C27.** $80=2^4\cdot5$, berhenti. $15=3\cdot5$, tidak berhenti karena pembilang 4 tidak mempunyai faktor 3. $27/60=9/20$, berhenti.

**C28.** Jika $x=0.\overline{36}$, $100x-x=36$ sehingga $x=36/99=4/11$.

**C29.** $4.275\%$, $21.875\%$, dan $0.008/100=8/100000=1/12500$.

**C30.** $5/32=0.15625$, jadi $6.15625$. Tambahan $1/5$ dari $1/100$ adalah $0.002$, jadi $0.532$.

**C31.** Sisa 117, proporsi $117/180=0.65=65\%$. Basis $63/(35/100)=180$.

**C32.** $150\cdot1.2\cdot0.8=144$. Perubahan terhadap awal $(144-150)/150=-0.04=-4\%$. Kedua persen berturut-turut memiliki basis berbeda.

**D33.** Jika pembilang dan penyebut keduanya kelipatan 3, FPB magnitudonya paling sedikit 3, bertentangan dengan FPB 1. Karena penyebut positif, argumen berlaku juga bagi nol baku.

**D34.** Volume 162,108,72,48 liter pada ronde satu sampai empat. $48<60<72$, pertama kali di ronde empat.

**D35.** Faktor 5/4 menghasilkan kelipatan awal $1.25,1.5625,1.953125,2.44140625,3.0517578125$. Pertama kali melebihi tiga pada ronde lima. Jumlah diskret di sini diperlakukan sebagai model kontinu.

**D36.** $1.259^3=1.995616979$, $1.260^3=2.000376$. Kandidat atas mempunyai galat 0.000376 < 0.0005. Kedua bilangan mengapit akar kubik dengan jarak 0.001.

**D37.** Andaikan $(a/b)^2=5$. Maka $a^2=5b^2$; eksponen prima 5 di kiri genap, di kanan ganjil, bertentangan dengan keunikan faktorisasi. Contoh akar rasional: $\sqrt{121/64}=11/8$.

**D38.** $7!/5!=7\cdot6=42$. $\binom92=9\cdot8/2=36$. $\binom64=\binom62=6\cdot5/2=15$.

**D39.** $\binom83=56$, $\binom82=28$, $\binom93=9\cdot8\cdot7/6=84$. Memilih tiga dari sembilan dapat dilakukan dengan atau tanpa satu kartu khusus; masing-masing 28 dan 56 pilihan, tanpa penghitungan ganda.

**D40.** $-3/5=-72/120$, $-7/12=-70/120$, titik di antara adalah $-71/120$. Penyebut positif sama, dan $-72<-71<-70$.

#### 12. Evaluasi penguasaan tanpa kunci

Kerjakan dalam sesi lain. Buat alasan setiap kali mengubah suatu bentuk, bukan hanya hasil akhir.

1. Gunakan garis bilangan untuk menjelaskan mengapa $-10/8$ dan $-5/4$ berada di posisi yang sama.
2. Reduksi $-396/594$ dengan menunjukkan FPB; buktikan tidak ada bentuk baku lain.
3. Jelaskan mengapa $17/24$ tidak dapat ditulis dengan penyebut 50 dan pembilang bulat.
4. Selesaikan $-11/15+7/18-5/12$ dengan LCD, dan $(-14/25)(45/28)\div(3/10)$ dengan faktor.
5. Jelaskan perbedaan $a^{-1}$, $-a$ dan $1/(-a)$ jika $a=7/11$. Jelaskan mengapa keduanya (invers dan lawan) berbeda.
6. Buktikan pembatalan faktor nonnol pada persamaan, beserta penyangkal pembatalan faktor nol.
7. Temukan batas domain dan solusi $(2x-1)/(x+3)=3/5$; periksa pada bentuk awal.
8. Hitung $0.0063\cdot0.072$, $7.125/0.025$, dan $0.9305-0.872$ tanpa membulatkan.
9. Buktikan dengan faktor prima apakah $81/240$ memiliki desimal berhingga. Ubah $0.00175$ menjadi pecahan baku.
10. Jelaskan mengapa $2/19$ pasti berhenti atau berulang; putuskan mana dengan uji faktor penyebut. Bulatkan ke empat angka desimal.
11. Sebuah kuantitas turun 35% dari 480, lalu naik 35% dari nilai baru. Hitung nilai akhir dan perubahan relatif terhadap awal.
12. Sebuah model berkurang menjadi $3/4$ tiap periode dari 1024 unit. Tentukan periode pertama ketika kurang dari 300 unit.
13. Beri pembuktian tidak ada rasional berkuadrat 7, lalu temukan dua desimal positif yang mengapit akarnya dengan jarak 0.01.
14. Turunkan formula $\binom{10}3$ dari hitungan pemilihan berurutan, kemudian tunjukkan simetri dengan $\binom{10}7$.

Gerbang penguasaan: minimal 12 dari 14 benar; butir 2, 6, 7 dan 13 harus disertai alasan sah, dan butir 11 harus menggunakan basis yang tepat. Latih ulang konsep pembagi nol, kesetaraan, interval dan pembulatan bila masih keliru.

#### 13. Peta pengetahuan setelah pecahan

| Konsep | Apa yang membenarkannya? |
|---|---|
| Nama pecahan dan bilangan rasional | Definisi; kesetaraan silang memberi kriteria nilai |
| Bentuk baku | Teorema keberadaan melalui FPB dan keunikan melalui faktorisasi |
| Empat operasi | Definisi yang konsisten pada representasi senilai; hukum diturunkan dengan aritmetika bulat |
| Invers dan pembatalan | Keberadaan untuk nonnol; bukti keunikan melalui asosiativitas |
| Desimal dan persen | Konvensi nilai tempat dan konversi yang dibuktikan dengan pecahan |
| Berhenti atau berulang | Banyak kemungkinan sisa terbatas; uji berhenti dari faktor 2 dan 5 |
| Pertumbuhan/penyusutan | Akibat deduktif dari asumsi rasio tetap, bukan hukum empiris universal |
| Irasionalitas akar tertentu | Kontradiksi dengan bentuk baku atau faktorisasi prima |
| Akar dalam real | Keberadaan memerlukan sifat real yang dipelajari lebih lanjut |
| Faktorial dan koefisien binomial | Produk, konvensi produk kosong, dan argumen menghitung pilihan |

Bab 0.3 menutup seluruh materi aritmetika pecahan, desimal dan persen R2 §1.5–1.8. Ia juga mengajarkan sebagian besar konsep R1 §5–6. Setelah membaca seluruh kedua seksi R1 termasuk latihan, masih terdapat kewajiban cakupan yang secara sengaja akan diteruskan dalam Basic Math: kasus persamaan linear dan persamaan kuadrat sederhana dari R1 §5 hlm. 38–39 (Bab 1.3 dan 4.3), variasi model ambang penyusutan/pertumbuhan R1 §5 hlm. 41 (diperiksa lagi pada 1.3), dan identitas hasil bagi polinomial, pengurangan/penjumlahan ekspresi rasional, parametrik lingkaran serta model satuan, perjalanan, tiket, campuran pengenceran/penggantian/penguapan dan batas kapasitas pada R1 §6 hlm. 46–51 (1.3, 4.1–4.2, 6.3d dan 14.1). Karena latihan itu merupakan bagian kontrak, status lengkap R1 §5–6 pada ledger baru diberikan setelah unit terkait selesai. R2 §2.5 dan §3.6 tetap terbuka sampai review ekspresi dan sistem real selesai.

Kredit keseluruhan: [R1 Lang, Basic Mathematics, 1971, Bab 1 §5–6 hlm. 26–51](REFERENCES.md#r1), dengan batas §5 pada hlm. 26 sesudah latihan §4 dan akhir §6 hlm. 51 (hlm. 52 kosong); [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009/PDF 2010, §1.5–1.8, hlm. 18–40](REFERENCES.md#r2); [H8 dan H9](REFERENCES.md) untuk terminologi. Penjelasan, data angka, derivasi tambahan, tabel dan latihan orisinal.

### Bab 1.1 — Bahasa dan struktur aljabar

*From Mathematics to Machine & Graphics — Jilid I, Bab 1, Bagian 1 dari 3*

**Edisi mendalam.** Naskah orisinal Math-Machine. Bagian ini membahas bahasa dan objek aljabar. Bagian 2 akan membahas hukum operasi dan pembuktian ekuivalensi; Bagian 3 akan membahas penyelesaian persamaan linear, model, dan evaluasi bab utuh.

#### Pendahuluan: Mengapa kita membutuhkan aljabar?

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

##### 1.1 Tujuan pembelajaran dan prasyarat

Pada akhir bagian ini, kamu harus dapat:

1. membedakan objek matematika dari tulisan yang merepresentasikannya;
2. membedakan bilangan, tanda, variabel, nilai, konstanta, dan parameter;
3. membaca ekspresi yang mengandung kurung dan perintah operasi secara struktural;
4. membedakan suku dari faktor serta menjelaskan koefisien;
5. mengevaluasi ekspresi dengan substitusi sah;
6. membedakan ekspresi, persamaan, dan identitas;
7. menyatakan mengapa kesamaan hasil pada satu contoh tidak cukup untuk menyatakan dua ekspresi ekuivalen.

Prasyarat: [Bab 0.1 — bilangan bulat](books/basic-math/ch00-01-numbers.md), diikuti bagian fondasi 0.2–0.3 untuk perkalian, pembagian, pecahan dan desimal. Kamu perlu mengenali operasi tambah, kurang, kali, bagi, pecahan sederhana, dan bilangan negatif. Bila belum lancar, tidak masalah: kotak remedial dan contoh dalam bab ini akan menunjukkan kembali bagian yang dipakai. Belum diperlukan koordinat dua dimensi, kalkulus, bahasa C, atau pengetahuan compiler.

**Tes prasyarat singkat.** Kerjakan tanpa kalkulator. (a) 7 + (−4); (b) 3 × 8; (c) 20 ÷ 5; (d) 1/2 + 1/4. Hasilnya masing-masing 3, 24, 4, dan 3/4. Jika ada satu yang belum dipahami, tanyakan alasannya dan gunakan latihan remedial di bagian operasi berikutnya. Ini pemeriksaan awal, bukan ujian kelulusan.

#### 1.2 Objek dan representasi

*Kredit akademik bagian ini:* [R1, Foreword hlm. ix–xii](REFERENCES.md#r1), tentang penalaran dari dasar dan hubungan aplikasi; contoh representasi adalah pengembangan orisinal.

##### Kartu istilah — bilangan, numeralia, simbol, representasi, abstraksi

- **Bilangan (number):** objek matematika yang dapat menyatakan jumlah, ukuran, atau posisi; kata *number* sampai ke bahasa Inggris melalui bahasa Prancis dan Latin *numerus*. Bilangan tiga bukan bantalan fisik di meja dan bukan tinta berbentuk “3”. Kita bisa menyatakan jumlah tiga benda berbeda dengan bilangan yang sama.
- **Numeralia atau lambang bilangan (numeral):** tulisan yang menyatakan bilangan. Berasal dari keluarga kata Latin *numerus*; “3”, “III”, dan “tiga” adalah representasi berbeda dari bilangan yang sama dalam konteks ini.
- **Simbol (symbol):** tanda yang dipakai untuk menyatakan sesuatu; terkait kata Yunani *symbolon*, tanda atau pengenal. Simbol belum bermakna tanpa kesepakatan penafsiran.
- **Representasi (representation):** cara menyatakan objek dalam bentuk yang dapat kita gunakan. Kata ini berhubungan dengan *represent*, menghadirkan atau menyatakan kembali. Representasi 1/2 dan 0,5 menunjuk nilai yang sama tetapi mempunyai bentuk berbeda.
- **Abstraksi (abstraction):** berasal dari Latin *abstrahere*, dengan gagasan menarik atau memisahkan sesuatu. Dalam matematika, kita mengambil sifat relevan dari berbagai objek sambil mengabaikan detail yang tidak diperlukan. Abstraksi bukan berarti kabur; ia justru membatasi apa yang sedang kita bahas.

Bayangkan tiga buah apel, tiga lampu, dan tiga karakter. Tidak ada kesamaan material, bentuk, atau tujuan di antara benda-benda itu. Tetapi jika kita hanya tertarik pada jumlah, ketiganya memiliki sifat yang sama: banyaknya adalah tiga.

Di sini kita melakukan abstraksi. Kita tidak mengatakan apel identik dengan lampu. Kita hanya mengatakan jumlahnya sama. Kita mengambil satu aspek tertentu dari situasi dan menanggalkan aspek lain.

Inilah mengapa matematika dapat digunakan pada banyak bidang. Operasi 3 + 2 tidak memerlukan benda yang sama, selama penafsiran jumlahnya sesuai. Tiga apel ditambah dua apel menjadi lima apel. Tiga apel ditambah dua lampu menjadi lima benda, tetapi bukan lima apel. Kita perlu mengatakan jenis objek yang sedang dihitung.

Konsep ini penting bagi engineer. Tiga meter ditambah dua meter menjadi lima meter. Tiga meter ditambah dua detik tidak menghasilkan “lima meter”. Walaupun tulisannya menggunakan angka, objek dengan satuan berbeda tidak otomatis dapat dijumlahkan.

##### Perbedaan antara nama dan objek

Tulislah empat bentuk berikut:

```math
4,\qquad 2+2,\qquad 8/2,\qquad 3+1
```

Empat bentuknya berbeda. Nilai matematis masing-masing adalah bilangan 4. Bila kita hanya tertarik pada nilai, bentuknya bisa saling menggantikan tanpa mengubah hasil perhitungan.

Namun bentuknya tetap penting. Misalnya kita ingin mengetahui apakah suatu tulisan memuat pembagian. “8/2” memuat pembagian; “4” tidak. Jadi pertanyaan tentang bentuk berbeda dari pertanyaan tentang nilai.

Ini akan muncul kembali ketika kita membuat compiler: ada perbedaan antara struktur teks program dan makna programnya. Untuk sekarang, jangan menghafal tahap-tahap compiler. Ingat satu ide ini: **dua representasi yang berbeda dapat memiliki makna yang sama**.

##### Bagaimana kita mengetahui dua bentuk itu sama?

Kita dapat menggunakan arti penjumlahan dan pembagian yang sudah ditetapkan di dalam sistem bilangan. Dari definisi operasi, 2 + 2 menghasilkan 4 dan pembagian 8 dengan 2 juga menghasilkan 4. Kita tidak memerlukan observasi tentang dunia fisik untuk membuktikan kesamaan itu.

Tetapi kalimat “adegan game memiliki 4 karakter” berbeda. Itu adalah klaim tentang keadaan dunia game. Kita harus memeriksa state yang sebenarnya. Matematika memberi cara menalar jumlah; ia tidak dengan sendirinya memberi tahu berapa banyak karakter yang ada.

Pisahkan sejak sekarang:

- Klaim matematis: 2 + 2 = 4.
- Klaim observasi: empat karakter benar-benar ada dalam suatu adegan.
- Asumsi pemodelan: masing-masing objek dekoratif terdiri dari 120 segitiga.

Jika model matematis menghasilkan angka yang salah karena asumsi tentang objek salah, bukan berarti hukum penjumlahannya salah.

###### Latihan pikir 1

Apakah tanda “1”, “I” (angka Romawi), dan “satu” merupakan tiga bilangan berbeda? Tidak. Pada penafsiran normal yang disebutkan, ketiganya menyatakan bilangan yang sama. Tetapi tiga tulisan itu merupakan tiga representasi berbeda. Mengubah tulisan belum tentu mengubah objek yang ditulis.

#### 1.3 Dari satu nilai ke keluarga nilai

*Kredit akademik:* [R2, §4.2–4.3, hlm. 198–210](REFERENCES.md#r2), dari hubungan simbol, nilai, dan evaluasi. Pembahasan parameter/domain dan konteks engineering dikembangkan di naskah ini.

##### Kartu istilah — variabel, konstanta, unknown, parameter, nilai, domain

**Variabel (variable).** Berasal dari Latin *variābilis*, sesuatu yang dapat berubah, berhubungan dengan *variāre*. [Merriam-Webster](https://www.merriam-webster.com/dictionary/variable). Pada aljabar, simbol seperti x dapat mewakili salah satu nilai dari kumpulan yang diizinkan. “Dapat berubah” bukan berarti ia harus bergerak terhadap waktu. Ia bisa mewakili satu bilangan yang belum diketahui.

**Konstanta (constant).** Berasal dari Latin *constare*, berdiri teguh atau tetap. [Merriam-Webster](https://www.merriam-webster.com/dictionary/constant). Konstanta adalah kuantitas yang diperlakukan tetap selama pembahasan tertentu. Angka 5 jelas tetap. Huruf c juga dapat menjadi konstanta jika kita telah menetapkan c = 5.

**Besaran yang tidak diketahui (unknown).** Istilah Inggris merupakan negasi “known”, yang diketahui. Unknown adalah peran simbol yang nilainya ingin kita temukan dengan syarat tertentu. Simbol x dalam x + 4 = 10 merupakan unknown.

**Parameter (parameter).** Unsur *para-* berkaitan dengan “di samping” dan *metron* dengan ukuran dalam bahasa Yunani; arti teknis modern adalah nilai yang mengatur suatu keluarga ekspresi atau model. Parameter boleh berubah antar kasus, tetapi diperlakukan tetap ketika satu kasus sedang dibahas. Makna matematis ini tidak selalu identik dengan parameter fungsi di pemrograman.

**Nilai (value).** Berhubungan dengan Latin *valere*, mempunyai kekuatan atau nilai. Dalam bab ini nilai adalah objek hasil penafsiran suatu simbol atau ekspresi; bukan besaran kebermanfaatan ekonomi.

**Domain.** Kata domain berhubungan dengan gagasan wilayah kekuasaan, melalui Prancis/Latin *dominium*. Domain suatu ekspresi adalah kumpulan nilai yang diizinkan untuk masuk sehingga semua operasi yang dinyatakan mempunyai makna; definisi fungsi yang lebih formal dipelajari dalam Bab 5. Domain bukan nama folder atau alamat internet dalam konteks matematika.

##### Variabel bukan kotak ajaib yang berubah sesuka hati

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

##### Variabel mempunyai beberapa peran

| Situasi | Penulisan | Peran simbol |
|---|---|---|
| Nilai tertentu belum diketahui | x + 7 = 12 | x adalah unknown |
| Keluarga perhitungan | 2n + 1 | n adalah masukan yang dapat dipilih |
| Hubungan dua kuantitas | d = 3t | t dan d saling terkait sesuai model |
| Rumus dengan faktor tetap | d = vt, v ditetapkan 3 | t berubah, v parameter tetap |
| Klaim umum | a + b = b + a | a dan b mewakili sembarang bilangan pada domain yang disepakati |

Huruf tidak menentukan peran. Kita bisa memilih t sebagai unknown, x sebagai konstanta, atau n sebagai parameter. Konvensi nama membantu komunikasi, tetapi definisi menentukan arti.

##### Apa yang diizinkan sebagai nilai?

Kembali ke contoh jumlah objek n. Apakah n = 2,5 diizinkan? Biasanya tidak jika kita menghitung objek utuh. Apakah n = −4 diizinkan? Tidak sebagai banyaknya objek fisik. Maka domain yang wajar adalah bilangan cacah: 0, 1, 2, 3, dan seterusnya.

Jika variabel menyatakan jarak relatif terhadap titik asal, −4 justru mungkin: ia dapat menunjukkan lokasi empat meter ke arah yang dinyatakan negatif. Jika variabel menyatakan waktu yang berlalu sejak permainan mulai, waktu negatif biasanya tidak masuk model tersebut.

Angka yang sama dapat masuk dalam model tertentu dan tidak dalam model lain. Kita tidak menentukan domain hanya dari bentuk huruf.

Ekspresi berikut mempunyai batas matematis tambahan:

```math
\frac{12}{x}
```

Jika x = 0, kita harus membagi 12 dengan nol. Pembagian menanyakan bilangan q yang memenuhi 0 × q = 12. Tetapi 0 kali bilangan apa pun adalah 0. Tidak ada q yang memenuhi persamaan itu. Karena itu x = 0 tidak termasuk domain ekspresi tersebut jika kita bekerja dengan bilangan real.

Satu peringatan: kalkulator atau komputer mungkin mengembalikan error, infinity, atau bentuk lain untuk pembagian tertentu tergantung aturan implementasi. Itu tidak mengubah definisi pembagian pada bilangan real yang sedang kita gunakan.

###### Contoh lengkap 1 — anggaran segitiga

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

#### 1.4 Ekspresi dan struktur operasinya

*Kredit akademik:* [R2, §4.2.2, hlm. 198](REFERENCES.md#r2), definisi ekspresi. Uraian struktur terluar dan pohon operasi adalah tambahan orisinal.

##### Kartu istilah — ekspresi, operasi, operand, evaluasi, notasi

**Ekspresi (expression).** Berasal dari keluarga kata *express*, menyatakan atau mengeluarkan makna dalam bentuk tertentu. Dalam aljabar awal, ekspresi adalah bilangan, simbol variabel, atau gabungan bermakna dengan operasi yang dapat dievaluasi pada masukan yang sah. Misalnya 5, x, x + 5, dan 2(x + 5). Suatu ekspresi tidak wajib mempunyai tanda sama dengan.

**Operasi (operation).** Berhubungan dengan Latin *operari*, bekerja. Operasi adalah aturan yang menerima objek masukan lalu menentukan objek keluaran. Penjumlahan dan perkalian adalah dua contoh.

**Operand.** Bentukan teknis dari *operate* dengan akhiran yang menunjuk sesuatu yang dikenai operasi. Pada a + b, a dan b adalah operand penjumlahan. Arti etimologis lengkap lintas bahasa akan ditelusuri lebih jauh pada jilid compiler; arti teknis ini yang kita perlukan sekarang.

**Evaluasi (evaluation).** Dari keluarga kata *value*: menentukan nilai. Dalam konteks ini, evaluasi mengganti variabel dengan nilai yang diperbolehkan lalu menghitung operasi sesuai struktur ekspresi.

**Notasi (notation).** Berhubungan dengan Latin *nota*, tanda. Notasi adalah sistem penulisan yang memungkinkan ide dinyatakan secara ringkas. Tanda kurung dan tanda operasi adalah bagian dari notasi; tidak semua tanda memiliki arti universal.

##### Ekspresi tidak sama dengan instruksi yang harus langsung diselesaikan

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

##### Membaca dari struktur terluar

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

##### Tanda kurung dan urutan operasi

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

#### 1.5 Suku, faktor, koefisien, dan eksponen

*Kredit akademik:* [R2, §4.2.3–4.2.14, hlm. 198–202](REFERENCES.md#r2), khususnya pembedaan suku dan faktor, koefisien, serta pangkat.

##### Kartu istilah — suku, faktor, produk, koefisien, eksponen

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

##### Menentukan suku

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

##### Koefisien relatif terhadap fokus

Ekspresi 7ax dapat dibaca sebagai 7 × a × x. Jika kita memilih ax sebagai bagian yang dipelajari, koefisien numeriknya 7. Jika kita mempelajari perubahan terhadap x sambil menganggap a tetap, koefisien x adalah 7a. Jika kita mempelajari a dengan x tetap, koefisien a adalah 7x.

Dalam bentuk 7x² + 4x − 1, bila x adalah variabel utama, koefisien x² adalah 7, koefisien x adalah 4, dan suku konstan adalah −1.

Mengapa kita peduli? Karena informasi koefisien suatu bentuk akan memberi kita cara membaca hubungan. Nanti dalam y = mx + b, angka m akan berkaitan dengan perubahan y per satu perubahan x. Tapi untuk saat ini cukup pahami bahwa pengali menentukan berapa banyak kontribusi dari bagian lain.

##### Kesalahan khas: pembatalan suku seperti pembatalan faktor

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

#### 1.6 Substitusi: memberikan nilai pada simbol

*Kredit akademik:* [R2, §4.3.3–4.3.5, hlm. 207–209](REFERENCES.md#r2), penilaian numerik melalui substitusi; semua soal di sini ditulis ulang secara mandiri.

##### Kartu istilah — substitusi dan tanda negatif

**Substitusi (substitution).** Berhubungan dengan Latin *substituere*, menempatkan sesuatu sebagai pengganti. Dalam evaluasi, substitusi berarti menggantikan setiap kemunculan simbol dengan nilai yang telah ditetapkan sesuai penafsirannya. Penggantian tidak boleh berubah-ubah di tengah ekspresi.

Tanda minus mempunyai dua pemakaian yang perlu dibedakan. Dalam 7 − 3, tanda minus menyatakan operasi pengurangan. Dalam −3, tanda minus menyatakan lawan penjumlahan dari 3. Istilah *minus* berasal dari Latin yang berkaitan dengan “kurang” atau “lebih sedikit”. Kurung membantu menentukan apakah tanda negatif melekat pada suatu nilai atau apakah operasi pengurangan dilakukan di tingkat lain.

###### Contoh 5 — substitusi dengan nilai negatif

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

###### Contoh 6 — dua simbol, nilai yang sama

Evaluasi xy + x ketika x = 2 dan y = 2.

```math
(2)(2)+2=4+2=6
```

Tidak ada larangan bahwa dua variabel berbeda kebetulan memperoleh nilai sama. Simbol berbeda hanya berarti kita tidak memaksakan nilainya sama dalam semua kasus.

###### Contoh 7 — mengevaluasi dengan pecahan

Evaluasi (3/2)a − 1/4 ketika a = 1/2.

```math
\frac32\cdot\frac12-\frac14
=\frac34-\frac14
=\frac24=\frac12
```

Alasannya: perkalian pecahan dapat dihitung dengan mengalikan pembilang dan penyebut, lalu pengurangan pecahan dengan penyebut sama dilakukan pada pembilang. Jika aturan pecahan belum lancar, ulangi operasi ini dengan gambar satu persegi yang dibagi menjadi empat bagian. Tiga bagian dikurangi satu bagian menyisakan dua dari empat, yaitu setengah.

###### Contoh 8 — kapan substitusi tidak menghasilkan nilai

Evaluasi 5/(x − 2) dengan x = 2.

Setelah substitusi, penyebutnya 2 − 2 = 0. Kita tidak dapat membagi 5 dengan 0 dalam bilangan real. Maka jawaban yang benar bukan 0 atau 5, melainkan **tidak terdefinisi untuk x = 2**.

#### 1.7 Tanda sama dengan sebagai hubungan

*Kredit akademik:* [R2, §4.3.2, hlm. 207](REFERENCES.md#r2), definisi persamaan. [H2, MacTutor](REFERENCES.md#h2) memberi sumber riwayat simbol kesamaan.

##### Kartu istilah — kesamaan, persamaan, identitas, ekuivalensi, proposisi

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

##### Relasi kesamaan yang dapat diandalkan

Untuk bilangan real, kesamaan memiliki tiga sifat mendasar. Kita namai dan artikan satu per satu.

- **Refleksif (reflexive),** dari keluarga kata yang bermakna membengkok kembali: a = a.
- **Simetris (symmetric),** berakar pada Yunani mengenai ukuran sepadan: jika a = b, maka b = a.
- **Transitif (transitive),** berakar pada Latin *transire*, melintasi: jika a = b dan b = c, maka a = c.

Contoh transitif: jika 12/3 = 4 dan 4 = 2 + 2, maka 12/3 = 2 + 2.

Dari sifat transitif kita boleh menulis rantai 2 + 3 = 5 = 10/2. Semuanya menyatakan nilai yang sama.

Tulisan 4 + 2 = 6 × 3 = 18 justru salah. Sisi tengah 6 × 3 bernilai 18, sedangkan awal 4 + 2 bernilai 6. Tanda = dalam rantai harus benar bagi setiap pasangan yang disambungkan. Jika maksudnya menambahkan operasi lanjutan, tulis dua kalimat: 4 + 2 = 6, kemudian hasil 6 dikalikan 3 menjadi 18. Jangan jadikan tanda = sebagai tanda “lanjut ke langkah berikut”.

##### Identitas versus persamaan kondisi

Pertimbangkan dua klaim:

1. x + 7 = 12.
2. x + 7 = 7 + x.

Untuk x = 5, kedua klaim benar. Untuk x = 0, klaim pertama salah, sedangkan klaim kedua benar.

Klaim pertama tidak berlaku untuk semua x; ia memiliki kondisi tertentu. Klaim kedua berlaku untuk semua x real karena hukum penjumlahan membolehkan kedua operand dipertukarkan. Hukum itu akan dijelaskan pada Bagian 2.

Kita belum membuktikan semua hukum aritmetika dari aksioma bilangan real. Di tingkat ini, kita menyatakan dengan jelas aturan aritmetika yang dipakai, memeriksa makna dan konsekuensinya, kemudian baru membangun pembuktian yang menggabungkannya.

##### Bentuk berbeda, nilai sama, domain sama?

Bandingkan E = x/x dan F = 1. Untuk x = 3, E dan F sama-sama 1. Untuk x = −8, keduanya juga 1. Untuk x = 0, E tidak mempunyai nilai sedangkan F mempunyai nilai 1.

Kesimpulannya harus spesifik: keduanya setara pada domain bilangan real selain nol. Kita tidak berhak menyatakan bahwa keduanya identik sebagai ekspresi pada semua bilangan real tanpa menyebut batas domain. Ini bentuk pertama ketelitian yang kelak diperlukan ketika compiler menyederhanakan operasi.

#### 1.8 Catatan epistemologi: mengapa contoh dan bukti berbeda?

*Kredit inspirasi pedagogis:* [R1, Foreword hlm. xi](REFERENCES.md#r1) membedakan penguasaan komputasi dari pemahaman bukti. Argumen dan contoh di sini dikembangkan orisinal.

Ada dua cara memperoleh keyakinan yang sering tercampur saat belajar matematika.

Cara pertama adalah mencoba nilai. Misalnya kamu ingin mengetahui apakah 2(x + 4) = 2x + 8. Coba x = 0, x = 1, x = −3. Ketiga hasilnya sama. Ini memberi alasan yang bagus untuk memeriksa lebih lanjut; belum membuktikan bahwa hasilnya sama untuk seluruh bilangan real.

Cara kedua adalah menggunakan aturan yang berlaku secara umum. Kita akan belajar bahwa perkalian 2 terhadap penjumlahan x + 4 dapat dibagikan kepada kedua suku. Karena 2 × 4 = 8, kedua bentuk mewakili nilai sama untuk setiap x real. Ini memberi argumen yang meliputi semua kasus yang dinyatakan oleh domain.

Jika kamu menemukan satu x sah yang jelas menyebabkan dua sisi berbeda, klaim universal sudah runtuh. Kita menyebutnya **contoh penyangkal (counterexample)**: gabungan kata *counter-* (melawan) dan *example* (contoh). Contoh penyangkal bukan contoh kesalahan pengukuran atau kasus di luar definisi; ia harus benar-benar memenuhi kondisi klaim yang ditolak.

Misalnya klaim “x² = 2x untuk setiap x real”. Dengan x = 3, x² = 9 dan 2x = 6. x = 3 termasuk domain. Karena 9 ≠ 6, klaim universal salah.

Klaim lainnya berbunyi “x/x = 1 untuk setiap x real selain nol”. Mengambil x = 0 bukan counterexample: nol dikeluarkan secara eksplisit dari domain. Syarat adalah bagian dari klaim.

Sikap ini akan kita bawa sepanjang seri ini: jangan bertanya hanya apakah sebuah jawaban terlihat benar. Tanyakan jenis klaimnya, kondisi yang diasumsikan, bukti yang diperlukan, dan kasus yang bisa menyangkalnya.

#### 1.9 Laboratorium tanpa kode: membaca model sebuah scene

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

#### 1.10 Latihan bertingkat

Kerjakan dengan menulis alasan, bukan hanya angka. Semua soal merupakan latihan orisinal untuk naskah ini. Pertanyaan penilaian terpisah di akhir.

##### A — Membaca objek, simbol, dan perannya

1. Apakah tulisan 6, 2 × 3, dan 12/2 harus dianggap bilangan berbeda? Jelaskan.
2. Dalam model P = 40 + 12n, dengan n jumlah objek, identifikasi variabel, konstanta, koefisien, dan domain n yang wajar.
3. Dalam q = ab, jika a ditetapkan 2 pada satu percobaan dan b berubah, manakah parameter dan variabel masukan?
4. Jelaskan mengapa x+x tidak boleh dievaluasi dengan x pertama 2 dan x kedua 5 dalam satu konteks biasa.
5. Mana yang benar untuk jumlah objek utuh: n boleh bernilai −3, 0, 2,5, dan 4? Jelaskan pilihanmu.

##### B — Struktur ekspresi

6. Hitung 24 ÷ 6 × 3. Tuliskan pengelompokan yang membuat hasil itu benar.
7. Bandingkan 9 − 5 − 2 dengan 9 − (5 − 2).
8. Pada 4a - 7b + 3, tentukan suku-suku pada tingkat terluar.
9. Pada −6x²y, tulis salah satu pemecahan faktor. Tentukan koefisien x²y.
10. Pada 5(x − 7) + 2, sebutkan suku terluar dan suku dalam kurung.
11. Untuk 9ab, tentukan koefisien ab dan koefisien b bila a diperlakukan tetap.
12. Dengan x = 3, bandingkan 4x dan x⁴. Apakah keduanya identitas?

##### C — Evaluasi

13. Hitung 7u − 2 jika u = −3.
14. Hitung −2(x + 5) + 3 jika x = 1.
15. Hitung 3a² − 4b ketika a = −2, b = −1.
16. Hitung (1/2)x + 3/4 untuk x = 1/2.
17. Evaluasi 9/(t − 3) ketika t = 5 dan ketika t = 3.
18. Hitung 2(3z + 1) − 5 ketika z = 4. Beri tanda kurung pada struktur operasi.

##### D — Alasan dan penerapan

19. Tentukan apakah x² = 3x berlaku untuk semua x real. Jika tidak, berikan contoh penyangkal.
20. Apakah x/x = 1 identitas pada seluruh bilangan real? Nyatakan domain yang tepat.
21. Perbaiki rantai 8 − 3 = 5 + 4 = 9 tanpa mengubah urutan operasi yang dimaksud.
22. Model T = 200 + 75n menyatakan jumlah segitiga. Hitung T untuk n = 0, 3, dan 10.
23. Jika anggaran T adalah 760 segitiga pada model soal 22, tentukan n maksimum dengan memeriksa dua nilai berurutan pada batas.
24. Jelaskan dengan contoh mengapa mengetahui jumlah segitiga tidak selalu cukup untuk menyimpulkan jumlah objek bila objek memiliki koefisien geometri berbeda.

#### 1.11 Pembahasan latihan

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

#### 1.12 Evaluasi penguasaan bagian pertama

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

#### Ringkasan dan jembatan

- Satu objek matematis dapat memiliki banyak representasi.
- Variabel mewakili nilai yang diizinkan, bukan huruf yang bebas diganti secara tidak konsisten.
- Struktur ekspresi menentukan operasi mana yang mengikat bagian tertentu.
- Suku dijumlahkan; faktor dikalikan. Koefisien mengalikan bagian tertentu.
- Substitusi mengevaluasi ekspresi; persamaan menyatakan hubungan.
- Kesamaan harus dibaca sebagai hubungan dua nilai; identitas harus berlaku pada setiap anggota domain yang dinyatakan.
- Contoh dapat membangun intuisi dan menolak klaim universal yang keliru; bukti umum memerlukan dasar yang lebih kuat.
- Model matematis membutuhkan penafsiran, asumsi, domain, dan satuan yang jelas.

Bagian 2 akan menjawab pertanyaan yang sekarang muncul: kapan dua ekspresi benar-benar boleh diubah tanpa mengubah nilai? Kita akan membangun komutativitas, asosiativitas, distributivitas, identitas dan invers, penyederhanaan serta faktorisasi dari alasan yang eksplisit. Bagian 3 membawa kita ke persamaan ekuivalen dan penyelesaian linear lengkap.

#### Rujukan dan catatan metode

Bacaan utama yang diperiksa dari buku referensi:

- Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971, Foreword hlm. ix–xii dan daftar isi hlm. xiii–xv (PDF halaman 9–15). Penerapan pedagogis di sini: satukan komputasi dan penalaran, perkenalkan aplikasi geometri/engineering sejak awal, dan bedakan teknik dari alasan mengapa teknik benar.
- Wade Ellis dan Denny Burzynski, *Elementary Algebra*, Connexions, 2010; §4.2 hlm. 198–202 dan §4.3 hlm. 206–210 (PDF halaman 206–210 dan 214–218). Rujukan untuk ruang lingkup ekspresi, perbedaan suku-faktor, koefisien, dan evaluasi persamaan. Koleksi menyatakan lisensi CC BY 2.0 pada halaman hak cipta; naskah ini tetap terdiri dari uraian dan latihan orisinal, bukan reproduksi bab referensi.
- MacTutor History of Mathematics, [Al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/), [sejarah notasi operasi](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/), [sejarah simbol relasi](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/relation/) dan [sejarah matematika secara umum](https://mathshistory.st-andrews.ac.uk/HistTopics/History_overview/).
- Merriam-Webster, entri [variable](https://www.merriam-webster.com/dictionary/variable), [constant](https://www.merriam-webster.com/dictionary/constant), [expression](https://www.merriam-webster.com/dictionary/expression), dan [equation](https://www.merriam-webster.com/dictionary/equation); asal leksikal lain dibahas sebagai akar kata dan bukan atribusi tentang siapa yang menciptakan istilah teknis pertama.

Catatan editorial: Lang dan Ellis/Burzynski dipakai untuk menilai kelengkapan materi dan urutan pedagogis; skenario rendering, contoh hitung, pemaparan epistemologi, latihan, dan evaluasi dikembangkan baru untuk kurikulum Math-Machine.

[Lanjut ke Bab 1.2](books/basic-math/ch01-02-operation-laws.md) · [Kurikulum induk](CURRICULUM.md)

### Bab 1.2 — Hukum operasi, kesetaraan, dan pembuktian aljabar

*Jilid I: Aljabar Dasar & Precalculus. Bab 1, bagian 2 dari 3.*

[Baca bagian sebelumnya](books/basic-math/ch01-01-language.md) · [Kembali ke kurikulum](CURRICULUM.md)

#### Pendahuluan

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

#### 1. Tujuan penguasaan dan pemeriksaan awal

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

#### 2. Dari aturan permainan ke teorema

*Kredit akademik:* [R1, Bab 1 §2, hlm. 8–11](REFERENCES.md#r1) dan [R2, §2.4.1–2.4.2, hlm. 63](REFERENCES.md#r2), tentang dasar penalaran operasi dan ketertutupan.

##### 2.1 Kamus istilah sebelum abstraksi

**Aksioma (axiom).** Dari Yunani axiōma, sesuatu yang dianggap patut atau diterima. Dalam pembahasan matematika, aksioma adalah pernyataan dasar yang diterima dalam sistem yang sedang digunakan. Aksioma bukan dugaan yang boleh diabaikan sesuka hati; ia menentukan struktur yang ingin kita pelajari.

**Definisi (definition).** Berhubungan dengan Latin definire, menetapkan batas. Definisi menyatakan apa yang dimaksud dengan suatu objek atau istilah. Misalnya kita mendefinisikan pembagian bilangan real dengan bilangan nonnol sebagai perkalian dengan invers perkalian pembagi.

**Teorema (theorem).** Berkaitan dengan Yunani theōrēma, sesuatu yang ditinjau atau direnungkan. Di sini teorema adalah klaim matematis yang dibuktikan mengikuti definisi, asumsi, dan hasil sebelumnya. Tidak setiap teorema harus sulit.

**Bukti (proof).** Istilah Inggris proof berhubungan dengan prove, yang pada akhirnya berkaitan dengan Latin probare, menguji atau menunjukkan kebenaran. Bukti matematika adalah rantai alasan yang memaksa kesimpulan jika premisnya benar. Ia berbeda dari daftar hasil percobaan.

**Derivasi (derivation).** Dari keluarga Latin derivare, mengalirkan dari suatu sumber. Dalam matematika, derivasi ialah urutan langkah penalaran yang memperoleh bentuk atau hasil dari dasar yang sudah diterima. Istilah ini tidak sama dengan derivative, turunan dalam kalkulus.

**Himpunan (set).** Dalam arti dasar, set adalah kumpulan objek yang ditentukan dengan jelas. Kata Inggris set mempunyai banyak arti dan riwayat yang berbeda; asal teknis historis penggunaannya sebagai istilah teori himpunan belum ditelusuri di bagian ini. Kita hanya memerlukan gagasan kumpulan nilai.

**Tertutup (closure).** Dari keluarga kata close, menutup. Suatu kumpulan tertutup terhadap operasi tertentu jika setiap masukan yang sah dari kumpulan itu menghasilkan objek yang tetap berada dalam kumpulan tersebut. Ini bukan closure pada bahasa pemrograman, yang akan kita pelajari kemudian.

Bila kita menggunakan kata “sistem bilangan real” dalam bagian ini, kita membicarakan kumpulan bilangan yang mencakup bilangan bulat, pecahan, dan bilangan seperti akar 2. Konstruksi rinci bilangan real, sifat urutannya, dan notasi himpunan akan dikembangkan dalam Bab 2. Untuk saat ini, kita menerima aturan penjumlahan dan perkalian real sebagai landasan kerja.

##### 2.2 Mengapa matematika memerlukan titik awal?

Jika seorang siswa diminta membuktikan setiap klaim, ia dapat terus bertanya: apa alasan dari alasan itu? Dan apa alasan dari alasan sebelumnya?

Sebuah sistem pembuktian memerlukan titik awal. Dalam bagian ini, beberapa hukum penjumlahan dan perkalian diterima sebagai sifat dasar bilangan real. Kita tidak akan berpura-pura membuktikan semua hukum itu dari nol dengan satu gambar kotak atau beberapa angka.

Kita akan melakukan tiga jenis pekerjaan:

1. **Definisi:** menetapkan arti suatu istilah. Misalnya lawan dari a ditulis −a dan memenuhi a + (−a) = 0.
2. **Aturan dasar:** menyatakan sifat yang kita terima untuk operasi bilangan real, misalnya komutativitas penjumlahan.
3. **Teorema:** menunjukkan hasil lain dengan menggunakan definisi dan sifat dasar, misalnya −(−a) = a.

Bila kamu melihat gambar dua kotak berisi benda-benda yang berbeda, kamu sedang memperoleh intuisi tentang penjumlahan. Gambar tertentu membantu pemahaman, tetapi tidak membuktikan hukum untuk semua bilangan real, terutama bilangan negatif atau bilangan yang tak bisa dihitung sebagai jumlah benda utuh.

Yang akan menjadi bukti adalah rangkaian alasan sesuai sistem yang kita tetapkan. Dalam kalkulus nanti, perbedaan ini akan menjadi jauh lebih penting: grafik yang terlihat mulus tidak membuktikan kekontinuan atau adanya turunan di setiap titik.

##### 2.3 Ketertutupan: apakah hasil masih berasal dari sistem yang sama?

Ambil bilangan bulat 4 dan −7. Hasil penjumlahannya −3, dan hasil perkaliannya −28. Keduanya juga bilangan bulat.

Tetapi hasil pembagian 4 dengan 7 adalah 4/7, bukan bilangan bulat. Maka kumpulan bilangan bulat tertutup terhadap penjumlahan dan perkalian, tetapi tidak tertutup terhadap pembagian biasa.

Bilangan cacah 0, 1, 2, dan seterusnya tertutup terhadap tambah dan kali. Namun 3 − 8 = −5 tidak termasuk bilangan cacah. Kita harus memperluas sistem bilangan bila ingin menampung hasil itu.

Dalam bilangan real:

- Penjumlahan dan perkalian dua bilangan real memberi bilangan real.
- Pengurangan dua bilangan real memberi bilangan real.
- Pembagian a/b memberi bilangan real bila a dan b real serta b bukan nol. Pembagian dengan nol tidak termasuk operasi yang sah pada bilangan real.

Jadi ketertutupan selalu ditanyakan relatif terhadap suatu kumpulan dan suatu operasi.

**Jembatan komputasional.** Jika sebuah bahasa pemrograman memakai bilangan bulat dengan lebar bit tertentu, ia tidak otomatis mempunyai seluruh sifat bilangan bulat tak terbatas yang kita pelajari. Ada batas representasi dan aturan overflow tertentu. Notasi x + y di buku matematika tidak sama dengan semua implementasi operator + di komputer. Jangan mengambil teorema dari satu sistem lalu menggunakannya di sistem lain tanpa menyatakan kesesuaiannya.

#### 3. Komutativitas: urutan operand

*Kredit akademik:* [R1, Bab 1 §2–3, hlm. 8–9, 14](REFERENCES.md#r1); [R2, §2.4.3–2.4.5, hlm. 63–64](REFERENCES.md#r2); [H3](REFERENCES.md#h3) untuk terminologi historis.

##### 3.1 Istilah dan definisi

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

##### 3.2 Intuisi

Kamu punya dua kelompok objek. Kelompok pertama berisi 6 dan kelompok kedua berisi 11. Jika setiap kelompok dihitung sekali, menjumlahkan kelompok pertama lalu kedua memberi 17. Menjumlahkan kelompok kedua lalu pertama juga memberi 17.

Pada perkalian bilangan cacah, bayangkan persegi panjang dengan 3 baris dan 5 benda setiap baris. Jumlah keseluruhannya 15. Bila kamu menukar orientasi cara menghitungnya, menjadi 5 kelompok masing-masing 3 benda, jumlahnya tetap 15.

Intuisi ini memudahkan kita menerima komutativitas aritmetika. Tetapi pernyataan umum pada real kita gunakan sebagai sifat dasar sistem itu, bukan hanya sebagai kesimpulan dari gambar dengan jumlah benda utuh.

##### 3.3 Apa yang boleh ditukar?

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

##### 3.4 Operasi yang tidak komutatif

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

##### 3.5 Kesalahan yang sering muncul

“Karena a + b sama dengan b + a, maka a + b − c sama dengan c + b − a.”

Salah. Dalam bentuk asal, c dikurangkan sedangkan a ditambah. Kita boleh menukar suku jika tanda tetap melekat pada sukunya. Menukar posisi simbol tidak boleh mengubah fungsi tanda.

Bentuk yang benar misalnya

```math
a+b-c=b+a-c=-c+a+b.
```

Kita akan membenarkan secara lengkap bentuk terakhir setelah mendefinisikan pengurangan sebagai penambahan invers.

#### 4. Asosiativitas: pengelompokan tanpa menukar urutan

*Kredit akademik:* [R1, Bab 1 §2–3, hlm. 8–10, 14–15](REFERENCES.md#r1); [R2, §2.4.6–2.4.10, hlm. 65–66](REFERENCES.md#r2).

##### 4.1 Etimologi dan definisi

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

##### 4.2 Melihat perbedaannya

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

##### 4.3 Derivasi: mengumpulkan faktor sejenis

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

##### 4.4 Waspada pada komputasi pendekatan

Asosiativitas penjumlahan pada bilangan real matematis tidak melibatkan pembulatan. Pada representasi floating point komputer, hasil penjumlahan umumnya dibulatkan ke representasi yang tersedia setiap kali suatu operasi dilakukan.

Misalkan kita mempunyai model perhitungan pendekatan yang menyimpan hanya tiga angka signifikan dan membulatkan setelah setiap operasi. Pakai 10000, −10000, dan 1. Nilai −9999 dibulatkan menjadi −10000 pada tiga angka signifikan. Maka:

- (10000 − 10000) + 1 = 1.
- 10000 + round(−10000 + 1) = 10000 − 10000 = 0.

Ini contoh model pendidikan tentang pembulatan pada setiap tahap, bukan klaim tentang hasil jenis floating point tertentu pada komputer. Kita akan meneliti representasi IEEE dan aturan compiler pada jilid berikutnya.

Kesimpulan epistemologis: asosiativitas adalah teorema/sifat dalam model real eksak. Klaim bahwa pengelompokan dapat diubah pada program yang memakai format terbatas memerlukan kontrak semantik dan analisis pembulatan lain. Jangan mencampur dua sistem.

#### 5. Identitas dan invers: operasi yang tidak mengubah, atau membatalkan

*Kredit akademik:* [R1, Bab 1 §1–2, hlm. 7–10](REFERENCES.md#r1); [R2, §2.4.14–2.4.15, hlm. 68](REFERENCES.md#r2).

##### 5.1 Definisi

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

##### 5.2 Mengapa tanda −a tidak selalu negatif?

Tanda minus di depan a berarti lawan aditif dari a. Ia bukan perintah “buat a menjadi bilangan negatif” tanpa mempertimbangkan nilai awal.

Jika a = 8, maka −a = −8.

Jika a = −8, maka −a = −(−8) = 8.

Jika a = 0, maka −a = 0.

Pada garis bilangan, pikirkan lawan aditif sebagai posisi berjarak sama dari nol ke arah berlawanan. Nol adalah titik yang menjadi lawannya sendiri.

##### 5.3 Bukti pembatalan penjumlahan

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

##### 5.4 Bukti keunikan invers aditif

Andaikan b dan c sama-sama invers aditif a. Maka a + b = 0 dan a + c = 0. Dengan transitivitas kesamaan, a + b = a + c. Hukum pembatalan di atas memberi b = c.

Artinya, invers aditif dari satu bilangan hanya satu. Ini diperlukan agar notasi −a mempunyai makna tunggal.

##### 5.5 Menurunkan lawan dari lawan suatu bilangan

Kita tahu bahwa a + (−a) = 0. Komutativitas memberi (−a) + a = 0.

Pertanyaan: apakah a merupakan invers aditif dari −a? Ya, karena jumlahnya 0.

Tetapi invers aditif dari −a menurut notasi kita ialah −(−a). Keunikan invers kemudian memberikan

```math
-(-a)=a.
```

Ini teorema yang kita turunkan dari definisi invers, komutativitas, dan keunikannya. Ia berlaku apakah a positif, negatif, atau nol.

Contoh: jika a = −6, sisi kiri menjadi −(−(−6)), yang sama dengan −6; sisi kanan juga −6. Banyaknya tanda minus bukan alasan bukti; definisi dan keunikanlah yang membenarkannya.

#### 6. Distributivitas: jembatan penjumlahan dan perkalian

*Kredit akademik:* [R1, Bab 1 §3, hlm. 15–17](REFERENCES.md#r1); [R2, §2.4.11–2.4.13, hlm. 66–67](REFERENCES.md#r2). Pembuktian konsekuensi hukum ditulis ulang dengan langkah tersendiri.

##### 6.1 Istilah dan intuisi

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

##### 6.2 Hukum distribusi pada perkalian sebagai penjumlahan berulang

Untuk tiga kelompok, bila b dan c adalah bilangan apa pun yang bisa kita jumlahkan:

```math
3(b+c)=(b+c)+(b+c)+(b+c).
```

Karena pada penjumlahan real kita boleh mengubah kelompok dan urutan, bentuk tersebut sama dengan

```math
b+b+b+c+c+c=3b+3c.
```

Ini menunjukkan secara konkret mengapa distribusi masuk akal ketika pengali 3 dimengerti sebagai penjumlahan berulang. Namun argumen ini tidak sendiri membangun perkalian untuk pengali irasional, misalnya akar 2. Dalam pembahasan real, hukum distribusi umum adalah sifat dasar yang kita nyatakan secara eksplisit.

##### 6.3 Teorema: mengapa nol kali bilangan adalah nol?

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

##### 6.4 Teorema: mengapa (−1)a = −a?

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

##### 6.5 Teorema: minus dikali minus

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

##### 6.6 Menurunkan pengurangan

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

##### 6.7 Lawan dari jumlah dan lawan dari selisih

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

#### 7. Mengembangkan dan memfaktorkan ekspresi

*Kredit akademik:* [R2, §2.4.16 dan daftar isi Bab 4 §4.5–4.7, Bab 6](REFERENCES.md#r2) sebagai peta lingkup; definisi ekspansi terdapat pada hlm. 68. Contoh turunan dan latihan di bawah orisinal.

##### 7.1 Kosakata

**Ekspansi (expansion).** Dari keluarga Latin expandere, membuka atau membentangkan. Dalam aljabar, ekspansi menuliskan suatu produk atau bentuk berkelompok menjadi bentuk yang lebih terbuka, misalnya 3(x+2)=3x+6.

**Faktorisasi (factorization).** Dari factor dengan akhiran yang menyatakan proses pembentukan. Faktorisasi menuliskan ekspresi sebagai suatu produk faktor, misalnya 3x+6=3(x+2). Kita tidak mengubah nilai; kita mengubah bentuk.

**Suku sejenis (like terms).** Istilah Inggris like terms secara harfiah menunjuk suku yang sejenis. Pada bentuk polinomial yang akan kita pelajari, suku sejenis memiliki bagian variabel berpangkat sama. Mereka dapat digabung dengan menambahkan koefisien melalui distribusi terbalik.

**Polinomial (polynomial).** Berasal dari gabungan unsur poly- yang berarti banyak dan keluarga -nomial terkait nama/suku. Istilah historisnya akan diperinci di Bab 3. Untuk konteks sekarang, polinomial dalam x merupakan bentuk jumlah berhingga suku dengan pangkat bulat tidak negatif dari x, misalnya 2x²−x+4.

##### 7.2 Dua arah hukum yang sama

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

##### 7.3 Menggabungkan suku sejenis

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

##### 7.4 Contoh bertahap: ekspansi bersarang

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

##### 7.5 Mengalikan dua kelompok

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

##### 7.6 Kuadrat jumlah bukan jumlah kuadrat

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

##### 7.7 Memfaktorkan dengan menentukan faktor persekutuan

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

#### 8. Pembagian, nonnol, dan kesetaraan bersyarat

*Kredit akademik:* [R1, Bab 1 §6, tercantum hlm. 42 dalam daftar isi](REFERENCES.md#r1); [R2, §2.3.3, hlm. 57, §2.4.15, hlm. 68](REFERENCES.md#r2), khususnya syarat pembagian dan invers. Bukti domain/hasil kali nol ditulis orisinal.

##### 8.1 Pembagian sebagai invers perkalian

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

##### 8.2 Mengapa nol tidak memiliki invers perkalian?

Jika 0 mempunyai invers perkalian r, maka 0r = 1 menurut definisi invers.

Namun kita telah membuktikan 0r = 0 untuk semua r real. Karena 0 ≠ 1, tidak ada r yang memenuhi definisi tersebut.

Karena itu, tidak ada 1/0 di dalam sistem bilangan real. Kita tidak hanya mengingat larangan; kita memahami bahwa invers yang diperlukan tidak mungkin ada.

Bagaimana dengan 0/0? Jika kita menganggap pembagian 0/0 sebagai mencari q yang memenuhi 0q=0, setiap q real akan memenuhi. Pembagian real membutuhkan nilai hasil tunggal. Tidak ada cara menentukan satu q yang memenuhi definisi invers perkalian nol. Maka 0/0 juga tidak terdefinisi.

“Tidak terdefinisi” bukan sinonim dari “tak hingga”. Bab limit nanti membahas perilaku ketika penyebut mendekati nol; itu persoalan berbeda dari membagi dengan nol pada satu titik.

##### 8.3 Pembatalan perkalian dan syaratnya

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

##### 8.4 Sifat hasil kali nol

Klaim: jika ab=0 untuk a,b real, maka setidaknya salah satu dari a atau b adalah nol.

Bukti dengan membagi dua kasus:

- Jika a=0, klaim langsung terpenuhi.
- Jika a≠0, kita boleh mengalikan ab=0 dengan 1/a. Hasilnya b=(1/a)0=0.

Seluruh kemungkinan a sudah tercakup: a=0 atau a≠0. Jadi klaim benar.

Kebalikannya juga benar. Jika a=0 atau b=0, hasil kali ab adalah nol sesuai teorema nol kali bilangan.

Inilah dasar algebra untuk mencari akar persamaan yang telah difaktorkan, yang kelak kita gunakan pada polinomial. Ia bergantung pada sistem bilangan real dan sifat invers bagi elemen tak nol. Jangan menganggap sifat itu otomatis berlaku untuk setiap struktur matematika.

##### 8.5 Membatalkan faktor tanpa memperluas domain diam-diam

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

#### 9. Bagaimana sebuah transformasi menjadi pembuktian?

##### 9.1 Menyusun alasan yang dapat diperiksa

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

##### 9.2 Batas penggunaan contoh

Untuk menguji teori yang baru, kamu dapat memilih beberapa nilai mudah: nol, satu, nilai negatif, dan pecahan jika domain memungkinkan. Uji numerik bagus untuk menemukan kesalahan, tetapi tidak membuktikan identitas pada semua x.

Contoh klaim salah:

```math
x(x-1)=0\quad\text{untuk semua x real.}
```

x=0 dan x=1 cocok. Tetapi x=2 memberi 2, bukan 0. Jadi klaim umum salah, walaupun dua nilai pertama berhasil.

Perluasan ini akan berguna ketika mengembangkan tes software. Satu tes yang lulus menunjukkan contoh yang diperiksa berhasil dalam kondisi itu. Tidak berarti semua input, keadaan, atau hardware telah diverifikasi.

##### 9.3 Jembatan ke compiler secara konseptual

Bayangkan sebuah compiler ingin menyederhanakan program yang secara matematis menghitung 5n+0. Pada bilangan real eksak, identitas penjumlahan memberi 5n+0=5n.

Bila program memakai operasi aritmetika komputer, apakah transformasi tersebut aman? Kita harus memeriksa kontrak bahasa atau IR (intermediate representation, representasi perantara program). Jenis nilai dan aturan semantik bisa memengaruhi jawabannya. Sebagai contoh, signed zero pada floating point dan pembulatan pada operasi lain memerlukan perhatian khusus.

Bahasa C/C++, LLVM IR, dan shader memiliki aturan berbeda. Kita tidak akan mengklaim suatu transformasi kode aman hanya berdasarkan identitas real. Kita akan menurunkan syaratnya dari spesifikasi yang bersangkutan pada jilid compiler.

Ini penting: kekuatan matematika bukan memberikan izin untuk menyederhanakan apa pun, melainkan memberikan **cara menentukan kapan penyederhanaan sah**.

#### 10. Laboratorium tanpa kode: anggaran memori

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

#### 11. Latihan bertingkat

Jangan baca kunci sebelum mencoba. Pada soal bertanda **alasan**, sebutkan hukum yang digunakan.

##### A. Hukum dasar

1. Beri nama hukum yang membenarkan 19+z=z+19.
2. Beri nama hukum untuk 2(3a)=(2·3)a.
3. Apakah pengurangan komutatif? Berikan contoh penyangkal lain dari contoh dalam materi.
4. Apakah pembagian asosiatif? Berikan contoh dengan ketiga penyebut yang diperlukan tidak nol.
5. Bilangan apakah yang menjadi identitas penjumlahan dan identitas perkalian? Mengapa keduanya berbeda?
6. Temukan invers aditif dan invers multiplikatif dari −7.
7. Mengapa bilangan bulat tidak tertutup terhadap pembagian? Beri contoh.
8. Jika −a=−5, tentukan a dengan menggunakan lawan dari lawan bilangan.

##### B. Ekspansi dan penyederhanaan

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

##### C. Alasan, sign rules, dan pembatalan

21. Jelaskan tanpa menghafal aturan tanda mengapa −(−a)=a.
22. Buktikan hukum pembatalan penjumlahan dari b+k=c+k.
23. Buktikan bahwa (−a)b=−ab dengan menunjukkan jumlah yang cocok bernilai nol.
24. Apakah ab=ac cukup untuk menyimpulkan b=c? Berikan syarat dan kontra-contoh.
25. Jika xy=0 dan x≠0, jelaskan mengapa y harus nol.
26. Sederhanakan 6t(t−4)/t; nyatakan domain asal.
27. Tunjukkan hasil yang benar dari (3x+6)/x untuk x≠0.
28. Apakah 0/0=1 karena a/a=1? Gunakan definisi invers untuk menjawab.

##### D. Aplikasi

29. Sebuah model memiliki biaya tetap 500 unit, dan dua jenis data yang masing-masing membutuhkan 20n dan 35n unit. Sederhanakan model dan hitung untuk 8 objek.
30. Dalam model 128+40n, pengaruh fitur baru adalah menambah 12n dan mengurangi 7n. Tuliskan model baru dan selisih untuk n=64.
31. Suatu eksperimen menemukan dua output program berbeda setelah pengelompokan floating point diubah. Apakah ini menyangkal sifat asosiatif penjumlahan bilangan real? Jelaskan.
32. Seorang teman menyatakan (a+b)^2=a²+b². Temukan sebuah contoh penyangkal dan turunkan bentuk yang benar tanpa menghafal rumus.

#### 12. Pembahasan latihan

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

#### 13. Evaluasi penguasaan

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

#### 14. Ringkasan hukum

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

#### 15. Catatan akhir dan jembatan ke Bab 1.3

Aljabar bukan permainan memindahkan simbol. Kita memperlakukan ekspresi sebagai representasi, menyatakan hukum yang menjaga nilai, dan membuktikan transformasi berdasarkan hukum tersebut. Distributivitas membuat ekspansi dan faktorisasi mungkin. Identitas dan invers memberi dasar pembatalan. Domain menentukan kapan invers perkalian ada.

Di bagian berikutnya kita memakai semua perangkat ini untuk menyelesaikan persamaan linear. Fokusnya bukan menghafal “pindah ruas ganti tanda”, melainkan membangun algoritma yang mempertahankan himpunan solusi langkah demi langkah. Kita akan menangani kasus koefisien nol, persamaan dengan pecahan, persamaan yang tidak memiliki solusi, identitas, model cerita dan verifikasi hasil.

#### Referensi dan catatan editorial

- Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971, Bab 1 §2–§3, hlm. 8–18 (halaman PDF 24–34 pada edisi pindaian yang diperiksa). Panduan ruang lingkup: aturan operasi, konsekuensi dari invers dan distributivitas, serta bukti tanda negatif. Lang juga membedakan asumsi dasar dan identitas yang diturunkan darinya.
- Wade Ellis dan Denny Burzynski, *Elementary Algebra*, Connexions, 2010, §2.4 hlm. 63–68 (halaman PDF 71–76), tentang closure, hukum operasi, identitas, dan invers. Bagian §4.5–4.7 relevan sebagai bacaan lanjutan ketika mengembangkan polinomial; naskah ini memakai contoh dan latihan sendiri.
- [MacTutor, riwayat François-Joseph Servois](https://mathshistory.st-andrews.ac.uk/Biographies/Servois/) dan [sejarah terminologi matematika](https://mathshistory.st-andrews.ac.uk/Miller/mathword/), khususnya komutatif/distributif, untuk konteks perkembangan istilah.
- Etimologi leksikal lain dituliskan sebagai akar kata dan makna asal; penyebutan orang atau tahun pemakaian istilah diberikan hanya ketika dapat didukung sumber sejarah. Definisi teknis dan derivasi tidak bergantung pada asal kata.

Naskah Math-Machine merupakan buku ajar orisinal; contoh, pembuktian yang dipaparkan dengan urutan pedagogis ini, latihan dan penerapan engineering ditulis untuk pembelajaran, bukan salinan dari buku referensi.

### Bab 1.3 — Persamaan linear: mempertahankan himpunan solusi

*Bagian A: teknik dan pembuktian. Bagian B akan menerapkan teknik ini pada terjemahan verbal, pengukuran, perjalanan, campuran, dan masalah terapan.*

Prasyarat: Bab 0.1–0.3 tentang operasi bilangan bulat dan rasional, serta Bab 1.1–1.2 tentang bahasa aljabar dan hukum operasi.

#### 1. Apa yang sebenarnya kita cari?

Bayangkan suatu kotak berisi sejumlah keping yang belum diketahui. Setelah lima keping ditambahkan, ada 17 keping. Dalam model sederhana ini, tulis $x$ untuk hitungan keping awal. Pernyataan faktanya menjadi

```math
x+5=17.
```

Tanda sama dengan tidak menyuruh kita menghitung segala sesuatu di sebelah kiri lalu menuliskan hasil di sebelah kanan; di sini kedua ruas telah menyatakan dua ekspresi yang harus mempunyai nilai sama. Tugas kita mencari **semua nilai yang diperbolehkan** untuk $x$ sehingga kesetaraan benar.

Jika kita mencoba $x=12$, maka $12+5=17$. Itu membuktikan 12 sebuah solusi. Namun, apakah nilai lain mungkin? Hanya menguji 12 tidak menjawab pertanyaan ini. Kita ingin suatu prosedur yang memastikan tidak ada solusi yang hilang atau terlewat, bukan sekadar menebak satu nilai yang cocok.

##### 1.1 Kamus istilah

- **Persamaan** (*equation*, akar kata Latin *aequare*, membuat sama; dibahas di Bab 1.1). Pernyataan kesetaraan antara dua ekspresi. Contoh $2x+7=11$. Noncontoh $2x+7$ sendiri hanya ekspresi; $2x+7<11$ adalah pertidaksamaan.
- **Solusi** atau penyelesaian (*solution*, berkaitan dengan Latin *solvere*, melepaskan atau menguraikan). Suatu nilai peubah yang membuat persamaan benar sekaligus memenuhi syarat semula. **Menyelesaikan** persamaan berarti menentukan seluruh solusi, bukan hanya salah satunya.
- **Substitusi** (*substitution*, Latin *substituere*, menempatkan sebagai pengganti). Mengganti peubah dengan nilai atau ekspresi yang diperbolehkan, di semua tempat kemunculannya. Untuk $x=-3$, ekspresi $4x-x^2$ menjadi $4(-3)-(-3)^2=-21$, bukan $4-3-3^2$.
- **Domain** (*domain*, bersumber pada Latin *dominium*, wilayah penguasaan). Kumpulan nilai yang boleh digunakan. Kita akan membedakan domain yang ditentukan konteks dan domain tempat ekspresi benar-benar terdefinisi; keduanya harus dipenuhi. Contoh: $x$ hitungan keping berarti bilangan bulat nonnegatif. Dalam persamaan $1/(x-2)=4$, nilai 2 dilarang meski domain dasarnya rasional atau real.
- **Isolasi** (*isolate*, dari jalur Italia *isola*, pulau, menuju Prancis dan Inggris). Menempatkan peubah target sendiri pada satu ruas, sementara ruas lain tidak mengandung peubah tersebut. $x=3a+4$ sudah diisolasi untuk $x$; $x=2x+7$ belum.

Untuk bab ini gunakan bilangan rasional $\mathbb Q$ sebagai domain perhitungan umum kecuali dinyatakan lain. Hukum yang kita gunakan berlaku juga untuk real $\mathbb R$; nanti pada 2.1 kita mengembangkan fondasi real lebih luas. Model nyata dapat mempersempit domain menjadi bulat, nonnegatif, atau interval tertentu. Pernyataan $5x=2$ mempunyai solusi $2/5$ pada rasional, tetapi tidak pada bulat. Jadi “tidak punya solusi” harus merujuk pada domain yang sedang dipakai.

##### 1.2 Himpunan solusi

*Set* adalah himpunan atau kumpulan objek tanpa pengulangan. Dalam notasi kita, himpunan solusi persamaan $E$ pada domain $D$ adalah

```math
S(E;D)=\{t\in D: E(t)\text{ terdefinisi dan benar}\}.
```

Baca notasi itu dari kiri ke kanan: kumpulan semua $t$ yang merupakan anggota $D$, lalu memenuhi kondisi setelah tanda titik dua. Untuk $x+5=17$ pada rasional, himpunannya $\{12\}$. Jika tidak ada anggota, kita tulis $\varnothing$, himpunan kosong. Ini bukan himpunan $\{0\}$; yang terakhir mempunyai tepat satu anggota, yaitu nol.

Himpunan solusi bisa berisi satu nilai, banyak nilai, seluruh domain, atau tidak ada nilai. Tiga persamaan yang kelihatannya hampir sama dapat memberi tiga hasil sepenuhnya berbeda:

| Persamaan | Penyederhanaan sah | Himpunan solusi pada $\mathbb Q$ |
|---|---|---|
| $4x=12$ | $x=3$ | $\{3\}$ |
| $4x=4x$ | $0=0$ | $\mathbb Q$ |
| $4x=4x+3$ | $0=3$ | $\varnothing$ |

**Epistemologi:** definisi himpunan solusi menetapkan objek yang dicari. Bukti selanjutnya harus menjelaskan mengapa transformasi mempertahankan objek ini. Contoh numerik berguna untuk memeriksa tetapi tidak menentukan semua solusi.

*Kredit: [R2 Ellis–Burzynski, Elementary Algebra, §5.2 hlm. 278–280](REFERENCES.md#r2): tipe persamaan, penyelesaian, persamaan ekuivalen, persamaan literal; [H10](REFERENCES.md#h10) untuk terminologi.*

#### 2. Persamaan bukan semuanya mempunyai sifat yang sama

##### 2.1 Identitas, kontradiksi dan persamaan bersyarat

**Identitas** (*identity*; dari keluarga kata Latin *idem*, yang sama) adalah persamaan yang benar bagi setiap nilai yang diperbolehkan dalam domain. Contoh $9(x+2)=9x+18$ merupakan identitas pada seluruh rasional karena hukum distribusi. Tidak perlu menguji semua angka satu per satu: hukum distribusi membuktikan semua sekaligus.

**Kontradiksi** (*contradiction*; Latin *contradicere*, berkata menentang) pada konteks klasifikasi persamaan berarti persamaan tidak benar untuk nilai mana pun dalam domain yang tidak kosong. Contoh $3y-2=3y+5$. Kurangi $3y$ dari kedua ruas: $-2=5$. Pernyataan ini salah, sehingga tidak ada $y$ yang dapat memenuhinya.

**Persamaan bersyarat** (*conditional equation*) adalah persamaan yang benar untuk sebagian nilai yang diperbolehkan dan salah untuk sebagian lainnya. Contoh $4x+2=18$ benar hanya untuk $x=4$ pada $\mathbb Q$. Kata *conditional* berkaitan dengan Latin *condicio*, syarat atau ketentuan. Kata bersyarat di sini menyatakan ketergantungan kebenaran pada pilihan nilai, bukan operasi if-then dalam pemrograman.

Domain penting. Persamaan $5x=10$ bersyarat pada $\mathbb Q$, tetapi merupakan identitas apabila domain yang sengaja ditetapkan hanya $\{2\}$. Sementara $x/x=1$ merupakan identitas pada $\mathbb Q\setminus\{0\}$, bukan persamaan yang benar untuk semua rasional termasuk nol. Tanda garis miring terbalik pada himpunan berarti membuang anggota yang disebutkan.

Jika persamaan sama sekali tidak terdefinisi pada domain yang diberikan, misalnya $x/0=2$, tidak cukup menyebutnya kontradiksi numerik: kita terlebih dahulu menemukan bahwa domain ekspresi kosong. Sumber kekeliruan adalah pembagian tanpa makna, bukan kesetaraan angka salah. Jangan menerapkan klasifikasi yang mengasumsikan adanya nilai yang diperbolehkan tanpa memeriksa hal ini.

##### 2.2 Ekuivalensi: tujuan setiap perubahan bentuk

Dua persamaan pada domain yang sama ekuivalen bila himpunan solusinya identik. Kata *equivalent* sudah dijelaskan pada 0.3: yang dipertahankan adalah nilai atau objek matematis, dalam bab ini himpunan solusi.

Contoh:

```math
3x+11=2\quad\Longleftrightarrow\quad3x=-9
\quad\Longleftrightarrow\quad x=-3 .
```

Dari kiri ke kanan, kita bisa mendapatkan hasil. Dari kanan ke kiri, kita bisa kembali ke pernyataan awal. Karena setiap perubahan dapat dibalik, setiap solusi semula tetap solusi, dan tidak ada solusi baru yang diciptakan. Persamaan $x+6=11$ dan $2x=10$ juga ekuivalen pada rasional, meskipun tampilannya berbeda.

Sebaliknya, $x=6$ berimplikasi $x^2=36$, tetapi $x^2=36$ tidak berimplikasi $x=6$. Nilai $-6$ memenuhi yang kedua tetapi bukan yang pertama. Keduanya mempunyai himpunan solusi berbeda. Lambang $\Longrightarrow$ berarti implikasi searah; jangan menyulapnya menjadi $\Longleftrightarrow$ tanpa bukti arah balik.

Anak panah bukan tanda sama dengan antarpersamaan. Persamaan adalah pernyataan. Menuliskan dua persamaan pada baris berbeda dengan lambang ekuivalensi menyatakan hubungan antarpernyataan, bukan bahwa semua ekspresi yang tampak di antaranya mempunyai nilai numerik yang sama.

*Kredit: [R2 §5.2 hlm. 278–280](REFERENCES.md#r2), klasifikasi dan ekuivalensi; [R1 Lang, Basic Mathematics, Bab 1 §5 hlm. 37–39 dan §6 hlm. 42–46](REFERENCES.md#r1), transformasi dengan hukum operasi.*

#### 3. Operasi yang aman: penjumlahan dan pengurangan

Membayangkan dua wadah yang seimbang membantu intuisi, tetapi bukti kita bukan rekonstruksi mekanika timbangan. Kita mempunyai hukum aljabar dari 1.2.

**Teorema (sifat kesetaraan penjumlahan).** Bila $L(x)$ dan $R(x)$ terdefinisi, untuk setiap $k$ yang juga terdefinisi pada domain tersebut,

```math
L(x)=R(x)\quad\Longleftrightarrow\quad L(x)+k=R(x)+k.
```

Bukti arah maju: nilai ruas sama, mengganti satu dengan yang lain dalam penjumlahan menghasilkan nilai sama. Arah balik: tambahkan $-k$ ke kedua ruas, kelompokkan $k+(-k)=0$, lalu gunakan $a+0=a$. Jadi kedua persamaan mempunyai solusi yang sama, bahkan jika $k$ bergantung pada $x$, asalkan $k$ terdefinisi untuk semua nilai domain. Pengurangan adalah penjumlahan dengan lawan, maka juga dapat dibalik.

##### 3.1 Bentuk $x+a=b$

Untuk bilangan tetap $a,b$, kurangi $a$ dari kedua ruas, bukan mendorong huruf melewati tanda sama dengan.

```math
\begin{aligned}
x+a &= b\\
(x+a)-a &= b-a\\
x+(a-a) &= b-a\\
x+0 &= b-a\\
x &= b-a.
\end{aligned}
```

Dari baris pertama ke kedua adalah sifat kesetaraan pengurangan; dari baris kedua ke ketiga asosiativitas; berikutnya invers aditif dan unsur nol. Karena langkah aman dua arah, solusi unik $b-a$. Contoh $p+18=-7$: $p=-7-18=-25$. Cek $-25+18=-7$.

Untuk $x-a=b$, tambahkan $a$ ke kedua ruas, sehingga $x=b+a$. Contoh $y-(-4)=15$: di sini $a=-4$, bukan 4; $y=15+(-4)=11$. Cek $11-(-4)=15$.

Contoh desimal $w-14.382=-7.256$. Tambahkan 14.382: $w=7.126$, lalu substitusi $7.126-14.382=-7.256$. Memindahkan titik atau mengabaikan angka desimal tidak diperlukan; prosedur sama.

##### 3.2 Mengapa jalan pintas “pindah ruas ganti tanda” dapat berbahaya

Setelah latihan cukup banyak, kita bisa menulis $x-6=13\Longleftrightarrow x=13+6$ langsung. Ini singkatan sah untuk menambahkan 6 ke kedua ruas. Akan tetapi, aturan verbal “pindah ruas ganti tanda” tanpa mengenali operasi mengarah pada kesalahan.

Misalnya $6x=18$. Menulis $x=18-6$ salah karena operasi awal adalah perkalian. Kita tidak sedang menghilangkan suku tambahan 6. Untuk menghilangkan faktor 6 diperlukan kebalikannya. Jika kelak seseorang menulis $x+5=9\Rightarrow x=9/5$, ia menggunakan invers perkalian terhadap sebuah operasi penjumlahan; jenis operasi tidak cocok.

Cara bertanya sebelum bertindak: *apa yang dilakukan terhadap peubah?* Lalu *operasi mana yang mengembalikannya?* Jangan menerapkan kata “pindah” pada tanda atau angka yang kebetulan muncul.

*Kredit: [R2 §5.2 hlm. 280–284 sampai sebelum §5.3](REFERENCES.md#r2), metode invers aditif, nilai negatif/desimal dan verifikasi substitusi.*

#### 4. Operasi yang aman: perkalian dan pembagian

**Teorema (sifat kesetaraan perkalian).** Untuk $k\ne0$,

```math
L(x)=R(x)\quad\Longleftrightarrow\quad kL(x)=kR(x).
```

Arah maju benar karena mengganti nilai sama mempertahankan perkalian. Arah balik: kalikan kedua ruas dengan $k^{-1}$, sehingga $k^{-1}k=1$ dan $1L=L$, $1R=R$. Pembagian nonnol adalah perkalian dengan invers. Syarat $k\ne0$ esensial; jika $k=0$, perkalian seluruh ruas menghasilkan $0=0$ untuk semua nilai, bahkan jika persamaan awal tidak pernah benar.

Jika faktor adalah ekspresi peubah atau parameter, kita harus mengecek nonnol pada domain atau memecah kasus. Ini lebih penting daripada tanda plus/minus. Mengalikan kedua ruas oleh bilangan negatif tidak membalik tanda sama dengan, karena kesetaraan tetap kesetaraan; pertidaksamaan nanti mempunyai aturan yang berbeda.

##### 4.1 Tiga kemungkinan untuk $ax=b$

Jika $a$ bilangan nonnol,

```math
ax=b\quad\Longleftrightarrow\quad
\frac{ax}{a}=\frac ba\quad\Longleftrightarrow\quad x=\frac ba .
```

Contoh $-14x=9$ memberi $x=-9/14$. Kita tidak memaksakan jawaban bulat hanya karena koefisien dan konstanta bulat. Cek $(-14)(-9/14)=9$.

Jika $a=0$, membagi oleh $a$ tidak sah. Persamaan menjadi $0x=b$.

- Jika $b=0$, setiap $x$ di domain merupakan solusi.
- Jika $b\ne0$, tidak ada solusi.

Kedua cabang ini adalah konsekuensi $0x=0$. Jangan menulis “$x=b/0$”: representasi itu tidak mempunyai arti aritmetis.

##### 4.2 Bentuk $x/a=b$

Jika $a\ne0$ sejak domain awal, kalikan kedua ruas oleh $a$:

```math
\frac xa=b
\quad\Longleftrightarrow\quad a\frac xa=ab
\quad\Longleftrightarrow\quad x=ab.
```

Contoh $z/(-8)=3/5$. Maka $z=(-8)(3/5)=-24/5$. Pembagian kembali oleh $-8$ menghasilkan $3/5$. Jika $a=0$, persamaan asal tidak terdefinisi. Ini berbeda dari kasus $0x=0$ yang memiliki semua solusi.

##### 4.3 Koefisien pecahan, dua metode

Selesaikan $(7/12)y=-5/9$.

Metode pertama: hilangkan penyebut 12 dengan mengalikan kedua ruas oleh 12; hasil $7y=-60/9=-20/3$. Bagi 7: $y=-20/21$.

Metode kedua: koefisien $7/12$ punya invers $12/7$. Kalikan kedua ruas langsung:

```math
\frac{12}{7}\frac7{12}y
=\frac{12}7\left(-\frac59\right)=-\frac{20}{21}.
```

Keduanya ekuivalen. Metode kedua memilih invers dari seluruh koefisien; pertama menggunakan dua langkah yang mudah diikuti. Cek $7(-20/21)/12=-5/9$. Jika soal dengan desimal $2.75w=0.94$, solusi eksak $w=94/275$. Untuk jawaban dua tempat desimal, $w\simeq0.34$, tetapi substitusi 0.34 menghasilkan 0.935, bukan 0.94. Selalu bedakan jawaban eksak dan aproksimasi yang diminta. Cek bentuk pecahan sebelum pembulatan.

**Noncontoh:** dari $x(x-4)=8(x-4)$ tidak otomatis diperoleh $x=8$. Bila $x=4$, kedua sisi nol; bila $x\ne4$, pembatalan faktor memberi $x=8$. Himpunan solusi $\{4,8\}$. Persamaan ini bukan linear setelah semua ekspresi diekspansi atau difaktorkan, tetapi contoh menunjukkan mengapa pencoretan peubah dapat menghapus solusi. Kita akan mempelajari faktorisasi kuadrat di 4.3.

*Kredit: [R2 §5.3 hlm. 284–290 sebelum §5.4](REFERENCES.md#r2), sifat kesetaraan kali/bagi, koefisien pecahan, invers dan metode dua langkah; [R1 §6 hlm. 42–45](REFERENCES.md#r1), invers dan hukum pencoretan.*

#### 5. Persamaan linear satu peubah: pola umumnya

*Linear* berakar pada keluarga kata Latin *linea*, garis. Hubungannya dengan garis lurus akan tampak di bab koordinat. Untuk satu peubah, persamaan linear mempunyai bentuk $ax+b=0$ setelah penyederhanaan, dengan $a,b$ bilangan tetap; dalam pengertian ketat berderajat satu $a\ne0$. Bentuk $a=0$ disebut kasus degenerat (dari Latin *degenerare*, menyimpang dari jenis), yaitu batas ketika koefisien linear hilang, dan harus tetap kita tangani. Sebuah persamaan boleh ditulis $ax+b=cx+d$ selama semua ruas adalah bentuk $ux+v$, yaitu kelipatan peubah ditambah konstanta.

Mengapa bukan pula $x^2+1=8$? Pangkat peubah dua tidak dapat diubah menjadi bentuk derajat satu dengan sekadar menjumlahkan atau mengalikan konstanta nonnol. Kadang derajat lebih tinggi terlihat pada awal, tetapi saling membatalkan, misalnya $x^2+2x=x^2+7$, yang ekuivalen dengan $2x=7$. Kita mengklasifikasi bentuk yang telah disederhanakan sambil menyimpan semua syarat.

##### 5.1 Mundur dari urutan operasi

Misalkan $5x-12=8$. Ekspresi kiri dibentuk dengan mengalikan $x$ oleh 5, kemudian mengurangi 12. Untuk menemukan nilai awal, batalkan operasi terakhir dulu, baru operasi sebelumnya:

```math
\begin{aligned}
5x-12 &=8\\
5x-12+12&=8+12\\
5x&=20\\
x&=4.
\end{aligned}
```

Cek $5(4)-12=8$. Cara lain: jika dikali atau dibagi terlebih dahulu, setiap suku pada kedua ruas tetap harus ikut operasi. Bagi 5 dari awal: $x-12/5=8/5$, lalu tambah $12/5$ menghasilkan 4. Invers operasi dari luar ke dalam biasanya efektif, tetapi bukan satu-satunya urutan sah.

Untuk $3(x-7)=15$, urutan pembentukan dari peubah adalah mengurangi 7, lalu mengalikan 3. Karena itu membagi 3 terlebih dahulu memberi $x-7=5$, lalu $x=12$. Atau distribusikan 3 menjadi $3x-21=15$, isolasi dengan penjumlahan lalu pembagian. Dua jalur tersebut identik himpunan solusinya. Aturan membalik urutan operasi harus menghormati tanda kurung sekarang, bukan selalu “tambah dulu kemudian bagi” tanpa melihat struktur ekspresi.

##### 5.2 Kedua ruas memiliki peubah

Selesaikan $8x-19=3x+6$.

```math
\begin{aligned}
8x-19-3x&=3x+6-3x\\
5x-19&=6\\
5x&=25\\
x&=5.
\end{aligned}
```

Baris pertama: kurangi $3x$ dari kedua ruas. Tidak masalah operasi itu bergantung pada $x$, karena $3x$ terdefinisi di semua domain. Pengurangan mengumpulkan suku sejenis di satu ruas. Tambah 19 pada kedua ruas, bagi 5, dan selesai. Cek kiri 21, kanan 21.

Bisa juga memilih sisi kanan: kurangi $8x$ sehingga $-19=-5x+6$. Kurangi 6: $-25=-5x$. Bagi $-5$ memperoleh $5=x$. Simetri kesetaraan memberi $x=5$. Jika seseorang merasa semua langkah harus selalu menghasilkan $x$ di sebelah kiri, ingat bahwa tanda sama dengan tidak punya arah yang sakral.

##### 5.3 Teorema lengkap untuk $ax+b=cx+d$

Anggap $a,b,c,d$ rasional dan domain peubah $\mathbb Q$ (atau $\mathbb R$). Kurangi $cx$ dan $b$ dari kedua ruas, sehingga

```math
ax+b=cx+d\quad\Longleftrightarrow\quad(a-c)x=d-b.
```

- Jika $a-c\ne0$, tepat satu solusi $x=(d-b)/(a-c)$.
- Jika $a-c=0$ dan $d-b=0$, semua nilai domain adalah solusi.
- Jika $a-c=0$ dan $d-b\ne0$, tidak ada solusi.

Bukti: terapkan klasifikasi $kx=m$ dari 4.1. Setelah memperoleh nilai kandidat, syarat domain semula tetap harus terpenuhi. Untuk domain terbatas seperti bulat nonnegatif, ambil irisan himpunan solusi hasil aljabar dengan domain itu. Misalnya $8x=13$ pada domain hitungan manusia mempunyai calon rasional $13/8$ tetapi tidak ada solusi yang sesuai model hitungan orang.

Ini memberi jawaban umum, bukan hanya algoritme yang kebetulan berhasil pada banyak contoh. Jika semua operasi sah dan domain dicatat, kita tahu cakupan solusinya.

*Kredit: [R2 §5.4 hlm. 290–295](REFERENCES.md#r2), menggabungkan invers, isolasi kedua arah, identitas/kontradiksi; [R1 §5 hlm. 37–39](REFERENCES.md#r1), persamaan rasional berkoefisien bulat dan pecahan.*

#### 6. Menangani bentuk yang panjang tanpa kehilangan struktur

##### 6.1 Distribusi dan suku sejenis

Selesaikan

```math
4(2x-5)-3(x+1)=2-[3(1-x)-7].
```

Kita sederhanakan masing-masing ruas tanpa terlebih dahulu mengubah persamaan:

- Kiri: $4(2x-5)=8x-20$, $-3(x+1)=-3x-3$, total $5x-23$.
- Kanan: $3(1-x)-7=3-3x-7=-3x-4$, sehingga $2-[-3x-4]=2+3x+4=3x+6$.

Jadi kesetaraan menjadi $5x-23=3x+6$. Kurangi $3x$, tambahkan 23, lalu bagi 2: $x=29/2$. Cek bentuk asal:

```math
\begin{aligned}
4(29-5)-3(29/2+1)&=96-93/2=99/2,\\
2-[3(1-29/2)-7]&=2-[-81/2-7]=99/2.
\end{aligned}
```

Kedua ruas bernilai sama. Mengapa kita menaruh tanda kurung saat substitusi? Agar koefisien dan pangkat bekerja pada seluruh nilai pengganti. Kesalahan umum berupa mendistribusikan tanda minus hanya ke suku pertama dalam kurung; misalnya $-(x+4)$ bukan $-x+4$, melainkan $-x-4$.

Ada juga persamaan dengan pangkat peubah yang saling membatalkan. $6m(m-2)-6m^2+5m=21$: distribusi kiri $6m^2-12m-6m^2+5m=-7m$. Solusinya $m=-3$. Bentuk awal mempunyai kuadrat, tetapi karena keduanya benar-benar terhapus oleh penjumlahan, kita memperoleh persamaan linear yang ekuivalen.

##### 6.2 Pecahan dengan penyebut konstan

Selesaikan

```math
\frac{3x-2}{10}+\frac{x+4}{15}=\frac73-\frac{x}{6}.
```

Penyebut 10,15,3,6 memiliki KPK 30. Kalikan **seluruh** persamaan oleh 30:

```math
\begin{aligned}
3(3x-2)+2(x+4)&=70-5x,\\
9x-6+2x+8&=70-5x,\\
11x+2&=70-5x,\\
16x&=68,\\
x&=17/4.
\end{aligned}
```

Tidak ada penyebut peubah; 30 pasti nonnol. Cek kiri $(51/4-2)/10+(17/4+4)/15=(43/4)/10+(33/4)/15=43/40+11/20=65/40=13/8$. Kanan $7/3-17/24=(56-17)/24=39/24=13/8$. Cek memakai pecahan eksak.

Jangan mengalikan hanya suku berpenyebut. Misalnya dari $(x/3)+2=5$ dikali 3 harus menghasilkan $x+6=15$, bukan $x+2=15$. Bilangan bulat juga mempunyai penyebut 1; distribusi terhadap semua suku tetap berlaku.

##### 6.3 Ketika peubah lenyap

Keadaan $x$ menghilang dari persamaan bukan otomatis gagal. Selesaikan $7x+2(5-3x)=x+10$. Kiri $7x+10-6x=x+10$. Kurangi $x+10$ dari kedua ruas, hasil $0=0$. Karena semua perubahan ekuivalen, setiap nilai domain sah; persamaan identitas.

Bandingkan $7x+2(5-3x)=x+11$. Kiri tetap $x+10$, tetapi setelah pengurangan $10=11$. Ini kontradiksi. Solusinya kosong, bukan $x=0$. Pada kedua kasus, variabel lenyap karena koefisien linear nol; konstanta yang tersisa menentukan klasifikasi.

Jika domain asal mengecualikan beberapa angka, identitas hanya berlaku pada domain asal. Contoh $(x-5)/(x-5)=1$ valid untuk $x\ne5$; mengalikan kedua ruas dengan $x-5$ menghasilkan $x-5=x-5$ yang benar untuk semua rasional. Karena transformasi berangkat dengan domain $x\ne5$, angka 5 tidak otomatis dimasukkan kembali. Jawaban $\mathbb Q\setminus\{5\}$.

*Kredit: [R2 §5.4 hlm. 292–298 termasuk latihan di p. 298 sebelum §5.5](REFERENCES.md#r2), kurung bertingkat, pengumpulan suku, kuadrat yang terhapus dan persamaan identitas/kontradiksi.*

#### 7. Persamaan literal, parameter, dan memilih target

Dalam kehidupan nyata kita tidak selalu memiliki nilai untuk setiap konstanta. Misalnya sebuah persegi panjang mempunyai luas $A=lw$, panjang $l$ dan lebar $w$. Kadang kita mengetahui $A,w$ dan ingin menentukan $l$; pada kasus lain, diketahui $A,l$ dan ingin $w$. Persamaan yang sama dapat diselesaikan untuk peubah yang berbeda.

**Persamaan literal** (*literal equation*) mengandung beberapa representasi huruf. Kata *literal* dari Latin *littera*, huruf. Peubah target dipilih pelajar atau model. Huruf lain selama proses dianggap nilai yang ditetapkan sebagai **parameter** (*parameter*, istilah Latin baru dari unsur *para-* dan Yunani *metron*, ukuran). Parameter dapat bervariasi antarsoal, tetapi untuk memilih suatu solusi peubah target ia diperlakukan tetap.

##### 7.1 Memisahkan huruf target

Persamaan $P+3Q-8R=T$ ingin diselesaikan untuk $Q$. Suku target $3Q$; kurangi $P$ dan tambahkan $8R$ ke kedua ruas:

```math
3Q=T-P+8R,\qquad Q=\frac{T-P+8R}{3}.
```

Jika ingin $P$, justru kurangi $3Q$ dan tambah $8R$: $P=T-3Q+8R$. Tidak ada “rumus yang paling benar” tanpa menyatakan target; semuanya bentuk ekuivalen.

Jika $P=5,Q=4,R=2$, maka $T=5+12-16=1$. Dengan formula $Q=(1-5+16)/3=4$, nilai kembali cocok. Ini latihan mengenali peran: bukan semua huruf yang muncul wajib kita selesaikan sekaligus.

Contoh bentuk belum terisolasi: $z=2z+a$ tetap mengandung $z$ pada ruas kanan. Subtraksi $2z$ memberi $-z=a$, maka $z=-a$. Bentuk $4u=w-3$ belum diisolasi untuk $u$ karena masih berupa faktor 4; namun dapat diselesaikan untuk $w$ menjadi $w=4u+3$. Bentuk $q=q$ adalah identitas, bukan formula yang menentukan satu nilai $q$.

##### 7.2 Penyebut parameter dan syarat nonnol

Ambil persamaan $(4pt)/(3r)+s=2s+5$, selesaikan untuk $t$.
Pertama catat $r\ne0$ agar persamaan asal terdefinisi. Kurangi $s$, kalikan dengan $3r$:

```math
4pt=3r(s+5).
```

Jika $p\ne0$, $t=3r(s+5)/(4p)$. Jika $p=0$, produk kiri nol. Karena $r\ne0$, kanan nol persis ketika $s=-5$. Dalam kasus tersebut setiap $t$ rasional adalah solusi. Jika $p=0,s\ne-5$ tidak ada solusi. Jika $r=0$, formula asal tidak terdefinisi. Ini bukan pilihan basa-basi: parameter nol mengubah himpunan solusi secara drastis.

Untuk $r=2,s=3,p=4$ (semua asumsi terpenuhi), diperoleh $t=3\cdot2\cdot8/16=3$. Cek kiri $4\cdot4\cdot3/(3\cdot2)+3=8+3=11$, kanan $2\cdot3+5=11$.

##### 7.3 Menyelesaikan untuk suatu besaran majemuk

Kadang objek target berupa simbol yang terdiri dari lebih dari satu huruf atau berpangkat, misalnya data rumus $K=F^2/(G+H)$ dengan target besaran $F^2$. Jika target memang **kuadrat** $F^2$, maka setelah memastikan $G+H\ne0$ kita memperoleh $F^2=K(G+H)$. Kita belum menentukan nilai $F$; pada bilangan real, jika $K(G+H)>0$ terdapat dua akar bertanda, sedangkan jika besaran merupakan kuadrat magnitudo, batas domain dapat memilih tanda positif. Jangan mengambil akar ketika pertanyaan hanya meminta kuadrat.

Contoh $J=5(uv)/(2w)$, dengan $w\ne0$, ingin mencari produk $uv$. Kalikan $2w$, bagi 5, hasil $uv=2wJ/5$. Ini tidak menentukan masing-masing $u$ dan $v$. Misal produk 12 dapat berasal dari $(2,6)$, $(3,4)$, dan banyak lainnya. Kita tidak menambahkan persamaan yang tidak diberikan.

Huruf Yunani dapat dipakai sama seperti huruf Latin. Jika $\theta+\sigma=7\Delta$, penyelesaian untuk $\theta$ adalah $7\Delta-\sigma$. Lambang khusus tidak otomatis mempunyai nilai khusus. Perhatikan notasi: $\Delta x$ mungkin menyatakan satu besaran perubahan $x$, bukan hasil kali dua peubah yang bebas. Makna harus dilihat dari definisi. Jika $\Delta x$ didefinisikan sebagai satu simbol, perlakukan sebagai target tunggal.

##### 7.4 Koefisien parameter di kedua ruas

Misalkan $px+q=rx+s$. Jika $p\ne r$, $x=(s-q)/(p-r)$. Jika $p=r$ dan $q=s$, setiap $x$ memenuhi. Jika $p=r,q\ne s$, kosong. Ini teorema bagian 5 dengan parameter. Contoh masalah yang tampaknya selalu memiliki solusi dapat beralih menjadi identitas atau kontradiksi hanya dengan menukar nilai satu parameter.

Bila semua parameter dan domain ditetapkan oleh satuan fisik atau konteks, misalnya panjang harus positif, kita bisa menyederhanakan cabang parameter (panjang nol tidak diperkenankan). Tetapi penyingkiran cabang itu didasarkan pada batas konteks, bukan karena kita ingin hasil lebih rapi.

*Kredit: [R2 §5.2 hlm. 279–284](REFERENCES.md#r2), [§5.3 hlm. 287–290](REFERENCES.md#r2) dan [§5.4 hlm. 291–298](REFERENCES.md#r2): persamaan banyak huruf, pengubahan target, substitusi nilai dan target besaran majemuk. Analisis kasus nol adalah elaborasi eksplisit dari hukum invers dan domain.*

#### 8. Melampaui penyebut konstan: mengenali batas teknik linear

Kita sudah bisa menangani individu yang berbentuk pecahan. Sekarang x mungkin muncul di penyebut. Persamaan demikian disebut persamaan rasional, dan **tidak otomatis linear**, walau setelah disederhanakan mungkin menghasilkan bentuk linear. Bagian ini hanya jembatan awal; teori penuh di 4.1–4.2.

##### 8.1 Pembagian dengan peubah sebagai pembagi

Selesaikan $15/u=-3$. Domain $u\ne0$. Kalikan dengan $u$ (sah pada domain), sehingga $15=-3u$ dan $u=-5$. Cek $15/(-5)=-3$. Apabila pembagi di ruas kiri adalah angka tetap seperti $u/15=-3$, solusinya berbeda $u=-45$. Urutan pembilang dan penyebut penting.

Jika $5/u=0$, dengan $u\ne0$, perkalian kedua ruas oleh $u$ menghasilkan $5=0$, kontradiksi. Tidak ada solusi. Jika $0/u=0$, semua rasional nonnol memenuhi. Meskipun hasil akhir $0=0$, angka $u=0$ tidak masuk karena penyebut.

##### 8.2 Uji silang dan kandidat terlarang

Selesaikan $(2x+1)/(x+4)=7/3$. Domain $x\ne-4$; kedua penyebut nonnol, sehingga uji silang ekuivalen:

```math
3(2x+1)=7(x+4),\quad
6x+3=7x+28,\quad x=-25.
```

Cek $(-50+1)/(-25+4)=(-49)/(-21)=7/3$. Tidak ada ketidaksesuaian domain.

Untuk $(x-2)/(x-2)=0$, domain $x\ne2$. Setelah kali $x-2$, kandidat $x=2$ justru tidak diperbolehkan. Jadi kosong. Bila kita tidak mencatat domain, kita akan menganggap solusi yang sebenarnya tidak membuat ekspresi bermakna.

##### 8.3 Bentuk kuadrat sederhana: latihan membedakan struktur

R1 memasukkan latihan persamaan dengan kuadrat ekspresi linear di antara latihan pecahan dan persamaan. Ambil $(3x-5)^2=49/4$. Jangan melakukan “akar dua ruas” lalu mengambil satu tanda saja. Dengan $u=3x-5$, persamaan $u^2=(7/2)^2$ menghasilkan

```math
u^2-(7/2)^2=(u-7/2)(u+7/2)=0.
```

Berdasarkan hukum hasil kali nol, $u=7/2$ atau $u=-7/2$; keduanya berbeda. Jadi $3x-5=7/2$ memberi $x=(17/2)/3=17/6$. $3x-5=-7/2$ memberi $x=(3/2)/3=1/2$. Periksa: $3(17/6)-5=7/2$, sedangkan $3(1/2)-5=-7/2$; kuadrat kedua ruas 49/4.

Jika $u^2=0$, hanya $u=0$; jika $u^2$ diminta negatif, tidak ada solusi real atau rasional karena kuadrat tidak negatif. Jika $u^2=2$ pada rasional tidak ada solusi (bukti di 0.3), tetapi dalam real terdapat dua akar berbeda (eksistensi dan akar utama dibahas penuh pada 2.1/3.3/4.3). Jangan otomatis memanggil semua bentuk kuadrat “linear” hanya karena kita sempat menyelesaikan dengan dua persamaan linear. Faktorisasi dan rumus umum kuadrat memerlukan bab tersendiri.

*Kredit: [R1 §5 hlm. 37–40 dan §6 hlm. 43–46, 48–49](REFERENCES.md#r1), persamaan pecahan, batas pembagi, uji silang dan bentuk kuadrat sederhana. Identitas rasional umum dan pembagian polinomial akan ditangani pada bab 4.1.*

#### 9. Jembatan ke latihan review kumulatif

R2 menyelipkan latihan review tentang hukum eksponen, bentuk polinomial, suku, domain, dan hasil kali sebelum serta sesudah latihan persamaan. Maksud pentingnya ialah menjaga konsep lama tetap hidup ketika memasuki konsep baru. Sebagian topik diperinci lagi di 2.3 dan 3.1; latihan berikut tidak menggantikan pembahasan lengkap sumber bagian tersebut.

##### 9.1 Pangkat nol dan negatif

Untuk $a\ne0$, $a^0=1$ dan $a^{-n}=1/a^n$ dengan $n$ bulat positif. Mengapa demikian? Agar aturan $a^ma^n=a^{m+n}$ tetap berlaku setelah eksponen diperluas. $a^3/a^3=a^{3-3}=a^0$ harus bernilai 1; dan $a^na^{-n}=a^0=1$ sehingga $a^{-n}$ invers $a^n$. Definisi ini tidak mengizinkan pembagian nol, dan tidak menyatakan $0^0$ pada konteks umum. Contoh $(2x^0y^3)^4=16y^{12}$ jika $x\ne0$. Menyimpan syarat $x\ne0$ wajib jika ekspresi asal memuat $x^0$ menurut konvensi kita; bentuk hasil sendiri boleh mempunyai domain yang lebih luas.

Ekspresi $14x^3y^5/(21x^7y^2)=2y^3/(3x^4)$ dengan $x,y\ne0$ (syarat penyebut asal). Pembatalan tidak menghapus syarat $y\ne0$ dari domain. Bentuk negatif eksponen $2x^{-4}y^3/3$ adalah nama lain dari hasil tersebut.

##### 9.2 Suku, pangkat, dan derajat

Polinomial satu peubah adalah kombinasi berhingga konstanta dikali pangkat bulat nonnegatif peubah; istilah *polynomial* terdiri dari unsur *poly-* (banyak) dan keluarga *-nomial* (suku/nama). Monomial memiliki satu suku tak nol; binomial dua, trinomial tiga. **Derajat** (*degree*, dari keluarga Latin *gradus*, langkah) dari polinomial tak nol satu peubah adalah pangkat terbesar dengan koefisien nonnol setelah suku sejenis dikumpulkan. Pada $7x^4-2x+9$ ada tiga suku, derajat 4, koefisien masing-masing 7, -2, 9 (konstanta dianggap koefisien pangkat nol). Contoh $4x^3-x^3=3x^3$ adalah monomial setelah penyederhanaan; jumlah tanda plus/minus dalam bentuk awal bukan satu-satunya penentu.

Ekspresi $5x^2+2x-(3+y)$ pada tingkat tanda tambah/kurang terluar memiliki tiga suku $5x^2,2x,-(3+y)$; setelah distribusi menjadi empat suku $5x^2,2x,-3,-y$. Bedakan cara memotong struktur ekspresi dan suku polinomial setelah standar. Pada $(x+2)^4(x-3)^2(x+2)^3$, aturan produk pangkat dengan basis identik memberi $(x+2)^7(x-3)^2$. Tidak menjumlah basis yang berbeda. Sekali lagi kerangka pembuktian operasi tetap penting saat bentuk menjadi panjang.

Kredit: [R2 review §5.2 hlm. 284, §5.3 hlm. 290 dan §5.4 hlm. 298](REFERENCES.md#r2); aturan eksponen positif dan hukum operasi dari Bab 0.2 dan 1.2; pembahasan tingkat lanjut pada 2.3 dan 3.1.

#### 10. Latihan bertingkat

Latihan berikut sengaja mencampurkan persamaan yang memiliki satu nilai, semua nilai, dan tak ada nilai. Domain dasar $\mathbb Q$ kecuali disebutkan lain. Gunakan operasi ekuivalen dan catat syarat. Periksa solusi pada persamaan asal; bila hasilnya semua nilai atau kosong, beri alasan universal, bukan sekadar cek satu angka.

**A. Bahasa himpunan dan klasifikasi**

1. Klasifikasikan $7x+4=7x+4$, $7x+4=7x+9$, dan $7x+4=25$. Tentukan himpunan solusi masing-masing.
2. Klasifikasikan $x+8=2$ pada domain $\mathbb Q$ dan pada domain bilangan bulat nonnegatif.
3. Apakah $2x=14$ ekuivalen dengan $x-3=4$? Apakah $x^2=49$ ekuivalen dengan keduanya?
4. Jelaskan perbedaan himpunan kosong dan $\{0\}$. Beri contoh persamaan bagi masing-masing.
5. Persamaan $y=4z+3$, $3y=z+4$, dan $y=2y+z$; manakah yang sudah diisolasi untuk $y$? Terangkan.
6. Buat penyangkal yang menunjukkan bahwa mengalikan kedua ruas oleh faktor nol belum tentu menghasilkan persamaan ekuivalen.

**B. Satu operasi dan invers**

7. Selesaikan $x+34=-19$.
8. Selesaikan $-17=t-39$.
9. Selesaikan $u-(-12)=7$.
10. Selesaikan $a+8.071=-1.394$.
11. Selesaikan $-16p=72$.
12. Selesaikan $q/(-13)=9/4$.
13. Selesaikan $(-5/8)r=3/7$ dengan dua metode.
14. Selesaikan $3.4s=2.13$ eksak kemudian bulatkan dua posisi.
15. Selesaikan $0x=8$, $0x=0$, dan $x/0=8$; jelaskan mengapa berbeda.

**C. Beberapa operasi dan domain**

16. Selesaikan $9(x+4)-7=20$.
17. Selesaikan $(5w-7)/12+4=-2$.
18. Selesaikan $3v-17=8v+3$.
19. Selesaikan $3(2x-4)-2[x+5]=4-(x-1)$.
20. Selesaikan $2h(h+3)-2h^2+8=20$.
21. Selesaikan $(2z+1)/6-(z-3)/4=5/12+z/3$ dengan LCD.
22. Selesaikan $5(k-2)-3k=2k-10$ dan persamaan yang sama dengan ruas kanan $2k-9$.
23. Selesaikan $19/u=-4$, $0/u=0$ dan $19/u=0$, dengan syarat asal masing-masing.
24. Selesaikan $(4x-3)/(2x+1)=5/3$ dan periksa domain.
25. Selesaikan $(x+6)/(x+6)=1$ serta $(x+6)/(x+6)=0$. Bandingkan himpunannya.
26. Selesaikan $(2x+3)^2=25/9$ menggunakan hasil kali nol; temukan seluruh solusi.

**D. Persamaan literal dan parameter**

27. Isolasi $y$ pada $y+4h-7z=2h+5$; gunakan $h=2,z=-1$ untuk menghitung nilainya.
28. Isolasi $p$ pada $4pr/(5s)=2m$; berikan semua kasus parameter nol.
29. Isolasi $g$ pada $V=(3g-2h)/7+k$; jika $V=5,h=4,k=2$, hitung $g$.
30. Isolasi $R$ pada $I=E/R$. Anggap semua parameter rasional; tuliskan bentuk dan seluruh batas, termasuk kasus $I=0$.
31. Persamaan $m^2=K/(3n)$, selesaikan untuk besaran $m^2$, lalu untuk $K$. Jika $n=2,K=24$, berapa $m^2$? Apakah $m$ sendiri unik?
32. Selesaikan untuk produk $ab$ jika $3ab/(5c)=2d$, dengan $c\ne0$. Beri dua kemungkinan pasangan $a,b$ bila $c=3,d=2$.
33. Selesaikan untuk $\lambda$ pada $\sigma+\lambda=2\tau$. Jelaskan apakah $\sigma,\tau$ juga otomatis diketahui.
34. Klasifikasikan $\alpha x+7=3x+\beta$ untuk semua kemungkinan $\alpha,\beta$, dan hitung $x$ jika $\alpha=5,\beta=-1$.
35. Selesaikan untuk $z$ jika $P=cz+d$. Evaluasi hasil untuk $P=4,d=4,c=0$ dan untuk $P=5,d=4,c=0$.

**E. Review yang menghubungkan materi lama**

36. Sederhanakan $(3u^2v^0)^3$ dengan batas domain.
37. Sederhanakan $18a^2b^7/(12a^5b^3)$ hanya dalam pangkat positif, termasuk domain semula.
38. Klasifikasikan $9x^5-2x^2$ berdasarkan jumlah suku, derajat dan koefisien.
39. Berikan jumlah dan daftar suku terakhir dari bentuk $5x^2-2x+(y-8)$, setelah penyederhanaan.
40. Sederhanakan $2p^2-5p+3p(p+4)$, $(x+5)^2(x-1)(x+5)^3$, dan kembangkan $(4x-3)(4x+3)$.
41. Kembangkan $(2a-5)^2$ dan jelaskan mengapa suku tengah muncul.
42. Tentukan domain $y=(x+7)/5$ serta $y=5/(x+7)$ pada rasional.

#### 11. Pembahasan latihan

**A1.** Persamaan pertama identitas; setiap rasional memenuhi. Kedua menjadi $4=9$, jadi kosong. Ketiga memberi $7x=21$, $x=3$, sehingga $\{3\}$; cek $7\cdot3+4=25$.

**A2.** Pada rasional, $x=-6$ membuat $-6+8=2$ sehingga $\{-6\}$. Pada bulat nonnegatif, -6 tidak diperbolehkan; kosong.

**A3.** Keduanya pertama menghasilkan himpunan $\{7\}$, maka ekuivalen. $x^2=49$ juga punya $-7$, sehingga himpunannya berbeda.

**A4.** $4x+1=4x+2$ mempunyai $\varnothing$; $5x=0$ mempunyai $\{0\}$. Yang satu tidak beranggota, yang lain satu anggota.

**A5.** Hanya $y=4z+3$ terisolasi untuk $y$. Pada $3y=z+4$ faktor tiga masih melekat, dan pada $y=2y+z$ ruas kanan mengandung $y$.

**A6.** $x=3$ dikalikan 0 menjadi $0x=0$, yaitu identitas. Semua nilai memenuhi persamaan baru, hanya 3 memenuhi awal.

**B7.** $x=-19-34=-53$. Cek $-53+34=-19$.

**B8.** Tambah 39 ke kedua ruas, $t=22$. Cek $22-39=-17$.

**B9.** $u+12=7$, maka $u=-5$. Cek $-5-(-12)=7$.

**B10.** $a=-1.394-8.071=-9.465$. Cek $-9.465+8.071=-1.394$.

**B11.** $p=72/(-16)=-9/2$. Cek $(-16)(-9/2)=72$.

**B12.** $q=(-13)(9/4)=-117/4$. Ketika dibagi -13, kembali $9/4$.

**B13.** Kalikan kedua ruas dengan 8 sehingga $-5r=24/7$, bagi -5: $r=-24/35$. Atau langsung kali invers $-8/5$ atas kedua ruas. Cek $(-5/8)(-24/35)=3/7$.

**B14.** $s=2.13/3.4=213/340\simeq0.63$. Periksa solusi eksak dengan mengalikan oleh $34/10$, menghasilkan $213/100=2.13$.

**B15.** Pertama kosong karena $0\ne8$. Kedua semua rasional karena setiap $x$ memberi nol. Ketiga tidak terdefinisi untuk nilai mana pun, sejak awal pembaginya nol.

**C16.** Tambah 7: $9(x+4)=27$. Bagi 9: $x+4=3$, $x=-1$. Cek $9\cdot3-7=20$.

**C17.** Kurangi 4, $(5w-7)/12=-6$. Kali 12: $5w-7=-72$. Tambah 7, $5w=-65$, $w=-13$. Cek $(-65-7)/12+4=-6+4=-2$.

**C18.** Kurangi $3v$ dan 3: $-20=5v$, $v=-4$. Kiri $-12-17=-29$, kanan $-32+3=-29$.

**C19.** Kiri $6x-12-2x-10=4x-22$, kanan $5-x$. Maka $5x=27$, $x=27/5$. Cek kedua ruas $5-27/5=-2/5$.

**C20.** Kiri $2h^2+6h-2h^2+8=6h+8$, jadi $h=2$. Cek $2\cdot2\cdot5-8+8=20$.

**C21.** Kali 12: $2(2z+1)-3(z-3)=5+4z$. Sederhanakan $z+11=5+4z$, maka $z=2$. Cek kiri $5/6+1/4=13/12$, kanan $5/12+2/3=13/12$.

**C22.** Kiri $5k-10-3k=2k-10$. Versi pertama identitas, semua nilai; versi kedua menghasilkan $-10=-9$, kontradiksi.

**C23.** Seluruh persamaan asal melarang $u=0$. Pertama $u=-19/4$, cek $19/(-19/4)=-4$. Kedua semua rasional nonnol; ketiga kosong karena tidak dapat menghasilkan $19=0$.

**C24.** Domain $x\ne-1/2$. Uji silang: $12x-9=10x+5$, $2x=14$, $x=7$. Cek $(28-3)/(14+1)=25/15=5/3$.

**C25.** Domain $x\ne-6$. Pertama semua anggota domain, kedua tak ada (ruas kiri selalu 1 jika terdefinisi). Nilai -6 bukan solusi keduanya.

**C26.** $2x+3=\pm 5/3$. Cabang positif: $2x=-4/3$, $x=-2/3$. Cabang negatif: $2x=-14/3$, $x=-7/3$. Cek kedua isi kurung bernilai $5/3$ dan $-5/3$, kuadrat keduanya $25/9$.

**D27.** $y=5-2h+7z$. Substitusi $h=2,z=-1$ menghasilkan $y=-6$. Cek kiri $-6+8+7=9$, kanan $4+5=9$.

**D28.** Syarat $s\ne0$. Kali $5s$ memberi $4pr=10ms$. Bila $r\ne0$, $p=5ms/(2r)$. Bila $r=0$ dengan $s\ne0$, semua $p$ jika $m=0$, kosong jika $m\ne0$. Jika $s=0$, asal tidak terdefinisi.

**D29.** $7(V-k)=3g-2h$, jadi $g=[7(V-k)+2h]/3$. Nilai $(21+8)/3=29/3$. Cek $(29-8)/7+2=5$.

**D30.** $R\ne0$ dari asal. $IR=E$. Bila $I\ne0$ dan $E\ne0$, $R=E/I$ memenuhi batas. Bila $I\ne0,E=0$, kandidat $R=0$ dilarang, tidak ada solusi. Jika $I=0,E=0$, setiap rasional nonnol $R$ sah; jika $I=0,E\ne0$, kosong.

**D31.** Asal sudah terisolasi untuk $m^2$ dengan $n\ne0$; untuk $K$, kalikan $3n$: $K=3nm^2$. Nilai $m^2=24/6=4$. Pada rasional, $m=2$ atau $m=-2$; tidak unik.

**D32.** $3ab=10cd$ sehingga $ab=10cd/3$. Untuk $c=3,d=2$, $ab=20$, pasangan misalnya $(4,5)$ atau $(2,10)$. Tidak ada syarat tambahan untuk memaksa satu pasangan.

**D33.** $\lambda=2\tau-\sigma$. $\sigma,\tau$ parameter, belum ditentukan oleh satu ekspresi ini.

**D34.** Jika $\alpha\ne3$, $x=(\beta-7)/(\alpha-3)$. Jika $\alpha=3,\beta=7$, semua nilai; jika $\alpha=3,\beta\ne7$, kosong. Untuk $\alpha=5,\beta=-1$, $x=-8/2=-4$; kiri $-20+7=-13$, kanan $-12-1=-13$.

**D35.** Jika $c\ne0$, $z=(P-d)/c$. Jika $c=0,P=d$, semua nilai; jika $c=0,P\ne d$, kosong. Dua contoh parameter tersebut masing-masing memberi semua dan kosong.

**E36.** $3^3u^6(v^0)^3=27u^6$, $v\ne0$ sesuai konvensi pangkat nol.

**E37.** $18/12=3/2$, $a^{2-5}=1/a^3$, $b^{7-3}=b^4$. Hasil $3b^4/(2a^3)$ dengan $a,b\ne0$ dari penyebut semula.

**E38.** Binomial derajat 5, koefisien 9 dan -2.

**E39.** $5x^2-2x+y-8$ memiliki empat suku: $5x^2,-2x,y,-8$. Sebelum membuka kurung, komponen aditif terluar ada tiga.

**E40.** $2p^2-5p+3p^2+12p=5p^2+7p$. $(x+5)^2(x-1)(x+5)^3=(x+5)^5(x-1)$. $(4x-3)(4x+3)=16x^2-9$; suku tengah berlawanan dan saling menghilangkan.

**E41.** $(2a-5)^2=(2a-5)(2a-5)=4a^2-10a-10a+25=4a^2-20a+25$. Kedua pasangan silang menghasilkan suku tengah.

**E42.** Pertama semua rasional karena penyebut konstan 5 nonnol; kedua semua rasional kecuali -7. Ruas kiri $y$ dapat dihitung dari setiap nilai $x$ yang diizinkan.

#### 12. Evaluasi penguasaan tanpa kunci

1. Tentukan jenis dan himpunan solusi $8x-6=8x-6$, $8x-6=8x+2$, dan $8x-6=10$.
2. Buktikan bahwa menambahkan satu ekspresi terdefinisi ke kedua ruas mempertahankan himpunan solusi, lalu buktikan syarat nonnol untuk kali/bagi.
3. Selesaikan $z-(-13)=22$, $z+9.66=-2.51$ dan $-17z=35$.
4. Selesaikan $(4/15)k=-7/12$ dengan dua metode; cek hasil eksak.
5. Selesaikan $4[2(x-3)+5]-6x=3(2x-1)-5$ dan tunjukkan langkah distribusi.
6. Selesaikan $(3x+5)/8-(x-2)/6=x/12$ menggunakan LCD.
7. Selesaikan $(x+1)/(x-2)=4/3$ serta $(x-2)/(x-2)=0$. Catat domain.
8. Buktikan rumus umum solusi $ax+b=cx+d$, termasuk kasus $a=c$.
9. Isolasi $k$ pada $5ak/(2b)+c=4c+7$. Beri semua kasus nol yang penting dan substitusikan $a=2,b=3,c=-1$.
10. Isolasi $\rho$ pada $J=(3\rho-\sigma)/\tau$. Kapan bentuk asal terdefinisi? Verifikasi secara simbolik.
11. Selesaikan $(4x-1)^2=9/4$; nyatakan mengapa dua cabang diperlukan.
12. Berikan contoh dua persamaan dengan domain berbeda dan bentuk hasil penyederhanaan yang sama tetapi himpunan solusi berbeda.
13. Sederhanakan $(3x^0y^2)^2$, $16u^2v^6/(8u^5v^2)$ dan $(p-3)^2(p+1)^3(p-3)$ dengan syarat yang tepat.
14. Seseorang menjawab dari $4x(x-2)=12(x-2)$ bahwa solusi tunggal $x=3$. Identifikasi kesalahan, tentukan semua solusi dan cek satu per satu.

Target penguasaan: sedikitnya 12 soal benar. Butir 2, 7, 8, 9, 11, dan 14 menguji kesalahan konseptual yang penting; ulangi jika gagal meskipun skor total mencapai target.

#### 13. Ringkasan pengetahuan dan kelanjutan

| Gagasan | Status epistemologis |
|---|---|
| Solusi dan ekuivalensi | Definisi tentang himpunan nilai yang memenuhi |
| Identitas, kontradiksi, bersyarat | Klasifikasi berdasarkan himpunan solusi relatif terhadap domain |
| Tambah/kurang kedua ruas | Teorema; operasi balik dengan invers aditif |
| Kali/bagi kedua ruas | Teorema bila faktor nonnol; bukti melalui invers perkalian |
| Rumus $ax+b=cx+d$ | Akibat operasi ekuivalen dan analisis tiga kasus |
| Persamaan literal | Pilih target, jadikan huruf lain parameter; domain asal dipertahankan |
| Persamaan penyebut peubah | Definisi dan batas sebelum transformasi; cek kandidat pada asal |
| Kuadrat sederhana | Identitas selisih kuadrat dan hukum hasil kali nol; dua cabang |
| Variasi review | Hukum operasi dan representasi; penguasaan terintegrasi |
| Pemeriksaan substitusi | Bukti kelayakan kandidat, tetapi bukan bukti bahwa semua solusi telah ditemukan tanpa ekuivalensi |

Bab ini menyelesaikan teknik utama serta jenis latihan review R2 §5.2–5.4. R1 §5 hlm. 37–40 bagian persamaan kini diajarkan (termasuk bentuk kuadrat dari latihan), dan §6 bagian invers, uji silang serta kasus pembagi tak nol diperkuat. R1 §5 dan §6 tetap terbuka di ledger karena model pertumbuhan/penyusutan, konversi, campuran, dan identitas yang dipetakan sebelumnya harus dilengkapi atau diaudit lagi. Bagian B dari Bab 1.3 akan membahas R2 §5.5–5.6 serta model R1 hlm. 41 dan 46–51. Kita sengaja tidak menggabungkan begitu saja semua masalah terapan ke bab teknik agar pembaca bisa berlatih menemukan solusi sebelum menghadapi persoalan menemukan **persamaan**.

Kredit keseluruhan: [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009/PDF 2010, §5.2–5.4 hlm. 278–298 (hingga sebelum §5.5)](REFERENCES.md#r2), termasuk latihan review dan latihan di halaman batas; [R1 Lang, Basic Mathematics, 1971, Bab 1 §5 hlm. 37–40 dan §6 hlm. 42–46, 48–49](REFERENCES.md#r1); [H10](REFERENCES.md#h10). Contoh, bukti struktur dan latihan disusun orisinal.

### Bab 1.3 B — Dari bahasa sehari-hari ke model matematika

*Bagian B Bab 1.3. Prasyarat: operasi bilangan, pecahan/persen (0.1–0.3), hukum aljabar (1.1–1.2), dan [teknik menyelesaikan persamaan](books/basic-math/ch01-03-equations.md).*

#### 1. Sebelum mencari jawaban, temukan pertanyaannya

Di sebuah ruang baca, 63 buku tersusun di dua lemari. Lemari kedua berisi sembilan buku lebih banyak daripada lemari pertama. Berapa buku ada di masing-masing lemari?

Jika kita hanya melihat angka 63 dan 9, kita bisa melakukan banyak perhitungan: $63+9$, $63-9$, $63/9$, dan seterusnya. Tidak ada aturan aritmetika yang menentukan operasi mana relevan. Pertanyaan ini memerlukan keputusan mengenai **hubungan** antara besaran.

Tetapkan $x$ sebagai jumlah buku lemari pertama. Karena lemari kedua berisi sembilan lebih banyak, isinya $x+9$. Seluruhnya 63, sehingga

```math
x+(x+9)=63.
```

Kurangi 9, bagi 2: $x=27$. Lemari kedua $x+9=36$. Kita periksa bukan hanya $27+36=63$, melainkan juga $36-27=9$ dan kedua jawaban merupakan hitungan bulat nonnegatif. Baru sesudah itu jawaban memiliki makna.

Dalam bagian A, persamaan sudah diberikan. Di bagian ini, tugas yang baru ialah **membangun persamaan dari informasi**, menguji apakah persamaan tersebut menyatakan informasi dengan benar, dan menerjemahkan hasil matematika kembali ke situasi.

##### 1.1 Apa itu model?

Kata *model* datang melalui Prancis dan Italia dari keluarga Latin *modulus*, ukuran kecil. Model matematika bukan benda nyata; ia adalah representasi yang memilih sebagian sifat benda atau peristiwa, lalu menjelaskan hubungan di antara sifat tersebut.

- **Kuantitas** (*quantity*, Latin *quantus*, berapa banyak atau berapa besar): besaran yang dapat dihitung atau diukur. Contoh jumlah buku, panjang tali, waktu perjalanan. Bukan nama buku atau warna tali.
- **Satuan** (*unit*, keluarga kata yang berkaitan dengan satu): pilihan ukuran acuan. Panjang 3 meter mencakup angka 3 dan satuan meter; angka 3 sendiri tidak mengungkap ukuran acuan.
- **Translasi verbal** (*translation*, dari Latin *transferre* melalui *translatus*, membawa melewati atau memindahkan): mengalihkan hubungan yang dinyatakan kata-kata ke simbol matematika. Penerjemahan tidak berarti mengganti setiap kata dengan operasi tanpa memperhatikan tata kalimat.
- **Asumsi model**: kondisi yang kita gunakan agar rumus relevan. Misalnya jumlah buku di lemari tetap selama dihitung; perjalanan mempunyai kelajuan rata-rata yang diberikan; campuran homogen dan volume aditif (dapat dijumlahkan tanpa koreksi).

Kesimpulan matematika mengikuti asumsi dengan pasti jika bukti benar. Tetapi kecocokan asumsi dengan dunia harus diperiksa: menganggap suatu motor bergerak konstan tidak otomatis membuatnya demikian. Ini merupakan pemisahan antara validitas deduksi dan validitas model.

#### 2. Kamus operasi yang memperhatikan arah

Mari mulai tanpa harus menyelesaikan persamaan. Huruf $x$ mewakili bilangan yang sama selama satu ungkapan; dua bilangan yang belum diketahui relasinya tidak otomatis dilambangkan dengan satu huruf.

| Ucapan | Bentuk | Alasan |
|---|---|---|
| $x$ ditambah 12 | $x+12$ | Tambahan terhadap x |
| 12 lebih banyak daripada $x$ | $x+12$ | Basis x, perubahan positif |
| $x$ dikurangi 12 | $x-12$ | Berangkat dari x |
| 12 dikurangi $x$ | $12-x$ | Berangkat dari 12 |
| 12 dikurangkan dari $x$ | $x-12$ | Awal pengurangan adalah x |
| 12 kurang dari bilangan $x$ dalam arti besar selisih 12 | $x-12$ | Bentuk kuantitas baru |
| Bilangan $x$ kurang dari 12 | $x<12$ | Pernyataan urutan, bukan ekspresi selisih |
| 4 kali $x$ | $4x$ | Perkalian |
| Seperenam dari $x$ | $x/6$ | Kalikan dengan $1/6$ |
| $x$ dibagi 8 | $x/8$ | $x$ adalah pembilang |
| 8 dibagi $x$ | $8/x,\ x\ne0$ | $x$ adalah penyebut |
| $x$ sama dengan 8 | $x=8$ | Dua ruas membentuk pernyataan |

Bahasa Inggris sering memakai *less than* dan *subtracted from*. Untuk frasa "6 less than a number", operasi yang tepat adalah $x-6$. Tetapi kalimat "a number is less than 6" berarti $x<6$. Tata kalimat menentukan apakah kata *less* menyatakan pengurangan atau relasi urutan. Demikian pula "ten divided by a number" berbeda dari "a number divided by ten".

Perkalian dan penjumlahan komutatif, tetapi pembagian dan pengurangan tidak. Susun dua pertanyaan setiap kali menemukan pengurangan atau pembagian: **dari mana kita mengurangi?** dan **apa yang kita bagi oleh apa?**

##### 2.1 Mengerti arti keseluruhan ekspresi

Perhatikan pasangan kalimat ini:

1. "Lima kali suatu bilangan, kemudian ditambah tujuh."
2. "Lima kali jumlah suatu bilangan dengan tujuh."

Yang pertama $5x+7$. Yang kedua $5(x+7)$. Pada kalimat kedua, objek perkalian bukan $x$ sendiri, melainkan jumlah $x+7$; tanda kurung menjaga urutan. Coba $x=2$: bentuk pertama 17, kedua 45. Keduanya tidak ekuivalen.

"Suatu bilangan dikurangi tiga, dibagi enam" paling aman diperjelas dengan tahapan. Misalkan setelah mengurangi tiga kita mendapat $T=x-3$. Hasil pembagian $T/6=(x-3)/6$. Jangan menulis $x-3/6$ jika yang dimaksud adalah membagi seluruh selisih.

"Dua puluh dibagi tujuh lebih banyak dari suatu bilangan" bisa tidak jelas tanpa penekanan. Bila "tujuh lebih banyak dari suatu bilangan" adalah satu besaran, maka $20/(x+7)$ dengan $x\ne-7$. Bila maksudnya "dua puluh dibagi suatu bilangan, kemudian tambah tujuh", bentuknya $20/x+7$ dengan $x\ne0$. Dalam soal akademik, koma, kata "hasilnya", dan susunan frasa membantu; dalam komunikasi nyata yang ambigu, nyatakan interpretasimu sebelum menghitung.

##### 2.2 Bahasa dapat menghasilkan persamaan non-linear

Tidak setiap kalimat dengan satu huruf merupakan persamaan linear.

"Suatu bilangan dikalikan bilangan yang lima lebih besar darinya, menghasilkan 84."

```math
x(x+5)=84.
```

Karena $x$ dikalikan ekspresi yang juga mengandung $x$, ekspansinya $x^2+5x=84$; ini kuadrat. Di sini hasil penerjemahan sudah benar walau metode linear tidak selalu dapat menyelesaikannya. Kita akan mempelajari penyelesaian kuadrat lengkap pada Bab 4.3.

"Empat ditambahkan pada hasil bagi bilangan dengan dirinya sendiri, menghasilkan sembilan." Tuliskan $x/x+4=9$ dengan syarat $x\ne0$. Pada domain tersebut $x/x=1$ sehingga ruas kiri 5 dan persamaan kontradiksi. Tanda sama dengan tidak menjamin adanya angka yang cocok.

Contoh frasa berlapis: “kurangi bilangan dengan empat, kalikan hasilnya dengan tiga lebih dari bilangan itu, lalu bagi keseluruhannya dengan dua kali bilangan ditambah satu; hasilnya lima kurang dari tujuh kali bilangan.” Lakukan langkah terpisah:

- $U=x-4$.
- $V=U(x+3)$.
- $W=V/(2x+1)$ dengan $x\ne-1/2$.
- $W=7x-5$.

Gabungkan menjadi $(x-4)(x+3)/(2x+1)=7x-5$. Tidak perlu terlebih dahulu menentukan metode penyelesaian untuk mengerti terjemahan. Keterampilan pertama adalah memberi ekspresi yang tepat.

*Kredit: [R2 Ellis–Burzynski, Elementary Algebra, §5.5 hlm. 298–304 sebelum §5.6](REFERENCES.md#r2), khususnya arah pengurangan, pecahan, pengelompokan, tanda baca dan terjemahan ekspresi berlapis; sejarah leksikal [H11](REFERENCES.md#h11).*

#### 3. Lima tahap pemodelan

Mari gunakan prosedur yang tetap, baik soal terasa mudah maupun sulit. Kita mendasarkan proses pada metode lima tahap R2, tetapi menambahkan pemeriksaan asumsi, satuan dan domain secara eksplisit.

1. **Tetapkan yang tidak diketahui.** Sebut besaran, satuan, dan himpunan nilai yang diperbolehkan. Misalnya $n$ hitungan paket, bukan $n$ “angka”.
2. **Buat hubungan matematika.** Pilih informasi yang relevan, nyatakan yang lain melalui peubah target, buat persamaan. Jika dua kuantitas berhubungan, satu peubah sering cukup.
3. **Selesaikan dengan hukum aljabar.** Pertahankan domain dan himpunan solusi. Bila bentuk bukan linear, pilih metode yang sesuai.
4. **Periksa dua hal secara terpisah.** Apakah perhitungan memenuhi persamaan yang dibuat? Apakah hasil juga memenuhi kalimat awal dan masuk akal pada domain? Cek satuan, batas fisik, dan apakah pertanyaan mempunyai solusi.
5. **Nyatakan kesimpulan.** Jawab semua besaran yang diminta, bukan sekadar nilai peubah. Beri satuan, status pendekatan jika ada, dan jelaskan jika tidak ada solusi.

##### 3.1 Contoh paling sederhana: mencari nilai awal

Harga fiktif sebuah barang tahun ini 86 satuan uang, naik 17 dari tahun sebelumnya. Tetapkan $x$ sebagai harga lama dalam satuan uang. Hubungan kenaikan tetap $x+17=86$. Kurangi 17: $x=69$. Cek $69+17=86$ dan harga nonnegatif. Jawaban harga sebelumnya 69 satuan.

Jika informasi yang diketahui adalah naik 17 **persen**, persamaan berbeda: $1.17x=86$. Kenaikan tetap dan kenaikan relatif tidak sama. Jangan mengganti $x+17$ dengan $1.17x$ tanpa memperhatikan satuan pada "17".

##### 3.2 Memilih satu peubah dasar

Di sebuah kebun, satu petak menghasilkan 2.75 kali panen petak lain. Total panen 112.5 kg. Tetapkan $x$ hasil petak kecil dalam kg, maka petak besar $2.75x$. Buat persamaan $x+2.75x=112.5$. Karena $3.75x=112.5$, diperoleh $x=30\text{ kg}$; petak besar $82.5\text{ kg}$. Cek total $30+82.5=112.5$, dan rasio $82.5/30=2.75$.

Di sini ada dua besaran ditanyakan, tetapi satu peubah bebas karena hubungan sudah menentukan satu besaran dari besaran lain. Jika hanya tahu total 112.5 tanpa rasio, ada banyak pasangan, bahkan dalam domain nonnegatif, misalnya $(20,92.5)$ dan $(40,72.5)$. Kita tidak boleh mengarang asumsi bahwa kedua petak sama besar.

##### 3.3 Membaca “lebih” secara tepat

Dua bilangan $x$ dan $y$ memiliki jumlah 71 dan bilangan kedua 19 lebih besar. Gunakan $y=x+19$. Maka $2x+19=71$ sehingga $x=26$ dan $y=45$. Jika instruksi berbunyi "bilangan kedua 19 kali pertama", gunakan $y=19x$, bukan $x+19$.

Skenario empat besaran: umur D $x$ bulan, C dua kali umur D, B tiga kali umur C, A dua kali umur B. Maka $D=x$, $C=2x$, $B=6x$, $A=12x$. Jika jumlah 252 bulan, $21x=252$, $x=12$. Jadi D 12, C 24, B 72 dan A 144 bulan. Cek seluruh rasio dan jumlah. Faktor berantai tidak dijumlahkan: dua kali tiga berarti enam kali. Ini adalah perkalian bersusun dengan komposisi hubungan.

*Kredit: [R2 §5.6 hlm. 304–308 dan 312](REFERENCES.md#r2), metode lima tahap, nilai awal, besaran dasar, rasio bertingkat dan pemeriksaan kelayakan.*

#### 4. Keliling, pembagian benda dan syarat bangun

**Keliling** (*perimeter*, Yunani *peri-* sekitar dan *metron* ukuran) adalah panjang mengelilingi batas bangun. Keliling persegi bersisi $s$ ialah $4s$, sebab memiliki empat sisi yang panjangnya sama. Untuk persegi panjang dengan panjang $l$ dan lebar $w$, $P=2l+2w$. Rumus ini menyatakan panjang, bukan luas. Satuan cm pada keliling berbeda dari $\mathrm{cm}^2$ pada luas.

##### 4.1 Model persegi panjang dan segitiga

Sebuah persegi panjang memiliki keliling 70 cm, dan panjangnya 2 cm lebih dari dua kali lebarnya. Tentukan ukuran.

Tetapkan $w>0$ dalam cm, lalu $l=2w+2$. Hubungan keliling:

```math
2w+2(2w+2)=70\quad\Longleftrightarrow\quad6w+4=70.
```

Jadi $w=11$ dan $l=24$. Cek $2(11+24)=70$ dan $24=2\cdot11+2$. Dimensi keduanya positif.

Sebuah segitiga sama kaki memiliki alas $a$ dan kedua kaki masing-masing $3a/2$. Jika keliling 48 cm, maka $a+2(3a/2)=4a=48$ sehingga $a=12$ dan kaki masing-masing 18 cm. Selain positif, ketiganya memenuhi batas segitiga: jumlah dua sisi terpendek $12+18=30$ lebih besar daripada sisi terpanjang 18.

**Noncontoh penting.** Sebuah segitiga diklaim mempunyai sisi dalam rasio $1:3:5$ dan keliling 36 cm. Tetapkan sisi terpendek $x>0$. Persamaan memberi $9x=36$ dan calon sisi 4,12,20. Akan tetapi, $4+12=16<20$. Tiga panjang ini tidak dapat menutup sebuah segitiga. Jadi tidak ada segitiga dengan kondisi tersebut. Perhitungan aritmetika benar, tetapi model yang hanya memakai keliling belum memasukkan semua syarat geometri. Kita akan membuktikan pertidaksamaan segitiga di geometri (Bab 5.1 sudah memulai konsep jarak); di sini kita gunakan sebagai batas keberadaan bangun.

##### 4.2 Membagi panjang atau isi

Sebuah pita 54 cm dipotong menjadi dua dengan bagian panjang empat kali bagian pendek dan tanpa kehilangan panjang dalam pemotongan. Model $x+4x=54$, $x=10.8$ cm dan $4x=43.2$ cm. Jika potongan memerlukan ruang 0.5 cm yang terbuang, jumlah dua bagian menjadi 53.5 cm, bukan 54; model berubah. Mengidentifikasi konservasi kuantitas memerlukan asumsi.

Sebuah wadah berisi 870 mL cairan mengisi empat cangkir sama besar dan tersisa 110 mL. Tetapkan $v$ kapasitas setiap cangkir (mL). $4v+110=870$ memberi $v=190$ mL. Cek $4\cdot190+110=870$. Jika sebagian cairan tumpah, persamaan tidak lagi lengkap tanpa besaran tumpahan.

*Kredit: [R2 §5.6 hlm. 305–306, 310–312](REFERENCES.md#r2), bentuk bangun, perbandingan panjang, pembagian dan sisa. Pemeriksaan kelayakan segitiga menyiapkan geometri dan membedakan solusi angka dari solusi konteks.*

#### 5. Hitungan diskret: berturut-turut dan tiket

Kata *consecutive* berhubungan dengan Latin *consequi*, mengikuti. Bilangan bulat berturut-turut memiliki jarak tepat satu: $n,n+1,n+2,\ldots$. Bilangan genap berturut-turut berjarak dua, seperti $2k,2k+2$; bilangan ganjil berturut-turut seperti $2k+1,2k+3$. Menulis $n,n+2$ saja tidak menjamin genap, karena $n$ bisa ganjil. Pilih bentuk yang menegakkan paritas sejak awal atau periksa paritas pada akhir.

##### 5.1 Jumlah yang mungkin dan mustahil

Tiga bulat berturut-turut jumlahnya 72. Pakai $n-1,n,n+1$. Jumlah $3n=72$, sehingga tengahnya 24 dan tiga angka 23,24,25. Jika jumlahnya 73, $n=73/3$ bukan bulat; tidak ada tiga bulat berturut-turut demikian.

Dua genap berturut-turut jumlahnya 78. Pakai $2k,2k+2$. Jumlah $4k+2=78$, sehingga $4k=76$, $k=19$. Angkanya 38,40. Untuk jumlah 80, $k=78/4=19.5$ bukan bulat. Jangan membulatkan $k$ menjadi 20; itu mengubah jumlah. Alternatif gunakan kongruensi 0.2: setiap jumlah dua genap berturut-turut kongruen 2 modulo 4, sedangkan 80 kongruen 0. Dua metode memberikan kesimpulan konsisten.

Dua ganjil berturut-turut memiliki jumlah $4k+4$, selalu habis dibagi 4. Jadi jumlah 90 mustahil, sedangkan 92 mungkin: $4k+4=92$, $k=22$, pasangan 45 dan 47. Ini lebih dari menebak; paritas memberi syarat umum untuk kemungkinan.

##### 5.2 Model pendapatan penjualan tiket

Ada 140 tiket terjual. Tiket biasa berharga 25 satuan uang; tiket khusus 40. Total penerimaan 4700. Berapa masing-masing tiket?

Tetapkan $x$ jumlah khusus; tiket biasa $140-x$. Karena semua tiket terhitung dalam total, $x$ bulat dengan $0\le x\le140$. Buat tabel.

| Jenis | Jumlah | Harga per tiket | Penerimaan |
|---|---:|---:|---:|
| Khusus | $x$ | 40 | $40x$ |
| Biasa | $140-x$ | 25 | $25(140-x)$ |
| Total | 140 | — | 4700 |

```math
40x+25(140-x)=4700
\ \Longleftrightarrow\ 15x+3500=4700
\ \Longleftrightarrow\ x=80.
```

Jumlah biasa $140-80=60$; cek $80+60=140$ dan $40(80)+25(60)=4700$. Syarat bulat terpenuhi. Jika total diganti 4701, calon $x=1201/15$ bukan bulat; data tidak mungkin benar dengan harga dan jumlah yang diberikan. Jika total 6000, calon $x=166\frac23$ juga melanggar kapasitas 140 tiket dan batas pendapatan maksimum $40(140)=5600$.

Tabel membantu menjaga satuan: (tiket) × (uang/tiket) = uang. Menjumlahkan $40+x$ tidak bermakna di model ini karena 40 adalah harga per tiket, sedangkan $x$ adalah jumlah tiket. Satuan mengungkap kekeliruan bahkan sebelum kita mencari nilai.

*Kredit: [R2 §5.6 hlm. 307–308 dan 312](REFERENCES.md#r2), bilangan berturut-turut dan contoh tak layak; [R1 Lang, Basic Mathematics, §6 hlm. 51](REFERENCES.md#r1), model dua jenis tiket satu peubah.*

#### 6. Persentase, kuantitas dasar dan perubahan bertahap

Dari 0.3, $p\%$ berarti $p/100$. Bila 24% dari jumlah asal sama dengan 54, tetapkan asal $x$. $(24/100)x=54$. Maka $x=54\cdot100/24=225$. Periksa $0.24\cdot225=54$. Bukan $54-24$, sebab 24 adalah angka persen terhadap basis, bukan jumlah unit.

##### 6.1 Mencari nilai sebelum perubahan

Produksi model tahun ini meningkat 18% dan mencapai 944 benda. Tahun lalu $p$ benda, sehingga $1.18p=944$. Maka $p=800$ benda. Periksa 18% dari 800 =144; jumlah baru 944. Solusi bulat. Jika 944 adalah perkiraan, kesimpulan 800 pun mungkin hanya perkiraan; model perlu menyatakan presisi data.

Kalimat “naik sebesar satu setengah kali produksi lama” perlu dibedakan dari “menjadi satu setengah kali produksi lama”. Bila lama $p$, yang pertama bertambah $1.5p$, hasil $2.5p$; yang kedua total $1.5p$. Bila hasil sekarang 3000, masing-masing menghasilkan lama 1200 atau 2000. Jika kalimat ambigu, tulis kedua interpretasi dan jangan diam-diam memilih satu.

##### 6.2 Persentase target dan kemajuan

Misalkan 560 entri harus dikumpulkan. Sebanyak $3/8$ target selesai, yaitu $(3/8)560=210$. Jika seseorang masih 7 entri di bawah kemajuan $3/8$, jumlah aktual 203. Kata "kurang tujuh dari tiga per delapan" mengubah hasil $210-7$, bukan targetnya menjadi 553 sebelum dihitung persentase. Satuan entri memberi petunjuk.

Jika dari target 250 entri selesai 96, proporsinya $96/250=0.384=38.4\%$. Untuk mencapai 60% diperlukan total $0.60(250)=150$, jadi tambahan 54. Jangan mengurangi $60-38.4=21.6$ lalu menyatakan 21.6 **entri**; itu selisih poin persentase.

##### 6.3 Penyusutan dalam beberapa tahap

Model stok material awal $M$. Pada tahap pertama 25% dari asal dipakai, tersisa $(3/4)M$. Pada tahap kedua 40% dari **yang tersisa** dipakai, sehingga tersisa $(3/5)(3/4)M=(9/20)M$. Jika akhir 90 satuan, maka $M=90(20/9)=200$ satuan. Cek: dari 200 berkurang 50 menjadi 150; lalu berkurang 60 menjadi 90. Total pengurangan 55% dari awal, bukan $25+40=65\%$.

Inilah kesalahan yang sering terjadi apabila kita membaca persentase tanpa menentukan basisnya setiap tahap. Dalam bentuk umum, fraksi terpakai pertama $p$ dan kedua $q$ dari sisa menghasilkan faktor sisa $(1-p)(1-q)$. Jika kedua tahap memakai fraksi dari jumlah awal, faktor sisa justru $1-p-q$. Model yang berbeda dapat memberikan jawaban berbeda walaupun dua angka $p,q$ sama.

*Kredit: [R2 §5.6 hlm. 306, 309, 311–312](REFERENCES.md#r2), persentase, nilai awal, rasio, kemajuan pecahan, perubahan bertahap; [R1 §5 hlm. 35 dan 41](REFERENCES.md#r1).*

#### 7. Kelajuan, waktu, jarak dan satuan fisika

*Rate* (laju) berasal dari keluarga kata Latin *rata*, perbandingan yang ditentukan. Sebuah laju mengaitkan perubahan besaran terhadap kuantitas lain, misalnya km per jam atau liter per menit. Untuk perjalanan pada kelajuan konstan $s$, waktu $t$, dan jarak $d$, model $d=st$. Jika $s$ adalah kelajuan rata-rata untuk satu bagian perjalanan, hubungan yang sama berlaku sebagai definisi rata-rata sepanjang bagian itu.

Pastikan satuan kompatibel. Jika $s=48$ km/jam dan $t=25$ menit, ubah waktu menjadi $25/60=5/12$ jam. Maka $d=48\cdot5/12=20$ km. Menulis $d=48\cdot25$ km keliru karena satuannya belum konsisten.

##### 7.1 Menyelesaikan waktu atau kelajuan

Diketahui jarak $9/4$ km dan kelajuan $15/2$ km/jam. $t=d/s=(9/4)(2/15)=3/10$ jam atau 18 menit. Cek $(15/2)(3/10)=9/4$ km. Jika kelajuan nol, $d=st$ hanya memberi $d=0$; untuk $d>0$ tidak ada waktu yang cocok. Jangan membagi nol dalam formula $t=d/s$.

Untuk $d=600$ m dan $t=40$ detik, laju rata-rata $600/40=15$ m/detik. Mengubah ke km/jam: $15$ m/detik dikali $3600$ detik/jam dibagi $1000$ m/km menjadi 54 km/jam. Faktor konversi bukan sekadar angka 3.6 yang dihafal, melainkan hasil penggantian satuan yang setara.

##### 7.2 Dua bagian perjalanan dengan total waktu

Sebuah kendaraan menempuh 270 km selama 5 jam. Pada bagian pertama kelajuan rata-rata 70 km/jam dan pada bagian lain 45 km/jam. Cari waktu masing-masing. Tetapkan $t$ jam untuk bagian 70 km/jam. Bagian lain $5-t$ jam; batas $0\le t\le5$.

| Bagian | Kelajuan (km/jam) | Waktu (jam) | Jarak (km) |
|---|---:|---:|---:|
| Pertama | 70 | $t$ | $70t$ |
| Kedua | 45 | $5-t$ | $45(5-t)$ |

```math
70t+45(5-t)=270\quad\Longleftrightarrow\quad25t=45
\quad\Longleftrightarrow\quad t=1.8.
```

Bagian pertama 1.8 jam atau 1 jam 48 menit, kedua 3.2 jam atau 3 jam 12 menit. Cek $126+144=270$, total 5 jam. Kelajuan rata-rata gabungan adalah $270/5=54$ km/jam, bukan $(70+45)/2=57.5$. Rata-rata kelajuan dua bagian harus diberi bobot waktu; rata-rata sederhana hanya berlaku jika waktunya sama.

Sebagai cek batas, untuk total 5 jam dengan kelajuan 45 atau 70, jarak harus berada antara 225 dan 350 km. Jika data mengklaim 400 km, tidak ada pembagian waktu nonnegatif yang bisa memenuhinya. Persamaan aljabar akan memberi calon $t>5$; penafsiran menolaknya.

##### 7.3 Arus, angin dan data tetap

Model serupa berlaku pada perjalanan perahu di dua arus atau pesawat dengan dua kelajuan terhadap tanah yang berbeda. Tidak diperlukan model aerodinamika jika kedua kelajuan bagian telah diketahui. Misalnya perahu bergerak sepanjang dua bagian sungai dengan kelajuan rata-rata 18 km/jam dan 8 km/jam terhadap tepi. Total 96 km dalam 8 jam. Tetapkan $t$ untuk bagian 18; $18t+8(8-t)=96$ sehingga $10t=32$ dan $t=3.2$ jam; bagian lambat 4.8 jam. Cek $57.6+38.4=96$. Yang dihitung ialah waktu dengan kelajuan yang diberikan, bukan hukum fisika yang menghasilkan angka tersebut.

##### 7.4 Densitas, suhu dan hubungan listrik

**Densitas** (*density*, massa per volume) dapat dimodelkan dengan $m=\rho V$ untuk bahan homogen, dengan $\rho$ densitas, $m$ massa, $V$ volume. Akar kata Inggris terkait *dense* dari Latin *densus*, rapat. Jika massa $270$ gram dan volume $90\mathrm{cm}^3$, $\rho=270/90=3\mathrm{g/cm}^3$. Bila densitas $3$ dan massa 150 gram, volumenya $50\mathrm{cm}^3$. Syarat $V>0$ untuk menghitung densitas, dan $\rho>0$ untuk mengisolasi volume. Ini contoh formula literal dari Bagian A.

Skala suhu Celsius $C$ dan Fahrenheit $F$ berkaitan melalui

```math
C=\frac59(F-32),\qquad
F=\frac95C+32.
```

Bentuk kedua diperoleh mengalikan persamaan pertama dengan $9/5$, lalu menambah 32. Misalnya $F=77$ memberi $C=25$; jika $C=-10$ maka $F=14$. Konversi memuat penggeseran titik acuan, sehingga bukan sekadar mengalikan angka dengan konstanta. Cek kesamaan $C=-40$ dan $F=-40$: $F=(9/5)(-40)+32=-72+32=-40$.

Untuk hubungan listrik sederhana pada resistor ideal yang memenuhi hukum Ohm, pakai $E=IR$, dengan tegangan $E$ dalam volt, arus $I$ dalam ampere, resistansi $R$ dalam ohm. Jika $E=9$ dan $I=0.03$, $R=9/0.03=300$ ohm. Karena $I\ne0$, pembagian sah. Ini latihan aljabar dan satuan dengan data hipotetis; bukan pengukuran perangkat nyata maupun petunjuk eksperimen listrik.

##### 7.5 Rasio skala dan waktu model

Jika sinyal dalam model bergerak dengan laju tetap, dua lintasan dengan jarak berasio $1:14$ membutuhkan waktu berasio sama. Jika lintasan pendek memerlukan 6 menit, lintasan panjang memerlukan 84 menit. Tetapi jika kelajuan lintasan kedua berbeda, rasio waktu tidak lagi sama. Jika diketahui panjang model benda A 720 unit dan itu 16 kali panjang benda B, $16b=720$ sehingga $b=45$ unit. Rasio antarbenda (massa partikel imajiner, ukuran objek astronomi, energi) memberi metode sama; angka hasil tetap bersifat perkiraan apabila perbandingan asal hanya perkiraan.

Ada pula contoh laju waktu relatif dalam R2. Kata *dilation* terkait Latin *dilatare*, memperluas; **dilatasi waktu** dalam model ini berarti hubungan dua selang waktu melalui faktor yang diberikan. Kita tidak perlu menurunkan relativitas untuk latihan persamaan. Misalkan diberikan model $\tau=0.60T$, $\tau$ waktu yang terbaca pada jam A dan $T$ selang acuan pada jam B, keduanya dalam tahun. Jika $T=15$ tahun, $\tau=9$ tahun. Jika $\tau=12$ tahun, $T=20$ tahun. Bila jam B menunjukkan tahun 2100 saat mulai, dalam model kedua akan menunjukkan 2120 ketika 12 tahun tercatat pada jam A. Angka 0.60 ialah asumsi soal, bukan hukum umum untuk semua gerak. Relasi antara faktor waktu dan kelajuan, serta kemungkinan percepatan atau perubahan kerangka, memerlukan fisika yang tidak kita buktikan di sini.

*Kredit: [R1 §6 hlm. 46–51](REFERENCES.md#r1), hubungan d=st, waktu dua kecepatan, densitas, konversi Fahrenheit–Celsius, persamaan listrik; [R2 §5.6 hlm. 307, 309–310, 312–313](REFERENCES.md#r2), rasio skala serta latihan laju waktu yang diberikan.*

#### 8. Campuran dan prinsip konservasi

Dalam soal campuran, tuliskan dua besaran yang berbeda: jumlah keseluruhan dan jumlah komponen yang dilacak. Jika 500 gram larutan terdiri dari 12% zat terlarut menurut massa, massa zat itu $0.12(500)=60$ gram. Sisanya 440 gram. Persen ialah fraksi dari massa total, bukan massa zat itu sendiri.

**Konsentrasi** (*concentration*) di sini berarti rasio jumlah komponen terhadap total campuran, untuk basis yang ditentukan. Kata berkaitan dengan Latin *centrum*, pusat, melalui *concentrate*. Kita harus memakai jenis rasio yang sama di semua tahap, misalnya gram/gram, atau liter/liter hanya jika asumsi volume aditif benar. Campuran yang kita gunakan di sini adalah model aritmetika ideal; tidak semua bahan mencampur secara aditif dalam pengukuran volume, dan tidak semua komponen benar-benar tidak menguap.

**Konservasi** (*conservation*, dari Latin *conservare*, menjaga tetap utuh) dalam model berarti komponen yang dilacak tidak berubah tanpa masuk atau keluar. Tidak mengharuskan jumlah total tetap: menambah air menaikkan total tetapi mungkin tidak mengubah jumlah zat terlarut.

##### 8.1 Rasio dua komponen

Model cairan dua komponen total 162 mL. Komponen B 3.5 kali volume A. Misalkan A $x$, B $3.5x$. Dengan asumsi jumlah volume aditif, $4.5x=162$, maka A 36 mL dan B 126 mL. Periksa $36+126=162$ dan $126/36=3.5$. Jika hanya satu komponen diminta, jawab yang diminta; tidak perlu mengarang konsentrasi lain.

##### 8.2 Pengenceran dengan menambah pelarut

*Dilute* atau mengencerkan berasal dari Latin *diluere*, mencuci atau membuat lebih encer memakai air. Model: campuran 240 gram berisi 30% zat X. Tambahkan air murni sebanyak $w$ gram sehingga konsentrasi X menjadi 18%. Massa X tidak berubah, $72$ gram, karena air tidak membawa X.

```math
\frac{72}{240+w}=0.18
\ \Longleftrightarrow\ 72=0.18(240+w)
\ \Longleftrightarrow\ 240+w=400.
```

Maka $w=160$ gram. Cek campuran akhir 400 gram, X 72 gram, proporsi 18%. Syarat $w\ge0$; pembagi $240+w>0$. Mengurangi konsentrasi sebesar 12 poin persentase tidak berarti menambah tepat 12% dari massa awal: hubungan melibatkan penyebut yang berubah.

Rumus umum jika massa awal $M$, fraksi awal $p>0$, target $q>0$ dan $q\le p$, maka $pM=q(M+w)$, sehingga $w=M(p/q-1)$. Jika $q>p$, rumus memberi $w<0$, artinya penambahan air tidak dapat mencapai target lebih pekat. Jika $q=0$ dan zat X awal nonnol, tidak ada penambahan air berhingga yang membuat konsentrasi tepat nol. Angka mendekati nol, tidak sama dengan nol.

##### 8.3 Menambah komponen murni dari zat yang dilacak

Jika ada 15 gram X murni dan hendak membuat larutan ideal dengan fraksi X 25%, tambahkan $w$ gram air. Persamaan $15=0.25(15+w)$, total 60 gram, $w=45$ gram. Ini sebenarnya kasus pengenceran dengan $p=1$. Sebaliknya, jika campuran 80 g mengandung 20% X dan kita menambah **X murni**, massanya bukan tetap. Untuk target 50%: $16+w=0.5(80+w)$. Jadi $w=48$ g. Cek total 128 dan X 64, setengah.

##### 8.4 Mengganti sebagian campuran

Sebuah wadah berisi 12 liter campuran homogen, 25% komponen X. Kita keluarkan $r$ liter campuran, kemudian kembalikan volume total menjadi 12 liter dengan X murni. Berapa $r$ untuk target 70%?

Sebelum pembuangan ada 3 liter X. Ketika $r$ liter campuran dikeluarkan, asumsi homogen memberi X yang ikut terbuang $0.25r$. X tersisa $3-0.25r$. Ketika X murni sebanyak $r$ ditambahkan, jumlah X menjadi $3-0.25r+r=3+0.75r$. Total akhir tetap 12, sehingga

```math
3+0.75r=0.70(12)=8.4
\ \Longleftrightarrow\ 0.75r=5.4
\ \Longleftrightarrow\ r=7.2.
```

Batas $0\le r\le12$ terpenuhi. Cek setelah dikeluarkan 7.2 L: X terbuang 1.8 L, X tersisa 1.2 L dalam volume 4.8 L; setelah tambah 7.2 L X, X menjadi 8.4 L dalam 12 L. Tidak boleh membuang air murni bila masalah mengatakan campuran homogen dikeluarkan.

Secara umum, total awal/akhir $M$, fraksi awal $p$, fraksi pengganti $s$, target $q$, maka jumlah zat terlarut akhir $p(M-r)+sr=qM$. Jika $s\ne p$, $r=M(q-p)/(s-p)$. Cek batas $0\le r\le M$. Jika fraksi pengganti sama dengan fraksi asal, penggantian tidak mengubah konsentrasi: untuk target sama semua $r$ layak, target berbeda tidak mungkin. Ini kasus koefisien nol dari Bagian A, muncul kembali dalam model nyata.

##### 8.5 Penguapan dan batas kapasitas

*Evaporate* dari Latin *evaporare*, berkaitan dengan uap. Dalam model penguapan, pelarut keluar tetapi komponen yang dilacak tidak. Misal 300 gram campuran homogen memiliki 20% zat nonvolatil (tidak ikut menguap dalam model). Kita inginkan 40%. Jumlah zat 60 gram. Jika $e$ gram pelarut menguap, total akhir $300-e$ dan

```math
60=0.40(300-e)\quad\Longleftrightarrow\quad 300-e=150.
```

Jadi 150 gram pelarut harus hilang. Cek $60/150=0.40$ dan $150\le240$ (massa awal pelarut). Jika campuran hilang secara merata, bukan hanya pelarut, konsentrasinya tetap 20%; asumsi penguapan selektif menentukan rumus.

Sebuah wadah berkapasitas 10 L saat ini 4 L, dengan 75% X (3 L X). Untuk target 35%, penambahan pelarut tanpa pembuangan menuntut volume akhir $3/0.35=60/7\simeq8.57$ L, masih muat; tambahan $32/7\simeq4.57$ L. Untuk target 20%, volume akhir $3/0.20=15$ L, tidak muat. Volume maksimum 10 L memberi konsentrasi terkecil dalam operasi ini $3/10=30\%$. Jadi secara aritmetika kandidat tambahan 11 L memenuhi rasio, tetapi tidak memenuhi kapasitas.

**Pelajaran dari model campuran:** sebelum menulis persamaan, tentukan apakah total konstan, zat yang dilacak konstan, atau keduanya berubah. Pilihan operasi (menambah, membuang campuran, mengganti dengan komponen murni, atau menguapkan pelarut) harus dinyatakan, bukan ditebak.

*Kredit: [R1 §6 hlm. 47–48 dan 50–51](REFERENCES.md#r1), perubahan campuran melalui penambahan, penggantian, penguapan dan kapasitas; [R2 §5.6 hlm. 310–312](REFERENCES.md#r2), rasio isi dan perubahan pecahan.*

#### 9. Model berulang: kapan suatu ambang tercapai?

Bab 0.3 memberi formula $M_n=M_0r^n$ setelah $n$ periode dengan faktor perubahan tetap $r>0$. Ini bukan persamaan linear terhadap $n$ karena peubah berada di eksponen. Tetapi kita sudah dapat menjawab soal ambang dengan pembandingan berulang, tanpa logaritma. Jika $0<r<1$ dan $M_0>0$, setiap periode lebih kecil daripada sebelumnya. Jika $r>1$, sebaliknya.

##### 9.1 Penyusutan, jumlah sisa, dan ambang

Model menyatakan setiap 10 menit jumlah material tersisa 75% dari jumlah sebelumnya. Awal 1024 unit. Buat tabel dengan mengalikan $3/4$ setiap periode.

| Periode $n$ | Menit | Sisa |
|---:|---:|---:|
| 0 | 0 | 1024 |
| 1 | 10 | 768 |
| 2 | 20 | 576 |
| 3 | 30 | 432 |
| 4 | 40 | 324 |
| 5 | 50 | 243 |
| 6 | 60 | 182.25 |

Kapan pertama kali sisa tidak lebih dari separuh? Separuh 512, sehingga pada $n=2$ sisa 576 masih lebih besar, $n=3$ sisa 432 sudah kurang; pertama kali terdeteksi pada pemeriksaan menit ke-30. Kapan sekurangnya 70% awal telah hilang? Ini berarti sisa tidak lebih dari 30%, yaitu 307.2. Periode 4 memberi 324, periode 5 memberi 243. Pemeriksaan pertama yang memenuhi adalah 50 menit. Untuk 80% hilang, ambang sisa 204.8. Periode 5 masih di atas, periode 6 di bawah, sehingga 60 menit. Jangan membandingkan sisa dengan 70% jika yang diminta 70% telah hilang.

Jika perubahan benar-benar terjadi dalam lompatan pada batas tiap periode, waktu mencapai ambang memang peristiwa pada batas itu. Jika model hanya memberi pengamatan tiap 10 menit dan jumlah menurun terus di antaranya, kita hanya tahu ambang dilintasi dalam periode antara dua pengecekan, bukan waktu tepat. Ini penting untuk model populasi, karena hitungan individu diskret tidak selalu boleh bernilai pecahan; tabel merupakan model jumlah kontinu atau perkiraan.

##### 9.2 Pertumbuhan, lipat dua dan lipat tiga

Sebuah kuantitas berkembang 40% setiap tahun dalam model. Faktor $7/5=1.4$. Berapa tahun pertama ketika kuantitas setidaknya dua kali atau tiga kali asal? Tidak perlu mengetahui nilai awal jika positif: bagikan persamaan atau pertidaksamaan ambang dengan $M_0$. Faktor relatif $1,1.4,1.96,2.744,3.8416$ pada tahun 0 sampai 4. Lipat dua pada tahun ke-3; lipat tiga pada tahun ke-4. Jika pertanyaan “persis dua kali lipat” pada suatu waktu kontinu, perlu model perubahan di antara tahun, bukan hanya tabel tahunan.

##### 9.3 Menghitung nilai awal dan perkiraan

Jika suatu bahan setelah empat periode menyisakan 96 gram dan faktor sisa tiap periode $2/3$, maka $M_0(2/3)^4=96$. Bagi koefisien nonnol:

```math
M_0=96\cdot\left(\frac32\right)^4=96\cdot\frac{81}{16}=486.
```

Cek urutan 486,324,216,144,96. Bila model menyisakan seperdua setiap periode, mengganti faktor dengan $1/2$; bila yang **hilang** seperempat, faktor sisa $3/4$, bukan $1/4$. Jika data laporan pengukuran dibulatkan ke 96 gram terdekat, nilai balik 486 adalah perkiraan yang memakai 96 sebagai input, bukan bukti bahwa nilai awal tepat 486.

Contoh pembulatan jumlah diskret: model populasi rata-rata 12000 pada awal dan kehilangan 10% tiap periode, maka sesudah tiga periode $12000(0.9)^3=8748$. Ke ratusan terdekat 8700. Jika populasi sungguhan, variasi acak dan pembulatan harus ditetapkan terpisah; rumus ini hanya menentukan nilai model.

*Kredit: [R1 §5 hlm. 35–36, 39–41](REFERENCES.md#r1), pembagian berulang, penyusutan material/populasi, pembulatan, ambang separuh, 70%, 80%, lipat dua/lipat tiga; [R2 §5.6 hlm. 311](REFERENCES.md#r2), pemulihan jumlah awal pada tahap berulang.*

#### 10. Review pengetahuan sebagai jembatan

R2 memeriksa kembali garis bilangan, pangkat, nilai mutlak, domain dan persamaan setelah latihan pemodelan. Kita gunakan review untuk melihat apakah kemampuan menafsirkan simbol tetap terjaga.

**Koordinat** bilangan pada garis bilangan ialah angka yang memberi posisi relatif titik terhadap titik asal 0 pada skala tertentu. Titik yang diasosiasikan dengan 3 berada tiga unit ke arah positif. Angka dan titik tidak identik sebagai objek; koordinat adalah label numerik dari titik berdasarkan skala.

Eksponen bulat positif menentukan banyak faktor identik dalam hasil kali berulang; $a^4=a\cdot a\cdot a\cdot a$. Jangan keliru menafsirkannya menjadi $4a$.

**Nilai mutlak** (*absolute value*, kata *absolute* terkait Latin *absolutus*, terlepas atau lengkap) menyatakan jarak bilangan ke nol. Definisi aljabarnya ialah

```math
|a|=\begin{cases}a,&a\ge0,\\-a,&a<0.\end{cases}
```

Misal $|-7|=7$, $|5|=5$, $|0|=0$. Jika $a<0$, lawannya $-a$ positif; kita tidak mengubah setiap minus menjadi plus secara sembarangan. Penafsiran jarak dan pembuktian sifat nilai mutlak dituntaskan di 2.1.

Domain $y=(x+2)/(x-3)$ melarang $x=3$, bukan $x=-2$ karena pembilang boleh nol. Jika $4p-11=9$, $p=5$; identitas $5p+7=5p+7$ berlaku untuk semua $p$ dalam domain, sedangkan $5p+1=5p+9$ kontradiksi. Review bentuk beberapa operasi: $3(2x-1)-4x=2(3-x)$ memberi $2x-3=6-2x$ sehingga $4x=9$, $x=9/4$. Cek kedua ekspresi = $3/2$. Kita tidak harus belajar semuanya dari awal setiap kasus baru; kemampuan memahami model bertumpu pada teknik yang telah diajarkan.

*Kredit: [R2 review §5.5 hlm. 304 dan §5.6 hlm. 313](REFERENCES.md#r2); pengetahuan prasyarat dari 0.1–1.3 A.*

#### 11. Latihan bertingkat

Gunakan lima tahap pada soal penerapan. Untuk latihan 1–12, fokus pada ekspresi/persamaan dan domain; jika soal tidak meminta solusi, jangan mengubahnya menjadi tugas mencari solusi. Gunakan skenario hipotetis, bukan sebagai klaim data dunia nyata.

**A. Terjemahan yang akurat**

1. Tulis “15 lebih banyak daripada bilangan itu”, “15 dikurangkan dari bilangan itu”, “bilangan itu dikurangkan dari 15”.
2. Tulis “negatif 13 ditambah bilangan itu”, “seperlima dikurangi bilangan itu”, dan “seperlima dari bilangan itu”.
3. Tulis persamaan “tiga kali suatu bilangan sama dengan 18 lebih dari dua kali bilangan itu”.
4. Bedakan "enam kali bilangan, lalu ditambah dua" dan "enam kali jumlah bilangan dengan dua".
5. “Bilangan dikurangi empat, kemudian hasilnya dibagi sebelas, dan hasil akhirnya 2.5.”
6. “Sembilan dibagi jumlah bilangan dan tujuh menghasilkan lima.” Tulis domain.
7. “Bilangan ditambah tiga dibagi dua kali bilangan dikurangi sembilan; hasil bagi adalah 4.” Anggap dua frasa pembilang/penyebut masing-masing satu kuantitas.
8. “Dua kali bilangan dikurangi enam, kemudian hasilnya dibagi empat; hasil itu dibagi tiga dan menjadi tujuh.”
9. “Bilangan ditambah lima lalu dikalikan dua lebih dari bilangan itu, hasil 32.” Apakah hasil terjemah linear?
10. “Bilangan dibagi dirinya sendiri ditambah enam, hasilnya dua.” Tulis dua interpretasi jika posisi "ditambah enam" ambigu beserta domain.
11. “Bilangan dikurangi satu, dikalikan empat kurang dari tiga kali bilangan, hasilnya dibagi dua lebih dari bilangan, sama dengan enam lebih dari bilangan.”
12. Tulis persamaan “sembilan kurang dari bilangan sama dengan 2.607” dan “dua per tiga dari bilangan sama dengan lima per tujuh”.

**B. Model, satuan, dan domain diskret**

13. Suatu harga model naik 14 menjadi 98 satuan uang. Temukan harga awal.
14. Lima kurang dari tiga perempat suatu bilangan adalah $7\frac14$. Temukan bilangan.
15. Sebuah persegi berkeliling 92 cm. Sebutkan panjang sisinya.
16. Persegi panjang panjangnya tujuh cm lebih dari tiga kali lebar; keliling 94 cm. Tentukan dimensi dan cek.
17. Segitiga mempunyai satu sisi $x$ dan dua sisi masing-masing $2x$. Keliling 65 cm. Bandingkan dengan segitiga rasio $1:4:7$ berkeliling 60 cm; apakah masing-masing mungkin?
18. Suatu batang 36 m dipotong menjadi panjang pendek dan panjang lain $2.6$ kali panjang pendek, tanpa rugi potong. Tentukan keduanya.
19. Sebuah kotak isi 1050 mL memenuhi lima gelas sama besar, menyisakan 175 mL. Tentukan kapasitas tiap gelas.
20. Kuantitas A adalah 2 kali B; B adalah 4 kali C; C adalah 3 kali D. Jumlah mereka 400. Cari masing-masing.
21. Jumlah dua bilangan ganjil berturut-turut adalah 100. Tentukan pasangan; bagaimana jika jumlah 102?
22. Jumlah tiga bilangan genap berturut-turut adalah 90. Temukan; bagaimana jika 91?
23. Tiga bulat berturut-turut jumlahnya -24. Tentukan.
24. Terjual 180 tiket dengan harga 30 dan 50 satuan uang, total 6900. Hitung masing-masing jenis; apakah total 6902 layak?
25. Suatu bilangan ketika dikuadratkan menjadi 169. Temukan semua kemungkinan pada rasional; bagaimana bila bilangan itu panjang nonnegatif?

**C. Persen, rasio, dan laju**

26. 7.5% dari jumlah awal adalah 42. Tentukan awal.
27. Produksi naik 15% sehingga sekarang 874 benda. Berapa produksi lama? Cek hitungan bulat.
28. Produksi menjadi $1.8$ kali lama dan menghasilkan 360; bagaimana jika yang dimaksud bertambah sebesar $1.8$ kali lama? Jelaskan dua kemungkinan.
29. Dari target 720 entri, sudah $\frac58$ selesai. Jika sebenarnya masih 9 di bawah tingkat tersebut, berapa entri aktual?
30. Bahan awal berkurang 20%, lalu dari sisa berkurang 25% lagi. Jika akhir 120 gram, hitung awal.
31. Jarak lintasan $7/6$ km, kelajuan sama $14/3$ km/jam. Cari waktu dalam jam dan menit.
32. Perjalanan 6 jam menempuh 330 km dengan kelajuan rata-rata 60 km/jam pada satu bagian dan 45 km/jam pada bagian lain. Cari waktu masing-masing.
33. Sebuah perahu menempuh 84 km selama 7 jam, dengan kelajuan bagian hilir 16 km/jam dan hulu 9 km/jam dalam model. Tentukan waktu di masing-masing bagian.
34. Benda homogen bermassa 480 g dan volume 160 $\mathrm{cm}^3$; cari densitas. Jika massa berubah menjadi 210 g pada bahan yang sama, berapa volume?
35. Konversi $F=95$ ke Celsius dan $C=-15$ ke Fahrenheit.
36. Model resistor ideal memiliki tegangan 12 volt dan arus 0.04 ampere. Cari resistansinya dengan satuan.
37. Model waktu dua jam $\tau=(3/5)T$. Temukan $\tau$ jika $T=40$ jam; temukan $T$ jika $\tau=21$ tahun. Jika waktu acuan mulai tahun 2100 pada kasus kedua, tahun berapa berakhir?
38. Dalam model skala lama objek A berukuran 22 kali B dan A bernilai 550 satuan. Tentukan B. Jika laju sinyal konstan dan jarak kedua 22 kali jarak pertama, waktu pertama 4 menit, berapa waktu kedua?

**D. Campuran dan laju perubahan berulang**

39. Campuran 198 gram terdiri atas B yang 4.5 kali massa A. Temukan massa keduanya.
40. Campuran 150 gram berisi 40% X. Tambahkan pelarut murni agar konsentrasi X 25%. Hitung jumlah tambahan.
41. Ada 24 gram X murni, hendak dibuat campuran 30% X menurut massa. Berapa pelarut ditambahkan?
42. Campuran 180 gram memiliki 20% X; tambahkan X murni untuk mencapai 50%. Berapa penambahan?
43. Wadah 20 L berisi campuran 30% X berdasarkan volume. Keluarkan sebagian campuran homogen lalu ganti dengan X murni agar menjadi 65%. Hitung volume yang dikeluarkan (asumsikan aditif).
44. Campuran 200 g dengan 15% X tidak menguap; pelarut menguap hingga konsentrasi X 30%. Hitung massa pelarut hilang dan cek batasnya.
45. Wadah kapasitas 8 L berisi 5 L campuran dengan 40% X. Tambahkan pelarut untuk target 25% atau 20%; periksa apakah masing-masing muat.
46. Kuantitas model awal 1600 unit, setiap ronde berkurang seperlima dari sisa. Hitung jumlah sesudah tiga dan enam ronde; kapan pertama kali sisa tak lebih dari setengah, lalu kapan sekurangnya 70% dan 80% hilang?
47. Model bertambah 30% tiap periode. Temukan periode pertama ketika mencapai dua kali dan tiga kali asal.
48. Setelah tiga ronde penyusutan dengan faktor sisa $3/5$ jumlah akhir 108 satuan. Berapa awal?
49. Model 7000 unit turun dengan faktor $4/5$ per bulan. Hitung setelah dua dan empat bulan, kemudian bulatkan ke seratus terdekat; bedakan hasil model dan pembulatan.

**E. Review dan pemeriksaan model**

50. Beri definisi aljabar $|a|$, dan nilai $|-9.5|$. Jelaskan arti eksponen positif di $(3/4)^5$ dan koordinat titik 2.5.
51. Tentukan domain $y=(x-2)/(x+8)$. Klasifikasikan $7x+1=7x+1$ dan $7x+1=7x+4$.
52. Selesaikan $6(2x+3)-5x=4(2x+1)-7$ dan cek. Terjemahkan: "empat kurang dari suatu bilangan dikalikan negatif tiga menghasilkan lima lebih besar bilangan semula".

#### 12. Pembahasan latihan

**A1.** $x+15$, $x-15$, $15-x$; arah pada dua pengurangan berbeda.

**A2.** $-13+x$, $1/5-x$, $x/5$.

**A3.** $3x=2x+18$.

**A4.** $6x+2$ dan $6(x+2)$; kurung menunjukkan objek perkalian.

**A5.** $(x-4)/11=2.5$.

**A6.** $9/(x+7)=5$; domain $x\ne-7$.

**A7.** $(x+3)/(2x-9)=4$; domain $x\ne9/2$.

**A8.** $\big[(2x-6)/4\big]/3=7$.

**A9.** $(x+5)(x+2)=32$, ketika dibuka mengandung $x^2$, bukan linear.

**A10.** $x/(x+6)=2$ untuk $x\ne-6$, atau $x/x+6=2$ untuk $x\ne0$. Yang kedua kontradiksi karena ruas kiri 7 pada domain.

**A11.** $(x-1)(3x-4)/(x+2)=x+6$ dan $x\ne-2$.

**A12.** $x-9=2.607$, $(2/3)x=5/7$.

**B13.** $x+14=98$ memberi 84. Cek 84+14=98.

**B14.** $(3/4)x-5=29/4$. Tambah 5: $(3/4)x=49/4$. Kali $4/3$: $x=49/3$. Cek $49/4-20/4=29/4$.

**B15.** $4s=92$, $s=23$ cm; keliling $4\cdot23=92$ cm.

**B16.** $2w+2(3w+7)=94$, $8w=80$, $w=10$ cm, $l=37$ cm. Cek $2(10+37)=94$.

**B17.** $5x=65$, $x=13$, sisi lain 26 dan 26; semua positif dan $13+26>26$. Untuk rasio 1:4:7, $12x=60$, calon sisi 5,20,35; $5+20<35$, mustahil membentuk segitiga.

**B18.** $3.6x=36$, $x=10$ m, bagian lain 26 m; total 36.

**B19.** $5v+175=1050$, $v=175$ mL. Cek $875+175=1050$.

**B20.** Misal D $x$, C $3x$, B $12x$, A $24x$. Jumlah $40x=400$, $x=10$. D 10, C 30, B 120, A 240; cek jumlah 400.

**B21.** $4k+4=100$ sehingga $k=24$, pasangan 49 dan 51. Untuk 102, tidak habis dibagi 4, mustahil.

**B22.** Pakai $2k-2,2k,2k+2$. $6k=90$, $k=15$: 28,30,32. Jumlah 91 ganjil, padahal tiga genap jumlahnya genap; mustahil.

**B23.** $3n=-24$, $n=-8$; yaitu -9,-8,-7.

**B24.** $50x+30(180-x)=6900$, $20x=1500$, $x=75$ jenis mahal, biasa 105. Cek $3750+3150=6900$. Jika total 6902, $x=1502/20$ bukan bulat, tidak layak.

**B25.** $x^2-169=(x-13)(x+13)=0$; $x=\pm13$. Panjang nonnegatif hanya 13.

**C26.** $0.075x=42$, $x=560$. Cek 42.

**C27.** $1.15p=874$, $p=760$, peningkatan 114; jumlah 874, bulat.

**C28.** Menjadi 1.8 kali: $1.8p=360$, $p=200$. Bertambah 1.8 kali: $2.8p=360$, $p=900/7$ (sekitar 128.57); bila benda harus bulat, data eksak interpretasi kedua tak layak tanpa pembulatan. Jangan menyamakan tambahan dan total.

**C29.** $(5/8)720=450$, aktual 441 entri.

**C30.** $0.8\cdot0.75M=120$, $0.6M=120$, $M=200$ gram; sisa tahap pertama 160, tahap kedua 120.

**C31.** $(7/6)/(14/3)=1/4$ jam =15 menit. Cek $(14/3)(1/4)=7/6$.

**C32.** $60t+45(6-t)=330$, $15t=60$, $t=4$ jam, bagian lambat 2 jam. Cek 240+90=330 km.

**C33.** $16t+9(7-t)=84$, $7t=21$, $t=3$ jam hilir, 4 jam hulu; jarak 48+36=84 km.

**C34.** $480/160=3\mathrm{g/cm}^3$. Volume baru $210/3=70\mathrm{cm}^3$.

**C35.** $(5/9)(95-32)=35^\circ$C; $(9/5)(-15)+32=5^\circ$F.

**C36.** $R=12/0.04=300$ ohm, cek $0.04\cdot300=12$ volt.

**C37.** $(3/5)40=24$ jam. $T=21\cdot5/3=35$ tahun, tahun akhir 2135, dengan asumsi model faktor tetap.

**C38.** $22b=550$, $b=25$ unit. Waktu panjang $22\cdot4=88$ menit karena laju tetap.

**D39.** $x+4.5x=198$, $x=36$ gram A, $4.5x=162$ gram B. Cek total dan rasio.

**D40.** X awal 60 g; $60=0.25(150+w)$ memberi total 240 g, tambahan 90 g.

**D41.** $24=0.30(24+w)$, total 80 g, tambah 56 g pelarut.

**D42.** X awal 36 g, $36+w=0.5(180+w)$, sehingga $0.5w=54$, $w=108$ g. Cek $144/288=0.5$.

**D43.** X awal 6 L, dikeluarkan $0.30r$, ditambah $r$ X, target 13 L. Jadi $6+0.7r=13$, $r=10$ L. Cek 3 L X terbuang, tersisa 3 L X, lalu naik 13 L dalam total 20 L.

**D44.** X awal/akhir 30 g. $30=0.30(200-e)$ memberi total 100 g dan $e=100$ g, tidak melebihi pelarut awal 170 g.

**D45.** X awal 2 L. Untuk 25%, total 8 L, tambah 3 L, tepat muat. Untuk 20%, total 10 L, tambahan 5 L, melebihi kapasitas 8 L; tidak layak dengan penambahan saja.

**D46.** Faktor sisa $4/5=0.8$. Sesudah tiga ronde $1600(0.8)^3=819.2$, sesudah enam ronde $419.4304$. Separuh 800: ronde 3 lebih besar, ronde 4 $655.36$ di bawah; pertama ronde 4. Sisa 30% =480: ronde 5 $524.288$, ronde 6 $419.4304$, pertama ronde 6. Sisa 20% =320: ronde 7 $335.54432>320$, ronde 8 $268.435456$, pertama ronde 8.

**D47.** Faktor berturut-turut $1.3,1.69,2.197,2.8561,3.71293$: dua kali pertama periode 3, tiga kali pertama periode 5.

**D48.** $M(3/5)^3=108$, $M=108\cdot125/27=500$. Urutan 500,300,180,108.

**D49.** Dua bulan $7000(0.8)^2=4480$, empat bulan $7000(0.8)^4=2867.2$. Dibulatkan ke ratusan: kira-kira 4500 dan 2900; hasil model belum dibulatkan adalah 4480 dan 2867.2.

**E50.** $|a|=a$ bila $a\ge0$, dan $-a$ bila $a<0$. Jadi $|-9.5|=9.5$. Eksponen 5 menghitung lima faktor $3/4$ yang sama. Titik 2.5 adalah posisi 2.5 unit dari nol pada arah positif.

**E51.** Domain $x\ne-8$; persamaan pertama identitas, kedua kontradiksi ($1=4$ setelah mengurang $7x$).

**E52.** Kiri $12x+18-5x=7x+18$, kanan $8x+4-7=8x-3$. Maka $x=21$. Cek $7(21)+18=165=8(21)-3$. Terjemahan $-3(x-4)=x+5$.

#### 13. Evaluasi penguasaan tanpa kunci

1. Terjemahkan “tujuh dikurangkan dari suatu bilangan, hasilnya dikalikan satu lebih banyak dari bilangan itu, seluruh hasil dibagi tiga lebih sedikit dari bilangan.” Nyatakan domain.
2. Jelaskan perbedaan “20 dibagi bilangan, ditambah 6” dan “20 dibagi jumlah bilangan dengan 6”. Mengapa tanda koma dapat mengubah model?
3. Tiga bilangan ganjil berturut-turut jumlahnya 147. Selesaikan; bagaimana bila jumlahnya 148?
4. Temukan dimensi sebuah persegi panjang dengan keliling 124 m, panjang tiga meter lebih dari dua kali lebar.
5. Total 250 tiket dari dua harga 16 dan 24, penerimaan 5000. Hitung jumlah tiap jenis dan batas kelayakan total.
6. Produksi akhir 1040 setelah peningkatan 30%; hitung nilai awal. Jika kemudian dari jumlah baru turun 30%, apakah kembali ke nilai awal?
7. Bahan berkurang 35% lalu 20% dari sisa; akhir 156 g. Hitung massa awal dengan persamaan yang menjelaskan basis.
8. Kendaraan menempuh 390 km selama 6 jam dengan dua kelajuan 80 dan 50 km/jam; temukan durasi masing-masing dan rata-rata gabungan.
9. Jika massa 250 gram dan densitas $5/2\mathrm{g/cm}^3$, hitung volume. Konversi suhu $C=15$ ke Fahrenheit.
10. Campuran homogen 500 gram berisi 18% X; tambahkan pelarut agar 12%. Hitung massa pelarut dan jelaskan komponen mana yang dipertahankan.
11. Campuran 15 L berisi 40% X; keluarkan dan ganti dengan X murni untuk target 80%. Berapa yang dikeluarkan? Bedakan modelnya dari pengenceran biasa.
12. Wadah kapasitas 7 L berisi 4 L campuran 50% X. Apakah penambahan pelarut bisa mencapai 30%? Bagaimana dengan 25%? Beri alasan.
13. Model sisa per ronde $3/4$, nilai awal 2560; tentukan ronde pertama ketika jumlah hilang sekurangnya 80%. Nyatakan ambang sisa dan bandingkan dua ronde bertetangga.
14. Model jumlah bertambah 25% per ronde, cari ambang pertama kali melampaui empat kali nilai awal. Jelaskan mengapa jumlah awal tidak perlu diketahui.
15. Buat soal sendiri yang persamaan linear memberi kandidat suatu pecahan tetapi domain harus bulat. Tunjukkan mengapa kandidat bukan jawaban konteks.
16. Buat dua soal yang sama-sama memakai angka 12, 30 dan 40, tetapi satu memakai proporsi dan satu memakai selisih tetap; tulis model serta jelaskan asumsi yang masing-masing dibutuhkan.

Gerbang penguasaan: sedikitnya 13 benar dan dua soal buatan sendiri masuk akal. Butir 1, 5, 7, 11, 12, 13, dan 15 harus menunjukkan domain, unit, pola basis, atau batas yang relevan. Jika bentuk aljabar benar tetapi model salah, ulangi tahap pertama dan kedua, bukan sekadar berlatih operasi lebih cepat.

#### 14. Ringkasan dan lintasan sumber

| Objek | Alasan yang membenarkan |
|---|---|
| Ekspresi dari kalimat | Arti frasa, arah operasi, tanda kurung serta urutan |
| Peubah dasar dan batasnya | Definisi dan konteks masalah, bukan tebakan |
| Formula keliling/rasio/satuan | Definisi ukuran dan asumsi bentuk atau kecepatan tetap |
| Dua besaran terkait | Substitusi hubungan yang diberikan, satu peubah bebas |
| Model campuran | Neraca komponen dan pilihan apakah total atau komponen tetap |
| Ambang perubahan berulang | Formula pangkat ditambah urutan monoton dan cek dua periode |
| Jawaban yang tidak layak | Domain, kelayakan geometri, kapasitas, atau diskret menolak kandidat |
| Pemeriksaan terakhir | Substitusi ke persamaan dan cek setiap informasi awal |

Dengan Bagian A dan B, Bab 1.3 telah meliputi teknik persamaan, pemodelan dan latihan review R2 §5.2–5.6. Audit isi R1 §5 kini bisa ditutup lintas Bab 0.3 dan Bab 1.3: aturan rasional, bukti irasionalitas, kalkulasi faktorial/binomial, persamaan termasuk bentuk kuadrat sederhana, aproksimasi akar dan seluruh keluarga model ambang/periode telah diajarkan. R1 §6 masih memiliki kewajiban pembuktian identitas hasil bagi polinomial dan parameter lingkaran di 4.1, 4.2, 6.3d dan 14.1; model satuan/perjalanan/campuran sudah mendapat pembahasan di Bagian B. Status lengkap pada ledger tidak akan diberikan sampai seluruh bukti dan jenis latihan terkait selesai.

Kredit keseluruhan: [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009/PDF 2010, §5.5 hlm. 298–304, §5.6 hlm. 304–313 hingga sebelum §5.7](REFERENCES.md#r2); [R1 Lang, Basic Mathematics, 1971, §5 hlm. 35, 39–41, §6 hlm. 46–51](REFERENCES.md#r1); [H11](REFERENCES.md#h11) untuk asal istilah. Seluruh skenario, angka, penyajian, latihan, tabel dan pembahasan disusun untuk Math-Machine. Model ilmiah di sini memakai asumsi soal, bukan pengukuran aktual.

Bagian berikutnya Bab 1.4: bagaimana membaca pernyataan matematika, hipotesis, kuantor dan bukti.

### Bab 1.4 — Logika, pembuktian, himpunan dan notasi

Kamu telah belajar bahwa suatu persamaan dapat diubah tanpa mengubah himpunan solusinya, asalkan perubahan itu sah dan syaratnya dipertahankan. Sekarang kita akan belajar membaca alasan matematis itu sendiri. Mengapa sebuah contoh tidak membuktikan hukum umum? Apa perbedaan antara membuktikan sebuah implikasi dan membuktikan kebalikannya? Mengapa dua koleksi yang tampak berbeda bisa merupakan himpunan yang sama? Ini bukan bab tambahan tentang hafalan simbol. Ini adalah alat membaca semua bab berikutnya.

**Prasyarat:** [Bab 0.2](books/basic-math/ch00-02-arithmetic.md) (faktor dan paritas), [0.3](books/basic-math/ch00-03-rational.md) (pecahan dan irasionalitas), [1.1](books/basic-math/ch01-01-language.md) (objek dan simbol), [1.2](books/basic-math/ch01-02-operation-laws.md) (hukum operasi), serta [1.3 A](books/basic-math/ch01-03-equations.md) (persamaan dan domain). Tidak perlu mengenal kalkulus, logika simbolik lanjut atau pemrograman.

**Sasaran penguasaan.** Setelah bab ini, kamu semestinya mampu mengubah klaim verbal menjadi kalimat yang lengkap; menyatakan domain dan kuantor; menegasikan klaim termasuk syarat batas; membaca arah suatu implikasi; membuktikan kedua arah ekuivalensi; memilih bukti langsung, kontraposisi atau kontradiksi; membuktikan kesamaan himpunan melalui dua inklusi; membedakan indeks dari nilai; dan merapikan notasi tulisan sendiri.

#### 1. Membaca matematika bukan perlombaan menyelesaikan halaman

Bayangkan kamu mulai membaca suatu pembuktian. Di tengahnya tertulis bahwa jumlah dua bilangan ganjil adalah genap. Kamu paham kalimat itu, tetapi belum yakin alasannya. Tidak perlu membaca seluruh buku dari awal lagi. Kembali ke definisi ganjil pada Bab 0.2. Misalkan kedua bilangan adalah $2r+1$ dan $2s+1$. Jumlahnya $2(r+s+1)$, sehingga merupakan kelipatan 2. Sekarang kamu bisa melanjutkan paragraf semula dengan satu kewajiban yang sudah dipenuhi.

Sebuah buku harus diurutkan berdasarkan halaman, tetapi hubungan antarkonsep tidak harus berbentuk satu garis. Gunakan tiga putaran:

1. **Pratinjau:** lihat judul, sasaran, pernyataan hasil, satu contoh serta daftar istilah. Tujuannya melihat tujuan perjalanan, bukan menyatakan sudah menguasai.
2. **Pembacaan aktif:** ikuti setiap pernyataan; tandai kata yang belum didefinisikan; cari bab prasyarat ketika diperlukan. Berhenti jika sebuah langkah penting tidak mempunyai alasan. Kerjakan contoh tanpa melihat baris berikutnya. Jika terlalu sulit, baca bentuk yang lebih sederhana dahulu.
3. **Konsolidasi:** tulis dengan bahasamu sendiri, lakukan latihan baru, dan jelaskan mengapa kondisi tertentu diperlukan. Kembali lagi ke bagian yang gagal, bukan hanya soal yang salah.

Urutan buku adalah rute aman untuk membangun bukti secara sistematis, tetapi tidak menghalangi penjelajahan. Sebagai latihan, lihat [geometri 5.1](books/basic-math/geometry/ch05-01-points-lines-distance.md) dan amati istilah jarak; kemudian kembali pada operasi bilangan yang menjadi alat ukurnya. Kamu boleh membaca hasil geometri sebelum dapat membuktikannya. Beri tanda **belum dibuktikan** apabila kamu masih menggunakannya sebagai motivasi. Tidak semua paragraf perlu dibaca dengan kecepatan sama: ulasan yang sudah dapat kamu jelaskan boleh dilewati; pernyataan baru perlu ditelaah.

Buat catatan dua kolom: di kiri langkah yang kamu baca, di kanan alasan dan prasyaratnya. Contoh: dari $3x=12$ ke $x=4$, alasannya membagi kedua ruas dengan 3, yang bukan nol. Jangan menulis "dipindah" saja jika itu menyembunyikan operasi. Catatan ini juga membantu menemukan kesalahan penulis, bukan hanya kesalahan pembaca.

*Kredit pedagogis:* [R1](REFERENCES.md#r1), Interlude §1, hlm. 93–94, tentang beberapa cara membaca dan hubungan prasyarat. Rute tiga putaran dan latihan catatan di atas disusun baru.

#### 2. Pernyataan dan perangkat pengetahuan

##### Kartu istilah inti

| Istilah | Asal kata dan intuisi | Arti dalam bab ini |
|---|---|---|
| Logika (logic) | Yunani *logikē*, berkaitan dengan *logos*, nalar | Aturan menilai hubungan penalaran dan kesimpulan, bukan sekadar perasaan masuk akal. |
| Proposisi (proposition) | Keluarga kata *propose*, Latin *proponere*, mengajukan sesuatu | Kalimat deklaratif yang mempunyai nilai benar atau salah dalam konteks yang ditentukan. |
| Predikat (predicate) | Latin *praedicare*, menyatakan | Kondisi yang bergantung pada satu atau beberapa objek, misalnya $P(n)$: "$n$ genap". |
| Hipotesis (hypothesis) | Yunani *hypotithenai*, meletakkan sebagai dasar | Syarat yang diasumsikan dalam argumen, bukan sesuatu yang otomatis benar untuk semua keadaan. |
| Kesimpulan (conclusion) | Latin *concludere*, menutup atau mengakhiri | Pernyataan yang hendak diturunkan. |
| Aksioma (axiom) | Yunani *axiōma*, sesuatu yang dianggap layak diterima | Titik awal suatu sistem; tidak dibuktikan dari aturan sistem itu sendiri. |
| Deduksi (deduction) | Latin *deducere*, menuntun dari suatu asal | Menarik hasil dengan aturan inferensi dari informasi yang telah diterima. |
| Bukti (proof) | Latin *probare*, menguji atau membuktikan | Rangkaian alasan yang sah hingga mencapai klaim. |
| Teorema (theorem) | Yunani *theōrēma*, berhubungan dengan melihat atau mengamati | Hasil matematis yang sudah ditetapkan melalui bukti; bukan pengamatan saja. |

*Kredit leksikal:* [H12](REFERENCES.md#h12). Sejarah kata membantu mengingat, bukan menjadi definisi formal. *Kredit akademik:* R1, Interlude §2, hlm. 94–98; hubungan dengan [Bab 1.2](books/basic-math/ch01-02-operation-laws.md).

Perhatikan enam jenis tulisan:

| Tulisan | Jenis | Apakah bisa diberi benar atau salah sekarang? |
|---|---|---|
| $8+9$ | Ekspresi | Tidak; menunjukkan nilai, bukan pernyataan. |
| $8+9=17$ | Proposisi numerik | Ya, benar. |
| $8+9=18$ | Proposisi numerik | Ya, salah. |
| $3x+1=10$ | Persamaan terbuka | Bergantung pada $x$. |
| "Cari nilai $x$!" | Instruksi | Tidak; ini permintaan tindakan. |
| "Semua bilangan bulat memiliki kuadrat tak negatif." | Klaim umum | Ya, benar; perlu alasan umum. |

Jangan menyebut semua tulisan yang belum kita mengerti sebagai salah. Kalimat yang salah memiliki makna yang jelas. Tulisan yang belum menetapkan objek atau konteks dapat belum cukup jelas untuk dinilai. Sebagai contoh, "$u+v$" tidak menentukan apakah $u,v$ bilangan, vektor atau objek lain; operasi penjumlahannya harus didefinisikan. Bahkan sesudah benda-benda itu diketahui, ekspresi bukan kalimat deklaratif.

##### Dari definisi ke bukti

Definisi menjelaskan cara istilah digunakan. Bilangan bulat $n$ disebut kelipatan 5 ketika ada bilangan bulat $k$ sehingga $n=5k$. Definisi ini menentukan apa yang harus dipenuhi; bukan dugaan empiris tentang bilangan. Teorema: jumlah dua kelipatan 5 merupakan kelipatan 5. Buktinya berbeda dari definisinya. Ambil $a=5r$, $b=5s$ dengan $r,s\in\mathbb Z$. Maka

```math
a+b=5r+5s=5(r+s).
```

Karena jumlah dua bilangan bulat masih bulat, definisi kelipatan berlaku pada $a+b$. Pembuktian memakai aturan yang sudah disediakan. Tidak ada kebutuhan mengukur benda untuk menetapkan hasil itu.

Kita menggunakan logika klasik di buku ini: pada setiap penilaian lengkap, suatu proposisi bernilai benar atau salah, dan tidak keduanya. Ini adalah kerangka penalaran yang kita pilih; bukan klaim bahwa setiap pertanyaan dunia nyata mudah dijawab. Sebuah proposisi matematis bermakna bisa belum kita ketahui kebenarannya. Tidak mengetahui apakah $P$ benar berbeda dengan mengetahui $\neg P$ benar. Kebenaran suatu kalimat, bukti yang sudah dimiliki, dan tingkat keyakinan pribadi adalah hal berbeda.

#### 3. Kuantor: kapan sebuah kondisi menjadi klaim?

*Kredit akademik:* R1, Interlude §2, hlm. 96–97 (kalimat lengkap dan domain). Simbol kuantor dijelaskan sebagai pengembangan eksplisit; sejarah notasi [H13](REFERENCES.md#h13).

**Kuantor** (*quantifier*) berasal dari keluarga *quantify*, Latin pertengahan *quantificare*, terkait *quantus* (berapa banyak). Ia mengatur untuk objek mana sebuah predikat dinyatakan berlaku. Bukan operasi menghitung nilai, melainkan bagian dari bahasa pernyataan.

Ambil $P(x)$ sebagai kondisi $3x=7$. Kita belum menentukan apakah benar. Berikut adalah cara berbeda untuk mengikat $x$ pada suatu pernyataan.

| Kalimat | Notasi singkat | Nilai / makna |
|---|---|---|
| Ada bilangan rasional dengan $3x=7$. | $\exists x\in\mathbb Q:\ 3x=7$ | Benar: $x=7/3$. |
| Ada bilangan bulat dengan $3x=7$. | $\exists x\in\mathbb Z:\ 3x=7$ | Salah. |
| Semua bilangan rasional memenuhi kondisi itu. | $\forall x\in\mathbb Q,\ 3x=7$ | Salah: $x=0$ tidak memenuhi. |
| Tidak ada bilangan bulat yang memenuhi. | $\neg\exists x\in\mathbb Z:\ 3x=7$ | Benar. |
| Untuk setiap bilangan real, jika $3x=7$ maka $x<3$. | $\forall x\in\mathbb R,\ (3x=7\Rightarrow x<3)$ | Benar; satu solusi $7/3<3$. |

$\forall$ dibaca "untuk setiap"; $\exists$ dibaca "ada setidaknya satu". Tanda $\neg$ menegasikan klaim. Huruf $\mathbb Z,\mathbb Q,\mathbb R$ berturut-turut menyatakan bilangan bulat, rasional, real. Real mencakup bilangan rasional dan irasional; struktur real kita perinci di Bab 2.1. Domain adalah kumpulan objek yang sedang kita izinkan, bukan angka hasil suatu operasi.

**Kuantor universal** mengikat semua anggota domain; universal berarti mencakup keseluruhan (keluarga kata *universe*). **Kuantor eksistensial** memastikan keberadaan minimal satu anggota yang memenuhi syarat (keluarga kata *exist*, Latin *exsistere*). "Ada" tidak berarti "tepat satu". Untuk membuktikan keberadaan, memberi satu contoh sah cukup. Untuk menyatakan keunikan, perlu alasan bahwa tidak ada kandidat lain yang memenuhi. Misalnya $x^2=16$ mempunyai dua solusi real, $4$ dan $-4$; klaim keberadaan benar tetapi klaim tepat satu salah.

Variabel yang sudah diikat oleh kuantor disebut **terikat**; variabel yang masih bergantung pada konteks luar disebut **bebas**. Misalkan $\exists x\in\mathbb R:\ x+y=3$. $x$ terikat, sedangkan $y$ bebas sampai dideklarasikan. Jika $y$ real tertentu, memilih $x=3-y$ selalu bekerja. Kita dapat menulis klaim lengkap: $\forall y\in\mathbb R,\exists x\in\mathbb R:\ x+y=3$. Perhatikan urutan kuantor. Jika ditukar menjadi $\exists x\in\mathbb R,\forall y\in\mathbb R:\ x+y=3$, klaim salah: $y=0$ memaksa $x=3$, sementara $y=1$ memaksa $x=2$. Tidak mungkin memilih satu $x$ yang sekaligus keduanya. Perbedaan ini kelak penting untuk definisi limit.

##### Menegasikan tanpa membuang kasus batas

Negasi (*negation*, Latin *negatio* dari *negare*, menyangkal) menyatakan kondisi yang benar persis ketika kondisi asli salah. Bukan sekadar mengganti tanda plus menjadi minus. Pada real, trikotomi (*trichotomy*, unsur *tri-* tiga dan *-tomy* pemotongan; tepat satu di antara $a<b$, $a=b$, $a>b$) merupakan sifat urutan yang akan kita tata pada Bab 2.1. Dengan sifat ini:

```math
\begin{aligned}
\neg(a>b)&\Longleftrightarrow a\le b,\\
\neg(a\ge b)&\Longleftrightarrow a<b,\\
\neg(a=b)&\Longleftrightarrow a\ne b.
\end{aligned}
```

Contoh: jika $a=b=5$, pernyataan $a> b$ salah. Negasinya harus benar. $a<b$ juga salah, sehingga bukan negasi yang benar. Tanda $\le$ mempertahankan kejadian sama dengan. Simbol $a\not> b$ dan $a\le b$ menyatakan kondisi sama pada real.

Apa negasi "semua anggota memenuhi $P$"? Bukan "semua gagal". Cukup ada satu yang gagal. Dan lawan "ada yang memenuhi" adalah "semua tidak memenuhi".

```math
\begin{aligned}
\neg(\forall x\in D,\ P(x))&\Longleftrightarrow\exists x\in D:\neg P(x),\\
\neg(\exists x\in D:\ P(x))&\Longleftrightarrow\forall x\in D,\ \neg P(x).
\end{aligned}
```

**Alasan:** jika tidak ada satu pun objek yang gagal, semua objek memenuhi. Jika tidak ada satu pun objek yang memenuhi, setiap objek gagal. Kedua formulasi juga berlaku pada domain kosong: "semua memenuhi" tidak mempunyai penyangkal, sedangkan "ada yang memenuhi" salah karena tidak mempunyai saksi. Istilah **saksi** di sini adalah contoh konkret yang menegakkan klaim eksistensial; bukan kesaksian orang.

Contoh: negasi "untuk setiap bilangan bulat $n$, $n^2>0$" ialah "ada bilangan bulat $n$ sehingga $n^2\le0$". Saksi $n=0$. Satu saksi ini membatalkan klaim universal asli. Kita menyebutnya **kontra-contoh** (*counterexample*): objek yang memenuhi domain tetapi melanggar kesimpulan klaim umum. Kata *counter-* bermakna melawan; contoh bukan penyangkal jika melanggar hipotesis sejak awal. Kredit etimologi [H12](REFERENCES.md#h12); untuk negasi relasi, R2 §2.2, hlm. 49.

#### 4. Implikasi: panah yang tidak boleh dibaca terbalik

*Kredit akademik:* R1, Interlude §2, hlm. 94–96; [Bab 1.2](books/basic-math/ch01-02-operation-laws.md) dan [1.3 A](books/basic-math/ch01-03-equations.md).

**Implikasi** (*implication*, keluarga kata *imply*, dari *implicare*, melibatkan atau mengandung akibat) adalah hubungan "jika $P$, maka $Q$". Kita tulis $P\Rightarrow Q$. $P$ hipotesis, $Q$ kesimpulan. Pernyataan ini menuntut bahwa jika $P$ terpenuhi, $Q$ harus terpenuhi. Dalam logika klasik satu-satunya kasus yang membuat implikasi salah ialah $P$ benar dan $Q$ salah.

| $P$ | $Q$ | $P\Rightarrow Q$ |
|---|---|---|
| Benar | Benar | Benar |
| Benar | Salah | Salah |
| Salah | Benar | Benar |
| Salah | Salah | Benar |

Tabel ini adalah **konvensi makna** implikasi material, bukan hasil eksperimen. Mengapa dua baris terakhir benar? Implikasi hanya memasang tuntutan pada keadaan yang memenuhi hipotesis. Bila hipotesis gagal, keadaan tersebut tidak melanggar tuntutan. Tidak berarti kesimpulan itu telah terbukti. Misalkan semua kotak berisi tepat 12 benda jika tertutup rapat. Kotak yang terbuka dan berisi nol benda tidak menyangkal pernyataan tersebut; kotak tertutup yang berisi satu benda akan menyangkalnya. Contoh kotak hanya menggambarkan makna logis, bukan aturan fisika.

##### Arah utama dan kebalikannya

**Converse** atau konvers (Latin *conversus*, dari *convertere*, memutar arah) adalah $Q\Rightarrow P$. **Kontraposisi** (*contraposition*, akar Latin *contra* dan *ponere*, menempatkan berlawanan) adalah $\neg Q\Rightarrow\neg P$. Bentuk $\neg P\Rightarrow\neg Q$ sering disebut invers implikasi; jangan campurkan dengan invers perkalian di Bab 0.3.

Misalkan $n$ bulat, $P$: "$6\mid n$"; $Q$: "$3\mid n$". Notasi $d\mid n$ berarti $n=dk$ untuk suatu bulat $k$.

- Arah utama benar: dari $n=6k$ didapat $n=3(2k)$, dan $2k$ bulat.
- Konvers salah: $n=9$ kelipatan 3 tetapi bukan 6.
- Kontraposisi benar: bila $n$ bukan kelipatan 3 maka tidak mungkin kelipatan 6.
- Invers salah: $n=9$ bukan kelipatan 6 tetapi masih kelipatan 3.

Bukan hanya dua kalimat yang terdengar mirip. Kontraposisi ekuivalen dengan implikasi awal: kedua klaim salah persis ketika $P$ benar dan $Q$ salah. Konvers ekuivalen dengan invers, bukan otomatis dengan arah awal. Dalam bukti kamu boleh membuktikan kontraposisi daripada arah asli, tetapi tidak boleh membuktikan konvers saja dan menyatakan masalah selesai.

Contoh geometri: setiap persegi mempunyai empat sudut siku-siku; tidak setiap bangun dengan empat sudut siku-siku merupakan persegi. Persegi panjang berukuran sisi 3 dan 7 adalah penyangkal arah balik. Kita memakai definisi intuitif persegi dan persegi panjang di sini; pembahasan konstruksi geometri akan dilakukan dalam domain yang sama. Jangan menggunakan gambar yang tampak persegi sebagai bukti bahwa sisi-sisinya sama panjang.

##### Syarat perlu, syarat cukup, dan ekuivalensi

**Perlu** (*necessary*, Latin *necessarius*) berarti wajib dipenuhi oleh kasus yang dimaksud; **cukup** (*sufficient*, Latin *sufficere*, memadai) berarti keberlakuannya sudah menjamin target. Bila $P\Rightarrow Q$, maka $P$ cukup untuk $Q$ dan $Q$ perlu untuk $P$.

- "$n$ kelipatan 6 **hanya jika** kelipatan 3": arah $P\Rightarrow Q$.
- "$n$ kelipatan 3 **jika** kelipatan 6": arah yang sama.
- "$n$ kelipatan 6 **jika** kelipatan 3": klaim lain, salah.

Dalam kalimat biasa, "jika" dan "hanya jika" kadang terasa sama. Ubah ke panah sebelum memutuskan apa yang harus dibuktikan. Gunakan bahasa "jika $P$, maka $Q$" secara eksplisit jika frasa pendek membingungkan.

**Ekuivalensi** (*equivalence*, keluarga *equal* dan *value*; lihat Bab 1.1) ditulis $P\Leftrightarrow Q$, dibaca "jika dan hanya jika". Ini menuntut kedua implikasi. Contoh universal untuk $t$ real:

```math
4t-3=9 \Longleftrightarrow t=3.
```

Bukti ke kanan: tambahkan 3 kedua ruas, sehingga $4t=12$, lalu bagi 4. Bukti ke kiri: dari $t=3$ substitusi $4(3)-3=9$. Catat kedua alasan, bukan sekadar menaruh panah berkepala dua. Jika satu langkah berupa pengkuadratan, arah balik bisa gagal; contoh $t=-5$ menggenapkan $t^2=25$, tetapi tidak memenuhi $t=5$.

#### 5. Tiga cara membangun bukti

*Kredit akademik:* R1, Interlude §2, hlm. 94–96; tinjau kembali R1 Bab 1 §4–5 melalui Bab 0.2–0.3. Kontradiksi berasal dari Latin *contradicere*, mengatakan sesuatu yang berlawanan ([H12](REFERENCES.md#h12)).

##### Bukti langsung

Tujuan: untuk setiap $a,b$ bulat, bila $a$ dan $b$ kelipatan 7, maka $a-b$ kelipatan 7. Langkah:

1. Ambil $a,b$ sembarang bilangan bulat dengan hipotesis tersebut.
2. Definisi memberikan bulat $r,s$ dengan $a=7r$, $b=7s$.
3. Distribusikan: $a-b=7r-7s=7(r-s)$.
4. $r-s$ bulat karena bulat tertutup terhadap pengurangan.
5. Oleh definisi keterbagian, $7\mid(a-b)$. Bukti selesai.

Satu kandidat seperti $14-7=7$ hanya contoh; langkah 1 mengambil sembarang pasangan dengan hipotesis sehingga kesimpulan umum.

##### Bukti kontraposisi

Tujuan: untuk setiap bulat $n$, bila $n^2$ genap maka $n$ genap. Lebih mudah membuktikan bahwa jika $n$ bukan genap maka $n^2$ bukan genap.

Berdasarkan pembagian dengan sisa 2 (Bab 0.2), setiap bulat genap atau ganjil. Maka $n$ tidak genap berarti $n=2k+1$ untuk bulat $k$.

```math
n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1.
```

Bagian dalam kurung adalah bulat; hasilnya ganjil, jadi tidak genap. Kontraposisi terbukti; dengan ekuivalensi logis, klaim asal juga terbukti. Di sini kita tidak sekadar mencoba $1,3,5$.

##### Bukti kontradiksi

Tujuan: tidak ada bilangan bulat terbesar. Misalkan kebalikannya benar: ada bulat terbesar $M$. Karena $M$ bulat, $M+1$ juga bulat. Karena $1>0$, $M+1>M$. Ini berlawanan dengan hipotesis bahwa setiap bulat paling besar $M$. Jadi asumsi keberadaan bilangan bulat terbesar harus ditolak.

Bentuk umum: untuk membuktikan $A$, andaikan $\neg A$. Gunakan asumsi itu, hasil terdahulu dan aturan deduksi hingga memperoleh dua klaim yang tidak dapat sama-sama benar. Dalam logika klasik, kita menyimpulkan $A$. Jika kontradiksi sebenarnya berasal dari premis palsu yang lain, bukti tidak sah. Jelaskan mana premis yang akan dilepas. Dalam [Bab 0.3](books/basic-math/ch00-03-rational.md), bukti irasionalitas $\sqrt2$ memakai asumsi pecahan paling sederhana; hasil paritas menunjukkan kedua komponennya masih dapat dibagi 2, berlawanan dengan pemilihan bentuk paling sederhana.

##### Memilih metode dan membaca status suatu klaim

| Bentuk target | Taktik awal | Tanda pemeriksaan |
|---|---|---|
| Semua anggota dengan kondisi tertentu memiliki sifat | Bukti langsung atau kontraposisi | Anggota sembarang, hipotesis dipakai. |
| Ada anggota yang memenuhi kondisi | Berikan saksi dan cek domain | Satu saksi cukup. |
| Tidak ada solusi | Kontradiksi atau analisis semua kemungkinan | Semua kandidat dieliminasi. |
| Dua kondisi ekuivalen | Dua arah, atau rangkaian ekuivalensi sah | Tidak ada arah hilang. |
| Klaim umum salah | Kontra-contoh | Memenuhi domain dan hipotesis namun gagal pada kesimpulan. |

Jika ingin membuktikan "semua $x$ real dengan $x^2>4$ memenuhi $x>2$", jangan memaksakan bukti. $x=-3$ memenuhi hipotesis tetapi membatalkan kesimpulan. Perbaikan yang benar adalah $x>2$ atau $x<-2$. Bukti bukan cara mempertahankan tebakan yang salah.

#### 6. Kesamaan objek, kesetaraan kondisi dan representasi fisik

*Kredit:* R1, Interlude §2, hlm. 97–98, dan [Bab 5.1](books/basic-math/geometry/ch05-01-points-lines-distance.md). Pembuktian teori kongruensi lengkap menunggu bab geometri.

Tanda $=$ untuk objek matematis dipakai ketika kedua sisi menunjukkan objek yang sama, meskipun bentuk penulisannya berbeda. $2/3$ dan $4/6$ adalah representasi bilangan rasional yang sama melalui definisi kesetaraan pecahan. Tetapi dua ruas garis di tempat berbeda tidak menjadi ruas garis yang sama hanya karena panjangnya sama.

Contoh: ruas dari titik koordinat $(0,0)$ ke $(2,0)$ dan ruas dari $(0,3)$ ke $(2,3)$ memiliki panjang 2 dalam geometri Euclid. Ruas pertama memuat $(1,0)$; ruas kedua tidak. Jadi himpunan titiknya berbeda. Yang sama adalah panjang keduanya. Kedua ruas **kongruen** (*congruent*, Latin *congruere*, bersesuaian): salah satu dapat dipindahkan ke yang lain dengan transformasi pelestari jarak. Di sini perpindahannya adalah translasi tiga satuan pada arah vertikal; teori formal isometri dan kongruensi pada unit geometri berikutnya.

Serupa dengan dua segitiga yang bergeser: ukuran sisi dan luasnya bisa sama, bangunnya kongruen, tetapi lokasinya tidak sama. Dua lingkaran dengan jari-jari 4 dan pusat berbeda kongruen; bila pusatnya berbeda, lingkaran bukan himpunan titik yang sama. Lebih umum, dalam geometri Euclid dua lingkaran kongruen jika dan hanya jika jari-jarinya sama: translasi pusat menyelaraskan dua lingkaran berjari-jari sama; sebaliknya transformasi pelestari jarak mempertahankan jari-jari (setengah diameter). Ini sketsa dengan hasil geometri yang akan diformalkan pada unit transformasi. Ekuivalensi pernyataan juga lain: "$2x=8$" dan "$x=4$" mempunyai kondisi kebenaran yang sama untuk $x$ real, bukan rangkaian simbol yang sama.

Kita perlu membedakan benda yang direpresentasikan dari objek representasinya. Sebuah ubin panjang 30 cm tidak identik dengan bilangan 30. Angka 30, satuan cm, definisi panjang serta prosedur pengukuran bersama-sama membentuk deskripsi fisik. Bila model mengasumsikan panjang tepat 30 cm, itu asumsi model. Meteran yang menunjukkan 30 cm adalah observasi dengan toleransi. Dari model dapat dideduksi keliling persegi dengan sisi 30 cm ialah 120 cm menggunakan aturan matematika; bukan jaminan pengukuran fisik akan persis 120 cm. Intuisi gambar sangat berguna untuk menemukan konjektur (*conjecture*, dari Latin *conicere*, menyatukan atau melempar bersama; dugaan yang hendak diuji); hasil deduktif ditetapkan dengan alasan selain penampilan gambar.

#### 7. Himpunan: dari kondisi ke kumpulan objek

*Kredit akademik:* R1, Interlude §3, hlm. 99–100 (hingga §4); sejarah simbol [H13](REFERENCES.md#h13), kosakata [H12](REFERENCES.md#h12).

**Himpunan** (*set*) dipahami sebagai koleksi objek yang ditentukan melalui anggotanya. Kata Inggris *set* memiliki sejarah makna kelompok/kumpulan; tidak perlu menafsirkan setiap makna biasa sebagai definisi matematis. **Elemen/anggota** (*element*, Latin *elementum*) ialah objek yang termasuk. **Subset** atau himpunan bagian terdiri atas *sub-* (di bawah) dan *set*: semua anggota koleksi pertama merupakan anggota koleksi kedua.

Kita memakai pengertian awal himpunan, tidak sedang membangun seluruh teori himpunan aksiomatik. Untuk koleksi yang didefinisikan di sini, domain dan syarat keanggotaan jelas. Notasi $\{2,4,6\}$ mendaftarkan tiga anggota. Tulis $2\in S$ bila 2 anggota $S$, $5\notin S$ bila bukan. Urutan dan pengulangan dalam daftar anggota tidak menentukan anggota baru; $\{2,4,6\}=\{6,2,4,4\}$.

Perhatikan pembedaan:

- $2\in\{2,4,6\}$: objek 2 merupakan anggota.
- $\{2\}\subseteq\{2,4,6\}$: himpunan satu anggota merupakan bagian.
- $\{2\}\notin\{2,4,6\}$: koleksi $\{2\}$ sendiri bukan salah satu bilangan yang tercantum.
- $\{2\}\in\{\{2\},4\}$: sekarang koleksi itu memang dinyatakan sebagai satu anggota.

Definisi subset:

```math
A\subseteq B\quad\Longleftrightarrow\quad
\forall x,\ (x\in A\Rightarrow x\in B).
```

Kita mengizinkan $A=B$, sehingga selalu $A\subseteq A$. Himpunan bagian sejati memerlukan $A\subseteq B$ dan $A\ne B$, yang kita tulis $A\subsetneq B$. Jangan mencampurkan dua notasi; beberapa buku menggunakan $\subset$ dengan konvensi berbeda. Rantai $\mathbb Z\subseteq\mathbb Q\subseteq\mathbb R$ mengikuti bahwa $n=n/1$ rasional untuk setiap bulat $n$ dan bilangan rasional termasuk real. Penyimpulan subset berantai: jika $x$ anggota koleksi pertama, maka ia anggota kedua, lalu ketiga. Ini adalah pembuktian, bukan gambar diagram saja.

##### Himpunan dengan syarat

Tulis $\{x\in D:P(x)\}$ untuk semua anggota domain $D$ yang memenuhi kondisi $P(x)$. Contoh, $\{n\in\mathbb Z: 1<n<5\}=\{2,3,4\}$. Bila domain diganti menjadi real, kumpulan tersebut tidak sama: misalnya $2.5$ sekarang merupakan anggota. Deklarasikan domain walaupun ekspresi syaratnya sama.

Himpunan kosong, ditulis $\varnothing$, tidak memiliki anggota. $\{x\in\mathbb R:x>2\text{ dan }x\le2\}=\varnothing$ karena kondisi bertentangan. Contoh lain $\{x\in\mathbb Q:x^2=2\}=\varnothing$ berdasarkan teorema irasionalitas. Pada real himpunan dengan persamaan sama tidak kosong. Contoh lain dengan pembatasan yang tersembunyi: $\{x\in\mathbb R:0<x<1,\ x/(x+1)=3/4\}$ kosong, sebab penyebut positif, sehingga $4x=3x+3$, memberi $x=3$ yang berada di luar interval. Berbeda dari klaim bahwa persamaan itu mustahil di semua real. $\varnothing\ne\{0\}$ karena himpunan kanan mempunyai satu anggota. $\varnothing\subseteq A$ untuk setiap himpunan $A$ karena tidak ada anggota kosong yang dapat melanggar syarat subset. Jangan menyimpulkan $\varnothing\in A$ dari fakta ini.

##### Kesamaan melalui dua inklusi

Dua himpunan sama jika dan hanya jika anggotanya persis sama. Ini adalah prinsip kesamaan himpunan menurut anggota (ekstensionalitas; istilah *extension* menunjuk cakupan objek yang termasuk, bukan panjang fisik). Untuk menunjukkan kesamaan, buktikan $U\subseteq V$ dan $V\subseteq U$.

Misalkan

```math
\begin{aligned}
U&=\{3x+2:x\in\mathbb R,\ 0\le x\le2\},\\
V&=\{y\in\mathbb R:2\le y\le8\}.
\end{aligned}
```

Arah pertama: ambil sembarang $u\in U$. Menurut definisi, $u=3x+2$ dengan $0\le x\le2$. Kalikan dengan 3 positif sehingga $0\le3x\le6$. Tambah 2, jadi $2\le u\le8$. Maka $u\in V$, sehingga $U\subseteq V$.

Arah kedua: ambil sembarang $v\in V$. Kita perlu **membuat** suatu $x$ yang sah dan memenuhi $3x+2=v$, bukan hanya berkata jelas. Pilih $x=(v-2)/3$. Dari $2\le v\le8$ didapat $0\le v-2\le6$, lalu $0\le x\le2$. Karena $3x+2=v$, objek $v$ berada di $U$. Ini membuktikan $V\subseteq U$, jadi $U=V$.

Mengapa satu inklusi tidak cukup? $\{2,5\}\subseteq\{2,5,8\}$, tetapi 8 tidak berada di kiri. Bahkan jika nilai terbesar dan terkecil cocok, dua himpunan belum tentu sama. Pada contoh $U,V$ di atas, bila $x$ dibatasi bulat, hanya 2, 5 dan 8 yang dihasilkan, sedangkan $V$ tetap mencakup 3. Alasan arah balik gagal tepat saat kita membagi dan hasilnya tidak memenuhi domain bulat. Pemeriksaan ini menghubungkan bukti himpunan dengan pemodelan dan persamaan.

#### 8. Indeks, posisi dan barisan berhingga

*Kredit:* R1, Interlude §4, hlm. 100–101 (bagian indeks pada teks utama); etimologi [H12](REFERENCES.md#h12).

Nama yang berbeda tidak memaksa objek berbeda. Kalimat "ambil $a,b$ real" mengizinkan $a=b$, kecuali tertulis $a\ne b$. Demikian pula $P,Q$ titik bisa merupakan titik yang sama. Mengapa penting? Pernyataan $(a-b)/(a-b)=1$ tidak sah jika kita hanya mengetahui $a,b$ real. Kita harus menambahkan $a\ne b$.

**Indeks** (*index*, Latin *index* dari *indicare*, menunjuk) adalah label posisi atau penanda anggota suatu keluarga. Bentuk $x_i$ mempunyai tanda bawah (*subscript*, *sub-* bawah, *script* tulisan); jangan salah membacanya sebagai $x$ kali $i$ atau $x^i$.

**Barisan** (*sequence*, Latin *sequi*, mengikuti) adalah objek berurutan. Secara tepat, sebuah barisan berhingga $x_1,\ldots,x_n$ memberikan satu nilai pada setiap posisi bulat dari 1 sampai $n$. Notasikan dengan tanda kurung $(x_1,\ldots,x_n)$ atau nyatakan jelas aturan indeksnya; berbeda dengan notasi himpunan yang mengabaikan posisi. Kadang indeks dimulai dari 0, sehingga $x_0,\ldots,x_n$ memiliki $n+1$ posisi, bukan $n$.

Contoh aturan $a_j=3-(-1)^j$ untuk $j=0,1,2,3,4$. Dari $(-1)^0=1$, didapat $a_0=2$; pangkat ganjil memberi $a_1=4$; selanjutnya $(2,4,2,4,2)$. Indeks 0 dan 2 berbeda tetapi $a_0=a_2$. Himpunan nilainya hanya $\{2,4\}$; barisannya mempunyai lima posisi. Noncontoh sebuah barisan lengkap: hanya mengatakan "anggota 2 dan 4" tanpa urutan, panjang atau aturan posisi.

Dalam polinomial, indeks menyimpan posisi koefisien. Tulis $p(t)=6t^4-3t^2+6t+8$. Bentuk lengkapnya $a_4t^4+a_3t^3+a_2t^2+a_1t+a_0$. Dengan membandingkan suku, $a_4=6$, $a_3=0$, $a_2=-3$, $a_1=6$, $a_0=8$. Barisan koefisien dalam urutan pangkat naik adalah $(8,6,-3,0,6)$. Suku pangkat tiga tidak tertulis bukan berarti posisinya tidak ada: koefisiennya nol. Jangan menghapus posisi nol jika barisan digunakan untuk merekonstruksi polinomial. Definisi derajat dan operasi polinomial akan diperdalam di Bab 3.1.

#### 9. Notasi sebagai alat komunikasi, bukan dekorasi

*Kredit:* R1, Interlude §5, hlm. 102. **Catatan edisi:** daftar isi cetak hlm. xiii mencantumkan §4 sebagai Notation, sedangkan tubuh edisi 1971 memiliki §4 Indices dan §5 Notation. Keduanya wajib dicakup; lihat [audit sumber](books/basic-math/COVERAGE.md).

Notasi (*notation*, Latin *notatio* dari *notare*, mencatat) adalah kesepakatan tanda untuk mewakili makna. Pemilihan bentuk adalah konvensi dan desain komunikasi; akibat matematis mengikuti definisi dan aturan, bukan penampilan hurufnya. Umumnya gunakan huruf kecil $x,y,a,b$ untuk bilangan, kapital $P,Q$ untuk titik, $m,n$ untuk bulat, $f,g$ untuk fungsi (aturan penetapan keluaran; dibangun lengkap di unit 12). Dalam teks logika saya juga memakai $P,Q$ untuk proposisi. Ini boleh pada paragraf yang berbeda dengan deklarasi jelas, tetapi tidak boleh membingungkan dengan titik pada argumen yang sama.

Contoh buruk: "Ambil $P$ salah satu titik pada segitiga, $P$ benar jika $m$ genap, dan $m(P)=m$." Kita tidak tahu apakah $P$ terakhir titik, sudut, atau proposisi; $m$ dipakai sebagai bilangan dan sebagai operasi ukur.

Perbaikan: "Ambil titik $T$ pada segitiga, sudut $\alpha$ di sudut tertentu segitiga, dan bulat $n$. Misalkan $E(n)$ berarti $n$ genap. Nyatakan ukuran sudut $\alpha$ dengan $\mu(\alpha)$ dalam derajat." Jika yang dimaksud ukuran numerik sudut sama dengan $n$, nyatakan $\mu(\alpha)=n$. Sekarang label tidak tumpang tindih. Tidak ada keharusan semua penulis memilih huruf Yunani yang sama; yang wajib ialah konsistensi lokal, deklarasi yang jelas, dan kesepahaman pembaca.

Tata letak juga mempunyai fungsi. Pisahkan definisi, hipotesis, langkah dan hasil. Gunakan kelompok persamaan yang memperlihatkan operasi, bukan deretan simbol yang sukar ditelusuri. Jangan meringkas sehingga kehilangan domain atau lingkup kuantor. Bila notasi buku terlalu padat atau ambigu, tulis ulang dengan legenda sendiri; uji apakah maknanya tetap sama. Menemukan dan memperbaiki kesalahan adalah bagian belajar. Kamu bukan diwajibkan mempercayai simbol hanya karena tercetak.

#### 10. Konsolidasi simbol operasi dan relasi

*Kredit utama:* [R2](REFERENCES.md#r2), §2.2 hlm. 48–55 (sebelum §2.3), bersama kredit definisi di [Bab 1.1](books/basic-math/ch01-01-language.md) dan prosedur [Bab 1.3 A–B](books/basic-math/ch01-03-equations.md). Bagian ini memenuhi jenis latihan notasi dan operasi R2 yang perlu dituntaskan sebelum bab real.

Variabel dapat berubah nilainya dalam domain peninjauan; konstanta adalah suatu nilai tertentu yang dipertahankan tetap pada konteks. Sebuah kotak memiliki massa tetap $M$ yang belum diketahui. Mencari $M$ tidak membuat massa berubah; ia konstanta tak diketahui pada pengukuran itu. Sebaliknya $t$ yang mencatat beberapa waktu mungkin variabel. Nama huruf saja tidak menentukan peran. Istilah *binary operation* (biner, Latin *bini*, dua-dua) menunjuk operasi yang menggunakan dua masukan. Penjumlahan adalah operasi biner pada real; pembagian memerlukan pengecualian penyebut nol, sehingga tidak terdefinisi pada seluruh pasangan real.

Perkalian $7x$, $7\cdot x$, $7(x)$, $(7)(x)$, $x\cdot7$ menyatakan nilai sama pada real; bentuk terakhir memakai komutativitas. Bisa juga ditulis $7\times x$, meski dalam aljabar tanda $\times$ mudah tertukar dengan huruf $x$. Jumlah $a+b$ dan $b+a$ sama karena komutativitas. Selisih $a-b$ umumnya tidak sama dengan $b-a$. Pembagian $a/b$, $a\div b$, $\frac ab$ mempunyai syarat $b\ne0$; pada penulisan pembagian bersusun, pembagi di kiri, yang dibagi di kanan tanda pembagian. Jangan mengubah posisi tanpa alasan.

Aturan prioritas membakukan cara membaca, bukan teorema bahwa semua operasi bebas ditukar. Kelompok paling dalam diselesaikan dahulu, garis pecahan mengelompokkan pembilang dan penyebut secara terpisah, kemudian pemangkatan (detail lanjut Bab 2.3), kali dan bagi pada tingkat sama dari kiri ke kanan, lalu tambah dan kurang dari kiri ke kanan. Tanda kurung biasa, siku, dan kurawal dapat digunakan untuk pengelompokan ekspresi jika konteksnya jelas; kurawal pada notasi himpunan berbeda perannya.

Contoh lengkap:

```math
\begin{aligned}
\frac{4+3[2+2(7-4)]}{18-2(5+1)}
&=\frac{4+3[2+2(3)]}{18-2(6)}\\
&=\frac{4+3(8)}{18-12}\\
&=\frac{28}{6}=\frac{14}{3}.
\end{aligned}
```

Penyebut akhir 6 bukan nol. Contoh lain, $48\div4\cdot3=(48\div4)\cdot3=36$; membaca $48\div(4\cdot3)$ memberi 4, tetapi ini ekspresi lain. $19-8+2=13$, bukan 9. Untuk desimal, $2.4(1.5+0.5)=4.8$; untuk pecahan, $2(3/4-1/6)+1/3=2(7/12)+1/3=3/2$. Nol pada faktor legal seperti $0(2+3)=0$, tetapi $0/0$ tidak didefinisikan.

Jika diberikan formula hitungan, tugas evaluasi aritmetis tidak sama dengan membuktikan formula. Contoh: sebuah soal mengatakan banyak urutan tiga benda berbeda adalah $3\cdot2\cdot1$. Evaluasi menghasilkan 6. Soal lain memberikan model peluang $1-\frac{4\cdot3\cdot2}{4\cdot4\cdot4} = 1-\frac{24}{64}=\frac58$. Di sini formula diberikan, bukan diturunkan sebagai teori peluang. Peluang adalah ukuran numerik kejadian pada model acak, kata *probability* dari keluarga *probable/probare* (lihat *proof*); pengetahuan tentang formula sebenarnya membutuhkan asumsi model. Jangan mengira setiap pecahan dari hitungan adalah peluang yang sah tanpa model.

#### 11. Latihan bertingkat

Kerjakan tanpa kunci dahulu. Semua soalnya baru. Untuk latihan bukti, tulis kalimat yang lengkap. Di latihan 1–10, sebutkan alasan, bukan hanya simbol.

##### A. Bahasa dan kuantor

1. Klasifikasikan $11-5$, $11-5=8$, $x+4=7$, dan "carilah $x$" sebagai ekspresi, proposisi, persamaan terbuka atau instruksi.
2. Satu file mempunyai ukuran tetap $s$ yang belum diukur; ukuran beberapa file lain dinyatakan $v$. Apa peran kedua simbol?
3. Nyatakan dengan kuantor dan nilai kebenarannya: ada bulat $n$ dengan $4n=18$; ada rasional $n$ dengan persamaan itu.
4. Berikan negasi $\forall n\in\mathbb Z,\ n^2\ge1$ dan saksi bila klaim asli salah.
5. Negasikan $\exists x\in\mathbb R:\ x<0$.
6. Negasikan $a< b$, $a\le b$, $a=b$ pada real, sertakan satu uji saat $a=b$.
7. Benar atau salah: $\forall y\in\mathbb R,\exists x\in\mathbb R:\ x-y=5$? Tunjukkan saksi umum.
8. Apakah $\exists x\in\mathbb R,\forall y\in\mathbb R:\ x-y=5$ benar?
9. Jelaskan perbedaan $\exists x\in\mathbb R:x^2=1$ dan klaim bahwa tepat satu $x$ memenuhi.
10. Perbaiki frasa "semua $x$ memenuhi $2x=1$" agar menjadi proposisi eksistensial benar dan proposisi universal salah dengan domain eksplisit.

##### B. Implikasi dan pembuktian

11. Misal $P$: $4\mid n$; $Q$: $2\mid n$ dengan $n$ bulat. Tulis implikasi, konvers, kontraposisi, invers; tentukan kebenarannya.
12. Pada real, “$x>7$ hanya jika $x>4$”. Tulis arah panah; apakah konversnya benar?
13. Tunjukkan bahwa $x+8=1$ jika dan hanya jika $x=-7$ pada real.
14. Bantah pernyataan jika $x^2=36$ maka $x=6$, dan perbaiki menjadi ekuivalensi benar.
15. Cari kontra-contoh klaim setiap persegi panjang mempunyai empat sisi sama panjang.
16. Buktikan langsung jika $a,b$ bulat genap, maka $a+b$ genap.
17. Buktikan langsung selisih dua kelipatan 9 merupakan kelipatan 9.
18. Buktikan lewat kontraposisi: bila $n^2$ ganjil untuk $n$ bulat, maka $n$ ganjil.
19. Buktikan dengan kontradiksi bahwa tidak ada bulat terkecil.
20. Jelaskan mengapa membuktikan $2^2+3^2=13$ tidak membuktikan semua jumlah dua kuadrat merupakan rasional jika kedua bilangan hanya diketahui real.
21. Jika ruas berbeda sama panjang, apakah ruas itu sama? Apakah panjangnya sama? Jelaskan dengan koordinat orisinal.
22. Tulis mana definisi, hipotesis, deduksi dan observasi: (i) bilangan genap adalah kelipatan 2, (ii) anggap $n$ genap, (iii) karena $n=2k$ dan $k$ bulat maka $3n=6k$ genap, (iv) panjang terbaca 2.0 meter.

##### C. Himpunan, indeks, notasi

23. Untuk $S=\{1,3,5\}$, tentukan $3\in S$, $\{3\}\in S$, $\{3\}\subseteq S$, $S\subseteq S$.
24. Daftar anggota $\{n\in\mathbb Z: -2\le n<2\}$.
25. Berikan dua definisi dengan syarat bagi himpunan kosong, dan jelaskan perbedaan $\varnothing$ dengan $\{0\}$.
26. Tunjukkan $\{x\in\mathbb Q:x^2=2\}=\varnothing$ dengan merujuk hasil yang telah dipelajari. Apakah benar jika $\mathbb Q$ diganti $\mathbb R$?
27. Buktikan dua inklusi $\{4x-1:x\in\mathbb R,\ 1\le x\le3\}=\{y\in\mathbb R:3\le y\le11\}$.
28. Ganti domain $x$ pada soal 27 menjadi bulat. Berikan anggota kanan yang tidak ada di kiri.
29. Misalkan $u,v$ real. Apakah $u$ pasti beda dari $v$? Beri syarat agar $1/(u-v)$ terdefinisi.
30. Daftar posisi $b_j=2+(-1)^j$ untuk $j=1,\ldots,6$. Apakah $b_1=b_3$? Himpunan nilainya?
31. Jika indeks $0,\ldots,6$, berapa banyak posisi? Bedakan $b_2$ dari $b^2$.
32. Tulis barisan koefisien pangkat naik untuk $-2x^5+7x^2+7$.
33. Perbaiki sebuah kalimat: "$P$ adalah titik, $P$ juga berarti $m>0$, $m(A)=m$". Berikan legenda untuk titik, kondisi, bilangan dan ukuran sudut. Apa yang perlu dinyatakan agar persamaan terakhir bermakna?
34. Tunjukkan dengan contoh bahwa “sebuah benda bermassa 8 kg” tidak menyatakan benda itu identik dengan bilangan 8.

##### D. Konsolidasi R2 dan keterampilan membaca

35. Tulis lima bentuk perkalian $9a$, dan dua bentuk penjumlahan $p+q$ yang nilainya sama pada real.
36. Terjemahkan: selisih 14 dan $h$; tujuh kali jumlah $r,s$; hasil bagi $(a-2)(a+1)$ oleh $3a$ (nyatakan domain); enam lebih besar dari dua kali suatu bilangan.
37. Terjemahkan: suatu bilangan dikurangi 9 sama dengan 20; empat kali bilangan itu ditambah 1 paling sedikit 13; 15 dikurangi tiga kali bilangan itu negatif.
38. Hitung $6+4(12-3)$ dan $72\div6\div2$.
39. Hitung $36\div3\cdot2-5$ dan $33-7+4$.
40. Hitung $2\{5+3[2(8-5)+1]\}$.
41. Hitung $\frac{2+3(6-2)}{5+2(4-3)}$.
42. Hitung $3.2(1.2+0.8)$ serta $(7.5+1.5)/3$.
43. Hitung $3(5/6-1/2)+1/4$.
44. Nilai $0/4+0[2+3(4)]$? Apakah $4/0+0$ terdefinisi?
45. Benar atau salah: $7+3(6-1)\ge22$; $4[5+2(3)]<44$.
46. Apakah $a\ge b$ dan $a>b$ ekuivalen pada real? Apakah $a=b$ dan $b=a$ ekuivalen? Jelaskan.
47. Diberikan aturan hitung: urutan lima posisi berbeda berjumlah $5\cdot4\cdot3\cdot2\cdot1$; pilihan sepasang dari delapan benda menurut formula $(8\cdot7)/(2\cdot1)$. Evaluasi keduanya.
48. Diberikan formula peluang model I $\frac{4\cdot3}{6\cdot5}$, model II $1-\frac{3\cdot2}{3\cdot3}$. Evaluasi dan periksa apakah nilainya dalam $[0,1]$. Jangan mengklaim telah membuktikan rumus dari model acaknya.
49. Tulis catatan dua kolom untuk transformasi $7x+2=30\Leftrightarrow x=4$; tulis sumber aturan yang dipakai.
50. Cari sebuah hasil pada Bab 0.2 yang menggunakan definisi kelipatan; baca ulang alasan, kemudian nyatakan dengan kalimat "jika ..., maka ..." dan berikan satu penyangkal konvers jika konvers salah.

#### 12. Pembahasan latihan

1. Ekspresi; proposisi salah karena $6\ne8$; persamaan terbuka yang benar ketika $x=3$; instruksi.
2. $s$ konstanta tetap tak diketahui untuk file tersebut. $v$ variabel jika domain ukuran beberapa file diizinkan berubah. Huruf tidak menentukan nilai.
3. $\exists n\in\mathbb Z:4n=18$ salah sebab satu-satunya solusi real $9/2$ bukan bulat. $\exists n\in\mathbb Q:4n=18$ benar dengan saksi $9/2$.
4. $\exists n\in\mathbb Z:n^2<1$. Saksi $n=0$, maka klaim asli salah.
5. $\forall x\in\mathbb R:x\ge0$; klaim negasi salah, misalnya $-1$.
6. Berturut-turut $a\ge b$, $a>b$, $a\ne b$. Jika $a=b$, nilai asli $a<b$ salah, $a\ge b$ benar; dua pasangan lain juga saling berlawanan.
7. Benar: untuk setiap $y$ real ambil $x=y+5$; substitusi memberi 5.
8. Salah: $y=0$ memaksa $x=5$ dan $y=1$ memaksa $x=6$; satu $x$ tidak bisa memenuhi keduanya.
9. Eksistensi benar dengan $x=1$; unik salah karena $-1$ juga memenuhi dan berbeda dari 1.
10. Eksistensial: $\exists x\in\mathbb Q:2x=1$, saksi $1/2$. Universal: $\forall x\in\mathbb Q,\ 2x=1$, disangkal $0$.
11. $P\Rightarrow Q$ benar karena $n=4k=2(2k)$. $Q\Rightarrow P$ salah dengan $n=6$. $\neg Q\Rightarrow\neg P$ benar karena ekuivalen dengan arah awal. $\neg P\Rightarrow\neg Q$ salah dengan $6$.
12. $x>7\Rightarrow x>4$, benar karena urutan transitif dan $7>4$. Konvers salah dengan $x=5$.
13. Tambah invers aditif $-8$ pada kedua ruas: $x=-7$. Sebaliknya substitusi $-7+8=1$. Dua arah terpenuhi.
14. $x=-6$ penyangkal. Pada real $x^2=36\Leftrightarrow(x=6\text{ atau }x=-6)$, karena $(x-6)(x+6)=0$ jika dan hanya jika salah satu faktor nol, dan keduanya menghasilkan 36.
15. Persegi panjang sisi 2 dan 5 memiliki sisi bersebelahan berbeda, sehingga hipotesis terpenuhi tetapi kesimpulan gagal.
16. $a=2r$, $b=2s$ dengan $r,s$ bulat; $a+b=2(r+s)$, dan $r+s$ bulat.
17. $a=9r$, $b=9s$; $a-b=9(r-s)$, dengan $r-s$ bulat. Definisi kelipatan selesai.
18. Kontraposisi: bila $n$ tidak ganjil maka genap, $n=2k$ sehingga $n^2=4k^2=2(2k^2)$ genap, bukan ganjil.
19. Andaikan $m$ terkecil. $m-1$ bulat dan $m-1<m$, kontradiksi. Jadi tidak ada bulat terkecil.
20. Dua contoh bulat tidak mencakup semua pasangan real. Bahkan pasangan $(1,\sqrt[4]2)$ memberi $1+\sqrt2$, irasional: bila rasional, dikurangi 1 masih rasional, menentang irasionalitas $\sqrt2$.
21. Contoh ruas $(0,0)$ ke $(1,0)$ dan $(0,2)$ ke $(1,2)$ berbeda karena titiknya berbeda, masing-masing panjang 1. Panjang sama, ruas tidak sama; kongruen.
22. (i) definisi; (ii) hipotesis; (iii) deduksi dari definisi dan sifat operasi; (iv) observasi fisik, bukan teorema panjang tepat.
23. Benar, salah, benar, benar. Bedakan angka 3 dari himpunan $\{3\}$.
24. $\{-2,-1,0,1\}$, karena batas kiri ikut, batas kanan tidak.
25. Contoh $\{r\in\mathbb R:r<1\text{ dan }r\ge1\}$ dan $\{n\in\mathbb Z:2n=1\}$. Tidak ada anggota. $\{0\}$ memiliki satu anggota.
26. Bab 0.3 telah membuktikan tidak ada rasional dengan kuadrat 2. Jadi kosong. Untuk real, $\sqrt2$ dan $-\sqrt2$ memenuhi, tidak kosong.
27. Untuk anggota kiri, $1\le x\le3$ memberi $4\le4x\le12$, lalu $3\le4x-1\le11$. Untuk anggota kanan $y$, pilih $x=(y+1)/4$. Dari $3\le y\le11$, didapat $1\le x\le3$ dan $4x-1=y$, jadi anggota kiri. Kedua inklusi selesai.
28. $y=4$ berada di kanan. $4x-1=4$ memberi $x=5/4$, bukan bulat; kiri hanya $\{3,7,11\}$.
29. Tidak. Ambil $u=v=2$. Syarat $u\ne v$ membuat selisih bukan nol sehingga pembagian sah.
30. $(1,3,1,3,1,3)$. Ya, $b_1=b_3=1$. Himpunan nilai $\{1,3\}$.
31. Tujuh posisi. $b_2$ nilai berindeks 2, sedangkan $b^2$ hasil menguadratkan $b$ (jika $b$ bilangan).
32. $(7,0,7,0,0,-2)$ untuk pangkat 0 hingga 5. Koefisien pangkat yang tidak tertulis adalah nol.
33. Ambil titik $T$, bulat $n$ dan sudut $\alpha$. $H(n)$ menyatakan $n>0$, sedangkan $\mu(\alpha)$ ukuran sudut dalam derajat. Jika ingin menyatakan nilainya sama dengan $n$, tulis $\mu(\alpha)=n$, dengan sistem satuan dan jenis nilai jelas. Tidak wajib memakai huruf yang sama dengan jawaban ini.
34. Benda fisik merupakan objek yang terukur; 8 adalah angka dalam satuan kg. Mengubah satuan ke gram memberi 8000, bendanya tetap sama. Nilai tanpa satuan tidak mengidentifikasi bendanya.
35. $9a$, $9\cdot a$, $9(a)$, $(9)(a)$, $a\cdot9$; $p+q$ dan $q+p$. Berubah urutan diizinkan oleh sifat komutatif.
36. $14-h$; $7(r+s)$; $\frac{(a-2)(a+1)}{3a}$ dengan $a\ne0$; $6>2z$ jika $z$ bilangan yang diperkenalkan.
37. Dengan $x$ bilangan: $x-9=20$; $4x+1\ge13$; $15-3x<0$.
38. $6+4(9)=42$; $(72/6)/2=12/2=6$.
39. $(36/3)\cdot2-5=24-5=19$; $(33-7)+4=30$.
40. $2\{5+3[6+1]\}=2(5+21)=52$.
41. $\frac{2+12}{5+2}=\frac{14}7=2$; penyebut bukan nol.
42. $3.2\cdot2=6.4$; $9/3=3$.
43. $3(1/3)+1/4=1+1/4=5/4$.
44. Nol; ekspresi kedua tidak terdefinisi karena pembagian nol tidak sah, sehingga penjumlahan juga tidak memperoleh nilai.
45. $7+15=22$, benar; $4(5+6)=44$, tidak kurang dari 44 sehingga salah.
46. Tidak, $a=b$ memenuhi pertama tetapi tidak kedua. Kesamaan simetris, jadi $a=b$ dan $b=a$ ekuivalen.
47. $120$ dan $56/2=28$. Ini mengevaluasi formula yang diberikan.
48. $12/30=2/5$ dan $1-6/9=1/3$. Keduanya dalam $[0,1]$, tanda bahwa rentang masuk akal tetapi bukan pembuktian rumus atau asumsi model.
49. Kurangi 2 di kedua sisi: $7x=28$, aman karena invers aditif. Bagi 7: $x=4$, aman karena 7 nonnol. Arah balik dengan mengalikan 7 kemudian tambah 2. Kedua aturan berasal dari hukum operasi dan kesamaan Bab 1.2.
50. Contoh: jika $4\mid n$ maka $2\mid n$ (untuk bulat), sebab $n=4k=2(2k)$. Konvers gagal pada $n=10$. Jawaban alternatif dari Bab 0.2 diterima bila domain dan alasan lengkap.

#### 13. Evaluasi penguasaan tanpa kunci

1. Bedakan ekspresi, persamaan terbuka, pernyataan berkuantor, instruksi. Buat masing-masing satu milikmu.
2. Tulis negasi $\forall n\in\mathbb Z,\ n^2>1$ dan tentukan kebenarannya dengan alasan.
3. Bandingkan $\forall x\in\mathbb R,\exists y\in\mathbb R:y+2x=8$ dengan pertukaran kuantor.
4. Nyatakan syarat perlu/cukup, konvers dan kontraposisi untuk “jika $12\mid n$, maka $4\mid n$”. Beri alasan atau kontra-contoh.
5. Buktikan dua arah $5x+2=17\Leftrightarrow x=3$ pada real.
6. Buktikan langsung jumlah dua kelipatan 11 merupakan kelipatan 11.
7. Buktikan dengan kontraposisi: apabila $n^2$ genap maka $n$ genap, tanpa mengasumsikan kesimpulan.
8. Buktikan dengan kontradiksi bahwa tidak ada real terbesar.
9. Buktikan $\{2x+5:x\in\mathbb R,-1\le x\le2\}=\{y\in\mathbb R:3\le y\le9\}$ dengan dua inklusi.
10. Ulangi soal 9 dengan $x$ bulat, dan temukan penyangkal kesamaan.
11. Untuk $S=\{0,\{0\}\}$, jelaskan perbedaan $0\in S$, $\{0\}\in S$, $\{0\}\subseteq S$ dan $\varnothing\subseteq S$.
12. Evaluasi $3\{7+2[4(5-3)-1]\}$ dan $\frac{1+2(7-4)}{2+5}$.
13. Terjemahkan dua pernyataan pertidaksamaan verbal buatanmu; negasikan tanpa kehilangan kasus batas.
14. Tulis koefisien pangkat naik dari $5z^4+5z^2-1$. Beri contoh posisi berbeda dengan nilai yang sama.
15. Buat legenda simbol yang tidak membingungkan untuk dua titik, dua bilangan, satu proposisi dan satu ukuran sudut.
16. Tuliskan contoh dari pengalaman pengukuran, asumsi model yang menyertainya, dan satu hasil yang hanya berlaku sesudah asumsi diterima. Bedakan alasan empiris dari deduksi.
17. Diberikan formula $1-\frac{5\cdot4}{5\cdot5}$, evaluasi; jelaskan mana yang dibuktikan oleh penghitungan dan mana yang masih perlu justifikasi model.

Nilai latihan evaluasi: setiap nomor dua poin (1 untuk konsep, 1 untuk alasan atau komputasi sah); target minimal 28/34. Kesalahan arah implikasi, domain nol, negasi batas atau pembuktian satu arah pada kesamaan bukan sekadar salah hitung. Lakukan remediasi untuk konsep tersebut meskipun nilai total tinggi.

#### 14. Ringkasan dan jejak sumber

Bab ini mencakup lima bagian Interlude R1 (cara membaca; logika; himpunan; indeks; notasi), dan melengkapi R2 §2.2 bersama Bab 1.1 serta 1.3 A–B. Kamu kini bisa menyatakan kapan pernyataan lengkap, memberi alasan umum, membuat penyangkal, memisahkan objek dari ukurannya, mempertahankan domain, membuktikan dua inklusi, dan membaca data berindeks. Kita tidak mengklaim telah membangun fondasi aksiomatik teori himpunan, teori urutan real atau kalkulus. Sesudah memahami arti syarat dan bukti, berikutnya kita belajar sistem bilangan real secara lebih terstruktur.

- [R1](REFERENCES.md#r1), Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971. Seluruh Interlude §§1–5: hlm. 93–102, dengan batas §1 hlm. 94 sebelum §2, §3 hlm. 99–100 sebelum §4, §4 hlm. 100–101 dan §5 hlm. 102. Materi diperiksa dari teks, bukan hanya TOC.
- [R2](REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, Connexions revisi 2009 (PDF 2010), §2.2 hlm. 48–55 sampai sebelum §2.3. Kredit teknik dan cakupan aritmetika serta notasi. Semua latihan bab ini disusun baru.
- [H12](REFERENCES.md#h12) dan [H13](REFERENCES.md#h13): etimologi dan sejarah simbol, bukan sumber pembuktian aljabar.

### Bab 2.1 A — Bilangan real, garis bilangan, urutan dan nilai mutlak

Pada tahap awal kita menghitung benda. Setelah itu kita mengenal nol, utang, pecahan, dan panjang yang tidak dapat dinyatakan sebagai hasil bagi dua bilangan bulat. Sekarang kita satukan semua bilangan tersebut ke dalam satu sistem: bilangan real. Kita akan belajar membedakan posisi dari jarak, tanda dari operasi, serta pengertian "lebih besar" dari pengertian "lebih besar magnitudonya".

Ini bagian A dari Bab 2.1. Bagian B nanti menata sifat operasi real secara sistematis, membuktikan aturan aritmetika bertanda, dan mempraktikkannya. Jangan melompat ke pertidaksamaan sampai dapat membaca arah dan syarat pada bab ini.

**Prasyarat:** [Bab 0.1](books/basic-math/ch00-01-numbers.md), [Bab 0.2](books/basic-math/ch00-02-arithmetic.md), [Bab 0.3](books/basic-math/ch00-03-rational.md), [Bab 1.1](books/basic-math/ch01-01-language.md), [Bab 1.2](books/basic-math/ch01-02-operation-laws.md), [Bab 1.4](books/basic-math/ch01-04-logic.md).

**Target:** kamu dapat membuat dan membaca garis bilangan, mengklasifikasikan bilangan dengan semua himpunan yang memuatnya, membandingkan nilai termasuk bilangan negatif, menggambarkan interval dan himpunan diskret, menemukan bukti sifat dasar urutan, menjelaskan tanda yang melekat maupun operator lawan, menghitung nilai mutlak termasuk pengelompokan bertingkat, menentukan jarak dua koordinat, dan menyelesaikan persamaan nilai mutlak sederhana dengan alasan kasus per kasus.

#### 1. Dari hitungan diskret menuju garis kontinu

Ambil sebuah batang ideal, dan bayangkan kamu dapat meletakkan tanda pada sembarang tempat sepanjang batang. Kita memilih satu titik sebagai 0. Di sebelah kanan, pilih titik lain sebagai 1. Kini jarak antara 0 dan 1 menjadi satu satuan. Perpanjang garis ke kiri dan kanan tanpa batas. Seluruh bilangan bulat mempunyai posisi, tetapi antara 0 dan 1 juga ada $1/2$, $1/3$, $3/4$, dan banyak posisi lain. Apakah pecahan sudah cukup untuk mengisi semuanya?

Buat secara matematis sebuah persegi dengan panjang sisi 1. Diagonalnya menurut Pythagoras memiliki panjang $\sqrt2$. Kita telah membuktikan pada Bab 0.3 bahwa tidak ada pasangan bilangan bulat $m,n$ dengan $n\ne0$ sehingga $(m/n)^2=2$. Dengan menerima keberadaan akar kuadrat positif dari 2 di sistem real, kita menemukan bahwa garis bilangan memerlukan lebih dari bilangan rasional. Pythagoras dibuktikan lengkap nanti di unit geometri; contoh ini hanya motivasi geometri untuk sistem bilangan.

Kata **real** berasal dari Latin *realis*, terkait *res*, sesuatu atau benda. Nama ini tidak menyatakan bahwa jenis bilangan lain palsu atau bahwa bilangan real sama dengan benda fisik. Kelak ada pula bilangan kompleks, yang juga objek matematis sah. Dalam bab ini "real" adalah nama sistem bilangan dengan representasi pada garis, operasi, urutan dan sifat kelengkapan. Secara pedagogis kita menerima sistem tersebut dahulu, lalu menelaah sifatnya. Konstruksi rigor melalui kelas aproksimasi atau potongan rasional dan pembuktian kelengkapan tidak dilakukan di bagian ini; pada tahap kalkulus kita akan memakai properti kelengkapan secara eksplisit.

Ada dua cara berintuisi tentang $\mathbb R$:

- Setiap titik pada garis ideal yang telah diberi satuan dan orientasi mempunyai tepat satu koordinat real, dan setiap real mempunyai tepat satu posisi.
- Setiap bilangan real dapat direpresentasikan dengan desimal, mungkin berhenti, mungkin tak berhingga. Representasi desimal tak berhingga dipahami sebagai nilai yang ditentukan oleh aproksimasi dengan lebih banyak digit, bukan pekerjaan menulis hingga digit terakhir.

Kedua model itu perlu teori lanjut untuk membuktikan ekuivalensinya. Pada tahap ini hubungan tersebut diterima sebagai sifat sistem real. Hati-hati: $0.999\ldots=1$ sehingga representasi desimal tertentu tidak unik; yang unik adalah posisi dan nilai yang direpresentasikan, bukan selalu urutan tulisan digit. Bab 0.3 telah menerangkan desimal berulang.

*Kredit akademik:* [R1](REFERENCES.md#r1), Bab 3 §1 hlm. 61–63 dan §2 hlm. 64–66; [R2](REFERENCES.md#r2), §2.3 hlm. 55–58. Etimologi [H14](REFERENCES.md#h14). Contoh persegi memanfaatkan pengenalan jarak pada [Bab 5.1](books/basic-math/geometry/ch05-01-points-lines-distance.md); pembuktian formal teorema geometri tidak diklaim selesai.

#### 2. Membangun garis bilangan

*Kredit akademik:* R2 §2.3 hlm. 55–56; R1 Bab 3 §1 hlm. 61. Kartu istilah berikut adalah untuk representasi, bukan teori pengukuran formal.

| Istilah | Asal kata | Makna yang akan dipakai |
|---|---|---|
| Koordinat (coordinate) | Berkaitan dengan *coordination*, Latin *ordinare*, menata, dengan *co-*, bersama | Bilangan yang mengidentifikasi posisi titik dalam sistem yang dipilih. |
| Titik asal (origin) | Latin *origo*, terkait *oriri*, bermula | Titik yang diberi koordinat 0. |
| Grafik (graph) | Pemakaian matematika terkait *graphic formula*, keluarga Yunani *graphein*, menulis | Pada garis bilangan, representasi titik/kumpulan titik yang koordinatnya memenuhi kondisi. |
| Satuan (unit) | Lihat pembahasan satuan Bab 1.3 B | Panjang acuan positif yang menyatakan satu langkah. |
| Interval | Latin *intervallum*, ruang di antara | Kumpulan real yang mencakup seluruh bilangan di antara batas yang ditentukan. |

Sediakan kertas atau buku catatan. Buat garis mendatar panjang dengan panah di kedua ujung. Panah tidak merupakan titik terakhir; itu penanda bahwa garis dapat diteruskan. Pilih satu titik relatif di tengah kertas dan beri label 0. Pilih panjang satu unit (misalnya 2 cm pada kertas). Mulai dari 0, beri tanda pada jarak sama ke kanan, lalu ke kiri. Jangan mengubah skala ketika menggambar bilangan negatif.

```text
←───┬────┬────┬────┬────┬────┬────┬───→
   -3   -2   -1    0    1    2    3
                   ↑
               titik asal
```

Garis gambar di kertas bukan garis matematis lengkap. Ketebalan pensil, ujung halaman, dan ketepatan penggaris adalah keterbatasan representasi. Garis ideal memiliki titik untuk semua bilangan real, bukan hanya tanda pada bilangan bulat. Ketelitian gambar memberi perkiraan posisi; angka koordinat memberi makna tepat jika dinyatakan.

Misalnya letakkan $7/4=1.75$ di tiga perempat langkah dari 1 menuju 2. $-5/4=-1.25$ berada seperempat langkah ke kiri dari $-1$. Untuk $\sqrt2$ kita tahu $1^2<2<2^2$; karena kuadrat bilangan nonnegatif meningkat terhadap urutan (bukti diberikan di bawah), $\sqrt2$ berada antara 1 dan 2, sekitar 1.414. Pada gambar kasar ia diletakkan di sekitar 1.4, tetapi koordinatnya tetap $\sqrt2$, bukan 1.4 tepat.

**Koordinat dan titik berbeda:** garis pada kertas dapat digeser atau diperbesar; kita masih menggunakan bilangan koordinat yang sama selama titik asal, orientasi dan satuan pada representasi ditransformasikan bersama. Bila hanya satuan acuan yang diganti, nilai koordinat suatu titik fisik bisa berubah. Jadi koordinat mengandung pilihan sistem. Contoh: posisi 3 meter dari titik asal juga 300 cm bila satuan acuannya sentimeter. Benda tidak berpindah ketika satuan diganti.

#### 3. Klasifikasi: satu bilangan dapat menjadi anggota banyak himpunan

*Kredit:* R2 §2.3.3–2.3.5 hlm. 56–58; R1 Bab 3 §1 hlm. 61; [Bab 0.1](books/basic-math/ch00-01-numbers.md) dan [0.3](books/basic-math/ch00-03-rational.md). Etimologi [H14](REFERENCES.md#h14).

Kita sudah belajar bahwa himpunan adalah koleksi yang ditentukan oleh anggotanya. Simbol berikut membantu memahami jenis objek. Jangan menggolongkan bilangan berdasarkan bentuk tulisannya saja.

| Simbol | Nama | Anggota/definisi |
|---|---|---|
| $\mathbb N_+$ | Bilangan asli positif (natural numbers, *naturalis*, alam) | $\{1,2,3,\ldots\}$ |
| $\mathbb N_0$ atau $W$ | Bilangan cacah (whole numbers; *whole*, Inggris Kuno *hāl*, utuh) | $\{0,1,2,3,\ldots\}$ |
| $\mathbb Z$ | Bilangan bulat (integer, Latin *integer*, utuh) | $\{\ldots,-2,-1,0,1,2,\ldots\}$ |
| $\mathbb Q$ | Bilangan rasional (rational, Latin *rationalis*, terkait *ratio*) | Semua $m/n$ dengan $m,n\in\mathbb Z,\ n\ne0$ |
| $\mathbb R\setminus\mathbb Q$ | Bilangan irasional (irrational, awalan penyangkalan pada rational) | Real yang tidak rasional |
| $\mathbb R$ | Bilangan real | Semua koordinat real pada garis bilangan ideal |

Lang dan Ellis memakai konvensi yang berbeda untuk 0 pada bilangan asli. Pada bagian latihan ini gunakan $\mathbb N_+$ secara eksplisit jika mulai dari 1 dan $\mathbb N_0$ jika memasukkan 0. Dalam pola Ellis, $\mathbb N=\mathbb N_+$ dan $W=\mathbb N_0$. Bab 0.1 telah menjelaskan bahwa konvensi Lang memasukkan 0. Ketika membaca sumber lain, periksa deklarasi penulisnya. Tidak ada perselisihan tentang bilangan 0 itu sendiri, hanya nama kumpulannya.

Notasi $\mathbb Z$ adalah konvensi bilangan bulat, $\mathbb Q$ konvensi bilangan rasional. Garis miring terbalik dalam $\mathbb R\setminus\mathbb Q$ berarti selisih himpunan: semua yang ada di kiri tetapi tidak di kanan, bukan pembagian aritmetis. Sebagian buku menggunakan $Ir$ untuk irasional. Maka hierarkinya:

```math
\mathbb N_+\subsetneq\mathbb N_0\subsetneq\mathbb Z
\subsetneq\mathbb Q\subsetneq\mathbb R.
```

Tanda $\subsetneq$ berarti himpunan bagian sejati. Mengapa sejati? Nol berada pada $\mathbb N_0$ tetapi bukan $\mathbb N_+$. $-1$ ada pada bulat tetapi bukan cacah. $1/2$ rasional tetapi bukan bulat. $\sqrt2$ real namun bukan rasional. Dengan demikian setiap inklusi mempunyai contoh anggota tambahan.

Klasifikasikan beberapa nilai:

| Bentuk | Nilai yang ditunjuk | Semua kategori di atas yang cocok |
|---|---|---|
| $15/5$ | $3$ | Asli positif, cacah, bulat, rasional, real |
| $0/9$ | $0$ | Cacah, bulat, rasional, real |
| $-12/3$ | $-4$ | Bulat, rasional, real |
| $1.25$ | $5/4$ | Rasional, real |
| $0.272727\ldots$ | $27/99=3/11$ | Rasional, real |
| $\sqrt2$ | akar positif dari 2 | Irasional, real |
| $7/0$ | tidak terdefinisi | Tidak satu pun; penulisan ini bukan nilai real. |

Perhatikan bahwa "pecahan" juga dapat dipakai untuk menyebut ekspresi $m/n$. Bilangan bulat tidak berhenti menjadi bulat jika ditulis sebagai pecahan. Semua bulat adalah rasional karena untuk setiap $n\in\mathbb Z$, kita punya $n=n/1$ dengan penyebut nonnol. Konversnya salah: $5/3$ tidak bulat. Bisa dua rasional bukan bulat menghasilkan bulat? Tentu, $2/7+5/7=1$. Tidak ada bilangan yang sekaligus rasional dan irasional, sebab irasional didefinisikan sebagai real bukan rasional. Setiap real masuk tepat salah satu dari dua kategori ini. Noncontoh irasional: $0.123123123\ldots$ mempunyai blok berulang, sehingga rasional meskipun tidak berhenti.

##### Mengapa pembagian nol bukan bilangan kategori lain?

Definisi hasil bagi $a/b$ mencari satu bilangan $q$ sehingga $bq=a$, dengan $b\ne0$. Jika $b=0$ dan $a\ne0$, persamaan $0q=a$ tidak memiliki solusi karena $0q=0$. Jika $a=0$ juga, setiap real memenuhi $0q=0$, sehingga tidak menentukan satu hasil bagi tertentu. Dalam kedua kasus $a/0$ tidak terdefinisi sebagai operasi real. $0/0$ bukan simbol untuk bilangan tak hingga, bukan bilangan irasional, dan tidak mempunyai nilai sah. Ungkapan bentuk tak tentu dalam kalkulus akan dibedakan dari evaluasi literal $0/0$.

##### Desimal dan kelas rasional

Bab 0.3 membuktikan bahwa pecahan tereduksi mempunyai desimal berhenti tepat ketika penyebutnya hanya mempunyai faktor prima 2 dan 5. Untuk desimal tak berhenti, pembagian bersusun pada pecahan rasional hanya memiliki sejumlah sisa yang terbatas; jika tidak berakhir, sisa berulang dan digit setelahnya juga berulang periodik. Sebaliknya, bila desimal akhirnya berulang, penggeseran dengan pangkat 10 mengurangi ekor yang sama dan menghasilkan persamaan yang mengungkapkannya sebagai pecahan.

Contoh baru, $u=0.1\overline{36}=0.1363636\ldots$. Kalikan 10 untuk membawa blok berulang ke depan, lalu 100 lagi untuk menyelaraskan ekor:

```math
\begin{aligned}
10u&=1.363636\ldots,\\
1000u&=136.363636\ldots,\\
990u&=135,\qquad u=135/990=3/22.
\end{aligned}
```

Kita memakai manipulasi desimal berulang yang dibenarkan Bab 0.3. Desimal tak berhenti dan tidak akhirnya periodik menyatakan irasional. Sebagai contoh konstruksi, tulis $0.101001000100001\ldots$ dengan satu angka 1 dipisahkan deret nol yang panjangnya makin besar. Jika ada periode digit dengan panjang tetap yang berlaku akhirnya, dan blok itu mengandung 1, maka tak mungkin muncul ruas nol yang makin panjang tanpa batas. Jika blok tidak mengandung 1, sesudah suatu posisi semua digit nol, berlawanan dengan konstruksi. Jadi tidak akhirnya periodik. Akar 2 adalah irasional dengan alasan yang berbeda (bukti paritas); $\pi$ juga irasional, tetapi teorema irasionalitas $\pi$ tidak dibuktikan di bab ini. Jangan memakai beberapa angka desimal pertama untuk membuktikannya.

#### 4. Urutan, tanda, dan sifat kepositifan

*Kredit:* R1 Bab 3 §2 hlm. 64–66; R2 §2.3.6–2.3.10 hlm. 58–60 dan §3.2.2 hlm. 122. Kredit etimologi [H14](REFERENCES.md#h14).

**Positif** (*positive*, Latin *positivus* terkait *ponere*, meletakkan) berarti bilangan lebih besar dari nol. **Negatif** (*negative*, Latin *negativus*, terkait *negare*, menyangkal) berarti lebih kecil dari nol. **Tanda** (*sign*, Latin *signum*, penanda) melukiskan arah terhadap nol. Nol tidak positif dan tidak negatif; istilah nonnegatif berarti positif atau nol, sedangkan nonpositif berarti negatif atau nol.

Dalam representasi standar, bilangan di kanan nol positif, di kiri nol negatif. Namun kita juga memerlukan definisi aljabar yang tidak bergantung pada gambar. Pada pendekatan ini kita menerima dua dasar kepositifan real:

- Jika $a,b$ positif, maka $a+b$ dan $ab$ positif.
- Untuk setiap real $a$, tepat satu berlaku: $a=0$, $a$ positif, atau $-a$ positif.

Ini adalah sifat dasar (diasumsikan pada tahap ini), dipadukan dengan hukum operasi real yang diperkenalkan pada Bab 1.2. Kita akan menyusun kembali hukum operasi dalam 2.1 B. Definisikan $a>b$ jika $a-b$ positif. Simetrisnya $a<b$ berarti $b>a$. $a\ge b$ berarti $a>b$ atau $a=b$. Secara geometris, $a>b$ berarti posisi $a$ lebih ke kanan daripada $b$. Tanda $>$ bukan berarti jarak lebih jauh dari nol: $-1>-6$ meskipun $-6$ lebih jauh dari nol.

##### Apa yang dapat kita turunkan dari sifat tersebut?

**Trikotomi.** Terapkan dasar kedua pada bilangan $a-b$. Tepat satu: $a-b$ positif (jadi $a>b$), nol (jadi $a=b$), atau $-(a-b)=b-a$ positif (jadi $b>a$). Jadi tiga relasi itu saling mengecualikan dan mencakup seluruh kasus. Pembuktian tidak menghitung tiga contoh, melainkan memakai sifat umum untuk sembarang selisih.

**Transitivitas** (*transitivity*, Latin *transire*, melintas; lihat etimologi H14). Jika $a>b$ dan $b>c$, selisih $a-b$ dan $b-c$ positif. Jumlahnya $(a-b)+(b-c)=a-c$ juga positif. Maka $a>c$. Noncontoh penerapan: dari $a>b$ dan $c>b$ tidak dapat ditentukan hubungan $a,c$ tanpa informasi tambahan.

**Penjumlahan yang mempertahankan urutan.** Untuk sembarang real $k$,

```math
(a+k)-(b+k)=a-b.
```

Jika $a>b$, maka selisih tetap positif, jadi $a+k>b+k$. Arah terbalik juga berlaku karena dapat menambahkan $-k$. Ini menerangkan mengapa translasi pada garis menggeser dua titik tanpa mengubah urutan. Mengalikan pertidaksamaan dengan bilangan negatif perlu mengubah arah; kita buktikan dan praktikkan secara lengkap di Bab 2.2 setelah aturan tanda operasi ditata.

**Mengapa 1 positif?** Kita menerima $1\ne0$, identitas perkalian dan aturan $(-a)(-b)=ab$ yang diturunkan dari distribusi di Bab 1.2. Jika 1 bukan positif, dasar kepositifan kedua memaksa $-1$ positif. Dengan dasar pertama, hasil kali $(-1)(-1)=1$ harus positif. Ini bertentangan dengan anggapan 1 tidak positif. Maka 1 positif. Karena jumlah dua positif tetap positif, $1+1=2$, $2+1=3$, dan seterusnya positif. Kita menunjukkan hubungan antara bilangan asli yang sudah dikenal dan aturan kepositifan baru.

**Tanda kuadrat.** Untuk $a\ne0$, jika $a>0$ maka $aa>0$. Jika $a<0$, maka $-a>0$ dan $(-a)^2=a^2>0$. Tetapi $0^2=0$. Jadi klaim yang benar ialah $a^2\ge0$ untuk seluruh real, dan $a^2>0$ jika dan hanya jika $a\ne0$. Pada latihan historis R1 hlm. 68 kalimat "positive" yang mencakup semua real membutuhkan pengecualian nol agar tepat menurut definisi kepositifannya sendiri. Kita tidak mengulangi kasus batas yang salah. Ini contoh membaca sumber secara kritis (Bab 1.4).

**Kuadrat meningkat pada domain nonnegatif.** Jika $0\le u<v$, maka $v-u>0$ dan $v+u>0$. Faktorkan $v^2-u^2=(v-u)(v+u)>0$. Jadi $u^2<v^2$. Klaim ini tidak berlaku pada semua real: $-4<-2$ namun $16>4$. Dengan domain yang benar kita dapat menempatkan $\sqrt3$ di antara 1 dan 2; untuk perkiraan lebih tajam, $1.7^2=2.89$ dan $1.8^2=3.24$, sehingga $1.7<\sqrt3<1.8$.

##### Tidak ada real terbesar atau terkecil

Untuk setiap $x\in\mathbb R$, $x+1>x$ karena $(x+1)-x=1>0$. Demikian pula $x-1<x$. Jadi real tidak memiliki anggota terbesar maupun terkecil. Bilangan bulat juga demikian, karena $x\pm1$ tetap bulat. Positif tidak memiliki maksimum; negatif tidak memiliki minimum. Bilangan cacah mempunyai minimum 0; bilangan asli positif minimum 1. Berbeda dengan koleksi tak terbatas, kumpulan bulat dua digit memiliki maksimum 99. Selalu sebut domain sebelum mengklaim maksimum atau minimum (Latin *maximus* terbesar dan *minimus* terkecil).

Antara dua bilangan real $a<b$ juga selalu ada satu real $m=(a+b)/2$: $m-a=(b-a)/2>0$ dan $b-m=(b-a)/2>0$ karena penyebut 2 positif, inversnya positif (jika $1/2$ negatif, $-1/2$ positif dan $2(-1/2)=-1>0$, kontradiksi). Dengan mengulangi pemilihan titik tengah, kita mendapat tak berhingga banyak titik antara $a$ dan $b$. Khusus antara 0 dan 1, misalnya $1/2,1/4,1/8,\ldots$ berbeda satu sama lain dan semua berada di dalam. Ini menjelaskan kerapatan posisi, bukan bukti bahwa real memiliki kardinalitas tertentu. Teori ukuran himpunan tak berhingga yang berbeda dengan bilangan bulat tidak diperlukan untuk memahami garis ini.

#### 5. Menggambar himpunan bilangan: diskret versus interval

*Kredit:* R2 §2.3.9–2.3.12, hlm. 59–63. Terminologi interval diperkenalkan pada bagian 2 dan akan diterapkan untuk solusi pertidaksamaan Bab 2.2.

Diskret (*discrete*, keluarga Latin *discretus*, terpisah) dalam pembahasan garis berarti titik-titik tertentu tanpa mengikutsertakan seluruh posisi di antaranya. Kontinu (*continuous*, Latin *continuus*, berkesinambungan) menggambarkan bagian garis tanpa lompatan di dalam interval. Ini gambaran intuitif, bukan definisi formal kontinuitas fungsi yang akan dipelajari di Calculus I.

Pertimbangkan kondisi $-2\le x<3$. Ini disebut pertidaksamaan majemuk (compound inequality), sebab menyatakan dua syarat sekaligus: $x\ge-2$ dan $x<3$. Jika domain bulat, objek yang memenuhi adalah $-2,-1,0,1,2$. Jika domain cacah, $0,1,2$. Jika domain asli positif, $1,2$. Jika domain real, ada tak berhingga titik; gunakan interval.

Dalam konvensi interval real:

| Notasi | Syarat |
|---|---|
| $(a,b)$ | $a<x<b$ |
| $[a,b]$ | $a\le x\le b$ |
| $[a,b)$ | $a\le x<b$ |
| $(a,b]$ | $a<x\le b$ |

Tabel mengasumsikan batas $a<b$. Tanda kurung biasa berarti batas tidak termasuk, siku berarti batas termasuk. Pada grafik, titik penuh menyatakan termasuk, titik kosong menyatakan tidak termasuk, garis di antaranya berarti semua real pada bagian itu termasuk. Tiap posisi di antara tanda unit juga ikut.

```text
Domain Z:   ●    ●    ●    ●    ●    ○
           -2   -1    0    1    2    3
Domain R:   ●════════════════════════○
           -2   -1    0    1    2    3
```

Dua gambar mewakili kondisi yang sama pada domain berbeda. Grafik pertama tidak mengarsir ruang di antara titik karena misalnya $-1.5$ bukan bulat. Dalam gambar kedua batas kanan 3 kosong, bukan berarti 3 dihapus dari seluruh garis real, hanya tidak anggota subset tertentu. Untuk kondisi $x<3$ tanpa batas kiri, gunakan $(-\infty,3)$; tanda $\infty$ (infinity, Latin *infinitas*, tanpa batas) melukiskan tak berbatas, bukan suatu bilangan real yang dapat dimasukkan sebagai titik. Pada $a=b$ interval $[a,a]=\{a\}$; $(a,a)$ kosong. Bila $a>b$, syarat maju $a\le x\le b$ mustahil, jadi koleksi kosong, bukan interval negatif. Panjang interval tidak sama dengan nilai batas.

Untuk pernyataan $x>2$ dan $x<-3$, tidak ada anggota real. Jika keduanya benar, transitivitas memaksa $2<-3$, yang salah. Bila kondisi yang sama disambungkan dengan "atau", ada banyak solusi di kedua sisi. Perhatikan bahasa logika, tidak sekadar garis.

#### 6. Bilangan bertanda: membaca dua peran tanda

*Kredit:* R2 §3.2 hlm. 122–126 (seluruh seksi dan review), R1 Bab 3 §1 hlm. 61–62. Bab operasi selanjutnya akan memperluas teknik empat operasi. Di sini tujuan utamanya memahami tanda dan lawan.

Simbol plus dan minus sering membuat bingung karena masing-masing memiliki dua peran:

- Di depan satu bilangan atau ekspresi, tanda mempunyai satu operand (*unary*, satu masukan; keluarga Latin *unus* satu). $+5$ berarti 5, sedangkan $-(a)$ menunjuk lawan dari nilai $a$.
- Di antara dua ekspresi, plus atau minus adalah operasi dua operand (biner). $u+v$ berarti jumlah dan $u-v$ berarti selisih.

Untuk bilangan numerik dengan besar positif seperti 5, $-5$ dibaca “negatif lima”, $+5$ “positif lima”; tanda plus dapat ditinggalkan sehingga $5$ berarti angka positif. Pada $9-5$, bacakan “sembilan dikurangi lima”. Pada $9-(-5)$, bacakan “sembilan dikurangi negatif lima”. Pada $-3+(-8)$, bacakan “negatif tiga ditambah negatif delapan”. Pembacaan ini menolong membedakan operasi dari penanda nilai.

Khusus simbol $-a$ dengan $a$ variabel, jangan menyebutnya pasti bilangan negatif. Kita belum mengetahui tanda $a$. Jika $a=4$, maka $-a=-4$ negatif. Jika $a=-4$, maka $-a=4$ positif. Jika $a=0$, $-a=0$. Tanda unary minus adalah operasi mengambil lawan, bukan instruksi menjadikan semua nilai negatif.

##### Lawan dan invers aditif

Lawan (*opposite*, Latin *oppositus*, ditempatkan berlawanan) bilangan $a$ adalah $-a$, yakni koordinat yang simetris terhadap nol. Untuk $a=0$ lawannya sendiri; bukan dua titik berbeda. Dalam aljabar, lawan adalah invers aditif: $a+(-a)=0$.

Mengapa $-(-a)=a$ bukan sekadar aturan "minus ketemu minus jadi plus"? Invers aditif unik. Bila $a+b=0$, tambahkan $-a$ kedua sisi:

```math
(-a)+(a+b)=(-a)+0\ \Rightarrow\ b=-a.
```

Khusus $-a$, karena $(-a)+a=0$, maka $a$ adalah invers aditifnya yang unik. Di sisi lain menurut definisi invers dari $-a$ adalah $-(-a)$. Jadi $-(-a)=a$. Bukan aturan perkalian tanda, melainkan penerapan invers dua kali.

Contoh bentuk bertingkat: $-\{-[-(-12)]\}$. Mulai terdalam: $-(-12)=12$, lalu $-[12]=-12$, kemudian $-\{-12\}=12$. Empat tanda unary di depan 12 menghasilkan 12. Namun jika tanda-tandanya bukan semua unary, kamu harus mengikuti struktur operasi. Misalnya $7-(-5)-(-4)$ adalah dua pengurangan, yang dapat ditulis $7+5+4=16$, sebab setiap pengurangan didefinisikan sebagai penjumlahan lawan: $a-b=a+(-b)$. Jangan "mencoret" dua tanda yang berjauhan tanpa memeriksa struktur.

Pada konteks fisik, tanda merupakan pilihan model. Pilih permukaan air sebagai nol dan arah atas positif. Posisi penyelam 3 meter di bawah air adalah $-3$ m; posisi 3 meter di atas permukaan adalah $+3$ m. Kedua magnitudo (magnitude, dari Latin *magnitudo*, kebesaran) sama, posisi berbeda. Bila arah acuan dibalik, koordinat berubah tanda tetapi jaraknya tetap. Tidak semua angka fisik dapat negatif; panjang yang didefinisikan sebagai jarak tidak negatif, tetapi koordinat bertanda atau perubahan panjang bisa negatif.

#### 7. Nilai mutlak: jarak tanpa arah

*Kredit akademik:* R2 §3.3 hlm. 127–131 (definisi geometris dan aljabar, pengelompokan, aplikasi dan review); R1 Bab 3 §2 hlm. 65–66, 69–70 (persamaan nilai mutlak dan simetri jarak). Etimologi [H14](REFERENCES.md#h14).

**Nilai mutlak** (*absolute value*; *absolute* berasal dari Latin *absolutus*, dilepaskan atau diselesaikan) adalah bilangan nonnegatif yang menyatakan jarak koordinat dari nol. Istilahnya tidak berarti membuang sembarang tanda minus di seluruh rumus. Notasinya $|a|$. Garis tegak di luar ekspresi mengelompokkan apa yang dihitung.

Lihat dua titik $-4$ dan $4$: masing-masing berjarak empat unit dari 0, tetapi pada arah berlawanan. Maka $|-4|=|4|=4$. Jarak nol dari nol adalah 0. Notasi absolut menghilangkan arah, bukan membalik semua bilangan.

Definisi aljabar dengan kasus yang saling mengecualikan:

```math
|a|=
\begin{cases}
a,& a\ge0,\\
-a,& a<0.
\end{cases}
```

Jika $a$ negatif, $-a$ positif menurut sifat kepositifan; jika $a$ nonnegatif, nilainya sendiri sudah nonnegatif. Jadi $|a|\ge0$ selalu. Sebaliknya $-|a|$ bisa negatif; tanda di luar pagar tetap beroperasi! $|-7|=7$, tetapi $-|-7|=-7$. Pagar mutlak bukan operator yang membuat seluruh ekspresi besar selalu positif. Contoh bertingkat:

```math
-\left|3-\left|-8\right|\right|
=-|3-8|=-|-5|=-5.
```

Penyelesaian dari bagian terdalam menjaga makna tanda. Pada $|a-b|$, kita belum mengetahui apakah $a-b$ positif. Bentuk itu sama dengan $a-b$ jika $a\ge b$, dan $b-a$ jika $a<b$. Satu rumus yang mengandung "jika" sering disebut definisi bagian demi bagian (*piecewise*, bagian-bagian); pilih kasus berdasarkan syarat, jangan keduanya dijumlahkan.

##### Tiga sifat yang dapat dibuktikan langsung

Pertama $|a|=0$ jika dan hanya jika $a=0$. Jika $a=0$, definisi memberi 0. Jika $a>0$, $|a|=a>0$; jika $a<0$, $|a|=-a>0$. Jadi tidak ada real nonnol dengan nilai mutlak nol.

Kedua $|-a|=|a|$. Untuk $a>0$, $-a<0$, sehingga $|-a|=-(-a)=a=|a|$. Untuk $a<0$, $-a>0$, sehingga $|-a|=-a=|a|$. Jika nol, kedua sisi nol. Maka $|a-b|=|b-a|$ karena $b-a=-(a-b)$ dan sifat tadi berlaku pada seluruh real.

Ketiga $|ab|=|a||b|$. Jika salah satu nol, kedua sisi nol. Jika keduanya positif, hasil kali positif dan $|ab|=ab=|a||b|$. Jika keduanya negatif, $( -a)(-b)=ab$ positif, jadi $|ab|=ab=(-a)(-b)$. Jika $a>0,b<0$, hasil kali negatif: $a(-b)>0$ dan $ab=-a(-b)<0$, sehingga $|ab|=a(-b)=|a||b|$. Kasus $a<0,b>0$ diperoleh dengan menukar faktor karena komutatif. Ini demonstrasi yang meliputi semua kemungkinan, tidak hanya contoh angka.

Sebaliknya $|a+b|=|a|+|b|$ **tidak selalu** benar: untuk $a=-3,b=5$, kiri 2, kanan 8. Untuk tanda sejenis berlaku kesamaan; pertidaksamaan yang selalu benar ialah $|a+b|\le |a|+|b|$, akan dibuktikan pada pembahasan urutan dan operasi berikutnya. Ini penting saat menggabungkan kesalahan pengukuran atau jarak.

##### Hubungan dengan akar kuadrat utama

Kita menerima sifat real bahwa setiap bilangan positif memiliki akar kuadrat (R1 §2 hlm. 64–65). Selanjutnya, jika $r^2=k>0$, setiap solusi lain $t$ memenuhi $(t-r)(t+r)=0$ dari selisih kuadrat, jadi $t=r$ atau $t=-r$. Karena $k>0$, $r\ne0$ dan tepat satu dari $r,-r$ positif. Definisikan $\sqrt k$ sebagai akar nonnegatif yang unik; khusus $\sqrt0=0$. Untuk semua $a$ real, $|a|$ nonnegatif dan kuadratnya $a^2$ baik saat $a\ge0$ maupun saat $a<0$. Oleh keunikan akar nonnegatif,

```math
\sqrt{a^2}=|a|.
```

Ini bukan $a$ untuk semua real. Contoh $\sqrt{(-9)^2}=9$, bukan $-9$. $\sqrt9$ berarti satu angka 3; solusi $x^2=9$ mencakup $\pm3$. Persamaan $x^2=0$ punya solusi tunggal 0, persamaan $x^2=-4$ tidak punya solusi real. Materi rasionalisasi, komposisi akar, persamaan radikal dan variasi latihan R1 Bab 3 §2 diteruskan pada Bab 3.3–3.4; bagian ini belum menutup seluruh §2.

#### 8. Jarak dua titik, persamaan nilai mutlak, dan pengukuran

*Kredit:* R2 §2.3 hlm. 62 dan §3.3 hlm. 131; R1 Bab 3 §2 hlm. 66, 69–70. Tunjukkan alasan dengan definisi jarak dan sifat nilai mutlak.

Jarak (*distance*, Latin *distare*, berdiri terpisah) mengukur pemisahan. Pada garis bilangan, jarak dua koordinat $a,b$ adalah selisih yang nonnegatif. Bila $a\ge b$, jarak $a-b$; bila $a<b$, jarak $b-a$. Gabungan dua kasus ini:

```math
d(a,b)=|a-b|=|b-a|.
```

Huruf $d$ hanya nama besaran jarak. Misalnya jarak $-7$ ke $2$ ialah $|2-(-7)|=9$. Bukan $2-7=-5$. Jika diketahui $m>n$, jarak $m,n$ adalah $m-n$. Bila $-b>-a$, jarak $-a,-b$ ialah $(-b)-(-a)=a-b$, karena batas kanan $-b$. Ini menjelaskan mengapa jarak tidak bergantung pada arah perhitungan.

Jarak dan perpindahan berbeda. Dari posisi $-2$ ke 4, perpindahan $4-(-2)=6$, jarak 6. Kembali dari 4 ke $-2$, perpindahan $-6$, jarak juga 6. Total perjalanan 12, perpindahan setelah kembali nol. Jangan menyamakan nilai mutlak perpindahan akhir dengan total panjang lintasan yang memiliki beberapa tahap.

##### Persamaan nilai mutlak

Misalkan $c$ real tetap dan $u$ real. Bila $c>0$, persamaan $|u|=c$ ekuivalen dengan $u=c$ atau $u=-c$. Untuk membuktikan, apabila $u\ge0$, definisi memberi $u=c$. Jika $u<0$, definisi memberi $-u=c$, sehingga $u=-c$. Sebaliknya kedua nilai memenuhi. Jika $c=0$ hanya $u=0$, jika $c<0$ tidak ada solusi. Inilah alasan bentuk kasus, bukan mantra "langsung tambah ±".

Tentukan semua real dengan $|x-4|=6$. Secara geometri, kita mencari posisi berjarak 6 dari titik 4, yaitu kiri $4-6=-2$, kanan $4+6=10$. Secara aljabar:

```math
\begin{aligned}
|x-4|=6
&\Longleftrightarrow x-4=6\quad\text{atau}\quad x-4=-6\\
&\Longleftrightarrow x=10\quad\text{atau}\quad x=-2.
\end{aligned}
```

Substitusi kedua: $|10-4|=6$, $|-2-4|=6$. Tidak ada solusi lain menurut pembuktian di atas.

Contoh dengan koefisien, $|3x+2|=7$. Arah pertama $3x+2=7$ memberi $x=5/3$, arah kedua $3x+2=-7$ memberi $x=-3$. Cek: $|3(5/3)+2|=7$; $|3(-3)+2|=|-7|=7$. Jika tertulis $|0x+2|=2$, semua $x$ real memenuhi; jika $|0x+2|=3$, tidak ada solusi. Jika $|2x-6|=0$, hanya satu solusi $x=3$; jika $|2x-6|=-1$, tidak ada solusi karena sisi kiri nonnegatif. Ketika nanti kita menyelesaikan pertidaksamaan nilai mutlak, jangan memakai rumus persamaan begitu saja.

##### Tiga situasi konkret

1. Waktu hitung mundur acara menggunakan nol sebagai saat mulai. Pada $t=-75$ detik, acara belum dimulai dan jaraknya dari awal $|-75|=75$ detik. Waktu bertanda dan lamanya berbeda.
2. Saldo neraca $-450$ ribu rupiah menunjukkan kekurangan menurut konvensi saldo. Magnitudo utang $|-450|=450$ ribu rupiah. Tidak berarti akun berubah menjadi positif.
3. Sensor dikalibrasi pada acuan 0 mm; pembacaan $-1.8$ mm berarti simpangan bertanda ke arah negatif dan besarnya $1.8$ mm. Bila acuan 2.0 dan pembacaan 1.7, galat bertanda $1.7-2.0=-0.3$ mm, magnitudo $0.3$ mm. Angka berasal dari model/pengukuran; nilai mutlak menganalisisnya, tidak meningkatkan akurasi alat.

#### 9. Latihan bertingkat

Kerjakan secara perlahan. Pada soal gambar, buat sendiri garis dengan satuan konsisten; jangan sekadar mencatat anggota jika diperintahkan menggambar. Pada soal bukti, tulis aturan yang digunakan.

##### A. Klasifikasi, garis bilangan, urutan

1. Klasifikasikan masing-masing ke seluruh himpunan yang sesuai: $18/6$, $0$, $-7$, $-3/5$, $2.125$, $\sqrt3$.
2. Klasifikasikan $0/3$, $5/0$, $0/0$, $0.081081\ldots$; jelaskan mengapa bentuk yang bukan bilangan tidak mendapat kategori.
3. Mengapa setiap bilangan cacah adalah bulat tetapi tidak setiap bulat cacah? Beri penyangkal konvers.
4. Ubah $0.\overline{42}$ menjadi pecahan bentuk baku dan klasifikasikan.
5. Pada garis dari $-3$ sampai 3, gambar titik untuk $-2$, $-3/4$, $1.25$, $\sqrt3$, dan 3. Jelaskan urutan mereka.
6. Gambar semua bulat genap negatif dan bulat ganjil positif dalam $[-6,6]$.
7. Isi relasi yang benar untuk $-9\ \square\ -2$, $-4\ \square\ 0$, $2\ \square\ -0.1$, $-2/3\ \square\ -1/2$, $4/5\ \square\ 0.8$.
8. Pada domain real, adakah bilangan positif yang lebih kecil dari bilangan negatif? Jelaskan dari sifat kepositifan dan urutan.
9. Apakah ada maksimum real, maksimum bulat, minimum real, minimum bulat? Buktikan dengan operasi $+1$ atau $-1$.
10. Tentukan maksimum bilangan bulat positif dua digit dan minimum bilangan cacah. Apakah minimum asli positif sama?
11. Temukan tiga bilangan negatif real yang berbeda antara $-2$ dan $-1$.
12. Beri contoh dua rasional bukan bulat yang jumlahnya bulat.
13. Untuk $-4\le x<3$, tulis semua solusi jika domain $\mathbb Z$, $\mathbb N_0$, $\mathbb N_+$. Gambar masing-masing.
14. Gambar himpunan real $-4<x\le1$ dan tulis intervalnya.
15. Gambar $[-2,2]$, $[-4,-1]$ dan $[-3,0]$ pada tiga garis terpisah; tandai batas.
16. Tentukan himpunan $\{n\in\mathbb N_+: -9<n<-2\}$ dan $\{x\in\mathbb R: x>4,\ x<1\}$.
17. Suhu 6 derajat di bawah nol dinyatakan dengan koordinat apa? Suhu 9 derajat di atas nol? Sebut semua kategori keduanya.
18. Tentukan jarak antara $0,8$; $-6,0$; $-4,5$; $r,s$ dengan $r>s$; $-u,-v$ dengan $-v>-u$.

##### B. Tanda, dasar urutan

19. Baca dengan kata-kata: $-7$, $+12$, $-(-6)$, $-4+7$, $-9+(-3)$, $2-(-8)$.
20. Apa lawan dari $13,-14,-(-8),0$? Apabila $p<0$, tanda $-p$ apa?
21. Jika tanda $q$ tidak diketahui, dapatkah kita menyatakan $-q$ negatif? Jelaskan tiga kemungkinan.
22. Sederhanakan $-\{-[-(-19)]\}$ dan $-[-(21)]$.
23. Sederhanakan $8-(-6)-(-11)$ dan $-[-(-9)]$.
24. Buktikan $-(-a)=a$ menggunakan keunikan invers aditif, termasuk kasus nol.
25. Gunakan sifat kepositifan untuk membuktikan $1>0$.
26. Buktikan jika $a>b$ dan $b>c$, maka $a>c$.
27. Tunjukkan klaim semua real memiliki kuadrat positif salah, lalu nyatakan perbaikannya dan buktikan.
28. Dengan $1.4^2$ dan $1.5^2$, buktikan $1.4<\sqrt2<1.5$.

##### C. Nilai mutlak, jarak dan persamaan

29. Hitung $|-16|$, $|12|$, $|0|$, $-|-16|$, $-|12|$.
30. Hitung $-| -(-11)|$, $-(-|-8|)$, $|-|-9||$.
31. Hitung $|2-|-5||$ dan $|-(12-|-4|)|$.
32. Hitung $|14|-|-9|$, $|-3/4|$, $|-(3\cdot4)|$, $|-6|+|-8|$.
33. Hitung $(|-3|+|2|)^2$ dan $(|-4|-|4|)^3$.
34. Hitung $(|3|+|-5|)^2-(|-2|)^3$.
35. Hitung $-[|-13|-7]^2$ dan $\big[-(-|-6|+|2|)\big]^2$.
36. Buktikan $|a-b|=|b-a|$ untuk semua real.
37. Apakah $|a+b|=|a|+|b|$ selalu berlaku? Beri contoh benar dan salah.
38. Hitung $\sqrt{(-11)^2}$, $\sqrt0$; tentukan solusi $x^2=121$ dan $x^2=-1$ pada real.
39. Tentukan semua real dengan $|x+3|=5$.
40. Tentukan semua real dengan $|4x-1|=9$.
41. Tentukan solusi $|2x+6|=0$, $|x-5|=-3$, $|0x+7|=7$.
42. Waktu sebelum peluncuran ditulis $t=-95$ detik. Berapa lama sampai nol? Apa beda arah waktu dan besar selang?
43. Saldo sebuah usaha $-2730$ rupiah terhadap acuan nol. Tulis magnitudo kekurangannya menggunakan nilai mutlak.
44. Sensor menunjukkan $-0.85$ mm saat acuan 0. Jika acuan menjadi $+0.25$ dengan pembacaan tetap, berapa selisih bertanda dan magnitudo dari acuan baru?

##### D. Review kumulatif dan jembatan operasi

45. Evaluasi $4+2(11-4)-3$ dan $3(9-4)+2(6+2\cdot5)$. Nyatakan kebenaran $3(10-2\cdot4)-2\cdot5\ge-4$.
46. Apakah $y<3$ dan $y\ge3$ ekuivalen? Terjemahkan "tujuh kali bilangan paling banyak 12."
47. Pada real, temukan $a$ sehingga $(3a)^2=3a^2$. Tulis faktorisasi dan alasan tidak ada solusi lain.
48. Sederhanakan $(2xy)^2(3x^2y^3)(5xy^2)$ dan $x^{n+2}x^4$ untuk $n$ bulat nonnegatif (ambil $x\ne0$).
49. Sederhanakan $(a^2b^3c)^3$ dan $(2x^2y^3/(5ab))^2$ dengan $a,b\ne0$.
50. Tulis ungkapan “enam kali jumlah $a$ dan $b$”; sebut sifat yang membuat $12+z=z+12$; sederhanakan $x^7y^6/(x^3y^2)$ dengan $x,y\ne0$.
51. Gambar semua bulat yang memenuhi $-5<x<2$. Pada garis lain gambar cacah yang memenuhi $-3\le x<2$.
52. Daftar asli positif dengan $-2\le x\le3$. Buat grafik real dengan syarat sama; jelaskan mengapa dua grafik tidak sama.

Review pangkat pada soal 47–50 memakai identitas pangkat, distribusi dan pembagian nonnol yang sudah diperkenalkan pada Bab 0.2, 0.3, 1.2, 1.3 A. Pembahasan sistematis eksponen dan notasi ilmiah tetap pada Bab 2.3; tidak menutup seksi sumber yang berbeda hanya karena review ini.

#### 10. Pembahasan latihan

1. $18/6=3$: $\mathbb N_+,\mathbb N_0,\mathbb Z,\mathbb Q,\mathbb R$. $0$: $\mathbb N_0,\mathbb Z,\mathbb Q,\mathbb R$. $-7$: $\mathbb Z,\mathbb Q,\mathbb R$. $-3/5$: $\mathbb Q,\mathbb R$. $2.125=17/8$: $\mathbb Q,\mathbb R$. $\sqrt3$: irasional (dibuktikan di Bab 0.3), real.
2. $0/3=0$ cacah, bulat, rasional, real; $5/0$ tidak punya nilai karena $0q=5$ mustahil; $0/0$ tidak punya hasil bagi tunggal. $0.081081\ldots=81/999=3/37$, rasional, real.
3. Definisi cacah daftar 0 dan bulat positif; semuanya termasuk daftar bulat. $-2$ bulat tetapi tidak cacah.
4. $100u-u=42$ sebab blok panjang 2. $99u=42$, maka $u=42/99=14/33$, rasional real, bukan bulat.
5. Dari kiri: $-2,-0.75,1.25,\sqrt3\approx1.732,3$. Titik $-0.75$ seperempat unit di kanan $-1$, $1.25$ seperempat di kanan 1, akar 3 antara 1.7 dan 1.8. Semua titik penuh; jarak antartanda bulat konsisten.
6. Titik $-6,-4,-2,1,3,5$, semua penuh dan tidak dihubungkan.
7. Berturut-turut $<,<,>,<,=$. Pada pecahan negatif, $-2/3=-4/6<-3/6=-1/2$. Bentuk $4/5=0.8$.
8. Tidak. Untuk $p>0$ dan $n<0$, $-n>0$ sehingga $p-n=p+(-n)>0$. Jadi $p>n$.
9. Tidak ada keempatnya. Setiap kandidat $x$ real maupun bulat memiliki $x+1$ lebih besar dan $x-1$ lebih kecil pada domain sama.
10. Maksimum 99, karena bulat positif dua digit berada antara 10 dan 99 inklusif. Cacah minimum 0; asli positif minimum 1.
11. Misal $-7/4,-3/2,-5/4$; semuanya di antara $-2$ dan $-1$.
12. Misal $3/8+5/8=1$; keduanya bukan bulat.
13. Bulat: $-4,-3,-2,-1,0,1,2$. Cacah: $0,1,2$. Asli positif: $1,2$. Gambar tiap kumpulan sebagai titik penuh diskret.
14. $(-4,1]$: titik kosong $-4$, titik penuh 1, semua garis di antaranya.
15. Masing-masing dua titik penuh pada batas dan ruas di antaranya: $-2$ hingga 2, $-4$ hingga $-1$, $-3$ hingga 0. Tidak hanya titik bulat saja.
16. Kedua himpunan kosong. Tidak ada asli positif negatif; tidak ada real yang lebih besar dari 4 dan lebih kecil dari 1.
17. $-6$: bulat, rasional, real. $9$: asli positif, cacah, bulat, rasional, real. Satuan derajat mengikuti skala yang ditetapkan.
18. $8,6,9,r-s,u-v$; karena $-v>-u$, jarak terakhir $(-v)-(-u)=u-v$.
19. Negatif tujuh; positif dua belas; lawan dari negatif enam; negatif empat ditambah tujuh; negatif sembilan ditambah negatif tiga; dua dikurangi negatif delapan.
20. $-13,14,-8,0$; lawan bilangan $p<0$ adalah positif.
21. Tidak. Jika $q>0$ maka lawannya negatif; jika $q<0$ positif; jika $q=0$ nol.
22. Tanda terdalam $-(-19)=19$, kemudian $-(19)=-19$, kemudian $-(-19)=19$. Kedua $-[-(21)]=21$.
23. $8+6+11=25$. Bentuk kedua $-[-(-9)]=-9$.
24. $a+(-a)=0$, komutatif memberi $(-a)+a=0$. Invers aditif $-a$ unik, sehingga $-(-a)=a$. Terbukti juga untuk 0, karena $-0=0$.
25. Jika 1 tidak positif, karena nonnol maka $-1$ positif. Produk dua positif memberi $(-1)^2=1>0$, kontradiksi; jadi 1 positif.
26. $a-b>0,b-c>0$; jumlahnya $a-c>0$, maka $a>c$.
27. $0^2=0$ melanggar positif ketat. Semua kuadrat nonnegatif: positif dikali positif positif; untuk $a<0$, $(-a)^2=a^2>0$; untuk nol kuadrat nol.
28. $1.4^2=1.96<2$, $1.5^2=2.25>2$. Monotonisitas kuadrat pada domain nonnegatif terbukti di bagian 4, maka batas tersebut mengikuti.
29. $16,12,0,-16,-12$.
30. $-|11|=-11$; $-(-8)=8$; $|-9|=9$ setelah mengevaluasi pagar dalam.
31. $|2-5|=3$; $|-(12-4)|=|-8|=8$.
32. $5,3/4,12,14$.
33. $(3+2)^2=25$, $(4-4)^3=0$.
34. $(3+5)^2-2^3=64-8=56$.
35. $-(13-7)^2=-36$; $\big[-(-6+2)\big]^2=4^2=16$.
36. $b-a=-(a-b)$; karena $|-t|=|t|$ (bukti kasus di bagian 7), substitusi $t=a-b$ memberi kesamaan.
37. Benar misal $a=2,b=3$ (dua sisi 5). Salah jika $a=2,b=-3$ (kiri 1, kanan 5).
38. $\sqrt{121}=11$, $\sqrt0=0$. Solusi $x^2=121$ adalah $x=\pm11$, akar utama positif. Tidak ada solusi real untuk $x^2=-1$ karena setiap kuadrat nonnegatif.
39. $x+3=5$ atau $x+3=-5$; $x=2$ atau $x=-8$. Substitusi keduanya memberi 5.
40. $4x-1=9$ atau $4x-1=-9$. Solusi $5/2,-2$; substitusi memberi $|9|$ dan $|-9|$.
41. $2x+6=0\Rightarrow x=-3$; kedua tidak ada solusi; ketiga benar untuk setiap real karena $|7|=7$.
42. $|-95|=95$ detik; tanda negatif menunjukkan sebelum acuan, besar selang nonnegatif.
43. $|-2730|=2730$ rupiah; nilai saldo bertanda tetap negatif.
44. $-0.85-0.25=-1.10$ mm; besarnya $|-1.10|=1.10$ mm.
45. $4+14-3=15$; $15+2(16)=47$; $3(2)-10=-4$, memenuhi $\ge-4$ (kesamaan).
46. Tidak; kedua kondisi saling menegasikan pada real. Jika $u$ adalah bilangan itu, tulis $7u\le12$.
47. $9a^2=3a^2$, sehingga $6a^2=0$; bagi 6, $a^2=0$, sehingga $a=0$. Substitusi membenarkan.
48. $4x^2y^2\cdot3x^2y^3\cdot5xy^2=60x^5y^7$. Kedua $x^{n+6}$.
49. $a^6b^9c^3$; hasil kedua $4x^4y^6/(25a^2b^2)$, syarat $a,b\ne0$ tetap.
50. $6(a+b)$; komutativitas penjumlahan; $x^{7-3}y^{6-2}=x^4y^4$. Penyebut asal nonnol; bentuk hasil tidak memulihkan domain yang sejak awal dikecualikan.
51. Bulat $-4,-3,-2,-1,0,1$; cacah $0,1$. Pada masing-masing garis, tandai titik tersebut penuh tanpa menghubungkan titik-titiknya.
52. Asli positif $1,2,3$; grafik real $[-2,3]$ dengan kedua batas penuh dan semua titik di dalam. Misalnya $0$ dan $1/2$ termasuk real dalam interval tetapi bukan asli positif.

#### 11. Evaluasi penguasaan tanpa kunci

1. Buat klasifikasi lengkap $-21/7,0,\sqrt2,5.070707\ldots,3/4$; jelaskan domain dan konvensi asli.
2. Mengapa $0/0$ tidak mempunyai hasil bagi tunggal? Mengapa $1/0$ tidak mempunyai satu pun hasil bagi?
3. Gambar $-2,-7/5,0,3/2,\sqrt3$ pada garis dengan skala konsisten.
4. Nyatakan semua anggota domain bulat, cacah, asli positif yang memenuhi $-3<x\le4$; ubah domain menjadi real dan gambar interval.
5. Buktikan secara aljabar tidak ada bilangan real terbesar maupun terkecil.
6. Dari $a<b$, buktikan $a+k<b+k$ untuk semua real $k$. Jangan hanya merujuk gambar.
7. Jelaskan mengapa negatif besar magnitudonya bisa lebih kecil nilainya. Beri dua contoh.
8. Jelaskan perbedaan makna minus pada $-s$ dan $3-s$; berikan satu kasus $-s$ positif.
9. Peroleh $-(-t)=t$ dari hukum operasi; gunakan untuk evaluasi $-\{-[-(-23)]\}$.
10. Tuliskan definisi $|t|$ dengan kasus dan buktikan $|t|=0$ jika dan hanya jika $t=0$.
11. Hitung $-\left|-(11-|-6|)\right|$ dan $-(-|-15|)$; jelaskan pagar yang dihitung dahulu.
12. Tentukan jarak antara $-5.2$ dan $0.6$, serta rumus jarak antara $r,s$ dengan $r<s$.
13. Jelaskan relasi $\sqrt{t^2}=|t|$ melalui keunikan akar utama.
14. Selesaikan $|2x-7|=5$, $|3x+1|=0$ dan $|x+2|=-4$, cek masing-masing.
15. Buat contoh koordinat bertanda dalam pengukuran fisik; pisahkan galat bertanda, besar galat dan asumsi model.
16. Sederhanakan $(2a^3b^2)^2(3ab)$; nyatakan apakah $|-5|+|-3|=|-5-3|$ benar dan berikan alasan.
17. Temukan bilangan asli positif terkecil, cacah terkecil, dan berikan bukti bahwa bilangan negatif real tidak punya anggota terkecil.

Target minimal 28 dari 34 poin (2 per soal). Jika tidak bisa membedakan kasus nol, arah pertidaksamaan, dan tanda dalam/luar nilai mutlak, ulangi bagian konsep terkait. Ketiga konsep ini prasyarat bab sesudahnya; kelulusan bukan sekadar jumlah angka benar.

#### 12. Ringkasan dan jejak sumber

Kita kini mempunyai garis sebagai representasi real, klasifikasi bilangan, dasar kepositifan, definisi urutan, notasi interval, lawan bilangan, dan nilai mutlak yang ditentukan tanda. Semua jenis contoh dan latihan inti R2 §2.3, §3.2 dan §3.3, termasuk review di batas seksi, tercakup di bagian ini dan bab fondasi sebelumnya. Pembahasan hukum operasi lengkap dan aritmetika real bertanda menyusul pada Bab 2.1 B. Seluruh R1 Bab 3 §§1–2 dibaca, tetapi sifat operasi, sistem dua objek berbasis paritas, rasionalisasi (termasuk pembilang), bentuk $c+d\sqrt a$ dan persamaan akar harus dituntaskan pada bagian B atau Bab 3.3–3.4 sebelum seksi sumber ditutup. Jangan salah memahami status membaca sebagai penyelesaian naskah.

- [R1](REFERENCES.md#r1), Serge Lang, *Basic Mathematics*, 1971, Bab 3 §1 hlm. 61–63 dan §2 hlm. 64–70 sampai sebelum heading §3. Kredit definisi real, positivitas, akar utama, nilai mutlak, metode penjelasan dan latihan.
- [R2](REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, revisi 2009/PDF 2010, §2.3 hlm. 55–63 (hingga §2.4), §3.2 hlm. 122–126, §3.3 hlm. 127–131. Kredit representasi, klasifikasi, urutan, keterampilan membaca tanda, nilai mutlak dan aplikasi. Latihan disusun baru.
- [H14](REFERENCES.md#h14), terminologi real, koordinat, urutan dan tanda.

### Bab 2.1 B — Hukum operasi real, invers dan sistem dua elemen

Sebelumnya kita membaca garis bilangan dan tanda. Sekarang kita menjawab pertanyaan yang lebih dalam: mengapa aturan aljabar yang dipelajari pada bilangan bulat dan rasional masih berlaku untuk real, termasuk bilangan irasional? Apakah semua aturan itu berlaku karena kita sedang berbicara tentang garis bilangan, atau karena operasi pada sistem tersebut memiliki sifat tertentu?

Di Bab 1.2 kita telah menurunkan beberapa hukum aljabar menggunakan aturan operasi. Bab ini tidak memulai kembali dari nol. Kita akan memeriksa **syarat sistem**, membedakan aturan yang diterima dari hasil yang diturunkan, dan menguji kesamaan struktur pada sistem yang hanya memiliki dua objek. Ini melatih kemampuan membaca aksioma sebelum kelak berurusan dengan ruang vektor atau transformasi.

**Prasyarat:** [Bab 0.2](books/basic-math/ch00-02-arithmetic.md), [0.3](books/basic-math/ch00-03-rational.md), [1.2](books/basic-math/ch01-02-operation-laws.md), [1.4](books/basic-math/ch01-04-logic.md) dan [2.1 A](books/basic-math/ch02-01-real.md).

**Sasaran penguasaan:** kamu mampu menyebut dan menggunakan sifat operasi real, memeriksa apakah koleksi tertutup terhadap suatu operasi, membuktikan keunikan identitas dan invers, menjelaskan mengapa pembagian nol tidak diizinkan, menurunkan aturan tanda dan invers, membuktikan kesetaraan pecahan secara dua arah, mengatur dan mengembangkan faktor tanpa menukar struktur secara sembarangan, serta memeriksa seluruh aksioma pada sistem paritas dengan dua objek. Sesudah bagian ini, Bab 2.1 C mengkonsolidasikan algoritme operasi bertanda, pecahan/desimal dan soal penerapan.

#### 1. Hukum operasi adalah pernyataan tentang suatu sistem

*Kredit akademik:* [R1](REFERENCES.md#r1), Bab 3 §1 hlm. 61–63; [R2](REFERENCES.md#r2), §2.4.1–2.4.3 hlm. 63–64. Sudut pandang transfer bukti dibangun menggunakan [Bab 1.2](books/basic-math/ch01-02-operation-laws.md).

Ambil bilangan $\sqrt2$ yang bukan rasional. Kemudian ambil suatu bilangan rasional $3/5$. Saat menambahkan keduanya, hasilnya bilangan real meskipun kita tidak dapat menuliskan hasil tepat dengan desimal berhenti. Bahkan kita tahu hasil itu irasional: jika $\sqrt2+3/5$ rasional, mengurangi $3/5$ akan memberi bilangan rasional $\sqrt2$, bertentangan dengan hasil Bab 0.3. Kesimpulan kita berasal dari sifat himpunan rasional dan operasi real, bukan menghitung angka sampai jutaan digit.

**Sifat** (*property*) berasal dari Latin *proprietas*, ciri khas sesuatu. Dalam matematika, sifat adalah kondisi atau pernyataan yang dapat kita uji pada objek atau koleksi. Misalnya "tertutup terhadap penjumlahan" adalah sifat koleksi bersama sebuah operasi, bukan sifat dari simbol plus semata. Himpunan dengan aturan operasinya membentuk sistem; bila kita mengganti kumpulan, aturan, atau makna simbol, kita harus kembali memeriksa sifat.

Beberapa istilah di bawah sudah diperkenalkan pada Bab 1.2, tetapi penting membandingkannya secara sistematis.

| Istilah | Asal kata | Pertanyaan yang dijawab |
|---|---|---|
| Ketertutupan (closure) | Latin *claudere*, menutup | Apakah setiap pasangan masukan menghasilkan tepat satu anggota sistem? |
| Komutatif | Latin *commutare*, menukar | Bolehkah posisi dua masukan ditukar? |
| Asosiatif | Latin *associare*, menggabungkan | Bolehkah pengelompokan berubah tanpa menukar urutan? |
| Distributif | Latin *distribuere*, membagikan | Apakah perkalian merambat pada setiap suku penjumlahan? |
| Identitas | Keluarga Latin *idem*, sama | Adakah elemen netral yang tidak mengubah masukan pada operasi itu? |
| Invers | Latin *invertere*, membalik | Adakah pasangan yang mengembalikan hasil ke identitas? |
| Resiprokal (reciprocal) | Latin *reciprocus*, kembali melalui arah yang sama | Invers perkalian dari bilangan bukan nol. |
| Pencoretan (cancellation) | Keluarga *cancel*, Latin *cancellare*, membuat pola garis silang | Kapan faktor atau suku bersama boleh dihilangkan tanpa mengubah kondisi kesamaan? |

*Kredit etimologi:* [H15](REFERENCES.md#h15), [H3](REFERENCES.md#h3), Bab 1.2. Penjelasan asal kata adalah bantuan mengingat. Ia tidak membuktikan aturan matematis.

##### Sifat yang kita terima untuk bilangan real

Untuk setiap $a,b,c$ real, kita memakai aturan berikut sebagai dasar aljabar pada tahap ini. Dalam konstruksi lengkap real, sifat-sifat tersebut merupakan hasil konstruksi atau aksioma dari struktur yang sesuai; buku ini belum membangun real dari awal.

| Nama | Penjumlahan | Perkalian |
|---|---|---|
| Ketertutupan | $a+b\in\mathbb R$ tunggal | $ab\in\mathbb R$ tunggal |
| Komutatif | $a+b=b+a$ | $ab=ba$ |
| Asosiatif | $(a+b)+c=a+(b+c)$ | $(ab)c=a(bc)$ |
| Identitas | $a+0=0+a=a$ | $a\cdot1=1\cdot a=a$ |
| Invers | untuk setiap $a$, ada $-a$ dengan $a+(-a)=0$ | untuk $a\ne0$, ada $a^{-1}$ dengan $aa^{-1}=1$ |

Dua aturan tambahan: $0\ne1$ dan distributivitas,

```math
a(b+c)=ab+ac,\qquad (a+b)c=ac+bc.
```

Dengan komutativitas, kedua bentuk distributivitas sebenarnya saling mengikuti. Kita akan membuktikan bahwa $a0=0$, inversnya unik, dan aturan lain merupakan konsekuensi, bukan menambahkannya semua sebagai aksioma independen.

Nama yang akan sering kita temui adalah **field** (lapangan), dari Inggris Kuno *feld*, ruang terbuka atau bidang. Dalam arti aljabar, sebuah field adalah himpunan dengan dua operasi yang memenuhi semua sifat pada tabel serta $0\ne1$ dan distributivitas. Istilah ini tidak berarti bidang geometri atau medan gaya fisik. $\mathbb R$ dan $\mathbb Q$ adalah contoh field; $\mathbb Z$ bukan karena 2 tidak memiliki invers perkalian dalam bulat. Sebagai contoh, tidak ada bilangan bulat $x$ yang memenuhi $2x=1$. Kita menggunakan kata field untuk merangkum aksioma, belum mempelajari teori field tingkat lanjut.

Sistem real memiliki lebih dari aksioma lapangan. Pada Bab 2.1 A kita menerima sifat kepositifan. Untuk kalkulus, kelengkapan real juga diperlukan. Dua sistem dapat memenuhi aksioma lapangan yang sama tetapi berbeda dalam himpunan anggota, urutan, atau kelengkapan. Jangan mencampurkan ketertutupan terhadap perkalian dengan kelengkapan terhadap batas.

#### 2. Ketertutupan dan contoh yang benar-benar gagal

*Kredit:* R2 §2.4.2 hlm. 63; R1 Bab 3 §1 hlm. 61–62; [Bab 2.1 A](books/basic-math/ch02-01-real.md).

Sebuah operasi biner pada himpunan $S$ memasangkan setiap dua anggota dengan tepat satu anggota $S$. Untuk memeriksa ketertutupan, kita perlu melihat dua hal: hasil selalu terdefinisi, dan hasilnya tetap berada dalam $S$.

Misalnya pada bilangan bulat, jumlah dua bulat adalah bulat dan hasil kalinya juga bulat. Pada bilangan rasional, jika $a=m/n$ dan $b=p/q$ dengan $m,n,p,q$ bulat, $nq\ne0$, maka

```math
a+b=\frac{mq+pn}{nq},\qquad
ab=\frac{mp}{nq}.
```

Pembilang dan penyebut merupakan bulat, penyebut tidak nol karena hasil kali dua bulat nonnol tidak nol. Jadi jumlah dan hasil kali berada di $\mathbb Q$. Operasi bukan sekadar memberi ekspresi baru yang belum mempunyai makna; cara mendefinisikan kesamaan pecahan dan operasinya diberikan di Bab 0.3. Aksioma operasi pada real memperluas pola aljabar yang sama ke bilangan irasional.

Perhatikan empat situasi:

- Bilangan asli positif tertutup terhadap tambah dan kali. Tetapi $6-6=0$ bukan anggota jika kita memulai asli dari 1; juga $2-9=-7$ bukan anggota, bahkan jika nol disertakan.
- Bulat tidak tertutup terhadap pembagian pasangan bulat nonnol: $1/2$ bukan bulat.
- Real tak tertutup terhadap pembagian seluruh pasangan karena $4/0$ tidak terdefinisi. Jika penyebut tidak nol, hasil bagi real merupakan real, karena invers ada dan hasil kali tertutup.
- Himpunan bilangan irasional tidak selalu tertutup terhadap tambah dan kali: $\sqrt2+(-\sqrt2)=0$ dan $\sqrt2\cdot\sqrt2=2$ rasional. Negatif $\sqrt2$ juga irasional; jika ia rasional, lawannya rasional, bertentangan dengan irasionalitas $\sqrt2$.

Tutup atau tidak tertutup selalu relatif terhadap operasi yang ditentukan. Jangan menyebut bilangan bulat "bukan sistem yang baik" hanya karena gagal pembagian. Sifat tertentu cukup untuk pekerjaan tertentu. Untuk menghitung perubahan jumlah benda utuh, bulat sering tepat; untuk mengukur pecahan panjang, kita perlu kumpulan lain.

#### 3. Menata ulang faktor dan suku dengan alasan yang tepat

*Kredit:* R2 §2.4.3–2.4.10, hlm. 63–66, serta latihan hlm. 69–70. Lihat Bab 1.2 bagian komutatif dan asosiatif. Tujuan bagian ini ialah menerapkan aturan pada **seluruh subekspresi**, bukan mengulangi definisi tanpa latihan.

Anggap $u,v$ adalah dua ekspresi real yang terdefinisi. Hukum komutatif $uv=vu$ berlaku apakah $u$ satu angka atau ekspresi panjang. Contoh:

```math
(2a+3)(b-4)=(b-4)(2a+3).
```

Yang ditukar adalah dua faktor utuh. Kita tidak memperluas tanda kurung dan tidak perlu mengetahui nilai $a,b$. Sama halnya $(x+2)+(y-1)=(y-1)+(x+2)$. Jangan menukar isi salah satu faktor; itu operasi lain. Jika simbol yang digunakan adalah gambar seperti $\triangle,\square$ untuk bilangan real, kita tetap punya $\triangle\cdot\square=\square\cdot\triangle$ karena simbol menamai nilai. Gambar tidak mengubah sifat operasi. Bila gambar itu benar-benar berarti objek geometri tanpa definisi perkalian, kesamaan ini belum bermakna.

Hukum asosiatif berlaku pada tiga operand yang memakai **operasi yang sama**. Pada $(4a)(3b)\cdot2$, kita dapat mengumpulkan faktor numerik dan faktor huruf melalui beberapa langkah sah. Misalnya

```math
\begin{aligned}
((4a)(3b))2
&=((4a)3)b\cdot2 &&\text{asosiatif}\\
&=((4\cdot3)a)b\cdot2 &&\text{komutatif dan asosiatif}\\
&=((12a)b)2\\
&=(12\cdot2)ab &&\text{kelompokkan faktor bilangan}\\
&=24ab.
\end{aligned}
```

Contoh lain: $3p\cdot5q\cdot 2(a+b) =30pq(a+b)$. Himpunan faktor adalah 3, $p$, 5, $q$, 2, dan kelompok $(a+b)$. Kita menghitung faktor angka 30, mengurutkan huruf secara alfabet, tetapi **tidak** mengalikan $p$ dengan satu suku dalam $(a+b)$ saja. Urutan alfabet adalah konvensi penulisan yang nyaman, bukan aksioma.

Dengan koefisien pecahan, $\frac34 d \cdot \frac25 a \cdot \frac12 c =\frac{3}{20}acd$. Dengan desimal, $(0.4x)(2.5y)=1xy=xy$ karena $0.4\cdot2.5=1$ dan 1 identitas perkalian. Dengan tanda negatif, $(3p)(-2q)(5r)=-30pqr$ menurut aturan tanda perkalian yang diturunkan pada bagian 5. Jika faktor kelompok tidak perlu diperluas, tetap pertahankan. Misalnya $2(a-1)\cdot5(b+3)\cdot7c=70c(a-1)(b+3)$. Tidak ada operasi distribusi sehingga tidak terjadi pertumbuhan jumlah suku yang tidak diperlukan.

Perbedaan penting: $(8-3)-2=3$, tetapi $8-(3-2)=7$. Pengurangan tidak asosiatif. $(24/6)/2=2$, namun $24/(6/2)=8$, jadi pembagian juga tidak asosiatif. Di sisi lain, kita boleh menulis $8-3-2=8+(-3)+(-2)=8+((-3)+(-2))$ karena setelah berubah menjadi penjumlahan, operasi yang dikumpulkan benar-benar penjumlahan. Ini berbeda dari $8-(3-2)$.

##### Distributivitas sebagai jembatan dua operasi

Sebagai pemeriksaan numerik, $3(4+6)=3(10)=30$ dan $3\cdot4+3\cdot6=12+18=30$. Kedua prosedur memberi hasil sama, tetapi kesamaan satu contoh ini tidak membuktikan hukum universal. Pada $4(a+b)$, apabila 4 adalah hitungan pengulangan, kita dapat menggambarkan empat kelompok yang masing-masing berisi $a+b$. Setelah menata ulang penjumlahan, ada empat $a$ dan empat $b$, sehingga memberi $4a+4b$. Intuisi ini berlaku untuk jumlah pengulangan nonnegatif bulat, tetapi bukan pembuktian lengkap untuk pengali negatif atau irasional. Untuk real umum kita memakai sifat dasar distributif; setelah itu hasil turunannya berlaku untuk semua real.

Ekspansi (*expansion*, keluarga Latin *expandere*, membentangkan) mengubah bentuk terkelompok menjadi bentuk penjumlahan atau selisih; faktorisasi adalah arah sebaliknya. Misalnya $6(2x-3)$ menjadi $12x-18$. Faktor 6 dibagikan pada **kedua** suku. Dari kanan juga sah: $(8+3y)z=8z+3yz$. Jika $a=0$ atau 1, aturan masih berlaku: $1(x+y)=x+y$, $0(x+y)=0$. Untuk lebih banyak suku:

```math
2t(a+b-c)=2ta+2tb-2tc.
```

Penjelasan yang eksplisit: $a+b-c=(a+b)+(-c)$. Distribusikan $2t$ ke dua kelompok, lalu ke $a$ dan $b$, serta gunakan aturan $2t(-c)=-(2tc)$. Hukum minus tersebut bukan tebakan; kita membuktikannya segera. Untuk dua kelompok, ulangi distribusi:

```math
\begin{aligned}
(p+4)(r+s-2)
&=p(r+s-2)+4(r+s-2)\\
&=pr+ps-2p+4r+4s-8.
\end{aligned}
```

Kedua bentuk sama bagi semua real $p,r,s$. Contoh desimal: $0.25(1.2a-0.8b+4)=0.3a-0.2b+1$. Desimal di sini eksak, bukan pendekatan; perkalian real menjaga bentuk itu. Contoh simbol umum $\alpha(\beta+\gamma)=\alpha\beta+\alpha\gamma$ untuk bilangan real; kita bebas memberi nama operand tanpa mengubah nilai. Jangan menyimpulkan distribusi penjumlahan terhadap perkalian: $a+(bc)$ biasanya bukan $(a+b)(a+c)$, ambil $a=b=c=1$: kiri 2, kanan 4.

#### 4. Identitas, invers, keunikan dan pembagian

*Kredit:* R1 Bab 3 §1 hlm. 61–63; R2 §2.4.14–2.4.15 hlm. 68. Tinjau [Bab 1.2](books/basic-math/ch01-02-operation-laws.md) bagian identitas/invers. Kita kini melihat bukti untuk real secara eksplisit.

Dua jenis identitas berbeda: 0 netral pada tambah dan 1 netral pada kali. $5+0=5$ bukan contoh identitas perkalian; $5\cdot1=5$ bukan contoh identitas penjumlahan. Dalam operasi kali, 0 bersifat menyerap (menyerap berarti hasil selalu nol) dan tidak netral. Kita akan menurunkannya, bukan menyamakannya dengan identitas.

##### Keunikan identitas dan invers aditif

Identitas unik bila ia bekerja pada **seluruh** anggota, bukan kebetulan pada satu angka. Misalkan $e$ juga identitas untuk penjumlahan. Karena $e$ identitas, $0+e=0$. Karena 0 identitas, $0+e=e$. Maka $e=0$. Dengan prinsip sama, jika $f$ identitas perkalian, $1f=1$ dari sifat $f$ dan $1f=f$ dari sifat 1, jadi $f=1$.

Diberi $a$, jika $a+b=0$, tambahkan $-a$ pada kedua sisi. Asosiasi dan invers memberi

```math
(-a)+(a+b)=((-a)+a)+b=0+b=b,\qquad (-a)+0=-a.
```

Maka $b=-a$. Oleh karena itu invers aditif yang diasumsikan ada juga unik. Di sini pembuktian menggunakan aksioma invers eksistensial untuk $a$, dan menunjukkan tidak ada kandidat kedua. Tidak membuktikan keberadaan hanya dari keunikan.

Pencoretan penjumlahan berlaku untuk semua real: $a+c=b+c$ jika dan hanya jika $a=b$. Tambahkan $-c$ dua sisi dan gunakan asosiativitas; arah balik dengan menambahkan $c$. Tidak ada syarat $c\ne0$ karena 0 juga mempunyai invers aditif (yakni 0).

##### Nol menyerap perkalian

Ambil real $a$. Karena $0+0=0$,

```math
a0=a(0+0)=a0+a0.
```

Tambahkan invers aditif dari $a0$ kedua sisi. Di kiri nol; di kanan $a0$. Jadi $a0=0$ untuk setiap $a$. Komutativitas memberi $0a=0$ juga. Berbeda dengan $0+0=0$ sebagai akibat identitas tambah, ini sebuah teorema kecil dari sifat dasar. Ia sangat penting bagi pembagian.

##### Resiprokal dan keunikan invers perkalian

Untuk setiap $a\ne0$ ada invers perkalian $a^{-1}=1/a$ menurut sifat dasar real. Misalkan $ab=1$. Maka

```math
a^{-1}(ab)=(a^{-1}a)b=1b=b,
\qquad a^{-1}\cdot1=a^{-1}.
```

Jadi $b=a^{-1}$. Invers perkalian unik. Jika $a=0$, untuk setiap $b$ hasil kali $0b=0$ tidak mungkin menjadi 1, karena $0\ne1$. Dengan demikian 0 tidak mempunyai invers perkalian, meskipun memiliki invers aditif.

Contoh: invers aditif dari $-5/7$ adalah $5/7$, sedangkan invers perkaliannya $-7/5$ karena $(-5/7)(-7/5)=1$. Perbedaan ini wajib: invers aditif menargetkan 0, invers perkalian menargetkan 1. Jika $a$ nonnol, $a^{-1}$ juga nonnol: bila nol, $aa^{-1}$ menjadi nol, bertentangan dengan 1. Akibatnya $(a^{-1})^{-1}=a$ sebab $a^{-1}a=1$ dan invers unik.

Definisikan pembagian untuk $b\ne0$ sebagai

```math
\frac ab=ab^{-1}.
```

Maka $a/b$ merupakan satu-satunya real $q$ dengan $bq=a$. Keberadaan: ambil $q=ab^{-1}$. Keunikan: dari $bq=a$ kalikan dengan $b^{-1}$ dan dapat $q=b^{-1}a$. Definisi ini memperluas pembagian dari bilangan rasional ke real tanpa memerlukan desimal berhenti.

Pencoretan perkalian bersyarat: jika $c\ne0$, $ac=bc$ ekuivalen dengan $a=b$ karena dapat dikali $c^{-1}$. Jika $c=0$, sisi kiri dan kanan selalu 0 untuk sembarang $a,b$; tidak ada alasan menyimpulkan $a=b$. Sebagai contoh, $2\cdot0=9\cdot0$ tidak berarti 2=9.

Sifat hasil kali nol: jika $ab=0$, maka $a=0$ atau $b=0$. Buktikan dengan membagi kasus. Jika $a=0$, klaim terpenuhi. Jika $a\ne0$, kalikan dengan $a^{-1}$ sehingga $b=a^{-1}0=0$. Sebaliknya jika salah satu nol, perkalian menyerap. Ini ekuivalensi yang akan dipakai dalam persamaan faktorisasi. Noncontoh berlaku universal: dalam aritmetika sisa modulo 6, kelas 2 dikali kelas 3 menghasilkan kelas 0 meskipun keduanya bukan nol; kelas 2 dan 3 tidak memiliki invers perkalian di sistem itu. Artinya pembuktian mengandalkan **keberadaan invers**; jangan menerapkan sifat pada semua struktur yang memakai nama perkalian.

#### 5. Menurunkan aturan tanda dan urutan tanpa menghafal

*Kredit:* R1 Bab 3 §2 hlm. 64, 68–69 (sifat tanda hasil kali serta invers); Bab 1.2 dan 2.1 A. Bukti di bagian ini memang berlaku pada semua real. Penghitungan manual bertanda dengan latihan panjang menyusul 2.1 C.

Karena $b+(-b)=0$, distribusi bersama sifat nol menyerap memberi

```math
0=a(b+(-b))=ab+a(-b).
```

Dengan keunikan invers aditif, $a(-b)=-(ab)$. Dari komutativitas, $(-a)b=-(ab)$ juga. Kemudian

```math
(-a)(-b)=-[(-a)b]=-[-(ab)]=ab.
```

Ini membuktikan aturan aljabar tanda, tetapi untuk menyimpulkan tanda hasil kita juga memerlukan sifat kepositifan (Bab 2.1 A).

- Jika $a>0,b>0$, maka $ab>0$ berdasarkan sifat dasar positif.
- Jika $a>0,b<0$, maka $-b>0$. Jadi $a(-b)>0$, yaitu $-(ab)>0$. Trikotomi tanda memberi $ab<0$.
- Jika $a<0,b>0$, tukar faktor dengan komutativitas dan gunakan alasan sebelumnya.
- Jika $a<0,b<0$, maka $-a,-b>0$. Hasil kalinya positif dan sama dengan $ab$, jadi $ab>0$.
- Jika salah satu nol, hasil nol.

Maka tabel perkalian tanda bukan aturan yang terlepas dari aksioma; ia mengikuti distribusi, keunikan invers aditif, dan kepositifan.

##### Bukti tanda invers perkalian

Ambil $a>0$. Invers $a^{-1}$ tidak nol. Jika ia negatif, maka $a a^{-1}$ negatif dengan teorema tadi. Padahal $aa^{-1}=1$, dan $1>0$ telah dibuktikan di Bab 2.1 A. Kontradiksi, jadi $a^{-1}>0$.

Jika $a<0$ dan $a^{-1}>0$, produk negatif lagi, berlawanan dengan 1 positif. Karena invers bukan nol, kita harus memiliki $a^{-1}<0$. Dengan demikian invers perkalian memiliki tanda sama dengan bilangan semula, sedangkan invers aditif mengambil tanda lawannya. Khusus nol tidak punya invers perkalian.

Untuk $b\ne0$, $a/b=ab^{-1}$; tanda hasil bagi mengikuti tanda hasil kali karena $b^{-1}$ memiliki tanda sama dengan $b$. Jika $a=0$, hasilnya 0, jika $a,b$ sama tanda dan keduanya nonnol hasil positif, jika tanda berbeda hasil negatif. Tidak ada "tanda hasil bagi" untuk $b=0$ karena operasinya tidak terdefinisi.

Karena pembahasan pertidaksamaan akan segera datang, perhatikan konsekuensi awal: jika $a>b$ dan $k>0$, $k(a-b)>0$, sehingga $ka-kb>0$. Jika $k<0$, $k(a-b)<0$ maka $ka<kb$. Bila $k=0$, kedua sisi menjadi nol sama. Ketiga kasus penting; tidak boleh membagi kesamaan atau pertidaksamaan dengan $k$ sebelum memastikan bukan nol. Ekuivalensi dan latihan pertidaksamaan lengkap dibahas di 2.2.

**Jembatan dengan nilai mutlak.** Bab 2.1 A menjanjikan penjelasan mengapa $|a+b|\le |a|+|b|$. Definisi nilai mutlak memberi $-|a|\le a\le |a|$, serta $-|b|\le b\le |b|$. Dari sifat penjumlahan mempertahankan urutan, jumlahkan dua batas bawah dan dua batas atas: $-(|a|+|b|)\le a+b\le |a|+|b|$. Tulis $M=|a|+|b|\ge0$. Jika $a+b\ge0$, maka $|a+b|=a+b\le M$. Jika $a+b<0$, negasikan batas bawah (negasi membalik urutan) untuk mendapat $-(a+b)\le M$, juga berarti $|a+b|\le M$. Ini pertidaksamaan segitiga untuk real; nama segitiga berkaitan dengan hubungan jarak langsung dan jalur perantara yang akan diperdalam di geometri. Tidak semua pasangan memberi kesamaan.

#### 6. Transfer identitas dan operasi pecahan ke bilangan real

*Kredit:* R1 Bab 3 §1 hlm. 62–63 (hasil terdahulu berlaku pada real, silang/pencoretan/invers); Bab 1.2, 0.3 dan 1.3 A. Bentuk perkalian polinomial akan diperdalam pada Bab 3.1.

Mari buktikan kembali satu identitas dengan $a,b$ sembarang real. Gunakan pangkat dua sebagai singkatan produk dengan dirinya.

```math
\begin{aligned}
(a+b)^2
&=(a+b)(a+b)\\
&=a(a+b)+b(a+b) &&\text{distribusi}\\
&=a^2+ab+ba+b^2\\
&=a^2+2ab+b^2 &&\text{komutatif dan asosiasi}.
\end{aligned}
```

Ganti $b$ dengan $-b$, gunakan aturan tanda untuk mendapatkan $(a-b)^2=a^2-2ab+b^2$. Dengan distribusi $(a+b)(a-b)=a^2-ab+ba-b^2=a^2-b^2$. Identitas ini berlaku untuk rasional, irasional, dan campuran. Bukan karena setiap bilangan real adalah penjumlahan benda dalam jumlah bulat; bukti hanya memerlukan hukum operasi umum.

Contoh $(3+\sqrt2)^2=9+6\sqrt2+2=11+6\sqrt2$. Tidak perlu mengaproksimasi $\sqrt2$ sebelum menghitung. $(5+2\sqrt3)(5-2\sqrt3)=25-4\cdot3=13$. Ini menyiapkan rasionalisasi akar nanti. Perhatikan bahwa selisih kuadrat $(a+b)(a-b)=a^2-b^2$ juga diperlukan untuk memeriksa invers atau menyelesaikan persamaan.

##### Kesetaraan hasil bagi: buktikan kedua arah

Untuk real $a,b,c,d$ dengan $b,d\ne0$, kita akan menunjukkan

```math
\frac ab=\frac cd\quad\Longleftrightarrow\quad ad=bc.
```

Arah kanan: kalikan kedua ruas kesamaan pertama dengan $bd$ yang nonnol (sifat hasil kali nol memastikan). Di kiri $ab^{-1}bd=ad$ dan di kanan $cd^{-1}bd=bc$ melalui komutativitas dan asosiativitas. Maka $ad=bc$.

Arah kiri: mulai dengan $ad=bc$. Kalikan kedua sisi dengan $(bd)^{-1}$. Untuk $b,d\ne0$, $(bd)^{-1}=b^{-1}d^{-1}$ karena produk $bd\cdot b^{-1}d^{-1}=1$; invers unik. Dengan menyederhanakan, diperoleh $ab^{-1}=cd^{-1}$. Jadi dua arah sah. Bila $b$ atau $d$ nol, perkalian silang sebagai persamaan formal mungkin menghasilkan kalimat tertentu, tetapi ekspresi hasil bagi awal tidak memiliki nilai. Maka ekuivalensi tidak berlaku tanpa domain.

Contoh yang melibatkan irasional, kesetaraan

```math
\frac{2+\sqrt3}{5}=\frac{4+2\sqrt3}{10}
```

dapat diverifikasi dengan silang $(2+\sqrt3)10=(4+2\sqrt3)5$, kedua ruas $20+10\sqrt3$. Tidak harus mengubah semuanya menjadi desimal.

##### Empat aturan hasil bagi

Jika $b,d\ne0$ berlaku

```math
\begin{aligned}
\frac ab+\frac cd &=\frac{ad+bc}{bd},\\
\frac ab-\frac cd &=\frac{ad-bc}{bd},\\
\frac ab\cdot\frac cd&=\frac{ac}{bd}.
\end{aligned}
```

Bukti tambah: $\frac ab=\frac{ad}{bd}$ dan $\frac cd=\frac{bc}{bd}$ dari perkalian silang, kemudian distribusi faktor bersama $(bd)^{-1}$. Pengurangan menggunakan invers aditif. Perkalian adalah $ab^{-1}cd^{-1}=ac(bd)^{-1}$. Hasil bagi dua pecahan membutuhkan syarat tambahan $c\ne0$ (pembagi $c/d$ bukan nol):

```math
\frac{a/b}{c/d}=\frac ab\cdot\frac dc=\frac{ad}{bc}.
```

Pasangan $c/d$ dan $d/c$ memang saling invers karena hasil kalinya 1 dan penyebut nonnol. Jangan menukar pembilang/penyebut pecahan pertama. Contoh $\frac{3/\sqrt2}{2/5}=\frac{15}{2\sqrt2}$, karena $\sqrt2,2,5$ nonnol. Tidak wajib merasionalkan penyebut untuk memberi hasil eksak. Bentuk irasional bukan alasan membuang aturan yang benar.

Pencoretan faktor berasal dari distribusi jika kelompok perlu difaktorkan dulu. Contoh

```math
\frac{u^2-9}{u-3}=u+3,\qquad u\ne3.
```

Karena $u^2-9=(u+3)(u-3)$, kita membatalkan faktor $u-3$ yang nonnol. Hasil kanan mempunyai nilai di $u=3$ jika dipandang tersendiri, tetapi persamaan dengan kiri hanya sah pada domain asal. Dalam $(a+b)/a$ tidak boleh mencoret $a$ dengan suku $a$ di pembilang sehingga menyatakan $b$; distribusi justru memberi $1+b/a$ dengan $a\ne0$.

#### 7. Laboratorium dua objek: paritas sebagai sistem aljabar

*Kredit utama:* R1 Bab 3 §1 hlm. 63 (latihan seluruh hukum untuk sistem dua objek). Konsep paritas dan kongruensi modulo telah diajarkan di Bab 0.2. Berikut pengembangan penuh, bukan sekadar mencantumkan bahwa tabel itu ada.

Ketika bekerja dengan bilangan bulat, kita dapat mengelompokkan setiap bilangan menjadi genap atau ganjil. **Paritas** (*parity*, Latin *paritas*, terkait *par*, setara) adalah klasifikasi berdasarkan sisa bagi 2: genap memiliki sisa 0, ganjil sisa 1. Kita akan membangun sistem yang tidak mencatat angka asalnya. Ia hanya mengingat dua jenis, $E$ (even, genap) dan $O$ (odd, ganjil). Misalnya 12, 4, 0, -8 semuanya memiliki tipe $E$; 9, -3, 1 tipe $O$. Ini merupakan dua kelas bilangan, bukan dua bilangan bulat tertentu.

Definisikan $X\oplus Y$ sebagai paritas jumlah sembarang wakil bulat dari kelas $X,Y$, dan $X\odot Y$ sebagai paritas hasil kali. Lambang $\oplus$ dan $\odot$ di sini berarti dua operasi baru. Kita memakai huruf berbeda dari real untuk menghindari salah baca. Khusus $E,O$ kita boleh juga menulis $0_2,1_2$ untuk elemen yang berperan sebagai identitas; subscript mengingatkan sistem dua elemen.

##### Langkah pertama: operasi tidak bergantung pada wakil

Untuk bilangan genap tulis $2r$, ganjil tulis $2r+1$, dengan $r$ bulat. Jika wakil diubah dari $m$ ke $m+2k$ dan $n$ ke $n+2\ell$, jumlah baru

```math
(m+2k)+(n+2\ell)=m+n+2(k+\ell)
```

berbeda dari jumlah lama dengan kelipatan 2, maka paritas sama. Produk baru

```math
(m+2k)(n+2\ell)
=mn+2(kn+\ell m+2k\ell)
```

juga berbeda dengan kelipatan 2. Jadi hasil didefinisikan secara tunggal tanpa memedulikan contoh wakil. Ini disebut **well-defined** (terdefinisi dengan baik): jika nama atau representasi yang berbeda menunjuk objek setara, hasil operasi tetap sama. Noncontoh: ingin mengartikan hasil penjumlahan kelas paritas sebagai angka bulat tertentu; $2+4=6$ dan $2+6=8$ memberi angka berbeda meskipun paritas sama, jadi bukan operasi yang terdefinisi pada dua kelas dengan keluaran angka asli.

Dari Bab 0.2 kita memperoleh tabel:

| $\oplus$ | $E$ | $O$ |
|---|---|---|
| $E$ | $E$ | $O$ |
| $O$ | $O$ | $E$ |

| $\odot$ | $E$ | $O$ |
|---|---|---|
| $E$ | $E$ | $E$ |
| $O$ | $E$ | $O$ |

Baris adalah operand pertama, kolom operand kedua. Contoh $O\oplus O=E$ karena $(2r+1)+(2s+1)=2(r+s+1)$. Untuk $O\odot O$ hasil $(2r+1)(2s+1)=2(2rs+r+s)+1$ ganjil. Semua entri lain berasal dari definisi genap/ganjil dan operasi bulat; tidak dipilih sembarangan. Tabel ini adalah semua kemungkinan pasangan, bukan perkiraan berdasarkan data.

##### Langkah kedua: periksa daftar sifat satu per satu

**Ketertutupan:** setiap sel tabel adalah $E$ atau $O$; untuk setiap pasangan ada tepat satu hasil. Terbukti untuk kedua operasi karena hanya dua objek yang mungkin.

**Komutativitas:** kedua tabel simetris terhadap diagonal, misalnya sel $(E,O)$ sama dengan $(O,E)$. Karena hanya empat kombinasi pada masing-masing tabel, ini membuktikan hukum untuk seluruh pasangan, bukan hanya contoh terpilih.

**Identitas dan invers aditif:** baris dan kolom $E$ pada tabel tambah memberi kembali operand lain, yakni $E\oplus E=E$, $E\oplus O=O$, $O\oplus E=O$. Jadi identitas aditif $E$. Invers aditif $E$ adalah $E$ sendiri, invers aditif $O$ adalah $O$ sendiri karena $O\oplus O=E$. Keduanya unik dengan mengecek dua kandidat dalam masing-masing baris.

**Identitas dan invers perkalian:** pada tabel kali, baris/kolom $O$ memberi $O\odot E=E$, $O\odot O=O$, $E\odot O=E$. Jadi identitas perkalian $O$; $E$ menyerap perkalian. Satu-satunya elemen bukan identitas tambah (bukan "nol") adalah $O$, dengan invers perkalian $O$. $E$ tidak mempunyai invers perkalian karena barisnya tidak pernah menghasilkan $O$. Identitas berbeda karena $E\ne O$.

##### Langkah ketiga: asosiativitas dan distributivitas

Asosiatif tambah meminta $(X\oplus Y)\oplus Z=X\oplus(Y\oplus Z)$ untuk semua tiga kelas. Ada delapan kombinasi, dan kita dapat menghitung semuanya. Agar benar-benar melihat bagaimana tabel membuktikan, berikut tabel tiga masukan untuk kedua operasi. Kolom tengah dan kanan diberi nama kiri/kanan sesuai letak kurung.

| $X,Y,Z$ | Tambah kiri | Tambah kanan | Kali kiri | Kali kanan |
|---|---|---|---|---|
| $E,E,E$ | $E$ | $E$ | $E$ | $E$ |
| $E,E,O$ | $O$ | $O$ | $E$ | $E$ |
| $E,O,E$ | $O$ | $O$ | $E$ | $E$ |
| $E,O,O$ | $E$ | $E$ | $E$ | $E$ |
| $O,E,E$ | $O$ | $O$ | $E$ | $E$ |
| $O,E,O$ | $E$ | $E$ | $E$ | $E$ |
| $O,O,E$ | $E$ | $E$ | $E$ | $E$ |
| $O,O,O$ | $O$ | $O$ | $O$ | $O$ |

Contoh baris $O,E,O$: kiri tambah $(O\oplus E)\oplus O=O\oplus O=E$. Kanan tambah $O\oplus(E\oplus O)=O\oplus O=E$. Untuk kali, kiri $(O\odot E)\odot O=E\odot O=E$ dan kanan $O\odot(E\odot O)=O\odot E=E$. Baris lain dihitung dengan cara yang sama. Semua delapan kombinasi tercakup, maka asosiatif untuk tambah dan kali. Di himpunan tak berhingga, menghitung delapan contoh tidak membuktikan semua kasus; di sini delapan benar-benar seluruh kemungkinan.

Distributivitas kiri $X\odot(Y\oplus Z)=(X\odot Y)\oplus(X\odot Z)$. Daripada delapan baris lagi, ambil dua kasus pada $X$.

- Jika $X=E$, sisi kiri $E$ karena $E$ menyerap. Sisi kanan $E\oplus E=E$. Tidak bergantung pada $Y,Z$.
- Jika $X=O$, sisi kiri $Y\oplus Z$ karena $O$ identitas kali. Sisi kanan $Y\oplus Z$ dengan alasan yang sama.

Tidak ada kasus ketiga; distributivitas kiri terbukti. Distributivitas kanan dari komutativitas kali: $(Y\oplus Z)\odot X=X\odot(Y\oplus Z)$, kemudian distribusi kiri, kemudian komutatif kembali.

Kini seluruh daftar sifat field telah diperiksa. Sistem ini disebut **field dua elemen** (sering ditulis $\mathbb F_2$) atau bilangan sisa modulo 2. Kita tidak perlu mempelajari teori field berhingga sekaligus; yang penting melihat pola aksiomanya. Ada perbedaan mendasar dari real: $1_2+1_2=0_2$. Itu tidak salah karena simbol merepresentasikan kelas sisa: ganjil + ganjil genap. Dalam $\mathbb R$, $1+1=2\ne0$. Menukar sistem diam-diam membuat identitas yang benar tampak salah.

##### Langkah keempat: menguji transfer teorema

Karena sistem dua objek memenuhi semua aturan aljabar lapangan, bukti yang **hanya memakai aturan tersebut** berlaku juga di sana. Misal hasil kali nol, invers unik, ekspansi $(X\oplus Y)^2$ dan selisih kuadrat dalam notasi sistemnya. Kita tidak dapat mengambil hasil yang memerlukan urutan positif real tanpa pemeriksaan tambahan.

Coba andaikan pada sistem ini ada urutan yang memenuhi dua aksioma kepositifan real. Teorema 1 positif yang kita buktikan di Bab 2.1 A memakai aksioma aljabar dan kepositifan, jadi akan memberi $O>0$. Jumlah dua positif harus positif, maka $O\oplus O=E>0$. Tetapi $E$ adalah nol, dan nol menurut aksioma bukan positif. Kontradiksi. Maka sistem paritas tidak dapat diberi urutan yang memenuhi aksioma kepositifan real. Ini menunjukkan perbedaan antara field dan field yang terurut.

Contoh nyata transfer: dalam real $2ab$ pada identitas kuadrat merupakan penjumlahan $ab+ab$. Pada sistem dua elemen, setiap elemen ditambah dirinya menghasilkan $E$. Jadi komponen silang pada ekspansi kuadrat bernilai $E$ di sistem itu. Untuk $X,Y$ dalam sistem paritas, $(X\oplus Y)\odot(X\oplus Y)=(X\odot X)\oplus(Y\odot Y)$, karena dua produk silang membatalkan diri. Pada real formula $(a+b)^2=a^2+b^2$ biasanya salah; contoh $1+1$ memberi kuadrat 4, bukan 2. Jangan mengambil hasil dari sistem khusus dan menerapkannya kembali pada real tanpa alasan.

#### 8. Latihan bertingkat

Selesaikan dengan menulis alasan yang cukup. Beberapa soal sengaja memerintahkan "jangan ekspansi", karena pelajar perlu tahu kapan cukup memakai satu hukum.

##### A. Identifikasi dan gunakan hukum

1. Apakah $\mathbb N_+$ tertutup terhadap penjumlahan, perkalian, pengurangan? Beri alasan atau kontra-contoh.
2. Apakah $\mathbb Z$ tertutup terhadap pembagian dengan penyebut nonnol? Apakah $\mathbb R$ tertutup terhadap pembagian jika semua pasangan diperbolehkan?
3. Buktikan $\mathbb Q$ tertutup terhadap penjumlahan dan perkalian menggunakan representasi pecahan.
4. Beri contoh dua irasional yang jumlahnya rasional, dua irasional yang produknya rasional.
5. Isi ruang kosong melalui komutativitas: $7+a=\square+7$; $5m=m\square$; $(2x+1)(4y-3)=\square(2x+1)$.
6. Isi melalui asosiativitas: $(u+3)+v=u+\square$; $(9r)5=9\square$; $[(2a+1)(b-3)](books/basic-math/c+6)=(2a+1)\square$.
7. Tulis bentuk sama tanpa ekspansi: $3(b-2)$; $(x+6)(2y-1)$; $(6-m)+(n+5)$; $(0.07)t$.
8. Nyatakan hukum yang mengizinkan $p(q+r)=(q+r)p$. Bedakan dari hukum yang mengizinkan $p(q+r)=pq+pr$.
9. Susun tanpa ekspansi $4d\cdot6b\cdot3c$, dan tulis huruf menurut alfabet.
10. Sederhanakan $2a\cdot7z\cdot3(x+y)$, jangan kembangkan kelompok.
11. Susun ulang $(0.25u)(4v)(-2w)$, sebut hukum.
12. Susun ulang $\frac23 d\cdot\frac35 b\cdot\frac14 a$.
13. Susun ulang $3(x-2)\cdot4(x+6)\cdot2b$ tanpa mengembangkan.
14. Beri contoh bahwa pengurangan dan pembagian tidak komutatif, dan contoh bahwa keduanya tidak asosiatif.
15. Andaikan lingkaran kecil $C$ dan segitiga kecil $T$ adalah nama dua bilangan real; tulis bentuk setara $C T$ tanpa menghitung, lalu perluas $T(C+2)$.

##### B. Distribusi dan transfer aljabar

16. Ubah penjumlahan empat $p$ menjadi perkalian lalu buktikan $4(p+q)=4p+4q$ dengan makna pengulangan dan hukum tambah.
17. Kembangkan $8(a-5)$ dan $(3+b)7$.
18. Kembangkan $r(2u+6v-w)$.
19. Kembangkan $3x(4y+5z)$ dan $(x+4)(y+2)$.
20. Kembangkan $(a-2)(b+c+1)$ secara lengkap.
21. Kembangkan $0.6(0.5p+1.2)$ dan $2.5(1.6a-0.4b+0.8c)$.
22. Kembangkan $2st(3u-5v+1)$.
23. Kembangkan $K(M+N)$ dan $1(a+b)$ ketika semua huruf real. Apakah $1$ identitas tambah?
24. Buktikan $a(b-c)=ab-ac$ dari definisi kurang, distributivitas dan lawan produk.
25. Kembangkan $(2+\sqrt5)^2$ dan $(3+\sqrt7)(3-\sqrt7)$.
26. Buktikan $(a-b)^2=a^2-2ab+b^2$ menggunakan operasi real.
27. Beri kontra-contoh klaim $a+bc=(a+b)(a+c)$.

##### C. Invers, tanda, pembagian, pembuktian

28. Buktikan jika $e$ identitas tambah dan 0 identitas tambah, maka $e=0$.
29. Tentukan invers aditif dan resiprokal dari $7,-2/3,1,0$. Cek masing-masing yang ada.
30. Buktikan invers perkalian unik apabila $a\ne0$.
31. Buktikan $a0=0$ dengan distribusi dan pencoretan penjumlahan.
32. Dapatkah menyimpulkan $a=b$ dari $a+c=b+c$ saat $c=0$? Dari $ac=bc$ saat $c=0$? Jelaskan.
33. Selesaikan $(x-4)(x+6)=0$ dengan sifat hasil kali nol.
34. Buktikan jika $a>0,b<0$ maka $ab<0$ tanpa memakai tabel tanda sebagai aksioma.
35. Buktikan bahwa invers dari negatif adalah negatif dan invers dari positif adalah positif.
36. Jika $a/b=c/d$ dengan $b,d\ne0$, buktikan $ad=bc$, lalu arah balik.
37. Tambah $\frac{\sqrt3}{2}+\frac{1}{3}$; kalikan $\frac{2}{\sqrt3}\cdot\frac{\sqrt3}{5}$.
38. Bagikan $\frac{5}{\sqrt2}$ oleh $\frac34$; nyatakan kondisi penyebut.
39. Sederhanakan $\frac{x^2-16}{x-4}$ dengan domain.
40. Jelaskan mengapa $\frac{a+b}{a}=b$ bukan hukum umum dan tulis bentuk yang benar jika $a\ne0$.
41. Misal $b>c$ dan $k<0$. Buktikan $kb<kc$; apa yang terjadi jika $k=0$?
42. Jika $a,b$ nonnol, buktikan $(ab)^{-1}=a^{-1}b^{-1}$ dengan mengecek hasil kali.

##### D. Sistem dua objek dan review

43. Tentukan paritas $(19+(-7))$ dan $(16-3)11$ tanpa perlu menghitung hasil bulat lengkap; jelaskan aturan.
44. Jika wakil $m$ diganti $m+2k$ tetapi $n$ tetap, tunjukkan kelas $m+n$ dan $mn$ tidak berubah.
45. Buat tabel $\oplus,\odot$ dari ingatan dan jelaskan setiap entri melalui rumus genap/ganjil.
46. Dari tabel, buktikan identitas dan invers kedua operasi pada dua elemen, termasuk tidak adanya invers kali untuk $E$.
47. Periksa sendiri delapan kombinasi asosiativitas tambah/kali. Mengapa pengecekan itu dapat menjadi bukti?
48. Berikan bukti distributivitas pada paritas dengan memilih kasus $X=E$ atau $X=O$.
49. Mengapa $\mathbb F_2$ tidak dapat menjadi field terurut dengan sifat kepositifan real? Gunakan $O\oplus O$.
50. Hitung $(O\oplus O)\odot O$ dan $(O\odot O)\oplus E$; apa bedanya dari menulis real $(1+1)1$ dan $1\cdot1+0$?
51. Review prioritas: hitung $5\cdot3+4(2\cdot7-8/2)-2\cdot9$. Benar atau salah: $2(4\cdot5-5\cdot4)+3\cdot4-2\cdot6<0$?
52. Gambar garis dari $-4$ sampai 4 dan tandai bulat pada $[-3,3]$. Bandingkan $-8,-5$. Daftar cacah dengan $-3<x<4$.
53. Nyatakan bahwa $\star,\square,\triangle$ menamai real. Tulis ulang $6\star$ dengan menukar faktor saja; kembangkan $3\star(4\square+2\triangle)$.
54. Hitung dua bentuk $4(3+8)$ dan $4\cdot3+4\cdot8$, lalu jelaskan mengapa satu contoh tidak membuktikan distributivitas.
55. Bandingkan $|a+b|$ dan $|a|+|b|$ untuk $a=-4,b=7$. Buktikan pertidaksamaan umum tersebut menggunakan dua batas nilai mutlak.

#### 9. Pembahasan latihan

1. Ya, tambah/kali dua bulat positif memberi bulat positif; pengurangan tidak, misalnya $4-4=0$ bukan $\mathbb N_+$.
2. Tidak, $1/3$ bukan bulat. Real juga tidak tertutup untuk setiap pasangan karena $1/0$ tidak terdefinisi; bila penyebut nonnol hasil tetap real.
3. Untuk $m/n,p/q$ dengan penyebut nonnol, jumlah $(mq+pn)/(nq)$ dan kali $mp/(nq)$ berbentuk rasional sebab operasi bulat tertutup dan $nq\ne0$.
4. $\sqrt3+(-\sqrt3)=0$; $\sqrt3\cdot\sqrt3=3$. Keduanya irasional sebelum operasi, hasil rasional.
5. $a$; 5; $(4y-3)$. Operand ditukar utuh.
6. $(3+v)$; $(r\cdot5)$; $[(b-3)(c+6)]$. Urutan masukan tetap.
7. $(b-2)3$; $(2y-1)(x+6)$; $(n+5)+(6-m)$; $t(0.07)$.
8. Pertama komutativitas perkalian, karena dua faktor ditukar; kedua distributivitas, karena satu faktor dikalikan ke setiap suku dalam kelompok.
9. $4\cdot6\cdot3\,bcd=72bcd$. Komutatif untuk memindah dan asosiatif mengelompokkan.
10. $42az(x+y)$. Semua faktor numerik digabung; tanda kurung tetap.
11. $(0.25\cdot4\cdot(-2))uvw=-2uvw$. Komutatif dan asosiatif; $0.25\cdot4=1$.
12. $(2/3)(3/5)(1/4)abd=(2/20)abd=abd/10$. Penyebut semuanya nonnol.
13. $24b(x-2)(x+6)$. Tidak perlu distribusi.
14. $6-2=4\ne2-6=-4$; $6/2=3\ne2/6=1/3$. $(6-2)-1=3$, tetapi $6-(2-1)=5$. $(24/4)/2=3$ tetapi $24/(4/2)=12$.
15. $TC$; $TC+2T$. Bentuk gambar hanya nama bilangan; operasi adalah operasi real.
16. $p+p+p+p=4p$. Empat kopi $(p+q)$ dikelompokkan ulang menjadi empat $p$ dan empat $q$, sehingga $4p+4q$. Untuk pengali real umum, distribusi adalah sifat dasar.
17. $8a-40$; $21+7b$.
18. $2ru+6rv-rw$.
19. $12xy+15xz$; $xy+2x+4y+8$.
20. $ab+ac+a-2b-2c-2$.
21. $0.3p+0.72$; $4a-1b+2c=4a-b+2c$.
22. $6stu-10stv+2st$.
23. $KM+KN$; $a+b$. 1 identitas kali, bukan identitas tambah (misalnya $4+1=5$).
24. $a(b-c)=a[b+(-c)]=ab+a(-c)=ab+[-(ac)]=ab-ac$.
25. $4+4\sqrt5+5=9+4\sqrt5$; $9-7=2$.
26. Distribusi $(a-b)(a-b)=a^2-ab-ba+b^2$. Komutatif memberi $ab=ba$, sehingga bentuk yang diminta.
27. Ambil $a=2,b=3,c=4$. Kiri $2+12=14$, kanan $(5)(6)=30$. Tidak sama.
28. $0+e=0$ dengan sifat identitas $e$; $0+e=e$ dari identitas 0; maka $e=0$.
29. 7: $-7$, $1/7$; $-2/3$: $2/3$, $-3/2$; 1: $-1$, 1; 0: 0, tidak ada resiprokal. Tambahkan pasangan aditif dan cek 0, kalikan pasangan resiprokal dan cek 1; untuk 0 produk apa pun 0.
30. Jika $ab=1$ dan $a\ne0$, kalikan kiri oleh $a^{-1}$ sehingga $b=a^{-1}$. Tidak ada kandidat lain.
31. $a0=a(0+0)=a0+a0$. Tambahkan $-(a0)$ kedua sisi, menghasilkan $0=a0$.
32. Ya pada penjumlahan, bahkan jika $c=0$. Tidak pada perkalian; $2\cdot0=3\cdot0$ tetapi 2 tidak sama dengan 3.
33. $x-4=0$ atau $x+6=0$; $x=4,-6$. Kedua nilai memberi satu faktor nol.
34. $-b>0$ maka $a(-b)>0$. Karena $a(-b)=-(ab)$, diperoleh $-(ab)>0$, sehingga $ab<0$.
35. Invers nonnol. Jika berbeda tanda dari bilangan nonnol asalnya, hasil kali negatif; tetapi harus 1 positif. Jadi tandanya sama.
36. Kalikan oleh nonnol $bd$ untuk arah pertama, beri $ad=bc$. Untuk arah balik kalikan kesamaan silang dengan $(bd)^{-1}=b^{-1}d^{-1}$, sehingga $a/b=c/d$.
37. $\frac{3\sqrt3+2}{6}$; $\frac{2}{5}$ karena $\sqrt3$ nonnol.
38. $\frac{5}{\sqrt2}\cdot\frac43=\frac{20}{3\sqrt2}$. $\sqrt2\ne0$, 3 dan 4 nonnol, pembagi $3/4\ne0$.
39. $(x+4)(x-4)/(x-4)=x+4$ dengan $x\ne4$. Domain asal tidak dipulihkan.
40. Misal $a=2,b=4$, kiri 3, kanan 4. Bentuk benar $1+b/a$ untuk $a\ne0$, melalui distribusi invers.
41. $b-c>0$. Perkalian dengan $k<0$ memberi $k(b-c)=kb-kc<0$, maka $kb<kc$. Jika $k=0$, keduanya sama dengan 0.
42. $ab$ nonnol karena sifat hasil kali nol. $(ab)(a^{-1}b^{-1})=(aa^{-1})(bb^{-1})=1$. Keunikan invers memberi hasil.
43. Ganjil + ganjil genap, karena $-7$ ganjil. Genap dikurangi ganjil ganjil, kali ganjil tetap ganjil.
44. Jumlah baru berbeda $2k$, produk baru berbeda $2kn$, keduanya kelipatan 2. Jadi kelas tidak berubah.
45. Tabel tambah: $EE\mapsto E, EO\mapsto O, OE\mapsto O, OO\mapsto E$. Tabel kali: tiga pilihan yang memiliki E menghasilkan E, $OO\mapsto O$. Untuk tambah genap+ganjil $2r+2s+1=2(r+s)+1$; untuk dua ganjil jumlah $2(r+s+1)$; produk dengan faktor genap punya faktor 2; produk dua ganjil berbentuk $2(2rs+r+s)+1$.
46. $E$ identitas tambah karena penjumlahan dengan E mempertahankan kelas; invers kedua kelas adalah diri sendiri. $O$ identitas kali dan invers dari $O$ adalah $O$. Semua perkalian dengan $E$ memberi $E$, tidak pernah $O$, maka tidak memiliki invers kali.
47. Untuk tambah kedua pengelompokan berturut-turut memberi $E,O,O,E,O,E,E,O$ menurut urutan $EEE,EEO,EOE,EOO,OEE,OEO,OOE,OOO$. Kali keduanya memberi $E,E,E,E,E,E,E,O$. Karena daftar memuat $2^3=8$ triple yang mungkin, semua kasus diperiksa, membuktikan sifat.
48. Jika $X=E$, kiri $E$ dan kanan $E\oplus E=E$. Jika $X=O$, kedua sisi $Y\oplus Z$ karena O identitas. Tidak ada X lain.
49. Jika sifat kepositifan real berlaku, $O$ (identitas kali) positif dengan bukti 1 positif. Jumlahnya dengan diri sendiri harus positif, tapi hasil $E$ identitas tambah (nol) tidak positif. Kontradiksi.
50. $(O\oplus O)\odot O=E\odot O=E$; $(O\odot O)\oplus E=O\oplus E=O$. Real ekspresi pertama 2, kedua 1. Sistem paritas mempertahankan kelas, bukan nilai bulat asal.
51. $15+4(14-4)-18=15+40-18=37$. Pertidaksamaan: $2(20-20)+12-12=0$, klaim $0<0$ salah.
52. Titik penuh $-3,-2,-1,0,1,2,3$ pada garis, tidak dihubungkan. $-8<-5$. Cacah $0,1,2,3$.
53. $\star\cdot6$ dari komutativitas; $12\star\square+6\star\triangle$ dari distribusi. Semua simbol adalah nama real, bukan operasi geometri.
54. $4(11)=44$; $12+32=44$. Hasil spesifik sama, tetapi aksioma mencakup semua real, tidak hanya tiga angka ini.
55. $|-4+7|=3$, sedangkan $|-4|+|7|=11$. Secara umum definisi memberi $-|a|\le a\le|a|$ dan $-|b|\le b\le|b|$. Jumlahkan batas bawah dan atas; jika jumlah nonnegatif, ia sendiri tidak melebihi batas atas; jika negatif, negasi jumlah tidak melebihi negasi batas bawah. Kedua kasus menghasilkan $|a+b|\le|a|+|b|$.

#### 10. Evaluasi penguasaan tanpa kunci

1. Jelaskan perbedaan ketertutupan, identitas dan invers; beri contoh domain nontertutup terhadap pembagian meskipun penyebut bukan nol.
2. Nyatakan seluruh aksioma field dan klasifikasikan apakah bilangan bulat merupakan field.
3. Sederhanakan $4(x+2)\cdot2(y-1)\cdot5a$ tanpa memperluas.
4. Kembangkan $0.4(2.5u+0.5v-3)$ dan $(t+4)(a+b-1)$.
5. Buktikan keunikan identitas perkalian.
6. Buktikan bahwa $0a=0$ menggunakan hukum yang diterima.
7. Buktikan keunikan invers perkalian dan jelaskan kasus nol.
8. Buktikan $(-a)(-b)=ab$ dari distribusi dan invers aditif.
9. Turunkan tanda $a/b$ untuk $a,b$ negatif serta untuk $a$ positif, $b$ negatif. Sertakan kasus $a=0$.
10. Buktikan ekuivalensi pecahan melalui perkalian silang dengan semua syarat.
11. Hitung $\frac{4}{3\sqrt2}+\frac{\sqrt2}{6}$ dengan tepat; pertahankan domain.
12. Sederhanakan $\frac{z^2-25}{z-5}$ dan jelaskan pengecualian domain.
13. Bangun tabel dua operasi paritas dan tunjukkan operasi independen dari wakil kelas.
14. Verifikasi komutativitas, identitas dan invers dari tabel dua elemen.
15. Buktikan asosiativitas untuk tambah dan kali dari seluruh kemungkinan kelas.
16. Buktikan distributivitas dengan dua kasus pengali pada dua elemen.
17. Jelaskan dengan contoh mengapa teorema yang hanya menggunakan aksioma field dapat berlaku pada real dan sistem paritas, tetapi urutan positif tidak dapat ditransfer.
18. Tulis satu penalaran salah buatanmu yang menggunakan pencoretan faktor nol; perbaiki secara eksplisit.

Target 29/36 poin (2 per soal). Kegagalan menyebut domain nonnol, membuktikan hanya satu arah ekuivalensi, atau memperlakukan elemen $O$ sebagai bilangan 1 real harus diremediasi walaupun skor total tinggi.

#### 11. Ringkasan dan rute berikutnya

Kita telah menata hukum operasi real, membedakan sifat yang diasumsikan dan hasil deduksi, melakukan ekspansi/pencoretan, membuktikan tanda invers, dan memeriksa contoh lengkap sistem dua elemen. Dengan Bab 2.1 A dan Bab 1.2, seluruh R1 Bab 3 §1 serta R2 §2.4 kini dapat diaudit. R1 §2 belum lengkap: keluarga rasionalisasi, bentuk $a+b\sqrt d$ dan persamaan akar akan dikembangkan di 3.3–3.4. R2 §3.4–3.6 (aritmetika bertanda, contoh model, pecahan/desimal, review kumulatif) adalah target 2.1 C. Jangan melewati bab tersebut hanya karena kita sudah mengetahui aturan tanda secara teoretis.

- [R1](REFERENCES.md#r1), Lang, *Basic Mathematics*, 1971, Bab 3 §1 hlm. 61–63, seluruh latihan sistem dua objek; §2 hlm. 64, 68–69 untuk sifat tanda dan invers.
- [R2](REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, revisi 2009/PDF 2010, §2.4 hlm. 63–71 hingga sebelum §2.5 (contoh dan latihan, termasuk review pada hlm. 71). Kredit daftar sifat, susunan latihan faktor, komutativitas, asosiativitas, distribusi, identitas/invers, dan ekspansi numerik/simbolis.
- [H15](REFERENCES.md#h15), etimologi kosakata sifat operasi, invers dan paritas; [H3](REFERENCES.md#h3) untuk sejarah istilah hukum operasi.

### Bab 2.1 C — Empat operasi bilangan bertanda dan penerapannya

Pada Bab 2.1 A kita memahami bahwa tanda menunjukkan arah terhadap nol, dan nilai mutlak menunjukkan jarak tanpa arah. Pada Bab 2.1 B kita membuktikan hukum operasi real, termasuk bahwa negatif dikali negatif menghasilkan positif dan mengapa invers perkalian harus mempunyai tanda yang sama dengan bilangan asal. Sekarang kita melatih keterampilan operasional: menggunakan hasil tersebut secara teratur dalam hitungan baru, memilih bentuk yang mudah dievaluasi, dan menafsirkan tanda pada model nyata.

Jika membaca $-3-(-8)$ masih terasa memusingkan, tidak masalah. Kita akan berhenti pada setiap perubahan yang penting. Tujuannya bukan menghitung cepat sebelum tahu alasannya, melainkan tahu persis apa yang kau hitung sehingga kecepatan akan datang bersama latihan.

**Prasyarat:** [Bab 0.1](books/basic-math/ch00-01-numbers.md), [0.2](books/basic-math/ch00-02-arithmetic.md), [0.3](books/basic-math/ch00-03-rational.md), [1.1](books/basic-math/ch01-01-language.md), [1.3 B](books/basic-math/ch01-03b-models.md), [2.1 A](books/basic-math/ch02-01-real.md) dan [2.1 B](books/basic-math/ch02-01b-laws.md).

**Target penguasaan:** dapat menjumlahkan dua/lebih real bertanda sejenis/berlawanan termasuk nol, menggunakan definisi pengurangan sebagai penjumlahan lawan, mengalikan/membagi bilangan bertanda termasuk pecahan dan desimal, membaca prioritas dan pengelompokan bersarang, melakukan substitusi dengan aman pada rumus dan domainnya, serta memodelkan perubahan suhu, saldo dan utang, kekurangan hasil penjualan, pembacaan alat, dan selisih dan laju rata-rata sederhana. Review pangkat dan relasi diterapkan tanpa menganggap teori eksponen sudah lengkap.

#### 1. Empat operasi, empat pertanyaan yang berbeda

*Kredit akademik:* [R2](REFERENCES.md#r2), §3.4–3.6 hlm. 132–152; [R1](REFERENCES.md#r1), Bab 3 §§1–2; hasil dasar pada [Bab 2.1 B](books/basic-math/ch02-01b-laws.md). Etimologi [H16](REFERENCES.md#h16).

| Istilah | Asal kata | Intuisi yang sesuai |
|---|---|---|
| Penjumlahan (addition) | Latin *addere*, menempatkan tambahan | Menggabungkan perubahan atau kuantitas dengan tanda. |
| Pengurangan (subtraction) | Latin *subtrahere*, menarik atau mengambil dari | Menggabungkan dengan lawan dari yang dikurangi. |
| Perkalian (multiplication) | Latin *multiplicare*, memperbanyak | Menyekalakan atau mengalikan faktor; untuk pengali bulat positif bisa dibaca sebagai pengulangan tambah. |
| Pembagian (division) | Latin *dividere*, memisahkan | Membalik perkalian dengan faktor pembagi bukan nol. |
| Evaluasi (evaluation) | Melalui Prancis *évaluation*, menilai | Menentukan nilai suatu ekspresi dengan masukan dan aturan yang telah ditentukan. |

Kata-kata itu membantu mengingat, tetapi tidak menggantikan definisi. Penjumlahan bilangan bertanda tidak selalu memperbesar nilai, pengurangan bilangan negatif tidak selalu memperkecil nilai, perkalian real bukan selalu berulang dalam jumlah bulat, dan hasil bagi tidak berarti bahwa segala bilangan dapat dibagi dengan 0. Misalnya $5+(-7)=-2<5$, $5-(-7)=12>5$, $(1/2)3=1.5$ bukan tiga diulang setengah kali dalam makna hitungan benda, dan $3/0$ tidak memiliki makna sebagai hasil bagi real.

Sebelum menghitung, tanyakan:

1. Apakah setiap operand jelas dan terdefinisi dalam domain semula?
2. Operasi apa yang menghubungkannya? Bedakan tanda sebagai bagian dari operand dari tanda sebagai operasi.
3. Manakah langkah terdalam atau dengan prioritas tertinggi?
4. Apakah hasil akhir perlu diberi satuan dan interpretasi tanda?

Contoh $2-(-3)$. Ada dua operand: 2 dan $-3$. Operasinya kurang. Tanda di dalam kurung mengidentifikasi operand negatif, bukan operasi pengurangan kedua. Kita tahu $a-b=a+(-b)$; di sini $b=-3$ sehingga $-b=3$. Maka jawabannya 5, bukan $-1$.

#### 2. Penjumlahan: mulai di satu titik, bergerak sesuai tanda

*Kredit akademik:* R2 §3.4.2–3.4.8 hlm. 132–135; R1 Bab 3 §2 hlm. 64; definisi nilai mutlak [Bab 2.1 A](books/basic-math/ch02-01-real.md).

Bayangkan garis bilangan dengan arah kanan positif. Untuk menghitung $a+b$, letakkan diri di posisi $a$, kemudian bergerak $b$ satuan ke arah yang ditunjukkan oleh tanda $b$. Jika $b$ positif, bergerak ke kanan; jika negatif, bergerak ke kiri; jika nol, tidak bergerak. Panjang gerak adalah $|b|$. Kita dapat juga mulai dari 0 lalu melakukan dua perjalanan $a$ dan $b$.

Contoh $(-5)+(-3)$: dari 0 ke $-5$ melalui lima langkah kiri, kemudian tiga langkah kiri lagi. Hasil $-8$.

```text
 ←  -8  -7  -6  -5  -4  -3  -2  -1   0  →
     ●  ←────────●  ←─────────────────●
        tahap 2       tahap 1
```

Titik awal, titik di antara tahap dan titik akhir direpresentasikan sebagai koordinat. Gambar ini skematis; perhitungan $-8$ eksak mengikuti sifat operasi, bukan ukuran piksel.

##### Dua bilangan bertanda sama

Jika real $a,b>0$, maka $a+b>0$ dari sifat kepositifan. Besarnya adalah jumlah magnitudo, $|a+b|=a+b=|a|+|b|$. Jika $a,b<0$, tulis $a=-p,b=-q$ dengan $p,q>0$. Kita telah memperoleh hukum lawan dari jumlah pada Bab 1.2:

```math
a+b=(-p)+(-q)=-(p+q).
```

Karena $p+q>0$, hasil negatif dengan besar $p+q$. Jadi ketika kedua operand nonnol bertanda sama, tambahkan nilai mutlak dan pertahankan tanda bersama.

Contoh bertahap:

- $23+17=40$, tanda bersama positif.
- $(-28)+(-19)=-(28+19)=-47$, tanda bersama negatif.
- $-5.75+(-2.8)=-(5.75+2.80)=-8.55$. Tambahkan nol di ujung desimal hanya untuk menyelaraskan nilai tempat. Tidak mengubah nilai.
- $-3/8+(-7/12)=-[3/8+7/12]=-(9/24+14/24)=-23/24$. Sebelum menambah pembilang, samakan penyebut.

Tidak ada aturan yang mengubah dua negatif pada penjumlahan menjadi positif; "minus kali minus positif" berlaku pada operasi kali, bukan tambah.

##### Penjumlahan dengan nol

Untuk semua real $a$, $a+0=0+a=a$. Alasannya sifat identitas, tidak perlu menebak tanda. Nol tidak mempunyai tanda positif atau negatif. Misal $0+(-6.4)=-6.4$, $12+0=12$, $0+0=0$. Ini kasus tersendiri karena rumus "tanda bersama" hanya berlaku untuk pasangan nonnol yang sejenis.

##### Dua bilangan bertanda berlawanan

Jika kedua operand berlainan tanda, bayangkan gerakan dengan arah yang saling membatalkan. Misalnya $(-9)+4$: bergerak sembilan ke kiri, kemudian empat ke kanan; posisi akhir $-5$. Secara aljabar, ambil magnitudo positif $p,q$ dan ekspresi $p+(-q)=p-q$. Bila $p>q$, selisih $p-q$ positif; jika $p=q$, nol; jika $p<q$, negatif. Dalam kasus terakhir,

```math
p-q=-(q-p)
```

dengan $q-p>0$. Jika urutan operand dibalik, komutativitas penjumlahan mempertahankan hasil. Jadi aturan yang benar: kurangi magnitudo yang lebih kecil dari yang lebih besar, lalu beri tanda operand dengan magnitudo terbesar. Jika kedua magnitudo sama, jawabannya nol, bukan memilih tanda salah satu.

Berikut contoh keputusan sebelum menghitung:

| Ekspresi | Magnitudo | Hasil |
|---|---|---|
| $17+(-12)$ | 17 lebih besar, positif | $17-12=5$ |
| $(-48)+31$ | 48 lebih besar, negatif | $-(48-31)=-17$ |
| $9+(-9)$ | sama | 0 |
| $(-0.047)+0.12$ | $0.12>0.047$, positif | $0.073$ |
| $-7/9+5/6$ | bandingkan $14/18$ dan $15/18$ | $1/18$ |

Dalam contoh pecahan, melihat pembilang 7 dan 5 saja akan membawa pada jawaban yang salah: penyebutnya berbeda. Ubah keduanya menjadi bagian dari satu satuan yang sama. $-7/9=-14/18$ dan $5/6=15/18$; positif lebih besar satu per delapan belas. Kita bisa memahami operasi sebagai membatalkan 14 pasangan bagian negatif/positif dan menyisakan satu bagian positif.

#### 3. Lebih dari dua bilangan: pengelompokan cerdas

*Kredit akademik:* R2 §3.4.9–3.4.10 hlm. 136–139 (penjumlahan berantai, pengelompokan dan review), operasi dasar R1 §3.1, serta Bab 2.1 B.

Ada dua cara aman menjumlahkan rangkaian. Cara pertama mengikuti urutan kiri ke kanan; cara kedua menggunakan komutativitas dan asosiativitas untuk mengumpulkan perubahan positif di satu sisi dan perubahan negatif di sisi lain. Hasil harus sama karena kedua hukum berlaku pada tambah. Pilih cara yang memudahkan mental, bukan mengubah urutan tanda pengurangan sembarangan.

Contoh $(-13)+8+(-4)+17$:

```math
\begin{aligned}
((-13)+8)+(-4)+17
&=(-5)+(-4)+17\\
&=-9+17=8.
\end{aligned}
```

Dengan mengelompokkan:

```math
\begin{aligned}
(-13)+8+(-4)+17
&=(8+17)+((-13)+(-4))\\
&=25+(-17)=8.
\end{aligned}
```

Kedua cara benar. Cara kedua mungkin lebih ringan karena kita mengurangi hanya satu kali. Jika penjumlahan memiliki kelompok yang sudah dibuat, boleh mengevaluasi masing-masing sebelum menjumlahkan hasil. Contoh

```math
[(-6)+11]+[(-3)+(-8)]=5+(-11)=-6.
```

Pada pecahan bertanda $(-5/6)+1/4+(-1/3)+7/12$, samakan penyebut 12 sehingga $(-10+3-4+7)/12=-4/12=-1/3$. Pada desimal $-1.075+2.40+(-0.925)$, kelompok dua negatif dahulu: $-(1.075+0.925)=-2$, lalu $-2+2.40=0.40$.

##### Kalkulator sebagai verifikasi

Kalkulator (*calculator*, Latin *calculator*, terkait *calculare*, menghitung) dapat membantu memeriksa hitungan besar. Hasil layar adalah keluaran alat, bukan bukti hukum umum. Perangkat dapat menggunakan tombol ubah tanda yang ditandai $\pm$, atau memungkinkan tanda minus unary di depan angka. Jangan menganggap cara memasukan tanda sama pada semua antarmuka.

Misalnya hitung $-286+139$. Dengan kalkulator yang mempunyai tombol $\pm$:

| Tindakan | Layar yang diharapkan |
|---|---|
| Masukkan 286 | 286 |
| Tombol ubah tanda | -286 |
| Tombol tambah | -286 (atau ekspresi menunggu operand) |
| Masukkan 139 | 139 |
| Tombol sama dengan | -147 |

Cek dengan tangan: magnitudo 286 lebih besar, $286-139=147$, tanda negatif. Untuk kalkulator berbasis ekspresi masukkan $(-286)+139$. Cek terlebih dahulu bahwa tombol minus unary, tombol kurang dan tanda kurung dibaca benar. Jika kalkulator membulatkan desimal, hasil dapat berbeda sedikit dari nilai eksak; pada soal yang meminta pecahan tepat, simpan bentuk pecahan. Jangan menerima angka dari layar jika kontrol sederhana menghasilkan tanda atau jumlah digit yang tidak masuk akal.

#### 4. Pengurangan bukan aturan tabel penjumlahan baru

*Kredit akademik:* R2 §3.5.2–3.5.5 hlm. 139–141; definisi invers dan pembuktian pada Bab 1.2 dan 2.1 B.

Pada garis bilangan, menambah negatif berarti bergerak ke kiri dan mengurangi positif juga berarti bergerak ke kiri. Untuk semua real $a,b$, definisikan

```math
a-b=a+(-b).
```

Dengan definisi ini, $(a-b)+b=a+((-b)+b)=a$, menggunakan asosiativitas dan identitas. Jadi $a-b$ adalah satu-satunya real $c$ yang memenuhi $c+b=a$. Ini adalah karakterisasi pengurangan sebagai pembalikan penjumlahan; bukan sekadar instruksi untuk menghapus dua tanda minus.

Lihat empat kasus, dengan yang dikurangi $b$ dapat positif atau negatif:

| Bentuk | Ubah menjadi penjumlahan | Hasil |
|---|---|---|
| $8-13$ | $8+(-13)$ | $-5$ |
| $(-8)-13$ | $(-8)+(-13)$ | $-21$ |
| $8-(-13)$ | $8+13$ | 21 |
| $(-8)-(-13)$ | $(-8)+13$ | 5 |

Perhatikan: tanda **operand kedua** diubah, operasi kurang diganti tambah. Operand pertama tetap. Jangan mengubah semua tanda sekaligus. $(-8)-(-13)$ bukan $8+13$ karena tidak ada alasan menegasikan operand pertama.

Kasus nol: $a-0=a+0=a$, $0-a=0+(-a)=-a$, $0-(-a)=a$. Kasus sama: $a-a=0$, sedangkan $a-(-a)=2a$. Jika $a=0$, keduanya nol; jika $a$ negatif, $2a$ negatif. Ini membantu membaca tanda tanpa hanya memakai pola karakter.

##### Lebih dari dua pengurangan

Pengurangan tidak asosiatif. Tanpa kurung, operasi tambah/kurang setingkat dibaca dari kiri ke kanan. Untuk $20-9-4$, lakukan $(20-9)-4=11-4=7$. Jika rumusnya $20-(9-4)$, hasilnya $20-5=15$. Tanda kurung mengubah struktur dan dapat mengubah nilai.

Kita boleh menulis $-12-(-7)-4=-12+7+(-4)$. Sekarang seluruh operasi adalah tambah, sehingga pengelompokan cerdas mungkin dilakukan. Hasil $(-12+7)+(-4)=-5+(-4)=-9$. Jika terdapat kurung di kanan pengurangan, hitung **seluruh** nilai kelompok itu atau distribusikan lawan dengan benar.

Contoh:

```math
\begin{aligned}
[9+(-4)]-[2+(-11)]
&=5-(-9)\\
&=5+9=14.
\end{aligned}
```

Contoh lain:

```math
\begin{aligned}
[-7-(-2+5)]-[8-(-1-4)]
&=[-7-3]-[8-(-5)]\\
&=-10-13=-23.
\end{aligned}
```

Jaga kurung sampai nilainya dapat dibaca. Alternatif memindahkan tanda: $a-(b+c)=a-b-c$ dan $a-(b-c)=a-b+c$, karena lawan suatu jumlah merupakan jumlah lawan-lawannya. Tetapi $a-(b-c)$ bukan $a-b-c$.

Pecahan/desimal diperlakukan sama. Contoh $-1.35-(-2.08)= -1.35+2.08=0.73$. Contoh pecahan $\frac{-5}{6}-\left(-\frac38\right)=(-20+9)/24=-11/24$. Dalam keduanya operasi kedua berubah menjadi penjumlahan lawan sebelum kita mengelompokkan nilai tempat atau menyamakan penyebut.

#### 5. Perkalian dan pembagian bertanda

*Kredit akademik:* R2 §3.6.2–3.6.7 hlm. 144–148; R1 Bab 3 §2 hlm. 64 dan 68–69. Bukti formal telah ditulis pada Bab 2.1 B, di sini kita mengubahnya menjadi prosedur hitung.

##### Dari pola ke hukum yang sudah terbukti

Jika jumlah pengulangan merupakan bulat positif, $3(-4)=(-4)+(-4)+(-4)=-12$. Ini membantu memahami positif dikali negatif. Bagaimana negatif dikali negatif? Lihat pola diturunkan dari distribusi. Misal $k$ bulat, $f(k)=k(-3)$ (notasi fungsi sementara: nilai hasil aturan untuk masukan $k$). Dengan $f(k-1)=f(k)+3$, setiap penurunan $k$ sebanyak 1 menaikkan hasil 3.

| $k$ | $k(-3)$ |
|---:|---:|
| 3 | -9 |
| 2 | -6 |
| 1 | -3 |
| 0 | 0 |
| -1 | 3 |
| -2 | 6 |
| -3 | 9 |

Pola ini bukan satu-satunya alasan aturan tanda. Distribusi membuktikan $a(-b)=-(ab)$ dan $(-a)(-b)=ab$ untuk **semua real**, termasuk pecahan/irasional, bukan hanya bilangan dalam tabel. Sifat kepositifan menentukan tanda akhirnya. Kita perlu dua lapis alasan: hukum algebra yang mengubah ekspresi, lalu urutan untuk menyimpulkan positif atau negatif.

Prosedur perkalian dua real:
- Periksa faktor nol lebih dahulu. Jika ada satu faktor nol dan semua faktor terdefinisi, hasil 0.
- Jika keduanya nonnol, kalikan magnitudo.
- Tanda hasil positif jika tanda sejenis, negatif jika berlainan tanda.

Contoh $\left(-\frac{3}{7}\right)\left(-\frac{14}{9}\right)$: dua negatif, hasil positif. Magnitudo $(3\cdot14)/(7\cdot9)$; sederhanakan faktor 14 dan 7, 3 dan 9, memberi $2/3$. Jadi $2/3$. Contoh $(-1.25)(0.4)$: magnitudo $1.25(4/10)=0.5$, tanda negatif, $-0.5$. Faktor desimal eksak karena desimal berhenti merepresentasikan rasional.

Untuk lebih banyak faktor nonnol, kumpulkan faktor negatif berpasangan memakai komutativitas dan asosiativitas. Setiap pasangan memberi tanda positif. Jika jumlah faktor negatif genap, tidak ada sisa tanda negatif, hasil positif; jika ganjil, tersisa satu tanda negatif, hasil negatif. Lebih tepat: yang dihitung adalah **jumlah faktor yang bertanda negatif**, bukan jumlah seluruh faktor. Misal $(-2)(3)(-5)(-1)$ memiliki tiga faktor negatif, hasil $-30$. $(-2)(-5)(3)$ mempunyai dua negatif, hasil 30. Jika terdapat nol, hasil nol, sehingga genap/ganjil tidak menentukan tanda positif atau negatif.

##### Pembagian: cari bilangan yang memulihkan pembilang

Untuk $b\ne0$, $a/b=q$ berarti $bq=a$. Misalnya $(-36)/(-9)$ mencari $q$ sehingga $(-9)q=-36$. Kandidat 4 memenuhi, maka hasil 4 dan unik. Kandidat $-4$ tidak memenuhi karena $(-9)(-4)=36$, tanda salah. Definisi ini merupakan cek yang kuat untuk hasil bagi.

Prosedur membagi real $a$ oleh real $b$: pastikan $b\ne0$, jika $a=0$ hasil 0; jika $a,b$ nonnol, bagi nilai mutlak. Dari bukti invers dan hasil kali, tanda hasil positif jika tanda kedua operand sejenis, negatif jika berbeda tanda. Bila penyebut negatif, boleh memindahkan tanda minus ke depan hasil bagi atau pembilang, bukan menghapusnya:

```math
\frac{-u}{v}=-\frac uv=\frac{u}{-v},
\qquad \frac{-u}{-v}=\frac uv,\quad v\ne0.
```

Alasannya $(-v)^{-1}=-(v^{-1})$ karena $(-v)(-v^{-1})=1$; invers unik. Misal $21/(-7)=-3$, $(-42)/6=-7$, $(-63)/(-9)=7$, $45/9=5$. Empat pola tanda masing-masing dapat diuji dengan perkalian balik.

Tidak boleh menyatakan $0/(-5)=0/0$ karena hanya bentuk pertama terdefinisi. Ingat dua kasus pembagian nol: $a\ne0$ tidak ada calon penyelesaian $0q=a$, $a=0$ punya terlalu banyak kandidat sehingga tidak dapat mendefinisikan satu hasil bagi.

Contoh desimal $(-7.2)/(-0.6)=72/6=12$ setelah mengalikan pembilang dan penyebut dengan 10. Bentuk asli dan hasil baru senilai karena faktor 10 nonnol. Pecahan bertanda $\frac{(-5/8)}{(3/4)}=(-5/8)(4/3)=-5/6$. Periksa pembagi $3/4$ nonnol, kemudian gunakan resiprokal. Untuk $\frac{(-3/5)}{(-9/10)}=(-3/5)(-10/9)=2/3$; dua faktor negatif memberi positif.

Waspadai $-3^2$ dan $(-3)^2$. Aturan umum penulisan: eksponen mendahului tanda unary di luar basis, jadi $-3^2=-(3^2)=-9$. Dalam $(-3)^2$, seluruh bilangan negatif menjadi basis, sehingga $(-3)(-3)=9$. Pangkat ganjil dari basis negatif memberi negatif, pangkat genap memberi positif, untuk eksponen bulat positif. Pembahasan seluruh aturan pangkat, eksponen nol/negatif dan notasi ilmiah ada pada Bab 2.3. Saat melakukan substitusi, beri tanda kurung jika masukannya negatif.

#### 6. Membaca ekspresi campuran: struktur lebih dahulu

*Kredit akademik:* R2 §3.5.6–3.5.7 dan §3.6.8–3.6.11 hlm. 142–152; R2 §2.2 tentang prioritas dari [Bab 1.4](books/basic-math/ch01-04-logic.md); Bab 1.1–1.2. Semua contoh di sini disusun baru.

Satu rumus dapat memuat operasi campuran. Ikuti urutan yang sudah kita ajarkan:

1. Kenali pembilang, penyebut dan kelompok terkecil. Hitung isi kelompok dari dalam keluar; pagar nilai mutlak juga membatasi kelompok.
2. Hitung pangkat sesuai basis.
3. Kali dan bagi dari kiri ke kanan ketika setingkat.
4. Tambah dan kurang dari kiri ke kanan ketika setingkat. Setelah pengurangan diubah menjadi penjumlahan lawan, boleh menggunakan komutativitas/asosiativitas.
5. Jika bentuk akhir merupakan hasil bagi, cek penyebut akhir benar-benar bukan nol.

Contoh campuran operasi:

```math
\begin{aligned}
-4(2-7)+3(9-13)-0(5-11)
&=-4(-5)+3(-4)-0(-6)\\
&=20+(-12)-0\\
&=8.
\end{aligned}
```

Faktor nol hanya menghasilkan nol pada **produk yang terdefinisi**. $0(5-11)$ terdefinisi, jadi nol. Tetapi $0(5/0)$ tidak terdefinisi, sebab salah satu operand tidak memiliki nilai. Identitas $0a=0$ mempunyai syarat $a$ sudah merupakan real.

Contoh pembilang dan penyebut:

```math
\begin{aligned}
\frac{-5(3-8)-2(9-6)}{-(2+5)+3}
&=\frac{-5(-5)-2(3)}{-7+3}\\
&=\frac{25-6}{-4}\\
&=-\frac{19}{4}.
\end{aligned}
```

Kedua kelompok dikerjakan terpisah. Jangan membagi salah satu suku pembilang saja dengan penyebut ketika garis pecahan mencakup seluruh pembilang. Menggunakan distribusi $\frac{A+B}D=\frac AD+\frac BD$ boleh jika $D\ne0$, tetapi kedua suku perlu dibagi. Contoh $-(8-12)=4$ karena dalam kelompok $8-12=-4$, lalu lawannya $4$. Hal yang sama bisa ditulis $(-1)(8-12)$, lalu ekspansi $-8+12=4$.

Ekspresi dengan beberapa tingkat:

```math
\begin{aligned}
-2[(3-8)-(4-11)]
&=-2[(-5)-(-7)]\\
&=-2[2]=-4.
\end{aligned}
```

Dan jika menggunakan lebih dari satu aturan:

```math
\begin{aligned}
-3[-2(2-6)-4(-3+5)]
&=-3[-2(-4)-4(2)]\\
&=-3[8-8]=0.
\end{aligned}
```

Setiap transformasi sama nilai dengan langkah sebelumnya. Cek tanda dengan bertanya apakah sedang menghitung lawan dari suatu jumlah atau mengalikan. Dalam $\frac{4(2+3)-5}{1+(-1)}$, pembilang 15 tetapi penyebut nol; keseluruhan tidak terdefinisi. Jangan menulis 15/0 "sangat besar" atau menghapus penyebutnya.

#### 7. Substitusi: angka negatif tidak boleh terlepas dari tempatnya

*Kredit akademik:* R2 §3.6.8–3.6.11 hlm. 148–152, praktik memasukkan nilai ke rumus; R2 §3.4–3.5 review; [Bab 1.1](books/basic-math/ch01-01-language.md) dan [1.3 B](books/basic-math/ch01-03b-models.md).

Ketika sebuah formula diberikan, kita belum otomatis menggunakannya sebagai hukum dunia fisik. Formula tersebut adalah suatu ekspresi dengan hubungan antarvariabel. Jika persoalan meminta evaluasi untuk nilai masukan, lakukan substitusi, hitung hasil, periksa domain dan satuan. Jika diminta membuktikan formulanya dari teori fisika, itu tugas lain.

Contoh pertama: diberikan rumus $z=(x-u)/s$ untuk $s\ne0$. Cari $z$ jika $x=18,u=24,s=2.5$. Substitusi adekuat: $z=(18-24)/2.5=-6/2.5=-2.4$. Jika $s$ mewakili besar skala yang harus positif, $s=2.5$ memenuhi syarat tambahan model; bila sekadar formula, $s$ juga bisa negatif.

Contoh kedua: $m=(3r-2)/T$, dengan $T\ne0$. Bila $r=-4,T=-2$, maka $m=[3(-4)-2]/(-2)=(-12-2)/(-2)=7$. Letakkan $(-4)$ di tempat seluruh simbol $r$. Tidak cukup mengganti karakter $r$ dengan angka dan membiarkan minus menempel sembarang.

Contoh ketiga: $F=6(p_1-p_2)r^4$ adalah formula numerik yang diberikan. Ambil $p_1=2,p_2=5,r=2$. Selisih $(2-5)=-3$, pangkat $2^4=16$, hasil $6(-3)(16)=-288$. Indeks $p_1,p_2$ mengacu pada dua masukan berbeda yang ditentukan oleh soal. Ini contoh mengevaluasi ekspresi dengan pangkat, **bukan** klaim formula berlaku untuk setiap alat fisik atau fluida.

Contoh keempat: $P=n(n-1)(n-2)$ untuk $n=-3$. Hasil $(-3)(-4)(-5)=-60$. Ketiga faktor negatif, tanda negatif. Jika formula berasal dari hitungan objek dengan syarat $n$ bilangan asli, masukan $-3$ mungkin tidak diizinkan model meski ekspresi aljabarnya memiliki nilai. Pada latihan evaluasi ekspresi ini domainnya real.

Contoh kelima:

```math
Q=\frac{n(n-2)(n-4)}{3n},\qquad n\ne0.
```

Jika $n=-2$, $Q=\frac{(-2)(-4)(-6)}{-6}=8$. Alternatif batalkan faktor $n$ karena nonnol, mendapat $(n-2)(n-4)/3=8$. Bila $n=0$, bentuk asli tidak terdefinisi walaupun bentuk setelah pencoretan memiliki nilai $8/3$. Evaluasi ekspresi asal tetap harus mematuhi domain asal. Aturan ini akan penting dalam ekspresi rasional Bab 4.

#### 8. Aplikasi: bedakan hasil bertanda dan besaran yang ditanya

*Kredit akademik:* R2 §3.4 hlm. 134–135, 138; §3.5 hlm. 140, 144; §3.6 hlm. 148–152. Strategi pemodelan juga dirujuk dari [Bab 1.3 B](books/basic-math/ch01-03b-models.md). Semua skenario adalah contoh matematika hipotetis, bukan laporan harga, perbankan atau kondisi medis sebenarnya.

##### Kenaikan suhu, penurunan suhu, dan selisih suhu

Temperatur (*temperature*, Latin *temperatura*, berkait dengan penyesuaian atau keseimbangan) adalah besaran fisik dengan skala yang ditentukan. Kita memakai derajat Celsius untuk seluruh contoh suhu dalam subbagian ini. Nol adalah acuan skala; nilai negatif pada skala ini tidak berarti temperatur mutlak negatif. Perubahan suhu didefinisikan sebagai $\Delta T=T_{\rm akhir}-T_{\rm awal}$; lambang $\Delta$ (delta, huruf Yunani) digunakan di sini untuk perubahan. Tanda $\Delta T$ memberi arah perubahan, bukan suhu akhir.

Suhu pagi $-9^\circ$C naik $14^\circ$C. Suhu akhir $-9+14=5^\circ$C. "Naik" menunjuk perubahan positif, bukan perintah membuat angka akhir positif secara paksa. Jika hanya naik $4^\circ$C, akhirnya masih $-5^\circ$C.

Suhu tertinggi $12^\circ$C dan terendah $-6^\circ$C. Berapa **besar** perubahan ketika turun dari tinggi ke rendah? Perubahan bertanda $-6-12=-18^\circ$C; besar penurunan $|-18|=18^\circ$C. Jika pertanyaan meminta selisih antara suhu, tinggi kurang rendah juga $12-(-6)=18^\circ$C. Jangan melaporkan penurunan sebagai $-18^\circ$C bila yang diminta magnitudo penurunan; keduanya terkait, maknanya berbeda.

##### Saldo dan utang

**Balance** (saldo) berasal dari keluarga kata Latin *bilanx*, timbangan dua piring. Dalam contoh kita saldo positif adalah dana yang tersedia melampaui nol, saldo negatif adalah kekurangan menurut model. **Deposit** (setoran), dari Latin *deponere*, berkaitan dengan menaruh atau menyimpan. Di sini setoran positif, penarikan negatif. Ini bukan aturan pembukuan debit/kredit universal; sistem akuntansi formal memakai konvensi akun yang lebih luas.

Misalkan saldo awal dalam unit uang sederhana adalah 62.50. Ada setoran 80.00 dan pengeluaran 91.75. Saldo yang diharapkan:

```math
62.50+80.00-91.75=50.75.
```

Sekarang asumsikan sistem pencatatan gagal mencatat setoran 80.00 tetapi berhasil mencatat pengeluaran. Saldo yang ditampilkan $62.50-91.75=-29.25$. Selisih saldo benar dan tampilan adalah $50.75-(-29.25)=80.00$, tepat jumlah setoran yang tidak tercatat. Nilai negatif di tampilan tidak membuktikan uang fisik benar-benar hilang; hasilnya bergantung pada asumsi pencatatan.

Contoh pinjaman: seseorang meminjam 12 unit hari pertama dan 7 unit hari kedua, lalu membayar kembali 8 unit. Jika kita definisikan saldo bersih peminjam terhadap utang sebagai negatif, perubahan bertanda $-12-7+8=-11$. Besar utang 11 unit. Jika kita hanya mencatat jumlah kewajiban positif, rumusnya $12+7-8=11$. Dua cara memberi besar yang sama; jangan mencampur konvensi di tengah perhitungan. "Meminjam uang" dapat meningkatkan uang tunai sekaligus meningkatkan utang. Model sederhana ini hanya memeriksa posisi terhadap kewajiban utang, bukan kondisi finansial keseluruhan.

##### Pendapatan, biaya, laba dan titik impas

**Revenue** (pendapatan), dari Latin *revenire* melalui bentuk Prancis, berkaitan dengan sesuatu yang datang kembali. **Cost** (biaya), dari Latin *constare*, besaran pengeluaran pada konteks ini. **Profit** (laba), terkait Latin *profectus*, kemajuan atau hasil lebih. **Deficit** (kekurangan), Latin *deficit*, tidak mencukupi. Gunakan besaran pendapatan $R$, biaya $C$ (keduanya pada contoh ini tidak negatif), dan laba bertanda $P=R-C$. Jika $P>0$ penerimaan lebih dari biaya, jika $P<0$ kekurangan, jika $P=0$ impas dalam model ini. Impas (*break-even*) berarti tepat menutup biaya. Ini asumsi model yang menyederhanakan biaya dan penerimaan, tidak menghitung pajak, bunga atau komponen lain.

Proyek hipotetis memerlukan penerimaan 24.000 unit agar impas dan hanya menerima 18.500 unit. Selisih bertanda $R-C=18{,}500-24{,}000=-5{,}500$, sehingga **besar kekurangan** 5.500 unit. Koma pada persamaan berarti pemisah ribuan mengikuti notasi yang ditulis; dalam teks Indonesia kita menggunakan titik ribuan. Bedakan pertanyaan "berapa laba bertanda" dengan "berapa kekurangan". Nilai negatif adalah informasi tentang arah terhadap impas, bukan ukuran kekurangan negatif.

##### Pembacaan alat dan kecepatan perubahan

Alat ideal memiliki bacaan acuan 28 unit. Gangguan membuat bacaan turun sebesar 41. Bacaan akhir $28-41=-13$. Itu koordinat pada skala yang diizinkan negatif, bukan jumlah komponen fisik negatif. Jika alat sebenarnya tidak mengizinkan bacaan di bawah nol, model linier sederhana tidak cocok atau bacaan akan terbatasi; soal hipotetis harus menyatakan domain. Kita tidak menganggap semua sensor berperilaku sama.

Sebuah benda berada pada koordinat 11 m pada awal interval dan 3 m pada akhir interval 4 detik kemudian. Perpindahan bersih $3-11=-8$ m. Rata-rata laju perpindahan bertanda $(-8)/4=-2$ m/s. Jika gerak memang lurus tanpa kembali arah, besar kecepatan rata-rata 2 m/s juga merupakan kelajuan rata-rata. Jika lintasan berbelok atau kembali, kelajuan rata-rata dihitung dari total panjang lintasan, tidak otomatis 2 m/s. Kita membedakan antara perubahan posisi, besar perubahan, dan besaran yang dibagi waktu. Lihat model kelajuan Bab 1.3 B. Tidak perlu menetapkan hukum dinamika untuk mengevaluasi pembagian ini.

#### 9. Review eksponen dan prioritas yang relevan

*Kredit akademik:* R2 §3.4.10 hlm. 139, §3.5.7 hlm. 144, §3.6.11 hlm. 152. Bagian ini mempertahankan jenis latihan kumulatif sumber tanpa mengklaim seluruh seksi eksponen sudah selesai.

Kita telah mengenal $x^n$ sebagai perkalian berulang untuk eksponen bulat positif. Sifat $x^m x^n=x^{m+n}$, $(x^m)^n=x^{mn}$ dan $x^m/x^n=x^{m-n}$ (dengan basis nonnol pada pembagian) berasal dari penggabungan atau pencoretan faktor. Untuk eksponen nol pada basis nonnol, $x^0=1$ adalah ekstensi konsisten: $x^r/x^r=1$, sedangkan formula pangkat memberi $x^{r-r}=x^0$. Jangan memperluas pembahasan ini menjadi hukum $0^0=1$ di aljabar elementer; bentuk itu memerlukan konteks khusus.

Contoh review dengan pangkat dan prioritas:

```math
\frac{5^2-3\cdot2^3}{2^2}
=\frac{25-24}{4}=\frac14.
```

Contoh review pangkat, variabel dan domain, dengan $x,y\ne0$:

```math
\begin{aligned}
\frac{18x^5y^3}{6x^2y}
&=3x^{5-2}y^{3-1}=3x^3y^2,\\
\left(\frac{9a^5b^4}{3a^2b}\right)^2
&=(3a^3b^3)^2=9a^6b^6\quad(a,b\ne0),\\
\frac{(x+3y)^4(2x-1)^5}{(x+3y)^2(2x-1)^3}
&=(x+3y)^2(2x-1)^2.
\end{aligned}
```

Untuk baris terakhir, syarat asal $x+3y\ne0$ dan $2x-1\ne0$ tidak hilang akibat pencoretan. Pengelompokan faktor berlaku untuk ekspresi berkurung sebagaimana bilangan. Jika $x^r$ dengan $r$ bukan eksponen bulat yang sudah dipelajari, jangan meminjam aturan tanpa mengecek syarat. Semua teknik pangkat di sini merupakan review dari bagian yang sudah dikenalkan. Bab 2.3 akan menata pangkat dan akar secara lebih sistematis, mencakup seluruh seksi sumber terkait termasuk batas dan bentuk ilmiah.

#### 10. Latihan bertingkat

Pada tiap kelompok, kerjakan kertas dahulu. Jika diminta nilai eksak, jangan mengganti pecahan dengan pembulatan. Variasi banyak agar kemampuanmu tidak hanya bergantung pada satu pola angka.

##### A. Penjumlahan bertanda

1. $19+26$; $(-17)+(-24)$; $0+(-13)$.
2. $(-31)+12$; $27+(-11)$; $-15+15$.
3. $(-24)+(-16)+5$; $14+(-9)+(-3)+7$.
4. $-357+524$; $680+(-935)$.
5. $-3056+(-78)$; $1817+(-948)$.
6. $-3.75+(-2.6)$; $2.125+(-3.8)$.
7. $-0.083+(-1.067)$; $-17.42+9.67$.
8. $-4/5+(-7/10)$; $5/12+(-3/8)$.
9. $-8/15+11/20$; $-13/9+13/9$.
10. $0+0.462$; $-9.25+0$.
11. $[(-7)+(-5)]+[(-4)+(-9)]$.
12. $[12+(-19)]+[8+(-3)]$.
13. $7+[(-14)+5]$; $[4+(-11)]+(-7)$.
14. Gunakan dua cara (kiri-ke-kanan dan pengelompokan): $-11+8+(-19)+23$.
15. Jelaskan mengapa $-7+(-5)$ tidak sama dengan 12.
16. Gambar gerakan pada garis untuk $-4+9$ dan $7+(-12)$.
17. Dengan kalkulator atau hitungan manual cek $-783+246$; tulis cara memasukkan operand negatif dengan benar.

##### B. Pengurangan bertanda

18. $21-34$; $-10-16$.
19. $13-(-19)$; $-12-(-17)$.
20. $0-(-25)$; $0-14$; $-8-0$.
21. $12-[-(-12)]$; $-9-(-9)$.
22. $182-296$; $-617-(-95)$.
23. $-8.015-2.31$; $-0.085-(-0.234)-0.079$.
24. $-7/12-5/18$; $-5/8-(-7/12)$.
25. $-11+8-24$; $17-9-(-4)$.
26. $-54-(-87)-(-13)$.
27. $[8+(-13)]-[6+(-9)]$.
28. $(12-7)-(4-11)$; $(5-13)-(2-10)$.
29. $(-5+8)-(3-10)$; $(-11+2)-(7-15)$.
30. $[-9+(-4+7)]-[6-(-2-3)]$.
31. $[3-(-4+9)]-[2-(4-10)]$.
32. Bedakan $18-7-3$ dari $18-(7-3)$, lalu ubah bentuk pertama menjadi hanya penjumlahan bertanda.
33. Buktikan $a-(b-c)=a-b+c$ menggunakan definisi pengurangan.
34. Buktikan $a-b=0$ jika dan hanya jika $a=b$.

##### C. Perkalian dan pembagian

35. $7(8)$; $(-6)(-9)$; $11(-3)$; $(-4)12$.
36. $(-1)(-13)(2)$; $(-2)(-3)(-7)$; $(-5)(0)(-8)$.
37. $(-2)(3)(-5)(-4)$; $6(-1)(-2)(5)$.
38. $(-2.4)(-0.5)$ dan $1.25(-0.8)$.
39. $(-7/12)(18/7)$ dan $(-5/9)(-27/10)$.
40. $72/8$; $-63/7$; $48/(-6)$; $(-81)/(-9)$.
41. $0/(-7)$, $-7/0$, $0/0$ (tentukan terdefinisi atau tidak).
42. $(-9.6)/(-1.2)$ dan $2.7/(-0.3)$.
43. $\frac{(-7/10)}{(14/15)}$ dan $\frac{(-3/8)}{(-9/16)}$.
44. Tunjukkan melalui perkalian balik bahwa $-84/(-12)=7$.
45. Hitung $-4^2$, $(-4)^2$, $(-2)^5$ dan $-(-3)^2$.
46. Jika $a,b\ne0$ dan $ab<0$, apa hubungan tanda keduanya? Jelaskan menggunakan bukti aturan tanda.

##### D. Ekspresi campuran dan substitusi

47. $5(2-8)$; $-7(1-5)$; $-1(9+4)$.
48. $-4(3-5)+2(-8+3)$.
49. $-6(2-9)+3(5-8)+0(-7)$.
50. $-\{(6-13)+(-5-4)\}$.
51. $-3[(-2+7)-(1-6)]$.
52. $-2[-3(1-6)-4(2+1)]$.
53. $\frac{4(8-3)-3(-2)}{-5-2}$.
54. $\frac{-2(7-3)+(-4)(-3)}{-2(2+1)+4}$.
55. $\frac{-3(2+4)+18}{-2}$; $\frac{7-2(4)}{3-3}$.
56. Sederhanakan $\frac{2^4-3^2}{7}$; $|-2^2+3^2-4^2|$.
57. Untuk $P=R-C$, cari $P$ jika $R=3750,C=4200$.
58. Untuk $z=(x-u)/s$, cari $z$ bila $x=64,u=78,s=2.8$, dan jika $s=0$.
59. Untuk $m=(2r+3)/T$, cari $m$ jika $r=-6,T=3$; kemudian jika $T=-3$.
60. Untuk formula $F=4(p_1-p_2)r^4$ yang diberikan, evaluasi $p_1=7,p_2=9,r=3$.
61. Untuk $P=n(n-1)(n-2)$, ambil $n=-2$; lalu evaluasi $Q=n(n-1)(n-2)(n-3)$ dengan nilai $n$ yang sama.
62. Untuk $S=\frac{n(n-2)(n-4)}{2n}$, evaluasi dengan $n=-3$. Apakah dapat dievaluasi untuk $n=0$ pada formula asli?

##### E. Penerapan dan evaluasi review

63. Pagi $-11^\circ$C, siang naik $8^\circ$C, sore turun 6 derajat. Tentukan suhu siang dan sore, serta perubahan total bertanda.
64. Suhu tinggi $18^\circ$C dan rendah $-9^\circ$C. Berapa perubahan bertanda dari tinggi ke rendah dan besar penurunan?
65. Saldo awal 47.25 unit, setoran 90.00, pengeluaran 78.50. Tentukan saldo benar dan tampilan jika setoran tak tercatat.
66. Utang awal 14 unit, pinjaman tambahan 9, pembayaran 6. Nyatakan saldo relatif terhadap utang dengan tanda dan besar utang.
67. Proyek hipotetis perlu penjualan 29.500 unit untuk impas; penjualan aktual 22.750. Tentukan selisih bertanda dan besar kekurangan.
68. Alat menunjukkan 31 saat normal. Pembacaan turun 44 unit. Apa hasil akhir dalam model skala bertanda?
69. Koordinat bergerak dari 12 m ke $-3$ m dalam 5 detik. Hitung perpindahan dan rata-rata laju perpindahan bertanda. Apa tambahan informasi yang dibutuhkan untuk total panjang lintasan?
70. Hitung $\frac{6^2-4\cdot2^3}{2^2}$ dan $|1|+|{-4}|^2+|{-2}|^2$.
71. Sederhanakan $\frac{21a^6b^3c^5}{7b^2c^3}$ dengan $b,c\ne0$.
72. Sederhanakan $\left(\frac{10a^7b^4}{5a^3b}\right)^3$ dengan $a,b\ne0$.
73. Sederhanakan $\frac{(3x+1)^6(x-y)^5}{(3x+1)^2(x-y)^3}$; tulis domain awal.
74. Sederhanakan $\frac{(2x^2 y^3)^2(3x^4y^2)^0}{4x^3y^2}$ dengan $x,y\ne0$, serta $(x^n y^{2t})^3$ untuk $n,t$ bulat nonnegatif dan basis nonnol.
75. Kembangkan $5x(2y-7)$ dan daftar asli positif dengan $-2<x\le4$. Bandingkan $-8,-5$; tentukan $-7+(-4)$ serta $-3-(-9)$.
76. Hitung $-1538.75+(-6281.125)$, dan cek dengan kalkulator; hitung juga $\frac{3(6^2-2\cdot2^3)}{2^2}$.
77. Hitung $\left|-\left(3^2+2^2-4^2\right)\right|$ dan evaluasi formula soal 60 pada $p_1=8,p_2=5,r=2$.

#### 11. Pembahasan latihan

1. $45,-41,-13$. Dua tanda pertama sejenis pada masing-masing penjumlahan; nol identitas.
2. $-19,16,0$. Pada lawan bermagnitudo sama keduanya saling membatalkan.
3. $-40+5=-35$; $14-9-3+7=(14+7)-(9+3)=9$.
4. $524-357=167$; $680-935=-255$.
5. $-(3056+78)=-3134$; $1817-948=869$.
6. $-(3.75+2.60)=-6.35$; $-(3.800-2.125)=-1.675$.
7. $-(0.083+1.067)=-1.150=-1.15$; $17.42>9.67$, jadi $-(17.42-9.67)=-7.75$.
8. $(-8-7)/10=-15/10=-3/2$; $(10-9)/24=1/24$.
9. $(-32+33)/60=1/60$; kedua lawan, 0.
10. $0.462$ dan $-9.25$.
11. $-12+(-13)=-25$.
12. $-7+5=-2$.
13. $7+(-9)=-2$; $-7+(-7)=-14$.
14. Kiri-ke-kanan: $-3-19+23=-22+23=1$. Pengelompokan: $(8+23)-(11+19)=31-30=1$.
15. Kedua operand negatif, jumlah magnitudo $7+5=12$, tanda hasil negatif, jadi $-12$, bukan positif.
16. Mulai di $-4$ lalu maju sembilan kanan sampai 5; mulai di 7 lalu bergerak dua belas kiri ke $-5$. Panjang gerak dari nilai mutlak operand kedua.
17. $-(783-246)=-537$. Masukkan 783 lalu tombol ubah tanda $\pm$, tambah 246; atau ekspresi $(-783)+246$.
18. $21+(-34)=-13$; $-10+(-16)=-26$.
19. $13+19=32$; $-12+17=5$.
20. $25,-14,-8$.
21. $-(-12)=12$ maka $12-12=0$; $-9+9=0$.
22. $182+(-296)=-114$; $-617+95=-522$.
23. $-(8.015+2.310)=-10.325$; $-0.085+0.234-0.079=0.070=0.07$.
24. $(-21-10)/36=-31/36$; $(-15+14)/24=-1/24$.
25. $-3-24=-27$; $17-9+4=12$.
26. $-54+87+13=46$.
27. $-5-(-3)=-5+3=-2$.
28. $5-(-7)=12$; $-8-(-8)=0$.
29. $3-(-7)=10$; $-9-(-8)=-1$.
30. $[-9+3]-[6-(-5)]=-6-11=-17$.
31. $[3-5]-[2-(-6)]=-2-8=-10$.
32. Pertama $(18-7)-3=8$; kedua $18-4=14$. Bentuk pertama $18+(-7)+(-3)$.
33. $a-(b-c)=a+[-(b+(-c))]=a+(-b)+[-(-c)]=a-b+c$, karena invers aditif unik dan hukum lawan jumlah.
34. Jika $a-b=0$, tambahkan $b$ dua sisi sehingga $a=b$. Jika $a=b$, $a-b=a-a=0$.
35. $56,54,-33,-48$.
36. $26,-42,0$. Dua negatif pada pertama, tiga pada kedua, faktor nol pada ketiga.
37. $-120$ karena tiga faktor negatif; $60$ karena dua negatif.
38. $1.2$ dan $-1$.
39. $-(7\cdot18)/(12\cdot7)=-3/2$; $(5\cdot27)/(9\cdot10)=3/2$.
40. $9,-9,-8,9$.
41. $0$ terdefinisi; $-7/0$ tidak punya calon hasil bagi; $0/0$ tidak mempunyai calon tunggal.
42. $96/12=8$, positif; $-(27/3)=-9$.
43. $(-7/10)(15/14)=-3/4$; $(-3/8)(-16/9)=2/3$. Pembagi kedua ekspresi nonnol.
44. $(-12)\cdot7=-84$, sesuai definisi hasil bagi, sehingga benar.
45. $-(4^2)=-16$; $(-4)(-4)=16$; lima faktor $-2$ memberi $-32$; pangkat $(-3)^2=9$ lalu minus luar memberi $-9$.
46. Berlainan tanda; keduanya nonnol dan tanda sejenis akan menghasilkan positif. Sebaliknya berlainan tanda memberi negatif.
47. $5(-6)=-30$; $-7(-4)=28$; $-1(13)=-13$.
48. $-4(-2)+2(-5)=8-10=-2$.
49. $-6(-7)+3(-3)+0(-7)=42-9=33$.
50. $-\{(-7)+(-9)\}=-(-16)=16$.
51. $-3[5-(-5)]=-3(10)=-30$.
52. $-2[-3(-5)-4(3)]=-2[15-12]=-6$.
53. Pembilang $4(5)-3(-2)=20+6=26$, penyebut $-7$, hasil $-26/7$.
54. Pembilang $-2(4)+12=4$, penyebut $-6+4=-2$, hasil $-2$.
55. Pembilang pertama $-18+18=0$, penyebut $-2$, hasil 0. Kedua penyebut nol, tidak terdefinisi meskipun pembilang $-1$.
56. $(16-9)/7=1$. $|-(4)+9-16|=|-11|=11$.
57. $3750-4200=-450$, laba bertanda negatif.
58. $(64-78)/2.8=-14/2.8=-5$. Untuk $s=0$, rumus asli tidak terdefinisi.
59. Pembilang $2(-6)+3=-9$. Jika $T=3$, hasil $-3$; jika $T=-3$, hasil 3.
60. $4(7-9)3^4=4(-2)(81)=-648$. Ini evaluasi formula yang diberi, bukan bukti rumus fisika.
61. $(-2)(-3)(-4)=-24$; $(-2)(-3)(-4)(-5)=120$.
62. $[(-3)(-5)(-7)]/(-6)=(-105)/(-6)=35/2$. Jika $n=0$, penyebut nol pada formula asli. Sederhanakan hanya untuk $n\ne0$.
63. Siang $-11+8=-3^\circ$C; sore $-3-6=-9^\circ$C; total perubahan $-9-(-11)=+2^\circ$C. Naik kecil dari pagi walaupun sore turun dari siang.
64. Perubahan $-9-18=-27^\circ$C, besar penurunan 27 derajat Celsius.
65. Benar $47.25+90-78.50=58.75$. Tanpa catatan setoran $47.25-78.50=-31.25$. Selisih 90 sesuai asumsi.
66. Saldo utang bertanda $-14-9+6=-17$. Besar utang 17 unit.
67. $22{,}750-29{,}500=-6{,}750$; kekurangan 6.750 unit.
68. $31-44=-13$. Interpretasi hanya untuk skala yang mengizinkan nilai negatif.
69. Perpindahan $-3-12=-15$ m; laju bertanda rata-rata $-15/5=-3$ m/s. Lintasan aktual atau informasi gerak tanpa balik arah diperlukan untuk panjang lintasan total.
70. $(36-32)/4=1$; $1+16+4=21$.
71. $3a^6bc^2$, syarat $b,c\ne0$ tetap.
72. $(2a^4b^3)^3=8a^{12}b^9$, dengan $a,b\ne0$.
73. $(3x+1)^4(x-y)^2$, syarat $3x+1\ne0$ dan $x-y\ne0$ dari penyebut asal.
74. $(2x^2y^3)^2=4x^4y^6$ dan $(3x^4y^2)^0=1$ karena basis nonnol; bagi $4x^3y^2$ memberi $xy^4$. Kedua $(x^ny^{2t})^3=x^{3n}y^{6t}$.
75. $10xy-35x$. Asli positif: 1,2,3,4. $-8<-5$; $-7+(-4)=-11$; $-3-(-9)=6$.
76. $-(1538.750+6281.125)=-7819.875$, keduanya negatif. Kedua $3(36-16)/4=60/4=15$.
77. $|- (9+4-16)|=|3|=3$. Formula bersyarat $4(8-5)2^4=4\cdot3\cdot16=192$.

#### 12. Evaluasi penguasaan tanpa kunci

1. Berikan aturan penjumlahan tanda sejenis, berbeda dan nol, serta alasan aljabar untuk masing-masing.
2. Hitung $[-10+(-4)]+[12+(-3)]$ dengan dua cara yang sah.
3. Hitung $-0.035+2.01-(-0.025)$.
4. Hitung $\frac{-7}{9}+\frac{2}{3}-\left(-\frac{1}{6}\right)$ dengan tepat.
5. Gambar perpindahan garis untuk $-6-(-11)$. Jelaskan makna pengurangan dengan invers.
6. Sederhanakan $[-7+(2-5)]-[6-(-1-4)]$.
7. Buktikan $0-a=-a$ dan $a-(b+c)=a-b-c$, tanpa memakai contoh tunggal.
8. Hitung $(-1.2)(-0.75)(-5)$ dan $\frac{(-4/7)}{(-12/21)}$.
9. Hitung $\frac{-38}{-2}$, $\frac{38}{-2}$, $\frac0{-2}$, $\frac{-2}{0}$, jelaskan kasus terakhir.
10. Buktikan tanda hasil bagi dari tanda produk dan syarat pembagi nonnol.
11. Hitung $\frac{-4(2-8)+3(1-7)}{-(3+1)+7}$, sebutkan penyebutnya.
12. Hitung $-3[-2(1-7)-5(-2+4)]$.
13. Temukan selisih antara $(-5)^3$ dan $-5^2$ serta jelaskan basis masing-masing.
14. Diberikan $A=(3s+2)/t$, evaluasi $s=-4,t=-2$; sebut domain dan makna hasil bila formula hanyalah ekspresi.
15. Diberikan $F=3(p_1-p_2)r^4$ dengan $p_1=4,p_2=6,r=2$; substitusikan, lalu jelaskan mengapa tidak otomatis menjadi pembuktian model fisik.
16. Pada pukul 06.00 suhu $-8^\circ$C. Naik 15 derajat dan turun 4 derajat. Tentukan hasil akhir dan besar perubahan total.
17. Dalam model saldo, mulai 25, tambah 60, kurangi 57. Berapa saldo benar dan saldo bila setoran tidak tercatat?
18. Untuk proyek impas dengan biaya 18.000 unit dan pendapatan 16.800, nyatakan laba bertanda dan besar kekurangan.
19. Sederhanakan $\frac{(u+v)^5(u-v)^3}{(u+v)^2(u-v)}$; domain harus tetap dicantumkan.
20. Jelaskan mengapa evaluasi pecahan yang setelah dicoret tidak memperlihatkan penyebut lagi tetap bisa melarang nilai masukan tertentu. Buat contoh sendiri.

Target 32 dari 40 poin (2 per soal). Kegagalan pada tanda, domain pembagian atau penafsiran perubahan bertanda wajib diperbaiki meskipun total skor tinggi. Jika hanya salah hitung tetapi konsep benar, kerjakan latihan dengan angka baru untuk memperbaiki akurasi. Jika arah operasi salah, ulangi gambar garis dan definisi sampai mampu menjelaskannya dari prinsip.

#### 13. Ringkasan dan jejak sumber

Bab 2.1 kini membangun real, garis dan urutan, tanda, nilai mutlak, aksioma operasi serta sistem dua elemen, kemudian menuntun keterampilan penjumlahan/pengurangan/perkalian/pembagian, substitusi dan penerapan. Kita tidak sekadar memakai kaidah tanda: kita membuktikannya di bagian 2.1 B, memilih prosedur yang sah di 2.1 C, dan menghubungkannya dengan arah serta domain dari bagian A. Review pangkat mempertahankan jenis latihan kumulatif Ellis. Bab 2.2 selanjutnya mengembangkan pertidaksamaan satu variabel, bukti aturan urutan dan penggambaran solusi. Bab 2.3 menata eksponen lebih lengkap. Materi radikal pada R1 Bab 3 §2 tetap belum ditutup sampai 3.3–3.4.

- [R2](REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, edisi koleksi revisi 2009/PDF 2010. §3.4 hlm. 132–139 (hingga sebelum §3.5), §3.5 hlm. 139–144 (hingga sebelum §3.6), §3.6 hlm. 144–152. Kredit metode menggunakan nilai mutlak, angka bertanda, kalkulator, garis bilangan, pengelompokan, substitusi, aplikasi dan review kumulatif. Semua latihan bab ini baru.
- [R1](REFERENCES.md#r1), Lang, *Basic Mathematics*, 1971, Bab 3 §§1–2 hlm. 61–70. Kredit hukum real dan sifat kepositifan yang telah diajarkan pada 2.1 A–B dan digunakan di sini. Sisa pembahasan akar tetap dipetakan.
- [H16](REFERENCES.md#h16), kosakata operasi, evaluasi, kalkulator dan konteks penerapan.

### Bab 2.2 A — Pertidaksamaan linear dan grafik himpunan solusi

#### 1. Dari satu jawaban menuju sekumpulan jawaban

Bayangkan sebuah rak memiliki kapasitas beban 18 kilogram. Kotak kosong di rak beratnya 3 kilogram. Kita ingin menambahkan barang dengan berat $x$ kilogram. Apakah pertanyaan kita harus berbunyi "berapa berat barang supaya beban tepat 18 kilogram"? Tidak. Kita ingin mengetahui **semua berat yang diperbolehkan**, selama total tidak melampaui kapasitas rak.

Dengan menganggap kapasitas dan berat kotak diketahui tepat, modelnya adalah

```math
3+x\le 18,\qquad x\ge 0.
```

Persyaratan kedua berasal dari arti $x$, bukan dari proses manipulasi aljabar. Barang dengan massa negatif tidak tersedia dalam model ini. Setelah mengurangi 3 pada kedua ruas hubungan pertama, kita mendapat $x\le 15$. Kedua persyaratan bersama memberikan $0\le x\le15$.

Jika seseorang menjawab $x=10$, ia memberikan satu contoh yang memenuhi syarat. Jika ia menjawab $x=15$, ia memberikan nilai terbesar yang memenuhi syarat. Jika ia menjawab $0\le x\le15$, ia memberikan seluruh himpunan solusi. Ketiga jawaban menjelaskan hal berbeda. Kasus ini memperlihatkan mengapa kita perlu belajar relasi selain kesamaan.

**Status epistemologis.** Beban rak dan massa kotak adalah asumsi model hipotetis, bukan hasil pemeriksaan teknik. Hukum aljabar yang akan dipakai adalah teorema berdasarkan sifat bilangan real. Kesimpulan matematis tersebut tidak otomatis merupakan rekomendasi keselamatan rak nyata: kita belum menguji distribusi beban atau toleransi bahan.

Tujuan kita:

- membaca empat simbol pembanding, membedakannya dari tanda "tidak sama", dan menerjemahkan pembatasan verbal menjadi proposisi;
- menurunkan aturan pertidaksamaan dari penjumlahan dan perkalian bilangan positif, bukan menghafal pembalikan tanda;
- menyelesaikan pertidaksamaan linear tunggal termasuk koefisien pecahan, desimal, bilangan negatif, kurung bersarang, dan peubah di kedua ruas;
- menggambar himpunan solusi persamaan maupun pertidaksamaan pada garis, termasuk kondisi majemuk;
- menyelesaikan syarat dengan batas tak tercapai, domain diskret, dan kasus parameter nol;
- membedakan satu contoh, pembuktian seluruh himpunan solusi, dan grafik yang merepresentasikannya.

Prasyarat: [1.3 A](books/basic-math/ch01-03-equations.md), [1.4](books/basic-math/ch01-04-logic.md), [2.1 A](books/basic-math/ch02-01-real.md), [2.1 B](books/basic-math/ch02-01b-laws.md) dan [2.1 C](books/basic-math/ch02-01c-signed.md). Jika belum dapat menjelaskan mengapa produk dua negatif positif, baca kembali 2.1 B sebelum melanjutkan.

Kredit akademik: [R1, Lang, Bab 3 §4, hlm. 75–82](REFERENCES.md#r1), khususnya definisi dan derivasi hukum urutan, representasi interval dan latihan; [R2, Ellis–Burzynski, §5.7, hlm. 313–321](REFERENCES.md#r2), relasi, aljabar, pertidaksamaan majemuk, aplikasi dan review; §7.2, hlm. 412–419, grafik persamaan dan pertidaksamaan satu variabel termasuk dasar dimensi. [Bagian B](books/basic-math/ch02-02b-order-proofs.md) menuntaskan pembuktian perkalian pasangan batas, invers, pangkat, perbandingan pecahan dan pertidaksamaan rasional/kuadrat dari R1. Seluruh contoh dan soal di bawah ditulis baru.

#### 2. Bahasa urutan dan kartu istilah

Sebuah relasi menghubungkan objek berdasarkan syarat tertentu. Pada bilangan real, kita dapat memutuskan secara tepat apakah suatu bilangan lebih kecil, sama, atau lebih besar daripada bilangan lain. Kita tidak pandang besar digitnya saja: $-11$ lebih kecil daripada $-2$, walaupun $11$ lebih besar daripada $2$.

| Simbol | Cara membaca | Contoh benar | Contoh salah |
|---|---|---|---|
| $a<b$ | $a$ kurang dari $b$ | $-7<-1$ | $4<4$ |
| $a>b$ | $a$ lebih dari $b$ | $0>-3$ | $-4>2$ |
| $a\le b$ | $a$ kurang dari atau sama dengan $b$ | $4\le4$ | $5\le4$ |
| $a\ge b$ | $a$ lebih dari atau sama dengan $b$ | $2\ge-3$ | $0\ge1$ |
| $a\ne b$ | $a$ tidak sama dengan $b$ | $4\ne0$ | $4\ne4$ |

Dua tanda pertama disebut pertidaksamaan ketat: kesamaan tidak diizinkan. Dua berikutnya mengizinkan kesamaan. Tanda $\ne$ menyatakan ketidaksamaan tanpa menentukan arah. Dalam bab aljabar ini, istilah pertidaksamaan linear merujuk empat tanda berurutan pertama, bukan sekadar $\ne$; ini konvensi pembahasan, bukan penyangkalan bahwa $\ne$ termasuk relasi ketidaksamaan dalam arti umum.

Definisi: $a>b$ jika dan hanya jika $a-b>0$. Dengan kata lain $a<b$ jika dan hanya jika $b-a>0$. Kita mendefinisikan $a\le b$ sebagai pernyataan "$a<b$ atau $a=b$". Pada garis bilangan yang arahnya bertambah ke kanan, $a<b$ berarti titik $a$ berada di kiri titik $b$. Hubungan $a<b$ dan $b>a$ bukan dua fakta berbeda. Mengganti posisi ruas tanpa mengganti arah simbol akan mengubah pernyataannya.

Kartu istilah berikut melanjutkan H4, H12 dan H14; sejarah kata membantu ingatan, tetapi bukan pembuktian teorema.

| Jargon | Asal leksikal | Arti formal dan batas |
|---|---|---|
| *Inequality*, pertidaksamaan | Latin *inaequalitas*, dari *in-* (tidak) dan *aequalis* (setara). | Di sini proposisi dengan salah satu relasi $<,>,\le,\ge$. $x+2$ bukan proposisi; tidak mempunyai dua ruas yang dibandingkan. |
| *Order*, urutan | Latin *ordo*, susunan atau golongan. | Relasi yang mengatur posisi bilangan satu terhadap lainnya. Urutan bilangan bukan urutan langkah pengerjaan operasi. |
| *Strict*, ketat | Latin *strictus*, dari *stringere*, mengikat dengan erat. | $x<4$ melarang $4$; $x\le4$ mengizinkannya. |
| *Non-strict*, tak ketat | Awalan *non-* dari Latin *non* (tidak), menegasi sifat sebelumnya. | $a\le b$ atau $a\ge b$, mencakup kemungkinan kesamaan; bukan kebalikan logis dari satu tanda ketat tertentu tanpa memeriksa arahnya. |
| *Linear* | Latin *linearis*, terkait *linea*, garis (H10). | Di sini dua ekspresi masing-masing dapat ditulis $ax+b$ pada seluruh domain real, termasuk kasus konstanta. $1/x$ tidak linear; sekadar menyembunyikan penyebut tidak membuatnya linear. |
| *Compound*, majemuk | Latin *componere*, menempatkan bersama. | Gabungan proposisi; rantai $a<x\le b$ adalah dua syarat dengan "dan". Tidak sama dengan "atau". |
| *Bound*, batas | Latin Abad Pertengahan *bodina*, batas wilayah, lewat bahasa Prancis lama. | Batas atas $M$ dari $S$ berarti semua $s\in S$ memenuhi $s\le M$. $M$ belum tentu anggota $S$. |
| *Endpoint*, titik ujung | Gabungan *end* (Inggris Kuno *ende*) dan *point* (terkait Latin *punctum*, titik). | Bilangan yang membatasi interval tertentu; ujung dapat termasuk atau tidak. $+\infty$ bukan titik ujung real. |
| *Axis*, sumbu | Latin *axis*, poros atau gandar. | Garis acuan koordinat. Pada garis bilangan posisi $0$ adalah titik asal, bukan seluruh sumbu. |
| *Dimension*, dimensi | Latin *dimensio*, dari *dimetiri*, mengukur. | Untuk ruang koordinat biasa, jumlah komponen bebas yang diperlukan untuk menentukan posisi titik ruang tersebut. Himpunan solusi tertentu dapat memiliki dimensi intrinsik lebih rendah. |

Kredit istilah: [H17](REFERENCES.md#h17) untuk inequality, order, strict, compound, bound, axis, dimension, non-, end dan point; [H10](REFERENCES.md#h10) linear; [H5](REFERENCES.md#h5) sejarah notasi geometri; [H14](REFERENCES.md#h14) interval, transitive dan infinity. R1 hlm. 75 dan R2 hlm. 313–315 untuk arti matematis.

##### 2.1 Linear dalam satu variabel

Definisi yang kita gunakan: pertidaksamaan linear satu variabel mempunyai bentuk $ax+b\mathrel{\square}cx+d$, dengan $a,b,c,d$ konstanta real, dan $\square$ salah satu dari empat simbol urutan. Ekspresi boleh ditulis dengan kurung, tanda negatif, atau pembagian oleh konstanta nonnol selama ekuivalen dengan ekspresi linear.

Contohnya $-2(3x+1)>7-x$ dan $(4t-3)/5\le t+2$. Noncontoh: $x^2<9$ (kuadrat), $x<2y+1$ (dua peubah), $x\ne2$ (relasi tidak sama, bukan bentuk yang sedang kita klasifikasikan) dan $3/(x-1)>0$ (rasional, domain berlubang).

Kita sebut $S=\{x\in D:P(x)\}$ himpunan solusi dari proposisi $P(x)$ pada domain $D$. Tidak semua soal memberi domain secara eksplisit; untuk latihan aljabar linear, asumsi standar kita ialah $D=\mathbb R$. Persamaan linear dengan koefisien bersih nonnol hanya mempunyai satu solusi real; pertidaksamaan linear dengan koefisien bersih nonnol memiliki satu sinar real, jadi tak hingga banyak solusi. Kasus degenerat (koefisien peubah habis setelah penyederhanaan) dapat memiliki semua real atau tidak ada solusi.

Pertanyaan diagnostik: apakah bilangan $0$ memenuhi $-3x+1\ge1$? Ya, substitusi memberi $1\ge1$. Apakah ia memenuhi $-3x+1>1$? Tidak. Satu perubahan kecil pada simbol mengubah keanggotaan titik batas. Bila domain hanya bilangan bulat dalam suatu rentang terbatas, himpunan solusi dapat juga berhingga; pernyataan "tak hingga atau kosong" tadi berlaku untuk satu pertidaksamaan linear pada seluruh real, bukan sembarang domain atau majemuk.

#### 3. Mengapa hukum pertidaksamaan bekerja

Kita telah memakai dua sifat dasar kepositifan pada real di Bab 2.1: jumlah dua bilangan positif positif, dan hasil kali dua bilangan positif positif. Keduanya dipadukan dengan sifat field, trikotomi tanda dan hasil aturan negatif. Di sini kita memperlakukan struktur bilangan real berurutan sebagai dasar dan menurunkan aturan berikut. Kita tidak menarik hukum universal dari gambar beberapa titik.

##### 3.1 Transitif dan penambahan

Andaikan $a<b$ dan $b<c$. Dari definisi $b-a>0$ dan $c-b>0$. Jumlah keduanya positif:

```math
(b-a)+(c-b)=c-a>0.
```

Jadi $a<c$. Ini membuktikan sifat transitif (*transitive*, asal leksikal sudah dibahas H14); demikian juga versi tak ketat, karena jika salah satu selisih nol, jumlah dua selisih tak negatif masih tak negatif.

Untuk bilangan real sembarang $t$, perhatikan perbedaan dua posisi setelah ditambah $t$:

```math
(b+t)-(a+t)=b-a.
```

Selisih tidak berubah. Jadi $a<b$ jika dan hanya jika $a+t<b+t$. Mengambil $t=-u$ membuktikan aturan pengurangan untuk sembarang $u$.

Dua langkah sekaligus benar: jika $a\le b$, $c\le d$, maka $a+c\le b+d$. Penjelasannya $(b+d)-(a+c)=(b-a)+(d-c)\ge0$. Jika sedikitnya satu relasi asal ketat, jumlah selisih positif sehingga relasi hasil juga ketat. Noncontoh untuk pengurangan per pasangan: dari $1<3$ dan $2<10$, kita **tidak** dapat menyimpulkan $1-2<3-10$; faktanya $-1>-7$. Kalau hendak memperoleh batas selisih, gunakan $a\le b$ dan $c\le d$ untuk mendapatkan $a-d\le b-c$. Sebab $c\le d$ mengakibatkan $-d\le-c$.

##### 3.2 Perkalian oleh faktor positif

Andaikan $a<b$ dan $k>0$. Maka $b-a>0$. Karena hasil kali positif dan positif juga positif,

```math
k(b-a)>0.
```

Distributivitas memberi $kb-ka>0$, sehingga $ka<kb$. Agar kita dapat membalik penalarannya, $k$ harus memiliki invers positif: jika $k>0$, $1/k>0$ menurut aturan tanda. Kalikan hasil dengan $1/k$ untuk kembali tepat ke hubungan awal. Dengan demikian perkalian oleh konstanta positif adalah transformasi ekuivalen.

Intuisi: jika sebuah skala pengukuran diperbesar dengan $k>0$, arah kanan-kiri tetap, hanya jarak yang berubah. Intuisi bukan pengganti pembuktian di atas.

##### 3.3 Perkalian oleh faktor negatif

Andaikan $a<b$ dan $k<0$. Maka $-k>0$. Kita sudah membuktikan $(-k)(b-a)>0$. Ekspansi menghasilkan

```math
(-k)b-(-k)a=ka-kb>0.
```

Artinya $ka>kb$. Pembalikan berlaku untuk proses pembagian juga: invers $1/k$ negatif, sehingga mengalikan kedua ruas dengan $1/k$ membalik kembali arah hubungan.

Sebagai contoh konkret, $-4<6$. Kalikan dengan $-3$: $12>-18$. Bilangan $-4$ sekarang dipetakan ke $12$, sedangkan $6$ ke $-18$. Ini refleksi arah disertai perubahan skala. Jika menulis $12<-18$ hasilnya salah, bukan alternatif konvensi.

Untuk relasi tak ketat, jika $a=b$ maka $ka=kb$; jika $a<b$, pembuktian tadi berlaku. Jadi $a\le b\iff ka\ge kb$ saat $k<0$. Ketat tetap ketat dan tak ketat tetap tak ketat. Tanda tidak tiba-tiba kehilangan garis kesamaan.

##### 3.4 Mengapa nol dan faktor tak diketahui berbeda

Misalkan $2<7$. Mengalikannya dengan nol memberi $0=0$. Menulis $0<0$ salah. Jika hubungan awal $2\le7$, hasil $0\le0$ benar namun juga akan benar dari $7\le2$ yang salah. Informasi telah hilang, sehingga operasi ini bukan transformasi ekuivalen. Membagi nol sama sekali tidak didefinisikan.

Bagaimana jika faktor adalah ekspresi $u(x)$? Kita tidak boleh memperlakukannya seperti konstanta positif tanpa syarat. Untuk setiap $x$ dalam domain:

- bila $u(x)>0$, kalikan atau bagi dengan mempertahankan arah;
- bila $u(x)<0$, balik arah;
- bila $u(x)=0$, tidak dapat membagi; pertidaksamaan asli harus diperiksa tersendiri.

Pertidaksamaan rasional pada Bagian B akan memakai tiga kemungkinan ini. Jangan mencoba membersihkan penyebut variabel hanya karena pada persamaan biasa hal itu sering dilakukan. Baik persamaan maupun pertidaksamaan memiliki batas domain, tetapi pada pertidaksamaan terdapat syarat tanda tambahan.

| Operasi pada kedua ruas | Ketat/tak ketat dipertahankan? | Arah |
|---|---|---|
| Tambah atau kurang real yang sama | Ya | Tetap |
| Kali atau bagi positif | Ya | Tetap |
| Kali atau bagi negatif | Ya | Berbalik |
| Kali nol | Tidak menjamin ekuivalensi | Tidak boleh dipakai untuk isolasi |
| Bagi nol | Tidak terdefinisi | Tidak ada |

Kredit: R1 hlm. 75–77, 79–80 (teorema dasar dan tipe bukti); R2 hlm. 314–316 (aturan dan operasi). Derivasi diberikan agar aturan selalu dapat dipulihkan dari definisi.

#### 4. Menyelesaikan pertidaksamaan secara sistematis

Langkah yang sama seperti persamaan linear: tentukan domain; distribusikan dan sederhanakan setiap ruas; kumpulkan peubah pada satu ruas dan konstanta pada ruas lain; isolasi peubah; lalu nyatakan **semua** solusi dan periksa kembali.

Perbedaan penting terdapat pada langkah terakhir isolasi. Sebelum membagi koefisien, hentikan sejenak dan identifikasi tandanya. Penulisan $\iff$ menyatakan ekuivalensi kedua arah pada domain yang sedang dipakai.

##### 4.1 Contoh positif dan negatif

Cari himpunan solusi $8x-9<31$.

```math
8x-9<31
\iff 8x<40
\iff x<5.
```

Ditambah 9, kemudian dibagi 8 positif. Batas 5 tidak masuk: saat $x=5$, ruas kiri 31 tepat, bukan kurang. Saat $x=4$, 23 kurang dari 31. Saat $x=6$, 39 tidak kurang. Tiga uji ini membantu mendeteksi kesalahan tanda; alasan bahwa seluruh $x<5$ adalah solusi tetap rangkaian ekuivalensi, bukan tiga sampel.

Sekarang $-7t+3\ge24$.

```math
-7t+3\ge24\iff -7t\ge21\iff t\le-3.
```

Bagi dengan $-7$ dan balik simbol. Pada $t=-3$ persamaan batas benar ($24\ge24$), sedangkan $t=-2$ gagal ($17\not\ge24$).

##### 4.2 Kurung dan peubah kedua ruas

Selesaikan $3[2-(4-x)]-7\le 2x+5$. Mulai dari kurung terdalam: $2-(4-x)=2-4+x=x-2$. Maka

```math
3x-6-7\le2x+5
\iff 3x-13\le2x+5
\iff x\le18.
```

Tidak perlu membalik relasi ketika mengurangi $2x$ pada kedua ruas. Untuk setiap $x$, $2x$ adalah suatu bilangan real dan penambahan lawan mempertahankan selisih. Demikian pula saat kita mengurangi suku negatif.

Bandingkan rute alternatif: dari $3x-13\le2x+5$, kurangi $3x$ sehingga $-13\le-x+5$. Kurangi 5: $-18\le-x$. Kalikan $-1$: $18\ge x$, setara dengan $x\le18$. Rute berbeda tidak boleh menghasilkan himpunan berbeda selama setiap langkah ekuivalen.

##### 4.3 Pecahan dan desimal

Selesaikan $(5s-8)/(-6)>4$. Penyebut adalah konstanta negatif. Kalikan dengan $-6$ dan balik arah:

```math
5s-8<-24\iff5s<-16\iff s<-16/5.
```

Jangan mengalikan penyebut hanya pada suku yang tidak berbagi garis pecahan; seluruh pembilang dikalikan bersama.

Untuk $(2x-1)/3+(x+2)/4\le5/6$, kelipatan persekutuan positif terkecil penyebut adalah 12. Kalikan **setiap suku** dengan 12:

```math
4(2x-1)+3(x+2)\le10
\iff 11x+2\le10
\iff x\le8/11.
```

Mengapa tidak terbalik? Faktor 12 positif. Kita dapat memakai kelipatan positif lain, namun bilangan kecil menghemat pekerjaan.

Selesaikan $-0.18x+0.042\ge0.07x-0.208$. Untuk desimal berhingga, gunakan $1000>0$:

```math
-180x+42\ge70x-208
\iff -250x\ge-250
\iff x\le1.
```

Menggeser koma tanpa menerapkan faktor yang sama pada semua suku menghasilkan model lain. Cara di atas eksak, tidak membulatkan $0.042$.

##### 4.4 Bentuk umum dan koefisien nol

Untuk $ax+b\le cx+d$, kurangi $cx+b$ sehingga $(a-c)x\le d-b$. Misalkan $p=a-c$, $q=d-b$. Tiga bentuk:

- Jika $p>0$, $S=(-\infty,q/p]$.
- Jika $p<0$, $S=[q/p,\infty)$.
- Jika $p=0$, proposisi menjadi $0\le q$. Jika $q\ge0$, semua real adalah solusi; jika $q<0$, tidak ada solusi.

Untuk $<$, ubah titik batas menjadi terbuka; kasus nol bergantung pada $0<q$. Bentuk $>$ dan $\ge$ dapat ditangani dengan menukar ruas terlebih dahulu atau menalar langsung. Tidak ada alasan membagi $p$ sebelum memeriksanya.

Contoh: $4(x-2)\ge4x-7$ setara $-8\ge-7$, selalu salah. Solusi $\varnothing$. Sebaliknya $6x+3<6x+4$ menjadi $3<4$, benar bagi semua real. Pada $r x<9$ dengan parameter $r$ yang belum diketahui, untuk $r>0$ kita mendapat $x<9/r$; untuk $r<0$ kita mendapat $x>9/r$; untuk $r=0$ semua real. Huruf $r$ tidak tiba-tiba menjadi peubah kedua yang perlu diselesaikan: soal ini bertanya himpunan $x$ untuk masing-masing konstanta $r$ yang tetap.

Kredit R2 §5.7 hlm. 315–317, 319–321 untuk ragam satu langkah, beberapa langkah, pecahan negatif, kurung, peubah kedua ruas, desimal; R1 hlm. 77 dan 81 untuk reduksi linear ke bentuk batas.

#### 5. Garis bilangan sebagai grafik yang eksak

Sebuah grafik persamaan atau pertidaksamaan adalah representasi geometris semua solusi. Sumbu berisi posisi yang mungkin; titik yang kita tandai adalah posisi yang benar-benar memenuhi proposisi. Perbedaan antara sumbu dan grafik solusi penting: sumbu tak hingga panjang, tetapi grafik $2x=8$ terdiri hanya dari titik $4$.

Untuk satu koordinat, kita menggambar satu sumbu, melabeli dengan huruf variabel (misalnya $x$), menandai nol bila berada di area gambar, dan memilih satuan skala seragam. Jika nilai yang relevan $-80$ dan $-60$, jarak per tanda bisa 20, bukan harus satu. Yang penting beda nilai sebanding jarak pada gambar.

Untuk dua koordinat real bebas, ruang acuan biasanya $\mathbb R^2$ dengan dua sumbu saling tegak lurus; asal $(0,0)$ adalah perpotongan. Dalam tiga koordinat, $\mathbb R^3$ memakai tiga sumbu yang saling tegak lurus dalam ruang. Pada gambar datar sumbu ketiga dapat tampak miring karena proyeksi, bukan karena benar-benar kehilangan sifat tegak lurus. Lebih dari tiga koordinat dapat didefinisikan sebagai tupel berurutan $(x_1,\ldots,x_n)$; kita tidak perlu menggambar empat sumbu ortogonal di kertas. Sumbu horizontal $x$ biasanya variabel bebas dan sumbu vertikal $y$ variabel terikat jika persamaan diberikan sebagai $y=f(x)$. Ini konvensi, bukan keharusan untuk setiap relasi.

Contoh dimensi yang lebih tinggi: persamaan $3u-2v+5w-z=7$ memakai empat koordinat lingkungan; himpunan solusinya sendiri tidak otomatis berdimensi empat, karena menentukan $u,v,w$ sudah menentukan $z$. Pembuktian umum dimensi intrinsik dilanjutkan dalam geometri dan Linear Algebra. Tidak perlu berspekulasi tentang alam semesta fisik untuk memahami definisi ruang koordinat.

##### 5.1 Titik tunggal dan sinar

Gambar di bawah skematis, dibuat dengan karakter: garis putus/horizontal tipis adalah sumbu, garis tebal adalah anggota solusi; ● termasuk, ○ tidak termasuk. Anak panah pada bagian tebal menunjuk bahwa solusi terus berlanjut tanpa batas ke arah tersebut.

```text
2x = 6       :  ─────────●─────────   x
                         3

x ≥ 3        :  ─────────●════════▶   x
                         3

x < -2       :  ◀════════○─────────   x
                        -2

-2 < x ≤ 3   :  ───○═════════●─────   x
                  -2         3
```

Tidak mewarnai satu titik kosong di dalam daerah tebal berarti mengecualikannya. Untuk pertidaksamaan linear tunggal dengan koefisien bersih nonnol, titik kosong hanya terdapat pada batas. Gambar bukan proses menghitung: selalu selesaikan ketentuan terlebih dahulu, lalu tandai hasilnya.

Contoh $-5y+2<17$ memberi $-5y<15$, lalu $y>-3$. Tandai lingkaran kosong di $-3$ dan arsir kanan. Jika menggunakan label $x$ untuk $y$, pembaca bisa mengira yang digambar variabel lain; tetap gunakan $y$ pada sumbunya. Sebaliknya persamaan $-5y+2=17$ hanya memberi titik solid di $-3$.

Persamaan $9t=-540$ memberi $t=-60$. Gunakan skala 20 jika ingin memperlihatkan nol. Misalnya

```text
         ●
  |------|------|------|------|  t
 -80    -60    -40    -20      0
```

Contoh titik pecahan: $6t+1=4$ memberi $t=1/2$. Apabila skala per tanda adalah $1/2$, beri titik penuh tepat satu tanda di kanan nol. Contoh titik asal: $3t=0$ memberi titik penuh tepat pada nol. Jangan mewarnai satu sisi sumbu pada kedua contoh persamaan ini.

Jika $0x=0$, seluruh garis adalah grafik solusi pada real. Jika $0x=1$, tidak ada titik yang diarsir. Grafik himpunan kosong boleh memperlihatkan sumbu saja dengan label $S=\varnothing$ agar tidak disalahartikan sebagai belum selesai menggambar.

##### 5.2 Empat interval berbatas dan sinar tak berbatas

Ingat notasi interval Bab 2.1 A. Untuk $a<b$, empat kemungkinan:

| Proposisi | Notasi | Ujung kiri | Ujung kanan |
|---|---|---|---|
| $a<x<b$ | $(a,b)$ | terbuka | terbuka |
| $a\le x\le b$ | $[a,b]$ | termasuk | termasuk |
| $a\le x<b$ | $[a,b)$ | termasuk | terbuka |
| $a<x\le b$ | $(a,b]$ | terbuka | termasuk |

Interval terbuka tidak memuat kedua ujung, interval tertutup memuat keduanya, interval setengah terbuka memuat salah satu. Interval $[a,a]=\{a\}$, sedangkan $(a,a)$, $[a,a)$ dan $(a,a]$ semuanya kosong. Jika $a>b$, tidak ada $x$ yang memenuhi urutan antara tersebut. Konvensi kita menulis $\varnothing$ daripada membiarkan representasi interval terbalik yang dapat membingungkan.

Sinar ke kanan: $(a,\infty)$ atau $[a,\infty)$; sinar ke kiri: $(-\infty,b)$ atau $(-\infty,b]$. Simbol tak hingga bukan bilangan real, jadi selalu memakai tanda kurung biasa di sisi itu. $(\infty,a)$ bukan cara untuk menyatakan arah ke kiri. Seluruh garis ditulis $(-\infty,\infty)=\mathbb R$.

Perbedaan batas atas dan maksimum: 3 adalah batas atas $(0,3)$, demikian pula 4 atau 10. Namun tidak ada maksimum: jika $x<3$, ambil $y=(x+3)/2$. Selisih $y-x=(3-x)/2>0$ dan $3-y=(3-x)/2>0$, sehingga $y$ masih anggota interval bila $x\in(0,3)$ dan lebih besar. Ini membuktikan tidak ada anggota terbesar. Untuk $[0,3]$, maksimum ada dan bernilai 3 karena 3 memang anggota. Bukti minimum analog dengan mengambil titik tengah menuju batas kiri.

Kredit: R1 hlm. 78–79, konvensi interval; R2 §7.2 hlm. 412–419, sumbu, koordinat, dimensi, grafik titik dan daerah, skala, titik terbuka/tertutup; R2 §5.7 hlm. 316–319.

#### 6. Pertidaksamaan majemuk: dua syarat pada saat yang sama

Perhatikan $-5\le h+2<11$. Ini bukan satu perbandingan tiga objek dengan aturan baru. Ia singkatan dari $( -5\le h+2 )\land(h+2<11)$, artinya kedua proposisi berlaku bersamaan. Bila sebuah nilai hanya memenuhi yang pertama, ia tidak menjadi solusi.

Kita bisa memecahnya:
- $-5\le h+2\iff -7\le h$;
- $h+2<11\iff h<9$.

Irisan dua himpunan solusi memberi $[-7,9)$. Karena operasi pengurangan 2 dilakukan pada semua bagian, kita juga bisa menulis langsung:

```math
-5-2\le h+2-2<11-2\iff -7\le h<9.
```

Cara singkat sah karena kedua relasi mempertahankan arah. Ia bukan teknik baru tanpa dasar.

##### 6.1 Faktor negatif pada tiga bagian

Cari solusi $-3<(9-4x)/2\le13$. Kalikan setiap bagian dengan 2, lalu kurangi 9 pada tiap bagian:

```math
-6<9-4x\le26\iff-15<-4x\le17.
```

Bagi setiap bagian dengan $-4$. Kedua tanda berbalik:

```math
15/4>x\ge -17/4.
```

Agar lebih mudah dibaca, tulis ulang dari kecil ke besar (ini penukaran posisi, bukan operasi kedua):

```math
-17/4\le x<15/4.
```

Ujung kiri termasuk karena tanda tak ketat asal berada di kanan sebelum pembalikan; ujung kanan tidak termasuk. Periksa $x=-17/4$: ekspresi $(9+17)/2=13$, benar. Pada $x=15/4$ ekspresi $(9-15)/2=-3$, salah karena $-3<-3$ tidak benar. Pada $x=0$ ekspresi $4.5$ berada di rentang.

##### 6.2 Irisan versus gabungan

Irisan $A\cap B$ memuat objek di kedua himpunan, gabungan $A\cup B$ memuat objek dari paling tidak salah satu; kedua istilah telah diperkenalkan pada Bab 1.4. Contoh, $x>2$ dan $x\le7$ beririsan menjadi $(2,7]$. Jika kata "atau" mengganti "dan", semua real memenuhi setidaknya satu, sehingga gabungannya $\mathbb R$. Contoh lain $x<-4$ atau $x\ge1$ memberi $(-\infty,-4)\cup[1,\infty)$, dua bagian terpisah, bukan interval antara -4 dan 1.

Untuk $x>8$ dan $x\le3$, irisan kosong. Tidak perlu mencari nilai tengah $5.5$: ia gagal kedua syarat. Untuk $x\ge3$ dan $x\le3$, irisan singleton $\{3\}$; jika satu sisi ketat, kosong. Dengan demikian majemuk bisa memberikan satu solusi real, meskipun pertidaksamaan linear tunggal dengan koefisien bersih nonnol tidak bisa.

**Pengingat prosedur.** Jika kedua perbandingan tidak bisa disederhanakan dengan operasi seragam, kerjakan secara terpisah. Pada $2x-1<5x+8\le4x+15$ misalnya, syarat pertama $-9<3x$ berarti $x>-3$, syarat kedua $x\le7$. Irisan $(-3,7]$. Jangan mencoba "memindahkan" suku dari ruas kiri langsung melewati ruas tengah tanpa memeriksa kedua relasi.

Kredit: R2 §5.7.9–5.7.11 hlm. 317–319; §7.2 hlm. 416–419. R1 hlm. 78–79.

#### 7. Pemodelan pembatasan dan kasus diskret

Kata sehari-hari perlu dipetakan dengan tepat:

| Frasa | Bentuk untuk kuantitas $q$ dan ambang $h$ |
|---|---|
| kurang dari, belum mencapai | $q<h$ |
| tidak lebih dari, paling banyak | $q\le h$ |
| melebihi, lebih dari | $q>h$ |
| setidaknya, paling sedikit | $q\ge h$ |
| berada antara $a$ dan $b$, termasuk keduanya | $a\le q\le b$ |

Kadang kata "antara" ambigu tentang ujung: beri asumsi, atau mintalah kejelasan jika ini masalah nyata. Dalam buku ini kita menyatakan inklusi secara eksplisit.

##### 7.1 Beban paket, dengan satuan dan syarat bilangan bulat

Sebuah peti kosong seberat 2.4 kg diisi sejumlah paket identik yang masing-masing mempunyai massa 0.75 kg. Misalkan aturan pengiriman hipotesis mensyaratkan massa **kurang dari** 11 kg. Berapa paket paling banyak?

Definisikan $n\in\mathbb Z$, $n\ge0$. Model $2.4+0.75n<11$. Kurangi 2.4 kg; bagi massa per paket positif:

```math
0.75n<8.6\iff n<172/15.
```

Karena $172/15=11+7/15$, batas bulat terbesar 11. Himpunan jawaban tepat $\{0,1,\ldots,11\}$. Periksa 11 memberi 10.65 kg, sedangkan 12 memberi 11.4 kg. Jika syarat batas ketatnya tepat 11 paket, seperti $n<11$, terbesar 10, bukan 11. Jadi membulatkan angka ke bilangan terdekat bukan aturan yang benar; kita harus memilih bilangan bulat yang memenuhi relasi asli.

##### 7.2 Ukuran persegi panjang dan pertanyaan tentang maksimum

Sebuah bidang persegi panjang mempunyai panjang tetap 7 meter. Lebar $w$ positif, luas harus kurang dari 42 meter persegi. Maka $0<w<6$ setelah membagi 7. Apakah lebar terbesar ada? Tidak jika lebar real, menggunakan pembuktian titik tengah tadi. Jika lebar dibatasi bilangan bulat positif dalam meter, himpunannya $\{1,2,3,4,5\}$ dan terbesar 5. Batas luas yang sama mempunyai jawaban berbeda karena domain berbeda. Pengukuran fisik dengan resolusi alat tertentu dapat pula mengubah domain; model harus mengatakannya, bukan menebak.

##### 7.3 Dua kuantitas berbanding, batas belum tentu tercapai

Dua besaran positif $p,q$ memenuhi $p=4q$ dan selisih yang lebih besar dikurangi yang kecil kurang dari 21. Substitusi $4q-q<21$ memberi $0<q<7$, dan $0<p<28$ dengan $p=4q$. Tidak ada besaran terbesar maupun terkecil dalam domain real positif: setiap solusi memiliki tetangga lebih besar dan lebih kecil yang masih memenuhi. Jika membolehkan $q=0$, pasangan $(0,0)$ menjadi minimum, jika domain integer positif minimum $(4,1)$ dan maksimum $(24,6)$. Pertanyaannya tidak boleh hanya dijawab "$q=7$": itu melanggar batas ketat. Seluruh pasangan, bukan dua interval bebas, harus tetap dihubungkan oleh persamaan $p=4q$.

##### 7.4 Ambang dan model dua pilihan

Misal pendapatan biaya jasa dimodelkan $C_A=17+6h$ dan $C_B=41+2h$, dengan $h\ge0$ jam, dalam unit uang yang sama. Kapan A lebih murah?

```math
17+6h<41+2h\iff4h<24\iff h<6.
```

Dengan domain $h\ge0$, hasil $[0,6)$. Pada 6 kedua biaya 53, jadi A tidak lebih murah, tetapi tidak lebih mahal. Apabila jam ditagihkan dalam bilangan bulat positif, jam yang memenuhi adalah 1 sampai 5. Semua asumsi (biaya tetap, per jam, pilihan domain) harus jelas. Model hipotetis ini mengajarkan terjemahan verbal, bukan memberi harga aktual.

Kredit: R2 hlm. 321, keluarga penerapan batas rasio, maksimum/minimum, ukuran geometris real/diskret; review persen dan keliling. R1 hlm. 78–79 bagi interval.

#### 8. Audit cara berpikir dan review kumulatif

Saat jawaban berbeda dari buku atau kalkulator, jangan menyalin hasil yang kelihatan benar. Telusuri secara lokal:

1. Apakah tanda pembanding mencerminkan kata **ketat** atau **termasuk**?
2. Apakah ekspresi mengikuti tata bahasa tanda kurung, pecahan dan tanda negatif? Misalnya $-3(x-2)$ adalah $-3x+6$, bukan $-3x-6$.
3. Bila mengalikan atau membagi, apakah pembagi positif, negatif, atau belum diketahui? Nol tidak sah.
4. Jika semua peubah hilang, baca proposisi angka yang tersisa. Tidak perlu membuat nilai bagi $x$.
5. Apakah setiap batas ditandai benar? Uji batas asli dan titik di sebelah kiri/kanan.
6. Apakah domain mengizinkan pecahan, nol, atau negatif? Irisan hasil aljabar dengan domain awal selalu diperlukan.
7. Apakah setiap perubahan ekuivalen? Satu contoh benar saja belum membuktikan tidak ada solusi lain.

Review R2 di akhir §5.7 dan §7.2 menghubungkan bab ini dengan materi sebelumnya dan persamaan dua peubah. Kerjakan review berikut setelah latihan utama, bukan sebelum memahami metode. Untuk dua peubah, substitusi satu koordinat yang diberikan menurunkan persoalan ke satu variabel. Misalnya $2y=3(2x-1)$ dan $x=4$ memberi $2y=21$, $y=21/2$; pasangan yang memenuhi adalah $(4,21/2)$, bukan hanya satu nilai tanpa koordinat yang diberikan. Kita akan merinci grafik dua peubah pada 4.4.

Kredit R2 hlm. 321 dan 419 untuk tipe review pendahulu/penerus, termasuk ekspansi, pangkat hasil kali, tanda bertingkat, faktor bersama, persen, keliling, dan substitusi dua peubah.

#### 9. Latihan bertingkat

Kerjakan pada domain real kecuali dinyatakan lain. Untuk soal penyelesaian, tulis langkah ekuivalen, notasi himpunan/interval, dan gambar garis jika diminta. Soal ini semuanya baru; jangan melihat pembahasan dahulu.

##### A. Makna dan klasifikasi

1. Tentukan benar atau salah: $-8<-12$, $2/3\le 0.7$, $-5\ge-5$, $4\ne4$.
2. Nyatakan dengan simbol: suhu $T$ setidaknya 6 tetapi masih kurang dari 18.
3. Apakah $-4x+1\le2x-9$ linear satu variabel? Jelaskan.
4. Klasifikasikan $u^2\ge4$, $v<2w+5$, $x+3\ne0$, $(2t-1)/3>6$.
5. Berikan tiga solusi dan dua non-solusi $x\ge-2.5$, termasuk titik batas.
6. Tulis negasi dari $r<12$ dan dari $r\ge12$.
7. Buktikan jika $a<b$, maka $-a>-b$ berdasarkan kepositifan.
8. Mengapa $a\le b$ dan $k=0$ tidak membenarkan inferensi balik dari $ka\le kb$ ke $a\le b$?
9. Dari $a<b$ dan $c<d$, buktikan $a+c<b+d$. Beri penyangkal untuk $a-c<b-d$.
10. Buktikan jika $a<b$, $c\le d$, maka $a-d<b-c$.

##### B. Penyelesaian satu variabel

Gambar semua himpunan solusi 11–30 pada garis; gunakan titik penuh untuk ujung inklusif dan titik kosong untuk ujung eksklusif.

11. Selesaikan $x-13\le8$.
12. Selesaikan $y+11>4$.
13. Selesaikan $7x-5\ge23$.
14. Selesaikan $-9t+2<38$.
15. Selesaikan $-11p\le33$.
16. Selesaikan $z/6>-5$.
17. Selesaikan $(-3m)/8\ge6$.
18. Selesaikan $(5u+2)/(-7)<-4$.
19. Selesaikan $6(2x-1)\ge3x+12$.
20. Selesaikan $-4(3y+2)>5y-42$.
21. Selesaikan $2[7-3(1+r)]\le20$.
22. Selesaikan $9-4x\ge6x+19$.
23. Selesaikan $3x-2>5x-16$.
24. Selesaikan $0.42-0.32x\le0.18x+0.17$.
25. Selesaikan $(x+3)/4-(2x-1)/6\ge2$.
26. Selesaikan $10-3(2x-5)<-6x+20$.
27. Selesaikan $2(3x-5)\le6x-10$.
28. Selesaikan $4x+9\le3(2x+1)-5x$.
29. Selesaikan $7x/(-3)>-14$.
30. Selesaikan $-2[3-(x+4)]\ge x+9$.

##### C. Majemuk, grafik dan domain

31. Selesaikan dan gambar $-7<x+3\le5$.
32. Selesaikan dan gambar $-4\le 5-3x<11$.
33. Selesaikan dan gambar $1<(4u-3)/5\le9$.
34. Selesaikan dan gambar $-2\le(7-5v)/(-3)<8$.
35. Gambar solusi $4x-7=9$.
36. Gambar solusi $-12y=900$ dengan skala 25.
37. Selesaikan dan gambar $2x-5<4x+1\le3x+10$.
38. Selesaikan $x\ge4$ dan $x<4$; lalu ganti dan dengan atau.
39. Gambar solusi $x<-1$ atau $x\ge6$.
40. Selesaikan $-4<2x\le8$ pada domain integer.

##### D. Pemodelan

41. Kendaraan hipotetis mampu membawa paling banyak 50 kg. Muatan permanen 13 kg, tiap kotak 4.6 kg. Tentukan seluruh pilihan jumlah kotak tak negatif dan maksimum.
42. Sebuah alas persegi panjang panjang 9 cm boleh memiliki luas kurang dari 55 cm persegi. Lebar positif. Berikan himpunan lebar real, jelaskan apakah ada terbesar, dan hitung terbesar jika lebar integer.
43. Dua panjang positif $p=3q$ dan $p-q<16$. Berikan semua pasangan yang mungkin, lalu jawab apakah ada maksimum dan minimum real. Ulangi untuk integer positif.
44. Layanan A hipotetis mempunyai biaya $12+7h$, B $36+3h$. $h$ jam nonnegatif. Kapan A paling banyak sebesar B? Berapa ambang pertama B lebih murah jika jam integer?
45. Terjemahkan dan selesaikan: tiga kurang dari dua kali suatu bilangan tidak lebih kecil daripada 17.
46. Angka $x$ berada pada interval $[-5,8)$, tetapi hanya kelipatan 3 bulat yang diterima. Daftarkan seluruh solusi.
47. Sebuah alat mengukur suhu model $T=25-0.5h$. Untuk $h\ge0$, alat hanya berfungsi bila $10\le T<20$. Tentukan interval $h$.
48. Tentukan semua konstanta $a$ sehingga pertidaksamaan $ax<0$ mempunyai himpunan solusi $(-\infty,0)$.

##### E. Review

49. Sederhanakan $(2u^3v^2)^4$.
50. Sederhanakan $-[-(-|-11|)]$.
51. Kembangkan $(3x-5)(2x+7)$.
52. Tentukan bilangan yang 15%-nya sama dengan 18.9.
53. Segitiga sama kaki mempunyai kaki masing-masing tiga kali alas dan keliling 56 satuan. Tentukan sisi-sisinya.
54. Dari $18x^3-12x^2+6x^5$, keluarkan faktor monomial sekutu terbesar dengan koefisien bulat positif.
55. Jika $x=-3$, hitung $y$ pada $y=-4x+2$ dan tuliskan pasangan solusinya.
56. Jika $t=2$, selesaikan $3s=4(5t-1)$ dan nyatakan pasangan $(t,s)$.

#### 10. Pembahasan latihan

##### A. Makna dan klasifikasi

1. Salah, benar ($2/3<7/10$ karena $20<21$), benar, salah. Yang pertama: $-8$ berada di kanan $-12$.
2. $6\le T<18$.
3. Ya: dua ekspresi linear pada satu variabel real dengan relasi $\le$. Mengurangi $2x$ tidak menimbulkan eksponen baru.
4. Kuadrat satu peubah; linear dua peubah; relasi tidak sama yang tidak termasuk empat tanda kita; linear satu peubah (penyebut 3 konstanta nonnol).
5. Misalnya $-2.5,-1,100$ memenuhi; $-3,-100$ tidak. Batas termuat karena $\ge$.
6. $r\ge12$ dan $r<12$, berdasarkan trikotomi urutan.
7. $b-a>0$. Tetapi $(-a)-(-b)=b-a$, sehingga $-a>-b$.
8. Untuk $k=0$, kedua hasil selalu nol, bahkan saat $a>b$. Contoh $a=10,b=1$: $0\le0$ benar tetapi $10\le1$ salah.
9. $(b+d)-(a+c)=(b-a)+(d-c)>0$. Penyangkal: $a=2,b=3,c=1,d=9$; $a-c=1$, $b-d=-6$, jadi $1<-6$ salah.
10. $(b-c)-(a-d)=(b-a)+(d-c)>0+0=0$ karena suku pertama positif dan kedua tak negatif. Jadi hasil ketat.

##### B. Penyelesaian satu variabel

Pada jawaban interval di bawah ini, gambar mengikuti notasi: tanda kurung berarti titik kosong (jika ujung real), kurung siku titik penuh; dari batas menuju tak hingga gunakan panah. Jika seluruh garis adalah solusi, arsir semua arah; untuk himpunan kosong jangan arsir.

11. $x\le21$. Jadi $(-\infty,21]$.
12. $y>-7$. Jadi $(-7,\infty)$.
13. $7x\ge28\iff x\ge4$. Jadi $[4,\infty)$.
14. $-9t<36\iff t>-4$. Jadi $(-4,\infty)$.
15. $p\ge-3$. Jadi $[-3,\infty)$.
16. $z>-30$. Jadi $(-30,\infty)$.
17. $-3m\ge48\iff m\le-16$. Jadi $(-\infty,-16]$.
18. $5u+2>28\iff u>26/5$. Jadi $(26/5,\infty)$.
19. $12x-6\ge3x+12\iff9x\ge18\iff x\ge2$. Jadi $[2,\infty)$.
20. $-12y-8>5y-42\iff-17y>-34\iff y<2$. Jadi $(-\infty,2)$.
21. $8-6r\le20\iff-6r\le12\iff r\ge-2$. Jadi $[-2,\infty)$.
22. $-10x\ge10\iff x\le-1$. Jadi $(-\infty,-1]$.
23. $-2x>-14\iff x<7$. Jadi $(-\infty,7)$.
24. $42-32x\le18x+17\iff-50x\le-25\iff x\ge1/2$. Jadi $[1/2,\infty)$.
25. $3(x+3)-2(2x-1)\ge24\iff -x+11\ge24\iff x\le-13$. Jadi $(-\infty,-13]$.
26. $25-6x<-6x+20\iff25<20$ (salah). Jadi $\varnothing$.
27. $6x-10\le6x-10\iff0\le0$. Jadi $\mathbb R$.
28. $4x+9\le x+3\iff3x\le-6\iff x\le-2$. Jadi $(-\infty,-2]$.
29. $7x<42\iff x<6$. Jadi $(-\infty,6)$.
30. $2x+2\ge x+9\iff x\ge7$. Jadi $[7,\infty)$.

##### C. Majemuk, grafik dan domain

31. Kurangi 3 pada semua bagian menjadi $-10<x\le2$. $S=(-10,2]$, titik kiri kosong, kanan penuh.
32. Kurangi 5: $-9\le-3x<6$. Bagi $-3$: $3\ge x>-2$. Jadi $(-2,3]$.
33. Kali 5: $5<4u-3\le45$. Tambah 3, bagi 4: $2<u\le12$. Jadi $(2,12]$.
34. Kali $-3$: $6\ge7-5v>-24$. Kurangi 7: $-1\ge-5v>-31$. Bagi $-5$: $1/5\le v<31/5$. Jadi $[1/5,31/5)$.
35. $4x=16\iff x=4$. Hanya satu titik penuh pada 4, tidak ada arsiran sinar.
36. $y=-75$. Beri titik penuh pada -75, misalnya tanda sumbu -100, -75, -50, -25, 0.
37. Kiri: $-6<2x\iff x>-3$. Kanan: $x\le9$. Irisan $(-3,9]$; kiri kosong, kanan penuh.
38. Irisan kosong karena 4 tidak memenuhi syarat kedua dan semua titik lain gagal salah satunya. Gabungan seluruh real karena tiap bilangan berada di salah satu sisi termasuk 4.
39. $(-\infty,-1)\cup[6,\infty)$: kiri dari -1 titik kosong, kanan dari 6 titik penuh; daerah tengah tidak diarsir.
40. Bagi 2: $-2<x\le4$. Irisan dengan integer memberi $\{-1,0,1,2,3,4\}$, enam titik diskret.

##### D. Pemodelan

41. $13+4.6n\le50$ memberi $n\le37/4.6=185/23\approx8.043$. Karena $n$ integer tak negatif, $\{0,\ldots,8\}$. 8 kotak memberi 49.8 kg; 9 memberi 54.4 kg.
42. $0<w<55/9$. Tak ada maksimum real karena titik tengah dengan $55/9$ selalu lebih besar dari anggota sebelumnya dan masih di bawah batas. Integer positif terbesar 6 karena $54<55<63$.
43. $3q-q<16\iff q<8$, dengan $q>0$. Pasangan $\{(3q,q):0<q<8\}$. Tidak ada minimum/maksimum real; ambil separuh $q$ untuk memperkecil atau $(q+8)/2$ untuk memperbesar. Integer positif $q=1,\ldots,7$; pasangan terkecil $(3,1)$, terbesar $(21,7)$, karena $p$ meningkat bersama $q$.
44. $12+7h\le36+3h\iff h\le6$. Domain memberi $[0,6]$. B lebih murah saat $h>6$, pertama pada 7 jam integer.
45. $2x-3\ge17\iff2x\ge20\iff x\ge10$.
46. $\{-3,0,3,6\}$. $-6$ di luar batas kiri; 9 di luar batas kanan.
47. $10\le25-0.5h<20\iff-15\le-0.5h<-5$. Bagi negatif menjadi $30\ge h>10$, jadi $(10,30]$. Domain nonnegatif tidak mempersempit lagi.
48. $a>0$ menghasilkan $x<0$. $a<0$ menghasilkan $x>0$ dan $a=0$ membuat $0<0$ selalu salah. Jadi tepat $(0,\infty)$ untuk parameter $a$.

##### E. Review

49. $2^4u^{12}v^8=16u^{12}v^8$, dengan pangkat diterapkan ke setiap faktor.
50. $|-11|=11$, $-|-11|=-11$, lawan berikutnya 11 dan lawan luar $-11$.
51. $6x^2+21x-10x-35=6x^2+11x-35$.
52. $0.15n=18.9$, sehingga $n=126$.
53. Alas $a>0$, $a+3a+3a=56$, jadi $a=8$, kaki 24 dan 24. $8+24>24$, sehingga tidak ada pelanggaran syarat dasar panjang sisi.
54. Faktor bersama monomial mencakup $2,3,6,x,x^2,2x,3x,6x,2x^2,3x^2,6x^2$ (juga faktor 1). FPB koefisien 6, pangkat $x$ minimum 2, maka $6x^2(3x-2+x^3)$. Ekspansi memulihkan tiga suku semula.
55. $y=-4(-3)+2=14$, pasangan $(-3,14)$.
56. $3s=4(10-1)=36$, $s=12$, pasangan $(2,12)$.

#### 11. Evaluasi penguasaan tanpa kunci

1. Jelaskan empat tanda urutan, contoh batas yang termasuk dan tidak termasuk, serta beda $\ne$.
2. Buktikan transitivitas $<$ dari kepositifan jumlah dan definisi urutan.
3. Buktikan aturan pembalikan tanda saat dibagi konstanta negatif, termasuk relasi tak ketat.
4. Buktikan bahwa menambahkan ekspresi real $g(x)$ pada kedua ruas tidak mengubah himpunan solusi selama domain tetap.
5. Selesaikan dan gambar $8-3(2x+5)\le4x-9$.
6. Selesaikan $(7u+4)/(-5)>3$.
7. Selesaikan $0.031-0.19z\ge0.12z-0.279$ secara eksak.
8. Selesaikan $5x+3>5(x+1)$; jelaskan apakah ada solusi.
9. Tentukan semua kasus parameter $k$ bagi $kx-2\ge5$.
10. Selesaikan dan gambar $-9<(3-5t)/2\le11$.
11. Berikan himpunan solusi $x\ge-3$ dan $x<4$, lalu ganti "dan" dengan "atau" dan bandingkan.
12. Gambar solusi $-12p=480$ memakai skala 10 atau 20; labeli sumbu.
13. Jelaskan mengapa menggambar $x>5$ berbeda dengan menggambar $x=5$; sertakan tiga titik uji.
14. Sebuah peti hipotetis memuat massa total kurang dari 32 kg. Tara 5 kg, paket 3 kg. Tentukan seluruh pilihan integer dan terbesar.
15. Dua bilangan real positif dengan rasio $5:1$ mempunyai selisih kurang dari 32. Temukan semua pasangan dan buktikan apakah maksimum ada.
16. Berikan contoh satu pertidaksamaan linear di $\mathbb R$ yang memiliki nol solusi dan kondisi majemuk yang memiliki tepat satu solusi. Jelaskan domain.
17. Selesaikan $2q+1=5p-8$ untuk $p=-1$, nyatakan pasangan $(p,q)$ dan jelaskan berapa sumbu ruang acuannya.
18. Periksa kekeliruan: dari $1<4$ dan $3<8$ disimpulkan $1-3<4-8$. Nyatakan aturan batas selisih yang sah serta buktikan.

Target penguasaan: minimal 15/18, dengan nomor 2–4, 8–10 dan 15 benar secara alasan. Jika masih sering membalik tanda saat mengurangi atau gagal membalik saat membagi negatif, ulangi §3 dan dua contoh di §4 sebelum melanjutkan. Kecepatan menghitung tidak menggantikan pemeriksaan domain dan bukti.

**Cakupan:** R2 §5.7 dan §7.2 dibahas lengkap sampai jenis latihan review. R1 §3.4 telah dibaca; konsep awal hlm. 75–79 dan pembuktian dasar diajarkan di sini. Seksi tersebut kini diaudit tuntas bersama [Bagian B](books/basic-math/ch02-02b-order-proofs.md), yang membahas seluruh keluarga bukti produk berurutan, kebalikan, perbandingan silang, pangkat/akar monoton, perbandingan pecahan berbobot, serta rasional berdasarkan tanda penyebut dan kuadrat sederhana (hlm. 77–81).

### Bab 2.2 B — Membuktikan batas, membandingkan pangkat dan menyelesaikan pertidaksamaan rasional

#### 1. Mengapa batas lebih dari sekadar angka di garis?

Dalam [Bab 2.2 A](books/basic-math/ch02-02-inequalities.md) kita membuktikan bahwa menambah bilangan yang sama mempertahankan urutan, pengali positif mempertahankan urutan, dan pengali negatif membalik urutan. Kita juga belajar menyelesaikan semua bentuk linear dan menggambar solusi menggunakan interval. Sekarang kita akan melakukan sesuatu yang lebih sulit: mengetahui kapan urutan tetap berlaku setelah **dua** besaran berubah, kapan kebalikan membalik urutan, dan bagaimana berlaku ketika suatu pengali bergantung pada variabel.

Ambil dua pertanyaan.

Pertama: seseorang mengatakan $2<4$ dan $5<6$, lalu menyimpulkan $2\cdot5<4\cdot6$. Perhitungannya memang benar. Apakah metode "kalikan ruas kiri dengan ruas kiri, kanan dengan kanan" akan selalu benar? Coba $-4<-2$ dan $-3<-1$. Produk kiri 12 dan produk kanan 2. Arah justru berbalik.

Kedua: suatu model menanyakan kapan $(2x+1)/(x-3)<5$. Jika kita langsung mengalikan kedua ruas dengan $x-3$, kita mungkin mendapatkan ketentuan salah. Pengali itu bisa negatif, positif, atau nol. Ketiganya wajib dibedakan sebelum melanjutkan.

Tujuan bab ini bukan mengumpulkan resep kasus-kasus acak. Kita akan memakai sedikit prinsip yang sama berulang kali:

1. setiap pertidaksamaan memiliki domain;
2. selisih dua besaran dapat menunjukkan urutan;
3. tanda hasil kali bergantung tanda setiap faktor;
4. operasi yang bukan ekuivalensi membutuhkan penanganan terpisah; dan
5. tiap kasus harus dibuktikan meliputi semua kemungkinan.

Kredit utama: [R1 Serge Lang, Basic Mathematics, Bab 3 §4, hlm. 75–82](REFERENCES.md#r1). Hlm. 75–79 mendasari bukti urutan dan interval pada Bagian A; bagian ini melengkapi seluruh metode dan keluarga latihan pada hlm. 77–81: perkalian keterbatasan bertanda, invers, perbandingan silang dua arah, pangkat dan akar, pecahan gabungan berbobot, serta pertidaksamaan berpenyebut linear dan kuadrat. Hlm. 82 tidak memuat materi tambahan; Bab 4 mulai hlm. 83. [R2 Ellis–Burzynski §5.7 dan §7.2](REFERENCES.md#r2) digunakan dalam Bagian A sebagai prasyarat pertidaksamaan linear dan grafik. Semua penjelasan, contoh dan latihan di sini dibuat baru. Pendalaman aturan pangkat akan diteruskan di 2.3 dan persamaan kuadrat umum di 4.3.

##### 1.1 Kartu istilah lanjutan

| Istilah | Asal leksikal | Definisi operasional dan contoh/noncontoh |
|---|---|---|
| *Reciprocal*, kebalikan perkalian | Latin *reciprocus* (H15). | $1/a$ untuk $a\ne0$, satu-satunya bilangan yang bila dikalikan $a$ menjadi 1. $-a$ umumnya bukan kebalikan perkalian. |
| *Monotone*, monoton | Yunani *monotonos*, satu nada. | Di domain terurut, hasil hanya bergerak satu arah ketika masukan bertambah. Ketat naik jika $u<v$ selalu mengakibatkan $f(u)<f(v)$. $x^2$ bukan monoton pada seluruh real. |
| *Cross-multiplication*, perkalian silang | Gabungan *cross* (dari Latin *crux* melalui bahasa Nordik/Irlandia awal) dan *multiplication*; istilah operasi multiply telah diberi kredit H6/H16. | Membandingkan atau menyetarakan hasil kali diagonal dua pecahan, dengan syarat tanda penyebut. Cuplikan $a/b<c/d$ saja tidak cukup untuk memilih arah hasil. |
| *Mediant* | Akar leksikal Latin Akhir *mediare*, berada di tengah; lihat catatan di bawah. | Bentuk $(a+c)/(b+d)$ untuk pecahan yang ditulis dengan penyebut tertentu. Dengan penyebut positif hasil berada di antara. Ini bukan rumus penjumlahan pecahan atau rerata aritmetika biasa. |
| *Weight*, bobot | Inggris Kuno *wiht*, terkait *wegan*, menimbang. | Faktor yang menentukan kontribusi relatif suatu nilai dalam rerata berbobot; di sini bobot nonnegatif berjumlah satu. Dua bobot dengan jumlah nol tidak dapat dinormalisasi dengan membagi jumlahnya. |
| *Parameter* | Latin Baru, dari para- dan Yunani *metron*, ukuran. | Kuantitas yang dipilih untuk menetapkan anggota suatu keluarga aturan. Dalam $x^2<K$, $K$ mengendalikan batas sementara kita menyelesaikan untuk $x$. |
| *Induction*, induksi matematis | Latin *inductio*, dari *inducere*, membawa masuk. | Prinsip pembuktian bilangan asli: kasus awal dan implikasi langkah membenarkan semua kasus, bukan mengamati beberapa contoh. |
| *Root*, akar pangkat | Inggris Kuno *rot*, asal Nordik; padanan Latin *radix* terkait kata *radical*. | Akar utama orde $n$ dari $a\ge0$ adalah bilangan nonnegatif $r$ dengan $r^n=a$. Berbeda dari akar suatu persamaan yang berarti sembarang solusi persamaan itu. |
| *Quadratic*, kuadrat | Latin *quadratum*, dari *quadratus*, persegi. | Ekspresi derajat dua, misalnya $3x^2-7$. Bentuk $3x^2-3x^2+7$ menyederhana menjadi konstanta, bukan kuadrat. |
| *Rational expression*, ekspresi rasional | Kata rational dari akar yang berhubungan dengan *ratio* (H8/H14). | Hasil bagi dua polinomial pada masukan yang penyebutnya tidak nol. Contoh $(x+3)/(2x-1)$, bukan $1/\sqrt{x}$ sebagai bentuk polinomial dalam $x$. |

Kredit asal kata: [H18](REFERENCES.md#h18) untuk monotone, weight, parameter, root, induction, quadratic, cross, chart dan akar kata mediant; [H15](REFERENCES.md#h15) untuk reciprocal; [H8](REFERENCES.md#h8), [H14](REFERENCES.md#h14) untuk rational. Entri kamus *mediant* yang dipakai untuk akar kata adalah pengertian musik; di sini kita hanya meminjam informasi leksikal, sedangkan definisi matematis diberikan dengan rumus dan teorema dari perkembangan R1 hlm. 80–81. Jangan mengira nama teknis itu membuktikan sifat "di antara".

#### 2. Bukti perkalian dua pasang batas

Bayangkan dua sisi persegi panjang: lebar dipastikan berada di antara 2 dan 5, panjang antara 3 dan 8. Jika keduanya memang nonnegatif, luas pasti antara $2\cdot3=6$ dan $5\cdot8=40$. Mengapa? Apakah alasan bahwa setiap angka di kanan "lebih besar" cukup? Kita perlu mengubah dua sisi **satu demi satu**.

##### 2.1 Kasus nonnegatif

**Teorema.** Jika $0\le a\le b$ dan $0\le c\le d$, maka

```math
ac\le bd.
```

Langkah pertama: $a\le b$, kalikan dengan $c\ge0$. Bila $c>0$, aturan perkalian positif memberi $ac\le bc$. Bila $c=0$, kedua hasil nol, sehingga relasi juga benar. Langkah kedua: $c\le d$, kalikan dengan $b\ge0$ sehingga $bc\le bd$, termasuk kasus $b=0$. Transitif memberi $ac\le bc\le bd$. Selesai.

Perhatikan bahwa kita memilih **bilangan yang sama** sebagai pengali dalam setiap langkah. Tidak ada aturan baru "ubah kedua faktor sekaligus" yang diasumsikan. Kita menurunkannya.

Bukti alternatif dengan selisih:

```math
bd-ac=b(d-c)+c(b-a).
```

Setiap suku di kanan nonnegatif: $b,c\ge0$ dan $d-c,b-a\ge0$. Jumlahnya nonnegatif. Maka $bd-ac\ge0$, yang menurut definisi sama dengan $ac\le bd$.

Jika $0<a<b$, $0<c<d$, maka kedua suku di kanan positif dan hasilnya ketat. Bahkan $0\le a<b$ dan $0\le c<d$ sudah cukup, sebab $b>0$ dan $d-c>0$. Tetapi satu relasi ketat saja belum selalu membuat hasil ketat: ambil $a=1,b=5,c=d=0$. Produk kiri dan kanan tetap nol. Pada bukti selisih, kesamaan terjadi tepat ketika kedua suku di kanan nol, sebab keduanya tidak mungkin saling meniadakan dengan tanda berbeda.

Contoh batas fisik hipotetis: sebuah bidang persegi panjang memiliki $2.8\le w\le3.1$ meter dan $4\le h\le4.5$ meter. Maka $11.2\le wh\le13.95$ meter persegi. Ini batas aljabar yang sah bahkan bila $w,h$ saling bergantung. Nilai ekstrem tercapai hanya jika pasangan nilai ekstrem yang sesuai memang diperbolehkan oleh kondisi model.

Noncontoh: $w=-3$ bukan panjang. Bila variabel dapat negatif, batas nonnegatif tidak boleh diterapkan begitu saja.

##### 2.2 Kedua pasangan negatif

**Teorema.** Jika $a<b<0$ dan $c<d<0$, maka $ac>bd$.

Karena negatif dari negatif positif, mengalikan tiap relasi awal dengan $-1$ memberi

```math
0<-b<-a,\qquad 0<-d<-c.
```

Teorema sebelumnya dengan urutan positif ketat memberi $(-b)(-d)<(-a)(-c)$. Aturan tanda dua negatif menunjukkan $bd<ac$, yaitu hasil yang diminta.

Kita bisa membuktikannya langsung juga. Dari $a<b$ dan $c<0$, kita mendapat $ac>bc$. Dari $c<d$ dan $b<0$, kita mendapat $bc>bd$. Gabungkan menjadi $ac>bc>bd$. Ini bahkan menunjukkan dua tahapan yang dapat ditelusuri. Bila $a\le b\le0$ dan $c\le d\le0$, versi tak ketat $ac\ge bd$ berlaku dengan mempertimbangkan produk nol.

Contoh: $-8\le u\le-3$ dan $-7\le v\le-2$. Maka $3\le-u\le8$ dan $2\le-v\le7$. Karena $uv=(-u)(-v)$, diperoleh $6\le uv\le56$. Batas kecil adalah produk dua ujung yang **lebih besar** di urutan negatif, bukan dua ujung bawah asli.

##### 2.3 Jika tanda bercampur

Tidak ada satu arah perkalian pasangan batas yang universal. Misalnya $-2<1$ dan $-7<2$ memberikan produk 14 di kiri dan 2 di kanan; sedangkan $-2<1$ dan $2<7$ memberikan $-4<7$. Dengan tanda berbeda, hubungan urutan tidak dapat ditentukan tanpa informasi tambahan.

Kita dapat tetap memberi batas perkalian dengan memeriksa empat produk pojok. Untuk $a\le x\le b$ dan $c\le y\le d$, misalkan $m$ nilai terkecil dari $ac,ad,bc,bd$ dan $M$ nilai terbesar. Maka $m\le xy\le M$.

Bukti tanpa mengasumsikan hasil. Pertama tahan $y$ tetap. Bila $y\ge0$, $ay\le xy\le by$; bila $y<0$, $by\le xy\le ay$. Dengan demikian $xy$ di antara dua hasil $ay$ dan $by$. Sekarang tahan masing-masing $a$ dan $b$ tetap. Berdasarkan tanda $a$, nilai $ay$ di antara $ac$ dan $ad$ (mungkin urutan ujung terbalik); berdasarkan tanda $b$, $by$ di antara $bc$ dan $bd$. Keduanya berada di $[m,M]$, maka $xy$ juga.

Contoh $x\in[-3,2]$, $y\in[-4,5]$. Produk pojok $12,-15,-8,10$. Batas $[-15,12]$. Karena kedua interval tertutup dan semua pasangan diperbolehkan dalam contoh, kedua batas benar-benar tercapai. Jika model hanya mengizinkan $x=y$, tidak semua pasangan pojok dapat diambil; batas masih sah tetapi bisa tidak tajam. **Batas tajam** berarti tidak bisa dipersempit tanpa kehilangan salah satu kemungkinan atau batas yang didekati.

Kredit: R1 hlm. 79, latihan tipe produk pasangan nonnegatif dan negatif; kasus campuran dan empat pojok merupakan pengembangan orisinal dari hukum urutan yang telah dibuktikan, bukan tambahan yang diklaim terdapat di sumber.

#### 3. Kebalikan positif dan perbandingan silang

##### 3.1 Mengapa yang lebih besar memiliki kebalikan lebih kecil?

Andaikan $0<u<v$. Kita hendak membuktikan $1/v<1/u$ tanpa mengandalkan beberapa pecahan sederhana. Karena $uv>0$, kita boleh membagi relasi $u<v$ dengan $uv$ tanpa pembalikan:

```math
\frac{u}{uv}<\frac{v}{uv}
\iff \frac1v<\frac1u.
```

Inilah bukti singkat yang menjaga syarat setiap tahap. Alternatifnya:

```math
\frac1u-\frac1v=\frac{v-u}{uv}>0,
```

karena pembilang dan penyebut sama-sama positif. Jadi hasilnya sama.

Contoh $u=3/8$, $v=1/2$. Kita tahu $3/8<4/8$. Kebalikannya $8/3>2$. Jika besaran diukur dalam "jam per unit" dan kebalikan dalam "unit per jam", urutan memang berbalik selama besaran waktu per unit positif.

Kasus $u<v<0$: produk $uv>0$ dan selisih $v-u>0$, maka bukti yang sama memberi $1/u>1/v$. Contoh $-5<-2$ tetapi $-1/5>-1/2$. Kebalikan turun (dalam arti ketat) pada masing-masing interval positif dan negatif. Ia **tidak** turun pada seluruh domain nonnol: jika $u=-1,v=2$, kita punya $1/u=-1<1/2=1/v$. Produk $uv<0$ menyebabkan arah berbeda. Jika salah satu nol, hasil bagi tidak ada.

Dengan kata lain, tanpa memeriksa domain suatu aturan monoton tidak boleh diperluas. Kita akan memakai ketelitian ini pada Logaritma dan Kalkulus nanti.

##### 3.2 Membandingkan pecahan melalui pengali positif

**Teorema perbandingan silang.** Untuk $b>0,d>0$ dan pembilang real sembarang $a,c$,

```math
\frac ab<\frac cd\iff ad<bc.
```

Bukti arah maju: kalikan kedua ruas dengan $bd>0$. Ruas kiri $ad$, kanan $bc$. Bukti arah balik: dari $ad<bc$, bagi kedua ruas dengan $bd>0$, menghasilkan lagi $a/b<c/d$. Dua arah diperlukan karena kita ingin mengganti proposisi dengan syarat ekuivalen, bukan hanya konsekuensi sepihak.

Tanda pembilang tidak dibatasi. Contoh $-7/11$ dibanding $-5/8$: produk silang -56 dan -55, berarti $-7/11<-5/8$. Tidak perlu mendesimalkan atau memperkirakan. Versi $\le,\ge,>$ juga benar dengan arah asli jika kedua penyebut positif.

Untuk penyebut nonnol sembarang, tanda $bd$ yang menentukan: jika $bd>0$ arah tetap; jika $bd<0$ arah balik. Ini mengikuti bukti yang persis sama dengan memperhatikan tanda pengali. Contoh $(3/-4)<(1/2)$ benar; produk silang $3\cdot2=6$ dan $(-4)\cdot1=-4$, sehingga arah valid ialah $6>-4$, bukan $6<-4$.

Cara alternatif: normalisasikan tanda penyebut terlebih dahulu, misal $a/(-b)=(-a)/b$ bila $b>0$. Setelah penyebut positif, aturan standar tanpa pembalikan berlaku.

##### 3.3 Kesalahan memperbandingkan pecahan

| Percobaan | Mengapa gagal | Yang sah |
|---|---|---|
| Membandingkan pembilang saja pada $3/20$ dan $2/5$ | Penyebut berbeda menentukan skala. | $3\cdot5<2\cdot20$. |
| Membandingkan penyebut dengan arah selalu terbalik | Pembilang belum tentu sama atau positif. | Untuk pembilang tetap positif, gunakan hukum kebalikan; untuk negatif, tandanya berpengaruh. |
| Mengalikan silang ketika penyebut nol | Proposisi pecahan asal tidak terdefinisi. | Periksa penyebut terlebih dahulu. |
| Menggunakan tanda $<$ setelah mengalikan faktor negatif | Mengubah himpunan solusi. | Balik arah atau buat penyebut positif dulu. |

Kredit R1 hlm. 80, tipe latihan invers serta perkalian silang dan konversnya. Perluasan keadaan tanda negatif dan cara menormalisasi adalah penurunan dari aturan dasar.

#### 4. Pangkat dan akar: urutan pada domain yang tepat

Pada $0\le a<b$, bilangan $b$ lebih jauh dari nol ke kanan daripada $a$. Ketika dikuadratkan, apa yang terjadi?

```math
b^2-a^2=(b-a)(b+a).
```

Karena $b-a>0$ dan $b+a>0$ (bahkan jika $a=0$, $b>0$), selisih positif. Maka $a^2<b^2$. Ini pembuktian, bukan pengamatan visual.

Perhatikan syarat. $-6<-2$ tetapi $(-6)^2=36>4=(-2)^2$. Jika satu negatif dan satu positif, belum tentu arah mana: $-5<2$ menghasilkan $25>4$, sedangkan $-1<4$ menghasilkan $1<16$. Kuadrat hanya mengukur besar nilai tanpa tanda. Sebab $x^2=(-x)^2$, kuadrat tidak membedakan lawan. Hukum $x^2\ge0$ untuk setiap real meliputi kesamaan tepat ketika $x=0$.

##### 4.1 Pangkat integer positif

**Teorema.** Jika $0\le a<b$ dan $n$ bilangan bulat positif, maka $a^n<b^n$. Kasus $n=1$ adalah asumsi. Untuk memahami peralihannya, lihat tiga pangkat berikut:

- Karena $a\ge0$ dan $a<b$, $a^2\le ab<b^2$; relasi terakhir ketat karena dikalikan $b>0$.
- Karena $a^2<b^2$, kita punya $a^3=a\,a^2\le a\,b^2<b\,b^2=b^3$. Pada ketaksamaan pertama kita mengizinkan $a=0$.
- Karena $a^3<b^3$, $a^4=a\,a^3\le a\,b^3<b\,b^3=b^4$.
- Karena $a^4<b^4$, $a^5=a\,a^4\le a\,b^4<b\,b^4=b^5$.

Kita melihat operasi yang sama dapat diulang. Tetapi menguji pangkat 1 sampai 5 **belum** merupakan bukti untuk semua $n$. Prinsip induksi matematis menyatakan: jika $P(1)$ benar dan untuk setiap bilangan bulat positif $k$, $P(k)\implies P(k+1)$, maka $P(n)$ benar untuk setiap bilangan bulat positif $n$.

Dalam teorema ini $P(k)$ adalah proposisi $a^k<b^k$ untuk $a,b$ tetap yang memenuhi $0\le a<b$. Kasus dasar $P(1)$ benar dari asumsi. Andaikan $P(k)$ benar. Oleh $a\ge0$, pengali $a$ memberi $a^{k+1}\le a b^k$. Oleh $b^k>0$ (hasil kali berhingga bilangan positif), kalikan $a<b$ dengan $b^k$ untuk mendapat $a b^k<b^{k+1}$. Transitif memberi $a^{k+1}<b^{k+1}$. Dengan prinsip induksi seluruh proposisi benar. Prinsip tersebut dipakai di sini sebagai sifat dasar bilangan asli; kajian formal induksi dan penjumlahan berada di Bab 14.1.

Untuk relasi tak ketat $0\le a\le b$, kasus $a=b$ menghasilkan kesamaan untuk semua $n$, dan kasus $a<b$ menghasilkan ketat. Jadi pangkat berurutan ketat pada real nonnegatif. Pangkat nol dan pangkat negatif berbeda; kita tidak menyatakan teorema ini berlaku bagi $n=0$ atau semua eksponen real. Misalnya $2<5$ tetapi $2^0=5^0=1$, selama basis nonnol; kebalikan pangkat positif malah turun pada basis positif.

Pada domain real keseluruhan, pangkat ganjil bulat positif tetap naik ketat. Kita dapat membuktikan dengan tiga kasus: kedua bilangan nonnegatif sudah dibuktikan; bila kedua nonpositif, ambil lawan $-a>-b\ge0$, kemudian pangkat ganjil memberi $-a^n>-b^n$, setara $a^n<b^n$; bila $a<0<b$, tanda hasil pangkat ganjil berbeda. Bila salah satu melewati nol tetapi tepat sama nol, kasus nonnegatif/nonpositif telah meliputnya. Untuk pangkat genap, negatif dari basis menghasilkan pangkat yang sama, sehingga pada domain nonpositif urutan justru turun ketat. Ini perluasan menggunakan aturan tanda, bukan asumsi tambahan.

##### 4.2 Akar mempertahankan urutan di nonnegatif

Untuk $n$ integer positif dan $t\ge0$, kita gunakan akar utama $\sqrt[n]{t}$, juga ditulis $t^{1/n}$. Definisi: bilangan real nonnegatif $r$ dengan $r^n=t$. Keberadaan akar tersebut untuk bilangan real nonnegatif dipakai sebagai hasil dasar tentang bilangan real; pembuktian keberadaan lengkap memerlukan sifat kelengkapan atau teorema yang akan dipelajari lebih lanjut. Kita dapat membuktikan **keunikan** dengan teorema pangkat tadi: jika ada dua akar nonnegatif berbeda, pangkat masing-masing berbeda, bertentangan dengan $r^n=t$.

Teorema: jika $0\le a<b$, maka $\sqrt[n]{a}<\sqrt[n]{b}$. Sebut $r=\sqrt[n]{a}$, $s=\sqrt[n]{b}$. Andaikan sebaliknya $r\ge s$. Jika $r=s$, $a=b$, salah. Jika $r>s$, teorema pangkat memberi $a=r^n>s^n=b$, juga salah. Trikotomi menyisakan $r<s$. Bukti ini tidak mengasumsikan terlebih dahulu bahwa fungsi akar monoton; ia diturunkan dari kekuatan pangkat yang telah dibuktikan.

Contoh: $\sqrt[3]{20}<3$ sebab $20<27$ dan $3^3=27$. Juga $\sqrt 5>2$ sebab $5>4$. Untuk membuktikan $\sqrt{5}<9/4$, perhatikan $5<(9/4)^2=81/16$ karena $80<81$ setelah dikalikan 16. Kedua sisi nonnegatif, maka ambil akar: $2<\sqrt5<9/4$. Ini batas **eksak**, bukan desimal tebak-tebakan.

Jangan menganggap $\sqrt{x^2}=x$ untuk semua real. Akar utama tak negatif, maka $\sqrt{x^2}=|x|$. Bukti: $|x|\ge0$ dan $|x|^2=x^2$, sehingga keunikan akar utama memberi identitas. Jika $x=-9$, $\sqrt{81}=9$, bukan -9.

Kredit: R1 hlm. 80, tipe latihan pembuktian kenaikan pangkat berurutan dan akar utama. Induksi formal diteruskan di R1 Bab 16 dan Math-Machine Bab 14.1. Pembahasan radikal lebih lanjut di 3.3–3.4.

#### 5. Pecahan gabungan: dari rasio menuju mediant berbobot

Andaikan dua kelompok punya ukuran berbeda. Kelompok A menjawab benar 12 dari 20 pertanyaan, kelompok B 21 dari 30. Jika kedua kelompok digabung, tingkat benar keseluruhan ialah $(12+21)/(20+30)=33/50$. Angka ini berada di antara $12/20=3/5$ dan $21/30=7/10$. Mengapa harus demikian? Dan mengapa bukan $(3/5+7/10)/2$?

Kedua kelompok merupakan **unit pengamatan** yang diasumsikan tidak tumpang tindih, dan soal ini menganggap setiap pertanyaan memiliki bobot sama. Karena jumlah pertanyaannya berbeda, rerata kedua persentase saja umumnya tidak sama dengan rasio gabungan. Untuk memahami alasan, kita membuktikan teorema.

##### 5.1 Satu pecahan di antara dua pecahan

Misalkan penyebut $b,d>0$ dan $a/b\le c/d$. Dari perbandingan silang didapat $ad\le bc$. Definisikan $m=(a+c)/(b+d)$ dari **representasi** pecahan yang diberikan. Kita hendak membuktikan $a/b\le m\le c/d$.

Bukti batas kiri: karena $b(b+d)>0$,

```math
m-\frac ab
=\frac{b(a+c)-a(b+d)}{b(b+d)}
=\frac{bc-ad}{b(b+d)}\ge0.
```

Pembilang nonnegatif dari asumsi urutan. Jadi $m\ge a/b$.

Bukti batas kanan: karena $d(b+d)>0$,

```math
\frac cd-m
=\frac{c(b+d)-d(a+c)}{d(b+d)}
=\frac{bc-ad}{d(b+d)}\ge0.
```

Jadi $m\le c/d$. Jika $a/b<c/d$, maka $bc-ad>0$ dan kedua kesimpulan ketat. Jika sama, $m$ tepat sama dengan kedua rasio awal. Tidak diperlukan pembilang positif; aturan juga berlaku bila salah satu atau keduanya negatif.

Misal $-3/4<-1/6$: gabungan $(-3-1)/(4+6)=-2/5$, dan benar $-0.75<-0.4<-1/6$. Perhitungan $(-3/4)+(-1/6)$ adalah operasi lain: hasilnya $-11/12$, bukan $-2/5$.

Sifat ini disebut sifat *mediant*. Satu hal yang perlu dicermati: mediant bergantung pada representasi. Misal $1/2$ dan $2/3$ menghasilkan $3/5$. Jika pecahan pertama ditulis $10/20$, nilai pertamanya tetap $1/2$, tetapi gabungan menjadi $12/23$. Keduanya berada di antara $1/2$ dan $2/3$, namun nilainya berbeda. Maka tidak boleh menganggap operasi ini terdefinisi hanya dari dua nilai rasional tanpa mengetahui bobot representasinya.

##### 5.2 Koefisien pembobot positif

Sekarang berikan pengali $r>0$ pada pembilang dan penyebut kelompok kedua:

```math
m(r)=\frac{a+rc}{b+rd}.
```

Karena $b,d>0$ dan $r>0$, penyebut baru positif. Perhitungan selisih:

```math
m(r)-\frac ab=\frac{r(bc-ad)}{b(b+rd)},\qquad
\frac cd-m(r)=\frac{bc-ad}{d(b+rd)}.
```

Jika $a/b\le c/d$, kedua selisih nonnegatif; jika urutannya ketat, kedua selisih positif. Kita melihat secara eksplisit mengapa mengizinkan $r=0$ membuat batas kiri menjadi kesamaan: $m(0)=a/b$. Jika $r<0$, penyebut belum tentu positif dan sifat antara dapat gagal. Contoh $a=1,b=2,c=2,d=3,r=-1$: hasil $(1-2)/(2-3)=1$, padahal kedua nilai antara $1/2$ dan $2/3$; ia berada di luar. Pada $r=-2/3$ penyebut nol, tidak terdefinisi.

##### 5.3 Apakah nilai gabungan meningkat jika bobot kedua bertambah?

Kita akan membuktikan bahwa jika $a/b<c/d$ dan $0<r<s$, maka $m(r)<m(s)$. Karena kedua penyebut positif, bandingkan hasil kali silang dengan menghitung selisih:

```math
\begin{aligned}
m(s)-m(r)
&=\frac{(a+sc)(b+rd)-(a+rc)(b+sd)}
{(b+sd)(b+rd)}\\
&=\frac{ab+ard+sbc+srcd-ab-asd-rbc-rscd}
{(b+sd)(b+rd)}\\
&=\frac{(s-r)(bc-ad)}{(b+sd)(b+rd)}.
\end{aligned}
```

Pembilang positif karena $s-r>0$ dan $bc-ad>0$; penyebut juga positif. Hasil positif. Jika rasio asal sama, hasil selisih nol untuk setiap bobot yang sah; jika rasio pertama lebih besar daripada kedua, arah perubahan terbalik. Bukti ini tidak menggunakan turunan.

Interpretasi: menambah kontribusi kelompok yang mempunyai rasio lebih tinggi akan meningkatkan rasio gabungan dalam kondisi model ini. Jika perbandingan awal tidak diketahui, kita tidak bisa menjamin arah. Ini bukan hukum statistik untuk setiap perubahan sampel nyata; ia berlaku tepat untuk dua rasio tetap dengan perubahan bobot yang kita definisikan.

Contoh A punya 9 keberhasilan dari 15, B 16 dari 20. Untuk $r=1$, $m(1)=25/35=5/7$; untuk $r=3$, $m(3)=57/75=19/25$. Kenaikan dapat diperiksa tanpa desimal: $5\cdot25=125<19\cdot7=133$.

##### 5.4 Rerata berbobot sebagai bentuk ekuivalen

Dari sifat aljabar saja,

```math
\frac{a+rc}{b+rd}=
\frac{b}{b+rd}\frac ab+
\frac{rd}{b+rd}\frac cd.
```

Kedua koefisien di depan rasio nonnegatif dan jumlahnya 1 (positif ketat jika $r>0$). Ini memberi sudut pandang lain: rasio gabungan adalah rerata dari dua nilai dengan bobot sesuai ukuran penyebut.

Secara umum jika $\alpha,\beta\ge0$, $\alpha+\beta=1$, dan $u\le v$, maka

```math
u=\alpha u+\beta u\le \alpha u+\beta v
\le\alpha v+\beta v=v.
```

Masing-masing langkah memakai aturan perkalian nonnegatif dan penjumlahan. Bila $u<v$ dan $\alpha,\beta>0$, kedua ketaksamaan ketat. Jika salah satu bobot nol, hasil tepat salah satu ujung. Rerata aritmetika biasa hanyalah kasus $\alpha=\beta=1/2$. Pada dua kelompok awal, bobot 20/50 dan 30/50, tidak sama dengan setengah.

Jangan menjumlahkan rasio hanya dengan menjumlahkan pembilang dan penyebut: $1/2+1/2=1$, sedangkan mediant $(1+1)/(2+2)=1/2$. Sifat "berada di antara" berlaku untuk rerata dan bukan untuk jumlah biasa.

Kredit R1 hlm. 80–81, tiga keluarga hasil: pecahan di antara, pembobot parameter positif, dan perubahan arah ketika parameter bertambah. Penggunaan bahasa mediant, formulasi rerata berbobot dan contoh kelompok adalah pengembangan orisinal dari identitas yang dibuktikan.

#### 6. Pertidaksamaan rasional: domain sebelum operasi

Ingat bahwa $(x+2)/(x-1)$ tidak memiliki nilai pada $x=1$. Bila kita membandingkannya dengan angka, pertanyaan sebenarnya ialah mencari semua $x$ di domain $D=\mathbb R\setminus\{1\}$ yang menjadikan perbandingan benar.

##### 6.1 Metode kasus tanda penyebut

Cari solusi

```math
\frac{2x+1}{x-3}<5.
```

Langkah 1. Domain adalah $\mathbb R\setminus\{3\}$ karena penyebut $x-3$ tidak boleh nol.

Langkah 2. Pisahkan kasus positif dan negatif. Keduanya mencakup seluruh domain.

- **Kasus $x>3$**, penyebut positif. Kalikan dengan $x-3$ tanpa mengubah arah: $2x+1<5x-15$; kurangi $2x$, tambah 15; $16<3x$, sehingga $x>16/3$. Irisan dengan $x>3$ ialah $(16/3,\infty)$.
- **Kasus $x<3$**, penyebut negatif. Kalikan dengan $x-3$ dan balik arah: $2x+1>5x-15$. Maka $16>3x$, atau $x<16/3$. Karena sedang berada di kasus $x<3$, semua $x<3$ memenuhi syarat ini. Irisan ialah $(-\infty,3)$.

Langkah 3. Gabungkan dua himpunan, bukan mengambil irisannya:

```math
S=(-\infty,3)\cup(16/3,\infty).
```

Gambar skematis (garis tebal menyatakan solusi dan lingkaran kosong di kedua batas):

```text
◀══════════○─────────○══════════▶ x
           3        16/3
```

Mengapa gabungan? Agar masuk solusi cukup memenuhi salah satu kasus karena setiap $x$ nonnol-penyebut hanya dapat masuk salah satu kasus tanda. Irisan dipakai **di dalam** masing-masing kasus untuk memastikan asumsi tetap benar.

Uji: $x=0$ memberi $-1/3<5$, benar. $x=4$ memberi 9, salah. $x=6$ memberi $13/3<5$, benar. Batas $16/3$ memberi persamaan tepat, tidak termasuk; 3 bukan nilai yang dapat diuji, karena tak terdefinisi. Uji kecil ini bukan pengganti dua bukti kasus.

##### 6.2 Kasus ketika salah satu cabang kosong

Cari solusi $(4-3t)/(2t+6)\ge2$. Domain $t\ne-3$.

Jika $t>-3$, penyebut positif, jadi $4-3t\ge4t+12$. Ini memberi $-8\ge7t$, sehingga $t\le-8/7$. Irisan $(-3,-8/7]$.

Jika $t<-3$, penyebut negatif, jadi $4-3t\le4t+12$. Ini memberi $t\ge-8/7$. Karena $-8/7>-3$, tidak ada $t$ yang sekaligus memenuhi $t<-3$ dan $t\ge-8/7$. Cabang kosong.

Hasil total $(-3,-8/7]$. Relasi tak ketat mengizinkan batas kesamaan $-8/7$ hanya karena penyebutnya di sana tidak nol. Titik -3 tetap dikecualikan.

Sekarang bandingkan $(3t-6)/(t-2)>3$. Pada domain $t\ne2$, pembilang $3(t-2)$ sehingga hasil bagi persis 3. Proposisi $3>3$ salah; solusi kosong. Jika tanda diganti $\ge$, seluruh domain menjadi solusi, yaitu $(-\infty,2)\cup(2,\infty)$. Titik yang dicoret tidak kembali hanya karena bentuk sederhana bernilai konstan.

##### 6.3 Bentuk tanda satu hasil bagi

Ada cara yang sering lebih pendek untuk keluarga bentuk ini. Kurangi ruas kanan pada kedua ruas sehingga yang dibandingan adalah nol. Pada domain $Q(x)\ne0$,

```math
\frac{P(x)}{Q(x)}\mathrel{\square}k
\iff \frac{P(x)-kQ(x)}{Q(x)}\mathrel{\square}0.
```

Tentukan tanda faktor atas dan bawah. Tanda hasil bagi positif jika pembilang dan penyebut sama-sama positif atau sama-sama negatif; negatif jika tanda berbeda; nol jika pembilang nol dan penyebut tidak nol. Ini konsekuensi aturan tanda dari 2.1 B–C.

Contoh $(5-2x)/(x+4)\le1$. Pindahkan 1:

```math
\frac{1-3x}{x+4}\le0,\qquad x\ne-4.
```

Tanda pembilang berubah di $x=1/3$, tanda penyebut di $x=-4$. Untuk faktor linear $1-3x$ kita dapat membuktikan $1-3x>0$ tepat ketika $x<1/3$; untuk $x+4$, positif tepat ketika $x>-4$. Maka tabel tanda berikut **didasarkan solusi linear**, tidak semata menebak dari satu titik uji.

| Daerah | $1-3x$ | $x+4$ | Hasil bagi | Memenuhi $\le 0$? |
|---|---|---|---|---|
| $(-\infty,-4)$ | + | − | − | Ya |
| $x=-4$ | + | 0 | tak terdefinisi | Tidak |
| $(-4,1/3)$ | + | + | + | Tidak |
| $x=1/3$ | 0 | + | 0 | Ya |
| $(1/3,\infty)$ | − | + | − | Ya |

Jadi $(-\infty,-4)\cup[1/3,\infty)$. Kita menyebut perangkat ini *tabel tanda* (*sign chart*): pembagian domain menjadi bagian dengan tanda faktor diketahui. *Chart* berasal dari Latin *charta*, lembar papirus/dokumen; di sini tabel/gambar bantu; pembuktiannya tetap hukum tanda dan solusi linear. Untuk polinomial lebih umum, menemukan semua titik perubahan tanda membutuhkan faktorisasi atau teorema lain; tidak boleh memakai satu titik uji tanpa membuktikan tanda konstan pada daerah itu. Materi ini diteruskan setelah 3.2.

Cara lain: setelah mengurangi ruas kanan, kalikan dengan $Q(x)^2>0$ pada domain. Hasil ekuivalen $(P(x)-kQ(x))Q(x)\mathrel{\square}0$. Ini menghilangkan pembagian tanpa membalik karena kuadrat positif. Namun larangan $Q(x)=0$ tetap wajib, dan sekarang kita harus menyelesaikan pertidaksamaan produk. Jangan menggunakan metode tersebut untuk mengabaikan domain.

Kredit R1 hlm. 77–78 dan 81 (metode kasus, tanda penyebut, interval solusi), dengan tabel tanda dan pengali kuadrat sebagai sintesis orisinal yang diturunkan dari hukum yang sama.

#### 7. Pertidaksamaan kuadrat sederhana dan jarak

Kita ingin menyelesaikan $x^2<K$, $x^2\le K$, $x^2>K$, $x^2\ge K$ untuk konstanta real $K$. Kita belum memerlukan rumus kuadrat umum. Cukup gunakan akar dan nilai mutlak.

Jika $K>0$, sebut $r=\sqrt K>0$. Karena $x^2=|x|^2$, dan kuadrat monoton ketat pada nonnegatif, berlaku ekuivalensi dua arah

```math
x^2<K \iff |x|^2<r^2 \iff |x|<r
\iff -r<x<r.
```

Untuk langkah pertama kita hanya mengganti dengan identitas. Untuk langkah kedua kita memakai teorema kuadrat naik pada nonnegatif dan trikotomi: bila $|x|\ge r$, kuadratnya $\ge r^2$ sehingga tidak memenuhi. Untuk langkah terakhir, definisi nilai mutlak memisahkan kasus $x\ge0$ dan $x<0$.

Dengan alasan sama, $|x|>r$ berarti $x>r$ atau $x<-r$. Berbeda dari $\le$, daerah solusi adalah dua sinar luar.

| Relasi ketika $K>0$ | Solusi |
|---|---|
| $x^2<K$ | $(-r,r)$ |
| $x^2\le K$ | $[-r,r]$ |
| $x^2>K$ | $(-\infty,-r)\cup(r,\infty)$ |
| $x^2\ge K$ | $(-\infty,-r]\cup[r,\infty)$ |
| $x^2=K$ | $\{-r,r\}$ |

Contoh $x^2<7$ memberi $(-\sqrt7,\sqrt7)$. Tidak perlu membulatkan akar. Untuk $x^2\ge11$, hasil $(-\infty,-\sqrt{11}]\cup[\sqrt{11},\infty)$. Jangan tulis $x\ge\sqrt{11}$ saja, karena $x=-4$ juga menghasilkan 16 dan memenuhi.

Gambar skematis untuk ambang $r>0$ memperlihatkan perbedaan bagian dalam dan luar:

```text
x² < K:   ───────○═════════○─────── x
                -r         r
x² ≥ K:   ◀══════●─────────●══════▶ x
                -r         r
```

##### 7.1 Ambang nol dan negatif

Jika $K=0$, $x^2<0$ tidak punya solusi, $x^2\le0$ hanya $x=0$, $x^2>0$ semua real kecuali nol, dan $x^2\ge0$ semua real. Jika $K<0$, kuadrat real selalu lebih besar dari $K$. Maka kedua relasi $<$ dan $\le$ kosong; kedua relasi $>$ dan $\ge$ seluruh real. Tidak perlu menulis akar real dari ambang negatif.

Pada persamaan $x^2=0$, satu-satunya solusi memang nol; jika $K<0$, tidak ada solusi real. Bilangan kompleks akan diperkenalkan kemudian, namun aturan urutan real tidak otomatis berlaku di sana: seandainya kompleks memiliki urutan yang kompatibel dengan operasi seperti real, $i^2$ harus nonnegatif sebab setiap kuadrat nonnegatif, tetapi $i^2=-1<0$. Ini kontradiksi. Kita baru akan mendefinisikan kompleks pada Bab 13.1.

##### 7.2 Translasi pusat dan skala

Ekspresi $(x-h)^2\le K$, $K>0$, setara $|x-h|\le r$. Secara geometris ini berarti jarak dari $x$ ke $h$ tidak melebihi $r$, sehingga $x\in[h-r,h+r]$. Contoh $(t+3)^2<10$ memberi $-3-\sqrt{10}<t<-3+\sqrt{10}$. Pusatnya -3, bukan +3. Untuk $(5x-2)^2>9$, diperoleh $5x-2<-3$ atau $5x-2>3$, jadi $x<-1/5$ atau $x>1$.

Kesalahan umum "ambil akar kedua sisi dan buang tanda mutlak" dapat diperiksa dengan contoh $x=-2$ pada $x^2<9$. Nilai ini benar, tetapi jika menyatakan hanya $0\le x<3$ kita kehilangan semua solusi negatif. Jika menyatakan $x<3$ tanpa batas bawah, kita menambahkan $x=-100$ yang salah. Tafsirkan semua solusi, bukan hanya satu tanda.

Kredit R1 hlm. 81, latihan mencari interval kuadrat lebih kecil dan lebih besar dari konstanta kuadrat sempurna dan nonsempurna; perluasan relasi tak ketat, ambang negatif/nol dan translasi dibuktikan sendiri.

#### 8. Pedoman memilih metode

Jangan sesuaikan metode dengan hasil yang diharapkan. Pilih dari bentuk proposisi awal.

- Dua nilai masing-masing diketahui dalam interval: periksa tanda sebelum mengalikan pasangan batas. Untuk tanda campuran hitung empat produk pojok.
- Membandingkan hasil bagi dengan penyebut diketahui: gunakan perkalian silang dengan syarat tanda.
- Membandingkan pangkat/akar: periksa nonnegativitas dan indeks; jangan menerapkan teorema pangkat positif pada eksponen nol/negatif.
- Menggabungkan rasio: ketahui bobot/representasi, gunakan selisih atau rerata berbobot.
- Menyelesaikan hasil bagi dengan penyebut variabel: domain terlebih dahulu, kasus tanda atau tabel tanda dengan bukti, gabungkan kasus, cek batas.
- Menyelesaikan kuadrat sederhana: identitas nilai mutlak dan periksa tanda ambang.

Untuk setiap bukti, coba katakan **di mana** setiap asumsi dipakai. Jika sebuah asumsi hilang, cari contoh penyangkal atau jelaskan perubahan rumus. Ini membangun kemampuan yang sama yang nanti dipakai ketika membaca teorema sistem persamaan, geometri, limit, dan turunan.

#### 9. Latihan bertingkat

Kerjakan semuanya tanpa membuka pembahasan. Pada soal interval, sertakan domain, semua langkah kasus, notasi dan gambar skematis. Pada soal bukti, tuliskan alasan setiap relasi.

##### A. Bukti urutan

1. Buktikan secara langsung dari $b-a>0$ bahwa $a<b$ mengakibatkan $-4a>-4b$.
2. Jika $0\le u\le v$ dan $0\le p\le q$, buktikan $up\le vq$ tanpa memakai aturan "kali kedua pasangan" sebagai premis.
3. Jika $u<v<0$ dan $p<q<0$, buktikan $up>vq$ dengan dua tahap perkalian.
4. Berikan contoh $0\le u<v$, $0\le p\le q$ sehingga $up=vq$.
5. Tentukan batas $xy$ jika $2\le x\le5$ dan $7\le y\le9$.
6. Tentukan batas $xy$ jika $-11\le x\le-4$ dan $-6\le y\le-2$.
7. Tentukan batas $xy$ jika $-4\le x\le3$ dan $-2\le y\le7$.
8. Dari $0<u<v$, buktikan $v/u>1$ serta $u/v<1$.
9. Buktikan $1/u>1/v$ jika $0<u<v$ atau $u<v<0$; berikan penyangkal jika tanda berbeda.
10. Jika $a/b\ge c/d$ dan $b,d>0$, buktikan relasi ekuivalennya pada produk silang dua arah.
11. Bandingkan $-11/13$ dan $-6/7$ tanpa desimal.
12. Bandingkan $2/(-9)$ dan $-3/10$ dengan perkalian silang; jelaskan tanda pengali.
13. Buktikan jika $0\le a<b$, maka $a^3<b^3$ dan $a^4<b^4$.
14. Tunjukkan langkah induksi bahwa $a^k<b^k$ ($0\le a<b$, $k\ge1$) mengakibatkan $a^{k+1}<b^{k+1}$.
15. Buktikan bahwa $\sqrt[5]{19}<2$ dan $\sqrt{10}>3$.
16. Berikan contoh yang menyangkal "jika $a<b$, pasti $a^2<b^2$"; jelaskan apa yang terjadi jika $a=b$.
17. Buktikan bila $0\le a<b$, akar utama orde $n\ge1$ dari $a$ lebih kecil daripada akar dari $b$.

##### B. Pecahan berbobot

18. Temukan mediant dari $4/9$ dan $5/8$, lalu verifikasi dua batas dengan perkalian silang.
19. Hitung mediant dari $-8/5$ dan $3/10$ dan verifikasi urutan.
20. Dengan $a/b<c/d$ dan $b,d>0$, buktikan $(a+c)/(b+d)<c/d$ hanya melalui perbandingan silang.
21. Dengan kondisi yang sama, buktikan $a/b<(a+rc)/(b+rd)$ untuk $r>0$.
22. Buktikan dua selisih untuk $m(r)$ nonnegatif jika $a/b\le c/d$, dan sebut kapan kesamaan.
23. Buktikan rumus $m(s)-m(r)$ dan simpulkan arah jika $s>r>0$ tetapi $a/b>c/d$.
24. Untuk $a=2,b=7,c=5,d=9$, hitung $m(1),m(4)$ dan bandingkan menggunakan silang.
25. Berikan contoh bahwa mediant bergantung pada representasi.
26. Jika kelompok punya 8/12 dan 15/40 keberhasilan, hitung rasio gabungan dan bandingkan dengan rerata biasa dua rasio.
27. Buktikan sifat batas rerata berbobot untuk dua nilai $u\le v$ dan bobot tak negatif yang jumlahnya 1. Kapan hasil tepat di $u$?

##### C. Pertidaksamaan rasional

28. Selesaikan $\frac{5x-7}{x-4}<2$.
29. Selesaikan $\frac{-4x+7}{x+3}<2$.
30. Selesaikan $\frac{-2x+9}{3x+2}>1$.
31. Selesaikan $\frac{-3x+7}{x-5}>3$.
32. Selesaikan $\frac{3x-5}{2x-7}>2$.
33. Selesaikan $\frac{7x+1}{3x-6}<4$.
34. Selesaikan $\frac{-2x+4}{-3x+9}\le1$.
35. Selesaikan $\frac{4x+5}{2x+1}\ge-2$.
36. Selesaikan $\frac{6x-12}{3x-6}\ge2$.
37. Selesaikan $\frac{6x-12}{3x-6}<2$.
38. Selesaikan $\frac{2x+9}{x-5}>2$.
39. Selesaikan $\frac{-3x+5}{x+1}\ge-3$.

##### D. Kuadrat, pangkat dan interval

40. Selesaikan $x^2<25$.
41. Selesaikan $x^2>36$.
42. Selesaikan $x^2<6$.
43. Selesaikan $x^2>15$.
44. Selesaikan $x^2\le49$.
45. Selesaikan $x^2\ge8$.
46. Selesaikan $x^2\le0$.
47. Selesaikan $x^2>0$.
48. Selesaikan $x^2<-4$.
49. Selesaikan $x^2\ge-9$.
50. Selesaikan $(x-3)^2\le12$.
51. Selesaikan $(x+5)^2>16$.
52. Selesaikan $(3x+1)^2<25$.
53. Selesaikan $(7-2x)^2\ge9$.
54. Selesaikan $x^3>27$.
55. Selesaikan $x^4\le81$.

#### 10. Pembahasan latihan

##### A. Bukti urutan

1. $b-a>0$ dan $4>0$ memberi $4(b-a)>0$. Karena $4b-4a=(-4a)-(-4b)$, definisi urutan memberi $-4a>-4b$.
2. $v q-u p=v(q-p)+p(v-u)\ge0$ karena semua faktor masing-masing tak negatif. Maka $up\le vq$. Ini sekaligus kasus ketika salah satu faktor nol.
3. Kalikan $u<v$ dengan $p<0$ menjadi $up>vp$. Kalikan $p<q$ dengan $v<0$ menjadi $vp>vq$. Transitif memberi hasil.
4. Ambil $u=2,v=3,p=q=0$. Keduanya nol walaupun $u<v$.
5. Produk nonnegatif: $14\le xy\le45$.
6. Ubah ke lawan: $4\le-x\le11$ dan $2\le-y\le6$. Maka $8\le xy=(-x)(-y)\le66$.
7. Produk pojok $8,-28,-6,21$. Minimum -28, maksimum 21. Pembuktian empat pojok menjamin batas untuk seluruh pasangan.
8. Bagi $u<v$ dengan $u>0$, hasil $1<v/u$. Bagi $u<v$ dengan $v>0$, hasil $u/v<1$.
9. Selisih $1/u-1/v=(v-u)/(uv)>0$ pada kedua kasus karena pembilang dan produk positif. Jika $u=-2,v=1$, kedua kebalikan $-1/2<1$, justru arah naik.
10. Kalikan kedua ruas dengan $bd>0$ memberi $ad\ge bc$. Membagi $bd>0$ mengembalikan proporsi semula; jadi ekuivalen.
11. Produk silang $-11\cdot7=-77$ dan $-6\cdot13=-78$. Karena $-77>-78$, hasil $-11/13>-6/7$.
12. Pengali $(-9)\cdot10=-90<0$ membalik arah. Produk silang $20$ dan $27$; $20<27$, jadi $2/(-9)>-3/10$.
13. $a^2<b^2$ dari selisih kuadrat. Maka $a^3\le ab^2<b^3$; lalu $a^4\le ab^3<b^4$, masing-masing karena $a\ge0$ dan $b^j>0$.
14. Hipotesis $a^k<b^k$. Kali $a\ge0$ memberi $a^{k+1}\le ab^k$ (ketat bila $a>0$). Kali $a<b$ dengan $b^k>0$ memberi $ab^k<b^{k+1}$. Transitif.
15. $19<2^5=32$, maka akar orde 5 naik pada nonnegatif. $10>3^2=9$, maka $\sqrt{10}>3$.
16. $-7<-3$ tetapi $49>9$. Jika $a=b$, pangkat sama; tidak mungkin mendapat relasi ketat dari kedua nilai identik.
17. Tulis $r=\sqrt[n]a$ dan $s=\sqrt[n]b$. Bila $r\ge s$, monotonisitas pangkat pada nonnegatif memberi $a=r^n\ge s^n=b$, kontradiksi. Jadi $r<s$.

##### B. Pecahan berbobot

18. $m=9/17$. Batas kiri memakai $4\cdot17=68<9\cdot9=81$; batas kanan $9\cdot8=72<5\cdot17=85$.
19. $m=(-8+3)/(5+10)=-5/15=-1/3$. $-8/5<-1/3$ karena $-24<-5$; $-1/3<3/10$ karena $-10<9$.
20. $a/b<c/d\iff ad<bc$. Tambah $cd$ sehingga $(a+c)d<c(b+d)$. Karena semua penyebut yang dipakai positif, membagi dengan $d(b+d)$ membuktikan $(a+c)/(b+d)<c/d$.
21. $ad<bc$; kalikan $r>0$ memberi $ard<brc$. Tambah $ab$: $a(b+rd)<b(a+rc)$. Bagi pengali positif $b(b+rd)$.
22. $m(r)-a/b=r(bc-ad)/[b(b+rd)]$ dan $c/d-m(r)=(bc-ad)/[d(b+rd)]$. Keduanya $\ge0$ karena $bc-ad\ge0$ dan $r>0$. Jika kedua rasio awal setara, pembilang nol; sebaliknya kesamaan salah satu selisih dengan $r>0$ memaksa $bc=ad$.
23. Selisih $(s-r)(bc-ad)/[(b+sd)(b+rd)]$. Dari asumsi rasio pertama lebih besar, $ad>bc$. Suku $s-r$ positif, penyebut positif, jadi selisih negatif dan $m(s)<m(r)$.
24. $m(1)=7/16$ dan $m(4)=22/43$. Silang $7\cdot43=301<22\cdot16=352$, jadi $m(1)<m(4)$.
25. Misalnya $2/3$ dan $4/5$ memberi $6/8=3/4$; menulis pertama sebagai $20/30$ memberi $24/35$. Keduanya antara dua nilai awal, hasilnya berbeda.
26. Gabungan $(8+15)/(12+40)=23/52$. Rerata biasa $(2/3+3/8)/2=25/48$. Bandingkan $23\cdot48=1104<25\cdot52=1300$, jadi rasio gabungan lebih kecil: kelompok yang rasio keberhasilannya lebih kecil memiliki lebih banyak pengamatan.
27. $\alpha u+\beta v-u=\beta(v-u)\ge0$ dan $v-(\alpha u+\beta v)=\alpha(v-u)\ge0$ karena $\alpha+\beta=1$. Hasil tepat $u$ iff $\beta=0$ atau $u=v$.

##### C. Pertidaksamaan rasional

28. Domain $x\ne4$. Kurangi 2 pada kedua ruas: $\frac{3x+1}{x-4}<0$. Nol pembilang $-1/3$; tandanya ditentukan dari koefisien 3 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-1/3)$: positif; $(-1/3,4)$: negatif; $(4,\infty)$: positif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-1/3,4)$.
29. Domain $x\ne-3$. Kurangi 2 pada kedua ruas: $\frac{-6x+1}{x+3}<0$. Nol pembilang $1/6$; tandanya ditentukan dari koefisien -6 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-3)$: negatif; $(-3,1/6)$: positif; $(1/6,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-\infty,-3)\cup(1/6,\infty)$.
30. Domain $x\ne-2/3$. Kurangi 1 pada kedua ruas: $\frac{-5x+7}{3x+2}>0$. Nol pembilang $7/5$; tandanya ditentukan dari koefisien -5 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-2/3)$: negatif; $(-2/3,7/5)$: positif; $(7/5,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-2/3,7/5)$.
31. Domain $x\ne5$. Kurangi 3 pada kedua ruas: $\frac{-6x+22}{x-5}>0$. Nol pembilang $11/3$; tandanya ditentukan dari koefisien -6 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,11/3)$: negatif; $(11/3,5)$: positif; $(5,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(11/3,5)$.
32. Domain $x\ne7/2$. Kurangi 2 pada kedua ruas: $\frac{-x+9}{2x-7}>0$. Nol pembilang $9$; tandanya ditentukan dari koefisien -1 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,7/2)$: negatif; $(7/2,9)$: positif; $(9,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(7/2,9)$.
33. Domain $x\ne2$. Kurangi 4 pada kedua ruas: $\frac{-5x+25}{3x-6}<0$. Nol pembilang $5$; tandanya ditentukan dari koefisien -5 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,2)$: negatif; $(2,5)$: positif; $(5,\infty)$: negatif. Nol pembilang tidak termasuk karena tanda ketat. Jadi $S=(-\infty,2)\cup(5,\infty)$.
34. Domain $x\ne3$. Kurangi 1 pada kedua ruas: $\frac{x-5}{-3x+9}\le0$. Nol pembilang $5$; tandanya ditentukan dari koefisien 1 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,3)$: negatif; $(3,5)$: positif; $(5,\infty)$: negatif. Nol pembilang termasuk karena penyebutnya tidak nol. Jadi $S=(-\infty,3)\cup[5,\infty)$.
35. Domain $x\ne-1/2$. Tambah 2 pada kedua ruas: $\frac{8x+7}{2x+1}\ge0$. Nol pembilang $-7/8$; tandanya ditentukan dari koefisien 8 dan posisi terhadap nol pembilang. Tanda hasil bagi: $(-\infty,-7/8)$: positif; $(-7/8,-1/2)$: negatif; $(-1/2,\infty)$: positif. Nol pembilang termasuk karena penyebutnya tidak nol. Jadi $S=(-\infty,-7/8]\cup(-1/2,\infty)$.
36. Domain $x\ne2$. Kurangi 2 pada kedua ruas: $\frac{0}{3x-6}\ge0$. Pembilang identik nol pada domain. Tanda hasil bagi: $(-\infty,2)$: nol; $(2,\infty)$: nol. Titik penyebut nol tetap terlarang. Jadi $S=(-\infty,2)\cup(2,\infty)$.
37. Domain $x\ne2$. Kurangi 2 pada kedua ruas: $\frac{0}{3x-6}<0$. Pembilang identik nol pada domain. Tanda hasil bagi: $(-\infty,2)$: nol; $(2,\infty)$: nol. Titik penyebut nol tetap terlarang. Jadi $S=\varnothing$.
38. Domain $x\ne5$. Kurangi 2 pada kedua ruas: $\frac{19}{x-5}>0$. Pembilang konstan positif. Tanda hasil bagi: $(-\infty,5)$: negatif; $(5,\infty)$: positif. Titik penyebut nol tetap terlarang. Jadi $S=(5,\infty)$.
39. Domain $x\ne-1$. Tambah 3 pada kedua ruas: $\frac{8}{x+1}\ge0$. Pembilang konstan positif. Tanda hasil bagi: $(-\infty,-1)$: negatif; $(-1,\infty)$: positif. Titik penyebut nol tetap terlarang. Jadi $S=(-1,\infty)$.

##### D. Kuadrat, pangkat dan interval

40. Karena $5^2=25$, $|x|<5$. Jadi $(-5,5)$.
41. $|x|>6$. Jadi $(-\infty,-6)\cup(6,\infty)$.
42. $|x|<\sqrt6$. Jadi $(-\sqrt6,\sqrt6)$.
43. $|x|>\sqrt{15}$. Jadi $(-\infty,-\sqrt{15})\cup(\sqrt{15},\infty)$.
44. $|x|\le7$. Jadi $[-7,7]$.
45. $|x|\ge\sqrt8$. Jadi $(-\infty,-\sqrt8]\cup[\sqrt8,\infty)$.
46. Kuadrat tidak negatif dan nol tepat saat $x=0$. Jadi $\{0\}$.
47. Semua real nonnol: $(-\infty,0)\cup(0,\infty)$.
48. Kuadrat real tidak negatif, sehingga $\varnothing$.
49. Kuadrat selalu nonnegatif, jadi $\mathbb R$.
50. $-\sqrt{12}\le x-3\le\sqrt{12}$; tambah 3 menjadi $[3-\sqrt{12},3+\sqrt{12}]$.
51. $x+5<-4$ atau $x+5>4$, jadi $(-\infty,-9)\cup(-1,\infty)$.
52. $-5<3x+1<5\iff-6<3x<4\iff -2<x<4/3$. Jadi $(-2,4/3)$.
53. $7-2x\le-3$ atau $7-2x\ge3$. Bagi faktor negatif setelah kurangi 7: $x\ge5$ atau $x\le2$. Jadi $(-\infty,2]\cup[5,\infty)$.
54. Pangkat ganjil naik ketat pada real. $27=3^3$ maka $x>3$, yaitu $(3,\infty)$.
55. $x^4=|x|^4$ dan $3^4=81$. Karena pangkat naik pada nonnegatif, $|x|\le3$. Jadi $[-3,3]$.

#### 11. Evaluasi penguasaan tanpa kunci

1. Buktikan ketaksamaan produk untuk dua pasangan nonnegatif dan nyatakan syarat bagi hasil ketat.
2. Buktikan produk negatif-negatif untuk dua pasangan yang masing-masing berurutan ketat negatif.
3. Tentukan batas hasil kali bila $u\in[-6,1]$ dan $v\in[-2,8]$. Buktikan keabsahan batas untuk seluruh pasangan.
4. Buktikan hukum invers positif dan berikan penyangkal bagi perluasannya melintasi nol.
5. Bandingkan $-9/17$ dengan $-7/13$ tanpa desimal.
6. Buktikan ekuivalensi perbandingan silang untuk penyebut berlawanan tanda.
7. Buktikan kenaikan pangkat positif integer pada nonnegatif dengan menyatakannya sebagai induksi.
8. Buktikan monotonisitas akar utama dari hasil nomor 7, bukan mengasumsikannya.
9. Buktikan batas mediant ketika penyebut positif dan rasio asal ketat. Jelaskan alasan kedua penyebut perlu diperiksa.
10. Untuk $m(r)=(a+rc)/(b+rd)$, buktikan identitas selisih $m(s)-m(r)$ dan arah perubahan pada tiga kemungkinan hubungan rasio.
11. Gunakan rerata berbobot untuk menjelaskan mengapa duplikasi jumlah pengamatan dalam salah satu kelompok mengubah rasio gabungan.
12. Selesaikan $(5x-8)/(x+2)<2$ dengan kasus tanda, gambar solusi.
13. Selesaikan $(3-2t)/(4t-5)\ge-1$ dengan tabel tanda; periksa titik domain yang dikeluarkan.
14. Selesaikan $(8y+16)/(y+2)\le8$ termasuk pengecualian domain.
15. Selesaikan $x^2<13$ dan $x^2\ge13$, bandingkan ujung dan arah arsiran.
16. Selesaikan $(2t+5)^2\le7$.
17. Klasifikasikan solusi $x^2\mathrel{\square}K$ untuk seluruh empat simbol bila $K=0$ dan bila $K<0$.
18. Jelaskan letak kesalahan pada "karena $u<v$ maka $1/u>1/v$" tanpa asumsi lain. Nyatakan dan buktikan versi yang sah.
19. Buktikan $2<\sqrt 5<23/10$ menggunakan pangkat, bukan pendekatan kalkulator.
20. Bentuk satu pertidaksamaan rasional dengan penyebut linear yang solusi benarnya dua sinar; buktikan bahwa hasil tersebut tepat.

Target 17/20; khusus nomor 1–4, 7–10, 12–14 dan 17 mesti dapat dijelaskan alasan dan domain. Jika jawaban interval terasa mudah tetapi pembuktian mediant atau syarat pangkat masih belum konsisten, ulangi §2–5. Tidak ada kewajiban berpindah ke bab berikut sebelum dapat mengapa metode bekerja.

#### 12. Ringkasan audit sumber

Bersama [Bagian A](books/basic-math/ch02-02-inequalities.md), kita sekarang mencakup R1 Bab 3 §4 secara lengkap pada taraf sumber: definisi urutan melalui kepositifan dan garis, tiga hukum urutan dan bukti, penambahan/pengurangan, produk pasangan positif/negatif, invers dan perbandingan silang dua arah, kuadrat/pangkat/akar, mediant dan dua versi pembobotan positif, seluruh bentuk interval, solusi pertidaksamaan linear/rasional melalui tanda penyebut, dan solusi kuadrat untuk ambang bilangan kuadrat maupun bukan kuadrat. Bukti dan variasi latihan dibuat ulang. Evaluasi memeriksa kemampuan menurunkan aturan dan menangani kasus batas. Tidak ada klaim bahwa persamaan kuadrat umum, faktorisasi atau seluruh teori akar telah diselesaikan; sesi berikutnya Bab 2.3 melengkapi pangkat dan notasi ilmiah.

### Bab 2.3 A — Eksponen, basis, pengelompokan, produk dan hasil bagi pangkat

#### 1. Mengapa kita memerlukan bahasa pangkat?

Sebuah ruangan hipotetis menggunakan ubin berbentuk persegi dengan panjang sisi 42 cm. Jika kita menghitung luas satu ubin, kita mengalikan 42 cm dengan 42 cm. Sebuah kotak berbentuk kubus dengan panjang rusuk 42 cm memiliki volume yang dihitung dengan tiga faktor 42 cm. Kedua perhitungan mempunyai faktor yang diulang, tetapi jumlah pengulangannya berbeda.

Untuk kasus pertama kita menulis $42^2$; untuk kedua kita menulis $42^3$. Sketsa konseptual berikut memperlihatkan panjang sisi $s$ pada persegi dan tiga arah rusuk $s$ pada kubus. Luasnya $s\cdot s$, volumenya $s\cdot s\cdot s$.

```text
  +-------+          +-------+
  |       |         /       /|
  |       | s      +-------+ |
  |       |        |       | | s
  +-------+        |       |/ 
      s            +-------+
                       s
```

Pangkat bukan sekadar cara menyingkat tulisan, sebab kita dapat menalar terhadap **berapa kali** sejumlah faktor muncul sebelum menghitung nilai numeriknya. Ini menjadi dasar faktorisasi aljabar, pengembangan polinomial dan metode untuk menuliskan bilangan yang sangat besar atau kecil.

Bayangkan suatu kotak berisi tiga kotak kecil, masing-masing berisi tiga kotak lagi, sampai empat lapis. Kita tidak perlu membuat daftar seluruh objek. Jika setiap kotak pada lapisan tertentu memuat tepat tiga anak pada lapisan berikut dan kita menghitung hanya lapisan terdalam, maka jumlah objek adalah $3\cdot3\cdot3\cdot3=3^4=81$. Jika kita ingin menghitung semua kotak sepanjang hierarki, hasilnya berbeda. Jadi model mengatur apa yang dimaksud pengulangan, dan notasi hanya menyatakan hasil perkalian yang sudah diputuskan.

**Status epistemologis:** banyaknya kotak pada setiap tingkat dan ukuran ubin adalah asumsi contoh hipotetis. Rumus luas dan volume konkret yang memotivasi pangkat akan dijelaskan dengan bukti geometri. Hukum pangkat yang akan kita buktikan sekarang tidak bergantung pada pengukuran: ia berasal dari definisi perkalian berulang dan hukum operasi bilangan real.

Tujuan:

- membaca basis, eksponen, pangkat dan koefisien dari notasi;
- mengubah perkalian berulang menjadi notasi pangkat dan melakukan kebalikannya tanpa mengubah cakupan basis;
- memahami tanda negatif, cakupan kurung, dan urutan operasi termasuk pecahan serta pangkat bertingkat;
- membuktikan dan memakai hukum perkalian dan pembagian pangkat berbasis sama;
- menjelaskan mengapa eksponen nol perlu didefinisikan dengan cara tertentu, serta mengapa basis nol wajib diperiksa;
- menyederhanakan produk dan hasil bagi dengan beberapa basis, koefisien bilangan bulat/rasional dan basis berupa kelompok ekspresi atau indeks simbolis.

Prasyarat utama: [Bab 0.2](books/basic-math/ch00-02-arithmetic.md), [1.1](books/basic-math/ch01-01-language.md), [1.2](books/basic-math/ch01-02-operation-laws.md), [2.1 B](books/basic-math/ch02-01b-laws.md), [2.1 C](books/basic-math/ch02-01c-signed.md), [2.2 B](books/basic-math/ch02-02b-order-proofs.md). Bila masih sulit membedakan faktor dari suku, ulangi Bab 1.1.

Kredit: [R2 Ellis–Burzynski, Elementary Algebra, §2.5 hlm. 71–79 (hingga sebelum §2.6), §2.6 hlm. 79–88 (hingga sebelum §2.7)](REFERENCES.md#r2), seluruh definisi, contoh, latihan dan review. [R1 Serge Lang, Basic Mathematics, Bab 3 §3 hlm. 70–74](REFERENCES.md#r1) dibaca utuh. Bagian ini membahas definisi pangkat integer positif dan mulai menurunkan kondisi eksponen nol/negatif; bagian lanjutan akan menuntaskan aturan pangkat majemuk, eksponen negatif, akar, pangkat rasional dan notasi ilmiah. Materi eksponen irasional pada taraf R1 akan diterangkan sebagai perluasan yang tidak dibangun dari perkalian berulang secara langsung. Semua ilustrasi dan latihan dibuat sendiri.

#### 2. Kartu istilah dan definisi pangkat positif

| Istilah | Etimologi | Makna teknis |
|---|---|---|
| *Base*, basis | Latin *basis*, dari Yunani yang berarti landasan (H6). | Pada $b^n$, $b$ adalah seluruh objek yang dipangkatkan. Pada $7x^2$, basis pangkat adalah $x$, bukan $7x$. |
| *Exponent*, eksponen | Latin *exponere*, meletakkan atau menyatakan ke luar, dari *ex-* dan *ponere* (H6). | Pada pangkat integer positif, angka yang menghitung banyak kemunculan faktor identik. $n$ bukan pengali dari $b$ kecuali kebetulan nilainya sama. |
| *Power*, pangkat | Bahasa Prancis lama yang berakar pada Latin *posse*, mampu (H6). | Nilai/ekspresi hasil pemangkatan, misalnya $5^3=125$. Dalam pemakaian sehari-hari kata pangkat kadang menyebut indeks; kita akan membedakan basis, eksponen dan hasil. |
| *Superscript*, tulisan atas | Latin *superscriptus*, dari *superscribere*, menulis di atas. | Karakter kecil yang ditulis di bagian atas kanan, seperti 4 pada $x^4$. Tidak semua superscript berarti eksponen, tergantung konteks notasi. |
| *Squared*, kuadrat | Kata square berkaitan dengan Latin *quadrare*, membuat persegi (H6). | Pangkat dua, misalnya $t^2$. Geometri persegi panjang sisi sama memberi motivasi, tetapi bilangan basis negatif juga dapat dikuadratkan sebagai operasi aljabar. |
| *Cubed*, kubik/pangkat tiga | Yunani *kybos*, kubus/dadu (H6). | Pangkat tiga, misal $(-2)^3=-8$; sebuah volume nyata tidak dimodelkan dengan panjang negatif. |
| *Parenthesis*, kurung biasa | Yunani *parentithenai*, menyisipkan, lewat Latin Akhir. | Tanda $(\ )$ yang mengelompokkan ekspresi menjadi satu objek dalam konteks operasi. $(3x)^2$ berbeda dengan $3x^2$. |
| *Bracket*, kurung siku | Asal yang diduga dari bahasa Prancis Pertengahan *braguette*, terkait bentuk penyangga; riwayat tidak sepasti kata lain. | $[\ ]$ untuk pengelompokan dalam ekspresi; konteks interval adalah penggunaan notasi lain. |
| *Precedence*, prioritas operasi | *Precedent* dengan akhiran *-ence*; akar Latin *praecedere*, bergerak lebih dahulu. | Konvensi membaca struktur ketika kurung tidak ditulis. Tidak membenarkan mengubah $a+b$ menjadi faktor. |
| *Product*, hasil kali | Latin *productus*, membawa ke depan (H6). | Hasil dari perkalian, misalnya $2\cdot 3$. Beda dengan suku dalam sebuah jumlah. |
| *Quotient*, hasil bagi | Latin *quotiens*, berapa kali (H6). | $a/b$ pada penyebut nonnol, bukan sekadar simbol tanpa syarat. |
| *Monomial*, monomial/suku tunggal | Gabungan unsur *mon-* (satu) dengan *-nomial* dari binomial. | Untuk polinomial biasa, satu hasil kali koefisien dengan pangkat integer nonnegatif dari peubah, misalnya $-3x^2y^4$. $x+2$ bukan monomial. |

Kredit istilah: [H6](REFERENCES.md#h6) untuk basis, pangkat, eksponen, square/cube serta istilah perkalian/pembagian; [H19](REFERENCES.md#h19) untuk superscript, parenthesis, bracket, precedence, recur dan monomial. Makna matematis didasarkan definisi dalam bagian ini dan R2 hlm. 71–74, 79–80; bukan disimpulkan hanya dari asal kata.

##### 2.1 Definisi yang dapat digunakan tanpa ambiguitas

Ambil real $a$ dan bilangan bulat positif $n$. Definisikan

```math
a^n=\underbrace{a\cdot a\cdots a}_{n\text{ faktor}},
\qquad n=1,2,3,\ldots.
```

Definisi rekursif yang ekuivalen: $a^1=a$ dan $a^{n+1}=a^n a$ untuk setiap $n\ge1$. Dengan kata lain, ketika eksponen bertambah 1, kita menyisipkan tepat satu faktor $a$ lagi ke hasil kali yang telah diketahui. Istilah rekursif (*recursive*, dari Latin *recurrere*, kembali/berlari balik; H19) menunjuk aturan yang menentukan nilai tahap berikut dari tahap sebelumnya; ini berbeda dari menduga pola hanya dari beberapa contoh. Definisi konsisten dengan sifat asosiatif perkalian, sehingga letak kurung selama seluruh operasi adalah perkalian tidak mengubah nilai.

Dalam R2 konvensi *natural number* untuk eksponen di tahap awal berarti 1, 2, 3, dan seterusnya. Karena dalam buku ini kita juga memakai konvensi nol sebagai bilangan asli di beberapa konteks, agar tidak membingungkan syarat di sini ditulis eksplisit $n\in\mathbb Z_{>0}$. Nol sebagai eksponen akan menjadi perluasan definisi tersendiri, bukan menghitung sejumlah faktor dengan cara yang belum didefinisikan.

Contoh $6^4=6\cdot6\cdot6\cdot6=1296$. Bukan $6\cdot4=24$ atau $6+6+6+6=24$. Perkalian bilangan asli dapat menggambarkan penjumlahan berulang, sedangkan pangkat integer positif menggambarkan perkalian berulang. Dua tingkat operasi itu harus dipisahkan.

Jika tiga faktor semuanya $u-5$, produk $(u-5)(u-5)(u-5)=(u-5)^3$. Faktor tidak harus angka yang kecil. Ekspresi dalam kurung, misalnya $u-5$, menjadi **satu** faktor untuk setiap pengulangan.

Suatu hasil kali dapat memuat beberapa macam faktor yang masing-masing berulang, atau faktor yang hanya muncul satu kali. Misal $2\cdot2\cdot3\cdot q\cdot q\cdot q\cdot(s+1)(s+1)=2^2\cdot3\cdot q^3(s+1)^2$. Faktor $3$ muncul sekali, jadi $3^1$ boleh tetapi biasanya tidak perlu ditulis. Tidak benar bahwa hasil kali yang bukan pengulangan satu basis harus berisi semua faktor berbeda. Contoh tersebut memiliki campuran faktor berbeda dan berulang. Kita mengelompokkan tiap jenis faktor sesuai hukum komutatif dan asosiatif pada real.

##### 2.2 Membaca pangkat dalam kalimat

- "$b$ pangkat sembilan" menjadi $b^9$.
- "$x$ kuadrat ditambah $y$ pangkat tiga" menjadi $x^2+y^3$.
- "Enam kali kuadrat dari selisih $x$ dan empat" menjadi $6(x-4)^2$.
- "Kuadrat dari enam kali selisih $x$ dan empat" menjadi $[6(x-4)]^2$.
- "Pangkat tiga jumlah dua bilangan $a,b$ dikurangi pangkat lima selisihnya" menjadi $(a+b)^3-(a-b)^5$.

Bagaimana membedakan dua kalimat yang hampir sama? Temukan objek yang dipangkatkan sebelum menulis superscript. Kata "kuadrat dari" biasanya menunjuk ekspresi yang mengikuti frasa itu secara lengkap. Bila bahasa alami ambigu, gunakan kurung untuk menegaskan maksud.

Kredit: R2 §2.5.2–2.5.9 hlm. 71–74, latihan verbal dan pengulangan hlm. 76–78; R1 §3 hlm. 70–71.

#### 3. Lingkup basis: kurung bukan dekorasi

Tiga tulisan di bawah tampak mirip tetapi merujuk tiga hal berbeda.

```math
5x^3,\qquad (5x)^3,\qquad 5^3x.
```

Tulisan pertama mempunyai koefisien 5 dan basis pangkat $x$. Ekspansi tanpa eksponen: $5xxx$. Tulisan kedua punya satu basis $5x$, sehingga ekspansinya $(5x)(5x)(5x)$; dengan mengelompokkan angka dan peubah hasilnya $125xxx$. Tulisan ketiga mempangkatkan 5, bukan $x$, sehingga $5\cdot5\cdot5\cdot x=125x$. Jika $x=2$, ketiganya masing-masing 40, 1000 dan 250. Perbedaan bukan kesalahan pembulatan, melainkan struktur yang berbeda.

Gunakan diagram baca ini:

```text
   5 x^3       multiply(5, power(x,3))
  (5 x)^3      power(multiply(5,x),3)
   5^3 x       multiply(power(5,3),x)
```

Kata dalam diagram menunjukkan susunan operasi saja, bukan sintaks bahasa pemrograman yang harus dipelajari. Kita akan menggunakan bentuk matematika standar sepanjang buku.

##### 3.1 Tanda minus dan nilai nol

Pada konvensi aljabar biasa, $-4^2$ berarti $-(4^2)=-16$, bukan $(-4)^2$. Jika minus adalah bagian dari basis, tulis $(-4)^2=16$. Pada pangkat ganjil, keduanya bisa kebetulan sama: $-4^3=-64$ dan $(-4)^3=-64$, tetapi kedua ekspresi tetap mempunyai struktur berbeda. Untuk $n$ integer positif, $(-a)^n$ sama dengan $a^n$ jika $n$ genap dan $-a^n$ jika $n$ ganjil; buktinya membentuk pasangan faktor $-1$.

Bila $a=0$, $0^n=0$ untuk $n\ge1$. Bila $a\ne0$, $a^n\ne0$, sebab produk berhingga faktor nonnol dalam real nonnol. Kita akan memerlukan fakta ini ketika membagi dengan pangkat. Ingat: $0^2=0$ tidak berarti $0^0=0$ atau $0^{-2}=0$. Dua tulisan terakhir belum mendapatkan definisi yang sah dari aturan ini.

##### 3.2 Menemukan penyangkal dan kapan kesamaan benar

Pernyataan "$(4t)^2=4t^2$ untuk semua real $t$" salah. Untuk satu penyangkal, pilih $t=1$: $16\ne4$. Pengujian satu nilai dapat **menyangkal** klaim universal; untuk membuktikan kesamaan selalu berlaku, kita memerlukan alasan simbolis.

Kapan sebenarnya persamaan itu benar?

```math
(4t)^2=4t^2
\iff16t^2=4t^2
\iff12t^2=0
\iff t^2=0
\iff t=0.
```

Tidak membagi dengan $t^2$ pada awal, sebab kita mungkin membuang solusi $t=0$. Untuk konstanta umum $k$, $(kt)^2=kt^2$ berarti $k(k-1)t^2=0$. Jika $k=0$ atau $k=1$, semua $t$ memenuhi. Bila $k$ lain, hanya $t=0$. Kita melihat struktur aljabar dan kasus nol bersama-sama.

Contoh kekeliruan lain: $(u+v)^2=u^2+v^2$. Distribusikan:

```math
(u+v)(u+v)=u^2+uv+vu+v^2=u^2+2uv+v^2.
```

Identitas salah tadi hanya benar ketika $2uv=0$, yaitu $u=0$ atau $v=0$. Penyangkal $u=2,v=-1$ memberi $1$ di kiri dan $5$ di kanan. Pangkat dari **hasil kali** memang dapat disebar (kita akan membuktikan secara umum di 2.3 B), tetapi pangkat dari **jumlah** tidak memiliki aturan yang sama. Perbedaan ini penting ketika memfaktorkan polinomial nanti.

##### 3.3 Memperluas notasi hingga setiap faktor tampak

Tulis $(4a^2b^3)^2$ tanpa satu pun eksponen: $(4aabbb)(4aabbb)$. Kurung luar berarti ulang **semua** faktor, sedangkan pangkat dalam menunjukkan pengulangan faktor di dalam. Jangan menulis $4aabbb\cdot4$ karena faktor lainnya hanya muncul sekali; jangan pula mengembangkan jumlah seperti $(a+3)^2$ langsung ke $a^2+3^2$.

Untuk $(p^2-q)^3(p+q^2)^2$, satu ekspansi tanpa eksponen ialah

```math
(pp-q)(pp-q)(pp-q)(p+qq)(p+qq).
```

Tidak perlu mendistribusikan seluruh hasil kali menjadi penjumlahan karena tugas semata menghilangkan notasi eksponen. Jika tugas meminta ekspansi polinomial, barulah distribusi lebih lanjut diperlukan. Selalu identifikasi operasi yang diminta.

Kredit: R2 §2.5.5–2.5.8 hlm. 73–74, latihan cakupan basis, penyangkal dan kondisi kesamaan hlm. 77–78; R1 Bab 3 §3 hlm. 70.

#### 4. Urutan operasi yang melibatkan eksponen

Dalam [Bab 1.4](books/basic-math/ch01-04-logic.md) dan [Bab 2.1 C](books/basic-math/ch02-01c-signed.md), kita sudah mempelajari bahwa kurung dan garis pecahan membantu mengungkap struktur. Pangkat menambah satu tingkat operasi. Konvensi yang dipakai di buku ini:

1. Tentukan pengelompokan terdalam, termasuk pembilang dan penyebut yang dipisahkan garis pecahan.
2. Evaluasi pangkat sebelum perkalian atau pembagian biasa, dan sebelum tanda minus di luar basis.
3. Lakukan perkalian dan pembagian yang berada pada tingkat pengelompokan yang sama dari kiri ke kanan.
4. Lakukan penjumlahan dan pengurangan yang berada pada tingkat sama dari kiri ke kanan.

Untuk pangkat terpisah seperti $2^3+4^2$, kita boleh menghitung pangkat dari kiri ke kanan, tetapi tidak wajib jika keduanya independen. Untuk pangkat tersusun tanpa kurung, buku ini mengikuti konvensi pengelompokan ke kanan, $a^{b^c}=a^{(b^c)}$, bukan $(a^b)^c$. Ini berbeda dari rantai pembagian biasa yang dikaitkan ke kiri. Jika perangkat lunak menggunakan konvensi berbeda, tulis kurung eksplisit. Kita tidak perlu menghafal akronim untuk menebak prioritas: cari operasi yang argumennya sudah diketahui.

##### 4.1 Contoh operasi campuran

Hitung $7^2+4\cdot(3+5)-2^3$.

```math
7^2+4\cdot(3+5)-2^3
=49+4\cdot8-8
=49+32-8=73.
```

Selesaikan kurung $3+5$ terlebih dahulu. Pangkat 49 dan 8 bisa dihitung sebagai bagian terpisah. Perkalian 4 dan 8 dilakukan sebelum penjumlahan.

Hitung $18-24\div3\cdot2+3^2$.

```math
18-(24\div3)\cdot2+9=18-16+9=11.
```

Pembagian dan perkalian mempunyai tingkat sama. Jangan mengubah $24\div3\cdot2$ menjadi $24/(3\cdot2)=4$. Kecuali ada kurung, konvensi kiri-ke-kanan memberi $(24/3)\cdot2=16$.

Hitung $[2(3+1)^2]^3$.

Dalam kurung biasa $3+1=4$. $4^2=16$. Dalam kurung siku, $2\cdot16=32$. Baru pangkat luar: $32^3=32768$. Menyelesaikan pangkat luar sebelum memahami seluruh basis membuat kesalahan yang sulit dilacak.

##### 4.2 Garis pecahan punya fungsi pengelompokan

Hitung

```math
\frac{3^2+2(5-1)}{2^3+1}+\frac{4^2-7}{3^2}.
```

Pecahan kiri: pembilang $9+2\cdot4=17$, penyebut $8+1=9$. Pecahan kanan: pembilang $16-7=9$, penyebut $9$. Setelah keduanya dihitung, hasil $17/9+1=26/9$. Jangan membagi salah satu suku pembilang saja dengan penyebut.

Sebelum membagi, cek penyebut. Ekspresi $\frac{5^2-3}{2^4-4^2}$ tak terdefinisi karena penyebut $16-16=0$. Tidak bisa diselamatkan dengan mengubah urutan operasi atau menulis 0 sebagai hasil. Syarat ini berlaku untuk pembilang nol juga.

Contoh lebih bertingkat:

```math
\frac{[3(2^2+1)]^2-5^3}{2^3+2}-\frac{(-3)^3+35}{2^2}.
```

Kurung kecil pertama $2^2+1=5$ sehingga $[3\cdot5]^2=225$. $5^3=125$, maka pembilang pertama 100, penyebut 10, pecahan pertama 10. Pembilang kedua $-27+35=8$, penyebut 4, pecahan kedua 2. Hasil $10-2=8$. Ini dapat dihitung sebagai dua masalah kecil, bukan satu baris yang penuh simbol.

##### 4.3 Basis pecahan dan desimal

Hitung $(3/5)^3= (3/5)(3/5)(3/5)=27/125$. Tetapi $3/5^3=3/125$ sebab yang dipangkatkan hanya 5. Pada $(0.3)^3$, gunakan pecahan eksak $3/10$, hasil $27/1000=0.027$. Jika menulis $3(0.1)^3$, hasil $3/1000=0.003$. Cakupan basis menentukan koefisien numerik.

Untuk $2^{3^2}=2^9=512$, sedangkan $(2^3)^2=8^2=64$. Pangkat bertingkat adalah contoh nyata mengapa tanda kurung terbaik ketika pembaca bisa menafsirkan struktur dengan dua cara. Bukan seluruh ekspresi pangkat dapat dikerjakan kiri-ke-kanan.

Kredit: R2 §2.5.10–2.5.14 hlm. 74–79, termasuk ragam latihan pengelompokan, pembagian, desimal/pecahan dan review. Konvensi pangkat bertingkat dituliskan eksplisit sebagai pengembangan notasi Math-Machine; sumber memperkenalkan urutan pangkat sebelum kali/bagi.

#### 5. Hukum produk: alasan untuk menjumlahkan eksponen

##### 5.1 Bukti untuk satu basis identik

Ambil real $a$ dan integer positif $m,n$. Kita punya

```math
a^m a^n =
\underbrace{a\cdots a}_{m\text{ faktor}}\,
\underbrace{a\cdots a}_{n\text{ faktor}}.
```

Seluruh ekspresi adalah satu hasil kali. Asosiativitas memungkinkan dua kelompok faktor dilebur tanpa mengubah hasil. Sekarang jumlah faktor identik adalah $m+n$. Menurut definisi pangkat, hasilnya

```math
a^m a^n=a^{m+n}.
```

Ini bukan hukum bahwa semua eksponen yang terlihat dapat dijumlahkan. Syarat penting: basis sama, operasi utama perkalian, dan saat ini eksponen integer positif. Bukti tidak membutuhkan $a>0$ atau $a\ne0$ pada tahap tersebut; jika $a=0$, kedua sisi nol karena eksponen positif.

Contoh $x^7 x^3=x^{10}$; $(p-6)^4(p-6)^5=(p-6)^9$. Basis kedua adalah ekspresi dalam kurung yang identik, tidak perlu mendistribusikan atau menghitung nilainya. Untuk $x^{n+1}x^{m+2}$ dengan $m,n$ integer positif, kita menjumlahkan **seluruh** ekspresi eksponen:

```math
x^{(n+1)+(m+2)}=x^{n+m+3}.
```

Ini masih sah walaupun $m,n$ tidak diketahui tepat. Jika ditulis $x^{n+m}+3$, angka 3 keluar sebagai suku tambahan, yang bukan hasil operasi tadi.

Dalam sumber juga ada latihan yang memakai bentuk simbol arbitrer sebagai basis atau eksponen. Misalnya saya nyatakan $\square$ dan $\triangle$ melambangkan integer positif (bukan operasi). Maka $a^{\square}a^{\triangle}=a^{\square+\triangle}$. Jika yang dipakai sebagai basis adalah objek simbolis yang nilainya suatu real $B$, tetap berlaku $B^3B^4=B^7$. Simbol hanya nama; pembuktian tidak mengandalkan bentuk huruf. Jika tanda itu belum memiliki domain integer positif, aturan yang telah dibuktikan tidak otomatis berlaku.

##### 5.2 Banyak basis dan koefisien

Sederhanakan $(6x^2y^4)(-3xy^5)(2x^3)$. Kita boleh memindahkan faktor real menggunakan komutativitas dan memasangnya kembali menggunakan asosiativitas:

```math
(6\cdot(-3)\cdot2)\,(x^2 x x^3)\,(y^4y^5)
=-36x^{2+1+3}y^{4+5}
=-36x^6y^9.
```

Jangan memasukkan 6, -3 atau 2 sebagai eksponen. Mereka adalah koefisien, faktor numerik yang dikalikan biasa. Jangan menggabungkan $x^6y^9$ menjadi $(xy)^{15}$ karena basis berbeda. Jika suatu ekspresi memiliki basis sama dan bukan peubah tunggal, seperti $(6(a+1)^3)\cdot(5(a+1)^2)$, hasilnya $30(a+1)^5$. Kita belum perlu mengembangkan $(a+1)^5$.

Untuk koefisien rasional:

```math
\left(\frac78 a^2 b\right)\left(-\frac{12}{21}a b^5\right)
=\left(-\frac{84}{168}\right)a^3b^6
=-\frac12 a^3b^6.
```

Kita menyederhanakan koefisien terlebih dahulu dengan aritmetika pecahan; hukum eksponen mengurus pengulangan tiap basis. Kedua proses independen selama yang terlibat semuanya faktor dalam hasil kali.

##### 5.3 Pembatalan pola yang tampak menggoda

| Ekspresi | Saran keliru | Alasan |
|---|---|---|
| $a^3b^2$ | $(ab)^5$ | Basis berbeda dan jumlah eksponen tidak cocok. |
| $a^3+a^2$ | $a^5$ | Operasi utama penjumlahan, bukan perkalian. |
| $(a-1)^3(a+1)^4$ | $(a^2-1)^7$ | Basis berbeda; selisih dan jumlah tidak boleh dilebur sembarangan. |
| $(a^3)^2$ | $a^{3+2}$ | Pangkat luar berarti dua salinan $a^3$; hasil $a^6$. |
| $x^2+x^2$ | $x^4$ | Ada dua suku sama: hasil $2x^2$. |

Kasus dua basis yang tampak berbeda tetapi sebenarnya sama juga perlu hati-hati. $(x+y)^3(y+x)^2=(x+y)^5$ karena komutativitas penjumlahan menjamin basis identik. Sebaliknya $(x-y)^3(y-x)^2$ tidak mempunyai basis identik sebagaimana tertulis. Jika ingin menggabungkannya, harus membuktikan $y-x=-(x-y)$ dan memperhitungkan tanda pangkat; pangkat dua menghilangkan tanda. Hasilnya $(x-y)^5$, tetapi alasan bukan mengabaikan perbedaan urutan pengurangan.

Kredit: R2 §2.6.2–2.6.6 hlm. 79–82 dan latihan hlm. 85–88; R1 Bab 3 §3 hlm. 70. Bukti dan ragam contoh di sini dibuat baru.

#### 6. Hukum hasil bagi: pengulangan yang dapat dibatalkan

##### 6.1 Kasus eksponen pembilang lebih besar

Ambil $a\ne0$, integer positif $m,n$ dengan $m>n$. Karena $m=n+(m-n)$ dan $m-n>0$, hukum produk memberi

```math
a^m=a^n a^{m-n}.
```

Karena $a^n\ne0$, bagi kedua ruas dengan $a^n$:

```math
\frac{a^m}{a^n}=a^{m-n}.
```

Perhatikan bahwa pembatalan bukan menghapus simbol sesuka hati. Kita mengganti pembilang dengan produk yang mengandung penyebut sebagai **faktor**, lalu menggunakan invers nonnol.

Contoh $\frac{z^{13}}{z^6}=z^7$ untuk $z\ne0$. Ekspresi sederhana $z^7$ juga terdefinisi saat $z=0$, tetapi ekspresi asal tidak. Jika menyederhanakan, tulis $z^7,\ z\ne0$ agar domain tetap sama. Aturan domain tetap berlaku bahkan ketika tidak ada penyebut tersisa pada hasil.

Contoh dengan basis kelompok: $\frac{(s+8)^9}{(s+8)^4}=(s+8)^5$ dengan $s\ne-8$. Jika kita kemudian menguji nilai $s=-8$, jangan menyatakan persamaan awal benar dengan hasil nol. Pada nilai itu pembagian asal tidak terdefinisi.

Noncontoh: $\frac{x^4+2}{x^2}$ bukan $x^2+2$. Pembilang adalah jumlah, $x^2$ bukan faktor bersama dari seluruh pembilang. Pembagian yang sah pada $x\ne0$ ialah $x^2+2/x^2$. Perluasan ekspresi rasional akan memperdalam aturan ini.

##### 6.2 Hasil bagi koefisien dan lebih dari satu basis

Sederhanakan

```math
\frac{42a^7 b^6 c^3}{30a^2 b^3c}.
```

Domain: $a,b,c\ne0$ karena semuanya faktor penyebut. Pisahkan koefisien dan kelompok basis:

```math
\frac{42}{30}\frac{a^7}{a^2}\frac{b^6}{b^3}\frac{c^3}{c}
=\frac75 a^5b^3c^2,\qquad a,b,c\ne0.
```

Bukan $12a^5b^3c^2$; koefisien dibagi dan bukan dikurangi. Tuliskan pangkat 1 untuk $c$ ketika perlu, agar aturan pengurangan jelas.

Sederhanakan $\frac{35(x+2)^9(3x-4)^5}{14(x+2)^6(3x-4)^2}$.

Pertama domain $x+2\ne0$ dan $3x-4\ne0$, sehingga $x\ne-2,4/3$. Hasil

```math
\frac52(x+2)^3(3x-4)^3,\qquad x\ne-2,4/3.
```

Tidak perlu memperluas kurung. Mengganti basis yang panjang dengan simbol bantu $A=x+2,\ B=3x-4$ dapat mempermudah identifikasi. Namun pembatasan $A,B\ne0$ harus diterjemahkan kembali ke syarat $x$.

Misal pula

```math
(2t^5u^3)\left(\frac{7t^6u^4}{14t^2u}\right)
= t^{5+6-2}u^{3+4-1}
=t^9u^6,\qquad t,u\ne0.
```

Ini menggabungkan hukum produk dan hasil bagi setelah mengatasi tanda pecahan. Cara lain, ubah produk menjadi satu pecahan dan sederhanakan. Keduanya sama selama domain dipertahankan.

##### 6.3 Eksponen simbolis dan tiga kemungkinan selisih

Untuk $\frac{a^p}{a^q}$ dengan $p,q\in\mathbb Z_{>0}$, ada tiga kemungkinan: $p>q$, $p=q$, $p<q$. Kasus pertama sudah dibuktikan. Kasus kedua memberi $a^p/a^p=1$ jika $a\ne0$, tetapi notasi $a^{p-p}=a^0$ belum didefinisikan. Kasus terakhir memberi hasil bagi yang dapat ditulis kebalikan $1/a^{q-p}$, karena $a^q=a^p a^{q-p}$ dan $a^p\ne0$. Contoh $\frac{2^2}{2^5}=1/2^3=1/8$. Kita belum mendefinisikan pangkat negatif secara keseluruhan di tahap ini; kasus itu dikerjakan lengkap pada Bagian B.

Jika $p,q$ belum diketahui dan kita tidak ingin memecah kasus, notasi $a^{p-q}$ akan nyaman **setelah** eksponen integer nol dan negatif didefinisikan. Pada tahap sekarang sebutkan kasus atau tuliskan ekspresi asli jika belum dapat menerapkan syarat. Untuk $x^{r+5}/x^{r+2}$ dengan $r$ integer positif, perbedaan pasti 3, maka $x^3$ pada $x\ne0$. Untuk $x^r/x^7$, kita belum tahu tanda $r-7$. Rumus simbolis tidak membebaskan kita dari syarat.

Kredit: R2 §2.6.7–2.6.9 hlm. 82–83, tiga kasus eksponen dan variasi hasil bagi/produk hingga hlm. 88.

#### 7. Eksponen nol: definisi yang dipaksa oleh hukum

##### 7.1 Mengapa harus 1 untuk basis nonnol?

Kita ingin memperluas pangkat dari integer positif ke nol dengan mempertahankan hukum produk. Untuk $a\ne0$, andaikan $a^0$ sudah diberi nilai $c$. Hukum yang ingin dipertahankan mengharuskan

```math
a^{1+0}=a^1a^0=ac.
```

Ruas kiri $a^1=a$, sehingga $a=ac$. Karena $a\ne0$, membagi dengan $a$ memberi $c=1$. Tidak ada pilihan nilai lain yang mempertahankan aturan seperti ini.

Maka **definisi perluasan** kita adalah

```math
a^0=1\quad\text{untuk }a\ne0.
```

Setelah didefinisikan, kita periksa hukum produk untuk eksponen nonnegatif: bila salah satu nol, mengalikan 1 tidak mengubah faktor lain; bila keduanya nol, $1\cdot1=1$; bila keduanya positif sudah dibuktikan. Jadi definisi baru konsisten untuk basis nonnol. Kasus $a^n/a^n=1=a^{n-n}$ juga kini konsisten. Tidak boleh mengambil aturan hasil bagi dengan eksponen nol sebagai premis sebelum definisi baru dibentuk; langkah tadi menjelaskan alasan logis pilihan 1.

Intuisi pengulangan nol faktor: "produk kosong" pada basis nonnol berperan sebagai identitas perkalian, yaitu 1, sebagaimana jumlah kosong lazim bernilai 0. Kita membatasi definisi pangkat real dasar ini untuk basis nonnol agar tidak mencampur berbagai konvensi tentang $0^0$.

##### 7.2 Mengapa $0^0$ tidak didefinisikan di sini?

Untuk $a=0$, pembuktian $a=ac$ menjadi $0=0c$, benar bagi sembarang $c$ sehingga tidak menentukan nilai tunggal. Bukti hasil bagi $0^n/0^n=1$ pun tidak sah karena bentuk itu $0/0$ tak terdefinisi.

Dalam aljabar elementer kita memakai konvensi $0^0$ **tidak didefinisikan**. Konteks matematika tertentu (misalnya hasil kali kosong atau kombinatorika) dapat memilih konvensi $0^0=1$; itu tidak berarti pembagian nol menjadi sah. Kelak pada analisis limit, bentuk $0^0$ juga memerlukan konteks limit yang spesifik. Kita tidak akan memakai konvensi lain tanpa menyatakannya.

Contoh:

- $(-7)^0=1$ karena basis -7 nonnol.
- $-7^0=-(7^0)=-1$; tanda negatif tidak masuk basis.
- $4a^0=4$ dengan $a\ne0$.
- $(4a)^0=1$ dengan $a\ne0$; seluruh $4a$ adalah basis.
- $(2x-5)^0=1$ dengan $x\ne5/2$.
- $0^5=0$ karena eksponennya positif.
- $0^0$ tak terdefinisi menurut konvensi bab ini.

##### 7.3 Pembatalan yang menyisakan faktor pangkat nol

Sederhanakan

```math
\frac{18r^5s^8(t-3)^4}{12r^2s^8(t-3)^4}.
```

Domain: $r,s,t-3$ nonnol. Hasil $\frac32 r^3 s^0(t-3)^0=\frac32 r^3$ pada $r,s\ne0,t\ne3$. Kedua faktor pangkat nol mewakili 1 **hanya dalam domain asal**. Jika $s=0$, hasil sederhana masih terlihat bernilai, tetapi soal asli tidak. Ini merupakan contoh penting mengapa memberi syarat bukan sekadar formalitas.

Sederhanakan $\frac{6x^0y^3}{2y}$. Baik pembilang maupun penyebut dapat memberi batas domain: $x\ne0$ karena $x^0$ dan $y\ne0$ karena penyebut. Hasil $3y^2$ dengan kedua batas tetap.

Kredit: R2 hlm. 83–85, aturan eksponen nol dan pengecualian nol, latihan pemangkatan nol pada basis sederhana/kelompok hingga hlm. 88; R1 hlm. 71–72 mengembangkan hasil untuk basis positif dari hukum POW1 dan POW2. Perluasan ke basis negatif nonnol untuk eksponen integer dibuktikan terpisah dari pangkat rasional.

#### 8. Review keputusan sebelum menghitung

Pangkat kini kita perlakukan sebagai objek bahasa matematika dengan struktur. Gunakan urutan diagnosis:

1. **Temukan basis.** Jika ada tanda minus di luar atau faktor numerik sebelah kiri, periksa apakah ia bagian dari basis.
2. **Temukan operasi utama.** Hukum produk berlaku atas perkalian, bukan penjumlahan. Hukum hasil bagi berlaku atas pecahan dengan basis sama yang masing-masing merupakan faktor.
3. **Periksa eksponen dan domain.** Pada tahap ini eksponen positif dan nol punya definisi. Basis nol dilarang jika dipakai sebagai penyebut atau basis berpangkat nol.
4. **Kelompokkan faktor.** Sederhanakan koefisien sebagai angka biasa; jumlahkan atau kurangi indeks tiap basis identik.
5. **Kerjakan prioritas.** Kurung, pangkat, kali/bagi, tambah/kurang. Untuk bentuk rumit, tulis subekspresi dan hitung masing-masing.
6. **Pertahankan domain awal.** Bentuk yang lebih pendek bisa memiliki domain lebih luas; jangan memperluas diam-diam.
7. **Pemeriksaan.** Uji dengan beberapa nilai yang sah untuk mendeteksi salah pengelompokan, tetapi pembuktian identitas selalu dengan hukum yang berlaku untuk semua.

Kredit: R2 review §2.5.14 hlm. 79 dan §2.6.14 hlm. 88, menggabungkan notasi, garis bilangan dan klasifikasi, komutativitas/distribusi, operasi berpangkat dan pecahan. Latihan berikut mencakup semua metode tersebut.

#### 9. Latihan bertingkat

Gunakan domain real, semua indeks positif integer kecuali dinyatakan lain. Jika ada pangkat nol atau penyebut, pertahankan setiap syarat nonnol yang diperlukan.

##### A. Notasi, ekspansi dan penyangkal

1. Tulis "empat kali pangkat tujuh dari $q$" dan "pangkat tujuh dari empat kali $q$".
2. Tulis kuadrat selisih $t$ dan 9 ditambah pangkat tiga jumlah $t$ dan 2.
3. Tulis tanpa pengulangan faktor: $3\cdot3\cdot8\cdot8\cdot8\,xxyyyzz$ (jangan hitung faktor numerik).
4. Tulis tanpa pengulangan faktor: $(2a)(2a)(5b)(5b)(5b)$.
5. Tulis tanpa pengulangan faktor: $5pp(q-1)(q-1)(q+1)(q+1)(q+1)$.
6. Ringkas $( -6)(-6)ababa(-6)b$; biarkan $-6$ dalam basis pangkat.
7. Ringkas $7xyyxx-(s+2)(s+2)(s+2)$.
8. Ekspansikan tanpa eksponen $9x^3y^2$.
9. Ekspansikan tanpa eksponen $(9x)^3y^2$.
10. Ekspansikan tanpa eksponen $(5a^2b)^3$.
11. Ekspansikan tanpa eksponen $(u^2+v^3)^2(u-v)$.
12. Evaluasi $-6^2,(-6)^2,-6^3,(-6)^3$.
13. Beri penyangkal bahwa $(8t)^2=8t^2$ selalu; temukan semua $t$ real yang memenuhi.
14. Temukan semua $a,b$ supaya $(a+b)^2=a^2+b^2$.
15. Jika $c$ adalah konstanta, klasifikasi $t$ yang memenuhi $(ct)^2=ct^2$.
16. Jelaskan beda $(2/7)^3$ dan $2/7^3$; hitung keduanya.

##### B. Urutan operasi

17. Hitung $3^3+5\cdot6$.
18. Hitung $5^2+2^4-6\cdot3$.
19. Hitung $4+3^2(7-2)$.
20. Hitung $(8^2-4^2)\div6$.
21. Hitung $[2(5-2)^2]^2$.
22. Hitung $(3^3+2^4-2\cdot4^2)^2/11$.
23. Hitung $1^7+0^4+3^2(4+1)^3$.
24. Hitung $\frac{5^2-1}{2^3}+\frac{4^3-1}{3^2}$.
25. Hitung $\frac{(2+5)^2+2}{3^2+8}$.
26. Hitung $\frac{7(5^2-3\cdot6)}{2^5-7}+\frac{6^2-1}{2^4-9}$.
27. Hitung $\frac{2(3^2+1)^2}{5^2}+3^2-\frac{(4+2)^3}{3^2}$.
28. Hitung $24\div3\cdot2+4^2$.
29. Hitung $3^{2^3}-(3^2)^3$.
30. Hitung $(-2)^4-(-3)^3-5^2$.
31. Hitung $(0.4)^2+(2/5)^3$.
32. Hitung $\frac{3^4-12}{4^2-2^4}$.

##### C. Hukum produk dan hasil bagi

Simbol $\triangle,\square,\star,\circ$ pada soal adalah indeks integer positif; $p,q,r,n,k$ sebagai indeks juga integer positif. Huruf yang bukan indeks merupakan bilangan real. Tulis hasil eksak dan pertahankan domain.

33. Sederhanakan $4^3\cdot4^2$.
34. Sederhanakan $x^8x^6$.
35. Sederhanakan $y^2y^7y$.
36. Sederhanakan $(r+5)^2(r+5)^8$.
37. Sederhanakan $(3x^2y)(-7xy^3)(2y^2)$.
38. Sederhanakan $\left(\frac35u^2v^4\right)\left(\frac{10}{21}uv\right)$.
39. Sederhanakan $(7a^3b)(4b^2)(-2a b^5)$.
40. Sederhanakan $a^{p+2}a^{q+4}$.
41. Sederhanakan $3s^\triangle\cdot2s^\square$.
42. Sederhanakan $u^\triangle u^\square v^\star v^\circ$.
43. Sederhanakan $\frac{9^6}{9^4}$.
44. Sederhanakan $\frac{t^{15}}{t^8}$.
45. Sederhanakan $\frac{35p^8 q^5 r^2}{14p^4q^2r}$.
46. Sederhanakan $\frac{21(x-7)^6(2x+1)^5}{9(x-7)^4(2x+1)^2}$.
47. Sederhanakan $(4a^2b^3)\frac{15a^6b^5}{6a^3b^2}$.
48. Sederhanakan $\frac{12u^3v^9(w-u^2)^7(u+w)^3}{8u^2v^4(w-u^2)^3}$.
49. Sederhanakan $\frac{x^{n+7}}{x^{n+2}}$.
50. Sederhanakan $\frac{a^{k+4}a^{k+2}}{a^{2k+3}}$.
51. Sederhanakan $\frac{8x^p y^{q+3}z^r}{2x^p y^q z^{r-1}} \text{ dengan }r>1$.
52. Sederhanakan $\frac{a^{\square+\triangle}}{a^\triangle}$.
53. Sederhanakan $(a+b)^4(b+a)^3$.
54. Sederhanakan $(x-2)^3(2-x)^3$.
55. Sederhanakan $\frac{2^3}{2^7}$.
56. Sederhanakan $\frac{5a^3b^7}{10a^8b^2}$.

##### D. Pangkat nol, domain dan review

57. Tentukan $9^0$, $(-9)^0$, $-9^0$ dan $0^9$.
58. Apakah $0^0$ atau $0^5/0^5$ terdefinisi di bab ini?
59. Sederhanakan $(7t-3)^0$.
60. Sederhanakan $5a^0$ dan $(5a)^0$.
61. Sederhanakan $r^0/r^0$.
62. Sederhanakan $8^0\cdot8^4$ dan $3^4\cdot3^0$.
63. Sederhanakan $\frac{x^0y^0}{z^0}$.
64. Sederhanakan $\frac{39a^6b^3}{13a^6b}$.
65. Sederhanakan $\frac{26x^4 y^0 (z+1)^6}{4x^2(z+1)^6}$.
66. Sederhanakan $\frac{20m^3(n-4)^8}{5m^3(n-4)^8}$.
67. Sederhanakan $\frac{u^{m+4}}{u^{m+4}}$ untuk integer positif $m$.
68. Buktikan dari hukum produk dan $a^1=a$ bahwa jika $a\ne0$, perluasan eksponen nol harus bernilai 1.
69. Terjemahkan: bilangan dibagi 6 lalu ditambah 4 menghasilkan 12.
70. Gambar $-4<x\le2$ di garis bilangan. Daftarkan bilangan bulat dalam interval, serta seluruh bilangan asli dengan konvensi Lang (nol termasuk).
71. Apakah setiap bilangan bulat merupakan bilangan whole (nonnegatif)? Berikan penyangkal dan ubah $zy$ menggunakan komutativitas.
72. Distribusikan $7x(3p-4q)$ lalu hitung $\frac{(3+2)^2+3^2-2}{2^3}+\frac{3^3(4^2-2^3)}{6^2}$.

#### 10. Pembahasan latihan

##### A. Notasi, ekspansi dan penyangkal

1. $4q^7$ dan $(4q)^7$. Kurung kedua mengelompokkan koefisien bersama variabel.
2. $(t-9)^2+(t+2)^3$.
3. $3^2\cdot8^3x^2y^3z^2$.
4. $(2a)^2(5b)^3$. Alternatif $2^2a^2\cdot5^3b^3$ jika setiap faktor dipisah.
5. $5p^2(q-1)^2(q+1)^3$.
6. $(-6)^3a^3b^3$. Ada tiga salinan $-6$, tiga $a$ dan tiga $b$.
7. $7x^3y^2-(s+2)^3$. Tidak melebur faktor melintasi pengurangan.
8. $9xxxyy$.
9. $(9x)(9x)(9x)yy$.
10. $(5aab)(5aab)(5aab)$.
11. $(uu+vvv)(uu+vvv)(u-v)$.
12. $-36,36,-216,-216$. Pada pangkat genap, memasukkan minus ke basis menghasilkan tanda berbeda; pada pangkat ganjil kebetulan sama.
13. $t=1$: kiri 64, kanan 8. Untuk kesamaan, $64t^2=8t^2\iff56t^2=0\iff t=0$.
14. Ekspansi kiri $a^2+2ab+b^2$. Kesamaan iff $2ab=0$, yang terjadi tepat ketika $a=0$ atau $b=0$.
15. $(ct)^2=ct^2\iff c(c-1)t^2=0$. Jika $c=0,1$, semua real $t$; jika tidak, hanya $t=0$.
16. $(2/7)^3=8/343$; $2/7^3=2/343$. Cakupan basis berbeda.

##### B. Urutan operasi

17. $27+30=57$.
18. $25+16-18=23$.
19. $4+9\cdot5=49$.
20. $(64-16)/6=8$.
21. $[2\cdot9]^2=18^2=324$.
22. $(27+16-32)^2/11=121/11=11$.
23. $1+0+9\cdot125=1126$.
24. $24/8+63/9=3+7=10$.
25. $(49+2)/(9+8)=51/17=3$.
26. $49/25+35/7=49/25+5=174/25$.
27. $200/25+9-216/9=8+9-24=-7$.
28. $8\cdot2+16=32$.
29. $3^8-9^3=6561-729=5832$.
30. $16-(-27)-25=18$.
31. $4/25+8/125=28/125=0.224$.
32. Pembilang $81-12=69$, penyebut $16-16=0$. Ekspresi tak terdefinisi karena penyebut nol.

##### C. Hukum produk dan hasil bagi

33. $4^{3+2}=4^5=1024$. Jumlahkan eksponen.
34. $x^{8+6}=x^{14}$. Basis sama.
35. $y^{2+7+1}=y^{10}$. Tulis y sebagai pangkat 1.
36. $(r+5)^{10}$. Basis kelompok identik.
37. $-42x^3y^6$. Koefisien 3·(−7)·2, eksponen x: 2+1; y: 1+3+2.
38. $\frac27u^3v^5$. Koefisien 30/105=2/7; eksponen u: 2+1, v: 4+1.
39. $-56a^4b^8$. Koefisien 7·4·(−2); eksponen a: 3+1, b: 1+2+5.
40. $a^{p+q+6}$. Jumlahkan seluruh indeks.
41. $6s^{\triangle+\square}$. Kedua simbol adalah indeks positif integer.
42. $u^{\triangle+\square}v^{\star+\circ}$. Jumlahkan indeks setiap basis secara terpisah.
43. $9^{6-4}=81$. Penyebut nonnol.
44. $t^7,\ t\ne0$. Kurangi 15−8.
45. $\frac52p^4q^3r,\ p,q,r\ne0$. 35/14=5/2, selisih 8−4, 5−2, 2−1.
46. $\frac73(x-7)^2(2x+1)^3,\ x\ne7,-1/2$. 21/9=7/3; syarat dari kedua kelompok penyebut.
47. $10a^5b^6,\ a,b\ne0$. 4·15/6=10, eksponen 2+6−3, 3+5−2.
48. $\frac32uv^5(w-u^2)^4(u+w)^3,\ u,v\ne0,\ w\ne u^2$. 12/8=3/2; eksponen selisih tiap faktor, termasuk 7−3 pada basis w−u². (u+w) hanya di pembilang.
49. $x^5,\ x\ne0$. Selisih (n+7)−(n+2)=5.
50. $a^{(2k+6)-(2k+3)}=a^3,\ a\ne0$. Kumpulkan eksponen pembilang terlebih dahulu.
51. $4y^3z,\ x,y,z\ne0$. 8/2=4; faktor x berpangkat sama melenyap di domain asal, q+3−q=3, r−(r−1)=1.
52. $a^\square,\ a\ne0$. Indeks selisih tepat persegi; bukan mengurangi basis.
53. $(a+b)^7$. Komutativitas penjumlahan menyamakan basis.
54. $-(x-2)^6$. 2−x=−(x−2), tanda pangkat ganjil negatif.
55. $\frac1{2^{7-3}}=1/16$. Pembatalan menyisakan empat faktor di penyebut.
56. $\frac{b^5}{2a^5},\ a,b\ne0$. 5/10=1/2, tersisa lima faktor a di penyebut dan lima b di pembilang.

##### D. Pangkat nol, domain dan review

57. $1,1,-1,0$. Basis tiga pangkat pertama nonnol (minus ketiga berada di luar), dan eksponen terakhir positif.
58. Tidak. Definisi eksponen nol mensyaratkan basis nonnol; pecahan kedua mempunyai penyebut nol.
59. $1$ pada $t\ne3/7$. Pada $t=3/7$, basis nol, tidak terdefinisi.
60. Berturut-turut $5$ dan $1$, keduanya dengan $a\ne0$.
61. $1/1=1$ dengan $r\ne0$. Syarat pangkat nol tidak hilang.
62. $8^4=4096$ dan $3^4=81$. Eksponen nol memberi identitas perkalian.
63. $1$ pada $x,y,z\ne0$.
64. $3a^0b^2=3b^2$ dengan $a,b\ne0$.
65. $\frac{13}{2}x^2$ dengan $x,y\ne0,z\ne-1$. Faktor y berpangkat nol membatasi domain meskipun berada di pembilang.
66. $4$ dengan $m\ne0,n\ne4$. Keduanya berpangkat nol setelah pembatalan.
67. $u^0=1$ dengan $u\ne0$. Eksponen sama.
68. $a=a^{1+0}=aa^0$. Bagi dengan a nonnol: $a^0=1$. Ini alasan pilihan definisi yang menjaga hukum.
69. $x/6+4=12$. Jika diminta menyelesaikan, $x/6=8\iff x=48$.
70. Tandai -4 kosong, 2 penuh, arsir di antaranya. Integer $\{-3,-2,-1,0,1,2\}$, asli $\{0,1,2\}$. R2 dengan konvensi asli positif saja akan memberi $\{1,2\}$.
71. Tidak, $-6$ integer tetapi bukan whole. $zy=yz$ menggunakan komutativitas perkalian real.
72. $21xp-28xq$. Pecahan: pembilang pertama $25+9-2=32$, penyebut 8, hasil 4. Pembilang kedua $27(16-8)=216$, penyebut 36, hasil 6; jumlah 10.

#### 11. Evaluasi penguasaan tanpa kunci

1. Definisikan $a^n$ secara eksplisit untuk integer positif $n$ dan jelaskan perbedaan dengan $na$.
2. Tulis notasi pangkat "tujuh dikali pangkat tiga selisih $x$ dan 1". Lalu tulis pangkat tiga dari keseluruhan hasil kali tersebut.
3. Ekspansikan $(7x^2y^3)^2$ tanpa eksponen dan tanpa mendistribusikan jumlah apa pun.
4. Berikan penyangkal $(6z)^2=6z^2$ dan tentukan semua solusi persamaan tersebut.
5. Tentukan semua real $u,v$ ketika $(u-v)^2=u^2+v^2$.
6. Hitung $[3(2^3-1)]^2-7^2$.
7. Hitung $\frac{4^2+3(5-2)}{7^2-4^2}+\frac{3^3-9}{2^3+1}$.
8. Jelaskan beda $-4^4$, $(-4)^4$, $2^{3^2}$ dan $(2^3)^2$; berikan nilainya.
9. Buktikan hukum produk dari definisi pangkat dan asosiativitas, termasuk menjelaskan syarat basis nol.
10. Sederhanakan $(5a^4b^2)(-2a^2)(3ab^7)$.
11. Sederhanakan $(x-8)^{p+1}(x-8)^{q+4}$ untuk indeks positif bulat $p,q$.
12. Buktikan hukum hasil bagi ketika eksponen pembilang lebih besar dan sebutkan syarat.
13. Sederhanakan $\frac{44r^8s^5(t+2)^6}{16r^3s^2(t+2)^4}$ dengan domain.
14. Jelaskan tiga kemungkinan selisih eksponen dalam $a^m/a^n$.
15. Turunkan alasan definisi $a^0=1$ untuk $a\ne0$; jelaskan mengapa argumennya gagal untuk nol.
16. Sederhanakan $\frac{27u^0v^6(w-5)^4}{9v^2(w-5)^4}$ dan tentukan domain asal.
17. Jika $\square,\triangle$ melambangkan indeks integer positif dan $\square>\triangle$, sederhanakan $a^{\square+\triangle}a^\triangle/a^\square$ serta nyatakan syarat.
18. Tuliskan semua bilangan asli $x$ (dengan konvensi nol termasuk) yang memenuhi $-3<x\le4$. Gambar pada garis.
19. Sederhanakan $8w(4a-3b)$ berdasarkan distributivitas. Sebutkan apakah ekspresi ini merupakan satu monomial sebelum ekspansi.
20. Hitung $\frac{(4+2)^2-4\cdot3}{2^3}+\frac{6^2+4^2}{2\cdot13}$.

Target 17/20 dan nomor 9, 12, 15, 16 benar secara alasan. Jika dua kesalahan atau lebih berasal dari cakupan basis, kerjakan ulang §3 dan seluruh latihan ekspansi sebelum lanjut. Jika kesulitan menghitung pecahan campuran, ulangi §4 dan Bab 0.3. Jangan memulai hukum pangkat negatif sebelum bisa menjelaskan domain hasil bagi.

**Cakupan:** R2 §2.5 dan §2.6 tercakup hingga jenis latihan review. Hukum pangkat dari pangkat/hasil kali/hasil bagi (R2 §2.7) dan perluasan integer negatif (R2 §3.7) dituntaskan pada [Bagian B](books/basic-math/ch02-03b-integer-powers.md); notasi ilmiah (§3.8) serta seluruh akar/pangkat rasional dan persamaan pangkat (R1 Bab 3 §3) tetap terbuka pada installment berikut.

### Bab 2.3 B — Pangkat majemuk, eksponen negatif dan penyederhanaan dengan domain

#### 1. Pangkat atas suatu pangkat

Di [Bab 2.3 A](books/basic-math/ch02-03-exponents.md), $a^n$ dengan $n$ integer positif merupakan perkalian $n$ faktor $a$. Kita telah membuktikan hukum produk $a^m a^n=a^{m+n}$, pembagian $a^m/a^n=a^{m-n}$ ketika $m>n$ dan basis nonnol, serta memperluas pangkat ke eksponen nol dengan syarat $a\ne0$.

Bayangkan $x^4$ sebagai satu kelompok empat faktor $x$. Jika kelompok itu diulang tiga kali dalam perkalian, jumlah faktor sebenarnya 12, bukan 7. Sebaliknya, ketika kita mengalikan $x^4$ dengan $x^3$, memang ada tujuh faktor. Ini adalah dua struktur yang kelihatan serupa, tetapi hukum yang berbeda.

Bagaimana dengan $x^{-4}$? Tidak mungkin secara harfiah mengalikan suatu bilangan sebanyak "minus empat faktor". Kita harus memberikan definisi baru yang menjaga hukum yang sudah ada. Definisi itu akan memakai **invers perkalian**, bukan bilangan lawan.

Tujuan bab:

- membuktikan hukum pangkat dari pangkat, pangkat dari produk, dan pangkat dari hasil bagi, kemudian memperluasnya ke seluruh eksponen integer;
- memberi makna pangkat negatif melalui kebalikan unik, dengan memeriksa basis nol, tanda basis, pecahan, dan tanda luar;
- menyederhanakan ekspresi dengan banyak basis dan koefisien, termasuk kelompok polinomial, indeks simbolis, serta operasi campuran;
- mengubah bentuk ke eksponen positif saja atau bentuk tanpa garis penyebut sesuai perintah, bukan mengubah nilainya;
- mempertahankan domain asli pada setiap pembatalan.

**Dasar epistemologis.** Teorema yang kita bahas diturunkan dari definisi pangkat dan hukum field real. Pilihan makna pangkat negatif merupakan definisi perluasan yang dipaksa oleh syarat konsistensi. Kita akan membuktikan konsistensi itu, bukan mengasumsikan hukumnya sudah berlaku. Sebuah contoh numerik dapat mendeteksi kesalahan tetapi belum membuktikan hukum umum.

Kredit: [R2 Ellis–Burzynski §2.7 hlm. 88–96 (hingga sebelum §2.8) dan §3.7 hlm. 153–162 (judul §3.8 mulai hlm. 163)](REFERENCES.md#r2), definisi, metode, seluruh keluarga latihan dan review. [R1 Serge Lang Bab 3 §3 hlm. 70–74](REFERENCES.md#r1), terutama hlm. 71–72 mengenai hukum pangkat, dasar indeks nol dan negatif; akar/pangkat rasional masih diteruskan. Contoh dan latihan ditulis ulang secara orisinal.

##### 1.1 Bahasa teknis

| Istilah | Asal leksikal | Makna di sini |
|---|---|---|
| *Negative exponent*, eksponen negatif | Latin *negativus*, dari *negare* (menyangkal), dan *exponere* (H6, H14). | Indeks integer kurang dari nol. Tidak menyatakan bahwa nilai pangkatnya negatif. |
| *Reciprocal*, kebalikan perkalian | Latin *reciprocus*, kembali bergantian (H15). | $1/a$ jika $a\ne0$; invers aditif $-a$ berbeda. |
| *Power of a power*, pangkat dari pangkat | Unsur power telah dijelaskan di H6. | Pangkat menjadi basis pangkat berikutnya, $(a^m)^n$, bukan $a^{m^n}$. |
| *Power of a product/quotient* | Product dan quotient berasal dari istilah Latin yang dibahas H6. | Basis berupa hasil kali atau hasil bagi seluruh faktor, tidak berlaku untuk jumlah hanya karena memakai kurung. |
| *Simplify*, menyederhanakan | Prancis *simplifier*, Latin Abad Pertengahan *simplificare*, dari *simplus*, sederhana. | Menulis bentuk ekuivalen dengan faktor terorganisasi atau representasi yang diminta, sambil mempertahankan nilai dan domain. Bukan menghapus simbol. |

Kredit leksikal: [H6](REFERENCES.md#h6), [H14](REFERENCES.md#h14), [H15](REFERENCES.md#h15), [H20](REFERENCES.md#h20). Bukti matematis tidak bersumber dari arti kata saja.

#### 2. Tiga hukum pangkat majemuk

##### 2.1 Pangkat dari pangkat

Ambil $a\in\mathbb R$ dan $m,n$ integer positif. Berdasarkan definisi:

```math
(a^m)^n=\underbrace{a^m\cdot a^m\cdots a^m}_{n\text{ kelompok}}
=\underbrace{a\cdots a}_{mn\text{ faktor}}=a^{mn}.
```

Setiap kelompok memiliki $m$ faktor dan kita mengulangnya sebanyak $n$ kali. Asosiativitas perkalian membenarkan melebur seluruh kelompok. Bukti juga berlaku jika $a=0$ karena semua indeks positif, kedua ruas nol.

Contoh $(x^5)^4=x^{20}$. Tetapi $x^5x^4=x^9$ karena kita menggabungkan dua kelompok tanpa pengulangan pangkat luar. Pada $x^{5^4}$, yang dipangkatkan di dalam indeks adalah 5, sehingga $x^{625}$, bukan $x^{20}$. Jangan menyamakan ketiga struktur.

Untuk indeks simbolis, $(t^{p+2})^{q+3}=t^{(p+2)(q+3)}=t^{pq+3p+2q+6}$ jika $p,q$ integer positif. Indeks merupakan ekspresi aljabar yang juga mempunyai pengelompokan; pangkat tidak sekadar "mengalikan semua angka yang terlihat". Misalnya jika $\triangle,\square$ menyebut integer positif, $(z^\triangle)^\square=z^{\triangle\cdot\square}$. Bentuk simbol tidak berpengaruh terhadap kebenaran hukum selama domain indeks terpenuhi.

##### 2.2 Pangkat dari hasil kali

Untuk $a,b$ real dan $n>0$ integer,

```math
(ab)^n=(ab)(ab)\cdots(ab)
=\underbrace{a\cdots a}_{n}
\underbrace{b\cdots b}_{n}
=a^n b^n.
```

Asosiativitas saja belum cukup untuk menukar posisi faktor $a,b$; komutativitas juga diperlukan. Kedua sifat berlaku pada perkalian real. Untuk tiga faktor atau lebih, kelompokkan setiap jenis faktor dengan argumen yang sama. Jika faktor 0, kedua ruas nol. Pada eksponen positif kita tidak perlu menyingkirkan nol.

Contoh:

```math
(3u^2v^5)^4=3^4(u^2)^4(v^5)^4=81u^8v^{20}.
```

Perhatikan koefisien 3 ikut dipangkatkan. Gunakan dua hukum secara bertahap: pecah pangkat dari produk, lalu kalikan indeks pada pangkat dari pangkat.

Untuk kelompok ekspresi:

```math
[2t^3(s-7)^2]^3=2^3 t^9(s-7)^6=8t^9(s-7)^6.
```

Bentuk $s-7$ masih satu basis; ia tidak dipisah menjadi $s^6-7^6$. Jika pemangkatan terluar menaungi sebuah jumlah, kita tidak dapat menerapkan hukum produk. Penyangkal: $(2+3)^3=125$, sedangkan $2^3+3^3=35$. Mengapa bukan identitas? Karena dalam ekspansi $(2+3)(2+3)(2+3)$ terdapat produk silang 2 dan 3 yang tidak muncul di ruas kanan.

Untuk basis yang memuat banyak faktor seperti $(7d^2e^3f^4g^5h^6)^2$, atur setiap faktor secara terpisah: $49d^4e^6f^8g^{10}h^{12}$. Kita tidak perlu menulis seluruh pengulangan; representasi ini sudah membuktikan berapa faktor setiap basis melalui hukum umum.

##### 2.3 Pangkat dari hasil bagi

Ambil real $a,b$ dengan $b\ne0$ dan $n$ integer positif. Definisi menghasilkan $n$ salinan hasil bagi:

```math
\left(\frac ab\right)^n
=\frac ab\cdot\frac ab\cdots\frac ab
=\frac{a^n}{b^n}.
```

Pembilang setiap salinan menjadi faktor pembilang total, dan penyebut setiap salinan faktor penyebut total. Karena $b\ne0$, $b^n\ne0$. Tidak ada syarat $a\ne0$ untuk eksponen positif: pembilang boleh nol, penyebut tidak.

Contoh

```math
\left(\frac{-3x^2}{2(y-4)^3}\right)^4
=\frac{81x^8}{16(y-4)^{12}},\qquad y\ne4.
```

Koefisien $-3$ menjadi $(-3)^4=81$, bukan -81. Eksponen dalam $2,3$ masing-masing dikali 4. Periksa domain terlebih dahulu; $x=0$ diperbolehkan karena hanya faktor pembilang berpangkat positif.

Jika $r,s,t,w$ indeks positif, $\left(a^rb^s/c^t\right)^w=a^{rw}b^{sw}/c^{tw}$ dengan $c\ne0$. Tidak perlu menebak nilai indeks agar dapat menyederhanakan. Jika penyebut $c^t$ merupakan hasil pangkat 0 dalam situasi lain, definisinya tetap harus diperiksa.

Kredit: R2 §2.7.2–2.7.9 hlm. 88–92; hukum pangkat dari pangkat, produk, hasil bagi, indeks simbolis, dan basis kelompok. Ketiga bukti merupakan konsekuensi dari definisi dan operasi real, bukan pola empiris.

#### 3. Memilih rute penyederhanaan yang sah

Ambil

```math
\left(\frac{18a^5b^7}{6a^3b^2}\right)^3,\quad a,b\ne0.
```

**Rute A:** sederhanakan bagian dalam terlebih dahulu:

```math
(3a^{5-3}b^{7-2})^3=(3a^2b^5)^3=27a^6b^{15}.
```

**Rute B:** pangkatkan seluruh pembilang dan penyebut terlebih dahulu:

```math
\frac{18^3a^{15}b^{21}}{6^3a^9b^6}
=27a^{15-9}b^{21-6}=27a^6b^{15}.
```

Kedua rute ekuivalen pada domain asal. Rute A umumnya lebih mudah secara aritmetika, sebab koefisien dikecilkan sebelum dipangkatkan. Namun rute B dapat membantu memeriksa bahwa setiap faktor telah dipangkatkan. Keduanya tidak membenarkan mengubah tanda atau membatalkan faktor yang tidak identik.

Untuk campuran beberapa pangkat, misal

```math
\frac{(2p^3q^2)^4(3p^2q^5)^2}{(6p^5q^3)^2},\quad p,q\ne0,
```

koefisien $2^4\cdot3^2/6^2=16\cdot9/36=4$. Indeks $p$: $12+4-10=6$. Indeks $q$: $8+10-6=12$. Maka $4p^6q^{12}$. Kurangi eksponen per basis, bukan mengurangi semua angka sebagai satu kelompok.

Jika basis merupakan ekspresi panjang, beri nama sementara. Untuk $A=x^2-2x+3$ dan $B=y-1$, ekspresi $\frac{9A^7B^2}{3A^3B}\cdot(2AB^2)^2$ menyederhana menjadi $3A^4 B\cdot4A^2B^4=12A^6B^5$. Domain $A,B\ne0$. Karena $A=(x-1)^2+2>0$ untuk setiap real $x$, larangan nyata ialah $y\ne1$. Tidak perlu mendistribusikan polinomial sampai derajat besar. Mempertahankan kelompok basis adalah keputusan penyederhanaan yang sah.

##### 3.1 Pangkat luar nol

$(3a^2b^5)^0=1$ jika dan hanya jika basis pangkatnya terdefinisi dan nonnol, yakni $a,b\ne0$. Ini bukan hasil "tiga pangkat nol dan dua variabel pangkat nol" yang bebas syarat.

Perhatikan $\left((x^2-4)/(y-2)\right)^0$. Pertama penyebut dalam mensyaratkan $y\ne2$. Kedua, basis seluruh pecahan harus nonnol, sehingga pembilang $x^2-4\ne0$; dengan memfaktorkan menjadi $(x-2)(x+2)$, kita mendapat $x\ne2,-2$. Maka hasil 1 dengan tiga batas domain tersebut. Bila $x=2$, pecahan asal bernilai nol dan pangkat luar $0^0$ tidak didefinisikan dalam konvensi buku ini.

Untuk $\left((x^2+1)/(y-2)\right)^0$, pembilang selalu positif sehingga tidak menambah larangan. Hanya $y\ne2$. Perbedaan kedua contoh menunjukkan mengapa memeriksa basis secara eksplisit lebih baik daripada aturan generik "semua peubah tidak sama nol", yang kadang terlalu ketat dan kadang kurang ketat.

Kredit: R2 hlm. 92–96, contoh penyederhanaan bagian dalam versus pangkat terlebih dahulu, ragam bentuk produk/hasil bagi dan eksponen nol. Kasus domain lebih rinci dikembangkan dari definisi.

#### 4. Eksponen negatif: kebalikan yang unik

##### 4.1 Invers aditif dan invers perkalian

Bilangan $b$ adalah kebalikan perkalian dari $a$ apabila $ab=1$. Jika $a\ne0$, kebalikan $1/a$ ada dalam bilangan real. Ia unik: dari $ab=ac=1$ dan $a\ne0$, membagi dengan $a$ memberi $b=c$. Untuk $a=0$, tidak ada $b$ yang membuat $0b=1$.

| Bilangan | Kebalikan perkalian | Lawan penjumlahan |
|---|---|---|
| $6$ | $1/6$ | $-6$ |
| $-8$ | $-1/8$ | $8$ |
| $3/11$ | $11/3$ | $-3/11$ |
| $-2/5$ | $-5/2$ | $2/5$ |
| $u^4$, $u\ne0$ | $1/u^4$ | $-u^4$ |

Tanda minus pada sebuah indeks pangkat akan berarti mengambil invers perkalian dari pangkat positif, bukan invers aditif dari nilainya. Ini akan menjadi definisi baru.

##### 4.2 Nilai apa yang harus diberikan kepada $a^{-n}$?

Jika kita ingin mempertahankan hukum produk pada indeks negatif, maka untuk $a\ne0,n>0$ integer,

```math
a^n a^{-n}=a^{n+(-n)}=a^0=1.
```

Ini adalah syarat konsistensi yang kita inginkan, belum pembuktian hukum dengan indeks negatif. Karena $a^n\ne0$ dan invers unik, satu-satunya pilihan yang sesuai adalah

```math
a^{-n}:=\frac1{a^n},\qquad a\ne0.
```

Simbol $:=$ berarti mendefinisikan. Sesudah ini kita dapat membuktikan hukum produk untuk semua indeks. Jika mendefinisikan $a^{-n}=-a^n$, hasil kali $a^n\cdot(-a^n)=-a^{2n}$ bukan 1, sehingga pilihan itu tidak konsisten dengan aturan yang kita inginkan.

Contoh $5^{-3}=1/125$. Apabila basis negatif, $(-5)^{-3}=1/(-125)=-1/125$, tetapi $(-5)^{-2}=1/25$. Pangkat negatif tidak otomatis menghasilkan angka negatif. Tanda hasil bergantung pada basis dan paritas indeks integer.

Pangkat negatif dari pecahan nonnol memberi

```math
\left(\frac{2}{7}\right)^{-3}
=\frac1{(2/7)^3}=\frac1{8/343}
=\frac{343}{8}.
```

Perhatikan dua perbedaan lainnya:

```math
-3^{-2}=-1/9,\qquad (-3)^{-2}=1/9,\qquad 3^{-(-2)}=3^2=9.
```

Yang pertama tanda luar mengalikan nilai dengan -1, yang kedua tanda bagian dari basis; yang ketiga indeksnya sebenarnya positif dua. Jangan mengandalkan slogan dua negatif menjadi positif tanpa mengenali operasi yang terjadi.

Kredit: R2 §3.7.2–3.7.5 hlm. 153–154; R1 Bab 3 §3 hlm. 71–72 (makna pangkat nol dan negatif). Makna invers bukan perkiraan, melainkan definisi yang konsisten dengan field real.

#### 5. Mengapa semua hukum integer tetap benar?

Kini kita mendefinisikan $a^k$, $a\ne0$, bagi setiap integer $k$: jika $k>0$, perkalian berulang; jika $k=0$, 1; jika $k<0$, invers pangkat positif. Semua nilai $a^k$ nonnol. Mari membuktikan hukum yang sebelumnya hanya diketahui pada indeks positif.

##### 5.1 Hukum produk tanpa pembatasan tanda eksponen

Teorema: $a^pa^q=a^{p+q}$ untuk semua integer $p,q$ dan $a\ne0$.

Jika $p,q>0$, bukti di Bagian A telah berlaku. Jika satu atau keduanya nol, identitas perkalian membuktikan. Jika keduanya negatif, tulis $p=-m,q=-n$ dengan $m,n>0$:

```math
a^{-m}a^{-n}
=\frac1{a^m}\frac1{a^n}
=\frac1{a^{m+n}}=a^{-(m+n)}=a^{p+q}.
```

Jika tanda berbeda, gunakan komutativitas untuk meletakkan eksponen positif pertama. Misal $p=m,q=-n$, sehingga

```math
a^m a^{-n}=\frac{a^m}{a^n}.
```

Ada tiga kasus:

- $m>n$: hukum hasil bagi positif memberi $a^{m-n}$.
- $m=n$: hasil 1, yaitu $a^0$.
- $m<n$: karena $a^n=a^m a^{n-m}$, hasil pembatalan $1/a^{n-m}=a^{m-n}$.

Pada ketiga kasus hasil tepat $a^{m+(-n)}$. Kita sudah mencakup seluruh kemungkinan tanda dan nol. Jadi teorema terbukti tanpa membenarkan dirinya sendiri.

##### 5.2 Hukum hasil bagi

Teorema produk memberi $a^qa^{-q}=1$ untuk setiap $q\in\mathbb Z$. Karena invers unik, $a^{-q}=1/a^q$. Maka

```math
\frac{a^p}{a^q}=a^p a^{-q}=a^{p-q},\qquad a\ne0.
```

Contoh $\frac{x^{-7}}{x^{-3}}=x^{-7-(-3)}=x^{-4}=1/x^4$ pada $x\ne0$. Jangan menulis $x^{-10}$; operasi yang dilakukan adalah mengurangi eksponen penyebut, termasuk tanda negatifnya.

Jika $p=5,q=-2$, hasil $a^7$. Jika $p=-5,q=2$, hasil $a^{-7}$. Jika sama, $a^0=1$. Semua kasus adalah manifestasi satu aturan setelah syarat terpenuhi.

##### 5.3 Pangkat dari pangkat

Untuk $a\ne0$ dan integer $p,q$, kita buktikan $(a^p)^q=a^{pq}$. Jika $q>0$, gunakan $q$ salinan $a^p$ dan hukum produk integer. Jika $q=0$, basis $a^p$ nonnol, jadi kiri 1 dan kanan $a^{p\cdot0}=1$. Jika $q=-r$ dengan $r>0$,

```math
(a^p)^{-r}=\frac1{(a^p)^r}=\frac1{a^{pr}}=a^{-pr}=a^{pq}.
```

Bukti berlaku meski $p=0$ atau $p<0$. Contoh $(u^{-3})^{-4}=u^{12}$ pada $u\ne0$. Jangan karena hasil akhirnya mempunyai indeks positif lalu mengizinkan $u=0$; pangkat dalam yang negatif didefinisikan lebih dahulu dan menolaknya.

##### 5.4 Pangkat dari produk dan hasil bagi

Ambil $a,b\ne0$. Untuk $q>0$, bukti telah ada; $q=0$ memberi 1 pada kedua ruas. Untuk $q=-r<0$:

```math
(ab)^{-r}=\frac1{(ab)^r}=\frac1{a^rb^r}=a^{-r}b^{-r}.
```

Maka $(ab)^q=a^qb^q$ untuk seluruh integer $q$ pada kedua basis nonnol. Hukum hasil bagi dapat diturunkan dari $a/b=ab^{-1}$:

```math
(a/b)^q=(ab^{-1})^q=a^q(b^{-1})^q=a^qb^{-q}=a^q/b^q.
```

Bila $q>0$, pembilang boleh nol selama penyebut nonnol (bukti positif §2). Syarat basis nonnol pada versi integer penuh sengaja dibuat kuat agar definisi aman untuk semua tanda. Tidak berarti bahwa semua ekspresi pangkat positif wajib berbasis nonnol.

| Operasi | Hukum pada basis nonnol, indeks integer |
|---|---|
| Produk | $a^pa^q=a^{p+q}$ |
| Hasil bagi | $a^p/a^q=a^{p-q}$ |
| Pangkat pangkat | $(a^p)^q=a^{pq}$ |
| Pangkat produk | $(ab)^q=a^qb^q$ |
| Pangkat hasil bagi | $(a/b)^q=a^q/b^q$ |

Eksponen rasional dan real akan memerlukan syarat lain; kita belum menyatakan aturan berbasis negatif berlaku untuk pangkat pecahan sembarang.

Kredit: R2 §2.7, §3.7 dan R1 Bab 3 §3 hlm. 71–72 untuk generalisasi hukum pangkat; seluruh bukti kasus integer disajikan eksplisit.

#### 6. Memindahkan faktor tanpa mengubah nilai

Dalam percakapan kita sering mengatakan "pindahkan pangkat negatif ke penyebut". Hal itu sebenarnya identitas dari definisi invers. Misal $x^{-3}y^5=y^5/x^3$ dengan $x\ne0$. Sebaliknya $a^2/b^{-4}=a^2 b^4$ dengan $b\ne0$ karena membagi dengan $1/b^4$ sama dengan mengalikan $b^4$. Yang diubah ialah **faktor utuh**, bukan tanda minus saja atau satu suku dari jumlah.

##### 6.1 Produk dengan lebih dari satu sifat basis

Sederhanakan $-12a^3b^{-5}(u^2-3u+5)^{-2}(u-4)^7$ dengan hanya eksponen positif. Faktor negatif $b^{-5}$, $(u^2-3u+5)^{-2}$ menjadi penyebut.

```math
-\frac{12a^3(u-4)^7}{b^5(u^2-3u+5)^2}.
```

Domain $b\ne0$, $u^2-3u+5\ne0$. Karena $u^2-3u+5=(u-3/2)^2+11/4>0$ untuk setiap real u, larangan efektif hanya $b\ne0$. Tidak perlu mengembangkan pangkat polinomial. Nilai $u=4$ atau $a=0$ sah, karena hanya menyebabkan pembilang nol.

Misal $6g^{-3}(g-2)^4(g-2)^{-9}$. Basis $g-2$ identik, jumlah indeks $4+(-9)=-5$, hasil $6/[g^3(g-2)^5]$ dengan $g\ne0,2$. Bila $g=2$, faktor positif $(g-2)^4$ memang nol, namun faktor negatif $(g-2)^{-9}$ tak terdefinisi. Produk nol kali ekspresi tak terdefinisi tidak bisa dinyatakan nol.

##### 6.2 Campuran produk dan hasil bagi

Sederhanakan

```math
\frac{24a^{-3}b^8c^{-2}}{9a^2b^{-4}d^5}.
```

Domain: $a,b,c,d\ne0$. $a,c$ dipangkatkan negatif di pembilang, $a,d$ berada dalam penyebut berpangkat positif, $b$ memiliki pangkat negatif di penyebut. Koefisien $24/9=8/3$; indeks $a$: $-3-2=-5$; $b$: $8-(-4)=12$; $c$: -2; $d$: -5. Jadi bentuk tanpa eksponen negatif ialah

```math
\frac{8b^{12}}{3a^5c^2d^5}.
```

Jika instruksi meminta **tanpa penyebut**, bentuk yang sesuai ialah $8\cdot3^{-1}a^{-5}b^{12}c^{-2}d^{-5}$. Dua representasi berbeda, nilai dan domain sama.

Contoh lainnya:

```math
\frac{(x-2)^5(y+3)^{-7}}{(x-2)^8(y+3)^{-9}}
=(x-2)^{-3}(y+3)^2=\frac{(y+3)^2}{(x-2)^3}.
```

Batas asli $x\ne2,y\ne-3$. Pada hasil akhir $y+3$ berpangkat positif di pembilang, tetapi batas $y\ne-3$ jangan dibuang. Bentuk sederhana mempunyai nilai di titik itu, sementara bentuk asal tidak.

##### 6.3 Pangkat negatif dari basis pecahan

Sederhanakan $\left(\frac{6m^{-2}n^5}{3m^4n^{-1}}\right)^{-3}$ dengan $m,n\ne0$. Cara pertama: bagian dalam $2m^{-6}n^6$. Pangkat luar -3 membuat

```math
2^{-3}m^{18}n^{-18}=\frac{m^{18}}{8n^{18}}.
```

Cara kedua: balik seluruh basis dahulu, lalu pangkatkan positif 3. Maka $\left(\frac{3m^4n^{-1}}{6m^{-2}n^5}\right)^3=(\frac12m^6n^{-6})^3$. Hasil identik. Perhatikan koefisien 2 juga menjadi kebalikan pangkat tiga. Jangan ingat bagian variabel saja.

Pangkat luar negatif membuat pembilang basis asli wajib nonnol. Untuk $\left(\frac{2x^2}{3y}\right)^{-2}$ syarat $x,y\ne0$, hasil $9y^2/(4x^4)$, dengan domain sama.

##### 6.4 Tidak memindahkan suku penjumlahan

Contoh $1/(1+x^{-2})$. Batas $x\ne0$, dan penyebut $1+1/x^2>0$. Kalikan pembilang dan penyebut dengan $x^2$:

```math
\frac1{1+x^{-2}}=\frac{x^2}{x^2+1},\qquad x\ne0.
```

Bukan $1+x^2$ dan bukan $x^2$. Pengali bekerja pada **seluruh** penyebut, termasuk suku konstanta 1. Hukum memindahkan faktor tidak dapat dipakai pada satu suku tanpa melakukan aljabar penjumlahan.

Untuk $\frac{7u^3}{11v^2}$ tanpa garis penyebut, tulis $7\cdot11^{-1}u^3v^{-2}$ dengan $v\ne0$. Jika instruksi meminta eksponen positif, bentuk asal justru sudah dalam format itu. "Sederhana" memiliki tujuan representasi, bukan satu bentuk wajib untuk segala kebutuhan.

Kredit: R2 §3.7.6–3.7.10 hlm. 154–156 dan latihan hlm. 157–162, pemindahan faktor di kedua arah, kelompok polinomial, pecahan bertingkat, format tanpa penyebut, pangkat majemuk dan nilai eksponen negatif.

#### 7. Evaluasi numerik berpangkat negatif

Hitung $2^{-3}+3^{-2}$. Kedua suku adalah bilangan rasional, bukan faktor identik. Ubah ke pecahan: $1/8+1/9=17/72$. Menjumlahkan indeks -3 dan -2 tidak sah karena operasi utamanya penjumlahan dan basis berbeda.

Hitung $\frac3{4^{-3}}+\frac2{5^{-2}}$. Pembagian oleh kebalikan memberi $3\cdot4^3+2\cdot5^2=192+50=242$. Kesalahan membaca $3/64+2/25$ mengabaikan bahwa penyebut sudah merupakan kebalikan.

Hitung

```math
\frac{2^{-1}+3^{-1}}{2^{-2}+3^{-2}}.
```

Pembilang $1/2+1/3=5/6$, penyebut $1/4+1/9=13/36$. Hasil $(5/6)/(13/36)=(5/6)(36/13)=30/13$. Tidak ada pembatalan suku antar pembilang dan penyebut tanpa terlebih dahulu menjadikannya produk.

Untuk $(-4)^3(-4)^{-1}$, basis identik $-4$, hasil $(-4)^2=16$. Tetapi $(-4)^{-3}(4)^3=-1$ karena basis berbeda tanda; masing-masing faktor ialah $-1/64$ dan 64. Pada $(-1)^{-1}(-1)^{-3}$, kedua faktor -1 sehingga produk 1. Syarat paritas tetap relevan ketika basis negatif dan indeks negatif.

Untuk $\frac{2^8-2^5}{3\cdot5-7}$, pembilang $256-32=224$, penyebut $15-7=8$, hasil 28. Kita juga boleh memfaktorkan pembilang $2^5(2^3-1)=224$. Ini berbeda dari mencoret pangkat melalui tanda pengurangan. Perhitungan tetap harus menghormati struktur.

Kredit: R2 hlm. 156, 160–162, latihan numerik dengan eksponen negatif, pembagian di penyebut, basis negatif, pecahan berisi jumlah, serta review.

#### 8. Checklist metode

1. Tulis batas domain ekspresi asli. Pangkat nol/negatif membutuhkan basis nonnol; setiap penyebut harus terdefinisi dan tidak nol.
2. Cari operasi utama dan semua kelompok. Jika ada pangkat luar, sederhanakan bagian dalam atau pangkatkan seluruh faktor secara konsisten.
3. Pisahkan koefisien dan faktor simbolis, kumpulkan indeks per basis identik dengan tanda yang benar.
4. Ketika membagi, kurangi seluruh indeks penyebut dalam kurung. Ketika mempangkatkan pangkat, kalikan indeks.
5. Pilih bentuk akhir yang diminta (eksponen positif saja atau tanpa penyebut), lalu periksa kembali batas yang hilang dari bentuk sederhana.
6. Bila menguji numerik, pilih nilai sah termasuk negatif bila diperbolehkan; tetapi identitas harus dibuktikan melalui hukum umum.

Review R2 §2.7 dan §3.7 mengingatkan kita pada distributivitas, klasifikasi integer, prioritas operasi, hukum sebelumnya dan substitusi bertanda. Kerjakan latihan berikut dalam rangkaian; latihan dibuat baru untuk menguji setiap keterampilan itu.

#### 9. Latihan bertingkat

Semua indeks simbolis yang disebut bilangan asli berarti integer positif untuk latihan ini, kecuali dinyatakan lain. Semua variabel real, pertahankan domain asli. Jika instruksi "eksponen positif saja", bilangan berpangkat nol yang terdefinisi harus dihitung menjadi 1.

##### A. Makna dan bukti

1. Buktikan $(a^m)^n=a^{mn}$ untuk $m,n>0$ integer.
2. Buktikan $(ab)^n=a^nb^n$ untuk $n>0$, termasuk basis nol, dan identifikasi sifat real yang diperlukan.
3. Buktikan $(a/b)^n=a^n/b^n$ untuk $n>0$, dengan syarat penyebut.
4. Berikan penyangkal bahwa $(u+v)^3=u^3+v^3$ selalu.
5. Tentukan kebalikan perkalian $-9,2/11,-5/8,u^6$ ($u\ne0$).
6. Buktikan keunikan invers dan alasan nol tidak memilikinya.
7. Turunkan definisi $a^{-n}$ sebagai perluasan hukum produk yang konsisten.
8. Buktikan hukum produk ketika kedua eksponen negatif.
9. Buktikan hukum produk jika tanda eksponen berbeda, termasuk ketiga kasus selisih.
10. Buktikan pangkat dari pangkat untuk eksponen luar negatif.
11. Buktikan hukum pangkat hasil bagi untuk indeks negatif.
12. Jelaskan mengapa $(0^3)^0$ tak terdefinisi sedangkan $(a^3)^0=1$ ketika $a\ne0$.

##### B. Pangkat majemuk

13. Sederhanakan $(a^6)^4$.
14. Sederhanakan $(x^{12})^5$.
15. Sederhanakan $(r^{\triangle})^{\square}$.
16. Sederhanakan $(uv)^{\star}$.
17. Sederhanakan $(-3st)^4$.
18. Sederhanakan $(5a^3b^4c)^3$.
19. Sederhanakan $(2p^4q^2r^3s^5t^2)^5$.
20. Sederhanakan $[6z^3(t-1)^2]^2$.
21. Sederhanakan $[(a-3)(a+4)^2]^4$.
22. Sederhanakan $(a^{p+1}b^{2q})^3$.
23. Sederhanakan $(8x^3y^5)^0$.
24. Sederhanakan $\left(\frac{3}{4}a^2b^5\right)^3$.
25. Sederhanakan $(3x^2y)^3(2xy^4)^2$.
26. Sederhanakan $(u^2v^3)^4(u^3v^2)^2$.
27. Sederhanakan $\frac{(8a^4b^3)^2}{(4a^2b)^2}$.
28. Sederhanakan $\frac{(t^8v^5)^3}{(t^2v)^5}$.
29. Sederhanakan $\frac{(5a^4b^2)^4(3a^2b)^2}{(15a^3b^3)^2}$.
30. Sederhanakan $\left(\frac{3x^2}{7y^3}\right)^2$.
31. Sederhanakan $\left(\frac{4^2p^3q^7}{3^2q^2r^4}\right)^3$.
32. Sederhanakan $\left[\frac{3x^2(y+4)^3}{2(x-1)}\right]^4$.
33. Sederhanakan $\left(\frac{12x^5y^3}{4x^2y}\right)^3$.
34. Sederhanakan $\frac{(x^{n+4})^3}{x^{2n}}$.
35. Sederhanakan $\frac{(3a^\triangle b^\square)^\circ}{(5x^\star y)^\triangle}$.
36. Sederhanakan $\left(\frac{2a^\triangle b^\square}{5a^\star b^\circ}\right)^0$.

##### C. Pangkat negatif dan bentuk campuran

37. Tulis hanya dengan eksponen positif $t^{-6}$.
38. Tulis hanya dengan eksponen positif $(4a)^{-3}$.
39. Tulis hanya dengan eksponen positif $(x-8)^{-12}$.
40. Tulis hanya dengan eksponen positif $(r+5)^{-(-3)}$.
41. Tulis hanya dengan eksponen positif $3x^4y^{-5}z^{-2}$.
42. Tulis hanya dengan eksponen positif $5a^{-3}b^4c^{-5}d^7e^{-1}$.
43. Tulis hanya dengan eksponen positif $7p^3(p+2)^{-4}(q-3)^2$.
44. Tulis hanya dengan eksponen positif $(x^2+1)^{-3}(x^3-2)^{-2}$.
45. Tulis hanya dengan eksponen positif $4b^{-5}(b^2-2)^{-3}(a+6)^4$.
46. Tulis hanya dengan eksponen positif $(3x^{-3})(-5x^7y^{-4})$.
47. Tulis hanya dengan eksponen positif $(2p^{-3}q^{-4}r)(6p^6q^{-2}r^{-3})$.
48. Tulis hanya dengan eksponen positif $(a-2)^3(a-2)^{-11}$.
49. Tulis hanya dengan eksponen positif $(c+9)^{-5}(c+9)^{-2}(c+9)^8$.
50. Tulis hanya dengan eksponen positif $7a^4b^{-5}(a^2+2)^{-3}\cdot 3a^{-2}b(a^2+2)^5$.
51. Tulis hanya dengan eksponen positif $2^4x^2 2^{-4}x^{-2}$.
52. Tulis hanya dengan eksponen positif $\frac{1}{z^{-9}}$.
53. Tulis hanya dengan eksponen positif $\frac{8}{m^3n^{-5}}$.
54. Tulis hanya dengan eksponen positif $\frac{35u^{-7}v^6w^{-4}}{14u^{-3}v^{-2}t^{-5}}$.
55. Tulis hanya dengan eksponen positif $\frac{12a^4b^3c^8}{18a^7b^3c^2}$.
56. Tulis hanya dengan eksponen positif $\frac{3^7x^{-4}y^5}{3^{-2}x^3y^2}$.
57. Tulis hanya dengan eksponen positif $\frac{(x+7)^4(y-1)^{-3}}{(x+7)^6(y-1)^{-9}}$.
58. Tulis hanya dengan eksponen positif $\frac{20(a^2+7)^{-4}b^3c^{-6}}{2^{-3}(a^2+7)^{-5}b^{-1}d^2}$.
59. Tulis hanya dengan eksponen positif $(y^8)^{-4}$.
60. Tulis hanya dengan eksponen positif $(z^{-5})^3$.
61. Tulis hanya dengan eksponen positif $(h^{-4})^{-5}$.
62. Tulis hanya dengan eksponen positif $(a^0)^{-3}$.
63. Tulis hanya dengan eksponen positif $(2u^{-3}v^4)^{-2}$.
64. Tulis hanya dengan eksponen positif $(a^{-2}b^3c^0)^4$.
65. Tulis hanya dengan eksponen positif $\left(\frac{y^4}{x^{-5}}\right)^3$.
66. Tulis hanya dengan eksponen positif $\left(\frac{a^{-4}}{b^{-3}}\right)^{-2}$.
67. Tulis hanya dengan eksponen positif $\left(\frac{4b}{a^3}\right)^{-4}$.
68. Tulis hanya dengan eksponen positif $\left(\frac{7^{-1}a^4 b^{-5}}{x^{-3}y^2}\right)^2$.
69. Tulis hanya dengan eksponen positif $\left(\frac{8m^{-3}n^6}{4m^{-5}n^2}\right)^3$.
70. Tulis hanya dengan eksponen positif $\left(\frac{r^7s^{-2}}{m^{-4}n^3}\right)^{-2}$.
71. Tulis tanpa garis penyebut $\frac{6p^3q^7}{5r^4}$.
72. Tulis tanpa garis penyebut $\frac{28m^{-4}n^5}{7^{-1}x^6}$.

##### D. Evaluasi numerik dan review

73. Hitung atau sederhanakan $8^{-2}$.
74. Hitung atau sederhanakan $(-3)^{-3}$.
75. Hitung atau sederhanakan $-5^{-2}$.
76. Hitung atau sederhanakan $(-7)^{-1}$.
77. Hitung atau sederhanakan $12\cdot2^{-3}$.
78. Hitung atau sederhanakan $3^{-2}2^{-4}$.
79. Hitung atau sederhanakan $2^{-1}5^{-1}7^{-1}$.
80. Hitung atau sederhanakan $10^{-3}+7\cdot10^{-3}$.
81. Hitung atau sederhanakan $(-6)^4(-6)^{-2}$.
82. Hitung atau sederhanakan $(-3)^{-3}3^3$.
83. Hitung atau sederhanakan $(2^2)(2^{-5})$.
84. Hitung atau sederhanakan $\frac{5}{3^{-3}}$.
85. Hitung atau sederhanakan $\frac{4^{-1}}{7^{-2}}$.
86. Hitung atau sederhanakan $\frac{3^4-9}{3^{-2}}$.
87. Hitung atau sederhanakan $\frac{2^{-1}+5^{-1}}{2^{-2}+5^{-2}}$.
88. Hitung atau sederhanakan $\frac{2^9-2^4}{3\cdot12-5}$.
89. Hitung atau sederhanakan $(2/3)^{-4}$.
90. Hitung atau sederhanakan $(6a^2b^0)^3$.
91. Hitung atau sederhanakan $-19+8$.
92. Hitung atau sederhanakan $14-(-9)$.
93. Hitung atau sederhanakan $(-4)(-7)+3(-6)$.
94. Buktikan tidak ada integer terkecil.
95. Distribusikan $6t(4a-9)$ dan sederhanakan $(3t^2u)(7tu^5)$.
96. Sederhanakan $\frac{42x^9y^6z^0}{14x^4y^2}$.
97. Hitung $\frac{(7-4)^2+(2+3)^3+2}{5^2-2\cdot4-1}$.
98. Hitung $M=(-2k-7t)/(kt+8)$ bila $k=5,t=-2$.

#### 10. Pembahasan

##### A. Makna dan bukti

1. Hasil kali $n$ salinan $a^m$ berisi $mn$ faktor a. Asosiativitas memberi $a^{mn}$, juga saat $a=0$.
2. $n$ salinan produk $ab$ dapat dikelompokkan menjadi $n$ faktor a dan $n$ faktor b oleh komutativitas/asosiativitas. Jika salah satu nol, kedua ruas nol.
3. Mengalikan $n$ pecahan memberi hasil kali seluruh pembilang dibagi hasil kali seluruh penyebut, $a^n/b^n$. $b\ne0$ menjamin semua penyebut terdefinisi dan nonnol.
4. $u=2,v=1$: hasil pangkat jumlah 27, jumlah pangkat 9.
5. $-1/9,11/2,-8/5,1/u^6$; masing-masing hasil kali dengan asalnya 1.
6. Jika $ab=ac=1$, bagi $a\ne0$ sehingga $b=c$. $0b=0$ untuk setiap b, tidak pernah 1.
7. Konsistensi hukum produk menuntut $a^na^{-n}=a^0=1$. Karena $a^n$ nonnol, invers unik $1/a^n$ memaksa pilihan definisi itu.
8. Tulis $p=-m,q=-n$. Produk $1/(a^ma^n)=1/a^{m+n}=a^{p+q}$ untuk $a\ne0$.
9. Komutativitas mengizinkan indeks positif $m$ pertama. $a^ma^{-n}=a^m/a^n$; jika $m>n$ hasil $a^{m-n}$, jika sama 1, jika $m<n$ hasil $1/a^{n-m}=a^{m-n}$.
10. $q=-r$, $r>0$. $(a^p)^q=1/(a^p)^r=1/a^{pr}=a^{-pr}$ untuk $a\ne0$. Jika $p=0$, kedua ruas 1.
11. $(a/b)^{-r}=1/(a/b)^r=1/(a^r/b^r)=b^r/a^r=a^{-r}/b^{-r}$, syarat $a,b\ne0$.
12. $0^3=0$, jadi pangkat luar $0^0$ tak didefinisikan. Jika $a\ne0$, produk tiga faktor nonnol pun nonnol dan pangkat luar bernilai 1.

##### B. Pangkat majemuk

13. $a^{6\cdot4}=a^{24}$. Basis a boleh nol.
14. $x^{60}$. Kalikan indeks 12 dan 5.
15. $r^{\triangle\square}$. Kedua indeks integer positif sesuai asumsi.
16. $u^\star v^\star$. Pangkat dikenakan pada kedua faktor.
17. $81s^4t^4$. Koefisien (−3)^4=81.
18. $125a^9b^{12}c^3$. 5³=125 dan indeks 3,4,1 masing-masing dikali 3.
19. $32p^{20}q^{10}r^{15}s^{25}t^{10}$. Pangkat kelima diberikan ke setiap faktor.
20. $36z^6(t-1)^4$. Kelompok t−1 tetap satu basis.
21. $(a-3)^4(a+4)^8$. Kedua kelompok basis berbeda.
22. $a^{3p+3}b^{6q}$. Kalikan keseluruhan indeks dengan 3.
23. $1,\ x,y\ne0$. Basis keseluruhan harus nonnol.
24. $\frac{27}{64}a^6b^{15}$. Pangkat koefisien adalah (3/4)³.
25. $108x^8y^{11}$. Koefisien 27·4=108; x:6+2, y:3+8.
26. $u^{14}v^{16}$. Indeks u:8+6; v:12+4.
27. $4a^4b^4,\ a,b\ne0$. Pisahkan koefisien (8/4)^2 dan pangkat dari selisih indeks.
28. $t^{14}v^{10},\ t,v\ne0$. t:24−10; v:15−5.
29. $25a^{14}b^4,\ a,b\ne0$. Koefisien 5⁴·3²/15²=25; a:16+4−6=14; b:8+2−6=4.
30. $\frac{9x^4}{49y^6},\ y\ne0$. x boleh nol karena pembilang berpangkat positif.
31. $\frac{4^6p^9q^{15}}{3^6r^{12}},\ q,r\ne0$. Kelompok q disederhanakan menjadi q⁵ sebelum pangkat luar.
32. $\frac{81x^8(y+4)^{12}}{16(x-1)^4},\ x\ne1$. Pangkatkan setiap faktor, y boleh −4.
33. $27x^9y^6,\ x,y\ne0$. Di dalam diperoleh 3x³y²; pangkat tiga memberi hasil.
34. $x^{n+12},\ x\ne0$. Selisih 3(n+4)−2n=n+12.
35. $\frac{3^\circ a^{\triangle\circ} b^{\square\circ}}{5^\triangle x^{\star\triangle}y^\triangle},\ x,y\ne0$. Indeks simbol arbitrer; masing-masing pangkat luar dikenakan pada semua faktor.
36. $1,\ a,b\ne0$. Penyebut dan seluruh basis luar harus nonnol.

##### C. Pangkat negatif dan bentuk campuran

37. $1/t^6,\ t\ne0$. Definisi.
38. $1/(64a^3),\ a\ne0$. Ambil invers basis berpangkat tiga.
39. $1/(x-8)^{12},\ x\ne8$. Kelompok basis utuh.
40. $(r+5)^3$. Indeks sebenarnya +3, jadi r=−5 sah.
41. $3x^4/(y^5z^2),\ y,z\ne0$. Pindahkan faktor negatif utuh.
42. $5b^4d^7/(a^3c^5e),\ a,c,e\ne0$. Setiap basis negatif pindah penyebut.
43. $7p^3(q-3)^2/(p+2)^4,\ p\ne-2$. Basis q−3 boleh nol.
44. $1/[(x^2+1)^3(x^3-2)^2],\ x^3\ne2$. x²+1 selalu positif.
45. $4(a+6)^4/[b^5(b^2-2)^3],\ b\ne0,\ b^2\ne2$. Domain berasal dari kedua kelompok negatif.
46. $-15x^4/y^4,\ x,y\ne0$. x:−3+7=4.
47. $12p^3/(q^6r^2),\ p,q,r\ne0$. Indeks p:3, q:−6, r:−2.
48. $1/(a-2)^8,\ a\ne2$. Jumlah indeks −8.
49. $c+9,\ c\ne-9$. Jumlah indeks 1, batas tetap.
50. $21a^2(a^2+2)^2/b^4,\ a,b\ne0$. Kelompok kuadrat positif, kelompok lain mengikuti syarat asal.
51. $1,\ x\ne0$. Kedua indeks menjadi nol.
52. $z^9,\ z\ne0$. Pembagian oleh invers.
53. $8n^5/m^3,\ m,n\ne0$. Pindah n⁻⁵ dari penyebut.
54. $\frac{5v^8 t^5}{2u^4w^4},\ u,v,w,t\ne0$. Koefisien 35/14; u:−4, v:8, w:−4, t:5.
55. $2c^6/(3a^3),\ a,b,c\ne0$. Indeks b nol; domain b tetap.
56. $\frac{3^9 y^3}{x^7},\ x,y\ne0$. 3:7−(−2)=9, x:−7, y:3.
57. $\frac{(y-1)^6}{(x+7)^2},\ x\ne-7,\ y\ne1$. Indeks −2 dan +6.
58. $\frac{160(a^2+7)b^4}{c^6d^2},\ b,c,d\ne0$. 20÷2⁻³=160; kelompok a²+7 selalu positif.
59. $1/y^{32},\ y\ne0$. Kalikan 8 dengan −4.
60. $1/z^{15},\ z\ne0$. Kalikan −5 dengan 3.
61. $h^{20},\ h\ne0$. Dua tanda negatif pada indeks dikali.
62. $1,\ a\ne0$. Basis dalam pangkat nol harus terdefinisi.
63. $u^6/(4v^8),\ u,v\ne0$. Basis keseluruhan nonnol, indeks tiap faktor dikali −2.
64. $b^{12}/a^8,\ a,c\ne0$. b boleh nol karena pangkat luar positif.
65. $x^{15}y^{12},\ x\ne0$. Dalam kurung x⁵y⁴; y boleh nol.
66. $a^8/b^6,\ a,b\ne0$. Pangkat negatif membalik seluruh pecahan.
67. $a^{12}/(256b^4),\ a,b\ne0$. Baik a sebagai penyebut maupun b sebagai pembilang nonnol.
68. $\frac{a^8x^6}{49b^{10}y^4},\ b,x,y\ne0$. a boleh nol; seluruh pangkat luar positif.
69. $8m^6n^{12},\ m,n\ne0$. Basis dalam 2m²n⁴.
70. $s^4 n^6/(r^{14}m^8),\ r,s,m,n\ne0$. Basis dalam r⁷m⁴/(s²n³), balik dan kuadratkan.
71. $6\cdot5^{-1}p^3q^7r^{-4},\ r\ne0$. Khusus soal ini, tulis tanpa garis penyebut.
72. $196m^{-4}n^5x^{-6},\ m,x\ne0$. Khusus soal ini, tulis tanpa garis penyebut; 28·7=196.

##### D. Evaluasi numerik dan review

73. $1/64$.
74. $-1/27$.
75. $-1/25$.
76. $-1/7$.
77. $12/8=3/2$.
78. $1/(9\cdot16)=1/144$.
79. $1/70$.
80. $8/1000=1/125$.
81. $(-6)^2=36$.
82. $-1$.
83. $2^{-3}=1/8$.
84. $5\cdot27=135$.
85. $(1/4)\cdot49=49/4$.
86. $(81-9)\cdot9=648$.
87. $(7/10)/(29/100)=70/29$.
88. $(512-16)/31=16$.
89. $(3/2)^4=81/16$.
90. $216a^6,\ b\ne0$.
91. $-11$.
92. $23$.
93. $28-18=10$.
94. Jika k integer, k−1 integer dan lebih kecil. Jadi setiap calon terkecil memiliki penyangkal.
95. $24at-54t$; produk $21t^3u^6$.
96. $3x^5y^4$ pada $x,y,z\ne0$.
97. Pembilang $9+125+2=136$, penyebut $25-8-1=16$, hasil $17/2$.
98. Pembilang $-10+14=4$, penyebut $-10+8=-2\ne0$, hasil $-2$.

#### 11. Evaluasi penguasaan tanpa kunci

1. Buktikan hukum pangkat dari produk dengan menyebutkan komutativitas dan asosiativitas.
2. Buktikan hukum hasil bagi pangkat positif dan negatif serta syarat setiap basis.
3. Buktikan $(a^p)^q=a^{pq}$ untuk seluruh integer pada basis nonnol.
4. Jelaskan alasan keunikan pilihan makna eksponen negatif dan beri penyangkal bahwa eksponen negatif selalu menghasilkan angka negatif.
5. Sederhanakan $[5r^4(s+2)^3]^3$.
6. Sederhanakan $\left(\frac{12u^5v^3}{8u^2v}\right)^4$ dengan dua metode serta domain.
7. Sederhanakan $\frac{(2a^5b^3)^2(3a^2b^4)^3}{(6a^4b^3)^2}$.
8. Sederhanakan $(p^{m+1}q^{n+2})^r$ untuk indeks positif.
9. Selesaikan nilai $\left(\frac{6x^3(y-1)^2}{3(y-1)(x+2)}\right)^0$ dan larangan asal.
10. Ubah $-4^{-3},(-4)^{-3},(-4)^{-2},4^{-(-3)}$ menjadi nilai eksak.
11. Sederhanakan $(x^{-7})^{-3}$ dengan domain.
12. Sederhanakan $5a^{-2}(b^2+1)^{-3}(a-5)^4$ dengan eksponen positif saja.
13. Sederhanakan $\frac{18m^{-5}n^8}{24m^2n^{-3}}$ dalam format positif dan tanpa penyebut.
14. Sederhanakan $\left(\frac{3p^{-4}q^6}{2p^3q^{-5}}\right)^{-2}$.
15. Sederhanakan $\frac{3^4 a^{-3} b^0}{3^{-2}a^4}$ dan domain.
16. Berikan penyangkal bahwa $1/(x^{-1}+y^{-1})=x+y$; tulis bentuk ekuivalen beserta domain.
17. Hitung $\frac{3^{-1}+6^{-1}}{3^{-2}+6^{-2}}$.
18. Hitung $\frac5{2^{-4}}-4(3^{-2})$.
19. Tentukan semua solusi $(x-3)^0=1$ dan alasan pembatasan.
20. Tentukan $M=(-4k-3t)/(kt+5)$ untuk $k=3,t=-2$, cek penyebut.
21. Buktikan tidak ada integer terkecil.
22. Sederhanakan $(4x^0y^2)^3$ dan domain; hitung $-8+12-(5-(-3))+(-4)(-2)$.

Target 19/22, dengan 1–4, 9, 13–16 dan 19 benar secara alasan. Bila masih memindahkan suku di bawah penjumlahan, ulangi §6. Bila nilai hasil benar namun domain salah, coba tiap faktor yang menjadi nol dan telusuri ekspresi asli.

**Audit:** R2 §2.7 dan §3.7 dituntaskan bersama prasyarat Bagian A. R1 Bab 3 §3 tetap terbuka untuk akar orde $n$, pangkat rasional, hukum POW pada domain terkait, rasionalitas dan seluruh tipe persamaan berpangkat. Berikutnya: 2.3 C notasi ilmiah, lalu 2.3 D akar dan pangkat rasional.

### Bab 2.3 C — Notasi ilmiah: skala, pangkat sepuluh dan ketelitian

#### 1. Sebuah bilangan dapat mempunyai banyak tulisan

Bayangkan sebuah gudang benda-benda kecil. Satu benda memiliki massa $0.0000047$ kilogram, sedangkan jumlah benda adalah $12\,000\,000$. Untuk mengetahui massa seluruh isi gudang, kita harus mengalikan dua angka yang tampak sangat berbeda. Jika ada satu nol yang tertukar pada kedua angka tersebut, jawaban bisa menjadi sepuluh kali lebih besar atau sepuluh kali lebih kecil. Daripada meminta mata kita menghitung semua nol, aljabar menawarkan cara memisahkan ukuran kasar dari detail angka yang penting.

Tuliskan

```math
12\,000\,000=1.2\cdot 10^7,\qquad
0.0000047=4.7\cdot 10^{-6}.
```

Kedua tanda sama dengan merupakan **kesamaan eksak**. Bentuk di kanan tidak dibulatkan. Kita dapat membuktikan nilai yang sama dengan mengalikan menurut definisi pangkat. Ketika dua angka dikalikan, bagian kecil $1.2$ dan $4.7$ dapat dikalikan terpisah dari pangkat sepuluh. Hukum yang telah kita pelajari pada [Bab 2.3 A](books/basic-math/ch02-03-exponents.md) dan [Bab 2.3 B](books/basic-math/ch02-03b-integer-powers.md) akan memberi hasil $5.64\cdot10^1=56.4$ kilogram. Kita belum menyatakan bahwa gudang tersebut nyata: ini sebuah model hipotetis dengan angka masukan yang diberikan, bukan hasil pengukuran.

Sebelum memulai, uji tiga kemampuan. Berapakah $10^3$, $10^{-3}$, dan $10^0$? Menurut definisi pangkat, jawabannya $1000$, $1/1000=0.001$, dan $1$. Apakah $-10^3=10^{-3}$? Tidak: yang pertama adalah lawan dari seribu, yang kedua adalah kebalikan dari seribu. Satu tanda negatif memiliki makna berbeda tergantung letaknya. Perbedaan ini akan menentukan hampir seluruh metode bab ini.

**Tujuan.** Kita akan memindahkan desimal sebagai konsekuensi nilai tempat, bukan resep hafalan; memilih satu representasi baku bagi setiap bilangan nonnol; membuktikan aturan perkalian, pembagian, pangkat, serta penjumlahan dan pengurangan yang memakai skala sama; membaca pengukuran dan konversi satuan; serta membedakan representasi eksak dari angka yang telah dibulatkan.

**Sumber.** [R2 Ellis–Burzynski, Elementary Algebra, §3.8 hlm. 163–170](REFERENCES.md#r2) (PDF hlm. 171–178; sampai sebelum §3.9): seluruh konversi dua arah, perkalian, kuadrat, penerapan skala, dan review. Bab ini memperluas dengan bilangan bertanda, nol, keunikan, operasi selain perkalian, dan pembulatan agar teknik dapat dipahami, bukan karena semua perluasan tersebut diajarkan di seksi R2 itu. Latihan dan model dibuat orisinal.

##### 1.1 Kartu terminologi

| Istilah | Asal kata | Arti dalam bab ini |
|---|---|---|
| Notasi ilmiah (*scientific notation*) | Scientific melalui Prancis dan Latin Abad Pertengahan *scientificus*, dari *scientia*, pengetahuan. Notation berhubungan dengan Latin *notatio*, penandaan (H12). | Bilangan nonnol ditulis sebagai koefisien yang nilai mutlaknya di antara 1 dan 10 (10 tidak termasuk) dikalikan pangkat integer dari 10. |
| Bentuk baku (*standard form*) | Standard melalui Anglo-Prancis *estandard*, semula untuk panji atau tanda yang menjadi acuan. | Karena buku R2 menyebut tulisan desimal biasa *standard form*, kita menamakannya **bentuk desimal biasa**; bentuk baku notasi ilmiah berarti bentuk ternormalisasi. Jangan menganggap keduanya sama dalam semua buku. |
| Koefisien (*coefficient*) | Latin Baru *coefficiens*, unsur *co-* bersama dan *efficiens*, yang menghasilkan atau menyelesaikan. | Faktor $a$ dalam $a\cdot10^n$; ia bukan eksponen. |
| Normalisasi (*normalization*) | *Normal* dari Latin *normalis*, dari *norma*, aturan/acuan; *normalize* berarti membawa ke aturan yang dipilih. | Menulis lagi pasangan $(a,n)$ sehingga $1\leq \lvert a\rvert<10$, sambil mempertahankan nilai produk. Nol dikecualikan. |
| Orde skala (*order of magnitude*) | Order berakar pada Latin *ordo*, susunan; magnitude dari Latin *magnitudo*, kebesaran (H14, H17). | Di sini orde skala adalah indeks integer $n$ yang membatasi $\lvert x\rvert$ antara $10^n$ dan $10^{n+1}$. Bukan definisi pembulatan ke pangkat sepuluh terdekat yang kadang dipakai dalam sains. |
| Angka penting (*significant digits*) | Significant dari Latin *significare*, menandakan. | Digit yang sengaja dilaporkan dari digit nonnol pertama sampai digit terakhir yang dipertahankan dalam koefisien. Nol di antara digit penting dan nol terakhir yang ditulis sengaja juga dihitung. |
| Pembulatan (*rounding*) | Round dari Latin *rotundus*, bulat; pemakaian pada bilangan berhubungan dengan makna hasil pendekatan. | Memilih kelipatan suatu langkah pelaporan yang terdekat; jika ada dua pilihan sama dekat, diperlukan aturan ikatan. Tidak selalu merupakan kesamaan. |
| Presisi (*precision*) | Prancis *précision* dan Latin *praecisio*, pemotongan/pembatasan. | Dalam konteks pelaporan angka, rincian digit yang dipertahankan; dalam ilmu ukur presisi pengukuran menyangkut konsistensi hasil berulang. Banyak digit tidak membuktikan alat benar. |

Kredit etimologi: [H12](REFERENCES.md#h12), [H14](REFERENCES.md#h14), [H17](REFERENCES.md#h17), [H21](REFERENCES.md#h21). Asal kata tidak menentukan kebenaran teorema. Definisi di bab ini dinyatakan sendiri secara matematis.

#### 2. Mengapa faktor sepuluh mengubah nilai tempat?

##### 2.1 Nilai tempat sebelum menggeser titik

Jika kita menulis $65.204$, digit 6 mewakili puluhan, 5 satuan, 2 persepuluhan, 0 perseratusan, dan 4 perseribuan. Oleh sebab itu

```math
65.204=6\cdot10^1+5\cdot10^0+2\cdot10^{-1}+0\cdot10^{-2}+4\cdot10^{-3}.
```

Kalikan setiap suku dengan 10. Distribusi mengizinkan kita membawa faktor 10 ke setiap suku, lalu hukum hasil kali pangkat basis sama menaikkan indeks setiap suku satu tingkat.

```math
\begin{aligned}
10\cdot65.204
&=6\cdot10^2+5\cdot10^1+2\cdot10^0+0\cdot10^{-1}+4\cdot10^{-2}\\
&=652.04.
\end{aligned}
```

Jika sebaliknya kita membagi dengan sepuluh, artinya kita mengalikan masing-masing suku dengan $10^{-1}$ dan semua indeks turun satu. Kita memperoleh $6.5204$. Bukan titiknya yang membuat nilai berubah; nilai tempat digit berubah karena operasi aritmetika, kemudian titik desimal ditulis ulang agar sesuai dengan nilai tempat baru.

Untuk bilangan desimal berhingga, tulislah $x=\sum_{j=L}^U d_j10^j$ (bila $x\ge0$), di mana $d_j$ adalah digit $0$ sampai $9$ dan $L,U$ bilangan bulat. Simbol $\sum$ adalah huruf besar sigma Yunani, di sini singkatan penjumlahan satu per satu dari indeks $L$ sampai $U$; notasi indeks pada Bab 1.4 mempersiapkan cara membacanya. Pembahasan sistematis sigma akan datang di unit 14.1. Jangan jadikan notasi ini prasyarat baru. Distribusi berulang memberikan

```math
10^k x=\sum_{j=L}^{U}d_j10^{j+k}.
```

Dengan demikian, perpindahan tempat sebanyak $k$ adalah teorema nilai tempat dan hukum pangkat, bukan aturan yang menuntut kepercayaan tanpa alasan. Untuk $k>0$ hasil desimal bergeser ke kanan sebanyak $k$ posisi relatif terhadap digit; untuk $k<0$ ke kiri sebanyak $|k|$. Jika diperlukan posisi yang belum memiliki digit, isi dengan nol. Untuk $x<0$, berlaku $10^kx=-(10^k|x|)$ karena distribusi.

##### 2.2 Dua tindakan yang berbeda: mengubah angka dan menulis ulang angka

Perhatikan $47200$. Membaginya dengan 10000 menghasilkan $4.72$. Namun **menulis ulang** $47200$ sebagai $4.72\cdot10^4$ tidak mengubah nilai. Faktor $10^4$ mengembalikan pembagian yang kita lakukan. Dengan kata lain,

```math
x=(x/10^k)\cdot10^k.
```

Hal ini benar untuk setiap $x$ dan setiap integer $k$, sebab $10^k$ tidak pernah nol. Kita bisa menulis $47200=47.2\cdot10^3=0.472\cdot10^5$. Semua pasangan benar sebagai hasil kali, tetapi jika setiap orang bebas memilih ukuran koefisien, membandingkan angka menjadi tidak konsisten.

Buat tabel kecil berikut. Baris terakhir menunjukkan bahwa tanda minus pada nilai bilangan tidak bergantung pada tanda eksponen.

| Nilai $x$ | Tulisan sebagai hasil kali yang setara | Bentuk baku notasi ilmiah |
|---|---|---|
| $560$ | $56\cdot10^1$ | $5.6\cdot10^2$ |
| $0.042$ | $42\cdot10^{-3}$ | $4.2\cdot10^{-2}$ |
| $-0.0083$ | $-83\cdot10^{-4}$ | $-8.3\cdot10^{-3}$ |
| $9.25$ | $0.925\cdot10^1$ | $9.25\cdot10^0$ |

**Noncontoh:** $0.042=4.2\cdot10^2$ salah, karena ruas kanan 420. Sebaliknya $0.042=0.42\cdot10^{-1}$ benar sebagai persamaan tetapi belum baku. Membedakan salah nilai dan salah format akan membantu ketika memeriksa pekerjaan.

Kredit: R2 hlm. 163–166, konvensi pergeseran titik dan pangkat sepuluh; pembuktian nilai tempat dan tanda di atas pengembangan dari hukum pangkat bab terdahulu.

#### 3. Bentuk baku: satu skala, satu koefisien

##### 3.1 Definisi dan batas

**Definisi:** untuk $x\ne0$, tulisan $x=a\cdot10^n$ disebut notasi ilmiah baku apabila

```math
n\in\mathbb Z,\qquad 1\le |a|<10.
```

Kita sengaja mengambil rentang setengah tertutup, karena jika 10 diizinkan, $10\cdot10^n$ dan $1\cdot10^{n+1}$ keduanya baku. Jika 1 tidak diizinkan, pangkat sepuluh murni seperti $100$ tidak mendapatkan tulisan baku. Kedua batas memiliki pekerjaan berbeda.

Contoh: $-6\cdot10^8$ memenuhi definisi. $30\cdot10^7$ tidak, meskipun nilainya sama dengan $3\cdot10^8$. $4.2\cdot10^{1/2}$ belum baku karena eksponen bukan integer. Kita belum mendefinisikan eksponen pecahan dalam bab ini; tidak ada alasan memakainya sebagai skala desimal.

Bilangan 0 tidak mempunyai bentuk yang memenuhi $1\le |a|<10$ karena $10^n>0$ dan setiap $a$ yang memenuhi syarat nonnol. Dalam matematika cukup tulis $0$. Dalam suatu format laporan boleh memakai $0\cdot10^0$ sebagai konvensi khusus; tidak ada eksponen baku unik untuk nol. Jangan memaksakan proses menggeser nol terus-menerus.

##### 3.2 Keberadaan dan keunikan

Untuk desimal berhingga nonnol adanya bentuk baku mudah ditunjukkan: cari digit nonnol pertama, lihat nilai tempatnya $10^n$, faktor $10^n$ keluar dari **seluruh** nilai, lalu koefisien mutlak memiliki satu digit nonnol di depan titik. Misalnya $0.00007019$ memiliki digit 7 di tempat $10^{-5}$; maka $n=-5$ dan $a=7.019$.

Bagi bilangan real nonnol secara umum, kita menggunakan sifat sistem real bahwa pangkat 10 positif bisa melampaui setiap batas positif yang berhingga dan kebalikannya bisa lebih kecil daripada setiap batas positif. Ini mengikuti sifat Archimedes real (dinamai dari matematikawan Yunani Archimedes; pembahasan lengkap eksistensi/kelengkapan ditunda); bahkan $10^k\ge k+1$ untuk $k\ge0$ dapat ditunjukkan dengan induksi sederhana. Untuk saat ini, nyatakan sifat real itu sebagai landasan, bukan sebagai bukti berdasarkan beberapa desimal saja.

Jika $|x|\ge1$, mulai dari $10^0$ lalu naik satu pangkat hingga $10^{n+1}>|x|$, sehingga $10^n\le|x|<10^{n+1}$. Jika $0<|x|<1$, turunkan pangkat dari $10^0$ hingga mencapai pangkat pertama yang tidak melebihi $|x|$. Proses berhenti karena sifat real tadi. Definisikan $a=x/10^n$. Pembagian dengan $10^n>0$ memberi $1\le |a|<10$. Produk kembali bernilai $x$.

Sekarang buktikan **keunikan**, yaitu tidak ada dua pasangan baku yang berbeda untuk satu $x$. Misalkan $x=a10^n=b10^m$, keduanya memenuhi rentang koefisien. Karena $10^n$ dan $10^m$ positif, $a$ dan $b$ searah tanda dengan $x$. Ambil nilai mutlak:

```math
\frac{|a|}{|b|}=10^{m-n}.
```

Jika $m>n$, maka ruas kanan minimal 10, sedangkan $|a|<10$ dan $|b|\ge1$ membuat ruas kiri kurang dari 10. Kontradiksi. Dengan alasan simetris, $m<n$ juga mustahil. Jadi $m=n$, dan pembagian dengan $10^n$ menghasilkan $a=b$. Ini bukti, bukan pengujian beberapa contoh.

Secara ekuivalen, orde skala $n$ dikenali dengan batas

```math
10^n\le |x|<10^{n+1}.
```

$0.099$ berada di $[10^{-2},10^{-1})$, jadi orde skalanya $-2$. $0.100$ berada di $[10^{-1},10^0)$, jadi orde skalanya $-1$. Keduanya cukup dekat secara numerik, tetapi berada di selang skala berbeda. Kita belum memakai logaritma untuk menentukan eksponen; konsep logaritma nanti memberi metode lebih umum.

##### 3.3 Menormalkan hasil antara

Andaikan kita memiliki bentuk $c10^m$ dengan $c\ne0$. Cari $k$ sehingga $c=d10^k$ dan $1\le|d|<10$. Maka

```math
c10^m=d10^k10^m=d10^{m+k}.
```

- Bila $|c|\ge10$, bagi $c$ dengan 10 untuk setiap langkah ke kiri, tambah satu pada eksponen.
- Bila $0<|c|<1$, kalikan $c$ dengan 10 untuk setiap langkah ke kanan, kurangi satu pada eksponen.
- Bila $1\le|c|<10$, sudah baku.
- Bila $c=0$, tulis $0$ dan berhenti.

Contoh $36.48\cdot10^{-9}=3.648\cdot10^{-8}$. Eksponen bertambah meskipun mula-mula negatif. Contoh lain $-0.064\cdot10^3=-6.4\cdot10^1$: koefisien dikali 100 sehingga faktor skala dibagi 100. Tidak ada aturan yang memperbolehkan mengambil nilai mutlak koefisien sebagai hasil akhir jika angka aslinya negatif.

#### 4. Konversi dua arah tanpa menebak jumlah nol

##### 4.1 Desimal biasa ke notasi ilmiah

Kerjakan satu langkah pada satu waktu.

1. Catat tanda bilangan dan perhatikan nilai mutlaknya.
2. Nol? Tulis nol; bila bukan, tandai digit nonnol pertama.
3. Cari nilai tempat digit itu. Bila digit berada pada ratusan, $n=2$; bila pada ribuan, $n=3$; bila pada seperseribu, $n=-3$.
4. Geser titik pada koefisien sehingga hanya ada satu digit nonnol di kiri titik. Masukkan kembali tanda.
5. Uji dengan perkalian atau batas $10^n\le|x|<10^{n+1}$.

Misal $730\,080.5$. Digit awal 7 bernilai $7\cdot10^5$. Perpindahan lima tempat ke kiri menghasilkan koefisien $7.300805$. Jadi $730\,080.5=7.300805\cdot10^5$. NOL di tengah tidak boleh dihapus karena mewakili tempat yang membedakan $7.300805$ dari $7.3805$.

Contoh yang rawan salah: $0.000000602$ memiliki enam nol di kanan titik sebelum 6, tetapi digit 6 berada pada tempat **ketujuh** setelah titik; hasilnya $6.02\cdot10^{-7}$. Cara periksa: $10^{-7}=0.0000001$, lalu enam kali angka tersebut $0.0000006$. Tambahan $0.02\cdot10^{-7}=0.000000002$.

Bilangan asli mempunyai titik desimal yang implisit di bagian akhir. $10\,000 = 1\cdot10^4$, bukan pangkat 5. Panjang tulisan 5 digit, maka nilai tempat awal adalah 4, akibat tempat satuan berindeks nol. Demikian pula $-8.01=-8.01\cdot10^0$; tanda minus tidak menjadikannya memiliki eksponen negatif.

Untuk pecahan bukan desimal berhingga, kita dapat memakai pembagian dan faktor sepuluh secara eksak. $2/300=(2/3)10^{-2}=(20/3)10^{-3}$. Karena $1<20/3<10$, bentuk ini baku; memakai $6.667\cdot10^{-3}$ adalah pendekatan, bukan kesamaan dengan pecahan asli.

##### 4.2 Notasi ilmiah ke desimal biasa

Untuk kembali dari $a10^n$, kita benar-benar mengalikan $a$ dengan $10^n$. Ingat bahwa dalam konversi sebelumnya kita membagi bilangan asli dengan $10^n$ untuk mendapat $a$. Sekarang operasi terbalik.

Misal $3.041\cdot10^6$. Pertama $3041\cdot10^3$ karena $3.041$ dikali $10^3$ menjadi 3041. Sisanya tinggal $3\,041\,000$. Enam tempat ke kanan secara total, bukan menambah enam nol secara otomatis pada angka $3041$.

Misal $7.05\cdot10^{-8}$. Tulisan $7.05/100\,000\,000$ sama dengan $0.0000000705$. Digit 7 berada di posisi kedelapan di kanan titik; nol sebelum angka 7 berjumlah tujuh. Bila perlu, gambar delapan kotak yang diberi nomor, lalu letakkan 7 pada kotak nomor 8 dan sambung digit 0, 5.

Pangkat 27 yang sangat besar tidak memerlukan kalkulator untuk angka $1\cdot10^{27}$: satu di depan 27 nol. Bagi kelompok tiap tiga dari kanan agar dapat dihitung sebagai sembilan kelompok tiga nol. Untuk $3.12\cdot10^{27}$, tiga digit koefisien di depan disusul 25 nol; angka keseluruhan mempunyai 28 digit. Untuk $1\cdot10^{-27}$, titik di depan 26 nol sebelum 1. Lebih mudah memeriksa posisi daripada menghitung panjang string tanpa aturan.

| Notasi ilmiah | Desimal biasa | Pemeriksaan |
|---|---|---|
| $4.017\cdot10^3$ | $4017$ | Pangkat positif 3 |
| $-5.2\cdot10^{-4}$ | $-0.00052$ | Nilai negatif, magnitudo kecil |
| $8\cdot10^0$ | $8$ | $10^0=1$ |
| $9.999\cdot10^{-1}$ | $0.9999$ | Masih di bawah 1 |

**Uji bolak-balik:** normalisasi jawaban desimal; pasangan harus kembali sama dengan bentuk baku semula. Ini memanfaatkan teorema keunikan, sehingga memberikan pemeriksaan independen. Kecuali bila soal mengatakan untuk membulatkan, jangan menghilangkan digit.

Kredit: R2 §3.8.2–3.8.7 hlm. 163–166, konversi termasuk pangkat positif/negatif yang sangat besar dan bilangan dengan digit nol di tengah/akhir. Bilangan negatif, pecahan dan uji keunikan adalah perluasan orisinal.

#### 5. Operasi perkalian dan pangkat

##### 5.1 Hukum perkalian bukan aturan baru

Jika $x=a10^n$ dan $y=b10^m$ maka, menggunakan komutativitas dan asosiativitas:

```math
\begin{aligned}
xy
&=(a10^n)(b10^m)\\
&=(ab)(10^n10^m)\\
&=(ab)10^{n+m}.
\end{aligned}
```

Hukum terakhir berlaku untuk semua integer $m,n$ karena basis 10 nonnol, sebagaimana Bab 2.3 B. Jika $a,b$ baku dan nonnol maka $1\le |ab|<100$. Hanya ada dua kemungkinan: $1\le|ab|<10$ (sudah baku) atau $10\le|ab|<100$ (bagi koefisien 10 dan tambah indeks 1). Itulah alasan satu langkah normalisasi ke kiri cukup untuk perkalian **dua** koefisien baku, bukan untuk sembarang ekspresi dengan banyak faktor.

Contoh tanpa normalisasi: $(1.6\cdot10^{12})(3.5\cdot10^{-4})=5.6\cdot10^8$.

Contoh dengan normalisasi:

```math
\begin{aligned}
(-7.2\cdot10^{-3})(4.5\cdot10^{-8})
&=(-32.4)\cdot10^{-11}\\
&=-3.24\cdot10^{-10}.
\end{aligned}
```

Kalikan angka depan dahulu, tambahkan kedua indeks termasuk tandanya, baru normalkan. Jangan menggabungkan tanda negatif koefisien dengan tanda eksponen. Periksa magnitudo: $7.2$ sekitar 7 dan $4.5$ sekitar 4 atau 5; produknya puluhan. Maka hasil mentah memang puluhan dikali $10^{-11}$ dan eksponen baku harus $-10$. Perkalian positif dengan negatif tentu negatif.

Kita juga dapat mengalikan banyak faktor. Contoh $(5\cdot10^4)(4\cdot10^{-3})(6\cdot10^2)=120\cdot10^3=1.2\cdot10^5$. Kali ini koefisien mentah lebih besar daripada 100: butuh dua langkah, sesuai peringatan tadi.

##### 5.2 Kuadrat dan pangkat integer lainnya

Untuk $r\in\mathbb Z$ dan $x=a10^n\ne0$, hukum pangkat majemuk dari Bab 2.3 B memberi

```math
(a10^n)^r=a^r10^{nr}.
```

Contoh $(6.4\cdot10^{-11})^2=40.96\cdot10^{-22}=4.096\cdot10^{-21}$. Tanda negatif pada indeks menjadi dua kali, bukan dikuadratkan. $(10^{-11})^2=10^{-22}$, bukan $10^{121}$.

Jika $a<0$, paritas pangkat menentukan tanda hasil. $(-2.5\cdot10^3)^3=-15.625\cdot10^9=-1.5625\cdot10^{10}$. Pangkat nol menghasilkan 1 bila basis nonnol. Pangkat negatif memperkenalkan invers: $(4\cdot10^{-2})^{-2}=(1/16)\cdot10^4=0.0625\cdot10^4=6.25\cdot10^2$. Verifikasi $0.04^{-2}=25^2=625$. Angka nol boleh dipangkatkan dengan integer positif, tetapi $0^0$ dan $0^{-k}$ untuk $k>0$ tidak didefinisikan.

**Kredit:** R2 §3.8.8–3.8.10 hlm. 166–167 dan latihan hlm. 169–170: perkalian, normalisasi, kombinasi pangkat dan kuadrat. Pangkat negatif dan multi-faktor adalah perluasan berdasarkan hukum sebelumnya.

#### 6. Tiga operasi lanjut dan hakikat skala sama

Bagian ini pengembangan orisinal dari operasi real dan hukum pangkat; R2 §3.8 berfokus pada perkalian. Kita menambah operasi lain karena notasi yang baik harus dapat digunakan dalam seluruh aritmetika.

##### 6.1 Hasil bagi

Untuk $b\ne0$, pembagian dapat ditulis sebagai perkalian dengan kebalikan:

```math
\frac{a10^n}{b10^m}=\frac ab10^{n-m}.
```

Contoh $(8.1\cdot10^{-11})/(2.7\cdot10^3)=3\cdot10^{-14}$. Jika koefisien pembilang lebih kecil, hasil bagi koefisien mungkin kurang dari 1: $(1.2\cdot10^4)/(4.8\cdot10^{-2})=0.25\cdot10^6=2.5\cdot10^5$. Karena $1\le|a|,|b|<10$, magnitudo hasil bagi berada di antara $0.1$ dan $10$ secara ketat. Normalisasi membutuhkan paling banyak satu langkah ke kanan.

Jika pembilang nol dan penyebut nonnol, hasilnya nol. Jika penyebut nol, tidak ada hasil bagi real. Tidak boleh menulis pasangan baku fiktif bagi nol agar rumus tampak berlaku.

##### 6.2 Mengapa penjumlahan berbeda?

$3\cdot10^2 + 2\cdot10^3$ bukan $(3+2)\cdot10^{2+3}$. Bentuk itu akan bernilai 500000, padahal hasil benar 2300. Kita hanya boleh menjumlahkan koefisien ketika kedua bilangan sudah memakai faktor skala yang sama. Kemampuan ini adalah hukum distribusi terbalik:

```math
a10^n+b10^m=(a+b10^{m-n})10^n.
```

Semua faktor tetap terdefinisi walaupun $m-n$ negatif. Pilih indeks yang lebih besar agar koefisien kecil menjadi desimal kurang dari koefisien semula, bukan angka ratusan/ribuan yang sukar dibaca.

Contoh

```math
\begin{aligned}
(6.71\cdot10^4)+(3.29\cdot10^3)
&=(6.71+0.329)\cdot10^4\\
&=7.039\cdot10^4.
\end{aligned}
```

Jika kedua indeks sama, langsung jumlahkan koefisien. $(7.4\cdot10^6)+(8.1\cdot10^6)=15.5\cdot10^6=1.55\cdot10^7$. Pada pengurangan, pembatalan digit awal dapat menurunkan orde skala beberapa tingkat, tidak selalu satu.

```math
(3.001\cdot10^5)-(2.999\cdot10^5)=(0.002)\cdot10^5=2\cdot10^2.
```

Angka dengan orde skala sama dapat menghasilkan selisih yang jauh lebih kecil daripada keduanya, atau bahkan nol. Kita tidak boleh menerka eksponen hasil pengurangan dari eksponen terbesar saja. Jika angka hasil antara adalah $0$, normalisasi berhenti. Bila hasilnya negatif, pertahankan tanda.

Perlu kehati-hatian: $10^9+10^{-7}=1.0000000000000001\cdot10^9$ persis. Kita tidak boleh otomatis menganggap suku kecil sama dengan nol, walaupun ketika dibulatkan ke beberapa angka penting hasilnya dapat tampak sama dengan $10^9$.

##### 6.3 Membandingkan skala dan rasio

Dua angka positif baku $a10^n$ dan $b10^m$: jika $n>m$, maka $a10^n\ge10^n\ge10^{m+1}>b10^m$. Jika indeks sama, bandingkan koefisien. Untuk angka negatif, besarnya nilai mutlak lebih besar justru berarti nilainya lebih kecil. Karena tanda harus diperiksa dulu, $-1.2\cdot10^9<2.9\cdot10^{-10}$.

Rasio ukuran menjawab pertanyaan "berapa kali". Contoh dua panjang hipotetis $7.2\cdot10^5$ m dan $2.4\cdot10^{-3}$ m. Rasionya $3\cdot10^8$ tanpa satuan. Selisih indeks saja memberi faktor $10^8$, belum keseluruhan rasio; koefisien memberi faktor 3. Bandingkan ini dengan suatu selisih, yang akan tetap dalam meter. Rasio dan selisih adalah dua pertanyaan berbeda.

#### 7. Menggunakan skala dalam model konkret

Setiap angka di bawah adalah **data hipotetis**, bukan klaim empiris yang perlu dihafal. Selalu tulis satuan, operasi dan asumsi. R2 hlm. 167–170 memakai konteks besaran besar/kecil dan perkalian skala; kita membuat situasi baru.

##### 7.1 Jumlah unit dikalikan besaran per unit

Sebuah jalur inspeksi memuat $2.4\cdot10^7$ bagian identik yang masing-masing panjangnya $3.5\cdot10^{-4}$ m. Jika disusun tanpa celah dan tanpa tumpang tindih, jumlah panjangnya

```math
(2.4\cdot10^7)(3.5\cdot10^{-4}\,\mathrm m)
=8.4\cdot10^3\,\mathrm m.
```

Asumsi tanpa celah perlu dinyatakan: jika setiap sambungan memiliki jarak tambahan, persamaan tersebut tidak lagi mewakili seluruh panjang. Jumlah bagian adalah bilangan hitung tanpa satuan panjang; mengalikannya dengan meter menghasilkan meter.

Model massa serupa, tapi jangan mencampur satuan. Misalnya $9\cdot10^{14}$ butir material, masing-masing $6.2\cdot10^{-18}$ gram, mempunyai total $55.8\cdot10^{-4}=5.58\cdot10^{-3}$ gram. Untuk kilogram, karena $1$ kg $=10^3$ g, kalikan nilai dalam gram dengan $10^{-3}$: $5.58\cdot10^{-6}$ kg.

##### 7.2 Memperbesar atau memperkecil sebuah besaran

Sebuah jarak model $6.9\cdot10^2$ m diperbesar $2.5\cdot10^5$ kali, jadi $17.25\cdot10^7=1.725\cdot10^8$ m. Sebuah luas $4.25\cdot10^{13}$ meter persegi diambil hanya sebesar $0.000000004$ dari keseluruhan, yaitu proporsi $4\cdot10^{-9}$. Hasil luas $17\cdot10^4=1.7\cdot10^5$ meter persegi. Jangan menguadratkan proporsinya jika masalah langsung mengalikan luas. Jika yang diskalakan justru panjang setiap sisi persegi, barulah luas berubah dengan kuadrat skala panjang (geometri nanti membuktikan analog untuk bentuk lebih umum).

Sebuah kotak kubus dengan sisi $2.3\cdot10^{-2}$ m mempunyai volume $(2.3\cdot10^{-2})^3\,\mathrm m^3=1.2167\cdot10^{-5}\,\mathrm m^3$. Mengapa kubus? Volume kotak sisi sama dihitung panjang $\times$ lebar $\times$ tinggi. Pangkat tiga tidak berasal dari notasi ilmiah, melainkan dari model geometri.

##### 7.3 Laju dan konversi

Jika sensor menghitung $4.8\cdot10^5$ peristiwa selama $1.5\cdot10^{-2}$ detik, laju rata-rata adalah $3.2\cdot10^7$ peristiwa per detik. Rata-rata rasio total terhadap lama waktu tidak menetapkan bahwa jarak antarkejadian seragam.

Bila $1$ mikrometer didefinisikan sebagai $10^{-6}$ m dan $1$ nanometer sebagai $10^{-9}$ m, maka panjang $450$ nanometer sama dengan $4.5\cdot10^{-7}$ m atau $0.45$ mikrometer. Awalan *micro* berasal dari Yunani *mikros* (kecil) dan *nano* dari Yunani *nanos* (kerdil); keduanya memiliki faktor desimal yang pasti dalam Sistem Internasional satuan (SI). Konversi ini menggunakan definisi, bukan perkiraan. Kredit: [H21](REFERENCES.md#h21) dan [H22, tabel awalan SI BIPM](REFERENCES.md#h22). Jika memakai luas, $(10^{-6}\,\mathrm m)^2=10^{-12}\,\mathrm m^2$, bukan $10^{-6}\,\mathrm m^2$. Sebagai kontrol: $1\,\mathrm{cm}^3=(10^{-2}\,\mathrm m)^3=10^{-6}\,\mathrm m^3$. Konversi satuan adalah perkalian dengan rasio bernilai satu dalam satuan yang berbeda.

#### 8. Kesamaan, aproksimasi, dan pelaporan angka penting

Rincian pembulatan berikut adalah pengembangan dari desimal dan pertidaksamaan, bukan klaim bahwa R2 §3.8 membahas teori galat atau metrologi. Bab ini menetapkan konvensi latihan sendiri. Ketelitian pengukuran nyata nanti membutuhkan informasi instrumen, metode, dan estimasi ketidakpastian.

##### 8.1 Tulisan eksak versus informasi pengukuran

Dalam aljabar, $4.7=4.70=4.700$, sebab digit nol terakhir tidak menambah nilai tempat yang bukan nol. Ketiga bilangan memiliki nilai identik. Dalam **laporan** pengukuran dengan konvensi angka penting, $4.700\cdot10^2$ m berarti pencatat sengaja mempertahankan empat angka penting, sedangkan $4.7\cdot10^2$ m hanya dua. Tulisan desimal $470$ saja tidak selalu menentukan berapa angka penting yang dimaksud. Karena itu notasi ilmiah dapat menghilangkan ambiguitas laporan:

- $4.7\cdot10^2$ berarti dua angka penting.
- $4.70\cdot10^2$ berarti tiga angka penting.
- $4.700\cdot10^2$ berarti empat angka penting.
- $4.007\cdot10^2$ berarti empat angka penting, termasuk kedua nol di tengah.

Nol yang berfungsi hanya sebagai penanda posisi sebelum digit nonnol pertama tidak dihitung sebagai angka penting. $0.0005070$ memiliki empat angka penting apabila semua digit terakhir tersebut sengaja dinyatakan; tulis $5.070\cdot10^{-4}$. Nol sebagai besaran eksak tidak punya koefisien ternormalisasi atau jumlah angka penting yang intrinsik; laporan $0.00$ bisa menyatakan hasil pelaporan ke dua tempat desimal, bukan bahwa pengukuran sempurna.

##### 8.2 Membulatkan berdasarkan langkah pelaporan

Ambil langkah positif $h$. Kita mencari kelipatan $kh$ dengan $k$ integer yang jaraknya paling kecil dari $x$. Jaraknya $|x-kh|$. Teori bilangan real memastikan ada dua kelipatan berurutan yang mengapit $x$ (atau satu kelipatan persis). Pilih yang terdekat. Untuk kasus persis tengah, dalam latihan bab ini bulatkan menuju nilai mutlak lebih besar. Ini konvensi, bukan satu-satunya aturan; beberapa sistem memakai pilihan ke digit genap. Nyatakan aturan sebelum menggunakannya.

Jika $x=a10^n$ dan kita menginginkan $p$ angka penting dengan $p$ integer positif, langkah awal yang cocok adalah $h=10^{n-p+1}$. Mengapa? Digit pertama berada pada tempat $10^n$; angka ke-$p$ berada pada tempat $10^{n-(p-1)}$. Kita membulatkan koefisien pada $p-1$ tempat desimal lalu normalkan bila hasil koefisien mencapai 10.

Misal $7.2843\cdot10^8$ dibulatkan ke tiga angka penting menjadi $7.28\cdot10^8$ karena digit berikutnya 4. Selisih mutlak $0.0043\cdot10^8=4.3\cdot10^5$; langkah pelaporannya $10^6$, dan galat $4.3\cdot10^5\le0.5\cdot10^6$. Kita sungguh kehilangan informasi, jadi gunakan $\approx$, bukan $=$.

Kasus batas: $9.998\cdot10^4$ dibulatkan ke tiga angka penting menjadi $10.00\cdot10^4$ sebagai hasil antara, kemudian $1.00\cdot10^5$. Nol terakhir perlu ditulis agar tiga angka penting tetap tampak; eksponen naik. $-3.125\cdot10^{-7}$ ke tiga angka penting menjadi $-3.13\cdot10^{-7}$ menurut konvensi ikatan kita; jika memakai ikatan ke genap hasilnya $-3.12\cdot10^{-7}$. Menuliskan pilihan ikatan menghindari menyalahkan cara sah yang berbeda.

##### 8.3 Batas galat dan alasan tidak membulatkan berulang

Jika $r$ adalah kelipatan terdekat dengan langkah $h$, maka $|x-r|\le h/2$. Buktinya sederhana: bila $kh\le x\le(k+1)h$, dua jarak $x-kh$ dan $(k+1)h-x$ berjumlah $h$; jarak yang lebih kecil tidak bisa melebihi $h/2$. Ini pernyataan teoretis untuk prosedur pembulatan, bukan batas ketidakpastian instrumen. Kesalahan kalibrasi, lingkungan, dan model bisa jauh lebih besar.

Bila $2.449$ dibulatkan dua kali (ke tiga angka penting, kemudian ke dua) kita memperoleh $2.45$ lalu $2.5$ menurut ikatan menjauhi nol. Namun pembulatan langsung ke dua menghasilkan $2.4$. Metode dua tahap dapat mengubah hasil. Karena itu pada latihan dengan masukan eksak, pertahankan digit sebanyak yang diperlukan sampai langkah akhir. Jika masukan adalah hasil pengukuran, simpan juga informasi kualitas pengukuran, bukan sekadar menambah nol.

##### 8.4 Strategi pemeriksaan

Sebelum menyerahkan jawaban, tanyakan:

- Apakah nilai dan satuan dipertahankan saat mengubah notasi?
- Apakah basis 10 memiliki indeks integer? Apakah $1\le|a|<10$ bila hasil bukan nol?
- Apakah tanda bilangan masuk ke koefisien, bukan tersalahpindah ke eksponen?
- Jika perkalian, apakah indeks dijumlahkan? Jika pembagian, dikurangkan? Jika pangkat dari pangkat, dikalikan?
- Jika jumlah/selisih, apakah kedua koefisien semula berada pada skala yang **sama** sebelum digabungkan?
- Jika hasil pendekatan, apakah simbol $\approx$, jumlah angka penting, dan konvensi pembulatan dinyatakan?
- Apakah jawaban masuk akal menurut perkiraan kasar, dan apakah ada kasus nol atau penyebut nol?

Jangan menjadikan jawaban kalkulator sebagai pembuktian. Kita memiliki hukum operasi dan bukti representasi; perhitungan independen adalah tes tambahan untuk menemukan salah tulis.
#### 9. Latihan bertingkat

Kerjakan dengan kertas dan pensil. Untuk A–F, anggap angka diberikan secara eksak; jangan membulatkan kecuali diperintah. Untuk G gunakan aturan yang ditentukan, dan H tulis alasan serta domain apabila relevan.

##### A. Desimal ke notasi ilmiah

1. Ubah $613$ ke bentuk baku.
2. Ubah $89.407$ ke bentuk baku.
3. Ubah $92314.026$ ke bentuk baku.
4. Ubah $680000000$ ke bentuk baku.
5. Ubah $30100000000000000000000$ ke bentuk baku.
6. Ubah $100000000$ ke bentuk baku.
7. Ubah $0.00671$ ke bentuk baku.
8. Ubah $0.00035209$ ke bentuk baku.
9. Ubah $0.00000000000000000481$ ke bentuk baku.
10. Ubah $0.000000001$ ke bentuk baku.
11. Ubah $-542090$ ke bentuk baku.
12. Ubah $-0.0000815$ ke bentuk baku.
13. Ubah $-7.308$ ke bentuk baku.
14. Ubah $0$ ke bentuk baku.
15. Ubah $0.01$ ke bentuk baku.
16. Ubah $10$ ke bentuk baku.
17. Ubah $0.9999$ ke bentuk baku.
18. Ubah $-10000000000000$ ke bentuk baku.

##### B. Membaca pangkat dan konversi balik

19. Tulis $3.84\cdot10^{4}$ dalam desimal biasa.
20. Tulis $6.205\cdot10^{7}$ dalam desimal biasa.
21. Tulis $1\cdot10^{24}$ dalam desimal biasa.
22. Tulis $8.045\cdot10^{-4}$ dalam desimal biasa.
23. Tulis $1.302\cdot10^{-21}$ dalam desimal biasa.
24. Tulis $7.9\cdot10^{-1}$ dalam desimal biasa.
25. Tulis $-4.73\cdot10^{8}$ dalam desimal biasa.
26. Tulis $-9.05\cdot10^{-7}$ dalam desimal biasa.
27. Tulis $5.7\cdot10^{0}$ dalam desimal biasa.
28. Tulis $9.9\cdot10^{1}$ dalam desimal biasa.
29. Tulis $1\cdot10^{-25}$ dalam desimal biasa.
30. Tulis $2.0103\cdot10^{5}$ dalam desimal biasa.

##### C. Normalisasi

31. Normalkan $84.5\cdot10^{-7}$.
32. Normalkan $0.0072\cdot10^{11}$.
33. Normalkan $-108\cdot10^{4}$.
34. Normalkan $0.054\cdot10^{-8}$.
35. Normalkan $1000\cdot10^{-6}$.
36. Normalkan $-0.006\cdot10^{0}$.

##### D. Perkalian dan pangkat

37. $(1.7\cdot10^{5})(2.9\cdot10^{7})$.
38. $(4.6\cdot10^{3})(6.5\cdot10^{9})$.
39. $(7.7\cdot10^{18})(9.3\cdot10^{-22})$.
40. $(2.2\cdot10^{-6})(3.3\cdot10^{-9})$.
41. $(5.2\cdot10^{-2})(2.4\cdot10^{8})$.
42. $(8.7\cdot10^{-11})(3.8\cdot10^{-21})$.
43. $(-5.6\cdot10^{4})(1.5\cdot10^{-3})$.
44. $(-3.2\cdot10^{-4})(-6.1\cdot10^{-2})$.
45. $(4.25\cdot10^{32})(1\cdot10^{-29})$.
46. $(2.15\cdot10^{-16})(8.4\cdot10^{9})$.
47. $(1.4\cdot10^{8})^{2}$.
48. $(7.4\cdot10^{13})^{2}$.
49. $(1.03\cdot10^{-18})^{2}$.
50. $(9.1\cdot10^{-40})^{2}$.
51. $(-3.4\cdot10^{5})^{3}$.
52. $(2.5\cdot10^{-4})^{4}$.

##### E. Pembagian, jumlah, selisih

53. $\frac{7.5\cdot10^{-8}}{2.5\cdot10^{-3}}$.
54. $\frac{1.8\cdot10^{4}}{7.2\cdot10^{8}}$.
55. $\frac{-4.8\cdot10^{3}}{1.6\cdot10^{-2}}$.
56. $\frac{3\cdot10^{9}}{6\cdot10^{11}}$.
57. $\frac{0\cdot10^{0}}{5\cdot10^{-5}}$.
58. Tentukan $5\cdot10^3/0$.
59. $(7.2\cdot10^{7})+(2.8\cdot10^{7})$.
60. $(6.401\cdot10^{5})+(5.99\cdot10^{4})$.
61. $(1.025\cdot10^{11})-(1.024\cdot10^{11})$.
62. $(7.6\cdot10^{-6})-(5.4\cdot10^{-5})$.
63. $(-3.75\cdot10^{-2})+(3.75\cdot10^{-2})$.
64. $(4.2\cdot10^{-7})+(6.1\cdot10^{-9})$.
65. $(1.3\cdot10^{9})-(2.4\cdot10^{9})$.

##### F. Penerapan skala dan satuan

66. Sebuah model gunung memiliki tinggi 27400 m. Tulis dalam notasi ilmiah.
67. Jarak pada model astronomi adalah 41800000000000000000 m. Nyatakan dalam notasi ilmiah.
68. Luas permukaan pelat 0.000000093 m². Tuliskan dalam notasi ilmiah.
69. Volume sebuah bejana hipotetis 6350000000000 m³. Tuliskan dalam notasi ilmiah.
70. Lama proses hipotetis adalah 870000000000 detik. Nyatakan baku.
71. Sebuah massa partikel model adalah 0.000000000000000000000000037 gram. Nyatakan baku.
72. Sebuah laju ideal adalah $4.06\cdot10^8$ m/s; tulis desimal biasa.
73. Durasi pada skala kecil $7.41\cdot10^{-12}$ s. Tulis desimal biasa.
74. Tebal film model $2.09\cdot10^{-6}$ m. Tulis desimal biasa.
75. Model gambar sebuah area menuliskan $5.018\cdot10^{15}$ m². Tulis desimal biasa.
76. Ada $7.2\cdot10^8$ manik; tiap manik panjang $3.5\cdot10^{-5}$ m. Berapa panjang susunan tanpa celah?
77. Massa tiap unit $4.8\cdot10^{-23}$ g dan jumlah unit $1.5\cdot10^{16}$. Berapa total dalam gram?
78. Sebuah jarak $9.2\cdot10^3$ m diperbesar 300000 kali. Tentukan jarak model baru.
79. Ambil bagian $0.000000007$ dari luas $6.4\cdot10^{12}$ m². Berapa luasnya?
80. Massa sebuah wadah $2.8\cdot10^{18}$ g; model kedua memiliki $0.0045$ massanya. Tentukan massa kedua.
81. Panjang sisi persegi $4.3\cdot10^{-5}$ m. Tentukan luas.
82. Ubah 720 nanometer ke meter dan mikrometer.
83. Luas permukaan 8 mikrometer persegi. Nyatakan dalam meter persegi.
84. Sensor mencatat $9.3\cdot10^7$ kejadian selama $3.1\cdot10^{-3}$ s. Tentukan laju rata-rata.
85. Jarak pertama $5.4\cdot10^9$ m, kedua $1.8\cdot10^4$ m. Berapa kali pertama lebih besar?

##### G. Angka penting

86. Bulatkan $6.78125\cdot10^{5}$ ke 3 angka penting, ikatan menjauhi nol.
87. Bulatkan $1.20409\cdot10^{-3}$ ke 4 angka penting, ikatan menjauhi nol.
88. Bulatkan $-5.675\cdot10^{-9}$ ke 3 angka penting, ikatan menjauhi nol.
89. Bulatkan $9.9991\cdot10^{6}$ ke 2 angka penting, ikatan menjauhi nol.
90. Bulatkan $1.049\cdot10^{-4}$ ke 2 angka penting, ikatan menjauhi nol.
91. Bulatkan $6.79\cdot10^{-7}$ ke 5 angka penting, ikatan menjauhi nol.
92. Bulatkan $2.445\cdot10^{8}$ ke 3 angka penting, ikatan menjauhi nol.
93. Bulatkan $8.15\cdot10^{-2}$ ke 2 angka penting, ikatan menjauhi nol.

##### H. Review kumulatif dan bukti

94. Sebutkan semua integer $k$ sehingga $-9<k<-4$.
95. Sederhanakan $(7x^2y^3)(4xy^6)$.
96. Hitung $-[-(-|-9|)]$.
97. Tuliskan $a^5b^{-7}/c^{-3}$ menggunakan indeks positif, periksa domain.
98. Tuliskan $(5z-3)^2(5z-3)^{-6}$ dengan indeks positif.
99. Buktikan $x$ baku negatif tidak pernah berubah menjadi positif saat dikali $10^n$.
100. Apakah $4\cdot10^0=0$? Jelaskan.
101. Jika $a=b10^n$ dan $b$ baku positif, apakah $a$ selalu positif?
102. Bandingkan $-2.9\cdot10^6$ dan $-8.4\cdot10^5$.
103. Jelaskan mengapa $0.003=30\cdot10^{-4}$ benar namun tidak baku.
104. Nyatakan apakah $3.099\cdot10^3$ dan $3.1\cdot10^3$ eksak sama.
105. Tunjukkan kesalahan dalam $(a10^n)+(b10^m)=(a+b)10^{n+m}$ dengan $a=3,b=4,n=1,m=2$.

#### 10. Pembahasan latihan

Periksa hasil dengan menulis faktor pangkat sepuluh atau kembali ke desimal biasa. Untuk model, cek satuan sebelum membandingkan angka.

##### A. Desimal ke notasi ilmiah

1. $6.13\cdot10^{2}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
2. $8.9407\cdot10^{1}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
3. $9.2314026\cdot10^{4}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
4. $6.8\cdot10^{8}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
5. $3.01\cdot10^{22}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
6. $1\cdot10^{8}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
7. $6.71\cdot10^{-3}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
8. $3.5209\cdot10^{-4}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
9. $4.81\cdot10^{-18}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
10. $1\cdot10^{-9}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
11. $-5.4209\cdot10^{5}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
12. $-8.15\cdot10^{-5}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
13. $-7.308\cdot10^{0}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
14. $0$. Nol tidak punya pasangan baku.
15. $1\cdot10^{-2}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
16. $1\cdot10^{1}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
17. $9.999\cdot10^{-1}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.
18. $-1\cdot10^{13}$. Tentukan posisi digit nonnol pertama, lalu pertahankan tanda.

##### B. Membaca pangkat dan konversi balik

19. $38400$. Gunakan 4 posisi ke kanan.
20. $62050000$. Gunakan 7 posisi ke kanan.
21. $1000000000000000000000000$. Gunakan 24 posisi ke kanan.
22. $0.0008045$. Gunakan 4 posisi ke kiri.
23. $0.000000000000000000001302$. Gunakan 21 posisi ke kiri.
24. $0.79$. Gunakan 1 posisi ke kiri.
25. $-473000000$. Gunakan 8 posisi ke kanan.
26. $-0.000000905$. Gunakan 7 posisi ke kiri.
27. $5.7$. Tidak bergeser, karena $10^0=1$.
28. $99$. Gunakan 1 posisi ke kanan.
29. $0.0000000000000000000000001$. Gunakan 25 posisi ke kiri.
30. $201030$. Gunakan 5 posisi ke kanan.

##### C. Normalisasi

31. $8.45\cdot10^{-6}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
32. $7.2\cdot10^{8}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
33. $-1.08\cdot10^{6}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
34. $5.4\cdot10^{-10}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
35. $1\cdot10^{-3}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.
36. $-6\cdot10^{-3}$. Setiap pembagian koefisien oleh 10 diimbangi kenaikan indeks satu, dan sebaliknya.

##### D. Perkalian dan pangkat

37. $4.93\cdot10^{12}$ lalu $4.93\cdot10^{12}$.
38. $29.9\cdot10^{12}$ lalu $2.99\cdot10^{13}$.
39. $71.61\cdot10^{-4}$ lalu $7.161\cdot10^{-3}$.
40. $7.26\cdot10^{-15}$ lalu $7.26\cdot10^{-15}$.
41. $12.48\cdot10^{6}$ lalu $1.248\cdot10^{7}$.
42. $33.06\cdot10^{-32}$ lalu $3.306\cdot10^{-31}$.
43. $-8.4\cdot10^{1}$ lalu $-8.4\cdot10^{1}$.
44. $19.52\cdot10^{-6}$ lalu $1.952\cdot10^{-5}$.
45. $4.25\cdot10^{3}$ lalu $4.25\cdot10^{3}$.
46. $18.06\cdot10^{-7}$ lalu $1.806\cdot10^{-6}$.
47. $1.96\cdot10^{16}$, kemudian $1.96\cdot10^{16}$.
48. $54.76\cdot10^{26}$, kemudian $5.476\cdot10^{27}$.
49. $1.0609\cdot10^{-36}$, kemudian $1.0609\cdot10^{-36}$.
50. $82.81\cdot10^{-80}$, kemudian $8.281\cdot10^{-79}$.
51. $-39.304\cdot10^{15}$, kemudian $-3.9304\cdot10^{16}$.
52. $39.0625\cdot10^{-16}$, kemudian $3.90625\cdot10^{-15}$.

##### E. Pembagian, jumlah, selisih

53. $3\cdot10^{-5}$ sehingga $3\cdot10^{-5}$.
54. $0.25\cdot10^{-4}$ sehingga $2.5\cdot10^{-5}$.
55. $-3\cdot10^{5}$ sehingga $-3\cdot10^{5}$.
56. $0.5\cdot10^{-2}$ sehingga $5\cdot10^{-3}$.
57. $0$ karena pembilang nol dan penyebut nonnol.
58. Tidak terdefinisi pada bilangan real: nol tidak memiliki invers perkalian.
59. $(7.2+(2.8))\cdot10^{7}$=$10\cdot10^{7}$; hasil $1\cdot10^{8}$.
60. $(6.401+(0.599))\cdot10^{5}$=$7\cdot10^{5}$; hasil $7\cdot10^{5}$.
61. $(1.025-(1.024))\cdot10^{11}$=$0.001\cdot10^{11}$; hasil $1\cdot10^{8}$.
62. $(0.76-(5.4))\cdot10^{-5}$=$-4.64\cdot10^{-5}$; hasil $-4.64\cdot10^{-5}$.
63. $(-3.75+(3.75))\cdot10^{-2}$=$0\cdot10^{-2}$; hasil $0$.
64. $(4.2+(0.061))\cdot10^{-7}$=$4.261\cdot10^{-7}$; hasil $4.261\cdot10^{-7}$.
65. $(1.3-(2.4))\cdot10^{9}$=$-1.1\cdot10^{9}$; hasil $-1.1\cdot10^{9}$.

##### F. Penerapan skala dan satuan

66. $2.74\cdot10^{4}\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
67. $4.18\cdot10^{19}\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
68. $9.3\cdot10^{-8}\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
69. $6.35\cdot10^{12}\,\mathrm m^3$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
70. $8.7\cdot10^{11}\,\mathrm s$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
71. $3.7\cdot10^{-26}\,\mathrm g$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
72. $406000000\,\mathrm{m/s}$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
73. $0.00000000000741\,\mathrm s$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
74. $0.00000209\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
75. $5018000000000000\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
76. $(7.2)(3.5)\cdot 10^{8-5}=25.2\cdot10^{3}=2.52\cdot10^4\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
77. $7.2\cdot10^{-7}\,\mathrm g$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
78. $(9.2)(3)\cdot10^{3+5}=2.76\cdot10^9\,\mathrm m$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
79. $(7)(6.4)\cdot10^{-9+12}=4.48\cdot10^4\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
80. $(2.8)(4.5)\cdot10^{18-3}=1.26\cdot10^{16}\,\mathrm g$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
81. $18.49\cdot10^{-10}=1.849\cdot10^{-9}\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
82. $7.2\cdot10^{-7}\,\mathrm m=0.72\,\text{mikrometer}$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
83. $8\cdot10^{-12}\,\mathrm m^2$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
84. $3\cdot10^{10}\,\text{kejadian/s}$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.
85. $3\cdot10^5$. Cek konsistensi satuan dan anggap data sebagai nilai model yang diberikan.

##### G. Angka penting

86. $6.78125\cdot10^{5}\approx 6.78\cdot10^{5}$. Langkah awal pelaporan $10^{3}$.
87. $1.20409\cdot10^{-3}\approx 1.204\cdot10^{-3}$. Langkah awal pelaporan $10^{-6}$.
88. $-5.675\cdot10^{-9}\approx -5.68\cdot10^{-9}$. Langkah awal pelaporan $10^{-11}$.
89. $9.9991\cdot10^{6}\approx 1.0\cdot10^{7}$. Langkah awal pelaporan $10^{5}$.
90. $1.049\cdot10^{-4}\approx 1.0\cdot10^{-4}$. Langkah awal pelaporan $10^{-5}$.
91. $6.79\cdot10^{-7}\approx 6.7900\cdot10^{-7}$. Langkah awal pelaporan $10^{-11}$.
92. $2.445\cdot10^{8}\approx 2.45\cdot10^{8}$. Langkah awal pelaporan $10^{6}$.
93. $8.15\cdot10^{-2}\approx 8.2\cdot10^{-2}$. Langkah awal pelaporan $10^{-3}$.

##### H. Review kumulatif dan bukti

94. $-8,-7,-6,-5$.
95. $28x^3y^9$; produk koefisien dan jumlah indeks tiap basis.
96. $-9$; hitung dalam ke luar: $|-9|=9$, negatif pertama $-9$, kedua $9$, terluar $-9$.
97. $a^5c^3/b^7$ dengan $b,c\ne0$; $a$ boleh nol.
98. $1/(5z-3)^4$ dengan $z\ne3/5$.
99. Dengan $x<0$ dan $10^n>0$, produk negatif oleh aturan tanda.
100. Tidak, $10^0=1$, sehingga $4\cdot10^0=4$.
101. Ya, kedua faktor positif oleh sifat basis 10 dan definisi.
102. $-2.9\cdot10^6<-8.4\cdot10^5$ karena magnitudo pertama lebih besar.
103. Kedua nilai sama; koefisien 30 melanggar rentang. Bentuk baku $3\cdot10^{-3}$.
104. Tidak; yang pertama 3099, yang kedua 3100, selisih 1. Dapat sama setelah pembulatan yang dinyatakan.
105. Ruas kiri $30+400=430$; ruas kanan $7\cdot10^3=7000$.

#### 11. Evaluasi penguasaan tanpa kunci

Tulis langkah dan alasan, bukan hanya angka jawaban. Gunakan desimal eksak kecuali soal menyatakan pembulatan.

1. Jelaskan mengapa perkalian dengan 10 menggeser nilai tempat, dengan distribusi dan contoh lima digit.
2. Buktikan bahwa pasangan baku untuk bilangan real nonnol tidak mungkin mempunyai dua eksponen berbeda.
3. Jelaskan syarat baku pada koefisien, indeks, tanda, dan nol. Berikan masing-masing satu contoh benar, salah nilai, dan benar nilai tetapi salah format.
4. Ubah $650091.08$, $0.00000000312$, $-0.00000000000000709$, $1$, dan $0$ ke bentuk baku.
5. Tulis $8.34\cdot10^{17}$ dan $-9.012\cdot10^{-15}$ dalam desimal, lalu buktikan konversi baliknya benar.
6. Normalkan $0.092\cdot10^{43}$, $-100.001\cdot10^{-9}$, dan $5.18\cdot10^0$.
7. Jelaskan dari hukum pangkat mengapa indeks harus dijumlahkan pada perkalian dua bilangan notasi ilmiah.
8. Hitung $(7.5\cdot10^{21})(1.8\cdot10^{-27})$ dan $(-2.2\cdot10^{-5})(-5.4\cdot10^{-11})$.
9. Tentukan $(8.3\cdot10^{-42})^2$ dan $(2\cdot10^{-4})^{-3}$; cek melalui hukum pangkat majemuk.
10. Hitung $(1.5\cdot10^4)/(6\cdot10^{-8})$ dan sebutkan syarat hasil bagi.
11. Hitung $(5.071\cdot10^6)+(6.9\cdot10^3)$ serta $(6.00002\cdot10^7)-(5.99999\cdot10^7)$.
12. Urutkan $-4.1\cdot10^5,\ -9.8\cdot10^4,\ 0,\ 1.02\cdot10^{-5},\ 9.6\cdot10^{-6}$ dari kecil ke besar. Terangkan tanda dan orde skala.
13. Sebuah larutan model berisi $1.6\cdot10^{17}$ unit, masing-masing massa $4.2\cdot10^{-20}$ g. Tentukan massa total gram lalu kilogram.
14. Sebuah area model sebesar $5.65\cdot10^{16}$ m² dikurangi menjadi $0.00000000009$ kali semula; tentukan luas baru. Bandingkan makna skala luas langsung dan skala panjang sisi.
15. Ubah 485 mikrometer menjadi meter, kemudian tentukan luas persegi dengan sisi tersebut dalam meter persegi.
16. Jelaskan perbedaan pelaporan $2.60\cdot10^5$ dan $2.6\cdot10^5$. Bila keduanya angka eksak, apakah nilainya sama?
17. Bulatkan $-4.275\cdot10^{-12}$ dan $9.9995\cdot10^7$ ke tiga angka penting dengan aturan ikatan menjauhi nol. Tulis batas galat awalnya.
18. Buktikan dengan dua kelipatan yang mengapit masukan bahwa pembulatan ke langkah $h>0$ memiliki galat paling besar $h/2$; tunjukkan contoh pembulatan dua tahap yang berbeda dari pembulatan langsung.
19. Tentukan integer $t$ yang memenuhi $-11<t<-5$. Sederhanakan $(3y^4z^2)(7y^3z^5)$.
20. Evaluasi $-[-(-|{-12}|)]$, lalu tulis $q^{-2}r^3/s^{-5}$ dengan indeks positif dan domain; tulis pula $(3w+2)^4(3w+2)^{-9}$ dengan syarat.

**Gerbang penguasaan:** target 17/20 dengan butir 1–3, 7, 11, 16 dan 18 benar dari sisi alasan. Jika konversi gagal, kembali ke tabel nilai tempat; jika tanda/indeks tertukar, ulangi hukum Bab 2.3 A–B; jika hasil akhir benar tetapi melanggar rentang baku, audit §3 dan §5; jika pembulatan memakai sama dengan untuk angka yang berubah nilainya, ulangi §8.

**Audit sumber R2 §3.8 (hlm. 163–170).** Seluruh §3.8.1–3.8.12 termasuk contoh, latihan aplikasi, kuadrat dan review sampai sebelum heading §3.9 telah diperiksa. Naskah ini menutup kedua konversi (positif besar, desimal sangat kecil, nol di tengah, pangkat sepuluh murni), normalisasi hasil kali, variasi kombinasi indeks positif/negatif, pangkat dua, penerapan panjang/luas/volume/massa/waktu/laju serta hitungan unit dan faktor proporsi, dan lima jenis review (integer pada pertidaksamaan terbuka, produk monomial, nilai mutlak bertanda berlapis, hasil bagi pangkat negatif, produk kelompok berpangkat dengan syarat). Perluasan mengenai tanda, nol, keunikan, pembagian, jumlah/selisih, pembulatan serta angka penting merupakan bahan tambahan asli, bukan materi yang diklaim berasal dari R2 §3.8.

Berikutnya: Bab 2.3 D — akar positif dan eksponen rasional, dengan R1 Bab 3 §3.

### Bab 2.3 D — Akar positif, eksponen rasional dan persamaan berpangkat

#### 1. Membalik proses perkalian berulang

Pada [Bab 2.3 A](books/basic-math/ch02-03-exponents.md), kita melihat pangkat integer positif sebagai perkalian berulang. Pada [Bab 2.3 B](books/basic-math/ch02-03b-integer-powers.md), kita menuntut agar hukum pangkat tetap konsisten ketika indeks menjadi nol atau negatif. Pada bagian ini kita bertanya sesuatu yang lain: jika hasil perkalian berulang diketahui, dapatkah kita menentukan bilangan yang diulang?

Bayangkan sebuah kubus yang memiliki volume $216$ satuan kubik. Jika panjang sisinya $r>0$, model volumenya $r^3=216$. Kita mengetahui bahwa $6^3=216$. Tetapi pertanyaannya bukan sekadar mencari bilangan 6 secara kebetulan. Mengapa tidak ada sisi positif kedua yang juga mempunyai pangkat tiga 216? Apakah setiap bilangan positif, misalnya 17, selalu dapat dipakai sebagai volume kubus dengan panjang sisi positif? Apakah ukuran sisi untuk volume 17 harus sebuah pecahan dari dua integer?

Tiga pertanyaan ini berbeda:

1. **Keberadaan:** apakah ada setidaknya satu bilangan yang memenuhi relasi?
2. **Keunikan:** jika ada, apakah paling banyak satu bilangan pada domain yang ditentukan?
3. **Representasi:** apakah bilangan itu integer, rasional, atau irasional?

Misalnya $x^2=49$ mempunyai dua solusi real, $7$ dan $-7$, tetapi hanya satu solusi positif. Jadi jika kita ingin sebuah tanda akar yang menunjuk tepat satu bilangan, kita harus menyatakan domain dan tanda secara eksplisit. Akar positif akan membuat perluasan pangkat pecahan konsisten.

**Tujuan:** memahami akar orde $n$ sebagai bilangan yang didefinisikan melalui persamaan; membuktikan teorema produk akar dengan keunikan; mendefinisikan pangkat rasional dengan baik, membuktikan POW 1–3 dan turunannya; mengerjakan basis pecahan/desimal, pangkat bertingkat, rasionalitas/irasionalitas; dan memecahkan persamaan berpangkat integer positif/negatif dengan semua kasus tanda yang relevan.

**Kredit utama:** [R1 Serge Lang, Basic Mathematics, 1971, Bab 3 §3 hlm. 70–74](REFERENCES.md#r1), sampai sebelum §4. Seluruh bagian termasuk latihan hlm. 74 telah dibaca ulang; hlm. 71–74 diperiksa visual untuk indeks, notasi dan kasus persamaan. Lang mengasumsikan keberadaan dan keunikan akar positif serta konsistensi hukum pangkat rasional. Kita mempertahankan asumsi keberadaan, membuktikan keunikan dari urutan dan memperlihatkan konstruksi pangkat rasional dari akar yang sudah diasumsikan. Ini pengembangan orisinal berdasarkan kontrak Lang, bukan klaim bahwa buku tersebut memberi pembuktian konstruksi yang sama. Materi R1 §2 mengenai rasionalisasi dan persamaan radikal lebih lengkap akan diteruskan pada Bab 3.3–3.4; tidak ditutup di sini.

##### 1.1 Istilah dan asalnya

| Istilah | Asal leksikal | Definisi atau pekerjaan |
|---|---|---|
| Akar (*root*) | Melalui Inggris dan Skandinavia kuno, kerabat kata yang bermakna akar tumbuhan (H18). | Untuk $a>0$, akar orde $n$ adalah bilangan positif $r$ dengan $r^n=a$. |
| Radikal (*radical*) | Latin akhir *radicalis*, dari *radix*, akar. | Notasi $\sqrt[n]{a}$; pada bab radikal nanti juga ekspresi yang mengandung tanda akar. |
| Radikand (*radicand*) | Latin *radicandum*, bentuk yang menyatakan sesuatu untuk diakarkan. | Bilangan atau ekspresi di bawah tanda akar. Pada $\sqrt[5]{32}$, radikand 32, indeks akar 5. |
| Akar utama (*principal root*) | Principal dari Latin *principalis*, terkait *princeps*, yang terdepan. | Untuk radikand tak negatif, akar yang tak negatif. Tanda akar tunggal menunjuk satu nilai, bukan dua. |
| Pangkat pecahan (*fractional power*) | Fraction berasal dari Latin *fractio*, tindakan memecah. | Pangkat $a^{m/n}$ dengan eksponen rasional; pecahan berada pada indeks, tidak harus pada basis atau nilai akhir. |
| Unik (*unique*) | Latin *unicus* dari *unus*, satu. | Paling banyak satu pada domain yang ditetapkan; keberadaan menyatakan sedikitnya satu. |
| Kelengkapan (*completeness*) | Complete dari Latin *complere*, memenuhi atau melengkapi. | Sifat struktur real yang menjamin adanya batas atas terkecil setiap himpunan real tak kosong yang dibatasi atas. Bukti dasar lanjut ditunda. |
| Paritas (*parity*) | Latin *paritas*, kesamaan (H15). | Klasifikasi integer menjadi genap atau ganjil, yang menentukan tanda hasil pangkat dan jumlah solusi. |

Kredit leksikal [H6](REFERENCES.md#h6), [H14](REFERENCES.md#h14), [H15](REFERENCES.md#h15), [H18](REFERENCES.md#h18), [H23](REFERENCES.md#h23). Istilah *integer*, *rational*, *irrational*, indeks, eksponen, basis, dan invers telah dijelaskan pada unit terdahulu. Sifat kelengkapan disebut di sini hanya untuk mengenali landasan teori; kita tidak mengandalkan pembuktian yang belum dibangun.

#### 2. Akar orde n: definisi, keberadaan dan tanda

##### 2.1 Prasyarat: urutan pangkat pada bilangan positif

Ingat [Bab 2.2 B](books/basic-math/ch02-02b-order-proofs.md). Jika $0<u<v$, maka untuk setiap integer $n\ge1$, $u^n<v^n$. Mari ulang alasan sebab keunikan akan bergantung padanya. Untuk $n=1$ relasi benar dari hipotesis. Bila $u^k<v^k$ maka perkalian dengan $u>0$ mempertahankan ketaksamaan, sehingga $u^{k+1}<u v^k$. Karena $v^k>0$ dan $u<v$, $uv^k<v^{k+1}$. Dua ketaksamaan ini menghasilkan $u^{k+1}<v^{k+1}$. Dari langkah awal dan langkah berulang, hasil berlaku untuk setiap $n\ge1$. Ini adalah argumen induktif sederhana; metode induksi sistematis dibangun di 14.1.

Jika satu bilangan nol, $0^n=0$ dan $v^n>0$ untuk $v>0$. Dengan demikian pangkat integer positif juga meningkat ketat pada domain tak negatif. Tetapi tidak benar bahwa operasi kuadrat meningkat di seluruh $\mathbb R$: $-4<-2$, sedangkan $16>4$. Domain adalah bagian dari teorema.

##### 2.2 Definisi yang sah

Ambil $a>0$ dan $n$ integer positif. Asumsi real yang kita pakai: terdapat $r>0$ dengan $r^n=a$. Sebagaimana Lang hlm. 71, **keberadaan** ini belum dibuktikan dari teori real kita. Untuk kasus tertentu seperti $a=125,n=3$ kita dapat secara langsung menunjukkan $r=5$; untuk semua $a>0$ sekaligus kita membutuhkan sifat real lebih mendalam.

**Keunikan dapat dibuktikan sekarang.** Misalkan dua bilangan positif $r,s$ sama-sama memenuhi $r^n=s^n=a$. Jika $r<s$, ketaksamaan pangkat dari §2.1 memberi $r^n<s^n$, kontradiksi. Jika $s<r$, kontradiksi serupa. Karena bilangan real memiliki urutan total, satu-satunya pilihan $r=s$. Maka kita boleh memperkenalkan simbol $\sqrt[n]{a}$ yang menunjuk **tepat satu** bilangan tersebut.

```math
r=\sqrt[n]{a}\quad\Longleftrightarrow\quad r>0\ \text{dan}\ r^n=a\qquad(a>0,\ n\in\mathbb Z,\ n\ge1).
```

Untuk $a=0$ kita juga mendefinisikan $\sqrt[n]{0}=0$ karena nol satu-satunya bilangan tak negatif yang pangkatnya nol. Khusus $n=1$, $\sqrt[1]{a}=a$ pada domain tak negatif. Khusus $n=2$, $\sqrt{a}$ berarti $\sqrt[2]{a}$.

Contoh: $\sqrt[4]{625}=5$ sebab $5^4=625$ dan $5>0$. Tidak perlu menuliskan $\pm5$ sebagai nilai tanda akar. Jika soal menghendaki semua $t$ dengan $t^4=625$, jawabannya baru $t=5$ atau $t=-5$. Kedua nilai memenuhi persamaan, tetapi hanya yang positif memenuhi definisi akar positif.

##### 2.3 Radikand negatif dan indeks

Jika $n$ genap, setiap $r\in\mathbb R$ mempunyai $r^n\ge0$, baik ia negatif, nol, maupun positif. Maka $\sqrt[4]{-16}$ tidak mempunyai nilai real. Jika $n$ ganjil, kita dapat mendefinisikan akar real dari $a<0$ sebagai $-\sqrt[n]{|a|}$; pangkat ganjil mempertahankan tanda negatif, sehingga bilangan ini memenuhi relasi. Keunikannya mengikuti dari fakta bahwa solusi harus negatif dan nilai mutlaknya harus akar positif unik.

Contoh $\sqrt[3]{-343}=-7$ sebab $(-7)^3=-343$. $\sqrt[3]{0}=0$. Tidak ada dua solusi real berbeda karena fungsi pangkat ganjil juga meningkat ketat pada seluruh garis real: pada kedua bilangan negatif, ambil nilai mutlak, bandingkan pangkat positif, lalu balik tanda; pada pasangan berlainan tanda, tanda hasil sudah menentukan urutan. Bahasan formal fungsi akan datang pada 12.1; di sini cukup pahami operasi dan perbandingannya.

Indeks $n$ pada akar harus integer positif. Simbol akar indeks nol tidak menjadi operasi sah hanya karena pangkat nol sudah dikenal: $r^0=1$ bagi nonnol tidak memberi invers yang unik, dan tak ada $r$ yang membuat $r^0=2$. Notasi "akar indeks negatif" bukan bagian definisi ini. Untuk membalik akar positif kita menggunakan invers perkalian, bukan indeks akar negatif.

Kredit: R1 Bab 3 §3 hlm. 70–71; keberadaan akar positif diasumsikan, keunikan dan ekstensi tanda dibuktikan dengan aturan urutan, tanda dan pangkat integer.

#### 3. Teorema akar: identifikasi melalui pangkat

##### 3.1 Produk dua akar positif

**Teorema.** Untuk $a,b>0$ dan integer $n\ge1$,

```math
\sqrt[n]{ab}=\sqrt[n]{a}\sqrt[n]{b}.
```

Untuk membuktikan kesamaan dua akar kita tidak perlu mengalikan digit desimal irasional. Tetapkan $r=\sqrt[n]{a}$, $s=\sqrt[n]{b}$. Dari definisi $r>0$, $s>0$, $r^n=a$, $s^n=b$. Hukum pangkat produk integer memberi $(rs)^n=r^ns^n=ab$. Produk $rs$ positif. Dengan demikian $rs$ memenuhi dua persyaratan untuk menjadi akar positif orde $n$ dari $ab$. Keunikan memberi $rs=\sqrt[n]{ab}$. Selesai.

Perhatikan bentuk pembuktian: kita tidak mengasumsikan hukum produk akar untuk membuktikannya. Kita memakai hukum **pangkat integer** yang sudah ada, menguji pangkat kandidat, dan memakai keunikan. Ini adalah metode identifikasi yang berguna berulang kali.

Contoh $\sqrt[3]{8\cdot125}=\sqrt[3]{8}\sqrt[3]{125}=2\cdot5=10$. Uji $10^3=1000$. Contoh yang memberi radikal sederhana $\sqrt[5]{32\cdot7}=2\sqrt[5]{7}$. Tidak perlu menebak digit $\sqrt[5]{7}$.

Jika satu faktor nol dan faktor lain tak negatif, kedua ruas nol, sehingga hukum dapat diperluas ke $a,b\ge0$. Untuk dua faktor negatif dengan indeks genap, ruas kiri mungkin terdefinisi sedangkan ruas kanan tidak; misalnya $\sqrt{(-4)(-9)}=6$, tetapi $\sqrt{-4}\sqrt{-9}$ tidak berada dalam real. Karena itu jangan mengutip teorema tanpa menyebut domain.

##### 3.2 Hasil bagi dan akar dari pangkat

Jika $a,b>0$, $r=\sqrt[n]{a}$, $s=\sqrt[n]{b}$, maka $s\ne0$. Hukum pangkat hasil bagi memberi $(r/s)^n=r^n/s^n=a/b$. Karena $r/s>0$ maka ia adalah akar positif unik dari $a/b$:

```math
\sqrt[n]{a/b}=\frac{\sqrt[n]{a}}{\sqrt[n]{b}}.
```

Untuk $a=0$ dan $b>0$, kedua ruas nol. Penyebut nol tetap tidak diizinkan. Misalnya $\sqrt[3]{343/1000}=7/10$. Uji balik $(7/10)^3=343/1000$.

Untuk $t\ge0$, $t^n\ge0$ dan $t$ sendiri kandidat akar, jadi $\sqrt[n]{t^n}=t$. Untuk $t<0$:

- bila $n$ genap, $t^n=|t|^n$, sehingga $\sqrt[n]{t^n}=|t|$;
- bila $n$ ganjil, akar bertanda negatif didefinisikan di §2.3 dan $\sqrt[n]{t^n}=t$.

Jadi $\sqrt{y^2}=|y|$, bukan selalu $y$. Misal $y=-12$, kiri $\sqrt{144}=12$, bukan $-12$.

##### 3.3 Noncontoh: distribusi atas jumlah

Pertimbangkan $\sqrt{9+16}$ dan $\sqrt9+\sqrt{16}$. Yang pertama 5, yang kedua 7. Teorema akar menyangkut **produk**, bukan jumlah. Mengapa kandidat $r+s$ tidak bekerja? Kuadrat $(r+s)^2=r^2+2rs+s^2$, bukan $r^2+s^2$. Bahkan untuk $r,s>0$, suku tambahan $2rs>0$. Inilah struktur aljabar yang menjelaskan kegagalan, bukan hanya larangan hafalan.

**Kredit:** teorema produk akar R1 hlm. 71; bukti hasil bagi, ekstensi nol, perbedaan tanda dan kontra-contoh merupakan pengembangan dengan hukum pangkat dan keunikan.

#### 4. Pangkat rasional: makna yang dipaksa oleh konsistensi

##### 4.1 Apa yang sebenarnya hendak didefinisikan?

Lang di hlm. 71 menyatakan tiga hukum konsistensi untuk $a,b>0$ dan $x,y\in\mathbb Q$:

```math
\begin{array}{ll}
\text{POW 1:}&a^{x+y}=a^x a^y,\\
\text{POW 2:}&(a^x)^y=a^{xy},\\
\text{POW 3:}&(ab)^x=a^x b^x.
\end{array}
```

Ia mengambil keberadaan sistem pangkat rasional positif yang mematuhi hukum itu sebagai asumsi, bersama kesesuaian dengan pangkat positif integer dan akar positif. Kita dapat terlebih dahulu memakai kontrak tersebut untuk menunjukkan bahwa definisi yang mungkin ternyata tidak bebas dipilih. Kemudian kita konstruksi definisi dan buktikan ketiga hukum dari keberadaan akar.

Jika kita menghendaki POW 1, $a^1=a^{0+1}=a^0a^1$; pembagian dengan $a>0$ menghasilkan $a^0=1$. Untuk $x>0$ rasional, POW 1 menuntut $a^x a^{-x}=a^{x-x}=a^0=1$. Karena $a^x>0$, ia nonnol, sehingga satu-satunya pilihan $a^{-x}=1/a^x$.

Untuk $m,n$ integer positif, POW 2 menuntut $(a^m)^{1/n}=a^{m/n}$, dan juga $(a^{1/n})^m=a^{m/n}$. Jadi kedua cara mengambil akar dan pangkat harus memberi hasil sama. Ini menjawab pertanyaan *mengapa* definisi berikut alamiah, tetapi belum membuktikan ada sistem seperti itu. Sekarang lakukan konstruksi tersebut.

##### 4.2 Definisi dari akar

Untuk $a>0$, tulis suatu bilangan rasional $q=m/n$ dengan $m\in\mathbb Z$, $n\in\mathbb Z$, $n>0$. Definisikan

```math
a^q=(\sqrt[n]{a})^m.
```

Akar positif dijamin oleh asumsi §2.2, dan pangkat integer $m$ telah didefinisikan, termasuk nol dan negatif. Jadi nilai ini selalu positif dan terdefinisi. Jika $m>0$, artinya pangkat ke-$m$ dari akar orde $n$; jika $m=0$, hasil 1; jika $m<0$, artinya invers pangkat positif dari akar.

**Cara menggunakan definisi:** $\displaystyle 216^{2/3}=(\sqrt[3]{216})^2=6^2=36$. Jangan membaca $216^{2/3}$ sebagai $216^2/3$. Eksponen pecahan adalah satu indeks; garis pecahan pada indeks bukan operasi pembagian hasil pangkat dengan 3. Contoh lainnya $32^{-2/5}=1/(32^{2/5})=1/4$.

Pemeriksaan karakteristik: bila $z=a^{m/n}$, maka $z>0$ dan $z^n=((\sqrt[n]{a})^m)^n=(\sqrt[n]{a})^{mn}=a^m$ dengan hukum pangkat integer. Bahkan apabila $m$ negatif, semua basis di sini positif sehingga hukum integer berlaku. Maka

```math
a^{m/n}=\sqrt[n]{a^m}=(\sqrt[n]{a})^m.
```

Kita bisa memilih rute akar dulu untuk menghindari angka besar. Kedua rute hanya berlaku tanpa batas tambahan pada basis positif.

##### 4.3 Apakah pecahan yang setara memberi nilai yang sama?

Jika $3/4=6/8$, kita harus membuktikan $a^{3/4}=a^{6/8}$, bukan mengasumsikan karena keduanya sama secara notasi. Ini persoalan **terdefinisi dengan baik** (*well-defined*, H15): representasi berbeda dari bilangan yang sama tidak boleh mengubah hasil.

Ambil $m/n=p/q$, dengan $m,p$ integer, $n,q>0$. Tetapkan $r=(\sqrt[n]{a})^m$ dan $s=(\sqrt[q]{a})^p$. Keduanya positif, dan $r^n=a^m$, $s^q=a^p$. Pangkatkan masing-masing ke $nq$:

```math
r^{nq}=(r^n)^q=a^{mq},\qquad
s^{nq}=(s^q)^n=a^{pn}.
```

Kesetaraan pecahan memberi $mq=pn$. Maka $r^{nq}=s^{nq}$. Oleh keunikan akar positif orde $nq$, $r=s$. Definisi tidak bergantung pada pemilihan pembilang dan penyebut, termasuk bila pembilang nol atau negatif.

Untuk $q$ integer, ambil penyebut 1: $a^{q}=(\sqrt[1]{a})^q$ adalah pangkat integer lama. Untuk $q=1/n$, definisi bertepatan dengan akar positif. Tidak ada konflik dengan bab sebelumnya.

Kredit: R1 hlm. 71–72, kontrak POW dan derivasi $a^0,a^{-x},a^{m/n}$. Bukti konstruksi dan ketidakbergantungan representasi pecahan di atas dikembangkan dari asumsi akar dan hukum integer.

#### 5. Membuktikan hukum POW tanpa penalaran melingkar

Dalam seluruh bagian ini $a,b>0$, $x,y$ rasional. Kita hanya menggunakan definisi §4.2 dan keunikan akar positif, bukan mengasumsikan hukum yang sedang dibuktikan.

##### 5.1 POW 1 — penjumlahan indeks

Tuliskan $x=m/n$ dan $y=p/q$, dengan $n,q>0$. Pakai penyebut bersama $N=nq$, maka $x=M/N$, $y=P/N$ dengan $M=mq$, $P=pn$. Dari §4.3, mengganti representasi rasional tidak mengubah pangkat. Definisikan $u=\sqrt[N]{a}$. Lalu

```math
a^x a^y=u^M u^P=u^{M+P}=a^{(M+P)/N}=a^{x+y}.
```

Langkah tengah menggunakan hukum produk pangkat **integer** yang telah dibuktikan pada Bab 2.3 B. Berlaku juga bila $M,P$ negatif, sebab $u>0$. Jika $x$ dan $y$ saling berlawanan, hasil perkalian 1. Misalnya $a^{11/6}a^{-1/3}=a^{9/6}=a^{3/2}$, dengan $a>0$.

**Turunan:** pembagian sama basis $a^x/a^y=a^xa^{-y}=a^{x-y}$. Invers berlaku karena $a^y>0$.

##### 5.2 POW 2 — pangkat dari pangkat

Tuliskan $x=m/n$ dan $y=p/q$, kedua penyebut positif. Tetapkan $r=a^{m/n}>0$, sehingga $r^n=a^m$. Kandidat kiri adalah $L=r^{p/q}>0$, sehingga $L^q=r^p$. Maka

```math
L^{nq}=(L^q)^n=(r^p)^n=(r^n)^p=(a^m)^p=a^{mp}.
```

Perhatikan bahwa setelah menaikkan ke $q$, semua pangkat yang kita gunakan adalah integer. Dari definisi, kandidat kanan $R=a^{mp/(nq)}$ juga positif dan memenuhi $R^{nq}=a^{mp}$. Keunikan akar positif orde $nq$ memberi $L=R$. Jadi

```math
(a^x)^y=a^{xy}.
```

Contoh $(\sqrt[3]{5})^{7/4}=(5^{1/3})^{7/4}=5^{7/12}$. Tidak muncul $5^{1/3+7/4}$, karena kita mengambil pangkat dari **hasil pangkat**, bukan mengalikan dua pangkat dari 5.

##### 5.3 POW 3 — pangkat dari produk

Ambil $x=m/n$. Tetapkan $u=a^x$ dan $v=b^x$. Dari definisi $u^n=a^m$, $v^n=b^m$. Maka

```math
(uv)^n=u^n v^n=a^m b^m=(ab)^m.
```

Produk $uv>0$. Definisi dan keunikan akar positif orde $n$ mengatakan $\sqrt[n]{(ab)^m}=(ab)^x$. Jadi $uv=(ab)^x$. Sekali lagi, hukum untuk pangkat integer menjadi landasan, bukan hukum rasional yang sedang dibuktikan.

**Turunan — hasil bagi:** karena $a/b=a\cdot b^{-1}>0$,

```math
(a/b)^x=a^x(b^{-1})^x=a^xb^{-x}=\frac{a^x}{b^x}.
```

Langkah pangkat negatif sah oleh POW 1 dan langkah $(b^{-1})^x=b^{-x}$ oleh POW 2. Hukum ini juga memasukkan hasil teorema akar hasil bagi sebagai kasus $x=1/n$.

##### 5.4 Syarat yang tidak boleh dihapus

Rangkaian bukti sebelumnya selalu memakai $a>0$. Untuk bilangan negatif, sebagian akar real orde ganjil memang terdefinisi, tetapi tidak ada hukum POW 2 menyeluruh yang aman dipakai dengan semua eksponen rasional. Misalnya $( (-5)^2 )^{1/2}=\sqrt{25}=5$ sedangkan $(-5)^{2\cdot(1/2)}=(-5)^1=-5$. Kedua ruas terdefinisi, tetapi berbeda. Jadi memperluas POW 2 ke semua basis hanya karena beberapa contoh berhasil adalah salah.

Dalam bab ini, $a^{m/n}$ dengan indeks bukan integer digunakan pada $a>0$. Untuk $a=0$ kita dapat mendefinisikan $0^q=0$ bila $q>0$ rasional; aturan nol dengan indeks negatif atau nol tetap tidak didefinisikan. Untuk radikal berbasis negatif orde ganjil, gunakan tanda akar sebagaimana §2.3. Kita tidak akan memanipulasi ekspresi $(-5)^{2/3}$ melintasi berbagai representasi indeks tanpa menentukan konvensi tambahan; akar kubik dan kuadratnya tetap dapat dihitung secara eksplisit. Saat menilai $t^n$ untuk integer $n$, domain yang sesuai dengan pangkat integer tetap berlaku.

Kredit: R1 Bab 3 §3 hlm. 71–73, tiga kondisi POW, contoh komposisi dan basis pecahan. Pembuktian masing-masing hukum dalam bab ini merupakan perluasan dari keunikan dan pangkat integer, bersyarat pada keberadaan akar positif.

#### 6. Memilih prosedur menghitung

##### 6.1 Basis integer dan pangkat dari akar

Untuk $243^{4/5}$, kenali $243=3^5$. POW 2 memberi $(3^5)^{4/5}=3^4=81$. Atau gunakan akar kelima dari 243 adalah 3, kemudian pangkat empat. Untuk $1^{7/9}$, akar orde 9 dari 1 adalah 1, maka $1^q=1$ untuk semua $q$ rasional. Bahkan eksponen negatif tidak mengubah nilai 1.

Jika basis sudah dalam bentuk akar, ubah akar menjadi eksponen $1/n$ dan gabungkan menurut POW 2. Contoh $(\sqrt[4]{11})^8=11^{8/4}=121$. Sebaliknya $(\sqrt3)^5=3^{5/2}=3^2\sqrt3=9\sqrt3$ bukan integer. Jangan langsung mengganti nilai akar yang belum diketahui dengan desimal; bentuk eksak sering lebih sederhana.

Jika $a=16$ dan $q=-3/4$, akar keempat terlebih dahulu: $16^{-3/4}=2^{-3}=1/8$. Penyebut pada indeks tidak langsung menjadi penyebut hasil; tanda negatiflah yang mengambil kebalikan.

##### 6.2 Basis pecahan atau desimal

Untuk $\left(\frac{64}{125}\right)^{2/3}$, gunakan hasil bagi atau akar dulu:

```math
\begin{aligned}
\left(\frac{64}{125}\right)^{2/3}
&=\left(\frac{\sqrt[3]{64}}{\sqrt[3]{125}}\right)^2\\
&=\left(\frac45\right)^2=\frac{16}{25}.
\end{aligned}
```

Contoh basis kurang dari 1 dengan indeks negatif: $(9/100)^{-1/2}=1/\sqrt{9/100}=10/3$, justru lebih besar dari satu. Untuk desimal, ubah dulu dengan tepat menjadi pecahan. Karena $0.008=8/1000=(2/10)^3$, maka $(0.008)^{2/3}=(2/10)^2=0.04$. Contoh lain $(2.56)^{1/2}=(256/100)^{1/2}=16/10=1.6$.

Jangan mengira akar desimal selalu hanya menggeser titik satu tempat. $(0.02)^{1/2}$ tidak bernilai $0.2$ karena $0.2^2=0.04$. Bentuk eksaknya $\sqrt2/10$. Kita dapat membuat pendekatan desimal kemudian, tetapi akar irasional tidak dapat ditulis persis sebagai desimal berhingga.

##### 6.3 Banyak basis, bentuk 2^k 3^m a^r b^s

Hukum pangkat integer bagian sebelumnya dapat menghimpun faktor dengan basis prima dan basis simbolis. Misalkan $a,b\ne0$. Kita ingin menulis

```math
\frac{72a^{-3}b^4}{16a^2b^{-1}}
```

sebagai hasil kali $2^k3^m a^r b^s$ dengan keempat indeks integer. Kenali $72=2^3 3^2$, $16=2^4$; per basis, kurangi indeks pembilang dengan penyebut. Maka $k=3-4=-1$, $m=2-0=2$, $r=-3-2=-5$, $s=4-(-1)=5$. Jawabannya $2^{-1}3^2a^{-5}b^5$. Uji dengan menulis balik: $2^{-1}3^2=9/2=72/16$, $a^{-5}=1/a^5$, dan faktor $b^5$ tepat.

Konvensi soal ini meminta **indeks integer**, jadi indeks negatif diperbolehkan, tidak perlu memindahkan ke garis penyebut kecuali diminta. Untuk produk yang memiliki suku jumlah di dalam kurung, jangan memecahnya seolah produk. Contoh $2^3(a+b)^4$ bukan $2^3a^4b^4$.

Bila basis simbolis didefinisikan nonnol dari awal, semua lawan indeks integer sah bahkan jika basis negatif. Berbeda bila indeks pecahan digunakan: barulah kontrak basis positif perlu dinyatakan. Keterampilan memisahkan faktor bukan alasan memperluas domain yang tidak sah.

Kredit: R1 hlm. 73–74, seluruh keluarga latihan bentuk basis, pangkat berlapis, integer, pecahan/desimal. Contoh latihan ditulis sendiri.

#### 7. Apakah hasil pangkat termasuk rasional?

##### 7.1 Fakta dasar tentang akar irasional

Bilangan rasional adalah hasil bagi dua integer dengan penyebut nonnol. Integer adalah subhimpunannya ($z=z/1$), namun rasional tidak harus integer. Bilangan real yang bukan rasional disebut irasional. Dari Bab 0.3 kita tahu ada akar real yang tidak rasional. Kita ulang argumen untuk akar prima sehingga dapat menggunakannya sebagai alat bukti.

Misalkan $\sqrt{p}=u/v$ untuk $p$ bilangan prima positif, $u,v$ integer positif dengan FPB 1. Maka $u^2=pv^2$. Karena $p$ prima membagi $u^2$, $p$ membagi $u$. Tulis $u=pk$ dengan $k$ integer. Substitusi memberi $p^2k^2=pv^2$, sehingga $pk^2=v^2$. Maka $p$ juga membagi $v$. Ini bertentangan dengan FPB 1, sebab pecahan semula dipilih dalam bentuk sederhana. Dengan demikian $\sqrt p$ irasional. Kita menggunakan fakta pembagian prima atas produk dari teori faktor di Bab 0.2; ia bukan klaim berdasarkan banyaknya digit kalkulator.

##### 7.2 Pangkat genap dan ganjil suatu akar

Untuk eksponen integer $k$, dengan $p$ prima:

- Jika $k=2h$, $(\sqrt p)^k=p^h$, rasional. Untuk $h\ge0$ nilainya integer; bila $h<0$ nilainya pecahan kebalikan yang bukan integer.
- Jika $k=2h+1$, $(\sqrt p)^k=p^h\sqrt p$. Faktor $p^h$ rasional dan nonnol. Jika hasil rasional, membaginya dengan $p^h$ akan membuat $\sqrt p$ rasional, kontradiksi. Jadi hasil irasional, termasuk bila $k$ ganjil negatif.

Contoh $(\sqrt7)^6=7^3=343$ integer. $(\sqrt7)^5=49\sqrt7$ irasional, jadi tidak mungkin integer. $(\sqrt7)^{-5}=7^{-3}\sqrt7=\sqrt7/343$, juga irasional. Cara kedua menyatakan $1/(49\sqrt7)$; kedua bentuk ekuivalen, tetapi cara pertama berguna untuk menampakkan alasan irasionalitas.

Penting: invers dari **setiap** real nonnol adalah real; invers dari rasional nonnol tetap rasional. Jika $t$ irasional dan nonnol tetapi $1/t$ rasional, maka $t=1/(1/t)$ rasional, kontradiksi. Maka invers irasional nonnol adalah irasional. Namun produk dua irasional tidak otomatis irasional, karena $\sqrt7\sqrt7=7$.

##### 7.3 Kriteria akar dan pangkat rasional integer

Kita dapat memperluas penalaran dengan faktorisasi prima yang unik. Misal $A>0$ integer, dengan $A=p_1^{e_1}\cdots p_j^{e_j}$ dan $e_i$ integer positif. Untuk $A=1$ produk kosong dianggap 1. Jika $r=m/n$ dalam bentuk sederhana, $n>0$, maka $A^r$ rasional tepat jika setiap $e_i m$ habis dibagi $n$ (ekuivalen, setiap $e_i$ habis dibagi $n$ karena FPB $m,n=1$). Bukti ringkas:

Jika $A^r=u/v>0$ dengan $u,v$ integer positif, FPB 1, maka $(u/v)^n=A^m$. Dalam faktorisasi prima rasio tersebut, setiap indeks prima pada ruas kiri merupakan kelipatan $n$, baik indeks itu positif maupun negatif. Ruas kanan memiliki indeks $e_i m$ untuk prima-prima $A$, nol untuk prima yang lain. Keunikan faktorisasi prima integer (setelah menyingkirkan penyebut) menuntut indeks sama. Jadi $n\mid e_i m$. Karena FPB $m,n=1$, $n\mid e_i$. Sebaliknya, bila semua $n\mid e_i$, tulis $e_i=n d_i$. Maka $A=(\prod_i p_i^{d_i})^n$; akar orde $n$ adalah integer $\prod_i p_i^{d_i}$, dan pangkat integer $m$ darinya rasional. Ini bukti perlu dan cukup, berdasarkan teori bilangan yang sudah dibangun.

Contoh $144^{1/2}=12$ karena $144=2^4 3^2$. Namun $144^{1/3}$ irasional karena 4 dan 2 bukan kelipatan 3. $72^{3/2}$ irasional karena $72=2^3 3^2$ dan indeks 3 pada 2 ganjil. Untuk $A=1$, $1^r=1$ bagi seluruh rasional $r$ tanpa perlu mengecek faktor prima.

Catatan: membuktikan suatu angka tidak integer tidak otomatis membuktikan ia irasional ($3/2$ kontra-contoh). Kriteria ini hanya untuk pangkat rasional dengan basis integer positif, bukan otomatis untuk semua bilangan real.

Kredit: R1 hlm. 74 latihan 2–6, yang menilai integer, rasionalitas dan invers pangkat akar; argumen umum dengan prima dikembangkan dari teori faktor dan akar.

#### 8. Persamaan berpangkat: jangan kehilangan solusi negatif

##### 8.1 Persamaan dasar t^n=c

Jika $n$ integer positif, $c$ real, kita dapat mengklasifikasikan solusi $t^n=c$.

| Kondisi | Himpunan solusi real |
|---|---|
| $n$ ganjil, $c>0$ | $\{\sqrt[n]{c}\}$ |
| $n$ ganjil, $c<0$ | $\{-\sqrt[n]{-c}\}$ |
| $n$ ganjil atau genap, $c=0$ | $\{0\}$ |
| $n$ genap, $c>0$ | $\{-\sqrt[n]{c},\sqrt[n]{c}\}$ |
| $n$ genap, $c<0$ | $\varnothing$ |

Kebenaran tabel berasal dari sifat tanda dan keunikan akar positif. Untuk pangkat genap, setiap solusi harus memenuhi $|t|=\sqrt[n]{c}$, maka dua kemungkinan tanda muncul bila $c>0$. Untuk $c=0$ kedua tanda berimpit jadi satu. Tanda $\pm$ merupakan singkatan daftar dua kemungkinan di sebuah persamaan, bukan nilai tanda akar.

Misal $(x-4)^3=11$. Substitusikan $t=x-4$. Pangkat ganjil dengan ruas kanan positif: $t=\sqrt[3]{11}$, sehingga $x=4+\sqrt[3]{11}$. Ini solusi eksak walaupun bukan desimal berhingga. Uji substitusi: $(4+\sqrt[3]{11}-4)^3=11$.

Contoh genap: $(x+6)^2=49$. $t=x+6=\pm7$, maka $x=1$ atau $x=-13$. Jika hanya mengambil $t=7$, kita kehilangan satu solusi yang sah. Jika ruas kanan $-49$, tidak ada solusi real. Jika $(x+6)^2=0$, satu-satunya solusi $x=-6$.

Untuk $(Ax+B)^n=c$ dengan $A\ne0$, tentukan dahulu semua nilai $t=Ax+B$ dari tabel dan selesaikan $x=(t-B)/A$. Bila $A=0$, tidak dibagi dengan nol: ekspresi menjadi konstan $B^n$. Semua $x$ real menjadi solusi jika konstanta terdefinisi dan sama dengan $c$, atau tidak ada solusi jika persamaan salah/tidak terdefinisi. Ini adalah kasus degenerat yang tidak boleh hilang sewaktu menyederhanakan.

##### 8.2 Persamaan dengan indeks negatif

Misalkan $k$ integer positif dan $t^{-k}=c$. Domain asli adalah $t\ne0$. Karena $t^{-k}=1/t^k$, ia tidak pernah nol untuk setiap $t$ dalam domain. Jika $c=0$, tidak ada solusi. Jika $c\ne0$, kita boleh mengambil invers pada kedua ruas:

```math
t^{-k}=c\quad\Longleftrightarrow\quad t^k=1/c,\qquad t\ne0,\ c\ne0.
```

Setelah itu gunakan tabel §8.1. Perhatikan $1/c$ mempunyai tanda yang sama dengan $c$, sehingga genap dengan $c<0$ tidak punya solusi. Ganjil dengan $c<0$ punya solusi negatif. Hasil untuk $c\ne0$ tidak akan memberi $t=0$ karena $1/c\ne0$, namun tetap periksa domain asli.

Contoh $(x-7)^{-2}=16$. Syarat $x\ne7$. Ubah ke $(x-7)^2=1/16$, sehingga $x-7=\pm1/4$. Dua solusi $x=29/4$ dan $x=27/4$. Uji: pada kedua kasus kuadrat basis $1/16$, kebalikannya 16.

Contoh $(3x+2)^{-3}=-8$. Domain $x\ne-2/3$. Setelah dibalik, $(3x+2)^3=-1/8$. Pangkat ganjil menghasilkan $3x+2=-1/2$. Maka $3x=-5/2$ dan $x=-5/6$. Substitusi $3(-5/6)+2=-1/2\ne0$, pangkat negatif tiga memiliki nilai $1/(-1/8)=-8$.

Contoh $(2x-1)^{-4}=81$. Balik: $(2x-1)^4=1/81=(1/3)^4$. Maka $2x-1=\pm1/3$. Solusi $2/3$ dan $1/3$, keduanya bukan $1/2$ sehingga terdefinisi.

Contoh tidak mungkin: $(x+2)^{-2}=-3$ karena kuadrat nonnol positif dan inversnya positif. $(x+2)^{-3}=0$ juga tidak mungkin, meski pangkat ganjil dapat memiliki nilai negatif. Bentuk $(x+2)^0=1$ memiliki semua real kecuali $-2$; jika ruas kanan bukan 1, solusi kosong. Tiga keadaan berbeda: negatif, nol, positif.

##### 8.3 Cara memeriksa setiap solusi

Sebelum mengubah persamaan, tuliskan domain asli. Sesudah menghitung, lakukan tiga cek:

1. Apakah basis untuk pangkat negatif atau nol nonnol?
2. Apakah semua tanda dihasilkan sesuai paritas?
3. Jika solusi disubstitusi ke **persamaan asli**, benarkah kesetaraan itu?

Contoh seorang siswa menyelesaikan $(2x+5)^4=16$ dengan mengambil akar keempat, menulis $2x+5=2$, lalu selesai. Langkah akar membuat $\sqrt[4]{(2x+5)^4}=|2x+5|$ sehingga yang benar $|2x+5|=2$. Kasus $2x+5=-2$ juga perlu. Hasil $x=-3/2$ atau $-7/2$. Uji basis 2 dan -2, keduanya berpangkat empat menjadi 16.

Kredit: R1 Bab 3 §3 hlm. 74, seluruh tipe latihan persamaan, termasuk pangkat positif/negatif, kuadrat/kubik/orde empat, ruas kanan bukan pangkat integer sempurna dan peringatan tanda; perluasan seluruh kasus $c\le0$, eksponen nol, koefisien nol dan pemeriksaan domain adalah pengembangan dari teori.

#### 9. Jembatan menuju real yang lengkap

Pangkat rasional menyelesaikan masalah bila indeks merupakan hasil bagi dua integer. Bagaimana jika indeks adalah $\sqrt3$? Kita telah membuktikan bahwa $\sqrt3$ tidak rasional. Maka tidak ada pasangan $m,n$ integer dengan penyebut nonnol yang menyatakannya. Definisi §4.2 tidak mencukupi untuk memberi makna $5^{\sqrt3}$.

Ada ide: pilih rasional yang mendekati $\sqrt3$ (misalnya 1.7, 1.73, 1.732, dan seterusnya) lalu lihat pangkat 5 yang berasosiasi dengan nilai-nilai tersebut. Namun untuk menjadikan ide ini sebagai **definisi**, kita harus membuktikan ada nilai limit yang unik, tidak bergantung pada pendekatan yang dipilih, serta konsisten dengan hukum pangkat. Contoh digit bukan bukti keberadaan limit. Lang hlm. 73 menyatakan bahwa perluasan ke eksponen irasional yang konsisten dapat dilakukan, tetapi menunda pengembangan sistematis. Kita juga menundanya hingga fungsi eksponensial, limit, dan struktur real.

Mengapa kita menggunakan bilangan real, bukan hanya rasional? Bilangan rasional sudah memiliki aturan tambah, kali, invers nonnol, dan urutan. Namun $2$ rasional sementara persamaan $r^2=2$ tidak memiliki solusi rasional. Dalam real, kita mengakui adanya $\sqrt2$. Jadi aturan field dan urutan saja tidak cukup untuk menyimpulkan setiap akar yang intuitif harus ada.

Salah satu cara lebih formal untuk membedakan real dari rasional adalah **kelengkapan**. Sebuah himpunan tak kosong yang dibatasi di atas memiliki batas atas terkecil dalam real. Ini bukan sekadar mengatakan himpunan memiliki maksimum. Sebagai contoh, bilangan real $t$ dengan $0\le t<1$ tidak memiliki anggota maksimum, sebab antara setiap $t<1$ dan 1 ada rata-rata yang lebih besar namun masih di bawah 1; tetapi 1 adalah batas atas terkecil. Untuk rasional, himpunan bilangan nonnegatif rasional yang kuadratnya kurang dari 2 dibatasi atas, dan dalam real batas atas terkecilnya adalah $\sqrt2$. Kita belum membuktikan karakterisasi tersebut dari awal; tujuannya memperlihatkan perbedaan gagasan kelengkapan dan keberadaan maksimum.

Dalam bab ini hanya keberadaan akar positif digunakan sebagai landasan yang dinyatakan terang. Keunikan, hukum produk akar, konstruksi pangkat rasional, POW 1–3 dan semua deduksi selanjutnya telah diturunkan dari landasan tersebut. Mengetahui apa yang dibuktikan dan apa yang diasumsikan adalah bagian dari kedewasaan matematis.

Kredit: R1 hlm. 73, diskusi eksponen irasional, perbedaan real dan rasional serta penundaan pembuktian konsekuensi kelengkapan. Istilah batas atas terkecil diberikan sebagai pengantar; pembuktian menyeluruh menyusul pada analisis real/kalkulus.
#### 10. Latihan bertingkat

Kerjakan tanpa kalkulator jika memungkinkan. Nilai real secara eksak (gunakan akar bila perlu). Bedakan nilai suatu ekspresi dari himpunan solusi persamaan. Jangan mengganti pecahan eksak dengan pendekatan. Jika tidak terdefinisi, nyatakan alasannya.

##### A. Mengorganisasi faktor integer

1. Untuk $a,b\ne0$, tulis $(2^{3}3^{1}a^{-4}b^{5})(2^{-2}3^{2}a^{3}b^{-1})$ sebagai $2^k3^ma^rb^s$.
2. Untuk $a,b\ne0$, tulis $\frac{2^{5}3^{-3}a^{6}b^{-2}}{2^{2}3^{1}a^{-4}b^{3}}$ sebagai $2^k3^ma^rb^s$.
3. Untuk $a,b\ne0$, tulis $(2^{-1}3^{4}a^{3}b^{-7})(2^{4}3^{-2}a^{-1}b^{6})$ sebagai $2^k3^ma^rb^s$.
4. Untuk $a,b\ne0$, tulis $\frac{2^{6}3^{2}a^{5}b^{-3}}{2^{4}3^{3}a^{-2}b^{7}}$ sebagai $2^k3^ma^rb^s$.
5. Untuk $a,b\ne0$, tulis $(2^{2}3^{-5}a^{-3}b^{8})(2^{-3}3^{4}a^{9}b^{-6})$ sebagai $2^k3^ma^rb^s$.
6. Untuk $a,b\ne0$, tulis $\frac{2^{5}3^{3}a^{-4}b^{2}}{2^{-2}3^{-1}a^{4}b^{-5}}$ sebagai $2^k3^ma^rb^s$.
7. Untuk $a,b\ne0$, tulis $(2^{1}3^{2}a^{-2}b^{3})(2^{-1}3^{3}a^{4}b^{-5})$ sebagai $2^k3^ma^rb^s$.
8. Untuk $a,b\ne0$, tulis $\frac{2^{0}3^{2}a^{3}b^{-4}}{2^{5}3^{-1}a^{-5}b^{4}}$ sebagai $2^k3^ma^rb^s$.
9. Untuk $a,b\ne0$, tulis $\frac{108a^3b^{-4}}{32a^{-2}b^7}$ sebagai $2^k3^ma^rb^s$.
10. Uraikan $\frac{27a^{-5}b^8}{96a^2b^{-3}}$ ke bentuk yang sama, untuk $a,b\ne0$.

##### B. Akar dan pangkat basis integer

11. Hitung eksak $1024^{\frac{1}{5}}$.
12. Hitung eksak $343^{\frac{2}{3}}$.
13. Hitung eksak $625^{\frac{3}{4}}$.
14. Hitung eksak $128^{\frac{4}{7}}$.
15. Hitung eksak $729^{\frac{1}{3}}$.
16. Hitung eksak $216^{\frac{1}{3}}$.
17. Hitung eksak $1^{\frac{7}{11}}$.
18. Hitung eksak $125^{-\frac{2}{3}}$.
19. Hitung eksak $256^{-\frac{3}{4}}$.
20. Hitung eksak $512^{\frac{5}{9}}$.
21. Hitung eksak $81^{\frac{3}{2}}$.
22. Hitung eksak $243^{-\frac{4}{5}}$.
23. Evaluasi $0^{1/4}$ menggunakan ekstensi untuk indeks positif.
24. Hitung $\sqrt[3]{-512}$.
25. Hitung $\sqrt[5]{-243}$.
26. Hitung $\sqrt[7]{-128}$.
27. Hitung $\sqrt[7]{0}$.
28. Hitung $\sqrt[6]{15625}$.
29. Tentukan nilai atau jelaskan larangan $\sqrt[4]{-625}$.
30. Tentukan nilai atau jelaskan larangan $\sqrt[0]{81}$.
31. Tentukan nilai atau jelaskan larangan $0^{-2/3}$.
32. Tentukan nilai atau jelaskan larangan $0^0$.
33. Tentukan nilai atau jelaskan larangan $\sqrt{(-17)^2}$.
34. Tentukan nilai atau jelaskan larangan $\sqrt[3]{(-11)^3}$.

##### C. Basis pecahan dan desimal

35. Hitung $\left(\frac{8}{343}\right)^{\frac{2}{3}}$ sebagai pecahan sederhana.
36. Hitung $\left(\frac{16}{81}\right)^{\frac{3}{2}}$ sebagai pecahan sederhana.
37. Hitung $\left(\frac{9}{64}\right)^{\frac{1}{2}}$ sebagai pecahan sederhana.
38. Hitung $\left(\frac{125}{1331}\right)^{\frac{2}{3}}$ sebagai pecahan sederhana.
39. Hitung $\left(\frac{49}{4}\right)^{\frac{3}{2}}$ sebagai pecahan sederhana.
40. Hitung $\left(\frac{16}{625}\right)^{-\frac{1}{4}}$ sebagai pecahan sederhana.
41. Hitung $\left(\frac{27}{64}\right)^{-\frac{2}{3}}$ sebagai pecahan sederhana.
42. Hitung $\left(\frac{36}{49}\right)^{-\frac{3}{2}}$ sebagai pecahan sederhana.
43. Hitung $\left(\frac{64}{125}\right)^{\frac{2}{3}}$ sebagai pecahan sederhana.
44. Hitung $\left(\frac{1}{243}\right)^{\frac{2}{5}}$ sebagai pecahan sederhana.
45. Hitung $(0.49)^{\frac{1}{2}}$ dalam desimal eksak.
46. Hitung $(0.064)^{\frac{1}{3}}$ dalam desimal eksak.
47. Hitung $(0.216)^{\frac{2}{3}}$ dalam desimal eksak.
48. Hitung $(0.2401)^{\frac{1}{4}}$ dalam desimal eksak.
49. Hitung $(4.41)^{\frac{1}{2}}$ dalam desimal eksak.
50. Hitung $(0.00032)^{\frac{2}{5}}$ dalam desimal eksak.
51. Hitung $(0.0625)^{-\frac{1}{4}}$ dalam desimal eksak.
52. Hitung $(0.0016)^{\frac{1}{2}}$ dalam desimal eksak.

##### D. Hukum POW, domain dan bukti

53. Sederhanakan menjadi satu pangkat dengan basis sama $\left(3^{\frac{3}{5}}\right)^{\frac{7}{4}}$.
54. Sederhanakan menjadi satu pangkat dengan basis sama $\left(7^{\frac{1}{2}}\right)^{\frac{5}{6}}$.
55. Sederhanakan menjadi satu pangkat dengan basis sama $\left(11^{-\frac{3}{7}}\right)^{\frac{2}{5}}$.
56. Sederhanakan menjadi satu pangkat dengan basis sama $\left(5^{\frac{8}{9}}\right)^{-\frac{3}{4}}$.
57. Sederhanakan menjadi satu pangkat dengan basis sama $2^{\frac{2}{3}}2^{\frac{5}{6}}$.
58. Sederhanakan menjadi satu pangkat dengan basis sama $13^{-\frac{2}{5}}13^{\frac{3}{10}}$.
59. Sederhanakan menjadi satu pangkat dengan basis sama $\frac{6^{\frac{7}{12}}}{6^{\frac{5}{8}}}$.
60. Sederhanakan menjadi satu pangkat dengan basis sama $\frac{3^{\frac{2}{5}}}{3^{\frac{8}{15}}}$.
61. Buktikan $a^{7/12}=a^{21/36}$ dengan $a>0$ tanpa mengasumsikan POW 2.
62. Untuk $a,b>0$, sederhanakan $(a^{5/6}b^{-3/4})^{12}$.
63. Untuk $x,y>0$, sederhanakan $\frac{(x^2y^3)^{1/2}}{(xy)^{1/2}}$.
64. Bandingkan $(\sqrt{13})^{9/5}$ dan $13^{9/10}$.
65. Apakah $\sqrt[6]{64}\sqrt[6]{729}=\sqrt[6]{64\cdot729}$? Hitung.
66. Apakah $\sqrt{36+64}=\sqrt{36}+\sqrt{64}$?
67. Bantah penggunaan POW 2 pada basis negatif dengan $((-6)^4)^{1/4}$.

##### E. Rasionalitas, tanda dan klasifikasi

68. Klasifikasikan $(\sqrt{5})^{8}$ sebagai integer, rasional bukan integer, atau irasional.
69. Klasifikasikan $(\sqrt{11})^{3}$ sebagai integer, rasional bukan integer, atau irasional.
70. Klasifikasikan $(\sqrt{13})^{-3}$ sebagai integer, rasional bukan integer, atau irasional.
71. Klasifikasikan $(\sqrt{5})^{-4}$ sebagai integer, rasional bukan integer, atau irasional.
72. Klasifikasikan $(\sqrt{7})^{7}$ sebagai integer, rasional bukan integer, atau irasional.
73. Klasifikasikan $(\sqrt{17})^{0}$ sebagai integer, rasional bukan integer, atau irasional.
74. Klasifikasikan $(\sqrt{3})^{-7}$ sebagai integer, rasional bukan integer, atau irasional.
75. Klasifikasikan $(\sqrt{19})^{2}$ sebagai integer, rasional bukan integer, atau irasional.
76. Klasifikasikan $(\sqrt{11})^{-8}$ sebagai integer, rasional bukan integer, atau irasional.
77. Apakah $72^{\frac{1}{4}}$ rasional? Buktikan dari faktorisasi prima.
78. Apakah $196^{\frac{3}{2}}$ rasional? Buktikan dari faktorisasi prima.
79. Apakah $2500^{-\frac{3}{2}}$ rasional? Buktikan dari faktorisasi prima.
80. Apakah $216^{\frac{1}{2}}$ rasional? Buktikan dari faktorisasi prima.
81. Apakah $256^{\frac{3}{4}}$ rasional? Buktikan dari faktorisasi prima.
82. Apakah $12^{\frac{2}{3}}$ rasional? Buktikan dari faktorisasi prima.
83. Apakah $1^{-\frac{8}{9}}$ rasional? Buktikan dari faktorisasi prima.
84. Apakah $1024^{\frac{2}{5}}$ rasional? Buktikan dari faktorisasi prima.
85. Apakah $100^{\frac{1}{3}}$ rasional? Buktikan dari faktorisasi prima.

##### F. Persamaan berpangkat integer, semua tanda

86. Cari semua solusi real $(x-8)^{3}=125$.
87. Cari semua solusi real $(x+4)^{2}=81$.
88. Cari semua solusi real $(x+3)^{3}=-216$.
89. Cari semua solusi real $(2x-5)^{4}=16$.
90. Cari semua solusi real $(3x+4)^{2}=0$.
91. Cari semua solusi real $(x+9)^{6}=64$.
92. Cari semua solusi real $(-2x+3)^{3}=343$.
93. Cari semua solusi real $(4x-7)^{2}=-25$.
94. Cari semua solusi real $(2x-7)^{-2}=25$.
95. Cari semua solusi real $(5x+3)^{-3}=64$.
96. Cari semua solusi real $(2x+5)^{-4}=256$.
97. Cari semua solusi real $(-3x+7)^{-3}=-125$.
98. Cari semua solusi real $(2x-1)^{-4}=625$.
99. Cari semua solusi real $(x+2)^{-5}=0$.
100. Cari semua solusi real $(4x-9)^{-2}=-16$.
101. Cari semua solusi real $(5x+1)^{-3}=-\frac{1}{27}$.
102. Cari semua solusi real $(x-5)^{2}=\frac{1}{16}$.
103. Cari semua solusi real $(-2x+9)^{3}=\frac{1}{27}$.
104. Cari semua solusi real $(5x-3)^{4}=\frac{81}{16}$.
105. Cari semua solusi real $(2x+7)^{1}=-11$.
106. Cari semua solusi real $(3x-8)^{0}=1$.
107. Cari semua solusi real $(6x-1)^{0}=2$.
108. Cari himpunan semua $x\in\mathbb R$ (koefisien $x$ nol) yang memenuhi $(8)^{2}=64$.
109. Cari himpunan semua $x\in\mathbb R$ (koefisien $x$ nol) yang memenuhi $(3)^{-2}=\frac{1}{8}$.
110. Cari himpunan semua $x\in\mathbb R$ (koefisien $x$ nol) yang memenuhi $(0)^{-2}=1$.
111. Cari semua solusi real $(2x-9)^{-2}=\frac{1}{49}$.
112. Selesaikan $(x-6)^3=19$.
113. Selesaikan $(2x+1)^4=13$.
114. Selesaikan $(3x-4)^{-2}=6$.
115. Selesaikan $(x+1)^3=-13$.
116. Selesaikan $\sqrt[4]{(x-3)^4}=9$.
117. Mengapa mengambil akar keempat dari $(x-1)^4=256$ tidak membuktikan bahwa $x=5$ adalah satu-satunya solusi?

#### 11. Pembahasan latihan

Periksa kembali dengan mengembalikan nilai ke pangkat asal, atau dengan memeriksa definisi akar, tanda, serta domain. Pembuktian rasionalitas memerlukan alasan, bukan hanya nilai pendekatan.

##### A. Mengorganisasi faktor integer

1. $2^{1}3^{3}a^{-1}b^{4}$. Empat indeks hasil berurutan $(1,3,-1,4)$, dari penjumlahan indeks masing-masing basis.
2. $2^{3}3^{-4}a^{10}b^{-5}$. Empat indeks hasil berurutan $(3,-4,10,-5)$, dari pengurangan indeks masing-masing basis.
3. $2^{3}3^{2}a^{2}b^{-1}$. Empat indeks hasil berurutan $(3,2,2,-1)$, dari penjumlahan indeks masing-masing basis.
4. $2^{2}3^{-1}a^{7}b^{-10}$. Empat indeks hasil berurutan $(2,-1,7,-10)$, dari pengurangan indeks masing-masing basis.
5. $2^{-1}3^{-1}a^{6}b^{2}$. Empat indeks hasil berurutan $(-1,-1,6,2)$, dari penjumlahan indeks masing-masing basis.
6. $2^{7}3^{4}a^{-8}b^{7}$. Empat indeks hasil berurutan $(7,4,-8,7)$, dari pengurangan indeks masing-masing basis.
7. $2^{0}3^{5}a^{2}b^{-2}$. Empat indeks hasil berurutan $(0,5,2,-2)$, dari penjumlahan indeks masing-masing basis.
8. $2^{-5}3^{3}a^{8}b^{-8}$. Empat indeks hasil berurutan $(-5,3,8,-8)$, dari pengurangan indeks masing-masing basis.
9. $2^{-3}3^3a^5b^{-11}$; $108=2^2 3^3$, $32=2^5$. 
10. $2^{-5}3^2a^{-7}b^{11}$; $96=2^5 3$; indeks basis lain dikurangkan.

##### B. Akar dan pangkat basis integer

11. $4^{1}=4$; akar orde 5 dari 1024 adalah 4.
12. $7^{2}=49$; akar orde 3 dari 343 adalah 7.
13. $5^{3}=125$; akar orde 4 dari 625 adalah 5.
14. $2^{4}=16$; akar orde 7 dari 128 adalah 2.
15. $3^{2}=9$; akar orde 6 dari 729 adalah 3.
16. $6^{1}=6$; akar orde 3 dari 216 adalah 6.
17. $1^{7}=1$; akar orde 11 dari 1 adalah 1.
18. $5^{-2}=\frac{1}{25}$; akar orde 3 dari 125 adalah 5.
19. $4^{-3}=\frac{1}{64}$; akar orde 4 dari 256 adalah 4.
20. $2^{5}=32$; akar orde 9 dari 512 adalah 2.
21. $9^{3}=729$; akar orde 2 dari 81 adalah 9.
22. $3^{-4}=\frac{1}{81}$; akar orde 5 dari 243 adalah 3.
23. $0$; pangkat empat dari nol adalah nol dan akar tak negatif unik.
24. $-8$, sebab $(-8)^{3}=-512$ dan tanda sesuai definisi.
25. $-3$, sebab $(-3)^{5}=-243$ dan tanda sesuai definisi.
26. $-2$, sebab $(-2)^{7}=-128$ dan tanda sesuai definisi.
27. $0$, sebab $(0)^{7}=0$ dan tanda sesuai definisi.
28. $5$, sebab $(5)^{6}=15625$ dan tanda sesuai definisi.
29. Tidak ada nilai real; pangkat empat dari setiap real tak negatif.
30. Tidak didefinisikan; indeks akar harus integer positif.
31. Tidak terdefinisi, karena akan memerlukan invers dari nol.
32. Tidak didefinisikan dalam kontrak pangkat ini.
33. $17$; akar utama kuadrat sama dengan nilai mutlak.
34. $-11$; akar ganjil memulihkan tanda asli.

##### C. Basis pecahan dan desimal

35. $\left(\frac{2}{7}\right)^{2}=\frac{4}{49}$; akar positif orde 3 dari basis adalah $\frac{2}{7}$.
36. $\left(\frac{4}{9}\right)^{3}=\frac{64}{729}$; akar positif orde 2 dari basis adalah $\frac{4}{9}$.
37. $\left(\frac{3}{8}\right)^{1}=\frac{3}{8}$; akar positif orde 2 dari basis adalah $\frac{3}{8}$.
38. $\left(\frac{5}{11}\right)^{2}=\frac{25}{121}$; akar positif orde 3 dari basis adalah $\frac{5}{11}$.
39. $\left(\frac{7}{2}\right)^{3}=\frac{343}{8}$; akar positif orde 2 dari basis adalah $\frac{7}{2}$.
40. $\left(\frac{2}{5}\right)^{-1}=\frac{5}{2}$; akar positif orde 4 dari basis adalah $\frac{2}{5}$.
41. $\left(\frac{3}{4}\right)^{-2}=\frac{16}{9}$; akar positif orde 3 dari basis adalah $\frac{3}{4}$.
42. $\left(\frac{6}{7}\right)^{-3}=\frac{343}{216}$; akar positif orde 2 dari basis adalah $\frac{6}{7}$.
43. $\left(\frac{4}{5}\right)^{2}=\frac{16}{25}$; akar positif orde 3 dari basis adalah $\frac{4}{5}$.
44. $\left(\frac{1}{3}\right)^{2}=\frac{1}{9}$; akar positif orde 5 dari basis adalah $\frac{1}{3}$.
45. $(\frac{7}{10})^{1}=\frac{7}{10}=0.7$; cek dengan pangkat orde 2 dari akar.
46. $(\frac{2}{5})^{1}=\frac{2}{5}=0.4$; cek dengan pangkat orde 3 dari akar.
47. $(\frac{3}{5})^{2}=\frac{9}{25}=0.36$; cek dengan pangkat orde 3 dari akar.
48. $(\frac{7}{10})^{1}=\frac{7}{10}=0.7$; cek dengan pangkat orde 4 dari akar.
49. $(\frac{21}{10})^{1}=\frac{21}{10}=2.1$; cek dengan pangkat orde 2 dari akar.
50. $(\frac{1}{5})^{2}=\frac{1}{25}=0.04$; cek dengan pangkat orde 5 dari akar.
51. $(\frac{1}{2})^{-1}=2=2$; cek dengan pangkat orde 4 dari akar.
52. $(\frac{1}{5})^{2}=\frac{1}{25}=0.04$; gunakan $1/2=2/4$, kemudian cek dengan pangkat orde 4 dari akar.

##### D. Hukum POW, domain dan bukti

53. $3^{\frac{21}{20}}$; kalikan kedua indeks rasional.
54. $7^{\frac{5}{12}}$; kalikan kedua indeks rasional.
55. $11^{-\frac{6}{35}}$; kalikan kedua indeks rasional.
56. $5^{-\frac{2}{3}}$; kalikan kedua indeks rasional.
57. $2^{\frac{3}{2}}$; jumlahkan kedua indeks rasional.
58. $13^{-\frac{1}{10}}$; jumlahkan kedua indeks rasional.
59. $6^{-\frac{1}{24}}$; kurangkan kedua indeks rasional.
60. $3^{-\frac{2}{15}}$; kurangkan kedua indeks rasional.
61. Kedua kandidat positif; pangkatkan ke 36 sehingga keduanya sama dengan $a^{21}$. Keunikan akar positif orde 36 memberi kesamaan.
62. $a^{10}b^{-9}$ menggunakan POW 3 dan POW 2.
63. $x^{1/2}y$; indeks $x:1-1/2=1/2$, $y:3/2-1/2=1$.
64. Keduanya sama, karena POW 2 memberikan $(13^{1/2})^{9/5}=13^{9/10}$.
65. Ya, kedua radikand positif, dan kiri $2\cdot3=6$; $6^6=46656=64\cdot729$.
66. Tidak, $10\ne14$; teorema akar berlaku pada produk, bukan jumlah.
67. Kiri $\sqrt[4]{1296}=6$; ekspresi setelah mengalikan indeks memberi $(-6)^1=-6$, sehingga hukum tanpa syarat salah.

##### E. Rasionalitas, tanda dan klasifikasi

68. $625$, integer, sebab indeks genap.
69. $11\sqrt{11}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
70. $\frac{1}{169}\sqrt{13}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
71. $\frac{1}{25}$, rasional, bukan integer, sebab indeks genap.
72. $343\sqrt{7}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
73. $1$, integer, sebab indeks genap.
74. $\frac{1}{81}\sqrt{3}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
75. $19$, integer, sebab indeks genap.
76. $\frac{1}{14641}$, rasional, bukan integer, sebab indeks genap.
77. $72=2^{3}\cdot3^{2}$; penyebut indeks bentuk sederhana 4. Irasional, sebab indeks 3 pada basis 2, 2 pada basis 3 tidak habis dibagi 4.
78. $196=2^{2}\cdot7^{2}$; penyebut indeks bentuk sederhana 2. Rasional, sebab seluruh indeks habis dibagi 2.
79. $2500=2^{2}\cdot5^{4}$; penyebut indeks bentuk sederhana 2. Rasional, sebab seluruh indeks habis dibagi 2.
80. $216=2^{3}\cdot3^{3}$; penyebut indeks bentuk sederhana 2. Irasional, sebab indeks 3 pada basis 2, 3 pada basis 3 tidak habis dibagi 2.
81. $256=2^{8}$; penyebut indeks bentuk sederhana 4. Rasional, sebab seluruh indeks habis dibagi 4.
82. $12=2^{2}\cdot3^{1}$; penyebut indeks bentuk sederhana 3. Irasional, sebab indeks 2 pada basis 2, 1 pada basis 3 tidak habis dibagi 3.
83. Rasional, $1^q=1$ untuk semua $q$ rasional; faktorisasi prima kosong.
84. $1024=2^{10}$; penyebut indeks bentuk sederhana 5. Rasional, sebab seluruh indeks habis dibagi 5.
85. $100=2^{2}\cdot5^{2}$; penyebut indeks bentuk sederhana 3. Irasional, sebab indeks 2 pada basis 2, 2 pada basis 5 tidak habis dibagi 3.

##### F. Persamaan berpangkat integer, semua tanda

86. Basis $5$; selesaikan persamaan linear untuk memperoleh $\{13\}$. Cek kembali basis dan tanda pada persamaan asli.
87. Basis $9\ \text{atau}\ -9$; selesaikan persamaan linear untuk memperoleh $\{5,-13\}$. Cek kembali basis dan tanda pada persamaan asli.
88. Basis $-6$; selesaikan persamaan linear untuk memperoleh $\{-9\}$. Cek kembali basis dan tanda pada persamaan asli.
89. Basis $2\ \text{atau}\ -2$; selesaikan persamaan linear untuk memperoleh $\{\frac{7}{2},\frac{3}{2}\}$. Cek kembali basis dan tanda pada persamaan asli.
90. Basis $0$; selesaikan persamaan linear untuk memperoleh $\{-\frac{4}{3}\}$. Cek kembali basis dan tanda pada persamaan asli.
91. Basis $2\ \text{atau}\ -2$; selesaikan persamaan linear untuk memperoleh $\{-7,-11\}$. Cek kembali basis dan tanda pada persamaan asli.
92. Basis $7$; selesaikan persamaan linear untuk memperoleh $\{-2\}$. Cek kembali basis dan tanda pada persamaan asli.
93. Tidak ada solusi real: pangkat genap (termasuk inversnya bila terdefinisi) tidak negatif.
94. Balik persamaan pada domain $2x-7\ne0$: $(2x-7)^{2}=\frac{1}{25}$. Basis $\frac{1}{5}\ \text{atau}\ -\frac{1}{5}$; selesaikan persamaan linear untuk memperoleh $\{\frac{18}{5},\frac{17}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
95. Balik persamaan pada domain $5x+3\ne0$: $(5x+3)^{3}=\frac{1}{64}$. Basis $\frac{1}{4}$; selesaikan persamaan linear untuk memperoleh $\{-\frac{11}{20}\}$. Cek kembali basis dan tanda pada persamaan asli.
96. Balik persamaan pada domain $2x+5\ne0$: $(2x+5)^{4}=\frac{1}{256}$. Basis $\frac{1}{4}\ \text{atau}\ -\frac{1}{4}$; selesaikan persamaan linear untuk memperoleh $\{-\frac{19}{8},-\frac{21}{8}\}$. Cek kembali basis dan tanda pada persamaan asli.
97. Balik persamaan pada domain $-3x+7\ne0$: $(-3x+7)^{3}=-\frac{1}{125}$. Basis $-\frac{1}{5}$; selesaikan persamaan linear untuk memperoleh $\{\frac{12}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
98. Balik persamaan pada domain $2x-1\ne0$: $(2x-1)^{4}=\frac{1}{625}$. Basis $\frac{1}{5}\ \text{atau}\ -\frac{1}{5}$; selesaikan persamaan linear untuk memperoleh $\{\frac{3}{5},\frac{2}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
99. Tidak ada solusi real: invers pangkat nonnol mustahil nol.
100. Tidak ada solusi real: pangkat genap (termasuk inversnya bila terdefinisi) tidak negatif.
101. Balik persamaan pada domain $5x+1\ne0$: $(5x+1)^{3}=-27$. Basis $-3$; selesaikan persamaan linear untuk memperoleh $\{-\frac{4}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
102. Basis $\frac{1}{4}\ \text{atau}\ -\frac{1}{4}$; selesaikan persamaan linear untuk memperoleh $\{\frac{21}{4},\frac{19}{4}\}$. Cek kembali basis dan tanda pada persamaan asli.
103. Basis $\frac{1}{3}$; selesaikan persamaan linear untuk memperoleh $\{\frac{13}{3}\}$. Cek kembali basis dan tanda pada persamaan asli.
104. Basis $\frac{3}{2}\ \text{atau}\ -\frac{3}{2}$; selesaikan persamaan linear untuk memperoleh $\{\frac{9}{10},\frac{3}{10}\}$. Cek kembali basis dan tanda pada persamaan asli.
105. Basis $-11$; selesaikan persamaan linear untuk memperoleh $\{-9\}$. Cek kembali basis dan tanda pada persamaan asli.
106. Semua $x\in\mathbb R$ kecuali $\frac{8}{3}$, sebab basis harus nonnol.
107. Tidak ada solusi; pangkat nol yang terdefinisi selalu 1.
108. $8^{2}=64$; semua real.
109. $3^{-2}=\frac{1}{9}$; tidak ada solusi.
110. Basis nol untuk pangkat negatif tidak terdefinisi pada setiap x; himpunan solusi kosong.
111. Balik persamaan pada domain $2x-9\ne0$: $(2x-9)^{2}=49$. Basis $7\ \text{atau}\ -7$; selesaikan persamaan linear untuk memperoleh $\{8,1\}$. Cek kembali basis dan tanda pada persamaan asli.
112. $x=6+\sqrt[3]{19}$; pangkat ganjil memberikan satu nilai basis.
113. $2x+1=\pm\sqrt[4]{13}$, sehingga $x=(-1+\sqrt[4]{13})/2$ atau $x=(-1-\sqrt[4]{13})/2$.
114. Domain $x\ne4/3$. $3x-4=\pm\sqrt{1/6}$, sehingga $x=(4\pm\sqrt{1/6})/3$; dua solusi nonnol pada basis.
115. $x=-1-\sqrt[3]{13}$; substitusi memberikan $(-\sqrt[3]{13})^3=-13$.
116. $\lvert x-3\rvert=9$; $x=12$ atau $x=-6$.
117. Akar utama di kiri $|x-1|$, sehingga $x-1=4$ atau $-4$; solusinya $5$ dan $-3$.

#### 12. Evaluasi penguasaan tanpa kunci

Kerjakan secara mandiri dan tulis alasan. Bila indeks berupa pecahan, periksa domain basis sebelum memakai POW. Bila persamaan meminta semua solusi, tuliskan himpunan solusi real (atau kosong).

1. Definisikan akar utama orde $n$ untuk $a>0$. Jelaskan perbedaan keberadaan dan keunikan, dan buktikan keunikan memakai sifat urutan.
2. Jelaskan mengapa $\sqrt[4]{-81}$ dan $\sqrt[3]{-125}$ berbeda keterdefinisiannya dalam real.
3. Buktikan teorema produk dan hasil bagi akar positif dari keunikan. Sebutkan syarat penyebut.
4. Berikan kontra-contoh terhadap $\sqrt{a+b}=\sqrt a+\sqrt b$. Jelaskan secara struktural melalui kuadrat sebuah jumlah.
5. Gunakan POW 1 untuk menurunkan $a^0=1$ serta $a^{-q}=1/a^q$ (basis positif, indeks rasional). Jelaskan mengapa pembagian diperbolehkan.
6. Beri definisi $a^{m/n}$ untuk $m$ integer negatif, nol, atau positif dan $n\ge1$. Buktikan ketidakbergantungan terhadap representasi pecahan.
7. Buktikan POW 1 dengan penyebut bersama, lalu turunkan hukum hasil bagi basis sama.
8. Buktikan POW 2 dan POW 3 dengan menaikkan kandidat ke pangkat integer yang tepat. Nyatakan bagian bukti yang menggunakan keunikan.
9. Untuk $a,b\ne0$, tulis $\frac{216a^{-3}b^5}{64a^2b^{-2}}$ dan $(2^{-3}3^2a^2b^{-1})(2^7 3^{-5}a^{-4}b^3)$ dalam bentuk $2^k3^ma^rb^s$.
10. Hitung $4096^{3/6}$, $1^{-7/12}$ dan $(\sqrt[3]{19})^{9/2}$; gunakan hukum yang tepat.
11. Hitung $(0.001)^{2/3}$, $(0.1296)^{1/4}$, $(121/144)^{3/2}$ dan $(125/27)^{-2/3}$ secara eksak.
12. Sederhanakan $(x^{7/9}y^{-4/5})^{45}$ untuk $x,y>0$ dan $\frac{a^{5/12}}{a^{-7/18}}$ untuk $a>0$.
13. Buktikan bahwa $(\sqrt{17})^7$ dan $(\sqrt{17})^{-7}$ irasional, sedangkan $(\sqrt{17})^{-6}$ rasional tetapi bukan integer.
14. Apakah $108^{1/3}$, $3600^{-1/2}$ dan $625^{3/4}$ rasional? Jelaskan melalui faktor prima.
15. Selesaikan $(x-9)^3=7$, $(x+4)^2=121$, dan $(2x-7)^4=0$.
16. Selesaikan $(3x-2)^{-2}=49$, $(-4x+3)^{-3}=8$, dan $(5x+6)^{-4}=16$. Periksa domain masing-masing.
17. Selesaikan $(x-4)^{-3}=-1/64$, $(2x+3)^{-2}=0$, $(3x+2)^{-4}=-81$, dan $(2x-1)^2=-4$.
18. Selesaikan $(7x-5)^0=1$ serta $(0x+2)^{-3}=1/8$. Jelaskan mengapa koefisien nol tidak boleh dibagi.
19. Tunjukkan kontra-contoh untuk memperluas POW 2 pada basis negatif. Jelaskan secara terpisah makna $\sqrt[5]{-32}$, dan mengapa $\sqrt[4]{x^4}=\lvert x\rvert$.
20. Jelaskan mengapa eksponen $\sqrt5$ belum tercakup dalam definisi pangkat rasional, dan mengapa sifat field saja tidak membedakan seluruh real dari rasional. Bedakan asumsi keberadaan akar dari konsekuensi yang telah dibuktikan.

**Gerbang penguasaan:** target 17/20, dengan 1, 3, 5–8, 13, 16–20 benar secara alasan. Jika kesulitan pada POW 2, mulailah dari dua kandidat positif dan pangkat integer yang sama; jangan memakai hukum yang belum dibuktikan. Jika solusi negatif hilang, ulangi tabel di §8 dan substitusi tiap kandidat. Jika irasionalitas tidak dibuktikan, ulangi alasan dari faktor prima, bukan pendekatan desimal.

**Audit R1 3 §3 (hlm. 70–74).** Seluruh materi dan seluruh keluarga latihan telah dicakup bersama Bab 2.3 A–B: pangkat integer positif, operasi dan bentuk faktor $2^k3^ma^rb^s$; asumsi keberadaan akar positif, keunikan, teorema produk; POW 1–3, $a^0$, invers indeks negatif dan definisi $m/n$; akar dan pangkat pecahan bertingkat, basis integer, desimal dan rasio; klasifikasi pangkat akar genap/ganjil, termasuk kebalikan; persamaan pangkat integer positif/negatif (genap, ganjil, tanda, ruas kanan nonsempurna, pemeriksaan domain); eksponen irasional serta peran kelengkapan real dengan batas pembuktian eksplisit. Bukti konstruksi POW merupakan pengembangan dari asumsi Lang. R1 3 §2 tetap terbuka untuk pembahasan radikal dan rasionalisasi yang lebih lengkap. Berikutnya: Bab 3.1 tentang struktur polinomial, derajat, dan operasi.

### Bab 3.1 A — Polinomial: mengenali struktur, mengelompokkan, menambah dan mengurangi

> **Tujuan:** sesudah bab ini kamu dapat membaca sebuah ekspresi aljabar sebagai kumpulan kontribusi yang teratur, menentukan apakah ekspresi itu polinomial, menentukan derajatnya, membedakan klasifikasi persamaan dari solusi, serta menulis ulang ekspresi tanpa kehilangan tanda atau syarat domain. Jangan buru-buru menghafal nama; kita menurunkannya dari aturan yang sudah kamu kuasai.

**Prasyarat:** [bahasa aljabar](books/basic-math/ch01-01-language.md), [hukum operasi](books/basic-math/ch01-02-operation-laws.md), [pangkat positif dan nol](books/basic-math/ch02-03-exponents.md), [pangkat integer](books/basic-math/ch02-03b-integer-powers.md), dan [pangkat rasional](books/basic-math/ch02-03d-rational-powers.md). Variabel tanpa nilai tertentu bukan berarti tidak punya makna; kita akan memperlakukan huruf sebagai tempat bagi bilangan real, kecuali dinyatakan lain.

**Sumber akademik:** R2, Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §4.4 hlm. 214–221 dan §4.5 hlm. 221–227 (hingga heading §4.6). Seluruh teks dan jenis latihan/review diperiksa, dengan halaman 219–220, 223, 226–227 diperiksa visual. Definisi dan urutan keterampilan diadaptasi dengan penjelasan, contoh, pembuktian, serta soal orisinal. Lihat [register sumber](REFERENCES.md). Perbedaan antara klasifikasi persamaan sebagaimana tertulis dan klasifikasi setelah normalisasi dijelaskan secara sengaja.

#### 1. Dari saldo menuju ekspresi

Bayangkan suatu bengkel memiliki pesanan yang belum ditentukan. Harga satu pelat adalah $p$ satuan uang dan harga satu baut adalah $b$. Jika kita memesan empat pelat dan sembilan baut, ekspresi biaya adalah $4p+9b$. Bila kemudian ada biaya tetap 13 satuan uang, hasilnya $4p+9b+13$.

Kita tidak tahu harga saat ini, tetapi kita tahu persis hubungan biaya terhadap harga. Itulah alasan mempelajari ekspresi sebelum mempelajari penyelesaian persamaan. Ekspresi menyatakan cara menghitung; persamaan menyatakan sebuah hubungan kesetaraan yang ingin kita periksa.

Apabila pesanan kedua berisi dua pelat dan tiga baut, total biaya (tanpa biaya tetap) menjadi $(4p+9b)+(2p+3b)$. Ada enam pelat dan dua belas baut. Kita tidak dapat menggantinya dengan delapan belas pelat. Angka 18 adalah jumlah benda, bukan jumlah harga. Untuk biaya kita perlu memperhitungkan jenis kontribusi yang berbeda.

Sekarang anggap suatu panel persegi panjang mempunyai lebar $x$ dan tinggi $y$. Luas satu panel adalah $xy$, sedangkan luas suatu panel persegi dengan sisi $x$ adalah $x^2$. Lima kali luas persegi ditambah dua kali luas persegi panjang adalah $5x^2+2xy$. Keduanya mungkin secara kebetulan memiliki luas sama untuk nilai tertentu, misalnya $x=y$, tetapi rumusnya berbeda bila kita tidak menetapkan hubungan khusus.

**Epistemologi:** biaya dan luas adalah model, bukan hukum aljabar universal tentang benda fisik. Identitas $4p+2p=6p$ berlaku untuk semua nilai real, bahkan ketika $p$ negatif dan tidak cocok sebagai harga barang. Pembuktian identitas berasal dari distribusi. Model menentukan pilihan nilai yang masuk akal. Jangan menggunakan asumsi bahwa semua variabel adalah ukuran positif apabila soal tidak memintanya.

Tujuan tulisan berikutnya adalah mempertahankan perbedaan antara nilai sesaat dan hubungan yang berlaku untuk setiap pilihan nilai. Begitu perbedaan ini jelas, klasifikasi tidak lagi sekadar memberi nama berdasarkan bentuk huruf.

Kredit konteks pedagogis: R2 §4.5.2–4.5.5 hlm. 221–222 menggunakan besaran sejenis; contoh bengkel dan panel adalah model orisinal.

#### 2. Definisi polinomial dan kartu istilah

##### Apa yang dimaksud dengan satu suku?

Dalam suatu jumlah yang telah dibuka, setiap komponen bertanda yang dijumlahkan disebut **suku** (*term*). Misalnya $-8u^3+4uv-12$ memiliki tiga suku, yaitu $-8u^3$, $4uv$, dan $-12$. Tanda minus merupakan bagian dari suku. Sebaliknya, dalam $6(u+v)$, yang tampak pada tingkat luar ialah satu hasil kali: faktor $6$ dan faktor $(u+v)$. Setelah distribusi, kita membaca dua suku.

Pada $-8u^3$, $-8$ adalah **koefisien numerik** dan $u^3$ adalah bagian variabel. Pada $4uv$, koefisien numerik adalah $4$. Pada suku $-12$, koefisien numeriknya adalah seluruh bilangan $-12$, dan bagian variabelnya dapat dianggap $1$ (hasil kali kosong). Pada $-v$ koefisiennya $-1$; pada $v$ koefisiennya $1$.

Definisi formal yang kita perlukan:

- **Monomial** tak nol dalam peubah $x_1,\ldots,x_m$ adalah sebuah hasil kali bilangan real tak nol $c$ dengan pangkat integer tak negatif dari setiap peubah. Contoh $-2x^3y^2$, $\frac37 z$, dan $\sqrt2$.
- **Polinomial** (*polynomial*) adalah jumlah berhingga monomial, beserta polinomial nol (jumlah kosong). Koefisien boleh berupa bilangan real apa saja. Nol dan satu merupakan polinomial. Istilah "berhingga" penting; kita tidak sedang mempelajari deret tak hingga.
- Sebuah **suku konstan** mempunyai bagian variabel $1$. Dengan demikian $6$ adalah monomial berderajat nol; $0$ tidak dihitung sebagai monomial tak nol dalam klasifikasi kita.
- **Bentuk terurut/tereduksi** dalam satu peubah adalah jumlah yang sudah menggabungkan bagian variabel identik, menghapus suku berkoefisien nol, dan menulis pangkat dalam urutan menurun. Dalam beberapa peubah, gunakan urutan yang dinyatakan, misalnya derajat total menurun lalu urutan alfabet peubah untuk memecahkan seri. Urutan tidak mengubah polinomial.

Dalam satu peubah, bentuk tersebut bisa dinyatakan:

```math
P(x)=c_nx^n+c_{n-1}x^{n-1}+\cdots+c_1x+c_0,\qquad n\ge 0,\quad c_n\ne0.
```

Di sini $c_0,\ldots,c_n$ adalah bilangan real, bukan fungsi dari $x$. Masing-masing dapat bernilai nol kecuali koefisien terakhir $c_n$ yang menyatakan pangkat terbesar yang masih ada. Penulisan formal $x^0$ pada suku konstan berarti monomial konstan $1$ di semua $x$, termasuk nol. Kita tidak sedang menetapkan nilai ekspresi numerik umum $0^0$. Jika sumber soal secara eksplisit menyatakan $x^0$ dengan syarat $x\ne0$ (seperti pada aturan pangkat sebelumnya), syarat itu tetap berlaku ketika menyederhanakan ekspresi tersebut. Perbedaan ini menjaga definisi formal polinomial dan domain fungsi asal.

##### Istilah dan asal kata

| Istilah | Asal leksikal dan fungsi | Contoh serta batas |
|---|---|---|
| Polynomial | Unsur Yunani *poly-* (banyak) dengan akhir yang mengikuti binomial; H10 dan H24. | $3x^2-6$ tetap polinomial meski hanya dua suku. |
| Monomial | *mono-* berarti satu; H10, H19. | $6r^2t$ satu suku walaupun dua peubah. |
| Binomial | Latin *bi-* dan *nomen* (nama); melalui *binomium*, H24. | $x^5-2$ dua suku, bukan derajat dua. |
| Trinomial | *tri-* (tiga) dan akhiran -nomial yang mengikuti binomial; H24. | $x^9+2x+3$ tiga suku, bukan derajat tiga. |
| Degree (derajat) | Riwayat kata berkaitan dengan tingkatan atau langkah, H10. | Derajat $x^4y^2$ adalah 6 jika kedua peubah diperhitungkan. |
| Linear | Berasal dari kata tentang garis, H10. | $2x-4$ derajat 1; dalam linear algebra kelak kita akan membedakan polinomial linear dengan peta yang mempertahankan penjumlahan. |
| Quadratic | Berkaitan dengan persegi/kuadrat, H18. | $2x^2-7$ derajat 2, dan $xy$ juga memiliki derajat total 2. |
| Cubic | Berkaitan dengan cube, melalui Latin *cubus* dari Yunani *kybos*, H24. | $x^3+8$ derajat 3. |
| Coefficient | Asal dalam gagasan berkontribusi bersama, H21. | Koefisien $-5$ pada $-5x^2$; bukan $x^2$. |
| Like terms | Secara harfiah suku sejenis: bagian variabel identik; R2 §4.5. | $x^2y$ dan $yx^2$ sejenis, tetapi $xy^2$ tidak. |

Arti historis membantu mengingat; arti formal di ataslah yang menentukan status suatu objek. Misalnya, istilah binomial tidak berbicara tentang dua huruf. $12x^{11}-4$ hanya mempunyai satu variabel namun merupakan binomial. $abc$ memiliki tiga variabel tetapi hanya satu suku.

**Dasar pengetahuan:** definisi merupakan pilihan matematika yang membuat hukum berikut sistematis. Istilah tidak membuktikan hukum; hukum diperoleh dari operasi real yang telah dibahas. Kredit: R2 §4.4.2–4.4.3 hlm. 214–217; [H10, H18, H19, H21, H24](REFERENCES.md).

#### 3. Mengenali polinomial tanpa terjebak tampilan

Periksa apakah bagian variabel merupakan hasil kali pangkat integer tak negatif. Selanjutnya periksa apakah ada jumlah sejumlah berhingga suku. Bilangan tetap yang kompleks bentuk tulisannya boleh menjadi koefisien asal merupakan real yang terdefinisi. Misalnya $\frac{7}{11}x^4$ dan $\sqrt5\,x$ adalah polinomial real. Larangan pembagian oleh variabel tidak sama dengan larangan pecahan.

| Ekspresi | Klasifikasi dan alasan |
|---|---|
| $-\frac{11}{4}x^5y^2$ | Ya: koefisien rasional, pangkat 5 dan 2. |
| $8-3r^2+4r$ | Ya: tiga monomial. |
| $7x^{-2}+3x$ | Tidak sebagai bentuk polinomial: pangkat negatif. Domain $x\ne0$. |
| $\frac{2}{t+8}$ | Tidak: pembagi bergantung pada $t$; $t\ne-8$. |
| $9\sqrt{q}$ | Tidak sebagai polinomial dalam $q$: pangkat $1/2$, $q\ge0$. |
| $\frac{\sqrt{13}}{5}$ | Ya: konstanta real, derajat nol. |
| $(2x-3)+6x$ | Ya: jumlah dapat dibuka dan digabungkan. |
| $\frac{x^2+9x}{x}$ | Ekspresi asal rasional dengan $x\ne0$; pada domain itu sama dengan $x+9$. |
| $s^{2}+s^{-1}-s^{-1}$ | Asal bukan bentuk polinomial dan $s\ne0$; bernilai $s^2$ pada domain asal. |
| $3^x$ | Bukan polinomial dalam $x$: variabel berada sebagai eksponen. |

Jangan membuang domain apabila penyederhanaan menghilangkan penyebut. Kita dapat menulis $\frac{x^2+9x}{x}=x+9$ jika $x\ne0$. Di titik nol ekspresi kiri tidak terdefinisi, sedangkan polinomial kanan terdefinisi. Polinomial kanan merupakan perluasan dari ekspresi tersebut, bukan fungsi yang secara otomatis mempunyai domain asal yang sama.

**Contoh dan noncontoh terbalik:** setiap polinomial merupakan ekspresi aljabar, tetapi tidak semua ekspresi aljabar merupakan polinomial. Pernyataan pertama mengikuti definisi, bukan dari menguji ribuan ekspresi. Untuk menolak pernyataan sebaliknya, cukup $1/x$: pembagian oleh peubah menghasilkan ekspresi aljabar dengan pembatasan domain yang tidak memenuhi bentuk polinomial.

Bahkan jika pembagi dapat dibuktikan tidak nol untuk semua real, misalnya $x^2+1$, pembagian oleh pembagi itu tidak otomatis polinomial. Contoh $1/(x^2+1)$: untuk membuktikan secara lengkap bahwa ini tidak bisa sama dengan polinomial, nanti kita gunakan teorema derajat hasil kali pada Bab 3.1 B. Untuk bab ini kita hanya perlu mengenali bahwa tulisan itu rasional dan tidak berbentuk jumlah monomial.

**Pilih peubah secara eksplisit.** Ekspresi $ax^2+2x+6$ dapat diperlakukan sebagai polinomial dalam $x$ dengan parameter $a$ tetap. Jika $a=0$, derajatnya 1; jika $a\ne0$, derajatnya 2. Apabila $a$ dan $x$ keduanya merupakan peubah bebas, derajat totalnya 3. Dengan $k$ tetap, $t^k$ baru merupakan monomial langsung dalam $t$ bila $k$ integer tak negatif. Tidak perlu mengganti simbol huruf dengan angka untuk memahami syarat ini.

Kredit: R2 §4.4.2 dan latihan konseptual hlm. 220; analisis domain dan parameter merupakan pengembangan orisinal dari hukum pangkat Bab 2.3.

#### 4. Dua sumbu klasifikasi: jumlah suku dan derajat

##### Hitung jumlah suku yang berbeda setelah penggabungan

Polinomial tak nol dengan satu, dua, tiga suku disebut monomial, binomial, trinomial. Empat suku atau lebih tetap disebut polinomial (tidak perlu memberi nama khusus). Polinomial nol memiliki nol suku tak nol. Periksa $3x^2-2x^2+5x^2$: setelah digabung, koefisien 6, satu suku. Menghitung tiga simbol pangkat sebagai tiga suku final akan salah. Sebaliknya $x^2+x+2$ tidak dapat digabung menjadi satu suku karena bagian variabel berbeda.

##### Menentukan derajat setiap suku

Untuk $cx^r$ dengan $c\ne0$, derajat dalam $x$ adalah $r$. Koefisien tidak memengaruhi derajat. Misalnya $9^5x^2$ tetap berderajat 2 walaupun 9 juga memiliki eksponen 5. Untuk $-12x^2y^6z$, tuliskan eksponen implisit $z^1$; derajat totalnya $2+6+1=9$, sementara derajat masing-masing peubah berturut-turut 2, 6, dan 1. Jika suatu peubah tidak muncul, eksponen formal adalah nol.

Kita mendefinisikan derajat total monomial $cx_1^{e_1}\cdots x_m^{e_m}$ sebagai:

```math
\deg(cx_1^{e_1}\cdots x_m^{e_m})=e_1+\cdots+e_m\quad(c\ne0).
```

Mengapa jumlah eksponen? Karena kita menghitung seluruh banyaknya faktor variabel dalam perkalian: $x^2y^6z=(x\cdot x)(y\cdots y)z$. Pemilihan definisi ini nanti memberikan sifat derajat produk dan membantu menerangkan perilaku penskalaan secara seragam. Derajat terhadap $x$ sendiri hanya menghitung faktor $x$. Derajat bukan banyak suku, bukan nilai ekspresi dan bukan jumlah koefisien.

**Contoh penskalaan:** $M(x,y)=5x^2y^3$. Jika $x$ dan $y$ masing-masing dikalikan $t$, maka

```math
M(tx,ty)=5(tx)^2(ty)^3=5t^{2+3}x^2y^3=t^5M(x,y).
```

Ini sebuah identitas dari hukum pangkat. Karena derajat total adalah 5, penskalaan seragam memberi faktor $t^5$. Ketika peubah berupa dimensi geometris, satuan dan makna fisik bergantung pada model; penalaran aljabar sendiri tidak menganggap semua peubah sejenis.

##### Menentukan derajat polinomial

Derajat total polinomial tak nol merupakan derajat terbesar di antara suku tak nol setelah penggabungan. Untuk polinomial satu peubah $P(x)$ terurut, derajatnya $n$ dari bentuk di §2. Suku dengan derajat $n$ disebut suku utama, dan $c_n$ koefisien utama. Jika beberapa peubah memiliki derajat total sama, sebut semua suku dengan derajat total terbesar; “suku utama” tunggal bergantung pada urutan monomial yang dipilih, bukan sekadar derajat. Kita tidak memerlukan pemilihan urutan formal untuk bab ini.

| Bentuk tereduksi | Jumlah suku, jenis | Derajat |
|---|---|---|
| $-8$ | 1, monomial konstan | 0 |
| $4z$ | 1, monomial linear | 1 |
| $-5+3x^4$ | 2, binomial | 4 |
| $x^2+7x-3$ | 3, trinomial kuadratik | 2 |
| $-r^7+3r^3+4r+8$ | 4, polinomial | 7 |
| $2xy^4-3x^2y^3$ | 2, binomial | 5, masing-masing suku derajat 5 |
| $4xy^2+9z^8-5z$ | 3, trinomial | 8 |

Istilah linear (1), kuadratik (2), kubik (3) merujuk pada derajat, sedangkan derajat 4 atau lebih dapat disebut dengan bilangan derajatnya. Polinomial konstan tak nol memiliki derajat 0. Pada buku ini polinomial nol **tidak mempunyai derajat**; dalam teori lain ditemukan konvensi $-\infty$ untuk membantu rumus. Jangan menyamakan nol dengan konstanta tak nol ketika mengambil maksimum. Suatu ekspresi yang tampak berderajat 12 dapat menjadi nol setelah koefisiennya dibatalkan.

Contoh $8q^{12}+5q^3-8q^{12}+2$: dua suku terbesar lenyap, sehingga $5q^3+2$ adalah binomial kubik, derajat 3, koefisien utama 5. Atau $4x^4-4x^4=0$; maksimum atas koleksi suku tak nol kosong tidak tersedia.

Kredit: R2 §4.4.3 hlm. 215–217, latihan hlm. 218–220. Derajat per peubah dan alasan skala adalah pengembangan orisinal.

#### 5. Persamaan polinomial: dua cara melaporkan derajat

Ekspresi tidak berkata benar atau salah. Persamaan menyatakan bahwa dua ekspresi memiliki nilai sama. Persamaan $x^3-5x=8$ adalah persamaan dengan ruas polinomial; tujuan klasifikasi adalah mengenali struktur, bukan menyelesaikannya.

R2 §4.4.4 hlm. 217 mendefinisikan derajat persamaan berdasarkan derajat tertinggi aras kedua ruas sebagaimana dinyatakan. Ini berguna sebagai pengamatan awal. Namun karena kita dapat mengubah ruas dengan operasi setara, **derajat bentuk tertulis** dan **derajat bentuk nol tereduksi** harus dibedakan. Kita akan melaporkan keduanya ketika berbeda. Bentuk baku untuk analisis ialah:

```math
L=R\quad\Longleftrightarrow\quad L-R=0.
```

Buktinya sederhana: tambah invers aditif $-R$ pada kedua ruas. Jika $L=R$, diperoleh $L+(-R)=R+(-R)=0$. Sebaliknya, jika $L-R=0$, tambah $R$ pada kedua ruas dan gunakan asosiativitas/identitas, sehingga $L=R$. Ini kesetaraan logis pada domain kedua ruas; kita tidak membagi dengan ekspresi yang mungkin nol.

| Persamaan | Derajat tertulis | Bentuk nol tereduksi dan derajat efektif |
|---|---:|---|
| $4x-13=7$ | 1 | $4x-20=0$, linear |
| $y=2x^2-11$ | 2 | $-2x^2+y+11=0$, kuadratik total |
| $7u^3+3u=4u^2-1$ | 3 | $7u^3-4u^2+3u+1=0$, kubik |
| $2r^5+2r=3r^2-6$ | 5 | $2r^5-3r^2+2r+6=0$, derajat 5 |
| $6xy+3x-4=6xy+y$ | 2 | $3x-y-4=0$, linear |
| $9a^6+a=9a^6+a$ | 6 | $0=0$, identitas, tanpa derajat efektif |
| $x^2+8=x^2+5$ | 2 | $3=0$, kontradiksi; polinomial selisih derajat 0 |
| $u^2v^3=10$ | 5 | $u^2v^3-10=0$, derajat total 5 |

Mengapa derajat efektif bermanfaat? Jika kedua ruas memiliki struktur derajat tinggi yang sama, kita boleh menghilangkannya dengan pengurangan. Mengklasifikasikan bentuk tertulis tidak salah menurut definisi R2; tetapi bila kamu hendak memilih metode untuk menyelesaikan persamaan, gunakan bentuk nol yang telah digabung.

Derajat tidak menentukan solusi atau gambar grafik secara lengkap. $y=x^2$ dan $y=-x^2+7$ memiliki derajat sama tetapi bentuk/bukaan/lokasi berbeda. Bahkan $x^2+y^2=1$ dan $xy=1$ memiliki derajat total 2 tetapi himpunan solusi bidang yang berbeda. Jadi jangan menafsirkan petunjuk R2 tentang jenis grafik sebagai jaminan satu bentuk grafik untuk semua polinomial yang sama derajat. Geometri dan grafik kita pelajari sistematis di Bab 4 dan geometri sekolah.

Lebih hati-hati lagi, persamaan $(x-4)^2=0$ dan $x-4=0$ ekuivalen sebagai kondisi nol pada real, tetapi derajat bentuk nol masing-masing 2 dan 1. Derajat merupakan sifat polinomial atau representasi persamaan, tidak ditentukan oleh himpunan solusi saja.

Kredit: R2 §4.4.4–4.4.8 hlm. 217–220. Pembeda bentuk tertulis vs setelah pengurangan, identitas dan kontradiksi, serta batas grafik adalah elaborasi orisinal.

#### 6. Suku sejenis: alasan matematis untuk menggabungkan

Kalau $cM$ dan $dM$ mempunyai bagian variabel identik $M$, distribusi mengatakan:

```math
cM+dM=(c+d)M,\qquad cM-dM=(c-d)M .
```

Ini bukan tebakan. Sifat distributif perkalian terhadap penjumlahan sudah dikenalkan sebagai hukum operasi real. Untuk pengurangan, tulis $-dM=(-d)M$, sehingga $cM+(-d)M=(c-d)M$. Perhatikan bahwa yang dijumlahkan adalah koefisien. Pangkat tetap.

**Contoh perlahan.** Sederhanakan $7x^3-4y^2+2x^3+3y^2-x^3-6$.

- Tandai kelompok $x^3$: $7$, $2$, dan $-1$.
- Tandai kelompok $y^2$: $-4$, $3$.
- Suku konstan $-6$ tetap berdiri sendiri.
- Gunakan komutativitas dan asosiativitas untuk memindahkan dan mengelompokkan, tanpa kehilangan tanda:
  
```math
\begin{aligned}
&7x^3+2x^3-x^3-4y^2+3y^2-6\\
&=(7+2-1)x^3+(-4+3)y^2-6\\
&=8x^3-y^2-6.
\end{aligned}
```

Pangkat $x^3$ tidak berubah karena penjumlahan banyaknya $x^3$ berbeda dari mengalikan $x^3$. Jika kita mengalikan $x^3x^3$, barulah pangkat menjadi 6. Bedakan penjumlahan dan perkalian. $x^2+x^3$ bukan $x^5$: pada $x=2$, kiri 4+8=12 dan kanan 32. Satu kontracontoh cukup menolak identitas universal.

**Peubah beberapa:** $6x^2y+7yx^2-4xy^2$ menjadi $13x^2y-4xy^2$. Dua suku pertama sejenis karena $yx^2=x^2y$ (komutativitas). Suku terakhir bukan sejenis: eksponen $x$ dan $y$ dipertukarkan. Kesamaan derajat total 3 tidak menjamin kesamaan bagian variabel.

**Peubah dan kapitalisasi:** $2A+5a$ tidak otomatis $7a$. Huruf $A$ dan $a$ adalah peubah berbeda, kecuali suatu soal menetapkan hubungan $A=a$. Penulisan $6xy3$ dapat berarti $6\cdot x\cdot y\cdot3=18xy$ jika angka 3 ditulis sejajar, bukan eksponen; pakai $6xy^3$ untuk pangkat agar tidak rancu. Kita menormalisasi hasil kali konstanta, faktor huruf, dan eksponen berulang sebelum menggabungkan suku.

**Eksponen nol eksplisit:** dengan $z\ne0$, $5x^2z^0-3x^2+9z$ menjadi $2x^2+9z$, tetap pada syarat $z\ne0$. Dengan $w\ne0$, $w^0-8w^0+7w^0=0$ pada syarat tersebut, sekalipun ekspresi hasil tertulis nol. Hilangnya sebuah huruf dalam hasil tidak menghapus pembatasan nilai asal.

##### Representasi tabel koefisien

Sederhanakan $3a^2b-4b+5ab^2-7a^2b+9b+5-2ab^2$.

| Bagian variabel (pangkat a,b) | Koefisien sebelum gabung | Jumlah |
|---|---|---:|
| $a^2b$ (2,1) | 3, -7 | -4 |
| $ab^2$ (1,2) | 5, -2 | 3 |
| $b$ (0,1) | -4, 9 | 5 |
| $1$ (0,0) | 5 | 5 |

Hasil $-4a^2b+3ab^2+5b+5$. Ini menunjukkan bahwa suku sejenis didefinisikan oleh seluruh daftar eksponen, bukan oleh derajat total. Tabel juga membedakan tempat yang kosong (koefisien nol implisit) dari koefisien tak nol yang perlu disimpan.

**Teorema penjumlahan derajat:** jika $P,Q$ polinomial dan $P+Q$ tidak nol, derajatnya tidak melebihi maksimum derajat $P,Q$ (abaikan salah satu jika nol). Bukti: penggabungan tidak menciptakan bagian variabel baru; setiap bagian variabel berasal dari $P$ atau $Q$. Koefisien yang menjadi nol dihapus. Maka derajat tertinggi tidak mungkin melebihi derajat terbesar asal. Jika derajat $P\ne\deg Q$ dan keduanya tak nol, suku berderajat lebih tinggi milik satu sisi tidak dapat dibatalkan oleh sisi lain; derajat jumlah sama dengan maksimum. Jika derajat sama, hasil mungkin turun atau tetap. Untuk selisih ganti $Q$ dengan $-Q$.

Kredit: R2 §4.5.2–4.5.7 hlm. 221–222 dan hlm. 224–225; tabel dan teorema merupakan pengembangan dari hukum distribusi.

#### 7. Membuka kurung dengan distribusi dan tanda

Tidak semua suku sejenis terlihat dalam tulisan asal. Tentukan dulu tindakan terhadap kelompok. Tanda tambah di depan kurung bermakna perkalian dengan $1$ atau penjumlahan langsung kelompok; tanda minus di depan kurung adalah perkalian dengan $-1$. 

```math
\begin{aligned}
+(a+b)&=1(a+b)=a+b,\\
-(a+b)&=(-1)(a+b)=-a-b,\\
-(a-b)&=-a+b.
\end{aligned}
```

Baris terakhir sering membingungkan. Yang negatif bukan hanya $a$; faktor $-1$ juga dikalikan $-b$. Karena hasil kali dua bilangan negatif menghasilkan positif, hasilnya $-a+b$. Bukan $-a-b$. Jika faktor adalah $-6$, setiap suku di dalam dikalikan $-6$; tidak cukup mendistribusikan ke suku pertama.

**Contoh 1:** $5(2x-3)+4-x$.

```math
\begin{aligned}
5(2x-3)+4-x &=10x-15+4-x\\
&=(10-1)x+(-15+4)\\
&=9x-11.
\end{aligned}
```

**Contoh 2:** $(7x^2-3x+8)-(5x^2+4x-6)$.

```math
\begin{aligned}
&7x^2-3x+8-5x^2-4x+6\\
&=(7-5)x^2+(-3-4)x+(8+6)\\
&=2x^2-7x+14.
\end{aligned}
```

Pada langkah pertama seluruh suku ruas kedua berubah tanda. Cara kedua adalah menuliskan kedua polinomial dalam kolom, kemudian kurangi koefisien setiap pangkat: koefisien $x^2$: $7-5=2$; $x$: $-3-4=-7$; konstanta: $8-(-6)=14$. Keduanya memberikan hasil identik karena hukum distribusi.

**Contoh 3: kelompok bersarang.** Sederhanakan $4[2u-3(1-2u)]+5$.

```math
\begin{aligned}
4[2u-3(1-2u)]+5
&=4[2u-3+6u]+5\\
&=4[8u-3]+5\\
&=32u-12+5\\
&=32u-7.
\end{aligned}
```

Kerjakan kelompok terdalam lebih dulu; sederhanakan isinya sebelum mendistribusikan faktor luar. Tidak wajib memakai urutan ini bila kamu membuktikan langkah setara, tetapi ini prosedur yang kecil kemungkinan salah.

**Contoh 4: faktor monomial.** Sederhanakan $3xy(2x-y+4)-4x^2y+xy^2$.

```math
\begin{aligned}
&6x^2y-3xy^2+12xy-4x^2y+xy^2\\
&=(6-4)x^2y+(-3+1)xy^2+12xy\\
&=2x^2y-2xy^2+12xy.
\end{aligned}
```

Distribusi diterapkan dulu, kemudian hukum produk pangkat untuk setiap huruf, kemudian penggabungan. Perkalian umum dua polinomial kita bahas di Bab 3.1 B; contoh ini hanya memakai perkalian satu monomial dengan kelompok dan review hukum pangkat sebelumnya.

**Contoh 5: beberapa kurung identik.** $4(3r-2s+1)-7(3r-2s+1)$. Satu jalan dengan membuka dua kurung. Jalan lebih pendek: anggap $M=3r-2s+1$, sehingga $4M-7M=-3M=-9r+6s-3$. Keduanya benar. Jadi tidak setiap pemecahan memerlukan ekspansi secara langsung. R2 mengajarkan membuka kurung untuk memperoleh bentuk tereduksi; bentuk faktorisasi sementara dapat membantu melihat struktur.

**Uji terhadap kesalahan:** jika seseorang menulis $-(x^2-3)=-x^2-3$, substitusi $x=0$ menghasilkan $3=-3$, salah. Uji satu atau beberapa nilai bisa menemukan ketidaksamaan, tetapi tidak membuktikan identitas. Identitas yang benar dibuktikan oleh distribusi, bukan karena dua hasil kebetulan sama untuk nilai yang kita coba.

Kredit: R2 §4.5.8–4.5.12 hlm. 222–227, termasuk variasi faktor $1$, faktor numerik negatif, monomial multipeubah, kurung ganda, urutan menurun dan review.

#### 8. Strategi, bukti singkat, dan pemeriksaan

##### Prosedur dari membaca sampai jawaban

1. Tentukan peubah yang dianggap bebas; catat domain dari pembagian, pangkat negatif atau pangkat nol eksplisit. Jangan mengubah domain di tengah proses.
2. Tandai operasi tingkat luar. Apakah ini jumlah, hasil kali, persamaan, atau bentuk lain? Pada persamaan tandai masing-masing ruas.
3. Buka kelompok yang menghalangi penggabungan menggunakan distribusi; tangani tanda minus sebagai faktor $-1$. Terapkan hukum pangkat hanya pada hasil kali faktor dengan basis yang sama.
4. Ubah setiap suku menjadi koefisien bertanda kali bagian variabel yang terurut. Jika $A$ dan $a$ berbeda, jangan menyatukannya.
5. Kumpulkan koefisien berdasarkan bagian variabel identik. Hitung jumlah tepat, hapus kelompok yang koefisiennya nol.
6. Tuliskan hasil dengan urutan menurun menurut pangkat atau total derajat. Jika ada seri, pilih urutan konsisten. Laporkan jumlah suku, derajat dan koefisien hanya setelah bentuk direduksi.
7. Bila berupa persamaan, buat selisih ruas (jika perlu) untuk menemukan derajat bentuk efektif; jangan menyelesaikan dengan membagi variabel tanpa syarat.
8. Periksa kewajaran: jumlah derajat, tanda, domain; substitusi sederhana sebagai pemeriksaan, bukan bukti.

Misalnya $2x^3(x+2)-x^2(2x^2+3x)+5x^3-7$. Pada tingkat pertama ada empat kontribusi. Buka hasil kali:

```math
2x^4+4x^3-2x^4-3x^3+5x^3-7
=6x^3-7.
```

Suku $x^4$ hilang. Pada $x=1$, asal $6-5+5-7=-1$ dan hasil $6-7=-1$. Pemeriksaan ini bagus, namun kita mengetahui kesetaraan untuk setiap real karena setiap langkah merupakan hukum operasi.

##### Apa yang sedang dibuktikan, dan apa yang tidak

Kita telah menurunkan aturan penggabungan dan distribusi dari hukum dasar; kita belum membuktikan seluruh teori keunikan polinomial sebagai fungsi. Secara formal kita mengenali polinomial melalui daftar koefisien berhingga, sehingga bentuk tereduksi unik menurut daftar tersebut. Untuk mengidentifikasi dua polinomial dari kesamaan nilai pada semua real, bukti membutuhkan sifat tambahan (kelak teorema tentang banyak akar). Kita tidak boleh berargumen bahwa dua polinomial sama hanya karena pada tiga masukan hasilnya sama.

Sebagai contoh, $P(x)=0$ dan $Q(x)=x^3-x$ sama-sama nol saat $x=-1,0,1$, tetapi pada $x=2$, $Q(2)=6$. Menebak identitas dari beberapa titik adalah dugaan empiris. Bukti simbolik menguji seluruh domain. Untuk sekarang, apabila dua hasil reduksi memiliki daftar koefisien yang sama, keduanya mewakili polinomial formal yang sama.

##### Kesalahan yang perlu kamu waspadai

| Jika jawabanmu berbentuk | Periksa kembali |
|---|---|
| $3x^2+4x^3=7x^5$ | Pangkat tidak dijumlahkan dalam operasi tambah. |
| $-(4x-7)=-4x-7$ | Distribusi $-1$ pada suku negatif. |
| $x^6-x^6=0$ derajat 6 | Derajat ditentukan setelah pembatalan. |
| $3a^2b$ disebut trinomial | Jumlah faktor atau peubah bukan jumlah suku. |
| $6x^2y$ dan $-3xy^2$ digabung | Sama derajat total tidak berarti eksponen per variabel sama. |
| $\frac{x^2}{x}=x$ tanpa syarat | Pembagi nol tidak tiba-tiba menjadi sah. |
| $x^2+y=x^2+4$ disebut efektif kuadratik | Kurangkan kedua ruas lalu klasifikasikan. |
| Polinomial nol disebut derajat 0 | Tidak ada suku tak nol; konvensi berbeda dari konstanta tak nol. |

Bab ini tidak meminta kecepatan mental. Kerjakan dengan tabel jika itu membantu. Rasa percaya diri muncul ketika kamu bisa memahami alasan tanda dan perubahan eksponen, bukan hanya meniru bentuk jawaban.

Kredit: R2 §§4.4–4.5, hlm. 214–227. Prosedur serta batas keunikan dan uji substitusi adalah pengembangan orisinal.

#### 9. Latihan bertingkat
Kerjakan tanpa melihat pembahasan. Pada A–D, tulis langkah koefisien atau distribusi; hasil akhir saja bukan latihan bukti. Pada persamaan, sebutkan derajat tertulis dan efektif. Anggap semua peubah real, dengan domain pembatasan eksplisit sebagaimana dinyatakan.

##### A. Mengenali bentuk, koefisien, jumlah suku dan derajat

1. Klasifikasikan $-13x$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
2. Klasifikasikan $17$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
3. Klasifikasikan $-9a^{5}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
4. Klasifikasikan $x^{9}-13$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
5. Klasifikasikan $3r^{6}+8r-4$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
6. Klasifikasikan $-x^{3}+8x^{4}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
7. Klasifikasikan $5xy^{3}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
8. Klasifikasikan $3a^{2}b^{3}-8ab^{5}+12$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
9. Klasifikasikan $-2u^{9}v^{3}w$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
10. Klasifikasikan $4x^{2}y^{4}+8x^{5}y-2z^{10}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
11. Klasifikasikan $\frac{7}{9}x^{3}-2y^{2}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
12. Klasifikasikan $-8c^{5}+0$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
13. Klasifikasikan $0$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
14. Klasifikasikan $u^{4}-u^{4}+3$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
15. Klasifikasikan $3^{4}x^{2}+2^{6}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
16. Klasifikasikan $2xy\cdot 6z^{2}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
17. Klasifikasikan $9abb^{3}c^{2}-7b$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.
18. Klasifikasikan $6x^{2}y^{0}+3y$ setelah direduksi; tentukan derajat total dan semua koefisien numerik (anggap peubah berpangkat nol eksplisit tidak nol).
19. Klasifikasikan $8r^{5}s^{0}t^{2}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik (anggap peubah berpangkat nol eksplisit tidak nol).
20. Klasifikasikan $2q^{7}-3q^{7}+2q^{3}-q^{3}$ setelah direduksi; tentukan derajat total dan semua koefisien numerik.

##### B. Persamaan menurut dua konvensi derajat

21. Klasifikasikan $4x-11=9$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
22. Klasifikasikan $z=7$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
23. Klasifikasikan $y=-3x+8$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
24. Klasifikasikan $4r^{2}-5=3r+9$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
25. Klasifikasikan $x^{3}-2x=6x^{2}+1$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
26. Klasifikasikan $3z^{4}-2=y^{2}$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
27. Klasifikasikan $r^{5}-4r=r^{2}+7$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
28. Klasifikasikan $y^{3}=x^{9}-7$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
29. Klasifikasikan $2x^{2}y^{3}=5$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
30. Klasifikasikan $6xy+4x-7=6xy-2y$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
31. Klasifikasikan $7x^{4}+6x=7x^{4}+3x$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
32. Klasifikasikan $r^{9}+4=r^{9}+4$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
33. Klasifikasikan $m^{3}+8=m^{3}+6$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
34. Klasifikasikan $3x^{2}+y^{2}=xy+10$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
35. Klasifikasikan $a^{2}b^{3}c^{2}d^{0}=-7abb^{2}b^{3}$ berdasarkan derajat kedua ruas dan bentuk nol efektif ($d\ne0$).
36. Klasifikasikan $x^{2}-u=u^{2}+x^{2}$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
37. Klasifikasikan $a^{8}=2a^{4}-5a^{9}$ berdasarkan derajat kedua ruas dan bentuk nol efektif.
38. Klasifikasikan $4t=9t$ berdasarkan derajat kedua ruas dan bentuk nol efektif.

##### C. Pengelompokan suku sejenis

39. Gabungkan suku sejenis dalam $r+8r$.
40. Gabungkan suku sejenis dalam $4u-13u$.
41. Gabungkan suku sejenis dalam $-6y+10y-7y$.
42. Gabungkan suku sejenis dalam $7h-3h+2h$.
43. Gabungkan suku sejenis dalam $-a+8a-a$.
44. Gabungkan suku sejenis dalam $9xy-2yx$.
45. Gabungkan suku sejenis dalam $-3x^{2}y+7yx^{2}-6xy^{2}$.
46. Gabungkan suku sejenis dalam $4a^{4}-7a^{3}+3a^{4}+2a^{3}$.
47. Gabungkan suku sejenis dalam $x^{2}-8x+4x^{2}+8x-2$.
48. Gabungkan suku sejenis dalam $2x^{3}-7x^{2}+3x-8-8x^{3}+2x^{2}-9x+4$.
49. Gabungkan suku sejenis dalam $9y-7x+12xy-8-y+6x+2-3xy$.
50. Gabungkan suku sejenis dalam $x^{5}-x^{5}+4x^{2}-4x^{2}$.
51. Gabungkan suku sejenis dalam $5x^{2}y^{0}+8x^{2}y-9x^{2}y+1$ (peubah berpangkat nol eksplisit tidak nol).
52. Gabungkan suku sejenis dalam $a^{0}+3a^{0}-9a^{0}$ (peubah berpangkat nol eksplisit tidak nol).
53. Gabungkan suku sejenis dalam $8x^{0}-3x^{0}+5x^{0}-2x^{0}$ (peubah berpangkat nol eksplisit tidak nol).
54. Gabungkan suku sejenis dalam $-7a^{2}b^{2}c+3ab^{2}c^{0}+4ab^{2}+5a^{2}b^{2}c$ (peubah berpangkat nol eksplisit tidak nol).
55. Gabungkan suku sejenis dalam $11d^{3}r+8d^{3}r-4d^{2}r-5d^{3}r+2d^{2}r+4-8$.
56. Gabungkan suku sejenis dalam $6A-4a+2a-9A$.
57. Gabungkan suku sejenis dalam $-2w^{3}+3w^{2}+8w-7w^{3}-4w^{2}$.
58. Gabungkan suku sejenis dalam $3x^{2}y^{3}+2y^{3}x^{2}-4x^{3}y^{2}$.
59. Gabungkan suku sejenis dalam $2^{5}ab^{3}+3^{3}ab^{3}-6a^{3}b$.
60. Gabungkan suku sejenis dalam $x^{3}+7x+5$.
61. Gabungkan suku sejenis dalam $8x^{4}-4x^{2}+6x-5+2x^{4}-6x+3$.
62. Gabungkan suku sejenis dalam $-8r^{5}+4r^{5}-9r^{4}+2r^{4}$.
63. Gabungkan suku sejenis dalam $-u^{4}+2v^{2}-u^{4}-7v^{2}$.
64. Gabungkan suku sejenis dalam $a+b-a-b$.

##### D. Distribusi, tanda dan kurung bersarang

65. Buka kelompok seperlunya dan sederhanakan $7\left(x+2\right)+4x$.
66. Buka kelompok seperlunya dan sederhanakan $5\left(a-6\right)+9$.
67. Buka kelompok seperlunya dan sederhanakan $y-8\left(y+3\right)$.
68. Buka kelompok seperlunya dan sederhanakan $-9\left(3b-2\right)$.
69. Buka kelompok seperlunya dan sederhanakan $2a-9c+6\left(a-c\right)$.
70. Buka kelompok seperlunya dan sederhanakan $8x-2x+3\left(4x+5\right)-2\left(x-7\right)$.
71. Buka kelompok seperlunya dan sederhanakan $3z+7ab-9z+4\left(2-ab-z\right)$.
72. Buka kelompok seperlunya dan sederhanakan $\left(a-6\right)\cdot 7+3a+42$.
73. Buka kelompok seperlunya dan sederhanakan $-4\left(2a-3b+1\right)+7\left(2a-3b+1\right)$.
74. Buka kelompok seperlunya dan sederhanakan $3\left(4x^{2}+y\right)-8\left(4x^{2}+y\right)$.
75. Buka kelompok seperlunya dan sederhanakan $1\left(5x-13\right)+4x+1$.
76. Buka kelompok seperlunya dan sederhanakan $3y+8-2y$.
77. Buka kelompok seperlunya dan sederhanakan $1\left(7+3a^{2}-9a\right)+4a^{2}+2a$.
78. Buka kelompok seperlunya dan sederhanakan $1\left(2x-7b+8a^{2}b+1\right)+1\left(5b-9x+3a^{2}b\right)$.
79. Buka kelompok seperlunya dan sederhanakan $-\left(4x+3\right)$.
80. Buka kelompok seperlunya dan sederhanakan $-\left(2x-9y\right)$.
81. Buka kelompok seperlunya dan sederhanakan $4\left(3x+2x^{2}\right)-5\left(x^{2}-6x\right)$.
82. Buka kelompok seperlunya dan sederhanakan $x\left(x-9\right)+3\left(2x^{2}+5x-2\right)$.
83. Buka kelompok seperlunya dan sederhanakan $A\left(A+9\right)+3\left(2A^{2}+7a-2\right)$.
84. Buka kelompok seperlunya dan sederhanakan $b\left(3b^{3}-4b^{2}+2b-8\right)+4b^{3}-7b$.
85. Buka kelompok seperlunya dan sederhanakan $-5a+a\left(a-7\right)$.
86. Buka kelompok seperlunya dan sederhanakan $x-4x\left(x^{2}-3x+12\right)$.
87. Buka kelompok seperlunya dan sederhanakan $ab\left(2a-9\right)-3a^{2}b+7ab+1$.
88. Buka kelompok seperlunya dan sederhanakan $xy\left(4xy-2x+6y\right)-3x^{2}y^{2}+2x^{2}y-7xy^{2}$.
89. Buka kelompok seperlunya dan sederhanakan $4h\left(3h-2\left(h+9\right)\right)$.
90. Buka kelompok seperlunya dan sederhanakan $3k\left(2k+5\left(4-3k\right)\right)$.
91. Buka kelompok seperlunya dan sederhanakan $7a\left(3a-2ab+5\left(2a-4-ab\right)\right)$.
92. Buka kelompok seperlunya dan sederhanakan $4\left(m+3n\left(2n-5\left(n-2\right)\right)+n^{2}\right)-2n^{2}+5m$.
93. Buka kelompok seperlunya dan sederhanakan $3\left(5\left(r-4s\right)-2r+7s\right)-6s$.
94. Buka kelompok seperlunya dan sederhanakan $2\left(5\left(b-4a+3c\left(c+2\right)\right)-c^{2}+2a+3b\right)-4b$.
95. Buka kelompok seperlunya dan sederhanakan $7\left(3\left(5x-2\right)+4x\right)-9x-2$.
96. Buka kelompok seperlunya dan sederhanakan $4xy^{2}\left(2xy-3y\right)-7x^{2}y^{3}+6xy^{3}-2y^{3}$.
97. Buka kelompok seperlunya dan sederhanakan $4a^{3}b^{4}\left(a^{2}b^{5}+3ab-6\right)-3a\left(a^{2}b^{4}-2a^{4}b^{9}+a^{3}b^{5}\right)$.
98. Buka kelompok seperlunya dan sederhanakan $-6xy^{2}\left(5xy-4\left(7-xy^{2}\right)+2\left(-xy+3\right)-1\right)$.
99. Buka kelompok seperlunya dan sederhanakan $2\left(2+5\left(1+a\right)\right)-4a$.
100. Buka kelompok seperlunya dan sederhanakan $x\left(x-2\right)+5x\left(3x+7\right)$.

##### E. Konsep, domain, model dan review dari bab sebelumnya

101. Apakah $\frac{9}{x-2}$ polinomial dalam $x$? Apa domainnya?
102. Apakah $6t^{-4}+2$ polinomial?
103. Apakah $\frac{\sqrt{7}}{3}x^3-11$ polinomial?
104. Apakah $x^{2/3}+7$ polinomial dalam $x$?
105. Apakah seluruh ekspresi aljabar merupakan polinomial? Berikan alasan.
106. Apakah semua polinomial adalah ekspresi aljabar?
107. Jelaskan cara menemukan derajat $-8p^3q^2r^7$.
108. Benarkah $5x^2+3x^3=8x^5$?
109. Apakah dua suku berderajat enam selalu sejenis?
110. Dari $1M=M$, apa hasil $+(a-7)$ dan $-(a-7)$?
111. Kapan $tx^3+4x^2-2$ berderajat 3 dalam $x$ dengan $t$ parameter?
112. Apakah menguji $x=0,1,2$ cukup untuk membuktikan identitas dua polinomial tak dibatasi derajatnya?
113. Jelaskan hubungan biaya dari $C=13+7p$, kemudian nyatakan untuk tiga barang dalam bahasa biasa.
114. Terjemahkan 'lima kali suatu bilangan dikurangi dua sama dengan sembilan' ke persamaan.
115. Review pangkat: sederhanakan $(r^3s^4t^2)^3$.
116. Review substitusi: $w=(x-u)/v$ jika $x=71,u=39,v=8$.
117. Review faktor: tentukan faktor monomial persekutuan terbesar dari $18x^5+24x^3-30x^2$.
118. Review hubungan: nyatakan $y=7x-4$ dengan kata-kata.
119. Review: sederhanakan $\left(\frac{a^{12}b^9c^3}{a^4b^5}\right)^2$ untuk $a,b\ne0$.
120. Review: hitung $\frac{-4(5-11)-3(-2)+7}{2^2}$.
121. Review: tulis tanpa garis pecahan $\frac{36x^3y^2z^7}{12x^5y^6}$, $x,y\ne0$.
122. Review: berapa banyak kelompok $(8a-3)$ dalam $-7x(8a-3)$ secara aljabar?
123. Review: sederhanakan $4(7m-2n^2)-3(5m+6n^2)$.
124. Untuk $x\ne0$, sederhanakan $\frac{4x^3-8x}{x}$. Apakah hasilnya boleh digunakan pada $x=0$ sebagai nilai ekspresi asal?
125. Buat sendiri dua polinomial kubik yang jumlahnya linear. Jelaskan.
126. Dua polinomial tak nol mempunyai derajat 4 dan 6. Apakah jumlahnya mungkin berderajat 3?
127. Pada model luas, tiga persegi sisi $x$ dan empat persegi panjang sisi $x,y$ ditambah dua persegi sisi $x$. Susun luas total.

#### 10. Pembahasan latihan
Bandingkan metode, bukan hanya hasil. Kelompok sama berarti seluruh eksponen sama; bila ada faktor luar, distribusikan terlebih dahulu. Jawaban klasifikasi mengikuti definisi polinomial tereduksi dan membedakan dua bentuk persamaan.

##### A. Mengenali bentuk, koefisien, jumlah suku dan derajat

1. $-13x$: monomial, derajat 1 (linear), koefisien $-13$.
2. $17$: monomial, derajat 0 (konstan), koefisien $17$.
3. $-9a^{5}$: monomial, derajat 5, koefisien $-9$.
4. $x^{9}-13$: binomial, derajat 9, koefisien $1, -13$.
5. $3r^{6}+8r-4$: trinomial, derajat 6, koefisien $3, 8, -4$.
6. $8x^{4}-x^{3}$: binomial, derajat 4, koefisien $8, -1$.
7. $5xy^{3}$: monomial, derajat 4, koefisien $5$.
8. $-8ab^{5}+3a^{2}b^{3}+12$: trinomial, derajat 6, koefisien $-8, 3, 12$.
9. $-2u^{9}v^{3}w$: monomial, derajat 13, koefisien $-2$.
10. $-2z^{10}+8x^{5}y+4x^{2}y^{4}$: trinomial, derajat 10, koefisien $-2, 8, 4$.
11. $\frac{7}{9}x^{3}-2y^{2}$: binomial, derajat 3 (kubik), koefisien $\frac{7}{9}, -2$.
12. $-8c^{5}$: monomial, derajat 5, koefisien $-8$.
13. $0$: polinomial nol, derajat tidak terdefinisi, koefisien tidak ada.
14. $3$: monomial, derajat 0 (konstan), koefisien $3$.
15. $81x^{2}+64$: binomial, derajat 2 (kuadratik), koefisien $81, 64$.
16. $12xyz^{2}$: monomial, derajat 4, koefisien $12$.
17. $9ab^{4}c^{2}-7b$: binomial, derajat 7, koefisien $9, -7$.
18. $6x^{2}+3y$: binomial, derajat 2 (kuadratik), koefisien $6, 3$. Pertahankan pembatasan pangkat nol eksplisit.
19. $8r^{5}t^{2}$: monomial, derajat 7, koefisien $8$. Pertahankan pembatasan pangkat nol eksplisit.
20. $-q^{7}+q^{3}$: binomial, derajat 7, koefisien $-1, 1$.

##### B. Persamaan menurut dua konvensi derajat

21. Tertulis: 1 (linear). Bentuk nol: $4x-20=0$, derajat 1 (linear).
22. Tertulis: 1 (linear). Bentuk nol: $z-7=0$, derajat 1 (linear).
23. Tertulis: 1 (linear). Bentuk nol: $3x+y-8=0$, derajat 1 (linear).
24. Tertulis: 2 (kuadratik). Bentuk nol: $4r^{2}-3r-14=0$, derajat 2 (kuadratik).
25. Tertulis: 3 (kubik). Bentuk nol: $x^{3}-6x^{2}-2x-1=0$, derajat 3 (kubik).
26. Tertulis: 4. Bentuk nol: $3z^{4}-y^{2}-2=0$, derajat 4.
27. Tertulis: 5. Bentuk nol: $r^{5}-r^{2}-4r-7=0$, derajat 5.
28. Tertulis: 9. Bentuk nol: $-x^{9}+y^{3}+7=0$, derajat 9.
29. Tertulis: 5. Bentuk nol: $2x^{2}y^{3}-5=0$, derajat 5.
30. Tertulis: 2 (kuadratik). Bentuk nol: $4x+2y-7=0$, derajat 1 (linear).
31. Tertulis: 4. Bentuk nol: $3x=0$, derajat 1 (linear).
32. Tertulis: 9. Bentuk nol: $0=0$, derajat tidak terdefinisi. Identitas.
33. Tertulis: 3 (kubik). Bentuk nol: $2=0$, derajat 0 (konstan). Kontradiksi.
34. Tertulis: 2 (kuadratik). Bentuk nol: $3x^{2}-xy+y^{2}-10=0$, derajat 2 (kuadratik).
35. Tertulis: 7. Bentuk nol: $a^{2}b^{3}c^{2}+7ab^{6}=0$, derajat 7.
36. Tertulis: 2 (kuadratik). Bentuk nol: $-u^{2}-u=0$, derajat 2 (kuadratik).
37. Tertulis: 9. Bentuk nol: $5a^{9}+a^{8}-2a^{4}=0$, derajat 9.
38. Tertulis: 1 (linear). Bentuk nol: $-5t=0$, derajat 1 (linear).

##### C. Pengelompokan suku sejenis

39. Kelompok dan jumlah koefisien: $r: 1+8=9$. Hasil $9r$.
40. Kelompok dan jumlah koefisien: $u: 4-13=-9$. Hasil $-9u$.
41. Kelompok dan jumlah koefisien: $y: -6+10-7=-3$. Hasil $-3y$.
42. Kelompok dan jumlah koefisien: $h: 7-3+2=6$. Hasil $6h$.
43. Kelompok dan jumlah koefisien: $a: -1+8-1=6$. Hasil $6a$.
44. Kelompok dan jumlah koefisien: $xy: 9-2=7$. Hasil $7xy$.
45. Kelompok dan jumlah koefisien: $x^{2}y: -3+7=4;\quad xy^{2}: -6=-6$. Hasil $4x^{2}y-6xy^{2}$.
46. Kelompok dan jumlah koefisien: $a^{4}: 4+3=7;\quad a^{3}: -7+2=-5$. Hasil $7a^{4}-5a^{3}$.
47. Kelompok dan jumlah koefisien: $x^{2}: 1+4=5;\quad x: -8+8=0;\quad 1: -2=-2$. Hasil $5x^{2}-2$.
48. Kelompok dan jumlah koefisien: $x^{3}: 2-8=-6;\quad x^{2}: -7+2=-5;\quad x: 3-9=-6;\quad 1: -8+4=-4$. Hasil $-6x^{3}-5x^{2}-6x-4$.
49. Kelompok dan jumlah koefisien: $xy: 12-3=9;\quad x: -7+6=-1;\quad y: 9-1=8;\quad 1: -8+2=-6$. Hasil $9xy-x+8y-6$.
50. Kelompok dan jumlah koefisien: $x^{5}: 1-1=0;\quad x^{2}: 4-4=0$. Hasil $0$. Semua koefisien batal.
51. Kelompok dan jumlah koefisien: $x^{2}y: 8-9=-1;\quad x^{2}: 5=5;\quad 1: 1=1$. Hasil $-x^{2}y+5x^{2}+1$ pada domain asal.
52. Kelompok dan jumlah koefisien: $1: 1+3-9=-5$. Hasil $-5$ pada domain asal.
53. Kelompok dan jumlah koefisien: $1: 8-3+5-2=8$. Hasil $8$ pada domain asal.
54. Kelompok dan jumlah koefisien: $a^{2}b^{2}c: -7+5=-2;\quad ab^{2}: 3+4=7$. Hasil $-2a^{2}b^{2}c+7ab^{2}$ pada domain asal.
55. Kelompok dan jumlah koefisien: $d^{3}r: 11+8-5=14;\quad d^{2}r: -4+2=-2;\quad 1: 4-8=-4$. Hasil $14d^{3}r-2d^{2}r-4$.
56. Kelompok dan jumlah koefisien: $A: 6-9=-3;\quad a: -4+2=-2$. Hasil $-3A-2a$.
57. Kelompok dan jumlah koefisien: $w^{3}: -2-7=-9;\quad w^{2}: 3-4=-1;\quad w: 8=8$. Hasil $-9w^{3}-w^{2}+8w$.
58. Kelompok dan jumlah koefisien: $x^{3}y^{2}: -4=-4;\quad x^{2}y^{3}: 3+2=5$. Hasil $-4x^{3}y^{2}+5x^{2}y^{3}$.
59. Kelompok dan jumlah koefisien: $a^{3}b: -6=-6;\quad ab^{3}: 32+27=59$. Hasil $-6a^{3}b+59ab^{3}$.
60. Kelompok dan jumlah koefisien: $x^{3}: 1=1;\quad x: 7=7;\quad 1: 5=5$. Hasil $x^{3}+7x+5$.
61. Kelompok dan jumlah koefisien: $x^{4}: 8+2=10;\quad x^{2}: -4=-4;\quad x: 6-6=0;\quad 1: -5+3=-2$. Hasil $10x^{4}-4x^{2}-2$.
62. Kelompok dan jumlah koefisien: $r^{5}: -8+4=-4;\quad r^{4}: -9+2=-7$. Hasil $-4r^{5}-7r^{4}$.
63. Kelompok dan jumlah koefisien: $u^{4}: -1-1=-2;\quad v^{2}: 2-7=-5$. Hasil $-2u^{4}-5v^{2}$.
64. Kelompok dan jumlah koefisien: $a: 1-1=0;\quad b: 1-1=0$. Hasil $0$. Semua koefisien batal.

##### D. Distribusi, tanda dan kurung bersarang

65. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 7+4=11;\quad 1: 14=14$. Hasil $11x+14$.
66. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 5=5;\quad 1: -30+9=-21$. Hasil $5a-21$.
67. Sesudah distribusi, kelompok dan jumlah koefisien: $y: 1-8=-7;\quad 1: -24=-24$. Hasil $-7y-24$.
68. Sesudah distribusi, kelompok dan jumlah koefisien: $b: -27=-27;\quad 1: 18=18$. Hasil $-27b+18$.
69. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 2+6=8;\quad c: -9-6=-15$. Hasil $8a-15c$.
70. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 8-2+12-2=16;\quad 1: 15+14=29$. Hasil $16x+29$.
71. Sesudah distribusi, kelompok dan jumlah koefisien: $ab: 7-4=3;\quad z: 3-9-4=-10;\quad 1: 8=8$. Hasil $3ab-10z+8$.
72. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 7+3=10;\quad 1: -42+42=0$. Hasil $10a$.
73. Sesudah distribusi, kelompok dan jumlah koefisien: $a: -8+14=6;\quad b: 12-21=-9;\quad 1: -4+7=3$. Hasil $6a-9b+3$.
74. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 12-32=-20;\quad y: 3-8=-5$. Hasil $-20x^{2}-5y$.
75. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 5+4=9;\quad 1: -13+1=-12$. Hasil $9x-12$.
76. Sesudah distribusi, kelompok dan jumlah koefisien: $y: 3-2=1;\quad 1: 8=8$. Hasil $y+8$.
77. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}: 3+4=7;\quad a: -9+2=-7;\quad 1: 7=7$. Hasil $7a^{2}-7a+7$.
78. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}b: 8+3=11;\quad b: -7+5=-2;\quad x: 2-9=-7;\quad 1: 1=1$. Hasil $11a^{2}b-2b-7x+1$.
79. Sesudah distribusi, kelompok dan jumlah koefisien: $x: -4=-4;\quad 1: -3=-3$. Hasil $-4x-3$.
80. Sesudah distribusi, kelompok dan jumlah koefisien: $x: -2=-2;\quad y: 9=9$. Hasil $-2x+9y$.
81. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 8-5=3;\quad x: 12+30=42$. Hasil $3x^{2}+42x$.
82. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 1+6=7;\quad x: -9+15=6;\quad 1: -6=-6$. Hasil $7x^{2}+6x-6$.
83. Sesudah distribusi, kelompok dan jumlah koefisien: $A^{2}: 1+6=7;\quad A: 9=9;\quad a: 21=21;\quad 1: -6=-6$. Hasil $7A^{2}+9A+21a-6$.
84. Sesudah distribusi, kelompok dan jumlah koefisien: $b^{4}: 3=3;\quad b^{3}: -4+4=0;\quad b^{2}: 2=2;\quad b: -8-7=-15$. Hasil $3b^{4}+2b^{2}-15b$.
85. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}: 1=1;\quad a: -5-7=-12$. Hasil $a^{2}-12a$.
86. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{3}: -4=-4;\quad x^{2}: 12=12;\quad x: 1-48=-47$. Hasil $-4x^{3}+12x^{2}-47x$.
87. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}b: 2-3=-1;\quad ab: -9+7=-2;\quad 1: 1=1$. Hasil $-a^{2}b-2ab+1$.
88. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}y^{2}: 4-3=1;\quad x^{2}y: -2+2=0;\quad xy^{2}: 6-7=-1$. Hasil $x^{2}y^{2}-xy^{2}$.
89. Sesudah distribusi, kelompok dan jumlah koefisien: $h^{2}: 12-8=4;\quad h: -72=-72$. Hasil $4h^{2}-72h$.
90. Sesudah distribusi, kelompok dan jumlah koefisien: $k^{2}: 6-45=-39;\quad k: 60=60$. Hasil $-39k^{2}+60k$.
91. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{2}b: -14-35=-49;\quad a^{2}: 21+70=91;\quad a: -140=-140$. Hasil $-49a^{2}b+91a^{2}-140a$.
92. Sesudah distribusi, kelompok dan jumlah koefisien: $n^{2}: 24-60+4-2=-34;\quad m: 4+5=9;\quad n: 120=120$. Hasil $-34n^{2}+9m+120n$.
93. Sesudah distribusi, kelompok dan jumlah koefisien: $r: 15-6=9;\quad s: -60+21-6=-45$. Hasil $9r-45s$.
94. Sesudah distribusi, kelompok dan jumlah koefisien: $c^{2}: 30-2=28;\quad a: -40+4=-36;\quad b: 10+6-4=12;\quad c: 60=60$. Hasil $28c^{2}-36a+12b+60c$.
95. Sesudah distribusi, kelompok dan jumlah koefisien: $x: 105+28-9=124;\quad 1: -42-2=-44$. Hasil $124x-44$.
96. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}y^{3}: 8-7=1;\quad xy^{3}: -12+6=-6;\quad y^{3}: -2=-2$. Hasil $x^{2}y^{3}-6xy^{3}-2y^{3}$.
97. Sesudah distribusi, kelompok dan jumlah koefisien: $a^{5}b^{9}: 4+6=10;\quad a^{4}b^{5}: 12-3=9;\quad a^{3}b^{4}: -24-3=-27$. Hasil $10a^{5}b^{9}+9a^{4}b^{5}-27a^{3}b^{4}$.
98. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}y^{4}: -24=-24;\quad x^{2}y^{3}: -30+12=-18;\quad xy^{2}: 168-36+6=138$. Hasil $-24x^{2}y^{4}-18x^{2}y^{3}+138xy^{2}$.
99. Sesudah distribusi, kelompok dan jumlah koefisien: $a: 10-4=6;\quad 1: 4+10=14$. Hasil $6a+14$.
100. Sesudah distribusi, kelompok dan jumlah koefisien: $x^{2}: 1+15=16;\quad x: -2+35=33$. Hasil $16x^{2}+33x$.

##### E. Konsep, domain, model dan review dari bab sebelumnya

101. Tidak berbentuk polinomial: pembagi adalah peubah/ekspresi peubah. $x\ne2$.
102. Tidak; pangkat -4 bukan integer tak negatif, $t\ne0$.
103. Ya; koefisien real konstan, binomial kubik.
104. Bukan, eksponen pecahan; tidak memenuhi bentuk monomial integer.
105. Tidak. $1/(x+5)$ adalah ekspresi aljabar rasional dengan domain terbatas, bukan bentuk polinomial.
106. Ya, definisinya menggunakan jumlah dan hasil kali aljabar dari konstanta dan pangkat peubah.
107. Jumlah eksponen peubah = 3+2+7=12; koefisien tidak ikut.
108. Tidak; pada $x=2$ kiri 20+24=44 sedangkan kanan 256. Bagian variabel berbeda.
109. Tidak: $x^5y$ dan $x^4y^2$ berbeda bagian variabel.
110. $a-7$ dan $-a+7$; tanda plus adalah faktor 1, tanda minus adalah faktor -1.
111. Jika $t\ne0$; jika $t=0$, derajat 2. Jika keduanya peubah, derajat total 4.
112. Tidak: $x(x-1)(x-2)$ berimpit dengan nol pada ketiganya tetapi bukan polinomial nol.
113. Biaya adalah 13 satuan tetap ditambah tujuh kali jumlah barang $p$ menurut model. Bila $p=3$, biaya 34.
114. Dengan $r$ bilangan, $5r-2=9$.
115. Tiap eksponen dikalikan tiga: $r^9s^{12}t^6$.
116. $w=(71-39)/8=4$.
117. FPB 18,24,30 = 6; pangkat terkecil 2, jadi $6x^2$.
118. Nilai $y$ ialah tujuh kali $x$ dikurangi empat.
119. Selisih eksponen 8 dan 4, kemudian kalikan dua, $a^{16}b^8c^6$ pada syarat asal.
120. Pembilang $24+6+7=37$, penyebut 4, hasil $37/4$.
121. $3x^{-2}y^{-4}z^7$, syarat asal tetap.
122. Koefisien relatif terhadap kelompok itu $-7x$; bukan koefisien numerik tetap, dan bukan hitungan fisik bila negatif.
123. $28m-8n^2-15m-18n^2=13m-26n^2$.
124. $4x^2-8$ pada $x\ne0$; tidak, asal tak terdefinisi di nol.
125. Contoh $P=x^3+2x$ dan $Q=-x^3+3$; jumlah $2x+3$ linear karena suku kubik batal.
126. Tidak. Suku derajat 6 hanya ada di polinomial kedua sehingga tidak dapat dibatalkan.
127. $3x^2+4xy+2x^2=5x^2+4xy$, binomial derajat total 2.

#### 11. Evaluasi penguasaan tanpa kunci

Kerjakan satu kali tanpa catatan, kemudian periksa prosedur dan bagian mana yang belum jelas. Belum ada kunci pada evaluasi ini. Target bukan kecepatan, melainkan keakuratan dan kemampuan menjelaskan. Beri skor 2 per soal: satu untuk hasil dan satu untuk alasan atau langkah, total 40. Ambang lanjut 34/40 dengan semua soal domain, tanda, dan klasifikasi persamaan benar; jika belum, ulangi latihan kelompok yang relevan.

1. Nyatakan definisi monomial dan polinomial real, beserta dua contoh dan dua noncontoh.
2. Klasifikasikan $-\frac{15}{7}u^4v^3$ dan sebut koefisien serta derajat tiap peubah.
3. Klasifikasikan $6-9x^{14}+5x^9$ menurut jumlah suku serta derajat; tulis bentuk terurut.
4. Klasifikasikan $5x^4-5x^4+2y^2-y^2$; jelaskan peran pembatalan.
5. Apa derajat $10a^5b^4c$ jika semua huruf peubah? Bagaimana jika $b,c$ parameter tetap tidak nol dan hanya $a$ peubah?
6. Bedakan $7^6x$ dan $7x^6$ dari sudut koefisien dan derajat.
7. Bisakah $3/(x^2-4)$ diperlakukan sebagai polinomial tanpa syarat? Berikan domain.
8. $u\ne0$: sederhanakan $8v^3u^0-2v^3+u$. Apakah syarat berubah?
9. Tentukan derajat tertulis dan efektif $x^7+4y^2-8=x^7+3y^2$.
10. Tentukan derajat tertulis dan efektif $5m^6+2=5m^6+9$. Apa himpunan solusi?
11. Sederhanakan $-8x^3+5x^2+7x^3-6x^2+3x-7+4$.
12. Sederhanakan $7ab^2-3a^2b+2b^2a-5ba^2$.
13. Sederhanakan $-(4p^2-3p+7)+(8p^2-9p-6)$.
14. Sederhanakan $3[6r-2(4r-7)]+5(2r-4)$.
15. Sederhanakan $2uv(3u-4v+5)-5u^2v+9uv^2$.
16. Sederhanakan $4A^2-3a^2+2a^2-7A^2$; jelaskan asumsi tentang huruf besar dan kecil.
17. Buat dua polinomial yang mempunyai derajat sama tetapi jumlahnya nol. Buat pasangan kedua yang derajatnya sama namun jumlahnya tidak nol dan turun derajat.
18. Buktikan aturan $cM-dM=(c-d)M$ menggunakan distribusi dan invers aditif.
19. Sebut satu kontracontoh terhadap klaim bahwa seluruh polinomial derajat 3 mempunyai grafik sama. Jelaskan beda sifat ekspresi dan persamaan.
20. Sebuah rak membutuhkan $x$ meter panjang logam untuk satu batang panjang dan $y$ meter untuk satu batang pendek. Batch awal menggunakan 8 batang panjang dan 5 pendek; batch kedua 3 panjang, 9 pendek. Dua batang pendek dari batch kedua dilepas. Nyatakan total panjang, normalisasi polinomial, sebut domain model dan identifikasi derajat.

**Gerbang penguasaan:** kamu harus dapat membedakan suku/faktor dan jumlah suku/derajat, mempertahankan syarat asal, memeriksa tanda ketika membuka kurung, dan membuat alasan yang berlaku untuk setiap real. Jika tidak berhasil, ulangi §3–§7. Selanjutnya [peta Basic Math](books/basic-math/README.md) menunjuk ke Bab 3.1 B, perkalian polinomial, dengan distribusi untuk dua jumlah.

**Audit installment** — R2 §4.4 hlm. 214–221 (sebelum §4.5): klasifikasi ekspresi, koefisien dan derajat satu/beberapa variabel, konstanta/zero, eksponen implisit/eksplisit, istilah linear/kuadratik/kubik, persamaan satu dan beberapa variabel, klasifikasi menurut ruas serta bentuk nol, bentuk berpenyebut dan hubungan himpunan polinomial/ekspresi aljabar, review notasi, pangkat majemuk, substitusi, faktor persekutuan dan hubungan persamaan. R2 §4.5 hlm. 221–227 (sebelum §4.6): besaran sejenis, distribusi, pengelompokan koefisien bertanda, bentuk berurutan dan tidak, pangkat nol, variabel kapital, distribusi konstanta/monomial dan faktor kanan/kiri, kurung bertingkat, kelompok identik, perkalian dengan satu, faktor negatif, review hukum pangkat, evaluasi numerik bertanda, indeks negatif tanpa penyebut, koefisien terhadap kelompok, dan klasifikasi/penggabungan. Seluruh tipe dicakup dengan perluasan orisinal. Naskah berisi 127 latihan dengan pembahasan terpisah serta 20 soal evaluasi; 138 pemeriksaan simbolik menggunakan dua implementasi (pengumpul koefisien rasional dan SymPy) ditambah pemeriksaan aritmetis dan konsep manual. Bab 4.2–4.3 R2 belum ditutup sampai baca ulang penuh. Perkalian umum dan identitas R2 §§4.6–4.8 menyusul.

**Kredit:** R2 Ellis–Burzynski, edisi di atas, hlm. 214–227; H10, H18, H19, H21 dan H24 untuk sejarah terminologi. Lihat [register referensi lengkap](REFERENCES.md) dan [peta bukti cakupan](books/basic-math/COVERAGE.md). Contoh, derivasi tambahan, pengorganisasian, dan latihan ditulis orisinal.

### Bab 3.1 B — Perkalian polinomial: distribusi ganda, FOIL dan derajat hasil kali

> **Tujuan:** memahami mengapa setiap suku dalam suatu faktor polinomial harus berinteraksi dengan setiap suku faktor lainnya, melacak tanda dan pangkat pada hasil kali, mengalikan faktor lebih dari dua, membedakan kuadrat dari tanda negatif di depannya, serta membuktikan aturan derajat. Bukan sekadar menghafal FOIL.

Prasyarat: [Bab 3.1 A](books/basic-math/ch03-01-polynomials.md) tentang monomial, suku sejenis, derajat dan distribusi; [Bab 2.3 A](books/basic-math/ch02-03-exponents.md) tentang pangkat integer positif/nol; [Bab 2.3 B](books/basic-math/ch02-03b-integer-powers.md) tentang tanda dan eksponen integer. Kita menggunakan bilangan real sebagai koefisien, dengan syarat domain pada ekspresi asal bila diperlukan.

**Sumber utama:** R2, Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §4.6 hlm. 227–239 hingga sebelum §4.7. Seluruh contoh, latihan dan review dibaca; hlm. 228–229, 231–232, 237–239 diperiksa visual, termasuk contoh distribusi bergambar dan pangkat. Penjelasan, tabel, bukti tambahan serta soal dalam Math-Machine dibuat orisinal. [Register rujukan](REFERENCES.md).

#### 1. Mengapa perkalian berbeda dari penjumlahan?

Bayangkan suatu toko menjual kartu dalam tiga paket. Paket pertama terdiri dari 4 kartu biru dan 2 kartu kuning. Jika kita membeli tiga paket identik, banyak kartu biru adalah $3\cdot4=12$, kuning $3\cdot2=6$, sehingga total 18. Mengalikan jumlah dengan 3 berarti setiap bagian ikut dikalikan. Kita tidak boleh mengalikan hanya bagian pertama, lalu membawa bagian kedua tanpa perubahan.

Sekarang pakai simbol. Setiap paket mengandung $a$ kartu biru dan $b$ kartu kuning. Jumlah tiga paket:

```math
(a+b)+(a+b)+(a+b)=3a+3b.
```

Aritmetika ini adalah intuisi bagi identitas $3(a+b)=3a+3b$. Namun hukum distributif bekerja jauh melampaui bilangan asli. Faktor pengali dapat berupa bilangan negatif, pecahan, ataupun sebuah ekspresi yang bergantung pada peubah. Model paket hanya menggambarkan bagian bilangan asli; hukum operasi bilangan real memberikan dasar pengetahuan aljabarnya.

Di bab sebelumnya kita menjumlahkan $3x^2+5x^2=8x^2$. Pangkat tidak berubah karena jenis kuantitas tetap sama. Jika kita **mengalikan**, kita memperoleh $(3x^2)(5x^2)=15x^4$. Angka 15 berasal dari hasil kali 3 dengan 5, sementara pangkat 4 berasal dari dua faktor $x^2$ yang masing-masing memuat dua salinan $x$. Dua operasi berbeda, dua hukum berbeda.

| Operasi | Yang terjadi |
|---|---|
| $3x^2+5x^2$ | Tambah koefisien, pertahankan bagian variabel. |
| $3x^2\cdot5x^2$ | Kali koefisien, jumlahkan eksponen peubah yang sama. |
| $3x^2+5x^3$ | Tidak dapat digabung menjadi satu monomial. |
| $3x^2\cdot5x^3$ | Dapat digabung menjadi satu monomial $15x^5$. |

**Epistemologi:** hasil kali pangkat berasal dari definisi pangkat dan hukum operasi; distribusi adalah hukum real. Representasi kartu adalah model dari kasus khusus. Pernyataan tentang semua real tidak dibuktikan oleh model tersebut. R2 §4.6.2–4.6.3 hlm. 228 menyediakan dasar perkalian melalui distribusi.

##### Kartu istilah dan kebiasaan bahasa

- **Multiplication** atau perkalian: dari akar Latin yang mengandung gagasan memperbanyak; **product** adalah hasil, **factor** suatu bagian yang dikalikan. Kredit sejarah H6 dan H16 serta [Bab 0.2](books/basic-math/ch00-02-arithmetic.md). Contoh pada $4(x+7)$, $4$ dan $(x+7)$ adalah faktor, seluruh ekspresi adalah hasil kali. $x$ dan $7$ bukan faktor dari bentuk itu secara langsung; keduanya suku dalam faktor $(x+7)$.
- **Distribute**: asal Latin berkaitan dengan membagikan atau membagi ke bagian-bagian (H15). Secara formal, $a(b+c)=ab+ac$ dan $(a+b)c=ac+bc$. Kita mendistribusikan faktor terhadap jumlah, bukan terhadap hasil kali tanpa alasan.
- **Expand** atau ekspansi: akar Latin *expandere* menyampaikan gagasan membuka atau merentangkan (H15). Di sini berarti menulis hasil kali sebagai jumlah suku menggunakan hukum operasi. Beda dari evaluasi: ekspansi $2(x+3)=2x+6$ tidak menetapkan nilai $x$.
- **FOIL**: singkatan dari *First, Outer, Inner, Last*. R2 hlm. 231 menamai empat pasangan hasil kali dua binomial. Ini suatu **mnemonik**, yaitu alat bantu mengingat; dari Yunani *mnēmonikos*, berkaitan dengan ingatan (H25). Bukan aksioma baru. Tidak cocok sebagai empat langkah lengkap ketika suatu faktor memiliki lebih dari dua suku.
- **Grid** atau kisi/tabel: dalam penggunaan ini, baris dan kolom memuat pasangan hasil kali; istilah Inggris terbentuk dari *gridiron* (H25). Tabel adalah alat mencatat, bukan operasi matematika baru.
- **Derajat hasil kali** ialah jumlah derajat kedua polinomial tak nol (teorema yang akan kita buktikan). Koefisien utama ialah koefisien dari suku derajat tertinggi dalam satu peubah. Untuk banyak peubah, jika derajat total sama, kita akan menggunakan urutan tertentu guna menghindari dugaan yang keliru tentang suku utama.

#### 2. Perkalian dua monomial, tanda dan pangkat

Mulailah dari $(-7x^3y^2)(4xy^5)$. Kita dapat mengelompokkan bilangan, lalu faktor dengan peubah sama berkat asosiativitas dan komutativitas perkalian:

```math
\begin{aligned}
(-7x^3y^2)(4xy^5)
&=(-7)(4)(x^3x)(y^2y^5)\\
&=-28x^{3+1}y^{2+5}\\
&=-28x^4y^7.
\end{aligned}
```

Perhatikan bahwa eksponen tidak dikalikan. $x^3x=x^4$; $(x^3)^2=x^6$. Perbedaan pertama menggabungkan banyak faktor $x$ dari dua tempat, sedangkan kedua mengulang seluruh produk tiga faktor sebanyak dua kali. Jika faktor $z$ tidak tampak dalam salah satu monomial, kita boleh memperlakukan eksponennya nol di dalam notasi monomial formal.

Contoh: $(12a^3b)(-5a^4c^2)=-60a^7bc^2$. Suku $b$ dan $c^2$ bukan sejenis, tetapi dalam hasil kali keduanya tetap hadir sebagai faktor yang berbeda. Tidak ada alasan menggabungkan $bc^2$ menjadi $b^3$ atau $c^3$.

##### Koefisien pecahan dan desimal

Kita juga dapat mengalikan koefisien rasional. Contoh:

```math
\left(-\frac{7}{9}r^2s^4\right)\left(\frac{6}{5}r^3s\right)
=-\frac{42}{45}r^5s^5=-\frac{14}{15}r^5s^5 .
```

Untuk desimal berhingga kita boleh kembali ke pecahan berpenyebut pangkat sepuluh. Misalnya $2{,}40(1{,}25x^2-3{,}15xy)$:

```math
\begin{aligned}
\frac{240}{100}\cdot\frac{125}{100}&=\frac{30000}{10000}=3,\\
\frac{240}{100}\cdot\left(-\frac{315}{100}\right)&=-\frac{75600}{10000}=-7.56.
\end{aligned}
```

Hasil $3x^2-7{,}56xy$. Kita memperlakukan data sebagai bilangan eksak dalam soal ini, bukan pengukuran yang mesti dibulatkan menurut angka penting. Jika soal menyatakan ketidakpastian pengukuran, lihat [Bab 2.3 C](books/basic-math/ch02-03c-scientific-notation.md).

**Domain:** pada $(2r^3s^0)(5rs)$ dengan $s\ne0$, hasilnya $10r^4s$, syarat $s\ne0$ tetap dipertahankan. Penulisan formal monomial konstan dalam sebuah peubah berbeda dari menghitung $0^0$ pada ekspresi asal. Demikian pula $(3x^{-1})(2x^2)=6x$ hanya untuk $x\ne0$; bentuk asal bukan produk dua polinomial dalam $x$, walaupun hasil tereduksi mempunyai bentuk polinomial.

Kredit: R2 §4.6.2–4.6.4 hlm. 228–229; hukum pangkat dari Bab 2.3.

#### 3. Monomial dikalikan polinomial: semua suku terkena faktor

##### Distribusi dengan dua atau lebih suku

Identitas $M(A+B)=MA+MB$ berlaku bagi semua real. Karena jumlah tiga suku berarti $(A+B)+C$, kita dapat mendistribusikan dua kali:

```math
\begin{aligned}
M(A+B+C)&=M((A+B)+C)\\
&=M(A+B)+MC\\
&=MA+MB+MC.
\end{aligned}
```

Bagi empat suku, kelompokkan tiga suku pertama dan suku keempat. Ulangi alasan yang sama. Maka untuk jumlah berhingga, faktor luar selalu mengenai setiap suku. Ini bukan aturan yang hanya benar untuk tiga suku; pembuktiannya dapat diperpanjang satu suku pada setiap langkah. Prinsip induksi formal dibahas lebih jauh kelak.

**Contoh 1:** $-6(4x-7)$.

```math
-6(4x-7)=(-6)(4x)+(-6)(-7)=-24x+42.
```

Perhatikan tanda suku $-7$; hasil kali $-6$ dengan $-7$ positif.

**Contoh 2:** $(3a^2-5b+8)(-2a)$.

```math
\begin{aligned}
&(-2a)(3a^2)+(-2a)(-5b)+(-2a)(8)\\
&=-6a^3+10ab-16a.
\end{aligned}
```

Faktor monomial terletak di kanan, tetapi komutativitas membuat kita bisa memindahkannya ke kiri. Tidak ada perbedaan hukum.

**Contoh 3:** $4p^2q^3(3p^4q-5p^2r^2+2q^5r+7)$.

| Suku dalam kurung | Dikalikan dengan $4p^2q^3$ |
|---|---|
| $3p^4q$ | $12p^6q^4$ |
| $-5p^2r^2$ | $-20p^4q^3r^2$ |
| $2q^5r$ | $8p^2q^8r$ |
| $7$ | $28p^2q^3$ |

Hasilnya, tulis derajat total menurun jika ingin konsisten dengan bab sebelumnya:

```math
8p^2q^8r+12p^6q^4-20p^4q^3r^2+28p^2q^3.
```

Tidak ada suku sejenis setelah produk, sehingga kita hanya mengurutkan. Jumlah suku hasil sama dengan jumlah suku faktor polinomial bila faktor monomial tidak nol dan bentuk awal tereduksi. Alasannya, penambahan eksponen monomial tetap pada dua daftar eksponen yang berbeda tidak dapat membuatnya sama. Jika faktor monomial nol, seluruh hasil nol.

##### Hubungan dengan penjumlahan berulang

Untuk bilangan seperti $2+4$ di faktor kedua, $(a+b)(2+4)$ dapat dipahami sebagai dua salinan $(a+b)$ ditambah empat salinan lainnya. Mengelompokkan salinan dari tiap huruf menghasilkan $(2+4)a+(2+4)b=6a+6b$. Ini menjelaskan mengapa baik menghitung $2+4$ dahulu maupun mendistribusikan ke setiap suku konsisten. Untuk faktor seperti $(a+b)(c+d)$ kita tak lagi punya jumlah salinan integer tertentu, tetapi hukum distributif memberikan pola yang sama untuk semua real.

##### Tanda pada kelompok utuh

Tanda $+$ di depan kurung dapat dipahami sebagai pengali $+1$. Tanda $-$ di depan kurung sebagai pengali $-1$:

```math
\begin{aligned}
+(5x^3-2x+9)&=5x^3-2x+9,\\
-(5x^3-2x+9)&=-5x^3+2x-9,\\
-(-7u^4+3uv-6)&=7u^4-3uv+6.
\end{aligned}
```

Jangan salah memahami tanda dalam kurung. Jika tanda minus berada di antara dua kelompok, $(A+B)-(C-D)=A+B-C+D$. Jika dua tanda negatif berurutan mengapit keseluruhan ekspresi, $-(-(A+B))=A+B$. Keduanya adalah hasil kali dengan invers aditif, bukan aturan visual tanpa dasar.

Kredit: R2 §4.6.2–4.6.7 hlm. 228–230, termasuk monomial di kanan, tanda plus/minus implisit dan eksplisit, eksponen nol, desimal, serta contoh bergambar yang diperiksa.

#### 4. Perkalian dua binomial: FOIL sebagai akibat distribusi

Kita ingin mengetahui bentuk terbuka $(a+b)(c+d)$. Kita pilih faktor kanan sebagai satu objek sementara, lalu mendistribusikan faktor kiri. Sesudah itu buka tiap kelompok:

```math
\begin{aligned}
(a+b)(c+d)
&=a(c+d)+b(c+d)\\
&=ac+ad+bc+bd.
\end{aligned}
```

Empat hasil kali muncul secara wajib karena ada dua pilihan suku di kiri, dua di kanan. Tak satu pun boleh dihilangkan. Jika ada dua hasil kali sejenis, jumlahkan **setelah** membentuk semuanya.

| Pasangan | FOIL | Artinya |
|---|---|---|
| $a\cdot c$ | First | Suku awal setiap faktor. |
| $a\cdot d$ | Outer | Dua suku yang letaknya terluar. |
| $b\cdot c$ | Inner | Dua suku yang letaknya di tengah. |
| $b\cdot d$ | Last | Suku akhir setiap faktor. |

Tidak perlu menghafal keempat kata bila kamu sudah bisa menurunkan identitas. Mnemonik berguna sebagai daftar pemeriksaan saat menulis.

##### Contoh bertanda

Hitung $(3x-8)(2x+5)$.

```math
\begin{aligned}
(3x-8)(2x+5)
&=3x(2x+5)-8(2x+5)\\
&=6x^2+15x-16x-40\\
&=6x^2-x-40.
\end{aligned}
```

Jika kamu menulis $6x^2-40$ saja, kamu telah melewatkan dua hasil kali silang. Jika kamu menulis $15x+16x$, tanda dari $-8$ hilang. Tulislah empat produk terlebih dulu; lebih lambat tetapi dapat diperiksa.

Dengan dua peubah, perhatikan monomial sejenis yang urutan hurufnya tidak sama:

```math
\begin{aligned}
(4u-3v)(2u+7v)
&=8u^2+28uv-6vu-21v^2\\
&=8u^2+22uv-21v^2.
\end{aligned}
```

$vu=uv$ berkat komutativitas, sehingga $28uv-6vu=22uv$. Perhatikan bahwa $u^2$ dan $v^2$ tidak sejenis jika peubah bebas. Apabila soal kemudian memberikan $u=v$, kita dapat menyederhanakan lagi pada domain terbatas itu, bukan sebagai identitas umum.

##### Gambaran pembagian luas

Untuk $a,b,c,d\ge0$, persegi panjang dengan sisi $a+b$ dan $c+d$ dapat dibagi menjadi empat bagian. Area formal masing-masing adalah $ac$, $ad$, $bc$, $bd$. Tabel berikut merupakan ilustrasi orisinal dari struktur tersebut:

|   | Lebar $c$ | Lebar $d$ |
|---|---:|---:|
| Tinggi $a$ | $ac$ | $ad$ |
| Tinggi $b$ | $bc$ | $bd$ |

Menjumlah empat area memberi luas keseluruhan. Untuk bilangan negatif, panjang fisik tidak mempunyai interpretasi yang sama, tetapi distribusi aljabar tetap berlaku. Kita tidak membuktikan kasus negatif menggunakan persegi panjang; kita membuktikannya dari aksioma real.

Kredit: R2 §4.6.8–4.6.10 hlm. 230–233; struktur umum FOIL dan contoh visual hlm. 231–232. Bentuk tabel dan contoh merupakan elaborasi orisinal.

#### 5. Dua polinomial dengan berapa pun suku: kisi perkalian

FOIL memiliki empat sel karena kedua faktor binomial. Misalkan faktor yang pertama memiliki tiga suku dan faktor yang kedua dua. Kita memerlukan enam. Misalnya:

```math
(2x^2-3x+4)(x-5).
```

Tulis tabel hasil kali dengan tanda pada setiap judul baris/kolom.

| Faktor kiri | $x$ | $-5$ |
|---|---|---|
| $2x^2$ | $2x^3$ | $-10x^2$ |
| $-3x$ | $-3x^2$ | $15x$ |
| $4$ | $4x$ | $-20$ |

Kumpulkan menurut pangkat:

```math
2x^3+(-10-3)x^2+(15+4)x-20
=2x^3-13x^2+19x-20.
```

Enam sel berbeda menghasilkan empat suku. Dua pasang bagian variabel sejenis bergabung. Bila faktor pertama memiliki $m$ suku dan faktor kedua $n$ suku, ada $mn$ hasil kali sebelum menggabungkan. Perhatikan bahwa pernyataan tentang $mn$ adalah banyak pasangan, bukan selalu jumlah suku **hasil akhir**.

##### Ekspansi dua trinomial

Hitung $(x^2-2x+3)(4x^2+x-6)$.

```math
\begin{aligned}
&x^2(4x^2+x-6)-2x(4x^2+x-6)+3(4x^2+x-6)\\
&=4x^4+x^3-6x^2-8x^3-2x^2+12x+12x^2+3x-18\\
&=4x^4-7x^3+4x^2+15x-18.
\end{aligned}
```

Sembilan hasil kali sebelum penggabungan. Di kolom $x^2$ terkumpul tiga koefisien $-6,-2,12$; jumlahnya 4. Di kolom $x^3$ ada $1,-8$; jumlah -7. Kita dapat memakai tabel bila menulis satu baris panjang terasa sulit.

##### Metode umum menggunakan indeks

Indeks hanyalah penanda tempat dalam daftar. Misalkan $P=a_1+\cdots+a_m$ dan $Q=b_1+\cdots+b_n$, dengan setiap $a_i,b_j$ adalah suku bertanda, termasuk bagian variabel. Distribusikan dulu $Q$ ke setiap $a_i$, lalu setiap $a_i$ ke semua $b_j$. Dalam notasi penjumlahan berhingga:

```math
\left(\sum_{i=1}^{m}a_i\right)\left(\sum_{j=1}^{n}b_j\right)
=\sum_{i=1}^{m}\sum_{j=1}^{n}a_ib_j.
```

Arti sisi kanan: ambil $i=1$, buat $n$ hasil kali untuk $j=1,\ldots,n$; lanjut $i=2$ sampai $i=m$. Hukum komutatif/asosiatif penjumlahan mengizinkan pengurutan kembali untuk menggabungkan suku sejenis. Tidak ada penjumlahan tak hingga di sini, tidak ada pertukaran limit, dan tidak ada aturan tambahan selain distribusi berhingga. Bentuk pangkat dalam satu peubah memberi jalur koefisien yang lebih terstruktur.

Misalkan $P(x)=\sum_{i=0}^{m}a_i x^i$ dan $Q(x)=\sum_{j=0}^{n}b_j x^j$. Jika ingin mengetahui koefisien $x^k$ pada $P(x)Q(x)$, kita hanya perlu pasangan $i+j=k$:

```math
c_k=\sum_{\substack{0\le i\le m,\ 0\le j\le n\\i+j=k}} a_i b_j.
```

Contoh: $P=2x^2+3x-5$, $Q=-x^2+4x+8$. Untuk $x^2$, pasangan pangkat $(2,0),(1,1),(0,2)$ memberi $2\cdot8+3\cdot4+(-5)(-1)=33$. Untuk $x^4$, pasangan $(2,2)$ saja memberi $-2$. Hasil seluruh produk $-2x^4+5x^3+33x^2+4x-40$; kamu dapat memeriksa semua pasangan untuk masing-masing pangkat.

Cara ini juga menunjukkan mengapa tanda negatif dan suku konstan tidak boleh dilewatkan. Indeks 0 menunjuk koefisien konstan. Jika suatu pangkat tidak tampak, koefisiennya nol. Itu membuat formula tetap sah tanpa mengarang suku baru.

Kredit: R2 §4.6.8–4.6.10 hlm. 230–233 dan latihan 236–237; pembuktian dengan indeks serta formula koefisien adalah pengembangan orisinal dari distribusi.

#### 6. Lebih dari dua faktor; kuadrat dan pangkat tiga

Asosiativitas perkalian real menyatakan $(AB)C=A(BC)$. Bila $A,B,C$ ekspresi polinomial, prinsip yang sama berlaku pada tiap nilai peubah. Karena itu kamu dapat memilih pasangan mana dahulu yang paling mudah dikalikan.

**Contoh:** $-3x^2(x-4)(2x+7)$. Kalikan dua binomial terlebih dahulu:

```math
\begin{aligned}
(x-4)(2x+7)&=2x^2+7x-8x-28=2x^2-x-28,\\
-3x^2(2x^2-x-28)&=-6x^4+3x^3+84x^2.
\end{aligned}
```

Mendistribusikan $-3x^2$ dulu ke $(x-4)$ memberi $-3x^3+12x^2$, lalu hasil kali binomial, juga memberikan hasil yang sama. Perbedaannya hanya pengelompokan kerja. Faktor lebih dari dua jangan diperlakukan dengan FOIL empat sel, karena FOIL bukan aturan untuk perkalian tiga faktor.

##### Kuadrat berbeda dengan pengali dua

$(x+7)^2$ artinya $(x+7)(x+7)$, **bukan** $2(x+7)$ dan bukan $x^2+49$. Ekspansi:

```math
(x+7)^2=x^2+7x+7x+49=x^2+14x+49.
```

Kedua hasil kali silang menyumbang $14x$. Untuk $(2a-5)^2$, kedua faktor sama persis:

```math
(2a-5)(2a-5)=4a^2-10a-10a+25=4a^2-20a+25.
```

Jika tanda minus di luar pangkat, $( - (2a-5)^2)$ berarti negatif dari seluruh kuadrat: $-4a^2+20a-25$. Jika tanda negatif termasuk basis $(-(2a-5))^2$, hasil kembali positif $(2a-5)^2$. Prioritas pangkat dan tanda dibahas di Bab 2.3; jangan hilangkan kurung. 

Untuk pangkat tiga, ulangi proses. Hitung $(t-2)^3$. 

```math
\begin{aligned}
(t-2)^3&=(t-2)^2(t-2)\\
&=(t^2-4t+4)(t-2)\\
&=t^3-2t^2-4t^2+8t+4t-8\\
&=t^3-6t^2+12t-8.
\end{aligned}
```

Rumus cepat untuk beberapa hasil kali binomial khusus merupakan materi Bab 3.1 C. Saat ini prioritasnya memahami sumber hasil kali silang. Menulis semua sel akan tetap benar pada $(x^2-3y)^2$ atau $(x^2+2x+5)^3$; formula binomial khusus harus dipakai dengan syarat tepat.

##### Pengembangan melalui faktor majemuk

Jika ada faktor monomial dan dua polinomial dua peubah, kelompokkan suku secara sistematis:

```math
\begin{aligned}
2a^2b(a-3b)(a^2+2b)
&=2a^2b(a^3+2ab-3a^2b-6b^2)\\
&=2a^5b+4a^3b^2-6a^4b^2-12a^2b^3\\
&=2a^5b-6a^4b^2+4a^3b^2-12a^2b^3.
\end{aligned}
```

Derajat tertinggi dua suku pertama sama-sama 6, tetapi bagian variabel berbeda. Urutan monomial derajat 6 lalu derajat 5 hanyalah konvensi. 

Kredit: R2 §4.6.9–4.6.10 hlm. 231–233 dan latihan hlm. 237–238; kuadrat bertanda negatif dan pangkat tiga dibahas secara eksplisit.

#### 7. Teorema derajat, koefisien utama dan kasus nol

##### Kasus satu peubah

Misalkan $P$ dan $Q$ polinomial real tak nol dengan derajat $m,n$. Tulis $a_m$ dan $b_n$ sebagai koefisien utama. Karena bukan nol, hasil kali $a_m b_n$ bukan nol pada bilangan real (hasil ini mengikuti hukum invers dari Bab 2.1 B).

**Klaim:**

```math
\deg(PQ)=\deg P+\deg Q=m+n.
```

Mengapa? Setiap suku hasil kali memiliki eksponen $i+j$ dengan $i\le m$ dan $j\le n$. Nilainya paling besar $m+n$. Kapan jumlah mencapai $m+n$? Hanya jika $i=m$ dan $j=n$; bila $i<m$ atau $j<n$, jumlah pasti kurang. Jadi koefisien pangkat tertinggi sama dengan $a_mb_n$, dan pasti bukan nol. Semua suku lain tidak bisa membatalkannya karena memiliki pangkat lebih kecil. Ini membuktikan klaim.

Misalnya $P=5x^7+2x-9$, $Q=-3x^4+8$. Tanpa ekspansi, kita tahu derajat 11 dan koefisien utama -15. Ekspansi dapat dipakai untuk menentukan suku lain, tetapi tidak diperlukan apabila soal hanya meminta derajat.

**Kasus batas:** jika $P=0$ maka $PQ=0$; derajat hasil tidak ditentukan oleh definisi derajat nol pada bab sebelumnya. Jika $P$ konstanta tak nol, derajat $P=0$; mengalikan dengan konstanta itu mempertahankan derajat $Q$. Tidak boleh membagi dengan koefisien nol.

##### Kasus derajat total beberapa peubah

Batas atas derajat total hasil kali mudah: derajat monomial $MN$ adalah jumlah derajat $M,N$, karena setiap eksponen per peubah dijumlahkan. Tidak ada hasil kali yang melebihi $m+n$. Namun ada beberapa monomial yang dapat mencapai derajat total itu; apakah semuanya bisa saling membatalkan? Kita perlu alasan tambahan.

Untuk peubah yang sudah ditentukan urutannya, urutkan setiap daftar eksponen menurut dua aturan: (1) derajat total lebih besar didahulukan, (2) jika derajat total sama, lihat eksponen peubah pertama, lalu kedua, dan seterusnya; pada posisi pertama yang berbeda, nilai lebih besar didahulukan. Bilangan eksponen tidak diubah oleh pilihan urutan ini; kita hanya memilih satu suku tertinggi secara konsisten.

Contoh dalam urutan $x,y$: di antara $x^3y$ dan $x^2y^2$, kedua derajat 4. Kita memilih $x^3y$ karena eksponen pertama 3 lebih besar dari 2.

Sifat urutan itu: menambahkan daftar eksponen yang sama pada dua daftar yang terurut tidak mengubah urutannya. Jika tadinya derajat total berbeda, penambahan yang sama mempertahankan selisih derajat. Jika tadinya derajat sama, semua koordinat sebelum perbedaan pertama tetap sama dan pada koordinat berbeda selisihnya tetap. Jadi sifat itu terbukti.

Pilih suku tertinggi masing-masing faktor dengan aturan ini. Hasil kali keduanya lebih tinggi dalam urutan tersebut dibandingkan hasil kali yang salah satu sukunya lebih kecil. Alasannya, ganti suku yang lebih kecil dengan tertinggi meningkatkan daftar jumlah eksponen menurut sifat tadi; apabila keduanya lebih kecil, lakukan dua penggantian. Akibatnya tidak ada pasangan lain yang memberikan daftar eksponen tertinggi yang sama. Koefisien hasil kali tersebut tak nol, sehingga setidaknya satu monomial berderajat total $m+n$ bertahan. Teorema derajat produk juga berlaku untuk derajat total beberapa peubah.

##### Akibat penting: produk nol

Dari teorema, produk dua polinomial real tak nol tidak mungkin nol sebagai polinomial. Dengan kata lain, jika $PQ$ adalah polinomial nol, setidaknya salah satu faktor adalah polinomial nol. Ini **berbeda** dari pernyataan tentang suatu nilai $x$. Misal $(x-2)(x+3)$ bukan polinomial nol, tetapi hasilnya bernilai nol untuk $x=2$ dan $x=-3$.

Untuk setiap nilai tertentu yang terdefinisi, jika $P(x)Q(x)=0$, maka $P(x)=0$ atau $Q(x)=0$ (hukum hasil kali nol pada real; jika satu faktor tak nol, kalikan kedua sisi dengan inversnya). Inilah salah satu dasar menyelesaikan persamaan melalui faktorisasi kelak di Bab 3.2/4. 

Ingat contoh dari bab sebelumnya $1/(x^2+1)$. Andaikan ia identik dengan suatu polinomial $P(x)$ pada seluruh real. Maka $(x^2+1)P(x)=1$ pada seluruh real. Sebagai polinomial formal, hasil kali dengan $P$ tak nol tidak dapat memiliki derajat nol. Untuk menyimpulkan ketidaksamaan sebagai fungsi, kita masih membutuhkan fakta bahwa dua polinomial yang sama nilainya pada semua real mempunyai koefisien identik (kelak dibuktikan dari sifat akar). Kita telah membuktikan batas formal, bukan mengandaikan teorema kesamaan fungsi tanpa menyatakan premisnya.

Kredit: R2 hlm. 215–217 memperkenalkan derajat dan §4.6 mengajarkan ekspansi; pembuktian sifat derajat dan hasil kali nol formal adalah pengembangan orisinal. Hukum real yang mendasari telah dibuktikan/ditetapkan di Bab 2.1.

#### 8. Membaca perintah operasi campuran dan memeriksa pekerjaan

Ketika soal meminta “tambahkan polinomial $A$ kepada $B$”, operasinya $B+A$ (komutatif). Ketika soal meminta “kurangkan $A$ dari $B$”, operasinya **$B-A$**, bukan $A-B$. Perkalian juga sering diungkapkan dalam kalimat: “tambahkan tiga kali $U$ kepada lima kali $V$” menjadi $5V+3U$. Tulis kelompok secara eksplisit sebelum membuka.

**Contoh 1:** Kurangkan $7x^2-4x+9$ dari $2x^2+6x-3$.

```math
\begin{aligned}
&(2x^2+6x-3)-(7x^2-4x+9)\\
&=2x^2+6x-3-7x^2+4x-9\\
&=-5x^2+10x-12.
\end{aligned}
```

**Contoh 2:** Tambahkan empat kali $2a^2-3a+1$ kepada negatif tiga kali $a^2+2a-5$.

```math
-3(a^2+2a-5)+4(2a^2-3a+1)
=-3a^2-6a+15+8a^2-12a+4
=5a^2-18a+19.
```

**Contoh 3:** $2(x-3)(x+5)-(x^2-4x+1)$.

```math
\begin{aligned}
2(x^2+2x-15)-(x^2-4x+1)
&=2x^2+4x-30-x^2+4x-1\\
&=x^2+8x-31.
\end{aligned}
```

Perkalian faktor dilakukan dahulu, pengurangan seluruh kelompok dilakukan setelah itu. Memulai dengan mencoret $x$ dari dua faktor adalah salah; penjumlahan suku sejenis baru dapat dilakukan pada bentuk jumlah hasil kali yang sah.

##### Pemeriksaan mandiri

1. Catat bentuk faktor dan domain, bukan hanya huruf. Jangan menghilangkan syarat pembagi atau pangkat negatif.
2. Tentukan banyak suku pada setiap faktor. Sediakan kisi $m$ baris dan $n$ kolom, atau susun satu monomial kali setiap kelompok.
3. Isi semua pasangan; koefisien bertanda tetap ikut. Jika ada faktor di depan seluruh ekspresi, distributif berlaku ke seluruh hasil kali.
4. Kelompokkan daftar eksponen yang sama. Tambahkan koefisien, jangan mengalikan lagi.
5. Urutkan, buang suku nol. Gunakan teorema derajat ketika kedua faktor tidak nol. Untuk jumlah dua produk, mungkin terjadi pembatalan, jadi teorema derajat produk hanya berlaku pada masing-masing produk sebelum penjumlahan.
6. Periksa melalui nilai khusus yang nyaman, misalnya $x=0$ atau $x=1$, bila masuk domain. $x=0$ memeriksa suku konstan; $x=1$ memeriksa jumlah koefisien. Kedua uji itu **bukan** bukti identitas umum. Pembuktian tetap berasal dari distribusi dan penggabungan.

Sebagai contoh uji, $(3x-8)(2x+5)$ pada $x=0$ memberi $-40$; pada $x=1$ memberi $(-5)(7)=-35$. Bentuk $6x^2-x-40$ menghasilkan -40 dan -35. Derajat 2 juga cocok. Jika seseorang menulis $6x^2-2x-40$, uji kedua memberi -36 sehingga terdapat kesalahan koefisien. Jika jawaban lain lolos keduanya, belum tentu benar: $x^2-x$ bernilai nol di kedua titik. Pemeriksaan itu membantu menemukan kesalahan; distribusi lengkap membuktikan identitas.

##### Koneksi dengan model

Untuk sebuah kebun persegi panjang, lebar $x+4$ meter dan panjang $2x+3$ meter. Agar model masuk akal, misalkan $x\ge0$. Luas $A=(x+4)(2x+3)=2x^2+11x+12$ meter persegi. Jika dua perluasan lahan yang sama dilakukan, jangan mengalikan luas dengan luas lain; jumlahkan luas atau gunakan faktor 2 sesuai besaran yang dimodelkan. Unit dan domain model bukan sekadar dekorasi. 

Kredit: R2 §4.6.11–4.6.14 hlm. 233–239 menuntut penambahan/pengurangan lisan dan review dari bab sebelumnya; model serta pemeriksaan di sini orisinal.

#### 9. Latihan bertingkat
Kerjakan semua kelompok secara bertahap. Untuk soal produk tulis seluruh hasil kali sementara atau isi kisi, lalu kelompokkan. Pada soal dengan domain, pertahankan syarat asal. Jangan melewatkan soal bahasa karena memahami urutan pengurangan sama pentingnya dengan operasi itu sendiri.

##### A. Monomial, koefisien bertanda dan distribusi satu faktor

1. Sederhanakan $-11x^{3}y^{2}\cdot 7xy^{5}$.
2. Sederhanakan $13a^{4}b^{2}\cdot\left(-2a^{3}c\right)$.
3. Sederhanakan $\frac{5}{8}r^{4}s\cdot \frac{-12}{25}r^{2}s^{5}$.
4. Sederhanakan $12\left(x+13\right)$.
5. Sederhanakan $7\left(y+12\right)$.
6. Sederhanakan $5\left(r-14\right)$.
7. Sederhanakan $3\left(11x-7\right)$.
8. Sederhanakan $4\left(9m+11\right)$.
9. Sederhanakan $9\left(6t-13\right)$.
10. Sederhanakan $-11\left(a+4\right)$.
11. Sederhanakan $-7\left(b+12\right)$.
12. Sederhanakan $-8\left(x-3\right)$.
13. Sederhanakan $-3\left(k-13\right)$.
14. Sederhanakan $-9\left(7a+2\right)$.
15. Sederhanakan $-6\left(11y-7\right)$.
16. Sederhanakan $12\left(9-4x\right)$.
17. Sederhanakan $x\left(x+13\right)$.
18. Sederhanakan $y\left(y-12\right)$.
19. Sederhanakan $\left(m-9\right)m$.
20. Sederhanakan $k\left(k+17\right)$.
21. Sederhanakan $-7m\left(2m-11\right)$.
22. Sederhanakan $6x\left(5x-9\right)$.
23. Sederhanakan $-3a\left(4a+7\right)$.
24. Sederhanakan $12b\left(b-5\right)$.
25. Sederhanakan $\left(r^{2}-6s+3\right)\cdot\left(-4r\right)$.
26. Sederhanakan $4x^{3}\left(7x^{5}-2x^{2}+13\right)$.
27. Sederhanakan $-2y^{4}\left(3y^{3}+y^{2}-5y+1\right)$.
28. Sederhanakan $3a^{4}\left(9a^{3}-4a^{2}+2a-7\right)$.
29. Sederhanakan $-5b^{2}\left(6b^{4}+2b-9\right)$.
30. Sederhanakan $6x^{2}y^{3}\left(5x^{2}y-8y^{2}+3\right)$.
31. Sederhanakan $7a^{3}bc\left(2ab^{4}-5c^{2}+4b\right)$.
32. Sederhanakan $\left(8x^{2}y+5z\right)\cdot 3xy^{2}$.
33. Sederhanakan $2mn\left(4m^{2}n^{3}-m+n^{0}\right)$ (peubah berpangkat nol eksplisit tidak nol).
34. Sederhanakan $\left(4q^{3}s^{0}+3s\right)\cdot\left(-2q^{2}s\right)$ (peubah berpangkat nol eksplisit tidak nol).
35. Sederhanakan $3{,}24\left(1{,}25x^{3}-2{,}75x^{2}y\right)$.
36. Sederhanakan $-2{,}8\left(4{,}15r^{2}+1{,}6rs\right)$.
37. Sederhanakan $\frac{3}{7}x^{3}\left(14x^{2}-\frac{21}{5}x+\frac{7}{3}\right)$.
38. Sederhanakan $\frac{-5}{12}a^{2}\left(18a^{4}-9b^{2}+24\right)$.
39. Sederhanakan $3b^{4}x^{2}\left(5bx+13\right)$.
40. Sederhanakan $-2a^{3}b^{2}\left(5a^{4}b^{3}-3ab^{4}+b^{2}-2b+7\right)$.
41. Sederhanakan $0\left(12x^{3}-4x+3\right)$.

##### B. Tanda plus dan minus di depan kelompok

42. Sederhanakan $+\left(7x-13\right)$.
43. Sederhanakan $+\left(3a^{2}-8a+11\right)$.
44. Sederhanakan $-\left(4x+7y\right)$.
45. Sederhanakan $-\left(12m-9n\right)$.
46. Sederhanakan $-\left(-4s^{2}-6s+7\right)$.
47. Sederhanakan $-\left(8u^{3}-5u^{2}+2u-9\right)$.
48. Sederhanakan $--\left(3r^{2}-7r+4\right)$.
49. Sederhanakan $+\left(3x^{2}y-2xy^{2}+9\right)$.
50. Sederhanakan $-\left(-4a^{3}b+2ab^{3}-11\right)$.
51. Sederhanakan $-\left(5x+3\right)-\left(-6x+7\right)$.
52. Sederhanakan $-1\left(3p^{2}+8p-4\right)$.
53. Sederhanakan $+1\left(-8p+5q-3\right)$.

##### C. Dua binomial dan perluasan kisi

54. Sederhanakan $\left(x+8\right)\left(x+13\right)$.
55. Sederhanakan $\left(a+9\right)\left(a+14\right)$.
56. Sederhanakan $\left(m-8\right)\left(m-13\right)$.
57. Sederhanakan $\left(r-11\right)\left(r+6\right)$.
58. Sederhanakan $\left(t+13\right)\left(t-7\right)$.
59. Sederhanakan $\left(u-4\right)\left(u+15\right)$.
60. Sederhanakan $\left(2x+7\right)\left(x+9\right)$.
61. Sederhanakan $\left(3a-4\right)\left(5a-9\right)$.
62. Sederhanakan $\left(6y+13\right)\left(4y-7\right)$.
63. Sederhanakan $\left(9t-7\right)\left(2t+11\right)$.
64. Sederhanakan $\left(5-x\right)\left(3+x\right)$.
65. Sederhanakan $\left(8+a\right)\left(9-a\right)$.
66. Sederhanakan $\left(u+v\right)\left(4u-7v\right)$.
67. Sederhanakan $\left(3x-y\right)\left(5x+6y\right)$.
68. Sederhanakan $\left(9s+2t\right)\left(4s-7t\right)$.
69. Sederhanakan $\left(x^{2}+8\right)\left(x-7\right)$.
70. Sederhanakan $\left(y^{3}-4\right)\left(y+6\right)$.
71. Sederhanakan $\left(7x^{2}-3\right)\left(5x^{2}+9\right)$.
72. Sederhanakan $\left(5a^{2}+2b\right)\left(3ab^{2}-4a\right)$.
73. Sederhanakan $\left(3x^{3}y+7x\right)\left(2x^{2}y^{3}-6y\right)$.
74. Sederhanakan $\left(2x^{2}y^{3}-8xy^{2}\right)\left(3x^{3}y-2x^{2}y^{2}\right)$.
75. Sederhanakan $\left(\frac{3}{4}x-\frac{7}{9}\right)\left(\frac{8}{3}x+\frac{9}{7}\right)$.
76. Sederhanakan $\left(1{,}25a+0{,}8\right)\left(3{,}2a-1{,}5\right)$.
77. Sederhanakan $\left(x+2\right)\left(x^{2}+4x+7\right)$.
78. Sederhanakan $\left(y-4\right)\left(3y^{3}-y^{2}+2y-7\right)$.
79. Sederhanakan $\left(3a-8\right)\left(4a^{2}+6a+11\right)$.
80. Sederhanakan $\left(7x^{2}+3\right)\left(2x^{4}-5x^{2}+4x+1\right)$.
81. Sederhanakan $\left(x+3y\right)\left(4x^{2}-7xy+2y^{2}\right)$.
82. Sederhanakan $\left(4a+b\right)\left(3a^{2}-5a^{2}b+b+9\right)$.
83. Sederhanakan $\left(x^{2}-3x+7\right)\left(2x^{2}+x-8\right)$.
84. Sederhanakan $\left(2u^{2}-5uv+3v^{2}\right)\left(u^{2}+uv-4v^{2}\right)$.
85. Sederhanakan $\left(5ab-2a^{2}+9\right)\left(3a^{2}b-4ab^{2}-7\right)$.
86. Sederhanakan $\left(x^{4}+2x^{2}-3\right)\left(x^{3}-x+1\right)$.
87. Sederhanakan $\left(k-5\right)\left(k+5\right)$.
88. Sederhanakan $\left(x^{3}+4x+1\right)\left(x^{2}+2\right)$.
89. Sederhanakan $\left(8a^{2}+2\right)\left(3a^{5}-4a^{3}-2a+7\right)$.

##### D. Lebih dari dua faktor, kuadrat dan kubik

90. Sederhanakan $7\left(x-8\right)\left(x-2\right)$.
91. Sederhanakan $-4\left(a+3\right)\left(a-9\right)$.
92. Sederhanakan $a\left(a-7\right)\left(a+12\right)$.
93. Sederhanakan $x\left(x+8\right)\left(x-6\right)$.
94. Sederhanakan $-3x^{2}\left(x+11\right)\left(x+4\right)$.
95. Sederhanakan $y^{4}\left(y-5\right)\left(y-9\right)$.
96. Sederhanakan $6a^{3}\left(a+8\right)\left(a-7\right)$.
97. Sederhanakan $-7y^{5}\left(y+4\right)\left(y+11\right)$.
98. Sederhanakan $a^{2}b^{3}\left(a^{3}-5b\right)\left(2a+b^{4}\right)$.
99. Sederhanakan $-4x^{3}y^{2}\left(3x^{2}y-7\right)\left(5xy+2\right)$.
100. Sederhanakan $\left(x-7\right)^{2}$.
101. Sederhanakan $\left(x+11\right)^{2}$.
102. Sederhanakan $\left(a-12\right)^{2}$.
103. Sederhanakan $\left(a+8\right)^{2}$.
104. Sederhanakan $-\left(4x-7\right)^{2}$.
105. Sederhanakan $-\left(5t+9\right)^{2}$.
106. Sederhanakan $\left(-\left(2r-5\right)\right)^{2}$.
107. Sederhanakan $\left(3x^{2}-2y\right)^{2}$.
108. Sederhanakan $\left(x-4\right)^{3}$.
109. Sederhanakan $\left(2t+3\right)^{3}$.
110. Sederhanakan $\left(x^{2}+2x-5\right)^{2}$.
111. Sederhanakan $\left(a+3b\right)\left(a-2b\right)\left(2a+5b\right)$.
112. Sederhanakan $\left(x+2\right)\left(x-5\right)\left(x+7\right)$.
113. Sederhanakan $-2\left(x+3\right)^{2}\left(x-1\right)$.

##### E. Campuran tambah/kurang dan terjemahan perintah

114. Sederhanakan $8x^{2}-3x+7+5x^{2}-9x+2$.
115. Sederhanakan $-4x^{3}-5x^{2}+9x-5+8x^{3}+4x^{2}-12x-6$.
116. Sederhanakan $-6x-9xy+5y^{2}+-3x+2xy-8y^{2}$.
117. Sederhanakan $7a^{2}-5a+4-9a^{2}+7a-3$.
118. Sederhanakan $8x^{2}-6x-11+x^{2}-7x+5$.
119. Sederhanakan $7x^{3}-4x^{2}+13+2x^{3}-6$.
120. Sederhanakan $5a^{2}b-4ab+7ab^{2}+3ab^{2}-6ab$.
121. Sederhanakan $9x^{2}-2x+4x^{2}-8x-3+7x^{2}-5x+9$.
122. Sederhanakan $7a^{3}-4a-31+3a^{3}-6a^{2}+5a-9a+2a^{3}+12$.
123. Sederhanakan $5xy-18-\left(8xy+7\right)$.
124. Sederhanakan $4\left(x-5\right)+9\left(x+3\right)$.
125. Sederhanakan $3\left(x+7\right)\left(x-5\right)-\left(2x^{2}-9x+4\right)$.
126. Sederhanakan $r^{2}-4-\left(r^{2}-4\right)$.
127. Sederhanakan $-\left(3u-8\right)\left(2u+7\right)+4u$.
128. Tambahkan $7x-15$ kepada $12x+3$.
129. Tambahkan $4y^2-7y+6$ kepada $-10y^2+8y-9$.
130. Tambahkan negatif tiga kali $(x^2-8)$ kepada enam kali $(x^2+2x-5)$.
131. Tambahkan lima kali $(7x-3)$ kepada empat kali $(2x+9)$.
132. Tambahkan enam kali $-4x+7$ kepada delapan kali $3x-5$.
133. Tambahkan negatif lima kali $(8x-3)$ kepada negatif tiga kali $(-6x+4)$.
134. Kurangkan $8x^2-7x+3$ dari $5x^2+4x-11$.
135. Kurangkan $a^2-25$ dari ekspresi itu sendiri.
136. Kurangkan dua kali $(a+7)$ dari $(a-2)(3a+4)$.

##### F. Review, derajat, domain dan penalaran

137. Sederhanakan $\left(\dfrac{24r^3s^7}{8rs^2}\right)^3$, $r,s\ne0$.
138. Nyatakan $7.420.000$ dalam notasi ilmiah.
139. Berapa banyak kelompok $6a^2x^3$ di dalam $-30a^5x^7$ secara aljabar, jika $a,x\ne0$?
140. Tentukan derajat total dan koefisien $7xy^4-3x^6y+8x^2y^3$.
141. Tanpa ekspansi, tentukan derajat dan koefisien utama $(7x^8-3x+4)(-2x^5+9)$.
142. Apakah derajat $P+Q$ selalu $\deg P+\deg Q$? Berikan alasan dan noncontoh.
143. Apakah FOIL empat produk lengkap untuk $(a+b+c)(d+e)$?
144. Jelaskan mengapa $-(x-8)^2$ tidak sama dengan $(-(x-8))^2$.
145. Tentukan derajat total $(3a^4b^2-2a^3b^3)(5a^2b^7-3)$ tanpa ekspansi.
146. Jika $(P Q)=0$ sebagai polinomial formal dengan koefisien real, buktikan salah satu faktor harus nol.
147. Buktikan mengapa dua titik evaluasi sama tidak membuktikan identitas polinomial.
148. Tentukan koefisien $x^3$ pada $(4x^3-2x^2+5)(2x^2+7x-3)$ tanpa ekspansi lengkap.
149. Tentukan luas persegi panjang dengan panjang $3x+5$ dan lebar $x+7$ meter, $x\ge0$.
150. Jika $s\ne0$, sederhanakan $(5r^2s^0)(-3rs+4s^2)$; apakah syarat hilang?
151. Sederhanakan $4\left(8x-3\right)-3\left(5x+7\right)+2x-9$.

#### 10. Pembahasan latihan
Periksa setiap pasangan suku dan koefisien, bukan hanya bentuk akhir. Jika bentuk sementara sudah sama dengan hasil terurut, jawaban langsung menunjukkan produk tereduksi. Pada pengelompokan, tiap bagian variabel diikuti daftar koefisien dan jumlahnya.

##### A. Monomial, koefisien bertanda dan distribusi satu faktor

1. Hasil $-77x^{4}y^{7}$.
2. Hasil $-26a^{7}b^{2}c$.
3. Hasil $-\frac{3}{10}r^{6}s^{6}$.
4. Hasil $12x+156$.
5. Hasil $7y+84$.
6. Hasil $5r-70$.
7. Hasil $33x-21$.
8. Hasil $36m+44$.
9. Hasil $54t-117$.
10. Hasil $-11a-44$.
11. Hasil $-7b-84$.
12. Hasil $-8x+24$.
13. Hasil $-3k+39$.
14. Hasil $-63a-18$.
15. Hasil $-66y+42$.
16. Produk terdistribusi: $108-48x$. Hasil $-48x+108$.
17. Hasil $x^{2}+13x$.
18. Hasil $y^{2}-12y$.
19. Hasil $m^{2}-9m$.
20. Hasil $k^{2}+17k$.
21. Hasil $-14m^{2}+77m$.
22. Hasil $30x^{2}-54x$.
23. Hasil $-12a^{2}-21a$.
24. Hasil $12b^{2}-60b$.
25. Hasil $-4r^{3}+24rs-12r$.
26. Hasil $28x^{8}-8x^{5}+52x^{3}$.
27. Hasil $-6y^{7}-2y^{6}+10y^{5}-2y^{4}$.
28. Hasil $27a^{7}-12a^{6}+6a^{5}-21a^{4}$.
29. Hasil $-30b^{6}-10b^{3}+45b^{2}$.
30. Hasil $30x^{4}y^{4}-48x^{2}y^{5}+18x^{2}y^{3}$.
31. Hasil $14a^{4}b^{5}c-35a^{3}bc^{3}+28a^{3}b^{2}c$.
32. Hasil $24x^{3}y^{3}+15xy^{2}z$.
33. Hasil $8m^{3}n^{4}-2m^{2}n+2mn$. Syarat peubah berpangkat nol eksplisit tetap berlaku.
34. Hasil $-8q^{5}s-6q^{2}s^{2}$. Syarat peubah berpangkat nol eksplisit tetap berlaku.
35. Hasil $\frac{81}{20}x^{3}-\frac{891}{100}x^{2}y$.
36. Hasil $-\frac{581}{50}r^{2}-\frac{112}{25}rs$.
37. Hasil $6x^{5}-\frac{9}{5}x^{4}+x^{3}$.
38. Hasil $-\frac{15}{2}a^{6}+\frac{15}{4}a^{2}b^{2}-10a^{2}$.
39. Hasil $15b^{5}x^{3}+39b^{4}x^{2}$.
40. Hasil $-10a^{7}b^{5}+6a^{4}b^{6}-2a^{3}b^{4}+4a^{3}b^{3}-14a^{3}b^{2}$.
41. Hasil $0$.

##### B. Tanda plus dan minus di depan kelompok

42. Hasil $7x-13$.
43. Hasil $3a^{2}-8a+11$.
44. Hasil $-4x-7y$.
45. Hasil $-12m+9n$.
46. Hasil $4s^{2}+6s-7$.
47. Hasil $-8u^{3}+5u^{2}-2u+9$.
48. Hasil $3r^{2}-7r+4$.
49. Hasil $3x^{2}y-2xy^{2}+9$.
50. Hasil $4a^{3}b-2ab^{3}+11$.
51. Produk terdistribusi: $-5x-3+6x-7$. Kelompok koefisien: $x: -5+6=1;\quad 1: -3-7=-10$. Hasil $x-10$.
52. Hasil $-3p^{2}-8p+4$.
53. Hasil $-8p+5q-3$.

##### C. Dua binomial dan perluasan kisi

54. Produk terdistribusi: $x^{2}+13x+8x+104$. Kelompok koefisien: $x: 13+8=21$. Hasil $x^{2}+21x+104$.
55. Produk terdistribusi: $a^{2}+14a+9a+126$. Kelompok koefisien: $a: 14+9=23$. Hasil $a^{2}+23a+126$.
56. Produk terdistribusi: $m^{2}-13m-8m+104$. Kelompok koefisien: $m: -13-8=-21$. Hasil $m^{2}-21m+104$.
57. Produk terdistribusi: $r^{2}+6r-11r-66$. Kelompok koefisien: $r: 6-11=-5$. Hasil $r^{2}-5r-66$.
58. Produk terdistribusi: $t^{2}-7t+13t-91$. Kelompok koefisien: $t: -7+13=6$. Hasil $t^{2}+6t-91$.
59. Produk terdistribusi: $u^{2}+15u-4u-60$. Kelompok koefisien: $u: 15-4=11$. Hasil $u^{2}+11u-60$.
60. Produk terdistribusi: $2x^{2}+18x+7x+63$. Kelompok koefisien: $x: 18+7=25$. Hasil $2x^{2}+25x+63$.
61. Produk terdistribusi: $15a^{2}-27a-20a+36$. Kelompok koefisien: $a: -27-20=-47$. Hasil $15a^{2}-47a+36$.
62. Produk terdistribusi: $24y^{2}-42y+52y-91$. Kelompok koefisien: $y: -42+52=10$. Hasil $24y^{2}+10y-91$.
63. Produk terdistribusi: $18t^{2}+99t-14t-77$. Kelompok koefisien: $t: 99-14=85$. Hasil $18t^{2}+85t-77$.
64. Produk terdistribusi: $15+5x-3x-x^{2}$. Kelompok koefisien: $x: 5-3=2$. Hasil $-x^{2}+2x+15$.
65. Produk terdistribusi: $72-8a+9a-a^{2}$. Kelompok koefisien: $a: -8+9=1$. Hasil $-a^{2}+a+72$.
66. Produk terdistribusi: $4u^{2}-7uv+4uv-7v^{2}$. Kelompok koefisien: $uv: -7+4=-3$. Hasil $4u^{2}-3uv-7v^{2}$.
67. Produk terdistribusi: $15x^{2}+18xy-5xy-6y^{2}$. Kelompok koefisien: $xy: 18-5=13$. Hasil $15x^{2}+13xy-6y^{2}$.
68. Produk terdistribusi: $36s^{2}-63st+8st-14t^{2}$. Kelompok koefisien: $st: -63+8=-55$. Hasil $36s^{2}-55st-14t^{2}$.
69. Hasil $x^{3}-7x^{2}+8x-56$.
70. Hasil $y^{4}+6y^{3}-4y-24$.
71. Produk terdistribusi: $35x^{4}+63x^{2}-15x^{2}-27$. Kelompok koefisien: $x^{2}: 63-15=48$. Hasil $35x^{4}+48x^{2}-27$.
72. Produk terdistribusi: $15a^{3}b^{2}-20a^{3}+6ab^{3}-8ab$. Hasil $15a^{3}b^{2}+6ab^{3}-20a^{3}-8ab$.
73. Produk terdistribusi: $6x^{5}y^{4}-18x^{3}y^{2}+14x^{3}y^{3}-42xy$. Hasil $6x^{5}y^{4}+14x^{3}y^{3}-18x^{3}y^{2}-42xy$.
74. Hasil $6x^{5}y^{4}-4x^{4}y^{5}-24x^{4}y^{3}+16x^{3}y^{4}$.
75. Produk terdistribusi: $2x^{2}+\frac{27}{28}x-\frac{56}{27}x-1$. Kelompok koefisien: $x: \frac{27}{28}-\frac{56}{27}=- \frac{839}{756}$. Hasil $2x^{2}-\frac{839}{756}x-1$.
76. Produk terdistribusi: $4a^{2}-\frac{15}{8}a+\frac{64}{25}a-\frac{6}{5}$. Kelompok koefisien: $a: -\frac{15}{8}+\frac{64}{25}=\frac{137}{200}$. Hasil $4a^{2}+\frac{137}{200}a-\frac{6}{5}$.
77. Produk terdistribusi: $x^{3}+4x^{2}+7x+2x^{2}+8x+14$. Kelompok koefisien: $x^{2}: 4+2=6;\quad x: 7+8=15$. Hasil $x^{3}+6x^{2}+15x+14$.
78. Produk terdistribusi: $3y^{4}-y^{3}+2y^{2}-7y-12y^{3}+4y^{2}-8y+28$. Kelompok koefisien: $y^{3}: -1-12=-13;\quad y^{2}: 2+4=6;\quad y: -7-8=-15$. Hasil $3y^{4}-13y^{3}+6y^{2}-15y+28$.
79. Produk terdistribusi: $12a^{3}+18a^{2}+33a-32a^{2}-48a-88$. Kelompok koefisien: $a^{2}: 18-32=-14;\quad a: 33-48=-15$. Hasil $12a^{3}-14a^{2}-15a-88$.
80. Produk terdistribusi: $14x^{6}-35x^{4}+28x^{3}+7x^{2}+6x^{4}-15x^{2}+12x+3$. Kelompok koefisien: $x^{4}: -35+6=-29;\quad x^{2}: 7-15=-8$. Hasil $14x^{6}-29x^{4}+28x^{3}-8x^{2}+12x+3$.
81. Produk terdistribusi: $4x^{3}-7x^{2}y+2xy^{2}+12x^{2}y-21xy^{2}+6y^{3}$. Kelompok koefisien: $x^{2}y: -7+12=5;\quad xy^{2}: 2-21=-19$. Hasil $4x^{3}+5x^{2}y-19xy^{2}+6y^{3}$.
82. Produk terdistribusi: $12a^{3}-20a^{3}b+4ab+36a+3a^{2}b-5a^{2}b^{2}+b^{2}+9b$. Hasil $-20a^{3}b-5a^{2}b^{2}+12a^{3}+3a^{2}b+4ab+b^{2}+36a+9b$.
83. Produk terdistribusi: $2x^{4}+x^{3}-8x^{2}-6x^{3}-3x^{2}+24x+14x^{2}+7x-56$. Kelompok koefisien: $x^{3}: 1-6=-5;\quad x^{2}: -8-3+14=3;\quad x: 24+7=31$. Hasil $2x^{4}-5x^{3}+3x^{2}+31x-56$.
84. Produk terdistribusi: $2u^{4}+2u^{3}v-8u^{2}v^{2}-5u^{3}v-5u^{2}v^{2}+20uv^{3}+3u^{2}v^{2}+3uv^{3}-12v^{4}$. Kelompok koefisien: $u^{3}v: 2-5=-3;\quad u^{2}v^{2}: -8-5+3=-10;\quad uv^{3}: 20+3=23$. Hasil $2u^{4}-3u^{3}v-10u^{2}v^{2}+23uv^{3}-12v^{4}$.
85. Produk terdistribusi: $15a^{3}b^{2}-20a^{2}b^{3}-35ab-6a^{4}b+8a^{3}b^{2}+14a^{2}+27a^{2}b-36ab^{2}-63$. Kelompok koefisien: $a^{3}b^{2}: 15+8=23$. Hasil $-6a^{4}b+23a^{3}b^{2}-20a^{2}b^{3}+27a^{2}b-36ab^{2}+14a^{2}-35ab-63$.
86. Produk terdistribusi: $x^{7}-x^{5}+x^{4}+2x^{5}-2x^{3}+2x^{2}-3x^{3}+3x-3$. Kelompok koefisien: $x^{5}: -1+2=1;\quad x^{3}: -2-3=-5$. Hasil $x^{7}+x^{5}+x^{4}-5x^{3}+2x^{2}+3x-3$.
87. Produk terdistribusi: $k^{2}+5k-5k-25$. Kelompok koefisien: $k: 5-5=0$. Hasil $k^{2}-25$.
88. Produk terdistribusi: $x^{5}+2x^{3}+4x^{3}+8x+x^{2}+2$. Kelompok koefisien: $x^{3}: 2+4=6$. Hasil $x^{5}+6x^{3}+x^{2}+8x+2$.
89. Produk terdistribusi: $24a^{7}-32a^{5}-16a^{3}+56a^{2}+6a^{5}-8a^{3}-4a+14$. Kelompok koefisien: $a^{5}: -32+6=-26;\quad a^{3}: -16-8=-24$. Hasil $24a^{7}-26a^{5}-24a^{3}+56a^{2}-4a+14$.

##### D. Lebih dari dua faktor, kuadrat dan kubik

90. Produk terdistribusi: $7x^{2}-14x-56x+112$. Kelompok koefisien: $x: -14-56=-70$. Hasil $7x^{2}-70x+112$.
91. Produk terdistribusi: $-4a^{2}+36a-12a+108$. Kelompok koefisien: $a: 36-12=24$. Hasil $-4a^{2}+24a+108$.
92. Produk terdistribusi: $a^{3}+12a^{2}-7a^{2}-84a$. Kelompok koefisien: $a^{2}: 12-7=5$. Hasil $a^{3}+5a^{2}-84a$.
93. Produk terdistribusi: $x^{3}-6x^{2}+8x^{2}-48x$. Kelompok koefisien: $x^{2}: -6+8=2$. Hasil $x^{3}+2x^{2}-48x$.
94. Produk terdistribusi: $-3x^{4}-12x^{3}-33x^{3}-132x^{2}$. Kelompok koefisien: $x^{3}: -12-33=-45$. Hasil $-3x^{4}-45x^{3}-132x^{2}$.
95. Produk terdistribusi: $y^{6}-9y^{5}-5y^{5}+45y^{4}$. Kelompok koefisien: $y^{5}: -9-5=-14$. Hasil $y^{6}-14y^{5}+45y^{4}$.
96. Produk terdistribusi: $6a^{5}-42a^{4}+48a^{4}-336a^{3}$. Kelompok koefisien: $a^{4}: -42+48=6$. Hasil $6a^{5}+6a^{4}-336a^{3}$.
97. Produk terdistribusi: $-7y^{7}-77y^{6}-28y^{6}-308y^{5}$. Kelompok koefisien: $y^{6}: -77-28=-105$. Hasil $-7y^{7}-105y^{6}-308y^{5}$.
98. Produk terdistribusi: $2a^{6}b^{3}+a^{5}b^{7}-10a^{3}b^{4}-5a^{2}b^{8}$. Hasil $a^{5}b^{7}-5a^{2}b^{8}+2a^{6}b^{3}-10a^{3}b^{4}$.
99. Hasil $-60x^{6}y^{4}-24x^{5}y^{3}+140x^{4}y^{3}+56x^{3}y^{2}$.
100. Produk terdistribusi: $x^{2}-7x-7x+49$. Kelompok koefisien: $x: -7-7=-14$. Hasil $x^{2}-14x+49$.
101. Produk terdistribusi: $x^{2}+11x+11x+121$. Kelompok koefisien: $x: 11+11=22$. Hasil $x^{2}+22x+121$.
102. Produk terdistribusi: $a^{2}-12a-12a+144$. Kelompok koefisien: $a: -12-12=-24$. Hasil $a^{2}-24a+144$.
103. Produk terdistribusi: $a^{2}+8a+8a+64$. Kelompok koefisien: $a: 8+8=16$. Hasil $a^{2}+16a+64$.
104. Produk terdistribusi: $-16x^{2}+28x+28x-49$. Kelompok koefisien: $x: 28+28=56$. Hasil $-16x^{2}+56x-49$.
105. Produk terdistribusi: $-25t^{2}-45t-45t-81$. Kelompok koefisien: $t: -45-45=-90$. Hasil $-25t^{2}-90t-81$.
106. Produk terdistribusi: $4r^{2}-10r-10r+25$. Kelompok koefisien: $r: -10-10=-20$. Hasil $4r^{2}-20r+25$.
107. Produk terdistribusi: $9x^{4}-6x^{2}y-6x^{2}y+4y^{2}$. Kelompok koefisien: $x^{2}y: -6-6=-12$. Hasil $9x^{4}-12x^{2}y+4y^{2}$.
108. Produk terdistribusi: $x^{3}-4x^{2}-4x^{2}+16x-4x^{2}+16x+16x-64$. Kelompok koefisien: $x^{2}: -4-4-4=-12;\quad x: 16+16+16=48$. Hasil $x^{3}-12x^{2}+48x-64$.
109. Produk terdistribusi: $8t^{3}+12t^{2}+12t^{2}+18t+12t^{2}+18t+18t+27$. Kelompok koefisien: $t^{2}: 12+12+12=36;\quad t: 18+18+18=54$. Hasil $8t^{3}+36t^{2}+54t+27$.
110. Produk terdistribusi: $x^{4}+2x^{3}-5x^{2}+2x^{3}+4x^{2}-10x-5x^{2}-10x+25$. Kelompok koefisien: $x^{3}: 2+2=4;\quad x^{2}: -5+4-5=-6;\quad x: -10-10=-20$. Hasil $x^{4}+4x^{3}-6x^{2}-20x+25$.
111. Produk terdistribusi: $2a^{3}+5a^{2}b-4a^{2}b-10ab^{2}+6a^{2}b+15ab^{2}-12ab^{2}-30b^{3}$. Kelompok koefisien: $a^{2}b: 5-4+6=7;\quad ab^{2}: -10+15-12=-7$. Hasil $2a^{3}+7a^{2}b-7ab^{2}-30b^{3}$.
112. Produk terdistribusi: $x^{3}+7x^{2}-5x^{2}-35x+2x^{2}+14x-10x-70$. Kelompok koefisien: $x^{2}: 7-5+2=4;\quad x: -35+14-10=-31$. Hasil $x^{3}+4x^{2}-31x-70$.
113. Produk terdistribusi: $-2x^{3}+2x^{2}-6x^{2}+6x-6x^{2}+6x-18x+18$. Kelompok koefisien: $x^{2}: 2-6-6=-10;\quad x: 6+6-18=-6$. Hasil $-2x^{3}-10x^{2}-6x+18$.

##### E. Campuran tambah/kurang dan terjemahan perintah

114. Produk terdistribusi: $8x^{2}-3x+7+5x^{2}-9x+2$. Kelompok koefisien: $x^{2}: 8+5=13;\quad x: -3-9=-12;\quad 1: 7+2=9$. Hasil $13x^{2}-12x+9$.
115. Produk terdistribusi: $-4x^{3}-5x^{2}+9x-5+8x^{3}+4x^{2}-12x-6$. Kelompok koefisien: $x^{3}: -4+8=4;\quad x^{2}: -5+4=-1;\quad x: 9-12=-3;\quad 1: -5-6=-11$. Hasil $4x^{3}-x^{2}-3x-11$.
116. Produk terdistribusi: $-6x-9xy+5y^{2}-3x+2xy-8y^{2}$. Kelompok koefisien: $xy: -9+2=-7;\quad y^{2}: 5-8=-3;\quad x: -6-3=-9$. Hasil $-7xy-3y^{2}-9x$.
117. Produk terdistribusi: $7a^{2}-5a+4-9a^{2}+7a-3$. Kelompok koefisien: $a^{2}: 7-9=-2;\quad a: -5+7=2;\quad 1: 4-3=1$. Hasil $-2a^{2}+2a+1$.
118. Produk terdistribusi: $8x^{2}-6x-11+x^{2}-7x+5$. Kelompok koefisien: $x^{2}: 8+1=9;\quad x: -6-7=-13;\quad 1: -11+5=-6$. Hasil $9x^{2}-13x-6$.
119. Produk terdistribusi: $7x^{3}-4x^{2}+13+2x^{3}-6$. Kelompok koefisien: $x^{3}: 7+2=9;\quad 1: 13-6=7$. Hasil $9x^{3}-4x^{2}+7$.
120. Produk terdistribusi: $5a^{2}b-4ab+7ab^{2}+3ab^{2}-6ab$. Kelompok koefisien: $ab^{2}: 7+3=10;\quad ab: -4-6=-10$. Hasil $5a^{2}b+10ab^{2}-10ab$.
121. Produk terdistribusi: $9x^{2}-2x+4x^{2}-8x-3+7x^{2}-5x+9$. Kelompok koefisien: $x^{2}: 9+4+7=20;\quad x: -2-8-5=-15;\quad 1: -3+9=6$. Hasil $20x^{2}-15x+6$.
122. Produk terdistribusi: $7a^{3}-4a-31+3a^{3}-6a^{2}+5a-9a+2a^{3}+12$. Kelompok koefisien: $a^{3}: 7+3+2=12;\quad a: -4+5-9=-8;\quad 1: -31+12=-19$. Hasil $12a^{3}-6a^{2}-8a-19$.
123. Produk terdistribusi: $5xy-18-8xy-7$. Kelompok koefisien: $xy: 5-8=-3;\quad 1: -18-7=-25$. Hasil $-3xy-25$.
124. Produk terdistribusi: $4x-20+9x+27$. Kelompok koefisien: $x: 4+9=13;\quad 1: -20+27=7$. Hasil $13x+7$.
125. Produk terdistribusi: $3x^{2}-15x+21x-105-2x^{2}+9x-4$. Kelompok koefisien: $x^{2}: 3-2=1;\quad x: -15+21+9=15;\quad 1: -105-4=-109$. Hasil $x^{2}+15x-109$.
126. Produk terdistribusi: $r^{2}-4-r^{2}+4$. Kelompok koefisien: $r^{2}: 1-1=0;\quad 1: -4+4=0$. Hasil $0$.
127. Produk terdistribusi: $-6u^{2}-21u+16u+56+4u$. Kelompok koefisien: $u: -21+16+4=-1$. Hasil $-6u^{2}-u+56$.
128. Bentuk yang diminta $12x+3+7x-15$. Produk terdistribusi: $12x+3+7x-15$. Kelompok koefisien: $x: 12+7=19;\quad 1: 3-15=-12$. Hasil $19x-12$.
129. Bentuk yang diminta $-10y^{2}+8y-9+4y^{2}-7y+6$. Produk terdistribusi: $-10y^{2}+8y-9+4y^{2}-7y+6$. Kelompok koefisien: $y^{2}: -10+4=-6;\quad y: 8-7=1;\quad 1: -9+6=-3$. Hasil $-6y^{2}+y-3$.
130. Bentuk yang diminta $6\left(x^{2}+2x-5\right)-3\left(x^{2}-8\right)$. Produk terdistribusi: $6x^{2}+12x-30-3x^{2}+24$. Kelompok koefisien: $x^{2}: 6-3=3;\quad 1: -30+24=-6$. Hasil $3x^{2}+12x-6$.
131. Bentuk yang diminta $4\left(2x+9\right)+5\left(7x-3\right)$. Produk terdistribusi: $8x+36+35x-15$. Kelompok koefisien: $x: 8+35=43;\quad 1: 36-15=21$. Hasil $43x+21$.
132. Bentuk yang diminta $8\left(3x-5\right)+6\left(-4x+7\right)$. Produk terdistribusi: $24x-40-24x+42$. Kelompok koefisien: $x: 24-24=0;\quad 1: -40+42=2$. Hasil $2$.
133. Bentuk yang diminta $-3\left(-6x+4\right)-5\left(8x-3\right)$. Produk terdistribusi: $18x-12-40x+15$. Kelompok koefisien: $x: 18-40=-22;\quad 1: -12+15=3$. Hasil $-22x+3$.
134. Bentuk yang diminta $5x^{2}+4x-11-\left(8x^{2}-7x+3\right)$. Produk terdistribusi: $5x^{2}+4x-11-8x^{2}+7x-3$. Kelompok koefisien: $x^{2}: 5-8=-3;\quad x: 4+7=11;\quad 1: -11-3=-14$. Hasil $-3x^{2}+11x-14$.
135. Bentuk yang diminta $a^{2}-25-\left(a^{2}-25\right)$. Produk terdistribusi: $a^{2}-25-a^{2}+25$. Kelompok koefisien: $a^{2}: 1-1=0;\quad 1: -25+25=0$. Hasil $0$.
136. Bentuk yang diminta $\left(a-2\right)\left(3a+4\right)-2\left(a+7\right)$. Produk terdistribusi: $3a^{2}+4a-6a-8-2a-14$. Kelompok koefisien: $a: 4-6-2=-4;\quad 1: -8-14=-22$. Hasil $3a^{2}-4a-22$.

##### F. Review, derajat, domain dan penalaran

137. Pembagian memberi $3r^2s^5$, kemudian kubik: $27r^6s^{15}$, dengan syarat asal.
138. $7{,}42\times10^6$.
139. Rasio $-30a^5x^7/(6a^2x^3)=-5a^3x^4$. Ini koefisien relatif aljabar, bukan banyak objek fisik.
140. Derajat suku berturut-turut 5, 7, 5, maksimum 7; koefisien 7, -3, 8.
141. Derajat $8+5=13$, koefisien utama $7(-2)=-14$.
142. Tidak; contoh $P=x^2$, $Q=-x^2+4$; jumlah 4 berderajat 0, bukan 4. Teorema penjumlahan memberi batas maksimum, bukan jumlah.
143. Tidak; distribusi menghasilkan enam: $ad+ae+bd+be+cd+ce$.
144. Kiri negatif dari kuadrat, kanan kuadrat dari negatif. Misalnya $x=0$, kiri -64, kanan 64.
145. Derajat faktor 6 dan 9; produk berderajat 15. Suku derajat tertinggi tidak semuanya dapat batal menurut teorema.
146. Andaikan kedua faktor tak nol. Teorema derajat memberi suku tertinggi tak nol pada hasil kali, kontradiksi.
147. Ambil $P=0$, $Q=x(x-1)$. Keduanya sama pada 0 dan 1 namun hasil Q pada 2 adalah 2.
148. Pasangan (3,0) dan (2,1); koefisien $4(-3)+(-2)7=-26$.
149. $(3x+5)(x+7)=3x^2+26x+35$ meter persegi, domain model $x\ge0$.
150. $-15r^3s+20r^2s^2$ untuk $s\ne0$. Bentuk hasil punya perluasan polinomial tetapi domain asal tetap.
151. Produk terdistribusi: $32x-12-15x-21+2x-9$. Kelompok koefisien: $x: 32-15+2=19;\quad 1: -12-21-9=-42$. Hasil $19x-42$.

#### 11. Evaluasi penguasaan tanpa kunci

Kerjakan satu kali tanpa catatan, kemudian periksa kembali cara menghitung. Nilai setiap soal 2 poin: satu atas hasil yang benar, satu atas langkah, alasan atau syarat domain yang benar. Total 40 poin. Target penguasaan 34/40 serta semua soal tanda, domain dan bukti derajat benar. Untuk kesalahan jenis tertentu, ulangi kelompok latihan yang bersesuaian.

1. Hitung $(-9a^3b^5)(6a^4b^2c)$. Jelaskan bagaimana koefisien dan pangkat berubah.
2. Hitung $\left(\frac{7}{12}x^4y\right)(-\frac{18}{35}x^2y^6)$.
3. Sederhanakan $(3y^2-8y+4)(-7y^3)$.
4. Hitung $2{,}75(3{,}4u^2-1{,}2uv)$ dengan koefisien eksak.
5. Sederhanakan $-(-8r^4+3r^2-7r+11)$.
6. Sederhanakan $(5a^2b^0+7b)(-2a^3b)$ untuk $b\ne0$. Pertahankan domain.
7. Tuliskan keempat hasil kali FOIL dari $(4x+3)(7x-5)$ dan gabungkan suku sejenis.
8. Sederhanakan $(3x-4y)(5x+9y)$; mana dua hasil kali sejenis?
9. Gunakan kisi untuk $(2t^2-7t+6)(3t-4)$.
10. Gunakan kisi untuk $(x^2-4xy+2y^2)(3x^2+2xy-5y^2)$.
11. Sederhanakan $-3a^2b(a+2b)(4a-5b)$.
12. Ekspansikan $-(3u^2-2v)^2$ dan bedakan dari $(-(3u^2-2v))^2$.
13. Ekspansikan $(2q-5)^3$ menggunakan distribusi bertahap, bukan rumus yang belum dibahas.
14. Tentukan koefisien $x^4$ pada $(3x^4-7x^3+2x^2+5)(x^3-2x^2+4x-6)$ tanpa menghitung semua suku.
15. Tanpa ekspansi, tentukan derajat dan koefisien utama $(9x^{12}+3x-5)(-4x^7+2x^4-1)$ dan derajat total $(3a^2b^5-2ab^6)(4a^4b^2+7)$.
16. Buktikan aturan derajat hasil kali polinomial satu peubah yang tak nol. Jelaskan mengapa syarat tak nol diperlukan.
17. Kurangkan $7x^2-9x+4$ dari $-2x^2+8x-11$.
18. Tambahkan negatif empat kali $(3m^2-5m+1)$ kepada enam kali $(m^2+2m-7)$.
19. Suatu persegi panjang mempunyai panjang $4x+2$ dan lebar $3x+5$ meter dengan $x\ge0$. Tentukan luas tereduksi dan jelaskan derajat totalnya.
20. Seseorang memakai hanya dua hasil kali pada $(x+3)(x-5)$ dan mengklaim $x^2-15$. Temukan nilai yang menolak klaim, lalu buktikan ekspansi yang benar dengan distribusi.

**Gerbang penguasaan:** sebelum maju, kamu harus mampu menerangkan dalam kalimat sendiri mengapa FOIL hanya cukup untuk dua binomial, mengapa kuadrat binomial memiliki produk silang, mengapa derajat produk tak nol bertambah, dan mengapa pemeriksaan pada sejumlah titik tidak menggantikan pembuktian. Jika hasil belum memenuhi target, ulangi §2–§8 dan latihan. Lanjut ke Bab 3.1 C untuk identitas binomial khusus.

**Audit installment** — R2 §4.6 hlm. 227–239 (PDF 235–247, sebelum §4.7). Seluruh tipe konsep dan soal diperiksa: perkalian monomial (bilangan positif/negatif, pecahan/desimal, kiri/kanan, pangkat tinggi, beberapa huruf dan eksponen nol), distribusi plus/minus implisit dan eksplisit, pembuktian distribusi dua faktor dari hukum dasar dan contoh kelompok salinan, FOIL, dua binomial dengan tanda dan beberapa peubah, binomial dengan pangkat tidak berurutan, monomial dan dua binomial, binomial × trinomial/polinomial lebih panjang, kuadrat bertanda di luar/dalam serta pangkat tiga berulang, penjumlahan/pengurangan beberapa kelompok, perintah verbal tambah/kurang dengan faktor bertanda, dan semua lima review (hasil bagi dipangkatkan, notasi ilmiah, koefisien relatif, derajat/koefisien, penyederhanaan campuran). Teorema derajat total/satu peubah, koefisien utama, kisi dan formula koefisien serta batas uji substitusi adalah perluasan orisinal. 151 latihan dengan pembahasan, 20 evaluasi, 139 rekonsiliasi simbolik eksak (pengumpul koefisien rasional independen dibanding SymPy) dengan 417 pembandingan substitusi numerik terdefinisi serta review manual. R2 §§4.7–4.8 dan baca ulang penuh §§4.2–4.3 masih menyusul.

**Kredit:** R2 Ellis–Burzynski, halaman 227–239, H6/H15/H16 serta H25 untuk terminologi dan asal kata. [Register referensi](REFERENCES.md) · [Peta bukti cakupan](books/basic-math/COVERAGE.md).

### Bab 3.1 C — Identitas binomial, selisih kuadrat dan domain persamaan

> **Tujuan:** mengetahui mengapa tiga identitas khusus berlaku, menghitung tanpa kehilangan suku tengah, memilih identitas yang tepat, membaca ekspansi dua arah, menjelaskan peran peubah bebas dan peubah bergantung, serta menentukan himpunan masukan yang membuat persamaan bermakna. Pada akhir bab, kamu harus dapat menolak suatu transformasi yang benar secara aljabar jika ia secara diam-diam mengganti domain masalah.

Prasyarat: [Bab 3.1 A](books/basic-math/ch03-01-polynomials.md) untuk suku dan koefisien, [Bab 3.1 B](books/basic-math/ch03-01b-polynomial-products.md) untuk distribusi ganda, [Bab 2.3 A](books/basic-math/ch02-03-exponents.md) dan [2.3 B](books/basic-math/ch02-03b-integer-powers.md) untuk basis, pangkat dan syarat pembagian, serta [Bab 1.3 A](books/basic-math/ch01-03-equations.md) untuk identitas, solusi dan domain.

**Sumber utama:** R2 Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §4.7 hlm. 239–246 dan §4.8 hlm. 246–249 hingga heading §4.9. Seluruh contoh, latihan dan review dibaca; hlm. 243–248 diperiksa visual untuk pecahan, eksponen dan tiga latihan pelabelan. Semua uraian, perhitungan, pertanyaan, tabel dan perluasan di bawah disusun baru untuk Math-Machine. Lihat [register akademik](REFERENCES.md#r2).

#### 1. Perhitungan yang panjang dan pola yang dapat dibuktikan

Kamu ingin menghitung $103^2$ tanpa kalkulator. Ada beberapa cara yang sah. Misalnya, lakukan $103\cdot103$ dengan perkalian bersusun. Cara lain: tulis $103=100+3$. Kamu sudah mengerti dari bab sebelumnya bahwa

```math
(100+3)(100+3)
=100\cdot100+100\cdot3+3\cdot100+3\cdot3.
```

Empat hasil kali ini bukan tebakan. Mereka muncul karena setiap suku dalam kurung pertama bertemu setiap suku dalam kurung kedua. Dua hasil kali di tengah bernilai sama, jadi kita dapat menggabungkannya. Hasilnya $10000+600+9=10609$.

Lalu muncul pertanyaan yang lebih menarik. Apakah cara ini hanya berlaku saat angka pertamanya 100 dan angka kedua 3? Tidak. Hukum distribusi tidak mensyaratkan bahwa kedua bilangan harus sebesar itu. Kita bisa membuktikan bentuk yang bekerja untuk **setiap** pasangan bilangan real. Setelah memiliki identitas, kita tidak perlu melakukan empat perkalian terpisah dari awal setiap kali pola yang sama muncul.

Mari pisahkan tiga klaim:

| Pernyataan | Cara membenarkan |
|---|---|
| $103^2=10609$ | Hitung tepat; satu kasus numerik. |
| $(u+v)^2=u^2+2uv+v^2$ untuk seluruh real $u,v$ | Bukti umum dari definisi pangkat dan distribusi. |
| Luas halaman persegi yang sisinya 103 m adalah $10609\,\mathrm{m}^2$ | Model geometri dengan asumsi bentuk persegi dan ukuran sisi tepat. |

Contoh pertama adalah fakta aritmetika khusus. Klaim kedua adalah teorema aljabar berbentuk identitas. Klaim ketiga menggunakan matematika untuk menerangkan keadaan yang dimodelkan; ketepatan ukuran riil merupakan persoalan tambahan yang berbeda.

##### Kartu istilah: kuadrat, suku silang, selisih dan konjugat

- **Square** (kuadrat): dalam bahasa Inggris, *square* berasal melalui bahasa Anglo-Prancis dari suatu bentuk Latin Rakyat yang terkait dengan *quadrare*, membuat persegi. Kredit leksikal [H26](REFERENCES.md#h26). Secara aljabar $u^2:=u\cdot u$. Secara geometri, jika $u\geq0$ adalah panjang sisi, luas persegi bernilai $u^2$. $(-7)^2=49$ juga sah secara aljabar, walaupun panjang sisi fisik tidak boleh negatif. $2u$ bukan kuadrat $u$; ia menyatakan penjumlahan dua salinan.
- **Binomial** (binomial, bentuk dua suku): awalan *bi-* menyatakan dua, bagian *-nomial* berasal dari tradisi istilah yang dijelaskan dalam [H24](REFERENCES.md#h24). $x+17$ terdiri dari dua suku yang berbeda. $x+x$ pada bentuk baku hanya memiliki satu suku, $2x$. Identitas di bab ini berlaku untuk pasangan ekspresi apa pun, bahkan jika bentuk akhirnya tidak memiliki persis dua suku berbeda.
- **Suku silang** (*cross term*): kata Inggris *cross* ditelusuri melalui bahasa Norse atau Irlandia kuno ke Latin *crux*; perincian asal kata Inggris kuno tidak sepenuhnya pasti (H26). Di matematika, ini sebutan deskriptif bagi hasil perkalian antara dua bagian yang berbeda, bukan hasil penguadratan satu bagian dengan dirinya. Pada $(u+v)^2$, $uv$ dan $vu$ berasal dari pertemuan bagian berbeda di kedua faktor. Setelah digabung menjadi $2uv$, itu disebut suku silang gabungan. $u^2$ bukan suku silang tersebut.
- **Difference** (selisih): akar Latin *differentia* berhubungan dengan perbedaan, dari *differre*. Kredit H26. Di sini selisih terarah pertama dikurangi kedua ialah $u-v$; ia dapat negatif. Contoh $4-9=-5$; nilai mutlak $5$ merupakan jarak antara keduanya, bukan selisih terarah yang sama.
- **Conjugate** (konjugat): berasal dari Latin *conjugare* yang berhubungan dengan menggabungkan atau memasangkan. Kredit H26. Untuk bentuk khusus di sini, $u+v$ dipasangkan dengan $u-v$, yaitu bagian pertama sama, bagian kedua berganti tanda. $u+v$ dan $u-2v$ bukan pasangan konjugat dalam pengertian ini pada real umum $v$. Kata ini nanti juga dipakai untuk bilangan kompleks dan radikal, dengan definisi yang perlu dinyatakan sesuai konteks.
- **Identity** (identitas): nama untuk kesetaraan yang benar bagi setiap masukan di domain yang sedang dibicarakan. Kredit [H10](REFERENCES.md#h10). $3(u+7)=3u+21$ adalah identitas real. $3(u+7)=0$ bukan identitas real, hanya persamaan yang benar pada $u=-7$.

Etimologi memperjelas mengapa nama suatu konsep terasa masuk akal. Etimologi bukan bukti bahwa rumus benar. Bukti matematika dibangun dari definisi dan hukum operasi.

#### 2. Kuadrat penjumlahan: mengapa suku tengah wajib ada?

Tetapkan $u,v\in\mathbb R$ sembarang. Karena pangkat dua berarti hasil kali dua faktor yang sama,

```math
\begin{aligned}
(u+v)^2
&=(u+v)(u+v) &&\text{definisi kuadrat}\\
&=u(u+v)+v(u+v) &&\text{distribusi}\\
&=u^2+uv+vu+v^2 &&\text{distribusi lagi}\\
&=u^2+uv+uv+v^2 &&\text{komutativitas perkalian real}\\
&=u^2+(1+1)uv+v^2 &&\text{distribusi balik}\\
&=u^2+2uv+v^2.
\end{aligned}
```

Tidak ada syarat $u$ atau $v$ harus positif. Suku silang bukan tambahan opsional dan angka 2 bukan berasal dari eksponen yang diturunkan menjadi koefisien. Angka 2 muncul karena ada **dua** hasil kali yang sama: $uv$ dan $vu$.

Untuk membayangkannya secara spasial, misalkan $u,v$ panjang positif. Bentuk persegi besar dengan sisi $u+v$, potong secara mendatar dan tegak pada jarak $u$ dari satu sudut. Empat daerahnya memiliki luas:

| Tinggi / lebar | $u$ | $v$ |
|---|---:|---:|
| $u$ | $u^2$ | $uv$ |
| $v$ | $vu$ | $v^2$ |

Jumlah luas seluruh bagian sama dengan luas persegi besar. Saat salah satu input negatif, gambar panjang tidak lagi menjadi model literal. Bukti distribusi di atas tetap benar. Karena itu jangan menggunakan gambar positif sebagai satu-satunya alasan untuk semua real.

##### Contoh 1: konstanta positif

Ekspansi $(x+13)^2$:

1. Identifikasi $u=x$ dan $v=13$.
2. Kuadratkan bagian pertama menjadi $x^2$.
3. Hasil kali kedua bagian adalah $13x$, jadi dua kali hasil kali ialah $26x$.
4. Kuadratkan bagian kedua menjadi $169$.
5. Jumlahkan: $x^2+26x+169$.

Cek pada $x=-3$. Bentuk asal $10^2=100$. Bentuk baru $9-78+169=100$. Cek ini menemukan sejumlah kesalahan aritmetika, tetapi bukan bukti umum; bukti barusan adalah dasar identitas.

##### Contoh 2: dua monomial dengan koefisien berbeda

```math
\begin{aligned}
(8p+3q)^2
&=(8p)^2+2(8p)(3q)+(3q)^2\\
&=64p^2+48pq+9q^2.
\end{aligned}
```

Saat menguadratkan $(8p)^2$, koefisien $8$ juga harus dikuadratkan. Saat menghitung suku silang, kalikan kedua koefisien dan kedua bagian variabel, lalu kalikan 2. $p$ dan $q$ dapat mengambil nilai yang sama atau berbeda; tidak ada langkah yang memerlukan ketaksamaan di antara keduanya.

##### Noncontoh: kuadrat bukan distribusi terhadap jumlah

Seseorang menulis $(x+13)^2=x^2+169$. Untuk $x=1$, kiri bernilai $196$ dan kanan $170$. Kesalahan bukan pada penguadratan tiap bagian; kesalahan adalah melewatkan dua interaksi. Bentuk ini kebetulan benar pada $x=0$, tetapi satu kecocokan tidak menjadikannya identitas.

Secara lebih umum, kesetaraan $(u+v)^2=u^2+v^2$ berlaku tepat ketika $2uv=0$, yakni $u=0$ atau $v=0$ untuk bilangan real (hukum produk nol). Ia bukan aturan yang sah untuk semua pasangan.

**Kredit materi:** R2 §4.7.1–4.7.2, hlm. 239–240, dan latihan §4.7.4–4.7.6 hlm. 240–245. Pemisahan model luas dari bukti real dan analisis syarat kesetaraan yang keliru adalah perluasan orisinal.

#### 3. Kuadrat selisih: mengapa suku terakhir tetap positif?

Lihat $(u-v)^2$ sebagai $(u+(-v))^2$. Kita sudah membuktikan kasus jumlah. Ganti bagian kedua dengan lawannya:

```math
\begin{aligned}
(u-v)^2
&=(u+(-v))^2\\
&=u^2+2u(-v)+(-v)^2\\
&=u^2-2uv+v^2.
\end{aligned}
```

Aturan tanda mengubah suku tengah. Bagian terakhir tetap **ditambahkan** karena $(-v)^2=v^2$. Untuk real $v\ne0$ nilai $v^2$ positif; jika $v=0$ nilainya nol. Kata “positif” tidak tepat bila digunakan untuk semua $v$ tanpa pengecualian. Demikian juga tanda tertulis $-2uv$ tidak menjamin nilai numeriknya negatif: jika $u=2$ dan $v=-3$, maka $-2uv=12$.

Kita dapat memeriksa bukti alternatif dengan menulis $(u-v)(u-v)$, melakukan empat hasil kali, dan menggabungkan dua suku silang yang masing-masing $-uv$. Mengetahui kedua cara adalah latihan penting: bila satu rumus terlupa, distribusi selalu dapat memulihkannya.

##### Contoh 3: koefisien pecahan dan dua peubah

```math
\begin{aligned}
\left(\frac{2}{9}r-4s\right)^2
&=\left(\frac{2}{9}r\right)^2-2\left(\frac{2}{9}r\right)(4s)+(4s)^2\\
&=\frac{4}{81}r^2-\frac{16}{9}rs+16s^2.
\end{aligned}
```

Sisi kanan tidak berisi $r^2/9$; pembilang dan penyebut koefisien harus dikuadratkan. Koefisien suku tengah dihitung dari $2\cdot (2/9)\cdot4=16/9$. Penyebut 9 dan 81 adalah bilangan tidak nol, sehingga tidak muncul larangan pada $r$ atau $s$.

##### Contoh 4: desimal sebagai nilai tepat

```math
(w-0{,}07)^2=w^2-0{,}14w+0{,}0049.
```

Mengapa $0{,}0049$? Karena $0{,}07=7/100$, maka kuadratnya $49/10000$. Jangan menyamakan jumlah digit setelah koma dengan jumlah digit yang harus dipertahankan dari input hasil pengukuran; di sini angka desimal didefinisikan sebagai bilangan tepat.

##### Contoh 5: tanda di luar dan tanda di dalam

Bandingkan dua ekspresi:

```math
\begin{aligned}
-(4z-3)^2&=-16z^2+24z-9,\\
(-4z+3)^2&=16z^2-24z+9.
\end{aligned}
```

Pada baris pertama, tanda luar mengalikan seluruh kuadrat dengan $-1$. Pada baris kedua, isi kurung adalah lawan dari $4z-3$, sehingga penguadratan menghapus tanda lawan itu. Dengan $z=0$, baris pertama bernilai $-9$, baris kedua $9$. Keduanya tidak sama.

##### Pelabelan untuk membaca ekspansi

Kamu perlu dapat menelusuri asal setiap suku, bukan sekadar menebak tanda setelah melihat jawaban. Coba gunakan model berikut:

| Ekspresi | Bagian pertama | Interaksi kedua bagian | Bagian kedua |
|---|---|---|---|
| $(p+17q)^2$ | $p^2$ | $2(p)(17q)=34pq$ | $(17q)^2=289q^2$ |
| $(8m-5n)^2$ | $64m^2$ | $2(8m)(-5n)=-80mn$ | $(-5n)^2=25n^2$ |

Pada baris kedua, bagian kedua yang bertanda adalah $-5n$. Jika kamu memilih memakai notasi $u-v$ dengan $v=5n$, tanda minus sudah tertulis di depan $2uv$. Jangan memasukkan negatif dua kali.

**Kredit:** R2 §4.7.2 dan contoh/latihan hlm. 240–245, termasuk latihan pelabelan hlm. 245. Tabel ini merupakan bentuk pelabelan baru, tidak menyalin ilustrasi sumber.

#### 4. Hasil kali jumlah dan selisih: dua interaksi saling meniadakan

Identitas ketiga berbeda walaupun tampilannya menyerupai dua bentuk di atas.

```math
\begin{aligned}
(u+v)(u-v)
&=u(u-v)+v(u-v)\\
&=u^2-uv+vu-v^2\\
&=u^2-uv+uv-v^2\\
&=u^2-v^2.
\end{aligned}
```

Kita tidak menghapus suku tengah secara sewenang-wenang. Dua suku itu memiliki besar yang sama dan tanda berlawanan karena faktor kanan berbeda tanda pada bagian kedua. Jumlahnya nol menurut definisi invers aditif.

Bedanya dengan kuadrat selisih:

- $(u-v)(u-v)$ memiliki dua kontribusi silang $-uv$ dan $-vu$. Mereka **ditambahkan**, menghasilkan $-2uv$.
- $(u+v)(u-v)$ memiliki $-uv$ dan $+vu$. Mereka **meniadakan**, menghasilkan nol.

Pada bilangan real, urutan faktor boleh dibalik: $(u-v)(u+v)=u^2-v^2$. Tetapi pertukaran posisi bagian dalam **kedua** binomial bukan hal yang sama. $(v+u)(v-u)=v^2-u^2$, yaitu lawan dari hasil sebelumnya.

##### Contoh 6: koefisien dan pangkat di kedua bagian

```math
(3h^2-11k)(3h^2+11k)=(3h^2)^2-(11k)^2=9h^4-121k^2.
```

Di sini $u=3h^2$ dan $v=11k$. Pangkat luar 2 mengalikan pangkat $h$ yang semula 2, maka diperoleh $h^4$. Jadi aturan ini tidak hanya berlaku ketika bagian berbentuk $x$ dan suatu konstanta.

##### Contoh 7: berhitung dengan pasangan dekat

$207\cdot193$ dapat ditulis sebagai $(200+7)(200-7)$. Maka

```math
207\cdot193=200^2-7^2=40000-49=39951.
```

Cek dengan $207(200-7)=41400-1449=39951$. Dua prosedur memberi hasil yang sama. Nilai praktis identitas ini adalah mengenali pasangan yang berjarak sama dari sebuah pusat.

##### Contoh 8: mengenali bentuk sebelum menghitung

Apakah $(p+18)(p-15)$ merupakan konjugat? Tidak: bagian kedua $18$ tidak sama dengan $15$. Distribusi menghasilkan $p^2+3p-270$. Suku silang tidak hilang. Memaksa pola $p^2-18\cdot15$ akan kehilangan $3p$.

Bagaimana dengan $(5+u)(u-5)$? Komutativitas penjumlahan membuat faktor kiri sama dengan $(u+5)$, sehingga memang dapat dipakai pola $u^2-25$.

**Kredit:** R2 §4.7.3–4.7.7, hlm. 240–246; contoh dengan pangkat lebih tinggi, pusat bilangan dan pengujian kecocokan adalah elaborasi baru.

#### 5. Memilih pola, memperiksa balik dan membaca dua arah

Ketiga identitas berikut adalah hasil deduksi dari hukum operasi bilangan real.

| Struktur faktor | Ekspansi | Cara mengenali |
|---|---|---|
| $(u+v)(u+v)$ | $u^2+2uv+v^2$ | dua faktor sama, tanda tambah |
| $(u-v)(u-v)$ | $u^2-2uv+v^2$ | dua faktor sama, tanda kurang |
| $(u+v)(u-v)$ | $u^2-v^2$ | pasangan pertama sama, bagian kedua berlawanan |
| $(u+r)(u+s)$ | $u^2+(r+s)u+rs$ | bentuk umum; bukan identitas khusus kecuali kondisi cocok |

Dalam ekspresi umum baris terakhir, bila $r,s$ real dan bebas dari $u$, koefisien suku tengah ialah $r+s$. Kondisi tepat untuk hilangnya suku tengah sebagai polinomial dalam $u$ adalah $r+s=0$. Ini menjelaskan mengapa pasangan konjugat merupakan kasus khusus distribusi. Jika $u$ mempunyai nilai tertentu, suku $(r+s)u$ bisa kebetulan nol pada $u=0$, meskipun koefisiennya tidak nol.

Tidak perlu menghafal ketiganya sebagai tiga aturan tanpa hubungan. Gunakan alur:

1. Tentukan seluruh bagian $u$ dan $v$ beserta tanda dan pangkatnya.
2. Pastikan bentuk faktor benar-benar cocok.
3. Tulis bentuk rumus terlebih dahulu tanpa menghitung.
4. Kuadratkan tiap bagian dan hitung suku silang bila ada.
5. Gabungkan hanya suku yang sejenis; jika bagian memuat suku tambahan, gunakan distribusi.
6. Periksa derajat, tanda dan bila perlu substitusi angka yang membuat semua bagian relevan.

Identitas juga boleh dibaca dari kanan ke kiri:

```math
25u^2-40u+16=(5u-4)^2,
\qquad
49a^2-81b^2=(7a-9b)(7a+9b).
```

Salah satu alasan mengetahui arah ini adalah memperoleh faktorisasi: menulis bentuk jumlah sebagai hasil kali. Rute berikutnya akan mempelajari faktorisasi secara sistematis; di sini kita hanya mengenali pola yang telah kita buktikan. Untuk ekspresi $25u^2-30u+16$, tidak cukup melihat dua suku luar adalah kuadrat. Suku tengah yang wajib muncul dari pasangan $5u$ dan $4$ adalah $\pm40u$, bukan $-30u$.

##### Pengembangan: menentukan koefisien yang hilang

Jika $p\in\mathbb R$ dan $(2x+p)^2=4x^2-28x+49$ sebagai identitas dalam $x$, maka ekspansi memberi $4x^2+4px+p^2$. Koefisien suku tengah menuntut $4p=-28$, sehingga $p=-7$. Cek konstanta: $p^2=49$ benar, maka solusi $p=-7$.

Kata *sebagai identitas* menentukan tuntutan logisnya. Jika persamaan hanya diminta benar pada satu nilai $x$, menyamakan koefisien belum tentu sah. Misalnya $(2x+7)^2=4x^2-28x+49$ benar saat $x=0$ tetapi bukan identitas.

##### Pengembangan: dua ekspresi kuadrat dan tanda

Dari dua identitas pertama,

```math
\begin{aligned}
(u+v)^2-(u-v)^2&=4uv,\\
(u+v)^2+(u-v)^2&=2u^2+2v^2.
\end{aligned}
```

Baris pertama menyisakan suku silang; baris kedua justru menghapusnya. Tambah atau kurangi kurung dengan hati-hati. Identitas kedua kelak berguna dalam geometri vektor. Kita tidak memerlukan teori vektor untuk membuktikannya sekarang.

##### Pengembangan: kesalahan yang mengubah himpunan masukan

Secara aljabar,

```math
\left(\frac{1}{t}+3\right)\left(\frac{1}{t}-3\right)=\frac{1}{t^2}-9
\quad(t\ne0).
```

Kedua ekspresi mempunyai domain real yang mengecualikan nol. Lebih halus lagi, $(t+3t^{-1})(t-3t^{-1})$ tidak dapat dinilai di nol, walaupun bentuk lain yang diperoleh melalui beberapa manipulasi mungkin tidak memperlihatkan larangan dengan jelas. Inilah jembatan ke persoalan kedua bab: sebelum menerapkan rumus, pahami kapan operandnya memiliki nilai.

#### 6. Peubah yang bebas dan peubah yang ditentukan

Pertimbangkan ongkos pengisian suatu alat dengan biaya tetap 12 satuan uang dan biaya 4 satuan per jam. Tuliskan

```math
C=12+4h.
```

Bila pengguna boleh memilih waktu $h$, setelah pemilihan itu ongkos $C$ ditentukan oleh rumus. Kita menamai $h$ sebagai **peubah bebas** (*independent variable*), dan $C$ sebagai **peubah bergantung** (*dependent variable*). Nilai $h$ tidak perlu dihitung dari $C$ untuk model ini, sedangkan nilai $C$ tidak bebas untuk dipilih setelah $h$ sudah ditentukan.

- Jika $h=0$, $C=12$.
- Jika $h=3$, $C=24$.
- Jika $h=5/2$, $C=22$.

Angka 12 dan 4 adalah konstanta pada model yang sedang dibicarakan. Ini tidak berarti harga awal dan tarif tidak dapat berubah di dunia nyata. Jika toko membuat tarif lain, model perlu diperbarui. Kita tidak dapat menentukan peran peubah hanya dengan melihat bentuk hurufnya.

Misalkan sekarang pembeli memiliki batas ongkos dan ingin mengetahui lama penggunaan, dengan rumus yang disusun kembali secara sah (4 tidak nol):

```math
h=\frac{C-12}{4}.
```

Dalam tugas kedua, $C$ menjadi masukan yang dipilih dan $h$ adalah keluaran yang ditentukan, dengan $C\geq12$ agar waktu tidak negatif. Hubungan matematisnya sama, tetapi arah **penugasan** berubah. Peran bebas/bergantung relatif terhadap cara persamaan dipakai.

##### Kartu istilah: independent, dependent, domain

- **Dependent** berasal dari *depend*, melalui bahasa Prancis dengan akar Latin *dependēre*, yang secara historis berkaitan dengan menggantung dari sesuatu atau bergantung pada sesuatu. **Independent** menggunakan negasi awalan *in-* terhadap *dependent*. Keduanya di sini menjelaskan peran suatu masukan/keluaran, bukan sifat pribadi. Kredit [H26](REFERENCES.md#h26). Pada $r=7s+1$ dengan $s$ dipilih, $r$ adalah peubah bergantung; menyebut $r$ bergantung pada huruf $s$ tanpa persamaan atau aturan yang menghubungkan keduanya bukan definisi matematis.
- **Domain** berasal melalui bahasa Anglo-Prancis dari Latin *dominium* (kekuasaan atau kepemilikan) yang terkait dengan *dominus*; H10 mendaftarkan sumber leksikalnya. Secara matematis, domain masukan adalah himpunan input yang diizinkan dan menghasilkan evaluasi bermakna untuk aturan yang diberikan. Contoh $\mathbb R\setminus\{6\}$ adalah domain alami bagi $3/(s-6)$ pada real, tetapi $\mathbb R$ bukan domain alami ekspresi itu. Domain bukan sekadar daftar hasil akhir.
- **Evaluasi numerik** (*numerical evaluation*): menentukan nilai ekspresi dengan mengganti simbol menggunakan nilai yang diizinkan lalu menjalankan operasi. Istilah *substitute* dijelaskan di H10. Evaluasi $p^2-1$ pada $p=4$ menghasilkan 15. Mengubah $p^2-1$ menjadi $(p-1)(p+1)$ adalah faktorisasi, bukan evaluasi pada satu input.

##### Lebih dari satu peubah bebas

Diberikan $V=3pq^2$, dan kita bebas memilih real $p,q$. Sekarang pasangan $(p,q)$ menjadi masukan; $V$ ditentukan. Jika $p=2,q=-3$, hasil $3\cdot 2\cdot9=54$. Jika hanya $p=2$ diberi, $V$ pada umumnya belum diketahui.

Namun jika pernyataan berasal dari model volume dengan $p,q$ berupa panjang, ada syarat tambahan $p,q\geq0$. Nilai 54 tadi sah sebagai evaluasi aljabar, tetapi pasangan $(2,-3)$ tidak sah sebagai masukan ukuran panjang nyata dalam model itu.

Peubah bebas dalam bab ini bukan berarti bebas dari setiap syarat, dan bukan istilah “peubah bebas” dalam logika kuantor pada Bab 1.4: keduanya menggunakan bahasa yang mirip tetapi menekankan gagasan berbeda. Di sini maksudnya kita memilih masukan **di antara nilai yang diizinkan** dan aturan menentukan keluaran. Di logika, bebas berarti suatu kemunculan peubah tidak berada dalam cakupan pengikatan kuantor.

##### Hubungan yang tidak menetapkan satu keluaran

Persamaan $y^2=x$ memiliki dua nilai $y$ untuk $x>0$, yakni $\sqrt{x}$ dan $-\sqrt{x}$. Jika kita hanya mengatakan $x$ adalah masukan, persamaan itu belum menentukan satu nilai keluaran secara unik. Jika secara tambahan $y\geq0$, ketentuannya menjadi $y=\sqrt{x}$ (dengan $x\geq0$). Jangan menyimpulkan bahwa ruas kiri selalu satu nilai bergantung hanya karena ada tanda sama dengan. Definisi fungsi dibahas lebih formal pada fondasi pemetaan Basic Math, lalu diperdalam di domain Precalculus.

**Kredit:** R2 §4.8.1–4.8.2, hlm. 246. Pergantian arah pemakaian, pembedaan makna logika, model dua masukan dan kasus keluaran tak unik dikembangkan orisinal.

#### 7. Domain persamaan: apa yang boleh diganti dengan bilangan?

Sumber R2 memperkenalkan domain persamaan melalui nilai yang dapat menggantikan peubah bebas dan membuat hasil evaluasi bermakna. Dalam bab ini kita membatasi pembicaraan pada bilangan real, kecuali disebut lain.

Ada dua pertanyaan:

1. **Apakah ekspresi dapat dihitung menurut aturan matematika real?** Misalnya pembagian dengan nol tidak terdefinisi.
2. **Apakah input tersebut sah untuk konteks model?** Misalnya waktu sejak mulai suatu perjalanan tidak negatif, atau jumlah unit barang adalah bilangan cacah.

Sebut domain alami real suatu ekspresi sebagai semua real yang membuat setiap operasi dalam ekspresi asal terdefinisi. Jika konteks hanya membolehkan masukan dalam himpunan $M$, domain yang kita gunakan menjadi irisan $D_{\text{alami}}\cap M$. Irisan berarti anggota yang memenuhi kedua syarat sekaligus (Bab 1.4).

##### Contoh 9: polinomial tanpa penyebut peubah

Untuk $q=7x^3-8x^2+3$, setiap real $x$ boleh dimasukkan. Pangkat di sini hanya bilangan bulat positif, operasi jumlah/selisih/produk real tertutup. Domain alami adalah $\mathbb R$. Berbeda dengan akar kuadrat atau pembagian yang melibatkan peubah, tidak ada syarat tambahan hanya untuk membuat polinomial ini terdefinisi.

Untuk $b=(9a-4)/23$, penyebutnya bilangan tetap 23, bukan ekspresi yang dapat menjadi nol bagi suatu $a$. Domain tetap $\mathbb R$. Jangan menganggap semua tanda pecahan selalu menghasilkan pengecualian.

##### Contoh 10: peubah di penyebut

```math
k=\frac{5}{t+12}.
```

Syarat: $t+12\ne0$. Menyelesaikan persamaan pengecualian, $t+12=0\iff t=-12$. Jadi

```math
D=\mathbb R\setminus\{-12\}
=(-\infty,-12)\cup(-12,\infty).
```

Arti tanda $\setminus$ adalah membuang anggota himpunan di kanan. Dalam interval, kurung melengkung pada $-12$ menunjukkan titik itu tidak disertakan; simbol tak hingga bukan angka real masukan, jadi juga tidak memiliki kurung siku.

Nilai seperti $t=-13$ memberi penyebut $-1$, yang tidak nol dan tidak dilarang hanya karena negatif. Nilai $t=-12$ menghasilkan pembagian nol dan tidak mempunyai nilai real. $5/0$ bukan nol dan bukan bilangan real tak hingga.

##### Contoh 11: pembilang nol berbeda dari penyebut nol

Untuk $r=(z-7)/(z+2)$, pengecualian adalah $z=-2$. Nilai $z=7$ diperbolehkan dan menghasilkan $0/9=0$. Jangan melarang nilai yang membuat pembilang nol. Nol pembilang justru dapat merupakan akar ekspresi, yakni masukan yang menghasilkan nilai nol, selama penyebut tidak nol.

##### Contoh 12: domain diwariskan dari ekspresi asal

```math
F(t)=\frac{(t+4)(t-7)}{t+4}.
```

Penyebut tidak boleh nol, sehingga $t\ne-4$. Pada domain tersebut, pencoretan faktor $t+4$ menghasilkan $F(t)=t-7$. Ekspresi berdiri sendiri $t-7$ memiliki domain alami $\mathbb R$, tetapi representasi tersebut **tidak boleh** memperluas domain aturan awal $F$. Pada $t=-4$, ekspresi asli adalah $0/0$; ia tidak terdefinisi. Bahkan pembilang nol tidak dapat “menyelamatkan” penyebut nol.

Kita dapat membuat aturan baru $G(t)=t-7$ yang berlaku pada semua real. Aturan baru tersebut sama dengan $F$ di setiap anggota domain $F$, tetapi berbeda karena $G$ menerima satu masukan tambahan. Ini penting nanti ketika membahas limit dan persamaan rasional.

##### Contoh 13: batas karena model

Anggap pesanan percetakan mengenakan biaya $B=35n+180$, dengan $n$ jumlah lembar yang dipesan (nol lembar diperbolehkan dalam model tarif). Secara aljabar rumus berlaku pada semua real, tetapi model fisiknya menggunakan $n\in\{0,1,2,\ldots\}$. Tidak ada setengah lembar dalam cara pemesanan yang telah ditetapkan. Jika toko melarang pesanan nol, domain model menjadi $\{1,2,\ldots\}$.

Model lain: benda mulai jatuh saat $t=0$; jarak terukur diasumsikan $d=4{,}8t^2$ meter dalam sebuah model selama 6 detik. Domain alami ekspresi adalah real; domain konteks adalah $[0,6]$. Nilai $t=-3$ menghasilkan bilangan real $43{,}2$, tetapi bukan waktu sejak benda mulai jatuh. Nilai $t=7$ berada di luar jendela pengamatan. Kita juga tidak berhak menyatakan rumus menyamai gerak setiap benda nyata: itu asumsi model khusus, bukan hukum yang kita buktikan dari aljabar.

##### Contoh 14: gabungan syarat

Misalkan $W=18/(a-9)$ dipakai untuk besaran model dengan $0\leq a\leq20$. Domain alami mengecualikan 9, sementara domain konteks membatasi interval. Hasil:

```math
D=[0,9)\cup(9,20].
```

Jika keluaran $W$ juga disyaratkan tidak negatif, maka syarat baru mengharuskan $a>9$ karena pembilang positif, sehingga domain model yang diperbarui ialah $(9,20]$. Nyatakan syarat keluaran tersebut terlebih dahulu jika ingin menerapkannya; jangan mengarang batas yang tidak diberikan.

##### Pengembangan: beberapa penyebut dan akar

Untuk $(u+2)/(u-5)+1/(u+6)$, kedua penyebut harus bukan nol. Jadi $u\ne5$ **dan** $u\ne-6$. Domain adalah $\mathbb R\setminus\{-6,5\}$. Bahkan jika setelah penjumlahan ada faktor yang hilang, syarat asal tetap dicatat.

Untuk $z=\sqrt{s-4}$ dalam real, isi akar harus tidak negatif, jadi $s\geq4$. Untuk $z=1/\sqrt{s-4}$, syarat menjadi $s>4$: akar harus terdefinisi dan penyebut tidak nol. Ini pengantar berdasarkan akar utama di Bab 2.3 D; teori radikal lengkap masih di Bab 3.3–3.4.

**Kredit:** R2 §4.8.3–4.8.7, hlm. 246–249 (hingga awal §4.9). Kategori asli sumber meliputi polinomial, penyebut tetap/bergantung pada peubah, dan pembatasan waktu dalam model. Pemisahan domain alami dan konteks, contoh pembatalan, irisan syarat dan akar adalah perluasan orisinal.

#### 8. Epistemologi, kesalahan umum dan pemeriksaan

Tiga identitas membenarkan substitusi ekspresi dengan bentuk ekuivalen, bukan pemberian izin untuk mengevaluasi masukan yang sebelumnya dilarang. Sebuah identitas dengan ekspresi pecahan berlaku pada irisan domain semua ekspresi yang digunakan. Bila domain lebih luas di salah satu bentuk, kesetaraan hanya diklaim pada domain yang disepakati.

| Kesalahan | Cara menyadari |
|---|---|
| $(u-v)^2=u^2-v^2$ | Uji $u=v=2$: kiri nol dan kanan nol kebetulan cocok. Uji $u=5,v=2$: kiri 9, kanan 21. Distribusi memberi $u^2-2uv+v^2$. |
| $(u+v)(u-v)=u^2+v^2$ | Suku silang memang hilang, tetapi kontribusi terakhir $v(-v)=-v^2$. |
| Menguadratkan peubah tetapi tidak koefisien | $(6w)^2=(6w)(6w)=36w^2$, bukan $6w^2$. |
| Menganggap suku yang tertulis memakai tanda minus pasti negatif | $-2uv$ positif bila tanda $u,v$ berlawanan. |
| Memakai identitas konjugat untuk $(u+4)(u-7)$ | Bagian kedua berbeda besar; suku tengah tidak selalu hilang. |
| Menyebut semua huruf di ruas kanan selalu bebas | Peran ditetapkan oleh pilihan input dan batas model, bukan posisi notasi. |
| Melarang semua pembilang yang menjadi nol | Yang dilarang pada pembagian real adalah penyebut nol. |
| Membuang batas setelah pencoretan faktor | Evaluasi harus sah pada ekspresi asal. |
| Menganggap suatu formula pasti menggambarkan dunia nyata | Model memerlukan asumsi atau data; validitas aljabar tidak membuktikan kecocokan empiris. |

Pada penguasaan akhir, coba jelaskan bukti tanpa melihat rumus. Jika lupa tanda, lakukan distribusi, lalu periksa dengan substitusi yang tidak kebetulan membuat suku tengah hilang. Jika salah karena batas domain, kembali ke bentuk asal dan daftar semua operasi yang mensyaratkan sesuatu.

#### 9. Latihan bertingkat

Lakukan semua soal A–G dengan rumus yang sudah dibuktikan. Untuk pecahan gunakan nilai tepat; untuk soal pembuktian tunjukkan hukum dan syarat. Kunci ada setelah seluruh kelompok soal.

##### A. Kuadrat binomial satu peubah

Tentukan tiga kontribusi sebelum menggabungkan suku. Tulis jawaban dalam bentuk ekspansi.

1. Ekspansikan $(x+11)^2$.

2. Ekspansikan $(a-14)^2$.

3. Ekspansikan $(b+16)^2$.

4. Ekspansikan $(p-19)^2$.

5. Ekspansikan $(m+23)^2$.

6. Ekspansikan $(q-26)^2$.

7. Ekspansikan $(w+31)^2$.

8. Ekspansikan $(z-37)^2$.

9. Ekspansikan $(x+48)^2$.

10. Ekspansikan $(a-57)^2$.

11. Ekspansikan $(5b+11)^2$.

12. Ekspansikan $(6p-13)^2$.

13. Ekspansikan $(8m+9)^2$.

14. Ekspansikan $(7q-12)^2$.

15. Ekspansikan $(9w+14)^2$.

16. Ekspansikan $(11z-7)^2$.

##### B. Dua peubah, pangkat lebih tinggi

Koefisien merupakan bagian basis yang harus dikuadratkan. Dua peubah tidak dianggap sama kecuali diberi nilai sama.

17. Ekspansikan $(4x+9y)^2$.

18. Ekspansikan $(11a-6b)^2$.

19. Ekspansikan $(13u+4v)^2$.

20. Ekspansikan $(7r-9s)^2$.

21. Ekspansikan $(2h^{2}+3k)^2$.

22. Ekspansikan $(5p^{3}-7q^{2})^2$.

23. Ekspansikan $(9a^{2}+11b^{2})^2$.

24. Ekspansikan $(8m-3n^{3})^2$.

25. Ekspansikan $(6y^{4}+5z^{2})^2$.

26. Ekspansikan $(3r-17t^{2})^2$.

27. Ekspansikan $(x^{2}+x)^2$.

28. Ekspansikan $(4x^{2}-7x)^2$.

##### C. Koefisien rasional (pecahan dan desimal)

Jawaban boleh dalam bentuk rasional tepat. Saat menguadratkan desimal, boleh mengubahnya dahulu menjadi pecahan.

29. Ekspansikan $(x+\frac{3}{5})^2$.

30. Ekspansikan $(m-\frac{7}{9})^2$.

31. Ekspansikan $(t+\frac{5}{8})^2$.

32. Ekspansikan $(z-\frac{11}{12})^2$.

33. Ekspansikan $(\frac{4}{7}a+\frac{2}{11}b)^2$.

34. Ekspansikan $(\frac{3}{8}p-\frac{5}{6}q)^2$.

35. Ekspansikan $(\frac{7}{3}h+\frac{5}{12})^2$.

36. Ekspansikan $(\frac{2}{5}k-\frac{13}{9})^2$.

37. Ekspansikan $(x+2{,}4)^2$.

38. Ekspansikan $(a-0{,}17)^2$.

39. Ekspansikan $(y+6{,}03)^2$.

40. Ekspansikan $(z-1{,}009)^2$.

41. Ekspansikan $(0{,}3u+1{,}6v)^2$.

42. Ekspansikan $(0{,}4w-0{,}09y)^2$.

43. Ekspansikan $(a+0{,}025)^2$.

44. Ekspansikan $(2{,}05r-0{,}125s)^2$.

##### D. Hasil kali konjugat

Periksa bahwa susunan kedua bagian sama kecuali tanda bagian kedua; beberapa soal sengaja membalik urutan faktor.

45. Ekspansikan $(a-13)(a+13)$.

46. Ekspansikan $(p+16)(p-16)$.

47. Ekspansikan $(t-21)(t+21)$.

48. Ekspansikan $(z+25)(z-25)$.

49. Ekspansikan $(s-37)(s+37)$.

50. Ekspansikan $(h+42)(h-42)$.

51. Ekspansikan $(4x-9)(4x+9)$.

52. Ekspansikan $(7a+11)(7a-11)$.

53. Ekspansikan $(8m-5n)(8m+5n)$.

54. Ekspansikan $(3p+13q)(3p-13q)$.

55. Ekspansikan $(4h^{2}-5k)(4h^{2}+5k)$.

56. Ekspansikan $(11r^{3}+2s^{2})(11r^{3}-2s^{2})$.

57. Ekspansikan $(w-\frac{4}{5})(w+\frac{4}{5})$.

58. Ekspansikan $(u+\frac{5}{11})(u-\frac{5}{11})$.

59. Ekspansikan $(3v-\frac{7}{10})(3v+\frac{7}{10})$.

60. Ekspansikan $(\frac{2}{7}a+\frac{3}{4}b)(\frac{2}{7}a-\frac{3}{4}b)$.

61. Ekspansikan $(0{,}8m-2{,}3)(0{,}8m+2{,}3)$.

62. Ekspansikan $(1{,}5p+0{,}06q)(1{,}5p-0{,}06q)$.

##### E. Pola, pembuktian dan pelabelan

Di sini skor ditentukan oleh alasan, bukan hanya bentuk akhir.

63. Ekspansikan $(u+v)^2$ dengan empat hasil kali terpisah dan sebutkan hukum yang membuat dua hasil kali silang dapat digabung.

64. Buktikan $(u-v)^2=u^2-2uv+v^2$ tanpa menggunakan identitas kuadrat jumlah yang sudah jadi.

65. Buktikan bahwa hasil kali $(u-v)(u+v)$ hanya menyisakan dua kuadrat.

66. Pada $(9r+2s)^2$, beri label: kuadrat bagian pertama, kontribusi silang gabungan, kuadrat bagian kedua.

67. Pada $(12u-5v)^2$, beri label ketiga kontribusi beserta tanda aljabarnya.

68. Pada $(15a-8b)(15a+8b)$, beri label kuadrat pertama, dua suku yang saling meniadakan, dan kuadrat yang dikurangkan.

69. Salah atau benar sebagai identitas: $(3x+4)^2=9x^2+16$. Berikan contoh penyangkal dan koreksi.

70. Salah atau benar sebagai identitas: $(x-14)^2=x^2-196$. Berikan satu penyangkal.

71. Identifikasi apakah $(7+q)(q-7)$ dapat memakai rumus konjugat.

72. Ekspansikan $(m+13)(m-6)$; mengapa tidak sah menghilangkan suku tengah?

73. Gunakan identitas untuk menghitung $298^2$.

74. Gunakan pasangan konjugat untuk menghitung $84\cdot76$.

75. Tentukan $c$ agar $(3x+c)^2=9x^2+54x+81$ menjadi identitas dalam $x$.

76. Apakah $4y^2+10y+9$ sama dengan $(2y+3)^2$? Jelaskan.

77. Tuliskan $16x^2-72x+81$ sebagai kuadrat satu binomial.

78. Tuliskan $121p^2-25q^4$ sebagai hasil kali dua binomial.

79. Hitung ekspansi $-(2x-5)^2$.

80. Sederhanakan $(3x+7)^2+(3x-7)^2$ menggunakan dua identitas.

81. Untuk pasangan real mana $(a+b)^2=a^2+b^2$ berlaku?

82. Tentukan tanda numerik $-2ab$ saat $a=-4,b=6$, dan jelaskan mengapa berbeda dengan tanda tertulis.

##### F. Domain alami dan peran peubah

Untuk soal satu masukan, anggap peubah di ruas kanan adalah peubah bebas, kecuali peran lain disebutkan. Semua nilai dalam real, kecuali ditentukan lain. Selalu tulis alasan larangan.

83. Tentukan domain $C=13x-28$.

84. Tentukan domain $r=14-3t$.

85. Tentukan domain $s=7p^2-5p+11$.

86. Tentukan domain $w=6a^3+19$.

87. Tentukan domain $g=-9q$.

88. Tentukan domain $v=17h$.

89. Tentukan domain $b=\frac{3r+8}{25}$.

90. Tentukan domain $z=\frac{7}{m}$.

91. Tentukan domain $u=\frac{-11}{p}$.

92. Tentukan domain $s=\frac{t+9}{t}$.

93. Tentukan domain $h=\frac{6q}{q-13}$.

94. Tentukan domain $t=\frac{12}{u+8}$.

95. Tentukan domain $p=\frac{7m^2}{m-15}$.

96. Tentukan domain $x=\frac{4}{d+11}$.

97. Tentukan domain $r=\frac{5w-6}{w+9}$.

98. Tentukan domain $y=\frac{(p-8)(p+3)}{p-8}$.

99. Tentukan domain $g=\frac{1}{t+5}+\frac{2}{t-14}$.

100. Tentukan domain $z=\frac{4}{(v-11)^2}$.

101. Pada $P=17r-5$ dengan $r$ dipilih, sebutkan peubah bebas, bergantung dan konstanta.

102. Pada $Q=-6a^2b$ dengan $a,b$ dipilih bebas sebagai real, tentukan masukan dan keluaran. Evaluasi pada $a=2,b=-3$.

103. Pada $r=19z+8$ jika $r$ dipilih dan $z$ dihitung, tuliskan bentuk $z$.

104. Apakah $y^2=h$ menentukan tepat satu $y$ untuk seluruh $h>0$?

105. Untuk $d=26t$ dengan $t$ waktu sejak mulai perjalanan tanpa batas atas dinyatakan, berikan domain fisik dan domain alami.

106. Untuk $m=4{,}6t^2$ yang memodelkan jarak jatuh dari permulaan hingga 4 detik, tentukan domain konteks.

107. Ongkos $C=27n+85$ untuk jumlah buku $n$ yang dipesan minimal 1. Maksimal 80 buku; berikan domain.

108. Jika $0\leq s\leq16$ merupakan syarat model dengan $Q=5/(s-12)$, berikan domain gabungan.

109. Jika $B=2/(p+1)$ dan $p$ hanya dari bilangan cacah, apakah $p=0$ sah?

110. Jika $q=\sqrt{u+8}$, tentukan domain real.

111. Jika $q=2/\sqrt{u+8}$, tentukan domain.

112. Jelaskan mengapa domain $(m^2-25)/(m-5)$ bukan seluruh real, padahal hasil penyederhanaannya linear.

##### G. Review kumulatif

Campurkan keterampilan dari §4.7.7 dan §4.8.7 sumber R2; jangan mengabaikan syarat dari bab sebelumnya.

113. Sederhanakan $(m^4n^0k^2)^6$ dengan konvensi pangkat nol dari Bab 2.3 A.

114. Hitung $5^{-2}\cdot3^{-1}$ sebagai pecahan tepat.

115. Ekspansikan $(b+15)(b-9)$.

116. Ekspansikan $(8m-5)(3m+7)$.

117. Ekspansikan $(p+8)(p^2-3p+9)$.

118. Sebutkan hukum yang membenarkan $7y^3x=7xy^3$.

119. Sederhanakan $\frac{s^{4k+7}}{s^3}$ pada $s\ne0$ dan $k$ integer.

120. Apa yang dijelaskan nilai mutlak: jarak ke titik nol atau arah dari nol? Beri contoh.

121. Ekspansikan $(h-17)^2$.

122. Ekspansikan $(6z+11)(6z-11)$.

#### 10. Pembahasan latihan

Coba terlebih dahulu tanpa kunci. Pada soal ekspansi, baris pembahasan menunjukkan kuadrat bagian-bagian serta suku silang yang relevan. Jika hasilmu tidak sama, kembali ke perkalian empat bagian. Bentuk jawaban yang urutannya berbeda tetap benar bila koefisien suku identik.

##### A. Kuadrat binomial satu peubah

1. $(x)^2+2(x)(11)+(11)^2=x^{2}+22x+121$.

2. $(a)^2-2(a)(14)+(14)^2=a^{2}-28a+196$.

3. $(b)^2+2(b)(16)+(16)^2=b^{2}+32b+256$.

4. $(p)^2-2(p)(19)+(19)^2=p^{2}-38p+361$.

5. $(m)^2+2(m)(23)+(23)^2=m^{2}+46m+529$.

6. $(q)^2-2(q)(26)+(26)^2=q^{2}-52q+676$.

7. $(w)^2+2(w)(31)+(31)^2=w^{2}+62w+961$.

8. $(z)^2-2(z)(37)+(37)^2=z^{2}-74z+1369$.

9. $(x)^2+2(x)(48)+(48)^2=x^{2}+96x+2304$.

10. $(a)^2-2(a)(57)+(57)^2=a^{2}-114a+3249$.

11. $(5b)^2+2(5b)(11)+(11)^2=25b^{2}+110b+121$.

12. $(6p)^2-2(6p)(13)+(13)^2=36p^{2}-156p+169$.

13. $(8m)^2+2(8m)(9)+(9)^2=64m^{2}+144m+81$.

14. $(7q)^2-2(7q)(12)+(12)^2=49q^{2}-168q+144$.

15. $(9w)^2+2(9w)(14)+(14)^2=81w^{2}+252w+196$.

16. $(11z)^2-2(11z)(7)+(7)^2=121z^{2}-154z+49$.

##### B. Dua peubah, pangkat lebih tinggi

17. $(4x)^2+2(4x)(9y)+(9y)^2=16x^{2}+72xy+81y^{2}$.

18. $(11a)^2-2(11a)(6b)+(6b)^2=121a^{2}-132ab+36b^{2}$.

19. $(13u)^2+2(13u)(4v)+(4v)^2=169u^{2}+104uv+16v^{2}$.

20. $(7r)^2-2(7r)(9s)+(9s)^2=49r^{2}-126rs+81s^{2}$.

21. $(2h^{2})^2+2(2h^{2})(3k)+(3k)^2=4h^{4}+12h^{2}k+9k^{2}$.

22. $(5p^{3})^2-2(5p^{3})(7q^{2})+(7q^{2})^2=25p^{6}-70p^{3}q^{2}+49q^{4}$.

23. $(9a^{2})^2+2(9a^{2})(11b^{2})+(11b^{2})^2=81a^{4}+198a^{2}b^{2}+121b^{4}$.

24. $(8m)^2-2(8m)(3n^{3})+(3n^{3})^2=64m^{2}-48mn^{3}+9n^{6}$.

25. $(6y^{4})^2+2(6y^{4})(5z^{2})+(5z^{2})^2=36y^{8}+60y^{4}z^{2}+25z^{4}$.

26. $(3r)^2-2(3r)(17t^{2})+(17t^{2})^2=9r^{2}-102rt^{2}+289t^{4}$.

27. $(x^{2})^2+2(x^{2})(x)+(x)^2=x^{4}+2x^{3}+x^{2}$.

28. $(4x^{2})^2-2(4x^{2})(7x)+(7x)^2=16x^{4}-56x^{3}+49x^{2}$.

##### C. Koefisien rasional (pecahan dan desimal)

29. $(x)^2+2(x)(\frac{3}{5})+(\frac{3}{5})^2=x^{2}+\frac{6}{5}x+\frac{9}{25}$.

30. $(m)^2-2(m)(\frac{7}{9})+(\frac{7}{9})^2=m^{2}-\frac{14}{9}m+\frac{49}{81}$.

31. $(t)^2+2(t)(\frac{5}{8})+(\frac{5}{8})^2=t^{2}+\frac{5}{4}t+\frac{25}{64}$.

32. $(z)^2-2(z)(\frac{11}{12})+(\frac{11}{12})^2=z^{2}-\frac{11}{6}z+\frac{121}{144}$.

33. $(\frac{4}{7}a)^2+2(\frac{4}{7}a)(\frac{2}{11}b)+(\frac{2}{11}b)^2=\frac{16}{49}a^{2}+\frac{16}{77}ab+\frac{4}{121}b^{2}$.

34. $(\frac{3}{8}p)^2-2(\frac{3}{8}p)(\frac{5}{6}q)+(\frac{5}{6}q)^2=\frac{9}{64}p^{2}-\frac{5}{8}pq+\frac{25}{36}q^{2}$.

35. $(\frac{7}{3}h)^2+2(\frac{7}{3}h)(\frac{5}{12})+(\frac{5}{12})^2=\frac{49}{9}h^{2}+\frac{35}{18}h+\frac{25}{144}$.

36. $(\frac{2}{5}k)^2-2(\frac{2}{5}k)(\frac{13}{9})+(\frac{13}{9})^2=\frac{4}{25}k^{2}-\frac{52}{45}k+\frac{169}{81}$.

37. $(x)^2+2(x)(2{,}4)+(2{,}4)^2=x^{2}+\frac{24}{5}x+\frac{144}{25}$.

38. $(a)^2-2(a)(0{,}17)+(0{,}17)^2=a^{2}-\frac{17}{50}a+\frac{289}{10000}$.

39. $(y)^2+2(y)(6{,}03)+(6{,}03)^2=y^{2}+\frac{603}{50}y+\frac{363609}{10000}$.

40. $(z)^2-2(z)(1{,}009)+(1{,}009)^2=z^{2}-\frac{1009}{500}z+\frac{1018081}{1000000}$.

41. $(0{,}3u)^2+2(0{,}3u)(1{,}6v)+(1{,}6v)^2=\frac{9}{100}u^{2}+\frac{24}{25}uv+\frac{64}{25}v^{2}$.

42. $(0{,}4w)^2-2(0{,}4w)(0{,}09y)+(0{,}09y)^2=\frac{4}{25}w^{2}-\frac{9}{125}wy+\frac{81}{10000}y^{2}$.

43. $(a)^2+2(a)(0{,}025)+(0{,}025)^2=a^{2}+\frac{1}{20}a+\frac{1}{1600}$.

44. $(2{,}05r)^2-2(2{,}05r)(0{,}125s)+(0{,}125s)^2=\frac{1681}{400}r^{2}-\frac{41}{80}rs+\frac{1}{64}s^{2}$.

##### D. Hasil kali konjugat

45. $(a)^2-(13)^2=a^{2}-169$.

46. $(p)^2-(16)^2=p^{2}-256$.

47. $(t)^2-(21)^2=t^{2}-441$.

48. $(z)^2-(25)^2=z^{2}-625$.

49. $(s)^2-(37)^2=s^{2}-1369$.

50. $(h)^2-(42)^2=h^{2}-1764$.

51. $(4x)^2-(9)^2=16x^{2}-81$.

52. $(7a)^2-(11)^2=49a^{2}-121$.

53. $(8m)^2-(5n)^2=64m^{2}-25n^{2}$.

54. $(3p)^2-(13q)^2=9p^{2}-169q^{2}$.

55. $(4h^{2})^2-(5k)^2=16h^{4}-25k^{2}$.

56. $(11r^{3})^2-(2s^{2})^2=121r^{6}-4s^{4}$.

57. $(w)^2-(\frac{4}{5})^2=w^{2}-\frac{16}{25}$.

58. $(u)^2-(\frac{5}{11})^2=u^{2}-\frac{25}{121}$.

59. $(3v)^2-(\frac{7}{10})^2=9v^{2}-\frac{49}{100}$.

60. $(\frac{2}{7}a)^2-(\frac{3}{4}b)^2=\frac{4}{49}a^{2}-\frac{9}{16}b^{2}$.

61. $(0{,}8m)^2-(2{,}3)^2=\frac{16}{25}m^{2}-\frac{529}{100}$.

62. $(1{,}5p)^2-(0{,}06q)^2=\frac{9}{4}p^{2}-\frac{9}{2500}q^{2}$.

##### E. Pola, pembuktian dan pelabelan

63. Distribusi memberi $u^2+uv+vu+v^2$. Komutativitas real memberi $uv=vu$, sehingga $u^2+2uv+v^2$.

64. $(u-v)(u-v)=u^2-uv-vu+v^2=u^2-2uv+v^2$ karena distribusi, komutativitas dan aturan tanda.

65. Distribusi menghasilkan $u^2+uv-vu-v^2$; komutativitas dan invers aditif membuat $uv-vu=0$.

66. $81r^2$ berasal dari bagian pertama, $36rs$ dari dua $18rs$, dan $4s^2$ dari bagian kedua.

67. Bagian pertama $144u^2$; interaksi $2(12u)(-5v)=-120uv$; bagian kedua $25v^2$.

68. $225a^2$; silang $+120ab$ dan $-120ab$; kontribusi terakhir $-64b^2$.

69. Salah; $x=1$ memberi 49 vs 25. Bentuk benar $9x^2+24x+16$.

70. Salah; pada $x=0$ bentuk asal 196 dan kanan $-196$. Ekspansi $x^2-28x+196$.

71. Ya, ubah urutan jumlah menjadi $q+7$, lalu $q^2-49$.

72. $m^2+7m-78$; interaksi $13m$ dan $-6m$ tidak saling meniadakan.

73. $(300-2)^2=90000-1200+4=88804$.

74. $(80+4)(80-4)=6400-16=6384$.

75. Suku tengah $6cx=54x$, jadi $c=9$; konstanta $81$ cocok.

76. Tidak, kontribusi silang adalah $12y$, bukan $10y$.

77. $(4x-9)^2$ karena $2(4x)(9)=72x$.

78. $(11p+5q^2)(11p-5q^2)$.

79. $-(4x^2-20x+25)=-4x^2+20x-25$.

80. $18x^2+98$, karena silang terhapus dan kuadrat luar masing-masing berjumlah dua kali.

81. Tepat ketika $2ab=0$, yakni $a=0$ atau $b=0$.

82. $-2\cdot(-4)\cdot6=48>0$. Tanda tertulis minus mengalikan hasil kali bertanda.

##### F. Domain alami dan peran peubah

83. $\mathbb R$; polinomial linear.

84. $\mathbb R$; polinomial.

85. $\mathbb R$; kuadrat polinomial.

86. $\mathbb R$; pangkat bulat positif.

87. $\mathbb R$; perkalian real.

88. $\mathbb R$; perkalian real tanpa konteks tambahan.

89. $\mathbb R$; penyebut tetap 25.

90. $\mathbb R\setminus\{0\}$; $m\ne0$.

91. $\mathbb R\setminus\{0\}$; $p\ne0$ walau pembilang negatif.

92. $\mathbb R\setminus\{0\}$; $t\ne0$; pembilang nol pada $-9$ diizinkan.

93. $\mathbb R\setminus\{13\}$; $q-13\ne0$.

94. $\mathbb R\setminus\{-8\}$; $u+8\ne0$.

95. $\mathbb R\setminus\{15\}$; $m-15\ne0$.

96. $\mathbb R\setminus\{-11\}$; $d+11\ne0$.

97. $\mathbb R\setminus\{-9\}$; $w+9\ne0$.

98. $\mathbb R\setminus\{8\}$; pencoretan sah hanya untuk $p\ne8$.

99. $\mathbb R\setminus\{-5,14\}$; kedua penyebut harus nonnol.

100. $\mathbb R\setminus\{11\}$; kuadrat penyebut nol tepat pada $v=11$.

101. $r$ bebas, $P$ bergantung, 17 dan $-5$ konstanta.

102. Masukan pasangan $(a,b)$, keluaran $Q$; $Q=-6\cdot4\cdot(-3)=72$.

103. $z=(r-8)/19$; $r$ bebas dalam cara pemakaian ini.

104. Tidak, ada dua nilai $\pm\sqrt{h}$. Jika $y\geq0$ ditetapkan, barulah unik.

105. Fisik $[0,\infty)$; alami $\mathbb R$.

106. $[0,4]$; input waktu harus berada di jendela yang ditetapkan.

107. $\{1,2,\ldots,80\}$; hitungan buku integer.

108. $[0,12)\cup(12,16]$.

109. Ya, penyebut 1 dan 0 termasuk bilangan cacah; seluruh cacah sah karena $-1$ tidak termasuk.

110. $[-8,\infty)$ karena $u+8\geq0$.

111. $(-8,\infty)$ karena isi akar harus positif.

112. $m-5\ne0$; identitas selisih kuadrat memberi bentuk $m+5$ hanya pada $m\ne5$.

##### G. Review kumulatif

113. $m^{24}k^{12}$ untuk $n\ne0$ pada ekspresi angka asal.

114. $1/(25\cdot3)=1/75$.

115. $b^2+6b-135$.

116. $24m^2+41m-35$.

117. $p^3+5p^2-15p+72$.

118. Asosiativitas untuk pengelompokan faktor dan komutativitas perkalian untuk pertukaran dua faktor.

119. $s^{4k+4}$; hukum hasil bagi pangkat integer berlaku untuk basis nonnol.

120. Jarak ke nol. Misalnya $\lvert-12\rvert=12=\lvert12\rvert$ walaupun tanda berlawanan.

121. $h^2-34h+289$.

122. $36z^2-121$.

#### 11. Evaluasi penguasaan tanpa kunci

Kerjakan mandiri; untuk soal 1–3, 12, 13, 19 dan 20 jawaban yang hanya berupa rumus tidak cukup. Jangan melihat pembahasan latihan sebelumnya.

1. Buktikan kuadrat penjumlahan tanpa mulai dari rumus jadi; tunjukkan asal $2uv$.

2. Buktikan kuadrat selisih dengan distribusi langsung dan dengan substitusi bagian kedua bertanda.

3. Buktikan identitas konjugat; jelaskan peran komutativitas.

4. Ekspansikan $(12a+7b)^2$ dan labeli tiga kontribusi.

5. Ekspansikan $(9x^2-2y)^2$.

6. Ekspansikan $\left(\frac{3}{11}r-\frac{2}{7}s\right)^2$.

7. Ekspansikan $(x-1{,}17)^2$ dalam koefisien rasional tepat.

8. Ekspansikan $(5p^3-8q)(5p^3+8q)$.

9. Ekspansikan $\left(u+\frac{3}{10}\right)\left(u-\frac{3}{10}\right)$.

10. Tanpa perkalian bersusun, hitung $192\cdot208$ dan jelaskan pola.

11. Tentukan koefisien $j$ agar $(7x+j)^2=49x^2-84x+36$ sebagai identitas.

12. Berikan kontra-contoh terhadap pernyataan $(u-v)^2=u^2-v^2$. Koreksi pernyataan.

13. Tulis $81m^2-110n^2$ sebagai selisih kuadrat dan hasil kali dengan koefisien real; jelaskan mengapa ini tidak memberi pasangan konjugat dengan kedua koefisien integer secara langsung.

14. Pada $F=18pq^2$, tentukan peran semua huruf bila $p,q$ dipilih sebagai masukan; beri satu pasangan dan hasil.

15. Tentukan domain alami $L=\frac{6r^2+9}{r+17}$ dan apakah $r=0$ sah.

16. Tentukan domain alami $T=(12x-41)/19$.

17. Tentukan domain asli dan sederhanakan $\frac{(s+9)(s-8)}{s-8}$.

18. Biaya $B=19k+40$ untuk banyak komponen integer antara 3 dan 40. Tentukan domain alami dan domain konteks.

19. Untuk $f=\frac{3}{\sqrt{w-6}}$, tentukan domain real beserta dua alasannya.

20. Jelaskan mengapa domain dan kesetaraan nilai pada domain bersama merupakan dua aspek berbeda; berikan contoh orisinal.

**Kriteria lulus:** target minimal 16 dari 20, dan kamu harus mampu membuktikan ketiga identitas tanpa menghafal tanda, menyatakan semua larangan domain yang relevan serta membedakan domain konteks dari domain alami. Jika salah soal pembuktian, ulangi bagian 2–4 dan jelaskan dengan kata-katamu sendiri. Jika salah domain, ulangi bagian 6–7 dengan menandai operasi yang tidak terdefinisi sebelum menyederhanakan.

#### 12. Ringkasan dan arah selanjutnya

- Kuadrat jumlah/selisih mempunyai tiga kontribusi: kuadrat dua bagian dan interaksi dua kali. Pasangan konjugat menghasilkan selisih kuadrat karena interaksi saling meniadakan.
- Nilai numerik suku tidak selalu ditentukan oleh tanda yang tampak pada ekspresinya. Nama bentuk dan derajat polinomial harus dibedakan dari nilai setelah substitusi.
- Peran bebas/bergantung adalah peran dalam aturan pemakaian persamaan. Peubah bebas dipilih dari domain, bukan dari nilai yang sewenang-wenang; model dapat mempersempit domain alami.
- Pembagian mensyaratkan penyebut tidak nol. Pencoretan, faktorisasi, ekspansi dan penyusunan ulang tidak dengan sendirinya mengubah domain aturan asal.
- Kredibilitas suatu rumus berasal dari bukti dan syarat, bukan dari sekumpulan contoh yang cocok. Rumus model juga memerlukan asumsi tentang dunia yang dimodelkan.

Selanjutnya kita audit penuh pembahasan awal tentang bahasa ekspresi dan persamaan (§4.2–4.3) serta komponen penguasaan R2 Bab 4. Baru setelah celah sumber itu ditutup, Bab 3.2 mengembangkan cara membaca produk dan jumlah secara terbalik untuk faktorisasi.

**Rujukan:** [R2](REFERENCES.md#r2) §§4.7–4.8, hlm. 239–249 (sampai awal §4.9); [H10](REFERENCES.md#h10), [H24](REFERENCES.md#h24), [H26](REFERENCES.md#h26) untuk etimologi. Seluruh latihan dan evaluasi merupakan kreasi Math-Machine, bukan salinan soal sumber.

### High School Geometry

[Peta geometri sekolah](books/basic-math/geometry/README.md)

#### Bab 5.1 — Titik, garis, ruas, jarak, dan bidang

*Basic Math · High School Geometry · Bagian pertama*

[Daftar isi Geometri sekolah](books/basic-math/geometry/README.md) · [Kembali ke Basic Math](books/basic-math/README.md)

##### 1. Mengapa geometri memerlukan objek yang tidak bisa kita gambar secara sempurna?

Ambil lembar kertas dan sebuah pensil. Buat tiga titik; beri nama A, B, dan C. Letakkan penggaris sehingga salah satu sisinya melewati A dan B, lalu tarik suatu garis. Coba pindahkan penggaris itu sedikit sambil tetap mengharuskannya melewati A dan B. Kamu akan menemukan bahwa arah penggaris tidak lagi bebas.

Pengalaman itu memunculkan suatu ide mendasar: dua titik berbeda menentukan satu garis lurus. Tetapi gambar pada kertas belum merupakan garis matematis. Pensil menghasilkan goresan dengan tebal tertentu; garis yang digambar berhenti di tepi kertas. Dalam geometri, kita mengabaikan sifat-sifat fisik yang tidak dibutuhkan: garis ideal tidak memiliki ketebalan dan tidak berhenti di ujung kertas.

Serge Lang dan Gene Murrow menyusun geometri sekolah dengan menghubungkan fakta geometris, aljabar, dan representasi koordinat. Mereka juga menekankan alasan logis tanpa menjadikan formalitas penulisan bukti sebagai hambatan awal. Di sini kita memakai pendekatan serupa, tetapi mengembangkan penjelasan, diagram, contoh, dan latihan baru dengan tempo yang lebih bertahap.

*Kredit pedagogis:* [R8, Lang–Murrow, edisi kedua 1988, Introduction hlm. ix–xii](REFERENCES.md#r8). Bagian pendahuluan dan Bab 1 §1–§2 telah dibaca dari edisi yang tersedia. Naskah ini bukan terjemahan atau pengganti buku tersebut.

###### Prasyarat

Kamu perlu mengerti bilangan, kesetaraan, penjumlahan, pengurangan, koordinat garis bilangan dan unit pengukuran. Baca [Bab 0.1](books/basic-math/ch00-01-numbers.md) bila perlu. Istilah domain dan himpunan telah diperkenalkan pada [Bab 1.1](books/basic-math/ch01-01-language.md). Tidak diperlukan Pythagoras, trigonometri, kalkulus, atau komputasi.

###### Target penguasaan

Pada akhir bagian ini kamu dapat:

1. Membedakan titik, garis, ruas garis, sinar garis, dan bidang.
2. Menjelaskan perbedaan objek geometri ideal dengan representasi fisiknya.
3. Menggunakan aturan keberadaan dan keunikan garis dengan syarat yang tepat.
4. Menjelaskan arti garis berpotongan, sejajar, dan berimpit, termasuk konvensi Lang–Murrow.
5. Mendefinisikan segitiga secara tepat, termasuk kasus tiga titik segaris.
6. Membedakan kesamaan ruas dengan kesamaan panjang.
7. Memahami jarak, sifat dasarnya, ketaksamaan segitiga, dan kasus persamaan.
8. Memberi alasan mengapa eksperimen dengan penggaris tidak dengan sendirinya merupakan bukti geometris.

##### 2. Kamus pertama: apa sebenarnya geometri?

| Istilah | Asal leksikal / pembentukan | Makna dalam materi ini |
|---|---|---|
| Geometri (*geometry*) | Yunani geōmetria: gē, bumi; metria, pengukuran | Kajian matematis mengenai bangun, posisi, jarak, ukuran, dan transformasi ruang. |
| Euclidean | Nama Euclid, matematikawan yang menyusun tradisi pembuktian geometri dalam *Elements* | Model geometri bidang yang memakai sifat garis dan paralel sebagaimana akan dinyatakan. |
| Titik (*point*) | Keluarga kata Latin punctum, tanda tusukan | Objek geometris yang menyatakan lokasi; tidak mempunyai panjang atau luas. |
| Garis (*line*) | Keluarga Latin linea, benang atau garis | Objek lurus satu dimensi yang dalam model bidang Euclidean memanjang tanpa batas ke kedua arah. |
| Bidang (*plane*) | Latin planus, datar | Ruang datar dua dimensi ideal. |
| Ruas garis (*line segment*) | Latin segmentum, bagian yang dipotong, berkaitan dengan secare, memotong | Bagian garis di antara dua titik, termasuk kedua ujungnya. |
| Sinar garis (*ray*) | Keluarga kata yang berkaitan dengan Latin radius dan pancaran | Bagian garis berawal pada satu titik dan memanjang tanpa batas ke satu arah. |
| Insidensi (*incidence*) | Berhubungan dengan Latin incidere, jatuh atau terjadi pada sesuatu | Hubungan suatu titik berada pada suatu garis atau bangun. |

Catatan etimologi: kartu di atas memberikan akar leksikal untuk mendorong pemahaman, bukan menyatakan tahun pertama pemakaian matematis jika tidak terverifikasi. Riwayat istilah *geometry* dibahas di [H5, MacTutor](REFERENCES.md#h5). Istilah teknis ditentukan oleh definisinya, bukan oleh arti harfiah kata Yunani atau Latin.

###### 2.1 Mengapa tidak semua geometri mempunyai aturan yang sama?

Dalam bidang datar, garis-garis yang memiliki arah sejajar dapat tetap tak saling bertemu. Pada permukaan bola, dua lingkaran besar yang kita jadikan analog garis geodesik dapat bertemu meskipun dari gambar lokal tampak hampir sejajar. Jadi gagasan “garis” harus ditempatkan di dalam suatu model.

Bab ini terlebih dahulu memilih **bidang Euclidean ideal**. Kita tidak akan mendalilkan sifat bidang datar sebagai kebenaran universal untuk semua jenis ruang. Geometri permukaan lengkung akan ditemukan jauh kemudian, bila diperlukan.

###### 2.2 Posisi versus ukuran

Titik A dan titik B adalah dua nama bagi lokasi. Jika jarak antara kedua lokasi adalah 5 cm, bilangan 5 bukan titik; ia merupakan hasil pengukuran. Demikian pula, gambar titik dengan pensil mungkin memiliki diameter 1 mm, tetapi titik matematis bukan lingkaran berdiameter 1 mm.

Konsep ini mengulang pelajaran aljabar: objek berbeda dari representasinya. Sebuah simbol tidak mengandung seluruh sifat yang diwakilinya.

*Kredit konsep:* [R8, Bab 1 §1, hlm. 1–2](REFERENCES.md#r8), mengenai titik, garis dan bidang. Ilustrasi pensil dan batas model dikembangkan secara orisinal di sini.

##### 3. Satu garis melalui dua titik

###### 3.1 Aksioma sebagai landasan

Ingat **aksioma** dari hukum operasi dalam [Bab 1.2](books/basic-math/ch01-02-operation-laws.md): pernyataan dasar yang diterima dalam model yang sedang dibangun. Kita memilih sifat berikut pada bidang Euclidean:

> Untuk setiap dua titik berbeda, ada tepat satu garis lurus yang memuat keduanya.

Ini membuat dua klaim sekaligus:

- **Keberadaan:** sekurang-kurangnya satu garis melewati dua titik tersebut.
- **Keunikan:** tidak mungkin ada dua garis berbeda yang sama-sama melewati keduanya.

Kata “berbeda” tidak boleh diabaikan. Jika A dan B sebenarnya titik yang sama, ada banyak garis yang dapat melewati satu lokasi tersebut. Kamu dapat memutar penggaris mengelilingi titik itu tanpa batasan arah. Jadi dua nama tidak selalu memberikan dua titik berbeda.

Kita tulis garis melalui A dan B sebagai garis AB:

```math
\overleftrightarrow{AB}.
```

Tanda panah di kedua sisi menyatakan garis yang berlanjut ke dua arah, bukan ruas di antara A dan B. Bila dua titik menentukan garis yang sama, penamaan lain diperbolehkan.

###### 3.2 Bukti menggunakan keunikan

Misalkan A dan B merupakan titik berbeda. Garis g memuat A dan B. Garis h juga memuat A dan B. Apa yang dapat kita simpulkan?

Langkahnya:

1. Hipotesis menjamin bahwa A dan B berbeda.
2. Aksioma menyatakan hanya ada satu garis melalui pasangan titik berbeda ini.
3. Karena g dan h sama-sama memuat pasangan tersebut, keduanya bukan dua garis berbeda.
4. Jadi g = h.

Kita tidak mengandalkan suatu gambar yang terlihat bertumpuk. Kita menggunakan sifat keunikan yang dinyatakan.

**Hipotesis (*hypothesis*)** berasal dari Yunani, gagasan meletakkan suatu asumsi sebagai dasar pembahasan. Dalam bukti, hipotesis ialah syarat yang kita anggap terpenuhi. Kesimpulan hanya dijamin dalam syarat itu. Bila salah satu syarat hilang, bukti perlu diperiksa ulang.

**Kesimpulan (*conclusion*)** adalah pernyataan yang diperoleh pada akhir penalaran. Ia harus mengikuti hipotesis dan aturan yang sah, bukan sekadar tampak masuk akal.

Pada teorema tadi, jika A dan B tidak berbeda, langkah 2 tidak berlaku untuk pasangan tersebut. Ini contoh konkret mengapa membaca hipotesis sama pentingnya dengan membaca hasil.

*Kredit:* [R8, Bab 1 §1, hlm. 1, aksioma LIN](REFERENCES.md#r8). Bukti di sini menggunakan rumusan ulang, dengan struktur keberadaan dan keunikan dieksplisitkan.

##### 4. Garis, ruas dan sinar garis

Perhatikan gambar orisinal berikut.

![Tiga objek yang berbeda: garis AB meluas dua arah, ruas AB memiliki dua ujung, sinar dari A melalui B memanjang ke kanan.](books/basic-math/geometry/assets/line-segment-ray.svg)

Garis AB, ruas AB, dan sinar AB dapat berangkat dari dua lokasi yang sama. Tetapi ketiga objek tidak sama.

###### 4.1 Ruas garis

Kita tulis ruas garis antara A dan B dengan:

```math
\overline{AB}.
```

Ruas ini memuat:

- titik A;
- titik B;
- seluruh titik pada garis AB yang berada di antara A dan B.

Tidak memuat titik-titik pada garis yang berada di luar kedua ujung tersebut. Karena definisi “di antara” simetris dalam A dan B, ruas AB dan BA memuat titik-titik yang sama:

```math
\overline{AB}=\overline{BA}.
```

Kedua penulisan mewakili satu objek. Tidak ada arah khusus pada ruas garis tanpa konvensi tambahan.

###### 4.2 Sinar garis

Sinar AB berawal pada A, melewati B, dan terus ke arah yang sama tanpa batas. Kita menulis:

```math
\overrightarrow{AB}.
```

A adalah titik awal. B bukan titik akhir. Ia hanya menentukan arah yang dipilih.

Sinar BA berawal pada B dan melewati A. Bila A dan B berbeda, kedua sinar tersebut tidak sama karena memiliki titik awal dan arah yang berbeda. Masing-masing memuat A dan B, dan kedua sinar bersama-sama mencakup seluruh garis AB.

Mari buktikan bagian terakhir dengan meninjau posisi pada garis:

- Titik di luar A, pada arah menjauhi B, termasuk sinar BA.
- Titik di antara A dan B termasuk kedua sinar.
- Titik di luar B, pada arah menjauhi A, termasuk sinar AB.
- Tidak ada titik yang tidak termasuk salah satu dari ketiga kategori tadi, jika titik itu berada pada garis AB.

Maka setiap titik pada garis tersebut termuat dalam gabungan dua sinar. Kita telah memberi alasan berdasarkan definisi, bukan hanya memandangi gambar.

###### 4.3 Mengapa panjang garis tidak sama dengan jarak A–B?

Jarak A–B mengukur panjang ruas AB. Garis AB tetap memanjang tanpa batas. Karena itu jika A dan B berjarak 6 cm, bukan berarti garis AB “panjangnya 6 cm”.

Sinar AB juga tidak habis di B. Gambar yang berhenti setelah beberapa sentimeter hanya representasi yang terbatas oleh media.

| Objek | Ujung yang dimiliki | Apakah memiliki panjang berhingga pada model ini? |
|---|---|---|
| Garis | Tidak ada ujung | Tidak |
| Ruas AB | A dan B | Ya |
| Sinar AB | A; arah melalui B | Tidak |
| Titik | Bukan ruas; hanya posisi | Tidak mempunyai panjang sebagai titik |

*Kredit:* [R8, Bab 1 §1, hlm. 1–2](REFERENCES.md#r8). Definisi garis, ruas, sinar, dan notasi dipelajari dari bagian tersebut; diagram dan uraian kasus disusun sendiri. [H5](REFERENCES.md#h5) juga mencatat sejarah notasi geometri. Kita menggunakan notasi panah lazim untuk membedakan objek dengan jelas.

##### 5. Garis berpotongan, sejajar, dan berimpit

###### 5.1 Kamus istilah

**Berpotongan (*intersection*).** Latin inter, di antara, dan keluarga kata secare, memotong; dalam teori himpunan, intersection adalah objek yang terdiri dari anggota yang sama-sama berada dalam dua himpunan. Dua garis berpotongan ketika memiliki titik bersama.

**Sejajar (*parallel*).** Unsur Yunani para, di samping, dan allēlōn, satu sama lain. Dua garis sejajar dalam arti intuitif memiliki arah sama dan tidak saling melintas. Kita perlu menentukan konvensi mengenai garis yang identik.

**Berimpit (*coincident*).** Co- menyatakan bersama; dalam geometri, dua garis berimpit apabila kedua nama garis mewakili himpunan titik yang sama. Mereka bukan dua garis berbeda.

**Refleksif, simetris, transitif** adalah sifat hubungan, dipelajari sebelumnya dalam aljabar. Ketiganya menjelaskan apakah hubungan berlaku terhadap objek sendiri, dapat dibalik, dan dapat dirangkai.

###### 5.2 Konvensi yang kita pilih

Banyak buku sekolah mendefinisikan garis sejajar sebagai *dua garis berbeda* di bidang yang tidak pernah bertemu. Lang–Murrow menggunakan konvensi yang lebih luas: sebuah garis dianggap sejajar dengan dirinya sendiri. Konvensi tersebut berguna ketika menyatakan garis unik melalui titik P yang sejajar dengan g, termasuk saat P sebenarnya berada pada g.

Math-Machine mengikuti konvensi Lang–Murrow untuk hubungan paralel umum:

- g ∥ h jika g = h, atau jika g dan h berbeda dan tidak mempunyai titik bersama.
- Jika ingin mengatakan dua garis sejajar tanpa berimpit, tuliskan **sejajar berbeda**.

Dalam soal yang mengikuti buku lain dengan syarat “dua garis berbeda”, syarat itu harus dipertahankan. Dengan menyatakan konvensi, kita menghindari pertentangan yang hanya disebabkan penggunaan istilah.

###### 5.3 Tiga kemungkinan

Ambil dua garis berbeda pada bidang Euclidean.

1. Bila tidak memiliki titik bersama, mereka sejajar berbeda.
2. Bila memiliki satu titik bersama, mereka berpotongan.
3. Bila sebenarnya memiliki dua titik bersama, aksioma keunikan garis mengatakan mereka harus merupakan satu garis yang sama. Ini bertentangan dengan asumsi “berbeda”.

Jadi dua garis berbeda tidak mungkin berpotongan dalam dua titik berbeda.

Jika kedua garis sama, semua titiknya merupakan titik bersama. Kita menyebutnya berimpit, bukan perpotongan tunggal.

###### 5.4 Sifat paralel yang digunakan

Kita memilih sifat dasar Euclidean berikut: untuk sebuah garis g dan sembarang titik P, ada tepat satu garis yang melewati P dan sejajar dengan g dalam konvensi kita.

Jika P berada di luar g, garis sejajar tersebut merupakan garis berbeda. Jika P berada pada g, garis unik itu adalah g sendiri.

Sifat berikut juga berlaku pada bidang datar dalam konvensi ini: jika g sejajar h dan h sejajar k, maka g sejajar k. Dalam materi awal ini kita menerima sifat keunikan paralel dan transitivitas sebagai landasan, sebagaimana struktur Lang–Murrow, bukan sebagai kesimpulan dari gambar yang kelihatan paralel.

###### 5.5 Contoh penalaran: garis ketiga

Misalkan g dan h merupakan dua garis sejajar berbeda. Garis k berpotongan dengan g pada satu titik P, dengan k berbeda dari g.

Bisakah k sejajar h?

Anggap k sejajar h. Karena h sejajar g, transitivitas paralel memberi k sejajar g. Namun k berbeda dari g dan berpotongan dengan g di P. Berdasarkan definisi, dua garis berbeda yang sejajar tidak memiliki titik bersama. Terjadi kontradiksi.

Maka k tidak sejajar dengan h. Dalam bidang Euclidean, dua garis yang tidak sejajar pasti berpotongan pada tepat satu titik.

Jenis penalaran yang barusan digunakan disebut argumen melalui **kontradiksi** (*contradiction*). Contra berarti berlawanan; kita menunjukkan dugaan menghasilkan pertentangan terhadap fakta atau hipotesis. Kita menggunakan bentuk sederhana agar pembaca terbiasa. Teknik bukti akan dibahas khusus pada bagian berikutnya.

*Kredit:* [R8, Bab 1 §1, hlm. 2–3](REFERENCES.md#r8), definisi paralel inklusif serta sifat PAR 1–3; contoh penalaran di atas merupakan pengembangan orisinal dengan syarat dituliskan eksplisit.

##### 6. Segitiga: tiga titik belum tentu cukup

###### 6.1 Istilah

**Segitiga (*triangle*).** Terkait Latin triangulum, tri- berarti tiga dan angulus berarti sudut. Bangun datar dengan tiga titik sudut tidak segaris yang dihubungkan tiga ruas.

**Kollinear (*collinear*).** Co- berarti bersama dan linear berkaitan dengan garis. Titik-titik kollinear terletak pada garis lurus yang sama.

**Vertex atau titik sudut.** Latin vertex berhubungan dengan puncak atau titik tempat arah berputar. Pada suatu poligon, vertex adalah titik pertemuan dua sisi. Bentuk jamaknya dalam Inggris adalah vertices.

**Sisi (*side*).** Dalam segitiga, ruas garis yang menghubungkan dua vertex bertetangga. Sisi merupakan objek geometris, panjang sisi merupakan bilangan.

**Daerah segitiga (*triangular region*).** Daerah yang dibatasi oleh tiga sisi segitiga, termasuk batas bila konvensinya tertutup. Bedakan daerah tersebut dari batas tiga ruas.

Diberikan tiga titik A, B dan C yang berbeda dan **tidak segaris**, definisikan segitiga ABC sebagai gabungan ruas AB, BC, dan CA. Kita menuliskannya ΔABC.

```text
            C
           / \
          /   \
         /     \
        A-------B
```

Tiga titik berbeda yang terletak pada satu garis tidak menghasilkan segitiga dengan interior dua dimensi. Gabungan ruasnya hanya bagian satu garis.

```text
        A-------C-------B
```

Mengapa syarat tidak kollinear diperlukan? Karena definisi segitiga menuntut sebuah bangun tertutup yang memiliki tiga sisi sebagai batas daerah. Tiga ruas kollinear tidak membatasi daerah dua dimensi. Kita akan menyebut kasus yang runtuh seperti ini **degenerat**; istilahnya berkaitan dengan degenerate, kehilangan bentuk atau karakter biasa. Dalam bab pertama, kasus tersebut bukan segitiga nondegenerat yang akan kita pelajari.

###### 6.2 Segitiga berdasarkan panjang sisi

Setelah memahami sisi sebagai ruas dan panjangnya sebagai bilangan, kita dapat mengklasifikasi segitiga:

- **Sama sisi (*equilateral*)**, dari aequalis (sama) dan latus (sisi): ketiga sisi memiliki panjang sama.
- **Sama kaki (*isosceles*)**, dari unsur bahasa Yunani yang berarti sama dan kaki: setidaknya dua sisi memiliki panjang sama.
- **Sembarang (*scalene*)**, istilah matematika untuk tiga panjang sisi yang berbeda.

Dengan konvensi “setidaknya dua sisi sama panjang”, segitiga sama sisi juga memenuhi definisi segitiga sama kaki. Bila sebuah soal memakai “tepat dua sisi sama”, ia menggunakan klasifikasi yang berbeda untuk kata sama kaki. Kita akan menyatakan definisi yang dipakai.

Belum semua pasangan atau tiga panjang angka bisa membentuk segitiga. Mengapa? Kita perlu memahami jarak dan syarat tiga sisi dahulu.

*Kredit:* [R8, Bab 1 §1, hlm. 4–5](REFERENCES.md#r8), definisi segitiga, kollinear, dan klasifikasi sisi; kita menekankan syarat nondegenerat dan konvensi inklusif.

##### 7. Jarak adalah bilangan, panjang, dan kesamaan objek

###### 7.1 Definisi jarak

**Jarak (*distance*)** berakar pada keluarga Latin distare, berdiri terpisah. Dalam bidang Euclidean, jarak dua titik P dan Q adalah panjang ruas lurus yang menghubungkan keduanya. Jika P dan Q sama, kita tetapkan jaraknya nol.

Kita tulis

```math
d(P,Q).
```

Huruf d merupakan singkatan notasi distance. P dan Q adalah dua posisi. Hasil d(P,Q) adalah besaran panjang, bukan sebuah titik atau ruas baru.

Dalam pembahasan ini kita memilih satu unit panjang untuk membandingkan nilai. Misalnya jarak 7 cm dan 70 mm adalah ukuran yang sama walaupun angka representasinya berbeda ketika satuan diubah.

###### 7.2 Dua bentuk kesamaan

Misalkan ada ruas AB dengan panjang 4 cm dan ruas CD, di tempat lain, yang juga panjangnya 4 cm.

```math
d(A,B)=d(C,D)=4\ \text{cm}.
```

Apakah kita boleh langsung menyatakan ruas AB = ruas CD?

Tidak. Kesamaan panjang tidak menunjukkan kedua ruas terdiri dari titik-titik yang sama. Satu ruas dapat berada di kiri kertas, dan satu lagi di kanan.

**Kesamaan (*equality*)** menyatakan objek yang sama dalam konteks yang sudah ditetapkan. Dua ruas dengan panjang sama tidak otomatis merupakan ruas yang sama. Nanti kita memperkenalkan **kongruensi** (*congruence*, berkaitan dengan Latin congruere, bersesuaian) untuk membahas bangun yang mempunyai ukuran dan bentuk yang sama sesuai suatu pemetaan yang menjaga jarak. Definisi formal kongruensi belum diperlukan untuk menyamakan angka panjang.

Kita bisa mengatakan “kedua panjang sama” tanpa mengatakan “kedua objek sama”.

Lang–Murrow menekankan perbedaan ini pada bagian mengenai kesamaan; [R8, Bab 1 §1, hlm. 5](REFERENCES.md#r8). Ini salah satu ide yang sangat penting untuk seluruh geometri: nilai ukur yang sama bukan identitas objek.

###### 7.3 Dua sifat dasar jarak

Kita mengasumsikan sifat berikut dalam geometri Euclidean.

1. Jarak tidak negatif:

```math
d(P,Q)\ge 0.
```

2. Jarak nol tepat ketika titik-titik sama:

```math
d(P,Q)=0\quad\Longleftrightarrow\quad P=Q.
```

Tanda ⇔ dibaca “jika dan hanya jika”. Kalimat itu memuat dua implikasi:

- Jika P=Q, maka d(P,Q)=0.
- Jika d(P,Q)=0, maka P=Q.

Keduanya harus benar agar pernyataan dua arah sah. Contoh berbeda: “jika bilangan bulat habis dibagi 10, maka ia genap” benar, tetapi kebalikannya salah. Angka 6 genap tetapi tidak habis dibagi 10.

**Implikasi (*implication*)** dari keluarga Latin implicare, mengaitkan atau melibatkan. Dalam logika, implikasi “jika A maka B” tidak otomatis berarti “jika B maka A”. **Bikondisional (*biconditional*)** memiliki unsur bi-, dua, sehingga menyatakan dua implikasi.

3. Jarak simetris:

```math
d(P,Q)=d(Q,P).
```

Dengan jarak lurus, bergerak dari P menuju Q maupun dari Q menuju P menghasilkan panjang yang sama. Arah perpindahan dapat berlawanan, tetapi jarak tidak memiliki tanda arah.

*Kredit:* [R8, Bab 1 §2, hlm. 8–10](REFERENCES.md#r8), sifat dasar jarak dan penjelasan implikasi dua arah. Contoh genap/habis dibagi sepuluh dikembangkan untuk pembaca Math-Machine.

##### 8. Ketaksamaan segitiga: membandingkan jalan lurus dan jalan memutar

###### 8.1 Rumus dan arti

**Ketaksamaan segitiga (*triangle inequality*)** adalah hubungan yang menyatakan jarak langsung antara dua titik tidak lebih besar daripada jumlah jarak melalui titik ketiga. Dalam bidang Euclidean:

```math
d(A,C)\le d(A,B)+d(B,C).
```

Misalnya kamu ingin pergi dari A ke C. Jalur melalui B mempunyai dua ruas, yaitu AB dan BC. Jarak lurus AC tidak pernah lebih panjang daripada total kedua ruas itu.

Tanda ≤ adalah kurang dari atau sama dengan. Penting: tidak selalu kurang dari. Ada kasus kesamaan.

![Lintasan lurus dengan B berada di antara A dan C menghasilkan persamaan jarak, sedangkan lintasan memutar melalui titik D menghasilkan jumlah jarak lebih besar.](books/basic-math/geometry/assets/triangle-inequality.svg)

Pada kasus B berada di ruas AC:

```math
d(A,B)+d(B,C)=d(A,C).
```

Jika B tidak berada di ruas AC, maka dalam bidang Euclidean:

```math
d(A,B)+d(B,C)>d(A,C).
```

Kasus B di luar ruas AC dapat terjadi meskipun B, A, C segaris. Bayangkan pada garis bilangan, A di 0, C di 6, dan B di 9. Jarak AB=9, BC=3, total 12 padahal AC=6. Ketiganya kollinear, tetapi lintasan melalui B harus melewati C dahulu lalu kembali.

Jadi **tidak kollinear cukup untuk menyebabkan ketaksamaan ketat, tetapi tidak diperlukan**. Yang menentukan kasus kesamaan adalah B terletak pada ruas AC, termasuk ujungnya.

###### 8.2 Bukti dan batas asumsi pada tahap ini

Lang–Murrow memakai ketaksamaan segitiga serta karakterisasi titik pada ruas sebagai sifat dasar yang sesuai intuisi jarak, lalu memperkuat pemahaman melalui konstruksi. Kita mengikuti posisi epistemologis itu pada tahap ini.

Mengukur beberapa segitiga menggunakan penggaris memberi bukti empiris terbatas bahwa intuisi tersebut cocok dengan realitas yang diukur. Pengukuran itu tidak membuktikan ketaksamaan berlaku untuk tak terbatas banyak titik dalam model ideal. Untuk pembuktian analitik yang lebih maju, kita akan membutuhkan rumus jarak dan hubungan aljabar, serta sifat produk dalam. Kita belum mengklaim telah membuktikannya dari definisi titik saja.

Kita dapat menurunkan mahkota konsekuensi dari sifat dasar tersebut. Misalnya batas jarak AC jika d(A,B)=8 cm dan d(B,C)=5 cm.

Dari ketaksamaan segitiga langsung:

```math
d(A,C)\le 8+5=13\ \text{cm}.
```

Untuk batas bawah, gunakan ketaksamaan segitiga dengan urutan titik berbeda:

```math
d(A,B)\le d(A,C)+d(C,B).
```

Dengan simetri jarak d(C,B)=5 cm. Masukkan angka:

```math
8\le d(A,C)+5.
```

Kurangi 5 dari kedua sisi, operasi yang menjaga urutan:

```math
3\le d(A,C).
```

Kedua batas digabungkan:

```math
3\ \text{cm}\le d(A,C)\le13\ \text{cm}.
```

Kita tidak dapat menentukan satu jarak langsung AC tanpa informasi lain, misalnya arah atau sudut di antara ruas. Ini contoh bagaimana suatu teorema dapat memberikan batas meskipun tidak menentukan nilai tunggal.

Jika A,B,C tidak kollinear sehingga benar-benar membentuk segitiga, kedua batasnya ketat:

```math
3\ \text{cm}<d(A,C)<13\ \text{cm}.
```

###### 8.3 Tiga panjang yang diusulkan menjadi sisi segitiga

Diberikan panjang positif 4, 6, dan 12 cm. Bisakah ketiganya membentuk segitiga nondegenerat?

Periksa sisi terpanjang, yaitu 12 cm. Jika dua sisi lain digabungkan, totalnya 10 cm. Ketaksamaan segitiga untuk segitiga nondegenerat mensyaratkan

```math
12<4+6.
```

Tetapi 12 tidak lebih kecil dari 10. Jadi mustahil.

Jika panjang-panjang yang diusulkan 4, 6, dan 10 cm, jumlah dua sisi pendek sama dengan sisi panjang. Ketiga ruas hanya dapat terentang segaris jika tepat memenuhi kesamaan; kita tidak memperoleh segitiga nondegenerat.

Jika panjangnya 4, 6, dan 8 cm, syarat ketaksamaan ketat terpanjang terpenuhi. Dalam geometri Euclidean, tiga panjang positif yang memenuhi semua ketaksamaan segitiga dapat digunakan untuk membangun segitiga. Sufficiency atau kecukupan syarat ini melibatkan fakta mengenai perpotongan dua lingkaran (akan dibangun lebih lanjut). Jangan menyamakan pembuktian bahwa suatu syarat **perlu** dengan pembuktian bahwa ia juga **cukup**.

*Kredit:* [R8, Bab 1 §2, hlm. 8–10](REFERENCES.md#r8), ketaksamaan segitiga, karakterisasi persamaan untuk ruas, dan hubungan panjang. Contoh angka, derivasi batas bawah dan atas, dan penjelasan keperluan/kecukupan disusun orisinal.

##### 9. Lingkaran bukan cakram

**Lingkaran (*circle*)** berhubungan dengan Latin circulus, bentuk cincin kecil. Kita definisikan lingkaran berpusat di O dan berjari-jari r>0 sebagai himpunan semua titik P pada bidang dengan

```math
d(O,P)=r.
```

**Jari-jari (*radius*)** berasal dari Latin radius, jari-jari roda, tongkat atau pancaran. Nilai r menyatakan panjang yang tetap dalam definisi ini.

**Cakram (*disk*)** berhubungan dengan Yunani diskos, benda datar bulat. Cakram tertutup dengan pusat O dan jari-jari r adalah himpunan titik dengan

```math
d(O,P)\le r.
```

Jika radius 4 cm, titik yang berjarak tepat 4 cm berada pada lingkaran dan juga pada batas cakram. Titik berjarak 2 cm berada di dalam cakram tetapi bukan anggota lingkaran. Titik berjarak 5 cm berada di luar keduanya.

![Perbedaan batas lingkaran dan interior cakram.](books/basic-math/geometry/assets/circle-disc.svg)

Dari definisi kita dapat membuktikan sebuah batas jarak yang berguna. Jika P dan Q berada di dalam atau pada batas cakram radius r dengan pusat O, maka d(P,O)≤r dan d(O,Q)≤r. Ketaksamaan segitiga memberi:

```math
d(P,Q)\le d(P,O)+d(O,Q)\le2r.
```

Batas 2r tercapai jika P dan Q berada pada kedua ujung sebuah diameter (ruas melalui pusat yang ujung-ujungnya pada lingkaran). Kita belum menggunakan rumus keliling atau rumus luas lingkaran; hanya definisi dan ketaksamaan.

**Diameter** berakar pada bahasa Yunani, dia- yang berkaitan dengan “melalui” dan metron, ukuran; yang dimaksud di sini ruas melintasi pusat dan panjangnya dua kali radius. Keliling lingkaran membahas panjang batas penuh; luas cakram membahas ukuran daerah. Keduanya konsep berbeda, dipelajari pada bagian selanjutnya.

*Kredit:* [R8, Bab 1 §2, hlm. 10–11](REFERENCES.md#r8), definisi circle/disc dari jarak; pembuktian batas dan ilustrasi disusun sebagai penjelasan tersendiri.

##### 10. Laboratorium pengamatan tanpa komputasi

Alat: kertas, pensil, penggaris, jangka bila tersedia.

###### Eksperimen A — keunikan garis

1. Buat dua tanda kecil berjauhan dan beri label A dan B.
2. Tarik garis lurus dengan penggaris melewati keduanya.
3. Coba gambar garis lain yang berbeda tetapi tetap melewati kedua titik. Apakah bisa dilakukan tanpa melengkung atau menggeser salah satu titik?
4. Sekarang gunakan satu titik saja. Gambarkan tiga garis dengan arah berbeda melalui titik tersebut.
5. Tulis dalam satu kalimat perbedaan satu titik dan dua titik berbeda sebagai syarat menentukan garis.

Catat: hasil pengamatan dapat dipengaruhi ketebalan pensil. Garis matematis tidak mempunyai ketebalan. Eksperimen membentuk intuisi, sedangkan aksioma yang dinyatakan menentukan model ideal.

###### Eksperimen B — ketaksamaan dan kesamaan

Gambar ruas AC sepanjang 9 cm. Pilih tiga kemungkinan B:

- B₁ pada ruas tersebut, 3 cm dari A;
- B₂ di luar ruas searah dari A ke C, 2 cm setelah C;
- B₃ di atas kertas dan tidak berada pada garis AC.

Ukur d(A,B)+d(B,C) pada tiap kasus. Prediksi sebelum mengukur:

- B₁: total 9 cm, kesamaan;
- B₂: total 13 cm, lebih panjang;
- B₃: total lebih dari 9 cm jika ketiga titik tidak kollinear.

Kamu tidak perlu mendapatkan angka desimal yang persis karena pengukuran fisik mempunyai toleransi. “Toleransi” berarti batas penyimpangan yang diterima dari suatu ukuran; nanti verifikasi eksperimental akan memperjelasnya.

*Jangan mengganti teorema dengan hasil penggaris.* Tulis prediksi matematis, angka yang diamati, dan penyebab selisih sebagai tiga hal terpisah.

###### Eksperimen C — batas segitiga dengan jangka

Gambar ruas dasar sepanjang 7 unit. Dengan jangka, coba dua radius dari ujung kiri dan kanan masing-masing 4 unit dan 5 unit. Di mana dua lingkaran berpotongan, kita memperoleh lokasi calon vertex ketiga. Ulangi dengan 2 unit dan 3 unit.

Pada contoh kedua, jumlah radius 5 lebih kecil dari jarak pusat 7, sehingga tidak ada titik bersama. Mengapa? Jika C merupakan titik bersama, ketaksamaan segitiga memberi 7 ≤ 2+3=5, suatu kontradiksi.

Untuk kasus pertama, konstruksi aktual memberi intuisi tentang keberadaan vertex; pembuktian kecukupan ketaksamaan segitiga akan memerlukan fakta perpotongan lingkaran yang dibahas kemudian.

*Kredit metode pedagogis:* [R8, Bab 1 §1 hlm. 6–8 dan Introduction hlm. xi–xii](REFERENCES.md#r8), penggunaan konstruksi untuk menemukan dugaan geometris; seluruh ukuran, prosedur refleksi dan susunan latihan di sini merupakan desain pembelajaran baru.

##### 11. Latihan berjenjang

###### A. Definisi dan notasi

1. Mengapa garis yang panjangnya 5 cm adalah deskripsi yang tidak tepat dalam model bidang Euclidean?
2. Gambarkan garis melalui A dan B, ruas yang menghubungkan A dan B, dan sinar dari B melalui A. Jelaskan titik ujung yang dimiliki setiap objek.
3. Dua nama U dan V ternyata menamai satu titik. Bisakah pasangan nama itu menentukan satu garis unik? Jelaskan.
4. Sebuah titik P terletak pada garis g, dan Q tidak terletak padanya. Manakah klaim insidensi yang benar?
5. Apakah ruas AB=BA? Apakah sinar AB=BA untuk A≠B? Berikan alasan berdasarkan definisi.
6. Jelaskan garis sejajar berbeda dan berimpit. Apakah Lang–Murrow memperbolehkan sebuah garis dianggap sejajar dengan dirinya sendiri?
7. Mengapa tiga titik berbeda yang kollinear tidak menghasilkan segitiga nondegenerat?

###### B. Penalaran

8. Garis g dan h melewati dua titik berbeda R dan S. Jelaskan mengapa g=h.
9. Jika g≠h tetapi memiliki satu titik bersama, dapatkah keduanya memiliki titik bersama lain yang berbeda? Jelaskan.
10. Tulis kedua arah pernyataan d(P,Q)=0 jika dan hanya jika P=Q.
11. Dua ruas terpisah masing-masing mempunyai panjang 8 cm. Apakah kesamaan angka itu membuktikan ruasnya merupakan objek yang sama?
12. Pada garis bilangan A=−2 dan C=5, titik B=1 berada di mana? Hitung tiga jarak dan periksa persamaan.
13. Pada garis bilangan A=−2 dan C=5, titik B=7. Apakah B masih berada pada ruas AC? Hitung total lintasan via B dan bandingkan jarak langsung.
14. Benar atau salah: jika tiga titik kollinear, pasti d(A,B)+d(B,C)=d(A,C). Beri alasan atau contoh penyangkal.

###### C. Jarak dan aplikasi

15. Jarak dari X ke Y adalah 11 m, dan dari Y ke Z adalah 4 m. Tentukan batas bawah dan atas jarak langsung XZ.
16. Bisakah sisi 3,5,6 cm membentuk segitiga nondegenerat? Uji ketiga ketaksamaan.
17. Ulangi untuk sisi 5,6,12 cm.
18. Ulangi untuk sisi 4,9,13 cm, lalu sebutkan peran kasus persamaan.
19. Dua titik P dan Q berada dalam cakram beradius 7 cm. Buktikan batas maksimum jarak P–Q dengan ketaksamaan segitiga.
20. Titik T berjarak 3 cm dari pusat O lingkaran radius 5 cm. Apakah T termasuk lingkaran? Apakah termasuk cakram tertutupnya?
21. Apakah jarak 2 m dan 200 cm sama? Jelaskan beda nilai numerik dan satuan.
22. Suatu model menyatakan jalan antara dua titik melalui lokasi ketiga berjarak 6+9 km. Apakah jarak lurus pasti 15 km? Tulis batas yang dapat dibuktikan dan kondisi kesamaan.
23. Jelaskan perbedaan antara bukti matematis ketaksamaan dan lima pengukuran segitiga yang terlihat cocok.
24. Gambarkan pasangan titik yang menunjukkan selisih antara posisi yang sama dan jarak dari origin yang sama.

##### 12. Pembahasan latihan

1. Garis matematika memanjang tanpa batas pada dua arah. Ruas yang dipilih pada garis dapat memiliki panjang 5 cm; garis itu sendiri bukan ruas berhingga.
2. Garis tidak memiliki ujung, ruas memiliki A dan B, sinar dari B berawal di B dan melewati A tanpa berhenti di A.
3. Tidak; satu lokasi dapat dilalui banyak garis. Syarat aksioma adalah dua titik berbeda.
4. P berada pada g; Q tidak berada pada g.
5. Ruas AB=BA karena anggota titiknya sama. Sinar berbeda bila A dan B berbeda, karena titik awal dan arah berbeda.
6. Sejajar berbeda berarti tidak berimpit dan tidak memiliki titik bersama; berimpit berarti satu objek garis yang sama. Ya, Lang–Murrow memasukkan garis identik dalam konvensi paralel.
7. Bila kollinear, ketiga ruas berada pada garis yang sama sehingga tidak membatasi sebuah daerah segitiga nondegenerat.
8. Aksioma keunikan menyatakan satu garis melalui R dan S yang berbeda; kedua nama merujuk garis yang sama.
9. Tidak. Jika mempunyai titik bersama kedua yang berbeda, aksioma memaksa g=h, bertentangan dengan hipotesis.
10. Jika P=Q maka jarak nol; jika jarak nol maka P=Q.
11. Tidak. Panjang ialah besaran, sedangkan ruas adalah himpunan titik. Dua ruas terpisah bisa sama panjang.
12. B berada di antara A dan C. AB=3, BC=4, AC=7; 3+4=7.
13. Tidak. AB=9, BC=2, AC=7; lintasan via B total 11>7.
14. Salah; A=0, C=4, B=6 kollinear tetapi AB+BC=6+2=8>4. Persamaan memerlukan B pada ruas AC.
15. Dengan ketaksamaan segitiga dan bentuk kebalikannya, 7≤d(X,Z)≤15 m. Jika ketiga titik membentuk segitiga nondegenerat, batasnya ketat.
16. Ya dalam bidang Euclidean: 3+5>6, 3+6>5, 5+6>3.
17. Tidak. 5+6=11<12.
18. Tidak sebagai segitiga nondegenerat; 4+9=13, berarti titik tengah berada pada ruas kedua ujung.
19. d(P,Q)≤d(P,O)+d(O,Q)≤7+7=14 cm. Batas tercapai oleh dua titik ujung diameter.
20. Tidak pada lingkaran karena jaraknya tidak sama dengan 5 cm; ya berada pada cakram karena 3≤5.
21. Sama panjang karena 1 m=100 cm. Angka representasinya berubah bersama satuan.
22. Tidak. Batas bawah 9−6=3 km, batas atas 9+6=15 km. Nilai 15 tepat jika lokasi antara terletak pada ruas lurus kedua ujung.
23. Pengukuran memberikan observasi terbatas dengan ketidakpastian. Bukti matematis memerlukan alasan yang berlaku untuk seluruh objek yang memenuhi hipotesis dalam model yang ditetapkan.
24. Ambil koordinat −3 dan +3. Keduanya berjarak 3 dari origin tetapi posisi berbeda.

##### 13. Evaluasi penguasaan

Kerjakan tanpa melihat pembahasan. Kunci tidak dicantumkan dalam bagian penilaian ini.

1. Buat diagram baru yang membedakan garis PQ, ruas PQ, sinar PQ, dan sinar QP. Beri alasan mengapa dua sinar terakhir berbeda.
2. Nyatakan aksioma garis melalui dua titik, uraikan keberadaan dan keunikan, lalu jelaskan kasus satu titik.
3. Berikan satu contoh dua ruas yang mempunyai panjang sama tetapi bukan objek yang sama. Bedakan kesetaraan ukuran dari kesamaan objek.
4. Nyatakan perbedaan konvensi paralel inklusif Lang–Murrow dan konvensi paralel dua garis berbeda.
5. Jika A=−5, C=4 dan B=−1 pada satu garis bilangan, buktikan persamaan jarak untuk ruas AC. Ulangi dengan B=6.
6. Jika tiga panjang sisi yang diusulkan 8, 11, dan 20 cm, tentukan kelayakan segitiga dan jelaskan hipotesis yang dilanggar.
7. Diberikan d(A,B)=9 dan d(B,C)=14, turunkan batas bawah dan atas d(A,C) dalam dua langkah terpisah.
8. Jelaskan mengapa tiga titik kollinear mungkin memenuhi ketaksamaan ketat pada sebuah urutan titik.
9. Jika dua titik M,N termasuk cakram radius r, buktikan batas d(M,N)≤2r. Apakah semua pasang titik mempunyai jarak 2r?
10. Pilih satu klaim dari materi ini. Tuliskan apakah ia definisi, aksioma yang dipilih, atau konsekuensi yang diturunkan, kemudian jelaskan bagaimana kita mengetahuinya.

Target minimal 8 dari 10 jawaban tepat, termasuk soal 2, 5, 7, dan 10. Jika gagal pada perbedaan kesetaraan objek dan ukuran, ulangi bagian 7. Jika gagal pada posisi titik antara dan kasus kesamaan, gambar garis bilangan sebelum menulis persamaan.

##### 14. Ringkasan dan jembatan

Geometri tidak dimulai dengan hafalan luas bangun. Kita terlebih dahulu memerlukan objek, hubungan, ukuran, syarat, dan dasar pembuktian yang jelas. Setelah mengetahui bagaimana titik membentuk garis dan ruas, serta bagaimana jarak bekerja, kita siap membahas sudut.

**Bagian berikutnya: Bab 5.2 — Sudut, ukuran sudut, garis tegak lurus, dan penalaran pembuktian.** Baru setelah itu kita menyusun teorema tentang sudut dalam segitiga dan refleksi, serta membawa koordinat dan Pythagoras ke dalam model yang sama.

##### Referensi

- **R8:** Serge Lang dan Gene Murrow, *Geometry: A High School Course*, edisi kedua, Springer, 1988. PDF yang diperiksa: Introduction hlm. ix–xii dan Bab 1 §1–§2 hlm. 1–12 (halaman PDF 9–24). Kredit: ide pedagogis, definisi garis/ruas/sinar, konvensi paralel, definisi segitiga, sifat jarak dan ketaksamaan, lingkaran/cakram, serta konstruksi. [Register lengkap](REFERENCES.md#r8).
- **R1:** Serge Lang, *Basic Mathematics*, Bab 1 §1–§2 hlm. 5–11, sebagai jembatan garis bilangan, unit, serta pembuktian operasi bilangan. [R1](REFERENCES.md#r1).
- **H5:** MacTutor History of Mathematics, [Earliest Known Uses of Some of the Words of Mathematics (G)](https://mathshistory.st-andrews.ac.uk/Miller/mathword/g/) dan [Earliest Uses of Symbols from Geometry](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/geometry/). Kredit sejarah istilah dan notasi.

Seluruh penjelasan naratif, gambar SVG, contoh numerik, lab pengamatan, soal dan pembahasan merupakan karya orisinal untuk Math-Machine, bukan salinan atau terjemahan dari buku R8.

## Precalculus

[Peta domain](books/precalculus/README.md)

*Bab lengkap belum tersedia; lihat peta domain.*

## Calculus I

[Peta domain](books/calculus-1/README.md)

*Bab lengkap belum tersedia; lihat peta domain.*

## Linear Algebra

[Peta domain](books/linear-algebra/README.md)

*Bab lengkap belum tersedia; lihat peta domain.*

## Calculus II

[Peta domain](books/calculus-2/README.md)

*Bab lengkap belum tersedia; lihat peta domain.*

## Referensi

Kredit per bagian terdapat dalam naskah. Lihat [register referensi lengkap](REFERENCES.md).
