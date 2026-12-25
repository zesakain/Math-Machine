# Bab 1.1 — Apa yang dimaksud dengan komputasi?

## Pertanyaan yang mengawali buku ini

Bayangkan tiga orang berada dalam ruangan yang berbeda. Orang pertama membawa kalkulator. Orang kedua memiliki beberapa tuas mekanik. Orang ketiga memiliki pena, kertas, dan kemampuan membaca petunjuk.

Ketiganya menerima dua bilangan dan mengembalikan jumlah yang benar. Apakah ketiganya melakukan pekerjaan yang sama? Ya, dari sudut masalah matematika. Namun cara pekerjaan itu berlangsung berbeda secara fisik.

Sekarang bayangkan tuas tadi ternyata macet. Pada satu percobaan, hasilnya kebetulan benar. Apakah kita boleh menyebut tuas itu sebagai penjumlah yang berfungsi? Tidak. Kesesuaian satu hasil tidak membuktikan kemampuan terhadap masukan lain.

Inilah pertanyaan pokok kita: **kapan suatu proses fisik merupakan implementasi komputasi, dan bukan sekadar proses yang kebetulan dapat dideskripsikan dengan matematika?** Kita akan mengembangkan jawaban secara bertahap. Belum perlu mengetahui C, transistor, atau assembly.

Setelah bab ini, kamu diharapkan dapat:

- membedakan fungsi matematika, prosedur, mesin abstrak, dan realisasi fisik;
- menelusuri suatu aturan perubahan keadaan tanpa bantuan bahasa pemrograman;
- menjelaskan perbedaan representasi dan objek yang direpresentasikan;
- menilai perangkat sederhana melalui uji masukan alternatif dan batas kemampuan;
- membedakan alat bantu hitung, mekanisme komputasi, komputer terprogram, serta universalitas.

Prasyarat: konsep fungsi dan relasi dari [Precalculus](../precalculus/README.md), serta konsep bukti dari [Basic Math](../basic-math/README.md). Ingat bahwa fungsi adalah aturan yang memasangkan setiap masukan di domain dengan tepat satu keluaran di kodomain. Kita akan memakainya sebagai bahasa untuk menyatakan masalah, bukan sebagai definisi lengkap mesin fisik.

## PCO01.01 — Masalah, fungsi, dan komputasi

### Dari menghitung menjadi mengolah simbol

