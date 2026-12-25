# Bab 5.1 A — Tata bahasa bebas konteks, pohon parse, dan bentuk normal

**Cakupan:** PCO05.01–04. Prasyarat: kata, bahasa, himpunan, ekspresi reguler, induksi, pohon berhingga.

**Sumber:** Michael Sipser, MIT OpenCourseWare 18.404J/6.840J *Theory of Computation*, Fall 2020, [Lecture 4: Pushdown Automata, CFG ↔ PDA](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/a22fce6f6824c53dbb79a0da786966a6_MIT18_404f20_lec4.pdf), hlm. 2–5; [Lecture 7: Decision Problems for Automata and Grammars](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/78c0346bd81b6abcb2b1dde899adfc88_MIT18_404f20_lec7.pdf), hlm. 7–8. Slide resmi menggunakan bentuk normal Chomsky untuk keputusan keanggotaan dan penandaan variabel produktif untuk keputusan kekosongan. Algoritma normalisasi lengkap dan CYK di sini merupakan perluasan mandiri dengan pembuktian, bukan salinan materi sumber atau klaim seluruh buku Sipser sudah diaudit.

## PCO05.01 — Tata bahasa bebas konteks dan bahasa yang dihasilkan

### Dari mesin pembaca menuju aturan pembangkit

Pada bab automata, kita mulai dengan masukan $w$, lalu membiarkan mesin membaca simbol-simbolnya dan memutuskan menerima atau menolak.

Kini kita melihat bahasa dari arah lain. Mulai dengan suatu simbol awal, lakukan penggantian menurut aturan, dan lihat kata apa saja yang dapat dihasilkan.

**Tata bahasa** atau grammar (dari Yunani *grammatikē*, seni mengenai huruf) adalah sistem aturan pembentukan. Kita tidak sedang memeriksa tata bahasa Indonesia atau Inggris secara langsung. Yang dibahas adalah model matematis untuk membentuk urutan simbol.

Pertimbangkan aturan sederhana:

```math
S\to aSb\mid \varepsilon.
```

Tanda $\mid$ memisahkan dua pilihan aturan: ganti $S$ dengan $aSb$, atau ganti $S$ dengan epsilon (kata kosong).

Mulai dengan $S$. Pilih aturan pertama dua kali, lalu aturan kedua:

```math
S\Rightarrow aSb\Rightarrow aaSbb\Rightarrow aabb.
```

Kata $aabb$ berhasil terbentuk. Jika aturan pertama dipakai $n$ kali lalu aturan kedua, hasilnya $a^nb^n$.

Ini penting: bahasa $\{a^nb^n:n\ge0\}$ tidak reguler seperti dibuktikan dengan pumping lemma pada bab sebelumnya. Namun grammar ini dapat membangkitkannya.

### Definisi CFG

CFG adalah *context-free grammar*, tata bahasa bebas konteks.

```math
G=(V,\Sigma,R,S).
```

- $V$ himpunan berhingga variabel atau nonterminal.
- $\Sigma$ alfabet terminal berhingga, tidak beririsan dengan $V$.
- $R$ himpunan berhingga aturan produksi.
- $S\in V$ simbol awal.

Setiap produksi berbentuk

```math
A\to\alpha,\qquad A\in V,\quad
\alpha\in(V\cup\Sigma)^*.
```

Ruas kiri harus tepat satu variabel. Ruas kanan boleh berupa urutan terminal dan variabel, termasuk epsilon.

Terminal adalah simbol yang tidak diganti lagi oleh aturan produksi. Nonterminal adalah simbol bantu yang dapat diganti dengan ruas kanan aturan. Istilah *terminal* berakar pada Latin *terminus* (batas, ujung). Ia menunjuk pada simbol hasil akhir, bukan simbol "penghenti program".

Tata bahasa ini bebas konteks karena suatu aturan $A\to\alpha$ boleh digunakan terhadap kemunculan $A$ di mana pun, tanpa memeriksa simbol tetangga. Misalnya dari $uAv$ dapat menjadi $u\alpha v$ untuk sembarang kata campuran $u,v$.

Tidak berarti bahasa hasilnya tidak memiliki hubungan antarbagian. Contoh $a^nb^n$ justru memiliki ketergantungan jumlah. Yang bebas konteks adalah syarat penerapan satu aturan, bukan seluruh struktur bahasa.

### Langkah derivasi dan bahasa hasil

Tanda $\Rightarrow_G$ berarti satu langkah penggantian berdasarkan aturan dalam $G$.

Tanda $\Rightarrow_G^*$ berarti nol atau lebih langkah penggantian. Jika konteks sudah jelas, subskrip $G$ boleh dihilangkan.

Bahasa grammar:

```math
L(G)=\{w\in\Sigma^*:S\Rightarrow_G^*w\}.
```

Sebuah kata terminal termasuk bahasa apabila ada derivasi berhingga dari simbol awal sampai kata itu.

Jika derivasi tidak selesai dan masih mengandung variabel, bentuk tersebut bukan kata hasil. Bentuk sementara disebut *sentential form* (bentuk kalimat antara).

Grammar bisa memiliki derivasi tak hingga tanpa kehilangan keberadaan derivasi berhingga. Bahasa ditentukan oleh keberhasilan derivasi berhingga, bukan semua kemungkinan harus berhenti.

Contoh $S\to S$ tidak membangkitkan kata terminal apa pun. Seluruh langkah mempertahankan $S$, jadi bahasanya kosong.

Grammar $S\to S\mid\varepsilon$ mempunyai bahasa $\{\varepsilon\}$ karena ada aturan yang menyelesaikan derivasi, walaupun dapat memilih putaran $S\to S$ sebanyak apa pun.

### Membuktikan bahasa tepat: dua inklusi

Ambil grammar $S\to aSb\mid\varepsilon$.

**Arah pertama:** setiap kata hasil berada di $\{a^nb^n:n\ge0\}$. Selama variabel $S$ masih ada, bentuknya $a^kSb^k$ berdasarkan induksi pada jumlah aturan pembungkus. Satu-satunya cara menghilangkan variabel adalah $S\to\varepsilon$, menghasilkan $a^kb^k$.

**Arah kedua:** setiap $a^nb^n$ memiliki derivasi. Terapkan aturan pembungkus $n$ kali, lalu epsilon.

Dengan dua inklusi, bahasa grammar tepat keluarga tersebut.

Jangan hanya memberikan beberapa contoh derivasi dan menyimpulkan seluruh bahasa. Kita harus menunjukkan grammar tidak menghasilkan kata tambahan yang tidak diinginkan, dan tidak kehilangan kata yang diinginkan.

### Contoh 1: pilihan dan konkatenasi

```math
S\to AB,\qquad
A\to aA\mid\varepsilon,\qquad
B\to bB\mid\varepsilon.
```

Variabel $A$ membangkitkan $a^*$ dan $B$ membangkitkan $b^*$. Karena aturan awal mengurutkan $A$ sebelum $B$, bahasa hasil $a^*b^*$.

Untuk menghasilkan $aabbb$:

```math
S\Rightarrow AB\Rightarrow aAB\Rightarrow aaAB
\Rightarrow aaB\Rightarrow aabB\Rightarrow aabbB
\Rightarrow aabbbB\Rightarrow aabbb.
```

Kita boleh menyelesaikan $B$ lebih dahulu, karena bebas konteks. Urutan penggantian variabel dapat berbeda, tetapi struktur hasil tetap sesuai aturan.

### Contoh 2: struktur bersarang

Untuk alfabet kurung $\{\mathtt{(},\mathtt{)}\}$, pertimbangkan grammar dengan notasi terminal $l$ untuk kurung buka dan $r$ untuk kurung tutup:

```math
S\to lSrS\mid\varepsilon.
```

Bahasa yang dihasilkan adalah kurung seimbang: jumlah $l$ dan $r$ sama, dan pada setiap prefiks, jumlah $l$ tidak kurang dari jumlah $r$.

Bukti melalui induksi struktur. Epsilon seimbang. Jika $u,v$ seimbang, $lurv$ juga seimbang: pembuka baru menaikkan saldo satu; seluruh $u$ tidak menurunkannya di bawah satu, lalu $r$ mengembalikan saldo nol, dan $v$ memulai lagi di nol.

Sebaliknya, jika kata seimbang nonkosong, simbol pertama pasti $l$. Cari titik pertama setelah itu ketika saldo kembali nol. Simbol di titik itu adalah $r$. Kata memiliki bentuk $lurv$ dengan $u,v$ seimbang dan keduanya lebih pendek. Induksi panjang memberikan derivasi bagi $u,v$, sehingga aturan $lSrS$ membangkitkan kata awal.

Ini contoh pemecahan rekursif: bagian lebih besar tersusun dari subbagian sejenis.

### Contoh 3: palindrom genap

Palindrom adalah kata yang sama ketika dibalik. Istilah tersebut dari Yunani *palin* (kembali) dan *dromos* (lintasan).

