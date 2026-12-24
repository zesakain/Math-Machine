# Bab 2.2 A — Pertidaksamaan linear dan grafik himpunan solusi

## 1. Dari satu jawaban menuju sekumpulan jawaban

Bayangkan sebuah rak memiliki kapasitas beban 18 kilogram. Kotak kosong di rak beratnya 3 kilogram. Kita ingin menambahkan barang dengan berat $x$ kilogram. Apakah pertanyaan kita harus berbunyi "berapa berat barang supaya beban tepat 18 kilogram"? Tidak. Kita ingin mengetahui **semua berat yang diperbolehkan**, selama total tidak melampaui kapasitas rak.

Dengan menganggap kapasitas dan berat kotak diketahui tepat, modelnya adalah

```math
3+x\le 18,\qquad x\ge 0.
```

Persyaratan kedua berasal dari arti $x$, bukan dari proses manipulasi aljabar. Barang dengan massa negatif tidak tersedia dalam model ini. Setelah mengurangi 3 pada kedua ruas hubungan pertama, kita mendapat $x\le 15$. Kedua persyaratan bersama memberikan $0\le x\le15$.

Jika seseorang menjawab $x=10$, ia memberikan satu contoh yang memenuhi syarat. Jika ia menjawab $x=15$, ia memberikan nilai terbesar yang memenuhi syarat. Jika ia menjawab $0\le x\le15$, ia memberikan seluruh himpunan solusi. Ketiga jawaban menjelaskan hal berbeda. Kasus ini memperlihatkan mengapa kita perlu belajar relasi selain kesamaan.

**Status epistemologis.** Beban rak dan massa kotak adalah asumsi model hipotetis, bukan hasil pemeriksaan teknik. Hukum aljabar yang akan dipakai adalah teorema berdasarkan sifat bilangan real. Kesimpulan matematis tersebut tidak otomatis merupakan rekomendasi keselamatan rak nyata: kita belum menguji distribusi beban atau toleransi bahan.

Tujuan kita:

- membaca empat simbol pembanding, membedakannya dari tanda "tidak sama", dan menerjemahkan pembatasan verbal menjadi proposisi;
- menurunkan aturan pertidaksamaan dari penjumlahan dan perkalian bilangan positif, bukan menghafal pembalikan tanda;
- menyelesaikan pertidaksamaan linear tunggal termasuk koefisien pecahan, desimal, bilangan negatif, kurung bersarang, dan peubah di kedua ruas;
- menggambar himpunan solusi persamaan maupun pertidaksamaan pada garis, termasuk kondisi majemuk;
- menyelesaikan syarat dengan batas tak tercapai, domain diskret, dan kasus parameter nol;
- membedakan satu contoh, pembuktian seluruh himpunan solusi, dan grafik yang merepresentasikannya.

Prasyarat: [1.3 A](ch01-03-equations.md), [1.4](ch01-04-logic.md), [2.1 A](ch02-01-real.md), [2.1 B](ch02-01b-laws.md) dan [2.1 C](ch02-01c-signed.md). Jika belum dapat menjelaskan mengapa produk dua negatif positif, baca kembali 2.1 B sebelum melanjutkan.

