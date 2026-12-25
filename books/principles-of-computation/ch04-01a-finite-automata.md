# Bab 4.1 A — Bahasa formal dan mesin keadaan berhingga

**Cakupan:** PCO04.01–05. Prasyarat: himpunan, fungsi, relasi, induksi, produk Kartesius, logika kuantor.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J/6.840J *Theory of Computation*, Fall 2020, [Lecture 1: Introduction, Finite Automata, Regular Expressions](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/b4d9bf1573dccea21bee82cfba4224d4_MIT18_404f20_lec1.pdf), hlm. 6–12; [Lecture 2: Nondeterminism, Closure Properties, Regular Expressions → Finite Automata](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/d741901d23b4522588e267177c77d10d_MIT18_404f20_lec2.pdf), hlm. 3–10. Ini adalah audit catatan kuliah resmi, bukan klaim bahwa setiap halaman buku Sipser edisi ketiga telah dipetakan. Pembuktian dan latihan di bawah disusun kembali secara mandiri.

## PCO04.01 — Alfabet, kata dan bahasa formal

### Apa yang kita modelkan?

Ketika sebuah mesin membaca masukan, kita perlu mendefinisikan apa yang boleh dibaca dan apa yang dimaksud dengan masukan yang sah. Kita tidak harus memulai dengan manusia, jaringan, atau bahasa pemrograman. Kita mulai dengan simbol.

**Alfabet** adalah himpunan berhingga simbol. Biasanya alfabet dinyatakan dengan huruf Yunani $\Sigma$ (sigma). Istilah alfabet berasal dari dua huruf awal Yunani, alpha dan beta. Huruf dalam matematika ini boleh berupa apa pun yang dianggap satu simbol.

Contohnya:

- $\Sigma=\{0,1\}$, alfabet biner.
- $\Sigma=\{a,b,c\}$, tiga simbol berbeda.
- $\Sigma=\{\mathtt{on},\mathtt{off}\}$, dua simbol. Setiap token dianggap satu simbol walaupun tulisan token menggunakan beberapa karakter.

Pilihan unit atomis ini penting. Istilah *token* berarti satu unit masukan, bukan otomatis satu huruf teks.

Sebuah **kata** (word, string) atas $\Sigma$ adalah urutan berhingga simbol dari alfabet tersebut. Urutan boleh memiliki pengulangan. Jadi $101$ dan $110$ berbeda, walaupun kedua kata memiliki jumlah simbol nol dan satu yang sama.

Kata kosong dilambangkan $\varepsilon$ (epsilon). Ia tidak memiliki simbol sama sekali. Panjang kata $w$ adalah $|w|$. Misalnya $|101|=3$ dan $|\varepsilon|=0$.

### Pangkat alfabet

Dengan $\Sigma^n$ kita nyatakan himpunan semua kata sepanjang $n$. Misalnya untuk alfabet biner,

```math
\Sigma^0=\{\varepsilon\},\qquad
\Sigma^1=\{0,1\},\qquad
\Sigma^2=\{00,01,10,11\}.
```

Mengapa $\Sigma^0$ memiliki satu anggota? Hanya ada satu cara menyusun urutan tanpa posisi, yaitu urutan kosong. Ini juga konsisten dengan aturan banyak kata $\lvert\Sigma^n\rvert=s^n$ bagi $|\Sigma|=s>0$.

Setiap posisi dapat diisi secara independen dengan $s$ pilihan. Aturan perkalian memberi $s^n$.

Definisikan

```math
\Sigma^*=\bigcup_{n=0}^\infty \Sigma^n,\qquad
\Sigma^+=\bigcup_{n=1}^\infty \Sigma^n.
```

$\Sigma^*$ terdiri dari seluruh kata berhingga, termasuk epsilon. $\Sigma^+$ mengecualikan epsilon. Bintang disebut *Kleene star*, menghormati Stephen Cole Kleene (1909–1994).

Jika alfabet berhingga dan tidak kosong, $\Sigma^*$ terhitung tak hingga: urutkan kata menurut panjang, kemudian menurut urutan simbol yang telah dipilih. Setiap kata akhirnya muncul. Jangan mengacaukannya dengan himpunan semua urutan tak hingga, yang merupakan objek berbeda.

### Konkatenasi kata

Konkatenasi (dari Latin *concatenare*, merantai) berarti menyambungkan dua urutan.

Jika $u=010$ dan $v=11$, maka $uv=01011$. Kita tidak menjumlahkan angka biner. Kita hanya menyusun simbol berturut-turut.

Sifat dasar:

```math
|uv|=|u|+|v|,\qquad
(uv)w=u(vw),\qquad
u\varepsilon=\varepsilon u=u.
```

Namun $uv$ belum tentu sama dengan $vu$. Contoh $u=0$, $v=1$ memberi $01\ne10$.

Jika $w^k$ berarti konkatenasi $k$ salinan $w$, kita definisikan $w^0=\varepsilon$ untuk setiap kata. Maka $w^2$ berarti dua salinan berurutan, tidak berkaitan dengan pemangkatan nilai integer.

Prefiks adalah bagian awal kata, sufiks bagian akhir, dan substring atau subkata bersebelahan adalah potongan posisi berturut-turut. Istilah prefiks/sufiks berasal dari Latin *praefigere* (memasang di depan) dan *suffigere* (memasang di belakang).

Pada kata $abcab$, $abc$ prefiks, $cab$ sufiks, dan $bca$ substring. Kata $ac$ merupakan subsekuens (boleh melewati posisi), tetapi bukan substring kata tersebut.

### Bahasa formal

Bahasa formal adalah sembarang himpunan kata atas alfabet tertentu.

```math
L\subseteq\Sigma^*.
```

Contoh:

```math
L_1=\{00,11\},\qquad
L_2=\{0^n1^n:n\ge0\},\qquad
L_3=\{w\in\{0,1\}^*:|w|\text{ genap}\}.
```

$L_1$ berhingga, $L_2,L_3$ tak hingga, tetapi setiap kata di dalamnya berhingga.

Objek $\varnothing$ berbeda dari $\{\varepsilon\}$:

- $\varnothing$ adalah bahasa yang tidak memiliki kata.
- $\{\varepsilon\}$ memiliki satu kata, yaitu kata kosong.

Oleh karena itu $\varepsilon\notin\varnothing$ tetapi $\varepsilon\in\{\varepsilon\}$. Simbol epsilon bukan suatu karakter rahasia yang dibaca mesin.

**Pertanyaan keanggotaan.** Diberikan kata $w$, apakah $w\in L$? Dalam teori komputasi, ini merupakan salah satu bentuk masalah keputusan: jawab ya atau tidak.

Namun mendefinisikan bahasa tidak otomatis menyediakan prosedur untuk memutuskan keanggotaan. Kita akan membedakan bahasa yang dapat dikenali mesin sederhana dan bahasa yang membutuhkan model lebih kuat.

### Dua kata yang hampir sama tetapi berbeda

Pertimbangkan bahasa $L$ yang memuat setiap kata biner dengan jumlah angka satu genap. Kata $11$ diterima, $101$ diterima, $111$ tidak diterima, dan $\varepsilon$ diterima karena jumlah angka satu nol (bilangan genap).

Mesin tidak perlu mengingat seluruh kata. Cukup mengetahui apakah jumlah satu yang telah dibaca genap atau ganjil.

Pengamatan ini menjadi pintu masuk automata berhingga.

## PCO04.02 — Mesin keadaan berhingga dan DFA

### Keadaan adalah ringkasan riwayat

Bayangkan mesin membaca kata dari kiri ke kanan dan, setelah setiap simbol, menyimpan informasi terbatas.

**Keadaan** (state) adalah ringkasan dari riwayat pembacaan yang masih diperlukan untuk perilaku selanjutnya.

