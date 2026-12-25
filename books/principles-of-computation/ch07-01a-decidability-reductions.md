# Bab 7.1 A — Ketakterputusan, diagonal, dan reduksi

**Cakupan:** PCO07.01–05. Prasyarat: DFA/NFA, CFG dan keputusan keanggotaan, mesin Turing, pengenal/pemutus, enumerator, mesin universal, logika dan kuantor.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J Fall 2020, [Lecture 7: Decision Problems for Automata and Grammars](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/78c0346bd81b6abcb2b1dde899adfc88_MIT18_404f20_lec7.pdf), hlm. 3–10; [Lecture 8: Undecidability](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/3ab8452b4b29eb28a1416e4a1575323c_MIT18_404f20_lec8.pdf), hlm. 3–10; [Lecture 9: Reducibility](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/dae35894f6f5d5d09bb9fc225c664fff_MIT18_404f20_lec9.pdf), hlm. 2–9. Alan M. Turing, [*On Computable Numbers, with an Application to the Entscheidungsproblem*](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf), §8 hlm. 246–248. Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Appendix §§2.5–2.6 hlm. 285–286 (PDF pemilik hlm. 296–297). Turing asli menggunakan permasalahan mesin yang terus mencetak digit; formulasi pengenal dan pemutus modern serta reduksi bahasa dalam bab ini disusun baru. Seluruh contoh dan latihan merupakan pengembangan mandiri.

## PCO07.01 — Masalah keputusan untuk automata dan tata bahasa

### Dari pertanyaan satu kata menuju pertanyaan tentang mesin

Sebelumnya, kita bertanya apakah suatu kata diterima oleh sebuah mesin tertentu. Sekarang mesin itu sendiri menjadi bagian dari masukan.

Misalkan kita mempunyai kode DFA $D$ dan kata $w$. Pertanyaan "apakah $D$ menerima $w$?" dapat dijadikan bahasa yang anggota-anggotanya adalah pasangan berkode yang menghasilkan jawaban ya.

Definisikan

```math
A_{\mathrm{DFA}}=
\{\langle D,w\rangle:D\text{ adalah DFA dan menerima }w\}.
```

Huruf $A$ mengingatkan kita pada *acceptance*, penerimaan.

Ini berbeda dari $L(D)$. Bahasa $L(D)$ berisi kata yang diterima oleh satu DFA tertentu; bahasa $A_{\mathrm{DFA}}$ mencakup berbagai deskripsi DFA dan berbagai kata.

**Masalah keputusan** adalah pertanyaan yang membutuhkan jawaban ya/tidak untuk setiap masukan. Dalam teori komputasi, masalah dapat direpresentasikan sebagai bahasa semua masukan yang jawabannya ya.

Konvensi di seluruh bab: setiap bahasa keputusan adalah subset dari semua kata atas alfabet kode tetap (misalnya biner). Kode tidak valid bukan anggota bahasa yang didefinisikan, kecuali jika kita sedang membahas komplemen. Pemutus harus menangani kode rusak, bukan berasumsi bahwa setiap input telah diparse dengan benar.

Kode mesin sah dapat diputuskan: daftar keadaan/simbol dan tabel transisi berhingga, sehingga format dapat diperiksa. Hal yang sama berlaku bagi NFA/CFG yang diberikan melalui deskripsi berhingga. Validitas sintaks berbeda dari sifat semantik yang hendak diteliti.

### Penerimaan DFA, NFA dan regex

**Teorema:** $A_{\mathrm{DFA}}$ decidable.

Algoritma pemutus:

1. Validasi dan parse kode pasangan $\langle D,w\rangle$. Tolak jika tidak sah atau jika $w$ bukan kata atas alfabet mesin.
2. Simpan keadaan awal, baca setiap simbol $w$ dan perbarui keadaan menggunakan fungsi transisi.
3. Setelah simbol terakhir, terima bila keadaan berada dalam $F$, selain itu tolak.

Semua langkah berhenti karena masukan kata berhingga dan tabel transisi berhingga. Invariant setelah prefiks $u$: keadaan penyimpan adalah $\delta^*(q_0,u)$, sehingga keputusan tepat.

Untuk $A_{\mathrm{NFA}}$, kita dapat menghitung penutupan epsilon awal, lalu memperbarui himpunan keadaan mungkin bagi setiap simbol. Penutupan epsilon berhingga karena jumlah keadaan berhingga. Setelah kata habis, terima bila himpunan akhir beririsan dengan penerima. Atau konversi NFA→DFA terlebih dahulu; konversi berhingga.

Untuk $A_{\mathrm{RE}}$ (penerimaan ekspresi reguler), parse regex formal, bangun NFA dengan induksi struktur, lalu gunakan pemutus NFA. Setiap konstruksi mengembangkan ekspresi/mesin berhingga, jadi berhenti.

**Makna keputusan:** kita tidak hanya membuktikan bahasa setiap DFA reguler, tetapi menyediakan satu algoritma yang dapat menjawab pasangan sembarang deskripsi mesin dan kata.

### Kekosongan bahasa DFA

Definisikan

```math
E_{\mathrm{DFA}}=\{\langle D\rangle:L(D)=\varnothing\}.
```

Huruf $E$ dari *emptiness*, kekosongan.

Pemutus:

1. Validasi DFA.
2. Tandai keadaan awal.
3. Selama terdapat transisi dari keadaan bertanda menuju keadaan belum bertanda, tandai tujuan.
4. Berhenti ketika tidak ada keadaan baru. Terima jika tidak ada keadaan penerima bertanda.

Setiap keadaan ditandai paling banyak sekali, sehingga proses berhingga.

**Bukti dua arah:** keadaan bertanda terjangkau dari awal. Ini benar pada basis awal dan terjaga setiap menambah tujuan suatu transisi. Sebaliknya bila ada jalur dari awal ke keadaan tertentu, induksi panjang jalur menunjukkan setiap simpul sepanjang jalur akan ditandai sebelum proses stabil. Maka himpunan tanda adalah seluruh keadaan terjangkau.

Bahasa tidak kosong tepat ketika keadaan penerima terjangkau. Label jalur menuju penerima menjadi kata saksi. Karena keadaan awal termasuk himpunan tanda, bila awal menerima, epsilon adalah saksi nonkosong.

Contoh tabel:

| Keadaan | a | b | Penerima? |
|---|---|---|---|
| s (awal) | p | s | Tidak |
| p | p | p | Tidak |
| f | f | f | Ya |

Tanda pertama $s$, lalu $p$. Keadaan $f$ tidak pernah tercapai, sehingga bahasa kosong meskipun himpunan penerima tidak kosong.

Metode sama dapat digunakan untuk NFA dengan menandai seluruh transisi termasuk epsilon. Yang diperlukan adalah ada lintasan berhingga menuju penerima; label lintasan menentukan kata yang diterima.

### Ekuivalensi DFA dan universalitas DFA

Definisikan

```math
EQ_{\mathrm{DFA}}=
\{\langle D_1,D_2\rangle:L(D_1)=L(D_2)\}.
```

Pada alfabet bersama tetap, bangun mesin beda simetris dan periksa kekosongan.

```math
L(D_\triangle)=(L(D_1)\setminus L(D_2))
\cup(L(D_2)\setminus L(D_1)).
```

Dua bahasa sama tepat ketika beda simetris kosong. Produk mesin serta uji kekosongan berhingga, sehingga $EQ_{\mathrm{DFA}}$ decidable.

Jika alfabet deskripsi berbeda, terlebih dahulu tetapkan semantik (misalnya keduanya subset dari alfabet union), lalu lengkapi mesin dengan sink untuk simbol di luar alfabet lama. Jangan diam-diam membandingkan komplemen atas dua semesta kata berbeda.

Universalitas DFA:

```math
ALL_{\mathrm{DFA}}=\{\langle D\rangle:L(D)=\Sigma^*\}.
```

Bangun komplemen DFA total dan periksa apakah bahasanya kosong. Alternatifnya, cari keadaan penolak yang terjangkau; jika ada maka label jalur merupakan kata yang tidak diterima. Jadi universalitas DFA decidable.

### Keanggotaan CFG

Definisikan

```math
A_{\mathrm{CFG}}=\{\langle G,w\rangle:w\in L(G)\}.
```

Dari bab CFG, kita telah mempunyai konversi efektif menuju CNF dengan aturan epsilon awal khusus. Lalu:

