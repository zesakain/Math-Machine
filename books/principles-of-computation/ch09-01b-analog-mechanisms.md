# Bab 9.1 B — Mekanisme analog, digital dan hibrida

Pada bagian sebelumnya kita menguji apakah perpindahan fisik sesuai dengan aturan abstrak.

Sekarang kita akan menghadapi pertanyaan yang berbeda: apakah setiap benda yang bergerak mengikuti hukum matematika otomatis merupakan komputer?

Kita juga akan mempelajari perangkat yang tidak bekerja dengan deretan simbol digital. Sebagian mekanisme menyelesaikan persoalan melalui besaran fisik yang berubah secara kontinu.

Tujuan kita adalah membedakan jenis mekanisme, memahami batas pengukuran, dan mengetahui kapan sebuah klaim tentang kemampuan komputasi fisik perlu diperiksa lebih jauh.

## PCO09.04 — Fungsi mekanistis, komputer dan batas penafsiran

### Mengapa perubahan fisik saja belum cukup?

Ambil dua benda.

Benda pertama adalah sebuah penanda angka yang berpindah menurut aturan penjumlahan ketika diberi masukan. Benda kedua adalah sebuah daun yang jatuh ketika tertiup angin.

Keduanya mempunyai keadaan awal dan keadaan akhir. Keduanya juga dapat dijelaskan melalui model matematika.

Namun kita belum mempunyai alasan untuk menyebut daun tersebut sebuah mesin penjumlahan.

Memang, kita dapat memilih beberapa foto daun dan memberi label 0, 1, 2, dan seterusnya. Pelabelan foto tidak membuktikan bahwa angin dan daun telah membentuk mekanisme penjumlahan yang dapat menerima angka lain.

Perlu dibedakan antara:

- suatu sistem yang mempunyai perilaku matematika;
- suatu sistem yang dapat dideskripsikan dengan model komputasi;
- suatu mekanisme yang mempunyai fungsi melakukan komputasi tertentu.

Pembedaan ini membantu kita memahami dua pendekatan filsafat komputasi.

### Perspektif struktur kausal

Dalam pendekatan Chalmers, kita mencocokkan organisasi perpindahan keadaan fisik dengan organisasi perpindahan keadaan abstrak. Kecocokan itu harus berlaku secara andal untuk alternatif keadaan dan masukan yang diperlukan.

Pendekatan ini cukup luas. Chalmers memperbolehkan sistem fisik memenuhi suatu komputasi yang amat sederhana. Misalnya, suatu abstraksi satu keadaan dapat dipakai pada banyak benda.

Tetapi ia tidak menyamakan itu dengan kemampuan melaksanakan semua komputasi.

Dengan kata lain, beberapa deskripsi sederhana bisa benar sekaligus, tanpa membuat sebuah benda otomatis menjadi komputer serbaguna.

### Perspektif fungsi mekanistis

Istilah *mekanisme* berasal dari keluarga kata Yunani *mekhane*, alat atau mesin. Dalam penjelasan mekanistis, kita menjawab pertanyaan mengapa suatu kemampuan muncul melalui bagian-bagian perangkat, fungsi masing-masing bagian, serta organisasi interaksi mereka.

Piccinini memakai perspektif ini untuk memilah sistem yang melakukan komputasi dari sistem yang tidak memiliki fungsi komputasional yang relevan.

Misalnya, sebuah perangkat digital yang memproses deretan digit membutuhkan bagian yang dapat membedakan jenis digit dan menjalankan perubahan sesuai aturan. Tidak cukup bagi pengamat untuk menempelkan nama digit pada keadaan tanpa menjelaskan bagaimana bagian perangkat memperlakukannya.

Dalam karya tahun 2008, Piccinini membedakan tiga peran deretan digit:

- **Data:** deretan yang akan diproses.
- **Instruksi:** deretan yang mengarahkan operasi.
- **Hasil:** deretan yang menjadi keluaran akhir.

Peran ini dapat berbeda meskipun dua deretan mempunyai bentuk karakter yang sama. Deretan 1010, misalnya, dapat ditafsirkan sebagai angka dalam satu konteks, sedangkan dalam konteks lain berfungsi sebagai instruksi.

Yang membedakan keduanya bukan semata tampilan deretannya. Perlu dipahami bagaimana mesin yang relevan memakai deretan tersebut.

### Alat bantu, kalkulator, dan komputer

Pertimbangkan tiga contoh.

**Alat bantu hitung:** seorang pengguna memindah penanda satu per satu untuk membantu penjumlahan.

**Kalkulator sederhana:** perangkat dapat melakukan operasi tertentu secara otomatis ketika diberi data dan satu perintah.

**Komputer yang dapat diprogram:** perangkat dapat menerima atau mempunyai pola instruksi yang mengatur rangkaian operasi sendiri.

Perbedaan pentingnya adalah bagaimana rangkaian langkah dikendalikan.

Jika pengguna harus terus menentukan sendiri langkah berikutnya, sebagian pengendalian komputasi terletak pada pengguna. Jika perangkat menjalankan rangkaian instruksi sendiri, mekanisme tersebut menanggung fungsi pengendalian yang berbeda.

Piccinini menyebut batas ini sebagai salah satu aspek penting perbedaan kalkulator biasa dan komputer. Ia membahas keterbatasan operasi primitif, memori, serta kemampuan menyusun operasi menjadi prosedur.

Ini bukan alasan untuk meniadakan kemampuan komputasi kalkulator. Kalkulator tetap dapat melakukan komputasi; kelas kemampuan dan pengendaliannya berbeda.

### Fungsi fisik, bukan selalu makna manusia

Misalkan sebuah perangkat menerima string dengan salah satu dari dua aturan yang ditentukan oleh bit perintah.

```math
\begin{aligned}
c=0&:\quad x\longmapsto x,\\
c=1&:\quad x\longmapsto \neg x.
\end{aligned}
```

Ia dapat menjalankan kedua aturan tanpa mengetahui bahwa pengguna membaca $x=1$ sebagai "lampu hidup".

Dengan demikian kita dapat memisahkan struktur pemrosesan simbol dari penafsiran makna simbol oleh pengguna.

