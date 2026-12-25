# Bab 2.2 — Kode berkonteks: ketika arti bergantung pada keadaan pembaca

Pada Bab 2.1 kita membentuk kode dengan fungsi yang memetakan pesan ke simbol. Untuk kode sederhana, sebuah simbol dapat mempunyai satu arti yang tetap.

Namun, ada situasi ketika representasi yang sama berarti sesuatu yang berbeda setelah kita membaca simbol sebelumnya.

Bayangkan alat pencatat dengan empat tombol. Salah satu tombol mengubah mode dari huruf menjadi angka. Tiga tombol lain memasukkan isi catatan.

Jika mode saat ini adalah huruf, tekanan tombol pertama memasukkan A. Jika mode adalah angka, tekanan tombol yang sama memasukkan 1. Mengapa seorang pembaca dapat tetap memahami catatan itu tanpa menebak-nebak?

Kuncinya ialah menyimpan keadaan pembacaan.

## PCO02.07 — Kode berkonteks, shift dan escape

### 1. Kode dan kapasitas suatu tempat

Istilah *biner* berasal dari bahasa Latin *binarius*, yang berarti berhubungan dengan dua. Kita tidak perlu memakai listrik untuk membuat kode biner.

Misalnya, sebuah keping kertas memiliki enam tempat yang masing-masing dapat diratakan atau ditimbulkan. Tuliskan $0$ untuk tempat rata dan $1$ untuk tempat timbul.

Kita dapat merepresentasikan suatu pola melalui enam unsur:

```math
b=(b_1,b_2,b_3,b_4,b_5,b_6),
\qquad b_i\in\{0,1\}.
```

Setiap pilihan pada satu tempat independen dari pilihan di tempat lain. Ada dua pilihan pada enam tempat, sehingga prinsip perkalian memberi:

```math
2\cdot2\cdot2\cdot2\cdot2\cdot2=2^6=64.
```

Kapasitas tersebut adalah jumlah pola yang berbeda, bukan jumlah seluruh pesan yang bisa dikirim.

Bila dua pola berurutan dibolehkan, jumlah urutannya adalah:

```math
64^2=4096.
```

Jika tiga pola diperbolehkan, jumlah urutannya naik menjadi $64^3$.

**Batas pengetahuan.** Jumlah pola ini merupakan hasil matematis yang tepat di bawah asumsi setiap pilihan dapat dibedakan. Dalam praktik, dua tonjolan terlalu dekat mungkin sulit dibedakan oleh pembaca. Kemampuan mengenali pola adalah masalah fisik dan pengukuran yang terpisah.

### 2. Mengapa kode Braille menjadi contoh penting?

Salah satu ilustrasi historis terdapat dalam Charles Petzold, *Code*, edisi pertama (2000), Bab 3, hlm. 15–21.

Braille menggunakan susunan titik terangkat dalam sel, bukan sekadar mencetak huruf biasa menjadi timbul. Petzold menjelaskan bahwa perubahan medium dapat menuntut perubahan sistem representasi. Enam tempat biner menghasilkan paling banyak 64 pola sel.

Sel Braille memiliki dua kolom dan tiga baris. Posisi titik lazim dinomori sebagai berikut:

| Baris | Kiri | Kanan |
|---|---:|---:|
| Atas | 1 | 4 |
| Tengah | 2 | 5 |
| Bawah | 3 | 6 |

Dalam sistem Braille, tanda tertentu dapat mengubah cara tanda berikutnya ditafsirkan. Sebuah tanda angka dapat memulai pembacaan sebagai bilangan. Tanda kapital dapat mengubah pembacaan huruf tertentu.

Ini memberi pelajaran umum: sistem representasi tidak harus mengalokasikan satu pola tersendiri kepada setiap makna.

Tetapi jangan menganggap semua variasi Braille menggunakan aturan yang sama. Kode berbeda antarbahasa, versi standar dan konteks penggunaan; Braille singkat memiliki konvensi kontraksi serta aturan kontekstual yang lebih rumit.

Bab ini bukan panduan membaca Braille atau spesifikasi aksesibilitas. Kita hanya mengambil prinsip abstrak, lalu membuat kode latihan yang benar-benar berbeda dari Braille.