- Bila $w=\varepsilon$, cek aturan awal epsilon.
- Bila panjang $n\ge1$, gunakan tabel CYK, atau enumerasi semua derivasi paling kiri tepat $2n-1$ langkah.

Jumlah langkah derivasi terbatas karena pohon variabel CNF biner penuh. Maka keputusan selalu berhenti.

**Konsekuensi:** setiap bahasa bebas konteks Turing-decidable. Untuk suatu bahasa $L$ CFL, pilih grammar $G$ yang membangkitkannya. Pemutus khusus $L$ menjalankan algoritma $A_{\mathrm{CFG}}$ pada pasangan $\langle G,w\rangle$ dengan $G$ tetap.

Ini tidak berarti semua masalah tentang grammar decidable. Keanggotaan, kekosongan, kesetaraan, universalitas adalah masalah berbeda.

### Kekosongan CFG

Definisikan $E_{\mathrm{CFG}}=\{\langle G\rangle:L(G)=\varnothing\}$.

Gunakan penandaan variabel produktif:

- Tandai variabel yang memiliki produksi ke kata hanya terminal (termasuk epsilon).
- Jika seluruh variabel dalam suatu ruas kanan telah produktif, tandai variabel ruas kiri.
- Berhenti bila tidak ada tanda baru.

Jumlah variabel berhingga. Invariant: setiap variabel bertanda membangkitkan kata terminal berhingga. Sebaliknya setiap variabel yang mampu membangkitkan kata terminal memiliki pohon parse berhingga, sehingga induksi tinggi pohon menunjukkan ia akan ditandai.

Grammar kosong tepat ketika simbol awal tidak produktif. Jadi $E_{\mathrm{CFG}}$ decidable.

Contoh:

```math
S\to AB,\quad A\to a\mid A,\quad B\to C,
\quad C\to B.
```

Hanya $A$ produktif. Siklus $B,C$ tanpa aturan yang menghasilkan terminal tidak dapat ditandai. Karena tidak semua anak produksi $S$ produktif, $S$ tidak produktif, sehingga bahasa kosong.

### Pertanyaan yang belum diselesaikan

Kesetaraan CFG dan universalitas CFG tidak dapat dijawab dengan menyalin langsung algoritma DFA, karena kelas CFL tidak tertutup terhadap komplemen dan irisan dua CFL. Namun kegagalan metode tersebut saja **belum membuktikan** ketakterputusan.

Pada bagian B, kita membuktikan universalitas CFG tidak decidable melalui reduksi riwayat komputasi. Baru setelah bukti itu kita dapat menyimpulkan kesetaraan CFG tidak decidable menggunakan grammar tetap bagi $\Sigma^*$.

Demikian juga, pengenal universal untuk $A_{TM}$ tersedia, tetapi tidak otomatis pemutus. Sifat berhenti harus diperiksa secara terpisah.

## PCO07.02 — Diagonal, enumerabilitas dan ketakterputusan A_TM

### Himpunan bahasa jauh lebih besar daripada deskripsi mesin

Ambil alfabet biner $\Sigma=\{0,1\}$. Himpunan semua kata berhingga $\Sigma^*$ terhitung tak hingga. Kita dapat mengurutkannya sebagai $w_0,w_1,w_2,\ldots$ menurut panjang lalu leksikografis.

Seluruh deskripsi TM juga berupa kata berhingga atas alfabet tetap. Maka jumlah deskripsi sah paling banyak terhitung. Karena setiap mesin memiliki tepat satu bahasa $L(M)$, jumlah bahasa Turing-recognizable paling banyak terhitung.

Bagaimana dengan himpunan semua bahasa atas $\Sigma$?

Setiap bahasa $L$ adalah subset dari $\Sigma^*$. Jadi keluarga semua bahasa adalah himpunan kuasa $\mathcal P(\Sigma^*)$.

**Teorema Cantor.** Tidak ada daftar $L_0,L_1,L_2,\ldots$ yang memuat seluruh subset dari himpunan kata terhitung tak hingga.

Bukti diagonal: andaikan daftar demikian tersedia. Bentuk bahasa

```math
D=\{w_i:w_i\notin L_i\}.
```

Untuk setiap indeks $i$, bahasa $D$ berbeda dari $L_i$ pada kata $w_i$: jika $w_i$ di $L_i$, ia tidak di $D$; jika tidak di $L_i$, ia di $D$. Maka $D$ tidak muncul di daftar mana pun, kontradiksi.

Karena seluruh TM terhitung dan seluruh bahasa tak terhitung, terdapat bahasa yang bukan Turing-recognizable. Dengan demikian terdapat pula bahasa yang bukan decidable.

Ini bukti eksistensi; kita belum menetapkan satu bahasa spesifik yang tidak dapat diputuskan atau dikenali.

### Dapat didaftar sebagai himpunan versus dapat dienumerasi efektif

Kita dapat mendata semua **kode** TM secara efektif: urutkan kata biner menurut panjang dan urutan leksikografis, periksa format kode sah. Tetapi mendata kode tidak sama dengan mendata seluruh mesin yang berhenti pada semua masukan atau menyediakan daftar nilai fungsi total yang dihitungnya.

Makalah Turing §8 menekankan sebuah kesalahan diagonal awal: walaupun barisan computable sebagai koleksi dapat terhitung, daftar yang memiliki metode efektif untuk memperoleh digit ke-$n$ dari barisan ke-$n$ tidak otomatis tersedia. Jika daftar yang efektif dan seragam itu tersedia, pembalikan diagonal akan menghasilkan barisan computable yang tidak ada dalam daftar. Jadi kita perlu membedakan daftar matematika dari prosedur efektif atas daftar.

Dalam bab modern ini, kita menggunakan diagonal langsung pada mesin pengenal dan pemutus.

### Bahasa penerimaan mesin Turing

Definisi sebelumnya:

```math
A_{TM}=\{\langle M,w\rangle:M\text{ menerima }w\}.
```

Kita telah membangun pengenal: validasi pasangan, lalu mesin universal menyimulasikan $M$ dan menerima ketika $M$ masuk keadaan acc.

Pertanyaannya apakah ada pemutus yang selalu berhenti dan memberikan jawaban tepat untuk setiap pasangan, termasuk ketika mesin virtual berjalan selamanya.

### Teorema bahwa A_TM tidak decidable

Andaikan ada pemutus $H$ untuk $A_{TM}$.

Maka untuk setiap kode mesin sah $\langle M\rangle$ dan kata $w$ yang sesuai, $H(\langle M,w\rangle)$ berhenti dan menjawab:

- ya jika $M$ menerima $w$;
- tidak jika $M$ tidak menerima $w$ (baik menolak maupun berjalan selamanya).

Kita akan menggunakan $H$ sebagai subrutin untuk membuat mesin baru $D$.

Normalisasi seluruh mesin yang kita pertimbangkan agar menerima input biner; kode mesin sendiri adalah kata biner. Ini memastikan masukan berupa kode mesin bisa diberikan kepada mesin tersebut tanpa masalah alfabet. Mesin dengan alfabet lain dapat ditangani lewat encoding seperti sudah dibahas; untuk kontradiksi cukup kelas input biner.

**Definisi D:** Pada input $x$:

1. Periksa apakah $x$ kode sah suatu TM biner. Jika tidak, tolak.
2. Jalankan $H$ pada pasangan $\langle M,x\rangle$ dengan $M$ mesin berkode $x$.
3. Jika $H$ menjawab ya, tolak.
4. Jika $H$ menjawab tidak, terima.

Karena $H$ diasumsikan pemutus total dan pemeriksaan kode berhenti, $D$ adalah pemutus.

Sekarang beri $D$ kode dirinya sendiri, $x=\langle D\rangle$. Terdapat dua kemungkinan:

- Bila $H(\langle D,\langle D\rangle\rangle)$ menjawab ya, berarti $D$ menerima kode dirinya. Tetapi aturan $D$ pada jawaban ya justru menolak. Kontradiksi.
- Bila $H$ menjawab tidak, berarti $D$ tidak menerima kode dirinya. Tetapi aturan $D$ mendefinisikan menerima pada jawaban tidak. Kontradiksi.

Secara singkat,

```math
D\text{ menerima }\langle D\rangle
\iff D\text{ tidak menerima }\langle D\rangle.
```

Tidak ada nilai kebenaran yang memenuhi equivalence tersebut.

Satu-satunya asumsi yang memungkinkan konstruksi ini adalah keberadaan $H$. Jadi asumsi salah: $A_{TM}$ tidak decidable.

