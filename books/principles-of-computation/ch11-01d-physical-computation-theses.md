# Bab 11.1 D — Dari model paralel ke komputasi fisik

Kita dapat membuktikan batas suatu model abstrak hanya setelah aturan model ditetapkan. Apakah model itu menjelaskan sebuah perangkat nyata adalah pertanyaan lain. Dalam bagian ini, kita membaca pembedaan yang diajukan filsuf ilmu komputer Gualterio Piccinini dalam *Physical Computation: A Mechanistic Account* (2015).

Tujuannya bukan menghafal posisi seorang filsuf. Kita ingin memperoleh alat berpikir untuk menguji klaim: apakah sebuah proses benar-benar merupakan komputasi, dalam pengertian apa ia paralel, dan apa yang bisa diketahui dari hasilnya.

## PCO11.10 — Empat pengertian paralelisme dan arsitektur

### Mengapa satu label "paralel" belum cukup

Bayangkan alat menghitung penjumlahan dua bilangan. Dari luar ia menerima input dan mengeluarkan hasil. Di dalamnya, beberapa sinyal dapat berubah pada saat yang sama, beberapa gerbang bisa bekerja bersamaan, atau ada unit berbeda yang melakukan beberapa instruksi.

Semua itu dapat disebut paralel, tetapi tidak semuanya menunjukkan adanya banyak pekerjaan independen dalam algoritme. Piccinini (Ch. 13 §5, pp. 215–217) membedakan empat pengertian.

### 1. Peristiwa fisik komputasional berlangsung bersamaan

Sebuah peristiwa komputasional adalah perubahan yang relevan terhadap komputasi, seperti transmisi sinyal dari komponen satu ke komponen lain.

Misalnya dua jalur membawa bit masukan secara bersamaan menuju suatu rangkaian. Dua sinyal datang bersamaan, tetapi keduanya mungkin diperlukan oleh operasi tunggal. Dalam pengertian ini, banyak mekanisme kompleks bersifat paralel walaupun hanya mengerjakan satu instruksi pada satu waktu.

Bahkan pada aturan mesin Turing, perubahan simbol pita dan perubahan keadaan kendali merupakan beberapa bagian perubahan konfigurasi dalam satu langkah formal. Definisi transisi bisa memaketkan perubahan tersebut menjadi satu langkah. Paralelisme peristiwa tidak berarti kita telah membuat mesin nondeterministik, atau lebih dari satu cabang yang menerima.

### 2. Operasi komponen berlangsung bersamaan

Sebuah rangkaian menghitung dua AND berbeda, lalu menggabungkan hasilnya dalam OR. Dua AND dapat dihitung pada tingkat sama di DAG. Ini paralelisme operasi.

```math
f(a,b,c,d)=(a\land b)\lor(c\land d).
```

Pada model tiga gerbang unit, dua AND mempunyai dependensi hanya terhadap input. OR menunggu kedua hasil. Maka $W=3,S=2$. Dua pekerja ideal dapat menyelesaikan dua putaran. Pada rangkaian fisik, biaya propagasi sinyal dan durasi gerbang perlu diukur tersendiri.

Jaringan saraf dan komputer analog juga dapat memiliki banyak komponen yang mempengaruhi satu sama lain dalam interval waktu yang sama. Kesamaan ini tidak membuktikan seluruh sistem memiliki arsitektur prosesor yang sama. Operasi rangkaian Boolean dapat diskret, sedangkan suatu jaringan dinamis dapat berubah kontinu terhadap waktu.

### 3. Beberapa instruksi atau tugas dieksekusi bersama

Instruksi adalah deskripsi berkode yang direspons oleh unit kendali saat eksekusi. Misalnya instruksi penjumlahan meminta operasi terhadap operand tertentu. Dua pekerjaan dapat diproses oleh unit berbeda jika keduanya tidak menunggu hasil satu sama lain dan tidak berebut sumber daya yang harus digunakan secara eksklusif.

Modularisasi, berasal dari gagasan modul sebagai satuan bagian, berarti menguraikan pekerjaan menjadi bagian yang dapat ditangani menurut antarmukanya. Dalam konteks paralel, bagian yang independen memungkinkan penjadwalan serentak.

Contoh, ingin menghitung $u=a+b$ dan $v=c+d$, kemudian $w=uv$. Dalam model tiga operasi unit, $u$ dan $v$ mandiri, $w$ bergantung keduanya. Span dua.

Sebaliknya, menghitung $x_1=f(x_0)$, $x_2=f(x_1)$, dan seterusnya, memiliki rantai dependensi jika setiap operasi diperlakukan sebagai satu unit yang tidak dapat diuraikan. Banyak unit pelaksana tidak menghapus rantai tersebut. Ada kemungkinan algoritme lain mengubah struktur masalah, tetapi itu pembuktian tambahan, bukan akibat jumlah prosesor saja.

Tidak setiap komponen komputasi merupakan pelaksana instruksi. Gerbang AND menjalankan aturan fisik/logisnya tanpa harus menafsirkan string program. Piccinini menolak analogi bahwa setiap neuron otomatis setara dengan satu prosesor program. Ini posisi tentang fungsi dan organisasi, bukan penyangkalan bahwa jaringan saraf tertentu dapat dimodelkan sebagai komputasi.

### 4. Tahap beberapa instruksi tumpang tindih: pipelining

*Pipeline* secara harfiah pipa penyalur. Dalam model pengolahan, tugas melewati rangkaian tahap yang dapat menangani tugas berbeda pada waktu sama.

Bayangkan tiga tahap unit: baca (B), proses (P), tulis (T). Setiap tugas harus melewati B lalu P lalu T. Ada satu pelaksana untuk setiap tahap. Semua tahap berlangsung satu putaran, dan aliran data antar-tahap dianggap otomatis dan bebas konflik.

Untuk empat tugas, jadwal ideal:

- Putaran 1: B tugas 1.
- Putaran 2: B tugas 2, P tugas 1.
- Putaran 3: B tugas 3, P tugas 2, T tugas 1.
- Putaran 4: B tugas 4, P tugas 3, T tugas 2.
- Putaran 5: P tugas 4, T tugas 3.
- Putaran 6: T tugas 4.

