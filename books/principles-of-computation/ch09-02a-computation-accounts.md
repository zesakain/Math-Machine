# Bab 9.2 A — Bagaimana kita mengetahui bahwa suatu sistem menghitung?

Sebelumnya kita telah belajar cara mencocokkan perubahan fisik dengan aturan abstrak. Kita juga mengenal beberapa medium pembawa keadaan, termasuk medium analog.

Sekarang kita akan menguji dasar pengetahuan di balik klaim tersebut.

Jika dua perangkat menghasilkan jawaban yang sama, apakah mereka harus menghitung dengan cara yang sama? Jika kita dapat menyimulasikan sebuah benda, apakah benda itu sendiri menjalankan simulasi?

Pertanyaan seperti ini muncul dalam ilmu komputer, filsafat ilmu, dan penelitian tentang kognisi. Kita akan memakai argumen Gualtiero Piccinini sebagai bahan belajar. Argumen itu merupakan sebuah pendirian teoretis yang dapat diuji dan dikritik, bukan definisi yang disepakati secara mutlak oleh semua peneliti.

## PCO09.07 — Enam tolok ukur teori komputasi

### Mengapa teori mekanistis memerlukan argumen?

Dalam pengantar K17 hlm. 1–3, Piccinini memulai dari dua tanggapan yang berlawanan terhadap pendekatannya. Sebagian orang menilai bahwa komputer jelas memproses bentuk simbol sehingga penjelasan mekanistis seolah tidak menambahkan apa-apa. Sebagian lain menilai bahwa pengolahan informasi selalu harus melibatkan representasi bermakna, sehingga teori yang tidak memakai makna sebagai dasar dianggap salah.

K17 menanggapi keberatan pertama dengan pertanyaan: apa yang membuat suatu keadaan fisik menjadi pembawa simbol? Kita tidak boleh memakai kata sintaks sebagai jawaban lengkap apabila sintaks fisiknya sendiri belum diterangkan. Ia mengusulkan bahwa identitas pembawa, perbedaan keadaannya dan aturan pengolahan dapat dijelaskan melalui organisasi mekanisme.

Terhadap keberatan kedua, ia membedakan pengolahan suatu pembawa dari atribusi makna eksternal kepadanya. Penjelasan yang tidak melingkar tidak boleh mendefinisikan komputasi melalui sintaks atau makna jika pengertian sintaks atau makna yang digunakan sudah mengandaikan komputasi.

Kita telah mempelajari fungsi dan algoritma pada Bab 1–2 serta model komputasi abstrak pada Bab 7. Kerangka di sini melengkapi pembahasan itu: spesifikasi formal perlu dihubungkan dengan realisasi konkret tanpa menganggap seluruh persoalan filsafat selesai oleh definisi formal.

### Apa yang sedang kita nilai?

Sebuah teori komputasi fisik berusaha menjelaskan kapan proses nyata merupakan proses komputasi dan komputasi apa yang dilakukan.

Pertanyaan tersebut berbeda dari menghitung nilai fungsi yang sudah didefinisikan.

Contohnya, jika kita menetapkan aturan:

```math
f(n)=n+1,
```

kita dapat menghitung $f(12)=13$ dengan mudah.

Tetapi jika seseorang menunjuk sebuah perangkat lalu berkata "perangkat ini menghitung $f$", kita memerlukan bukti tambahan. Kita perlu mengetahui representasi masukannya, cara mengubah representasi, cakupan nilai yang dapat diproses, dan hubungan antara hasil dengan masukan.

Piccinini, dalam Bab 1 buku tahun 2015, mengusulkan enam kriteria untuk menilai teori tentang komputasi konkret.

Istilah *desideratum* berasal dari Latin *desiderare*, menginginkan atau mengharapkan. Bentuk jamaknya *desiderata*. Kita akan menyebutnya tolok ukur yang diharapkan dari sebuah teori.

### Apakah model abstrak harus dianggap objek yang ada tersendiri?

Ada dua cara filosofis untuk memahami model matematika. Platonisme matematis memperlakukan bilangan, fungsi, dan entitas matematis lain sebagai objek abstrak yang tidak mempunyai lokasi fisik. Fiksionalisme matematis mempertanyakan keberadaan objek abstrak tersebut, sambil tetap menggunakan deskripsi matematika.

K17 hlm. 7–10 mengambil posisi netral terhadap persoalan itu untuk tujuan teori komputasi konkret. Kita dapat menanyakan apakah perangkat memenuhi deskripsi matematika tanpa harus menyelesaikan terlebih dahulu perdebatan ontologi matematika.

Dengan kata lain, deskripsi abstrak mengabaikan detail fisik yang tidak diperlukan bagi pertanyaan tertentu. Itu tidak dengan sendirinya menetapkan bahwa objek matematika merupakan benda fisik, atau sebaliknya bahwa dunia fisik merupakan objek abstrak.

### Tolok ukur pertama: objektivitas

Objektif berarti penilaian bersandar pada fakta yang relevan, bukan sekadar pilihan label pengamat.

Bayangkan sistem yang menerima masukan dua angka lalu menghasilkan sebuah angka.

Pengamat A mengklaim perangkat menjumlahkan. Pengamat B mengklaim perangkat mengalikan.

Ambil masukan 2 dan 3:

```math
2+3=5,\qquad 2\cdot3=6.
```

Jika pengkodean masukan dan keluaran sudah disepakati, pengujian yang sesuai dapat membantu membedakan kedua klaim.

Sebuah teori yang membolehkan kita mengubah kode sesuka hati setelah melihat hasil sulit memberikan kriteria objektif. Hasil yang seharusnya salah dapat selalu dibuat terlihat benar melalui penamaan ulang tanpa batas.

Ini bukan berarti satu sistem hanya boleh memiliki satu deskripsi. Yang penting, setiap deskripsi yang diajukan mempunyai alasan independen dan kondisi pengujian yang jelas.

### Tolok ukur kedua: penjelasan

Suatu teori tidak cukup hanya mengategorikan benda sebagai komputer. Ia juga perlu menjelaskan bagaimana kemampuan komputasinya muncul.

Perangkat penjumlahan mungkin menggunakan pengulangan kenaikan satu, atau transformasi digit berdasarkan posisi dan simpanan carry.

Keduanya dapat memberikan jawaban yang sama. Tetapi penjelasan cara kerja berbeda.

Ketika kapasitas sistem sedang diselidiki, kita perlu menjelaskan bagian-bagian yang relevan, operasi yang dilakukan dan bagaimana operasi tersebut terorganisasi.

### Tolok ukur ketiga: kasus positif

Sebuah teori seharusnya dapat mencakup sistem yang memang menjadi contoh mendasar dalam teori komputasi.

Contohnya mesin Turing yang direalisasikan dalam cakupan memori tertentu, automata keadaan hingga, kalkulator, dan komputer digital.

Jika definisi menyatakan bahwa suatu sistem hanya menghitung jika memahami makna simbol seperti manusia, bagaimana kita menerapkan definisi itu pada automata yang hanya mengubah simbol berdasarkan aturan?

Keberatan ini memaksa kita memeriksa apakah definisi terlalu sempit.

### Tolok ukur keempat: kasus negatif

Sebuah teori juga harus dapat membedakan sistem yang tidak melakukan komputasi dalam arti yang sedang dibahas.

Teori yang menyatakan setiap perubahan keadaan adalah komputasi mungkin sulit membedakan sebuah perangkat pemroses simbol dengan proses alam yang hanya mengikuti dinamika fisiknya.

Piccinini memasukkan kebutuhan ini karena teori komputasi semestinya memberi klasifikasi yang berguna bagi ilmu komputer, bukan sekadar nama baru untuk semua kejadian fisik.

### Tolok ukur kelima: kesalahan komputasi

Istilah *miscomputation* tersusun dari *mis-* (salah) dan *computation* (komputasi). Kita memakai istilah kesalahan komputasi.

Andaikan sebuah sistem dimaksudkan untuk menghitung:

```math
f(4)=2\cdot 4=8.
```

Namun hasilnya 9. Kita dapat menyatakan terdapat ketidaksesuaian terhadap spesifikasi tersebut.

Bagaimana jika sistem menghitung melalui tiga langkah, melakukan kesalahan pada langkah pertama, melakukan kesalahan lain pada langkah kedua, lalu keduanya kebetulan saling menutupi?

Hasil akhirnya mungkin benar.

Jika yang kita uji adalah kepatuhan terhadap prosedur yang ditetapkan, bukan hanya nilai akhir, rangkaian langkah itu tetap gagal memenuhi spesifikasi.