### Apa arti "merujuk diri sendiri"?

Kita tidak menyuruh mesin $D$ memperoleh kodenya secara ajaib di dalam prosedur. $D$ hanya menerima input $x$, memperlakukan $x$ sebagai deskripsi mesin, lalu membangun pasangan mesin itu dengan input $x$. Setelah deskripsi $D$ selesai ditentukan, kita sebagai pembukti memilih input $\langle D\rangle$.

Ini cukup untuk self-application pada pembuktian diagonal. Teorema rekursi yang membuat mesin dapat bekerja dengan deskripsinya sendiri secara struktural adalah hasil berbeda (nanti).

### Tabel diagonal

Jika ada pemutus universal $H$, kita dapat membayangkan tabel dengan baris seluruh TM dan kolom seluruh input kode mesin. Setiap entri berisi apakah mesin tersebut menerima kode mesin pada kolom.

```text
              kode M0   kode M1   kode M2   ...
M0               ?        ?        ?
M1               ?        ?        ?
M2               ?        ?        ?
...
```

$H$ diasumsikan mampu menentukan setiap entri. Mesin $D$ membalik entri diagonal pada kolom inputnya: pada kode $M_i$, ia menerima tepat ketika $M_i$ tidak menerima kodenya sendiri.

Jika $D$ sendiri berada dalam daftar mesin, barisnya pada kolom diagonal harus sama dengan kebalikan dirinya. Kontradiksi.

Perhatikan bahwa setiap mesin biasa memiliki deskripsi formal, tetapi tabel total "menerima atau tidak" tidak dapat dihitung oleh satu pemutus untuk semua mesin dan semua input.

### Bukan keterbatasan ukuran komputer tertentu

Ketakterputusan $A_{TM}$ adalah teorema tentang seluruh mesin Turing, bukan klaim bahwa laptop tertentu terlalu lambat.

Tidak ada DTM yang selalu memberi keputusan benar untuk semua pasangan, bahkan dengan pita potensial tak berbatas dan waktu berhingga yang boleh berbeda antar input.

Ini tidak melarang algoritma khusus memutuskan penerimaan kelas mesin terbatas, seperti DFA. Di sana kita memiliki informasi struktur berhingga yang tidak berlaku pada TM umum.

## PCO07.03 — Pengenalan komplemen dan kelas bahasa

### Tiga kelas yang perlu dibedakan

Untuk bahasa $L\subseteq\Sigma^*$, komplemen $\overline L=\Sigma^*\setminus L$ relatif terhadap alfabet kode yang sama.

- $L$ **decidable** jika ada TM yang selalu berhenti dan memutuskan $L$.
- $L$ **recognizable** jika ada TM yang menerima tepat anggota $L$, mungkin tidak berhenti pada bukan anggota.
- $L$ **co-recognizable** jika komplemen $\overline L$ recognizable.

Kata *co-* berarti mengambil kelas melalui komplemen. Tidak berarti mesin pengenal komplemen otomatis merupakan pemutus bahasa asli.

Jika kita membalik keadaan acc dan rej pada pengenal umum, input yang sebelumnya berjalan selamanya masih berjalan selamanya. Maka mesin baru tidak otomatis menerima seluruh komplemen.

Contoh: pengenal bahasa kosong yang loop pada semua input. Membalik nama terminal tidak mengubah perilaku, sehingga tetap tidak menerima apa pun, padahal komplemen bahasa kosong adalah seluruh kata.

Untuk pemutus, pembalikan hasil terminal memang memutuskan komplemen karena setiap input berhenti dengan salah satu hasil.

### Teorema pengenal kedua sisi

```math
L\text{ decidable}
\iff
L\text{ recognizable dan }\overline L\text{ recognizable}.
```

**Arah perlu.** Jika $L$ decidable, pemutusnya juga pengenal. Balik keputusan terminal untuk memperoleh pemutus komplemen, yang juga pengenal.

**Arah cukup.** Misalkan $M_1$ mengenali $L$ dan $M_2$ mengenali $\overline L$. Pada input $w$, simulasikan kedua mesin secara bergantian, satu langkah dari masing-masing yang belum terminal.

- Jika $M_1$ menerima, terima.
- Jika $M_2$ menerima, tolak.
- Bila salah satu mesin menolak, jangan langsung menyimpulkan hasil lain dari penolakan itu saja; cukup lanjut mesin yang masih perlu diperiksa. Kita memilih keputusan saat salah satu **menerima**.

Karena setiap kata tepat berada pada salah satu dari $L$ dan komplemennya, salah satu pengenal pasti menerima dalam waktu berhingga. Maka prosedur berhenti. Kedua pengenal tidak mungkin sama-sama menerima karena bahasa mereka saling lepas. Jadi jawaban benar.

Ini penggunaan dovetail untuk dua proses; tidak menunggu proses pertama selesai sebelum memberi kesempatan proses kedua.

### Konsekuensi untuk A_TM

$A_{TM}$ recognizable tetapi bukan decidable.

Andaikan komplemennya juga recognizable. Teorema kedua sisi akan memberi pemutus $A_{TM}$, bertentangan dengan diagonal sebelumnya.

Jadi $\overline{A_{TM}}$ tidak recognizable.

Dengan definisi co-recognizable:

- $A_{TM}$ berada dalam kelas recognizable, tetapi tidak dalam kelas co-recognizable.
- $\overline{A_{TM}}$ berada dalam kelas co-recognizable, tetapi tidak dalam kelas recognizable.
- Seluruh bahasa decidable berada dalam irisan kedua kelas tersebut, dan teorema mengatakan irisan tepat kelas decidable.

Kita akan memperoleh contoh bahasa yang tidak recognizable maupun co-recognizable ketika membahas ekuivalensi mesin Turing umum.

### Ketertutupan yang berguna

Jika $A,B$ recognizable, maka $A\cup B$ recognizable: jalankan kedua pengenal secara dovetail, terima bila salah satunya menerima.

Irisan juga recognizable: jalankan keduanya secara dovetail dan ingat apakah masing-masing telah menerima; terima hanya ketika keduanya menerima. Jika $w\in A\cap B$, dua penerimaan terjadi berhingga, sehingga selesai. Jika tidak, paling sedikit satu tidak pernah menerima, sehingga gabungan tidak menerima.

Decidable tertutup terhadap union, irisan dan komplemen: jalankan kedua pemutus sampai selesai, lalu gabungkan jawaban dengan logika Boolean; untuk komplemen balik jawab.

Kelas recognizable tidak tertutup secara umum terhadap komplemen karena contoh $A_{TM}$.

Kelas co-recognizable tertutup terhadap union dan irisan dengan De Morgan, karena komplemen dari hasil adalah irisan atau union bahasa recognizable, yang baru dibuktikan tertutup.

Ini menunjukkan bahwa sifat ketertutupan adalah fakta tentang **kelas pembuktian/algoritma**, bukan sekadar identitas himpunan.

## PCO07.04 — Reduksi pemetaan dan arah pembuktian

### Menggunakan satu pemecah masalah untuk masalah lain

Sebuah reduksi (Latin *reducere*, membawa kembali) mengubah persoalan A menjadi persoalan B sehingga pemecah B dapat digunakan untuk memecahkan A.

Misalnya NFA dapat dikonversi menjadi DFA. Jika tersedia pemutus penerimaan DFA, kita dapat menentukan penerimaan NFA: ubah mesin, lalu jalankan pemutus DFA terhadap kata sama.

Reduksi penting untuk **memindahkan batas ketakterputusan**. Bila masalah A telah terbukti tidak decidable, dan penyelesaian masalah B akan memungkinkan penyelesaian A, maka B juga tidak decidable.

Arah ini sering membingungkan. Kita mereduksi masalah yang diketahui sulit **ke** masalah yang hendak dibuktikan sulit.

### Fungsi yang dapat dihitung secara total

Fungsi $f:\Sigma^*\to\Delta^*$ total Turing-computable jika ada TM yang pada setiap input $w$ berhenti menghasilkan $f(w)$ sesuai konvensi kode.

Sifat total penting: pengubah masukan tidak boleh macet untuk kasus tertentu, karena solver B harus berlaku dalam algoritma yang hendak dibuat untuk setiap input A.

### Definisi mapping reducibility

Notasi

```math
A\le_m B
```

berarti terdapat fungsi total computable $f$ dengan