Untuk palindrom biner panjang genap,

```math
S\to 0S0\mid1S1\mid\varepsilon.
```

Setiap langkah membungkus simbol sama, sehingga hasil palindrom genap. Sebaliknya setiap palindrom genap nonkosong memiliki simbol pertama dan terakhir sama, dan bagian tengah palindrom genap lebih pendek. Induksi memberi derivasi.

Untuk memasukkan semua panjang ganjil, tambahkan $S\to0\mid1$. Dua kasus dasar baru memungkinkan pusat satu simbol.

### Bahasa bebas konteks

Bahasa yang dibangkitkan suatu CFG disebut CFL (*context-free language*, bahasa bebas konteks).

Setiap bahasa reguler dapat dibangkitkan CFG. Bukti konstruksi: dari DFA $M=(Q,\Sigma,\delta,q_0,F)$, buat satu variabel $A_q$ untuk tiap keadaan $q$, simbol awal $A_{q_0}$, dan untuk setiap transisi $\delta(q,a)=r$ tambahkan $A_q\to aA_r$. Untuk $q\in F$, tambahkan $A_q\to\varepsilon$.

Invariant derivasi: setelah membangkitkan prefiks $w$ dengan satu variabel tersisa, variabelnya $A_{\delta^*(q_0,w)}$. Aturan epsilon dapat menutup derivasi tepat pada keadaan penerima. Maka bahasa grammar sama dengan bahasa DFA.

Karena $\{a^nb^n:n\ge0\}$ adalah CFL tetapi bukan reguler, kelas CFL benar-benar lebih luas daripada kelas bahasa reguler. Akan tetapi tidak semua bahasa formal CFL; batas kelas ini dibuktikan pada unit pumping lemma CFL berikutnya.

## PCO05.02 — Derivasi, pohon parse dan pembuktian keanggotaan

### Derivasi sebagai urutan keputusan

Ambil grammar

```math
S\to AB,\qquad A\to aA\mid a,\qquad B\to b.
```

Kata $aab$ dapat diderivasi dengan langkah:

```math
S\Rightarrow AB\Rightarrow aAB\Rightarrow aaB\Rightarrow aab.
```

Pada setiap langkah, tepat satu kemunculan variabel diganti. Dalam bentuk awal $AB$ kita sebenarnya dapat mengganti $B$ lebih dahulu:

```math
S\Rightarrow AB\Rightarrow Ab\Rightarrow aAb\Rightarrow aab.
```

Kedua derivasi berbeda urutan langkah, tetapi aturan yang digunakan bagi masing-masing kemunculan variabel sama. Perbedaan urutan ini bukan otomatis ambiguitas grammar.

### Derivasi paling kiri dan paling kanan

Derivasi paling kiri (leftmost derivation) selalu memilih variabel yang belum diganti paling kiri pada bentuk antara. Derivasi paling kanan (rightmost derivation) selalu memilih variabel paling kanan.

Pada contoh sebelumnya, derivasi pertama paling kiri dan yang kedua paling kanan.

Jika sebuah kata memiliki pohon parse tertentu, kita dapat membangun derivasi paling kiri yang sesuai dengan pohon itu, dan derivasi paling kanan yang sesuai. Aturan penggantian pada tiap simpul telah diketahui dari pohon; yang berbeda hanya urutan mengekspansi simpul.

### Pohon parse

Pohon parse atau pohon penguraian adalah pohon berakar berurutan yang merepresentasikan produksi CFG secara hierarkis.

- Akar dilabeli simbol awal.
- Setiap simpul variabel $A$ yang diperluas memiliki anak berurutan sesuai ruas kanan produksi $A\to\alpha$.
- Terminal adalah daun.
- Jika $A\to\varepsilon$, gunakan anak epsilon sebagai penanda bahwa produksi menghasilkan kata kosong.
- Hasil (yield) adalah urutan terminal daun dari kiri ke kanan, mengabaikan penanda epsilon.

Kata *parse* berasal dari penggunaan historis tentang penguraian bagian-bagian kalimat (Latin *pars*, bagian). Pohon parse menekankan bagaimana bentuk tersusun, bukan hanya daftar simbol.

Untuk grammar contoh dan kata $aab$, struktur pohon:

```text
S
├── A
│   ├── a
│   └── A
│       └── a
└── B
    └── b
```

Baca daun terminal kiri ke kanan: $a,a,b$.

Pohon ini sama untuk dua derivasi di atas. Mengganti $B$ lebih dahulu atau $A$ lebih dahulu hanya mengubah urutan pengerjaan, bukan struktur induk–anak.

### Hubungan pohon dan derivasi

**Teorema.** Kata terminal $w$ memiliki derivasi berhingga dari $S$ tepat ketika terdapat pohon parse berhingga berakar $S$ dengan hasil $w$.

Arah derivasi ke pohon: mulai dengan satu simpul $S$. Setiap langkah mengganti satu variabel pada bentuk antara. Tambahkan anak ke daun variabel tersebut sesuai produksi yang dipakai. Urutan daun saat ini memberikan bentuk antara. Setelah derivasi selesai, semua daun merupakan terminal atau penanda epsilon, sehingga pohon menghasilkan $w$.

Arah pohon ke derivasi: mulai dengan akar saja. Perluas variabel paling kiri yang belum diekspansi menurut anak-anaknya pada pohon. Karena pohon berhingga, proses berakhir setelah sejumlah berhingga ekspansi. Hasil terminalnya adalah yield pohon, yaitu $w$.

Ini juga menunjukkan bahwa setiap pohon parse menginduksi tepat satu derivasi paling kiri: pada setiap langkah simpul variabel paling kiri yang belum diekspansi sudah ditetapkan, dan produksi telah ditetapkan oleh pohon.

Sebaliknya derivasi paling kiri membangun pohon unik jika aturan produksi mempunyai makna struktural biasa sebagai himpunan produksi (tidak ada duplikasi aturan identik yang dianggap aturan berbeda). Maka banyaknya pohon parse dapat dipelajari melalui banyaknya derivasi paling kiri.

### Bukti keanggotaan versus ketidakanggotaan

Jika seseorang menyatakan kata $w$ berada dalam $L(G)$, sebuah derivasi yang sah atau pohon parse lengkap merupakan saksi berhingga.

Contoh grammar $S\to aSb\mid ab$ membangkitkan $a^nb^n$ dengan $n\ge1$. Untuk $aaabbb$:

```math
S\Rightarrow aSb\Rightarrow aaSbb\Rightarrow aaabbb.
```

Setiap langkah dapat diperiksa langsung, sehingga keanggotaan terbukti.

Namun kegagalan menemukan derivasi secara manual belum membuktikan ketidakanggotaan. Grammar mungkin memiliki banyak pilihan atau siklus.

Contoh $S\to S\mid a$ menerima $a$. Prosedur yang terus memilih aturan $S\to S$ tanpa mencoba pilihan lain tidak pernah menemukan derivasi $S\Rightarrow a$. Ini adalah masalah strategi pencarian, bukan bukti $a$ ditolak.

Untuk ketidakanggotaan, kita dapat memakai invariant grammar, misalnya pada grammar sebelumnya seluruh kata hasil harus mempunyai jumlah $a,b$ sama. Kata $aabbb$ melanggar invariant, jadi tidak termasuk. Tetapi untuk grammar sembarang, kita memerlukan algoritma keputusan umum (akan dibangun melalui bentuk normal).

### Contoh analisis pohon bersarang

Grammar $S\to lSrS\mid\varepsilon$ dan kata $llrrlr$.

Pembagian pertama berdasarkan kurung pasangan pembuka pertama: $l(lr)r(lr)$. Subkata kiri $lr$ (di dalam) dan kanan $lr$ (sesudah) keduanya dihasilkan oleh $S\to lSrS$ dengan kedua variabel menjadi epsilon.

Derivasi paling kiri:

```math
S\Rightarrow lSrS\Rightarrow llSrSrS
\Rightarrow llrSrS\Rightarrow llrrS
\Rightarrow llrrlSrS\Rightarrow llrrlrS
\Rightarrow llrrlr.
```

Ketika membaca kata, proses mencari pasangan penutup yang sesuai dengan pembuka pertama memberi pemecahan unik untuk grammar ini; setiap subbagian dipecah dengan aturan yang sama.

Struktur pohon membantu kita menjawab bukan hanya apakah kata sah, tetapi juga bagaimana bagian dalam dan bagian sesudah suatu pasangan tersusun.

## PCO05.03 — Ambiguitas, prioritas operator dan batas tata bahasa

### Definisi ambiguitas

Suatu CFG disebut ambigu jika ada setidaknya satu kata terminal dalam bahasanya yang memiliki dua pohon parse berbeda.

Istilah ambigu dari Latin *ambiguus*, dapat memiliki lebih dari satu penafsiran. Dalam definisi matematis, "lebih dari satu" berarti struktur pohon berbeda, bukan sekadar urutan derivasi biasa berbeda.

