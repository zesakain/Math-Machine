# Bab PC 1.1 C — Injektivitas, surjektivitas, invers dan serat fungsi

> **Pertanyaan utama:** kapan sebuah proses dapat dibalik, sehingga hasilnya menentukan masukan semula dengan tepat?

Pada [bagian A](ch01-01a-functions.md), kita membedakan domain, kodomain dan citra. Pada [bagian B](ch01-01b-operations-composition.md), kita belajar memakai hasil satu fungsi sebagai masukan bagi fungsi berikutnya. Sekarang kita menyelidiki apakah langkah yang sudah dilakukan dapat diurungkan.

Bayangkan petugas menyimpan setiap barang di loker bernomor. Setiap barang mempunyai tepat satu loker. Informasi ini membuat penempatan sebuah fungsi. Namun, apakah nomor loker cukup untuk mengetahui barang mana yang disimpan? Jawabannya bergantung pada apakah dua barang berbeda boleh masuk loker yang sama, dan apakah semua nomor loker terpakai.

Kita akan memisahkan dua pertanyaan itu sebelum membahas fungsi invers.

## 1. Injektivitas: apakah dua masukan dapat menjadi tak terbedakan?

Misalkan $A=\{a,b,c\}$ dan $B=\{1,2,3,4\}$. Definisikan $f:A\to B$ melalui tabel:

| Masukan | Hasil |
|---|---:|
| $a$ | 2 |
| $b$ | 4 |
| $c$ | 1 |

Jika seseorang hanya memberi tahu bahwa hasilnya 4, kita dapat memastikan masukan semula adalah b. Hal yang sama berlaku untuk hasil 1 dan 2.

Hasil 3 tidak pernah muncul. Itu belum merupakan masalah bagi keunikan masukan pada hasil yang sungguh terjadi.

**Definisi.** Fungsi $f:A\to B$ disebut **injektif** jika dua masukan yang memiliki hasil sama pasti merupakan masukan yang sama.

```math
\forall x_1,x_2\in A,\qquad
f(x_1)=f(x_2)\ \Longrightarrow\ x_1=x_2.
```

Pernyataan ini setara dengan bentuk kontraposisinya: jika $x_1\ne x_2$, maka $f(x_1)\ne f(x_2)$.

Frasa *satu-ke-satu* (*one-to-one*) bermakna bahwa setiap hasil yang tercapai mempunyai paling banyak satu prapeta. Prapeta suatu unsur y ialah masukan yang memberikan hasil y.

### 1.1 Cara membuktikan dan cara membantah

Untuk membuktikan injektivitas, ambil **sembarang** dua masukan di domain. Asumsikan hasilnya sama, lalu usahakan membuktikan bahwa kedua masukan sama.

Contoh: fungsi $p:\mathbb R\to\mathbb R$ dengan $p(x)=7x-4$.

Anggap $p(s)=p(t)$. Berdasarkan definisinya,

```math
7s-4=7t-4.
```

Tambahkan 4 dan bagi dengan 7:

```math
s=t.
```

Pembagian itu sah karena 7 tidak nol. Karena s dan t tadi sembarang bilangan real, bukti tersebut berlaku bagi seluruh domain. Maka p injektif.

Sebaliknya, satu pasangan masukan berbeda yang menghasilkan nilai sama sudah cukup untuk membantah injektivitas. Ambil $q:\mathbb R\to\mathbb R$ dengan $q(x)=x^2+1$:

```math
q(3)=10=q(-3),\qquad 3\ne-3.
```

Jadi q tidak injektif. Membuktikan bahwa beberapa nilai hasil berbeda tidak cukup untuk membuktikan injektivitas; membuktikan satu benturan cukup untuk menyangkalnya.

### Asal kata dan dasar pengetahuan

Istilah *injective* berkaitan dengan *injection*, dari Latin *inicere*, dengan gagasan melempar ke dalam. Dalam matematika, istilah ini menamai pemetaan tanpa benturan antarmasukan, bukan tindakan fisik menyuntikkan sesuatu.

Nama satu-ke-satu merupakan bantuan intuisi. Hal yang menjadikannya sebuah konsep matematika adalah definisi berkuantor di atas, dan bukti atau contoh penyangkal yang memenuhi definisi tersebut.

