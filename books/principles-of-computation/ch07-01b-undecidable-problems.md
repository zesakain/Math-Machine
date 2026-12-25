# Bab 7.1 B — Kesetaraan mesin, riwayat komputasi, PCP, dan refleksi

**Cakupan:** PCO07.06–10. Prasyarat: mesin Turing, recognizability, komplemen, diagonal, reduksi pemetaan, CFL dan PDA.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J Fall 2020, [Lecture 9: Reducibility](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/dae35894f6f5d5d09bb9fc225c664fff_MIT18_404f20_lec9.pdf), hlm. 9–10; [Lecture 10: The Computation History Method](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/a48f01c5374e72ee4f68a70bc0e38583_MIT18_404f20_lec10.pdf), hlm. 4–14; [Lecture 11: The Recursion Theorem and Logic](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/779043ea724131d008eae652d703938f_MIT18_404f20_lec11.pdf), hlm. 3–12. Alan M. Turing, [*On Computable Numbers, with an Application to the Entscheidungsproblem*](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf), §§8–11 terutama hlm. 246–248, 259–263. Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Appendix §§2.4–2.6 hlm. 284–285. Konstruksi PCP berikut menggunakan varian konfigurasi lokal dan domino yang dibuktikan lengkap secara mandiri; bukan reproduksi tabel sumber. Pembedaan teorema logika dari klaim filosofis dipertahankan.

## PCO07.06 — Ekuivalensi mesin dan ketakterkenalan

### Menentukan apakah dua mesin mempunyai bahasa sama

Kita telah melihat ekuivalensi DFA dapat diputuskan melalui beda simetris dan keterjangkauan. Sekarang ganti DFA dengan mesin Turing umum.

```math
EQ_{TM}=\{\langle M_1,M_2\rangle:L(M_1)=L(M_2)\}.
```

Alfabet input dianggap sama atau dinormalisasi ke alfabet kode bersama. Kode pasangan tidak sah bukan anggota.

Dua mesin dapat memiliki tabel sangat berbeda tetapi menerima kata yang sama. Ekuivalensi di sini adalah sifat semantik, yakni bahasa yang dikenali, bukan identitas deskripsi.

Bahkan dua mesin yang menerima bahasa sama dapat berbeda dalam perilaku menolak/loop. Mesin pertama mungkin langsung menolak bukan anggota, mesin kedua berjalan terus. Untuk bahasa pengenal saja, kedua perilaku itu sama-sama "tidak menerima".

Pertanyaan kita: dapatkah ada TM umum yang menerima tepat pasangan ekuivalen? Apakah komplemennya dapat dikenali?

### Dua mesin tetap

Definisikan mesin $Z$ yang selalu menolak, sehingga $L(Z)=\varnothing$. Definisikan mesin $U$ yang selalu menerima, sehingga $L(U)=\Sigma^*$.

Dari pasangan sah $\langle M,w\rangle$ buat wrapper $N$:

Pada sembarang input $v$, simulasikan $M$ pada input tetap $w$. Bila M menerima, N menerima $v$. Bila M menolak, N menolak; bila M tidak berhenti, N tidak berhenti.

Maka

```math
L(N)=
\begin{cases}
\Sigma^*,&M\text{ menerima }w,\\
\varnothing,&M\text{ tidak menerima }w.
\end{cases}
```

Konstruksi kode N total computable karena deskripsi M dan input tetap w hanya disisipkan sebagai data; tidak diperlukan mengetahui hasil M(w) saat menyusun kode.

### EQ_TM tidak recognizable

Kita reduksi $\overline{A_{TM}}\le_m EQ_{TM}$.

Untuk pasangan sah $\langle M,w\rangle$, keluarkan $\langle N,Z\rangle$ dengan wrapper tadi.

- Jika M tidak menerima w, $L(N)=\varnothing=L(Z)$, sehingga hasil ekuivalen.
- Jika M menerima w, $L(N)=\Sigma^*\ne\varnothing=L(Z)$, sehingga hasil tidak ekuivalen.

Kode rusak berada di komplemen A_TM. Petakan kode rusak ke $\langle Z,Z\rangle$, pasangan sah yang ekuivalen. Maka fungsi total mempertahankan status pada semua input.

Karena $\overline{A_{TM}}$ tidak recognizable, transfer mapping membuktikan $EQ_{TM}$ tidak recognizable.

### Komplemen EQ_TM juga tidak recognizable

Gunakan wrapper N yang sama, tetapi bandingkan dengan mesin U.

- Jika M tidak menerima w, $L(N)=\varnothing\ne L(U)$, sehingga pasangan berada di komplemen EQ_TM.
- Jika M menerima w, $L(N)=\Sigma^*=L(U)$, sehingga pasangan berada di EQ_TM.

Petakan kode rusak (anggota komplemen A) ke $\langle Z,U\rangle$ yang tidak ekuivalen. Maka $\overline{A_{TM}}\le_m\overline{EQ_{TM}}$.

Transfer membuktikan komplemen EQ_TM tidak recognizable juga.

Jadi EQ_TM bukan recognizable maupun co-recognizable. Secara khusus, ia undecidable.

### Bagaimana dengan menemukan kata pembeda?

Jika dua DFA berbeda bahasa, ada kata yang membedakan penerimaan. Kita dapat mencari kata itu dengan graf produk.

Untuk dua TM berbeda bahasa, memang ada kata pembeda secara matematis. Tetapi memeriksa bahwa satu mesin menerima dan yang lain **tidak menerima** mungkin tidak dapat selesai, karena yang kedua dapat loop tanpa terminal. Jadi keberadaan kata pembeda tidak otomatis memberikan predikat saksi decidable atau pengenal ketidakekuivalenan.

Bila kedua mesin dijanjikan **pemutus**, kita dapat mendata seluruh kata dan menjalankan keduanya pada setiap kata sampai selesai, kemudian menerima jika keputusan berbeda. Ini prosedur semidecision bagi ketidakekuivalenan pada input yang memenuhi janji totalitas. Namun jangan menyimpulkan bahwa kode semua mesin pemutus dapat dikenali atau diputuskan; janji tambahan berbeda dari masalah input sembarang.

### Tabel tiga kelas

| Bahasa | Recognizable | Co-recognizable | Decidable |
|---|---|---|---|
| A_TM | Ya | Tidak | Tidak |
| E_TM | Tidak | Ya | Tidak |
| EQ_TM | Tidak | Tidak | Tidak |

Contoh terakhir menunjukkan ketakterputusan dapat lebih kuat daripada sekadar tidak ada pemutus: bahkan kedua sisi tidak memiliki pengenal umum.

## PCO07.07 — Riwayat komputasi dan mesin pita terbatas

### Jejak sebagai objek berhingga yang diperiksa

Mesin Turing mungkin berjalan tak hingga. Namun jika ia menerima, ada saksi berhingga: seluruh urutan konfigurasi sampai penerimaan.

Untuk M pada input w, riwayat menerima (accepting computation history) adalah

```math
C_0,C_1,\ldots,C_t
```

dengan $C_0$ awal M(w), $C_{i+1}$ satu langkah setelah $C_i$, dan $C_t$ keadaan penerima.

Kita dapat mengodekannya sebagai kata dengan separator:

```math
C_0\#C_1\#\cdots\#C_t.
```

Setiap konfigurasi ditulis dengan jumlah simbol berhingga, menandai posisi kepala dan keadaan. Separator tidak berada dalam alfabet konfigurasi. Riwayat merupakan **sertifikat** yang dapat diperiksa tanpa mengetahui sebelumnya apakah M akan menerima.

Verifikasi terdiri dari format, awal yang tepat, setiap langkah sah, dan akhir penerima. Ini predikat decidable. Jika ada riwayat menerima, M menerima; jika M menerima, jejak berhingga tersebut memberikan riwayat.

### Konvensi konfigurasi yang seragam

Untuk pembuktian berikutnya, kita normalisasi ke mesin deterministik pita satu arah dengan kepala tidak dapat melewati batas kiri. Jika aturan mencoba bergerak ke kiri di posisi pertama, kita definisikan sebagai tetap pada posisi tersebut. Transisi tetap dapat disimulasikan model kiri/kanan seperti sebelumnya. Alfabet pita $\Gamma$ memuat blank $B$.

Untuk konfigurasi berhingga dengan sejumlah petak tersedia, gunakan kata

```math
L\,u\,q\,a\,v\,R,
```

dengan $L,R$ penanda batas segar (di sini huruf penanda, bukan arah gerak), $u,v\in\Gamma^*$, $a\in\Gamma$, dan $q\in Q$. Tepat satu simbol keadaan muncul, tepat sebelum simbol yang sedang dibaca $a$.

Jadi panjang daerah pita yang ditampilkan adalah $|u|+1+|v|\ge1$. Penanda batas tidak sama dengan simbol pita dan simbol keadaan.

Untuk riwayat **berpadding**, kita dapat memilih jumlah petak $n$ yang sama pada semua konfigurasi dalam satu riwayat. Pilih cukup besar untuk seluruh langkah yang benar-benar terjadi. Jika M menerima setelah berhingga langkah, daerah yang dikunjungi berhingga; pilih $n$ lebih besar daripada posisi kepala tertinggi dan panjang input sehingga seluruh riwayat muat.

Jika riwayat valid pada pita terpadatkan lebar n dan tidak pernah mencoba meninggalkan batas R, ia juga riwayat sah pada pita asli yang lebih panjang, karena daerah tak ditampilkan blank dan tidak disentuh. Blank padding tidak mengubah langkah sepanjang kepala tidak melewati batas.

Awal berpadding: simbol keadaan awal berada tepat sebelum simbol pertama input (atau blank bila input kosong), lalu simbol input dan nol atau lebih blank untuk memenuhi lebar yang dipilih. Kita mensyaratkan minimal satu blank akhir dalam konfigurasi awal untuk mempermudah bentuk reguler; ini tidak membatasi keberadaan riwayat menerima karena kita bebas menambah padding.

### LBA (Linearly Bounded Automaton)

LBA adalah automaton pita terbatas linear, yakni TM yang hanya boleh menggunakan jumlah petak yang dibatasi konstanta kali panjang input (dengan konvensi konstanta minimal untuk kata kosong).

Istilah *linear bound* menyatakan batas ruang yang bertumbuh sebanding panjang input, bukan batas waktu linear.

Untuk kesederhanaan, gunakan model end-marker: input panjang $n$ disalin ke wilayah $n$ petak, dengan penanda batas kiri/kanan yang tak dapat diubah. Untuk $n=0$, satu petak kerja kosong diperbolehkan, agar keadaan kepala selalu terdefinisi. Model dengan $cn+c_0$ petak bagi konstanta tetap juga serupa untuk argumen keputusan.

Misalkan banyak petak yang boleh digunakan adalah $m=\max(1,n)$, banyak keadaan $q$, alfabet pita kerja $g$. Jumlah konfigurasi lengkap paling banyak

```math
K=q\,m\,g^m,
```

dengan asumsi posisi kepala berada pada satu dari $m$ petak, tidak menghitung penanda luar sebagai petak baca kepala. Bila model mengizinkan kepala di penanda, gunakan $(m+2)$ posisi; argumen tetap sama.

Mengapa? Ada $q$ pilihan keadaan, $m$ pilihan posisi kepala, dan $g^m$ pilihan isi petak. Seluruhnya berhingga untuk input tetap.

