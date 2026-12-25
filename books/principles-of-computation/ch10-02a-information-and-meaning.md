# Bab 10.2 A — Informasi, makna dan komputasi

Jika sebuah sensor memberikan angka, apa yang angka itu katakan tentang lingkungannya? Jika angka yang sama ditulis ke sebuah program, apakah ia mempunyai peran sama? Jika angka dipilih acak, apakah ia masih membawa informasi?

Untuk menjawabnya, kita perlu memisahkan makna dari ketidakpastian dan dari fungsi kendaraan. Ketiganya dapat berkaitan, tetapi tidak otomatis identik.

Bab ini membangun pembedaan itu secara bertahap. Pada bagian akhir, kita membahas enam tesis Piccinini, yang menjelaskan mengapa hubungan antara komputasi digital dan pengolahan informasi berbeda dari hubungan antara komputasi generik dan pengolahan informasi.

**Prasyarat.** Bab 2 tentang representasi dan peluang, Bab 9 tentang kendaraan medium-independen dan posisi mekanistik, serta Bab 10 sebelumnya tentang entropi, informasi timbal balik, dan saluran.

**Sumber utama.** K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Oxford University Press, Bab 14 hlm. 229–243 (PDF 240–254), dibaca langsung beserta transisi halaman dan bagian kesimpulan. Pembahasan teori serta posisi Grice, Dretske, Fresco dan Wolf mengikuti uraian K17 di bagian tersebut; tidak ada klaim bahwa tulisan-tulisan asli para penulis lain telah diperiksa dalam pelajaran ini. Semua contoh, bukti dan latihan dibuat baru.

## PCO10.07 — Informasi natural, konvensional dan representasi

### Tiga pertanyaan mengenai satu sinyal

Semantik berasal dari Yunani *sēmantikos*, berkaitan dengan tanda atau makna. Kita memakai istilah semantik untuk hubungan kendaraan dengan apa yang ditandainya.

Informasi Shannon berkaitan dengan ketidakpastian pemilihan sinyal dan hubungan statistiknya. Informasi natural atau alamiah berkaitan dengan hubungan yang dapat diandalkan antara suatu sinyal dan keadaan sumbernya. Informasi nonnatural mencakup representasi yang maknanya tidak harus cocok dengan kejadian aktual.

Pertimbangkan pesan hipotetis pada layar: LEMARI KOSONG.

Ada tiga pertanyaan:

1. Seberapa tidak terduga munculnya pesan tersebut dibanding kemungkinan pesan lain?
2. Apakah pesan ini berkorelasi andal dengan isi lemari yang sebenarnya?
3. Apa yang dimaksud pesan tersebut menurut sistem representasi yang berlaku?

Ketidakpastian statistik dapat dihitung jika kita mempunyai distribusi peluang. Hubungan natural membutuhkan bukti tentang keadaan sumber dan pembentukan sinyal. Makna representasi memerlukan penjelasan mengenai kode, konteks, fungsi atau dasar hubungan lain.

### Informasi Shannon tidak mengukur kebenaran pesan

Misalkan sistem hanya dapat menampilkan pesan P atau Q. Peluang masing-masing adalah:

```math
P(P)=\frac78,\qquad P(Q)=\frac18.
```

Informasi diri dari kejadian Q:

```math
I(Q)=-\log_2\frac18=3\text{ bit}.
```

Informasi diri P:

```math
I(P)=-\log_2\frac78=\log_2\frac87
\approx0.193\text{ bit}.
```

Jika pesan Q menyatakan suatu kebohongan, angka 3 bit itu tidak membuktikan kebohongan tersebut benar. Ia mengatakan bahwa Q relatif jarang dipilih dalam model peluang yang diberikan.

Demikian pula, suatu sinyal tanpa makna konvensional dapat mempunyai nilai informasi diri tinggi. Rumus tersebut tidak bertanya apakah manusia memahami maknanya.

Entropi rata-rata distribusi ini:

```math
H(X)=\frac78\log_2\frac87+\frac18\cdot3.
```

```math
H(X)\approx0.544\text{ bit}.
```

Perhatikan bahwa informasi diri satu hasil dan entropi rata-rata proses bukan nilai yang sama.

**Epistemologi.** Perhitungan ini adalah hasil matematis yang mengikuti distribusi asumsi. Menyatakan bahwa angka itu mengukur suatu perangkat nyata memerlukan data atau dasar empiris untuk distribusinya.

### Pembedaan Grice

Dalam uraian Piccinini, filsuf H. P. Grice membedakan dua penggunaan makna: natural dan nonnatural.

Makna natural pada pengertian Grice yang dibahas mempunyai hubungan dengan keadaan yang ditandai. Makna nonnatural memungkinkan sebuah tanda mempunyai arti tertentu walaupun keadaan aktual tidak sesuai.

Misalkan penanda mekanis rusak ketika tutup kotak terbuka, tetapi pada saat sehat posisinya berubah ketika tutup ditutup. Penanda dapat berkorelasi dengan keadaan tutup.

Sekarang buat peraturan bahwa tanda T pada layar berarti tutup tertutup. Jika layar menampilkan T ketika tutup terbuka, representasi itu salah. Namun, T masih mempunyai arti yang sama menurut peraturan.

Piccinini memperluas pembedaan ini. Ia tidak mensyaratkan korelasi natural selalu sempurna. Ia ingin mengakomodasi hubungan yang reliabel tetapi probabilistik, yang memungkinkan sinyal informatif tanpa memastikan kejadian yang ditandainya benar-benar terjadi.

Ini adalah perbedaan filosofis penting. Jangan menganggap pendekatan Piccinini sama persis dengan Grice.

### Informasi natural melalui korelasi

Korelasi berkaitan dengan kata Latin *correlatio*, hubungan bersama. Korelasi statistik adalah hubungan antara variabel dalam distribusi, tetapi hubungan statistik sesaat saja belum membuktikan bahwa sinyal dapat dipercaya pada keadaan baru.

Ambil sensor kelembapan hipotetis. Definisikan $W$ sebagai keadaan ruang lembap dan $S$ sebagai lampu sensor menyala.

Misalkan keadaan lembap memiliki peluang awal $1/5$. Ketika lembap, sensor menyala dengan peluang $9/10$. Ketika tidak lembap, sensor menyala dengan peluang $1/10$.

```math
P(W)=\frac15,\qquad P(S\mid W)=\frac9{10},
\qquad P(S\mid\neg W)=\frac1{10}.
```

Kita ingin mengetahui seberapa banyak pengamatan lampu mengubah inferensi tentang ruang.

**Langkah 1.** Hitung peluang ruang lembap dan lampu menyala.

```math
P(W\cap S)=\frac15\cdot\frac9{10}
=\frac9{50}.
```

**Langkah 2.** Hitung peluang ruang tidak lembap dan lampu menyala.

```math
P(\neg W\cap S)=\frac45\cdot\frac1{10}
=\frac4{50}.
```

