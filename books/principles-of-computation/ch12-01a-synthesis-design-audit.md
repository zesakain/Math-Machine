# Bab 12.1 A — Sintesis perancangan dan pemeriksaan mesin

Kita telah mengenal bahasa formal, mesin berhingga, mesin Turing, kompleksitas, serta keterkaitan model dan mekanisme fisik. Sekarang kita menyatukannya dalam satu tugas: merancang mesin kecil, membuktikan perilakunya, dan menilai klaim tentang implementasinya.

Mesin berikut adalah rancangan abstrak orisinal. Tidak dibutuhkan bahasa pemrograman. Kebenaran model dibuktikan di kertas; klaim keberhasilan alat nyata memerlukan pengukuran tersendiri.

## PCO12.01 — Sintesis: spesifikasi, representasi dan kemampuan mesin

### Tentukan masalah sebelum memilih alat

Kita hendak memeriksa pesan berisi bit data dan satu bit pemeriksa paritas. Tiga lapis harus dipisah: objek pesan, representasi berupa urutan simbol, dan fungsi keluaran.

Alfabet masukan:

```math
\Sigma=\{s,0,1,c,e\}.
```

Simbol $s$ menandai awal, $c$ pemisah data dan pemeriksa, serta $e$ penutup bingkai. Masukan yang formatnya sah adalah

```math
s\,w\,c\,b\,e,
\qquad w\in\{0,1\}^+,\quad b\in\{0,1\}.
```

Tanda $+$ berarti data sekurang-kurangnya satu bit. Definisikan paritas

```math
p(w)=\left(\sum_{i=1}^{|w|}w_i\right)\bmod2.
```

Target keluaran terdiri atas tiga token: $\operatorname{OK}_0$, $\operatorname{OK}_1$, dan $\operatorname{ERR}$. Bila format sah dan $b=p(w)$, hasilkan $\operatorname{OK}_b$. Semua masukan lain menghasilkan ERR.

Akhir masukan adalah peristiwa terpisah dari simbol $e$. Jika simbol tambahan muncul setelah $e$, kata bukan satu bingkai lengkap yang sah. Jadi $s0c0es$ ditolak. Protokol banyak bingkai beruntun memerlukan spesifikasi lain.

Contoh $s101c0e$ menghasilkan OK0, sebab data 101 memiliki dua angka satu. Kata $s1101c1e$ menghasilkan OK1, sebab tiga angka satu. Kata $s11c1e$ formatnya benar tetapi pemeriksa salah, maka ERR. Kata $sc0e$ (data kosong), $s1c1$ (penutup hilang), dan $s0c00e$ (pemeriksa ganda) semuanya ERR.

Ini hasil yang dituntut spesifikasi, belum bukti mesin menghasilkan hasil tersebut.

### Representasi berbeda, fungsi sama

Lima simbol dapat diwakili oleh lima kartu berlabel, atau kita dapat memakai tepat tiga bit per simbol:

| Simbol | Kode |
|---|---|
| s | 000 |
| 0 | 001 |
| 1 | 010 |
| c | 011 |
| e | 100 |

Setiap blok berbeda dan berukuran tiga. Bila awal stream dikenali, decoder membaca blok demi blok. Blok 101, 110, 111 tidak sah. Jumlah bit yang tidak kelipatan tiga berarti blok akhir tidak lengkap dan harus ditolak.

Contoh pengodean $s10c1e$:

```math
000\ 010\ 001\ 011\ 010\ 100.
```

Spasi membantu pembaca, bukan bagian pesan. Jika semua bit asli tersedia dan pembacaan dimulai tepat pada awal, $\operatorname{decode}(\operatorname{encode}(w))=w$ bagi setiap kata simbol sah; bukti induksi menambah satu blok tiga bit yang memetakan satu simbol asal.

Jika satu bit hilang, batas blok berikut bisa bergeser; skema ini tidak menjanjikan sinkronisasi ulang. Kita tidak boleh mengklaim fault recovery yang tidak dispesifikasikan.

Komposisi decoder dan validator perlu mempertahankan operasi target. Jika simbol langsung diwakili kartu, decoder tidak diperlukan pada lapisan yang sama. Kesetaraan fungsi abstrak tidak otomatis berarti dua realisasi mempunyai waktu dan energi yang sama.

### Pilih kemampuan mesin yang sesuai

Format dapat diperiksa dengan mengetahui tahap pembacaan saat ini, tanpa menyimpan seluruh kata. Paritas juga hanya memerlukan satu bit keadaan, dibalik jika membaca angka satu, bukan pencacah jumlah angka satu tanpa batas. Ini alasan memilih automaton berhingga, bukan mesin Turing yang lebih kuat daripada kebutuhan target.

Ubah target menjadi memeriksa apakah data sama persis dengan salinannya setelah $c$:

```math
L_{\mathrm{copy}}=\{swcwe:w\in\{0,1\}^+\}.
```

Bahasa ini tidak reguler. Buktikan dengan prefiks. Ambil seluruh $2^m$ kata biner panjang $m$. Jika DFA memiliki kurang dari $2^m$ keadaan, dua kata berbeda $u,v$ menyebabkan keadaan sama setelah prefiks $su,sv$. Tambahkan kelanjutan $cue$. Kata $sucue$ anggota, sedangkan $svcue$ bukan. Karena sebelumnya keadaan sama dan kelanjutannya sama, mesin memberi keputusan sama. Kontradiksi. Pilih $m$ cukup besar untuk mengalahkan jumlah keadaan tetap.

