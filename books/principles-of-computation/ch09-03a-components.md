# Bab 9.3 A — Bagaimana komponen fisik membentuk mesin komputasi

Bayangkan dua kotak. Kotak pertama menerima dua sinyal dan menghasilkan satu sinyal. Kotak kedua menerima dua sinyal, tetapi hasilnya juga bergantung pada apa yang terjadi kemarin dalam urutan kerja mesin. Keduanya dapat menjadi bagian komputer.

Kita ingin mengetahui mengapa perbedaan kecil ini penting. Apakah dua buah gerbang cukup menjadi komputer? Apa yang membedakan memori dari pengolahan data? Bagaimana sinyal kontrol memungkinkan banyak bagian bekerja dalam urutan yang benar?

**Prasyarat.** Fungsi dan relasi pada Bab 2, logika dan invarian pada Bab 3, automata hingga pada Bab 4, serta kendaraan komputasi dan penjelasan mekanistik pada Bab 9 sebelumnya.

**Cakupan sumber.** K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, Bab 8–9, halaman cetak 152–175 (PDF 163–186). Seluruh isi rentang tersebut diperiksa. Bab ini membahas peran mekanistik komponen secara abstrak; desain transistor, rangkaian memori, antarmuka mesin nyata, dan pengkodean ISA terperinci menunggu domain arsitektur komputer. Contoh dan latihan di bawah dibuat khusus untuk naskah ini.

## PCO09.19 — Komponen primitif, kompatibilitas dan jenis digit

### Mulai dari peran

Komponen adalah bagian yang ikut membentuk suatu keseluruhan. Istilah ini berasal dari Latin *componere*, menyusun bersama. Primitif berasal dari Latin *primitivus*, yang pertama atau awal.

Dalam penjelasan komputasi, komponen primitif bukan bagian materi terkecil. Ia adalah bagian terkecil yang masih kita perlakukan sebagai pelaku operasi komputasi dalam penjelasan tertentu.

Misalnya, kita membangun model penjumlahan satu digit menggunakan kotak AND dan XOR. Di tingkat itu, masing-masing kotak adalah komponen komputasi primitif.

Teknisi dapat menjelaskan isi satu kotak dengan elemen fisik yang lebih kecil. Akan tetapi, penjelasan ini tidak harus memperlakukan setiap elemen sebagai komputasi digital tersendiri.

**Epistemologi.** Kata primitif menyatakan pilihan tingkat analisis yang bertanggung jawab terhadap kemampuan bagian nyata. Ia bukan fakta mutlak tentang ukuran atau jumlah atom.

### Jenis dan kejadian digit

Digit berasal dari Latin *digitus*, jari. Dalam konteks kita, digit ialah kendaraan diskret yang jenisnya dapat dibedakan oleh mekanisme. Sebuah kejadian atau token digit adalah perwujudan tertentu dari jenis itu.

Ambil himpunan jenis digit:

```math
D=\{0,1,2\}.
```

Misalkan perangkat mempunyai fungsi transformasi:

```math
f:D\to D,\qquad f(d)=(d+1)\bmod 3.
```

Perangkat dapat menerima tiga jenis sinyal yang berbeda. Ia tidak memerlukan tulisan angka yang terlihat.

Hasil yang harus dicapai:

| Jenis masukan | Jenis keluaran |
| --- | --- |
| 0 | 1 |
| 1 | 2 |
| 2 | 0 |

Ada tiga transisi. Jika semua kondisi kerja terpenuhi, mekanisme mesti membedakan ketiga jenis masukan dan menghasilkan tipe keluaran yang benar.

**Contoh.** Kita dapat merancang dua perangkat yang memenuhi tabel itu, satu memakai tingkat tegangan, yang lain memakai posisi mekanik. Kemampuan komputasi abstrak dapat sama, meskipun cara fisik mencapai kemampuan itu berbeda.

**Noncontoh.** Sebuah benda kebetulan melewati tiga posisi menurut urutan ini satu kali. Catatan posisi itu saja belum menunjukkan bahwa fungsi benda adalah menjalankan tabel tadi.

### Model deterministik dan model stokastik

Deterministik berasal dari Latin *determinare*, membatasi atau menetapkan. Suatu pemetaan deterministik menetapkan satu keluaran dari setiap masukan dan keadaan yang relevan.

Contohnya, setiap kali perangkat sehat menerima jenis digit 2, tabel $f$ mengharuskan keluaran 0.

Stokastik berasal dari Yunani *stokhastikos*, berkaitan dengan menaksir atau membidik. Kita memakai kata ini untuk model yang memberikan distribusi peluang pada hasil yang mungkin, bukan satu keluaran pasti.

Misalkan kotak lain menerima bit $x\in\{0,1\}$. Aturannya adalah:

```math
P(Y=x\mid X=x)=\frac34,\qquad
P(Y=1-x\mid X=x)=\frac14.
```

Baris peluang untuk setiap masukan berjumlah satu:

```math
\frac34+\frac14=1.
```

Jika peluang ini adalah bagian dari fungsi yang memang dirancang, hasil berbeda dari masukan tidak otomatis merupakan kerusakan. Sebaliknya, jika kotak semula dirancang sebagai identitas deterministik, peluang pembalikan ini dapat menjadi model kegagalan.

Perhatikan bedanya deskripsi probabilitas dengan norma fungsi. Data peluang saja tidak memberi tahu mana yang benar.

### Kompatibilitas tidak berarti kesamaan tabel

Kompatibilitas berasal dari Latin *compatibilis*, dapat hidup bersama. Dua komponen kompatibel di sini jika hubungan fisik keluarannya dan masukannya memenuhi syarat sehingga komposisi fungsi benar-benar berlangsung.

Pertimbangkan dua perangkat A dan B yang masing-masing diwujudkan dengan jenis kendaraan berbeda. A mengeluarkan simbol abstrak 0 atau 1 sebagai posisi mekanis. B menerima 0 atau 1 melalui perbedaan tegangan.

Keduanya mungkin memiliki tabel kebenaran yang sama. Namun, menyatukan kedua kotak tanpa penghubung penerjemah tidak otomatis menghasilkan perhitungan.

Kita dapat menggambarkan kondisi pemetaan antarmuka. Misalkan $R_A$ mengklasifikasikan keluaran fisik A sebagai jenis digit, sedangkan $R_B$ mengklasifikasikan masukan fisik B. Perangkat penghubung $h$ harus memenuhi:

```math
R_B(h(v))=R_A(v).
```

Persamaan ini harus berlaku untuk setiap keluaran fisik $v$ dalam kondisi kerja A yang relevan.

**Langkah 1.** A menghasilkan sebuah token fisik $v$.

**Langkah 2.** Penghubung mengubahnya menjadi token $h(v)$ yang diterima B.

**Langkah 3.** B mengklasifikasikan token itu sebagai jenis digit yang sama.

Baru sesudah syarat ini dipastikan kita berhak menyederhanakan hubungan A–B menjadi komposisi fungsi abstrak.

### Gerbang fisik dan operator logis

Gerbang logika adalah komponen nyata yang menghasilkan jenis keluaran menurut aturan tertentu. Operator logis, sebaliknya, adalah bagian dari bahasa formal.

Operator negasi $\neg$ tidak memiliki suhu, tegangan, atau daya. Perangkat NOT memilikinya.

Jika kita menentukan pengkodean yang tepat, perilaku komputasi perangkat NOT dapat dinyatakan melalui operator negasi. Tetapi simbol negasi tidak membuktikan bahwa perangkat ini berfungsi dengan benar.

**Sumber.** K17, Bab 8 §§1–2, hlm. 152–157: primitif relatif terhadap dekomposisi, jenis kendaraan, fungsi input-output dan kompatibilitas. Penjelasan dan pemeriksaan penghubung di atas adalah konstruksi pedagogis baru.

## PCO09.20 — Komputasi komponen, fungsi dan kegagalan

### Fungsi matematis dan fungsi komponen

Kata fungsi berasal dari Latin *functio*, pelaksanaan. Ia mempunyai dua makna yang harus kita jaga agar tidak bercampur.

Fungsi matematis menentukan nilai keluaran untuk masukan tertentu.

Fungsi suatu komponen, dalam penjelasan mekanistik, menyatakan peran yang seharusnya dilaksanakan oleh bagian itu dalam keadaan relevan.

Sebuah gerbang inverter yang rusak dapat menghasilkan identitas. Jika kita hanya mencatat keluaran aktual, kita memperoleh tabel identitas. Namun, tabel aktual bukan alasan untuk menyimpulkan bahwa peran inverter telah berubah.

```math
f_{\mathrm{hendak}}(x)=1-x.
```

```math
f_{\mathrm{aktual}}(x)=x.
```

Untuk $x=0$, keluaran yang hendak dicapai adalah 1, tetapi keluaran aktual adalah 0. Perbedaannya menunjukkan kegagalan relatif terhadap spesifikasi.

