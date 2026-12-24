# Bab 2.3 D — Akar positif, eksponen rasional dan persamaan berpangkat

## 1. Membalik proses perkalian berulang

Pada [Bab 2.3 A](ch02-03-exponents.md), kita melihat pangkat integer positif sebagai perkalian berulang. Pada [Bab 2.3 B](ch02-03b-integer-powers.md), kita menuntut agar hukum pangkat tetap konsisten ketika indeks menjadi nol atau negatif. Pada bagian ini kita bertanya sesuatu yang lain: jika hasil perkalian berulang diketahui, dapatkah kita menentukan bilangan yang diulang?

Bayangkan sebuah kubus yang memiliki volume $216$ satuan kubik. Jika panjang sisinya $r>0$, model volumenya $r^3=216$. Kita mengetahui bahwa $6^3=216$. Tetapi pertanyaannya bukan sekadar mencari bilangan 6 secara kebetulan.

Mengapa tidak ada sisi positif kedua yang juga mempunyai pangkat tiga 216? Apakah setiap bilangan positif, misalnya 17, selalu dapat dipakai sebagai volume kubus dengan panjang sisi positif? Apakah ukuran sisi untuk volume 17 harus sebuah pecahan dari dua integer?

Tiga pertanyaan ini berbeda:

1. **Keberadaan:** apakah ada setidaknya satu bilangan yang memenuhi relasi?
2. **Keunikan:** jika ada, apakah paling banyak satu bilangan pada domain yang ditentukan?
3. **Representasi:** apakah bilangan itu integer, rasional, atau irasional?

Misalnya $x^2=49$ mempunyai dua solusi real, $7$ dan $-7$, tetapi hanya satu solusi positif. Jadi jika kita ingin sebuah tanda akar yang menunjuk tepat satu bilangan, kita harus menyatakan domain dan tanda secara eksplisit. Akar positif akan membuat perluasan pangkat pecahan konsisten.

**Tujuan:** memahami akar orde $n$ sebagai bilangan yang didefinisikan melalui persamaan; membuktikan teorema produk akar dengan keunikan; mendefinisikan pangkat rasional dengan baik, membuktikan POW 1–3 dan turunannya; mengerjakan basis pecahan/desimal, pangkat bertingkat, rasionalitas/irasionalitas; dan memecahkan persamaan berpangkat integer positif/negatif dengan semua kasus tanda yang relevan.

