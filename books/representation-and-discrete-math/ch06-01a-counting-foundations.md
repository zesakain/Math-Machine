# Bab 6.1 A — Fondasi pencacahan diskret

Kita sudah belajar himpunan dan fungsi. Sekarang kita gunakan keduanya untuk menghitung banyak kemungkinan tanpa menuliskan setiap kemungkinan itu.

Misalnya, sebuah format data dapat menyimpan ribuan konfigurasi. Kita tidak harus mencetak seluruh konfigurasi untuk mengetahui jumlahnya. Kita dapat mencari pemetaan yang menghubungkan konfigurasi dengan objek yang sudah dapat dihitung.

Ini juga menjadi fondasi untuk menganalisis ukuran ruang keadaan, pengodean, probabilitas, dan jumlah jalur pilihan. Akan tetapi, menghitung jumlah kemungkinan berbeda dari menemukan satu kemungkinan yang memenuhi syarat.

**Prasyarat:** himpunan, fungsi injektif/surjektif/bijektif, himpunan bagian, urutan, faktorial, aljabar dasar dan induksi. Konsep string bit dan kardinalitas yang sudah muncul di PCO hanya dipakai sebagai bekal, bukan dihitung ulang sebagai unit baru.

## RDI06.01 — Bijection, aturan jumlah dan hasil kali

### Objek apa yang sedang kita hitung?

Pencacahan (*counting*) dalam kombinatorika menanyakan kardinalitas sebuah himpunan berhingga. Kombinatorika berasal dari gagasan menggabungkan atau menyusun objek. Kata bijeksi berasal dari awalan Latin *bi-* (dua) dan gagasan pemetaan (*projection/mapping*): arah maju dan arah balik tersedia secara unik.

Misalkan tersedia tiga kode $A,B,C$ dan dua label $0,1$. Kita ingin menyimpan tepat satu kode dan satu label. Spesifikasi hasilnya adalah pasangan terurut:

```math
S=\{A,B,C\}\times\{0,1\}.
```

Kita bisa menuliskan enam hasil: $(A,0),(A,1),(B,0),(B,1),(C,0),(C,1)$.

Kita tidak menghitung simbol secara terpisah dan menjumlahkan $3+2=5$. Simbol adalah pilihan yang digabungkan menjadi satu hasil, bukan dua jenis hasil yang saling terpisah.

Sebelum menghitung, tentukan dulu:

- Apakah hasil akhir merupakan urutan atau himpunan?
- Apakah posisi dan label dapat dibedakan?
- Bolehkah suatu objek dipilih lebih dari sekali?
- Apakah ada syarat yang membuat beberapa kombinasi tidak sah?
- Apakah dua deskripsi yang berbeda dianggap mewakili hasil yang sama?

Tanpa spesifikasi itu, rumus bisa benar secara aljabar tetapi menghitung objek yang salah.

### Aturan bijeksi

Jika $f:A\to B$ bijektif, setiap $a\in A$ dipasangkan tepat dengan satu $b\in B$, dan tiap $b\in B$ mempunyai tepat satu asal.

Maka untuk himpunan berhingga,

```math
|A|=|B|.
```

Pembuktian ini bukan trik. Pemetaan mendefinisikan korespondensi satu-satu, sehingga menghitung seluruh $A$ setara dengan menghitung seluruh $B$.

Contoh: banyak konfigurasi sakelar empat posisi yang masing-masing hidup/mati, dan banyak subset dari himpunan posisi tersebut, sama-sama 16.

Misalkan $A=\{1,2,3,4\}$. Konfigurasi string $b_1b_2b_3b_4$ memetakan ke subset

```math
f(b_1b_2b_3b_4)=\{i\in A:b_i=1\}.
```

Balikannya langsung: untuk subset $X$, tulis 1 pada posisi yang termasuk $X$ dan 0 pada posisi yang tidak. Contoh 1010 berpasangan dengan $\{1,3\}$.

Pemetaan ini bijektif. Kita gunakan fakta tersebut untuk menghitung konfigurasi dengan syarat, bukan sekadar mengulang hasil $2^n$ yang telah dipelajari.

Jika tiga posisi wajib aktif dan dua posisi wajib mati, dan masih ada tujuh posisi bebas, hanya tujuh posisi terakhir menyumbang pilihan. Banyak konfigurasi sah adalah $2^7$, asalkan posisi wajib aktif/mati tidak saling bertentangan.

### Aturan jumlah

Jika $S_1,\ldots,S_m$ adalah himpunan berhingga yang saling lepas (disjoint), maka

```math
\left|\bigcup_{i=1}^{m}S_i\right|
=\sum_{i=1}^{m}|S_i|.
```

Alasannya: setiap objek muncul tepat dalam satu bagian. Jika sebuah objek berada pada dua bagian, penjumlahan akan menghitungnya dua kali; aturan sederhana ini tidak bisa diterapkan tanpa koreksi.

Contoh: format ID memakai tepat dua huruf dari alfabet tiga huruf, atau tepat tiga digit biner. Kedua bentuk berbeda karena panjangnya berbeda. Jumlahnya $3^2+2^3=17$.

Namun jika format pertama adalah string yang diawali A dan format kedua adalah string yang diakhiri A, keduanya mungkin memuat string yang sama. Menggabungkan keduanya melalui jumlah mentah berisiko salah. Inklusi–eksklusi akan memberikan perbaikan di Bab 6.1 B.

Cara aman lain ialah membuat kasus-kasus berdasarkan ciri yang unik. Misalnya 'tepat nol digit 1', 'tepat satu digit 1', dan seterusnya. Setiap string mempunyai jumlah digit 1 yang unik; karena itu kasus tidak saling tumpang tindih.

### Aturan hasil kali

Untuk pilihan berurutan dari himpunan $A_1,\ldots,A_m$ yang seluruh kombinasinya diizinkan,

```math
|A_1\times\cdots\times A_m|
=\prod_{i=1}^{m}|A_i|.
```

Bukti untuk dua faktor: bagi semua pasangan berdasarkan komponen pertama. Ada $|A_1|$ kelompok yang saling lepas, masing-masing berisi tepat $|A_2|$ pasangan. Aturan jumlah memberi produk. Induksi pada banyak faktor menyelesaikan kasus umum.

Pilihan kosong menghasilkan satu tuple kosong. Karena itu produk tanpa faktor bernilai 1. Jika salah satu faktor merupakan himpunan kosong, produk yang melibatkan faktor tersebut kosong dan banyaknya hasil 0.

Contoh: paket konfigurasi mempunyai empat pilihan mode, tiga ukuran buffer, dan dua jenis penanda. Bila semuanya bisa dikombinasikan, banyak paket adalah $4\cdot3\cdot2=24$.

Tidak perlu mengasumsikan 'independen' dalam arti probabilistik. Yang diperlukan di sini: setiap kombinasi pilihan memang diizinkan. Ini pernyataan struktur himpunan, bukan pernyataan tentang distribusi probabilitas.

### Menggabungkan jumlah dan hasil kali

Sebuah berkas pengenal memakai salah satu bentuk berikut:

- Bentuk I: satu huruf dari empat kemungkinan, diikuti dua digit dari enam kemungkinan.
- Bentuk II: tiga huruf dari empat kemungkinan.
- Bentuk III: satu digit dari enam kemungkinan.

Ketiga bentuk dibedakan oleh pola simbol dan panjang, dengan alfabet huruf dan digit terpisah. Maka

```math
4\cdot6^2+4^3+6=214.
```

Sebelum menjumlahkan, kita membuktikan bahwa representasi bentuk I, II, dan III memang saling lepas. Bila alfabet huruf dan digit tumpang tindih, pembuktian ini mungkin gagal.

### Fungsi, relasi, dan jumlah pengodean

