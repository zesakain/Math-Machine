# Bab 3.2 B — Faktor bersama terbesar dan pengelompokan

> **Sumber utama:** Ellis–Burzynski (R2), *Elementary Algebra*, §§6.4–6.5, hlm. 362–370 (PDF hlm. 370–378, berhenti pada heading §6.6). Pembahasan jawaban terkait hlm. 402–404 (PDF 410–412). Halaman 364, 366–370 diperiksa visual, demikian pula jawaban sumber hlm. 403–404. Semua penjelasan, contoh, latihan, dan pembuktian di bawah disusun sendiri; sumber memberi cakupan konsep, bukan soal yang disalin. Kredit bahasa H28–H29 pada [REFERENCES](../../REFERENCES.md). 

## 1. Dari faktor yang diketahui ke faktor yang harus ditemukan

Pada Bab 3.2 A kita sudah mampu melengkapi lubang dalam persamaan bentuk perkalian, misalnya $7x\cdot\Box=21x^3-14x^2$. Sekarang lubangnya ada di kedua tempat:

```math
21x^3-14x^2=\Box\cdot\Box.
```

Pertanyaan pertama bukan “rumus apa yang perlu dihafal?” tetapi “apa yang dimiliki kedua suku itu secara bersamaan?”

Bayangkan terdapat 21 kelompok potongan yang masing-masing berjumlah $x^3$ dan 14 kelompok yang masing-masing berjumlah $x^2$ dengan tanda pengurangan. Kita tidak perlu menyatakan bahwa $x$ adalah panjang atau bahwa potongan negatif adalah objek fisik. Analogi tersebut hanya untuk mengenali struktur. Secara eksak, karena $21=7\cdot3$, $14=7\cdot2$, $x^3=x^2x$, maka

```math
\begin{aligned}
21x^3-14x^2
 &= (7x^2)(3x)-(7x^2)(2)\\
 &=7x^2(3x-2).
\end{aligned}
```

Ada banyak bentuk benar: $7x(3x^2-2x)$, $x^2(21x-14)$, bahkan $(-7x^2)(-3x+2)$. Kita mencari suatu faktor monomial yang memuat seluruh pembagian bersama atas koefisien bulat dan pangkat peubah. Bentuk pertama meninggalkan faktor $x$ yang sebenarnya masih bisa keluar. Bentuk kedua masih memiliki pembagi $7$ pada setiap koefisien. Bentuk ketiga menggunakan tanda minus pada faktor luar tetapi memenuhi tujuan yang sama.

Sebelum melangkah, pastikan Anda bisa menjawab: bila $7x^2$ dikeluarkan, dari mana datangnya angka $3$ dan $-2$? Jawabannya berasal dari hasil bagi setiap suku, bukan dari penghapusan secara visual. Ekspansi balik adalah cara menguji setiap jawaban secara formal.

**Target.** Setelah bab ini Anda dapat menemukan seluruh faktor monomial bersama; menentukan konvensi tanda yang nyaman; membedakan faktor dari hasil bagi rasional; membaca kelompok berulang sebagai satu unit; menemukan faktor bersama yang sebelumnya tersembunyi melalui pengelompokan; dan membedakan batas metode dari kesimpulan bahwa polinomial tidak dapat difaktorkan.

## 2. Definisi, bahasa, dan konvensi

- *Greatest common factor* (GCF), atau faktor sekutu/bersama terbesar, terdiri dari kata *greatest* (bentuk superlatif dari *great*, terbesar), *common* (bersama, dari Latin *communis* melalui Anglo-French dan Middle English), dan *factor* (akar Latin *facere*, melakukan/membuat; H28). FPB bilangan adalah kasus dasarnya. Di sini faktor berupa monomial, bukan sekadar bilangan.
- *Pengelompokan* (*grouping*) adalah tindakan menempatkan suku-suku sebagai kelompok dengan alasan matematis. *Group* berasal melalui Prancis *groupe* dari Italia *gruppo*, berkerabat dengan kata yang berarti ikatan/kumpulan (H29). Jangan disamakan dengan istilah formal grup dalam aljabar abstrak.
- *Heuristik* (*heuristic*) berakar pada Yunani *heuriskein*, menemukan, melalui Latin Baru dan Jerman (H29). Artinya petunjuk untuk menemukan solusi, bukan teorema yang menjamin selalu berhasil. “Coba kelompokkan empat suku menjadi dua pasang” adalah heuristik.
- *Koefisien*, *monomial*, *polinomial*, *faktorisasi*, *hasil bagi*, *identitas* telah dikembangkan pada Bab 1–3.2 A. Kita gunakan arti yang sama. Ungkapan “bentuk baku” berarti suku sejenis sudah digabung dan suku nol dihilangkan. 

Kata terbesar dapat menyesatkan. Untuk faktor positif bilangan bulat, 6 memang lebih besar dari 3. Tetapi $6x$ dan $3x$ sebagai fungsi tidak selalu tunduk pada urutan itu: jika $x=-1$, nilainya $-6< -3$. Sifat yang kita pakai adalah *keterbagian*, bukan nilai setelah substitusi.

Untuk polinomial tak nol berkoefisien bulat, GCF **monomial** kanonis dipilih dengan koefisien bulat positif. Setiap monomial bulat yang membagi semua suku juga membagi GCF tersebut. Ini tujuan lebih tepat daripada “faktornya kelihatan besar”.

Perhatikan bahwa di polinomial berkoefisien real, angka nonnol berapa pun dapat keluar sebagai pengali karena sisanya masih real. Maka tidak ada koefisien real positif terbesar menurut urutan biasa. Kita sengaja menggunakan konvensi bulat bila semua koefisien bulat; untuk rasional bisa memakai metode penyebut bersama pada §4. Pangkat peubah yang boleh keluar ditentukan tetap dengan syarat bahwa sisa adalah polinomial.

**Epistemologi.** Definisi GCF menyatakan objek yang akan dicari. Konvensi tanda menentukan wakil objek; bukan hukum alam. Distribusi dan hukum pangkat akan membuktikan bahwa prosedur menghitung GCF benar. Contoh membantu memahami; pengecekan substitusi hanya menguji pada nilai tertentu. Bukti tidak bergantung pada terjemahan kata.

## 3. Menemukan faktor monomial bersama: koefisien dan pangkat

Untuk bentuk baku yang bukan nol, tulis setiap suku sebagai koefisien nonnol dikali peubah berpangkat bilangan bulat tak negatif. Misalnya:

```math
P=36a^5b^2c-24a^3b^4c^3+60a^4bc^2.
```

Buat tabel pembagian informasi, jangan tebak dari suku pertama saja.

| Suku | Koefisien mutlak | Pangkat $a$ | Pangkat $b$ | Pangkat $c$ |
|---|---:|---:|---:|---:|
| $36a^5b^2c$ | 36 | 5 | 2 | 1 |
| $-24a^3b^4c^3$ | 24 | 3 | 4 | 3 |
| $60a^4bc^2$ | 60 | 4 | 1 | 2 |
| Bagian bersama | $\operatorname{FPB}(36,24,60)=12$ | 3 | 1 | 1 |

Angka koefisien di bagian bersama adalah FPB (gunakan faktor prima atau algoritme pembagian), bukan minimum biasa. Di sisi lain, pangkat bersama adalah minimum biasa, bukan FPB bilangan pangkat. Mengapa? Kita akan mengeluarkan $a^3$ dari semuanya, dan tidak dapat mengeluarkan $a^4$ dari suku kedua tanpa meninggalkan $a^{-1}$. Kita membutuhkan polinomial, bukan ekspresi rasional.

Dari tabel, $D=12a^3bc$. Bagi setiap suku secara formal dengan monomial itu, dengan menuliskan sisa melalui perhitungan koefisien dan pengurangan pangkat:

```math
\begin{aligned}
36a^5b^2c&=D(3a^2b),\\
-24a^3b^4c^3&=D(-2b^3c^2),\\
60a^4bc^2&=D(5ac).
\end{aligned}
```

Tambahkan ketiganya melalui distribusi balik:

```math
P=12a^3bc(3a^2b-2b^3c^2+5ac).
```

Suku terakhir dalam kelompok kembali menghasilkan $60a^4bc^2$, bukan $60a^5bc^2$. Tuliskan hasil perkalian balik satu per satu bila Anda belum yakin.

**Bukti untuk banyak suku dan banyak peubah.** Misalkan $t_i=c_i x_1^{e_{i1}}\cdots x_k^{e_{ik}}$, dengan $c_i$ bulat nonnol dan seluruh $e_{ij}\ge0$ integer. Tetapkan $g=\operatorname{FPB}(|c_1|,\ldots,|c_r|)$ dan $m_j=\min_i e_{ij}$. Definisikan

```math
D=g x_1^{m_1}\cdots x_k^{m_k}.
```

Karena $g$ membagi setiap $c_i$ dan $m_j\le e_{ij}$, bentuk

```math
Q_i=(c_i/g)x_1^{e_{i1}-m_1}\cdots x_k^{e_{ik}-m_k}
```

