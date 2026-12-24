# Bab PC 1.1 A — Relasi, fungsi, domain, kodomain, dan citra

> **Pertanyaan utama:** ketika dua rumus memberikan hasil yang sama, apakah keduanya selalu menentukan fungsi yang sama?

Basic Math sudah mengajarkan cara menghitung nilai fungsi, membaca koordinat, dan mengenali pemetaan. Pada Precalculus kita akan menguji asumsi di balik cara kerja itu.

Sasaran kita bukan mengulang aturan substitusi. Kita ingin tahu objek apa yang sesungguhnya sedang dipelajari, kapan objek tersebut terdefinisi, dan bagaimana membuktikan dua objek sama.

Bab ini adalah bagian A dari PC 1.1. Operasi fungsi dan komposisi akan diperdalam pada bagian B; injektivitas, surjektivitas, invers dan persamaan fungsi pada bagian berikutnya.

## 1. Dari aturan hitung menuju sebuah objek

Bayangkan sebuah toko bunga menjual buket dengan harga tetap Rp18.000 per unit. Biaya total untuk membeli $q$ buket adalah

```math
C(q)=18\,000q.
```

Mungkin kita tergoda langsung memasukkan bilangan apa pun untuk $q$. Tetapi membeli $-3$ buket bukan transaksi pembelian yang dimaksud, dan membeli $1/2$ buket belum tentu diizinkan.

Sebelum menghitung, tentukan masukan yang diizinkan. Misalnya, $q$ adalah bilangan bulat taknegatif:

```math
D=\{0,1,2,3,\ldots\}.
```

Dalam model ini, $C(3)=54\,000$ rupiah. Kita sedang menggunakan fungsi, bukan sekadar persamaan dengan dua variabel.

Perhatikan tiga hal yang berbeda.

- Huruf $C$ menamai seluruh fungsi biaya.
- Huruf $q$ adalah masukan, yaitu banyak barang.
- Simbol $C(3)$ menyatakan satu nilai hasil, bukan keseluruhan fungsi.

Pembedaan ini penting kelak. Kalkulus, misalnya, menghasilkan fungsi baru dari fungsi yang sedang kita pelajari.

### Asal kata dan dasar pengetahuan

Kata *function* berakar pada Latin *functio*, yang berkaitan dengan pelaksanaan suatu tugas. Gardner menjelaskan bahwa penggunaan kata tersebut dalam matematika berkembang sejak Leibniz pada abad ke-17 [R3, Bab pendahuluan 1, hlm. 10].

Kata *variable* berasal dari Latin *variabilis*, berkaitan dengan sesuatu yang dapat berubah. Kata *constant* berasal dari *constare*, dengan gagasan tetap atau berdiri teguh.

Di dalam rumus di atas, $q$ adalah variabel independen (masukan yang dipilih); $C(q)$ adalah variabel dependen (nilai yang ditentukan oleh masukan). Angka 18.000 adalah konstanta model.

Kita tidak menyimpulkan bahwa harga di dunia nyata pasti tetap; itu merupakan **asumsi model**, bukan teorema matematika.

Hubungan fungsional juga tidak otomatis menyatakan sebab-akibat. Bila sebuah tabel memasangkan suhu dengan waktu, hubungan itu hanya memberi nilai suhu pada tiap waktu yang dicatat; bentuk hubungan tersebut tidak membuktikan bahwa jam menyebabkan pemanasan.