**LBA deterministik.** Jika belum berhenti setelah menelusuri lebih banyak daripada $K$ konfigurasi, ada pengulangan konfigurasi. Dari konfigurasi identik, seluruh penerus ditentukan sama, sehingga pengulangan menyebabkan siklus dan penerimaan belum terjadi maupun tidak akan muncul kemudian pada lintasan itu. Kita dapat simulasikan paling banyak $K$ langkah, periksa penerimaan pada setiap konfigurasi termasuk awal. Jika tidak menerima, tolak.

**LBA nondeterministik.** Pengulangan pada satu cabang tidak meniadakan cabang lain yang mungkin menerima, sehingga argumen satu lintasan tidak langsung berlaku. Namun graf konfigurasi seluruhnya berhingga dan dapat dihitung dari input. Jalankan BFS hingga tidak ada konfigurasi baru; terima iff suatu konfigurasi penerima terjangkau. Karena paling banyak K simpul, proses selesai.

Maka $A_{LBA}=\{\langle B,w\rangle:B\text{ adalah LBA yang menerima }w\}$ decidable untuk kedua model terdefinisi ini, dengan parameter batas ruang yang dapat dibaca atau ditetapkan dalam definisi.

Ini sesuai Lecture 10 hlm. 7, yang memberi bound konfigurasi dan simulasi untuk kasus deterministik. Untuk nondeterministik, argumen graf diperlukan.

### Mengapa kekosongan LBA tetap undecidable?

Walaupun keanggotaan LBA decidable untuk suatu input, kekosongan bahasanya mempertanyakan seluruh input yang mungkin, dengan panjang tidak dibatasi.

Definisikan $E_{LBA}=\{\langle B\rangle:L(B)=\varnothing\}$.

Dari pasangan $\langle M,w\rangle$ kita konstruksi LBA $B_{M,w}$ yang menerima tepat kode riwayat komputasi menerima M pada input tetap w. Masukan LBA adalah string riwayat, bukan w asli.

Pemeriksaan dapat dilakukan dalam ruang linear terhadap panjang kode riwayat $N$:

- Format seluruh konfigurasi, posisi separator dan simbol keadaan diperiksa melalui scan dan penandaan berhingga.
- Apakah konfigurasi pertama memiliki input w dan padding blank yang tepat dapat diperiksa dengan kontrol dan salinan konstanta w pada deskripsi mesin.
- Setiap pasangan konfigurasi berurutan dibandingkan dengan memarkir dua indeks (atau penanda posisi pada pita input). Bandingkan isi simbol demi simbol, cari perubahan lokal yang tepat menurut satu instruksi tabel M. Tidak perlu menyediakan konfigurasi TM sebesar ruang yang mungkin dipakai saat berjalan selamanya; seluruh konfigurasi yang diklaim sudah tertulis dalam riwayat.
- Cek konfigurasi akhir menerima.

Untuk mewujudkan dalam batas petak input, gunakan alfabet pita yang lebih kaya: setiap petak menyimpan simbol input asli dan beberapa bit penanda (jalur tambahan). Jumlah jalur tetap berhingga bagi mesin yang dibangun. Penanda posisi pasangan, batas konfigurasi, scan dan perbandingan lokal dapat dilakukan berulang tanpa menambah wilayah pita. Jika memerlukan penghitung, panjang input N dapat dicatat dengan posisi penanda pada pita atau kode unary/biner di satu jalur sepanjang N. Setiap scan berhenti pada penanda batas, dan setiap pasangan serta posisi diperiksa secara berhingga.

Jadi B adalah LBA deterministik, bahkan pemutus bagi bahasa riwayat. Konstruksi efektif karena hanya hardcode M,w dan prosedur validator tetap.

Jika M menerima w, terdapat riwayat berhingga yang menjadi anggota $L(B_{M,w})$. Jika M tidak menerima w, tidak ada riwayat menerima sah. Maka

```math
\langle M,w\rangle\in A_{TM}
\iff L(B_{M,w})\ne\varnothing.
```

Jika input pasangan rusak (bukan anggota A), petakan ke LBA selalu menolak. Jadi $A_{TM}\le_m\overline{E_{LBA}}$, dan dengan komplemen $\overline{A_{TM}}\le_m E_{LBA}$.

Maka E_LBA bukan hanya undecidable, melainkan tidak recognizable. Komplemennya recognizable melalui enumerasi semua input dan uji acceptance LBA yang decidable (kode rusak diterima langsung).

Pelajaran: keputusan untuk setiap instance individual tidak otomatis menyelesaikan pertanyaan eksistensial atas infinitas instance.

## PCO07.08 — Post Correspondence Problem

### Masalah kartu kata

Post Correspondence Problem (PCP) dinamai dari Emil L. Post (1897–1954).

Diberikan daftar berhingga kartu, tiap kartu mempunyai dua kata (atas dan bawah) dari alfabet tetap.

```math
P=((u_1,v_1),\ldots,(u_k,v_k)).
```

Pertanyaan: adakah urutan indeks berhingga **nonkosong** $i_1,\ldots,i_t$ (indeks boleh berulang) sehingga

```math
u_{i_1}\cdots u_{i_t}=v_{i_1}\cdots v_{i_t}?
```

Jika urutan kosong diizinkan sebagai solusi, masalah menjadi trivial karena epsilon selalu sama dengan epsilon. Karena itu $t\ge1$ merupakan syarat definisi.

Contoh dua kartu $(a,ab)$ dan $(ba,a)$. Pilih urutan $1,2$: atas $a\,ba=aba$, bawah $ab\,a=aba$, sehingga ada kecocokan.

Sebaliknya kartu $(a,b)$ sendiri tidak punya kecocokan, karena setiap urutan nonkosong menghasilkan kata atas seluruh $a$ dan bawah seluruh $b$.

PCP recognizable: enumerasi semua urutan indeks panjang 1,2,3 dan seterusnya; bandingkan kedua hasil konkatenasi. Jika ditemukan persamaan, terima. Jika tidak ada, pencarian lanjut tanpa akhir. Kode instance tidak valid ditolak.

Namun kita akan membuktikan PCP tidak decidable melalui konstruksi yang mengubah penerimaan mesin Turing menjadi persamaan kata.

### Modified PCP: kartu pertama wajib

MPCP adalah versi PCP yang mengatakan kecocokan harus menggunakan kartu khusus pertama sebagai kartu awal. Setelah posisi pertama, setiap kartu boleh dipakai berulang (termasuk kartu pertama, kecuali disingkirkan oleh konstruksi).

Kita buktikan $A_{TM}$ mereduksi ke MPCP terlebih dahulu. Lalu MPCP direduksi ke PCP biasa dengan teknik pergeseran penanda.

### Persiapan konfigurasi untuk konstruksi lokal

Gunakan model konfigurasi

```math
L\,u\,q\,a\,v\,R
```

seperti unit sebelumnya. Kali ini lebar pita yang ditampilkan **boleh bertambah**, karena tidak ada batas ukuran input sertifikat yang kita ketahui sebelumnya.

Awal $C_0=Lq_0wBR$ jika $w$ nonkosong; jika $w$ kosong, gunakan $Lq_0BR$. Pada setiap langkah, daerah kerja yang sudah ditampilkan dipertahankan; bila kepala bergerak ke kanan melewati petak terakhir yang ditampilkan, tambahkan satu blank B sebelum R.

Untuk transisi mesin $(q,a)\mapsto(r,b,\text{kanan})$, gunakan aturan rewriting lokal

```math
qac\to brc\quad(c\in\Gamma),\qquad
qaR\to brBR.
```

Pertama berlaku bila petak kanan sudah ada, kedua ketika perlu memperluas satu blank di batas kanan.

Untuk transisi kiri,

```math
cqa\to rcb\quad(c\in\Gamma),\qquad
Lqa\to Lrb.
```

Aturan kedua menerapkan konvensi kepala tetap pada petak pertama bila mencoba melewati batas kiri.

Jika mesin mendukung stay,

```math
qa\to rb.
```

Setiap aturan mengandung tepat satu simbol keadaan di ruas kiri dan kanan, meniru aksi lokal yang sah. Tidak ada aturan dari keadaan penolak terminal.

Keadaan penerima $q_{\mathrm{acc}}$ diberi aturan pembersihan khusus:

```math
c q_{\mathrm{acc}}\to q_{\mathrm{acc}},\qquad
q_{\mathrm{acc}}c\to q_{\mathrm{acc}}
\quad(c\in\Gamma\cup\{L,R\}).
```

Setelah menerima, aturan ini bisa menghapus simbol tetangga satu demi satu hingga kata menjadi simbol tunggal $q_{\mathrm{acc}}$.

Pembersihan tidak merepresentasikan langkah komputasi asli, tetapi hanya bisa dimulai setelah keadaan acc telah benar-benar muncul. Selama belum menerima, setiap kata konfigurasi sah tetap memiliki tepat satu simbol keadaan dan penanda batas yang sah.

Jika M menerima, urutan rewriting dari $C_0$ mencapai $q_{\mathrm{acc}}$ tunggal setelah langkah virtual dan pembersihan. Sebaliknya, jika urutan rewriting mencapai $q_{\mathrm{acc}}$ tunggal, keberadaan simbol acc berasal dari konfigurasi awal yang sudah menerima atau transisi mesin yang sah menuju acc. Jadi M menerima.

### Membuat domino

Pilih tiga simbol segar: $\#,$ $s_*$ dan $t_*$. Simbol $s_*$ merupakan penanda awal dan $t_*$ penanda penutup; ketiganya tidak muncul di dalam konfigurasi atau aturan rewriting.

Buat kartu dalam urutan ini:

1. Kartu awal wajib $(s_*,\,s_*C_0\#)$.
2. Untuk setiap simbol nonkeadaan $c\in\Gamma\cup\{L,R\}$, kartu salin $(c,c)$.
3. Untuk setiap aturan rewriting lokal $\alpha\to\beta$ di atas, kartu transisi $(\alpha,\beta)$.
4. Kartu separator $(\#,\#)$.
5. Kartu penutup $(q_{\mathrm{acc}}\#t_*,\,t_*)$.

Setiap kata atas/bawah nonkosong. Tidak ada kartu salin untuk simbol keadaan, sehingga di dalam satu blok konfigurasi, simbol keadaan harus diproses melalui kartu rewriting (atau kartu penutup khusus).

Jumlah kartu berhingga karena tabel transisi, alfabet dan kode awal berhingga. Konstruksi hanya menulis daftar kartu dari deskripsi, tanpa harus menjalankan M, sehingga total computable.

### Mengapa urutan komputasi memberikan kecocokan?

Setelah kartu awal, gabungan atas $s_*$, gabungan bawah $s_*C_0\#$. Bawah berada satu blok konfigurasi di depan atas.

Andaikan ada deretan rewriting sah

```math
C_0\Longrightarrow C_1\Longrightarrow\cdots
\Longrightarrow C_t=q_{\mathrm{acc}}.
```

Untuk setiap rewriting $C_i\to C_{i+1}$, susun kartu yang di atas membaca seluruh $C_i$: pakai kartu salin bagi setiap simbol tak berubah, satu kartu aturan bagi potongan yang berubah, lalu kartu separator. Gabungan bawah segmen kartu yang sama ialah $C_{i+1}\#$.

Setelah menjalankan semua transisi, atas memuat $s_* C_0\#\cdots C_{t-1}\#$, bawah sama ditambah $q_{\mathrm{acc}}\#$.

Kartu penutup menambahkan $q_{\mathrm{acc}}\#t_*$ di atas dan $t_*$ di bawah. Kedua kata akhir sama.

Maka jika M menerima, instance MPCP memiliki kecocokan.

### Mengapa kecocokan tidak dapat memalsukan komputasi?

Kita perlu arah sebaliknya; hanya menunjukkan cara membuat solusi belum membuktikan ketakterputusan.

Jika suatu urutan kartu merupakan kecocokan, setelah setiap prefiks dari urutan itu, dua gabungan kata harus kompatibel sebagai prefiks: satu merupakan prefiks dari yang lain. Bila ada perbedaan karakter pada posisi yang sudah terbentuk oleh keduanya, menambah sufiks tidak dapat memperbaikinya.

Setelah kartu awal, bawah mendahului atas dengan blok $C_0\#$. Sebelum mencapai kartu penutup pertama, kartu awal tidak dapat muncul kembali: simbol $s_*$ pada sisi atas kartu awal akan bertabrakan dengan simbol berikut pada blok yang sudah diletakkan sisi bawah, yang tidak mengandung $s_*$. Keadaan ini didukung invariant satu-blok berikut; setelah kartu separator, bawah tetap berada satu konfigurasi nonkosong di depan atas.

Sekarang ambil segmen kartu yang membaca satu blok tertunda $C_i\#$ di atas, tanpa penutup. Sejak kartu awal, $C_i$ memiliki tepat satu simbol keadaan. Kartu biasa yang dapat membentuk sisi atas blok itu adalah salin, transisi, dan separator. Kartu salin tidak dapat membaca simbol keadaan, dan setiap kartu rewriting membaca tepat satu keadaan. Maka terdapat tepat satu kartu rewriting saat menutup blok. Kartu lain hanya menyalin simbol di luar potongan yang diubah.

Tidak ada kartu rewriting atau salin yang mengandung separator $\#$, sehingga kartu separator hanya dapat diletakkan ketika seluruh blok telah dibaca. Di sisi bawah, gabungan kartu menuliskan persis $C_{i+1}\#$, hasil satu rewriting atas $C_i$. Konfigurasi berikut nonkosong dan mempunyai tepat satu keadaan (termasuk fase pembersihan). Jadi setelah segmen, invariant satu blok kembali berlaku.

Kecocokan akhir tidak mungkin tercapai tanpa kartu penutup: pada akhir setiap blok biasa, bawah masih mendahului atas sedikitnya satu keadaan dan separator. Di tengah blok, bawah juga masih memiliki sisa blok asli yang belum dibaca atas, disertai keluaran kartu baru. Karena semua sisi bawah kartu transisi/salin nonkosong, panjang bawah relatif atas tidak dapat menjadi sama sebelum seluruh blok selesai (jika ada prefiks nonkosong telah diproses, keluaran bawah baru juga nonkosong). Jadi diperlukan kartu penutup.

Kartu penutup pertama mengonsumsi $q_{\mathrm{acc}}\#t_*$ di atas. Agar simbol $t_*$ di atas dan bawah muncul pada posisi sama, tidak boleh ada keluaran bawah yang sudah dibentuk pada blok saat ini sebelum kartu penutup. Kalau ada, sesudah separator lama di sisi bawah terdapat simbol lain sebelum $t_*$, sedangkan atas langsung menulis $t_*$. Semua kartu biasa menghasilkan sisi bawah nonkosong, jadi penutup hanya dapat dipakai dari awal blok tertunda yang tepat $q_{\mathrm{acc}}\#$.

Dengan demikian setiap kecocokan mengandung urutan rewriting sah dari $C_0$ sampai $q_{\mathrm{acc}}$ tunggal, lalu penutup. Jika ada kartu sesudah penutup pertama, kita dapat mengambil prefiks sampai penutup itu karena kedua gabungan sudah sama; perilaku setelahnya tidak memengaruhi kesimpulan.

Fase pembersihan hanya tersedia ketika $q_{\mathrm{acc}}$ sudah muncul. Maka M menerima w.

Kedua arah membuktikan $A_{TM}\le_m MPCP$ pada instance hasil konstruksi nonkosong. Untuk kode sumber rusak, petakan ke instance tetap tanpa kecocokan, misalnya kartu awal $(a,b)$ saja. Karena A_TM undecidable, MPCP undecidable.

### Menghilangkan syarat kartu pertama

Sekarang ambil MPCP dengan kartu nonkosong $(u_i,v_i)$ dan kartu wajib pertama indeks 1. Kita hanya perlu menangani subclass nonkosong karena reduksi sebelumnya sudah menghasilkan subclass tersebut yang undecidable.

Pilih simbol segar $*$ dan $\mathsf{T}$ yang tidak berada dalam alfabet kartu asli.

Untuk kata $w=a_1\cdots a_n$, definisikan desinkronisasi kiri/kanan:

```math
\ell(w)=*a_1*a_2\cdots*a_n,\qquad
r(w)=a_1*a_2*\cdots a_n*.
```

Kedua operasi menyisipkan penanda pada setiap batas simbol. Jika $w=\varepsilon$, hasil keduanya epsilon. Untuk kata nonkosong berlaku

```math
\ell(w)*=*r(w).
```

Keduanya juga mempertahankan konkatenasi: $\ell(uv)=\ell(u)\ell(v)$ dan $r(uv)=r(u)r(v)$.

Buat instance PCP biasa:

- Kartu start khusus $(\ell(u_1),*r(v_1))$.
- Untuk setiap kartu lama i (termasuk 1), kartu biasa $(\ell(u_i),r(v_i))$.
- Kartu end $(*\mathsf{T},\,\mathsf{T})$.

Simbol $\mathsf{T}$ merupakan penanda akhir segar.

**Arah maju.** Jika MPCP punya kecocokan dengan urutan $1,i_2,\ldots,i_t$ dan gabungan asli kedua sisi sama W, pilih start khusus, kartu biasa $i_2,\ldots,i_t$, kemudian end. Gabungan atas $\ell(W)*\mathsf{T}$, bawah $*r(W)\mathsf{T}$. Keduanya sama menurut identitas.

**Arah balik.** Suatu kecocokan PCP harus mulai dengan start khusus. Karena seluruh kata asli nonkosong, setiap kartu biasa berawal star di atas tetapi simbol alfabet asli di bawah, sehingga jika dipilih pertama akan langsung mismatch. End juga berawal star di atas dan penanda akhir di bawah. Hanya start khusus yang cocok karakter pertamanya.

Sebelum end pertama, start khusus tidak boleh muncul lagi. Sisi bawah dari setiap kartu biasa/start berakhir star. Memakai start khusus lagi menambahkan star awal ke bawah, menghasilkan dua star berurutan. Sisi atas sebelum end pertama selalu bergantian antara star dan simbol asli (setiap $\ell(u_i)$ berawal star dan berakhir simbol asli), sehingga tidak terdapat dua star berurutan. Maka kecocokan mustahil jika start diulang sebelum end.

End harus muncul karena tanpa end, sisi atas berakhir simbol alfabet asli, sedangkan sisi bawah berakhir star. Pada kecocokan, kemunculan pertama penanda akhir di kedua gabungan berasal dari kartu end pertama dan berada pada posisi sama. Ambil prefiks urutan sampai end pertama. Gabungan atas/bawah adalah $\ell(U)*\mathsf{T}$ dan $*r(V)\mathsf{T}$ dengan $U,V$ gabungan kata asli dari urutan yang mulai indeks 1. Kesamaan kedua string (hapus simbol star/penanda akhir) memberi $U=V$, sehingga MPCP memiliki kecocokan.

Konstruksi total berhingga. Maka MPCP pada subclass nonkosong mereduksi ke PCP, dan bersama A_TM→MPCP, PCP undecidable.

Bahkan $\overline{PCP}$ tidak recognizable karena PCP recognizable dan undecidable. Keberadaan kecocokan berhingga dapat ditemukan melalui enumerasi, tetapi tidak ada prosedur pengenal umum bagi semua instance tanpa kecocokan.

## PCO07.09 — Universalitas tata bahasa dan transfer ketakterputusan

### Dari memeriksa riwayat benar ke menerima riwayat salah

Kita ingin membuktikan

```math
ALL_{\mathrm{CFG}}=\{\langle G\rangle:L(G)=\Sigma^*\}
```

tidak decidable.

Gagasan: dari M,w, buat CFG yang menghasilkan hampir semua kata, **kecuali** kode riwayat menerima yang benar dari M(w). Bila M tidak menerima, tidak ada riwayat yang dikecualikan, sehingga grammar universal. Bila M menerima, ada satu kode riwayat benar yang tidak masuk bahasa, sehingga grammar tidak universal.

Namun kita perlu menunjukkan bahasa semua kode riwayat yang salah adalah CFL. Riwayat benar umum belum tentu CFL; kita justru membangun PDA yang dapat menemukan **satu kesalahan** dalam riwayat.

### Pengodean selang-seling arah

Gunakan konfigurasi berpadding panjang sama dari unit 07.07. Setiap konfigurasi berbentuk $Luqa vR$, tepat satu simbol keadaan di depan simbol terbaca. Ruang padding dipilih bebas bagi setiap riwayat; langkah mesin harus mempertahankan lebar (jangan melewati batas kanan).

Encode riwayat dengan membalik konfigurasi berindeks ganjil (mulai $C_0$ indeks nol):

```math
C_0\# C_1^R\# C_2\# C_3^R\#\cdots.
```

Reversal ($w^R$) adalah urutan simbol yang dibalik, bukan invers komputasi.

Jika membandingkan dua konfigurasi searah dengan satu tumpukan, simbol awal konfigurasi pertama berada di dasar bagian tumpukan setelah seluruh blok dipush, sehingga tidak langsung cocok dengan simbol awal konfigurasi kedua. Membalik setiap konfigurasi kedua membuat urutan pop bertepatan dengan urutan baca blok berikutnya.

Validitas seluruh riwayat membutuhkan:

1. Format dan orientasi setiap blok benar, separator tepat, minimal satu konfigurasi.
2. Konfigurasi pertama merupakan konfigurasi awal M(w) dengan blank padding sah.
3. Konfigurasi terakhir memiliki keadaan penerima.
4. Setiap pasangan konfigurasi bertetangga mempunyai lebar sama dan merupakan satu langkah transisi sah.

Setiap kegagalan salah satu syarat membuat kata bukan kode riwayat menerima yang benar.

### Tiga pemeriksaan kesalahan reguler

Format konfigurasi maju adalah pola $L\,\Gamma^*\,Q\,\Gamma^+\,R$ dengan tepat satu simbol keadaan; konfigurasi terbalik adalah pola reversal dari format ini. Simbol keadaan, pita, dan batas dibuat disjoint.

Susunan blok orientasi selang-seling adalah bahasa reguler karena pola blok reguler dan alternasi dapat dipantau oleh kontrol berhingga.

Konfigurasi awal w adalah kata tetap bagian input dan keadaan awal, diikuti sekumpulan blank padding yang boleh bervariasi. Ini pola reguler; pemeriksaan hingga separator pertama dapat dilakukan DFA.

Konfigurasi akhir harus mengandung keadaan penerima pada posisi yang benar. Karena hanya blok terakhir yang diperiksa, DFA dapat menyimpan status apakah blok yang sedang dibaca memuat keadaan acc, lalu memperbarui status ketika memasuki blok berikut. Saat input habis, lihat status blok terakhir. Ini juga pemeriksaan reguler.

Maka himpunan kata dengan format salah, awal salah, atau akhir bukan acc adalah union bahasa reguler. Sebuah PDA dapat mengenali masing-masing (CFL mencakup semua regular).

### Hubungan lokal dua konfigurasi

Untuk konfigurasi maju dengan lebar sama, pasangkan simbol posisi demi posisi. Definisikan alfabet pasangan $\Lambda\times\Lambda$ dengan $\Lambda$ alfabet penulisan konfigurasi. Untuk dua kata sama panjang $C,D$, $\operatorname{zip}(C,D)$ adalah kata pasangan $(C_1,D_1),(C_2,D_2),\ldots$.

Satu langkah yang sah pada pita berpadding diperoleh melalui satu penggantian lokal berpanjang sama:

- Gerak kanan normal mengganti $qa c$ dengan $b r c$, keduanya panjang tiga.
- Gerak kiri normal mengganti $cqa$ dengan $rcb$, keduanya panjang tiga.
- Pada batas kiri dengan konvensi stay, $Lqa$ menjadi $Lrb$, panjang sama.
- Gerak stay biasa mengganti $qa$ dengan $rb$, panjang dua.
- Tidak ada aturan memperluas batas kanan dalam riwayat berpadding; riwayat dengan lebar terlalu kecil dianggap tidak sah, tetapi setiap penerimaan asli mempunyai padding cukup.

Di luar potongan lokal, simbol tetap persis sama.

Maka himpunan zip yang merepresentasikan satu langkah sah merupakan bahasa reguler: union berhingga dari pola pasangan simbol yang identik sebelum aturan, kemudian daftar pasangan tetap untuk salah satu aturan rewriting yang diizinkan, kemudian pasangan identik setelahnya. Pola pasangan identik dapat ditulis sebagai star dari himpunan berhingga $\{(a,a):a\in\Lambda\}$. Selain itu pemeriksaan kedua komponen masing-masing adalah konfigurasi maju sah dapat dilakukan dengan DFA produk. Karena setiap potongan aturan mengandung simbol keadaan dan konfigurasi sah hanya memiliki satu keadaan, tidak mungkin mencocokkan sebuah posisi aturan yang salah konteks.

Tidak ada aturan dari keadaan terminal. Maka jika sebuah blok terminal diikuti blok lain, zip bukan langkah sah.

Kita juga membutuhkan kebalikan urutan zip. Reversal dari bahasa reguler reguler: dari DFA buat NFA dengan semua panah dibalik, awal baru epsilon ke semua penerima lama, dan awal lama menjadi satu-satunya penerima. Lintasan berbalik membuktikan bahasa reversal. Maka untuk setiap orientasi pembacaan, tersedia DFA yang mengecek apakah zip merepresentasikan langkah sah.

### PDA pencari kesalahan pada pasangan

Bangun PDA yang secara nondeterministik memilih salah satu pasangan blok bertetangga $i,i+1$ untuk diuji, menggunakan kontrol yang menghitung paritas indeks blok (dua keadaan).

PDA melakukan:

1. Lewati blok awal sampai memilih suatu blok $i$.
2. Push seluruh simbol blok itu dalam urutan yang dibaca ke tumpukan.
3. Setelah separator, baca blok $i+1$ sambil mem-pop satu simbol per simbol input dan mengirim pasangan terpop-terbaca ke DFA pemeriksa zip.
4. Jika panjang kedua blok tidak sama, cabang menerima setelah mengonsumsi input tersisa. Jika panjang sama, cek apakah DFA zip menyatakan langkah **tidak sah** (gunakan komplemen dari DFA total pengecek sah). Jika tidak sah, cabang menerima setelah melewati sisa input; jika sah, cabang menolak.
5. Bila tidak ada blok kedua, cabang pilihan tersebut menolak; masalah format akan ditangani cabang reguler.

Mengapa zip sejajar? Jika $i$ genap, blok pertama dibaca maju, maka pop membaca $C_i$ mundur. Blok berikut dibaca terbalik $C_{i+1}^R$. Kedua aliran berada dalam urutan kanan-ke-kiri yang sama, jadi pakai DFA reversal zip. Jika $i$ ganjil, blok pertama dibaca terbalik, pop menghasilkan maju, blok kedua dibaca maju, jadi pakai DFA zip biasa.

Kontrol PDA menyimpan keadaan DFA pemeriksa zip dan indeks paritas. Tumpukan hanya menyimpan satu blok, dan pengujian pasangan memakai satu pop per simbol berikutnya. Ini sah sebagai PDA.

Jika panjang berbeda, deteksi separator/akhir blok kedua sebelum tumpukan habis, atau tumpukan habis sebelum blok kedua selesai. Ini membuktikan pasangan konfigurasi tidak dapat menjadi langkah berlebar tetap yang benar.

**Arah bukti kebenaran:** untuk kata yang lolos pemeriksaan format, awal dan akhir, jika ada kesalahan transisi, terdapat pilihan nondeterministik yang memilih pasangan salah dan menerima. Sebaliknya jika seluruh pasangan sah, setiap cabang pemilih pasangan yang benar menolak, tidak ada perbedaan panjang dan tidak ada regex pemeriksaan yang salah; tidak ada cabang menerima. Maka cabang ini menerima tepat riwayat yang memiliki langkah tidak sah, pada domain format sah.

Jika ingin menjamin cabang pemeriksa berjalan hanya pada kata berformat sah, jalankan DFA format paralel dalam produk PDA–DFA, seperti closure CFL ∩ regular.

### Menggabungkan semua kesalahan

Gabungkan PDA pencari pasangan salah dengan tiga pengenal reguler kesalahan format/awal/akhir melalui pilihan epsilon (union). Bahasa gabungan:

```math
B_{M,w}=\Lambda_{\mathrm{code}}^*\setminus H_{M,w},
```

dengan $H_{M,w}$ himpunan **seluruh** kode riwayat menerima benar berpadding.

Mengapa persis? Kata bukan riwayat benar pasti melanggar salah satu empat syarat. Setiap syarat yang gagal punya cabang pemeriksa menerima; kata riwayat benar tidak melanggar dan tak ada cabang menerima.

Kita telah membangun PDA untuk $B_{M,w}$. Dengan konstruksi PDA→CFG bab sebelumnya, ubah PDA menjadi CFG $G_{M,w}$ efektif dan berhingga. Walaupun bahasa riwayat benar sendiri tidak otomatis CFL, komplemen riwayat tersebut dalam pengodean ini merupakan CFL karena ada pencarian nondeterministik satu kesalahan lokal.

### Reduksi universalitas

Jika M menerima w, ada riwayat berhingga yang benar; pilih padding cukup sehingga semua langkah muat. Maka $H_{M,w}\ne\varnothing$, sehingga $L(G_{M,w})\ne\Lambda_{\mathrm{code}}^*$.

Jika M tidak menerima w, tidak ada riwayat menerima benar. Maka $H_{M,w}=\varnothing$ dan grammar universal.

Dengan kode input rusak diarahkan ke grammar tetap yang membangkitkan semua kata, fungsi pembangun grammar memberikan

```math
\overline{A_{TM}}\le_m ALL_{\mathrm{CFG}},
\qquad
A_{TM}\le_m\overline{ALL_{\mathrm{CFG}}}.
```

Karena komplemen A tidak recognizable, ALL_CFG tidak recognizable, sehingga undecidable.

Komplemen ALL_CFG justru recognizable: untuk grammar sah, enumerasi seluruh kata dan jalankan pemutus membership CFG pada setiap kata; jika ada kata yang ditolak grammar, terima kode grammar. Kode rusak diterima langsung (karena tidak termasuk ALL). Jika grammar universal, tidak ada kata gagal dan pengenal tidak menerima.

Maka ALL_CFG co-recognizable tetapi tidak recognizable.

### Transfer ke kesetaraan CFG

Definisikan $EQ_{\mathrm{CFG}}=\{\langle G_1,G_2\rangle:L(G_1)=L(G_2)\}$.

Untuk setiap grammar sah G dengan alfabet terminal $\Sigma$, bangun grammar $G_{\mathrm{all}}$ yang menghasilkan $\Sigma^*$, misalnya awal $T$, aturan $T\to aT$ untuk setiap terminal a dan $T\to\varepsilon$.

Maka

```math
\langle G\rangle\in ALL_{\mathrm{CFG}}
\iff \langle G,G_{\mathrm{all}}\rangle\in EQ_{\mathrm{CFG}}.
```

Untuk kode G rusak (bukan anggota ALL), petakan ke pasangan dua grammar tetap dengan bahasa berbeda. Fungsi total berhingga. Jadi $ALL_{\mathrm{CFG}}\le_m EQ_{\mathrm{CFG}}$, sehingga EQ_CFG tidak recognizable dan undecidable.

Komplemen EQ_CFG recognizable: untuk grammar sah, daftar kata atas alfabet bersama dan uji membership pada masing-masing CFG (decidable). Jika hasil berbeda, kata itu saksi ketidakekuivalenan dan terima. Jika alfabet kode harus disamakan, interpretasikan bahasa pada union alfabet; uji kata yang mengandung simbol luar alfabet suatu grammar memberi tidak. Kode rusak juga terima bagi komplemen penuh. Maka EQ_CFG co-recognizable.

Perhatikan kontras dengan $EQ_{TM}$: untuk CFG, kita punya pemutus membership sehingga kata pembeda dapat diverifikasi; untuk TM umum, satu mesin mungkin loop, sehingga ketidakekuivalenan tidak recognizable secara umum.

## PCO07.10 — Teorema rekursi dan batas logika formal

### Menulis program yang mengetahui deskripsinya sendiri

Dalam bukti diagonal A_TM, mesin D tidak perlu mengetahui kode dirinya secara otomatis; pembukti memberikan kode itu sebagai input.

Tetapi ada hasil lebih kuat yang disebut teorema rekursi Kleene (recursion theorem). Dengan pengodean dan mekanisme penyisipan konstanta yang sesuai, mesin dapat dirancang sehingga perilakunya bergantung pada **kode dirinya sendiri**.

Ini bukan instruksi sihir. Konstruksi memanfaatkan kemampuan membuat program dari data berhingga serta interpreter universal.

### Lemma penyisipan parameter

Ambil program berkode e yang bekerja pada pasangan $(x,y)$.

Ada fungsi total computable $s(e,x)$ yang mengembalikan kode program satu-input, dengan perilaku ketika diberi y:

```math
M_{s(e,x)}(y)\simeq M_e(\langle x,y\rangle).
```

Notasi $\simeq$ berarti perilaku parsial sama: jika sisi kanan menghasilkan output terminal tertentu, sisi kiri menghasilkan output sama; jika sisi kanan berjalan tak hingga, sisi kiri juga demikian. Untuk pengenal, perilaku terminal menerima/menolak dipertahankan bila wrapper disusun menirunya.

Konstruksi: keluarkan kode mesin wrapper yang menyimpan string konstanta x dan kode e; pada runtime diberi y, bentuk pasangan $(x,y)$ lalu gunakan interpreter universal menjalankan e. Membuat wrapper hanya operasi string berhingga, sehingga s total. Untuk e tidak valid, gunakan kode mesin tetap yang menolak atau loop sesuai konvensi interpreter, sehingga fungsi tetap total pada semua string.

Ini versi penyisipan parameter dari prinsip s-m-n. Kita tidak membutuhkan detail notasi Gödel penuh untuk menggunakannya.

### Teorema rekursi: versi prosedur deskripsi sendiri

Misalkan F adalah suatu program dua-input yang bekerja pada pasangan (deskripsi program, data). Maka ada program R yang pada setiap input y mempunyai perilaku sama dengan F saat diberi kode R dan y:

```math
M_R(y)\simeq F(\langle R\rangle,y).
```

Bukti konstruktif:

1. Buat program dua-input P yang pada $(x,y)$ menghitung $s(x,x)$, lalu menjalankan F pada pasangan $(s(x,x),y)$.
2. Ambil $p=\langle P\rangle$ (ini kode berhingga yang ditentukan setelah P dibangun).
3. Definisikan $r=s(p,p)$, yaitu kode wrapper P dengan input pertama tetap p. Sebut program berkode r sebagai R.

Untuk setiap y,

```math
M_R(y)\simeq M_P(p,y)
\simeq F(s(p,p),y)=F(r,y).
```

Karena r adalah kode R, persis perilaku yang diinginkan.

Tidak ada pengetahuan tentang deskripsi R yang dibutuhkan ketika kita mula-mula menulis P. P hanya mengetahui fungsi pembuat wrapper s dan memperlakukan input pertama sebagai data. Penyisipan kode P setelah konstruksi menutup referensi diri.

### Versi titik tetap perilaku

Jika f adalah fungsi total computable yang mengubah setiap kode program menjadi kode program sah (atau memakai konvensi default bagi kode rusak), ada program R dengan

```math
M_R(y)\simeq M_{f(\langle R\rangle)}(y)
\quad\text{untuk semua }y.
```

Pakai teorema sebelumnya pada prosedur F(x,y) yang menghitung f(x), lalu menjalankan program berkode f(x) pada y.

Titik tetap di sini **kesetaraan perilaku**, bukan klaim bahwa string kode R identik dengan f(kode R). Sebuah transformasi dapat mengubah nama keadaan atau menambah instruksi tidak terjangkau tanpa mengubah perilaku. Teorema menjamin ada program yang tidak berubah perilakunya di bawah transformasi computable itu.

### Program perekam deskripsi (quine)

Sebagai aplikasi, pilih F(x,y) yang mengabaikan y dan mencetak x lalu berhenti. Teorema menghasilkan R yang pada seluruh input mencetak kode dirinya sendiri.

Program demikian kadang disebut *quine*, merujuk pada W. V. O. Quine. Ia tidak perlu membaca file sumbernya secara khusus; penyisipan parameter dapat menyusun kode self-reproducing melalui representasi data.

Contoh ini murni teori konstruksi program, tidak berarti kita perlu menerapkan kode self-replikasi pada sistem nyata.

### Pembuktian lain ketakterputusan A_TM

Andaikan H pemutus A_TM.

Definisikan F(x,y): jalankan H pada pasangan kode x dan input y. Jika H menjawab menerima, tolak; jika H menjawab tidak menerima, terima.

Teorema rekursi memberi R yang pada y menjalankan F dengan kode R sebagai x. Maka

```math
R\text{ menerima }y
\iff H(\langle R,y\rangle)\text{ menjawab tidak}
\iff R\text{ tidak menerima }y.
```

Kontradiksi. Ini versi pembuktian yang langsung menggunakan mesin dengan akses deskripsi dirinya melalui konstruksi, bukan self-input seperti diagonal dasar.

### Minimalitas deskripsi bahasa

Sebut kode TM minimal bagi suatu bahasa jika tidak ada kode lebih pendek yang mengenali bahasa sama. Jika beberapa kode sama panjang dan paling pendek, semuanya boleh kita sebut minimal (judul MIN menggunakan minimal panjang, bukan urutan unik).

Definisikan

```math
MIN_{TM}=\{\langle M\rangle:
\text{tidak ada kode TM lebih pendek dengan bahasa }L(M)\}.
```

Ada tak hingga banyak bahasa TM yang berbeda, misalnya setiap bahasa singleton berisi string berbeda. Karena setiap bahasa dikenali oleh setidaknya satu kode, ada kode terpendek bagi masing-masing. Maka MIN_TM memiliki tak hingga anggota, dan panjang anggotanya tak berbatas (hanya berhingga kata sampai panjang tetap).

**Teorema:** MIN_TM tidak recognizable.

Andaikan MIN_TM recognizable. Maka ada enumerator E untuknya.

Gunakan teorema rekursi guna membuat mesin R yang pada input y:

1. Mendapat kode dirinya r melalui konstruksi parameter.
2. Menjalankan E sampai menemukan kode minimal m dengan panjang $|m|>|r|$.
3. Menyimulasikan mesin berkode m pada input y.

Pencarian tahap 2 pasti selesai karena panjang kode MIN tak berbatas dan enumerator mencetak semua anggota. Pilihan m yang pertama ditemukan tetap untuk r tertentu, tidak bergantung pada y.

Maka $L(R)=L(M_m)$ tetapi r lebih pendek daripada m. Ini bertentangan dengan minimalitas m. Jadi enumerator E tidak ada, dan MIN_TM tidak recognizable.

Perhatikan definisi minimal ini menyangkut panjang deskripsi bagi **bahasa**, bukan program yang menggunakan paling sedikit waktu atau ruang. Bukti ini mengikuti struktur Lecture 11 hlm. 9.

### Dari mesin menuju logika formal

Turing dalam §11 makalahnya menurunkan ketakterpecahan *Entscheidungsproblem*, masalah keputusan umum logika predikat tingkat pertama, melalui pengodean perilaku mesin ke formula. Ia menggunakan predikat tentang waktu konfigurasi, posisi kepala, simbol di petak, keadaan, serta relasi penerus, dan membangun formula yang dapat dibuktikan tepat ketika mesin mencetak simbol tertentu. Karena tes umum pencetakan telah dibuktikan mustahil dalam §8, pemutus umum provabilitas formula yang dimaksud tidak mungkin.

Ini bukan klaim bahwa setiap jenis logika tidak dapat diputuskan. Fragments dengan batas tertentu bisa decidable, dan logika proposisional memang semantik validitasnya dapat diputuskan melalui tabel kebenaran karena jumlah variabel dalam formula berhingga.

Di sini kita memberikan batas yang lebih umum secara pedagogis melalui enumerasi bukti dan representasi aritmetis komputasi, dengan hipotesis yang disebutkan eksplisit. Pembuktian lengkap pengodean logika orde pertama ala Turing atau teori aritmetisasi Gödel tidak boleh dianggap otomatis hanya dari pembahasan singkat ini.

### Kebenaran dan keterbuktian

Bedakan dua hal:

- **Keterbuktian** bersifat sintaktis: terdapat deret formula berhingga yang mengikuti aksioma dan aturan inferensi formal.
- **Kebenaran** terhadap suatu interpretasi/model bersifat semantis: formula menyatakan sifat yang benar pada objek yang ditafsirkan, misalnya bilangan natural standar.

Jika sistem bukti efektif (aksioma dapat dienumerasi efektif dan aturan pembuktiannya dapat diperiksa efektif), maka himpunan teorema dapat dienumerasi efektif. Kita dapat mendata semua kandidat bukti berhingga dengan bukti akses aksioma jika aksioma hanya enumerable, dan memeriksa langkah sesuai aturan. Dovetail memastikan semua bukti yang sah akhirnya ditemukan. Jadi teorema yang terbukti merupakan himpunan recognizable.

Jika sistem *sound* terhadap model yang dimaksud, setiap formula terbukti benar pada model itu. Ini lebih kuat daripada sekadar konsistensi sintaktis (tidak membuktikan formula dan negasinya sekaligus); konsistensi sendiri tidak menjamin kebenaran seluruh teorema pada interpretasi standar.

*Lengkap terhadap model yang dimaksud* berarti setiap kalimat yang benar pada model itu dapat dibuktikan. Berbeda dari teorema kelengkapan logika orde pertama Gödel, yang menyangkut validitas pada seluruh model dibanding provabilitas logis, bukan kelengkapan teori aritmetika standar.

### Batas sistem efektif yang mampu menyatakan halting

Andaikan sistem formal T memenuhi:

- teorema T dapat dienumerasi efektif;
- T sound untuk pernyataan aritmetika tentang riwayat menerima;
- terdapat pengodean efektif dari setiap pasangan mesin/input $x$ menjadi kalimat tertutup $H_x$ yang benar pada bilangan natural standar tepat ketika mesin terkait **menerima** input tersebut;
- T lengkap bagi semua kalimat $H_x$ atau negasinya yang benar (asumsi yang akan kita bantah).

Dalam teori aritmetika yang cukup ekspresif, $H_x$ dapat merepresentasikan "ada kode riwayat menerima berhingga yang valid". Untuk menggunakan argumen ini, memang harus ada representasi efektif predikat riwayat sebagai relasi aritmetis; ini syarat pengodean, bukan konsekuensi dari bahasa yang arbitrer.

Sekarang untuk menentukan $x\in A_{TM}$, bentuk $H_x$ dan negasinya. Enumerasi seluruh teorema T. Bila $H_x$ ditemukan, jawab ya. Bila $\neg H_x$ ditemukan, jawab tidak.

Soundness memastikan jawaban yang ditemukan benar. Kelengkapan pada kalimat-kalimat ini memastikan salah satunya akhirnya muncul. Maka algoritma akan memutuskan A_TM. Tetapi A_TM tidak decidable. Kontradiksi.

Jadi tidak ada sistem efektif sound yang membuktikan seluruh kebenaran (beserta negasi yang benar) tentang keluarga komputasi tersebut. Di bawah hipotesis ini, ada kalimat benar yang tidak terbukti dalam T.

Ini argumentasi ketidaklengkapan komputasional; bukan reproduksi seluruh teorema Gödel pertama dalam formulasi terkuat yang hanya mengasumsikan konsistensi serta kekuatan teori tertentu. Teorema Gödel–Rosser dan syarat aritmetisasinya lebih halus.

### Gagasan refleksi dari Lecture 11

Dengan mesin self-description, dapat juga membentuk konstruksi untuk sistem formal efektif sound yang cukup mampu mengekspresikan pernyataan tentang mesin: mesin R mengetahui kode dirinya, lalu mencari bukti formal bahwa R tidak menerima input tetap, dan jika bukti ditemukan, justru menerima.

Secara skema, bila teori T membuktikan pernyataan "R tidak menerima input tetap", R akan menemukan bukti itu dan menerima, bertentangan dengan soundness. Maka bukti tersebut tidak dapat muncul. Akibatnya R tidak menerima, sehingga pernyataan nonpenerimaan itu benar pada model yang dimaksud, tetapi tidak terbukti oleh T.

Untuk membuat konstruksi ini benar-benar formal, fungsi yang menerjemahkan kode mesin dan input ke kalimat aritmetis harus computable dan maknanya benar, enumerasi bukti harus efektif, dan soundness harus berlaku pada kalimat yang digunakan. Teorema rekursi menyediakan referensi diri yang sah. Tanpa hipotesis itu, "kalimat tentang dirinya" hanya metafora.

Tidak ada kontradiksi bahwa sebuah pernyataan dapat benar tetapi tak terbukti pada suatu sistem formal tertentu. Keterbuktian bergantung pada aksioma dan aturan sistem itu. Menambah aksioma dapat memperluas apa yang terbukti, tetapi setiap sistem baru efektif dengan kekuatan dan soundness serupa menghadapi batas yang sesuai.

**Peta sumber.** Lecture 9 hlm. 9–10 memuat E_TM dan kedua sisi EQ_TM. Lecture 10 hlm. 4–8 riwayat dan LBA, hlm. 9–10 PCP, hlm. 11 universalitas CFG, hlm. 14 penghapusan syarat kartu awal; konstruksi domino lokal, invariant penutup dan zip dibuktikan mandiri. Lecture 11 hlm. 3–9 rekursi, titik tetap, MIN_TM; hlm. 11–12 sketsa ketidaklengkapan. Turing §11 hlm. 259–263 menghubungkan perilaku mesin dengan provabilitas formula logika. Piccinini Appendix hlm. 284–285 menggunakan pengodean dan komputabilitas aritmetis sebagai dasar hasil terkait. Detail aritmetisasi Gödel dan kode sejarah komputasi lebih luas dicadangkan untuk unit pemetaan berikut.

## Latihan bertahap

### A — Ekuivalensi dan ketakterkenalan (1–10)

1. Jelaskan perbedaan ekuivalensi bahasa pengenal dengan kesamaan seluruh perilaku acc/rej/loop.
2. Beri dua TM dengan bahasa sama tetapi perilaku pada bukan anggota berbeda.
3. Apa bahasa mesin Z yang selalu menolak dan U yang selalu menerima?
4. Pada wrapper N yang mensimulasikan M(w) dan menerima semua input jika virtual menerima, apa bahasanya bila virtual loop?
5. Untuk membuktikan EQ_TM tidak recognizable, mengapa N dipasangkan dengan Z?
6. Untuk membuktikan komplemen EQ_TM tidak recognizable, mengapa N dipasangkan dengan U?
7. Dalam reduksi $\overline{A_{TM}}\le_m EQ_{TM}$, bagaimana masukan kode rusak dipetakan?
8. Dalam reduksi $\overline{A_{TM}}\le_m\overline{EQ_{TM}}$, bagaimana masukan kode rusak dipetakan?
9. Mengapa menemukan kata yang diterima oleh mesin pertama belum otomatis memberi saksi bahwa dua mesin berbeda bahasa?
10. Bila dua mesin dijanjikan pemutus, berikan semidecision ketidakekuivalenan pada domain janji tersebut.

### B — Riwayat dan LBA (11–20)

11. Sebutkan empat syarat suatu kode menjadi riwayat menerima sah.
12. Dalam konfigurasi $LabqacR$, dengan $a,b,c$ simbol pita, simbol mana yang dibaca kepala?
13. Jika LBA mempunyai tiga keadaan, lima simbol pita, dan empat petak yang dapat dikunjungi, hitung batas jumlah konfigurasi.
14. Mengapa pengulangan konfigurasi pada LBA deterministik menandakan penerusan siklik?
15. Mengapa pengulangan konfigurasi pada satu cabang LBA nondeterministik tidak cukup menolak seluruh input?
16. Jelaskan cara memutuskan acceptance LBA nondeterministik lewat graf konfigurasi.
17. Mengapa suatu riwayat menerima mesin pita tak terbatas dapat diencode dalam konfigurasi lebar sama dengan padding?
18. Dalam konstruksi E_LBA, apakah LBA menerima input w asli atau kode riwayat M(w)? Jelaskan.
19. Jika M(w) tidak menerima, apa bahasa LBA verifier riwayat M(w)?
20. Mengapa decidability acceptance LBA tidak menyebabkan decidability kekosongan LBA?

### C — PCP (21–32)

21. Definisikan kecocokan PCP termasuk syarat nonkosong dan pengulangan kartu.
22. Periksa apakah pasangan kartu $(a,ab)$ dan $(ba,a)$ mempunyai kecocokan dengan urutan $1,2$.
23. Jika instance hanya kartu $(ab,ba)$, apakah ada kecocokan? Jelaskan dari simbol pertama.
24. Beri algoritma pengenal PCP.
25. Apa perbedaan MPCP dan PCP?
26. Dalam konstruksi MPCP dari TM, tulis aturan rewriting lokal untuk transisi $(q,a)\mapsto(r,b,R)$ bila simbol petak kanan c.
27. Tulis aturan ketika transisi kanan pada soal 26 terjadi pada petak terakhir sebelum penanda batas kanan.
28. Tulis aturan rewriting untuk transisi kiri normal dengan simbol c di petak kiri.
29. Mengapa kartu salin untuk simbol keadaan tidak disediakan?
30. Apa fungsi aturan pembersihan dekat $q_{\mathrm{acc}}$?
31. Hitung $\ell(abc)$ dan $r(abc)$ untuk desinkronisasi penanda star, periksa identitas $\ell(w)*=*r(w)$.
32. Mengapa kartu biasa pada transformasi MPCP→PCP tidak boleh menjadi kartu pertama untuk kecocokan nonkosong?

### D — Universalitas CFG (33–42)

33. Mengapa encoding riwayat membalik konfigurasi berindeks ganjil untuk pengujian PDA?
34. Beri tiga kesalahan riwayat yang dapat diperiksa oleh DFA.
35. Definisikan zip dua kata sama panjang dan hitung zip $(abc,axc)$.
36. Mengapa zip satu langkah TM berpadding sah dapat dikenali DFA?
37. Dalam PDA pembanding pasangan blok, apa yang terjadi bila blok kedua lebih panjang dari blok pertama?
38. Jika seluruh pasangan konfigurasi sah dan format/awal/akhir juga benar, apakah PDA pencari kesalahan menerima?
39. Jika M menerima w, apakah grammar komplemen-riwayat universal? Jelaskan.
40. Jika M tidak menerima w, apakah grammar tersebut universal?
41. Mengapa ALL_CFG tidak recognizable, bukan hanya undecidable?
42. Tunjukkan reduksi ALL_CFG ke EQ_CFG dan cara mengenali komplemen EQ_CFG.

### E — Rekursi dan batas logika (43–50)

43. Nyatakan makna fungsi penyisipan parameter $s(e,x)$.
44. Dalam pembuktian teorema rekursi, mengapa $r=s(p,p)$ memiliki kode berhingga yang dapat dihitung?
45. Jelaskan perbedaan titik tetap perilaku program dengan titik tetap string kode.
46. Bagaimana teorema rekursi menghasilkan program yang mencetak kode dirinya sendiri?
47. Mengapa MIN_TM memiliki kode minimal dengan panjang arbitrer besar?
48. Dalam bukti MIN_TM tidak recognizable, apa kontradiksi dari mesin R menyimulasikan kode minimal m yang lebih panjang daripada kode R?
49. Bedakan soundness, konsistensi, dan kelengkapan relatif terhadap model natural standar dalam diskusi formal.
50. Apa yang perlu dijamin agar prosedur menunggu bukti $H_x$ atau $\neg H_x$ menjadi pemutus?

## Pembahasan latihan

### A

1. Ekuivalensi bahasa berarti menerima tepat himpunan input sama. Perilaku acc/rej/loop penuh juga membedakan penolakan eksplisit dan ketidakberhentian, yang pada bahasa pengenal sama-sama tidak menerima.
2. Ambil mesin selalu menolak dan mesin selalu loop. Keduanya mengenali bahasa kosong tetapi perilaku setiap input berbeda.
3. $L(Z)=\varnothing$ dan $L(U)=\Sigma^*$.
4. $L(N)=\varnothing$, karena untuk setiap input N terus menyimulasikan M(w) tanpa mencapai penerimaan.
5. Kita ingin sumber $\overline{A_{TM}}$ (tidak recognizable) dipetakan ke EQ_TM dengan status sama. Jika M tidak menerima w, bahasa N kosong, tepat sama dengan Z. Jika M menerima, N universal, berbeda dari Z.
6. Jika M tidak menerima w, N kosong dan U universal, sehingga pasangan tidak ekuivalen. Jika M menerima, N universal sama dengan U. Jadi sumber komplemen A dipetakan ke komplemen EQ.
7. Kode rusak bukan anggota A, jadi anggota komplemen sumber. Petakan ke pasangan $\langle Z,Z\rangle$ yang ekuivalen, anggota target EQ.
8. Petakan ke pasangan $\langle Z,U\rangle$ yang tidak ekuivalen, anggota komplemen EQ, sesuai status kode rusak pada komplemen A.
9. Agar menjadi kata pembeda, kata harus diterima tepat oleh satu mesin. Penerimaan pertama dapat diperiksa lewat jejak berhingga, tetapi mesin kedua mungkin belum menerima karena membutuhkan lebih banyak langkah atau karena loop selamanya. Tidak ada uji negatif umum yang langsung selesai.
10. Daftar seluruh kata w, jalankan kedua mesin pada w sampai terminal (dijamin oleh janji pemutus), lalu bandingkan keputusan. Jika berbeda, terima pasangan. Jika bahasa berbeda, sebuah kata pembeda akhirnya diperiksa; jika sama, pencarian berlanjut. Ini semidecision ketidakekuivalenan hanya dalam domain janji, bukan validator apakah kedua mesin benar-benar pemutus.

### B

11. (1) Format konfigurasi dan separator sah, (2) konfigurasi awal tepat untuk M,w, (3) setiap pasangan bertetangga merupakan satu langkah sah, (4) konfigurasi akhir menerima.
12. Keadaan q berada tepat sebelum simbol terbaca. Pada $LabqacR$, kepala membaca huruf $a$ yang muncul langsung setelah q, bukan huruf $a$ pertama.
13. $qmg^m=3\cdot4\cdot5^4=12\cdot625=7.500$ konfigurasi maksimum (dalam konvensi kepala hanya pada petak kerja).
14. Jika konfigurasi lengkap sama pada dua waktu dan mesin deterministik, penerus masing-masing sama. Induksi menunjukkan seluruh urutan selanjutnya berulang dengan periode selisih dua waktu itu. Bila belum terminal dalam segmen itu, tidak akan tiba di terminal baru.
15. Cabang yang mengulang hanya salah satu pilihan. Mungkin ada cabang lain dari konfigurasi sama menuju penerima. Penerimaan nondeterministik memakai keberadaan satu lintasan, jadi perlu memeriksa semua konfigurasi yang terjangkau, bukan menolak karena satu cabang berputar.
16. Enumerasi konfigurasi sah dari ruang petak berhingga serta keadaan. Dari awal, BFS seluruh transisi sah dan tandai konfigurasi baru. Jika penerima ditandai, terima. Bila frontier habis tanpa penerima, tolak. Jumlah simpul dibatasi K, jadi berhenti.
17. Riwayat menerima memiliki berhingga banyak langkah dan hanya berhingga banyak posisi yang dikunjungi. Pilih lebar pita lebih besar daripada posisi terbesar yang disentuh, juga cukup memuat input. Isikan blank di posisi lain yang tidak disentuh. Semua konfigurasi dapat dinyatakan dengan panjang sama, dan seluruh transisi tetap berlaku.
18. Kode riwayat M(w) menjadi masukan LBA. Deskripsi M dan w merupakan konstanta pada validator. Batas ruang LBA bergantung pada panjang kode riwayat itu, sehingga tersedia ruang untuk memeriksa data yang diberikan.
19. Kosong. Tidak ada riwayat menerima sah jika M(w) tidak menerima.
20. Acceptance menjawab satu input berhingga, sedangkan kekosongan menanyakan keberadaan input yang diterima di antara tak hingga kata panjang berbeda. Reduksi riwayat menunjukkan ada input diterima LBA verifier iff M(w) menerima; pemutus emptiness akan memutuskan A_TM.

### C

21. Ada urutan indeks kartu panjang $t\ge1$, indeks boleh digunakan berulang kali, sehingga konkatenasi bagian atas urutan sama persis dengan bagian bawah. Urutan kosong tidak diperbolehkan.
22. Atas $a\,ba=aba$; bawah $ab\,a=aba$. Sama, jadi kecocokan.
23. Tidak. Setiap urutan nonkosong dimulai kartu tunggal itu, sehingga kata atas dimulai a dan kata bawah dimulai b. Perbedaan pertama tidak dapat diperbaiki dengan menambah sufiks.
24. Enumerasi seluruh urutan indeks nonkosong menurut panjang, kemudian urutan leksikografis indeks. Pada setiap urutan, hitung kata atas/bawah dan bandingkan. Jika sama terima. Jika tidak ada kecocokan, proses tidak pernah menerima; kode instance rusak ditolak.
25. MPCP mewajibkan sebuah kartu khusus (biasanya indeks 1) menjadi posisi pertama urutan solusi. PCP biasa tidak menentukan kartu awal.
26. $qac\to brc$: tulis b pada petak semula, pindah keadaan r tepat sebelum simbol c tetangga kanan.
27. $qaR\to brBR$: tambahkan satu blank B di sebelah kanan simbol b, lalu posisikan r sebelum blank baru, pertahankan batas R setelahnya.
28. $cqa\to rcb$: kepala berpindah ke simbol c di kiri, dan simbol lama a telah ditulis b.
29. Setiap blok konfigurasi punya tepat satu simbol keadaan. Tanpa kartu salin keadaan, membentuk blok di sisi atas memaksa memakai satu kartu rewriting yang memproses keadaan, sehingga segmen kartu merepresentasikan langkah mesin atau pembersihan yang benar. Jika keadaan boleh disalin begitu saja, blok dapat melewati aturan tanpa langkah; konstruksi yang kita gunakan menghindari itu.
30. Setelah M benar-benar mencapai acc, aturan pembersihan menghapus simbol-simbol bersebelahan hingga konfigurasi menjadi $q_{\mathrm{acc}}$ tunggal. Ini membuat satu pola penutup tetap yang dapat menyelesaikan kecocokan. Sebelum acc tidak ada aturan pembersihan, jadi kecocokan tidak dapat memicu akhir tanpa penerimaan.
31. $\ell(abc)=*a*b*c$, $r(abc)=a*b*c*$. Maka $\ell(w)*=*a*b*c*=*r(w)$.
32. Untuk setiap kartu biasa dengan kata asli nonkosong, sisi atas diawali star segar sedangkan sisi bawah diawali simbol alfabet lama. Jika menjadi kartu pertama, dua karakter awal berbeda sehingga tidak dapat diperbaiki. Kartu end juga mismatch sebagai awal. Hanya kartu start khusus mempunyai penanda awal yang cocok di kedua sisi.

### D

33. Setelah blok pertama dipush, pop mengeluarkan simbol dalam urutan terbalik dari cara blok itu dibaca. Membalik orientasi blok kedua memastikan aliran simbol yang dibaca dari input searah dengan aliran simbol yang dipop, sehingga PDA dapat membandingkan pasangan posisi sejajar.
34. Format atau orientasi blok salah; konfigurasi pertama bukan awal M(w) berpadding; konfigurasi akhir tidak memiliki keadaan acc. Masing-masing pola dapat diperiksa dengan kontrol berhingga.
35. $\operatorname{zip}(C,D)$ adalah urutan pasangan simbol pada posisi yang sama jika panjangnya sama. Hasil zip $(abc,axc)$ ialah $(a,a)(b,x)(c,c)$.
36. Langkah mesin hanya mengubah potongan lokal berpanjang sama, dari salah satu aturan berhingga. Di luar potongan, pasangan simbol identik. Maka bahasa zip merupakan union pola berhingga: pasangan identik* lalu satu potongan pasangan tetap lalu pasangan identik*. Periksa juga kedua konfigurasi sah via produk DFA. Ini bahasa reguler, sehingga punya DFA.
37. Ketika semua simbol blok pertama telah dipop tetapi masih ada simbol pada blok kedua, PDA menemukan ketidaksamaan panjang. Cabang ini menandai kesalahan, lalu membaca sisa input agar dapat menerima seluruh kata.
38. Tidak. Setiap pilihan pasangan memeriksa langkah sah dan menolak; pemeriksaan reguler format/awal/akhir juga tidak menemukan kesalahan. Karena tidak ada cabang menerima, kata benar tersebut tidak masuk bahasa komplemen-riwayat.
39. Tidak universal. Terdapat kode riwayat menerima sah dengan padding cukup, yang sengaja tidak dihasilkan grammar. Jadi ada kata di semesta tetapi di luar bahasa.
40. Ya, karena tidak ada riwayat menerima benar, seluruh kata berada dalam komplemen riwayat yang dibangkitkan grammar.
41. Konstruksi memberi $\overline{A_{TM}}\le_m ALL_{\mathrm{CFG}}$. Karena komplemen A tidak recognizable dan reduksi pemetaan mentransfer nonrecognizability dari sumber ke target, target tidak recognizable. Ini lebih kuat daripada undecidable.
42. Untuk grammar G sah, buat grammar tetap $G_{\mathrm{all}}$ atas alfabet yang sama dengan aturan menghasilkan semua kata. Output pasangan $\langle G,G_{\mathrm{all}}\rangle$; ekuivalen iff G universal. Kode rusak dipetakan ke pasangan grammar tidak ekuivalen. Jadi ALL_CFG reduksi ke EQ_CFG. Komplemen EQ_CFG dikenali dengan validasi lalu enumerasi kata, uji acceptance di kedua CFG (decidable), dan terima jika keputusan berbeda. Kode rusak terima langsung sebagai anggota komplemen.

### E

43. $s(e,x)$ total computable menghasilkan kode mesin satu-input yang, saat menjalankan y, menginterpretasikan program berkode e pada pasangan $(x,y)$. Dengan demikian x ditanam sebagai parameter tetap ke dalam wrapper.
44. p merupakan kode berhingga program P yang telah dibangun. Fungsi s hanya menyusun wrapper dari dua string berhingga, jadi $s(p,p)$ dapat dihitung dan selesai tanpa menjalankan perilaku program P pada input yang mungkin tak berhenti.
45. Titik tetap perilaku berarti kedua program memiliki hasil yang sama untuk setiap input, termasuk kesamaan fungsi parsial pada konvensi yang dipilih. Titik tetap string kode berarti kode program identik karakter demi karakter, yang jauh lebih kuat dan tidak dijamin.
46. Pilih prosedur F(x,y) yang mengabaikan y dan mencetak x. Teorema rekursi memberi program R yang pada y berperilaku F(kode R,y), sehingga mencetak kode dirinya dan berhenti.
47. Ada tak hingga bahasa TM berbeda (misalnya bahasa singleton untuk tiap kata). Masing-masing memiliki minimal satu deskripsi terpendek. Untuk panjang batas K hanya berhingga kode, sehingga tak hingga kode minimal tidak semuanya berpanjang paling banyak K.
48. Jika enumerator MIN ada, mesin R dapat memperoleh kode r, mencari kode minimal m pertama lebih panjang daripada r (pasti ditemukan), lalu menyimulasikannya. Untuk setiap input, R dan mesin m mengenali bahasa sama. Tetapi R mempunyai deskripsi r lebih pendek, bertentangan dengan klaim minimalitas m.
49. Soundness berarti semua kalimat yang terbukti benar pada interpretasi/model yang dimaksud. Konsistensi sintaktis berarti tidak ada formula dan negasinya yang keduanya dapat dibuktikan (dalam sistem standar), namun tidak otomatis sound terhadap satu model tertentu. Kelengkapan terhadap model natural standar berarti setiap kalimat benar pada model itu dapat dibuktikan. Ini berbeda dari kelengkapan logika orde pertama terhadap validitas di seluruh model.
50. Diperlukan terjemahan efektif x→$H_x$ dengan makna benar iff x anggota masalah penerimaan; teorema sistem dapat dienumerasi efektif; soundness menjamin jawaban yang ditemukan benar; dan pada setiap x, salah satu $H_x,\neg H_x$ yang benar pasti dapat dibuktikan agar pencarian berhenti. Jika semua syarat berlaku, algoritma memutuskan A_TM, menghasilkan kontradiksi.

## Evaluasi penguasaan

Masing-masing 4 poin; total 40. Sasaran 32. Reduksi harus efektif, status ya/tidak harus dinyatakan, dan kode rusak ditangani.

1. Buktikan $EQ_{TM}$ dan komplemennya keduanya tidak recognizable melalui dua reduksi dari satu bahasa sumber.
2. Buktikan acceptance LBA decidable untuk nondeterministik dengan menghitung batas konfigurasi; bedakan bukti siklus deterministik.
3. Buktikan $E_{LBA}$ tidak recognizable melalui riwayat menerima; jelaskan mengapa verifier dapat dibangun dengan ruang terbatas linear pada panjang kode riwayat.
4. Rancang kartu rewriting untuk mesin satu-arah yang memiliki transisi $(q,a)\mapsto(r,b,R)$ dan $(r,b)\mapsto(s,a,L)$. Sertakan kasus batas. Jika s menerima, berikan kartu pembersihan dan penutup yang diperlukan dalam konstruksi MPCP.
5. Buktikan arah balik bahwa kecocokan pada instance MPCP hasil konstruksi riwayat memaksa urutan rewriting sah dan akhirnya keadaan acc, tidak sekadar mengandung potongan simbol menyerupai riwayat.
6. Buktikan reduksi MPCP nonkosong ke PCP biasa dengan desinkronisasi star, termasuk awal khusus yang wajib dipilih dan tidak boleh berulang sebelum end pertama.
7. Buktikan bahasa kata yang bukan kode riwayat menerima sah suatu M(w) adalah CFL menggunakan format reguler, pemeriksaan pasangan lokal dan pengodean alternating reversal.
8. Gunakan hasil pada soal 7 untuk membuktikan ALL_CFG tidak recognizable dan EQ_CFG tidak recognizable. Sertakan arah komplemen serta kasus invalid.
9. Buktikan teorema rekursi dengan lemma penyisipan parameter, lalu gunakan untuk menunjukkan versi titik tetap perilaku.
10. Buktikan batas sistem formal efektif sound yang mencakup representasi kalimat $H_x$ tentang acceptance. Sebutkan hipotesis dan perbedaan antara argumen ini dengan klaim kelengkapan Gödel orde pertama.

### Kunci evaluasi

1. Ambil sumber $\overline{A_{TM}}$ bukan recognizable. Dari pasangan M,w sah, bangun N yang mengabaikan input, menyimulasikan M(w), dan menerima setiap input jika M menerima; selain itu tidak menerima input apa pun. Jadi bahasa N universal jika acceptance ya, kosong jika tidak. Bandingkan N dengan Z selalu menolak: pasangan ekuivalen iff M tidak menerima w, sehingga $\overline{A_{TM}}\le_m EQ_{TM}$. Pada kode rusak pilih $(Z,Z)$ karena kode rusak anggota komplemen sumber. Bandingkan N dengan U selalu menerima: pasangan tidak ekuivalen iff M tidak menerima w, sehingga $\overline{A_{TM}}\le_m\overline{EQ_{TM}}$. Pada kode rusak pilih $(Z,U)$. Fungsi total karena menulis wrapper, bukan menjalankan M. Transfer dari bahasa tidak recognizable membuktikan kedua target tidak recognizable.
2. Untuk input dengan wilayah $m$ petak, $q$ keadaan dan $g$ simbol, jumlah konfigurasi $\le qmg^m$ (atau tambahkan posisi batas bila model kepala mengizinkan). Graf konfigurasi dapat dijangkau efektif dari input: simpul konfigurasi, sisi transisi sah. BFS menandai konfigurasi terjangkau dan berhenti setelah paling banyak jumlah simpul; terima iff menemukan penerima. Ini berlaku pada nondeterministik. Untuk deterministik, setiap konfigurasi punya satu penerus, sehingga bila sejumlah langkah melebihi batas tanpa terminal berarti suatu konfigurasi berulang dan siklus selanjutnya pasti sama. Pada nondeterministik, pengulangan satu cabang tidak menghapus kemungkinan cabang lain menerima; graf perlu diperiksa.
3. Dari pasangan M,w, buat LBA B yang menerima input z iff z kode riwayat menerima M(w). Bukan simulasi tanpa batas atas M(w), melainkan validasi data yang sudah diberikan. Cek format, awal, setiap pasangan sah dan akhir acc dengan scan berhingga, menyimpan penanda pasangan dan posisi pada jalur tambahan alfabet pita input. Semua data berada dalam input N petak, jalur tambahan berhingga per petak memakai ruang linear; konstanta M,w disimpan di kontrol/deskripsi. Bila M menerima, ada riwayat berhingga sehingga L(B) nonkosong; bila M tidak menerima, L(B) kosong. Untuk kode rusak anggota komplemen A, pilih LBA selalu menolak. Pemetaan total $\overline{A_{TM}}\le_m E_{LBA}$, jadi E_LBA tidak recognizable. Ruang terikat bergantung pada panjang sertifikat, bukan panjang w saja.
4. Untuk kanan $qa c\to brc$ bagi setiap $c\in\Gamma$, dan $qaR\to brBR$ ketika meluas ke blank kanan. Untuk kiri $(r,b)\mapsto(s,a,L)$, $crb\to sca$ bagi setiap $c\in\Gamma$, dan $Lrb\to Lsa$ pada batas kiri stay. Masing-masing aturan dijadikan kartu (ruas kiri, ruas kanan). Jika s adalah acc, tambahkan $(cs,s),(sc,s)$ untuk setiap simbol $c$ pita/batas kiri-kanan, yang menghapus tetangga s. Tambahkan penutup $(s\#t_*,t_*)$ dengan marker segar. Kartu awal wajib memasukkan konfigurasi awal di bawah, kartu salin $(c,c)$ untuk nonkeadaan, dan separator $(\#,\#)$ melengkapi konstruksi.
5. Setelah kartu awal, bawah mendahului atas dengan $C_0\#$. Kecocokan mengharuskan prefiks kedua sisi kompatibel. Untuk setiap blok tertunda $C_i\#$ sebelum penutup, kartu biasa yang tidak mengandung separator harus mengonsumsi seluruh $C_i$ di atas; satu simbol keadaan tidak dapat disalin dan hanya dapat dipakai oleh tepat satu kartu rewriting (masing-masing memuat satu keadaan). Kartu lain menyalin bagian tak berubah. Kartu separator hanya dapat muncul setelah blok habis. Maka sisi bawah segmen itu persis $C_{i+1}\#$ dari satu langkah rewriting, dan invariant bawah masih satu blok di depan atas kembali berlaku. Kartu awal tak dapat diulang sebelum penutup karena marker awal unik tidak ada dalam blok yang tertunda. Tanpa penutup, sisa blok atau keluaran biasa nonkosong mencegah kecocokan akhir. Pada pemunculan penutup pertama, simbol akhir segar harus berada pada posisi sama kedua sisi. Jika ada kartu biasa dalam blok terakhir sebelum penutup, keluaran bawah nonkosongnya akan berada sebelum simbol akhir, sedangkan atas sesudah $q_{\mathrm{acc}}\#$ langsung simbol akhir. Jadi penutup hanya dapat dipakai untuk blok tertunda $q_{\mathrm{acc}}\#$ tunggal. Urutan rewriting sah dari awal sampai acc tunggal terpaksa terjadi. Pembersihan tersedia hanya setelah acc tercapai, maka M menerima.
6. Definisikan $\ell(w)$ yang meletakkan star sebelum setiap simbol asli, dan $r(w)$ yang meletakkan star sesudah setiap simbol. Untuk seluruh kartu asli nonkosong buat kartu biasa $(\ell(u_i),r(v_i))$, start khusus $(\ell(u_1),*r(v_1))$, dan end dengan atas star diikuti marker akhir segar, bawah hanya marker akhir. Jika solusi MPCP memakai indeks 1 pertama dan gabungan W, pilih start lalu kartu biasa sisanya lalu end. Sisi atas dan bawah sama karena $\ell(W)*=*r(W)$. Sebaliknya kartu biasa tidak dapat pertama karena karakter awal atas star, bawah simbol asli; end juga mismatch. Jadi start khusus wajib pertama. Start ulang sebelum end pertama menyebabkan dua star berurutan di bawah (kartu sebelumnya berakhir star), sedangkan atas selalu bergantian star–simbol asli, mustahil. End harus ada karena tanpa end atas berakhir simbol asli dan bawah berakhir star. Pada marker akhir pertama, prefix kedua sisi telah cocok. Hapus star dan marker akhir untuk memperoleh gabungan kata asli sama dengan kartu pertama 1. Maka solusi MPCP.
7. Gunakan kode $C_0\#C_1^R\#C_2\#C_3^R\#\cdots$, konfigurasi berpadding lebar tetap dalam satu riwayat. Format orientasi konfigurasi, awal input w dengan blank padding, dan akhir acc adalah kondisi regular; pelanggaran dapat dideteksi DFA. Untuk pasangan konfigurasi lebar sama, zip langkah sah memiliki bagian identik, salah satu perubahan lokal tetap dari tabel transisi berhingga (pada batas tidak boleh keluar), lalu bagian identik. Ini reguler, termasuk pemeriksaan format komponen; reversal-nya juga reguler. PDA secara nondeterministik memilih pasangan bertetangga. Push blok pertama, pop sambil membaca blok kedua; karena orientation berganti, pasangan terpop-terbaca sejajar maju atau mundur. Jalankan DFA zip atau reversal zip; jika panjang berbeda atau zip bukan langkah sah, cabang memilih menerima setelah konsumsi semua input. Union dengan cabang tiga pelanggaran reguler memberi tepat semua kode dengan setidaknya satu kesalahan. Riwayat benar tidak punya cabang menerima. Maka komplemen bahasa riwayat adalah CFL melalui kesetaraan PDA→CFG.
8. Dari M,w bangun PDA kesalahan seperti soal 7, lalu konversi ke grammar G efektif. Jika M menerima, ada riwayat berpadding sah yang tidak dihasilkan G, jadi G tidak universal. Jika tidak menerima, semua kata merupakan riwayat salah dan L(G) seluruh alfabet kode. Dengan kode sumber rusak (anggota komplemen A) dipetakan ke grammar universal, diperoleh $\overline{A_{TM}}\le_m ALL_{\mathrm{CFG}}$. Sumber tidak recognizable, target juga. Untuk grammar G, bangun $G_{\mathrm{all}}$ atas alfabet sama dan pasangan $\langle G,G_{\mathrm{all}}\rangle$. Ekuivalen tepat bila G universal. Kode rusak G dipetakan ke pasangan grammar berbeda bahasa. Maka $ALL_{\mathrm{CFG}}\le_m EQ_{\mathrm{CFG}}$; transfer memberi EQ_CFG tidak recognizable.
9. Ambil s(e,x) total pembuat kode wrapper program e dengan masukan pertama x. Untuk prosedur dua-input F yang ingin mendapat deskripsi mesin sendiri, buat P pada (x,y) menghitung s(x,x), lalu menjalankan F(s(x,x),y). Ambil p kode P, dan r=s(p,p) kode R. Maka $M_R(y)\simeq M_P(p,y)\simeq F(s(p,p),y)=F(r,y)$. Jadi R berperilaku seperti F yang diberi kode R. Untuk transformasi computable f pada kode program, pilih $F(x,y)$ menghitung f(x) lalu mensimulasikan program hasil pada y. Teorema memberi $M_R(y)\simeq M_{f(r)}(y)$ untuk semua y, titik tetap perilaku, tidak mensyaratkan r dan f(r) string identik.
10. Hipotesis: T sistem formal dengan teorema enumerable efektif, sound pada pernyataan aritmetika yang dimaksud, dan ada terjemahan efektif $x\mapsto H_x$ yang benar pada model natural standar iff pasangan mesin/input x menerima; ini membutuhkan representasi aritmetis jejak valid. Andaikan T membuktikan salah satu dari $H_x,\neg H_x$ yang benar untuk setiap x. Jalankan enumerasi teorema, tunggu salah satu muncul. Jika $H_x$ muncul, ya; jika $\neg H_x$ muncul, tidak. Soundness menjamin keputusan benar dan kelengkapan asumsi menjamin berhenti pada semua input. Ini pemutus A_TM, kontradiksi. Maka asumsi kelengkapan kebenaran keluarga ini gagal. Argumen memerlukan soundness dan representasi efektif, bukan sekadar konsistensi sintaktis; ia tidak membatalkan teorema kelengkapan logika orde pertama Gödel (kaitan validitas seluruh model dengan provabilitas logis), dan bukan pembuktian penuh versi Gödel–Rosser. Kebenaran pada aritmetika standar berbeda dari validitas semua model.

## Daftar periksa

- Saya dapat membuktikan kedua sisi EQ_TM tidak recognizable.
- Saya membedakan keputusan acceptance LBA dengan kekosongan bahasa LBA.
- Saya dapat membangun dan memeriksa riwayat komputasi dengan penanda konfigurasi yang jelas.
- Saya memahami invariant kartu PCP satu blok tertunda dan alasan penutup tidak dapat dipalsukan.
- Saya dapat menggunakan reversal selang-seling untuk menyusun PDA pencari kesalahan lokal.
- Saya dapat menurunkan universalitas CFG dan ekuivalensi CFG undecidable dengan arah reduksi yang benar.
- Saya memahami teorema rekursi sebagai konstruksi pengodean, bukan kemampuan magis.
- Saya membedakan keterbuktian formal, kebenaran pada model dan syarat ketidaklengkapan.