Jadi teori perlu memungkinkan pembedaan antara hasil yang benar secara kebetulan, prosedur yang benar, dan penyebab kesalahan.

### Tolok ukur keenam: taksonomi

Kata *taksonomi* berasal dari Yunani *taxis*, pengaturan, dan *nomos*, aturan. Taksonomi adalah cara mengelompokkan sistem berdasarkan sifat yang relevan.

Komputasi satu operasi logis, kalkulator yang mendukung beberapa operasi, perangkat yang dapat diprogram, dan komputer analog tidak selalu memiliki kemampuan yang sama.

Kriteria klasifikasi yang baik harus membantu menjelaskan perbedaan ini.

Perhatikan bahwa klasifikasi tidak otomatis berupa peringkat tertinggi hingga terendah. Perangkat yang terbatas pada operasi tertentu bisa sangat efisien untuk tugasnya.

### Satu contoh untuk enam kriteria

Pertimbangkan sebuah perangkat hipotetis yang menyediakan dua operasi: nolkan nilai dan pertahankan nilai.

| Tolok ukur | Pertanyaan pengujian |
|---|---|
| Objektivitas | Apakah kedua operasi dapat dibedakan melalui masukan dan keluaran yang diketahui? |
| Penjelasan | Bagian mana yang menyebabkan nilai dipertahankan atau dihapus? |
| Kasus positif | Apakah model mengenali perangkat sebagai mekanisme komputasi yang terbatas? |
| Kasus negatif | Apakah teori tetap dapat membedakannya dari benda yang tidak merealisasikan operasi tersebut? |
| Kesalahan komputasi | Apa yang dianggap salah jika perintah nol menghasilkan nilai bukan nol? |
| Taksonomi | Apakah perangkat ini mempunyai kemampuan yang sama dengan komputer umum? |

Tidak ada satu baris yang menggantikan semua baris lain. Sistem dapat mempunyai keluaran benar pada uji tertentu, tetapi kapasitasnya belum dijelaskan atau cakupannya belum diklasifikasikan.

## PCO09.08 — Pemetaan kausal, disposisi dan kontrafaktual

### Mengapa ada beberapa teori pemetaan?

Pemetaan keadaan merupakan gagasan yang sangat berguna. Tetapi bagaimana kita membatasi pemetaan yang boleh digunakan?

Kita tinjau tiga lapisan:

1. Pemetaan sederhana mencocokkan urutan keadaan.
2. Pemetaan kontrafaktual menuntut kesesuaian pada alternatif keadaan atau masukan.
3. Pemetaan kausal atau disposisional berusaha mendasarkan kesesuaian pada sifat mekanisme.

Ketiganya saling berkaitan, tetapi tidak boleh dianggap identik begitu saja.

### Dua tingkat deskripsi

Satu benda dapat dijelaskan melalui beberapa deskripsi.

Misalnya posisi mekanik $p$, suhu $T$, dan waktu $t$ adalah rincian fisik yang mungkin relevan. Keadaan logis $q$ adalah deskripsi yang mengabaikan sebagian rincian itu.

Piccinini menggunakan istilah *microphysical* secara relatif. Deskripsi yang lebih rinci tidak harus sampai pada atom atau partikel elementer. Deskripsi suhu bisa dianggap lebih rinci daripada kode logis yang mengabaikannya.

Kita dapat memakai pemetaan:

```math
\alpha:S\longrightarrow Q,
```

dengan $S$ himpunan keadaan fisik yang dipilih dan $Q$ himpunan keadaan abstrak.

Jika $S$ kontinu sedangkan $Q$ terdiri dari dua simbol, pemetaan itu tidak dapat berupa bijeksi dari seluruh keadaan kontinu ke dua simbol. Bijeksi berarti pemetaan satu-satu yang mengenai seluruh kodomain.

Sebaliknya, kita dapat mengelompokkan keadaan-keadaan dalam kelas.

```math
[s]=\{r\in S:\alpha(r)=\alpha(s)\}.
```

Simbol $[s]$ di sini menyatakan kelas keadaan yang diberi kode sama dengan $s$.

Keadaan-keadaan dalam satu kelas tidak perlu identik secara fisik.

### Pemetaan jejak yang terlalu mudah

Misalkan sebuah penanda secara otomatis bergerak melewati lima posisi berbeda:

```math
p_0,\ p_1,\ p_2,\ p_3,\ p_4.
```

Sesudah semuanya terjadi, seseorang menginginkan jejak abstrak:

```math
A,\ A,\ B,\ B,\ C.
```

Mudah saja mendefinisikan kode $\alpha(p_0)=\alpha(p_1)=A$, $\alpha(p_2)=\alpha(p_3)=B$, dan $\alpha(p_4)=C$.

Tetapi kode yang sama bahkan tidak menentukan satu penerus deterministik bagi keadaan A: pada satu kejadian A diikuti A, pada kejadian lain A diikuti B.

Kita bisa menambahkan waktu, masukan atau keadaan internal agar deskripsi menjadi lebih rinci, tetapi itu merupakan keputusan model tambahan yang harus dibenarkan.

Contoh ini menunjukkan dua risiko berbeda:

- Kita dapat memaksakan label pada jejak.
- Kita dapat menambah rincian agar setiap kejadian berhasil dicocokkan tanpa menjelaskan bagaimana perangkat bekerja.

### Kontrafaktual versus implikasi material

Dalam logika dasar, suatu implikasi material $P\Rightarrow Q$ hanya salah ketika $P$ benar dan $Q$ salah.

Jika sebuah keadaan P tidak pernah terjadi di dalam jejak yang diamati, fakta itu tidak menyingkap apa yang akan terjadi apabila P benar-benar dipersiapkan.

Bandingkan dua klaim:

- Setiap kali saya melihat kondisi A, keadaan berikutnya adalah B.
- Jika kondisi A diberikan dalam batas operasi yang sah, mekanisme akan menghasilkan B.

Klaim kedua mempunyai isi pengujian yang lebih luas daripada laporan tentang jejak aktual.

Pembedaan ini mendasari mengapa teori pemetaan Chalmers menekankan kekuatan hubungan kausal dan alternatif kondisi, bukan hanya pencocokan kejadian yang kebetulan terjadi.

### Dua sistem yang berperilaku sama pada satu kondisi

Pertimbangkan spesifikasi penahanan bit.

```math
\delta(q,u)=
\begin{cases}
q,&u=0,\\
0,&u=1.
\end{cases}
```

Sistem A mengikuti $\delta$. Sistem B selalu menghasilkan nol.

Apabila kita memulai dari keadaan 0, kedua sistem menghasilkan 0 untuk setiap rangkaian masukan.

Tetapi kondisi awal 1 dengan $u=0$ membedakannya.

```math
\delta_A(1,0)=1,\qquad\delta_B(1,0)=0.
```

Dengan demikian, dari keadaan awal 0 saja kita tidak dapat membuktikan bahwa alat memenuhi spesifikasi untuk semua keadaan.

Jika keadaan 1 tidak dapat dipersiapkan dalam sistem nyata, kita harus menyatakan apakah spesifikasi menuntut keadaan tersebut. Menghapus keadaan yang gagal dari domain sesudah pengujian tidak dengan sendirinya membuktikan spesifikasi awal.

### Disposisi dan sebab

Kata *disposisi* berasal dari keluarga kata Latin *disponere*, menata atau menempatkan. Dalam filsafat, disposisi adalah kecenderungan atau kemampuan suatu benda untuk berperilaku dengan cara tertentu dalam kondisi tertentu.

Sebagai contoh, sebuah pegas memiliki disposisi untuk kembali menuju panjang setimbang setelah gaya pengubahnya dilepas, dalam batas model elastis yang sesuai.

Penyebab adalah faktor yang menghasilkan perubahan yang relevan.

Tidak semua korelasi waktu merupakan hubungan sebab-akibat antara dua kejadian di dalam sistem. Dua sinyal mungkin berubah bersamaan karena menerima pengaruh yang sama dari luar.

Menyebut sebab dan menyebut disposisi menawarkan dasar yang lebih kuat daripada sekadar tabel pengamatan. Namun apakah kedua gagasan itu selalu setara merupakan persoalan filsafat yang diperdebatkan.

Piccinini juga menyebut kemungkinan dasar nomologis, dari Yunani *nomos*, hukum: hubungan antarkeadaan dapat dikaitkan dengan hukum alam. Ia membahasnya sebagai varian konseptual, bukan sebagai satu teori tersendiri yang pasti dianut oleh semua peneliti.