Misalkan $|A|=m$, $|B|=n$. Tetapkan urutan $a_1,\ldots,a_m$. Setiap fungsi total $f:A\to B$ direpresentasikan oleh tuple $(f(a_1),\ldots,f(a_m))$.

Karena pemetaan fungsi ke tuple bijektif,

```math
\#\{\text{fungsi total }A\to B\}=n^m.
```

Jika fungsi boleh tidak terdefinisi pada sebagian masukan, tambahkan pembawa khusus $\bot$ yang bukan anggota $B$. Setiap posisi punya $n+1$ kemungkinan dan jumlah fungsi parsial menjadi $(n+1)^m$.

Untuk $n\ge1$, rasio jumlah fungsi parsial terhadap fungsi total adalah

```math
\frac{(n+1)^m}{n^m}
=\left(1+\frac1n\right)^m.
```

Jangan menyamakan fungsi parsial dengan relasi sebarang. Relasi biner $R\subseteq A\times B$ memungkinkan satu masukan terhubung ke beberapa keluaran sekaligus. Ada $mn$ pasangan potensial, dan setiap pasangan bisa dimasukkan atau tidak, sehingga jumlah relasi adalah $2^{mn}$.

Contoh dengan $m=2,n=3$:

| Objek | Banyak |
|---|---:|
| Fungsi total | $3^2=9$ |
| Fungsi parsial | $4^2=16$ |
| Relasi biner | $2^6=64$ |

Untuk domain kosong, terdapat tepat satu fungsi, yaitu fungsi kosong, termasuk jika kodomain kosong. Kita menafsirkan $0^0=1$ khusus pada penghitungan ini sebagai produk kosong, bukan sebagai pernyataan umum limit. Bila domain tidak kosong tetapi kodomain kosong, tidak ada fungsi total.

### Menghitung dengan komplemen

Terkadang syarat langsung rumit dan syarat gagal sederhana. Jika $S$ ruang semua kemungkinan dan $B\subseteq S$ kumpulan yang tidak diizinkan,

```math
|S\setminus B|=|S|-|B|.
```

Contoh: banyak string panjang 5 di atas alfabet $\{A,B,C\}$ yang memuat setidaknya satu A adalah

```math
3^5-2^5=243-32=211.
```

Ruang gagal tepat string yang tidak memuat A. Kita tidak menjumlahkan 'A di posisi 1', 'A di posisi 2', dan seterusnya secara langsung, karena string yang memiliki dua A akan dihitung dua kali.

Contoh bilangan desimal: hitung banyak bilangan $0$ sampai $999$ yang mempunyai digit 7 dalam penulisan berlebar tiga digit, meletakkan nol di depan bila perlu. Ada $10^3$ seluruh kode; yang tidak punya 7 berjumlah $9^3$. Jawaban 271. Bila ruang yang diminta hanya bilangan tiga digit biasa, digit pertama mempunyai sembilan pilihan dan perhitungan berubah. Konvensi representasi adalah bagian dari soal.

### Pohon pertanyaan dan batas informasi

Sebuah pertanyaan ya/tidak memberikan dua cabang jawaban. Dengan paling banyak $q$ pertanyaan adaptif, pohon jawaban biner mempunyai paling banyak $2^q$ daun (perluas daun yang berhenti lebih awal bila ingin membuktikannya).

Untuk membedakan $N$ objek secara pasti, tiap objek harus mencapai daun berbeda. Maka jumlah pertanyaan terburuk memenuhi

```math
q\ge\lceil\log_2 N\rceil.
```

Bila kita bebas memilih pertanyaan yang membagi ruang objek, batas itu dapat dicapai dengan membelah kumpulan kandidat mendekati separuh pada tiap langkah. Untuk 70 kandidat, $2^6=64<70\le128=2^7$, sehingga minimal 7 pertanyaan pada kasus terburuk.

Ini tidak menjamin bahwa tujuh pertanyaan cukup jika jenis pertanyaan dibatasi atau jawaban dapat keliru. Ini batas kombinatorial dan konstruksi untuk model pertanyaan yang ditentukan.

### Jembatan pengodean pohon berlabel

K6 Ch14 Problem 14.8 memperkenalkan pengodean pohon bernomor dengan penghapusan daun. Berikut konstruksi Prüfer sebagai pengayaan bijeksi; kita gunakan konvensi daun berlabel terkecil, sementara soal sumber memilih daun terbesar. Keduanya sah bila prosedur dekoder konsisten.

Untuk pohon dengan label $1,\ldots,n$, $n\ge2$, ulangi sampai tinggal dua verteks: hapus daun berlabel terkecil dan catat tetangganya. Kode berisi $n-2$ label.

Balikannya: dari daftar kode $s_1,\ldots,s_{n-2}$, pertahankan himpunan label tersisa. Pada setiap langkah, ambil label terkecil yang tidak muncul dalam sisa kode, hubungkan dengan elemen pertama kode, hapus label tersebut dan hapus elemen pertama dari daftar. Akhirnya hubungkan dua label terakhir.

Mengapa label yang tidak muncul selalu tersedia? Ketika ada $k$ verteks tersisa, panjang sisa kode $k-2$, sehingga paling banyak $k-2$ label berbeda muncul. Sekurang-kurangnya dua label tidak muncul. Elemen pertama kode belum dihapus: pada setiap langkah label yang dihapus tidak muncul dalam sisa kode.

Mengapa dekoder menghasilkan pohon? Konstruksi mundur dari dua verteks terhubung menambahkan satu daun pada tiap langkah. Menambahkan daun tidak menciptakan siklus, dan graf tetap terhubung.

Pada tahap pengodean, verteks muncul dalam sisa kode sebanyak derajatnya dikurangi 1. Untuk membuktikannya, perhatikan setiap kali verteks kehilangan tetangga daun, labelnya dicatat; satu sisi terakhir dipakai ketika ia sendiri dihapus sebagai daun atau ketika dua verteks akhir disambungkan. Maka verteks yang tidak muncul pada sisa kode tepat daun pada pohon tersisa. Aturan pilihan daun terkecil pun sama di kedua arah. Dengan induksi, pengode dan dekoder saling membalik.

Maka banyak pohon berlabel pada $n$ verteks adalah $n^{n-2}$. Kita tidak perlu memakai enumerasi semua pohon. Yang membuat rumus sah adalah bijeksi, bukan hanya observasi pola.

Misalnya daftar $(2,2,4)$ untuk $n=5$ menghasilkan sisi $(1,2),(3,2),(2,4),(4,5)$. Coba pengodean balik: daun terkecil 1 mencatat 2, kemudian 3 mencatat 2, kemudian 2 mencatat 4, lalu tersisa 4,5.

## RDI06.02 — Aturan hasil kali umum, percabangan dan permutasi parsial

### Pilihan bergantung pada pilihan sebelumnya

Aturan produk biasa mengizinkan seluruh tuple dalam produk Kartesius. Banyak masalah nyata tidak mempunyai sifat itu. Jika setiap peserta hanya boleh mengisi satu jabatan, pilihan untuk jabatan kedua bergantung pada siapa yang telah dipilih pertama.

Misalkan ada $n$ orang dan $k$ posisi berbeda yang harus diisi tanpa pengulangan. Pada pilihan pertama ada $n$ kandidat, berikutnya $n-1$, dan seterusnya. Walaupun himpunan kandidat berubah, jumlah pilihan di setiap tingkat tetap sama untuk seluruh riwayat yang sah pada tingkat itu.

**Aturan hasil kali umum.** Jika setiap prefiks sah panjang $i-1$ mempunyai tepat $b_i$ kelanjutan sah ke panjang $i$, untuk $i=1,\ldots,k$, banyak urutan akhir adalah

```math
b_1b_2\cdots b_k.
```

