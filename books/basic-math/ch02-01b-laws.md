# Bab 2.1 B — Hukum operasi real, invers dan sistem dua elemen

Sebelumnya kita membaca garis bilangan dan tanda. Sekarang kita menjawab pertanyaan yang lebih dalam: mengapa aturan aljabar yang dipelajari pada bilangan bulat dan rasional masih berlaku untuk real, termasuk bilangan irasional? Apakah semua aturan itu berlaku karena kita sedang berbicara tentang garis bilangan, atau karena operasi pada sistem tersebut memiliki sifat tertentu?

Di Bab 1.2 kita telah menurunkan beberapa hukum aljabar menggunakan aturan operasi. Bab ini tidak memulai kembali dari nol. Kita akan memeriksa **syarat sistem**, membedakan aturan yang diterima dari hasil yang diturunkan, dan menguji kesamaan struktur pada sistem yang hanya memiliki dua objek. Ini melatih kemampuan membaca aksioma sebelum kelak berurusan dengan ruang vektor atau transformasi.

**Prasyarat:** [Bab 0.2](ch00-02-arithmetic.md), [0.3](ch00-03-rational.md), [1.2](ch01-02-operation-laws.md), [1.4](ch01-04-logic.md) dan [2.1 A](ch02-01-real.md).

**Sasaran penguasaan:** kamu mampu menyebut dan menggunakan sifat operasi real, memeriksa apakah koleksi tertutup terhadap suatu operasi, membuktikan keunikan identitas dan invers, menjelaskan mengapa pembagian nol tidak diizinkan, menurunkan aturan tanda dan invers, membuktikan kesetaraan pecahan secara dua arah, mengatur dan mengembangkan faktor tanpa menukar struktur secara sembarangan, serta memeriksa seluruh aksioma pada sistem paritas dengan dua objek.

Sesudah bagian ini, Bab 2.1 C mengkonsolidasikan algoritme operasi bertanda, pecahan/desimal dan soal penerapan.

## 1. Hukum operasi adalah pernyataan tentang suatu sistem

