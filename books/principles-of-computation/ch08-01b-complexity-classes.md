# Bab 8.1 B — Sertifikat, reduksi dan ruang komputasi

Kita telah mengukur biaya algoritme yang benar. Sekarang kita belajar membandingkan masalah yang berbeda tanpa mengetahui algoritme tercepat bagi masing-masing masalah.

Tujuan akhirnya adalah memahami apa yang telah terbukti, apa yang masih menjadi pertanyaan, dan mengapa keduanya tidak boleh dipertukarkan.

## PCO08.05 — Nondeterminisme, sertifikat dan kelas NP

### Pohon pilihan bukan keberuntungan

Determinisme berarti setiap konfigurasi nonakhir mempunyai paling banyak satu langkah lanjutan yang ditentukan oleh aturan mesin. Mesin Turing nondeterministik (NTM) boleh memiliki beberapa langkah sah. Awalan *non-* berarti bukan; nondeterminisme menghilangkan syarat keunikan langkah, bukan kebenaran logis.

Dari konfigurasi awal kita dapat menggambarkan pohon semua kemungkinan eksekusi. Masukan diterima jika terdapat paling sedikit satu cabang menerima. Masukan ditolak jika semua cabang menolak. Untuk mesin pemutus berbatas waktu, seluruh cabang harus berhenti dalam batas yang ditetapkan.

Jika satu cabang menerima dan seribu cabang menolak, jawabannya tetap menerima. Tidak ada probabilitas yang ditentukan pada cabang; nondeterminisme bukan lempar koin, dan bukan perangkat yang otomatis mengerjakan pekerjaan eksponensial tanpa biaya.

Tulis $\mathrm{NTIME}(t(n))$ untuk bahasa yang diputus NTM dengan panjang setiap cabang $O(t(n))$. Kelas NP adalah

```math
NP=\bigcup_{k\ge1}\mathrm{NTIME}(n^k).
```

NP berarti *nondeterministic polynomial time*, bukan *non-polynomial*. Setiap mesin deterministik merupakan kasus dengan satu pilihan, sehingga $P\subseteq NP$. Apakah inklusi ini ketat adalah persoalan terbuka.

### Verifikasi melalui sertifikat

Sertifikat adalah data yang mendukung klaim keanggotaan. Kata itu berasal dari tradisi Latin *certificare*, membuat sesuatu menjadi pasti. Kepastian di sini berasal dari relasi yang diperiksa, bukan dari kepercayaan kepada orang yang memberikan data.

Definisi yang setara: $L\in NP$ jika ada polinomial $p$ dan pemeriksa deterministik $V(x,y)$ yang bekerja dalam waktu polinomial terhadap panjang pasangan masukan, dengan

```math
x\in L\iff
\exists y\in\{0,1\}^*,\quad |y|\le p(|x|)
\quad\text{dan}\quad V(x,y)=1.
```

Penting bahwa pemeriksa tidak harus menemukan $y$. Ia hanya memeriksa $y$ yang diberikan. Untuk masukan tidak, tidak satu pun sertifikat sah boleh membuat pemeriksa menerima.

**Arah pertama.** Misalkan NTM berjalan paling lama $p(n)$ langkah di setiap cabang. Karena mesin tetap, jumlah pilihan transisi per konfigurasi dibatasi konstanta $b$. Catat indeks pilihan sebagai blok $\lceil\log_2(\max(2,b))\rceil$ bit per langkah. Sertifikat panjangnya $O(p(n))$.

Pemeriksa deterministik menyimulasikan cabang yang disebutkan sertifikat, menolak indeks yang tidak sah, dan menerima tepat bila mesin sumber mencapai keadaan menerima. Simulasi memakai waktu polinomial, karena hanya satu cabang dan penyandian model memiliki overhead polinomial. Jika NTM menerima, cabang menerima menyediakan sertifikat. Jika pemeriksa menerima, ia benar-benar menyimulasikan sebuah cabang menerima.

**Arah kedua.** Misalkan $V$ dan $p$ memenuhi definisi. NTM menebak paling banyak $p(n)$ bit, dengan pilihan berhenti menebak pada setiap panjang yang sah, lalu menjalankan $V$. Semua cabang berhenti dalam waktu polinomial. Ada cabang menerima tepat bila ada sertifikat diterima oleh $V$. Inilah pembuktian ekuivalensi dua definisi.

### Contoh sertifikat

Masalah SAT (*satisfiability*, keterpuasan) bertanya apakah rumus Boolean mempunyai penetapan nilai yang membuatnya benar. Sertifikat adalah satu nilai bit bagi tiap variabel. Nilai setiap simpul pohon rumus dapat dihitung dari nilai anaknya, sehingga waktu pemeriksaan polinomial dalam panjang rumus.

Contoh rumus:

```math
(x\lor y)\land(\neg x\lor z)\land(\neg y\lor\neg z).
```

Penetapan $x=1,y=0,z=1$ membuat ketiga klausa benar. Sertifikat tersebut cukup untuk menyimpulkan rumus berada di SAT.

Untuk masalah CLIQUE pada graf tak berarah sederhana, sertifikat adalah daftar $k$ simpul yang berbeda. Pemeriksa memastikan semua pasangan di daftar terhubung; ada $\binom{k}{2}$ pasangan. Jika $k$ diberikan biner, periksa dahulu $k\le v$ (jumlah simpul), sehingga daftar tidak perlu lebih panjang daripada ukuran graf eksplisit.

Untuk HAMPATH, sertifikat adalah urutan semua simpul tanpa pengulangan, dari awal ke akhir yang diminta jika keduanya ditentukan. Periksa tiap pasangan berurutan merupakan busur. Ini berbeda dengan masalah keterjangkauan yang mengizinkan melewati hanya sebagian simpul.

Untuk COMPOSITE (bilangan bulat positif $N$ komposit), sertifikat bisa berupa pembagi $d$ dengan $1<d<N$ dan $N\bmod d=0$. Pembagian biner sekolah memerlukan waktu polinomial dalam panjang bit, dan panjang $d$ tidak melebihi panjang $N$. Pemeriksaan tersebut berbeda dengan mencoba setiap pembagi sampai $\sqrt N$, yang bisa eksponensial dalam panjang biner. Teorema algoritme primalitas deterministik polinomial diketahui, sehingga contoh sertifikat ini tidak membuktikan COMPOSITE di luar $P$.

### Komplemen

Untuk alfabet yang telah ditetapkan, $\overline L=\Sigma^*\setminus L$. Kelas $coNP$ terdiri atas bahasa yang komplemennya ada di NP. Syarat sertifikat diterapkan pada jawaban tidak dari bahasa asal. Misalnya UNSAT adalah komplemen SAT jika pengodean tidak sah ditangani eksplisit.

Karena pemutus deterministik bisa menukar keluaran menerima dan menolak, $P$ tertutup terhadap komplemen, sehingga $P\subseteq NP\cap coNP$. Apakah $NP=coNP$ masih terbuka. Bila $P=NP$, maka $NP=coNP$; arah balik belum diketahui.

## PCO08.06 — Reduksi polinomial dan NP-completeness

### Mengubah pertanyaan tanpa mengubah jawaban

Reduksi (*reducere* dalam bahasa Latin, membawa kembali) di sini adalah pemetaan efektif dari satu persoalan keputusan ke persoalan lain.

