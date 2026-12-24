# Bab 15.1 B — Membangun bilangan real dari potongan Dedekind

**Unit:** CII15.03–05. **Prasyarat:** medan terurut, aritmetika dan keterurutan bilangan rasional, aksioma Archimedes untuk $\mathbb Q$, serta logika himpunan.

Pada bab sebelumnya, kita mempelajari sifat medan terurut lengkap. Seluruh analisis memerlukan sebuah sistem bilangan yang memenuhi sifat tersebut.

Sekarang pertanyaannya lebih mendasar: adakah sistem bilangan semacam itu? Kita tidak boleh menjawab dengan langsung menggunakan bilangan real yang sudah dikenal, karena justru keberadaannya sedang dibuktikan.

Kita mulai hanya dengan $\mathbb Q$, medan bilangan rasional yang telah dikonstruksi. Urutan, penjumlahan, perkalian, dan sifat Archimedes untuk rasional telah tersedia. Pernyataan $\sqrt2$, $\pi$, dan limit real belum menjadi objek yang boleh dipakai dalam pembuktian keberadaan.

## Potongan Dedekind dan kelengkapan (CII15.03)

### Dari garis bilangan ke himpunan rasional

Bayangkan sebuah garis yang hanya berisi bilangan rasional. Untuk menandai posisi $3/2$, kita tidak perlu menuliskan angka tersebut sebagai satu-satunya objek. Kita juga dapat mengumpulkan semua rasional yang lebih kecil darinya.

```math
D_{3/2}=\{q\in\mathbb Q:q<3/2\}.
```

Himpunan itu tidak memiliki anggota terbesar: jika $q<3/2$, rata-rata $q$ dan $3/2$ masih lebih kecil dari $3/2$ tetapi lebih besar dari $q$.

Richard Dedekind memakai ide pemotongan garis rasional untuk mendefinisikan bilangan real. Kata *cut* dalam bahasa Inggris berarti potongan; *Schnitt* adalah istilah Jerman yang dipakai dalam konteks ini. Potongan bukan titik yang sudah ada, melainkan himpunan yang membagi rasional menjadi bagian bawah dan pelengkapnya.

### Definisi formal

Sebuah **potongan Dedekind** adalah himpunan $A\subseteq\mathbb Q$ dengan empat sifat:

1. $A\ne\varnothing$.
2. $A\ne\mathbb Q$.
3. Bila $x\in A$ dan $y<x$ rasional, maka $y\in A$ (tertutup ke bawah).
4. Bila $x\in A$, ada rasional $y\in A$ dengan $x<y$ (tidak ada anggota terbesar).

Definisikan $\mathcal R$ sebagai himpunan semua potongan. Simbol $A,B,C$ akan menyatakan potongan; $x,y,z,p,q$ menyatakan bilangan rasional. Himpunan anggota $\mathcal R$ akan dilambangkan $\mathcal S$.

Potongan adalah objek matematika yang muncul dari himpunan bagian $\mathbb Q$. Belum ada jaminan bahwa semua objek tersebut bisa dijumlahkan atau dikalikan sehingga membentuk medan. Itulah pekerjaan kita berikutnya.

**Contoh 1.** Himpunan $\{q:q\leq5\}$ gagal sifat keempat. Himpunan $\{q:q<5\}$ berhasil.

**Contoh 2.** Himpunan $\{q:-1<q<2\}$ tidak kosong dan tidak sama dengan $\mathbb Q$, juga tidak memiliki terbesar. Tetapi gagal tertutup ke bawah.

Jika $a\in A$ dan $b\notin A$, maka selalu $a<b$. Sebab $a=b$ mustahil, sedangkan $b<a$ akan memaksa $b\in A$. Jadi semua rasional di luar potongan merupakan batas atas bagi anggota potongan.

### Penyisipan rasional

Untuk $r\in\mathbb Q$, definisikan

```math
\iota(r)=\{q\in\mathbb Q:q<r\}.
```

Empat sifat terbukti dari urutan rasional: $r-1$ masuk, $r$ tidak masuk, sifat bawah berasal dari transitivitas, dan rata-rata $(q+r)/2$ memberi anggota yang lebih besar.

Sebelum konstruksi selesai, $r$ sebagai bilangan rasional dan $\iota(r)$ sebagai himpunan rasional adalah objek berbeda. Setelah kita membuktikan bahwa $\iota$ mempertahankan operasi medan dan urutan, kita boleh mengidentifikasi keduanya dalam notasi biasa.

### Membangun potongan untuk akar dua tanpa memakai akar dua

Definisikan

```math
S=\{q\in\mathbb Q:q<0\ \text{atau}\ q^2<2\}.
```

Tidak ada simbol $\sqrt2$ dalam definisi itu.

- $0$ dan semua rasional negatif masuk.
- $2$ tidak masuk.
- Jika $y<x$ dan $x\in S$, maka bila $y<0$ langsung masuk. Bila $0\leq y<x$, kita tahu $x>0$ dan $y^2<x^2<2$.
- Untuk membuktikan tidak ada terbesar, jika $x<0$, ambil $0$. Jika $0\leq x$ dan $x^2<2$, pilih rasional

```math
h=\frac{2-x^2}{2(x+2)}.
```

Nilainya positif dan paling besar $1/2$ karena pembilang paling besar dua dan penyebut paling kecil empat. Maka

```math
(x+h)^2-x^2=h(2x+h)<2h(x+2)=2-x^2.
```

Jadi $x+h\in S$ dan $x+h>x$.

Kita telah membangun sebuah anggota $\mathcal R$. Nanti, sesudah perkalian didefinisikan, kita buktikan $S^2=\iota(2)$. Baru saat itu sah menamainya "akar kuadrat positif dari dua".

### Urutan sebagai inklusi

Untuk $A,B\in\mathcal R$, definisikan

```math
A\leq B\quad\Longleftrightarrow\quad A\subseteq B.
```

Untuk urutan ketat, $A<B$ berarti $A\subsetneq B$.

Urutan ini total. Jika $A$ tidak termuat dalam $B$, pilih $x\in A\setminus B$. Setiap $y\in B$ memenuhi $y<x$ (karena $x\notin B$), maka $y\in A$. Jadi $B\subseteq A$. Dengan demikian, setiap dua potongan dapat dibandingkan.

Refleksivitas, transitivitas, dan antisimetri mengikuti inklusi himpunan. Khususnya jika $r<s$ rasional, $\iota(r)$ termuat secara ketat dalam $\iota(s)$ karena $r$ masuk ke $\iota(s)$ tetapi tidak ke $\iota(r)$. Jadi penyisipan $\iota$ mempertahankan urutan dan injektif.

### Kelengkapan: supremum menjadi gabungan

Kata *supremum* berasal dari bahasa Latin *supremus*, yang berarti tertinggi. Secara matematika, supremum adalah batas atas terkecil, belum tentu anggota himpunan.

