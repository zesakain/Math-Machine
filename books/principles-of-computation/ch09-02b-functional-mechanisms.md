# Bab 9.2 B — Fungsi, kendaraan komputasi dan kesalahan mekanisme

Pada bagian sebelumnya kita mempelajari beberapa cara mendefinisikan komputasi fisik. Salah satu pertanyaan utamanya adalah bagaimana membedakan komputasi nyata dari deskripsi yang kebetulan cocok dengan sebuah jejak.

Kali ini kita melengkapi pendekatan mekanistis Piccinini. Kita akan belajar menguraikan suatu kemampuan, memeriksa bagaimana bagian-bagian sistem bekerja, dan membedakan fungsi yang dimaksud dari apa yang benar-benar terjadi.

## PCO09.13 — Analisis fungsional dan dekomposisi mekanistik

### Menguraikan kemampuan

Dekomposisi berasal dari awalan Latin *de-* (menguraikan) dan *componere* (menyusun). Dalam penjelasan mekanisme, dekomposisi berarti memisahkan suatu kemampuan yang rumit menjadi bagian atau subkemampuan yang dapat dipahami.

Ambil sebuah perangkat pengolah tiga angka yang mengeluarkan nilai terbesar.

Pertama, kita nyatakan tugas keseluruhan perangkat:

```math
M(a,b,c)=\max\{a,b,c\}.
```

Bagaimana tugas itu bisa dilakukan? Salah satu cara adalah membandingkan dua nilai dahulu, lalu membandingkan hasilnya dengan nilai ketiga.

```math
m_1=\max\{a,b\},\qquad m_2=\max\{m_1,c\}.
```

Hasil $m_2=M(a,b,c)$.

Dengan $a=4,b=9,c=6$:

```math
m_1=9,\qquad m_2=\max\{9,6\}=9.
```

Kita telah melakukan **analisis tugas** (*task analysis*): menguraikan tujuan ke dalam langkah-langkah yang fungsi dan keterkaitannya dijelaskan.

Namun kita belum mengetahui bagaimana perangkat benar-benar dibangun. Ia dapat mempunyai dua pembanding berbeda yang tersusun berurutan, atau satu pembanding yang dipakai dua kali dengan menyimpan hasil sementara.

Analisis tugas yang sama mungkin cocok dengan beberapa mekanisme.

### Sketsa dan konfirmasi

Misalkan diagram pertama menampilkan komponen pembanding C1 dan C2.

- C1 menerima $a,b$.
- C2 menerima keluaran C1 dan nilai $c$.

Diagram kedua memakai satu pembanding C. Ia menyimpan hasil perbandingan pertama, lalu memakai pembanding yang sama untuk proses kedua.

Kedua diagram dapat menjelaskan bagaimana suatu realisasi mungkin bekerja. Untuk menyatakan bagaimana perangkat tertentu faktanya bekerja, kita perlu memeriksa perangkat itu.

Piccinini menyebut analisis tugas sebagai sketsa mekanisme. Sketsa mengungkap peran dan hubungan penting, tetapi dapat mengabaikan rincian struktur yang perlu diteliti kemudian.

### Komponen dan subkemampuan bukan hal yang identik

Dua subkemampuan bisa dilaksanakan oleh komponen yang sama pada waktu berbeda.

Dalam contoh pembanding tadi, jika hanya ada satu pembanding, tidak tepat mengatakan bahwa dua operasi berarti ada dua pembanding fisik.

Sebaliknya, satu subkemampuan bisa dilaksanakan melalui kerja sama beberapa bagian.

Karena itu ada dua tugas penjelasan:

- Menguraikan kemampuan ke dalam fungsi atau proses yang berkontribusi terhadap hasil.
- Menentukan organisasi bagian fisik yang melaksanakan fungsi tersebut.

Tidak semua potongan temporal merupakan subkemampuan yang menjelaskan hasil. Misalnya memberi nama "bagian awal", "bagian tengah", dan "bagian akhir" pada rekaman proses belum mengungkap operasi yang dilakukan pada tiap bagian.

### Batas realisasi

Anggap spesifikasi tambahan menyatakan dua nilai harus sudah dibandingkan sebelum hasil dipakai pada perbandingan berikutnya.

Kendala tersebut penting. Walaupun kita tidak menentukan bahan pembandingnya, kita telah menentukan kebutuhan organisasi: komponen kedua harus menerima hasil pertama pada saat dibutuhkan.

Ini menunjukkan mengapa realisasi majemuk tidak berarti analisis fungsi bebas dari struktur.

Perangkat dengan dua pembanding fisik pun belum tentu dapat menyelesaikan tugas lebih cepat jika keduanya harus menunggu secara berurutan.

### Program yang dijalankan dan diagram yang mendeskripsikan

Bayangkan perangkat A diatur secara fisik agar mengerjakan operasi maksimum tiga angka.

Perangkat B menerima pola instruksi tersimpan sehingga mengerjakan tugas yang sama.

Kedua perangkat dapat dideskripsikan dengan bagan langkah yang sama. Tetapi dalam A, bagan mungkin sekadar deskripsi kegiatan mekanisme. Dalam B, instruksi tersimpan benar-benar berperan sebagai bagian kausal yang mengatur operasi.

K17 memperingatkan agar kata program tidak selalu digunakan seakan semua bagan langkah merupakan instruksi yang disimpan dan dijalankan perangkat.

Dengan kata lain, sebuah deskripsi prosedur tidak otomatis menjadi komponen fisik di dalam sistem yang dideskripsikan.

### Autonomi dan kerja sama antarpenjelasan

Kata *autonomi* berasal dari Yunani *autos* (diri) dan *nomos* (aturan).

Suatu disiplin dapat memiliki autonomi dalam memilih pertanyaan, istilah, dan metode penelitian. Itu tidak harus berarti seluruh hasil penjelasannya bebas dari bukti struktur.

Jika analisis fungsi menuntut tiga proses berlangsung serentak, sedangkan mekanisme yang ditemukan hanya memungkinkan satu proses berlangsung pada waktu tertentu, ada ketidakcocokan yang perlu diselidiki.

Piccinini menolak anggapan bahwa penjelasan fungsi sepenuhnya lepas dari penjelasan mekanistis. Ia juga tidak menyamakan integrasi antartingkat penjelasan dengan keharusan selalu membahas molekul.

Kita dapat bekerja pada tingkat detail berbeda selama keterkaitannya dapat dibenarkan.

## PCO09.14 — Keadaan internal, boxology dan tingkat penjelasan

### Keadaan sistem keseluruhan dan keadaan bagian

Istilah internal berarti berada di dalam batas sistem yang sedang dianalisis.

Sebuah lampu meja dapat berada dalam keadaan menyala. Menyala merupakan sifat sistem keseluruhan dalam satu deskripsi.

Tetapi untuk menjelaskan mengapa lampu menyala, kita mengacu pada keadaan bagian-bagiannya, misalnya keadaan pengendali dan hubungan sumber energi dengan bagian penghasil cahaya.

Keadaan internal yang dipakai dalam penjelasan mekanistis tidak seharusnya sekadar mengulang nama keadaan keseluruhan.

### Dua komponen yang menyimpan keadaan serentak

Misalkan perangkat mempunyai dua tempat penyimpanan A dan B, masing-masing menyimpan satu bit.

Keadaan keseluruhan dapat ditulis:

```math
q=(a,b),\qquad a,b\in\{0,1\}.
```