Norma fungsi tidak berarti perangkat memiliki pikiran atau kehendak. Ia memberi dasar untuk membedakan keberhasilan dari kegagalan.

### Kondisi ceteris paribus

Frasa Latin *ceteris paribus* berarti hal lain tetap sama. Dalam penjelasan teknis, kita sering mengandaikan komponen berada dalam rentang kondisi kerja yang relevan.

Jangan mengubah pengandaian ini menjadi alasan untuk mengabaikan kerusakan. Sebutkan keadaan yang dikecualikan dan cara memeriksanya.

Contoh pengujian inverter:

- Tetapkan dua jenis masukan yang dapat diterima.
- Tetapkan kondisi penyediaan energi dan waktu pengamatan.
- Berikan masukan 0 dan 1.
- Bandingkan setiap hasil dengan spesifikasi.
- Jika terdapat perbedaan, telusuri apakah kegagalan berasal dari komponen, perantara, atau asumsi pengujian.

Ini adalah rencana pemeriksaan, bukan laporan bahwa sebuah eksperimen telah dilakukan.

### Kegagalan bagian tidak selalu kegagalan seluruh sistem

Redundansi berasal dari Latin *redundare*, melimpah. Dalam sistem, redundansi berarti terdapat bagian atau jalur tambahan yang memungkinkan fungsi tetap berjalan ketika kondisi tertentu gagal.

Misalkan tiga kotak identik dimaksudkan menghasilkan bit $x$. Satu kotak gagal dan menghasilkan $1-x$.

Tentukan aturan mayoritas:

```math
M(a,b,c)=(a\land b)\lor(a\land c)\lor(b\land c).
```

Untuk $x=0$, keluaran tiga kotak bisa menjadi $(0,0,1)$.

Tidak ada pasangan yang seluruhnya 1, maka:

```math
M(0,0,1)=0.
```

Untuk $x=1$, keluaran bisa menjadi $(1,1,0)$.

Satu pasangan pertama seluruhnya 1, sehingga:

```math
M(1,1,0)=1.
```

Maka sistem pemilih dapat mempertahankan keluaran benar meski satu bagian salah, **jika** dua bagian lain benar dan pemilih berfungsi sesuai spesifikasi.

Jika dua bagian salah, tidak ada jaminan tersebut. Begitu juga jika pemilih sendiri gagal.

Ini contoh logis toleransi kegagalan, bukan klaim mengenai tingkat keandalan suatu perangkat nyata.

### Apakah peran primitif harus menjadi langkah program?

Pertimbangkan fungsi XOR satu bit:

```math
x\oplus y=
\begin{cases}
1,&x\ne y,\\
0,&x=y.
\end{cases}
```

Gerbang XOR dapat menjadi bagian dari operasi yang lebih besar. Tetapi satu kejadian XOR dalam rangkaian tidak harus sama dengan satu instruksi yang dilihat pemrogram.

Beberapa gerbang mungkin bekerja bersama dalam satu tahap. Satu operasi bagian mungkin hanya melakukan sebagian dari langkah program.

Piccinini membedakan pandangan ini dari analisis Robert Cummins. Pada pembacaan Piccinini, ada tiga pokok perbedaan:

1. Peran komponen tidak hanya dinyatakan sebagai hukum fisika yang selalu menghasilkan fungsi tertentu; kemungkinan salah fungsi perlu diperhitungkan.
2. Operasi bagian tidak harus identik dengan satu langkah program keseluruhan.
3. Kita dapat mengatribusikan komputasi pada komponen tanpa mengharuskannya menjalankan program tersendiri.

Ini adalah perdebatan konseptual mengenai penjelasan, bukan teorema bahwa semua peneliti harus memilih definisi yang sama.

**Contoh.** Perangkat sederhana yang hanya mengikuti tabel tetap dapat mengolah kendaraan digital. Ia tidak mesti mempunyai daftar instruksi yang dapat diganti.

**Noncontoh.** Dua gerbang berdekatan secara fisik tanpa hubungan teratur belum menjadi subsistem komputasi yang bergabung. Fungsi keseluruhan membutuhkan organisasi dan kondisi interaksi.

**Sumber.** K17, Bab 8 §3, hlm. 157–159; pembahasan kerusakan sesuai konteks fungsi juga bersambung dari Bab 7. Latihan dan model mayoritas di sini merupakan contoh independen.

## PCO09.21 — Komponen pendukung, sinkronisasi dan isolasi

### Bagian penting yang tidak mengolah data

Sebuah meja dapat menopang perangkat pengolah data tanpa menjalankan operasi atas digit. Sumber energi membuat rangkaian bekerja tetapi bukan karena ia menghitung operand.

Dalam kerangka Piccinini, unsur di dalam mekanisme komputasi tidak semuanya memiliki komputasi sebagai fungsi utama.

Perhatikan empat peran yang mungkin muncul:

- Menyediakan energi.
- Menyampaikan sinyal.
- Menentukan kapan bagian lain memperbarui keadaan.
- Mengurangi gangguan dari lingkungan.

Keterlibatan kausal tidak identik dengan fungsi komputasi. Kita harus memperhatikan peran bagian dalam organisasi keseluruhan.

### Jam dan stabilisasi

Istilah sinkron berasal dari Yunani *syn* (bersama) dan *khronos* (waktu). Sinkronisasi mengatur kegiatan menurut hubungan waktu yang terkoordinasi.

Bayangkan perangkat dengan keadaan $q_t$. Pada saat $t$, ia menerima masukan $x_t$ dan menghasilkan keadaan berikutnya:

```math
q_{t+1}=F(q_t,x_t).
```

Dalam model matematis, kita dapat menentukan bahwa seluruh pembaruan terjadi serentak. Dalam mekanisme nyata, sinyal membutuhkan waktu untuk mencapai dan memengaruhi bagian lain.

Misalkan sebuah rancangan hipotetis mempunyai tiga tahap serial dengan batas waktu penyelesaian 2, 4, dan 3 satuan waktu. Jika tidak ada tumpang tindih, total batasnya adalah:

```math
T_{\mathrm{jalur}}=2+4+3=9.
```

Andaikan diperlukan satu satuan tambahan sebagai batas pengamanan abstrak:

```math
T_{\mathrm{periode}}\ge 9+1=10.
```

Dalam model ini, periode 8 tidak memenuhi batas yang diminta. Periode 12 memenuhi ketidaksamaan tersebut.

Ini perhitungan model penjadwalan sederhana, **bukan** aturan lengkap untuk merancang sinyal jam perangkat elektronik. Analisis fisik perlu mempertimbangkan syarat waktu dan karakteristik perangkat yang tidak kita pelajari di sini.

### Jejak dua register

Register berasal dari Latin *registrum*, daftar pencatatan. Untuk sekarang, register adalah bagian model yang menyimpan keadaan sementara.

Dua register $a$ dan $b$ bertukar isi pada setiap langkah:

```math
a_{t+1}=b_t,\qquad b_{t+1}=a_t.
```

Mulai dari $(a_0,b_0)=(1,4)$.

Jika pembaruan serentak, langkah pertama membaca kedua nilai lama. Maka:

```math
(a_1,b_1)=(4,1).
```

Langkah kedua memberi kembali:

```math
(a_2,b_2)=(1,4).
```

Sekarang ganti dengan dua penulisan berurutan tanpa salinan nilai lama.

**Langkah 1.** Tulis $a\gets b$, sehingga $a=4$.

**Langkah 2.** Tulis $b\gets a$, sehingga $b=4$.

Keadaan menjadi $(4,4)$. Ini bukan pertukaran.

Contoh ini menunjukkan mengapa urutan membaca dan menulis merupakan bagian spesifikasi, bukan urusan kosmetik.

### Sinyal dari luar

Asinkron berarti tidak harus mengikuti hubungan waktu yang ditetapkan oleh mekanisme penerima. Masukan dari luar mungkin datang pada saat yang tidak dapat dianggap selalu bertepatan dengan pembaruan.

Komponen sinkronisasi menyesuaikan penyampaian masukan terhadap mekanisme penerima. Pada tingkat ini, kita tidak menetapkan desain elektronik tertentu.

Misalkan sistem hanya menerima pesan pada awal setiap interval dan menyimpan pesan yang belum diolah. Pesan yang tiba setelah awal interval harus mempunyai aturan: menunggu, ditolak secara eksplisit, atau diolah melalui mekanisme lain yang benar.

Jika semua aturan itu tidak ditentukan, jejak mesin tidak cukup untuk menyimpulkan apakah pesan terlambat pernah dilayani.

### Isolasi dan batas model

Isolasi berasal dari Latin *insula*, pulau, melalui istilah yang berarti memisahkan atau membuat terpisah. Isolasi tidak berarti memutus semua interaksi dengan lingkungan.

