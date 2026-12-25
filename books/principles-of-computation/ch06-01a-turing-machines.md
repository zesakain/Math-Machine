# Bab 6.1 A — Mesin Turing, algoritma pada pita, dan simulasi

**Cakupan:** PCO06.01–04. Prasyarat: fungsi parsial, induksi, invarian mesin, DFA/NFA, PDA, bahasa formal.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J Fall 2020, [Lecture 5: The CF Pumping Lemma, Turing Machines](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/18c8cd00b14d48dc5865f3bdc41abd76_MIT18_404f20_lec5.pdf), hlm. 8–11, dan [Lecture 6: TM Variants, the Church-Turing Thesis](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/7405f6112c8ca7242e1edd9a021c1e63_MIT18_404f20_lec6.pdf), hlm. 2–3, 8–9. Alan M. Turing, [*On Computable Numbers, with an Application to the Entscheidungsproblem*](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf), §§1–3 hlm. 231–234 (naskah diterima 1936, terbit 1937). Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Appendix §2.3 hlm. 281–283 (PDF unggahan pemilik, hlm. 292–294). Bentuk model modern, contoh mesin, tabel jejak, dan bukti sistematis dirancang mandiri. Program dalam bab ini adalah tabel instruksi matematis, bukan bahasa C atau implementasi perangkat keras.

## PCO06.01 — Mesin Turing dan konfigurasi

### Memori yang dapat dikunjungi kembali

DFA bergerak membaca input dari kiri ke kanan dengan kontrol berhingga. PDA menambahkan tumpukan, tetapi tumpukan hanya mengizinkan akses pada bagian atas.

Sekarang kita ingin memori yang dapat dibaca kembali dari posisi mana pun yang dicapai melalui perpindahan.

Bayangkan pita panjang yang terbagi menjadi petak-petak. Pada satu waktu, kepala baca/tulis (*head*) berada pada satu petak. Kepala dapat membaca simbol, menulis simbol baru, lalu bergerak satu petak ke kiri atau kanan.

Alan Turing (1912–1954) memperkenalkan model abstrak mesin dalam penelitiannya tentang kemampuan perhitungan efektif. Tulisannya membandingkan orang yang menghitung memakai kertas dengan perangkat yang memiliki kondisi internal berhingga serta pita untuk menyimpan catatan tambahan. Model modern untuk masalah keputusan menggunakan ide tersebut dengan konvensi keadaan menerima dan menolak.

**Penting secara sejarah:** mesin "circle-free" dalam teks Turing asli menghasilkan tak hingga banyak digit keluaran, sedangkan "circular" dapat berhenti atau tetap bergerak tanpa menghasilkan digit baru. Ini berbeda dari definisi pemutus bahasa modern yang harus berhenti pada setiap masukan. Kita tidak menggunakan istilah historis itu sebagai sinonim halting modern.

### Definisi formal

Pilih pita dua arah tak berbatas secara matematis dengan posisi diindeks $\mathbb Z$. Pada waktu awal, hanya sejumlah berhingga petak bukan blank; selama setiap langkah hanya satu petak ditulis.

Mesin Turing deterministik (DTM) untuk keputusan bahasa:

```math
M=(Q,\Sigma,\Gamma,\delta,q_0,q_{\mathrm{acc}},q_{\mathrm{rej}}).
```

- $Q$ himpunan keadaan berhingga.
- $\Sigma$ alfabet masukan berhingga.
- $\Gamma$ alfabet pita berhingga, mencakup $\Sigma$ dan simbol blank $\sqcup$ (petak kosong), dengan $\sqcup\notin\Sigma$.
- $q_0$ keadaan awal.
- $q_{\mathrm{acc}},q_{\mathrm{rej}}$ dua keadaan berhenti yang berbeda.
- Fungsi transisi $\delta$ didefinisikan pada keadaan selain kedua keadaan berhenti.

Dengan model write-and-move (tulis lalu pindah):

```math
\delta:(Q\setminus\{q_{\mathrm{acc}},q_{\mathrm{rej}}\})\times\Gamma
\to Q\times\Gamma\times\{L,R\}.
```

Jika $\delta(q,a)=(r,b,R)$, mesin membaca $a$ pada keadaan $q$, menulis $b$ di petak kepala, memindahkan kepala satu ke kanan, lalu memasuki keadaan $r$. Transisi ke keadaan berhenti menyelesaikan langkah tersebut; kemudian tidak ada langkah tambahan.

Turing dan Piccinini juga memakai notasi instruksi dengan operasi menulis dan bergerak yang dipisahkan. Dua konvensi dapat saling mensimulasikan melalui sejumlah tetap langkah bantu. Misalnya operasi tulis tanpa gerak dapat dilakukan dengan menulis lalu bergerak kanan ke keadaan bantu, menjaga simbol tetangga dan bergerak kiri kembali ke keadaan tujuan. Sebaliknya satu transisi tulis-dan-gerak dapat dipisahkan menjadi operasi tulis, lalu gerak dengan keadaan bantu.

**Catatan notasi:** satu mesin bukan seluruh kelas mesin Turing. Ia ditentukan oleh tabel transisi berhingga tertentu. Tabel itu mendeskripsikan aturan mesin; mesin biasa tidak otomatis membaca tabelnya sendiri sebagai input. Mesin yang menerima deskripsi mesin lain pada pita dan menirunya adalah mesin universal, dibahas pada bagian B. Ini mengikuti pembedaan antara deskripsi dan eksekusi dalam Piccinini Appendix hlm. 281–282.

### Konfigurasi penuh

Konfigurasi matematika modern:

```math
C=(q,h,T),
```

$q\in Q$ keadaan, $h\in\mathbb Z$ posisi kepala, dan $T:\mathbb Z\to\Gamma$ isi pita. Hanya berhingga banyak posisi dengan $T(j)\ne\sqcup$ pada setiap waktu berhingga jika kondisi awal demikian.

Istilah konfigurasi (Latin *configurare*, membentuk atau menyusun) berarti keadaan lengkap yang dibutuhkan untuk menentukan langkah berikut.

Keadaan $q$ saja tidak cukup. Jika kepala membaca simbol berbeda, transisi dapat berbeda. Bahkan jika keadaan dan simbol sama, isi pita di luar posisi saat ini dapat menentukan perilaku masa depan.

Definisi transisi konfigurasi: bila $\delta(q,T(h))=(r,b,d)$, tentukan $T'$ yang sama dengan $T$ kecuali $T'(h)=b$. Posisi baru $h'=h+1$ bila $d=R$, dan $h'=h-1$ bila $d=L$. Maka $(q,h,T)\vdash(r,h',T')$.

Karena $\delta$ fungsi, setiap konfigurasi nonterminal memiliki satu penerus. Konfigurasi terminal tidak memiliki penerus.

Untuk kata masukan $w=w_1\cdots w_n$, isi awal $T(0),\ldots,T(n-1)$ adalah $w_1,\ldots,w_n$, semua posisi lain blank, kepala di nol, keadaan $q_0$. Jika epsilon, seluruh pita blank.

Tanda $\vdash^*$ menyatakan nol atau lebih langkah.

### Menulis konfigurasi secara ringkas

Karena pita hanya memiliki berhingga banyak simbol bukan blank pada waktu berhingga, kita dapat menuliskan sebagian pita yang cukup memuat seluruh simbol bukan blank serta posisi kepala. Gunakan penanda kurung untuk posisi kepala; bagian lain yang tidak tertulis dipahami blank.

Contoh:

```text
state = scan
... □ 1 0 [1] □ ...
```

Simbol dalam tanda kurung adalah yang diperiksa. Posisi absolut dapat ditambahkan jika perlu, misalnya kepala pada indeks 2. Jika model pita dua arah homogen dan hanya relasi posisi yang relevan, translasi seluruh pita dan kepala tidak mengubah struktur transisi; tetapi definisi formal tetap menyimpan indeks.

**Jejak** atau trace adalah urutan konfigurasi mulai dari awal. Urutan ini dapat berhenti berhingga atau berlanjut tak hingga.

