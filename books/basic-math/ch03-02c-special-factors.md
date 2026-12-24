# Bab 3.2 C — Membaca kuadrat dari arah sebaliknya

> **Sumber utama:** Ellis–Burzynski (R2), *Elementary Algebra*, §6.6 hlm. 370–378 (PDF hlm. 378–386, hingga sebelum §6.7); jawaban relevan hlm. 404–406 (PDF hlm. 412–414). Seluruh seksi dan jawaban terkait dibaca, halaman 370–373, 376–378 serta 405 diperiksa visual. Kredit istilah pada H6, H24, H26, H28–H30 di [register referensi](../../REFERENCES.md). Contoh, pembuktian, ilustrasi, latihan dan evaluasi di sini merupakan tulisan orisinal, bukan transkripsi soal sumber.

## 1. Arah pengetahuan: dari perkalian menuju faktorisasi

Pada Bab 3.1 C kita mempelajari tiga produk yang mempunyai bentuk istimewa:

```math
\begin{aligned}
(A+B)(A-B)&=A^2-B^2,\\
(A+B)^2&=A^2+2AB+B^2,\\
(A-B)^2&=A^2-2AB+B^2.
\end{aligned}
```

Ketiganya merupakan identitas. Bukan tiga persamaan dengan syarat seperti “sah hanya jika $A$ positif”. Huruf $A$ dan $B$ dapat mewakili bilangan real atau ekspresi polinomial. Perkalian polinomial komutatif; itulah yang memungkinkan $AB=BA$.

Sifat komutatif diperlukan pada penyederhanaan suku tengah. Jika nanti kita mempelajari objek seperti matriks yang tidak selalu komutatif, rumus yang menggunakan $2AB$ tidak boleh dipindahkan secara otomatis tanpa memeriksa syarat tersebut.

Sekarang kita memulai dari ruas kanan. Bayangkan Anda menemukan $25x^2-81y^2$ dalam sebuah perhitungan panjang. Apakah Anda tahu bahwa itu dapat menjadi satu produk sebelum mengerjakan hal lain?

Kenali tiap bagian: $25x^2=(5x)^2$ dan $81y^2=(9y)^2$. Karena berada pada sisi yang berbeda dari tanda minus, kita memperoleh

```math
25x^2-81y^2=(5x+9y)(5x-9y).
```

Jangan mencampurkannya dengan $(5x-9y)^2$. Yang terakhir mempunyai kontribusi tengah $-90xy$ dan suku terakhir positif $81y^2$. Menukar konsep antara kuadrat selisih dan selisih kuadrat adalah kesalahan yang sangat mudah terjadi jika Anda hanya membaca kata “selisih”.

**Tujuan.** Menentukan apakah monomial dapat ditulis sebagai kuadrat; mengenali dan membalik identitas konjugat; mengeluarkan GCF yang menyembunyikan pola; menerapkan metode berulang sampai tidak ada pola sasaran; menguji trinomial secara tepat, termasuk tanda dan suku tengah; dan membedakan hasil yang terverifikasi dari dugaan bahwa faktor sudah tidak dapat diurai.

## 2. Bahasa, definisi, dan apa yang sebenarnya diketahui

- *Kuadrat sempurna* (*perfect square*): kata *perfect* berasal melalui Prancis dari Latin *perfectus*, berkaitan dengan *perficere* (menyelesaikan), *per-* (secara lengkap) dan *facere* (membuat). *Square* berasal dari jalur Latin tentang bentuk persegi; H6/H26 menjelaskan konteks sejarah kuadrat. Makna matematisnya di sini adalah tepat suatu kuadrat dari objek yang memenuhi syarat, bukan bahwa bentuk itu “lebih indah” dari bentuk lain.
- *Trinomial kuadrat sempurna* (*perfect-square trinomial*): *tri-* berarti tiga dan *-nomial* berkaitan dengan penamaan suku, sebagaimana Bab 3.1 A (H24). Dalam pola yang dipelajari, tiga suku bentuk bakunya cocok persis dengan pengembangan kuadrat sebuah binomial. Misal $u^2+12uv+36v^2=(u+6v)^2$.
- *Konjugat* (*conjugate*) mengacu pada sepasang binomial $A+B$ dan $A-B$; asal Latin berkaitan dengan penyatuan/pasangan (H26). Di bab ini konjugat berarti pasangan aljabar yang tanda komponen kedua berbeda; konsep konjugat kompleks kemudian memiliki definisi sendiri.
- *Rekursif* (*recursive*): berkaitan dengan Latin *recurrere*, kembali atau berulang (H30). Di sini prosedur memanggil gagasan yang sama terhadap faktor yang baru diperoleh. Kita menjelaskan alasan berhenti secara matematis.
- *Tak teruraikan* (*irreducible*): *reduce* berakar dari Latin *reducere*, membawa kembali, dengan *re-* dan *ducere* (membawa/memimpin); awalan negasi *ir-* sebelum huruf r berarti tidak. Sebagai istilah polinomial, suatu nonkonstan disebut tak teruraikan **relatif pada kelas koefisien** bila tidak merupakan produk dua polinomial berderajat positif dalam kelas itu. Pada bilangan bulat ada persoalan tambahan tentang faktor konstanta nonunit, sehingga di sini kita selalu menyatakan apakah GCF bilangan sudah ditarik dan apakah kegagalan metode atau ketakteruraian formal yang dimaksud. Istilah akan diperdalam dalam teori aljabar, bukan digunakan sebagai pengganti pembuktian.

**Epistemologi.** Sumber bahasa menjelaskan sejarah istilah, bukan membuktikan identitas. Definisi menentukan objek yang kita cari; konvensi menentukan kelas koefisien yang diizinkan; teorema menyatakan konsekuensi umum. Contoh memperlihatkan bagaimana teori bekerja. Noncontoh memisahkan konsep dari kemiripan visual. Pemeriksaan produk menggunakan distribusi formal, bukan dugaan dari nama.

## 3. Kuadrat sempurna monomial: uji semua koefisien dan semua pangkat

Misalkan $M=c\,x_1^{e_1}\cdots x_k^{e_k}$ adalah monomial tidak nol dengan pangkat integer tak negatif. Untuk menjadi kuadrat suatu monomial $U=d\,x_1^{f_1}\cdots x_k^{f_k}$, kita harus mempunyai

```math
U^2=d^2 x_1^{2f_1}\cdots x_k^{2f_k}=M.
```

Karena bentuk baku dari monomial menentukan koefisien dan setiap pangkat, syarat perlu adalah $d^2=c$ dan $2f_i=e_i$ pada semua $i$. Syarat tersebut juga cukup: bila Anda temukan $d$ dan $f_i$, cukup kuadratkan $U$ untuk memperoleh $M$.

Maka:

1. Koefisien nonnol harus positif untuk akar monomial real.
2. Jika basis yang diizinkan mempunyai koefisien rasional, $c$ harus merupakan kuadrat bilangan rasional. Untuk koefisien bulat, $c$ harus merupakan kuadrat bulat.
3. Semua eksponen peubah harus genap, termasuk $0$.
4. Koefisien dan eksponen harus benar secara bersamaan. Menemukan satu dari keduanya tidak cukup.

| Monomial | Kuadrat monomial bulat? | Alasan |
|---|---|---|
| $121a^6b^8$ | Ya | $(11a^3b^4)^2$ |
| $64x^4y^9$ | Tidak | pangkat $y$ ganjil |
| $72p^4$ | Tidak | 72 bukan kuadrat bulat; namun $(6\sqrt2\,p^2)^2=72p^4$ dalam real |
| $-16q^6$ | Tidak | koefisien negatif, bukan kuadrat monomial real |
| $1$ | Ya | $1^2$ |
| $\frac{49}{81}m^4$ | Ya dalam rasional, tidak dalam bulat | $(\frac79 m^2)^2$ |
| $0$ | kasus khusus | $0^2=0$ |

Pada kasus rasional positif pilih pecahan bentuk paling sederhana $c=r/s$ dengan $r,s$ positif koprima (FPB 1). Ia merupakan kuadrat rasional jika dan hanya jika $r,s$ sama-sama kuadrat bulat. Mengapa? Jika $d=u/v$ merupakan pecahan paling sederhana, maka $d^2=u^2/v^2$ sudah paling sederhana juga: faktor prima pembilang dan penyebut tetap tidak beririsan.

Keunikan bentuk sederhana memaksa $r=u^2$ dan $s=v^2$. Sebaliknya, bila $r=u^2$, $s=v^2$, jelas $c=(u/v)^2$. Untuk real positif, eksistensi akar positif telah digunakan di Bab 2.3 D; koefisien seperti $\sqrt2$ diperbolehkan jika kelasnya real.

Waspadai perbedaan antara akar utama yang merupakan fungsi nilai dan basis formal untuk suatu kuadrat. Secara nilai $\sqrt{x^2}=|x|$, bukan $x$ untuk semua real. Tetapi memilih $x$ sebagai monomial yang jika dikuadratkan menjadi $x^2$ benar. Demikian pula $-x$. Kita tidak sedang menyelesaikan persamaan akar utama; kita memilih basis identitas kuadrat.

**Mini uji.** $49p^2q^{10}$ mempunyai basis $7pq^5$ atau negatifnya. Mengapa $7pq^{10}$ salah? Karena menguadratkan memberinya $q^{20}$. Mengapa $49pq^5$ salah? Koefisien hasil kuadrat menjadi $2401$, bukan 49.

## 4. Selisih dua kuadrat: temukan basis dan perhatikan tanda

Misalkan $P=A^2-B^2$. Distribusi membuktikan

```math
(A+B)(A-B)=A^2-AB+BA-B^2=A^2-B^2.
```

Suku silang saling meniadakan, sebab $AB=BA$. Ini bukti untuk semua substitusi dalam kelas yang memenuhi syarat, bukan hanya untuk contoh numerik tertentu. Membaca identitas dari arah sebaliknya memberi faktorisasi.