Sumber bahasa: [MacTutor, sejarah istilah injection](https://mathshistory.st-andrews.ac.uk/Miller/mathword/i/). Acuan matematis: R1 §14.2 hlm. 353, 358; R4 Bab 3, latihan 23–25 hlm. 53.

## 2. Surjektivitas dan bijektivitas: apakah setiap sasaran tercapai?

Kembalilah ke tabel loker tadi. Hasil 3 tidak mempunyai prapeta. Jika seluruh himpunan B merupakan sasaran, maka fungsi gagal mencapai satu sasaran.

**Definisi.** Fungsi $f:A\to B$ disebut **surjektif** jika untuk setiap unsur y dalam B, terdapat setidaknya satu x dalam A sehingga $f(x)=y$.

```math
\forall y\in B,\qquad \exists x\in A:\ f(x)=y.
```

Ini setara dengan mengatakan $f(A)=B$. Kata *onto* berarti bahwa fungsi mencapai seluruh kodomain, bukan hanya bahwa fungsi memiliki beberapa hasil.

Misalkan $r:\mathbb R\to\mathbb R$ dengan $r(x)=5x+6$. Ambil sembarang $y\in\mathbb R$. Untuk mencari masukan yang memberi y, selesaikan

```math
5x+6=y.
```

Kandidatnya $x=(y-6)/5$. Kandidat ini adalah bilangan real untuk setiap y real. Periksa:

```math
r\left(\frac{y-6}{5}\right)
=5\left(\frac{y-6}{5}\right)+6=y.
```

Jadi r surjektif. Jika hendak menyangkal surjektivitas, cukup tunjukkan satu unsur kodomain yang tidak dapat dicapai.

Ambil $s:\mathbb R\to\mathbb R$ dengan $s(x)=x^2+4$. Karena kuadrat real tidak negatif, hasil s selalu paling kecil 4. Bilangan 3 adalah unsur kodomain tetapi tidak memiliki prapeta. Maka s tidak surjektif.

### 2.1 Kodomain dan domain menentukan sifat fungsi

Gunakan rumus yang sama dalam tiga pernyataan berbeda:

| Fungsi | Injektif? | Surjektif? |
|---|---|---|
| $u:\mathbb R\to\mathbb R,\ u(x)=x^2+4$ | Tidak | Tidak |
| $v:\mathbb R\to[4,\infty),\ v(x)=x^2+4$ | Tidak | Ya |
| $w:[0,\infty)\to[4,\infty),\ w(x)=x^2+4$ | Ya | Ya |

Untuk fungsi v, jika y berada di kodomain, maka $y-4\ge0$. Masukan $x=\sqrt{y-4}$ adalah real dan memenuhi $v(x)=y$. Ini membuktikan surjektivitas. Namun pasangan 2 dan -2 masih menghasilkan nilai sama, sehingga v tidak injektif.

Untuk w, jika $x_1^2=x_2^2$ dengan kedua masukan taknegatif, akar kuadrat utama memberi $x_1=x_2$. Surjektivitasnya tetap berlaku karena akar kuadrat utama berada dalam domain taknegatif.

**Definisi.** Fungsi disebut **bijektif** apabila sekaligus injektif dan surjektif. Setiap unsur kodomain mempunyai tepat satu prapeta.

Kita dapat membayangkan ketiga sifat dengan pertanyaan tentang banyaknya prapeta suatu unsur kodomain:

- Injektif: paling banyak satu.
- Surjektif: paling sedikit satu.
- Bijektif: tepat satu.

Fungsi dengan domain dan kodomain berhingga berukuran sama memiliki sifat khusus: jika fungsi tersebut injektif, maka surjektif; demikian sebaliknya. Alasannya adalah bahwa n masukan berbeda yang tidak bertabrakan memakai n sasaran berbeda, sedangkan tersedia tepat n sasaran. Jika ada sasaran yang tidak tercapai, tersisa paling banyak n-1 hasil berbeda. Sebaliknya, bila n hasil berbeda semuanya tercapai dari n masukan, tidak mungkin dua masukan bertabrakan.

Untuk himpunan tak berhingga, kesimpulan itu tidak otomatis berlaku. Misalnya, $f:\{0,1,2,\ldots\}\to\{0,1,2,\ldots\}$ dengan $f(n)=n+1$ injektif tetapi tidak mencapai 0.

### Asal kata dan dasar pengetahuan

Istilah Prancis *surjection* dibentuk dengan awalan *sur-* dan bagian kata *injection*. Dalam matematika, surjektivitas menekankan tercapainya semua sasaran. Kata *bijection* memuat awalan *bi-* yang berkaitan dengan dua; istilah itu dipakai untuk korespondensi tepat satu di kedua arah.

Penting membedakan bahasa dan alasan matematika. Bentuk panah dapat membantu kita melihat sasaran kosong dalam himpunan kecil, tetapi bukti untuk himpunan tak berhingga memerlukan argumen umum atau contoh penyangkal, bukan hanya gambar beberapa panah.

Sumber bahasa: [Académie française, surjection](https://www.dictionnaire-academie.fr/article/A9S3646), [Académie française, bijection](https://www.dictionnaire-academie.fr/article/A9B1101). Acuan matematis: R1 §14.2 latihan 2 hlm. 358; R4 Bab 3 latihan 23–25 hlm. 53.

## 3. Invers kiri, invers kanan, dan invers dua sisi

Kata *invers* berasal dari Latin *inversus*, berkaitan dengan membalik arah atau urutan. Kita akan melihat secara tepat apa yang dimaksud pembalikan fungsi.

Untuk $f:A\to B$, kita mencari fungsi $g:B\to A$. Ada dua kemungkinan persamaan yang berbeda, sebab terdapat dua himpunan tempat perjalanan dapat dimulai.

### 3.1 Invers kiri

Jika kita mulai dari $x\in A$, menerapkan f, lalu menerapkan g, kita meminta untuk kembali ke x:

```math
g\circ f=I_A.
```

Di sini $I_A:A\to A$ adalah fungsi identitas pada A. Jika persamaan ini berlaku, g disebut **invers kiri** f. Nama kiri berasal dari posisi g di sebelah kiri f dalam penulisan komposisi, bukan karena g dilakukan lebih dulu. Komposisi dibaca dari kanan.

Ambil contoh $f:\{a,b\}\to\{0,1,2\}$ dengan $f(a)=0$ dan $f(b)=1$. Definisikan $g(0)=a$, $g(1)=b$, dan $g(2)=a$. Untuk setiap masukan A, $g(f(x))=x$.

Namun jika perjalanan dimulai dari 2, maka

```math
f(g(2))=f(a)=0\ne2.
```

Jadi g invers kiri, tetapi bukan invers kanan. Pilihan $g(2)=b$ pun menghasilkan invers kiri. Artinya, invers kiri tidak selalu unik.

**Teorema.** Jika f memiliki invers kiri, maka f injektif.

Bukti: ambil $x_1,x_2\in A$ dan asumsikan $f(x_1)=f(x_2)$. Terapkan g pada kedua hasil yang sama:

```math
g(f(x_1))=g(f(x_2)).
```

Karena $g\circ f=I_A$, persamaan terakhir berarti $x_1=x_2$. Jadi f injektif.

Arah sebaliknya memerlukan perhatian pada himpunan. Bila f injektif, setiap $y\in f(A)$ memiliki satu prapeta unik. Definisikan g(y) sebagai prapeta itu. Jika ada unsur B di luar $f(A)$, kita perlu mengisi g pada unsur tersebut juga. Bila A tidak kosong, pilih satu $a_0\in A$ lalu tetapkan $g(y)=a_0$ untuk semua y yang tidak tercapai.

Maka g terdefinisi pada seluruh B dan merupakan invers kiri. Tidak diperlukan pilihan berbeda untuk tiap y yang tak tercapai; satu nilai dasar cukup.

### 3.2 Invers kanan

Jika kita mulai dari $y\in B$, mencari masukan melalui g, lalu menerapkan f, kita meminta untuk kembali ke y:

```math
f\circ g=I_B.
```

Dalam keadaan ini, g disebut **invers kanan** f.

Ambil contoh $f:\{a,b,c\}\to\{0,1\}$ dengan $f(a)=0$, $f(b)=0$ dan $f(c)=1$. Kita boleh memilih $g(0)=a$ atau $g(0)=b$; untuk hasil 1 satu-satunya pilihan ialah $g(1)=c$.

Jika memilih $g(0)=a$, persamaan $f(g(y))=y$ berlaku pada 0 dan 1. Tetapi $g(f(b))=a\ne b$. Jadi invers kanan ada, invers kiri tidak ada.

**Teorema.** Jika f memiliki invers kanan, maka f surjektif.

Bukti: ambil sembarang $y\in B$. Masukan $g(y)$ ada di A, dan $f(g(y))=y$. Maka setiap sasaran tercapai.

Untuk arah sebaliknya, jika f surjektif, setiap y mempunyai setidaknya satu prapeta. Jika kita dapat memilih satu prapeta $g(y)$ untuk masing-masing y, pilihan itu menghasilkan invers kanan. Untuk himpunan berhingga, kita dapat melakukannya melalui sejumlah pilihan berhingga. Untuk rumus yang memungkinkan kita membangun pilihan secara eksplisit, kita juga dapat menuliskannya dan memeriksanya.

Contoh: $f:\mathbb R\to[0,\infty)$ dengan $f(x)=x^2$. Fungsi $g(y)=\sqrt y$ serta $h(y)=-\sqrt y$ masing-masing merupakan invers kanan, sebab kuadratnya selalu y. Kita tidak mengatakan bahwa keduanya invers dua sisi.

**Catatan tentang pilihan.** Pada himpunan sembarang, memilih satu unsur dari setiap anggota keluarga himpunan tak kosong dapat membutuhkan aksioma pilihan. Pernyataan umum bahwa setiap surjeksi memiliki invers kanan setara dengan suatu bentuk standar aksioma pilihan. Bab ini tidak mengharuskan teori himpunan lanjut tersebut: untuk fungsi-fungsi yang kita gunakan, tunjukkan pilihan secara eksplisit atau gunakan argumen pilihan berhingga.

### 3.3 Invers dua sisi dan keunikan

Suatu fungsi $g:B\to A$ adalah invers dua sisi jika

```math
g\circ f=I_A,\qquad f\circ g=I_B.
```

Jika invers dua sisi ada, f injektif karena memiliki invers kiri dan surjektif karena memiliki invers kanan. Jadi f bijektif.

Sebaliknya, jika f bijektif, setiap $y\in B$ memiliki tepat satu prapeta $x\in A$. Definisikan $g(y)$ sebagai x tersebut. Karena prapetanya ada dan unik, g adalah fungsi, serta

```math
f(g(y))=y,\qquad g(f(x))=x.
```

Persamaan kedua berlaku sebab x adalah prapeta unik dari f(x). Kita tidak memerlukan aksioma pilihan untuk memilih di antara banyak unsur: hanya ada satu unsur yang memenuhi syarat.

Maka **fungsi bijektif mempunyai invers dua sisi, dan fungsi yang memiliki invers dua sisi adalah bijektif**.

Sekarang buktikan keunikan, bahkan bila sebelumnya diberikan dua fungsi berbeda. Misalkan L invers kiri f dan R invers kanan f:

```math
L\circ f=I_A,\qquad f\circ R=I_B.
```

Gunakan asosiativitas komposisi:

```math
\begin{aligned}
L
&=L\circ I_B\\
&=L\circ(f\circ R)\\
&=(L\circ f)\circ R\\
&=I_A\circ R\\
&=R.
\end{aligned}
```

Dengan demikian, apabila invers kiri dan kanan sama-sama ada, keduanya adalah satu fungsi yang sama dan merupakan invers dua sisi. Khususnya, dua invers dua sisi tidak mungkin berbeda. Invers dua sisi f dinotasikan $f^{-1}$.

Perhatikan bahwa $f^{-1}$ bukan hasil bagi $1/f$. Jika $f(x)=2x+3$, maka $f^{-1}(y)=(y-3)/2$, sedangkan $(1/f)(x)=1/(2x+3)$ pada domain tempat penyebutnya tak nol.

### 3.4 Himpunan kosong dan banyaknya invers satu sisi

Definisi berkuantor berlaku juga bila himpunan kosong.

Jika $A=\varnothing$ dan B tidak kosong, fungsi kosong $f:A\to B$ injektif: tidak ada dua masukan berbeda yang dapat bertabrakan. Namun fungsi itu tidak surjektif, dan tidak mungkin mempunyai invers kiri karena tidak ada fungsi $g:B\to\varnothing$.

Jika A dan B keduanya kosong, tepat satu fungsi dari A ke B tersedia, yaitu fungsi kosong. Fungsi tersebut bijektif (kedua syarat berkuantor dipenuhi), sekaligus merupakan identitas dan invers dirinya sendiri.

Fungsi dari A tak kosong ke B kosong tidak dapat dibentuk karena setiap unsur A harus memiliki hasil di B.

Untuk injeksi dengan A tak kosong, invers kiri harus tetap pada citra f. Di luar citra, nilainya bebas. Karena itu:

- Bila $f(A)=B$, invers kiri unik dan merupakan invers dua sisi.
- Bila $f(A)\ne B$ dan A memiliki sekurangnya dua unsur, ada dua atau lebih invers kiri: pilih nilai berbeda pada salah satu sasaran tak tercapai.
- Jika A hanya memiliki satu unsur, invers kiri juga unik walaupun B lebih besar dari citra.

Untuk surjeksi yang sudah memiliki sebuah invers kanan, apabila ada dua prapeta berbeda dari satu y, kita dapat mengganti pilihan pada satu y tersebut. Jadi invers kanan unik tepat ketika fungsi surjektif itu juga injektif. Untuk surjeksi bijektif, keunikan tidak bergantung pada asumsi pilihan tambahan.

**Epistemologi.** Kesamaan $g\circ f=I_A$ dan $f\circ g=I_B$ merupakan kondisi yang harus dibuktikan terpisah. Kita tidak boleh menyimpulkan persamaan kedua hanya karena persamaan pertama terlihat masuk akal. Teorema keunikan baru berlaku ketika kedua persamaan tersedia.

Sumber bahasa: [Etymonline, inverse](https://www.etymonline.com/word/inverse). Acuan matematika: R1 §14.2 hlm. 353 dan latihan 2 hlm. 358; R4 Bab 3 latihan 23–26 hlm. 53. Penjelasan kasus kosong dan syarat pilihan adalah perincian fondasional tambahan.

## 4. Pembatasan domain, cabang invers, dan uji garis horizontal

Kita telah mengetahui syarat untuk mempunyai invers dua sisi. Tetapi banyak fungsi yang berguna, misalnya kuadrat, tidak bijektif pada seluruh domain alaminya.

Cara mengatasinya bukan mengganti aturan hitung sesuka hati. Kita dapat membatasi domain atau memilih kodomain yang sesuai dengan citra.

Kata *restriksi* berasal dari Latin *restringere*, dengan gagasan mengikat atau membatasi. Dalam matematika, restriksi domain berarti memakai aturan fungsi yang sama, tetapi hanya pada masukan terpilih.

Misalkan $f:A\to B$ dan $D\subseteq A$. Restriksi $f|_D$ memiliki domain D dan nilai $f|_D(x)=f(x)$ pada setiap x di D. Kodomain dapat dipertahankan B; jika hendak membentuk bijeksi ke citra, tuliskan secara eksplisit fungsi dari D ke $f(D)$.

### 4.1 Cabang kuadrat dan akar

Untuk $f(x)=x^2-5$ pada seluruh real, masukan berlawanan tanda memberi hasil sama. Agar dapat dibalik, ambil salah satu domain berikut.

```math
f_+:[0,\infty)\to[-5,\infty),\qquad f_+(x)=x^2-5.
```

```math
f_-:(-\infty,0]\to[-5,\infty),\qquad f_-(x)=x^2-5.
```

Masing-masing bijektif: pada domain taknegatif, persamaan $x^2=y+5$ mempunyai tepat satu solusi taknegatif. Pada domain takpositif, persamaan itu mempunyai tepat satu solusi takpositif.

Kedua inversnya berbeda:

```math
f_+^{-1}(y)=\sqrt{y+5},\qquad
f_-^{-1}(y)=-\sqrt{y+5}.
```

Misalnya hasil 11 mungkin berasal dari x=4 atau x=-4 menurut cabang yang dipilih. Pada hasil -5, kedua cabang bertemu di x=0.

Mengapa tidak langsung menulis $f^{-1}(y)=\pm\sqrt{y+5}$? Untuk y>-5, simbol itu memberi dua kemungkinan, bukan tepat satu nilai fungsi. Kedua solusi adalah himpunan prapeta suatu unsur; bukan sebuah fungsi invers tunggal pada domain awal.

Salah satu komposisi yang sering keliru ialah $\sqrt{x^2}=|x|$, bukan x untuk setiap real. Hanya jika domain dibatasi pada x taknegatif hasilnya sama dengan x.

### 4.2 Domain dan citra invers

Jika $f:A\to B$ bijektif, maka $f^{-1}:B\to A$. Jadi domain invers adalah kodomain f (sekaligus citra f), sedangkan citra invers adalah domain f.

Contoh fungsi $m:[-1,4]\to[-1,14]$ dengan $m(x)=3x+2$. Nilai minimum terjadi pada x=-1 dan nilai maksimum pada x=4; setiap y di interval sasaran mempunyai prapeta $x=(y-2)/3$ di interval asal.

```math
m^{-1}:[-1,14]\to[-1,4],\qquad m^{-1}(y)=\frac{y-2}{3}.
```

Meskipun rumus $(y-2)/3$ masuk akal bagi semua bilangan real, fungsi invers yang kita definisikan di sini hanya menerima y di [-1,14]. Mengabaikan batas itu berarti mengganti fungsi.

Contoh lainnya: fungsi eksponensial $a^x$ dengan $a>0$ dan $a\ne1$ memetakan real secara bijektif ke bilangan real positif; logaritma dengan basis a memetakan kembali. Kita akan membuktikan sifat eksponensial dan logaritma pada bab masing-masing; sekarang contoh ini hanya memperlihatkan pertukaran domain dan citra sebagaimana R1 §14.2.

Contoh penting lain ialah tangen. Dari Basic Math kita mengenal bahwa $\tan x$ naik ketat pada interval $(-\pi/2,\pi/2)$, dan citranya seluruh real. Bila interval itulah yang dijadikan domain, inversnya dinamakan $\arctan:\mathbb R\to(-\pi/2,\pi/2)$. Tanpa memilih satu cabang, nilai tangen berulang setiap $\pi$, sehingga tidak injektif pada domain alaminya.

Misalnya $\tan(\pi/4)=1$, sehingga $\arctan(1)=\pi/4$. Sudut $5\pi/4$ juga bertangen 1, tetapi bukan nilai $\arctan(1)$ dalam konvensi cabang ini. Invers trigonometri akan didalami lagi pada bab yang sesuai.

Perhatikan pula **prapeta himpunan**. Untuk fungsi sembarang $f:A\to B$, notasi $f^{-1}(E)$ sering digunakan untuk himpunan

```math
\{x\in A:f(x)\in E\},\qquad E\subseteq B.
```

Himpunan ini selalu dapat dibentuk sekalipun f tidak memiliki fungsi invers. Sebagai contoh, jika $q(x)=x^2$, maka prapeta himpunan $\{9\}$ adalah $\{-3,3\}$. Jangan menafsirkan prapeta himpunan sebagai evaluasi invers dua sisi.

### 4.3 Uji garis horizontal dan grafik invers

Dalam grafik fungsi f, titik $(x,y)$ memenuhi $y=f(x)$. Garis horizontal pada tinggi y memuat semua titik grafik yang hasilnya y.

Jika garis horizontal menyentuh dua titik grafik yang berbeda, kedua absisnya berbeda dan hasilnya sama. Maka f tidak injektif. Sebaliknya, jika f tidak injektif, ada dua masukan berbeda dengan hasil sama; keduanya berada pada satu garis horizontal.

Dengan demikian, untuk fungsi real, **uji garis horizontal adalah cara geometris membaca injektivitas**: setiap garis horizontal boleh memotong grafik paling banyak satu titik.

Untuk surjektivitas onto kodomain B, setiap garis horizontal pada tinggi $y\in B$ perlu memotong grafik setidaknya satu titik. Jika kedua kondisi terpenuhi, setiap tinggi di B mempunyai tepat satu titik.

Jika f bijektif, grafik invers diperoleh dengan menukar koordinat setiap pasangan:

```math
(x,y)\in\operatorname{grafik}(f)
\iff
(y,x)\in\operatorname{grafik}(f^{-1}).
```

Menukar koordinat merupakan refleksi terhadap garis $y=x$. Jadi grafik invers adalah pencerminan grafik f terhadap garis tersebut, dengan domain dan citra yang bertukar.

Contoh: pada fungsi $p(x)=2x+5$, titik $(0,5)$ berubah menjadi $(5,0)$ pada invers. Titik $(3,11)$ berubah menjadi $(11,3)$. Kemiringan invers $1/2$, dan rumusnya $p^{-1}(y)=(y-5)/2$.

### 4.4 Kapan fungsi naik atau turun dapat dibalik?

Fungsi disebut **naik ketat** pada domain berurutan apabila $x_1<x_2$ selalu mengakibatkan $f(x_1)<f(x_2)$. Fungsi turun ketat menggunakan ketaksamaan hasil yang terbalik.

Keduanya injektif. Jika dua masukan berbeda, salah satunya lebih kecil. Nilai hasilnya harus berbeda, berdasarkan definisi. Maka, dengan memilih kodomain sama dengan citra fungsi tersebut, kita memperoleh sebuah bijeksi.

Namun kenaikan takketat (boleh datar) tidak cukup. Fungsi $c(x)=7$ merupakan fungsi takmenurun, tetapi bukan injeksi apabila domain memuat dua masukan atau lebih.

Khusus fungsi naik ketat dan bijektif, inversnya juga naik ketat. Bila $y_1<y_2$ dan $x_i=f^{-1}(y_i)$, kemungkinan $x_1\ge x_2$ akan menghasilkan $f(x_1)\ge f(x_2)$, bertentangan dengan urutan y. Untuk fungsi turun ketat, inversnya turun ketat dengan argumen serupa.

Kita belum mengatakan bahwa setiap fungsi injektif harus naik atau turun pada domain sembarang. Misalnya fungsi pada $\{1,2,3\}$ yang memberikan hasil $1,4,2$ injektif, tetapi tidak naik ketat maupun turun ketat.

**Dasar pengetahuan.** Sketsa titik memberi intuisi tentang pembalikan koordinat, tetapi tidak menjamin fungsi invers ada. Kita membuktikannya dengan injektivitas, surjektivitas dan domain yang tepat. Bukti sifat kontinu dan monoton dari fungsi yang lebih umum akan memerlukan perangkat tambahan.

Sumber bahasa: [Etymonline, restrict](https://www.etymonline.com/word/restrict). Acuan matematika: R1 §14.2 hlm. 353; R4 Bab 3 hlm. 46–47 dan Bab 4 hlm. 57–59 untuk grafik dan kriteria pasangan. R7 Bab VI §1 hlm. 273–289 merupakan acuan pendalaman fungsi dan grafik pada peta kurikulum.

## 5. Membalik komposisi dan hukum pembatalan

Misalkan $f:A\to B$ serta $g:B\to C$ adalah bijeksi. Komposisi $g\circ f:A\to C$ melakukan f lebih dulu, kemudian g.

Bila hasil akhir diketahui, kita perlu membatalkan operasi terakhir terlebih dahulu.

Contoh: pilih $f(x)=3x-2$ dan $g(t)=t+8$, masing-masing dari real ke real. Maka

```math
(g\circ f)(x)=3x+6.
```

Invers langsungnya adalah $(y-6)/3$. Sekarang lakukan dua pembalikan:

```math
g^{-1}(y)=y-8,\qquad
f^{-1}(t)=\frac{t+2}{3}.
```

```math
f^{-1}(g^{-1}(y))=\frac{(y-8)+2}{3}
=\frac{y-6}{3}.
```

Jika kita membalik f terlebih dahulu, lalu g, hasilnya $(y+2)/3-8=(y-22)/3$, yang berbeda.

### 5.1 Teorema invers komposisi

Untuk bijeksi $f:A\to B$ dan $g:B\to C$, berlaku

```math
(g\circ f)^{-1}=f^{-1}\circ g^{-1}.
```

Buktikan dengan memeriksa kedua komposisi. Calon invers $h=f^{-1}\circ g^{-1}$ bertipe $C\to A$.

```math
\begin{aligned}
h\circ(g\circ f)
&=(f^{-1}\circ g^{-1})\circ(g\circ f)\\
&=f^{-1}\circ I_B\circ f\\
&=I_A.
\end{aligned}
```

```math
\begin{aligned}
(g\circ f)\circ h
&=(g\circ f)\circ(f^{-1}\circ g^{-1})\\
&=g\circ I_B\circ g^{-1}\\
&=I_C.
\end{aligned}
```

Jadi h merupakan invers dua sisi. Keunikan invers memastikan h adalah invers yang diminta.

Untuk tiga bijeksi yang tipenya cocok, misalnya $f:A\to B$, $g:B\to C$, $h:C\to D$, urutan pembalikannya adalah

```math
(h\circ g\circ f)^{-1}=f^{-1}\circ g^{-1}\circ h^{-1}.
```

Pola ini dapat diteruskan untuk rantai berhingga dengan induksi pada banyaknya fungsi.

### 5.2 Pembatalan di sebelah kiri dan kanan

Untuk persamaan bilangan $ca=cb$, kita dapat membagi dengan c asalkan c tidak nol. Untuk fungsi, kondisi pembatalan berhubungan dengan kehilangan informasi.

Jika $f,g:A\to B$ dan $h:B\to C$ injektif, serta $h\circ f=h\circ g$, maka f=g.

Bukti: untuk sembarang x dalam A, kita mengetahui $h(f(x))=h(g(x))$. Karena h injektif, $f(x)=g(x)$. Hal ini berlaku untuk semua x, sehingga kedua fungsi sama.

Injektivitas h diperlukan dalam pernyataan umum. Misalkan $A=\{0\}$, $B=\{1,2\}$, $C=\{7\}$, f(0)=1, g(0)=2, dan h selalu 7. Kedua komposisi sama, padahal f dan g berbeda.

Pembatalan di sebelah kanan mempunyai syarat berbeda. Jika $p:C\to A$ surjektif dan $f,g:A\to B$, maka

```math
f\circ p=g\circ p\quad\Longrightarrow\quad f=g.
```

Ambil sembarang $x\in A$. Karena p surjektif, ada $z\in C$ dengan $p(z)=x$. Persamaan komposisi memberi

```math
f(x)=f(p(z))=g(p(z))=g(x).
```

Jika p tidak surjektif, persamaan komposisi hanya menjamin kesamaan f dan g pada citra p. Contoh $C=\{0\}$, $A=\{a,b\}$, $B=\{1,2\}$, p(0)=a. Definisikan f(a)=g(a)=1, f(b)=1, g(b)=2. Kedua komposisi sama tetapi f dan g berbeda.

Jika fungsi pembatal bijektif, invers dua sisi tersedia sehingga pembatalan kiri maupun kanan juga dapat dibuktikan dengan mengomposisikan invers pada sisi yang sama (R1 §14.2 latihan 1).

### 5.3 Mengenali syarat pembatalan dari sifat komposisi

Jika $g\circ f$ injektif, maka f pasti injektif. Jika $f(x)=f(y)$, terapkan g; injektivitas komposisi memberi x=y.

Jika $g\circ f$ surjektif ke C, maka g pasti surjektif ke C. Setiap $c\in C$ tercapai sebagai $g(f(x))$, sehingga merupakan hasil g pada suatu masukan di B.

Konvers tidak berlaku tanpa syarat tambahan. f injektif saja belum membuat komposisi injektif, dan g surjektif saja belum membuat komposisi surjektif. Jika kedua fungsi injektif, komposisinya injektif. Jika keduanya surjektif, komposisinya surjektif. Dengan demikian komposisi dua bijeksi adalah bijeksi.

**Epistemologi.** Sebuah persamaan komposisi adalah klaim tentang semua masukan pada domain yang sama. Hukum pembatalan mengandung syarat karena fungsi dapat menggabungkan informasi atau tidak mencapai sebagian sasaran. Jangan membatalkan simbol secara formal sebelum memeriksa sifat fungsi dan tipe komposisi.

Acuan matematika: R1 §14.2 hlm. 357–359, latihan 1 dan 8; R4 Bab 3 latihan 23–26 hlm. 53.

## 6. Invers pemetaan dua komponen melalui sistem linear

Selama ini contoh invers sering melibatkan satu bilangan. Tetapi definisinya berlaku untuk fungsi dengan masukan dan hasil berupa pasangan, sebagaimana dibahas di Basic Math.

Misalkan $F:\mathbb R^2\to\mathbb R^2$ dengan

```math
F(x,y)=(4x+y,\ x-2y).
```

Untuk membalik pemetaan tersebut, beri nama komponen hasil u dan v. Kita ingin memperoleh x dan y dari pasangan hasil $(u,v)$.

```math
u=4x+y,\qquad v=x-2y.
```

Kalikan persamaan pertama dengan 2, lalu tambahkan persamaan kedua:

```math
2u+v=9x,\qquad x=\frac{2u+v}{9}.
```

Substitusikan ke $y=u-4x$:

```math
y=u-4\frac{2u+v}{9}=\frac{u-4v}{9}.
```

Kandidat invers adalah

```math
F^{-1}(u,v)=\left(\frac{2u+v}{9},\frac{u-4v}{9}\right).
```

Untuk memeriksa $F^{-1}\circ F$, ganti u dan v dengan $4x+y$ serta $x-2y$:

```math
\begin{aligned}
F^{-1}(F(x,y))
&=\left(\frac{2(4x+y)+(x-2y)}9,
\frac{(4x+y)-4(x-2y)}9\right)\\
&=(x,y).
\end{aligned}
```

Untuk memeriksa $F\circ F^{-1}$, substitusikan kembali kandidat x dan y:

```math
\begin{aligned}
F(F^{-1}(u,v))
&=\left(\frac{4(2u+v)+(u-4v)}9,
\frac{(2u+v)-2(u-4v)}9\right)\\
&=(u,v).
\end{aligned}
```

Jadi F memang bijektif dan fungsi tersebut invers dua sisinya. Sebagai cek numerik, $F(3,-2)=(10,7)$ dan $F^{-1}(10,7)=(3,-2)$.

Tidak semua fungsi dari pasangan ke bilangan real dapat dibalik. Misalnya $S(x,y)=x+y$ memberi hasil sama untuk $(1,2)$ dan $(2,1)$. Serat di atas t adalah garis $y=t-x$. Mengetahui satu nilai t belum menentukan pasangan awal. Pemetaan proyeksi $P(x,y)=x$ juga menghilangkan informasi y.

Sifat dua contoh itu dibuktikan dari benturan nyata. Jangan membuat klaim umum bahwa setiap pemetaan dari himpunan pasangan real ke real mustahil injektif tanpa menetapkan asumsi tambahan; dimensi geometris saja tidak cukup menjadi bukti untuk fungsi sembarang.

### 6.1 Bentuk umum

Untuk bilangan real a,b,c,d, pertimbangkan pemetaan

```math
T(x,y)=(ax+by,\ cx+dy).
```

Dari hasil $(u,v)$, kita perlu menyelesaikan sistem

```math
ax+by=u,\qquad cx+dy=v.
```

Eliminasi y dengan mengalikan persamaan pertama dengan d, persamaan kedua dengan b, lalu mengurangkan:

```math
(ad-bc)x=du-bv.
```

Eliminasi x dengan cara yang sepadan:

```math
(ad-bc)y=av-cu.
```

Tuliskan $\Delta=ad-bc$. Bilangan ini disebut determinan matriks koefisien berorde dua, yang telah diperkenalkan pada [Basic Math](../basic-math/README.md).

Jika $\Delta\ne0$, terdapat kandidat unik

```math
T^{-1}(u,v)=
\left(\frac{du-bv}{\Delta},\frac{av-cu}{\Delta}\right).
```

Substitusi kembali pada persamaan awal memberi u dan v, karena

```math
a(du-bv)+b(av-cu)=\Delta u,
```

```math
c(du-bv)+d(av-cu)=\Delta v.
```

Karena pembagian dengan $\Delta$ sah, solusi ada dan tunggal untuk setiap $(u,v)\in\mathbb R^2$. Jadi T bijektif.

Jika $\Delta=0$, kita tidak dapat membagi dengan bilangan tersebut. Apakah mungkin masih ada invers?

Bila $(a,b)\ne(0,0)$, ambil vektor tak nol $(-b,a)$. Komponen pertamanya setelah menerapkan T menjadi $a(-b)+ba=0$. Komponen keduanya $c(-b)+da=\Delta=0$. Maka T memetakan vektor tak nol ini dan vektor nol ke $(0,0)$; T tidak injektif.

Jika baris pertama nol tetapi baris kedua $(c,d)$ tak nol, ambil vektor $(-d,c)$. Pemetaan T lagi-lagi memberi nol. Jika kedua baris nol, setiap masukan menghasilkan nol.

Jadi $\Delta=0$ selalu menyebabkan pemetaan tidak injektif. Bahkan, citranya bukan seluruh bidang: jika baris pertama tak nol, baris kedua merupakan kelipatan baris pertama sehingga hasil memenuhi hubungan linear $v=ku$ untuk suatu konstanta k. Jika baris pertama nol, seluruh hasil mempunyai u=0.

**Kesimpulan.** Pada pemetaan linear dua komponen, determinan tidak nol tepat merupakan syarat untuk mempunyai invers dua sisi.

### 6.2 Translasi sebelum atau sesudah pemetaan linear

Pertimbangkan $G(x,y)=(2x-3y+5,\ x+y-1)$. Tetapkan $U=u-5$ dan $V=v+1$. Kini sistemnya

```math
2x-3y=U,\qquad x+y=V.
```

Determinan $2(1)-(-3)(1)=5$. Maka

```math
x=\frac{U+3V}{5},\qquad
y=\frac{2V-U}{5}.
```

Sesudah mengganti U,V, invers G ialah

```math
G^{-1}(u,v)=
\left(\frac{u+3v-2}{5},\frac{-u+2v+7}{5}\right).
```

Misalnya $G(4,-1)=(16,2)$, dan rumus invers tersebut menghasilkan kembali $(4,-1)$. Untuk pembuktian umum, sistem linear memiliki satu solusi untuk setiap U,V, sehingga invers itu sah untuk setiap u,v real.

Pemetaan demikian dinamakan afin: bagian linearnya diikuti penambahan konstanta atau translasi. Kita tidak membutuhkan teori transformasi linear lengkap untuk membalik contoh dua komponen ini; Aljabar Linear kelak memperluas argumen ke dimensi lebih tinggi.

### Asal kata dan dasar pengetahuan

Istilah *eliminasi* menggambarkan tindakan menyingkirkan sebuah peubah dari satu persamaan. Determinan adalah nama operasi yang mengambil satu bilangan dari susunan koefisien persegi. Dalam kasus 2 × 2, nilai itu mengungkap kapan eliminasi memberi satu solusi unik.

Kita tidak menyimpulkan keberadaan invers dari gambar atau dari satu uji numerik. Bukti umum memeriksa solusi seluruh pasangan dan memperlihatkan apa yang gagal pada determinan nol.

Acuan matematika: R1 §14.2 latihan 3–5 hlm. 358 dan materi determinan Bab 17 di Basic Math; R7 Bab VI §1 hlm. 273–289 sebagai acuan sintesis fungsi.

## 7. Pemetaan faktor melalui serat

Fungsi injektif tidak menyatukan dua masukan berbeda. Bagaimana bila fungsi tidak injektif, tetapi kita ingin menghitung informasi lain hanya dari hasil fungsi tersebut?

Ambil $f:A\to B$. Untuk $y\in B$, **serat** (*fiber*) di atas y adalah himpunan semua masukan yang dipetakan ke y:

```math
S_y=\{x\in A:f(x)=y\}.
```

Serat boleh kosong, mempunyai satu unsur, atau banyak unsur. Istilah serat menggambarkan kumpulan masukan yang menuju satu sasaran; tidak ada asumsi bentuk fisik.

Misalkan $f:\mathbb R\to[0,\infty)$ dengan $f(x)=x^2$. Serat di atas 9 adalah $\{-3,3\}$, serat di atas 0 adalah $\{0\}$.

Jika kita ingin mengetahui $g(x)=x^4+3x^2$ hanya dari $f(x)$, itu mungkin. Untuk y=f(x), berlaku

```math
g(x)=y^2+3y.
```

Definisikan $h:[0,\infty)\to\mathbb R$ dengan $h(y)=y^2+3y$. Maka

```math
g=h\circ f.
```

Sebaliknya, jika kita ingin mengetahui $g(x)=x$ dari hasil kuadrat, itu mustahil: pada serat $\{-3,3\}$, g memberikan dua hasil berbeda. Satu masukan y=9 bagi h tidak dapat menghasilkan 3 dan -3 sekaligus.

### 7.1 Syarat perlu

Misalkan $f:A\to B$ dan $g:A\to C$. Jika ada fungsi $h:B\to C$ sedemikian sehingga $g=h\circ f$, maka

```math
f(x_1)=f(x_2)\quad\Longrightarrow\quad g(x_1)=g(x_2).
```

Buktinya langsung: terapkan h pada kedua hasil f yang sama. Karena masing-masing nilai h adalah g, kedua nilai g sama.

Artinya, jika g dapat dihitung melalui f, g harus konstan pada setiap serat f. Kata konstan di sini berarti nilainya sama di dalam serat tertentu, bukan bahwa g harus satu nilai pada seluruh A.

### 7.2 Syarat cukup pada citra

Anggap sekarang kondisi serat tersebut berlaku: bila $f(x_1)=f(x_2)$, maka $g(x_1)=g(x_2)$.

Untuk setiap $y\in f(A)$, ada setidaknya satu x dengan $f(x)=y$. Definisikan

```math
h_0(y)=g(x)\quad\text{untuk suatu }x\text{ dengan }f(x)=y.
```

Apakah definisi ini bergantung pada pilihan x? Misalkan $x_1$ dan $x_2$ sama-sama menghasilkan y. Maka $f(x_1)=f(x_2)$, sehingga menurut asumsi $g(x_1)=g(x_2)$. Dengan demikian setiap cara menentukan x memberikan nilai g yang sama.

Ini alasan bahwa $h_0:f(A)\to C$ terdefinisi dengan baik. Karena $h_0(f(x))=g(x)$, kita memperoleh faktorisasi, yakni

```math
g=h_0\circ f_A,
```

dengan $f_A:A\to f(A)$ merupakan aturan f yang sama dengan kodomain dipersempit ke citranya.

h0 unik pada $f(A)$. Memang, setiap fungsi lain k yang memenuhi $k(f(x))=g(x)$ harus mempunyai nilai $k(y)=g(x)$ untuk suatu x yang menuju y, sehingga $k(y)=h_0(y)$.

Perhatikan bahwa untuk mendefinisikan nilai h0, kita tidak perlu memilih **satu prapeta khusus** secara serentak untuk semua serat: hasil g telah diketahui unik pada masing-masing serat.

### 7.3 Memperluas ke seluruh B

Bila f surjektif, $f(A)=B$, sehingga h0 sudah merupakan fungsi $h:B\to C$ yang unik.

Bila f tidak surjektif, kita dapat memperluas h0 ke B dengan menentukan nilai pada unsur yang tidak tercapai. Jika $C\ne\varnothing$, pilih $c_0\in C$ dan tetapkan $h(y)=c_0$ untuk semua y di luar citra.

Perluasan ini tidak selalu unik. Dalam contoh $f(x)=x^2$ dengan kodomain seluruh real dan $g(x)=x^4+3x^2$, nilai h untuk y taknegatif terpaksa $y^2+3y$. Pada y negatif, h boleh bernilai apa saja yang sah dalam C karena f tidak pernah menghasilkan bilangan negatif.

Jika C kosong, fungsi g hanya dapat ada apabila A kosong. Maka $f(A)$ juga kosong. Dalam keadaan itu $h_0:\varnothing\to\varnothing$ ada, tetapi perluasan $h:B\to\varnothing$ hanya ada apabila B kosong. Inilah pengecualian penting jika menyatakan teorema faktor untuk kodomain B sembarang.

### 7.4 Menghubungkan dengan fungsi invers dan kehilangan informasi

Jika f bijektif, setiap serat mempunyai satu unsur. Karena itu setiap g dengan domain A dapat difaktorkan melalui f secara unik:

```math
h=g\circ f^{-1},\qquad g=h\circ f.
```

Bila f tidak injektif, bukan semua g yang dapat difaktorkan. Namun g tertentu masih dapat dihitung dari hasil f jika g tidak membedakan masukan yang telah digabungkan f.

Contoh diskret: ambil $A=\{a,b,c,d\}$, $B=\{0,1\}$, $C=\{10,20\}$, serta tabel

| x | $f(x)$ | $g(x)$ |
|---|---:|---:|
| a | 0 | 10 |
| b | 0 | 10 |
| c | 1 | 20 |
| d | 1 | 20 |

Karena nilai g sama pada serat $\{a,b\}$ dan pada serat $\{c,d\}$, fungsi faktor h ada: $h(0)=10$, $h(1)=20$. Bila kita ubah $g(b)$ menjadi 20, faktorisasi menjadi mustahil.

Kata *faktor* dalam bahasa aljabar biasanya mengingatkan pada perkalian. Dalam konteks ini, memfaktorkan sebuah pemetaan berarti menyatakan fungsi sebagai komposisi dari dua langkah. Yang penting adalah kesesuaian nilai terhadap serat, bukan membagi fungsi secara numerik.

Acuan matematika: R4 Bab 3 latihan 22 hlm. 52. Perincian fungsi faktor pada citra, keunikan, dan kasus kodomain kosong dinyatakan secara eksplisit untuk menjaga definisi.

## 8. Ringkasan cara membaca persoalan invers

Sebelum mencari rumus invers, ikuti urutan berikut.

1. Tuliskan domain dan kodomain fungsi awal.
2. Periksa injektivitas dan surjektivitas, atau tentukan apakah pembatasan domain diperlukan.
3. Cari prapeta y dengan menyelesaikan persamaan $f(x)=y$.
4. Pastikan kandidat merupakan fungsi terhadap seluruh kodomain yang ditetapkan.
5. Periksa kedua komposisi dan nyatakan domain invers.
6. Bila tujuan hanya mengembalikan masukan atau hanya mencapai keluaran, pisahkan invers kiri dan kanan.
7. Bila tujuan menghitung fungsi lain dari hasil f, periksa kondisi serat, bukan langsung mengasumsikan f mempunyai invers.

Konsep berikutnya adalah iterasi: mengomposisikan fungsi dengan dirinya, yang juga perlu dibedakan dari pangkat nilai fungsi. Pembahasan iterasi dan periode akan diberikan pada installment selanjutnya, bukan diselesaikan di sini.


## 9. Latihan bertahap

Kerjakan latihan tanpa membuka pembahasan. Nyatakan domain dan kodomain pada setiap fungsi yang baru kamu definisikan. Untuk klasifikasi, berikan alasan atau contoh penyangkal, bukan hanya jawaban ya/tidak.

### Kelompok A — Memeriksa injektivitas dan surjektivitas

1. $f:\{a,b,c\}\to\{1,2,3,4\}$ dengan $f(a)=3$, $f(b)=1$, dan $f(c)=4$. Tentukan citranya dan klasifikasikan f.

2. $f:\{a,b,c,d\}\to\{1,2,3\}$ dengan hasil berturut-turut 2,1,3,2. Apakah f injektif atau surjektif? Tulis setiap serat.

3. $p:\mathbb R\to\mathbb R$ diberikan oleh $p(x)=-4x+9$. Buktikan bijektivitasnya.

4. $q:\mathbb R\to\mathbb R$ diberikan oleh $q(x)=x^2-8$. Berikan penyangkal injektivitas dan surjektivitas. Tentukan citranya.

5. Ubah hanya kodomain q pada soal 4 agar q surjektif. Apakah q menjadi bijektif?

6. Ubah domain dan kodomain q agar q menjadi bijektif dengan memilih cabang takpositif.

7. Untuk $\mathbb N_0=\{0,1,2,\ldots\}$, klasifikasikan $f:\mathbb N_0\to\mathbb N_0$ yang ditentukan oleh $f(n)=2n+1$. Berikan satu sasaran yang tidak tercapai.

8. Misalkan A dan B masing-masing memuat lima unsur. Tunjukkan bahwa bila $f:A\to B$ injektif, f juga surjektif. Mengapa argumen menghitung ini tidak langsung berlaku pada himpunan tak berhingga?

### Kelompok B — Invers satu sisi dan keunikan

9. $f:\{p,q\}\to\{1,2,3\}$ dengan $f(p)=2$ dan $f(q)=3$. Tuliskan dua invers kiri yang berbeda, atau jelaskan mengapa tidak mungkin.

10. Untuk $f:\{p,q,r\}\to\{5,6\}$ dengan $f(p)=f(r)=5$ serta $f(q)=6$, tuliskan dua invers kanan dan buktikan tidak ada invers kiri.

11. Untuk $f:\{a\}\to\{1,2,3\}$ dengan $f(a)=2$, berapa banyak invers kiri? Apakah invers tersebut merupakan invers dua sisi?

12. Tentukan apakah fungsi kosong dari $\varnothing$ ke $\{z\}$ injektif, surjektif, dan memiliki invers kiri atau kanan.

13. Ulangi soal 12 untuk fungsi kosong dari $\varnothing$ ke $\varnothing$.

14. Misalkan $f:\mathbb R\to[2,\infty)$ diberikan oleh $f(x)=x^2+2$. Tulis dua invers kanan eksplisit. Tentukan hasil $g(f(-3))$ untuk invers kanan yang bernilai taknegatif.

15. Untuk $f:A\to B$, andaikan terdapat $L,R:B\to A$ dengan $L\circ f=I_A$ dan $f\circ R=I_B$. Buktikan $L=R$ tanpa membahas anggota satu per satu.

16. Jelaskan mengapa surjektivitas fungsi antara dua himpunan berhingga menjamin adanya invers kanan. Mengapa pernyataan ini membutuhkan perincian tambahan untuk himpunan sembarang?

### Kelompok C — Cabang, grafik, dan domain invers

17. $f:[-2,3]\to[-7,8]$ dengan $f(x)=3x-1$. Hitung inversnya dengan domain yang tepat, dan periksa kedua komposisi.

18. $f:[0,\infty)\to[-7,\infty)$ dengan $f(x)=x^2-7$. Hitung $f^{-1}(18)$.

19. Gunakan rumus pada soal 18 tetapi domainnya $(-\infty,0]$. Hitung invers pada hasil 18.

20. Selesaikan $\sqrt{x^2}=x$ untuk semua x real. Hubungkan jawaban dengan alasan akar kuadrat bukan invers kiri fungsi kuadrat pada seluruh real.

21. Fungsi $f(x)=x^2$ memiliki domain $\mathbb R$. Tentukan prapeta himpunan $E=[1,4]$. Apakah fungsi invers dua sisi ke citranya ada?

22. $f:[1,5]\to[4,16]$ diberikan oleh $f(x)=3x+1$. Tuliskan tiga titik grafik f dan pasangan titik yang bersesuaian pada grafik invers.

23. Grafik $y=x^2-3$ dipotong garis horizontal $y=6$. Tentukan semua titik potong. Apa kesimpulan tentang injektivitas pada real?

24. Jika suatu fungsi turun ketat pada interval dan kodomainnya sama dengan citra, buktikan inversnya turun ketat. Apakah keturunan takketat cukup?

### Kelompok D — Urutan pembalikan dan pembatalan

25. $f(x)=5x+1$ dan $g(x)=2x-4$ adalah bijeksi dari real ke real. Hitung $(g\circ f)^{-1}(16)$.

26. Dengan fungsi yang sama seperti soal 25, hitung $(f\circ g)^{-1}(16)$. Bandingkan jawaban dengan soal 25.

27. Gunakan tiga bijeksi $f(x)=x-3$, $g(x)=4x$, $h(x)=x+7$. Hitung invers dari $h\circ g\circ f$ melalui urutan pembalikan.

28. Misalkan h injektif dan $h(f(x))=h(g(x))$ untuk seluruh x dalam domain bersama f dan g. Buktikan f=g.

29. Buat contoh fungsi-fungsi pada himpunan kecil yang menunjukkan bahwa pembatalan di kiri bisa gagal bila fungsi pembatal tidak injektif. Jangan menggunakan contoh yang telah dijelaskan pada §5.

30. Tunjukkan bahwa bila $p:C\to A$ surjektif dan $f\circ p=g\circ p$, maka f=g. Jika p tidak surjektif, sampai di mana f dan g dijamin sama?

### Kelompok E — Membalik pemetaan dua komponen

31. $F(x,y)=(3x-2y,\ x+y)$ pada $\mathbb R^2$. Temukan inversnya. Gunakan invers untuk memulihkan pasangan $(1,2)$ dari hasil F.

32. $F(x,y)=(-2x,5y)$ pada $\mathbb R^2$. Hitung inversnya dan tentukan determinan matriks koefisien.

33. $F(x,y)=(x+4y,\ 3x+12y)$ pada $\mathbb R^2$. Temukan dua masukan berbeda dengan hasil sama, dan satu pasangan hasil yang tidak tercapai.

34. $F(x,y)=(0,2x-3y)$ pada $\mathbb R^2$. Berikan suatu vektor tak nol yang dipetakan ke nol, dan alasan mengapa F bukan surjektif.

35. $G(x,y)=(3x+y-2,\ 2x-y+4)$ pada $\mathbb R^2$. Hitung inversnya. Periksa pemulihan masukan $(2,-1)$ dari hasil G.

### Kelompok F — Pemetaan faktor melalui serat

36. $f:\mathbb R\to[0,\infty)$ dengan $f(x)=|x|$, dan $g:\mathbb R\to\mathbb R$ dengan $g(x)=x^2+6$. Cari $h$ sedemikian sehingga $g=h\circ f$.

37. $f:\mathbb R\to[0,\infty)$ dengan $f(x)=x^2$ dan $g(x)=x^3$. Buktikan bahwa tidak ada fungsi h yang memenuhi $g=h\circ f$.

38. Misalkan $f:\{a,b,c\}\to\{1,2,3\}$ dengan hasil 1,1,3; $g:\{a,b,c\}\to\{0,1\}$ dengan hasil 0,0,1. Tuliskan semua fungsi h pada himpunan $\{1,2,3\}$ sehingga $g=h\circ f$.

39. Misalkan $f:\mathbb R^2\to\mathbb R$ dengan $f(x,y)=x+y$ dan $g(x,y)=(x+y)^2-2$. Tunjukkan bahwa g dapat difaktorkan melalui f. Apakah fungsi $k(x,y)=x-y$ juga dapat difaktorkan melalui f?

40. Misalkan $f:A\to B$ surjektif dan $g:A\to C$ memenuhi syarat $f(x)=f(y)\Rightarrow g(x)=g(y)$. Buktikan adanya fungsi faktor $h:B\to C$ yang unik. Jelaskan sekali lagi mengapa syarat tersebut tidak membutuhkan pemilihan satu prapeta tertentu pada setiap serat.

## 10. Evaluasi penguasaan

Kerjakan sepuluh soal berikut secara mandiri. Target disarankan 8 dari 10 dengan alasan yang lengkap. Jika keliru pada soal tentang domain atau satu sisi, pelajari bagian terkait sebelum meneruskan.

1. Fungsi $f:\mathbb R\to\mathbb R$ diberikan oleh $f(x)=x^2+2$. Tentukan injektivitas, surjektivitas dan citranya. Tuliskan perubahan yang membuatnya bijektif.

2. Misalkan $f:\{a,b,c\}\to\{1,2\}$ memberi nilai 1,2,1. Buat invers kanan, lalu gunakan contoh untuk menunjukkan bahwa fungsi tersebut bukan invers kiri.

3. Buktikan bahwa fungsi bijektif memiliki tepat satu invers dua sisi. Gunakan definisi dan asosiativitas.

4. Apakah fungsi kosong dari $\varnothing$ ke $\{q\}$ mempunyai invers kiri? Jelaskan mengapa jawaban ini tidak bertentangan dengan pernyataan bahwa injeksi dari himpunan tak kosong mempunyai invers kiri.

5. Cari invers dari $f:[-4,0]\to[1,17]$ dengan $f(x)=x^2+1$. Periksa nilai invers pada hasil 10.

6. $f(x)=2x+7$ dan $g(x)=3x-5$, kedua-duanya bijeksi real. Hitung $(g\circ f)^{-1}(22)$ dan periksa hasil dengan substitusi.

7. Jika h injektif dan $h\circ f=h\circ g$, buktikan f=g. Berikan penyangkal bila injektivitas dihapus.

8. Hitung invers dari $T(x,y)=(2x+3y,\ x-y)$. Pulihkan masukan dari keluaran $(13,-1)$.

9. Tentukan apakah $F(x,y)=(4x-6y,\ -2x+3y)$ mempunyai invers dua sisi. Berikan bukti menggunakan suatu vektor tak nol.

10. Misalkan $f(x)=x^2$ dari real ke real dan $g(x)=2x^4-5x^2+1$. Tulis fungsi faktor h pada citra f. Apakah h unik bila domainnya diperluas menjadi seluruh real? Jelaskan.

## 11. Pembahasan latihan

### Kelompok A

**1.** Citra f adalah $\{1,3,4\}$. Ketiga masukan mempunyai hasil berbeda, sehingga injektif. Bilangan 2 berada dalam kodomain tetapi tidak tercapai; fungsi tidak surjektif, jadi bukan bijeksi.

**2.** Serat di atas 1 adalah $\{b\}$, di atas 2 adalah $\{a,d\}$, dan di atas 3 adalah $\{c\}$. Semua serat tak kosong; fungsi surjektif. Serat 2 memuat dua masukan berbeda, sehingga tidak injektif.

**3.** Jika $p(x_1)=p(x_2)$, maka $-4x_1+9=-4x_2+9$. Karena -4 tak nol, $x_1=x_2$. Untuk setiap hasil real y, masukan $x=(9-y)/4$ adalah real dan $p((9-y)/4)=y$. Maka p bijektif.

**4.** $q(2)=-4=q(-2)$ tetapi kedua masukan berbeda. Nilai q tidak kurang dari -8, sehingga -9 tidak tercapai. Untuk setiap $y\ge-8$, ambil $x=\sqrt{y+8}$; hasilnya y. Jadi citra tepat $[-8,\infty)$.

**5.** Pilih kodomain $[-8,\infty)$. Bukti ketercapaian setiap y diberikan pada soal 4. Pasangan 2 dan -2 masih bertabrakan; fungsi surjektif tetapi bukan bijektif.

**6.** Pilih $q:(-\infty,0]\to[-8,\infty)$. Untuk setiap hasil y, solusi takpositif dari $x^2=y+8$ hanya $x=-\sqrt{y+8}$. Jadi setiap y mempunyai tepat satu prapeta, sehingga q bijektif.

**7.** Jika $2n+1=2m+1$, maka n=m; injektif. Citra berisi bilangan bulat positif ganjil. Sasaran 0 atau 2 tidak tercapai. Maka tidak surjektif.

**8.** Lima masukan berbeda dari A memiliki lima hasil berbeda karena f injektif. Hasilnya merupakan lima unsur di B yang juga berukuran lima, sehingga citra f sama dengan B. Pada himpunan tak berhingga, kita dapat memetakan setiap masukan ke hasil berbeda tetapi melewatkan beberapa sasaran, misalnya $n\mapsto n+1$ pada $\mathbb N_0$.

### Kelompok B

**9.** Semua invers kiri g harus memberi $g(2)=p$ dan $g(3)=q$. Tetapkan $g_1(1)=p$ atau $g_2(1)=q$. Kedua pilihan menghasilkan $g_i(f(p))=p$ dan $g_i(f(q))=q$, tetapi g1 dan g2 berbeda pada 1.

**10.** Pilih $g_1(5)=p$, $g_1(6)=q$; atau $g_2(5)=r$, $g_2(6)=q$. Keduanya memenuhi $f\circ g_i=I_{\{5,6\}}$. Invers kiri mustahil: $f(p)=f(r)=5$ dengan p≠r. Jika invers kiri ada, menerapkannya pada hasil 5 yang sama akan memaksa p=r.

**11.** Hanya ada satu fungsi $g:\{1,2,3\}\to\{a\}$, yaitu g selalu a. Fungsi itu memenuhi $g(f(a))=a$. Namun $f(g(1))=2\ne1$, sehingga bukan invers kanan dan bukan invers dua sisi.

**12.** Fungsi kosong injektif secara vakum karena tidak ada pasangan masukan yang melanggar definisi. Tidak surjektif karena z tidak tercapai. Invers kiri ataupun kanan harus berupa fungsi dari $\{z\}$ ke himpunan kosong, yang tidak ada.

**13.** Fungsi kosong dari himpunan kosong ke dirinya bijektif. Ia adalah identitas himpunan kosong, dan satu-satunya fungsi bertipe itu. Maka ia merupakan invers kiri, kanan, dan dua sisi dirinya sendiri.

**14.** Kedua invers kanan adalah $g_+(y)=\sqrt{y-2}$ dan $g_-(y)=-\sqrt{y-2}$, dengan domain $[2,\infty)$. Masing-masing memenuhi $f(g_\pm(y))=y$. Untuk x=-3, f(-3)=11 dan $g_+(11)=3$, bukan -3.

**15.** Gunakan identitas dan asosiativitas:

```math
L=L\circ I_B=L\circ(f\circ R)
=(L\circ f)\circ R=I_A\circ R=R.
```

Maka kedua fungsi sama.

**16.** Untuk setiap unsur B, surjektivitas menjamin satu atau lebih prapeta. Pilih satu prapeta dari tiap serat. Karena B berhingga, proses pilihan hanya memerlukan langkah berhingga. Fungsi g yang terbentuk memenuhi $f(g(y))=y$. Untuk keluarga serat tak berhingga, pembentukan pilihan serentak secara umum merupakan masalah aksioma pilihan; untuk contoh konkret kita dapat memberikan formula atau konstruksi eksplisit.

### Kelompok C

**17.** Dari $y=3x-1$ diperoleh $x=(y+1)/3$. Untuk $y\in[-7,8]$, kandidat x berada di [-2,3]. Jadi $f^{-1}:[-7,8]\to[-2,3]$ dengan rumus tersebut. Cek:

```math
f^{-1}(f(x))=\frac{3x-1+1}{3}=x,\qquad
f(f^{-1}(y))=3\frac{y+1}{3}-1=y.
```

**18.** Karena cabang x taknegatif, inversnya $\sqrt{y+7}$. Pada y=18, nilai invers adalah $\sqrt{25}=5$; fungsi asal mengembalikan $25-7=18$.

**19.** Karena cabang takpositif, inversnya $-\sqrt{y+7}$. Pada y=18, hasil -5. Kuadrat -5 juga 25, sehingga nilai fungsi asalnya 18.

**20.** Akar kuadrat utama selalu tidak negatif. Maka $\sqrt{x^2}=|x|=x$ tepat ketika $x\ge0$. Untuk x negatif, kuadrat menghilangkan tanda awal. Komposisi akar kuadrat setelah kuadrat bukan identitas pada seluruh real.

**21.** Prapetanya adalah $\{x:1\le x^2\le4\}=[-2,-1]\cup[1,2]$. Fungsi kuadrat pada real bukan injektif walaupun kodomain dipilih sama dengan citranya; invers dua sisi tidak ada.

**22.** Tiga titik contoh grafik asal: $(1,4)$, $(3,10)$, $(5,16)$. Titik grafik invers: $(4,1)$, $(10,3)$, $(16,5)$. Keduanya terhubung dengan refleksi terhadap diagonal $y=x$.

**23.** Persamaan $x^2-3=6$ memberi $x=\pm3$. Titik potong adalah $(-3,6)$ dan $(3,6)$. Satu garis horizontal memotong pada dua absis berbeda, sehingga fungsi tidak injektif pada real.

**24.** Karena turun ketat, fungsi injektif. Dengan kodomain citra, fungsi juga surjektif sehingga mempunyai invers. Ambil $y_1<y_2$ di citra dan $x_i=f^{-1}(y_i)$. Apabila $x_1\le x_2$, sifat turun ketat atau kasus kesamaan akan memaksa $f(x_1)\ge f(x_2)$, bertentangan dengan $y_1<y_2$. Jadi $x_1>x_2$; invers turun ketat. Keturunan takketat tidak cukup karena bagian datar dapat menimbulkan benturan.

### Kelompok D

**25.** Komposisi $g(f(x))=2(5x+1)-4=10x-2$. Untuk hasil 16, selesaikan $10x-2=16$, jadi $x=18/10=9/5$. Dengan urutan invers, $g^{-1}(16)=10$, lalu $f^{-1}(10)=(10-1)/5=9/5$.

**26.** Komposisi $f(g(x))=5(2x-4)+1=10x-19$. Untuk hasil 16, $10x=35$ sehingga $x=7/2$. Hasil berbeda karena urutan komposisinya berbeda.

**27.** Invers h melakukan pengurangan 7, kemudian invers g membagi 4, kemudian invers f menambahkan 3. Maka

```math
(h\circ g\circ f)^{-1}(y)=\frac{y-7}{4}+3=\frac{y+5}{4}.
```

Cek komposisi asal: $h(g(f(x)))=4(x-3)+7=4x-5$.

**28.** Untuk sembarang x, persamaan $h(f(x))=h(g(x))$ memberi dua masukan h yang menghasilkan keluaran sama. Karena h injektif, $f(x)=g(x)$. Equality ini untuk semua x dan fungsi bertipe sama, maka f=g.

**29.** Contoh: ambil domain $\{p,q\}$, himpunan tengah $\{0,1\}$, dan sasaran $\{7,8\}$. Definisikan h(0)=h(1)=7, f selalu 0, dan g selalu 1. Kedua komposisi menghasilkan fungsi konstan 7, tetapi f dan g berbeda.

**30.** Untuk setiap $a\in A$, pilih $c\in C$ yang memenuhi $p(c)=a$. Maka $f(a)=f(p(c))=g(p(c))=g(a)$. Jadi f=g. Jika p tidak surjektif, argumen tersebut hanya berlaku bagi $a\in p(C)$; pada unsur di luar citra, nilai f dan g belum ditentukan oleh persamaan komposisi.

### Kelompok E

**31.** Dengan hasil $(u,v)$, kita mempunyai $u=3x-2y$ dan $v=x+y$. Determinannya $3(1)-(-2)(1)=5$. Penyelesaian sistem:

```math
x=\frac{u+2v}{5},\qquad y=\frac{3v-u}{5}.
```

Untuk masukan $(1,2)$, F memberi $(-1,3)$. Substitusi hasil ini ke invers memberi $(5/5,10/5)=(1,2)$.

**32.** Determinannya $(-2)(5)=-10$, tak nol. Untuk hasil $(u,v)$, persamaan $-2x=u$ dan $5y=v$ memberi

```math
F^{-1}(u,v)=(-u/2,v/5).
```

Substitusi langsung menunjukkan kedua komposisi menghasilkan pasangan awal.

**33.** Determinannya $1(12)-4(3)=0$. Vektor $(-4,1)$ dipetakan ke $(0,0)$, sama dengan hasil $(0,0)$. Setiap hasil memenuhi $v=3u$, sehingga contoh sasaran yang tidak tercapai adalah $(0,1)$.

**34.** Vektor $(3,2)$ tak nol tetapi menghasilkan $(0,0)$ karena $2(3)-3(2)=0$. Komponen pertama dari setiap hasil adalah nol. Maka sasaran $(1,0)$ tidak tercapai, sehingga fungsi tidak surjektif.

**35.** Tetapkan $U=u+2$ dan $V=v-4$. Sistem yang tersisa $3x+y=U$ dan $2x-y=V$ memberi

```math
x=\frac{U+V}{5},\qquad y=\frac{2U-3V}{5}.
```

Maka

```math
G^{-1}(u,v)=\left(\frac{u+v-2}{5},\frac{2u-3v+16}{5}\right).
```

Determinannya -5, sehingga solusi ada dan unik untuk setiap hasil. Untuk $(2,-1)$, G menghasilkan $(3,9)$. Invers memberi $(10/5,-5/5)=(2,-1)$.

### Kelompok F

**36.** Definisikan $h:[0,\infty)\to\mathbb R$ dengan $h(t)=t^2+6$. Maka $h(f(x))=|x|^2+6=x^2+6=g(x)$. Karena f surjektif ke $[0,\infty)$, fungsi h unik pada kodomain tersebut.

**37.** Masukan 2 dan -2 punya hasil f sama, yaitu 4. Tetapi $g(2)=8$ dan $g(-2)=-8$. Bila $g=h\circ f$, dua nilai g tersebut sama-sama harus h(4), sebuah kontradiksi. Maka tidak ada h.

**38.** Pada citra $\{1,3\}$, h terpaksa memenuhi $h(1)=0$, $h(3)=1$. Nilai h(2) dapat 0 atau 1. Jadi tepat dua fungsi h memenuhi faktorisasi, satu untuk masing-masing pilihan h(2).

**39.** Fungsi $h(t)=t^2-2$ dari real ke real memberikan $h(x+y)=(x+y)^2-2=g(x,y)$. Untuk k, ambil pasangan $(2,0)$ dan $(0,2)$. Keduanya menghasilkan f=2, tetapi k masing-masing 2 dan -2. Maka k tidak dapat difaktorkan melalui f.

**40.** Untuk setiap $b\in B$, surjektivitas menjamin adanya $a\in A$ dengan f(a)=b. Tetapkan h(b) sebagai g(a). Syarat serat memastikan semua a yang memenuhi f(a)=b memberi nilai g(a) yang sama; karena itu nilai h(b) unik dan terdefinisi dengan baik. Maka $h(f(a))=g(a)$. Setiap fungsi faktor lain harus memberi nilai yang sama pada semua b karena semuanya tercapai. Jadi h unik. Yang diperlukan adalah nilai g yang unik pada serat, bukan pemilihan serentak prapeta a yang berbeda-beda.

## 12. Pembahasan evaluasi

**1.** Kuadrat memberi f(1)=f(-1)=3, sehingga tidak injektif. Nilai terkecilnya 2; citranya $[2,\infty)$ dan kodomain real memuat sasaran yang tidak tercapai seperti 1. Ubah domain ke $[0,\infty)$ dan kodomain ke $[2,\infty)$. Sekarang setiap hasil y mempunyai prapeta unik $\sqrt{y-2}$, sehingga fungsi bijektif.

**2.** Definisikan $g(1)=a$, $g(2)=b$. Maka f(g(1))=1 dan f(g(2))=2. Namun $g(f(c))=g(1)=a\ne c$. Jadi g invers kanan saja.

**3.** Karena fungsi bijektif, setiap unsur kodomain y mempunyai satu prapeta unik x. Tetapkan g(y)=x. Maka $f\circ g=I_B$ dan $g\circ f=I_A$. Jika k juga invers dua sisi, berlaku

```math
g=g\circ(f\circ k)=(g\circ f)\circ k=k.
```

Jadi g ada dan unik.

**4.** Tidak. Meskipun fungsi kosong injektif, invers kiri harus memetakan q ke sebuah unsur himpunan kosong. Hal itu mustahil. Teorema yang menyatakan injeksi memiliki invers kiri menggunakan syarat A tak kosong (atau B juga kosong). Contoh ini tidak memenuhi syarat tersebut.

**5.** Domain awal takpositif, sehingga pilih akar negatif:

```math
f^{-1}:[1,17]\to[-4,0],\qquad f^{-1}(y)=-\sqrt{y-1}.
```

Untuk y=10, inversnya -3; $f(-3)=10$. Pada domain awal, $-\sqrt{x^2}=-|x|=x$ karena x takpositif, sehingga komposisi lain juga identitas.

**6.** $g(f(x))=3(2x+7)-5=6x+16$. Untuk hasil 22, $6x+16=22$ sehingga x=1. Cek $f(1)=9$ dan $g(9)=22$. Pembalikan berurutan memberi $g^{-1}(22)=9$ lalu $f^{-1}(9)=1$.

**7.** Untuk setiap x, persamaan komposisi memberi $h(f(x))=h(g(x))$. Injektivitas h mengharuskan f(x)=g(x) pada domain bersama, sehingga f=g. Jika h selalu 0, f selalu 2, dan g selalu 3 (ketiganya dari real ke real), kedua komposisi sama-sama selalu 0 tetapi f dan g berbeda.

**8.** Sistem $u=2x+3y$, $v=x-y$ mempunyai determinan $2(-1)-3(1)=-5$. Dari $x=v+y$ diperoleh $u=2v+5y$, sehingga

```math
T^{-1}(u,v)=\left(\frac{u+3v}{5},\frac{u-2v}{5}\right).
```

Untuk $(u,v)=(13,-1)$, inversnya $(10/5,15/5)=(2,3)$. Cek $T(2,3)=(13,-1)$.

**9.** Determinannya $4(3)-(-6)(-2)=0$. Vektor $(3,2)$ dipetakan ke nol: $4(3)-6(2)=0$, $-2(3)+3(2)=0$. Vektor nol mempunyai hasil sama. Jadi F tidak injektif dan tidak memiliki invers dua sisi.

**10.** Citra f adalah $[0,\infty)$. Definisikan $h_0(t)=2t^2-5t+1$ pada citra itu; $h_0(x^2)=g(x)$. Fungsi tersebut unik pada citra. Bila domain h diperluas menjadi real, nilai pada t negatif tidak dibatasi oleh persamaan komposisi. Misalnya kita dapat menambahkan ketentuan h(t)=0 untuk t<0, atau h(t)=7 untuk t<0. Kedua perluasan masih memenuhi faktorisasi tetapi berbeda.

## 13. Titik berhenti dan kredit akademik

Selesainya bab ini berarti enam unit pemetaan PC 1.1 C telah dibahas: injeksi/surjeksi/bijeksi; invers satu sisi dan dua sisi; restriksi cabang serta grafik invers; pembalikan komposisi dan pembatalan; pemetaan dua komponen; serta faktor melalui serat.

### Atribusi sumber

- **R1:** Serge Lang, _Basic Mathematics_, 1971, Bab 14 §2 hlm. 351–359 (PDF 367–375). Secara khusus: definisi invers dan keunikan hlm. 353; hukum formal komposisi dan pembatalan hlm. 357–358; latihan 2–5 dan 8 hlm. 358. Materi iterasi hlm. 353–359 dipertahankan sebagai unit berikutnya, bukan diselesaikan pada bagian C. Contoh dan latihan pada naskah ini ditulis mandiri.
- **R4:** Michael Spivak, _Calculus_, edisi keempat, 2008, Bab 3 hlm. 46–47, latihan 22–26 hlm. 52–53 (PDF 65–66, 71–72); Bab 4 hlm. 57–59 (PDF 76–78) untuk grafik fungsi sebagai pasangan terurut dan uji garis. Latihan 27 tentang komutasi merupakan unit berikutnya. Catatan: pada ekstraksi teks PDF, sebagian simbol komposisi terbacakan seperti titik perkalian; naskah ini memakai komposisi sesuai kondisi yang dibahas.
- **R7:** Richard Courant dan Herbert Robbins, direvisi Ian Stewart, _What Is Mathematics?_, edisi kedua 1996, Bab VI §1 hlm. 273–289 (PDF 298–314), berdasarkan audit sumber tim Math-Machine untuk sifat fungsi, pembatasan akar dan tangen, grafik invers serta pemetaan beberapa komponen. Bukti utama dalam bab ini bersandar pada konstruksi yang dijelaskan eksplisit di sini.
- Sumber bahasa istilah dicantumkan dekat penggunaan masing-masing. Nomor halaman di atas adalah halaman cetak, dengan locator PDF terpisah.

Seluruh pembahasan, contoh, 40 latihan dan 10 soal evaluasi merupakan penjelasan orisinal. Kasus himpunan kosong, catatan pilihan, keunikan invers satu sisi, dan keunikan fungsi faktor pada citra dijelaskan eksplisit agar pembaca memahami batas klaim, bukan sekadar mengganti simbol.

Sebelum berlanjut, pastikan kamu dapat membuat minimal satu contoh fungsi injektif tetapi tidak surjektif dan fungsi surjektif tetapi tidak injektif, lalu menjelaskan dengan kalimat sendiri mengapa pembalikan membutuhkan informasi yang tidak hilang. Jika sudah, lanjutkan ke pembahasan iterasi dan persamaan fungsi.