**Langkah 3.** Gabungkan kedua cara lampu menyala.

```math
P(S)=\frac9{50}+\frac4{50}=\frac{13}{50}.
```

**Langkah 4.** Gunakan rumus Bayes.

```math
P(W\mid S)=\frac{P(W\cap S)}{P(S)}=\frac9{13}.
```

Lampu yang menyala mengangkat peluang lembap dari $1/5$ menjadi $9/13$, sekitar 69.2 persen.

Peluang lembap jika lampu tidak menyala juga dapat dihitung:

```math
P(W\cap\neg S)=\frac15\cdot\frac1{10}
=\frac1{50}.
```

```math
P(\neg S)=\frac{37}{50}.
```

```math
P(W\mid\neg S)=\frac1{37}.
```

Kita dapat membandingkan dua kondisi sinyal:

```math
P(W\mid S)-P(W\mid\neg S)
=\frac9{13}-\frac1{37}
=\frac{320}{481}.
```

Selisih ini menggambarkan seberapa berbeda peluang lembap dengan dan tanpa lampu menyala dalam model ini. Jika memakai peluang awal sebagai pembanding, selisihnya berbeda:

```math
P(W\mid S)-P(W)=\frac9{13}-\frac15
=\frac{32}{65}.
```

Kedua ukuran menjawab pertanyaan berbeda. Yang pertama membandingkan hadir dan tidak hadirnya sinyal. Yang kedua membandingkan pengamatan sinyal dengan ketidakpastian sebelum observasi.

Piccinini memakai gagasan perubahan peluang sebagai dasar kekuatan informasi natural yang bersifat probabilistik. Jangan menyamakan salah satu selisih di atas dengan jumlah bit Shannon.

### Informasi yang tidak memastikan keadaan aktual

Meskipun lampu menyala, ada kemungkinan ruang tidak lembap:

```math
P(\neg W\mid S)=1-\frac9{13}=\frac4{13}.
```

Jadi hubungan sensor adalah informatif tetapi tidak sempurna.

Dalam pendekatan Piccinini, sinyal dapat membawa informasi natural probabilistik yang valid: keadaan lembap lebih mungkin jika sinyal muncul. Ini tidak bermakna bahwa sinyal menjamin ruang sekarang lembap.

Perhatikan dua proposisi:

- Jika sensor menyala, peluang lembap menjadi lebih tinggi.
- Jika sensor menyala, ruang pasti lembap.

Proposisi pertama dapat benar dalam model sementara proposisi kedua salah. Kesalahan inferensi terjadi ketika kita mengubah klaim probabilistik menjadi klaim kepastian.

Dalam literatur yang dibahas K17, Dretske berfokus pada hubungan informasi natural yang sempurna dalam arti yang lebih ketat, sedangkan Piccinini ingin mempertahankan nilai penjelasan hubungan yang tidak sempurna. Perbedaan ini bukan lisensi untuk mengatakan bahwa setiap korelasi yang kebetulan diamati sudah merupakan hubungan natural.

Untuk mengaitkan korelasi dengan mekanisme, kita membutuhkan bukti bahwa hubungan tersebut dapat diterapkan pada kondisi yang relevan, bukan hanya pada sekumpulan data lama.

### Representasi yang dapat salah

Representasi berasal dari Latin *repraesentare*, menghadirkan kembali atau membuat hadir. Representasi deskriptif adalah kendaraan yang dianggap mengatakan sesuatu tentang suatu keadaan, sehingga keberhasilan dan kegagalannya dapat dibedakan.

Konvensi berasal dari Latin *convenire*, bertemu atau menyetujui. Konvensi penandaan menetapkan bagaimana suatu tanda digunakan.

Tetapkan konvensi hipotetis:

| Tanda | Makna |
| --- | --- |
| A | Ruang lembap |
| B | Ruang tidak lembap |

Tanda A bisa muncul pada ruang yang tidak lembap. Hal itu membuat representasinya salah, tetapi tidak membuat konvensi lenyap.

Dalam pengertian Piccinini, informasi nonnatural dapat salah. Penulis lain memilih membatasi istilah informasi pada yang benar dan menggunakan istilah representasi atau misinformasi untuk isi yang salah. Kita perlu menyebut definisi yang dipakai agar tidak berdebat hanya karena kata yang sama digunakan berbeda.

Tidak setiap hubungan representasional harus lahir dari kesepakatan eksplisit. K17 juga membahas kemungkinan pembentukan makna melalui pembelajaran atau evolusi. Pembahasan ini tidak menetapkan satu teori lengkap tentang asal representasi; itu merupakan pertanyaan tersendiri.

### Sinyal yang sama dapat memenuhi beberapa hubungan

Dalam model sensor sebelumnya, misalkan lampu menyala juga dimaknai sebagai tanda A menurut peraturan.

Jika lampu menyala:

- Kejadian lampu dapat mempunyai informasi diri Shannon apabila kita mengetahui peluangnya.
- Lampu membawa informasi natural probabilistik bila hubungan dengan kelembapan memang reliabel pada kondisi relevan.
- Lampu dianggap representasi lembap bila konvensi menetapkan makna tersebut.

Ketiga hubungan dapat berlaku sekaligus. Tetapi nilainya tidak identik.

Jika seseorang secara manual menyalakan lampu terlepas dari kelembapan, tanda A dapat tetap bermakna lembap. Korelasi natural terhadap kelembapan mungkin hilang.

Jika alat memilih A dan B dengan undian adil, entropi pemilihan satu tanda adalah satu bit. Tetapi apabila undian independen terhadap kelembapan, informasi timbal balik dengan kelembapan nol.

### Dari informasi timbal balik ke hubungan natural: batas inferensi

Informasi timbal balik $I(X;Y)$ mengukur ketergantungan statistik antara dua variabel acak. Dalam kasus berhingga:

```math
I(X;Y)=H(X)-H(X\mid Y).
```

Jika $X$ dan $Y$ independen, mengetahui $Y$ tidak mengubah distribusi $X$. Maka:

```math
H(X\mid Y)=H(X),\qquad I(X;Y)=0.
```

Jika terdapat ketergantungan, informasi timbal balik positif dalam model peluang yang tepat. Ini menunjukkan ada relasi statistik, bukan dengan sendirinya menunjukkan arah sebab.

Misalkan suatu pilihan acak $U$ menghasilkan dua tampilan:

```math
X=U,\qquad Y=U.
```

Untuk $U$ bit adil, $X$ dan $Y$ sama persis. Karena $X$ dapat diketahui dari $Y$:

```math
H(X\mid Y)=0,\qquad I(X;Y)=1\text{ bit}.
```

Namun tidak perlu ada mekanisme yang mengirim X menuju Y; keduanya bisa berasal dari penyebab bersama U.