Piccinini memakai *snapshot* sebagai representasi konfigurasi berhingga; definisi komputasi terminal dalam Appendix hlm. 283 membatasi kata itu pada urutan yang berhenti, sedangkan dalam buku utamanya jejak tak hingga juga disebut komputasi. Di sini kita eksplisit membedakan jejak, jejak terminal, dan proses tak berhenti.

### Contoh mesin: cari angka satu pertama

Buat TM yang menerima tepat kata biner yang memuat sedikitnya satu angka satu.

| Keadaan | Baca | Tulis | Gerak | Tujuan |
|---|---|---|---|---|
| scan | 0 | 0 | R | scan |
| scan | 1 | 1 | R | acc |
| scan | □ | □ | R | rej |

Keadaan awal $scan$, dua terminal $acc,rej$.

Untuk input $0010$, jejak:

| Langkah | Keadaan | Kepala | Pita (bagian input) |
|---:|---|---:|---|
| 0 | scan | 0 | [0]010 |
| 1 | scan | 1 | 0[0]10 |
| 2 | scan | 2 | 00[1]0 |
| 3 | acc | 3 | 001[0] |

Perhatikan perbedaan dengan DFA: TM boleh menerima sebelum seluruh input pertama selesai dibaca, karena kondisi penerima adalah memasuki keadaan $acc$, bukan kehabisan masukan. Ini benar untuk bahasa yang mencari keberadaan angka satu: begitu satu ditemukan, jawaban sudah pasti.

Pada input $000$, mesin mencapai blank setelah tiga perpindahan, lalu masuk $rej$. Pada epsilon, kepala langsung membaca blank dan menolak.

Invariant: sebelum setiap konfigurasi scan, semua simbol di sebelah kiri posisi kepala yang telah diperiksa adalah nol. Jika membaca satu, ada saksi. Jika blank setelah seluruh input, tak ada satu. Jumlah posisi yang belum diperiksa hingga akhir input berkurang pada setiap gerak scan biasa, sehingga mesin selalu berhenti.

### Contoh mesin yang tidak berhenti

Jika keadaan $q$ memiliki aturan $\delta(q,a)=(q,a,R)$ bagi seluruh simbol pita termasuk blank, maka mesin berjalan ke kanan selamanya. Setiap langkah sah dan terdefinisi, tetapi tidak mencapai keadaan terminal.

Deterministik bukan berarti pasti berhenti. Ia hanya berarti tidak ada pilihan yang tidak ditentukan pada setiap langkah.

Selain itu, tidak membutuhkan pengulangan konfigurasi untuk berjalan selamanya: pada mesin ini posisi kepala terus bertambah, sehingga konfigurasi absolut berbeda pada tiap langkah.

## PCO06.02 — Perancangan algoritma pada pita

### Rancang pada dua tingkat

Mesin Turing mempunyai instruksi sangat sederhana, tetapi kita dapat menyusun algoritma dengan deskripsi lebih tinggi, kemudian menjelaskan bagaimana setiap langkah tinggi diimplementasikan oleh pilihan keadaan/transisi berhingga.

Misalnya instruksi "bergerak ke blank pertama di kanan" merupakan macro (singkatan langkah berulang). Pada keadaan $scan$, untuk setiap nonblank $a$, tulis ulang $a$, gerak kanan dan tetap scan. Ketika membaca blank, pindah keadaan lain.

Macro bukan operasi ajaib yang berjalan dalam satu langkah. Ia adalah deskripsi rentetan langkah dasar.

Untuk membuktikan algoritma benar, pisahkan:

- **kebenaran parsial:** jika mesin berhenti dengan jawaban, jawaban itu benar, dan pada input yang seharusnya diterima jalur menerima tidak dapat memberi jawab salah;
- **terminasi:** untuk tugas keputusan, tunjukkan mesin berhenti pada semua input;
- **kebenaran total:** gabungan kebenaran parsial dan terminasi memberikan pemutus yang benar.

Gunakan invarian untuk kebenaran dan ukuran penurunan berhingga untuk terminasi. Jangan menyatakan "ulang sampai selesai" tanpa alasan bahwa kondisi selesai akhirnya tercapai.

### Contoh 1: menandai masukan

Tugas fungsi: ubah setiap angka nol pada kata biner menjadi satu, tanpa mengubah angka satu, lalu berhenti.

| Keadaan | Baca | Tulis | Gerak | Tujuan |
|---|---|---|---|---|
| scan | 0 | 1 | R | scan |
| scan | 1 | 1 | R | scan |
| scan | □ | □ | R | acc |

Untuk masukan $0100$, setelah kepala melewati empat simbol, pita berisi $1111$.

Invariant: sebelum setiap langkah scan, semua posisi input yang telah dilalui berisi satu; bagian input belum dilalui masih asli. Transisi pada nol mengganti menjadi satu; pada satu mempertahankan, lalu bergerak kanan. Saat mencapai blank setelah input, seluruh blok telah menjadi satu. Terminasi karena kepala menempuh panjang input sekali.

Jika dipakai sebagai pengenal bahasa, mesin menerima seluruh kata biner. Jika dipakai sebagai mesin fungsi dengan konvensi output pita, mesin menghitung $w\mapsto1^{|w|}$. Jadi fungsi output dan bahasa diterima merupakan dua pertanyaan berbeda tentang mesin.

### Contoh 2: penambahan unary melalui penggabungan blok

Kita gunakan representasi natural $n$ sebagai $1^n$ (termasuk epsilon untuk nol). Dua masukan dipisah tanda $\#$, sehingga pasangan $(a,b)$ diberi input $1^a\#1^b$. Tujuan output $1^{a+b}$ berawal pada posisi nol, semua posisi setelah blok blank.

Input yang bukan bentuk ini ditolak. Validasi dapat memakai DFA dua fase yang disimulasikan pada pita: sebelum separator hanya satu, setelah separator hanya satu, dan tepat satu separator wajib ditemukan.

Algoritma setelah validasi:

- Kembali ke separator $\#$.
- Ubah separator menjadi satu.
- Bergerak ke kanan sampai blank pertama, lalu bergerak satu petak ke kiri.
- Ubah satu terakhir itu menjadi blank, kemudian berhenti.

Sebelum langkah pengubahan, pita $1^a\#1^b$. Sesudah separator menjadi satu, pita memuat $a+b+1$ satu berturut-turut. Menghapus satu terakhir menyisakan tepat $a+b$ satu.

Untuk input $\#$ (pasangan nol, nol), setelah separator menjadi satu hanya satu petak nonblank, lalu dihapus. Output kosong mewakili nol.

Macro "kembali ke separator" setelah validasi dapat dilakukan dari blank kanan dengan scan kiri sampai menemukan $\#$. Setiap fase berjalan melewati blok berhingga, jadi berhenti. Validasi sebelumnya menjamin separator ada. Tanpa validasi, scan ke kiri mencari separator yang tidak ada bisa berjalan selamanya.

Trace pada $11\#111$ (dua tambah tiga):

```text
input asli:   11#111
ubah pagar:   111111
hapus akhir:  11111□
```

Tidak perlu mengegeser seluruh blok $b$ satu-satu; mengubah separator lalu menghapus satu di akhir mempertahankan jumlah total.

### Contoh 3: memutuskan tiga blok sama panjang

Bahasa

```math
L=\{a^nb^nc^n:n\ge0\}
```

bukan CFL, sebagaimana telah dibuktikan. Namun TM dapat mengenalinya dan bahkan memutuskannya.

