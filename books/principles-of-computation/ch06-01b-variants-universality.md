# Bab 6.1 B — Pencarian nondeterministik, enumerasi, dan mesin universal

**Cakupan:** PCO06.05–07. Prasyarat: mesin Turing deterministik, konfigurasi, rekursi sederhana, pengenal dan pemutus, simulasi model.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J Fall 2020, [Lecture 6: TM Variants, the Church-Turing Thesis](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/7405f6112c8ca7242e1edd9a021c1e63_MIT18_404f20_lec6.pdf), hlm. 4–10; [Lecture 7: Decision Problems for Automata and Grammars](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/78c0346bd81b6abcb2b1dde899adfc88_MIT18_404f20_lec7.pdf), hlm. 2,10. Alan M. Turing, [*On Computable Numbers, with an Application to the Entscheidungsproblem*](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf), §§5–6 hlm. 239–242 dan §9 hlm. 249–252; Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Appendix §2.3 hlm. 281–283 dan awal §2.4 hlm. 284 (PDF pengguna hlm. 292–295). Pengodean contoh dan bukti simulasi diuraikan mandiri; konstruksi kode Gödel aritmetis lengkap serta teori rekursif berada di unit lain.

## PCO06.05 — Mesin Turing nondeterministik dan pencarian bercabang

### Apa yang terjadi jika satu konfigurasi punya beberapa penerus?

Dalam DTM, fungsi transisi menentukan satu keputusan setelah membaca simbol pita. Sebuah mesin Turing nondeterministik (NTM) memperluas model menjadi himpunan pilihan.

```math
\delta_N:(Q\setminus\{q_{\mathrm{acc}},q_{\mathrm{rej}}\})\times\Gamma
\to\mathcal P(Q\times\Gamma\times\{L,R\}).
```

Seperti pada NFA, nondeterminisme berarti keberadaan cabang, bukan pemilihan acak atau probabilitas.

Setiap pilihan transisi memiliki operasi pita yang sama jenisnya dengan DTM. Yang berbeda: konfigurasi kerja dapat memiliki beberapa penerus. Kita asumsikan himpunan pilihan selalu berhingga. Jika tidak ada transisi yang tersedia, anggap cabang berhenti menolak, atau tambahkan aturan eksplisit ke keadaan rej; kedua konvensi memberi penerimaan sama.

### Pohon komputasi

Untuk input tertentu, buat pohon yang akarnya konfigurasi awal. Anak dari suatu simpul adalah semua konfigurasi yang dapat diperoleh dalam satu langkah menurut pilihan transisi.

Daun adalah konfigurasi terminal menerima, terminal menolak, atau konfigurasi buntu (menolak menurut konvensi kita). Pohon mungkin tidak berhingga kedalamannya.

**Penerimaan.** NTM menerima input jika ada satu jalur **berhingga** dari akar menuju konfigurasi penerima. Cabang lain dapat menolak atau berjalan tak hingga.

NTM adalah pengenal $L$ bila menerima tepat kata dalam $L$.

NTM disebut pemutus nondeterministik bila **setiap cabang** berhenti untuk setiap input, dan keputusan menerima bila ada cabang menerima. Jika tidak ada cabang yang menerima, seluruh cabang akhirnya menolak.

Kita tidak menyebut mesin pemutus hanya karena ada satu cabang yang berhenti; cabang lain mungkin berjalan tak hingga ketika masukan tidak berada dalam bahasa.

### Contoh pohon cabang

Misalkan kontrol awal memiliki dua pilihan. Cabang kiri bergerak pada blank ke kanan selamanya. Cabang kanan memeriksa satu simbol dan menerima pada langkah kedua.

```text
C0
├── C1-left
│   └── C2-left
│       └── C3-left
│           └── ...
└── C1-right
    └── C-accept
```

NTM menerima karena cabang kanan mencapai penerima dalam dua langkah. Cabang kiri yang tak hingga tidak menghalangi keberadaan lintasan menerima.

Jika kita mencoba menyimulasikan dengan depth-first search (DFS, pencarian mendalam), mengambil cabang kiri hingga selesai, pencarian dapat terperangkap di sana selamanya. Ia tidak pernah mencoba cabang kanan yang menerima.

Masalah ini tidak terjadi pada NFA dengan penyimpanan subset berhingga atau PDP dengan prosedur keputusan keanggotaan yang telah diketahui. Untuk NTM umum, ruang konfigurasi dapat tidak berhingga dan tidak ada batas kedalaman umum yang sudah diketahui.

### Breadth-first search sebagai simulasi deterministik

BFS (*breadth-first search*, pencarian melebar) memeriksa simpul menurut kedalaman naik.

Untuk NTM $N$ tetap dan input $w$, bangun DTM simulator:

1. Simpan kode konfigurasi awal dalam sebuah daftar (frontier).
2. Jika suatu anggota daftar penerima, terima.
3. Untuk setiap konfigurasi kerja pada daftar, hitung semua penerusnya, tambahkan ke daftar generasi berikut.
4. Buang cabang terminal penolak dan buntu.
5. Jika daftar berikut kosong, tolak; jika tidak, ulangi langkah 2.

Setiap konfigurasi memiliki jumlah penerus paling besar suatu bilangan berhingga $b$ yang bergantung pada tabel transisi. Pada kedalaman $n$, jumlah simpul paling banyak $b^n$ (untuk $b\ge1$). Jadi setiap generasi berhingga.

Konfigurasi sendiri dapat dikodekan sebagai keadaan, posisi kepala (atau penanda kepala) dan bagian pita berhingga yang telah dikunjungi. Simulator dapat membaca daftar kode, menghitung anak melalui tabel, dan menulis daftar baru. Setiap operasi per anak berhingga. Gunakan beberapa pita kerja jika nyaman, lalu terapkan kesetaraan banyak pita dengan satu pita.

**Invariant:** pada awal putaran kedalaman $n$, daftar mengandung tepat setiap lintasan NTM yang masih perlu diperiksa pada kedalaman $n$ (kecuali lintasan yang lebih dahulu terminal dan ditolak). Kita boleh menyimpan beberapa salinan konfigurasi yang sama karena berbeda lintasan; tidak wajib menggabungkannya.

Basis: satu konfigurasi awal. Langkah: menghasilkan seluruh penerus dari setiap konfigurasi kerja menghasilkan persis seluruh perpanjangan lintasan satu langkah. Tidak ada lintasan menerima yang hilang akibat membuang daun penolak karena daun terminal tidak memiliki penerus.

Jika NTM menerima dengan lintasan panjang $d$, simulator akan menyelesaikan setiap generasi di bawah $d$ dalam waktu berhingga dan memeriksa generasi $d$. Ia menemukan penerima.

Jika simulator menerima, pasti menemukan konfigurasi penerima yang berasal dari lintasan sah NTM. Jadi tidak menambahkan penerimaan palsu.

Maka setiap bahasa yang dikenali NTM dikenali DTM. Arah kebalikan mudah karena DTM adalah NTM dengan paling banyak satu pilihan pada setiap konfigurasi.

### Jika semua cabang berhenti, apakah BFS pasti selesai?

Ya untuk pohon bercabang berhingga; kita perlu bukti.

**Lemma pohon finitely branching (König).** Jika pohon berakar memiliki setiap simpul berhingga banyak anak dan memiliki tak hingga banyak simpul, maka ada jalur akar ke bawah yang tak hingga.

Bukti. Akar mempunyai tak hingga simpul keturunan. Karena hanya berhingga banyak anak, sedikitnya satu anak memiliki tak hingga keturunan; jika semuanya berhingga, union berhingga. Pilih anak yang memiliki tak hingga keturunan dan ulangi. Ini membangun jalur yang tidak berakhir.

Maka jika semua cabang NTM berhenti, pohon komputasinya tidak memiliki jalur tak hingga. Dengan kontraposisi lemma, jumlah simpulnya berhingga.