Mekanisme komputasi harus menerima masukan dan energi serta mungkin menghasilkan keluaran. Isolasi berarti mempertahankan kondisi relevan dengan membatasi pengaruh lingkungan yang tidak dikehendaki.

Sebagai ilustrasi, perangkat digital mungkin membedakan dua jenis kendaraan dengan aman selama gangguan tetap di bawah batas tertentu. Di luar batas itu, pemetaan tipe kendaraan perlu ditinjau kembali. Kita tidak boleh menganggap tabel logika selalu mewakili keadaan fisik.

**Epistemologi.** Model transisi membuktikan sifat sistem berdasarkan aturan pembaruan yang diasumsikan. Pengamatan fisik diperlukan untuk memastikan mekanisme memenuhi aturan itu.

**Sumber.** K17, Bab 8 §§4–5, hlm. 159–161. Contoh pertukaran dan batas waktu adalah ilustrasi konseptual, bukan desain atau pengukuran perangkat.

## PCO09.22 — Komposisi kombinasional dan universalitas Boolean

### Apa itu kombinasional?

Komponen kombinasional memiliki keluaran yang ditentukan oleh masukan pada saat evaluasi, tanpa memerlukan ingatan atas langkah sebelumnya. Istilah kombinasional merujuk pada gabungan operasi.

Untuk model ideal deterministik, fungsi dapat ditulis:

```math
C:\{0,1\}^n\to\{0,1\}^m.
```

Bilangan $n$ adalah jumlah bit masukan, sedangkan $m$ adalah jumlah bit keluaran. Ini bukan pernyataan bahwa delay fisik bernilai nol. Kita mengamati keluaran setelah kondisi evaluasi terpenuhi.

### Dari fungsi bagian ke fungsi keseluruhan

Misalkan bagian P menghitung XOR dua bit. Bagian Q menghitung AND dari keluaran P dengan masukan ketiga.

```math
p=x\oplus y.
```

```math
r=p\land z.
```

Dengan mengganti $p$:

```math
r=(x\oplus y)\land z.
```

Jika $(x,y,z)=(1,0,1)$, tahap P memberi 1. Tahap Q menerima 1 dan 1, sehingga memberi 1.

Untuk $(1,1,1)$, tahap P memberi 0. Maka tahap Q memberi 0.

Dekomposisi ini sah bila komponen dan penghubung aktual memang menjalankan fungsi yang dispesifikasikan.

### Bukti bahwa AND dan NOT cukup

Universalitas Boolean berarti sekumpulan operasi dapat membentuk setiap fungsi Boolean berhingga. Kata universal berakar pada Latin *universalis*, meliputi keseluruhan.

Kita buktikan kecukupan himpunan $\{\land,\neg\}$. Pertama, gunakan hukum De Morgan:

```math
x\lor y=\neg(\neg x\land\neg y).
```

Jadi, OR dapat dibangun dari AND dan NOT.

Sekarang ambil fungsi Boolean $f$ dengan $n\ge 1$ bit masukan. Untuk setiap tuple $u$ yang memenuhi $f(u)=1$, buat suku yang benar hanya pada tuple $u$.

Misalkan $u=(0,1,0)$. Sukunya adalah:

```math
m_u(x_1,x_2,x_3)=\neg x_1\land x_2\land\neg x_3.
```

Jika tuple berbeda setidaknya pada satu posisi, satu literal bernilai salah. Maka konjungsi bernilai 0.

Buat OR dari seluruh suku yang sesuai dengan baris keluaran 1:

```math
f(x)=\bigvee_{u:f(u)=1}m_u(x).
```

Untuk masukan yang berkeluaran 1, satu suku cocok. Untuk masukan yang berkeluaran 0, tidak ada suku cocok.

Fungsi konstan 0 dan 1 dapat dinyatakan melalui satu variabel:

```math
0=x_1\land\neg x_1,\qquad
1=\neg(x_1\land\neg x_1).
```

Karena kita sudah memiliki AND, NOT, dan cara menyatakan OR, semua fungsi Boolean dengan jumlah masukan positif dapat dibentuk. Jika fungsi tanpa masukan diizinkan, konstanta perlu tersedia secara eksplisit.

Bukti analog untuk OR dan NOT menggunakan:

```math
x\land y=\neg(\neg x\lor\neg y).
```

**Batas.** Universalitas ini berlaku bagi pembentukan fungsi Boolean berhingga. Ia tidak menyatakan satu rangkaian kombinasional tetap mempunyai memori atau dapat mengolah string dengan panjang sebarang seperti mesin Turing universal.

### Penjumlah satu bit

Penjumlah setengah menerima dua bit $x,y$. Ia mengembalikan bit jumlah $s$ dan bit bawaan $c$.

```math
s=x\oplus y,\qquad c=x\land y.
```

Hubungan aritmetisnya adalah:

```math
x+y=s+2c.
```

Periksa empat masukan:

| $x$ | $y$ | $s$ | $c$ | $s+2c$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 2 |

Penjumlah penuh menerima bit bawaan sebelumnya $k$. Susun dua penjumlah setengah:

```math
p=x\oplus y,\qquad c_1=x\land y.
```

```math
s=p\oplus k,\qquad c_2=p\land k.
```

```math
c=c_1\lor c_2.
```

Mengapa $c_1$ dan $c_2$ tidak sekaligus 1? Jika $c_1=1$, maka $x=y=1$, sehingga $p=0$ dan $c_2=0$.

Dengan demikian, $c=c_1+c_2$ ketika bit ditafsirkan sebagai bilangan bulat. Dua identitas penjumlah setengah memberikan:

```math
x+y=p+2c_1.
```

```math
p+k=s+2c_2.
```

Substitusikan persamaan kedua ke yang pertama:

```math
x+y+k=s+2(c_1+c_2)=s+2c.
```

Ini membuktikan penjumlah penuh sesuai interpretasi aritmetis untuk semua delapan masukan.

### Urutan digit dan penjumlahan banyak posisi

Anggap posisi nol adalah posisi bernilai paling rendah. Untuk kata $n$ bit, kita mempunyai digit $x_i,y_i$ dengan $0\le i<n$.

Penjumlah penuh pada posisi $i$ memenuhi:

```math
x_i+y_i+c_i=s_i+2c_{i+1}.
```

Kalikan dengan bobot $2^i$ dan jumlahkan:

```math
\sum_{i=0}^{n-1}2^i(x_i+y_i+c_i)
=\sum_{i=0}^{n-1}2^i(s_i+2c_{i+1}).
```

Keluaran bawaan pada suatu posisi menjadi masukan bawaan posisi berikutnya. Suku-suku itu saling hapus dari kedua ruas kecuali bawaan awal dan akhir.

```math
X+Y+c_0=S+2^n c_n.
```

Untuk $c_0=0$, kata keluaran $S$ mewakili jumlah dengan mengabaikan bagian yang melebihi $n$ bit, sedangkan $c_n$ menyimpan bit bawaan terakhir.

**Contoh.** Lebar empat bit dan $X=11$, $Y=6$:

```math
X+Y=17=1+16.
```

Maka $S=1$ dan $c_4=1$. Empat digit keluaran bukan jumlah bulat penuh jika nilai bawaan akhir dibuang.

### ALU sebagai fungsi terpilih

ALU adalah *arithmetic logic unit*, satuan aritmetika dan logika. ALU pada tingkat pembahasan kita adalah keluarga fungsi yang dipilih melalui masukan kontrol.

Misalkan pilihan kontrol $k\in\{0,1\}$.

```math
A(k,x,y)=
\begin{cases}
x\land y,&k=0,\\
x\oplus y,&k=1.
\end{cases}
```

Pasangan data yang sama dapat menghasilkan nilai berbeda jika kontrol berubah.

Data dan kontrol dapat sama-sama berbentuk bit. Perbedaan peran ditentukan oleh posisi masukan dan organisasi perangkat, bukan oleh bentuk matematis bit semata.

**Sumber.** K17, Bab 9 §§1–3, hlm. 162–166. Bukti bentuk disjungtif, penjumlahan berbobot dan ALU dua operasi dibangun untuk pelajaran ini. Implementasi listrik tidak dibahas.


## PCO09.23 — Mesin sekuensial dan batas domain

### Mengingat masa lalu

Sekuensial berasal dari Latin *sequi*, mengikuti. Mesin sekuensial mempunyai keadaan internal yang memungkinkan hasil sekarang dipengaruhi oleh kegiatan sebelumnya.

Misalkan himpunan keadaan adalah $Q$, himpunan masukan $I$, dan himpunan keluaran $O$, semuanya berhingga.

Mesin yang dimodelkan di bawah mempunyai dua fungsi:

```math
\delta:Q\times I\to Q,
\qquad
\lambda:Q\times I\to O.
```

Pada langkah $t$ dengan keadaan $q_t$ dan masukan $x_t$:

