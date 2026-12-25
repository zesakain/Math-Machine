# Bab 4.1 B — Konversi automata, batas bahasa reguler, dan minimisasi

**Cakupan:** PCO04.06–10. Prasyarat: alfabet dan bahasa formal, DFA, ekspresi reguler formal, produk mesin, NFA dan penutupan epsilon.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J/6.840J *Theory of Computation*, Fall 2020, [Lecture 2: Nondeterminism, Closure Properties, Regular Expressions → Finite Automata](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/d741901d23b4522588e267177c77d10d_MIT18_404f20_lec2.pdf), hlm. 3–10; [Lecture 3: The Regular Pumping Lemma, Finite Automata → Regular Expressions, CFGs](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/a77711ed3d212bf472f3485883a121e0_MIT18_404f20_lec3.pdf), hlm. 2–10. Materi ekuivalensi residual dan minimisasi DFA adalah perluasan mandiri dengan pembuktian, bukan klaim bahwa ia dibahas dalam slide tersebut. Seluruh contoh dan soal disusun baru.

## PCO04.06 — Konstruksi himpunan bagian dan kesetaraan NFA–DFA

### Mengubah pilihan menjadi satu keadaan baru

DFA harus mengetahui dengan pasti satu keadaan berikutnya. NFA dapat mempunyai beberapa kemungkinan lintasan. Tetapi pada akhirnya, jumlah keadaan NFA berhingga.

Gagasan utama: jangan memilih satu cabang NFA. Simpan himpunan dari semua keadaan NFA yang dapat dicapai setelah membaca prefiks.

Konstruksi ini dikenal sebagai *subset construction*, konstruksi himpunan bagian, atau determinisasi. Determinisasi berarti mengubah model menjadi model dengan satu transisi yang ditentukan secara unik bagi setiap keadaan dan simbol.

Jika NFA memiliki $m$ keadaan, terdapat tepat $2^m$ subset dari himpunan keadaannya. Setiap keadaan DFA baru akan berupa salah satu subset tersebut.

### Teorema kesetaraan

Ambil NFA epsilon $N=(Q,\Sigma,\delta,q_0,F)$. Penutupan epsilon suatu himpunan $S$ dilambangkan $E(S)$.

Definisikan DFA $D=(Q_D,\Sigma,\Delta,s_D,F_D)$:

```math
Q_D=\mathcal P(Q),\qquad s_D=E(\{q_0\}),
```

```math
\Delta(S,a)=E\left(\bigcup_{q\in S}\delta(q,a)\right),
\qquad
F_D=\{S\subseteq Q:S\cap F\ne\varnothing\}.
```

Fungsi $\Delta$ total: untuk setiap $S$ dan $a$, hasilnya subset yang terdefinisi, termasuk himpunan kosong. Jika keadaan DFA $\varnothing$, semua transisi menuju $\varnothing$.

**Invariant.** Setelah DFA membaca kata $w$, keadaan DFA $\Delta^*(s_D,w)$ sama persis dengan kumpulan keadaan NFA yang dapat dicapai melalui lintasan dengan rangkaian simbol konsumsi $w$.

Bukti induksi pada panjang $w$:

- Basis epsilon. NFA mengonsumsi nol simbol sehingga hanya dapat bergerak melalui epsilon. Himpunan kemungkinan tepat $E(\{q_0\})=s_D$.
- Langkah $wa$. Andaikan semua keadaan mungkin bagi $w$ telah tersimpan di $S$. Lintasan untuk $wa$ mengonsumsi $a$ terakhir dari keadaan di $S$, lalu hanya melalui epsilon. Jadi tujuan akhir tepat $\Delta(S,a)$. Sebaliknya setiap anggota $\Delta(S,a)$ mempunyai lintasan gabungan seperti itu, sehingga tidak ada keadaan palsu yang ditambahkan.

Maka $D$ menerima $w$ jika dan hanya jika subset akhirnya beririsan $F$, yaitu jika dan hanya jika NFA memiliki lintasan menerima. Jadi

```math
L(D)=L(N).
```

Sebaliknya, setiap DFA menjadi NFA jika setiap transisinya dianggap subset singleton dan semua transisi epsilon kosong. Kedua model memiliki kemampuan mengenali bahasa yang sama.

### Contoh determinisasi lengkap

Ambil NFA atas $\{a,b\}$ dengan keadaan $s,p,f$, awal $s$, penerima $f$.

| Keadaan | Epsilon | a | b |
|---|---|---|---|
| s | {p} | ∅ | {s} |
| p | ∅ | {p,f} | ∅ |
| f | ∅ | ∅ | {f} |

Mulai dari $S=E(\{s\})=\{s,p\}$.

Untuk input $a$, dari $s$ tidak ada tujuan, dari $p$ tujuan $\{p,f\}$. Penutupan epsilon tidak menambah apa pun. Maka $\Delta(\{s,p\},a)=\{p,f\}$.

Untuk input $b$, dari $s$ menuju $s$, lalu epsilon ke $p$, jadi $\Delta(\{s,p\},b)=\{s,p\}$.

Lanjutkan hanya dari himpunan yang terjangkau:

| Nama | Subset | a | b | Penerima? |
|---|---|---|---|---|
| A (awal) | {s,p} | B | A | Tidak |
| B | {p,f} | B | C | Ya |
| C | {f} | D | C | Ya |
| D | ∅ | D | D | Tidak |

Setelah tidak ada nama keadaan baru, konstruksi selesai. Empat keadaan terjangkau, walaupun himpunan kuasa awal berisi delapan subset.

Uji kata $baab$: jalur $A\to A\to B\to B\to C$, diterima. Uji $babaa$: $A\to A\to B\to C\to D\to D$, ditolak.

Bahasa sebenarnya $b^*aa^*b^*$. Baca $b$ nol atau lebih kali di $s$, berpindah epsilon ke $p$, baca setidaknya satu $a$ untuk mencapai $f$ (mungkin membaca beberapa $a$ di $p$ sebelum itu), lalu baca $b$ nol atau lebih di $f$. Tidak ada perpindahan kembali dari $f$ ke $p$. Jadi kata yang sudah mulai blok $b$ terakhir tidak boleh memiliki $a$ baru.

### Mengapa jumlah keadaan dapat tumbuh eksponensial?

Batas $2^m$ adalah batas atas, bukan prediksi jumlah keadaan yang pasti dicapai.

Ada keluarga bahasa yang memang memerlukan sangat banyak keadaan DFA. Misalnya, kata biner dengan simbol ke-$k$ dari akhir sama dengan satu. NFA dapat menebak angka satu yang menjadi posisi penting dan kemudian membaca tepat $k-1$ simbol tersisa. Dengan keadaan awal yang terus membaca serta rantai $k$ keadaan berikut, cukup $k+1$ keadaan.

Mengapa DFA membutuhkan sedikitnya $2^k$ keadaan? Perhatikan seluruh $2^k$ kata panjang $k$. Jika $u$ dan $v$ berbeda pada posisi $j$ (dihitung dari kiri, $1\le j\le k$), tambahkan sufiks $0^{j-1}$. Panjang total menjadi $k+j-1$; posisi ke-$k$ dari akhir adalah posisi $j$ pada kata awal. Maka tepat satu dari $u0^{j-1}$ dan $v0^{j-1}$ diterima.

Jika DFA berada di keadaan sama sesudah $u$ dan $v$, ia harus memberikan hasil akhir sama ketika dibaca sufiks sama. Kontradiksi. Jadi seluruh $2^k$ kata panjang $k$ harus membawa ke keadaan berbeda.

Ini bukan berarti NFA lebih kuat dalam jenis bahasa yang dikenali. Ia dapat lebih ringkas dalam jumlah keadaan.

## PCO04.07 — Ketertutupan dan konstruksi ekspresi reguler ke NFA

### Memecahkan masalah titik pembagian

Pada konkatenasi bahasa $AB$, sebuah kata $w$ diterima bila ada pembagian $w=uv$ dengan $u\in A,v\in B$.

Kita tidak tahu di awal di mana pembagian yang benar. NFA dapat membuat pilihan tanpa harus menetapkan satu titik yang pasti sebelum seluruh kata diketahui.

Ambil dua NFA dengan himpunan keadaan saling lepas (jika perlu, beri nama baru). Awal mesin pertama menjadi awal mesin gabungan. Tambahkan panah epsilon dari setiap keadaan penerima mesin pertama menuju keadaan awal mesin kedua. Hanya keadaan penerima mesin kedua menjadi penerima mesin gabungan.