*Automaton* berasal dari Yunani *automatos*, bertindak sendiri. Automata adalah bentuk jamak. Finite automaton berarti automaton yang memiliki jumlah keadaan berhingga, walaupun panjang masukan tidak dibatasi di muka.

DFA adalah singkatan dari *deterministic finite automaton*, automaton berhingga deterministik. Deterministik berarti setiap pasangan keadaan dan simbol menentukan tepat satu keadaan berikutnya.

### Definisi lima unsur

DFA dinyatakan sebagai

```math
M=(Q,\Sigma,\delta,q_0,F).
```

- $Q$ adalah himpunan keadaan berhingga dan tidak kosong.
- $\Sigma$ alfabet masukan.
- $\delta:Q\times\Sigma\to Q$ fungsi transisi total.
- $q_0\in Q$ keadaan awal.
- $F\subseteq Q$ himpunan keadaan penerima.

Kata *transisi* berarti perpindahan dari satu keadaan ke keadaan lain (Latin *transire*, menyeberang). Total berarti setiap pasangan dalam $Q\times\Sigma$ mempunyai tepat satu hasil. Dalam diagram, sebuah simbol mungkin melabeli loop, tetapi tidak boleh hilang begitu saja jika kita memakai definisi DFA total.

Keadaan penerima bukan instruksi untuk menghentikan mesin sebelum akhir masukan. Mesin menerima hanya jika keadaan setelah seluruh kata dibaca termasuk $F$.

### Fungsi transisi diperpanjang

Untuk membaca satu kata, kita perlu memperluas $\delta$ menjadi $\delta^*:Q\times\Sigma^*\to Q$.

Definisi rekursif:

```math
\delta^*(q,\varepsilon)=q,\qquad
\delta^*(q,wa)=\delta(\delta^*(q,w),a),\quad a\in\Sigma.
```

Baris pertama mengatakan tidak ada transisi jika tidak ada simbol.

Baris kedua mengatakan baca prefiks $w$, kemudian simbol terakhir $a$.

DFA menerima $w$ tepat ketika $\delta^*(q_0,w)\in F$. Bahasa mesin adalah

```math
L(M)=\{w\in\Sigma^*:\delta^*(q_0,w)\in F\}.
```

Bahasa disebut reguler bila terdapat DFA yang menerimanya. Istilah reguler (Latin *regularis*, mengikuti aturan) di sini adalah kelas matematis tertentu, bukan sinonim sembarang pola yang tampak rapi.

### Contoh 1: paritas jumlah satu

Ambil $Q=\{E,O\}$; $E$ berarti jumlah satu yang dibaca sejauh ini genap, $O$ ganjil. Keadaan awal $E$, penerima $F=\{E\}$.

| Keadaan | Input 0 | Input 1 | Penerima? |
|---|---|---|---|
| E (awal) | E | O | Ya |
| O | O | E | Tidak |

Untuk $w=10110$,

```math
E\xrightarrow{1}O\xrightarrow{0}O\xrightarrow{1}E
\xrightarrow{1}O\xrightarrow{0}O.
```

Akhir $O$, sehingga kata ditolak.

**Bukti bahwa mesin tepat.** Kita gunakan invariant: setelah membaca setiap prefiks $u$, keadaan adalah $E$ jika banyaknya angka satu pada $u$ genap, dan $O$ jika ganjil.

Kata *invariant* berasal dari Latin *invarians*, tidak berubah. Yang tidak berubah bukan nilai keadaan, melainkan hubungan antara keadaan dan isi prefiks.

Basis induksi: prefiks kosong memiliki nol angka satu, mesin berada di $E$.

Langkah: membaca nol tidak mengubah jumlah satu; transisi mempertahankan keadaan. Membaca satu mengubah paritas; transisi bertukar antara $E,O$. Invariant tetap berlaku.

Setelah seluruh kata dibaca, penerimaan tepat berarti paritas genap. Jadi mesin benar.

### Contoh 2: menyimpan sufiks yang relevan

Bahasa $L$ terdiri dari kata biner yang berakhir dengan $01$.

Kita perlu membedakan tiga keadaan:

- $q_0$: belum ada sufiks yang merupakan prefiks nonkosong dari $01$.
- $q_1$: sufiks saat ini $0$.
- $q_2$: kata saat ini berakhir $01$.

| Keadaan | Input 0 | Input 1 |
|---|---|---|
| q0 (awal) | q1 | q0 |
| q1 | q1 | q2 |
| q2 (penerima) | q1 | q0 |

Dalam keadaan $q_2$, membaca nol membuat sufiks relevan menjadi $0$. Membaca satu membuat akhir kata $11$, jadi kembali $q_0$.

Contoh kata $0101$: $q_0\to q_1\to q_2\to q_1\to q_2$, diterima. Kata $011$ berakhir $q_0$, ditolak.

Perhatikan perbedaan dengan bahasa yang **mengandung** substring $01$. Jika sudah mengandung, informasi itu tidak dapat hilang oleh simbol berikutnya. Keadaan penerima dalam mesin untuk substring tersebut akan menjadi sink penerima dengan loop pada semua simbol. Untuk sufiks, keadaan penerima dapat ditinggalkan.

### Contoh 3: bilangan modulo tiga

Kata biner ditafsirkan sebagai bilangan nonnegatif (nol awal diperbolehkan). Kita definisikan $\varepsilon$ sebagai nilai nol untuk contoh ini.

Setelah prefiks bernilai $v$, membaca bit $a\in\{0,1\}$ membuat nilai baru $2v+a$. Jika sisa bagi tiga adalah $r$, sisa baru adalah $(2r+a)\bmod3$.

Keadaan $Q=\{0,1,2\}$, awal nol, penerima nol.

| Sisa | Input 0 | Input 1 |
|---|---:|---:|
| 0 (awal, penerima) | 0 | 1 |
| 1 | 2 | 0 |
| 2 | 1 | 2 |

Invariant: keadaan setelah prefiks $u$ sama dengan nilai biner $u$ modulo tiga. Basis nilai kosong nol. Langkah mengikuti formula $2v+a$. Maka bahasa mesin memuat tepat kata yang nilai binernya habis dibagi tiga.

Jika aturan bahasa melarang kata kosong, kita harus mengubah mesin: tambahkan keadaan awal baru yang bukan penerima, lalu transisi pertama mengikuti perhitungan dari nol. Jangan mengubah definisi domain secara diam-diam.

### Keadaan mati dan keterjangkauan

Keadaan mati (sink penolak) adalah keadaan bukan penerima yang semua transisinya kembali ke dirinya sendiri. Jika format masukan telah dilanggar secara permanen, kita bisa masuk ke keadaan mati.

Contoh: bahasa $0^*1^*$ memuat kata dengan semua nol sebelum semua satu. Setelah membaca satu, simbol nol berikutnya merusak format. Kita gunakan keadaan $Z$ (belum membaca satu), $U$ (sudah membaca satu), dan $D$ (format salah).

| Keadaan | Input 0 | Input 1 | Penerima? |
|---|---|---|---|
| Z (awal) | Z | U | Ya |
| U | D | U | Ya |
| D | D | D | Tidak |

Sebuah keadaan yang tidak terjangkau dari awal tidak memengaruhi bahasa, karena tidak ada prefiks yang membawa mesin ke keadaan tersebut.

Untuk membuktikan mesin benar, uji beberapa kata membantu mendeteksi kesalahan, tetapi bukan bukti semua kata. Bukti invariant menggunakan induksi pada seluruh panjang kata.

## PCO04.03 — Operasi bahasa dan ekspresi reguler

### Mengoperasikan himpunan kata