Latensi adalah waktu dari masuknya satu tugas sampai hasilnya tersedia. Dalam contoh ideal, latensi tiap tugas tiga putaran. Throughput adalah laju hasil selesai per satuan waktu. Setelah pengisian awal, satu tugas selesai setiap putaran.

Untuk $k$ tahap unit dan $n\ge1$ tugas independen, model serial tanpa tumpang tindih memerlukan $nk$ putaran; pipeline ideal memerlukan $k+n-1$. Percepatan relatif:

```math
\frac{nk}{k+n-1}.
```

Saat $n$ besar dan $k$ tetap, rasio mendekati $k$. Untuk satu tugas, tidak ada percepatan: keduanya memerlukan $k$ putaran. Jadi throughput tidak identik dengan latensi.

Ini hanya ilustrasi model matematis pipeline, bukan pengaturan mikroarsitektur. Sumber Piccinini mencontohkan tahapan pengambilan instruksi, pelaksanaan dan penyimpanan; perangkat konkret dapat memiliki lebih banyak tahap dan kendala. Bila tugas kedua membutuhkan hasil tugas pertama atau memakai sumber daya yang belum bebas, kita harus menambahkan ketergantungan dan putaran tunggu. Rumus ideal tidak lagi otomatis berlaku.

### Empat pengertian bersifat independen

Sebuah prosesor tunggal dapat memiliki banyak peristiwa sinyal bersamaan, banyak operasi gerbang bersamaan, mengeksekusi instruksi dalam pipeline, tetapi tidak memiliki beberapa inti.

Sebuah sistem dengan banyak pekerja tetapi seluruh tugas bergantung secara serial masih memiliki kapasitas pelaksanaan paralel, namun DAG pekerjaan tertentu tidak menyediakan independensi yang cukup. Sebuah analog mekanis dapat melakukan perubahan kontinu bersamaan tanpa menafsirkan instruksi digital.

Bahkan pekerjaan nonkomputasional seperti memindahkan banyak benda oleh banyak orang dapat dikerjakan paralel. Maka dari fakta bahwa suatu proses paralel tidak mengikuti bahwa ia komputer digital, komputer analog, atau bahkan suatu komputasi.

Kita selalu harus menanyakan unit apa yang disebut berlangsung bersama, aturan dependensi apa yang diberlakukan, dan apakah yang dibahas mekanisme fisik atau jadwal algoritme.

## PCO11.11 — Tesis matematis, fisik berani dan fisik sederhana

### Apa yang hendak dibatasi?

Church dan Turing mengusulkan model formal untuk memahami prosedur efektif. Dalam konteks Piccinini, kita harus membedakan apa yang bisa dikerjakan dengan mengikuti prosedur efektif dari segala sesuatu yang bisa dilakukan alam.

Tesis adalah pernyataan yang perlu diberikan dukungan; ia tidak otomatis merupakan teorema. Bila konsep informal dijembatani dengan model matematis, kita harus memperhatikan definisi mana yang formal dan mana yang masih informal.

Misalkan $\mathcal T$ himpunan fungsi parsial atau total (sesuai konteks) atas domain yang dapat dinomori secara efektif yang dapat dihitung mesin Turing. Contoh domain: bilangan asli atau string dari alfabet berhingga. Kita tidak secara otomatis membicarakan semua fungsi dari $\mathbb R$ ke $\mathbb R$.

Piccinini membedakan tiga formulasi pada pp. 244–246:

1. **Tesis Church–Turing matematis:** setiap fungsi yang dapat dihitung dengan prosedur efektif dapat dihitung mesin Turing.
2. **Tesis Church–Turing fisik berani (bold):** setiap proses fisik dapat dihitung oleh mesin Turing.
3. **Tesis Church–Turing fisik sederhana (modest):** setiap fungsi yang dapat dihitung secara fisik, dengan syarat pengertian komputasi fisik yang dapat digunakan, dapat dihitung mesin Turing.

"Berani" dan "sederhana" adalah terjemahan istilah penulis, bukan tingkat keyakinan pribadi. Modest di sini berarti mempersempit cakupan pernyataan, bukan menyederhanakan bahwa komputasi secara fisik itu mudah.

Perhatikan bahwa formulasi pertama dan ketiga membatasi fungsi yang dapat dihitung. Formulasi kedua berbicara mengenai semua proses alam, yang belum tentu merupakan peranti menghitung fungsi. Untuk membuat formulasi kedua matematis, masih perlu ditentukan arti penghitungan suatu proses, representasi observabel, besaran presisi, dan waktu.

### Tesis matematis dan prosedur efektif

Piccinini §1 pp. 247–249 menguraikan empat ciri prosedur efektif dalam konteks klasik.

- **Dapat dijalankan (executability):** daftar instruksi berhingga, jelas, operasi primitif yang ditentukan. Untuk prosedur deterministik, langkah berikutnya ditentukan secara unik bila tersedia.
- **Otomatis (automaticity):** langkah tidak membutuhkan dugaan kreatif, intuisi baru, atau keputusan eksternal yang belum dirumuskan.
- **Seragam (uniformity):** prosedur sama untuk semua input; bukan memilih solusi khusus yang sudah diketahui sesudah melihat tiap kasus.
- **Andal (reliability):** ketika prosedur menghasilkan jawaban pada domain yang dijanjikan, jawabannya benar dan proses berhenti setelah langkah berhingga. Untuk fungsi total, setiap input sah harus berakhir; untuk fungsi parsial, boleh tidak berhenti pada input di luar domain.

Kata "efektif" di sini bukan sinonim cepat. Algoritme yang memerlukan banyak sekali waktu masih dapat efektif dalam pengertian tersebut. Heuristik bisa berguna tanpa jaminan menemukan nilai tepat pada semua input.

Contoh, prosedur mencari angka terkecil dalam daftar berhingga dengan memeriksa tiap angka adalah seragam dan efektif. Mencari nilai benar dengan meminta tebakan dari pihak luar yang belum dispesifikasikan bukan prosedur yang memenuhi otomatisitas. Bila kita memberi algoritme probabilistik dengan jaminan galat terukur, kita harus menyatakan model peluang dan keluaran yang dijanjikan; tidak cukup menyebut "menebak".