Pemisahan ini berguna saat menilai perangkat baru. Kita tidak harus terlebih dahulu membuktikan bahwa perangkat memahami bahasa manusia untuk membuktikan bahwa ia mengubah suatu string sesuai aturan.

Namun pembedaan ini tidak menyatakan bahwa makna sama sekali tidak berguna. Makna justru membantu pengguna menentukan data, tujuan, dan apakah hasil bermanfaat.

### Dapat diprogram, serbaguna dan universal

Perangkat yang mempunyai beberapa pengaturan belum tentu merupakan komputer universal.

Misalnya, satu model mesin dapat memilih antara operasi tambah satu dan kurangi satu pada bilangan di dalam rentang terbatas.

Ia memiliki variasi tugas. Tetapi belum ada bukti bahwa ia dapat menyimulasikan setiap algoritma yang dapat dijalankan mesin Turing.

Perlu kita pisahkan:

- dapat diatur atau dikonfigurasi untuk beberapa tugas;
- dapat menjalankan program yang tersusun dari instruksi;
- dapat menyimulasikan kelas komputasi universal dalam model ideal dengan asumsi sumber daya tertentu.

Istilah *universal* berakar pada gagasan keseluruhan, dari Latin *universus*. Di teori komputasi, cakupan "keseluruhan" itu ditentukan secara matematis, tidak berarti semua tugas yang dapat kita bayangkan secara bebas.

Bahkan komputer nyata yang mengimplementasikan model komputasi umum memiliki memori dan waktu terbatas.

### Menghindari kesimpulan terlalu luas

Pandangan yang menganggap setiap proses fisik sebagai komputasi, dalam pengertian tertentu, sering dibahas di bawah istilah *pancomputationalism*. Awalan Yunani *pan-* berarti seluruh atau semua.

Istilah ini mencakup berbagai pendirian; kita tidak akan menyamakannya dengan satu tesis tunggal atau mengumumkan bahwa seluruh perdebatan telah selesai.

Untuk kebutuhan rekayasa, pertanyaan yang lebih terukur ialah apakah mekanisme konkret melakukan komputasi tertentu dalam kondisi yang dijelaskan.

Misalnya, sebuah jam dapat digunakan sebagai sumber informasi waktu. Ia juga dapat memiliki subsistem yang menghitung perpindahan diskret. Tetapi dari fakta bahwa jam mempunyai keadaan fisik kita tidak dapat menyimpulkan bahwa ia merealisasikan algoritma penyortiran data.

Demikian pula sebuah model matematika yang baik tentang air di gelas tidak otomatis menjadikan gelas itu komputer untuk tugas sembarang.

Pendekatan struktur kausal dan pendekatan fungsi mekanistis mempunyai titik temu dalam menolak sekadar pelabelan sembarangan. Tetapi cakupan kriteria keduanya tidak identik, sehingga kita tidak akan menggabungkannya seolah satu definisi yang sama.

## PCO09.05 — Komputasi analog dan keterbatasan pengukuran

### Apa yang dimaksud dengan analog?

Kata *analog* berhubungan dengan Yunani *analogos*, yang berarti mempunyai perbandingan atau kesesuaian hubungan.

Dalam model komputasi analog yang diajarkan di sini, besaran fisik terukur dipakai sebagai variabel real yang berubah sesuai aturan.

Misalnya, posisi suatu penanda dapat mewakili nilai numerik melalui faktor skala.

```math
x=5p.
```

Jika $p$ diukur dalam sentimeter dan faktor skalanya lima satuan masalah per sentimeter, posisi 2 cm mewakili nilai sepuluh satuan masalah.

Mengapa perlu faktor skala? Variabel matematika dapat mempunyai rentang besar, sedangkan pembawa fisik mempunyai ukuran terbatas.

### Perbedaan analog dan digital

Suatu model analog mengerjakan transformasi atas besaran yang dimodelkan berubah kontinu. Suatu model digital mengerjakan transformasi atas simbol diskret yang dibedakan oleh mekanisme.

Perbedaan ini tidak ditentukan hanya oleh bahan perangkat.

Sebuah mekanisme berbasis tegangan bisa bekerja sebagai bagian analog bila nilai tegangan terus-menerus dipakai sebagai variabel. Tegangan juga dapat menjadi pembawa digital apabila mekanisme membaca kelas keadaan terpisah, seperti rentang rendah dan tinggi.

Digital tidak berarti bahwa semua besaran fisik di dalam perangkat berubah secara diskret. Analog juga tidak berarti bahwa sebuah perangkat mampu mewakili setiap bilangan real dengan ketelitian tak berhingga.

Perbedaan berada pada bagaimana besaran dipakai dalam organisasi pemrosesan.

Piccinini dalam Bagian 3.5 membedakan perangkat analog menurut transformasi variabel real, sedangkan perangkat digital memproses deretan digit. Ia juga membedakan komputasi analog dari sekadar membuat model yang menyerupai suatu sistem.

Contohnya, sebuah miniatur jembatan dapat membantu mempelajari struktur jembatan. Belum tentu miniatur itu adalah perangkat analog yang secara terorganisasi mengerjakan operasi matematika tertentu.

### Blok integrasi

Kita akan memakai komponen ideal berupa integrator. Istilah integrasi berakar dari Latin *integer*, utuh. Dalam kalkulus, integral mengakumulasikan kontribusi suatu fungsi sepanjang sebuah interval.

Definisikan sebuah blok yang menerima fungsi $v(t)$ dan mempunyai keluaran $y(t)$ dengan nilai awal $y_0$.

```math
y(t)=y_0+\int_0^t v(s)\,ds.
```

Jika $v$ kontinu, Teorema Dasar Kalkulus memberi:

```math
y'(t)=v(t).
```

Dengan demikian, integrator dapat merealisasikan hubungan diferensial tanpa harus menyimpan setiap sampel dalam bentuk digit.

**Contoh.** Ambil $v(t)=3$ dan $y_0=2$.

```math
\begin{aligned}
y(t)&=2+\int_0^t3\,ds\\
&=2+3t.
\end{aligned}
```

Pada waktu $t=4$, keluarannya 14 satuan.

Ini adalah hasil model matematika ideal. Perangkat nyata hanya dapat merealisasikan hasil dalam rentang operasi dan batas kesalahan yang ditentukan.