Setara: ada kata yang mempunyai dua derivasi paling kiri berbeda. Kesetaraan mengikuti teorema korespondensi pohon dan derivasi paling kiri.

Jangan menuntut bahwa setiap kata ambigu. Satu kata saja cukup membuat grammar ambigu.

### Contoh operator tanpa prioritas

Ambil grammar ekspresi aritmetika dengan terminal $n$ (satu token bilangan), $+$, dan $\times$ (perkalian):

```math
E\to E+E\mid E\times E\mid n.
```

Untuk kata $n+n\times n$, terdapat dua pohon parse berbeda.

Pohon pertama membagi pada operator $+$:

```text
E
├── E → n
├── +
└── E
    ├── E → n
    ├── ×
    └── E → n
```

Struktur hitungnya $n+(n\times n)$.

Pohon kedua membagi pada operator $\times$:

```text
E
├── E
│   ├── E → n
│   ├── +
│   └── E → n
├── ×
└── E → n
```

Struktur hitungnya $(n+n)\times n$.

Jika ketiga token $n$ bernilai dua, penafsiran pertama memberi $2+(2\cdot2)=6$, sedangkan kedua $(2+2)\cdot2=8$. Ini membuktikan bahwa ambiguitas dapat mempunyai konsekuensi semantik.

Tetapi perbedaan nilai tidak diperlukan untuk ambiguitas. Misalnya $n+n+n$ dapat memiliki dua pohon parse dengan hasil numerik sama karena penjumlahan asosiatif. Grammar tetap ambigu.

### Mengodekan prioritas operator

Dalam aturan konvensional, perkalian berprioritas lebih tinggi dari penjumlahan. Tanda kurung memaksa pengelompokan.

Bangun grammar bertingkat, dengan terminal $l,r$ sebagai tanda kurung buka/tutup, serta $+$, $\times$ dan $n$.

```math
E\to E+T\mid T,
```

```math
T\to T\times F\mid F,
```

```math
F\to n\mid lEr.
```

$E$ melambangkan expression; $T$ term; $F$ factor. Nama Inggris ini hanya label pedagogis untuk lapisan struktur.

Penjumlahan hanya dibentuk di lapisan $E$, perkalian di $T$, faktor atomis atau berkurung di $F$.

Untuk $n+n\times n$, akar harus memakai $E\to E+T$, karena ada satu tanda plus tingkat terluar (di luar semua kurung). Subbagian kanan $T$ dapat menggunakan $T\to T\times F$. Hasilnya struktur $n+(n\times n)$.

Jika kata $ln+nr\times n$, faktor berkurung $ln+nr$ harus dibangun dengan $F\to lEr$, sehingga penjumlahan di dalam kurung menjadi satu faktor perkalian luar.

### Asosiativitas

Perhatikan aturan rekursif $E\to E+T$. Variabel $E$ ada di kiri operator. Untuk kata $n+n+n$, operator plus paling kanan tingkat terluar menjadi akar, dan bagian kiri dapat mengandung plus lain.

Dengan demikian hasilnya $(n+n)+n$, bukan $n+(n+n)$, kecuali ditulis kurung eksplisit.

Asosiatif kiri berarti deretan operasi setingkat diuraikan sebagai pengelompokan bertumbuh dari kiri. Ini keputusan sintaks, bukan klaim bahwa semua operasi memiliki sifat aljabar asosiatif.

Untuk operator pengurangan, $a-b-c$ biasanya diuraikan $(a-b)-c$, walaupun pengurangan tidak asosiatif secara aljabar. Untuk operator pangkat, konvensi dapat memilih rekursi kanan agar $a^{b^c}$ dibaca sebagai $a^{(b^c)}$; tata bahasa harus mengodekan pilihan tersebut dengan eksplisit.

### Mengapa grammar bertingkat tidak ambigu untuk contoh ini?

Kita perlu bukti, tidak hanya mengandalkan intuisi prioritas.

Untuk ekspresi sah, penyeimbangan kurung menentukan kedalaman di setiap posisi. Operator tingkat terluar adalah operator pada kedalaman nol.

- Jika kata ekspresi $E$ memiliki plus tingkat terluar, aturan akar harus $E\to E+T$. Bagian $T$ tidak memiliki plus tingkat terluar, sehingga pemisahan harus pada plus tingkat terluar paling kanan. Pemisahan unik.
- Jika tidak memiliki plus tingkat terluar, akar harus $E\to T$. Untuk $T$, bila terdapat perkalian tingkat terluar, aturan harus $T\to T\times F$, dan karena faktor $F$ tidak mempunyai operator tingkat terluar, pemisahan pada perkalian paling kanan unik.
- Jika tidak ada perkalian tingkat terluar, $T\to F$. Sebuah $F$ yang sah tepat token $n$ atau rangkaian yang dibungkus satu pasangan kurung terluar, dengan ekspresi di dalam. Pilihan diputuskan oleh simbol awal, dan pasangan kurung terluar pada faktor itu unik.

Rekursi memproses bagian lebih pendek ketika memotong operator atau menghapus kurung. Perpindahan lapisan $E\to T\to F$ tanpa memotong kata memiliki jumlah langkah berhingga (tidak ada siklus lapisan unit). Induksi pada panjang kata bersama urutan lapisan menyimpulkan pohon parse unik untuk setiap kata sah.

### Grammar ambigu dan bahasa ambigu bawaan

Grammar ambigu belum berarti bahasanya tidak dapat dinyatakan dengan grammar tak ambigu. Contoh ekspresi aritmetika di atas: grammar tanpa prioritas memiliki dua pohon untuk sebuah kata; grammar bertingkat memberi struktur unik bagi bahasa ekspresi yang sama (itu dapat dibuktikan dengan dekomposisi pada operator terluar atau melalui induksi pada struktur ekspresi sah).

Suatu bahasa disebut *inherently ambiguous* (ambigu secara bawaan) jika setiap CFG yang membangkitkannya ambigu. Ini klaim jauh lebih kuat dan tidak dapat disimpulkan hanya dari satu grammar ambigu.

Kita tidak membuktikan contoh bahasa ambigu bawaan di unit ini; pembahasan lebih lanjut memerlukan alat teori bahasa formal tambahan.

### Batas antara bentuk dan makna

Sebuah CFG dapat memaksa struktur bersarang dan prioritas sintaks. Namun makna ekspresi tidak otomatis ditentukan oleh keberadaan pohon parse.

Misalnya token $n$ pada grammar di atas belum menyatakan apakah nilainya integer, bilangan real, atau jenis lain. Pembagian dengan nol dapat berbentuk sintaks sah tetapi tidak memiliki nilai pada aritmetika real.

Untuk bahasa pemrograman nyata, grammar sering menangani sintaks, sementara aturan tipe, deklarasi nama, skop, dan hubungan kontekstual tertentu membutuhkan pemeriksaan semantik tersendiri.

Ini hanya pemisahan konsep. Kita tidak sedang mengimplementasikan parser bahasa pemrograman atau mengklaim seluruh bahasa pemrograman dapat ditangani satu CFG.

## PCO05.04 — Bentuk normal Chomsky dan algoritma keanggotaan

### Mengapa bentuk normal dibutuhkan?

Grammar sembarang dapat memiliki aturan epsilon, aturan menuju satu variabel, aturan panjang, dan siklus.

Aturan $A\to B\to A$ dapat membuat jumlah langkah derivasi tak terbatas walaupun panjang kata target kecil. Karena itu pencarian derivasi secara buta sulit diberi batas.

Bentuk normal Chomsky (CNF), dinamai dari Noam Chomsky, membatasi bentuk produksi tanpa mengubah bahasa hasil.

Kita memakai konvensi berikut. Setiap produksi berbentuk

```math
A\to BC\quad\text{atau}\quad A\to a,
```

dengan $A,B,C$ variabel dan $a$ terminal. Selain itu aturan khusus $S_0\to\varepsilon$ diperbolehkan tepat ketika kata kosong termasuk bahasa, dan simbol awal baru $S_0$ **tidak pernah muncul pada ruas kanan**.

Konvensi simbol awal ini penting untuk mengendalikan epsilon: tidak ada subpohon internal yang dapat menghasilkan epsilon dalam pohon parse kata nonkosong.

### Langkah 1 — Menambahkan simbol awal baru

Untuk grammar awal $G$ dengan simbol awal $S$, tambahkan variabel segar $S_0$ dan produksi $S_0\to S$. Jadikan $S_0$ awal.

Bahasa tidak berubah: setiap derivasi baru harus memulai dengan $S_0\Rightarrow S$, kemudian derivasi lama. Simbol $S_0$ tidak muncul pada ruas kanan asli.

Kita akan menghapus aturan unit ini pada langkah selanjutnya, sambil mempertahankan kemungkinan epsilon.