Pada hlm. 234–235, Piccinini mengaitkan informasi timbal balik dalam sistem komunikasi dengan informasi natural tentang sumber. Pembacaan yang hati-hati membedakan ketergantungan statistik yang diperoleh dari model dengan bukti reliabilitas dan hubungan fisik dalam sistem yang diteliti. Informasi timbal balik positif saja tidak membuktikan hubungan kausal, stabilitas pada konteks baru, atau makna tentang sumber eksternal tertentu.

### Pengetahuan berbeda dari data

Pengetahuan bukan angka yang sama dengan entropi.

Misalnya, pesan A merepresentasikan keadaan lembap. Bila pembacaan salah, data tersebut dapat meningkatkan kebingungan pengguna. Jika pesan acak jarang terjadi, nilai informasi dirinya dapat tinggi, meskipun isi representasionalnya salah.

Sebaliknya, suatu pemberitahuan yang hampir selalu sama bisa mempunyai informasi diri kecil, tetapi tetap bermakna bagi seseorang.

Kita tidak harus memberikan teori lengkap mengenai pengetahuan untuk melihat batas ini. Ukuran statistik tidak menetapkan sendiri kebenaran atau alasan yang membenarkan keyakinan.

**Sumber.** K17 hlm. 229–235, Bagian 3 serta transisi dari Shannon: pembedaan natural/nonnatural, Grice dan modifikasi Piccinini, korelasi probabilistik, representasi dan kesalahan. Semua distribusi dan perhitungan sensor di atas dibuat baru.


## PCO10.08 — Informasi instruksional dan enam relasi implikasi

### Instruksi bukan hanya kalimat

Instruksi berasal dari Latin *instruere*, menyusun atau melengkapi. Dalam organisasi komputasi, instruksi adalah kendaraan yang menentukan atau memicu aktivitas sesuai mekanisme yang relevan.

Piccinini membahas konsep informasi instruksional dari Nir Fresco dan Marty Wolf serta mengusulkan cara menjelaskannya: sebuah sinyal kontrol membawa informasi instruksional di dalam sistem bila tindakan yang sesuai dengan sinyal tersebut merupakan aktivitas yang dipicu oleh sinyal itu.

Contoh hipotetis: suatu pengolah menerima data $x$ dan bit kontrol $c$.

```math
F(c,x)=
\begin{cases}
x+1,&c=0,\\
2x,&c=1.
\end{cases}
```

Untuk data $x=4$:

```math
F(0,4)=5,\qquad F(1,4)=8.
```

Sinyal kontrol tidak perlu berupa kalimat panjang. Nilai satu bit dapat menentukan salah satu aktivitas pengolah, karena organisasi mekanisme mengaitkannya dengan fungsi tertentu.

Sinyal ini dapat bekerja bahkan jika pengguna tidak memberikan representasi eksternal pada bit tersebut. Namun, jika mekanisme rusak dan hasil aktual keliru, norma fungsi dan pengamatan aktual harus dibedakan.

Pada Bagian 4 hlm. 235–236, Piccinini memperluas pengertian instruksional itu dibanding instruksi komputer digital yang dibahas pada Bab 9. Ia mengaitkan gagasan Fresco–Wolf dengan pengolahan data diskret di bawah kontrol. Kita tidak menyimpulkan bahwa seluruh komputasi harus memiliki sinyal kontrol terpisah.

### Entropi keluaran deterministik

Piccinini menyatakan pada hlm. 238 bahwa komputasi deterministik menjaga atau mengurangi informasi Shannon. Kita berikan bentuk tepat pada model variabel acak diskret berhingga.

Misalkan $Y=f(X)$ dengan $f$ deterministik. Definisikan himpunan dukungan atau *support*:

```math
S_X=\{x:P(X=x)>0\}.
```

Kita akan membuktikan:

```math
H(Y)\le H(X).
```

Karena $Y$ ditentukan sepenuhnya oleh $X$, maka:

```math
H(Y\mid X)=0.
```

Aturan rantai entropi memberikan dua cara menghitung entropi pasangan:

```math
H(X,Y)=H(X)+H(Y\mid X)=H(X).
```

```math
H(X,Y)=H(Y)+H(X\mid Y).
```

Dari keduanya:

```math
H(X)-H(Y)=H(X\mid Y)\ge0.
```

Jadi ketidaksamaan terbukti. Kesamaan berlaku jika dan hanya jika:

```math
H(X\mid Y)=0.
```

Pada variabel diskret berhingga, entropi bersyarat nol tepat ketika setiap keluaran yang memiliki peluang positif hanya dapat berasal dari satu masukan yang memiliki peluang positif.

Ini berarti $f$ harus injektif pada $S_X$, yaitu tidak memetakan dua nilai berbeda dengan peluang positif ke keluaran yang sama.

**Buktikan dua arah.** Jika $f$ injektif pada dukungan, mengetahui $Y$ menentukan satu-satunya $X$ dalam dukungan, sehingga entropi bersyarat nol.

Sebaliknya, jika ada dua nilai berbeda pada dukungan yang menghasilkan $y$ sama, keduanya memiliki peluang bersyarat positif ketika $Y=y$. Distribusi bersyarat itu tidak terkonsentrasi pada satu nilai, sehingga $H(X\mid Y=y)>0$. Karena $P(Y=y)>0$, $H(X\mid Y)>0$.

Maka:

```math
H(f(X))=H(X)
\iff f\text{ injektif pada }S_X.
```

**Koreksi cakupan.** Fungsi yang tidak injektif pada seluruh domain masih dapat mempertahankan entropi jika pasangan yang bertabrakan tidak sama-sama ada dalam dukungan distribusi yang digunakan. Menyatakan bahwa setiap operasi tak dapat dibalik pasti mengurangi entropi terlalu kuat tanpa kualifikasi ini.

### Contoh kehilangan dan pemeliharaan entropi

Ambil $X$ seragam pada $\{0,1,2,3\}$. Definisikan:

```math
Y=f(X)=X\bmod2.
```

Empat nilai X memiliki peluang sama, sehingga $H(X)=2$ bit. Dua keluaran Y juga memiliki peluang sama, sehingga $H(Y)=1$ bit.

```math
H(X)-H(Y)=2-1=1\text{ bit}.
```

Mengetahui hasil modulo 2 tidak cukup menentukan masukan awal. Untuk hasil 0, masukan mungkin 0 atau 2. Untuk hasil 1, masukan mungkin 1 atau 3.

Ubah distribusi: X sekarang hanya memiliki dukungan $\{0,1\}$ dengan peluang sama. Fungsi modulo 2 tidak injektif pada domain empat nilai semula, tetapi injektif pada dukungan yang baru.

```math
H(X)=1\text{ bit},\qquad H(Y)=1\text{ bit}.
```

Tidak ada kehilangan entropi untuk distribusi ini.

### Sumber acak dan pengetahuan tentang input

Misalkan $X=0$ pasti, dan $R$ merupakan bit adil yang independen. Definisikan:

```math
Y=X\oplus R.
```

Karena $X=0$, hasil sama dengan R. Maka:

```math
H(X)=0,\qquad H(Y)=1.
```