Misalkan $\mathcal S$ adalah himpunan tak kosong potongan dan memiliki batas atas $U\in\mathcal R$. Bentuk gabungan

```math
L=\bigcup_{A\in\mathcal S}A.
```

Periksa bahwa $L$ potongan.

1. Ada anggota $A\in\mathcal S$ dan $A$ tak kosong. Maka gabungan tak kosong.
2. Semua $A$ termuat dalam $U$, sehingga $L\subseteq U\ne\mathbb Q$.
3. Jika $x\in L$, ia berada dalam suatu $A\in\mathcal S$. Setiap $y<x$ termasuk $A$, sehingga termasuk $L$.
4. Untuk $x\in L$, gunakan tidak adanya anggota terbesar dalam $A$ yang memuat $x$ untuk memperoleh $y>x$ yang masih di $L$.

Sekarang setiap $A\in\mathcal S$ termuat dalam $L$; jadi $L$ batas atas. Bila $V$ batas atas lain, setiap $A\subseteq V$ sehingga $L\subseteq V$. Maka $L$ merupakan batas atas terkecil.

```math
\sup\mathcal S=\bigcup_{A\in\mathcal S}A.
```

Kesimpulan ini diperoleh langsung dari konstruksi, bukan mengasumsikan aksioma kelengkapan lebih dulu.

**Contoh 3.** Ambil $\mathcal S=\{\iota(r):r\in\mathbb Q,\ r^2<2,\ r\geq0\}$. Kumpulan ini tak kosong dan dibatasi atas oleh $\iota(2)$. Gabungannya adalah $S$: setiap rasional negatif berada dalam $\iota(0)$, setiap $0\leq q\in S$ memiliki anggota $r>q$ yang masih berkuadrat kurang dari dua, dan setiap $q<r$ berada di $S$.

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
- Bukan seluruh $\mathbb Q$: pilih $u\notin A$, $v\notin B$. Semua $a+b<u+v$, sehingga $u+v$ tidak masuk.
- Tertutup ke bawah: jika $w<a+b$, maka $w-a<b$ dan $w-a\in B$. Karena $w=a+(w-a)$, $w$ masuk.
- Tak punya terbesar: naikkan $a$ menjadi anggota $a'>a$ dari $A$, pertahankan $b$. Maka $a'+b>a+b$.

Asosiativitas dan komutativitas berasal dari asosiativitas dan komutativitas rasional. Misalnya, anggota $(A+B)+C$ berbentuk $(a+b)+c=a+(b+c)$; karena semua pilihan unsur bebas, inklusi kedua arah berlaku.

### Nol sebagai identitas

Definisikan $O=\iota(0)=\{q:q<0\}$.

Untuk $a\in A$ dan $b\in O$, $a+b<a$, sehingga $A+O\subseteq A$.

Sebaliknya, ambil $x\in A$. Pilih $a'\in A$ dengan $a'>x$. Maka

```math
x=a'+(x-a'),\qquad x-a'\in O.
```

Jadi $A\subseteq A+O$, dan $A+O=A$. Sifat "tidak ada terbesar" benar-benar digunakan di sini.

### Lemma melintasi potongan dengan kisi aditif

Kita memerlukan pendekatan yang terukur pada batas potongan tanpa menganggap batas itu sebagai bilangan real yang sudah tersedia.

**Lemma.** Untuk sembarang potongan $A$ dan rasional $\delta>0$, ada $a\in A$ dan $b\notin A$ dengan $b-a=\delta$. Lebih jauh, $b$ bisa dipilih bukan anggota terkecil pelengkap.

Bukti dimulai dengan memilih $l\in A$ dan $u\notin A$. Sifat Archimedes dari $\mathbb Q$ memberikan bilangan bulat positif $N$ sehingga $l+N\delta>u$. Akibatnya $l+N\delta\notin A$.

Lihat kisi terbatas $l,l+\delta,\ldots,l+N\delta$. Ada indeks positif terkecil $k$ yang anggotanya tidak masuk. Ambil

```math
a=l+(k-1)\delta,\qquad b=l+k\delta.
```

Jika $b$ bukan unsur terkecil pelengkap, selesai. Jika $b$ ternyata unsur terkecil pelengkap, pilih $a'\in A$ dengan $a'>a$, lalu $b'=b+(a'-a)$. Karena $b'>b$, maka $b'$ tidak masuk dan jelas bukan terkecil. Selain itu $b'-a'=\delta$.

Kita menggunakan hanya langkah kisi berhingga dan sifat Archimedes rasional; tidak ada supremum real tersembunyi.

### Invers aditif

Intuisi refleksi menawarkan himpunan $\{q:-q\notin A\}$. Tetapi jika $A=\iota(3)$, himpunan ini adalah $\{q:q\leq-3\}$, punya terbesar $-3$. Kita harus menghapus tepat ujung yang bermasalah.

Sebuah definisi seragam tanpa menyebut keberadaan unsur terkecil:

```math
-A=\{q\in\mathbb Q:\ \text{ada }b\notin A\text{ dengan } b<-q\}.
```

Artinya $-q$ berada di pelengkap dan bukan anggota terkecilnya. Jika pelengkap tidak memiliki terkecil, cukup $-q\notin A$.

Empat sifat:

1. Ambil $b\notin A$. Rasional $q=-b-1$ masuk karena $b<-q$; jadi tidak kosong.
2. Ambil $a\in A$. Maka $-a$ tidak masuk: tidak mungkin ada $b\notin A$ dengan $b<a$.
3. Jika $q$ masuk dengan saksi $b<-q$ dan $r<q$, maka $b<-r$, sehingga $r$ masuk.
4. Pilih $r$ rasional antara $q$ dan $-b$ (rata-ratanya cukup). Maka $r>q$ dan $b<-r$, sehingga $r$ masuk.

Sekarang buktikan $A+(-A)=O$.

Jika $a\in A$ dan $q\in -A$, ada $b\notin A$ dengan $b<-q$. Karena $a<b$, berlaku $a+q<0$. Jadi hasil tambah termuat dalam $O$.

Ambil sebaliknya sembarang $z<0$. Gunakan lemma kisi dengan $\delta=-z>0$. Diperoleh $a\in A,b\notin A$ yang bukan terkecil dan $b-a=-z$. Karena $b$ bukan terkecil pelengkap, $-b\in -A$. Akibatnya

```math
z=a-b=a+(-b)\in A+(-A).
```

Jadi invers aditif ada. Dalam grup komutatif, invers unik: jika $A+B=O$ dan $A+C=O$, maka $B=B+O=B+(A+C)=(B+A)+C=O+C=C$.

Dari keunikan diperoleh $-(-A)=A$, $-O=O$, dan $-(A+B)=(-A)+(-B)$. Semua kesimpulan ini telah sah bahkan sebelum perkalian dibangun.

### Inklusi dan translasi