Tesis bahwa prosedur efektif tercakup oleh mesin Turing didukung oleh beberapa jalur bukti/evidence historis:

1. Banyak fungsi dan konstruksi efektif berbeda telah dirumuskan sebagai mesin Turing.
2. Model formal yang mula-mula dikembangkan melalui prinsip berbeda (misalnya fungsi rekursif parsial, kalkulus lambda) ternyata mendefinisikan kelas fungsi komputabel yang sama.
3. Analisis kerja penghitungan manusia yang mengikuti instruksi simbolik menghasilkan operasi primitif yang dapat dimodelkan mesin Turing.
4. Upaya mendapatkan fungsi total baru melalui diagonal dari seluruh program memerlukan kehati-hatian karena program dapat tidak berhenti. Kita tidak dapat begitu saja membuat daftar efektif semua fungsi total yang berhenti pada semua input, lalu mengevaluasi setiap anggota daftar tanpa hambatan.

Poin kedua adalah teorema tentang ekuivalensi model formal. Poin keempat bukan klaim bahwa setiap diagonalisasi gagal: diagonalisasi memang membuktikan adanya fungsi nonkomputabel, termasuk ketakterputusan masalah berhenti. Yang tidak otomatis diperoleh adalah prosedur efektif yang menghitung fungsi diagonal nonkomputabel.

### Mengapa tesis dan arah balik harus dipisah

Tesis matematis menyatakan bahwa kelas fungsi prosedur efektif tercakup dalam $\mathcal T$. Arah balik menyatakan fungsi yang dihitung oleh mesin Turing dapat dihitung dengan mengikuti aturan mesin itu. Arah balik masuk akal karena tabel transisi berhingga dan langkahnya eksplisit: seorang pelaksana dengan sumber daya cukup dapat mengikuti simulasi langkah demi langkah.

Tidak berarti pelaksana fisik sanggup menyediakan tape benar-benar tak berhingga atau waktu tak terbatas. Ada perbedaan antara kebutuhan sumber daya berhingga untuk suatu perhitungan yang berhenti dan kemampuan memiliki persediaan tak berhingga untuk semua kemungkinan perhitungan.

Demikian pula, pernyataan "setiap fungsi yang bisa dihitung secara fisik berada dalam $\mathcal T$" menempatkan Turing sebagai batas atas. Batas atas tidak harus dapat direalisasikan dengan seluruh kapasitas ideal dalam satu perangkat nyata. Komputer memori tetap memiliki batas konfigurasi berhingga; hal ini tidak menjadikan relasi batas atas salah.

### Bold vs modest dan tesis efisiensi

Untuk menjelaskan perbedaan, ambil contoh sistem yang berubah kontinu. Kita mungkin membuat persamaan diferensial sebagai model sistem. Pertanyaan apakah solusi persamaan dapat diaproksimasi dengan algoritme adalah pertanyaan penting. Namun dari itu saja belum terjawab apakah sistem tersebut dapat digunakan sebagai alat komputasi yang menghasilkan nilai fungsi tertentu.

Piccinini menganggap bold terlalu luas sebab ia mencakup proses tanpa input-output yang dapat ditetapkan, dipilih, dan dibaca oleh pengamat. Penulis mengusulkan modest sebagai analog fisik yang lebih tepat karena membicarakan proses yang dapat dipakai untuk menyelesaikan masalah secara epistemik. Ini adalah argumen filosofis dengan konsekuensi empiris, bukan teorema matematika yang membuat semua ilmuwan harus menerima terminologi yang sama.

Jika ada perangkat yang bisa memberikan nilai fungsi non-Turing-computable pada input sesuai pilihan, berfungsi sesuai kriteria penggunaan dan reliabilitas, itu akan menjadi counterexample terhadap modest. Jika ada evolusi alam yang tidak memiliki derivasi efektif, itu belum otomatis memenuhi kriteria perangkat tersebut.

Tesis efisiensi yang biasa disebut extended CT (lihat bagian sebelumnya) menanyakan apakah simulasi memakai overhead polinomial. Suatu model dapat sepenuhnya memenuhi batas komputabilitas Turing tetapi mematahkan versi efisiensi tertentu jika pemisahan kompleksitas dapat dibuktikan.

Ringkasnya: tesis matematis membahas prosedur efektif; bold membahas semua proses fisik; modest membahas komputasi fisik yang dapat digunakan; extended membahas biaya simulasi. Jangan memakai salah satunya sebagai bukti langsung untuk yang lain.

## PCO11.12 — Kriteria kegunaan epistemik komputasi fisik

### Mengapa suatu hasil harus bisa digunakan?

Epistemik berkaitan dengan pengetahuan; berasal dari Yunani *epistēmē*, pengetahuan. Nilai sebuah komputasi tidak hanya terletak pada terjadinya perubahan fisik, tetapi pada kemampuan memperoleh jawaban atas pertanyaan yang ditentukan.

Piccinini §2 pp. 249–256 mengusulkan *usability constraint*, syarat bahwa proses komputasi fisik harus dapat digunakan oleh pengamat berhingga untuk mendapatkan nilai fungsi yang dikehendaki. "Pengamat berhingga" berarti pihak yang dibatasi sumber daya, pengukuran, memori, waktu, dan kemampuan mengendalikan kondisi fisik; bukan pihak yang dapat mengetahui informasi tak hingga secara gratis.

Syarat tersebut diurai menjadi enam kriteria. Ini usulan konseptual penulis, dengan rincian yang dapat diperdebatkan. Kriteria membantu memeriksa apakah sebuah model usulan dapat dipakai sebagai alat pengetahuan, bukan memberi prosedur otomatis untuk menyelesaikan seluruh pertanyaan fisika.

### 1. Input dan output dapat dibaca

Input harus bisa disiapkan atau diidentifikasi pada derajat presisi yang diperlukan. Output harus bisa dibaca sebagai jawaban yang dimaksud.