**Bukti.** Jika $w=uv$ dengan $u\in A,v\in B$, ikuti lintasan penerima pertama untuk $u$, ambil panah epsilon ke mesin kedua, dan ikuti lintasan penerima kedua untuk $v$. Maka gabungan menerima $w$.

Sebaliknya, setiap lintasan menerima gabungan harus melewati salah satu panah baru untuk memasuki mesin kedua; tidak ada panah kembali ke mesin pertama. Pecah lintasan pada perpindahan itu. Bagian pertama mengonsumsi $u$ dan berakhir di penerima mesin pertama, bagian kedua mengonsumsi $v$ dan berakhir di penerima mesin kedua. Jadi $w=uv\in AB$.

Pembagian memungkinkan $u$ atau $v$ kosong apabila mesin terkait menerima epsilon.

### Union

Tambahkan keadaan awal baru $s$ dengan panah epsilon menuju masing-masing awal kedua NFA, dan gunakan gabungan kedua himpunan penerima. Tidak ada perpindahan silang. Setiap lintasan menerima memilih salah satu mesin, sehingga bahasa hasil $A\cup B$.

Meskipun union bisa dibangun langsung melalui produk DFA, konstruksi NFA ini sering menggunakan lebih sedikit keadaan.

### Star

Untuk NFA $N$ dengan awal $q_0$ dan penerima $F$, tambahkan awal baru $s$ yang juga penerima, panah epsilon $s\to q_0$, dan panah epsilon dari setiap $f\in F$ kembali ke $q_0$. Pertahankan semua penerima lama.

Mengapa awal baru harus penerima? Karena nol kali pemilihan faktor menghasilkan epsilon, terlepas dari apakah bahasa asal menerima epsilon.

**Bukti.** Jika $w=u_1u_2\cdots u_k$ dengan setiap $u_i\in A$, untuk $k=0$ gunakan lintasan panjang nol pada $s$. Untuk $k>0$, masuk ke mesin lama dan ikuti lintasan menerima $u_1$, lalu jika masih ada faktor, ambil epsilon kembali awal, dan seterusnya sampai menerima $u_k$.

Sebaliknya, jika lintasan menerima berhenti di $s$, ia mengonsumsi nol simbol (tidak ada panah menuju $s$ dari mesin lama). Jika berhenti pada penerima lama, pecah lintasan pada penggunaan panah epsilon tambahan yang kembali ke awal lama. Setiap potongan dimulai pada $q_0$ dan berakhir di penerima lama, jadi label konsumsi setiap potongan merupakan anggota $A$. Gabungan potongan berada di $A^*$.

Bila bahasa asal memuat epsilon dan muncul siklus epsilon, pemompaan siklus tidak menciptakan masalah: definisi menerima mensyaratkan adanya lintasan berhingga. Setiap lintasan berhingga mengandung sejumlah berhingga potongan.

### Contoh konstruksi regex secara struktural

Bentuk ekspresi reguler dasar terdiri dari $\varnothing,\varepsilon$, simbol alfabet, union, konkatenasi dan star.

Untuk setiap kasus dasar, buat NFA dua keadaan $s,f$ dengan awal $s$, penerima $f$:

- Untuk $\varnothing$, tidak ada panah dari $s$ menuju $f$.
- Untuk $\varepsilon$, ada panah epsilon dari $s$ menuju $f$.
- Untuk simbol $a$, ada panah berlabel $a$ dari $s$ menuju $f$.

Bagi ekspresi gabungan, gunakan konstruksi union, konkatenasi, star tadi pada komponen yang keadaannya diberi nama lepas.

Pembuktian induksi struktural: untuk kasus dasar, bahasa mesin tepat mengikuti makna definisi. Untuk ekspresi yang dibentuk oleh operasi, hipotesis induksi menyediakan NFA yang benar untuk setiap subekspresi. Konstruksi operasi telah dibuktikan menjaga bahasa sesuai semantik ekspresi. Maka setiap regex mempunyai NFA yang setara.

Dari determinisasi, setiap regex menyatakan bahasa reguler.

**Contoh.** Buat NFA bagi $(a\mid b)c^*$.

Pecahan pertama $a\mid b$ dapat direpresentasikan dengan awal $s$, penerima $p$, dua panah dari $s$ ke $p$ berlabel $a$ dan $b$. Pecahan kedua $c^*$ dapat berupa satu keadaan $r$ yang awal sekaligus penerima dengan loop $c$.

Gabungkan melalui epsilon $p\to r$, lalu jadikan hanya $r$ penerima. Tabel:

| Keadaan | ε | a | b | c |
|---|---|---|---|---|
| s (awal) | ∅ | {p} | {p} | ∅ |
| p | {r} | ∅ | ∅ | ∅ |
| r (penerima) | ∅ | ∅ | ∅ | {r} |

Kata $a$ diterima karena setelah $a$ dapat mengambil epsilon menuju $r$; kata $bc^3$ diterima; kata $c$ ditolak karena dari awal tidak ada jalur membaca $c$.

Ini versi yang disederhanakan dari konstruksi struktural. Penyederhanaan boleh dilakukan hanya setelah bahasa tetap terjamin.

### Ketertutupan bahasa reguler

Dengan definisi bahasa reguler sebagai bahasa DFA:

1. Jika $A,B$ reguler, keduanya memiliki DFA.
2. Setiap DFA merupakan NFA khusus.
3. Konstruksi di atas menghasilkan NFA untuk $A\cup B$, $AB$, $A^*$.
4. Determinisasi memberi DFA untuk setiap bahasa hasil.

Maka kelas bahasa reguler tertutup terhadap union, konkatenasi dan star. Bersama komplemen dan irisan dari produk, ini memberi alat untuk merancang mesin dan membuktikan sifat bahasa.

Jangan menganggap argumen serupa otomatis berlaku untuk operasi yang belum dibuktikan. Kita perlu konstruksi atau teorema untuk setiap operasi yang hendak diklaim menjaga kelas.

## PCO04.08 — GNFA dan eliminasi keadaan

### Mengubah mesin kembali menjadi deskripsi pola

Kita telah mengetahui arah regex menuju NFA lalu DFA. Sekarang kita buktikan arah sebaliknya.

GNFA adalah *generalized nondeterministic finite automaton*, automaton berhingga nondeterministik yang diperumum. Transisinya dilabeli ekspresi reguler, bukan hanya satu simbol atau epsilon. Sebuah panah dengan label $R$ dapat mengonsumsi sembarang satu kata dari $\mathcal L(R)$.

Kata *generalisasi* berarti memperluas definisi agar mencakup objek lebih umum. GNFA tidak menambah jenis bahasa yang dapat dinyatakan; label regex memberi cara menggabungkan banyak lintasan menjadi satu panah.

Kita gunakan GNFA bentuk khusus:

- Ada keadaan awal baru $s$ tanpa panah masuk.
- Ada keadaan penerima tunggal baru $f$ tanpa panah keluar.
- Untuk setiap pasangan keadaan yang diizinkan, tersedia satu label regex; jika tidak ada lintasan satu transisi antara pasangan itu, labelnya $\varnothing$.
- Label paralel digabung dengan union.

### Mengubah DFA/NFA menjadi GNFA

Tambahkan awal baru $s$ dengan panah epsilon menuju awal lama. Tambahkan penerima baru $f$ dengan panah epsilon dari setiap penerima lama. Semua keadaan lama kini bukan penerima.

Perlakukan setiap panah simbol sebagai regex simbol dan setiap epsilon sebagai regex epsilon. Gabungkan panah paralel dengan union. Panah tidak ada dianggap label $\varnothing$, bukan $\varepsilon$.

Mengapa kedua simbol berbeda? Label epsilon berarti dapat berpindah dan mengonsumsi kata kosong. Label kosong berarti tidak ada kata yang dapat mengizinkan perpindahan.

Konstruksi ini mempertahankan bahasa: lintasan menerima asli dapat dibungkus dengan dua panah epsilon baru, dan setiap lintasan menerima GNFA melalui $f$ berasal dari lintasan asli yang berhenti pada penerima lama.

### Rumus eliminasi

Misalkan kita ingin menghapus keadaan internal $r$ (bukan $s$ atau $f$). Sebelum dihapus, terdapat label $R_{ij}$, $R_{ir}$, $R_{rr}$ dan $R_{rj}$.

Perbarui label dari $i$ ke $j$, bagi semua $i,j$ yang tersisa:

```math
R'_{ij}=R_{ij}\mid R_{ir}(R_{rr})^*R_{rj}.
```

