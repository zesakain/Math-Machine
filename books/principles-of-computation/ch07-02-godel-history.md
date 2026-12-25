# Bab 7.2 — Bilangan Gödel dan sejarah komputasi

Bab sebelumnya menunjukkan bahwa program dapat dibaca oleh program lain. Sekarang kita akan membuat gagasan itu lebih tajam: sebuah mesin, konfigurasi, bahkan seluruh jejak komputasi berhingga dapat diwakili dengan bilangan asli.

Tujuannya bukan membuat format berkas yang efisien. Tujuannya menemukan jembatan yang dapat dibuktikan antara operasi aritmetika, komputasi mesin, dan fungsi rekursif parsial.

**Prasyarat:** faktorisasi prima, fungsi karakteristik, rekursi primitif, minimalisasi, konfigurasi mesin Turing, dan ketakterputusan masalah berhenti.

## PCO07.11 — Pengodean Gödel dan predikat sejarah komputasi

### Mengapa bilangan dapat mewakili program?

Pengodean Gödel memperoleh namanya dari Kurt Gödel, matematikawan yang pada 1931 menggunakan bilangan untuk mewakili objek sintaksis formal. Di sini kita memakai gagasan yang serupa untuk program mesin Turing. Kita membedakan:

- Objek asli: misalnya sepasang instruksi.
- Bilangan kode: suatu bilangan yang mewakili pasangan itu.
- Aturan pembacaan: operasi yang mengembalikan objek asli jika kode sah.

Angka tidak secara intrinsik mengandung makna sebuah instruksi. Makna muncul melalui konvensi yang disepakati dan pembaca yang menerapkan konvensi tersebut.

Dalam aritmetika biasa, $2^3 3^5$ hanya sebuah bilangan. Namun, jika kita telah menentukan makna pangkat 3 dan 5, hasil kali tersebut dapat mewakili dua simbol berurutan.

### Faktorisasi prima sebagai dasar kode

Misalkan $p_0=2,p_1=3,p_2=5,\ldots$ adalah urutan bilangan prima. Untuk daftar bilangan asli berhingga, termasuk yang mempunyai entri nol, definisikan kode

```math
E(a_0,\ldots,a_{\ell-1})
=\prod_{i=0}^{\ell-1} p_i^{a_i+1}.
```

Daftar kosong berkode 1. Penambahan 1 pada setiap pangkat penting: entri nol tidak boleh hilang dari representasi.

Contoh:

```math
\begin{aligned}
E(0)&=2,\\
E(0,0)&=2\cdot3=6,\\
E(0,1)&=2\cdot3^2=18,\\
E(2,0,4)&=2^3\cdot3\cdot5^5=75\,000.
\end{aligned}
```

Dua daftar yang berbeda tidak dapat berkode sama. Menurut teorema dasar aritmetika, setiap bilangan bulat positif mempunyai faktorisasi prima yang unik, sampai urutan faktor. Jika produk kedua daftar sama, dukungan faktor primanya sama, sehingga panjang daftar sama. Setiap pangkatnya juga sama; karena kita dapat mengurangi 1 dari kedua pangkat, setiap entri daftar sama.

Ini adalah pembuktian **injektivitas**, yakni dua objek berbeda tidak bertabrakan pada satu kode.

Sebaliknya, tidak setiap bilangan asli merupakan kode daftar. Misalnya 10 mempunyai faktor prima 2 dan 5, tetapi tidak mempunyai faktor prima 3. Kode seperti itu tidak mungkin berasal dari daftar berurutan menurut konvensi kita. Kode 0 juga tidak sah.

### Konvensi historis Piccinini dan pengodean bersarang

K17, Appendix §2.4, memakai bilangan ganjil mulai dari 3 untuk simbol mesin: gerak kanan $R$ berkode 3, gerak kiri $L$ berkode 5, simbol $S_0$ berkode 7, keadaan $q_1$ berkode 9, dan seterusnya secara berselang-seling.

Jika ekspresi mempunyai bilangan simbol $b_1,\ldots,b_n$, kode historisnya adalah

```math
G(M)=\prod_{k=1}^{n}p_{k-1}^{b_k}.
```

Sebagai contoh baru, ekspresi dua simbol $RL$ mempunyai kode $2^3 3^5=1944$. Ini kode sebuah ekspresi, bukan dengan sendirinya instruksi mesin lengkap.

Catatan ketelitian sumber: pada K17 p284, Definisi 4 memperkenalkan bilangan simbol dengan nama $b_k$, tetapi pangkat dalam formula tercetak menggunakan $a_k$. Di sini pangkat harus merupakan bilangan simbol $b_k$, bukan simbol sintaksis itu sendiri.

Kode beberapa ekspresi dapat digunakan sebagai pangkat dalam kode tingkat berikutnya. Sebuah mesin dapat direpresentasikan sebagai daftar instruksi, dan setiap instruksi merupakan daftar komponen. Dalam notasi modern kita, contohnya:

```math
E\bigl(E(1,0,2,1,1), E(2,1,0,1,0)\bigr).
```

Tidak perlu menghitung produk raksasa itu dalam bentuk desimal. Kode bersarang tersebut sudah merupakan bilangan yang ditentukan secara tepat.

Kita menggunakan $E$ secara konsisten pada konstruksi berikut, bukan mencampur pangkat $a_i+1$ dengan kode ganjil historis. Keduanya memanfaatkan keunikan faktorisasi, tetapi konvensi decoding berbeda.

Jika program adalah himpunan $n$ instruksi yang berbeda, urutan penyimpanannya bukan bagian dari makna program. Secara historis, menukar urutan instruksi memberi $n!$ daftar kode berbeda dalam format yang tidak mengharuskan urutan tertentu. Memilih urutan leksikografis tetap akan memberi representasi kanonik (satu bentuk baku). Program yang ekuivalen semantik tetap bisa berkode berbeda meskipun semua instruksinya diurutkan.

### Dekoder yang rekursif primitif

Menyebut pengodean dapat dibalik belum cukup. Kita ingin menunjukkan operasinya berada dalam kelas rekursif primitif (PR), yaitu kelas fungsi total yang dibentuk dari fungsi awal, komposisi, dan rekursi primitif.

Jangan gunakan pemfaktoran dengan pencarian tak terbatas tanpa membuktikan batasnya. Kita akan membuat semua pencarian ini berbatas.

#### Langkah 1: operasi dasar dan uji pembagian

Penjumlahan, perkalian, pangkat alami, faktorial, pengurangan terpotong $a\mathbin{\dotminus}b=\max(a-b,0)$, serta uji kesamaan dan urutan adalah PR.

Untuk $d\ge1$, predikat $d\mid r$ mempunyai definisi berbatas:

```math
d\mid r \iff \exists j\le r:\ dj=r.
```

Untuk $d=0$, kita dapat secara terpisah mengatur nilai konvensi, karena dekoder hanya membutuhkan pembagi positif. Seluruh uji pembagian pada $d\ge1$ dapat diperoleh dengan penjumlahan berbatas atas indikator kesamaan. Hasilnya diubah menjadi 1 jika ada saksi, 0 jika tidak ada.

Secara umum, bila $P(\mathbf{x},j)$ adalah predikat PR dengan indikator 0/1 dan $B(\mathbf{x})$ adalah batas PR, kita mempunyai

```math
\begin{aligned}
[\forall j<B:P(\mathbf{x},j)]
&=\prod_{j=0}^{B-1}[P(\mathbf{x},j)],\\
[\exists j<B:P(\mathbf{x},j)]
&=\operatorname{sg}\left(\sum_{j=0}^{B-1}[P(\mathbf{x},j)]\right),
\end{aligned}
```

dengan $\operatorname{sg}(0)=0$ dan $\operatorname{sg}(u)=1$ untuk $u>0$. Jumlah dan hasil kali berhingga itu dihasilkan melalui rekursi pada batas. Hasil kali tanpa faktor adalah 1.

Dengan demikian, kuantor berbatas tidak memerlukan minimalisasi tak berbatas. Pencarian berbatas juga PR: kita dapat mengakumulasi kandidat pertama yang memenuhi predikat dan sebuah penanda apakah kandidat telah ditemukan. Cara lain menghitung indeks saksi pertama sebagai jumlah indikator bahwa semua kandidat yang lebih kecil gagal, dibatasi dengan sentinel $B+1$. Sentinel berarti nilai penanda khusus, bukan hasil yang valid.

#### Langkah 2: bilangan prima ke-i juga dapat dihitung secara PR

Suatu $m\ge2$ prima jika tidak ada pembagi $d$ dengan $2\le d<m$. Kuantornya berbatas $m$, sehingga uji prima PR.

Dari $p_i$, kita mengetahui ada prima lebih besar dari $p_i$ yang tidak lebih dari $p_i!+1$. Alasannya: setiap bilangan $m$ dalam interval $2,\ldots,p_i$ membagi $p_i!$, sehingga tidak membagi $p_i!+1$. Bilangan terakhir lebih besar dari 1 dan memiliki faktor prima. Faktor prima itu harus melebihi $p_i$.