adalah monomial dengan koefisien bulat. Dengan perkalian, $DQ_i=t_i$. Distributivitas memberi $D\sum_i Q_i=\sum_i t_i=P$. Itu membuktikan $D$ benar-benar membagi semua suku. Sekarang anggap $E=d x_1^{n_1}\cdots x_k^{n_k}$ dengan $d\ne0$ bulat adalah faktor monomial lain yang membagi semua suku.

Dari kriteria faktor monomial pada 3.2 A, $|d|$ membagi semua $|c_i|$, sehingga membagi $g$ menurut sifat FPB; $n_j\le e_{ij}$ untuk semua $i$, sehingga $n_j\le m_j$. Karenanya $E$ membagi $D$. Ini membuktikan “terbesar” dalam arti keterbagian.

Sisa mempunyai FPB koefisien 1 dan minimum pangkat 0 pada setiap peubah: sebab setiap pangkat minimum dicapai setidaknya satu suku, dan pembagian dengan seluruh FPB menghilangkan pembagi numerik bersama selain 1 (dan −1).

**Pangkat hilang adalah nol, bukan tidak diketahui.** Pada $14p^4q^2+21p^2+35q^3$ pangkat $p$ pada suku terakhir adalah 0 secara formal; pangkat $q$ pada suku kedua juga 0. Faktor monomial bersama hanya $7$; hasilnya $7(2p^4q^2+3p^2+5q^3)$. Memilih $7pq$ salah, meskipun $p$ dan $q$ muncul di beberapa suku.

**Bentuk baku lebih dulu.** $8x^3-2x^3+12x^2=6x^3+12x^2=6x^2(x+2)$. Jika kita hanya melihat tiga suku yang tertulis, GCF-nya $2x^2$. Itu adalah faktor yang benar pada daftar awal, tetapi belum mencapai GCF suku-suku bentuk baku.

Contoh ekstrem $9z^4+3z^4=12z^4$: bentuk baku adalah satu suku, dan seluruh $12z^4$ dapat dikalikan 1. Bila seluruh suku hilang, misalnya $2y-2y=0$, setiap monomial nonnol membagi nol di kelas ini, termasuk pangkat yang tak terbatas; tidak ada satu GCF monomial nonnol terbesar yang bisa dibaca seperti biasa. Laporkan polinomial nol sebagai kasus khusus.

## 4. Tanda, rasional, dan batas faktorisasi monomial

### Keluarkan minus ketika membantu

Pertimbangkan $-45u^5+30u^3-15u^2$. GCF positif $15u^2$ menghasilkan

```math
15u^2(-3u^3+2u-1).
```

Keluarkan $-15u^2$ jika ingin suku pertama di dalam kurung positif:

```math
-15u^2(3u^3-2u+1).
```

Kedua jawaban setara karena perkalian dengan $-1$ dua kali tidak mengubah produk. R2 memakai pilihan bertanda negatif ketika bermanfaat; kita bedakan pilihan tanda dari definisi kanonis positif. Jangan hanya mengubah tanda suku pertama di kurung. Minus luar harus mengenai semua suku.

Contoh lain, $-6x^2-15x+9=-3(2x^2+5x-3)$. Coba ekspansikan $-3(-2x^2+5x-3)$. Hasilnya $6x^2-15x+9$; satu tanda berubah dan jawaban itu keliru.

### Bila koefisien pecahan

Cari faktor rasional dengan cara yang terdefinisi: kalikan semua koefisien dengan penyebut positif bersama $L$, hitung FPB bulat $h$ dari bilangan-bilangan hasilnya, lalu pakai $h/L$. Misalnya

```math
\frac{7}{12}x^4+\frac{35}{18}x^2.
```

Ambil $L=36$: hasil koefisien $21,70$ mempunyai FPB 7. Pangkat terendah 2, sehingga

```math
\frac{7}{12}x^4+\frac{35}{18}x^2
=\frac{7}{36}x^2(3x^2+10).
```

Mengapa pemilihan $L$ tidak mengubah hasil ini? Untuk dua penyebut bersama $L_1,L_2$, ambil KPK $M$ keduanya. Mengalikan semua bilangan bulat dari $L_i$ dengan $M/L_i$ mengalikan FPB dengan konstanta positif itu.

Membagi FPB baru dengan $M$ mengembalikan nilai $h_i/L_i$ pada kedua kasus. Jadi konvensi koefisien rasional ini konsisten. Artinya, sisa koefisien bulat saling tidak mempunyai pembagi bersama lebih besar dari 1. Bukan klaim bahwa ia adalah koefisien terbesar dari seluruh bilangan rasional.

### Faktor monomial vs hasil bagi yang hanya ada sebagian domain

Identitas $18t^3-12t^2=6t^2(3t-2)$ berlaku pada semua $t\in\mathbb R$, termasuk $t=0$. Namun hasil bagi numerik langsung $(18t^3-12t^2)/(6t^2)$ hanya terdefinisi bila $t\ne0$. Faktorisasi formal tidak dilarang oleh hal tersebut.

Bagaimana jika kita meminta faktor $6t^3$? Pada $t\ne0$ hasil baginya $3-2/t$, tetapi bukan polinomial. Jadi $6t^3$ **bukan** faktor polinomial dari bentuk itu. Di R2 latihan review 6.150 hlm. 367, faktor yang disebut memiliki pangkat $a^3$ padahal salah satu suku memuat $a^2$.

Secara visual sumber memang menyatakan itu sebagai faktor; dalam konteks polinomial klaim itu tidak valid. Hasil bagi rasional mempunyai pembatasan $a\ne0$; jangan menciptakan jawaban polinomial. Kekeliruan jenis ini menjadi latihan membedakan klaim yang perlu dibuktikan dari kalimat perintah.

Mengeluarkan GCF bukan selalu menyelesaikan faktorisasi. Misalnya $15w^3-15w=15w(w^2-1)$. Sisa tidak memiliki faktor monomial bersama, tetapi sebagai produk $(w-1)(w+1)$ masih dapat diurai. Arah pembelajaran berikutnya akan membahas produk khusus. Kitab ini tidak menggunakan “tidak menemukan monomial bersama” untuk menyimpulkan bahwa tidak ada faktor lain.

## 5. Kelompok berulang adalah satu faktor

Distribusi tidak mengatakan bahwa $A$ harus berupa satu huruf. Ia menyatakan $UA+VA=(U+V)A$ untuk kuantitas yang sesuai. Jadi kita dapat memandang bagian dalam kurung sebagai satu objek sementara.

Ambil $7r(p+3)+11s(p+3)$. Dengan $A=p+3$,

```math
7rA+11sA=(7r+11s)A.
```

Substitusikan kembali: $(p+3)(7r+11s)$. Huruf sementara hanya penamaan (bukan peubah bebas baru untuk sistem persamaan); pada seluruh langkah $A$ merepresentasikan ekspresi yang sama.

Contoh dengan dua lapis faktor: $18x^3(y-8)-24x^2(y-8)$. Kedua suku mengandung $y-8$ dan $6x^2$,

```math
\begin{aligned}
18x^3(y-8)-24x^2(y-8)
 &=(y-8)(18x^3-24x^2)\\
 &=6x^2(y-8)(3x-4).
\end{aligned}
```

Kita dapat melakukan urutan sebaliknya: keluarkan $6x^2$ dahulu hingga $6x^2[3x(y-8)-4(y-8)]$, kemudian $y-8$. Hasil setara karena distribusi, asosiativitas dan komutativitas perkalian real.

Perhatikan tanda kelompok. $u-v$ bukan $v-u$, tetapi $v-u=-(u-v)$. Untuk $5a(u-v)+9b(v-u)$, gantilah suku kedua dengan $-9b(u-v)$, lalu

```math
5a(u-v)+9b(v-u)=(u-v)(5a-9b).
```

Bila $u=v$, setiap kelompok bernilai nol. Identitas perkalian tetap sah. Jangan berpikir bahwa kita telah membagi dengan nol: konstruksi faktor dilakukan dari distribusi, bukan pembagian angka yang dihitung pada titik tersebut.

Contoh yang lebih panjang: $14x^3(p+q)^2+21x^5(p+q)^2=7x^3(p+q)^2(2+3x^2)$. Jika pangkat kelompok tidak sama, tulis faktor secara eksplisit; $8x(y+2)^3-12x^2(y+2)^2$ memiliki faktor tampak $4x(y+2)^2$ dan sisanya $2(y+2)-3x$. Periksa kedua suku kembali; tanda dari koefisien masuk melalui hasil bagi.

Semua contoh mengeluarkan faktor yang nyata dalam bentuk tertulis. Ini bukan algoritme lengkap mencari FPB dari dua polinomial sebarang. Misalnya $p^2-1$ dan $p-1$ tidak tampak memiliki kelompok tekstual yang identik, tetapi yang pertama adalah $(p-1)(p+1)$. Menemukan faktor yang belum tampak adalah tema bab selanjutnya.

## 6. Pengelompokan: membangun faktor yang belum terlihat

Lihat $6ax+10ay-9bx-15by$. GCF monomial dari seluruh empat suku adalah 1. Namun mengelompokkan suku menghasilkan dua suku baru yang berbagi faktor:

```math
\begin{aligned}
6ax+10ay-9bx-15by
&=(6ax+10ay)+(-9bx-15by)\\
&=2a(3x+5y)-3b(3x+5y)\\
&=(2a-3b)(3x+5y).
\end{aligned}
```