Jika $A\subseteq B$, maka $A+C\subseteq B+C$. Jika inklusi semula ketat tetapi hasilnya sama, tambahkan $-C$ di kedua sisi dan gunakan asosiativitas untuk memperoleh $A=B$, kontradiksi.

Dengan demikian,

```math
A<B\quad\Longleftrightarrow\quad A+C<B+C.
```

Istilah *translasi* berasal dari Latin *transferre*, membawa melintasi. Secara aljabar, translasi berarti menggeser kedua objek dengan jumlah yang sama tanpa mengubah perbandingan.

### Bilangan positif

Definisikan $A>O$ sebagai "potongan positif". Ini setara dengan memiliki setidaknya satu rasional positif sebagai anggota: bila $A>O$, ada anggota $q\geq0$ yang bukan anggota $O$. Jika $q=0$, sifat keempat memberi anggota lebih besar, jadi positif. Sebaliknya anggota positif memaksa seluruh $O$ termuat dan inklusi ketat.

Karena urutan total, tepat satu dari $A=O$, $A>O$, $A<O$ berlaku. Translasi oleh $-A$ menunjukkan $A<O$ setara dengan $-A>O$.

Jika $A>O$ dan $B>O$, maka $A+B>A>O$, sehingga jumlah positif. Maka syarat kerucut positif (*positive cone*) untuk penjumlahan terpenuhi.

### Penjumlahan rasional dipertahankan

Untuk $r,s\in\mathbb Q$, setiap $a<r,b<s$ memberi $a+b<r+s$ sehingga $\iota(r)+\iota(s)\subseteq\iota(r+s)$. Jika $q<r+s$, letakkan $\delta=(r+s-q)/2>0$; maka

```math
q=(r-\delta)+(s-\delta).
```

Kedua suku berada dalam potongan yang tepat. Jadi $\iota(r)+\iota(s)=\iota(r+s)$. Invers aditif unik memberi $-\iota(r)=\iota(-r)$.

## Perkalian, kebalikan dan medan terurut lengkap (CII15.05)

### Mulai dari potongan positif

Perkalian himpunan biasa tidak langsung bekerja. Jika $A$ dan $B$ memuat bilangan negatif sebarang kecil, produk dua anggota negatif dapat menjadi positif sebarang besar. Jadi definisi tanpa pembatas tanda akan menghancurkan kondisi bukan seluruh $\mathbb Q$.

Untuk $A,B>O$, definisikan

```math
AB=\{q\in\mathbb Q:q\leq0\}
\ \cup\ \{ab:a\in A,\ b\in B,\ a>0,\ b>0\}.
```

Semua rasional tak positif sengaja disertakan. Bagian positif dibentuk hanya dari faktor positif di masing-masing potongan.

Periksa empat syarat:

- Tak kosong, karena memuat nol.
- Bukan seluruh $\mathbb Q$: pilih $u\notin A,v\notin B$. Karena potongan positif, keduanya positif. Semua produk $ab$ dari faktor positif memenuhi $ab<uv$, sehingga $uv$ bukan anggota.
- Tertutup ke bawah: jika $0<w<ab$, maka $w/b<a$ dan $w/b>0$, sehingga $w=(w/b)b$ berada di hasil kali. Bila $w\leq0$, sudah pasti masuk.
- Tak punya terbesar: untuk $q\leq0$, pilih anggota positif $a,b$ dan gunakan $ab>q$. Untuk $q=ab>0$, naikkan $a$ menjadi $a'>a$ yang masih dalam $A$, maka $a'b>q$.

Karena hasil kali mengandung anggota positif, $AB>O$. Ini membuktikan kerucut positif juga tertutup terhadap perkalian.

### Definisi untuk segala tanda

Untuk $A\geq O$, tetapkan $|A|=A$; untuk $A<O$, tetapkan $|A|=-A$. Ini nilai mutlak potongan, bukan jumlah elemen himpunan.

Untuk potongan nonnol, definisikan $AB=|A||B|$ bila tandanya sama, dan $AB=-(|A||B|)$ bila berbeda. Jika setidaknya salah satu nol, tetapkan $AB=O$.

Setiap nilai mutlak nonnol positif, sehingga perkalian yang dipakai pada ruas kanan telah tersedia. Tidak ada lingkaran definisi.

Segera dari konstruksi diperoleh $(-A)B=-(AB)$ dan $A(-B)=-(AB)$. Aturan ini memungkinkan kita mengurangi banyak pembuktian menjadi kasus semua faktor positif.

Komutativitas untuk positif bersumber dari $ab=ba$ rasional. Asosiativitas untuk positif bersumber dari setiap anggota positif produk rangkap berbentuk $abc$ dengan $a,b,c>0$ dari masing-masing potongan. Bagian tak positif selalu identik. Untuk tanda umum, jika suatu faktor nol kedua ruas nol; jika semua nonnol, nilai mutlak produk rangkap sama dan tandanya ditentukan oleh genap atau ganjil jumlah faktor negatif, tidak bergantung pada pengelompokan. Ini menetapkan asosiativitas dan komutativitas untuk seluruh $\mathcal R$.

### Satu sebagai identitas

Definisikan $I=\iota(1)$. Jelas $I\ne O$.

Untuk $A>O$, semua anggota tak positif dari $AI$ sudah termasuk $A$. Jika $q=ab>0$ dengan $a\in A$ dan $0<b<1$, maka $q<a$ sehingga $q\in A$. Jadi $AI\subseteq A$.

Sebaliknya $q\in A$. Jika $q\leq0$, $q$ masuk $AI$. Jika $q>0$, pilih $a'>q$ dalam $A$, lalu $0<q/a'<1$. Maka $q=a'(q/a')$ masuk $AI$.

Jadi $AI=A$ untuk positif, lalu untuk negatif memakai aturan tanda, dan untuk nol dari definisi.

### Lemma melintasi potongan dengan kisi multiplikatif

Untuk mengonstruksi kebalikan, diperlukan pasangan rasional positif di sisi berbeda suatu potongan yang rasionya tepat $\lambda>1$.

**Lemma.** Untuk $A>O$ dan $\lambda>1$ rasional, ada $a\in A$ positif dan $b\notin A$ positif dengan $b/a=\lambda$, serta $b$ bukan anggota terkecil pelengkap.

Pilih $l>0$ dalam $A$ dan $u\notin A$. Bilangan $l\lambda^N$ melampaui $u$ untuk $N$ cukup besar. Buktinya tidak memerlukan limit real: ketaksamaan Bernoulli untuk rasional positif memberi

```math
\lambda^N=(1+(\lambda-1))^N\geq1+N(\lambda-1).
```

Ruas kanan melampaui $u/l$ menurut sifat Archimedes rasional.

Ambil indeks pertama $k\geq1$ pada kisi berhingga $l,l\lambda,\ldots,l\lambda^N$ yang elemennya tidak masuk. Maka $a=l\lambda^{k-1}$ dan $b=l\lambda^k$ memenuhi rasio.