Perangkat melaksanakan aturan:

```math
a'=b,\qquad b'=a.
```

Dari keadaan $(0,1)$, hasilnya $(1,0)$.

Asumsi penting: kedua nilai lama tersedia bagi proses pertukaran. Jika perangkat menulis A terlebih dahulu lalu mengambil nilai A yang sudah baru untuk B, hasil dari $(0,1)$ menjadi $(1,1)$.

Mengapa berbeda? Karena organisasi waktu yang dibutuhkan oleh deskripsi awal tidak dipenuhi.

Hal ini menunjukkan bahwa representasi keadaan internal bukan sekadar kosmetik matematika. Cara bagian menyimpan dan menyampaikan keadaan memengaruhi operasi keseluruhan.

### Kotak hitam

Istilah *black box* atau kotak hitam berarti suatu bagian dideskripsikan terutama melalui perilaku masukan dan keluarannya, sementara mekanisme dalamnya belum dirinci.

Pertimbangkan sebuah kotak:

```math
B(x)=2x+3.
```

Kita mengetahui apa yang harus keluar untuk setiap x pada domain tertentu.

Contohnya:

```math
B(4)=11.
```

Kita bisa menggunakan kotak tersebut dalam analisis lain tanpa terlebih dahulu mengetahui implementasinya.

Misalnya:

```math
C(x)=B(x)-1=2x+2.
```

Namun kotak hitam bukan lisensi untuk membuat klaim bebas tentang mekanisme bagian tersebut.

Dari spesifikasi $B(x)=2x+3$, kita tidak dapat menyimpulkan bahwa perangkat mempunyai pengali elektronik tertentu. Kita juga tidak boleh menganggap bahwa spesifikasi telah dibuktikan hanya karena sebuah percobaan dengan masukan 4 sesuai.

### Kotak hitam dan panah

Istilah *boxology* digunakan dalam filsafat penjelasan untuk membahas penguraian sistem melalui kotak-kotak fungsional yang saling dihubungkan.

Misalnya:

```math
x\longmapsto A(x)\longmapsto B(A(x)).
```

Dengan $A(x)=x+1$ dan $B(x)=2x$, hasilnya $2x+2$.

Jika kita membalik urutan:

```math
A(B(x))=2x+1.
```

Kedua hasil berbeda.

Diagram kotak tidak hanya berisi daftar fungsi, tetapi juga organisasi hubungan. Panah yang menghubungkan kotak menyatakan persyaratan kausal atau aliran data yang perlu diwujudkan.

Piccinini berargumen bahwa kotak-kotak semacam ini dapat menjadi penanda bagi bagian struktur yang belum diketahui atau subkemampuan yang belum dijelaskan lengkap.

Tidak semua kotak dalam diagram harus bersesuaian satu lawan satu dengan komponen fisik. Namun tetap diperlukan mekanisme yang memenuhi fungsi dan hubungan yang dijelaskan.

### Tiga tingkat pertanyaan Marr

K17 membahas perbedaan yang dikenal melalui David Marr, antara tugas komputasional, representasi atau algoritma, dan implementasi.

Ambil masalah menemukan nilai maksimum tiga angka.

| Pertanyaan | Contoh jawaban |
|---|---|
| Apa tugasnya? | Menghasilkan nilai terbesar dari ketiga masukan. |
| Representasi dan prosedur apa? | Nilai disimpan sebagai kode; bandingkan dua nilai, simpan pemenang, lalu bandingkan dengan nilai ketiga. |
| Mekanisme apa yang melaksanakannya? | Bagian pembanding dan penyimpan yang menerima masukan serta bertukar hasil dalam urutan yang ditentukan. |

Ketiganya membantu kita memahami satu sistem dari aspek berbeda.

Namun kita tidak boleh membaca ketiganya sebagai hubungan bagian-subbagian fisik yang sederhana. Algoritma bukan komponen fisik dari tugas, dan suatu implementasi bukan subbagian tekstual algoritma.

Menurut Piccinini, aspek-aspek tersebut dapat saling membatasi. Misalnya kapasitas penyimpanan membatasi representasi yang mungkin, sedangkan representasi yang dipilih menentukan kemampuan yang harus disediakan mekanisme.

### Bukti yang cukup untuk tujuan tertentu

Jika tujuan kita menguji input-output suatu fungsi, deskripsi kotak hitam mungkin sudah cukup.

Jika tujuan kita mencari penyebab kesalahan atau memahami mengapa satu sistem lebih cepat daripada sistem lain, kita perlu memperinci bagian dan organisasi yang berperan.

Epistemologi di sini berkaitan dengan hubungan antara klaim dan bukti. Derajat rincian yang dibutuhkan bergantung pada klaim yang sedang kita ajukan.

## PCO09.15 — Fungsi teleologis dan teori fungsi pembanding

### Fungsi matematika dan fungsi suatu bagian

Kita telah memakai kata fungsi dalam matematika untuk pemetaan masukan ke keluaran.

```math
f:x\longmapsto x^2.
```

Dalam penjelasan mekanistis, kata fungsi juga mempunyai arti lain, yaitu peran suatu bagian dalam kemampuan atau tujuan sistem.

Misalnya roda pada sebuah troli mempunyai peran mempermudah perpindahan troli di permukaan yang sesuai.

Fungsi dalam dua pengertian tersebut tidak boleh dianggap identik. Roda dapat melaksanakan fungsi mekanis tanpa melakukan pemetaan simbol.

### Apa itu teleologi?

Istilah *teleologi* berasal dari Yunani *telos*, tujuan atau akhir, dan *logos*, kajian.

Fungsi teleologis membicarakan peran suatu ciri atau artefak dalam mencapai tujuan yang relevan.

Dalam teori Piccinini, komputasi konkret merupakan salah satu jenis aktivitas mekanisme fungsional. Karena itu ia terlebih dahulu memilih penjelasan tentang apa yang membuat suatu mekanisme mempunyai fungsi.

Teori fungsi merupakan perdebatan filosofis tersendiri, tidak hanya persoalan matematika.

### Eksperimen pikiran tentang sejarah fungsi

K17 hlm. 102–103 dan 114–115 memakai eksperimen pikiran yang membandingkan organisme dengan duplikat fisik hipotetis yang muncul tanpa sejarah evolusi yang sama.

Andaikan sebuah organisme dan duplikatnya mempunyai bagian tubuh dengan daya kausal yang sama. Keduanya dapat, misalnya, mengalirkan zat yang diperlukan bagi kelangsungan hidup. Pertanyaannya ialah apakah kita harus memberikan fungsi yang berbeda hanya karena sejarah kemunculannya berbeda.

Teori berbasis sejarah dapat memberi peranan penting pada sejarah tersebut. Piccinini ingin menjelaskan pengertian fungsi yang juga dapat mencakup kontribusi stabil dari daya kausal saat ini.

Ini bukan klaim bahwa organisme tanpa sejarah evolusi benar-benar ditemukan di alam. Eksperimen pikiran hanya mempertajam perbedaan kondisi yang dianggap penting oleh teori fungsi.

### Empat pendekatan yang dibandingkan

Pertama, pendekatan historis atau etiologis.

Etiologi berasal dari Yunani *aitia* (sebab) dan *logos*. Pendekatan ini menjelaskan fungsi berdasarkan riwayat yang menyebabkan suatu ciri dipilih, bertahan, atau direproduksi.