```math
y_t=\lambda(q_t,x_t).
```

```math
q_{t+1}=\delta(q_t,x_t).
```

Ini model keluaran Mealy: keluaran boleh bergantung pada keadaan dan masukan. Model Moore menetapkan keluaran berdasarkan keadaan saja. Pemilihan model harus disertai konvensi waktu keluaran yang jelas.

### Contoh paritas kumulatif

Paritas berasal dari Latin *paritas*, kesamaan. Dalam konteks bit, kita memakai paritas untuk membedakan jumlah bit 1 yang genap dari yang ganjil.

Definisikan $Q=I=O=\{0,1\}$. Aturan mesin:

```math
\delta(q,x)=q\oplus x,\qquad
\lambda(q,x)=q\oplus x.
```

Keadaan awal $q_0=0$ berarti belum melihat bit 1.

Masukan berurutan adalah $1,1,0,1$. Susun jejak:

| Langkah | Keadaan lama | Masukan | Keluaran | Keadaan baru |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 1 | 1 | 1 |

Invariannya ialah keadaan menyimpan paritas dari bit yang sudah diproses.

**Basis.** Sebelum masukan pertama, jumlah bit 1 adalah nol. Keadaan 0 benar.

**Langkah induksi.** Andaikan $q_t$ merupakan paritas dari $t$ masukan pertama. Jika $x_t=0$, paritas tidak berubah. Jika $x_t=1$, paritas berbalik.

Kedua kasus ditangani oleh XOR, sehingga:

```math
q_{t+1}=q_t\oplus x_t.
```

Dengan induksi, invarian berlaku untuk setiap awalan berhingga.

### Mengapa kombinasional saja tidak cukup?

Perhatikan dua riwayat. Riwayat pertama hanya mempunyai bit 0. Riwayat kedua mempunyai bit 1.

Keadaan sekarang masing-masing adalah 0 dan 1. Jika masukan selanjutnya sama-sama 0, keluaran sekuensial masing-masing 0 dan 1.

Tidak terdapat fungsi tunggal $g:\{0,1\}\to\{0,1\}$ yang memenuhi:

```math
g(0)=0\quad\text{dan}\quad g(0)=1.
```

Maka komponen kombinasional yang hanya melihat satu bit masukan sekarang tidak dapat menghasilkan perilaku riwayat tersebut. Akan tetapi, fungsi kombinasional dapat membantu membangun mesin jika keadaan tersedia sebagai masukan tambahan dan elemen memori menyimpan hasil pembaruan.

### Operasi beberapa langkah dengan lebar tetap

Misalkan kita ingin menghitung $a\times b$ untuk $0\le a,b\le 7$. Kita bisa memanfaatkan penjumlahan berulang.

Sediakan tiga nilai internal: penjumlah $s$, penghitung $j$, dan operand $a$ yang tetap. Selama $j<b$, lakukan:

```math
s\gets s+a,\qquad j\gets j+1.
```

Mulai dari $s=0$ dan $j=0$.

Invarian pada awal iterasi:

```math
s=ja.
```

Setelah sebuah penambahan:

```math
s'=s+a=ja+a=(j+1)a.
```

Karena $j'=j+1$, hubungan $s'=j'a$ tetap benar.

Besaran $b-j$ adalah bilangan bulat tidak negatif sebelum setiap iterasi. Ia berkurang satu setiap langkah. Ketika $j=b$, mesin berhenti dengan $s=ba$.

Perkalian terbesar adalah $7\times 7=49$. Karena enam bit merepresentasikan nilai 0 sampai 63, penyimpanan hasil enam bit cukup. Penghitung tiga bit juga cukup untuk nilai 0 sampai 7 bila penambahan terakhir tidak melewati target.

**Penting.** Kita menunjukkan satu prosedur sekuensial yang benar. Tidak benar menyimpulkan bahwa seluruh rancangan perkalian harus sekuensial. Fungsi perkalian pada masukan berlebar tetap juga dapat dinyatakan sebagai fungsi Boolean berhingga, meskipun biaya implementasinya berbeda.

Untuk pembagian dengan pengurangan berulang, syarat pembagi positif diperlukan. Misalkan $a=13$ dan $b=4$. Mulai dengan $q=0$, $r=13$. Kurangi $r$ dengan 4 dan tambah $q$ selama $r\ge4$.

Keadaannya berturut-turut:

```math
(q,r)=(0,13),(1,9),(2,5),(3,1).
```

Invarian:

```math
a=bq+r.
```

Saat berhenti, $0\le r<b$, sehingga $13=4\cdot3+1$. Pembagi nol harus berada di luar spesifikasi atau ditangani terpisah.

### Domain terbatas bukan algoritma atas seluruh bilangan

Domain berasal dari Latin *dominium*, wilayah kekuasaan. Domain fungsi adalah himpunan tempat masukan yang sah berada.

Satu penjumlah empat bit menerima pasangan bilangan antara 0 sampai 15. Ia memiliki:

```math
16\times16=256
```

pasangan masukan.

Bandingkan fungsi penjumlahan bilangan asli:

```math
A:\mathbb N\times\mathbb N\to\mathbb N,\qquad
A(x,y)=x+y.
```

Domain kedua tak berhingga.

Sebuah prosedur penjumlahan yang didefinisikan atas string representasi dengan panjang sebarang mempunyai lingkup berbeda dari rangkaian empat bit. Keduanya bisa mengikuti aturan terkait, tetapi tidak mempunyai domain identik.

Piccinini memakai pembedaan algoritma domain berhingga dan algoritma biasa untuk menjelaskan perbedaan kekuatan komponen. Pada halaman 169 terdapat frasa yang membingungkan karena menyisipkan *finite-domain* setelah menyebut algoritma biasa. Berdasarkan definisi pada halaman 167–168, maksud pembeda di bab ini adalah algoritma berdomain tak berhingga melawan yang terbatas, bukan menyamakan keduanya.

Ada dua batas yang tidak boleh dicampur:

- **Batas definisi.** Prosedur itu sendiri hanya didefinisikan untuk masukan ukuran tertentu.
- **Batas pelaksanaan.** Prosedur matematis didefinisikan lebih luas, tetapi mesin nyata mungkin kehabisan sumber daya untuk masukan tertentu.

Sebuah automata hingga biasa dapat membaca string dengan panjang sebarang secara abstrak, meskipun jumlah keadaannya tetap berhingga. Mesin Turing mempunyai jenis penyimpanan abstrak yang berbeda dan tidak dibatasi panjang tetap.

Demikian pula, prosedur tertanam yang diikuti otomatis tidak harus berupa daftar instruksi tersimpan. Pembedaan melaksanakan program dan mengikuti aturan perangkat tetap akan diperluas dalam bab klasifikasi mesin berikutnya.

**Sumber.** K17, Bab 9 §§4–6, hlm. 166–169, tentang keadaan, pengolahan beberapa siklus, dan batas domain.

## PCO09.24 — Memori, alamat, kontrol dan semantik instruksi

### Menyimpan bukan hal yang sama dengan menghitung

Memori berasal dari Latin *memoria*, ingatan. Dalam model mesin, memori membedakan sejumlah keadaan yang dapat dipertahankan dan diakses kembali.

Misalkan satu sel memori menyimpan bit $q$ dan menerima data $d$ serta sinyal tulis $w$.

```math
q'=
\begin{cases}
q,&w=0,\\
d,&w=1.
\end{cases}
```

Fungsi utamanya adalah mempertahankan atau memperbarui keadaan. Menurut klasifikasi Piccinini, peran penyimpanan ini tidak harus dikategorikan sebagai melakukan komputasi tersendiri, walaupun komponennya dapat dibangun dari gerbang komputasi dan transisinya dapat dimodelkan dengan fungsi matematis.

Jangan membaca kategori ini sebagai penolakan bahwa penyimpanan dapat memengaruhi perhitungan. Tanpa memori, mesin sekuensial tidak dapat mempertahankan keadaan antarlangkah.

### Alamat dan pemilih

Alamat berasal dari istilah yang menunjuk tempat atau tujuan. Alamat memori adalah kendaraan yang digunakan untuk memilih lokasi.

Bayangkan empat register, masing-masing berisi bilangan dari 0 sampai 15. Pemilih lokasi dapat menerima dua bit karena:

```math
2^2=4.
```

Tetapkan organisasi berikut.

| Alamat | Lokasi |
| --- | --- |
| 00 | $R_0$ |
| 01 | $R_1$ |
| 10 | $R_2$ |
| 11 | $R_3$ |

Dekoder dalam model ini mengubah alamat menjadi empat sinyal pilih, tepat satu bernilai 1.

Untuk alamat $a_1a_0$, definisikan:

```math
d_0=\neg a_1\land\neg a_0,\qquad
d_1=\neg a_1\land a_0.
```

```math
d_2=a_1\land\neg a_0,\qquad
d_3=a_1\land a_0.
```

