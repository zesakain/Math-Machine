# Bab 15.1 B — Membangun bilangan real dari potongan Dedekind

**Unit:** CII15.03–05. **Prasyarat:** medan terurut, aritmetika dan keterurutan bilangan rasional, aksioma Archimedes untuk $\mathbb Q$, serta logika himpunan.

Pada bab sebelumnya, kita mempelajari sifat medan terurut lengkap. Seluruh analisis memerlukan sebuah sistem bilangan yang memenuhi sifat tersebut.

Sekarang pertanyaannya lebih mendasar: adakah sistem bilangan semacam itu? Kita tidak boleh menjawab dengan langsung menggunakan bilangan real yang sudah dikenal, karena justru keberadaannya sedang dibuktikan.

Kita mulai hanya dengan $\mathbb Q$, medan bilangan rasional yang telah dikonstruksi. Urutan, penjumlahan, perkalian, dan sifat Archimedes untuk rasional telah tersedia. Pernyataan $\sqrt2$, $\pi$, dan limit real belum menjadi objek yang boleh dipakai dalam pembuktian keberadaan.

## Potongan Dedekind dan kelengkapan (CII15.03)

### Dari garis bilangan ke himpunan rasional

Bayangkan sebuah garis yang hanya berisi bilangan rasional. Untuk menandai posisi $3/2$, kita tidak perlu menuliskan angka tersebut sebagai satu-satunya objek. Kita juga dapat mengumpulkan semua rasional yang lebih kecil darinya.

```math
D_{3/2}=\{q\in\mathbb Q:q\lt 3/2\}.
```

Himpunan itu tidak memiliki anggota terbesar: jika $q\lt 3/2$, rata-rata $q$ dan $3/2$ masih lebih kecil dari $3/2$ tetapi lebih besar dari $q$.

Richard Dedekind memakai ide pemotongan garis rasional untuk mendefinisikan bilangan real. Kata *cut* dalam bahasa Inggris berarti potongan; *Schnitt* adalah istilah Jerman yang dipakai dalam konteks ini. Potongan bukan titik yang sudah ada, melainkan himpunan yang membagi rasional menjadi bagian bawah dan pelengkapnya.

### Definisi formal

Sebuah **potongan Dedekind** adalah himpunan $A\subseteq\mathbb Q$ dengan empat sifat:

1. $A\ne\varnothing$.
2. $A\ne\mathbb Q$.
3. Bila $x\in A$ dan $y\lt x$ rasional, maka $y\in A$ (tertutup ke bawah).
4. Bila $x\in A$, ada rasional $y\in A$ dengan $x\lt y$ (tidak ada anggota terbesar).

Definisikan $\mathcal R$ sebagai himpunan semua potongan. Simbol $A,B,C$ akan menyatakan potongan; $x,y,z,p,q$ menyatakan bilangan rasional. Himpunan anggota $\mathcal R$ akan dilambangkan $\mathcal S$.

Potongan adalah objek matematika yang muncul dari himpunan bagian $\mathbb Q$. Belum ada jaminan bahwa semua objek tersebut bisa dijumlahkan atau dikalikan sehingga membentuk medan. Itulah pekerjaan kita berikutnya.

**Contoh 1.** Himpunan $\{q:q\leq5\}$ gagal sifat keempat. Himpunan $\{q:q\lt 5\}$ berhasil.

**Contoh 2.** Himpunan $\{q:-1\lt q\lt 2\}$ tidak kosong dan tidak sama dengan $\mathbb Q$, juga tidak memiliki terbesar. Tetapi gagal tertutup ke bawah.

Jika $a\in A$ dan $b\notin A$, maka selalu $a\lt b$. Sebab $a=b$ mustahil, sedangkan $b\lt a$ akan memaksa $b\in A$. Jadi semua rasional di luar potongan merupakan batas atas bagi anggota potongan.

### Penyisipan rasional

Untuk $r\in\mathbb Q$, definisikan

```math
\iota(r)=\{q\in\mathbb Q:q\lt r\}.
```

Empat sifat terbukti dari urutan rasional: $r-1$ masuk, $r$ tidak masuk, sifat bawah berasal dari transitivitas, dan rata-rata $(q+r)/2$ memberi anggota yang lebih besar.

Sebelum konstruksi selesai, $r$ sebagai bilangan rasional dan $\iota(r)$ sebagai himpunan rasional adalah objek berbeda. Setelah kita membuktikan bahwa $\iota$ mempertahankan operasi medan dan urutan, kita boleh mengidentifikasi keduanya dalam notasi biasa.

### Membangun potongan untuk akar dua tanpa memakai akar dua

Definisikan

```math
S=\{q\in\mathbb Q:q\lt 0\ \text{atau}\ q^2\lt 2\}.
```

Tidak ada simbol $\sqrt2$ dalam definisi itu.

- $0$ dan semua rasional negatif masuk.
- $2$ tidak masuk.
- Jika $y\lt x$ dan $x\in S$, maka bila $y\lt 0$ langsung masuk. Bila $0\leq y\lt x$, kita tahu $x\gt 0$ dan $y^2\lt x^2\lt 2$.
- Untuk membuktikan tidak ada terbesar, jika $x\lt 0$, ambil $0$. Jika $0\leq x$ dan $x^2\lt 2$, pilih rasional

```math
h=\frac{2-x^2}{2(x+2)}.
```

Nilainya positif dan paling besar $1/2$ karena pembilang paling besar dua dan penyebut paling kecil empat. Maka

```math
(x+h)^2-x^2=h(2x+h)\lt 2h(x+2)=2-x^2.
```

Jadi $x+h\in S$ dan $x+h\gt x$.

Kita telah membangun sebuah anggota $\mathcal R$. Nanti, sesudah perkalian didefinisikan, kita buktikan $S^2=\iota(2)$. Baru saat itu sah menamainya "akar kuadrat positif dari dua".

### Urutan sebagai inklusi

Untuk $A,B\in\mathcal R$, definisikan

```math
A\leq B\quad\Longleftrightarrow\quad A\subseteq B.
```

Untuk urutan ketat, $A\lt B$ berarti $A\subsetneq B$.

Urutan ini total. Jika $A$ tidak termuat dalam $B$, pilih $x\in A\setminus B$. Setiap $y\in B$ memenuhi $y\lt x$ (karena $x\notin B$), maka $y\in A$. Jadi $B\subseteq A$. Dengan demikian, setiap dua potongan dapat dibandingkan.

Refleksivitas, transitivitas, dan antisimetri mengikuti inklusi himpunan. Khususnya jika $r\lt s$ rasional, $\iota(r)$ termuat secara ketat dalam $\iota(s)$ karena $r$ masuk ke $\iota(s)$ tetapi tidak ke $\iota(r)$. Jadi penyisipan $\iota$ mempertahankan urutan dan injektif.

### Kelengkapan: supremum menjadi gabungan

Kata *supremum* berasal dari bahasa Latin *supremus*, yang berarti tertinggi. Secara matematika, supremum adalah batas atas terkecil, belum tentu anggota himpunan.

Misalkan $\mathcal S$ adalah himpunan tak kosong potongan dan memiliki batas atas $U\in\mathcal R$. Bentuk gabungan

```math
L=\bigcup_{A\in\mathcal S}A.
```

Periksa bahwa $L$ potongan.

