# Bab PC 4.1 B — Pembagian, teorema faktor, dan akar polinomial

Kita telah mengenal polinomial sebagai ekspresi yang terdiri atas suku berpangkat bulat nonnegatif. Sekarang kita akan belajar mengapa pembagian dapat digunakan untuk menjawab pertanyaan tentang akar: di titik manakah keluaran suatu polinomial sama dengan nol?

Tujuan akhirnya bukan sekadar menghitung akar. Kita ingin mengetahui batas jumlahnya, membaca tanda fungsi, dan mengenali apa yang terjadi ketika beberapa faktor menghasilkan akar yang sama.

**Prasyarat:** operasi polinomial, pembagian bilangan real nonnol, hukum distributif, pangkat bulat, sifat hasil kali nol, induksi, dan grafik fungsi. Kita bekerja dengan koefisien real.

Untuk pembuktian awal, polinomial diperlakukan sebagai daftar koefisien dengan pangkat bulat nonnegatif. Dua polinomial sama secara aljabar ketika semua koefisien sesuai. Nanti kita buktikan mengapa hal ini sejalan dengan kesamaan fungsinya pada seluruh real. Pembahasan akar kompleks dan pembuktian lebih lanjut ditata pada bab yang sesuai.

## 1. Pembagian polinomial dan makna sisa

Ingat pembagian bilangan bulat. Pada $47=5\cdot9+2$, angka 47 adalah yang dibagi, 9 adalah pembagi, 5 adalah hasil bagi, dan 2 adalah sisa. Ukuran sisa dibatasi supaya tidak muncul pembagian baru yang masih dapat dilanjutkan.

Pembagian polinomial juga mempunyai empat bagian tersebut, tetapi kita menggunakan derajat, bukan besar nilai bilangan.

Jika $P,D$ polinomial real dan $D\ne0$, kita hendak menemukan polinomial $Q,R$ yang memenuhi

```math
P=DQ+R.
```

Kita menetapkan syarat tambahan:

```math
R=0\quad\text{atau}\quad \deg R<\deg D.
```

Inilah algoritma pembagian polinomial. Istilah *algoritma* berasal dari pelafalan nama Al-Khwarizmi dalam tradisi Latin; algoritma adalah prosedur yang ditentukan langkah-langkahnya.

Syarat pembagi tidak nol berarti $D$ bukan polinomial nol. Ini berbeda dari syarat $D(x)\ne0$ pada suatu nilai $x$. Identitas $P=DQ+R$ berlaku untuk semua real, termasuk titik tempat $D(x)=0$. Pembagian sebagai fungsi $P(x)/D(x)$ hanya sah untuk $D(x)\ne0$.

**Contoh 1.** Bagilah $P(x)=3x^3+2x^2-5$ dengan $D(x)=x^2-2x+1$.

Baris koefisien memuat suku $0x$ agar posisi pangkat tidak keliru.

1. Bagi suku tertinggi: $3x^3/x^2=3x$.
2. Kalikan $3xD(x)=3x^3-6x^2+3x$.
3. Kurangkan dari $P$.

```math
P(x)-3xD(x)=8x^2-3x-5.
```

Derajat turun dari 3 menjadi 2. Kita lanjutkan.

4. Bagi suku tertinggi hasil sementara: $8x^2/x^2=8$.
5. Kalikan $8D(x)=8x^2-16x+8$.
6. Kurangkan.

```math
(8x^2-3x-5)-8D(x)=13x-13.
```

Sekarang sisa berderajat 1, lebih rendah daripada pembagi yang berderajat 2. Prosedur berhenti.

```math
Q(x)=3x+8,\qquad R(x)=13x-13.
```

Uji dengan pengalian balik:

```math
P(x)=(x^2-2x+1)(3x+8)+(13x-13).
```

Membuka kurung pada ruas kanan menghasilkan $3x^3+2x^2-5$, cocok dengan ekspresi awal.

Untuk $x\ne1$, kita boleh membagi kedua ruas dengan $D(x)=(x-1)^2$. Namun identitas polinomial di atas juga sah di $x=1$. Nilainya di sana masing-masing nol, tanpa ada pembagian $0/0$.

### Kasus khusus sebelum mulai

- Jika $P=0$ dan $D\ne0$, hasil bagi $Q=0$, sisa $R=0$.
- Jika $P\ne0$ tetapi $\deg P<\deg D$, hasil bagi $Q=0$, sisa $R=P$.
- Jika $D=d$ adalah konstanta nonnol, hasil bagi $Q=P/d$, sisa $R=0$.
- Jika $D=0$, algoritma tidak didefinisikan.

Kasus konstanta nonnol penting karena derajatnya 0. Tidak ada polinomial nonnol dengan derajat negatif, jadi tidak ada sisa nonnol yang memenuhi syarat.

**Kredit:** R1, Serge Lang, *Basic Mathematics* (1971), §13.2, hlm. 323–327; R2, Ellis–Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §8.10, hlm. 618–628 (prasyarat algoritma dasar telah diaudit pada Basic Math); R4, Spivak, *Calculus*, edisi 4 (2008), problem 7(a), hlm. 49–50.

## 2. Mengapa pembagian selalu berhenti, dan hasilnya unik?

Kita perlu membedakan menjalankan suatu contoh dan membuktikan algoritma untuk semua polinomial. Contoh sebelumnya hanya menjelaskan cara mengerjakan. Pembuktian berikut memberi jaminan keberadaan dan keunikan.

### Derajat hasil kali

Misalkan polinomial $A,B$ bukan polinomial nol. Tulis suku tertinggi masing-masing $a_mx^m$ dan $b_nx^n$, dengan $a_m,b_n\ne0$.

Dalam perkalian, pangkat tertinggi $m+n$ hanya dapat berasal dari suku tertinggi masing-masing. Koefisiennya $a_mb_n$ bukan nol karena kita bekerja pada bilangan real.

```math
\deg(AB)=m+n=\deg A+\deg B.
```

Perhatikan bahwa derajat jumlah tidak selalu seperti itu. Misalnya $x^2+(-x^2+x)=x$: suku tertinggi dapat saling menghilangkan pada penjumlahan.

### Bukti keberadaan

Jika $P=0$ atau derajatnya di bawah derajat $D$, kita sudah mengetahui jawaban. Maka andaikan $P\ne0$ dengan derajat $m\ge n=\deg D$. Tuliskan koefisien tertinggi $P$ sebagai $a$ dan koefisien tertinggi $D$ sebagai $b$.