Setiap pasangan bit menetapkan satu suku yang cocok. Dengan demikian, untuk setiap alamat yang sah, tepat satu sinyal pilih aktif.

Dekoder dibuat dari komponen yang mengolah logika. Namun, perannya dalam organisasi memori ialah memilih lokasi. Pemetaan balik dapat dilakukan oleh enkoder jika tepat satu sinyal aktif. Bila tidak ada atau terdapat lebih dari satu sinyal yang aktif, pemetaan balik perlu aturan khusus dan tidak otomatis valid.

Dalam arsitektur nyata, cara membaca, menulis, memilih, dan menghubungkan lokasi dapat lebih rumit. Di sini kita hanya memakai model fungsi.

### Datapath dan satuan kontrol

Datapath atau jalur data adalah organisasi bagian yang memindahkan dan mengolah data. Satuan kontrol memilih aktivitas yang harus dilakukan oleh bagian-bagian itu.

Kita buat mesin hipotetis sederhana dengan dua register $A$ dan $B$, memori instruksi, memori data, dan pencatat posisi instruksi $p$ (program counter). Kita tidak mendefinisikan format bit mesin nyata.

Daftar perintah simbolis yang dipakai:

- **MUAT**: salin nilai dari memori data ke register.
- **TAMBAH**: tambahkan dua operand dan simpan hasil.
- **SIMPAN**: salin isi register ke memori data.
- **CABANG-NOL**: jika isi register yang diperiksa nol, pilih posisi instruksi yang ditentukan; selain itu lanjutkan ke posisi berikutnya.
- **HENTI**: akhiri eksekusi.

Tiga perintah pertama membedakan pemindahan data dari transformasi data. Percabangan mengubah urutan pengambilan instruksi berdasarkan kondisi.

Satuan kontrol tidak harus mengerti apa yang diinginkan pengguna. Ia perlu memberikan sinyal yang cocok dengan perintah yang diterima dan keadaan tahap eksekusi.

### Jejak eksekusi abstrak

Tetapkan register $A=0$, $B=0$, pencatat posisi $p=0$, memori data $M[0]=6$, $M[1]=3$, dan $M[2]=0$.

Program:

| Posisi | Instruksi |
| --- | --- |
| 0 | MUAT A dari 0 |
| 1 | MUAT B dari 1 |
| 2 | TAMBAH A dengan B, simpan ke A |
| 3 | SIMPAN A ke 2 |
| 4 | HENTI |

Jejak keadaan sesudah setiap instruksi nonakhir:

| Instruksi selesai | $A$ | $B$ | $p$ | $M[2]$ |
| --- | --- | --- | --- | --- |
| 0 | 6 | 0 | 1 | 0 |
| 1 | 6 | 3 | 2 | 0 |
| 2 | 9 | 3 | 3 | 0 |
| 3 | 9 | 3 | 4 | 9 |

Bila register dapat menampung setidaknya 9 dan semua instruksi sah, hasilnya 9.

Untuk mulai memahami kegunaan kondisi, ganti instruksi posisi 2 dengan CABANG-NOL B menuju 4. Karena $B=3$, kondisi gagal dan posisi berikutnya adalah 3. Jika nilai dari $M[1]$ semula nol, mesin langsung menuju 4.

Tidak ada instruksi yang dikerjakan oleh penjelasan bahasa Indonesia di dalam mesin. Nama perintah di sini merupakan notasi bagi operasi abstrak. Di mesin nyata, aturan pengolahan harus dikaitkan dengan organisasi fisik dan format instruksi yang benar.

### Semantik internal dan eksternal

Semantik berasal dari Yunani *sēmantikos*, yang berkaitan dengan penandaan atau makna. Dalam pembahasan Piccinini, semantik internal menafsirkan instruksi dalam kaitannya dengan aktivitas komponen lain di dalam mekanisme.

Ambil string dua bit 10. Ia dapat berperan sebagai alamat lokasi 2 dalam tabel memori model kita. Dalam konteks lain, string itu dapat menjadi nilai bilangan dua atau menjadi kode pilihan operasi.

Jenis digit sama, tetapi fungsi yang ditimbulkan berbeda karena posisi dan penggunaan konteks berbeda.

**Semantik internal.** Kita menafsirkan kendaraan sebagai penunjuk suatu operasi, register, atau lokasi dalam organisasi mesin.

**Semantik eksternal.** Kita menafsirkan kendaraan sebagai sesuatu di luar mekanisme, misalnya jumlah buah atau suhu lingkungan.

Untuk membuktikan bahwa mesin hipotetis kita menghasilkan nilai 9, tidak perlu menetapkan apakah 9 mewakili sembilan buah atau sembilan kilogram. Akan tetapi, untuk menguji apakah aplikasi pengguna bekerja benar, tafsir eksternal bisa sangat penting.

Perbedaan tersebut mencegah kita mengira bahwa string yang tampak seperti kata tertentu mesti dipahami oleh mesin sebagaimana manusia memahami kata itu.

### Pembatasan dan koreksi

Model pemroses dapat mempunyai instruksi seragam atau bervariasi panjangnya. Hal yang penting di sini ialah mekanisme dapat membedakan bagian relevan dari masing-masing representasi menurut konvensi yang berlaku.

Uraian halaman 174 menggunakan format instruksi sederhana yang tetap. Jangan menjadikannya syarat universal bagi seluruh arsitektur.

Apakah suatu instruksi selesai dalam satu tahap atau beberapa tahap merupakan keputusan organisasi mesin. Kita tidak menyamakan langkah model dengan satu siklus fisik tanpa syarat tambahan.

Jika ada percobaan membaca lokasi yang tidak tersedia, penanganan perlu ditetapkan secara eksplisit. Misalnya, model boleh mempunyai keadaan gagal tanpa menulis data. Hal tersebut berbeda dari hasil aritmetis biasa.

**Sumber.** K17, Bab 9 §§7–13, hlm. 169–175: memori, pemilih, jalur data, kontrol, input-output, peran instruksi dan semantik internal. Semua contoh mesin dan format simbolis di bagian ini adalah konstruksi baru.


## Latihan bertahap

Kerjakan per kelompok. Untuk pertanyaan konseptual, jelaskan alasan dan syarat. Untuk pertanyaan dengan jejak mesin, catat keadaan sebelum dan sesudah pembaruan.

### A. Komponen primitif dan antarmuka

**1.** Di dalam model penjumlah, satu kotak XOR dianggap primitif. Seorang insinyur menguraikan isinya menjadi bagian fisik lebih kecil. Apakah kedua penjelasan ini bertentangan?

**2.** Untuk transformasi tiga jenis digit $f(d)=(2d+1)\bmod3$, tentukan tiga hasil.

**3.** Pada pemetaan $g(0)=1$, $g(1)=1$, $g(2)=0$, berapa banyak jenis keluaran yang berbeda? Apakah pemetaan itu dapat dibalik secara unik?

**4.** Perangkat menerima masukan jenis 0 atau 1. Peluang keluarannya 1 adalah $1/4$ jika masukan 0 dan $3/5$ jika masukan 1. Tentukan peluang keluaran 0 untuk tiap masukan.

**5.** A menghasilkan token $v$ yang diklasifikasikan sebagai 1. Penghubung $h$ memberi token yang oleh B diklasifikasikan sebagai 0. Syarat apa pada komposisi fungsi yang gagal?

**6.** A memetakan 0 ke 2 dan 1 ke 0. B mengenali jenis 0, 1, 2 dan memetakan 0 ke 1, 1 ke 1, dan 2 ke 0. Hitung $B(A(0))$ dan $B(A(1))$ dengan penghubung yang kompatibel.

**7.** Dua perangkat masing-masing mempunyai tabel AND, tetapi tidak dapat menyampaikan sinyal satu sama lain. Apakah persamaan AND membuktikan kompatibilitas fisik?

**8.** Bedakan satu bit abstrak yang bernilai 1, satu kejadian bit 1 pada perangkat, dan operator negasi.

### B. Norma fungsi dan kegagalan

**9.** Gerbang dirancang sebagai NOT, tetapi menghasilkan 1 pada kedua masukan. Pada masukan mana ia salah menurut spesifikasi?

**10.** Kotak dirancang menghasilkan bit sama dengan masukan. Pengujian berulang menunjukkan hasil kebalikan pada satu kejadian. Apa yang dapat disimpulkan dan apa yang belum diketahui?

**11.** Sebuah kotak memang dirancang untuk membalik bit dengan peluang $1/5$. Apakah satu hasil yang terbalik membuktikan cacat? Jelaskan.

**12.** Hitung $M(0,1,0)$ dan $M(1,0,1)$ untuk fungsi mayoritas tiga bit.

**13.** Tiga kotak dimaksudkan menghasilkan 1. Keluaran aktual $(0,0,1)$. Apa keluaran pemilih mayoritas sehat? Apakah satu-kegagalan-maksimal masih terpenuhi?