### 3. Membuat kode latihan dengan dua mode

Kita gunakan alfabet masukan enam tombol:

```math
\Sigma=\{a,b,c,N,L,E\}.
```

Anggap ada dua mode yang bertahan: huruf ($H$) dan angka ($D$). Huruf N memilih mode angka. Huruf L memilih mode huruf.

Tombol E merupakan tanda khusus yang berlaku pada satu tombol berikutnya; akan kita definisikan setelah memahami dua mode dasar.

Awalnya, keadaan pembaca adalah $H$.

| Keadaan | Masukan | Keadaan berikutnya | Keluaran |
|---|---|---|---|
| H | a | H | A |
| H | b | H | B |
| H | c | H | C |
| D | a | D | 1 |
| D | b | D | 2 |
| D | c | D | 3 |
| H atau D | N | D | kosong |
| H atau D | L | H | kosong |

Kolom keluaran kosong bukan berarti aturan tidak dijalankan. Pembaca tetap memperbarui keadaan; ia hanya tidak menambahkan karakter ke catatan.

Mari baca pesan berikut dari kiri ke kanan:

```math
aNbcaLb.
```

| Langkah | Masukan | Sebelum | Sesudah | Keluaran baru | Catatan |
|---|---|---|---|---|---|
| 1 | a | H | H | A | A |
| 2 | N | H | D | kosong | A |
| 3 | b | D | D | 2 | A2 |
| 4 | c | D | D | 3 | A23 |
| 5 | a | D | D | 1 | A231 |
| 6 | L | D | H | kosong | A231 |
| 7 | b | H | H | B | A231B |

Tidak ada langkah yang meminta pembaca menebak arti tombol a. Arti itu ditentukan oleh mode.

Perubahan yang bertahan ini disebut *shift*: perpindahan sistem penafsiran. Istilah Inggris *shift* berarti menggeser atau mengganti posisi. Dalam bab ini yang bergeser adalah keadaan pembaca, bukan letak tombol secara fisik.

### 4. Escape: perubahan hanya untuk satu simbol

Kita perlu membedakan perubahan mode yang menetap dari perubahan yang hanya berlaku sekali.

Definisikan E sebagai instruksi: keluarkan tanda khusus pada tombol isi berikutnya, lalu kembali ke mode sebelumnya.

Jika tombol berikutnya a, keluarkan tanda @. Jika b, keluarkan #. Jika c, keluarkan %. Dalam mode E, tombol N, L dan E tidak sah.

Kita harus mengingat dua fakta sekaligus: pembaca sedang menunggu satu simbol khusus, dan mode apakah yang akan dipulihkan sesudahnya.

Maka kita tambah dua keadaan, $H_E$ dan $D_E$.

| Sebelum | Input | Sesudah | Keluaran |
|---|---|---|---|
| H | E | H_E | kosong |
| D | E | D_E | kosong |
| H_E | a | H | @ |
| H_E | b | H | # |
| H_E | c | H | % |
| D_E | a | D | @ |
| D_E | b | D | # |
| D_E | c | D | % |

Sekarang bacalah N a E b c L a tanpa spasi sebagai pemisah.

- N mengubah mode dari H menjadi D.
- a mengeluarkan 1.
- E memasuki keadaan D_E tanpa keluaran.
- b mengeluarkan #, lalu kembali ke D.
- c mengeluarkan 3.
- L kembali ke H.
- a mengeluarkan A.

Hasilnya adalah 1#3A.

Nama *escape* menggambarkan penyimpangan sementara dari penafsiran biasa. Nama ini tidak menjamin setiap sistem memiliki aturan persis seperti tabel kita; ada sistem yang mengutip beberapa simbol, ada yang memakai urutan khusus yang lebih panjang.

Model latihan di sini secara sengaja hanya mengutip satu simbol.

### 5. Definisi formal pembaca

Sebuah pembaca deterministik kita tentukan melalui:

```math
M=(Q,\Sigma,\Gamma,q_0,\delta,\lambda).
```