1. Ada anggota $A\in\mathcal S$ dan $A$ tak kosong. Maka gabungan tak kosong.
2. Semua $A$ termuat dalam $U$, sehingga $L\subseteq U\ne\mathbb Q$.
3. Jika $x\in L$, ia berada dalam suatu $A\in\mathcal S$. Setiap $y\lt x$ termasuk $A$, sehingga termasuk $L$.
4. Untuk $x\in L$, gunakan tidak adanya anggota terbesar dalam $A$ yang memuat $x$ untuk memperoleh $y\gt x$ yang masih di $L$.

Sekarang setiap $A\in\mathcal S$ termuat dalam $L$; jadi $L$ batas atas. Bila $V$ batas atas lain, setiap $A\subseteq V$ sehingga $L\subseteq V$. Maka $L$ merupakan batas atas terkecil.

```math
\sup\mathcal S=\bigcup_{A\in\mathcal S}A.
```

Kesimpulan ini diperoleh langsung dari konstruksi, bukan mengasumsikan aksioma kelengkapan lebih dulu.

**Contoh 3.** Ambil $\mathcal S=\{\iota(r):r\in\mathbb Q,\ r^2\lt 2,\ r\geq0\}$. Kumpulan ini tak kosong dan dibatasi atas oleh $\iota(2)$. Gabungannya adalah $S$: setiap rasional negatif berada dalam $\iota(0)$, setiap $0\leq q\in S$ memiliki anggota $r\gt q$ yang masih berkuadrat kurang dari dua, dan setiap $q\lt r$ berada di $S$.

**Peringatan tentang infimum.** Irisan potongan tidak selalu langsung menjadi potongan. Misalnya, $\bigcap_{n\geq1}\iota(1/n)=\{q:q\leq0\}$, yang memiliki terbesar. Infimum dapat dibuat dari supremum himpunan batas bawah (karena himpunan tersebut tak kosong dan dibatasi atas bila benda asal tak kosong dan dibatasi bawah). Sesudah invers aditif didefinisikan, tersedia pula rumus $\inf\mathcal S=-\sup(-\mathcal S)$.

### Apa yang kita ketahui sekarang?

Sudah ada himpunan terurut lengkap $\mathcal R$. Tetapi mengatakan bahwa $\mathcal R$ adalah medan masih terlalu dini. Urutan inklusi tidak otomatis menyediakan operasi aritmetika.

## Penjumlahan, invers aditif, dan kompatibilitas urutan (CII15.04)

### Penjumlahan Minkowski

Untuk dua potongan, definisikan

```math
A+B=\{a+b:a\in A,\ b\in B\}.
```

Penjumlahan di kanan berlangsung di $\mathbb Q$. Istilah penjumlahan Minkowski merujuk pada penjumlahan himpunan unsur demi unsur, dinamai dari Hermann Minkowski.

Untuk membuktikan bahwa hasilnya potongan:

- Tak kosong: pilih satu anggota masing-masing.
- Bukan seluruh $\mathbb Q$: pilih $u\notin A$, $v\notin B$. Semua $a+b\lt u+v$, sehingga $u+v$ tidak masuk.
- Tertutup ke bawah: jika $w\lt a+b$, maka $w-a\lt b$ dan $w-a\in B$. Karena $w=a+(w-a)$, $w$ masuk.
- Tak punya terbesar: naikkan $a$ menjadi anggota $a'\gt a$ dari $A$, pertahankan $b$. Maka $a'+b\gt a+b$.

Asosiativitas dan komutativitas berasal dari asosiativitas dan komutativitas rasional. Misalnya, anggota $(A+B)+C$ berbentuk $(a+b)+c=a+(b+c)$; karena semua pilihan unsur bebas, inklusi kedua arah berlaku.

### Nol sebagai identitas

Definisikan $O=\iota(0)=\{q:q\lt 0\}$.

Untuk $a\in A$ dan $b\in O$, $a+b\lt a$, sehingga $A+O\subseteq A$.

Sebaliknya, ambil $x\in A$. Pilih $a'\in A$ dengan $a'\gt x$. Maka

```math
x=a'+(x-a'),\qquad x-a'\in O.
```

Jadi $A\subseteq A+O$, dan $A+O=A$. Sifat "tidak ada terbesar" benar-benar digunakan di sini.

### Lemma melintasi potongan dengan kisi aditif

Kita memerlukan pendekatan yang terukur pada batas potongan tanpa menganggap batas itu sebagai bilangan real yang sudah tersedia.

**Lemma.** Untuk sembarang potongan $A$ dan rasional $\delta\gt 0$, ada $a\in A$ dan $b\notin A$ dengan $b-a=\delta$. Lebih jauh, $b$ bisa dipilih bukan anggota terkecil pelengkap.

Bukti dimulai dengan memilih $l\in A$ dan $u\notin A$. Sifat Archimedes dari $\mathbb Q$ memberikan bilangan bulat positif $N$ sehingga $l+N\delta\gt u$. Akibatnya $l+N\delta\notin A$.

Lihat kisi terbatas $l,l+\delta,\ldots,l+N\delta$. Ada indeks positif terkecil $k$ yang anggotanya tidak masuk. Ambil

```math
a=l+(k-1)\delta,\qquad b=l+k\delta.
```

Jika $b$ bukan unsur terkecil pelengkap, selesai. Jika $b$ ternyata unsur terkecil pelengkap, pilih $a'\in A$ dengan $a'\gt a$, lalu $b'=b+(a'-a)$. Karena $b'\gt b$, maka $b'$ tidak masuk dan jelas bukan terkecil. Selain itu $b'-a'=\delta$.

Kita menggunakan hanya langkah kisi berhingga dan sifat Archimedes rasional; tidak ada supremum real tersembunyi.

### Invers aditif

Intuisi refleksi menawarkan himpunan $\{q:-q\notin A\}$. Tetapi jika $A=\iota(3)$, himpunan ini adalah $\{q:q\leq-3\}$, punya terbesar $-3$. Kita harus menghapus tepat ujung yang bermasalah.

Sebuah definisi seragam tanpa menyebut keberadaan unsur terkecil:

```math
-A=\{q\in\mathbb Q:\ \text{ada }b\notin A\text{ dengan } b\lt -q\}.
```

Artinya $-q$ berada di pelengkap dan bukan anggota terkecilnya. Jika pelengkap tidak memiliki terkecil, cukup $-q\notin A$.

Empat sifat:

1. Ambil $b\notin A$. Rasional $q=-b-1$ masuk karena $b\lt -q$; jadi tidak kosong.
2. Ambil $a\in A$. Maka $-a$ tidak masuk: tidak mungkin ada $b\notin A$ dengan $b\lt a$.
3. Jika $q$ masuk dengan saksi $b\lt -q$ dan $r\lt q$, maka $b\lt -r$, sehingga $r$ masuk.
4. Pilih $r$ rasional antara $q$ dan $-b$ (rata-ratanya cukup). Maka $r\gt q$ dan $b\lt -r$, sehingga $r$ masuk.

Sekarang buktikan $A+(-A)=O$.

Jika $a\in A$ dan $q\in -A$, ada $b\notin A$ dengan $b\lt -q$. Karena $a\lt b$, berlaku $a+q\lt 0$. Jadi hasil tambah termuat dalam $O$.

Ambil sebaliknya sembarang $z\lt 0$. Gunakan lemma kisi dengan $\delta=-z\gt 0$. Diperoleh $a\in A,b\notin A$ yang bukan terkecil dan $b-a=-z$. Karena $b$ bukan terkecil pelengkap, $-b\in -A$. Akibatnya

```math
z=a-b=a+(-b)\in A+(-A).
```