Maka $p_{i+1}$ dapat dihitung sebagai prima terkecil dalam interval berbatas $[p_i+1,p_i!+1]$. Ini sebuah pencarian berbatas PR, setelah $p_i$ diketahui.

Definisi awal $p_0=2$ dan langkah pembentukan $p_{i+1}$ memberi urutan prima melalui rekursi primitif. Batas ini boros, tetapi sah. Tujuan kita bukan efisiensi.

#### Langkah 3: membaca pangkat suatu prima

Untuk bilangan positif $r$ dan prima $p$, definisikan $v_p(r)$ sebagai pangkat terbesar $k$ sehingga $p^k$ membagi $r$.

Karena $p\ge2$, jika $p^k\mid r$, maka $p^k\le r$. Akibatnya $k\le r$. Kita dapat menulis konstruksi PR eksplisit:

```math
v_p(r)=\sum_{k=1}^{r}[p^k\mid r],
\qquad r\ge1,\quad p\text{ prima}.
```

Ruas kanan benar karena pangkat-pangkat positif yang membagi $r$ membentuk rentang $1,\ldots,v_p(r)$. Contoh: $72=2^3 3^2$, sehingga $v_2(72)=3$, $v_3(72)=2$, dan $v_5(72)=0$.

Agar operasinya total pada semua bilangan asli, kita kembalikan 0 jika $r=0$ atau $p$ bukan prima. Nilai default ini bukan berarti faktorisasi nol didefinisikan. Validasi akan menolak kasus tersebut.

#### Langkah 4: panjang, entri, dan keabsahan daftar

Untuk $r\ge1$, hitung

```math
L(r)=\sum_{i=0}^{r-1}[v_{p_i}(r)>0].
```

Batas indeks $r-1$ mencukupi. Setiap prima pembagi $r$ tidak melebihi $r$, sedangkan $p_i\ge i+2$.

Jika $r=E(a_0,\ldots,a_{\ell-1})$, maka $L(r)=\ell$. Kita menguji apakah kode bentuk ini sungguh sah melalui dua kondisi:

- Untuk setiap $i<L(r)$, pangkat $v_{p_i}(r)$ positif.
- Produk ulang dari pangkat tersebut sama dengan $r$.

```math
\operatorname{List}(r)\iff
r\ge1\ \land\
\left(\forall i<L(r):v_{p_i}(r)>0\right)
\ \land\
\prod_{i=0}^{L(r)-1}p_i^{v_{p_i}(r)}=r.
```

Uji tersebut PR karena semua operasinya PR dan seluruh kuantor berbatas. Jika $\operatorname{List}(r)$ benar dan $i<L(r)$, entri dapat dibaca sebagai

```math
D(r,i)=v_{p_i}(r)-1.
```

Kita tetapkan $D(r,i)=0$ pada kasus lain supaya fungsi total, tetapi tidak pernah memakai entri default sebagai bukti adanya entri. Panjang dan predikat sah harus diperiksa sebelum mengartikannya.

Contohnya, kode 10 memberi $L(10)=2$ sebab dua prima membagi 10. Namun $v_3(10)=0$, sehingga syarat dukungan prima berurutan gagal.

Kode 1 memberi $L(1)=0$ dan dinyatakan sah sebagai daftar kosong.

Kode 0 ditolak secara eksplisit.

Hasil ini sekaligus memberikan prosedur **digit decoding** (pembacaan entri pada suatu posisi). Digit di sini bukan digit desimal bilangan $r$, melainkan komponen daftar yang disimpan dalam pangkat prima.

Jika hendak membaca representasi posisi biasa basis $b\ge2$, operasinya juga PR. Definisikan $q(a,d)$ sebagai hasil bagi bulat dengan pembagi $d>0$ melalui pencarian maksimum berbatas $a$; bila $d=0$ gunakan nilai 0 sebagai default. Lalu digit dari kanan pada posisi $i$ adalah

```math
\operatorname{digit}_b(a,i)
=q(a,b^i)-b\,q\bigl(q(a,b^i),b\bigr).
```

Seluruh selisih di sini tidak negatif, karena itu sama dengan sisa pembagian $q(a,b^i)$ oleh $b$. Dengan pangkat dan pembagian bulat yang PR, fungsi digit juga PR. Misalnya digit posisi 2 dari 5837 pada basis 10 adalah 8. Pembacaan daftar prima dan pembacaan digit posisi adalah dua teknik berbeda yang keduanya bisa diterapkan.

### Pengodean mesin dan konfigurasi yang lengkap

Agar predikat komputasi dapat dibangun dengan jelas, kita pilih model mesin Turing deterministik berpita satu arah ke kanan. Sel bernomor $0,1,2,\ldots$. Kepala tidak boleh bergerak ke indeks negatif. Simbol kosong bernomor 0; simbol masukan unary bernomor 1. Suatu masukan $x$ ditulis dalam $x+1$ simbol 1, mulai sel 0.

Kita memilih konvensi gerak: $0$ untuk tetap, $1$ kanan, $2$ kiri. Mesin sah mempunyai $Q\ge2$ keadaan bernomor $0,\ldots,Q-1$, dengan 0 keadaan awal dan $Q-1$ keadaan berhenti. Pita memiliki $S\ge2$ simbol bernomor $0,\ldots,S-1$.

Satu instruksi mempunyai bentuk

```math
(q,a,q',b,d).
```

Maknanya: ketika keadaan $q$ membaca simbol $a$, tulis simbol $b$, ganti keadaan menjadi $q'$, lalu bergerak menurut $d$.

Dengan demikian, program berkode

```math
z=E(Q,S,E(r_0,\ldots,r_{m-1})),
```

di mana masing-masing $r_i$ adalah kode daftar lima komponen instruksi.

Uji program sah:

1. Periksa ketiga tingkat daftar: kepala program mempunyai tiga entri, daftar instruksi sah, dan setiap instruksi mempunyai lima entri.
2. Periksa $Q,S$ memenuhi batas dan semua keadaan, simbol, serta gerak dalam rentang yang ditentukan.
3. Pastikan tidak ada instruksi dengan keadaan asal berhenti $Q-1$.
4. Pastikan untuk setiap pasangan keadaan nonterminal $q$ dan simbol $a$, ada tepat satu instruksi yang mempunyai pasangan asal $(q,a)$. Mesin kita deterministik dan tabel transisinya lengkap sebelum berhenti.

Setiap tahap menggunakan entri dan panjang PR, perbandingan, jumlah indikator, serta kuantor berbatas. Misalnya banyak instruksi sumber pasangan $(q,a)$ dihitung sebagai jumlah indikator per pasangan atas semua instruksi. Kondisi tepat satu cukup diuji dengan kesamaan terhadap 1.

Uji lintas pasangan mempunyai batas $Q$ dan $S$, keduanya hasil dekode PR. Bahkan jika kode rusak, fungsi pembacanya total; hasil validasi tetap 0. Jadi predikat $\operatorname{Prog}(z)$ PR.

Konvensi kelengkapan tidak mengurangi kemampuan komputasi: tabel parsial dapat dilengkapi dengan keadaan berhenti yang sesuai semantik atau keadaan sink yang berulang tanpa berhenti, tergantung arti instruksi yang hilang pada model asal. Pergerakan kiri dari sel 0 sendiri kita definisikan tetap di sel 0. Mesin satu arah cukup menurut hasil simulasi pada PCO06.04.

### Menulis konfigurasi dalam jendela berhingga

Sebagian besar pita berisi blank. Setelah berhingga langkah hanya berhingga sel yang dapat dikunjungi. Untuk memverifikasi sebuah komputasi lengkap, kita simpan jendela sel $0,\ldots,W-1$, dan mensyaratkan semua sel di luar jendela bernilai blank.

Kode satu konfigurasi ialah

```math
C=E(q,h,E(c_0,\ldots,c_{W-1})).
```

Di sini $h$ indeks kepala dan $c_j$ simbol sel ke-$j$. Seluruh sejarah memakai jendela lebar sama $W\ge1$. Jendela hanyalah artefak pemeriksaan, bukan batas kemampuan mesin.

Predikat konfigurasi sah relatif pada program $z$ dan lebar $W$ menguji bahwa ada tiga komponen, $q<Q$, $h<W$, daftar pita mempunyai tepat $W$ entri, dan semua simbol $c_j<S$.

Karena semuanya menggunakan operasi PR dan batas PR, predikat konfigurasi sah juga PR.

Mengapa kita tidak membutuhkan batas global $W$ berdasarkan hanya $z$ dan $x$? Komputasi bisa berlangsung selama waktu yang tidak dapat dibatasi secara komputabel untuk semua program yang berhenti. Tetapi untuk memeriksa satu kandidat sejarah tertentu, lebar $W$ diberikan di dalam kode kandidat. Semua pemeriksaan kandidat tetap berbatas.

### Satu langkah sah sebagai predikat PR