### Operasi dasar analog

Beberapa blok ideal yang relevan:

| Blok | Hubungan keluaran |
|---|---|
| Penjumlah | $z=x+y$ |
| Pengali konstanta | $z=ax$ |
| Pengali dua variabel | $z=xy$ |
| Sumber konstanta | $z=c$ |
| Integrator | $z'(t)=x(t)$ dengan kondisi awal |

Perhatikan bahwa operasi pada besaran fisik memerlukan konsistensi satuan. Jika dua masukan dinyatakan dalam satuan berbeda, kita tidak dapat langsung menjumlahkannya tanpa menentukan konversi yang benar.

Dalam model abstrak yang sudah dinormalisasi, besaran dapat dinyatakan dalam satuan yang telah disepakati.

### Umpan balik dan persamaan diferensial

Istilah *feedback* atau umpan balik berarti bahwa suatu keluaran kembali memengaruhi masukan atau operasi berikutnya.

Bayangkan model peluruhan:

```math
y'(t)=-2y(t),\qquad y(0)=4.
```

Untuk menyatakannya menggunakan blok ideal, bentuk terlebih dahulu masukan integrator:

```math
v(t)=-2y(t).
```

Masukkan $v(t)$ ke integrator yang mempunyai kondisi awal 4.

```math
y(t)=4-2\int_0^t y(s)\,ds.
```

Keluaran $y(t)$ kembali digunakan untuk menentukan $v(t)$.

Dari kalkulus kita mengetahui bahwa solusi masalah nilai awal ini ialah:

```math
y(t)=4e^{-2t}.
```

Verifikasi langsung: pada $t=0$, hasilnya 4. Turunan fungsi adalah $-8e^{-2t}=-2y(t)$.

Jadi model blok dengan integrator dan pengali konstanta dapat mewujudkan persamaan diferensial itu secara ideal.

### Dua integrator

Ambil model abstrak:

```math
y''(t)=-y(t),\qquad y(0)=1,\quad y'(0)=0.
```

Perkenalkan variabel tambahan $v=y'$.

```math
\begin{aligned}
y'&=v,\\
v'&=-y.
\end{aligned}
```

Dua integrator dengan kondisi awal yang tepat menghasilkan:

```math
\begin{aligned}
y(t)&=1+\int_0^t v(s)\,ds,\\
v(t)&=-\int_0^t y(s)\,ds.
\end{aligned}
```

Kandidat solusi $y(t)=\cos t$, $v(t)=-\sin t$ memenuhi kedua persamaan.

Kita tidak sedang membangun rangkaian fisik. Kita baru menunjukkan hubungan matematis yang harus dipenuhi oleh mekanisme analog yang merealisasikannya.

### Skala, saturasi dan rentang

Istilah *saturasi* berasal dari Latin *saturare*, memenuhi. Dalam pengukuran atau pemrosesan, saturasi terjadi ketika besaran mencapai batas kemampuan suatu bagian sehingga nilai yang lebih besar atau lebih kecil tidak lagi direalisasikan sesuai fungsi ideal.

Anggap suatu posisi fisik $p$ hanya dapat bergerak pada rentang $[-4,4]$ cm. Pilih pemetaan:

```math
x=10p.
```

Rentang nilai matematis yang bisa diwakili adalah $[-40,40]$.

Jika persoalan meminta nilai $x=60$, model posisi ini tidak dapat merealisasikannya tanpa mengganti skala atau medium.

Misalkan kita mengganti faktor menjadi 20 satuan masalah per sentimeter. Rentang menjadi $[-80,80]$.

Kita memperoleh rentang lebih besar. Tetapi jika ketelitian pembacaan posisi tidak berubah, kesalahan nilai yang direkonstruksi turut membesar.

### Pengaruh kesalahan baca

Jika posisi yang sebenarnya $p$ dibaca sebagai $\widehat p=p+e$ dan $\lvert e\rvert\le 0.02$ cm, maka dengan $x=10p$:

```math
\begin{aligned}
\widehat x-x&=10e,\\
\lvert\widehat x-x\rvert&\le0.2.
\end{aligned}
```

Dengan faktor skala 20, batas kesalahan yang sama menjadi $0.4$ satuan masalah.

Oleh sebab itu, memperbesar rentang melalui skala tidak selalu meningkatkan ketelitian.

### Kesalahan integrasi

Misalkan masukan ideal suatu integrator adalah $v(t)$, sementara masukan yang benar-benar diterima ialah $v(t)+\eta(t)$.

Anggap kedua integrator memiliki keadaan awal yang sama dan $\lvert\eta(t)\rvert\le\varepsilon$ pada interval $[0,T]$.

Perbedaan keluaran pada waktu $t$:

```math
\widehat y(t)-y(t)
=\int_0^t\eta(s)\,ds.
```

Dengan pertidaksamaan segitiga integral:

```math
\begin{aligned}
\lvert\widehat y(t)-y(t)\rvert
&\le\int_0^t\lvert\eta(s)\rvert\,ds\\
&\le\varepsilon t.
\end{aligned}
```

Jika $\varepsilon=0.03$ satuan nilai per satuan waktu dan $t=10$, batas kesalahan keluaran adalah 0.3 satuan nilai.

Ini merupakan batas model yang sangat khusus: integrator ideal menerima gangguan masukan terbatas. Kita belum memasukkan umpan balik, gangguan internal, perubahan parameter, atau saturasi.

Dalam sistem dengan umpan balik, kesalahan dapat tumbuh atau justru mereda tergantung dinamika. Tidak tepat menggeneralisasi batas linear tersebut untuk setiap mekanisme analog.

### Digital tidak bebas gangguan

Perangkat digital bisa tahan terhadap variasi fisik selama gangguan tidak menyebabkan keadaan keluar dari wilayah sah. Tetapi perangkat digital nyata dapat gagal dan mempunyai kesalahan.

Demikian pula tidak semua perangkat digital membutuhkan satu jam global. Beberapa model menerapkan perubahan diskret ketika peristiwa atau hubungan antarkomponen memenuhi syarat.

Yang membuat operasi bersifat digital dalam bahasan ini adalah pemrosesan simbol diskret, bukan kewajiban menggunakan satu cara penjadwalan waktu tertentu.