Simulator BFS akan menghabiskan pohon berhingga jika tidak menemukan penerima, sehingga akhirnya menolak. Jika menemukan penerima, ia berhenti lebih awal. Jadi setiap bahasa yang mempunyai pemutus nondeterministik juga mempunyai pemutus deterministik.

Perhatikan bahwa setiap cabang berhenti **untuk satu input tertentu** belum menyatakan batas seragam bagi semua input. Lemma memberi tinggi berhingga untuk pohon input tersebut, bukan rumus batas waktu global yang kita ketahui lebih dahulu.

### Biaya pencarian dan pengertian tebakan

NTM sering dideskripsikan dengan kalimat "tebak suatu pilihan". Ini hanya singkatan dari menyediakan cabang bagi setiap pilihan yang diizinkan.

Jika NTM menebak kata panjang $n$ dari alfabet biner, ia dapat menggunakan dua pilihan per posisi, sehingga memiliki $2^n$ cabang kata berbeda. Simulator deterministik yang menjelajahi semua kemungkinan mungkin memerlukan pekerjaan eksponensial terhadap $n$.

Tetapi jangan menyimpulkan setiap NTM membutuhkan simulasi terbaik yang eksponensial. Konstruksi BFS memberikan cara simulasi umum, bukan bukti batas bawah efisiensi optimal. Perbedaan daya komputasi dari perbedaan kompleksitas akan dibahas lebih jauh.

### Contoh: ada pembagi nontrivial

Sebagai ilustrasi tanpa klaim efisiensi, masukan natural $n\ge2$ dalam representasi biner. NTM ingin memutuskan apakah ada $d$ dengan $2\le d<n$ dan $d\mid n$.

Cabang menebak kode biner $d$ dengan panjang paling banyak panjang representasi $n$. Setelah jumlah bit terbatas selesai ditebak, periksa rentang dan jalankan pembagian integer biasa melalui prosedur berhingga. Jika pembagi tepat, terima; selain itu tolak cabang.

Semua cabang berhenti karena jumlah bit tebakan dibatasi dan pemeriksaan pembagian berhingga. Jika $n$ komposit, ada satu cabang memilih pembagi sah; jika prima, tidak ada cabang menerima. Maka NTM pemutus.

DTM juga bisa memeriksa $d=2,3,\ldots,n-1$ secara berurutan. Kedua model dapat memutuskan bahasa yang sama. Contoh tidak menyatakan bahwa metode ini algoritma primalitas terbaik.

## PCO06.06 — Enumerator, dovetail dan saksi yang dapat diputuskan

### Mesin yang mendaftarkan kata

Sebuah enumerator adalah TM dengan mekanisme mengeluarkan daftar kata (misalnya pita cetak tambahan dengan penanda akhir kata). Ia mulai tanpa menerima satu input tertentu, menjalankan prosedur, dan dari waktu ke waktu mengeluarkan kata berhingga.

Bahasa yang dienumerasi adalah himpunan semua kata yang pernah dikeluarkan. Ordinal keluaran, keberulangan, dan jumlah kata yang tampil tidak menentukan keanggotaan selain bahwa setiap anggota harus pernah muncul pada waktu berhingga.

Enumerator boleh:

- mencetak anggota dalam urutan apa pun;
- mencetak kata yang sama berkali-kali;
- menghasilkan hanya berhingga banyak kata, berhenti atau tetap berjalan tanpa keluaran lebih lanjut;
- tidak mencetak apa pun (bahasa kosong).

Istilah enumerasi dari Latin *enumerare*, menghitung atau mendaftar satu per satu. Dalam konteks computability, yang penting adalah daftar dapat dijalankan secara efektif, bukan hanya keberadaan korespondensi matematika.

### Enumerator menjadi pengenal

Jika enumerator $E$ mencetak tepat kata dalam bahasa $L$, bangun pengenal $M$:

Pada input $w$, simulasikan $E$ dari awal. Setiap kali $E$ selesai mencetak satu kata, bandingkan dengan $w$. Jika sama, terima. Jika tidak, teruskan simulasi.

Jika $E$ berhenti tanpa mencetak $w$, tolak. Jika $E$ berjalan terus dan $w$ tidak pernah muncul, $M$ terus berjalan tanpa menerima.

Apabila $w\in L$, menurut definisi enumerasi, $E$ mencetak $w$ suatu saat; pengenal menerima dalam waktu berhingga. Jika $w\notin L$, enumerator tidak pernah mencetak $w$, sehingga mesin tidak menerima.

Maka setiap bahasa yang dapat dienumerasi adalah Turing-recognizable.

### Mengapa cara naif kebalikannya gagal?

Andaikan pengenal $M$ mengenali $L$. Semua kata atas alfabet berhingga dapat didaftar menurut panjang dan kemudian urutan simbol:

```math
w_0,w_1,w_2,\ldots.
```

Untuk alfabet biner, contoh $\varepsilon,0,1,00,01,10,11,000,\ldots$.

Ide naif: jalankan $M$ pada $w_0$ sampai selesai, cetak jika menerima, lalu jalankan pada $w_1$, dan seterusnya.

Tetapi $M$ mungkin berjalan selamanya pada $w_0$ yang tidak berada dalam $L$. Enumerasi tidak pernah mencapai $w_1$ dan kehilangan anggota berikutnya.

Kita membutuhkan jadwal adil yang memberikan kesempatan langkah kepada semua simulasi.

### Dovetailing

Dovetail (dari nama sambungan ekor merpati dalam pertukangan) berarti menganyam kemajuan beberapa proses kecil sehingga tidak ada satu proses tak selesai yang memblokir seluruh pencarian.

Salah satu jadwal yang mudah dibuktikan adalah tahap diagonal.

Pada tahap $t=0,1,2,\ldots$, untuk setiap $i\le t$, simulasikan $M$ pada $w_i$ selama $t+1$ langkah (atau mulai dari awal dan berhenti lebih dini bila terminal). Cetak $w_i$ jika simulasi menerima.

Karena jumlah $i$ per tahap $t+1$ berhingga dan setiap simulasi dibatasi langkahnya, tahap selalu selesai.

Jika $w_i$ diterima dalam $d$ langkah, pilih tahap $t\ge\max(i,d)$. Pada tahap itu, $w_i$ ikut disimulasikan cukup lama, sehingga dicetak. Jika bukan anggota, tidak ada simulasi berhingga yang dapat menerima secara sah, sehingga kata tidak tercetak.

Maka enumerator menghasilkan tepat $L$.

Kita boleh menghindari pengulangan keluaran dengan menyimpan arsip kata yang telah dicetak dan menguji kesamaan berhingga setiap kali akan mencetak baru. Namun pengulangan diperbolehkan dalam definisi dasar, jadi tidak perlu.

Cara lebih efisien dalam praktik adalah menyimpan konfigurasi tiap simulasi dan memberi satu langkah tambahan pada setiap proses aktif di tiap tahap, sambil memulai satu simulasi baru. Bukti kelengkapan sama: setiap proses lama mendapat jumlah langkah tambahan tak terbatas bila belum terminal.

### Teorema enumerasi

Kedua konstruksi membuktikan:

```math
L\text{ Turing-recognizable}
\iff
L\text{ dapat dienumerasi secara efektif}.
```

Istilah klasik *recursively enumerable* (r.e.) atau *computably enumerable* (c.e.) merujuk pada kelas ini.

Jangan menyamakan "himpunan terhitung" dengan "dapat dienumerasi secara efektif". Setiap bahasa atas alfabet berhingga merupakan subset dari himpunan kata terhitung, sehingga secara set-teoretis terhitung. Namun tidak setiap bahasa memiliki mesin yang mampu mendaftarkan semua anggotanya. Keberadaan abstrak sebuah daftar tidak otomatis menyediakan algoritma untuk menghasilkan urutannya.