Apakah sistem menciptakan pengetahuan baru tentang X? Tidak. X sudah pasti. Lebih tepat mengakui R sebagai masukan tambahan yang acak.

Jika kita membandingkan entropi total input $(X,R)$ dengan output Y:

```math
H(X,R)=1,\qquad H(Y)=1.
```

Hukum deterministik tetap berlaku pada seluruh masukan.

Jika X dan R sama-sama bit adil independen, Y juga adil. Namun untuk setiap X, R membuat Y mempunyai peluang 1/2 pada masing-masing keluaran.

```math
H(Y)=1,\quad H(Y\mid X)=1.
```

```math
I(X;Y)=H(Y)-H(Y\mid X)=0.
```

Jadi, keluaran dapat memiliki entropi tinggi tetapi tidak memberi informasi timbal balik tentang masukan target. Model kebisingan secara statistik berbeda dari ukuran pengetahuan atau kebenaran.

### Enam tesis tentang implikasi

Implikasi berasal dari Latin *implicare*, melibatkan atau menjalin. Dalam suatu pernyataan kondisional $A\Rightarrow B$, A adalah kondisi yang mencukupi bagi B. Untuk menyangkal implikasi universal, cukup memberi contoh yang memenuhi A namun tidak B.

Kita ringkas notasi:

- $D$: komputasi digital.
- $G$: komputasi generik, yaitu pengolahan fungsional kendaraan yang medium-independen dalam arti K17.
- $S$: pengolahan informasi Shannon.
- $N$: pengolahan informasi natural yang relevan tentang lingkungan luar sistem, bukan sekadar hubungan kausal internal yang sepele.
- $R$: pengolahan informasi nonnatural atau representasional.
- $D_r,G_r$: komputasi digital atau generik yang definisinya secara khusus memasukkan tafsir representasional.

Tanda $\not\Rightarrow$ berarti hubungan implikasi tidak berlaku secara universal pada definisi yang diberikan.

Keenam tesis berikut adalah posisi yang Piccinini rumuskan pada hlm. 243. Ini klaim konseptual bergantung definisi, bukan enam teorema matematika yang berlaku bagi semua penggunaan istilah informasi dan komputasi.

### Tesis 1: digital dan Shannon

```math
D\not\Rightarrow S,\qquad S\not\Rightarrow D.
```

**Arah pertama.** Pengolah digital menerima masukan 1 yang sudah ditetapkan lalu menghasilkan 0 sesuai fungsi NOT. Aturan berfungsi walaupun distribusi masukan terkonsentrasi pada satu nilai sehingga $H(X)=0$. Tidak ada keharusan mengolah informasi Shannon positif.

**Arah kedua.** Saluran dan filter analog yang berfungsi mengolah variasi sinyal kontinu dapat dianalisis secara informasi Shannon dalam kerangka yang sesuai bagi sinyal kontinu. Aktivitas itu tidak perlu berupa pemrosesan string digit. Karena itu, pengolahan Shannon tidak secara umum menuntut komputasi digital.

Contoh analog ini tidak menyamakan entropi diferensial dengan rumus entropi diskret tanpa penyesuaian.

### Tesis 2: digital dan natural

```math
D\not\Rightarrow N,\qquad N\not\Rightarrow D.
```

**Arah pertama.** Suatu mesin digital menerima kata bit buatan pengguna, tidak terkait dengan keadaan lingkungan jauh tertentu, lalu menjalankan transformasi bit. Komputasi tetap bisa dijelaskan tanpa mengatribusikan informasi natural tentang cuaca, kelembapan, atau keadaan luar lain.

**Arah kedua.** Sensor beserta pengolah kontinu yang merata-ratakan sinyal kelembapan secara analog dapat memproses informasi natural tentang lingkungan tanpa mengkodekan sinyal tersebut menjadi string digit.

K17 mengingatkan bahwa komputasi deterministik dapat memiliki korelasi kausal internal antara keadaan sebelum dan sesudah. Penyangkalan implikasi di atas membahas informasi natural mengenai lingkungan distal, bukan menyangkal semua hubungan internal.

### Tesis 3: digital dan representasional

```math
D\not\Rightarrow R,\qquad
D_r\Rightarrow R,\qquad
R\not\Rightarrow D.
```

Pertama, pengolah digital abstrak tidak perlu membawa arti eksternal pada jenis digitnya. Komponen boleh hanya memetakan pola melalui tabel fungsional.

Kedua, bila kita sengaja mendefinisikan komputasi sebagai transformasi representasi, maka keberadaan pengolahan representasi merupakan bagian dari definisi $D_r$. Ini berbeda dari membuktikan bahwa semua komputasi digital memenuhi definisi semantik tersebut.

Ketiga, pengolah analog dapat berfungsi memperbesar sinyal kontinu yang oleh sistem ditafsirkan sebagai besaran yang diwakili. Proses tersebut dapat mengolah kendaraan representasional tanpa menjadi komputasi digital.

### Tesis 4: komputasi generik dan Shannon

```math
G\not\Rightarrow S,\qquad S\Rightarrow G.
```

Komputasi generik dapat dilakukan untuk input dan hasil yang ditentukan, tanpa distribusi masukan nondegenerat. Contoh: integrator ideal dengan masukan tetap dan keadaan awal ditentukan. Tidak diperlukan informasi Shannon positif tentang pemilihan masukan sebagai syarat komputasinya.

Dalam arah balik, Piccinini menganggap pengolahan informasi Shannon termasuk komputasi generik karena jenis kendaraan yang relevan dan peluang pemilihannya tidak ditentukan oleh material spesifik.

Namun, ini berlaku pada kegiatan pengolahan fungsional dalam definisi generik yang dipilih. Menyatakan bahwa suatu sistem mempunyai entropi tidak dengan sendirinya membuktikan bahwa sistem tersebut memproses informasi sebagai fungsi mekanistik.

### Tesis 5: komputasi generik dan natural

```math
G\not\Rightarrow N,\qquad N\Rightarrow G.
```

Komponen analog yang menyelesaikan persamaan matematika dengan masukan buatan bisa merupakan komputasi tanpa informasi natural mengenai kondisi lingkungan jauh yang sedang dipantau.

Untuk arah balik, Piccinini berargumen bahwa pengolahan natural memanfaatkan hubungan yang tidak membutuhkan satu material tertentu. Jika kendaraan relevan dibedakan dan diolah secara fungsional, pengolahan tersebut masuk dalam komputasi generik menurut definisinya.

Perlu dibedakan informasi natural yang sekadar terjadi dengan pengolahannya. Sebuah bayangan bisa memberi petunjuk mengenai posisi suatu benda. Fakta bahwa hubungan tersebut ada tidak secara otomatis menunjukkan mekanisme mempunyai fungsi memproses kendaraan informasi itu.

Poin ini sejalan dengan batas anti-pancomputasional yang dibahas sebelumnya: setiap korelasi fisik tidak boleh langsung dipromosikan sebagai proses komputasi fungsional.