Jika suatu ciri organisme diwariskan dan riwayat seleksi terkait kontribusinya terhadap reproduksi, sejarah itu dapat memberikan alasan atribusi fungsi.

Piccinini mengajukan keberatan bahwa sejarah rinci sering tidak diketahui, dan bahwa ia mencari pengertian fungsi yang didasarkan pada kemampuan kausal saat ini. Ia tidak dengan demikian membuktikan sejarah evolusi tidak relevan bagi ilmu biologi.

Kedua, pendekatan peran kausal.

Fungsi suatu bagian dijelaskan melalui kontribusinya terhadap aktivitas sistem yang lebih besar.

Ini sangat berguna untuk menjelaskan susunan mekanisme. Tetapi apabila semua kontribusi disebut fungsi teleologis, suatu efek samping mungkin diperlakukan sebagai tujuan.

Misalnya bunyi suatu perangkat dapat membantu teknisi mengetahui bahwa perangkat sedang beroperasi. Menghasilkan bunyi belum tentu merupakan tujuan pokok bagian yang menimbulkannya.

Ketiga, pendekatan niat.

Artefak sering dibuat untuk tujuan yang dimaksudkan perancang atau pengguna.

Namun niat tidak selalu cukup. Jika sebuah benda yang dirancang mengukur suhu tidak mungkin peka terhadap perubahan suhu dalam lingkungan yang ditentukan, keinginan perancang saja tidak memberi benda tersebut kemampuan mengukur.

Keempat, pendekatan kecenderungan atau disposisi.

Suatu benda mempunyai kecenderungan berperilaku tertentu. Pendekatan ini menarik karena menekankan kemampuan.

Keberatannya adalah bagaimana menjelaskan benda rusak yang kehilangan kemampuan aktual, tetapi masih secara masuk akal dinilai sebagai benda yang gagal melakukan fungsi yang seharusnya.

### Kontribusi stabil pada tujuan

Dalam kerangka yang diajukan Piccinini, fungsi teleologis adalah kontribusi yang stabil kepada suatu tujuan organisme, baik melalui ciri organisme maupun artefaknya.

"Stabil" tidak berarti selalu berhasil tanpa satu pun kegagalan. Ia berarti ada dasar untuk mengharapkan kontribusi tersebut pada kondisi yang sesuai.

Contoh artefak: alat tulis yang dapat meninggalkan tanda terbaca pada permukaan kertas berkontribusi terhadap tujuan pencatatan pengguna.

Jika tinta habis, alat tulis mungkin tidak mampu meninggalkan tanda. Tetapi kita masih dapat menilai bahwa alat itu gagal memenuhi fungsi yang sebelumnya didukung oleh kondisi normal.

### Tujuan objektif dan subjektif

K17 membedakan tujuan organisme seperti mempertahankan kehidupan dari tujuan yang muncul melalui pengalaman, keinginan atau pengetahuan.

Sebagai contoh, membuat catatan untuk belajar matematika adalah tujuan pengguna. Perangkat yang menyimpan dan menampilkan catatan dapat berkontribusi pada tujuan itu.

Tujuan berbeda bahkan bisa berselisih. Sebuah perangkat yang mengoptimalkan kecepatan pemrosesan mungkin menggunakan lebih banyak energi, sedangkan pengguna lainnya mengutamakan hemat energi.

Kita tidak perlu memilih satu tujuan universal untuk semua analisis. Kita perlu menyatakan tujuan yang sedang dijelaskan.

Pendekatan Piccinini memperluas pengertian fungsi untuk mencakup kontribusi stabil pada tujuan objektif maupun subjektif organisme. Ini adalah pendiriannya dalam perdebatan, bukan kriteria teknis resmi untuk semua spesifikasi komputer.

## PCO09.16 — Daya kausal, kondisi normal dan fungsi token

### Daya kausal

Daya kausal adalah kemampuan suatu entitas menghasilkan akibat tertentu ketika berada dalam kondisi relevan.

Contohnya, komponen yang menyimpan bit perlu mampu mempertahankan keadaan yang bermakna bagi proses berikutnya selama jangka waktu yang ditentukan.

Kemampuan ini bukan sekadar nama "penyimpan". Ia harus didukung oleh perilaku dan organisasi fisik.

### Fungsi pada kondisi normal

Pertimbangkan model penyimpan data dengan domain operasi yang didefinisikan oleh batas lingkungan tertentu.

Kita dapat menyatakan:

```math
\delta(q,\text{tahan})=q.
```

Jika perangkat kehilangan keadaan setelah berada jauh di luar kondisi operasi yang dinyatakan, itu tidak langsung membuktikan bahwa ia gagal dalam seluruh domain sah.

Tetapi jika ia kehilangan keadaan dalam kondisi sah ketika diminta menahan nilai, maka terdapat bukti kegagalan.

"Kondisi normal" bukan berarti kondisi yang kita pilih sesuka hati setelah melihat hasil. Ia harus didasarkan pada fungsi yang diuji, karakteristik perangkat, dan konteks pemakaiannya.

### Tipe dan token

Kata *token* dalam pemakaian ini menunjuk contoh individual dari suatu jenis. Tipe adalah kelompok atau jenisnya.

Misalnya model kalkulator tertentu adalah sebuah tipe. Tiga kalkulator individual yang dibuat sesuai model tersebut adalah tiga token.

Ambil perangkat A dan B dari tipe yang sama. Keduanya dimaksudkan untuk menambah dua angka dalam rentang yang telah ditetapkan.

A menghasilkan $2+5=7$. B menghasilkan 6 pada kondisi operasi sah.

Satu kemungkinan adalah bahwa B rusak. Tetapi ada kemungkinan lain, seperti kesalahan pada rancangan atau perbedaan konfigurasi.

Kita perlu memeriksa lebih lanjut.

### Bagaimana tipe menjelaskan token yang rusak?

Jika suatu token gagal memenuhi fungsi, kita masih bisa menyebutnya bagian dari tipe yang biasanya melaksanakan fungsi tersebut.

Piccinini memulai analisis dari token yang berfungsi baik, lalu mengelompokkan token lain berdasarkan kemiripan struktur, riwayat atau sifat yang relevan, serta fungsi yang berhasil atau gagal dilakukan.

Dengan demikian, fungsi token rusak tidak harus didasarkan pada kemampuannya saat ini saja.

Contoh: jam yang sebelumnya menunjukkan waktu dengan benar kemudian berhenti setelah kehilangan sumber energi. Kita masih memahami fungsi jam itu dan tahu bahwa fungsi tersebut sedang tidak terlaksana.

Berbeda halnya apabila sebuah benda tidak memiliki satu pun mekanisme yang memungkinkan fungsi yang diklaim, dan tidak termasuk tipe yang mempunyai kemampuan itu.

Niat menyebut benda tersebut "jam" tidak cukup untuk membuktikan fungsi penunjuk waktu.

### Lingkungan dan fungsi

Bayangkan komponen yang bekerja sebagai sakelar dalam satu organisasi tetapi hanya berfungsi sebagai pemisah fisik di organisasi lain.

Fungsi yang relevan dapat bergantung pada bagaimana komponen berhubungan dengan konteksnya.

Pertanyaan yang harus kita ajukan ialah: apa yang dilakukan bagian itu ketika bekerja bersama bagian lain dalam cara yang ditentukan?

Ini tidak otomatis menjadikan fungsi sebagai opini bebas pengamat. Interaksi aktual dapat diteliti.