Penafsiran: jalur dari $i$ ke $j$ bisa menghindari $r$ dan memakai panah lama, atau masuk $r$, melakukan nol atau lebih loop di $r$, lalu keluar ke $j$.

**Invariant eliminasi.** Sesudah menghapus himpunan keadaan internal $K$, bahasa label $R_{ij}$ adalah himpunan kata yang dikonsumsi oleh lintasan berhingga dari $i$ ke $j$ dengan setidaknya satu sisi, semua keadaan internal lintasan berada di $K$. Di sini $i,j$ sendiri belum dihapus. Untuk $i=j$, yang dihitung tetap lintasan dengan setidaknya satu sisi; lintasan tanpa sisi ditangani oleh operasi star ketika dibutuhkan.

Basis $K=\varnothing$: lintasan yang tidak mempunyai keadaan internal adalah satu panah dari $i$ ke $j$, dengan label yang sudah ditetapkan.

Langkah menghapus $r$: lintasan yang keadaan internalnya berada di $K\cup\{r\}$ memiliki dua kemungkinan.

- Tidak mengunjungi $r$, maka kata berada di label lama $R_{ij}$.
- Mengunjungi $r$. Pisahkan lintasan pada kemunculan pertama dan terakhir $r$, dan pada setiap kemunculan $r$ di antaranya. Bagian sebelum $r$ pertama memiliki kata pada $R_{ir}$, setiap bagian antar kemunculan $r$ pada $R_{rr}$, dan bagian akhir pada $R_{rj}$. Maka kata berada di $R_{ir}(R_{rr})^*R_{rj}$.

Sebaliknya, setiap konkatenasi dari label-label ini dapat diwujudkan dengan menggabungkan lintasan yang dijamin invariant lama. Jadi tidak ada kata palsu dan tidak ada kata yang hilang. Perbarui seluruh label menggunakan nilai **sebelum** penghapusan $r$, bukan mencampur label lama dan yang baru saja diubah.

Setelah semua keadaan internal dihapus, hanya $s,f$ tersisa. Karena tidak ada panah masuk ke $s$ dan tidak ada panah keluar dari $f$, seluruh lintasan dari awal ke penerima sekarang diringkas oleh satu label $R_{sf}$.

Maka setiap bahasa DFA mempunyai ekspresi reguler yang setara.

### Contoh eliminasi dua keadaan

Ambil DFA untuk kata atas $\{a,b\}$ dengan jumlah $a$ genap. Keadaan $E,O$, awal dan penerima $E$, setiap $b$ loop, setiap $a$ menukar $E$ dan $O$.

Tambahkan $s\xrightarrow{\varepsilon}E$ dan $E\xrightarrow{\varepsilon}f$.

Eliminasi $O$ terlebih dahulu. Label loop pada $E$ semula $b$:

```math
R'_{EE}=b\mid ab^*a.
```

Alasannya: tetap di $E$ dengan $b$, atau pergi ke $O$ melalui $a$, membaca nol atau lebih $b$, lalu kembali ke $E$ melalui $a$.

Label $s\to E$ tetap epsilon dan $E\to f$ tetap epsilon. Eliminasi $E$:

```math
R_{sf}=\varnothing\mid\varepsilon(b\mid ab^*a)^*\varepsilon
=(b\mid ab^*a)^*.
```

Ekspresi menyatakan kata dengan jumlah $a$ genap, sesuai mesin awal.

Jika urutan eliminasi berbeda, ekspresi yang dihasilkan dapat berbeda bentuk atau ukuran, tetapi invariant menjamin bahasa sama.

### Kesetaraan tiga representasi

Kita telah membuktikan sirkuit konstruksi:

```math
\text{regex}\longrightarrow\text{NFA}
\longrightarrow\text{DFA}
\longrightarrow\text{GNFA}\longrightarrow\text{regex}.
```

Ketiga model awal mendefinisikan kelas bahasa reguler yang sama. Namun cara memecahkan tugas dapat berbeda: regex nyaman untuk pola, DFA untuk keputusan deterministik per simbol, NFA untuk konstruksi fleksibel.

Kesetaraan daya ekspresi tidak berarti ukuran atau biaya komputasi representasi selalu sama.

## PCO04.09 — Lemma pemompaan dan bukti ketidakregularan

### Mengapa kita perlu bukti negatif?

Untuk membuktikan bahasa reguler, cukup menyediakan DFA yang tepat. Tetapi jika kita mencoba beberapa DFA dan gagal, kegagalan desain tidak membuktikan tidak ada DFA yang mungkin.

Kita membutuhkan sifat yang wajib dimiliki seluruh bahasa reguler.

Lemma (Yunani *lēmma*, sesuatu yang diambil sebagai bantuan) adalah hasil yang digunakan dalam pembuktian hasil lain. *Pumping* atau pemompaan berarti mengulang suatu bagian kata.

### Lemma pemompaan reguler

Jika $L$ reguler, terdapat bilangan bulat $p\ge1$ sehingga untuk setiap $w\in L$ dengan $|w|\ge p$, terdapat kata $x,y,z$ yang memenuhi

```math
w=xyz,\qquad |xy|\le p,\qquad |y|\ge1,
\qquad xy^iz\in L\quad\text{untuk semua }i\ge0.
```

Notasi pangkat $y^i$ adalah pengulangan kata, termasuk $y^0=\varepsilon$.

**Urutan kuantor penting.**

1. Ada $p$ yang bergantung pada bahasa/mesin.
2. Untuk **setiap** kata panjang yang memenuhi syarat, ada sedikitnya satu pemisahan yang baik.
3. Untuk pemisahan tersebut, semua jumlah pengulangan $i$ berhasil.

Tidak dikatakan bahwa setiap pemisahan berhasil.

### Pembuktian dari prinsip rumah merpati

Ambil DFA yang mengenali $L$ dengan $p$ keadaan. Untuk kata $w$ sepanjang paling sedikit $p$, lihat $p+1$ keadaan pada lintasan setelah membaca panjang prefiks $0,1,\ldots,p$.

Karena hanya ada $p$ keadaan, dua keadaan sama. Pilih indeks $j<k\le p$ dengan $q_j=q_k$.

Pecah kata menjadi $x$ (prefiks panjang $j$), $y$ (bagian posisi $j+1$ sampai $k$), dan $z$ sisa. Karena $k>j$, $y$ tidak kosong, dan $|xy|=k\le p$.

Lintasan membaca $y$ membawa mesin dari $q_j$ kembali ke $q_j$. Menghapus loop itu atau mengulangnya berapa pun kali tetap membuat mesin berada pada $q_j$ sebelum membaca $z$. Karena kata asli diterima, membaca $z$ dari keadaan itu mengarah ke keadaan penerima.

Maka setiap $xy^iz$ diterima. Lemma terbukti.

### Negasi yang benar

Untuk membuktikan bahasa tidak reguler dengan lemma, kita menunjukkan tidak ada $p$ yang dapat memenuhi sifat pemompaan.

Secara logis, syarat yang perlu kita buktikan:

- Untuk setiap $p\ge1$, pilih satu kata $w\in L$ dengan $|w|\ge p$.
- Untuk **setiap** pemisahan $w=xyz$ yang memenuhi $|xy|\le p$, $|y|\ge1$,
- temukan $i\ge0$ (boleh bergantung pemisahan) sehingga $xy^iz\notin L$.

Ini seperti permainan kuantor. Kita tidak boleh memilih satu pemisahan yang mudah rusak, karena lemma hanya menjamin ada satu pemisahan yang baik.

### Contoh terstruktur: panjang dua blok sama

Bahasa

```math
L=\{a^nb^n:n\ge0\}
```

tidak reguler.

Andaikan reguler dan ambil $p$ dari lemma. Pilih $w=a^pb^p$. Kata ini anggota $L$ dan panjang $2p$.

Untuk pemisahan sah apa pun $w=xyz$ dengan $|xy|\le p$, seluruh $y$ terletak dalam blok $a$ pertama. Karena $|y|\ge1$, $y=a^r$ dengan $1\le r\le p$.

Ambil $i=0$. Maka $xy^0z=a^{p-r}b^p$, yang mempunyai jumlah $a$ lebih sedikit daripada jumlah $b$, jadi bukan anggota $L$.

Ini berlaku untuk setiap pemisahan sah. Kontradiksi dengan lemma. Jadi $L$ tidak reguler.

### Contoh: jarak antarpangkat kuadrat

Bahasa unary

```math
S=\{a^{n^2}:n\ge0\}
```

tidak reguler.

Andaikan reguler dengan panjang pemompaan $p$. Ambil $w=a^{p^2}$, sebuah anggota panjang paling sedikit $p$. Pada setiap pemisahan sah, $y=a^r$ dengan $1\le r\le p$.