Jadi invers aditif ada. Dalam grup komutatif, invers unik: jika $A+B=O$ dan $A+C=O$, maka $B=B+O=B+(A+C)=(B+A)+C=O+C=C$.

Dari keunikan diperoleh $-(-A)=A$, $-O=O$, dan $-(A+B)=(-A)+(-B)$. Semua kesimpulan ini telah sah bahkan sebelum perkalian dibangun.

### Inklusi dan translasi

Jika $A\subseteq B$, maka $A+C\subseteq B+C$. Jika inklusi semula ketat tetapi hasilnya sama, tambahkan $-C$ di kedua sisi dan gunakan asosiativitas untuk memperoleh $A=B$, kontradiksi.

Dengan demikian,

```math
A\lt B\quad\Longleftrightarrow\quad A+C\lt B+C.
```

Istilah *translasi* berasal dari Latin *transferre*, membawa melintasi. Secara aljabar, translasi berarti menggeser kedua objek dengan jumlah yang sama tanpa mengubah perbandingan.

### Bilangan positif

Definisikan $A\gt O$ sebagai "potongan positif". Ini setara dengan memiliki setidaknya satu rasional positif sebagai anggota: bila $A\gt O$, ada anggota $q\geq0$ yang bukan anggota $O$. Jika $q=0$, sifat keempat memberi anggota lebih besar, jadi positif. Sebaliknya anggota positif memaksa seluruh $O$ termuat dan inklusi ketat.

Karena urutan total, tepat satu dari $A=O$, $A\gt O$, $A\lt O$ berlaku. Translasi oleh $-A$ menunjukkan $A\lt O$ setara dengan $-A\gt O$.

Jika $A\gt O$ dan $B\gt O$, maka $A+B\gt A\gt O$, sehingga jumlah positif. Maka syarat kerucut positif (*positive cone*) untuk penjumlahan terpenuhi.

### Penjumlahan rasional dipertahankan

Untuk $r,s\in\mathbb Q$, setiap $a\lt r,b\lt s$ memberi $a+b\lt r+s$ sehingga $\iota(r)+\iota(s)\subseteq\iota(r+s)$. Jika $q\lt r+s$, letakkan $\delta=(r+s-q)/2\gt 0$; maka

```math
q=(r-\delta)+(s-\delta).
```

Kedua suku berada dalam potongan yang tepat. Jadi $\iota(r)+\iota(s)=\iota(r+s)$. Invers aditif unik memberi $-\iota(r)=\iota(-r)$.

## Perkalian, kebalikan dan medan terurut lengkap (CII15.05)

### Mulai dari potongan positif

Perkalian himpunan biasa tidak langsung bekerja. Jika $A$ dan $B$ memuat bilangan negatif sebarang kecil, produk dua anggota negatif dapat menjadi positif sebarang besar. Jadi definisi tanpa pembatas tanda akan menghancurkan kondisi bukan seluruh $\mathbb Q$.

Untuk $A,B\gt O$, definisikan

```math
AB=\{q\in\mathbb Q:q\leq0\}
\ \cup\ \{ab:a\in A,\ b\in B,\ a\gt 0,\ b\gt 0\}.
```

Semua rasional tak positif sengaja disertakan. Bagian positif dibentuk hanya dari faktor positif di masing-masing potongan.

Periksa empat syarat:

- Tak kosong, karena memuat nol.
- Bukan seluruh $\mathbb Q$: pilih $u\notin A,v\notin B$. Karena potongan positif, keduanya positif. Semua produk $ab$ dari faktor positif memenuhi $ab\lt uv$, sehingga $uv$ bukan anggota.
- Tertutup ke bawah: jika $0\lt w\lt ab$, maka $w/b\lt a$ dan $w/b\gt 0$, sehingga $w=(w/b)b$ berada di hasil kali. Bila $w\leq0$, sudah pasti masuk.
- Tak punya terbesar: untuk $q\leq0$, pilih anggota positif $a,b$ dan gunakan $ab\gt q$. Untuk $q=ab\gt 0$, naikkan $a$ menjadi $a'\gt a$ yang masih dalam $A$, maka $a'b\gt q$.

Karena hasil kali mengandung anggota positif, $AB\gt O$. Ini membuktikan kerucut positif juga tertutup terhadap perkalian.

### Definisi untuk segala tanda

Untuk $A\geq O$, tetapkan $|A|=A$; untuk $A\lt O$, tetapkan $|A|=-A$. Ini nilai mutlak potongan, bukan jumlah elemen himpunan.

Untuk potongan nonnol, definisikan $AB=|A||B|$ bila tandanya sama, dan $AB=-(|A||B|)$ bila berbeda. Jika setidaknya salah satu nol, tetapkan $AB=O$.

Setiap nilai mutlak nonnol positif, sehingga perkalian yang dipakai pada ruas kanan telah tersedia. Tidak ada lingkaran definisi.

Segera dari konstruksi diperoleh $(-A)B=-(AB)$ dan $A(-B)=-(AB)$. Aturan ini memungkinkan kita mengurangi banyak pembuktian menjadi kasus semua faktor positif.

Komutativitas untuk positif bersumber dari $ab=ba$ rasional. Asosiativitas untuk positif bersumber dari setiap anggota positif produk rangkap berbentuk $abc$ dengan $a,b,c\gt 0$ dari masing-masing potongan. Bagian tak positif selalu identik. Untuk tanda umum, jika suatu faktor nol kedua ruas nol; jika semua nonnol, nilai mutlak produk rangkap sama dan tandanya ditentukan oleh genap atau ganjil jumlah faktor negatif, tidak bergantung pada pengelompokan. Ini menetapkan asosiativitas dan komutativitas untuk seluruh $\mathcal R$.

### Satu sebagai identitas

Definisikan $I=\iota(1)$. Jelas $I\ne O$.

Untuk $A\gt O$, semua anggota tak positif dari $AI$ sudah termasuk $A$. Jika $q=ab\gt 0$ dengan $a\in A$ dan $0\lt b\lt 1$, maka $q\lt a$ sehingga $q\in A$. Jadi $AI\subseteq A$.

Sebaliknya $q\in A$. Jika $q\leq0$, $q$ masuk $AI$. Jika $q\gt 0$, pilih $a'\gt q$ dalam $A$, lalu $0\lt q/a'\lt 1$. Maka $q=a'(q/a')$ masuk $AI$.

Jadi $AI=A$ untuk positif, lalu untuk negatif memakai aturan tanda, dan untuk nol dari definisi.

### Lemma melintasi potongan dengan kisi multiplikatif

Untuk mengonstruksi kebalikan, diperlukan pasangan rasional positif di sisi berbeda suatu potongan yang rasionya tepat $\lambda\gt 1$.

**Lemma.** Untuk $A\gt O$ dan $\lambda\gt 1$ rasional, ada $a\in A$ positif dan $b\notin A$ positif dengan $b/a=\lambda$, serta $b$ bukan anggota terkecil pelengkap.

Pilih $l\gt 0$ dalam $A$ dan $u\notin A$. Bilangan $l\lambda^N$ melampaui $u$ untuk $N$ cukup besar. Buktinya tidak memerlukan limit real: ketaksamaan Bernoulli untuk rasional positif memberi

```math
\lambda^N=(1+(\lambda-1))^N\geq1+N(\lambda-1).
```

Ruas kanan melampaui $u/l$ menurut sifat Archimedes rasional.

Ambil indeks pertama $k\geq1$ pada kisi berhingga $l,l\lambda,\ldots,l\lambda^N$ yang elemennya tidak masuk. Maka $a=l\lambda^{k-1}$ dan $b=l\lambda^k$ memenuhi rasio.