Contoh, layar menunjukkan 0 atau 1 dan dijamin suatu saat akan berhenti berubah pada nilai benar. Tetapi pengguna tidak diberi tanda kapan perubahan selesai, dan tidak ada batas waktu yang diketahui. Melihat angka saat ini tidak cukup untuk mengetahui apakah itu hasil final. Ini masalah kondisi penghentian yang dapat dikenali, bukan masalah apakah angka secara visual terlihat.

Pada sistem analog, output sering berupa hasil pendekatan yang dapat diukur sampai toleransi tertentu. Itu dapat menjadi komputasi yang berguna jika pertanyaan memang meminta toleransi demikian. Mengklaim membaca setiap digit sebuah bilangan real tepat secara seketika adalah tuntutan jauh lebih kuat.

### 2. Aturan bebas dari proses penentu nilai

Pertanyaan yang dihitung harus dapat dirumuskan secara independen dari proses yang akan digunakan. Misalnya fungsi $f(n)=n^2$ ditentukan sebelum mengoperasikan alat. Setelah mengetahui output, kita dapat menilai apakah alat menghasilkan nilai yang benar.

Jika alat mengeluarkan angka acak setiap menit dan kemudian kita mendefinisikan $g(n)$ sebagai angka ke-$n$ yang kebetulan muncul pada riwayat itu, kita belum memiliki sebuah prosedur untuk menjawab nilai fungsi yang telah ditetapkan sebelumnya. Kita hanya memberi nama pada riwayat keluaran.

Perbedaan ini penting ketika menilai model yang mengklaim "menghitung" sesuatu karena selalu dapat ditafsirkan sebagai fungsi dari input ke output. Relasi pasangan masukan-keluaran dapat dibuat setelah mengamati proses, tetapi itu belum menunjukkan perangkat dapat menyelesaikan masalah independen.

Contoh sebaliknya, algoritme acak untuk pengujian identitas polinomial memiliki target sebelumnya dan jaminan galat; sumber bit acaknya hanya sarana. Ia memenuhi syarat aturan independen pada spesifikasi peluang, walaupun pelaksanaan berbeda dapat menghasilkan urutan acak berbeda.

### 3. Dapat diulangi dalam pengertian relevan

Keterulangan tidak berarti peristiwa fisik yang persis sama harus terjadi kembali dalam rincian mikroskopis. Artinya pengguna dapat menjalankan komputasi yang sama kembali pada kondisi yang relevan, pada perangkat sama atau perangkat setara.

Jika alat satu kali pakai, kita dapat memenuhi keterulangan dengan alat baru yang melakukan prosedur sama. Jika tidak ada cara mengulangi satu peristiwa unik, klaim bahwa hasilnya adalah perangkat penghitung untuk berbagai input menjadi lemah.

Pada prosedur deterministik, kita berharap input sah yang sama menghasilkan output sama ketika mekanisme bekerja benar. Pada prosedur probabilistik, keterulangan harus dipahami sebagai kemampuan mengulang eksperimen dengan distribusi/aturan dan kriteria galat sama, bukan mengulang lintasan acak identik. Ini penyesuaian penting untuk mempertahankan pembahasan probabilistik sebelumnya.

Mengulang hasil tidak membuktikan benar: alat salah kalibrasi dapat memberikan nilai salah yang persis sama tiga kali. Uji keterulangan adalah bagian dari pemeriksaan, bukan pengganti seluruh pembuktian reliabilitas.

### 4. Dapat ditetapkan pada input yang dikehendaki

*Settability* berarti kemampuan memilih kondisi awal yang mewakili argumen fungsi yang ingin dihitung. Resettability, mengembalikan perangkat yang sama ke keadaan awal, merupakan cara memenuhi syarat, tetapi tidak selalu harus dilakukan.

Misalnya alat sekali pakai dapat disiapkan dengan input 9 atau 10 sebelum dijalankan. Ia settable, walaupun tidak resettable. Sebaliknya, mengamati proses yang hanya menghasilkan urutan tertentu dalam waktu dan tidak dapat ditetapkan pada indeks yang diminta belum menunjukkan alat yang bisa menghitung fungsi pada input sembarang yang sah.

Perangkat tujuan khusus tidak harus dapat diprogram dengan semua algoritme. Ia dapat memenuhi settability bagi fungsi terbatas yang dirancang untuk dihitung. Yang diminta adalah kemampuan memilih argumen sah sesuai ruang lingkup klaimnya.

### 5. Dapat dibangun secara fisik

Sebuah mesin notional merupakan model yang didefinisikan secara matematis tetapi belum tentu memiliki realisasi fisik. Misalnya kita boleh menganggap operasi tertentu dilakukan seketika atau bahwa bahan dapat dibagi tak terhingga demi mempelajari konsekuensi asumsi. Hasil dalam model itu tetap bermakna sebagai matematika, tetapi tidak membuktikan perangkat dapat dibuat.

Constructibility (keterbangunan) bukan berarti seluruh mesin harus berupa material yang dibuat dari nol oleh manusia. Perangkat dapat memanfaatkan gejala alam yang sudah ada selama kondisi awal, interaksi dan pembacaan dapat diatur sesuai kebutuhan. Pertanyaan penting ialah apakah sumber daya, kondisi fisik, dan kontrol yang diperlukan sungguh mungkin tersedia bagi pengamat dalam cakupan klaim.

Bedakan asumsi tape tak berhingga mesin Turing sebagai batas matematis dari klaim perangkat hiperkalkulator yang sungguh memerlukan sumber daya tak berhingga untuk satu jawaban. Dalam kasus kedua, kebutuhan sumber daya adalah bagian dari kendala fisik yang harus diperiksa.

### 6. Andal dalam kondisi penggunaan

Reliabilitas adalah kemampuan menghasilkan hasil yang benar dengan tingkat keberhasilan dan kondisi operasi yang dinyatakan. Tidak berarti perangkat tidak pernah rusak atau salah. Komputer nyata dapat mengalami kegagalan, dan mekanisme yang dirancang untuk mendeteksi kesalahan bisa membantu.