Pompa $i=2$, sehingga panjang baru $p^2+r$. Namun

```math
p^2<p^2+r\le p^2+p<(p+1)^2.
```

Tidak ada bilangan kuadrat sempurna di antara dua kuadrat berurutan tersebut. Jadi kata hasil bukan anggota $S$.

Contoh ini menunjukkan pumping dapat membuktikan batas pola panjang unary, tidak hanya pola dua simbol.

### Menggunakan ketertutupan

Bahasa semua kata biner dengan jumlah nol sama dengan jumlah satu tidak reguler. Kita dapat membantu bukti dengan irisan.

Andaikan $B$ reguler. Bahasa $0^*1^*$ reguler karena dinyatakan regex. Maka $B\cap 0^*1^*$ reguler oleh ketertutupan irisan.

Tetapi irisan itu tepat $\{0^n1^n:n\ge0\}$, yang baru dibuktikan tidak reguler (hanya mengganti alfabet $a,b$). Kontradiksi.

Strategi: gunakan operasi yang terbukti menjaga kelas untuk menyaring bahasa menuju sebuah bahasa tidak reguler yang telah diketahui.

### Bukan karakterisasi dua arah

Lemma pemompaan adalah sifat perlu bagi bahasa reguler. Kebalikannya tidak benar: ada bahasa tidak reguler yang memenuhi sifat pemompaan.

Contoh yang dapat diperiksa:

```math
L=\{a^ib^jc^k:i,j,k\ge0,\ i=0\text{ atau }j=k\}.
```

Bahasa ini tidak reguler. Irisan dengan $ab^*c^*$ adalah $\{ab^nc^n:n\ge0\}$. Jika terdapat DFA untuk irisan itu, mulai mesin dari keadaan yang dicapai setelah membaca huruf $a$ dan batasi alfabet menjadi $\{b,c\}$; mesin tersebut akan mengenali $\{b^nc^n:n\ge0\}$, tidak mungkin.

Tetapi $L$ memenuhi sifat pemompaan dengan $p=1$:

- Jika kata dimulai $a$, maka $i\ge1,j=k$. Ambil $y$ simbol $a$ pertama. Semua pemompaan mempertahankan $j=k$; bahkan jika seluruh $a$ hilang, syarat $i=0$ mengizinkan.
- Jika kata tidak dimulai $a$, maka $i=0$. Ambil simbol pertama yang ada (karena panjang minimal satu); ia $b$ atau $c$. Mengulang atau menghapus simbol itu mempertahankan bentuk $b^jc^k$ dan $i=0$.

Jadi pemisahan baik tersedia bagi setiap kata nonkosong; semua pengulangan mempertahankan keanggotaan. Namun bahasa tetap tidak reguler.

Kesimpulan epistemologis: lolos dari satu pengujian yang diperlukan belum membuktikan objek memenuhi seluruh definisi. Lemma pemompaan dapat membuktikan ketidakregularan saat dilanggar, bukan regularitas ketika berhasil.

## PCO04.10 — Ekuivalensi keadaan dan minimisasi DFA

Bagian ini adalah pengayaan dengan pembuktian mandiri. Kita mencari representasi DFA yang tidak menyimpan perbedaan keadaan yang tidak relevan terhadap keputusan mendatang.

### Kesetaraan keadaan

Untuk DFA total $M=(Q,\Sigma,\delta,q_0,F)$, dua keadaan $p,q$ ekuivalen jika untuk setiap sufiks $w$,

```math
\delta^*(p,w)\in F
\quad\Longleftrightarrow\quad
\delta^*(q,w)\in F.
```

Tulis $p\sim q$.

Dengan kata lain, kedua keadaan memberi keputusan akhir sama untuk setiap masukan lanjutan yang mungkin. Istilah ekuivalensi berasal dari Latin *aequivalere*, bernilai sama. Di sini "sama" berarti perilaku penerimaan masa depan sama, bukan nomor keadaan sama.

Sifat refleksif, simetris, transitif mengikuti kesamaan semua hasil Boolean, sehingga $\sim$ merupakan relasi ekuivalensi.

Jika $p\sim q$, maka untuk setiap simbol $a$, $\delta(p,a)\sim\delta(q,a)$. Buktinya untuk sufiks $w$:

```math
\delta^*(\delta(p,a),w)=\delta^*(p,aw).
```

Karena $p\sim q$, penerimaan ruas kanan sama dengan penerimaan $\delta^*(q,aw)=\delta^*(\delta(q,a),w)$. Maka keadaan tujuan ekuivalen.

Selain itu $p\sim q$ mengharuskan keduanya sama-sama penerima atau sama-sama bukan penerima, dari sufiks $\varepsilon$.

### DFA quotient

Hapus dulu keadaan tak terjangkau. Lalu bentuk keadaan baru dari kelas ekuivalensi $[p]$.

Definisikan transisi baru

```math
\widehat\delta([p],a)=[\delta(p,a)].
```

Definisi ini sah karena jika wakil $p$ diganti $q$ ekuivalen, tujuan mereka berada di kelas sama. Keadaan awal $[q_0]$, penerima semua kelas yang anggotanya penerima.

Induksi menunjukkan setelah kata $w$, keadaan quotient tepat kelas keadaan mesin asli setelah $w$. Karena kelas tidak mencampur penerima dengan penolak, bahasa tetap sama.

### Algoritma refinement partisi

*Partisi* ialah pemecahan suatu himpunan menjadi blok-blok tidak kosong, saling lepas, yang union-nya seluruh himpunan. *Refinement* berarti memperhalus partisi dengan memecah blok menjadi blok lebih kecil tanpa menggabungkan blok terpisah.

Mulai dengan partisi berdasarkan penerimaan: $F$ dan $Q\setminus F$, buang blok kosong. Ini memisahkan keadaan yang dapat dibedakan oleh kata kosong.

Pada setiap langkah, dua keadaan dalam blok sama harus dipisahkan jika untuk suatu simbol, tujuan mereka berada di blok berbeda pada partisi langkah sebelumnya.

Ulangi hingga partisi tidak berubah. Proses berhenti: setiap perubahan menambah jumlah blok dan jumlah blok paling banyak jumlah keadaan.

Bukti kebenaran melalui relasi $\sim_k$: dua keadaan tidak dapat dibedakan oleh sufiks panjang paling banyak $k$.

- $\sim_0$ tepat pembagian berdasarkan status penerima karena satu-satunya kata panjang nol epsilon.
- $\sim_{k+1}$ berlaku tepat ketika keduanya $\sim_k$ dan setiap pasangan tujuan untuk simbol sama berada dalam $\sim_k$. Sufiks panjang paling banyak $k+1$ berupa epsilon atau sebuah simbol diikuti sufiks panjang paling banyak $k$.

Maka partisi pada langkah ke-$k$ adalah kelas $\sim_k$. Jika satu langkah tidak mengubah partisi, aturan yang sama tidak akan mengubahnya pada langkah berikut; induksi memberi semua relasi $\sim_j$ selanjutnya sama. Setiap kata berhingga mempunyai panjang tertentu, sehingga partisi stabil adalah kelas $\sim$.

### Contoh minimisasi lengkap

Ambil DFA berikut atas $\{0,1\}$:

| Keadaan | 0 | 1 | Penerima? |
|---|---|---|---|
| A (awal) | B | C | Tidak |
| B | B | D | Tidak |
| C | B | C | Ya |
| D | B | D | Ya |
| U | U | U | Tidak |

Keadaan $U$ tidak terjangkau dari $A$, jadi hapus.

Partisi awal $\{\{A,B\},\{C,D\}\}$. Dalam blok $A,B$, keduanya pada input nol menuju blok $\{A,B\}$ dan pada satu menuju $\{C,D\}$. Dalam blok $C,D$, nol menuju blok bukan penerima, satu menuju blok penerima. Tidak ada pemisahan lagi.

Hasil quotient:

| Kelas | 0 | 1 | Penerima? |
|---|---|---|---|
| N={A,B} (awal) | N | Y | Tidak |
| Y={C,D} | N | Y | Ya |

Bahasanya semua kata yang berakhir satu. Dua keadaan memang perlu, sebab kata epsilon ditolak dan kata $1$ diterima. DFA satu keadaan memiliki hasil sama untuk semua kata (keadaan tidak pernah berubah), sehingga mustahil.

### Minimalitas melalui kata pembeda

Mengapa quotient selalu minimal, bukan hanya lebih kecil?