**14.** Pada sebuah program, satu instruksi penjumlahan dijalankan dengan banyak operasi gerbang. Mengapa pengamatan satu gerbang tidak dengan sendirinya mengidentifikasi langkah program?

**15.** Satu komponen terputus dari catu energi. Apakah tabel fungsi matematisnya berubah? Apa yang perlu diperiksa secara empiris?

**16.** Jelaskan mengapa kalkulator sederhana yang tidak menerima program baru tetap dapat menjadi mekanisme komputasi.

### C. Waktu dan dukungan

**17.** Tiga tahap model serial mempunyai batas waktu 3, 2, dan 5. Dengan pengamanan 2, tentukan periode minimal menurut asumsi contoh.

**18.** Dua jalur independen memiliki batas 7 dan 4. Kedua hasil harus tersedia sebelum pembaruan, dengan pengamanan 1. Dalam model paralel ini, berapa batas periode?

**19.** Untuk pertukaran serentak $a'=b$, $b'=a$ dari $(2,9)$, sebutkan tiga keadaan berikutnya.

**20.** Dari $(2,9)$, jalankan penugasan berurutan $a\gets b$, lalu $b\gets a$. Bandingkan dengan pertukaran.

**21.** Tetapkan aturan $a'=a+b$, $b'=b+1$ serentak, dengan awal $(0,1)$. Tentukan keadaan pada langkah 1, 2, 3.

**22.** Satu sinyal datang sesudah waktu pengambilan. Apakah aturan transisi yang membaca sinyal hanya pada awal langkah cukup untuk membuktikan sinyal pasti diproses kemudian?

**23.** Dalam model jalur serial, periode 9 sementara total batas penyelesaian dan pengamanan 12. Apakah rancangan memenuhi syarat model? Apakah ini merupakan hasil pengukuran fisik?

**24.** Beri contoh komponen penyokong serta satu cara kegagalannya dapat mengganggu komputasi tanpa komponen itu sendiri menghitung operand.

### D. Komposisi kombinasional

**25.** Tuliskan OR memakai AND dan NOT; periksa untuk $(0,1)$ dan $(0,0)$.

**26.** Fungsi $f$ dari dua bit bernilai 1 hanya pada $(0,1)$ dan $(1,1)$. Bentuk disjungsi suku yang sesuai, lalu sederhanakan.

**27.** Tuliskan ekspresi hanya dengan AND dan NOT yang bernilai 1 tepat pada $(x,y)=(1,0)$.

**28.** Untuk penjumlah setengah, carilah $(s,c)$ bagi $(x,y)=(0,0),(1,0),(1,1)$.

**29.** Untuk penjumlah penuh, carilah $(s,c)$ bagi $(1,0,1)$ dan $(1,1,1)$.

**30.** Dua angka $X=9$, $Y=8$ dijumlahkan pada lebar empat bit, tanpa bawaan awal. Gunakan identitas berbobot untuk menentukan $S,c_4$.

**31.** ALU model pada pelajaran menerima $k=0$ untuk AND dan $k=1$ untuk XOR. Hitung kedua pilihan saat $x=y=1$.

**32.** Apakah bukti universalitas AND dan NOT memungkinkan satu rangkaian dengan dua masukan menangani string arbitrer? Jelaskan perbedaan istilah universal.

### E. Keadaan sekuensial dan domain

**33.** Mesin paritas kumulatif dimulai di 0 dan menerima $0,1,0,1,1$. Tentukan jejak keadaan baru.

**34.** Mesin memiliki dua keadaan, 0 dan 1, dengan $\delta(q,x)=q\land x$ dan $\lambda(q,x)=q\land x$. Mulai dari 1, proses $1,0,1$. Apa keluarannya?

**35.** Apa perbedaan keluaran Mealy dan Moore dalam ketergantungan pada masukan?

**36.** Perkalian berulang $a=6$, $b=4$ dimulai dengan $(j,s)=(0,0)$. Tulis jejak lengkap sampai berhenti.

**37.** Tentukan invarian yang menghubungkan $j,s,a$ pada latihan 36. Berikan satu alasan terminasi.

**38.** Algoritma pengurangan berulang untuk $a=19$, $b=5$ menghasilkan hasil bagi dan sisa berapa? Periksa identitas dan batas sisa.

**39.** Dua operand berlebar tiga bit mempunyai berapa pasangan masukan? Apakah ini domain semua pasangan bilangan asli?

**40.** Mengapa model perkalian lebar tetap dapat diwujudkan, secara abstrak, oleh komponen kombinasional maupun prosedur sekuensial?

### F. Memori, alamat, dan makna

**41.** Sel memori mula-mula 1. Jalankan $(w,d)=(0,0),(1,0),(0,1),(1,1)$. Tuliskan empat keadaan baru.

**42.** Berapa banyak lokasi dapat dipilih oleh alamat tiga bit, bila semua kombinasinya dipakai?

**43.** Hitung sinyal $d_0,d_1,d_2,d_3$ untuk alamat 10 dan 11 pada dekoder satu-dari-empat.

**44.** Enkoder balik satu-dari-empat menerima $(0,1,0,0)$. Berapa alamatnya? Apakah masukan $(1,1,0,0)$ memiliki invers yang unik menurut spesifikasi?

**45.** Jalankan program contoh pada Bab 9.3 A dengan $M[0]=2$, $M[1]=4$, dan $M[2]=0$. Berapa nilai akhir $A,B,M[2]$?

**46.** Instruksi CABANG-NOL A berada pada posisi 5 dan menunjuk posisi 2. Tentukan posisi berikutnya untuk $A=0$ dan $A=3$.

**47.** Mengapa perubahan posisi pencatat instruksi merupakan peran kontrol, bukan keharusan menambahkan operand aritmetis pengguna?

**48.** String 11 digunakan mula-mula sebagai alamat, lalu sebagai data. Apa yang menentukan perbedaan semantik internalnya?

### G. Sintesis

**49.** Sebuah mesin memiliki pemilih mayoritas, register hasil, dan pencatat waktu. Jika dua penghasil bit benar tetapi register tidak memperbarui isi, mengapa bukti mayoritas tidak cukup untuk menjamin hasil yang dibaca pengguna?

**50.** Satu komponen menghitung XOR, sementara yang lain menyimpan hasil dan menetapkan waktu pengiriman. Dalam kerangka mekanistik, jelaskan peran ketiganya tanpa menyebut bahwa semua bagian harus merupakan komputasi primitif.

## Kunci latihan

### A. Komponen primitif dan antarmuka

**1.** Tidak. Primitif relatif terhadap tingkat penjelasan komputasi. Model penjumlah mengabaikan rincian internal kotak, dengan syarat kotak memenuhi kontrak fungsi dan antarmuka. Penjelasan fisik internal menjelaskan kondisi yang membuat kontrak itu tercapai.

**2.** Substitusi setiap digit memberi:

```math
f(0)=1,\qquad f(1)=0,\qquad f(2)=2.
```

Karena tiga keluaran berbeda, pemetaan ini bijektif pada himpunan tiga digit.

**3.** Ada dua jenis keluaran berbeda, yaitu 0 dan 1. Dua masukan 0 dan 1 menghasilkan 1, sehingga keluaran 1 tidak menentukan masukan secara unik.

**4.** Peluang dalam setiap baris harus berjumlah 1:

```math
P(Y=0\mid X=0)=1-\frac14=\frac34.
```

```math
P(Y=0\mid X=1)=1-\frac35=\frac25.
```

**5.** Klasifikasi tidak dipertahankan: $R_B(h(v))=0$ berbeda dari $R_A(v)=1$. Komposisi fungsi abstrak yang mengandaikan identitas jenis pada penghubung tidak berlaku.

**6.** Hitung dari bagian dalam ke luar. $A(0)=2$, lalu $B(2)=0$. Untuk masukan kedua, $A(1)=0$, lalu $B(0)=1$. Maka hasil berurutan 0 dan 1.

**7.** Tidak. Tabel AND menetapkan pemetaan abstrak. Kompatibilitas menuntut kendaraan fisik yang dihasilkan satu komponen dapat dikenali dan diproses komponen lain sesuai tipe yang dimaksud.

**8.** Bit abstrak 1 adalah tipe; satu token 1 adalah kejadian kendaraan tertentu. Negasi adalah operasi yang mengubah nilai 0 menjadi 1 dan 1 menjadi 0. Operator bukan token fisik.

### B. Norma fungsi dan kegagalan

**9.** Untuk masukan 0, hasil benar adalah 1; tidak salah. Untuk masukan 1, hasil seharusnya 0 tetapi aktual 1, sehingga salah pada 1.

**10.** Ada satu keluaran yang tidak sesuai fungsi identitas jika informasi pengujian benar. Kita belum mengetahui sebabnya: pembacaan antarmuka, kondisi kerja, kerusakan, atau sebab lain perlu diperiksa.