Untuk tugas yang menjanjikan galat paling banyak $\delta$, reliabilitas bukan hanya frekuensi benar pada beberapa contoh. Ia menuntut argumen hubungan proses dengan target, asumsi noise, kondisi input, definisi keberhasilan, dan bukti atau evidence yang sesuai.

Misalnya jika sebuah perangkat memberikan jawaban benar dengan peluang sedikitnya $0{,}9$ pada setiap input dan kita dapat melakukan pengulangan independen, tiga ulangan mayoritas memberi batas kesalahan pada kondisi terburuk tersebut:

```math
\binom32(0{,}1)^2(0{,}9)+(0{,}1)^3=0{,}028.
```

Angka ini bergantung pada independensi dan batas awal. Bila semua run memiliki cacat sistematik sama, pengulangan tidak membantu. Jika perangkat tidak pernah memberikan tanda hasil akhir, formula pengulangan juga tidak mengatasi syarat keterbacaan.

### Menerapkan keenam kriteria sekaligus

Pertimbangkan mesin untuk mengalikan bilangan bulat 0 sampai 99, yang dirancang mengeluarkan nilai dalam bentuk digital.

- Pengguna memilih dua input yang sah dan dapat membacanya.
- Target perkalian sudah ditentukan tanpa perangkat.
- Mesin dapat menjalankan kembali tugas.
- Pengguna dapat memilih input baru.
- Rangkaian dapat dibangun dari komponen yang tersedia (hal ini perlu evidence pada realisasi).
- Pengujian dan pembuktian rangkaian dapat mendukung kebenaran pada domain terbatas serta tingkat kegagalan fisik.

Jika alat terbatas pada domain 0 sampai 99, jangan mengklaim ia menghitung perkalian tanpa batas panjang input. Kriteria tidak memperluas domain secara gratis.

Keenam kriteria juga dapat dipakai untuk menguji klaim hiperkalkulasi. Kita harus bertanya apakah perangkat menghasilkan nilai fungsi yang diketahui tidak Turing-computable, dan apakah modelnya benar-benar memenuhi enam syarat. Tidak cukup memasukkan jawaban tak terkomputasi melalui asumsi masukan yang tidak bisa dipersiapkan atau dibaca.

Piccinini menyebut daftar syarat terbuka, tidak harus menjadi kriteria tajam yang menyelesaikan semua kasus pinggir. Perangkat yang gagal menghasilkan keluaran karena rusak tetap dapat merupakan mekanisme komputasi yang mengalami miscomputation. Ini berbeda dari proses random tanpa aturan target. Kita perlu membedakan fungsi yang dimaksud, operasi aktual, dan bukti apa yang tersedia tentang keduanya.

## Kredit dan batas sumber

- Gualterio Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, Ch. 13 §5 (pp. 215–217), empat pengertian serial/paralel; Ch. 15 §1 (pp. 244–249), pembedaan tesis dan bukti historis; Ch. 15 §2 (pp. 249–256), enam sub-kriteria usability; Ch. 16 §1 (pp. 263–265), modest CT sebagai klaim empiris. Sumber penuh aktual dibaca melalui dokumen pengguna; nomor adalah halaman cetak.
- Appendix (pp. 277–279, 286), prosedur efektif, heuristik, program dan tesis matematis.
- MIT OpenCourseWare, 18.404J, Fall 2020, [Lecture 6: TM Variants and Church–Turing Thesis](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/lecture-notes/), konteks formal yang sudah dipelajari pada bab mesin Turing. Model work-span berasal dari bagian paralel sebelumnya.

Model pipeline sederhana, contoh angka, pembuktian dan latihan di bawah adalah konstruksi pedagogis mandiri. Posisi Piccinini ditandai sebagai posisi penulis, bukan fakta bahwa definisi komputasi fisik tunggal telah disepakati atau bahwa modest CT sudah terbukti secara matematis.

## Latihan bertingkat

### Empat pengertian paralelisme

1. Dua jalur mengirim sinyal bersamaan menuju satu gerbang. Pengertian paralel pertama atau ketiga yang langsung tampak?
2. Dua gerbang AND bekerja bersamaan sebelum satu OR. Pengertian paralel apa yang tampak?
3. Tiga tugas independen berjalan di tiga unit pelaksana instruksi. Pengertian apa?
4. Tugas 1 ditulis sementara tugas 2 diproses dan tugas 3 dibaca. Pengertian apa?
5. Mengapa banyak sinyal paralel tidak membuktikan banyak instruksi dikerjakan?
6. Untuk fungsi $(a\lor b)\land(c\lor d)$, hitung kerja dan span dengan gerbang unit.
7. Apakah satu prosesor bisa memiliki gerbang operasi paralel?
8. Sebuah komponen analog berubah bersama komponen analog lainnya. Apakah itu bukti instruksi digital?
9. Dua orang mengangkat dua kotak bersamaan. Apakah fakta itu saja membuktikan komputasi?
10. Tentukan waktu serial empat tugas dengan tiga tahap unit setiap tugas.
11. Tentukan waktu ideal pipeline soal 10.
12. Berapa latensi tiap tugas pada pipeline tersebut?
13. Berapa banyak tugas yang selesai per putaran setelah pengisian?
14. Hitung speedup ideal soal 10–11.
15. Untuk 20 tugas dan empat tahap unit, hitung waktu serial dan pipeline.
16. Berapa latensi tugas pertama pada soal 15?
17. Berapa waktu pipeline ideal untuk hanya satu tugas dengan enam tahap?
18. Jika tahap 2 menunggu hasil penuh tugas sebelumnya, apakah rumus $k+n-1$ otomatis berlaku?
19. Mengapa sebutan neuron sebagai pelaksana instruksi tidak mengikuti fakta bahwa neuron memproses sinyal?
20. Beri contoh mekanisme yang memenuhi pengertian pertama dan kedua, tetapi tidak perlu memenuhi ketiga dan keempat.

### Membaca tesis dengan tepat