*Kredit akademik:* [R1](../../REFERENCES.md#r1), Bab 3 §1 hlm. 61–63; [R2](../../REFERENCES.md#r2), §2.4.1–2.4.3 hlm. 63–64. Sudut pandang transfer bukti dibangun menggunakan [Bab 1.2](ch01-02-operation-laws.md).

Ambil bilangan $\sqrt2$ yang bukan rasional. Kemudian ambil suatu bilangan rasional $3/5$. Saat menambahkan keduanya, hasilnya bilangan real meskipun kita tidak dapat menuliskan hasil tepat dengan desimal berhenti.

Bahkan kita tahu hasil itu irasional: jika $\sqrt2+3/5$ rasional, mengurangi $3/5$ akan memberi bilangan rasional $\sqrt2$, bertentangan dengan hasil Bab 0.3. Kesimpulan kita berasal dari sifat himpunan rasional dan operasi real, bukan menghitung angka sampai jutaan digit.

**Sifat** (*property*) berasal dari Latin *proprietas*, ciri khas sesuatu. Dalam matematika, sifat adalah kondisi atau pernyataan yang dapat kita uji pada objek atau koleksi. Misalnya "tertutup terhadap penjumlahan" adalah sifat koleksi bersama sebuah operasi, bukan sifat dari simbol plus semata. Himpunan dengan aturan operasinya membentuk sistem; bila kita mengganti kumpulan, aturan, atau makna simbol, kita harus kembali memeriksa sifat.

Beberapa istilah di bawah sudah diperkenalkan pada Bab 1.2, tetapi penting membandingkannya secara sistematis.

| Istilah | Asal kata | Pertanyaan yang dijawab |
|---|---|---|
| Ketertutupan (closure) | Latin *claudere*, menutup | Apakah setiap pasangan masukan menghasilkan tepat satu anggota sistem? |
| Komutatif | Latin *commutare*, menukar | Bolehkah posisi dua masukan ditukar? |
| Asosiatif | Latin *associare*, menggabungkan | Bolehkah pengelompokan berubah tanpa menukar urutan? |
| Distributif | Latin *distribuere*, membagikan | Apakah perkalian merambat pada setiap suku penjumlahan? |
| Identitas | Keluarga Latin *idem*, sama | Adakah elemen netral yang tidak mengubah masukan pada operasi itu? |
| Invers | Latin *invertere*, membalik | Adakah pasangan yang mengembalikan hasil ke identitas? |
| Resiprokal (reciprocal) | Latin *reciprocus*, kembali melalui arah yang sama | Invers perkalian dari bilangan bukan nol. |
| Pencoretan (cancellation) | Keluarga *cancel*, Latin *cancellare*, membuat pola garis silang | Kapan faktor atau suku bersama boleh dihilangkan tanpa mengubah kondisi kesamaan? |

*Kredit etimologi:* [H15](../../REFERENCES.md#h15), [H3](../../REFERENCES.md#h3), Bab 1.2. Penjelasan asal kata adalah bantuan mengingat. Ia tidak membuktikan aturan matematis.

### Sifat yang kita terima untuk bilangan real

Untuk setiap $a,b,c$ real, kita memakai aturan berikut sebagai dasar aljabar pada tahap ini. Dalam konstruksi lengkap real, sifat-sifat tersebut merupakan hasil konstruksi atau aksioma dari struktur yang sesuai; buku ini belum membangun real dari awal.

| Nama | Penjumlahan | Perkalian |
|---|---|---|
| Ketertutupan | $a+b\in\mathbb R$ tunggal | $ab\in\mathbb R$ tunggal |
| Komutatif | $a+b=b+a$ | $ab=ba$ |
| Asosiatif | $(a+b)+c=a+(b+c)$ | $(ab)c=a(bc)$ |
| Identitas | $a+0=0+a=a$ | $a\cdot1=1\cdot a=a$ |
| Invers | untuk setiap $a$, ada $-a$ dengan $a+(-a)=0$ | untuk $a\ne0$, ada $a^{-1}$ dengan $aa^{-1}=1$ |

Dua aturan tambahan: $0\ne1$ dan distributivitas,

```math
a(b+c)=ab+ac,\qquad (a+b)c=ac+bc.
```

Dengan komutativitas, kedua bentuk distributivitas sebenarnya saling mengikuti. Kita akan membuktikan bahwa $a0=0$, inversnya unik, dan aturan lain merupakan konsekuensi, bukan menambahkannya semua sebagai aksioma independen.

Nama yang akan sering kita temui adalah **field** (lapangan), dari Inggris Kuno *feld*, ruang terbuka atau bidang. Dalam arti aljabar, sebuah field adalah himpunan dengan dua operasi yang memenuhi semua sifat pada tabel serta $0\ne1$ dan distributivitas.

Istilah ini tidak berarti bidang geometri atau medan gaya fisik. $\mathbb R$ dan $\mathbb Q$ adalah contoh field; $\mathbb Z$ bukan karena 2 tidak memiliki invers perkalian dalam bulat. Sebagai contoh, tidak ada bilangan bulat $x$ yang memenuhi $2x=1$. Kita menggunakan kata field untuk merangkum aksioma, belum mempelajari teori field tingkat lanjut.

Sistem real memiliki lebih dari aksioma lapangan. Pada Bab 2.1 A kita menerima sifat kepositifan. Untuk kalkulus, kelengkapan real juga diperlukan. Dua sistem dapat memenuhi aksioma lapangan yang sama tetapi berbeda dalam himpunan anggota, urutan, atau kelengkapan. Jangan mencampurkan ketertutupan terhadap perkalian dengan kelengkapan terhadap batas.

## 2. Ketertutupan dan contoh yang benar-benar gagal

*Kredit:* R2 §2.4.2 hlm. 63; R1 Bab 3 §1 hlm. 61–62; [Bab 2.1 A](ch02-01-real.md).

Sebuah operasi biner pada himpunan $S$ memasangkan setiap dua anggota dengan tepat satu anggota $S$. Untuk memeriksa ketertutupan, kita perlu melihat dua hal: hasil selalu terdefinisi, dan hasilnya tetap berada dalam $S$.

Misalnya pada bilangan bulat, jumlah dua bulat adalah bulat dan hasil kalinya juga bulat. Pada bilangan rasional, jika $a=m/n$ dan $b=p/q$ dengan $m,n,p,q$ bulat, $nq\ne0$, maka

```math
a+b=\frac{mq+pn}{nq},\qquad
ab=\frac{mp}{nq}.
```

Pembilang dan penyebut merupakan bulat, penyebut tidak nol karena hasil kali dua bulat nonnol tidak nol. Jadi jumlah dan hasil kali berada di $\mathbb Q$. Operasi bukan sekadar memberi ekspresi baru yang belum mempunyai makna; cara mendefinisikan kesamaan pecahan dan operasinya diberikan di Bab 0.3. Aksioma operasi pada real memperluas pola aljabar yang sama ke bilangan irasional.

Perhatikan empat situasi:

- Bilangan asli positif tertutup terhadap tambah dan kali. Tetapi $6-6=0$ bukan anggota jika kita memulai asli dari 1; juga $2-9=-7$ bukan anggota, bahkan jika nol disertakan.
- Bulat tidak tertutup terhadap pembagian pasangan bulat nonnol: $1/2$ bukan bulat.
- Real tak tertutup terhadap pembagian seluruh pasangan karena $4/0$ tidak terdefinisi. Jika penyebut tidak nol, hasil bagi real merupakan real, karena invers ada dan hasil kali tertutup.
- Himpunan bilangan irasional tidak selalu tertutup terhadap tambah dan kali: $\sqrt2+(-\sqrt2)=0$ dan $\sqrt2\cdot\sqrt2=2$ rasional. Negatif $\sqrt2$ juga irasional; jika ia rasional, lawannya rasional, bertentangan dengan irasionalitas $\sqrt2$.

Tutup atau tidak tertutup selalu relatif terhadap operasi yang ditentukan. Jangan menyebut bilangan bulat "bukan sistem yang baik" hanya karena gagal pembagian. Sifat tertentu cukup untuk pekerjaan tertentu. Untuk menghitung perubahan jumlah benda utuh, bulat sering tepat; untuk mengukur pecahan panjang, kita perlu kumpulan lain.

## 3. Menata ulang faktor dan suku dengan alasan yang tepat

*Kredit:* R2 §2.4.3–2.4.10, hlm. 63–66, serta latihan hlm. 69–70. Lihat Bab 1.2 bagian komutatif dan asosiatif. Tujuan bagian ini ialah menerapkan aturan pada **seluruh subekspresi**, bukan mengulangi definisi tanpa latihan.

Anggap $u,v$ adalah dua ekspresi real yang terdefinisi. Hukum komutatif $uv=vu$ berlaku apakah $u$ satu angka atau ekspresi panjang. Contoh:

```math
(2a+3)(b-4)=(b-4)(2a+3).
```

Yang ditukar adalah dua faktor utuh. Kita tidak memperluas tanda kurung dan tidak perlu mengetahui nilai $a,b$. Sama halnya $(x+2)+(y-1)=(y-1)+(x+2)$. Jangan menukar isi salah satu faktor; itu operasi lain. Jika simbol yang digunakan adalah gambar seperti $\triangle,\square$ untuk bilangan real, kita tetap punya $\triangle\cdot\square=\square\cdot\triangle$ karena simbol menamai nilai.

Gambar tidak mengubah sifat operasi. Bila gambar itu benar-benar berarti objek geometri tanpa definisi perkalian, kesamaan ini belum bermakna.

Hukum asosiatif berlaku pada tiga operand yang memakai **operasi yang sama**. Pada $(4a)(3b)\cdot2$, kita dapat mengumpulkan faktor numerik dan faktor huruf melalui beberapa langkah sah. Misalnya

```math
\begin{aligned}
((4a)(3b))2
&=((4a)3)b\cdot2 &&\text{asosiatif}\\
&=((4\cdot3)a)b\cdot2 &&\text{komutatif dan asosiatif}\\
&=((12a)b)2\\
&=(12\cdot2)ab &&\text{kelompokkan faktor bilangan}\\
&=24ab.
\end{aligned}
```

Contoh lain: $3p\cdot5q\cdot 2(a+b) =30pq(a+b)$. Himpunan faktor adalah 3, $p$, 5, $q$, 2, dan kelompok $(a+b)$. Kita menghitung faktor angka 30, mengurutkan huruf secara alfabet, tetapi **tidak** mengalikan $p$ dengan satu suku dalam $(a+b)$ saja. Urutan alfabet adalah konvensi penulisan yang nyaman, bukan aksioma.

Dengan koefisien pecahan, $\frac34 d \cdot \frac25 a \cdot \frac12 c =\frac{3}{20}acd$. Dengan desimal, $(0.4x)(2.5y)=1xy=xy$ karena $0.4\cdot2.5=1$ dan 1 identitas perkalian. Dengan tanda negatif, $(3p)(-2q)(5r)=-30pqr$ menurut aturan tanda perkalian yang diturunkan pada bagian 5.

Jika faktor kelompok tidak perlu diperluas, tetap pertahankan. Misalnya $2(a-1)\cdot5(b+3)\cdot7c=70c(a-1)(b+3)$. Tidak ada operasi distribusi sehingga tidak terjadi pertumbuhan jumlah suku yang tidak diperlukan.

Perbedaan penting: $(8-3)-2=3$, tetapi $8-(3-2)=7$. Pengurangan tidak asosiatif. $(24/6)/2=2$, namun $24/(6/2)=8$, jadi pembagian juga tidak asosiatif. Di sisi lain, kita boleh menulis $8-3-2=8+(-3)+(-2)=8+((-3)+(-2))$ karena setelah berubah menjadi penjumlahan, operasi yang dikumpulkan benar-benar penjumlahan. Ini berbeda dari $8-(3-2)$.

### Distributivitas sebagai jembatan dua operasi

Sebagai pemeriksaan numerik, $3(4+6)=3(10)=30$ dan $3\cdot4+3\cdot6=12+18=30$. Kedua prosedur memberi hasil sama, tetapi kesamaan satu contoh ini tidak membuktikan hukum universal. Pada $4(a+b)$, apabila 4 adalah hitungan pengulangan, kita dapat menggambarkan empat kelompok yang masing-masing berisi $a+b$.

Setelah menata ulang penjumlahan, ada empat $a$ dan empat $b$, sehingga memberi $4a+4b$. Intuisi ini berlaku untuk jumlah pengulangan nonnegatif bulat, tetapi bukan pembuktian lengkap untuk pengali negatif atau irasional.

Untuk real umum kita memakai sifat dasar distributif; setelah itu hasil turunannya berlaku untuk semua real.

Ekspansi (*expansion*, keluarga Latin *expandere*, membentangkan) mengubah bentuk terkelompok menjadi bentuk penjumlahan atau selisih; faktorisasi adalah arah sebaliknya. Misalnya $6(2x-3)$ menjadi $12x-18$. Faktor 6 dibagikan pada **kedua** suku. Dari kanan juga sah: $(8+3y)z=8z+3yz$. Jika $a=0$ atau 1, aturan masih berlaku: $1(x+y)=x+y$, $0(x+y)=0$. Untuk lebih banyak suku:

```math
2t(a+b-c)=2ta+2tb-2tc.
```

Penjelasan yang eksplisit: $a+b-c=(a+b)+(-c)$. Distribusikan $2t$ ke dua kelompok, lalu ke $a$ dan $b$, serta gunakan aturan $2t(-c)=-(2tc)$. Hukum minus tersebut bukan tebakan; kita membuktikannya segera. Untuk dua kelompok, ulangi distribusi:

```math
\begin{aligned}
(p+4)(r+s-2)
&=p(r+s-2)+4(r+s-2)\\
&=pr+ps-2p+4r+4s-8.
\end{aligned}
```

Kedua bentuk sama bagi semua real $p,r,s$. Contoh desimal: $0.25(1.2a-0.8b+4)=0.3a-0.2b+1$. Desimal di sini eksak, bukan pendekatan; perkalian real menjaga bentuk itu. Contoh simbol umum $\alpha(\beta+\gamma)=\alpha\beta+\alpha\gamma$ untuk bilangan real; kita bebas memberi nama operand tanpa mengubah nilai. Jangan menyimpulkan distribusi penjumlahan terhadap perkalian: $a+(bc)$ biasanya bukan $(a+b)(a+c)$, ambil $a=b=c=1$: kiri 2, kanan 4.

## 4. Identitas, invers, keunikan dan pembagian

*Kredit:* R1 Bab 3 §1 hlm. 61–63; R2 §2.4.14–2.4.15 hlm. 68. Tinjau [Bab 1.2](ch01-02-operation-laws.md) bagian identitas/invers. Kita kini melihat bukti untuk real secara eksplisit.

Dua jenis identitas berbeda: 0 netral pada tambah dan 1 netral pada kali. $5+0=5$ bukan contoh identitas perkalian; $5\cdot1=5$ bukan contoh identitas penjumlahan. Dalam operasi kali, 0 bersifat menyerap (menyerap berarti hasil selalu nol) dan tidak netral. Kita akan menurunkannya, bukan menyamakannya dengan identitas.

### Keunikan identitas dan invers aditif

Identitas unik bila ia bekerja pada **seluruh** anggota, bukan kebetulan pada satu angka. Misalkan $e$ juga identitas untuk penjumlahan. Karena $e$ identitas, $0+e=0$. Karena 0 identitas, $0+e=e$. Maka $e=0$. Dengan prinsip sama, jika $f$ identitas perkalian, $1f=1$ dari sifat $f$ dan $1f=f$ dari sifat 1, jadi $f=1$.

Diberi $a$, jika $a+b=0$, tambahkan $-a$ pada kedua sisi. Asosiasi dan invers memberi

```math
(-a)+(a+b)=((-a)+a)+b=0+b=b,\qquad (-a)+0=-a.
```

Maka $b=-a$. Oleh karena itu invers aditif yang diasumsikan ada juga unik. Di sini pembuktian menggunakan aksioma invers eksistensial untuk $a$, dan menunjukkan tidak ada kandidat kedua. Tidak membuktikan keberadaan hanya dari keunikan.

Pencoretan penjumlahan berlaku untuk semua real: $a+c=b+c$ jika dan hanya jika $a=b$. Tambahkan $-c$ dua sisi dan gunakan asosiativitas; arah balik dengan menambahkan $c$. Tidak ada syarat $c\ne0$ karena 0 juga mempunyai invers aditif (yakni 0).

### Nol menyerap perkalian

Ambil real $a$. Karena $0+0=0$,

```math
a0=a(0+0)=a0+a0.
```

Tambahkan invers aditif dari $a0$ kedua sisi. Di kiri nol; di kanan $a0$. Jadi $a0=0$ untuk setiap $a$. Komutativitas memberi $0a=0$ juga. Berbeda dengan $0+0=0$ sebagai akibat identitas tambah, ini sebuah teorema kecil dari sifat dasar. Ia sangat penting bagi pembagian.

### Resiprokal dan keunikan invers perkalian

Untuk setiap $a\ne0$ ada invers perkalian $a^{-1}=1/a$ menurut sifat dasar real. Misalkan $ab=1$. Maka

```math
a^{-1}(ab)=(a^{-1}a)b=1b=b,
\qquad a^{-1}\cdot1=a^{-1}.
```

Jadi $b=a^{-1}$. Invers perkalian unik. Jika $a=0$, untuk setiap $b$ hasil kali $0b=0$ tidak mungkin menjadi 1, karena $0\ne1$. Dengan demikian 0 tidak mempunyai invers perkalian, meskipun memiliki invers aditif.

Contoh: invers aditif dari $-5/7$ adalah $5/7$, sedangkan invers perkaliannya $-7/5$ karena $(-5/7)(-7/5)=1$. Perbedaan ini wajib: invers aditif menargetkan 0, invers perkalian menargetkan 1. Jika $a$ nonnol, $a^{-1}$ juga nonnol: bila nol, $aa^{-1}$ menjadi nol, bertentangan dengan 1. Akibatnya $(a^{-1})^{-1}=a$ sebab $a^{-1}a=1$ dan invers unik.

Definisikan pembagian untuk $b\ne0$ sebagai

```math
\frac ab=ab^{-1}.
```

Maka $a/b$ merupakan satu-satunya real $q$ dengan $bq=a$. Keberadaan: ambil $q=ab^{-1}$. Keunikan: dari $bq=a$ kalikan dengan $b^{-1}$ dan dapat $q=b^{-1}a$. Definisi ini memperluas pembagian dari bilangan rasional ke real tanpa memerlukan desimal berhenti.

Pencoretan perkalian bersyarat: jika $c\ne0$, $ac=bc$ ekuivalen dengan $a=b$ karena dapat dikali $c^{-1}$. Jika $c=0$, sisi kiri dan kanan selalu 0 untuk sembarang $a,b$; tidak ada alasan menyimpulkan $a=b$. Sebagai contoh, $2\cdot0=9\cdot0$ tidak berarti 2=9.

Sifat hasil kali nol: jika $ab=0$, maka $a=0$ atau $b=0$. Buktikan dengan membagi kasus. Jika $a=0$, klaim terpenuhi. Jika $a\ne0$, kalikan dengan $a^{-1}$ sehingga $b=a^{-1}0=0$. Sebaliknya jika salah satu nol, perkalian menyerap.

Ini ekuivalensi yang akan dipakai dalam persamaan faktorisasi. Noncontoh berlaku universal: dalam aritmetika sisa modulo 6, kelas 2 dikali kelas 3 menghasilkan kelas 0 meskipun keduanya bukan nol; kelas 2 dan 3 tidak memiliki invers perkalian di sistem itu.

Artinya pembuktian mengandalkan **keberadaan invers**; jangan menerapkan sifat pada semua struktur yang memakai nama perkalian.

## 5. Menurunkan aturan tanda dan urutan tanpa menghafal

*Kredit:* R1 Bab 3 §2 hlm. 64, 68–69 (sifat tanda hasil kali serta invers); Bab 1.2 dan 2.1 A. Bukti di bagian ini memang berlaku pada semua real. Penghitungan manual bertanda dengan latihan panjang menyusul 2.1 C.

Karena $b+(-b)=0$, distribusi bersama sifat nol menyerap memberi

```math
0=a(b+(-b))=ab+a(-b).
```

Dengan keunikan invers aditif, $a(-b)=-(ab)$. Dari komutativitas, $(-a)b=-(ab)$ juga. Kemudian

```math
(-a)(-b)=-[(-a)b]=-[-(ab)]=ab.
```

Ini membuktikan aturan aljabar tanda, tetapi untuk menyimpulkan tanda hasil kita juga memerlukan sifat kepositifan (Bab 2.1 A).

- Jika $a>0,b>0$, maka $ab>0$ berdasarkan sifat dasar positif.
- Jika $a>0,b<0$, maka $-b>0$. Jadi $a(-b)>0$, yaitu $-(ab)>0$. Trikotomi tanda memberi $ab<0$.
- Jika $a<0,b>0$, tukar faktor dengan komutativitas dan gunakan alasan sebelumnya.
- Jika $a<0,b<0$, maka $-a,-b>0$. Hasil kalinya positif dan sama dengan $ab$, jadi $ab>0$.
- Jika salah satu nol, hasil nol.

Maka tabel perkalian tanda bukan aturan yang terlepas dari aksioma; ia mengikuti distribusi, keunikan invers aditif, dan kepositifan.

### Bukti tanda invers perkalian

Ambil $a>0$. Invers $a^{-1}$ tidak nol. Jika ia negatif, maka $a a^{-1}$ negatif dengan teorema tadi. Padahal $aa^{-1}=1$, dan $1>0$ telah dibuktikan di Bab 2.1 A. Kontradiksi, jadi $a^{-1}>0$.

Jika $a<0$ dan $a^{-1}>0$, produk negatif lagi, berlawanan dengan 1 positif. Karena invers bukan nol, kita harus memiliki $a^{-1}<0$. Dengan demikian invers perkalian memiliki tanda sama dengan bilangan semula, sedangkan invers aditif mengambil tanda lawannya. Khusus nol tidak punya invers perkalian.

Untuk $b\ne0$, $a/b=ab^{-1}$; tanda hasil bagi mengikuti tanda hasil kali karena $b^{-1}$ memiliki tanda sama dengan $b$. Jika $a=0$, hasilnya 0, jika $a,b$ sama tanda dan keduanya nonnol hasil positif, jika tanda berbeda hasil negatif. Tidak ada "tanda hasil bagi" untuk $b=0$ karena operasinya tidak terdefinisi.

Karena pembahasan pertidaksamaan akan segera datang, perhatikan konsekuensi awal: jika $a>b$ dan $k>0$, $k(a-b)>0$, sehingga $ka-kb>0$. Jika $k<0$, $k(a-b)<0$ maka $ka<kb$. Bila $k=0$, kedua sisi menjadi nol sama. Ketiga kasus penting; tidak boleh membagi kesamaan atau pertidaksamaan dengan $k$ sebelum memastikan bukan nol. Ekuivalensi dan latihan pertidaksamaan lengkap dibahas di 2.2.

**Jembatan dengan nilai mutlak.** Bab 2.1 A menjanjikan penjelasan mengapa $|a+b|\le |a|+|b|$. Definisi nilai mutlak memberi $-|a|\le a\le |a|$, serta $-|b|\le b\le |b|$. Dari sifat penjumlahan mempertahankan urutan, jumlahkan dua batas bawah dan dua batas atas: $-(|a|+|b|)\le a+b\le |a|+|b|$.

Tulis $M=|a|+|b|\ge0$. Jika $a+b\ge0$, maka $|a+b|=a+b\le M$. Jika $a+b<0$, negasikan batas bawah (negasi membalik urutan) untuk mendapat $-(a+b)\le M$, juga berarti $|a+b|\le M$. Ini pertidaksamaan segitiga untuk real; nama segitiga berkaitan dengan hubungan jarak langsung dan jalur perantara yang akan diperdalam di geometri. Tidak semua pasangan memberi kesamaan.

## 6. Transfer identitas dan operasi pecahan ke bilangan real

*Kredit:* R1 Bab 3 §1 hlm. 62–63 (hasil terdahulu berlaku pada real, silang/pencoretan/invers); Bab 1.2, 0.3 dan 1.3 A. Bentuk perkalian polinomial akan diperdalam pada Bab 3.1.

Mari buktikan kembali satu identitas dengan $a,b$ sembarang real. Gunakan pangkat dua sebagai singkatan produk dengan dirinya.

```math
\begin{aligned}
(a+b)^2
&=(a+b)(a+b)\\
&=a(a+b)+b(a+b) &&\text{distribusi}\\
&=a^2+ab+ba+b^2\\
&=a^2+2ab+b^2 &&\text{komutatif dan asosiasi}.
\end{aligned}
```

Ganti $b$ dengan $-b$, gunakan aturan tanda untuk mendapatkan $(a-b)^2=a^2-2ab+b^2$. Dengan distribusi $(a+b)(a-b)=a^2-ab+ba-b^2=a^2-b^2$. Identitas ini berlaku untuk rasional, irasional, dan campuran. Bukan karena setiap bilangan real adalah penjumlahan benda dalam jumlah bulat; bukti hanya memerlukan hukum operasi umum.

Contoh $(3+\sqrt2)^2=9+6\sqrt2+2=11+6\sqrt2$. Tidak perlu mengaproksimasi $\sqrt2$ sebelum menghitung. $(5+2\sqrt3)(5-2\sqrt3)=25-4\cdot3=13$. Ini menyiapkan rasionalisasi akar nanti. Perhatikan bahwa selisih kuadrat $(a+b)(a-b)=a^2-b^2$ juga diperlukan untuk memeriksa invers atau menyelesaikan persamaan.

### Kesetaraan hasil bagi: buktikan kedua arah

Untuk real $a,b,c,d$ dengan $b,d\ne0$, kita akan menunjukkan

```math
\frac ab=\frac cd\quad\Longleftrightarrow\quad ad=bc.
```

Arah kanan: kalikan kedua ruas kesamaan pertama dengan $bd$ yang nonnol (sifat hasil kali nol memastikan). Di kiri $ab^{-1}bd=ad$ dan di kanan $cd^{-1}bd=bc$ melalui komutativitas dan asosiativitas. Maka $ad=bc$.

Arah kiri: mulai dengan $ad=bc$. Kalikan kedua sisi dengan $(bd)^{-1}$. Untuk $b,d\ne0$, $(bd)^{-1}=b^{-1}d^{-1}$ karena produk $bd\cdot b^{-1}d^{-1}=1$; invers unik. Dengan menyederhanakan, diperoleh $ab^{-1}=cd^{-1}$. Jadi dua arah sah. Bila $b$ atau $d$ nol, perkalian silang sebagai persamaan formal mungkin menghasilkan kalimat tertentu, tetapi ekspresi hasil bagi awal tidak memiliki nilai. Maka ekuivalensi tidak berlaku tanpa domain.

Contoh yang melibatkan irasional, kesetaraan

```math
\frac{2+\sqrt3}{5}=\frac{4+2\sqrt3}{10}
```

dapat diverifikasi dengan silang $(2+\sqrt3)10=(4+2\sqrt3)5$, kedua ruas $20+10\sqrt3$. Tidak harus mengubah semuanya menjadi desimal.

### Empat aturan hasil bagi

Jika $b,d\ne0$ berlaku

```math
\begin{aligned}
\frac ab+\frac cd &=\frac{ad+bc}{bd},\\
\frac ab-\frac cd &=\frac{ad-bc}{bd},\\
\frac ab\cdot\frac cd&=\frac{ac}{bd}.
\end{aligned}
```

Bukti tambah: $\frac ab=\frac{ad}{bd}$ dan $\frac cd=\frac{bc}{bd}$ dari perkalian silang, kemudian distribusi faktor bersama $(bd)^{-1}$. Pengurangan menggunakan invers aditif. Perkalian adalah $ab^{-1}cd^{-1}=ac(bd)^{-1}$. Hasil bagi dua pecahan membutuhkan syarat tambahan $c\ne0$ (pembagi $c/d$ bukan nol):

```math
\frac{a/b}{c/d}=\frac ab\cdot\frac dc=\frac{ad}{bc}.
```

Pasangan $c/d$ dan $d/c$ memang saling invers karena hasil kalinya 1 dan penyebut nonnol. Jangan menukar pembilang/penyebut pecahan pertama. Contoh $\frac{3/\sqrt2}{2/5}=\frac{15}{2\sqrt2}$, karena $\sqrt2,2,5$ nonnol. Tidak wajib merasionalkan penyebut untuk memberi hasil eksak. Bentuk irasional bukan alasan membuang aturan yang benar.

Pencoretan faktor berasal dari distribusi jika kelompok perlu difaktorkan dulu. Contoh

```math
\frac{u^2-9}{u-3}=u+3,\qquad u\ne3.
```

Karena $u^2-9=(u+3)(u-3)$, kita membatalkan faktor $u-3$ yang nonnol. Hasil kanan mempunyai nilai di $u=3$ jika dipandang tersendiri, tetapi persamaan dengan kiri hanya sah pada domain asal. Dalam $(a+b)/a$ tidak boleh mencoret $a$ dengan suku $a$ di pembilang sehingga menyatakan $b$; distribusi justru memberi $1+b/a$ dengan $a\ne0$.

## 7. Laboratorium dua objek: paritas sebagai sistem aljabar

*Kredit utama:* R1 Bab 3 §1 hlm. 63 (latihan seluruh hukum untuk sistem dua objek). Konsep paritas dan kongruensi modulo telah diajarkan di Bab 0.2. Berikut pengembangan penuh, bukan sekadar mencantumkan bahwa tabel itu ada.

Ketika bekerja dengan bilangan bulat, kita dapat mengelompokkan setiap bilangan menjadi genap atau ganjil. **Paritas** (*parity*, Latin *paritas*, terkait *par*, setara) adalah klasifikasi berdasarkan sisa bagi 2: genap memiliki sisa 0, ganjil sisa 1.

Kita akan membangun sistem yang tidak mencatat angka asalnya. Ia hanya mengingat dua jenis, $E$ (even, genap) dan $O$ (odd, ganjil). Misalnya 12, 4, 0, -8 semuanya memiliki tipe $E$; 9, -3, 1 tipe $O$. Ini merupakan dua kelas bilangan, bukan dua bilangan bulat tertentu.

Definisikan $X\oplus Y$ sebagai paritas jumlah sembarang wakil bulat dari kelas $X,Y$, dan $X\odot Y$ sebagai paritas hasil kali. Lambang $\oplus$ dan $\odot$ di sini berarti dua operasi baru. Kita memakai huruf berbeda dari real untuk menghindari salah baca. Khusus $E,O$ kita boleh juga menulis $0_2,1_2$ untuk elemen yang berperan sebagai identitas; subscript mengingatkan sistem dua elemen.

### Langkah pertama: operasi tidak bergantung pada wakil

Untuk bilangan genap tulis $2r$, ganjil tulis $2r+1$, dengan $r$ bulat. Jika wakil diubah dari $m$ ke $m+2k$ dan $n$ ke $n+2\ell$, jumlah baru

```math
(m+2k)+(n+2\ell)=m+n+2(k+\ell)
```

berbeda dari jumlah lama dengan kelipatan 2, maka paritas sama. Produk baru

```math
(m+2k)(n+2\ell)
=mn+2(kn+\ell m+2k\ell)
```

juga berbeda dengan kelipatan 2. Jadi hasil didefinisikan secara tunggal tanpa memedulikan contoh wakil. Ini disebut **well-defined** (terdefinisi dengan baik): jika nama atau representasi yang berbeda menunjuk objek setara, hasil operasi tetap sama.

Noncontoh: ingin mengartikan hasil penjumlahan kelas paritas sebagai angka bulat tertentu; $2+4=6$ dan $2+6=8$ memberi angka berbeda meskipun paritas sama, jadi bukan operasi yang terdefinisi pada dua kelas dengan keluaran angka asli.

Dari Bab 0.2 kita memperoleh tabel:

| $\oplus$ | $E$ | $O$ |
|---|---|---|
| $E$ | $E$ | $O$ |
| $O$ | $O$ | $E$ |

| $\odot$ | $E$ | $O$ |
|---|---|---|
| $E$ | $E$ | $E$ |
| $O$ | $E$ | $O$ |

Baris adalah operand pertama, kolom operand kedua. Contoh $O\oplus O=E$ karena $(2r+1)+(2s+1)=2(r+s+1)$. Untuk $O\odot O$ hasil $(2r+1)(2s+1)=2(2rs+r+s)+1$ ganjil. Semua entri lain berasal dari definisi genap/ganjil dan operasi bulat; tidak dipilih sembarangan. Tabel ini adalah semua kemungkinan pasangan, bukan perkiraan berdasarkan data.

### Langkah kedua: periksa daftar sifat satu per satu

**Ketertutupan:** setiap sel tabel adalah $E$ atau $O$; untuk setiap pasangan ada tepat satu hasil. Terbukti untuk kedua operasi karena hanya dua objek yang mungkin.

**Komutativitas:** kedua tabel simetris terhadap diagonal, misalnya sel $(E,O)$ sama dengan $(O,E)$. Karena hanya empat kombinasi pada masing-masing tabel, ini membuktikan hukum untuk seluruh pasangan, bukan hanya contoh terpilih.

**Identitas dan invers aditif:** baris dan kolom $E$ pada tabel tambah memberi kembali operand lain, yakni $E\oplus E=E$, $E\oplus O=O$, $O\oplus E=O$. Jadi identitas aditif $E$. Invers aditif $E$ adalah $E$ sendiri, invers aditif $O$ adalah $O$ sendiri karena $O\oplus O=E$. Keduanya unik dengan mengecek dua kandidat dalam masing-masing baris.

**Identitas dan invers perkalian:** pada tabel kali, baris/kolom $O$ memberi $O\odot E=E$, $O\odot O=O$, $E\odot O=E$. Jadi identitas perkalian $O$; $E$ menyerap perkalian. Satu-satunya elemen bukan identitas tambah (bukan "nol") adalah $O$, dengan invers perkalian $O$. $E$ tidak mempunyai invers perkalian karena barisnya tidak pernah menghasilkan $O$. Identitas berbeda karena $E\ne O$.

### Langkah ketiga: asosiativitas dan distributivitas

Asosiatif tambah meminta $(X\oplus Y)\oplus Z=X\oplus(Y\oplus Z)$ untuk semua tiga kelas. Ada delapan kombinasi, dan kita dapat menghitung semuanya. Agar benar-benar melihat bagaimana tabel membuktikan, berikut tabel tiga masukan untuk kedua operasi. Kolom tengah dan kanan diberi nama kiri/kanan sesuai letak kurung.

| $X,Y,Z$ | Tambah kiri | Tambah kanan | Kali kiri | Kali kanan |
|---|---|---|---|---|
| $E,E,E$ | $E$ | $E$ | $E$ | $E$ |
| $E,E,O$ | $O$ | $O$ | $E$ | $E$ |
| $E,O,E$ | $O$ | $O$ | $E$ | $E$ |
| $E,O,O$ | $E$ | $E$ | $E$ | $E$ |
| $O,E,E$ | $O$ | $O$ | $E$ | $E$ |
| $O,E,O$ | $E$ | $E$ | $E$ | $E$ |
| $O,O,E$ | $E$ | $E$ | $E$ | $E$ |
| $O,O,O$ | $O$ | $O$ | $O$ | $O$ |

Contoh baris $O,E,O$: kiri tambah $(O\oplus E)\oplus O=O\oplus O=E$. Kanan tambah $O\oplus(E\oplus O)=O\oplus O=E$. Untuk kali, kiri $(O\odot E)\odot O=E\odot O=E$ dan kanan $O\odot(E\odot O)=O\odot E=E$. Baris lain dihitung dengan cara yang sama. Semua delapan kombinasi tercakup, maka asosiatif untuk tambah dan kali. Di himpunan tak berhingga, menghitung delapan contoh tidak membuktikan semua kasus; di sini delapan benar-benar seluruh kemungkinan.

Distributivitas kiri $X\odot(Y\oplus Z)=(X\odot Y)\oplus(X\odot Z)$. Daripada delapan baris lagi, ambil dua kasus pada $X$.

- Jika $X=E$, sisi kiri $E$ karena $E$ menyerap. Sisi kanan $E\oplus E=E$. Tidak bergantung pada $Y,Z$.
- Jika $X=O$, sisi kiri $Y\oplus Z$ karena $O$ identitas kali. Sisi kanan $Y\oplus Z$ dengan alasan yang sama.

Tidak ada kasus ketiga; distributivitas kiri terbukti. Distributivitas kanan dari komutativitas kali: $(Y\oplus Z)\odot X=X\odot(Y\oplus Z)$, kemudian distribusi kiri, kemudian komutatif kembali.

Kini seluruh daftar sifat field telah diperiksa. Sistem ini disebut **field dua elemen** (sering ditulis $\mathbb F_2$) atau bilangan sisa modulo 2. Kita tidak perlu mempelajari teori field berhingga sekaligus; yang penting melihat pola aksiomanya.

Ada perbedaan mendasar dari real: $1_2+1_2=0_2$. Itu tidak salah karena simbol merepresentasikan kelas sisa: ganjil + ganjil genap. Dalam $\mathbb R$, $1+1=2\ne0$. Menukar sistem diam-diam membuat identitas yang benar tampak salah.

### Langkah keempat: menguji transfer teorema

Karena sistem dua objek memenuhi semua aturan aljabar lapangan, bukti yang **hanya memakai aturan tersebut** berlaku juga di sana. Misal hasil kali nol, invers unik, ekspansi $(X\oplus Y)^2$ dan selisih kuadrat dalam notasi sistemnya. Kita tidak dapat mengambil hasil yang memerlukan urutan positif real tanpa pemeriksaan tambahan.

Coba andaikan pada sistem ini ada urutan yang memenuhi dua aksioma kepositifan real. Teorema 1 positif yang kita buktikan di Bab 2.1 A memakai aksioma aljabar dan kepositifan, jadi akan memberi $O>0$. Jumlah dua positif harus positif, maka $O\oplus O=E>0$.

Tetapi $E$ adalah nol, dan nol menurut aksioma bukan positif. Kontradiksi. Maka sistem paritas tidak dapat diberi urutan yang memenuhi aksioma kepositifan real. Ini menunjukkan perbedaan antara field dan field yang terurut.

Contoh nyata transfer: dalam real $2ab$ pada identitas kuadrat merupakan penjumlahan $ab+ab$. Pada sistem dua elemen, setiap elemen ditambah dirinya menghasilkan $E$. Jadi komponen silang pada ekspansi kuadrat bernilai $E$ di sistem itu.

Untuk $X,Y$ dalam sistem paritas, $(X\oplus Y)\odot(X\oplus Y)=(X\odot X)\oplus(Y\odot Y)$, karena dua produk silang membatalkan diri. Pada real formula $(a+b)^2=a^2+b^2$ biasanya salah; contoh $1+1$ memberi kuadrat 4, bukan 2. Jangan mengambil hasil dari sistem khusus dan menerapkannya kembali pada real tanpa alasan.

## 8. Latihan bertingkat

Selesaikan dengan menulis alasan yang cukup. Beberapa soal sengaja memerintahkan "jangan ekspansi", karena pelajar perlu tahu kapan cukup memakai satu hukum.

### A. Identifikasi dan gunakan hukum

1. Apakah $\mathbb N_+$ tertutup terhadap penjumlahan, perkalian, pengurangan? Beri alasan atau kontra-contoh.
2. Apakah $\mathbb Z$ tertutup terhadap pembagian dengan penyebut nonnol? Apakah $\mathbb R$ tertutup terhadap pembagian jika semua pasangan diperbolehkan?
3. Buktikan $\mathbb Q$ tertutup terhadap penjumlahan dan perkalian menggunakan representasi pecahan.
4. Beri contoh dua irasional yang jumlahnya rasional, dua irasional yang produknya rasional.
5. Isi ruang kosong melalui komutativitas: $7+a=\square+7$; $5m=m\square$; $(2x+1)(4y-3)=\square(2x+1)$.
6. Isi melalui asosiativitas: $(u+3)+v=u+\square$; $(9r)5=9\square$; $[(2a+1)(b-3)](c+6)=(2a+1)\square$.
7. Tulis bentuk sama tanpa ekspansi: $3(b-2)$; $(x+6)(2y-1)$; $(6-m)+(n+5)$; $(0.07)t$.
8. Nyatakan hukum yang mengizinkan $p(q+r)=(q+r)p$. Bedakan dari hukum yang mengizinkan $p(q+r)=pq+pr$.
9. Susun tanpa ekspansi $4d\cdot6b\cdot3c$, dan tulis huruf menurut alfabet.
10. Sederhanakan $2a\cdot7z\cdot3(x+y)$, jangan kembangkan kelompok.
11. Susun ulang $(0.25u)(4v)(-2w)$, sebut hukum.
12. Susun ulang $\frac23 d\cdot\frac35 b\cdot\frac14 a$.
13. Susun ulang $3(x-2)\cdot4(x+6)\cdot2b$ tanpa mengembangkan.
14. Beri contoh bahwa pengurangan dan pembagian tidak komutatif, dan contoh bahwa keduanya tidak asosiatif.
15. Andaikan lingkaran kecil $C$ dan segitiga kecil $T$ adalah nama dua bilangan real; tulis bentuk setara $C T$ tanpa menghitung, lalu perluas $T(C+2)$.

### B. Distribusi dan transfer aljabar

16. Ubah penjumlahan empat $p$ menjadi perkalian lalu buktikan $4(p+q)=4p+4q$ dengan makna pengulangan dan hukum tambah.
17. Kembangkan $8(a-5)$ dan $(3+b)7$.
18. Kembangkan $r(2u+6v-w)$.
19. Kembangkan $3x(4y+5z)$ dan $(x+4)(y+2)$.
20. Kembangkan $(a-2)(b+c+1)$ secara lengkap.
21. Kembangkan $0.6(0.5p+1.2)$ dan $2.5(1.6a-0.4b+0.8c)$.
22. Kembangkan $2st(3u-5v+1)$.
23. Kembangkan $K(M+N)$ dan $1(a+b)$ ketika semua huruf real. Apakah $1$ identitas tambah?
24. Buktikan $a(b-c)=ab-ac$ dari definisi kurang, distributivitas dan lawan produk.
25. Kembangkan $(2+\sqrt5)^2$ dan $(3+\sqrt7)(3-\sqrt7)$.
26. Buktikan $(a-b)^2=a^2-2ab+b^2$ menggunakan operasi real.
27. Beri kontra-contoh klaim $a+bc=(a+b)(a+c)$.

### C. Invers, tanda, pembagian, pembuktian

28. Buktikan jika $e$ identitas tambah dan 0 identitas tambah, maka $e=0$.
29. Tentukan invers aditif dan resiprokal dari $7,-2/3,1,0$. Cek masing-masing yang ada.
30. Buktikan invers perkalian unik apabila $a\ne0$.
31. Buktikan $a0=0$ dengan distribusi dan pencoretan penjumlahan.
32. Dapatkah menyimpulkan $a=b$ dari $a+c=b+c$ saat $c=0$? Dari $ac=bc$ saat $c=0$? Jelaskan.
33. Selesaikan $(x-4)(x+6)=0$ dengan sifat hasil kali nol.
34. Buktikan jika $a>0,b<0$ maka $ab<0$ tanpa memakai tabel tanda sebagai aksioma.
35. Buktikan bahwa invers dari negatif adalah negatif dan invers dari positif adalah positif.
36. Jika $a/b=c/d$ dengan $b,d\ne0$, buktikan $ad=bc$, lalu arah balik.
37. Tambah $\frac{\sqrt3}{2}+\frac{1}{3}$; kalikan $\frac{2}{\sqrt3}\cdot\frac{\sqrt3}{5}$.
38. Bagikan $\frac{5}{\sqrt2}$ oleh $\frac34$; nyatakan kondisi penyebut.
39. Sederhanakan $\frac{x^2-16}{x-4}$ dengan domain.
40. Jelaskan mengapa $\frac{a+b}{a}=b$ bukan hukum umum dan tulis bentuk yang benar jika $a\ne0$.
41. Misal $b>c$ dan $k<0$. Buktikan $kb<kc$; apa yang terjadi jika $k=0$?
42. Jika $a,b$ nonnol, buktikan $(ab)^{-1}=a^{-1}b^{-1}$ dengan mengecek hasil kali.

### D. Sistem dua objek dan review

43. Tentukan paritas $(19+(-7))$ dan $(16-3)11$ tanpa perlu menghitung hasil bulat lengkap; jelaskan aturan.
44. Jika wakil $m$ diganti $m+2k$ tetapi $n$ tetap, tunjukkan kelas $m+n$ dan $mn$ tidak berubah.
45. Buat tabel $\oplus,\odot$ dari ingatan dan jelaskan setiap entri melalui rumus genap/ganjil.
46. Dari tabel, buktikan identitas dan invers kedua operasi pada dua elemen, termasuk tidak adanya invers kali untuk $E$.
47. Periksa sendiri delapan kombinasi asosiativitas tambah/kali. Mengapa pengecekan itu dapat menjadi bukti?
48. Berikan bukti distributivitas pada paritas dengan memilih kasus $X=E$ atau $X=O$.
49. Mengapa $\mathbb F_2$ tidak dapat menjadi field terurut dengan sifat kepositifan real? Gunakan $O\oplus O$.
50. Hitung $(O\oplus O)\odot O$ dan $(O\odot O)\oplus E$; apa bedanya dari menulis real $(1+1)1$ dan $1\cdot1+0$?
51. Review prioritas: hitung $5\cdot3+4(2\cdot7-8/2)-2\cdot9$. Benar atau salah: $2(4\cdot5-5\cdot4)+3\cdot4-2\cdot6<0$?
52. Gambar garis dari $-4$ sampai 4 dan tandai bulat pada $[-3,3]$. Bandingkan $-8,-5$. Daftar cacah dengan $-3<x<4$.
53. Nyatakan bahwa $\star,\square,\triangle$ menamai real. Tulis ulang $6\star$ dengan menukar faktor saja; kembangkan $3\star(4\square+2\triangle)$.
54. Hitung dua bentuk $4(3+8)$ dan $4\cdot3+4\cdot8$, lalu jelaskan mengapa satu contoh tidak membuktikan distributivitas.
55. Bandingkan $|a+b|$ dan $|a|+|b|$ untuk $a=-4,b=7$. Buktikan pertidaksamaan umum tersebut menggunakan dua batas nilai mutlak.

## 9. Pembahasan latihan

1. Ya, tambah/kali dua bulat positif memberi bulat positif; pengurangan tidak, misalnya $4-4=0$ bukan $\mathbb N_+$.
2. Tidak, $1/3$ bukan bulat. Real juga tidak tertutup untuk setiap pasangan karena $1/0$ tidak terdefinisi; bila penyebut nonnol hasil tetap real.
3. Untuk $m/n,p/q$ dengan penyebut nonnol, jumlah $(mq+pn)/(nq)$ dan kali $mp/(nq)$ berbentuk rasional sebab operasi bulat tertutup dan $nq\ne0$.
4. $\sqrt3+(-\sqrt3)=0$; $\sqrt3\cdot\sqrt3=3$. Keduanya irasional sebelum operasi, hasil rasional.
5. $a$; 5; $(4y-3)$. Operand ditukar utuh.
6. $(3+v)$; $(r\cdot5)$; $[(b-3)(c+6)]$. Urutan masukan tetap.
7. $(b-2)3$; $(2y-1)(x+6)$; $(n+5)+(6-m)$; $t(0.07)$.
8. Pertama komutativitas perkalian, karena dua faktor ditukar; kedua distributivitas, karena satu faktor dikalikan ke setiap suku dalam kelompok.
9. $4\cdot6\cdot3\,bcd=72bcd$. Komutatif untuk memindah dan asosiatif mengelompokkan.
10. $42az(x+y)$. Semua faktor numerik digabung; tanda kurung tetap.
11. $(0.25\cdot4\cdot(-2))uvw=-2uvw$. Komutatif dan asosiatif; $0.25\cdot4=1$.
12. $(2/3)(3/5)(1/4)abd=(2/20)abd=abd/10$. Penyebut semuanya nonnol.
13. $24b(x-2)(x+6)$. Tidak perlu distribusi.
14. $6-2=4\ne2-6=-4$; $6/2=3\ne2/6=1/3$. $(6-2)-1=3$, tetapi $6-(2-1)=5$. $(24/4)/2=3$ tetapi $24/(4/2)=12$.
15. $TC$; $TC+2T$. Bentuk gambar hanya nama bilangan; operasi adalah operasi real.
16. $p+p+p+p=4p$. Empat kopi $(p+q)$ dikelompokkan ulang menjadi empat $p$ dan empat $q$, sehingga $4p+4q$. Untuk pengali real umum, distribusi adalah sifat dasar.
17. $8a-40$; $21+7b$.
18. $2ru+6rv-rw$.
19. $12xy+15xz$; $xy+2x+4y+8$.
20. $ab+ac+a-2b-2c-2$.
21. $0.3p+0.72$; $4a-1b+2c=4a-b+2c$.
22. $6stu-10stv+2st$.
23. $KM+KN$; $a+b$. 1 identitas kali, bukan identitas tambah (misalnya $4+1=5$).
24. $a(b-c)=a[b+(-c)]=ab+a(-c)=ab+[-(ac)]=ab-ac$.
25. $4+4\sqrt5+5=9+4\sqrt5$; $9-7=2$.
26. Distribusi $(a-b)(a-b)=a^2-ab-ba+b^2$. Komutatif memberi $ab=ba$, sehingga bentuk yang diminta.
27. Ambil $a=2,b=3,c=4$. Kiri $2+12=14$, kanan $(5)(6)=30$. Tidak sama.
28. $0+e=0$ dengan sifat identitas $e$; $0+e=e$ dari identitas 0; maka $e=0$.
29. 7: $-7$, $1/7$; $-2/3$: $2/3$, $-3/2$; 1: $-1$, 1; 0: 0, tidak ada resiprokal. Tambahkan pasangan aditif dan cek 0, kalikan pasangan resiprokal dan cek 1; untuk 0 produk apa pun 0.
30. Jika $ab=1$ dan $a\ne0$, kalikan kiri oleh $a^{-1}$ sehingga $b=a^{-1}$. Tidak ada kandidat lain.
31. $a0=a(0+0)=a0+a0$. Tambahkan $-(a0)$ kedua sisi, menghasilkan $0=a0$.
32. Ya pada penjumlahan, bahkan jika $c=0$. Tidak pada perkalian; $2\cdot0=3\cdot0$ tetapi 2 tidak sama dengan 3.
33. $x-4=0$ atau $x+6=0$; $x=4,-6$. Kedua nilai memberi satu faktor nol.
34. $-b>0$ maka $a(-b)>0$. Karena $a(-b)=-(ab)$, diperoleh $-(ab)>0$, sehingga $ab<0$.
35. Invers nonnol. Jika berbeda tanda dari bilangan nonnol asalnya, hasil kali negatif; tetapi harus 1 positif. Jadi tandanya sama.
36. Kalikan oleh nonnol $bd$ untuk arah pertama, beri $ad=bc$. Untuk arah balik kalikan kesamaan silang dengan $(bd)^{-1}=b^{-1}d^{-1}$, sehingga $a/b=c/d$.
37. $\frac{3\sqrt3+2}{6}$; $\frac{2}{5}$ karena $\sqrt3$ nonnol.
38. $\frac{5}{\sqrt2}\cdot\frac43=\frac{20}{3\sqrt2}$. $\sqrt2\ne0$, 3 dan 4 nonnol, pembagi $3/4\ne0$.
39. $(x+4)(x-4)/(x-4)=x+4$ dengan $x\ne4$. Domain asal tidak dipulihkan.
40. Misal $a=2,b=4$, kiri 3, kanan 4. Bentuk benar $1+b/a$ untuk $a\ne0$, melalui distribusi invers.
41. $b-c>0$. Perkalian dengan $k<0$ memberi $k(b-c)=kb-kc<0$, maka $kb<kc$. Jika $k=0$, keduanya sama dengan 0.
42. $ab$ nonnol karena sifat hasil kali nol. $(ab)(a^{-1}b^{-1})=(aa^{-1})(bb^{-1})=1$. Keunikan invers memberi hasil.
43. Ganjil + ganjil genap, karena $-7$ ganjil. Genap dikurangi ganjil ganjil, kali ganjil tetap ganjil.
44. Jumlah baru berbeda $2k$, produk baru berbeda $2kn$, keduanya kelipatan 2. Jadi kelas tidak berubah.
45. Tabel tambah: $EE\mapsto E, EO\mapsto O, OE\mapsto O, OO\mapsto E$. Tabel kali: tiga pilihan yang memiliki E menghasilkan E, $OO\mapsto O$. Untuk tambah genap+ganjil $2r+2s+1=2(r+s)+1$; untuk dua ganjil jumlah $2(r+s+1)$; produk dengan faktor genap punya faktor 2; produk dua ganjil berbentuk $2(2rs+r+s)+1$.
46. $E$ identitas tambah karena penjumlahan dengan E mempertahankan kelas; invers kedua kelas adalah diri sendiri. $O$ identitas kali dan invers dari $O$ adalah $O$. Semua perkalian dengan $E$ memberi $E$, tidak pernah $O$, maka tidak memiliki invers kali.
47. Untuk tambah kedua pengelompokan berturut-turut memberi $E,O,O,E,O,E,E,O$ menurut urutan $EEE,EEO,EOE,EOO,OEE,OEO,OOE,OOO$. Kali keduanya memberi $E,E,E,E,E,E,E,O$. Karena daftar memuat $2^3=8$ triple yang mungkin, semua kasus diperiksa, membuktikan sifat.
48. Jika $X=E$, kiri $E$ dan kanan $E\oplus E=E$. Jika $X=O$, kedua sisi $Y\oplus Z$ karena O identitas. Tidak ada X lain.
49. Jika sifat kepositifan real berlaku, $O$ (identitas kali) positif dengan bukti 1 positif. Jumlahnya dengan diri sendiri harus positif, tapi hasil $E$ identitas tambah (nol) tidak positif. Kontradiksi.
50. $(O\oplus O)\odot O=E\odot O=E$; $(O\odot O)\oplus E=O\oplus E=O$. Real ekspresi pertama 2, kedua 1. Sistem paritas mempertahankan kelas, bukan nilai bulat asal.
51. $15+4(14-4)-18=15+40-18=37$. Pertidaksamaan: $2(20-20)+12-12=0$, klaim $0<0$ salah.
52. Titik penuh $-3,-2,-1,0,1,2,3$ pada garis, tidak dihubungkan. $-8<-5$. Cacah $0,1,2,3$.
53. $\star\cdot6$ dari komutativitas; $12\star\square+6\star\triangle$ dari distribusi. Semua simbol adalah nama real, bukan operasi geometri.
54. $4(11)=44$; $12+32=44$. Hasil spesifik sama, tetapi aksioma mencakup semua real, tidak hanya tiga angka ini.
55. $|-4+7|=3$, sedangkan $|-4|+|7|=11$. Secara umum definisi memberi $-|a|\le a\le|a|$ dan $-|b|\le b\le|b|$. Jumlahkan batas bawah dan atas; jika jumlah nonnegatif, ia sendiri tidak melebihi batas atas; jika negatif, negasi jumlah tidak melebihi negasi batas bawah. Kedua kasus menghasilkan $|a+b|\le|a|+|b|$.

## 10. Evaluasi penguasaan tanpa kunci

1. Jelaskan perbedaan ketertutupan, identitas dan invers; beri contoh domain nontertutup terhadap pembagian meskipun penyebut bukan nol.
2. Nyatakan seluruh aksioma field dan klasifikasikan apakah bilangan bulat merupakan field.
3. Sederhanakan $4(x+2)\cdot2(y-1)\cdot5a$ tanpa memperluas.
4. Kembangkan $0.4(2.5u+0.5v-3)$ dan $(t+4)(a+b-1)$.
5. Buktikan keunikan identitas perkalian.
6. Buktikan bahwa $0a=0$ menggunakan hukum yang diterima.
7. Buktikan keunikan invers perkalian dan jelaskan kasus nol.
8. Buktikan $(-a)(-b)=ab$ dari distribusi dan invers aditif.
9. Turunkan tanda $a/b$ untuk $a,b$ negatif serta untuk $a$ positif, $b$ negatif. Sertakan kasus $a=0$.
10. Buktikan ekuivalensi pecahan melalui perkalian silang dengan semua syarat.
11. Hitung $\frac{4}{3\sqrt2}+\frac{\sqrt2}{6}$ dengan tepat; pertahankan domain.
12. Sederhanakan $\frac{z^2-25}{z-5}$ dan jelaskan pengecualian domain.
13. Bangun tabel dua operasi paritas dan tunjukkan operasi independen dari wakil kelas.
14. Verifikasi komutativitas, identitas dan invers dari tabel dua elemen.
15. Buktikan asosiativitas untuk tambah dan kali dari seluruh kemungkinan kelas.
16. Buktikan distributivitas dengan dua kasus pengali pada dua elemen.
17. Jelaskan dengan contoh mengapa teorema yang hanya menggunakan aksioma field dapat berlaku pada real dan sistem paritas, tetapi urutan positif tidak dapat ditransfer.
18. Tulis satu penalaran salah buatanmu yang menggunakan pencoretan faktor nol; perbaiki secara eksplisit.

Target 29/36 poin (2 per soal). Kegagalan menyebut domain nonnol, membuktikan hanya satu arah ekuivalensi, atau memperlakukan elemen $O$ sebagai bilangan 1 real harus diremediasi walaupun skor total tinggi.

## 11. Ringkasan dan rute berikutnya

Kita telah menata hukum operasi real, membedakan sifat yang diasumsikan dan hasil deduksi, melakukan ekspansi/pencoretan, membuktikan tanda invers, dan memeriksa contoh lengkap sistem dua elemen. Dengan Bab 2.1 A dan Bab 1.2, seluruh R1 Bab 3 §1 serta R2 §2.4 kini dapat diaudit. R1 §2 belum lengkap: keluarga rasionalisasi, bentuk $a+b\sqrt d$ dan persamaan akar akan dikembangkan di 3.3–3.4. R2 §3.4–3.6 (aritmetika bertanda, contoh model, pecahan/desimal, review kumulatif) adalah target 2.1 C. Jangan melewati bab tersebut hanya karena kita sudah mengetahui aturan tanda secara teoretis.

- [R1](../../REFERENCES.md#r1), Lang, *Basic Mathematics*, 1971, Bab 3 §1 hlm. 61–63, seluruh latihan sistem dua objek; §2 hlm. 64, 68–69 untuk sifat tanda dan invers.
- [R2](../../REFERENCES.md#r2), Ellis–Burzynski, *Elementary Algebra*, revisi 2009/PDF 2010, §2.4 hlm. 63–71 hingga sebelum §2.5 (contoh dan latihan, termasuk review pada hlm. 71). Kredit daftar sifat, susunan latihan faktor, komutativitas, asosiativitas, distribusi, identitas/invers, dan ekspansi numerik/simbolis.
- [H15](../../REFERENCES.md#h15), etimologi kosakata sifat operasi, invers dan paritas; [H3](../../REFERENCES.md#h3) untuk sejarah istilah hukum operasi.