Dengan demikian, pernyataan analog versus digital perlu dipakai secara hati-hati. Ia menjelaskan bentuk besaran yang diproses, tidak memberikan jaminan mutlak tentang ketelitian, efisiensi atau reliabilitas.

### Kekuatan model analog

K3 mengulas peran integrator dan operasi aljabar dalam realisasi kelas persamaan diferensial. Artikel tersebut juga merujuk hasil lebih lanjut tentang fungsi aljabar-diferensial, yakni fungsi yang memenuhi hubungan polinomial antar-fungsi dan turunannya berdasarkan definisi serta kondisi teori tertentu.

Tidak semua rincian hasil teori itu dibuktikan dalam artikel tersebut. Karena itu, kita tidak akan menyatakan bahwa setiap fungsi real bisa dihitung tepat oleh perangkat analog berhingga.

Contoh kelas persamaan yang dapat kita analisis sendiri adalah osilator tadi. Kita mengetahui solusi dan dapat memeriksa hubungan blok matematika dengan solusi.

Bukti itu tidak menunjukkan bahwa perangkat fisik memiliki ketelitian tak terbatas. Ia juga tidak menunjukkan bahwa semua fenomena alam dapat dihitung tepat oleh mesin digital.

Batas model, data awal, ketelitian operasi, dan definisi "dapat dihitung" harus dinyatakan sebelum menilai klaim tersebut.

## PCO09.06 — Sistem hibrida, kuantisasi dan batas klaim

### Dua jenis pemrosesan dalam satu sistem

Kata *hibrida* berhubungan dengan Latin *hybrida*, sesuatu yang mempunyai asal atau sifat campuran.

Dalam sistem komputasi hibrida yang kita bahas, pemrosesan analog dan digital berinteraksi melalui batas yang ditentukan.

Bayangkan model pengatur suhu ruangan.

- Sensor menghasilkan besaran yang mewakili suhu secara analog.
- Bagian pengukur mengubah hasil pengamatan menjadi kode digital.
- Bagian digital menjalankan aturan berdasarkan kode.
- Sinyal keluaran mengatur keadaan perangkat model.

Contoh ini bersifat konseptual. Tidak ada spesifikasi teknis pemasangan perangkat.

Menilai sistem hibrida berarti memahami apa yang terjadi pada setiap batas, bukan hanya melihat jumlah komponen digital atau analog.

### Pengambilan sampel

Kata *sampel* berhubungan dengan kata *sample*, bagian yang diambil sebagai contoh. Pengambilan sampel berarti memilih nilai suatu besaran pada waktu tertentu.

Untuk fungsi analog $x(t)$, ambil waktu:

```math
t_k=kh,\qquad k=0,1,2,\ldots
```

Parameter $h$ adalah jarak antara dua waktu pengukuran.

Sampel yang diambil:

```math
x_k=x(kh).
```

Misalnya $x(t)=2t+1$ dan $h=0.5$, tiga sampel awal ialah:

```math
x_0=1,\qquad x_1=2,\qquad x_2=3.
```

Pengambilan sampel hanya memilih waktu. Ia tidak dengan sendirinya membatasi jumlah kemungkinan nilai dalam sampel.

### Kuantisasi

Kata *kuantisasi* berasal dari keluarga kata Latin *quantus*, berapa besar atau banyak. Kuantisasi memetakan nilai suatu besaran ke salah satu dari sejumlah tingkat.

Misalkan tingkat yang tersedia berada pada jarak $\Delta>0$. Dalam model pembulatan ke tingkat terdekat, setiap nilai $x$ dipetakan ke bilangan bulat terdekat dari $x/\Delta$, lalu dikalikan kembali dengan $\Delta$.

```math
Q(x)=\Delta\,\operatorname{round}(x/\Delta).
```

Di sini $\operatorname{round}$ adalah pembulatan ke bilangan bulat terdekat; kita menentukan aturan bila nilai tepat di tengah.

Jika nilai berada dalam rentang yang dicakup oleh tingkat yang sah dan tidak mengalami saturasi, kesalahan maksimum adalah:

```math
\lvert Q(x)-x\rvert\le\frac{\Delta}{2}.
```

**Contoh.** Jika $\Delta=0.25$ dan $x=0.62$:

```math
0.62/0.25=2.48.
```

Pembulatan memberi 2, sehingga:

```math
Q(0.62)=0.50.
```

Kesalahan absolutnya 0.12. Batas teoretis dalam model ini 0.125, sehingga contoh tersebut sesuai.

### Jumlah dan jarak tingkat

Misalkan kita memilih rentang $[0,1]$ dengan $N$ tingkat berjarak sama, termasuk 0 dan 1.

Jumlah sela di antara tingkat adalah $N-1$, bukan $N$.

```math
\Delta=\frac1{N-1}.
```

Jika menggunakan tiga bit untuk menyimpan indeks tingkat, terdapat $2^3=8$ indeks.

Dengan memakai semua indeks bagi rentang tersebut:

```math
\Delta=\frac17,
\qquad
\text{batas pembulatan}=\frac1{14}.
```

Ini merupakan salah satu konvensi pengaturan tingkat. Konvensi lain dapat membagi rentang ke dalam sejumlah sel kuantisasi dan memakai titik representatif di tengah masing-masing sel. Rumus jaraknya berbeda.

Yang penting adalah mendefinisikan tingkat, rentang, dan cara pembulatan sebelum menyebut batas kesalahan.

### Sampel waktu bukan kuantisasi nilai

Dua proses tersebut dapat terjadi secara terpisah.

- Mengambil nilai kontinu setiap satu detik adalah pengambilan sampel.
- Memetakan tiap nilai ke tingkat yang tersedia adalah kuantisasi.

Jika kita memiliki sampel pada waktu $0,1,2$, apakah kita mengetahui nilai pada $t=0.5$ secara tepat? Belum tentu.

Pertimbangkan dua fungsi:

```math
f(t)=0,\qquad g(t)=\sin(\pi t).
```

Keduanya sama pada semua waktu bulat.

```math
f(k)=g(k)=0,\qquad k\in\mathbb Z.
```

Namun $g(0.5)=1$, sedangkan $f(0.5)=0$.