### Langkah 2 — Mencari variabel nullable

Variabel $A$ disebut nullable bila $A\Rightarrow^*\varepsilon$. Istilah nullable berarti dapat menghasilkan kata kosong, bukan nilai pointer kosong.

Algoritma penandaan:

1. Tandai semua variabel dengan produksi langsung $A\to\varepsilon$.
2. Jika terdapat produksi $A\to B_1\cdots B_k$ yang seluruh ruas kanannya merupakan variabel bertanda, tandai $A$.
3. Ulangi sampai tidak ada tanda baru.

Karena variabel berhingga, proses berhenti.

**Bukti kebenaran.** Setiap variabel bertanda memang menghasilkan epsilon: untuk tanda awal langsung; pada langkah berikut, gabungkan derivasi epsilon dari semua anak. Sebaliknya, jika variabel memiliki pohon parse berhingga dengan yield epsilon, setiap daun terminal harus tidak ada (hanya penanda epsilon); gunakan induksi tinggi pohon. Semua variabel anak akhirnya bertanda, sehingga akar juga akhirnya bertanda.

Sekarang untuk setiap produksi $A\to\alpha$, buat semua variasi dengan menghapus nol atau lebih kemunculan variabel nullable di ruas kanan. Hapus kemunculan secara individual, bahkan jika nama variabel yang sama berulang; posisi berbeda dapat menghasilkan variasi berbeda.

Pertahankan semua hasil nonkosong. Hapus semua produksi epsilon lama, kecuali $S_0\to\varepsilon$ jika $S_0$ nullable.

**Mengapa bahasa nonkosong tetap sama?** Dari setiap pohon parse lama untuk kata nonkosong, buang subpohon yang yield-nya epsilon. Pada setiap induk yang tersisa, anak nullable yang dibuang cocok dengan produksi baru; node yang seluruh yield-nya kosong telah dibuang. Pohon tersisa menghasilkan kata nonkosong semula.

Sebaliknya, setiap produksi baru berasal dari produksi lama dengan menghapus kemunculan nullable. Sisipkan kembali subpohon epsilon yang sah pada posisi tersebut. Dengan memperluas semua simpul demikian, satu pohon baru menjadi pohon lama dengan yield sama.

Epsilon sendiri dipertahankan tepat oleh aturan awal khusus.

### Langkah 3 — Menghapus produksi unit

Produksi unit berbentuk $A\to B$ dengan satu variabel di ruas kanan.

Buat graf berarah pada variabel, dengan sisi $A\to B$ tepat untuk aturan unit. Cari seluruh pasangan $(A,B)$ yang terhubung oleh nol atau lebih sisi unit. Termasuk $(A,A)$.

Untuk setiap pasangan itu, jika $B\to\alpha$ adalah produksi nonunit, tambahkan $A\to\alpha$. Hapus seluruh produksi unit.

Bukti: sebuah segmen derivasi unit $A\Rightarrow^*B$ diikuti produksi nonunit dapat diganti langsung oleh aturan baru. Sebaliknya aturan baru dapat diperluas menjadi rantai unit lama lalu produksi nonunit asli. Maka bahasa tetap sama.

Siklus unit tidak membuat algoritma berjalan selamanya karena graf variabel berhingga dan keterjangkauan dapat dihitung dengan penandaan. Jika $S_0$ tidak ada pada ruas kanan, tidak terdapat rantai unit dari variabel lain menuju $S_0$, sehingga aturan epsilon awal tidak tersebar kembali ke variabel lain.

### Langkah 4 — Menghapus simbol sia-sia

Sebuah variabel produktif jika dapat membangkitkan suatu kata terminal berhingga, termasuk epsilon bila diizinkan.

Tandai awalnya variabel dengan produksi yang ruas kanannya hanya terminal (atau epsilon). Lalu tandai variabel dengan produksi yang seluruh variabel di ruas kanannya sudah produktif. Ulangi sampai stabil.

Bukti dua arah sama seperti induksi tinggi pohon: tanda memberikan derivasi terminal, dan setiap pohon terminal berhingga memberi tanda dari anak ke induk.

Buang seluruh produksi yang melibatkan variabel tidak produktif. Jika awal tidak produktif, bahasa kosong; kita boleh mengakhiri dengan grammar awal saja tanpa produksi.

Setelah itu cari variabel terjangkau dari awal: tandai awal, dan untuk produksi dengan ruas kiri bertanda, tandai semua variabel yang muncul pada ruas kanan. Ulangi sampai stabil dan buang variabel tak terjangkau beserta produksinya. Urutan produktif dulu lalu terjangkau penting: aturan menuju variabel tak produktif dapat membuat beberapa variabel tampak terjangkau, padahal tidak pernah dapat dipakai dalam derivasi terminal yang sah.

Setiap pohon parse terminal hanya memakai variabel produktif dan terjangkau, sehingga membuang yang lain tidak menghilangkan kata hasil. Prosedur hanya menghapus produksi, jadi tidak mungkin menambahkan kata baru.

### Langkah 5 — Memisahkan terminal dalam ruas panjang

Jika sebuah produksi memiliki panjang ruas kanan minimal dua dan mengandung terminal $a$, buat variabel segar $T_a\to a$ dan ganti kemunculan terminal $a$ di ruas panjang dengan $T_a$.

Contoh $A\to aB$ menjadi $A\to T_aB$ dan $T_a\to a$.

Jangan mengganti produksi terminal tunggal $A\to a$ yang sudah sesuai CNF. Variabel per terminal dapat digunakan kembali di banyak ruas panjang. Pilih nama segar agar tidak bertabrakan dengan variabel sebelumnya.

Bahasa tetap sama karena $T_a$ selalu menghasilkan tepat $a$.

### Langkah 6 — Membagi ruas panjang menjadi biner

Jika produksi $A\to B_1B_2\cdots B_k$ dengan $k\ge3$ dan semua $B_j$ variabel, ubah menjadi rangkaian biner menggunakan variabel segar $C_1,\ldots,C_{k-2}$:

```math
A\to B_1C_1,\ C_1\to B_2C_2,\ \ldots,\
C_{k-2}\to B_{k-1}B_k.
```

Perhatikan urutan anak dipertahankan. Setiap rantai variabel baru mengekspansi tepat rangkaian lama. Untuk menghindari kombinasi tak diinginkan, gunakan variabel bantu segar khusus bagi setiap produksi, kecuali penggabungan yang terbukti ekuivalen.

Setelah langkah-langkah ini, hanya produksi biner, terminal tunggal, dan kemungkinan epsilon awal yang tersisa.

### Contoh CNF lengkap

Grammar awal:

```math
S\to aSb\mid\varepsilon.
```

Tambahkan $S_0\to S$.

Nullable: $S$ karena aturan epsilon, lalu $S_0$ karena unit menuju $S$.

Hapus epsilon lama, pertahankan varian dengan $S$ bagian dalam dihapus:

```math
S\to aSb\mid ab,\qquad
S_0\to S\mid\varepsilon.
```

Hapus unit $S_0\to S$ dengan menyalin produksi nonunit dari $S$:

```math
S_0\to aSb\mid ab\mid\varepsilon,\qquad
S\to aSb\mid ab.
```

Semua variabel masih produktif dan terjangkau. Ganti terminal pada ruas panjang memakai $T_a\to a$ dan $T_b\to b$.

```math
S_0\to T_aST_b\mid T_aT_b\mid\varepsilon,
\qquad S\to T_aST_b\mid T_aT_b.
```

Gunakan variabel bantu $C\to ST_b$ (rangkaian sufiks yang identik pada dua produksi, sehingga boleh dibagi variabel bantu yang sama). Hasil CNF:

```math
S_0\to T_aC\mid T_aT_b\mid\varepsilon,
```

```math
S\to T_aC\mid T_aT_b,\qquad C\to ST_b,
\qquad T_a\to a,\quad T_b\to b.
```

$S_0$ tidak muncul di ruas kanan. Grammar ini membangkitkan bahasa awal, termasuk epsilon. Pada kata nonkosong, variabel $S$ membangkitkan $a^nb^n$ dengan $n\ge1$; $S_0$ juga memiliki pilihan epsilon.

### Batas jumlah langkah untuk kata nonkosong

Pada CNF, setiap simpul variabel internal memakai produksi biner $A\to BC$, atau menghasilkan tepat satu terminal melalui $A\to a$.

Untuk kata panjang $n\ge1$, pohon bagian variabel berbentuk pohon biner penuh dengan $n$ daun variabel yang masing-masing menghasilkan satu terminal. Jika $I$ banyak simpul internal dan $n$ banyak daun, jumlah sisi adalah $2I$ (setiap internal punya dua anak) dan juga $I+n-1$ (pohon berakar). Maka

```math
2I=I+n-1,\qquad I=n-1.
```