Misalkan $C$ dan $C'$ konfigurasi dengan lebar $W$. Untuk memeriksa bahwa mesin benar-benar bergerak dari $C$ ke $C'$, kita harus melihat lebih dari sekadar keadaan mesin.

Pertama, periksa keduanya sah. Pastikan $q$ pada $C$ bukan keadaan berhenti.

Cari di daftar instruksi program pasangan asal $(q,c_h)$. Validitas program menjamin tepat satu. Pencarian dilakukan hanya sampai jumlah instruksi, bukan sampai tak berhingga.

Misalkan instruksi hasil pencarian $(q,c_h,\widehat q,b,d)$. Maka kita menuntut:

```math
\begin{aligned}
q'&=\widehat q,\\
h'&=
\begin{cases}
h,&d=0,\\
h+1,&d=1,\\
h\mathbin{\dotminus}1,&d=2,
\end{cases}\\
h'&<W,\\
c'_j&=
\begin{cases}
b,&j=h,\\
c_j,&j\ne h,
\end{cases}
\quad (0\le j<W).
\end{aligned}
```

Periksa seluruh sel, termasuk sel yang tidak ditulis. Bila salah satu sel yang tidak disentuh berubah, kandidat tidak sah.

Batas $h'<W$ menolak jejak yang memotong gerak keluar jendela. Karena semua sel luar jendela awalnya blank dan tidak pernah dikunjungi selama jejak yang lolos, representasi berhingga tepat mewakili pita tak terbatas pada langkah-langkah tersebut.