Bagaimana kita tahu itu bukan kebetulan? Karena faktor $3x+5y$ tampak persis sama setelah setiap pasangan difaktorkan. Langkah terakhir benar oleh distribusi balik. Terlebih dahulu tanda minus di depan pasangan kedua harus diterapkan merata. Bentuk $-3b(3x-5y)$ akan menghasilkan suku terakhir positif, bukan negatif.

Ada pemasangan lain. Susun suku ke-1 bersama ke-3 dan ke-2 bersama ke-4:

```math
\begin{aligned}
(6ax-9bx)+(10ay-15by)
&=3x(2a-3b)+5y(2a-3b)\\
&=(3x+5y)(2a-3b).
\end{aligned}
```

Produk ini sama dengan sebelumnya. Komutativitas menjaga kesetaraan meski urutan faktor berubah.

Coba $12x^2-8x-15xy+10y$. Bila pasangan awal tampak tidak menjanjikan, kumpulkan $12x^2-8x$ dan $-15xy+10y$. Tarik $4x$ dari yang pertama dan $-5y$ dari yang kedua:

```math
4x(3x-2)-5y(3x-2)=(4x-5y)(3x-2).
```

Jika memilih $5y$ positif pada pasangan kedua, sisanya $-3x+2$ yakni negatif dari kelompok pertama. Menyamakan tanda dahulu adalah keputusan yang sah. Heuristik “ambil tanda suku pertama” sering membantu, tetapi pilihan tanda sebaliknya tetap menghasilkan identitas bila ditangani konsisten.

### Prosedur untuk empat suku

1. Sederhanakan suku sejenis. Bila GCF seluruh polinomial bukan 1, keluarkan dulu agar pasangan lebih sederhana.
2. Beri label empat suku sisa sesuai urutan tampilan $1,2,3,4$ (label hanyalah nama, bukan koefisien).
3. Untuk tiap pasangan, tarik GCF monomial; gunakan tanda sehingga koefisien suku pertama dalam **bentuk baku dengan urutan tetap** positif.
4. Bandingkan kedua sisa. Jika identik, keluarkan sisa itu sebagai faktor bersama; jika berbeda tanda saja, pindahkan tanda ke pengali luar. Verifikasi perluasan.
5. Bila perlu uji ketiga pemasangan $(12)(34)$, $(13)(24)$, $(14)(23)$. Hanya tiga: suku 1 harus dipasangkan dengan tepat satu dari tiga suku lain; dua yang belum dipakai harus berpasangan.
6. Jika seluruh pemasangan gagal, laporkan **tidak dapat difaktorkan melalui metode dua pasang ini**, bukan bahwa polinomial itu mustahil difaktorkan.

Tabel berikut menunjukkan kegagalan yang benar-benar diperiksa, bukan hanya dicoba satu kali. Gunakan $P=2x^3+5x^2+7y+9$ dan urutan suku tersebut.

| Pasangan | Sisa pasangan pertama | Sisa pasangan kedua |
|---|---|---|
| $(12)(34)$ | $2x+5$ | $7y+9$ |
| $(13)(24)$ | $2x^3+7y$ | $5x^2+9$ |
| $(14)(23)$ | $2x^3+9$ | $5x^2+7y$ |

Tidak ada sisa yang identik setelah normalisasi monomial. Faktor konstan lain tidak menyulap suku dengan pola peubah berbeda menjadi sama. Karena itu tidak ada pemasangan dua pasangan standar. Kita belum memeriksa semua faktorisasi mungkin.

## 7. Heuristik, batas metode, dan review lintas materi

Sumber R2 memberikan tanda untuk mencoba pengelompokan: tidak ada faktor semua suku (selain unit), atau jumlah suku genap. Bedakan *petunjuk* dengan kondisi perlu dan cukup. Banyaknya suku genap tidak menjamin pola berulang setelah pengelompokan, seperti tabel tadi.

Banyaknya suku ganjil pun tidak melarang faktorisasi: $x^2+2xy+y^2$ dapat ditulis $x^2+xy+xy+y^2=x(x+y)+y(x+y)=(x+y)^2$. Ini memakai pemisahan suku tengah terlebih dahulu, bukan memilih pasangan dari tiga suku asli.

Tidak adanya faktor bersama global juga bukan syarat mutlak. Untuk $30z^2a+18za-20z^2b-12zb$,

```math
\begin{aligned}
&=2z(15za+9a-10zb-6b)\\
&=2z[3a(5z+3)-2b(5z+3)]\\
&=2z(3a-2b)(5z+3).
\end{aligned}
```

GCF global dan pengelompokan justru bekerja sama. Selain itu pengelompokan tidak harus dua pasang jika suku lebih banyak: 
$4au+4av+4aw-7bu-7bv-7bw=4a(u+v+w)-7b(u+v+w)=(4a-7b)(u+v+w)$. Prinsip dasarnya tetap distribusi.

**Review yang terhubung.** Sebuah soal bentuk “jumlah ditambah 24% dari jumlahnya menjadi 31” dapat ditulis $x+0.24x=31$. Distribusi balik menghasilkan $(1+0.24)x=31$, sehingga $x=25$. Gunakan operasi aljabar, bukan menebak. Jika $4(p+2)=3(2p-q)$ dan $q=6$, ganti $q$ dahulu: $4p+8=6p-18$, sehingga $p=13$. Masukkan kembali: kedua sisi 60.

Domain: $f(x)=8/(x+3)$ tidak terdefinisi pada $x=-3$. Ini mengikuti syarat penyebut nonnol, bukan bentuk grafik yang kebetulan terlihat. Pertidaksamaan $y\ge -4$ pada **garis bilangan satu dimensi** berarti titik −4 tertutup dan seluruh bilangan di kanannya. Ini bukan daerah pada bidang koordinat; satu peubah real saja yang sedang dibatasi.

```
                         y meningkat →
    ──────┬──────●════════════════════▶
         -5     -4
```

Solusi interval $[-4,\infty)$; titik −4 termasuk. Notasi ilmiah juga bergantung pada faktor: $(4\times10^{-7})(8\times10^{3})=32\times10^{-4}=3.2\times10^{-3}$. Review hukum pangkat: $(a^3b^5)(a^2b^4)=a^5b^9$. Faktor bersama: $16m^4n^3-24m^2n^5=8m^2n^3(2m^2-3n^2)$. Lima contoh terakhir memberi pengingat metode sebelum melanjutkan latihan.

**Batas pengetahuan.** Distribusi adalah dasar teorema faktorisasi di bab ini; tanda dan pemilihan representasi adalah pilihan. Model persentase ditentukan asumsi masalah, bukan identitas untuk sembarang unit. Grafik garis bilangan merepresentasikan himpunan solusi. Angka hasil perhitungan bisa diperiksa dengan substitusi; teorema keterbagian dan kecocokan pasangan dibuktikan secara umum melalui operasi formal. 

## 8. Latihan bertingkat

Jangan membaca pembahasan sebelum mencoba. Nomor 1–38 melatih faktor monomial bersama; 39–50 kelompok berulang; 51–85 pengelompokan dengan pemasangan yang berubah-ubah, termasuk kegagalan metode; 86–97 latihan konsep dan variasi lanjut; 98–105 review kumulatif.

Kerjakan 1–20 dulu, kemudian pilih beberapa dari setiap kelompok. Bila sebuah soal meminta faktor monomial terbesar, tidak perlu menguraikan sisa menjadi produk khusus; bila meminta pengelompokan, periksa sisa dua pasangan.