Untuk setiap dua kelas berbeda $[p]\ne[q]$, dari definisi ekuivalensi terdapat suatu sufiks $w$ yang membuat penerimaan dari $p$ dan $q$ berbeda. Karena semua keadaan quotient terjangkau, pilih prefiks $u_p,u_q$ yang membawa dari awal ke masing-masing kelas.

Jika mesin DFA lain yang mengenali bahasa sama membawa $u_p$ dan $u_q$ ke keadaan sama, maka melanjutkan sufiks $w$ memberi hasil sama. Namun pada mesin quotient hasilnya berbeda, berarti bahasa sama tidak mungkin.

Maka setiap kelas berbeda membutuhkan keadaan berbeda di mesin mana pun yang mengenali bahasa ini. Jadi quotient memiliki jumlah keadaan terkecil.

### Residual bahasa dan keunikan minimal

Untuk bahasa $L$, definisikan residual oleh prefiks $u$:

```math
u^{-1}L=\{v\in\Sigma^*:uv\in L\}.
```

Notasi invers di sini bukan membalik kata secara fisik; ia menyatakan himpunan kelanjutan yang membuat prefiks $u$ diterima.

Dua prefiks $u,v$ ekuivalen bila residualnya sama, yaitu apabila untuk setiap kelanjutan $w$, $uw\in L$ tepat ketika $vw\in L$.

Jika $L$ reguler, residual prefiks hanya bergantung pada keadaan DFA setelah prefiks. Ada berhingga banyak residual.

Sebaliknya, jika hanya ada berhingga banyak residual, buat DFA dengan keadaan residual $u^{-1}L$; awal $\varepsilon^{-1}L=L$; penerima residual yang mengandung epsilon; transisi pada $a$ menuju $(ua)^{-1}L$. Definisi transisi sah: jika residual $u,v$ sama, maka untuk setiap $w$, $uaw\in L$ tepat ketika $vaw\in L$, sehingga residual $ua,va$ sama. Induksi memberi keadaan setelah membaca $u$ adalah residual $u^{-1}L$, dan penerimaan ekuivalen $\varepsilon\in u^{-1}L$, yakni $u\in L$.

Ini bentuk teorema Myhill–Nerode: bahasa reguler tepat ketika jumlah residual berbeda berhingga. Nama ini menghormati John Myhill dan Anil Nerode.

Setiap DFA minimal memiliki satu keadaan untuk setiap residual yang terjangkau. Karena transisi dan status penerima ditentukan oleh residual, dua DFA minimal untuk bahasa sama isomorfik (sama strukturnya hingga penamaan ulang keadaan).

**Contoh bukti negatif dengan residual.** Untuk $L=\{a^nb^n:n\ge0\}$, prefiks $a^i$ dan $a^j$ berbeda residual bila $i\ne j$: kelanjutan $b^i$ membuat $a^ib^i\in L$, tetapi $a^jb^i\notin L$. Jadi residual tak hingga, sehingga bahasa tidak reguler. Ini bukti lain selain lemma pemompaan.

**Peta sumber.** Lecture 2 hlm. 3–6 mendasari subset dan epsilon, hlm. 7–10 ketertutupan serta regex→NFA. Lecture 3 hlm. 2–5 GNFA dan penghapusan keadaan, hlm. 6–10 pumping lemma dan aplikasi dengan closure. PCO04.10 bukan perluasan klaim sumber; ia adalah pembuktian aljabar/graf mandiri untuk memberi dasar minimisasi dan bukti negatif alternatif.

## Latihan bertahap

### A — Determinisasi (1–10)

1. Sebuah NFA mempunyai lima keadaan. Berapa batas atas jumlah keadaan DFA hasil subset?
2. Mengapa subset kosong harus memiliki transisi yang terdefinisi untuk setiap simbol?
3. NFA mempunyai keadaan $s,p,f$; epsilon $s\to p$, panah $p\xrightarrow{a}f$, tidak ada panah lain. Awal $s$, penerima $f$. Tentukan subset awal.
4. Determinisasikan NFA soal 3 pada alfabet $\{a,b\}$ dengan daftar hanya keadaan terjangkau.
5. Pada hasil soal 4, tentukan apakah epsilon, $a$, $aa$, dan $b$ diterima.
6. NFA tanpa epsilon dengan awal $s$, penerima $f$; untuk simbol satu, $\delta(s,1)=\{s,f\}$; untuk nol, $\delta(s,0)=\{s\}$; semua transisi dari $f$ kosong. Determinisasikan.
7. Jelaskan bahasa NFA soal 6 melalui invariant DFA.
8. Jika NFA memiliki satu keadaan awal sekaligus penerima dan panah epsilon loop ke dirinya, tetapi tidak ada transisi simbol atas alfabet $\{a\}$, tentukan DFA hasil.
9. Buktikan subset yang beririsan dengan penerima asli harus menjadi penerima dalam hasil determinisasi.
10. Untuk bahasa biner dengan simbol kelima dari akhir satu, berapa keadaan NFA berdasarkan tebakan posisi dan batas bawah DFA berdasarkan kata panjang lima?

### B — Closure dan regex (11–20)

11. Buat NFA untuk $\{a\}\cup\{bb\}$ dengan awal epsilon ke dua cabang.
12. Buat NFA untuk $\{a\}\{b\}$ menggunakan panah epsilon antar mesin.
13. Bangun NFA untuk $\{a\}^*$ dengan konstruksi star (awal baru yang penerima).
14. Apakah NFA star dari bahasa kosong menerima epsilon? Apakah ia menerima $a$?
15. Buat regex semua kata yang terdiri dari nol atau lebih salinan blok $ab$ atau $ba$.
16. Buat NFA langsung bagi regex $(a\mid b)^*c$.
17. Buat NFA bagi $\varepsilon\mid ab$ dengan dua cabang.
18. Jelaskan mengapa concatenation memerlukan penerima mesin pertama diubah menjadi nonpenerima dalam konstruksi dua mesin, kecuali ada alasan lain yang dibuktikan.
19. Buktikan $A^*A^*=A^*$ dari definisi.
20. Jika $A,B$ reguler, apakah $A^*BC$ pasti reguler jika $C$ reguler? Sebutkan rangkaian ketertutupan.

### C — GNFA (21–30)

21. Beri makna label $\varnothing$ dan label $\varepsilon$ pada panah GNFA. Mengapa berbeda?
22. Dua panah paralel dari $i$ ke $j$ berlabel $a$ dan $bb$. Apa label gabungannya?
23. Jika label $i\to r$ adalah $a$, loop $r\to r$ adalah $b$, dan $r\to j$ adalah $c$, serta label langsung $i\to j$ adalah $\varnothing$, tentukan label baru setelah eliminasi $r$.
24. Ulangi soal 23 dengan label langsung $d$.
25. Jika $R_{ir}=\varnothing$, hitung hasil eliminasi pada label $i\to j$.
26. Jika $R_{rr}=\varnothing$ tetapi kedua label masuk dan keluar adalah $a,b$, hitung kontribusi melalui $r$.
27. DFA satu keadaan awal/penerima dengan loop $a$ dan $b$. Bentuk GNFA standar lalu eliminasi keadaan lama.
28. DFA untuk kata atas $\{a\}$ dengan panjang ganjil memiliki keadaan $E,O$, awal $E$, penerima $O$, transisi $a$ menukar keadaan. Beri regex melalui eliminasi $O$ setelah menambah awal/penerima baru.
29. Mengapa kita tidak boleh menghapus keadaan awal GNFA khusus sebelum menyelesaikan konversi?
30. Buktikan invariant eliminasi untuk satu keadaan internal tanpa mengasumsikan bahwa lintasan mengunjungi keadaan itu hanya satu kali.

### D — Pumping lemma (31–40)

31. Nyatakan lemma pemompaan dengan urutan kuantor yang benar.
32. Untuk DFA dengan tujuh keadaan, mengapa melihat delapan prefiks dari kata panjang minimal tujuh cukup menemukan pengulangan keadaan?
33. Buktikan $\{0^n1^{2n}:n\ge0\}$ tidak reguler.
34. Buktikan $\{a^{3n}b^n:n\ge0\}$ tidak reguler.
35. Buktikan bahasa unary $\{a^{n^3}:n\ge0\}$ tidak reguler.
36. Untuk bahasa $\{a^nb^n:n\ge0\}$ dan $p=4$, pilih kata saksi dan jelaskan seluruh kemungkinan panjang bagian yang dipompa.
37. Mengapa memilih satu pemisahan yang gagal dipompa tidak cukup membuktikan bahasa tidak reguler?
38. Buktikan semua kata atas $\{a,b\}$ dengan jumlah $a$ dua kali jumlah $b$ tidak reguler, menggunakan irisan.
39. Beri contoh bahasa reguler tak hingga dan tunjukkan satu panjang pemompaan yang benar dari DFA.
40. Pada bahasa pengayaan yang memenuhi pumping namun tidak reguler di pelajaran, jelaskan mengapa kata $a^3b^2c^2$ masih termasuk setelah huruf pertama dipompa nol kali.

