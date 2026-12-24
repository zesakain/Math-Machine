# Bab 1.3 B — Dari bahasa sehari-hari ke model matematika

*Bagian B Bab 1.3. Prasyarat: operasi bilangan, pecahan/persen (0.1–0.3), hukum aljabar (1.1–1.2), dan [teknik menyelesaikan persamaan](ch01-03-equations.md).*

## 1. Sebelum mencari jawaban, temukan pertanyaannya

Di sebuah ruang baca, 63 buku tersusun di dua lemari. Lemari kedua berisi sembilan buku lebih banyak daripada lemari pertama. Berapa buku ada di masing-masing lemari?

Jika kita hanya melihat angka 63 dan 9, kita bisa melakukan banyak perhitungan: $63+9$, $63-9$, $63/9$, dan seterusnya. Tidak ada aturan aritmetika yang menentukan operasi mana relevan. Pertanyaan ini memerlukan keputusan mengenai **hubungan** antara besaran.

Tetapkan $x$ sebagai jumlah buku lemari pertama. Karena lemari kedua berisi sembilan lebih banyak, isinya $x+9$. Seluruhnya 63, sehingga

```math
x+(x+9)=63.
```

Kurangi 9, bagi 2: $x=27$. Lemari kedua $x+9=36$. Kita periksa bukan hanya $27+36=63$, melainkan juga $36-27=9$ dan kedua jawaban merupakan hitungan bulat nonnegatif. Baru sesudah itu jawaban memiliki makna.

Dalam bagian A, persamaan sudah diberikan. Di bagian ini, tugas yang baru ialah **membangun persamaan dari informasi**, menguji apakah persamaan tersebut menyatakan informasi dengan benar, dan menerjemahkan hasil matematika kembali ke situasi.

### 1.1 Apa itu model?

Kata *model* datang melalui Prancis dan Italia dari keluarga Latin *modulus*, ukuran kecil. Model matematika bukan benda nyata; ia adalah representasi yang memilih sebagian sifat benda atau peristiwa, lalu menjelaskan hubungan di antara sifat tersebut.

- **Kuantitas** (*quantity*, Latin *quantus*, berapa banyak atau berapa besar): besaran yang dapat dihitung atau diukur. Contoh jumlah buku, panjang tali, waktu perjalanan. Bukan nama buku atau warna tali.
- **Satuan** (*unit*, keluarga kata yang berkaitan dengan satu): pilihan ukuran acuan. Panjang 3 meter mencakup angka 3 dan satuan meter; angka 3 sendiri tidak mengungkap ukuran acuan.
- **Translasi verbal** (*translation*, dari Latin *transferre* melalui *translatus*, membawa melewati atau memindahkan): mengalihkan hubungan yang dinyatakan kata-kata ke simbol matematika. Penerjemahan tidak berarti mengganti setiap kata dengan operasi tanpa memperhatikan tata kalimat.
- **Asumsi model**: kondisi yang kita gunakan agar rumus relevan. Misalnya jumlah buku di lemari tetap selama dihitung; perjalanan mempunyai kelajuan rata-rata yang diberikan; campuran homogen dan volume aditif (dapat dijumlahkan tanpa koreksi).

Kesimpulan matematika mengikuti asumsi dengan pasti jika bukti benar. Tetapi kecocokan asumsi dengan dunia harus diperiksa: menganggap suatu motor bergerak konstan tidak otomatis membuatnya demikian. Ini merupakan pemisahan antara validitas deduksi dan validitas model.

## 2. Kamus operasi yang memperhatikan arah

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

### 2.1 Mengerti arti keseluruhan ekspresi

Perhatikan pasangan kalimat ini:

1. "Lima kali suatu bilangan, kemudian ditambah tujuh."
2. "Lima kali jumlah suatu bilangan dengan tujuh."

Yang pertama $5x+7$. Yang kedua $5(x+7)$. Pada kalimat kedua, objek perkalian bukan $x$ sendiri, melainkan jumlah $x+7$; tanda kurung menjaga urutan. Coba $x=2$: bentuk pertama 17, kedua 45. Keduanya tidak ekuivalen.

"Suatu bilangan dikurangi tiga, dibagi enam" paling aman diperjelas dengan tahapan. Misalkan setelah mengurangi tiga kita mendapat $T=x-3$. Hasil pembagian $T/6=(x-3)/6$. Jangan menulis $x-3/6$ jika yang dimaksud adalah membagi seluruh selisih.

"Dua puluh dibagi tujuh lebih banyak dari suatu bilangan" bisa tidak jelas tanpa penekanan. Bila "tujuh lebih banyak dari suatu bilangan" adalah satu besaran, maka $20/(x+7)$ dengan $x\ne-7$. Bila maksudnya "dua puluh dibagi suatu bilangan, kemudian tambah tujuh", bentuknya $20/x+7$ dengan $x\ne0$. Dalam soal akademik, koma, kata "hasilnya", dan susunan frasa membantu; dalam komunikasi nyata yang ambigu, nyatakan interpretasimu sebelum menghitung.

### 2.2 Bahasa dapat menghasilkan persamaan non-linear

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