1. Keluarkan faktor monomial bersama terbesar: $18 x + 30 y$.
2. Keluarkan faktor monomial bersama terbesar: $35 x - 14$.
3. Keluarkan faktor monomial bersama terbesar: $-81 x + 54$.
4. Keluarkan faktor monomial bersama terbesar: $42 x^{2} + 28 x$.
5. Keluarkan faktor monomial bersama terbesar: $22 x^{3} - 33 x^{2}$.
6. Keluarkan faktor monomial bersama terbesar: $36 x^{5} + 48 x^{3}$.
7. Keluarkan faktor monomial bersama terbesar: $9 a^{2} + 15 a + 6$.
8. Keluarkan faktor monomial bersama terbesar: $28 a^{4} - 42 a^{2} + 14 a$.
9. Keluarkan faktor monomial bersama terbesar dengan tanda negatif: $-20 x^{5} + 30 x^{2}$.
10. Keluarkan faktor monomial bersama terbesar dengan tanda negatif: $-16 y^{2} - 24 y - 40$.
11. Keluarkan faktor monomial bersama terbesar dengan tanda negatif: $-28 m^{4} + 35 m^{3} - 7 m$.
12. Keluarkan faktor monomial bersama terbesar: $x^{6} - x^{4}$.
13. Keluarkan faktor monomial bersama terbesar: $24 a^{4} b^{2} + 18 a b^{3}$.
14. Keluarkan faktor monomial bersama terbesar: $30 x^{4} y^{2} - 45 x^{2} y^{5}$.
15. Keluarkan faktor monomial bersama terbesar: $16 a^{5} b - 40 a b^{3} + 24 b^{2}$.
16. Keluarkan faktor monomial bersama terbesar: $39 x^{4} y^{3} z^{2} + 65 x^{3} y^{4} z - 26 x^{2} y^{5} z^{3}$.
17. Keluarkan faktor monomial bersama terbesar: $21 a^{6} b^{2} - 35 a^{4} b + 14 a^{2} b^{4}$.
18. Keluarkan faktor monomial bersama terbesar dengan tanda negatif: $-32 m^{8} n^{4} - 64 m^{6} n^{2} + 48 m^{5} n^{7}$.
19. Keluarkan faktor monomial bersama terbesar: $12 a^{3} + 8 a^{2} + 20 a + 4$.
20. Keluarkan faktor monomial bersama terbesar: $70 x^{5} y - 35 x^{4} y^{2} + 105 x^{3} y^{4} - 140 x^{2} y$.
21. Keluarkan faktor monomial bersama terbesar: $63 p^{9} q^{4} + 21 p^{8} q^{2} - 42 p^{7} q^{6}$.
22. Keluarkan faktor monomial bersama terbesar: $a^{4} b^{2} + a^{3} b^{3} - a^{2} b^{4}$.
23. Keluarkan faktor monomial bersama terbesar: $-98 u^{6} v^{3} + 56 u^{5} v^{2} + 42 u^{3} v^{4}$.
24. Keluarkan faktor monomial bersama terbesar: $27 y^{4} - 18 y^{3} + 45 y^{2} - 9 y$.
25. Keluarkan faktor monomial bersama terbesar: $17 a^{4} + 51 b^{3} - 34 c$.
26. Keluarkan faktor monomial bersama terbesar: $24 x^{6} - 40 x^{2} + 16$.
27. Keluarkan faktor monomial bersama terbesar: $\frac{35 x^{2}}{18} + \frac{5 x}{12}$.
28. Keluarkan faktor monomial bersama terbesar: $-\frac{5 a^{2} b^{2}}{7} + \frac{9 a b}{14}$.
29. Keluarkan faktor monomial bersama terbesar: $\frac{7 x^{6}}{20} - \frac{49 x^{4}}{100} + \frac{21 x^{3}}{50}$.
30. Keluarkan faktor monomial bersama terbesar: $19 x^{2} - 38 y^{2} + 57 z^{2}$.
31. Keluarkan faktor monomial bersama terbesar: $8 x^{17} y^{4} - 12 x^{15} y^{2} + 20 x^{12} y^{9}$.
32. Keluarkan faktor monomial bersama terbesar: $77 a^{5} b c^{3} - 55 a^{3} b^{6} c^{2} + 33 a^{2} b^{2} c^{4}$.
33. Keluarkan faktor monomial bersama terbesar: $18 p^{3} - 27 p^{2} + 36 p - 45$.
34. Keluarkan faktor monomial bersama terbesar dengan tanda negatif: $-44 u^{3} v^{2} + 33 u^{2} v^{3} - 22 u v$.
35. Keluarkan faktor monomial bersama terbesar: $x^{4} y^{3} - x^{2} y^{2} + x y$.
36. Keluarkan faktor monomial bersama terbesar: $56 m^{2} + 84 m + 112$.
37. Keluarkan faktor monomial bersama terbesar: $17 y^{7}$.
38. Keluarkan faktor monomial bersama terbesar: $8 x^{2} + 12 y^{2} + 20 z^{2}$.
39. Keluarkan seluruh faktor yang tampak: $3 a\left(x + 4\right) + 5 b\left(x + 4\right)$.
40. Keluarkan seluruh faktor yang tampak: $8 x\left(y - 6\right) - 12 x^{3}\left(y - 6\right)$.
41. Keluarkan seluruh faktor yang tampak: $2 y\left(p - q\right) + 7 z\left(- p + q\right)$.
42. Keluarkan seluruh faktor yang tampak: $6 a^{2}\left(u + v\right) + 9 a\left(u + v\right)$.
43. Keluarkan seluruh faktor yang tampak: $x^{4}\left(a + b\right) - 5 x^{2}\left(a + b\right)$.
44. Keluarkan seluruh faktor yang tampak: $4 p q\left(x - 2\right) + 10 p^{2} q\left(2 - x\right)$.
45. Keluarkan seluruh faktor yang tampak: $4 a\left(\left(x + y\right)^{2}\right) - 8 b\left(\left(x + y\right)^{2}\right)$.
46. Keluarkan seluruh faktor yang tampak: $3 m\left(y^{2} + 5\right) + 12 m^{4}\left(y^{2} + 5\right)$.
47. Keluarkan seluruh faktor yang tampak: $11 x\left(p + q\right) + 22 x^{3}\left(p + q\right)$.
48. Keluarkan seluruh faktor yang tampak: $3 a b\left(x^{3} - y\right) - 9 a^{2} b\left(x^{3} - y\right)$.
49. Keluarkan seluruh faktor yang tampak: $7 p\left(a - b\right) + 14 q\left(- a + b\right)$.
50. Keluarkan seluruh faktor yang tampak: $6 x y^{2}\left(u + v + 2\right) + 18 x^{3} y\left(u + v + 2\right)$.
51. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $a b - 5 a + 3 b - 15$.
52. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $2 x y + 7 y + 8 x + 28$.
53. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $15 m n - 2 - 10 n + 3 m$.
54. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $2 x^{2} y^{2} - 3 x^{2} + 10 y^{2} - 15$.
55. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $6 a^{3} c^{2} - 3 b c^{2} + 8 a^{3} - 4 b$.
56. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $4 p x^{2} + 35 q y - 20 q x^{2} - 7 p y$.
57. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $12 x^{2} y - 15 x^{2} - 10 x + 8 x y$.
58. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $7 u^{4} - 14 u + 4 u^{3} - 8$.
59. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $a^{7} - 45 - 9 a^{4} + 5 a^{3}$.
60. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $35 x^{3} - 6 y^{4} z - 10 y^{4} + 21 x^{3} z$.
61. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $24 a x y + 54 a x + 12 a y + 27 a$.
62. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $48 x^{2} y^{2} - 40 x y - 80 x y^{2} + 24 x^{2} y$.
63. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $a^{2} x^{5} + 7 b^{4} x^{5} - 14 b^{4} y^{3} - 2 a^{2} y^{3}$.
64. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $10 m^{9} p^{3} + 15 n^{8} p^{3} - 18 n^{8} q^{5} - 12 m^{9} q^{5}$.
65. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $20 a x^{4} + 28 a x - 15 x^{4} - 21 x$.
66. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $6 x^{4} - 7 x - 66 x^{3} + 77$.
67. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $16 p x^{4} - 9 q y^{5} - 24 q x^{4} + 6 p y^{5}$.
68. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $-15 u^{3} x^{2} + 60 u^{2} v x^{2} + 40 v^{3} x^{2} - 10 u v^{2} x^{2}$.
69. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $21 a b x^{2} - 14 c x^{2} + 3 a b - 2 c$.
70. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $10 a^{4} x^{6} - 21 b^{2} y^{5} + 35 a^{4} y^{5} - 6 b^{2} x^{6}$.
71. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $5 m^{3} + 20 m^{2} - 8 m - 32$.
72. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $14 a p + 63 b p + 10 a q + 45 b q$.
73. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $10 x^{3} - 36 y z^{2} - 45 x^{2} y + 8 x z^{2}$.
74. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $10 a^{8} c^{4} + 15 a^{8} x^{2} - 9 b^{7} x^{2} - 6 b^{7} c^{4}$.
75. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $56 m p - 42 m q + 16 n p - 12 n q$.
76. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $105 a x^{8} y^{3} - 196 b x^{6} y^{5} + 140 a x^{6} y^{5} - 147 b x^{8} y^{3}$.
77. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $x y^{3} - 4 x z + 2 y^{3} - 8 z$.
78. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $3 a^{12} p^{8} + 15 b^{10} p^{8} - 7 a^{12} q^{6} - 35 b^{10} q^{6}$.
79. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $8 p^{3} u^{5} - 30 q^{2} v^{7} - 12 p^{3} v^{7} + 20 q^{2} u^{5}$.
80. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $35 x^{3} z^{6} - 21 x^{3} - 12 y^{7} + 20 y^{7} z^{6}$.
81. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $x^{3} + 2 x^{2} + 3 y + 7$.
82. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $4 p q - 5 p + 3 q^{2} - 19$.
83. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $6 x^{3} + 15 x + 12 y^{2} + 21$.
84. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $x^{4} + 2 y^{3} + 3 z^{2} + 5$.
85. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $a^{2} + 2 a b + 3 b^{2} + 5 c$.
86. Sederhanakan suku sejenis sebelum mengeluarkan GCF: $27x^4-9x^4+36x^3$.
87. Sederhanakan dan faktorkan $14p^2q^3+21p^2q^3-7p^2q^3$.
88. Keluarkan faktor bertanda sesuai kebutuhan setelah penggabungan: $8a^3b^2-20a^3b^2-30a^2b$.
89. Keluarkan faktor monomial dari bentuk panjang $12x^5y^2-18x^4y^3+30x^3y^5-6x^5y^2+24x^4y^3-42x^3y^5+18x^2y^2$.
90. Apakah polinomial $11t^3-11t^3$ mempunyai GCF monomial nonnol terbesar?
91. Mengapa $x^6y^2$ tidak dapat menjadi faktor polinomial $x^4y^8+3x^7y^3$?
92. Apakah ada koefisien positif terbesar yang dapat dikeluarkan dari $5x+10$ dalam polinomial berkoefisien real?
93. Keluarkan faktor kelompok dengan pangkat yang tidak sama: $20a^2(p+q)^4-30a^3(p+q)^2$.
94. Uraikan $3u(v+w+z)-5t(v+w+z)+7(v+w+z)$.
95. Gunakan dua cara pengelompokan untuk $35ax-15ay+14bx-6by$.
96. Pisah suku tengah untuk memfaktorkan $a^2+8ab+16b^2$.
97. Kelompokkan menjadi tiga suku per kelompok: $6ax+6ay+6az-11bx-11by-11bz$.
98. Review: jumlah ditambah 35% dari dirinya adalah 54. Temukan jumlahnya.
99. Review: jika $q=4$, selesaikan $3(p-1)=2(2p-q)$.
100. Review: benarkah $5w^4$ merupakan faktor polinomial $15w^4-10w^3$? Cari hasil bagi.
101. Review: sederhanakan $(r^4s^7)(r^3s^2)$.
102. Review: hitung $(6\times10^{-6})(7\times10^4)$ dalam notasi ilmiah.
103. Review: tentukan domain real dari $f(u)=11/(u-7)$.
104. Review: gambar $yge -5$ pada garis bilangan.
105. Review: faktorkan $42p^4q^5+28p^3q^6-14p^2q^7$.