Sumber bahasa: [function](https://www.etymonline.com/word/function), [variable](https://www.etymonline.com/word/variable), [constant](https://www.oxfordlearnersdictionaries.com/definition/english/constant_2).

## 2. Himpunan dan pasangan yang memiliki urutan

Sebuah himpunan adalah kumpulan objek yang dianggap sebagai satu kesatuan. Objek di dalamnya disebut anggota. Simbol $x\in A$ berarti $x$ anggota himpunan $A$.

Dalam satu himpunan, urutan penulisan bukan informasi tambahan. Jadi

```math
\{2,5\}=\{5,2\}.
```

Namun pasangan terurut memiliki dua posisi. Pasangan $(2,5)$ tidak sama dengan $(5,2)$: komponen pertama dan kedua bertukar.

Kondisi kesamaan pasangan terurut adalah

```math
(a,b)=(c,d)\quad\Longleftrightarrow\quad a=c\ \text{dan}\ b=d.
```

Tanda $\Longleftrightarrow$ dapat dibaca “jika dan hanya jika”. Kedua arah pernyataan harus berlaku.

Istilah *ordered pair* secara harfiah memasangkan dua kata: pasangan yang urutannya merupakan bagian dari identitas. Kita tidak perlu menghafal asal historis notasi kurung. Informasi yang relevan adalah mengapa urutan tidak dapat diabaikan.

### 2.1 Perkalian Kartesius

Ambil dua himpunan berhingga:

```math
A=\{1,3,6\},\qquad B=\{p,q\}.
```

Perkalian Kartesius $A\times B$ adalah himpunan semua pasangan terurut yang komponen pertamanya dari $A$ dan komponen keduanya dari $B$.

```math
A\times B=\{(1,p),(1,q),(3,p),(3,q),(6,p),(6,q)\}.
```

Disebut *Cartesian product* karena gagasan koordinat Kartesius memungkinkan kita melihat sebuah titik sebagai kombinasi dua posisi. Nama Kartesius merujuk pada René Descartes. Sementara itu, kata “perkalian” di sini mengacu pada pembentukan semua kombinasi, bukan operasi mengalikan dua anggota.

Untuk himpunan $A$ dengan $m$ anggota dan $B$ dengan $n$ anggota, setiap anggota pertama dapat dipadukan dengan $n$ anggota kedua. Maka jumlah pasangan adalah $mn$. Ini adalah akibat dari aturan pencacahan, bukan definisi pasangan.

### 2.2 Mengapa pasangan terurut dapat dibangun dari himpunan?

Bagian ini adalah jembatan logis menuju penalaran ketat ala Spivak. Kita dapat menerima sifat kesamaan pasangan sebagai aksioma. Alternatifnya, kita dapat membangun pasangan dengan objek yang sudah dikenal, yaitu himpunan.

Salah satu konstruksi adalah

```math
(a,b):=\{\{a\},\{a,b\}\}.
```

Simbol $:=$ menandai definisi baru, bukan hasil yang harus kita buktikan.

Pertanyaannya: apakah konstruksi yang terlihat tidak biasa ini benar-benar menyimpan informasi tentang urutan?

**Langkah 1.** Anggap pasangan yang dibangun dari $a,b$ sama dengan pasangan dari $c,d$.

```math
\{\{a\},\{a,b\}\}=\{\{c\},\{c,d\}\}.
```

Irisan seluruh anggota himpunan di kiri adalah $\{a\}$. Irisan seluruh anggota di kanan adalah $\{c\}$. Karena kedua himpunan sama, irisan keduanya juga sama. Jadi $a=c$.

**Langkah 2.** Dengan mengetahui $a=c$, ambil gabungan seluruh anggota kedua himpunan tadi.

```math
\{a,b\}=\{a,d\}.
```

Jika $b=a$, himpunan kiri hanya berisi $a$, sehingga $d=a=b$.

Jika $b\ne a$, anggota $b$ berada di kanan tetapi bukan $a$. Maka $b=d$.

Dengan demikian konstruksi tersebut memenuhi sifat kesamaan pasangan, termasuk ketika dua komponennya sama. Arah sebaliknya langsung mengikuti substitusi $a=c$ dan $b=d$.

**Epistemologi:** definisi ini dipilih karena sifat yang dikehendaki terbukti. Kita tidak menyatakan bahwa pasangan di dunia fisik “sesungguhnya” berbentuk dua himpunan. Kita menyediakan representasi matematis yang konsisten.

Kredit: [R4, Appendix Ordered Pairs, hlm. 54–55]. Bukti di atas menggunakan irisan dan gabungan untuk menyatakan langkah kehilangan dan pemulihan informasi secara eksplisit.

## 3. Relasi: pasangan yang memenuhi suatu kondisi

Relasi (relation, dari Latin *relatio*, gagasan hubungan atau keterkaitan) adalah cara matematis menyatakan hubungan antara anggota dua himpunan.

Secara formal, relasi dari $A$ ke $B$ ialah suatu himpunan bagian $R$ dari $A\times B$:

```math
R\subseteq A\times B.
```

Simbol $\subseteq$ berarti setiap anggota di kiri juga anggota di kanan. Sebuah relasi boleh kosong, boleh memuat satu pasangan, dan boleh memuat semua pasangan yang mungkin.

Misalnya, pakailah himpunan $A$ dan $B$ pada bagian 2.1. Tetapkan

```math
R=\{(1,p),(3,p),(3,q)\}.
```

Anggota $6$ tidak berpasangan dengan apa pun. Anggota $3$ berpasangan dengan $p$ dan $q$. Relasi ini tetap sah.

Berbeda dengan relasi, fungsi tidak boleh membiarkan salah satu masukan yang telah dijanjikan tanpa keluaran. Ia juga tidak boleh memberikan dua keluaran berbeda untuk satu masukan.

Sumber bahasa: [relation](https://www.etymonline.com/word/relation).

## 4. Definisi fungsi: keberadaan dan keunikan

Misalkan $A$ dan $B$ dua himpunan. Fungsi $f:A\to B$ memberi setiap $a\in A$ tepat satu nilai $b\in B$.

Tanda $\to$ memperlihatkan arah dari himpunan masukan menuju himpunan sasaran. Fungsi dapat direpresentasikan dengan himpunan pasangan terurut

```math
G_f=\{(a,f(a)):a\in A\}\subseteq A\times B.
```

Notasi $\{x:\text{syarat}\}$ dibaca “himpunan semua $x$ yang memenuhi syarat”.

Kita harus menjaga dua syarat terpisah.

1. **Keberadaan:** untuk setiap $a\in A$, terdapat setidaknya satu $b\in B$ dengan $(a,b)\in G_f$.
2. **Keunikan:** jika $(a,b)\in G_f$ dan $(a,c)\in G_f$, maka $b=c$.

Salah satu syarat saja tidak cukup. Ungkapan “tepat satu” mencakup keduanya.

Jika ditulis dengan notasi logika, $\forall$ berarti “untuk setiap” dan $\exists!$ berarti “ada tepat satu”.

```math
\forall a\in A,\quad \exists!b\in B:\ (a,b)\in G_f.
```

Tidak perlu menghafal lambang baru tersebut hari ini. Yang harus dipahami adalah peran keberadaan dan keunikan dalam definisi.

### 4.1 Contoh dan noncontoh

Dengan $A=\{1,3,6\}$ dan $B=\{p,q\}$, bandingkan tiga daftar pasangan berikut.

```math
G_1=\{(1,p),(3,q),(6,q)\}.
```

$G_1$ adalah grafik fungsi dari $A$ ke $B$. Semua masukan hadir tepat sekali.

```math
G_2=\{(1,p),(3,q)\}.
```

$G_2$ bukan grafik fungsi dengan domain $A$, karena $6$ tidak memiliki hasil. Namun jika domainnya diubah menjadi $\{1,3\}$, pasangan tersebut dapat membentuk fungsi.

```math
G_3=\{(1,p),(3,p),(3,q),(6,q)\}.
```

$G_3$ bukan grafik fungsi karena masukan $3$ mempunyai dua hasil berbeda. Menghapus $6$ dari domain tidak memperbaiki masalah tersebut.

Perhatikan bahwa $G_1$ memberikan nilai yang sama kepada masukan $3$ dan $6$. Itu diizinkan dalam definisi fungsi. Larangan satu masukan memiliki dua keluaran tidak berarti larangan dua masukan berbagi satu keluaran.

![Perbandingan relasi dan fungsi](assets/pc01-01a-relation.svg)

## 5. Domain, kodomain, citra, dan citra bagian

**Domain** adalah seluruh himpunan masukan yang dijanjikan oleh fungsi. Kata ini berkaitan dengan wilayah atau daerah kuasa; akar Latinnya berhubungan dengan *dominus*, tuan atau penguasa ([asal kata domain](https://www.etymonline.com/word/domain)). **Kodomain** adalah himpunan sasaran yang sudah dinyatakan dalam tipe fungsi; awalan *co-* di sini menandai objek pasangannya dalam pemetaan. **Citra**, atau *image/range*, adalah himpunan keluaran yang benar-benar tercapai.

Untuk $f:A\to B$,

```math
\operatorname{dom} f=A,\qquad \operatorname{codom} f=B,
```

sedangkan

```math
f(A)=\{f(a):a\in A\}.
```

Citra selalu merupakan himpunan bagian dari kodomain. Keduanya tidak harus sama.

Misalnya, ambil

```math
f:\mathbb R\to\mathbb R,\qquad f(x)=x^2+1.
```

Karena $x^2\ge 0$, kita tahu bahwa $f(x)\ge1$. Ini menunjukkan bahwa citra terkandung dalam $[1,\infty)$.

Untuk menunjukkan bahwa **setiap** $y\ge1$ benar-benar dicapai, pilih

```math
x=\sqrt{y-1}.
```

Maka $f(x)=(y-1)+1=y$. Jadi

```math
f(\mathbb R)=[1,\infty).
```

Pembuktian citra selalu memerlukan dua hal: tidak ada hasil di luar himpunan kandidat, dan semua anggota kandidat dapat dicapai.

Sekarang buat fungsi lain dengan rumus sama:

```math
g:\mathbb R\to[1,\infty),\qquad g(x)=x^2+1.
```

Domain, pasangan terurut, dan citra keduanya sama. Kodomainnya berbeda.

Konvensi Spivak pada bab 3 mengidentifikasi fungsi real melalui kumpulan pasangan terurut. Konvensi itu tidak menyimpan kodomain sebagai data terpisah. Kita menggunakan konvensi pemetaan bertipe seperti Lang pada Bab 14: domain, kodomain, dan asosiasi nilai merupakan bagian dari spesifikasi.

Dengan demikian $f$ dan $g$ di atas memiliki grafik identik, tetapi berbeda sebagai pemetaan bertipe. Penyebutan konvensi ini menghindari perselisihan semu ketika membaca beberapa buku.

Kredit: R4 hlm. 46–47; R1 §§13.1 dan 14.1, hlm. 313–318, 345–348. Makna wilayah untuk domain dapat dibandingkan dengan [catatan penggunaan istilah matematika University of St Andrews](https://mathshistory.st-andrews.ac.uk/Miller/mathword/d/).

### 5.1 Citra himpunan bagian

Jika $S\subseteq A$, kita tidak harus memakai semua masukan. Kita dapat mengambil hanya nilai dari bagian $S$:

```math
f(S)=\{f(x):x\in S\}.
```

Contoh: untuk fungsi kuadrat yang barusan diperkenalkan, pilih $S=[-3,-1]$.

Untuk $x$ dalam selang tersebut, $1\le x^2\le9$. Semua bilangan di antara 1 dan 9 dapat dicapai dengan memilih $x=-\sqrt{u}$.

Maka

```math
f([-3,-1])=[2,10].
```

Apakah $f([-3,-1])$ sama dengan $f([1,3])$? Ya. Citra dapat sama walaupun himpunan asalnya berbeda.

Bila kita ingin mengetahui semua masukan yang menuju suatu himpunan $T\subseteq B$, kita memakai **prapeta** (*preimage*, “sebelum citra”):

```math
f^{-1}(T)=\{x\in A:f(x)\in T\}.
```

Prapeta himpunan tetap bermakna meskipun fungsi invers belum ada. Notasi tersebut tidak menyatakan kebalikan bilangan $1/f(x)$.

Untuk contoh tadi, $f^{-1}(\{5\})=\{-2,2\}$, sebab dua bilangan tersebut masing-masing memiliki kuadrat 4.

### 5.2 Restriksi domain

Restriksi (*restriction*, dari Latin *restrictio*, pembatasan) berarti membuat fungsi hanya dari masukan dalam himpunan bagian. Lihat [asal kata restriction](https://www.etymonline.com/word/restriction).

Jika $S\subseteq A$, restriksi $f\vert_S$ mempunyai domain $S$, kodomain $B$, dan nilai yang sama seperti $f$ pada setiap anggota $S$.

Contoh: $x\mapsto x^2+1$ pada $[0,\infty)$ tidak mempunyai dua masukan berbeda dengan nilai yang sama. Tetapi fungsi yang sama pada $\mathbb R$ dapat mempunyai dua masukan berbeda dengan nilai sama, misalnya $3$ dan $-3$.

Perubahan domain bukan perubahan kosmetik. Sifat fungsi dapat berubah walaupun rumusnya sama. Ini akan menjadi dasar pembentukan fungsi invers di bagian selanjutnya.

## 6. Domain alami: seluruh masukan yang memenuhi syarat

Saat rumus ditulis tanpa domain eksplisit, konvensi kalkulus elementer adalah menggunakan domain real terbesar tempat seluruh operasi dalam rumus itu terdefinisi. Kita menyebutnya **domain alami**.

Domain eksplisit boleh lebih sempit. Jangan otomatis menggantinya dengan domain alami.

### 6.1 Pecahan yang disederhanakan masih menyimpan batas

Ambil rumus

```math
h(x)=\frac{x^2-16}{x-4}.
```

Syarat penyebut tidak nol adalah $x\ne4$. Maka domain alami $h$ adalah $\mathbb R\setminus\{4\}$, yaitu seluruh bilangan real selain 4.

Faktorkan pembilang.

```math
x^2-16=(x-4)(x+4).
```

Untuk $x\ne4$ kita dapat menyederhanakan:

```math
h(x)=x+4.
```

Namun fungsi $k:\mathbb R\to\mathbb R$ dengan $k(x)=x+4$ tidak sama dengan $h:\mathbb R\setminus\{4\}\to\mathbb R$. Nilai $k(4)$ ada; nilai $h(4)$ tidak ada.

Persamaan antara dua ekspresi dibuktikan di domain tempat keduanya bermakna. Penyederhanaan tidak otomatis memperluas domain fungsi. Inilah akar sebuah masalah yang nanti disebut diskontinuitas yang dapat dihilangkan.

### 6.2 Dua syarat sekaligus

Tentukan domain alami untuk

```math
u(x)=\frac{\sqrt{x+2}}{x-1}.
```

**Langkah 1.** Radikan (isi akar kuadrat) harus taknegatif.

```math
x+2\ge0\Longleftrightarrow x\ge-2.
```

**Langkah 2.** Penyebut harus tidak nol.

```math
x-1\ne0\Longleftrightarrow x\ne1.
```

**Langkah 3.** Kedua syarat berlaku serentak. Ambil irisannya.

```math
\operatorname{dom}u=[-2,1)\cup(1,\infty).
```

Simbol $\cup$ menyatakan gabungan dua himpunan. Tanda kurung siku menyertakan titik ujung; tanda kurung biasa tidak menyertakannya. Simbol $\infty$ bukan bilangan real yang dapat dimasukkan, melainkan tanda tidak terbatas.

### 6.3 Akar bertingkat dan kasus hanya beberapa titik

Tentukan domain

```math
v(x)=\sqrt{6-\sqrt{x+3}}.
```

Mulai dari bagian terdalam. Akar kecil memerlukan $x\ge-3$.

Akar luar memerlukan $6-\sqrt{x+3}\ge0$, atau $\sqrt{x+3}\le6$. Kedua ruas terakhir taknegatif, sehingga penguadratan menjaga pertidaksamaan.

```math
x+3\le36\Longleftrightarrow x\le33.
```

Hasil gabungan syarat adalah $[-3,33]$.

Contoh lain:

```math
w(x)=\sqrt{x-2}+\sqrt{2-x}.
```

Akar pertama memerlukan $x\ge2$, sedangkan akar kedua memerlukan $x\le2$. Domainnya hanya $\{2\}$.

Domain fungsi tidak selalu berupa selang panjang. Bahkan sebuah rumus dapat mempunyai domain kosong dalam bilangan real, misalnya $\sqrt{-1-x^2}$.

## 7. Fungsi, formula, dan parameter bukan hal yang sama

Dalam bagian 4 kita menggunakan himpunan pasangan sebagai representasi. Formula aritmetika merupakan salah satu cara menjelaskan pasangan tersebut.

Contoh fungsi tanpa satu formula aljabar seragam:

```math
r(x)=
\begin{cases}
2,&x\in\mathbb Q,\\
-1,&x\in\mathbb R\setminus\mathbb Q.
\end{cases}
```

Himpunan $\mathbb Q$ berisi bilangan rasional. Setiap bilangan real termasuk tepat satu dari dua kelas di atas.

Karena kedua kasus saling lepas dan bersama-sama mencakup domain $\mathbb R$, fungsi ini terdefinisi dengan tepat. Misalnya, $r(1/8)=2$ dan $r(\sqrt3)=-1$.

Kita menyebut bentuk demikian *piecewise*, atau fungsi yang ditentukan per bagian. Kata Inggris tersebut secara harfiah berarti berdasarkan bagian-bagian. Bagian selanjutnya akan mempelajari grafik dan batas antarbagiannya.

Suatu fungsi juga tidak perlu memiliki prosedur praktis yang cepat untuk mengetahui semua nilainya. Misalnya, definisikan $d(n)$ sebagai jumlah kemunculan digit 8 dalam $n$ digit pertama dari ekspansi desimal $\pi$ setelah koma. Untuk setiap bilangan bulat positif $n$, himpunan digit tersebut berhingga dan hasil hitungnya unik.

Mungkin kita belum menghitung $d(n)$ untuk $n$ yang sangat besar. Ketidaktahuan nilai tidak menghilangkan keberadaan fungsi dari definisinya.

### 7.1 Parameter menetapkan anggota keluarga fungsi

*Parameter* adalah besaran yang menandai pilihan suatu objek dalam keluarga; asal katanya dari Yunani *para* (di samping) dan *metron* (ukuran), sebagaimana dijelaskan pada [asal istilah parameter](https://www.dictionary.com/browse/parameter). Perhatikan

```math
f_a(x)=ax+3.
```

Untuk setiap nilai tetap $a$, kita mendapat satu fungsi dari $\mathbb R$ ke $\mathbb R$.

Jika $a=2$, maka $f_2(5)=13$. Jika $a=-1$, maka $f_{-1}(5)=-2$. Kita tidak mengubah variabel $a$ di tengah evaluasi satu fungsi.

Sebaliknya, jika kita menetapkan

```math
F(a,x)=ax+3,
```

kita mendefinisikan satu fungsi dua variabel. Masukannya adalah pasangan $(a,x)$. Hal yang sama dapat ditulis $F:\mathbb R^2\to\mathbb R$.

Huruf yang dipakai tidak menentukan peran sebuah variabel. Pernyataan definisi yang menentukannya. Kredit: R4 hlm. 39–42, 45–47; R3 hlm. 10–17.

### 7.2 Fungsi eksplisit dan relasi implisit

*Eksplisit* berarti hasil diberikan langsung; *implisit* berarti hubungan dinyatakan tidak langsung dan mungkin membutuhkan penyelesaian tambahan.

Persamaan

```math
3x-2y+8=0
```

dapat diselesaikan terhadap $y$.

```math
y=\frac{3x+8}{2}.
```

Setiap $x\in\mathbb R$ memberikan tepat satu $y\in\mathbb R$. Relasi tersebut merupakan grafik sebuah fungsi.

Bandingkan dengan

```math
x^2+y^2=9.
```

Untuk $x=0$, terdapat dua kemungkinan $y$, yaitu $3$ dan $-3$. Lingkaran penuh bukan grafik satu fungsi $y=f(x)$.

Kita dapat memilih cabang atas $y=\sqrt{9-x^2}$ dengan domain $[-3,3]$, atau cabang bawah $y=-\sqrt{9-x^2}$ dengan domain sama. Setiap cabang adalah fungsi sendiri.

Secara geometris, **uji garis vertikal** memeriksa syarat keunikan: tidak boleh ada garis vertikal yang memotong grafik pada dua titik berbeda. Untuk domain yang telah dinyatakan, syarat keberadaan juga perlu diperiksa: setiap masukan domain harus memiliki titik grafik.

## 8. Bagaimana membuktikan dua fungsi sama?

Di bawah konvensi pemetaan bertipe, untuk menyatakan $f=g$ kita harus memeriksa domain, kodomain, dan nilai. Keduanya harus memiliki spesifikasi himpunan yang sama serta memenuhi

```math
f(x)=g(x)\qquad\text{untuk setiap }x\text{ dalam domain}.
```

Dua contoh fungsi berikut mempunyai domain dan kodomain $\mathbb R$.

```math
f(x)=(x+2)^2,\qquad g(x)=x^2+4x+4.
```

Dengan hukum distributif,

```math
(x+2)^2=(x+2)(x+2).
```

Kembangkan kedua faktor:

```math
(x+2)(x+2)=x^2+2x+2x+4.
```

Gabungkan suku sejenis:

```math
x^2+2x+2x+4=x^2+4x+4.
```

Maka $f(x)=g(x)$ untuk setiap $x\in\mathbb R$, sehingga kedua fungsi sama. Instruksi mengevaluasi keduanya berbeda, tetapi informasi yang disimpan oleh fungsi sama.

Sebaliknya, uji pada beberapa nilai bukan bukti kesamaan umum. Misalnya, $x^2$ dan $x$ berimpit pada 0 dan 1, tetapi tidak pada 2.

**Dasar pembuktian:** untuk klaim universal, satu noncontoh cukup untuk menyangkalnya. Banyak contoh pendukung yang berhingga belum cukup untuk membuktikannya pada domain tak berhingga.

## 9. Fungsi indikator: mengubah keanggotaan menjadi angka

Indikator adalah fungsi yang memberitahukan apakah sebuah masukan berada di dalam suatu himpunan. Istilah ini berasal dari Latin *indicare*, menunjukkan atau menyatakan; lihat [asal kata indicator](https://www.etymonline.com/word/indicator). Untuk $S\subseteq\mathbb R$, kita definisikan

```math
\mathbf 1_S(x)=
\begin{cases}
1,&x\in S,\\
0,&x\notin S.
\end{cases}
```

Setiap masukan memiliki tepat satu jawaban. Fungsi tersebut dapat digunakan untuk mengekspresikan tindakan yang berlaku hanya pada kondisi tertentu.

Misalnya, $A=[0,4]$ dan $B=[2,7]$. Ketika $x=3$, kedua indikator bernilai 1. Ketika $x=6$, hanya indikator $B$ bernilai 1.

Ada hubungan penting antara operasi himpunan dan operasi pada nilainya.

```math
\mathbf 1_{A\cap B}(x)=\mathbf 1_A(x)\mathbf 1_B(x).
```

Alasannya: perkalian dua anggota $\{0,1\}$ hanya bernilai 1 jika keduanya 1.

Untuk gabungan,

```math
\mathbf 1_{A\cup B}(x)=\mathbf 1_A(x)+\mathbf 1_B(x)-\mathbf 1_A(x)\mathbf 1_B(x).
```

Pengurangan suku terakhir mencegah perhitungan ganda bila $x$ ada dalam kedua himpunan.

Untuk komplemen di dalam $\mathbb R$,

```math
\mathbf 1_{\mathbb R\setminus A}(x)=1-\mathbf 1_A(x).
```

Identitas tersebut berlaku untuk semua masukan karena hanya ada empat kombinasi dua nilai 0 dan 1. Kita bisa memeriksa semuanya, bukan sekadar beberapa contoh acak pada domain real.

Kredit: R4 Ch3 problem 9, hlm. 50; latihan berikut mengembangkan hubungan tersebut menggunakan himpunan berbeda.

## 10. Latihan bertahap

Kerjakan bagian ini sebelum membuka pembahasan. Boleh melihat kembali definisi, terutama syarat domain.

### A. Membaca objek

1. Untuk $A=\{0,2,5\}$ dan $B=\{a,b\}$, tuliskan $A\times B$.
2. Apakah $\{(0,a),(2,b),(5,b)\}$ adalah grafik fungsi $A\to B$? Sebutkan citranya.
3. Apakah $\{(0,a),(2,b)\}$ grafik fungsi dengan domain $A$? Jika tidak, syarat apakah yang gagal?
4. Apakah $\{(0,a),(2,a),(2,b),(5,b)\}$ grafik fungsi dengan domain $A$? Sebutkan syarat yang gagal.
5. Tentukan apakah $(3,8)=(8,3)$ dan apakah $\{3,8\}=\{8,3\}$. Jelaskan bedanya.
6. Tuliskan representasi himpunan bagi pasangan $(4,4)$ dan $(4,7)$ menurut bagian 2.2.
7. Untuk $f:\{0,1,2,3\}\to\{1,2,3,4\}$ dengan $f(x)=x+1$, tentukan domain, kodomain, dan citra.
8. Untuk $f:\{0,1,2,3\}\to\{0,1,2,3,4\}$ dengan $f(x)=1$, tentukan citra. Apakah setiap anggota kodomain dicapai?

### B. Domain dan citra

9. Tentukan domain alami $f(x)=\sqrt{x-5}$.
10. Tentukan domain alami $f(x)=\sqrt[3]{x-5}$.
11. Tentukan domain alami $f(x)=1/(x^2-9)$.
12. Tentukan domain alami $f(x)=\sqrt{2x-6}/(x-7)$.
13. Tentukan domain alami $f(x)=1/\sqrt{x+4}$.
14. Tentukan domain alami $f(x)=\sqrt{10-\sqrt{x+6}}$.
15. Tentukan domain alami $f(x)=\sqrt{x+1}+\sqrt{-1-x}$.
16. Tentukan domain alami $f(x)=\sqrt{-4-x^2}$.
17. Tentukan citra $f(x)=x^2+6$ pada $\mathbb R$; buktikan kedua inklusi.
18. Tentukan citra $f(x)=8-x^2$ pada $\mathbb R$.
19. Tentukan citra $f(x)=x^2$ pada $[-4,-2]$.
20. Tentukan prapeta $\{7\}$ untuk $f(x)=x^2-2$ pada $\mathbb R$.
21. Tentukan prapeta $(-\infty,5]$ untuk $f(x)=x+3$ pada $\mathbb R$.
22. Untuk $f(x)=(x^2-25)/(x-5)$, apakah $f$ sama dengan fungsi $g(x)=x+5$ jika keduanya memakai domain alami? Jelaskan.

### C. Representasi, bukti, dan kondisi

23. Sebutkan semua keluaran dari fungsi $p(x)=3$ jika $x$ rasional, dan $p(x)=-2$ jika $x$ irasional. Evaluasi $p(4/7)$ dan $p(\sqrt2)$.
24. Andaikan aturan $q(x)=1$ jika $x\ge0$, dan $q(x)=2$ jika $x\le0$. Apakah ini mendefinisikan fungsi real? Perbaiki dengan mengubah satu ketaksamaan.
25. Untuk $g_b(x)=bx-4$, hitung $g_3(-2)$ dan $g_{-2}(5)$.
26. Untuk $G(u,v)=u^2+2v$, hitung $G(3,-2)$. Apa jenis masukan $G$?
27. Ubah $5x+4y-12=0$ menjadi bentuk eksplisit $y=f(x)$, tentukan domain.
28. Apakah $x^2+y^2=16$ menentukan satu nilai $y$ untuk setiap $x\in[-4,4]$? Beri noncontoh, lalu tuliskan satu cabang fungsi.
29. Untuk $A=[-2,3]$, $B=[1,6]$, hitung $(\mathbf 1_A,\mathbf 1_B)$ pada $x=-1,1,5,8$.
30. Gunakan hasil nomor 29 untuk menghitung nilai indikator $A\cap B$ dan $A\cup B$ pada empat titik. Jelaskan mengapa semua kombinasi nilai indikator telah diperiksa.
31. Buktikan bahwa fungsi $f(x)=(x-7)(x+7)$ sama dengan $g(x)=x^2-49$ pada domain dan kodomain $\mathbb R$.
32. Tunjukkan dua fungsi berbeda dengan domain $\mathbb R$ yang bernilai sama pada $x=-1,0,1$. Jangan memakai hanya perbedaan kodomain.
33. Tentukan apakah klaim “setiap fungsi dengan domain tak berhingga juga mempunyai citra tak berhingga” benar. Buktikan atau beri noncontoh.
34. Buktikan bahwa jika $S\subseteq T\subseteq A$, maka $f(S)\subseteq f(T)$.

## 11. Evaluasi penguasaan

Lakukan tanpa melihat latihan sebelumnya. Tujuan evaluasi ini adalah memeriksa konsep, bukan kecepatan.

1. Jelaskan perbedaan syarat keberadaan dan keunikan. Beri relasi kecil yang gagal hanya pada masing-masing syarat.
2. Jika $f:\mathbb R\to\mathbb R$ dengan $f(x)=x^2-7$, tentukan citranya dengan bukti bahwa semua anggota kandidat tercapai.
3. Tentukan domain alami $\sqrt{20-\sqrt{x+5}}/(x-4)$.
4. Tentukan domain alami $\sqrt{x-8}+\sqrt{5-x}$.
5. Bandingkan fungsi $a(x)=(x^2-36)/(x-6)$ dan $b(x)=x+6$ dengan domain alami masing-masing. Apakah sama?
6. Jika $t(x)=2x-3$, tentukan $t^{-1}([1,7])$ sebagai prapeta himpunan.
7. Buktikan bahwa $\mathbf 1_{A\setminus B}(x)=\mathbf 1_A(x)(1-\mathbf 1_B(x))$ untuk setiap $x\in\mathbb R$.
8. Untuk $f:\mathbb R\to[0,\infty)$ dengan $f(x)=x^2$, dan $g:\mathbb R\to\mathbb R$ dengan $g(x)=x^2$, jelaskan kesamaan dan perbedaannya menurut dua konvensi fungsi yang diperkenalkan.
9. Tunjukkan cara memperoleh kesamaan komponen kedua dari kesamaan pasangan dalam konstruksi himpunan pada bagian 2.2, termasuk kasus dua komponen sama.
10. Suatu model biaya adalah $P(n)=25\,000+12\,500n$ rupiah untuk banyak barang $n$ yang merupakan bilangan bulat dari 0 sampai 30. Tentukan domain dan citra model, serta evaluasi $P(8)$. Jelaskan mengapa nilai di $n=2.5$ bukan nilai fungsi model ini.

## 12. Pembahasan latihan

### A. Membaca objek

1. $A\times B=\{(0,a),(0,b),(2,a),(2,b),(5,a),(5,b)\}$. Padukan setiap anggota $A$ dengan masing-masing anggota $B$.
2. Ya, ketiga masukan hadir, masing-masing dengan satu keluaran. Citranya $\{a,b\}$.
3. Tidak: masukan $5$ tidak mempunyai nilai. Keberadaan gagal, tetapi tidak ada masukan yang mempunyai dua hasil berbeda.
4. Tidak: masukan $2$ memiliki dua nilai berbeda. Keunikan gagal walaupun setiap anggota domain mempunyai keluaran.
5. Pasangan terurut berbeda karena komponen pertama berbeda. Himpunan biasa sama karena keduanya memiliki anggota 3 dan 8 tanpa memperhitungkan urutan.
6. $(4,4)=\{\{4\}\}$ karena dua anggota himpunan luar berimpit. $(4,7)=\{\{4\},\{4,7\}\}$.
7. Domain $\{0,1,2,3\}$; kodomain $\{1,2,3,4\}$; citra $\{1,2,3,4\}$. Seluruh anggota sasaran tercapai.
8. Citra $\{1\}$; hanya anggota 1 dari kodomain yang tercapai. Nilai lain tetap bagian dari himpunan sasaran, tetapi tidak merupakan keluaran.

### B. Domain dan citra

9. Syarat $x-5\ge0$, sehingga domain $[5,\infty)$.
10. Akar kubik real tersedia untuk setiap bilangan real, termasuk negatif. Domain $\mathbb R$.
11. Penyebut nol di $x=\pm3$. Domain $\mathbb R\setminus\{-3,3\}$.
12. Syarat $2x-6\ge0$ memberi $x\ge3$. Penyebut melarang 7. Domain $[3,7)\cup(7,\infty)$.
13. Penyebut akar perlu terdefinisi dan tidak nol. Maka $x+4>0$; domain $(-4,\infty)$.
14. Dari akar dalam, $x\ge-6$. Dari akar luar, $\sqrt{x+6}\le10$, sehingga $x+6\le100$. Domain $[-6,94]$.
15. Akar pertama memerlukan $x\ge-1$, akar kedua $x\le-1$. Domain $\{-1\}$.
16. Karena $x^2\ge0$, maka $-4-x^2\le-4<0$ untuk setiap real. Domain $\varnothing$ (himpunan kosong).
17. Karena $x^2\ge0$, maka hasil selalu sedikitnya 6. Sebaliknya untuk sembarang $y\ge6$ pilih $x=\sqrt{y-6}$, sehingga $f(x)=y$. Citra $[6,\infty)$.
18. Karena $x^2\ge0$, hasil paling besar 8. Setiap $y\le8$ tercapai lewat $x=\sqrt{8-y}$. Citra $(-\infty,8]$.
19. Untuk $-4\le x\le-2$, nilai kuadrat di $[4,16]$. Setiap $y$ di interval itu tercapai dengan $x=-\sqrt y$. Citra $[4,16]$.
20. Persamaan $x^2-2=7$ memberi $x^2=9$, yaitu $x=-3$ atau $x=3$. Prapeta $\{-3,3\}$.
21. Syarat $x+3\le5$ memberi $x\le2$. Prapeta $(-\infty,2]$.
22. Tidak. Setelah memfaktorkan, $f(x)=x+5$ hanya untuk $x\ne5$. Fungsi $g$ mempunyai nilai $g(5)=10$, sedangkan $f(5)$ tidak terdefinisi.

### C. Representasi, bukti, dan kondisi

23. Citra $\{-2,3\}$; $4/7$ rasional, sehingga $p(4/7)=3$. Karena $\sqrt2$ irasional, $p(\sqrt2)=-2$.
24. Di $x=0$ kedua kondisi berlaku tetapi hasilnya berbeda. Ganti kondisi pertama dengan $x>0$, atau kondisi kedua dengan $x<0$, sehingga kedua bagian menjadi saling lepas.
25. $g_3(-2)=3(-2)-4=-10$; $g_{-2}(5)=(-2)5-4=-14$.
26. $G(3,-2)=9-4=5$. Masukan merupakan pasangan terurut dua bilangan real.
27. Pindahkan $5x$ ke kanan: $4y=12-5x$. Maka $y=3-5x/4$. Setiap bilangan real $x$ memberikan tepat satu nilai real.
28. Tidak. Pada $x=0$ terdapat $y=4$ dan $y=-4$. Salah satu cabang adalah $f(x)=\sqrt{16-x^2}$ pada $[-4,4]$.
29. Pasangan nilai indikator berturut-turut $(1,0),(1,1),(0,1),(0,0)$.
30. Untuk irisan hasilnya $0,1,0,0$; untuk gabungan $1,1,1,0$. Setiap indikator hanya mungkin 0 atau 1, sehingga empat kombinasi tersebut mencakup semua kemungkinan.
31. Hukum distributif memberikan $(x-7)(x+7)=x^2+7x-7x-49=x^2-49$ untuk setiap real. Domain dan kodomain sama, maka fungsi sama.
32. Ambil $f(x)=0$ dan $g(x)=x(x-1)(x+1)$. Ketiga titik membuat hasil kali nol. Di $x=2$, $g(2)=6$ bukan nol, sehingga fungsi berbeda.
33. Salah. Fungsi konstan $f:\mathbb R\to\mathbb R$ dengan $f(x)=9$ mempunyai domain tak berhingga, tetapi citra $\{9\}$ hanya satu anggota.
34. Ambil sembarang $y\in f(S)$. Menurut definisi citra, ada $s\in S$ dengan $y=f(s)$. Karena $S\subseteq T$, maka $s\in T$. Jadi $y\in f(T)$. Ini berlaku untuk setiap $y$ di citra $S$.

## 13. Pembahasan evaluasi

1. Keberadaan meminta setiap masukan yang dijanjikan mempunyai hasil; keunikan melarang dua hasil berbeda untuk satu masukan. Misalnya $A=\{1,2\}$, $B=\{3,4\}$. Relasi $\{(1,3)\}$ gagal hanya keberadaan. Relasi $\{(1,3),(1,4),(2,4)\}$ gagal hanya keunikan.
2. Dari $x^2\ge0$ diperoleh $f(x)\ge-7$. Untuk setiap $y\ge-7$, ambil $x=\sqrt{y+7}$, sehingga $f(x)=y$. Citra $[-7,\infty)$.
3. Akar dalam memerlukan $x\ge-5$. Akar luar memerlukan $\sqrt{x+5}\le20$, maka $x\le395$. Penyebut melarang 4. Domain $[-5,4)\cup(4,395]$.
4. Akar pertama memerlukan $x\ge8$ dan kedua $x\le5$. Tidak ada bilangan yang memenuhi keduanya. Domain $\varnothing$.
5. Tidak sama. Fungsi $a$ memiliki domain $\mathbb R\setminus\{6\}$, sementara $b$ mempunyai domain $\mathbb R$. Kesamaan rumus setelah pembatalan faktor hanya berlaku pada domain $a$.
6. Syarat $1\le2x-3\le7$ memberi $4\le2x\le10$ dan akhirnya $2\le x\le5$. Prapeta adalah $[2,5]$.
7. Jika $x\notin A$, faktor pertama nol, dan $x$ bukan anggota $A\setminus B$. Jika $x\in A$ tetapi juga $x\in B$, faktor kedua nol. Hanya ketika $x\in A$ dan $x\notin B$ kedua faktor menjadi 1. Ini persis kondisi keanggotaan $A\setminus B$.
8. Keduanya memiliki domain sama, citra $[0,\infty)$, dan pasangan terurut sama. Menurut konvensi kumpulan pasangan, keduanya merepresentasikan fungsi yang sama. Menurut konvensi bertipe yang menyertakan sasaran, keduanya berbeda karena kodomain tidak sama.
9. Dari irisan seluruh anggota kedua representasi diperoleh $\{a\}=\{c\}$, sehingga $a=c$. Gabungannya memberikan $\{a,b\}=\{a,d\}$. Jika $b=a$, maka $d=a$. Jika $b\ne a$, anggota $b$ harus merupakan $d$ pada himpunan kanan. Dalam kedua kasus $b=d$.
10. Domain $\{0,1,\ldots,30\}$; citra $\{25\,000+12\,500n:n\in\{0,\ldots,30\}\}$, yaitu 31 nilai diskret dari Rp25.000 hingga Rp400.000 dengan kenaikan Rp12.500. $P(8)=25\,000+100\,000=125\,000$. Masukan $2.5$ bukan anggota domain; meski rumus aritmetik dapat dievaluasi, hasilnya bukan nilai fungsi model.

## 14. Titik berhenti dan kredit akademik

Jika Anda masih sering menukar domain dengan citra atau menghapus batas domain saat menyederhanakan rumus, ulangi latihan 9–22. Jangan lanjut hanya karena kunci jawaban terlihat mudah.

Pada bagian berikut kita mempertahankan definisi ini untuk mempelajari operasi titik demi titik pada fungsi serta komposisi. Kita akan membuktikan dengan teliti bagaimana domain ikut berubah.

- **R1**, Serge Lang, *Basic Mathematics* (1971), §§13.1, 14.1, hlm. 313–318, 345–348: fungsi sebagai asosiasi, contoh domain dan pemetaan, citra, penamaan nilai. Sudah diajarkan dalam Basic Math; di sini dijadikan prasyarat pembuktian yang lebih formal.
- **R3**, Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi 1998, Bab pendahuluan 1, hlm. 10–17 (PDF 17–24): riwayat istilah fungsi, variabel dan konstanta, contoh satu atau beberapa variabel, fungsi eksplisit/implisit, pasangan dan uji garis vertikal, fungsi tanpa rumus tunggal. Perhatikan bahwa grafik fungsi $n$ variabel real bernilai real berada di $\mathbb R^{n+1}$; pembahasan dimensional pada sumber perlu dibaca dengan pembedaan masukan dan keluaran.
- **R4**, Michael Spivak, *Calculus*, edisi keempat (2008), Bab 3 hlm. 39–53 (PDF 58–72) dan Appendix Ordered Pairs hlm. 54–55 (PDF 73–74): sumber dibaca utuh untuk memetakan lingkup. Bagian A memakai konsep hlm. 39–43, 45–48, latihan jenis 1–3 dan 9, serta appendix. Operasi, komposisi, interpolasi, struktur fungsi, invers dan latihan lanjutan yang tersisa dialokasikan pada unit tersendiri; tidak dianggap selesai sekarang.
- **R7**, Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), Bab VI §1, hlm. 273–289 (PDF 298–314): fungsi, variabel, interval, grafik, hubungan fungsional yang tidak harus kausal, dan pemetaan. Bagian A hanya memakai dasar variabel dan hubungan serta definisi; invers, kontinuitas, transformasi proyektif, beberapa variabel dan keluarga latihan lanjut dijadwalkan terpisah.
- Contoh, diagram, soal dan pembahasan di atas dibuat untuk buku ini. Sumber memberi acuan konsep dan lingkup, bukan teks yang disalin.

[Lihat peta Precalculus](README.md).