### Contoh tabel jadwal

Misalkan pengenal $M$ memiliki perilaku berikut pada empat kata pertama:

| Kata | Perilaku |
|---|---|
| w0 | berjalan selamanya |
| w1 | menerima langkah 3 |
| w2 | menolak langkah 1 |
| w3 | menerima langkah 2 |

Dengan jadwal tahap $t$ menguji indeks $i\le t$ selama $t+1$ langkah:

- Tahap 0: hanya $w_0$ satu langkah, tidak mencetak.
- Tahap 1: $w_0,w_1$ dua langkah, belum mencetak.
- Tahap 2: $w_0,w_1,w_2$ tiga langkah; cetak $w_1$.
- Tahap 3: $w_0,\ldots,w_3$ empat langkah; cetak $w_1$ lagi dan $w_3$.

Jadwal berakhir setiap tahap walaupun $w_0$ tidak berhenti.

### Saksi yang dapat diputuskan

Banyak persoalan pengenalan dapat dinyatakan dalam bentuk "ada bukti berhingga yang bisa diperiksa".

Misalkan $R(w,y)$ adalah predikat dua kata yang dapat diputuskan (ada TM pemutus untuk pasangan berkode). Definisikan

```math
L=\{w:\exists y\in\Gamma^*\, R(w,y)\}.
```

Kata $y$ disebut saksi (witness), yaitu objek berhingga yang apabila diberikan dapat digunakan untuk memverifikasi keanggotaan.

Jika $R$ decidable, bahasa $L$ recognizable: pada input $w$, daftar semua kata $y$ menurut panjang, dan jalankan pemutus $R(w,y)$ satu per satu. Setiap uji berhenti, sehingga jika suatu saksi ada, akhirnya ditemukan dan pengenal menerima. Jika tidak ada, pencarian terus berlangsung. Karena setiap uji adalah pemutus, di sini tidak diperlukan dovetail antar uji.

Arah sebaliknya: jika $L$ recognizable oleh TM $M$, kita dapat memilih saksi yang merupakan kode jejak menerima berhingga dari $M$ pada input $w$.

Definisikan $R_M(w,y)$ benar tepat ketika $y$ merupakan kode daftar konfigurasi berhingga $C_0,\ldots,C_k$ dengan:

1. $C_0$ konfigurasi awal $M$ pada input $w$.
2. Setiap $C_{j+1}$ adalah penerus sah $C_j$.
3. $C_k$ memiliki keadaan penerima.

Predikat ini decidable: parse kode berhingga; validasi format konfigurasi; bandingkan konfigurasi awal; periksa setiap transisi dengan tabel mesin berhingga; periksa keadaan akhir. Semua pemeriksaan berhingga, bahkan bila kode mencoba menyatakan jejak mustahil atau data rusak.

Maka

```math
w\in L\iff\exists y\,R_M(w,y).
```

Bukti dua arah langsung dari definisi penerimaan. Dengan demikian bahasa recognizable tepat bahasa yang merupakan proyeksi eksistensial dari suatu relasi decidable pada kata.

Konstruksi alternatif: gunakan saksi angka waktu $t$ dalam kode unary atau biner dan predikat "M menerima w dalam paling banyak t langkah". Predikat ini decidable karena simulasi dibatasi. Kedua konstruksi memberi karakterisasi sama.

**Peringatan.** Saksi berhingga tidak berarti panjangnya dibatasi secara efektif oleh ukuran masukan. Untuk keanggotaan umum, panjang jejak menerima dapat sangat besar. Ini bukan klaim bahwa semua bahasa recognizable termasuk kelas kompleksitas NP; NP memerlukan batas sumber daya polinomial yang dibahas terpisah.

### Enumerator terurut: satu catatan batas

Jika bahasa tak hingga dapat dienumerasi dalam urutan panjang-leksikografis ketat terhadap daftar seluruh kata, maka mesin dapat memutuskan keanggotaan: tunggu hingga output sama dengan $w$ (terima) atau secara urutan melewati $w$ (tolak). Karena bahasa tak hingga dan hanya berhingga kata pada atau di bawah posisi $w$, enumerator yang terurut ketat akhirnya melewatinya bila kata tidak muncul.

Untuk enumerasi berhingga tanpa pemberitahuan selesai, menunggu keluaran lebih besar dapat berjalan selamanya. Secara matematis setiap bahasa berhingga decidable karena daftar anggota dapat disimpan dalam mesin, tetapi tidak berarti sembarang proses enumerasi yang mungkin diam selamanya dapat langsung memberi metode keputusan seragam tanpa informasi tambahan.

## PCO06.07 — Pengodean mesin, mesin universal dan tesis Church–Turing

### Deskripsi mesin sebagai data

Sebuah TM adalah objek matematika dengan daftar keadaan, alfabet dan tabel instruksi berhingga. Karena semua komponen deskripsi berhingga, kita dapat memilih aturan pengodean untuk mewakilinya sebagai kata berhingga atas alfabet tetap, misalnya biner.

Turing pada §§5–6 membangun deskripsi standar dengan memberi kode pada keadaan, simbol, dan operasi, lalu menggabungkan instruksi menjadi deskripsi berhingga. Ia juga menunjukkan gagasan satu mesin universal yang membaca deskripsi mesin lain dan menghasilkan perilaku yang sama. Piccinini Appendix §2.3–2.4 membedakan instruksi yang mendeskripsikan mesin biasa dari deskripsi program sebagai input interpreter universal, dan melanjutkan ke pengodean aritmetis.

Di sini kita berikan contoh pengodean baru, cukup untuk membuktikan deskripsi dapat diparse dan simulasi universal masuk akal secara konstruktif.

### Kode bilangan dan daftar

Untuk natural $n$, definisikan kode unary dengan pembatas:

```math
c(n)=1^n0.
```

Contoh $c(0)=0$, $c(2)=110$, $c(4)=11110$.

Kode ini *self-delimiting* (memiliki pembatas internal): baca satu berturut-turut sampai nol pertama, hitung jumlah satu. Tidak ada satu kode lengkap yang merupakan prefiks sejati kode lengkap lain, karena nol penutup membedakan panjangnya.

Daftar bilangan $(a_1,\ldots,a_k)$ kita kodekan

```math
c(k)c(a_1)\cdots c(a_k).
```

Kode pertama menyatakan banyak anggota. Decoder membaca $k$, lalu membaca tepat $k$ kode anggota. Jika ada simbol tersisa yang tidak diizinkan oleh bentuk data yang sedang diparse, tolak kode rusak. Jika suatu kode tidak memiliki nol penutup dalam kata berhingga, tolak.

Ini memberi pengodean injektif: dua daftar berbeda tidak mungkin memiliki kode sama, karena prosedur pembacaan deterministik mengembalikan panjang dan setiap anggota secara unik.

Kode unary ini tidak efisien ruang untuk bilangan besar, tetapi cukup sederhana untuk pembuktian kemampuan komputasi.

### Kode mesin

Normalisasikan DTM menjadi penomoran keadaan $0,\ldots,m-1$, dengan awal 0, menerima 1, menolak 2, dan keadaan kerja lain mulai 3 (bila awal sekaligus terminal perlu ubah melalui keadaan awal bantu). Alfabet pita bernomor $0,\ldots,g-1$ dengan simbol blank nomor nol. Tentukan juga alfabet input sebagai subset dari simbol bukan blank, menggunakan daftar terurut nomor simbol input.

Setiap instruksi ditulis sebagai tuple lima natural

```math
(q,a,r,b,d)
```

dengan arti pada keadaan $q$ membaca $a$ menuju $r$, menulis $b$, menggerakkan kepala menurut $d=0$ (kiri) atau $d=1$ (kanan).

Simpan metadata $m,g$, daftar nomor simbol input, jumlah instruksi, lalu daftar instruksi yang diurutkan secara leksikografis. Encode semua bilangan dengan kode $c$ dan daftar dengan panjangnya sehingga satu kata biner dapat didekodekan tanpa menebak batas.