Ambil bahasa $A,B\subseteq\Sigma^*$. Operasi union memilih kata yang berada pada salah satu, irisan memilih kata yang berada pada keduanya, dan komplemen selalu relatif terhadap alfabet tetap.

```math
A\cup B=\{w:w\in A\text{ atau }w\in B\},
```

```math
A\cap B=\{w:w\in A\text{ dan }w\in B\},\qquad
\overline A=\Sigma^*\setminus A.
```

Konkatenasi bahasa berbeda dari konkatenasi satu kata:

```math
AB=\{uv:u\in A,\ v\in B\}.
```

Contoh $A=\{a,ab\}$ dan $B=\{\varepsilon,b\}$. Kita memperoleh $AB=\{a,ab,abb\}$. Dua pasangan yang menghasilkan $ab$ tetap memberi satu anggota yang sama.

$A\{\varepsilon\}=A=\{\varepsilon\}A$. Sebaliknya, $A\varnothing=\varnothing=\varnothing A$, karena tidak ada faktor yang dapat dipilih dari bahasa kosong.

Definisikan

```math
A^0=\{\varepsilon\},\qquad A^{n+1}=A^n A,
\qquad A^*=\bigcup_{n\ge0}A^n,\qquad
A^+=\bigcup_{n\ge1}A^n.
```

Setiap kata dalam $A^*$ adalah konkatenasi sejumlah berhingga kata dari $A$, termasuk nol pilihan. Jadi $\varepsilon\in A^*$ untuk semua $A$.

Akibat penting: $\varnothing^*=\{\varepsilon\}$, dan $\{\varepsilon\}^*=\{\varepsilon\}$. Jika $A$ memuat epsilon, $A^+$ juga memuat epsilon; tanda plus untuk bahasa berarti satu atau lebih faktor, bukan selalu kata hasil yang panjangnya positif.

### Ekspresi reguler sebagai tata bentuk

Ekspresi reguler atau regex formal bukan kode implementasi tertentu. Ia adalah ekspresi yang dibangun dari kasus dasar dan tiga operasi.

Kasus dasar:

- $\varnothing$ menyatakan bahasa kosong.
- $\varepsilon$ menyatakan bahasa singleton $\{\varepsilon\}$.
- Untuk tiap $a\in\Sigma$, ekspresi $a$ menyatakan bahasa $\{a\}$.

Jika $R,S$ ekspresi reguler, bentuk baru:

- $(R\mid S)$ menyatakan union bahasa keduanya.
- $(RS)$ menyatakan konkatenasi.
- $(R^*)$ menyatakan Kleene star.

Kita tulis $\mathcal L(R)$ untuk bahasa yang dinyatakan ekspresi $R$.

```math
\mathcal L(R\mid S)=\mathcal L(R)\cup\mathcal L(S),
```

```math
\mathcal L(RS)=\mathcal L(R)\mathcal L(S),\qquad
\mathcal L(R^*)=\mathcal L(R)^*.
```

Prioritas umum: star terlebih dahulu, lalu konkatenasi, lalu union. Gunakan tanda kurung jika ragu.

Contoh $ab^*$ berarti $a$ diikuti sejumlah $b$, sehingga $a,ab,abb,\ldots$ termasuk. Ekspresi $(ab)^*$ berarti nol atau lebih salinan blok $ab$: $\varepsilon,ab,abab,\ldots$. Keduanya berbeda.

Dalam regex formal dasar, penulisan $R^+$ boleh digunakan sebagai singkatan $RR^*$, dan $R?$ sebagai singkatan $(\varepsilon\mid R)$. Kita sedang mendefinisikan singkatan matematika, bukan mengandalkan fitur pustaka tertentu. Fitur tambahan dalam mesin regex praktis, seperti backreference, tidak otomatis termasuk ekspresi reguler formal.

### Membaca dan merancang pola

**Contoh 1.** Semua kata biner berakhir $01$.

```math
R=(0\mid1)^*01.
```

Alasan dua arah: bila kata dibangkitkan oleh ekspresi, dua simbol terakhir adalah $01$. Sebaliknya, bila kata berakhir $01$, prefiks sebelumnya adalah kata biner sembarang yang berada dalam $(0\mid1)^*$.

**Contoh 2.** Semua kata biner dengan tepat dua angka satu.

```math
R=0^*10^*10^*.
```

Setiap blok nol boleh kosong. Tidak ada sumber angka satu lain, jadi tepat dua.

**Contoh 3.** Jumlah angka satu genap.

```math
R=0^*(10^*10^*)^*.
```

Setelah nol awal, setiap pengulangan mengandung dua angka satu yang boleh dipisahkan dan diikuti nol. Sebaliknya, setiap kata dengan jumlah satu genap dapat dipartisi menjadi pasangan satu menurut urutan, dengan blok nol ditempatkan sesuai ekspresi.

**Contoh 4.** Kata terdiri dari blok $ab$ atau simbol $c$:

```math
R=(ab\mid c)^*.
```

Kata $abcab$ dapat dipisah $ab,c,ab$, maka termasuk. Kata $acb$ tidak dapat dipisah seperti itu.

### Kesetaraan ekspresi bukan kesamaan tulisan

Dua regex bisa menyatakan bahasa sama tanpa tulisan identik. Contoh $(a\mid b)$ dan $(b\mid a)$ memiliki bahasa sama karena union komutatif.

Identitas berikut benar secara bahasa:

```math
R\varepsilon=\varepsilon R=R,\qquad
R\varnothing=\varnothing R=\varnothing,
```

```math
(R\mid\varnothing)=R,\qquad
(R^*)^*=R^*.
```

Tanda sama di sini berarti bahasanya sama, bukan string ekspresinya sama.

Untuk identitas terakhir, setiap faktor dalam $(A^*)^*$ merupakan gabungan sejumlah berhingga kata dari $A$. Meratakan daftar faktor tetap menghasilkan sejumlah berhingga kata dari $A$, jadi termasuk $A^*$. Arah sebaliknya: setiap kata pada $A^*$ dapat dipilih sebagai satu faktor pada $(A^*)^*$.

Konkatenasi mendistribusi union: $A(B\cup C)=AB\cup AC$. Namun $(A\cup B)^*$ tidak sama secara umum dengan $A^*\cup B^*$. Ambil $A=\{a\}$ dan $B=\{b\}$; kata $ab$ berada di kiri tetapi tidak kanan.

**Batas tahap ini.** Kita telah mendefinisikan makna ekspresi reguler secara struktural. Bukti bahwa semua regex dapat dikenali DFA (dan setiap DFA mempunyai regex yang setara) akan melibatkan NFA serta konversi mesin, dibahas berikutnya.

## PCO04.04 — Produk mesin, komplemen dan irisan

### Menjalankan dua mesin pada simbol sama

Jika dua DFA memiliki alfabet sama, kita bisa menyimpan kedua keadaan sekaligus dalam pasangan.

Misalkan

```math
M_1=(Q_1,\Sigma,\delta_1,s_1,F_1),\qquad
M_2=(Q_2,\Sigma,\delta_2,s_2,F_2).
```

Mesin produk mempunyai $Q=Q_1\times Q_2$, keadaan awal $(s_1,s_2)$, dan transisi

```math
\delta((p,q),a)=(\delta_1(p,a),\delta_2(q,a)).
```

Setelah suatu kata, invariant pasangan:

```math
\delta^*((p,q),w)
=(\delta_1^*(p,w),\delta_2^*(q,w)).
```

Bukti induksi: untuk epsilon, kedua ruas sama dengan $(p,q)$. Bila identitas benar untuk $w$, transisi berikut pada $a$ menerapkan $\delta_1,\delta_2$ komponen demi komponen, memberi identitas untuk $wa$.

Dengan produk sama, kita dapat memilih kriteria penerimaan berbeda.