```math
w\in A\iff f(w)\in B
\qquad\text{untuk setiap }w.
```

Ini disebut reduksi pemetaan (*many-one reduction*), karena banyak kata input bisa dipetakan ke satu kata output. Tidak disyaratkan fungsi injektif atau surjektif.

Fungsi pemetaan bukan pemutus A itu sendiri. Ia hanya menerjemahkan tiap instance menjadi instance masalah B dengan status ya/tidak sama.

Jika alfabet atau format data berbeda, fungsi harus ditentukan pada semua kata input, termasuk kode rusak. Dalam contoh bahasa berdasarkan kode mesin, kita biasanya:

- validasi input;
- untuk input sah, bangun kode hasil sesuai konstruksi;
- untuk input rusak (yang bukan anggota A), petakan ke satu instance B yang diketahui **bukan** anggota B.

Jika kita sedang mereduksi komplemen A, status kode rusak berbalik karena komplemen penuh memuat kode rusak. Maka kasus itu harus dipetakan sesuai status sebenarnya.

### Teorema transfer decidability

Jika $A\le_m B$ dan $B$ decidable, maka $A$ decidable.

Bukti: pada input $w$, hitung $f(w)$. Karena $f$ total, tahap ini selesai. Jalankan pemutus B pada hasil, lalu kembalikan keputusan yang sama. Karena kedua operasi berhenti, mesin baru selalu berhenti. Ekuivalensi keanggotaan membuktikan jawaban benar.

Kontraposisi:

```math
A\le_m B,\quad A\text{ undecidable}
\quad\Longrightarrow\quad B\text{ undecidable}.
```

Ini arah yang dipakai saat membuktikan ketakterputusan. Mereduksi B ke A yang sudah sulit tidak cukup untuk menyimpulkan B sulit: masalah mudah tentu dapat direduksi ke banyak masalah sulit.

### Transfer recognizability

Jika $A\le_m B$ dan $B$ recognizable, maka $A$ recognizable.

Jalankan fungsi total $f$ lebih dulu, lalu pengenal B. Jika $w\in A$, hasil $f(w)\in B$ dan pengenal menerima berhingga. Jika bukan anggota A, hasil bukan anggota B sehingga tidak pernah diterima. Maka bahasa yang dikenali tepat A.

Kontraposisi:

```math
A\le_m B,\quad A\text{ tidak recognizable}
\quad\Longrightarrow\quad B\text{ tidak recognizable}.
```

Reduksi pemetaan mempertahankan komplemen melalui fungsi sama:

```math
w\in\overline A\iff w\notin A
\iff f(w)\notin B\iff f(w)\in\overline B.
```

Jadi $\overline A\le_m\overline B$. Dari sini transfer co-recognizability juga berlaku.

### Reduksi yang menukar status

Kadang kita membangun fungsi $f$ dengan

```math
w\in A\iff f(w)\notin B.
```

Ini membuktikan $A\le_m\overline B$, bukan $A\le_m B$. Karena decidable tertutup atas komplemen, kita masih dapat menggunakan fungsi itu untuk menunjukkan B undecidable bila A undecidable.

Namun untuk membuktikan **B tidak recognizable**, arah status penting. Jika A tidak recognizable dan $A\le_m\overline B$, yang langsung diperoleh adalah $\overline B$ tidak recognizable, bukan B. Jangan menukar hasil.

### Contoh reduksi mudah: acceptance NFA ke acceptance DFA

Untuk input sah $\langle N,w\rangle$, konversi NFA $N$ menjadi DFA $D_N$ yang setara dengan konstruksi subset. Definisikan

```math
f(\langle N,w\rangle)=\langle D_N,w\rangle.
```

Konversi berhingga, jadi fungsi computable pada input sah. Pada kode rusak, petakan ke pasangan DFA tetap yang menolak epsilon, sehingga bukan anggota $A_{\mathrm{DFA}}$.

Kesetaraan bahasa memberi $N$ menerima $w$ iff $D_N$ menerima $w$. Maka $A_{\mathrm{NFA}}\le_m A_{\mathrm{DFA}}$.

Karena $A_{\mathrm{DFA}}$ decidable, transfer menunjukkan $A_{\mathrm{NFA}}$ decidable.

### Transitivitas

Jika $A\le_m B$ lewat $f$ dan $B\le_m C$ lewat $g$, maka komposisi $g\circ f$ total computable (jalankan keduanya berurutan), dan

```math
w\in A\iff f(w)\in B\iff g(f(w))\in C.
```

Jadi $A\le_m C$. Ini memungkinkan membuat rantai pembuktian dari beberapa reduksi yang sudah diketahui.

### Reduksi umum dan reduksi pemetaan

Reduksi umum dapat menggunakan solver B sebagai subrutin beberapa kali, lalu memproses jawaban termasuk membaliknya. Reduksi pemetaan adalah kasus khusus yang hanya menerjemahkan input menjadi satu query dengan status keanggotaan sama.

Untuk transfer decidability, reduksi umum yang memakai pemutus B secara berhingga dan efektif cukup: gantikan jawaban subrutin dengan pemutus yang diasumsikan ada.

Tetapi untuk transfer recognizability, pengenal B belum tentu berhenti pada jawaban tidak. Jadi prosedur yang perlu jawaban negatif untuk menentukan cabang berikutnya tidak dapat begitu saja dijalankan memakai pengenal. Itulah mengapa reduksi pemetaan menjadi alat yang bersih untuk bukti nonrecognizability.

### Catatan tentang Rice

Banyak sifat bahasa mesin Turing umum (misalnya kosong, semua kata, reguler) memiliki hasil ketakterputusan yang lebih umum melalui teorema Rice. Namun kita tidak memerlukan teorema itu untuk reduksi dasar berikut; pembuktian eksplisit memungkinkan pembaca melihat tepat bagaimana informasi penerimaan disisipkan ke dalam kode mesin baru.

Teorema umum tidak boleh diterapkan pada sifat sintaks, misalnya jumlah keadaan dalam kode, karena sifat tersebut dapat diperiksa langsung dan bukan sifat semantik bahasa yang dikenali.

## PCO07.05 — Masalah berhenti dan bahasa kosong mesin Turing

### Acceptance berbeda dari halting

Definisikan

```math
HALT_{TM}=\{\langle M,w\rangle:M\text{ berhenti pada }w\}.
```

Berhenti mencakup menerima dan menolak. Maka $A_{TM}\subseteq HALT_{TM}$, tetapi umumnya tidak sama. Contoh mesin yang selalu menolak berada dalam HALT pada setiap input, bukan anggota A pada input itu.

HALT recognizable: validasi kode, simulasikan mesin, dan terima pada saat virtual mencapai acc atau rej. Jika virtual tidak berhenti, pengenal berjalan selamanya. Hal ini hanya mengenali instance dengan berhenti, bukan langsung membuktikan keputusan instance tidak berhenti.

### HALT tidak decidable: reduksi umum

Andaikan ada pemutus $H$ untuk $HALT_{TM}$.

Untuk memutuskan $A_{TM}$ pada pasangan sah $\langle M,w\rangle$:

1. Tanyakan H apakah M berhenti pada w.
2. Bila tidak berhenti, tolak (pasti tidak menerima).
3. Bila berhenti, simulasikan M sampai terminal. H menjamin simulasi selesai.
4. Terima jika virtual acc, tolak jika virtual rej.

Kode rusak ditolak di awal. Jika H total dan benar, prosedur ini total dan memutuskan A, kontradiksi.

Maka HALT tidak decidable.

Perhatikan kita tidak menyatakan $A_{TM}=HALT_{TM}$; kita memakai pemutus berhenti sebagai informasi tambahan agar simulasi yang biasanya mungkin tak berhingga kini dijamin selesai.

### Reduksi pemetaan A_TM → HALT_TM

Kita juga dapat membuat reduksi many-one, sehingga status benar-benar sama.

Dari pasangan sah $\langle M,w\rangle$, buat mesin baru $N_{M,w}$:

- Pada input sembarang $v$, abaikan $v$.
- Simulasikan $M$ pada input tetap $w$.
- Jika M menerima, berhenti (misalnya acc).
- Jika M menolak, masuk loop selamanya. Jika M berjalan selamanya, proses simulasi terus berjalan.

Pemetaan menghasilkan

```math
f(\langle M,w\rangle)=\langle N_{M,w},\varepsilon\rangle.
```

