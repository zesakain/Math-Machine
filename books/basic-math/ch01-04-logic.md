# Bab 1.4 — Logika, pembuktian, himpunan dan notasi

Kamu telah belajar bahwa suatu persamaan dapat diubah tanpa mengubah himpunan solusinya, asalkan perubahan itu sah dan syaratnya dipertahankan. Sekarang kita akan belajar membaca alasan matematis itu sendiri. Mengapa sebuah contoh tidak membuktikan hukum umum?

Apa perbedaan antara membuktikan sebuah implikasi dan membuktikan kebalikannya? Mengapa dua koleksi yang tampak berbeda bisa merupakan himpunan yang sama? Ini bukan bab tambahan tentang hafalan simbol. Ini adalah alat membaca semua bab berikutnya.

**Prasyarat:** [Bab 0.2](ch00-02-arithmetic.md) (faktor dan paritas), [0.3](ch00-03-rational.md) (pecahan dan irasionalitas), [1.1](ch01-01-language.md) (objek dan simbol), [1.2](ch01-02-operation-laws.md) (hukum operasi), serta [1.3 A](ch01-03-equations.md) (persamaan dan domain). Tidak perlu mengenal kalkulus, logika simbolik lanjut atau pemrograman.

**Sasaran penguasaan.** Setelah bab ini, kamu semestinya mampu mengubah klaim verbal menjadi kalimat yang lengkap; menyatakan domain dan kuantor; menegasikan klaim termasuk syarat batas; membaca arah suatu implikasi; membuktikan kedua arah ekuivalensi; memilih bukti langsung, kontraposisi atau kontradiksi; membuktikan kesamaan himpunan melalui dua inklusi; membedakan indeks dari nilai; dan merapikan notasi tulisan sendiri.

## 1. Membaca matematika bukan perlombaan menyelesaikan halaman

Bayangkan kamu mulai membaca suatu pembuktian. Di tengahnya tertulis bahwa jumlah dua bilangan ganjil adalah genap. Kamu paham kalimat itu, tetapi belum yakin alasannya. Tidak perlu membaca seluruh buku dari awal lagi. Kembali ke definisi ganjil pada Bab 0.2.

Misalkan kedua bilangan adalah $2r+1$ dan $2s+1$. Jumlahnya $2(r+s+1)$, sehingga merupakan kelipatan 2. Sekarang kamu bisa melanjutkan paragraf semula dengan satu kewajiban yang sudah dipenuhi.

Sebuah buku harus diurutkan berdasarkan halaman, tetapi hubungan antarkonsep tidak harus berbentuk satu garis. Gunakan tiga putaran:

1. **Pratinjau:** lihat judul, sasaran, pernyataan hasil, satu contoh serta daftar istilah. Tujuannya melihat tujuan perjalanan, bukan menyatakan sudah menguasai.
2. **Pembacaan aktif:** ikuti setiap pernyataan; tandai kata yang belum didefinisikan; cari bab prasyarat ketika diperlukan. Berhenti jika sebuah langkah penting tidak mempunyai alasan. Kerjakan contoh tanpa melihat baris berikutnya. Jika terlalu sulit, baca bentuk yang lebih sederhana dahulu.
3. **Konsolidasi:** tulis dengan bahasamu sendiri, lakukan latihan baru, dan jelaskan mengapa kondisi tertentu diperlukan. Kembali lagi ke bagian yang gagal, bukan hanya soal yang salah.

Urutan buku adalah rute aman untuk membangun bukti secara sistematis, tetapi tidak menghalangi penjelajahan. Sebagai latihan, lihat [geometri 5.1](geometry/ch05-01-points-lines-distance.md) dan amati istilah jarak; kemudian kembali pada operasi bilangan yang menjadi alat ukurnya.

Kamu boleh membaca hasil geometri sebelum dapat membuktikannya. Beri tanda **belum dibuktikan** apabila kamu masih menggunakannya sebagai motivasi. Tidak semua paragraf perlu dibaca dengan kecepatan sama: ulasan yang sudah dapat kamu jelaskan boleh dilewati; pernyataan baru perlu ditelaah.

Buat catatan dua kolom: di kiri langkah yang kamu baca, di kanan alasan dan prasyaratnya. Contoh: dari $3x=12$ ke $x=4$, alasannya membagi kedua ruas dengan 3, yang bukan nol. Jangan menulis "dipindah" saja jika itu menyembunyikan operasi. Catatan ini juga membantu menemukan kesalahan penulis, bukan hanya kesalahan pembaca.