### Tujuan organisme dan fungsi yang berkonflik

Dalam pembahasan K17 hlm. 106–117, tujuan objektif tidak sekadar keadaan yang kebetulan berlangsung lama. Organisme mempertahankan diri melalui kerja dan pengeluaran energi dalam kondisi lingkungannya. Kontribusi terhadap kelangsungan individu dan reproduksi atau kelangsungan kerabat dapat menjadi tujuan yang tidak selalu sejalan.

Sebagai contoh ilustratif, organisme dapat memakai sumber daya untuk merawat keturunannya sehingga sumber daya untuk dirinya sendiri berkurang. Suatu ciri dapat berkontribusi pada satu tujuan meskipun menimbulkan biaya terhadap tujuan lain.

Tujuan subjektif, misalnya mencari pengetahuan atau mencapai kenyamanan, juga dapat berbeda dari tujuan kelangsungan hidup. Karena itu K17 memperluas pengertian fungsi teleologisnya untuk mencakup kontribusi yang stabil pada tujuan yang dinyatakan, bukan menganggap semua tujuan selalu serasi.

Pembedaan tujuan ini tidak menuntut kita menerima satu teori biologi untuk setiap perangkat. Ia mengajarkan mengapa fungsi harus dinilai menurut tujuan dan kondisi yang relevan, tidak berdasarkan semua akibat suatu bagian secara merata.

### Artefak yang dipakai ulang

Sebuah wadah kosong mungkin sebelumnya hanya kemasan. Pengguna dapat memakainya secara stabil untuk menyimpan alat tulis.

Dalam kerangka Piccinini, tujuan baru dan pemakaian stabil tersebut dapat memberi fungsi baru kepada token tersebut, walaupun fungsi itu berbeda dari desain aslinya.

Hal ini menunjukkan mengapa fungsi tidak selalu dapat disimpulkan hanya dari tujuan awal perancang.

### Ketika fungsi berbeda bertentangan

Sebuah mekanisme dapat mendukung beberapa tujuan.

Misalkan suatu model alat pemroses data dapat dikonfigurasi untuk memilih penggunaan energi rendah atau penyelesaian cepat.

Kedua tujuan tidak selalu dapat dicapai sekaligus.

Jika tujuan utama pada satu situasi adalah hemat energi, waktu penyelesaian yang agak lama mungkin memang merupakan hasil yang diterima.

Pada situasi lain, waktu penyelesaian yang sama dapat dinilai tidak sesuai.

Untuk menguji kegagalan, kita perlu menyatakan tujuan, fungsi dan kondisi yang digunakan sebagai acuan. Tidak boleh mengubah acuan setelah hasil hanya agar suatu perangkat tampak benar atau salah.

## PCO09.17 — Kendaraan komputasi, digit, string dan organisasi

### Komputasi generik dan pembawa keadaan

K17 menyebut komputasi generik sebagai kategori yang mencakup komputasi digital, analog, dan kemungkinan bentuk lain.

Dalam pendekatan mekanistisnya, sistem komputasi fisik mempunyai fungsi memproses pembawa keadaan menurut suatu aturan yang bergantung pada perbedaan relevan antarbagian pembawa tersebut.

Pembawa keadaan atau *vehicle* bukan harus benda terpisah seperti selembar kertas. Ia dapat berupa pola atau besaran tertentu yang direalisasikan melalui sistem fisik.

Contoh digital adalah string 011. Contoh analog adalah variabel yang direalisasikan sebagai posisi atau tegangan dalam rentang yang ditentukan.

Aturan dapat memetakan masukan, dan jika diperlukan keadaan internal, kepada keluaran.

```math
F:I\times S\longrightarrow O.
```

Jika aturan juga mengubah keadaan penyimpan, kita dapat menulis:

```math
G:I\times S\longrightarrow S\times O.
```

Di sini $I$ himpunan masukan, $S$ keadaan internal, dan $O$ himpunan keluaran.

Kedua rumus tersebut adalah deskripsi abstrak. Kecocokan dengan mekanisme fisik perlu dibuktikan.

### Realisasi majemuk dan kemandirian medium

Sebuah fungsi dikatakan mempunyai realisasi majemuk apabila dapat diwujudkan oleh beberapa mekanisme yang berbeda.

Tetapi kemandirian medium menuntut lebih dari itu. Pada pembahasan komputasi, aturan ditentukan oleh perbedaan keadaan yang relevan, bukan jenis zat atau bahan tertentu yang membawanya.

Perhatikan contoh fungsi fisik mengangkat benda. Pengangkat yang berbeda bisa menggunakan struktur berbeda. Namun semua harus berurusan dengan sifat benda yang diangkat serta kondisi fisik geraknya.

Jadi kemampuan diwujudkan melalui mekanisme berbeda tidak otomatis berarti operasi bebas dari bahan atau interaksi fisik tertentu.

Dalam pendekatan K17, kemandirian medium memberi ruang bagi realisasi majemuk, tetapi realisasi majemuk tidak dengan sendirinya membuktikan kemandirian medium.

### Apa yang membuat suatu keadaan menjadi digit nyata?

Kata digit berasal dari Latin *digitus*, jari. Dalam komputasi, digit adalah salah satu jenis keadaan diskret yang dibedakan oleh mekanisme.

Kita tidak menetapkan kelas digit hanya dari kemiripan gambar atau nilai pengukuran. Kita harus melihat bagaimana variasi keadaan itu diproses.

Misalnya suatu perangkat ideal membalik keadaan rendah dan tinggi.

```math
\neg0=1,\qquad\neg1=0.
```

Jika dua nilai fisik rendah yang berbeda selalu diproses sebagai kode 0 dalam kondisi normal, keduanya dapat dimasukkan dalam kelas digit yang sama.

Jika dua keadaan fisik menyebabkan respon yang harus dibedakan oleh aturan, mekanisme harus dapat membedakannya.

K17 memberi tiga pedoman pengelompokan: keadaan yang diproses sama cenderung satu kelas, yang harus diproses berbeda dibedakan, dan keadaan fisik ketika bagian tidak memproses digit tidak otomatis merupakan digit.

Perlu batas penting. Dua masukan berbeda kadang menghasilkan hasil sama. Misalnya dalam AND:

```math
0\land0=0,\qquad0\land1=0.
```

Ini tidak berarti kedua pasangan masukan harus dianggap satu jenis. Kita melihat bagaimana jenis digit dapat dibedakan dalam organisasi operasi yang relevan, bukan hanya satu keluaran dari satu operasi.

### Kelas digit dan keadaan sementara

Perangkat fisik mungkin melewati nilai yang tidak merupakan keadaan logis sah ketika berubah dari satu keadaan ke keadaan lain.

Karena itu kita perlu menentukan waktu pembacaan dan kondisi yang relevan.

Sebuah mekanisme dapat mengubah keadaan kontinu selama waktu singkat, lalu kembali memiliki salah satu nilai logis yang dapat dibedakan.

Tidak perlu memaksa setiap keadaan mikrofisik sementara menjadi suatu digit.

### String dan urutan

String bukan hanya kumpulan simbol. Ia adalah urutan yang mempertahankan posisi.

Bandingkan:

```math
s=010,\qquad t=001.
```

Keduanya mengandung dua bit 0 dan satu bit 1. Tetapi keduanya berbeda sebagai string.

Untuk pembacaan biner, $010_2=2$ sedangkan $001_2=1$.

Cara mengurutkan digit di dalam mekanisme dapat melalui:

- posisi bagian-bagian fisik berbeda;
- waktu kemunculan digit;
- hubungan alamat atau akses yang memungkinkan posisi diidentifikasi.

Yang penting adalah bahwa aturan yang sensitif terhadap urutan dapat dilaksanakan oleh mekanisme.

### Menyusun operasi pada string

Ambil contoh penjumlahan biner dua string tiga bit.

```math
101_2+011_2=1000_2.
```

Kita mulai dari digit paling kanan.

Kolom pertama: $1+1=10_2$. Simpan 0 dan bawa carry 1.

Kolom kedua: $0+1+1=10_2$. Simpan 0 dan bawa carry 1.

Kolom ketiga: $1+0+1=10_2$. Simpan 0 dan bawa carry 1.

Carry terakhir menjadi bit terdepan, sehingga hasilnya 1000.

Contoh ini menunjukkan bagaimana operasi keseluruhan bergantung pada posisi digit dan hubungan antarlangkah.

Jika carry dari kolom pertama tidak tersedia ketika dibutuhkan pada kolom kedua, hasil mungkin salah. Jadi urutan logis perlu diwujudkan melalui organisasi waktu yang relevan.

### Sinkronisasi bukan kewajiban memakai satu jam global

Sinkronisasi berasal dari Yunani *syn* (bersama) dan *chronos* (waktu). Dalam mekanisme komputasi, sinkronisasi berarti pengaturan hubungan waktu agar interaksi yang diperlukan oleh operasi dapat berlangsung dengan benar.

Sistem dapat memenuhi kebutuhan tersebut melalui berbagai organisasi, termasuk penjadwalan berbasis jam atau berbasis kejadian.

Kita hanya memerlukan bahwa pembawa keadaan tersedia dan dibaca pada fase atau waktu yang cocok dengan aturan.

Dengan kata lain, ketepatan hubungan waktu penting, tetapi penggunaan satu metode penjadwalan tertentu tidak menjadi definisi satu-satunya komputasi digital.

### Potret keadaan komputasi

K17 menggunakan gagasan *snapshot*, potret keadaan suatu komputasi pada langkah tertentu.

Misalnya $S_k$ menyatakan gabungan input yang sedang diproses dan keadaan penyimpan pada langkah k.

Sebuah prosedur berhingga dapat ditulis:

```math
S_0\longmapsto S_1\longmapsto S_2\longmapsto S_3.
```

Representasi seperti ini membantu menyatakan prosedur abstrak.

Tetapi untuk mekanisme konkret, kita perlu menjelaskan bagian mana yang membawa setiap potret, dan bagaimana organisasi operasi membuat potret berikutnya sesuai aturan.

## PCO09.18 — Instruksi, konteks dan miskomputasi objektif

### Instruksi mempunyai peran kausal

Dalam komputasi yang dikendalikan program, instruksi merupakan pembawa keadaan yang mengarahkan operasi perangkat.

Pertimbangkan mesin instruksional ideal yang mempunyai dua perintah bertuliskan TAHAN dan BALIK.

Aturannya:

```math
\delta(q,\text{TAHAN})=q,\qquad
\delta(q,\text{BALIK})=\neg q.
```

Perangkat yang dapat membedakan kode perintah dan menjalankan akibat yang ditentukan mempunyai hubungan mekanistis antara instruksi dengan operasi.

Ia tidak perlu mempunyai pemahaman bahasa alami seperti manusia untuk menjalankan aturan tersebut.

K17 membedakan interpretasi internal instruksi (operasi yang dipicunya di dalam perangkat) dari makna eksternal yang diberikan pengguna atau sistem lain.

Misalnya instruksi BALIK dapat digunakan untuk mengatur nilai logis yang pengguna artikan sebagai tanda status, angka, atau label. Fungsi internal tetap perlu diuji terhadap keadaan yang diproses.

### Konteks mekanistis

Peran pembawa dapat ditentukan oleh konteks hubungannya dengan bagian lain.

Bayangkan kode keluaran 2 pada suatu mekanisme. Sistem penerima A membedakan nilai 0, 1 dan 2 secara terpisah. Sistem penerima B memperlakukan nilai 1 dan 2 secara sama.

Jika kita hendak menjelaskan fungsi keluaran bagi sistem keseluruhan, hubungan dengan penerima yang relevan menjadi bagian dari penjelasan.

K17 memilih penjelasan yang mengizinkan fungsi mekanistis bergantung pada konteks tersebut. Ini tidak berarti komputasinya ditentukan oleh isi semantik yang dipilih secara bebas.

### Miscomputation dan tujuan acuan

Sebelumnya kita membahas kesalahan komputasi dari sisi hasil dan prosedur.

Sekarang kita akan membedakan beberapa sumber ketidaksesuaian secara lebih tajam.

Piccinini membedakan setidaknya lima sudut penilaian: maksud perancang, rancangan nyata, perangkat yang dibuat, tujuan pemberi program atau konfigurasi, dan tujuan pengguna akhir.

Bayangkan sebuah alat yang diharapkan menghasilkan $f(x)=2x$.

**Kesalahan rancangan:** perancang ingin $2x$, tetapi desain justru menetapkan $x+2$.

Untuk $x=4$:

```math
2x=8,\qquad x+2=6.
```

Perangkat yang mengikuti desain sepenuhnya tetap tidak memenuhi tujuan perancang.

**Kesalahan pembuatan:** desain benar-benar menetapkan $2x$, tetapi pembuatan menghasilkan perangkat yang mengikuti fungsi lain.

**Kegagalan perangkat:** perangkat dibuat dan awalnya berfungsi baik, tetapi salah satu komponen kehilangan kemampuan yang diperlukan.

**Kesalahan konfigurasi atau program:** perangkat sehat, tetapi diberikan aturan yang tidak sesuai tujuan pengguna program.

**Kesalahan penggunaan:** perangkat dan aturan benar, tetapi pengguna memasukkan data yang keliru atau memilih operasi yang tidak diinginkan.

Pembedaan ini membantu diagnosis. Tidak bijaksana memperbaiki perangkat fisik terlebih dahulu jika masalah berasal dari konfigurasi yang salah.

### Satu hasil salah dapat memiliki beberapa penjelasan

Andaikan hasil yang diinginkan untuk $x=4$ adalah 8, tetapi hasil yang terlihat 6.

Kita belum dapat menentukan penyebab dari hasil saja.

Mungkin perangkat mengikuti desain keliru $x+2$. Mungkin pengguna memasukkan 3 ke mesin pengali dua. Mungkin mekanisme yang sebenarnya dimaksudkan memberi 8 gagal.

Periksa terlebih dahulu data aktual, aturan yang dijalankan, rancangan dan kondisi perangkat.

Kesalahan sering melibatkan interaksi beberapa bagian. Misalnya program memilih algoritma yang membutuhkan penyimpanan lebih banyak daripada yang tersedia.

Ini bukan sekadar kesalahan dalam tabel fungsi matematika. Ini merupakan ketidakcocokan antara kebutuhan prosedur dan kapasitas realisasinya.

### Kesalahan numerik dan batas representasi

Anggap sistem memakai pembulatan ke bilangan bulat terdekat setelah setiap langkah. Ia menerima 0.4 dan hendak menambah 0.4 tiga kali dari keadaan awal 0.

Dengan aturan pembulatan tiap langkah, kita memperoleh:

```math
Q(0+0.4)=0,\quad
Q(0+0.4)=0,\quad
Q(0+0.4)=0.
```

Hasil model aritmetika ideal tanpa pembulatan adalah $1.2$.

Perangkat mungkin menjalankan pembulatan sesuai desain. Namun jika tugas menuntut hasil real yang lebih teliti, organisasi perhitungan tidak memenuhi tujuan.

Kita perlu membedakan kegagalan perangkat, keterbatasan representasi, dan pilihan algoritma.

### Komputasi, keacakan dan batas definisi

K17 juga membahas contoh batas. Program yang mengatur urutan gerak suatu mesin belum tentu memproses pembawa keadaan menurut aturan komputasi yang dimaksud.

Demikian pula pembangkit keluaran benar-benar acak tidak secara otomatis menjadi perangkat penghitung suatu fungsi tertentu yang tidak dapat dihitung algoritma. String acak tidak memberikan cara memilih nilai fungsi yang diinginkan.

K17 memakai kriteria komputasi yang menekankan manipulasi pembawa menurut aturan. Kita harus berhati-hati ketika menerapkannya pada komputasi probabilistik modern, yang tetap dapat memiliki aturan transisi dan distribusi keluaran yang jelas.

Keacakan mentah dan penggunaan keacakan dalam algoritma adalah hal berbeda.

Tidak ada di sini klaim bahwa semua mekanisme stokastik mustahil menghitung atau bahwa fungsi tak terhitung telah direalisasikan secara fisik.

### Menilai kembali enam tolok ukur

Pendekatan mekanistis Piccinini berusaha memenuhi kriteria yang telah kita pelajari dengan menjelaskan:

- dasar empiris atribusi komputasi;
- hubungan aktivitas bagian dengan fungsi keseluruhan;
- kemampuan sistem yang memproses pembawa keadaan;
- alasan untuk tidak menyebut semua fungsi fisik sebagai komputasi;
- kegagalan relatif terhadap fungsi dan tujuan;
- variasi kelas mekanisme berdasarkan organisasinya.

Ini merupakan kerangka untuk mengajukan pertanyaan dan membuat bukti lebih tepat, bukan alasan berhenti menguji perangkat yang nyata.

Kita telah membangun dasar yang diperlukan untuk mempelajari struktur logika, informasi, dan organisasi komputer lebih lanjut.

## Latihan bertahap

### A. Analisis fungsi

1. Jelaskan perbedaan dekomposisi tugas dan dekomposisi fisik.
2. Hitung maksimum dari $a=7,b=5,c=9$ dengan dua perbandingan.
3. Hitung maksimum dari $a=-3,b=-7,c=-2$ dengan prosedur yang sama.
4. Apakah dua operasi perbandingan secara logis memerlukan dua komponen pembanding fisik yang berbeda?
5. Berikan satu alasan mengapa komponen tunggal dapat melaksanakan dua subkemampuan.
6. Apakah potongan rekaman pada awal, tengah, akhir otomatis menjadi analisis tugas yang menjelaskan proses?
7. Bedakan bagan yang mendeskripsikan perangkat dengan program yang menjadi penyebab kegiatan perangkat.
8. Apa alasan realisasi majemuk tidak membuat batas struktur hilang?

### B. Keadaan internal dan kotak hitam

9. Berikan contoh keadaan keseluruhan suatu alat dan keadaan komponen yang relevan.
10. Untuk pertukaran bit $a'=b,b'=a$, hitung keadaan akhir dari $(1,0)$.
11. Dari keadaan $(1,0)$, hitung hasil salah jika A ditulis lebih dahulu, lalu B memakai A baru.
12. Untuk $B(x)=2x+3$, hitung $B(5)$.
13. Hitung $B(-1)$.
14. Jika $A(x)=x+1$ dan $B(x)=2x$, hitung $B(A(4))$.
15. Hitung $A(B(4))$.
16. Apakah fungsi yang sama pada satu nilai masukan membuktikan urutan dua kotak selalu dapat ditukar?
17. Sebutkan tiga tingkat pertanyaan Marr yang dibahas.
18. Mengapa sebuah diagram kotak dapat berguna sebelum komponen fisik diketahui?
19. Apa batas mengetahui keluaran kotak untuk satu masukan saja?

### C. Fungsi teleologis dan daya kausal

20. Bedakan fungsi matematika dengan fungsi teleologis suatu bagian perangkat.
21. Dari mana arti kata telos berasal dan apa artinya?
22. Sebutkan empat pendekatan fungsi yang dibandingkan dalam bab.
23. Mengapa niat perancang saja belum cukup untuk membuktikan kemampuan alat?
24. Bedakan efek samping dan kontribusi pada fungsi tujuan dalam sebuah contoh artefak.
25. Mengapa benda rusak masih dapat mempunyai fungsi yang tidak terpenuhi?
26. Jelaskan apa yang dimaksud kontribusi stabil dalam konteks fungsi.
27. Beri contoh tipe perangkat dengan tiga token individu.
28. Apa yang perlu diketahui sebelum menyebut kehilangan data sebagai kegagalan perangkat?
29. Jika alat gagal hanya di luar batas operasi yang telah diumumkan, apakah itu membuktikan kegagalan dalam seluruh domain operasi?
30. Jelaskan mengapa perangkat yang dipakai ulang bisa memperoleh fungsi yang berbeda dari fungsi awalnya.

### D. Kendaraan, digit dan string

31. Dalam aturan $G:I\times S\to S\times O$, apa arti S dan O?
32. Apakah kemandirian medium menghilangkan kebutuhan mekanisme fisik?
33. Apakah setiap fungsi dengan beberapa realisasi pasti independen dari medium penanganannya?
34. Mengapa dua nilai fisik yang berbeda dapat termasuk satu tipe digit?
35. Beri alasan mengapa dua masukan AND dengan hasil sama tetap dapat mempunyai tipe berbeda.
36. Apa perbedaan antara keadaan sah dan keadaan sementara dalam pembawa digital?
37. Berapa nilai $101_2$ dan $011_2$?
38. Hitung penjumlahan biner kedua string tersebut.
39. Apakah 010 dan 001 merupakan string sama karena jumlah simbol 0 dan 1 sama?
40. Sebutkan tiga cara mengidentifikasi urutan digit dalam mekanisme.
41. Mengapa carry yang terlambat perlu dianggap sebagai kemungkinan kegagalan organisasi waktu?
42. Apakah sinkronisasi identik dengan penggunaan jam global?

### E. Instruksi dan kesalahan

43. Untuk mesin TAHAN dan BALIK, hitung keluaran dari $q=1$ dengan instruksi BALIK.
44. Hitung keadaan akhir dari $q=0$ untuk urutan BALIK, TAHAN, BALIK.
45. Tujuan perancang adalah $2x$, tetapi desain menetapkan $x+2$. Untuk $x=7$, hitung kedua hasil.
46. Sebutkan lima sudut penilaian miskomputasi dalam kerangka K17.
47. Pengguna memasukkan 3 ke mesin pengali dua ketika bermaksud memasukkan 4. Apakah keluaran 6 membuktikan perangkat rusak?
48. Jika $Q$ membulatkan ke bilangan bulat terdekat, bandingkan $Q(0.4)+Q(0.4)+Q(0.4)$ dengan $Q(1.2)$.
49. Jelaskan mengapa string acak tidak otomatis menjadi hasil perhitungan fungsi tertentu yang diinginkan.
50. Beri satu contoh bahwa diagnosis salah hasil membutuhkan bukti dari lebih dari satu tingkat penjelasan.