Kata *computation* berakar pada bahasa Latin *computatio*, dari *computare*: memperhitungkan atau menggabungkan perhitungan. Kata *computer* dibentuk dari kata kerja *compute* dengan akhiran untuk pelaku; dalam sejarah bahasa Inggris istilah itu pernah menunjuk manusia yang bekerja menghitung sebelum dipakai untuk mesin. Lihat [asal kata computation](https://www.oxfordlearnersdictionaries.com/us/definition/english/computation) dan [computer](https://www.etymonline.com/word/computer).

**Definisi kerja (komputasi abstrak).** Komputasi adalah pelaksanaan aturan yang menentukan transformasi atas objek yang dapat dibedakan, misalnya simbol, bilangan atau keadaan, dalam suatu model yang ditetapkan.

Ini definisi kerja untuk pembelajaran, bukan klaim bahwa semua filsuf atau teori fisika menggunakan definisi identik. Definisi ini sengaja belum mengharuskan listrik, bilangan biner, transistor, atau layar. Kita juga tidak membatasi pembelajaran pada perhitungan aritmetika saja.

Misalkan sistem menerima sebuah kata yang terdiri atas huruf A dan B. Aturannya adalah mengganti A menjadi B, dan B menjadi A, tanpa menukar posisi.

Contoh: masukan `AABB` menghasilkan `BBAA`. Tidak ada operasi penjumlahan. Namun jelas terdapat transformasi simbol yang mengikuti aturan. Semua kata yang sah dapat diproses dengan aturan yang sama.

Noncontoh: menyebut `BBAA` sebagai jawaban terhadap setiap masukan, tanpa memperhatikan kata asal. Jawaban itu benar untuk `AABB`, namun gagal untuk `ABAB`. Ini adalah prosedur berbeda. Ia menghitung fungsi konstan, bukan fungsi penggantian simbol yang diminta.

Perhatikan bahwa fungsi konstan itu **bukan nonkomputasi**. Ia hanya noncontoh implementasi spesifikasi penggantian. Perbedaan ini penting ketika kita memeriksa bug. Kita tidak harus menuduh mesin sama sekali tidak melakukan komputasi untuk membuktikan bahwa mesin tersebut melakukan komputasi yang salah.

### Pisahkan spesifikasi dan prosedur

Ambil himpunan masukan $D=\{0,1,2,3,4\}$. Definisikan suatu fungsi $f:D\to D$ dengan rumus:

```math
f(n)=(n+2)\bmod 5.
```

Notasi modulo berarti sisa pembagian oleh bilangan positif. Dalam contoh ini $4+2=6$, dan $6$ dibagi $5$ bersisa $1$. Jadi $f(4)=1$.

Berikut tabel yang mendefinisikan perilaku fungsi secara lengkap.

| Masukan $n$ | Keluaran $f(n)$ |
|---:|---:|
| 0 | 2 |
| 1 | 3 |
| 2 | 4 |
| 3 | 0 |
| 4 | 1 |

Tabel itu dapat dijadikan spesifikasi: ketentuan tentang keluaran yang harus diperoleh. Kata spesifikasi berasal dari keluarga kata *specify*; di sini maksud praktisnya ialah menyatakan dengan tepat aturan dan batas yang hendak dipenuhi. Fungsi tidak menentukan apakah kita harus menggunakan motor, sakelar, tabel cetak, atau operasi aritmetika di CPU.

**Prosedur A:** tambahkan dua. Jika hasil sekurang-kurangnya lima, kurangi lima sekali.

**Prosedur B:** cari masukan pada kolom kiri tabel, kemudian baca satu sel di kolom kanan.

Keduanya memenuhi spesifikasi. Kita dapat membuktikannya. Untuk $0\le n\le2$, hasil penjumlahan dua lebih kecil daripada lima sehingga tidak perlu dikurangi. Untuk $3\le n\le4$, hasil berada antara lima dan enam sehingga pengurangan lima memberikan sisa yang benar.

Tidak ada masukan sah yang berada di luar dua kasus tersebut. Tabel B berisi tepat hasil untuk masing-masing kasus. Maka kedua prosedur menghitung fungsi yang sama di $D$.

Perhatikan batas pembuktian. Jika kita memperluas domain menjadi seluruh bilangan cacah, prosedur A tidak lagi benar dengan pengurangan sekali. Misalnya masukan $12$ menghasilkan $9$, bukan $4$. Batas suatu algoritma bukan catatan kecil; ia bagian dari klaim yang dibuktikan.

### Apa yang memiliki kebenaran?

Ada tiga pertanyaan yang perlu dipisahkan.

1. **Kebenaran matematis:** apakah prosedur menghasilkan keluaran sesuai fungsi pada setiap masukan dalam domain?
2. **Kebenaran implementasi:** apakah perangkat aktual melaksanakan prosedur seperti yang ditentukan, di bawah kondisi operasi yang disepakati?
3. **Kegunaan:** apakah waktu, ruang, biaya, dan keandalan perangkat memenuhi kebutuhan pemakai?

Bukti dua kasus tadi menjawab pertanyaan pertama. Belum satu pun percobaan mekanik dilakukan. Kita tidak boleh menyimpulkan dari bukti itu bahwa roda fisik tidak dapat rusak.

Sebaliknya, satu perangkat bisa berjalan sangat cepat tetapi memberikan jawaban salah. Kecepatan mengukur aspek yang berbeda dari kebenaran. Pembedaan ini akan muncul kembali ketika kita belajar compiler dan driver GPU.

**Landasan epistemologis.** Fungsi dan prosedur A/B adalah konstruksi asli buku ini. Pembuktian kebenaran A berlaku berdasarkan definisi fungsi dan pembagian domain. Pemisahan komputasi abstrak dari realisasi fisik selaras dengan pertanyaan implementasi yang diajukan Chalmers (K2, hlm. 391–393). Turing (K1, §§1–2, hlm. 231–233) memberi contoh bersejarah bahwa aturan atas simbol dapat dipelajari lewat mesin formal tanpa menentukan bahan fisik mesin. Bab ini tidak mengutip tabel mesin historis tersebut sebagai latihan.

## PCO01.02 — Algoritma, jejak eksekusi, dan keadaan

### Aturan yang dapat dijalankan

*Algorithm* berasal dari bentuk nama al-Khwarizmi dalam tradisi transmisi ilmu matematika ke bahasa Latin; lihat [catatan sejarah istilah dari NASA](https://science.nasa.gov/earth/earth-observatory/how-algorithm-got-its-name-91544/). Makna kontemporernya lebih luas daripada metode aritmetika saja.

**Definisi kerja (algoritma deterministik untuk masalah total).** Sebuah algoritma adalah deskripsi berhingga atas aturan yang cukup pasti untuk menghasilkan langkah-langkah efektif dan berhenti dengan hasil bagi setiap masukan sah. Efektif berarti langkah dapat dilaksanakan oleh model yang ditentukan, bukan sekadar diberi nama seperti “tebak hasil yang benar”.

Deterministik berarti pada kondisi yang sama, aturan menentukan tindakan berikutnya. Ini salah satu kelas algoritma, bukan pembatas seluruh komputasi. Model probabilistik, proses reaktif tanpa akhir, dan mesin dengan fungsi parsial akan dibedakan di bab berikutnya.

Contoh prosedur: untuk mencari jumlah tiga bilangan cacah, simpan hasil sementara nol, tambahkan bilangan pertama, kedua, lalu ketiga. Prosedur membutuhkan tiga penambahan.

Noncontoh sebagai algoritma dalam model penambahan: tulis “dapatkan jawabannya secara ajaib”. Instruksi itu tidak menetapkan operasi yang tersedia. Ia hanyalah permintaan terhadap hasil.

Tugas yang sama dapat mempunyai banyak algoritma. Model operasi menentukan biaya masing-masing. Dalam satu model, mencari entri tabel dapat dianggap satu operasi. Dalam model yang lain, kita harus mencari lokasi dengan beberapa langkah. Jangan membandingkan biaya tanpa menjelaskan model.

### Jejak eksekusi

Jejak (*trace*) adalah catatan urut kejadian. Dalam komputasi, jejak biasanya berisi keadaan atau tindakan selama satu eksekusi. Istilah Inggris tersebut juga dipakai untuk bekas langkah, sehingga sifat urutnya cocok dengan pengertian teknis yang kita gunakan.

Untuk menghitung jumlah 4, 7, dan 3, sediakan variabel hasil sementara $s$. Variabel di sini hanya nama yang digunakan bagi suatu nilai yang dapat berubah saat prosedur dijalankan; belum berarti unit memori mesin yang spesifik.

| Langkah | Operasi | Keadaan $s$ |
|---:|---|---:|
| 0 | Mulai | 0 |
| 1 | Tambah 4 | 4 |
| 2 | Tambah 7 | 11 |
| 3 | Tambah 3 | 14 |

Keluaran akhir adalah $14$. Kita memeriksa setiap keadaan antara karena kesalahan dapat terjadi sebelum keluaran akhir. Jika langkah kedua keliru dan kesalahan itu kemudian kebetulan dibatalkan oleh langkah ketiga, jawaban akhir saja menyembunyikan kegagalan prosedur.

Jejak adalah objek untuk satu masukan. Algoritma menentukan keluarga jejak untuk semua masukan sah. Itulah alasan mengapa satu jejak tidak cukup untuk mendefinisikan seluruh perilaku.

### Keadaan (*state*) dan transisi

Dalam pembelajaran ini **keadaan** adalah informasi yang model anggap perlu untuk menentukan perilaku berikutnya bersama masukan baru. Kata *state* di sini berarti kondisi sistem; *transition* berarti peralihan dari satu kondisi ke kondisi yang lain. Definisi ini tidak menyatakan bahwa selalu mungkin menemukan keadaan minimal.

Ambil roda dengan tiga posisi berlabel $0,1,2$. Setiap tekanan tombol P membuat roda bergerak satu posisi, sedangkan tombol R mengembalikan roda ke nol. Masukan P dan R merupakan simbol yang dapat dibedakan; tekanannya bisa diwujudkan lewat banyak medium.

Model abstrak terdiri atas himpunan keadaan $Q=\{0,1,2\}$, himpunan masukan $I=\{P,R\}$, keadaan awal $q_0=0$, dan fungsi transisi $\delta:Q\times I\to Q$. Simbol $\delta$ dibaca delta. Tuliskan tabelnya:

| Keadaan kini | P | R |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 2 | 0 |
| 2 | 0 | 0 |

Kita mulai dari 0. Diberikan urutan `P P R P P P`.

```math
0\to1\to2\to0\to1\to2\to0.
```

Langkah pertama adalah $\delta(0,P)=1$. Langkah kedua memakai keadaan baru sebagai argumen: $\delta(1,P)=2$. Reset tidak bergantung pada posisi awal; $\delta(2,R)=0$.

Hasil akhir nol. Dua urutan berbeda dapat berakhir di keadaan yang sama. Model ini tidak perlu mengingat seluruh riwayat masukan untuk menentukan langkah berikutnya. Ia hanya mengingat fase dalam siklus tiga posisi dan perubahan akibat reset.

Jika perangkat ternyata memberikan keluaran berbeda pada P berdasarkan jumlah tekanan terdahulu meskipun posisi roda sama, maka tabel itu bukan model lengkap perilakunya. Mungkin ada keadaan tersembunyi, misalnya tuas tambahan. Kita perlu memperbaiki model atau menyatakan kondisi operasi yang membuat perbedaan tersebut tidak relevan.

Model di atas merupakan contoh mesin keadaan berhingga (*finite-state machine*). *Finite* berarti berhingga: jumlah keadaan dapat dinyatakan oleh bilangan cacah tertentu. Nama ini diterapkan pada himpunan keadaan model, bukan jumlah semua susunan mikroskopis perangkat.

**Landasan epistemologis.** Model keadaan/transisi dan jejak merupakan definisi dan konstruksi baru. Chalmers K2 §2, hlm. 392–393, memformalkan pasangan keadaan/masukan dan keluaran/transisi. Turing K1 §§1–2 membedakan keadaan kendali dari konfigurasi lengkap yang juga mencakup pita dan lokasi bacaan. Kita belum membuktikan universalitas roda atau mesin Turing.

## PCO01.03 — Representasi dan implementasi fisik

### Yang diwakili bukan pembawanya

Tuliskan angka tiga dengan tiga cara: `3`, `III`, dan `●●●`. Ketiganya dapat menunjuk jumlah yang sama, tetapi bukan objek fisik atau susunan simbol yang sama. Apabila sebuah mesin hanya dapat membaca pola titik, memberi angka `3` tidak otomatis menjadi masukan yang sah.

Representasi (*representation*) di sini berarti hubungan sistematis antara suatu bentuk yang dapat dibedakan dan objek yang hendak diwakili. Kata tersebut berhubungan dengan verba *represent* (menghadirkan atau mewakili); makna teknisnya kita tetapkan lewat pemetaan.

Kita dapat menyusun pemetaan pengodean $E$ dan pembacaan $D$. Misalnya:

| Objek | Kode |
|---:|---|
| 0 | `AA` |
| 1 | `AB` |
| 2 | `BA` |
| 3 | `BB` |

Asal kata *encode* adalah gabungan awalan *en-* dan *code*, dalam arti memasukkan informasi ke dalam bentuk kode; lihat [etimologi encode](https://www.etymonline.com/word/encode). *Decode* adalah tindakan membaca kembali berdasarkan aturan kode, dengan awalan pembalikan *de-*.

Jika $E(2)=\text{BA}$, maka $D(\text{BA})=2$. Untuk seluruh domain ini kita dapat memeriksa bahwa:

```math
D(E(n))=n.
```

Pemetaan tersebut dapat dibalik pada citranya karena setiap objek memperoleh kode berbeda. Jika dua objek diberi kode yang sama, pembaca deterministik tidak dapat mengembalikan keduanya secara tepat tanpa informasi tambahan. Inilah alasan kita harus menentukan apa yang diwakili sebelum menentukan bit, byte, atau tegangan.

Kode `BA` juga dapat diartikan sebagai instruksi, nama, atau tekstur, bergantung pada konteks pembacaan. Mesin tidak secara ajaib mengetahui makna dari bentuknya. Interpretasi adalah bagian hubungan antara kode, sistem, dan tujuan.

### Korespondensi aturan dengan proses

Implementasi (*implementation*) adalah realisasi suatu spesifikasi oleh sistem konkret. Kita memperkenalkan kriteria operasional terbatas untuk mesin deterministik berhingga, bukan keputusan final atas seluruh filsafat komputasi.

Misalkan himpunan keadaan fisik yang diizinkan adalah $P$. Fungsi pembacaan $\phi:P\to Q$ memetakan keadaan fisik ke keadaan abstrak. Misalkan aksi fisik pada perangkat yang menerima perintah $a$ diberi nama $T_a:P\to P$.

Suatu implementasi memenuhi model transisi abstrak apabila, untuk setiap kombinasi keadaan fisik yang diizinkan dan perintah sah, hubungan berikut terpenuhi:

```math
\phi(T_a(p))=\delta(\phi(p),a).
```

Baca dari kiri: jalankan proses fisik terlebih dahulu, lalu baca hasilnya. Baca dari kanan: baca keadaan fisik terlebih dahulu, kemudian hitung transisi abstraknya. Kedua jalur harus berakhir pada keadaan abstrak yang sama.

![Dua jalur yang harus cocok](assets/commuting-transition.svg)

Kriteria juga mengharuskan adanya cara menyiapkan keadaan awal dan memasukkan masukan yang sah, serta membaca keluaran sesuai spesifikasi. Kita menggunakan kelas keadaan fisik yang dapat dibedakan dan batas operasi yang eksplisit, bukan label yang ditentukan ulang agar setiap percobaan tampak benar.

### Contoh: dua bahan, satu aturan

Roda yang memiliki tiga posisi dapat diberi kode nol, satu, dua. Tekanan P menggeser roda satu posisi; reset memindahkan penunjuk ke nol.

Sekarang buat mesin lain dari tiga lampu yang menyala tepat satu pada satu waktu. Tombol P memadamkan lampu aktif dan menyalakan lampu berikutnya. Tombol R memadamkan semuanya selain lampu pertama. Misalkan rangkaiannya benar-benar bekerja sesuai aturan itu.

Roda menggunakan posisi sebagai pembawa keadaan. Mesin lampu menggunakan pola menyala/padam. Pembacaan terhadap kedua perangkat berbeda: sudut yang stabil atau indeks lampu yang aktif. Namun transisi abstraknya sama. Untuk masing-masing perangkat, kita uji P dan R pada setiap keadaan 0, 1, dan 2. Ada enam kombinasi.

Pada roda, jalur fisik dari posisi kedua melalui P sampai posisi pertama sesuai tabel. Pada lampu, jalur fisik dari lampu terakhir melalui P menyalakan lampu pertama. Dalam dua kasus, pembacaan memberikan nol.

Kata *medium* dalam konteks ini berarti bahan atau sistem pembawa keadaan dan proses. Medium bukan algoritma. Suatu medium juga tidak cukup hanya mampu menunjukkan label yang berbeda; ia harus memiliki transisi yang terkontrol dan dapat dibaca kembali. Kemampuan merealisasikan aturan, bukan nama bahannya, yang perlu diuji.

### Mengapa satu rekaman tidak memadai?

Misalkan roda rusak sehingga tidak dapat berreset dari posisi satu. Pada uji `P P P`, kerusakan itu tidak teramati: roda kembali ke nol. Apakah perangkat memenuhi model? Tidak. Kombinasi keadaan satu dan R merupakan masukan sah. Model mengharuskan nol, tetapi perangkat rusak memberikan keadaan satu.

Hal yang sama berlaku terhadap pemetaan semu. Kita dapat merekam bayangan tiang pada tiga waktu dan memberi label urut 0, 1, 2. Data itu kebetulan mirip suatu potongan jejak roda. Namun belum ada mekanisme yang menanggapi P dan R pada semua keadaan seperti roda.

Pertanyaan yang lebih kuat adalah: **jika keadaan yang relevan disiapkan dan masukan sah yang berbeda diberikan, apakah transisi yang sesuai tetap terjadi?** Uji kondisional ini tidak sekadar mencocokkan rangkaian kejadian aktual. Dalam teknik, hal itu mendorong kita merancang uji kombinasi masukan, memeriksa mekanisme, serta menyatakan lingkungan operasi.

Ini bukan berarti semua benda alami dilarang digunakan untuk menghitung. Kita mungkin dapat merancang perangkat dengan komponen alami tertentu untuk merealisasikan apa yang dibutuhkan. Yang harus diperiksa adalah hubungan kausalnya, bukan apakah bahan itu tampak seperti komputer modern.

### Teorema jejak untuk model ini

Andaikan keadaan awal fisik $p_0$ dibaca sebagai $q_0$. Andaikan hubungan transisi di atas berlaku dan setiap langkah tetap berada dalam domain fisik yang diizinkan.

Untuk suatu urutan masukan $a_1,\ldots,a_n$, bentuk dua jejak dengan aturan:

```math
p_{k+1}=T_{a_{k+1}}(p_k),\qquad q_{k+1}=\delta(q_k,a_{k+1}).
```

**Klaim.** Pada setiap indeks $k$ antara nol dan $n$, pembacaan keadaan fisik sama dengan keadaan abstrak: $\phi(p_k)=q_k$.

**Bukti.** Pada $k=0$, persamaan benar karena asumsi persiapan keadaan awal. Anggap benar pada suatu $k$. Kita substitusikan definisi langkah fisik dan memakai asumsi kesesuaian transisi.

```math
\begin{aligned}
\phi(p_{k+1})&=\phi(T_{a_{k+1}}(p_k))\\
&=\delta(\phi(p_k),a_{k+1})\\
&=\delta(q_k,a_{k+1})\\
&=q_{k+1}.
\end{aligned}
```

Jadi klaim juga benar pada indeks berikutnya. Induksi memberikan hasil untuk seluruh jejak berhingga.

Bukti ini adalah konsekuensi matematis dari asumsi kita, bukan bukti bahwa perangkat nyata bebas dari gangguan. Misalnya jika roda terpeleset, persamaan transisi bisa gagal dan induksi tidak lagi berlaku. Dalam bab medium fisik nanti, kita akan menghubungkan kelas keadaan, noise margin, waktu pemulihan, dan toleransi.

**Kredit sumber.** K2 Chalmers §2 hlm. 392–393 dan pembahasan pemetaan semu hlm. 398–399 memberikan motivasi hubungan antara transisi formal dan hubungan kausal nyata. K3 Piccinini, *Computers*, §1 hlm. 34–35 membedakan organisasi fungsional mekanisme dan bahan yang digunakan. Persamaan, roda/lampu, uji enam kombinasi, dan bukti induksi di atas adalah formulasi pedagogis orisinal, khusus model deterministik sederhana; tidak diklaim sebagai teorema universal semua teori komputasi.

## PCO01.04 — Apakah semua mekanisme komputasi disebut komputer?

### Definisi bukan merek produk

Kita sudah melihat penjumlah, penggantian simbol, roda penghitung, serta mesin lampu. Apakah semuanya komputer dalam arti yang sama seperti laptop? Belum tentu. Sebuah pintu yang dibuka tombol mempunyai perubahan keadaan, tetapi menggambarkan perubahan itu sebagai tabel tidak langsung menjawab apakah pintu berfungsi sebagai mesin untuk mengolah simbol.

Gunakan pengelompokan berikut sebagai konvensi pembelajaran.

- **Alat bantu komputasi:** manusia masih harus memilih dan menjalankan langkah utama; contohnya kertas kerja perhitungan.
- **Mekanisme komputasi khusus:** suatu perangkat mengolah representasi menurut aturan tertentu, misalnya rangkaian penjumlah yang dibuat untuk satu operasi.
- **Komputer terprogram:** perangkat mampu melaksanakan rangkaian operasi menurut instruksi yang dapat diubah dalam cara pemrograman yang didukungnya.
- **Komputer tujuan umum:** perangkat terprogram mendukung beragam jenis tugas, dalam batas sumber daya fisik yang tersedia.

Klasifikasi ini memisahkan kemampuan, bukan menilai apakah perangkat tersebut berguna. Tidak ada syarat layar, keyboard, kipas, baterai, atau rumah komputer. Mesin tertanam tanpa monitor dapat menjadi komputer terprogram. Sebaliknya, layar yang hanya menampilkan satu pola tetap tidak membuktikan kemampuan pemrograman.

Istilah *programmable* berasal dari *program* dan akhiran pembentuk sifat *-able*: dapat diberi program. Program adalah representasi instruksi yang mengatur pemilihan atau urutan tindakan. Satu mesin dengan program tetap tetap dapat menghitung. Jadi tidak setiap komputasi adalah eksekusi program yang dapat diganti oleh pemakai.

Khusus atau tujuan umum merupakan pertanyaan tentang tugas yang diizinkan. Terprogram atau tidak merupakan pertanyaan tentang perubahan aturan yang didukung. Analog atau digital merupakan pertanyaan tentang cara keadaan direpresentasikan. Ketiga sumbu itu jangan dicampur.

### Turing completeness sebagai batas ideal

Kata *universal* di sini berarti kemampuan mensimulasikan setiap komputasi dalam kelas formal yang ditentukan, dengan sumber daya ideal yang sesuai. *Turing-complete* (lengkap dalam pengertian model Turing) adalah istilah untuk sistem yang, dengan asumsi ideal sumber daya yang dapat diperluas, mampu merealisasikan komputasi yang dapat dilakukan mesin Turing.

Turing dalam makalah K1 §§1–2 memulai dengan mesin formal yang mempunyai aturan lokal, keadaan kendali berhingga, dan pita tempat menyimpan simbol. Dalam §6 ia memperkenalkan mesin universal. Kita akan mempelajari konstruksi tersebut dan batas komputabilitas secara formal, bukan hanya memercayai namanya.

Apa artinya bagi roda tiga posisi tadi? Roda memiliki tiga keadaan yang dapat dijangkau. Ia tidak mempunyai pita yang dapat diperluas dan tidak menyediakan mekanisme untuk menjalankan aturan mesin lain. Roda menghitung fase modulo tiga, tetapi model tersebut bukan komputer universal. Ia masih contoh mekanisme komputasi khusus yang berguna.

Contoh lain: kalkulator yang hanya memiliki beberapa fungsi terpasang. Kemampuannya nyata, tetapi tidak otomatis dapat menjalankan algoritma sebarang. Turing completeness bukan syarat untuk sebuah perangkat menghitung.

Laptop fisik pun memiliki kapasitas memori terbatas. Jika kita membicarakan universalitas arsitektur atau bahasa pemrograman, biasanya kita menggunakan model ideal dengan sumber daya yang bisa diperluas. Pernyataan formal itu tidak berarti satu laptop tertentu dapat menampung data tak terhingga atau menyelesaikan semua masalah dalam waktu terbatas.

### Ringkas kriteria sebelum menguji sebuah benda

1. Nyatakan komputasi target: masukan, keadaan, transisi, dan keluaran.
2. Identifikasi batas fisik sistem dan pembawa keadaan yang dapat dibedakan.
3. Tetapkan pengodean, prosedur persiapan, dan pembacaan yang konsisten.
4. Periksa apakah hubungan fisik mengimplementasikan transisi pada kondisi sah, termasuk masukan alternatif; jangan hanya cocokkan jejak setelah kejadian.
5. Tentukan kapasitas, toleransi kesalahan, lingkungan operasi, dan kelas kemampuan. Jika berkata terprogram atau universal, jelaskan definisi dan asumsi yang dimaksud.

**Status epistemologis.** Lima langkah ini adalah kerangka kerja rekayasa yang kita adopsi untuk menilai implementasi deterministik. Piccinini K3 hlm. 35–40 mengembangkan pembedaan mekanisme hitung, komputer, penggunaan program, dan pembatasan kapasitas. Chalmers K2 hlm. 400 menawarkan perspektif yang lebih menekankan kemampuan diprogram ketika memakai istilah komputer. Kedua argumen memberikan alasan untuk membedakan kelas perangkat; tidak ada definisi ontologis tunggal yang kita nyatakan terbukti hanya dari satu artikel. Teori analog, stokastik, kuantum, dan fisika komputasi mempunyai pertanyaan tambahan yang kita cadangkan untuk bagian berikutnya.

## Latihan bertingkat

Kerjakan tanpa melihat pembahasan. Untuk pertanyaan tentang perangkat, sebutkan spesifikasi dan batas asumsi. Seluruh soal berikut orisinal.

**1.** Hitung $f(2)$ dan $f(3)$ untuk fungsi modulo lima pada bab ini.

**2.** Berikan masukan sah yang menghasilkan keluaran 0 pada fungsi tersebut.

**3.** Berikan satu masukan di luar domain terbatas yang membuat prosedur pengurangan sekali gagal.

**4.** Untuk kata `BAABA`, terapkan aturan tukar A dan B.

**5.** Fungsi konstan mengembalikan `AAAA` untuk setiap kata empat huruf. Apakah fungsi itu tidak dapat menjadi komputasi? Jelaskan.

**6.** Susun jejak jumlah berurutan 6, 1, 8 dari nol.

**7.** Susun jejak dari roda tiga posisi untuk `P R P P R P` dari nol.

**8.** Mulai dari posisi dua. Jalankan `P P R P`.

**9.** Berapa banyak kombinasi keadaan/masukan pada roda jika ditambah sebuah tombol S yang mempertahankan posisi?

**10.** Tuliskan kolom tabel transisi untuk tombol S.

**11.** Kode `AA`, `AB`, `BA`, `BB` mewakili 0 sampai 3. Baca `BB AB BA` dengan pemisahan blok dua simbol.

**12.** Ubah kode menjadi $E(1)=\text{AA}$ sementara $E(0)=\text{AA}$. Tunjukkan alasan pembacaan balik unik gagal.

**13.** Sebuah alat mengeluarkan kode `AB` untuk semua masukan. Uji apakah ia dapat menggantikan fungsi identitas pada empat kode.

**14.** Gambarkan dua realisasi fisik berbeda untuk roda penghitung tiga posisi. Sebutkan pembacaan keadaan masing-masing. Tidak perlu membangunnya.

**15.** Sebuah roda hanya mengikuti P dengan benar, tetapi R tidak berpengaruh. Berikan uji terpendek dari keadaan awal nol yang menunjukkan kegagalannya.

**16.** Jika perangkat selalu kembali ke nol setelah setiap perintah, temukan kombinasi tabel yang melanggar spesifikasi roda.

**17.** Uji `P P P R` pada roda rusak yang R-nya tidak berfungsi menghasilkan nol. Apakah uji ini membuktikan reset bekerja? Jelaskan.

**18.** Mengapa keadaan awal merupakan asumsi penting pada teorema jejak?

**19.** Jika satu langkah keluar dari domain fisik diizinkan, dapatkah kita lanjutkan bukti induksi tanpa asumsi baru?

**20.** Sebuah papan tercetak berisi tabel hasil penjumlahan, tetapi pembaca manusia memilih baris dan kolom. Klasifikasikan peran papan dan manusia dengan konvensi bab ini.

**21.** Berikan contoh mekanisme pengolah simbol dengan tujuan khusus yang tidak lengkap-Turing.

**22.** Mengapa program yang dapat diganti bukan bukti otomatis universalitas?

**23.** Jelaskan perbedaan antara satu hasil yang benar, implementasi sesuai spesifikasi, dan perangkat andal secara fisik.

**24.** Buat spesifikasi mesin dua posisi A dan B dengan perintah T (tukar posisi) dan S (tetap). Tentukan tabel lengkap dan jejak untuk `T S T T` dari A.

## Pembahasan latihan

**1.** Dari tabel, $f(2)=4$ dan $f(3)=0$. Kasus kedua memakai sisa hasil $3+2=5$ dibagi lima.

**2.** Masukan 3. Hanya baris ini mempunyai keluaran 0 pada domain yang tertera.

**3.** Misalnya 10. Tambah dua, kurangi lima sekali menghasilkan 7. Sisa pembagian 12 oleh lima sebenarnya 2.

**4.** `ABBAB`. Periksa lima posisi satu demi satu, tanpa membalik urutannya.

**5.** Tetap bisa menjadi komputasi fungsi konstan. Yang salah ialah menggunakannya untuk spesifikasi tukar-simbol ketika masukan alternatif memerlukan hasil berbeda.

**6.** Jejaknya $0\to6\to7\to15$.

**7.** Jejaknya $0\to1\to0\to1\to2\to0\to1$.

**8.** Jejaknya $2\to0\to1\to0\to1$.

**9.** Tiga keadaan dan tiga masukan memberikan sembilan kombinasi.

**10.** Pada baris 0 keluaran 0, pada baris 1 keluaran 1, dan pada baris 2 keluaran 2.

**11.** `BB` adalah 3, `AB` adalah 1, `BA` adalah 2. Urutannya 3, 1, 2.

**12.** Jika pembaca mengembalikan 0 untuk `AA`, ia tidak mengembalikan 1 ketika membaca pengodean 1. Jika mengembalikan 1, kegagalan berbalik. Tidak ada satu keluaran deterministik yang memenuhi dua syarat sekaligus tanpa informasi lain.

**13.** Tidak. Masukan `AA` saja sudah membedakan keduanya. Identitas harus memberikan `AA`, bukan `AB`.

**14.** Misalnya poros mekanik tiga takik yang dibaca dari penunjuk, dan tiga lampu dengan satu lampu aktif yang dibaca dari indeksnya. Untuk memenuhi spesifikasi, keduanya memerlukan transisi P/R yang diatur, bukan hanya tiga keadaan yang dapat dilihat.

**15.** `P R`. Setelah P, posisi menjadi satu. Reset yang benar harus memindahkan ke nol; perangkat rusak tetap satu. Uji satu perintah dari nol tidak membedakannya.

**16.** Keadaan 0 dengan P. Spesifikasi menghendaki 1, sedangkan perangkat memberi 0.

**17.** Tidak. Tiga P membuat posisi kembali nol sebelum R. Baik reset berfungsi maupun tidak, hasil nol. Uji reset pada posisi bukan nol, seperti `P R`.

**18.** Induksi memerlukan kasus dasar yang menghubungkan keadaan awal fisik dengan keadaan awal abstrak. Jika keduanya sudah berbeda, hubungan transisi yang benar tidak membuat klaim kesamaan pada indeks nol benar.

**19.** Tidak. Hipotesis transisi hanya berkuantor atas domain sah; langkah berikutnya mungkin tidak didefinisikan. Perlu perbaikan domain, spesifikasi keadaan gagal, atau bukti bahwa keadaan tersebut tidak dapat dijangkau.

**20.** Papan adalah alat bantu yang menyimpan informasi; manusia mengendalikan pencarian dan pembacaan. Kombinasi keduanya melakukan prosedur, tetapi papan yang berdiri sendiri tidak otomatis melakukan pencarian.

**21.** Roda modulo tiga adalah contoh yang sudah lengkap. Model mempunyai keadaan berhingga tetap dan hanya menjalankan dua transisi yang disediakan.

**22.** Perangkat mungkin menyediakan hanya dua program tetap yang dapat dipilih. Pemrograman terbatas tidak menjamin mampu mensimulasikan setiap mesin Turing.

**23.** Hasil benar adalah klaim tentang satu percobaan. Implementasi benar adalah kesesuaian terhadap semua masukan dan keadaan sah menurut model. Keandalan fisik memerlukan asumsi dan pengukuran kondisi operasi; bukti matematis saja tidak membuktikan hal itu.

**24.** Tabelnya:

| Keadaan | T | S |
|---|---|---|
| A | B | A |
| B | A | B |

Dari A, jejaknya `A B B A B`. Keadaan akhir B.

## Evaluasi penguasaan bab

Jangan mengandalkan memorisasi contoh. Jelaskan alasan dan batasnya. Sediakan pembahasan sendiri terlebih dahulu.

1. Buat fungsi atas tiga simbol berbeda dan dua prosedur yang menghitung fungsi yang sama. Buktikan untuk seluruh domain.
2. Buat suatu prosedur yang benar di domain kecil tetapi gagal pada domain yang lebih luas. Berikan kontra-contoh yang eksplisit.
3. Buat mesin penghitung modulo empat dengan perintah naik, turun, dan reset. Tuliskan semua 12 transisi.
4. Berikan jejak mesin tersebut dari nol untuk naik, naik, turun, reset, turun. Jelaskan keadaan akhir.
5. Berikan dua pilihan pengodean empat keadaan, salah satunya tidak injektif. Buktikan kapan pembacaan balik bisa dilakukan.
6. Ajukan realisasi mekanik atau optik. Terangkan bagaimana menyiapkan keadaan dan bagaimana setiap masukan menyebabkan transisi, apa yang diuji, serta bagaimana hasil dibaca. Jelaskan satu kondisi kegagalan.
7. Tunjukkan pada contoh konkret mengapa pemetaan setelah kejadian terhadap satu jejak tidak membuktikan implementasi seluruh tabel.
8. Buktikan kembali teorema kesesuaian jejak dengan notasi sendiri. Sebutkan dua hipotesis yang tidak boleh dihilangkan.
9. Bandingkan alat bantu hitung, mekanisme khusus, komputer terprogram, dan komputer universal. Berikan masing-masing satu contoh atau model.
10. Sebuah perangkat nyata memori terbatas disebut mampu menjalankan bahasa Turing-complete. Jelaskan level abstraksi klaim tersebut dan keterbatasan fisiknya.

### Kunci diagnosis evaluasi

1. Harus membedakan fungsi dari cara. Misalnya siklus A→B→C→A dapat dilakukan lewat tabel atau indeks modulo tiga; bukti mencakup ketiga masukan.
2. Contoh satu pengurangan modulo lima seperti latihan 3 sah; tuliskan domain yang benar dan masukan gagal.
3. Untuk setiap $q\in\{0,1,2,3\}$, naik adalah $(q+1)\bmod4$, turun $(q+3)\bmod4$, reset nol. Tabel harus memiliki 12 baris/sel transisi tanpa yang hilang.
4. $0\to1\to2\to1\to0\to3$. Turun dari nol berputar ke tiga.
5. Empat pola unik dapat dibaca balik; dua keadaan dengan kode sama tidak dapat dibedakan oleh fungsi pembacaan yang hanya menerima kode itu.
6. Harus ada mekanisme nyata atau rancangan yang diberikan dengan syarat, bukan sekadar *memberi nama*. Nyatakan kondisi kegagalan, misalnya pembacaan dua keadaan yang tumpang tindih. Rancangan bukan hasil eksperimen.
7. Roda rusak reset adalah contoh yang cukup: jejak P saja cocok, tetapi R pada posisi bukan nol gagal. Bukti satu eksekusi tidak memverifikasi semua kombinasi.
8. Induksi kasus dasar dan langkah memakai kesesuaian transisi. Keadaan awal sesuai dan setiap keadaan/perintah tetap sah merupakan dua hipotesis pokok.
9. Misalnya kertas tabel, penghitung modulo tiga, mesin dengan instruksi yang dapat diubah, dan mesin Turing universal ideal. Jangan menganggap komputer universal merupakan syarat semua komputasi.
10. Universalitas bahasa merujuk kemampuan model ideal yang tidak menetapkan batas memori kecil tetap. Mesin fisik harus mematuhi memori dan waktu nyata; tidak dijanjikan menyelesaikan masalah tak dapat diputuskan.

Target penguasaan: 8/10, tetapi ulangi bagian PCO01.03 jika nomor 6–8 belum dapat dipertanggungjawabkan. Menghafal nama mesin Turing tanpa dapat membedakan proses fisik dari spesifikasi formal belum cukup.

## Referensi yang dipakai langsung

- K1 Alan M. Turing, *On Computable Numbers, with an Application to the Entscheidungsproblem*, Proceedings of the London Mathematical Society, seri 2 vol. 42 (1936–1937), hlm. 230–265. [Teks asli](https://theory.stanford.edu/~trevisan/cs172-07/turing36.pdf), §§1–2 hlm. 231–233; §6 hlm. 241–242 untuk pengantar universalitas (bukan seluruh konstruksi).
- K2 David J. Chalmers, *On Implementing a Computation*, Minds and Machines 4, hlm. 391–402. [Artikel](https://zoo.cs.yale.edu/classes/cs471/13s/13s-papers/chalmers-computation.pdf). §2 hlm. 392–393, pembahasan kecocokan kausal dan alternatif hlm. 398–399, pembedaan komputer hlm. 400.
- K3 Gualtiero Piccinini, *Computers*, Pacific Philosophical Quarterly 89 (2008), hlm. 32–73. [PDF penulis di UMSL](https://profiles.umsl.edu/files/39808593/Computers.pdf). Hlm. 32–40, bagian 1–3.1 awal: kategori perangkat, fungsi, operasi, dan programmabilitas.
- [Register referensi](../../REFERENCES.md) memuat sumber istilah dan status bacaan. Sumber tambahan Sipser dan buku *Physical Computation* masih berstatus rujukan lanjutan; bab ini tidak mengklaim membaca seluruh buku itu.

Lanjut berikutnya: hubungan antara data, kode, informasi, fungsi, dan cara menyusun representasi yang dapat ditafsirkan secara konsisten. Kita akan memperluas format dari pola simbol sederhana ke mesin abstrak, lalu menunjukkan bagaimana perangkat fisik dapat merealisasikannya.