Jika $b$ adalah anggota terkecil pelengkap, naikkan $a$ menjadi $a'>a$ dalam $A$ dan ganti $b$ menjadi $b'=\lambda a'$. Maka $b'>b$; ia tetap di pelengkap dan bukan terkecil, sementara $b'/a'=\lambda$.

### Kebalikan perkalian

Untuk $A>O$, definisikan

```math
A^{-1}=\{q:q\leq0\}\cup
\{q\in\mathbb Q:q>0,\ \exists b\notin A,\ b<1/q\}.
```

Di sini $b$ otomatis positif karena $A>O$. Syarat eksistensial memastikan $1/q$ berada di pelengkap tetapi tidak di ujung terkecilnya.

Mengapa perlu syarat ketat? Jika $A=\iota(2)$, memakai syarat $1/q\notin A$ saja akan memasukkan $q=1/2$, padahal potongan yang diinginkan adalah $\iota(1/2)$ tanpa terbesar.

Verifikasi empat aksioma.

- Tak kosong karena $0$ masuk.
- Bukan seluruh $\mathbb Q$: untuk $a>0$ dalam $A$, $1/a$ tidak masuk karena tidak ada anggota pelengkap yang kurang dari $a$.
- Tertutup ke bawah: jika $q>0$ masuk dan $0<r<q$, maka $1/r>1/q>b$, sehingga $r$ masuk. Jika $r\leq0$, sudah masuk.
- Tidak ada terbesar: ada anggota positif, karena untuk $b\notin A$ ambil $q=1/(b+1)>0$ dengan $b<1/q$. Bagi anggota $q>0$ dengan saksi $b<1/q$, pilih rasional $c$ antara $b$ dan $1/q$. Maka $1/c>q$ dan tetap masuk karena $b<c$.

Jadi $A^{-1}>O$ merupakan potongan.

**Bukti $AA^{-1}=I$.** Semua anggota nonpositif hasil kali ada di $I$. Jika $a>0$ anggota $A$ dan $q>0$ anggota $A^{-1}$, ada $b\notin A$ dengan $a<b<1/q$, sehingga $aq<1$. Maka $AA^{-1}\subseteq I$.

Ambil $0<z<1$ rasional. Terapkan lemma multiplikatif dengan $\lambda=1/z$. Diperoleh $a\in A$ dan $b\notin A$ positif, $b/a=1/z$, dengan $b$ bukan terkecil pelengkap. Maka $1/b\in A^{-1}$ dan

```math
z=\frac{a}{b}=a\left(\frac1b\right)\in AA^{-1}.
```

Jadi $I\subseteq AA^{-1}$. Untuk $A<O$ definisikan $A^{-1}=-((-A)^{-1})$. Aturan tanda memberikan $AA^{-1}=I$. Nol tidak memiliki kebalikan karena selalu $OB=O\ne I$.

### Distributivitas: bagian yang paling membutuhkan kehati-hatian

Kita harus membuktikan $A(B+C)=AB+AC$ tanpa memakai hukum tersebut terlebih dahulu.

Ambil $A,B,C>O$. Kedua ruas adalah potongan positif dan memuat semua rasional tak positif. Jadi cukup memeriksa anggota positif.

Sebuah lemma kecil memudahkan kedua inklusi: jika $U,V>O$ dan $z>0$ berada dalam $U+V$, maka $z=u+v$ dapat ditulis dengan $u>0$ di $U$ dan $v>0$ di $V$.

Buktinya: awalnya $z=u_0+v_0$ dengan $u_0\in U,v_0\in V$, tetapi salah satu mungkin tidak positif. Jika $u_0\leq0$, maka $v_0\geq z>0$. Pilih $0<u<z$ yang juga dalam $U$; pilihan ada karena $U$ mengandung positif dan tertutup ke bawah. Tetapkan $v=z-u>0$. Karena $v<z\leq v_0$, $v\in V$. Jika justru $v_0\leq0$, lakukan pertukaran peran. Jika keduanya positif, tidak perlu perubahan.

Ini menutup celah pada argumen sumber R4 hlm. 597: jumlah positif dua anggota tidak otomatis berarti masing-masing anggota positif.

**Inklusi pertama.** Jika $z>0$ berada dalam $A(B+C)$, maka $z=a d$ untuk $a>0$ di $A$ dan $d>0$ di $B+C$. Dengan lemma, tulis $d=b+c$ dengan $b>0$ di $B$ dan $c>0$ di $C$. Distributivitas rasional memberi

```math
z=a(b+c)=ab+ac\in AB+AC.
```

**Inklusi kedua.** Jika $z>0$ berada dalam $AB+AC$, pakai lemma lagi untuk menulis $z=a_1b+a_2c$ dengan semuanya positif pada potongan yang sesuai. Jika $a_1\leq a_2$, gunakan

```math
z=a_2\left(\frac{a_1}{a_2}b+c\right).
```

Karena $0<(a_1/a_2)b\leq b$, faktor baru masih di $B$. Jumlah dalam kurung positif di $B+C$. Maka $z\in A(B+C)$. Jika $a_2\leq a_1$, lakukan pertukaran peran.

Terbukti distributivitas untuk tiga potongan positif.

### Perluasan distributivitas ke semua tanda tanpa melingkar

Kasus nol jelas. Bila $A>O$ dan $B,C<O$, tulis $B=-B'$ dan $C=-C'$ dengan $B',C'>O$. Aturan invers penjumlahan serta aturan tanda produk mengubah kedua ruas menjadi negatif dari identitas distributif positif.

Sekarang $A>O$, $B=-B'<O$, dan $C>O$. Karena urutan total, ada tiga kemungkinan.

- Jika $C>B'$, potongan $D=C-B'$ positif. Karena $C=D+B'$, identitas positif memberikan $AC=AD+AB'$. Maka $AD=AC-AB'=AB+AC$, tepat $A(B+C)$.
- Jika $C=B'$, kedua ruas nol, sebab $AB=-AB'$ dan $AC=AB'$.
- Jika $C<B'$, potongan $D=B'-C$ positif. Karena $B'=D+C$, distributivitas positif memberi $AB'=AD+AC$. Maka $-AD=-AB'+AC=AB+AC$. Tetapi $B+C=-D$, jadi ruas kiri sama dengan $A(B+C)$.

Kasus $B>O,C<O$ mengikuti komutativitas penjumlahan. Jika $A<O$, tulis $A=-A'$ dengan $A'>O$ dan gunakan aturan tanda produk dan invers penjumlahan pada identitas yang sudah dibuktikan untuk $A'$. Tidak ada langkah menggunakan distributivitas yang belum terbukti.

### Kompatibilitas perkalian dan urutan

Jika $A<B$ dan $C>O$, translasi memberi $B-A>O$. Produk $(B-A)C>O$ karena kedua faktor positif. Kini distributivitas sah, sehingga $BC-AC>O$; translasi kembali menghasilkan $AC<BC$.