Karena $b\ne0$, pilih

```math
T(x)=\frac ab x^{m-n}.
```

Suku tertinggi $TD$ ialah $ax^m$, tepat sama dengan suku tertinggi $P$. Oleh sebab itu, dalam

```math
P_1=P-TD,
```

suku berpangkat $m$ hilang. Hasil $P_1$ nol atau berderajat kurang dari $m$.

Ulangi proses pada $P_1$. Bilangan derajat nonnegatif turun sekurang-kurangnya satu pada setiap langkah yang belum berhenti. Tidak ada urutan bilangan bulat nonnegatif yang menurun secara ketat tanpa akhir. Maka proses akhirnya berhenti pada polinomial nol atau derajat di bawah $n$.

Jika suku-suku hasil bagi yang terkumpul adalah $T_1,\ldots,T_s$, pada tahap terakhir diperoleh

```math
R=P-(T_1+\cdots+T_s)D.
```

Ambil $Q=T_1+\cdots+T_s$. Ini menghasilkan $P=QD+R$ dengan syarat sisa yang diperlukan. Maka keberadaan terbukti.

### Bukti keunikan

Andaikan ada dua hasil:

```math
P=DQ_1+R_1=DQ_2+R_2.
```

Kurangkan sehingga

```math
D(Q_1-Q_2)=R_2-R_1.
```

Jika $Q_1-Q_2$ tidak nol, ruas kiri berderajat sekurang-kurangnya $\deg D$ menurut hukum derajat hasil kali. Ruas kanan nol atau berderajat kurang dari $\deg D$. Kedua ruas tidak mungkin sama.

Jadi $Q_1=Q_2$. Akibatnya $R_1=R_2$. Selesai.

Argumen ini juga menangani pembagi konstanta. Dalam kasus tersebut, kedua sisa harus nol sejak awal.

### Mengapa tidak cukup dengan persamaan saja?

Jika syarat derajat sisa dihapus, banyak pasangan $Q,R$ memenuhi identitas. Contohnya

```math
x^2=(x-1)(x+1)+1.
```

Kita juga dapat menulis $x^2=(x-1)x+x$. Tetapi sisa $x$ berderajat sama dengan pembagi, jadi pasangan kedua bukan keluaran algoritma pembagian yang kita definisikan.

Keunikan adalah hasil pembuktian dari ketentuan yang tepat, bukan dari kebiasaan menggunakan satu metode.

**Kredit:** R1 §13.2, hlm. 324–327 (penurunan derajat dijelaskan dengan contoh); R4 problem 7(a), hlm. 49–50 (pembuktian formal untuk pembagi linear). Bukti umum keberadaan dan keunikan di sini disusun dari prinsip derajat.

## 3. Pembagi linear, skema Horner, dan teorema sisa

Untuk pembagi $x-c$, derajat pembagi 1. Sisa harus berupa konstanta, termasuk kemungkinan nol. Maka dari algoritma pembagian:

```math
P(x)=(x-c)Q(x)+r.
```

Masukkan $x=c$. Suku hasil kali menjadi nol:

```math
P(c)=(c-c)Q(c)+r=r.
```

Ini disebut **teorema sisa**. Kita dapat mencari sisa tanpa melakukan pembagian lengkap, cukup mengevaluasi polinomial di titik $c$.

Misalkan $P(x)=2x^3-4x+7$. Sisa pembagian oleh $x+2$ adalah $P(-2)=-16+8+7=-1$. Jangan memakai $c=2$, sebab pembagi $x+2=x-(-2)$.

Jika pembagi $ax+b$ dengan $a\ne0$, titik yang membuat pembagi nol adalah $c=-b/a$. Sisa tetap sama dengan $P(c)$, tetapi hasil bagi berbeda karena pembagi $ax+b=a(x-c)$. Jika $P=(x-c)Q+r$, maka

```math
P=(ax+b)\frac Qa+r.
```

### Skema Horner untuk evaluasi

Skema Horner menuliskan polinomial sebagai operasi kali-tambah bersarang. Nama ini merupakan eponim, yaitu istilah yang memakai nama seseorang. Riwayatnya terkait William George Horner; metode evaluasi bersarang juga memiliki pendahulu historis, sehingga kita tidak mengklaim Horner orang pertama dalam sejarah.

Jika $P(x)=a_nx^n+\cdots+a_1x+a_0$, kita bisa menulis

```math
P(x)=((\cdots(a_nx+a_{n-1})x+a_{n-2})\cdots)x+a_0.
```

Contoh: $P(x)=3x^4-2x^2+5x-6$. Masukkan koefisien $3,0,-2,5,-6$. Untuk $c=2$, mulai dari 3.

| Koefisien berikutnya | Kali hasil saat ini dengan 2, lalu tambah | Hasil baru |
| --- | --- | --- |
| 0 | $3\cdot2+0$ | 6 |
| -2 | $6\cdot2-2$ | 10 |
| 5 | $10\cdot2+5$ | 25 |
| -6 | $25\cdot2-6$ | 44 |

Angka terakhir 44 adalah $P(2)$. Empat angka sebelum terakhir adalah koefisien hasil bagi oleh $x-2$:

```math
P(x)=(x-2)(3x^3+6x^2+10x+25)+44.
```

Bentuk tabel ini sering dinamakan pembagian sintetis (*synthetic division*). *Synthetic* terkait pembentukan atau penyusunan menjadi satu; di sini yang disusun kembali ialah koefisien hasil bagi, tanpa menyalin seluruh pangkat setiap langkah.

### Bukti koefisien hasil bagi

Tuliskan $Q(x)=b_{n-1}x^{n-1}+\cdots+b_0$. Untuk menghasilkan suku $a_nx^n$ pada $(x-c)Q+r$, diperlukan $b_{n-1}=a_n$.

Pada suku berpangkat $k$ untuk $1\le k\le n-1$, koefisien ruas kanan adalah $b_{k-1}-cb_k$. Jadi kita tentukan

```math
b_{k-1}=a_k+cb_k.
```

Pada suku konstanta, koefisiennya $r-cb_0$. Karena harus sama dengan $a_0$, maka $r=a_0+cb_0$.

Itulah aturan kali-tambah pada tabel. Karena semua koefisien identik dengan polinomial asal, metode benar untuk pembagi $x-c$. Untuk pembagi linear yang koefisien utamanya bukan 1, normalisasi terlebih dahulu seperti dijelaskan sebelumnya.

### Bukti alternatif dengan selisih pangkat