### Tesis 6: komputasi generik dan representasional

```math
G\not\Rightarrow R,\qquad
G_r\Rightarrow R,\qquad
R\Rightarrow G.
```

Pertama, sebuah mekanisme pemroses kontinu bisa mengolah sinyal buatan tanpa isi representasional eksternal yang ditentukan.

Kedua, definisi yang dari awal mengandaikan kendaraan representasional menjamin bahwa pengolahannya merupakan pengolahan representasi.

Ketiga, dalam pengertian Piccinini, pengolahan fungsional atas kendaraan representasional bersifat cukup medium-independen sehingga menjadi komputasi generik. Ia tidak harus digital.

Kesimpulan ini tidak menghapus perdebatan tentang asal dan hakikat representasi. K17 hlm. 242 membedakan beberapa pendekatan filosofis:

- Penolakan bahwa representasi harus direduksi ke penjelasan naturalistik.
- Pandangan bahwa atribusi representasi mungkin bermanfaat sebagai alat pemodelan tanpa menjadi keadaan kausal yang harus diasumsikan nyata.
- Pandangan naturalistik yang mencari dasar non-intensional bagi representasi.

Sebagian teori naturalistik mencoba menjelaskan representasi melalui informasi natural ditambah unsur lain seperti fungsi. Sebagian lain menawarkan dasar berbeda. Bab ini tidak memilih satu teori lengkap dari semuanya.

### Tabel rangkuman semua arah

| Relasi | Komputasi mengharuskan pengolahan informasi? | Pengolahan informasi mengharuskan komputasi? |
| --- | --- | --- |
| Digital dan Shannon | Tidak | Tidak |
| Digital dan natural distal | Tidak | Tidak |
| Digital dan representasional | Tidak; ya jika tafsir representasional ditetapkan dalam definisi | Tidak |
| Generik dan Shannon | Tidak | Ya dalam pengertian K17 |
| Generik dan natural distal | Tidak | Ya dalam pengertian K17 |
| Generik dan representasional | Tidak; ya jika tafsir representasional ditetapkan dalam definisi | Ya dalam pengertian K17 |

Pernyataan pada kolom terakhir yang berisi “ya” menyangkut pengolahan fungsional dalam arti mekanistik dan bukan teorema bahwa segala peristiwa yang berkorelasi secara statistik adalah komputasi.

### Bagaimana memakai pembedaan ini?

Ketika membaca makalah yang mengatakan sistem memproses informasi, berhenti dan tanyakan:

1. Apakah informasi diartikan melalui peluang dan hubungan statistik?
2. Apakah kendaraan dikatakan berkaitan dengan keadaan sumber yang nyata?
3. Apakah kendaraan mempunyai arti representasional yang bisa salah?
4. Apakah prosesnya melibatkan pemilihan instruksi atau fungsi kontrol?
5. Apakah hubungan itu sekadar model, atau aktivitas fungsional yang didukung bukti mekanistik?

K17 juga menyebut ukuran lain seperti informasi Fisher, informasi algoritmik dan pengertian informasi fisik. Semua itu konsep sah dalam konteks yang sesuai, namun tidak boleh disamakan tanpa definisi dan bukan lingkup inti enam tesis ini. Mendefinisikan semua keadaan fisik sebagai pembawa informasi tidak otomatis memberi bukti bahwa setiap keadaan merupakan bagian sistem komputasi.

Pembedaan di atas membantu kita menghindari kekeliruan saat menganalisis mekanisme komputer, sensor, dan kognisi.

**Sumber.** K17 hlm. 235–243, Bagian 4–6: informasi instruksional, pemisahan implikasi digital/generik, contoh sinyal distal dan nonnatural, serta batas teori representasi. Bukti entropi pada dukungan dan contoh kebisingan merupakan elaborasi matematis orisinal terhadap klaim hlm. 238.


## Latihan bertahap

### A. Entropi, informasi diri dan makna

**1.** Pesan A muncul dengan peluang $1/4$. Hitung informasi dirinya dalam bit.

**2.** Pesan B muncul dengan peluang $1/16$. Hitung informasi dirinya dan bandingkan dengan A pada latihan 1.

**3.** Dua pesan memiliki peluang sama yaitu $1/2$. Salah satunya menyatakan hal benar dan yang lain salah. Berapa informasi diri masing-masing? Apa yang tidak dapat disimpulkan dari nilai itu?

**4.** Sistem hanya mengeluarkan tanda T dengan peluang 1. Berapa informasi diri tanda tersebut dan entropi distribusinya?

**5.** Empat tanda muncul dengan peluang masing-masing $1/4$. Hitung entropi.

**6.** Tentukan apakah statistik munculnya simbol cukup untuk memahami arti konvensional simbol tersebut.

**7.** Sistem memakai pola bit acak tanpa makna eksternal yang ditetapkan. Apakah pola tersebut dapat mempunyai entropi positif?

**8.** Jelaskan perbedaan informasi diri sebuah tanda dan entropi pemilihan banyak tanda.

**9.** Apa yang akan terjadi dengan kebenaran suatu pesan jika kita meningkatkan kelangkaan kemunculannya tanpa mengubah isi?

**10.** Sebutkan tiga pertanyaan yang harus dipisahkan saat menilai sinyal tentang keadaan sumber.

### B. Korelasi dan representasi

**11.** Suatu kondisi C mempunyai peluang awal $1/2$. Sensor S menyala dengan peluang $3/4$ jika C terjadi dan $1/4$ jika tidak terjadi. Hitung $P(S)$.

**12.** Dari distribusi latihan 11, hitung $P(C\mid S)$.

**13.** Dari distribusi latihan 11, hitung $P(C\mid\neg S)$ dan selisihnya dengan peluang ketika S menyala.

**14.** Dengan distribusi latihan 11, apakah S menyala menjamin C? Periksa peluang yang sesuai.

**15.** Kondisi D memiliki peluang $1/4$, dan sensor menyala dengan peluang $1/2$ baik ketika D terjadi maupun tidak terjadi. Hitung $P(D\mid S)$.

**16.** Apa makna hasil latihan 15 bagi nilai pembuktian pengamatan S tentang D dalam model?

**17.** Tanda B bermakna pintu terbuka menurut konvensi. Ia ditampilkan ketika pintu tertutup. Apakah representasi itu benar? Apakah konvensinya otomatis berubah?

**18.** Variabel acak U adalah bit adil, X=U dan Y=U. Tentukan $I(X;Y)$; apakah ini membuktikan bahwa X menyebabkan Y?

**19.** Sinyal korelasi sempurna pada kumpulan data kecil yang diamati. Apakah itu cukup untuk menetapkan sinyal reliabel pada lingkungan baru?

**20.** Jelaskan satu perbedaan antara makna natural Grice yang dibahas dan informasi natural probabilistik Piccinini.

### C. Informasi instruksional dan entropi deterministik