Validasi:

- $m\ge3$, $g\ge1$, dan alfabet input sah.
- Semua indeks keadaan kurang dari $m$, indeks simbol kurang dari $g$, arah 0 atau 1.
- Tidak ada instruksi berawal dari terminal.
- Setiap pasangan keadaan kerja dan simbol pita mempunyai tepat satu instruksi untuk model total.
- Seluruh kata kode dipakai tepat, tanpa data tambahan.
- Urutan daftar sesuai konvensi kanonik jika dipersyaratkan.

Pemeriksaan ini dapat dilakukan dengan scan kata berhingga, perbandingan bilangan dan pengulangan berhingga pada daftar. Jadi validitas kode dapat diputuskan oleh TM.

Kita menulis $\langle M\rangle$ untuk suatu kode sah mesin. Dengan konvensi kanonik (nomor dan urutan instruksi tetap), setiap mesin yang telah dinormalisasi memiliki satu kode yang dipilih. Mesin sama secara perilaku masih dapat memiliki kode berbeda karena nama keadaan atau instruksi yang tidak pernah tercapai; kesamaan kode jauh lebih kuat daripada kesamaan bahasa.

Piccinini Appendix §2.4 memakai angka Gödel melalui faktor prima untuk mengodekan ekspresi. Itu pilihan kode lain yang dapat digunakan; kode kita memakai pembatas unary agar decoding dapat dilihat langsung. Pengodean aritmetis dan bukti rekursifnya ditangani unit terpisah.

### Mengodekan pasangan mesin dan input

Kita perlu memisahkan deskripsi mesin dan kata input. Jika keduanya sudah kata biner, gunakan:

```math
\langle M,w\rangle=c(|\langle M\rangle|)\langle M\rangle w.
```

Pertama baca kode panjang deskripsi mesin. Lalu baca tepat sebanyak itu simbol untuk kode mesin. Sisa kata dianggap input biner. Untuk mesin yang alfabet inputnya bukan dua simbol, terlebih dahulu encode setiap simbol input dengan konvensi daftar bilangan atau blok tetap sesuai metadata; validasi kode input saat decoding.

Karena panjang bagian pertama diketahui, pasangan dapat dibaca balik secara unik. Contoh abstrak jika kode mesin $101$ dan input $01$, maka kode panjang tiga $1110$, diikuti $101$, lalu $01$, sehingga $111010101$. Kode $101$ di sini hanya ilustrasi panjang, bukan klaim bahwa string itu adalah deskripsi mesin sah menurut format di atas.

Ini menjawab masalah dasar bagaimana satu pita fisik dapat menyimpan "program" dan "data" sekaligus tanpa mencampur batas.

### Mesin universal

Mesin universal $U$ adalah satu TM tetap, yang pada masukan $\langle M,w\rangle$ meniru eksekusi mesin $M$ pada $w$ sesuai konvensi kode.

Kita ingin:

- Jika $M$ menerima $w$, $U$ menerima pasangan.
- Jika $M$ menolak $w$, $U$ menolak pasangan.
- Jika $M$ berjalan selamanya, simulasi $U$ juga berjalan selamanya.
- Untuk mesin fungsi dengan konvensi output yang disepakati, $U$ dapat mengekstrak hasil output yang sama jika mesin virtual selesai.

Konstruksi konseptual dapat memakai beberapa pita kerja (kemudian simulasi ke satu pita dari bagian A):

1. Parse kode pasangan. Jika tidak valid atau input tidak sesuai alfabet virtual, tolak.
2. Simpan tabel instruksi virtual pada pita kerja yang tidak diubah.
3. Simpan representasi konfigurasi virtual pada pita lain: daftar simbol virtual, penanda kepala, keadaan virtual, dan posisi/batas yang dibutuhkan.
4. Baca keadaan serta simbol virtual yang sedang dipindai.
5. Cari baris tabel virtual yang cocok dengan pasangan keadaan–simbol. Penomoran simbol/keadaan dapat berupa kode arbitrer panjang; interpreter membandingkan kode secara berurutan, bukan menyimpan seluruh bilangan yang tak dibatasi dalam keadaan real berhingga.
6. Lakukan pembaruan simbol virtual dan kepala pada representasi pita. Jika perlu wilayah baru, sisipkan kode blank virtual.
7. Jika keadaan baru virtual terminal, berhenti dengan hasil yang sesuai; jika tidak, ulangi.

Karena kode mesin/input dan konfigurasi virtual pada setiap waktu berhingga merupakan data berhingga, pencarian baris instruksi, pembandingan kode, pengubahan blok, serta perluasan pita dapat dilakukan oleh mesin Turing melalui scan, salin, pergeseran, penandaan. Tidak diperlukan kemampuan menebak instruksi kompleks secara langsung.

**Invariant simulasi:** sebelum setiap langkah virtual, data konfigurasi yang disimpan $U$ merupakan pengodean tepat konfigurasi $M$ pada input $w$ setelah sejumlah langkah yang telah selesai disimulasikan.

Basis: inisialisasi konfigurasi sesuai input dan awal virtual. Langkah: instruksi cocok ditemukan dari tabel, pembaruan virtual mengikuti definisi $M$, sehingga data hasil tepat pengodean penerus. Setiap langkah simulasi selesai berhingga. Maka keputusan berhenti dan hasil virtual dipertahankan.

Mesin universal mempunyai satu tabel transisi nyata yang tetap. Perilaku berbeda timbul dari deskripsi mesin dan input berbeda pada pita; ini bukan berarti $U$ memiliki tak hingga banyak keadaan kontrol.

### Universal recognizer untuk pasangan penerimaan

Definisikan bahasa

```math
A_{TM}=\{\langle M,w\rangle:M\text{ menerima }w\}.
```

Mesin universal adalah pengenal bahasa ini: validasi kode pasangan, simulasikan mesin virtual, terima jika virtual menerima. Jika virtual menolak, tolak; jika virtual tidak berhenti, simulasi boleh tidak berhenti. Kode rusak ditolak.

Kita belum membuktikan $A_{TM}$ decidable atau undecidable dalam unit ini. Bukti ketidakdapatdiputuskan memerlukan diagonal dan reduksi pada Bab 7.

Namun kita sudah memahami apa yang dimaksud dapat menyimulasikan mesin lain tanpa memiliki kemampuan otomatis mengetahui bahwa mesin virtual akan berhenti.

### Diagram hubungan deskripsi dan pelaksanaan

```text
mesin M: tabel transisi tetap → perilaku pada w

kode <M> + kode input w
          ↓
mesin universal U dengan tabel transisi sendiri yang tetap
          ↓
simulasi langkah demi langkah M pada w
```

Deskripsi $M$ bukan pita fisik, dan data input bukan aturan interpreter yang tidak dapat diubah. Pemisahan ini memberi dasar abstrak gagasan program yang tersimpan sebagai data.

Jangan langsung menyamakan mesin universal formal dengan sebuah CPU nyata. CPU mempunyai ISA, memori dan batas praktis tertentu, serta mekanisme decoding dan eksekusi fisik. Mesin universal memberi model abstrak kemampuan, bukan skema rangkaian.

### Tesis Church–Turing

Alonzo Church (1903–1995) dan Alan Turing mengembangkan formalisasi berbeda bagi perhitungan efektif pada 1930-an. Turing menggunakan model mesin, Church memakai pendekatan lambda-definability/rekursif yang terkait teori fungsi.

Tesis Church–Turing matematis menyatakan bahwa setiap fungsi yang dapat dihitung oleh prosedur efektif dalam pengertian informal dapat dihitung oleh mesin Turing. Formulasi terkait memakai fungsi rekursif atau lambda calculus; ekuivalensi kelas formal dapat dibuktikan secara matematis (pembahasan tersebut dipetakan pada unit selanjutnya).