Di sini $Q$ adalah himpunan keadaan, $\Sigma$ alfabet masukan, $\Gamma$ alfabet keluaran, dan $q_0$ keadaan awal.

Fungsi $\delta$ menentukan keadaan selanjutnya. Fungsi $\lambda$ menentukan keluaran baru. Keduanya menerima keadaan dan simbol masukan yang sama.

```math
\delta:Q\times\Sigma\longrightarrow Q,
\qquad
\lambda:Q\times\Sigma\longrightarrow\Gamma^*.
```

Notasi $\Gamma^*$ berarti himpunan semua kata berhingga yang tersusun dari alfabet keluaran, termasuk kata kosong $\varepsilon$.

Agar fungsi total, tambahkan keadaan gagal $F$. Transisi dari $H_E$ atau $D_E$ dengan N, L atau E menuju F. Semua input dari F tetap di F. Keluaran baru untuk transisi gagal adalah kata kosong, tetapi seluruh hasil akhir dinyatakan tidak sah.

Hanya akhir dalam H atau D diterima. Jika input berhenti pada E yang belum memperoleh simbol berikutnya, pembacaan belum lengkap. Akhir dalam $H_E$, $D_E$ dan F ditolak.

Penting: kita tidak menghapus keluaran yang sudah muncul secara fisik sebelum kegagalan. Spesifikasi hasil akhir membedakan catatan sementara dari catatan yang telah diterima.

Untuk kata input $w=x_1x_2\ldots x_n$, tentukan:

```math
q_i=\delta(q_{i-1},x_i),
\qquad
y_i=\lambda(q_{i-1},x_i).
```

Keluaran gabungan, jika keadaan akhir diterima, adalah:

```math
Y(w)=y_1y_2\cdots y_n.
```

Bukti keunikan berjalan dengan induksi.

1. Saat belum ada input, keadaan $q_0$ sudah ditentukan dan keluaran kosong.
2. Andaikan keadaan dan catatan setelah $i$ simbol unik. Untuk simbol $x_{i+1}$, fungsi $\delta$ memberikan tepat satu keadaan berikutnya, dan $\lambda$ memberikan tepat satu kata tambahan.
3. Karena kedua nilai unik, catatan gabungan setelah $i+1$ simbol juga unik.

Dengan demikian setiap masukan yang diterima mempunyai satu pembacaan. Konsep ini menjadi jembatan menuju transduser hingga dan mesin keadaan di Bab 4.

### 6. Dekoder tunggal tidak menjamin kode balik tunggal

Misalnya, kata La dan a sama-sama diterima dari H dan menghasilkan A. Kata NN a dan N a juga sama-sama menghasilkan 1.

Dengan kata lain, fungsi pembaca dapat bersifat deterministik tetapi tidak injektif. Kita tidak selalu dapat mengetahui urutan tombol asli dari catatan akhirnya.

Untuk membuat penulis kode yang kanonis, pilih kebijakan berikut:

- Ubah mode hanya ketika karakter berikutnya mengharuskannya.
- Untuk tanda khusus, keluarkan E lalu tombol yang sesuai; jangan ubah mode sebelumnya.
- Jangan masukkan perubahan mode tambahan setelah karakter terakhir.

Jika pesan adalah A1#2B, penulis menghasilkan:

```math
aNaEbbLb.
```

Periksa hasil: a memberi A, N mengubah mode, a memberi 1, Eb memberi # dan kembali ke D, b memberi 2, L kembali ke H, b memberi B.

Dalam contoh ini, penulis deterministik dan pembaca memulihkan pesan. Kita tidak mengklaim penulis menghasilkan satu-satunya kata masukan yang diterima.

Dua fungsi tersebut memenuhi:

```math
D(E(m))=m
```

untuk pesan yang terdiri dari karakter keluaran yang telah didefinisikan.

Bukti dapat dilakukan per karakter: aturan penulis membawa pembaca ke mode yang sesuai sebelum mengeluarkan karakter berikutnya, kemudian menyisakan mode yang diketahui bagi langkah selanjutnya. Induksi pada banyaknya karakter memberi kesamaan seluruh pesan.