### E — Ekuivalensi dan minimalitas (41–50)

41. Untuk dua keadaan ekuivalen, apa yang dapat dikatakan tentang status penerima keduanya? Bukti dengan sufiks kosong.
42. Buktikan jika $p\sim q$, maka $\delta(p,a)\sim\delta(q,a)$.
43. Dalam DFA dengan keadaan $A,B$, awal $A$, penerima $B$, input $0$ tetap, input $1$ menukar, tunjukkan $A,B$ tidak ekuivalen.
44. Sebuah DFA memiliki keadaan $s,p,q$; semua penerima, seluruh transisi total, semua terjangkau. Berapa keadaan minimal untuk bahasa mesin?
45. DFA atas $\{a\}$ memiliki keadaan $s,p,q$; awal $s$, penerima $p,q$; transisi $s\to p\to q\to q$. Minimalkan.
46. Pada soal 45, beri bahasa DFA minimal.
47. Untuk $L=\{a^nb^n:n\ge0\}$, tunjukkan prefiks $a^2,a^5$ mempunyai residual berbeda.
48. Untuk bahasa kata biner berakhir nol, tentukan semua residual berbeda dan berapa keadaan minimum.
49. Jika refinement partisi pada suatu langkah tidak berubah, jelaskan mengapa semua langkah kemudian tidak berubah.
50. Beri alasan mengapa dua DFA minimal yang sama bahasanya dapat berbeda nama keadaan tetapi tidak berbeda struktur transisi hingga isomorfisme.

## Pembahasan latihan

### A

1. $2^5=32$ subset, termasuk himpunan kosong.
2. DFA membutuhkan fungsi transisi total. Jika tidak ada keadaan NFA yang mungkin, tidak ada lintasan yang dapat dilanjutkan; union atas himpunan kosong kosong dan penutupannya tetap kosong. Jadi semua simbol membawa subset kosong ke dirinya.
3. $E(\{s\})=\{s,p\}$.
4. Definisikan $A=\{s,p\}$ (awal), $B=\{f\}$ (penerima), $D=\varnothing$. Tabel:
   
   | Keadaan | a | b |
   |---|---|---|
   | A | B | D |
   | B | D | D |
   | D | D | D |
   
   Tidak ada subset terjangkau lain.
5. Epsilon berakhir $A$, ditolak. $a$ berakhir $B$, diterima. $aa$ dan $b$ berakhir $D$, ditolak.
6. Awal $A=\{s\}$, penerima $B=\{s,f\}$. Dari kedua subset, nol menuju $A$, satu menuju $B$. Karena $f$ tidak punya transisi keluar, hanya cabang $s$ yang dapat melanjutkan.
7. Setelah setiap prefiks, $s$ selalu mungkin; $f$ mungkin tepat ketika simbol terakhir satu. Maka bahasa seluruh kata biner berakhir satu, tidak termasuk epsilon.
8. Subset awal $\{s\}$ penerima; pada $a$ menuju $\varnothing$ penolak; $\varnothing$ loop pada $a$. Bahasa $\{\varepsilon\}$.
9. Invariant determinisasi menjamin subset akhir persis semua keadaan yang dapat dijangkau NFA setelah konsumsi kata. NFA menerima bila terdapat satu lintasan yang berakhir pada penerima, tepat ketika subset beririsan dengan $F$. Maka aturan penerima diperlukan untuk kesetaraan.
10. NFA menggunakan enam keadaan: satu awal menebak dan lima keadaan rantai setelah membaca posisi yang ditebak. DFA memerlukan paling sedikit $2^5=32$, karena dua kata berbeda panjang lima dapat dibedakan oleh sufiks nol dengan panjang yang membuat posisi perbedaannya tepat kelima dari akhir.

### B

11. Awal baru $s$ epsilon ke $p$ dan $q$. Cabang pertama $p\xrightarrow a f_1$. Cabang kedua $q\xrightarrow b r\xrightarrow b f_2$. Penerima $\{f_1,f_2\}$, tidak ada panah lain. Hanya kata $a$ atau $bb$ mencapai penerima.
12. Mesin pertama $p\xrightarrow a q$, mesin kedua $r\xrightarrow b f$. Tambahkan epsilon $q\to r$. Awal $p$, hanya $f$ penerima. Kata yang diterima persis $ab$.
13. Awal baru $s$ penerima, epsilon $s\to p$; mesin lama $p\xrightarrow a f$, penerima lama $f$ juga penerima; epsilon $f\to p$. Epsilon atau setiap jumlah salinan $a$ dapat mencapai penerima.
14. Ya, awal baru menerima tanpa membaca masukan. Tidak, karena tidak ada lintasan penerima yang mengonsumsi anggota bahasa kosong; star-nya hanya epsilon.
15. $(ab\mid ba)^*$.
16. Keadaan awal $s$ loop pada $a,b$; panah $c$ menuju $f$ penerima tanpa transisi keluar. Bahasa tepat blok biner huruf $a,b$ diakhiri satu $c$.
17. Awal $s$ epsilon menuju $f$ penerima untuk cabang kosong dan epsilon ke $p$; cabang kedua $p\xrightarrow a q\xrightarrow b f$. Semua panah lain kosong. Bahasa $\{\varepsilon,ab\}$.
18. Jika penerima lama tetap penerima, lintasan dapat berhenti setelah kata dari $A$ tanpa membaca kata dari $B$, menghasilkan penerimaan ekstra bila kata itu tidak berada dalam $AB$. Dengan hanya penerima mesin kedua, setiap lintasan menerima harus melewati bagian kedua. Bila $B$ menerima epsilon, pengaruh tersebut sudah ditangani panah epsilon antar mesin dan lintasan menerima kosong di mesin kedua.
19. Jika $u,v\in A^*$, masing-masing berupa daftar berhingga anggota $A$. Gabungkan kedua daftar, sehingga $uv\in A^*$. Jadi $A^*A^*\subseteq A^*$. Sebaliknya $\varepsilon\in A^*$, maka setiap $w\in A^*$ dapat ditulis $w\varepsilon\in A^*A^*$. Kedua inklusi memberi kesamaan.
20. Ya. $A^*$ reguler oleh closure star; $A^*B$ reguler oleh closure konkatenasi; lalu $(A^*B)C$ reguler dengan operasi yang sama.

### C

21. $\varnothing$ tidak menawarkan satu pun kata untuk melewati panah, sehingga setara tidak ada panah. $\varepsilon$ menawarkan tepat kata kosong, sehingga perpindahan sah tanpa mengonsumsi simbol. Makna bahasanya berbeda.
22. $a\mid bb$.
23. Dengan formula eliminasi, $\varnothing\mid ab^*c=ab^*c$.
24. $d\mid ab^*c$.
25. Kontribusi $\varnothing(R_{rr})^*R_{rj}=\varnothing$, sehingga label tetap $R_{ij}$.
26. Karena $\varnothing^*=\{\varepsilon\}$ sebagai bahasa, kontribusinya $a\varepsilon b=ab$.
27. Tambahkan $s\xrightarrow{\varepsilon}q$, $q\xrightarrow{\varepsilon}f$, loop $q\to q$ berlabel $a\mid b$. Eliminasi $q$ memberi $\varepsilon(a\mid b)^*\varepsilon=(a\mid b)^*$.
28. Tambah $s\xrightarrow{\varepsilon}E$ dan $O\xrightarrow{\varepsilon}f$. Eliminasi $O$; karena tidak ada loop lama $O$, label $E\to E$ menjadi $aa$ lewat $O$, label $E\to f$ menjadi $a$. Eliminasi $E$ memberi $(aa)^*a$, semua kata unary panjang ganjil.
29. Invariant akhir meringkas lintasan dari awal tetap $s$ ke penerima tetap $f$. Menghapus $s$ akan menghilangkan titik asal untuk bahasa tersebut dan merusak bentuk akhir dua keadaan. Konstruksi menyediakan keadaan internal yang dapat dihapus tanpa mengubah kedua ujung.
30. Untuk label lama dengan internal dalam $K$, setelah menghapus $r$ setiap lintasan dari $i$ ke $j$ yang menggunakan $r$ dapat dipisah pada semua kemunculan $r$. Potongan masuk berlabel $R_{ir}$, potongan antara kunjungan berlabel $R_{rr}$ dan dapat sebanyak nol atau lebih, potongan keluar $R_{rj}$. Jadi kontribusi $R_{ir}(R_{rr})^*R_{rj}$. Sebaliknya setiap rangkaian kata pada label itu mempunyai lintasan gabungan. Tambahkan label langsung untuk lintasan yang tidak memakai $r$. Kedua arah membuktikan kesetaraan.

