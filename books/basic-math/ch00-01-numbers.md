# Bab 0.1 — Dari menghitung hingga bilangan bulat

*Jilid I: Basic Mathematics & Elementary Algebra. Landasan sebelum aljabar simbolis.*

## Mengapa buku ini dimulai dari bilangan?

Kita akan mempelajari matematika sebelum berbicara tentang compiler, grafis, atau bahasa pemrograman. Karena tujuan akhirnya adalah engineering, mungkin kamu bertanya: mengapa harus kembali membahas angka 0, 1, 2, dan −1? Bukankah semua orang sudah mengenalnya?

Mengetahui cara membaca angka tidak sama dengan memahami objek yang diwakili angka. Memahami objek itu pun berbeda dari memahami aturan operasi yang berlaku di antaranya. Saat mempelajari compiler, kita akan membutuhkan ketelitian tentang bilangan, representasi, batas, dan makna operasi. Saat mempelajari grafik, kita akan membutuhkan titik asal, satuan, arah, dan hubungan antarposisi. Semua gagasan itu dimulai di sini.

Serge Lang memulai *Basic Mathematics* dengan bilangan bulat dan interpretasinya pada garis bilangan. Ellis dan Burzynski memulai *Elementary Algebra* dengan pengulangan aritmetika, sebelum memperkenalkan sifat bilangan real. Kita menggabungkan gagasan fondasi tersebut dalam urutan belajar yang menekankan intuisi, sejarah istilah, definisi, dan alasan. [R1, Bab 1 §1, hlm. 5–8](../../REFERENCES.md#r1); [R2, Bab 1 §1.1–1.2, hlm. 7–8](../../REFERENCES.md#r2).

Bab ini ditulis untuk pembaca yang mungkin sudah dapat menghitung tetapi ingin memahami aritmetika dari awal. Tidak ada kalkulus, tidak ada kode yang perlu dipahami, dan belum ada rumus aljabar yang harus dihafal.

### Bagaimana menggunakan buku ini

Ada dua kemampuan yang akan dikembangkan bersama: kemampuan menghitung dengan benar, dan kemampuan menjelaskan mengapa aturan hitung itu sah.

Cara belajar yang disarankan:

1. Baca sebuah definisi dan coba ungkapkan kembali dengan kata-katamu sendiri.
2. Kerjakan contoh kecil tanpa melihat solusi. Jika gagal, telusuri langkah yang belum dipahami.
3. Berlatih beberapa soal yang serupa, kemudian coba soal dengan bentuk berbeda.
4. Berhenti pada konsep yang belum stabil; ulangi di bab lain yang menerapkannya.

Misalnya akar kuadrat dipelajari pada bab aljabar, kemudian dipakai kembali untuk menghitung jarak dalam geometri. Pengulangan dalam konteks baru lebih bermakna daripada sekadar menambah daftar rumus.

Lang menganjurkan agar aljabar, geometri koordinat dan vektor tidak dipisahkan secara kaku, dan agar pembaca membangun kepercayaan pada penalarannya sendiri. Ellis–Burzynski menggunakan tujuan, contoh, latihan berjenjang, pengulangan kumulatif dan ujian kompetensi. Kita menggabungkan prinsip tersebut. Cakupan sumber yang lengkap tidak berarti kamu harus menguasai semuanya sekaligus.

*Kredit pedagogis:* R1, Foreword hlm. ix–xii; R2, Preface hlm. 1–4.

### Tujuan bagian ini

Setelah menyelesaikannya, kamu mampu:

1. Membeda-bedakan bilangan, simbol bilangan, jumlah, dan pengukuran.
2. Menjelaskan peran nol, bilangan cacah dan bilangan bulat.
3. Menggambar garis bilangan dari definisi titik asal, unit, dan arah.
4. Menafsirkan tanda positif/negatif, lawan suatu bilangan, dan posisi relatif.
5. Menjumlahkan serta mengurangi bilangan bulat dengan alasan.
6. Membedakan posisi, perpindahan, jarak, banyaknya benda, dan tanda yang digunakan untuk menyatakannya.
7. Menjelaskan dengan contoh mengapa suatu operasi menyebabkan kita perlu memperluas kumpulan bilangan.

Belajar dengan kertas. Ketika angka muncul, gambarkan maknanya, terutama tanda minus. Bila contoh tampak terlalu mudah, coba jelaskan dengan kata-katamu sendiri mengapa jawabannya benar. Ini standar berbeda dari menghitung cepat.

## 1. Bilangan bukan benda yang sedang dihitung

### 1.1 Pertanyaan dari dunia nyata

Letakkan di atas meja tiga pensil dan ambil tiga batu. Benda-benda itu berbeda dalam bentuk, ukuran, bahan dan kegunaan. Akan tetapi, bila pertanyaannya hanya “berapa banyak?”, kita memberi jawaban yang sama.

Tidak setiap sifat pensil dan batu perlu dibawa ke dalam perhitungan. Kita dapat memisahkan salah satu sifat, yaitu banyaknya.

Inilah yang kita maksud dengan **abstraksi**.

### Kartu istilah pertama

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

### 1.2 Menghitung berarti menyocokkan

Bayangkan satu baris berisi lima kartu. Hitunglah satu per satu:

- kartu pertama: satu;
- kartu kedua: dua;
- kartu ketiga: tiga;
- kartu keempat: empat;
- kartu kelima: lima.

Kita memasangkan setiap kartu dengan satu label hitung secara berurutan. Dengan syarat setiap kartu dihitung tepat sekali, bilangan terakhir menunjukkan banyaknya kartu.

Jika kamu tanpa sengaja menghitung satu kartu dua kali, hasil hitung tidak lagi mewakili banyaknya kartu. Jika satu kartu terlewat, hasilnya juga salah. Kesalahan tersebut bukan karena bilangan lima tidak berfungsi. Kesalahannya adalah prosedur menghitung dan observasi benda.

**Korespondensi (correspondence)** adalah hubungan pencocokan; kata ini terbentuk dari gagasan *correspond*, saling bersesuaian. Kelak kita akan memformalkan satu-ke-satu dalam teori fungsi. Di sini intuisi yang dibutuhkan sederhana: jangan menghitung dua kartu dengan satu label, dan jangan memakai dua label untuk kartu yang sama.

### 1.3 Bilangan urutan dan bilangan jumlah

“Ini kartu kelima” menjawab pertanyaan tentang posisi dalam urutan. “Ada lima kartu” menjawab pertanyaan tentang banyaknya.

Keduanya menggunakan kata lima, tetapi pertanyaannya berbeda. Kamu bisa memindahkan kartu kelima ke posisi pertama tanpa mengubah jumlah kartu.

- **Kardinal (cardinal):** kata yang berhubungan dengan Latin cardinalis, sesuatu yang menjadi pokok. Dalam konteks menghitung, bilangan kardinal menunjukkan banyaknya anggota kumpulan.
- **Ordinal:** dari Latin ordinalis yang berhubungan dengan ordo, urutan. Bilangan ordinal menunjukkan posisi dalam suatu urutan.

Perbedaan ini penting untuk programmer: elemen pada indeks 0 mungkin merupakan elemen pertama, tetapi jumlah elemen bukan 0. Nanti kita akan membahas konvensi indeks dan batas array dalam jilid C.

**Pemeriksaan konsep.** Dalam serangkaian enam lampu, lampu ketiga padam. Cardinal untuk banyak lampu masih enam; ordinal yang menyatakan posisi lampu padam ialah ketiga. Jika ingin menghitung lampu yang memang menyala, kita harus mengubah kumpulan benda yang dihitung.

*Landasan konsep:* [R1, Bab 1 §1, hlm. 5–6](../../REFERENCES.md#r1). Analogi kartu dan konteks indeks adalah pengembangan baru untuk buku ini.

## 2. Nol dan penamaan kumpulan bilangan

### 2.1 Mengapa kita memerlukan nol?

Jika kita hanya mengenal 1, 2, 3, dan seterusnya, kita tidak bisa memberikan nilai hitung pada sebuah kotak dengan isi kosong. Kita membutuhkan bilangan nol.

Nol bukan berarti “tidak ada bilangan”. Nol adalah sebuah bilangan yang dapat merepresentasikan jumlah kosong, suatu posisi awal, atau tidak adanya perubahan, tergantung konteks.

**Nol (zero).** Riwayat kata Eropa menuju *zero* terkait istilah Arab ṣifr yang mengandung arti kosong. Lambang dan sistem penamaan nol mempunyai sejarah panjang yang tidak akan disederhanakan menjadi satu cerita penemu. Baca [MacTutor: Sejarah notasi bilangan](https://mathshistory.st-andrews.ac.uk/HistTopics/Arabic_numerals/) untuk konteks sejarah. Sebagai objek matematika, nol memiliki sifat khusus yang akan kita nyatakan di bawah.

Perhatikan tiga kalimat:

- Ada nol paket di meja.
- Titik asal koordinat berada pada posisi nol.
- Perubahan posisi selama interval tertentu adalah nol.

Kalimat pertama menyatakan banyaknya objek. Kalimat kedua menetapkan titik referensi. Kalimat ketiga menyatakan bahwa perpindahan bersih tidak ada. Sebuah karakter dapat berjalan pergi dan kembali pada posisi awal; perpindahan bersih nol, walaupun jarak total yang ditempuh tidak nol.

Jadi jangan langsung menyamakan semua konteks nol dengan “tidak terjadi apa-apa”.

### 2.2 Bilangan cacah dan bilangan asli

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

*Kredit sumber langsung:* [R1, Bab 1 §1, hlm. 5](../../REFERENCES.md#r1); [R2, §2.3.3, hlm. 56](../../REFERENCES.md#r2). Notasi N₀/N₊ adalah pilihan editorial untuk menghindari ambiguitas.

### 2.3 Tidak ada bilangan cacah terbesar

Bayangkan seseorang mengklaim bilangan cacah terbesar adalah 1.000.000. Tambahkan satu: 1.000.001 masih merupakan bilangan cacah dan lebih besar. Maka klaimnya salah.

Jika seseorang memilih bilangan yang jauh lebih besar, jawaban kita sama: berapa pun n yang diajukan, n+1 masih termasuk bilangan cacah dan lebih besar.

Ini bukan argumen bahwa sebuah komputer memiliki memori tanpa batas. Kita sedang membicarakan objek matematika, bukan jumlah nilai yang dapat direpresentasikan dengan jumlah bit tertentu.

Istilah **tak berhingga (infinite)** berkaitan dengan Latin infinitus, tanpa batas yang selesai. Di sini kita hanya memerlukan gagasan tidak ada elemen terakhir. Kita belum membahas definisi formal tak hingga, kardinalitas, atau limit.

## 3. Garis bilangan: ruang untuk angka

### 3.1 Membangun garis perlahan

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

### 3.2 Kartu istilah geometri

**Garis bilangan (number line).** Gabungan kata number dan line. Ia merupakan representasi koordinat bilangan pada sebuah garis. Gambar garis di layar hanyalah ilustrasi untuk objek matematis yang ideal.

**Asal, atau origin.** Berakar pada Latin origo, sumber atau titik mula. Origin adalah titik yang ditetapkan sebagai referensi nol.

**Unit.** Berhubungan dengan Latin unus, satu. Unit merupakan ukuran yang digunakan berulang untuk memberikan arti pada besaran. Dua langkah pada penggaris dengan besar langkah berbeda tidak berarti jarak fisiknya sama.

**Koordinat (coordinate).** Dari unsur co- dan keluarga kata order, berkaitan dengan penempatan dalam suatu tatanan bersama. Di sini koordinat memberi posisi terhadap origin dalam unit dan arah yang dipilih.

**Orientasi (orientation).** Keluarga kata orient yang secara historis terkait arah matahari terbit. Kita memakainya untuk penetapan arah. Ini pengantar sederhana; definisi transformasi orientasi ruang akan dikembangkan lebih lanjut di linear algebra.

Jika origin atau unit berubah, angka koordinat suatu titik fisik dapat ikut berubah. Titiknya sendiri tidak harus bergerak. Inilah awal gagasan perbedaan antara objek fisik dan representasi koordinat.

*Kredit sumber langsung:* [R1, Bab 1 §1, hlm. 5–7](../../REFERENCES.md#r1); [R2, §2.3.2, hlm. 55–56](../../REFERENCES.md#r2).

### 3.3 Mengapa angka negatif muncul?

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

### 3.4 Apa yang berarti lebih besar?

Dalam representasi garis bilangan dengan arah kanan positif, suatu bilangan yang terletak lebih ke kanan lebih besar daripada bilangan yang terletak lebih ke kiri.

Tanda “>” dibaca lebih besar daripada; tanda “<” dibaca lebih kecil daripada.

```math
4>2,\qquad -1>-4,\qquad -6<0.
```

Kesalahan umum: “−8 lebih besar dari −3 karena delapan lebih besar dari tiga”. Ini mencampur besar jarak dengan urutan posisi. −8 berada lebih jauh dari nol ke kiri, sehingga nilai −8 lebih kecil daripada −3.

Ketika kita tidak memedulikan arah dan hanya ingin mengetahui jarak bilangan dari nol, kita memakai nilai mutlak. Contoh: jarak −8 dari nol adalah 8 dan jarak +8 dari nol adalah 8. Nilai mutlak akan didefinisikan lebih formal di Bab 2; sementara ini sebutlah sebagai jarak terhadap origin.

Nol berada di antara semua bilangan bulat positif dan negatif. Nol sendiri bukan positif atau negatif.

### 3.5 Posisi, perpindahan, dan jarak bukan konsep yang sama

Misalkan karakter bergerak dari posisi −4 ke posisi +2 pada garis.

- Posisi awal: −4.
- Posisi akhir: +2.
- Perpindahan: perubahan posisi dari awal ke akhir. Karena bergerak 6 unit ke kanan, perpindahannya +6.
- Jarak tempuh: 6 unit jika gerakannya langsung tanpa berbalik.

Jika karakter bergerak dari −4 ke 0, lalu kembali ke −4, perpindahan bersihnya nol, tetapi jarak tempuhnya 8 unit. Empat unit pergi dan empat unit kembali.

Perhatikan tanda positif dan negatif menyatakan arah perpindahan pada model satu dimensi. Jarak sebagai magnitudo tidak negatif.

**Perpindahan (displacement).** Bentuk kata yang menunjuk perubahan tempat. **Jarak (distance)** berkaitan dengan pemisahan dua posisi. Dalam fisika dan geometri keduanya memiliki definisi dan cara ukur berbeda; kita akan mendalaminya pada kalkulus dan linear algebra.

Kesalahan menggabungkan posisi dan perpindahan adalah salah satu sumber masalah pemodelan gerak. Jika origin berada di lokasi berbeda dari yang kamu perkirakan, koordinat berubah meskipun posisi relatif antarobjek tetap.

## 4. Penjumlahan: bergerak pada garis bilangan

### 4.1 Istilah dan arti pertama

**Penjumlahan (addition)** berasal dari keluarga Latin addere, menambahkan. Dalam konteks hitung, penjumlahan dapat menggabungkan banyaknya dua kelompok benda tanpa tumpang tindih. Pada garis bilangan, penjumlahan bilangan bulat dapat diinterpretasikan sebagai perpindahan yang digabungkan.

**Suku yang dijumlahkan (addend)** merupakan penamaan untuk bilangan yang menjadi masukan penjumlahan. **Jumlah (sum)** adalah nilai yang dihasilkan. Sum terkait Latin summa yang berkaitan dengan total.

Pertama, hitung 4+3 sebagai langkah:

1. Mulai di posisi 4.
2. Karena yang ditambahkan +3, bergerak tiga unit ke kanan.
3. Unit pertama tiba di 5, unit kedua 6, unit ketiga 7.

Hasil 4+3=7.

Jika kita melakukan 4+0, tidak ada perpindahan. Posisi akhir tetap 4.

Maka nol berfungsi sebagai unsur yang tidak mengubah nilai dalam penjumlahan. Nama formal unsur identitas akan dijelaskan di Bab 1.2.

### 4.2 Menambahkan bilangan negatif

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

*Kredit konsep:* [R1, Bab 1 §1, hlm. 6–8](../../REFERENCES.md#r1); [R2, Bab 3 §3.4, tercantum sebagai pembahasan addition of signed numbers dalam daftar isi](../../REFERENCES.md#r2). Penjelasan kasus di atas merupakan contoh baru, bukan latihan yang disalin dari sumber.

### 4.3 Lawan atau invers aditif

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

*Kredit langsung:* [R1, Bab 1 §1, hlm. 7–8](../../REFERENCES.md#r1). Lang secara khusus membedakan “minus a” dari asumsi bahwa −a selalu merupakan bilangan negatif.

### 4.4 Menyusun langkah lebih dari dua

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

## 5. Pengurangan: perubahan dan lawan

### 5.1 Definisi kerja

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

### 5.2 Dua tanda minus yang berbeda peran

Bandingkan:

- −5−2: mulai dari −5 dan tambahkan −2; hasil −7.
- −5−(−2): mulai dari −5 dan tambahkan +2; hasil −3.

Kedua bentuk memiliki simbol minus lebih dari satu. Namun “ada dua atau tiga minus” bukan alasan untuk menggabungkannya menjadi tanda tertentu. Lihat struktur ekspresi: bilangan awal mana, operasi pengurangan mana, dan bilangan yang dikurangi apa.

### 5.3 Selisih sebagai perubahan posisi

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

### 5.4 Diagram berarah dengan satuan

Bayangkan kamera bergerak pada satu rel yang menggunakan sentimeter. Posisi awal 30 cm relatif origin. Posisi akhir −10 cm.

Perubahan posisi:

```math
-10\ \text{cm}-30\ \text{cm}=-40\ \text{cm}.
```

Angka negatif menyatakan arah yang dipilih; satuan tetap sentimeter. Pada pergerakan langsung, jarak tempuh adalah 40 cm.

Jika ingin menyatakan delta posisi dalam meter, 40 cm = 0,4 m. Jadi perpindahan −0,4 m. Tanda tetap. Kita mengganti satuan, bukan arah gerakan.

**Delta (Δ).** Huruf Yunani delta, sering dipakai dalam notasi matematika untuk menyatakan perubahan nilai. Tidak setiap delta dalam matematika mempunyai arti yang sama; bila kita memperkenalkan Δp untuk perubahan posisi p, definisikan terlebih dahulu Δp = p_akhir − p_awal.

Penggunaan simbol delta ini merupakan jembatan yang akan muncul lagi dalam kalkulus.

## 6. Mengenali pola tanpa mengklaim terlalu banyak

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

Ini tidak berarti setiap contoh dapat membuktikan hukum untuk seluruh bilangan. Lang menggunakan aturan operasi dasar secara eksplisit lalu menurunkan konsekuensinya; kita akan mengikuti struktur epistemologis itu. [R1, Bab 1 §2, hlm. 8–11](../../REFERENCES.md#r1).

## 7. Penerapan kecil: hitung state secara konsisten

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

## 8. Latihan

### A. Bilangan, representasi, konvensi

1. Sebutkan tiga representasi berbeda dari bilangan 5.
2. Apakah sebuah kotak kosong membuktikan bahwa nol tidak ada sebagai bilangan? Jelaskan.
3. Dalam daftar tujuh kartu, kartu kedua rusak. Tentukan kardinal kumpulan kartu dan ordinal kartu rusak.
4. Tuliskan enam anggota pertama N₀ dan N₊. Jelaskan perbedaannya.
5. Mengapa tidak ada bilangan cacah terbesar?
6. Apakah Lang dan Ellis berbeda tentang nilai nol, atau tentang penamaan kumpulan bilangan asli? Jelaskan.

### B. Garis bilangan dan tanda

7. Gambar garis bilangan −5 hingga 5; lingkari −3, 0, 2.
8. Pilih tanda <, =, atau > untuk −7 dan −2.
9. Urutkan −9, 4, 0, −1, 5, −4 dari terkecil.
10. Tentukan jarak −6 terhadap origin dan jarak +6 terhadap origin. Apakah koordinatnya sama?
11. Tentukan lawan aditif 11, −8, dan 0.
12. Apa perbedaan perpindahan dan jarak tempuh ketika karakter pergi lalu kembali ke origin?

### C. Penjumlahan dan pengurangan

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

### D. Aplikasi nyata

23. Posisi awal kamera −12 cm, posisi akhir +8 cm. Tentukan perpindahannya.
24. Kamera bergerak dari origin ke +6 m dan kembali ke origin. Tentukan perpindahan dan jarak tempuh.
25. Suhu −3 derajat naik 8 derajat, lalu turun 4 derajat. Berapa suhu akhir?
26. Inventory mulai 4 item, menerima 3 dan mengeluarkan 5. Berapa jumlah akhir? Lalu jelaskan apa yang terjadi dalam model jika sistem mengeluarkan 3 item tambahan.
27. Tentukan perubahan posisi pada garis dari +9 unit ke −7 unit. Beri interpretasi tanda.
28. Jelaskan dengan kata-katamu sendiri mengapa angka −1 dapat sah sebagai posisi tetapi tidak sebagai jumlah item yang tersedia.

## 9. Pembahasan latihan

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

## 10. Evaluasi penguasaan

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

## 11. Rujukan bagian ini

- **R1 — Serge Lang**, *Basic Mathematics*, Addison-Wesley, 1971, Bab 1 “Numbers”, §1, hlm. 5–8 dan awal §2 hlm. 8–11. Kredit: struktur pembahasan bilangan bulat, nol, origin, garis bilangan, penjumlahan bertanda, lawan aditif, dan peralihan dari aturan ke pembuktian.
- **R2 — Wade Ellis dan Denny Burzynski**, *Elementary Algebra*, Connexions, Rice University, koleksi 2010, §1.1–1.2 hlm. 7–8 dan §2.3.2–2.3.3 hlm. 55–57; juga daftar isi §3.3–3.6 untuk perencanaan materi. Kredit: penekanan pada arithmetic review, terminologi garis bilangan, konvensi klasifikasi natural/whole/integer, dan urutan latihan.
- **H1 — MacTutor**, [Arabic numerals](https://mathshistory.st-andrews.ac.uk/HistTopics/Arabic_numerals/); kredit untuk konteks sejarah notasi bilangan dan asal istilah yang terkait nol. Tidak dipakai untuk menyatakan hukum aritmetika.
- **Catatan editorial:** semua contoh, penjelasan, diagram ASCII, latihan, pembahasan, evaluasi, dan skenario engineering adalah tulis ulang orisinal untuk Math-Machine. Sumber referensi digunakan untuk menetapkan lingkup, definisi, konvensi, dan kedalaman; etimologi leksikal yang riwayat teknisnya belum lengkap dijelaskan secara terbatas, bukan sebagai legenda sejarah yang pasti.

[Lihat register referensi](../../REFERENCES.md).

## 12. Ke mana kita melangkah?

Bagian 0.2 membahas perkalian, faktor dan hasil kali, pangkat sebagai perkalian berulang, pembagian bilangan bulat, kelipatan, faktor prima, FPB dan KPK. Bagian 0.3 akan membangun pecahan, desimal, persen, bilangan rasional, dan pengantar bilangan real. Setelah itu kita masuk ke Bab 1, bahasa dan struktur aljabar, dengan semua bahan yang diperlukan telah diperkenalkan secara eksplisit.

## Audit perluasan R1 §1.1 — Unit pengukuran, waktu, dan tanda

Lang, *Basic Mathematics*, Bab 1 §1 hlm.5–8 sampai heading §2 (PDF 21–24), dibaca utuh. Bab ini sudah membangun count, natural numbers dengan nol, integer, garis bilangan unit, origin, signed movement, invers aditif, serta pengurangan. Tambahan berikut memastikan seluruh model dan konvensi sumber ditangani.

### Unit dan referensi berbeda

Garis bilangan memakai unit konsisten; dari 0 ke 1 jarak satu unit, dari 1 ke 2 juga satu. Hubungan $5+(-3)=2$ abstrak, tetapi saat mengukur panjang, unit meter dan cm tidak boleh dijumlahkan tanpa konversi. Nol di meja referensi tidak selalu berarti tidak adanya benda.

Pada termometer Celsius, 0°C bukan tidak ada energi panas; itu referensi skala. Jika pembacaan mula −8°C dan naik 12°C, pembacaan akhir 4°C. Perubahan 12, bukan temperature 12. Jika turun 15°C dari 6°C, pembacaan −9°C.

Penurunan bergerak ke kiri pada garis horizontal atau turun pada termometer vertikal. Pada skala Fahrenheit model operasi kenaikan/penurunan sama setelah memilih unit; jangan menambahkan perubahan dalam unit berbeda sebelum menyamakan.

Waktu juga dapat memakai origin kejadian yang disepakati. Misalnya t=0 saat eksperimen dimulai; t=−5 hari berarti lima hari sebelum, bukan durasi negatif. R1 memberi model penomoran tahun relatif ke suatu kejadian historis.

Ini **konvensi koordinat abstrak**, bukan klaim bahwa penanggalan SM/M tradisional mempunyai tahun 0. Dalam penomoran tahun astronomis, tahun 0 sesuai 1 SM, −1 sesuai 2 SM; dalam sistem tradisional setelah 1 SM langsung 1 M.

Dengan mendefinisikan origin sendiri, penomoran signed dapat dibuat konsisten. Misal kejadian pada t=−7 dan t=5 selisih waktunya 12 unit. Pastikan pembacaan referensi jelas.

### N1, N2 dan unary minus

R1 menyatakan N1: a+0=a, berlaku setiap integer. Dari komutatif, 0+a=a. N2: a+(−a)=0=(−a)+a. Jika a=0, opposite nol juga nol. Unary minus adalah operator **lawan**, bukan label hasil negatif. Bila a=−4, −a=4; bila a=7, −a=−7; bila a=0, −a=0.

Dalam garis bilangan, a dan −a berada pada sisi opposite pada jarak sama dari origin, kecuali a=0 (satu titik yang sama). Pengulangan unary minus membalik arah setiap kali; −(−a)=a. Bukti formal dari aturan penjumlahan dicatat di Bab 1.2, not just intuition geometric.

Sum dan product integers merupakan integers; closure merupakan pernyataan tentang kumpulan, bukan nilai tertentu. Pengurangan sebagai a+(−b) juga integer. Division tidak selalu integer (1/2).

### Latihan sumber tambahan (orisinal)

1. Suhu −13°C naik 9°C kemudian naik 7°C. Pembacaan akhir?
2. Suhu 4°F turun 18°F. Pembacaan akhir dan perubahan signed?
3. t=−6 hari, kejadian kedua t=9 hari. Selisih waktu positif?
4. Dalam koordinat relatif t=0 saat peluncuran, t=−1 dan t=1 berarti apa?
5. Jika a=−12, hitung −a dan −(−a).
6. Jika a=15, lawan −a dan a+(−a) apa? 
7. Bila a=0, apakah "minus a" bilangan negatif?
8. Jelaskan mengapa pembacaan nol pada termometer bukan ketiadaan energi.
9. Pilih origin sendiri, tunjukkan −5 dan 5 pada garis berunit 2 cm. Jarak fisik kedua marks?
10. Buktikan dengan movement bahwa (−9)+9=0; catat bahwa bukti aksioma formal N2 terpisah.
11. Himpunan integer tertutup terhadap a+b,a−b,ab, tetapi berikan satu counterexample untuk a/b.
12. Di sistem astronomis, tahun 0 dan −1 merujuk ke apa? Mengapa beda dari model arbitrary event-origin?

**Kunci:** (1)3°C; (2)−14°F, perubahan −18°F; (3)15 hari; (4)1 unit sebelum/sesudah; (5)12,−12; (6)−15,0; (7)tidak, sama 0; (8)referensi skala; (9)20 cm; (10)mulai 9 unit kiri, +9 bergerak 9 kanan sampai origin; (11)1/2 bukan integer; (12)1 SM,2 SM, sistem tradisional tanpa tahun 0, model signed bebas menentukan origin.


