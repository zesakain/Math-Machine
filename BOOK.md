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

*Belum ditulis.*

### Bab 0.3 — Pecahan, desimal, persen dan bilangan real

*Belum ditulis.*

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

### Bab 1.3 — Persamaan linear, model dan evaluasi akhir

*Belum ditulis.*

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