Jumlah produksi yang dipakai $I+n=2n-1$. Tidak ada penggunaan epsilon di subpohon karena awal baru tidak muncul di ruas kanan dan kata nonkosong tidak mengambil aturan awal epsilon.

Jadi untuk memutuskan keanggotaan, salah satu algoritma adalah enumerasi semua derivasi paling kiri sepanjang tepat $2n-1$ langkah dan periksa apakah salah satunya menghasilkan kata target. Jumlah aturan berhingga, sehingga pencarian berhingga. Untuk kata kosong, cukup periksa aturan awal epsilon.

Ini membuktikan bahwa seluruh CFL dapat diputuskan keanggotaannya tanpa terlebih dahulu membuat algoritma efisien.

### Algoritma CYK

CYK adalah singkatan dari Cocke–Younger–Kasami, tiga peneliti yang berkaitan dengan algoritma tabulasi untuk grammar CNF.

Alih-alih mengulang semua derivasi, algoritma menyimpan hasil untuk setiap substring. Ini adalah *dynamic programming*, yakni memecahkan persoalan melalui subpersoalan dan menyimpan hasil agar dapat digunakan kembali. Kita hanya memakai konsep ini secara matematis; analisis kompleksitas algoritma lebih mendalam dibahas pada bab berikutnya.

Untuk kata $w=w_1\cdots w_n$, $n\ge1$, definisikan

```math
P[i,\ell]=\{A\in V:A\Rightarrow^*w_iw_{i+1}\cdots w_{i+\ell-1}\},
```

untuk $1\le i\le n$ dan $1\le\ell\le n-i+1$. Indeks $i$ adalah posisi awal, $\ell$ panjang substring.

Basis panjang satu:

```math
P[i,1]=\{A:A\to w_i\text{ merupakan aturan}\}.
```

Untuk $\ell\ge2$, akar pohon derivasi CNF harus memecah kata menjadi dua substring nonkosong melalui aturan $A\to BC$. Maka relasi rekursif:

```math
P[i,\ell]=
\bigcup_{k=1}^{\ell-1}
\{A:A\to BC,\ B\in P[i,k],\
C\in P[i+k,\ell-k]\}.
```

Isi tabel menurut panjang meningkat, sehingga setiap sel yang dibutuhkan sudah diketahui.

**Bukti kebenaran dengan induksi panjang.** Untuk panjang satu, pohon variabel harus daun variabel yang menghasilkan terminal; produksi biner tidak mungkin menghasilkan satu simbol karena masing-masing anak menghasilkan kata nonkosong. Basis tepat.

Andaikan tabel benar untuk semua panjang lebih kecil. Jika $A$ membangkitkan substring panjang $\ell$, produksi akar pasti biner $A\to BC$. Anak kiri membangkitkan prefiks nonkosong panjang $k$, anak kanan sufiks nonkosong panjang $\ell-k$. Hipotesis induksi memasukkan $B,C$ pada sel tepat, sehingga rumus memasukkan $A$. Sebaliknya jika rumus memasukkan $A$, ada aturan biner dan dua derivasi substring yang benar menurut hipotesis induksi; gabungkan keduanya menjadi derivasi substring penuh. Jadi rumus tidak kehilangan dan tidak menambahkan anggota salah.

Kata diterima tepat bila $S_0\in P[1,n]$.

### Contoh tabel CYK

Pakai CNF grammar $a^nb^n$ yang dibangun tadi, target $w=aabb$.

Basis:

| Substring | Himpunan variabel |
|---|---|
| posisi 1: a | {Ta} |
| posisi 2: a | {Ta} |
| posisi 3: b | {Tb} |
| posisi 4: b | {Tb} |

Panjang dua:

| Substring | Himpunan |
|---|---|
| aa (1,2) | ∅ |
| ab (2,2) | {S0,S} |
| bb (3,2) | ∅ |

Hanya aturan $S_0,S\to T_aT_b$ dapat menggabungkan $a,b$.

Panjang tiga:

- $aab$: tidak ada aturan dengan pasangan anak $T_a$ dan $S_0$ atau $S$, dan pemotongan $aa|b$ gagal. Jadi kosong.
- $abb$: pemotongan $ab|b$ memberi $S,T_b$, sehingga $C\to ST_b$ memasukkan $C$. Pemotongan $a|bb$ gagal. Hasil $\{C\}$.

Panjang empat $aabb$: pemotongan $a|abb$ memberi $T_a,C$ sehingga $S_0,S\to T_aC$ memasukkan kedua variabel itu. Pemotongan lain gagal. Maka $P[1,4]=\{S_0,S\}$, target diterima.

Jika target $abab$, kedua substring $ab$ masing-masing memiliki $\{S_0,S\}$, tetapi tidak ada aturan biner dengan kedua anak dari himpunan ini. Pada panjang tiga, $aba$ kosong dan $bab$ juga kosong (pasangan $T_b$ dan hasil $ab$ tidak menghasilkan variabel). Maka sel panjang empat kosong. Target ditolak.

Untuk mendapatkan pohon parse, simpan juga bukti keputusan saat menambahkan variabel ke suatu sel: aturan yang dipakai dan posisi pemotongan. Telusuri bukti terpilih dari $S_0$ ke sel anak hingga terminal. Menyimpan satu bukti cukup menghasilkan satu pohon; untuk menganalisis ambiguitas, beberapa bukti harus dipertahankan.

### Pemeriksaan biaya, bukan klaim efisiensi universal

Ada $n(n+1)/2$ substring nonkosong. Setiap sel panjang $\ell$ menguji $\ell-1$ pemotongan dan aturan biner berhingga. Jika jumlah aturan biner $r$ dan uji keanggotaan variabel dalam himpunan sel berbiaya konstan pada model yang sesuai, terdapat paling banyak orde $rn^3$ percobaan sederhana. Penyimpanan orde $|V|n^2$ bit keanggotaan (sel dapat berupa himpunan/bitset).

Notasi orde ini menyatakan batas pertumbuhan umum, bukan waktu nyata dalam mikrodetik. Struktur penyimpanan, algoritma optimasi dan batas bawah akan dibahas pada domain kompleksitas. Konversi CNF sendiri dapat memperbesar grammar, khususnya tahap nullable dengan banyak posisi yang dapat dihapus.

**Batas unit.** Kita telah membuktikan keputusan keanggotaan bagi CFL. Tidak dapat langsung menyimpulkan semua pertanyaan tentang dua grammar (misalnya kesetaraan bahasa) dapat diputuskan. Pertanyaan keputusan berbeda membutuhkan argumen sendiri.

**Peta sumber.** Lecture 4 hlm. 2–3 membahas definisi, derivasi, pohon dan bahasa; hlm. 4–5 contoh prioritas dan ambiguitas. Lecture 7 hlm. 7 memakai CNF untuk batas pencarian panjang derivasi dan decidability, hlm. 8 memakai penandaan produktif. Normalisasi lengkap dan CYK ditambahkan secara mandiri.

## Latihan bertahap

### A — Definisi dan bahasa grammar (1–12)

1. Untuk grammar $S\to aS\mid\varepsilon$, tentukan $V,\Sigma$, simbol awal dan bahasa.
2. Untuk grammar $S\to aSb\mid ab$, apakah epsilon dapat dihasilkan? Jelaskan.
3. Berikan derivasi $aaaabbbb$ pada grammar $S\to aSb\mid\varepsilon$.
4. Buat CFG yang membangkitkan bahasa $\{a^{2n}:n\ge0\}$.
5. Buat CFG bagi $a^*b$ (sejumlah nol atau lebih huruf $a$, lalu tepat satu $b$).
6. Buat CFG bagi $\{a^nb^{2n}:n\ge0\}$ dan jelaskan invariant.
7. Buat CFG bagi palindrom biner panjang ganjil.
8. Tentukan bahasa grammar $S\to aA$, $A\to A$.
9. Tentukan bahasa grammar $S\to A$, $A\to S\mid b$.
10. Pada grammar $S\to lSrS\mid\varepsilon$, apakah $lrllrr$ termasuk? Apakah $lrrl$ termasuk?
11. Buat CFG bagi DFA kata biner yang berakhir simbol nol, menggunakan variabel per keadaan.
12. Jelaskan mengapa grammar dengan aturan $AB\to a$ (di mana $A,B$ dua variabel) bukan CFG.

### B — Derivasi dan pohon parse (13–24)

