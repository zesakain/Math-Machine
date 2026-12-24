# Bab PC 1.1 B — Operasi dan komposisi: bagaimana fungsi membentuk fungsi baru

> **Pertanyaan utama:** jika operasi terhadap bilangan memiliki hukum tertentu, apakah hukum yang sama berlaku ketika operasinya diterapkan pada fungsi?

Pada [bagian A](ch01-01a-functions.md), kita membedakan fungsi dengan rumus dan dengan satu keluarannya. Sekarang kita akan memakai pembedaan tersebut untuk membangun fungsi baru dari fungsi yang sudah diketahui.

Kita akan mempelajari dua mekanisme yang berbeda. Operasi terhadap **nilai pada masukan yang sama** menghasilkan penjumlahan, perkalian dan pembagian fungsi. Operasi yang memberi **hasil fungsi pertama sebagai masukan bagi fungsi kedua** menghasilkan komposisi.

Keduanya penting dalam kalkulus. Aturan turunan kelak tidak mungkin dipahami dengan benar apabila kita menukar perkalian dengan komposisi.

## 1. Membentuk fungsi dari dua fungsi

Kata *operation* berasal dari Latin *operatio*, berkaitan dengan melakukan suatu kerja. Dalam matematika, operasi menyatakan cara tertentu untuk menghasilkan suatu objek dari objek lain yang diizinkan. Sebuah operasi biner mengambil dua operand, yaitu dua objek yang menjadi bahan operasi.

Contohnya, $3+7$ adalah operasi pada bilangan. Dua fungsi $f$ dan $g$ juga dapat dijumlahkan. Namun hasilnya bukan satu angka, melainkan fungsi baru.

Ambil dua fungsi dari bilangan real ke bilangan real:

```math
f(x)=2x-1,\qquad g(x)=x^2+4.
```

Definisikan $h=f+g$. Untuk menentukan $h(3)$, kita menghitung nilai kedua fungsi pada masukan 3 secara terpisah.

```math
f(3)=2(3)-1=5.
```

```math
g(3)=3^2+4=13.
```

Lalu kita jumlahkan kedua hasil.

```math
h(3)=5+13=18.
```

Definisi umumnya adalah

```math
(f+g)(x)=f(x)+g(x).
```

Bila nilai $x$ diganti dengan bilangan lain, cara ini tetap berlaku. Maka $(f+g)(x)=x^2+2x+3$ untuk setiap real.

Operasi demikian sering disebut operasi **titik demi titik** (*pointwise*). Artinya, kita melakukan operasi bilangan pada setiap masukan yang diizinkan, satu titik domain pada satu waktu.