| Operasi | Kondisi penerimaan pasangan (p,q) |
|---|---|
| Union | p penerima pada mesin pertama ATAU q penerima pada mesin kedua |
| Irisan | p penerima DAN q penerima |
| Selisih A dikurangi B | p penerima DAN q bukan penerima |
| Beda simetris | Tepat satu dari p dan q penerima |

Karena invariant, kondisi pasangan tersebut persis menyatakan operasi keanggotaan bahasa.

Maka bahasa reguler tertutup terhadap operasi ini: jika kedua bahasa reguler, hasil operasi mempunyai DFA berhingga.

Istilah *closure* (ketertutupan) berarti operasi tidak membawa kita keluar dari kelas, bukan berarti bahasa individual selalu tetap sama setelah operasi.

### Komplemen

Untuk DFA total $M=(Q,\Sigma,\delta,q_0,F)$, ganti himpunan penerima menjadi $Q\setminus F$. Semua kata tetap mengikuti jalur yang sama, tetapi keputusan akhir dibalik.

Bahasa mesin baru adalah $\Sigma^*\setminus L(M)$.

Syarat total penting. Jika diagram mengizinkan simbol tanpa transisi dan dianggap langsung menolak, membalik label penerima saja mungkin tetap menolak kata yang jalurnya hilang. Lengkapi lebih dahulu mesin dengan keadaan mati dan transisi yang belum ada.

Komplemen juga relatif terhadap $\Sigma$. Bahasa seluruh kata atas $\{a,b\}$ berbeda dari seluruh kata atas $\{a,b,c\}$. Jika dua mesin memakai alfabet berbeda, untuk produk/komplemen tentukan dulu alfabet bersama dan bagaimana merespons simbol tambahan; umumnya tambahkan keadaan mati untuk simbol di luar alfabet asli.

### Contoh produk lengkap

Bahasa $A$: jumlah angka satu genap. Bahasa $B$: panjang kata ganjil.

Mesin pertama $E,O$ seperti sebelumnya. Mesin kedua $P$ (panjang genap) dan $G$ (panjang ganjil), dengan setiap simbol menukar keadaan. Keadaan awal produk $(E,P)$.

Kita ingin $A\cap B$, sehingga penerima hanya $(E,G)$.

| Pasangan | Input 0 | Input 1 | Penerima? |
|---|---|---|---|
| (E,P) (awal) | (E,G) | (O,G) | Tidak |
| (E,G) | (E,P) | (O,P) | Ya |
| (O,P) | (O,G) | (E,G) | Tidak |
| (O,G) | (O,P) | (E,P) | Tidak |

Kata $010$ mempunyai panjang tiga dan satu angka satu, jadi tidak diterima. Kata $011$ mempunyai panjang tiga dan dua angka satu, jadi diterima.

Contoh jalur $011$:

```math
(E,P)\xrightarrow{0}(E,G)\xrightarrow{1}(O,P)
\xrightarrow{1}(E,G).
```

Untuk union $A\cup B$, tabel transisi sama, tetapi penerima menjadi $(E,P),(E,G),(O,G)$. Ini menunjukkan bahwa logika penerimaan berbeda dapat memakai sistem transisi sama.

### Komplemen menjadi alat pembuktian

Identitas De Morgan memberi

```math
A\cap B=\overline{\,\overline A\cup\overline B\,}.
```

Jadi ketertutupan union dan komplemen juga cukup membuktikan ketertutupan irisan. Produk langsung menunjukkan konstruksi keadaan dan memberi cara membangun mesin eksplisit.

Beda simetris adalah bahasa kata yang diterima tepat oleh satu mesin:

```math
A\triangle B=(A\setminus B)\cup(B\setminus A).
```

Dua mesin mengenali bahasa sama tepat ketika bahasa beda simetris kosong. Untuk memeriksanya secara berhingga, bangun produk dengan penerimaan XOR, lalu cari apakah ada keadaan penerima yang terjangkau. Jika ada jalur, label jalur memberi kata saksi yang membedakan kedua mesin.

Ini merupakan contoh keputusan yang menggunakan graf keadaan, bukan mencoba tak hingga banyak kata satu per satu.

### Mengapa konkatenasi lebih sulit?

Untuk union atau irisan, kedua mesin membaca kata lengkap pada saat sama. Untuk konkatenasi, kita harus membagi kata menjadi $uv$ sehingga mesin pertama menerima $u$ dan mesin kedua menerima $v$.

Masalahnya: titik pembagian belum diketahui saat mulai membaca. Bila pertama kali mesin pertama berada pada keadaan penerima, belum tentu titik itu adalah pembagian yang berhasil. Memilihnya secara rakus dapat gagal.

Contoh $A=\{a,ab\}$, $B=\{c\}$, kata $abc$. Pembagian $a\mid bc$ gagal karena $bc\notin B$. Pembagian $ab\mid c$ berhasil. Mesin yang langsung berpindah ketika menerima prefiks pertama kehilangan kemungkinan kedua.

Kita membutuhkan cara matematis mempertimbangkan banyak kemungkinan jalur. NFA memberi model itu.

## PCO04.05 — NFA dan transisi epsilon

### Nondeterminisme bukan acak

NFA adalah *nondeterministic finite automaton*, automaton berhingga nondeterministik.

Dalam DFA, satu keadaan dan satu simbol menentukan tepat satu keadaan berikut. Dalam NFA, mungkin terdapat nol, satu, atau banyak pilihan.

Nondeterminisme di sini bukan probabilitas. Kita tidak memilih satu cabang secara acak. Sebuah kata diterima apabila **terdapat** sedikitnya satu lintasan yang menerima. Jika seluruh lintasan gagal, kata ditolak.

Kita akan menggunakan NFA dengan transisi epsilon. Epsilon memungkinkan perpindahan tanpa membaca simbol masukan.

### Definisi

```math
N=(Q,\Sigma,\delta,q_0,F),
\qquad
\delta:Q\times(\Sigma\cup\{\varepsilon\})\to\mathcal P(Q).
```

$\mathcal P(Q)$ adalah himpunan kuasa (power set), yaitu himpunan semua subset $Q$. Jadi setiap transisi menghasilkan subset keadaan, termasuk subset kosong.

Tidak ada karakter epsilon dalam masukan; epsilon hanya penanda perpindahan tanpa konsumsi. Himpunan $Q$ tetap berhingga.

Sebuah lintasan menerima kata $w$ apabila dimulai pada $q_0$, berakhir pada keadaan anggota $F$, dan gabungan semua label selain epsilon pada lintasan persis sama dengan $w$.

Lintasan harus berhingga, walaupun diagram memiliki loop epsilon. Lintasan yang berhenti sebelum seluruh input dibaca tidak menerima.

Jika ada lintasan epsilon dari keadaan awal ke penerima, kata kosong diterima.

### Contoh tanpa epsilon: simbol ketiga dari akhir

Bahasa terdiri dari semua kata biner yang simbol ketiga dari akhirnya adalah satu. Mesin dapat menebak kapan simbol yang diinginkan muncul, lalu memastikan tepat dua simbol berikutnya masih tersisa.

Ambil $Q=\{s,p,q,f\}$, awal $s$, penerima $f$.

| Keadaan | Input 0 | Input 1 |
|---|---|---|
| s (awal) | {s} | {s,p} |
| p | {q} | {q} |
| q | {f} | {f} |
| f (penerima) | ∅ | ∅ |

Mesin selalu mempunyai pilihan tetap di $s$. Ketika membaca satu, mesin juga dapat memilih $p$; cabang itu kemudian membutuhkan dua simbol untuk tiba di $f$. Jika masih ada simbol setelah mencapai $f$, cabangnya gagal karena tidak ada transisi.