Jika data dibatasi $m\le M$ dengan $M$ tetap, bahasa menjadi berhingga dan reguler. Namun argumen tadi menunjukkan banyak keadaan dapat tumbuh eksponensial terhadap batas $M$ pada keluarga masalah. Maka kemampuan untuk panjang terbatas berbeda dari kemampuan untuk panjang tak dibatasi, dan keberadaan alat bukan jaminan efisiensi.

Data $00$ dan $11$ memiliki paritas sama tetapi berbeda. Satu bit paritas bukan pemeriksa kesamaan isi lengkap. Kita tidak boleh mengubah tujuan validator tanpa mengubah invarian, model dan bukti.

## PCO12.02 — Perancangan mesin kecil, bukti dan uji masukan

### Transduser keluaran akhir

Transduser (transducer) mengubah suatu bentuk input menjadi output. Gunakan transduser deterministik berhingga yang membaca kata masukan, lalu mengeluarkan tepat satu token berdasarkan keadaan terakhir.

Keadaan rancangan:

- $Q_0$: belum membaca simbol awal.
- $Q_N$: sudah membaca $s$, belum ada data.
- $Q_E$, $Q_O$: data nonkosong dengan paritas genap/ganjil.
- $Q_{CE}$, $Q_{CO}$: telah membaca pemisah $c$ dan menunggu pemeriksa.
- $Q_{PE}$, $Q_{PO}$: pemeriksa cocok, menunggu $e$.
- $Q_{FE}$, $Q_{FO}$: bingkai lengkap sah, menunggu akhir masukan.
- $Q_D$: keadaan gagal menyerap semua masukan berikut.

E dan O berasal dari even dan odd. Nama membantu pembaca; tabel menentukan perilaku.

| Keadaan | s | 0 | 1 | c | e |
|---|---|---|---|---|---|
| Q0 | QN | QD | QD | QD | QD |
| QN | QD | QE | QO | QD | QD |
| QE | QD | QE | QO | QCE | QD |
| QO | QD | QO | QE | QCO | QD |
| QCE | QD | QPE | QD | QD | QD |
| QCO | QD | QD | QPO | QD | QD |
| QPE | QD | QD | QD | QD | QFE |
| QPO | QD | QD | QD | QD | QFO |
| QFE | QD | QD | QD | QD | QD |
| QFO | QD | QD | QD | QD | QD |
| QD | QD | QD | QD | QD | QD |

Mulai di $Q_0$. Fungsi keluaran akhir:

```math
\lambda(q)=
\begin{cases}
\operatorname{OK}_0,&q=Q_{FE},\\
\operatorname{OK}_1,&q=Q_{FO},\\
\operatorname{ERR},&\text{selain itu}.
\end{cases}
```

Semua pasangan keadaan dan simbol memiliki transisi. Keluaran hanya saat akhir masukan, bukan saat pertama masuk keadaan bingkai lengkap.

### Invarian prefiks dan bukti kebenaran total

Tulis $u$ untuk prefiks yang telah dibaca. Klaim bahwa keadaan tepat mencerminkan kelas prefiks berikut.

- $Q_0$ jika dan hanya jika $u=\epsilon$.
- $Q_N$ jika dan hanya jika $u=s$.
- $Q_E$ atau $Q_O$ jika dan hanya jika $u=sw$, data nonkosong, masing-masing paritas 0 atau 1.
- $Q_{CE}$ atau $Q_{CO}$ jika dan hanya jika $u=swc$, data nonkosong, masing-masing paritas 0 atau 1.
- $Q_{PE}$ atau $Q_{PO}$ jika dan hanya jika $u=swcb$ dengan $b=p(w)$, masing-masing paritas 0 atau 1.
- $Q_{FE}$ atau $Q_{FO}$ jika dan hanya jika $u=swcbe$ dengan seluruh syarat target, masing-masing pemeriksa 0 atau 1.
- $Q_D$ jika dan hanya jika kata tidak termasuk kelas di atas.

**Basis:** prefiks kosong, keadaan $Q_0$.

**Induksi:** anggap klaim benar setelah $u$. Baca simbol $a$. Di $Q_0$ hanya $s$ membentuk prefiks sah; di $Q_N$ hanya bit memulai data. Di $Q_E,Q_O$, baca nol mempertahankan paritas, baca satu menukar paritas, sebab

```math
p(wa)=(p(w)+a)\bmod2
```

untuk bit $a$. Pemisah $c$ mengakhiri data. Di $Q_{CE},Q_{CO}$ hanya bit pemeriksa yang cocok tetap sah. Di $Q_{PE},Q_{PO}$ hanya $e$ menutup bingkai. Di $Q_{FE},Q_{FO}$ simbol tambahan membuat format salah. Semua transisi ini tepat seperti tabel.

Mengapa $Q_D$ menyerap? Gabungan kelas bukan-error adalah semua prefiks dari suatu bingkai sah, karena setiap kelas parsial dapat diperpanjang menjadi suatu bingkai sah. Jika $u$ bukan prefiks bingkai sah mana pun, maka $ua$ juga bukan. Andaikan $ua$ prefiks, maka $u$ prefiks dari bingkai yang sama, kontradiksi.

Klaim dipertahankan oleh setiap simbol. Induksi berlaku untuk semua kata berhingga. Ketika masukan selesai, keadaan $Q_{FE},Q_{FO}$ tepat bagi bingkai sah dan keluaran sesuai paritas. Semua keadaan lain menghasilkan ERR. Mesin membaca tepat satu simbol per langkah, sehingga berhenti setelah semua simbol. Ini membuktikan kebenaran total, bukan hanya contoh berhasil.

### Jejak dan tes negatif

Untuk $s101c0e$:

```math
Q_0\xrightarrow{s}Q_N\xrightarrow{1}Q_O
\xrightarrow{0}Q_O\xrightarrow{1}Q_E
\xrightarrow{c}Q_{CE}\xrightarrow{0}Q_{PE}
\xrightarrow{e}Q_{FE}.
```

Hasil OK0. Untuk $s11c1e$:

```math
Q_0\xrightarrow{s}Q_N\xrightarrow{1}Q_O
\xrightarrow{1}Q_E\xrightarrow{c}Q_{CE}
\xrightarrow{1}Q_D\xrightarrow{e}Q_D.
```

Hasil ERR. Untuk $s1c1$:

```math
Q_0\xrightarrow{s}Q_N\xrightarrow{1}Q_O
\xrightarrow{c}Q_{CO}\xrightarrow{1}Q_{PO}.
```

Karena penutup hilang, hasil ERR. Untuk $s0c0es$, prefiks $s0c0e$ sempat membawa ke $Q_{FE}$, kemudian $s$ terakhir membawa $Q_D$. Maka ERR.

| Masukan | Hasil target |
|---|---|
| kata kosong | ERR |
| s | ERR |
| sc0e | ERR |
| s0c0e | OK0 |
| s1c1e | OK1 |
| s111c1e | OK1 |
| s010c0e | ERR |
| s010c1e | OK1 |
| s0c00e | ERR |
| s1c1 | ERR |
| s0c0es | ERR |
| e | ERR |

Ini kasus uji matematis yang bisa ditelusuri dari tabel. Kasus positif minimum panjang lima. Sebagai audit penulisan, tabel abstrak juga diperiksa terhadap spesifikasi melalui enumerasi seluruh 97.656 kata berpanjang 0 sampai 7; ada 14 kata sah dan tidak ada ketidaksesuaian. Hitungan itu adalah uji model, bukan bukti tambahan yang diperlukan bagi induksi maupun klaim alat nyata telah diuji.

Verifikasi menanyakan apakah rancangan memenuhi spesifikasi yang ditulis. Validasi menanyakan apakah spesifikasi tersebut cocok dengan tujuan pengguna. Dalam contoh ini targetnya hanya format dan paritas. Bila tujuan sebenarnya mengautentikasi pengirim, target tidak cukup meski tabel terbukti benar.

### Uji transisi, keterjangkauan dan pemeriksaan ekuivalensi

Ada 11 keadaan dan lima simbol, sehingga 55 pasangan keadaan-simbol. Jika penguji dapat menetapkan keadaan internal, setiap pasangan dapat dipersiapkan dan transisi diperiksa. Tanpa akses internal, kita dapat memakai prefiks saksi.

| Keadaan | Prefiks pencapai |
|---|---|
| Q0 | kata kosong |
| QN | s |
| QE | s0 |
| QO | s1 |
| QCE | s0c |
| QCO | s1c |
| QPE | s0c0 |
| QPO | s1c1 |
| QFE | s0c0e |
| QFO | s1c1e |
| QD | e |

Setelah prefiks, uji satu simbol tambahan. Bila hanya keluaran akhir dapat diamati, beberapa keadaan tampak sama. Misalnya $Q_E$ dan $Q_O$ sama-sama menghasilkan ERR jika berhenti saat itu, tetapi kelanjutan $c0e$ membedakan keduanya. Ini alasan pengujian black-box membutuhkan kelanjutan yang dapat membedakan efek keadaan internal, bukan hanya memasukkan satu simbol.

Untuk membandingkan dua transduser deterministik abstrak berhingga, bentuk graf produk keadaan. Telusuri semua pasangan yang dapat dicapai dari pasangan awal dengan simbol sama. Jika ada pasangan dengan keluaran akhir berbeda, prefiks yang mencapainya merupakan kontra-contoh. Jika semua pasangan terjangkau memiliki keluaran sama, setiap kata membawa pasangan ke salah satu keadaan terjangkau tersebut, maka keluaran sama untuk semua kata. Ini metode keputusan ekuivalensi dalam kelas mesin berhingga, bukan algoritme untuk ekuivalensi semua mesin Turing.

Jika kedua mesin masing-masing 11 dan 8 keadaan dengan alfabet lima simbol, ada paling banyak 88 pasangan dan 440 transisi yang perlu diperiksa. Batas ini berbeda dari jumlah kata masukan, yang tak terbatas.

### Sumber daya dan pemetaan fisik

Untuk $n$ simbol, mesin abstrak menjalankan tepat $n$ transisi lalu membaca output akhir. Waktu $O(n)$ dan keadaan tersimpan konstan terhadap $n$. Untuk 11 keadaan berbeda, pengodean biner membutuhkan sekurang-kurangnya empat bit agar kode berbeda, sebab

```math
2^3=8<11\le16=2^4.
```

Ini bukan bukti mesin minimum memiliki 11 keadaan; hanya ukuran pengodean keadaan bagi rancangan ini.

Decoder tiga bit juga berhingga: simpan fase blok dan bit yang telah dibaca. Komposisi decoder-validator berbiaya linear terhadap panjang bit input. Kode tak sah mengaktifkan keadaan gagal.

Pengodean one-hot memakai sebelas penanda dengan tepat satu aktif. Ketika satu simbol diterima, mekanisme harus berpindah ke penanda keadaan baru sesuai tabel. Jika dua penanda aktif akibat gangguan, keadaan konkret tidak lagi sesuai abstraksi. Kebijakan deteksi/pemulihan diperlukan.