### Mengapa pemetaan yang lebih kuat pun masih diperdebatkan?

Andaikan suatu sistem fisik memenuhi dengan andal model abstrak yang terdiri atas satu keadaan. Dengan deskripsi kasar, hampir tidak ada informasi perpindahan yang perlu dibedakan.

Model semacam itu mungkin sah sebagai deskripsi, tetapi tidak menjelaskan kapasitas komputer umum.

Piccinini mengajukan keberatan yang lebih jauh terhadap teori pemetaan: meskipun syarat kausal dan kontrafaktual mengurangi pemetaan semu, masih diperlukan alasan mengapa suatu tingkat deskripsi dan suatu organisasi mekanisme relevan bagi tugas tertentu.

Kita perlu memahami bagaimana sistem dapat gagal menjalankan fungsi, bukan hanya mendeskripsikan setiap hasil aktual sebagai perpindahan dari satu model yang kebetulan cocok.

Pemetaan tetap berguna. Namun dalam pendekatan mekanistis, ia menjadi bagian dari bukti, bukan seluruh bukti.

## PCO09.09 — Makna semantik dan individuasi komputasi

### Apa yang dimaksud dengan semantik?

Kata *semantik* berasal dari Yunani *semantikos*, yang berkaitan dengan tanda atau makna.

Kita akan membedakan arti suatu simbol dari bentuknya dan perannya dalam proses.

Pertimbangkan string 101.

Dalam bilangan biner, nilainya lima. Dalam suatu bahasa instruksi hipotetis, string itu dapat berarti "balik keadaan". Dalam daftar identitas benda, ia dapat hanya menjadi label.

Benda fisik yang merepresentasikan string tersebut tidak perlu berubah ketika pengguna mengganti konteks penafsiran.

### Individuasi

Istilah *individuasi* berhubungan dengan Latin *individuum*, sesuatu yang tidak terbagi sebagai satu kesatuan. Dalam bahasan ini, individuasi menjawab pertanyaan: kondisi apa yang membuat dua hal dihitung sebagai contoh jenis yang sama atau jenis berbeda?

Jika dua program menghitung fungsi numerik yang sama, apakah mereka merupakan komputasi yang sama?

Jawabannya bergantung pada aspek yang hendak diidentifikasi.

Pada tingkat fungsi:

```math
f(3)=9,\qquad f(4)=16.
```

Aturan ini dapat dijalankan dengan perkalian $f(n)=n\cdot n$. Untuk bilangan bulat positif, aturan yang sama dapat dijalankan melalui penjumlahan $n$ sebanyak $n$ kali.

Contohnya:

```math
4\cdot4=4+4+4+4=16.
```

Fungsinya sama pada domain yang disebutkan. Tetapi algoritma yang dipakai berbeda.

Kita belum dapat menyimpulkan bahwa kebutuhan waktu, memori atau struktur komponen perangkat sama.

### Penafsiran eksternal dan internal

Bayangkan dua alat ukur digital identik. Satu dipakai mengukur panjang tali dalam sentimeter; satu lagi menerima data tentang umur dalam tahun.

Keduanya menjalankan operasi aritmetika yang sama pada kode bilangan.

Perbedaan referen pengguna tidak otomatis mengubah cara mekanisme memproses kode.

Sebaliknya, jika dua instruksi berbeda memicu operasi yang berbeda, misalnya penambahan dan pengurangan, makna instruksi dalam hubungan internal mesin relevan bagi operasi.

Kita perlu mempertimbangkan fungsi kausalnya, bukan hanya tanda tertulis.

Dalam perdebatan filsafat, ada orang yang memperlakukan isi semantik sebagai bagian esensial identitas komputasi. Ada pula yang mengatakan komputasi dapat dipahami melalui bentuk dan hubungan fungsionalnya, sedangkan makna eksternal dapat diberikan secara terpisah.

Piccinini memilih pendirian kedua secara mekanistis, tetapi ia tidak mengatakan bahwa semua keadaan komputasi sama sekali tidak bermakna.

### Isi sempit dan isi luas

Sebagian makna dapat dibahas dengan melihat kondisi internal suatu sistem. Sebagian lain bergantung pada bagaimana simbol berhubungan dengan lingkungan.

Dalam contoh filsafat yang disebut Twin Earth, dua sistem yang internalnya sama dapat berada di lingkungan berbeda. Sebuah simbol mungkin menunjuk pada zat yang berbeda di lingkungan masing-masing.

Pertanyaannya: apakah perbedaan referen tersebut membuat proses internalnya menjadi komputasi yang berbeda?

Tidak ada jawaban tunggal yang harus diterima tanpa memeriksa teori. Piccinini membedakan keadaan yang hanya berbeda dalam makna luas dari keadaan yang berperan berbeda dalam mekanisme.

Ia juga membolehkan fungsi yang relevan bergantung pada konteks fisik di luar batas bagian yang sedang dianalisis. Ketergantungan konteks tidak otomatis berarti identitas komputasi harus ditentukan hanya oleh makna.

### Empat penggunaan kata informasi

Bab 3 membedakan beberapa arti "informasi". Ini penting agar kita tidak mencampurnya dalam argumen.

| Arti | Pertanyaan khas |
|---|---|
| Termodinamika | Bagaimana keadaan fisik serta entropinya ditentukan? |
| Komunikasi matematis | Seberapa besar ketidakpastian pilihan pesan? |
| Makna natural | Apa yang ditunjukkan oleh hubungan reliabel antara keadaan dan dunia? |
| Makna konvensional | Apa yang dimaksud suatu tanda dalam bahasa atau perjanjian? |

Contohnya, kode lampu termometer mungkin mengindikasikan suhu. Itu merupakan hubungan antara keadaan alat dan keadaan lingkungan, bukan sekadar makna kata melalui konvensi.

Sebaliknya seorang pengguna dapat menyepakati bahwa kode B3 berarti tempat penyimpanan ketiga pada rak B.

Hubungan termodinamika, komunikasi matematis, dan makna tanda merupakan bidang yang saling bersentuhan, tetapi definisinya tidak saling menggantikan.

Kita akan mempelajari ukuran Shannon dan reset fisik secara khusus pada Bab 10.

## PCO09.10 — Sintaks, fungsi dan keberatan terhadap semantisisme

### Bentuk dapat diproses tanpa mengetahui referennya

Kata *sintaks* berasal dari Yunani *syntaxis*, susunan bersama. Dalam bahasa formal, sintaks menentukan bagaimana simbol dapat disusun.

Misalnya, tentukan alfabet $\{a,b,c\}$ dan sebuah aturan: tukar simbol pertama dan terakhir.

```math
abc\longmapsto cba.
```

Aturan bekerja terhadap posisi dan identitas simbol. Kita dapat melaksanakannya tanpa memberikan makna eksternal bagi string abc.

Dalam mekanisme nyata, kemampuan ini memerlukan pembawa simbol yang dapat dibedakan dan organisasi yang memungkinkan posisi pertama serta terakhir dikenali.

Dengan demikian, sintaks formal dan mekanisme fisik tidak boleh disamakan begitu saja. Hubungan keduanya perlu diterangkan.

### Tiga keluarga teori makna

Piccinini menilai beberapa pendekatan makna ketika dipakai sebagai landasan definisi komputasi.

**Peran fungsional.** Makna suatu keadaan dapat dijelaskan melalui hubungan keadaan itu dengan keadaan lain. Keberatan Piccinini: jika hubungan yang menjelaskan makna sudah merupakan hubungan komputasional, jangan mendefinisikan komputasi melalui makna tanpa dasar independen. Jika tidak, penjelasan berisiko melingkar.

**Penafsiran.** Pengamat menetapkan makna untuk mempermudah prediksi. Jika identitas komputasi hanya mengikuti penafsiran bebas pengamat, teori menghadapi masalah objektivitas.

**Hubungan kausal atau informasional.** Makna dapat bergantung pada hubungan dengan dunia. Namun sebuah perangkat yang mengurutkan string tanpa referen tertentu masih dapat menjalankan proses komputasi.

Keberatan tersebut tidak menyatakan bahwa semua teori makna salah. Ia menyatakan bahwa teori makna belum tentu dapat dijadikan definisi tunggal untuk semua komputasi.

Satu pendekatan tambahan menganggap isi semantik sebagai sifat primitif, yakni tidak perlu terlebih dahulu didefinisikan melalui sifat lain.