Kita mengasumsikan prefiks yang dihitung merupakan bagian dari pilihan lengkap yang sah, atau definisi prefiks menjamin setiap pilihan lokal dapat diperpanjang mengikuti aturan yang sama. Jika tidak, cabang buntu dapat membuat hasil kali salah.

Bukti: biarkan $N_i$ banyak prefiks sah panjang $i$. Mulai $N_0=1$ karena satu prefiks kosong. Kelanjutan dari dua prefiks berbeda tidak bertabrakan, sebab prefix hasil menyimpan riwayatnya. Setiap kelompok memiliki $b_i$ anggota, sehingga

```math
N_i=b_iN_{i-1}.
```

Iterasi memberi rumus.

Jika jumlah anak tidak konstan, tetap hitung lewat pohon pilihan. Namun, alih-alih mengalikan angka tunggal tiap tingkat, kita jumlahkan jumlah kelanjutan per prefiks. Contoh sederhana: pilihan pertama A atau B; dari A ada dua simbol berikut, dari B ada lima. Banyak hasil $2+5=7$, bukan $2\cdot5$.

### Permutasi parsial

Permutasi (*permutation*, dari Latin *permutare*, menukar secara menyeluruh) biasanya susunan seluruh objek berbeda ke dalam urutan. Jika hanya $k$ objek berbeda yang diambil dari $n$, kita memperoleh susunan parsial.

Untuk $0\le k\le n$,

```math
P(n,k)=n(n-1)\cdots(n-k+1)
=\frac{n!}{(n-k)!}.
```

Bila $k=0$, ada satu susunan kosong. Bila $k>n$, tidak terdapat susunan tanpa pengulangan. Kita tetapkan $P(n,k)=0$ untuk kasus ini, bukan menghitung faktorial negatif.

Bila $k=n$, $P(n,n)=n!$. Dalam fungsi injektif dari domain ukuran $k$ ke kodomain ukuran $n$, pilihan citra setiap elemen domain harus berbeda. Jadi banyak fungsi injektif juga $P(n,k)$.

Contoh: dari tujuh teknisi, kita memilih penanggung jawab, pemeriksa, dan pencatat, tanpa ada rangkap jabatan. Banyak hasil $P(7,3)=210$. Jika satu orang boleh merangkap, jawabannya $7^3=343$. Kategori jabatan menentukan bahwa urutan pilihan bermakna.

### Posisi matriks dan penempatan dengan pembatas berbeda

Misalkan papan $m\times n$ mempunyai $m$ baris dan $n$ kolom. Kita hendak menempatkan $k$ penanda berbeda, tidak boleh berbagi baris atau kolom.

Labeli penanda menurut identitasnya. Masing-masing diberi baris berbeda dan kolom berbeda. Banyak cara memilih urutan baris adalah $P(m,k)$, banyak urutan kolom $P(n,k)$. Maka

```math
P(m,k)P(n,k).
```

Untuk papan $4\times5$ dan dua penanda berlabel, hasilnya $(4\cdot3)(5\cdot4)=240$.

Tidak boleh menentukan baris secara bebas lalu membatasi hanya kolom karena pembatas 'tidak berbagi baris atau kolom' berlaku pada keduanya.

Jika penanda identik, 240 masih menghitung dua label buatan, sehingga perlu dibagi dengan benar. Hal itu kita buktikan pada unit berikutnya.

Untuk mengisi seluruh matriks $a\times b$ dengan angka berbeda dari kumpulan $p$ nilai, tetapkan urutan membaca posisi misalnya per baris dari kiri ke kanan. Banyak pengisian adalah $P(p,ab)$ jika $ab\le p$, dan 0 jika sebaliknya. Jika angka boleh diulang, banyaknya $p^{ab}$.

### Cabang dengan pembatas yang tidak seragam

Kita ingin membuat kode dua karakter dari angka $\{0,1,2,3,4\}$. Aturan: karakter pertama bukan 0; karakter kedua lebih kecil dari pertama.

Setiap pilihan pertama memiliki jumlah kelanjutan berlainan:

| Pertama | Pilihan kedua |
|---:|---|
| 1 | 0 |
| 2 | 0,1 |
| 3 | 0,1,2 |
| 4 | 0,1,2,3 |

Maka $1+2+3+4=10$.

Kita tidak boleh mengatakan bahwa karakter kedua mempunyai empat pilihan hanya karena salah satu cabang memiliki empat. Aturan hasil kali umum membutuhkan jumlah kelanjutan yang sama pada semua prefiks yang diperhitungkan.

Untuk pembatas rumit, pilih urutan konstruksi yang menyamakan jumlah pilihan jika bisa. Misalnya daripada menentukan dua angka berbeda dan bertanya distribusi mana lebih besar, kita bisa memilih himpunan dua angka lalu menentukan urutan naik secara unik. Ini mengubah masalah menjadi kombinasi pada unit 06.04.

## RDI06.03 — Pencacahan k-ke-satu, penempatan tak berlabel dan siklus

### Aturan pembagian yang benar

Jika tahap awal menghitung versi objek yang memiliki label buatan, hasil awal mungkin lebih besar dari jumlah objek fisik yang ingin kita hitung.

Misalkan $f:A\to B$ memetakan deskripsi ke objek. Setiap $b$ mempunyai tepat $d$ deskripsi di $A$, dengan $d$ bilangan positif tetap. Kita menyebut pemetaan $d$-ke-satu.

```math
|A|=d|B|,\qquad |B|=\frac{|A|}{d}.
```

Bukti: partisi $A$ menurut serat $f^{-1}(\{b\})$. Tiap serat berisi tepat $d$ unsur, dan serat dari objek berbeda saling lepas. Aturan jumlah memberi hasil.

Kata serat (*fiber*) berarti himpunan seluruh asal yang dipetakan ke satu objek tertentu. Serat tidak harus berukuran sama pada semua pemetaan. Aturan pembagian baru berlaku jika ukuran serat konstan.

Contoh: menghapus label pada penempatan dua penanda berbeda dari unit sebelumnya. Setiap penempatan dua sel yang sah menghasilkan tepat dua penamaan penanda. Maka jumlah penempatan identik di papan $4\times5$ adalah $240/2=120$.

Untuk $k$ penanda identik tanpa berbagi baris/kolom,

```math
\frac{P(m,k)P(n,k)}{k!}.
```

Setiap penempatan mempunyai $k!$ pelabelan, termasuk kasus $k=0$ (satu pelabelan kosong). Ini bukan pembagian berdasarkan dugaan; semua penempatan memang memiliki seluruh permutasi label.

Cara kedua: pilih $k$ baris, pilih $k$ kolom, lalu buat bijeksi baris terpilih ke kolom terpilih. Hasilnya $\binom mk\binom nk k!$, yang sama dengan rumus pertama. Kita membuktikan formula kombinasi pada unit berikut.

### Membentuk pasangan dan kelompok tidak berlabel

Ada $2n$ orang berbeda. Kita ingin membentuk $n$ pasangan tanpa menamai pasangan atau menentukan urutan dalam satu pasangan.

Urutkan seluruh orang pada daftar panjang $2n$, lalu baca dua unsur pertama sebagai pasangan pertama, dua berikut sebagai pasangan kedua, dan seterusnya. Semua daftar awal berjumlah $(2n)!$.

Satu pengelompokan pasangan dapat ditulis dengan $n!$ urutan pasangan, dan setiap pasangan dapat ditulis dalam dua urutan. Setiap serat berukuran $n!\,2^n$.

```math
\#\text{pembagian pasangan}=\frac{(2n)!}{2^n n!}.
```

Untuk enam orang, $6!/(2^3 3!)=15$.

Jika ukuran kelompok berbeda, jangan membagi $n!$ tanpa berpikir: kelompok berbeda ukuran dapat dibedakan melalui ukurannya, dan faktor pelabelan ulang hanya muncul untuk kelompok dengan ukuran atau peran yang sungguh tidak dibedakan. Kita lanjutkan pembagian beberapa ukuran pada Bab B.