Mengapa disebut **tesis**, bukan teorema formal biasa? Karena "prosedur efektif dalam pengertian informal" belum merupakan satu definisi matematika yang independen dan presisi. Menunjukkan dua model formal dapat saling mensimulasikan adalah teorema. Menyatakan bahwa satu kelas formal menangkap seluruh pengertian prateoretis perhitungan efektif merupakan tesis yang didukung analisis konsep dan pengalaman.

Turing §9 berargumentasi bahwa perhitungan oleh manusia yang mengikuti prosedur terbatas dapat diuraikan menjadi operasi yang hanya mengamati sejumlah simbol terhingga pada satu waktu, memelihara keadaan kontrol yang dapat dibedakan, dan mengubah bagian lokal representasi. Mesin formal meniru pola operasi itu. Kita tidak menjadikan argumen ini klaim bahwa semua aktivitas mental manusia mengikuti algoritma.

### Tesis matematis, fisik, dan kompleksitas berbeda

Perbedaan tiga pertanyaan:

1. **Matematis:** apakah setiap prosedur efektif informal dapat ditiru TM?
2. **Fisik:** apakah semua fungsi yang dapat dihitung perangkat fisik yang dapat digunakan secara andal adalah Turing-computable?
3. **Efisiensi:** apakah model berbeda dapat meniru satu sama lain dengan overhead sumber daya tertentu (misalnya polinomial)?

Teorema multitape, nondeterminisme, atau enumerator dalam bab ini membuktikan ekuivalensi daya model formal tertentu. Ia tidak membuktikan semua tesis mengenai fisika dan efisiensi.

Piccinini membahas pembedaan tesis matematis dan fisik secara lebih luas pada Bab 15–16; itu merupakan materi filsafat/empiris terpisah. Appendix computability memberi definisi dan contoh formalisasi, bukan bukti bahwa semua proses fisik merupakan perhitungan efektif atau bahwa semua simulasi efisien.

Jangan pula mengatakan model nondeterministik mengenali jenis bahasa yang lebih banyak hanya karena ia memiliki pilihan bercabang; simulasi BFS membuktikan kesetaraan recognizability/decidability. Namun kompleksitas simulasi dapat berbeda, sehingga pertanyaan efisiensi masih tersisa.

**Peta sumber.** MIT L6 hlm. 4 membuktikan ekuivalensi NTM, hlm. 5 enumerator dan dovetailing, hlm. 6–10 tesis, encoding, serta karakterisasi saksi decidable. L7 hlm. 10 universal recognizer. Turing §§5–6 hlm. 239–242 mengembangkan deskripsi standar dan universal; §9 hlm. 249–252 membahas alasan konsep prosedur efektif. Piccinini Appendix hlm. 281–284 membedakan program sebagai deskripsi, snapshot, mesin universal, serta kode asali menuju angka Gödel. Pembuktian lemma pohon, pengodean prefix-delimited, bukti verifier, dan contoh simulator di sini diperluas mandiri.

## Latihan bertahap

### A — Nondeterminisme dan BFS (1–17)

1. Apa perbedaan tipe keluaran fungsi transisi DTM dengan NTM?
2. Apakah NTM yang memiliki satu lintasan menerima dan lima lintasan menolak menerima input? Mengapa?
3. Apakah NTM yang memiliki satu lintasan menerima dan satu lintasan tak hingga menerima input?
4. Apakah NTM pada soal 3 merupakan pemutus nondeterministik pada input itu? Jelaskan.
5. Mengapa nondeterminisme tidak sama dengan pilihan acak?
6. Beri contoh sederhana pohon cabang yang membuat DFS gagal menemukan penerima.
7. Jika setiap simpul mempunyai paling banyak tiga anak, berapa batas jumlah simpul tepat pada kedalaman empat?
8. Mengapa setiap generasi BFS pada pohon NTM berhingga?
9. Tulis invariant daftar frontier simulator BFS.
10. Jika sebuah NTM menerima melalui lintasan panjang sepuluh, mengapa BFS pasti menemukan penerima?
11. Jika BFS menemukan penerima, mengapa penerimaan itu bukan palsu?
12. Jika frontier berikut kosong dan belum menemukan penerima, apa keputusan simulator?
13. Jelaskan mengapa lemma König memerlukan cabang berhingga. Beri contoh pohon dengan akar mempunyai tak hingga anak daun.
14. Jika seluruh cabang NTM berhenti pada satu input, buktikan pohon komputasinya berhingga.
15. Jika NTM menebak lima bit, berapa banyak kemungkinan kata tebakan?
16. Rancang NTM untuk memutuskan apakah suatu string biner mengandung substring $101$, dengan menebak posisi awal.
17. Jelaskan mengapa ekuivalensi NTM–DTM tidak langsung menjawab kesamaan waktu komputasi.

### B — Enumerator dan saksi (18–34)

18. Apakah enumerator boleh mengeluarkan satu kata yang sama berulang kali?
19. Bagaimana enumerator bahasa kosong dapat berperilaku?
20. Tunjukkan cara mengubah enumerator menjadi pengenal.
21. Mengapa simulasi pengenal pada daftar kata satu per satu sampai selesai bisa gagal menjadi enumerator?
22. Tulis delapan kata pertama dari daftar alfabet biner menurut panjang lalu urutan 0 sebelum 1.
23. Pada tahap $t=4$ jadwal dovetail yang menguji indeks $i\le t$ selama $t+1$ langkah, berapa simulasi dilakukan dan berapa langkah virtual maksimum masing-masing?
24. Jika $M$ menerima $w_7$ setelah tiga langkah, sebutkan tahap yang pasti sudah dapat mencetak kata itu.
25. Jika $M$ menerima $w_2$ setelah 10 langkah, sebutkan tahap yang pasti mencetaknya.
26. Jika $M$ tidak pernah menerima $w_i$, mengapa dovetail tidak akan mencetaknya?
27. Jika pengenal pada semua input tidak pernah berhenti, apa bahasa yang dienumerasi oleh konstruksi dovetail?
28. Jelaskan perbedaan himpunan terhitung set-teoretis dan himpunan yang dapat dienumerasi secara efektif.
29. Untuk bahasa $\{a^nb^n:n\ge0\}$, beri enumerator yang langsung menghasilkan kata dalam urutan $n$ naik.
30. Berikan predikat witness decidable untuk bahasa kata biner yang memuat tepat dua angka satu. Contoh saksi dapat berupa dua indeks.
31. Jika $R(w,y)$ decidable, apa algoritma pengenal bagi $\{w:\exists y\,R(w,y)\}$?
32. Mengapa pencarian saksi yang tidak ada dapat berjalan selamanya tanpa bertentangan dengan recognizability?
33. Jelaskan bagaimana memeriksa kode jejak menerima berhingga sebagai saksi decidable.
34. Mengapa tidak boleh menyimpulkan semua bahasa recognizable berada dalam NP hanya karena mempunyai saksi berhingga?

### C — Encoding dan universalitas (35–50)