Jika $C<O$, gunakan $-C>O$ dan negasi membalik urutan (dari translasi), maka $AC>BC$. Untuk $C=O$, keduanya sama.

### $\iota$ mempertahankan perkalian rasional

Ambil $r,s>0$ rasional. Setiap produk positif $ab$ dengan $a<r,b<s$ memenuhi $ab<rs$, sehingga $\iota(r)\iota(s)\subseteq\iota(rs)$ (termasuk nonpositif).

Sebaliknya $0<q<rs$. Pilih rasional $a$ antara $q/s$ dan $r$, misalnya rata-ratanya. Maka $0<a<r$ dan $0<q/a<s$. Jadi $q=a(q/a)$ masuk produk. Kasus tak positif otomatis, dan tanda umum dari invers aditif. Maka

```math
\iota(rs)=\iota(r)\iota(s).
```

Dengan keunikan kebalikan, $\iota(r^{-1})=\iota(r)^{-1}$ untuk $r\ne0$.

### Menutup konstruksi akar dua

Potongan $S$ dari unit .03 positif. Bila $a,b>0$ berada di $S$, $a^2<2$ dan $b^2<2$, sehingga $(ab)^2<4$. Dari urutan rasional dan $ab>0$, didapat $ab<2$. Maka $SS\subseteq\iota(2)$.

Untuk arah sebaliknya, ambil $0<q<2$ rasional. Kita perlu mendapatkan $a,b>0$ rasional dengan kuadrat keduanya kurang dari dua dan $ab=q$, tidak boleh memakai akar dua real.

Andaikan tidak ada rasional positif $a$ dengan $q<a^2<2$. Pilih bilangan bulat $N$ begitu besar sehingga $5/N<2-q$. Perhatikan kisi $0,1/N,\ldots,2$. Pilih $k$ terbesar dengan $(k/N)^2<2$ (ada, sebab nol masuk dan dua tidak). Maka $(k+1)^2/N^2\geq2$, dan selisih kedua kuadrat $(2k+1)/N^2\leq (4N+1)/N^2\leq5/N$. Akibatnya

```math
2-\frac5N\leq\left(\frac{k}{N}\right)^2<2
```

Karena $5/N<2-q$, kuadrat itu tetap lebih besar dari $q$. Jadi pilih $a=k/N>0$, memenuhi $a^2>q$. Pilih $b=q/a$, sehingga $0<b<a$ dan $b^2<a^2<2$. Maka $q=ab$ masuk $SS$. Semua nonpositif juga masuk, jadi $SS=\iota(2)$.

Karena $S>O$, ini adalah akar kuadrat positif dua. Ia bukan $\iota(r)$ untuk rasional $r$: seandainya demikian, $r^2=2$ melalui injektivitas $\iota$. Ketakrasionalan akar dua telah dibuktikan melalui argumen paritas di Basic Math.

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

1. Periksa empat aksioma untuk $\{q\in\mathbb Q:q<-7/3\}$.
2. Manakah aksioma yang gagal pada $\{q:q\leq-7/3\}$?
3. Manakah aksioma yang gagal pada $\{q:0<q<4\}$?
4. Manakah aksioma yang gagal pada $\varnothing$ dan $\mathbb Q$?
5. Buktikan $\mathbb Q\setminus A$ tertutup ke atas.
6. Buktikan jika $x\in A,y\notin A$ maka $x<y$.
7. Buktikan bahwa dua potongan berbeda tidak dapat saling tak termuat.
8. Tunjukkan $\iota(-2)<\iota(-1/3)$ dengan saksi inklusi ketat.
9. Tunjukkan bahwa $\iota(r)=\iota(s)$ memaksa $r=s$.
10. Untuk $T=\{q:q<0\ \text{atau}\ q^2<3\}$, buktikan $T$ potongan tanpa memakai $\sqrt3$.
11. Periksa apakah $\{q:q<0\ \text{atau}\ q^2\leq4\}$ merupakan potongan.
12. Hitung supremum $\{\iota(2-1/n):n\geq1\}$.
13. Hitung $\sup\{\iota(r):r\in\mathbb Q,\ -1<r<1\}$.
14. Tunjukkan $\{\iota(n):n\in\mathbb N\}$ tak memiliki batas atas di $\mathcal R$.
15. Hitung irisan $\bigcap_{n\geq1}\iota(-1+1/n)$; apakah ia potongan?
16. Hitung gabungan dua potongan $A$ dan $B$ dalam kasus $A<B$.
17. Buktikan sifat Archimedes untuk $\mathcal R$: untuk setiap $A$, ada $n\in\mathbb N$ dengan $A<\iota(n)$.

### B. Penjumlahan, refleksi dan translasi

18. Hitung $\iota(3/5)+\iota(-7/10)$ dari penyisipan.
19. Berikan representasi $q=-1/4=a+b$ dengan $a<1/2,b<-1/2$.
20. Untuk $A=\iota(2),B=\iota(3)$, uraikan bukti bahwa $5$ bukan anggota $A+B$.
21. Jelaskan mengapa $A+O=A$ menggunakan sifat tanpa terbesar.
22. Jika $A=\iota(-3)$, hitung refleksi naif $\{q:-q\notin A\}$ dan refleksi yang benar.
23. Pada $A=\iota(5/4)$, $\delta=1/3$, temukan pasangan $a\in A,b\notin A$ dengan $b-a=\delta$ dan $b$ bukan terkecil.
24. Bila pada kisi aditif ditemukan $b$ yang terkecil di pelengkap, buktikan cara menggeser pasangan tetap mempertahankan $\delta$.
25. Untuk setiap $z<0$, konstruksikan representasi $z$ sebagai anggota $\iota(7/3)+(-\iota(7/3))$.
26. Dari aksioma grup, buktikan $-(A+B)=(-A)+(-B)$.
27. Buktikan $A+C=B+C$ memaksa $A=B$.
28. Jika $A<B$, buktikan $-B<-A$ melalui translasi.
29. Tunjukkan $A>O$ tepat ketika $A$ memiliki anggota rasional positif.
30. Buktikan $A+B>O$ untuk $A,B>O$.
31. Jika $A<B$, temukan rasional $r$ dengan $A<\iota(r)<B$.
32. Gunakan invers aditif untuk menjelaskan rumus infimum pada kumpulan potongan tak kosong dengan batas bawah.

### C. Perkalian dan kompatibilitas