Jika kode input awal rusak, petakan ke $\langle N_\infty,\varepsilon\rangle$ dengan $N_\infty$ mesin yang selalu loop (bukan anggota HALT).

Mengapa $f$ total computable? Kita tidak menunggu simulasi M. Kita hanya menulis kode mesin baru yang menyimpan deskripsi M dan kata w sebagai konstanta, lalu menambahkan instruksi wrapper yang menjalankan interpreter ketika mesin baru nanti dieksekusi. Menulis program dari data berhingga dapat dilakukan efektif; panjangnya berhingga.

Ekuivalensi:

```math
\langle M,w\rangle\in A_{TM}
\iff N_{M,w}\text{ berhenti pada }\varepsilon
\iff f(\langle M,w\rangle)\in HALT_{TM}.
```

Jadi $A_{TM}\le_m HALT_{TM}$. Karena A tidak decidable, HALT tidak decidable.

**Arah kebalikan.** Dari $\langle M,w\rangle$ buat $P$ yang mengabaikan input, menyimulasikan M pada w, dan bila M mencapai terminal mana pun (acc atau rej), P menerima. Pemetaan $\langle P,\varepsilon\rangle$ memberi $HALT_{TM}\le_m A_{TM}$, dengan input kode rusak dipetakan ke pasangan yang tidak menerima. Maka keduanya ekuivalen di bawah reduksi pemetaan.

### Bukti halting diagonal langsung

Piccinini Appendix §2.6 hlm. 285 memaparkan diagonal pada kode numerik program dan fungsi parsial. Kita dapat menyatakan gagasan sama dengan kode string dan keputusan bahasa modern.

Andaikan $H$ pemutus HALT. Buat $D$ yang pada kode mesin $x$ sah menjalankan H pada $\langle M,x\rangle$ (M berkode x). Jika H menjawab mesin berhenti, D masuk loop selamanya. Jika H menjawab mesin tidak berhenti, D berhenti. Untuk kode rusak, tetapkan perilaku berhenti, misalnya rej.

Pada input $x=\langle D\rangle$:

- Jika H menjawab D berhenti, definisi D membuat loop.
- Jika H menjawab D tidak berhenti, definisi D membuat berhenti.

Kontradiksi. Jadi H tidak ada.

Ini adalah varian diagonal dengan membalik halting versus nonhalting, bukan menerima versus tidak menerima.

Konvensi kode numerik Piccinini perlu penanganan bilangan yang tidak mengodekan program sah; versi string di sini melengkapinya secara eksplisit. Turing asli §8 hlm. 246–248 membuktikan ketidakmungkinan tes umum tentang mesin yang terus mencetak digit dan apakah mesin pernah mencetak simbol tertentu. Jangan mengidentikkan masing-masing definisi historis dengan HALT modern tanpa translasi model.

### Komplemen HALT

Karena HALT recognizable tetapi tidak decidable, teorema dua sisi memberi $\overline{HALT_{TM}}$ tidak recognizable.

Maka tidak ada TM umum yang menerima tepat semua pasangan "M tidak akan berhenti pada w", termasuk kode rusak sesuai definisi komplemen, dan tidak menerima instance berhenti.

Ini tidak berarti kita tidak pernah dapat membuktikan suatu program tertentu loop. Banyak program sederhana dapat dibuktikan tidak berhenti melalui invariant. Yang mustahil adalah satu pengenal umum yang berhasil pada semua instance nonhalting yang sebenarnya.

### Kekosongan bahasa TM

Definisikan

```math
E_{TM}=\{\langle M\rangle:L(M)=\varnothing\}.
```

Untuk DFA, kita memutuskan kekosongan melalui keadaan terjangkau di graf berhingga. Untuk TM, keadaan internal berhingga tidak cukup: konfigurasi mencakup isi pita dan posisi kepala yang dapat berkembang tanpa batas. Sekali lagi, kegagalan algoritma DFA belum membuktikan undecidable. Kita gunakan reduksi.

**Konstruksi wrapper:** dari pasangan sah $\langle M,w\rangle$, buat TM $N$ yang pada setiap input $v$ menyimulasikan $M$ pada kata tetap $w$. Jika M menerima, N menerima v. Jika M menolak, N menolak v. Jika M berjalan selamanya, N terus menyimulasikan.

Maka tepat dua kemungkinan bahasa N:

```math
L(N)=
\begin{cases}
\Sigma^*,&M\text{ menerima }w,\\
\varnothing,&M\text{ tidak menerima }w.
\end{cases}
```

Dengan demikian

```math
\langle M,w\rangle\in A_{TM}
\iff \langle N\rangle\notin E_{TM}.
```

Pemetaan $\langle M,w\rangle\mapsto\langle N\rangle$ total computable karena membangun kode wrapper, bukan menjalankan M(w). Untuk kode rusak (bukan anggota A), petakan ke kode mesin selalu menolak yang bahasanya kosong, sehingga hasil bukan anggota komplemen E.

Jadi $A_{TM}\le_m\overline{E_{TM}}$.

Jika E decidable, komplemennya decidable, sehingga A decidable, kontradiksi. Maka E tidak decidable.

Lebih kuat, karena fungsi sama juga memberi $\overline{A_{TM}}\le_m E_{TM}$ dan komplemen A tidak recognizable, kita simpulkan E tidak recognizable.

### Apakah komplemen E recognizable?

Ya. Untuk kode mesin M sah, komplemen E berarti ada setidaknya satu kata yang diterima M.

Jalankan dovetail atas M pada seluruh kata $w_0,w_1,\ldots$. Jika ada satu simulasi menerima, terima kode M. Jika bahasa kosong, tidak ada penerimaan sehingga prosedur tidak pernah menerima.

Karena komplemen penuh E juga memuat kode rusak (kode tersebut tidak berada di E), pengenal komplemen menerima langsung kode rusak.

Maka $\overline{E_{TM}}$ recognizable, sehingga E co-recognizable. E bukan recognizable, konsisten dengan E undecidable.

### Ringkasan transfer

| Bahasa | Recognizable? | co-recognizable? | Decidable? |
|---|---|---|---|
| A_DFA | Ya | Ya | Ya |
| E_DFA | Ya | Ya | Ya |
| A_CFG | Ya | Ya | Ya |
| E_CFG | Ya | Ya | Ya |
| A_TM | Ya | Tidak | Tidak |
| HALT_TM | Ya | Tidak | Tidak |
| E_TM | Tidak | Ya | Tidak |

Setiap label telah diperoleh melalui algoritma konkret atau pembuktian ketakterputusan/nonrecognizability. Kita tidak menyimpulkan dari intuisi "lebih rumit".

**Peta sumber.** Lecture 7 hlm. 3–8 membuktikan decision problems DFA/NFA/CFG, hlm. 10 pengenal universal A_TM. Lecture 8 hlm. 3–7 diagonal dan ketakterputusan, hlm. 9 pengenalan kedua sisi, hlm. 10 HALT. Lecture 9 hlm. 2–9 konsep reduksi, mapping, E_TM dan transfer. Turing §8 hlm. 246–248 menjelaskan jebakan enumerasi efektif dan diagonal masalah pencetakan; Piccinini Appendix §2.6 hlm. 285 membuktikan ketidakcomputable HALT melalui fungsi diagonal parsial. Seluruh bukti modern menggunakan konvensi kode valid/rusak yang dinyatakan untuk menghindari ambiguitas komplemen.

## Latihan bertahap

### A — Masalah keputusan automata dan grammar (1–12)

1. Jelaskan perbedaan $L(D)$ dan $A_{\mathrm{DFA}}$.
2. Sebutkan langkah pemutus acceptance DFA beserta alasan berhenti.
3. Mengapa acceptance NFA decidable walaupun ada siklus epsilon?
4. Pada tabel DFA dengan awal $s$, penerima $f$, transisi $s$ pada $0$ ke $p$, pada $1$ ke $s$, serta seluruh transisi $p$ ke $p$ dan $f$ ke $f$, tentukan apakah bahasanya kosong.
5. Untuk DFA soal 4 tambahkan transisi $p$ pada $1$ menuju $f$. Beri kata saksi bahasa tidak kosong.
6. Mengapa adanya keadaan penerima saja tidak menjamin bahasa DFA tidak kosong?
7. Tuliskan bahasa beda simetris untuk dua DFA, dan jelaskan cara memutuskan ekuivalensi.
8. Untuk memastikan DFA menerima seluruh kata, mengapa cukup memeriksa apakah keadaan penolak terjangkau?
9. Jelaskan prosedur keputusan acceptance CFG memakai CNF untuk kata panjang tiga.
10. Pada grammar $S\to AB$, $A\to a$, $B\to C$, $C\to b$, apakah $S$ produktif? Tulis urutan penandaan.
11. Pada grammar $S\to AB\mid a$, $A\to A$, $B\to B$, apakah bahasa kosong?
12. Mengapa kegagalan menerapkan algoritma irisan/komplemen DFA pada CFG tidak langsung membuktikan ekuivalensi CFG undecidable?