Pengodean empat bit memberi lima kode tak terpakai. Representasi dan fungsi transisi perlu menentukan bagaimana mendeteksi kondisi itu atau masuk error-state jika klaim sistem mencakup gangguan tersebut. Bukti logika terhadap abstraksi sehat tidak otomatis membuktikan mekanisme fisik bebas gangguan.

### Batas paritas sebagai pemeriksa kesalahan

Paritas mendeteksi setiap perubahan satu bit data jika bit pemeriksa tetap. Dua perubahan bit dapat meninggalkan paritas sama; $00$ dan $11$ keduanya genap. Perubahan data sekaligus pemeriksa juga dapat lolos. Karena itu validator bukan koreksi semua kerusakan atau autentikasi.

Anggap format sempurna dan $N=m+1$ bit terdiri dari $m$ bit data dan satu pemeriksa. Tiap bit dibalik independen dengan peluang $p$. Masukan semula sah tetap lolos jika jumlah flip genap.

Definisikan indikator flip $B_i$. Karena independen,

```math
\mathbb E[(-1)^{\sum_i B_i}]
=\prod_i\mathbb E[(-1)^{B_i}]
=(1-2p)^N.
```

Tanda bernilai satu jika genap dan minus satu jika ganjil. Karena total peluang kedua kejadian satu,

```math
\Pr[\text{genap}]=\frac{1+(1-2p)^N}{2}.
```

Peluang bingkai rusak tetapi lolos adalah

```math
\frac{1+(1-2p)^N}{2}-(1-p)^N.
```

Untuk dua bit data dan satu pemeriksa, $p=0{,}1$, peluang genap $[1+0{,}8^3]/2=0{,}756$. Peluang tidak ada flip $0{,}9^3=0{,}729$. Rusak tetapi lolos $0{,}027$, tepat peluang dua flip $\binom32 0{,}1^2 0{,}9$.

Ini hasil matematis dengan asumsi flip independen dan simbol format tidak rusak, bukan pengukuran kanal nyata. Jika bit hilang atau noise berkorelasi, model harus diubah.

### Bukti dan pengujian saling melengkapi

Bukti induksi meliputi kata berhingga sepanjang apa pun. Uji berhingga dapat menemukan kesalahan penyalinan tabel atau implementasi keadaan, tetapi uji positif saja tidak membuktikan semua sifat. Sebelum membuat klaim device, kita perlu representasi konkret yang benar, timing, stimulus, hasil pengamatan, dan cakupan gangguan. Rancangan formal ini bukan perangkat yang sudah dibangun.

## PCO12.03 — Audit hipotesis, klaim komputabilitas dan batas fisik

### Empat tingkat pernyataan

**Spesifikasi:** validator harus mengeluarkan ERR bila format atau paritas salah. Ini syarat target, bukan laporan hasil.

**Teorema di dalam model:** tabel 11 keadaan memenuhi target pada semua kata berhingga. Ini klaim formal dengan bukti induksi di atas.

**Evidence implementasi:** alat fisik memberikan jejak yang sama pada stimulus yang diuji. Klaim membutuhkan alat, data uji, kondisi, dan observasi. Tidak diberikan hanya karena tabel formal benar.

**Hipotesis umum:** semua komputasi fisik yang dapat digunakan menghitung fungsi dalam batas Turing. Ini modest Physical CT menurut Piccinini, yang bersifat empiris. Contoh validator tidak memutus hipotesis universal tersebut.

Bentuk evidence harus sesuai bentuk klaim. Bukti matematika sah dalam model tanpa eksperimen fisik, tetapi keberadaan perangkat nyata tidak dapat disimpulkan dari simbol matematika saja.

### Audit target dan representasi

Tentukan apakah target sebuah bahasa keputusan, fungsi total/parsial, atau relasi hasil yang ditoleransi. Validator adalah fungsi total dari kata simbol berhingga ke tiga token. Jika tujuan diubah menjadi "tolak semua pesan berbahaya", kita belum punya spesifikasi formal tentang berbahaya. Tidak ada pembuktian yang dapat diterapkan tanpa definisi target.

Jika media diubah, buktikan diagram encode-decode dan jalannya operasi. Kode tidak sah perlu perilaku yang ditetapkan. Untuk calon perangkat, pemetaan keadaan konkret ke keadaan abstrak harus benar pada transisi yang relevan, bukan hanya cocok dengan satu riwayat. Inilah alasan kajian implementasi Chalmers dan Piccinini menekankan organisasi dan keadaan kontrafaktual.

Sebagai contoh, pengamat dapat menamai urutan lampu suatu alat dengan nama $Q_E,Q_O$ sesudah melihat satu input. Namun jika saat input diubah lampu tidak mengikuti tabel, pemetaan itu tidak mendukung implementasi mesin. Satu jejak yang cocok belum menunjukkan aturan yang diklaim.

### Audit komputabilitas dan biaya

Jika klaim berbunyi "mesin berhingga mampu membandingkan dua salinan data berpanjang tak terbatas tanpa memori tambahan", periksa tugasnya. Bukti prefiks pada bagian sebelumnya menolak klaim untuk bahasa salinan tersebut. Untuk batas input tetap, masalah berubah.

Jika klaim "mesin Turing tak dapat menghitung sesuatu karena pencarian saya eksponensial", pisahkan waktu dan komputabilitas. Prosedur eksponensial yang selalu berhenti tetap pemutus efektif. Membuktikan ketakterputusan memerlukan argumentasi terhadap semua pemutus (diagonalisasi atau reduksi). Membuktikan di luar P memerlukan batas semua algoritme polinomial, bukan biaya satu prosedur.