Contoh kata $0101$: simbol ketiga dari akhir adalah satu (posisi kedua). Cabang dari $s$ memilih $p$ ketika membaca angka satu posisi kedua, lalu membaca $0$ ke $q$, membaca $1$ ke $f$. Ada lintasan menerima.

Pada kata $0011$, simbol ketiga dari akhir adalah nol. Setiap cabang yang memilih $p$ pada angka satu hanya mempunyai satu atau nol simbol tersisa. Tidak ada lintasan mencapai $f$ tepat di akhir, sehingga ditolak.

### Epsilon closure

Himpunan penutupan epsilon dari subset $S\subseteq Q$, ditulis $E(S)$, berisi semua keadaan yang dapat dicapai dari suatu keadaan dalam $S$ melalui nol atau lebih transisi epsilon.

Nol transisi diperbolehkan, sehingga $S\subseteq E(S)$. Jika $S=\varnothing$, hasilnya kosong.

Cara menghitung:

1. Mulai dengan semua keadaan dalam $S$ ditandai.
2. Jika suatu keadaan bertanda mempunyai panah epsilon ke keadaan tak bertanda, tandai tujuan.
3. Ulangi sampai tidak ada penambahan.

Karena hanya ada $|Q|$ keadaan, penandaan akhirnya berhenti, bahkan jika terdapat siklus epsilon.

Untuk membaca kata secara sistematis, definisikan himpunan kemungkinan awal $S_0=E(\{q_0\})$. Jika simbol berikut $a$, tetapkan

```math
S_{k+1}=E\left(\bigcup_{q\in S_k}\delta(q,a)\right).
```

Setelah seluruh masukan $w=a_1\cdots a_n$, kata diterima bila $S_n\cap F\ne\varnothing$.

**Bukti invariant.** $S_k$ persis kumpulan keadaan yang dapat dicapai dari awal melalui lintasan dengan gabungan label non-epsilon sama dengan prefiks panjang $k$.

Basis $k=0$: lintasan tidak mengonsumsi simbol apa pun, berarti semua panahnya epsilon; hasilnya $E(\{q_0\})$.

Langkah: sebuah lintasan untuk prefiks panjang $k+1$ memiliki transisi yang mengonsumsi simbol terakhir $a_{k+1}$. Sebelum transisi itu, lintasan telah mengonsumsi prefiks panjang $k$, sehingga keadaan sumber berada di $S_k$; sesudahnya hanya ada epsilon. Maka tujuan final ada pada ruas kanan formula.

Sebaliknya, setiap keadaan di ruas kanan dicapai dengan memilih jalur untuk suatu sumber dalam $S_k$, menambahkan satu transisi $a_{k+1}$, lalu beberapa epsilon. Jadi setiap keadaan dalam rumus benar-benar dapat dicapai. Kedua arah membuktikan invariant.

### Contoh epsilon dan siklus

Ambil NFA dengan alfabet $\{a,b\}$, keadaan $s,p,q,f$, awal $s$, penerima $f$.

| Keadaan | Epsilon | Input a | Input b |
|---|---|---|---|
| s | {p,q} | ∅ | ∅ |
| p | {s} | {p} | {f} |
| q | ∅ | {f} | {q} |
| f (penerima) | ∅ | ∅ | ∅ |

Perhatikan siklus epsilon $s\to p\to s$. Himpunan awal $E(\{s\})=\{s,p,q\}$; penutupan tidak berarti menjelajahi siklus tanpa henti.

Baca kata $ab$:

- Awal $\{s,p,q\}$.
- Setelah $a$: tujuan simbol $\{p,f\}$, penutupan $\{s,p,q,f\}$ karena $p$ menuju $s$, kemudian $s$ menuju $q$.
- Setelah $b$: tujuan simbol dari himpunan sebelumnya $\{f,q\}$, penutupan tetap $\{f,q\}$.
- Himpunan akhir memuat $f$, maka diterima.

Pada kata kosong, himpunan awal tidak memuat $f$, jadi ditolak.

Salah satu kesalahan umum adalah memeriksa penerima segera saat pertama kali mencapainya. Pada contoh di atas, cabang menuju $f$ setelah membaca $a$ belum selesai membaca kata $ab$; cabang tersebut sendiri gagal pada simbol berikut. Namun cabang lain tetap tersedia.

### Jembatan ke konversi mesin

Setiap DFA otomatis dapat dianggap NFA dengan $\delta_N(q,a)=\{\delta_D(q,a)\}$ dan tanpa transisi epsilon. Arah ini mudah karena hanya ada satu lintasan konsumsi simbol.

Sebaliknya, cara memperbarui himpunan $S_k$ di atas menggunakan fungsi deterministik atas subset berhingga dari $Q$. Karena jumlah subset $2^{|Q|}$, ini mengisyaratkan konversi NFA menjadi DFA berhingga. Pembuktian konstruksi lengkap dan batas jumlah keadaan kita lanjutkan pada unit berikut.

NFA bukan berarti bahasa yang lebih kuat daripada DFA untuk model berhingga ini. Kelebihannya adalah sering memudahkan rancangan dan membuat representasi tertentu lebih ringkas. Kata "nondeterministik" menerangkan cara mendefinisikan lintasan, bukan klaim bahwa mesin nyata harus menebak dengan entropi atau probabilitas.

**Peta sumber.** Lecture 1 hlm. 6–9 mendasari DFA, kata, bahasa, keadaan dan penerimaan; hlm. 10 operasi bahasa/regex; hlm. 11–12 union produk dan motivasi konkatenasi. Lecture 2 hlm. 3–5 memperkenalkan nondeterminisme dan epsilon, hlm. 6 membangun dasar subset, hlm. 7–10 menghubungkan NFA dengan closure serta konversi regex. Bukti dan implementasi penuh konversi diletakkan di bagian lanjutan; belum ditandai selesai di sini.

## Latihan bertahap

### A — Alfabet dan bahasa (1–10)

1. Untuk $\Sigma=\{a,b,c\}$, berapa banyak kata dengan panjang empat?
2. Tuliskan seluruh $\{0,1\}^2$ dan jelaskan perbedaan $\Sigma^0$ dengan bahasa kosong.
3. Untuk $u=aba$ dan $v=bb$, tentukan $uv,vu,|uv|$.
4. Tulis tiga prefiks berbeda, dua sufiks berbeda dan satu subsekuens yang bukan substring dari $abcab$.
5. Tentukan apakah epsilon berada dalam $\{a^nb^n:n\ge1\}$.
6. Jika $A=\{a,ab\}$ dan $B=\{b,ba\}$, tulis semua anggota $AB$.
7. Jika $A=\{a,bb\}$, tulis $A^0,A^1,A^2$.
8. Hitung $\varnothing^*$ dan $\{\varepsilon\}^+$.
9. Dengan alfabet $\Sigma=\{a,b\}$, beri contoh kata yang berada di komplemen $\{a\}^*$ tetapi bukan di $\{b\}^*$.
10. Jelaskan mengapa setiap kata berhingga atas alfabet berhingga dan tak kosong dapat didaftar dalam urutan tanpa melewatkan kata apa pun.

### B — DFA (11–20)

11. Buat DFA atas $\{0,1\}$ bagi kata dengan jumlah nol ganjil.
12. Gunakan mesin soal 11 untuk menentukan penerimaan $10100$.
13. Buat DFA atas $\{a,b\}$ bagi kata yang panjangnya kelipatan tiga.
14. Buat DFA atas $\{0,1\}$ bagi kata yang berakhir dengan satu.
15. Buat DFA atas $\{0,1\}$ bagi kata yang mengandung substring $00$.
16. Pada DFA soal 15, jelaskan mengapa keadaan penerima menjadi sink.
17. Buat DFA yang menerima kata dalam $a^*b^*$.
18. Buat DFA atas $\{0,1\}$ yang menerima tepat kata dengan dua angka satu.
19. Buat DFA bagi kata biner bernilai habis dibagi dua, termasuk epsilon sebagai nilai nol.
20. Buktikan untuk setiap DFA dan kata $u,v$ bahwa $\delta^*(q,uv)=\delta^*(\delta^*(q,u),v)$.