Bahkan tanpa kesalahan kuantisasi, sampel pada waktu bulat tidak dapat membedakan kedua fungsi tersebut. Untuk merekonstruksi fungsi dari sampel, dibutuhkan asumsi lebih jauh tentang kelas sinyal.

Kita tidak membuktikan teorema sampling penuh dalam bab ini. Contoh di atas sudah menunjukkan batas kesimpulan yang dapat ditarik dari data diskret saja.

### Konversi dari dan ke digital

Dalam praktik biasanya dipakai istilah:

- ADC, *analog-to-digital conversion*, konversi dari besaran analog ke kode digital.
- DAC, *digital-to-analog conversion*, konversi dari kode digital ke besaran analog.

Kedua operasi tidak pada umumnya merupakan invers sempurna dari seluruh rentang kontinu. Banyak nilai analog dapat dipetakan ke kode yang sama.

Ambil tingkat jarak $0.2$. Nilai $0.31$ dan $0.39$ sama-sama dipetakan ke 0.4 oleh aturan pembulatan ke tingkat terdekat.

Jika kita hanya menyimpan kode 0.4, kita tidak dapat mengetahui apakah nilai awalnya 0.31 atau 0.39.

Ini merupakan contoh fungsi yang tidak injektif, yakni beberapa masukan berbeda menghasilkan keluaran yang sama.

Persoalan kehilangan informasi ini akan kita hubungkan dengan bab informasi berikutnya. Pada tahap sekarang, kita baru menyatakan sifat matematis pemetaan.

### Galat total pada batas hibrida

Anggap nilai sebenarnya $x$ diukur sebagai $x+e_s$ dengan $\lvert e_s\rvert\le0.02$. Hasil pengukuran dikuantisasi dengan jarak tingkat $\Delta=0.1$, dan pembulatan berlangsung tanpa saturasi.

Uraikan kesalahan:

```math
Q(x+e_s)-x
=[Q(x+e_s)-(x+e_s)]+e_s.
```

Maka:

```math
\begin{aligned}
\lvert Q(x+e_s)-x\rvert
&\le\lvert Q(x+e_s)-(x+e_s)\rvert
+\lvert e_s\rvert\\
&\le0.05+0.02\\
&=0.07.
\end{aligned}
```

Batas ini tidak memerlukan asumsi bahwa kedua kesalahan saling bebas secara probabilitas. Kita memakai pertidaksamaan segitiga atas nilai mutlak.

Kalau kuantisasi mengalami saturasi, bagian pertama dari batas tidak lagi berlaku secara otomatis.

### Menghubungkan hasil analog dan digital

Kita bisa menggunakan contoh peluruhan dari bagian sebelumnya.

Alih-alih merealisasikan hubungan diferensial secara langsung, pilih suatu aturan diskret sebagai pendekatan:

```math
y_{n+1}=y_n-2h\,y_n.
```

Aturan tersebut dikenal sebagai langkah Euler maju, yakni pendekatan berdasarkan turunan awal pada setiap interval kecil. Ia diperkenalkan di sini hanya untuk membandingkan jenis representasi, bukan sebagai metode numerik umum lengkap.

Jika $h=0.1$ dan $y_0=4$:

```math
\begin{aligned}
y_1&=(1-0.2)4=3.2,\\
y_2&=(1-0.2)3.2=2.56.
\end{aligned}
```

Pada waktu $t=0.2$, solusi eksak analog ideal ialah:

```math
y(0.2)=4e^{-0.4}\approx2.68128.
```

Selisih absolut sekitar 0.12128.

Angka ini berasal dari galat pendekatan diskret dengan langkah tertentu, bahkan seandainya perhitungan angka dilakukan tanpa galat pembulatan.

Galat pendekatan algoritma dan galat realisasi fisik merupakan hal berbeda. Dalam sistem nyata, keduanya bisa hadir sekaligus.

### Keterbatasan informasi dalam besaran real

Bilangan real dalam matematika dapat memerlukan tak berhingga digit untuk dinyatakan secara lengkap. Besaran fisik yang dipakai sebagai representasi bilangan tidak memberikan akses otomatis kepada seluruh digit itu.

Misalkan sebuah penanda memiliki rentang 0 sampai 1 cm dan pembacaan hanya dibedakan pada sela 0.01 cm.

Tidak mungkin dari satu pembacaan tersebut mengetahui digit ke-100 dari suatu bilangan umum yang diwakili posisi.

Menyatakan bahwa sebuah perangkat memuat angka real tertentu tidak cukup untuk membuktikan bahwa ia dapat menggunakan setiap informasi yang terkandung di dalam angka itu dalam arti matematis.

Karena itu, jika suatu klaim mengatakan mekanisme analog melampaui batas mesin Turing, kita perlu bertanya:

- Bagaimana masukan didefinisikan dan dipersiapkan?
- Bagaimana keluaran dapat dibaca dengan ketelitian yang dibutuhkan?
- Apakah diperlukan waktu, energi, atau rentang tak berhingga?
- Apakah hasil dijamin atau hanya diperoleh dari idealisasi model?

Tidak ada jawaban universal untuk semua model hanya dari fakta bahwa model tersebut menggunakan nilai real.

### Penyempurnaan model tidak sama dengan jaminan perangkat

Sistem analog bisa efektif untuk jenis transformasi tertentu. Sistem digital bisa lebih mudah menyimpan, menyalin, dan memeriksa simbol diskret berdasarkan rancangan yang tepat. Sistem hibrida dapat menggabungkan keduanya.

Tidak satu pun deskripsi tersebut menyatakan semua perangkat dalam satu kategori selalu lebih unggul daripada kategori lain.

Untuk membuat klaim yang bertanggung jawab, jelaskan tugas, pengkodean dan medium, aturan transformasi, ukuran galat, batas sumber daya, serta hasil uji.

Dengan cara itu kita membawa pertanyaan komputasi dari teori menuju dunia fisik tanpa mengorbankan ketelitian teori.

## Latihan bertahap

### A. Mekanisme dan penafsiran