**Contoh perlahan.** $169m^4-36n^6$:
- $169=13^2$ dan $m^4=(m^2)^2$.
- $36=6^2$ dan $n^6=(n^3)^2$.
- Pilih $A=13m^2$, $B=6n^3$.

```math
169m^4-36n^6=(13m^2+6n^3)(13m^2-6n^3).
```

Verifikasikan dengan mengembangkan:

```math
169m^4-78m^2n^3+78m^2n^3-36n^6=169m^4-36n^6.
```

Perhatikan tanda hasil bila urutan tertukar: $81-25t^4=(9+5t^2)(9-5t^2)$. Jika Anda menulis $(5t^2+9)(5t^2-9)$, produk tersebut adalah $25t^4-81$, kebalikan dari yang diminta. Anda boleh menukar **faktor**, tetapi menukar urutan pengurangan dalam suatu faktor membutuhkan tanda minus tambahan.

Bentuk dengan banyak peubah tidak mengubah prosedur: $144a^4b^6c^2-25p^8q^4=(12a^2b^3c+5p^4q^2)(12a^2b^3c-5p^4q^2)$. Kita mengurangi pangkat setiap peubah menjadi setengahnya, bukan hanya pangkat terbesar secara keseluruhan.

Jangan menyamakan pengenalan pola dengan pemaksaan. $x^3-9$ mempunyai tanda minus, tetapi $x^3$ bukan kuadrat monomial polinomial. $x^{3/2}$ sebagai fungsi mungkin bermakna pada domain tertentu, namun bukan monomial polinomial yang sedang digunakan.

Jika diminta faktorisasi dalam polinomial, jangan mengganti jenis objek untuk memaksakan identitas. Contoh $2x^2-3$ tidak memiliki basis monomial rasional untuk keduanya, tetapi dalam real dapat ditulis $(\sqrt2 x+\sqrt3)(\sqrt2 x-\sqrt3)$. Sebutkan kelas koefisien, sebab jawabannya memang berbeda.

## 5. Aturan pertama: keluarkan faktor monomial bersama

Ambil $75p^4q-147q^3$.
- Koefisien 75 dan 147 belum tampak sebagai kuadrat.
- GCF adalah $3q$.
- Setelah dibagi, $75p^4q-147q^3=3q(25p^4-49q^2)$.
- Sisa kedua suku sekarang kuadrat: $25p^4=(5p^2)^2$; $49q^2=(7q)^2$.

Jadi

```math
75p^4q-147q^3=3q(5p^2+7q)(5p^2-7q).
```

Kembalikan faktor $3q$ ketika menulis jawaban akhir. Produk dua binomial terakhir hanya menghasilkan bagian dalam kurung; menghilangkan faktor tersebut mengubah identitas.

Untuk tanda negatif, misalnya $-28w^4+252$, dua bentuk yang sah adalah

```math
\begin{aligned}
-28w^4+252&=28(9-w^4)\\
 &=28(3+w^2)(3-w^2)\\
 &=-28(w^2+3)(w^2-3).
\end{aligned}
```

Kedua tanda luar terkait dengan perubahan urutan selisih. Tidak perlu menjumlahkan atau mengambil akar dari koefisien negatif; pindahkan tanda secara sah. Catatan: $w^2-3$ masih memiliki faktor linear real dengan koefisien $\sqrt3$, tetapi tidak terurai lagi menggunakan basis monomial rasional. Dalam latihan standar bab ini, kita memakai koefisien bulat/rasional setelah GCF, kecuali diminta eksplisit real.

**Apa yang dianggap selesai?** GCF merupakan tahap pertama, bukan akhir bila bagian tersisa masih mempunyai pola. Namun seluruh metode yang sudah dipelajari belum menjadi prosedur lengkap untuk setiap polinomial. Kita akan menyebut hasil “selesai menurut GCF, pengelompokan, dan identitas kuadrat yang sedang diminta”, bukan “pasti tidak mempunyai faktor lain”.

## 6. Aturan kedua: periksa setiap faktor lagi

Contoh $p^{16}-q^8$ analog dengan bentuk eksponen tinggi pada sumber. Kita melihat satu selisih kuadrat; setelah dipecah, faktor selisih muncul lagi:

```math
\begin{aligned}
p^{16}-q^8
&=(p^8+q^4)(p^8-q^4)\\
&=(p^8+q^4)(p^4+q^2)(p^4-q^2)\\
&=(p^8+q^4)(p^4+q^2)(p^2+q)(p^2-q).
\end{aligned}
```

Mengapa $p^2-q$ tidak kita pecah dengan selisih kuadrat monomial? Eksponen $q$ adalah satu. Untuk membentuk $q=(q^{1/2})^2$ kita akan meninggalkan kelas polinomial tersebut. Jangan pula menyimpulkan faktor jumlah tidak dapat terurai dalam real dengan koefisien lain. Saat ini kita hanya menyatakan bahwa **pola selisih kuadrat** pada monomial rasional sudah tidak tersedia pada faktor itu.

Berikut diagram langkah, tiap panah mewakili sebuah identitas yang dibuktikan dengan distribusi.

```
p^16 - q^8
├── p^8 + q^4       (bukan selisih)
└── p^8 - q^4
    ├── p^4 + q^2   (bukan selisih)
    └── p^4 - q^2
        ├── p^2 + q (bukan selisih)
        └── p^2 - q (pangkat q ganjil)
```

Proses rekursif berarti memeriksa bagian baru dengan cara yang sama. Untuk pasangan monomial berbeda, tak nol dan nonkonstan, setiap pembagian menjadi dua faktor nonkonstan yang sah menurunkan derajat masing-masing dibandingkan produk; ini mengikuti sifat derajat hasil kali polinomial tak nol (Bab 3.1 B).

Derajat bilangan bulat tak negatif tidak dapat terus menurun tanpa akhir. Ekstraksi faktor konstan dikerjakan sekali memakai GCF positif yang menormalkan koefisien. Karena itu prosedur ini tidak harus berulang selamanya.

Contoh lain dengan dua pangkat tinggi: $u^{12}-v^{12}$ menjadi

```math
(u^6+v^6)(u^6-v^6)=(u^6+v^6)(u^3+v^3)(u^3-v^3).
```

Kunci sumber §6.6 untuk soal 6.239 (hlm. 405) mencetak peubah pertama dua kali dalam faktor jumlah pangkat enam. Halaman visual menyatakan demikian, tetapi pengembangan balik memperlihatkan bahwa faktor jumlah harus memakai kedua peubah asli. Ini alasan kita tidak sekadar menyalin kunci. Pada contoh sendiri, $u^6+v^6$ dikalikan $u^6-v^6$ harus menghasilkan $u^{12}-v^{12}$; bila yang pertama diganti $2u^6$, produk tidak lagi mempunyai suku $-v^{12}$.

## 7. Jumlah dua kuadrat: batas yang perlu dibuktikan

R2 hlm. 370 memberikan peringatan tentang jumlah dua kuadrat dalam real. Kita harus mempersempitnya agar benar secara matematis: **untuk dua peubah real bebas** $A,B$, polinomial $A^2+B^2$ tidak dapat diuraikan sebagai dua faktor linear real nonkonstan.

Sebab ia hanya bernilai nol ketika $A=B=0$. Tetapi setiap polinomial linear tak konstan $rA+sB+t$ bernilai nol pada suatu garis: jika $s\ne0$, pilih sembarang $A$ dan ambil $B=-(rA+t)/s$; jika $s=0$, $r\ne0$ dan pilih $A=-t/r$ dengan $B$ bebas.

Garis mempunyai titik selain asal. Produk yang mempunyai faktor linear demikian akan nol di titik selain asal, suatu kontradiksi. Dengan sifat derajat produk, jika polinomial derajat dua ini diuraikan menjadi dua faktor berderajat positif, masing-masing harus berderajat satu.

Karena itu ia tak teruraikan dalam dua peubah bebas dengan koefisien real, mengabaikan pengali real nonnol.

Demikian pula, $t^2+9$ tidak mempunyai faktor linear real karena nilainya positif untuk seluruh real $t$. Derajat dua memberi bukti bahwa tidak ada produk dua faktor nonkonstan real. Ini merupakan bukti, bukan hanya tidak menemukan pasangan.

Tetapi bila $A$ dan $B$ adalah ekspresi, kesimpulan tersebut **tidak selalu diwariskan**. Misalnya

```math
x^2+x^2y^2=x^2(1+y^2).
```

Itu jelas jumlah dua kuadrat $x^2+(xy)^2$, dan tetap memiliki faktor $x^2$. GCF keluar terlebih dulu. Bahkan tanpa GCF, pertimbangkan

```math
x^4+4=(x^2+2)^2-(2x)^2=(x^2+2x+2)(x^2-2x+2).
```

Semua koefisien bulat. Ekspansi memverifikasi bahwa $+4x^2$ dari kuadrat pertama dikurangi $4x^2$ sehingga suku tengah hilang. Contoh ini membantah klaim universal “jumlah dua kuadrat polinomial tidak bisa difaktorkan”. Identitas baru pada contoh ditemukan dengan menambah dan mengurangi kontribusi yang sama; bukan dengan mengubah tanda plus sesuka hati.

Contoh $4t^4+1=(2t^2+1)^2-(2t)^2=(2t^2+2t+1)(2t^2-2t+1)$ menunjukkan bahwa jumlah yang muncul sesudah langkah rekursif pun dapat mempunyai faktorisasi lain. Dan $u^6+v^6$ dalam §6 adalah jumlah kubik dari $u^2$ dan $v^2$:

```math
u^6+v^6=(u^2+v^2)(u^4-u^2v^2+v^4).
```

Buktikan dengan distribusi: suku silang $-u^4v^2+u^4v^2$ dan $u^2v^4-u^2v^4$ saling meniadakan. Tidak dibutuhkan teori baru untuk memverifikasi hasil tersebut. Kita belum menjanjikan algoritme lengkap pemfaktoran semua pangkat. 