13. Pada $S\to AB$, $A\to a$, $B\to b$, tulis derivasi paling kiri dan paling kanan kata $ab$.
14. Apakah dua derivasi dalam soal 13 membuktikan grammar ambigu? Jelaskan.
15. Pada grammar $S\to aSb\mid ab$, tulis derivasi paling kiri $aaabbb$.
16. Gambar pohon parse teks untuk soal 15.
17. Buat derivasi paling kiri kata $llrr$ dengan grammar $S\to lSrS\mid\varepsilon$.
18. Untuk grammar $S\to SS\mid a$, tulis dua derivasi paling kiri berbeda untuk $aaa$.
19. Pada soal 18, gambarkan struktur pohon menggunakan tanda kurung pengelompokan dari tiga daun.
20. Pada grammar $S\to AB$, $A\to aA\mid\varepsilon$, $B\to bB\mid\varepsilon$, tunjukkan $abba$ tidak termasuk melalui invariant.
21. Tunjukkan $S\to S\mid\varepsilon$ mempunyai derivasi berhingga kata kosong meskipun juga ada lintasan derivasi tak hingga.
22. Mengapa satu pohon parse berhingga cukup membuktikan keanggotaan?
23. Buktikan dari pohon parse berhingga dapat diperoleh derivasi paling kanan.
24. Beri contoh dua grammar berbeda yang menghasilkan bahasa $\{a,b\}$.

### C — Ambiguitas dan prioritas (25–34)

25. Untuk grammar $E\to E+E\mid n$, tunjukkan dua derivasi paling kiri $n+n+n$.
26. Dalam grammar $E\to E+T\mid T$, $T\to T\times F\mid F$, $F\to n\mid lEr$, bagaimana pengelompokan $n\times n+n$?
27. Pada grammar bertingkat, bagaimana pengelompokan $n+n\times n+n$?
28. Jika setiap token $n$ bernilai tiga, hitung hasil pengelompokan soal 27.
29. Pada grammar bertingkat, bagaimana pengelompokan $ln+nr\times n$ dan apa nilainya jika semua $n=2$?
30. Tulis grammar satu tingkat untuk pengurangan yang memaksa asosiativitas kiri tanpa tanda kurung.
31. Tulis grammar satu tingkat untuk operator pangkat $\wedge$ yang memaksa asosiativitas kanan tanpa tanda kurung.
32. Mengapa dua pohon dengan hasil numerik sama tetap dapat membuktikan ambiguitas grammar?
33. Berikan contoh grammar ambigu untuk bahasa singleton $\{a\}$.
34. Jelaskan perbedaan grammar ambigu dengan bahasa ambigu secara bawaan.

### D — Normalisasi (35–43)

35. Cari seluruh variabel nullable dari $S\to AB$, $A\to C\mid a$, $B\to\varepsilon$, $C\to\varepsilon$.
36. Pada produksi $S\to AAB$ dengan $A$ nullable dan $B$ tidak nullable, tuliskan variasi ruas kanan sesudah tahap nullable (tanpa duplikasi).
37. Jika $S$ nullable, mengapa kita memakai simbol awal baru $S_0$ yang tidak muncul di ruas kanan?
38. Hapus produksi unit pada $A\to B$, $B\to C\mid b$, $C\to A\mid a$; tuliskan seluruh produksi nonunit hasil.
39. Pada grammar $S\to AB\mid a$, $A\to a$, $B\to B$, $U\to b$, cari variabel produktif lalu buang yang tak terjangkau setelah pembersihan.
40. Ubah produksi $A\to aBC$ menjadi bentuk biner dengan variabel terminal dan variabel bantu segar.
41. Jika CNF menghasilkan kata panjang lima, berapa jumlah produksi biner dan terminal pada pohon parse?
42. Ubah grammar $S\to aSb\mid ab$ menjadi CNF dengan awal baru, tanpa aturan epsilon.
43. Jelaskan mengapa produksi unit $A\to B$ tidak diperbolehkan dalam CNF konvensi bab ini dan dampaknya terhadap rumus panjang derivasi.

### E — CYK (44–50)

44. Untuk CNF $S_0\to AB$, $A\to a$, $B\to b$, hitung tabel CYK kata $ab$.
45. Pada grammar soal 44, hitung tabel untuk $ba$ dan simpulkan.
46. Untuk CNF $S_0\to AB\mid BC$, $A\to a$, $B\to b$, $C\to a$, tentukan apakah $ab$, $ba$, $aa$ masing-masing diterima.
47. Dengan CNF $a^nb^n$ dalam pelajaran, hitung himpunan sel panjang satu dan dua bagi kata $abb$.
48. Lanjutkan soal 47 ke panjang tiga. Apakah $abb$ diterima?
49. Untuk grammar CNF yang memuat aturan $S_0\to\varepsilon$ dan tidak ada produksi lain, bagaimana prosedur memutuskan kata kosong dan kata $a$?
50. Berapa banyak sel substring nonkosong pada kata panjang enam? Jelaskan rumusnya.

## Pembahasan latihan

### A

1. $V=\{S\}$, $\Sigma=\{a\}$, awal $S$. Setelah $n$ pembungkus $aS$ dan satu epsilon, hasil $a^n$; semua $n\ge0$ mungkin. Bahasa $a^*$.
2. Tidak. Aturan $S\to ab$ adalah satu-satunya yang menghapus variabel dan menghasilkan dua terminal; aturan pembungkus menambah dua terminal. Setiap kata hasil panjang minimal dua.
3. $S\Rightarrow aSb\Rightarrow aaSbb\Rightarrow aaaSbbb\Rightarrow aaaaSbbbb\Rightarrow aaaabbbb$.
4. $S\to aaS\mid\varepsilon$. Setiap langkah pembungkus menambah dua $a$; setiap panjang genap dapat dibangkitkan dengan jumlah langkah yang sesuai.
5. $S\to aS\mid b$. Setiap langkah pertama menambah $a$ dan mempertahankan satu variabel; langkah akhir menghasilkan satu $b$.
6. $S\to aSbb\mid\varepsilon$. Invariant bentuk antara $a^kSb^{2k}$. Mengambil epsilon menghasilkan $a^kb^{2k}$, dan setiap $k\ge0$ dapat diperoleh dengan $k$ langkah pembungkus.
7. $S\to0S0\mid1S1\mid0\mid1$. Kasus akhir panjang satu; pembungkus menambah dua simbol sama pada kedua ujung. Setiap palindrom ganjil dapat dikurangi dengan menghapus pasangan ujung sampai pusat satu simbol.
8. Bahasa kosong. Setelah $S\to aA$, aturan $A\to A$ tidak pernah menghapus $A$, sehingga tidak ada kata terminal hasil.
9. Bahasa $\{b\}$. Siklus $S\to A\to S$ tidak menghasilkan terminal, tetapi pilihan $A\to b$ menutup derivasi; tidak ada terminal lain.
10. $lrllrr$ saldo prefiks tidak negatif dan saldo akhir nol; dapat dipartisi $lr$ dan $llrr$, sehingga termasuk. $lrrl$ mempunyai prefiks $lrr$ dengan saldo negatif, sehingga tidak termasuk.
11. Keadaan $N$ awal (belum berakhir nol), $Z$ penerima. Dari keduanya, nol ke $Z$, satu ke $N$. Grammar:
```math
A_N\to0A_Z\mid1A_N,\qquad
A_Z\to0A_Z\mid1A_N\mid\varepsilon.
```
   Awal $A_N$. Setelah prefiks, variabel tersisa mengidentifikasi keadaan DFA; epsilon hanya menutup saat akhir nol.
12. Ruas kiri CFG harus tepat satu variabel. Aturan $AB\to a$ bergantung pada pasangan simbol, bukan bebas konteks untuk satu variabel.

### B

13. Paling kiri: $S\Rightarrow AB\Rightarrow aB\Rightarrow ab$. Paling kanan: $S\Rightarrow AB\Rightarrow Ab\Rightarrow ab$.
14. Tidak. Kedua derivasi menghasilkan pohon dengan akar $S$, anak $A,B$, daun $a,b$. Yang berbeda hanya urutan ekspansi anak, bukan struktur.
15. $S\Rightarrow aSb\Rightarrow aaSbb\Rightarrow aaabbb$.
16. Struktur:
```text
S
├── a
├── S
│   ├── a
│   ├── S
│   │   ├── a
│   │   └── b
│   └── b
└── b
```
   Daun dari kiri $a,a,a,b,b,b$.