### C — Ekspresi reguler (21–30)

21. Beri regex semua kata biner yang dimulai dengan nol.
22. Beri regex semua kata biner yang mempunyai tepat satu angka nol.
23. Beri regex bagi kata atas $\{a,b\}$ yang terdiri dari blok $aa$ atau $b$.
24. Jelaskan perbedaan bahasa $(ab)^*$ dan $a^*b^*$ dengan satu saksi di masing-masing selisih.
25. Beri regex semua kata atas $\{a,b\}$ yang tidak memuat $b$.
26. Beri regex semua kata biner yang panjangnya genap.
27. Apakah $aba$ berada dalam $\mathcal L((a\mid ab)^*)$? Apakah $abb$?
28. Buat regex semua kata biner dengan panjang tepat tiga dan simbol pertama satu.
29. Buktikan $A\varnothing=\varnothing$ dan $A\{\varepsilon\}=A$ dari definisi.
30. Beri contoh yang menyangkal $A^*B^*=(AB)^*$ untuk semua bahasa.

### D — Produk dan komplemen (31–40)

31. Buat mesin produk yang menerima kata biner bila jumlah angka nol genap dan jumlah angka satu genap.
32. Pada soal 31, apakah epsilon diterima? Apakah $0101$ diterima?
33. Gunakan mesin soal 31 untuk menerima kata bila tepat satu dari kedua jumlah genap. Ubah hanya himpunan penerima.
34. Ubah DFA soal 14 menjadi DFA untuk kata yang tidak berakhir satu (ingat epsilon).
35. Mengapa membalik keadaan penerima pada DFA parsial tanpa melengkapi transisinya dapat gagal memberi komplemen? Beri contoh.
36. Jika dua DFA mempunyai tiga dan lima keadaan, berapa keadaan produk sebelum membuang keadaan tak terjangkau?
37. Nyatakan himpunan penerima produk untuk $L(M_1)\setminus L(M_2)$.
38. Buktikan dengan logika keanggotaan bahwa $A\triangle B$ kosong tepat ketika $A=B$.
39. Jika $A$ dan $B$ reguler, buktikan $A\cap B$ reguler hanya memakai ketertutupan union dan komplemen.
40. Beri contoh mengapa memilih prefiks diterima terpendek belum tentu berhasil mengenali konkatenasi bahasa.

### E — NFA dan epsilon (41–50)

41. Buat NFA atas $\{a,b\}$ untuk kata yang simbol kedua dari akhirnya adalah $a$.
42. Pada mesin soal 41, tentukan penerimaan $bab$ dan $bba$.
43. Jika $s$ awal bukan penerima dan terdapat panah epsilon menuju $f$ penerima, apakah epsilon diterima?
44. Diberikan panah epsilon $p\to q$, $q\to r$, $r\to p$ dan tidak ada panah lain, hitung $E(\{q\})$.
45. Pada soal 44 tambah keadaan $s$ terisolasi. Hitung $E(\{s,r\})$ dan $E(\varnothing)$.
46. Pada contoh NFA simbol ketiga dari akhir, catat himpunan keadaan setelah setiap simbol kata $101$.
47. Pada contoh NFA dengan siklus epsilon di pelajaran, tentukan himpunan akhir untuk kata $b$.
48. Pada contoh yang sama, tentukan himpunan akhir untuk kata $aa$.
49. Buat NFA dengan epsilon yang mengenali $\{a,b\}$. Pakai dua cabang berbeda dari awal, masing-masing membaca satu simbol ke penerima.
50. Jelaskan secara bukti singkat mengapa menganggap DFA sebagai NFA singleton tidak mengubah bahasanya.

## Pembahasan latihan

### A

1. Empat posisi, masing-masing tiga pilihan; jumlah $3^4=81$.
2. $\{00,01,10,11\}$. $\Sigma^0=\{\varepsilon\}$ mempunyai tepat satu anggota, sedangkan $\varnothing$ tidak mempunyai anggota.
3. $uv=ababb$, $vu=bbaba$, panjang lima.
4. Contoh prefiks $\varepsilon,a,abc$; sufiks $b,cab$; subsekuens $aa$ muncul pada posisi 1 dan 4 tetapi bukan substring bersebelahan.
5. Tidak. Untuk $n\ge1$ panjangnya $2n\ge2$.
6. Hasil pasangan $ab,aba,abb,abba$; jadi $AB=\{ab,aba,abb,abba\}$.
7. $A^0=\{\varepsilon\}$, $A^1=\{a,bb\}$, $A^2=\{aa,abb,bba,bbbb\}$.
8. $\varnothing^*=\{\varepsilon\}$ karena hanya pangkat nol berisi anggota. $\{\varepsilon\}^+=\{\varepsilon\}$ karena satu atau lebih salinan kata kosong tetap kata kosong.
9. Kata $ab$ bukan hanya huruf $a$, tetapi juga bukan hanya huruf $b$.
10. Pilih urutan tetap pada alfabet. Daftar menurut panjang 0,1,2 dan seterusnya; pada tiap panjang, daftar leksikografis. Setiap panjang memiliki anggota berhingga dan setiap kata memiliki panjang berhingga, sehingga muncul setelah sejumlah langkah berhingga.

### B

11. Keadaan $E,O$ untuk paritas nol, awal $E$, penerima $O$. Input nol menukar keadaan, input satu mempertahankannya. Invariant paritas nol dipertahankan oleh kedua transisi.
12. Kata $10100$ mempunyai tiga nol. Jalur $E\to E\to O\to O\to E\to O$, diterima.
13. Keadaan $0,1,2$ adalah sisa panjang modulo tiga, awal dan penerima nol. Untuk kedua simbol, transisi $r\mapsto(r+1)\bmod3$.
14. Keadaan $N,Y$, awal $N$, penerima $Y$. Dari keadaan mana pun, simbol nol menuju $N$, simbol satu menuju $Y$. Invariant $Y$ berarti prefiks berakhir satu.
15. Keadaan $S$ (belum ada $00$, akhir bukan nol termasuk kosong), $Z$ (belum ada $00$, akhir nol), $F$ (sudah ada $00$). Awal $S$, penerima $F$. Dari $S$: nol ke $Z$, satu ke $S$. Dari $Z$: nol ke $F$, satu ke $S$. Dari $F$: kedua simbol tetap $F$.
16. Jika sebuah prefiks telah mengandung $00$, menambahkan simbol apa pun tidak dapat menghapus substring yang sudah ada. Invariant itu tetap benar.
17. Keadaan $A$ (hanya $a$ sejauh ini), $B$ (sudah membaca $b$ tanpa pelanggaran), $D$ (sudah ada $a$ setelah $b$). Awal $A$, penerima $A,B$. Transisi: $A\xrightarrow a A$, $A\xrightarrow b B$, $B\xrightarrow a D$, $B\xrightarrow b B$, $D$ loop pada keduanya.
18. Keadaan $0,1,2,3+$ menghitung angka satu hingga jenuh pada tiga. Awal nol, penerima dua. Input nol mempertahankan, input satu menaikkan $0\to1\to2\to3+$, dan tetap di $3+$. Setelah setiap prefiks, keadaan mengodekan jumlah satu dibatasi atas tiga.
19. Keadaan $E,O$ menyimpan sisa nilai modulo dua. Awal/penerima $E$. Karena $2v+a$ modulo dua adalah $a$, setiap keadaan pada nol menuju $E$ dan pada satu menuju $O$.
20. Induksi pada panjang $v$. Untuk $v=\varepsilon$, kedua ruas $\delta^*(q,u)$. Andaikan identitas berlaku bagi $v$, lalu tambahkan simbol $a$. Definisi rekursif memberi $\delta^*(q,uva)=\delta(\delta^*(q,uv),a)=\delta(\delta^*(\delta^*(q,u),v),a)=\delta^*(\delta^*(q,u),va)$. Selesai.