### B — Diagonal dan ketakterputusan (13–22)

13. Mengapa seluruh deskripsi TM membentuk himpunan paling banyak terhitung?
14. Berapa kardinalitas relatif keluarga bahasa atas alfabet biner terhadap daftar semua TM?
15. Andaikan $L_0,L_1,\ldots$ daftar bahasa dengan kata $w_0,w_1,\ldots$ terurut. Definisikan bahasa diagonal dan buktikan berbeda dari $L_4$.
16. Apakah daftar efektif semua kode TM berarti ada prosedur efektif yang mendaftar hanya semua pemutus total? Jelaskan batas kesimpulan.
17. Nyatakan $A_{TM}$ dan cara mengenalinya.
18. Apa asumsi kontradiksi dalam bukti ketakterputusan $A_{TM}$?
19. Definisikan perilaku mesin diagonal D pada kode sah $x$ dengan memakai pemutus hipotetis H.
20. Pada $x=\langle D\rangle$, jelaskan kontradiksi jika H menjawab ya.
21. Pada input sama, jelaskan kontradiksi jika H menjawab tidak.
22. Mengapa D tidak perlu memiliki fasilitas memperoleh deskripsinya sendiri dari dalam eksekusi untuk membangun kontradiksi diagonal?

### C — Pengakuan kedua sisi (23–31)

23. Definisikan co-recognizable.
24. Berikan contoh pengenal yang jika label terminal dibalik tetap tidak menjadi pengenal komplemen.
25. Jika L decidable, apa yang bisa dikatakan mengenai komplemennya?
26. Jika L dan komplemennya sama-sama recognizable, bagaimana menggabungkan kedua pengenal menjadi pemutus?
27. Mengapa tidak boleh menunggu pengenal pertama selesai sebelum menjalankan pengenal komplemen?
28. Mengapa $\overline{A_{TM}}$ tidak recognizable?
29. Tentukan status recognizable/co-recognizable/decidable dari $A_{TM}$ dan komplemennya.
30. Buktikan union dua bahasa recognizable juga recognizable.
31. Buktikan irisan dua bahasa co-recognizable juga co-recognizable.

### D — Reduksi (32–41)

32. Tuliskan definisi $A\le_m B$ termasuk syarat total fungsi.
33. Jika $A\le_m B$ dan B decidable, apa yang dapat disimpulkan tentang A? Buktikan.
34. Jika A undecidable dan $A\le_m B$, apa kesimpulan tentang B?
35. Jika A decidable dan $A\le_m B$, apakah B pasti decidable? Jelaskan dengan contoh atau argumen.
36. Jika A undecidable dan $B\le_m A$, apakah B pasti undecidable? Jelaskan.
37. Buktikan jika $A\le_m B$ melalui f, maka $\overline A\le_m\overline B$ melalui fungsi sama.
38. Jika A tidak recognizable dan $A\le_m B$, apa kesimpulan?
39. Jika A tidak recognizable dan $w\in A\iff f(w)\notin B$, apa kesimpulan langsung tentang komplemen B?
40. Buktikan transitivitas reduksi pemetaan.
41. Mengapa fungsi yang membangun kode mesin baru tanpa menjalankannya dapat menjadi fungsi reduksi total walaupun mesin baru mungkin tidak berhenti?

### E — HALT dan kekosongan TM (42–50)

42. Jelaskan perbedaan $A_{TM}$ dengan $HALT_{TM}$ melalui mesin yang selalu menolak.
43. Beri algoritma pengenal $HALT_{TM}$.
44. Andaikan ada pemutus HALT. Jelaskan cara menggunakan pemutus tersebut untuk memutuskan acceptance TM.
45. Berikan wrapper pemetaan $\langle M,w\rangle$ yang membuat mesin baru berhenti tepat ketika M menerima w.
46. Berikan wrapper kebalikan yang menerima tepat ketika M berhenti pada w.
47. Mengapa $\overline{HALT_{TM}}$ tidak recognizable?
48. Definisikan $E_{TM}$ dan bahasa komplemennya, termasuk kode tidak valid.
49. Pada wrapper N untuk bukti undecidable E_TM, tentukan $L(N)$ jika M(w) menerima, menolak, atau loop.
50. Mengapa $E_{TM}$ tidak recognizable namun komplemennya recognizable?

## Pembahasan latihan

### A

1. $L(D)$ memuat kata yang diterima satu DFA tetap. $A_{\mathrm{DFA}}$ memuat kode pasangan $\langle D,w\rangle$ untuk berbagai mesin dan kata, jika mesin berkode D menerima kata w.
2. Parse kode, tolak yang rusak, simpan keadaan awal, untuk setiap simbol perbarui lewat tabel transisi, setelah seluruh kata habis cek status penerima. Panjang kata berhingga dan tabel berhingga, sehingga berhenti.
3. Himpunan keadaan berhingga. Epsilon closure dapat dihitung dengan penandaan setiap keadaan maksimal sekali per langkah konsumsi. Dengan kata panjang n ada n langkah konsumsi. Siklus tidak menambah keadaan baru setelah semua simpul terjangkau ditandai.
4. Tanda awal $s$, lalu $p$; tidak ada transisi menuju $f$. Karena satu-satunya penerima tidak terjangkau, bahasa kosong.
5. Kata $01$ membawa $s\xrightarrow0p\xrightarrow1 f$, diterima. Maka bahasa tidak kosong.
6. Penerima mungkin tidak terjangkau dari keadaan awal. Hanya kata yang membawa lintasan dari awal ke penerima dapat diterima.
7. $L(D_1)\triangle L(D_2)=(L_1\setminus L_2)\cup(L_2\setminus L_1)$. Bangun produk dengan penerimaan tepat satu komponen, lalu uji kekosongan melalui keterjangkauan. Kosong tepat ketika kedua bahasa sama.
8. Jika keadaan penolak terjangkau, label lintasan menuju itu adalah kata yang ditolak. Jika tidak ada keadaan penolak terjangkau, setiap kata yang selalu diproses oleh DFA total berakhir pada penerima, sehingga universal.
9. Validasi kode grammar dan kata, konversi ke CNF, lalu untuk panjang tiga periksa semua derivasi paling kiri tepat $2\cdot3-1=5$ produksi atau isi CYK. Pilihan produksi berhingga, batas berhingga, maka keputusan selesai.
10. $A$ dan $C$ produktif karena memiliki aturan terminal. Berikutnya $B$ produktif karena $C$, lalu $S$ karena kedua anak $A,B$ produktif. Bahasa tidak kosong, contoh $ab$.
11. Tidak kosong karena $S\to a$. Meskipun $A,B$ tidak produktif dan cabang $AB$ tidak menghasilkan kata, ada derivasi terminal langsung.
12. Tidak adanya closure operasi yang dipakai metode DFA menunjukkan metode khusus itu tidak bisa dipindah langsung. Mungkin ada metode berbeda. Ketakterputusan membutuhkan bukti tidak ada pemutus, misalnya reduksi dari bahasa undecidable.

### B