### Susunan melingkar dan simetri

Misalkan $n$ orang berbeda duduk mengelilingi meja bundar. Yang dihitung hanya urutan tetangga searah putaran, bukan kursi bernomor tetap.

Susunan linear berjumlah $n!$. Membaca susunan melingkar mulai dari salah satu dari $n$ orang memberi $n$ deskripsi linear berbeda, karena semua label berbeda.

```math
\#\text{susunan melingkar}=(n-1)!,\qquad n\ge1.
```

Cara alternatif: pilih satu orang sebagai titik awal tetap dan susun $n-1$ orang yang tersisa pada urutan searah jarum jam. Ini membuat bijeksi langsung tanpa pembagian.

Untuk $n=0$, kita dapat menentukan ada satu susunan kosong jika model membutuhkan. Formula $(n-1)!$ tidak dipakai.

Jika dua susunan yang merupakan cermin juga dianggap sama, kita perlu menambahkan aturan pembalikan. Untuk $n\ge3$ dengan semua label berbeda, tidak ada susunan melingkar yang identik dengan bayangan baliknya: bila demikian, tetangga kanan dan kiri suatu orang harus sama, padahal kedua tetangga berbeda. Setiap kelas refleksi memiliki dua susunan melingkar, sehingga banyaknya $(n-1)!/2$. Untuk $n=1,2$, pembagian ini tidak berlaku.

Contoh: enam mesin berbeda dipasang mengelilingi lingkaran. Jika rotasi saja setara, ada $5!=120$. Jika refleksi juga setara, ada 60.

### Pembatas bertetangga: metode blok

Dari tujuh orang berbeda, dua orang tertentu harus berdampingan dalam susunan melingkar yang hanya mengidentifikasi rotasi.

Buat blok berisi dua orang. Blok mempunyai dua urutan internal. Bersama lima orang lain, kita mempunyai enam objek berbeda untuk disusun melingkar. Hasilnya

```math
2(6-1)!=240.
```

Bila tiga orang tertentu harus membentuk blok berturut-turut, dan sisanya bebas, ada $3!$ urutan internal. Tetapi jika syaratnya seorang tertentu harus bertetangga dengan dua orang lainnya pada kedua sisi, hanya dua urutan blok, bukan $3!$, karena pusat harus berada di tengah.

Metode blok aman jika setiap susunan sah dapat direduksi kembali ke blok secara unik. Contoh ketika syarat tumpang tindih, dua blok yang dianggap bebas bisa menciptakan kontradiksi. Perlu periksa urutan internal dan tumpang tindih masing-masing.

### Warna berulang: mengapa membagi dengan panjang siklus tidak selalu sah?

Pertimbangkan semua string dua simbol dengan panjang 4 yang dianggap sama bila digeser melingkar. String 0000 mempunyai satu rotasi berbeda; 0101 mempunyai dua; 0001 mempunyai empat.

Jadi pemetaan string ke kelas rotasi tidak mempunyai ukuran serat konstan. Membagi $2^4$ dengan 4 bukan metode yang sah.

Kita dapat memecahkan contoh panjang 4 dengan klasifikasi:

- Dua string konstan: dua kelas.
- String dengan tepat satu 1: satu kelas.
- String dengan tepat tiga 1: satu kelas.
- String dengan dua 1: dua kelas, yaitu bersebelahan atau berselang.
- Total enam kelas.

Secara umum, ukuran serat bergantung pada simetri objek. Teorema Burnside merupakan teknik lanjutan untuk mengatasi keadaan ini, tetapi tidak diperlukan untuk bukti pencacahan reguler di sini.

### Siklus panjang prima dan pembuktian Fermat

Lingkup latihan K6 §14.4 menggunakan ide rotasi untuk membuktikan hasil teori bilangan. Kita dapat menunjukkan mengapa prima adalah syarat penting.

Misalkan $p$ prima dan tersedia $a\ge1$ warna. Ada $a^p$ string berwarna panjang $p$, dengan $a$ string konstan. Pertimbangkan string nonkonstan.

Jika suatu string nonkonstan identik dengan rotasinya sebanyak $j$, dengan $1\le j<p$, maka semua indeks yang terhubung oleh penambahan $j$ modulo $p$ mempunyai warna sama. Karena $\gcd(j,p)=1$, penambahan tersebut mengunjungi semua indeks modulo $p$. Jadi semua warna sama, kontradiksi.

Artinya setiap kelas rotasi nonkonstan mempunyai tepat $p$ unsur. Maka

```math
p\mid(a^p-a).
```

Dengan kata lain $a^p\equiv a\pmod p$. Jika $p\not\mid a$, kita dapat mencoret $a$ melalui invers modular dan memperoleh $a^{p-1}\equiv1\pmod p$. Hasil inilah bentuk umum teorema kecil Fermat. Pembuktiannya berasal dari aritmetika ukuran kelas, bukan dari menebak banyak string.

Syarat prima tidak dapat dihapus. Pada panjang 4, string 0101 nonkonstan mempunyai periode dua sehingga kelas rotasinya tidak berukuran 4.

## RDI06.04 — Subset, kombinasi dan stars-and-bars

### Memilih objek tanpa urutan

Kombinasi (*combination*, dari Latin *combinare*, menggabungkan) menghitung pemilihan subset dengan jumlah anggota tertentu. Urutan tidak membedakan hasil.

Misalkan $A$ terdiri dari $n$ unsur berbeda, dan kita memilih $k$ unsur. Semua daftar terurut tanpa pengulangan berjumlah $P(n,k)$. Setiap subset $k$ unsur mempunyai tepat $k!$ urutan. Dengan aturan pembagian,

```math
\binom nk=\frac{P(n,k)}{k!}
=\frac{n!}{k!(n-k)!},
\qquad 0\le k\le n.
```

Kita sebut $\binom nk$ dibaca 'n pilih k'. Untuk $k=0$ atau $k=n$, hasilnya 1. Bila $k<0$ atau $k>n$ dengan $n$ bilangan bulat nonnegatif, kita tetapkan $\binom nk=0$. Konvensi batas ini memudahkan identitas kombinatorial.

Contoh: dari sembilan modul berbeda pilih tiga modul untuk sebuah paket tanpa urutan. Hasil $\binom93=84$. Bila posisi ketiga modul mempunyai peran berbeda, hasil berubah menjadi $P(9,3)=504$.

Urutan naik pada daftar label subset memberi representasi kanonik. Misalnya subset $\{4,1,3\}$ ditulis $(1,3,4)$; ini bukan pemilihan urutan tambahan.

### Subset dan pola bit dengan bobot tertentu

Bobot Hamming string bit adalah banyak digit 1 (*weight* berarti jumlah simbol nonnol dalam kasus biner). Tidak berarti bobot probabilitas.

Banyak string panjang $n$ berbobot tepat $k$ sama dengan $\binom nk$, karena kita memilih posisi digit 1. Jika beberapa digit sudah ditetapkan, hanya posisi bebas yang dihitung.

Contoh: string panjang 12, posisi 1 dan 4 wajib 1, posisi 10 wajib 0, total 5 digit 1. Ada 9 posisi bebas, perlu 3 digit 1 lagi, sehingga $\binom93=84$.

Jika jumlah wajib 1 lebih besar daripada bobot yang diminta, tidak ada hasil. Jika posisi yang sama diwajibkan 0 dan 1, tidak ada hasil juga, bukan sekadar menerapkan rumus setelah mengurangi jumlah posisi.

### Pemilihan tidak bertetangga

Pilih $k$ posisi dari $n$ yang berurutan, dengan sedikitnya $g$ posisi kosong di antara dua posisi terpilih. Tuliskan posisi yang dipilih dalam urutan naik:

```math
1\le i_1<i_2<\cdots<i_k\le n,\qquad
i_{j+1}-i_j\ge g+1.
```

Definisikan $j_t=i_t-g(t-1)$. Maka $1\le j_1<\cdots<j_k\le n-g(k-1)$. Inversnya $i_t=j_t+g(t-1)$. Ini bijeksi jika ruang pilihan tidak kosong.

Banyak pilihan bagi $k\ge1$ adalah

```math
\binom{n-g(k-1)}{k},
```

bila $n-g(k-1)\ge k$, dan 0 jika tidak. Kasus $k=0$ selalu satu pilihan kosong, ditangani terpisah. Asumsikan $g,n$ bilangan bulat nonnegatif.

Contoh: pilih empat posisi dari 15, dengan paling sedikit dua posisi kosong antara pilihan berturutan. Setelah menghapus dua ruang wajib antara tiga pasangan, panjang efektif $15-2(4-1)=9$, sehingga jumlah $\binom94=126$.

Syarat terakhir penting: kita tidak menghapus ruang sesudah pilihan terakhir jika soal hanya memberikan pembatas di antara dua posisi.

### Stars-and-bars: memilih banyak objek identik dengan beberapa jenis

Misalkan tersedia tiga jenis komponen $A,B,C$, dan jumlah komponen yang dipilih harus 5. Komponen dengan jenis sama tidak dibedakan; urutan juga tidak relevan. Satu hasil dapat dinyatakan sebagai $(x_A,x_B,x_C)$, dengan

```math
x_A+x_B+x_C=5,\qquad x_A,x_B,x_C\in\mathbb N.
```

Kita tulis lima bintang untuk unit komponen dan dua garis pemisah (bars) untuk memisahkan tiga kelompok. Contohnya

```text
* * | | * * *
```

mewakili $(2,0,3)$. Pemisah berturut-turut menghasilkan komponen nol. Pemisah di awal atau akhir juga diperbolehkan.

Secara umum, untuk $n\ge0$ objek identik dan $k\ge1$ kotak atau jenis berbeda, setiap solusi nonnegatif dari

```math
x_1+\cdots+x_k=n
```

berkorespondensi satu-satu dengan string berisi $n$ bintang dan $k-1$ pemisah. Maka

```math
\#\text{solusi}=\binom{n+k-1}{k-1}.
```

Dua arah bijeksi jelas: solusi memberi jumlah bintang setiap blok, dan string memberi jumlah bintang sebelum, di antara, dan setelah pemisah.

Untuk contoh lima komponen dan tiga jenis, hasil $\binom72=21$.

Istilah stars-and-bars secara harfiah berarti bintang dan garis. Teknik itu bukan asumsi bahwa setiap objek sebenarnya berbentuk bintang, melainkan representasi sederhana untuk komposisi bilangan bulat.

### Batas bawah dan positif

Jika setiap jenis wajib mempunyai sekurang-kurangnya satu unit, gunakan $y_i=x_i-1$. Maka $\sum y_i=n-k$ dengan $y_i\ge0$.

Bila $n\ge k$,

```math
\#\{x_1+\cdots+x_k=n,\ x_i\ge1\}
=\binom{n-1}{k-1}.
```

Bila $n<k$, tidak ada solusi.

Jika batas bawah berbeda, $x_i\ge \ell_i$, gunakan $y_i=x_i-\ell_i$. Total baru $N=n-\sum_i\ell_i$. Bila $N\ge0$, hasil $\binom{N+k-1}{k-1}$; jika tidak, nol.

Contoh: distribusikan 12 token ke tiga ember berlabel dengan batas bawah $(2,3,1)$. Total sisa 6, sehingga $\binom82=28$.

### Batas atas tidak otomatis terselesaikan oleh stars-and-bars

Misalkan empat kotak berlabel, total 6 unit, dan masing-masing paling banyak 2. Rumus tanpa batas atas menghitung banyak konfigurasi yang melanggar syarat. Kita punya batas total maksimum $4\cdot2=8$, tetapi itu tidak menghapus semua kemungkinan melanggar.

Hitung dengan memeriksa jumlah kotak yang berisi 2. Sebut jumlahnya $a$, jumlah kotak berisi 1 adalah $b$, dan sisanya 0.

```math
2a+b=6,\qquad a+b\le4.
```

Pasangan yang mungkin adalah $(a,b)=(2,2)$ atau $(3,0)$.

Kasus pertama: pilih dua kotak berisi 2, sisanya berisi 1, sebanyak $\binom42=6$. Kasus kedua: pilih tiga kotak berisi 2, sisanya nol, sebanyak $\binom43=4$. Total 10.

Contoh ini merupakan pencacahan campuran. Untuk batas atas umum, kita dapat menggunakan inklusi–eksklusi (Bab B) atau fungsi pembangkit (Bab 7).

### Jumlah tidak melebihi batas, dan urutan naik lemah

Bila syaratnya $x_1+\cdots+x_k\le n$, perkenalkan variabel sisa $x_{k+1}=n-\sum_{i=1}^kx_i$. Sisa unik, nonnegatif. Maka jumlah solusi sama dengan

```math
\binom{n+k}{k}.
```

Bila kita menghitung urutan naik lemah $0\le a_1\le\cdots\le a_k\le n$, definisikan selisih:

```math
d_1=a_1,\quad d_i=a_i-a_{i-1}\ (2\le i\le k),\quad
d_{k+1}=n-a_k.
```

Semua $d_i$ nonnegatif dan jumlahnya $n$. Balikannya $a_i=d_1+\cdots+d_i$. Maka banyak urutan lemah adalah $\binom{n+k}{k}$.

Contoh: empat bilangan naik lemah dari 0 sampai 5 mempunyai $\binom94=126$ hasil. Urutan $(0,0,3,5)$ berkorespondensi dengan $(0,0,3,2,0)$.

Jika naik harus ketat, pilih empat nilai berbeda dalam rentang, kemudian urutkan secara unik. Banyaknya $\binom64=15$. Jangan gunakan formula urutan lemah untuk kasus ketat.

> **Wawasan epistemologis.** Bukti pencacahan tidak meyakinkan karena sebuah rumus menghasilkan bilangan bulat. Kita harus menunjuk himpunan yang dihitung, serta menunjukkan bahwa setiap objek dihitung tepat sekali atau mempunyai jumlah representasi konstan yang sudah dibuktikan.

## Latihan bertingkat

Sebelum menggunakan rumus, nyatakan objek hasil, apakah urutan penting, dan apakah pengulangan diizinkan.

### Tingkat A — Menentukan ruang pilihan

**1.** Alat mempunyai 5 mode dan 4 pengaturan intensitas. Semua kombinasi tersedia. Berapa konfigurasi?

**2.** Sebuah kode berbentuk dua huruf dari alfabet empat huruf atau tiga digit biner. Berapa kode jika dua alfabet terpisah?

**3.** Hitung konfigurasi tujuh sakelar jika dua posisi tertentu wajib aktif dan satu posisi lain wajib mati.

**4.** Hitung banyak fungsi total dan fungsi parsial dari himpunan ukuran 3 ke himpunan ukuran 4.

**5.** Berapa relasi biner dari himpunan ukuran 3 ke himpunan ukuran 2?

**6.** Jelaskan banyak fungsi total dari himpunan kosong ke himpunan kosong, dan dari himpunan ukuran 1 ke himpunan kosong.

**7.** Berapa string panjang 6 dengan alfabet $\{R,G,B\}$ yang memuat sekurang-kurangnya satu G?

**8.** Untuk kode dua digit desimal yang memperbolehkan nol awal, berapa kode yang tidak memuat digit 3? Berapa yang memuat digit 3?

**9.** Berapa pertanyaan ya/tidak terburuk yang diperlukan untuk membedakan 130 objek jika pertanyaan bebas dipilih dan selalu dijawab benar?