21. Pernyataan "semua fungsi efektif pada bilangan asli dapat dihitung mesin Turing" termasuk tesis apa?
22. Pernyataan "semua proses fisik termasuk evolusi tanpa input-output dapat disimulasikan tepat oleh Turing" termasuk formulasi apa?
23. Pernyataan "setiap fungsi yang dapat dihitung dengan perangkat yang bisa digunakan berada dalam batas Turing" termasuk formulasi apa?
24. Pernyataan tentang overhead polinomial simulasi termasuk formulasi apa?
25. Apakah bukti adanya satu algoritme eksponensial melanggar tesis matematis?
26. Apakah ekuivalensi model Turing dan fungsi rekursif parsial merupakan teorema formal atau tesis informal?
27. Mengapa konvergensi beberapa model formal merupakan evidence bagi tesis matematis?
28. Jika fungsi parsial terdefinisi hanya untuk input genap, apakah pemutus penghitung fungsi harus berhenti untuk input ganjil tanpa menjanjikan keluaran lain?
29. Apakah memilih prosedur baru secara arbitrer untuk setiap input memenuhi uniformitas?
30. Apakah algoritme yang sangat lambat selalu gagal menjadi prosedur efektif?
31. Mengapa fungsi diagonal nonkomputabel bukan dengan sendirinya sebuah prosedur efektif?
32. Apakah batas atas sifat matematis mesin Turing menuntut satu perangkat dengan persediaan pita fisik tak berhingga?
33. Peneliti menunjukkan suatu proses atmosfer memiliki representasi numerik diskret yang akurat sampai toleransi $10^{-3}$. Apakah ia membuktikan seluruh atmosfer komputer digital?
34. Apakah proses alami yang tidak bersifat komputasi efektif pasti mematahkan modest?
35. Jika semua algoritme kuantum standar dapat disimulasikan secara klasik dalam waktu eksponensial, apa yang diketahui tentang batas komputabilitas? Apa yang belum diketahui tentang efisiensi polinomial?

### Enam kriteria penggunaan

36. Sebuah layar berganti nilai dan tak memberi tanda akhir. Kriteria mana yang terancam?
37. Buat fungsi $f$ dengan target ditentukan sebelum menjalankan alat sederhana.
38. Alat mengeluarkan angka acak, lalu pengamat mendefinisikan $g(n)$ dari riwayat. Kriteria apa yang tidak ditunjukkan?
39. Perangkat satu kali pakai dapat disalin dan dijalankan dengan input sama. Apakah otomatis gagal repeatability?
40. Perangkat dapat disiapkan dengan input apa pun yang sah sebelum digunakan, tetapi tak dapat dikembalikan ke awal. Apakah settability mungkin terpenuhi?
41. Proses hanya terjadi satu kali dalam sejarah alam, dan tidak dapat diulangi dalam sistem setara. Kriteria apa yang terancam?
42. Perangkat harus membaca digit ke-$10^{100}$ dari suatu konstanta real secara tepat tetapi tidak ada mekanisme baca yang dijelaskan. Kriteria apa belum dipenuhi?
43. Perangkat hipotetis memerlukan lebih banyak materi daripada dapat tersedia pada asumsi dunia yang diberikan. Kriteria apa terancam?
44. Perangkat selalu memberikan nilai salah yang sama. Apakah repeatability membuktikan reliability?
45. Mesin benar dengan peluang $0{,}9$, ulangan independen tiga kali. Hitung peluang mayoritas salah jika galat tepat $0{,}1$ per putaran.
46. Jika ketiga putaran selalu berkorelasi sempurna, berapa galat mayoritas dalam skenario soal 45?
47. Apakah bit acak independen dalam algoritme berarti setiap run harus menampilkan urutan bit yang sama agar repeatable?
48. Sistem dapat mengalikan hanya pasangan 0 sampai 99. Apakah pembatasan domain berarti sistem tidak menghitung perkalian pada domain tersebut?
49. Apakah alat yang rusak kadang-kadang otomatis bukan mekanisme komputasi menurut pendekatan fungsional penulis?
50. Mengapa pembuktian terhadap model formal yang benar tidak sekaligus membuktikan bahwa perangkat fisiknya telah dibangun?
51. Apa perbedaan kemampuan mengulang eksperimen dan kemampuan memilih input?
52. Jika alat mengeluarkan nilai mendekati $\pi$ dengan galat terbukti di bawah $10^{-4}$, apakah selalu gagal readability karena tidak menampilkan semua digit?
53. Mengapa klaim "program ini menghasilkan keluaran yang ditentukan oleh program ini" belum cukup menunjukkan kebenaran terhadap target independen?
54. Jika penanda selesai dikenali dan target sudah independen, apakah seluruh enam syarat otomatis terpenuhi?
55. Jelaskan mengapa usability disebut syarat epistemik.

## Evaluasi mandiri

Setiap soal bernilai empat poin, target 32/40.

E1. Beri satu contoh untuk masing-masing dari empat pengertian paralelisme dan jelaskan mengapa pengertian kedua tidak membuktikan ketiga.

E2. Pipeline lima tahap unit memproses 12 tugas independen. Hitung waktu serial, waktu pipeline, latensi satu tugas dan speedup. Jika tugas kedua harus menunggu hingga tugas pertama selesai sepenuhnya, mengapa angka sebelumnya tidak otomatis tepat?

E3. DAG $u=a+b,v=c+d,w=u\cdot v,z=w+e$ mempunyai unit biaya satu per operasi. Hitung kerja, span, waktu jadwal dua pelaksana ideal dan sebutkan pengertian paralel yang sedang diukur.

E4. Rumuskan perbedaan tesis matematis, bold, modest dan extended tanpa menyamakan model dengan perangkat nyata.

E5. Jelaskan empat sifat prosedur efektif. Beri contoh prosedur seragam yang lambat, dan contoh prosedur yang gagal otomatisitas walaupun kadang memberikan jawaban benar.

E6. Sebuah perangkat menyatakan hasil 0 atau 1 yang akan akhirnya menetap benar, tetapi tidak ada sinyal selesai atau batas waktu diketahui. Jelaskan masalahnya terhadap keterbacaan, dan perubahan apa yang diperlukan secara konseptual agar hasil dapat digunakan (tidak perlu membuat alat).

E7. Bandingkan perangkat yang hanya sekali pakai tetapi dapat disiapkan input baru pada salinan lain, dengan peristiwa alam yang tak bisa terulang dan tak bisa dipilih indeksnya. Uji repeatability dan settability keduanya.