35. Hitung kode $c(0),c(1),c(3)$ dengan $c(n)=1^n0$.
36. Dekode daftar $110101110$ dengan konvensi $c(k)c(a_1)\cdots c(a_k)$.
37. Encode daftar $(2,0,1)$.
38. Mengapa kode $c(n)$ tidak pernah merupakan prefiks sejati kode $c(m)$ untuk $n\ne m$?
39. Jika kode daftar dimulai $1110$ lalu hanya ada dua kode anggota lengkap sampai akhir kata, apakah valid? Jelaskan.
40. Pada format instruksi $(q,a,r,b,d)$, apa arti setiap komponen?
41. Jika daftar instruksi deterministik mempunyai dua aturan berbeda dengan pasangan asal $(q,a)$ sama, mengapa harus ditolak?
42. Jika kode mesin $1101$ dan input bit $001$, hitung kode pasangan melalui prefiks panjang.
43. Apa yang dilakukan interpreter universal ketika kode pasangan tidak sah?
44. Jelaskan mengapa interpreter universal tidak perlu menyimpan nomor keadaan virtual berpanjang sembarang seluruhnya sebagai keadaan kontrol nyata.
45. Nyatakan invariant simulasi universal.
46. Jika mesin virtual menolak, apa yang dilakukan universal simulator yang mempertahankan tiga jenis hasil?
47. Jika mesin virtual tidak berhenti, mengapa tidak dijamin bahwa universal simulator menolak?
48. Nyatakan $A_{TM}$ dan jelaskan mengapa pengenal universal tersedia.
49. Mengapa ekuivalensi DTM dengan multitape adalah teorema tetapi Church–Turing disebut tesis?
50. Bedakan tesis Church–Turing matematis, fisik, dan versi tentang efisiensi.

## Pembahasan latihan

### A

1. DTM mengeluarkan tepat satu tuple tujuan, simbol tulis, arah bagi pasangan keadaan kerja dan simbol. NTM mengeluarkan himpunan berhingga tuple, boleh kosong, satu, atau lebih.
2. Ya. Penerimaan NTM memakai kuantor ada: satu cabang yang berakhir di acc cukup.
3. Ya. Cabang menerima berhingga sudah cukup; cabang tak hingga tidak menghapus penerimaan tersebut.
4. Tidak. Definisi pemutus nondeterministik mengharuskan setiap cabang berhenti pada tiap input. Ada satu cabang tak hingga, jadi syarat gagal.
5. Definisi hanya menyatakan himpunan cabang dan penerimaan jika ada cabang sukses. Tidak ada distribusi probabilitas atau pengambilan sampel acak.
6. Akar mempunyai cabang pertama berupa rantai tak hingga tanpa penerima, cabang kedua menuju penerima pada satu langkah. DFS yang mengikuti cabang pertama sampai selesai tidak pernah kembali, sehingga gagal menemukan cabang kedua.
7. $3^4=81$ simpul maksimum pada kedalaman empat.
8. Setiap simpul mempunyai paling banyak $b$ anak dengan $b$ berhingga. Dengan induksi, generasi $n$ memiliki paling banyak $b^n$ simpul (untuk $b\ge1$). Jadi daftar generasi dapat diproses berhingga.
9. Pada awal pemeriksaan kedalaman $n$, frontier menyimpan konfigurasi yang mewakili seluruh lintasan NTM yang mencapai kedalaman tersebut dan belum dieliminasi karena terminal penolak lebih awal. Anak dari setiap konfigurasi kerja membentuk seluruh lintasan satu langkah lebih panjang.
10. BFS memeriksa semua generasi di bawah sepuluh; masing-masing berhingga. Maka akhirnya memeriksa generasi sepuluh yang memuat penerima (atau menemukan penerima lebih awal).
11. Setiap simpul frontier dibangun hanya dari transisi sah yang berawal dari konfigurasi awal. Simpul penerima berarti ada lintasan sah dari awal menuju acc.
12. Tolak. Semua lintasan yang mungkin telah berhenti tanpa penerimaan, dan tidak ada cabang kerja tersisa untuk generasi berikut.
13. Pohon dengan akar mempunyai tak hingga banyak anak, semuanya daun, memiliki tak hingga simpul tetapi tidak memiliki jalur tak hingga. Dalam bukti König, memilih anak dengan tak hingga keturunan memerlukan jumlah anak berhingga; jika anak tak hingga, union keturunan berhingga per anak bisa tak hingga.
14. Andaikan pohon tak hingga. Karena tiap simpul bercabang berhingga, lemma König memberi jalur tak hingga. Itu cabang yang tidak berhenti, kontradiksi. Maka jumlah simpul berhingga.
15. $2^5=32$ kata tebakan.
16. Mesin scan dari kiri ke kanan. Pada setiap posisi yang membaca satu, pilih nondeterministik tetap melanjutkan scan atau menandai posisi itu sebagai awal kandidat substring. Cabang kandidat membaca simbol berikutnya dan memeriksa nol lalu satu; bila cocok menerima, bila gagal atau blank menolak. Cabang scan tanpa kandidat menolak pada akhir input. Semua cabang panjang berhingga karena scan selalu maju dan pemeriksaan kandidat maksimal dua simbol lanjutan. Ada cabang menerima tepat bila substring $101$ muncul.
17. Bukti ekuivalensi memastikan setiap lintasan menerima dapat ditemukan simulator dan keputusan berhenti dipertahankan bagi pemutus. Tetapi jumlah cabang per kedalaman dapat tumbuh eksponensial; simulator BFS mungkin perlu banyak langkah. Ini tidak membuktikan waktu optimal sama maupun berbeda secara umum.

### B

18. Boleh. Bahasa enumerator adalah himpunan semua kata yang pernah dicetak; duplikasi tidak mengubah himpunan.
19. Ia boleh langsung berhenti tanpa output, atau berjalan selamanya tanpa mencetak kata. Keduanya menghasilkan bahasa kosong.
20. Pada input $w$, simulasikan enumerator dari awal. Setiap kali kata selesai dicetak, bandingkan dengan $w$. Jika sama terima; jika enumerator berhenti tanpa kata itu, tolak. Jika terus berjalan tanpa mencetaknya, pengenal tidak menerima. Anggota pasti pernah dicetak, bukan anggota tidak pernah dicetak.
21. Pengujian pertama terhadap kata bukan anggota boleh berjalan selamanya, sehingga kata-kata berikutnya tidak pernah dicoba. Jadwal perlu memberi bagian waktu berhingga kepada banyak simulasi.
22. $\varepsilon,0,1,00,01,10,11,000$.
23. Lima simulasi untuk $i=0,1,2,3,4$, setiap simulasi maksimal lima langkah. Jadi paling banyak 25 langkah virtual (tanpa menghitung overhead simulator).
24. Tahap tujuh mengikutsertakan $w_7$ dan memberi hingga delapan langkah, sehingga pasti cukup.
25. Tahap sembilan memberi $t+1=10$ langkah dan mencakup indeks dua. Kata pasti dicetak paling lambat tahap sembilan (dengan konvensi hasil langkah kesepuluh diperiksa).
26. Enumerator hanya mencetak saat simulasi berhingga menemukan penerimaan sah. Jika penerimaan tidak pernah terjadi, tak ada tahap yang memenuhi kondisi cetak.
27. Bahasa kosong, karena tidak ada penerimaan pada simulasi mana pun; enumerator dapat menjalankan tahap selamanya tanpa mencetak.
28. Himpunan terhitung memiliki daftar atau injeksi ke natural dalam arti keberadaan matematika. Dapat dienumerasi efektif berarti ada prosedur komputasi yang benar-benar menghasilkan daftar anggota. Daftar set-teoretis belum harus computable.
29. Untuk $n=0,1,2,\ldots$, cetak $n$ salinan $a$ lalu $n$ salinan $b$ sebagai satu kata, dengan penanda keluaran selesai. Setiap tahap berhingga. Urutannya $\varepsilon,ab,aabb,aaabbb,\ldots$.
30. Saksi $(i,j)$ dua posisi berbeda. Predikat benar jika keduanya berada dalam rentang $1,\ldots,|w|$, $w_i=w_j=1$, dan semua posisi lain nol. Periksa dengan scan seluruh kata berhingga. Jika tepat dua satu, ada pasangan indeks yang sah; jika tidak, tak ada.
31. Daftar semua kandidat $y$ menurut panjang. Untuk masing-masing jalankan pemutus $R(w,y)$ hingga berhenti. Jika ada jawaban ya, terima. Jika semua jawaban tidak, pencarian berlanjut. Setiap saksi yang ada akhirnya diuji.
32. Recognizer hanya diwajibkan menerima anggota dalam waktu berhingga. Pada bukan anggota, boleh tidak berhenti. Jika tidak ada saksi, pencarian tidak menerima, sesuai definisi.
33. Parse kode menjadi daftar berhingga konfigurasi; cek konfigurasi pertama sama dengan awal pada input $w$; untuk setiap pasangan berurutan cek penerus menggunakan tabel transisi; cek konfigurasi terakhir penerima. Semua operasi pada data berhingga, sehingga selalu berhenti memberikan ya/tidak. Kode rusak ditolak.
34. NP membutuhkan saksi yang panjangnya dibatasi polinomial dalam ukuran masukan dan verifier yang bekerja dalam waktu polinomial (sesuai definisi standar). Karakterisasi recognizable hanya meminta adanya saksi berhingga dan verifier decidable, tanpa batas polinomial. Jadi kesimpulan NP tidak dibenarkan.