**10.** Ada bentuk kode: satu huruf diikuti satu digit, atau satu digit diikuti satu huruf. Alfabet huruf berisi 3 simbol, alfabet digit 5 simbol dan saling lepas. Hitung jumlah.

**11.** Sebuah himpunan $A$ berisi semua nilai biner tiga posisi yang dimulai 1, dan $B$ semua nilai biner tiga posisi yang diakhiri 1. Mengapa $|A|+|B|$ bukan ukuran gabungan keduanya? Hitung dengan partisi.

**12.** Buktikan bijeksi antara fungsi total $A\to\{0,1\}$ dengan subset $A$. Jelaskan citra dan inversnya.

**13.** Berikan contoh dua himpunan dengan kardinalitas sama tanpa harus mempunyai elemen yang sama. Buat bijeksi eksplisit.

**14.** Dekode daftar Prüfer $(3,1)$ untuk $n=4$ dengan aturan daun terkecil, dan lakukan pengodean balik.

**15.** Berapa pohon berlabel pada enam verteks? Berapa kali label suatu verteks muncul dalam kode jika derajatnya 4?

### Tingkat B — Produk bersyarat dan permutasi parsial

**16.** Ada 8 kandidat dan 4 jabatan berbeda. Berapa penempatan bila seorang tidak boleh mengisi dua jabatan?

**17.** Jika rangkap jabatan diperbolehkan pada soal 16, berapa penempatan?

**18.** Berapa fungsi injektif dari domain ukuran 4 ke kodomain ukuran 3? Berapa jika domain kosong?

**19.** Berapa susunan penuh dari enam objek berbeda?

**20.** Pada papan $3\times5$, letakkan tiga penanda berbeda tanpa berbagi baris atau kolom. Hitung.

**21.** Isi enam posisi matriks $2\times3$ dengan simbol berbeda dari 9 simbol. Berapa pengisian?

**22.** Gunakan aturan sama tetapi isi 10 posisi dengan 9 simbol berbeda. Berapa?

**23.** Bentuk dua digit dari himpunan $\{0,1,2,3,4,5\}$ dengan digit pertama bukan 0 dan digit kedua lebih kecil dari pertama. Hitung melalui percabangan.

**24.** Ada 4 kelompok pada langkah pertama. Jumlah pilihan langkah kedua berturut-turut 1,3,2,6. Mengapa aturan produk seragam tidak berlaku? Berapa jumlah hasil?

**25.** Ada empat posisi. Setiap posisi boleh memakai satu dari lima simbol dengan syarat dua posisi berurutan tidak memakai simbol yang sama. Berapa hasil?

**26.** Ada empat posisi dan lima simbol. Semua posisi harus memakai simbol berbeda. Bandingkan dengan soal 25.

### Tingkat C — Penghitungan k-ke-satu dan siklus

**27.** Hitung penempatan dua penanda identik di papan $5\times6$ tanpa berbagi baris atau kolom.

**28.** Hitung penempatan tiga penanda identik di papan $4\times4$ dengan syarat yang sama.

**29.** Sepuluh orang berbeda dibagi menjadi lima pasangan tidak berlabel. Hitung.

**30.** Tiga hadiah identik dibagikan ke tiga orang berbeda dari delapan orang, masing-masing satu. Jelaskan faktor pembagian.

**31.** Delapan orang berbeda mengelilingi meja; rotasi setara dan refleksi berbeda. Berapa susunan?

**32.** Untuk tujuh orang berbeda, rotasi dan refleksi setara. Berapa susunan?

**33.** Enam orang mengelilingi meja; dua orang tertentu wajib duduk berdampingan. Berapa jika rotasi saja setara?

**34.** Tujuh orang mengelilingi meja; satu orang tertentu wajib bertetangga di kedua sisinya dengan dua orang tertentu. Hitung.

**35.** Untuk string biner panjang tiga, sebutkan kelas rotasi dan ukurannya. Berapa jumlah kelas?

**36.** Untuk lima simbol posisi dan tiga warna, berapa kelas rotasi nonkonstan? Berapa kelas konstan?

**37.** Mengapa membagi $2^6$ dengan 6 tidak sah untuk seluruh string biner melingkar panjang 6? Berikan dua string dengan ukuran kelas berbeda.

**38.** Gunakan argumen siklus panjang prima untuk membuktikan $7\mid(3^7-3)$, lalu verifikasi numeriknya.

### Tingkat D — Subset dan komposisi bilangan

**39.** Pilih empat objek dari sebelas yang berbeda tanpa urutan. Hitung.

**40.** String biner panjang 10 mempunyai tepat 4 digit 1, dua posisi wajib 1 dan tiga posisi lain wajib 0. Berapa hasil?

**41.** Pilih 5 posisi dari 18, dengan minimal satu posisi kosong di antara pilihan. Berapa?

**42.** Pilih 4 posisi dari 11, dengan minimal dua posisi kosong antara pilihan. Berapa?

**43.** Pilih 4 posisi dari 9, dengan minimal dua posisi kosong antara pilihan. Apakah mungkin?

**44.** Banyak solusi bilangan bulat nonnegatif dari $x_1+x_2+x_3+x_4=7$?

**45.** Banyak solusi bilangan bulat positif dari $x+y+z=8$?

**46.** Banyak solusi nonnegatif dari $a+b+c=10$ dengan $a\ge3,b\ge1,c\ge2$?

**47.** Hitung banyak solusi nonnegatif dari $a+b+c\le7$.

**48.** Hitung banyak urutan naik lemah panjang 5 dari nilai 0 sampai 3.

**49.** Empat kotak berlabel masing-masing paling banyak 2 unit, total 5 unit. Hitung dengan kasus jumlah kotak berisi 2.

**50.** Berapa cara menata empat huruf konsonan yang berbeda dan dua vokal yang berbeda, dengan kedua vokal tidak berurutan dan huruf terakhir konsonan? Gunakan slot sebelum konsonan.

## Evaluasi bab

Setiap soal 4 poin: 1 untuk pemodelan, 2 untuk metode/bukti, dan 1 untuk hasil. Target 32/40 serta minimal 3 poin pada E4, E6, E8, E10. Apabila belum, kembali ke kelompok latihan terkait.

**E1.** Format paket memiliki kode tiga digit dari empat simbol atau kode dua huruf dari lima huruf. Keduanya saling lepas. Pada bentuk digit, minimal satu simbol khusus wajib muncul. Hitung jumlah paket.

**E2.** Untuk $|A|=4$, $|B|=5$, hitung fungsi total, fungsi parsial, fungsi injektif, dan relasi. Jelaskan perbedaan objek.

**E3.** Pada papan $4\times6$, tempatkan tiga penanda berlabel atau tiga penanda identik dengan baris/kolom berbeda. Hitung kedua jumlah dan buktikan faktor pembagian.

**E4.** Definisikan $k$-ke-satu secara formal, buktikan aturan pembagian menggunakan serat, dan berikan kontra-contoh bila serat tidak seragam.

**E5.** Sembilan orang mengelilingi meja. Dua orang tertentu bersebelahan; rotasi saja setara. Hitung jumlah dan jelaskan mengapa blok mempunyai dua urutan.

**E6.** Jelaskan mengapa string nonkonstan panjang prima $p$ dengan $a$ warna membentuk kelas rotasi ukuran $p$. Simpulkan pembagian $p\mid(a^p-a)$, serta jelaskan kegagalan jika panjang komposit.

**E7.** Hitung banyak pilihan 5 posisi dari 22 posisi berurutan dengan minimal tiga posisi kosong di antara pilihan. Beri pemetaan maju dan balik.

**E8.** Buktikan stars-and-bars untuk solusi nonnegatif $\sum x_i=n$, kemudian gunakan untuk menghitung banyak solusi $x+y+z+w=15$ dengan batas bawah $(3,1,2,2)$.