**21.** Pengolah menerima bit kontrol $c$ dan data $x$. Untuk $c=0$, hasil $x-1$; untuk $c=1$, hasil $3x$. Tentukan keluaran kedua pilihan saat $x=6$.

**22.** Mengapa bit kontrol dapat membawa informasi instruksional walaupun bukan kalimat yang dapat dibaca manusia?

**23.** X seragam pada $\{0,1,2,3\}$, Y=X+4. Hitung $H(X)$ dan $H(Y)$.

**24.** X seragam pada $\{0,1,2,3\}$ dan Y adalah 0 untuk setiap X. Hitung $H(X)-H(Y)$.

**25.** X seragam pada $\{0,1,2,3\}$, Y adalah 1 untuk X lebih dari 1 dan 0 untuk lainnya. Hitung $H(Y)$ dan $H(X\mid Y)$.

**26.** X hanya mengambil nilai 2 atau 3 dengan peluang sama. Y=X modulo 2. Apakah entropi dipertahankan? Mengapa?

**27.** X hanya mengambil nilai 0 atau 2 dengan peluang sama. Y=X modulo 2. Apakah entropi dipertahankan? Mengapa?

**28.** Apakah fungsi deterministik yang tidak injektif di seluruh domain pasti menurunkan entropi pada semua distribusi? Gunakan salah satu latihan sebelumnya.

**29.** Jika $H(X)=4$ bit dan $Y=f(X)$ dengan fungsi deterministik, apakah $H(Y)=5$ bit mungkin dalam model diskret berhingga dengan seluruh keadaan masukan diperhitungkan?

**30.** X adalah bit pasti 1, R adalah bit adil, dan Y=X XOR R. Hitung $H(X),H(Y),H(X,R)$. Jelaskan apakah penambahan entropi keluaran relatif terhadap X merupakan bukti penciptaan informasi mengenai X.

### D. Arah implikasi dan penjelasan

**31.** Beri model komputasi digital dengan entropi masukan nol. Implikasi universal mana dalam tesis 1 yang ditolaknya?

**32.** Pengolah analog berfungsi mengubah sinyal kontinu yang dipilih menurut proses acak. Apakah pengolahan Shannon menuntut proses digital pada kasus ini?

**33.** Sebuah pengolah menerima kata bit yang ditentukan pemrogram tanpa kaitan dengan lingkungan luar target. Ia mengubah bentuk kata menurut aturan. Apa yang dapat disimpulkan tentang kebutuhan informasi natural distal?

**34.** Jelaskan contoh pengolahan informasi natural yang tidak memerlukan transformasi string digit.

**35.** Pengolah pola bit tidak memberi arti eksternal pada pola. Apakah komputasinya otomatis harus dianggap representasional menurut K17?

**36.** Bila definisi sebuah komputasi sejak awal menyatakan ia mengolah representasi yang ditetapkan, apa konsekuensinya terhadap R?

**37.** Dalam taksonomi Piccinini, pengolahan fungsional kontinu atas sinyal yang merepresentasikan besaran dapat termasuk komputasi generik. Apakah ia harus pula berarti komputasi digital?

**38.** Suatu hubungan statistik diamati di alam tetapi tidak ditemukan mekanisme dengan fungsi mengolah kendaraan terkait. Mengapa kesimpulan “ada komputasi generik” belum dibenarkan dari hubungan itu saja?

**39.** Apa syarat penting agar pernyataan K17 bahwa pengolahan informasi Shannon termasuk komputasi generik tidak berubah menjadi pancomputasionalisme?

**40.** Bedakan pernyataan “informasi timbal balik positif”, “representasi benar”, dan “sistem mempunyai mekanisme komputasi”.

## Kunci latihan

### A. Entropi, informasi diri dan makna

**1.**

```math
I(A)=-\log_2\frac14=2\text{ bit}.
```

**2.**

```math
I(B)=-\log_2\frac1{16}=4\text{ bit}.
```

B membawa informasi diri dua bit lebih besar dalam model peluang yang diberikan.

**3.** Masing-masing memiliki informasi diri $-\log_2(1/2)=1$ bit. Nilai sama tidak menetapkan bahwa kedua pesan benar atau memiliki makna sama.

**4.** $-\log_2 1=0$ bit dan entropi juga nol, karena tidak ada ketidakpastian dalam pemilihan tanda.

**5.**

```math
H(X)=4\cdot\frac14\log_2 4=2\text{ bit}.
```

**6.** Tidak. Distribusi memberikan keterangan probabilitas pemilihan. Makna membutuhkan dasar representasi, konvensi atau hubungan lain.

**7.** Ya. Misalnya pemilihan bit adil memberi entropi satu bit walaupun tidak ada arti eksternal yang ditetapkan.

**8.** Informasi diri mengukur kejutan statistik dari satu hasil dalam distribusi. Entropi mengukur rata-rata informasi diri seluruh distribusi.

**9.** Kelangkaan mengubah informasi diri menurut distribusi, tetapi kebenaran ditentukan oleh isi pesan dan keadaan yang diwakilinya. Tidak ada keharusan bahwa kebenaran berubah.

**10.** Tanyakan peluang pemilihan sinyal, reliabilitas hubungannya dengan keadaan sumber, dan makna representasionalnya.

### B. Korelasi dan representasi

**11.** Peristiwa S dapat muncul dalam dua kondisi:

```math
P(S)=\frac12\frac34+\frac12\frac14
=\frac38+\frac18=\frac12.
```

**12.**

```math
P(C\mid S)=\frac{(1/2)(3/4)}{1/2}
=\frac34.
```

**13.** Peluang tidak menyala $1/2$. Peluang C dan tidak menyala $(1/2)(1/4)=1/8$.

```math
P(C\mid\neg S)=\frac{1/8}{1/2}=\frac14.
```

Selisihnya $3/4-1/4=1/2$.

**14.** Tidak. Dari latihan 12:

```math
P(\neg C\mid S)=1-\frac34=\frac14.
```

**15.**

```math
P(S)=\frac14\frac12+\frac34\frac12=\frac12.
```

```math
P(D\mid S)=\frac{(1/4)(1/2)}{1/2}=\frac14.
```

**16.** Peluang D setelah melihat S sama dengan peluang awalnya. Dalam model tersebut, pengamatan S tidak memberikan pembaruan peluang tentang D.

**17.** Representasi salah karena keadaan aktual pintu berbeda. Konvensi bahwa B berarti terbuka dapat tetap berlaku; justru konvensi itu memberi dasar mengatakan representasi salah.

**18.** Karena X dan Y identik dan adil, $H(X)=1$ bit, $H(X\mid Y)=0$, sehingga:

```math
I(X;Y)=1\text{ bit}.
```

Tidak ada inferensi kausal X menyebabkan Y; kedua variabel ditentukan oleh U.

**19.** Belum cukup. Pengamatan awal mungkin kebetulan atau bergantung kondisi tertentu. Perlu dasar reliabilitas pada kondisi yang relevan, misalnya pengujian baru dan bukti hubungan sumber-sinyal.