Jika $b$ adalah anggota terkecil pelengkap, naikkan $a$ menjadi $a'\gt a$ dalam $A$ dan ganti $b$ menjadi $b'=\lambda a'$. Maka $b'\gt b$; ia tetap di pelengkap dan bukan terkecil, sementara $b'/a'=\lambda$.

### Kebalikan perkalian

Untuk $A\gt O$, definisikan

```math
A^{-1}=\{q:q\leq0\}\cup
\{q\in\mathbb Q:q\gt 0,\ \exists b\notin A,\ b\lt 1/q\}.
```

Di sini $b$ otomatis positif karena $A\gt O$. Syarat eksistensial memastikan $1/q$ berada di pelengkap tetapi tidak di ujung terkecilnya.

Mengapa perlu syarat ketat? Jika $A=\iota(2)$, memakai syarat $1/q\notin A$ saja akan memasukkan $q=1/2$, padahal potongan yang diinginkan adalah $\iota(1/2)$ tanpa terbesar.

Verifikasi empat aksioma.

- Tak kosong karena $0$ masuk.
- Bukan seluruh $\mathbb Q$: untuk $a\gt 0$ dalam $A$, $1/a$ tidak masuk karena tidak ada anggota pelengkap yang kurang dari $a$.
- Tertutup ke bawah: jika $q\gt 0$ masuk dan $0\lt r\lt q$, maka $1/r\gt 1/q\gt b$, sehingga $r$ masuk. Jika $r\leq0$, sudah masuk.
- Tidak ada terbesar: ada anggota positif, karena untuk $b\notin A$ ambil $q=1/(b+1)\gt 0$ dengan $b\lt 1/q$. Bagi anggota $q\gt 0$ dengan saksi $b\lt 1/q$, pilih rasional $c$ antara $b$ dan $1/q$. Maka $1/c\gt q$ dan tetap masuk karena $b\lt c$.

Jadi $A^{-1}\gt O$ merupakan potongan.

**Bukti $AA^{-1}=I$.** Semua anggota nonpositif hasil kali ada di $I$. Jika $a\gt 0$ anggota $A$ dan $q\gt 0$ anggota $A^{-1}$, ada $b\notin A$ dengan $a\lt b\lt 1/q$, sehingga $aq\lt 1$. Maka $AA^{-1}\subseteq I$.

Ambil $0\lt z\lt 1$ rasional. Terapkan lemma multiplikatif dengan $\lambda=1/z$. Diperoleh $a\in A$ dan $b\notin A$ positif, $b/a=1/z$, dengan $b$ bukan terkecil pelengkap. Maka $1/b\in A^{-1}$ dan

```math
z=\frac{a}{b}=a\left(\frac1b\right)\in AA^{-1}.
```

Jadi $I\subseteq AA^{-1}$. Untuk $A\lt O$ definisikan $A^{-1}=-((-A)^{-1})$. Aturan tanda memberikan $AA^{-1}=I$. Nol tidak memiliki kebalikan karena selalu $OB=O\ne I$.

### Distributivitas: bagian yang paling membutuhkan kehati-hatian

Kita harus membuktikan $A(B+C)=AB+AC$ tanpa memakai hukum tersebut terlebih dahulu.

Ambil $A,B,C\gt O$. Kedua ruas adalah potongan positif dan memuat semua rasional tak positif. Jadi cukup memeriksa anggota positif.

Sebuah lemma kecil memudahkan kedua inklusi: jika $U,V\gt O$ dan $z\gt 0$ berada dalam $U+V$, maka $z=u+v$ dapat ditulis dengan $u\gt 0$ di $U$ dan $v\gt 0$ di $V$.

Buktinya: awalnya $z=u_0+v_0$ dengan $u_0\in U,v_0\in V$, tetapi salah satu mungkin tidak positif. Jika $u_0\leq0$, maka $v_0\geq z\gt 0$. Pilih $0\lt u\lt z$ yang juga dalam $U$; pilihan ada karena $U$ mengandung positif dan tertutup ke bawah. Tetapkan $v=z-u\gt 0$. Karena $v\lt z\leq v_0$, $v\in V$. Jika justru $v_0\leq0$, lakukan pertukaran peran. Jika keduanya positif, tidak perlu perubahan.

Ini menutup celah pada argumen sumber R4 hlm. 597: jumlah positif dua anggota tidak otomatis berarti masing-masing anggota positif.

**Inklusi pertama.** Jika $z\gt 0$ berada dalam $A(B+C)$, maka $z=a d$ untuk $a\gt 0$ di $A$ dan $d\gt 0$ di $B+C$. Dengan lemma, tulis $d=b+c$ dengan $b\gt 0$ di $B$ dan $c\gt 0$ di $C$. Distributivitas rasional memberi

```math
z=a(b+c)=ab+ac\in AB+AC.
```

**Inklusi kedua.** Jika $z\gt 0$ berada dalam $AB+AC$, pakai lemma lagi untuk menulis $z=a_1b+a_2c$ dengan semuanya positif pada potongan yang sesuai. Jika $a_1\leq a_2$, gunakan

```math
z=a_2\left(\frac{a_1}{a_2}b+c\right).
```

Karena $0\lt (a_1/a_2)b\leq b$, faktor baru masih di $B$. Jumlah dalam kurung positif di $B+C$. Maka $z\in A(B+C)$. Jika $a_2\leq a_1$, lakukan pertukaran peran.

Terbukti distributivitas untuk tiga potongan positif.

### Perluasan distributivitas ke semua tanda tanpa melingkar

Kasus nol jelas. Bila $A\gt O$ dan $B,C\lt O$, tulis $B=-B'$ dan $C=-C'$ dengan $B',C'\gt O$. Aturan invers penjumlahan serta aturan tanda produk mengubah kedua ruas menjadi negatif dari identitas distributif positif.

Sekarang $A\gt O$, $B=-B'\lt O$, dan $C\gt O$. Karena urutan total, ada tiga kemungkinan.

- Jika $C\gt B'$, potongan $D=C-B'$ positif. Karena $C=D+B'$, identitas positif memberikan $AC=AD+AB'$. Maka $AD=AC-AB'=AB+AC$, tepat $A(B+C)$.
- Jika $C=B'$, kedua ruas nol, sebab $AB=-AB'$ dan $AC=AB'$.
- Jika $C\lt B'$, potongan $D=B'-C$ positif. Karena $B'=D+C$, distributivitas positif memberi $AB'=AD+AC$. Maka $-AD=-AB'+AC=AB+AC$. Tetapi $B+C=-D$, jadi ruas kiri sama dengan $A(B+C)$.

Kasus $B\gt O,C\lt O$ mengikuti komutativitas penjumlahan. Jika $A\lt O$, tulis $A=-A'$ dengan $A'\gt O$ dan gunakan aturan tanda produk dan invers penjumlahan pada identitas yang sudah dibuktikan untuk $A'$. Tidak ada langkah menggunakan distributivitas yang belum terbukti.

### Kompatibilitas perkalian dan urutan

Jika $A\lt B$ dan $C\gt O$, translasi memberi $B-A\gt O$. Produk $(B-A)C\gt O$ karena kedua faktor positif. Kini distributivitas sah, sehingga $BC-AC\gt O$; translasi kembali menghasilkan $AC\lt BC$.

Jika $C\lt O$, gunakan $-C\gt O$ dan negasi membalik urutan (dari translasi), maka $AC\gt BC$. Untuk $C=O$, keduanya sama.