Sumber bahasa: [operation](https://www.etymonline.com/word/operation). Acuan matematika: R1 §§13.1 hlm. 315–316; R4 Ch3 hlm. 43–44.

### 1.1 Lima operasi dasar

Untuk dua fungsi bernilai real, notasi berikut memiliki makna yang berbeda.

| Operasi | Nilai fungsi hasil |
|---|---|
| Jumlah | $(f+g)(x)=f(x)+g(x)$ |
| Selisih | $(f-g)(x)=f(x)-g(x)$ |
| Hasil kali | $(fg)(x)=f(x)g(x)$ |
| Kelipatan skalar | $(cf)(x)=cf(x)$, dengan $c$ konstanta |
| Hasil bagi | $(f/g)(x)=f(x)/g(x)$, dengan penyebut tidak nol |

Skalar adalah bilangan yang mengalikan nilai objek; istilahnya telah diperkenalkan di bagian [vektor Basic Math](../basic-math/geometry/README.md). Di sini nilai fungsi adalah bilangan real, sehingga skalar real menghasilkan bilangan real pula.

Simbol $fg$ merupakan perkalian fungsi. Ia tidak berarti “hitung $g$, kemudian masukkan hasil ke fungsi $f$”. Perbedaan tersebut akan menjadi pusat bagian 5.

### 1.2 Konstanta dan identitas

Pada himpunan masukan $D$, fungsi konstan dengan nilai $c$ kita tulis $C_c:D\to\mathbb R$ dan $C_c(x)=c$.

Dua fungsi konstan yang terpenting adalah $C_0$ dan $C_1$, sebab

```math
f+C_0=f,\qquad fC_1=f
```

bila domain dan kodomain yang dipakai sama.

Keduanya berbeda dari fungsi identitas.

```math
I_D:D\to D,\qquad I_D(x)=x.
```

Fungsi identitas tidak mengubah masukan. Ia memiliki nilai berbeda ketika masukan berbeda. Kata *identity* berkaitan dengan Latin *idem*, “yang sama”.

Untuk $D=\mathbb R$, $I_D(5)=5$, tetapi $C_1(5)=1$. Keduanya tidak boleh diberi makna identik walaupun sama-sama disebut identitas untuk operasi yang berbeda.

Sumber bahasa: [identity](https://www.etymonline.com/word/identity).

## 2. Domain juga ikut terkena operasi

Definisi operasi nilai tidak cukup tanpa menentukan domain. Karena menghitung $f(x)+g(x)$ memerlukan kedua nilai, masukan harus berada di kedua domain.

Misalkan domain $f$ adalah $D_f$ dan domain $g$ adalah $D_g$. Untuk fungsi bernilai real dengan kodomain hasil $\mathbb R$,

```math
D_{f+g}=D_{f-g}=D_{fg}=D_f\cap D_g.
```

Irisan $\cap$ berisi anggota yang dimiliki kedua himpunan. Domain kelipatan skalar $cf$ adalah $D_f$, bahkan ketika $c=0$.

Pembagian memerlukan syarat tambahan:

```math
D_{f/g}=\{x\in D_f\cap D_g:g(x)\ne0\}.
```

Tidak boleh mengevaluasi $g(x)$ untuk masukan di luar domain $g$. Karena itu, tulis syarat keanggotaan domain terlebih dahulu, baru syarat penyebut.

### 2.1 Contoh irisan domain

Ambil dua fungsi

```math
f(x)=\sqrt{x+3},\qquad g(x)=\sqrt{5-x}.
```

Domain $f$ adalah $[-3,\infty)$; domain $g$ adalah $(-\infty,5]$.

Untuk menemukan domain hasil kali, kita memerlukan kedua akar tersedia.

```math
D_{fg}=[-3,\infty)\cap(-\infty,5].
```

Maka $D_{fg}=[-3,5]$.

Di sepanjang selang tersebut, kedua isi akar taknegatif. Kita dapat menulis

```math
(fg)(x)=\sqrt{(x+3)(5-x)}.
```

Bentuk terakhir tidak boleh digunakan untuk mengabaikan syarat asli. Dalam contoh ini kebetulan daerah real tempat hasil kali di dalam akar taknegatif memang sama dengan domain awal.

Untuk hasil bagi,

```math
(f/g)(x)=\frac{\sqrt{x+3}}{\sqrt{5-x}}.
```

Penyebut bernilai nol ketika $x=5$. Maka domainnya $[-3,5)$.

![Irisan dua domain dan pembagian](assets/pc01-01b-domains.svg)

### 2.2 Ketika penyederhanaan menyembunyikan masukan terlarang

Ambil $f(x)=\sqrt{x-4}$ dan $g(x)=\sqrt{x-4}$. Keduanya memiliki domain $[4,\infty)$.

Pada domain tersebut,

```math
(fg)(x)=(\sqrt{x-4})^2=x-4.
```

Apakah $fg$ sama dengan $I_{\mathbb R}-C_4$? Tidak. Fungsi hasil kali hanya menerima $x\ge4$, sedangkan bentuk linear terakhir sebagai fungsi real menerima seluruh bilangan real.

Secara formal, $fg$ sama dengan restriksi fungsi $x\mapsto x-4$ pada $[4,\infty)$, dengan kodomain real.

Contoh yang lebih sederhana ialah $0f$. Rumus hasilnya selalu nol, tetapi domain hasilnya tetap $D_f$. Mengalikan ekspresi yang tidak terdefinisi dengan nol tidak tiba-tiba menghasilkan bilangan.

## 3. Mengapa hukum aljabar berpindah ke fungsi?

Kita telah mengetahui sifat komutatif, asosiatif dan distributif pada bilangan. Kini kita periksa bahwa hukum tersebut tetap berlaku pada fungsi ketika operasinya didefinisikan secara tepat.

Istilah *commutative* berkaitan dengan penukaran urutan. *Associative* berkaitan dengan pengelompokan. *Distributive* berkaitan dengan penyebaran operasi pada beberapa suku. Ketiganya telah dipelajari di [Basic Math](../basic-math/ch02-01b-laws.md).

### 3.1 Bukti distributivitas fungsi

Misalkan $f,g,h$ adalah fungsi bernilai real. Buktikan

```math
f(g+h)=fg+fh.
```

**Langkah 1. Periksa domain.** Ruas kiri memerlukan $x$ di domain $f$, $g$ dan $h$. Ruas kanan juga memerlukan ketiga nilai yang sama.

Jadi kedua domain adalah $D_f\cap D_g\cap D_h$. Kodomain hasil keduanya real.

**Langkah 2. Ambil satu masukan sembarang** $x$ dari domain bersama.

```math
[f(g+h)](x)=f(x)[g(x)+h(x)].
```

**Langkah 3. Gunakan distributivitas bilangan real.**

```math
f(x)[g(x)+h(x)]=f(x)g(x)+f(x)h(x).
```

**Langkah 4. Kembali ke definisi operasi fungsi.**

```math
f(x)g(x)+f(x)h(x)=(fg+fh)(x).
```

Karena nilai dan domain sama untuk setiap masukan, fungsi kedua ruas sama.

Kita tidak membuktikan distributivitas hanya dengan beberapa fungsi contoh. Kita menurunkannya dari distributivitas bilangan real, yang merupakan dasar pengetahuan sebelumnya.

### 3.2 Hukum lain dengan metode yang sama

Komutativitas jumlah berasal dari

```math
(f+g)(x)=f(x)+g(x)=g(x)+f(x)=(g+f)(x).
```

Kedua domain sama karena irisan himpunan komutatif. Bukti komutativitas hasil kali hanya mengganti penjumlahan bilangan dengan perkalian.

Asosiativitas jumlah berasal dari

```math
[(f+g)+h](x)=[f(x)+g(x)]+h(x).
```

Karena pengelompokan penjumlahan bilangan tidak mengubah hasil, ruas kanan sama dengan

```math
f(x)+[g(x)+h(x)]=[f+(g+h)](x).
```

Sekali lagi, kedua domain adalah irisan tiga domain. Dengan alasan serupa, hasil kali fungsi juga asosiatif.

Selisih tidak komutatif secara umum. Misalnya, pada fungsi konstan $C_2$ dan $C_7$, hasil selisih pertama adalah $C_{-5}$, sedangkan selisih arah sebaliknya $C_5$.

## 4. Struktur yang lebih luas daripada bilangan real

Di sini kita menggunakan istilah **struktur aljabar** untuk suatu kumpulan objek beserta operasi dan hukum yang menyertainya. Kita akan mempelajari struktur formal lebih lanjut pada Linear Algebra. Sekarang cukup mengetahui bahwa kumpulan fungsi dapat menyerupai bilangan dalam beberapa hal, tetapi tidak dalam semua hal.

Tetapkan satu domain bersama, yaitu $\mathbb R$, dan kumpulkan semua fungsi dari real ke real:

```math
\mathcal F=\{f:f:\mathbb R\to\mathbb R\}.
```

Semua operasi jumlah dan hasil kali titik demi titik dari dua anggota $\mathcal F$ akan menghasilkan anggota $\mathcal F$ juga. Sifat ini disebut **tertutup** terhadap operasi tersebut: hasilnya tidak meninggalkan kumpulan yang sedang dipelajari.

Jumlah dan hasil kali bersifat komutatif serta asosiatif; $C_0$ dan $C_1$ adalah identitasnya; setiap fungsi mempunyai lawan jumlah $-f$; perkalian mendistribusi terhadap jumlah.

Kumpulan dengan hukum tersebut disebut **cincin komutatif dengan satuan** (*commutative ring with identity*). Istilah “cincin” di sini adalah nama teknis sebuah struktur, bukan bentuk geometris. Secara historis, istilah Jerman *Zahlring* dikaitkan dengan Hilbert, sedangkan *Körper* untuk medan dikaitkan dengan Dedekind. Lihat [sejarah teori cincin MacTutor](https://mathshistory.st-andrews.ac.uk/HistTopics/Ring_theory/). R4 membandingkan sifat-sifat ini dengan aksioma bilangan pada Ch1 hlm. 9–10 dan Ch3 latihan 28 hlm. 53.

Namun $\mathcal F$ bukan medan (*field*) seperti $\mathbb R$, sebab satu syarat penting gagal: tidak setiap anggota yang bukan fungsi nol memiliki kebalikan perkalian.

### 4.1 Fungsi bukan nol berbeda dari fungsi tanpa nol

Fungsi $f(x)=x^2-2$ bukan fungsi nol. Artinya ia tidak bernilai nol untuk semua masukan.

Namun fungsi tersebut memiliki nol (akar) ketika $x=\sqrt2$ dan $x=-\sqrt2$. Pada dua masukan itu, tidak ada bilangan real $u$ yang memenuhi $f(x)u=1$.

Karena itu tidak ada $g\in\mathcal F$ dengan $fg=C_1$ sebagai fungsi pada seluruh real.

Sebaliknya, $p(x)=x^2+2$ tidak memiliki nol. Kebalikan perkaliannya adalah

```math
q(x)=\frac{1}{x^2+2}.
```

Keduanya terdefinisi pada seluruh real dan $pq=C_1$.

Kata *reciprocal* berasal dari Latin *reciprocus*, dengan gagasan kembali atau bergantian. Dalam konteks ini kebalikan perkalian menukar suatu nilai taknol $a$ dengan $1/a$. Ini berbeda dari fungsi invers untuk komposisi. Sumber bahasa: [reciprocal](https://www.etymonline.com/word/reciprocal).

### 4.2 Pembagi nol

Dalam $\mathbb R$, hasil kali dua bilangan menjadi nol hanya bila setidaknya salah satunya nol. Namun dalam cincin fungsi, dua fungsi yang masing-masing tidak identik nol dapat menghasilkan fungsi nol.

Ambil indikator himpunan dari bagian A.

```math
p=\mathbf 1_{(0,\infty)},\qquad q=\mathbf 1_{(-\infty,0]}.
```

Fungsi $p$ tidak identik nol karena $p(1)=1$. Fungsi $q$ juga tidak identik nol karena $q(0)=1$.

Tidak ada masukan yang menghasilkan 1 untuk keduanya sekaligus. Maka untuk setiap $x$,

```math
p(x)q(x)=0.
```

Jadi $pq=C_0$ meskipun $p\ne C_0$ dan $q\ne C_0$.

Fungsi seperti $p$ dan $q$ disebut **pembagi nol** (*zero divisor*), yakni anggota taknol yang hasil kalinya dengan anggota taknol lain adalah nol. Istilah itu tidak berarti bahwa kita boleh membagi bilangan dengan nol.

Inilah alasan pembatalan pada persamaan fungsi memerlukan syarat. Jika $fp=fq$, belum tentu $p=q$. Misalnya, ambil $f=\mathbf 1_{(0,\infty)}$, $p=C_0$, dan $q=\mathbf 1_{(-\infty,0]}$.

Kita memperoleh $fp=fq=C_0$ walaupun $p\ne q$. Jika $f(x)\ne0$ di seluruh domain bersama, barulah pembatalan berlaku pada setiap masukan.

### 4.3 Fungsi yang kuadratnya dirinya sendiri

Kuadrat fungsi di sini berarti hasil kali titik demi titik: $f^2=ff$. Andaikan $f\in\mathcal F$ memenuhi $f^2=f$.

Untuk setiap $x\in\mathbb R$,

```math
[f(x)]^2=f(x).
```

Faktorkan persamaan bilangan tersebut:

```math
f(x)[f(x)-1]=0.
```

Karena hasil kali bilangan real nol, $f(x)$ adalah 0 atau 1.

Buat himpunan $S=\{x:f(x)=1\}$. Maka $f=\mathbf 1_S$. Sebaliknya, kuadrat dari indikator sama dengan indikator itu sendiri karena $0^2=0$ dan $1^2=1$.

Sifat demikian disebut **idempoten** (*idempotent*), dari Latin *idem* (yang sama) dan *potens* (berdaya); lihat [asal kata idempotent](https://www.etymonline.com/word/idempotent). Sebutkan operasinya: idempoten terhadap perkalian dan idempoten terhadap komposisi merupakan dua pernyataan berbeda.

### 4.4 Tidak dapat meniru seluruh urutan bilangan real

Kita dapat mendefinisikan $f<g$ bila $f(x)<g(x)$ pada **setiap** $x\in\mathbb R$.

Relasi ini transitif: bila $f<g$ dan $g<h$, maka $f<h$, karena ketaksamaan bilangan real transitif pada tiap masukan. Sama halnya, penambahan fungsi yang sama mempertahankan ketaksamaan.

Perkalian oleh fungsi yang selalu lebih besar daripada nol juga mempertahankannya.

Namun tidak berlaku hukum **trikotomi** (tiga kemungkinan yang saling lepas). Istilah ini bertumpu pada kata Yunani *trikha*, tiga bagian, dan akhiran *-tomy*, pembagian. [Asal kata trichotomy](https://ahdictionary.com/word/search.html?q=trichotomy). Ambil $f(x)=x$ dan $g(x)=0$. Keduanya tidak sama; $f<g$ tidak benar pada $x=1$ dan $g<f$ tidak benar pada $x=-1$.

Bahkan, tidak mungkin membuat urutan positif lain untuk seluruh $\mathcal F$ yang sekaligus memenuhi trikotomi, ketertutupan terhadap penjumlahan positif dan ketertutupan terhadap perkalian positif seperti pada real.

Untuk membuktikan pernyataan terakhir, gunakan dua pembagi nol $p,q$ pada bagian 4.2. Keduanya taknol. Jika trikotomi berlaku, salah satu dari $p,-p$ harus positif dan salah satu dari $q,-q$ harus positif.

Hasil kali dua anggota positif tersebut selalu $C_0$ karena $pq=C_0$. Ini bertentangan dengan syarat bahwa hasil kali dua anggota positif mesti positif dan bahwa nol bukan positif.

Maka tidak ada urutan yang memenuhi seluruh sifat yang diminta. Ini adalah bukti ketidakmungkinan, bukan sekadar kegagalan satu pilihan urutan.

Kredit: R4 Ch1, hlm. 9–10 dan problem 8 hlm. 15; Ch3 problem 28 hlm. 53.

## 5. Komposisi: mengalirkan hasil ke masukan berikutnya

Kata *composition* berasal dari Latin *componere*, menyusun beberapa bagian menjadi satu. Dalam matematika, komposisi dua fungsi menghubungkan keluaran fungsi dalam dengan masukan fungsi luar.

Ambil

```math
g(x)=3x-2,\qquad f(u)=u^2+1.
```

Kita dapat memulai dari $x=4$. Fungsi $g$ memberikan hasil

```math
g(4)=10.
```

Gunakan bilangan 10, bukan kembali ke masukan 4, sebagai masukan fungsi $f$.

```math
f(10)=101.
```

Fungsi komposisi ditulis $f\circ g$, dibaca “f komposisi g”.

```math
(f\circ g)(x)=f(g(x)).
```

Perhatikan bahwa fungsi yang ditulis di kanan dijalankan lebih dahulu.

![Dua mekanisme membentuk fungsi baru](assets/pc01-01b-composition.svg)

Jika kita ingin mengetahui rumus keseluruhannya, masukkan nilai $g(x)$ ke dalam setiap tempat variabel masukan $u$ muncul pada rumus $f$.

```math
(f\circ g)(x)=(3x-2)^2+1.
```

Kita boleh mengembangkan bentuk tersebut menjadi $9x^2-12x+5$, tetapi bentuk komposisi yang tidak dikembangkan memperlihatkan struktur yang berguna untuk aturan rantai di kalkulus.

Sumber bahasa: [composition](https://www.etymonline.com/word/composition).

### 5.1 Komposisi bukan perkalian

Pada contoh yang sama,

```math
(fg)(x)=(x^2+1)(3x-2).
```

Sebaliknya,

```math
(g\circ f)(x)=3(x^2+1)-2=3x^2+1.
```

Pada $x=4$, hasil perkalian adalah $17\cdot10=170$, hasil $f\circ g$ adalah 101, dan hasil $g\circ f$ adalah 49.

Tiga hasil berbeda muncul dari fungsi yang sama karena ketiga operasi menyusun informasi secara berbeda.

### 5.2 Mengapa urutan komposisi penting?

Dalam perkalian fungsi real, $fg=gf$. Tetapi komposisi umumnya tidak komutatif.

Contoh sebelumnya sudah cukup untuk menyangkal pernyataan universal $f\circ g=g\circ f$.

Bahkan domain dua komposisi dapat berbeda. Jadi ketika memeriksa apakah komposisi dapat dipertukarkan, kita harus menguji domain, kodomain, dan hasil, bukan hanya mengembangkan rumusnya.

## 6. Domain komposisi: dua saringan berurutan

Misalkan $g:D_g\to B$ dan $f:D_f\to C$, dengan keluaran $g$ dan masukan $f$ berada pada jenis objek yang dapat dibandingkan.

Komposisi terbentuk untuk masukan $x$ yang memenuhi dua syarat:

1. $x$ berada dalam domain $g$.
2. Hasil $g(x)$ berada dalam domain $f$.

Jadi domain komposisi ialah

```math
D_{f\circ g}=\{x\in D_g:g(x)\in D_f\}.
```

Rumus tersebut dapat dibaca sebagai prapeta domain fungsi luar oleh fungsi dalam. Jika $g(D_g)\subseteq D_f$, komposisi terdefinisi pada seluruh $D_g$. Syarat yang lebih kuat, yaitu seluruh kodomain $B\subseteq D_f$, juga menjaminnya, tetapi tidak diperlukan bila hanya sebagian sasaran benar-benar tercapai.

R1 Lang memakai syarat kompatibilitas pemetaan bertipe; Spivak memberi domain maksimum tempat komposisi bernilai real bermakna. Kita menuliskan restriksi yang sah ketika syarat kompatibilitas penuh tidak terpenuhi.

### 6.1 Akar di luar pecahan

Tentukan domain komposisi $f\circ g$ dengan

```math
f(u)=\sqrt{u-1},\qquad g(x)=\frac{4}{x-2}.
```

Domain $g$ melarang $x=2$. Domain $f$ memerlukan $u\ge1$. Maka

```math
\frac{4}{x-2}\ge1.
```

Hati-hati: mengalikan dengan $x-2$ sebelum mengetahui tandanya dapat membalik ketaksamaan.

Jika $x<2$, pecahan bernilai negatif sehingga tidak mungkin memenuhi batas $1$. Jika $x>2$, penyebut positif dan kita boleh mengalikan kedua ruas:

```math
4\ge x-2.
```

Maka $2<x\le6$. Domain komposisi adalah $(2,6]$.

Sekarang susun rumus komposisi yang domainnya sudah kita tentukan.

```math
(f\circ g)(x)=\sqrt{\frac{4}{x-2}-1}.
```

Urutan kerja ini sengaja menempatkan domain sebelum penyederhanaan.

### 6.2 Membalik urutan

Untuk $g\circ f$, masukan awal harus memenuhi $x\ge1$, agar $\sqrt{x-1}$ tersedia. Fungsi luar $g$ melarang hasil antara bernilai 2.

```math
\sqrt{x-1}\ne2.
```

Karena akar selalu taknegatif, larangan itu sama dengan $x\ne5$ pada domain yang diperiksa.

Domain $g\circ f=[1,5)\cup(5,\infty)$, jauh berbeda dari $(2,6]$.

Rumusnya adalah

```math
(g\circ f)(x)=\frac{4}{\sqrt{x-1}-2}.
```

### 6.3 Tiga tingkat komposisi dan akar tersembunyi

Tetapkan $a(x)=x-1$, $b(u)=\sqrt{u}$, dan $c(v)=1/(v-2)$.

Untuk $c\circ b\circ a$, mula-mula $a$ menerima semua bilangan real. Syarat $b$ ialah $a(x)\ge0$, jadi $x\ge1$. Syarat $c$ ialah $b(a(x))\ne2$, jadi $x\ne5$.

Hasilnya

```math
(c\circ b\circ a)(x)=\frac{1}{\sqrt{x-1}-2},
```

dengan domain $[1,5)\cup(5,\infty)$.

Ulangi cara tersebut pada komposisi yang lebih panjang: setiap tahapan harus mempunyai masukan yang diizinkan. Jika satu tahap gagal, seluruh komposisi gagal di titik tersebut.

### 6.4 Domain kosong dapat muncul

Tidak semua pasangan fungsi memiliki komposisi dengan masukan real yang tersedia.

Misalnya, $f(u)=\sqrt{u-3}$ dan $g(x)=-x^2$. Untuk setiap $x$, $g(x)\le0$. Tidak ada hasil $g(x)$ yang berada di domain $[3,\infty)$ milik $f$.

Dengan konvensi domain maksimum, $f\circ g$ adalah fungsi tanpa masukan, dengan domain kosong. Ini tidak menunjukkan bahwa definisi fungsi salah; syarat universal bagi domain kosong berlaku tanpa ada anggota yang perlu diuji.

## 7. Asosiativitas dan fungsi identitas komposisi

Walaupun komposisi tidak komutatif, ia asosiatif.

Bagi tiga fungsi $f,g,h$, kita ingin membuktikan

```math
(f\circ g)\circ h=f\circ(g\circ h).
```

**Langkah 1. Domain.** Kedua ruas memerlukan masukan yang memenuhi

```math
x\in D_h,\qquad h(x)\in D_g,\qquad g(h(x))\in D_f.
```

Coba perhatikan tanda kurung. Yang berubah hanyalah cara kita mengelompokkan proses, bukan urutan sampai ke fungsi terakhir.

**Langkah 2. Nilai ruas kiri.**

```math
[(f\circ g)\circ h](x)=(f\circ g)(h(x)).
```

Menurut definisi komposisi lagi, hasilnya $f(g(h(x)))$.

**Langkah 3. Nilai ruas kanan.**

```math
[f\circ(g\circ h)](x)=f((g\circ h)(x)).
```

Hasilnya juga $f(g(h(x)))$. Karena domain, hasil, dan sasaran akhir sama, kedua fungsi benar-benar sama.

### 7.1 Identitas di sisi yang sesuai

Jika $g:A\to B$, ada dua identitas yang relevan: $I_A:A\to A$ dan $I_B:B\to B$.

```math
g\circ I_A=g,\qquad I_B\circ g=g.
```

Buktikan dengan mengambil sembarang $x\in A$.

```math
(g\circ I_A)(x)=g(I_A(x))=g(x).
```

```math
(I_B\circ g)(x)=I_B(g(x))=g(x).
```

Karena $g(x)$ memang anggota $B$, identitas $I_B$ memiliki masukan yang tepat. Kita tidak boleh menukar identitas $A$ dan $B$ tanpa memeriksa tipenya.

Kita akan menggunakan hukum identitas dan asosiativitas untuk membuktikan fungsi invers dan iterasi pada bagian C.

## 8. Kapan komposisi dapat disebarkan terhadap operasi lain?

Komposisi dan perkalian titik demi titik memiliki sifat aljabar berbeda. Kita harus membuktikan klaim yang menggabungkan keduanya; tidak ada aturan untuk menyalin sifat distributivitas angka begitu saja.

### 8.1 Komposisi di kanan mempertahankan jumlah dan perkalian

Tentukan apakah

```math
(f+g)\circ h=(f\circ h)+(g\circ h)
```

berlaku.

Untuk kedua ruas, $h(x)$ perlu berada di domain $f$ dan $g$, serta $x$ sendiri berada di domain $h$. Jadi domain kedua ruas sama.

Ambil $x$ pada domain bersama.

```math
[(f+g)\circ h](x)=(f+g)(h(x)).
```

Berdasarkan definisi penjumlahan fungsi, hasilnya

```math
f(h(x))+g(h(x)).
```

Itulah nilai ruas kanan. Maka identitas berlaku.

Dengan bukti yang sama,

```math
(fg)\circ h=(f\circ h)(g\circ h).
```

Hasil bagi juga berlaku pada domain yang mengecualikan penyebut $g(h(x))=0$. Sebagai kasus khusus, apabila $r=1/f$ adalah kebalikan nilai fungsi,

```math
\frac{1}{f\circ h}=\left(\frac1f\right)\circ h.
```

Klaim terakhir berlaku karena kedua ruas memerlukan masukan $h$ yang sah, nilai $h(x)$ pada domain $f$, dan $f(h(x))\ne0$.

### 8.2 Komposisi di kiri tidak otomatis mempertahankan jumlah

Klaim

```math
h\circ(f+g)=(h\circ f)+(h\circ g)
```

umumnya salah. Ambil $h(u)=u^2$, $f=C_2$, $g=C_3$. Ruas kiri selalu bernilai $25$, sedangkan ruas kanan selalu bernilai $4+9=13$.

Masalah terjadi karena $h(a+b)$ tidak selalu sama dengan $h(a)+h(b)$.

Jika $h(u)=ku$ pada seluruh real, identitas tersebut memang berlaku, karena distributivitas bilangan:

```math
h(f(x)+g(x))=k[f(x)+g(x)].
```

Bentuk itu sama dengan $h(f(x))+h(g(x))$. Tetapi adanya kondisi khusus bukan bukti klaim umum.

Contoh serupa menunjukkan bahwa $1/(f\circ g)$ tidak selalu sama dengan $f\circ(1/g)$. Ambil $f(u)=u+2$, $g(x)=4$.

Ruas pertama selalu $1/6$, sedangkan ruas kedua selalu $9/4$.

### 8.3 Ketaksamaan dan komposisi

Jika $f<g$ titik demi titik pada seluruh real, dan $h:\mathbb R\to\mathbb R$, maka $f\circ h<g\circ h$ pada seluruh real. Alasannya: $f(u)<g(u)$ untuk setiap real $u$, termasuk $u=h(x)$.

Urutan yang sebaliknya tidak aman. Misalnya, $f=C_1$, $g=C_2$, $h(u)=-u$.

Kita tahu $f<g$. Tetapi $h\circ f=C_{-1}$ dan $h\circ g=C_{-2}$, sehingga posisi ketaksamaan berbalik.

Jika fungsi luar meningkat ketat pada himpunan nilai kedua fungsi, ketaksamaan akan dipertahankan. Kita akan membahas bukti dan syarat **monoton** (mempertahankan arah urutan) secara lebih lengkap saat menganalisis grafik.

## 9. Melihat struktur suatu rumus

Satu rumus yang panjang dapat dibangun dari komponen fungsi yang lebih sederhana. Mengetahui struktur tersebut membantu kita memastikan domain serta memilih metode ketika mempelajari kalkulus.

Gunakan notasi $I(x)=x$, $S(x)=x^2$, $E(x)=2^x$, dan $T(x)=\sin x$. Semuanya terdefinisi pada real.

Perhatikan $H(x)=2^{x^2}+\sin(2x)$. Kita dapat menyusunnya menjadi

```math
H=E\circ S+T\circ(2I).
```

Ruas pertama menghitung kuadrat masukan, kemudian fungsi eksponensial. Ruas kedua menghitung dua kali masukan, kemudian sinus. Setelah itu kedua nilai dijumlahkan.

Contoh kedua membedakan notasi yang sering dipertukarkan:

```math
[\sin(x)]^2=(S\circ T)(x).
```

```math
\sin(x^2)=(T\circ S)(x).
```

Notasi $\sin^2 x$ biasanya berarti $[\sin(x)]^2$, bukan $\sin(\sin x)$.

Sementara $f^2$ kadang dipakai untuk hasil kali fungsi dan kadang untuk iterasi pada buku berbeda. Dalam naskah ini, kita akan menulis $(f(x))^2$ atau $ff$ untuk nilai kuadrat, dan $f^{\circ 2}$ untuk iterasi komposisi.

### 9.1 Menara pangkat dan tanda kurung

Fungsi eksponensial $E$ dengan $E(x)=2^x$ dapat dikomposisikan dengan dirinya sendiri.

```math
(E\circ E)(x)=2^{2^x}.
```

Ini bukan $2^{2x}$ dan bukan $(2^x)^2$. Dua bentuk terakhir sama satu sama lain, tetapi tidak selalu sama dengan menara pangkat.

Untuk $x=3$, menara pangkat memberi $2^8=256$; sedangkan $(2^3)^2=64$.

R4 Ch3 hlm. 48–49 memakai keluarga latihan sejenis untuk membedakan operasi. Kita memakai ekspresi baru dengan struktur eksplisit.

## 10. Pengayaan: menyelesaikan persamaan pada setiap masukan

Dalam contoh sebelumnya, dua fungsi digabungkan untuk memperoleh fungsi baru. Sekarang kita membalik masalah: kita diberi hubungan antara beberapa fungsi dan mencari apakah suatu fungsi solusi tersedia.

### 10.1 Kapan terdapat fungsi kuadrat tertentu?

Misalkan $F:\mathbb R\to\mathbb R$. Kita ingin mencari $G:\mathbb R\to\mathbb R$ dengan $GG=F$.

Jika fungsi $G$ ada, setiap nilai $F(x)$ merupakan kuadrat bilangan real. Maka $F(x)\ge0$ di seluruh domain.

Sebaliknya, jika $F(x)\ge0$ di seluruh domain, tetapkan

```math
G(x)=\sqrt{F(x)}.
```

Akar principal real terdefinisi dan memenuhi $G(x)^2=F(x)$. Jadi fungsi solusi ada.

Solusinya tidak harus unik. Di setiap titik dengan $F(x)>0$, terdapat dua kemungkinan tanda; bila $F(x)=0$, hanya ada satu kemungkinan nilai. Kita belum meminta solusi kontinu.

### 10.2 Fungsi sebagai kebalikan nilai

Misalkan kita ingin $F=1/G$ pada seluruh real. Karena nilai $1/G(x)$ tidak pernah nol, syarat perlu adalah $F(x)\ne0$ di semua titik.

Jika syarat itu terpenuhi, definisikan $G(x)=1/F(x)$ untuk setiap real. Maka diperoleh solusi dan tidak ada solusi lain, karena setiap persamaan bilangan menentukan nilai $G(x)$ secara unik.

### 10.3 Persamaan linear dengan koefisien fungsi

Diberi dua fungsi $a,b:\mathbb R\to\mathbb R$, kita mencari fungsi $u:\mathbb R\to\mathbb R$ dengan

```math
a(t)u(t)+b(t)=0\qquad\text{untuk setiap }t.
```

Pada titik di mana $a(t)\ne0$, solusi harus bernilai

```math
u(t)=-\frac{b(t)}{a(t)}.
```

Pada titik di mana $a(t)=0$, persamaan berubah menjadi $b(t)=0$. Jika $b(t)\ne0$, tidak ada solusi. Jika $b(t)=0$, setiap bilangan real dapat menjadi $u(t)$.

Karena kita memerlukan fungsi solusi di seluruh domain, syarat keberadaannya adalah

```math
a(t)=0\Longrightarrow b(t)=0\qquad\text{untuk setiap }t.
```

Apabila syarat terpenuhi, kita dapat memilih nilai 0 pada semua titik bebas dan memakai rumus pecahan di tempat lain.

Jika $a$ tidak mempunyai akar, solusinya unik. Jika ada setidaknya satu titik dengan $a(t)=0=b(t)$, terdapat tak berhingga solusi karena kita dapat memilih nilai real yang berbeda pada titik itu.

### 10.4 Persamaan kuadrat dengan koefisien fungsi

Carilah kondisi keberadaan solusi real $u(t)$ untuk

```math
u(t)^2+a(t)u(t)+b(t)=0.
```

Lengkapi kuadrat pada setiap $t$.

```math
\left(u(t)+\frac{a(t)}2\right)^2=\frac{a(t)^2-4b(t)}4.
```

Karena ruas kiri taknegatif, kita memerlukan diskriminan (istilah yang berarti pembeda, dari Latin *discriminans*, karena membedakan jumlah akar real)

```math
\Delta(t)=a(t)^2-4b(t)\ge0
```

untuk setiap $t$.

Jika semua syarat tersebut benar, fungsi

```math
u(t)=\frac{-a(t)+\sqrt{\Delta(t)}}2
```

adalah satu solusi real yang tersedia di seluruh domain. Memilih tanda minus pun selalu tersedia.

Bila $\Delta$ positif pada satu titik, kita dapat memilih salah satu dari dua akar di titik tersebut secara independen. Bila $\Delta$ nol di semua titik, solusi unik.

Kondisi tambahan seperti kontinuitas dapat membatasi pilihan tanda; kondisi itu belum menjadi bagian dari masalah ini.

Kredit: R4 Ch3 problem 9–10, hlm. 50. Di sini argumen diperluas menjadi syarat perlu dan cukup dengan pemisahan kasus dan penentuan domain.

## 11. Latihan bertahap

### A. Operasi nilai dan domain

Pada soal 1–4, tetapkan $f(x)=x^2-2$, $g(x)=3x+4$ pada seluruh real.

1. Tentukan $(f+g)(x)$ dan nilainya di $x=2$.
2. Tentukan $(f-g)(x)$ dan nilainya di $x=-1$.
3. Tentukan $(fg)(x)$ dalam bentuk dikembangkan dan nilainya di $x=0$.
4. Tentukan domain alami $f/g$ dan nilai $(f/g)(2)$.
5. Untuk $a(x)=\sqrt{x+5}$ dan $b(x)=\sqrt{7-x}$, tentukan domain $a+b$, $ab$, dan $a/b$.
6. Untuk $a(x)=1/(x+2)$ dan $b(x)=1/(x-3)$, tentukan domain $a-b$, kemudian sederhanakan.
7. Tentukan domain $a/b$ untuk fungsi pada nomor 6. Bandingkan dengan domain rumus sederhana yang dihasilkan.
8. Untuk $f(x)=\sqrt{x-7}$, tentukan domain dan rumus $ff$. Apakah sama dengan fungsi $x\mapsto x-7$ pada real?
9. Untuk fungsi pada nomor 8, bandingkan $0f$ dengan $C_0$ pada seluruh real.
10. Tentukan seluruh domain dari hasil jumlah $\sqrt{x-8}+\sqrt{6-x}$.
11. Jika dua fungsi $f,g$ sama-sama mempunyai domain $[0,1]$ dan kodomain $\mathbb R$, buktikan $f+g=g+f$.
12. Buktikan $(fg)h=f(gh)$ untuk fungsi real dengan domain yang mungkin berbeda.

### B. Komposisi dan struktur

13. Untuk $p(x)=2x+5$, $q(x)=x^2$, hitung $p\circ q$ dan $q\circ p$.
14. Untuk fungsi pada nomor 13, hitung kedua komposisi pada masukan $x=3$ serta nilai hasil kali $(pq)(3)$.
15. Tentukan domain $f\circ g$ apabila $f(u)=\sqrt{u+1}$, $g(x)=2x-7$.
16. Tentukan domain $g\circ f$ untuk fungsi pada nomor 15.
17. Untuk $f(u)=\sqrt{u-2}$ dan $g(x)=6/(x+1)$, tentukan domain $f\circ g$.
18. Dengan fungsi nomor 17, tentukan domain $g\circ f$.
19. Untuk $a(x)=x+2$, $b(x)=x^2$, $c(x)=1/(x-9)$, tentukan rumus dan domain $c\circ b\circ a$.
20. Untuk $f(u)=\sqrt{4-u}$ dan $g(x)=x^2+8$, apakah $f\circ g$ mempunyai masukan? Jelaskan.
21. Misalkan $h:\mathbb R\to[0,\infty)$ diberikan oleh $h(x)=x^2$ dan $f:[0,\infty)\to\mathbb R$ diberikan oleh $f(x)=\sqrt{x}$. Tentukan $f\circ h$ beserta domain. Apakah hasilnya identitas pada seluruh real?
22. Susun $H(x)=\sin(3x^2)$ dari $I,S,T$ dan operasi skalar seperti bagian 9.
23. Susun $H(x)=2^{\sin x}+[2^x]^2$ dari $E,T,S$ dengan operasi komposisi dan jumlah.
24. Untuk $E(x)=2^x$, hitung $(E\circ E)(2)$ dan $(EE)(2)$. Apakah hasil yang sama pada titik ini cukup membuktikan kedua fungsi sama?
25. Hitung $(E\circ E)(4)$ dan $(EE)(4)$ untuk menunjukkan perbedaannya.
26. Buktikan asosiativitas komposisi untuk tiga fungsi dengan menuliskan syarat ketiga tahap dan nilai kedua ruas.
27. Untuk pemetaan $g:A\to B$, buktikan dua identitas komposisi yang sesuai tanpa mengasumsikan $A=B$.

### C. Hukum aljabar dan keberadaan solusi

28. Beri dua fungsi bukan nol pada seluruh real yang hasil kalinya identik nol, memakai himpunan $[2,4]$ dan komplemennya.
29. Buktikan bahwa jika $a$ tidak pernah bernilai nol pada domain $D$, maka $ab=ac$ dengan $a,b,c:D\to\mathbb R$ mengakibatkan $b=c$.
30. Tentukan kebalikan perkalian $f(x)=x^2+5$ pada seluruh real.
31. Apakah fungsi $g(x)=x-7$ memiliki kebalikan perkalian dalam $\mathcal F$? Jelaskan bagaimana membatasi domain untuk mendapat kebalikan.
32. Tentukan semua kemungkinan nilai fungsi $r:\mathbb R\to\mathbb R$ yang memenuhi $r^2=r$; beri satu fungsi demikian yang tidak konstan.
33. Beri contoh $f,g,h$ dengan domain real sehingga $h\circ(f+g)\ne h\circ f+h\circ g$.
34. Buktikan $(f-g)\circ h=(f\circ h)-(g\circ h)$ dengan memeriksa domain.
35. Untuk $f(x)=x-2$, $g(x)=x+1$, hitung $1/(f\circ g)$ dan $(1/f)\circ g$, termasuk domainnya.
36. Temukan $f,g$ sedemikian sehingga $1/(f\circ g)$ tidak sama dengan $f\circ(1/g)$.
37. Beri contoh dua fungsi real yang tidak memenuhi satu pun dari $f=g$, $f<g$, $g<f$ menurut urutan ketat titik demi titik.
38. Tunjukkan bahwa jika $f<g$ dan $h$ meningkat ketat pada seluruh real, maka $h\circ f<h\circ g$.
39. Apakah terdapat fungsi $u$ bernilai real di seluruh real dengan $u(x)^2=3-x^2$? Jelaskan.
40. Untuk persamaan fungsi $t^2u(t)-t=0$ pada seluruh real, tentukan satu solusi. Apakah unik?
41. Apakah persamaan fungsi $(t-3)u(t)+5=0$ dapat dipenuhi untuk setiap real $t$?
42. Untuk $u(t)^2-4u(t)+t^2=0$, tentukan apakah fungsi solusi real ada pada seluruh real. Tentukan domain terbesar yang dapat menerima solusi.

## 12. Evaluasi penguasaan

1. Untuk $f(x)=\sqrt{x-2}$ dan $g(x)=\sqrt{9-x}$, tentukan domain hasil jumlah, hasil kali, dan hasil bagi $f/g$.
2. Untuk $f(x)=(x^2-4)/(x-2)$ dan $g(x)=x-1$ dengan domain alami, tentukan $f\circ g$ dan domainnya. Bandingkan dengan fungsi $x\mapsto x+1$ pada real.
3. Untuk $f(x)=1/(x+4)$, $g(x)=x^2-5$, tentukan $f\circ g$ dan $g\circ f$ beserta domain masing-masing.
4. Susun $K(x)=\sin(2^{x^2})+(2^x)\sin x$ menggunakan $I,S,E,T$, operasi fungsi dan komposisi.
5. Buktikan $f(g+h)=fg+fh$ untuk fungsi real dengan tiga domain yang mungkin berbeda.
6. Jelaskan dengan contoh mengapa cincin semua fungsi real bukan medan. Beri dua fungsi taknol yang hasil kalinya nol.
7. Jika $f,g,h:\mathbb R\to\mathbb R$ dan $f<g$ menurut urutan ketat titik demi titik, buktikan $f\circ h<g\circ h$. Beri contoh yang menunjukkan $h\circ f<h\circ g$ belum tentu benar.
8. Tentukan kondisi agar terdapat fungsi $v$ dengan $v(t)^2+(2t)v(t)+1=0$ untuk setiap $t$ pada suatu domain. Sebutkan domain terbesar yang mungkin.
9. Untuk $a(t)=t^2-1$ dan $b(t)=(t-1)(t+1)(t+3)$, cari seluruh fungsi solusi $u$ dari $a(t)u(t)+b(t)=0$ pada real.
10. Gunakan pembagi nol taknol untuk membuktikan tidak ada himpunan fungsi positif yang membuat seluruh $\mathcal F$ memenuhi trikotomi dan ketertutupan perkalian bilangan real.

## 13. Pembahasan latihan

### A. Operasi nilai dan domain

1. Jumlah $x^2+3x+2$. Di $x=2$, hasil $4+6+2=12$.
2. Selisih $x^2-3x-6$. Di $x=-1$, hasil $1+3-6=-2$.
3. Kembangkan $(x^2-2)(3x+4)$ menjadi $3x^3+4x^2-6x-8$. Pada nol hasilnya $-8$.
4. Penyebut $3x+4$ nol pada $-4/3$; domain $\mathbb R\setminus\{-4/3\}$. Nilai di 2 ialah $(4-2)/(6+4)=1/5$.
5. Kedua akar memerlukan $-5\le x\le7$. Domain jumlah dan hasil kali $[-5,7]$; pembagian melarang $x=7$, sehingga $[-5,7)$.
6. Domain $\mathbb R\setminus\{-2,3\}$. Samakan penyebut: pembilang baru adalah $(x-3)-(x+2)=-5$. Maka $(a-b)(x)=-5/[(x+2)(x-3)]$.

7. Domain masih $\mathbb R\setminus\{-2,3\}$: $b$ tidak pernah nol pada domainnya, tetapi tidak terdefinisi di 3. Rumus sederhana $(x-3)/(x+2)$ secara alami menerima 3, sehingga penggunaan rumus harus menjaga larangan aslinya.
8. Domain $[7,\infty)$, hasil $x-7$. Tidak sama dengan fungsi pada seluruh real karena domain berbeda.
9. $0f$ hanya terdefinisi pada $[7,\infty)$; $C_0:\mathbb R\to\mathbb R$ menerima semua real. Kedua nilai sama jika masukan berada dalam domain pertama.
10. Syarat $x\ge8$ dan $x\le6$ tidak dapat dipenuhi bersama. Domain kosong.
11. Kedua domain $[0,1]$ dan kodomain real. Untuk setiap $x$ di domain, komutativitas bilangan memberi $f(x)+g(x)=g(x)+f(x)$. Jadi kedua fungsi sama.
12. Kedua ruas mempunyai domain $D_f\cap D_g\cap D_h$. Pada setiap titik bersama, $[f(x)g(x)]h(x)=f(x)[g(x)h(x)]$ karena asosiativitas bilangan real.

### B. Komposisi dan struktur

13. $(p\circ q)(x)=2x^2+5$ dan $(q\circ p)(x)=(2x+5)^2$. Keduanya menerima seluruh real.
14. Pada 3, nilai berurutan $23$ dan $121$. Hasil kali fungsi $p(3)q(3)=11\cdot9=99$.
15. Syarat $g(x)+1\ge0$ memberi $2x-6\ge0$. Maka domain $[3,\infty)$.
16. Fungsi luar $g$ menerima semua real. Fungsi dalam $f$ memerlukan $x\ge-1$. Domain $[-1,\infty)$.
17. Larangan $x=-1$. Untuk $x<-1$, pecahan negatif sehingga tidak dapat bernilai sedikitnya 2. Untuk $x>-1$, syarat $6/(x+1)\ge2$ setara dengan $6\ge2x+2$, sehingga $x\le2$. Domain $(-1,2]$.
18. Fungsi dalam $f$ memerlukan $x\ge2$. Hasilnya taknegatif, jadi tidak pernah sama dengan $-1$, masukan terlarang bagi $g$. Domain $[2,\infty)$.
19. Hasil $1/[(x+2)^2-9]$. Larangan $x+2=\pm3$ memberikan $x=1$ atau $x=-5$. Domain $\mathbb R\setminus\{-5,1\}$.
20. Tidak. $g(x)=x^2+8\ge8$, sementara domain $f$ mensyaratkan masukan paling besar 4.
21. $(f\circ h)(x)=\sqrt{x^2}=\lvert x\rvert$ pada seluruh real. Ini bukan identitas pada real: masukan $-2$ menghasilkan 2.
22. $H=T\circ(3S)$. Hasil kali $3S$ memberi $3x^2$ sebelum sinus diterapkan.
23. $H=E\circ T+S\circ E$. Komposisi pertama memberikan $2^{\sin x}$; komposisi kedua memberikan $(2^x)^2$.
24. $(E\circ E)(2)=2^4=16$, $(EE)(2)=4^2=16$. Satu titik persamaan tidak membuktikan seluruh fungsi sama.
25. $(E\circ E)(4)=2^{16}=65\,536$, sedangkan $(EE)(4)=16^2=256$. Jadi kedua fungsi berbeda.
26. Kedua domain memerlukan $x\in D_h$, $h(x)\in D_g$, $g(h(x))\in D_f$. Nilai kedua ruas sama dengan $f(g(h(x)))$ pada setiap titik tersebut; maka asosiatif.
27. Untuk setiap $x\in A$, $(g\circ I_A)(x)=g(x)$ dan $(I_B\circ g)(x)=g(x)$ karena $g(x)\in B$. Tipe kedua komposisi ialah $A\to B$.

### C. Hukum aljabar dan keberadaan solusi

28. Ambil $p=\mathbf1_{[2,4]}$ dan $q=1-p$. Keduanya bernilai 1 di beberapa titik; tidak pernah keduanya bernilai 1 pada masukan yang sama. Jadi $pq=C_0$.
29. Untuk setiap $x\in D$, $a(x)b(x)=a(x)c(x)$. Karena $a(x)\ne0$, pembatalan bilangan real memberikan $b(x)=c(x)$. Kesamaan titik demi titik membuktikan $b=c$.
30. Karena $x^2+5\ge5$, penyebut tidak nol. Kebalikannya $x\mapsto 1/(x^2+5)$ di seluruh real.
31. Tidak di $\mathcal F$, karena $g(7)=0$ tidak mempunyai kebalikan nilai. Pada domain $\mathbb R\setminus\{7\}$, kebalikan perkaliannya $1/(x-7)$.
32. Solusi persamaan bilangan $r(x)[r(x)-1]=0$ adalah 0 atau 1 pada setiap titik. Contoh nonkonstan adalah indikator $\mathbf1_{[0,1]}$.
33. Misalnya $h(u)=u^2$, $f=C_1$, $g=C_4$. Ruas kiri $C_{25}$, kanan $C_{17}$, jadi berbeda.
34. Kedua domain adalah $\{x\in D_h:h(x)\in D_f\cap D_g\}$. Pada domain itu, $[(f-g)\circ h](x)=f(h(x))-g(h(x))$, yaitu nilai ruas kanan.
35. $(f\circ g)(x)=x-1$; kebalikannya $1/(x-1)$, domain $\mathbb R\setminus\{1\}$. Komposisi $(1/f)\circ g$ juga $1/(x-1)$ dengan syarat $g(x)\ne2$, yakni $x\ne1$.
36. Ambil $f(u)=2u$, $g=C_3$. Ekspresi pertama konstan $1/6$; kedua konstan $2/3$. Maka tidak sama.
37. Ambil $f(x)=x+1$, $g(x)=0$. Di $x=0$, $f(x)>g(x)$; di $x=-2$, $f(x)<g(x)$. Ketiganya tidak memenuhi klaim universal.
38. Ambil sembarang $x$. Dari $f(x)<g(x)$ dan definisi meningkat ketat diperoleh $h(f(x))<h(g(x))$. Berlaku pada setiap $x$, sehingga komposisi memiliki ketaksamaan yang dinyatakan.
39. Tidak. Misalnya pada $x=2$, ruas kanan $-1$ tidak mungkin menjadi kuadrat bilangan real. Solusi dapat didefinisikan pada $[-\sqrt3,\sqrt3]$.
40. Jika $t\ne0$, solusi harus $u(t)=1/t$. Pada $t=0$, persamaan menjadi $0=0$ sehingga nilai bebas. Pilih $u(0)=0$, misalnya. Tidak unik.
41. Tidak. Pada $t=3$, persamaan menjadi $5=0$.
42. Melengkapi kuadrat memberi $(u(t)-2)^2=4-t^2$. Solusi hanya tersedia bila $-2\le t\le2$. Tidak ada solusi pada seluruh real. Domain terbesar $[-2,2]$, dengan pilihan $u(t)=2\pm\sqrt{4-t^2}$ pada setiap titik.

## 14. Pembahasan evaluasi

1. Syarat akar memberi $x\ge2$ dan $x\le9$. Domain jumlah serta hasil kali $[2,9]$. Hasil bagi memerlukan penyebut tidak nol, sehingga $[2,9)$.
2. Fungsi dalam $g(x)=x-1$ tidak boleh menghasilkan 2 karena $f$ tidak terdefinisi di situ. Jadi $x\ne3$. Rumus sederhana $(f\circ g)(x)=x+1$ berlaku hanya pada $\mathbb R\setminus\{3\}$. Fungsi linear pada seluruh real memiliki nilai tambahan pada 3.
3. Untuk $f\circ g$, penyebut $g(x)+4=x^2-1$ harus tidak nol: hasil $1/(x^2-1)$, domain $\mathbb R\setminus\{-1,1\}$. Untuk $g\circ f$, rumus $1/(x+4)^2-5$ dan domain $\mathbb R\setminus\{-4\}$.
4. $K=T\circ E\circ S+ET$. Bagian pertama mengkuadratkan masukan, menjalankan eksponensial, lalu sinus. Bagian kedua hasil kali nilai eksponensial dan sinus.
5. Kedua domain adalah $D_f\cap D_g\cap D_h$. Pada setiap titik bersama, $f(x)[g(x)+h(x)]$ sama dengan $f(x)g(x)+f(x)h(x)$ karena distributivitas real. Maka fungsi sama.
6. Misalnya $\mathbf1_{[0,\infty)}$ dan $\mathbf1_{(-\infty,0)}$ bukan fungsi nol, tetapi hasil kalinya identik nol. Akibatnya pembatalan dan adanya kebalikan semua anggota taknol gagal; tidak memenuhi syarat medan.
7. Untuk setiap $x$, karena $h(x)\in\mathbb R$, kita memiliki $f(h(x))<g(h(x))$. Urutan sebaliknya bisa gagal, misalnya $f=C_3$, $g=C_8$, $h(u)=-2u$; hasil komposisi kiri $-6$ dan $-16$ sehingga $-6>-16$.
8. Diskriminan $4t^2-4$ harus taknegatif. Maka domain terbesar $(-\infty,-1]\cup[1,\infty)$. Dengan memilih $v(t)=-t+\sqrt{t^2-1}$ kita memperoleh satu solusi pada domain tersebut.
9. Untuk $t\ne-1,1$, faktorkan $b(t)=a(t)(t+3)$, sehingga $u(t)=-(t+3)$. Pada $t=-1$ dan $t=1$, kedua koefisien nol, sehingga kedua nilai $u$ bebas dan dapat dipilih independen. Ini menjelaskan semua fungsi solusi.
10. Ambil fungsi taknol $p,q$ dengan $pq=C_0$. Trikotomi membuat salah satu dari $p,-p$ positif dan salah satu dari $q,-q$ positif. Hasil kalinya tetap nol. Ketertutupan perkalian positif menyatakan hasil tersebut harus positif, tetapi trikotomi melarang nol positif. Kontradiksi.

## 15. Titik berhenti dan sumber

Berhenti sejenak jika Anda masih memperlakukan $f(x)$, $f$, $ff$, serta $f\circ f$ sebagai notasi yang setara.

Ulangi nomor 5–10 jika syarat domain masih mudah terhapus. Ulangi nomor 13–26 bila urutan evaluasi komposisi masih membingungkan.

Pada bagian C berikutnya, kita akan menelaah kapan suatu fungsi bisa dibalik, bagaimana fungsi yang berbeda dapat menghasilkan keluaran serupa, dan kapan suatu komposisi dapat dibatalkan.

- **R1** Serge Lang, *Basic Mathematics* (1971), §§13.1 dan 14.2, hlm. 315–318, 351–359: operasi titik demi titik dan hukum penyusunan pemetaan. Bagian ini mengambil operasi/identitas/asosiativitas serta syarat kompatibilitas; invers dan iterasi penuh akan ditangani terpisah.
- **R4** Michael Spivak, *Calculus*, edisi keempat (2008), Ch1 hlm. 3–10, latihan 8 hlm. 15; Ch3 hlm. 42–45, latihan 1–5 hlm. 48–49, 9–10 hlm. 50, 21 hlm. 52 dan 28 hlm. 53. Seluruh bab telah dibaca. Bagian B mengaudit operasi, domain, dekomposisi komposisi, kali/kuadrat/nilai kebalikan, idempoten perkalian, pemilihan solusi fungsi linear dan kuadrat, hukum komposisi dan struktur/urutan fungsi. Lagrange, paritas, persamaan fungsional dan invers/iterasi belum dianggap selesai.
- **R7** Courant–Robbins/Stewart, *What Is Mathematics?*, edisi kedua (1996), Bab VI §1 hlm. 273–289 (PDF 298–314): fungsi gabungan dan peran hubungan fungsi, dengan analisis grafik/kurva dan invers dialokasikan pada bab lain.
- Contoh, diagram, latihan dan pembahasan dibuat orisinal untuk Math-Machine. Peta sumber membedakan materi yang telah ditulis dan yang masih harus diselesaikan.

[Kembali ke peta Precalculus](README.md).