**11.** Tidak. Pembalikan adalah hasil yang diizinkan distribusi rancangan. Pengujian kecocokan peluang membutuhkan banyak pengamatan dan model statistik yang sesuai; satu keluaran terkait tidak membuktikan cacat.

**12.** Mayoritas $(0,1,0)$ adalah 0, sedangkan mayoritas $(1,0,1)$ adalah 1, karena masing-masing terdapat dua bit yang sama.

**13.** Hasil 0, salah relatif terhadap target 1. Dua kotak salah, sehingga pengandaian paling banyak satu kegagalan sudah dilanggar.

**14.** Satu langkah program dapat tersusun atas banyak aktivitas komponen. Operasi gerbang yang diamati bisa bagian dari langkah, bukan keseluruhan instruksi. Perlu mengetahui organisasi pemroses dan urutan kontrol.

**15.** Spesifikasi fungsi matematis tetap sama. Yang berubah adalah kondisi pelaksanaan; perlu mengamati apakah catu, masukan, keluaran dan waktu respons memenuhi syarat kerja.

**16.** Komputasi, dalam kerangka yang sedang dipelajari, adalah pengolahan kendaraan sesuai aturan. Aturan dapat tertanam dalam organisasi mekanisme, tanpa perlu program baru.

### C. Waktu dan dukungan

**17.** Dengan model serial dan pengamanan yang diberikan:

```math
T_{\min}=3+2+5+2=12.
```

Ini nilai model, bukan waktu perangkat yang diukur.

**18.** Karena kedua jalur berlangsung independen secara paralel, jalur terlambat menentukan waktu siap.

```math
T_{\min}=\max(7,4)+1=8.
```

**19.** Pertukarkan nilai lama tiap kali. Jejaknya $(9,2)$, $(2,9)$, $(9,2)$.

**20.** Pertama $a$ ditulis menjadi 9. Kedua $b$ menerima nilai baru $a=9$. Hasil $(9,9)$ berbeda dari $(9,2)$.

**21.** Baca nilai lama untuk kedua pembaruan. Dari $(0,1)$ didapat $(1,2)$, kemudian $(3,3)$, kemudian $(6,4)$.

**22.** Tidak. Harus ada aturan penyimpanan dan penerimaan pesan terlambat atau mekanisme lain. Aturan pembaruan awal langkah sendiri tidak menyatakan nasib pesan yang datang di antara langkah.

**23.** Tidak, karena $9<12$. Ini penolakan terhadap batas matematis yang diasumsikan; tidak ada pengukuran fisik yang dilakukan.

**24.** Contoh sumber energi. Bila sumber gagal menyediakan kondisi kerja, operasi yang diinginkan mungkin tidak berlangsung. Pemberian energi merupakan peran penyokong, bukan operasi atas operand.

### D. Komposisi kombinasional

**25.**

```math
x\lor y=\neg(\neg x\land\neg y).
```

Untuk $(0,1)$, bagian dalam adalah $1\land0=0$ sehingga hasil 1. Untuk $(0,0)$, bagian dalam adalah $1\land1=1$ sehingga hasil 0.

**26.** Baris $(0,1)$ memberi $\neg x\land y$ dan baris $(1,1)$ memberi $x\land y$. Maka:

```math
f(x,y)=(\neg x\land y)\lor(x\land y).
```

```math
f(x,y)=(\neg x\lor x)\land y=y.
```

**27.** Ekspresi $x\land\neg y$ hanya benar jika $x=1$ dan $y=0$.

**28.** Gunakan XOR untuk jumlah dan AND untuk bawaan. Hasil $(s,c)$ berturut-turut $(0,0)$, $(1,0)$, $(0,1)$.

**29.** Jumlah tiga masukan pertama 2, sehingga $(s,c)=(0,1)$. Jumlah kedua 3, sehingga $(s,c)=(1,1)$.

**30.** Karena $9+8=17$ dan $2^4=16$:

```math
17=1+16\cdot1.
```

Jadi $S=1$ dan $c_4=1$.

**31.** AND dari 1 dan 1 adalah 1. XOR dari keduanya adalah 0. Kontrol membedakan hasil meskipun operand sama.

**32.** Tidak. Bukti hanya menyatakan setiap fungsi Boolean berukuran masukan berhingga tertentu dapat dibangun dari operator itu. Sebuah rangkaian dua masukan tetap tidak dapat menerima semua panjang masukan tanpa organisasi lain. Universalitas komputasional mempunyai cakupan berbeda.

### E. Keadaan sekuensial dan domain

**33.** XOR keadaan lama dengan setiap bit. Keadaan baru: $0,1,1,0,1$.

**34.** Mulai dari 1. Masukan 1 mempertahankan 1; masukan 0 memberi 0; masukan 1 berikutnya tetap memberi 0. Keluaran $1,0,0$.

**35.** Pada model Mealy, keluaran dapat bergantung pada keadaan dan masukan sekarang. Pada Moore, keluaran ditentukan keadaan. Konvensi kapan hasil dibaca tetap perlu dinyatakan.

**36.** Jejak $(j,s)$:

```math
(0,0),(1,6),(2,12),(3,18),(4,24).
```

Saat $j=4=b$, mesin berhenti dan hasil 24.

**37.** Invarian $s=ja$ benar mula-mula dan dipertahankan oleh $s'=s+a$, $j'=j+1$. Besaran $4-j$ berkurang satu sampai nol, membuktikan terminasi.

**38.** Pengurangan berulang meninggalkan $19,14,9,4$. Tiga pengurangan, jadi $q=3$, $r=4$. Pemeriksaan:

```math
19=5\cdot3+4,\qquad 0\le4<5.
```

**39.** Setiap operand mempunyai $2^3=8$ nilai. Ada $8^2=64$ pasangan. Domain itu berhingga, berbeda dari semua pasangan bilangan asli.

**40.** Domain masukan dan keluaran berlebar tetap membentuk tabel fungsi Boolean berhingga. Universalitas Boolean memungkinkan rangkaian abstrak yang mewujudkan tabel. Prosedur sekuensial merupakan pilihan lain yang memakai keadaan untuk hasil antara. Keduanya tidak otomatis sama dalam biaya, waktu, atau bentuk fisik.

### F. Memori, alamat, dan makna

**41.** Saat $w=0$, keadaan lama dipertahankan. Saat $w=1$, data ditulis. Jejak keadaan baru $1,0,0,1$.

**42.** $2^3=8$ lokasi, dengan asumsi seluruh pola tiga bit dialokasikan.

**43.** Alamat 10 mengaktifkan $d_2$, sehingga hasil $(0,0,1,0)$. Alamat 11 mengaktifkan $d_3$, sehingga hasil $(0,0,0,1)$.

**44.** Masukan pertama mengaktifkan lokasi 1, jadi alamat 01. Masukan kedua mengaktifkan dua lokasi bersamaan; ia di luar domain balik satu-dari-empat dan tidak mempunyai alamat tunggal yang sah tanpa aturan tambahan.

**45.** Setelah dua muat, $A=2$ dan $B=4$. Penjumlahan menyimpan 6 ke A, lalu penyimpanan menulis 6 ke lokasi 2. Akhir $A=6$, $B=4$, $M[2]=6$.

**46.** Dengan $A=0$, pencatat menuju 2. Dengan $A=3$, kondisi gagal dan pencatat menuju 6.

**47.** Pencatat menentukan lokasi instruksi berikutnya. Tugas ini berkaitan urutan aktivitas mesin; perhitungan operand dan hasil pengguna dapat berlangsung di bagian lain. Bahkan jika perhatian terhadap pencatat membutuhkan operasi aritmetika, perannya tetap sebagai pengendali alur.

**48.** Penggunaan string ditentukan oleh posisi, jenis instruksi, dan bagaimana komponen merespons kendaraan itu. Jenis bit saja tidak menentukan satu makna internal untuk seluruh konteks.

### G. Sintesis

**49.** Mayoritas hanya menetapkan nilai benar pada keluaran pemilih berdasarkan pengandaian tertentu. Jika langkah menulis register gagal, nilai yang dipertahankan bisa lama atau salah, meskipun pemilih benar. Perlu kontrak komposisi meliputi pemilih, penyimpanan, urutan waktu, dan pembacaan.

**50.** XOR mengolah bit berdasarkan aturan. Register menyimpan hasil sampai dibutuhkan. Penentu waktu mengatur saat penulisan atau pengiriman. Ketiganya penting secara mekanistik, tetapi hanya peran XOR secara langsung adalah operasi komputasi pada data dalam penguraian ini.


## Evaluasi mandiri

Gunakan penalaran sendiri terlebih dahulu. Setiap soal bernilai 4 poin. Target pelajaran ini paling sedikit 32 dari 40 poin, termasuk jawaban yang benar pada soal 4, 7 dan 10, karena ketiganya memeriksa komposisi, batas fungsi, dan atribusi hasil.