### C

21. $0(0\mid1)^*$; simbol awal dipaksa nol, prefiks berikutnya bebas.
22. $1^*01^*$; satu-satunya nol berada di tengah, dua blok satu boleh kosong.
23. $(aa\mid b)^*$.
24. $abab$ berada di $(ab)^*$ tetapi tidak di $a^*b^*$ karena ada $a$ setelah $b$. Kata $aab$ berada di $a^*b^*$ tetapi bukan pengulangan blok $ab$.
25. $a^*$, termasuk epsilon.
26. $((0\mid1)(0\mid1))^*$, setiap pengulangan panjang dua.
27. $aba$ dapat dipartisi $ab,a$, jadi termasuk. $abb$ tidak bisa dipartisi menjadi blok $a$ atau $ab$; setelah memakai $ab$, tersisa $b$, jadi tidak termasuk.
28. $1(0\mid1)(0\mid1)$.
29. Konkatenasi menuntut pemilihan satu faktor dari tiap bahasa. Tidak ada anggota dari $\varnothing$, sehingga $A\varnothing=\varnothing$. Untuk $\{\varepsilon\}$, satu-satunya faktor kedua epsilon, dan $u\varepsilon=u$; jadi hasil $A$.
30. Ambil $A=\{a\}$, $B=\{b\}$. Kata $aa$ ada di $A^*B^*$ tetapi tidak di $(AB)^*=(ab)^*$. Kata $abab$ berada di $(AB)^*$ tetapi tidak di $A^*B^*$.

### D

31. Keadaan $(e_0,e_1)$ dengan setiap koordinat $E$ atau $O$ untuk paritas nol dan satu. Awal/penerima $(E,E)$. Input nol menukar koordinat pertama dan input satu menukar kedua. Tabel:
   
   | Keadaan | 0 | 1 |
   |---|---|---|
   | EE | OE | EO |
   | EO | OO | EE |
   | OE | EE | OO |
   | OO | EO | OE |

   Invariant pasangan paritas membuktikan bahasa tepat.
32. Epsilon memiliki nol angka nol dan nol angka satu, keduanya genap. Kata $0101$ memiliki masing-masing dua; keduanya diterima.
33. Himpunan penerima $\{(E,O),(O,E)\}$.
34. DFA total: pertahankan transisi, ganti penerima menjadi $N$. Epsilon berakhir pada keadaan awal $N$ dan diterima.
35. Misalnya mesin satu keadaan awal/penerima dengan transisi $a$ loop tetapi tidak punya transisi $b$. Dengan aturan jalur hilang berarti menolak, bahasa $a^*$. Setelah penerima dibalik menjadi kosong, $b$ tetap ditolak, padahal $b$ harus berada di komplemen atas $\{a,b\}$. Tambahkan sink penolak untuk transisi $b$ sebelum membalik.
36. $3\cdot5=15$ keadaan hasil produk.
37. $F_1\times(Q_2\setminus F_2)$.
38. Jika $A=B$, tak ada kata yang hanya berada pada salah satu, sehingga beda simetris kosong. Jika beda simetris kosong, setiap $w\in A$ mesti di $B$ dan sebaliknya; maka $A=B$.
39. Komplemen $A,B$ reguler, union kedua komplemen reguler, dan komplemen dari union itu reguler. Identitas De Morgan memberi irisan $A\cap B$.
40. Ambil $A=\{a,aba\}$, $B=\{b\}$, masukan $abab$. Prefiks diterima terpendek $a$ meninggalkan $bab\notin B$, tetapi $aba$ meninggalkan $b\in B$. Jadi kata berada di $AB$.

### E

41. Keadaan $s,p,f$, awal $s$, penerima $f$. Dari $s$, input $b$ menuju $\{s\}$, input $a$ menuju $\{s,p\}$. Dari $p$, kedua simbol menuju $\{f\}$. Dari $f$, tidak ada tujuan. Cabang yang memilih $p$ menebak posisi $a$ sebagai kedua dari akhir; tepat satu simbol kemudian mencapai penerima.
42. $bab$ simbol kedua dari akhir $a$, diterima. $bba$ simbol kedua dari akhir $b$, ditolak.
43. Ya. Lintasan dari $s$ ke $f$ mengonsumsi nol simbol.
44. Setiap keadaan pada siklus dapat mencapai semua keadaan lain, serta dirinya sendiri. $E(\{q\})=\{p,q,r\}$.
45. $E(\{s,r\})=\{s,p,q,r\}$. Dari himpunan kosong tidak ada keadaan asal, sehingga $E(\varnothing)=\varnothing$.
46. Awal $\{s\}$. Setelah $1$: $\{s,p\}$. Setelah $0$: $\{s,q\}$. Setelah $1$: $\{s,p,f\}$. Diterima.
47. Awal $\{s,p,q\}$. Tujuan $b$: dari $p$ ke $f$, dari $q$ ke $q$, dari $s$ kosong. Tidak ada epsilon dari $f,q$. Akhir $\{f,q\}$, diterima.
48. Setelah $a$ pertama, himpunan $\{s,p,q,f\}$ seperti contoh. Setelah $a$ kedua, tujuan simbol $\{p,f\}$ lalu penutupan $\{s,p,q,f\}$. Diterima.
49. Keadaan $s,p,q,f$, awal $s$, penerima $f$. Panah epsilon dari $s$ ke $p$ dan $q$; panah $a$ dari $p$ ke $f$, panah $b$ dari $q$ ke $f$; semua transisi lain kosong. Tepat satu simbol dibaca untuk mencapai $f$, sehingga kata panjang nol atau lebih dari satu ditolak.
50. Untuk setiap pasangan $(q,a)$, transisi NFA hanya memiliki satu tujuan, sama dengan transisi DFA. Tanpa epsilon, melalui induksi pada panjang kata satu-satunya keadaan yang mungkin dicapai adalah $\delta^*(q_0,w)$. Kondisi penerimaan sama.

## Evaluasi penguasaan

Masing-masing soal bernilai 4 poin, total 40. Sasaran 32 poin. Tuliskan invariant untuk soal konstruksi mesin, bukan hanya tabel.

1. Jelaskan hubungan dan perbedaan alfabet, kata, bahasa, epsilon, bahasa kosong dan Kleene star. Beri contoh yang membedakan $\varnothing^*$ dengan $\varnothing$.
2. Buktikan konkatenasi bahasa asosiatif dan distribusi terhadap union dari definisi anggota.
3. Buat DFA total atas $\{a,b\}$ untuk kata dengan tepat dua simbol $b$ dan berakhir dengan $a$. Buktikan invariant.
4. Buat DFA untuk kata biner yang nilai binernya habis dibagi lima, dengan epsilon didefinisikan sebagai nilai nol. Beri tabel dan invariant.
5. Buat regex untuk semua kata biner yang berakhir nol dan memiliki tepat dua angka satu. Buktikan kedua arah.
6. Andaikan $M_1,M_2$ DFA total dengan alfabet sama. Buktikan bahwa mesin produk dengan penerimaan XOR mengenali beda simetris; jelaskan bagaimana memberikan kata saksi jika bahasa berbeda.
7. Buktikan komplemen DFA total hanya membutuhkan perubahan himpunan penerima; sebutkan dua asumsi yang diperlukan.
8. Buat NFA untuk bahasa yang kata binernya memiliki angka satu pada posisi ketiga dari awal atau kedua dari akhir. Gunakan dua cabang epsilon dan jelaskan penerimaan.
9. Pada NFA soal 8, hitung secara eksplisit himpunan keadaan yang mungkin setelah kata $1001$ dengan epsilon closure.
10. Buktikan invariant perhitungan subset $S_k$ untuk NFA epsilon dari definisi lintasan, termasuk mengapa siklus epsilon tidak mengharuskan penutupan tak hingga.