Kebijakan ini juga minimal dalam jumlah perpindahan mode untuk rangkaian karakter huruf/angka: setiap pergantian kelompok jenis memerlukan satu shift, dan kebijakan tidak melakukan shift yang tidak perlu. Klaim ini hanya berlaku pada tata aturan yang kita definisikan. Sistem nyata dapat menggunakan tabel, pemampatan atau kode khusus yang mengubah biaya optimal.

### 7. Apa yang terjadi ketika sebuah tanda hilang?

Pertimbangkan masukan NabcLcb.

Pembaca menghasilkan 123CB.

Jika tombol N hilang dari awal, masukan menjadi abcLcb. Keluaran adalah ABCCB.

Satu kehilangan simbol kendali mengubah beberapa karakter berikutnya hingga L memulihkan mode. Kerusakan bukan selalu terbatas pada satu posisi.

Bandingkan dengan masukan NEaab. Pembaca menghasilkan @12. Bila E hilang, hasilnya menjadi 112. Pergeseran E hanya berlaku satu simbol berikutnya, sedangkan N tetap mempertahankan mode D.

Tidak semua kesalahan bisa dideteksi oleh pembaca. Kedua hasil yang rusak masih memenuhi aturan formal. Untuk mendeteksi perubahan yang tidak mengakibatkan keadaan gagal, dibutuhkan informasi tambahan seperti pemeriksaan panjang, redundansi atau kode pemeriksa galat.

**Kesimpulan epistemologis.** Aturan dekoder menentukan makna pada model yang diketahui. Aturan tidak membuktikan bahwa pesan yang diterima sama dengan pesan yang dikirim. Itu memerlukan asumsi tentang kanal dan mekanisme pemeriksaan.

## Latihan berjenjang

Kerjakan dengan tabel di atas. Huruf kapital N, L, E merupakan masukan kendali; huruf kecil a, b, c adalah tombol isi. Semua contoh dibuat untuk bab ini.

### Tingkat 1 — Pola dan kapasitas

1. Berapa pola dari empat tempat biner?
2. Berapa pola dari delapan tempat biner?
3. Ada lima tempat dengan tiga pilihan independen per tempat. Berapa pola?
4. Maksimum berapa pola yang dapat dibentuk dari dua sel enam tempat biner?
5. Berapa tempat biner minimal untuk membedakan 70 simbol dalam kode panjang tetap?

### Tingkat 2 — Jejak pembaca

6. Baca abc.
7. Baca Ncab.
8. Baca bNbcLa.
9. Baca NaEaLc.
10. Baca EbNcc.
11. Baca NaEcbb.
12. Apakah NaaE diterima? Jelaskan.
13. Apakah aENb diterima?
14. Apakah aLNL diterima? Jika ya, apa hasil akhirnya?
15. Baca NLEaNbc.

### Tingkat 3 — Kode balik, invariansi dan gangguan

16. Temukan dua masukan berbeda yang menghasilkan C1.
17. Dengan kebijakan kanonis, tulis input untuk B31%2C.
18. Dengan kebijakan kanonis, tulis input untuk 3@C#1.
19. Berapa banyak shift minimal dalam pesan A23BC1, bila mode awal H?
20. Bandingkan keluaran NabcLca dengan keluaran jika N pertama hilang.
21. Bandingkan keluaran NEbab dengan keluaran jika E hilang.
22. Berikan dua input dengan keluaran awal sama ketika sebuah input berakhir sah dan yang lain berakhir menggantung.
23. Mengapa $H_E$ dan $D_E$ tidak boleh digabung menjadi satu keadaan E dalam model yang harus memulihkan mode?
24. Jika dua kata berbeda dibaca sebagai pesan sama, apakah ini membuktikan dekoder nondeterministik?
25. Buat contoh kode sepanjang dua simbol yang bisa digunakan dengan alfabet empat simbol dan kapasitasnya. Apakah dapat langsung mengodekan 17 pesan berbeda?

## Evaluasi penguasaan

E1. Buktikan kapasitas tepat $k^n$ untuk $n$ tempat dengan $k$ pilihan independen. Berikan keadaan saat angka itu hanya batas atas fisik.