### $\iota$ mempertahankan perkalian rasional

Ambil $r,s\gt 0$ rasional. Setiap produk positif $ab$ dengan $a\lt r,b\lt s$ memenuhi $ab\lt rs$, sehingga $\iota(r)\iota(s)\subseteq\iota(rs)$ (termasuk nonpositif).

Sebaliknya $0\lt q\lt rs$. Pilih rasional $a$ antara $q/s$ dan $r$, misalnya rata-ratanya. Maka $0\lt a\lt r$ dan $0\lt q/a\lt s$. Jadi $q=a(q/a)$ masuk produk. Kasus tak positif otomatis, dan tanda umum dari invers aditif. Maka

```math
\iota(rs)=\iota(r)\iota(s).
```

Dengan keunikan kebalikan, $\iota(r^{-1})=\iota(r)^{-1}$ untuk $r\ne0$.

### Menutup konstruksi akar dua

Potongan $S$ dari unit .03 positif. Bila $a,b\gt 0$ berada di $S$, $a^2\lt 2$ dan $b^2\lt 2$, sehingga $(ab)^2\lt 4$. Dari urutan rasional dan $ab\gt 0$, didapat $ab\lt 2$. Maka $SS\subseteq\iota(2)$.

Untuk arah sebaliknya, ambil $0\lt q\lt 2$ rasional. Kita perlu mendapatkan $a,b\gt 0$ rasional dengan kuadrat keduanya kurang dari dua dan $ab=q$, tidak boleh memakai akar dua real.

Andaikan tidak ada rasional positif $a$ dengan $q\lt a^2\lt 2$. Pilih bilangan bulat $N$ begitu besar sehingga $5/N\lt 2-q$. Perhatikan kisi $0,1/N,\ldots,2$. Pilih $k$ terbesar dengan $(k/N)^2\lt 2$ (ada, sebab nol masuk dan dua tidak). Maka $(k+1)^2/N^2\geq2$, dan selisih kedua kuadrat $(2k+1)/N^2\leq (4N+1)/N^2\leq5/N$. Akibatnya

```math
2-\frac5N\leq\left(\frac{k}{N}\right)^2\lt 2
```

Karena $5/N\lt 2-q$, kuadrat itu tetap lebih besar dari $q$. Jadi pilih $a=k/N\gt 0$, memenuhi $a^2\gt q$. Pilih $b=q/a$, sehingga $0\lt b\lt a$ dan $b^2\lt a^2\lt 2$. Maka $q=ab$ masuk $SS$. Semua nonpositif juga masuk, jadi $SS=\iota(2)$.

Karena $S\gt O$, ini adalah akar kuadrat positif dua. Ia bukan $\iota(r)$ untuk rasional $r$: seandainya demikian, $r^2=2$ melalui injektivitas $\iota$. Ketakrasionalan akar dua telah dibuktikan melalui argumen paritas di Basic Math.

### Teorema keberadaan

Kita sekarang mempunyai $\mathcal R$ dengan:

- grup komutatif aditif, identitas $O$ dan invers;
- perkalian komutatif asosiatif, identitas $I\ne O$, kebalikan setiap unsur nonnol;
- distributivitas;
- urutan total yang kompatibel dengan penjumlahan dan perkalian positif;
- supremum bagi setiap himpunan tak kosong yang berbatas atas;
- salinan $\mathbb Q$ tertanam dengan operasi dan urutan dipertahankan.

Jadi sebuah medan terurut lengkap **ada**. Kita dapat menamainya sistem bilangan real.

Belum dibuktikan bahwa setiap medan terurut lengkap secara unik isomorfik dengan konstruksi ini; teorema keunikan akan dibahas terpisah. Begitu pula konstruksi melalui urutan Cauchy merupakan pendekatan alternatif, bukan aksioma tersembunyi dalam bukti ini.

## Latihan bertingkat

Pada latihan ini, simbol bilangan real tidak boleh dipakai untuk membuktikan keberadaan potongan. Gunakan rasional, aksioma himpunan, dan teorema yang sudah dibuktikan pada bab ini.

### A. Definisi, urutan dan kelengkapan

1. Periksa empat aksioma untuk $\{q\in\mathbb Q:q\lt -7/3\}$.
2. Manakah aksioma yang gagal pada $\{q:q\leq-7/3\}$?
3. Manakah aksioma yang gagal pada $\{q:0\lt q\lt 4\}$?
4. Manakah aksioma yang gagal pada $\varnothing$ dan $\mathbb Q$?
5. Buktikan $\mathbb Q\setminus A$ tertutup ke atas.
6. Buktikan jika $x\in A,y\notin A$ maka $x\lt y$.
7. Buktikan bahwa dua potongan berbeda tidak dapat saling tak termuat.
8. Tunjukkan $\iota(-2)\lt \iota(-1/3)$ dengan saksi inklusi ketat.
9. Tunjukkan bahwa $\iota(r)=\iota(s)$ memaksa $r=s$.
10. Untuk $T=\{q:q\lt 0\ \text{atau}\ q^2\lt 3\}$, buktikan $T$ potongan tanpa memakai $\sqrt3$.
11. Periksa apakah $\{q:q\lt 0\ \text{atau}\ q^2\leq4\}$ merupakan potongan.
12. Hitung supremum $\{\iota(2-1/n):n\geq1\}$.
13. Hitung $\sup\{\iota(r):r\in\mathbb Q,\ -1\lt r\lt 1\}$.
14. Tunjukkan $\{\iota(n):n\in\mathbb N\}$ tak memiliki batas atas di $\mathcal R$.
15. Hitung irisan $\bigcap_{n\geq1}\iota(-1+1/n)$; apakah ia potongan?
16. Hitung gabungan dua potongan $A$ dan $B$ dalam kasus $A\lt B$.
17. Buktikan sifat Archimedes untuk $\mathcal R$: untuk setiap $A$, ada $n\in\mathbb N$ dengan $A\lt \iota(n)$.

### B. Penjumlahan, refleksi dan translasi

18. Hitung $\iota(3/5)+\iota(-7/10)$ dari penyisipan.
19. Berikan representasi $q=-1/4=a+b$ dengan $a\lt 1/2,b\lt -1/2$.
20. Untuk $A=\iota(2),B=\iota(3)$, uraikan bukti bahwa $5$ bukan anggota $A+B$.
21. Jelaskan mengapa $A+O=A$ menggunakan sifat tanpa terbesar.
22. Jika $A=\iota(-3)$, hitung refleksi naif $\{q:-q\notin A\}$ dan refleksi yang benar.
23. Pada $A=\iota(5/4)$, $\delta=1/3$, temukan pasangan $a\in A,b\notin A$ dengan $b-a=\delta$ dan $b$ bukan terkecil.
24. Bila pada kisi aditif ditemukan $b$ yang terkecil di pelengkap, buktikan cara menggeser pasangan tetap mempertahankan $\delta$.
25. Untuk setiap $z\lt 0$, konstruksikan representasi $z$ sebagai anggota $\iota(7/3)+(-\iota(7/3))$.
26. Dari aksioma grup, buktikan $-(A+B)=(-A)+(-B)$.
27. Buktikan $A+C=B+C$ memaksa $A=B$.
28. Jika $A\lt B$, buktikan $-B\lt -A$ melalui translasi.
29. Tunjukkan $A\gt O$ tepat ketika $A$ memiliki anggota rasional positif.
30. Buktikan $A+B\gt O$ untuk $A,B\gt O$.
31. Jika $A\lt B$, temukan rasional $r$ dengan $A\lt \iota(r)\lt B$.
32. Gunakan invers aditif untuk menjelaskan rumus infimum pada kumpulan potongan tak kosong dengan batas bawah.