17. $S\Rightarrow lSrS\Rightarrow llSrSrS\Rightarrow llrSrS\Rightarrow llrrS\Rightarrow llrr$.
18. Paling kiri pertama: $S\Rightarrow SS\Rightarrow SSS\Rightarrow aSS\Rightarrow aaS\Rightarrow aaa$. Paling kiri kedua: $S\Rightarrow SS\Rightarrow aS\Rightarrow aSS\Rightarrow aaS\Rightarrow aaa$. Perbedaannya: pada langkah kedua, anak kiri dipecah menjadi dua atau langsung menjadi $a$.
19. Pohon pertama $(aa)a$, pohon kedua $a(aa)$, dengan setiap pasangan dalam tanda kurung berasal dari produksi $S\to SS$. Struktur berbeda.
20. Aturan $A$ hanya membangkitkan huruf $a$ dan $B$ hanya $b$. Aturan awal $AB$ menempatkan semua $a$ sebelum semua $b$. Kata $abba$ mempunyai $a$ sesudah $b$, jadi melanggar invariant.
21. Derivasi $S\Rightarrow\varepsilon$ berhingga. Kita juga dapat terus memilih $S\Rightarrow S\Rightarrow S\cdots$ tanpa selesai, tetapi penerimaan generator meminta keberadaan satu derivasi berhingga, bukan semua derivasi selesai.
22. Dari pohon, setiap simpul variabel mempunyai produksi sah. Perluas simpul variabel menurut anak-anaknya sampai semua daun terminal/epsilon. Karena pohon berhingga, ini memberikan derivasi berhingga dengan yield yang dimaksud, sehingga memenuhi definisi keanggotaan.
23. Mulai dari akar saja, lalu selalu perluas variabel belum diekspansi paling kanan menggunakan produksi yang ditentukan oleh pohon. Setiap langkah memperluas satu simpul pohon yang berhingga; akhirnya semua simpul produksi dipakai. Yield tetap kata awal, sehingga derivasi paling kanan terbentuk.
24. Grammar pertama $S\to a\mid b$. Grammar kedua $S\to A\mid B$, $A\to a$, $B\to b$. Kedua bahasa sama tetapi strukturnya berbeda.

### C

25. Derivasi pertama $E\Rightarrow E+E\Rightarrow E+E+E\Rightarrow n+E+E\Rightarrow n+n+E\Rightarrow n+n+n$. Derivasi kedua $E\Rightarrow E+E\Rightarrow n+E\Rightarrow n+E+E\Rightarrow n+n+E\Rightarrow n+n+n$. Pada pertama subpohon kiri bercabang, pada kedua subpohon kanan bercabang.
26. Akar penjumlahan, sehingga $(n\times n)+n$. Perkalian kiri berada di dalam term.
27. Pengelompokan $(n+(n\times n))+n$. Perkalian lebih tinggi dan penjumlahan setingkat diasosiasikan kiri.
28. $(3+(3\cdot3))+3=15$.
29. Tanda kurung membuat $(n+n)\times n$, nilai $(2+2)\cdot2=8$.
30. $E\to E-n\mid n$. Setiap aturan menambah pengurangan dengan operand kanan tunggal $n$, jadi $n-n-n$ menjadi $(n-n)-n$.
31. Dengan $\wedge$ sebagai token operator pangkat, $E\to n\wedge E\mid n$. Operand kiri tunggal, sisi kanan rekursif; $n\wedge n\wedge n$ menjadi $n\wedge(n\wedge n)$.
32. Ambiguitas didefinisikan oleh dua pohon berbeda, bukan evaluasi numerik. Operasi asosiatif dapat membuat dua pengelompokan kebetulan menghasilkan nilai sama, namun struktur sintaks tetap berbeda.
33. $S\to a\mid A$, $A\to a$. Kata $a$ dapat dihasilkan langsung atau lewat variabel $A$, dua pohon berbeda; tidak ada kata lain.
34. Grammar ambigu jika ada kata dengan dua pohon pada grammar itu. Bahasa ambigu bawaan jika *semua* CFG yang membangkitkan bahasa tersebut ambigu. Grammar soal 33 ambigu, tetapi bahasa $\{a\}$ tidak ambigu bawaan karena grammar $S\to a$ tak ambigu.

### D

35. $B,C$ langsung nullable. $A$ nullable lewat $A\to C$, lalu $S$ nullable karena $A,B$ nullable. Semua empat variabel.
36. Pilihan hapus nol, satu, atau dua kemunculan $A$ menghasilkan $AAB$, $AB$, $B$. Menghapus kemunculan pertama atau kedua memberi hasil sama $AB$.
37. CNF mengizinkan epsilon hanya dari awal khusus, tetapi jika simbol awal juga muncul pada ruas kanan, aturan epsilon dapat digunakan sebagai anak internal. Awal baru yang tidak muncul di kanan mengisolasi kasus kata kosong dan memastikan semua subpohon untuk kata nonkosong menghasilkan setidaknya satu terminal.
38. Ketiga variabel saling terjangkau melalui siklus $A\to B\to C\to A$. Salin semua produksi nonunit yang dicapai: $A\to a\mid b$, $B\to a\mid b$, $C\to a\mid b$. Hapus seluruh unit.
39. Produktif $S,A,U$ karena aturan terminal; $B$ tidak produktif. Buang $S\to AB$ dan $B\to B$. Dari awal $S$ kini hanya aturan $S\to a$, sehingga $A,U$ tak terjangkau; sisakan $S\to a$.
40. Tambahkan $T_a\to a$, ganti menjadi $A\to T_aBC$, lalu $A\to T_aD$, $D\to BC$ dengan $D$ segar. Semua aturan sesuai CNF.
41. $n=5$, sehingga produksi biner $n-1=4$ dan terminal $n=5$, total sembilan.
42. Tambah $S_0\to S$, lalu hapus unit dengan menyalin $S\to aSb\mid ab$ ke $S_0$. Tidak ada nullable. Gunakan $T_a\to a,T_b\to b,C\to ST_b$. Hasil:
```math
S_0\to T_aC\mid T_aT_b,\qquad
S\to T_aC\mid T_aT_b,\qquad
C\to ST_b,\quad T_a\to a,\quad T_b\to b.
```
   Awal $S_0$ tidak muncul di ruas kanan.
43. Produksi unit tidak biner maupun terminal tunggal. Jika diperbolehkan, rantai unit menambah simpul satu anak tanpa menambah terminal; jumlah produksi dapat lebih besar dari $2n-1$ dan bahkan tak terbatas karena siklus. Menghapus unit memungkinkan pembuktian pohon biner penuh.

### E

44. Basis $P[1,1]=\{A\}$, $P[2,1]=\{B\}$. Pada panjang dua, aturan $S_0\to AB$ cocok dengan pemotongan $a|b$, sehingga $P[1,2]=\{S_0\}$, diterima.
45. Basis $\{B\}$ dan $\{A\}$. Tidak ada $S_0\to BA$, jadi panjang dua kosong; ditolak.
46. $ab$ mempunyai pasangan $A,B$ sehingga diterima. $ba$ mempunyai pasangan $B,C$ (karena $C\to a$) sehingga diterima. $aa$ mempunyai variabel $\{A,C\}$ di kedua sel basis; tak ada pasangan aturan biner dengan kedua anak dari himpunan ini, ditolak.
47. Kata $abb$. Panjang satu: $\{T_a\},\{T_b\},\{T_b\}$. Panjang dua: $ab$ memberi $\{S_0,S\}$, $bb$ memberi $\varnothing$.
48. Substring $abb$ dengan pemotongan $a|bb$ gagal karena sel $bb$ kosong. Pemotongan $ab|b$ memberi $S,T_b$, sehingga aturan $C\to ST_b$ memasukkan $C$, tetapi tidak ada aturan lain yang cocok. $P[1,3]=\{C\}$, tidak mengandung $S_0$; ditolak.
49. Kata kosong diterima karena aturan khusus awal tersedia. Untuk $a$, basis $P[1,1]$ kosong karena tidak ada aturan terminal $A\to a$. Tidak ada $S_0$ dalam sel; ditolak.
50. Jumlah substring menurut posisi (bukan jumlah string berbeda) $6+5+4+3+2+1=21$. Umumnya $\sum_{\ell=1}^n(n-\ell+1)=n(n+1)/2$.

## Evaluasi penguasaan

Masing-masing 4 poin, total 40. Sasaran 32. Untuk pembuktian bahasa, gunakan dua inklusi; untuk konversi, tuliskan alasan menjaga bahasa.

1. Buat CFG bagi $\{a^{2n}b^{3n}:n\ge0\}$ dan buktikan bahasanya tepat.
2. Buat CFG bagi kata berkurung seimbang (token $l,r$), buktikan kedua arah melalui saldo prefiks, termasuk pemecahan pada kembali nol pertama.
3. Nyatakan perbedaan derivasi, derivasi paling kiri, dan pohon parse. Buktikan korespondensi pohon parse dengan derivasi paling kiri untuk grammar berupa himpunan produksi.
4. Untuk grammar $E\to E-E\mid n$ dengan semua $n$ bernilai empat, tunjukkan dua pohon parse berbeda bagi $n-n-n$ dan dua nilai hasil. Ubah grammar menjadi tidak ambigu dan asosiasi kiri.
5. Buktikan grammar ekspresi bertingkat dalam pelajaran memilih plus terluar paling kanan sebagai akar jika ada plus terluar, lalu jelaskan bagaimana perkalian dan kurung diuraikan secara unik.
6. Normalisasikan grammar $S\to AB\mid a$, $A\to aA\mid\varepsilon$, $B\to b$ ke CNF dengan simbol awal baru, tuliskan nullable dan pembersihan unit.
7. Normalisasikan grammar $S\to A\mid C$, $A\to B$, $B\to a$, $C\to C$; jelaskan penghapusan unit dan simbol sia-sia.
8. Buktikan bahwa setiap derivasi kata nonkosong panjang $n$ pada CNF membutuhkan tepat $2n-1$ produksi. Pakai ini untuk membuktikan bahwa keputusan keanggotaan CFL dapat dilakukan dalam pencarian berhingga.
9. Buktikan rekursi CYK benar melalui induksi panjang substring, dua arah.
10. CNF memiliki $S_0\to AB\mid BA$, $A\to a\mid CC$, $B\to b$, $C\to c$. Isi tabel CYK kata $ccb$, kemudian kata $cbc$, dan simpulkan keanggotaan masing-masing.