### C

35. $c(0)=0$, $c(1)=10$, $c(3)=1110$.
36. Awal $110=c(2)$ berarti dua anggota. Berikut $10=c(1)$ dan $1110=c(3)$. Daftar $(1,3)$, tidak ada sisa simbol.
37. Panjang daftar tiga $c(3)=1110$. Anggota $c(2)=110$, $c(0)=0$, $c(1)=10$. Gabungkan $1110110010$.
38. Jika $n<m$, kode $c(n)$ mempunyai nol pada posisi $n+1$, sedangkan $c(m)$ pada posisi itu masih satu. Maka $c(n)$ bukan prefiks $c(m)$. Arah lain mustahil karena panjang.
39. Tidak valid. Awal $1110$ menyatakan tiga anggota; hanya dua kode anggota tersedia, sehingga data tidak lengkap.
40. $q$ keadaan sumber, $a$ simbol dibaca, $r$ keadaan tujuan, $b$ simbol ditulis, $d$ arah gerak (kode nol kiri, satu kanan pada konvensi contoh).
41. Deterministik mensyaratkan tepat satu transisi untuk setiap pasangan asal keadaan kerja dan simbol. Dua aturan berbeda membuat perilaku tidak unik, melanggar definisi format DTM.
42. Panjang kode mesin empat, $c(4)=11110$. Gabungkan $11110$ + $1101$ + $001$, hasil $111101101001$.
43. Tolak kode rusak sesuai konvensi. Validasi format merupakan keputusan berhingga sebelum simulasi.
44. Nomor keadaan virtual dapat disimpan sebagai string pada pita kerja. Interpreter membandingkan string dengan entri tabel melalui scan, penandaan dan penyalinan berhingga. Kontrol nyata tetap memiliki jumlah keadaan berhingga dan tidak memerlukan satu keadaan internal untuk setiap angka virtual.
45. Pada awal setiap langkah virtual, data pada pita simulator merupakan pengodean tepat konfigurasi virtual $M$ setelah jumlah langkah yang telah selesai disimulasikan. Pembaruan melalui baris tabel sah mempertahankan invariant.
46. Simulator menolak. Jika konvensi universal recognizer hanya perlu menerima tepat anggota, ia dapat pula dibuat loop ketika virtual menolak, tetapi simulator tiga hasil yang dibahas mempertahankan penolakan eksplisit.
47. Simulator meniru setiap langkah virtual dan hanya menghasilkan keputusan terminal jika virtual mencapai terminal atau kode awal tidak sah. Untuk masukan kode sah yang virtualnya berjalan selamanya, tidak ada terminal untuk ditiru, sehingga simulator juga berjalan selamanya.
48. $A_{TM}=\{\langle M,w\rangle:M\ \text{menerima}\ w\}$. Interpreter universal validasi kode, simulasikan langkah virtual, terima jika virtual menerima. Pada virtual bukan anggota, tolak atau terus berjalan sesuai perilaku virtual. Ini tepat pengenal.
49. Ekuivalensi dua model formal dapat dibuktikan melalui simulasi konkret sesuai definisi. Tesis Church–Turing menghubungkan kelas formal Turing-computable dengan pengertian prateoretis "prosedur efektif"; sisi informal itu tidak didefinisikan sebagai model matematika independen yang dapat langsung dipakai dalam pembuktian teorema biasa.
50. Matematis: prosedur efektif informal ditangkap oleh Turing-computability. Fisik: fungsi yang sungguh dapat dihitung melalui sistem fisik yang dapat digunakan adalah Turing-computable (pertanyaan empiris dan definisi penggunaan). Efisiensi: membahas overhead waktu/ruang simulasi antar model. Teorema ekuivalensi daya tidak langsung menjamin tesis fisik atau efisiensi.

## Evaluasi penguasaan

Total 40 poin, masing-masing 4. Sasaran 32.

1. Definisikan penerimaan dan pemutus nondeterministik menggunakan pohon konfigurasi. Beri contoh pohon yang diterima walaupun satu cabang tak hingga, dan jelaskan mengapa bukan pohon pemutus.
2. Buktikan konstruksi BFS membuat pengenal deterministik yang setara dengan NTM. Sertakan alasan setiap generasi berhingga.
3. Buktikan lemma König untuk pohon berakar bercabang berhingga dan gunakan untuk menunjukkan pemutus nondeterministik dapat disimulasikan pemutus deterministik.
4. Buktikan bahasa Turing-recognizable tepat jika memiliki enumerator efektif, kedua arah, dengan dovetail.
5. Rancang jadwal dovetail yang pada tahap $t$ memberi satu langkah tambahan pada setiap proses bagi $w_0,\ldots,w_t$ yang belum terminal. Buktikan setiap anggota akhirnya dicetak.
6. Buktikan karakterisasi recognizable sebagai proyeksi eksistensial relasi decidable. Berikan dua jenis saksi yang mungkin untuk pengenal $M$.
7. Gunakan kode $c(n)=1^n0$. Encode daftar $(0,2,4)$, lalu buktikan pengodean daftar injektif dan decoding valid/invalid dapat diputuskan.
8. Rancang pengodean sederhana deskripsi DTM dan jelaskan secara algoritmis bagaimana memutuskan apakah kode sah, termasuk totalitas fungsi transisi.
9. Buktikan keberadaan mesin universal secara konstruktif melalui invariant representasi konfigurasi virtual; jelaskan perbedaan jika mesin virtual menerima, menolak, atau berjalan selamanya.
10. Jelaskan secara epistemologis mengapa adanya beberapa teorema kesetaraan formal memberi dukungan kepada tesis Church–Turing tetapi bukan pembuktian bahwa setiap proses fisik atau setiap aktivitas manusia dapat disimulasikan efisien.

### Kunci evaluasi