33. Mengapa $\{ab:a\in\iota(1),b\in\iota(1)\}$ sama dengan $\mathbb Q$?
34. Untuk $A=\iota(2),B=\iota(3)$, buktikan $5\in AB$ dengan faktor rasional positif yang sah.
35. Buktikan $6\notin AB$ untuk pasangan sebelumnya.
36. Buktikan bahwa $AB$ tidak memiliki terbesar bila $A,B>O$.
37. Hitung $\iota(-3/4)\iota(-8/9)$ dan $\iota(2/3)\iota(-9/4)$.
38. Buktikan $(-A)(-B)=AB$ dengan aturan tanda, termasuk kasus nol.
39. Untuk $A>O$, jelaskan mengapa $q=0$ perlu termuat dalam definisi $AB$.
40. Untuk $A>O$, buktikan $AI=A$ dengan kedua inklusi.
41. Pada $A=\iota(4/3)$, cari $a\in A$ positif, $b\notin A$ bukan terkecil, dan $b/a=3/2$.
42. Mengapa $(1+\delta)^N\geq1+N\delta$ untuk $\delta>0$ dapat digunakan tanpa konsep limit real?
43. Hitung potongan kebalikan dari $\iota(5/2)$ dan dari $\iota(-2/5)$.
44. Jika $q>0$ berada dalam $A^{-1}$ dengan $A>O$, buktikan ada anggota positif yang lebih besar dalam $A^{-1}$.
45. Buktikan bahwa kebalikan perkalian unik.
46. Tunjukkan contoh $z>0$ di $B+C$ yang mula-mula diwakili oleh dua suku dengan salah satu tidak positif; lalu ubah representasi agar keduanya positif.
47. Untuk $A,B,C>O$, jika $a_1b+a_2c$ dengan $a_1>a_2>0$, tulis sebagai anggota $A(B+C)$.
48. Jika $A>O$, $B<O$, $C>O$, dan $B+C=O$, periksa distributivitas langsung.
49. Buktikan $A<B,C<O$ menghasilkan $AC>BC$.
50. Dengan konstruksi rasional, buktikan $T^2=\iota(3)$ untuk potongan $T$ pada nomor 10.

## Penyelesaian latihan