K17 mengajukan keberatan epistemologis: meskipun kita berkenan mengakui bahwa sebuah sistem menghasilkan representasi tertentu, penetapan representasi itu sendiri belum menjelaskan bagaimana bagian perangkat membentuk, menyimpan dan mengubah pembawa representasi. Sebuah model yang dapat diperiksa masih memerlukan deskripsi operasi.

Keberatan ini tidak membuktikan bahwa semua sifat semantik pasti dapat direduksi ke sifat fisik tertentu. Ia menjelaskan mengapa penjelasan cara kerja komputasi tidak lengkap apabila hanya menunjuk isi semantik tanpa menunjukkan mekanisme yang relevan.

### Fungsi atas kendaraan dan fungsi atas objek

K17 menggunakan gagasan *vehicle*, pembawa tanda atau keadaan yang diproses.

Pertimbangkan fungsi perkalian dua pada bilangan.

```math
f(n)=2n.
```

Suatu perangkat yang memproses notasi biner dapat menghasilkan:

```math
101_2\longmapsto1010_2.
```

Perangkat lain yang memproses notasi desimal menghasilkan:

```math
5\longmapsto10.
```

Keduanya merealisasikan fungsi numerik yang sama untuk masukan lima.

Namun hubungan antar-string konkret berbeda. Algoritma dan mekanisme yang melakukan transformasinya juga dapat berbeda.

Mengidentifikasi fungsi atas objek matematis tidak otomatis mengidentifikasi semua ciri proses fisik.

### Mengapa penjelasan tidak harus memakai sifat yang sama dengan hal yang dijelaskan?

Dalam penjelasan ilmiah, istilah *explanandum* berasal dari Latin dan menunjuk hal yang perlu dijelaskan. *Explanans* adalah hal yang memberikan penjelasan.

Contohnya, kita ingin menjelaskan mengapa hasil pengukuran alat berubah.

Explanandum adalah pola hasil pengukuran. Explanans mungkin mencakup pergerakan bagian alat atau aturan pemrosesan data.

Kita tidak harus memberi bagian alat sifat yang sama persis dengan hasil keseluruhan yang dijelaskan.

Argumen ini penting dalam penelitian kognisi: Piccinini menolak kesimpulan bahwa apabila aktivitas mental mempunyai isi semantik, seluruh komponen yang menjelaskan aktivitas itu harus didefinisikan dengan isi semantik yang sama.

Ini merupakan keberatan filosofis terhadap suatu inferensi, bukan pembuktian bahwa mekanisme kognitif tertentu telah diketahui secara lengkap.

### Satu perangkat, beberapa tingkat pengelompokan

Perhatikan model mekanisme dengan tiga jenis masukan dan keluaran, yaitu 0, 1, dan 2.

Definisikan:

```math
m(a,b)=\left\lfloor\frac{a+b}{2}\right\rfloor.
```

Simbol $\lfloor x\rfloor$ adalah bilangan bulat terbesar yang tidak melebihi $x$.

Ini contoh orisinal tentang banyaknya cara melihat pembawa keadaan. Kita akan menguji apakah pengelompokan sederhana selalu menghasilkan operasi Boolean yang sah.

Misalnya, kelompokkan 0 dan 1 sebagai nilai logis 0, dan 2 sebagai nilai logis 1.

Tuliskan pemetaan $\alpha(0)=\alpha(1)=0$ serta $\alpha(2)=1$.

Kapan hasil $m(a,b)$ didekode sebagai 1? Hasilnya harus 2. Karena $a,b\le2$, itu terjadi tepat ketika keduanya 2.

Maka:

```math
\alpha(m(a,b))=\alpha(a)\land\alpha(b).
```

Di bawah pengelompokan ini, perangkat menjalankan pola AND.

Sekarang kelompokkan 0 sebagai 0, dan 1 serta 2 sebagai 1. Sebut pemetaan baru $\beta$.

Apakah hasil selalu sesuai OR?

Ambil $a=0,b=1$:

```math
m(0,1)=0.
```

Tetapi $\beta(0)\lor\beta(1)=1$. Jadi pengelompokan kedua tidak merealisasikan OR pada model ini.

Kita tidak boleh menganggap bahwa setiap pengelompokan menurunkan aturan abstrak yang sah. Pengelompokan harus diuji terhadap seluruh kemungkinan masukan.

Dalam contoh berbeda yang dibahas oleh Piccinini, suatu tabel tiga nilai dapat memenuhi pola AND atau OR melalui pengelompokan yang berbeda. Persoalannya adalah bagaimana menjelaskan pengelompokan yang benar-benar relevan dengan tugas mekanisme dalam konteks.

Contoh kita menambahkan batas penting: pilihan pengelompokan harus memiliki kesesuaian terhadap perpindahan, bukan semata pilihan nama.

### Satu tabel yang benar-benar menurunkan dua operasi

Kita sekarang membangun contoh orisinal kedua. Tujuannya adalah memperlihatkan kemungkinan dua pengelompokan yang keduanya sah, bukan sekadar memberi nama berbeda pada data yang sama.

Definisikan fungsi g pada himpunan tiga nilai $\{0,1,2\}$:

```math
g(a,b)=
\begin{cases}
0,&a=b=0,\\
2,&a=b=2,\\
1,&\text{selain itu}.
\end{cases}
```

Tabel lengkapnya:

| a | b | g(a,b) |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 0 | 2 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |
| 1 | 2 | 1 |
| 2 | 0 | 1 |
| 2 | 1 | 1 |
| 2 | 2 | 2 |

Mula-mula pakai pengelompokan tinggi:

```math
\alpha(0)=\alpha(1)=0,\qquad \alpha(2)=1.
```

Keluaran $\alpha(g(a,b))$ bernilai 1 tepat ketika $g(a,b)=2$. Dari definisi, hal itu terjadi tepat ketika $a=b=2$.

Jadi keluaran tersebut 1 jika dan hanya jika $\alpha(a)=\alpha(b)=1$.

```math
\alpha(g(a,b))=\alpha(a)\land\alpha(b).
```

Sekarang pakai pengelompokan rendah:

```math
\beta(0)=0,\qquad\beta(1)=\beta(2)=1.
```

Keluaran $\beta(g(a,b))$ bernilai 0 tepat ketika $g(a,b)=0$. Hal itu terjadi tepat ketika $a=b=0$.

Dengan demikian, keluaran bernilai 0 tepat ketika kedua masukan terkelompok bernilai 0; pada seluruh kasus lain keluarannya 1.

```math
\beta(g(a,b))=\beta(a)\lor\beta(b).
```

Tabel tiga nilai yang sama menurunkan AND dan OR dalam dua pengelompokan berbeda. Kedua identitas terbukti untuk semua sembilan pasangan masukan, bukan hanya satu jejak.

Jika suatu bagian nyata memiliki tabel tersebut, bagaimana menentukan operasi mana yang relevan bagi fungsi sistem keseluruhan? Kita perlu melihat bagian penerimanya. Apakah penerima membedakan nilai 2 dari 0 dan 1, atau justru membedakan nilai 0 dari 1 dan 2?

Inilah inti persoalan yang K17 bahas pada hlm. 40–44 melalui contoh perangkat tiga nilai dan tugas maksimalnya. Fungsi g di atas adalah konstruksi pedagogis baru, berbeda dari tabel sumber.

### Makna internal instruksi dan makna eksternal

Misalkan kode instruksi terdiri dari dua bagian. Simbol pertama memilih operasi, simbol kedua memilih tempat data.

Struktur kode tersebut dapat mempunyai konsekuensi kausal: jika simbol operasi berubah, mekanisme memilih operasi yang berbeda.

Pengguna dapat menjelaskan simbol operasi dengan istilah "tambah" dan "kurang". Makna internal ini bergantung pada fungsi mekanisme terhadap data.

Tetapi pengguna juga dapat membaca struktur data sebagai harga, jarak, atau jumlah benda. Itu adalah penafsiran eksternal yang dapat berbeda tanpa otomatis mengubah struktur operasi.

K17 menekankan bahwa suatu penjelasan mekanistis dapat menerangkan mengapa pembawa simbol disusun dan diproses dengan cara tertentu. Dengan penjelasan itu, kita dapat memahami sintaks fisik serta makna internal pilihan instruksi tanpa harus memulai dari teori semantik eksternal.

## PCO09.11 — Ragam pankomputasionalisme dan klaim ontologis

### Apa maksud "semua melakukan komputasi"?

Pankomputasionalisme berasal dari awalan Yunani *pan-*, semua, ditambah komputasi.