E2. Baca aNEccLa dan tulis keadaan sebelum serta sesudah setiap langkah. Apa hasil akhirnya?

E3. Tulis input kanonis C12#3B@2. Uji dekoder terhadap inputmu.

E4. Andaikan pembaca hanya memiliki keadaan H, D dan E. Setelah E a, keluaran @ diperlukan dan pembaca kembali ke mode sebelumnya. Bukti bahwa satu keadaan E tidak cukup untuk menjalankan aturan deterministik dengan pemulihan.

E5. Tunjukkan bahwa hasil yang diterima bisa salah walaupun tidak pernah memasuki F. Gunakan satu kehilangan shift dan satu kehilangan escape dari input buatanmu.

E6. Buktikan bahwa kebijakan kanonis selalu menghasilkan sebuah kata yang diterima untuk setiap pesan atas alfabet keluaran $\{A,B,C,1,2,3,@,\#,\%\}$, dan dekoder menghasilkan pesan semula.

## Pembahasan latihan

1. $2^4=16$.
2. $2^8=256$.
3. $3^5=243$.
4. $2^{12}=4096$ karena dua sel memuat dua belas pilihan biner.
5. $2^6=64<70$ tetapi $2^7=128\ge70$. Minimum tujuh.
6. H tetap H; ABC.
7. N memasuki D; c,a,b memberi 3,1,2. Hasil 312.
8. b memberi B, N ke D, b,c memberi 2,3, L ke H, a memberi A. Hasil B23A.
9. N ke D, a memberi 1, Ea memberi @ lalu kembali D, L ke H, c memberi C. Hasil 1@C.
10. Eb memberi # dan kembali H, N ke D, cc memberi 33. Hasil #33.
11. N ke D, a memberi 1, Ec memberi %, bb memberi 22. Hasil 1%22.
12. Tidak. Setelah Naa, catatan sementara 11. E memasuki $D_E$; akhir menggantung.
13. Tidak. a memberi A kemudian E memasuki $H_E$, tetapi N dilarang sebagai isi escape sehingga masuk F.
14. Ya. a memberi A. L, N, L hanya mengubah mode; akhir H. Hasil A.
15. N ke D, L ke H, Ea memberi @ kembali H, N ke D, bc memberi 23. Hasil @23.
16. cNa dan LcNNa keduanya memberi C1. Perbedaan token kendali tidak menghasilkan karakter.
17. bNcaEcbLc. b→B, Nca→31, Ec→%, b→2, Lc→C.
18. NcEaLcEbNa. Nc→3, Ea→@, Lc→C, Eb→#, Na→1.
19. Tiga: H→D untuk 23, D→H untuk BC, H→D untuk 1. A awal cocok dengan H.
20. Input utuh menghasilkan 123CA. Tanpa N, abcLca memberi ABCCA; L memulihkan mode H.
21. Utuh: N, Eb→#, a→1, b→2, hasil #12. Tanpa E: Nbab→212. Berbeda tetapi keduanya sah.
22. a menghasilkan A dan sah; aE menghasilkan catatan sementara A tetapi pembacaan ditolak karena E menggantung.
23. Dari keadaan H dan D, E harus mengingat mode. Setelah Ea keluaran sama @, tetapi jika sesudahnya a, hasil lanjutan harus A dari H dan 1 dari D. Keadaan tunggal E tidak menyimpan informasi itu.
24. Tidak. Determinisme berarti satu hasil per input; injektivitas berarti input berbeda tidak memiliki hasil sama. Ini sifat berbeda.
25. Ambil alfabet $\{u,v,w,z\}$. Kata panjang dua memberi $4^2=16$ pola. Tidak cukup untuk 17 pesan jika kode panjang tetap dan harus injektif.

## Pembahasan evaluasi

E1. Untuk tempat pertama ada $k$ pilihan. Setiap pilihan memiliki $k$ kelanjutan pada tempat kedua, sehingga $k^2$ pasangan. Setelah $j$ tempat, andaikan ada $k^j$ urutan. Masing-masing memiliki $k$ pilihan untuk tempat terakhir sehingga $k^{j+1}$. Induksi memberi $k^n$, termasuk $n=0$ dengan satu urutan kosong. Jika pembaca tidak dapat membedakan beberapa pola atau kombinasi tertentu secara fisik tidak tersedia, kapasitas pola yang dapat dibaca mungkin lebih kecil.

E2. Jejak: H,a→H/A; H,N→D/kosong; D,E→$D_E$/kosong; $D_E$,c→D/%; D,c→D/3; D,L→H/kosong; H,a→H/A. Hasil A%3A, akhir H sah.

E3. Input kanonis cNabEbcLbEaNb. Pembacaan: c→C, N ab→12, Eb→#, c→3, Lb→B, Ea→@, Nb→2. Hasil C12#3B@2. Semua escape lengkap; akhir D.

E4. Andaikan cuma ada E. Dari H dan dari D, pembacaan E menghasilkan keadaan yang sama E. Untuk simbol a, determinisme mengharuskan $\delta(E,a)$ memberi satu keadaan saja. Akan tetapi, aturan mensyaratkan H untuk riwayat H,E,a dan D untuk riwayat D,E,a. Kontradiksi. Perbedaan dapat diamati dengan tombol a tambahan, yang harus menghasilkan A atau 1. Jadi harus ada setidaknya informasi tambahan untuk mode asal, baik sebagai bagian keadaan maupun penyimpanan lain.

E5. Contoh shift: NbaLcc memberi 21CC, tetapi jika N hilang, baLcc memberi BACC. Contoh escape: NEac memberi @3, tetapi jika E hilang, Nac memberi 13. Keduanya berakhir pada keadaan sah dan tidak mengunjungi F, namun makna berbeda. Kelas aturan yang diterima bukan bukti integritas informasi.

E6. Buktikan dengan induksi terhadap panjang pesan. Kata kosong dikodekan kosong dan pembaca berada di H, keadaan sah. Andaikan prefiks $m$ dikodekan dengan benar dan pembaca berada pada mode H atau D yang diketahui. Untuk karakter berikutnya, jika huruf maka penulis memastikan mode H lalu mengirim a, b atau c; jika angka memastikan mode D lalu mengirim a, b atau c. Dalam kedua kasus keluaran tepat, tidak ada escape menggantung. Jika tanda khusus, penulis mengirim E dan satu simbol isi yang tepat, pembaca mengeluarkan tanda serta kembali ke keadaan H atau D asal. Maka induksi mempertahankan keluaran yang sesuai dan keadaan akhir sah. Semua pesan berhingga diterima.

## Daftar periksa

- Saya membedakan banyaknya pola satu sel dari banyaknya urutan pesan.
- Saya dapat memodelkan kode berkonteks menggunakan keadaan yang tersimpan.
- Saya tidak menyamakan shift menetap dengan escape sementara.
- Saya memahami perbedaan determinisme, injektivitas dan integritas pesan.
- Saya dapat membuktikan keunikan pembacaan serta hubungan penulis-dekoder.

## Rujukan dan batas cakupan

- K18 Charles Petzold, *Code: The Hidden Language of Computer Hardware and Software*, Microsoft Press 2000, edisi pertama, Bab 3 hlm. 15–21, dibaca dari [sampel resmi penerbit](https://www.microsoftpressstore.com/content/images/9780735611313/samplepages/9780735611313.pdf). Gagasan enam tempat biner, pola kontekstual, shift dan escape menjadi titik berangkat. [Klarifikasi penulis](https://www.charlespetzold.com/code/) mengingatkan bahwa tanda akhir huruf diperlukan dalam Morse (p.6) dan pembahasan Braille historis tidak lengkap, khususnya kontraksi.
- Etimologi *binary* dari [Etymonline, binary](https://www.etymonline.com/word/binary); *shift* dan *escape* digunakan menurut arti umum tindakan mengubah atau menyimpang dari pembacaan normal.
- Tabel seluruh pembaca H/D/E/F, alfabet latihan, pemetaan karakter, prosedur penulis, argumen induksi dan soal adalah rancangan orisinal untuk pembelajaran. Bukan reproduksi tabel Braille. PDF scan unggahan tidak dapat dibaca lengkap; jangan menganggap bab di luar sampel telah diaudit.