**Pelajaran lebih penting daripada rumus:** “tidak berwujud selisih dua kuadrat setelah normalisasi yang saya coba” adalah laporan tentang suatu metode. “Tak teruraikan” adalah pernyataan umum yang membutuhkan bukti dan menyebut kelas koefisien. Keduanya tidak boleh tertukar. Untuk bilangan kompleks kelak, $A^2+B^2=(A+iB)(A-iB)$ bila $i^2=-1$; kita belum menggunakan bilangan tersebut sebagai bagian dari latihan real, hanya memberi batas kelas.

## 8. Trinomial kuadrat sempurna: periksa pertengahan dengan eksak

Gunakan distribusi untuk kuadrat sebuah binomial:

```math
\begin{aligned}
(A+B)^2&=(A+B)(A+B)\\
 &=A^2+AB+BA+B^2\\
 &=A^2+2AB+B^2.
\end{aligned}
```

Jika tanda tengah negatif, $(A-B)^2=A^2-2AB+B^2$. Ujungnya adalah kuadrat; tengahnya harus **persis** dua kali produk basis ujung, dengan tanda yang sesuai. Dua kuadrat di ujung dan koefisien tengah genap saja tidak cukup.

Kita mencari basis monomial $A,B$. Dalam trinomial tiga suku baku, bila pola benar dan monomial basis mempunyai vektor pangkat berbeda, monomial tengah mempunyai vektor pangkat rata-rata kedua vektor ujung. Secara formal pangkat tengah adalah $\alpha+\beta$ bila pangkat ujung $2\alpha$ dan $2\beta$.

Ini menjelaskan mengapa sekadar memeriksa koefisien tengah salah. Untuk bentuk tiga suku dengan urutan yang tidak sesuai, cari dua suku yang kuadrat monomial dan periksa suku ketiga; jangan menganggap posisi cetak selalu menjamin peran.

Kita tidak mengklaim prosedur ini mencari semua kuadrat polinomial dengan basis lebih dari dua monomial.

**Contoh.** Faktorkan $49x^4+112x^2y^3+64y^6$:

| Bagian | Basis atau nilai |
|---|---|
| $49x^4$ | $A=7x^2$ |
| $64y^6$ | $B=8y^3$ |
| tengah yang wajib ada | $2AB=2(7x^2)(8y^3)=112x^2y^3$ |

Cocok. Maka $49x^4+112x^2y^3+64y^6=(7x^2+8y^3)^2$. Kita tidak mengambil akar literal seluruh tiga suku lalu menjumlahkannya. Kita mengenali hasil produk yang tepat.

Untuk $81m^6-108m^3n^2+36n^4$, $A=9m^3$ dan $B=6n^2$. Hitung $2AB=108m^3n^2$. Suku tengah adalah $-2AB$, sehingga hasil $(9m^3-6n^2)^2$. Tetapi ada GCF angka 9; bentuk yang menuntaskan GCF adalah $9(3m^3-2n^2)^2$. Keduanya benar, bentuk kedua mengikuti aturan mengeluarkan GCF. Jangan mengubah tanda suku terakhir menjadi negatif: kuadrat selisih selalu menghasilkan $B^2$ positif.

**GCF menyembunyikan bentuk.** $12u^5+120u^4v+300u^3v^2$:

```math
\begin{aligned}
 &=12u^3(u^2+10uv+25v^2)\\
 &=12u^3(u+5v)^2.
\end{aligned}
```

Polinomial asal bisa bernilai negatif jika $u<0$ dan faktor kuadrat tidak nol, karena $12u^3$ dapat negatif. Karena itu kita mengatakan sisa setelah GCF adalah kuadrat sempurna, bukan seluruh polinomial otomatis nonnegatif.

Tanda negatif juga bisa keluar: $-18x^2+84xy-98y^2=-2(9x^2-42xy+49y^2)=-2(3x-7y)^2$. Bentuk asli bukan kuadrat polinomial real (nilai pada titik tertentu negatif), tetapi GCF bertanda meninggalkan trinomial kuadrat sempurna. Ini alasan pilihan tanda Bab 3.2 B berguna.

Untuk rasional, $(\frac34 a-\frac25 b)^2=\frac9{16}a^2-\frac35 ab+\frac4{25}b^2$. Periksa tengah dengan $2(\frac34)(\frac25)=\frac{12}{20}=\frac35$. Genap dalam arti “dapat dibagi 2 menjadi rasional” berlaku bagi setiap koefisien rasional; tes tepat selalu $M=\pm 2AB$, bukan sekadar keterbagian bilangan bulat.

## 9. Noncontoh dan review: jangan menebak pola

| Ekspresi | Diagnosis |
|---|---|
| $x^2+14x+36$ | basis $x,6$; tengah wajib $\pm12x$, bukan $14x$ |
| $4x^2-12xy-9y^2$ | ujung terakhir negatif; bukan kuadrat binomial real seperti pola ini |
| $16a^4+40ab+25b^2$ | basis $4a^2,5b$; tengah wajib $\pm40a^2b$ |
| $t^2+8t+7$ | 7 bukan kuadrat rasional; bukan kuadrat sempurna dalam kelas tersebut |

Tidak cocok sebagai kuadrat bukan berarti tidak dapat difaktorkan: $t^2+8t+7=(t+1)(t+7)$, dapat diperiksa lewat perkalian. Cara sistematis memilih dua faktor ini akan dipelajari pada Bab 3.2 D setelah §6.7.

Review R2 mengaitkan faktorisasi khusus dengan materi GCF dan pengelompokan. Coba $(u+8)a-(u+8)b$: faktor yang sama adalah $u+8$, jadi $(u+8)(a-b)$. Tidak ada kebutuhan untuk membagi dengan $u+8$; identitas tetap berlaku jika $u=-8$. Untuk $15mx+25my-6nx-10ny$, kelompokkan:

```math
\begin{aligned}
&=5m(3x+5y)-2n(3x+5y)\\
&=(5m-2n)(3x+5y).
\end{aligned}
```

Prinsip dasar selalu sama: kita mencari struktur yang memungkinkan distribusi dibalik, kemudian memverifikasi dengan distribusi maju.

**Prosedur mental untuk soal campuran.** Tuliskan bentuk baku, identifikasi kelas koefisien, cari GCF, cek jumlah dan tanda suku. Bila dua suku bertanda berlawanan masing-masing kuadrat, gunakan konjugat. Bila tiga suku, cek kedua basis dan tengah persis.

Bila empat suku, pertimbangkan pengelompokan. Periksa setiap faktor baru. Bila pola gagal, katakan metode yang gagal. Yang membuktikan hasil adalah perkalian balik, bukan urutan tersebut yang dipakai sebagai teorema lengkap.

## 10. Latihan bertingkat

Gunakan koefisien bulat atau rasional sesuai soal, kecuali bila real disebut eksplisit. Kerjakan dengan menulis GCF, basis kuadrat, tanda, dan hasil ekspansi balik. Soal 1–52 melatih selisih dua kuadrat, termasuk GCF, pangkat tinggi dan selisih terbalik.

Soal 53–90 melatih kuadrat sempurna, termasuk GCF bertanda dan banyak peubah. Soal 91–102 menuntut pemeriksaan noncontoh. Soal 103–118 menggabungkan definisi, pembuktian, batas kelas dan dua review. Kelompok terakhir jangan dilewati hanya karena bukan perhitungan panjang.

1. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $x^{2} - 49$.
2. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $81 - y^{2}$.
3. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $p^{2} - 169$.
4. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $121 - m^{2}$.
5. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $49 a^{2} - 144$.
6. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $64 b^{2} - 169$.
7. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $25 x^{2} - 121 y^{2}$.
8. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $81 m^{2} - 64 n^{2}$.
9. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $9 a^{4} b^{2} - 49 c^{2}$.
10. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $16 x^{2} y^{4} - 81 z^{6}$.
11. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $121 p^{6} - 25 q^{4}$.
12. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $a^{2} b^{2} c^{2} - 169$.
13. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- 25 a^{2} + 9 x^{4} y^{4}$.
14. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $49 a^{2} b^{6} - 9 x^{4}$.
15. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $121 a^{4} b^{6} c^{8} - 49 x^{2} y^{8} z^{10}$.
16. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- m^{6} n^{14} + 361 p^{10} q^{4}$.
17. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $7 x^{2} - 448$.
18. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $11 y^{2} - 99$.
19. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $24 u^{2} - 294$.
20. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $80 v^{2} - 405$.
21. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $13 x^{5} - 208 x$.
22. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $147 a^{2} y^{2} - 363 y^{2}$.
23. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $72 p^{3} q x^{4} - 200 p^{3} q y^{4}$.
24. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $12 a^{2} b^{3} x^{8} - 588 a^{2} b^{3} z^{6}$.
25. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $18 a^{3} b - 50 a b^{3}$.
26. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- 240 x^{5} y^{2} + 15 x y^{2}$.
27. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $63 u^{6} v^{5} - 175 u^{4} v^{3}$.
28. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $100 m^{7} n^{2} - 36 m^{3} n^{12}$.
29. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $u^{4} - v^{4}$.
30. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $p^{8} - q^{8}$.
31. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $x^{16} - y^{16}$.
32. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $m^{12} - n^{12}$.
33. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $u^{8} - v^{2}$.
34. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $w^{8} - z^{4}$.
35. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $x^{6} - y^{4}$.
36. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- a^{4} + y^{16}$.
37. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $z^{4} - 81$.
38. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $16 x^{8} - 1$.
39. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $2401 - x^{8}$.
40. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $256 - y^{8}$.
41. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $a^{8} b^{8} - c^{4} d^{4}$.
42. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $3 m^{10} - 3 m^{2} n^{8}$.
43. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- 108 x^{7} y + 300 x^{3} y^{5}$.
44. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $\frac{9 x^{2}}{25} - \frac{49}{4}$.
45. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- \frac{16 x^{2}}{7} + \frac{9 y^{6}}{7}$.
46. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- 20 p^{6} + 245 q^{6}$.
47. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- 81 a^{12} + x^{4} y^{8}$.
48. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $2 b^{10} - 32 b^{2} c^{4}$.
49. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $4 a^{10} b^{4} c^{2} - 49 x^{4} y^{2} z^{6}$.
50. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $m^{20} - n^{20}$.
51. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $x^{4} - 625$.
52. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $490 a^{7} - 810 a b^{4}$.
53. Identifikasi pola kuadrat sempurna setelah GCF: $x^{2} + 14 x + 49$.
54. Identifikasi pola kuadrat sempurna setelah GCF: $y^{2} - 8 y + 16$.
55. Identifikasi pola kuadrat sempurna setelah GCF: $p^{2} + 26 p + 169$.
56. Identifikasi pola kuadrat sempurna setelah GCF: $q^{2} - 12 q + 36$.
57. Identifikasi pola kuadrat sempurna setelah GCF: $m^{2} + 22 m + 121$.
58. Identifikasi pola kuadrat sempurna setelah GCF: $n^{2} - 16 n + 64$.
59. Identifikasi pola kuadrat sempurna setelah GCF: $u^{2} + 6 u + 9$.
60. Identifikasi pola kuadrat sempurna setelah GCF: $v^{2} - 18 v + 81$.
61. Identifikasi pola kuadrat sempurna setelah GCF: $4 a^{2} + 28 a + 49$.
62. Identifikasi pola kuadrat sempurna setelah GCF: $9 b^{2} - 48 b + 64$.
63. Identifikasi pola kuadrat sempurna setelah GCF: $25 x^{2} + 40 x + 16$.
64. Identifikasi pola kuadrat sempurna setelah GCF: $49 y^{2} - 42 y + 9$.
65. Identifikasi pola kuadrat sempurna setelah GCF: $81 p^{2} + 36 p + 4$.
66. Identifikasi pola kuadrat sempurna setelah GCF: $16 q^{2} - 88 q + 121$.
67. Identifikasi pola kuadrat sempurna setelah GCF: $36 m^{2} + 84 m + 49$.
68. Identifikasi pola kuadrat sempurna setelah GCF: $64 n^{2} - 80 n + 25$.
69. Identifikasi pola kuadrat sempurna setelah GCF: $4 x^{2} + 28 x y + 49 y^{2}$.
70. Identifikasi pola kuadrat sempurna setelah GCF: $25 a^{2} - 80 a b + 64 b^{2}$.
71. Identifikasi pola kuadrat sempurna setelah GCF: $81 p^{2} + 36 p q + 4 q^{2}$.
72. Identifikasi pola kuadrat sempurna setelah GCF: $9 u^{2} - 66 u v + 121 v^{2}$.
73. Identifikasi pola kuadrat sempurna setelah GCF: $16 x^{4} + 24 x^{2} y^{3} + 9 y^{6}$.
74. Identifikasi pola kuadrat sempurna setelah GCF: $49 a^{6} - 70 a^{3} b^{2} + 25 b^{4}$.
75. Identifikasi pola kuadrat sempurna setelah GCF: $36 x^{8} y^{2} + 132 x^{4} y z^{2} + 121 z^{4}$.
76. Identifikasi pola kuadrat sempurna setelah GCF: $81 a^{2} b^{8} - 126 a b^{4} c^{3} d + 49 c^{6} d^{2}$.
77. Identifikasi pola kuadrat sempurna setelah GCF: $63 x^{2} + 168 x + 112$.
78. Identifikasi pola kuadrat sempurna setelah GCF: $80 y^{2} - 360 y + 405$.
79. Identifikasi pola kuadrat sempurna setelah GCF: $150 a^{2} + 420 a b + 294 b^{2}$.
80. Identifikasi pola kuadrat sempurna setelah GCF: $44 p^{2} - 132 p q + 99 q^{2}$.
81. Identifikasi pola kuadrat sempurna setelah GCF: $3 x^{6} + 42 x^{5} + 147 x^{4}$.
82. Identifikasi pola kuadrat sempurna setelah GCF: $18 y^{5} - 60 y^{4} + 50 y^{3}$.
83. Identifikasi pola kuadrat sempurna setelah GCF: $12 a^{4} b + 120 a^{3} b^{2} + 300 a^{2} b^{3}$.
84. Identifikasi pola kuadrat sempurna setelah GCF: $63 m^{3} n^{2} - 168 m^{2} n^{3} + 112 m n^{4}$.
85. Identifikasi pola kuadrat sempurna setelah GCF: $- 12 x^{2} - 60 x y - 75 y^{2}$.
86. Identifikasi pola kuadrat sempurna setelah GCF: $- 392 a^{4} + 224 a^{3} b - 32 a^{2} b^{2}$.
87. Identifikasi pola kuadrat sempurna setelah GCF: $\frac{9 x^{2}}{25} + \frac{21 x}{10} + \frac{49}{16}$.
88. Identifikasi pola kuadrat sempurna setelah GCF: $\frac{2 y^{2}}{3} - \frac{10 y z}{3} + \frac{25 z^{2}}{6}$.
89. Identifikasi pola kuadrat sempurna setelah GCF: $x^{12} + 6 x^{6} y^{5} + 9 y^{10}$.
90. Identifikasi pola kuadrat sempurna setelah GCF: $4 p^{14} q^{2} - 20 p^{7} q x^{5} + 25 x^{10}$.
91. Apakah $x^{2} + 12 x + 64$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
92. Apakah $y^{2} + 18 y + 36$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
93. Apakah $9 a^{2} + 16 a + 25$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
94. Apakah $49 b^{2} - 10 b + 4$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
95. Apakah $4 x^{2} + 4 x + 81$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
96. Apakah $16 p^{2} + 38 p q + 25 q^{2}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
97. Apakah $x^{6} - 16 x^{3} y^{2} + 49 y^{4}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
98. Apakah $36 a^{2} + 60 a b - 25 b^{2}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
99. Apakah $4 m^{2} - 12 m n - 9 n^{2}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
100. Apakah $81 x^{4} + 8 x^{2} + 1$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
101. Apakah $64 u^{2} + 40 u v + 9 v^{2}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
102. Apakah $16 x^{6} + 40 x^{2} y^{4} + 25 y^{6}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
103. Apakah $169 a^4 b^{12}$ merupakan kuadrat monomial dengan koefisien bulat? Tulis kedua basisnya.
104. Apakah $180x^8y^2$ merupakan kuadrat monomial rasional? Bagaimana jika real?
105. Apakah $36p^3q^4$ merupakan kuadrat monomial polinomial real?
106. Apakah $-49m^2n^8$ merupakan kuadrat monomial real?
107. Kenali basis monomial rasional dari $\frac{64}{121}u^{12}v^6$.
108. Faktorkan $28x^5-63x^3$. Jangan hilangkan GCF.
109. Faktorkan $18a^7b^3-50a^3b^7$.
110. Apakah $3x^2-11$ mempunyai pola selisih dua kuadrat monomial rasional? Tulis faktornya dalam real.
111. Apakah $p^5-64$ dapat ditulis sebagai selisih dua kuadrat monomial polinomial?
112. Faktorkan jumlah kuadrat dengan GCF $25u^4v^2+100u^2v^4$.
113. Temukan faktorisasi $x^4+81$ dalam real dengan melengkapi kuadrat. Petunjuk: coba $(x^2+9)^2$.
114. Tunjukkan $t^2+16$ tidak mempunyai faktor linear real.
115. Faktorkan $a^6+b^6$ melalui perkalian tiga suku pada salah satu faktor. Gunakan $a^2+b^2$.
116. Review: faktorkan $3(p-11)u+7(p-11)v$.
117. Review: gunakan pengelompokan pada $18ax-24ay+15bx-20by$.
118. Apakah $x^2+12x+20$ kuadrat sempurna? Jika tidak, uji produk $(x+2)(x+10)$.

## 11. Pembahasan latihan

Selesaikan soal sendiri terlebih dahulu. Jawaban selisih kuadrat menampilkan langkah GCF (bila ada), basis sebagai produk pasangan, dan pemeriksaan faktor berikutnya. Urutan penulisan binomial boleh berbeda jika hasil kali sama. Pada kuadrat sempurna, tanda yang keluar dan GCF tidak boleh hilang; jika tidak cocok dengan pola, jangan memaksanya.