1. Jelaskan perbedaan model matematis suatu benda dan mekanisme yang melaksanakan tugas tertentu.
2. Apakah pelabelan tiga foto daun cukup membuktikan adanya mesin tiga keadaan tertentu? Beri alasan.
3. Sebutkan tiga peran string yang dibahas Piccinini.
4. Apa perbedaan utama pengendalian langkah dalam alat bantu hitung manual dan perangkat yang dapat menjalankan rangkaian sendiri?
5. Berikan contoh perangkat yang memiliki dua pilihan operasi tetapi belum terbukti universal.
6. Mengapa kemampuan merealisasikan satu komputasi tidak otomatis berarti dapat merealisasikan setiap komputasi?
7. Apakah warna pembawa simbol menentukan fungsi logisnya?
8. Dalam model $c=0$ identitas dan $c=1$ negasi, berapa keluaran untuk $c=0,x=1$?
9. Hitung keluaran model yang sama untuk $c=1,x=1$.
10. Mengapa deskripsi mekanistis dan struktural tidak boleh dianggap definisi yang identik?

### B. Analog dan integral

11. Jika $x=4p$ dengan $p=2.5$, hitung $x$.
12. Jika $x=6p$ dan $x=15$, hitung $p$.
13. Untuk $z=3x-2$ dengan $x=4$, hitung $z$.
14. Untuk $v(t)=2$ dan $y(0)=3$, tentukan $y(t)$ jika $y'=v$.
15. Hitung hasil soal 14 ketika $t=5$.
16. Untuk $v(t)=t$ dan $y(0)=1$, tentukan keluaran integrator.
17. Untuk $v(t)=2t+3$ dan $y(0)=-1$, tentukan keluaran pada $t=2$.
18. Periksa apakah $y(t)=5e^{-3t}$ memenuhi $y'=-3y$, $y(0)=5$.
19. Ubah persamaan $y''=-4y$ menjadi sistem dua persamaan orde pertama.
20. Verifikasi $y(t)=\cos(2t)$ sebagai solusi soal 19 dengan $y(0)=1,y'(0)=0$.
21. Apa peran umpan balik pada persamaan $y'=-2y$?
22. Apakah model ideal integrator sendiri membuktikan perangkat fisik dapat menghitung integral dengan galat nol?

### C. Skala dan kesalahan

23. Jika $p$ berada di $[-3,3]$ cm dan $x=7p$, berapa rentang $x$?
24. Untuk rentang soal 23, apakah $x=25$ dapat direalisasikan?
25. Faktor skala minimum positif agar rentang yang sama mencakup $[-60,60]$?
26. Jika $x=8p$ dan kesalahan baca posisi maksimum 0.05 cm, berapa batas galat $x$?
27. Jika faktor skala dinaikkan menjadi 16, hitung batas galat baru.
28. Dengan gangguan integrator yang dibatasi 0.04 per satuan waktu dan waktu 6, hitung batas kesalahan keluaran bila kondisi awal sama.
29. Jika galat awal maksimum 0.1 ikut dimasukkan pada soal 28, berapa batas total?
30. Mengapa batas integral sebelumnya tidak otomatis berlaku untuk semua sistem umpan balik?
31. Berikan contoh bahwa digital tetap dapat mengalami gangguan.
32. Apakah perangkat digital menurut definisinya selalu memakai satu jam global?

### D. Sampel, konversi dan kuantisasi

33. Untuk $x(t)=3t-2$ dan $h=0.5$, hitung tiga sampel awal.
34. Untuk $x(t)=t^2$ dan $h=2$, hitung $x_0,x_1,x_2$.
35. Dengan tingkat jarak 0.5, hitung $Q(1.22)$.
36. Dengan tingkat jarak 0.5, hitung $Q(1.31)$.
37. Hitung galat absolut masing-masing hasil soal 35–36.
38. Jika ada 16 tingkat berjarak sama termasuk 0 dan 1, berapa jarak tingkat?
39. Jika memakai lima bit untuk indeks, berapa tingkat maksimum?
40. Dengan 32 tingkat termasuk 0 dan 1, berapa batas galat pembulatan ke tingkat terdekat?
41. Dua nilai 0.24 dan 0.26 dikuantisasi ke tingkat jarak 0.2. Hitung hasilnya.
42. Dari kode hasil soal 41, dapatkah kita membedakan kedua nilai masukan itu?
43. Untuk fungsi $f(t)=0$ dan $g(t)=\sin(2\pi t)$, bandingkan semua sampel pada waktu bulat.
44. Pada waktu $t=0.25$, apakah kedua fungsi soal 43 bernilai sama?
45. Jika galat sensor maksimum 0.015 dan tingkat kuantisasi berjarak 0.08 tanpa saturasi, hitung batas galat total.

### E. Batas klaim hibrida

46. Jelaskan perbedaan ADC dan DAC.
47. Mengapa sebuah ADC dengan tingkat terbatas tidak memiliki invers tunggal pada seluruh interval kontinu?
48. Untuk aturan Euler $y_{n+1}=y_n-2h\,y_n$, $h=0.2,y_0=5$, hitung $y_1,y_2$.
49. Untuk aturan soal 48, bandingkan $y_2$ dengan solusi eksak $5e^{-2t}$ pada $t=0.4$.
50. Jelaskan mengapa angka real matematis dengan tak berhingga digit bukan bukti sebuah perangkat fisik dapat mengakses semua digit tersebut.

## Pembahasan latihan