### Kunci evaluasi

1. Ambil $S\to aaSbbb\mid\varepsilon$. Setelah $k$ pembungkus, bentuk sementara $a^{2k}Sb^{3k}$, dibuktikan dengan induksi pada langkah. Satu-satunya aturan untuk menghapus variabel epsilon, sehingga hasil selalu $a^{2k}b^{3k}$. Sebaliknya untuk $n$ mana pun, pilih pembungkus tepat $n$ kali lalu epsilon. Jadi kedua inklusi berlaku.
2. $S\to lSrS\mid\varepsilon$. Untuk setiap pohon parse, epsilon seimbang. Bila kedua subhasil $u,v$ seimbang, hasil $lurv$ seimbang: setelah $l$ saldo satu, prefiks $u$ tidak mengurangi di bawah satu, setelah $u$ saldo satu, $r$ menurunkan ke nol, lalu $v$ seimbang. Sebaliknya, untuk kata seimbang nonkosong, simbol pertama $l$. Saldo kembali nol pada suatu posisi karena saldo akhir nol. Pilih yang pertama; simbol itu $r$ dan bagian tengah $u$ seimbang karena sebelum titik kembali nol saldo selalu positif. Bagian sisa $v$ juga seimbang karena memulai dari saldo nol. Keduanya lebih pendek, maka induksi panjang memberi derivasi $u,v$; aturan $lSrS$ membentuk kata awal.
3. Derivasi adalah urutan penggantian satu variabel pada setiap langkah; derivasi paling kiri memilih selalu variabel belum selesai di posisi paling kiri; pohon parse merupakan hierarki produksi dengan yield terminal. Dari derivasi paling kiri, mulai akar lalu tambahkan anak yang ditentukan produksi pada daun variabel kiri terpilih; ini membangun satu pohon unik. Dari pohon, ekspansi simpul variabel paling kiri yang belum diekspansi selalu ditentukan oleh anak yang ada pada pohon. Karena pohon berhingga, proses selesai menghasilkan yield. Kedua konstruksi saling membalik untuk himpunan produksi standar.
4. Pohon kiri $(n-n)-n$ memberi $(4-4)-4=-4$. Pohon kanan $n-(n-n)$ memberi $4-(4-4)=4$. Struktur akar memiliki anak ekspresi bercabang kiri pada pohon pertama dan bercabang kanan pada kedua, sehingga ambigu. Grammar $E\to E-n\mid n$ membangkitkan deret token $n$ dipisah minus dan membatasi operand kanan tunggal. Untuk kata dengan lebih dari satu $n$, operator terakhir memisahkan akar secara paksa. Induksi panjang membuat pohon unik, asosiasi kiri.
5. Dalam grammar $E\to E+T\mid T$, term $T$ tidak dapat menghasilkan plus pada tingkat terluar: produksi $T$ memakai perkalian dan faktor, dan plus di faktor hanya dapat muncul dalam kurung. Jadi jika ada plus terluar, akar harus $E+T$, dengan pemisahan pada plus terluar paling kanan; pilihan unik. Jika tidak ada plus terluar, akar $E\to T$; bila $T$ memiliki perkalian terluar, pemisahan pada perkalian terluar paling kanan karena $F$ tidak memiliki operator terluar. Faktor hanya token $n$ atau satu pasangan kurung yang membungkus ekspresi. Kedalaman kurung menentukan pasangan luar; lanjut pada bagian lebih pendek. Induksi panjang dan aliran $E\to T\to F$ tanpa siklus membuktikan keunikan.
6. Tambahkan $S_0\to S$. Nullable hanya $A$ (aturan epsilon), sebab $B$ harus menghasilkan $b$, dan $S$ memiliki pilihan $AB$ atau $a$, keduanya nonkosong. Hapus epsilon $A\to\varepsilon$, tambahkan varian $S\to B$ dan $A\to a$ dari $aA$; hasil $S\to AB\mid B\mid a$, $A\to aA\mid a$, $B\to b$, $S_0\to S$. Tutup unit: salin $B\to b$ ke $S$, dan semua nonunit $S$ ke $S_0$, termasuk $b$ karena rantai $S_0\to S\to B$. Hapus unit, sehingga $S_0,S\to AB\mid a\mid b$. Setelah itu $S$ tidak terjangkau (tidak muncul pada ruas kanan), buang $S$. Ganti $aA$ menjadi $T_a A$ dengan $T_a\to a$. Bentuk akhir:
```math
S_0\to AB\mid a\mid b,\quad
A\to T_aA\mid a,\quad B\to b,\quad T_a\to a.
```
   Bahasa $a^*b\cup\{a\}$, seperti grammar awal. Tidak ada epsilon.
7. Tambah $S_0\to S$. Semua unit mencapai rantai $S_0\to S\to A\to B$, sehingga salin $B\to a$ ke $S_0,S,A,B$. Cabang menuju $C$ memiliki siklus unit tanpa produksi terminal; tidak menyumbang aturan nonunit. Hapus semua unit. $C$ tidak produktif, buang. Setelah unit dihapus, awal $S_0$ hanya $S_0\to a$, sehingga $S,A,B$ tak terjangkau; buang. Grammar akhir satu aturan $S_0\to a$, bahasa $\{a\}$.
8. Pohon bagian variabel memiliki $n$ daun variabel, masing-masing memakai satu produksi terminal. Setiap simpul variabel internal punya dua anak variabel. Jika $I$ jumlah internal, sisi $2I$ dan juga $I+n-1$, maka $I=n-1$. Total produksi $I+n=2n-1$. Karena grammar CNF berhingga, kita dapat mencoba seluruh derivasi paling kiri tepat sejumlah langkah itu; setiap langkah punya pilihan berhingga. Kata diterima iff suatu derivasi tersebut menghasilkan kata target. Untuk epsilon, periksa aturan awal epsilon khusus. Karena setiap CFG dapat dikonversi menjadi CNF tanpa perubahan bahasa, prosedur memutuskan keanggotaan semua CFL.
9. Basis panjang satu: variabel menghasilkan satu terminal tepat bila ada aturan $A\to a$; produksi biner akan menghasilkan minimal dua terminal pada hasil nonkosong karena tidak ada epsilon internal. Untuk panjang $\ell\ge2$, bila $A$ menghasilkan substring itu, akar memakai $A\to BC$ dan kedua anak menghasilkan potongan nonkosong dengan panjang $k,\ell-k$, keduanya lebih kecil. Induksi memasukkan $B,C$ ke sel yang benar, sehingga rumus memasukkan $A$. Sebaliknya bila rumus memasukkan $A$, terdapat aturan dan dua variabel anak di sel yang benar. Induksi memberi derivasi masing-masing potongan; gabungkan di bawah produksi $A\to BC$. Ini membuktikan setiap entri tepat.
10. Untuk $ccb$, basis $\{C\},\{C\},\{B\}$. Panjang dua: $cc$ memberi $\{A\}$ melalui $A\to CC$; $cb$ kosong. Panjang tiga: pemotongan $cc|b$ memiliki $A,B$, maka $S_0\to AB$ memberi $\{S_0\}$, diterima. Pemotongan $c|cb$ gagal.
   
   Untuk $cbc$, basis $\{C\},\{B\},\{C\}$. Panjang dua $cb$ dan $bc$ keduanya kosong karena tidak ada aturan biner untuk pasangan ini. Setiap pemotongan panjang tiga memiliki satu potongan panjang dua dengan sel kosong, sehingga sel penuh kosong; ditolak.

## Daftar periksa

- Saya membedakan aturan grammar bebas konteks dari klaim bahwa bahasa hasil tidak memiliki ketergantungan.
- Saya dapat membantu pembuktian bahasa dengan invariant dan dua inklusi.
- Saya tidak menyamakan dua urutan ekspansi dari satu pohon dengan ambiguitas.
- Saya dapat mengodekan prioritas dan asosiativitas dalam lapisan grammar.
- Saya memahami nullable, unit, produktif, keterjangkauan, pemisahan terminal dan binarisasi sebagai langkah berbeda.
- Saya dapat menjelaskan mengapa CNF memakai awal baru yang tidak muncul pada ruas kanan.
- Saya dapat menghitung tabel CYK dan membuktikan setiap sel menggambarkan derivasi substring secara tepat.