Namun kalimat "semua menghitung" dapat mempunyai beberapa makna yang sangat berbeda.

K17 membedakan pandangan yang tidak terbatas, yang terbatas, dan pandangan bahwa realitas pada tingkat paling dasar bersifat komputasional.

Kita perlu mendefinisikan klaim sebelum berusaha menguji atau menolaknya.

### Tesis tidak terbatas

Versi tidak terbatas mengatakan, dalam bentuk kuatnya, bahwa setiap sistem fisik merealisasikan setiap komputasi.

Sebagai latihan logika, anggap $S$ menyatakan himpunan sistem fisik dan $C$ himpunan komputasi dalam model tertentu. Relasi $R(s,c)$ berarti sistem $s$ merealisasikan komputasi $c$ menurut suatu kriteria.

Versi kuat tesis ini berbentuk:

```math
\forall s\in S,\ \forall c\in C,\quad R(s,c).
```

Jika tesis ini benar, bagaimana kita membedakan perangkat yang melaksanakan perkalian dari perangkat yang melaksanakan pembalikan bit?

Piccinini melihat masalah serius dalam tesis kuat semacam itu. Bila setiap perangkat dianggap melaksanakan setiap komputasi melalui pelabelan bebas, klasifikasi komputasional menjadi kurang informatif.

Menolak tesis ini tidak menuntut kita memastikan terlebih dahulu komputasi apa yang mungkin dilakukan setiap benda di alam semesta.

Untuk menyangkal suatu proposisi universal yang telah dirumuskan jelas, cukup menemukan sebuah kasus yang bertentangan dengannya dalam kriteria yang sama.

### Tesis terbatas

Versi terbatas dapat mengatakan bahwa setiap sistem fisik melakukan setidaknya satu komputasi.

```math
\forall s\in S,\ \exists c\in C,\quad R(s,c).
```

Susunan kuantor berubah. "Untuk semua komputasi" diganti dengan "ada suatu komputasi".

Jika setiap benda diberi model yang hanya mempunyai satu keadaan, klaim ini mungkin jauh lebih mudah dipenuhi daripada tesis tak terbatas.

Namun dari fakta bahwa sebuah deskripsi sederhana dapat diberikan, kita tidak memperoleh kemampuan benda itu menjalankan algoritma tertentu.

Secara logika, bila $C$ tidak kosong, tesis tidak terbatas mengakibatkan tesis terbatas. Tetapi arah sebaliknya tidak berlaku.

Misalkan ada dua perangkat $A,B$ dan dua komputasi $P,Q$. Tetapkan relasi hanya $R(A,P)$ dan $R(B,Q)$.

Masing-masing perangkat melakukan setidaknya satu komputasi, tetapi A tidak melakukan Q dan B tidak melakukan P.

Inilah contoh lawan yang cukup untuk memisahkan kedua bentuk logis.

### Tesis ontologis

Ontologi berasal dari Yunani *on* atau *ontos* (yang ada) dan *logos* (kajian). Ontologi membahas apa yang ada dan sifat dasar keberadaannya.

Dalam gagasan pankomputasionalisme ontologis, komputasi dikatakan berhubungan dengan struktur paling dasar dunia.

K17 memisahkan dua jenis klaim yang dapat diajukan.

**Klaim empiris:** hukum dasar fisika dapat dinyatakan secara tepat menggunakan suatu model komputasional tertentu.

**Klaim metafisis:** realitas fisik pada dasarnya identik dengan atau dapat direduksi menjadi struktur komputasional.

Kedua klaim tidak identik.

Kita dapat menerima bahwa suatu model dengan aturan matematika sangat berhasil memprediksi fenomena fisik, tanpa sekaligus menyatakan bahwa fenomena tersebut hanyalah objek matematis abstrak.

Kita juga harus membedakan model klasik diskret dengan formulasi yang menggunakan keadaan kuantum. Keduanya tidak secara otomatis memberikan tesis fisik yang sama.

Bab ini tidak menurunkan mekanika kuantum, tidak membuktikan alam semesta diskret, dan tidak menyelesaikan perdebatan metafisika matematika.

### Model yang tepat tidak otomatis merupakan identitas ontologis

Misalkan sebuah peta kota memberikan informasi sangat tepat mengenai posisi semua jalan dalam suatu kawasan.

Dari ketepatan peta tersebut, kita tidak menyimpulkan bahwa kota adalah kertas peta.

Demikian pula, bila deskripsi komputasi berhasil menggambarkan perubahan suatu sistem, itu belum membuktikan bahwa sistem tersebut identik dengan deskripsi atau mesin yang menjalankan deskripsi.

Analogi ini tidak membuktikan bahwa semua bentuk pankomputasionalisme salah. Ia menunjukkan adanya satu langkah penalaran tambahan yang harus dibenarkan.

### Batas kesimpulan

Pertanyaan yang berguna bagi rekayasa adalah:

- Komputasi apa yang didefinisikan?
- Mekanisme mana yang diusulkan sebagai pelaksana?
- Seberapa tepat kecocokan model dengan keadaan nyata?
- Bukti apa yang membedakan komputasi sungguhan dari deskripsi yang kita berikan?

K17 berpendapat bahwa bentuk-bentuk pankomputasionalisme yang luas menghadapi masalah dalam menjelaskan kekhususan komputer dan ilmu komputer. Kita akan memakai pembedaan itu sebagai panduan kehati-hatian.

Namun kita tidak akan menyatakan persoalan tersebut sudah selesai oleh satu tabel atau satu eksperimen.

## PCO09.12 — Model matematika, simulasi dan penjelasan mekanistik

### Sistem yang direpresentasikan dan simulator

Istilah simulasi berhubungan dengan Latin *simulare*, menyerupai atau meniru.

Misalkan kita ingin meneliti pendinginan sebuah benda. Kita dapat membuat model matematika yang menggambarkan perubahan suhunya.

Definisikan perbedaan suhu benda terhadap lingkungan sebagai $z(t)$ dan anggap model ideal:

```math
z'(t)=-kz(t),\qquad z(0)=z_0,\qquad k>0.
```

Solusinya:

```math
z(t)=z_0e^{-kt}.
```

Model ini dapat dimasukkan ke dalam perangkat komputasi untuk memperoleh prediksi nilai suhu pada waktu tertentu.

Tetapi benda yang sedang mendingin tidak dengan demikian harus menjalankan algoritma digital yang dipakai perangkat komputasi.

Perangkat pemodel dan sistem yang dimodelkan berbeda.

### Data awal, aturan dinamika dan keluaran

Model prediksi memerlukan lebih dari daftar nilai yang sudah diukur. Setidaknya kita perlu mengetahui kondisi awal dan hukum perubahan yang diasumsikan.

Contoh: $z_0=10$ dan $k=1$ per satuan waktu.

```math
z(1)=10e^{-1}\approx3.6788.
```

Kita dapat membandingkan prediksi itu dengan pengukuran.

Misalkan pengukuran menghasilkan 3.8. Selisih absolutnya:

```math
\lvert3.8-3.6788\rvert\approx0.1212.
```

Selisih tersebut tidak secara mandiri membuktikan kelalaian mekanisme atau model. Kita perlu mengetahui ketelitian pengukuran, validitas asumsi model dan galat metode komputasi.

### Pemutaran data bukan prediksi dinamika

Bayangkan kita merekam temperatur setiap menit. Setelah itu, komputer memutar kembali daftar nilai tersebut.

Pemutaran dapat mereproduksi nilai yang sudah diketahui tanpa memakai model dinamika.

Namun jika kondisi awal berubah, daftar yang sama tidak menjelaskan temperatur baru. Bahkan jika pemutaran awal sangat akurat, kemampuan prediksinya belum diuji.

Perbedaan ini seperti membandingkan rekaman perpindahan keadaan dengan realisasi kausal yang mendukung alternatif masukan.

### Model diskret dan pemilihan tingkat deskripsi

Tidak semua sistem dijelaskan langsung memakai persamaan kontinu. Kita dapat membuat model diskret berdasarkan kelas-kelas keadaan.

Contoh: benda dingin, sedang, atau panas. Kita dapat memberi kode 0, 1, dan 2.

Sekarang pilih dua batas temperatur berbeda dalam dua model.

Suatu temperatur yang dianggap sedang dalam model pertama dapat dianggap panas dalam model kedua.

Model diskret berbeda bisa berguna untuk tujuan yang berbeda. Namun keberhasilan model tersebut tidak membuktikan bahwa temperatur alamiah hanya mempunyai tiga kemungkinan keadaan.