1. Model matematis mendeskripsikan perilaku benda. Mekanisme yang melaksanakan tugas membutuhkan hubungan antara masukan, bagian-bagian, aturan transformasi, dan hasil yang diperlukan.
2. Tidak. Label pada foto menunjukkan satu deskripsi jejak, tetapi belum membuktikan hubungan perpindahan yang andal pada kondisi alternatif.
3. Data, instruksi, hasil.
4. Pada alat bantu manual, pengguna menentukan operasi berikutnya. Pada perangkat yang menjalankan rangkaian sendiri, pengendalian lebih banyak dilaksanakan oleh organisasi mekanisme.
5. Perangkat yang hanya menambah satu atau mengurangi satu pada angka 0 sampai 9 mempunyai fungsi terbatas. Tidak ada di sini pembuktian universalitas.
6. Syarat untuk implementasi setiap komputasi dapat berbeda. Kemampuan mengikuti satu tabel tidak menghasilkan kemampuan mengikuti semua tabel.
7. Tidak. Warna hanya dapat menjadi pembawa keadaan bila mekanisme mampu membedakan dan menggunakan kode yang relevan.
8. 1.
9. 0.
10. Pendekatan struktur menekankan hubungan perpindahan abstrak dengan hubungan kausal, sedangkan mekanistis menekankan fungsi komponen dan organisasi mekanisme. Keduanya menolak pelabelan sembarang tetapi memiliki kriteria dan cakupan berbeda.
11. $x=10$.
12. $p=15/6=2.5$.
13. $z=10$.
14. $y(t)=3+2t$.
15. $y(5)=13$.
16. Integrasi memberi $y(t)=1+t^2/2$.
17. $y(t)=-1+t^2+3t$, sehingga $y(2)=9$.
18. Ya. Turunan $-15e^{-3t}=-3y(t)$ dan nilai awal 5.
19. Tetapkan $v=y'$. Sistemnya $y'=v$, $v'=-4y$.
20. Turunan pertama $-2\sin(2t)$ dan turunan kedua $-4\cos(2t)=-4y(t)$. Kondisi awal juga dipenuhi.
21. Keluaran $y$ menentukan masukan integrator $-2y$; hasil integrasi berikutnya kembali menentukan $y$.
22. Tidak. Model menetapkan fungsi ideal; perangkat nyata masih memiliki rentang, gangguan, dan ketelitian terbatas.
23. $[-21,21]$.
24. Tidak. 25 melampaui batas 21.
25. $60/3=20$ satuan masalah per cm.
26. $8\cdot0.05=0.4$.
27. $16\cdot0.05=0.8$.
28. $0.04\cdot6=0.24$.
29. $0.1+0.24=0.34$.
30. Umpan balik membuat galat dapat memengaruhi masukan berikutnya. Dinamika galat bisa berbeda dari integrator yang hanya menerima gangguan luar terbatas.
31. Besaran yang seharusnya berada dalam wilayah logis 0 dapat berpindah ke wilayah 1 atau wilayah tak sah akibat gangguan.
32. Tidak. Simbol diskret juga dapat diproses melalui aturan perubahan berdasarkan kejadian, tanpa satu jam global.
33. Pada $t=0,0.5,1$, hasilnya $-2,-0.5,1$.
34. Pada $t=0,2,4$, hasilnya $0,4,16$.
35. $Q(1.22)=1$ karena tingkat 1 lebih dekat daripada 1.5.
36. $Q(1.31)=1.5$.
37. Galat absolut 0.22 dan 0.19. Keduanya tidak melebihi 0.25.
38. $1/(16-1)=1/15$.
39. $2^5=32$.
40. $1/(2\cdot31)=1/62$.
41. Keduanya menuju 0.2. Untuk 0.26, jarak ke 0.2 adalah 0.06, lebih kecil daripada jarak 0.14 ke 0.4.
42. Tidak. Kedua nilai menerima kode sama.
43. Keduanya bernilai 0 pada setiap waktu bulat.
44. Tidak. $g(0.25)=1$ sedangkan $f(0.25)=0$.
45. Batas jumlah galat $0.015+0.08/2=0.055$.
46. ADC mengubah hasil pengukuran analog menjadi kode digital. DAC mengubah kode menjadi besaran keluaran analog yang didefinisikan.
47. Beberapa nilai berbeda dapat masuk ke tingkat sama. Jadi fungsi tidak injektif; invers tunggal pada seluruh interval tidak ada.
48. Faktor Euler $1-2h=0.6$, maka $y_1=3,y_2=1.8$.
49. Solusi eksak $5e^{-0.8}\approx2.24664$. Selisih absolut sekitar 0.44664.
50. Besaran fisik hanya dapat dipersiapkan, dibedakan, dan dibaca dalam batas kemampuan perangkat. Ketelitian tak berhingga pada matematika tidak otomatis dimiliki pengukuran fisik.

## Evaluasi mandiri

Nilai setiap soal 4 poin bila langkah dan alasan lengkap. Target 32/40. Jika soal 1, 4, 6, atau 10 belum dapat dijelaskan, ulangi bagian konseptual yang sesuai.

1. Sebuah jam mempunyai keadaan jarum dan sebuah perangkat penyortir menerima deretan digit. Jelaskan mengapa keduanya dapat dideskripsikan matematis tetapi fakta ini tidak membuktikan jam mempunyai fungsi menyortir digit. Bandingkan pendekatan Chalmers dan Piccinini.
2. Untuk blok integrator dengan masukan $v(t)=4t-1$ dan nilai awal 3, cari $y(t)$ dan $y(2)$.
3. Nyatakan persamaan $y''=-9y$ sebagai dua persamaan orde pertama. Verifikasi bahwa $y(t)=2\sin(3t)$ merupakan solusi ketika $y(0)=0,y'(0)=6$.
4. Posisi fisik terbatas pada $[-2,2]$ cm. Bandingkan faktor skala 5 dan 15 untuk rentang masalah serta kesalahan baca maksimum 0.01 cm. Jelaskan pertukaran antara rentang dan ketelitian.
5. Integrator ideal mempunyai galat awal paling besar 0.07 dan gangguan masukan paling besar 0.03. Derivasikan batas kesalahan setelah lima satuan waktu.
6. Sebuah pengukuran kontinu $x(t)$ dibaca setiap dua satuan waktu. Tunjukkan bahwa $f(t)=0$ dan $g(t)=\sin(\pi t/2)$ menghasilkan semua sampel sama tetapi mempunyai nilai berbeda di antara sampel.
7. Delapan tingkat berjarak sama mencakup interval $[0,14]$ termasuk kedua batas. Tentukan jarak tingkat dan batas galat pembulatan, lalu kuantisasi 9.4.
8. Sistem mempunyai kesalahan sensor maksimum 0.04 dan jarak tingkat kuantisasi 0.2 tanpa saturasi. Turunkan batas galat total dengan pertidaksamaan segitiga. Apa yang berubah jika terjadi saturasi?
9. Aproksimasi Euler untuk $y'=-2y$ mempunyai $h=0.25,y_0=8$. Hitung hasil tiga langkah dan bandingkan dengan solusi eksak pada $t=0.75$.
10. Jelaskan mengapa model analog ideal dengan keadaan bilangan real tidak otomatis membuktikan kemampuan fisik melampaui mesin Turing. Sebutkan sekurangnya tiga asumsi yang perlu diperiksa.