## Pembahasan latihan

1. Dekomposisi tugas menguraikan kapasitas menjadi subproses, sedangkan dekomposisi fisik mengidentifikasi bagian yang benar-benar melaksanakan proses tersebut.
2. $\max(7,5)=7$, lalu $\max(7,9)=9$.
3. $\max(-3,-7)=-3$, lalu $\max(-3,-2)=-2$.
4. Tidak. Satu komponen dapat digunakan berulang asalkan keadaan sementara dapat disimpan dan operasi disusun sesuai kebutuhan.
5. Fungsi komponen dapat dipakai pada dua interval waktu berbeda dengan masukan dan keadaan yang berbeda.
6. Tidak. Pemotongan waktu belum mengungkap operasi atau daya kausal yang menjelaskan kapasitas.
7. Bagan dapat hanya mendeskripsikan urutan yang terjadi; program tersimpan menjadi pembawa instruksi yang memengaruhi mekanisme.
8. Setiap realisasi tetap harus mempunyai kemampuan dan hubungan fisik yang memungkinkan fungsi yang sama terjadi.
9. Keadaan keseluruhan lampu menyala; kondisi pengendali serta hubungan dengan bagian penghasil cahaya dapat membantu menjelaskannya.
10. $(0,1)$.
11. A menjadi 0, lalu B memakai A yang baru 0, sehingga hasil salah $(0,0)$.
12. 13.
13. 1.
14. $B(5)=10$.
15. $A(8)=9$.
16. Tidak. Kesamaan yang kebetulan pada satu nilai belum menunjukkan komposisi fungsi sama untuk semua masukan.
17. Tugas komputasional, representasi dan algoritma, serta implementasi.
18. Diagram menyatakan fungsi dan hubungan yang harus dipenuhi. Ini membantu membatasi kemungkinan mekanisme yang bisa menjelaskan perilaku.
19. Satu hasil tidak membuktikan aturan pada masukan lain ataupun organisasi bagian di dalamnya.
20. Fungsi matematika adalah pemetaan yang ditentukan pada himpunan masukan; fungsi teleologis menyatakan kontribusi suatu bagian atau artefak pada tujuan yang relevan.
21. Dari bahasa Yunani, berarti tujuan atau akhir.
22. Historis/etiologis, peran kausal, niat, dan disposisi.
23. Niat tidak menjamin struktur dan daya kausal yang dibutuhkan benar-benar ada.
24. Suatu pompa dapat menghasilkan bunyi ketika memindahkan cairan. Pemindahan cairan mungkin fungsi tujuan; bunyi dapat menjadi efek samping yang membantu mendeteksi bahwa pompa aktif.
25. Ia dapat menjadi token dari tipe yang biasanya menyediakan fungsi, tetapi token tersebut kehilangan kemampuan yang diperlukan.
26. Kontribusi yang didukung secara andal oleh daya kausal dan konteks yang relevan, bukan hasil kebetulan. Tidak berarti tanpa kemungkinan kegagalan.
27. Tiga unit kalkulator individual dengan rancangan dan fungsi tipe yang sama.
28. Aturan penyimpanan yang diharapkan, data awal, rentang kondisi operasi, konfigurasi, serta mekanisme yang gagal harus diketahui.
29. Tidak. Domain yang dilanggar harus dibedakan dari domain ketika perilaku dijamin.
30. Artefak dapat berkontribusi secara stabil pada tujuan pengguna yang baru, seperti wadah yang digunakan untuk menyimpan alat tulis.
31. S adalah himpunan keadaan internal, O himpunan hasil atau keluaran.
32. Tidak. Medium tetap diperlukan, dengan derajat kebebasan dan organisasi kausal yang sesuai.
33. Tidak. Beberapa mekanisme pengangkat dapat bekerja terhadap bahan benda yang harus ditangani dengan persyaratan fisik tertentu.
34. Jika keduanya diproses sebagai satu jenis logis dalam kondisi yang ditentukan.
35. AND menerima beberapa pasangan digit berbeda yang sama-sama memberi 0. Kelas digit juga menentukan bagaimana mekanisme membedakan pembawa pada konteks operasi lain.
36. Keadaan sah dapat dibaca sebagai nilai logis yang didefinisikan. Keadaan sementara dapat berada di luar kelas tersebut sebelum perpindahan selesai.
37. 5 dan 3.
38. $101_2+011_2=1000_2$, yaitu 8.
39. Tidak. Urutan simbol merupakan bagian identitas string.
40. Posisi fisik, urutan waktu, atau hubungan alamat/akses.
41. Operasi pada digit berikutnya dapat memakai hasil yang tidak lengkap jika carry belum tersedia pada saat diperlukan.
42. Tidak. Sinkronisasi berarti organisasi hubungan waktu yang diperlukan; jam global hanyalah salah satu kemungkinan realisasi.
43. 0.
44. $0\to1\to1\to0$.
45. Tujuan memberi 14, desain memberi 9.
46. Tujuan perancang, blueprint atau desain nyata, perangkat yang dibuat, tujuan pemberi program atau konfigurasi, serta tujuan pengguna.
47. Tidak. Perangkat mungkin menghitung 3 secara tepat. Masukan yang diberikan tidak sesuai tujuan pengguna.
48. Jumlah hasil pembulatan satu per satu adalah 0, sedangkan pembulatan setelah penjumlahan adalah 1.
49. Urutan acak mungkin kebetulan berisi nilai tertentu, tetapi belum ada aturan yang menjamin pemilihan nilai fungsi untuk masukan yang ditetapkan.
50. Hasil perkalian salah dapat berasal dari masukan, rancangan, konfigurasi, galat numerik, atau kegagalan komponen. Kita perlu memeriksa aliran informasi pada tingkat yang relevan.

## Evaluasi mandiri

Setiap soal bernilai 4 bila jawaban, perhitungan dan alasan tepat. Target penguasaan awal 32/40; soal 1, 3, 5, 7, dan 10 perlu alasan yang jelas.

1. Uraikan tugas mencari jumlah dari empat bilangan menjadi tiga operasi penjumlahan. Berikan dua kemungkinan organisasi komponen fisik yang merealisasikannya dan jelaskan mengapa analisis tugas belum menentukan organisasi mana yang nyata.
2. Untuk aturan pertukaran $(a,b)\mapsto(b,a)$, hitung tiga langkah dari $(0,1)$ dan jelaskan mengapa pembacaan nilai lama diperlukan.
3. Jika $A(x)=3x$ dan $B(x)=x+2$, hitung $B(A(2))$ serta $A(B(2))$. Apa arti perbedaan ini bagi diagram kotak dan penjelasan sistem?
4. Untuk satu tugas pemrosesan simbol sederhana, uraikan pertanyaan tugas, algoritma, dan implementasi menurut pembahasan Marr.
5. Bandingkan pendekatan fungsi melalui sejarah seleksi, niat, dan daya kausal. Jelaskan dengan contoh alat rusak mengapa definisi melalui kemampuan aktual saja perlu dilengkapi.
6. Dua token dibuat sebagai tipe penyimpan data yang sama. Salah satu gagal mempertahankan data saat kondisi operasi sah terpenuhi. Jelaskan informasi apa yang diperlukan untuk membedakan kerusakan token, cacat rancangan, dan kesalahan penggunaan.
7. Berikan contoh pembawa dua digit dengan keadaan fisik berupa interval. Jelaskan bagaimana pengelompokan, kondisi waktu pembacaan, dan organisasi operasi menentukan apakah pembawa benar-benar dapat diproses sebagai digit.
8. Hitung $110_2+101_2$, jelaskan tiap carry dan mengapa urutan serta waktu penyampaian carry penting.
9. Urutan operasi ideal memberi fungsi $f(x)=2x+1$, sedangkan program yang terpasang memberi $g(x)=2(x+1)$. Bandingkan hasil untuk $x=3$. Apakah hasil tersebut membuktikan kegagalan perangkat?
10. Jelaskan mengapa sebuah sumber bit acak tidak dengan sendirinya menjadi mesin yang menghitung fungsi tertentu. Kemudian jelaskan bagaimana bit acak masih dapat menjadi masukan bagi algoritma yang memiliki aturan terdefinisi.