Dalam pemodelan seluler, wilayah ruang juga dapat dibagi menjadi bagian-bagian kecil. Pilihan ukuran sel, aturan perubahan dan jangka waktu langkah memengaruhi ketelitian hasil.

K17 menekankan bahwa pilihan ini tidak otomatis mengungkap struktur ontologis paling dasar dari sistem yang dimodelkan.

### Bedakan galat model dan galat komputasi

Anggap model matematis menghasilkan nilai $m=4.0$. Perangkat menghitung pendekatan $\widehat m=3.98$. Pengukuran fisik menghasilkan $r=3.80$.

Galat terhadap model:

```math
\lvert\widehat m-m\rvert=0.02.
```

Selisih model dan pengukuran:

```math
\lvert m-r\rvert=0.20.
```

Selisih komputasi dan pengukuran:

```math
\lvert\widehat m-r\rvert=0.18.
```

Pertidaksamaan segitiga memberi batas umum:

```math
\lvert\widehat m-r\rvert
\le\lvert\widehat m-m\rvert+\lvert m-r\rvert.
```

Jadi meningkatkan ketepatan komputasi dari 0.02 menjadi 0.0001 tidak selalu memperbaiki prediksi fenomena dengan besar yang sama. Masih ada perbedaan antara model dan pengukuran.

Jika pengukuran sendiri memiliki galat, perbedaan $m-r$ juga belum tentu merupakan galat terhadap nilai fisik sebenarnya.

### Analisis fungsi sebagai sketsa mekanisme

Misalkan kita ingin menjelaskan kemampuan suatu alat memindahkan air dari satu wadah ke wadah lain.

Kita dapat memecah tugas:

1. Mengambil air dari wadah awal.
2. Memindahkan air melalui suatu bagian.
3. Mengeluarkan air ke wadah akhir.

Ini adalah contoh analisis fungsi. Kita telah menyebut peran bagian-bagian, tetapi kita belum menentukan komponen fisik yang melaksanakan setiap peran.

Dalam K17, analisis semacam ini dipandang sebagai sketsa penjelasan mekanistis. Sketsa dapat bermanfaat sebelum rincian komponen diketahui.

Tetapi sekadar menyebut peran bagian tidak otomatis menunjukkan bahwa peran tersebut merupakan komputasi. Pemindahan air bisa merupakan fungsi mekanik tanpa pemrosesan pembawa keadaan yang diperlukan bagi tugas komputasi.

### Apakah penjelasan tingkat tinggi terlepas dari struktur?

Kita tidak perlu menjelaskan semua molekul untuk memahami sebuah tabel transisi bit. Deskripsi tingkat tinggi mengabaikan sebagian detail agar struktur penting terlihat jelas.

Namun deskripsi tingkat tinggi masih harus sesuai dengan mekanisme yang diklaim menjalankannya.

Jika sketsa tugas menyatakan dua operasi dapat berlangsung secara bersamaan, tetapi perangkat hanya dapat melakukan salah satu operasi pada suatu waktu, terdapat kendala implementasi yang relevan.

Sebaliknya, mengetahui susunan setiap bagian fisik tanpa memahami peran keseluruhannya juga belum menjelaskan kemampuan perangkat.

Menurut Piccinini, analisis fungsi dan penjelasan mekanistis dapat saling melengkapi dan saling membatasi. Mengakui banyak kemungkinan realisasi tidak berarti fungsi sepenuhnya bebas dari batas struktur.

Kita akan memperdalam analisis tugas, keadaan internal, dan kotak hitam pada bagian berikutnya.

### Cara menyusun klaim yang dapat diuji

Saat membuat simulasi atau menyelidiki sebuah perangkat, susun langkah berikut.

1. Nyatakan fenomena yang hendak dijelaskan.
2. Pisahkan model matematis, alat yang menjalankan model, dan sistem yang dimodelkan.
3. Jelaskan kondisi awal, aturan, variabel dan batas penggunaannya.
4. Bandingkan hasil terhadap pengukuran yang relevan.
5. Jika mengklaim bahwa sistem nyata itu sendiri melakukan komputasi, tunjukkan bukti mekanisme serta fungsi yang mendukung klaim itu.

Kita kini dapat melihat mengapa ilmu komputasi memerlukan ketelitian epistemologis: kita bukan sekadar mencari model yang menghasilkan angka, melainkan membedakan apa yang dapat kita ketahui dari model tersebut.

## Latihan bertahap

### A. Tolok ukur teori

1. Sebutkan keenam tolok ukur yang diajukan Piccinini.
2. Pengamat menyusun kode baru setelah setiap hasil salah terlihat. Tolok ukur apa yang terancam?
3. Dua perangkat memberi hasil sama tetapi mekanisme berbeda. Tolok ukur mana menuntut penjelasan cara kerja?
4. Definisi komputasi menuntut kemampuan memahami bahasa manusia. Mengapa automata hingga menjadi contoh lawan yang perlu dipertimbangkan?
5. Definisi lain mengatakan setiap perubahan fisik adalah komputasi. Tolok ukur mana perlu diuji secara khusus?
6. Jika hasil akhir benar tetapi langkah wajib salah, apakah kepatuhan prosedur sudah terbukti?
7. Mengapa klasifikasi kalkulator dan komputer yang dapat diprogram merupakan persoalan taksonomi?
8. Beri satu uji untuk membedakan penjumlahan dan perkalian dengan dua masukan bilangan bulat positif selain 2 dan 3.

### B. Pemetaan dan sebab

9. Apakah pemetaan dari semua bilangan real ke dua nilai dapat bijektif?
10. Pemetaan $\alpha(p)=0$ untuk $p\in[0,2]$ dan $\alpha(p)=1$ untuk $p\in[5,7]$. Berikan dua keadaan fisik berbeda yang setara secara abstrak.
11. Dengan pemetaan soal 10, apakah $p=3$ mempunyai kode?
12. Sebuah jejak abstrak adalah $A,B,A,C$. Apakah penerus A ditentukan oleh A saja?
13. Jelaskan satu cara menambah deskripsi agar jejak soal 12 mungkin sesuai aturan yang deterministik.
14. Mengapa menambah keadaan waktu untuk label foto belum membuktikan organisasi mekanisme yang diklaim?
15. Pada aturan penahanan bit $\delta(q,0)=q,\delta(q,1)=0$, hitung $\delta(1,1)$.
16. Hitung $\delta(1,0)$.
17. Dari keadaan awal 0, apakah ada rangkaian masukan yang memberi hasil 1 menurut aturan tersebut?
18. Sebutkan kondisi yang membedakan aturan tersebut dari sistem konstan 0.
19. Beri contoh dua peristiwa yang berkorelasi karena sebab bersama, bukan saling menyebabkan.
20. Apa perbedaan klaim disposisional dengan laporan tentang jejak aktual?

### C. Makna, individuasi dan sintaks

21. Berapa nilai $110_2$ sebagai bilangan desimal?
22. Apakah string 110 pasti selalu berarti bilangan pada setiap mekanisme?
23. Hitung $5^2$ melalui perkalian dan penjumlahan berulang.
24. Apakah kesamaan hasil soal 23 membuktikan cara pelaksanaannya sama?
25. Jelaskan apa yang disebut individuasi pada tingkat fungsi dan pada tingkat algoritma.
26. Apakah perbedaan referen lingkungan otomatis mengubah seluruh operasi kausal internal?
27. Sebutkan empat penggunaan kata informasi dalam bahasan K17.
28. Jika seseorang menggunakan kode digital untuk menunjukkan suhu, apakah hal ini dengan sendirinya merupakan ukuran Shannon?
29. Terapkan aturan penukaran simbol pertama dan terakhir pada string bac.
30. Jika kita memproses string yang tidak mempunyai referen eksternal, apakah dapat terjadi komputasi?
31. Jelaskan risiko sirkular jika makna didefinisikan melalui komputasi lalu komputasi didefinisikan melalui makna.
32. Jelaskan perbedaan explanans dan explanandum pada satu contoh yang tidak melibatkan manusia atau hewan.
33. Untuk $m(a,b)=\lfloor(a+b)/2\rfloor$ dengan $a,b\in\{0,1,2\}$, hitung $m(2,1)$.
34. Hitung $m(1,1)$.
35. Dengan pengelompokan $\alpha(0)=\alpha(1)=0,\alpha(2)=1$, hitung $\alpha(m(2,2))$.
36. Apakah pengelompokan soal 35 menghasilkan OR? Berikan kasus lawan.
37. Berikan satu alasan mengapa pembawa simbol dapat mempunyai makna internal dan eksternal yang berlainan.