E8. Alat menghitung fungsi yang telah ditetapkan dengan peluang benar minimal $0{,}8$ per run. Untuk tiga run independen, beri batas galat mayoritas. Lalu jelaskan mengapa asumsi independensi dan kemampuan membaca keluaran merupakan syarat penting.

E9. Seseorang berkata: "Model formal saya memakai konstanta real dengan informasi tak hingga, dan mewajibkan jumlah operasi tak hingga selesai seketika. Karena saya membuktikan output di model itu, perangkat fisiknya pasti mematahkan modest CT." Uji klaim menggunakan keenam kriteria dan bedakan bukti matematis dari evidence fisik.

E10. Anda diberi laporan bahwa sistem menerima input pada domain terbatas, memberikan keluaran digital dan mengulang hasil yang sama. Rancang daftar pemeriksaan conceptual untuk menentukan apakah laporan tersebut mendukung komputasi fisik yang dapat digunakan; jangan mengasumsikan hasil yang belum diperiksa.

## Kunci latihan

### Empat pengertian paralelisme

1. Pertama, paralelisme peristiwa/sinyal.
2. Kedua, paralelisme operasi komponen.
3. Ketiga, pelaksanaan beberapa instruksi/tugas.
4. Keempat, pipeline yang menumpangtindihkan tahap tugas berbeda.
5. Satu instruksi pun bisa membutuhkan banyak jalur atau peristiwa sinyal. Jumlah sinyal bukan jumlah instruksi.
6. Tiga operasi, $W=3,S=2$.
7. Bisa. Gerbang berbeda dalam rangkaian internal dapat bekerja bersama walaupun instruksi ada satu.
8. Tidak; perubahan kontinu bersama tidak memerlukan string instruksi.
9. Tidak. Paralelisme juga berlaku pada aktivitas fisik lain.
10. $4\cdot3=12$ putaran.
11. $4+3-1=6$.
12. Tiga putaran dalam model ideal.
13. Satu tugas per putaran.
14. $12/6=2$.
15. Serial $20\cdot4=80$; pipeline $20+4-1=23$.
16. Empat putaran.
17. Enam putaran ($6+1-1$); tidak ada peningkatan untuk satu tugas.
18. Tidak. Ketergantungan dapat memaksa putaran tunggu sehingga perlu jadwal baru.
19. Pemrosesan sinyal tidak menunjukkan organisasi yang menerima dan menafsirkan string instruksi tersimpan. Fungsi dan arsitektur perlu diperiksa tersendiri.
20. Rangkaian tetap AND/OR dengan beberapa jalur dan gerbang bekerja bersama. Ia belum tentu mengeksekusi instruksi terpisah atau memiliki tahap pipeline.

### Membaca tesis dengan tepat

21. Matematis.
22. Bold/fisik berani, dengan tambahan penafsiran simulasi tepat.
23. Modest/fisik sederhana menurut Piccinini.
24. Extended atau tesis efisiensi (formulasi tepat harus disebut).
25. Tidak; waktu eksponensial tetap memungkinkan perhitungan efektif yang berhenti.
26. Teorema tentang model formal.
27. Definisi yang dibangun dari prinsip berbeda tetapi menghasilkan kelas sama memberi alasan bahwa model menangkap konsep efektif yang dimaksud; bukan membuktikan semua fisika.
28. Tidak, bila memang di luar domain fungsi parsial, ketidakberhentian diperbolehkan. Untuk fungsi total di domain bilangan asli, semua input harus diberi hasil.
29. Tidak. Prosedur harus sama untuk semua input sah, termasuk aturan perubahan cabang yang telah didefinisikan.
30. Tidak. Efektivitas tidak disamakan dengan efisiensi.
31. Mendefinisikan fungsi secara matematis tidak berarti memiliki prosedur efektif untuk menghitungnya. Diagonal terhadap program yang mungkin tidak berhenti membutuhkan asumsi komputabilitas yang justru gagal.
32. Tidak. Model ideal bertindak sebagai batas atas, bukan klaim bahwa semua sumber dayanya terealisasi sekaligus.
33. Tidak. Itu hanya hasil pemodelan dengan toleransi tertentu, bukan bukti bahwa proses internal atmosfer menjalankan komputasi digital.
34. Tidak. Modest membahas fungsi yang dapat dihitung melalui perangkat/proses yang memenuhi kriteria penggunaan.
35. Model standar tersebut tidak melampaui fungsi Turing-computable dari sisi keputusan. Simulasi klasik polinomial umum tidak dibuktikan oleh batas eksponensial.

### Enam kriteria penggunaan

36. Readability, khususnya apakah keadaan hasil akhir dapat dikenali.
37. Misalnya $f(n)=3n+2$ bagi $n\in\{0,\ldots,10\}$; target independen dari alat.
38. Aturan bebas dari proses (process-independent rule).
39. Tidak; keterulangan dapat memakai perangkat berbeda yang relevan setara.
40. Ya; settability tidak menuntut resettability jika input dapat dipilih sebelum setiap penggunaan yang tersedia.
41. Repeatability.
42. Readability, dan kemungkinan juga constructibility jika memerlukan presisi yang tak tersedia.
43. Constructibility.
44. Tidak; hasil yang sama mungkin salah secara sistematik.
45. $3(0{,}1)^2(0{,}9)+(0{,}1)^3=0{,}028$.
46. $0{,}1$ jika seluruh run selalu salah bersama dengan peluang itu.
47. Tidak. Yang diulang adalah prosedur dan distribusi/jaminan galat, bukan riwayat bit yang persis sama.
48. Tidak. Fungsi terbatas itu tetap dapat dihitung; jangan memperluas klaim ke input di luar domain.
49. Tidak. Kerusakan dapat menjadi miscomputation dari mekanisme yang memang mempunyai fungsi komputasi.
50. Teorema berlaku dengan asumsi model. Realisasi membutuhkan bukti bahwa komponen, kendali, dan sumber daya fisik memenuhi asumsi.
51. Keterulangan berarti proses yang sama dapat dijalankan lagi; settability berarti argumen fungsi yang diinginkan dapat dipilih. Keduanya berbeda walaupun sering datang bersama.
52. Tidak. Jika tugas meminta toleransi tersebut, output pendekatan dapat terbaca dan memadai.
53. Ia hanya mendefinisikan keluaran aktual. Kebenaran relatif terhadap target memerlukan bukti bahwa keluaran sama dengan nilai yang diminta (atau memenuhi galat yang dijanjikan).
54. Tidak; repeatability, settability, constructibility dan reliability tetap harus diperiksa.
55. Karena kriteria mengarah pada kemampuan pengamat memperoleh nilai fungsi yang dikehendaki secara dapat dipertanggungjawabkan.