Jika memakai reduksi polinomial $L\le_p M$, periksa dua arah ekuivalensi $x\in L\iff f(x)\in M$, waktu, dan panjang keluaran. Dari $M\in P$ mengikuti $L\in P$, bukan sebaliknya. Kesulitan $L$ dapat ditransfer ke $M$ hanya jika arah dan tipe reduksi tepat.

Jika menggunakan bit acak, periksa distribusi, independensi, galat satu atau dua sisi, serta waktu terburuk atau harapan. Kode paritas tidak menjamin keamanan, dan menebak sertifikat acak tidak otomatis memecahkan NP.

Jika menggunakan prosesor paralel, bandingkan work/span dalam model yang sama. Menurunkan waktu berlalu dengan lebih banyak pelaksana tidak otomatis menurunkan kerja. Jika memakai model kuantum, sebutkan himpunan gerbang, uniformitas, dan kesalahan. Simulasi klasik lambat tidak menunjukkan fungsi baru di luar Turing.

### Audit informasi, mekanisme dan batas fisik

Informasi Shannon mengukur distribusi, bukan otomatis makna. Token pesan dapat tidak mewakili kalimat manusia dan operasi paritas tetap terdefinisi. Jika pesan mewakili sensor, pemeriksa paritas tidak menjamin sensor mengukur keadaan dunia dengan benar.

Jika medium menggunakan sakelar, cahaya atau gerak mekanik, bukti logika dapat dipertahankan setelah kesetaraan representasi dan transisi aktual diperlihatkan. Namun energi, latensi dan noise tidak otomatis sama. Pembahasan Landauer membedakan batas ideal penghapusan informasi logis dari total energi alat. Jumlah gerbang bukan pengukuran konsumsi energi.

Jika diklaim hiperkalkulator fisik, periksa target nonkomputabel, input-output terbaca, aturan independen, repeatability, settability, constructibility dan reliability. Bila model memasukkan oracle HALT atau konstanta real tak komputabel, itu perubahan asumsi sumber daya, bukan bukti alat dapat disiapkan dan dibaca.

### Matriks klaim dan pemeriksaan

| Klaim | Bukti relevan | Belum otomatis |
|---|---|---|
| Bahasa validator reguler | DFA dan bukti transisi | prototype fisik |
| Dua alat memakai kode berbeda | pemetaan encode-decode | energi/noise sama |
| Masalah berada di NP | sertifikat pendek dan verifikasi | masalah di luar P |
| DAG punya speedup ideal | hitung W dan S, asumsi model | detik pada perangkat nyata |
| BPP galat kecil | bukti probabilitas dan biaya | bit fisik ideal |
| Kuantum standar dapat disimulasikan Turing | konstruksi simulasi efektif | waktu polinomial klasik |
| Proses fisik komputasional | mekanisme, fungsi, representasi | seluruh alam menghitung |
| Hiperkalkulator dapat digunakan | target tak komputabel dan usability | cukup dari asumsi persamaan |

Kita harus mencatat apa yang benar-benar diperiksa. Bila masalah, pengodean, model, atau perangkat pengukuran berubah, metrik lama dan baru tidak langsung sebanding.

### Jembatan menuju domain berikutnya

Dari model validator kita mengetahui mengapa bit perlu aturan format, batas domain, decoder, arti abstrak, dan pemeriksaan. Domain Representation of Information akan memperdalam radix, byte, representasi signed, floating point, serta pengodean teks. Detail itu belum dihitung selesai hanya karena kita merancang paritas.

Arsitektur komputer kemudian memperdalam implementasi gerbang, memori, unit kendali, instruksi, dan timing. Bahasa pemrograman, compiler, dan grafik memakai fondasi tersebut. Tujuan sintesis bukan melompat ke implementasi kompleks, melainkan membawa cara berpikir yang sama ke tiap tingkat.

## Kredit dan batas sumber

Bab ini merupakan sintesis atas unit PCO yang memakai sumber K1–K18, bukan klaim pembacaan semua referensi secara utuh.

- K1 Turing, *On Computable Numbers*, §§1–3,5–6,8–9 (pp.231–234,239–242,247–252); K2/K2a Chalmers, *On Implementing a Computation*, pp.391–402 dan §2 teks penulis; K3 Piccinini, *Computers*, pp.32–40,46–53: model, implementasi, representasi.
- K4 Shannon, *A Mathematical Theory of Communication*, actual §§1,6,12–13; K5 Computer History Museum, *Principle of the Difference Engines*: informasi/pengodean dan alat hitung; K6 Lehman–Leighton–Meyer, *Mathematics for Computer Science*, §§3.3–3.6,5.4,9.2–9.4: logika, invarian dan graf.
- K7 MIT 18.404J 2020 L1–7 dan L8–24 sesuai peta PCO: automata, komputabilitas, reduksi, biaya dan peluang; K8 Pitts & Kohn, *Computation Theory*, Ch2,6,9–10: model register dan lambda.
- K9–K12 Shannon 1938, Landauer 1961, Bennett 1973 dan von Neumann 1956 (bagian terpetakan): logika, reversibilitas, noise, energi; K13–K16 CMU Scheduling, Arora–Barak §6.5, IBM Quantum Learning, MIT6.845 L1/L4: work-span, NC dan kuantum.
- K17 Piccinini 2015, Ch7 pp.134–151, Ch14 pp.225–243, Ch15 pp.244–262, Ch16 pp.263–273, epilog pp.274–276, Appendix pp.277–286: fungsi, informasi, usability dan tesis; K18 Petzold *Code*, edisi pertama, hanya sampel Preface iv–v dan Ch3 pp.15–21: kode berkonteks.