13. Setiap deskripsi TM berupa kata berhingga atas alfabet tetap. Himpunan seluruh kata dapat didaftar menurut panjang dan urutan leksikografis, sehingga terhitung. Subset kode sah juga paling banyak terhitung.
14. Semua bahasa adalah himpunan kuasa dari $\Sigma^*$ yang terhitung tak hingga. Himpunan kuasa tak terhitung oleh diagonal Cantor. Jumlah TM hanya terhitung, maka terdapat lebih banyak bahasa daripada mesin pengenal.
15. $D=\{w_i:w_i\notin L_i\}$. Pada $w_4$, jika $w_4\in L_4$, maka $w_4\notin D$; jika tidak, maka berada di D. Jadi kedua bahasa berbeda pada kata itu.
16. Tidak. Validitas deskripsi merupakan sifat sintaks yang dapat diperiksa dari kode berhingga, tetapi apakah mesin berhenti pada setiap input merupakan sifat perilaku. Daftar kode semua mesin tidak memberikan daftar efektif kode yang berhenti selalu. Sebuah keputusan tentang subkoleksi total membutuhkan pembuktian tersendiri.
17. $A_{TM}=\{\langle M,w\rangle:M\ \text{menerima}\ w\}$. Validasi kode, simulasikan M pada w, terima bila M menerima. Bila M rej, tolak; bila loop, terus simulasi. Ini pengenal.
18. Andaikan ada H yang memutuskan $A_{TM}$, yaitu selalu berhenti dengan jawaban tepat apakah mesin berkode menerima input berkode.
19. D pada input kode sah x mesin M, jalankan H pada $\langle M,x\rangle$. Jika H ya, D tolak; jika H tidak, D terima. Kode rusak ditolak. Karena H total, D total.
20. Jawaban ya menyatakan D menerima input kode dirinya. Tetapi aturan D membalik ya menjadi penolakan, sehingga menyatakan tidak menerima. Kontradiksi.
21. Jawaban tidak menyatakan D tidak menerima kode dirinya. Tetapi aturan D memilih menerima, kontradiksi.
22. D memperlakukan input x sebagai kode mesin M, dan menjalankan H atas pasangan M dengan input x. Setelah D ditentukan, pembukti memilih x sebagai kode D. Tidak diperlukan fasilitas khusus untuk mengambil kode mesin sendiri dalam prosedur D.

### C

23. Bahasa L co-recognizable jika komplemen relatif atas alfabet sama, $\overline L$, recognizable.
24. Mesin yang terus bergerak kanan pada semua input mengenali bahasa kosong. Membalik dua keadaan terminal yang tidak pernah dicapai tidak mengubah perilaku, sehingga tidak mengenali seluruh kata sebagai komplemen.
25. Komplemennya juga decidable: jalankan pemutus L dan balik keputusan terminal. Karena pemutus selalu berhenti, pembalikan menghasilkan keputusan benar pada setiap input.
26. Jalankan pengenal L dan pengenal komplemen secara bergantian. Jika pengenal L menerima, terima; jika pengenal komplemen menerima, tolak. Setiap input termasuk tepat salah satu bahasa, sehingga salah satu proses pasti mencapai penerimaan dan keputusan berhenti.
27. Pada input yang bukan anggota L, pengenal L dapat berjalan selamanya, sementara pengenal komplemen seharusnya menerima. Menunggu proses pertama selesai dapat memblokir proses kedua. Dovetail memberi kesempatan langkah adil pada keduanya.
28. A_TM recognizable tetapi undecidable. Jika komplemennya recognizable, teorema kedua sisi membuat A_TM decidable, kontradiksi.
29. $A_{TM}$ recognizable, bukan co-recognizable, bukan decidable. $\overline{A_{TM}}$ bukan recognizable, co-recognizable, bukan decidable.
30. Jalankan pengenal A dan B secara dovetail, terima ketika salah satunya menerima. Jika kata anggota union, setidaknya salah satu proses menerima berhingga. Jika bukan anggota, kedua proses tidak pernah menerima, sehingga union tidak menerima.
31. Jika A,B co-recognizable, maka $\overline A,\overline B$ recognizable. Union kedua komplemen recognizable. De Morgan $\overline{A\cap B}=\overline A\cup\overline B$ recognizable, sehingga irisan A,B co-recognizable.

### D

32. Ada fungsi total Turing-computable $f$ yang untuk setiap kata w memenuhi $w\in A$ tepat jika $f(w)\in B$.
33. A decidable. Hitung $f(w)$, tahap ini selesai karena f total computable. Jalankan pemutus B pada hasil, juga selalu selesai, lalu kembalikan keputusan yang sama. Ekuivalensi status memastikan benar.
34. B undecidable. Jika B decidable, transfer pada soal 33 memberi A decidable, kontradiksi.
35. Tidak. Contoh $A=\varnothing$, $B=A_{TM}$. Petakan setiap input ke satu pasangan mesin selalu menolak dan input epsilon (bukan anggota B). Maka $A\le_m B$ karena kedua status selalu false, tetapi B undecidable.
36. Tidak. Contoh $B=\varnothing$, $A=A_{TM}$ dengan fungsi konstan ke satu pasangan yang tidak menerima; $B\le_m A$ namun B decidable. Reduksi menunjukkan cara menyelesaikan masalah sumber dengan oracle target, tidak memaksa sumber lebih sulit.
37. Negasikan ekuivalensi: $w\notin A$ iff $f(w)\notin B$. Ini persis $w\in\overline A$ iff $f(w)\in\overline B$, dengan fungsi total sama.
38. B tidak recognizable. Jika B recognizable, jalankan f lalu pengenal B; hasilnya pengenal A, kontradiksi.
39. Ini adalah reduksi $A\le_m\overline B$, sehingga $\overline B$ tidak recognizable. Tidak langsung menyimpulkan B tidak recognizable.
40. Jika $A\le_m B$ lewat f, $B\le_m C$ lewat g, komposisi $g\circ f$ total computable. $w\in A$ iff $f(w)\in B$ iff $g(f(w))\in C$. Jadi $A\le_m C$.
41. Pembangun kode hanya memanipulasi data berhingga (deskripsi, konstanta masukan dan wrapper instruksi). Ia tidak menunggu mesin yang disusun dieksekusi. Maka penghentiannya tidak bergantung pada perilaku runtime mesin baru.

### E

42. Mesin always-reject berhenti pada setiap input, sehingga setiap pasangan sah dengannya anggota HALT. Tetapi tidak menerima satu pun input, sehingga pasangan tersebut bukan anggota A_TM. Penerimaan lebih spesifik daripada berhenti.
43. Validasi kode pasangan, simulasikan M pada w, terima ketika virtual mencapai acc atau rej. Bila virtual tidak berhenti, simulator tidak menerima. Tepat pasangan berhenti diterima.
44. Jika H menyatakan virtual tidak berhenti, tolak karena tidak menerima. Jika H menyatakan berhenti, simulasikan M(w) sampai terminal (terjamin selesai) dan kembalikan acc/rej sesuai hasil. Hasil adalah pemutus A_TM, mustahil.
45. Bangun N yang mengabaikan input, simulasikan M(w), berhenti jika virtual menerima, masuk loop bila virtual menolak, terus simulasi bila virtual loop. Pemetaan ke $\langle N,\varepsilon\rangle$ adalah ya HALT tepat jika pasangan asli ya A. Kode rusak dipetakan ke mesin yang selalu loop.
46. Bangun P yang mengabaikan input dan simulasikan M(w). Jika virtual mencapai terminal mana pun, P menerima. Bila virtual terus berjalan, P tidak menerima. Pemetaan $\langle P,\varepsilon\rangle$ mempertahankan status HALT ke A. Kode rusak dipetakan ke pasangan yang tidak menerima.
47. HALT recognizable dan undecidable. Jika komplemennya recognizable, teorema kedua sisi menghasilkan pemutus HALT, kontradiksi.
48. $E_{TM}=\{\langle M\rangle:L(M)=\varnothing\}$. Komplemen memuat setiap kode sah mesin dengan bahasa nonkosong, serta kata kode yang tidak valid, karena komplemen diambil relatif seluruh alfabet kode.
49. Jika M(w) menerima, N menerima semua input, bahasa $\Sigma^*$. Jika M(w) menolak atau loop, N tidak menerima input mana pun, bahasa kosong. Ini membuat status E terbalik terhadap acceptance.
50. Wrapper pada soal 49 memberi $\overline{A_{TM}}\le_m E_{TM}$ (dengan kode rusak di sumber komplemen dipetakan ke mesin kosong), dan komplemen A tidak recognizable. Maka E tidak recognizable. Untuk komplemen E, pada kode rusak terima langsung; pada kode mesin sah, dovetail seluruh input dan terima kode saat satu simulasi M menerima. Bahasa N nonkosong iff ada penerimaan berhingga, sehingga komplemen E recognizable.

## Evaluasi penguasaan

Masing-masing 4 poin, total 40. Sasaran 32.