### C. Perkalian dan kompatibilitas

33. Mengapa $\{ab:a\in\iota(1),b\in\iota(1)\}$ sama dengan $\mathbb Q$?
34. Untuk $A=\iota(2),B=\iota(3)$, buktikan $5\in AB$ dengan faktor rasional positif yang sah.
35. Buktikan $6\notin AB$ untuk pasangan sebelumnya.
36. Buktikan bahwa $AB$ tidak memiliki terbesar bila $A,B\gt O$.
37. Hitung $\iota(-3/4)\iota(-8/9)$ dan $\iota(2/3)\iota(-9/4)$.
38. Buktikan $(-A)(-B)=AB$ dengan aturan tanda, termasuk kasus nol.
39. Untuk $A\gt O$, jelaskan mengapa $q=0$ perlu termuat dalam definisi $AB$.
40. Untuk $A\gt O$, buktikan $AI=A$ dengan kedua inklusi.
41. Pada $A=\iota(4/3)$, cari $a\in A$ positif, $b\notin A$ bukan terkecil, dan $b/a=3/2$.
42. Mengapa $(1+\delta)^N\geq1+N\delta$ untuk $\delta\gt 0$ dapat digunakan tanpa konsep limit real?
43. Hitung potongan kebalikan dari $\iota(5/2)$ dan dari $\iota(-2/5)$.
44. Jika $q\gt 0$ berada dalam $A^{-1}$ dengan $A\gt O$, buktikan ada anggota positif yang lebih besar dalam $A^{-1}$.
45. Buktikan bahwa kebalikan perkalian unik.
46. Tunjukkan contoh $z\gt 0$ di $B+C$ yang mula-mula diwakili oleh dua suku dengan salah satu tidak positif; lalu ubah representasi agar keduanya positif.
47. Untuk $A,B,C\gt O$, jika $a_1b+a_2c$ dengan $a_1\gt a_2\gt 0$, tulis sebagai anggota $A(B+C)$.
48. Jika $A\gt O$, $B\lt O$, $C\gt O$, dan $B+C=O$, periksa distributivitas langsung.
49. Buktikan $A\lt B,C\lt O$ menghasilkan $AC\gt BC$.
50. Dengan konstruksi rasional, buktikan $T^2=\iota(3)$ untuk potongan $T$ pada nomor 10.

## Penyelesaian latihan