Predikat $\operatorname{Step}(z,W,C,C')$ PR. Kita tidak mengasumsikan fakta ini. Operasinya adalah:

- Pembacaan daftar, entri, dan panjang yang sudah dibuktikan PR.
- Pencarian instruksi yang sudah berbatas panjang tabel.
- Perbandingan, pengurangan terpotong, dan seleksi kasus PR.
- Konjungsi berbatas $W$ atas kesamaan semua simbol pita.

Tidak ada pencarian tak berbatas dalam satu pemeriksaan.

### Sejarah komputasi terminal sebagai saksi

Kata *history* pada konteks formal berarti daftar konfigurasi berurutan. Ia bukan sekadar catatan kegiatan informal.

Kode sejarah adalah bilangan

```math
y=E(W,E(C_0,C_1,\ldots,C_t)).
```

Kita tulis $T(z,x,y)$ jika kode $z$ merupakan program sah dan kode $y$ merupakan sejarah terminal mesin itu pada masukan $x$.

Definisi lengkap:

- $z$ program sah; $y$ daftar dua komponen; $W\ge x+1$ dan $W\ge1$.
- Komponen kedua adalah daftar konfigurasi sah yang tidak kosong.
- $C_0$ berada pada keadaan awal 0, kepala 0, sel $0,\ldots,x$ berisi 1 dan semua sel sisanya blank.
- Untuk setiap indeks $i<t$, $\operatorname{Step}(z,W,C_i,C_{i+1})$ benar.
- $C_t$ berada pada keadaan berhenti $Q-1$.

Kondisi langkah melarang keadaan berhenti di tengah jejak. Maka sejarah tidak dapat disambung secara sembarangan setelah mesin halting.

Semua daftar di sini dapat salah format. Kita tidak menganggap daftar luar sah mengimplikasikan daftar dalam sah. Setiap tingkat diperiksa.

Uji inisialisasi PR karena hanya menguji $W$ sel, dan cek terminal PR karena membaca komponen keadaan terakhir. Jumlah langkah $t$ didapat dari panjang daftar dikurangi 1. Jika panjangnya nol, definisi menolak lebih dahulu. Uji seluruh konfigurasi dan langkah menggunakan kuantor berbatas.

**Teorema.** $T(z,x,y)$ adalah predikat rekursif primitif.

Bukti: konjungsi dari predikat program, bentuk kode, konfigurasi awal, semua konfigurasi, semua langkah dan konfigurasi terminal adalah komposisi operasi PR serta kuantor berbatas PR yang dibangun sebelumnya. Tidak ada minimalisasi tak berbatas. Dengan demikian indikator $[T(z,x,y)]$ total dan PR.

Untuk masukan n-ary dengan $n$ tetap, gunakan blok unary $1^{x_j+1}$ dipisah simbol pemisah bernomor 2; gunakan alfabet sekurang-kurangnya tiga simbol. Panjang input adalah jumlah panjang blok ditambah $n-1$ pemisah, suatu fungsi PR. Posisi batas setiap blok diperoleh dari jumlah berhingga sebelumnya. Ganti uji konfigurasi awal menurut format ini. Argumen pada seluruh komponen lain tidak berubah, sehingga predikat $T_n(z,x_1,\ldots,x_n,y)$ juga PR.

Ini adalah konstruksi rinci dari klaim K17 p285. K17 merujuk Davis (1958) untuk rincian konstruksi; kita memakai format orisinal, bukan mengasumsikan setiap detail buku tersebut tersedia.

### Contoh sejarah yang dapat diperiksa

Ambil program dua keadaan, alfabet $\{0,1\}$, dengan instruksi:

| Keadaan | Baca | Keadaan berikut | Tulis | Gerak |
|---:|---:|---:|---:|---|
| 0 | 0 | 1 | 1 | tetap |
| 0 | 1 | 1 | 0 | tetap |

Karena keadaan 1 adalah terminal, tabel lengkap pada keadaan 0. Program berkode $z=E(2,2,E(E(0,0,1,1,0),E(0,1,1,0,0)))$.

Pada masukan $x=1$, pilih $W=3$:

| Indeks konfigurasi | Keadaan | Kepala | Isi sel 0,1,2 |
|---:|---:|---:|---|
| 0 | 0 | 0 | 1,1,0 |
| 1 | 1 | 0 | 0,1,0 |

Kode konfigurasi awal adalah $E(0,0,E(1,1,0))$. Kode konfigurasi akhir adalah $E(1,0,E(0,1,0))$.

Susun $y$ dengan $E(3,E(C_0,C_1))$. Predikat $T(z,1,y)$ benar: input sesuai, instruksi untuk simbol 1 menulis 0, kepala tetap, sel 1/2 tidak berubah, dan keadaan terminal dicapai.

Sekarang ubah isi akhir menjadi $(0,0,0)$. Mesin hanya menulis sel 0, sehingga perubahan sel 1 tidak sah. Predikat akan menolak.

Ubah keadaan akhir menjadi 0 dengan pita benar. Uji transisi dan terminal menolak.

Pertahankan konfigurasi awal saja. Ini prefiks yang mungkin benar, tetapi bukan saksi berhenti.

> **Wawasan epistemologis.** Validitas sebuah sejarah berhingga dapat diperiksa sepenuhnya. Keberadaan sejarah berhenti belum tentu dapat diputuskan: yang pertama adalah pertanyaan tentang satu saksi yang diberikan, yang kedua tentang semua bilangan kandidat.

## PCO07.12 — Fungsi universal melalui minimalisasi sejarah

### Dari pemeriksa saksi ke komputasi parsial

Kita sudah membuktikan $T$ bersifat PR. Untuk mesin deterministik yang berhenti, pasti ada sejarah terminal dengan jendela berhingga yang memuat semua sel yang pernah digunakannya.

Sebaliknya, bila $T(z,x,y)$ benar, pemeriksaan awal dan langkah memastikan semua konfigurasi memang jejak nyata mesin. Ini dapat dibuktikan dengan induksi pada indeks:

- Basis: $C_0$ tepat konfigurasi awal.
- Langkah: bila $C_i$ cocok dengan konfigurasi nyata, uji $\operatorname{Step}$ memaksa $C_{i+1}$ cocok dengan hasil transisi deterministik berikutnya.
- Akhir: $C_t$ terminal, jadi mesin berhenti.

Maka dengan konvensi bahwa kode program rusak tidak mewakili mesin,

```math
\operatorname{Halt}(z,x)
\iff \exists y\ T(z,x,y).
```

Perhatikan kuantor terakhir tanpa batas. Predikat dalamnya PR, tetapi kuantifikasi eksistensial tak berbatas dapat menghasilkan predikat yang tidak dapat diputuskan.

Kata *minimalisasi* bermakna pencarian nilai terkecil. Kita definisikan

```math
H(z,x)=\mu y\,\bigl(1-[T(z,x,y)]\bigr).
```

Notasi $\mu y\,F(y)$ berarti mencari $y$ terkecil dengan $F(y)=0$. Di sini konvensi 0 berarti sukses bagi operator minimalisasi: $1-[T]$ bernilai 0 saat $T$ benar.

Karena $[T]$ total, setiap uji kandidat selesai. Namun secara keseluruhan:

- Jika mesin berhenti, suatu kandidat pasti sah. Pencarian dari 0, 1, 2, dan seterusnya akan sampai pada kandidat terkecil yang sah.
- Jika mesin tidak berhenti, semua kandidat ditolak. Tidak ada hasil akhir.
- Jika kode program rusak, semua kandidat ditolak juga.

Kita menyebut $H$ fungsi parsial rekursif. PR adalah kelas total; minimalisasi tak berbatas menambahkan kemungkinan hasil tidak terdefinisi. Notasi $H(z,x)\uparrow$ berarti tidak terdefinisi, sedangkan $H(z,x)\downarrow$ berarti terdefinisi.

Kesalahan umum adalah menganggap bilangan kode terkecil = jumlah langkah terkecil. Tidak. Kode itu mencakup ukuran jendela, isi konfigurasi, dan struktur bersarang. Urutan numerik kode tidak dirancang sebagai urutan waktu eksekusi.

### Ekstraksi hasil dari sejarah akhir

Minimalisasi tadi memberi **kode sejarah**, bukan nilai keluaran mesin. Untuk memperoleh fungsi universal, kita perlu mengekstrak keluaran dari konfigurasi terakhir.

Gunakan konvensi keluaran unary: hasil $k$ direpresentasikan oleh $k+1$ simbol 1. Untuk membuat fungsi total di luar format normal, kita definisikan keluaran mesin berhenti sebagai jumlah simbol 1 pada pita dikurangi 1 secara terpotong. Mesin yang ingin menghitung suatu fungsi biasanya dinormalisasi untuk meninggalkan $k+1$ simbol 1 dan menghapus penanda tambahan. Bila mesin berhenti dengan nol simbol 1, aturan keluaran kita memberi nilai default 0. Ini keputusan format eksplisit, bukan klaim bahwa nol simbol 1 adalah format unary historis $k+1$ untuk nol.

Pada sejarah sah $y$:

1. Baca lebar $W=D(y,0)$.
2. Baca kode daftar riwayat $B=D(y,1)$.
3. Baca konfigurasi terakhir $C=D(B,L(B)\mathbin{\dotminus}1)$.
4. Baca kode isi pita $A=D(C,2)$.
5. Hitung indikator simbol 1 pada semua sel.
6. Kurangi hasil hitungan dengan 1 secara terpotong.

```math
U_{\text{out}}(y)=
\left(\sum_{j=0}^{W-1}[D(A,j)=1]\right)
\mathbin{\dotminus}1.
```

Sebelum tiap pembacaan, cek panjang dan bentuk daftar yang diperlukan. Untuk kode bentuk rusak, tetapkan hasil default 0. Kita tidak perlu memverifikasi ulang $T(z,x,y)$ di dalam $U_{\text{out}}$, karena $H(z,x)$ hanya mengembalikan sejarah yang sudah lulus $T$.

Semua operasi $U_{\text{out}}$ berbatas panjang dan lebar yang dibaca, menggunakan PR. Jadi $U_{\text{out}}$ sendiri total dan PR.

Inilah alasan kita tidak dapat sekadar menyebut sebuah proyeksi komponen pertama, tanpa mendefinisikan struktur kode. K17 p285 menuliskan ekstraksi dengan notasi $u_{11}$ dalam formula universal. Pada format pengodean yang kita gunakan, mengambil satu komponen luar tidak menghasilkan nilai keluaran. Kita menggantinya dengan pembacaan bersarang dan penghitungan unary yang terbukti PR. Pernyataan universal sumber tetap sah dengan operasi ekstraksi yang tepat.

Jika dua sejarah sah memiliki lebar jendela berbeda, isi pita nyata di luar sel yang pernah dipakai tetap blank. Maka penghitungan simbol 1 memberi hasil sama. Pada mesin deterministik, semua sejarah terminal sah untuk masukan yang sama mempunyai jejak komputasi nyata yang identik, dengan kemungkinan padding blank yang berbeda.

Pada contoh sebelumnya, hasil akhir $(0,1,0)$ mengandung satu simbol 1. Maka $U_{\text{out}}(y)=0$. Jika sejarah menambahkan tiga blank di sebelah kanan pada semua konfigurasi, hasil tetap 0.

### Rumus universal dan pembuktian kesetaraan

Definisikan fungsi universal parsial

```math
U(z,x)\simeq U_{\text{out}}\bigl(H(z,x)\bigr).
```

Tanda $\simeq$ berarti kesetaraan parsial (Kleene equivalence): kedua ruas sama jika terdefinisi, dan keduanya tidak terdefinisi pada kasus yang sama.

Karena $H$ parsial rekursif dan $U_{\text{out}}$ PR, komposisi tersebut parsial rekursif. Jika $M$ adalah program sah berkode $z_M$ dan $\varphi_M(x)$ adalah hasilnya menurut konvensi keluaran, berlaku

```math
U(z_M,x)\simeq\varphi_M(x).
```

**Bukti dua arah.**

Jika $\varphi_M(x)$ terdefinisi, mesin berhenti setelah berhingga langkah. Pilih jendela yang cukup besar, kodekan urutan seluruh konfigurasi, dan peroleh $y$ yang memenuhi $T$. Minimalisasi menghasilkan suatu sejarah sah, dan ekstraksi menghasilkan keluaran yang sama. Jadi $U(z_M,x)$ terdefinisi dan sama dengan $\varphi_M(x)$.

Jika $U(z_M,x)$ terdefinisi, komposisi ketat menuntut $H(z_M,x)$ terdefinisi. Ada sejarah terminal sah. Bukti induksi sebelumnya memaksa mesin benar-benar berhenti, dan ekstraksi mengambil hasil kondisi terminal tersebut. Jadi $\varphi_M(x)$ terdefinisi dan sama.

Jika keduanya tidak terdefinisi, persamaan parsial masih berlaku.

Untuk setiap fungsi parsial komputabel dengan masukan unary, terdapat mesin yang dapat menghitungnya dalam format ini: mesin Turing asal disimulasikan, lalu pada saat hasil tersedia, hasil diterjemahkan ke format unary dan mesin berhenti. Penerjemah keluarannya efektif dan selesai untuk hasil berhingga. Normalisasi tidak membuat mesin yang tidak berhenti menjadi berhenti.

Kita memperoleh jembatan rekursi dari komputasi mesin, bukan sekadar mengutip teorema kesetaraan.

Arah sebaliknya diperoleh dengan menunjukkan mesin dapat menghitung fungsi awal, komposisi, rekursi primitif, serta minimalisasi. Komposisi mensimulasikan subfungsi secara berurutan; rekursi primitif mempunyai jumlah tahapan yang ditentukan oleh masukan; minimalisasi menguji kandidat berturut-turut dan berhenti saat nol pertama. Apabila sebuah subfungsi yang wajib dihitung tidak terdefinisi, simulasi juga tidak selesai.

Akibatnya fungsi parsial rekursif dan fungsi yang dihitung mesin Turing menentukan kelas yang sama. K8, Ch8 p53, memberi konstruksi serupa menggunakan kode konfigurasi mesin register dan fungsi langkah PR, lalu minimalisasi waktu berhenti dan pembacaan register keluaran. K8 menyatakan detail pembuktian fungsi langkah dalam uraian itu tidak diberikan; bab ini membuktikan pemeriksaan langkah melalui format kita sendiri.

K8 melakukan minimalisasi **waktu langkah** pada konfigurasi yang dihitung, sedangkan pendekatan K17 menggunakan minimalisasi **kode sejarah**. Keduanya dapat memulihkan hasil mesin, tetapi bilangan yang dicari mempunyai makna berbeda.

### Mengapa mesin universal tidak merupakan pemutus berhenti?

Mesin universal mempunyai kemampuan menjalankan setiap program yang diberikan. Ini tidak berarti ia dapat memprediksi hasil program tersebut tanpa batas waktu.

Ambil fungsi karakteristik hipotetis berikut dengan urutan argumen $(z,x)$:

```math
B(z,x)=
\begin{cases}
1,&\exists y\ T(z,x,y),\\
0,&\text{tidak ada }y\text{ yang memenuhi }T(z,x,y).
\end{cases}
```

Secara matematis, fungsi total ini ada. Tetapi apakah ia komputabel?

Andaikan $B$ total rekursif. Definisikan fungsi parsial $g(x)$ sebagai 0 jika $B(x,x)=0$, dan tidak terdefinisi jika $B(x,x)=1$.

Karena $B$ diasumsikan komputabel, $g$ dapat dihitung: hitung $B(x,x)$; berhenti dengan hasil 0 pada kasus pertama; ulangi selamanya pada kasus kedua. Maka ada program dengan kode $e$ yang menghitung $g$.

Substitusi $x=e$:

```math
\begin{aligned}
g(e)\downarrow
&\iff B(e,e)=0\\
&\iff \varphi_e(e)\uparrow\\
&\iff g(e)\uparrow.
\end{aligned}
```

Kontradiksi. Maka $B$ bukan fungsi total rekursif.

Ini adalah versi aritmetika dari diagonal pada masalah berhenti, sesuai K17 Appendix §2.6 p285. Urutan argumen di sumber adalah masukan dahulu lalu kode; bab ini memakai kode dahulu secara tetap. Pada semua kasus kode rusak ditafsirkan sebagai tidak mewakili mesin. Diagonal menggunakan $e$ kode program sah, sehingga konvensi kode rusak tidak memengaruhi kontradiksi.

Kita juga dapat menyatakan hasil menarik: tidak mungkin ada batas komputabel total $b(z,x)$ yang menjamin bahwa bagi setiap program sah yang berhenti terdapat sejarah valid dengan kode $y\le b(z,x)$. Jika batas universal semacam itu ada, kita cukup memeriksa semua kandidat sampai batas itu. Hasil positif atau negatif selalu selesai dan tepat. Ini akan memutuskan masalah berhenti, bertentangan dengan teorema.

Batas bagi **satu** program tertentu dapat tersedia melalui analisis khusus. Yang mustahil ialah batas komputabel universal tersebut untuk semua program dan masukan.

### Ringkasan konsep

| Objek | Total atau parsial? | Sifat |
|---|---|---|
| $D(r,i)$ dengan default | Total | PR |
| $\operatorname{Prog}(z)$ | Total indikator | PR |
| $\operatorname{Step}(z,W,C,C')$ | Total indikator | PR |
| $T(z,x,y)$ | Total indikator | PR |
| $U_{\text{out}}(y)$ | Total | PR |
| $H(z,x)$ | Parsial | Rekursif parsial |
| $U(z,x)$ | Parsial | Rekursif parsial, universal |
| $B(z,x)$ | Total | Tidak komputabel |

Kesimpulan utama: ketakterputusan tidak muncul karena operasi bilangan prima sulit atau karena satu jejak mustahil diperiksa. Ia muncul ketika kita menuntut keputusan tuntas terhadap keberadaan jejak pada ruang pencarian yang tidak mempunyai batas komputabel universal.

Tesis Church–Turing menghubungkan konsep prosedur efektif informal dengan model formal. Kesetaraan fungsi rekursif parsial dan mesin Turing adalah teorema matematis; klaim bahwa model itu mencakup setiap prosedur efektif adalah tesis. K17 p286 membedakan keduanya. Pembuktian kita berlaku dalam model formal, bukan pembuktian empiris tentang semua benda fisik.

## Latihan bertingkat

Untuk semua soal, gunakan definisi $E$ modern kecuali jika disebutkan kode historis $G$. Periksa format sebuah bilangan sebelum menganggapnya kode.

### Tingkat A — Membaca kode

**1.** Hitung $E(1,0)$.

**2.** Hitung $E(0,2,1)$.

**3.** Dekode bilangan 54.

**4.** Dekode bilangan 360.

**5.** Apakah 50 kode daftar sah? Jelaskan.

**6.** Tentukan panjang dan isi daftar berkode 1.

**7.** Jelaskan mengapa 0 tidak dapat menjadi kode daftar.

**8.** Hitung $E(2,0)$ dan bandingkan dengan $E(2)$.

**9.** Dalam kode historis K17, hitung $G(LR)$ dan $G(RL)$. Mengapa urutan berpengaruh?

**10.** Dekode $E(E(0),E(1))$ hingga memperoleh dua daftar terdalam.

**11.** Sebuah program mempunyai tiga instruksi yang berbeda. Berapa urutan penyimpanan yang mungkin tanpa aturan kanonik? Apakah semua urutan itu menghitung fungsi yang berbeda?

**12.** Mengapa kode yang hanya berbentuk produk $p_i^{a_i}$ (tanpa menambah 1 pada pangkat) tidak injektif untuk daftar bilangan asli dengan panjang bebas? Beri contoh.

### Tingkat B — Fungsi rekursif primitif dan pemeriksa

**13.** Tentukan $v_2(180)$, $v_3(180)$, $v_5(180)$, dan $v_7(180)$.

**14.** Gunakan definisi jumlah indikator untuk menghitung $v_3(81)$ tanpa menyatakan faktorisasi terlebih dahulu.

**15.** Mengapa batas $r$ dalam perhitungan $v_p(r)$ aman untuk $r>0$? Buktikan.

**16.** Hitung $L(70)$. Apakah kode itu sah? Gunakan uji dukungan prima tanpa celah.

**17.** Buat fungsi karakteristik PR untuk predikat 'terdapat bilangan $j$ dalam interval $0,\ldots,n$ yang memenuhi $j^2=x$'. Tidak perlu membuktikan setiap operasi aritmetika dasar ulang.

**18.** Tunjukkan bahwa predikat 'setiap bilangan pada daftar sah $r$ lebih kecil dari $b$' bersifat PR, termasuk daftar kosong dan kode rusak.

**19.** Jelaskan mengapa uji prima dapat dibatasi pada $d<m$ dan mengapa bilangan prima berikutnya dapat dicari sampai $m!+1$ bila $m$ prima.

**20.** Dengan rumus pembacaan digit posisi, hitung digit posisi 3 pada 69304 dalam basis 10; posisi 0 adalah paling kanan.

**21.** Dengan basis 2, hitung digit posisi 2 pada 13 menggunakan pembagian bulat.

**22.** Buat definisi PR bagi predikat 'daftar $r$ sah dan berisi tepat dua angka 7'. Jelaskan mengapa fungsi entri default tidak akan memberi positif palsu pada kode rusak.

**23.** Tunjukkan bahwa panjang daftar valid berkode $r$ tidak melebihi $r$; apakah ini berarti kode daftar efisien secara ruang?

**24.** Seorang murid mengusulkan memeriksa setiap kandidat pembagi $d$ tanpa batas sampai menemukan suatu pembagi yang bukan 1 dan bukan $m$. Jika $m$ prima, apa masalahnya? Perbaiki dengan predikat PR.

### Tingkat C — Program, konfigurasi, dan sejarah

Untuk soal 25–34, gunakan mesin $M$ berikut: $Q=2$, $S=2$. Keadaan 0 membaca 0 lalu menulis 1, bergerak kanan, dan masuk keadaan 1. Keadaan 0 membaca 1 lalu tetap menulis 1, bergerak kanan, dan masuk keadaan 1. Keadaan 1 terminal.

**25.** Tuliskan kedua instruksi sebagai tuple lima entri dan bentuk kode program $z_M$ tanpa menghitung seluruh produk desimal.

**26.** Untuk masukan $x=2$ dan $W=4$, tuliskan konfigurasi awal.

**27.** Tentukan konfigurasi akhir untuk soal 26.

**28.** Gunakan lebar $W=3$ untuk masukan yang sama. Apakah sejarah terminal masih dapat diterima? Mengapa?

**29.** Untuk masukan $x=0$, pilih $W=1$. Mengapa konfigurasi awal sah tetapi tidak dapat mempunyai langkah sah yang berakhir pada jendela itu?

**30.** Pilih $W=2$ pada soal 29 dan tuliskan sejarah yang sah.

**31.** Jika konfigurasi akhir pada soal 30 diperpanjang dengan sel 1 berubah dari 0 menjadi 1, sementara data lain tetap, apakah saksi tetap sah? Nyatakan uji yang gagal.

**32.** Pada soal 30 seseorang menambahkan satu konfigurasi lagi sesudah terminal. Apakah ini sejarah terminal sah?

**33.** Tambahkan instruksi ketiga ke $M$ yang sumbernya juga $(0,1)$, tetapi geraknya tetap. Apakah program sah menurut definisi kita? Beri alasan aritmetika.

**34.** Hapus instruksi dengan sumber $(0,0)$ dari $M$. Mesin masih mungkin berjalan pada input unary positif. Apakah kode mesin memenuhi predikat $\operatorname{Prog}$? Jelaskan mengapa.

**35.** Mesin baru mempunyai satu keadaan kerja dan satu terminal dengan dua simbol. Kedua instruksi keadaan kerja mempertahankan simbol dan kepala, lalu kembali ke keadaan kerja. Tunjukkan tidak ada $y$ yang memenuhi $T(z,0,y)$, tanpa menguji kode satu per satu.

**36.** Tunjukkan bahwa pemeriksaan $\operatorname{Step}$ wajib membandingkan seluruh sel selain kepala, bukan hanya isi sel kepala dan keadaan. Gunakan contoh kontra dari urutan konfigurasi.

### Tingkat D — Minimalisasi, universalitas, dan batas

**37.** Misalkan sebuah predikat total $P(y)$ benar tepat saat $y=6$ atau $y=9$. Berapa $\mu y(1-[P(y)])$? Jelaskan hasil bila $P$ selalu salah.

**38.** Jelaskan perbedaan minimalisasi kode sejarah dengan minimalisasi waktu langkah menggunakan dua sejarah dari program yang sama tetapi lebar jendela berbeda.

**39.** Pada sejarah terminal sah yang mempunyai pita $(1,0,1,1,0,0)$, hitung $U_{\text{out}}$. Apa hasil jika tiga blank tambahan disertakan?

**40.** Buktikan bahwa jika $U(z,x)\downarrow$, maka $T(z,x,y)$ benar untuk suatu $y$. Jangan menggunakan dugaan bahwa semua kode adalah program.

**41.** Apakah fungsi total $U_{\text{out}}$ menjadikan $U$ total? Jelaskan melalui aturan komposisi parsial.

**42.** Andaikan ada algoritma yang selalu berhenti dan menentukan apakah kandidat $y$ adalah kode sejarah terminal. Apakah ini memutuskan masalah berhenti untuk setiap $z,x$? Jelaskan peran kuantor.

**43.** Bedakan kedua klaim: (a) setiap mesin yang berhenti mempunyai suatu kode sejarah valid; (b) ada fungsi PR yang memberi batas kode semua mesin yang berhenti pada semua input. Mana benar? Mana mustahil, dan mengapa?

**44.** Jika $T(z,x,y)$ salah untuk semua kandidat $y\le10^9$, dapatkah kita menyimpulkan mesin tidak berhenti? Berikan alasan secara formal.

**45.** Definisikan fungsi indikator keberadaan sejarah sah berukuran kode kurang atau sama dengan $k$. Tunjukkan fungsi ini PR. Apakah limit titik demi titiknya saat $k$ tak berbatas juga PR?

**46.** Misalkan seseorang menetapkan $H=0$ jika tidak ada sejarah yang sah. Ia mengklaim $H$ sekarang total PR. Tunjukkan bagaimana klaim ini menghasilkan pemutus masalah berhenti.

**47.** Pada konstruksi versi n-ary, hitung panjang pita input untuk $(0,3,1)$, dengan pengodean blok $1^{x_j+1}$ dan satu pemisah di antara setiap dua blok. Buat urutan simbol dengan 2 sebagai pemisah.

**48.** Bandingkan kode program, kode masukan, kode konfigurasi, dan kode sejarah. Mengapa semuanya bilangan asli tetapi memerlukan aturan pemeriksaan berbeda?

**49.** Jelaskan mengapa fakta bahwa suatu predikat periksa dapat diprogram tidak cukup untuk membuktikannya PR. Apa yang membuat pembuktian $T$ lebih kuat?

**50.** Buktikan bahwa tidak ada total fungsi komputabel $b(z,x)$ yang membatasi kode saksi terkecil bagi setiap pasangan program/input yang berhenti.

## Evaluasi bab

Kerjakan sebelum membaca pembahasan. Setiap butir dinilai 4 poin: 1 untuk definisi/interpretasi, 2 untuk langkah yang sah, 1 untuk kesimpulan. Target 32/40 dan minimal 3 poin per butir 6, 7, 9, 10. Jika belum, kerjakan kembali kelompok latihan yang bersangkutan.

**E1.** Hitung dan dekode ulang $E(3,0,2)$. Tunjukkan apakah kode 98 sah. Apa perbedaan antara daftar kosong dan daftar satu entri nol dalam kode?

**E2.** Buktikan bahwa $E$ injektif dan berikan dua bilangan bulat positif yang tidak termasuk jangkauannya. Jelaskan mengapa kriteria keabsahan diperlukan.

**E3.** Buat fungsi PR yang mengembalikan indeks entri pertama bernilai 4 dalam daftar sah $r$, dengan sentinel $L(r)$ jika tidak ada entri tersebut. Tentukan kebijakan untuk kode rusak.

**E4.** Jelaskan konstruksi PR untuk $p_i$ secara induktif dan nyatakan batas eksplisit pencarian prima berikutnya. Mengapa argumen ini tidak membutuhkan masalah berhenti?

**E5.** Suatu mesin $Q=2,S=2$ memiliki instruksi $(0,0,1,0,0)$ dan $(0,1,1,0,2)$. Pada input $x=1$ dan $W=3$, tuliskan sejarah terminal. Apa yang terjadi dengan kepala yang awalnya di sel 0? Hitung keluaran.

**E6.** Uraikan bukti bahwa $\operatorname{Step}$ dan $T$ adalah PR, termasuk cara memeriksa sel tidak disentuh, penolakan struktur rusak, serta batas semua kuantor.

**E7.** Buktikan bahwa mesin berhenti jika dan hanya jika ada bilangan $y$ yang lolos $T$. Pisahkan arah membangun saksi dan arah memverifikasi saksi.

**E8.** Jelaskan konstruksi yang benar untuk $U_{\text{out}}$ melalui pembacaan kode bersarang. Mengapa membaca komponen pertama dari $y$ tidak memberi keluaran mesin?

**E9.** Turunkan $U(z,x)$ melalui minimalisasi $T$ dan lakukan pembuktian kesetaraan parsial dengan $\varphi_z(x)$ untuk kode program sah.

**E10.** Andaikan tabel fungsi total $B(z,x)$ dapat dihitung dan memberi 1 tepat saat ada sejarah terminal. Bentuk fungsi diagonal yang kontradiktif; lalu kaitkan hasilnya dengan kemustahilan batas pencarian saksi universal.

## Pembahasan latihan

### Tingkat A

**1.** Pangkat pada prima pertama adalah 2 dan prima kedua 1. Maka $E(1,0)=2^2\cdot3=12$. Faktor 3 tetap menyimpan entri nol yang berada pada akhir daftar.

**2.** Pangkatnya berturut 1, 3, dan 2. Produk $2\cdot27\cdot25=1350$.

**3.** $54=2^1 3^3$. Semua prima awal sampai 3 hadir. Kurangi pangkat dengan 1: daftar $(0,2)$.

**4.** $360=2^3 3^2 5^1$. Prima 2, 3, dan 5 hadir tanpa celah. Daftar $(2,1,0)$.

**5.** Tidak. $50=2\cdot5^2$; prima 3 tidak hadir dalam dukungan sebelum prima 5. Daftar berkode memiliki semua prima dari indeks 0 sampai panjang dikurangi 1.

**6.** 1 adalah hasil kali kosong, jadi panjang nol dan daftar kosong. Semua fungsi pembaca entri mengembalikan default, bukan elemen sebenarnya.

**7.** Setiap prima dan pangkat yang digunakan memberikan faktor bulat positif. Produk faktor positif dan produk kosong (1) tidak pernah 0.

**8.** $E(2,0)=2^3\cdot3=24$, sedangkan $E(2)=8$. Entri nol akhir tetap terdeteksi sebagai faktor 3.

**9.** $G(LR)=2^5 3^3=864$; $G(RL)=2^3 3^5=1944$. Urutan mengubah prima yang dipangkatkan dengan bilangan masing-masing simbol.

**10.** $E(0)=2$, $E(1)=4$, sehingga kode luar adalah $E(2,4)=2^3 3^5=1944$. Dekode luar menjadi $(2,4)$. Kemudian 2 menjadi $(0)$ dan 4 menjadi $(1)$. Kebetulan hasil numerik sama dengan $G(RL)$ tidak berarti kedua maknanya sama: formatnya berbeda.

**11.** Ada $3!=6$ kemungkinan urutan daftar. Jika aturan transisi deterministik dan instruksi benar-benar himpunan yang sama, urutan tidak mengubah fungsi komputasi. Kode kanonik dapat ditentukan dengan pengurutan, tetapi tidak menyatukan semua program berbeda yang kebetulan mempunyai fungsi sama.

**12.** Jika pangkat memakai entri asli tanpa tambahan 1, daftar $(1)$ dan $(1,0)$ sama-sama berkode 2 karena $3^0=1$. Panjang tidak lagi dapat dipulihkan. Penambahan 1 mencegah hilangnya entri nol.

### Tingkat B

**13.** $180=2^2 3^2 5$. Jadi $v_2=2$, $v_3=2$, $v_5=1$, dan $v_7=0$.

**14.** Pangkat $3^1,3^2,3^3,3^4$ berturut-turut 3, 9, 27, 81; semuanya membagi 81. Pangkat ke-5 lebih besar dari 81, dan pangkat berikut juga lebih besar. Maka jumlah indikator dari $k=1$ sampai 81 adalah 4.

**15.** Untuk $p\ge2$, $p^k\ge k+1$ bagi setiap $k\ge0$ (induksi: $p^{k+1}\ge2(k+1)\ge k+2$). Jika $p^k$ membagi $r>0$, $p^k\le r$. Maka $k\le r-1$, sehingga batas yang digunakan, $r$, aman. Batas yang tidak tajam tetap benar.

**16.** Faktor prima 70 adalah 2,5,7, sehingga $L(70)=3$. Uji untuk indeks 1 meminta $v_3(70)>0$, tetapi pangkatnya nol. Kode tidak sah.

**17.** Gunakan

```math
F(x,n)=\operatorname{sg}\left(\sum_{j=0}^{n}[j^2=x]\right).
```

Kuadrat dan kesamaan PR. Jumlah berbatas $n+1$ PR melalui rekursi primitif dan fungsi tanda PR. Jadi $F$ PR dengan nilai 1 tepat jika ada saksi.

**18.** Gunakan

```math
[\operatorname{List}(r)]
\prod_{i=0}^{L(r)-1}[D(r,i)<b].
```

List memaksa kode rusak bernilai 0. Daftar kosong sah dan produk kosong bernilai 1. Dengan panjang, entri, dan perbandingan PR, produk berbatas PR.

**19.** Untuk $m\ge2$, prima berarti tidak memiliki pembagi antara 2 dan $m-1$; kedua batas ini PR. Jika $m$ prima, setiap prima yang tidak lebih besar dari $m$ membagi $m!$, sehingga tidak membagi $m!+1$. Faktor prima dari $m!+1$ pasti lebih besar dari $m$ dan paling besar $m!+1$; pencarian prima berikutnya mempunyai batas pasti.

**20.** $q(69304,10^3)=69$ dan $q(69,10)=6$. Digit $69-60=9$.

**21.** $q(13,2^2)=3$ dan $q(3,2)=1$. Digit $3-2=1$, sesuai representasi $1101_2$.

**22.** Definisikan

```math
F(r)=[\operatorname{List}(r)]
\left[\sum_{i=0}^{L(r)-1}[D(r,i)=7]=2\right].
```

Semua operasi PR. Kode rusak selalu mempunyai faktor indikator List=0, sehingga entri default tidak bisa membuat hasil benar.

**23.** Setiap faktor dalam daftar valid panjang $\ell$ setidaknya 2. Maka $r\ge2^\ell\ge\ell+1$ untuk $\ell\ge0$. Ini membatasi panjang dan memungkinkan kuantor berbatas. Namun ukuran bilangan dapat bertumbuh sangat cepat, terutama karena pengodean bersarang; batas numerik bukan jaminan efisiensi penyimpanan atau waktu.

**24.** Untuk prima, pembagi nontrivial tidak pernah ditemukan, sehingga pencarian itu tidak selesai. Uji semua $d$ pada interval $2\le d<m$ menggunakan predikat pembagian PR. Jika tidak ada yang membagi, $m$ prima, dengan syarat $m\ge2$.

### Tingkat C

**25.** Instruksi adalah $(0,0,1,1,1)$ dan $(0,1,1,1,1)$. Program mempunyai kode

```math
z_M=E(2,2,E(E(0,0,1,1,1),E(0,1,1,1,1))).
```

ID akhir 1 terminal, gerak 1 kanan.

**26.** Karena $x=2$, input membutuhkan tiga simbol 1. Keadaan awal 0, kepala 0, pita $(1,1,1,0)$.

**27.** Pada simbol 1, mesin menulis 1 di sel 0, maju ke kanan, dan masuk terminal. Keadaan 1, kepala 1, pita $(1,1,1,0)$.

**28.** Ya. Sel 0,1,2 cukup untuk input dan kepala hasil langkah berada pada indeks 1. Tidak ada sel di luar jendela yang disentuh. Sejarah kedua konfigurasi dengan pita $(1,1,1)$ sah.

**29.** Input $x=0$ ditulis satu simbol 1, sehingga konfigurasi awal untuk $W=1$ sah. Instruksi memindahkan kepala dari indeks 0 ke 1. Karena $1\not<W=1$, tidak ada konfigurasi pasangan sah dalam jendela tersebut. Ini tidak berarti mesin tidak berhenti; pilih jendela lebih lebar.

**30.** Dengan $W=2$, sejarahnya:

| Konfigurasi | Keadaan | Kepala | Pita |
|---:|---:|---:|---|
| 0 | 0 | 0 | 1,0 |
| 1 | 1 | 1 | 1,0 |

Kepala baru dalam batas dan pita tetap sama. Kedua konfigurasi dikode dengan $E(q,h,E(c_0,c_1))$.

**31.** Tidak. Sel 1 bukan sel yang ditulis dalam langkah dari konfigurasi awal (kepala awal 0). Uji $c'_1=c_1$ gagal karena $1\ne0$.

**32.** Tidak. Fungsi $\operatorname{Step}$ melarang keadaan terminal sebagai sumber langkah. Menambahkan konfigurasi sah tidak melegalkan transisi dari terminal.

**33.** Tidak. Untuk pasangan sumber $(0,1)$, jumlah indikator yang mencari instruksi cocok menjadi 2, bukan 1. Tabel tidak deterministik menurut format.

**34.** Tidak. Untuk $(0,0)$ jumlah instruksi cocok adalah nol. Masukan tertentu tidak mengunjungi pasangan itu, tetapi predikat program kita menguji semua pasangan sumber nonterminal, bukan hanya jalur aktual satu input.

**35.** Pada setiap langkah, keadaan kerja kembali ke dirinya sendiri. Induksi pada jumlah langkah menunjukkan seluruh konfigurasi terjangkau berada dalam keadaan kerja. Terminal tidak pernah dicapai, sehingga kondisi keadaan akhir dalam $T$ selalu gagal pada setiap sejarah. Bila kode sejarah bukan jejak sah, ia juga gagal. Jadi tidak ada saksi.

**36.** Ambil konfigurasi awal $q=0$, kepala 0, pita $(1,0)$ untuk mesin $M$. Hasil sah adalah $q'=1$, kepala 1, pita $(1,0)$. Kandidat dengan pita $(1,1)$ mempunyai keadaan dan posisi kepala benar serta simbol yang ditulis benar pada sel 0. Tetapi sel 1 berubah tanpa instruksi. Pemeriksaan semua sel menangkap pemalsuan tersebut.

### Tingkat D

**37.** Indikator $1-[P]$ bernilai 0 pertama kali pada 6, sehingga hasil minimalisasi 6, bukan 9. Bila $P$ selalu salah, indikator selalu 1, tidak ada nol, dan minimalisasi tak berbatas tidak terdefinisi.

**38.** Satu eksekusi deterministik dengan satu langkah dapat dimuat dalam jendela $W=2$ atau $W=5$ jika jendela tambahan hanya blank. Kode sejarah berbeda karena konfigurasi dan lebar berbeda. Waktu langkah tetap 1. Maka peminimalan bilangan kode bukan peminimalan waktu.

**39.** Ada tiga simbol 1. Keluaran $3\mathbin{\dotminus}1=2$. Tambahan blank tidak mengubah jumlah simbol 1, sehingga hasil tetap 2.

**40.** Komposisi parsial $U_{\text{out}}(H(z,x))$ hanya terdefinisi apabila $H(z,x)$ terdefinisi. Definisi $\mu$ menjamin terdapat $y$ yang membuat $1-[T(z,x,y)]=0$, berarti $T$ benar. Karena $T$ memeriksa $\operatorname{Prog}(z)$, kode program rusak tidak menjadi kasus positif.

**41.** Tidak. Fungsi luar total tidak memasok argumen ketika fungsi dalam tidak terdefinisi. Misalnya $U_{\text{out}}$ selalu dapat menghitung hasil dari sebuah bilangan, tetapi untuk mesin yang tidak berhenti tidak ada bilangan $H(z,x)$ yang dapat dimasukkan.

**42.** Tidak. Pemeriksa menyelesaikan satu pertanyaan $T(z,x,y)$ untuk kandidat tertentu. Pertanyaan berhenti adalah $\exists y:T(z,x,y)$ tanpa batas. Pencarian kandidat berhenti pada jawaban positif tetapi belum memberi cara menjawab negatif secara pasti.

**43.** Klaim (a) benar: setiap jejak terminal memakai berhingga langkah dan sel, sehingga dapat dikode. Klaim (b) mustahil: sebuah batas PR tentu komputabel total. Pemeriksaan berbatas sampai nilai tersebut akan menjadi pemutus masalah berhenti untuk semua pasangan.

**44.** Tidak. Bukti yang diperoleh adalah $\forall y\le10^9:\neg T(z,x,y)$. Hal itu tidak mengimplikasikan $\forall y:\neg T(z,x,y)$ tanpa teorema tambahan yang membatasi saksi. Kode saksi sah mungkin jauh lebih besar dari batas yang diuji.

**45.** Definisikan

```math
F(z,x,k)=\operatorname{sg}
\left(\sum_{y=0}^{k}[T(z,x,y)]\right).
```

Karena $T$ PR dan penjumlahan berbatas PR, $F$ PR. Untuk setiap pasangan tetap, $F$ stabil pada 1 jika ada saksi (setelah batas melewati saksi terkecil), atau stabil pada 0 jika tidak. Fungsi limit titik demi titik adalah indikator HALT. Menurut teorema diagonal, fungsi limit itu tidak komputabel dan tentu bukan PR. Kelas PR tidak tertutup terhadap operasi limit tak berbatas ini.

**46.** Kode sejarah valid tidak mungkin 0. Jika $H$ diberi nilai 0 pada kegagalan dan tetap memberi kode positif pada seluruh kasus sukses, maka indikator $[H(z,x)>0]$ adalah pemutus HALT apabila $H$ total PR. Ini melanggar teorema ketakterputusan. Definisi fungsi total secara set-teoretis boleh, tetapi klaim komputabelnya salah.

**47.** Panjang blok masing-masing 1,4,2 dan ada dua pemisah. Total $1+4+2+2=9$ sel. Urutan simbol $(1,2,1,1,1,1,2,1,1)$.

**48.** Kode program harus mempunyai kepala berisi ukuran keadaan/alfabet dan tabel instruksi konsisten. Kode masukan mengikuti konvensi unary atau tuple masukan. Kode konfigurasi harus memuat keadaan, kepala, dan pita dengan batas yang benar. Kode sejarah membutuhkan lebar, urutan konfigurasi, awal yang sesuai masukan, langkah sah, serta keadaan terminal. Bilangan yang sama dapat dibaca dengan format berbeda; tipe data dan predikat keabsahan menentukan maknanya.

**49.** 'Dapat diprogram' hanya memberi komputabilitas (mungkin parsial; untuk pemutus tentu total). Kelas PR lebih sempit daripada kelas fungsi total komputabel. Kita membuktikan secara struktural bahwa seluruh pemeriksaan $T$ tersusun dari operasi PR, komposisi, rekursi primitif dan kuantor berbatas PR. Tidak ada langkah pemeriksa yang mengandalkan minimalisasi tanpa batas.

**50.** Andaikan batas tersebut komputabel total. Hitung $b(z,x)$, kemudian untuk semua $y$ dari 0 sampai batas itu evaluasi $T(z,x,y)$. Jika ada yang benar, jawab berhenti. Jika tidak, jawab tidak berhenti. Jawaban positif sah karena $T$ membuktikan jejak; jawaban negatif benar karena asumsi batas menjamin setiap mesin yang berhenti memiliki saksi dalam rentang. Algoritma selalu selesai. Ini kontradiksi dengan ketakterputusan HALT.

## Pembahasan evaluasi

**E1.** $E(3,0,2)=2^4\cdot3\cdot5^3=6000$. Pangkat 4,1,3 dikurangi 1 menjadi 3,0,2. Bilangan $98=2\cdot7^2$ tidak sah karena prima 3 dan 5 tidak hadir. Daftar kosong berkode 1; daftar $(0)$ berkode 2.

**E2.** Dua kode sama memberi faktorisasi prima sama. Karena pangkat pada setiap posisi positif, himpunan prima pembagi persis suatu segmen awal urutan prima, sehingga panjangnya sama. Setiap pangkat juga sama, jadi setiap entri sama. Dua contoh bilangan yang tidak termasuk jangkauan adalah 3 dan 14: keduanya kehilangan setidaknya satu prima awal. Kriteria keabsahan membedakan bilangan yang dapat dibaca sebagai daftar dari bilangan positif sembarang.

**E3.** Definisikan $I=L(r)$. Untuk setiap kandidat $j<I$, uji $D(r,j)=4$. Cari indeks terkecil secara berbatas dan kembalikan $I$ jika tidak ada. Salah satu rumus eksplisit adalah

```math
F(r)=
\sum_{j=0}^{I-1}
\prod_{h=0}^{j}[D(r,h)\ne4]
```

untuk daftar sah. Jika indeks pertama yang benar $k$, tepat $k$ produk pertama bernilai 1 (dengan $j=0,\ldots,k-1$). Bila tidak ada, semua $I$ produk bernilai 1. Untuk kode rusak tetapkan default 0 dan jangan tafsirkan sebagai entri yang ditemukan. Semua batas PR; hasilnya PR.

**E4.** Basis $p_0=2$. Andaikan $p_i$ diketahui. Setiap prima tidak melebihi $p_i$ membagi $p_i!$, jadi tidak membagi $p_i!+1$. Bilangan positif lebih dari 1 ini memiliki prima pembagi, sehingga ada prima dalam rentang $p_i+1,\ldots,p_i!+1$. Uji prima PR dan pencarian terkecil dalam rentang berbatas PR. Hal ini memberi langkah rekursi primitif. Keberadaan kandidat dijamin oleh pembuktian aritmetika, bukan oleh pemutus masalah berhenti hipotetis.

**E5.** Jejaknya: konfigurasi awal $(0,0,(1,1,0))$, akhir $(1,0,(0,1,0))$. Gerak kiri dari sel 0 ditafsirkan tetap pada sel 0 (pengurangan terpotong). Keadaan terminal 1 dan hanya sel 0 berubah. Ada satu simbol 1 pada pita akhir; keluaran $1\mathbin{\dotminus}1=0$.

**E6.** Uji Step memeriksa daftar dan konfigurasi sah, keadaan asal belum terminal, lalu mencari instruksi cocok di dalam daftar instruksi dengan batas panjang tabel. Bandingkan keadaan baru, posisi baru, penulisan sel kepala, serta kesamaan semua sel lain dalam jendela; batas terakhir adalah $W$. Semua operasi dasar, pembacaan daftar dan kuantor tersebut PR. T memeriksa program dan daftar sejarah berhingga, awal input, seluruh konfigurasi dan tiap pasangan bertetangga dengan batas jumlah konfigurasi, serta keadaan terminal. Daftar kosong dan bentuk rusak ditolak. Semua fungsi pembaca total via default, dan validasi mencegah default meniru data sah. Jadi konjungsi berbatas atas predikat PR juga PR.

**E7.** Jika mesin berhenti setelah $t$ langkah, ambil lebar melampaui setiap sel yang disentuh serta mencakup seluruh masukan. Pad seluruh konfigurasi dengan blank sampai lebar itu, kodekan daftar dan lebar. Semua syarat $T$ benar. Sebaliknya, bila $T$ benar, konfigurasi awal tepat menurut masukan. Dengan induksi pada indeks, setiap konfigurasi berikut dipaksa oleh transisi deterministik, semua sel yang tidak ditulis tetap, dan gerak kepala tepat. Konfigurasi terakhir terminal, jadi mesin benar-benar berhenti. Kedua arah terbukti.

**E8.** Dari $y=E(W,B)$ baca $W$ dan $B$. Dari daftar $B$ baca entri terakhir $C$. Dari $C$ baca komponen pita $A$, lalu jumlahkan indikator $D(A,j)=1$ untuk $j<W$ dan kurangi 1 terpotong. Validasi bentuk setiap daftar dilakukan sebelum pembacaan. Semua batas dan operasi PR. Komponen pertama dari $y$ adalah $W$, bukan keluaran; komponen itu hanya mencatat batas jendela.

**E9.** Gunakan $H(z,x)=\mu y(1-[T(z,x,y)])$ dan $U(z,x)\simeq U_{\text{out}}(H(z,x))$. Jika mesin berhenti, saksi ada dan minimalisasi selesai; ekstraksi memberi hasil mesin, tak bergantung padding blank. Jika U selesai, H selesai dan memberikan saksi sah; dari bukti E7 mesin berhenti dan output identik. Bila mesin tidak berhenti, tidak ada saksi sehingga H dan U tidak terdefinisi. Ini membuktikan kesetaraan parsial, bukan hanya kesamaan pada kasus positif.

**E10.** Bentuk $g(x)$ yang selesai dengan hasil 0 jika $B(x,x)=0$, dan berulang selamanya jika $B(x,x)=1$. Jika B dapat dihitung total, g komputabel parsial. Ambil kode program sah e yang menghitung g. Maka $g(e)\downarrow\iff B(e,e)=0\iff g(e)\uparrow$, kontradiksi. Karena itu B tidak dapat dihitung. Batas pencarian saksi universal yang total komputabel akan menghasilkan B melalui pengujian T berbatas, sehingga batas semacam itu juga mustahil.

## Pemeriksaan konsep dan sumber

- [K17] Gualterio Piccinini, *Physical Computation: A Mechanistic Account* (2015), Appendix §2.4–2.6, halaman cetak 284–285 (PDF unggahan pemilik 295–296), serta §3 p286. Sumber aktual diperiksa. Konvensi kode simbol ganjil dan hasil eksistensi predikat sejarah PR berasal dari lingkup ini. Rumus Definisi 4 p284 diperjelas dari pangkat $a_k$ menjadi bilangan simbol $b_k$. Pembacaan hasil pada p285 diperluas ke ekstraktor PR yang sesuai format kita.
- [K8] Andrew Pitts dan Tobias Kohn, [*Computation Theory*](https://www.cl.cam.ac.uk/teaching/2021/CompTheory/comt-notes.pdf), versi 29 Des 2020, Ch8 pp50–53 (minimalisasi, fungsi parsial rekursif dan pembuktian melalui kode konfigurasi register). Halaman 53 membahas fungsi langkah dan ekstraksi register; kita memakai pembuktian rinci lain untuk predikat sejarah mesin Turing, bukan menyatakan konstruksi sumber yang dihilangkan telah dibaca.
- Definisi daftar berisi nilai +1 dalam pangkat prima, format instruksi dan jendela, konstruksi kuantor PR, contoh, latihan dan evaluasi bab ini merupakan konstruksi pedagogis orisinal. Tidak ada klaim bahwa format kode tersebut praktis untuk implementasi produksi atau bahwa sumber Davis (1958) telah dibaca langsung.

**Checklist penguasaan:** Saya dapat membedakan data kode sah dan rusak, menjelaskan mengapa dekoder dan pemeriksa sejarah PR, membuktikan saksi berhenti dua arah, membangun minimalisasi dan ekstraksi universal, serta menerangkan mengapa kemampuan memeriksa saksi tidak memutuskan keberadaannya.