Lihat [peta cakupan](COVERAGE.md) dan [register sumber](../../REFERENCES.md) untuk akses dan locator terperinci. Tidak ada klaim seluruh buku Sipser atau scan Petzold telah dibaca. Validator, tabel transisi, bukti invarian dan contoh di bab ini adalah rancangan orisinal.

## Latihan bertingkat

### Spesifikasi dan representasi

1. Tentukan hasil target untuk $s00c0e$.
2. Tentukan hasil target untuk $s01c0e$.
3. Tentukan hasil target untuk $s1110c1e$.
4. Tentukan hasil target untuk $s1110c0e$.
5. Apakah $sc0e$ sah? Mengapa?
6. Apakah $s0c0ee$ sah? Mengapa?
7. Berapa panjang minimum bingkai yang sah?
8. Nyatakan kode biner tiga-bit per simbol untuk $s1c1e$.
9. Decode urutan blok $000\ 001\ 010\ 011\ 010\ 100$ dan periksa hasil validator.
10. Blok 111 muncul sebagai simbol ketiga. Apakah decoder mempunyai simbol yang cocok?
11. Input biner panjang 14 bit memakai kode tiga bit. Apakah panjang tersebut cocok untuk kata simbol lengkap?
12. Dua pesan $11$ dan $00$ memiliki paritas sama. Apakah ini membuktikan keduanya sama?
13. Untuk pemeriksa kesamaan salinan semua kata data panjang tepat empat, berapa prefiks berbeda yang perlu dibedakan oleh argumen salinan?
14. Jika panjang data dibatasi paling banyak satu, sebutkan semua anggota $L_{\mathrm{copy}}$.
15. Mengapa perubahan representasi dari kartu ke kode biner tidak otomatis mengubah fungsi target?

### Rancangan, jejak, dan bukti

16. Apa keadaan awal?
17. Setelah membaca $s$ saja, apa keadaan dan keluaran jika masukan berhenti?
18. Setelah $s101$, apa keadaan?
19. Setelah $s101c$, apa keadaan?
20. Lanjutkan soal 19 dengan bit satu. Apa keadaan?
21. Lanjutkan soal 19 dengan bit nol. Apa keadaan?
22. Lanjutkan soal 21 dengan $e$ dan akhir masukan. Apa hasil?
23. Apa keadaan setelah $s11c0$?
24. Apa keluaran setelah $s11c0$ berakhir tanpa $e$?
25. Apa keadaan setelah $s0c0e1$?
26. Mengapa keadaan $Q_D$ tidak boleh kembali ke $Q_0$ ketika membaca $s$ pada spesifikasi satu bingkai?
27. Jelaskan invarian $Q_{CO}$ dengan bentuk prefiks.
28. Jelaskan alasan simbol 1 pada $Q_E$ menuju $Q_O$.
29. Mengapa keluaran tidak diberikan ketika pertama kali masuk $Q_{FE}$?
30. Berapa banyak pasangan keadaan-simbol tabel?
31. Berikan prefiks yang mencapai $Q_{PO}$.
32. Berikan kelanjutan yang membedakan $Q_E$ dari $Q_O$ pada keluaran akhir.
33. Dua transduser berhingga memiliki masing-masing 7 dan 9 keadaan, alfabet lima. Berapa batas jumlah pasangan yang dapat ditelusuri dan transisi produk?
34. Apakah keluaran sama pada 100 kata uji membuktikan ekuivalensi dua mesin Turing umum?
35. Dalam model biaya satu langkah per simbol, berapa transisi untuk kata $s101c0e$?
36. Berapa minimal bit kode berbeda bagi sebelas keadaan rancangan?
37. Berapa kode empat bit yang tidak dipakai bila hanya sebelas keadaan dikodekan?
38. Jika pengodean one-hot sebelas keadaan menyalakan dua penanda, apakah keadaan konkret tersebut mewakili tepat satu keadaan abstrak?

### Peluang dan audit

39. Untuk data dua bit dan satu pemeriksa, peluang flip independen $p=0$, berapa peluang bingkai rusak tetapi lolos?
40. Untuk tiga bit itu dengan $p=1$, semua bit flip. Apakah paritas pemeriksaan tetap cocok?
41. Untuk tiga bit dan $p=1/2$, berapa probabilitas bingkai yang semula sah tetap lolos?
42. Dalam soal 41, berapa peluang bingkai rusak tetapi lolos?
43. Jika seseorang melaporkan "validator selalu benar karena berhasil pada lima input", apa yang kurang secara formal?
44. Jika seseorang melaporkan "model tabel terbukti, jadi prototype saya pasti hemat energi", apa kesalahannya?
45. Jika perangkat memiliki hasil salah pada input tertentu meski tabel abstrak benar, sebutkan dua penyebab yang berbeda yang perlu diselidiki.

## Evaluasi

Tiap soal empat poin, target 32/40. Gunakan bukti dan asumsi, bukan hanya angka.

E1. Definisikan fungsi target untuk validator dan hitung hasil untuk $s10110c1e$, $s10110c0e$, $s10110c1ee$, serta $sc1e$. Jelaskan pembeda kesalahan format dan paritas.

E2. Encode masukan $s01c1e$ dengan kode tabel, lalu berikan keadaan transduser untuk setiap simbol setelah decoding. Jika bit terakhir hilang, bagaimana pipeline decoder-validator harus merespons menurut spesifikasi?

E3. Buktikan invarian saat data nonkosong dibaca, meliputi basis setelah simbol data pertama dan penambahan nol/satu. Jelaskan perannya ketika pemisah $c$ muncul.