1. $-3$ masuk, $-7/3$ tidak; sifat bawah dari transitivitas. Untuk $q\lt -7/3$, rata-rata $q$ dan $-7/3$ masuk dan lebih besar. Jadi potongan.
2. Tidak ada terbesar gagal: $-7/3$ terbesar.
3. Tertutup ke bawah gagal, misalnya $1$ masuk tetapi $-1\lt 1$ tidak masuk.
4. $\varnothing$ gagal tak kosong; $\mathbb Q$ gagal bukan seluruh rasional.
5. Jika $x\notin A$ dan $y\gt x$, andaikan $y\in A$; sifat bawah memaksa $x\in A$, kontradiksi.
6. Kesamaan mustahil. Jika $y\lt x$, sifat bawah memberi $y\in A$, kontradiksi.
7. Jika $x\in A\setminus B$, setiap $y\in B$ lebih kecil dari $x$, jadi masuk $A$. Maka $B\subsetneq A$. Argumen simetris jika yang diketahui $y\in B\setminus A$.
8. Semua $q\lt -2$ memenuhi $q\lt -1/3$. Rasional $-2$ masuk potongan kedua tetapi bukan pertama.
9. Jika $r\lt s$, $r\in\iota(s)$ dan $r\notin\iota(r)$, kontradiksi. Jika $s\lt r$ serupa. Maka sama.
10. $0$ masuk dan $2$ tidak. Sifat bawah seperti pada akar dua. Jika $x\lt 0$, gunakan nol; jika $x\geq0$ dan $x^2\lt 3$, ambil $h=(3-x^2)/(2(x+3))$, sehingga $0\lt h\leq1/2$ dan $h(2x+h)\lt 2h(x+3)=3-x^2$. Maka $x+h$ masuk.
11. Gagal: $2$ masuk dan merupakan terbesar. Syarat ketat diperlukan.
12. Gabungannya $\iota(2)$. Tiap anggota gabungan kurang dari dua. Untuk $q\lt 2$, pilih $n$ sehingga $1/n\lt 2-q$ melalui Archimedes; maka $q\lt 2-1/n$, berarti masuk gabungan.
13. Gabungan $\iota(1)$. Inklusi maju jelas. Jika $q\lt 1$, pilih rasional $r$ antara $\max(q,-1)$ dan satu, sehingga $q\in\iota(r)$.
14. Andaikan $U$ batas atas. Ambil $u\notin U$ rasional dan $n\gt u$ dengan Archimedes. Maka $u\in\iota(n)\subseteq U$, kontradiksi.
15. Irisan $\{q:q\leq-1\}$: semua $q\leq-1$ masuk, dan bila $q\gt -1$ pilih $n$ dengan $1/n\lt q+1$. Irisan memiliki terbesar $-1$, jadi bukan potongan.
16. $A\subsetneq B$ maka $A\cup B=B$. Ini maksimum, sekaligus supremum dua unsur.
17. Pilih $u\notin A$. Untuk $n\gt u$, semua $a\in A$ memenuhi $a\lt u\lt n$. Maka $A\subseteq\iota(n)$ dan $u$ saksi inklusi ketat.
18. $\iota(3/5-7/10)=\iota(-1/10)$.
19. Pilih $a=3/8,b=-5/8$; jumlah $-2/8=-1/4$, dan $3/8\lt 1/2,-5/8\lt -1/2$.
20. Jika $a\lt 2$ dan $b\lt 3$, maka $a+b\lt 5$ oleh urutan rasional. Jadi tak ada representasi $5=a+b$.
21. $A+O\subseteq A$ oleh sifat bawah. Untuk $q\in A$, pilih $a\gt q$ dalam $A$ (inilah penggunaan tanpa terbesar), lalu $q=a+(q-a)$ dengan $q-a\lt 0$.
22. Naif $\{q:q\leq3\}$ memiliki terbesar. Yang benar $\{q:q\lt 3\}=\iota(3)$.
23. Ambil $a=7/6,b=3/2$; $a\lt 5/4\lt b$ dan $b-a=1/3$. Karena $b\gt 5/4$, ia bukan terkecil pelengkap.
24. Pilih $a'\gt a$ dalam $A$. Ganti $b'=b+a'-a$. Karena $b'\gt b$, ia di pelengkap dan bukan terkecil; $b'-a'=b-a=\delta$.
25. Tetapkan $a=7/3+z/2$ dan $b=-7/3+z/2$. Keduanya berada di potongan yang sesuai karena $z\lt 0$, dan jumlahnya $z$.
26. Jumlah $(A+B)+((-A)+(-B))$ dapat dikelompokkan menjadi $(A+(-A))+(B+(-B))=O$. Keunikan invers membuktikan klaim.
27. Tambahkan $-C$ pada kedua ruas, gunakan asosiativitas dan identitas nol.
28. Dari $A\lt B$, tambahkan $(-A)+(-B)$ ke dua ruas; didapat $-B\lt -A$.
29. Jika $A\gt O$, ada $q\in A\setminus O$ dengan $q\geq0$; bila nol gunakan anggota yang lebih besar. Jika $A$ memuat positif, seluruh rasional negatif termuat dan inklusi ketat.
30. Karena $B\gt O$, translasi oleh $A$ memberi $A+B\gt A+O=A\gt O$.
31. Pilih $x\in B\setminus A$; naikkan menjadi $y\gt x$ dalam $B$. Pilih $r$ rasional antara $x$ dan $y$. Semua anggota $A$ kurang dari $x\lt r$ dan $x$ menjadi saksi $A\lt \iota(r)$. Karena $r\lt y$, $r\in B$ tetapi $r\notin\iota(r)$; juga setiap anggota $\iota(r)$ berada di $B$. Jadi $\iota(r)\lt B$.
32. Negasi membalik urutan, sehingga $\{-A:A\in\mathcal S\}$ tak kosong dan berbatas atas. Jika $U$ supremumnya, $-U$ adalah batas bawah $\mathcal S$. Setiap batas bawah $V$ menghasilkan batas atas $-V$ dari kumpulan negasi, maka $U\leq-V$ dan $V\leq-U$. Jadi $-U=\inf\mathcal S$.
33. Untuk $q\gt 0$, pilih $a\lt -\max(1,q)$, $b=q/a\lt 0$; keduanya kurang dari satu. Untuk $q=0$ gunakan $a=b=0$. Untuk $q\lt 0$, pilih $a\lt -\max(1,-q)$ sehingga $b=q/a$ positif kurang dari satu. Jadi setiap rasional masuk.
34. Pilih $a=7/4\lt 2$ dan $b=20/7\lt 3$, keduanya positif, produk lima.
35. Semua produk faktor positif $a\lt 2,b\lt 3$ memenuhi $ab\lt 6$. Enam positif, bukan anggota bagian nonpositif, maka tidak masuk.
36. Bila $q\leq0$ anggota, pilih produk positif. Bila $q=ab\gt 0$, naikkan $a$ ke $a'\gt a$ dalam $A$; $a'b$ anggota lebih besar.
37. Hasil berturut-turut $\iota(2/3)$ dan $\iota(-3/2)$.
38. Jika salah satu nol, kedua ruas nol. Jika keduanya nonnol, mengganti kedua tanda tidak mengubah kesamaan atau perbedaan tanda; nilai mutlak juga sama, hasil identik.
39. Produk positif mungkin memuat anggota positif, tetapi sifat bawah menuntut semua rasional yang lebih kecil, termasuk nol dan negatif. Mengambil hanya produk faktor positif akan gagal aksioma ini.
40. Jika $q=ab$ dengan $a\in A$ positif dan $0\lt b\lt 1$, $q\lt a$; nonpositif juga di $A$. Sebaliknya jika $q\gt 0$ di $A$, pilih $a'\gt q$ dalam $A$, lalu $q=a'(q/a')$ dengan $0\lt q/a'\lt 1$. Jika $q\leq0$, langsung masuk. Kedua inklusi memberi kesamaan.
41. Ambil $a=1,b=3/2$. Keduanya memenuhi posisi, dan $3/2\gt 4/3$ sehingga bukan terkecil pelengkap.
42. Ini ketaksamaan rasional terbatas dari induksi: kalikan ketaksamaan tingkat $N$ dengan $1+\delta\gt 0$, peroleh $1+(N+1)\delta+N\delta^2\geq1+(N+1)\delta$. Tidak perlu limit.
43. $\iota(2/5)$ dan $\iota(-5/2)$, oleh perkalian rasional yang dipertahankan dan aturan tanda.
44. Ada $b\notin A$ dengan $b\lt 1/q$. Pilih rasional $c$ di antaranya. Semua positif; $1/c\gt q$, dan $b\lt c=1/(1/c)$ menjadi saksi $1/c\in A^{-1}$.
45. Jika $AB=AC=I$, maka $B=BI=B(AC)=(BA)C=IC=C$.
46. Gunakan $B=\iota(2),C=\iota(3)$ dan $z=1$. Representasi awal $-1+2=1$ mempunyai suku pertama negatif. Ganti menjadi $1/2+1/2=1$; keduanya positif di potongan masing-masing.
47. Gunakan $a_1[b+(a_2/a_1)c]$. Karena $(a_2/a_1)c\lt c$, suku itu di $C$; jumlah dalam kurung positif berada di $B+C$.
48. $C=-B$, sehingga $AB+AC=AB+A(-B)=AB-AB=O$. Ruas kiri $AO=O$.
49. $-C\gt O$. Sudah terbukti $A(-C)\lt B(-C)$; balik ketaksamaan dengan negasi dan gunakan aturan tanda, menghasilkan $AC\gt BC$.
50. Inklusi $T^2\subseteq\iota(3)$ karena faktor positif $a,b$ dengan $a^2,b^2\lt 3$ memenuhi $(ab)^2\lt 9$ sehingga $ab\lt 3$. Sebaliknya, untuk $0\lt q\lt 3$, pilih $N$ dengan $5/N\lt 3-q$. Pada kisi $0,1/N,\ldots,2$, ambil titik terakhir $a$ dengan $a^2\lt 3$. Kuadrat titik berikutnya $\geq3$; selisih kuadrat paling besar $5/N$, maka $q\lt a^2\lt 3$. Tetapkan $b=q/a\lt a$, sehingga $b^2\lt 3$ dan $q=ab$ masuk produk. Nonpositif sudah masuk. Jadi sama.

## Evaluasi mandiri

1. Untuk kumpulan tak kosong potongan $\mathcal S$ berbatas atas, buktikan gabungan adalah supremum, termasuk empat aksioma potongan.
2. Definisikan potongan $H=\{q:q\lt 0\text{ atau }q^2\lt 5\}$. Buktikan bahwa $H$ tak punya terbesar tanpa menggunakan bilangan real yang belum dibangun.
3. Buktikan lemma aditif dengan kisi $l+k\delta$ dan jelaskan penggeseran saat ujung pelengkap merupakan anggota terkecil pelengkap.
4. Buktikan dari definisi eksistensial $-A$ bahwa ia potongan dan $A+(-A)=O$.
5. Buktikan bahwa $\iota$ mempertahankan penjumlahan, urutan ketat dan invers aditif.
6. Definisikan perkalian potongan positif dan buktikan tertutup ke bawah serta bukan seluruh $\mathbb Q$.
7. Buktikan lemma multiplikatif dari Bernoulli rasional, lalu gunakan untuk $AA^{-1}=I$.
8. Buktikan lemma representasi jumlah positif dengan dua suku positif, lalu distributivitas untuk $A,B,C\gt O$.
9. Jika $A\gt O,B\lt  O,C\gt O$ dan $B+C\lt  O$, buktikan distributivitas tanpa mengasumsikan distributivitas tanda campuran lebih dahulu.
10. Buktikan $H^2=\iota(5)$ (dengan $H$ dari evaluasi 2) memakai kisi rasional. Jelaskan sifat medan terurut lengkap mana yang masih harus diverifikasi setelah supremum dibangun.

## Penyelesaian evaluasi

1. Setiap $x$ dalam gabungan mempunyai saksi $A\in\mathcal S$ yang memuatnya. Ketertutupan bawah dan tanpa terbesar mengikuti dari saksi itu. Karena $\mathcal S$ tak kosong dan setiap anggotanya tak kosong, gabungan tak kosong. Semua anggota $\mathcal S$ termuat dalam suatu batas atas $U\ne\mathbb Q$, sehingga gabungan bukan seluruh rasional. Ia memuat setiap anggota $\mathcal S$; setiap batas atas lain harus memuat semuanya dan karenanya gabungan. Jadi supremum.
2. Jika $x\lt 0$, nol lebih besar dan masuk. Jika $x\geq0$ dan $x^2\lt 5$, ambil $h=(5-x^2)/(2(x+5))$. Ini rasional positif dan paling besar $1/2$. Maka $(x+h)^2-x^2=h(2x+h)\lt 2h(x+5)=5-x^2$, sehingga $x+h\in H$ dan lebih besar.
3. Pilih $l\in A,u\notin A$. Sifat Archimedes rasional menghasilkan $N$ dengan $l+N\delta\gt u$, titik itu tidak di $A$. Dengan indeks pertama yang keluar, dapatkan $a=l+(k-1)\delta\in A$ dan $b=l+k\delta\notin A$. Jika $b$ terkecil pelengkap, naikkan $a$ ke $a'\gt a$ di $A$, pilih $b'=b+(a'-a)$. Ia berada di luar potongan, lebih besar dari $b$, dan $b'-a'=\delta$.
4. Ketertutupan bawah mengikuti semakin kecil $q$ membuat $-q$ semakin besar. Untuk tak kosong gunakan $q=-b-1$ dari $b\notin A$; untuk bukan seluruh rasional, $-a$ tidak masuk jika $a\in A$. Untuk tanpa terbesar, jika $b\lt -q$, pilih $q\lt r\lt -b$. Penjumlahan termuat dalam $O$ karena $a\lt b\lt -q$. Untuk $z\lt 0$, lemma aditif menghasilkan $b-a=-z$ dengan $b$ bukan terkecil pelengkap, sehingga $-b\in-A$ dan $z=a-b$. Maka kedua inklusi berlaku.
5. Jika $a\lt r,b\lt s$ maka $a+b\lt r+s$. Jika $q\lt r+s$, tulis $q=(r-\delta)+(s-\delta)$ dengan $\delta=(r+s-q)/2\gt 0$. Untuk $r\lt s$, $r$ menjadi saksi inklusi ketat. Maka $\iota$ injektif. Karena $\iota(r)+\iota(-r)=\iota(0)=O$, keunikan invers memberi $-\iota(r)=\iota(-r)$.
6. Definisi menyertakan seluruh $q\leq0$ serta produk $ab$ faktor positif dari masing-masing potongan. Bila $0\lt w\lt ab$, $w/b\lt a$ sehingga $w/b$ masuk potongan $A$, dan $w=(w/b)b$ masuk produk. Untuk unsur nonpositif atau $w\leq0$ otomatis. Pilih $u\notin A,v\notin B$; karena potongan positif, $u,v\gt 0$. Semua $ab\lt uv$, sehingga $uv$ tidak masuk. Dua sifat lain diperoleh dari adanya nol dan menaikkan faktor positif.
7. Ambil $l\gt 0\in A,u\notin A$. Karena $(1+\lambda-1)^N\geq1+N(\lambda-1)$, sifat Archimedes menjamin $l\lambda^N\gt u$. Indeks pertama di pelengkap memberi $b/a=\lambda$. Jika $b$ terkecil, naikkan $a$ ke $a'$ dan tetapkan $b'=\lambda a'$. Untuk inklusi $AA^{-1}\subseteq I$, setiap produk positif $aq$ memenuhi $a\lt b\lt 1/q$ untuk suatu saksi $b$ pelengkap, jadi $aq\lt 1$. Untuk $0\lt z\lt 1$, lemma dengan $\lambda=1/z$ menghasilkan $a,b$ dengan $b$ bukan terkecil; $1/b$ berada dalam kebalikan dan $z=a/b$. Nonpositif otomatis. Maka sama.
8. Jika $z=u_0+v_0\gt 0$ dan $u_0\leq0$, pilih $0\lt u\lt z$ di $U$ dan tetapkan $v=z-u$. Karena $v\lt z\leq v_0$, $v\in V$; jika $v_0\leq0$, tukar peran. Untuk inklusi pertama distributivitas, $z=ad$ positif dengan $d\in B+C$ positif, gunakan lemma untuk $d=b+c$ dengan keduanya positif lalu $ad=ab+ac$. Untuk inklusi kedua, gunakan lemma pada $AB+AC$ sehingga $z=a_1b+a_2c$ dengan faktor positif; bila $a_1\leq a_2$, tulis $a_2[(a_1/a_2)b+c]$. Suku terukur pertama berada di $B$ oleh sifat bawah. Tukar peran bila ketaksamaan terbalik. Semua rasional tak positif otomatis termuat pada kedua ruas.
9. Tulis $B=-B'$, $B'\gt O$. Karena $B+C\lt  O$, $D=B'-C\gt O$ serta $B'=D+C$. Distributivitas positif memberi $AB'=AD+AC$. Pindahkan $AD$ atau negasikan dari persamaan grup aditif untuk $-AD=-AB'+AC=AB+AC$. Tetapi $B+C=-D$, sehingga $A(B+C)=A(-D)=-AD$ oleh aturan tanda yang telah tersedia. Kesamaan terbukti.
10. Jika $a,b\gt 0$ di $H$, $(ab)^2\lt 25$ sehingga $ab\lt 5$. Untuk $0\lt q\lt 5$ pilih $N$ dengan $7/N\lt 5-q$ dan kisi $0,1/N,\ldots,3$. Pilih titik terakhir $a$ dengan $a^2\lt 5$. Selisih kuadrat titik berikutnya paling besar $7/N$; akibatnya $q\lt a^2\lt 5$. Ambil $b=q/a$, sehingga $0\lt b\lt a$ dan $b^2\lt 5$. Ini membuktikan setiap $0\lt q\lt 5$ ada dalam produk; nonpositif otomatis. Jadi $H^2=\iota(5)$. Supremum saja hanya membuktikan kelengkapan urutan. Masih perlu mengonstruksi operasi yang tertutup pada potongan, identitas berbeda, invers, komutativitas, asosiativitas, distributivitas serta kompatibilitas urutan. Unit .04–.05 telah menyelesaikan seluruh daftar itu.

## Rujukan dan batas materi

- [R4] Michael Spivak, *Calculus*, edisi keempat, hlm. 588–598. Hlm. 588–590: potongan, urutan, supremum gabungan. Hlm. 591–594: penjumlahan, nol, invers, lemma aditif dengan sifat Archimedes, kerucut positif dan translasi. Hlm. 594–598: perkalian positif dan aturan tanda, identitas, kebalikan, lemma multiplikatif dengan Bernoulli, dan distributivitas. Pembuktian distributivitas hlm. 597 dilengkapi lemma representasi positif untuk kedua inklusi; representasi jumlah positif dari dua potongan positif tidak otomatis mempunyai dua suku positif.
- [R4] hlm. 581–587 (medan, keterurutan, sifat Archimedes, kelengkapan); lihat unit CII15 sebelumnya. Hlm. 598–600 menawarkan konstruksi alternatif dengan urutan Cauchy dan representasi desimal; itu bukan bagian yang diasumsikan di sini dan dibahas berikutnya.
- Semua contoh, latihan, dan penyelesaian di unit ini disusun baru. Pembuktian hanya menggunakan sifat medan terurut $\mathbb Q$, dasar teori himpunan, Archimedes rasional dan induksi; keberadaan $\mathbb R$ tidak digunakan untuk membuktikan keberadaannya sendiri.