**Kredit utama:** [R1 Serge Lang, Basic Mathematics, 1971, Bab 3 §3 hlm. 70–74](../../REFERENCES.md#r1), sampai sebelum §4. Seluruh bagian termasuk latihan hlm. 74 telah dibaca ulang; hlm. 71–74 diperiksa visual untuk indeks, notasi dan kasus persamaan.

Lang mengasumsikan keberadaan dan keunikan akar positif serta konsistensi hukum pangkat rasional. Kita mempertahankan asumsi keberadaan, membuktikan keunikan dari urutan dan memperlihatkan konstruksi pangkat rasional dari akar yang sudah diasumsikan.

Ini pengembangan orisinal berdasarkan kontrak Lang, bukan klaim bahwa buku tersebut memberi pembuktian konstruksi yang sama. Materi R1 §2 mengenai rasionalisasi dan persamaan radikal lebih lengkap akan diteruskan pada Bab 3.3–3.4; tidak ditutup di sini.

### 1.1 Istilah dan asalnya

| Istilah | Asal leksikal | Definisi atau pekerjaan |
|---|---|---|
| Akar (*root*) | Melalui Inggris dan Skandinavia kuno, kerabat kata yang bermakna akar tumbuhan (H18). | Untuk $a>0$, akar orde $n$ adalah bilangan positif $r$ dengan $r^n=a$. |
| Radikal (*radical*) | Latin akhir *radicalis*, dari *radix*, akar. | Notasi $\sqrt[n]{a}$; pada bab radikal nanti juga ekspresi yang mengandung tanda akar. |
| Radikand (*radicand*) | Latin *radicandum*, bentuk yang menyatakan sesuatu untuk diakarkan. | Bilangan atau ekspresi di bawah tanda akar. Pada $\sqrt[5]{32}$, radikand 32, indeks akar 5. |
| Akar utama (*principal root*) | Principal dari Latin *principalis*, terkait *princeps*, yang terdepan. | Untuk radikand tak negatif, akar yang tak negatif. Tanda akar tunggal menunjuk satu nilai, bukan dua. |
| Pangkat pecahan (*fractional power*) | Fraction berasal dari Latin *fractio*, tindakan memecah. | Pangkat $a^{m/n}$ dengan eksponen rasional; pecahan berada pada indeks, tidak harus pada basis atau nilai akhir. |
| Unik (*unique*) | Latin *unicus* dari *unus*, satu. | Paling banyak satu pada domain yang ditetapkan; keberadaan menyatakan sedikitnya satu. |
| Kelengkapan (*completeness*) | Complete dari Latin *complere*, memenuhi atau melengkapi. | Sifat struktur real yang menjamin adanya batas atas terkecil setiap himpunan real tak kosong yang dibatasi atas. Bukti dasar lanjut ditunda. |
| Paritas (*parity*) | Latin *paritas*, kesamaan (H15). | Klasifikasi integer menjadi genap atau ganjil, yang menentukan tanda hasil pangkat dan jumlah solusi. |

Kredit leksikal [H6](../../REFERENCES.md#h6), [H14](../../REFERENCES.md#h14), [H15](../../REFERENCES.md#h15), [H18](../../REFERENCES.md#h18), [H23](../../REFERENCES.md#h23). Istilah *integer*, *rational*, *irrational*, indeks, eksponen, basis, dan invers telah dijelaskan pada unit terdahulu. Sifat kelengkapan disebut di sini hanya untuk mengenali landasan teori; kita tidak mengandalkan pembuktian yang belum dibangun.

## 2. Akar orde n: definisi, keberadaan dan tanda

### 2.1 Prasyarat: urutan pangkat pada bilangan positif

Ingat [Bab 2.2 B](ch02-02b-order-proofs.md). Jika $0<u<v$, maka untuk setiap integer $n\ge1$, $u^n<v^n$. Mari ulang alasan sebab keunikan akan bergantung padanya. Untuk $n=1$ relasi benar dari hipotesis. Bila $u^k<v^k$ maka perkalian dengan $u>0$ mempertahankan ketaksamaan, sehingga $u^{k+1}<u v^k$.

Karena $v^k>0$ dan $u<v$, $uv^k<v^{k+1}$. Dua ketaksamaan ini menghasilkan $u^{k+1}<v^{k+1}$. Dari langkah awal dan langkah berulang, hasil berlaku untuk setiap $n\ge1$. Ini adalah argumen induktif sederhana; metode induksi sistematis dibangun di 14.1.

Jika satu bilangan nol, $0^n=0$ dan $v^n>0$ untuk $v>0$. Dengan demikian pangkat integer positif juga meningkat ketat pada domain tak negatif. Tetapi tidak benar bahwa operasi kuadrat meningkat di seluruh $\mathbb R$: $-4<-2$, sedangkan $16>4$. Domain adalah bagian dari teorema.

### 2.2 Definisi yang sah

Ambil $a>0$ dan $n$ integer positif. Asumsi real yang kita pakai: terdapat $r>0$ dengan $r^n=a$. Sebagaimana Lang hlm. 71, **keberadaan** ini belum dibuktikan dari teori real kita. Untuk kasus tertentu seperti $a=125,n=3$ kita dapat secara langsung menunjukkan $r=5$; untuk semua $a>0$ sekaligus kita membutuhkan sifat real lebih mendalam.

**Keunikan dapat dibuktikan sekarang.** Misalkan dua bilangan positif $r,s$ sama-sama memenuhi $r^n=s^n=a$. Jika $r<s$, ketaksamaan pangkat dari §2.1 memberi $r^n<s^n$, kontradiksi. Jika $s<r$, kontradiksi serupa. Karena bilangan real memiliki urutan total, satu-satunya pilihan $r=s$. Maka kita boleh memperkenalkan simbol $\sqrt[n]{a}$ yang menunjuk **tepat satu** bilangan tersebut.

```math
r=\sqrt[n]{a}\quad\Longleftrightarrow\quad r>0\ \text{dan}\ r^n=a\qquad(a>0,\ n\in\mathbb Z,\ n\ge1).
```

Untuk $a=0$ kita juga mendefinisikan $\sqrt[n]{0}=0$ karena nol satu-satunya bilangan tak negatif yang pangkatnya nol. Khusus $n=1$, $\sqrt[1]{a}=a$ pada domain tak negatif. Khusus $n=2$, $\sqrt{a}$ berarti $\sqrt[2]{a}$.

Contoh: $\sqrt[4]{625}=5$ sebab $5^4=625$ dan $5>0$. Tidak perlu menuliskan $\pm5$ sebagai nilai tanda akar. Jika soal menghendaki semua $t$ dengan $t^4=625$, jawabannya baru $t=5$ atau $t=-5$. Kedua nilai memenuhi persamaan, tetapi hanya yang positif memenuhi definisi akar positif.

### 2.3 Radikand negatif dan indeks

Jika $n$ genap, setiap $r\in\mathbb R$ mempunyai $r^n\ge0$, baik ia negatif, nol, maupun positif. Maka $\sqrt[4]{-16}$ tidak mempunyai nilai real. Jika $n$ ganjil, kita dapat mendefinisikan akar real dari $a<0$ sebagai $-\sqrt[n]{|a|}$; pangkat ganjil mempertahankan tanda negatif, sehingga bilangan ini memenuhi relasi. Keunikannya mengikuti dari fakta bahwa solusi harus negatif dan nilai mutlaknya harus akar positif unik.

Contoh $\sqrt[3]{-343}=-7$ sebab $(-7)^3=-343$. $\sqrt[3]{0}=0$. Tidak ada dua solusi real berbeda karena fungsi pangkat ganjil juga meningkat ketat pada seluruh garis real: pada kedua bilangan negatif, ambil nilai mutlak, bandingkan pangkat positif, lalu balik tanda; pada pasangan berlainan tanda, tanda hasil sudah menentukan urutan. Bahasan formal fungsi akan datang pada 12.1; di sini cukup pahami operasi dan perbandingannya.

Indeks $n$ pada akar harus integer positif. Simbol akar indeks nol tidak menjadi operasi sah hanya karena pangkat nol sudah dikenal: $r^0=1$ bagi nonnol tidak memberi invers yang unik, dan tak ada $r$ yang membuat $r^0=2$. Notasi "akar indeks negatif" bukan bagian definisi ini. Untuk membalik akar positif kita menggunakan invers perkalian, bukan indeks akar negatif.

Kredit: R1 Bab 3 §3 hlm. 70–71; keberadaan akar positif diasumsikan, keunikan dan ekstensi tanda dibuktikan dengan aturan urutan, tanda dan pangkat integer.

## 3. Teorema akar: identifikasi melalui pangkat

### 3.1 Produk dua akar positif

**Teorema.** Untuk $a,b>0$ dan integer $n\ge1$,

```math
\sqrt[n]{ab}=\sqrt[n]{a}\sqrt[n]{b}.
```

Untuk membuktikan kesamaan dua akar kita tidak perlu mengalikan digit desimal irasional. Tetapkan $r=\sqrt[n]{a}$, $s=\sqrt[n]{b}$. Dari definisi $r>0$, $s>0$, $r^n=a$, $s^n=b$. Hukum pangkat produk integer memberi $(rs)^n=r^ns^n=ab$. Produk $rs$ positif. Dengan demikian $rs$ memenuhi dua persyaratan untuk menjadi akar positif orde $n$ dari $ab$. Keunikan memberi $rs=\sqrt[n]{ab}$. Selesai.

Perhatikan bentuk pembuktian: kita tidak mengasumsikan hukum produk akar untuk membuktikannya. Kita memakai hukum **pangkat integer** yang sudah ada, menguji pangkat kandidat, dan memakai keunikan. Ini adalah metode identifikasi yang berguna berulang kali.

Contoh $\sqrt[3]{8\cdot125}=\sqrt[3]{8}\sqrt[3]{125}=2\cdot5=10$. Uji $10^3=1000$. Contoh yang memberi radikal sederhana $\sqrt[5]{32\cdot7}=2\sqrt[5]{7}$. Tidak perlu menebak digit $\sqrt[5]{7}$.

Jika satu faktor nol dan faktor lain tak negatif, kedua ruas nol, sehingga hukum dapat diperluas ke $a,b\ge0$. Untuk dua faktor negatif dengan indeks genap, ruas kiri mungkin terdefinisi sedangkan ruas kanan tidak; misalnya $\sqrt{(-4)(-9)}=6$, tetapi $\sqrt{-4}\sqrt{-9}$ tidak berada dalam real. Karena itu jangan mengutip teorema tanpa menyebut domain.

### 3.2 Hasil bagi dan akar dari pangkat

Jika $a,b>0$, $r=\sqrt[n]{a}$, $s=\sqrt[n]{b}$, maka $s\ne0$. Hukum pangkat hasil bagi memberi $(r/s)^n=r^n/s^n=a/b$. Karena $r/s>0$ maka ia adalah akar positif unik dari $a/b$:

```math
\sqrt[n]{a/b}=\frac{\sqrt[n]{a}}{\sqrt[n]{b}}.
```

Untuk $a=0$ dan $b>0$, kedua ruas nol. Penyebut nol tetap tidak diizinkan. Misalnya $\sqrt[3]{343/1000}=7/10$. Uji balik $(7/10)^3=343/1000$.

Untuk $t\ge0$, $t^n\ge0$ dan $t$ sendiri kandidat akar, jadi $\sqrt[n]{t^n}=t$. Untuk $t<0$:

- bila $n$ genap, $t^n=|t|^n$, sehingga $\sqrt[n]{t^n}=|t|$;
- bila $n$ ganjil, akar bertanda negatif didefinisikan di §2.3 dan $\sqrt[n]{t^n}=t$.

Jadi $\sqrt{y^2}=|y|$, bukan selalu $y$. Misal $y=-12$, kiri $\sqrt{144}=12$, bukan $-12$.

### 3.3 Noncontoh: distribusi atas jumlah

Pertimbangkan $\sqrt{9+16}$ dan $\sqrt9+\sqrt{16}$. Yang pertama 5, yang kedua 7. Teorema akar menyangkut **produk**, bukan jumlah. Mengapa kandidat $r+s$ tidak bekerja? Kuadrat $(r+s)^2=r^2+2rs+s^2$, bukan $r^2+s^2$. Bahkan untuk $r,s>0$, suku tambahan $2rs>0$. Inilah struktur aljabar yang menjelaskan kegagalan, bukan hanya larangan hafalan.

**Kredit:** teorema produk akar R1 hlm. 71; bukti hasil bagi, ekstensi nol, perbedaan tanda dan kontra-contoh merupakan pengembangan dengan hukum pangkat dan keunikan.

## 4. Pangkat rasional: makna yang dipaksa oleh konsistensi

### 4.1 Apa yang sebenarnya hendak didefinisikan?

Lang di hlm. 71 menyatakan tiga hukum konsistensi untuk $a,b>0$ dan $x,y\in\mathbb Q$:

```math
\begin{array}{ll}
\text{POW 1:}&a^{x+y}=a^x a^y,\\
\text{POW 2:}&(a^x)^y=a^{xy},\\
\text{POW 3:}&(ab)^x=a^x b^x.
\end{array}
```

Ia mengambil keberadaan sistem pangkat rasional positif yang mematuhi hukum itu sebagai asumsi, bersama kesesuaian dengan pangkat positif integer dan akar positif. Kita dapat terlebih dahulu memakai kontrak tersebut untuk menunjukkan bahwa definisi yang mungkin ternyata tidak bebas dipilih. Kemudian kita konstruksi definisi dan buktikan ketiga hukum dari keberadaan akar.

Jika kita menghendaki POW 1, $a^1=a^{0+1}=a^0a^1$; pembagian dengan $a>0$ menghasilkan $a^0=1$. Untuk $x>0$ rasional, POW 1 menuntut $a^x a^{-x}=a^{x-x}=a^0=1$. Karena $a^x>0$, ia nonnol, sehingga satu-satunya pilihan $a^{-x}=1/a^x$.

Untuk $m,n$ integer positif, POW 2 menuntut $(a^m)^{1/n}=a^{m/n}$, dan juga $(a^{1/n})^m=a^{m/n}$. Jadi kedua cara mengambil akar dan pangkat harus memberi hasil sama. Ini menjawab pertanyaan *mengapa* definisi berikut alamiah, tetapi belum membuktikan ada sistem seperti itu. Sekarang lakukan konstruksi tersebut.

### 4.2 Definisi dari akar

Untuk $a>0$, tulis suatu bilangan rasional $q=m/n$ dengan $m\in\mathbb Z$, $n\in\mathbb Z$, $n>0$. Definisikan

```math
a^q=(\sqrt[n]{a})^m.
```

Akar positif dijamin oleh asumsi §2.2, dan pangkat integer $m$ telah didefinisikan, termasuk nol dan negatif. Jadi nilai ini selalu positif dan terdefinisi. Jika $m>0$, artinya pangkat ke-$m$ dari akar orde $n$; jika $m=0$, hasil 1; jika $m<0$, artinya invers pangkat positif dari akar.

**Cara menggunakan definisi:** $\displaystyle 216^{2/3}=(\sqrt[3]{216})^2=6^2=36$. Jangan membaca $216^{2/3}$ sebagai $216^2/3$. Eksponen pecahan adalah satu indeks; garis pecahan pada indeks bukan operasi pembagian hasil pangkat dengan 3. Contoh lainnya $32^{-2/5}=1/(32^{2/5})=1/4$.

Pemeriksaan karakteristik: bila $z=a^{m/n}$, maka $z>0$ dan $z^n=((\sqrt[n]{a})^m)^n=(\sqrt[n]{a})^{mn}=a^m$ dengan hukum pangkat integer. Bahkan apabila $m$ negatif, semua basis di sini positif sehingga hukum integer berlaku. Maka

```math
a^{m/n}=\sqrt[n]{a^m}=(\sqrt[n]{a})^m.
```

Kita bisa memilih rute akar dulu untuk menghindari angka besar. Kedua rute hanya berlaku tanpa batas tambahan pada basis positif.

### 4.3 Apakah pecahan yang setara memberi nilai yang sama?

Jika $3/4=6/8$, kita harus membuktikan $a^{3/4}=a^{6/8}$, bukan mengasumsikan karena keduanya sama secara notasi. Ini persoalan **terdefinisi dengan baik** (*well-defined*, H15): representasi berbeda dari bilangan yang sama tidak boleh mengubah hasil.

Ambil $m/n=p/q$, dengan $m,p$ integer, $n,q>0$. Tetapkan $r=(\sqrt[n]{a})^m$ dan $s=(\sqrt[q]{a})^p$. Keduanya positif, dan $r^n=a^m$, $s^q=a^p$. Pangkatkan masing-masing ke $nq$:

```math
r^{nq}=(r^n)^q=a^{mq},\qquad
s^{nq}=(s^q)^n=a^{pn}.
```

Kesetaraan pecahan memberi $mq=pn$. Maka $r^{nq}=s^{nq}$. Oleh keunikan akar positif orde $nq$, $r=s$. Definisi tidak bergantung pada pemilihan pembilang dan penyebut, termasuk bila pembilang nol atau negatif.

Untuk $q$ integer, ambil penyebut 1: $a^{q}=(\sqrt[1]{a})^q$ adalah pangkat integer lama. Untuk $q=1/n$, definisi bertepatan dengan akar positif. Tidak ada konflik dengan bab sebelumnya.

Kredit: R1 hlm. 71–72, kontrak POW dan derivasi $a^0,a^{-x},a^{m/n}$. Bukti konstruksi dan ketidakbergantungan representasi pecahan di atas dikembangkan dari asumsi akar dan hukum integer.

## 5. Membuktikan hukum POW tanpa penalaran melingkar

Dalam seluruh bagian ini $a,b>0$, $x,y$ rasional. Kita hanya menggunakan definisi §4.2 dan keunikan akar positif, bukan mengasumsikan hukum yang sedang dibuktikan.

### 5.1 POW 1 — penjumlahan indeks

Tuliskan $x=m/n$ dan $y=p/q$, dengan $n,q>0$. Pakai penyebut bersama $N=nq$, maka $x=M/N$, $y=P/N$ dengan $M=mq$, $P=pn$. Dari §4.3, mengganti representasi rasional tidak mengubah pangkat. Definisikan $u=\sqrt[N]{a}$. Lalu

```math
a^x a^y=u^M u^P=u^{M+P}=a^{(M+P)/N}=a^{x+y}.
```

Langkah tengah menggunakan hukum produk pangkat **integer** yang telah dibuktikan pada Bab 2.3 B. Berlaku juga bila $M,P$ negatif, sebab $u>0$. Jika $x$ dan $y$ saling berlawanan, hasil perkalian 1. Misalnya $a^{11/6}a^{-1/3}=a^{9/6}=a^{3/2}$, dengan $a>0$.

**Turunan:** pembagian sama basis $a^x/a^y=a^xa^{-y}=a^{x-y}$. Invers berlaku karena $a^y>0$.

### 5.2 POW 2 — pangkat dari pangkat

Tuliskan $x=m/n$ dan $y=p/q$, kedua penyebut positif. Tetapkan $r=a^{m/n}>0$, sehingga $r^n=a^m$. Kandidat kiri adalah $L=r^{p/q}>0$, sehingga $L^q=r^p$. Maka

```math
L^{nq}=(L^q)^n=(r^p)^n=(r^n)^p=(a^m)^p=a^{mp}.
```

Perhatikan bahwa setelah menaikkan ke $q$, semua pangkat yang kita gunakan adalah integer. Dari definisi, kandidat kanan $R=a^{mp/(nq)}$ juga positif dan memenuhi $R^{nq}=a^{mp}$. Keunikan akar positif orde $nq$ memberi $L=R$. Jadi

```math
(a^x)^y=a^{xy}.
```

Contoh $(\sqrt[3]{5})^{7/4}=(5^{1/3})^{7/4}=5^{7/12}$. Tidak muncul $5^{1/3+7/4}$, karena kita mengambil pangkat dari **hasil pangkat**, bukan mengalikan dua pangkat dari 5.

### 5.3 POW 3 — pangkat dari produk

Ambil $x=m/n$. Tetapkan $u=a^x$ dan $v=b^x$. Dari definisi $u^n=a^m$, $v^n=b^m$. Maka

```math
(uv)^n=u^n v^n=a^m b^m=(ab)^m.
```

Produk $uv>0$. Definisi dan keunikan akar positif orde $n$ mengatakan $\sqrt[n]{(ab)^m}=(ab)^x$. Jadi $uv=(ab)^x$. Sekali lagi, hukum untuk pangkat integer menjadi landasan, bukan hukum rasional yang sedang dibuktikan.

**Turunan — hasil bagi:** karena $a/b=a\cdot b^{-1}>0$,

```math
(a/b)^x=a^x(b^{-1})^x=a^xb^{-x}=\frac{a^x}{b^x}.
```

Langkah pangkat negatif sah oleh POW 1 dan langkah $(b^{-1})^x=b^{-x}$ oleh POW 2. Hukum ini juga memasukkan hasil teorema akar hasil bagi sebagai kasus $x=1/n$.

### 5.4 Syarat yang tidak boleh dihapus

Rangkaian bukti sebelumnya selalu memakai $a>0$. Untuk bilangan negatif, sebagian akar real orde ganjil memang terdefinisi, tetapi tidak ada hukum POW 2 menyeluruh yang aman dipakai dengan semua eksponen rasional. Misalnya $( (-5)^2 )^{1/2}=\sqrt{25}=5$ sedangkan $(-5)^{2\cdot(1/2)}=(-5)^1=-5$. Kedua ruas terdefinisi, tetapi berbeda. Jadi memperluas POW 2 ke semua basis hanya karena beberapa contoh berhasil adalah salah.

Dalam bab ini, $a^{m/n}$ dengan indeks bukan integer digunakan pada $a>0$. Untuk $a=0$ kita dapat mendefinisikan $0^q=0$ bila $q>0$ rasional; aturan nol dengan indeks negatif atau nol tetap tidak didefinisikan.

Untuk radikal berbasis negatif orde ganjil, gunakan tanda akar sebagaimana §2.3. Kita tidak akan memanipulasi ekspresi $(-5)^{2/3}$ melintasi berbagai representasi indeks tanpa menentukan konvensi tambahan; akar kubik dan kuadratnya tetap dapat dihitung secara eksplisit. Saat menilai $t^n$ untuk integer $n$, domain yang sesuai dengan pangkat integer tetap berlaku.

Kredit: R1 Bab 3 §3 hlm. 71–73, tiga kondisi POW, contoh komposisi dan basis pecahan. Pembuktian masing-masing hukum dalam bab ini merupakan perluasan dari keunikan dan pangkat integer, bersyarat pada keberadaan akar positif.

## 6. Memilih prosedur menghitung

### 6.1 Basis integer dan pangkat dari akar

Untuk $243^{4/5}$, kenali $243=3^5$. POW 2 memberi $(3^5)^{4/5}=3^4=81$. Atau gunakan akar kelima dari 243 adalah 3, kemudian pangkat empat. Untuk $1^{7/9}$, akar orde 9 dari 1 adalah 1, maka $1^q=1$ untuk semua $q$ rasional. Bahkan eksponen negatif tidak mengubah nilai 1.

Jika basis sudah dalam bentuk akar, ubah akar menjadi eksponen $1/n$ dan gabungkan menurut POW 2. Contoh $(\sqrt[4]{11})^8=11^{8/4}=121$. Sebaliknya $(\sqrt3)^5=3^{5/2}=3^2\sqrt3=9\sqrt3$ bukan integer. Jangan langsung mengganti nilai akar yang belum diketahui dengan desimal; bentuk eksak sering lebih sederhana.

Jika $a=16$ dan $q=-3/4$, akar keempat terlebih dahulu: $16^{-3/4}=2^{-3}=1/8$. Penyebut pada indeks tidak langsung menjadi penyebut hasil; tanda negatiflah yang mengambil kebalikan.

### 6.2 Basis pecahan atau desimal

Untuk $\left(\frac{64}{125}\right)^{2/3}$, gunakan hasil bagi atau akar dulu:

```math
\begin{aligned}
\left(\frac{64}{125}\right)^{2/3}
&=\left(\frac{\sqrt[3]{64}}{\sqrt[3]{125}}\right)^2\\
&=\left(\frac45\right)^2=\frac{16}{25}.
\end{aligned}
```

Contoh basis kurang dari 1 dengan indeks negatif: $(9/100)^{-1/2}=1/\sqrt{9/100}=10/3$, justru lebih besar dari satu. Untuk desimal, ubah dulu dengan tepat menjadi pecahan. Karena $0.008=8/1000=(2/10)^3$, maka $(0.008)^{2/3}=(2/10)^2=0.04$. Contoh lain $(2.56)^{1/2}=(256/100)^{1/2}=16/10=1.6$.

Jangan mengira akar desimal selalu hanya menggeser titik satu tempat. $(0.02)^{1/2}$ tidak bernilai $0.2$ karena $0.2^2=0.04$. Bentuk eksaknya $\sqrt2/10$. Kita dapat membuat pendekatan desimal kemudian, tetapi akar irasional tidak dapat ditulis persis sebagai desimal berhingga.

### 6.3 Banyak basis, bentuk 2^k 3^m a^r b^s

Hukum pangkat integer bagian sebelumnya dapat menghimpun faktor dengan basis prima dan basis simbolis. Misalkan $a,b\ne0$. Kita ingin menulis

```math
\frac{72a^{-3}b^4}{16a^2b^{-1}}
```

sebagai hasil kali $2^k3^m a^r b^s$ dengan keempat indeks integer. Kenali $72=2^3 3^2$, $16=2^4$; per basis, kurangi indeks pembilang dengan penyebut. Maka $k=3-4=-1$, $m=2-0=2$, $r=-3-2=-5$, $s=4-(-1)=5$. Jawabannya $2^{-1}3^2a^{-5}b^5$. Uji dengan menulis balik: $2^{-1}3^2=9/2=72/16$, $a^{-5}=1/a^5$, dan faktor $b^5$ tepat.

Konvensi soal ini meminta **indeks integer**, jadi indeks negatif diperbolehkan, tidak perlu memindahkan ke garis penyebut kecuali diminta. Untuk produk yang memiliki suku jumlah di dalam kurung, jangan memecahnya seolah produk. Contoh $2^3(a+b)^4$ bukan $2^3a^4b^4$.

Bila basis simbolis didefinisikan nonnol dari awal, semua lawan indeks integer sah bahkan jika basis negatif. Berbeda bila indeks pecahan digunakan: barulah kontrak basis positif perlu dinyatakan. Keterampilan memisahkan faktor bukan alasan memperluas domain yang tidak sah.

Kredit: R1 hlm. 73–74, seluruh keluarga latihan bentuk basis, pangkat berlapis, integer, pecahan/desimal. Contoh latihan ditulis sendiri.

## 7. Apakah hasil pangkat termasuk rasional?

### 7.1 Fakta dasar tentang akar irasional

Bilangan rasional adalah hasil bagi dua integer dengan penyebut nonnol. Integer adalah subhimpunannya ($z=z/1$), namun rasional tidak harus integer. Bilangan real yang bukan rasional disebut irasional. Dari Bab 0.3 kita tahu ada akar real yang tidak rasional. Kita ulang argumen untuk akar prima sehingga dapat menggunakannya sebagai alat bukti.

Misalkan $\sqrt{p}=u/v$ untuk $p$ bilangan prima positif, $u,v$ integer positif dengan FPB 1. Maka $u^2=pv^2$. Karena $p$ prima membagi $u^2$, $p$ membagi $u$. Tulis $u=pk$ dengan $k$ integer. Substitusi memberi $p^2k^2=pv^2$, sehingga $pk^2=v^2$.

Maka $p$ juga membagi $v$. Ini bertentangan dengan FPB 1, sebab pecahan semula dipilih dalam bentuk sederhana. Dengan demikian $\sqrt p$ irasional. Kita menggunakan fakta pembagian prima atas produk dari teori faktor di Bab 0.2; ia bukan klaim berdasarkan banyaknya digit kalkulator.

### 7.2 Pangkat genap dan ganjil suatu akar

Untuk eksponen integer $k$, dengan $p$ prima:

- Jika $k=2h$, $(\sqrt p)^k=p^h$, rasional. Untuk $h\ge0$ nilainya integer; bila $h<0$ nilainya pecahan kebalikan yang bukan integer.
- Jika $k=2h+1$, $(\sqrt p)^k=p^h\sqrt p$. Faktor $p^h$ rasional dan nonnol. Jika hasil rasional, membaginya dengan $p^h$ akan membuat $\sqrt p$ rasional, kontradiksi. Jadi hasil irasional, termasuk bila $k$ ganjil negatif.

Contoh $(\sqrt7)^6=7^3=343$ integer. $(\sqrt7)^5=49\sqrt7$ irasional, jadi tidak mungkin integer. $(\sqrt7)^{-5}=7^{-3}\sqrt7=\sqrt7/343$, juga irasional. Cara kedua menyatakan $1/(49\sqrt7)$; kedua bentuk ekuivalen, tetapi cara pertama berguna untuk menampakkan alasan irasionalitas.

Penting: invers dari **setiap** real nonnol adalah real; invers dari rasional nonnol tetap rasional. Jika $t$ irasional dan nonnol tetapi $1/t$ rasional, maka $t=1/(1/t)$ rasional, kontradiksi. Maka invers irasional nonnol adalah irasional. Namun produk dua irasional tidak otomatis irasional, karena $\sqrt7\sqrt7=7$.

### 7.3 Kriteria akar dan pangkat rasional integer

Kita dapat memperluas penalaran dengan faktorisasi prima yang unik. Misal $A>0$ integer, dengan $A=p_1^{e_1}\cdots p_j^{e_j}$ dan $e_i$ integer positif. Untuk $A=1$ produk kosong dianggap 1. Jika $r=m/n$ dalam bentuk sederhana, $n>0$, maka $A^r$ rasional tepat jika setiap $e_i m$ habis dibagi $n$ (ekuivalen, setiap $e_i$ habis dibagi $n$ karena FPB $m,n=1$). Bukti ringkas:

Jika $A^r=u/v>0$ dengan $u,v$ integer positif, FPB 1, maka $(u/v)^n=A^m$. Dalam faktorisasi prima rasio tersebut, setiap indeks prima pada ruas kiri merupakan kelipatan $n$, baik indeks itu positif maupun negatif.

Ruas kanan memiliki indeks $e_i m$ untuk prima-prima $A$, nol untuk prima yang lain. Keunikan faktorisasi prima integer (setelah menyingkirkan penyebut) menuntut indeks sama. Jadi $n\mid e_i m$. Karena FPB $m,n=1$, $n\mid e_i$.

Sebaliknya, bila semua $n\mid e_i$, tulis $e_i=n d_i$. Maka $A=(\prod_i p_i^{d_i})^n$; akar orde $n$ adalah integer $\prod_i p_i^{d_i}$, dan pangkat integer $m$ darinya rasional. Ini bukti perlu dan cukup, berdasarkan teori bilangan yang sudah dibangun.

Contoh $144^{1/2}=12$ karena $144=2^4 3^2$. Namun $144^{1/3}$ irasional karena 4 dan 2 bukan kelipatan 3. $72^{3/2}$ irasional karena $72=2^3 3^2$ dan indeks 3 pada 2 ganjil. Untuk $A=1$, $1^r=1$ bagi seluruh rasional $r$ tanpa perlu mengecek faktor prima.

Catatan: membuktikan suatu angka tidak integer tidak otomatis membuktikan ia irasional ($3/2$ kontra-contoh). Kriteria ini hanya untuk pangkat rasional dengan basis integer positif, bukan otomatis untuk semua bilangan real.

Kredit: R1 hlm. 74 latihan 2–6, yang menilai integer, rasionalitas dan invers pangkat akar; argumen umum dengan prima dikembangkan dari teori faktor dan akar.

## 8. Persamaan berpangkat: jangan kehilangan solusi negatif

### 8.1 Persamaan dasar t^n=c

Jika $n$ integer positif, $c$ real, kita dapat mengklasifikasikan solusi $t^n=c$.

| Kondisi | Himpunan solusi real |
|---|---|
| $n$ ganjil, $c>0$ | $\{\sqrt[n]{c}\}$ |
| $n$ ganjil, $c<0$ | $\{-\sqrt[n]{-c}\}$ |
| $n$ ganjil atau genap, $c=0$ | $\{0\}$ |
| $n$ genap, $c>0$ | $\{-\sqrt[n]{c},\sqrt[n]{c}\}$ |
| $n$ genap, $c<0$ | $\varnothing$ |

Kebenaran tabel berasal dari sifat tanda dan keunikan akar positif. Untuk pangkat genap, setiap solusi harus memenuhi $|t|=\sqrt[n]{c}$, maka dua kemungkinan tanda muncul bila $c>0$. Untuk $c=0$ kedua tanda berimpit jadi satu. Tanda $\pm$ merupakan singkatan daftar dua kemungkinan di sebuah persamaan, bukan nilai tanda akar.

Misal $(x-4)^3=11$. Substitusikan $t=x-4$. Pangkat ganjil dengan ruas kanan positif: $t=\sqrt[3]{11}$, sehingga $x=4+\sqrt[3]{11}$. Ini solusi eksak walaupun bukan desimal berhingga. Uji substitusi: $(4+\sqrt[3]{11}-4)^3=11$.

Contoh genap: $(x+6)^2=49$. $t=x+6=\pm7$, maka $x=1$ atau $x=-13$. Jika hanya mengambil $t=7$, kita kehilangan satu solusi yang sah. Jika ruas kanan $-49$, tidak ada solusi real. Jika $(x+6)^2=0$, satu-satunya solusi $x=-6$.

Untuk $(Ax+B)^n=c$ dengan $A\ne0$, tentukan dahulu semua nilai $t=Ax+B$ dari tabel dan selesaikan $x=(t-B)/A$. Bila $A=0$, tidak dibagi dengan nol: ekspresi menjadi konstan $B^n$. Semua $x$ real menjadi solusi jika konstanta terdefinisi dan sama dengan $c$, atau tidak ada solusi jika persamaan salah/tidak terdefinisi. Ini adalah kasus degenerat yang tidak boleh hilang sewaktu menyederhanakan.

### 8.2 Persamaan dengan indeks negatif

Misalkan $k$ integer positif dan $t^{-k}=c$. Domain asli adalah $t\ne0$. Karena $t^{-k}=1/t^k$, ia tidak pernah nol untuk setiap $t$ dalam domain. Jika $c=0$, tidak ada solusi. Jika $c\ne0$, kita boleh mengambil invers pada kedua ruas:

```math
t^{-k}=c\quad\Longleftrightarrow\quad t^k=1/c,\qquad t\ne0,\ c\ne0.
```

Setelah itu gunakan tabel §8.1. Perhatikan $1/c$ mempunyai tanda yang sama dengan $c$, sehingga genap dengan $c<0$ tidak punya solusi. Ganjil dengan $c<0$ punya solusi negatif. Hasil untuk $c\ne0$ tidak akan memberi $t=0$ karena $1/c\ne0$, namun tetap periksa domain asli.

Contoh $(x-7)^{-2}=16$. Syarat $x\ne7$. Ubah ke $(x-7)^2=1/16$, sehingga $x-7=\pm1/4$. Dua solusi $x=29/4$ dan $x=27/4$. Uji: pada kedua kasus kuadrat basis $1/16$, kebalikannya 16.

Contoh $(3x+2)^{-3}=-8$. Domain $x\ne-2/3$. Setelah dibalik, $(3x+2)^3=-1/8$. Pangkat ganjil menghasilkan $3x+2=-1/2$. Maka $3x=-5/2$ dan $x=-5/6$. Substitusi $3(-5/6)+2=-1/2\ne0$, pangkat negatif tiga memiliki nilai $1/(-1/8)=-8$.

Contoh $(2x-1)^{-4}=81$. Balik: $(2x-1)^4=1/81=(1/3)^4$. Maka $2x-1=\pm1/3$. Solusi $2/3$ dan $1/3$, keduanya bukan $1/2$ sehingga terdefinisi.

Contoh tidak mungkin: $(x+2)^{-2}=-3$ karena kuadrat nonnol positif dan inversnya positif. $(x+2)^{-3}=0$ juga tidak mungkin, meski pangkat ganjil dapat memiliki nilai negatif. Bentuk $(x+2)^0=1$ memiliki semua real kecuali $-2$; jika ruas kanan bukan 1, solusi kosong. Tiga keadaan berbeda: negatif, nol, positif.

### 8.3 Cara memeriksa setiap solusi

Sebelum mengubah persamaan, tuliskan domain asli. Sesudah menghitung, lakukan tiga cek:

1. Apakah basis untuk pangkat negatif atau nol nonnol?
2. Apakah semua tanda dihasilkan sesuai paritas?
3. Jika solusi disubstitusi ke **persamaan asli**, benarkah kesetaraan itu?

Contoh seorang siswa menyelesaikan $(2x+5)^4=16$ dengan mengambil akar keempat, menulis $2x+5=2$, lalu selesai. Langkah akar membuat $\sqrt[4]{(2x+5)^4}=|2x+5|$ sehingga yang benar $|2x+5|=2$. Kasus $2x+5=-2$ juga perlu. Hasil $x=-3/2$ atau $-7/2$. Uji basis 2 dan -2, keduanya berpangkat empat menjadi 16.

Kredit: R1 Bab 3 §3 hlm. 74, seluruh tipe latihan persamaan, termasuk pangkat positif/negatif, kuadrat/kubik/orde empat, ruas kanan bukan pangkat integer sempurna dan peringatan tanda; perluasan seluruh kasus $c\le0$, eksponen nol, koefisien nol dan pemeriksaan domain adalah pengembangan dari teori.

## 9. Jembatan menuju real yang lengkap

Pangkat rasional menyelesaikan masalah bila indeks merupakan hasil bagi dua integer. Bagaimana jika indeks adalah $\sqrt3$? Kita telah membuktikan bahwa $\sqrt3$ tidak rasional. Maka tidak ada pasangan $m,n$ integer dengan penyebut nonnol yang menyatakannya. Definisi §4.2 tidak mencukupi untuk memberi makna $5^{\sqrt3}$.

Ada ide: pilih rasional yang mendekati $\sqrt3$ (misalnya 1.7, 1.73, 1.732, dan seterusnya) lalu lihat pangkat 5 yang berasosiasi dengan nilai-nilai tersebut. Namun untuk menjadikan ide ini sebagai **definisi**, kita harus membuktikan ada nilai limit yang unik, tidak bergantung pada pendekatan yang dipilih, serta konsisten dengan hukum pangkat.

Contoh digit bukan bukti keberadaan limit. Lang hlm. 73 menyatakan bahwa perluasan ke eksponen irasional yang konsisten dapat dilakukan, tetapi menunda pengembangan sistematis. Kita juga menundanya hingga fungsi eksponensial, limit, dan struktur real.

Mengapa kita menggunakan bilangan real, bukan hanya rasional? Bilangan rasional sudah memiliki aturan tambah, kali, invers nonnol, dan urutan. Namun $2$ rasional sementara persamaan $r^2=2$ tidak memiliki solusi rasional. Dalam real, kita mengakui adanya $\sqrt2$. Jadi aturan field dan urutan saja tidak cukup untuk menyimpulkan setiap akar yang intuitif harus ada.

Salah satu cara lebih formal untuk membedakan real dari rasional adalah **kelengkapan**. Sebuah himpunan tak kosong yang dibatasi di atas memiliki batas atas terkecil dalam real. Ini bukan sekadar mengatakan himpunan memiliki maksimum.

Sebagai contoh, bilangan real $t$ dengan $0\le t<1$ tidak memiliki anggota maksimum, sebab antara setiap $t<1$ dan 1 ada rata-rata yang lebih besar namun masih di bawah 1; tetapi 1 adalah batas atas terkecil. Untuk rasional, himpunan bilangan nonnegatif rasional yang kuadratnya kurang dari 2 dibatasi atas, dan dalam real batas atas terkecilnya adalah $\sqrt2$.

Kita belum membuktikan karakterisasi tersebut dari awal; tujuannya memperlihatkan perbedaan gagasan kelengkapan dan keberadaan maksimum.

Dalam bab ini hanya keberadaan akar positif digunakan sebagai landasan yang dinyatakan terang. Keunikan, hukum produk akar, konstruksi pangkat rasional, POW 1–3 dan semua deduksi selanjutnya telah diturunkan dari landasan tersebut. Mengetahui apa yang dibuktikan dan apa yang diasumsikan adalah bagian dari kedewasaan matematis.

Kredit: R1 hlm. 73, diskusi eksponen irasional, perbedaan real dan rasional serta penundaan pembuktian konsekuensi kelengkapan. Istilah batas atas terkecil diberikan sebagai pengantar; pembuktian menyeluruh menyusul pada analisis real/kalkulus.
## 10. Latihan bertingkat

Kerjakan tanpa kalkulator jika memungkinkan. Nilai real secara eksak (gunakan akar bila perlu). Bedakan nilai suatu ekspresi dari himpunan solusi persamaan. Jangan mengganti pecahan eksak dengan pendekatan. Jika tidak terdefinisi, nyatakan alasannya.

### A. Mengorganisasi faktor integer

1. Untuk $a,b\ne0$, tulis $(2^{3}3^{1}a^{-4}b^{5})(2^{-2}3^{2}a^{3}b^{-1})$ sebagai $2^k3^ma^rb^s$.
2. Untuk $a,b\ne0$, tulis $\frac{2^{5}3^{-3}a^{6}b^{-2}}{2^{2}3^{1}a^{-4}b^{3}}$ sebagai $2^k3^ma^rb^s$.
3. Untuk $a,b\ne0$, tulis $(2^{-1}3^{4}a^{3}b^{-7})(2^{4}3^{-2}a^{-1}b^{6})$ sebagai $2^k3^ma^rb^s$.
4. Untuk $a,b\ne0$, tulis $\frac{2^{6}3^{2}a^{5}b^{-3}}{2^{4}3^{3}a^{-2}b^{7}}$ sebagai $2^k3^ma^rb^s$.
5. Untuk $a,b\ne0$, tulis $(2^{2}3^{-5}a^{-3}b^{8})(2^{-3}3^{4}a^{9}b^{-6})$ sebagai $2^k3^ma^rb^s$.
6. Untuk $a,b\ne0$, tulis $\frac{2^{5}3^{3}a^{-4}b^{2}}{2^{-2}3^{-1}a^{4}b^{-5}}$ sebagai $2^k3^ma^rb^s$.
7. Untuk $a,b\ne0$, tulis $(2^{1}3^{2}a^{-2}b^{3})(2^{-1}3^{3}a^{4}b^{-5})$ sebagai $2^k3^ma^rb^s$.
8. Untuk $a,b\ne0$, tulis $\frac{2^{0}3^{2}a^{3}b^{-4}}{2^{5}3^{-1}a^{-5}b^{4}}$ sebagai $2^k3^ma^rb^s$.
9. Untuk $a,b\ne0$, tulis $\frac{108a^3b^{-4}}{32a^{-2}b^7}$ sebagai $2^k3^ma^rb^s$.
10. Uraikan $\frac{27a^{-5}b^8}{96a^2b^{-3}}$ ke bentuk yang sama, untuk $a,b\ne0$.

### B. Akar dan pangkat basis integer

11. Hitung eksak $1024^{\frac{1}{5}}$.
12. Hitung eksak $343^{\frac{2}{3}}$.
13. Hitung eksak $625^{\frac{3}{4}}$.
14. Hitung eksak $128^{\frac{4}{7}}$.
15. Hitung eksak $729^{\frac{1}{3}}$.
16. Hitung eksak $216^{\frac{1}{3}}$.
17. Hitung eksak $1^{\frac{7}{11}}$.
18. Hitung eksak $125^{-\frac{2}{3}}$.
19. Hitung eksak $256^{-\frac{3}{4}}$.
20. Hitung eksak $512^{\frac{5}{9}}$.
21. Hitung eksak $81^{\frac{3}{2}}$.
22. Hitung eksak $243^{-\frac{4}{5}}$.
23. Evaluasi $0^{1/4}$ menggunakan ekstensi untuk indeks positif.
24. Hitung $\sqrt[3]{-512}$.
25. Hitung $\sqrt[5]{-243}$.
26. Hitung $\sqrt[7]{-128}$.
27. Hitung $\sqrt[7]{0}$.
28. Hitung $\sqrt[6]{15625}$.
29. Tentukan nilai atau jelaskan larangan $\sqrt[4]{-625}$.
30. Tentukan nilai atau jelaskan larangan $\sqrt[0]{81}$.
31. Tentukan nilai atau jelaskan larangan $0^{-2/3}$.
32. Tentukan nilai atau jelaskan larangan $0^0$.
33. Tentukan nilai atau jelaskan larangan $\sqrt{(-17)^2}$.
34. Tentukan nilai atau jelaskan larangan $\sqrt[3]{(-11)^3}$.

### C. Basis pecahan dan desimal

35. Hitung $\left(\frac{8}{343}\right)^{\frac{2}{3}}$ sebagai pecahan sederhana.
36. Hitung $\left(\frac{16}{81}\right)^{\frac{3}{2}}$ sebagai pecahan sederhana.
37. Hitung $\left(\frac{9}{64}\right)^{\frac{1}{2}}$ sebagai pecahan sederhana.
38. Hitung $\left(\frac{125}{1331}\right)^{\frac{2}{3}}$ sebagai pecahan sederhana.
39. Hitung $\left(\frac{49}{4}\right)^{\frac{3}{2}}$ sebagai pecahan sederhana.
40. Hitung $\left(\frac{16}{625}\right)^{-\frac{1}{4}}$ sebagai pecahan sederhana.
41. Hitung $\left(\frac{27}{64}\right)^{-\frac{2}{3}}$ sebagai pecahan sederhana.
42. Hitung $\left(\frac{36}{49}\right)^{-\frac{3}{2}}$ sebagai pecahan sederhana.
43. Hitung $\left(\frac{64}{125}\right)^{\frac{2}{3}}$ sebagai pecahan sederhana.
44. Hitung $\left(\frac{1}{243}\right)^{\frac{2}{5}}$ sebagai pecahan sederhana.
45. Hitung $(0.49)^{\frac{1}{2}}$ dalam desimal eksak.
46. Hitung $(0.064)^{\frac{1}{3}}$ dalam desimal eksak.
47. Hitung $(0.216)^{\frac{2}{3}}$ dalam desimal eksak.
48. Hitung $(0.2401)^{\frac{1}{4}}$ dalam desimal eksak.
49. Hitung $(4.41)^{\frac{1}{2}}$ dalam desimal eksak.
50. Hitung $(0.00032)^{\frac{2}{5}}$ dalam desimal eksak.
51. Hitung $(0.0625)^{-\frac{1}{4}}$ dalam desimal eksak.
52. Hitung $(0.0016)^{\frac{1}{2}}$ dalam desimal eksak.

### D. Hukum POW, domain dan bukti

53. Sederhanakan menjadi satu pangkat dengan basis sama $\left(3^{\frac{3}{5}}\right)^{\frac{7}{4}}$.
54. Sederhanakan menjadi satu pangkat dengan basis sama $\left(7^{\frac{1}{2}}\right)^{\frac{5}{6}}$.
55. Sederhanakan menjadi satu pangkat dengan basis sama $\left(11^{-\frac{3}{7}}\right)^{\frac{2}{5}}$.
56. Sederhanakan menjadi satu pangkat dengan basis sama $\left(5^{\frac{8}{9}}\right)^{-\frac{3}{4}}$.
57. Sederhanakan menjadi satu pangkat dengan basis sama $2^{\frac{2}{3}}2^{\frac{5}{6}}$.
58. Sederhanakan menjadi satu pangkat dengan basis sama $13^{-\frac{2}{5}}13^{\frac{3}{10}}$.
59. Sederhanakan menjadi satu pangkat dengan basis sama $\frac{6^{\frac{7}{12}}}{6^{\frac{5}{8}}}$.
60. Sederhanakan menjadi satu pangkat dengan basis sama $\frac{3^{\frac{2}{5}}}{3^{\frac{8}{15}}}$.
61. Buktikan $a^{7/12}=a^{21/36}$ dengan $a>0$ tanpa mengasumsikan POW 2.
62. Untuk $a,b>0$, sederhanakan $(a^{5/6}b^{-3/4})^{12}$.
63. Untuk $x,y>0$, sederhanakan $\frac{(x^2y^3)^{1/2}}{(xy)^{1/2}}$.
64. Bandingkan $(\sqrt{13})^{9/5}$ dan $13^{9/10}$.
65. Apakah $\sqrt[6]{64}\sqrt[6]{729}=\sqrt[6]{64\cdot729}$? Hitung.
66. Apakah $\sqrt{36+64}=\sqrt{36}+\sqrt{64}$?
67. Bantah penggunaan POW 2 pada basis negatif dengan $((-6)^4)^{1/4}$.

### E. Rasionalitas, tanda dan klasifikasi

68. Klasifikasikan $(\sqrt{5})^{8}$ sebagai integer, rasional bukan integer, atau irasional.
69. Klasifikasikan $(\sqrt{11})^{3}$ sebagai integer, rasional bukan integer, atau irasional.
70. Klasifikasikan $(\sqrt{13})^{-3}$ sebagai integer, rasional bukan integer, atau irasional.
71. Klasifikasikan $(\sqrt{5})^{-4}$ sebagai integer, rasional bukan integer, atau irasional.
72. Klasifikasikan $(\sqrt{7})^{7}$ sebagai integer, rasional bukan integer, atau irasional.
73. Klasifikasikan $(\sqrt{17})^{0}$ sebagai integer, rasional bukan integer, atau irasional.
74. Klasifikasikan $(\sqrt{3})^{-7}$ sebagai integer, rasional bukan integer, atau irasional.
75. Klasifikasikan $(\sqrt{19})^{2}$ sebagai integer, rasional bukan integer, atau irasional.
76. Klasifikasikan $(\sqrt{11})^{-8}$ sebagai integer, rasional bukan integer, atau irasional.
77. Apakah $72^{\frac{1}{4}}$ rasional? Buktikan dari faktorisasi prima.
78. Apakah $196^{\frac{3}{2}}$ rasional? Buktikan dari faktorisasi prima.
79. Apakah $2500^{-\frac{3}{2}}$ rasional? Buktikan dari faktorisasi prima.
80. Apakah $216^{\frac{1}{2}}$ rasional? Buktikan dari faktorisasi prima.
81. Apakah $256^{\frac{3}{4}}$ rasional? Buktikan dari faktorisasi prima.
82. Apakah $12^{\frac{2}{3}}$ rasional? Buktikan dari faktorisasi prima.
83. Apakah $1^{-\frac{8}{9}}$ rasional? Buktikan dari faktorisasi prima.
84. Apakah $1024^{\frac{2}{5}}$ rasional? Buktikan dari faktorisasi prima.
85. Apakah $100^{\frac{1}{3}}$ rasional? Buktikan dari faktorisasi prima.

### F. Persamaan berpangkat integer, semua tanda

86. Cari semua solusi real $(x-8)^{3}=125$.
87. Cari semua solusi real $(x+4)^{2}=81$.
88. Cari semua solusi real $(x+3)^{3}=-216$.
89. Cari semua solusi real $(2x-5)^{4}=16$.
90. Cari semua solusi real $(3x+4)^{2}=0$.
91. Cari semua solusi real $(x+9)^{6}=64$.
92. Cari semua solusi real $(-2x+3)^{3}=343$.
93. Cari semua solusi real $(4x-7)^{2}=-25$.
94. Cari semua solusi real $(2x-7)^{-2}=25$.
95. Cari semua solusi real $(5x+3)^{-3}=64$.
96. Cari semua solusi real $(2x+5)^{-4}=256$.
97. Cari semua solusi real $(-3x+7)^{-3}=-125$.
98. Cari semua solusi real $(2x-1)^{-4}=625$.
99. Cari semua solusi real $(x+2)^{-5}=0$.
100. Cari semua solusi real $(4x-9)^{-2}=-16$.
101. Cari semua solusi real $(5x+1)^{-3}=-\frac{1}{27}$.
102. Cari semua solusi real $(x-5)^{2}=\frac{1}{16}$.
103. Cari semua solusi real $(-2x+9)^{3}=\frac{1}{27}$.
104. Cari semua solusi real $(5x-3)^{4}=\frac{81}{16}$.
105. Cari semua solusi real $(2x+7)^{1}=-11$.
106. Cari semua solusi real $(3x-8)^{0}=1$.
107. Cari semua solusi real $(6x-1)^{0}=2$.
108. Cari himpunan semua $x\in\mathbb R$ (koefisien $x$ nol) yang memenuhi $(8)^{2}=64$.
109. Cari himpunan semua $x\in\mathbb R$ (koefisien $x$ nol) yang memenuhi $(3)^{-2}=\frac{1}{8}$.
110. Cari himpunan semua $x\in\mathbb R$ (koefisien $x$ nol) yang memenuhi $(0)^{-2}=1$.
111. Cari semua solusi real $(2x-9)^{-2}=\frac{1}{49}$.
112. Selesaikan $(x-6)^3=19$.
113. Selesaikan $(2x+1)^4=13$.
114. Selesaikan $(3x-4)^{-2}=6$.
115. Selesaikan $(x+1)^3=-13$.
116. Selesaikan $\sqrt[4]{(x-3)^4}=9$.
117. Mengapa mengambil akar keempat dari $(x-1)^4=256$ tidak membuktikan bahwa $x=5$ adalah satu-satunya solusi?

## 11. Pembahasan latihan

Periksa kembali dengan mengembalikan nilai ke pangkat asal, atau dengan memeriksa definisi akar, tanda, serta domain. Pembuktian rasionalitas memerlukan alasan, bukan hanya nilai pendekatan.

### A. Mengorganisasi faktor integer

1. $2^{1}3^{3}a^{-1}b^{4}$. Empat indeks hasil berurutan $(1,3,-1,4)$, dari penjumlahan indeks masing-masing basis.
2. $2^{3}3^{-4}a^{10}b^{-5}$. Empat indeks hasil berurutan $(3,-4,10,-5)$, dari pengurangan indeks masing-masing basis.
3. $2^{3}3^{2}a^{2}b^{-1}$. Empat indeks hasil berurutan $(3,2,2,-1)$, dari penjumlahan indeks masing-masing basis.
4. $2^{2}3^{-1}a^{7}b^{-10}$. Empat indeks hasil berurutan $(2,-1,7,-10)$, dari pengurangan indeks masing-masing basis.
5. $2^{-1}3^{-1}a^{6}b^{2}$. Empat indeks hasil berurutan $(-1,-1,6,2)$, dari penjumlahan indeks masing-masing basis.
6. $2^{7}3^{4}a^{-8}b^{7}$. Empat indeks hasil berurutan $(7,4,-8,7)$, dari pengurangan indeks masing-masing basis.
7. $2^{0}3^{5}a^{2}b^{-2}$. Empat indeks hasil berurutan $(0,5,2,-2)$, dari penjumlahan indeks masing-masing basis.
8. $2^{-5}3^{3}a^{8}b^{-8}$. Empat indeks hasil berurutan $(-5,3,8,-8)$, dari pengurangan indeks masing-masing basis.
9. $2^{-3}3^3a^5b^{-11}$; $108=2^2 3^3$, $32=2^5$. 
10. $2^{-5}3^2a^{-7}b^{11}$; $96=2^5 3$; indeks basis lain dikurangkan.

### B. Akar dan pangkat basis integer

11. $4^{1}=4$; akar orde 5 dari 1024 adalah 4.
12. $7^{2}=49$; akar orde 3 dari 343 adalah 7.
13. $5^{3}=125$; akar orde 4 dari 625 adalah 5.
14. $2^{4}=16$; akar orde 7 dari 128 adalah 2.
15. $3^{2}=9$; akar orde 6 dari 729 adalah 3.
16. $6^{1}=6$; akar orde 3 dari 216 adalah 6.
17. $1^{7}=1$; akar orde 11 dari 1 adalah 1.
18. $5^{-2}=\frac{1}{25}$; akar orde 3 dari 125 adalah 5.
19. $4^{-3}=\frac{1}{64}$; akar orde 4 dari 256 adalah 4.
20. $2^{5}=32$; akar orde 9 dari 512 adalah 2.
21. $9^{3}=729$; akar orde 2 dari 81 adalah 9.
22. $3^{-4}=\frac{1}{81}$; akar orde 5 dari 243 adalah 3.
23. $0$; pangkat empat dari nol adalah nol dan akar tak negatif unik.
24. $-8$, sebab $(-8)^{3}=-512$ dan tanda sesuai definisi.
25. $-3$, sebab $(-3)^{5}=-243$ dan tanda sesuai definisi.
26. $-2$, sebab $(-2)^{7}=-128$ dan tanda sesuai definisi.
27. $0$, sebab $(0)^{7}=0$ dan tanda sesuai definisi.
28. $5$, sebab $(5)^{6}=15625$ dan tanda sesuai definisi.
29. Tidak ada nilai real; pangkat empat dari setiap real tak negatif.
30. Tidak didefinisikan; indeks akar harus integer positif.
31. Tidak terdefinisi, karena akan memerlukan invers dari nol.
32. Tidak didefinisikan dalam kontrak pangkat ini.
33. $17$; akar utama kuadrat sama dengan nilai mutlak.
34. $-11$; akar ganjil memulihkan tanda asli.

### C. Basis pecahan dan desimal

35. $\left(\frac{2}{7}\right)^{2}=\frac{4}{49}$; akar positif orde 3 dari basis adalah $\frac{2}{7}$.
36. $\left(\frac{4}{9}\right)^{3}=\frac{64}{729}$; akar positif orde 2 dari basis adalah $\frac{4}{9}$.
37. $\left(\frac{3}{8}\right)^{1}=\frac{3}{8}$; akar positif orde 2 dari basis adalah $\frac{3}{8}$.
38. $\left(\frac{5}{11}\right)^{2}=\frac{25}{121}$; akar positif orde 3 dari basis adalah $\frac{5}{11}$.
39. $\left(\frac{7}{2}\right)^{3}=\frac{343}{8}$; akar positif orde 2 dari basis adalah $\frac{7}{2}$.
40. $\left(\frac{2}{5}\right)^{-1}=\frac{5}{2}$; akar positif orde 4 dari basis adalah $\frac{2}{5}$.
41. $\left(\frac{3}{4}\right)^{-2}=\frac{16}{9}$; akar positif orde 3 dari basis adalah $\frac{3}{4}$.
42. $\left(\frac{6}{7}\right)^{-3}=\frac{343}{216}$; akar positif orde 2 dari basis adalah $\frac{6}{7}$.
43. $\left(\frac{4}{5}\right)^{2}=\frac{16}{25}$; akar positif orde 3 dari basis adalah $\frac{4}{5}$.
44. $\left(\frac{1}{3}\right)^{2}=\frac{1}{9}$; akar positif orde 5 dari basis adalah $\frac{1}{3}$.
45. $(\frac{7}{10})^{1}=\frac{7}{10}=0.7$; cek dengan pangkat orde 2 dari akar.
46. $(\frac{2}{5})^{1}=\frac{2}{5}=0.4$; cek dengan pangkat orde 3 dari akar.
47. $(\frac{3}{5})^{2}=\frac{9}{25}=0.36$; cek dengan pangkat orde 3 dari akar.
48. $(\frac{7}{10})^{1}=\frac{7}{10}=0.7$; cek dengan pangkat orde 4 dari akar.
49. $(\frac{21}{10})^{1}=\frac{21}{10}=2.1$; cek dengan pangkat orde 2 dari akar.
50. $(\frac{1}{5})^{2}=\frac{1}{25}=0.04$; cek dengan pangkat orde 5 dari akar.
51. $(\frac{1}{2})^{-1}=2=2$; cek dengan pangkat orde 4 dari akar.
52. $(\frac{1}{5})^{2}=\frac{1}{25}=0.04$; gunakan $1/2=2/4$, kemudian cek dengan pangkat orde 4 dari akar.

### D. Hukum POW, domain dan bukti

53. $3^{\frac{21}{20}}$; kalikan kedua indeks rasional.
54. $7^{\frac{5}{12}}$; kalikan kedua indeks rasional.
55. $11^{-\frac{6}{35}}$; kalikan kedua indeks rasional.
56. $5^{-\frac{2}{3}}$; kalikan kedua indeks rasional.
57. $2^{\frac{3}{2}}$; jumlahkan kedua indeks rasional.
58. $13^{-\frac{1}{10}}$; jumlahkan kedua indeks rasional.
59. $6^{-\frac{1}{24}}$; kurangkan kedua indeks rasional.
60. $3^{-\frac{2}{15}}$; kurangkan kedua indeks rasional.
61. Kedua kandidat positif; pangkatkan ke 36 sehingga keduanya sama dengan $a^{21}$. Keunikan akar positif orde 36 memberi kesamaan.
62. $a^{10}b^{-9}$ menggunakan POW 3 dan POW 2.
63. $x^{1/2}y$; indeks $x:1-1/2=1/2$, $y:3/2-1/2=1$.
64. Keduanya sama, karena POW 2 memberikan $(13^{1/2})^{9/5}=13^{9/10}$.
65. Ya, kedua radikand positif, dan kiri $2\cdot3=6$; $6^6=46656=64\cdot729$.
66. Tidak, $10\ne14$; teorema akar berlaku pada produk, bukan jumlah.
67. Kiri $\sqrt[4]{1296}=6$; ekspresi setelah mengalikan indeks memberi $(-6)^1=-6$, sehingga hukum tanpa syarat salah.

### E. Rasionalitas, tanda dan klasifikasi

68. $625$, integer, sebab indeks genap.
69. $11\sqrt{11}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
70. $\frac{1}{169}\sqrt{13}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
71. $\frac{1}{25}$, rasional, bukan integer, sebab indeks genap.
72. $343\sqrt{7}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
73. $1$, integer, sebab indeks genap.
74. $\frac{1}{81}\sqrt{3}$, irasional, karena faktor rasional nonnol dikali akar prima irasional.
75. $19$, integer, sebab indeks genap.
76. $\frac{1}{14641}$, rasional, bukan integer, sebab indeks genap.
77. $72=2^{3}\cdot3^{2}$; penyebut indeks bentuk sederhana 4. Irasional, sebab indeks 3 pada basis 2, 2 pada basis 3 tidak habis dibagi 4.
78. $196=2^{2}\cdot7^{2}$; penyebut indeks bentuk sederhana 2. Rasional, sebab seluruh indeks habis dibagi 2.
79. $2500=2^{2}\cdot5^{4}$; penyebut indeks bentuk sederhana 2. Rasional, sebab seluruh indeks habis dibagi 2.
80. $216=2^{3}\cdot3^{3}$; penyebut indeks bentuk sederhana 2. Irasional, sebab indeks 3 pada basis 2, 3 pada basis 3 tidak habis dibagi 2.
81. $256=2^{8}$; penyebut indeks bentuk sederhana 4. Rasional, sebab seluruh indeks habis dibagi 4.
82. $12=2^{2}\cdot3^{1}$; penyebut indeks bentuk sederhana 3. Irasional, sebab indeks 2 pada basis 2, 1 pada basis 3 tidak habis dibagi 3.
83. Rasional, $1^q=1$ untuk semua $q$ rasional; faktorisasi prima kosong.
84. $1024=2^{10}$; penyebut indeks bentuk sederhana 5. Rasional, sebab seluruh indeks habis dibagi 5.
85. $100=2^{2}\cdot5^{2}$; penyebut indeks bentuk sederhana 3. Irasional, sebab indeks 2 pada basis 2, 2 pada basis 5 tidak habis dibagi 3.

### F. Persamaan berpangkat integer, semua tanda

86. Basis $5$; selesaikan persamaan linear untuk memperoleh $\{13\}$. Cek kembali basis dan tanda pada persamaan asli.
87. Basis $9\ \text{atau}\ -9$; selesaikan persamaan linear untuk memperoleh $\{5,-13\}$. Cek kembali basis dan tanda pada persamaan asli.
88. Basis $-6$; selesaikan persamaan linear untuk memperoleh $\{-9\}$. Cek kembali basis dan tanda pada persamaan asli.
89. Basis $2\ \text{atau}\ -2$; selesaikan persamaan linear untuk memperoleh $\{\frac{7}{2},\frac{3}{2}\}$. Cek kembali basis dan tanda pada persamaan asli.
90. Basis $0$; selesaikan persamaan linear untuk memperoleh $\{-\frac{4}{3}\}$. Cek kembali basis dan tanda pada persamaan asli.
91. Basis $2\ \text{atau}\ -2$; selesaikan persamaan linear untuk memperoleh $\{-7,-11\}$. Cek kembali basis dan tanda pada persamaan asli.
92. Basis $7$; selesaikan persamaan linear untuk memperoleh $\{-2\}$. Cek kembali basis dan tanda pada persamaan asli.
93. Tidak ada solusi real: pangkat genap (termasuk inversnya bila terdefinisi) tidak negatif.
94. Balik persamaan pada domain $2x-7\ne0$: $(2x-7)^{2}=\frac{1}{25}$. Basis $\frac{1}{5}\ \text{atau}\ -\frac{1}{5}$; selesaikan persamaan linear untuk memperoleh $\{\frac{18}{5},\frac{17}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
95. Balik persamaan pada domain $5x+3\ne0$: $(5x+3)^{3}=\frac{1}{64}$. Basis $\frac{1}{4}$; selesaikan persamaan linear untuk memperoleh $\{-\frac{11}{20}\}$. Cek kembali basis dan tanda pada persamaan asli.
96. Balik persamaan pada domain $2x+5\ne0$: $(2x+5)^{4}=\frac{1}{256}$. Basis $\frac{1}{4}\ \text{atau}\ -\frac{1}{4}$; selesaikan persamaan linear untuk memperoleh $\{-\frac{19}{8},-\frac{21}{8}\}$. Cek kembali basis dan tanda pada persamaan asli.
97. Balik persamaan pada domain $-3x+7\ne0$: $(-3x+7)^{3}=-\frac{1}{125}$. Basis $-\frac{1}{5}$; selesaikan persamaan linear untuk memperoleh $\{\frac{12}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
98. Balik persamaan pada domain $2x-1\ne0$: $(2x-1)^{4}=\frac{1}{625}$. Basis $\frac{1}{5}\ \text{atau}\ -\frac{1}{5}$; selesaikan persamaan linear untuk memperoleh $\{\frac{3}{5},\frac{2}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
99. Tidak ada solusi real: invers pangkat nonnol mustahil nol.
100. Tidak ada solusi real: pangkat genap (termasuk inversnya bila terdefinisi) tidak negatif.
101. Balik persamaan pada domain $5x+1\ne0$: $(5x+1)^{3}=-27$. Basis $-3$; selesaikan persamaan linear untuk memperoleh $\{-\frac{4}{5}\}$. Cek kembali basis dan tanda pada persamaan asli.
102. Basis $\frac{1}{4}\ \text{atau}\ -\frac{1}{4}$; selesaikan persamaan linear untuk memperoleh $\{\frac{21}{4},\frac{19}{4}\}$. Cek kembali basis dan tanda pada persamaan asli.
103. Basis $\frac{1}{3}$; selesaikan persamaan linear untuk memperoleh $\{\frac{13}{3}\}$. Cek kembali basis dan tanda pada persamaan asli.
104. Basis $\frac{3}{2}\ \text{atau}\ -\frac{3}{2}$; selesaikan persamaan linear untuk memperoleh $\{\frac{9}{10},\frac{3}{10}\}$. Cek kembali basis dan tanda pada persamaan asli.
105. Basis $-11$; selesaikan persamaan linear untuk memperoleh $\{-9\}$. Cek kembali basis dan tanda pada persamaan asli.
106. Semua $x\in\mathbb R$ kecuali $\frac{8}{3}$, sebab basis harus nonnol.
107. Tidak ada solusi; pangkat nol yang terdefinisi selalu 1.
108. $8^{2}=64$; semua real.
109. $3^{-2}=\frac{1}{9}$; tidak ada solusi.
110. Basis nol untuk pangkat negatif tidak terdefinisi pada setiap x; himpunan solusi kosong.
111. Balik persamaan pada domain $2x-9\ne0$: $(2x-9)^{2}=49$. Basis $7\ \text{atau}\ -7$; selesaikan persamaan linear untuk memperoleh $\{8,1\}$. Cek kembali basis dan tanda pada persamaan asli.
112. $x=6+\sqrt[3]{19}$; pangkat ganjil memberikan satu nilai basis.
113. $2x+1=\pm\sqrt[4]{13}$, sehingga $x=(-1+\sqrt[4]{13})/2$ atau $x=(-1-\sqrt[4]{13})/2$.
114. Domain $x\ne4/3$. $3x-4=\pm\sqrt{1/6}$, sehingga $x=(4\pm\sqrt{1/6})/3$; dua solusi nonnol pada basis.
115. $x=-1-\sqrt[3]{13}$; substitusi memberikan $(-\sqrt[3]{13})^3=-13$.
116. $\lvert x-3\rvert=9$; $x=12$ atau $x=-6$.
117. Akar utama di kiri $|x-1|$, sehingga $x-1=4$ atau $-4$; solusinya $5$ dan $-3$.

## 12. Evaluasi penguasaan tanpa kunci

Kerjakan secara mandiri dan tulis alasan. Bila indeks berupa pecahan, periksa domain basis sebelum memakai POW. Bila persamaan meminta semua solusi, tuliskan himpunan solusi real (atau kosong).

1. Definisikan akar utama orde $n$ untuk $a>0$. Jelaskan perbedaan keberadaan dan keunikan, dan buktikan keunikan memakai sifat urutan.
2. Jelaskan mengapa $\sqrt[4]{-81}$ dan $\sqrt[3]{-125}$ berbeda keterdefinisiannya dalam real.
3. Buktikan teorema produk dan hasil bagi akar positif dari keunikan. Sebutkan syarat penyebut.
4. Berikan kontra-contoh terhadap $\sqrt{a+b}=\sqrt a+\sqrt b$. Jelaskan secara struktural melalui kuadrat sebuah jumlah.
5. Gunakan POW 1 untuk menurunkan $a^0=1$ serta $a^{-q}=1/a^q$ (basis positif, indeks rasional). Jelaskan mengapa pembagian diperbolehkan.
6. Beri definisi $a^{m/n}$ untuk $m$ integer negatif, nol, atau positif dan $n\ge1$. Buktikan ketidakbergantungan terhadap representasi pecahan.
7. Buktikan POW 1 dengan penyebut bersama, lalu turunkan hukum hasil bagi basis sama.
8. Buktikan POW 2 dan POW 3 dengan menaikkan kandidat ke pangkat integer yang tepat. Nyatakan bagian bukti yang menggunakan keunikan.
9. Untuk $a,b\ne0$, tulis $\frac{216a^{-3}b^5}{64a^2b^{-2}}$ dan $(2^{-3}3^2a^2b^{-1})(2^7 3^{-5}a^{-4}b^3)$ dalam bentuk $2^k3^ma^rb^s$.
10. Hitung $4096^{3/6}$, $1^{-7/12}$ dan $(\sqrt[3]{19})^{9/2}$; gunakan hukum yang tepat.
11. Hitung $(0.001)^{2/3}$, $(0.1296)^{1/4}$, $(121/144)^{3/2}$ dan $(125/27)^{-2/3}$ secara eksak.
12. Sederhanakan $(x^{7/9}y^{-4/5})^{45}$ untuk $x,y>0$ dan $\frac{a^{5/12}}{a^{-7/18}}$ untuk $a>0$.
13. Buktikan bahwa $(\sqrt{17})^7$ dan $(\sqrt{17})^{-7}$ irasional, sedangkan $(\sqrt{17})^{-6}$ rasional tetapi bukan integer.
14. Apakah $108^{1/3}$, $3600^{-1/2}$ dan $625^{3/4}$ rasional? Jelaskan melalui faktor prima.
15. Selesaikan $(x-9)^3=7$, $(x+4)^2=121$, dan $(2x-7)^4=0$.
16. Selesaikan $(3x-2)^{-2}=49$, $(-4x+3)^{-3}=8$, dan $(5x+6)^{-4}=16$. Periksa domain masing-masing.
17. Selesaikan $(x-4)^{-3}=-1/64$, $(2x+3)^{-2}=0$, $(3x+2)^{-4}=-81$, dan $(2x-1)^2=-4$.
18. Selesaikan $(7x-5)^0=1$ serta $(0x+2)^{-3}=1/8$. Jelaskan mengapa koefisien nol tidak boleh dibagi.
19. Tunjukkan kontra-contoh untuk memperluas POW 2 pada basis negatif. Jelaskan secara terpisah makna $\sqrt[5]{-32}$, dan mengapa $\sqrt[4]{x^4}=\lvert x\rvert$.
20. Jelaskan mengapa eksponen $\sqrt5$ belum tercakup dalam definisi pangkat rasional, dan mengapa sifat field saja tidak membedakan seluruh real dari rasional. Bedakan asumsi keberadaan akar dari konsekuensi yang telah dibuktikan.

**Gerbang penguasaan:** target 17/20, dengan 1, 3, 5–8, 13, 16–20 benar secara alasan. Jika kesulitan pada POW 2, mulailah dari dua kandidat positif dan pangkat integer yang sama; jangan memakai hukum yang belum dibuktikan. Jika solusi negatif hilang, ulangi tabel di §8 dan substitusi tiap kandidat. Jika irasionalitas tidak dibuktikan, ulangi alasan dari faktor prima, bukan pendekatan desimal.

**Audit R1 3 §3 (hlm. 70–74).** Seluruh materi dan seluruh keluarga latihan telah dicakup bersama Bab 2.3 A–B: pangkat integer positif, operasi dan bentuk faktor $2^k3^ma^rb^s$; asumsi keberadaan akar positif, keunikan, teorema produk; POW 1–3, $a^0$, invers indeks negatif dan definisi $m/n$; akar dan pangkat pecahan bertingkat, basis integer, desimal dan rasio; klasifikasi pangkat akar genap/ganjil, termasuk kebalikan; persamaan pangkat integer positif/negatif (genap, ganjil, tanda, ruas kanan nonsempurna, pemeriksaan domain); eksponen irasional serta peran kelengkapan real dengan batas pembuktian eksplisit.

Bukti konstruksi POW merupakan pengembangan dari asumsi Lang. R1 3 §2 tetap terbuka untuk pembahasan radikal dan rasionalisasi yang lebih lengkap. Berikutnya: Bab 3.1 tentang struktur polinomial, derajat, dan operasi.