Tuliskan $A\le_p B$ jika ada fungsi total $f$ yang dapat dihitung deterministik dalam waktu polinomial dengan

```math
x\in A\iff f(x)\in B.
```

Inilah reduksi many-one polinomial. Satu masukan menghasilkan satu masukan baru. Kedua arah ekuivalensi wajib dibuktikan; tidak cukup hanya memastikan jawaban ya tetap ya.

Jika $B\in P$, maka $A\in P$: hitung $f(x)$ kemudian jalankan pemutus untuk $B$. Karena waktu menulis $f(x)$ polinomial, panjang keluarannya polinomial. Komposisi dua batas polinomial tetap polinomial.

Jika $B\in NP$, maka $A\in NP$ juga: pemeriksa menghitung $f(x)$, kemudian memeriksa sertifikat untuk keanggotaan $f(x)$ dalam $B$. Panjang sertifikat polinomial terhadap $|f(x)|$, dan panjang itu sendiri polinomial terhadap $|x|$. Dua arah ekuivalensi reduksi memastikan pemeriksa menerima sertifikat tepat pada masukan ya.

Reduksi juga transitif. Jika $f$ dari $A$ ke $B$ dan $g$ dari $B$ ke $C$, maka $g\circ f$ memenuhi kedua arah dan waktu polinomial.

Arah tanda penting. Untuk menunjukkan bahwa $B$ paling sedikit sesulit $A$, kita mereduksi $A$ menuju $B$, bukan sebaliknya.

### Contoh reduksi 3SAT ke CLIQUE

Literal adalah variabel atau negasinya. Klausa adalah disjungsi (OR) sejumlah literal. CNF Boolean (*conjunctive normal form*) berarti konjungsi (AND) klausa. Jangan tertukar dengan CNF tata bahasa Chomsky dari bagian sebelumnya.

Bentuk 3CNF menggunakan tiga literal per klausa; kita mengizinkan pengulangan literal untuk mengisi klausa yang lebih pendek. Jika definisi lain mengharuskan tiga literal berbeda, konvensi itu memerlukan transformasi tambahan.

Dari rumus 3CNF dengan $m$ klausa, buat satu simpul bagi setiap kemunculan literal. Tidak ada sisi antara simpul pada klausa yang sama. Antara dua klausa berbeda, hubungkan dua simpul tepat bila literalnya tidak saling berlawanan. Masukkan $k=m$ pada instance CLIQUE.

Mengapa benar?

- Jika rumus dapat dipuaskan, pilih satu literal benar dari setiap klausa. Pilihan berasal dari klausa berbeda dan dua literal benar tidak saling berlawanan. Maka $m$ simpul tersebut membentuk clique.
- Jika ada clique berukuran $m$, karena tidak ada sisi di dalam satu klausa, ia memilih tepat satu simpul per klausa. Tidak ada pasangan literal berlawanan. Beri nilai benar pada semua literal yang terpilih, dan isi variabel yang belum ditentukan sesuka hati. Setiap klausa memiliki literal benar.

Contoh dua klausa:

```math
(x\lor y\lor y)\land(\neg x\lor z\lor z).
```

Pilih simpul $y$ dari klausa pertama dan $\neg x$ dari klausa kedua. Mereka terhubung. Penetapan $y=1,x=0$ memastikan kedua klausa benar tanpa menentukan $z$.

Ada $3m$ simpul dan paling banyak $\binom{3m}{2}$ sisi; konstruksi dapat memeriksa setiap pasangan secara polinomial dalam panjang rumus. Untuk rumus dengan klausa kosong, reduksi bisa langsung mengeluarkan instance tidak yang tetap. Rumus tanpa klausa benar, sehingga keluarannya dapat dipilih sebagai instance ya tetap. Pengodean tidak sah juga ditangani dengan keluaran tidak tetap.

### NP-hard dan NP-complete

Sebuah bahasa $B$ disebut NP-hard apabila setiap $A\in NP$ memenuhi $A\le_p B$. *Hard* adalah sulit relatif terhadap kelas, bukan suatu angka detik.

NP-complete (lengkap untuk NP) berarti dua kondisi:

```math
B\in NP
\quad\text{dan}\quad
\forall A\in NP:\ A\le_p B.
```

Bahasa NP-hard tidak harus berada di NP, bahkan tidak harus dapat diputuskan. NP-complete menuntut keduanya.

Jika $C$ telah diketahui NP-complete, untuk membuktikan $B$ NP-complete cukup membuktikan $B\in NP$ dan $C\le_p B$. Transitif menjamin setiap anggota NP mereduksi ke sana.

Apabila ada satu bahasa NP-complete di $P$, setiap anggota NP juga di $P$. Sebaliknya, jika $P=NP$, semua bahasa NP-complete berada di $P$. Jadi menyebut masalah NP-complete belum sama dengan membuktikan masalah itu memerlukan waktu eksponensial.

### Mengapa SAT universal bagi NP: konstruksi Cook–Levin

Teorema Cook–Levin menyatakan SAT adalah NP-complete. SAT berada di NP melalui sertifikat penetapan variabel. Bagian mendalamnya adalah reduksi dari sembarang $L\in NP$ ke SAT.

Ambil pemutus NTM tetap untuk $L$ yang mempunyai batas waktu polinomial $T(n)\ge n+1$. Gunakan mesin satu pita setelah simulasi polinomial, jika diperlukan. Kita dapat memperpanjang cabang menerima dengan transisi diam di keadaan akhir, sehingga penerimaan sebelum batas dapat direpresentasikan sebagai penerimaan tepat pada waktu $T$.

Susun tableau, yaitu tabel konfigurasi berturut-turut dari waktu 0 sampai $T$. Jumlah kolom $O(T+n)=O(T)$ mencakup seluruh sel yang bisa dijangkau, dengan penanda tepi yang cukup jauh.

Untuk memberikan konstruksi eksplisit tanpa mengandalkan dugaan bahwa setiap jendela lokal memilih transisi nondeterministik yang sama, gunakan variabel satu-pilihan:

- $X_{t,i,a}$ berarti sel $i$ pada waktu $t$ berisi simbol $a$.
- $H_{t,i,q}$ berarti kepala berada di sel $i$ dan keadaan $q$ pada waktu $t$.
- $R_{t,r}$ berarti transisi $r$ dipilih dari waktu $t$ ke $t+1$.

Untuk setiap sel dan waktu, wajib ada tepat satu simbol: disjungsi semua pilihan dan klausa yang melarang setiap pasangan berbeda. Untuk setiap baris, wajib ada tepat satu pasangan kepala-keadaan dan, sebelum baris terakhir, tepat satu transisi.

Tetapkan baris awal menurut masukan $x$. Wajibkan keadaan menerima pada baris akhir.