E4. Buktikan keadaan error menyerap melalui sifat prefiks bingkai sah. Mengapa desain ini bukan decoder yang sanggup memulihkan sinkronisasi untuk beberapa bingkai berturut-turut?

E5. Jelaskan metode pemeriksaan kesamaan kata data tak terbatas dengan salinan setelah pemisah tidak dapat diwujudkan DFA berhingga. Buktikan menggunakan $2^m$ prefiks dan kelanjutan pembeda.

E6. Transduser A punya 13 keadaan, B 17, alfabet lima. Rancang audit ekuivalensi produk; hitung batas pasangan/transisi dan jelaskan bila terdapat pasangan dengan keluaran berbeda.

E7. Sistem memakai pengodean one-hot. Satu penanda keadaan sah sebelum transisi, tetapi sesudah gangguan dua penanda aktif. Pisahkan klaim formal yang masih benar, kondisi fisik yang dilanggar, dan tindakan audit yang relevan.

E8. Untuk tiga bit data ditambah satu pemeriksa, peluang flip independen 0,2, hitung probabilitas lolos setelah gangguan, peluang tidak ada flip, dan peluang rusak tetapi lolos. Jelaskan batas model.

E9. Seorang rekan berkata "karena validator bisa berjalan pada komputer kuantum, ia harus lebih cepat daripada mesin berhingga klasik; jika diuji 1.000 kata, hasilnya membuktikan model fisik dan tesis CT." Audit klaim dengan memisahkan fungsi, biaya, uji berhingga dan hipotesis.

E10. Rancang checklist bukti untuk implementasi validator pada medium fisik yang dipilih dengan bebas. Sertakan target, representasi, aturan, tes negatif, penerimaan output akhir, sumber daya, gangguan dan batas apa yang akan dilaporkan sebagai belum diuji.

## Kunci latihan

### Spesifikasi dan representasi

1. OK0; dua bit nol memberi paritas nol.
2. ERR; data 01 punya satu angka satu.
3. OK1; tiga angka satu.
4. ERR; tiga angka satu tetapi pemeriksa nol.
5. Tidak; data kosong dilarang.
6. Tidak; penutup tambahan setelah bingkai sah melanggar format satu bingkai.
7. Lima simbol ($s$, minimal satu bit, $c$, satu pemeriksa, $e$).
8. $000\ 010\ 011\ 010\ 100$.
9. Kata $s01c1e$, data satu angka satu, jadi OK1.
10. Tidak; 111 termasuk tiga blok tidak sah.
11. Tidak, sisa $14\bmod3=2$, maka blok akhir tidak lengkap.
12. Tidak; paritas hanya meringkas jumlah satu modulo dua.
13. $2^4=16$ prefiks $sw$, masing-masing untuk kata panjang empat berbeda.
14. $s0c0e$ dan $s1c1e$ (pada bahasa salinan dengan data panjang satu).
15. Kode berbeda dapat dibaca kembali ke simbol asal. Selama decoding dan transisi melestarikan target, fungsi abstrak sama.

### Rancangan, jejak, dan bukti

16. $Q_0$.
17. $Q_N$, keluaran ERR jika langsung selesai.
18. $Q_E$.
19. $Q_{CE}$.
20. $Q_D$ karena pemeriksa tak cocok.
21. $Q_{PE}$.
22. OK0 setelah keadaan $Q_{FE}$.
23. $Q_{PE}$; data 11 berparitas nol dan pemeriksa nol.
24. ERR; masih menunggu penutup.
25. $Q_D$; simbol setelah bingkai lengkap tidak sah.
26. Prefiks yang bukan prefiks bingkai sah tidak dapat dipulihkan hanya dengan menambahkan simbol. Target satu bingkai tidak memiliki aturan reset/cari-awal-baru.
27. $u=swc$ dengan data $w$ nonkosong dan paritas satu.
28. Menambahkan satu mengubah $(0+1)\bmod2$ menjadi satu.
29. Penutup $e$ bukan EOF; simbol tambahan dapat merusak format. Keluaran final harus menunggu akhir input.
30. $11\cdot5=55$.
31. $s1c1$.
32. $c0e$: dari $Q_E$ mencapai OK0, dari $Q_O$ pemeriksa nol ditolak.
33. Maksimum 63 pasangan dan $63\cdot5=315$ transisi produk.
34. Tidak. Kata lain mungkin membedakan kedua mesin, dan ekuivalensi umum mesin Turing tidak dapat diputus.
35. Tujuh transisi; ada tujuh simbol.
36. Empat, karena $2^3<11\le2^4$.
37. Lima.
38. Tidak, one-hot mengharuskan tepat satu aktif; itu pelanggaran invarian representasi.

### Peluang dan audit

39. Nol, sebab tidak ada flip.
40. Tidak. Jumlah tiga flip ganjil sehingga paritas pemeriksaan tidak cocok.
41. $[1+(1-1)^3]/2=1/2$.
42. $1/2-(1/2)^3=3/8$.
43. Bukti terhadap semua kata berhingga, misalnya invarian prefiks. Uji contoh tidak cukup menggeneralisasi.
44. Kebenaran tabel bukan pengukuran energi atau bukti mekanisme fisik. Energi bergantung realisasi, kondisi dan biaya operasi.
45. Misalnya salah pemetaan kode masukan, atau transisi fisik tidak sesuai tabel karena timing/noise. Selidiki juga pembacaan EOF, output decoder dan data uji.

## Kunci evaluasi