**20.** Grice yang diulas K17 membedakan makna natural melalui keterkaitan kebenaran yang ketat. Piccinini memasukkan informasi natural probabilistik berdasarkan hubungan yang reliabel tetapi dapat memiliki pengecualian. Kebenaran proposisi tentang peluang tidak sama dengan kepastian kejadian tertentu.

### C. Informasi instruksional dan entropi deterministik

**21.** Untuk $c=0$, hasil $6-1=5$. Untuk $c=1$, hasil $3\cdot6=18$.

**22.** Informasi instruksional menentukan aktivitas mekanisme melalui hubungan kontrol yang sudah diorganisasikan. Panjang dan kemiripan dengan kalimat manusia bukan syarat.

**23.** Fungsi tambah 4 injektif. Empat keluaran 4, 5, 6, 7 sama mungkin. $H(X)=H(Y)=2$ bit.

**24.** $H(X)=2$ bit. Y selalu nol sehingga $H(Y)=0$. Selisih 2 bit.

**25.** Kedua keluaran memiliki peluang 1/2, sehingga $H(Y)=1$ bit. Aturan rantai memberi:

```math
H(X\mid Y)=H(X)-H(Y)=2-1=1\text{ bit}.
```

**26.** Ya. Pada dukungan $\{2,3\}$, fungsi memberi 0 dan 1 secara berbeda. Entropi X dan Y masing-masing satu bit.

**27.** Tidak. Kedua masukan pada dukungan menghasilkan 0. Maka $H(X)=1$ bit, $H(Y)=0$ dan entropi berkurang satu bit.

**28.** Tidak. Modulo 2 tidak injektif pada seluruh himpunan bilangan, tetapi latihan 26 menunjukkan injeksi pada dukungan tertentu. Kesamaan entropi bergantung pada injeksi pada dukungan.

**29.** Tidak. Untuk fungsi deterministik, $H(Y)=H(X)-H(X\mid Y)\le4$ karena entropi bersyarat diskret tidak negatif.

**30.** X pasti, sehingga $H(X)=0$. Y menjadi komplemen bit adil, jadi $H(Y)=1$. Pasangan $(X,R)$ mempunyai entropi satu bit, karena X tetap dan R adil. Keluaran tidak menciptakan pengetahuan baru tentang X; variasi berasal dari R.

### D. Arah implikasi dan penjelasan

**31.** Gerbang NOT sehat menerima bit tetap 1 dan mengeluarkan 0. Distribusi masukan mempunyai entropi nol. Ini menunjukkan $D\not\Rightarrow S$ untuk pengolahan informasi Shannon positif yang dibahas.

**32.** Tidak. Analisis informasi Shannon dapat digunakan untuk sinyal kontinu dengan definisi yang tepat. Pengolah kontinu tidak memerlukan komputasi atas string digit untuk berfungsi.

**33.** Komputasi tetap berjalan walau kata tidak berkorelasi dengan keadaan lingkungan distal target. Jadi komputasi digital tidak mengharuskan informasi natural tersebut.

**34.** Sensor analog yang menghasilkan sinyal kontinu sesuai kelembapan, diikuti mekanisme analog yang merata-ratakan sinyal. Bila hubungan reliabel, pengolahan itu dapat berkaitan dengan keadaan lingkungan tanpa string digit.

**35.** Tidak. K17 mendefinisikan komputasi digital inti melalui manipulasi string, yang tidak harus memiliki makna eksternal.

**36.** Dalam definisi representasional yang ditetapkan, pengolahan nonnatural adalah bagian dari syarat. Maka $D_r\Rightarrow R$ atau $G_r\Rightarrow R$, sesuai jenis komputasinya.

**37.** Tidak harus. Komputasi generik mencakup pengolahan kendaraan medium-independen selain digit; pengolahan representasional bisa dilakukan secara analog.

**38.** Korelasi adalah informasi tentang statistik atau relasi, bukan bukti langsung fungsi sistem. Komputasi generik dalam kerangka K17 menuntut mekanisme yang berfungsi mengolah kendaraan.

**39.** Harus dimaksudkan pengolahan fungsional atas kendaraan pembawa informasi, bukan setiap keberadaan entropi atau hubungan probabilistik. Dengan demikian klaim tetap bergantung pada organisasi mekanisme.

**40.** Informasi timbal balik positif menyatakan ketergantungan statistik nontrivial. Representasi benar berarti isi sesuai dengan keadaan yang dinyatakan. Mekanisme komputasi berarti organisasi mempunyai fungsi mengolah kendaraan menurut aturan. Ketiga bukti dan pengandaian berbeda.


## Evaluasi mandiri

Setiap soal bernilai empat poin. Target minimal 32/40, dengan soal E5, E7 dan E10 dijawab benar karena memeriksa syarat kesamaan entropi, arah implikasi, dan dasar bukti.

**E1.** Satu sinyal memiliki peluang $1/8$, sinyal lain peluang $1/2$. Berapa informasi diri masing-masing? Bolehkah menyimpulkan sinyal yang lebih jarang lebih benar?

**E2.** Keadaan D memiliki peluang awal $1/4$. Sensor menyala dengan peluang $4/5$ jika D dan $1/5$ jika tidak D. Hitung peluang lampu menyala dan peluang D sesudah melihat nyala.

**E3.** Dengan model E2, hitung peluang D jika lampu tidak menyala serta selisih $P(D\mid S)-P(D\mid\neg S)$. Apakah lampu menyala menjamin D?

**E4.** Buat contoh satu representasi yang tetap bermakna tetapi salah. Jelaskan bagaimana representasi itu dapat mempunyai informasi diri tinggi tanpa mendukung kepercayaan yang benar.

**E5.** X diskret berhingga, Y=f(X) deterministik. Turunkan $H(X)-H(Y)=H(X\mid Y)$ dan buktikan kondisi kesamaan entropi pada dukungan X.

**E6.** X seragam pada $\{1,3,5,7\}$ dan Y=X modulo 4. Hitung entropi X, entropi Y dan entropi X bersyarat Y. Apakah fungsi injektif pada dukungan?

**E7.** Pasangkan setiap implikasi dengan status menurut K17 dan berikan alasan atau contoh:
- $D\Rightarrow S$
- $S\Rightarrow D$
- $N\Rightarrow D$
- $N\Rightarrow G$

Gunakan informasi natural distal yang diolah secara fungsional, bukan sekadar hubungan korelasi internal.

**E8.** X dan R adalah bit adil independen, Y=X XOR R. Hitung $H(Y)$, $H(Y\mid X)$, $I(X;Y)$ dan jelaskan mengapa entropi keluaran tidak menunjukkan pengetahuan yang berhasil mengenai input X.

**E9.** Program yang menafsirkan kendaraan sebagai representasi berada dalam kelas $D_r$; pengolah pola bit yang tidak menggunakan semantik eksternal berada dalam kelas D. Jelaskan hubungan kedua kelas terhadap R. Bagaimana pengolahan analog representasional menunjukkan bahwa R tidak menuntut D?