1. $-3$ masuk, $-7/3$ tidak; sifat bawah dari transitivitas. Untuk $q<-7/3$, rata-rata $q$ dan $-7/3$ masuk dan lebih besar. Jadi potongan.
2. Tidak ada terbesar gagal: $-7/3$ terbesar.
3. Tertutup ke bawah gagal, misalnya $1$ masuk tetapi $-1<1$ tidak masuk.
4. $\varnothing$ gagal tak kosong; $\mathbb Q$ gagal bukan seluruh rasional.
5. Jika $x\notin A$ dan $y>x$, andaikan $y\in A$; sifat bawah memaksa $x\in A$, kontradiksi.
6. Kesamaan mustahil. Jika $y<x$, sifat bawah memberi $y\in A$, kontradiksi.
7. Jika $x\in A\setminus B$, setiap $y\in B$ lebih kecil dari $x$, jadi masuk $A$. Maka $B\subsetneq A$. Argumen simetris jika yang diketahui $y\in B\setminus A$.
8. Semua $q<-2$ memenuhi $q<-1/3$. Rasional $-2$ masuk potongan kedua tetapi bukan pertama.
9. Jika $r<s$, $r\in\iota(s)$ dan $r\notin\iota(r)$, kontradiksi. Jika $s<r$ serupa. Maka sama.
10. $0$ masuk dan $2$ tidak. Sifat bawah seperti pada akar dua. Jika $x<0$, gunakan nol; jika $x\geq0$ dan $x^2<3$, ambil $h=(3-x^2)/(2(x+3))$, sehingga $0<h\leq1/2$ dan $h(2x+h)<2h(x+3)=3-x^2$. Maka $x+h$ masuk.
11. Gagal: $2$ masuk dan merupakan terbesar. Syarat ketat diperlukan.
12. Gabungannya $\iota(2)$. Tiap anggota gabungan kurang dari dua. Untuk $q<2$, pilih $n$ sehingga $1/n<2-q$ melalui Archimedes; maka $q<2-1/n$, berarti masuk gabungan.
13. Gabungan $\iota(1)$. Inklusi maju jelas. Jika $q<1$, pilih rasional $r$ antara $\max(q,-1)$ dan satu, sehingga $q\in\iota(r)$.
14. Andaikan $U$ batas atas. Ambil $u\notin U$ rasional dan $n>u$ dengan Archimedes. Maka $u\in\iota(n)\subseteq U$, kontradiksi.
15. Irisan $\{q:q\leq-1\}$: semua $q\leq-1$ masuk, dan bila $q>-1$ pilih $n$ dengan $1/n<q+1$. Irisan memiliki terbesar $-1$, jadi bukan potongan.
16. $A\subsetneq B$ maka $A\cup B=B$. Ini maksimum, sekaligus supremum dua unsur.
17. Pilih $u\notin A$. Untuk $n>u$, semua $a\in A$ memenuhi $a<u<n$. Maka $A\subseteq\iota(n)$ dan $u$ saksi inklusi ketat.
18. $\iota(3/5-7/10)=\iota(-1/10)$.
19. Pilih $a=3/8,b=-5/8$; jumlah $-2/8=-1/4$, dan $3/8<1/2,-5/8<-1/2$.
20. Jika $a<2$ dan $b<3$, maka $a+b<5$ oleh urutan rasional. Jadi tak ada representasi $5=a+b$.
21. $A+O\subseteq A$ oleh sifat bawah. Untuk $q\in A$, pilih $a>q$ dalam $A$ (inilah penggunaan tanpa terbesar), lalu $q=a+(q-a)$ dengan $q-a<0$.
22. Naif $\{q:q\leq3\}$ memiliki terbesar. Yang benar $\{q:q<3\}=\iota(3)$.
23. Ambil $a=7/6,b=3/2$; $a<5/4<b$ dan $b-a=1/3$. Karena $b>5/4$, ia bukan terkecil pelengkap.
24. Pilih $a'>a$ dalam $A$. Ganti $b'=b+a'-a$. Karena $b'>b$, ia di pelengkap dan bukan terkecil; $b'-a'=b-a=\delta$.
25. Tetapkan $a=7/3+z/2$ dan $b=-7/3+z/2$. Keduanya berada di potongan yang sesuai karena $z<0$, dan jumlahnya $z$.
26. Jumlah $(A+B)+((-A)+(-B))$ dapat dikelompokkan menjadi $(A+(-A))+(B+(-B))=O$. Keunikan invers membuktikan klaim.
27. Tambahkan $-C$ pada kedua ruas, gunakan asosiativitas dan identitas nol.
28. Dari $A<B$, tambahkan $(-A)+(-B)$ ke dua ruas; didapat $-B<-A$.
29. Jika $A>O$, ada $q\in A\setminus O$ dengan $q\geq0$; bila nol gunakan anggota yang lebih besar. Jika $A$ memuat positif, seluruh rasional negatif termuat dan inklusi ketat.
30. Karena $B>O$, translasi oleh $A$ memberi $A+B>A+O=A>O$.
31. Pilih $x\in B\setminus A$; naikkan menjadi $y>x$ dalam $B$. Pilih $r$ rasional antara $x$ dan $y$. Semua anggota $A$ kurang dari $x<r$ dan $x$ menjadi saksi $A<\iota(r)$. Karena $r<y$, $r\in B$ tetapi $r\notin\iota(r)$; juga setiap anggota $\iota(r)$ berada di $B$. Jadi $\iota(r)<B$.
32. Negasi membalik urutan, sehingga $\{-A:A\in\mathcal S\}$ tak kosong dan berbatas atas. Jika $U$ supremumnya, $-U$ adalah batas bawah $\mathcal S$. Setiap batas bawah $V$ menghasilkan batas atas $-V$ dari kumpulan negasi, maka $U\leq-V$ dan $V\leq-U$. Jadi $-U=\inf\mathcal S$.
33. Untuk $q>0$, pilih $a<-\max(1,q)$, $b=q/a<0$; keduanya kurang dari satu. Untuk $q=0$ gunakan $a=b=0$. Untuk $q<0$, pilih $a<-\max(1,-q)$ sehingga $b=q/a$ positif kurang dari satu. Jadi setiap rasional masuk.
34. Pilih $a=7/4<2$ dan $b=20/7<3$, keduanya positif, produk lima.
35. Semua produk faktor positif $a<2,b<3$ memenuhi $ab<6$. Enam positif, bukan anggota bagian nonpositif, maka tidak masuk.
36. Bila $q\leq0$ anggota, pilih produk positif. Bila $q=ab>0$, naikkan $a$ ke $a'>a$ dalam $A$; $a'b$ anggota lebih besar.
37. Hasil berturut-turut $\iota(2/3)$ dan $\iota(-3/2)$.
38. Jika salah satu nol, kedua ruas nol. Jika keduanya nonnol, mengganti kedua tanda tidak mengubah kesamaan atau perbedaan tanda; nilai mutlak juga sama, hasil identik.
39. Produk positif mungkin memuat anggota positif, tetapi sifat bawah menuntut semua rasional yang lebih kecil, termasuk nol dan negatif. Mengambil hanya produk faktor positif akan gagal aksioma ini.
40. Jika $q=ab$ dengan $a\in A$ positif dan $0<b<1$, $q<a$; nonpositif juga di $A$. Sebaliknya jika $q>0$ di $A$, pilih $a'>q$ dalam $A$, lalu $q=a'(q/a')$ dengan $0<q/a'<1$. Jika $q\leq0$, langsung masuk. Kedua inklusi memberi kesamaan.
41. Ambil $a=1,b=3/2$. Keduanya memenuhi posisi, dan $3/2>4/3$ sehingga bukan terkecil pelengkap.
42. Ini ketaksamaan rasional terbatas dari induksi: kalikan ketaksamaan tingkat $N$ dengan $1+\delta>0$, peroleh $1+(N+1)\delta+N\delta^2\geq1+(N+1)\delta$. Tidak perlu limit.
43. $\iota(2/5)$ dan $\iota(-5/2)$, oleh perkalian rasional yang dipertahankan dan aturan tanda.
44. Ada $b\notin A$ dengan $b<1/q$. Pilih rasional $c$ di antaranya. Semua positif; $1/c>q$, dan $b<c=1/(1/c)$ menjadi saksi $1/c\in A^{-1}$.
45. Jika $AB=AC=I$, maka $B=BI=B(AC)=(BA)C=IC=C$.
46. Gunakan $B=\iota(2),C=\iota(3)$ dan $z=1$. Representasi awal $-1+2=1$ mempunyai suku pertama negatif. Ganti menjadi $1/2+1/2=1$; keduanya positif di potongan masing-masing.
47. Gunakan $a_1[b+(a_2/a_1)c]$. Karena $(a_2/a_1)c<c$, suku itu di $C$; jumlah dalam kurung positif berada di $B+C$.
48. $C=-B$, sehingga $AB+AC=AB+A(-B)=AB-AB=O$. Ruas kiri $AO=O$.
49. $-C>O$. Sudah terbukti $A(-C)<B(-C)$; balik ketaksamaan dengan negasi dan gunakan aturan tanda, menghasilkan $AC>BC$.
50. Inklusi $T^2\subseteq\iota(3)$ karena faktor positif $a,b$ dengan $a^2,b^2<3$ memenuhi $(ab)^2<9$ sehingga $ab<3$. Sebaliknya, untuk $0<q<3$, pilih $N$ dengan $5/N<3-q$. Pada kisi $0,1/N,\ldots,2$, ambil titik terakhir $a$ dengan $a^2<3$. Kuadrat titik berikutnya $\geq3$; selisih kuadrat paling besar $5/N$, maka $q<a^2<3$. Tetapkan $b=q/a<a$, sehingga $b^2<3$ dan $q=ab$ masuk produk. Nonpositif sudah masuk. Jadi sama.

## Evaluasi mandiri

1. Untuk kumpulan tak kosong potongan $\mathcal S$ berbatas atas, buktikan gabungan adalah supremum, termasuk empat aksioma potongan.
2. Definisikan potongan $H=\{q:q<0\text{ atau }q^2<5\}$. Buktikan bahwa $H$ tak punya terbesar tanpa menggunakan bilangan real yang belum dibangun.
3. Buktikan lemma aditif dengan kisi $l+k\delta$ dan jelaskan penggeseran saat ujung pelengkap merupakan anggota terkecil pelengkap.
4. Buktikan dari definisi eksistensial $-A$ bahwa ia potongan dan $A+(-A)=O$.
5. Buktikan bahwa $\iota$ mempertahankan penjumlahan, urutan ketat dan invers aditif.
6. Definisikan perkalian potongan positif dan buktikan tertutup ke bawah serta bukan seluruh $\mathbb Q$.
7. Buktikan lemma multiplikatif dari Bernoulli rasional, lalu gunakan untuk $AA^{-1}=I$.
8. Buktikan lemma representasi jumlah positif dengan dua suku positif, lalu distributivitas untuk $A,B,C>O$.
9. Jika $A>O,B< O,C>O$ dan $B+C< O$, buktikan distributivitas tanpa mengasumsikan distributivitas tanda campuran lebih dahulu.
10. Buktikan $H^2=\iota(5)$ (dengan $H$ dari evaluasi 2) memakai kisi rasional. Jelaskan sifat medan terurut lengkap mana yang masih harus diverifikasi setelah supremum dibangun.

## Penyelesaian evaluasi

1. Setiap $x$ dalam gabungan mempunyai saksi $A\in\mathcal S$ yang memuatnya. Ketertutupan bawah dan tanpa terbesar mengikuti dari saksi itu. Karena $\mathcal S$ tak kosong dan setiap anggotanya tak kosong, gabungan tak kosong. Semua anggota $\mathcal S$ termuat dalam suatu batas atas $U\ne\mathbb Q$, sehingga gabungan bukan seluruh rasional. Ia memuat setiap anggota $\mathcal S$; setiap batas atas lain harus memuat semuanya dan karenanya gabungan. Jadi supremum.
2. Jika $x<0$, nol lebih besar dan masuk. Jika $x\geq0$ dan $x^2<5$, ambil $h=(5-x^2)/(2(x+5))$. Ini rasional positif dan paling besar $1/2$. Maka $(x+h)^2-x^2=h(2x+h)<2h(x+5)=5-x^2$, sehingga $x+h\in H$ dan lebih besar.
3. Pilih $l\in A,u\notin A$. Sifat Archimedes rasional menghasilkan $N$ dengan $l+N\delta>u$, titik itu tidak di $A$. Dengan indeks pertama yang keluar, dapatkan $a=l+(k-1)\delta\in A$ dan $b=l+k\delta\notin A$. Jika $b$ terkecil pelengkap, naikkan $a$ ke $a'>a$ di $A$, pilih $b'=b+(a'-a)$. Ia berada di luar potongan, lebih besar dari $b$, dan $b'-a'=\delta$.
4. Ketertutupan bawah mengikuti semakin kecil $q$ membuat $-q$ semakin besar. Untuk tak kosong gunakan $q=-b-1$ dari $b\notin A$; untuk bukan seluruh rasional, $-a$ tidak masuk jika $a\in A$. Untuk tanpa terbesar, jika $b<-q$, pilih $q<r<-b$. Penjumlahan termuat dalam $O$ karena $a<b<-q$. Untuk $z<0$, lemma aditif menghasilkan $b-a=-z$ dengan $b$ bukan terkecil pelengkap, sehingga $-b\in-A$ dan $z=a-b$. Maka kedua inklusi berlaku.
5. Jika $a<r,b<s$ maka $a+b<r+s$. Jika $q<r+s$, tulis $q=(r-\delta)+(s-\delta)$ dengan $\delta=(r+s-q)/2>0$. Untuk $r<s$, $r$ menjadi saksi inklusi ketat. Maka $\iota$ injektif. Karena $\iota(r)+\iota(-r)=\iota(0)=O$, keunikan invers memberi $-\iota(r)=\iota(-r)$.
6. Definisi menyertakan seluruh $q\leq0$ serta produk $ab$ faktor positif dari masing-masing potongan. Bila $0<w<ab$, $w/b<a$ sehingga $w/b$ masuk potongan $A$, dan $w=(w/b)b$ masuk produk. Untuk unsur nonpositif atau $w\leq0$ otomatis. Pilih $u\notin A,v\notin B$; karena potongan positif, $u,v>0$. Semua $ab<uv$, sehingga $uv$ tidak masuk. Dua sifat lain diperoleh dari adanya nol dan menaikkan faktor positif.
7. Ambil $l>0\in A,u\notin A$. Karena $(1+\lambda-1)^N\geq1+N(\lambda-1)$, sifat Archimedes menjamin $l\lambda^N>u$. Indeks pertama di pelengkap memberi $b/a=\lambda$. Jika $b$ terkecil, naikkan $a$ ke $a'$ dan tetapkan $b'=\lambda a'$. Untuk inklusi $AA^{-1}\subseteq I$, setiap produk positif $aq$ memenuhi $a<b<1/q$ untuk suatu saksi $b$ pelengkap, jadi $aq<1$. Untuk $0<z<1$, lemma dengan $\lambda=1/z$ menghasilkan $a,b$ dengan $b$ bukan terkecil; $1/b$ berada dalam kebalikan dan $z=a/b$. Nonpositif otomatis. Maka sama.
8. Jika $z=u_0+v_0>0$ dan $u_0\leq0$, pilih $0<u<z$ di $U$ dan tetapkan $v=z-u$. Karena $v<z\leq v_0$, $v\in V$; jika $v_0\leq0$, tukar peran. Untuk inklusi pertama distributivitas, $z=ad$ positif dengan $d\in B+C$ positif, gunakan lemma untuk $d=b+c$ dengan keduanya positif lalu $ad=ab+ac$. Untuk inklusi kedua, gunakan lemma pada $AB+AC$ sehingga $z=a_1b+a_2c$ dengan faktor positif; bila $a_1\leq a_2$, tulis $a_2[(a_1/a_2)b+c]$. Suku terukur pertama berada di $B$ oleh sifat bawah. Tukar peran bila ketaksamaan terbalik. Semua rasional tak positif otomatis termuat pada kedua ruas.
9. Tulis $B=-B'$, $B'>O$. Karena $B+C< O$, $D=B'-C>O$ serta $B'=D+C$. Distributivitas positif memberi $AB'=AD+AC$. Pindahkan $AD$ atau negasikan dari persamaan grup aditif untuk $-AD=-AB'+AC=AB+AC$. Tetapi $B+C=-D$, sehingga $A(B+C)=A(-D)=-AD$ oleh aturan tanda yang telah tersedia. Kesamaan terbukti.
10. Jika $a,b>0$ di $H$, $(ab)^2<25$ sehingga $ab<5$. Untuk $0<q<5$ pilih $N$ dengan $7/N<5-q$ dan kisi $0,1/N,\ldots,3$. Pilih titik terakhir $a$ dengan $a^2<5$. Selisih kuadrat titik berikutnya paling besar $7/N$; akibatnya $q<a^2<5$. Ambil $b=q/a$, sehingga $0<b<a$ dan $b^2<5$. Ini membuktikan setiap $0<q<5$ ada dalam produk; nonpositif otomatis. Jadi $H^2=\iota(5)$. Supremum saja hanya membuktikan kelengkapan urutan. Masih perlu mengonstruksi operasi yang tertutup pada potongan, identitas berbeda, invers, komutativitas, asosiativitas, distributivitas serta kompatibilitas urutan. Unit .04–.05 telah menyelesaikan seluruh daftar itu.

## Rujukan dan batas materi

- [R4] Michael Spivak, *Calculus*, edisi keempat, hlm. 588–598. Hlm. 588–590: potongan, urutan, supremum gabungan. Hlm. 591–594: penjumlahan, nol, invers, lemma aditif dengan sifat Archimedes, kerucut positif dan translasi. Hlm. 594–598: perkalian positif dan aturan tanda, identitas, kebalikan, lemma multiplikatif dengan Bernoulli, dan distributivitas. Pembuktian distributivitas hlm. 597 dilengkapi lemma representasi positif untuk kedua inklusi; representasi jumlah positif dari dua potongan positif tidak otomatis mempunyai dua suku positif.
- [R4] hlm. 581–587 (medan, keterurutan, sifat Archimedes, kelengkapan); lihat unit CII15 sebelumnya. Hlm. 598–600 menawarkan konstruksi alternatif dengan urutan Cauchy dan representasi desimal; itu bukan bagian yang diasumsikan di sini dan dibahas berikutnya.
- Semua contoh, latihan, dan penyelesaian di unit ini disusun baru. Pembuktian hanya menggunakan sifat medan terurut $\mathbb Q$, dasar teori himpunan, Archimedes rasional dan induksi; keberadaan $\mathbb R$ tidak digunakan untuk membuktikan keberadaannya sendiri.