## Kunci evaluasi

E1. (1) Dua sinyal dari input tiba bersamaan pada suatu penjumlah. (2) Dua AND menghitung hasil pasangan input terpisah sebelum satu OR. (3) Dua unit pelaksana menjalankan dua instruksi yang independen. (4) Tahap baca tugas selanjutnya dan tahap tulis tugas sebelumnya tumpang tindih. Gerbang logika dapat melakukan operasi bersama tanpa masing-masing memiliki kemampuan menafsirkan instruksi, sehingga (2) tidak mengimplikasikan (3).

E2. Serial $5\cdot12=60$, pipeline ideal $5+12-1=16$ putaran, latensi tugas satu lima putaran, speedup $60/16=15/4$. Ketergantungan antara tugas dapat melarang tugas berikut mulai sebelum tugas terdahulu selesai; jadwal ideal mengasumsikan independensi sehingga harus diubah.

E3. Operasi jumlah untuk $u,v$, perkalian $w$ dan penjumlahan $z$, jadi $W=4$. Lintasan $u\to w\to z$ panjang tiga, jadi $S=3$. Jalankan $u,v$ bersama, lalu $w$, lalu $z$; waktu tiga optimal. Ini paralelisme operasi mandiri dalam model dependensi; bila operasi merupakan tugas pelaksanaan instruksi, model tersebut juga dapat menggambarkan pengertian ketiga dengan asumsi tambahan.

E4. Matematis: setiap prosedur efektif pada domain yang dapat dienumerasi efektif mempunyai model Turing. Bold: semua proses fisik dapat dihitung/simulasikan Turing (perlu memperjelas arti simulasi). Modest: setiap fungsi yang dapat dihitung secara fisik dan bisa digunakan pengamat sesuai kriteria masuk kelas Turing-computable. Extended: membahas apakah simulasi mempunyai overhead polinomial pada model yang dinyatakan. Teorema dalam model tidak otomatis menunjukkan keterbangunan perangkat.

E5. Executability: instruksi primitif jelas dan berhingga. Automaticity: tak memerlukan intuisi atau tebakan luar di luar aturan. Uniformity: aturan berlaku bagi semua input yang sah. Reliability: keluaran sesuai target pada domain yang dijanjikan, fungsi total harus berhenti. Contoh lambat: enumerasi semua $2^n$ penetapan Boolean untuk SAT tetap prosedur efektif. Menanyakan jawaban kepada pihak yang diduga tahu tanpa merumuskan cara efektif memeriksa atau memperolehnya gagal otomatisitas sebagai prosedur lengkap.

E6. Nilai yang terlihat belum dapat diidentifikasi sebagai nilai final. Bahkan bila secara matematis dijamin akhirnya stabil, pembaca berhingga tidak tahu kapan stabilitas tersebut tercapai. Perlu tanda penghentian yang dikenali dan dapat dipercaya, atau batas/syarat konvergensi yang memungkinkan pembaca menentukan ketika hasil sudah memenuhi spesifikasi. Tanda hipotetis harus punya dasar, bukan sekadar dideklarasikan.

E7. Perangkat sekali pakai yang tersedia salinan relevan dapat memenuhi repeatability karena proses dapat diulang pada perangkat lain; jika argumen dapat dipilih, ia memenuhi settability. Peristiwa alam yang unik dan tidak bisa disetel pada indeks yang diinginkan tidak menunjukkan keduanya. Kita perlu bukti bahwa ada kondisi yang dapat disediakan kembali dan input yang dikehendaki dapat dipilih.

E8. Galat satu run paling banyak $0{,}2$. Galat mayoritas tiga run independen paling besar

```math
3(0{,}2)^2(0{,}8)+(0{,}2)^3=0{,}104.
```

Independensi membuat probabilitas pola galat merupakan hasil kali. Tanpa itu, galat dapat berkorelasi. Bahkan perhitungan peluang ini memerlukan definisi kapan satu run selesai dan keluarannya apa; bila output tidak dapat dibaca sebagai hasil final, kita tidak bisa menerapkan mayoritas.

E9. (1) Konstanta real informasi tak hingga harus dapat dipersiapkan dan dibaca sampai presisi yang diminta, belum ditunjukkan. (2) Perlu fungsi target yang ditentukan sebelum proses, bukan nilai yang sekadar dikodekan tak diketahui dalam konstanta. (3) Proses harus dapat diulang. (4) Input yang diminta harus dapat dipilih. (5) Operasi tak hingga seketika dan penyediaan konstanta memerlukan realisasi fisik yang belum dibuktikan. (6) Tidak ada bukti bahwa perangkat bekerja benar dalam kondisi nyata, termasuk noise dan pengukuran. Teorema di atas model bermakna tetapi tidak menunjukkan perangkat yang memenuhi enam sub-kriteria; kesimpulan mengenai modest tidak mengikuti.

E10. Periksa apakah input/output terbaca termasuk tanda hasil akhir dan toleransi, target fungsi dan domain dinyatakan independen, pengulangan benar-benar memakai kondisi relevan yang sama, input dapat dipilih, perangkat dan kondisi fisik dapat direalisasikan, dan reliabilitas dibanding target dibuktikan atau diukur secara layak. Keluaran digital dan pengulangan mendukung sebagian kriteria, tetapi tidak membuktikan target benar, seluruh domain, atau nilai di luar domain. Bedakan pengujian yang sudah dilakukan dari ketidakpastian yang masih ada.