### D

31. Jika $L$ reguler, ada $p\ge1$ sehingga untuk setiap $w\in L$ dengan $|w|\ge p$ terdapat $x,y,z$ dengan $w=xyz$, $|xy|\le p$, $|y|\ge1$ dan untuk setiap $i\ge0$, $xy^iz\in L$.
32. Prefiks panjang 0 sampai 7 menghasilkan delapan keadaan yang dikunjungi, tetapi hanya ada tujuh keadaan berbeda yang tersedia. Prinsip rumah merpati menjamin dua kunjungan pada keadaan sama. Bagian kata di antaranya tak kosong dan membentuk loop.
33. Andaikan reguler dengan panjang pemompaan $p$. Pilih $0^p1^{2p}$. Semua pemisahan sah mempunyai $y=0^r$ untuk $r\ge1$ karena $|xy|\le p$. Dengan $i=0$, hasil $0^{p-r}1^{2p}$ tidak memenuhi jumlah satu dua kali jumlah nol. Kontradiksi.
34. Pilih $w=a^{3p}b^p$. Pemisahan sah memompa $y=a^r$ dengan $1\le r\le p$. Pemompaan nol mengurangi jumlah $a$ tanpa mengubah jumlah $b$, jadi bukan anggota.
35. Pilih $w=a^{p^3}$. Semua pemisahan sah memiliki $|y|=r$ dengan $1\le r\le p$. Pompa $i=2$ menghasilkan panjang $p^3+r$, yang memenuhi $p^3<p^3+r\le p^3+p<(p+1)^3$. Bukan panjang kubus sempurna.
36. Pilih $w=aaaabbbb=a^4b^4$. Karena $|xy|\le4$ dan $y$ nonkosong, panjang $y$ mungkin 1,2,3,4; semuanya hanya huruf $a$. Pada semua kemungkinan, $i=0$ merusak kesamaan jumlah simbol.
37. Lemma hanya menyatakan **ada** satu pemisahan yang baik bagi tiap kata panjang. Satu pemisahan buruk mungkin hidup berdampingan dengan pemisahan baik. Negasinya menuntut semua pemisahan sah dapat dirusak untuk kata saksi tiap $p$.
38. Andaikan bahasa $L$ reguler. Irisan $L\cap a^*b^*$ adalah $\{a^{2n}b^n:n\ge0\}$. Bahasa $a^*b^*$ reguler, sehingga irisan seharusnya reguler. Namun pumping pada kata $a^{2p}b^p$ menghapus bagian $a$ saja dan merusak perbandingan dua banding satu. Kontradiksi.
39. $L=a^*$ direalisasikan DFA satu keadaan awal/penerima dengan loop $a$. Panjang pemompaan $p=1$ benar: setiap kata nonkosong memiliki simbol $a$ pertama sebagai $y$, dan seluruh jumlah pengulangan tetap kata atas $a$.
40. Mengambil $x=\varepsilon$, $y=a$, $z=a^2b^2c^2$, pompa nol menghasilkan $a^2b^2c^2$. Jumlah $b$ dan $c$ masih sama, maka syarat $j=k$ terpenuhi. Bahkan saat jumlah awal $a$ hanya satu, penghapusan menghasilkan $i=0$, yang juga diperbolehkan.

### E

41. Sufiks $\varepsilon$ tidak mengubah keadaan. Dari ekuivalensi, $p\in F$ jika dan hanya jika $q\in F$.
42. Untuk setiap sufiks $w$, penerimaan dari $\delta(p,a)$ pada $w$ sama dengan penerimaan dari $p$ pada $aw$. Karena $p\sim q$, hasil sama dengan dari $q$ pada $aw$, lalu sama dengan dari $\delta(q,a)$ pada $w$. Jadi ekuivalen.
43. Sufiks kosong membedakan $A$ penolak dan $B$ penerima. Tidak perlu menguji kata lain.
44. Semua kata diterima karena fungsi total dan seluruh keadaan penerima. Semua keadaan ekuivalen; DFA minimal satu keadaan penerima dengan loop seluruh simbol.
45. Partisi awal $\{\{s\},\{p,q\}\}$. Transisi $p,q$ sama-sama menuju kelas penerima $\{p,q\}$, sehingga tak perlu dipecah. Quotient dua keadaan: $S=\{s\}$ penolak, $P=\{p,q\}$ penerima, $a$ membawa $S$ ke $P$ dan $P$ tetap $P$.
46. $a^+$, semua kata nonkosong yang hanya berisi $a$.
47. Sufiks $b^2$ menjadi anggota residual $(a^2)^{-1}L$ (residual prefiks $a^2$), karena $a^2b^2\in L$; tetapi $a^5b^2\notin L$. Jadi residual berbeda.
48. Ada dua residual. Jika prefiks berakhir nol, kelanjutan epsilon diterima; semua kelanjutan nonkosong diterima tepat ketika berakhir nol. Jika prefiks tidak berakhir nol (termasuk kosong), epsilon tidak diterima, dan kelanjutan nonkosong tetap diterima tepat ketika berakhir nol. Kedua residual berbeda oleh epsilon, dan hanya dua kemungkinan. DFA minimal dua keadaan.
49. Aturan langkah berikut hanya bergantung pada blok asal sekarang dan blok tujuan sekarang. Jika partisi tidak berubah satu langkah, kondisi pemisahan berikutnya identik dengan sebelumnya, sehingga tidak ada pemisahan lagi. Induksi memberi stabil semua langkah.
50. Setiap keadaan terjangkau dalam DFA minimal berkorespondensi tepat satu residual bahasa. Karena transisi dari residual prefiks $u$ pada simbol $a$ harus menuju residual $ua$ dan penerimaan ditentukan oleh apakah residual memuat epsilon, struktur ditentukan oleh bahasa. Pemberian nama keadaan bebas, tetapi korespondensi residual memberi isomorfisme.

## Evaluasi penguasaan

Masing-masing 4 poin. Total 40 poin, sasaran 32.

1. Nyatakan konstruksi determinisasi NFA epsilon secara lengkap dan buktikan invariant yang menghubungkan lintasan.
2. Determinisasikan NFA berikut atas $\{a,b\}$: keadaan $s,p,q,f$, awal $s$, penerima $f$; epsilon $s\to p,q$; $p\xrightarrow a p$, $p\xrightarrow b f$, $q\xrightarrow b q$, $q\xrightarrow a f$; panah lain kosong. Tampilkan semua subset terjangkau dan bahasa hasil.
3. Buktikan NFA concatenation menerima tepat $AB$, termasuk jika salah satu bahasa menerima epsilon. Mengapa konstruksi NFA star membutuhkan cara menerima nol faktor?
4. Bangun NFA yang tepat bagi regex $(ab\mid b)^*a$. Buktikan dua arah dari jalur penerima.
5. Turunkan rumus eliminasi keadaan GNFA melalui invariant, termasuk alasan operasi star digunakan dan semantik label kosong.
6. Untuk DFA unary dengan keadaan $0,1,2$ menyimpan panjang modulo tiga, awal/penerima nol dan simbol $a$ menaikkan sisa modulo tiga, konversikan ke regex dengan eliminasi keadaan.
7. Buktikan bahasa $\{a^nb^{n+2}:n\ge0\}$ tidak reguler melalui pumping lemma. Tuliskan struktur kuantor.
8. Buktikan bahasa unary $\{a^{2^n}:n\ge0\}$ tidak reguler melalui jarak antar panjang.
9. Minimalkan DFA berikut: keadaan $A,B,C,D$, awal $A$, penerima $C,D$, transisi nol/satu dari $A$ menuju $B,C$, dari $B$ ke $B,D$, dari $C$ ke $C,A$, dari $D$ ke $C,B$. Tunjukkan refinement sampai stabil dan bahasa quotient melalui invariant.
10. Buktikan dua arah teorema residual Myhill–Nerode dalam versi jumlah residual berhingga. Gunakan untuk memberi bukti alternatif bahwa $\{a^nb^{2n}:n\ge0\}$ tidak reguler.