## Pembahasan evaluasi

**1.** Salah satu analisis tugas adalah:

```math
t_1=a+b,\qquad t_2=t_1+c,\qquad t_3=t_2+d.
```

Organisasi pertama menggunakan tiga penjumlah yang saling terhubung. Organisasi kedua menggunakan satu penjumlah berulang, bersama penyimpan hasil antara. Keduanya dapat memenuhi persamaan, tetapi analisis tugas belum menentukan struktur mana yang terdapat pada alat nyata. Diperlukan pengamatan atau bukti implementasi.

**2.** Jejak keadaan:

```math
(0,1)\to(1,0)\to(0,1)\to(1,0).
```

Kedua nilai baru bergantung pada nilai lama. Jika salah satu nilai lama ditimpa sebelum digunakan oleh operasi yang lain, isi yang dibutuhkan bagi pertukaran dapat hilang. Mekanisme harus menyediakan penyimpanan sementara atau organisasi perubahan lain yang menjaga data lama.

**3.** Hitung urutan pertama:

```math
B(A(2))=B(6)=8.
```

Urutan kedua:

```math
A(B(2))=A(4)=12.
```

Komposisi tidak dapat ditukar secara umum. Karena itu panah hubungan dalam diagram mengandung syarat nyata bagi urutan operasi. Daftar kotak yang sama tidak cukup bila organisasi penghubungnya berbeda.

**4.** Contoh membalik string. Tugasnya adalah menghasilkan urutan simbol terbalik. Algoritmanya dapat membaca posisi dari belakang ke depan dan menyalin simbol ke urutan baru. Implementasinya membutuhkan pembawa simbol, akses posisi, tempat penyimpan hasil, dan organisasi pengendalian yang memastikan urutan tersebut. Pilihan implementasi dapat membatasi representasi atau prosedur, sementara prosedur menuntut kemampuan implementasi tertentu.

**5.** Penjelasan historis menekankan riwayat pemilihan atau reproduksi ciri; penjelasan berbasis niat menekankan tujuan perancang/pengguna; penjelasan daya kausal memeriksa kemampuan mekanisme dalam konteks. Alat tulis yang kehabisan tinta tidak mampu menghasilkan tanda saat ini, tetapi tetap termasuk tipe artefak yang berfungsi mencatat. Penjelasan hanya melalui kemampuan aktual token itu tidak cukup untuk membedakan tidak punya fungsi dari gagal memenuhi fungsi.

**6.** Periksa spesifikasi dan rentang operasi, rancangan tipe, ciri serta hasil token sehat, konfigurasi, masukan aktual, dan kondisi token yang gagal. Jika desain benar dan token tertentu menyimpang setelah dipakai, kegagalan token menjadi dugaan yang layak; jika desain tidak dapat memenuhi spesifikasi, masalahnya rancangan; jika perintah yang diberikan bukan operasi penahanan, bisa jadi hasilnya benar bagi perintah tetapi salah bagi tujuan pengguna. Satu hasil salah belum menetapkan sebab.

**7.** Misalkan kode 0 direalisasikan dalam interval $[0,1]$ dan 1 dalam $[3,4]$. Mekanisme pembaca harus memperlakukan variasi dalam kelas yang sama secara konsisten dan membedakan dua kelas bila aturan membutuhkannya. Nilai sementara di luar kedua kelas tidak boleh selalu dianggap digit sah. Tentukan kondisi kapan keadaan dibaca, kapan hasil tersedia, dan bagaimana operasi berikutnya menerima hasil tersebut.

**8.** Mulai dari kanan. $0+1=1$ sehingga tulis 1 tanpa carry. Kolom berikutnya $1+0=1$ tanpa carry. Kolom terakhir $1+1=10_2$ sehingga tulis 0 dan simpan carry 1 di depan.

```math
110_2+101_2=1011_2.
```

Pemeriksaan desimal: $6+5=11$. Urutan digit menentukan bobot posisi, dan carry harus tiba pada bagian yang bertanggung jawab memproses posisi berikutnya.

**9.** Tugas ideal memberi:

```math
f(3)=2(3)+1=7.
```

Program yang terpasang memberi:

```math
g(3)=2(3+1)=8.
```

Jika perangkat menjalankan program yang terpasang dengan benar, perbedaan ini dapat berasal dari spesifikasi atau pemilihan program. Hasil 8 tidak membuktikan perangkat fisik rusak.

**10.** Pembangkit acak dapat menghasilkan berbagai string tanpa dengan sendirinya menentukan nilai fungsi untuk sebuah masukan yang dipilih. Sebaliknya, algoritma probabilistik dapat menerima bit acak sebagai masukan tambahan, lalu menjalankan aturan yang jelas. Misalnya aturan mengeluarkan satu dari dua nilai berdasarkan satu bit acak mempunyai transformasi yang ditentukan, walaupun nilai yang terpilih mempunyai distribusi peluang. Sumber keacakan dan mekanisme perhitungan perlu dibedakan.

## Rujukan dan batas cakupan

- K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, ISBN 978-0-19-965885-5, [penerbit](https://academic.oup.com/book/27745). PDF yang diberikan pengguna, Bab 5 hlm. 74–99 (sketsa mekanisme, analisis tugas, keadaan internal, boxology, Marr, integrasi); Bab 6 hlm. 100–117 (fungsi teleologis dan pembanding, kondisi normal, fungsi tipe/token, artefak dan tujuan); Bab 7 hlm. 118–151 (komputasi generik, medium independence, digit/string dan organisasi, instruksi, fungsi luas, enam desiderata serta miskomputasi).
- K2 David J. Chalmers, *On Implementing a Computation*, Minds and Machines 4, hlm. 391–402, DOI [10.1007/BF00974166](https://doi.org/10.1007/BF00974166), sebagai pembanding terkait struktur keadaan kombinatorial dan pemetaan kausal.

Contoh perbandingan nilai maksimum, pertukaran bit, komposisi kotak, artefak, klasifikasi galat, dan soal merupakan konstruksi pedagogis baru. Pemaparan teori fungsi dan kriteria mekanistis mengikuti pendirian K17 dengan batas yang disebutkan, bukan klaim konsensus filsafat.

Satuan digit tidak ditentukan dari satu hasil operasi saja; sinkronisasi tidak mensyaratkan satu jam global; dan pembahasan sumber acak K17 tidak dipakai untuk meniadakan algoritma probabilistik yang terdefinisi. Rincian primitive gates, organisasi komponen kompleks, arsitektur perangkat, dan klasifikasi lebih jauh disusun pada unit terkait.