### Kunci evaluasi

1. Alfabet $\Sigma$ himpunan berhingga simbol; kata urutan berhingga simbol; bahasa subset $\Sigma^*$. Epsilon merupakan satu kata dengan panjang nol. Bahasa kosong tidak memuat kata apa pun. Kleene star bahasa $A$ berisi konkatenasi nol atau lebih anggota $A$. Maka $\varnothing^*=\{\varepsilon\}$ sedangkan $\varnothing$ tidak memiliki anggota. $\Sigma^*$ adalah star dari bahasa yang berisi setiap simbol alfabet sebagai kata panjang satu.
2. Jika $w\in(AB)C$, ada $u\in A,v\in B,t\in C$ dengan $w=(uv)t=u(vt)$, sehingga $w\in A(BC)$. Argumen sebaliknya menggunakan asosiativitas konkatenasi kata. Jika $w\in A(B\cup C)$, faktor pertama di $A$ dan faktor kedua di $B$ atau $C$, sehingga $w\in AB\cup AC$. Sebaliknya, anggota $AB$ atau $AC$ dapat memakai faktor kedua di $B\cup C$. Kedua identitas dibuktikan melalui inklusi dua arah.
3. Keadaan produk $(k,\ell)$ dengan $k\in\{0,1,2,3+\}$ jumlah $b$ hingga jenuh tiga, $\ell\in\{N,Y\}$ indikator apakah prefiks berakhir $a$. Awal $(0,N)$, penerima $(2,Y)$. Transisi untuk $a$ mempertahankan $k$, menetapkan $\ell=Y$; transisi $b$ menaikkan $k$ hingga jenuh tiga, menetapkan $\ell=N$. Induksi: komponen pertama tepat menghitung jumlah $b$ terpotong, komponen kedua tepat menunjukkan akhir $a$; maka keduanya benar hanya untuk kata yang diminta. Seluruh pasangan mempunyai transisi untuk kedua simbol.
4. Keadaan $0,1,2,3,4$ untuk sisa modulo lima. Awal/penerima nol, transisi $(2r+a)\bmod5$.
   
   | r | 0 | 1 |
   |---|---|---|
   | 0 | 0 | 1 |
   | 1 | 2 | 3 |
   | 2 | 4 | 0 |
   | 3 | 1 | 2 |
   | 4 | 3 | 4 |
   
   Invariant: setelah setiap prefiks, $r$ adalah sisa nilai binernya. Basis epsilon nilai nol. Menambahkan bit $a$ mengganti nilai menjadi $2v+a$, persis transisi. Maka penerimaan tepat untuk kelipatan lima.
5. $R=0^*10^*100^*$. Pembacaan: blok nol sebelum satu pertama, blok nol di antara kedua satu, lalu kedua satu diikuti setidaknya satu nol (simbol nol literal sebelum $0^*$). Setiap kata dalam ekspresi memiliki tepat dua satu dan berakhir nol. Sebaliknya, setiap kata dengan tepat dua satu dan akhir nol dapat dipartisi menjadi tiga blok nol dengan blok terakhir nonkosong, jadi masuk ekspresi.
6. Invariant produk menyatakan keadaan akhir $(\delta_1^*(s_1,w),\delta_2^*(s_2,w))$. XOR menerima tepat ketika satu komponen penerima dan lainnya tidak. Ini setara $w\in(L_1\setminus L_2)\cup(L_2\setminus L_1)$. Cari jalur dari keadaan awal produk menuju penerima. Jika ditemukan, label jalur merupakan kata diterima beda simetris dan menjadi saksi. Bila tidak ada keadaan penerima terjangkau, bahasa beda simetris kosong.
7. Mesin komplemen memakai keadaan dan fungsi transisi sama, jadi setiap kata mencapai keadaan akhir sama. Penerimaan baru $q\in Q\setminus F$ tepat ketika penerimaan lama tidak berlaku. Asumsinya transisi total (semua kata memiliki keadaan akhir) dan komplemen relatif terhadap alfabet yang sama. Tanpa totalitas, jalur hilang dapat tetap menolak setelah pembalikan.
8. Awal $s$ memiliki epsilon ke $p_0$ dan $q_0$. Cabang pertama: $p_0\xrightarrow{0,1}p_1\xrightarrow{0,1}p_2\xrightarrow1p_3$, dengan loop $0,1$ pada $p_3$ dan penerima $p_3$. Cabang kedua: dari $q_0$ kedua simbol boleh tetap $q_0$; pada satu juga boleh menuju $q_1$. Dari $q_1$, kedua simbol menuju $q_2$ penerima, lalu semua transisi kosong. Penerima $\{p_3,q_2\}$. Cabang pertama menerima jika simbol ketiga dari awal satu. Cabang kedua menerima jika simbol kedua dari akhir satu. Epsilon dari $s$ memungkinkan memilih salah satu; tidak ada hubungan cabang lain.
9. Untuk mesin yang dibangun pada jawaban 8, $S_0=\{s,p_0,q_0\}$.
   
   - Setelah $1$: $\{p_1,q_0,q_1\}$.
   - Setelah $0$: $\{p_2,q_0,q_2\}$.
   - Setelah $0$: $\{q_0\}$ (cabang pertama gagal melihat satu sebagai simbol ketiga; cabang $q_2$ tidak punya transisi).
   - Setelah $1$: $\{q_0,q_1\}$.
   
   Himpunan akhir tidak beririsan dengan $\{p_3,q_2\}$, jadi ditolak.
10. Untuk $k=0$, semua lintasan tanpa konsumsi terdiri dari panah epsilon, sehingga keadaan mungkin persis $E(\{q_0\})$. Misalkan invariant berlaku untuk prefiks panjang $k$. Setiap lintasan dengan label non-epsilon prefiks panjang $k+1$ dapat dipisah pada transisi simbol terakhir: sebelum transisi itu, sumber di $S_k$; setelahnya, hanya epsilon yang tersisa. Maka keadaan akhirnya berada dalam $E(\bigcup_{q\in S_k}\delta(q,a_{k+1}))$. Sebaliknya, setiap keadaan yang diperoleh rumus tersebut mempunyai lintasan dengan menggabungkan lintasan prefiks, transisi satu simbol, dan lintasan epsilon. Jadi kedua himpunan sama. Penutupan epsilon dapat dihitung dengan menandai simpul terjangkau; setiap simpul ditandai paling banyak sekali, dan $Q$ berhingga. Siklus tidak menambah simpul baru setelah seluruh komponennya ditandai.

## Daftar periksa

- Saya membedakan kata kosong dari bahasa kosong.
- Saya dapat merancang keadaan sebagai ringkasan informasi dan membuktikan invariant dengan induksi.
- Saya tidak menganggap memasuki keadaan penerima sebelum input selesai sebagai penerimaan.
- Saya memahami semantik regex formal dan membedakannya dari fitur regex praktis yang lebih umum.
- Saya dapat membuat produk untuk operasi Boolean dan melengkapi DFA sebelum mengambil komplemen.
- Saya memahami penerimaan NFA sebagai keberadaan satu lintasan berhingga yang tepat, bukan peluang acak.
- Saya dapat menghitung epsilon closure dan memperbarui semua keadaan yang mungkin tanpa terjebak siklus.