Gunakan alfabet pita $\{a,b,c,X,Y,Z,\sqcup,\#\}$ dengan $X,Y,Z$ penanda simbol yang sudah digunakan dan $\#$ penanda awal.

Dengan pita dua arah, tempatkan $\#$ pada posisi $-1$ sebelum prosedur utama. Input dimulai di nol; gerakkan kepala kiri ke blank, tulis $\#$, gerak kanan. Semua posisi input berhingga berada di kanannya. Kita tidak memakai simbol $\#$ pada input.

**Validasi format.** Lakukan scan biasa dari kiri ke kanan dan pastikan kata berada di $a^*b^*c^*$. Jika menemui simbol yang salah urutan, tolak. Ini bisa dilakukan dengan kontrol berhingga (fase a, b, c). Jika hasil format sah, kembali ke penanda awal.

**Putaran pencocokan.**

1. Dari awal, cari simbol $a$ belum ditandai. Jika ditemukan, ubah menjadi $X$. Terus scan ke kanan menuju $b$ belum ditandai.
2. Jika tidak ada $b$ yang tersedia sebelum akhir blok $b$, tolak. Jika ada, ubah satu $b$ menjadi $Y$.
3. Cari $c$ belum ditandai ke kanan. Jika tidak ada, tolak; jika ada, ubah menjadi $Z$.
4. Kembali kiri hingga penanda $\#$, lalu mulai putaran berikut.
5. Jika langkah 1 tidak menemukan $a$ yang belum ditandai, periksa apakah masih terdapat $b$ atau $c$ belum ditandai. Jika ada, tolak; jika tidak, terima.

Mengapa pencarian simbol selalu bisa selesai? Setiap scan ke kanan berhenti pada simbol yang dicari atau batas blok/blank kanan yang diketahui. Scan kembali berhenti pada penanda $\#$ yang tetap. Jangan membiarkan macro mencari simbol tertentu tanpa kondisi gagal berbatas.

**Invariant utama.** Setelah $k$ putaran berhasil, tepat $k$ dari tiap jenis asli sudah ditandai. Karena urutan blok telah divalidasi dan penandaan tidak mengubah posisi, pita berbentuk

```math
\#X^k a^{n_a-k}Y^k b^{n_b-k}Z^k c^{n_c-k}
```

selama belum menolak, dengan seluruh eksponen tersisa nonnegatif.

Pada putaran berikut, cari $a,b,c$ paling kiri yang belum ditandai. Jika semua tersedia, masing-masing diganti satu penanda, sehingga invariant untuk $k+1$.

**Terminasi.** Setiap putaran berhasil menandai satu $a$ baru. Ada hanya $n_a$ simbol $a$ pada input. Maka setelah paling banyak $n_a$ putaran berhasil, terjadi penolakan akibat kekurangan suatu jenis atau pemeriksaan habis semua $a$. Tiap putaran sendiri terdiri dari scan berhingga, jadi mesin berhenti.

**Kebenaran.** Jika terima, semua simbol ditandai dan jumlah tiap jenis sama karena tiga penanda bertambah bersama. Format sudah diperiksa, jadi masukan $a^nb^nc^n$.

Sebaliknya bila masukan $a^nb^nc^n$, selama $k<n$ masing-masing simbol tersisa masih tersedia. Semua $n$ putaran berhasil lalu tidak ada sisa. Mesin menerima.

Contoh $aabbcc$:

```text
# a a b b c c   awal
# X a Y b Z c   sesudah putaran 1
# X X Y Y Z Z   sesudah putaran 2
terima: tidak ada a, b, c belum ditandai
```

Untuk $aabbc$, putaran kedua menemukan $a$ dan $b$ tersisa namun tidak ada $c$, sehingga menolak.

Algoritma ini hampir sama dengan contoh TM pada MIT Lecture 5 hlm. 9, tetapi deskripsi penanda awal, fase validasi, invariant, serta terminasi dijabarkan ulang agar dapat diaudit.

### Contoh 4: mencocokkan salinan kata

Bahasa $\{w\#w:w\in\{0,1\}^*\}$ memerlukan pencocokan kedua blok dalam urutan sama, bukan terbalik.

Rancang TM dengan penanda $X_0,X_1$ untuk bit yang sudah diproses pada blok kiri dan $Y_0,Y_1$ untuk blok kanan.

Validasi tepat satu separator dan hanya bit di kiri/kanan. Pada tiap putaran, cari bit pertama belum ditandai di kiri, simpan jenisnya (nol/satu) dalam keadaan berhingga, tandai bit itu, lalu scan ke kanan melewati separator untuk menemukan bit pertama belum ditandai di kanan. Jika jenis tidak sama atau tidak tersedia, tolak. Tandai bit pasangan dan kembali ke awal. Setelah kiri habis, pastikan tidak ada bit kanan tersisa; kemudian terima.

Invariant: setelah $k$ putaran, $k$ bit pertama kedua blok ditandai dan pasangan bit yang sudah ditandai sama. Terminasi: setiap putaran menandai satu bit kiri baru. Jika terima, blok sama panjang dan semua posisi cocok. Jika blok sama, tiap putaran menemukan bit pasangan yang benar dan proses menerima.

Pita mendukung kunjungan berulang ke blok yang sama, sehingga dapat menyandingkan posisi awal dengan awal, berbeda dengan tumpukan LIFO.

## PCO06.03 — Pengenal, pemutus dan fungsi parsial

### Tiga hasil yang mungkin

Untuk DTM dengan keadaan terminal terpisah, perilaku pada input adalah salah satu dari:

1. Mencapai $q_{\mathrm{acc}}$ dalam waktu berhingga.
2. Mencapai $q_{\mathrm{rej}}$ dalam waktu berhingga.
3. Tidak pernah mencapai kedua keadaan (berjalan tak hingga).

Bahasa yang dikenali mesin adalah

```math
L(M)=\{w\in\Sigma^*:M\text{ menerima }w\}.
```

Jika $w$ tidak dalam bahasa, mesin tidak menerima. Ia mungkin secara eksplisit menolak, atau mungkin tidak pernah berhenti. Kedua hasil berarti kata bukan anggota bahasa yang dikenali, tetapi berbeda secara operasional.

**Pengenal** (recognizer) untuk $L$: sebuah TM yang menerima tepat anggota $L$. Pada anggota, ia harus menerima dalam waktu berhingga. Pada bukan anggota, boleh menolak atau berjalan selamanya.

**Pemutus** (decider) untuk $L$: pengenal yang berhenti pada setiap kata; menerima anggota dan menolak bukan anggota.

Istilah keputusan mengacu pada masalah jawab ya/tidak. Sebuah bahasa Turing-decidable jika ada pemutus; Turing-recognizable jika ada pengenal. Setiap bahasa decidable otomatis recognizable, tetapi arah balik tidak benar (pembuktian contoh formal dibahas Bab 7).

### Mengapa timeout bukan pemutus?

Jika menjalankan sebuah pengenal selama batas waktu tertentu dan belum menerima, kita mungkin ingin menyimpulkan kata tidak termasuk bahasa.

Tetapi sebuah pengenal dapat membutuhkan lebih banyak langkah untuk sebuah anggota yang sulit. Tidak menerima sampai waktu $t$ belum berarti tidak akan menerima.

Jika terbukti ada fungsi batas langkah yang dapat dihitung $B(w)$ sehingga setiap masukan yang akan diterima pasti diterima dalam paling banyak $B(w)$ langkah, kita dapat menyimulasikan pengenal selama batas tersebut dan menolak bila belum menerima. Itu menghasilkan pemutus.

Tanpa bukti batas itu, timeout hanya heuristik, bukan metode keputusan yang benar untuk seluruh domain.

Kita akan mempelajari mengapa tidak ada prosedur universal sederhana untuk mengetahui apakah mesin sembarang akan berhenti.

### Fungsi parsial

Sekarang kita bukan hanya ingin menjawab ya/tidak, melainkan menghitung output.

Tentukan konvensi output yang jelas: misalnya setelah mesin berhenti sukses, pita memiliki blok string keluaran pada bagian tertentu. Masukan dan keluaran dapat dipandang sebagai kata atas alfabet masing-masing.

Sebuah mesin menghitung fungsi parsial $f:\Sigma^*\rightharpoonup\Delta^*$ jika untuk setiap input $w$ dalam domain $f$, mesin berhenti sukses dengan output $f(w)$; untuk setiap input di luar domain, mesin tidak menghasilkan output sukses yang terdefinisi (dalam konvensi fungsi parsial murni, ia berjalan tak hingga). Simbol panah parsial berarti domain aktual boleh berupa subset dari $\Sigma^*$.

Fungsi disebut total bila terdefinisi untuk setiap input dalam domain pembicaraan yang ditetapkan.

Istilah *parsial* berasal dari Latin *partialis*, sebagian. Kata "tidak terdefinisi" bukan otomatis nilai nol, false, atau string kosong; ia berarti fungsi tidak mempunyai pasangan output bagi input tersebut.

**Contoh.** Untuk natural dalam representasi unary, fungsi pendahulu parsial

```math
f(n)=n-1\quad\text{jika }n\ge1
```

tidak terdefinisi pada nol. Mesin dapat menghapus satu simbol dari blok nonkosong dan berhenti; pada epsilon, masuk loop tanpa output sukses.

Fungsi pendahulu total terpotong berbeda:

```math
g(n)=\max(n-1,0).
```

Pada nol, hasilnya nol dan mesin berhenti. Jadi $f$ dan $g$ tidak sama sebagai fungsi parsial, walaupun nilainya sama pada setiap $n\ge1$.

### Fungsi karakteristik dan pemutus

Untuk sebuah bahasa $L\subseteq\Sigma^*$, definisikan fungsi karakteristik total

```math
\chi_L(w)=
\begin{cases}
1,&w\in L,\\
0,&w\notin L.
\end{cases}
```

Bahasa $L$ decidable jika dan hanya jika fungsi karakteristiknya Turing-computable sebagai fungsi total.

Jika ada pemutus, jalankan dan keluarkan 1 ketika menerima, 0 ketika menolak. Karena mesin selalu berhenti, fungsi total dihitung.

Sebaliknya, jika TM menghitung $\chi_L$ total, jalankan pada $w$, baca output bit, dan pilih menerima untuk satu atau menolak untuk nol. Karena output selalu ada dan benar, mesin pemutus.

Fungsi semikarakteristik parsial

```math
\eta_L(w)=
\begin{cases}
1,&w\in L,\\
\text{tak terdefinisi},&w\notin L
\end{cases}
```

computable tepat jika $L$ recognizable. Jika ada pengenal, ubah penolakan eksplisit menjadi loop sebelum keluaran sukses; penerimaan memberi 1. Sebaliknya mesin fungsi parsial tersebut dijalankan, dan jika berhenti dengan output 1, terima. Untuk bukan anggota, tidak berhenti sukses, sehingga tidak menerima.

Dengan demikian daya keputusan total dan daya pengenalan parsial berhubungan langsung tetapi tidak identik.

### Potensial tak berbatas bukan persediaan fisik tak hingga

Pita Turing didefinisikan tanpa batas tetap pada jumlah petak yang dapat dikunjungi. Setiap perhitungan berhingga hanya menyentuh berhingga banyak petak karena kepala bergerak satu posisi per langkah.

Dalam dunia nyata, memori dan waktu terbatas. Model ini adalah idealisasi untuk mempelajari kemampuan prosedur jika tersedia sebanyak sumber daya berhingga yang diperlukan bagi setiap masukan, tanpa batas maksimum seragam yang ditetapkan di muka.

Daya Turing-computable bukan jaminan komputasi praktis. Bahkan jika suatu fungsi computable, perhitungan mungkin memakan waktu atau ruang lebih besar dari sumber daya yang dapat diberikan perangkat tertentu.

Ini sejalan dengan pemisahan model matematis, prosedur efektif dan implementasi fisik yang ditekankan Piccinini. Pembatasan sumber daya akan dipelajari pada kompleksitas; kebenaran model di sini tidak mengklaim bahwa dunia menyediakan pita fisik tak hingga.

## PCO06.04 — Variasi pita dan simulasi model

### Kesetaraan berarti mempertahankan hasil

Dua model komputasi disebut ekuivalen dalam daya komputasi jika setiap prosedur dalam salah satu dapat ditiru di model lain dengan hasil yang sama (dan sebaliknya), sesuai konsep fungsi atau pengenalan bahasa yang sedang dibahas.

Kesetaraan daya tidak berarti jumlah langkah, jumlah keadaan, atau kebutuhan penyimpanan persis sama.

Untuk membuktikan kesetaraan, kita biasanya membuat pengodean konfigurasi model asal pada model target. Lalu tunjukkan satu langkah model asal dapat disimulasikan dengan sejumlah **berhingga** langkah target yang berakhir pada pengodean konfigurasi berikutnya.

Invariant simulasi: sesudah setiap langkah virtual selesai, representasi target tepat menggambarkan konfigurasi asal pada langkah tersebut.

Jika model asal berhenti, target juga berhenti dengan hasil yang diterjemahkan. Jika model asal terus berjalan, target menyelesaikan setiap langkah virtual secara berhingga dan tidak mengeluarkan hasil terminal tambahan. Jika salah satu simulator bisa terjebak di tengah satu langkah virtual, pembuktian simulasi belum lengkap.

### Pita satu arah versus dua arah

Beberapa definisi menggunakan pita $\mathbb N$ berawal pada posisi nol, sementara lainnya menggunakan $\mathbb Z$ dua arah.

Pita dua arah dapat meniru pita satu arah dengan penanda batas kiri yang tidak dihapus. Bila transisi mesin satu arah di batas kiri mengatur kepala tetap, simulasi dua arah menjaga aturan tersebut (gunakan operasi stay atau macro tetap). Jadi model dua arah setidaknya sekuat model satu arah.

Untuk arah sebaliknya, simpan pita dua arah dalam pita satu arah dengan dua jalur pada setiap petak.

Pada posisi $k\ge0$, jalur pertama menyimpan simbol posisi virtual $k$, jalur kedua simbol posisi virtual $-k-1$. Maka

```math
k\mapsto(+\text{ track},k),\qquad
-k-1\mapsto(-\text{ track},k).
```

Simbol fisik adalah pasangan simbol kedua jalur, sehingga alfabet target tetap berhingga. Keadaan kontrol menyimpan jalur virtual yang sedang diperiksa.

Jika kepala virtual berada pada posisi $j\ge0$, gerak ke kanan menaikkan indeks fisik. Gerak ke kiri menurunkan indeks fisik saat $j>0$, dan pada $j=0$ menukar jalur menjadi minus pada indeks yang sama (posisi virtual $-1$).

Jika kepala virtual berada pada $j=-k-1$, gerak kiri menaikkan $k$; gerak kanan menurunkan $k$ ketika $k>0$, dan pada $k=0$ menukar jalur menjadi plus pada indeks yang sama (posisi virtual nol).

Penanda awal pita fisik memungkinkan kontrol mengenali $k=0$. Perpindahan jalur tanpa gerak dapat ditiru dengan macro tetap jika model target hanya mengizinkan kiri/kanan.

Untuk menulis simbol virtual, ubah hanya komponen pasangan yang sesuai jalur, pertahankan komponen lain. Untuk membaca, ambil komponen sesuai jalur.

Maka setiap langkah virtual dipetakan ke beberapa langkah fisik berhingga, dan invariant pasangan jalur terjaga. Kedua model sama daya komputasinya.

### Banyak pita menjadi satu pita

Mesin Turing $k$-pita memiliki $k$ kepala dan $k$ isi pita, dengan $k$ bilangan tetap berhingga. Di setiap langkah, mesin membaca tuple dari $k$ simbol, menulis tuple baru dan memindahkan tiap kepala sesuai arah yang ditentukan kontrol.

Model satu pita adalah kasus khusus $k=1$. Untuk menunjukkan satu pita setara dengan banyak pita, kita harus menyimulasikan beberapa isi pita serta kepala di satu pita.

Pilih versi pita satu arah dengan penanda awal. Pada pita simulator, simpan blok-blok:

```text
# encoded-tape-1 # encoded-tape-2 # ... # encoded-tape-k #
```

Setiap blok hanya memuat bagian berhingga yang relevan, termasuk petak yang ditandai kepala virtual. Gunakan versi bertanda dari simbol alfabet untuk menunjukkan kepala. Separator $\#$ berbeda dari blank dan simbol virtual. Jika sebuah pita virtual blank, bloknya tetap memiliki setidaknya satu petak blank virtual bertanda kepala.

Simulator menyimpan keadaan virtual dalam kontrol internal.

**Satu langkah virtual:**

1. Scan seluruh blok untuk membaca simbol bertanda kepala pada masing-masing pita. Simpan tuple simbol dalam keadaan kontrol (karena $k$ tetap dan alfabet berhingga, hanya ada berhingga banyak tuple).
2. Gunakan tabel transisi virtual untuk menentukan keadaan baru, simbol baru tiap pita, arah gerak kepala tiap pita.
3. Scan kembali untuk menulis simbol pada posisi kepala lama dan menggeser penanda kepala satu petak dalam setiap blok.
4. Jika kepala virtual bergerak keluar bagian blok yang disimpan, perluas blok dengan satu blank virtual. Untuk menyisipkan petak, geser bagian encoding di sebelah kanan separator (satu posisi) dengan scan sampai batas akhir dan geser mundur dari kanan ke kiri agar simbol belum tertimpa.
5. Kembali ke awal encoding, simpan keadaan virtual baru, dan mulai langkah berikutnya.

Untuk memastikan penanda kepala tidak diproses dua kali dalam satu langkah, simulator dapat memakai dua versi tanda: kepala lama dan kepala baru. Setelah seluruh pembaruan, lakukan scan terakhir yang mengubah tanda baru menjadi tanda lama. Atau perbarui satu blok pada satu waktu dan tandai batas fase.

Semua scan dan pergeseran berlangsung pada encoding berhingga, sehingga setiap langkah simulasi selesai.

Invariant: pada awal setiap langkah virtual, seluruh blok tepat mewakili isi relevan setiap pita, dengan tepat satu penanda kepala virtual per blok, dan keadaan virtual tersimpan pada kontrol internal. Algoritma membaca tuple sesuai invariant, melakukan pembaruan sesuai tabel, memperluas representasi apabila perlu dan tidak mengubah simbol virtual lain. Maka invariant berlaku pada langkah berikut.

Jika mesin virtual menerima atau menolak, simulator melakukan keputusan sama. Jika menghitung fungsi, keluaran dapat didekodekan dari blok output yang telah ditetapkan. Tabel dan prosedur semuanya berhingga karena jumlah pita tetap.

### Biaya simulasi

Kesetaraan kemampuan tidak berarti efisiensi sama. Misalkan setelah $t$ langkah virtual, masing-masing kepala hanya dapat bergerak paling jauh $t$ posisi dari awal dan isi asli masukan panjang $n$. Panjang setiap blok yang dibutuhkan dibatasi oleh konstanta kali $n+t$ (untuk jumlah pita tetap, sebagian pita awalnya blank).

Scan dan pergeseran untuk satu langkah dapat dilakukan dalam jumlah langkah sebanding dengan panjang encoding, jika jumlah blok dan penyisipan per langkah dibatasi konstanta. Maka suatu simulasi sederhana dari $t$ langkah dapat membutuhkan total orde $t(n+t)$ langkah, ditambah pengodean awal. Ini batas atas kasar untuk konstruksi tertentu, bukan batas bawah optimal dan bukan waktu dinding aktual.

Jika $t\ge n$, bentuk ini orde $t^2$. Kita akan mempelajari model biaya dan perbedaan efisiensi lebih lanjut, bukan sekarang.

### Kemungkinan variasi lainnya

**Stay move.** Jika sebuah model mengizinkan kepala tidak bergerak ($S$), sedangkan model lain hanya $L,R$, tiru stay dengan menulis lalu bergerak kanan dalam keadaan bantu, kemudian pertahankan simbol tetangga dan bergerak kiri menuju keadaan tujuan. Pada pita satu arah, gerak kanan selalu tersedia. Bila target mempunyai gerak stay, jelas dapat meniru model kiri/kanan.

**Alfabet pita yang berbeda.** Alfabet virtual berhingga dapat dikodekan dalam blok bit panjang tetap $b$ dengan $2^b$ cukup untuk semua simbol serta tanda tambahan. Simpan posisi kepala di awal blok (atau dengan penanda batas blok). Untuk tiap langkah virtual, baca blok lengkap ke kontrol berhingga, tulis kode baru, lalu gerak ke blok kiri/kanan yang bersebelahan. Setiap langkah membutuhkan sejumlah langkah berhingga yang bergantung pada $b$, bukan panjang input. Jika membutuhkan penanda awal/blank fisik yang berbeda dari bit, tambahkan simbol administratif yang tetap berhingga. Tujuannya kesetaraan daya, bukan klaim semua variasi alfabet minimum sudah dibuktikan.

**Pita kosong yang dapat bertambah.** Pada representasi berhingga, area di luar blok yang telah dikunjungi dipahami blank. Saat perlu petak baru, simulator menambahkan kode blank. Ini mewakili pita potensial tak berbatas, bukan menyimpan tak hingga banyak simbol blank secara eksplisit.

### Dua tumpukan dapat menyimulasikan pita

Satu tumpukan tidak dapat langsung mengakses petak di bawah puncak. Namun dua tumpukan dapat menyimpan bagian kiri dan kanan kepala sebuah pita.

Konvensi: tumpukan kiri menyimpan petak-petak di kiri kepala, petak terdekat pada puncak. Tumpukan kanan menyimpan petak-petak di kanan kepala, petak terdekat pada puncak. Simbol petak tepat di bawah kepala dan keadaan mesin disimpan dalam kontrol berhingga.

Setelah menulis simbol baru $b$ di petak saat ini:

- Gerak kanan: push $b$ ke tumpukan kiri, lalu pop simbol teratas tumpukan kanan menjadi simbol kepala baru; jika tumpukan kanan kosong, kepala baru membaca blank.
- Gerak kiri: push $b$ ke tumpukan kanan, lalu pop simbol teratas tumpukan kiri menjadi simbol kepala baru; bila kosong, blank.

Dengan invariant dua tumpukan sebagai dua sisi pita, setiap gerak benar. Sebaliknya mesin Turing banyak pita dapat meniru dua tumpukan dengan pita terpisah dan kepala di puncak; setiap push/pop melibatkan perubahan posisi dan simbol pada bagian atas yang tersimpan. Maka model dua tumpukan memiliki daya komputasi mesin Turing.

Pernyataan ini tidak bertentangan dengan non-CFL contoh sebelumnya, karena PDA standar memakai **satu** tumpukan.

**Peta sumber.** MIT L5 hlm. 8–11 model, contoh tiga blok, pengenal/pemutus; L6 hlm. 2–3 simulasi multitape, hlm. 8–9 deskripsi tingkat tinggi. Turing §§1–3 hlm. 231–234 ide kondisi internal berhingga, pita, simbol dan contoh tabel. Piccinini Appendix §2.3 hlm. 281–283 pembedaan deskripsi, snapshot dan fungsi hasil. Simulasi jalur terlipat, alfabet blok, biaya sederhana dan dua tumpukan di sini diperluas sebagai pembuktian mandiri. Teori fungsi rekursif serta pengodean Gödel dibahas terpisah pada unit lanjutan.

## Latihan bertahap

### A — Model dan konfigurasi (1–12)

1. Sebutkan tujuh komponen DTM untuk keputusan bahasa.
2. Mengapa blank harus dibedakan dari simbol input?
3. Jika $\delta(q,0)=(r,1,L)$ dan kepala di indeks 3 membaca nol, tulis perubahan konfigurasi.
4. Mengapa satu keadaan kontrol tidak cukup menentukan seluruh konfigurasi?
5. Tulis konfigurasi awal input $101$ dengan indeks kepala.
6. Tulis konfigurasi awal epsilon.
7. Untuk TM pencari angka satu, tulis jejak input $010$ hingga berhenti.
8. Untuk mesin yang sama, berapa langkah sampai menolak $0000$?
9. Buat TM yang menerima bila simbol pertama input adalah satu, dan menolak selain itu.
10. Beri contoh TM deterministik yang tidak pernah berhenti.
11. Jelaskan mengapa posisi kepala yang terus bergerak kanan dapat mencegah pengulangan konfigurasi.
12. Mengapa mesin Turing biasa yang diberi fungsi transisi tidak sama konsep dengan mesin universal yang membaca program di pita?

### B — Algoritma dan invarian (13–27)

13. Buat aturan TM yang mengganti setiap angka satu menjadi nol dan mempertahankan nol, lalu berhenti pada blank kanan.
14. Tentukan output mesin soal 13 untuk input $1101$.
15. Untuk mesin pengubah semua nol menjadi satu, tulis invariant selama scan.
16. Berapa langkah pengubahan simbol dan perpindahan terminal pada input panjang tujuh?
17. Buat macro scan ke kanan sampai melihat tanda $\#$ dengan penolakan jika blank muncul lebih dahulu.
18. Mengapa scan tanpa kondisi blank dapat berjalan selamanya saat tanda $\#$ tidak ada?
19. Pada proses penjumlahan unary, tunjukkan jejak ringkas $1\#1111$.
20. Ulangi soal 19 untuk input $\#1$.
21. Apa output penjumlahan unary jika input $\#$?
22. Jika input unary $11\#1\#1$, apakah validasi menerima? Jelaskan.
23. Pada mesin tiga blok, tampilkan pita sesudah setiap putaran untuk $aaabbbccc$.
24. Pada mesin yang sama, mengapa $aabcc$ ditolak?
25. Pada mesin tiga blok, mengapa $abacbc$ ditolak bahkan sebelum putaran pencocokan?
26. Buat deskripsi TM yang memutuskan $\{a^nb^{2n}:n\ge0\}$ melalui penandaan.
27. Untuk bahasa $\{w\#w\}$, jelaskan putaran pertama yang menemukan kegagalan pada input $010\#011$.

### C — Pengenal, pemutus, dan fungsi (28–38)

28. Apakah setiap pemutus merupakan pengenal? Mengapa?
29. Apa tiga perilaku memungkinkan pada input pengenal?
30. Apakah pengenal yang menolak semua kata dalam bahasa sebenarnya adalah pengenal bahasa itu? Jelaskan definisi.
31. Berikan TM yang mengenali bahasa kosong tetapi tidak berhenti pada input mana pun.
32. Berikan TM pemutus bahasa kosong.
33. Mengapa timeout 100 langkah tidak selalu berarti input bukan anggota bahasa?
34. Jika pengenal selalu menerima anggota dalam paling banyak $2n+5$ langkah untuk kata panjang $n$, jelaskan cara menjadi pemutus.
35. Jelaskan perbedaan fungsi parsial $f(n)=n-1$ untuk $n\ge1$ dengan fungsi terpotong total $g(n)=\max(n-1,0)$.
36. Berikan fungsi karakteristik bahasa kata biner dengan panjang genap.
37. Buktikan jika bahasa decidable, fungsi karakteristik computable total.
38. Buktikan jika fungsi semikarakteristik parsial suatu bahasa computable, bahasa tersebut recognizable.

### D — Variasi dan simulasi (39–50)

39. Dalam simulasi pita dua arah pada satu arah, tentukan jalur serta indeks fisik posisi virtual 5 dan $-4$.
40. Dalam model lipatan jalur, bagaimana gerak dari virtual nol satu ke kiri?
41. Bagaimana gerak dari virtual $-1$ satu ke kanan?
42. Mengapa tuple simbol yang dibaca oleh mesin tiga pita dapat disimpan di kontrol berhingga?
43. Dalam encoding banyak pita, mengapa setiap kepala virtual perlu tanda yang khusus?
44. Jelaskan cara memperluas blok pita virtual ketika kepala melewati bagian akhir yang tersimpan.
45. Mengapa simulator banyak pita harus membedakan penanda kepala lama dan baru (atau menyediakan fase ekuivalen)?
46. Jika alfabet virtual memiliki lima simbol, berapa panjang bit minimum untuk mengodekan tiap simbol sebagai blok tetap (tanpa penanda tambahan)?
47. Tiru transisi stay yang menulis simbol $b$ dan berpindah keadaan $r$ dengan model yang hanya kiri/kanan.
48. Dalam simulasi menggunakan dua tumpukan, tumpukan kiri dari puncak adalah $ab$, kanan dari puncak $cd$, simbol kepala $x$. Jika mesin menulis $y$ dan bergerak kanan, berikan konfigurasi kepala dan tumpukan baru.
49. Jika pada soal 48 mesin menulis $y$ dan bergerak kiri, berikan hasilnya.
50. Jelaskan mengapa kesetaraan multitape dan single-tape tidak membuktikan biaya langkahnya sama.

## Pembahasan latihan

### A

1. $Q,\Sigma,\Gamma,\delta,q_0,q_{\mathrm{acc}},q_{\mathrm{rej}}$: himpunan keadaan, alfabet input, alfabet pita, fungsi transisi, keadaan awal, keadaan penerima dan penolak.
2. Blank menandakan petak yang tidak berisi simbol input dan dapat membantu mengenali batas blok input. Jika blank termasuk alfabet input tanpa konvensi encoding lain, deretan blank masukan dapat tidak dibedakan dari daerah kosong di luar masukan. Definisi standar memisahkannya.
3. Keadaan berpindah $q\to r$, posisi tiga ditulis satu mengganti nol, posisi kepala menjadi dua, dan isi semua posisi lain tetap.
4. Langkah berikut bergantung pada simbol di bawah kepala, dan konfigurasi masa depan bergantung pada isi pita serta posisi kepala. Keadaan kontrol sama tidak menjamin konfigurasi sama.
5. Keadaan $q_0$, kepala $h=0$, $T(0)=1$, $T(1)=0$, $T(2)=1$, seluruh posisi lain blank.
6. Keadaan $q_0$, kepala nol, seluruh pita blank.
7. Langkah 0 scan di posisi nol membaca nol, lalu posisi satu. Langkah berikut membaca satu, mempertahankannya, bergerak kanan ke posisi dua dan masuk acc. Diterima dalam dua langkah.
8. Scan empat nol dalam empat langkah, lalu membaca blank dan masuk rej pada langkah kelima.
9. Dari awal pada satu: pertahankan simbol, gerak kanan, menuju acc. Pada nol atau blank: pertahankan simbol, gerak kanan, menuju rej. Keputusan ditentukan oleh simbol pertama, jadi satu langkah cukup.
10. Satu keadaan kerja $q$ dengan $\delta(q,a)=(q,a,R)$ untuk seluruh simbol, termasuk blank; terminal tidak pernah dicapai. Ia berjalan ke kanan selamanya.
11. Konfigurasi penuh menyimpan posisi absolut kepala. Walaupun keadaan dan isi pita tetap, $h$ berbeda tiap langkah. Tidak ada konfigurasi penuh yang berulang.
12. Tabel transisi menentukan perilaku mesin biasa dari luar (deskripsi formal). Mesin universal menerima kode mesin lain sebagai data dan menginterpretasikan kode itu untuk menyimulasikan perilaku yang dideskripsikan. Tabel sendiri belum merupakan kode yang dibaca mesin biasa pada pita.

### B

13. Pada keadaan scan, jika baca satu tulis nol dan gerak R tetap scan; jika baca nol, tulis nol gerak R tetap scan; bila blank pertahankan blank, gerak R dan masuk acc.
14. $0000$.
15. Sebelum setiap langkah scan, semua posisi input yang telah dilalui berisi satu, dan posisi belum dilalui masih berisi simbol asli. Basis belum ada posisi dilalui; setiap langkah mengganti/menjaga simbol saat ini menjadi satu lalu bergerak kanan.
16. Tujuh langkah menulis/mempertahankan satu dan maju pada tujuh simbol input, ditambah satu langkah pada blank menuju terminal. Total delapan.
17. Buat keadaan scan. Bila membaca $\#$, pindah keadaan sukses (gerakkan kepala sesuai konvensi macro). Bila membaca blank sebelum itu, pindah rej. Untuk simbol lain, pertahankan dan gerak R tetap scan.
18. Daerah setelah input terdiri dari blank tanpa batas ke kanan. Jika aturan scan terus ke kanan pada blank dan tidak ada $\#$, kondisi sukses tidak pernah dicapai.
19. $1\#1111\to111111$ setelah separator menjadi satu, kemudian hapus satu terakhir $\to11111$, representasi lima.
20. $\#1\to11\to1$, representasi satu.
21. $\#\to1\to\varepsilon$, representasi nol.
22. Ditolak. Format mengizinkan tepat satu separator; kedua $\#$ melanggar validasi.
23. Mulai $\#aaabbbccc$. Putaran 1: $\#XaaYbbZcc$. Putaran 2: $\#XXaYYbZZc$. Putaran 3: $\#XXXYYYZZZ$. Semua selesai dan jumlah tiap jenis sama, terima.
24. Setelah putaran pertama pita $\#XaYZc$. Putaran kedua menemukan satu $a$ tersisa tetapi tidak ada $b$ belum ditandai; pencarian gagal dan mesin menolak.
25. Format $a^*b^*c^*$ dilarang kembali membaca $a$ setelah $b$. Input memiliki $a$ ketiga setelah $b$ kedua, sehingga gagal validasi.
26. Validasi bentuk $a^*b^*$. Setiap putaran tandai satu $a$ belum ditandai, kemudian cari dua $b$ belum ditandai dan tandai keduanya; jika kurang, tolak. Kembali ke penanda awal. Ketika semua $a$ habis, periksa tidak ada $b$ tersisa. Invariant setelah $k$ putaran adalah $k$ huruf $a$ dan $2k$ huruf $b$ tertandai. Putaran berhingga karena jumlah $a$ menurun. Terima tepat bila jumlah $b$ dua kali $a$ dan format sah.
27. Putaran pertama mencocokkan nol kiri dengan nol kanan, berhasil. Putaran kedua mencocokkan satu dengan satu, berhasil. Putaran ketiga menemukan nol kiri tetapi bit kanan satu, sehingga menolak.

### C

28. Ya. Pemutus menerima tepat anggota dan menolak bukan anggota; syarat pengenal hanya meminta penerimaan tepat anggota, boleh juga menolak bukan anggota.
29. Menerima berhingga, menolak berhingga, atau berjalan tanpa pernah masuk terminal.
30. Tidak, kecuali bahasa tersebut kosong. Pengenal harus menerima **setiap** anggota bahasa dalam waktu berhingga. Menolak suatu anggota melanggar definisi.
31. Mesin yang bergerak kanan selamanya pada semua input tidak menerima kata apa pun, sehingga bahasa dikenali kosong, tetapi tidak pernah berhenti.
32. Dari awal, untuk setiap simbol, langsung menuju $q_{\mathrm{rej}}$ (dengan tulis/gerak sesuai definisi). Mesin menolak seluruh kata dan selalu berhenti.
33. Sebuah masukan anggota dapat memerlukan 101 atau lebih langkah untuk penerimaan. Tanpa bukti batas yang berlaku, kegagalan menerima dalam 100 langkah tidak menentukan keanggotaan.
34. Hitung panjang input $n$, lalu jalankan simulasi pengenal selama $2n+5$ langkah. Jika menerima, terima; jika belum menerima sampai batas, tolak. Karena setiap anggota pasti menerima dalam batas, tidak ada anggota yang keliru ditolak. Bukan anggota tidak pernah diterima, sehingga keputusan benar. Proses selalu berhingga.
35. Pada $n\ge1$ keduanya bernilai $n-1$. Pada nol, fungsi parsial tidak mempunyai output terdefinisi, sedangkan fungsi total memberi nol. Perbedaan domain adalah perbedaan fungsi.
36. $\chi_L(w)=1$ jika $|w|\bmod2=0$ dan nol bila ganjil. Epsilon memberi satu karena panjang nol genap.
37. Jalankan pemutus. Bila menerima, tulis keluaran 1, bila menolak tulis 0. Pemutus selalu berhenti dan keputusan benar, sehingga fungsi karakteristik total dihitung.
38. Jalankan mesin fungsi semikarakteristik pada input. Jika ia berhenti menghasilkan 1, terima. Pada anggota, output 1 terjamin dalam waktu berhingga; pada bukan anggota, fungsi tidak terdefinisi dan tidak ada keluaran sukses, sehingga tidak pernah menerima. Ini tepat pengenal.

### D

39. Posisi 5 pada jalur plus indeks lima. Posisi $-4=-3-1$ pada jalur minus indeks tiga.
40. Virtual nol adalah plus indeks nol. Gerak kiri mengubah posisi menjadi virtual $-1$, yakni minus indeks nol; indeks fisik tetap, jalur bertukar.
41. Dari minus indeks nol, gerak kanan menuju plus indeks nol, virtual nol.
42. Bila alfabet berhingga berukuran $m$, tuple tiga simbol memiliki $m^3$ kemungkinan, jumlah berhingga. Kita dapat menyediakan keadaan kontrol yang mengodekan tuple mana yang sedang tersimpan.
43. Isi pita saja tidak menunjukkan posisi yang sedang dibaca. Setiap blok harus menentukan tepat satu kepala agar simulator mengetahui simbol yang dipindai dan posisi yang diperbarui.
44. Cari separator akhir blok, perluas dengan simbol blank virtual. Jika blok lain berada sesudahnya, geser representasi di sebelah kanan satu petak ke kanan, dengan urutan pergeseran dari akhir ke awal supaya data lama tidak tertimpa. Tempatkan penanda kepala pada petak baru.
45. Jika penanda yang baru dipindahkan dianggap kepala lama pada scan yang sama, mesin dapat melakukan pembaruan virtual dua kali. Tanda fase memisahkan kepala sebelum langkah dari kepala sesudah langkah; setelah pembaruan selesai, ubah semua tanda baru menjadi tanda lama untuk langkah berikutnya.
46. Tiga bit karena $2^2=4<5\le8=2^3$.
47. Ganti simbol saat ini dengan $b$, bergerak kanan ke keadaan bantu $h$. Untuk setiap simbol di petak tetangga, pertahankan simbol itu, bergerak kiri dan masuk $r$. Kepala kembali posisi asal dengan simbol $b$ tertulis.
48. Push $y$ di atas tumpukan kiri: $yab$. Pop puncak kanan $c$ menjadi simbol kepala, sisa kanan $d$. Hasil kiri $yab$, kepala $c$, kanan $d$.
49. Push $y$ pada tumpukan kanan: $ycd$. Pop $a$ dari kiri menjadi kepala, sisa kiri $b$. Hasil kiri $b$, kepala $a$, kanan $ycd$.
50. Simulasi satu langkah multitape dapat memerlukan scan dan perluasan encoding panjang, sehingga beberapa atau banyak langkah single-tape. Kesetaraan hanya menjamin jumlah langkah berhingga dan hasil setara, bukan kesamaan biaya.

## Evaluasi penguasaan

Masing-masing 4 poin, total 40. Sasaran 32.

1. Definisikan konfigurasi penuh DTM dua arah dengan pita sebagai fungsi. Turunkan perubahan isi pita, kepala, dan keadaan dari satu transisi.
2. Rancang TM yang memutuskan kata biner yang tidak memiliki nol (epsilon boleh). Beri tabel lengkap, invariant, dan bukti terminasi.
3. Rancang TM fungsi penggandaan unary: input $1^n$, output $1^{2n}$. Gunakan penanda dan separator, jelaskan algoritma serta invariant.
4. Rancang TM yang memutuskan $\{a^nb^nc^{2n}:n\ge0\}$. Beri validasi, langkah putaran, invariant, terminasi dan kedua arah kebenaran.
5. Buktikan bahwa bahasa decidable tepat ketika fungsi karakteristiknya computable total.
6. Buktikan bahwa jika pengenal bahasa punya batas waktu computable bagi seluruh anggota, bahasa menjadi decidable (nyatakan asumsi yang tepat).
7. Simulasikan pita virtual dua arah dengan pita satu arah memakai dua jalur. Buktikan bahwa semua empat kasus gerak mempertahankan posisi virtual.
8. Buktikan secara konstruktif bahwa mesin deterministik dengan $k$ pita tetap berhingga dapat disimulasikan satu pita, dengan invariant representasi.
9. Mesin dua pita memakai satu pita input dan satu pita kerja, masing-masing satu kepala. Mengapa simulasi single-tape untuk satu langkah virtual dapat memerlukan lebih dari satu langkah? Jelaskan pergeseran dan potensi batas biaya.
10. Buktikan dua tumpukan dapat mensimulasikan mesin Turing, lalu jelaskan mengapa hasil ini tidak membuktikan satu PDA dapat mengenali setiap bahasa decidable.

### Kunci evaluasi

1. Konfigurasi $(q,h,T)$ dengan $q\in Q$, $h\in\mathbb Z$, dan $T:\mathbb Z\to\Gamma$ yang hanya sejumlah berhingga posisi bukan blank pada waktu berhingga dari kondisi awal biasa. Jika $\delta(q,T(h))=(r,b,L)$, konfigurasi penerus $(r,h-1,T')$, di mana $T'(h)=b$ dan $T'(j)=T(j)$ bagi semua $j\ne h$. Untuk gerak $R$, posisi $h+1$. Keadaan terminal tidak memiliki penerus. Karena $\delta$ fungsi, tiap konfigurasi kerja memiliki satu penerus.
2. Keadaan scan awal, acc, rej. Aturan scan pada satu: tulis satu, gerak R, tetap scan; pada nol: tulis nol, gerak R, rej; pada blank: tulis blank, gerak R, acc. Invariant pada konfigurasi scan adalah semua simbol di kiri yang sudah diperiksa merupakan satu. Jika membaca nol, kata tidak memenuhi syarat. Jika mencapai blank akhir, semua input telah diperiksa dan berupa satu. Epsilon langsung menuju acc. Kepala selalu maju melalui input berhingga, kemudian berhenti pada nol atau blank. Maka pemutus benar.
3. Validasi input hanya satu (epsilon boleh), tempatkan penanda kiri $\#$ dan separator baru $\mid$ pada blank akhir input. Pada setiap putaran, dari penanda kiri cari satu $1$ belum ditandai sebelum separator, ganti dengan $X$; lanjut ke kanan melewati separator dan blok output yang sudah dibuat hingga blank akhir, tulis satu di sana; kembali kiri ke penanda. Invariant setelah $k$ putaran: pita $\#X^k1^{n-k}\mid1^k$, bagian kiri menunjuk input yang telah diproses dan kanan berisi tepat satu salinan per simbol yang diproses. Setelah $n$ putaran bagian kiri semua $X$ dan kanan $1^n$. Ubah seluruh $X$ menjadi satu. Kini pita $\#1^n\mid1^n$. Ubah separator menjadi satu lalu hapus satu terakhir, seperti penjumlahan unary; setelah hapus penanda kiri, blok output di posisi nol berisi $2n$ satu, seluruh posisi lain blank. Jika $n=0$, transformasi separator lalu penghapusan satu menghasilkan epsilon. Setiap putaran mengurangi jumlah satu input belum ditandai, dan semua scan punya batas penanda/blank, sehingga berhenti.
4. Validasi $a^*b^*c^*$ melalui scan DFA. Mulai setiap putaran dari penanda kiri, tandai satu $a$ menjadi $X$, lalu satu $b$ menjadi $Y$, lalu dua $c$ menjadi $Z$ (cari masing-masing secara berurutan; jika salah satu tidak tersedia tolak). Kembali ke awal. Bila tidak ada $a$ tersisa, periksa semua $b,c$ habis. Invariant sesudah $k$ putaran sukses: tepat $k$ $a$, $k$ $b$, $2k$ $c$ telah ditandai, dan format urutan tetap. Putaran berhasil mengurangi jumlah $a$ belum ditandai, sehingga jumlah putaran paling banyak banyak $a$ asli; setiap scan berhingga karena batas blok/blank dan penanda kiri. Jika menerima, semua habis dan jumlah berbanding $1:1:2$, sehingga kata dalam bahasa. Jika kata dalam bahasa, setiap putaran menyediakan jumlah yang diperlukan sampai semua habis, sehingga menerima.
5. Pemutus memberi satu atau nol sesuai keputusan, dan berhenti pada seluruh input; jadi menghitung $\chi_L$ total. Sebaliknya TM yang menghitung $\chi_L$ total selalu menghasilkan satu atau nol tepat; jalankan lalu terima untuk satu, tolak untuk nol. Maka menjadi pemutus.
6. Asumsikan pengenal $M$ menerima setiap $w\in L$ dalam paling banyak $B(w)$ langkah, dengan $B:\Sigma^*\to\mathbb N$ total Turing-computable. Hitung $B(w)$, simulasikan $M$ selama batas itu, terima bila menerima pada atau sebelum batas, selain itu tolak. Penghitungan batas dan simulasi berhingga, sehingga berhenti. Anggota pasti diterima, bukan anggota tak pernah diterima oleh pengenal. Jadi pemutus benar. Tanpa batas yang diketahui dan berhingga untuk setiap input, cara ini tidak sah.
7. Pada petak fisik $k\ge0$, simpan pasangan simbol virtual posisi $k$ dan $-k-1$. Kontrol menyimpan jalur plus/minus. Jika plus $k>0$: gerak kiri ke plus $k-1$, gerak kanan plus $k+1$. Jika plus $k=0$: gerak kiri menukar ke minus nol (virtual $-1$), kanan plus satu. Jika minus $k>0$: gerak kiri menaikkan indeks ke minus $k+1$ (virtual satu lebih negatif), gerak kanan menurunkan ke minus $k-1$. Jika minus $k=0$: kanan menukar ke plus nol, kiri ke minus satu. Pembacaan/penulisan hanya pada komponen sesuai jalur. Penanda awal menunjukkan $k=0$; pertukaran jalur tanpa perpindahan ditiru macro stay. Semua kasus sesuai gerak virtual.
8. Encoding menyimpan $k$ blok berseparator, tiap blok reproduksi bagian berhingga pita virtual dan tanda kepala. Kontrol menyimpan keadaan virtual. Pada awal langkah, semuanya sesuai konfigurasi virtual (invariant). Scan blok baca tuple dari posisi bertanda; tuple berhingga dapat masuk kontrol. Tabel virtual menetapkan tuple baru dan gerakan. Scan memperbarui simbol di kepala lama dan memindah tanda satu; perluas blok dengan blank jika diperlukan melalui pergeseran berhingga. Gunakan tanda fase agar kepala baru tidak diproses dua kali. Kembali awal encoding dan perbarui keadaan virtual. Ini mempertahankan invariant dan setiap langkah simulasi berhingga. Ketika virtual terminal, simulator berhenti dengan hasil setara (output decode bila fungsi). Jika virtual berjalan selamanya, simulator tidak membuat terminal palsu dan terus menyelesaikan setiap langkah virtual berhingga. Maka daya sama.
9. Kepala virtual berada pada dua lokasi dalam representasi blok; satu kepala fisik tidak membaca keduanya serentak, sehingga perlu scan. Jika suatu blok perlu diperpanjang, bagian encoding di kanannya digeser tanpa menimpa data. Panjang encoding tumbuh paling banyak orde $n+t$ untuk input panjang $n$, langkah virtual $t$ dan jumlah pita tetap. Simulasi sederhana dengan jumlah scan tetap per langkah memiliki batas kasar total orde $t(n+t)$ setelah pengodean. Batas itu tidak menyatakan semua simulasi harus semahal itu atau bahwa waktu aktual sama.
10. Simpan sisi kiri pita dalam tumpukan kiri, sisi kanan dalam tumpukan kanan, petak terdekat di puncak dan simbol kepala dalam kontrol. Jika menulis $b$ lalu gerak kanan, push $b$ ke kiri, pop kanan menjadi kepala (blank bila kosong). Jika gerak kiri, push $b$ ke kanan, pop kiri menjadi kepala (blank bila kosong). Invariant dua sisi terjaga pada semua gerak, jadi dua tumpukan bisa meniru seluruh langkah mesin Turing. Tetapi PDA standar mempunyai satu tumpukan, bukan dua. Hasil non-CFL tiga blok sama panjang menunjukkan PDA satu tidak dapat mengenali semua bahasa decidable.

## Daftar periksa

- Saya memahami konfigurasi penuh dan perbedaan keadaan kontrol dari seluruh isi pita.
- Saya dapat membaca dan merancang tabel transisi, serta membedakan penerimaan TM dari DFA.
- Saya dapat menulis macro pita dengan alasan terminasi dan invariant.
- Saya membedakan pengenal, pemutus, fungsi parsial dan total.
- Saya dapat membuktikan simulasi berdasarkan pengodean konfigurasi dan pemeliharaan invariant.
- Saya tidak menyamakan kesetaraan daya komputasi dengan kesamaan biaya sumber daya.
