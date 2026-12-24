# Bab 3.1 C — Identitas binomial, selisih kuadrat dan domain persamaan

> **Tujuan:** mengetahui mengapa tiga identitas khusus berlaku, menghitung tanpa kehilangan suku tengah, memilih identitas yang tepat, membaca ekspansi dua arah, menjelaskan peran peubah bebas dan peubah bergantung, serta menentukan himpunan masukan yang membuat persamaan bermakna. Pada akhir bab, kamu harus dapat menolak suatu transformasi yang benar secara aljabar jika ia secara diam-diam mengganti domain masalah.

Prasyarat: [Bab 3.1 A](ch03-01-polynomials.md) untuk suku dan koefisien, [Bab 3.1 B](ch03-01b-polynomial-products.md) untuk distribusi ganda, [Bab 2.3 A](ch02-03-exponents.md) dan [2.3 B](ch02-03b-integer-powers.md) untuk basis, pangkat dan syarat pembagian, serta [Bab 1.3 A](ch01-03-equations.md) untuk identitas, solusi dan domain.

**Sumber utama:** R2 Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §4.7 hlm. 239–246 dan §4.8 hlm. 246–249 hingga heading §4.9. Seluruh contoh, latihan dan review dibaca; hlm. 243–248 diperiksa visual untuk pecahan, eksponen dan tiga latihan pelabelan. Semua uraian, perhitungan, pertanyaan, tabel dan perluasan di bawah disusun baru untuk Math-Machine. Lihat [register akademik](../../REFERENCES.md#r2).

## 1. Perhitungan yang panjang dan pola yang dapat dibuktikan

Kamu ingin menghitung $103^2$ tanpa kalkulator. Ada beberapa cara yang sah. Misalnya, lakukan $103\cdot103$ dengan perkalian bersusun. Cara lain: tulis $103=100+3$. Kamu sudah mengerti dari bab sebelumnya bahwa

```math
(100+3)(100+3)
=100\cdot100+100\cdot3+3\cdot100+3\cdot3.
```

Empat hasil kali ini bukan tebakan. Mereka muncul karena setiap suku dalam kurung pertama bertemu setiap suku dalam kurung kedua. Dua hasil kali di tengah bernilai sama, jadi kita dapat menggabungkannya. Hasilnya $10000+600+9=10609$.

Lalu muncul pertanyaan yang lebih menarik. Apakah cara ini hanya berlaku saat angka pertamanya 100 dan angka kedua 3? Tidak. Hukum distribusi tidak mensyaratkan bahwa kedua bilangan harus sebesar itu. Kita bisa membuktikan bentuk yang bekerja untuk **setiap** pasangan bilangan real. Setelah memiliki identitas, kita tidak perlu melakukan empat perkalian terpisah dari awal setiap kali pola yang sama muncul.

Mari pisahkan tiga klaim:

| Pernyataan | Cara membenarkan |
|---|---|
| $103^2=10609$ | Hitung tepat; satu kasus numerik. |
| $(u+v)^2=u^2+2uv+v^2$ untuk seluruh real $u,v$ | Bukti umum dari definisi pangkat dan distribusi. |
| Luas halaman persegi yang sisinya 103 m adalah $10609\,\mathrm{m}^2$ | Model geometri dengan asumsi bentuk persegi dan ukuran sisi tepat. |

Contoh pertama adalah fakta aritmetika khusus. Klaim kedua adalah teorema aljabar berbentuk identitas. Klaim ketiga menggunakan matematika untuk menerangkan keadaan yang dimodelkan; ketepatan ukuran riil merupakan persoalan tambahan yang berbeda.

### Kartu istilah: kuadrat, suku silang, selisih dan konjugat

- **Square** (kuadrat): dalam bahasa Inggris, *square* berasal melalui bahasa Anglo-Prancis dari suatu bentuk Latin Rakyat yang terkait dengan *quadrare*, membuat persegi. Kredit leksikal [H26](../../REFERENCES.md#h26). Secara aljabar $u^2:=u\cdot u$. Secara geometri, jika $u\geq0$ adalah panjang sisi, luas persegi bernilai $u^2$. $(-7)^2=49$ juga sah secara aljabar, walaupun panjang sisi fisik tidak boleh negatif. $2u$ bukan kuadrat $u$; ia menyatakan penjumlahan dua salinan.
- **Binomial** (binomial, bentuk dua suku): awalan *bi-* menyatakan dua, bagian *-nomial* berasal dari tradisi istilah yang dijelaskan dalam [H24](../../REFERENCES.md#h24). $x+17$ terdiri dari dua suku yang berbeda. $x+x$ pada bentuk baku hanya memiliki satu suku, $2x$. Identitas di bab ini berlaku untuk pasangan ekspresi apa pun, bahkan jika bentuk akhirnya tidak memiliki persis dua suku berbeda.
- **Suku silang** (*cross term*): kata Inggris *cross* ditelusuri melalui bahasa Norse atau Irlandia kuno ke Latin *crux*; perincian asal kata Inggris kuno tidak sepenuhnya pasti (H26). Di matematika, ini sebutan deskriptif bagi hasil perkalian antara dua bagian yang berbeda, bukan hasil penguadratan satu bagian dengan dirinya. Pada $(u+v)^2$, $uv$ dan $vu$ berasal dari pertemuan bagian berbeda di kedua faktor. Setelah digabung menjadi $2uv$, itu disebut suku silang gabungan. $u^2$ bukan suku silang tersebut.
- **Difference** (selisih): akar Latin *differentia* berhubungan dengan perbedaan, dari *differre*. Kredit H26. Di sini selisih terarah pertama dikurangi kedua ialah $u-v$; ia dapat negatif. Contoh $4-9=-5$; nilai mutlak $5$ merupakan jarak antara keduanya, bukan selisih terarah yang sama.
- **Conjugate** (konjugat): berasal dari Latin *conjugare* yang berhubungan dengan menggabungkan atau memasangkan. Kredit H26. Untuk bentuk khusus di sini, $u+v$ dipasangkan dengan $u-v$, yaitu bagian pertama sama, bagian kedua berganti tanda. $u+v$ dan $u-2v$ bukan pasangan konjugat dalam pengertian ini pada real umum $v$. Kata ini nanti juga dipakai untuk bilangan kompleks dan radikal, dengan definisi yang perlu dinyatakan sesuai konteks.
- **Identity** (identitas): nama untuk kesetaraan yang benar bagi setiap masukan di domain yang sedang dibicarakan. Kredit [H10](../../REFERENCES.md#h10). $3(u+7)=3u+21$ adalah identitas real. $3(u+7)=0$ bukan identitas real, hanya persamaan yang benar pada $u=-7$.

Etimologi memperjelas mengapa nama suatu konsep terasa masuk akal. Etimologi bukan bukti bahwa rumus benar. Bukti matematika dibangun dari definisi dan hukum operasi.

## 2. Kuadrat penjumlahan: mengapa suku tengah wajib ada?

Tetapkan $u,v\in\mathbb R$ sembarang. Karena pangkat dua berarti hasil kali dua faktor yang sama,

```math
\begin{aligned}
(u+v)^2
&=(u+v)(u+v) &&\text{definisi kuadrat}\\
&=u(u+v)+v(u+v) &&\text{distribusi}\\
&=u^2+uv+vu+v^2 &&\text{distribusi lagi}\\
&=u^2+uv+uv+v^2 &&\text{komutativitas perkalian real}\\
&=u^2+(1+1)uv+v^2 &&\text{distribusi balik}\\
&=u^2+2uv+v^2.
\end{aligned}
```

Tidak ada syarat $u$ atau $v$ harus positif. Suku silang bukan tambahan opsional dan angka 2 bukan berasal dari eksponen yang diturunkan menjadi koefisien. Angka 2 muncul karena ada **dua** hasil kali yang sama: $uv$ dan $vu$.

Untuk membayangkannya secara spasial, misalkan $u,v$ panjang positif. Bentuk persegi besar dengan sisi $u+v$, potong secara mendatar dan tegak pada jarak $u$ dari satu sudut. Empat daerahnya memiliki luas:

| Tinggi / lebar | $u$ | $v$ |
|---|---:|---:|
| $u$ | $u^2$ | $uv$ |
| $v$ | $vu$ | $v^2$ |

Jumlah luas seluruh bagian sama dengan luas persegi besar. Saat salah satu input negatif, gambar panjang tidak lagi menjadi model literal. Bukti distribusi di atas tetap benar. Karena itu jangan menggunakan gambar positif sebagai satu-satunya alasan untuk semua real.

### Contoh 1: konstanta positif

Ekspansi $(x+13)^2$:

1. Identifikasi $u=x$ dan $v=13$.
2. Kuadratkan bagian pertama menjadi $x^2$.
3. Hasil kali kedua bagian adalah $13x$, jadi dua kali hasil kali ialah $26x$.
4. Kuadratkan bagian kedua menjadi $169$.
5. Jumlahkan: $x^2+26x+169$.

Cek pada $x=-3$. Bentuk asal $10^2=100$. Bentuk baru $9-78+169=100$. Cek ini menemukan sejumlah kesalahan aritmetika, tetapi bukan bukti umum; bukti barusan adalah dasar identitas.

### Contoh 2: dua monomial dengan koefisien berbeda

```math
\begin{aligned}
(8p+3q)^2
&=(8p)^2+2(8p)(3q)+(3q)^2\\
&=64p^2+48pq+9q^2.
\end{aligned}
```

Saat menguadratkan $(8p)^2$, koefisien $8$ juga harus dikuadratkan. Saat menghitung suku silang, kalikan kedua koefisien dan kedua bagian variabel, lalu kalikan 2. $p$ dan $q$ dapat mengambil nilai yang sama atau berbeda; tidak ada langkah yang memerlukan ketaksamaan di antara keduanya.

### Noncontoh: kuadrat bukan distribusi terhadap jumlah

Seseorang menulis $(x+13)^2=x^2+169$. Untuk $x=1$, kiri bernilai $196$ dan kanan $170$. Kesalahan bukan pada penguadratan tiap bagian; kesalahan adalah melewatkan dua interaksi. Bentuk ini kebetulan benar pada $x=0$, tetapi satu kecocokan tidak menjadikannya identitas.

Secara lebih umum, kesetaraan $(u+v)^2=u^2+v^2$ berlaku tepat ketika $2uv=0$, yakni $u=0$ atau $v=0$ untuk bilangan real (hukum produk nol). Ia bukan aturan yang sah untuk semua pasangan.

**Kredit materi:** R2 §4.7.1–4.7.2, hlm. 239–240, dan latihan §4.7.4–4.7.6 hlm. 240–245. Pemisahan model luas dari bukti real dan analisis syarat kesetaraan yang keliru adalah perluasan orisinal.

## 3. Kuadrat selisih: mengapa suku terakhir tetap positif?

Lihat $(u-v)^2$ sebagai $(u+(-v))^2$. Kita sudah membuktikan kasus jumlah. Ganti bagian kedua dengan lawannya:

```math
\begin{aligned}
(u-v)^2
&=(u+(-v))^2\\
&=u^2+2u(-v)+(-v)^2\\
&=u^2-2uv+v^2.
\end{aligned}
```

Aturan tanda mengubah suku tengah. Bagian terakhir tetap **ditambahkan** karena $(-v)^2=v^2$. Untuk real $v\ne0$ nilai $v^2$ positif; jika $v=0$ nilainya nol. Kata “positif” tidak tepat bila digunakan untuk semua $v$ tanpa pengecualian. Demikian juga tanda tertulis $-2uv$ tidak menjamin nilai numeriknya negatif: jika $u=2$ dan $v=-3$, maka $-2uv=12$.

Kita dapat memeriksa bukti alternatif dengan menulis $(u-v)(u-v)$, melakukan empat hasil kali, dan menggabungkan dua suku silang yang masing-masing $-uv$. Mengetahui kedua cara adalah latihan penting: bila satu rumus terlupa, distribusi selalu dapat memulihkannya.

### Contoh 3: koefisien pecahan dan dua peubah

```math
\begin{aligned}
\left(\frac{2}{9}r-4s\right)^2
&=\left(\frac{2}{9}r\right)^2-2\left(\frac{2}{9}r\right)(4s)+(4s)^2\\
&=\frac{4}{81}r^2-\frac{16}{9}rs+16s^2.
\end{aligned}
```

Sisi kanan tidak berisi $r^2/9$; pembilang dan penyebut koefisien harus dikuadratkan. Koefisien suku tengah dihitung dari $2\cdot (2/9)\cdot4=16/9$. Penyebut 9 dan 81 adalah bilangan tidak nol, sehingga tidak muncul larangan pada $r$ atau $s$.

### Contoh 4: desimal sebagai nilai tepat

```math
(w-0{,}07)^2=w^2-0{,}14w+0{,}0049.
```

Mengapa $0{,}0049$? Karena $0{,}07=7/100$, maka kuadratnya $49/10000$. Jangan menyamakan jumlah digit setelah koma dengan jumlah digit yang harus dipertahankan dari input hasil pengukuran; di sini angka desimal didefinisikan sebagai bilangan tepat.

### Contoh 5: tanda di luar dan tanda di dalam

Bandingkan dua ekspresi:

```math
\begin{aligned}
-(4z-3)^2&=-16z^2+24z-9,\\
(-4z+3)^2&=16z^2-24z+9.
\end{aligned}
```

Pada baris pertama, tanda luar mengalikan seluruh kuadrat dengan $-1$. Pada baris kedua, isi kurung adalah lawan dari $4z-3$, sehingga penguadratan menghapus tanda lawan itu. Dengan $z=0$, baris pertama bernilai $-9$, baris kedua $9$. Keduanya tidak sama.

### Pelabelan untuk membaca ekspansi

Kamu perlu dapat menelusuri asal setiap suku, bukan sekadar menebak tanda setelah melihat jawaban. Coba gunakan model berikut:

| Ekspresi | Bagian pertama | Interaksi kedua bagian | Bagian kedua |
|---|---|---|---|
| $(p+17q)^2$ | $p^2$ | $2(p)(17q)=34pq$ | $(17q)^2=289q^2$ |
| $(8m-5n)^2$ | $64m^2$ | $2(8m)(-5n)=-80mn$ | $(-5n)^2=25n^2$ |

Pada baris kedua, bagian kedua yang bertanda adalah $-5n$. Jika kamu memilih memakai notasi $u-v$ dengan $v=5n$, tanda minus sudah tertulis di depan $2uv$. Jangan memasukkan negatif dua kali.

**Kredit:** R2 §4.7.2 dan contoh/latihan hlm. 240–245, termasuk latihan pelabelan hlm. 245. Tabel ini merupakan bentuk pelabelan baru, tidak menyalin ilustrasi sumber.

## 4. Hasil kali jumlah dan selisih: dua interaksi saling meniadakan

Identitas ketiga berbeda walaupun tampilannya menyerupai dua bentuk di atas.

```math
\begin{aligned}
(u+v)(u-v)
&=u(u-v)+v(u-v)\\
&=u^2-uv+vu-v^2\\
&=u^2-uv+uv-v^2\\
&=u^2-v^2.
\end{aligned}
```

Kita tidak menghapus suku tengah secara sewenang-wenang. Dua suku itu memiliki besar yang sama dan tanda berlawanan karena faktor kanan berbeda tanda pada bagian kedua. Jumlahnya nol menurut definisi invers aditif.

Bedanya dengan kuadrat selisih:

- $(u-v)(u-v)$ memiliki dua kontribusi silang $-uv$ dan $-vu$. Mereka **ditambahkan**, menghasilkan $-2uv$.
- $(u+v)(u-v)$ memiliki $-uv$ dan $+vu$. Mereka **meniadakan**, menghasilkan nol.

Pada bilangan real, urutan faktor boleh dibalik: $(u-v)(u+v)=u^2-v^2$. Tetapi pertukaran posisi bagian dalam **kedua** binomial bukan hal yang sama. $(v+u)(v-u)=v^2-u^2$, yaitu lawan dari hasil sebelumnya.

### Contoh 6: koefisien dan pangkat di kedua bagian

```math
(3h^2-11k)(3h^2+11k)=(3h^2)^2-(11k)^2=9h^4-121k^2.
```

Di sini $u=3h^2$ dan $v=11k$. Pangkat luar 2 mengalikan pangkat $h$ yang semula 2, maka diperoleh $h^4$. Jadi aturan ini tidak hanya berlaku ketika bagian berbentuk $x$ dan suatu konstanta.

### Contoh 7: berhitung dengan pasangan dekat

$207\cdot193$ dapat ditulis sebagai $(200+7)(200-7)$. Maka

```math
207\cdot193=200^2-7^2=40000-49=39951.
```

Cek dengan $207(200-7)=41400-1449=39951$. Dua prosedur memberi hasil yang sama. Nilai praktis identitas ini adalah mengenali pasangan yang berjarak sama dari sebuah pusat.

### Contoh 8: mengenali bentuk sebelum menghitung

Apakah $(p+18)(p-15)$ merupakan konjugat? Tidak: bagian kedua $18$ tidak sama dengan $15$. Distribusi menghasilkan $p^2+3p-270$. Suku silang tidak hilang. Memaksa pola $p^2-18\cdot15$ akan kehilangan $3p$.

Bagaimana dengan $(5+u)(u-5)$? Komutativitas penjumlahan membuat faktor kiri sama dengan $(u+5)$, sehingga memang dapat dipakai pola $u^2-25$.

**Kredit:** R2 §4.7.3–4.7.7, hlm. 240–246; contoh dengan pangkat lebih tinggi, pusat bilangan dan pengujian kecocokan adalah elaborasi baru.

## 5. Memilih pola, memperiksa balik dan membaca dua arah

Ketiga identitas berikut adalah hasil deduksi dari hukum operasi bilangan real.

| Struktur faktor | Ekspansi | Cara mengenali |
|---|---|---|
| $(u+v)(u+v)$ | $u^2+2uv+v^2$ | dua faktor sama, tanda tambah |
| $(u-v)(u-v)$ | $u^2-2uv+v^2$ | dua faktor sama, tanda kurang |
| $(u+v)(u-v)$ | $u^2-v^2$ | pasangan pertama sama, bagian kedua berlawanan |
| $(u+r)(u+s)$ | $u^2+(r+s)u+rs$ | bentuk umum; bukan identitas khusus kecuali kondisi cocok |

Dalam ekspresi umum baris terakhir, bila $r,s$ real dan bebas dari $u$, koefisien suku tengah ialah $r+s$. Kondisi tepat untuk hilangnya suku tengah sebagai polinomial dalam $u$ adalah $r+s=0$. Ini menjelaskan mengapa pasangan konjugat merupakan kasus khusus distribusi. Jika $u$ mempunyai nilai tertentu, suku $(r+s)u$ bisa kebetulan nol pada $u=0$, meskipun koefisiennya tidak nol.

Tidak perlu menghafal ketiganya sebagai tiga aturan tanpa hubungan. Gunakan alur:

1. Tentukan seluruh bagian $u$ dan $v$ beserta tanda dan pangkatnya.
2. Pastikan bentuk faktor benar-benar cocok.
3. Tulis bentuk rumus terlebih dahulu tanpa menghitung.
4. Kuadratkan tiap bagian dan hitung suku silang bila ada.
5. Gabungkan hanya suku yang sejenis; jika bagian memuat suku tambahan, gunakan distribusi.
6. Periksa derajat, tanda dan bila perlu substitusi angka yang membuat semua bagian relevan.

Identitas juga boleh dibaca dari kanan ke kiri:

```math
25u^2-40u+16=(5u-4)^2,
\qquad
49a^2-81b^2=(7a-9b)(7a+9b).
```

Salah satu alasan mengetahui arah ini adalah memperoleh faktorisasi: menulis bentuk jumlah sebagai hasil kali. Rute berikutnya akan mempelajari faktorisasi secara sistematis; di sini kita hanya mengenali pola yang telah kita buktikan. Untuk ekspresi $25u^2-30u+16$, tidak cukup melihat dua suku luar adalah kuadrat. Suku tengah yang wajib muncul dari pasangan $5u$ dan $4$ adalah $\pm40u$, bukan $-30u$.

### Pengembangan: menentukan koefisien yang hilang

Jika $p\in\mathbb R$ dan $(2x+p)^2=4x^2-28x+49$ sebagai identitas dalam $x$, maka ekspansi memberi $4x^2+4px+p^2$. Koefisien suku tengah menuntut $4p=-28$, sehingga $p=-7$. Cek konstanta: $p^2=49$ benar, maka solusi $p=-7$.

Kata *sebagai identitas* menentukan tuntutan logisnya. Jika persamaan hanya diminta benar pada satu nilai $x$, menyamakan koefisien belum tentu sah. Misalnya $(2x+7)^2=4x^2-28x+49$ benar saat $x=0$ tetapi bukan identitas.

### Pengembangan: dua ekspresi kuadrat dan tanda

Dari dua identitas pertama,

```math
\begin{aligned}
(u+v)^2-(u-v)^2&=4uv,\\
(u+v)^2+(u-v)^2&=2u^2+2v^2.
\end{aligned}
```

Baris pertama menyisakan suku silang; baris kedua justru menghapusnya. Tambah atau kurangi kurung dengan hati-hati. Identitas kedua kelak berguna dalam geometri vektor. Kita tidak memerlukan teori vektor untuk membuktikannya sekarang.

### Pengembangan: kesalahan yang mengubah himpunan masukan

Secara aljabar,

```math
\left(\frac{1}{t}+3\right)\left(\frac{1}{t}-3\right)=\frac{1}{t^2}-9
\quad(t\ne0).
```

Kedua ekspresi mempunyai domain real yang mengecualikan nol. Lebih halus lagi, $(t+3t^{-1})(t-3t^{-1})$ tidak dapat dinilai di nol, walaupun bentuk lain yang diperoleh melalui beberapa manipulasi mungkin tidak memperlihatkan larangan dengan jelas. Inilah jembatan ke persoalan kedua bab: sebelum menerapkan rumus, pahami kapan operandnya memiliki nilai.

## 6. Peubah yang bebas dan peubah yang ditentukan

Pertimbangkan ongkos pengisian suatu alat dengan biaya tetap 12 satuan uang dan biaya 4 satuan per jam. Tuliskan

```math
C=12+4h.
```

Bila pengguna boleh memilih waktu $h$, setelah pemilihan itu ongkos $C$ ditentukan oleh rumus. Kita menamai $h$ sebagai **peubah bebas** (*independent variable*), dan $C$ sebagai **peubah bergantung** (*dependent variable*). Nilai $h$ tidak perlu dihitung dari $C$ untuk model ini, sedangkan nilai $C$ tidak bebas untuk dipilih setelah $h$ sudah ditentukan.

- Jika $h=0$, $C=12$.
- Jika $h=3$, $C=24$.
- Jika $h=5/2$, $C=22$.

Angka 12 dan 4 adalah konstanta pada model yang sedang dibicarakan. Ini tidak berarti harga awal dan tarif tidak dapat berubah di dunia nyata. Jika toko membuat tarif lain, model perlu diperbarui. Kita tidak dapat menentukan peran peubah hanya dengan melihat bentuk hurufnya.

Misalkan sekarang pembeli memiliki batas ongkos dan ingin mengetahui lama penggunaan, dengan rumus yang disusun kembali secara sah (4 tidak nol):

```math
h=\frac{C-12}{4}.
```

Dalam tugas kedua, $C$ menjadi masukan yang dipilih dan $h$ adalah keluaran yang ditentukan, dengan $C\geq12$ agar waktu tidak negatif. Hubungan matematisnya sama, tetapi arah **penugasan** berubah. Peran bebas/bergantung relatif terhadap cara persamaan dipakai.

### Kartu istilah: independent, dependent, domain

- **Dependent** berasal dari *depend*, melalui bahasa Prancis dengan akar Latin *dependēre*, yang secara historis berkaitan dengan menggantung dari sesuatu atau bergantung pada sesuatu. **Independent** menggunakan negasi awalan *in-* terhadap *dependent*. Keduanya di sini menjelaskan peran suatu masukan/keluaran, bukan sifat pribadi. Kredit [H26](../../REFERENCES.md#h26). Pada $r=7s+1$ dengan $s$ dipilih, $r$ adalah peubah bergantung; menyebut $r$ bergantung pada huruf $s$ tanpa persamaan atau aturan yang menghubungkan keduanya bukan definisi matematis.
- **Domain** berasal melalui bahasa Anglo-Prancis dari Latin *dominium* (kekuasaan atau kepemilikan) yang terkait dengan *dominus*; H10 mendaftarkan sumber leksikalnya. Secara matematis, domain masukan adalah himpunan input yang diizinkan dan menghasilkan evaluasi bermakna untuk aturan yang diberikan. Contoh $\mathbb R\setminus\{6\}$ adalah domain alami bagi $3/(s-6)$ pada real, tetapi $\mathbb R$ bukan domain alami ekspresi itu. Domain bukan sekadar daftar hasil akhir.
- **Evaluasi numerik** (*numerical evaluation*): menentukan nilai ekspresi dengan mengganti simbol menggunakan nilai yang diizinkan lalu menjalankan operasi. Istilah *substitute* dijelaskan di H10. Evaluasi $p^2-1$ pada $p=4$ menghasilkan 15. Mengubah $p^2-1$ menjadi $(p-1)(p+1)$ adalah faktorisasi, bukan evaluasi pada satu input.

### Lebih dari satu peubah bebas

Diberikan $V=3pq^2$, dan kita bebas memilih real $p,q$. Sekarang pasangan $(p,q)$ menjadi masukan; $V$ ditentukan. Jika $p=2,q=-3$, hasil $3\cdot 2\cdot9=54$. Jika hanya $p=2$ diberi, $V$ pada umumnya belum diketahui.

Namun jika pernyataan berasal dari model volume dengan $p,q$ berupa panjang, ada syarat tambahan $p,q\geq0$. Nilai 54 tadi sah sebagai evaluasi aljabar, tetapi pasangan $(2,-3)$ tidak sah sebagai masukan ukuran panjang nyata dalam model itu.

Peubah bebas dalam bab ini bukan berarti bebas dari setiap syarat, dan bukan istilah “peubah bebas” dalam logika kuantor pada Bab 1.4: keduanya menggunakan bahasa yang mirip tetapi menekankan gagasan berbeda. Di sini maksudnya kita memilih masukan **di antara nilai yang diizinkan** dan aturan menentukan keluaran. Di logika, bebas berarti suatu kemunculan peubah tidak berada dalam cakupan pengikatan kuantor.

### Hubungan yang tidak menetapkan satu keluaran

Persamaan $y^2=x$ memiliki dua nilai $y$ untuk $x>0$, yakni $\sqrt{x}$ dan $-\sqrt{x}$. Jika kita hanya mengatakan $x$ adalah masukan, persamaan itu belum menentukan satu nilai keluaran secara unik. Jika secara tambahan $y\geq0$, ketentuannya menjadi $y=\sqrt{x}$ (dengan $x\geq0$).

Jangan menyimpulkan bahwa ruas kiri selalu satu nilai bergantung hanya karena ada tanda sama dengan. Definisi fungsi dibahas lebih formal pada fondasi pemetaan Basic Math, lalu diperdalam di domain Precalculus.

**Kredit:** R2 §4.8.1–4.8.2, hlm. 246. Pergantian arah pemakaian, pembedaan makna logika, model dua masukan dan kasus keluaran tak unik dikembangkan orisinal.

## 7. Domain persamaan: apa yang boleh diganti dengan bilangan?

Sumber R2 memperkenalkan domain persamaan melalui nilai yang dapat menggantikan peubah bebas dan membuat hasil evaluasi bermakna. Dalam bab ini kita membatasi pembicaraan pada bilangan real, kecuali disebut lain.

Ada dua pertanyaan:

1. **Apakah ekspresi dapat dihitung menurut aturan matematika real?** Misalnya pembagian dengan nol tidak terdefinisi.
2. **Apakah input tersebut sah untuk konteks model?** Misalnya waktu sejak mulai suatu perjalanan tidak negatif, atau jumlah unit barang adalah bilangan cacah.

Sebut domain alami real suatu ekspresi sebagai semua real yang membuat setiap operasi dalam ekspresi asal terdefinisi. Jika konteks hanya membolehkan masukan dalam himpunan $M$, domain yang kita gunakan menjadi irisan $D_{\text{alami}}\cap M$. Irisan berarti anggota yang memenuhi kedua syarat sekaligus (Bab 1.4).

### Contoh 9: polinomial tanpa penyebut peubah

Untuk $q=7x^3-8x^2+3$, setiap real $x$ boleh dimasukkan. Pangkat di sini hanya bilangan bulat positif, operasi jumlah/selisih/produk real tertutup. Domain alami adalah $\mathbb R$. Berbeda dengan akar kuadrat atau pembagian yang melibatkan peubah, tidak ada syarat tambahan hanya untuk membuat polinomial ini terdefinisi.

Untuk $b=(9a-4)/23$, penyebutnya bilangan tetap 23, bukan ekspresi yang dapat menjadi nol bagi suatu $a$. Domain tetap $\mathbb R$. Jangan menganggap semua tanda pecahan selalu menghasilkan pengecualian.

### Contoh 10: peubah di penyebut

```math
k=\frac{5}{t+12}.
```

Syarat: $t+12\ne0$. Menyelesaikan persamaan pengecualian, $t+12=0\iff t=-12$. Jadi

```math
D=\mathbb R\setminus\{-12\}
=(-\infty,-12)\cup(-12,\infty).
```

Arti tanda $\setminus$ adalah membuang anggota himpunan di kanan. Dalam interval, kurung melengkung pada $-12$ menunjukkan titik itu tidak disertakan; simbol tak hingga bukan angka real masukan, jadi juga tidak memiliki kurung siku.

Nilai seperti $t=-13$ memberi penyebut $-1$, yang tidak nol dan tidak dilarang hanya karena negatif. Nilai $t=-12$ menghasilkan pembagian nol dan tidak mempunyai nilai real. $5/0$ bukan nol dan bukan bilangan real tak hingga.

### Contoh 11: pembilang nol berbeda dari penyebut nol

Untuk $r=(z-7)/(z+2)$, pengecualian adalah $z=-2$. Nilai $z=7$ diperbolehkan dan menghasilkan $0/9=0$. Jangan melarang nilai yang membuat pembilang nol. Nol pembilang justru dapat merupakan akar ekspresi, yakni masukan yang menghasilkan nilai nol, selama penyebut tidak nol.

### Contoh 12: domain diwariskan dari ekspresi asal

```math
F(t)=\frac{(t+4)(t-7)}{t+4}.
```

Penyebut tidak boleh nol, sehingga $t\ne-4$. Pada domain tersebut, pencoretan faktor $t+4$ menghasilkan $F(t)=t-7$. Ekspresi berdiri sendiri $t-7$ memiliki domain alami $\mathbb R$, tetapi representasi tersebut **tidak boleh** memperluas domain aturan awal $F$. Pada $t=-4$, ekspresi asli adalah $0/0$; ia tidak terdefinisi. Bahkan pembilang nol tidak dapat “menyelamatkan” penyebut nol.

Kita dapat membuat aturan baru $G(t)=t-7$ yang berlaku pada semua real. Aturan baru tersebut sama dengan $F$ di setiap anggota domain $F$, tetapi berbeda karena $G$ menerima satu masukan tambahan. Ini penting nanti ketika membahas limit dan persamaan rasional.

### Contoh 13: batas karena model

Anggap pesanan percetakan mengenakan biaya $B=35n+180$, dengan $n$ jumlah lembar yang dipesan (nol lembar diperbolehkan dalam model tarif). Secara aljabar rumus berlaku pada semua real, tetapi model fisiknya menggunakan $n\in\{0,1,2,\ldots\}$. Tidak ada setengah lembar dalam cara pemesanan yang telah ditetapkan. Jika toko melarang pesanan nol, domain model menjadi $\{1,2,\ldots\}$.

Model lain: benda mulai jatuh saat $t=0$; jarak terukur diasumsikan $d=4{,}8t^2$ meter dalam sebuah model selama 6 detik. Domain alami ekspresi adalah real; domain konteks adalah $[0,6]$. Nilai $t=-3$ menghasilkan bilangan real $43{,}2$, tetapi bukan waktu sejak benda mulai jatuh. Nilai $t=7$ berada di luar jendela pengamatan. Kita juga tidak berhak menyatakan rumus menyamai gerak setiap benda nyata: itu asumsi model khusus, bukan hukum yang kita buktikan dari aljabar.

### Contoh 14: gabungan syarat

Misalkan $W=18/(a-9)$ dipakai untuk besaran model dengan $0\leq a\leq20$. Domain alami mengecualikan 9, sementara domain konteks membatasi interval. Hasil:

```math
D=[0,9)\cup(9,20].
```

Jika keluaran $W$ juga disyaratkan tidak negatif, maka syarat baru mengharuskan $a>9$ karena pembilang positif, sehingga domain model yang diperbarui ialah $(9,20]$. Nyatakan syarat keluaran tersebut terlebih dahulu jika ingin menerapkannya; jangan mengarang batas yang tidak diberikan.

### Pengembangan: beberapa penyebut dan akar

Untuk $(u+2)/(u-5)+1/(u+6)$, kedua penyebut harus bukan nol. Jadi $u\ne5$ **dan** $u\ne-6$. Domain adalah $\mathbb R\setminus\{-6,5\}$. Bahkan jika setelah penjumlahan ada faktor yang hilang, syarat asal tetap dicatat.

Untuk $z=\sqrt{s-4}$ dalam real, isi akar harus tidak negatif, jadi $s\geq4$. Untuk $z=1/\sqrt{s-4}$, syarat menjadi $s>4$: akar harus terdefinisi dan penyebut tidak nol. Ini pengantar berdasarkan akar utama di Bab 2.3 D; teori radikal lengkap masih di Bab 3.3–3.4.

**Kredit:** R2 §4.8.3–4.8.7, hlm. 246–249 (hingga awal §4.9). Kategori asli sumber meliputi polinomial, penyebut tetap/bergantung pada peubah, dan pembatasan waktu dalam model. Pemisahan domain alami dan konteks, contoh pembatalan, irisan syarat dan akar adalah perluasan orisinal.

## 8. Epistemologi, kesalahan umum dan pemeriksaan

Tiga identitas membenarkan substitusi ekspresi dengan bentuk ekuivalen, bukan pemberian izin untuk mengevaluasi masukan yang sebelumnya dilarang. Sebuah identitas dengan ekspresi pecahan berlaku pada irisan domain semua ekspresi yang digunakan. Bila domain lebih luas di salah satu bentuk, kesetaraan hanya diklaim pada domain yang disepakati.

| Kesalahan | Cara menyadari |
|---|---|
| $(u-v)^2=u^2-v^2$ | Uji $u=v=2$: kiri nol dan kanan nol kebetulan cocok. Uji $u=5,v=2$: kiri 9, kanan 21. Distribusi memberi $u^2-2uv+v^2$. |
| $(u+v)(u-v)=u^2+v^2$ | Suku silang memang hilang, tetapi kontribusi terakhir $v(-v)=-v^2$. |
| Menguadratkan peubah tetapi tidak koefisien | $(6w)^2=(6w)(6w)=36w^2$, bukan $6w^2$. |
| Menganggap suku yang tertulis memakai tanda minus pasti negatif | $-2uv$ positif bila tanda $u,v$ berlawanan. |
| Memakai identitas konjugat untuk $(u+4)(u-7)$ | Bagian kedua berbeda besar; suku tengah tidak selalu hilang. |
| Menyebut semua huruf di ruas kanan selalu bebas | Peran ditetapkan oleh pilihan input dan batas model, bukan posisi notasi. |
| Melarang semua pembilang yang menjadi nol | Yang dilarang pada pembagian real adalah penyebut nol. |
| Membuang batas setelah pencoretan faktor | Evaluasi harus sah pada ekspresi asal. |
| Menganggap suatu formula pasti menggambarkan dunia nyata | Model memerlukan asumsi atau data; validitas aljabar tidak membuktikan kecocokan empiris. |

Pada penguasaan akhir, coba jelaskan bukti tanpa melihat rumus. Jika lupa tanda, lakukan distribusi, lalu periksa dengan substitusi yang tidak kebetulan membuat suku tengah hilang. Jika salah karena batas domain, kembali ke bentuk asal dan daftar semua operasi yang mensyaratkan sesuatu.

## 9. Latihan bertingkat

Lakukan semua soal A–G dengan rumus yang sudah dibuktikan. Untuk pecahan gunakan nilai tepat; untuk soal pembuktian tunjukkan hukum dan syarat. Kunci ada setelah seluruh kelompok soal.

### A. Kuadrat binomial satu peubah

Tentukan tiga kontribusi sebelum menggabungkan suku. Tulis jawaban dalam bentuk ekspansi.

1. Ekspansikan $(x+11)^2$.

2. Ekspansikan $(a-14)^2$.

3. Ekspansikan $(b+16)^2$.

4. Ekspansikan $(p-19)^2$.

5. Ekspansikan $(m+23)^2$.

6. Ekspansikan $(q-26)^2$.

7. Ekspansikan $(w+31)^2$.

8. Ekspansikan $(z-37)^2$.

9. Ekspansikan $(x+48)^2$.

10. Ekspansikan $(a-57)^2$.

11. Ekspansikan $(5b+11)^2$.

12. Ekspansikan $(6p-13)^2$.

13. Ekspansikan $(8m+9)^2$.

14. Ekspansikan $(7q-12)^2$.

15. Ekspansikan $(9w+14)^2$.

16. Ekspansikan $(11z-7)^2$.

### B. Dua peubah, pangkat lebih tinggi

Koefisien merupakan bagian basis yang harus dikuadratkan. Dua peubah tidak dianggap sama kecuali diberi nilai sama.

17. Ekspansikan $(4x+9y)^2$.

18. Ekspansikan $(11a-6b)^2$.

19. Ekspansikan $(13u+4v)^2$.

20. Ekspansikan $(7r-9s)^2$.

21. Ekspansikan $(2h^{2}+3k)^2$.

22. Ekspansikan $(5p^{3}-7q^{2})^2$.

23. Ekspansikan $(9a^{2}+11b^{2})^2$.

24. Ekspansikan $(8m-3n^{3})^2$.

25. Ekspansikan $(6y^{4}+5z^{2})^2$.

26. Ekspansikan $(3r-17t^{2})^2$.

27. Ekspansikan $(x^{2}+x)^2$.

28. Ekspansikan $(4x^{2}-7x)^2$.

### C. Koefisien rasional (pecahan dan desimal)

Jawaban boleh dalam bentuk rasional tepat. Saat menguadratkan desimal, boleh mengubahnya dahulu menjadi pecahan.

29. Ekspansikan $(x+\frac{3}{5})^2$.

30. Ekspansikan $(m-\frac{7}{9})^2$.

31. Ekspansikan $(t+\frac{5}{8})^2$.

32. Ekspansikan $(z-\frac{11}{12})^2$.

33. Ekspansikan $(\frac{4}{7}a+\frac{2}{11}b)^2$.

34. Ekspansikan $(\frac{3}{8}p-\frac{5}{6}q)^2$.

35. Ekspansikan $(\frac{7}{3}h+\frac{5}{12})^2$.

36. Ekspansikan $(\frac{2}{5}k-\frac{13}{9})^2$.

37. Ekspansikan $(x+2{,}4)^2$.

38. Ekspansikan $(a-0{,}17)^2$.

39. Ekspansikan $(y+6{,}03)^2$.

40. Ekspansikan $(z-1{,}009)^2$.

41. Ekspansikan $(0{,}3u+1{,}6v)^2$.

42. Ekspansikan $(0{,}4w-0{,}09y)^2$.

43. Ekspansikan $(a+0{,}025)^2$.

44. Ekspansikan $(2{,}05r-0{,}125s)^2$.

### D. Hasil kali konjugat

Periksa bahwa susunan kedua bagian sama kecuali tanda bagian kedua; beberapa soal sengaja membalik urutan faktor.

45. Ekspansikan $(a-13)(a+13)$.

46. Ekspansikan $(p+16)(p-16)$.

47. Ekspansikan $(t-21)(t+21)$.

48. Ekspansikan $(z+25)(z-25)$.

49. Ekspansikan $(s-37)(s+37)$.

50. Ekspansikan $(h+42)(h-42)$.

51. Ekspansikan $(4x-9)(4x+9)$.

52. Ekspansikan $(7a+11)(7a-11)$.

53. Ekspansikan $(8m-5n)(8m+5n)$.

54. Ekspansikan $(3p+13q)(3p-13q)$.

55. Ekspansikan $(4h^{2}-5k)(4h^{2}+5k)$.

56. Ekspansikan $(11r^{3}+2s^{2})(11r^{3}-2s^{2})$.

57. Ekspansikan $(w-\frac{4}{5})(w+\frac{4}{5})$.

58. Ekspansikan $(u+\frac{5}{11})(u-\frac{5}{11})$.

59. Ekspansikan $(3v-\frac{7}{10})(3v+\frac{7}{10})$.

60. Ekspansikan $(\frac{2}{7}a+\frac{3}{4}b)(\frac{2}{7}a-\frac{3}{4}b)$.

61. Ekspansikan $(0{,}8m-2{,}3)(0{,}8m+2{,}3)$.

62. Ekspansikan $(1{,}5p+0{,}06q)(1{,}5p-0{,}06q)$.

### E. Pola, pembuktian dan pelabelan

Di sini skor ditentukan oleh alasan, bukan hanya bentuk akhir.

63. Ekspansikan $(u+v)^2$ dengan empat hasil kali terpisah dan sebutkan hukum yang membuat dua hasil kali silang dapat digabung.

64. Buktikan $(u-v)^2=u^2-2uv+v^2$ tanpa menggunakan identitas kuadrat jumlah yang sudah jadi.

65. Buktikan bahwa hasil kali $(u-v)(u+v)$ hanya menyisakan dua kuadrat.

66. Pada $(9r+2s)^2$, beri label: kuadrat bagian pertama, kontribusi silang gabungan, kuadrat bagian kedua.

67. Pada $(12u-5v)^2$, beri label ketiga kontribusi beserta tanda aljabarnya.

68. Pada $(15a-8b)(15a+8b)$, beri label kuadrat pertama, dua suku yang saling meniadakan, dan kuadrat yang dikurangkan.

69. Salah atau benar sebagai identitas: $(3x+4)^2=9x^2+16$. Berikan contoh penyangkal dan koreksi.

70. Salah atau benar sebagai identitas: $(x-14)^2=x^2-196$. Berikan satu penyangkal.

71. Identifikasi apakah $(7+q)(q-7)$ dapat memakai rumus konjugat.

72. Ekspansikan $(m+13)(m-6)$; mengapa tidak sah menghilangkan suku tengah?

73. Gunakan identitas untuk menghitung $298^2$.

74. Gunakan pasangan konjugat untuk menghitung $84\cdot76$.

75. Tentukan $c$ agar $(3x+c)^2=9x^2+54x+81$ menjadi identitas dalam $x$.

76. Apakah $4y^2+10y+9$ sama dengan $(2y+3)^2$? Jelaskan.

77. Tuliskan $16x^2-72x+81$ sebagai kuadrat satu binomial.

78. Tuliskan $121p^2-25q^4$ sebagai hasil kali dua binomial.

79. Hitung ekspansi $-(2x-5)^2$.

80. Sederhanakan $(3x+7)^2+(3x-7)^2$ menggunakan dua identitas.

81. Untuk pasangan real mana $(a+b)^2=a^2+b^2$ berlaku?

82. Tentukan tanda numerik $-2ab$ saat $a=-4,b=6$, dan jelaskan mengapa berbeda dengan tanda tertulis.

### F. Domain alami dan peran peubah

Untuk soal satu masukan, anggap peubah di ruas kanan adalah peubah bebas, kecuali peran lain disebutkan. Semua nilai dalam real, kecuali ditentukan lain. Selalu tulis alasan larangan.

83. Tentukan domain $C=13x-28$.

84. Tentukan domain $r=14-3t$.

85. Tentukan domain $s=7p^2-5p+11$.

86. Tentukan domain $w=6a^3+19$.

87. Tentukan domain $g=-9q$.

88. Tentukan domain $v=17h$.

89. Tentukan domain $b=\frac{3r+8}{25}$.

90. Tentukan domain $z=\frac{7}{m}$.

91. Tentukan domain $u=\frac{-11}{p}$.

92. Tentukan domain $s=\frac{t+9}{t}$.

93. Tentukan domain $h=\frac{6q}{q-13}$.

94. Tentukan domain $t=\frac{12}{u+8}$.

95. Tentukan domain $p=\frac{7m^2}{m-15}$.

96. Tentukan domain $x=\frac{4}{d+11}$.

97. Tentukan domain $r=\frac{5w-6}{w+9}$.

98. Tentukan domain $y=\frac{(p-8)(p+3)}{p-8}$.

99. Tentukan domain $g=\frac{1}{t+5}+\frac{2}{t-14}$.

100. Tentukan domain $z=\frac{4}{(v-11)^2}$.

101. Pada $P=17r-5$ dengan $r$ dipilih, sebutkan peubah bebas, bergantung dan konstanta.

102. Pada $Q=-6a^2b$ dengan $a,b$ dipilih bebas sebagai real, tentukan masukan dan keluaran. Evaluasi pada $a=2,b=-3$.

103. Pada $r=19z+8$ jika $r$ dipilih dan $z$ dihitung, tuliskan bentuk $z$.

104. Apakah $y^2=h$ menentukan tepat satu $y$ untuk seluruh $h>0$?

105. Untuk $d=26t$ dengan $t$ waktu sejak mulai perjalanan tanpa batas atas dinyatakan, berikan domain fisik dan domain alami.

106. Untuk $m=4{,}6t^2$ yang memodelkan jarak jatuh dari permulaan hingga 4 detik, tentukan domain konteks.

107. Ongkos $C=27n+85$ untuk jumlah buku $n$ yang dipesan minimal 1. Maksimal 80 buku; berikan domain.

108. Jika $0\leq s\leq16$ merupakan syarat model dengan $Q=5/(s-12)$, berikan domain gabungan.

109. Jika $B=2/(p+1)$ dan $p$ hanya dari bilangan cacah, apakah $p=0$ sah?

110. Jika $q=\sqrt{u+8}$, tentukan domain real.

111. Jika $q=2/\sqrt{u+8}$, tentukan domain.

112. Jelaskan mengapa domain $(m^2-25)/(m-5)$ bukan seluruh real, padahal hasil penyederhanaannya linear.

### G. Review kumulatif

Campurkan keterampilan dari §4.7.7 dan §4.8.7 sumber R2; jangan mengabaikan syarat dari bab sebelumnya.

113. Sederhanakan $(m^4n^0k^2)^6$ dengan konvensi pangkat nol dari Bab 2.3 A.

114. Hitung $5^{-2}\cdot3^{-1}$ sebagai pecahan tepat.

115. Ekspansikan $(b+15)(b-9)$.

116. Ekspansikan $(8m-5)(3m+7)$.

117. Ekspansikan $(p+8)(p^2-3p+9)$.

118. Sebutkan hukum yang membenarkan $7y^3x=7xy^3$.

119. Sederhanakan $\frac{s^{4k+7}}{s^3}$ pada $s\ne0$ dan $k$ integer.

120. Apa yang dijelaskan nilai mutlak: jarak ke titik nol atau arah dari nol? Beri contoh.

121. Ekspansikan $(h-17)^2$.

122. Ekspansikan $(6z+11)(6z-11)$.

## 10. Pembahasan latihan

Coba terlebih dahulu tanpa kunci. Pada soal ekspansi, baris pembahasan menunjukkan kuadrat bagian-bagian serta suku silang yang relevan. Jika hasilmu tidak sama, kembali ke perkalian empat bagian. Bentuk jawaban yang urutannya berbeda tetap benar bila koefisien suku identik.

### A. Kuadrat binomial satu peubah

1. $(x)^2+2(x)(11)+(11)^2=x^{2}+22x+121$.

2. $(a)^2-2(a)(14)+(14)^2=a^{2}-28a+196$.

3. $(b)^2+2(b)(16)+(16)^2=b^{2}+32b+256$.

4. $(p)^2-2(p)(19)+(19)^2=p^{2}-38p+361$.

5. $(m)^2+2(m)(23)+(23)^2=m^{2}+46m+529$.

6. $(q)^2-2(q)(26)+(26)^2=q^{2}-52q+676$.

7. $(w)^2+2(w)(31)+(31)^2=w^{2}+62w+961$.

8. $(z)^2-2(z)(37)+(37)^2=z^{2}-74z+1369$.

9. $(x)^2+2(x)(48)+(48)^2=x^{2}+96x+2304$.

10. $(a)^2-2(a)(57)+(57)^2=a^{2}-114a+3249$.

11. $(5b)^2+2(5b)(11)+(11)^2=25b^{2}+110b+121$.

12. $(6p)^2-2(6p)(13)+(13)^2=36p^{2}-156p+169$.

13. $(8m)^2+2(8m)(9)+(9)^2=64m^{2}+144m+81$.

14. $(7q)^2-2(7q)(12)+(12)^2=49q^{2}-168q+144$.

15. $(9w)^2+2(9w)(14)+(14)^2=81w^{2}+252w+196$.

16. $(11z)^2-2(11z)(7)+(7)^2=121z^{2}-154z+49$.

### B. Dua peubah, pangkat lebih tinggi

17. $(4x)^2+2(4x)(9y)+(9y)^2=16x^{2}+72xy+81y^{2}$.

18. $(11a)^2-2(11a)(6b)+(6b)^2=121a^{2}-132ab+36b^{2}$.

19. $(13u)^2+2(13u)(4v)+(4v)^2=169u^{2}+104uv+16v^{2}$.

20. $(7r)^2-2(7r)(9s)+(9s)^2=49r^{2}-126rs+81s^{2}$.

21. $(2h^{2})^2+2(2h^{2})(3k)+(3k)^2=4h^{4}+12h^{2}k+9k^{2}$.

22. $(5p^{3})^2-2(5p^{3})(7q^{2})+(7q^{2})^2=25p^{6}-70p^{3}q^{2}+49q^{4}$.

23. $(9a^{2})^2+2(9a^{2})(11b^{2})+(11b^{2})^2=81a^{4}+198a^{2}b^{2}+121b^{4}$.

24. $(8m)^2-2(8m)(3n^{3})+(3n^{3})^2=64m^{2}-48mn^{3}+9n^{6}$.

25. $(6y^{4})^2+2(6y^{4})(5z^{2})+(5z^{2})^2=36y^{8}+60y^{4}z^{2}+25z^{4}$.

26. $(3r)^2-2(3r)(17t^{2})+(17t^{2})^2=9r^{2}-102rt^{2}+289t^{4}$.

27. $(x^{2})^2+2(x^{2})(x)+(x)^2=x^{4}+2x^{3}+x^{2}$.

28. $(4x^{2})^2-2(4x^{2})(7x)+(7x)^2=16x^{4}-56x^{3}+49x^{2}$.

### C. Koefisien rasional (pecahan dan desimal)

29. $(x)^2+2(x)(\frac{3}{5})+(\frac{3}{5})^2=x^{2}+\frac{6}{5}x+\frac{9}{25}$.

30. $(m)^2-2(m)(\frac{7}{9})+(\frac{7}{9})^2=m^{2}-\frac{14}{9}m+\frac{49}{81}$.

31. $(t)^2+2(t)(\frac{5}{8})+(\frac{5}{8})^2=t^{2}+\frac{5}{4}t+\frac{25}{64}$.

32. $(z)^2-2(z)(\frac{11}{12})+(\frac{11}{12})^2=z^{2}-\frac{11}{6}z+\frac{121}{144}$.

33. $(\frac{4}{7}a)^2+2(\frac{4}{7}a)(\frac{2}{11}b)+(\frac{2}{11}b)^2=\frac{16}{49}a^{2}+\frac{16}{77}ab+\frac{4}{121}b^{2}$.

34. $(\frac{3}{8}p)^2-2(\frac{3}{8}p)(\frac{5}{6}q)+(\frac{5}{6}q)^2=\frac{9}{64}p^{2}-\frac{5}{8}pq+\frac{25}{36}q^{2}$.

35. $(\frac{7}{3}h)^2+2(\frac{7}{3}h)(\frac{5}{12})+(\frac{5}{12})^2=\frac{49}{9}h^{2}+\frac{35}{18}h+\frac{25}{144}$.

36. $(\frac{2}{5}k)^2-2(\frac{2}{5}k)(\frac{13}{9})+(\frac{13}{9})^2=\frac{4}{25}k^{2}-\frac{52}{45}k+\frac{169}{81}$.

37. $(x)^2+2(x)(2{,}4)+(2{,}4)^2=x^{2}+\frac{24}{5}x+\frac{144}{25}$.

38. $(a)^2-2(a)(0{,}17)+(0{,}17)^2=a^{2}-\frac{17}{50}a+\frac{289}{10000}$.

39. $(y)^2+2(y)(6{,}03)+(6{,}03)^2=y^{2}+\frac{603}{50}y+\frac{363609}{10000}$.

40. $(z)^2-2(z)(1{,}009)+(1{,}009)^2=z^{2}-\frac{1009}{500}z+\frac{1018081}{1000000}$.

41. $(0{,}3u)^2+2(0{,}3u)(1{,}6v)+(1{,}6v)^2=\frac{9}{100}u^{2}+\frac{24}{25}uv+\frac{64}{25}v^{2}$.

42. $(0{,}4w)^2-2(0{,}4w)(0{,}09y)+(0{,}09y)^2=\frac{4}{25}w^{2}-\frac{9}{125}wy+\frac{81}{10000}y^{2}$.

43. $(a)^2+2(a)(0{,}025)+(0{,}025)^2=a^{2}+\frac{1}{20}a+\frac{1}{1600}$.

44. $(2{,}05r)^2-2(2{,}05r)(0{,}125s)+(0{,}125s)^2=\frac{1681}{400}r^{2}-\frac{41}{80}rs+\frac{1}{64}s^{2}$.

### D. Hasil kali konjugat

45. $(a)^2-(13)^2=a^{2}-169$.

46. $(p)^2-(16)^2=p^{2}-256$.

47. $(t)^2-(21)^2=t^{2}-441$.

48. $(z)^2-(25)^2=z^{2}-625$.

49. $(s)^2-(37)^2=s^{2}-1369$.

50. $(h)^2-(42)^2=h^{2}-1764$.

51. $(4x)^2-(9)^2=16x^{2}-81$.

52. $(7a)^2-(11)^2=49a^{2}-121$.

53. $(8m)^2-(5n)^2=64m^{2}-25n^{2}$.

54. $(3p)^2-(13q)^2=9p^{2}-169q^{2}$.

55. $(4h^{2})^2-(5k)^2=16h^{4}-25k^{2}$.

56. $(11r^{3})^2-(2s^{2})^2=121r^{6}-4s^{4}$.

57. $(w)^2-(\frac{4}{5})^2=w^{2}-\frac{16}{25}$.

58. $(u)^2-(\frac{5}{11})^2=u^{2}-\frac{25}{121}$.

59. $(3v)^2-(\frac{7}{10})^2=9v^{2}-\frac{49}{100}$.

60. $(\frac{2}{7}a)^2-(\frac{3}{4}b)^2=\frac{4}{49}a^{2}-\frac{9}{16}b^{2}$.

61. $(0{,}8m)^2-(2{,}3)^2=\frac{16}{25}m^{2}-\frac{529}{100}$.

62. $(1{,}5p)^2-(0{,}06q)^2=\frac{9}{4}p^{2}-\frac{9}{2500}q^{2}$.

### E. Pola, pembuktian dan pelabelan

63. Distribusi memberi $u^2+uv+vu+v^2$. Komutativitas real memberi $uv=vu$, sehingga $u^2+2uv+v^2$.

64. $(u-v)(u-v)=u^2-uv-vu+v^2=u^2-2uv+v^2$ karena distribusi, komutativitas dan aturan tanda.

65. Distribusi menghasilkan $u^2+uv-vu-v^2$; komutativitas dan invers aditif membuat $uv-vu=0$.

66. $81r^2$ berasal dari bagian pertama, $36rs$ dari dua $18rs$, dan $4s^2$ dari bagian kedua.

67. Bagian pertama $144u^2$; interaksi $2(12u)(-5v)=-120uv$; bagian kedua $25v^2$.

68. $225a^2$; silang $+120ab$ dan $-120ab$; kontribusi terakhir $-64b^2$.

69. Salah; $x=1$ memberi 49 vs 25. Bentuk benar $9x^2+24x+16$.

70. Salah; pada $x=0$ bentuk asal 196 dan kanan $-196$. Ekspansi $x^2-28x+196$.

71. Ya, ubah urutan jumlah menjadi $q+7$, lalu $q^2-49$.

72. $m^2+7m-78$; interaksi $13m$ dan $-6m$ tidak saling meniadakan.

73. $(300-2)^2=90000-1200+4=88804$.

74. $(80+4)(80-4)=6400-16=6384$.

75. Suku tengah $6cx=54x$, jadi $c=9$; konstanta $81$ cocok.

76. Tidak, kontribusi silang adalah $12y$, bukan $10y$.

77. $(4x-9)^2$ karena $2(4x)(9)=72x$.

78. $(11p+5q^2)(11p-5q^2)$.

79. $-(4x^2-20x+25)=-4x^2+20x-25$.

80. $18x^2+98$, karena silang terhapus dan kuadrat luar masing-masing berjumlah dua kali.

81. Tepat ketika $2ab=0$, yakni $a=0$ atau $b=0$.

82. $-2\cdot(-4)\cdot6=48>0$. Tanda tertulis minus mengalikan hasil kali bertanda.

### F. Domain alami dan peran peubah

83. $\mathbb R$; polinomial linear.

84. $\mathbb R$; polinomial.

85. $\mathbb R$; kuadrat polinomial.

86. $\mathbb R$; pangkat bulat positif.

87. $\mathbb R$; perkalian real.

88. $\mathbb R$; perkalian real tanpa konteks tambahan.

89. $\mathbb R$; penyebut tetap 25.

90. $\mathbb R\setminus\{0\}$; $m\ne0$.

91. $\mathbb R\setminus\{0\}$; $p\ne0$ walau pembilang negatif.

92. $\mathbb R\setminus\{0\}$; $t\ne0$; pembilang nol pada $-9$ diizinkan.

93. $\mathbb R\setminus\{13\}$; $q-13\ne0$.

94. $\mathbb R\setminus\{-8\}$; $u+8\ne0$.

95. $\mathbb R\setminus\{15\}$; $m-15\ne0$.

96. $\mathbb R\setminus\{-11\}$; $d+11\ne0$.

97. $\mathbb R\setminus\{-9\}$; $w+9\ne0$.

98. $\mathbb R\setminus\{8\}$; pencoretan sah hanya untuk $p\ne8$.

99. $\mathbb R\setminus\{-5,14\}$; kedua penyebut harus nonnol.

100. $\mathbb R\setminus\{11\}$; kuadrat penyebut nol tepat pada $v=11$.

101. $r$ bebas, $P$ bergantung, 17 dan $-5$ konstanta.

102. Masukan pasangan $(a,b)$, keluaran $Q$; $Q=-6\cdot4\cdot(-3)=72$.

103. $z=(r-8)/19$; $r$ bebas dalam cara pemakaian ini.

104. Tidak, ada dua nilai $\pm\sqrt{h}$. Jika $y\geq0$ ditetapkan, barulah unik.

105. Fisik $[0,\infty)$; alami $\mathbb R$.

106. $[0,4]$; input waktu harus berada di jendela yang ditetapkan.

107. $\{1,2,\ldots,80\}$; hitungan buku integer.

108. $[0,12)\cup(12,16]$.

109. Ya, penyebut 1 dan 0 termasuk bilangan cacah; seluruh cacah sah karena $-1$ tidak termasuk.

110. $[-8,\infty)$ karena $u+8\geq0$.

111. $(-8,\infty)$ karena isi akar harus positif.

112. $m-5\ne0$; identitas selisih kuadrat memberi bentuk $m+5$ hanya pada $m\ne5$.

### G. Review kumulatif

113. $m^{24}k^{12}$ untuk $n\ne0$ pada ekspresi angka asal.

114. $1/(25\cdot3)=1/75$.

115. $b^2+6b-135$.

116. $24m^2+41m-35$.

117. $p^3+5p^2-15p+72$.

118. Asosiativitas untuk pengelompokan faktor dan komutativitas perkalian untuk pertukaran dua faktor.

119. $s^{4k+4}$; hukum hasil bagi pangkat integer berlaku untuk basis nonnol.

120. Jarak ke nol. Misalnya $\lvert-12\rvert=12=\lvert12\rvert$ walaupun tanda berlawanan.

121. $h^2-34h+289$.

122. $36z^2-121$.

## 11. Evaluasi penguasaan tanpa kunci

Kerjakan mandiri; untuk soal 1–3, 12, 13, 19 dan 20 jawaban yang hanya berupa rumus tidak cukup. Jangan melihat pembahasan latihan sebelumnya.

1. Buktikan kuadrat penjumlahan tanpa mulai dari rumus jadi; tunjukkan asal $2uv$.

2. Buktikan kuadrat selisih dengan distribusi langsung dan dengan substitusi bagian kedua bertanda.

3. Buktikan identitas konjugat; jelaskan peran komutativitas.

4. Ekspansikan $(12a+7b)^2$ dan labeli tiga kontribusi.

5. Ekspansikan $(9x^2-2y)^2$.

6. Ekspansikan $\left(\frac{3}{11}r-\frac{2}{7}s\right)^2$.

7. Ekspansikan $(x-1{,}17)^2$ dalam koefisien rasional tepat.

8. Ekspansikan $(5p^3-8q)(5p^3+8q)$.

9. Ekspansikan $\left(u+\frac{3}{10}\right)\left(u-\frac{3}{10}\right)$.

10. Tanpa perkalian bersusun, hitung $192\cdot208$ dan jelaskan pola.

11. Tentukan koefisien $j$ agar $(7x+j)^2=49x^2-84x+36$ sebagai identitas.

12. Berikan kontra-contoh terhadap pernyataan $(u-v)^2=u^2-v^2$. Koreksi pernyataan.

13. Tulis $81m^2-110n^2$ sebagai selisih kuadrat dan hasil kali dengan koefisien real; jelaskan mengapa ini tidak memberi pasangan konjugat dengan kedua koefisien integer secara langsung.

14. Pada $F=18pq^2$, tentukan peran semua huruf bila $p,q$ dipilih sebagai masukan; beri satu pasangan dan hasil.

15. Tentukan domain alami $L=\frac{6r^2+9}{r+17}$ dan apakah $r=0$ sah.

16. Tentukan domain alami $T=(12x-41)/19$.

17. Tentukan domain asli dan sederhanakan $\frac{(s+9)(s-8)}{s-8}$.

18. Biaya $B=19k+40$ untuk banyak komponen integer antara 3 dan 40. Tentukan domain alami dan domain konteks.

19. Untuk $f=\frac{3}{\sqrt{w-6}}$, tentukan domain real beserta dua alasannya.

20. Jelaskan mengapa domain dan kesetaraan nilai pada domain bersama merupakan dua aspek berbeda; berikan contoh orisinal.

**Kriteria lulus:** target minimal 16 dari 20, dan kamu harus mampu membuktikan ketiga identitas tanpa menghafal tanda, menyatakan semua larangan domain yang relevan serta membedakan domain konteks dari domain alami. Jika salah soal pembuktian, ulangi bagian 2–4 dan jelaskan dengan kata-katamu sendiri. Jika salah domain, ulangi bagian 6–7 dengan menandai operasi yang tidak terdefinisi sebelum menyederhanakan.

## 12. Ringkasan dan arah selanjutnya

- Kuadrat jumlah/selisih mempunyai tiga kontribusi: kuadrat dua bagian dan interaksi dua kali. Pasangan konjugat menghasilkan selisih kuadrat karena interaksi saling meniadakan.
- Nilai numerik suku tidak selalu ditentukan oleh tanda yang tampak pada ekspresinya. Nama bentuk dan derajat polinomial harus dibedakan dari nilai setelah substitusi.
- Peran bebas/bergantung adalah peran dalam aturan pemakaian persamaan. Peubah bebas dipilih dari domain, bukan dari nilai yang sewenang-wenang; model dapat mempersempit domain alami.
- Pembagian mensyaratkan penyebut tidak nol. Pencoretan, faktorisasi, ekspansi dan penyusunan ulang tidak dengan sendirinya mengubah domain aturan asal.
- Kredibilitas suatu rumus berasal dari bukti dan syarat, bukan dari sekumpulan contoh yang cocok. Rumus model juga memerlukan asumsi tentang dunia yang dimodelkan.

Selanjutnya kita audit penuh pembahasan awal tentang bahasa ekspresi dan persamaan (§4.2–4.3) serta komponen penguasaan R2 Bab 4. Baru setelah celah sumber itu ditutup, Bab 3.2 mengembangkan cara membaca produk dan jumlah secara terbalik untuk faktorisasi.

**Rujukan:** [R2](../../REFERENCES.md#r2) §§4.7–4.8, hlm. 239–249 (sampai awal §4.9); [H10](../../REFERENCES.md#h10), [H24](../../REFERENCES.md#h24), [H26](../../REFERENCES.md#h26) untuk etimologi. Seluruh latihan dan evaluasi merupakan kreasi Math-Machine, bukan salinan soal sumber.