### D. Kuantor dan pankomputasionalisme

38. Tuliskan bentuk kuantor "setiap sistem melakukan setiap komputasi".
39. Tuliskan bentuk kuantor "setiap sistem melakukan setidaknya satu komputasi".
40. Apakah versi kuat mengakibatkan versi terbatas jika himpunan komputasi tidak kosong?
41. Apakah versi terbatas mengakibatkan versi kuat? Berikan relasi kecil sebagai contoh lawan.
42. Jelaskan perbedaan klaim empiris model fundamental dengan klaim metafisis bahwa dunia identik dengan komputasi.
43. Apakah keberhasilan prediksi model diskret cukup membuktikan dunia fundamental diskret?

### E. Model dan simulasi

44. Untuk $z(t)=8e^{-t}$, hitung $z(0)$.
45. Hitung $z(1)$ secara pendekatan hingga empat desimal.
46. Jika hasil ukur pada soal 45 adalah 3.00, hitung selisih absolut terhadap prediksi.
47. Nilai model adalah 7.2, hasil komputasi 7.1, hasil ukur 6.8. Hitung ketiga selisih absolutnya.
48. Apakah $0.1+0.4$ merupakan batas yang benar bagi selisih hasil komputasi terhadap pengukuran dalam soal 47?
49. Mengapa pemutaran daftar pengukuran historis tidak otomatis menjadi model prediksi kondisi awal berbeda?
50. Beri contoh analisis fungsi yang bermanfaat tetapi tidak dengan sendirinya menunjukkan adanya komputasi pada sistem yang dianalisis.

## Pembahasan latihan

1. Objektivitas, penjelasan, klasifikasi kasus positif, klasifikasi kasus negatif, kesalahan komputasi, dan taksonomi.
2. Objektivitas, sebab deskripsi berubah bebas setelah hasil diketahui.
3. Penjelasan. Kesamaan keluaran tidak dengan sendirinya menjelaskan mekanisme.
4. Automata hingga dapat merealisasikan transformasi simbol dengan aturan tanpa memerlukan kemampuan mengetahui makna bahasa manusia. Definisi tadi berisiko terlalu sempit.
5. Klasifikasi kasus negatif, karena teori sulit membedakan komputasi dari perubahan fisik biasa.
6. Tidak. Ketepatan hasil dan ketepatan prosedur merupakan dua kriteria yang mungkin berlainan.
7. Keduanya dapat mempunyai kelas kemampuan, organisasi operasi, dan cara pengendalian berbeda. Taksonomi membandingkan perbedaan itu.
8. Masukan 3 dan 4. Jumlah 7, hasil kali 12. Jika kode dan domain jelas, hasil dapat membedakan klaim.
9. Tidak. Satu himpunan tak terhingga tak terhitung, sedangkan yang lain hanya berisi dua nilai.
10. Misalnya $p=0.5$ dan $p=1.5$. Keduanya mempunyai kode 0.
11. Tidak. Ia tidak berada dalam kedua wilayah yang ditentukan.
12. Tidak. A diikuti B pada satu kejadian dan C pada kejadian lain.
13. Tambahkan keadaan yang menyimpan fase, misalnya dua macam A yang berbeda berdasarkan posisi dalam proses. Jika fase nyata memengaruhi perpindahan, aturan atas keadaan gabungan dapat deterministik.
14. Label tambahan dapat dibuat sesuai jejak setelah kejadian. Kita masih perlu bukti hubungan kausal dan kondisi alternatif pada sistem fisik.
15. 0.
16. 1.
17. Tidak. Dari q=0 hasil setiap masukan tetap 0. Induksi menjamin setiap rangkaian berhingga berakhir 0.
18. Persiapkan $q=1$ dan masukan 0. Aturan menahan nilai 1, sedangkan sistem konstan menghasilkan 0.
19. Dua lampu indikator menyala bersamaan karena menerima sinyal pengendali yang sama. Lampu pertama tidak harus menyebabkan lampu kedua menyala.
20. Disposisi menyatakan kecenderungan perilaku ketika kondisi tertentu diberikan; jejak aktual hanya melaporkan apa yang telah terjadi.
21. $1\cdot4+1\cdot2+0=6$.
22. Tidak. Ia dapat menjadi kode instruksi, identitas, atau bentuk lain bergantung sistem.
23. $5\cdot5=5+5+5+5+5=25$.
24. Tidak. Operasi dan organisasi proses berbeda.
25. Individuasi fungsi melihat relasi masukan dan keluaran yang ditentukan. Individuasi algoritma juga memperhatikan langkah yang digunakan untuk menghasilkan keluaran.
26. Tidak otomatis. Jika mekanisme internal tetap dan tidak dipengaruhi perbedaan tersebut, perbedaan referen tidak dengan sendirinya menentukan perubahan operasi.
27. Informasi termodinamik, komunikasi matematis, makna natural, dan makna konvensional.
28. Tidak. Kode yang menunjukkan suhu berkaitan dengan referen. Ukuran Shannon memerlukan distribusi kemungkinan atau model komunikasi yang relevan.
29. cab.
30. Ya, misalnya pemindahan atau pengurutan string berdasarkan simbol dan posisi.
31. Komputasi akan dijelaskan dengan sesuatu yang definisinya sendiri bergantung pada komputasi. Diperlukan dasar lain atau pemisahan tahap definisi.
32. Perubahan hasil suatu alat merupakan hal yang hendak dijelaskan, yaitu explanandum. Mekanisme pembacaan atau interaksi komponen yang menjelaskan hasil merupakan explanans.
33. $\lfloor3/2\rfloor=1$.
34. $\lfloor2/2\rfloor=1$.
35. Hasil $m(2,2)=2$ dan kode hasilnya 1.
36. Tidak. Misalnya $(a,b)=(2,0)$ menghasilkan $m=1$ berkode 0, sedangkan $1\lor0=1$.
37. Kode internal dapat memilih operasi tertentu pada perangkat, sementara makna eksternal bergantung pada apa yang dianggap pengguna sebagai data atau referen.
38. $\forall s\in S,\forall c\in C,\ R(s,c)$.
39. $\forall s\in S,\exists c\in C,\ R(s,c)$.
40. Ya, sebab untuk setiap s dapat dipilih sembarang c dari himpunan C yang tidak kosong.
41. Tidak. Jika hanya $R(A,P)$ dan $R(B,Q)$ berlaku, setiap perangkat memenuhi satu komputasi tetapi A tidak memenuhi Q.
42. Klaim empiris menyatakan fenomena dapat dideskripsikan oleh model yang diuji; klaim metafisis menyatakan sifat dasar realitas itu sendiri. Yang terakhir memerlukan argumen tambahan.
43. Tidak. Ketepatan prediksi saja tidak menetapkan identitas model dengan realitas fundamental.
44. 8.
45. $8e^{-1}\approx2.9430$.
46. Sekitar $3.00-2.9430=0.0570$.
47. Hasil komputasi terhadap model 0.1, model terhadap hasil ukur 0.4, komputasi terhadap hasil ukur 0.3.
48. Ya. Pertidaksamaan segitiga memberi batas 0.5; 0.3 memang tidak melampauinya.
49. Daftar nilai hanya memberikan keadaan yang pernah diukur; tidak menjelaskan perubahan saat kondisi awal baru diberikan.
50. Analisis pompa air dapat menyebut bagian pengambil, penggerak dan saluran keluar. Analisis fungsi mekanis itu belum menetapkan manipulasi pembawa keadaan menurut suatu aturan komputasi.

## Evaluasi mandiri

Setiap soal bernilai 4 poin bila jawaban dan alasan lengkap. Target minimal 32/40. Khusus soal 1, 3, 7, 8, dan 10, tuliskan alasan; jawaban singkat tanpa dasar belum cukup.