1. Buktikan ekuivalensi DFA decidable menggunakan konstruksi beda simetris dan keterjangkauan; sertakan kode rusak.
2. Buktikan penandaan variabel produktif memutuskan kekosongan CFG melalui dua arah induksi, dan jelaskan mengapa berbeda dari enumerasi derivasi tak berbatas.
3. Buktikan keluarga bahasa atas alfabet biner tak terhitung melalui diagonal dan simpulkan keberadaan bahasa bukan Turing-recognizable.
4. Buktikan $A_{TM}$ undecidable dengan pemutus hipotetis H dan mesin D. Sertakan alasan kode D merupakan input sah dan D sendiri total dalam asumsi.
5. Buktikan teorema $L$ decidable iff L dan komplemennya recognizable. Terapkan untuk menunjukkan $\overline{A_{TM}}$ tidak recognizable.
6. Buktikan transfer decidability dan recognizability melalui reduksi pemetaan, beserta kedua kontraposisi. Jelaskan arah reduksi yang benar.
7. Buat reduksi pemetaan eksplisit $A_{TM}\le_m HALT_{TM}$, dengan penanganan kode rusak dan alasan fungsi total.
8. Buat reduksi pemetaan $HALT_{TM}\le_m A_{TM}$. Jelaskan mengapa kedua bahasa tidak sama walaupun ekuivalen many-one.
9. Buktikan $E_{TM}$ tidak recognizable melalui wrapper mesin, sertakan secara eksplisit status komplemen sumber.
10. Buktikan $\overline{E_{TM}}$ recognizable melalui dovetail, dan simpulkan status E_TM dalam tiga kelas.

### Kunci evaluasi

1. Validasi dua DFA dan alfabet, serta perluas keduanya ke alfabet bersama bila konvensi menghendaki. Bangun produk dengan penerimaan tepat satu komponen penerima, sehingga bahasanya beda simetris. Tanda keterjangkauan dari keadaan awal; berhingga banyak keadaan, proses berhenti. Bila tidak ada penerima terjangkau, bahasa beda simetris kosong, berarti kedua bahasa sama. Bila ada, label jalur adalah kata pembeda, jadi tidak ekuivalen. Kode tidak valid ditolak karena bukan pasangan DFA sah. Seluruh prosedur berhingga, memutuskan $EQ_{\mathrm{DFA}}$.
2. Awal tandai variabel yang langsung menghasilkan kata terminal atau epsilon. Ulangi menandai variabel yang memiliki produksi dengan seluruh variabel di ruas kanan bertanda; berhenti saat stabil. Induksi tahap: setiap tanda baru memberi derivasi terminal dengan menggabungkan derivasi anak yang sudah tersedia. Sebaliknya jika variabel menghasilkan kata terminal, terdapat pohon parse berhingga; induksi tinggi menunjukkan variabel daun-produksi terminal langsung bertanda, lalu setiap induk bertanda setelah semua anak. Maka variabel produktif tepat yang ditandai. Jumlah variabel berhingga sehingga algoritma selesai walaupun grammar memiliki siklus atau derivasi tanpa akhir. Awal produktif tepat jika bahasa tidak kosong.
3. Daftar kata biner $w_0,w_1,\ldots$ terhitung. Andaikan seluruh bahasa dapat didaftar $L_0,L_1,\ldots$. Bentuk $D=\{w_i:w_i\notin L_i\}$. Untuk setiap i, keanggotaan $w_i$ di D berlawanan dengan di $L_i$, sehingga D berbeda dari setiap bahasa pada daftar. Kontradiksi; keluarga bahasa tak terhitung. Deskripsi TM paling banyak terhitung karena kata berhingga, dan setiap TM mengenali satu bahasa, sehingga kelas recognizable paling banyak terhitung. Karena semua bahasa lebih banyak, ada yang bukan recognizable.
4. Asumsikan H total memutuskan A_TM. Bentuk D pada input kode sah x mesin M: jalankan H pada pasangan $\langle M,x\rangle$, jika ya tolak, jika tidak terima; bila x rusak tolak. D total karena H dan parsing total. Gunakan encoding mesin dengan input biner sehingga kode D adalah kata masukan sah dan deskripsi valid. Pada $x=\langle D\rangle$, H ya berarti D menerima kode dirinya, tetapi aturan D menolak; H tidak berarti D tidak menerima, tetapi aturan D menerima. Semua kemungkinan kontradiksi. Jadi H tidak ada.
5. Pemutus L juga pengenal L; membalik hasil memberi pemutus dan pengenal komplemen. Sebaliknya jika dua pengenal tersedia, jalankan keduanya bergantian pada input. Bila pengenal L menerima, terima; bila pengenal komplemen menerima, tolak. Kata berada tepat satu sisi sehingga salah satu pasti menerima berhingga. Maka algoritma total dan benar. A_TM recognizable tetapi undecidable dari diagonal; jika komplemennya recognizable, teorema akan memberi pemutus, kontradiksi.
6. $A\le_m B$ berarti f total computable dan status anggota dipertahankan dua arah. Bila B decidable, jalankan f lalu pemutus B; selalu berhenti dan jawab benar, maka A decidable. Bila B recognizable, jalankan f lalu pengenal B; semua anggota A diterima berhingga, bukan anggota tidak pernah diterima, maka A recognizable. Kontraposisi: A undecidable ⇒ B undecidable; A tidak recognizable ⇒ B tidak recognizable. Jadi untuk bukti kekerasan target B, mulai dari sumber A yang telah diketahui sulit dan reduksi A **ke** B, bukan arah sebaliknya.
7. Pada input sah pasangan $\langle M,w\rangle$, tulis kode wrapper N: abaikan input, simulasi M(w); bila acc, N berhenti; bila rej, N masuk loop; bila M loop, lanjut simulasi tanpa berhenti. Keluarkan $\langle N,\varepsilon\rangle$. Jika input kode rusak, keluarkan pasangan mesin selalu-loop dengan epsilon (bukan anggota HALT). Menulis wrapper dari data M,w berhingga selesai tanpa menjalankan simulasi, jadi fungsi total computable. Untuk input sah, N berhenti tepat ketika M menerima w, sehingga ekuivalensi keanggotaan. Input rusak juga kedua status tidak.
8. Buat P yang mengabaikan input, menyimulasikan M(w), lalu menerima jika M mencapai acc atau rej; jika M loop, terus simulasi. Output $\langle P,\varepsilon\rangle$, atau pasangan tetap mesin selalu menolak untuk kode rusak. Fungsi total karena hanya menghasilkan kode. P menerima epsilon iff M berhenti pada w, jadi reduksi. Kedua bahasa berbeda karena M yang menolak berhenti tetapi tidak menerima; ekuivalensi many-one berarti saling dapat diterjemahkan secara efektif, bukan kesamaan anggota.
9. Pilih sumber $\overline{A_{TM}}$, yang tidak recognizable. Pada pasangan sah $\langle M,w\rangle$, bangun N yang pada setiap input v menyimulasikan M(w); N menerima v tepat jika M menerima w. Maka L(N) kosong tepat bila M tidak menerima w, yakni pasangan di komplemen A. Pada pasangan kode rusak, yang termasuk komplemen sumber, keluarkan mesin selalu-menolak (L kosong). Fungsi membangun kode total computable dan mempertahankan keanggotaan $\overline{A_{TM}}\le_m E_{TM}$. Jika E recognizable, transfer akan mengakibatkan komplemen A recognizable, kontradiksi.
10. Pada input kode yang tidak valid, terima langsung, karena tidak berada di E. Bila kode M sah, daftar seluruh kata input dan jalankan simulasi M pada semua kata secara dovetail. Jika ada simulasi menerima, terima deskripsi M. Jika L(M) nonkosong, terdapat suatu kata yang diterima setelah berhingga langkah dan dovetail menemukannya. Jika L(M) kosong, tidak ada simulasi menerima. Maka komplemen E recognizable. Karena E sendiri tidak recognizable (soal 9), E co-recognizable tetapi bukan recognizable dan bukan decidable.

## Daftar periksa

- Saya dapat membedakan pertanyaan keanggotaan satu mesin dari masalah keputusan tentang segala deskripsi mesin.
- Saya mengetahui algoritma berhingga bagi acceptance, emptiness dan equivalence DFA serta acceptance dan emptiness CFG.
- Saya dapat membuktikan diagonal tanpa mengasumsikan daftar computable yang belum terbukti.
- Saya memahami pengenal dua sisi dan perbedaan komplemen pengenal dari membalik terminal.
- Saya dapat membangun reduksi pemetaan total, menangani kode rusak, dan menjaga arah pembuktian.
- Saya dapat membuktikan ketakterputusan A_TM dan HALT serta ketidakrecognizable E_TM dengan wrapper.