### Kunci evaluasi

1. Ambil $Q_D=\mathcal P(Q)$, awal $E(\{q_0\})$, penerima semua subset beririsan $F$, transisi $\Delta(S,a)=E(\bigcup_{q\in S}\delta(q,a))$. Basis: lintasan yang tidak mengonsumsi simbol hanya epsilon, sehingga kumpulan awal tepat. Langkah: setiap lintasan yang mengonsumsi $wa$ terdiri dari lintasan yang mengonsumsi $w$, kemudian transisi $a$ terakhir dan mungkin epsilon. Sumber transisi terakhir berada pada subset untuk $w$. Sebaliknya setiap anggota himpunan rumus mempunyai lintasan gabungan. Maka subset sama tepat dengan seluruh tujuan mungkin; beririsan $F$ tepat berarti ada lintasan menerima.
2. Subset awal $S=\{s,p,q\}$. Tabel:
   
   | Subset | a | b | Penerima? |
   |---|---|---|---|
   | S={s,p,q} | P={p,f} | Q={q,f} | Tidak |
   | P={p,f} | R={p} | Z={f} | Ya |
   | Q={q,f} | Z={f} | T={q} | Ya |
   | R={p} | R | Z | Tidak |
   | T={q} | Z | T | Tidak |
   | Z={f} | D=∅ | D | Ya |
   | D=∅ | D | D | Tidak |
   
   Cabang $p$ membaca nol atau lebih $a$ diikuti satu $b$ terakhir; cabang $q$ membaca nol atau lebih $b$ diikuti satu $a$ terakhir. Bahasa $a^*b\mid b^*a$. Contoh $a,b$ diterima; $aa,bb$ ditolak; $aaab$ dan $bbba$ diterima.
3. Tambah epsilon dari seluruh penerima mesin pertama menuju awal kedua, hanya penerima kedua tetap penerima. Jika $w=uv$, rangkai lintasan penerima $u$ di pertama, epsilon baru, lalu lintasan penerima $v$ di kedua. Bila salah satunya epsilon, lintasannya tetap sah tanpa simbol. Sebaliknya setiap lintasan gabungan menerima harus berpindah dari mesin pertama ke kedua; satu perpindahan terjadi karena tak ada panah balik. Bagian sebelum/sesudah perpindahan memberi $u\in A,v\in B$. Untuk star, nol faktor berarti epsilon harus diterima untuk setiap bahasa asal, termasuk bahasa kosong. Keadaan awal baru penerima menyediakan lintasan tanpa transisi untuk kasus itu.
4. Gunakan keadaan $s,p,f$, awal $s$, penerima hanya $f$. Dari $s$ pada $b$ kembali $s$ (blok $b$). Dari $s$ pada $a$ dapat menuju $p$ (awal blok $ab$) atau menuju $f$ (simbol $a$ terakhir). Dari $p$ pada $b$ kembali $s$; tidak ada transisi lain. Setiap lintasan menerima melakukan nol atau lebih putaran di $s$ yang membaca $b$ atau $ab$, kemudian mengambil panah $a$ menuju $f$, setelah itu harus habis input. Maka bahasa berada dalam regex. Sebaliknya untuk setiap faktorisasi kata sesuai regex, ikuti putaran untuk tiap blok dan panah terakhir; ada lintasan menerima.
5. Invariant: label $R_{ij}$ menyatakan semua kata dari lintasan dengan setidaknya satu sisi dari keadaan tersisa $i$ ke $j$ dan keadaan internalnya hanya yang telah dihapus. Jika $r$ dihapus, lintasan yang tidak melewatinya tetap di $R_{ij}$. Lintasan yang melewati $r$ terurai menjadi bagian masuk $R_{ir}$, nol atau lebih lintasan antar kunjungan $R_{rr}$, dan bagian keluar $R_{rj}$. Star merepresentasikan seluruh jumlah kunjungan ulang; kontribusi total $R_{ir}(R_{rr})^*R_{rj}$. Arah sebaliknya melalui penggabungan lintasan dari label lama. Union dengan label langsung memberi formula. Label $\varnothing$ menandakan tidak ada perpindahan mungkin; label epsilon menandakan perpindahan berlabel kosong mungkin. Mengganti satu dengan lainnya mengubah bahasa.
6. Tambahkan $s\xrightarrow{\varepsilon}0$ dan $0\xrightarrow{\varepsilon}f$. Mesin lama mempunyai panah $0\xrightarrow a1\xrightarrow a2\xrightarrow a0$. Eliminasi $1$ menghasilkan label $aa$ dari $0$ ke $2$. Eliminasi $2$ menghasilkan loop $aaa$ pada $0$. Eliminasi $0$ memberi $\varepsilon(aaa)^*\varepsilon=(aaa)^*$. Bahasa tepat panjang kelipatan tiga.
7. Andaikan reguler dan biarkan $p\ge1$ adalah panjang pemompaan. Pilih $w=a^pb^{p+2}$. Untuk setiap pemisahan $xyz=w$ dengan $|xy|\le p$ dan $|y|\ge1$, $y=a^r$, $1\le r\le p$. Pilih $i=0$. Kata hasil memiliki $p-r$ huruf $a$ dan $p+2$ huruf $b$; jumlah kedua bukan $(p-r)+2$. Jadi hasil di luar bahasa. Karena berlaku untuk setiap pemisahan sah, tidak ada pemisahan baik sebagaimana disyaratkan lemma. Kontradiksi.
8. Untuk setiap $p\ge1$, pilih $m$ sehingga $2^m>p$. Kata $w=a^{2^m}$ anggota dengan panjang paling sedikit $p$. Pada setiap pemisahan sah, panjang bagian pompa $r$ memenuhi $1\le r\le p$. Ambil $i=2$: panjang $2^m+r$ memenuhi $2^m<2^m+r<2^{m+1}$. Tidak ada pangkat dua di antara dua panjang itu, maka kata hasil bukan anggota. Jadi lemma gagal untuk setiap $p$.
9. Semua keadaan terjangkau: $B,C$ dari $A$, $D$ dari $B$ pada satu. Partisi awal $\{\{A,B\},\{C,D\}\}$. Dalam blok pertama, nol menuju blok pertama dan satu menuju blok kedua. Dalam blok kedua, nol menuju blok kedua dan satu menuju blok pertama. Tidak ada pemisahan. Quotient dua keadaan $N=\{A,B\}$ (awal, penolak), $Y=\{C,D\}$ penerima. Nol mempertahankan kelas, satu menukar. Invariant $Y$ tepat saat jumlah satu yang dibaca ganjil. Kedua kelas berbeda oleh epsilon, jadi DFA minimal dan bahasanya kata dengan jumlah satu ganjil.
10. Jika $L$ reguler, residual $u^{-1}L$ ditentukan hanya oleh keadaan akhir setelah prefiks $u$, sehingga jumlah residual paling besar jumlah keadaan DFA. Sebaliknya jika residual berbeda berhingga, jadikan residual sebagai keadaan. Awal $L$, penerima residual yang memuat epsilon, transisi dari $u^{-1}L$ pada $a$ ke $(ua)^{-1}L$. Definisi sah karena kesamaan residual memastikan keanggotaan setiap kelanjutan $aw$ sama, jadi residual berikutnya sama. Induksi memberi residual setelah prefiks $u$ persis $u^{-1}L$, sehingga menerima tepat ketika $u\in L$. Untuk bahasa $\{a^nb^{2n}:n\ge0\}$, prefiks $a^i,a^j$ untuk $i\ne j$ mempunyai residual berbeda: kelanjutan $b^{2i}$ menerima prefiks $a^i$ saja. Ada tak hingga banyak residual, sehingga tidak reguler.

## Daftar periksa

- Saya dapat membangun DFA subset dan membuktikan bahwa tidak ada lintasan penerima NFA yang hilang.
- Saya dapat membuktikan closure union, concatenation dan star dengan konstruksi NFA, lalu membuktikan regex dapat dikonversi.
- Saya memahami GNFA sebagai ringkasan lintasan dan dapat menggunakan rumus eliminasi dengan label lama.
- Saya dapat menggunakan pumping lemma dengan urutan kuantor yang benar.
- Saya tidak menyimpulkan regularitas hanya karena sifat pemompaan terlihat terpenuhi.
- Saya dapat menghitung partisi ekuivalensi keadaan, membangun quotient, dan membuktikan minimalitas melalui kata pembeda.
- Saya memahami residual sebagai himpunan semua kelanjutan dan dapat memakainya untuk bukti ketidakregularan.