**E9.** Berapa banyak urutan lemah panjang 6 dari 0 sampai 4? Bandingkan dengan urutan ketat; buktikan pemetaan selisih bagi urutan lemah.

**E10.** Sebuah kode pohon berlabel mempunyai daftar $(2,2,5)$ pada $n=5$. Rekonstruksi pohon, jelaskan invariansi daun, dan simpulkan jumlah semua pohon berlabel pada 5 verteks.

## Pembahasan latihan

### Tingkat A

**1.** Hasil terdiri atas pasangan mode dan intensitas. Semua pilihan dapat digabungkan, sehingga $5\cdot4=20$.

**2.** Dua bentuk terpisah oleh panjang. Banyak $4^2+2^3=16+8=24$.

**3.** Tiga posisi sudah ditentukan. Empat posisi bebas, jadi $2^4=16$.

**4.** Fungsi total: empat keluaran untuk setiap tiga masukan, jadi $4^3=64$. Fungsi parsial: tambah simbol tak terdefinisi pada tiap posisi, jadi $5^3=125$.

**5.** Ada $3\cdot2=6$ pasangan potensial. Setiap pasangan boleh dimasukkan secara bebas. Jumlah relasi $2^6=64$.

**6.** Dari himpunan kosong ada satu fungsi kosong ke sembarang kodomain. Dari domain ukuran satu ke kodomain kosong, elemen domain tidak dapat diberi keluaran, sehingga nol fungsi total.

**7.** Semua string $3^6=729$. String tanpa G menggunakan dua simbol, berjumlah $2^6=64$. Selisih $729-64=665$.

**8.** Tanpa 3, setiap posisi sembilan pilihan, sehingga 81. Total 100, yang memuat 3 ada 19.

**9.** $2^7=128<130\le256=2^8$. Minimal 8 pertanyaan dalam model ini; pembelahan seimbang mencapai batas.

**10.** Masing-masing bentuk $3\cdot5=15$. Kategori huruf/digit terpisah sehingga tidak bertumpang tindih. Total 30.

**11.** $A$ dan $B$ masing-masing empat string, tetapi string awal dan akhir 1 dihitung pada keduanya. Kelompok terpisah: string diawali 1 ada 4; string diawali 0 dan diakhiri 1 ada 2. Total 6.

**12.** Kirim fungsi $f$ ke subset yang berisi seluruh $a$ dengan $f(a)=1$. Untuk subset $X$, definisikan $f_X(a)=1$ jika $a\in X$ dan 0 jika tidak. Kedua arah saling membalik; bijeksi.

**13.** Contoh $A=\{1,2,3\}$ dan $B=\{p,q,r\}$. Definisikan 1→p, 2→q, 3→r. Semua elemen B punya satu asal dan tidak ada asal ganda.

**14.** Label tersisa 1,2,3,4; kode 3,1. Label terkecil yang tidak muncul adalah 2: tambahkan sisi 2–3 lalu hapus 2 dan kode 3. Sisa label 1,3,4, kode 1. Label terkecil absen 3: tambahkan 3–1. Terakhir sambungkan 1–4. Daun terkecil dari pohon hasil adalah 2, mencatat 3; kemudian 3 mencatat 1. Kode balik benar.

**15.** Rumus Prüfer: $6^{6-2}=6^4=1296$. Derajat 4 memberi $4-1=3$ kemunculan label.

### Tingkat B

**16.** Jabatan berbeda sehingga urutan penting. $P(8,4)=8\cdot7\cdot6\cdot5=1680$.

**17.** Empat jabatan masing-masing bebas memilih 8 kandidat. $8^4=4096$.

**18.** Domain 4 lebih besar dari kodomain 3, sehingga nol injeksi. Domain kosong mempunyai tepat satu injeksi, yaitu fungsi kosong.

**19.** $6!=720$.

**20.** Urutan baris $P(3,3)=6$, urutan kolom $P(5,3)=60$. Hasil $6\cdot60=360$.

**21.** Ada 6 posisi berbeda, masing-masing nilai tidak boleh dipakai ulang. $P(9,6)=9\cdot8\cdot7\cdot6\cdot5\cdot4=60480$.

**22.** Tidak ada pengisian injektif 10 posisi dari 9 nilai. Hasil nol.

**23.** Untuk pertama 1,2,3,4,5, jumlah pilihan kedua masing-masing 1,2,3,4,5. Total 15.

**24.** Kelanjutan tidak seragam, sehingga jumlah anak tidak dapat diganti satu angka konstan. Total $1+3+2+6=12$.

**25.** Posisi awal punya 5 pilihan. Setiap posisi berikutnya punya 4 pilihan karena hanya simbol tepat sebelumnya yang dilarang. Jumlah $5\cdot4^3=320$.

**26.** Semua simbol terdahulu dilarang. $5\cdot4\cdot3\cdot2=120$. Setiap susunan ini lolos soal 25, tetapi tidak sebaliknya; pengulangan yang tidak bersebelahan diperbolehkan pada soal 25.

### Tingkat C

**27.** Hitung berlabel dulu: $P(5,2)P(6,2)=20\cdot30=600$. Setiap dua sel mempunyai dua penamaan, jadi $600/2=300$.

**28.** $P(4,3)^2=24^2=576$. Bagi $3!=6$ untuk masing-masing penempatan. Hasil 96.

**29.** Daftar awal $10!$, setiap pengelompokan pasangan mempunyai $2^5\cdot5!$ deskripsi. Hasil $10!/(32\cdot120)=945$.

**30.** Ada $P(8,3)=336$ cara jika hadiah dinamai. Setiap subset penerima mempunyai $3!=6$ penamaan hadiah, sehingga 56 penerima-subset.

**31.** Tetapkan satu orang sebagai jangkar. Tujuh sisanya disusun bebas dalam arah tetap; $7!=5040$.

**32.** Rotasi saja $6!=720$. Karena tujuh orang berbeda dan lebih dari dua, pembalikan tidak mempunyai titik tetap; setiap pasangan susunan cermin setara. Hasil 360.

**33.** Gabungkan dua orang menjadi satu blok; lima objek melingkar. Ada $4!$ susunan objek dan 2 urutan blok, hasil 48.

**34.** Tiga orang menjadi blok dengan orang yang ditentukan di tengah, jadi 2 susunan internal. Blok plus empat orang lain memberi lima objek melingkar. Hasil $2\cdot4!=48$.

**35.** Kelasnya $\{000\}$, $\{111\}$, $\{001,010,100\}$, $\{011,101,110\}$. Empat kelas: dua berukuran 1 dan dua berukuran 3.

**36.** Ada $3^5=243$ string; kurangi 3 konstan, tersisa 240. Karena 5 prima, setiap kelas nonkonstan berukuran 5: 48 kelas. Tiga kelas konstan.

**37.** 000000 mempunyai kelas satu unsur, 010101 mempunyai kelas dua unsur, dan 000001 mempunyai kelas enam unsur. Serat tidak semuanya berukuran 6. Pembagian mentah tidak dibenarkan.

**38.** Panjang 7 prima. Semua string tiga warna nonkonstan mempunyai kelas tujuh unsur. Banyaknya $3^7-3$, maka 7 membagi selisih tersebut. Numerik: $2187-3=2184=7\cdot312$.

### Tingkat D

**39.** Kombinasi, $\binom{11}{4}=330$.

**40.** Ada 5 posisi bebas. Kita butuh 2 digit 1 lagi. Hasil $\binom52=10$.

**41.** Panjang efektif $18-(5-1)=14$. Jumlah $\binom{14}{5}=2002$.

**42.** Panjang efektif $11-2(4-1)=5$. Pilih 4 dari 5, hasil $\binom54=5$.