## 9. Pembahasan latihan

Perhatikan hubungan faktor dengan sisa. Angka 1 boleh tidak ditulis di depan kurung; tanda pengali negatif harus selalu mengenai seisi kurung. Pembahasan yang mencantumkan pasangan nomor memakai urutan tampilan persoalan, setelah mengeluarkan GCF global bila ada.

1. $D=6$. Bagi tiap suku: $3 x + 5 y$. Jadi $18 x + 30 y=6\left(3 x + 5 y\right)$.
2. $D=7$. Bagi tiap suku: $5 x - 2$. Jadi $35 x - 14=7\left(5 x - 2\right)$.
3. $D=27$. Bagi tiap suku: $-3 x + 2$. Jadi $-81 x + 54=27\left(-3 x + 2\right)$.
4. $D=14 x$. Bagi tiap suku: $3 x + 2$. Jadi $42 x^{2} + 28 x=14 x\left(3 x + 2\right)$.
5. $D=11 x^{2}$. Bagi tiap suku: $2 x - 3$. Jadi $22 x^{3} - 33 x^{2}=11 x^{2}\left(2 x - 3\right)$.
6. $D=12 x^{3}$. Bagi tiap suku: $3 x^{2} + 4$. Jadi $36 x^{5} + 48 x^{3}=12 x^{3}\left(3 x^{2} + 4\right)$.
7. $D=3$. Bagi tiap suku: $3 a^{2} + 5 a + 2$. Jadi $9 a^{2} + 15 a + 6=3\left(3 a^{2} + 5 a + 2\right)$.
8. $D=14 a$. Bagi tiap suku: $2 a^{3} - 3 a + 1$. Jadi $28 a^{4} - 42 a^{2} + 14 a=14 a\left(2 a^{3} - 3 a + 1\right)$.
9. $D=- 10 x^{2}$. Bagi tiap suku: $2 x^{3} - 3$. Jadi $-20 x^{5} + 30 x^{2}=- 10 x^{2}\left(2 x^{3} - 3\right)$.
10. $D=-8$. Bagi tiap suku: $2 y^{2} + 3 y + 5$. Jadi $-16 y^{2} - 24 y - 40=-8\left(2 y^{2} + 3 y + 5\right)$.
11. $D=- 7 m$. Bagi tiap suku: $4 m^{3} - 5 m^{2} + 1$. Jadi $-28 m^{4} + 35 m^{3} - 7 m=- 7 m\left(4 m^{3} - 5 m^{2} + 1\right)$.
12. $D=x^{4}$. Bagi tiap suku: $x^{2} - 1$. Jadi $x^{6} - x^{4}=x^{4}\left(x^{2} - 1\right)$.
13. $D=6 a b^{2}$. Bagi tiap suku: $4 a^{3} + 3 b$. Jadi $24 a^{4} b^{2} + 18 a b^{3}=6 a b^{2}\left(4 a^{3} + 3 b\right)$.
14. $D=15 x^{2} y^{2}$. Bagi tiap suku: $2 x^{2} - 3 y^{3}$. Jadi $30 x^{4} y^{2} - 45 x^{2} y^{5}=15 x^{2} y^{2}\left(2 x^{2} - 3 y^{3}\right)$.
15. $D=8 b$. Bagi tiap suku: $2 a^{5} - 5 a b^{2} + 3 b$. Jadi $16 a^{5} b - 40 a b^{3} + 24 b^{2}=8 b\left(2 a^{5} - 5 a b^{2} + 3 b\right)$.
16. $D=13 x^{2} y^{3} z$. Bagi tiap suku: $3 x^{2} z + 5 x y - 2 y^{2} z^{2}$. Jadi $39 x^{4} y^{3} z^{2} + 65 x^{3} y^{4} z - 26 x^{2} y^{5} z^{3}=13 x^{2} y^{3} z\left(3 x^{2} z + 5 x y - 2 y^{2} z^{2}\right)$.
17. $D=7 a^{2} b$. Bagi tiap suku: $3 a^{4} b - 5 a^{2} + 2 b^{3}$. Jadi $21 a^{6} b^{2} - 35 a^{4} b + 14 a^{2} b^{4}=7 a^{2} b\left(3 a^{4} b - 5 a^{2} + 2 b^{3}\right)$.
18. $D=- 16 m^{5} n^{2}$. Bagi tiap suku: $2 m^{3} n^{2} + 4 m - 3 n^{5}$. Jadi $-32 m^{8} n^{4} - 64 m^{6} n^{2} + 48 m^{5} n^{7}=- 16 m^{5} n^{2}\left(2 m^{3} n^{2} + 4 m - 3 n^{5}\right)$.
19. $D=4$. Bagi tiap suku: $3 a^{3} + 2 a^{2} + 5 a + 1$. Jadi $12 a^{3} + 8 a^{2} + 20 a + 4=4\left(3 a^{3} + 2 a^{2} + 5 a + 1\right)$.
20. $D=35 x^{2} y$. Bagi tiap suku: $2 x^{3} - x^{2} y + 3 x y^{3} - 4$. Jadi $70 x^{5} y - 35 x^{4} y^{2} + 105 x^{3} y^{4} - 140 x^{2} y=35 x^{2} y\left(2 x^{3} - x^{2} y + 3 x y^{3} - 4\right)$.
21. $D=21 p^{7} q^{2}$. Bagi tiap suku: $3 p^{2} q^{2} + p - 2 q^{4}$. Jadi $63 p^{9} q^{4} + 21 p^{8} q^{2} - 42 p^{7} q^{6}=21 p^{7} q^{2}\left(3 p^{2} q^{2} + p - 2 q^{4}\right)$.
22. $D=a^{2} b^{2}$. Bagi tiap suku: $a^{2} + a b - b^{2}$. Jadi $a^{4} b^{2} + a^{3} b^{3} - a^{2} b^{4}=a^{2} b^{2}\left(a^{2} + a b - b^{2}\right)$.
23. $D=14 u^{3} v^{2}$. Bagi tiap suku: $-7 u^{3} v + 4 u^{2} + 3 v^{2}$. Jadi $-98 u^{6} v^{3} + 56 u^{5} v^{2} + 42 u^{3} v^{4}=14 u^{3} v^{2}\left(-7 u^{3} v + 4 u^{2} + 3 v^{2}\right)$.
24. $D=9 y$. Bagi tiap suku: $3 y^{3} - 2 y^{2} + 5 y - 1$. Jadi $27 y^{4} - 18 y^{3} + 45 y^{2} - 9 y=9 y\left(3 y^{3} - 2 y^{2} + 5 y - 1\right)$.
25. $D=17$. Bagi tiap suku: $a^{4} + 3 b^{3} - 2 c$. Jadi $17 a^{4} + 51 b^{3} - 34 c=17\left(a^{4} + 3 b^{3} - 2 c\right)$.
26. $D=8$. Bagi tiap suku: $3 x^{6} - 5 x^{2} + 2$. Jadi $24 x^{6} - 40 x^{2} + 16=8\left(3 x^{6} - 5 x^{2} + 2\right)$.
27. $D=\frac{5 x}{36}$. Bagi tiap suku: $14 x + 3$. Jadi $\frac{35 x^{2}}{18} + \frac{5 x}{12}=\frac{5 x}{36}\left(14 x + 3\right)$.
28. $D=\frac{a b}{14}$. Bagi tiap suku: $-10 a b + 9$. Jadi $-\frac{5 a^{2} b^{2}}{7} + \frac{9 a b}{14}=\frac{a b}{14}\left(-10 a b + 9\right)$.
29. $D=\frac{7 x^{3}}{100}$. Bagi tiap suku: $5 x^{3} - 7 x + 6$. Jadi $\frac{7 x^{6}}{20} - \frac{49 x^{4}}{100} + \frac{21 x^{3}}{50}=\frac{7 x^{3}}{100}\left(5 x^{3} - 7 x + 6\right)$.
30. $D=19$. Bagi tiap suku: $x^{2} - 2 y^{2} + 3 z^{2}$. Jadi $19 x^{2} - 38 y^{2} + 57 z^{2}=19\left(x^{2} - 2 y^{2} + 3 z^{2}\right)$.
31. $D=4 x^{12} y^{2}$. Bagi tiap suku: $2 x^{5} y^{2} - 3 x^{3} + 5 y^{7}$. Jadi $8 x^{17} y^{4} - 12 x^{15} y^{2} + 20 x^{12} y^{9}=4 x^{12} y^{2}\left(2 x^{5} y^{2} - 3 x^{3} + 5 y^{7}\right)$.
32. $D=11 a^{2} b c^{2}$. Bagi tiap suku: $7 a^{3} c - 5 a b^{5} + 3 b c^{2}$. Jadi $77 a^{5} b c^{3} - 55 a^{3} b^{6} c^{2} + 33 a^{2} b^{2} c^{4}=11 a^{2} b c^{2}\left(7 a^{3} c - 5 a b^{5} + 3 b c^{2}\right)$.
33. $D=9$. Bagi tiap suku: $2 p^{3} - 3 p^{2} + 4 p - 5$. Jadi $18 p^{3} - 27 p^{2} + 36 p - 45=9\left(2 p^{3} - 3 p^{2} + 4 p - 5\right)$.
34. $D=- 11 u v$. Bagi tiap suku: $4 u^{2} v - 3 u v^{2} + 2$. Jadi $-44 u^{3} v^{2} + 33 u^{2} v^{3} - 22 u v=- 11 u v\left(4 u^{2} v - 3 u v^{2} + 2\right)$.
35. $D=x y$. Bagi tiap suku: $x^{3} y^{2} - x y + 1$. Jadi $x^{4} y^{3} - x^{2} y^{2} + x y=x y\left(x^{3} y^{2} - x y + 1\right)$.
36. $D=28$. Bagi tiap suku: $2 m^{2} + 3 m + 4$. Jadi $56 m^{2} + 84 m + 112=28\left(2 m^{2} + 3 m + 4\right)$.
37. $D=17 y^{7}$. Bagi tiap suku: $1$. Jadi $17 y^{7}=17 y^{7}\left(1\right)$.
38. $D=4$. Bagi tiap suku: $2 x^{2} + 3 y^{2} + 5 z^{2}$. Jadi $8 x^{2} + 12 y^{2} + 20 z^{2}=4\left(2 x^{2} + 3 y^{2} + 5 z^{2}\right)$.
39. $x + 4$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $3 a + 5 b$; hasil $\left(x + 4\right)\left(3 a + 5 b\right)$.
40. $y - 6$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $- 12 x^{3} + 8 x$; hasil $4 x\left(y - 6\right)\left(-3 x^{2} + 2\right)$.
41. $p - q$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $2 y - 7 z$; hasil $\left(p - q\right)\left(2 y - 7 z\right)$.
42. $u + v$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $6 a^{2} + 9 a$; hasil $3 a\left(u + v\right)\left(2 a + 3\right)$.
43. $a + b$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $x^{4} - 5 x^{2}$; hasil $x^{2}\left(a + b\right)\left(x^{2} - 5\right)$.
44. $x - 2$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $- 10 p^{2} q + 4 p q$; hasil $2 p q\left(x - 2\right)\left(-5 p + 2\right)$.
45. $\left(x + y\right)^{2}$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $4 a - 8 b$; hasil $4\left(\left(x + y\right)^{2}\right)\left(a - 2 b\right)$.
46. $y^{2} + 5$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $12 m^{4} + 3 m$; hasil $3 m\left(y^{2} + 5\right)\left(4 m^{3} + 1\right)$.
47. $p + q$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $22 x^{3} + 11 x$; hasil $11 x\left(p + q\right)\left(2 x^{2} + 1\right)$.
48. $x^{3} - y$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $- 9 a^{2} b + 3 a b$; hasil $3 a b\left(x^{3} - y\right)\left(-3 a + 1\right)$.
49. $a - b$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $7 p - 14 q$; hasil $7\left(a - b\right)\left(p - 2 q\right)$.
50. $u + v + 2$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $18 x^{3} y + 6 x y^{2}$; hasil $6 x y\left(u + v + 2\right)\left(3 x^{2} + y\right)$.
51. Pasang 1,2 dan 3,4: $a\left(b - 5\right)+3\left(b - 5\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(a + 3\right) \left(b - 5\right)$.
52. Pasang 1,2 dan 3,4: $y\left(2 x + 7\right)+4\left(2 x + 7\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(2 x + 7\right) \left(y + 4\right)$.
53. Pasang 1,3 dan 2,4: $5 n\left(3 m - 2\right)+1\left(3 m - 2\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(3 m - 2\right) \left(5 n + 1\right)$.
54. Pasang 1,2 dan 3,4: $x^{2}\left(2 y^{2} - 3\right)+5\left(2 y^{2} - 3\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(x^{2} + 5\right) \left(2 y^{2} - 3\right)$.
55. Pasang 1,2 dan 3,4: $3 c^{2}\left(2 a^{3} - b\right)+4\left(2 a^{3} - b\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(2 a^{3} - b\right) \left(3 c^{2} + 4\right)$.
56. Pasang 1,3 dan 2,4: $4 x^{2}\left(p - 5 q\right)- 7 y\left(p - 5 q\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(p - 5 q\right) \left(4 x^{2} - 7 y\right)$.
57. $D=x$; setelah dibagi, $12 x y - 15 x - 10 + 8 y$. Pasang 1,2 dan 3,4: $3 x\left(4 y - 5\right)+2\left(4 y - 5\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $x \left(3 x + 2\right) \left(4 y - 5\right)$.
58. Pasang 1,2 dan 3,4: $7 u\left(u^{3} - 2\right)+4\left(u^{3} - 2\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(7 u + 4\right) \left(u^{3} - 2\right)$.
59. Pasang 1,3 dan 2,4: $a^{4}\left(a^{3} - 9\right)+5\left(a^{3} - 9\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(a^{3} - 9\right) \left(a^{4} + 5\right)$.
60. Pasang 1,3 dan 2,4: $5\left(7 x^{3} - 2 y^{4}\right)+3 z\left(7 x^{3} - 2 y^{4}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(7 x^{3} - 2 y^{4}\right) \left(3 z + 5\right)$.
61. $D=3 a$; setelah dibagi, $8 x y + 18 x + 4 y + 9$. Pasang 1,2 dan 3,4: $2 x\left(4 y + 9\right)+1\left(4 y + 9\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $3 a \left(2 x + 1\right) \left(4 y + 9\right)$.
62. $D=8 x y$; setelah dibagi, $6 x y - 5 - 10 y + 3 x$. Pasang 1,3 dan 2,4: $2 y\left(3 x - 5\right)+1\left(3 x - 5\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $8 x y \left(3 x - 5\right) \left(2 y + 1\right)$.
63. Pasang 1,2 dan 3,4: $x^{5}\left(a^{2} + 7 b^{4}\right)- 2 y^{3}\left(a^{2} + 7 b^{4}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(a^{2} + 7 b^{4}\right) \left(x^{5} - 2 y^{3}\right)$.
64. Pasang 1,2 dan 3,4: $5 p^{3}\left(2 m^{9} + 3 n^{8}\right)- 6 q^{5}\left(2 m^{9} + 3 n^{8}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(2 m^{9} + 3 n^{8}\right) \left(5 p^{3} - 6 q^{5}\right)$.
65. $D=x$; setelah dibagi, $20 a x^{3} + 28 a - 15 x^{3} - 21$. Pasang 1,2 dan 3,4: $4 a\left(5 x^{3} + 7\right)-3\left(5 x^{3} + 7\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $x \left(4 a - 3\right) \left(5 x^{3} + 7\right)$.
66. Pasang 1,2 dan 3,4: $x\left(6 x^{3} - 7\right)-11\left(6 x^{3} - 7\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(x - 11\right) \left(6 x^{3} - 7\right)$.
67. Pasang 1,3 dan 2,4: $8 x^{4}\left(2 p - 3 q\right)+3 y^{5}\left(2 p - 3 q\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(2 p - 3 q\right) \left(8 x^{4} + 3 y^{5}\right)$.
68. $D=5 x^{2}$; setelah dibagi, $-3 u^{3} + 12 u^{2} v + 8 v^{3} - 2 u v^{2}$. Pasang 1,2 dan 3,4: $- 3 u^{2}\left(u - 4 v\right)- 2 v^{2}\left(u - 4 v\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $5 x^{2} \left(u - 4 v\right) \left(- 3 u^{2} - 2 v^{2}\right)$.
69. Pasang 1,2 dan 3,4: $7 x^{2}\left(3 a b - 2 c\right)+1\left(3 a b - 2 c\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(7 x^{2} + 1\right) \left(3 a b - 2 c\right)$.
70. Pasang 1,3 dan 2,4: $5 a^{4}\left(2 x^{6} + 7 y^{5}\right)- 3 b^{2}\left(2 x^{6} + 7 y^{5}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(5 a^{4} - 3 b^{2}\right) \left(2 x^{6} + 7 y^{5}\right)$.
71. Pasang 1,2 dan 3,4: $5 m^{2}\left(m + 4\right)-8\left(m + 4\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(m + 4\right) \left(5 m^{2} - 8\right)$.
72. Pasang 1,2 dan 3,4: $7 p\left(2 a + 9 b\right)+5 q\left(2 a + 9 b\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(2 a + 9 b\right) \left(7 p + 5 q\right)$.
73. Pasang 1,3 dan 2,4: $5 x^{2}\left(2 x - 9 y\right)+4 z^{2}\left(2 x - 9 y\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(2 x - 9 y\right) \left(5 x^{2} + 4 z^{2}\right)$.
74. Pasang 1,2 dan 3,4: $5 a^{8}\left(2 c^{4} + 3 x^{2}\right)- 3 b^{7}\left(2 c^{4} + 3 x^{2}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(5 a^{8} - 3 b^{7}\right) \left(2 c^{4} + 3 x^{2}\right)$.
75. $D=2$; setelah dibagi, $28 m p - 21 m q + 8 n p - 6 n q$. Pasang 1,2 dan 3,4: $7 m\left(4 p - 3 q\right)+2 n\left(4 p - 3 q\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(14 m + 4 n\right) \left(4 p - 3 q\right)$.
76. $D=7 x^{6} y^{3}$; setelah dibagi, $15 a x^{2} - 28 b y^{2} + 20 a y^{2} - 21 b x^{2}$. Pasang 1,3 dan 2,4: $5 a\left(3 x^{2} + 4 y^{2}\right)- 7 b\left(3 x^{2} + 4 y^{2}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $7 x^{6} y^{3} \left(5 a - 7 b\right) \left(3 x^{2} + 4 y^{2}\right)$.
77. Pasang 1,2 dan 3,4: $x\left(y^{3} - 4 z\right)+2\left(y^{3} - 4 z\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(x + 2\right) \left(y^{3} - 4 z\right)$.
78. Pasang 1,2 dan 3,4: $3 p^{8}\left(a^{12} + 5 b^{10}\right)- 7 q^{6}\left(a^{12} + 5 b^{10}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(a^{12} + 5 b^{10}\right) \left(3 p^{8} - 7 q^{6}\right)$.
79. $D=2$; setelah dibagi, $4 p^{3} u^{5} - 15 q^{2} v^{7} - 6 p^{3} v^{7} + 10 q^{2} u^{5}$. Pasang 1,3 dan 2,4: $2 p^{3}\left(2 u^{5} - 3 v^{7}\right)+5 q^{2}\left(2 u^{5} - 3 v^{7}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(4 p^{3} + 10 q^{2}\right) \left(2 u^{5} - 3 v^{7}\right)$.
80. Pasang 1,2 dan 3,4: $7 x^{3}\left(5 z^{6} - 3\right)+4 y^{7}\left(5 z^{6} - 3\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(7 x^{3} + 4 y^{7}\right) \left(5 z^{6} - 3\right)$.
81. Sisa pasangan setelah faktor bertanda diambil: 12/34: $x + 2$ lawan $3 y + 7$; 13/24: $x^{3} + 3 y$ lawan $2 x^{2} + 7$; 14/23: $x^{3} + 7$ lawan $2 x^{2} + 3 y$. Tidak ada dua sisa sama; metode dua pasang ini gagal, bukan bukti tak terfaktorkan.
82. Sisa pasangan setelah faktor bertanda diambil: 12/34: $4 q - 5$ lawan $3 q^{2} - 19$; 13/24: $4 p + 3 q$ lawan $5 p + 19$; 14/23: $4 p q - 19$ lawan $5 p - 3 q^{2}$. Tidak ada dua sisa sama; metode dua pasang ini gagal, bukan bukti tak terfaktorkan.
83. $D=3$; setelah dibagi, $2 x^{3} + 5 x + 4 y^{2} + 7$. Sisa pasangan setelah faktor bertanda diambil: 12/34: $2 x^{2} + 5$ lawan $4 y^{2} + 7$; 13/24: $x^{3} + 2 y^{2}$ lawan $5 x + 7$; 14/23: $2 x^{3} + 7$ lawan $5 x + 4 y^{2}$. Tidak ada dua sisa sama; metode dua pasang ini gagal, bukan bukti tak terfaktorkan.
84. Sisa pasangan setelah faktor bertanda diambil: 12/34: $x^{4} + 2 y^{3}$ lawan $3 z^{2} + 5$; 13/24: $x^{4} + 3 z^{2}$ lawan $2 y^{3} + 5$; 14/23: $x^{4} + 5$ lawan $2 y^{3} + 3 z^{2}$. Tidak ada dua sisa sama; metode dua pasang ini gagal, bukan bukti tak terfaktorkan.
85. Sisa pasangan setelah faktor bertanda diambil: 12/34: $a + 2 b$ lawan $3 b^{2} + 5 c$; 13/24: $a^{2} + 3 b^{2}$ lawan $2 a b + 5 c$; 14/23: $a^{2} + 5 c$ lawan $2 a + 3 b$. Tidak ada dua sisa sama; metode dua pasang ini gagal, bukan bukti tak terfaktorkan.
86. $18x^4+36x^3=18x^3(x+2)$. Jika memilih $9x^3$ dari daftar semula, sisanya masih mempunyai pembagi 2.
87. $28p^2q^3=(28p^2q^3)(1)$. GCF bentuk baku sama dengan monomial tunggal.
88. $-12a^3b^2-30a^2b=-6a^2b(2ab+5)$. GCF positif $6a^2b$ memberi tanda negatif di dalam kurung.
89. Gabungkan menjadi $6x^5y^2+6x^4y^3-12x^3y^5+18x^2y^2$. Jadi $6x^2y^2(x^3+x^2y-2xy^3+3)$.
90. Tidak; bentuk baku nol. Setiap monomial integer nonnol membagi 0 dengan sisa 0, dan pangkat tidak terbatas.
91. Suku pertama mempunyai pangkat $x=4<6$; hasil bagi memuat $x^{-2}y^6$. Minimum pangkat $y$ ialah 3, sehingga GCF adalah $x^4y^3$, sedangkan faktor yang diminta tidak membagi suku pertama.
92. Tidak. Semua $c>0$ dapat dikeluarkan: $c[(5/c)x+10/c]$. Pemilihan $5$ adalah konvensi FPB koefisien bulat.
93. $10a^2(p+q)^2[2(p+q)^2-3a]$. Pangkat bersama 2; distribusi balik memverifikasi.
94. $(v+w+z)(3u-5t+7)$. Kelompok berulang berlaku walaupun bernilai nol.
95. $(35ax-15ay)+(14bx-6by)=5a(7x-3y)+2b(7x-3y)=(5a+2b)(7x-3y)$. Atau $(35ax+14bx)+(-15ay-6by)=7x(5a+2b)-3y(5a+2b)$, hasil sama.
96. $a^2+4ab+4ab+16b^2=a(a+4b)+4b(a+4b)=(a+4b)^2$.
97. $6a(x+y+z)-11b(x+y+z)=(6a-11b)(x+y+z)$.
98. $x+0.35x=54$, jadi $1.35x=54$, $x=40$. Periksa $40+14=54$.
99. $3p-3=4p-8$, jadi $p=5$. Substitusi menghasilkan 12 pada kedua sisi.
100. Tidak; $3-2/w$ hanya terdefinisi pada $w\ne0$ dan bukan polinomial. Faktor monomial GCF adalah $5w^3$, dengan sisa $3w-2$.
101. $r^7s^9$, pangkat masing-masing peubah dijumlahkan.
102. $42\times10^{-2}=4.2\times10^{-1}$.
103. $\mathbb R\setminus\{7\}$. Penyebut nol hanya pada $u=7$.
104. $[-5,\infty)$: titik tertutup pada −5 dan sinar ke kanan, bukan bidang koordinat.
105. $14p^2q^5(3p^2+2pq-q^2)$; seluruh pembagi bersama dikeluarkan.

## 10. Evaluasi penguasaan

Kerjakan tanpa membuka pembahasan: 1–6 faktor monomial, 7–8 kelompok berulang, 9–14 pengelompokan empat suku dan batas metode, 15–20 struktur bukti dan review. Tulis alasan saat tidak menemukan faktor. Untuk lulus, targetkan minimal 17/20 benar, tanpa kesalahan pada domain (20) serta syarat pangkat (15). Jika gagal, kembali pada subbagian penyebabnya, bukan sekadar mengingat jawaban.

1. Keluarkan faktor monomial bersama terbesar: $84 x^{6} y^{2} + 42 x^{4} y - 126 x^{3} y^{4}$.
2. Keluarkan faktor monomial bersama terbesar dengan tanda negatif: $-45 p^{7} + 60 p^{3} - 75 p^{2}$.
3. Keluarkan faktor monomial bersama terbesar: $15 a^{5} b^{2} + 20 a^{2} b^{3} - 35 b^{4}$.
4. Keluarkan faktor monomial bersama terbesar: $\frac{9 x^{3}}{28} + \frac{5 x^{2}}{14}$.
5. Keluarkan faktor monomial bersama terbesar: $41 q^{4}$.
6. Keluarkan faktor monomial bersama terbesar: $x^{4} + 3 x^{3} + 2 x^{2}$.
7. Keluarkan seluruh faktor yang tampak: $8 a^{2}\left(m - n\right) - 12 a b\left(- m + n\right)$.
8. Keluarkan seluruh faktor yang tampak: $14 x y\left(\left(p + q\right)^{3}\right) + 21 x^{2} y\left(\left(p + q\right)^{3}\right)$.
9. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $15 a^{2} x - 18 b^{2} y + 27 b^{2} x - 10 a^{2} y$.
10. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $90 m p^{3} q + 54 m p^{2} q^{2} - 315 n p^{3} q - 189 n p^{2} q^{2}$.
11. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $7 u^{3} x^{11} - 8 v^{9} x^{11} - 24 v^{9} y^{12} + 21 u^{3} y^{12}$.
12. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $3 a^{6} - 15 a^{2} + 7 a^{4} - 35$.
13. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $-21 x^{2} + 35 y + 6 x^{2} z - 10 y z$.
14. Gunakan pengelompokan dua pasang suku atau jelaskan kegagalan ketiga pemasangan: $2 x^{3} + 5 x^{2} + 3 y + 11$.
15. Buktikan mengapa memakai pangkat terbesar dari tiga suku bukan metode faktor bersama.
16. Bentuk $24x^2-18x^2+12xy-6xy$; tulis GCF pada bentuk baku dan hasil kali.
17. Faktorkan $9m(k-2)^3+15m^2(k-2)^2$.
18. Jelaskan mengapa mempunyai empat suku tidak menjamin faktor melalui dua pasang.
19. Review: pertambahan 12% menghasilkan jumlah 56. Tentukan jumlah semula dan grafik syarat $yge -6$ pada garis bilangan.
20. Review: apakah $9z^5$ faktor polinomial dari $27z^5+18z^4$? Apa domain hasil baginya?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. $D=42 x^{3} y$. Bagi tiap suku: $2 x^{3} y + x - 3 y^{3}$. Jadi $84 x^{6} y^{2} + 42 x^{4} y - 126 x^{3} y^{4}=42 x^{3} y\left(2 x^{3} y + x - 3 y^{3}\right)$.
2. $D=- 15 p^{2}$. Bagi tiap suku: $3 p^{5} - 4 p + 5$. Jadi $-45 p^{7} + 60 p^{3} - 75 p^{2}=- 15 p^{2}\left(3 p^{5} - 4 p + 5\right)$.
3. $D=5 b^{2}$. Bagi tiap suku: $3 a^{5} + 4 a^{2} b - 7 b^{2}$. Jadi $15 a^{5} b^{2} + 20 a^{2} b^{3} - 35 b^{4}=5 b^{2}\left(3 a^{5} + 4 a^{2} b - 7 b^{2}\right)$.
4. $D=\frac{x^{2}}{28}$. Bagi tiap suku: $9 x + 10$. Jadi $\frac{9 x^{3}}{28} + \frac{5 x^{2}}{14}=\frac{x^{2}}{28}\left(9 x + 10\right)$.
5. $D=41 q^{4}$. Bagi tiap suku: $1$. Jadi $41 q^{4}=41 q^{4}\left(1\right)$.
6. $D=x^{2}$. Bagi tiap suku: $x^{2} + 3 x + 2$. Jadi $x^{4} + 3 x^{3} + 2 x^{2}=x^{2}\left(x^{2} + 3 x + 2\right)$.
7. $m - n$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $8 a^{2} + 12 a b$; hasil $4 a\left(m - n\right)\left(2 a + 3 b\right)$.
8. $\left(p + q\right)^{3}$ adalah kelompok berulang setelah menyamakan tanda. Pengali tersisa $21 x^{2} y + 14 x y$; hasil $7 x y\left(\left(p + q\right)^{3}\right)\left(3 x + 2\right)$.
9. Pasang 1,3 dan 2,4: $3 x\left(5 a^{2} + 9 b^{2}\right)- 2 y\left(5 a^{2} + 9 b^{2}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(5 a^{2} + 9 b^{2}\right) \left(3 x - 2 y\right)$.
10. $D=9 p^{2} q$; setelah dibagi, $10 m p + 6 m q - 35 n p - 21 n q$. Pasang 1,2 dan 3,4: $2 m\left(5 p + 3 q\right)- 7 n\left(5 p + 3 q\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $9 p^{2} q \left(2 m - 7 n\right) \left(5 p + 3 q\right)$.
11. Pasang 1,2 dan 3,4: $x^{11}\left(7 u^{3} - 8 v^{9}\right)+3 y^{12}\left(7 u^{3} - 8 v^{9}\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(7 u^{3} - 8 v^{9}\right) \left(x^{11} + 3 y^{12}\right)$.
12. Pasang 1,2 dan 3,4: $3 a^{2}\left(a^{4} - 5\right)+7\left(a^{4} - 5\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(3 a^{2} + 7\right) \left(a^{4} - 5\right)$.
13. Pasang 1,2 dan 3,4: $-7\left(3 x^{2} - 5 y\right)+2 z\left(3 x^{2} - 5 y\right)$ (tanda negatif di dalam pengali tetap berlaku). Tarik kelompok yang sama: $\left(3 x^{2} - 5 y\right) \left(2 z - 7\right)$.
14. Sisa pasangan setelah faktor bertanda diambil: 12/34: $2 x + 5$ lawan $3 y + 11$; 13/24: $2 x^{3} + 3 y$ lawan $5 x^{2} + 11$; 14/23: $2 x^{3} + 11$ lawan $5 x^{2} + 3 y$. Tidak ada dua sisa sama; metode dua pasang ini gagal, bukan bukti tak terfaktorkan.
15. Untuk membagi setiap suku, pangkat faktor harus tidak melebihi masing-masing pangkat. Maka harus $\le$ minimumnya. Bila pilih maksimum yang lebih tinggi, sekurangnya satu hasil bagi mempunyai pangkat negatif, bukan polinomial.
16. $6x^2+6xy=6x(x+y)$.
17. $3m(k-2)^2[3(k-2)+5m]$.
18. Pada keempat suku, hasil bagi setiap pasangan belum tentu memuat kelompok yang sama. Contoh $x^3+2x^2+3y+7$ memiliki tiga pemasangan berbeda dan semua gagal (lihat latihan 81). Bukan bukti ketakterfaktoran umum.
19. $1.12x=56$, $x=50$; tambahan 6. Untuk $y$: titik tertutup −6, sinar ke kanan, interval $[-6,\infty)$.
20. Tidak. Hasil bagi $3+2/z$ hanya untuk $z\ne0$. Produk formal $9z^4(3z+2)$ berlaku pada semua real.

## 12. Ringkasan dan arah berikutnya

- GCF monomial kanonis dalam koefisien integer = FPB nilai mutlak koefisien × hasil kali setiap peubah berpangkat minimum. Peubah tidak hadir mempunyai pangkat 0 secara formal. Suku sejenis digabung dahulu. Polinomial nol memerlukan penanganan terpisah.
- Minus luar adalah pilihan tanda; tidak mengubah produk bila tanda semua sisa ikut berubah. Rasional: normalkan dengan penyebut bersama, lalu hitung FPB bulatnya.
- Kelompok sama (atau lawan tanda) dikenali sebagai satu kuantitas. Distribusi membenarkan pengeluaran faktor sekalipun nilainya nol.
- Pada pengelompokan empat suku, uji pemasangan, faktorkan setiap pasangan, samakan sisa, lalu verifikasi ekspansi. Jika GCF global ada, keluarkan terlebih dahulu. Kegagalan tiga pemasangan bukan bukti ketakterfaktoran.
- Hasil bagi rasional terbatas domain tidak otomatis merupakan faktor polinomial. Model, contoh, definisi, konvensi, heuristik, bukti dan uji substitusi mempunyai peran berbeda.

**Jejak sumber.** R2 §6.4: pengantar dan distribusi balik, faktor terbesar, pilihan tanda, kelompok berulang, seluruh keluarga latihan dan tiga review (termasuk koreksi klaim faktor yang tidak polinomial). R2 §6.5: dua pasang, pemilihan tanda/urutan, pemasangan alternatif, polinomial dengan dan tanpa GCF global, kegagalan metode, pangkat tinggi dan multipeubah, serta kelima jenis review.

Semua cakupan ini diperiksa terhadap teks penuh kedua seksi. R2 §6.1 dan S6 tetap terbuka menunggu kelengkapan paket E6. Pendalaman konvensi rasional/real, bukti maksimalitas, kasus nol, pengelompokan jumlah suku ganjil, uji tiga pemasangan dan batas kesimpulan disusun sendiri.

Seluruh soal orisinal; 429 cek eksak simbolik melalui aritmetika koefisien/eksponen dan ekspansi SymPy, 1.035 substitusi eksak untuk cek produk antara, 40 pemeriksaan formula narasi dan jawaban manual; soal konsep/domain diteliti terpisah.

Berikutnya: Bab 3.2 C membaca R2 §6.6 secara utuh (selisih dua kuadrat, aturan faktor, trinomial kuadrat sempurna, dan batas domain koefisien), lalu §§6.7–6.8 dan E6. Bab ini belum mengklaim bahwa seluruh teknik faktorisasi selesai.