Kredit akademik: [R1, Lang, Bab 3 §4, hlm. 75–82](../../REFERENCES.md#r1), khususnya definisi dan derivasi hukum urutan, representasi interval dan latihan; [R2, Ellis–Burzynski, §5.7, hlm. 313–321](../../REFERENCES.md#r2), relasi, aljabar, pertidaksamaan majemuk, aplikasi dan review; §7.2, hlm. 412–419, grafik persamaan dan pertidaksamaan satu variabel termasuk dasar dimensi. [Bagian B](ch02-02b-order-proofs.md) menuntaskan pembuktian perkalian pasangan batas, invers, pangkat, perbandingan pecahan dan pertidaksamaan rasional/kuadrat dari R1. Seluruh contoh dan soal di bawah ditulis baru.

## 2. Bahasa urutan dan kartu istilah

Sebuah relasi menghubungkan objek berdasarkan syarat tertentu. Pada bilangan real, kita dapat memutuskan secara tepat apakah suatu bilangan lebih kecil, sama, atau lebih besar daripada bilangan lain. Kita tidak pandang besar digitnya saja: $-11$ lebih kecil daripada $-2$, walaupun $11$ lebih besar daripada $2$.

| Simbol | Cara membaca | Contoh benar | Contoh salah |
|---|---|---|---|
| $a<b$ | $a$ kurang dari $b$ | $-7<-1$ | $4<4$ |
| $a>b$ | $a$ lebih dari $b$ | $0>-3$ | $-4>2$ |
| $a\le b$ | $a$ kurang dari atau sama dengan $b$ | $4\le4$ | $5\le4$ |
| $a\ge b$ | $a$ lebih dari atau sama dengan $b$ | $2\ge-3$ | $0\ge1$ |
| $a\ne b$ | $a$ tidak sama dengan $b$ | $4\ne0$ | $4\ne4$ |

Dua tanda pertama disebut pertidaksamaan ketat: kesamaan tidak diizinkan. Dua berikutnya mengizinkan kesamaan. Tanda $\ne$ menyatakan ketidaksamaan tanpa menentukan arah. Dalam bab aljabar ini, istilah pertidaksamaan linear merujuk empat tanda berurutan pertama, bukan sekadar $\ne$; ini konvensi pembahasan, bukan penyangkalan bahwa $\ne$ termasuk relasi ketidaksamaan dalam arti umum.

Definisi: $a>b$ jika dan hanya jika $a-b>0$. Dengan kata lain $a<b$ jika dan hanya jika $b-a>0$. Kita mendefinisikan $a\le b$ sebagai pernyataan "$a<b$ atau $a=b$". Pada garis bilangan yang arahnya bertambah ke kanan, $a<b$ berarti titik $a$ berada di kiri titik $b$. Hubungan $a<b$ dan $b>a$ bukan dua fakta berbeda. Mengganti posisi ruas tanpa mengganti arah simbol akan mengubah pernyataannya.

Kartu istilah berikut melanjutkan H4, H12 dan H14; sejarah kata membantu ingatan, tetapi bukan pembuktian teorema.

| Jargon | Asal leksikal | Arti formal dan batas |
|---|---|---|
| *Inequality*, pertidaksamaan | Latin *inaequalitas*, dari *in-* (tidak) dan *aequalis* (setara). | Di sini proposisi dengan salah satu relasi $<,>,\le,\ge$. $x+2$ bukan proposisi; tidak mempunyai dua ruas yang dibandingkan. |
| *Order*, urutan | Latin *ordo*, susunan atau golongan. | Relasi yang mengatur posisi bilangan satu terhadap lainnya. Urutan bilangan bukan urutan langkah pengerjaan operasi. |
| *Strict*, ketat | Latin *strictus*, dari *stringere*, mengikat dengan erat. | $x<4$ melarang $4$; $x\le4$ mengizinkannya. |
| *Non-strict*, tak ketat | Awalan *non-* dari Latin *non* (tidak), menegasi sifat sebelumnya. | $a\le b$ atau $a\ge b$, mencakup kemungkinan kesamaan; bukan kebalikan logis dari satu tanda ketat tertentu tanpa memeriksa arahnya. |
| *Linear* | Latin *linearis*, terkait *linea*, garis (H10). | Di sini dua ekspresi masing-masing dapat ditulis $ax+b$ pada seluruh domain real, termasuk kasus konstanta. $1/x$ tidak linear; sekadar menyembunyikan penyebut tidak membuatnya linear. |
| *Compound*, majemuk | Latin *componere*, menempatkan bersama. | Gabungan proposisi; rantai $a<x\le b$ adalah dua syarat dengan "dan". Tidak sama dengan "atau". |
| *Bound*, batas | Latin Abad Pertengahan *bodina*, batas wilayah, lewat bahasa Prancis lama. | Batas atas $M$ dari $S$ berarti semua $s\in S$ memenuhi $s\le M$. $M$ belum tentu anggota $S$. |
| *Endpoint*, titik ujung | Gabungan *end* (Inggris Kuno *ende*) dan *point* (terkait Latin *punctum*, titik). | Bilangan yang membatasi interval tertentu; ujung dapat termasuk atau tidak. $+\infty$ bukan titik ujung real. |
| *Axis*, sumbu | Latin *axis*, poros atau gandar. | Garis acuan koordinat. Pada garis bilangan posisi $0$ adalah titik asal, bukan seluruh sumbu. |
| *Dimension*, dimensi | Latin *dimensio*, dari *dimetiri*, mengukur. | Untuk ruang koordinat biasa, jumlah komponen bebas yang diperlukan untuk menentukan posisi titik ruang tersebut. Himpunan solusi tertentu dapat memiliki dimensi intrinsik lebih rendah. |

Kredit istilah: [H17](../../REFERENCES.md#h17) untuk inequality, order, strict, compound, bound, axis, dimension, non-, end dan point; [H10](../../REFERENCES.md#h10) linear; [H5](../../REFERENCES.md#h5) sejarah notasi geometri; [H14](../../REFERENCES.md#h14) interval, transitive dan infinity. R1 hlm. 75 dan R2 hlm. 313–315 untuk arti matematis.

### 2.1 Linear dalam satu variabel

Definisi yang kita gunakan: pertidaksamaan linear satu variabel mempunyai bentuk $ax+b\mathrel{\square}cx+d$, dengan $a,b,c,d$ konstanta real, dan $\square$ salah satu dari empat simbol urutan. Ekspresi boleh ditulis dengan kurung, tanda negatif, atau pembagian oleh konstanta nonnol selama ekuivalen dengan ekspresi linear.

Contohnya $-2(3x+1)>7-x$ dan $(4t-3)/5\le t+2$. Noncontoh: $x^2<9$ (kuadrat), $x<2y+1$ (dua peubah), $x\ne2$ (relasi tidak sama, bukan bentuk yang sedang kita klasifikasikan) dan $3/(x-1)>0$ (rasional, domain berlubang).

Kita sebut $S=\{x\in D:P(x)\}$ himpunan solusi dari proposisi $P(x)$ pada domain $D$. Tidak semua soal memberi domain secara eksplisit; untuk latihan aljabar linear, asumsi standar kita ialah $D=\mathbb R$. Persamaan linear dengan koefisien bersih nonnol hanya mempunyai satu solusi real; pertidaksamaan linear dengan koefisien bersih nonnol memiliki satu sinar real, jadi tak hingga banyak solusi.

Kasus degenerat (koefisien peubah habis setelah penyederhanaan) dapat memiliki semua real atau tidak ada solusi.

Pertanyaan diagnostik: apakah bilangan $0$ memenuhi $-3x+1\ge1$? Ya, substitusi memberi $1\ge1$. Apakah ia memenuhi $-3x+1>1$? Tidak. Satu perubahan kecil pada simbol mengubah keanggotaan titik batas. Bila domain hanya bilangan bulat dalam suatu rentang terbatas, himpunan solusi dapat juga berhingga; pernyataan "tak hingga atau kosong" tadi berlaku untuk satu pertidaksamaan linear pada seluruh real, bukan sembarang domain atau majemuk.

## 3. Mengapa hukum pertidaksamaan bekerja

Kita telah memakai dua sifat dasar kepositifan pada real di Bab 2.1: jumlah dua bilangan positif positif, dan hasil kali dua bilangan positif positif. Keduanya dipadukan dengan sifat field, trikotomi tanda dan hasil aturan negatif. Di sini kita memperlakukan struktur bilangan real berurutan sebagai dasar dan menurunkan aturan berikut. Kita tidak menarik hukum universal dari gambar beberapa titik.

### 3.1 Transitif dan penambahan

Andaikan $a<b$ dan $b<c$. Dari definisi $b-a>0$ dan $c-b>0$. Jumlah keduanya positif:

```math
(b-a)+(c-b)=c-a>0.
```

Jadi $a<c$. Ini membuktikan sifat transitif (*transitive*, asal leksikal sudah dibahas H14); demikian juga versi tak ketat, karena jika salah satu selisih nol, jumlah dua selisih tak negatif masih tak negatif.

Untuk bilangan real sembarang $t$, perhatikan perbedaan dua posisi setelah ditambah $t$:

```math
(b+t)-(a+t)=b-a.
```

Selisih tidak berubah. Jadi $a<b$ jika dan hanya jika $a+t<b+t$. Mengambil $t=-u$ membuktikan aturan pengurangan untuk sembarang $u$.

Dua langkah sekaligus benar: jika $a\le b$, $c\le d$, maka $a+c\le b+d$. Penjelasannya $(b+d)-(a+c)=(b-a)+(d-c)\ge0$. Jika sedikitnya satu relasi asal ketat, jumlah selisih positif sehingga relasi hasil juga ketat.

Noncontoh untuk pengurangan per pasangan: dari $1<3$ dan $2<10$, kita **tidak** dapat menyimpulkan $1-2<3-10$; faktanya $-1>-7$. Kalau hendak memperoleh batas selisih, gunakan $a\le b$ dan $c\le d$ untuk mendapatkan $a-d\le b-c$. Sebab $c\le d$ mengakibatkan $-d\le-c$.

### 3.2 Perkalian oleh faktor positif

Andaikan $a<b$ dan $k>0$. Maka $b-a>0$. Karena hasil kali positif dan positif juga positif,

```math
k(b-a)>0.
```

Distributivitas memberi $kb-ka>0$, sehingga $ka<kb$. Agar kita dapat membalik penalarannya, $k$ harus memiliki invers positif: jika $k>0$, $1/k>0$ menurut aturan tanda. Kalikan hasil dengan $1/k$ untuk kembali tepat ke hubungan awal. Dengan demikian perkalian oleh konstanta positif adalah transformasi ekuivalen.

Intuisi: jika sebuah skala pengukuran diperbesar dengan $k>0$, arah kanan-kiri tetap, hanya jarak yang berubah. Intuisi bukan pengganti pembuktian di atas.

### 3.3 Perkalian oleh faktor negatif

Andaikan $a<b$ dan $k<0$. Maka $-k>0$. Kita sudah membuktikan $(-k)(b-a)>0$. Ekspansi menghasilkan

```math
(-k)b-(-k)a=ka-kb>0.
```

Artinya $ka>kb$. Pembalikan berlaku untuk proses pembagian juga: invers $1/k$ negatif, sehingga mengalikan kedua ruas dengan $1/k$ membalik kembali arah hubungan.

Sebagai contoh konkret, $-4<6$. Kalikan dengan $-3$: $12>-18$. Bilangan $-4$ sekarang dipetakan ke $12$, sedangkan $6$ ke $-18$. Ini refleksi arah disertai perubahan skala. Jika menulis $12<-18$ hasilnya salah, bukan alternatif konvensi.

Untuk relasi tak ketat, jika $a=b$ maka $ka=kb$; jika $a<b$, pembuktian tadi berlaku. Jadi $a\le b\iff ka\ge kb$ saat $k<0$. Ketat tetap ketat dan tak ketat tetap tak ketat. Tanda tidak tiba-tiba kehilangan garis kesamaan.

### 3.4 Mengapa nol dan faktor tak diketahui berbeda

Misalkan $2<7$. Mengalikannya dengan nol memberi $0=0$. Menulis $0<0$ salah. Jika hubungan awal $2\le7$, hasil $0\le0$ benar namun juga akan benar dari $7\le2$ yang salah. Informasi telah hilang, sehingga operasi ini bukan transformasi ekuivalen. Membagi nol sama sekali tidak didefinisikan.

Bagaimana jika faktor adalah ekspresi $u(x)$? Kita tidak boleh memperlakukannya seperti konstanta positif tanpa syarat. Untuk setiap $x$ dalam domain:

- bila $u(x)>0$, kalikan atau bagi dengan mempertahankan arah;
- bila $u(x)<0$, balik arah;
- bila $u(x)=0$, tidak dapat membagi; pertidaksamaan asli harus diperiksa tersendiri.

Pertidaksamaan rasional pada Bagian B akan memakai tiga kemungkinan ini. Jangan mencoba membersihkan penyebut variabel hanya karena pada persamaan biasa hal itu sering dilakukan. Baik persamaan maupun pertidaksamaan memiliki batas domain, tetapi pada pertidaksamaan terdapat syarat tanda tambahan.

| Operasi pada kedua ruas | Ketat/tak ketat dipertahankan? | Arah |
|---|---|---|
| Tambah atau kurang real yang sama | Ya | Tetap |
| Kali atau bagi positif | Ya | Tetap |
| Kali atau bagi negatif | Ya | Berbalik |
| Kali nol | Tidak menjamin ekuivalensi | Tidak boleh dipakai untuk isolasi |
| Bagi nol | Tidak terdefinisi | Tidak ada |

Kredit: R1 hlm. 75–77, 79–80 (teorema dasar dan tipe bukti); R2 hlm. 314–316 (aturan dan operasi). Derivasi diberikan agar aturan selalu dapat dipulihkan dari definisi.

## 4. Menyelesaikan pertidaksamaan secara sistematis

Langkah yang sama seperti persamaan linear: tentukan domain; distribusikan dan sederhanakan setiap ruas; kumpulkan peubah pada satu ruas dan konstanta pada ruas lain; isolasi peubah; lalu nyatakan **semua** solusi dan periksa kembali.

Perbedaan penting terdapat pada langkah terakhir isolasi. Sebelum membagi koefisien, hentikan sejenak dan identifikasi tandanya. Penulisan $\iff$ menyatakan ekuivalensi kedua arah pada domain yang sedang dipakai.

### 4.1 Contoh positif dan negatif

Cari himpunan solusi $8x-9<31$.

```math
8x-9<31
\iff 8x<40
\iff x<5.
```

Ditambah 9, kemudian dibagi 8 positif. Batas 5 tidak masuk: saat $x=5$, ruas kiri 31 tepat, bukan kurang. Saat $x=4$, 23 kurang dari 31. Saat $x=6$, 39 tidak kurang. Tiga uji ini membantu mendeteksi kesalahan tanda; alasan bahwa seluruh $x<5$ adalah solusi tetap rangkaian ekuivalensi, bukan tiga sampel.

Sekarang $-7t+3\ge24$.

```math
-7t+3\ge24\iff -7t\ge21\iff t\le-3.
```

Bagi dengan $-7$ dan balik simbol. Pada $t=-3$ persamaan batas benar ($24\ge24$), sedangkan $t=-2$ gagal ($17\not\ge24$).

### 4.2 Kurung dan peubah kedua ruas

Selesaikan $3[2-(4-x)]-7\le 2x+5$. Mulai dari kurung terdalam: $2-(4-x)=2-4+x=x-2$. Maka

```math
3x-6-7\le2x+5
\iff 3x-13\le2x+5
\iff x\le18.
```

Tidak perlu membalik relasi ketika mengurangi $2x$ pada kedua ruas. Untuk setiap $x$, $2x$ adalah suatu bilangan real dan penambahan lawan mempertahankan selisih. Demikian pula saat kita mengurangi suku negatif.

Bandingkan rute alternatif: dari $3x-13\le2x+5$, kurangi $3x$ sehingga $-13\le-x+5$. Kurangi 5: $-18\le-x$. Kalikan $-1$: $18\ge x$, setara dengan $x\le18$. Rute berbeda tidak boleh menghasilkan himpunan berbeda selama setiap langkah ekuivalen.

### 4.3 Pecahan dan desimal

Selesaikan $(5s-8)/(-6)>4$. Penyebut adalah konstanta negatif. Kalikan dengan $-6$ dan balik arah:

```math
5s-8<-24\iff5s<-16\iff s<-16/5.
```

Jangan mengalikan penyebut hanya pada suku yang tidak berbagi garis pecahan; seluruh pembilang dikalikan bersama.

Untuk $(2x-1)/3+(x+2)/4\le5/6$, kelipatan persekutuan positif terkecil penyebut adalah 12. Kalikan **setiap suku** dengan 12:

```math
4(2x-1)+3(x+2)\le10
\iff 11x+2\le10
\iff x\le8/11.
```

Mengapa tidak terbalik? Faktor 12 positif. Kita dapat memakai kelipatan positif lain, namun bilangan kecil menghemat pekerjaan.

Selesaikan $-0.18x+0.042\ge0.07x-0.208$. Untuk desimal berhingga, gunakan $1000>0$:

```math
-180x+42\ge70x-208
\iff -250x\ge-250
\iff x\le1.
```

Menggeser koma tanpa menerapkan faktor yang sama pada semua suku menghasilkan model lain. Cara di atas eksak, tidak membulatkan $0.042$.

### 4.4 Bentuk umum dan koefisien nol

Untuk $ax+b\le cx+d$, kurangi $cx+b$ sehingga $(a-c)x\le d-b$. Misalkan $p=a-c$, $q=d-b$. Tiga bentuk:

- Jika $p>0$, $S=(-\infty,q/p]$.
- Jika $p<0$, $S=[q/p,\infty)$.
- Jika $p=0$, proposisi menjadi $0\le q$. Jika $q\ge0$, semua real adalah solusi; jika $q<0$, tidak ada solusi.

Untuk $<$, ubah titik batas menjadi terbuka; kasus nol bergantung pada $0<q$. Bentuk $>$ dan $\ge$ dapat ditangani dengan menukar ruas terlebih dahulu atau menalar langsung. Tidak ada alasan membagi $p$ sebelum memeriksanya.

Contoh: $4(x-2)\ge4x-7$ setara $-8\ge-7$, selalu salah. Solusi $\varnothing$. Sebaliknya $6x+3<6x+4$ menjadi $3<4$, benar bagi semua real. Pada $r x<9$ dengan parameter $r$ yang belum diketahui, untuk $r>0$ kita mendapat $x<9/r$; untuk $r<0$ kita mendapat $x>9/r$; untuk $r=0$ semua real. Huruf $r$ tidak tiba-tiba menjadi peubah kedua yang perlu diselesaikan: soal ini bertanya himpunan $x$ untuk masing-masing konstanta $r$ yang tetap.

Kredit R2 §5.7 hlm. 315–317, 319–321 untuk ragam satu langkah, beberapa langkah, pecahan negatif, kurung, peubah kedua ruas, desimal; R1 hlm. 77 dan 81 untuk reduksi linear ke bentuk batas.

## 5. Garis bilangan sebagai grafik yang eksak

Sebuah grafik persamaan atau pertidaksamaan adalah representasi geometris semua solusi. Sumbu berisi posisi yang mungkin; titik yang kita tandai adalah posisi yang benar-benar memenuhi proposisi. Perbedaan antara sumbu dan grafik solusi penting: sumbu tak hingga panjang, tetapi grafik $2x=8$ terdiri hanya dari titik $4$.

Untuk satu koordinat, kita menggambar satu sumbu, melabeli dengan huruf variabel (misalnya $x$), menandai nol bila berada di area gambar, dan memilih satuan skala seragam. Jika nilai yang relevan $-80$ dan $-60$, jarak per tanda bisa 20, bukan harus satu. Yang penting beda nilai sebanding jarak pada gambar.

Untuk dua koordinat real bebas, ruang acuan biasanya $\mathbb R^2$ dengan dua sumbu saling tegak lurus; asal $(0,0)$ adalah perpotongan. Dalam tiga koordinat, $\mathbb R^3$ memakai tiga sumbu yang saling tegak lurus dalam ruang.

Pada gambar datar sumbu ketiga dapat tampak miring karena proyeksi, bukan karena benar-benar kehilangan sifat tegak lurus. Lebih dari tiga koordinat dapat didefinisikan sebagai tupel berurutan $(x_1,\ldots,x_n)$; kita tidak perlu menggambar empat sumbu ortogonal di kertas.

Sumbu horizontal $x$ biasanya variabel bebas dan sumbu vertikal $y$ variabel terikat jika persamaan diberikan sebagai $y=f(x)$. Ini konvensi, bukan keharusan untuk setiap relasi.

Contoh dimensi yang lebih tinggi: persamaan $3u-2v+5w-z=7$ memakai empat koordinat lingkungan; himpunan solusinya sendiri tidak otomatis berdimensi empat, karena menentukan $u,v,w$ sudah menentukan $z$. Pembuktian umum dimensi intrinsik dilanjutkan dalam geometri dan Linear Algebra. Tidak perlu berspekulasi tentang alam semesta fisik untuk memahami definisi ruang koordinat.

### 5.1 Titik tunggal dan sinar

Gambar di bawah skematis, dibuat dengan karakter: garis putus/horizontal tipis adalah sumbu, garis tebal adalah anggota solusi; ● termasuk, ○ tidak termasuk. Anak panah pada bagian tebal menunjuk bahwa solusi terus berlanjut tanpa batas ke arah tersebut.

```text
2x = 6       :  ─────────●─────────   x
                         3

x ≥ 3        :  ─────────●════════▶   x
                         3

x < -2       :  ◀════════○─────────   x
                        -2

-2 < x ≤ 3   :  ───○═════════●─────   x
                  -2         3
```

Tidak mewarnai satu titik kosong di dalam daerah tebal berarti mengecualikannya. Untuk pertidaksamaan linear tunggal dengan koefisien bersih nonnol, titik kosong hanya terdapat pada batas. Gambar bukan proses menghitung: selalu selesaikan ketentuan terlebih dahulu, lalu tandai hasilnya.

Contoh $-5y+2<17$ memberi $-5y<15$, lalu $y>-3$. Tandai lingkaran kosong di $-3$ dan arsir kanan. Jika menggunakan label $x$ untuk $y$, pembaca bisa mengira yang digambar variabel lain; tetap gunakan $y$ pada sumbunya. Sebaliknya persamaan $-5y+2=17$ hanya memberi titik solid di $-3$.

Persamaan $9t=-540$ memberi $t=-60$. Gunakan skala 20 jika ingin memperlihatkan nol. Misalnya

```text
         ●
  |------|------|------|------|  t
 -80    -60    -40    -20      0
```

Contoh titik pecahan: $6t+1=4$ memberi $t=1/2$. Apabila skala per tanda adalah $1/2$, beri titik penuh tepat satu tanda di kanan nol. Contoh titik asal: $3t=0$ memberi titik penuh tepat pada nol. Jangan mewarnai satu sisi sumbu pada kedua contoh persamaan ini.

Jika $0x=0$, seluruh garis adalah grafik solusi pada real. Jika $0x=1$, tidak ada titik yang diarsir. Grafik himpunan kosong boleh memperlihatkan sumbu saja dengan label $S=\varnothing$ agar tidak disalahartikan sebagai belum selesai menggambar.

### 5.2 Empat interval berbatas dan sinar tak berbatas

Ingat notasi interval Bab 2.1 A. Untuk $a<b$, empat kemungkinan:

| Proposisi | Notasi | Ujung kiri | Ujung kanan |
|---|---|---|---|
| $a<x<b$ | $(a,b)$ | terbuka | terbuka |
| $a\le x\le b$ | $[a,b]$ | termasuk | termasuk |
| $a\le x<b$ | $[a,b)$ | termasuk | terbuka |
| $a<x\le b$ | $(a,b]$ | terbuka | termasuk |

Interval terbuka tidak memuat kedua ujung, interval tertutup memuat keduanya, interval setengah terbuka memuat salah satu. Interval $[a,a]=\{a\}$, sedangkan $(a,a)$, $[a,a)$ dan $(a,a]$ semuanya kosong. Jika $a>b$, tidak ada $x$ yang memenuhi urutan antara tersebut. Konvensi kita menulis $\varnothing$ daripada membiarkan representasi interval terbalik yang dapat membingungkan.

Sinar ke kanan: $(a,\infty)$ atau $[a,\infty)$; sinar ke kiri: $(-\infty,b)$ atau $(-\infty,b]$. Simbol tak hingga bukan bilangan real, jadi selalu memakai tanda kurung biasa di sisi itu. $(\infty,a)$ bukan cara untuk menyatakan arah ke kiri. Seluruh garis ditulis $(-\infty,\infty)=\mathbb R$.

Perbedaan batas atas dan maksimum: 3 adalah batas atas $(0,3)$, demikian pula 4 atau 10. Namun tidak ada maksimum: jika $x<3$, ambil $y=(x+3)/2$. Selisih $y-x=(3-x)/2>0$ dan $3-y=(3-x)/2>0$, sehingga $y$ masih anggota interval bila $x\in(0,3)$ dan lebih besar. Ini membuktikan tidak ada anggota terbesar. Untuk $[0,3]$, maksimum ada dan bernilai 3 karena 3 memang anggota. Bukti minimum analog dengan mengambil titik tengah menuju batas kiri.

Kredit: R1 hlm. 78–79, konvensi interval; R2 §7.2 hlm. 412–419, sumbu, koordinat, dimensi, grafik titik dan daerah, skala, titik terbuka/tertutup; R2 §5.7 hlm. 316–319.

## 6. Pertidaksamaan majemuk: dua syarat pada saat yang sama

Perhatikan $-5\le h+2<11$. Ini bukan satu perbandingan tiga objek dengan aturan baru. Ia singkatan dari $( -5\le h+2 )\land(h+2<11)$, artinya kedua proposisi berlaku bersamaan. Bila sebuah nilai hanya memenuhi yang pertama, ia tidak menjadi solusi.

Kita bisa memecahnya:
- $-5\le h+2\iff -7\le h$;
- $h+2<11\iff h<9$.

Irisan dua himpunan solusi memberi $[-7,9)$. Karena operasi pengurangan 2 dilakukan pada semua bagian, kita juga bisa menulis langsung:

```math
-5-2\le h+2-2<11-2\iff -7\le h<9.
```

Cara singkat sah karena kedua relasi mempertahankan arah. Ia bukan teknik baru tanpa dasar.

### 6.1 Faktor negatif pada tiga bagian

Cari solusi $-3<(9-4x)/2\le13$. Kalikan setiap bagian dengan 2, lalu kurangi 9 pada tiap bagian:

```math
-6<9-4x\le26\iff-15<-4x\le17.
```

Bagi setiap bagian dengan $-4$. Kedua tanda berbalik:

```math
15/4>x\ge -17/4.
```

Agar lebih mudah dibaca, tulis ulang dari kecil ke besar (ini penukaran posisi, bukan operasi kedua):

```math
-17/4\le x<15/4.
```

Ujung kiri termasuk karena tanda tak ketat asal berada di kanan sebelum pembalikan; ujung kanan tidak termasuk. Periksa $x=-17/4$: ekspresi $(9+17)/2=13$, benar. Pada $x=15/4$ ekspresi $(9-15)/2=-3$, salah karena $-3<-3$ tidak benar. Pada $x=0$ ekspresi $4.5$ berada di rentang.

### 6.2 Irisan versus gabungan

Irisan $A\cap B$ memuat objek di kedua himpunan, gabungan $A\cup B$ memuat objek dari paling tidak salah satu; kedua istilah telah diperkenalkan pada Bab 1.4. Contoh, $x>2$ dan $x\le7$ beririsan menjadi $(2,7]$. Jika kata "atau" mengganti "dan", semua real memenuhi setidaknya satu, sehingga gabungannya $\mathbb R$. Contoh lain $x<-4$ atau $x\ge1$ memberi $(-\infty,-4)\cup[1,\infty)$, dua bagian terpisah, bukan interval antara -4 dan 1.

Untuk $x>8$ dan $x\le3$, irisan kosong. Tidak perlu mencari nilai tengah $5.5$: ia gagal kedua syarat. Untuk $x\ge3$ dan $x\le3$, irisan singleton $\{3\}$; jika satu sisi ketat, kosong. Dengan demikian majemuk bisa memberikan satu solusi real, meskipun pertidaksamaan linear tunggal dengan koefisien bersih nonnol tidak bisa.

**Pengingat prosedur.** Jika kedua perbandingan tidak bisa disederhanakan dengan operasi seragam, kerjakan secara terpisah. Pada $2x-1<5x+8\le4x+15$ misalnya, syarat pertama $-9<3x$ berarti $x>-3$, syarat kedua $x\le7$. Irisan $(-3,7]$. Jangan mencoba "memindahkan" suku dari ruas kiri langsung melewati ruas tengah tanpa memeriksa kedua relasi.

Kredit: R2 §5.7.9–5.7.11 hlm. 317–319; §7.2 hlm. 416–419. R1 hlm. 78–79.

## 7. Pemodelan pembatasan dan kasus diskret

Kata sehari-hari perlu dipetakan dengan tepat:

| Frasa | Bentuk untuk kuantitas $q$ dan ambang $h$ |
|---|---|
| kurang dari, belum mencapai | $q<h$ |
| tidak lebih dari, paling banyak | $q\le h$ |
| melebihi, lebih dari | $q>h$ |
| setidaknya, paling sedikit | $q\ge h$ |
| berada antara $a$ dan $b$, termasuk keduanya | $a\le q\le b$ |

Kadang kata "antara" ambigu tentang ujung: beri asumsi, atau mintalah kejelasan jika ini masalah nyata. Dalam buku ini kita menyatakan inklusi secara eksplisit.

### 7.1 Beban paket, dengan satuan dan syarat bilangan bulat

Sebuah peti kosong seberat 2.4 kg diisi sejumlah paket identik yang masing-masing mempunyai massa 0.75 kg. Misalkan aturan pengiriman hipotesis mensyaratkan massa **kurang dari** 11 kg. Berapa paket paling banyak?

Definisikan $n\in\mathbb Z$, $n\ge0$. Model $2.4+0.75n<11$. Kurangi 2.4 kg; bagi massa per paket positif:

```math
0.75n<8.6\iff n<172/15.
```

Karena $172/15=11+7/15$, batas bulat terbesar 11. Himpunan jawaban tepat $\{0,1,\ldots,11\}$. Periksa 11 memberi 10.65 kg, sedangkan 12 memberi 11.4 kg. Jika syarat batas ketatnya tepat 11 paket, seperti $n<11$, terbesar 10, bukan 11. Jadi membulatkan angka ke bilangan terdekat bukan aturan yang benar; kita harus memilih bilangan bulat yang memenuhi relasi asli.

### 7.2 Ukuran persegi panjang dan pertanyaan tentang maksimum

Sebuah bidang persegi panjang mempunyai panjang tetap 7 meter. Lebar $w$ positif, luas harus kurang dari 42 meter persegi. Maka $0<w<6$ setelah membagi 7. Apakah lebar terbesar ada? Tidak jika lebar real, menggunakan pembuktian titik tengah tadi.

Jika lebar dibatasi bilangan bulat positif dalam meter, himpunannya $\{1,2,3,4,5\}$ dan terbesar 5. Batas luas yang sama mempunyai jawaban berbeda karena domain berbeda. Pengukuran fisik dengan resolusi alat tertentu dapat pula mengubah domain; model harus mengatakannya, bukan menebak.

### 7.3 Dua kuantitas berbanding, batas belum tentu tercapai

Dua besaran positif $p,q$ memenuhi $p=4q$ dan selisih yang lebih besar dikurangi yang kecil kurang dari 21. Substitusi $4q-q<21$ memberi $0<q<7$, dan $0<p<28$ dengan $p=4q$. Tidak ada besaran terbesar maupun terkecil dalam domain real positif: setiap solusi memiliki tetangga lebih besar dan lebih kecil yang masih memenuhi.

Jika membolehkan $q=0$, pasangan $(0,0)$ menjadi minimum, jika domain integer positif minimum $(4,1)$ dan maksimum $(24,6)$. Pertanyaannya tidak boleh hanya dijawab "$q=7$": itu melanggar batas ketat. Seluruh pasangan, bukan dua interval bebas, harus tetap dihubungkan oleh persamaan $p=4q$.

### 7.4 Ambang dan model dua pilihan

Misal pendapatan biaya jasa dimodelkan $C_A=17+6h$ dan $C_B=41+2h$, dengan $h\ge0$ jam, dalam unit uang yang sama. Kapan A lebih murah?

```math
17+6h<41+2h\iff4h<24\iff h<6.
```

Dengan domain $h\ge0$, hasil $[0,6)$. Pada 6 kedua biaya 53, jadi A tidak lebih murah, tetapi tidak lebih mahal. Apabila jam ditagihkan dalam bilangan bulat positif, jam yang memenuhi adalah 1 sampai 5. Semua asumsi (biaya tetap, per jam, pilihan domain) harus jelas. Model hipotetis ini mengajarkan terjemahan verbal, bukan memberi harga aktual.

Kredit: R2 hlm. 321, keluarga penerapan batas rasio, maksimum/minimum, ukuran geometris real/diskret; review persen dan keliling. R1 hlm. 78–79 bagi interval.

## 8. Audit cara berpikir dan review kumulatif

Saat jawaban berbeda dari buku atau kalkulator, jangan menyalin hasil yang kelihatan benar. Telusuri secara lokal:

1. Apakah tanda pembanding mencerminkan kata **ketat** atau **termasuk**?
2. Apakah ekspresi mengikuti tata bahasa tanda kurung, pecahan dan tanda negatif? Misalnya $-3(x-2)$ adalah $-3x+6$, bukan $-3x-6$.
3. Bila mengalikan atau membagi, apakah pembagi positif, negatif, atau belum diketahui? Nol tidak sah.
4. Jika semua peubah hilang, baca proposisi angka yang tersisa. Tidak perlu membuat nilai bagi $x$.
5. Apakah setiap batas ditandai benar? Uji batas asli dan titik di sebelah kiri/kanan.
6. Apakah domain mengizinkan pecahan, nol, atau negatif? Irisan hasil aljabar dengan domain awal selalu diperlukan.
7. Apakah setiap perubahan ekuivalen? Satu contoh benar saja belum membuktikan tidak ada solusi lain.

Review R2 di akhir §5.7 dan §7.2 menghubungkan bab ini dengan materi sebelumnya dan persamaan dua peubah. Kerjakan review berikut setelah latihan utama, bukan sebelum memahami metode. Untuk dua peubah, substitusi satu koordinat yang diberikan menurunkan persoalan ke satu variabel.

Misalnya $2y=3(2x-1)$ dan $x=4$ memberi $2y=21$, $y=21/2$; pasangan yang memenuhi adalah $(4,21/2)$, bukan hanya satu nilai tanpa koordinat yang diberikan. Kita akan merinci grafik dua peubah pada 4.4.

Kredit R2 hlm. 321 dan 419 untuk tipe review pendahulu/penerus, termasuk ekspansi, pangkat hasil kali, tanda bertingkat, faktor bersama, persen, keliling, dan substitusi dua peubah.

## 9. Latihan bertingkat

Kerjakan pada domain real kecuali dinyatakan lain. Untuk soal penyelesaian, tulis langkah ekuivalen, notasi himpunan/interval, dan gambar garis jika diminta. Soal ini semuanya baru; jangan melihat pembahasan dahulu.

### A. Makna dan klasifikasi

1. Tentukan benar atau salah: $-8<-12$, $2/3\le 0.7$, $-5\ge-5$, $4\ne4$.
2. Nyatakan dengan simbol: suhu $T$ setidaknya 6 tetapi masih kurang dari 18.
3. Apakah $-4x+1\le2x-9$ linear satu variabel? Jelaskan.
4. Klasifikasikan $u^2\ge4$, $v<2w+5$, $x+3\ne0$, $(2t-1)/3>6$.
5. Berikan tiga solusi dan dua non-solusi $x\ge-2.5$, termasuk titik batas.
6. Tulis negasi dari $r<12$ dan dari $r\ge12$.
7. Buktikan jika $a<b$, maka $-a>-b$ berdasarkan kepositifan.
8. Mengapa $a\le b$ dan $k=0$ tidak membenarkan inferensi balik dari $ka\le kb$ ke $a\le b$?
9. Dari $a<b$ dan $c<d$, buktikan $a+c<b+d$. Beri penyangkal untuk $a-c<b-d$.
10. Buktikan jika $a<b$, $c\le d$, maka $a-d<b-c$.

### B. Penyelesaian satu variabel

Gambar semua himpunan solusi 11–30 pada garis; gunakan titik penuh untuk ujung inklusif dan titik kosong untuk ujung eksklusif.

11. Selesaikan $x-13\le8$.
12. Selesaikan $y+11>4$.
13. Selesaikan $7x-5\ge23$.
14. Selesaikan $-9t+2<38$.
15. Selesaikan $-11p\le33$.
16. Selesaikan $z/6>-5$.
17. Selesaikan $(-3m)/8\ge6$.
18. Selesaikan $(5u+2)/(-7)<-4$.
19. Selesaikan $6(2x-1)\ge3x+12$.
20. Selesaikan $-4(3y+2)>5y-42$.
21. Selesaikan $2[7-3(1+r)]\le20$.
22. Selesaikan $9-4x\ge6x+19$.
23. Selesaikan $3x-2>5x-16$.
24. Selesaikan $0.42-0.32x\le0.18x+0.17$.
25. Selesaikan $(x+3)/4-(2x-1)/6\ge2$.
26. Selesaikan $10-3(2x-5)<-6x+20$.
27. Selesaikan $2(3x-5)\le6x-10$.
28. Selesaikan $4x+9\le3(2x+1)-5x$.
29. Selesaikan $7x/(-3)>-14$.
30. Selesaikan $-2[3-(x+4)]\ge x+9$.

### C. Majemuk, grafik dan domain

31. Selesaikan dan gambar $-7<x+3\le5$.
32. Selesaikan dan gambar $-4\le 5-3x<11$.
33. Selesaikan dan gambar $1<(4u-3)/5\le9$.
34. Selesaikan dan gambar $-2\le(7-5v)/(-3)<8$.
35. Gambar solusi $4x-7=9$.
36. Gambar solusi $-12y=900$ dengan skala 25.
37. Selesaikan dan gambar $2x-5<4x+1\le3x+10$.
38. Selesaikan $x\ge4$ dan $x<4$; lalu ganti dan dengan atau.
39. Gambar solusi $x<-1$ atau $x\ge6$.
40. Selesaikan $-4<2x\le8$ pada domain integer.

### D. Pemodelan

41. Kendaraan hipotetis mampu membawa paling banyak 50 kg. Muatan permanen 13 kg, tiap kotak 4.6 kg. Tentukan seluruh pilihan jumlah kotak tak negatif dan maksimum.
42. Sebuah alas persegi panjang panjang 9 cm boleh memiliki luas kurang dari 55 cm persegi. Lebar positif. Berikan himpunan lebar real, jelaskan apakah ada terbesar, dan hitung terbesar jika lebar integer.
43. Dua panjang positif $p=3q$ dan $p-q<16$. Berikan semua pasangan yang mungkin, lalu jawab apakah ada maksimum dan minimum real. Ulangi untuk integer positif.
44. Layanan A hipotetis mempunyai biaya $12+7h$, B $36+3h$. $h$ jam nonnegatif. Kapan A paling banyak sebesar B? Berapa ambang pertama B lebih murah jika jam integer?
45. Terjemahkan dan selesaikan: tiga kurang dari dua kali suatu bilangan tidak lebih kecil daripada 17.
46. Angka $x$ berada pada interval $[-5,8)$, tetapi hanya kelipatan 3 bulat yang diterima. Daftarkan seluruh solusi.
47. Sebuah alat mengukur suhu model $T=25-0.5h$. Untuk $h\ge0$, alat hanya berfungsi bila $10\le T<20$. Tentukan interval $h$.
48. Tentukan semua konstanta $a$ sehingga pertidaksamaan $ax<0$ mempunyai himpunan solusi $(-\infty,0)$.

### E. Review

49. Sederhanakan $(2u^3v^2)^4$.
50. Sederhanakan $-[-(-|-11|)]$.
51. Kembangkan $(3x-5)(2x+7)$.
52. Tentukan bilangan yang 15%-nya sama dengan 18.9.
53. Segitiga sama kaki mempunyai kaki masing-masing tiga kali alas dan keliling 56 satuan. Tentukan sisi-sisinya.
54. Dari $18x^3-12x^2+6x^5$, keluarkan faktor monomial sekutu terbesar dengan koefisien bulat positif.
55. Jika $x=-3$, hitung $y$ pada $y=-4x+2$ dan tuliskan pasangan solusinya.
56. Jika $t=2$, selesaikan $3s=4(5t-1)$ dan nyatakan pasangan $(t,s)$.

## 10. Pembahasan latihan

### A. Makna dan klasifikasi

1. Salah, benar ($2/3<7/10$ karena $20<21$), benar, salah. Yang pertama: $-8$ berada di kanan $-12$.
2. $6\le T<18$.
3. Ya: dua ekspresi linear pada satu variabel real dengan relasi $\le$. Mengurangi $2x$ tidak menimbulkan eksponen baru.
4. Kuadrat satu peubah; linear dua peubah; relasi tidak sama yang tidak termasuk empat tanda kita; linear satu peubah (penyebut 3 konstanta nonnol).
5. Misalnya $-2.5,-1,100$ memenuhi; $-3,-100$ tidak. Batas termuat karena $\ge$.
6. $r\ge12$ dan $r<12$, berdasarkan trikotomi urutan.
7. $b-a>0$. Tetapi $(-a)-(-b)=b-a$, sehingga $-a>-b$.
8. Untuk $k=0$, kedua hasil selalu nol, bahkan saat $a>b$. Contoh $a=10,b=1$: $0\le0$ benar tetapi $10\le1$ salah.
9. $(b+d)-(a+c)=(b-a)+(d-c)>0$. Penyangkal: $a=2,b=3,c=1,d=9$; $a-c=1$, $b-d=-6$, jadi $1<-6$ salah.
10. $(b-c)-(a-d)=(b-a)+(d-c)>0+0=0$ karena suku pertama positif dan kedua tak negatif. Jadi hasil ketat.

### B. Penyelesaian satu variabel

Pada jawaban interval di bawah ini, gambar mengikuti notasi: tanda kurung berarti titik kosong (jika ujung real), kurung siku titik penuh; dari batas menuju tak hingga gunakan panah. Jika seluruh garis adalah solusi, arsir semua arah; untuk himpunan kosong jangan arsir.

11. $x\le21$. Jadi $(-\infty,21]$.
12. $y>-7$. Jadi $(-7,\infty)$.
13. $7x\ge28\iff x\ge4$. Jadi $[4,\infty)$.
14. $-9t<36\iff t>-4$. Jadi $(-4,\infty)$.
15. $p\ge-3$. Jadi $[-3,\infty)$.
16. $z>-30$. Jadi $(-30,\infty)$.
17. $-3m\ge48\iff m\le-16$. Jadi $(-\infty,-16]$.
18. $5u+2>28\iff u>26/5$. Jadi $(26/5,\infty)$.
19. $12x-6\ge3x+12\iff9x\ge18\iff x\ge2$. Jadi $[2,\infty)$.
20. $-12y-8>5y-42\iff-17y>-34\iff y<2$. Jadi $(-\infty,2)$.
21. $8-6r\le20\iff-6r\le12\iff r\ge-2$. Jadi $[-2,\infty)$.
22. $-10x\ge10\iff x\le-1$. Jadi $(-\infty,-1]$.
23. $-2x>-14\iff x<7$. Jadi $(-\infty,7)$.
24. $42-32x\le18x+17\iff-50x\le-25\iff x\ge1/2$. Jadi $[1/2,\infty)$.
25. $3(x+3)-2(2x-1)\ge24\iff -x+11\ge24\iff x\le-13$. Jadi $(-\infty,-13]$.
26. $25-6x<-6x+20\iff25<20$ (salah). Jadi $\varnothing$.
27. $6x-10\le6x-10\iff0\le0$. Jadi $\mathbb R$.
28. $4x+9\le x+3\iff3x\le-6\iff x\le-2$. Jadi $(-\infty,-2]$.
29. $7x<42\iff x<6$. Jadi $(-\infty,6)$.
30. $2x+2\ge x+9\iff x\ge7$. Jadi $[7,\infty)$.

### C. Majemuk, grafik dan domain

31. Kurangi 3 pada semua bagian menjadi $-10<x\le2$. $S=(-10,2]$, titik kiri kosong, kanan penuh.
32. Kurangi 5: $-9\le-3x<6$. Bagi $-3$: $3\ge x>-2$. Jadi $(-2,3]$.
33. Kali 5: $5<4u-3\le45$. Tambah 3, bagi 4: $2<u\le12$. Jadi $(2,12]$.
34. Kali $-3$: $6\ge7-5v>-24$. Kurangi 7: $-1\ge-5v>-31$. Bagi $-5$: $1/5\le v<31/5$. Jadi $[1/5,31/5)$.
35. $4x=16\iff x=4$. Hanya satu titik penuh pada 4, tidak ada arsiran sinar.
36. $y=-75$. Beri titik penuh pada -75, misalnya tanda sumbu -100, -75, -50, -25, 0.
37. Kiri: $-6<2x\iff x>-3$. Kanan: $x\le9$. Irisan $(-3,9]$; kiri kosong, kanan penuh.
38. Irisan kosong karena 4 tidak memenuhi syarat kedua dan semua titik lain gagal salah satunya. Gabungan seluruh real karena tiap bilangan berada di salah satu sisi termasuk 4.
39. $(-\infty,-1)\cup[6,\infty)$: kiri dari -1 titik kosong, kanan dari 6 titik penuh; daerah tengah tidak diarsir.
40. Bagi 2: $-2<x\le4$. Irisan dengan integer memberi $\{-1,0,1,2,3,4\}$, enam titik diskret.

### D. Pemodelan

41. $13+4.6n\le50$ memberi $n\le37/4.6=185/23\approx8.043$. Karena $n$ integer tak negatif, $\{0,\ldots,8\}$. 8 kotak memberi 49.8 kg; 9 memberi 54.4 kg.
42. $0<w<55/9$. Tak ada maksimum real karena titik tengah dengan $55/9$ selalu lebih besar dari anggota sebelumnya dan masih di bawah batas. Integer positif terbesar 6 karena $54<55<63$.
43. $3q-q<16\iff q<8$, dengan $q>0$. Pasangan $\{(3q,q):0<q<8\}$. Tidak ada minimum/maksimum real; ambil separuh $q$ untuk memperkecil atau $(q+8)/2$ untuk memperbesar. Integer positif $q=1,\ldots,7$; pasangan terkecil $(3,1)$, terbesar $(21,7)$, karena $p$ meningkat bersama $q$.
44. $12+7h\le36+3h\iff h\le6$. Domain memberi $[0,6]$. B lebih murah saat $h>6$, pertama pada 7 jam integer.
45. $2x-3\ge17\iff2x\ge20\iff x\ge10$.
46. $\{-3,0,3,6\}$. $-6$ di luar batas kiri; 9 di luar batas kanan.
47. $10\le25-0.5h<20\iff-15\le-0.5h<-5$. Bagi negatif menjadi $30\ge h>10$, jadi $(10,30]$. Domain nonnegatif tidak mempersempit lagi.
48. $a>0$ menghasilkan $x<0$. $a<0$ menghasilkan $x>0$ dan $a=0$ membuat $0<0$ selalu salah. Jadi tepat $(0,\infty)$ untuk parameter $a$.

### E. Review

49. $2^4u^{12}v^8=16u^{12}v^8$, dengan pangkat diterapkan ke setiap faktor.
50. $|-11|=11$, $-|-11|=-11$, lawan berikutnya 11 dan lawan luar $-11$.
51. $6x^2+21x-10x-35=6x^2+11x-35$.
52. $0.15n=18.9$, sehingga $n=126$.
53. Alas $a>0$, $a+3a+3a=56$, jadi $a=8$, kaki 24 dan 24. $8+24>24$, sehingga tidak ada pelanggaran syarat dasar panjang sisi.
54. Faktor bersama monomial mencakup $2,3,6,x,x^2,2x,3x,6x,2x^2,3x^2,6x^2$ (juga faktor 1). FPB koefisien 6, pangkat $x$ minimum 2, maka $6x^2(3x-2+x^3)$. Ekspansi memulihkan tiga suku semula.
55. $y=-4(-3)+2=14$, pasangan $(-3,14)$.
56. $3s=4(10-1)=36$, $s=12$, pasangan $(2,12)$.

## 11. Evaluasi penguasaan tanpa kunci

1. Jelaskan empat tanda urutan, contoh batas yang termasuk dan tidak termasuk, serta beda $\ne$.
2. Buktikan transitivitas $<$ dari kepositifan jumlah dan definisi urutan.
3. Buktikan aturan pembalikan tanda saat dibagi konstanta negatif, termasuk relasi tak ketat.
4. Buktikan bahwa menambahkan ekspresi real $g(x)$ pada kedua ruas tidak mengubah himpunan solusi selama domain tetap.
5. Selesaikan dan gambar $8-3(2x+5)\le4x-9$.
6. Selesaikan $(7u+4)/(-5)>3$.
7. Selesaikan $0.031-0.19z\ge0.12z-0.279$ secara eksak.
8. Selesaikan $5x+3>5(x+1)$; jelaskan apakah ada solusi.
9. Tentukan semua kasus parameter $k$ bagi $kx-2\ge5$.
10. Selesaikan dan gambar $-9<(3-5t)/2\le11$.
11. Berikan himpunan solusi $x\ge-3$ dan $x<4$, lalu ganti "dan" dengan "atau" dan bandingkan.
12. Gambar solusi $-12p=480$ memakai skala 10 atau 20; labeli sumbu.
13. Jelaskan mengapa menggambar $x>5$ berbeda dengan menggambar $x=5$; sertakan tiga titik uji.
14. Sebuah peti hipotetis memuat massa total kurang dari 32 kg. Tara 5 kg, paket 3 kg. Tentukan seluruh pilihan integer dan terbesar.
15. Dua bilangan real positif dengan rasio $5:1$ mempunyai selisih kurang dari 32. Temukan semua pasangan dan buktikan apakah maksimum ada.
16. Berikan contoh satu pertidaksamaan linear di $\mathbb R$ yang memiliki nol solusi dan kondisi majemuk yang memiliki tepat satu solusi. Jelaskan domain.
17. Selesaikan $2q+1=5p-8$ untuk $p=-1$, nyatakan pasangan $(p,q)$ dan jelaskan berapa sumbu ruang acuannya.
18. Periksa kekeliruan: dari $1<4$ dan $3<8$ disimpulkan $1-3<4-8$. Nyatakan aturan batas selisih yang sah serta buktikan.

Target penguasaan: minimal 15/18, dengan nomor 2–4, 8–10 dan 15 benar secara alasan. Jika masih sering membalik tanda saat mengurangi atau gagal membalik saat membagi negatif, ulangi §3 dan dua contoh di §4 sebelum melanjutkan. Kecepatan menghitung tidak menggantikan pemeriksaan domain dan bukti.

**Cakupan:** R2 §5.7 dan §7.2 dibahas lengkap sampai jenis latihan review. R1 §3.4 telah dibaca; konsep awal hlm. 75–79 dan pembuktian dasar diajarkan di sini. Seksi tersebut kini diaudit tuntas bersama [Bagian B](ch02-02b-order-proofs.md), yang membahas seluruh keluarga bukti produk berurutan, kebalikan, perbandingan silang, pangkat/akar monoton, perbandingan pecahan berbobot, serta rasional berdasarkan tanda penyebut dan kuadrat sederhana (hlm. 77–81).