1. Sebuah teori menyatakan setiap sistem yang dapat diberi nama keadaan sebagai simbol merupakan komputer. Nilai teori tersebut menggunakan tiga dari enam tolok ukur dan jelaskan keberatan masing-masing.
2. Pemetaan membagi posisi $[0,2]$ menjadi kode A, $[3,5]$ menjadi kode B, dan tidak mendefinisikan kode di tempat lain. Identifikasi kelas posisi 1 dan 4. Jelaskan apakah pemetaan merupakan bijeksi dari seluruh posisi sah ke dua simbol.
3. Dua sistem mempunyai aturan $F_A(q,u)=q\oplus u$ dan $F_B(q,u)=\neg q$. Keduanya pernah diuji hanya pada $u=1$. Berikan bukti bahwa pengujian itu tidak membedakan keduanya, lalu beri alternatif uji.
4. Berikan dua algoritma untuk menghitung $n^2$ pada bilangan bulat positif. Jelaskan apa yang sama dan berbeda dari kedua algoritma.
5. Seseorang menafsirkan string 110 sebagai enam, lalu sebagai label lemari. Apakah perubahan arti tersebut harus mengubah transformasi fisik suatu mesin yang membalik urutan simbol? Demonstrasikan hasil transformasinya.
6. Pada model $m(a,b)=\lfloor(a+b)/2\rfloor$, buktikan pengelompokan $\alpha(0)=\alpha(1)=0,\alpha(2)=1$ menghasilkan AND pada kedua input terkelompok. Beri satu contoh mengapa pengelompokan itu bukan OR.
7. Nyatakan dua tesis pankomputasionalisme dalam kuantor, dan buktikan versi terbatas tidak mengakibatkan versi kuat.
8. Jelaskan beda klaim model komputasional fundamental dan klaim identitas metafisis. Beri alasan keberhasilan model sederhana tidak secara logis mengimplikasikan tesis metafisis.
9. Suhu model $z(t)=12e^{-0.5t}$ pada $t=2$ dihitung oleh program sebagai 4.40 dan diukur sebagai 4.55. Hitung pendekatan eksak model, tiga selisih absolut, serta satu batas gabungan.
10. Seorang peneliti membuat simulasi sebuah bak air berdasarkan persamaan tinggi air dan kapasitas aliran. Jelaskan perbedaan pemrosesan yang dilakukan simulasi, dinamika fisik air, dan kemungkinan penjelasan mekanistis bagi sistem tersebut.

## Pembahasan evaluasi

**1.** Pertama, objektivitas terancam. Pengamat bebas memberi label pada perubahan setelah melihat hasil; kecocokan label belum menjamin prediksi alternatif.

Kedua, teori terlalu luas menurut kriteria kasus negatif. Setiap benda dengan suatu urutan keadaan mungkin diberi kode, sehingga sulit membedakan perangkat pemroses simbol dari benda yang hanya berubah secara fisik.

Ketiga, teori belum menjelaskan kesalahan komputasi. Apabila setiap hasil aktual dapat dinamai ulang sebagai hasil yang benar, kita kehilangan kriteria untuk membedakan fungsi yang berhasil dan gagal.

**2.** Posisi 1 berada dalam kelas A; posisi 4 dalam kelas B. Pemetaan tidak bijektif. Salah satu kelas terdiri dari banyak posisi, misalnya 0, 1 dan 2 semuanya mempunyai kode A. Selain itu, keadaan di antara 2 dan 3 tidak diberi kode; domain sah perlu dibatasi.

**3.** Pada masukan 1:

```math
F_A(q,1)=q\oplus1=\neg q=F_B(q,1).
```

Jadi untuk setiap rangkaian yang seluruh masukannya 1, dengan keadaan awal yang sama, jejak kedua sistem sama.

Pada masukan 0, pilih keadaan awal 1.

```math
F_A(1,0)=1,\qquad F_B(1,0)=0.
```

Jejak berbeda. Uji alternatif mengungkap bahwa B membalik keadaan tanpa memperhatikan masukan.

**4.** Algoritma pertama memakai operasi perkalian $n\cdot n$. Algoritma kedua menghasilkan jumlah n sebanyak n kali. Untuk setiap bilangan bulat positif, hasil keduanya adalah $n^2$. Rangkaian operasi berbeda, begitu pula mekanisme yang bisa digunakan. Kesamaan fungsi tidak menyatakan kesamaan prosedur.

**5.** Tidak. Transformasi balik urutan simbol mengubah 110 menjadi 011 pada kedua interpretasi, dengan asumsi mesin yang sama dan kode internal yang sama. Arti eksternal enam atau label lemari tidak dengan sendirinya mengubah operasi mekanisme.

**6.** Nilai $\alpha(m(a,b))$ adalah 1 tepat ketika $m(a,b)=2$.

```math
m(a,b)=2
\quad\Longleftrightarrow\quad
a+b=4
\quad\Longleftrightarrow\quad
a=b=2.
```

Ekuivalensi pertama menggunakan batas $0\le a,b\le2$. Karena $\alpha(a)=1$ tepat ketika $a=2$, hasil terkelompok adalah AND.

Untuk OR, gunakan $(a,b)=(0,2)$. Masukan terkelompok $(0,1)$ mempunyai OR 1, tetapi $m(0,2)=1$ yang berkode 0. Jadi tidak merealisasikan OR.

**7.** Tesis kuat adalah $\forall s\forall c\,R(s,c)$, tesis terbatas adalah $\forall s\exists c\,R(s,c)$. Ambil $S=\{A,B\}$, $C=\{P,Q\}$, dengan relasi hanya:

```math
R=\{(A,P),(B,Q)\}.
```

Tesis terbatas benar untuk masing-masing sistem. Tesis kuat salah karena $(A,Q)$ bukan anggota R. Jadi implikasi dari terbatas ke kuat tidak sah.

**8.** Klaim empiris menyatakan model yang dirumuskan dapat mendeskripsikan atau memprediksi fenomena secara tepat. Klaim metafisis berbicara tentang apa yang merupakan sifat dasar realitas itu sendiri. Bukti prediksi dapat mendukung model tanpa membuktikan identitas model dan realitas. Kesimpulan metafisis memerlukan argumen tambahan.

**9.** Nilai eksak model:

```math
m=12e^{-1}\approx4.41455.
```

Dengan $\widehat m=4.40$, $r=4.55$:

```math
\begin{aligned}
\lvert\widehat m-m\rvert&\approx0.01455,\\
\lvert m-r\rvert&\approx0.13545,\\
\lvert\widehat m-r\rvert&=0.15.
\end{aligned}
```

Batas gabungan:

```math
\lvert\widehat m-r\rvert
\le\lvert\widehat m-m\rvert+\lvert m-r\rvert
\approx0.15.
```

Dalam contoh ini, nilai model berada di antara hasil program dan pengukuran sehingga batas segitiga tersebut tercapai (dengan nilai eksak, bukan hanya pembulatan).

**10.** Simulasi memproses variabel atau kode yang merepresentasikan tinggi air, kondisi awal, dan parameter dinamika. Air nyata berubah mengikuti interaksi fisiknya, bukan karena harus menjalankan perintah pada program simulasi. Penjelasan mekanistis dapat mencakup bagian sistem seperti wadah dan saluran, serta bagaimana fungsi dan interaksi fisiknya menghasilkan perubahan tinggi. Keberhasilan simulasi tidak otomatis membuat bak air menjadi perangkat komputasi menurut definisi komputasi yang relevan.

## Rujukan dan batas cakupan

- K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, ISBN 978-0-19-965885-5, [halaman penerbit](https://academic.oup.com/book/27745). Sumber utama adalah PDF yang diberikan pengguna. Bab 1, hlm. 4–15 (abstraksi dan enam desiderata); Bab 2, hlm. 16–25 (pemetaan dan batasnya); Bab 3, hlm. 26–50 (semantik, individuasi, sintaks); Bab 4, hlm. 51–73 (pancomputationalism, pemodelan versus penjelasan); Bab 5, hlm. 74–84 (pengantar hubungan analisis fungsi dan penjelasan mekanistis). Bagian lanjutan Bab 5 mengenai analisis tugas, keadaan internal, dan kotak hitam akan dikaji terpisah.
- K2 David J. Chalmers, *On Implementing a Computation*, Minds and Machines 4, hlm. 391–402, DOI [10.1007/BF00974166](https://doi.org/10.1007/BF00974166). Dipakai sebagai pembanding pendekatan struktur kausal pada pembahasan pemetaan dan tidak disamakan dengan pendirian mekanistis K17.

Semua contoh, skema kuantor, fungsi tiga nilai dengan pembulatan, model pendinginan, latihan dan pembahasannya merupakan konstruksi pedagogis baru. Bentuk argumen filsafat dipaparkan sebagai pendirian penulis beserta batasnya, bukan diperlakukan sebagai teorema yang telah disepakati semua pihak. Bukti teori fisika fundamental, teori makna lengkap, dan klasifikasi mekanisme K17 bab-bab berikutnya berada di luar bagian ini.