1. Pohon berakar konfigurasi awal; anak setiap simpul adalah semua konfigurasi penerus menurut tabel nondeterministik. Penerimaan berarti ada jalur berhingga menuju acc. Pemutus nondeterministik mengharuskan seluruh cabang berhenti pada tiap input, dengan keputusan ya jika ada acc. Ambil akar dengan cabang kiri bergerak kanan selamanya dan cabang kanan menuju acc pada satu langkah. Ada cabang menerima, tetapi cabang kiri tidak berhenti, sehingga mesin tidak memenuhi syarat pemutus untuk input itu.
2. DTM menyimpan frontier konfigurasi awal. Pada setiap generasi, cek penerimaan; untuk setiap konfigurasi nonterminal, hitung seluruh anak sah memakai tabel, buang terminal penolak, lalu bentuk frontier baru. Jika kosong, tolak; jika tidak, ulangi. Karena jumlah pilihan setiap langkah dibatasi suatu $b$ berhingga, jumlah simpul pada kedalaman $n$ paling banyak $b^n$ (bila $b=0$, tidak ada anak). Jadi setiap generasi selesai diproses. Invariant frontier menyatakan seluruh lintasan yang telah mencapai kedalaman itu dan belum gugur karena terminal penolak. Basis satu akar; langkah mengikuti produksi semua anak. Jika NTM menerima pada kedalaman $d$, BFS mencapai generasi itu setelah berhingga banyak kerja dan menerima. Jika BFS menerima, langsung ada lintasan NTM sah menuju acc. Maka bahasa dikenali sama.
3. Andaikan pohon bercabang berhingga memiliki tak hingga simpul. Akar mempunyai tak hingga keturunan. Karena anak berhingga banyak, salah satunya memiliki tak hingga keturunan; pilih anak itu. Ulangi tanpa habis, masing-masing langkah memilih keturunan dengan tak hingga simpul, membentuk jalur tak hingga. Kontraposisi: pohon finitely branching tanpa jalur tak hingga harus berhingga. Untuk pemutus nondeterministik, pada setiap input semua cabang berhenti, sehingga pohon berhingga. BFS akhirnya menemukan acc atau menghabiskan pohon dan menolak. DTM simulator selalu berhenti, maka pemutus.
4. Enumerator→pengenal: jalankan enumerator, bandingkan setiap kata yang selesai dicetak dengan input, terima saat cocok. Anggota pasti muncul, bukan anggota tidak. Pengenal→enumerator: daftar semua kata $w_i$. Pada tahap $t$, simulasikan $M(w_i)$ selama $t+1$ langkah untuk semua $i\le t$ dan cetak yang menerima. Setiap tahap berhingga. Jika $M$ menerima $w_i$ dalam $d$ langkah, tahap $t\ge\max(i,d)$ menemukannya. Jika bukan anggota, tak ada simulasi menerima sehingga tidak tercetak. Kedua konstruksi membuktikan kesetaraan.
5. Pada tahap nol, mulai proses $M(w_0)$ dan jalankan satu langkah (cek penerimaan awal juga). Pada tahap $t>0$, tambahkan proses baru $M(w_t)$, lalu jalankan satu langkah tambahan untuk setiap proses belum terminal dari indeks nol hingga $t$. Jika proses mencapai acc, cetak kata dan tandai selesai; jika rej, cukup tandai selesai. Simpan konfigurasi setiap proses. Tiap tahap memproses paling banyak $t+1$ proses dan setiap langkah terdefinisi, sehingga berhingga. Jika $w_i$ diterima setelah $d$ langkah, prosesnya dimulai tahap $i$, memperoleh satu langkah tiap tahap sampai menerima; paling lambat tahap $i+d-1$ jika $d\ge1$, atau langsung tahap $i$ jika menerima pada awal. Maka semua anggota akhirnya dicetak, dan hanya anggota tercetak.
6. Jika $R(w,y)$ decidable, pengenal daftar seluruh kandidat berhingga $y$ dan uji masing-masing dengan pemutus $R$; terima pada saksi yang benar. Jika saksi ada, akhirnya ditemukan, jika tidak, tidak ada penerimaan. Sebaliknya jika $M$ pengenal, pilih $R_1(w,y)$ benar ketika $y$ memiliki format kode jejak berhingga yang mulai konfigurasi awal pada $w$, tiap langkah sah, dan akhir acc; proses validasi berhingga memutuskannya. Atau pilih $R_2(w,y)$ dengan $y$ kode angka $t$, benar bila M menerima dalam paling banyak $t$ langkah; simulasi dibatasi dan kode rusak ditolak. Untuk setiap anggota ada jejak/t yang cukup; bukan anggota tidak memiliki saksi. Jadi $L=\{w:\exists y\,R(w,y)\}$ tepat.
7. Panjang tiga: $c(3)=1110$, anggota $c(0)=0$, $c(2)=110$, $c(4)=11110$, kode lengkap $1110011011110$. Decoder membaca berurutan blok satu diikuti nol. Blok pertama memberi jumlah anggota $k$. Kemudian tepat $k$ blok anggota memberi masing-masing nilai unik. Jika terminator nol hilang, jumlah blok kurang, atau ada sisa yang tak diizinkan, kode invalid. Karena scan pada input berhingga dan $k$ dikodekan berhingga, keputusan validitas berhenti. Jika dua daftar memiliki kode sama, decoder menghasilkan jumlah sama dan nilai sama pada setiap indeks, sehingga kedua daftar identik.
8. Normalisasikan keadaan dan simbol ke natural berurutan, sisipkan metadata banyak keadaan/simbol, daftar alfabet input dan jumlah instruksi. Encode setiap instruksi sebagai tuple $(q,a,r,b,d)$ memakai daftar natural berprefix panjang. Parse seluruh input berhingga. Cek indeks dalam batas, arah kiri/kanan sah, blank bukan input, keadaan awal/terminal sesuai konvensi. Untuk setiap pasangan keadaan kerja dan simbol pita yang berhingga jumlahnya, cari tepat satu instruksi. Jika nol atau lebih dari satu, format total deterministik gagal. Pastikan tidak ada instruksi berasal dari terminal dan tidak ada sisa data. Semua pemeriksaan berhingga, sehingga validitas dapat diputuskan.
9. Parser membaca kode mesin dan input, menyimpan tabel instruksi virtual pada pita tetap serta representasi konfigurasi awal pada pita kerja. Invariant sebelum setiap langkah simulasi: data konfigurasi sama dengan konfigurasi virtual setelah jumlah langkah yang disimulasikan. Dari keadaan dan simbol kepala virtual, cari baris tabel cocok. Ubah simbol yang ditandai, perbarui posisi kepala dan keadaan; tambah blank jika kepala melewati bagian tersimpan. Karena kode dan konfigurasi berhingga, pencarian, pembandingan dan pembaruan selesai berhingga. Maka invariant berlaku setelah langkah. Jika virtual mencapai acc, universal masuk acc; jika rej, universal rej; jika virtual berjalan tak hingga, interpreter terus melakukan langkah virtual yang benar tanpa mengeluarkan terminal palsu. Universal memiliki tabel nyata tetap, operasi pada kode inputlah yang memilih perilaku virtual. Jika menggunakan beberapa pita untuk kemudahan konstruksi, ubah ke satu pita dengan teorema simulasi.
10. Teorema formal seperti ekuivalensi multitape, NTM, enumerator atau model lain menunjukkan berbagai cara memformalkan kemampuan menghitung menghasilkan kelas fungsi sama, menguatkan dugaan bahwa kelas tersebut menangkap prosedur efektif informal. Tetapi tesis Church–Turing matematis menghubungkan konsep informal dengan definisi formal; teorema kesetaraan tertentu tidak mencakup semua kemungkinan penafsiran informal secara logis. Tesis fisik menambahkan pertanyaan empiris apakah sistem yang dapat digunakan dan direalisasikan fisik menghitung fungsi di luar kelas itu, sehingga memerlukan analisis fisika dan keandalan. Efisiensi berbeda lagi: simulasi mungkin memerlukan overhead sangat besar. Tidak ada hasil dalam unit ini yang menyamakan daya komputasi dengan efisiensi, atau menetapkan bahwa seluruh aktivitas tubuh/pikiran manusia adalah pelaksanaan prosedur efektif.

## Daftar periksa

- Saya menafsirkan penerimaan NTM sebagai keberadaan lintasan menerima berhingga, bukan probabilitas.
- Saya dapat menjelaskan DFS yang gagal dan BFS yang adil, serta mengapa pohon pemutus nondeterministik berhingga.
- Saya dapat menurunkan ekuivalensi enumerator–pengenal melalui dovetailing.
- Saya memahami saksi decidable tanpa mengklaim batas panjang atau waktu polinomial.
- Saya dapat mengodekan dan membaca balik daftar berhingga tanpa ambiguitas.
- Saya membedakan tabel mesin, program yang menjadi input dan langkah interpreter universal.
- Saya membedakan teorema formal, tesis Church–Turing matematis, pertanyaan fisik dan klaim efisiensi.