**E1.** Sebuah komponen memiliki jenis digit 0, 1, 2, 3. Fungsi $f(d)=(d+2)\bmod4$. Buat tabel hasil dan tentukan apakah $f(f(d))=d$ untuk setiap masukan.

**E2.** Inverter mempunyai spesifikasi benar, tetapi perangkat penghubung membalik klasifikasi hasil. Modelkan keduanya sebagai fungsi pada bit, hitung hasil komposisinya, lalu jelaskan mengapa ini bukan bukti bahwa komponen inverter dirancang sebagai identitas.

**E3.** Tiga kotak menghasilkan $(1,0,1)$ untuk target 1. Pemilih mayoritas sehat, tetapi pembacaan register lama adalah 0. Kapan hasil pembacaan dapat dipercaya menurut spesifikasi? Sebutkan dua syarat yang masih perlu dipastikan.

**E4.** Rancang fungsi Boolean satu keluaran yang bernilai 1 jika tepat dua dari tiga masukan $x,y,z$ bernilai 1. Beri ekspresi dengan AND, OR, NOT, dan jelaskan bagaimana mengubah OR menjadi AND dan NOT. Uji terhadap $(1,1,1)$ dan $(0,1,1)$.

**E5.** Untuk penjumlah penuh dengan $(x,y,k)=(0,1,1)$, hitung $p,c_1,s,c_2,c$. Periksa identitas aritmetis.

**E6.** Dari dua register $(a,b)=(3,1)$, aturan serentak adalah $a'=a+b$ dan $b'=a-b$. Hitung dua keadaan berikutnya. Bandingkan langkah pertama dengan pembaruan berurutan $a\gets a+b$ lalu $b\gets a-b$.

**E7.** Dua operand masing-masing dua bit diproses oleh penjumlah. Tentukan ukuran domain pasangan, jumlah bit minimum untuk menyimpan jumlah lengkap, dan apakah empat bit cukup. Jelaskan mengapa penjumlah ini bukan implementasi seluruh fungsi penjumlahan bilangan asli tanpa tambahan organisasi.

**E8.** Prosedur perkalian $a=5,b=3$ menggunakan $(j,s)$. Berikan invarian, jejak lengkap, alasan terminasi dan hasil.

**E9.** Dengan memori lokasi 0 berisi 5, lokasi 1 berisi 0, jalankan program abstrak: posisi 0 MUAT A dari 0; posisi 1 MUAT B dari 1; posisi 2 CABANG-NOL B menuju 4; posisi 3 TAMBAH A dengan B dan simpan ke A; posisi 4 HENTI. Catat posisi yang dijalankan dan isi akhir register.

**E10.** Seorang peneliti mempunyai tabel transisi yang cocok dengan keluaran suatu benda pada dua kejadian pengamatan. Ia menyimpulkan benda adalah komponen komputasi primitif yang menjalankan program universal. Bedah tiga lompatan inferensi yang tidak dibenarkan.

## Pembahasan evaluasi

**E1.** Hasil untuk 0, 1, 2, 3 adalah 2, 3, 0, 1. Karena penambahan 2 dua kali setara dengan penambahan 4:

```math
f(f(d))=(d+4)\bmod4=d
```

untuk setiap $d$ dari 0 sampai 3. Berikan nilai penuh hanya bila kesimpulan berlaku untuk seluruh domain, bukan satu contoh.

**E2.** Inverter adalah $f(x)=1-x$, sedangkan penghubung bermasalah memberikan tipe $h(y)=1-y$. Komposisi:

```math
h(f(x))=1-(1-x)=x.
```

Keluaran teramati keseluruhan tampak identitas. Namun, spesifikasi internal inverter belum berubah. Kita perlu memisahkan pengujian bagian dan penghubung. Kesesuaian tabel keseluruhan dengan identitas tidak membenarkan kesimpulan tentang fungsi masing-masing bagian.

**E3.** Mayoritas keluaran adalah 1. Pembacaan register baru dapat dipercaya apabila register berhasil menerima dan menyimpan hasil pada tahap yang ditetapkan, dan pembaca membaca sesudah tahap tersebut pada lokasi yang benar. Nilai lama 0 menunjukkan kontrak keseluruhan belum terkonfirmasi.

**E4.** Tiga kemungkinan pasangan bernilai 1 dengan bit ketiga bernilai 0:

```math
f=(x\land y\land\neg z)\lor(x\land\neg y\land z)
\lor(\neg x\land y\land z).
```

Penggantian OR dua operand memakai hukum:

```math
a\lor b=\neg(\neg a\land\neg b).
```

Lakukan penggantian berulang untuk OR tiga suku. Jika semua masukan 1, setiap suku mengandung negasi salah, hasil 0. Jika masukan $(0,1,1)$, suku ketiga benar, hasil 1.

**E5.** $p=0\oplus1=1$ dan $c_1=0\land1=0$. Kemudian $s=1\oplus1=0$, $c_2=1\land1=1$. Maka $c=0\lor1=1$.

```math
x+y+k=0+1+1=2=s+2c.
```

**E6.** Dari $(3,1)$, pembaruan serentak memberi $(4,2)$. Pembaruan serentak kedua memberi $(6,2)$. Bila pembaruan pertama berurutan, $a$ menjadi 4, kemudian $b=4-1=3$. Hasil $(4,3)$ bukan $(4,2)$. Syarat penggunaan nilai lama penting.

**E7.** Ada empat nilai per operand, sehingga 16 pasangan. Jumlah terbesar $3+3=6$, cukup dengan tiga bit (rentang 0 sampai 7); empat bit juga cukup tetapi satu bit teratas selalu nol. Penjumlah tersebut dibatasi pada masukan dua bit. Penjumlahan atas bilangan asli tidak mempunyai batas nilai tetap itu, sehingga memerlukan organisasi yang menangani representasi lebih panjang.

**E8.** Invarian $s=ja$.

```math
(j,s)=(0,0),(1,5),(2,10),(3,15).
```

Besaran $3-j$ tidak negatif sampai berhenti dan berkurang satu per langkah. Hasil $s=15$ dengan $j=3$. Jika penyimpanan tidak mampu mewakili 15, asumsi implementasi benar tidak dipenuhi.

**E9.** Posisi yang dijalankan ialah 0, 1, 2, 4. Pada posisi 2, $B=0$, sehingga posisi 3 dilewati. Akhir $A=5$, $B=0$. Register A tidak diubah setelah muatan pertama.

**E10.** Pertama, dua kecocokan keluaran hanya memberi bukti terbatas tentang perilaku, belum membuktikan fungsi mekanistik yang bertanggung jawab. Kedua, status primitif memerlukan tingkatan dekomposisi serta fungsi bagian dalam sistem yang diteliti. Ketiga, universalitas komputasional menuntut kapasitas komputasi jauh lebih kuat daripada dua kecocokan tabel, dan komputasi tidak selalu merupakan pelaksanaan program. Dibutuhkan penjelasan serta bukti tambahan untuk masing-masing klaim.

## Rangkuman

- Komponen primitif relatif terhadap tingkat penguraian komputasi. Kesamaan pemetaan abstrak bukan jaminan kompatibilitas fisik.
- Fungsi yang seharusnya dikerjakan berbeda dari catatan perilaku aktual. Kegagalan bagian mungkin tertutupi oleh organisasi sistem, atau mungkin merusak seluruh mekanisme.
- Sumber energi, penghubung, jam, dan pelindung adalah bagian penting tanpa harus menjadi pengolah data dalam penjelasan mekanistik.
- Komponen kombinasional menyusun fungsi berhingga. Universalitas Boolean tidak sama dengan universalitas mesin Turing.
- Mesin sekuensial menggabungkan fungsi pembaruan, keluaran, dan penyimpanan keadaan. Batas lebar tetap harus dibedakan dari batas sumber daya pelaksanaan algoritma yang lebih umum.
- Memori, alamat, jalur data, kontrol, masukan dan keluaran memiliki fungsi organisasi berbeda. Arti internal instruksi didasarkan pada cara perangkat bereaksi terhadap bagian-bagian representasi; tidak identik dengan makna eksternal.

### Kredit dan batas sumber

K17: Gualtiero Piccinini (2015), *Physical Computation: A Mechanistic Account*, Oxford University Press, hlm. 152–161 dan 162–175, dibaca langsung edisi pengguna. Pandangan tentang peran komponen, fungsi, kegagalan, komposisi, dan semantik dijelaskan sebagai posisi mekanistik Piccinini; derivasi formal, pengujian tabel, model jejak, latihan, dan evaluasi merupakan bahan ajar orisinal. Satuan arsitektur yang digunakan merupakan model abstrak, bukan klaim tentang desain atau kinerja suatu perangkat nyata.