## Pembahasan evaluasi

**1.** Jam dan penyortir sama-sama mempunyai keadaan dan evolusi yang dapat dimodelkan. Namun kemampuan menyortir memerlukan spesifikasi urutan, pemetaan digit, dan aturan perubahan yang benar pada beragam masukan. Dalam kerangka Chalmers, hubungan kausal perlu memenuhi perpindahan abstrak itu secara andal. Dalam kerangka Piccinini, bagian dan fungsi mekanisme perlu menjelaskan pemrosesan string. Tidak cukup memberi label digit pada posisi jarum.

**2.** Integral dengan kondisi awal:

```math
\begin{aligned}
y(t)&=3+\int_0^t(4s-1)\,ds\\
&=3+2t^2-t,\\
y(2)&=3+8-2=9.
\end{aligned}
```

**3.** Perkenalkan $v=y'$.

```math
y'=v,\qquad v'=-9y.
```

Untuk kandidat $y(t)=2\sin(3t)$:

```math
y'(t)=6\cos(3t),
\qquad
y''(t)=-18\sin(3t)=-9y(t).
```

Nilai awalnya $y(0)=0$ dan $y'(0)=6$. Kandidat memenuhi seluruh syarat.

**4.** Faktor 5 merealisasikan rentang $[-10,10]$ dan menghasilkan batas galat $5\cdot0.01=0.05$. Faktor 15 merealisasikan rentang $[-30,30]$ dengan batas galat $0.15$. Rentang tiga kali lebih lebar sekaligus batas galat tiga kali lebih besar bila ketelitian posisi tetap.

**5.** Misalkan galat awal $e_0$ dan gangguan masukan $\eta(s)$.

```math
\begin{aligned}
\widehat y(t)-y(t)&=e_0+\int_0^t\eta(s)\,ds,\\
\lvert\widehat y(t)-y(t)\rvert
&\le0.07+0.03t.
\end{aligned}
```

Pada $t=5$, batasnya $0.07+0.15=0.22$.

**6.** Waktu sampel $t_k=2k$. Maka:

```math
g(2k)=\sin(\pi k)=0=f(2k).
```

Tetapi pada $t=1$, $g(1)=1$, sedangkan $f(1)=0$. Data sampel tidak menentukan fungsi di antara titik-titik tersebut tanpa asumsi tambahan.

**7.** Delapan tingkat membentuk tujuh sela.

```math
\Delta=14/7=2.
```

Batas galat pembulatan 1. Tingkat terdekat untuk 9.4 ialah 10, dengan galat absolut 0.6.

**8.** Pisahkan kesalahan ukur dan kuantisasi.

```math
\begin{aligned}
\lvert Q(x+e_s)-x\rvert
&\le\lvert Q(x+e_s)-(x+e_s)\rvert+\lvert e_s\rvert\\
&\le0.2/2+0.04\\
&=0.14.
\end{aligned}
```

Jika terjadi saturasi, syarat bagi batas setengah sela tidak otomatis berlaku. Kita harus mengetahui rentang tingkat dan besar pelampauan.

**9.** Faktor Euler $1-2(0.25)=0.5$.

```math
y_1=4,\quad y_2=2,\quad y_3=1.
```

Solusi eksak di $t=0.75$:

```math
8e^{-1.5}\approx1.78504.
```

Selisih absolut sekitar 0.78504. Ini galat diskretisasi dalam model yang ideal, bukan pengukuran aktual suatu perangkat.

**10.** Nilai real dalam teori dapat menyimpan informasi matematis tak berhingga. Perangkat fisik belum tentu dapat mempersiapkan masukan dengan ketelitian yang diperlukan, mentransformasikannya tanpa galat, atau membaca keluarannya dengan ketelitian yang sama. Waktu, energi, rentang, dan sifat aturan juga perlu diperiksa. Klaim melampaui model mesin Turing membutuhkan model dan bukti yang mendefinisikan semua syarat, bukan sekadar penggunaan bilangan real.

## Rujukan dan batas cakupan

- K2 David J. Chalmers, *On Implementing a Computation*, Minds and Machines 4, hlm. 391–402, DOI [10.1007/BF00974166](https://doi.org/10.1007/BF00974166), terutama hlm. 396–402 tentang batas penafsiran, komputasi sederhana, dan beberapa deskripsi kausal; [naskah jurnal](https://zoo.cs.yale.edu/classes/cs471/13s/13s-papers/chalmers-computation.pdf#page=1).
- K3 Gualtiero Piccinini, *Computers*, Pacific Philosophical Quarterly 89 (2008), hlm. 32–73, DOI [10.1111/j.1468-0114.2008.00309.x](https://doi.org/10.1111/j.1468-0114.2008.00309.x), [PDF institusi](https://profiles.umsl.edu/files/39808593/Computers.pdf). Bagian 1–2 hlm. 34–36 tentang mekanisme dan kalkulator, serta Bagian 3.5 hlm. 46–52 tentang analog, digital, integrator, skala, gangguan, dan hibrida telah ditinjau dari teks primer, termasuk [salinan yang diunggah penulis](https://www.researchgate.net/publication/279265687_COMPUTERS). Awal Bagian 3.6 hlm. 52–53 ditinjau untuk membedakan organisasi pemrosesan dan urutan operasi.

Penjelasan fungsi kalkulator dan organisasi kausal diadaptasi sebagai sintesis pedagogis, bukan persamaan definisi kedua penulis. Penyederhanaan dalam K3 tentang jam digital, ketahanan terhadap gangguan, dan kapasitas analog tidak diangkat menjadi jaminan universal.

Contoh integrator, pembuktian batas galat, penskalaan, model kuantisasi, sampel, Euler, dan semua latihan merupakan konstruksi baru dengan prasyarat kalkulus dari domain matematika. Tidak ada klaim pembuktian teorema sampling umum atau klasifikasi lengkap komputabilitas fungsi real. Rancangan transistor dan arsitektur perangkat ditunda ke domain perangkat keras.