1. $x^{2} - 49=\left(x + 7\right)\left(x - 7\right)$. Jadi $\left(x + 7\right)\left(x - 7\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
2. $81 - y^{2}=\left(y + 9\right)\left(9 - y\right)$. Jadi $\left(y + 9\right)\left(9 - y\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
3. $p^{2} - 169=\left(p + 13\right)\left(p - 13\right)$. Jadi $\left(p + 13\right)\left(p - 13\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
4. $121 - m^{2}=\left(m + 11\right)\left(11 - m\right)$. Jadi $\left(m + 11\right)\left(11 - m\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
5. $49 a^{2} - 144=\left(7 a + 12\right)\left(7 a - 12\right)$. Jadi $\left(7 a + 12\right)\left(7 a - 12\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
6. $64 b^{2} - 169=\left(8 b + 13\right)\left(8 b - 13\right)$. Jadi $\left(8 b + 13\right)\left(8 b - 13\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
7. $25 x^{2} - 121 y^{2}=\left(5 x + 11 y\right)\left(5 x - 11 y\right)$. Jadi $\left(5 x + 11 y\right)\left(5 x - 11 y\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
8. $81 m^{2} - 64 n^{2}=\left(9 m + 8 n\right)\left(9 m - 8 n\right)$. Jadi $\left(9 m + 8 n\right)\left(9 m - 8 n\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
9. $9 a^{4} b^{2} - 49 c^{2}=\left(3 a^{2} b + 7 c\right)\left(3 a^{2} b - 7 c\right)$. Jadi $\left(3 a^{2} b + 7 c\right)\left(3 a^{2} b - 7 c\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
10. $16 x^{2} y^{4} - 81 z^{6}=\left(4 x y^{2} + 9 z^{3}\right)\left(4 x y^{2} - 9 z^{3}\right)$. Jadi $\left(4 x y^{2} + 9 z^{3}\right)\left(4 x y^{2} - 9 z^{3}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
11. $121 p^{6} - 25 q^{4}=\left(11 p^{3} + 5 q^{2}\right)\left(11 p^{3} - 5 q^{2}\right)$. Jadi $\left(11 p^{3} + 5 q^{2}\right)\left(11 p^{3} - 5 q^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
12. $a^{2} b^{2} c^{2} - 169=\left(a b c + 13\right)\left(a b c - 13\right)$. Jadi $\left(a b c + 13\right)\left(a b c - 13\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
13. $- 25 a^{2} + 9 x^{4} y^{4}=\left(5 a + 3 x^{2} y^{2}\right)\left(- 5 a + 3 x^{2} y^{2}\right)$. Jadi $\left(5 a + 3 x^{2} y^{2}\right)\left(- 5 a + 3 x^{2} y^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
14. $49 a^{2} b^{6} - 9 x^{4}=\left(7 a b^{3} + 3 x^{2}\right)\left(7 a b^{3} - 3 x^{2}\right)$. Jadi $\left(7 a b^{3} + 3 x^{2}\right)\left(7 a b^{3} - 3 x^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
15. $121 a^{4} b^{6} c^{8} - 49 x^{2} y^{8} z^{10}=\left(11 a^{2} b^{3} c^{4} + 7 x y^{4} z^{5}\right)\left(11 a^{2} b^{3} c^{4} - 7 x y^{4} z^{5}\right)$. Jadi $\left(11 a^{2} b^{3} c^{4} + 7 x y^{4} z^{5}\right)\left(11 a^{2} b^{3} c^{4} - 7 x y^{4} z^{5}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
16. $- m^{6} n^{14} + 361 p^{10} q^{4}=\left(m^{3} n^{7} + 19 p^{5} q^{2}\right)\left(- m^{3} n^{7} + 19 p^{5} q^{2}\right)$. Jadi $\left(m^{3} n^{7} + 19 p^{5} q^{2}\right)\left(- m^{3} n^{7} + 19 p^{5} q^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
17. $7 x^{2} - 448=7\left(x^{2} - 64\right)$ (GCF); $x^{2} - 64=\left(x + 8\right)\left(x - 8\right)$. Jadi $7\left(x + 8\right)\left(x - 8\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
18. $11 y^{2} - 99=11\left(y^{2} - 9\right)$ (GCF); $y^{2} - 9=\left(y + 3\right)\left(y - 3\right)$. Jadi $11\left(y + 3\right)\left(y - 3\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
19. $24 u^{2} - 294=6\left(4 u^{2} - 49\right)$ (GCF); $4 u^{2} - 49=\left(2 u + 7\right)\left(2 u - 7\right)$. Jadi $6\left(2 u + 7\right)\left(2 u - 7\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
20. $80 v^{2} - 405=5\left(16 v^{2} - 81\right)$ (GCF); $16 v^{2} - 81=\left(4 v + 9\right)\left(4 v - 9\right)$. Jadi $5\left(4 v + 9\right)\left(4 v - 9\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
21. $13 x^{5} - 208 x=13 x\left(x^{4} - 16\right)$ (GCF); $x^{4} - 16=\left(x^{2} + 4\right)\left(x^{2} - 4\right)$; $x^{2} - 4=\left(x + 2\right)\left(x - 2\right)$. Jadi $13 x\left(x^{2} + 4\right)\left(x + 2\right)\left(x - 2\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
22. $147 a^{2} y^{2} - 363 y^{2}=3 y^{2}\left(49 a^{2} - 121\right)$ (GCF); $49 a^{2} - 121=\left(7 a + 11\right)\left(7 a - 11\right)$. Jadi $3 y^{2}\left(7 a + 11\right)\left(7 a - 11\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
23. $72 p^{3} q x^{4} - 200 p^{3} q y^{4}=8 p^{3} q\left(9 x^{4} - 25 y^{4}\right)$ (GCF); $9 x^{4} - 25 y^{4}=\left(3 x^{2} + 5 y^{2}\right)\left(3 x^{2} - 5 y^{2}\right)$. Jadi $8 p^{3} q\left(3 x^{2} + 5 y^{2}\right)\left(3 x^{2} - 5 y^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
24. $12 a^{2} b^{3} x^{8} - 588 a^{2} b^{3} z^{6}=12 a^{2} b^{3}\left(x^{8} - 49 z^{6}\right)$ (GCF); $x^{8} - 49 z^{6}=\left(x^{4} + 7 z^{3}\right)\left(x^{4} - 7 z^{3}\right)$. Jadi $12 a^{2} b^{3}\left(x^{4} + 7 z^{3}\right)\left(x^{4} - 7 z^{3}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
25. $18 a^{3} b - 50 a b^{3}=2 a b\left(9 a^{2} - 25 b^{2}\right)$ (GCF); $9 a^{2} - 25 b^{2}=\left(3 a + 5 b\right)\left(3 a - 5 b\right)$. Jadi $2 a b\left(3 a + 5 b\right)\left(3 a - 5 b\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
26. $- 240 x^{5} y^{2} + 15 x y^{2}=15 x y^{2}\left(1 - 16 x^{4}\right)$ (GCF); $1 - 16 x^{4}=\left(4 x^{2} + 1\right)\left(1 - 4 x^{2}\right)$; $1 - 4 x^{2}=\left(2 x + 1\right)\left(1 - 2 x\right)$. Jadi $15 x y^{2}\left(4 x^{2} + 1\right)\left(2 x + 1\right)\left(1 - 2 x\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
27. $63 u^{6} v^{5} - 175 u^{4} v^{3}=7 u^{4} v^{3}\left(9 u^{2} v^{2} - 25\right)$ (GCF); $9 u^{2} v^{2} - 25=\left(3 u v + 5\right)\left(3 u v - 5\right)$. Jadi $7 u^{4} v^{3}\left(3 u v + 5\right)\left(3 u v - 5\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
28. $100 m^{7} n^{2} - 36 m^{3} n^{12}=4 m^{3} n^{2}\left(25 m^{4} - 9 n^{10}\right)$ (GCF); $25 m^{4} - 9 n^{10}=\left(5 m^{2} + 3 n^{5}\right)\left(5 m^{2} - 3 n^{5}\right)$. Jadi $4 m^{3} n^{2}\left(5 m^{2} + 3 n^{5}\right)\left(5 m^{2} - 3 n^{5}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
29. $u^{4} - v^{4}=\left(u^{2} + v^{2}\right)\left(u^{2} - v^{2}\right)$; $u^{2} - v^{2}=\left(u + v\right)\left(u - v\right)$. Jadi $\left(u^{2} + v^{2}\right)\left(u + v\right)\left(u - v\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
30. $p^{8} - q^{8}=\left(p^{4} + q^{4}\right)\left(p^{4} - q^{4}\right)$; $p^{4} - q^{4}=\left(p^{2} + q^{2}\right)\left(p^{2} - q^{2}\right)$; $p^{2} - q^{2}=\left(p + q\right)\left(p - q\right)$. Jadi $\left(p^{4} + q^{4}\right)\left(p^{2} + q^{2}\right)\left(p + q\right)\left(p - q\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
31. $x^{16} - y^{16}=\left(x^{8} + y^{8}\right)\left(x^{8} - y^{8}\right)$; $x^{8} - y^{8}=\left(x^{4} + y^{4}\right)\left(x^{4} - y^{4}\right)$; $x^{4} - y^{4}=\left(x^{2} + y^{2}\right)\left(x^{2} - y^{2}\right)$; $x^{2} - y^{2}=\left(x + y\right)\left(x - y\right)$. Jadi $\left(x^{8} + y^{8}\right)\left(x^{4} + y^{4}\right)\left(x^{2} + y^{2}\right)\left(x + y\right)\left(x - y\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
32. $m^{12} - n^{12}=\left(m^{6} + n^{6}\right)\left(m^{6} - n^{6}\right)$; $m^{6} - n^{6}=\left(m^{3} + n^{3}\right)\left(m^{3} - n^{3}\right)$. Jadi $\left(m^{6} + n^{6}\right)\left(m^{3} + n^{3}\right)\left(m^{3} - n^{3}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
33. $u^{8} - v^{2}=\left(u^{4} + v\right)\left(u^{4} - v\right)$. Jadi $\left(u^{4} + v\right)\left(u^{4} - v\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
34. $w^{8} - z^{4}=\left(w^{4} + z^{2}\right)\left(w^{4} - z^{2}\right)$; $w^{4} - z^{2}=\left(w^{2} + z\right)\left(w^{2} - z\right)$. Jadi $\left(w^{4} + z^{2}\right)\left(w^{2} + z\right)\left(w^{2} - z\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
35. $x^{6} - y^{4}=\left(x^{3} + y^{2}\right)\left(x^{3} - y^{2}\right)$. Jadi $\left(x^{3} + y^{2}\right)\left(x^{3} - y^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
36. $- a^{4} + y^{16}=\left(a^{2} + y^{8}\right)\left(- a^{2} + y^{8}\right)$; $- a^{2} + y^{8}=\left(a + y^{4}\right)\left(- a + y^{4}\right)$. Jadi $\left(a^{2} + y^{8}\right)\left(a + y^{4}\right)\left(- a + y^{4}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
37. $z^{4} - 81=\left(z^{2} + 9\right)\left(z^{2} - 9\right)$; $z^{2} - 9=\left(z + 3\right)\left(z - 3\right)$. Jadi $\left(z^{2} + 9\right)\left(z + 3\right)\left(z - 3\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
38. $16 x^{8} - 1=\left(4 x^{4} + 1\right)\left(4 x^{4} - 1\right)$; $4 x^{4} - 1=\left(2 x^{2} + 1\right)\left(2 x^{2} - 1\right)$. Jadi $\left(4 x^{4} + 1\right)\left(2 x^{2} + 1\right)\left(2 x^{2} - 1\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
39. $2401 - x^{8}=\left(x^{4} + 49\right)\left(49 - x^{4}\right)$; $49 - x^{4}=\left(x^{2} + 7\right)\left(7 - x^{2}\right)$. Jadi $\left(x^{4} + 49\right)\left(x^{2} + 7\right)\left(7 - x^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
40. $256 - y^{8}=\left(y^{4} + 16\right)\left(16 - y^{4}\right)$; $16 - y^{4}=\left(y^{2} + 4\right)\left(4 - y^{2}\right)$; $4 - y^{2}=\left(y + 2\right)\left(2 - y\right)$. Jadi $\left(y^{4} + 16\right)\left(y^{2} + 4\right)\left(y + 2\right)\left(2 - y\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
41. $a^{8} b^{8} - c^{4} d^{4}=\left(a^{4} b^{4} + c^{2} d^{2}\right)\left(a^{4} b^{4} - c^{2} d^{2}\right)$; $a^{4} b^{4} - c^{2} d^{2}=\left(a^{2} b^{2} + c d\right)\left(a^{2} b^{2} - c d\right)$. Jadi $\left(a^{4} b^{4} + c^{2} d^{2}\right)\left(a^{2} b^{2} + c d\right)\left(a^{2} b^{2} - c d\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
42. $3 m^{10} - 3 m^{2} n^{8}=3 m^{2}\left(m^{8} - n^{8}\right)$ (GCF); $m^{8} - n^{8}=\left(m^{4} + n^{4}\right)\left(m^{4} - n^{4}\right)$; $m^{4} - n^{4}=\left(m^{2} + n^{2}\right)\left(m^{2} - n^{2}\right)$; $m^{2} - n^{2}=\left(m + n\right)\left(m - n\right)$. Jadi $3 m^{2}\left(m^{4} + n^{4}\right)\left(m^{2} + n^{2}\right)\left(m + n\right)\left(m - n\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
43. $- 108 x^{7} y + 300 x^{3} y^{5}=12 x^{3} y\left(- 9 x^{4} + 25 y^{4}\right)$ (GCF); $- 9 x^{4} + 25 y^{4}=\left(3 x^{2} + 5 y^{2}\right)\left(- 3 x^{2} + 5 y^{2}\right)$. Jadi $12 x^{3} y\left(3 x^{2} + 5 y^{2}\right)\left(- 3 x^{2} + 5 y^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
44. $\frac{9 x^{2}}{25} - \frac{49}{4}=\frac{1}{100}\left(36 x^{2} - 1225\right)$ (GCF); $36 x^{2} - 1225=\left(6 x + 35\right)\left(6 x - 35\right)$. Jadi $\frac{1}{100}\left(6 x + 35\right)\left(6 x - 35\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
45. $- \frac{16 x^{2}}{7} + \frac{9 y^{6}}{7}=\frac{1}{7}\left(- 16 x^{2} + 9 y^{6}\right)$ (GCF); $- 16 x^{2} + 9 y^{6}=\left(4 x + 3 y^{3}\right)\left(- 4 x + 3 y^{3}\right)$. Jadi $\frac{1}{7}\left(4 x + 3 y^{3}\right)\left(- 4 x + 3 y^{3}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
46. $- 20 p^{6} + 245 q^{6}=5\left(- 4 p^{6} + 49 q^{6}\right)$ (GCF); $- 4 p^{6} + 49 q^{6}=\left(2 p^{3} + 7 q^{3}\right)\left(- 2 p^{3} + 7 q^{3}\right)$. Jadi $5\left(2 p^{3} + 7 q^{3}\right)\left(- 2 p^{3} + 7 q^{3}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
47. $- 81 a^{12} + x^{4} y^{8}=\left(9 a^{6} + x^{2} y^{4}\right)\left(- 9 a^{6} + x^{2} y^{4}\right)$; $- 9 a^{6} + x^{2} y^{4}=\left(3 a^{3} + x y^{2}\right)\left(- 3 a^{3} + x y^{2}\right)$. Jadi $\left(9 a^{6} + x^{2} y^{4}\right)\left(3 a^{3} + x y^{2}\right)\left(- 3 a^{3} + x y^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
48. $2 b^{10} - 32 b^{2} c^{4}=2 b^{2}\left(b^{8} - 16 c^{4}\right)$ (GCF); $b^{8} - 16 c^{4}=\left(b^{4} + 4 c^{2}\right)\left(b^{4} - 4 c^{2}\right)$; $b^{4} - 4 c^{2}=\left(b^{2} + 2 c\right)\left(b^{2} - 2 c\right)$. Jadi $2 b^{2}\left(b^{4} + 4 c^{2}\right)\left(b^{2} + 2 c\right)\left(b^{2} - 2 c\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
49. $4 a^{10} b^{4} c^{2} - 49 x^{4} y^{2} z^{6}=\left(2 a^{5} b^{2} c + 7 x^{2} y z^{3}\right)\left(2 a^{5} b^{2} c - 7 x^{2} y z^{3}\right)$. Jadi $\left(2 a^{5} b^{2} c + 7 x^{2} y z^{3}\right)\left(2 a^{5} b^{2} c - 7 x^{2} y z^{3}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
50. $m^{20} - n^{20}=\left(m^{10} + n^{10}\right)\left(m^{10} - n^{10}\right)$; $m^{10} - n^{10}=\left(m^{5} + n^{5}\right)\left(m^{5} - n^{5}\right)$. Jadi $\left(m^{10} + n^{10}\right)\left(m^{5} + n^{5}\right)\left(m^{5} - n^{5}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
51. $x^{4} - 625=\left(x^{2} + 25\right)\left(x^{2} - 25\right)$; $x^{2} - 25=\left(x + 5\right)\left(x - 5\right)$. Jadi $\left(x^{2} + 25\right)\left(x + 5\right)\left(x - 5\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
52. $490 a^{7} - 810 a b^{4}=10 a\left(49 a^{6} - 81 b^{4}\right)$ (GCF); $49 a^{6} - 81 b^{4}=\left(7 a^{3} + 9 b^{2}\right)\left(7 a^{3} - 9 b^{2}\right)$. Jadi $10 a\left(7 a^{3} + 9 b^{2}\right)\left(7 a^{3} - 9 b^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
53. Akar monomial ujung $x$ dan $7$; suku tengah yang tepat $14 x$. Hasil $\left(x + 7\right)^2$.
54. Akar monomial ujung $y$ dan $4$; suku tengah yang tepat $- 8 y$. Hasil $\left(y - 4\right)^2$.
55. Akar monomial ujung $p$ dan $13$; suku tengah yang tepat $26 p$. Hasil $\left(p + 13\right)^2$.
56. Akar monomial ujung $q$ dan $6$; suku tengah yang tepat $- 12 q$. Hasil $\left(q - 6\right)^2$.
57. Akar monomial ujung $m$ dan $11$; suku tengah yang tepat $22 m$. Hasil $\left(m + 11\right)^2$.
58. Akar monomial ujung $n$ dan $8$; suku tengah yang tepat $- 16 n$. Hasil $\left(n - 8\right)^2$.
59. Akar monomial ujung $u$ dan $3$; suku tengah yang tepat $6 u$. Hasil $\left(u + 3\right)^2$.
60. Akar monomial ujung $v$ dan $9$; suku tengah yang tepat $- 18 v$. Hasil $\left(v - 9\right)^2$.
61. Akar monomial ujung $2 a$ dan $7$; suku tengah yang tepat $28 a$. Hasil $\left(2 a + 7\right)^2$.
62. Akar monomial ujung $3 b$ dan $8$; suku tengah yang tepat $- 48 b$. Hasil $\left(3 b - 8\right)^2$.
63. Akar monomial ujung $5 x$ dan $4$; suku tengah yang tepat $40 x$. Hasil $\left(5 x + 4\right)^2$.
64. Akar monomial ujung $7 y$ dan $3$; suku tengah yang tepat $- 42 y$. Hasil $\left(7 y - 3\right)^2$.
65. Akar monomial ujung $9 p$ dan $2$; suku tengah yang tepat $36 p$. Hasil $\left(9 p + 2\right)^2$.
66. Akar monomial ujung $4 q$ dan $11$; suku tengah yang tepat $- 88 q$. Hasil $\left(4 q - 11\right)^2$.
67. Akar monomial ujung $6 m$ dan $7$; suku tengah yang tepat $84 m$. Hasil $\left(6 m + 7\right)^2$.
68. Akar monomial ujung $8 n$ dan $5$; suku tengah yang tepat $- 80 n$. Hasil $\left(8 n - 5\right)^2$.
69. Akar monomial ujung $2 x$ dan $7 y$; suku tengah yang tepat $28 x y$. Hasil $\left(2 x + 7 y\right)^2$.
70. Akar monomial ujung $5 a$ dan $8 b$; suku tengah yang tepat $- 80 a b$. Hasil $\left(5 a - 8 b\right)^2$.
71. Akar monomial ujung $9 p$ dan $2 q$; suku tengah yang tepat $36 p q$. Hasil $\left(9 p + 2 q\right)^2$.
72. Akar monomial ujung $3 u$ dan $11 v$; suku tengah yang tepat $- 66 u v$. Hasil $\left(3 u - 11 v\right)^2$.
73. Akar monomial ujung $4 x^{2}$ dan $3 y^{3}$; suku tengah yang tepat $24 x^{2} y^{3}$. Hasil $\left(4 x^{2} + 3 y^{3}\right)^2$.
74. Akar monomial ujung $7 a^{3}$ dan $5 b^{2}$; suku tengah yang tepat $- 70 a^{3} b^{2}$. Hasil $\left(7 a^{3} - 5 b^{2}\right)^2$.
75. Akar monomial ujung $6 x^{4} y$ dan $11 z^{2}$; suku tengah yang tepat $132 x^{4} y z^{2}$. Hasil $\left(6 x^{4} y + 11 z^{2}\right)^2$.
76. Akar monomial ujung $9 a b^{4}$ dan $7 c^{3} d$; suku tengah yang tepat $- 126 a b^{4} c^{3} d$. Hasil $\left(9 a b^{4} - 7 c^{3} d\right)^2$.
77. $D=7$; sisa $9 x^{2} + 24 x + 16$. Akar monomial ujung $3 x$ dan $4$; suku tengah yang tepat $24 x$. Hasil $7\left(3 x + 4\right)^2$.
78. $D=5$; sisa $16 y^{2} - 72 y + 81$. Akar monomial ujung $4 y$ dan $9$; suku tengah yang tepat $- 72 y$. Hasil $5\left(4 y - 9\right)^2$.
79. $D=6$; sisa $25 a^{2} + 70 a b + 49 b^{2}$. Akar monomial ujung $5 a$ dan $7 b$; suku tengah yang tepat $70 a b$. Hasil $6\left(5 a + 7 b\right)^2$.
80. $D=11$; sisa $4 p^{2} - 12 p q + 9 q^{2}$. Akar monomial ujung $2 p$ dan $3 q$; suku tengah yang tepat $- 12 p q$. Hasil $11\left(2 p - 3 q\right)^2$.
81. $D=3 x^{4}$; sisa $x^{2} + 14 x + 49$. Akar monomial ujung $x$ dan $7$; suku tengah yang tepat $14 x$. Hasil $3 x^{4}\left(x + 7\right)^2$.
82. $D=2 y^{3}$; sisa $9 y^{2} - 30 y + 25$. Akar monomial ujung $3 y$ dan $5$; suku tengah yang tepat $- 30 y$. Hasil $2 y^{3}\left(3 y - 5\right)^2$.
83. $D=12 a^{2} b$; sisa $a^{2} + 10 a b + 25 b^{2}$. Akar monomial ujung $a$ dan $5 b$; suku tengah yang tepat $10 a b$. Hasil $12 a^{2} b\left(a + 5 b\right)^2$.
84. $D=7 m n^{2}$; sisa $9 m^{2} - 24 m n + 16 n^{2}$. Akar monomial ujung $3 m$ dan $4 n$; suku tengah yang tepat $- 24 m n$. Hasil $7 m n^{2}\left(3 m - 4 n\right)^2$.
85. $D=-3$; sisa $4 x^{2} + 20 x y + 25 y^{2}$. Akar monomial ujung $2 x$ dan $5 y$; suku tengah yang tepat $20 x y$. Hasil $-3\left(2 x + 5 y\right)^2$.
86. $D=- 8 a^{2}$; sisa $49 a^{2} - 28 a b + 4 b^{2}$. Akar monomial ujung $7 a$ dan $2 b$; suku tengah yang tepat $- 28 a b$. Hasil $- 8 a^{2}\left(7 a - 2 b\right)^2$.
87. $D=\frac{1}{400}$; sisa $144 x^{2} + 840 x + 1225$. Akar monomial ujung $12 x$ dan $35$; suku tengah yang tepat $840 x$. Hasil $\frac{1}{400}\left(12 x + 35\right)^2$.
88. $D=\frac{1}{6}$; sisa $4 y^{2} - 20 y z + 25 z^{2}$. Akar monomial ujung $2 y$ dan $5 z$; suku tengah yang tepat $- 20 y z$. Hasil $\frac{1}{6}\left(2 y - 5 z\right)^2$.
89. Akar monomial ujung $x^{6}$ dan $3 y^{5}$; suku tengah yang tepat $6 x^{6} y^{5}$. Hasil $\left(x^{6} + 3 y^{5}\right)^2$.
90. Akar monomial ujung $5 x^{5}$ dan $2 p^{7} q$; suku tengah yang tepat $- 20 p^{7} q x^{5}$. Hasil $\left(- 2 p^{7} q + 5 x^{5}\right)^2$.
91. Ujung $x$ dan $8$ memerlukan tengah $\pm 16 x$; yang nyata $12 x$. Tidak memenuhi pola ini.
92. Ujung $y$ dan $6$ memerlukan tengah $\pm 12 y$; yang nyata $18 y$. Tidak memenuhi pola ini.
93. Ujung $3 a$ dan $5$ memerlukan tengah $\pm 30 a$; yang nyata $16 a$. Tidak memenuhi pola ini.
94. Ujung $7 b$ dan $2$ memerlukan tengah $\pm 28 b$; yang nyata $- 10 b$. Tidak memenuhi pola ini.
95. Ujung $2 x$ dan $9$ memerlukan tengah $\pm 36 x$; yang nyata $4 x$. Tidak memenuhi pola ini.
96. Ujung $4 p$ dan $5 q$ memerlukan tengah $\pm 40 p q$; yang nyata $38 p q$. Tidak memenuhi pola ini.
97. Ujung $x^{3}$ dan $7 y^{2}$ memerlukan tengah $\pm 14 x^{3} y^{2}$; yang nyata $- 16 x^{3} y^{2}$. Tidak memenuhi pola ini.
98. Salah satu ujung negatif; bukan kuadrat monomial real. Tidak memenuhi pola ini.
99. Salah satu ujung negatif; bukan kuadrat monomial real. Tidak memenuhi pola ini.
100. Ujung $1$ dan $9 x^{2}$ memerlukan tengah $\pm 18 x^{2}$; yang nyata $8 x^{2}$. Tidak memenuhi pola ini.
101. Ujung $8 u$ dan $3 v$ memerlukan tengah $\pm 48 u v$; yang nyata $40 u v$. Tidak memenuhi pola ini.
102. Ujung $4 x^{3}$ dan $5 y^{3}$ memerlukan tengah $\pm 40 x^{3} y^{3}$; yang nyata $40 x^{2} y^{4}$. Tidak memenuhi pola ini.
103. Ya, $13a^2b^6$ atau $-13a^2b^6$. Keduanya memiliki kuadrat yang sama.
104. Tidak dalam rasional karena $180=36\cdot5$ dan 5 bukan kuadrat rasional. Dalam real basis $6\sqrt5\,x^4y$ atau negatifnya.
105. Tidak, eksponen $p$ ialah 3, tidak genap. Koefisien 36 sendiri memang kuadrat.
106. Tidak, koefisien negatif. Pada semua $m,n$ bukan nol nilai bentuk itu negatif; kuadrat real tak negatif.
107. $\pm\frac8{11}u^6v^3$. Uji dengan menguadratkan kedua koefisien dan semua pangkat.
108. $7x^3(4x^2-9)=7x^3(2x+3)(2x-3)$.
109. $2a^3b^3(9a^4-25b^4)=2a^3b^3(3a^2+5b^2)(3a^2-5b^2)$. Dalam rasional selisih itu tidak lagi mempunyai basis monomial rasional; dalam real ada akar koefisien.
110. Tidak dalam rasional. Dalam real $(\sqrt3 x+\sqrt{11})(\sqrt3 x-\sqrt{11})$.
111. Tidak pada bentuk itu karena pangkat $p$ ganjil. Ini laporan keterbatasan pola, bukan bukti ketakteruraian.
112. $25u^2v^2(u^2+4v^2)$. Sisa ialah jumlah dua kuadrat dari peubah bebas $u,2v$, bukan selisih.
113. $(x^2+9)^2-18x^2=(x^2+9+3\sqrt2\,x)(x^2+9-3\sqrt2\,x)$. Jumlah dua kuadrat polinomial dapat terurai meskipun GCF 1.
114. $t^2+16\ge16>0$ untuk setiap $t$. Faktor linear tak konstan mempunyai akar real, sehingga produk yang memuat faktor itu mesti nol di akarnya. Kontradiksi.
115. $(a^2+b^2)(a^4-a^2b^2+b^4)$. Empat suku silang membentuk dua pasangan yang saling meniadakan.
116. $(p-11)(3u+7v)$. Identitas tetap berlaku pada $p=11$.
117. $6a(3x-4y)+5b(3x-4y)=(6a+5b)(3x-4y)$.
118. Bukan, ujung 20 bukan kuadrat rasional. Tetapi $(x+2)(x+10)=x^2+12x+20$; gagal pola kuadrat bukan berarti tidak memiliki faktor.

## 12. Evaluasi penguasaan

Tanpa melihat kunci, selesaikan 24 soal. Nomor 1–7 menguji selisih kuadrat, 8–13 kuadrat sempurna, 14–16 noncontoh, 17–24 batas pengetahuan dan review. Target penguasaan minimal 20/24 tanpa keliru dalam 17, 19, 20 dan 24 (kelas koefisien, batas jumlah kuadrat, dan akar utama). Soal yang gagal menunjukkan letak remediasi: kembali ke §3–§7 untuk dua kuadrat, §8–§9 untuk trinomial, atau Bab 3.2 B untuk GCF/kelompok.

1. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $81 x^{2} - 121 y^{2}$.
2. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $200 a^{9} b - 392 a^{3} b^{5}$.
3. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $u^{12} - v^{12}$.
4. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $48 z^{8} - 3$.
5. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $361 - m^{4}$.
6. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- \frac{25 x^{2}}{48} + \frac{49 y^{2}}{12}$.
7. Faktorkan dengan mengeluarkan GCF dan selisih kuadrat berulang bila dapat: $- 54 p^{4} + 96 q^{4}$.
8. Identifikasi pola kuadrat sempurna setelah GCF: $25 x^{2} + 130 x + 169$.
9. Identifikasi pola kuadrat sempurna setelah GCF: $81 a^{2} - 36 a b + 4 b^{2}$.
10. Identifikasi pola kuadrat sempurna setelah GCF: $28 x^{5} - 84 x^{4} + 63 x^{3}$.
11. Identifikasi pola kuadrat sempurna setelah GCF: $- 245 m^{2} - 140 m n - 20 n^{2}$.
12. Identifikasi pola kuadrat sempurna setelah GCF: $9 u^{6} + 42 u^{3} v^{2} + 49 v^{4}$.
13. Identifikasi pola kuadrat sempurna setelah GCF: $\frac{25 a^{2}}{36} - \frac{10 a b}{9} + \frac{4 b^{2}}{9}$.
14. Apakah $4 x^{2} + 18 x + 49$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
15. Apakah $16 m^{4} + 40 m n + 25 n^{2}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
16. Apakah $4 a^{2} + 12 a b - 9 b^{2}$ merupakan trinomial kuadrat sempurna dengan akar monomial? Jelaskan (jangan simpulkan tidak dapat difaktorkan secara umum).
17. Jelaskan mengapa bilangan 50 bukan kuadrat koefisien rasional, tetapi $50x^2$ adalah kuadrat monomial real.
18. Tuliskan bentuk rasional dan real dari $7p^2-28$ menggunakan GCF, bila mungkin.
19. Buktikan $A^2+B^2$ dengan $A,B$ peubah bebas tak mempunyai faktor linear real.
20. Berikan faktorisasi nyata yang membantah klaim universal bahwa semua jumlah dua kuadrat polinomial tidak terurai, misalnya $4z^4+1$.
21. Review: faktorkan $9(r+4)m-5(r+4)n$.
22. Review: kelompokkan $7ab+21ac-4db-12dc$.
23. Perhatikan $w^{12}-1$. Berhentilah setelah menerapkan selisih dua kuadrat berulang, lalu jelaskan mengapa belum bisa menyimpulkan semuanya tak teruraikan.
24. Apakah $\sqrt{x^2}=x$ pada semua real? Apakah $x$ basis formal bagi monomial $x^2$?

## 13. Pembahasan evaluasi (buka sesudah selesai)

1. $81 x^{2} - 121 y^{2}=\left(9 x + 11 y\right)\left(9 x - 11 y\right)$. Jadi $\left(9 x + 11 y\right)\left(9 x - 11 y\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
2. $200 a^{9} b - 392 a^{3} b^{5}=8 a^{3} b\left(25 a^{6} - 49 b^{4}\right)$ (GCF); $25 a^{6} - 49 b^{4}=\left(5 a^{3} + 7 b^{2}\right)\left(5 a^{3} - 7 b^{2}\right)$. Jadi $8 a^{3} b\left(5 a^{3} + 7 b^{2}\right)\left(5 a^{3} - 7 b^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
3. $u^{12} - v^{12}=\left(u^{6} + v^{6}\right)\left(u^{6} - v^{6}\right)$; $u^{6} - v^{6}=\left(u^{3} + v^{3}\right)\left(u^{3} - v^{3}\right)$. Jadi $\left(u^{6} + v^{6}\right)\left(u^{3} + v^{3}\right)\left(u^{3} - v^{3}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
4. $48 z^{8} - 3=3\left(16 z^{8} - 1\right)$ (GCF); $16 z^{8} - 1=\left(4 z^{4} + 1\right)\left(4 z^{4} - 1\right)$; $4 z^{4} - 1=\left(2 z^{2} + 1\right)\left(2 z^{2} - 1\right)$. Jadi $3\left(4 z^{4} + 1\right)\left(2 z^{2} + 1\right)\left(2 z^{2} - 1\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
5. $361 - m^{4}=\left(m^{2} + 19\right)\left(19 - m^{2}\right)$. Jadi $\left(m^{2} + 19\right)\left(19 - m^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
6. $- \frac{25 x^{2}}{48} + \frac{49 y^{2}}{12}=\frac{1}{48}\left(- 25 x^{2} + 196 y^{2}\right)$ (GCF); $- 25 x^{2} + 196 y^{2}=\left(5 x + 14 y\right)\left(- 5 x + 14 y\right)$. Jadi $\frac{1}{48}\left(5 x + 14 y\right)\left(- 5 x + 14 y\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
7. $- 54 p^{4} + 96 q^{4}=6\left(- 9 p^{4} + 16 q^{4}\right)$ (GCF); $- 9 p^{4} + 16 q^{4}=\left(3 p^{2} + 4 q^{2}\right)\left(- 3 p^{2} + 4 q^{2}\right)$. Jadi $6\left(3 p^{2} + 4 q^{2}\right)\left(- 3 p^{2} + 4 q^{2}\right)$. Hentikan selisih kuadrat pada faktor yang tidak memenuhi pola; ini bukan klaim ketakteruraian umum.
8. Akar monomial ujung $5 x$ dan $13$; suku tengah yang tepat $130 x$. Hasil $\left(5 x + 13\right)^2$.
9. Akar monomial ujung $9 a$ dan $2 b$; suku tengah yang tepat $- 36 a b$. Hasil $\left(9 a - 2 b\right)^2$.
10. $D=7 x^{3}$; sisa $4 x^{2} - 12 x + 9$. Akar monomial ujung $2 x$ dan $3$; suku tengah yang tepat $- 12 x$. Hasil $7 x^{3}\left(2 x - 3\right)^2$.
11. $D=-5$; sisa $49 m^{2} + 28 m n + 4 n^{2}$. Akar monomial ujung $7 m$ dan $2 n$; suku tengah yang tepat $28 m n$. Hasil $-5\left(7 m + 2 n\right)^2$.
12. Akar monomial ujung $3 u^{3}$ dan $7 v^{2}$; suku tengah yang tepat $42 u^{3} v^{2}$. Hasil $\left(3 u^{3} + 7 v^{2}\right)^2$.
13. $D=\frac{1}{36}$; sisa $25 a^{2} - 40 a b + 16 b^{2}$. Akar monomial ujung $5 a$ dan $4 b$; suku tengah yang tepat $- 40 a b$. Hasil $\frac{1}{36}\left(5 a - 4 b\right)^2$.
14. Ujung $2 x$ dan $7$ memerlukan tengah $\pm 28 x$; yang nyata $18 x$. Tidak memenuhi pola ini.
15. Ujung $4 m^{2}$ dan $5 n$ memerlukan tengah $\pm 40 m^{2} n$; yang nyata $40 m n$. Tidak memenuhi pola ini.
16. Salah satu ujung negatif; bukan kuadrat monomial real. Tidak memenuhi pola ini.
17. $50=25\cdot2$; pangkat prima 2 ganjil, sehingga bukan kuadrat rasional menurut bentuk pecahan sederhana. Dalam real $50x^2=(5\sqrt2\,x)^2$.
18. GCF 7, sisa $p^2-4$. Kedua kelas memberi $7(p+2)(p-2)$.
19. Nol polinomial itu hanya $(0,0)$, tetapi bentuk linear tak konstan nol pada suatu garis yang memuat titik selain asal. Bila menjadi faktor, polinomial awal nol pada garis tersebut; kontradiksi.
20. $4z^4+1=(2z^2+2z+1)(2z^2-2z+1)$. Ekspansi konjugat dari $(2z^2+1)^2-(2z)^2$.
21. $(r+4)(9m-5n)$.
22. $7a(b+3c)-4d(b+3c)=(7a-4d)(b+3c)$.
23. $(w^6+1)(w^3+1)(w^3-1)$; tidak ada selisih kuadrat monomial yang langsung terlihat. Namun $w^6+1=(w^2+1)(w^4-w^2+1)$, sehingga batas metode berbeda dari bukti ketakteruraian.
24. Tidak; akar utama $\sqrt{x^2}=|x|$. Ya, basis formal $x$ (juga $-x$) setelah dikuadratkan menghasilkan $x^2$.

## 14. Ringkasan dan arah berikutnya

- Monomial kuadrat formal memiliki koefisien yang merupakan kuadrat dalam kelas yang dipakai dan setiap pangkat genap. Basis tidak sama dengan akar utama sebagai fungsi tanda.
- Selisih dua kuadrat dibuktikan melalui distribusi: konjugat menghapus dua suku silang yang berlawanan. Temukan kedua basis dan urutan tanda terlebih dahulu.
- Keluarkan GCF, faktorkan pola, lalu periksa setiap faktor baru. Faktor luar tidak boleh hilang. Bedakan tuntas menurut metode dari tak teruraikan secara umum.
- Untuk trinomial kuadrat sempurna, uji suku ujung dan kesetaraan tengah dengan tepat `±2AB`, termasuk koefisien dan peubah. Negatif GCF terkadang mengungkap kuadrat; tidak membuat produk asli otomatis nonnegatif.
- Jumlah dua kuadrat tak teruraikan untuk dua peubah real bebas, tetapi substitusi polinomial tidak mewariskan klaim itu secara umum. GCF dan identitas lain tetap dapat memecah jumlah kuadrat.
- Semua bentuk telah diperiksa dengan ekspansi; contoh gagal melalui satu metode bukan bukti gagal seluruhnya.

**Jejak cakupan.** R2 §6.6.1–6.6.2: pengantar, definisi kuadrat, selisih, konjugat, batas klaim jumlah; §6.6.3–6.6.7: basis monomial, tinggi/multipeubah, GCF, tanda terbalik, selisih berulang dan aturan faktorisasi; §6.6.8–6.6.10: identitas kuadrat binomial, uji tengah tanpa menebak, bentuk positif/negatif, tinggi/multipeubah, tidak cocok dan GCF; §6.6.11–6.6.12: seluruh keluarga latihan dan dua review.

Kunci sumber 6.239 diperiksa visual karena pengulangan peubah pada faktor jumlah. Pendalaman kelas koefisien, bukti syarat perlu/cukup basis monomial, tanda akar utama, alasan berhenti, bukti ketakteruraian untuk peubah bebas dan contoh pembantah jumlah kuadrat adalah karya orisinal.

Seluruh soal orisinal: 118 latihan dan 24 evaluasi dengan 142 pembahasan terpisah; 601 pemeriksaan eksak simbolik (aritmetika koefisien Fraction dan vektor eksponen, perkalian formal, uji noncontoh, verifikasi ekspansi SymPy), 1.758 substitusi eksak pada produk antara, 45 pemeriksaan rumus narasi dan pembahasan manual. Bukti dan jawaban konseptual/domain ditinjau terpisah.

Berikutnya: Bab 3.2 D menuntaskan R2 §6.7 mulai hlm. 378 (trinomial koefisien utama satu, memilih pasangan jumlah/produk, GCF, tanda, multipeubah dan noncontoh). Lalu §6.8 serta E6. R2 §6.1 dan S6 belum ditutup sebelum keseluruhan paket benar-benar selesai.