**43.** Empat posisi membutuhkan minimal 3 sela berisi 2 posisi kosong. Total panjang minimum $4+3\cdot2=10>9$. Tidak mungkin.

**44.** Tujuh bintang, tiga pemisah. $\binom{10}{3}=120$.

**45.** Kurangi satu tiap variabel: total 5 tersisa pada tiga variabel nonnegatif. $\binom72=21$.

**46.** Kurangi batas bawah $(3,1,2)$, sisa $10-6=4$. $\binom62=15$.

**47.** Tambahkan satu variabel sisa unik. Jadi total 7 pada empat variabel nonnegatif, $\binom{10}{3}=120$.

**48.** Gunakan selisih dan sisa akhir: enam variabel nonnegatif dengan jumlah 3. $\binom85=56$.

**49.** Jika $a$ kotak berisi 2 dan $b$ berisi 1, maka $2a+b=5$ dan $a+b\le4$. Pasangan layak $(1,3),(2,1)$. Kasus pertama pilih satu kotak berisi 2: 4 cara. Kasus kedua pilih dua kotak berisi 2 dan satu dari dua kotak tersisa berisi 1: $6\cdot2=12$. Total 16.

**50.** Susun empat konsonan berbeda, $4!$. Karena posisi akhir harus konsonan dan vokal tidak bersebelahan, masing-masing vokal dapat memakai satu slot tepat sebelum salah satu dari empat konsonan, dengan slot berbeda. Pilih dua slot lalu susun kedua vokal: $\binom42\,2!$. Total $24\cdot6\cdot2=288$.

## Pembahasan evaluasi

**E1.** Bentuk digit memiliki $4^3$ total kode. Kode tanpa simbol khusus menggunakan tiga simbol, sebanyak $3^3$. Bentuk huruf memiliki $5^2$ kode. Karena dua bentuk saling lepas, hasil $64-27+25=62$.

**E2.** Total fungsi $5^4=625$, fungsi parsial $6^4=1296$, injektif $5\cdot4\cdot3\cdot2=120$, relasi $2^{20}=1\,048\,576$. Fungsi total memberi tepat satu keluaran per masukan, fungsi parsial boleh tidak memberi keluaran, injeksi menambah syarat keluaran berbeda, relasi menerima nol, satu, atau beberapa keluaran per masukan.

**E3.** Penanda berlabel: $P(4,3)P(6,3)=24\cdot120=2880$. Setiap penempatan identik memiliki tepat $3!=6$ cara melabeli tiga posisi berbeda. Faktor konstan, sehingga $2880/6=480$. Posisi baris dan kolom dipasangkan bagi setiap penanda.

**E4.** Definisi: $f:A\to B$ adalah $d$-ke-satu jika $\lvert f^{-1}(\{b\})\rvert=d$ untuk semua $b\in B$, dengan $d\ge1$. Serat berbeda saling lepas dan gabungannya $A$. Maka $|A|=\sum_{b\in B}d=d|B|$. Kontra-contoh: pemetaan dari 3 objek ke dua objek dengan serat ukuran 1 dan 2. Membagi 3 dengan 2 tidak memberikan jumlah serat yang benar. Harus membuktikan keseragaman sebelum menerapkan pembagian.

**E5.** Blok dua orang plus tujuh orang lain menghasilkan delapan objek melingkar. Pilih jangkar tetap, sehingga $7!$ susunan. Di dalam blok ada dua urutan (orang A sebelum B atau B sebelum A). Total $2\cdot7!=10080$.

**E6.** Misalkan string nonkonstan tetap setelah rotasi $j$ dengan $1\le j<p$. Karena $p$ prima dan $j$ bukan kelipatan $p$, $\gcd(j,p)=1$. Jalur indeks $0,j,2j,\ldots$ modulo $p$ mengunjungi seluruh indeks. Invariansi rotasi memaksa semua warnanya sama, kontradiksi. Jadi semua $p$ rotasi berbeda. Setelah menghapus $a$ string konstan dari $a^p$, sisanya terbagi dalam kelas ukuran $p$, sehingga $p\mid(a^p-a)$. Pada panjang komposit 4, 0101 tidak konstan tetapi rotasi dua langkah membuatnya sama, sehingga ukuran kelas 2.

**E7.** Posisi $i_t$ mematuhi $i_{t+1}-i_t\ge4$. Pemetaan maju $j_t=i_t-3(t-1)$, invers $i_t=j_t+3(t-1)$. Ruang baru adalah lima posisi berbeda terurut naik dari 1 sampai $22-3(5-1)=10$. Jumlah $\binom{10}{5}=252$.

**E8.** Tulis $n$ bintang dan $k-1$ pemisah untuk $k$ kotak berlabel. Jumlah bintang sebelum, di antara, dan setelah pemisah membentuk satu solusi, dan setiap solusi secara unik menghasilkan string tersebut. Memilih letak $k-1$ pemisah memberi $\binom{n+k-1}{k-1}$. Untuk batas bawah, kurangi $(3,1,2,2)$ dari variabel; sisa total $15-8=7$ pada empat variabel. Jadi $\binom{10}{3}=120$.

**E9.** Urutan lemah panjang 6: ubah ke tujuh selisih nonnegatif, selisih awal, antara dua nilai bertetangga, dan sisa hingga 4. Jumlah selisih 4, sehingga $\binom{4+6}{6}=210$. Balikan berupa jumlah kumulatif. Urutan ketat panjang 6 mustahil karena hanya ada lima nilai dari 0 sampai 4.

**E10.** Kode 2,2,5; label absen terkecil 1, hubungkan 1–2, hapus 1 dan entri 2. Sisa 2,3,4,5 dan kode 2,5; label absen terkecil 3, hubungkan 3–2. Sisa 2,4,5 dan kode 5; label absen terkecil 2, sambungkan 2–5. Akhir 4–5. Dalam pohon tersisa, kemunculan label pada kode adalah derajat dikurangi 1; pertimbangkan penghapusan sisi dengan pencatatan tetangga, lalu satu sisi terakhir yang tidak mencatat label verteks tersebut. Maka label absen tepat daun. Aturan daun yang sama menjamin dekode dan kode saling membalik. Karena kode panjang $5-2=3$ dengan masing-masing posisi 5 pilihan, banyak pohon berlabel $5^3=125$.

## Sumber, batas, dan pemeriksaan konsep

- [K6] Eric Lehman, F. Thomson Leighton dan Albert R. Meyer, [*Mathematics for Computer Science* (revisi 18 Mei 2015)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), Ch14 §§14.1–14.5, pp551–564. Sumber yang digunakan adalah halaman aktual; lihat pula keluarga latihan 14.1–14.21 pp591–599 termasuk pertanyaan biner, fungsi dan relasi, label pohon, pembuktian Fermat via rotasi, susunan bundar, pembatas posisi, dan distribusi bilangan. Pengodean Prüfer mengikuti konvensi berbeda (daun terkecil) yang dijelaskan dan dibuktikan eksplisit.
- Rumus jumlah, hasil kali, bijeksi, pembagian, kombinasi, dan distribusi dihubungkan dengan himpunan objek yang jelas. Masalah dengan serat ukuran tidak seragam, batas atas, dan kondisi yang tumpang tindih tidak diselesaikan dengan rumus mentah.
- PCO menyediakan pengertian dasar bahasa, bitstring, fungsi, graf, dan pengodean. Bab ini berfokus pada pencacahan bersyarat serta proof techniques yang baru. Seluruh contoh dan soal memakai konstruksi pedagogis orisinal.

**Checklist:** Saya bisa menentukan objek hasil, membedakan pilihan berurutan dan subset, membuktikan bijeksi atau keseragaman serat, mengenali percabangan tidak seragam, menghitung posisi berbatas, dan memberi alasan untuk setiap faktor atau pembagian pada rumus.