*Kredit: [R2 Ellis–Burzynski, Elementary Algebra, §5.5 hlm. 298–304 sebelum §5.6](../../REFERENCES.md#r2), khususnya arah pengurangan, pecahan, pengelompokan, tanda baca dan terjemahan ekspresi berlapis; sejarah leksikal [H11](../../REFERENCES.md#h11).*

## 3. Lima tahap pemodelan

Mari gunakan prosedur yang tetap, baik soal terasa mudah maupun sulit. Kita mendasarkan proses pada metode lima tahap R2, tetapi menambahkan pemeriksaan asumsi, satuan dan domain secara eksplisit.

1. **Tetapkan yang tidak diketahui.** Sebut besaran, satuan, dan himpunan nilai yang diperbolehkan. Misalnya $n$ hitungan paket, bukan $n$ “angka”.
2. **Buat hubungan matematika.** Pilih informasi yang relevan, nyatakan yang lain melalui peubah target, buat persamaan. Jika dua kuantitas berhubungan, satu peubah sering cukup.
3. **Selesaikan dengan hukum aljabar.** Pertahankan domain dan himpunan solusi. Bila bentuk bukan linear, pilih metode yang sesuai.
4. **Periksa dua hal secara terpisah.** Apakah perhitungan memenuhi persamaan yang dibuat? Apakah hasil juga memenuhi kalimat awal dan masuk akal pada domain? Cek satuan, batas fisik, dan apakah pertanyaan mempunyai solusi.
5. **Nyatakan kesimpulan.** Jawab semua besaran yang diminta, bukan sekadar nilai peubah. Beri satuan, status pendekatan jika ada, dan jelaskan jika tidak ada solusi.

### 3.1 Contoh paling sederhana: mencari nilai awal

Harga fiktif sebuah barang tahun ini 86 satuan uang, naik 17 dari tahun sebelumnya. Tetapkan $x$ sebagai harga lama dalam satuan uang. Hubungan kenaikan tetap $x+17=86$. Kurangi 17: $x=69$. Cek $69+17=86$ dan harga nonnegatif. Jawaban harga sebelumnya 69 satuan.

Jika informasi yang diketahui adalah naik 17 **persen**, persamaan berbeda: $1.17x=86$. Kenaikan tetap dan kenaikan relatif tidak sama. Jangan mengganti $x+17$ dengan $1.17x$ tanpa memperhatikan satuan pada "17".

### 3.2 Memilih satu peubah dasar

Di sebuah kebun, satu petak menghasilkan 2.75 kali panen petak lain. Total panen 112.5 kg. Tetapkan $x$ hasil petak kecil dalam kg, maka petak besar $2.75x$. Buat persamaan $x+2.75x=112.5$. Karena $3.75x=112.5$, diperoleh $x=30\text{ kg}$; petak besar $82.5\text{ kg}$. Cek total $30+82.5=112.5$, dan rasio $82.5/30=2.75$.

Di sini ada dua besaran ditanyakan, tetapi satu peubah bebas karena hubungan sudah menentukan satu besaran dari besaran lain. Jika hanya tahu total 112.5 tanpa rasio, ada banyak pasangan, bahkan dalam domain nonnegatif, misalnya $(20,92.5)$ dan $(40,72.5)$. Kita tidak boleh mengarang asumsi bahwa kedua petak sama besar.

### 3.3 Membaca “lebih” secara tepat

Dua bilangan $x$ dan $y$ memiliki jumlah 71 dan bilangan kedua 19 lebih besar. Gunakan $y=x+19$. Maka $2x+19=71$ sehingga $x=26$ dan $y=45$. Jika instruksi berbunyi "bilangan kedua 19 kali pertama", gunakan $y=19x$, bukan $x+19$.

Skenario empat besaran: umur D $x$ bulan, C dua kali umur D, B tiga kali umur C, A dua kali umur B. Maka $D=x$, $C=2x$, $B=6x$, $A=12x$. Jika jumlah 252 bulan, $21x=252$, $x=12$. Jadi D 12, C 24, B 72 dan A 144 bulan. Cek seluruh rasio dan jumlah. Faktor berantai tidak dijumlahkan: dua kali tiga berarti enam kali. Ini adalah perkalian bersusun dengan komposisi hubungan.

*Kredit: [R2 §5.6 hlm. 304–308 dan 312](../../REFERENCES.md#r2), metode lima tahap, nilai awal, besaran dasar, rasio bertingkat dan pemeriksaan kelayakan.*

## 4. Keliling, pembagian benda dan syarat bangun

**Keliling** (*perimeter*, Yunani *peri-* sekitar dan *metron* ukuran) adalah panjang mengelilingi batas bangun. Keliling persegi bersisi $s$ ialah $4s$, sebab memiliki empat sisi yang panjangnya sama. Untuk persegi panjang dengan panjang $l$ dan lebar $w$, $P=2l+2w$. Rumus ini menyatakan panjang, bukan luas. Satuan cm pada keliling berbeda dari $\mathrm{cm}^2$ pada luas.

### 4.1 Model persegi panjang dan segitiga

Sebuah persegi panjang memiliki keliling 70 cm, dan panjangnya 2 cm lebih dari dua kali lebarnya. Tentukan ukuran.

Tetapkan $w>0$ dalam cm, lalu $l=2w+2$. Hubungan keliling:

```math
2w+2(2w+2)=70\quad\Longleftrightarrow\quad6w+4=70.
```

Jadi $w=11$ dan $l=24$. Cek $2(11+24)=70$ dan $24=2\cdot11+2$. Dimensi keduanya positif.

Sebuah segitiga sama kaki memiliki alas $a$ dan kedua kaki masing-masing $3a/2$. Jika keliling 48 cm, maka $a+2(3a/2)=4a=48$ sehingga $a=12$ dan kaki masing-masing 18 cm. Selain positif, ketiganya memenuhi batas segitiga: jumlah dua sisi terpendek $12+18=30$ lebih besar daripada sisi terpanjang 18.

**Noncontoh penting.** Sebuah segitiga diklaim mempunyai sisi dalam rasio $1:3:5$ dan keliling 36 cm. Tetapkan sisi terpendek $x>0$. Persamaan memberi $9x=36$ dan calon sisi 4,12,20. Akan tetapi, $4+12=16<20$. Tiga panjang ini tidak dapat menutup sebuah segitiga.

Jadi tidak ada segitiga dengan kondisi tersebut. Perhitungan aritmetika benar, tetapi model yang hanya memakai keliling belum memasukkan semua syarat geometri. Kita akan membuktikan pertidaksamaan segitiga di geometri (Bab 5.1 sudah memulai konsep jarak); di sini kita gunakan sebagai batas keberadaan bangun.

### 4.2 Membagi panjang atau isi

Sebuah pita 54 cm dipotong menjadi dua dengan bagian panjang empat kali bagian pendek dan tanpa kehilangan panjang dalam pemotongan. Model $x+4x=54$, $x=10.8$ cm dan $4x=43.2$ cm. Jika potongan memerlukan ruang 0.5 cm yang terbuang, jumlah dua bagian menjadi 53.5 cm, bukan 54; model berubah. Mengidentifikasi konservasi kuantitas memerlukan asumsi.

Sebuah wadah berisi 870 mL cairan mengisi empat cangkir sama besar dan tersisa 110 mL. Tetapkan $v$ kapasitas setiap cangkir (mL). $4v+110=870$ memberi $v=190$ mL. Cek $4\cdot190+110=870$. Jika sebagian cairan tumpah, persamaan tidak lagi lengkap tanpa besaran tumpahan.

*Kredit: [R2 §5.6 hlm. 305–306, 310–312](../../REFERENCES.md#r2), bentuk bangun, perbandingan panjang, pembagian dan sisa. Pemeriksaan kelayakan segitiga menyiapkan geometri dan membedakan solusi angka dari solusi konteks.*

## 5. Hitungan diskret: berturut-turut dan tiket

Kata *consecutive* berhubungan dengan Latin *consequi*, mengikuti. Bilangan bulat berturut-turut memiliki jarak tepat satu: $n,n+1,n+2,\ldots$. Bilangan genap berturut-turut berjarak dua, seperti $2k,2k+2$; bilangan ganjil berturut-turut seperti $2k+1,2k+3$. Menulis $n,n+2$ saja tidak menjamin genap, karena $n$ bisa ganjil. Pilih bentuk yang menegakkan paritas sejak awal atau periksa paritas pada akhir.

### 5.1 Jumlah yang mungkin dan mustahil

Tiga bulat berturut-turut jumlahnya 72. Pakai $n-1,n,n+1$. Jumlah $3n=72$, sehingga tengahnya 24 dan tiga angka 23,24,25. Jika jumlahnya 73, $n=73/3$ bukan bulat; tidak ada tiga bulat berturut-turut demikian.

Dua genap berturut-turut jumlahnya 78. Pakai $2k,2k+2$. Jumlah $4k+2=78$, sehingga $4k=76$, $k=19$. Angkanya 38,40. Untuk jumlah 80, $k=78/4=19.5$ bukan bulat. Jangan membulatkan $k$ menjadi 20; itu mengubah jumlah. Alternatif gunakan kongruensi 0.2: setiap jumlah dua genap berturut-turut kongruen 2 modulo 4, sedangkan 80 kongruen 0. Dua metode memberikan kesimpulan konsisten.

Dua ganjil berturut-turut memiliki jumlah $4k+4$, selalu habis dibagi 4. Jadi jumlah 90 mustahil, sedangkan 92 mungkin: $4k+4=92$, $k=22$, pasangan 45 dan 47. Ini lebih dari menebak; paritas memberi syarat umum untuk kemungkinan.

### 5.2 Model pendapatan penjualan tiket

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

*Kredit: [R2 §5.6 hlm. 307–308 dan 312](../../REFERENCES.md#r2), bilangan berturut-turut dan contoh tak layak; [R1 Lang, Basic Mathematics, §6 hlm. 51](../../REFERENCES.md#r1), model dua jenis tiket satu peubah.*

## 6. Persentase, kuantitas dasar dan perubahan bertahap

Dari 0.3, $p\%$ berarti $p/100$. Bila 24% dari jumlah asal sama dengan 54, tetapkan asal $x$. $(24/100)x=54$. Maka $x=54\cdot100/24=225$. Periksa $0.24\cdot225=54$. Bukan $54-24$, sebab 24 adalah angka persen terhadap basis, bukan jumlah unit.

### 6.1 Mencari nilai sebelum perubahan

Produksi model tahun ini meningkat 18% dan mencapai 944 benda. Tahun lalu $p$ benda, sehingga $1.18p=944$. Maka $p=800$ benda. Periksa 18% dari 800 =144; jumlah baru 944. Solusi bulat. Jika 944 adalah perkiraan, kesimpulan 800 pun mungkin hanya perkiraan; model perlu menyatakan presisi data.

Kalimat “naik sebesar satu setengah kali produksi lama” perlu dibedakan dari “menjadi satu setengah kali produksi lama”. Bila lama $p$, yang pertama bertambah $1.5p$, hasil $2.5p$; yang kedua total $1.5p$. Bila hasil sekarang 3000, masing-masing menghasilkan lama 1200 atau 2000. Jika kalimat ambigu, tulis kedua interpretasi dan jangan diam-diam memilih satu.

### 6.2 Persentase target dan kemajuan

Misalkan 560 entri harus dikumpulkan. Sebanyak $3/8$ target selesai, yaitu $(3/8)560=210$. Jika seseorang masih 7 entri di bawah kemajuan $3/8$, jumlah aktual 203. Kata "kurang tujuh dari tiga per delapan" mengubah hasil $210-7$, bukan targetnya menjadi 553 sebelum dihitung persentase. Satuan entri memberi petunjuk.

Jika dari target 250 entri selesai 96, proporsinya $96/250=0.384=38.4\%$. Untuk mencapai 60% diperlukan total $0.60(250)=150$, jadi tambahan 54. Jangan mengurangi $60-38.4=21.6$ lalu menyatakan 21.6 **entri**; itu selisih poin persentase.

### 6.3 Penyusutan dalam beberapa tahap

Model stok material awal $M$. Pada tahap pertama 25% dari asal dipakai, tersisa $(3/4)M$. Pada tahap kedua 40% dari **yang tersisa** dipakai, sehingga tersisa $(3/5)(3/4)M=(9/20)M$. Jika akhir 90 satuan, maka $M=90(20/9)=200$ satuan. Cek: dari 200 berkurang 50 menjadi 150; lalu berkurang 60 menjadi 90. Total pengurangan 55% dari awal, bukan $25+40=65\%$.

Inilah kesalahan yang sering terjadi apabila kita membaca persentase tanpa menentukan basisnya setiap tahap. Dalam bentuk umum, fraksi terpakai pertama $p$ dan kedua $q$ dari sisa menghasilkan faktor sisa $(1-p)(1-q)$. Jika kedua tahap memakai fraksi dari jumlah awal, faktor sisa justru $1-p-q$. Model yang berbeda dapat memberikan jawaban berbeda walaupun dua angka $p,q$ sama.

*Kredit: [R2 §5.6 hlm. 306, 309, 311–312](../../REFERENCES.md#r2), persentase, nilai awal, rasio, kemajuan pecahan, perubahan bertahap; [R1 §5 hlm. 35 dan 41](../../REFERENCES.md#r1).*

## 7. Kelajuan, waktu, jarak dan satuan fisika

*Rate* (laju) berasal dari keluarga kata Latin *rata*, perbandingan yang ditentukan. Sebuah laju mengaitkan perubahan besaran terhadap kuantitas lain, misalnya km per jam atau liter per menit. Untuk perjalanan pada kelajuan konstan $s$, waktu $t$, dan jarak $d$, model $d=st$. Jika $s$ adalah kelajuan rata-rata untuk satu bagian perjalanan, hubungan yang sama berlaku sebagai definisi rata-rata sepanjang bagian itu.

Pastikan satuan kompatibel. Jika $s=48$ km/jam dan $t=25$ menit, ubah waktu menjadi $25/60=5/12$ jam. Maka $d=48\cdot5/12=20$ km. Menulis $d=48\cdot25$ km keliru karena satuannya belum konsisten.

### 7.1 Menyelesaikan waktu atau kelajuan

Diketahui jarak $9/4$ km dan kelajuan $15/2$ km/jam. $t=d/s=(9/4)(2/15)=3/10$ jam atau 18 menit. Cek $(15/2)(3/10)=9/4$ km. Jika kelajuan nol, $d=st$ hanya memberi $d=0$; untuk $d>0$ tidak ada waktu yang cocok. Jangan membagi nol dalam formula $t=d/s$.

Untuk $d=600$ m dan $t=40$ detik, laju rata-rata $600/40=15$ m/detik. Mengubah ke km/jam: $15$ m/detik dikali $3600$ detik/jam dibagi $1000$ m/km menjadi 54 km/jam. Faktor konversi bukan sekadar angka 3.6 yang dihafal, melainkan hasil penggantian satuan yang setara.

### 7.2 Dua bagian perjalanan dengan total waktu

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

### 7.3 Arus, angin dan data tetap

Model serupa berlaku pada perjalanan perahu di dua arus atau pesawat dengan dua kelajuan terhadap tanah yang berbeda. Tidak diperlukan model aerodinamika jika kedua kelajuan bagian telah diketahui. Misalnya perahu bergerak sepanjang dua bagian sungai dengan kelajuan rata-rata 18 km/jam dan 8 km/jam terhadap tepi.

Total 96 km dalam 8 jam. Tetapkan $t$ untuk bagian 18; $18t+8(8-t)=96$ sehingga $10t=32$ dan $t=3.2$ jam; bagian lambat 4.8 jam. Cek $57.6+38.4=96$. Yang dihitung ialah waktu dengan kelajuan yang diberikan, bukan hukum fisika yang menghasilkan angka tersebut.

### 7.4 Densitas, suhu dan hubungan listrik

**Densitas** (*density*, massa per volume) dapat dimodelkan dengan $m=\rho V$ untuk bahan homogen, dengan $\rho$ densitas, $m$ massa, $V$ volume. Akar kata Inggris terkait *dense* dari Latin *densus*, rapat. Jika massa $270$ gram dan volume $90\mathrm{cm}^3$, $\rho=270/90=3\mathrm{g/cm}^3$. Bila densitas $3$ dan massa 150 gram, volumenya $50\mathrm{cm}^3$. Syarat $V>0$ untuk menghitung densitas, dan $\rho>0$ untuk mengisolasi volume. Ini contoh formula literal dari Bagian A.

Skala suhu Celsius $C$ dan Fahrenheit $F$ berkaitan melalui

```math
C=\frac59(F-32),\qquad
F=\frac95C+32.
```

Bentuk kedua diperoleh mengalikan persamaan pertama dengan $9/5$, lalu menambah 32. Misalnya $F=77$ memberi $C=25$; jika $C=-10$ maka $F=14$. Konversi memuat penggeseran titik acuan, sehingga bukan sekadar mengalikan angka dengan konstanta. Cek kesamaan $C=-40$ dan $F=-40$: $F=(9/5)(-40)+32=-72+32=-40$.

Untuk hubungan listrik sederhana pada resistor ideal yang memenuhi hukum Ohm, pakai $E=IR$, dengan tegangan $E$ dalam volt, arus $I$ dalam ampere, resistansi $R$ dalam ohm. Jika $E=9$ dan $I=0.03$, $R=9/0.03=300$ ohm. Karena $I\ne0$, pembagian sah. Ini latihan aljabar dan satuan dengan data hipotetis; bukan pengukuran perangkat nyata maupun petunjuk eksperimen listrik.

### 7.5 Rasio skala dan waktu model

Jika sinyal dalam model bergerak dengan laju tetap, dua lintasan dengan jarak berasio $1:14$ membutuhkan waktu berasio sama. Jika lintasan pendek memerlukan 6 menit, lintasan panjang memerlukan 84 menit. Tetapi jika kelajuan lintasan kedua berbeda, rasio waktu tidak lagi sama.

Jika diketahui panjang model benda A 720 unit dan itu 16 kali panjang benda B, $16b=720$ sehingga $b=45$ unit. Rasio antarbenda (massa partikel imajiner, ukuran objek astronomi, energi) memberi metode sama; angka hasil tetap bersifat perkiraan apabila perbandingan asal hanya perkiraan.

Ada pula contoh laju waktu relatif dalam R2. Kata *dilation* terkait Latin *dilatare*, memperluas; **dilatasi waktu** dalam model ini berarti hubungan dua selang waktu melalui faktor yang diberikan. Kita tidak perlu menurunkan relativitas untuk latihan persamaan.

Misalkan diberikan model $\tau=0.60T$, $\tau$ waktu yang terbaca pada jam A dan $T$ selang acuan pada jam B, keduanya dalam tahun. Jika $T=15$ tahun, $\tau=9$ tahun. Jika $\tau=12$ tahun, $T=20$ tahun. Bila jam B menunjukkan tahun 2100 saat mulai, dalam model kedua akan menunjukkan 2120 ketika 12 tahun tercatat pada jam A.

Angka 0.60 ialah asumsi soal, bukan hukum umum untuk semua gerak. Relasi antara faktor waktu dan kelajuan, serta kemungkinan percepatan atau perubahan kerangka, memerlukan fisika yang tidak kita buktikan di sini.

*Kredit: [R1 §6 hlm. 46–51](../../REFERENCES.md#r1), hubungan d=st, waktu dua kecepatan, densitas, konversi Fahrenheit–Celsius, persamaan listrik; [R2 §5.6 hlm. 307, 309–310, 312–313](../../REFERENCES.md#r2), rasio skala serta latihan laju waktu yang diberikan.*

## 8. Campuran dan prinsip konservasi

Dalam soal campuran, tuliskan dua besaran yang berbeda: jumlah keseluruhan dan jumlah komponen yang dilacak. Jika 500 gram larutan terdiri dari 12% zat terlarut menurut massa, massa zat itu $0.12(500)=60$ gram. Sisanya 440 gram. Persen ialah fraksi dari massa total, bukan massa zat itu sendiri.

**Konsentrasi** (*concentration*) di sini berarti rasio jumlah komponen terhadap total campuran, untuk basis yang ditentukan. Kata berkaitan dengan Latin *centrum*, pusat, melalui *concentrate*. Kita harus memakai jenis rasio yang sama di semua tahap, misalnya gram/gram, atau liter/liter hanya jika asumsi volume aditif benar.

Campuran yang kita gunakan di sini adalah model aritmetika ideal; tidak semua bahan mencampur secara aditif dalam pengukuran volume, dan tidak semua komponen benar-benar tidak menguap.

**Konservasi** (*conservation*, dari Latin *conservare*, menjaga tetap utuh) dalam model berarti komponen yang dilacak tidak berubah tanpa masuk atau keluar. Tidak mengharuskan jumlah total tetap: menambah air menaikkan total tetapi mungkin tidak mengubah jumlah zat terlarut.

### 8.1 Rasio dua komponen

Model cairan dua komponen total 162 mL. Komponen B 3.5 kali volume A. Misalkan A $x$, B $3.5x$. Dengan asumsi jumlah volume aditif, $4.5x=162$, maka A 36 mL dan B 126 mL. Periksa $36+126=162$ dan $126/36=3.5$. Jika hanya satu komponen diminta, jawab yang diminta; tidak perlu mengarang konsentrasi lain.

### 8.2 Pengenceran dengan menambah pelarut

*Dilute* atau mengencerkan berasal dari Latin *diluere*, mencuci atau membuat lebih encer memakai air. Model: campuran 240 gram berisi 30% zat X. Tambahkan air murni sebanyak $w$ gram sehingga konsentrasi X menjadi 18%. Massa X tidak berubah, $72$ gram, karena air tidak membawa X.

```math
\frac{72}{240+w}=0.18
\ \Longleftrightarrow\ 72=0.18(240+w)
\ \Longleftrightarrow\ 240+w=400.
```

Maka $w=160$ gram. Cek campuran akhir 400 gram, X 72 gram, proporsi 18%. Syarat $w\ge0$; pembagi $240+w>0$. Mengurangi konsentrasi sebesar 12 poin persentase tidak berarti menambah tepat 12% dari massa awal: hubungan melibatkan penyebut yang berubah.

Rumus umum jika massa awal $M$, fraksi awal $p>0$, target $q>0$ dan $q\le p$, maka $pM=q(M+w)$, sehingga $w=M(p/q-1)$. Jika $q>p$, rumus memberi $w<0$, artinya penambahan air tidak dapat mencapai target lebih pekat. Jika $q=0$ dan zat X awal nonnol, tidak ada penambahan air berhingga yang membuat konsentrasi tepat nol. Angka mendekati nol, tidak sama dengan nol.

### 8.3 Menambah komponen murni dari zat yang dilacak

Jika ada 15 gram X murni dan hendak membuat larutan ideal dengan fraksi X 25%, tambahkan $w$ gram air. Persamaan $15=0.25(15+w)$, total 60 gram, $w=45$ gram. Ini sebenarnya kasus pengenceran dengan $p=1$. Sebaliknya, jika campuran 80 g mengandung 20% X dan kita menambah **X murni**, massanya bukan tetap. Untuk target 50%: $16+w=0.5(80+w)$. Jadi $w=48$ g. Cek total 128 dan X 64, setengah.

### 8.4 Mengganti sebagian campuran

Sebuah wadah berisi 12 liter campuran homogen, 25% komponen X. Kita keluarkan $r$ liter campuran, kemudian kembalikan volume total menjadi 12 liter dengan X murni. Berapa $r$ untuk target 70%?

Sebelum pembuangan ada 3 liter X. Ketika $r$ liter campuran dikeluarkan, asumsi homogen memberi X yang ikut terbuang $0.25r$. X tersisa $3-0.25r$. Ketika X murni sebanyak $r$ ditambahkan, jumlah X menjadi $3-0.25r+r=3+0.75r$. Total akhir tetap 12, sehingga

```math
3+0.75r=0.70(12)=8.4
\ \Longleftrightarrow\ 0.75r=5.4
\ \Longleftrightarrow\ r=7.2.
```

Batas $0\le r\le12$ terpenuhi. Cek setelah dikeluarkan 7.2 L: X terbuang 1.8 L, X tersisa 1.2 L dalam volume 4.8 L; setelah tambah 7.2 L X, X menjadi 8.4 L dalam 12 L. Tidak boleh membuang air murni bila masalah mengatakan campuran homogen dikeluarkan.

Secara umum, total awal/akhir $M$, fraksi awal $p$, fraksi pengganti $s$, target $q$, maka jumlah zat terlarut akhir $p(M-r)+sr=qM$. Jika $s\ne p$, $r=M(q-p)/(s-p)$. Cek batas $0\le r\le M$. Jika fraksi pengganti sama dengan fraksi asal, penggantian tidak mengubah konsentrasi: untuk target sama semua $r$ layak, target berbeda tidak mungkin. Ini kasus koefisien nol dari Bagian A, muncul kembali dalam model nyata.

### 8.5 Penguapan dan batas kapasitas

*Evaporate* dari Latin *evaporare*, berkaitan dengan uap. Dalam model penguapan, pelarut keluar tetapi komponen yang dilacak tidak. Misal 300 gram campuran homogen memiliki 20% zat nonvolatil (tidak ikut menguap dalam model). Kita inginkan 40%. Jumlah zat 60 gram. Jika $e$ gram pelarut menguap, total akhir $300-e$ dan

```math
60=0.40(300-e)\quad\Longleftrightarrow\quad 300-e=150.
```

Jadi 150 gram pelarut harus hilang. Cek $60/150=0.40$ dan $150\le240$ (massa awal pelarut). Jika campuran hilang secara merata, bukan hanya pelarut, konsentrasinya tetap 20%; asumsi penguapan selektif menentukan rumus.

Sebuah wadah berkapasitas 10 L saat ini 4 L, dengan 75% X (3 L X). Untuk target 35%, penambahan pelarut tanpa pembuangan menuntut volume akhir $3/0.35=60/7\simeq8.57$ L, masih muat; tambahan $32/7\simeq4.57$ L. Untuk target 20%, volume akhir $3/0.20=15$ L, tidak muat. Volume maksimum 10 L memberi konsentrasi terkecil dalam operasi ini $3/10=30\%$. Jadi secara aritmetika kandidat tambahan 11 L memenuhi rasio, tetapi tidak memenuhi kapasitas.

**Pelajaran dari model campuran:** sebelum menulis persamaan, tentukan apakah total konstan, zat yang dilacak konstan, atau keduanya berubah. Pilihan operasi (menambah, membuang campuran, mengganti dengan komponen murni, atau menguapkan pelarut) harus dinyatakan, bukan ditebak.

*Kredit: [R1 §6 hlm. 47–48 dan 50–51](../../REFERENCES.md#r1), perubahan campuran melalui penambahan, penggantian, penguapan dan kapasitas; [R2 §5.6 hlm. 310–312](../../REFERENCES.md#r2), rasio isi dan perubahan pecahan.*

## 9. Model berulang: kapan suatu ambang tercapai?

Bab 0.3 memberi formula $M_n=M_0r^n$ setelah $n$ periode dengan faktor perubahan tetap $r>0$. Ini bukan persamaan linear terhadap $n$ karena peubah berada di eksponen. Tetapi kita sudah dapat menjawab soal ambang dengan pembandingan berulang, tanpa logaritma. Jika $0<r<1$ dan $M_0>0$, setiap periode lebih kecil daripada sebelumnya. Jika $r>1$, sebaliknya.

### 9.1 Penyusutan, jumlah sisa, dan ambang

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

Kapan pertama kali sisa tidak lebih dari separuh? Separuh 512, sehingga pada $n=2$ sisa 576 masih lebih besar, $n=3$ sisa 432 sudah kurang; pertama kali terdeteksi pada pemeriksaan menit ke-30. Kapan sekurangnya 70% awal telah hilang?

Ini berarti sisa tidak lebih dari 30%, yaitu 307.2. Periode 4 memberi 324, periode 5 memberi 243. Pemeriksaan pertama yang memenuhi adalah 50 menit. Untuk 80% hilang, ambang sisa 204.8. Periode 5 masih di atas, periode 6 di bawah, sehingga 60 menit. Jangan membandingkan sisa dengan 70% jika yang diminta 70% telah hilang.

Jika perubahan benar-benar terjadi dalam lompatan pada batas tiap periode, waktu mencapai ambang memang peristiwa pada batas itu. Jika model hanya memberi pengamatan tiap 10 menit dan jumlah menurun terus di antaranya, kita hanya tahu ambang dilintasi dalam periode antara dua pengecekan, bukan waktu tepat. Ini penting untuk model populasi, karena hitungan individu diskret tidak selalu boleh bernilai pecahan; tabel merupakan model jumlah kontinu atau perkiraan.

### 9.2 Pertumbuhan, lipat dua dan lipat tiga

Sebuah kuantitas berkembang 40% setiap tahun dalam model. Faktor $7/5=1.4$. Berapa tahun pertama ketika kuantitas setidaknya dua kali atau tiga kali asal? Tidak perlu mengetahui nilai awal jika positif: bagikan persamaan atau pertidaksamaan ambang dengan $M_0$.

Faktor relatif $1,1.4,1.96,2.744,3.8416$ pada tahun 0 sampai 4. Lipat dua pada tahun ke-3; lipat tiga pada tahun ke-4. Jika pertanyaan “persis dua kali lipat” pada suatu waktu kontinu, perlu model perubahan di antara tahun, bukan hanya tabel tahunan.

### 9.3 Menghitung nilai awal dan perkiraan

Jika suatu bahan setelah empat periode menyisakan 96 gram dan faktor sisa tiap periode $2/3$, maka $M_0(2/3)^4=96$. Bagi koefisien nonnol:

```math
M_0=96\cdot\left(\frac32\right)^4=96\cdot\frac{81}{16}=486.
```

Cek urutan 486,324,216,144,96. Bila model menyisakan seperdua setiap periode, mengganti faktor dengan $1/2$; bila yang **hilang** seperempat, faktor sisa $3/4$, bukan $1/4$. Jika data laporan pengukuran dibulatkan ke 96 gram terdekat, nilai balik 486 adalah perkiraan yang memakai 96 sebagai input, bukan bukti bahwa nilai awal tepat 486.

Contoh pembulatan jumlah diskret: model populasi rata-rata 12000 pada awal dan kehilangan 10% tiap periode, maka sesudah tiga periode $12000(0.9)^3=8748$. Ke ratusan terdekat 8700. Jika populasi sungguhan, variasi acak dan pembulatan harus ditetapkan terpisah; rumus ini hanya menentukan nilai model.

*Kredit: [R1 §5 hlm. 35–36, 39–41](../../REFERENCES.md#r1), pembagian berulang, penyusutan material/populasi, pembulatan, ambang separuh, 70%, 80%, lipat dua/lipat tiga; [R2 §5.6 hlm. 311](../../REFERENCES.md#r2), pemulihan jumlah awal pada tahap berulang.*

## 10. Review pengetahuan sebagai jembatan

R2 memeriksa kembali garis bilangan, pangkat, nilai mutlak, domain dan persamaan setelah latihan pemodelan. Kita gunakan review untuk melihat apakah kemampuan menafsirkan simbol tetap terjaga.

**Koordinat** bilangan pada garis bilangan ialah angka yang memberi posisi relatif titik terhadap titik asal 0 pada skala tertentu. Titik yang diasosiasikan dengan 3 berada tiga unit ke arah positif. Angka dan titik tidak identik sebagai objek; koordinat adalah label numerik dari titik berdasarkan skala.

Eksponen bulat positif menentukan banyak faktor identik dalam hasil kali berulang; $a^4=a\cdot a\cdot a\cdot a$. Jangan keliru menafsirkannya menjadi $4a$.

**Nilai mutlak** (*absolute value*, kata *absolute* terkait Latin *absolutus*, terlepas atau lengkap) menyatakan jarak bilangan ke nol. Definisi aljabarnya ialah

```math
|a|=\begin{cases}a,&a\ge0,\\-a,&a<0.\end{cases}
```

Misal $|-7|=7$, $|5|=5$, $|0|=0$. Jika $a<0$, lawannya $-a$ positif; kita tidak mengubah setiap minus menjadi plus secara sembarangan. Penafsiran jarak dan pembuktian sifat nilai mutlak dituntaskan di 2.1.

Domain $y=(x+2)/(x-3)$ melarang $x=3$, bukan $x=-2$ karena pembilang boleh nol. Jika $4p-11=9$, $p=5$; identitas $5p+7=5p+7$ berlaku untuk semua $p$ dalam domain, sedangkan $5p+1=5p+9$ kontradiksi. Review bentuk beberapa operasi: $3(2x-1)-4x=2(3-x)$ memberi $2x-3=6-2x$ sehingga $4x=9$, $x=9/4$. Cek kedua ekspresi = $3/2$. Kita tidak harus belajar semuanya dari awal setiap kasus baru; kemampuan memahami model bertumpu pada teknik yang telah diajarkan.

*Kredit: [R2 review §5.5 hlm. 304 dan §5.6 hlm. 313](../../REFERENCES.md#r2); pengetahuan prasyarat dari 0.1–1.3 A.*

## 11. Latihan bertingkat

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

## 12. Pembahasan latihan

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

## 13. Evaluasi penguasaan tanpa kunci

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

## 14. Ringkasan dan lintasan sumber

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

Dengan Bagian A dan B, Bab 1.3 telah meliputi teknik persamaan, pemodelan dan latihan review R2 §5.2–5.6. Audit isi R1 §5 kini bisa ditutup lintas Bab 0.3 dan Bab 1.3: aturan rasional, bukti irasionalitas, kalkulasi faktorial/binomial, persamaan termasuk bentuk kuadrat sederhana, aproksimasi akar dan seluruh keluarga model ambang/periode telah diajarkan. R1 §6 masih memiliki kewajiban pembuktian identitas hasil bagi polinomial dan parameter lingkaran di 4.1, 4.2, 6.3d dan 14.1; model satuan/perjalanan/campuran sudah mendapat pembahasan di Bagian B.

Status lengkap pada ledger tidak akan diberikan sampai seluruh bukti dan jenis latihan terkait selesai.

Kredit keseluruhan: [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009/PDF 2010, §5.5 hlm. 298–304, §5.6 hlm. 304–313 hingga sebelum §5.7](../../REFERENCES.md#r2); [R1 Lang, Basic Mathematics, 1971, §5 hlm. 35, 39–41, §6 hlm. 46–51](../../REFERENCES.md#r1); [H11](../../REFERENCES.md#h11) untuk asal istilah. Seluruh skenario, angka, penyajian, latihan, tabel dan pembahasan disusun untuk Math-Machine. Model ilmiah di sini memakai asumsi soal, bukan pengukuran aktual.

Bagian berikutnya Bab 1.4: bagaimana membaca pernyataan matematika, hipotesis, kuantor dan bukti.