Untuk bilangan bulat $k\ge1$, identitas berikut berlaku:

```math
x^k-c^k=(x-c)\sum_{j=0}^{k-1}x^{k-1-j}c^j.
```

Mengapa? Kalikan jumlah pada ruas kanan dengan $x$ dan $-c$. Setiap suku tengah muncul dua kali dengan tanda berlawanan. Yang tertinggal hanya $x^k$ dan $-c^k$.

Dengan demikian,

```math
P(x)-P(c)=\sum_{k=1}^n a_k(x^k-c^k)
```

adalah kelipatan $x-c$. Maka ada polinomial $Q$ dengan $P(x)=(x-c)Q(x)+P(c)$. Ini pembuktian kedua dari teorema sisa, bahkan tanpa membangun tabel pembagian.

Jika $P$ konstanta, jumlah kosong bernilai 0 dan $Q=0$, sehingga identitas tetap benar.

**Kredit:** R4 problem 7(a), hlm. 49–50; R1 §13.2, hlm. 320, 326–327 (pemisahan faktor linear dan sisa). Riwayat nama: [MacTutor, William George Horner](https://mathshistory.st-andrews.ac.uk/Biographies/Horner/).

## 4. Teorema faktor: akar sebagai pembagi

Suatu bilangan $c$ disebut akar (*root*) polinomial $P$ jika $P(c)=0$. Istilah akar adalah metafora, bukan akar pangkat dari sebuah bilangan: akar persamaan berarti suatu masukan yang memenuhi persamaan.

Teorema faktor menyatakan ekuivalensi:

```math
P(c)=0\quad\Longleftrightarrow\quad
\text{ada polinomial }Q\text{ sehingga }P(x)=(x-c)Q(x).
```

Buktikan arah kiri ke kanan dengan teorema sisa. Jika $P(c)=0$, sisa pembagian oleh $x-c$ nol. Maka $P=(x-c)Q$.

Arah kanan ke kiri juga harus dibuktikan. Bila identitas faktor berlaku, substitusi $x=c$ menghasilkan $P(c)=0$. Tidak diperlukan pembagian oleh nol.

Contoh: $P(x)=x^3-5x^2+2x+8$. Karena $P(2)=8-20+4+8=0$, faktor $x-2$ pasti ada.

Pembagian sintetis pada $2$ menghasilkan koefisien $1,-3,-4$ dan sisa 0. Jadi

```math
P(x)=(x-2)(x^2-3x-4).
```

Faktor kedua adalah $(x-4)(x+1)$. Oleh sifat hasil kali nol pada real, akar-akarnya tepat $-1,2,4$.

Menemukan akar tidak sama dengan mengetahui semua akar. Setelah satu faktor ditemukan, periksa hasil bagi. Kita akan membuktikan bahwa prosedur ini tidak bisa mengungkap lebih banyak akar berbeda daripada derajat.

### Dua aplikasi yang penting

Untuk kuadrat $P(x)=ax^2+bx+c$ dengan $a\ne0$, jika ada dua akar real berbeda $u,v$, teorema faktor dan pencoretan yang sah menunjukkan

```math
P(x)=a(x-u)(x-v).
```

Jika diskriminan $\Delta=b^2-4ac$ nol, akar $u=-b/(2a)$ menghasilkan $P(x)=a(x-u)^2$ melalui pelengkapan kuadrat. Jika $\Delta<0$, tidak ada akar real; kita tidak dapat memaksakan faktor linear berkoefisien real. Jika $\Delta>0$ tetapi bukan kuadrat rasional, faktor linear real tetap dapat ada, hanya koefisiennya mungkin irasional.

Untuk pangkat bulat positif $n$, identitas selisih pangkat memberi

```math
x^n-1=(x-1)(1+x+\cdots+x^{n-1}).
```

Akar real $x^n-1$ ialah 1 untuk $n$ ganjil dan -1 serta 1 untuk $n$ genap. Alasannya: $|x|^n=1$ mengharuskan $|x|=1$. Periksa tanda untuk pangkat ganjil dan genap.

Dengan cara serupa, $x^n+1$ tidak memiliki akar real jika $n$ genap, dan hanya -1 jika $n$ ganjil. Penjumlahan 1 dan pangkat genap positif tidak dapat menjadi nol.

### Akar bulat dan suku konstanta

Jika $P$ berkoefisien bulat dan $c\ne0$ adalah akar bulat, maka

```math
a_0=-c(a_nc^{n-1}+\cdots+a_1).
```

Faktor dalam kurung adalah bilangan bulat. Oleh karena itu, $c$ membagi suku konstanta $a_0$. Argumen ini tidak membutuhkan koefisien utama 1.

Jika $c=0$, maka $a_0=0$. Tinjau akar nol secara terpisah dahulu, bukan mencari pembagi bulat nonnol dari nol.

Perhatikan batas aturan ini. Menjadi pembagi konstanta merupakan syarat perlu bagi akar bulat nonnol, tidak selalu syarat cukup. Misalnya pada $x^2+5$, bilangan 1 membagi 5 tetapi $P(1)=6$.

**Kredit:** R1 §13.2, hlm. 319–323, 327–328, teorema faktor, kuadrat, pangkat, dan latihan pembagi konstanta; R4 problem 7(b), hlm. 50.

## 5. Mengapa jumlah akar berbeda dibatasi oleh derajat?

Untuk polinomial nonnol berderajat $n$, jumlah akar real berbeda paling banyak $n$. Kata “berbeda” penting: satu bilangan yang muncul beberapa kali sebagai faktor tetap merupakan satu akar berbeda.

Mari buktikan dengan induksi terhadap $n$.

**Basis.** Jika $n=0$, polinomial tersebut adalah konstanta nonnol. Nilainya tidak pernah nol. Jadi ia memiliki nol akar dan batas berlaku.

**Langkah induksi.** Andaikan semua polinomial nonnol berderajat $n-1$ memiliki paling banyak $n-1$ akar berbeda. Ambil polinomial $P$ berderajat $n\ge1$.

Jika tidak mempunyai akar, pernyataan langsung benar. Jika mempunyai akar $c$, teorema faktor memberi

```math
P(x)=(x-c)Q(x),\qquad \deg Q=n-1.
```

Ambil akar lain $d\ne c$. Maka $0=P(d)=(d-c)Q(d)$. Karena $d-c\ne0$, kita boleh membagi dengan $d-c$. Akibatnya $Q(d)=0$.

Semua akar $P$ selain $c$ adalah akar $Q$. Menurut hipotesis induksi, ada paling banyak $n-1$ akar berbeda seperti itu. Dengan menyertakan $c$, ada paling banyak $n$ akar berbeda seluruhnya.

Tidak ada langkah yang menggunakan pembagian dengan nol. Induksi memberi bukti untuk setiap derajat nonnegatif.

### Akibat: koefisien polinomial sebagai fungsi adalah unik

Jika dua ekspresi polinomial memberikan keluaran sama pada semua real, selisihnya bernilai nol pada semua real. Bila selisih bukan polinomial nol dengan derajat hingga, teorema batas akar melarang adanya tak terhingga banyak akar.

Maka selisih harus memiliki semua koefisien nol. Jadi setelah menyelaraskan pangkat, koefisien dua ekspresi itu sama pada setiap pangkat. Derajat fungsi polinomial pun tidak ambigu.

Hasil ini juga memberi cara membuktikan identitas: dua polinomial berderajat paling tinggi $n$ yang bernilai sama pada $n+1$ masukan berbeda pastilah identik. Hal itu mengikuti dengan menerapkan teorema batas akar pada selisihnya.

Polinomial nol adalah pengecualian. Ia bernilai nol pada semua masukan, memiliki tak terhingga banyak akar real, dan kita tidak memberinya derajat nonnegatif seperti polinomial nonnol.

### Contoh dengan nol, satu, atau jumlah akar maksimum

Untuk setiap $n\ge1$, fungsi

```math
P_n(x)=\prod_{j=1}^n(x-j)
```

berderajat $n$ dan memiliki tepat $n$ akar real berbeda: $1,2,\ldots,n$. Simbol $\prod$ menyatakan hasil kali berindeks.

Untuk derajat genap $2k$ dengan $k\ge1$, polinomial $(x^2+2)^k$ tidak memiliki akar real, karena setiap faktor selalu positif.

Untuk derajat ganjil $2k+1$ dengan $k\ge0$, polinomial $(x+3)(x^2+2)^k$ hanya memiliki satu akar real, yaitu -3.

Ini membuktikan bahwa batas derajat dapat dicapai dan memberi contoh berbagai konfigurasi. Kita belum membuktikan bahwa setiap polinomial berderajat ganjil berkoefisien real pasti memiliki akar real; pembuktiannya kelak menggunakan perilaku ujung dan teorema nilai antara.

Kita juga belum membuktikan Teorema Dasar Aljabar tentang keberadaan $n$ akar kompleks apabila dihitung dengan multiplikitas. Batas akar yang baru dibuktikan berbeda dari teorema keberadaan tersebut.

Bila polinomial kubik dapat difaktorkan menjadi hasil kali dua polinomial nonkonstan real, salah satu faktor harus linear. Alasannya derajat positif kedua faktor menjumlah 3. Faktor linear $ax+b$ mempunyai akar $-b/a$ yang sekaligus merupakan akar produk. Ini tidak berarti kita sudah membuktikan semua kubik terfaktor secara real.

**Kredit:** R1 §13.2, hlm. 320–323, 327–328; R4 problem 7(c–d), hlm. 50. Bentuk contoh dan derivasi induksi disusun orisinal.

## 6. Multiplikitas: berapa kali suatu faktor muncul?

Sekarang misalkan $P$ polinomial nonnol dan $c$ merupakan akarnya. Karena $x-c$ adalah faktor, kita dapat membagi $P$ olehnya. Jika hasil bagi masih bernilai nol pada $c$, bagi lagi. Setiap pembagian tepat menurunkan derajat sebesar satu.

Proses berhenti setelah paling banyak $\deg P$ kali. Jika berhenti setelah $m$ kali, kita memperoleh

```math
P(x)=(x-c)^mQ(x),\qquad Q(c)\ne0.
```

Angka $m\ge1$ disebut **multiplikitas** akar $c$. Istilah *multiplicity* berkaitan dengan *multiple*, banyak atau berlipat. Dalam matematika, di sini maknanya eksak: pangkat tertinggi faktor $x-c$ yang membagi $P$.

### Mengapa pangkat tersebut maksimum?

Jika $(x-c)^{m+1}$ juga membagi $P$, maka $P=(x-c)^{m+1}S$ untuk suatu polinomial $S$. Dengan identitas sebelumnya,

```math
(x-c)^mQ=(x-c)^m(x-c)S.
```

Untuk $x\ne c$, pencoretan memberi $Q(x)=(x-c)S(x)$. Selisih kedua polinomial nol pada tak terhingga banyak masukan, sehingga keduanya identik menurut teorema batas akar. Masukkan $x=c$; didapat $Q(c)=0$, bertentangan dengan pilihan $Q$.

Jadi pangkat $m$ memang maksimum. Argumen setara dapat menggunakan fakta bahwa hasil kali dua polinomial nonnol tidak pernah menjadi polinomial nol; ini berasal dari hukum derajat hasil kali.

Akar sederhana mempunyai $m=1$. Akar ganda mempunyai $m=2$. Untuk $m=3$ kita dapat menyebut akar rangkap tiga. Jika $P(c)\ne0$, kita bisa mengatakan faktor $x-c$ muncul nol kali, tetapi $c$ bukan akar.

Contoh:

```math
P(x)=(x+2)^3(x-1)^2(x^2+4).
```

Akar realnya -2 dan 1. Untuk -2, faktor tersisa $(x-1)^2(x^2+4)$ bernilai $9\cdot8=72$ pada -2, jadi multiplikitasnya tepat 3.

Untuk 1, faktor tersisa $(x+2)^3(x^2+4)$ bernilai $27\cdot5=135$, jadi multiplikitasnya tepat 2.

Derajat polinomial 7, akar real berbeda ada dua, dan jumlah multiplikitas akar real adalah 5. Faktor $x^2+4$ menyumbang derajat tetapi tidak memiliki akar real.

### Jumlah multiplikitas juga dibatasi

Jika $c_1,\ldots,c_k$ adalah akar berbeda dengan multiplikitas $m_1,\ldots,m_k$, faktor-faktor dapat dikeluarkan satu per satu. Mengeluarkan faktor $x-c_i$ tidak mengubah multiplikitas pada akar lain $c_j$, sebab $c_j-c_i\ne0$.

Untuk membenarkan pernyataan terakhir, tuliskan hasil bagi di sekitar $c_j$ sebagai $(x-c_j)^rS(x)$ dengan $S(c_j)\ne0$. Setelah dikalikan kembali dengan $x-c_i$, faktor tersisa menjadi $(x-c_i)S$, dan nilainya di $c_j$ masih tak nol. Jadi multiplikitasnya tetap $r$.

Maka $P$ dapat ditulis

```math
P(x)=\prod_{j=1}^k(x-c_j)^{m_j}R(x),
```

dengan $R$ polinomial nonnol tanpa akar real. Hukum derajat hasil kali memberi

```math
m_1+\cdots+m_k+\deg R=\deg P.
```

Akibatnya jumlah multiplikitas paling banyak derajat. Jika tidak ada akar real, jumlah tersebut adalah 0.

## 7. Membaca perubahan tanda dekat akar tanpa turunan

Garis yang menggambarkan sebuah polinomial dapat menyeberangi sumbu horizontal pada akar, atau hanya menyentuh sumbu lalu kembali pada sisi yang sama.

Kita ingin menjelaskan perbedaan ini dari faktor, bukan dengan menebak dari gambar. Misalkan

```math
P(x)=(x-c)^mQ(x),\qquad Q(c)\ne0.
```

Jika $x>c$, maka $(x-c)^m$ positif. Jika $x<c$, tanda bergantung pada $m$.

- Untuk $m$ ganjil, $(x-c)^m$ negatif di kiri dan positif di kanan.
- Untuk $m$ genap, $(x-c)^m$ positif pada kedua sisi.

Namun kita masih harus memastikan bahwa tanda $Q(x)$ tetap sama di sekitar $c$. Fakta tersebut dapat dibuktikan secara aljabar sebelum materi kontinuitas formal.

### Batas lokal untuk polinomial

Gunakan koordinat lokal $t=x-c$. Dengan pengembangan binomial, kita boleh menulis

```math
Q(c+t)=q_0+q_1t+\cdots+q_dt^d,\qquad q_0=Q(c)\ne0.
```

Definisikan $B=|q_1|+\cdots+|q_d|$. Jika $|t|\le1$, maka $|t|^j\le |t|$ untuk setiap $j\ge1$. Ketaksamaan segitiga memberi

```math
|Q(c+t)-Q(c)|\le B|t|.
```

Jika $B=0$, $Q$ konstanta dan tandanya tetap. Jika $B>0$, pilih

```math
0<|t|<\min(1,|Q(c)|/(2B)).
```

Perubahan nilai kurang dari setengah magnitudo $Q(c)$. Maka $Q(c+t)$ tidak dapat melewati nol atau mengubah tanda. Argumen ini merupakan perkiraan aljabar eksplisit, bukan penggunaan teorema kontinuitas yang belum kita buktikan.

Jadi untuk $x$ cukup dekat dengan $c$ pada kedua sisi, pola tanda $P$ menjadi sebagai berikut:

- multiplikitas ganjil: tanda berubah, grafik melintasi sumbu;
- multiplikitas genap: tanda sama, grafik kembali ke sisi semula.

Di titik $x=c$, tinggi grafik nol. Istilah “menyentuh” dalam bab ini merujuk pada tanda yang sama di kedua sisi dan nilai nol pada akar, bukan klaim arah garis singgung. Kemiringan dan turunan akan dipelajari nanti.

Sebagai contoh, $x^3$ berubah tanda meskipun grafiknya sangat datar dekat nol. $x^4$ menyentuh tanpa berubah tanda. Tidak tepat menganggap bahwa semua akar berulang selalu menyentuh sumbu.

**Kredit:** R1 §13.3, hlm. 330–333 (membaca tanda hasil kali dan menggambar), §13.2, hlm. 318–329; R4 Bab 4, hlm. 60–65 (pembedaan sifat grafik dan pembuktian). Pembuktian kuantitatif perubahan tanda sekitar akar merupakan pengembangan pedagogis bab ini.

## 8. Tabel tanda dan penyelesaian pertidaksamaan

Tabel tanda mencatat tanda faktor serta hasil kali pada interval yang dipisahkan oleh akar real. Untuk faktor linear, tandanya diketahui dari posisi relatif terhadap akar. Faktor kuadrat yang terbukti selalu positif tidak mengubah tanda.

Misalkan

```math
F(x)=-(x+3)^2(x-1)(x-4)^3(x^2+1).
```

Akar berbeda: -3 (multiplikitas 2), 1 (multiplikitas 1), 4 (multiplikitas 3). Faktor $x^2+1$ selalu positif dan $-(x+3)^2$ selalu negatif selain di -3.

| Interval | $(x+3)^2$ | $(x-1)$ | $(x-4)^3$ | $x^2+1$ | Tanda $F$ |
| --- | --- | --- | --- | --- | --- |
| $(-\infty,-3)$ | + | - | - | + | - |
| $(-3,1)$ | + | - | - | + | - |
| $(1,4)$ | + | + | - | + | + |
| $(4,\infty)$ | + | + | + | + | - |

Pada ketiga akar, $F=0$. Maka $F(x)>0$ tepat pada $(1,4)$. Sementara $F(x)\ge0$ juga menyertakan titik -3, walaupun kedua sisi titik tersebut negatif:

```math
\{x:F(x)\ge0\}=\{-3\}\cup[1,4].
```

Jika pertidaksamaan ketat, tidak ada akar yang boleh dimasukkan. Jika pertidaksamaan tidak ketat, semua akar yang sah dimasukkan, termasuk akar genap yang terisolasi dari wilayah positif.

Kita boleh membuat sketsa berdasarkan tanda dan titik potong sumbu. Namun bila tersisa faktor real tidak diketahui tandanya secara eksplisit, kita tidak boleh sekadar menebak. Untuk faktor tanpa akar real, kestabilan tanda pada seluruh interval memerlukan pembuktian tambahan; pada contoh ini $x^2+1>0$ telah terbukti langsung.

Tabel tanda tidak memberi informasi lengkap tentang puncak, lembah, dan besarnya tinggi pada setiap titik. Grafik yang benar harus tunduk pada informasi aljabar yang sudah dimiliki, tetapi bentuk yang lebih rinci memerlukan analisis tambahan.

**Kredit:** R1 §13.3, hlm. 331–333, penggunaan titik potong dan tanda untuk menggambar fungsi. Latihan berikut mengambil pola yang sama pada contoh bermultiplikitas berbeda.

## 9. Catatan istilah dan cara mengetahui hasil

- **Derajat** (*degree*) berkaitan dengan tingkatan, dari akar Latin *gradus*, langkah. Definisi kita membatasi pangkat tertinggi bersuku nonnol.
- **Koefisien** (*coefficient*) memuat gagasan bekerja bersama; dalam satu suku, angka tersebut mengalikan bagian pangkat.
- **Faktor** berasal dari Latin *factor*, pembuat atau pelaku. Dalam perkalian, faktor merupakan bagian yang membentuk hasil kali.
- **Sisa** (*remainder*) berkaitan dengan *remain*, yang masih tertinggal. Pada algoritma polinomial sisa harus memenuhi syarat derajat.
- **Multiplikitas** berbeda dari jumlah akar berbeda; istilah tersebut telah diberi makna pada bagian 6.
- **Induksi** merujuk pada metode pembuktian basis dan langkah penerusan. Dalam bab ini bukan generalisasi dari percobaan contoh.
- **Ekuivalensi** berarti dua pernyataan mengimplikasikan satu sama lain. Teorema faktor terbukti di kedua arah.

Rujukan leksikal: [degree](https://www.merriam-webster.com/dictionary/degree), [coefficient](https://www.merriam-webster.com/dictionary/coefficient), [factor](https://www.merriam-webster.com/dictionary/factor), [remainder](https://www.merriam-webster.com/dictionary/remainder), [multiplicity](https://www.merriam-webster.com/dictionary/multiplicity), [induction](https://www.merriam-webster.com/dictionary/induction), [equivalent](https://www.merriam-webster.com/dictionary/equivalent), [MacTutor, Al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/).

Pembeda utama antara cara mengetahui:

- Pembagian contoh memberi kandidat hasil bagi dan sisa. Pengalian balik serta syarat derajat memverifikasi kandidat itu.
- Pembuktian penurunan derajat dan keunikan berlaku bagi seluruh kelas polinomial real, bukan satu contoh.
- Evaluasi pada titik menentukan apakah titik tersebut akar. Menemukan beberapa akar saja tidak membuktikan tidak ada akar lain.
- Batas jumlah akar adalah teorema tidak-lebih-dari, bukan teorema bahwa batas selalu dicapai.
- Argumen tanda lokal menggunakan perkiraan eksplisit; tidak mengandalkan penampilan gambar atau teorema kalkulus yang belum dibuktikan.

## 10. Latihan bertingkat

**Tingkat A — pembagian.**

1. Bagilah $x^3+4x^2-2$ dengan $x+2$.

2. Bagilah $2x^3-3x+1$ dengan $x^2+1$.

3. Bagilah $3x^4-x^2+5$ dengan $x^2-1$.

4. Bagilah $x^3-2x^2+4x-7$ dengan $x^3+1$.

5. Bagilah $x^2-1$ dengan $x^4+3$.

6. Bagilah $4x^2-6x+10$ dengan 2, lalu bagilah polinomial nol dengan $x^2+1$.

7. Mengapa algoritma pembagian tidak berlaku jika pembagi adalah polinomial nol?

8. Bagilah $6x^3+5x^2-4$ dengan $2x+1$.

9. Bagilah $6x^4-5x^3+4x-1$ dengan $3x^2-1$.

**Tingkat B — sisa, derajat dan Horner.**

10. Temukan sisa $P=x^5-3x^2+2$ oleh $x+1$ tanpa pembagian panjang.

11. Temukan sisa $P=4x^3+5x+3$ oleh $2x-1$.

12. Tentukan $k$ agar sisa $2x^2+kx+3$ oleh $x-2$ sama dengan 1.

13. Tentukan derajat hasil kali $(2x^5-x)(-3x^3+x+2)$ serta koefisien utamanya.

14. Sebuah identitas $P=DQ+R$ mempunyai $\deg R=\deg D$. Bolehkah pasangan itu disebut hasil algoritma pembagian?

15. Buktikan hasil pembagian $P=DQ+R$ memenuhi $\deg Q=\deg P-\deg D$ bila $\deg P\ge\deg D$ dan keduanya nonnol.

16. Gunakan Horner untuk menghitung $P(-2)$ bagi $P(x)=x^4+x^2-3x+2$.

17. Gunakan tabel yang sama untuk mendapatkan hasil bagi pada pembagian latihan 16 oleh $x+2$.

18. Periksa identitas $x^4-16=(x-2)(x^3+2x^2+4x+8)$.

**Tingkat C — faktor dan akar.**

19. Apakah $x+3$ faktor dari $x^3+2x^2-5x-6$?

20. Faktorkan polinomial latihan 19 sepenuhnya di real.

21. Tuliskan faktor linear real dari $2x^2+2x-1$.

22. Tentukan faktor linear real dari $3x^2-12x+12$.

23. Apakah $2x^2+4x+3$ memiliki faktor linear real?

24. Tentukan semua akar real $x^6-64$.

25. Tentukan semua akar real $x^7+128$.

26. Tentukan semua akar real $x^{10}+1$.

27. Jika akar bulat nonnol $c$ dari $3x^3+4x^2-x-10$ ada, daftar kandidatnya.

28. Buat polinomial derajat 4 yang mempunyai empat akar real berbeda -3,-1,0,5, dengan koefisien utama 2.

29. Buat polinomial derajat 6 tanpa akar real.

30. Buat polinomial derajat 7 dengan tepat satu akar real 4.

31. Dua polinomial berderajat paling tinggi 3 sama nilainya pada 0,1,2,3. Apakah harus identik?

32. Beri dua polinomial berbeda berderajat paling tinggi 3 yang sama nilainya pada 0,1,2.

33. Buktikan bahwa polinomial kubik yang difaktorkan menjadi dua faktor nonkonstan real pasti memiliki akar real.

**Tingkat D — multiplikitas serta tanda.**

34. Tentukan akar dan multiplikitas real $P=(x-5)^2(x+1)^4(x^2+2)$.

35. Tentukan akar dan multiplikitas $P=x^5-6x^4+12x^3-8x^2$.

36. Tentukan tanda dekat akar 0 dari $P=-x^3(x+2)^2$.

37. Tentukan tanda dekat akar -2 dari polinomial latihan 36.

38. Untuk $Q(1+t)=3-4t+2t^2$, beri jarak positif cukup kecil agar tanda $Q$ sama dengan tanda $Q(1)$.

39. Buat tabel tanda $F=(x+2)^2(x-1)(x-3)$. Tentukan $F>0$.

40. Untuk latihan 39, cari semua $F\le0$.

41. Tentukan semua $x$ dengan $-(x+1)^3(x-2)^2>0$.

42. Jika polinomial derajat 5 memiliki tiga akar berbeda dengan multiplikitas 2,2,2, apakah mungkin?

## 11. Pembahasan latihan

1. Koefisien pembilang $1,4,0,-2$. Pembagi memberi $c=-2$. Horner menghasilkan $1,2,-4,6$. Jadi $Q=x^2+2x-4,R=6$. Periksa melalui $(x+2)(x^2+2x-4)+6$.

2. Pilih $2x$ dari suku tertinggi, kurangkan $2x(x^2+1)$. Sisa $-5x+1$ berderajat 1. Hasil bagi $2x$, sisa $-5x+1$.

3. Langkah pertama $3x^2$ menyisakan $2x^2+5$. Langkah kedua 2 menyisakan 7. Jadi $Q=3x^2+2,R=7$.

4. Kedua suku tertinggi sama: hasil bagi 1. Kurangkan pembagi, sisa $-2x^2+4x-8$.

5. Derajat pembilang 2 lebih rendah daripada pembagi 4. Jadi $Q=0,R=x^2-1$.

6. Yang pertama $Q=2x^2-3x+5,R=0$. Yang kedua $Q=R=0$. Keduanya memenuhi syarat derajat sisa nol.

7. Suku utama pembagi tidak dapat digunakan dalam langkah pembagian. Lebih mendasar, syarat pembagi nonnol gagal, dan $P=0Q+R$ tidak dapat menentukan $Q$ secara unik.

8. Titik $c=-1/2$. Horner untuk pembagi monik memberi $6,2,-1, -7/2$. Maka hasil bagi terhadap $2x+1$ adalah $3x^2+x-1/2$, sisa $-7/2$. Verifikasi konstanta $-1/2-7/2=-4$.

9. Pilih $2x^2$ menyisakan $-5x^3+2x^2+4x-1$. Pilih $-5x/3$ menyisakan $2x^2+7x/3-1$. Pilih $2/3$ menyisakan $7x/3-1/3$. Jadi $Q=2x^2-5x/3+2/3$, $R=7x/3-1/3$.

10. $c=-1$. Sisa $P(-1)=-1-3+2=-2$.

11. $c=1/2$. Sisa $4/8+5/2+3=6$.

12. Teorema sisa memberi $8+2k+3=1$. Maka $2k=-10$, sehingga $k=-5$.

13. Derajat 8, koefisien utama $2(-3)=-6$. Suku lain berderajat lebih rendah dan tidak dapat menghapus suku utama.

14. Tidak, kecuali sisa nol (yang tidak mempunyai derajat seperti polinomial nonnol). Syarat sisa tidak terpenuhi; kurangi satu kelipatan suku utama pembagi untuk melanjutkan.

15. Dalam kasus ini $Q\ne0$; jika nol, $P=R$ akan mempunyai derajat di bawah $D$. Derajat $DQ$ setidaknya derajat $D$, melebihi derajat sisa. Maka $\deg P=\deg D+\deg Q$.

16. Koefisien $1,0,1,-3,2$. Penggandaan dengan -2 dan penjumlahan menghasilkan $1,-2,5,-13,28$. Nilainya 28.

17. Empat angka pertama adalah koefisien hasil bagi $x^3-2x^2+5x-13$, sisa 28.

18. Kalikan dan kurangkan: suku tengah $2x^3,4x^2,8x$ saling menghapus; yang tersisa $x^4-16$. Ini kasus selisih pangkat empat.

19. Evaluasi pada -3: $-27+18+15-6=0$. Ya. Hasil bagi Horner $x^2-x-2$.

20. $x^2-x-2=(x-2)(x+1)$. Jadi faktor lengkap $(x+3)(x-2)(x+1)$; akar -3,2,-1.

21. Diskriminan $4+8=12$. Akar $(-2\pm\sqrt{12})/4=(-1\pm\sqrt3)/2$. Maka $2(x-(-1+\sqrt3)/2)(x-(-1-\sqrt3)/2)$.

22. Lengkapi kuadrat: $3(x-2)^2$. Akar 2 adalah akar ganda.

23. Tidak, sebab $2(x+1)^2+1>0$ untuk semua real.

24. $|x|^6=64=2^6$, sehingga $|x|=2$. Kedua akar $-2,2$ memenuhi persamaan.

25. $x^7=-128=-2^7$. Pangkat ganjil mempertahankan tanda dan naik secara ketat, sehingga hanya -2.

26. Tidak ada. Pangkat genap nonnegatif, sehingga ekspresi setidaknya 1.

27. Suku konstanta -10. Kandidat pembagi bulat nonnol: $\pm1,\pm2,\pm5,\pm10$. Daftar belum merupakan daftar akar; evaluasi masih diperlukan.

28. $P(x)=2(x+3)(x+1)x(x-5)$. Hasil kali memberi derajat 4 dan akar tepat keempat titik.

29. Contoh $(x^2+3)^3$, selalu positif dan berderajat 6.

30. Contoh $(x-4)(x^2+5)^3$. Faktor kuadrat selalu positif sehingga hanya 4.

31. Ya. Selisihnya memiliki empat akar berbeda, melampaui derajat 3 jika nonnol. Jadi selisih polinomial nol.

32. Misalnya $A=x(x-1)(x-2)$ dan $B=0$. Pada ketiga masukan keduanya nol, tetapi $A(3)=6\ne0$.

33. Jumlah derajat faktor 3, jadi salah satunya berderajat 1. Faktor linear mempunyai akar real; titik tersebut juga membuat produk nol.

34. Akar 5 bermultiplikitas 2, akar -1 bermultiplikitas 4. Faktor tersisa nonnol pada kedua akar, dan kuadrat tambah 2 selalu positif.

35. Keluarkan $x^2$: $P=x^2(x^3-6x^2+12x-8)=x^2(x-2)^3$. Akar 0 dengan 2, akar 2 dengan 3.

36. Faktor tersisa $-(x+2)^2$ negatif di dekat 0. Pangkat 3 ganjil: di kiri hasil positif, di kanan negatif. Di 0 nilainya nol.

37. Faktor $(x+2)^2$ genap, faktor tersisa $-x^3$ positif dekat -2. Hasil positif pada kedua sisi, nol di akar.

38. $B=6$. Jika $|t|<\min(1,3/12)=1/4$, perubahan $|Q(1+t)-3|<1.5$. Maka $Q(1+t)>0$.

39. Akar -2 genap, 1 dan 3 ganjil. Untuk interval dari kiri ke kanan tanda $+,+,-,+$. Jadi $(-\infty,-2)\cup(-2,1)\cup(3,\infty)$.

40. Wilayah negatif $(1,3)$ ditambah semua akar. Hasil $\{-2\}\cup[1,3]$.

41. Akar -1 ganjil, 2 genap. Faktor kuadrat positif kecuali di 2. Produk positif ketika $x+1<0$, yaitu $(-\infty,-1)$.

42. Tidak. Jumlah multiplikitas 6 melebihi derajat 5. Teorema batas jumlah multiplikitas melarangnya.

## 12. Evaluasi mandiri

Kerjakan tanpa melihat kunci. Catat hasil bagi dan sisa, periksa hasil dengan pengalian balik, serta tulis alasan batas akar dan tanda setiap interval.

1. Bagilah $4x^4+2x^3-3x^2+1$ dengan $2x^2+1$. Tunjukkan hasil bagi dan sisa.

2. Untuk $P(x)=2x^4-x^3+3x-8$, tentukan sisa dan hasil bagi pembagian oleh $x-2$ dengan Horner.

3. Tentukan nilai $a$ supaya $x+2$ membagi $x^3+ax^2-3x+6$.

4. Buktikan bahwa $a(x-c)$ dengan $a\ne0$ membagi polinomial $P$ jika dan hanya jika $P(c)=0$.

5. Buktikan dua polinomial nonnol berderajat paling tinggi 5 yang sama pada enam titik berbeda identik.

6. Buat tiga contoh polinomial derajat 8 dengan tepat nol, satu, dan delapan akar real berbeda.

7. Faktorkan $x^4-6x^3+13x^2-12x+4$ dan berikan semua multiplikitas.

8. Untuk $P=(x+1)^3(x-2)^2(x-4)$, buat tabel tanda dan cari $P\ge0$.

9. Misalkan $Q(c+t)=-4+2t-3t^2+t^3$. Berikan jarak lokal agar $Q$ tetap negatif; lalu jelaskan pola tanda $(x-c)^4Q(x)$.

10. Apakah polinomial nonnol berderajat 4 dengan enam akar berbeda mungkin? Bagaimana dengan polinomial nol? Apakah hasil ini membuktikan semua polinomial derajat 4 memiliki empat akar kompleks?

## 13. Pembahasan evaluasi dan audit sumber

1. Pilih $2x^2$ menyisakan $2x^3-5x^2+1$. Pilih $x$ menyisakan $-5x^2-x+1$. Pilih $-5/2$ menyisakan $-x+7/2$. Hasil bagi $2x^2+x-5/2$, sisa $-x+7/2$.

2. Koefisien $2,-1,0,3,-8$ menghasilkan $2,3,6,15,22$. Hasil bagi $2x^3+3x^2+6x+15$ dan sisa 22.

3. Evaluasi pada -2 memberi $-8+4a+6+6=4a+4$. Agar sisa nol, diperlukan $a=-1$.

4. Jika membagi, $P=a(x-c)Q$ dan evaluasi pada $c$ nol. Sebaliknya, teorema faktor memberi $P=(x-c)S=a(x-c)(S/a)$. Karena $a\ne0$, $S/a$ polinomial.

5. Selisih berderajat paling tinggi 5 jika nonnol; ia memiliki enam akar berbeda. Teorema batas akar memberi kontradiksi. Jadi selisih polinomial nol.

6. Nol: $(x^2+7)^4$. Satu: $x^2(x^2+7)^3$. Delapan: $\prod_{j=1}^8(x-j)$. Sifat setiap faktor memastikan tidak ada akar real lain.

7. Pembagian pertama dan kedua oleh $x-1$ memberi faktor $(x-1)^2$ serta sisa faktor $x^2-4x+4=(x-2)^2$. Jadi akar 1 dan 2 masing-masing bermultiplikitas 2.

8. Akar -1,2,4 dengan multiplikitas 3,2,1. Dari kiri ke kanan tanda $+,-,-,+$; pada akar nilai nol. Jadi $(-\infty,-1]\cup\{2\}\cup[4,\infty)$.

9. Jumlah magnitudo koefisien nonkonstanta $B=6$. Untuk $|t|<1/3$, perubahan kurang dari 2 dan $Q<0$. Faktor pangkat 4 positif di kedua sisi, sehingga produk negatif di kedua sisi dan nol tepat di akar.

10. Tidak untuk polinomial nonnol: batas empat akar berlaku. Polinomial nol memiliki semua real sebagai akar dan tak diberi derajat 4. Batas akar bukan teorema keberadaan akar kompleks; Teorema Dasar Aljabar belum dibuktikan di bab ini.

### Audit cakupan dan sumber

- **PC04.04:** Bagian 1–3 memuat algoritma pembagian umum, kasus nol/konstanta, bukti keberadaan dan keunikan, pembagi linear umum, skema Horner, pembagian sintetis, teorema sisa dengan dua pembuktian.
- **PC04.05:** Bagian 4–5 memuat ekuivalensi teorema faktor, aplikasi faktor kuadrat dan pangkat, akar bulat dan pembagi suku konstanta, batas akar berbeda melalui induksi, koefisien unik, kecocokan pada titik berbeda, contoh nol/satu/maksimum akar serta konteks kubik terfaktor.
- **PC04.06:** Bagian 6–8 memuat definisi multiplikitas maksimum, jumlah multiplikitas, bukti kestabilan tanda lokal tanpa turunan, persilangan/sentuhan sebagai fenomena tanda, tabel tanda dan pertidaksamaan ketat/tidak ketat.
- **Bukti sumber:** R1 §13.2 hlm. 318–329 (PDF Library 334–345), §13.3 hlm. 330–333 (PDF 346–349), R4 Bab 3 problem 7(a–d), hlm. 49–50 (PDF 68–69) dan Bab 4 hlm. 60–65 (PDF 79–84) dibaca ulang. R2 §8.10 hlm. 618–628 telah diaudit pada Basic Math. Pada contoh pembagian R1 hlm. 325, transkripsi OCR tidak konsisten pada tanda sisa dan bentuk pembagi; tidak ada reproduksi contoh tersebut. Semua identitas dalam bab ini dihitung ulang. Materi operasi fungsi rasional dari akhir §13.2 telah dialokasikan pada bagian rasional dan tidak diperlakukan sebagai unit baru yang selesai dalam bab ini.
- Ada 42 latihan dan 10 evaluasi dengan pembahasan masing-masing. Pembuktian nilai antara, keberadaan akar kompleks, dan turunan tidak diklaim telah dilakukan.