**E10.** Seorang peneliti menemukan informasi timbal balik positif di antara dua sinyal biologis, lalu menyatakan salah satu sinyal menyebabkan yang lain, keduanya bermakna representasional, dan sistem pasti melakukan komputasi digital. Jelaskan tiga lompatan inferensi dan bukti tambahan yang diperlukan.

## Pembahasan evaluasi

**E1.** Informasi diri sinyal pertama:

```math
I_1=-\log_2\frac18=3\text{ bit}.
```

Sinyal kedua memberi satu bit. Perbedaan statistik 2 bit tidak mengukur kebenaran isi.

**E2.** Peluang menyala dalam kondisi D:

```math
P(D\cap S)=\frac14\frac45=\frac15.
```

Ketika tidak D:

```math
P(\neg D\cap S)=\frac34\frac15=\frac3{20}.
```

Maka:

```math
P(S)=\frac15+\frac3{20}=\frac7{20}.
```

```math
P(D\mid S)=\frac{1/5}{7/20}=\frac47.
```

Peluang naik dari 1/4 menjadi 4/7.

**E3.** Dari E2, $P(\neg S)=13/20$. Peluang D dan sensor tidak menyala:

```math
P(D\cap\neg S)=\frac14\frac15=\frac1{20}.
```

Maka $P(D\mid\neg S)=1/13$ dan:

```math
P(D\mid S)-P(D\mid\neg S)
=\frac47-\frac1{13}=\frac{45}{91}.
```

Tidak ada jaminan D, karena $P(\neg D\mid S)=3/7$.

**E4.** Misalkan tulisan A bermakna lemari tertutup tetapi lemari sebenarnya terbuka. Representasi itu salah. Bila sistem menampilkan A dengan peluang $1/32$, informasi diri A adalah lima bit. Kelangkaan penampilan tidak membuat isi pernyataannya benar.

**E5.** Karena $Y=f(X)$ deterministik, $H(Y\mid X)=0$. Aturan rantai memberi:

```math
H(X)=H(X,Y)=H(Y)+H(X\mid Y).
```

Selisihnya entropi bersyarat, yang tidak negatif pada distribusi diskret berhingga. Kesamaan tepat ketika setiap keluaran dengan probabilitas positif menentukan satu-satunya masukan pada dukungan. Kondisi ini setara dengan injektivitas pada dukungan. Jika dua masukan dengan peluang positif bertabrakan, distribusi bersyarat keluaran tersebut memiliki minimal dua kemungkinan dengan peluang positif, sehingga entropi bersyarat positif.

**E6.** Empat masukan sama mungkin, sehingga $H(X)=2$ bit. Modulo 4 memetakan 1 dan 5 ke 1, 3 dan 7 ke 3. Kedua keluaran masing-masing berpeluang 1/2, sehingga $H(Y)=1$ bit. Dengan rumus E5, $H(X\mid Y)=1$ bit. Fungsi tidak injektif pada dukungan.

**E7.** Dalam taksonomi Piccinini:
- $D\Rightarrow S$ tidak berlaku universal. Transformasi digital dengan masukan pasti tidak harus mengolah informasi Shannon yang positif.
- $S\Rightarrow D$ tidak berlaku universal. Kendaraan kontinu dapat diolah dengan cara analog dan dianalisis melalui teori informasi yang sesuai.
- $N\Rightarrow D$ tidak berlaku universal. Sensor dan pengolah analog dapat mengolah informasi natural mengenai lingkungan.
- $N\Rightarrow G$ berlaku dalam kerangka K17 jika yang dimaksud ialah aktivitas pengolahan fungsional dari kendaraan informasi yang medium-independen.

Arah terakhir bukan klaim bahwa setiap korelasi sendiri merupakan kegiatan pemrosesan.

**E8.** Untuk setiap X, terdapat dua kemungkinan R yang sama besar, sehingga Y tetap adil. Maka $H(Y)=H(Y\mid X)=1$ bit.

```math
I(X;Y)=H(Y)-H(Y\mid X)=0.
```

Mengetahui Y tidak memperbarui ketidakpastian tentang X dalam model ini. Entropi Y menggambarkan variasi keluarannya, bukan keberhasilan mengetahui X.

**E9.** Komputasi $D_r$ dengan semantik representasional yang ditetapkan mengharuskan R karena definisinya. Kelas D yang lebih luas tidak mengharuskannya. Pengolahan kontinu atas kendaraan yang merepresentasikan besaran merupakan contoh R tanpa D, karena tidak harus mentransformasi string digit.

**E10.** Informasi timbal balik positif adalah bukti ketergantungan dalam distribusi, belum bukti arah sebab. Dibutuhkan bukti hubungan mekanistik atau kausal yang sesuai, termasuk pemeriksaan penyebab bersama.

Ketergantungan statistik belum menetapkan makna representasional. Diperlukan penjelasan dasar hubungan representasi, misalnya fungsi, pembelajaran, atau konvensi.

Akhirnya, ketergantungan dan representasi belum menunjukkan pengolahan digital. Perlu bukti bahwa sistem mempunyai fungsi mengolah digit, membedakan tipe dan urutan, lalu mengorganisasikan operasi atas digit tersebut. Bentuk komputasi lain atau sekadar model informatif masih mungkin.

## Rangkuman

- Informasi diri dan entropi Shannon mengukur aspek statistik. Keduanya tidak otomatis mengukur isi makna, kebenaran, atau pengetahuan.
- Informasi natural dalam posisi Piccinini bertumpu pada korelasi reliabel, yang boleh bersifat probabilistik. Ia tidak menjamin keadaan aktual setiap token.
- Representasi mempunyai isi yang dapat benar atau salah, dan dasarnya tidak terbatas pada konvensi eksplisit.
- Informasi instruksional berkaitan dengan hubungan kontrol dan aktivitas mekanisme.
- Untuk transformasi deterministik diskret berhingga, entropi keluaran tidak lebih besar daripada entropi masukan; kesamaan berlaku tepat ketika transformasi injektif pada dukungan.
- Relasi antara komputasi dan pengolahan informasi bergantung definisi. Menurut taksonomi K17, pengolahan fungsional informasi merupakan komputasi generik tetapi tidak selalu digital; komputasi generik atau digital tidak harus mengolah semua jenis informasi.

### Kredit sumber

Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press 2015, Bab 14 hlm. 229–243 (K17), dibaca langsung dari PDF pengguna. Diskusi filosofis dikaitkan pada posisi penulis dan tidak dinyatakan sebagai konsensus. Pembedaan Grice, Dretske serta Fresco–Wolf diambil melalui K17. Semua contoh distribusi, pembuktian, tabel implikasi pedagogis, latihan dan solusi ditulis ulang secara orisinal dan diperiksa. Tidak ada eksperimen fisik atau biologis yang dilakukan dalam pelajaran ini.