Konsistensi langkah dibangun dengan implikasi. Sebuah aturan $r=(q,a,q',b,d)$ menyatakan bahwa pada keadaan $q$ dan simbol $a$, mesin menulis $b$, bergerak $d\in\{-1,0,1\}$ dan masuk $q'$. Jika $R_{t,r}$ dan kepala berada di $i$, syaratkan keadaan $q$ dan simbol $a$, lalu syaratkan simbol $b$ di sel $i$ pada baris berikutnya dan posisi kepala $i+d$ dengan keadaan $q'$. Gerakan melewati batas dilarang. Untuk setiap $j\ne i$ dan simbol $c$, tambahkan implikasi bahwa bila kepala pada $i$ dan sel $j$ berisi $c$, sel $j$ tetap berisi $c$ pada baris berikutnya.

Jumlah simbol, keadaan dan aturan merupakan konstanta mesin yang dipilih. Ada $O(T^2)$ variabel sel dan kepala, serta $O(T)$ variabel pemilih aturan. Bahkan konstruksi langsung dengan larangan pasangan kepala dan implikasi setiap pasangan $i,j$ memerlukan paling banyak $O(T^3)$ kondisi dengan ukuran indeks logaritmik. Semua dapat ditulis dalam waktu polinomial.

Arah kebenaran pertama: cabang menerima menyediakan penetapan semua variabel yang memenuhi setiap kondisi. Arah kedua: penetapan yang memenuhi kondisi memberikan tepat satu konfigurasi sah per baris; syarat transisi memastikan baris berikutnya merupakan konfigurasi lanjutan legal, termasuk sel yang tidak berubah. Induksi atas waktu membuktikan bahwa baris terakhir benar-benar dicapai oleh cabang dari konfigurasi awal. Karena keadaan akhir menerima, $x\in L$.

Jadi fungsi $x\mapsto$ rumus semua kondisi tableau adalah reduksi polinomial. Kita tidak perlu mencari cabang menerima untuk menuliskan rumus; rumus itu sendiri menanyakan apakah cabang menerima ada.

Catatan MIT menyajikan versi kompak melalui jendela $2\times3$ dengan alfabet yang menyandikan kepala dan keadaan. Versi di sini memakai pilihan transisi global untuk membuat konsistensi nondeterminisme eksplisit. Dua pendekatan sama-sama polinomial; kita tidak mengklaim konstanta atau orde minimum.

### Dari SAT ke 3SAT

Mengembangkan rumus Boolean sembarang dengan hukum distributif ke CNF langsung bisa memperbesar ukuran secara eksponensial. Sebagai gantinya, masukkan variabel baru untuk nilai setiap simpul internal rumus.

Untuk $z\leftrightarrow (a\land b)$ gunakan

```math
(\neg z\lor a)\land(\neg z\lor b)
\land(z\lor\neg a\lor\neg b).
```

Untuk $z\leftrightarrow(a\lor b)$ gunakan

```math
(z\lor\neg a)\land(z\lor\neg b)
\land(\neg z\lor a\lor b).
```

Untuk $z\leftrightarrow\neg a$ gunakan

```math
(\neg z\lor\neg a)\land(z\lor a).
```

Tambahkan klausa yang mewajibkan variabel akar benar. Klausa satu atau dua literal diisi dengan mengulang literal. Untuk rumus dengan $g$ simpul internal, dihasilkan $O(g)$ klausa dan variabel tambahan. Setiap penetapan pada rumus lama dapat diperluas dengan nilai sesungguhnya setiap simpul; sebaliknya klausa memaksa nilai simpul konsisten dari daun ke akar. Jadi rumus baru dapat dipuaskan tepat bila rumus lama dapat dipuaskan.

Ini preservasi keterpuasan, bukan persamaan fungsi pada himpunan semua penetapan variabel baru.

Dengan Cook–Levin, SAT mereduksi ke 3SAT, dan 3SAT berada di NP, maka 3SAT NP-complete. Reduksi yang tadi dibuktikan memberi CLIQUE NP-complete. Hasil NP-complete untuk HAMPATH berarah dapat dibuktikan dengan merancang jalur pilihan nilai variabel dan simpul klausa yang hanya dapat dikunjungi melalui literal yang diaktifkan. Itu membutuhkan pembuktian bahwa tidak ada detour ilegal; mengubah busur menjadi garis tak berarah begitu saja tidak membuktikan hasilnya. Konstruksi lengkap gadget HAMPATH tidak diperlukan untuk reduksi CLIQUE yang telah kita buktikan.

## PCO08.07 — Kompleksitas ruang dan hitungan konfigurasi

### Menghitung yang tersimpan

Pada model satu pita dengan panjang masukan $n$, gunakan batas ruang $s(n)\ge n+1$ bagi jumlah sel yang dikunjungi. Pada model pita masukan baca-saja, ruang bisa lebih kecil; untuk model itu jumlah posisi kepala masukan tetap perlu dimasukkan pada hitungan konfigurasi. Kita memakai model satu pita di pembuktian utama agar syaratnya jelas.

```math
\begin{aligned}
\mathrm{SPACE}(s(n))&=\{L:\text{pemutus DTM memakai }O(s(n))\text{ sel}\},\\
\mathrm{NSPACE}(s(n))&=\{L:\text{pemutus NTM memakai }O(s(n))\text{ sel per cabang}\}.
\end{aligned}
```

Pada definisi ini semua cabang NTM berhenti. Kita juga akan melihat mengapa pencarian keterjangkauan dapat memutuskan keberadaan cabang menerima bahkan jika ada cabang siklik pada graf terbatas.

Konfigurasi memuat keadaan, seluruh isi daerah pita yang relevan, dan posisi kepala. Jika terdapat $q$ keadaan, $d$ simbol pita dan $S$ sel yang mungkin dipakai, jumlah konfigurasi paling banyak

```math
C=qS d^S.
```

Untuk pita dua arah, pilih daerah tetap yang memuat semua posisi yang dapat dikunjungi menggunakan batas ruang, misalnya panjang $O(s(n))$ mengelilingi awal. Karena kepala hanya bergerak satu sel, mencapai sel jauh mengharuskan melewati sel perantara. Ambil $S=O(s(n))$. Maka

```math
\log_2 C=\log_2 q+\log_2 S+S\log_2 d=O(s(n)).
```

Contoh: jika mesin memiliki lima keadaan, tiga simbol, dan tepat daerah representasi sepanjang empat sel, batas hitungan adalah $5\cdot4\cdot3^4=1620$ konfigurasi. Itu batas atas kombinatorial; sebagian mungkin tak pernah dicapai.

### Menghubungkan ruang dengan waktu

Pemutus deterministik yang kembali ke konfigurasi yang sama akan menjalani kelanjutan sama. Jika konfigurasi itu sebelum berhenti, pengulangan membuat siklus tak berakhir. Karena pemutus wajib berhenti, ia tidak boleh mengulang konfigurasi nonakhir.

Maka waktu paling banyak jumlah konfigurasi, yakni $2^{O(s(n))}$ pada model ini.

Sebaliknya, mesin waktu $t(n)$ tidak dapat mengunjungi lebih dari $O(n+t(n))$ sel. Bila $t(n)\ge n$, ruang paling banyak $O(t(n))$.

Definisikan

```math
\begin{aligned}
PSPACE&=\bigcup_{k\ge1}\mathrm{SPACE}(n^k),\\
NPSPACE&=\bigcup_{k\ge1}\mathrm{NSPACE}(n^k),\\
EXP&=\bigcup_{k\ge1}\mathrm{TIME}(2^{n^k}).
\end{aligned}
```

Dari pembatasan ruang-waktu tadi, $P\subseteq PSPACE\subseteq EXP$.

Untuk $NP\subseteq PSPACE$, jalankan pemeriksa NP pada setiap sertifikat secara berurutan, simpan hanya satu sertifikat dan ruang pemeriksa. Jumlah sertifikat mungkin eksponensial, tetapi panjang masing-masing polinomial. Dengan penghitung polinomial, pencarian seluruhnya memakai ruang polinomial. Karena PSPACE deterministik tertutup terhadap komplemen, $coNP\subseteq PSPACE$ juga.

## PCO08.08 — Savitch, PSPACE dan TQBF

### Graf konfigurasi dan titik tengah

Dalam graf berarah, kita ingin menguji lintasan dari $u$ ke $v$ dengan panjang paling banyak $2^k$. Definisikan $R_k(u,v)$ sebagai kebenaran pernyataan tersebut.

Basis $R_0$ benar jika $u=v$ atau ada satu busur $u\to v$.

Untuk $k>0$:

```math
R_k(u,v)\iff
\exists m:\ R_{k-1}(u,m)\land R_{k-1}(m,v).
```

Arah kanan ke kiri: gabungkan dua lintasan, masing-masing paling panjang $2^{k-1}$. Arah kiri ke kanan: ambil simpul pada titik tengah atau ujung lintasan jika lintasan lebih pendek. Dua bagian panjangnya tidak lebih dari $2^{k-1}$.

Contoh graf rantai $a\to b\to c\to d\to e$: $R_2(a,e)$ benar karena pilih $m=c$, kemudian $R_1(a,c)$ dan $R_1(c,e)$ benar. Untuk $R_1(a,e)$, tidak ada titik tengah yang memenuhi kedua batas dua bagian panjang satu.

Rekursi deterministik mencoba setiap $m$ secara berurutan. Simpan $u,v,m,k$ pada tingkat aktif, uji bagian kiri, lalu hanya jika berhasil uji bagian kanan. Ruang dari pemanggilan kiri sudah boleh digunakan kembali oleh pemanggilan kanan. Jangan membangun pohon lengkap di memori.

### Contoh graf kata yang tidak dituliskan seluruhnya

Misalkan sebuah DFA menentukan himpunan kata yang sah. Dua kata sah dengan panjang sama terhubung jika berbeda tepat satu simbol. Pertanyaan: dapatkah kata awal diubah menjadi kata akhir melalui serangkaian perubahan tunggal dengan setiap kata perantara tetap sah?

Ambil alfabet biner dan DFA yang menerima tepat semua kata panjang tiga yang memiliki paling banyak satu angka 1. Dari $100$ ke $010$ terdapat rantai $100\to000\to010$, tetapi $100\to110\to010$ tidak sah karena $110$ memiliki dua angka 1. Untuk panjang $m$ umum terdapat paling banyak $2^m$ kata kandidat. Algoritme nondeterministik bisa menyimpan satu kata aktif dan penghitung $O(m)$ bit, menebak perubahan sah, memeriksa DFA, dan berhenti setelah batas $2^m$ langkah. Rekursi titik tengah memberikan pemutus deterministik ruang kuadrat terhadap panjang representasi konfigurasi. Tidak perlu menyimpan seluruh graf kata.

### Teorema Savitch

Untuk fungsi ruang $s(n)\ge n$ yang dapat disediakan/dihitung dalam ruang $O(s(n))$, teorema Savitch memberi

```math
\mathrm{NSPACE}(s(n))
\subseteq\mathrm{SPACE}(s(n)^2).
```

Berikut pembuktian dengan model daerah pita yang dibatasi seperti bagian sebelumnya. Ambil NTM yang memakai $O(s(n))$ ruang. Konfigurasi dapat direpresentasikan dengan $B=O(s(n))$ bit. Graf konfigurasinya mempunyai paling banyak $2^B$ simpul. Kita tidak membangun graf itu secara eksplisit. Dari dua string konfigurasi, kita dapat memeriksa pengodean valid dan hubungan satu transisi dengan ruang $O(s(n))$.

Jika ada cabang menerima, ada lintasan menerima tanpa konfigurasi berulang: hapus bagian di antara dua kemunculan konfigurasi sama, karena transisi lanjutan tetap sah. Lintasan sederhana panjangnya kurang dari jumlah simpul.

Enumerasikan setiap konfigurasi menerima yang valid (atau normalisasikan mesin agar hanya punya konfigurasi menerima tunggal). Untuk tiap kandidat $v$ uji $R_B(c_{\text{awal}},v)$. Enumerasi titik tengah dan tujuan dilakukan dengan pencacah $B$ bit, bukan menyimpan $2^B$ string.

Setiap tingkat rekursi menyimpan beberapa konfigurasi $O(B)$ bit dan indeks tingkat, total $O(B)$. Kedalaman $B+1$. Produk memberi $O(B^2)=O(s(n)^2)$ ruang. Seluruh enumerasi berhingga dan kedalaman menurun, jadi pemutus selalu berhenti, bahkan jika graf mengandung siklus.

Diperoleh Savitch. Nondeterminisme tidak menambah kelas ruang polinomial:

```math
PSPACE=NPSPACE.
```

Inklusi satu arah karena mesin deterministik adalah kasus khusus mesin nondeterministik. Arah lain memakai Savitch pada masing-masing batas polinomial. Untuk bentuk lebih umum $s(n)\ge\log n$ dengan pita masukan baca-saja, kepala masukan perlu dikodekan dan syarat ketersediaan batas ruang tetap diperhatikan.

### Formula Boolean berkuantor

QBF (*quantified Boolean formula*) mengikat variabel Boolean dengan $\exists$ dan $\forall$. TQBF adalah bahasa formula tertutup yang benar. Kuantor eksistensial memilih satu nilai; universal mewajibkan kedua nilai.

Contoh:

```math
\forall x\,\exists y:\ (x\lor y)\land(\neg x\lor\neg y).
```

Jika $x=0$, pilih $y=1$; jika $x=1$, pilih $y=0$. Rumus benar. Tukar urutannya menjadi $\exists y\,\forall x$ dan tidak ada satu $y$ yang benar bagi kedua pilihan $x$.

Evaluasi rekursif menyimpan satu penetapan aktif. Untuk $\exists$, cukup satu cabang benar; untuk $\forall$, kedua cabang harus benar. Kedua cabang dapat diuji berurutan. Dengan kedalaman paling banyak panjang rumus $m$, simpan indeks dan nilai variabel serta posisi evaluasi menggunakan ruang polinomial. Waktu bisa eksponensial karena mencoba seluruh penetapan. Maka TQBF berada di PSPACE.

### TQBF lengkap untuk PSPACE

Untuk setiap bahasa $L$ dalam PSPACE, pilih pemutus ruang polinomial. Dari bagian sebelumnya setiap konfigurasi dapat dikodekan $B$ bit dengan $B$ polinomial dalam panjang masukan. Kita ingin menuliskan rumus yang menyatakan lintasan dari konfigurasi awal menuju konfigurasi menerima dalam paling banyak $2^B$ langkah.

Jika kita menerjemahkan rekursi titik tengah langsung menjadi $\exists m(R_{k-1}(u,m)\land R_{k-1}(m,v))$, ukuran teks rumus berlipat dua di setiap tingkat. Itu bisa eksponensial dalam $B$.

Gunakan kuantor universal untuk berbagi satu salinan subrumus. Variabel $u,v,m,a,b$ di sini adalah vektor masing-masing $B$ bit; masing-masing kuantor vektor adalah singkatan dari $B$ kuantor Boolean. Definisikan rumus:

```math
\begin{aligned}
F_0(u,v)&=\operatorname{Valid}(u)\land
\operatorname{Valid}(v)\land
(u=v\lor\operatorname{Step}(u,v)),\\
F_k(u,v)&=\exists m\,\forall a\,\forall b:\\
&\quad[((a=u\land b=m)\lor(a=m\land b=v))\\
&\qquad\Longrightarrow F_{k-1}(a,b)].
\end{aligned}
```

Gunakan variabel segar pada tiap tingkat agar tidak terjadi penangkapan variabel. Kesamaan vektor adalah konjungsi kesamaan bit. Predikat validitas dan satu transisi dapat ditulis polinomial dengan menyatakan tepat satu kepala, simbol dan keadaan legal serta perubahan yang diperbolehkan, seperti pada tableau.

Rumus $F_k$ benar tepat bila ada titik tengah $m$ sehingga kedua pasangan $(u,m)$ dan $(m,v)$ memenuhi $F_{k-1}$. Universal menguji seluruh $(a,b)$, tetapi implikasi hanya memaksa pasangan yang cocok dengan salah satu dari dua bagian. Jika pasangan kebetulan sama, satu kondisi cukup untuk keduanya.

Setiap tingkat menambah $O(B)$ simbol logis selain penamaan indeks, dan hanya satu salinan subrumus. Setelah $B$ tingkat, ukuran masih polinomial. Tambahkan kuantor $\exists v$ disertai predikat keadaan menerima dan $F_B(c_{\text{awal}},v)$. Rumus tertutup ini benar tepat bila pemutus menerima masukan.

Konstruksi dapat dituliskan deterministik dalam waktu polinomial. Jika definisi TQBF mensyaratkan bentuk preneks (semua kuantor di depan), ganti nama variabel terikat dan pindahkan kuantor ke depan dengan hukum logis yang sah ketika variabel tidak bebas pada bagian lain; tidak perlu menggandakan subrumus.

Maka $L\le_p TQBF$ bagi setiap $L\in PSPACE$, sehingga TQBF PSPACE-complete. Kita menggunakan reduksi waktu polinomial, bukan reduksi ruang polinomial yang bisa saja sudah menyelesaikan masalah asal.

Konsekuensi: jika TQBF berada di $P$, maka $P=PSPACE$. Jika TQBF berada di NP, maka $NP=PSPACE=coNP$ (karena PSPACE tertutup terhadap komplemen), tetapi dari itu saja belum mengikuti $P=NP$.

## PCO08.09 — Batas bawah, masalah terbuka dan audit model biaya

### Apa yang sebenarnya berhasil dibuktikan?

Batas bawah algoritme tertentu adalah pernyataan bahwa algoritme itu memerlukan biaya tertentu pada sebagian masukan atau pada kasus terburuk. Batas bawah masalah mengharuskan pembuktian terhadap setiap algoritme pada model yang ditetapkan.

Contoh batas bawah pada model perbandingan: mengurutkan $n$ kunci berbeda menggunakan hanya perbandingan dua hasil. Setiap daun pohon keputusan harus membedakan permutasi urutan yang berbeda. Ada $n!$ urutan mungkin. Pohon biner kedalaman $h$ memiliki paling banyak $2^h$ daun, sehingga

```math
h\ge\log_2(n!).
```

Untuk $n\ge2$, paling sedikit $\lfloor n/2\rfloor$ faktor dalam $n!$ bernilai paling sedikit $n/2$. Maka

```math
\log_2(n!)\ge
\lfloor n/2\rfloor\log_2(n/2)\in\Omega(n\log n).
```

Ini membuktikan batas bawah perbandingan terburuk untuk pengurutan kunci berbeda, bukan batas untuk setiap model pengurutan bilangan dengan struktur khusus. Model yang boleh memeriksa digit langsung tidak memenuhi pembatasan pohon perbandingan dua hasil.

### Klaim bersyarat dan terbuka

Hubungan yang telah kita buktikan mencakup

```math
P\subseteq NP\subseteq PSPACE=NPSPACE\subseteq EXP,
\qquad P\subseteq coNP\subseteq PSPACE.
```

Tanda inklusi tidak menyatakan bahwa semua pasangan tersebut berbeda. Pertanyaan $P=NP$, $NP=coNP$, dan $P=PSPACE$ belum dijawab. Kita tidak menganggap contoh SAT, CLIQUE atau TQBF sebagai bukti perpisahan.

Ada pula teorema hierarki waktu dan ruang yang memisahkan beberapa kelas dengan menggunakan diagonalisasi berbatas sumber daya. Misalnya $P$ benar-benar terkandung dalam $EXP$ menurut teorema hierarki waktu deterministik. Pembuktian hierarki umum (lihat Lecture 21, pp. 7–11) memerlukan konstruksi batas waktu dan simulasi universal; hasil ini kita nyatakan sebagai konteks, bukan menganggap contoh pengurutan telah membuktikannya.

### Audit pernyataan biaya

Sebelum menerima sebuah klaim, tuliskan:

1. Objeknya: bahasa keputusan atau prosedur tertentu? Apakah kasus input tidak sah diurus?
2. Representasi: panjang bit, jumlah simpul eksplisit, atau nilai angka?
3. Model: operasi apa berbiaya satu? Apakah akses memori, panjang kata, penulisan keluaran dihitung?
4. Jenis batas: terburuk, terbaik, harapan, batas atas atau bawah?
5. Bukti: algoritme dan invarian, atau kuantor yang berlaku untuk semua algoritme?
6. Jika memakai reduksi: cek arah, dua arah ekuivalensi, panjang keluaran dan waktu menghitung.
7. Jika memakai sertifikat: cek panjang polinomial, waktu pemeriksa dan penolakan semua sertifikat pada masukan tidak.
8. Jika menganalisis ruang rekursif: cek apakah memori cabang dibebaskan, berapa kedalaman dan ukuran setiap tingkat.

Ukuran praktis seperti waktu rata-rata, latensi ekor dan pemakaian memori nyata tetap penting dalam rekayasa, tetapi bukan definisi kelas P atau NP. Kelas kompleksitas menjelaskan pertumbuhan dalam model, sedangkan pengukuran nyata menjelaskan suatu implementasi, perangkat dan pola masukan.

## Kredit dan batas sumber

Michael Sipser, MIT OpenCourseWare, 18.404J Theory of Computation, Fall 2020:

- [Lecture 14](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/45e2fd621349cfd7c9faf93a6ba134a3_MIT18_404f20_lec14.pdf), PDF pp. 3–6, 11–12: NP, sertifikat, SAT dan reduksi polinomial.
- [Lecture 15](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/c1aca7046a69c913721e5eb910a5fb21_MIT18_404f20_lec15.pdf), pp. 2–8: 3SAT, CLIQUE, kelengkapan NP dan konteks gadget HAMPATH berarah.
- [Lecture 16](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/8212b19fc5a34f500ca6acf03a3a7d74_MIT18_404f20_lec16.pdf), pp. 3–9: tableau Cook–Levin dan transformasi SAT ke 3SAT. Konstruksi di bab ini memilih pengodean eksplisit aturan global, bukan menyalin jendela sumber.
- [Lecture 17](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/9b025394d997750b3cd765c7a074881f_MIT18_404f20_lec17.pdf), pp. 2–9: ruang, hitungan konfigurasi, QBF dan pencarian titik tengah.
- [Lecture 18](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/88f789664d3236a64481714fc911d119_MIT18_404f20_lec18.pdf), pp. 2–9: Savitch dan kelengkapan TQBF dengan kuantor universal.
- [Lecture 21](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/985c567f01d3ad47d737c3b33eb678ea_MIT18_404f20_lec21.pdf), pp. 7–11: konteks teorema hierarki ruang dan waktu.
- [Lecture 12](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/7278be637b3ba371d16c9dd574705e23_MIT18_404f20_lec12.pdf), pp. 2–11: konteks model dan biaya.

Seluruh contoh dan latihan disusun baru. Pembahasan gadget HAMPATH dan hierarki umum hanya konteks teorema, bukan klaim pembuktian lengkap. Ukuran sumber daya dan bukti reduksi di atas memberi fondasi sebelum mempelajari komputasi probabilistik, paralel dan kuantum.

## Latihan bertingkat

### Nondeterminisme dan sertifikat

1. Sebuah NTM memiliki tiga cabang menolak, dua menerima. Apa keputusan mesin?
2. Jika semua cabang menolak dan berhenti, apa keputusan mesin?
3. Satu cabang menerima dalam dua langkah, cabang lain tak berhenti. Apakah mesin tersebut memenuhi definisi pemutus NTIME polinomial?
4. Mesin punya paling banyak lima pilihan per langkah dan berjalan 20 langkah. Berapa bit cukup untuk menyandikan urutan pilihan?
5. Jelaskan mengapa sertifikat yang panjangnya $2^n$ bit tidak membuktikan keanggotaan NP dengan definisi sertifikat.
6. Periksa apakah $(x,y,z)=(0,1,1)$ memenuhi $(x\lor y)\land(\neg y\lor z)$.
7. Apakah $(x,y)=(1,1)$ memenuhi $(x\lor y)\land(\neg x\lor\neg y)$?
8. Tuliskan sertifikat untuk komposit 143.
9. Pada graf tak berarah dengan sisi $12,13,23,34$, apakah $\{1,2,3\}$ sertifikat clique berukuran tiga?
10. Apakah $\{1,3,4\}$ sertifikat clique berukuran tiga pada graf soal 9?
11. Graf berarah memiliki busur $p\to r,r\to s,s\to q$. Berikan sertifikat lintasan Hamilton dari $p$ ke $q$.
12. Buktikan $P\subseteq coNP$ tanpa mengasumsikan $P=NP$.
13. Jika $L\in NP$, apakah $\overline L$ otomatis di NP? Beri pernyataan yang selalu benar.

### Reduksi

14. Jika $f$ adalah reduksi dari $A$ ke $B$ dan $f(x)\notin B$, apa yang diketahui tentang $x$?
15. Jika $A\le_p B$ dan $A\in P$, apakah otomatis $B\in P$?
16. Jika $A\le_p B$ dan $B\in P$, buktikan $A\in P$.
17. Fungsi reduksi membutuhkan paling banyak $n^3$ langkah dan keluaran paling banyak $n^3$ simbol. Pemutus target membutuhkan paling banyak $m^2$ langkah pada panjang $m$. Beri batas total.
18. Dua reduksi berurutan menghasilkan panjang paling banyak $n^2$ lalu $m^4$. Beri batas panjang akhir.
19. Buat graf reduksi 3SAT untuk $(x\lor x\lor y)\land(\neg x\lor z\lor z)$. Berapa simpul?
20. Berapa sisi graf soal 19, jika setiap kemunculan dihitung terpisah?
21. Berikan satu clique dua simpul pada graf soal 19 dan penetapan yang bersesuaian.
22. Mengapa clique empat simpul pada graf yang berasal dari tiga klausa mustahil?
23. Dalam pembuktian $B$ NP-complete dari SAT, apa arah reduksi yang diperlukan? Apa syarat selain arah tersebut?
24. Jika bahasa NP-hard diketahui berada di $P$, apa akibatnya?
25. Apakah setiap bahasa NP-hard juga NP-complete? Jelaskan syarat yang kurang.
26. Untuk variabel $u\leftrightarrow (p\land q)$, tuliskan tiga klausa penyandinya.
27. Untuk $u\leftrightarrow\neg p$, apakah $(p,u)=(1,1)$ memenuhi klausa penyandi?
28. Ubah $u\leftrightarrow(p\lor q)$ menjadi tiga klausa CNF dengan panjang paling banyak tiga.
29. Ubah klausa $(a\lor\neg b)$ menjadi klausa tiga literal menggunakan konvensi pengulangan.
30. Jelaskan mengapa tableau Cook–Levin tidak perlu menyimulasikan semua cabang untuk menulis rumusnya.
31. Mengapa kondisi "tepat satu kepala pada setiap baris" berbeda dari "paling sedikit satu kepala"?
32. Jika tabel sejarah komputasi memiliki $T+1$ baris dan $4T+2$ kolom, berapa laju jumlah sel?

### Ruang dan Savitch

33. Mesin mempunyai tujuh keadaan, dua simbol, lima posisi kepala dan lima sel representasi. Hitung batas jumlah konfigurasi.
34. Ulangi dengan empat keadaan, tiga simbol, tiga posisi kepala dan tiga sel representasi.
35. Jika pemutus deterministik mengulang konfigurasi nonakhir, jelaskan sebab kontradiksi.
36. Jika $s(n)=n^2$, apa batas waktu yang dijamin melalui hitungan konfigurasi?
37. Mengapa enumerasi $2^{n^2}$ sertifikat panjang $n^2$ tidak selalu memerlukan ruang eksponensial?
38. Jika pemutus waktu memerlukan $O(n^4)$ langkah, beri batas ruang dari hubungan waktu–ruang.
39. Berapa panjang maksimal lintasan sederhana pada graf dengan 100 simpul?
40. Pada rantai $1\to2\to3\to4$, apakah $R_1(1,4)$ benar?
41. Pada graf soal 40, apakah $R_2(1,4)$ benar? Berikan titik tengah.
42. Pada graf yang tidak punya busur, apakah $R_k(u,u)$ benar untuk semua $k\ge0$?
43. Jika konfigurasi dikodekan 30 bit, berapa batas jumlah kandidat?
44. Jika $B=30$, berapa tingkat rekursi $R_B$ termasuk basis?
45. Jika biaya penyimpanan setiap tingkat $4B$ bit, berapa batas bit tumpukan untuk soal 44?
46. Jika mesin nondeterministik memakai ruang $O(n^3)$, apa batas ruang deterministik melalui Savitch?
47. Jelaskan mengapa menyimpan semua titik tengah sekaligus merusak pembuktian batas ruang Savitch.
48. Dari Savitch dan inklusi trivially deterministik, buktikan $PSPACE=NPSPACE$.

### QBF dan audit klaim

49. Tentukan nilai $\exists x\,\forall y:(x\lor y)$.
50. Tentukan nilai $\forall x\,\exists y:(x\land y)$.
51. Tentukan nilai $\forall x\,\exists y:(x\leftrightarrow y)$.
52. Tukarkan urutan kuantor pada soal 51. Tentukan hasilnya.
53. Dalam rumus titik tengah $F_k$, mengapa pasangan vektor yang bukan $(u,m)$ atau $(m,v)$ tidak memberi syarat tambahan?
54. Jika TQBF ada di NP, apa yang dapat disimpulkan tentang NP, coNP dan PSPACE? Apakah P otomatis sama dengan NP?
55. Untuk pengurutan empat kunci berbeda dengan perbandingan ya/tidak, berapa minimal kedalaman pohon keputusan berdasarkan jumlah daun?

## Evaluasi mandiri

Gunakan empat poin per soal; target 32/40. Jawaban yang hanya menebak nama kelas belum cukup.

E1. Pemeriksa menerima pasangan $(x,y)$ dalam waktu $O((|x|+|y|)^3)$, dan untuk masukan ya ada sertifikat panjang paling banyak $2n^2$. Bangun pemutus nondeterministik polinomial dan beri batas waktu pengujian sertifikat.

E2. Tunjukkan dengan dua arah bahwa 3SAT mereduksi ke CLIQUE. Pakai contoh $(a\lor b\lor c)\land(\neg a\lor b\lor d)\land(\neg b\lor c\lor d)$ dan beri tiga simpul clique yang sah.

E3. Jika $L\in NP$ mempunyai mesin satu pita berbatas waktu $n^4+n+1$, jelaskan ukuran tableau dan empat jenis konsistensi yang harus dikodekan. Apakah reduksi membutuhkan pencarian cabang menerima?

E4. Ubah rumus $(a\land\neg b)\lor c$ menjadi rumus CNF lebar paling banyak tiga menggunakan variabel internal. Buktikan ekuivalensi keterpuasan dengan satu argumen per arah.

E5. Bahasa $C$ NP-complete, $C\le_p D$, $D\in NP$ dan $D\le_p E$ dengan $E\in P$. Tentukan sifat $D$ dan akibat terhadap P versus NP.

E6. Mesin menggunakan daerah $S=2n+4$ sel, enam keadaan, alfabet empat simbol. Beri rumus jumlah konfigurasi maksimum dan batas waktu pemutus deterministik. Jelaskan kapan argumen waktu tersebut gagal.

E7. Graf konfigurasi memiliki paling banyak $2^B$ simpul, label $B$ bit. Buktikan rumus rekursif titik tengah dengan basis, dua arah langkah induksi, serta analisis ruang. Mengapa ini tidak membuktikan waktu polinomial?

E8. Tentukan nilai $\forall x\,\exists y\,\forall z:((x\leftrightarrow y)\lor z)$ dengan memeriksa strategi pilihan. Jelaskan penggunaan ruang rekursi.

E9. Jelaskan mengapa ekspansi rekursi titik tengah biasa sebagai rumus Boolean dapat eksponensial, dan bagaimana kuantor universal di $F_k$ menghasilkan hanya satu salinan. Jika setiap tingkat menambah 40 token dan ada 25 tingkat, berapa tambahan token (abaikan nama variabel)?

E10. Perusahaan mengklaim pengurutan semua data pasti butuh $n\log n$ operasi apa pun; implementasinya sendiri memerlukan 20 mikrodetik untuk 100 elemen, dan karena itu membuktikan P berbeda dari NP. Pisahkan klaim matematika yang benar, batas model dan pengukuran empiris.

## Kunci latihan

### Nondeterminisme dan sertifikat

1. Menerima, karena sedikitnya satu cabang menerima.
2. Menolak.
3. Tidak. Meskipun semantik penerimaan eksistensial mengenali masukan itu, pemutus berbatas waktu mengharuskan semua cabang berhenti.
4. $\lceil\log_2 5\rceil=3$ bit per pilihan; 60 bit cukup. Kode tak sah ditolak.
5. Panjang itu tidak terikat polinomial dalam $n$. Bisa saja ada sertifikat lain yang pendek, tetapi klaim tersebut belum menunjukkan keberadaannya.
6. Ya; klausa pertama benar melalui $y=1$, klausa kedua melalui $z=1$.
7. Tidak; klausa kedua bernilai nol.
8. $d=11$; $143=11\cdot13$, $1<11<143$.
9. Ya, semua pasangan $12,13,23$ merupakan sisi.
10. Tidak; sisi $14$ tidak ada.
11. Urutan $(p,r,s,q)$; tiap simpul sekali dan semua busur tersedia.
12. Untuk $L\in P$, tukar keluaran pemutus deterministik sehingga $\overline L\in P\subseteq NP$. Maka $L\in coNP$.
13. Tidak diketahui secara umum. Selalu benar bahwa $\overline L\in coNP$.

### Reduksi

14. $x\notin A$ dari ekuivalensi definisi.
15. Tidak; reduksi hanya memberi cara menyelesaikan $A$ bila $B$ dapat diselesaikan.
16. Jalankan $f$ lalu pemutus $B$. Jawaban sama dengan pertanyaan keanggotaan $A$; panjang $f(x)$ polinomial dan komposisi waktunya polinomial.
17. $n^3+(n^3)^2=n^3+n^6\in O(n^6)$.
18. $(n^2)^4=n^8$.
19. Enam simpul, satu bagi setiap kemunculan.
20. Ada sembilan pasangan lintas klausa. Dua kemunculan $x$ berlawanan dengan satu $\neg x$, sehingga tujuh sisi.
21. Misalnya pilih literal $y$ dari klausa pertama dan $\neg x$ dari klausa kedua. Ambil $y=1,x=0$; $z$ bebas.
22. Setiap clique paling banyak satu simpul dari setiap klausa. Tiga klausa berarti paling banyak tiga simpul.
23. $SAT\le_p B$, dan $B\in NP$. SAT telah terbukti NP-complete.
24. $P=NP$, sebab semua anggota NP mereduksi ke bahasa tersebut.
25. Tidak. Masih harus membuktikan bahwa bahasa itu berada di NP.
26. $(\neg u\lor p)\land(\neg u\lor q)\land(u\lor\neg p\lor\neg q)$.
27. Tidak; klausa $\neg u\lor\neg p$ salah.
28. $(u\lor\neg p)\land(u\lor\neg q)\land(\neg u\lor p\lor q)$.
29. Misalnya $(a\lor\neg b\lor\neg b)$, setara secara logis.
30. Rumus menyediakan variabel untuk konfigurasi dan pilihan transisi serta memaksa konsistensi. Menulis syarat lokal/global tidak mengharuskan menentukan nilai yang memenuhi syarat. Keberadaan nilai merupakan pertanyaan SAT.
31. "Tepat satu" juga melarang dua atau lebih kepala. Jika hanya minimal satu, tabel dapat menyandikan beberapa kepala dalam baris yang bukan konfigurasi mesin yang dimodelkan.
32. $(T+1)(4T+2)=4T^2+6T+2\in\Theta(T^2)$.

### Ruang dan Savitch

33. $7\cdot5\cdot2^5=1120$.
34. $4\cdot3\cdot3^3=324$.
35. Determinisme memberikan kelanjutan sama dari konfigurasi sama. Siklus akan berulang tanpa berhenti, melawan definisi pemutus.
36. $2^{O(n^2)}$ langkah, karena log jumlah konfigurasi $O(n^2)$.
37. Satu sertifikat dan pencacah sepanjang $n^2$ dapat dipakai kembali. Jika pemeriksa memakai ruang polinomial, total ruang polinomial; waktu enumerasi dapat eksponensial.
38. $O(n^4)$, sebab satu langkah hanya dapat mencapai paling banyak sejumlah konstan sel baru.
39. Paling banyak 99 busur.
40. Salah, lintasan terpendek panjang tiga sedangkan $2^1=2$.
41. Benar, pilih $m=3$: panjang bagian pertama dua dan kedua satu, masing-masing paling banyak dua.
42. Ya, lintasan panjang nol diizinkan.
43. $2^{30}=1073741824$ string kandidat; mungkin sebagian tidak valid.
44. 31 tingkat, dari $R_{30}$ sampai $R_0$.
45. $4\cdot30\cdot31=3720$ bit.
46. $O(n^6)$.
47. Terdapat sampai $2^B$ kandidat, sehingga menyimpan semuanya dapat memerlukan $B2^B$ bit. Enumerasi satu per satu memerlukan pencacah $O(B)$ bit pada setiap tingkat.
48. $PSPACE\subseteq NPSPACE$ karena deterministik kasus khusus NTM. Jika $L\in NPSPACE$, ada batas $O(n^k)$ untuk suatu $k$; Savitch memberi $O(n^{2k})$, jadi $L\in PSPACE$.

### QBF dan audit klaim

49. Benar; pilih $x=1$, sehingga disjungsi benar untuk semua $y$.
50. Salah; pada $x=0$ tidak ada $y$ yang membuat konjungsi benar.
51. Benar; setelah mengetahui $x$, pilih $y=x$.
52. $\exists y\,\forall x:(x\leftrightarrow y)$ salah: untuk setiap $y$, ambil $x=1-y$.
53. Anteseden implikasi salah untuk pasangan tersebut; implikasi benar otomatis, sehingga hanya dua pasangan yang relevan dipaksa memenuhi subrumus.
54. $PSPACE\subseteq NP$ melalui reduksi ke TQBF dan penutupan NP terhadap reduksi polinomial; inklusi balik sudah diketahui. Karena PSPACE tertutup komplemen, $NP=coNP=PSPACE$. Tidak otomatis $P=NP$.
55. $4!=24$ daun diperlukan. Karena $2^4=16<24\le32=2^5$, kedalaman paling sedikit lima perbandingan.

## Kunci evaluasi

E1. NTM menebak panjang dan paling banyak $2n^2$ bit, lalu menjalankan pemeriksa pada pasangan itu. Waktu verifikasi $O((n+2n^2)^3)=O(n^6)$; menebak dan memberi pengodean pasangan dapat dilakukan polinomial. Cabang menerima ada tepat bila sertifikat sah ada. Semua cabang berhenti. Jadi bahasanya berada di NP.

E2. Buat satu simpul per kemunculan literal, hubungkan hanya lintas klausa dan bukan pasangan literal saling berlawanan. Dari penetapan yang memenuhi rumus, pilih satu literal benar per klausa; menghasilkan clique tiga simpul. Dari clique tiga simpul, tepat satu berasal dari tiap klausa dan tidak ada kontradiksi nilai, sehingga dapat diperluas menjadi penetapan yang memenuhi rumus. Contoh pilih $b$ dari klausa pertama, $b$ dari kedua, dan $c$ dari ketiga. Ketiga simpul berbeda, kompatibel, dan dihubungkan semua. Penetapan $b=c=1$ memenuhi ketiga klausa. Jumlah simpul dan pemeriksaan pasangan polinomial.

E3. Ambil $T=n^4+n+1\in\Theta(n^4)$; tableau mempunyai $T+1$ baris dan $O(T)$ kolom, jadi $O(n^8)$ sel. Kodekan konsistensi setiap sel dan satu kepala per baris, konfigurasi awal, satu transisi sah beserta sel yang tidak berubah, dan penerimaan akhir. Konstruksi eksplisit dengan pasangan dapat mencapai $O(T^3)$ kondisi, tetapi tetap polinomial. Tidak perlu memilih cabang menerima; keterpuasan rumus yang menentukan keberadaannya.

E4. Gunakan $r=\neg b$, $s=a\land r$, $u=s\lor c$. Klausa:

```math
\begin{aligned}
&(\neg r\lor\neg b)\land(r\lor b)\\
{}\land{}&(\neg s\lor a)\land(\neg s\lor r)
\land(s\lor\neg a\lor\neg r)\\
{}\land{}&(u\lor\neg s)\land(u\lor\neg c)
\land(\neg u\lor s\lor c)\land u.
\end{aligned}
```

Jika rumus lama benar, beri variabel baru nilai subrumus yang sesuai; semua klausa terpenuhi. Jika CNF terpenuhi, klausa memaksa $r,s,u$ sesuai nilai subrumus dan $u=1$, sehingga rumus lama benar. Klausa lebar satu atau dua dapat diisi dengan pengulangan literal.

E5. $D$ NP-hard karena setiap $A\in NP$ direduksi ke $C$ lalu ke $D$. Karena $D\in NP$, $D$ NP-complete. Dari $D\le_p E$ dan $E\in P$, $D\in P$. Akibatnya $P=NP$. Ini adalah deduksi bersyarat dari data soal, bukan penyelesaian persoalan terbuka di dunia nyata.

E6. $C=6(2n+4)4^{2n+4}$ konfigurasi paling banyak. Logaritmanya $O(n)$, maka pemutus deterministik mempunyai waktu $2^{O(n)}$. Argumen waktu tidak berlaku bagi mesin yang tidak dijamin berhenti; konfigurasi yang sama dapat berulang selamanya. Untuk NTM kita tidak dapat memakai alasan kelanjutan tunggal, meskipun lintasan menerima terpendek masih dapat disederhanakan.

E7. $R_0(u,v)$ menguji kesamaan atau satu busur. Untuk $k>0$, $R_k$ benar jika ada $m$ dengan $R_{k-1}(u,m)$ dan $R_{k-1}(m,v)$. Dua bagian dapat disambung sehingga panjang total paling banyak $2^k$. Setiap lintasan dengan batas itu dapat dipotong di tengah menjadi dua bagian paling banyak $2^{k-1}$; untuk lintasan pendek, pilih ujung bila diperlukan. Induksi membuktikan ekuivalensi. Pada $R_B$, kedalaman $B+1$ dan tiap tingkat memuat beberapa label $B$ bit, $O(B^2)$ ruang total. Enumerasi semua kandidat pada tiap tingkat bisa membutuhkan waktu sangat besar; memori yang dipakai ulang tidak menghapus waktu perulangan.

E8. Untuk setiap $x$ pilih $y=x$. Maka $x\leftrightarrow y$ benar, sehingga disjungsi benar bagi semua $z$. Formula benar. Pemutus bisa mengevaluasi pilihan bit pada tiga tingkat kuantor secara berurutan, menyimpan nilai variabel aktif dan hasil cabang yang dibutuhkan. Untuk formula umum ruang polinomial karena kedalaman dibatasi panjang formula.

E9. Rekursi biasa menuliskan dua subrumus per tingkat sehingga dapat memiliki $2^k$ salinan basis. Dengan $\exists m\,\forall a\,\forall b$, hanya pasangan $(u,m),(m,v)$ mengaktifkan implikasi menuju satu subrumus $F_{k-1}(a,b)$. Secara semantik kedua pengujian tetap diwajibkan, tetapi teks formula memuat satu salinan. Tambahan token $25\cdot40=1000$.

E10. Batas bawah $\Omega(n\log n)$ terbukti untuk pengurutan kunci berbeda dalam model pohon perbandingan biner, bukan semua model. Angka 20 mikrodetik untuk 100 elemen dapat merupakan pengukuran satu implementasi pada kondisi tertentu; ia bukan laju asimtotik atau batas semua algoritme. Tidak ada implikasi dari pengukuran itu terhadap perpisahan P dan NP. Klaim tersebut membutuhkan teorema mengenai semua pemutus polinomial bagi bahasa terkait, bukan eksperimen pada pengurutan.

