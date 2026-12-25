# Bab 1.2 — Alat hitung, komputer dan kekuatan organisasi

Kita sudah mengenal komputasi sebagai pengolahan kendaraan menurut aturan. Sekarang bayangkan sebuah kalkulator yang hanya menerima tombol tambah dan kurang. Di sampingnya ada komputer yang bisa menerima urutan instruksi baru dari pemrogram.

Keduanya dapat menghitung. Namun, kemampuan menghitung tidak sama dengan kemampuan mengubah prosedur yang diikuti.

Bab ini mengajari kita mengenali sifat-sifat pembeda secara terpisah. Kita akan melihat mengapa menyebut sesuatu komputer universal, dapat diprogram, atau memiliki program tersimpan membutuhkan alasan yang berbeda.

**Prasyarat.** Bab 1.1 tentang komputasi, fungsi, mekanisme dan tingkat abstraksi. Jika contoh keadaan dan instruksi terasa baru, baca jejak tabel secara perlahan; definisi yang lebih formal akan diperdalam pada bab automata dan mesin Turing.

**Sumber utama.** K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press (2015), Bab 10–11, halaman cetak 176–197 (PDF 187–208). Seluruh badan bagian tersebut dibaca dari edisi pengguna. K18 Charles Petzold, *Code: The Hidden Language of Computer Hardware and Software*, Microsoft Press (2000), Preface hlm. iv–v, dibaca dari [sampel resmi penerbit](https://www.microsoftpressstore.com/content/images/9780735611313/samplepages/9780735611313.pdf). Sumber K18 di sini terbatas pada bagian pengantar tersebut, bukan klaim membaca seluruh buku. Contoh, jejak, latihan, dan evaluasi dibuat baru.

## PCO01.05 — Alat bantu hitung, kalkulator dan komputer

### Dari perhitungan ke organisasi

Kalkulator berasal dari Latin *calculus*, batu kecil yang dipakai dalam berhitung, melalui kata kerja *calculare*. Komputer berkaitan dengan kata Latin *computare*, menghitung. Secara historis, kata komputer juga pernah menunjuk manusia yang bertugas melakukan perhitungan.

Asal kata membantu kita melihat persamaan; definisi teknis diperlukan untuk melihat perbedaannya.

Ambil tiga keadaan kerja hipotetis:

- **Alat bantu hitung:** orang memindahkan penanda secara langsung untuk melakukan setiap langkah.
- **Kalkulator yang tidak dapat diprogram:** orang memberikan operand dan memilih operasi. Mesin menyelesaikan operasi itu, lalu menunggu perintah berikutnya.
- **Komputer pengolah prosedur:** setelah dimulai, mesin mengoordinasikan beberapa operasi yang membentuk prosedur tanpa orang memilih setiap operasi satu per satu.

Piccinini memakai penggolongan mekanistik yang membedakan perangkat berdasarkan kapasitas dan organisasi. Ini bukan batas bahasa yang mutlak. Dalam penggunaan umum, kalkulator dapat disebut salah satu jenis komputer. Kalkulator yang dapat diprogram lebih dekat dengan kelas mesin pengolah prosedur daripada kalkulator biasa dalam penggolongan terbatas penulis.

### Fungsi operasi dan instruksi

Operand adalah nilai yang menjadi objek suatu operasi. Kata ini berkaitan dengan Latin *operari*, bekerja. Instruksi berasal dari Latin *instruere*, menyusun atau melengkapi. Instruksi adalah kendaraan yang ditafsirkan melalui organisasi mesin sebagai penentu aktivitas yang dilakukan.

Misalkan sebuah alat memiliki dua operasi tetap:

```math
f(x,y)=x+y,\qquad g(x,y)=x-y.
```

Menekan perintah tambah memberitahu alat menggunakan $f$. Menekan perintah kurang memberitahu alat menggunakan $g$.

Perhitungan $9+4-2$ membutuhkan dua operasi. Kalkulator biasa dapat melakukan keduanya, tetapi pengguna memilih urutan:

```math
f(9,4)=13.
```

```math
g(13,2)=11.
```

Mampu mengolah masing-masing operasi tidak otomatis berarti mampu menjalankan rangkaian operasi yang diberikan tanpa pilihan pengguna pada setiap langkah.

### Prosedur otomatis

Misalkan sebuah mesin menyimpan nilai $s$ dan penghitung $j$. Ia menerima $x$ dan $n$, lalu mengikuti aturan yang sudah dipasang:

```math
s_0=0,\qquad j_0=0.
```

Selama $j<n$, mesin mengubah keduanya:

```math
s'=s+x,\qquad j'=j+1.
```

Bila $j=n$, mesin berhenti dan mengembalikan $s$.

Untuk $x=4,n=3$, jejaknya sebagai berikut.

| Keadaan | Penghitung | Nilai terkumpul |
| --- | --- | --- |
| Awal | 0 | 0 |
| Sesudah langkah 1 | 1 | 4 |
| Sesudah langkah 2 | 2 | 8 |
| Sesudah langkah 3 | 3 | 12 |

Mengapa hasilnya benar? Pada setiap langkah, $s=jx$. Ini disebut invarian, relasi yang tetap benar walaupun nilai-nilainya berubah.

Pada awal, $s=0=0x$. Andaikan $s=jx$, setelah satu langkah:

```math
s'=jx+x=(j+1)x=j'x.
```

Bila berhenti pada $j=n$, relasi menghasilkan $s=nx$.

Untuk $n$ bilangan bulat tidak negatif, penghitung mencapai $n$ dalam tepat $n$ langkah. Jadi prosedur berhenti.

Mesin seperti ini dapat menyelesaikan sejumlah operasi sendiri meskipun belum dapat menerima prosedur baru. Fungsi yang dirancang tetap terbatas; definisi kita tidak menjadikannya komputer universal.

**Epistemologi.** Pembuktian tadi membuktikan prosedur matematis. Jika mesin sungguhan memiliki batas nilai register, harus dipastikan bahwa setiap nilai dalam jejak dapat direpresentasikan. Tidak ada bukti kinerja fisik dalam contoh ini.

### Kekuatan yang berbeda

Kapasitas komputasi dapat terkait dengan:

- Operasi apa yang tersedia.
- Apakah banyak operasi dapat dijalankan secara otomatis.
- Apakah urutan langkah dapat bergantung pada hasil sementara.
- Apakah program dapat diubah.
- Seberapa besar masukan, ingatan dan waktu yang tersedia.

Banyak perangkat historis adalah mesin khusus untuk kelas soal tertentu. Piccinini memberi contoh Atanasoff–Berry Computer (ABC) pada hlm. 183 sebagai mesin khusus sistem persamaan linear. Tujuannya mengilustrasikan perbedaan antara otomatisasi perhitungan kompleks dan fleksibilitas komputer umum.

Tidak perlu menganggap batas antara kalkulator dan komputer selalu tajam. Yang harus jelas ialah kemampuan yang benar-benar dimiliki setiap mesin.

**Sumber.** K17 Bab 10 §§1–3 hlm. 176–180, Bab 11 §1 hlm. 181–183: jenis kendaraan, peran data, hasil, instruksi, input-output, memori, dan pengolahan, termasuk sifat pembeda kalkulator.

## PCO01.06 — Program keras dan lunak, program eksternal dan internal

### Apa itu dapat diprogram?

Program berasal dari Yunani *programma*, sesuatu yang diumumkan atau ditulis sebelumnya, melalui *prographein*, menuliskan sebelumnya.

Kita akan memakai kata program untuk pengorganisasian operasi yang menentukan bagaimana mesin menjalankan suatu tugas. Dalam konteks komputer digital lunak, program berupa instruksi yang dikodekan dan dapat diolah.

Tidak semua peralatan yang bisa diprogram adalah komputer digital. Alat yang mengikuti urutan gerakan tetap dapat disebut memiliki program dalam arti luas, tetapi kebutuhan akan pengolahan input yang relevan berbeda.

Definisikan keluarga fungsi pada bilangan asli:

```math
F_0(x)=x+2,\qquad F_1(x)=3x.
```

Jika mesin dapat dengan wajar diatur untuk menjalankan salah satu prosedur melalui mekanisme perubahan yang memang disediakan, ia memiliki bentuk kemampuan diprogram.

Sebuah pengubah kecil yang hanya memilih operasi tunggal tidak selalu cukup untuk menyebut mesin dapat diprogram dalam pengertian kuat. Piccinini menekankan perubahan yang membuat urutan operasi relatif panjang dapat berbeda. Karena itu, kita harus mencatat jenis perubahan yang diizinkan, bukan sekadar bahwa keluaran bisa berubah.

### Program keras dan program lunak

Hardware dan software adalah istilah Inggris yang membedakan perangkat fisik dan pengaturan/program dalam bentuk yang dapat diubah tanpa membangun ulang komponen. Istilah hard programmability yang digunakan Piccinini bukan sinonim sederhana dari seluruh perangkat keras.

**Program keras**, dalam taksonominya, mengubah hubungan komponen melalui pengaturan fisik yang merupakan bagian praktik pemrograman mesin.

**Program lunak** menyediakan susunan kendaraan digit yang ditanggapi oleh mesin tanpa harus menyusun ulang hubungan komponen secara manual.

Contoh sejarah yang dibahas Piccinini pada hlm. 185 adalah konfigurasi kabel dan sakelar yang digunakan untuk memprogram ENIAC. Hal yang penting bukan bahwa seluruh sejarah mesin itu hanya memiliki satu bentuk pemrograman, melainkan adanya bentuk organisasi yang membuat operasi berubah melalui konfigurasi fisik.

Dalam contoh hipotetis, mesin menyediakan tiga soket fungsi: tambah 1, gandakan, dan keluarkan. Pengguna dapat menyusun hubungan soket sehingga urutan operasi berubah. Itu bentuk konfigurasi keras jika memang cara pemrograman yang dirancang.

Mesin kedua memiliki hubungan komponen tetap, tetapi menerima daftar instruksi simbolis:

- TAMBAH-1
- GANDAKAN
- KELUARKAN

Urutan daftar menentukan transformasi. Ini bentuk pemrograman lunak bila instruksi diproses sebagai kendaraan digital oleh mesin.

### Urutan mengubah makna prosedur

Misalkan $A(x)=x+1$ dan $B(x)=2x$. Untuk masukan 5, urutan A lalu B memberikan:

```math
B(A(5))=2(5+1)=12.
```

Urutan B lalu A:

```math
A(B(5))=2\cdot5+1=11.
```

Karena hasil berbeda, fungsi A dan B tidak saling komutatif dalam komposisi ini. Urutan bukan sekadar pilihan penyajian program; ia bagian dari prosedur.

Secara umum:

```math
B(A(x))=2x+2,\qquad A(B(x))=2x+1.
```

Untuk setiap $x$ yang cukup terwakili dalam mesin, kedua hasil berbeda satu. Bukti ini tidak bergantung pada contoh 5.

### Program tidak selalu hanya daftar lurus

Sebuah program yang selalu menjalankan tiga operasi berurutan berbeda dari program yang memilih operasi berdasarkan input atau hasil sementara.

Misalkan sebuah prosedur membaca $x$ yang merupakan bilangan bulat tidak negatif, lalu:

- Jika $x=0$, keluarkan 2.
- Jika $x>0$, kurangi $x$ satu, lalu gandakan hasilnya.

Fungsi prosedur itu adalah:

```math
H(x)=
\begin{cases}
2,&x=0,\\
2(x-1),&x>0.
\end{cases}
```

Untuk 0, mesin mengikuti cabang pertama; hasil 2. Untuk 4, cabang kedua memberi $2(4-1)=6$.

Kita menyebut ini percabangan kondisional karena urutan operasi dipengaruhi suatu kondisi.

Penting untuk tidak menyimpulkan bahwa bercabang saja sudah menjadikan sebuah mesin universal. Percabangan merupakan salah satu mekanisme kontrol yang umum dalam pemrograman fleksibel. Piccinini memberi kualifikasi pada hlm. 188 catatan 8 bahwa mekanisme universal juga dapat dijelaskan melalui pendekatan lain yang tidak berbentuk percabangan praktis biasa.

### Program eksternal dan internal

Eksternal berarti berasal dari luar mekanisme, internal berarti berada di dalamnya. Untuk penggolongan ini, yang diperhatikan adalah letak program dalam pengorganisasian mesin.

Dalam pemrograman lunak eksternal, kendaraan instruksi diberikan melalui perangkat input, tetapi mesin tidak menyimpan program pada komponen internal terpisah sebagaimana pada komputer modern.

Dalam pemrograman lunak internal, program ditempatkan pada memori internal yang dapat memasok instruksi kepada pemroses.

Perhatikan dua skenario:

| Mesin hipotetis | Cara menerima instruksi | Cara mengeksekusi |
| --- | --- | --- |
| E | Instruksi tiba lewat media input | Mengambil instruksi dari media itu |
| I | Daftar instruksi disalin ke penyimpanan dalam mesin | Mengambil instruksi dari penyimpanan tersebut |

Keduanya dapat bereaksi terhadap urutan instruksi yang baru. Perbedaannya bukan pada keberadaan simbol, melainkan cara program disediakan dan disimpan.

Mengambil bagian dari mesin, merusaknya, kemudian mengganti struktur permanen untuk mengubah kemampuannya tidak selalu disebut pemrograman. Penilaian harus relatif pada cara penggunaan yang memang dimaksudkan. Ini menghindari definisi yang begitu longgar sehingga semua benda disebut dapat diprogram.

**Sumber.** K17 Bab 11 §2 hlm. 183–186, pembeda keras/lunak, eksternal/internal, modifikasi dalam penggunaan, dan kontrol yang peka terhadap masukan.

## PCO01.07 — Program tersimpan, kemampuan diprogram dan universalitas

### Tiga pertanyaan yang berbeda

Tanyakan mengenai sebuah mesin:

1. Apakah instruksi disimpan dalam komponen penyimpanan internal?
2. Apakah pengguna atau mekanisme dapat memasukkan prosedur yang berbeda melalui mekanisme pemrograman yang disediakan?
3. Apakah model mesin dapat melaksanakan setiap prosedur efektif dari kelas yang hendak kita bahas, dengan sumber daya abstrak yang cukup?

Jangan menerima satu jawaban untuk menggantikan ketiganya.

Stored-program atau program tersimpan, dalam kerangka mekanistik K17, menunjuk organisasi di mana daftar instruksi disimpan secara internal dan diambil oleh pemroses.

Memori baca-saja (ROM, *read-only memory*) menyimpan isi yang tidak dapat diubah melalui penulisan normal yang diizinkan pada model. Sebuah mesin dapat mengambil instruksi dari ROM, tetapi jika tidak menyediakan cara memasukkan program baru, fakta bahwa instruksi tersimpan tidak otomatis berarti mesin dapat diprogram ulang.

### Contoh pemisahan

Bayangkan tiga mesin:

- **R** mempunyai instruksi tetap yang tersimpan di ROM. Ia hanya menjalankan prosedur kuadrat.
- **L** dapat menerima daftar instruksi tambah dan kali melalui media input eksternal, tetapi tidak mempunyai komponen internal untuk menyimpan daftar seluruh program.
- **S** mempunyai memori program yang dapat ditulis, namun instruksinya dibatasi pada tiga langkah lurus dengan panjang data tetap.

R memenuhi kondisi program tersimpan walaupun tidak dapat menerima program baru melalui mekanisme normal.

L memenuhi kondisi program lunak eksternal, tetapi tidak memenuhi definisi program tersimpan ketat yang baru dipilih.

S dapat diprogram dan memiliki program tersimpan. Namun, kemampuan menangani tiga langkah dengan data panjang tetap tidak cukup untuk menyimpulkan universalitas komputasional.

| Mesin | Program tersimpan | Dapat diprogram ulang secara lunak | Bukti universalitas? |
| --- | --- | --- | --- |
| R | Ya | Tidak | Tidak |
| L | Tidak menurut definisi ini | Ya | Belum |
| S | Ya | Ya | Tidak; batas ditetapkan |

Definisi tabel berlaku untuk model hipotetis kita. Istilah dalam industri dapat memakai batas berbeda, khususnya untuk alat yang mempunyai firmware di ROM tetapi dapat dikonfigurasi dengan cara lain.

### Mengapa kelas fungsi penting?

Universalitas komputasional tidak berarti mesin dapat melakukan hal apa pun secara fisik. Istilah universal berasal dari Latin *universalis*, menyeluruh.

Untuk konteks klasik, komputer universal ideal mampu mensimulasikan setiap mesin dalam kelas komputasi efektif yang sesuai. Hubungan dengan mesin Turing dan tesis Church–Turing akan dibuktikan serta dibahas pada bab model komputasi.

Sekarang cukup pahami bahwa argumen universalitas membutuhkan kemampuan umum melakukan pengolahan yang tidak dibatasi hanya pada sejumlah kecil fungsi berhingga.

Misalkan sebuah mesin mempunyai dua slot data, masing-masing hanya dapat menyimpan satu bit. Untuk masukan berupa pasangan bit, ada empat pasangan.

```math
2^2=4.
```

Jika keluarannya satu bit, banyak fungsi deterministik yang berbeda pada domain itu adalah:

```math
2^4=16.
```

Meskipun mesin mampu membentuk semua enam belas fungsi, belum ada alasan bahwa ia mampu menghitung fungsi pada string sepanjang sebarang. Universalitas Boolean pada domain tetap berbeda dari universalitas komputasi klasik.

### Istilah umum, khusus, dan model ideal

Mesin khusus dirancang untuk suatu kelas tugas. Mesin serbaguna mempunyai fleksibilitas pemrograman atau penggunaan yang luas. Menurut Piccinini, tingkat keserbagunaan merupakan soal derajat, sedangkan universalitas mempunyai syarat formal yang lebih khusus.

Jangan menyebut seluruh perangkat nyata dengan data terbatas sebagai mesin Turing universal secara literal. Komputer fisik mempunyai memori dan waktu terbatas. Ungkapan bahwa komputer modern universal biasanya merujuk ke organisasi dan model kemampuan yang dapat diperluas secara ideal, bukan jaminan mengeksekusi masukan sepanjang berapa pun pada sebuah benda dengan kapasitas tetap.

### Universal Turing machine dan perdebatan program tersimpan

Sebuah mesin Turing universal menerima representasi mesin lain bersama masukannya, lalu mensimulasikan proses mesin tersebut. Dalam pembelajaran formal, kita sering menyebut pita suatu bentuk memori.

Piccinini membedakan pita dari komponen memori internal yang terpisah secara fungsional dari input dan output. Karena itu, ia tidak menggolongkan mesin Turing universal literal sebagai komputer program tersimpan dalam pengertian arsitektural ketatnya.

Ini bukan sanggahan terhadap teorema universalitas mesin Turing. Ini perbedaan kategori mekanistik.

Pembedaan tersebut juga mencegah kesimpulan historis yang tergesa-gesa: menemukan gagasan mesin universal abstrak tidak identik dengan menjelaskan atau membangun arsitektur komputer program tersimpan praktis.

### Program yang mengubah dirinya

Mesin dengan memori instruksi yang dapat ditulis mungkin dapat mengubah kendaraan instruksinya sendiri. Kegiatan itu juga perlu aturan dan mekanisme tertentu.

Sebagai ilustrasi, anggap slot instruksi 0 mula-mula memerintahkan tambah 1. Suatu proses internal dapat menggantinya menjadi tambah 2 sebelum pelaksanaan selanjutnya.

Kemampuan mengubah program memungkinkan hasil berbeda tanpa perangkat fisik dirakit ulang. Tetapi aktivitas itu sendiri tidak membuktikan kemampuan menghitung fungsi di luar mesin Turing.

Piccinini pada hlm. 186 membahas kemungkinan perubahan program yang tidak diatur algoritma, termasuk klaim spekulatif terkait kejadian acak. Kita perlu membedakan kemungkinan spekulatif dari demonstrasi komputasi fungsi nonrekursif. Menghasilkan jejak acak yang tidak dapat diprediksi tidak dengan sendirinya menghitung suatu fungsi nonrekursif yang benar untuk setiap masukan.

Peluang, sumber daya, dan syarat keberhasilan dalam model harus ditetapkan secara formal sebelum membuat klaim kemampuan baru.

**Sumber.** K17 Bab 11 §§2.2–4 dan §6, hlm. 185–189, 191–193: jenis pemrograman, ROM, program tersimpan, universalitas, batas penggunaan, dan taksonomi UTM; contoh matematika dibuat baru.


## PCO01.08 — Hierarki fungsi dan tingkat abstraksi

### Mengapa memerlukan lapisan?

Hierarki berasal dari Yunani *hierarkhia*, susunan tingkatan otoritas. Dalam ilmu komputasi, istilah ini sering dipakai untuk hubungan tingkat yang dibangun atau dijelaskan dari tingkat lain.

Abstraksi berasal dari Latin *abstrahere*, menarik menjauh. Abstraksi memilih informasi relevan dan mengabaikan rincian tertentu tanpa menyatakan bahwa rincian itu tidak ada.

Petzold pada pengantar bukunya menjelaskan tujuan pendidikan komputer melalui susunan tingkat fisik sampai penyajian informasi. Ia bahkan memulai dari teknologi lama agar setiap tingkat dapat dipahami sebelum bertumpuk ke tingkat berikutnya. Kita mengambil pendekatan bertahap itu, tanpa mengklaim telah membaca pembahasan perangkat lengkap dalam K18.

Pada tahap sekarang, kita memisahkan tingkat berikut:

- **Fenomena fisik:** kendaraan dan interaksinya sehingga jenis masukan, penyimpanan dan keluaran benar-benar ada.
- **Operasi komponen:** fungsi transformasi dan penyimpanan yang ditentukan.
- **Instruksi mesin:** notasi yang mengarahkan organisasi pengolah.
- **Program dan notasi tingkat lebih tinggi:** prosedur dengan simbol yang lebih dekat dengan masalah.
- **Penggunaan:** tujuan dan penafsiran pengguna atas masukan dan keluaran.

Daftar ini adalah peta penjelasan, bukan susunan universal yang harus persis sama setiap perangkat.

### Abstraksi harus mempertahankan hubungan

Misalkan di tingkat model yang tinggi, prosedur $F$ menghitung kuadrat.

```math
F(x)=x^2.
```

Representasi $E(x)$ mengubah bilangan menjadi string yang diterima mesin. Program tingkat rendah $P$ mengubah string itu menjadi hasil. Dekoder $D$ mengubah kembali keluaran.

Hubungan yang kita inginkan:

```math
D(P(E(x)))=F(x).
```

Persamaan ini menyatakan bahwa menjalankan representasi rendah kemudian membaca hasil harus konsisten dengan perilaku yang dispesifikasikan pada tingkat tinggi.

Perhatikan batasnya. Jika $E$ hanya mewakili bilangan 0 sampai 7, dan keluaran mesin hanya menampung 0 sampai 15, maka kuadrat 4 bernilai 16 tidak dapat diwakili oleh hasil empat bit tanpa aturan tambahan.

Misalnya kita tetapkan hasil modulo 16:

```math
D(P(E(4)))=0,\qquad F(4)=16.
```

Keduanya tidak sama. Jadi sistem baru memenuhi spesifikasi yang lain, yaitu kuadrat modulo 16, bukan kuadrat bilangan asli secara umum.

Ini contoh mengapa abstraksi tidak boleh menutupi batas representasi yang memengaruhi makna.

### Operasi kompleks dan notasi

Kita sekarang membangun operasi kubik dari operasi yang sudah tersedia. Anggap operasi primitif KALI menghasilkan hasil tepat selama di dalam domain yang sah.

Operasi tingkat tinggi:

```math
C(x)=x^3.
```

Penjabaran:

1. Tetapkan $t=x\times x$.
2. Tetapkan $r=t\times x$.
3. Kembalikan $r$.

Untuk $x=3$:

```math
t=3\times3=9.
```

```math
r=9\times3=27.
```

Bukti:

```math
r=(x\times x)\times x=x^3.
```

Operasi baru tidak memerlukan gerbang yang langsung bernama kubik. Ia dapat dibangun dari operasi yang sudah mempunyai kontrak.

Namun, program yang menyatakan kubik tidak bisa memberi jaminan hasil tepat jika register hanya menyimpan lima bit dan operand menghasilkan nilai di atas 31. Syarat domain harus ikut disusun.

### Penerjemahan antarnotasi

Penerjemah kode adalah program yang mengubah representasi suatu program ke representasi lain. Istilah compiler berasal dari Latin *compilare* melalui pemakaian modern kata *compile*, menghimpun atau menyusun. Assembler berkaitan dengan kata Inggris *assemble*, menyusun bersama.

Untuk pengantar, bayangkan notasi tingkat tinggi menyediakan perintah GANDAKAN-LALU-TAMBAH-1. Mesin rendah hanya menerima GANDAKAN dan TAMBAH-1.

Jika register A semula menyimpan $x$, penerjemah dapat menghasilkan dua perintah:

```math
A\gets2A.
```

```math
A\gets A+1.
```

Jejaknya memberi $2x+1$. Ini sama dengan definisi operasi tinggi.

Penerjemah benar terhadap fragmen notasi ini jika untuk setiap masukan yang memenuhi batas, hasil penjabaran sama dengan hasil yang dikehendaki.

Tidak semua terjemahan program akan mengikuti bentuk sesederhana dua instruksi. Di bab compiler kelak kita akan mempelajari bahasa, ruang nama, representasi menengah, aturan penerjemahan, dan pengujian lebih mendalam.

### Penyimpanan logis dan fisik

Virtual berasal dari Latin *virtus*, kemampuan atau daya, melalui kata *virtualis*. Dalam komputasi, alamat virtual membantu memisahkan lokasi yang terlihat dalam model program dari pengaturan tempat penyimpanan aktual.

Buat model dengan nama lokasi $L_0,L_1$. Pada suatu waktu, mekanisme pemetaan menempatkannya pada slot fisik 7 dan 9.

```math
m(L_0)=7,\qquad m(L_1)=9.
```

Jika nilai yang dapat dibaca melalui $L_0$ adalah 12, lalu lokasi itu dipindah ke slot 4, pengelola harus mempertahankan hubungan pembacaan yang benar.

```math
m'(L_0)=4.
```

Jika data berhasil dipindah dan pemetaan diperbarui, pembacaan melalui $L_0$ masih memberi 12. Program tidak perlu memakai nomor tempat fisik lama.

Ini hanya ilustrasi pemisahan nama dan tempat. Pada komputer nyata, memori virtual tidak berarti penyimpanan tak terbatas. Pengaturan terjemahan alamat runtime lazimnya merupakan kerja bersama sistem operasi dan perangkat pengelola memori (MMU); compiler tidak secara umum menerjemahkan semua alamat virtual menjadi alamat fisik saat program berjalan.

Piccinini pada hlm. 189 memakai sketsa hierarki yang terlalu menyederhanakan peran compiler dalam penentuan alamat fisik. Di sini kita mempertahankan pokok ide pemisahan alamat dan tempat, bukan uraian sketsa tersebut sebagai spesifikasi komputer modern.

Pengantar Petzold, hlm. iv–v, menekankan bahwa perbedaan memori dan penyimpanan berkaitan dengan keterbatasan teknologi dan manfaat membuat lapisan. Dalam pengenalan ini, jangan menganggap semua memori selalu sementara atau semua penyimpanan selalu lambat; sifat aktual bergantung pada media dan organisasi.

### Apakah program mengerti?

Ketika pengguna memberi nama operasi KUADRAT, kita mungkin mengatakan aplikasi mengerti perintah. Pada tingkat pedagogis, pernyataan itu bisa menjadi singkatan bahwa mekanisme mengerjakan transformasi yang diinginkan.

Dalam penjelasan mekanistik, kita perlu menjelaskan lebih tepat. Nama didekode, diterjemahkan, atau ditangani oleh bagian yang mempunyai fungsi tertentu. Keberhasilan pengolahan kendaraan tidak dengan sendirinya membuktikan pemahaman manusiawi atau makna eksternal.

**Epistemologi.** Persamaan kesetaraan antarrepresentasi dapat menjadi bukti formal. Keberadaan mekanisme fisik yang menjalankan setiap peran memerlukan bukti implementasi. Penafsiran bahwa sistem memahami makna merupakan klaim berbeda lagi.

**Sumber.** K17 Bab 11 §5 hlm. 189–191, mengenai hierarki fungsional, notasi kompleks, operasi dan alamat virtual, serta K18 Preface hlm. iv–v, mengenai pendekatan penjelasan bertingkat. Seluruh model alokasi dan penerjemahan di sini orisinal.

## PCO01.09 — Hipotesis komputasional tentang kognisi dan pengujiannya

### Model bukan identitas

Kognisi berasal dari Latin *cognitio*, pengenalan atau pengetahuan. Hipotesis berasal dari Yunani *hypothesis*, sesuatu yang diletakkan sebagai dasar untuk penyelidikan.

Ada perbedaan antara membuat model komputasi dari perilaku suatu sistem dan mengatakan bahwa sistem itu sendiri melakukan komputasi dengan mekanisme tertentu.

Kita bisa menulis simulasi matematis pertumbuhan tanaman. Simulasi melaksanakan operasi pada representasi mengenai tanaman. Dari keberhasilan simulasi tersebut tidak langsung menyusul kesimpulan bahwa akar tanaman menyimpan instruksi program komputer digital.

Serupa dengan itu, model komputasi otak dapat berguna tanpa otomatis menjadi bukti bahwa otak memiliki organisasi yang identik dengan pemroses digital tertentu.

### Kekuatan hipotesis

Piccinini menyusun sejumlah tesis tentang otak pada Bab 11. Kita dapat menyajikannya sebagai beberapa pertanyaan yang makin spesifik:

- Apakah otak memiliki proses yang menangani informasi dan kontrol, dalam arti luas?
- Apakah aktivitasnya merupakan komputasi dalam definisi mekanistik yang relevan?
- Apakah bagian-bagiannya melaksanakan operasi seperti gerbang Boolean atau mesin keadaan berhingga?
- Apakah ia menjalankan program digital yang dapat diubah?
- Apakah program-program tersebut tersimpan secara internal dalam organisasi yang sesuai?
- Apakah ia merupakan mekanisme komputasi universal digital menurut model yang tepat?
- Apakah ia terutama merupakan mekanisme komputasi analog menurut pengertian yang relevan?

Daftar itu tidak membuktikan satu pun tesis. Ia menunjukkan bahwa tiap tesis memiliki komitmen empiris yang berbeda.

Hindari membaca daftar sebagai rantai implikasi mutlak. Sebuah mesin universal abstrak tidak harus memiliki arsitektur program tersimpan dalam penggolongan ketat sebelumnya. Tesis analog adalah alternatif terhadap sejumlah klaim digital, bukan langkah universal setelah klaim digital.

Memahami bahwa sistem termasuk jejaring unit yang saling terhubung juga tidak cukup untuk memilih antara semua tesis. Komputer digital sendiri bisa berisi jejaring komponen yang saling berhubungan. Pada bab khusus analog dan jaringan, kita akan memperinci perbedaan itu.

### Enam pertanyaan mekanistik

Jika seseorang mengklaim bahwa suatu sistem biologis, atau mekanisme lain yang belum dipahami, merupakan pengolah digital, berikut pertanyaan yang perlu dipikirkan.

**1. Kendaraan.** Kejadian apa yang dianggap sebagai digit? Apa bukti bahwa mekanisme membedakan jenisnya secara andal?

**2. Operasi.** Transformasi apa yang dilakukan terhadap digit itu? Bagian apa yang menjalankan transformasi?

**3. Urutan.** Apa yang membedakan posisi pertama, kedua, dan berikutnya? Tanpa itu, klaim pengolahan string membutuhkan penjelasan tambahan.

**4. Komposisi.** Bagaimana operasi bagian terorganisasi menjadi operasi yang lebih besar? Apakah komunikasi antara bagian memenuhi kontrak yang diperlukan?

**5. Penyimpanan.** Jika hipotesis memerlukan memori, kondisi atau bagian mana yang menyimpan isi? Jika hipotesis memerlukan program tersimpan, mana yang memegang kendaraan instruksi?

**6. Kontrol.** Bagaimana mesin memilih kegiatan berikutnya, terutama bila urutan berubah berdasarkan keadaan atau input?

Pertanyaan itu diadaptasi dari K17 hlm. 195–196. Bentuk pertanyaan kita bukan prosedur eksperimen biologis tertentu; tujuannya membedakan jenis bukti yang akan dibutuhkan.

### Dua model yang sama pada sebagian pengamatan

Mari gunakan contoh formal tanpa membuat klaim tentang otak nyata.

Sistem X dideskripsikan oleh fungsi identitas:

```math
f(x)=x,\qquad x\in\{0,1\}.
```

Sistem Y memiliki bit internal $q$, dimulai dari nol, dengan fungsi:

```math
g(q,x)=q\oplus x.
```

Keadaannya diperbarui setelah keluaran:

```math
q'=q\oplus x.
```

Jika hanya menguji masukan tunggal 0 atau 1 secara terpisah dari keadaan awal, kedua model tampak identik. Untuk Y dengan $q=0$:

```math
g(0,x)=x.
```

Kita sekarang pilih jejak masukan $1,1$ tanpa mengatur ulang keadaan.

X memberikan $1,1$. Y pada langkah pertama:

```math
y_0=0\oplus1=1,\qquad q_1=1.
```

Langkah kedua:

```math
y_1=1\oplus1=0.
```

Maka keluaran Y adalah $1,0$. Pada pengujian ini, model mempunyai prediksi berbeda.

**Epistemologi.** Prediksi berbeda memungkinkan pengamatan membedakan model-model tersebut bila kondisi pengujian terpenuhi. Pengamatan yang cocok dengan salah satu model tidak membuktikan bahwa tidak ada model lain yang cocok.

### Bukti, asumsi dan pengujian ulang

Sebuah hipotesis mekanistik harus lebih dari pernyataan bahwa ada fungsi matematika yang dapat dicocokkan dengan data yang sudah diketahui.

Pilih contoh hipotetis perangkat dengan keluaran $1,0,1,0$ selama empat langkah. Kita dapat membuat model penghasil bit bergantian:

```math
q_{t+1}=1-q_t,\qquad y_t=q_t.
```

dengan $q_0=1$.

Namun, model lain dapat menghasilkan empat bit tersebut dengan membaca daftar keluaran tetap, lalu berhenti. Kedua model cocok dengan data empat langkah tetapi berbeda pada langkah kelima.

Keberhasilan kecocokan awal tidak menentukan mekanisme. Untuk menguji gagasan yang berbeda, kita perlu menghasilkan prediksi baru, mengamati bagian relevan, memeriksa kondisi, dan memilih pengujian yang tidak hanya menyesuaikan ulang model.

### Sejarah gagasan dan batas hari ini

Piccinini membahas gagasan McCulloch dan Pitts tentang neuron sebagai unit operasi Boolean, gagasan von Neumann terkait pengolahan laju aktivitas, serta keterbatasan masing-masing dalam menjelaskan organisasi dan ketelitian yang dibutuhkan.

Kita mempelajari contoh sejarah ini sebagai hipotesis mekanistik yang mempunyai syarat. Jangan menjadikannya fakta bahwa neuron sungguhan adalah gerbang logika identik atau bahwa seluruh kognisi telah terbukti mengikuti arsitektur digital tertentu.

Frasa arsitektur von Neumann sering dipakai dengan makna yang luas. Ketika menguji klaim kognitif, istilah itu harus diperjelas: apakah yang diklaim menyangkut penyimpanan instruksi, penggunaan memori, kontrol, representasi digit atau sifat lain?

Satu hipotesis bisa salah tentang susunan modern komputer digital tetapi masih membuka alternatif komputasi lain. Sebaliknya, menyebut mekanismenya berbeda dari komputer desktop tidak menghapus tanggungan empiris untuk menjelaskan kapasitas komputasi yang diklaim.

**Noncontoh inferensi.** Jika simulasi digital suatu sistem berhasil mendeskripsikan sebuah pengamatan, itu tidak cukup untuk menetapkan bahwa sistem yang disimulasikan mempunyai memori program atau komponen instruksi. Sifat komputasi model dan sifat mekanistik target adalah klaim terpisah.

**Sumber.** K17 Bab 11 §§6–9 hlm. 191–197, mengenai taksonomi tesis, syarat mekanistik, bukti, dan batas penggolongan arsitektur. Semua eksperimen di atas merupakan model pemikiran yang dibuat khusus untuk latihan, bukan pengukuran biologis.


## Latihan bertahap

### A. Alat bantu, kalkulator dan prosedur otomatis

**1.** Seorang pengguna memindahkan sendiri semua penanda alat hitung. Apa kategori yang paling sesuai menurut pembedaan mekanistik bab ini?

**2.** Perangkat menerima dua bilangan dan satu perintah tambah. Ia menghasilkan jumlah lalu menunggu masukan baru. Apa yang dapat dan belum dapat disimpulkan tentang kemampuannya?

**3.** Dua operasi kalkulator ialah $f(x,y)=x+y$ dan $g(x,y)=x-y$. Pengguna memasukkan 7 ditambah 8, lalu kurang 4. Tentukan nilai antara dan nilai akhir.

**4.** Mesin penambahan berulang mempunyai $x=6,n=4$, awal $j=s=0$. Tulis jejak $(j,s)$ lengkap.

**5.** Berikan invarian dan bukti singkat terminasi untuk prosedur pada latihan 4.

**6.** Apa hasil prosedur penambahan berulang bila $x=8,n=0$?

**7.** Mesin menyimpan hasil antara dengan empat bit unsigned (bilangan bulat 0–15), ditetapkan tanpa pengolahan limpahan. Dapatkah pembuktian operasi penambahan berulang memastikan mesin memberi hasil 18 untuk $x=6,n=3$?

**8.** Satu mesin secara otomatis melakukan seratus langkah prosedur tetap, tanpa dapat menerima daftar instruksi baru. Apakah banyaknya langkah membuktikan bahwa mesin dapat diprogram ulang?

**9.** Sebutkan tiga peran berbeda antara input, pemrosesan, dan penyimpanan dalam contoh penambahan otomatis.

**10.** Mengapa mengatakan bahwa kalkulator tidak universal berbeda dari mengatakan bahwa kalkulator tidak menghitung?

### B. Pemrograman dan organisasi instruksi

**11.** Kotak menyediakan soket penghubung yang dapat dipasang kembali untuk mengubah urutan beberapa operasi secara rutin. Jenis pemrograman apa yang dicontohkan?

**12.** Kotak menerima daftar instruksi baru berupa kendaraan digital tanpa manusia memasang ulang hubungan komponen. Jenis pemrograman apa yang dicontohkan?

**13.** Misalkan $A(x)=x+3$, $B(x)=2x$. Hitung $B(A(4))$ dan $A(B(4))$.

**14.** Tentukan bentuk umum dari kedua fungsi komposisi latihan 13. Apakah ada bilangan asli yang memberi hasil sama?

**15.** Misalkan $A(x)=x+2$ dan $B(x)=x+5$. Apakah urutan kedua operasi mengubah nilai final? Buktikan.

**16.** Fungsi program berisi kondisi: jika $x=0$, beri 7; lainnya beri $x+2$. Tentukan hasil pada masukan 0, 2 dan 9.

**17.** Jejak program bila kondisi $x=0$ mengarah ke operasi C, selain itu ke operasi D. Bila masukan 6, operasi mana dijalankan? Apakah cukup mengetahui ini untuk menyimpulkan universalitas?

**18.** Mesin membaca seluruh daftar instruksi dari media input yang dapat diganti dan tidak menyimpan daftar pada memori internal. Jenis program lunak apa ini menurut taksonomi?

**19.** Mesin lain menyalin daftar instruksi yang diterimanya ke memori internal. Bagaimana perbedaannya dengan latihan 18?

**20.** Sebuah kalkulator harus dibongkar, rangkaian permanen diganti dan dirakit ulang agar dapat menjalankan operasi berbeda. Mengapa ini belum tentu pemrograman keras dalam arti penggunaan biasa?

### C. Program tersimpan dan universalitas

**21.** Mesin mengambil instruksi dari ROM internal yang tidak dapat ditulis ulang melalui operasi normal, dan tidak ada sarana memasok program berbeda. Sebutkan status dua sifat: program tersimpan dan kemampuan diprogram ulang.

**22.** Mesin mempunyai memori program yang dapat ditulis tetapi hanya boleh menjalankan empat operasi lurus yang dipilih. Mengapa tidak cukup memahami ini sebagai universal?

**23.** Perangkat tiga bit menerima semua delapan pola masukan dan mengeluarkan satu bit. Berapa banyak fungsi deterministik pada domain itu?

**24.** Perangkat dua bit yang keluaran dua bit memiliki empat masukan dan empat kemungkinan keluaran. Berapa banyak fungsi deterministik pada domain tersebut?

**25.** Sebuah perangkat dengan memori 16 lokasi sedang kehabisan ruang untuk program atau data. Apakah bukti universalitas dari model matematisnya membatalkan keterbatasan fisik?

**26.** Dalam taksonomi Piccinini, mengapa mesin Turing universal abstrak tidak harus digolongkan sebagai program tersimpan arsitektural?

**27.** Jelaskan perbedaan mesin yang menjalankan satu algoritma khusus dan mesin yang mempunyai kemampuan serbaguna.

**28.** Program menimpa satu instruksi tambah 2 menjadi tambah 3. Bila register semula 10, tentukan hasil pelaksanaan instruksi baru. Apakah perubahan itu membuktikan kemampuan melampaui komputasi Turing?

**29.** Jika satu generator menghasilkan hasil acak, apakah ketidakpastian ini membuktikan ia menghitung fungsi nonrekursif dengan benar pada setiap masukan?

**30.** Sebutkan satu contoh hipotetis mesin universal secara abstrak tetapi tidak program tersimpan menurut definisi arsitektural ketat bab ini.

### D. Hierarki dan abstraksi

**31.** Apakah mengetahui fungsi komputasi suatu komponen cukup untuk menyimpulkan material fisik pembuatnya?

**32.** Operasi tinggi $F(x)=3x+4$ diterjemahkan menjadi GANDATIGA lalu TAMBAH-4. Hitung hasil pada 7 dan buktikan komposisinya.

**33.** Apakah terjemahan TAMBAH-4 lalu GANDATIGA dari latihan 32 setara? Uji pada 7.

**34.** Jika nilai disimpan dalam tiga bit tanpa hasil lebih dari 7, apakah prosedur kuadrat dapat menjamin hasil tepat 9 pada input 3? Jelaskan.

**35.** Bila spesifikasi sengaja menghendaki kuadrat modulo 8, tentukan hasil pada input 3 dan 5.

**36.** Model tinggi $F(x)=x^2+1$ dibentuk dari KALI dan TAMBAH-1. Tulis urutan dua langkah dan hitung untuk 4.

**37.** Pada model alamat, $m(L)=5$ dan slot 5 berisi 13. Setelah dipindahkan ke slot 8, aturan apa yang diperlukan agar pembacaan L tetap 13?

**38.** Terjadi perubahan pemetaan dari slot 5 ke 8, tetapi data yang berada di 8 adalah 2. Apa pembacaan setelah perubahan? Apakah kontrak pemindahan berhasil?

**39.** Jelaskan perbedaan antara penerjemahan program menjadi representasi lain dan mekanisme yang benar-benar menjalankan hasil terjemahan.

**40.** Mengapa istilah penyimpanan virtual tidak otomatis berarti kapasitas fisik tak terbatas?

### E. Hipotesis kognitif dan bukti

**41.** Simulasi digital gerak benda sesuai lintasan benda yang diamati. Apakah bukti tersebut cukup untuk menggolongkan benda sebagai komputer digital?

**42.** Seorang peneliti menyatakan otak merupakan jaringan unit yang terhubung. Apakah pernyataan ini menetapkan bahwa jaringan tersebut adalah organisasi program tersimpan? Jelaskan.

**43.** Model X memberi keluaran $x$. Model Y memberi $q\oplus x$ kemudian menyimpan hasil sebagai $q$, dengan $q_0=0$. Tentukan kedua jejak keluaran untuk input $1,0,0,1$.

**44.** Tentukan apakah input tunggal 1 dari keadaan awal mampu membedakan X dan Y pada latihan 43.

**45.** Berikan input dua langkah yang membedakan X dan Y pada latihan 43; tunjukkan kedua hasil.

**46.** Generator Z memiliki $q_0=0$, $y_t=q_t$, $q_{t+1}=1-q_t$. Tulis lima keluaran pertama.

**47.** Generator L membaca daftar tetap $0,1,0,1$ lalu berhenti. Sampai kapan keluaran L cocok dengan Z pada latihan 46? Pengamatan apa yang dapat membedakannya?

**48.** Seseorang mengklaim sistem melakukan operasi digital tetapi tidak menjelaskan apa yang dianggap sebagai digit atau bagaimana digit dibedakan. Pertanyaan mekanistik mana yang belum terjawab?

**49.** Satu hipotesis menyebut sistem mempunyai memori program. Sumber bukti apa yang lebih relevan daripada sekadar menemukan model prediktif input-output?

**50.** Mengapa istilah arsitektur von Neumann yang tidak diperjelas terlalu kabur untuk menjadi satu-satunya penentu benar-salahnya hipotesis kognitif?

## Kunci latihan

### A. Alat bantu, kalkulator dan prosedur otomatis

**1.** Alat bantu hitung. Orang menyediakan setiap perpindahan yang relevan, bukan mekanisme otomatis yang memilih dan mengerjakan rangkaian langkah.

**2.** Ia mampu menghitung operasi yang tersedia dalam kondisi yang ditetapkan. Informasi ini belum menunjukkan kapasitas melaksanakan prosedur baru, mengoordinasikan banyak langkah otomatis, atau universalitas.

**3.** Nilai antara $7+8=15$. Nilai akhir $15-4=11$.

**4.** Urutan keadaan $(j,s)$:

```math
(0,0),(1,6),(2,12),(3,18),(4,24).
```

Setiap langkah menaikkan penghitung satu dan menambahkan 6 pada hasil antara.

**5.** Invarian $s=6j$. Mula-mula keduanya nol. Setelah kenaikan satu langkah, $s'=6j+6=6(j+1)=6j'$. Besaran $4-j$ berkurang satu setiap iterasi dan berhenti pada nol.

**6.** Syarat lanjut $j<n$ sejak awal salah, sehingga tidak ada penambahan. Hasil 0.

**7.** Tidak. Nilai 18 berada di luar rentang penyimpanan. Bukti formal pada bilangan bulat tidak menjamin implementasi empat bit memenuhi spesifikasi tanpa aturan limpahan atau representasi tambahan.

**8.** Tidak. Panjang otomatisasi tidak membuktikan bahwa prosedur bisa diubah. Mesin dapat mengikuti satu prosedur yang sudah tetap.

**9.** Masukan membawa $x,n$. Pemroses melakukan penambahan dan perubahan penghitung. Penyimpanan mempertahankan $j,s$ dari satu langkah ke langkah berikutnya.

**10.** Kalkulator dapat mentransformasi operand sesuai beberapa aturan. Ketiadaan universalitas membatasi kelas fungsi yang dapat ditangani, bukan meniadakan komputasi sederhana.

### B. Pemrograman dan organisasi instruksi

**11.** Program keras, karena hubungan yang menentukan rangkaian operasi diubah melalui konfigurasi fisik yang memang dirancang untuk pemrograman.

**12.** Program lunak. Mekanisme menanggapi kendaraan instruksi baru tanpa mengubah susunan komponen fisik secara manual.

**13.**

```math
B(A(4))=2(4+3)=14.
```

```math
A(B(4))=2\cdot4+3=11.
```

**14.** Bentuk umum masing-masing $2x+6$ dan $2x+3$. Selisihnya 3 untuk setiap $x$, sehingga tidak ada bilangan asli yang menyamakannya.

**15.** Kedua komposisi menghasilkan $x+7$.

```math
B(A(x))=(x+2)+5=x+7.
```

```math
A(B(x))=(x+5)+2=x+7.
```

Kesimpulannya berlaku pada domain yang memungkinkan semua operasi dilakukan tepat.

**16.** Untuk 0 gunakan cabang pertama, hasil 7. Untuk 2 dan 9 gunakan cabang lain, hasil 4 dan 11.

**17.** Operasi D, karena 6 tidak sama dengan nol. Satu percabangan ini belum menunjukkan kemampuan umum untuk melaksanakan seluruh prosedur yang efektif.

**18.** Program lunak eksternal, karena program datang dari media input dan tidak ditempatkan pada memori internal terpisah menurut definisi kasus.

**19.** Program lunak internal. Daftar instruksi disalin ke dalam penyimpanan program dan diterima pemroses dari lokasi tersebut.

**20.** Penggantian permanen di luar mekanisme pemrograman yang disediakan dapat dianggap membangun atau memodifikasi mesin, bukan memprogramnya dalam penggunaan rutin. Batas harus didefinisikan relatif terhadap cara penggunaan.

### C. Program tersimpan dan universalitas

**21.** Terdapat program tersimpan, karena instruksi tersedia dari penyimpanan internal. Namun tidak ada kemampuan pemrograman ulang melalui operasi normal yang ditetapkan.

**22.** Kemampuan memilih empat operasi terbatas tidak membuktikan bahwa setiap prosedur efektif dapat direpresentasikan dan berjalan pada model tersebut. Cakupan program dan sumber daya ideal harus diperiksa.

**23.** Masing-masing dari delapan masukan bisa dipetakan secara independen ke 0 atau 1. Banyak fungsi:

```math
2^8=256.
```

**24.** Empat pilihan keluaran untuk tiap-tiap dari empat masukan:

```math
4^4=256.
```

Meski angka kebetulan sama seperti latihan 23, bentuk domain dan kodomainnya berbeda.

**25.** Tidak. Model ideal dapat memerlukan sumber daya di atas kapasitas perangkat tertentu. Bukti abstrak tidak menjamin instalasi fisik mampu memperluas memori tanpa batas.

**26.** Dalam taksonomi ketat tersebut, program pada pita tidak disimpan pada komponen memori internal terpisah dari input-output. Ini bukan penolakan terhadap kemampuan universal mesin Turing.

**27.** Mesin khusus menjalankan prosedur yang ditentukan untuk tugas tertentu. Mesin serbaguna menyediakan fasilitas lebih fleksibel untuk bermacam tugas, tetapi tingkat keserbagunaan saja belum menjadi bukti universalitas formal.

**28.** Hasil baru $10+3=13$. Kemampuan mengubah instruksi adalah satu sifat organisasi; perubahan aritmetis ini tidak menyatakan komputasi nonrekursif.

**29.** Tidak. Hasil acak yang tidak dapat diramalkan tidak identik dengan prosedur yang secara benar menghitung suatu fungsi di luar kelas Turing untuk semua input. Diperlukan definisi target dan bukti hubungan keluaran terhadap fungsi itu.

**30.** Mesin Turing universal literal dengan pita tempat masukan dan representasi program berada bersama. Ia merupakan model abstrak universal, tetapi tidak mempunyai organisasi memori program terpisah menurut definisi arsitektural ketat Piccinini.

### D. Hierarki dan abstraksi

**31.** Tidak. Fungsi yang sama dapat diwujudkan melalui beragam media jika perbedaan kendaraan dan transformasi yang relevan dipertahankan.

**32.** Dari 7, GANDATIGA memberi 21, lalu TAMBAH-4 memberi 25. Bentuk umumnya $(3x)+4$, sama dengan definisi $F$.

**33.** Tidak. Masukan 7 menghasilkan $3(7+4)=33$. Bentuk umum $3x+12$ berbeda dari $3x+4$.

**34.** Tidak. Walaupun kuadrat 3 adalah 9, nilainya tidak termasuk 0–7. Model representasi memerlukan perluasan atau perubahan spesifikasi.

**35.** Hasil untuk 3 adalah $9\bmod 8=1$. Untuk 5, hasil $25\bmod8=1$.

**36.** Tetapkan $t=x\times x$, lalu $r=t+1$. Untuk 4, $t=16$ kemudian $r=17$.

**37.** Data 13 harus berada di slot 8 dan pemetaan diperbarui menjadi $m'(L)=8$ sebelum pembacaan yang hendak dipertahankan. Bila aturan itu dipenuhi, nama L tetap memberikan nilai 13.

**38.** Pembacaan menjadi 2. Kontrak mempertahankan nilai gagal meskipun nama logisnya tetap sama.

**39.** Penerjemah menghasilkan representasi program yang diharapkan memiliki perilaku ekuivalen. Mekanisme eksekusi menjalankan representasi tersebut. Kesalahan penerjemahan dan kesalahan pelaksanaan merupakan dua kemungkinan kegagalan yang berbeda.

**40.** Pemetaan lokasi logis memberi kebebasan penamaan dan penempatan, tetapi setiap data yang benar-benar disimpan membutuhkan sumber daya fisik. Kapasitas serta kebijakan pemindahan tetap terbatas.

### E. Hipotesis kognitif dan bukti

**41.** Tidak. Keberhasilan model digital menyatakan bahwa model dapat mendeskripsikan lintasan, bukan bahwa benda mempunyai fungsi pengolahan kendaraan secara digital.

**42.** Tidak. Susunan jejaring belum menetapkan jenis kendaraan, operasi, penyimpanan instruksi dan kontrol. Butuh bukti lebih spesifik.

**43.** X hanya mengulang input, jadi keluarannya $1,0,0,1$. Y berawal dari 0 dan menyimpan hasil XOR setiap langkah; keluarannya $1,1,1,0$.

**44.** Tidak. X memberi 1, Y memberi $0\oplus1=1$ saat awal.

**45.** Input $1,1$ memberi X keluaran $1,1$. Y memberi $1,0$ karena keadaan setelah langkah pertama 1 dan $1\oplus1=0$ pada langkah berikutnya.

**46.** Karena keadaan berbalik setiap langkah dari keadaan 0, lima keluarannya $0,1,0,1,0$.

**47.** L cocok sampai empat keluaran. Z memprediksi keluaran kelima 0 sedangkan L berhenti. Pengamatan apakah keluaran kelima tersedia tanpa memulai ulang dapat membedakan dua model dalam kondisi yang ditetapkan.

**48.** Pertanyaan tentang kendaraan digital. Harus diketahui kejadian apa yang dianggap digit dan dasar empirik bahwa jenisnya dapat dibedakan mekanisme yang diklaim.

**49.** Bukti bagian atau keadaan yang menyimpan instruksi, bagaimana keadaan itu dapat dipertahankan dan diambil, serta pengaruhnya terhadap pengolah dan kontrol. Model input-output saja tidak menetapkan organisasi internal.

**50.** Label luas tidak mengidentifikasi fungsi mana yang diklaim ada atau tidak ada. Pengujian perlu klaim spesifik tentang kendaraan, operasi, urutan, komposisi, memori dan kontrol.


## Evaluasi mandiri

Setiap soal bernilai 4 poin. Target 32/40 dengan jawaban pada E3, E6 dan E10 benar, supaya kita tidak mengabaikan diskusi kapasitas, abstraksi, dan bukti mekanistik.

**E1.** Mesin menghitung $x^2+2x$ memakai perkalian dan penjumlahan tetap. Pengguna harus memberi perintah setiap operasi. Bandingkan perangkat itu dengan mesin yang dapat mengerjakan urutan otomatis, kemudian jelaskan apakah otomatisasi saja membuktikan ia dapat diprogram ulang.

**E2.** Prosedur jumlah berulang dengan $x=7,n=5$ berawal di $j=s=0$. Tulis invarian, jejak keadaan sampai berhenti dan alasan terminasi. Tentukan lebar bit minimum untuk menyimpan hasil nonnegatif tepatnya.

**E3.** Buat tiga contoh yang menunjukkan: program tersimpan tetapi tidak dapat diprogram ulang, pemrograman lunak eksternal tanpa program tersimpan ketat, dan program tersimpan serta dapat diprogram ulang tetapi tidak universal. Untuk setiap contoh, sebutkan alasan klasifikasinya.

**E4.** Operasi $A(x)=x+1$ dan $B(x)=3x$. Prosedur P menjalankan A, B, A. Prosedur Q menjalankan B, A, A. Tulis bentuk umum P dan Q serta tentukan hasil keduanya untuk $x=2$.

**E5.** Mesin dengan domain tiga bit dan kodomain dua bit dapat mewujudkan semua fungsi deterministik pada domain tersebut. Tentukan jumlah fungsi yang mungkin. Apakah pernyataan ini merupakan bukti universalitas komputasi klasik?

**E6.** Spesifikasi meminta $F(x)=2x^2$, untuk $x$ berupa bilangan asli kecil. Mesin melakukan KALI X dengan X lalu GANDAKAN dan hanya menyimpan empat bit hasil modulo 16. Hitung hasil spesifikasi dan mesin untuk $x=2$ dan $x=3$. Jelaskan batas kesetaraan.

**E7.** Sebuah lokasi logis L menunjuk slot 2 yang berisi 6. Sistem memindahkan L ke slot 7 yang tadinya berisi 4. Tulis kondisi yang perlu dipastikan agar sebelum dan sesudah pemindahan pembaca L mendapatkan 6. Apakah pemetaan lokasi saja cukup?

**E8.** Model X memberi keluaran $x$, sedangkan Y adalah mesin paritas kumulatif dimulai pada $q=1$ dengan pembaruan $q'=q\oplus x$ dan keluaran $y=q'$. Tentukan hasil untuk jejak $1,1,0,1$. Apakah pengujian satu langkah mula-mula dapat membedakan kedua model?

**E9.** Sebuah alat mengeluarkan $1,1,0,1$ dan berhenti. Model pertama mempunyai daftar keluaran tetap. Model kedua menghasilkan awalan tersebut, lalu terus menghasilkan 0. Pengamatan apa yang akan membedakan kedua model? Apakah kecocokan empat keluaran menetapkan mekanisme internal?

**E10.** Seorang pengamat menganggap bahwa karena sebuah simulasi program dapat memperkirakan respons kognitif manusia, otak pasti dapat diprogram ulang, mempunyai program tersimpan, dan merupakan komputer digital universal. Jelaskan tiga perbedaan klaim tersebut, beri sedikitnya tiga pertanyaan mekanistik yang relevan, dan sebutkan batas bukti simulasi.

## Pembahasan evaluasi

**E1.** Perangkat pertama membuat perhitungan tunggal berdasarkan perintah dari pengguna. Ia memerlukan koordinasi eksternal untuk merangkai kuadrat dan penambahan. Perangkat kedua mengoordinasikan langkah-langkah sendiri. Namun, prosedurnya bisa tetap tertanam dan tidak dapat diganti pada mekanisme penggunaan normal. Maka otomatisasi dan pemrograman ulang merupakan sifat berbeda.

**E2.** Invariannya $s=7j$. Jejak:

```math
(j,s)=(0,0),(1,7),(2,14),(3,21),(4,28),(5,35).
```

Besaran $5-j$ berkurang satu pada setiap langkah sampai nol. Nilai terbesar 35. Lima bit hanya memuat 0 sampai 31; enam bit memuat 0 sampai 63. Lebar minimum untuk hasil adalah enam bit, dengan representasi nonnegatif biasa.

**E3.** Contoh jawaban:
- Memori internal baca-saja berisi prosedur tetap, tanpa cara normal mengubah program. Ada program tersimpan, tetapi tidak program ulang.
- Mesin menerima daftar instruksi baru dari media luar dan mengambil instruksi langsung dari media tersebut. Ada pemrograman lunak eksternal tanpa memori program internal terpisah.
- Mesin menerima daftar program ke penyimpanan internal yang dapat ditulis, namun hanya dapat melaksanakan empat perintah atas data satu bit tanpa perluasan. Program tersimpan dan dapat ditulis ulang, tetapi pembatasan itu tidak memberi universalitas.
 
Kunci soal: memperlakukan ketiga sifat sebagai kondisi tersendiri.

**E4.** P:

```math
P(x)=A(B(A(x)))=3(x+1)+1=3x+4.
```

Q:

```math
Q(x)=A(A(B(x)))=3x+2.
```

Pada masukan 2, P menghasilkan 10, Q menghasilkan 8.

**E5.** Delapan masukan dan empat keluaran yang mungkin. Setiap baris tabel fungsi mempunyai empat pilihan, maka jumlah fungsi adalah:

```math
4^8=65\,536.
```

Tidak. Pernyataan mengenai semua fungsi pada domain tetap berhingga tidak menetapkan kemampuan mensimulasikan prosedur atas ukuran masukan sebarang.

**E6.** Untuk 2, spesifikasi $2\cdot2^2=8$, mesin memberi $8\bmod16=8$. Untuk 3, spesifikasi $2\cdot3^2=18$, mesin memberi $18\bmod16=2$. Pada domain nonnegatif yang dikehendaki, jika $2x^2<16$, hasil dapat sama. Karena masukan kelak dapat menghasilkan nilai lebih besar, mesin modulo 16 tidak memenuhi seluruh spesifikasi bilangan asli; kontrak perlu membatasi input atau memperluas representasi.

**E7.** Data bernilai 6 perlu ditulis ke slot 7 dan pemetaan L ditetapkan menunjuk 7 pada tahap pembaruan yang tepat, sehingga nilai yang dibaca tidak salah. Apabila hanya mengubah alamat, pembaca akan menemukan isi lama slot 7 yaitu 4. Dalam sistem dengan pembacaan bersamaan, konsistensi waktu perubahan juga perlu dicakup.

**E8.** X menyalin masukan, hasil $1,1,0,1$. Untuk Y, dari $q_0=1$ XOR dengan 1 menghasilkan 0. Kemudian XOR dengan 1 memberi 1; XOR dengan 0 mempertahankan 1; XOR dengan 1 memberi 0. Jadi Y memberi $0,1,1,0$.

Pada langkah mula-mula, input 1 memberi X hasil 1 dan Y hasil 0. Ini sudah membedakan model jika kondisi awal yang diberikan benar.

**E9.** Setelah empat keluaran, periksa apakah perangkat berhenti atau menyediakan keluaran nol pada tahap kelima. Kedua model berbeda di sana. Empat keluaran saja cocok dengan keduanya dan tidak menetapkan cara internal menghasilkan awalan.

**E10.** Dapat diprogram ulang berarti organisasi menyediakan cara menerima prosedur berbeda. Program tersimpan berarti terdapat penyimpanan internal instruksi yang dikelola pemroses dalam penggolongan ketat. Universalitas digital berarti kemampuan formal yang lebih kuat daripada sejumlah tugas prediktif.

Pertanyaan relevan antara lain: kejadian apa yang benar-benar merupakan digit, bagaimana komponen melaksanakan operasi terhadap digit, di mana program disimpan, dan bagaimana kontrol mengambil serta memilih instruksi. Perlu bukti struktur dan fungsi dari target. Kecocokan simulasi merupakan bukti tentang kecukupan model pada pengamatan yang dilakukan; tidak sendirinya menetapkan semua sifat mekanistik yang diklaim.

## Rangkuman

- Alat bantu hitung, kalkulator otomatis, dan pengolah prosedur dapat dibedakan melalui organisasi serta kelas kapasitasnya.
- Program keras mengubah hubungan yang memang disediakan bagi konfigurasi; program lunak menyediakan kendaraan instruksi tanpa perubahan manual hubungan komponen.
- Program tersimpan, dapat diprogram ulang, serbaguna, dan universal bukan sinonim. Model ideal harus dibedakan dari mesin fisik yang terbatas.
- Hierarki memungkinkan suatu operasi kompleks dibangun dari operasi yang lebih sederhana. Kesetaraan harus mempertahankan representasi, domain, dan kondisi pelaksanaan.
- Model komputasi dari suatu target tidak otomatis menetapkan target merupakan komputer dengan arsitektur tertentu. Hipotesis mekanistik yang spesifik membutuhkan bukti sesuai organisasi dan fungsinya.

### Kredit sumber

K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, Bab 10 hlm. 176–180 dan Bab 11 hlm. 181–197, diperiksa langsung. K18 Charles Petzold, *Code*, Microsoft Press, 2000, Preface hlm. iv–v, [sampel resmi](https://www.microsoftpressstore.com/content/images/9780735611313/samplepages/9780735611313.pdf), diperiksa langsung pada dua halaman pengantar tersebut. Taksonomi mekanistik adalah posisi filosofis Piccinini, dengan batas istilah dan koreksi sketsa teknis yang telah dikemukakan. Latihan serta contoh formal adalah karya pedagogis baru, bukan reproduksi latihan sumber.