E1. Target $f(sw c b e)=\operatorname{OK}_b$ tepat bila $w$ nonkosong, format tepat dan $b=p(w)$; selain itu ERR. Data 10110 mempunyai tiga angka satu. $s10110c1e$ menghasilkan OK1, $s10110c0e$ ERR karena pemeriksa salah. $s10110c1ee$ ERR karena penutup ganda, $sc1e$ ERR karena data kosong. Format mengatur susunan simbol, paritas mengatur hubungan nilai pemeriksa dengan data.

E2. Blok $000\ 001\ 010\ 011\ 010\ 100$ memberi $s01c1e$. Jejak keadaan $Q_0,Q_N,Q_E,Q_O,Q_{CO},Q_{PO},Q_{FO}$, hasil OK1. Jika bit terakhir hilang, panjang bukan kelipatan tiga dan blok terakhir tidak lengkap. Decoder harus menghasilkan kegagalan global, sehingga validator tidak memberi OK meskipun telah menerima beberapa simbol benar.

E3. Setelah data pertama, dari $Q_N$ angka nol menuju $Q_E$ dan angka satu menuju $Q_O$, sesuai jumlah satu modulo dua. Jika klaim benar pada data $w$, penambahan bit $a$ memberi $p(wa)=(p(w)+a)\bmod2$. Nol mempertahankan keadaan, satu menukarnya. Induksi membuktikan keadaan E/O selalu mewakili paritas data yang dibaca. Pemisah $c$ mengalihkan mesin ke keadaan menunggu pemeriksa sesuai paritas yang dipertahankan; hanya bit itu boleh lolos.

E4. Gabungan prefiks bukan-error merupakan himpunan semua prefiks dari beberapa bingkai sah. Andaikan $u$ di luar himpunan, tetapi $ua$ masuk; maka $u$ prefiks dari bingkai yang sama, kontradiksi. Jadi setelah salah, menambah simbol tidak dapat memperbaikinya dalam target satu bingkai. Decoder dengan sinkronisasi ulang membutuhkan aturan lain, misalnya mencari awal bingkai baru dan melaporkan kegagalan bingkai lama; itu bukan fungsi target saat ini.

E5. Andaikan DFA memiliki $N$ keadaan. Pilih $m\ge1$ dengan $2^m>N$. Ada $2^m$ prefiks $sw$ untuk semua kata biner panjang $m$. Prinsip kotak-merpati memberi dua kata berbeda $u,v$ yang membawa mesin ke keadaan sama. Kelanjutan $cue$ membuat $sucue$ diterima dan $svcue$ ditolak menurut bahasa salinan. Karena keadaan dan kelanjutan sama, DFA harus membuat keputusan sama, kontradiksi. Jadi bahasa tak reguler.

E6. Graf produk memiliki paling banyak $13\cdot17=221$ pasangan, dan lima transisi per pasangan: paling banyak 1105 pemeriksaan. Mulai dari pasangan keadaan awal, telusuri semua yang terjangkau melalui simbol yang sama. Jika keluaran akhir berbeda, catat kata yang membawa ke pasangan itu sebagai kontra-contoh. Jika semuanya sama, untuk setiap kata pasangan hasilnya terjangkau dan mempunyai keluaran sama, sehingga mesin ekuivalen.

E7. Teorema tabel tetap benar untuk keadaan abstrak sah. Dua penanda aktif melanggar syarat pengodean one-hot, sehingga mekanisme konkret tidak lagi mewakili tepat satu keadaan dan bukti tabel tidak langsung berlaku. Audit: periksa sumber gangguan, waktu penghapusan/pengaktifan penanda, deteksi keadaan ganda, perilaku error/reset, dan pembacaan keluaran. Jangan menandai keberhasilan sebelum pemulihan diuji.

E8. Empat bit berarti $N=4$. Dengan $p=0{,}2$, peluang genap $(1+0{,}6^4)/2=0{,}5648$. Peluang tidak ada flip $0{,}8^4=0{,}4096$. Rusak tetapi lolos $0{,}1552$; juga sama dengan $\binom42(0{,}2)^2(0{,}8)^2+(0{,}2)^4=0{,}1536+0{,}0016$. Asumsi format tidak rusak dan flip independen serta peluang sama. Kanal nyata dengan kerusakan blok, kehilangan simbol atau noise berkorelasi membutuhkan model lain.

E9. Kemampuan menjalankan fungsi pada komputer kuantum tidak berarti selalu lebih cepat; validator sudah dapat dijalankan dengan keadaan konstan dan $O(n)$ transisi dalam format simbol. Bandingkan biaya pengodean, himpunan gerbang, sumber daya dan model yang sama. Seribu kata uji dapat menunjukkan hasil untuk kata-kata itu, tetapi bukti formal meliputi seluruh domain. Bukti prototype membutuhkan pengukuran aktual, dan satu contoh mesin tidak membuktikan atau membantah tesis universal CT. Pisahkan fungsi target, model biaya, observasi, dan hipotesis fisik.

E10. Nyatakan target dan domain; tetapkan kode simbol serta decoder, termasuk kode salah dan EOF; buat pemetaan keadaan konkret ke abstrak; periksa seluruh 55 transisi dan output akhir atau gunakan pengujian ekuivalensi yang sesuai; uji positif minimum dan panjang lebih besar, data kosong, checksum salah, penutup hilang, data tambahan; uji reset/settability dan repeatability; nyatakan model waktu, banyak simbol memori dan kondisi pengukuran; tentukan gangguan yang boleh/tidak boleh ditangani, periksa kode keadaan tidak sah serta pemulihan; laporkan bukti yang sudah ada dan tandai timing fisik, energi, noise atau kriteria lain yang belum diuji. Jangan mengganti daftar uji yang direncanakan menjadi hasil pengukuran.