*Kredit pedagogis:* [R1](../../REFERENCES.md#r1), Interlude §1, hlm. 93–94, tentang beberapa cara membaca dan hubungan prasyarat. Rute tiga putaran dan latihan catatan di atas disusun baru.

## 2. Pernyataan dan perangkat pengetahuan

### Kartu istilah inti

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

*Kredit leksikal:* [H12](../../REFERENCES.md#h12). Sejarah kata membantu mengingat, bukan menjadi definisi formal. *Kredit akademik:* R1, Interlude §2, hlm. 94–98; hubungan dengan [Bab 1.2](ch01-02-operation-laws.md).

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

### Dari definisi ke bukti

Definisi menjelaskan cara istilah digunakan. Bilangan bulat $n$ disebut kelipatan 5 ketika ada bilangan bulat $k$ sehingga $n=5k$. Definisi ini menentukan apa yang harus dipenuhi; bukan dugaan empiris tentang bilangan. Teorema: jumlah dua kelipatan 5 merupakan kelipatan 5. Buktinya berbeda dari definisinya. Ambil $a=5r$, $b=5s$ dengan $r,s\in\mathbb Z$. Maka

```math
a+b=5r+5s=5(r+s).
```

Karena jumlah dua bilangan bulat masih bulat, definisi kelipatan berlaku pada $a+b$. Pembuktian memakai aturan yang sudah disediakan. Tidak ada kebutuhan mengukur benda untuk menetapkan hasil itu.

Kita menggunakan logika klasik di buku ini: pada setiap penilaian lengkap, suatu proposisi bernilai benar atau salah, dan tidak keduanya. Ini adalah kerangka penalaran yang kita pilih; bukan klaim bahwa setiap pertanyaan dunia nyata mudah dijawab.

Sebuah proposisi matematis bermakna bisa belum kita ketahui kebenarannya. Tidak mengetahui apakah $P$ benar berbeda dengan mengetahui $\neg P$ benar. Kebenaran suatu kalimat, bukti yang sudah dimiliki, dan tingkat keyakinan pribadi adalah hal berbeda.

## 3. Kuantor: kapan sebuah kondisi menjadi klaim?

*Kredit akademik:* R1, Interlude §2, hlm. 96–97 (kalimat lengkap dan domain). Simbol kuantor dijelaskan sebagai pengembangan eksplisit; sejarah notasi [H13](../../REFERENCES.md#h13).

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

**Kuantor universal** mengikat semua anggota domain; universal berarti mencakup keseluruhan (keluarga kata *universe*). **Kuantor eksistensial** memastikan keberadaan minimal satu anggota yang memenuhi syarat (keluarga kata *exist*, Latin *exsistere*). "Ada" tidak berarti "tepat satu".

Untuk membuktikan keberadaan, memberi satu contoh sah cukup. Untuk menyatakan keunikan, perlu alasan bahwa tidak ada kandidat lain yang memenuhi. Misalnya $x^2=16$ mempunyai dua solusi real, $4$ dan $-4$; klaim keberadaan benar tetapi klaim tepat satu salah.

Variabel yang sudah diikat oleh kuantor disebut **terikat**; variabel yang masih bergantung pada konteks luar disebut **bebas**. Misalkan $\exists x\in\mathbb R:\ x+y=3$. $x$ terikat, sedangkan $y$ bebas sampai dideklarasikan.

Jika $y$ real tertentu, memilih $x=3-y$ selalu bekerja. Kita dapat menulis klaim lengkap: $\forall y\in\mathbb R,\exists x\in\mathbb R:\ x+y=3$. Perhatikan urutan kuantor. Jika ditukar menjadi $\exists x\in\mathbb R,\forall y\in\mathbb R:\ x+y=3$, klaim salah: $y=0$ memaksa $x=3$, sementara $y=1$ memaksa $x=2$.

Tidak mungkin memilih satu $x$ yang sekaligus keduanya. Perbedaan ini kelak penting untuk definisi limit.

### Menegasikan tanpa membuang kasus batas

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

Contoh: negasi "untuk setiap bilangan bulat $n$, $n^2>0$" ialah "ada bilangan bulat $n$ sehingga $n^2\le0$". Saksi $n=0$. Satu saksi ini membatalkan klaim universal asli. Kita menyebutnya **kontra-contoh** (*counterexample*): objek yang memenuhi domain tetapi melanggar kesimpulan klaim umum.

Kata *counter-* bermakna melawan; contoh bukan penyangkal jika melanggar hipotesis sejak awal. Kredit etimologi [H12](../../REFERENCES.md#h12); untuk negasi relasi, R2 §2.2, hlm. 49.

## 4. Implikasi: panah yang tidak boleh dibaca terbalik

*Kredit akademik:* R1, Interlude §2, hlm. 94–96; [Bab 1.2](ch01-02-operation-laws.md) dan [1.3 A](ch01-03-equations.md).

**Implikasi** (*implication*, keluarga kata *imply*, dari *implicare*, melibatkan atau mengandung akibat) adalah hubungan "jika $P$, maka $Q$". Kita tulis $P\Rightarrow Q$. $P$ hipotesis, $Q$ kesimpulan. Pernyataan ini menuntut bahwa jika $P$ terpenuhi, $Q$ harus terpenuhi. Dalam logika klasik satu-satunya kasus yang membuat implikasi salah ialah $P$ benar dan $Q$ salah.

| $P$ | $Q$ | $P\Rightarrow Q$ |
|---|---|---|
| Benar | Benar | Benar |
| Benar | Salah | Salah |
| Salah | Benar | Benar |
| Salah | Salah | Benar |

Tabel ini adalah **konvensi makna** implikasi material, bukan hasil eksperimen. Mengapa dua baris terakhir benar? Implikasi hanya memasang tuntutan pada keadaan yang memenuhi hipotesis. Bila hipotesis gagal, keadaan tersebut tidak melanggar tuntutan.

Tidak berarti kesimpulan itu telah terbukti. Misalkan semua kotak berisi tepat 12 benda jika tertutup rapat. Kotak yang terbuka dan berisi nol benda tidak menyangkal pernyataan tersebut; kotak tertutup yang berisi satu benda akan menyangkalnya. Contoh kotak hanya menggambarkan makna logis, bukan aturan fisika.

### Arah utama dan kebalikannya

**Converse** atau konvers (Latin *conversus*, dari *convertere*, memutar arah) adalah $Q\Rightarrow P$. **Kontraposisi** (*contraposition*, akar Latin *contra* dan *ponere*, menempatkan berlawanan) adalah $\neg Q\Rightarrow\neg P$. Bentuk $\neg P\Rightarrow\neg Q$ sering disebut invers implikasi; jangan campurkan dengan invers perkalian di Bab 0.3.

Misalkan $n$ bulat, $P$: "$6\mid n$"; $Q$: "$3\mid n$". Notasi $d\mid n$ berarti $n=dk$ untuk suatu bulat $k$.

- Arah utama benar: dari $n=6k$ didapat $n=3(2k)$, dan $2k$ bulat.
- Konvers salah: $n=9$ kelipatan 3 tetapi bukan 6.
- Kontraposisi benar: bila $n$ bukan kelipatan 3 maka tidak mungkin kelipatan 6.
- Invers salah: $n=9$ bukan kelipatan 6 tetapi masih kelipatan 3.

Bukan hanya dua kalimat yang terdengar mirip. Kontraposisi ekuivalen dengan implikasi awal: kedua klaim salah persis ketika $P$ benar dan $Q$ salah. Konvers ekuivalen dengan invers, bukan otomatis dengan arah awal. Dalam bukti kamu boleh membuktikan kontraposisi daripada arah asli, tetapi tidak boleh membuktikan konvers saja dan menyatakan masalah selesai.

Contoh geometri: setiap persegi mempunyai empat sudut siku-siku; tidak setiap bangun dengan empat sudut siku-siku merupakan persegi. Persegi panjang berukuran sisi 3 dan 7 adalah penyangkal arah balik. Kita memakai definisi intuitif persegi dan persegi panjang di sini; pembahasan konstruksi geometri akan dilakukan dalam domain yang sama.

Jangan menggunakan gambar yang tampak persegi sebagai bukti bahwa sisi-sisinya sama panjang.

### Syarat perlu, syarat cukup, dan ekuivalensi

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

## 5. Tiga cara membangun bukti

*Kredit akademik:* R1, Interlude §2, hlm. 94–96; tinjau kembali R1 Bab 1 §4–5 melalui Bab 0.2–0.3. Kontradiksi berasal dari Latin *contradicere*, mengatakan sesuatu yang berlawanan ([H12](../../REFERENCES.md#h12)).

### Bukti langsung

Tujuan: untuk setiap $a,b$ bulat, bila $a$ dan $b$ kelipatan 7, maka $a-b$ kelipatan 7. Langkah:

1. Ambil $a,b$ sembarang bilangan bulat dengan hipotesis tersebut.
2. Definisi memberikan bulat $r,s$ dengan $a=7r$, $b=7s$.
3. Distribusikan: $a-b=7r-7s=7(r-s)$.
4. $r-s$ bulat karena bulat tertutup terhadap pengurangan.
5. Oleh definisi keterbagian, $7\mid(a-b)$. Bukti selesai.

Satu kandidat seperti $14-7=7$ hanya contoh; langkah 1 mengambil sembarang pasangan dengan hipotesis sehingga kesimpulan umum.

### Bukti kontraposisi

Tujuan: untuk setiap bulat $n$, bila $n^2$ genap maka $n$ genap. Lebih mudah membuktikan bahwa jika $n$ bukan genap maka $n^2$ bukan genap.

Berdasarkan pembagian dengan sisa 2 (Bab 0.2), setiap bulat genap atau ganjil. Maka $n$ tidak genap berarti $n=2k+1$ untuk bulat $k$.

```math
n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1.
```

Bagian dalam kurung adalah bulat; hasilnya ganjil, jadi tidak genap. Kontraposisi terbukti; dengan ekuivalensi logis, klaim asal juga terbukti. Di sini kita tidak sekadar mencoba $1,3,5$.

### Bukti kontradiksi

Tujuan: tidak ada bilangan bulat terbesar. Misalkan kebalikannya benar: ada bulat terbesar $M$. Karena $M$ bulat, $M+1$ juga bulat. Karena $1>0$, $M+1>M$. Ini berlawanan dengan hipotesis bahwa setiap bulat paling besar $M$. Jadi asumsi keberadaan bilangan bulat terbesar harus ditolak.

Bentuk umum: untuk membuktikan $A$, andaikan $\neg A$. Gunakan asumsi itu, hasil terdahulu dan aturan deduksi hingga memperoleh dua klaim yang tidak dapat sama-sama benar. Dalam logika klasik, kita menyimpulkan $A$. Jika kontradiksi sebenarnya berasal dari premis palsu yang lain, bukti tidak sah.

Jelaskan mana premis yang akan dilepas. Dalam [Bab 0.3](ch00-03-rational.md), bukti irasionalitas $\sqrt2$ memakai asumsi pecahan paling sederhana; hasil paritas menunjukkan kedua komponennya masih dapat dibagi 2, berlawanan dengan pemilihan bentuk paling sederhana.

### Memilih metode dan membaca status suatu klaim

| Bentuk target | Taktik awal | Tanda pemeriksaan |
|---|---|---|
| Semua anggota dengan kondisi tertentu memiliki sifat | Bukti langsung atau kontraposisi | Anggota sembarang, hipotesis dipakai. |
| Ada anggota yang memenuhi kondisi | Berikan saksi dan cek domain | Satu saksi cukup. |
| Tidak ada solusi | Kontradiksi atau analisis semua kemungkinan | Semua kandidat dieliminasi. |
| Dua kondisi ekuivalen | Dua arah, atau rangkaian ekuivalensi sah | Tidak ada arah hilang. |
| Klaim umum salah | Kontra-contoh | Memenuhi domain dan hipotesis namun gagal pada kesimpulan. |

Jika ingin membuktikan "semua $x$ real dengan $x^2>4$ memenuhi $x>2$", jangan memaksakan bukti. $x=-3$ memenuhi hipotesis tetapi membatalkan kesimpulan. Perbaikan yang benar adalah $x>2$ atau $x<-2$. Bukti bukan cara mempertahankan tebakan yang salah.

## 6. Kesamaan objek, kesetaraan kondisi dan representasi fisik

*Kredit:* R1, Interlude §2, hlm. 97–98, dan [Bab 5.1](geometry/ch05-01-points-lines-distance.md). Pembuktian teori kongruensi lengkap menunggu bab geometri.

Tanda $=$ untuk objek matematis dipakai ketika kedua sisi menunjukkan objek yang sama, meskipun bentuk penulisannya berbeda. $2/3$ dan $4/6$ adalah representasi bilangan rasional yang sama melalui definisi kesetaraan pecahan. Tetapi dua ruas garis di tempat berbeda tidak menjadi ruas garis yang sama hanya karena panjangnya sama.

Contoh: ruas dari titik koordinat $(0,0)$ ke $(2,0)$ dan ruas dari $(0,3)$ ke $(2,3)$ memiliki panjang 2 dalam geometri Euclid. Ruas pertama memuat $(1,0)$; ruas kedua tidak. Jadi himpunan titiknya berbeda. Yang sama adalah panjang keduanya.

Kedua ruas **kongruen** (*congruent*, Latin *congruere*, bersesuaian): salah satu dapat dipindahkan ke yang lain dengan transformasi pelestari jarak. Di sini perpindahannya adalah translasi tiga satuan pada arah vertikal; teori formal isometri dan kongruensi pada unit geometri berikutnya.

Serupa dengan dua segitiga yang bergeser: ukuran sisi dan luasnya bisa sama, bangunnya kongruen, tetapi lokasinya tidak sama. Dua lingkaran dengan jari-jari 4 dan pusat berbeda kongruen; bila pusatnya berbeda, lingkaran bukan himpunan titik yang sama.

Lebih umum, dalam geometri Euclid dua lingkaran kongruen jika dan hanya jika jari-jarinya sama: translasi pusat menyelaraskan dua lingkaran berjari-jari sama; sebaliknya transformasi pelestari jarak mempertahankan jari-jari (setengah diameter).

Ini sketsa dengan hasil geometri yang akan diformalkan pada unit transformasi. Ekuivalensi pernyataan juga lain: "$2x=8$" dan "$x=4$" mempunyai kondisi kebenaran yang sama untuk $x$ real, bukan rangkaian simbol yang sama.

Kita perlu membedakan benda yang direpresentasikan dari objek representasinya. Sebuah ubin panjang 30 cm tidak identik dengan bilangan 30. Angka 30, satuan cm, definisi panjang serta prosedur pengukuran bersama-sama membentuk deskripsi fisik.

Bila model mengasumsikan panjang tepat 30 cm, itu asumsi model. Meteran yang menunjukkan 30 cm adalah observasi dengan toleransi. Dari model dapat dideduksi keliling persegi dengan sisi 30 cm ialah 120 cm menggunakan aturan matematika; bukan jaminan pengukuran fisik akan persis 120 cm.

Intuisi gambar sangat berguna untuk menemukan konjektur (*conjecture*, dari Latin *conicere*, menyatukan atau melempar bersama; dugaan yang hendak diuji); hasil deduktif ditetapkan dengan alasan selain penampilan gambar.

## 7. Himpunan: dari kondisi ke kumpulan objek

*Kredit akademik:* R1, Interlude §3, hlm. 99–100 (hingga §4); sejarah simbol [H13](../../REFERENCES.md#h13), kosakata [H12](../../REFERENCES.md#h12).

**Himpunan** (*set*) dipahami sebagai koleksi objek yang ditentukan melalui anggotanya. Kata Inggris *set* memiliki sejarah makna kelompok/kumpulan; tidak perlu menafsirkan setiap makna biasa sebagai definisi matematis. **Elemen/anggota** (*element*, Latin *elementum*) ialah objek yang termasuk. **Subset** atau himpunan bagian terdiri atas *sub-* (di bawah) dan *set*: semua anggota koleksi pertama merupakan anggota koleksi kedua.

Kita memakai pengertian awal himpunan, tidak sedang membangun seluruh teori himpunan aksiomatik. Untuk koleksi yang didefinisikan di sini, domain dan syarat keanggotaan jelas. Notasi $\{2,4,6\}$ mendaftarkan tiga anggota.

Tulis $2\in S$ bila 2 anggota $S$, $5\notin S$ bila bukan. Urutan dan pengulangan dalam daftar anggota tidak menentukan anggota baru; $\{2,4,6\}=\{6,2,4,4\}$.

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

Kita mengizinkan $A=B$, sehingga selalu $A\subseteq A$. Himpunan bagian sejati memerlukan $A\subseteq B$ dan $A\ne B$, yang kita tulis $A\subsetneq B$. Jangan mencampurkan dua notasi; beberapa buku menggunakan $\subset$ dengan konvensi berbeda.

Rantai $\mathbb Z\subseteq\mathbb Q\subseteq\mathbb R$ mengikuti bahwa $n=n/1$ rasional untuk setiap bulat $n$ dan bilangan rasional termasuk real. Penyimpulan subset berantai: jika $x$ anggota koleksi pertama, maka ia anggota kedua, lalu ketiga. Ini adalah pembuktian, bukan gambar diagram saja.

### Himpunan dengan syarat

Tulis $\{x\in D:P(x)\}$ untuk semua anggota domain $D$ yang memenuhi kondisi $P(x)$. Contoh, $\{n\in\mathbb Z: 1<n<5\}=\{2,3,4\}$. Bila domain diganti menjadi real, kumpulan tersebut tidak sama: misalnya $2.5$ sekarang merupakan anggota. Deklarasikan domain walaupun ekspresi syaratnya sama.

Himpunan kosong, ditulis $\varnothing$, tidak memiliki anggota. $\{x\in\mathbb R:x>2\text{ dan }x\le2\}=\varnothing$ karena kondisi bertentangan. Contoh lain $\{x\in\mathbb Q:x^2=2\}=\varnothing$ berdasarkan teorema irasionalitas.

Pada real himpunan dengan persamaan sama tidak kosong. Contoh lain dengan pembatasan yang tersembunyi: $\{x\in\mathbb R:0<x<1,\ x/(x+1)=3/4\}$ kosong, sebab penyebut positif, sehingga $4x=3x+3$, memberi $x=3$ yang berada di luar interval.

Berbeda dari klaim bahwa persamaan itu mustahil di semua real. $\varnothing\ne\{0\}$ karena himpunan kanan mempunyai satu anggota. $\varnothing\subseteq A$ untuk setiap himpunan $A$ karena tidak ada anggota kosong yang dapat melanggar syarat subset. Jangan menyimpulkan $\varnothing\in A$ dari fakta ini.

### Kesamaan melalui dua inklusi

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

Mengapa satu inklusi tidak cukup? $\{2,5\}\subseteq\{2,5,8\}$, tetapi 8 tidak berada di kiri. Bahkan jika nilai terbesar dan terkecil cocok, dua himpunan belum tentu sama. Pada contoh $U,V$ di atas, bila $x$ dibatasi bulat, hanya 2, 5 dan 8 yang dihasilkan, sedangkan $V$ tetap mencakup 3.

Alasan arah balik gagal tepat saat kita membagi dan hasilnya tidak memenuhi domain bulat. Pemeriksaan ini menghubungkan bukti himpunan dengan pemodelan dan persamaan.

## 8. Indeks, posisi dan barisan berhingga

*Kredit:* R1, Interlude §4, hlm. 100–101 (bagian indeks pada teks utama); etimologi [H12](../../REFERENCES.md#h12).

Nama yang berbeda tidak memaksa objek berbeda. Kalimat "ambil $a,b$ real" mengizinkan $a=b$, kecuali tertulis $a\ne b$. Demikian pula $P,Q$ titik bisa merupakan titik yang sama. Mengapa penting? Pernyataan $(a-b)/(a-b)=1$ tidak sah jika kita hanya mengetahui $a,b$ real. Kita harus menambahkan $a\ne b$.

**Indeks** (*index*, Latin *index* dari *indicare*, menunjuk) adalah label posisi atau penanda anggota suatu keluarga. Bentuk $x_i$ mempunyai tanda bawah (*subscript*, *sub-* bawah, *script* tulisan); jangan salah membacanya sebagai $x$ kali $i$ atau $x^i$.

**Barisan** (*sequence*, Latin *sequi*, mengikuti) adalah objek berurutan. Secara tepat, sebuah barisan berhingga $x_1,\ldots,x_n$ memberikan satu nilai pada setiap posisi bulat dari 1 sampai $n$. Notasikan dengan tanda kurung $(x_1,\ldots,x_n)$ atau nyatakan jelas aturan indeksnya; berbeda dengan notasi himpunan yang mengabaikan posisi. Kadang indeks dimulai dari 0, sehingga $x_0,\ldots,x_n$ memiliki $n+1$ posisi, bukan $n$.

Contoh aturan $a_j=3-(-1)^j$ untuk $j=0,1,2,3,4$. Dari $(-1)^0=1$, didapat $a_0=2$; pangkat ganjil memberi $a_1=4$; selanjutnya $(2,4,2,4,2)$. Indeks 0 dan 2 berbeda tetapi $a_0=a_2$. Himpunan nilainya hanya $\{2,4\}$; barisannya mempunyai lima posisi.

Noncontoh sebuah barisan lengkap: hanya mengatakan "anggota 2 dan 4" tanpa urutan, panjang atau aturan posisi.

Dalam polinomial, indeks menyimpan posisi koefisien. Tulis $p(t)=6t^4-3t^2+6t+8$. Bentuk lengkapnya $a_4t^4+a_3t^3+a_2t^2+a_1t+a_0$. Dengan membandingkan suku, $a_4=6$, $a_3=0$, $a_2=-3$, $a_1=6$, $a_0=8$. Barisan koefisien dalam urutan pangkat naik adalah $(8,6,-3,0,6)$.

Suku pangkat tiga tidak tertulis bukan berarti posisinya tidak ada: koefisiennya nol. Jangan menghapus posisi nol jika barisan digunakan untuk merekonstruksi polinomial. Definisi derajat dan operasi polinomial akan diperdalam di Bab 3.1.

## 9. Notasi sebagai alat komunikasi, bukan dekorasi

*Kredit:* R1, Interlude §5, hlm. 102. **Catatan edisi:** daftar isi cetak hlm. xiii mencantumkan §4 sebagai Notation, sedangkan tubuh edisi 1971 memiliki §4 Indices dan §5 Notation. Keduanya wajib dicakup; lihat [audit sumber](COVERAGE.md).

Notasi (*notation*, Latin *notatio* dari *notare*, mencatat) adalah kesepakatan tanda untuk mewakili makna. Pemilihan bentuk adalah konvensi dan desain komunikasi; akibat matematis mengikuti definisi dan aturan, bukan penampilan hurufnya.

Umumnya gunakan huruf kecil $x,y,a,b$ untuk bilangan, kapital $P,Q$ untuk titik, $m,n$ untuk bulat, $f,g$ untuk fungsi (aturan penetapan keluaran; dibangun lengkap di unit 12). Dalam teks logika saya juga memakai $P,Q$ untuk proposisi.

Ini boleh pada paragraf yang berbeda dengan deklarasi jelas, tetapi tidak boleh membingungkan dengan titik pada argumen yang sama.

Contoh buruk: "Ambil $P$ salah satu titik pada segitiga, $P$ benar jika $m$ genap, dan $m(P)=m$." Kita tidak tahu apakah $P$ terakhir titik, sudut, atau proposisi; $m$ dipakai sebagai bilangan dan sebagai operasi ukur.

Perbaikan: "Ambil titik $T$ pada segitiga, sudut $\alpha$ di sudut tertentu segitiga, dan bulat $n$. Misalkan $E(n)$ berarti $n$ genap. Nyatakan ukuran sudut $\alpha$ dengan $\mu(\alpha)$ dalam derajat." Jika yang dimaksud ukuran numerik sudut sama dengan $n$, nyatakan $\mu(\alpha)=n$.

Sekarang label tidak tumpang tindih. Tidak ada keharusan semua penulis memilih huruf Yunani yang sama; yang wajib ialah konsistensi lokal, deklarasi yang jelas, dan kesepahaman pembaca.

Tata letak juga mempunyai fungsi. Pisahkan definisi, hipotesis, langkah dan hasil. Gunakan kelompok persamaan yang memperlihatkan operasi, bukan deretan simbol yang sukar ditelusuri. Jangan meringkas sehingga kehilangan domain atau lingkup kuantor.

Bila notasi buku terlalu padat atau ambigu, tulis ulang dengan legenda sendiri; uji apakah maknanya tetap sama. Menemukan dan memperbaiki kesalahan adalah bagian belajar. Kamu bukan diwajibkan mempercayai simbol hanya karena tercetak.

## 10. Konsolidasi simbol operasi dan relasi

*Kredit utama:* [R2](../../REFERENCES.md#r2), §2.2 hlm. 48–55 (sebelum §2.3), bersama kredit definisi di [Bab 1.1](ch01-01-language.md) dan prosedur [Bab 1.3 A–B](ch01-03-equations.md). Bagian ini memenuhi jenis latihan notasi dan operasi R2 yang perlu dituntaskan sebelum bab real.

Variabel dapat berubah nilainya dalam domain peninjauan; konstanta adalah suatu nilai tertentu yang dipertahankan tetap pada konteks. Sebuah kotak memiliki massa tetap $M$ yang belum diketahui. Mencari $M$ tidak membuat massa berubah; ia konstanta tak diketahui pada pengukuran itu.

Sebaliknya $t$ yang mencatat beberapa waktu mungkin variabel. Nama huruf saja tidak menentukan peran. Istilah *binary operation* (biner, Latin *bini*, dua-dua) menunjuk operasi yang menggunakan dua masukan. Penjumlahan adalah operasi biner pada real; pembagian memerlukan pengecualian penyebut nol, sehingga tidak terdefinisi pada seluruh pasangan real.

Perkalian $7x$, $7\cdot x$, $7(x)$, $(7)(x)$, $x\cdot7$ menyatakan nilai sama pada real; bentuk terakhir memakai komutativitas. Bisa juga ditulis $7\times x$, meski dalam aljabar tanda $\times$ mudah tertukar dengan huruf $x$.

Jumlah $a+b$ dan $b+a$ sama karena komutativitas. Selisih $a-b$ umumnya tidak sama dengan $b-a$. Pembagian $a/b$, $a\div b$, $\frac ab$ mempunyai syarat $b\ne0$; pada penulisan pembagian bersusun, pembagi di kiri, yang dibagi di kanan tanda pembagian. Jangan mengubah posisi tanpa alasan.

Aturan prioritas membakukan cara membaca, bukan teorema bahwa semua operasi bebas ditukar. Kelompok paling dalam diselesaikan dahulu, garis pecahan mengelompokkan pembilang dan penyebut secara terpisah, kemudian pemangkatan (detail lanjut Bab 2.3), kali dan bagi pada tingkat sama dari kiri ke kanan, lalu tambah dan kurang dari kiri ke kanan.

Tanda kurung biasa, siku, dan kurawal dapat digunakan untuk pengelompokan ekspresi jika konteksnya jelas; kurawal pada notasi himpunan berbeda perannya.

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

Jika diberikan formula hitungan, tugas evaluasi aritmetis tidak sama dengan membuktikan formula. Contoh: sebuah soal mengatakan banyak urutan tiga benda berbeda adalah $3\cdot2\cdot1$. Evaluasi menghasilkan 6. Soal lain memberikan model peluang $1-\frac{4\cdot3\cdot2}{4\cdot4\cdot4} = 1-\frac{24}{64}=\frac58$.

Di sini formula diberikan, bukan diturunkan sebagai teori peluang. Peluang adalah ukuran numerik kejadian pada model acak, kata *probability* dari keluarga *probable/probare* (lihat *proof*); pengetahuan tentang formula sebenarnya membutuhkan asumsi model. Jangan mengira setiap pecahan dari hitungan adalah peluang yang sah tanpa model.

## 11. Latihan bertingkat

Kerjakan tanpa kunci dahulu. Semua soalnya baru. Untuk latihan bukti, tulis kalimat yang lengkap. Di latihan 1–10, sebutkan alasan, bukan hanya simbol.

### A. Bahasa dan kuantor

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

### B. Implikasi dan pembuktian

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

### C. Himpunan, indeks, notasi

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

### D. Konsolidasi R2 dan keterampilan membaca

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

## 12. Pembahasan latihan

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

## 13. Evaluasi penguasaan tanpa kunci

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

## 14. Ringkasan dan jejak sumber

Bab ini mencakup lima bagian Interlude R1 (cara membaca; logika; himpunan; indeks; notasi), dan melengkapi R2 §2.2 bersama Bab 1.1 serta 1.3 A–B. Kamu kini bisa menyatakan kapan pernyataan lengkap, memberi alasan umum, membuat penyangkal, memisahkan objek dari ukurannya, mempertahankan domain, membuktikan dua inklusi, dan membaca data berindeks.

Kita tidak mengklaim telah membangun fondasi aksiomatik teori himpunan, teori urutan real atau kalkulus. Sesudah memahami arti syarat dan bukti, berikutnya kita belajar sistem bilangan real secara lebih terstruktur.

- [R1](../../REFERENCES.md#r1), Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971. Seluruh Interlude §§1–5: hlm. 93–102, dengan batas §1 hlm. 94 sebelum §2, §3 hlm. 99–100 sebelum §4, §4 hlm. 100–101 dan §5 hlm. 102. Materi diperiksa dari teks, bukan hanya TOC.
- [R2](../../REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, Connexions revisi 2009 (PDF 2010), §2.2 hlm. 48–55 sampai sebelum §2.3. Kredit teknik dan cakupan aritmetika serta notasi. Semua latihan bab ini disusun baru.
- [H12](../../REFERENCES.md#h12) dan [H13](../../REFERENCES.md#h13): etimologi dan sejarah simbol, bukan sumber pembuktian aljabar.
