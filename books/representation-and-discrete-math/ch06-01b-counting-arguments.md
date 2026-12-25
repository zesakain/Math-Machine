# Bab 6.1 B — Argumen pencacahan lanjutan

Pada bagian sebelumnya kita membangun aturan bijeksi, jumlah, hasil kali, pembagian, permutasi, dan kombinasi. Sekarang kita akan menggabungkan teknik tersebut untuk mengatasi objek yang berulang, kondisi yang tumpang tindih, dan pembuktian keberadaan.

Tujuannya bukan menghafal lebih banyak rumus. Kita ingin dapat menerangkan alasan di balik rumus, menguji kasus batas, dan menemukan desain pengodean dari ruang kemungkinan.

## RDI06.05 — Pemisahan berurutan, multiset dan teorema multinomial

### Membagi himpunan menjadi kelompok berlabel

Misalkan $n$ objek berbeda dibagi menjadi $m$ kelompok berlabel dengan ukuran $k_1,\ldots,k_m$ yang ditentukan. Setiap objek harus masuk tepat satu kelompok, dan

```math
k_1+\cdots+k_m=n,\qquad k_i\ge0.
```

Kita menyebut bentuk ini pemisahan berurutan (*ordered split*): kelompok diberi label, bukan berarti objek dalam tiap kelompok terurut.

Misalnya delapan tugas berbeda harus dialokasikan ke tiga tim bernama X, Y, Z dengan ukuran masing-masing 2,3,3. Urutan tugas dalam tim tidak dihitung.

Cara pertama: pilih dua tugas untuk X, lalu tiga dari enam tersisa untuk Y, sisanya masuk Z.

```math
\binom82\binom63\binom33=28\cdot20=560.
```

Cara kedua: urutkan semua delapan tugas, lalu bagi daftar menjadi blok panjang 2,3,3. Setiap pemisahan mempunyai $2!3!3!$ deskripsi, karena anggota masing-masing kelompok dapat dipermutasikan tanpa mengubah alokasi. Hasil

```math
\frac{8!}{2!3!3!}=560.
```

Secara umum jumlah pemisahan berurutan ialah

```math
\binom{n}{k_1,\ldots,k_m}
=\frac{n!}{k_1!\cdots k_m!}.
```

Ini disebut koefisien multinomial. Awalan Latin *multi-* berarti banyak, dan *nomial* merujuk pada suku. Formula menggeneralisasi binomial dua kelompok.

Jika suatu kelompok kosong, $0!=1$ memastikan rumus masih benar: daftar kosong mempunyai satu susunan. Jika jumlah ukuran tidak sama dengan $n$, kondisi soal tidak bisa dipenuhi, sehingga jumlahnya nol.

### Kelompok tak berlabel dan ukuran berulang

Jika tim X, Y, dan Z tidak bernama tetapi ukurannya 2,3,3, kelompok ukuran 2 unik berdasarkan ukuran, sedangkan dua kelompok ukuran 3 dapat dipertukarkan. Maka tiap partisi tanpa label mempunyai tepat dua penamaan yang sesuai ukuran tersebut. Banyak partisi $560/2=280$.

Secara umum, untuk suatu daftar ukuran kelompok positif yang tak berlabel, jika ukuran $j$ muncul sebanyak $m_j$, bagi koefisien multinomial dengan $\prod_j m_j!$. Kita mengasumsikan semua kelompok merupakan subset berbeda dan tidak kosong; label ulang bebas untuk blok ekuivalen dalam ukuran. Kelompok kosong yang tidak dibedakan perlu didefinisikan dahulu karena banyak blok kosong tidak merupakan subset berbeda.

Kasus pasangan yang telah dibahas adalah semua ukuran 2, sehingga faktor tambahan $m_2!=n!$ untuk $n$ pasangan.

### Multiset dan pelabelan sementara

Multiset adalah koleksi yang membolehkan satu nilai muncul lebih dari sekali. Dalam string $AABBC$, kita memiliki dua A, dua B, dan satu C. Sebagai huruf, dua A itu tidak dapat dibedakan.

Untuk menghitung susunan, beri label sementara $A_1,A_2,B_1,B_2,C$. Semua simbol yang kini berbeda dapat disusun $5!$ cara.

Hapus label. Semuanya memetakan ke string dengan multiset asli. Setiap string memiliki tepat $2!2!1!$ pelabelan. Maka jumlah string

```math
\frac{5!}{2!2!1!}=30.
```

Ini adalah aturan pencacahan multiset (K6 menggunakan istilah *Bookkeeper Rule*). Kita tidak membagi dengan jumlah kemunculan yang sama secara mentah; kita membagi dengan faktorial dari setiap kelas nilai yang identik.

Untuk panjang $n$ dengan $k_i$ kemunculan simbol ke-$i$, jumlah susunannya adalah koefisien multinomial tadi. Ada bijeksi ke pemisahan himpunan posisi $1,\ldots,n$ menjadi kelompok-kelompok berdasarkan simbol mana yang ditulis pada posisi tersebut.

Contoh: sebuah kode panjang 8 harus mempunyai tepat tiga simbol R, empat G, dan satu B.

```math
\frac{8!}{3!4!1!}=280.
```

Satu unit penting berbeda dari jumlah **tipe** kode. Jika panjang 8 dan hanya tiga simbol tersedia tanpa menentukan frekuensi, satu tipe berarti satu tuple frekuensi $(r,g,b)$ yang jumlahnya 8. Ada $\binom{10}{2}=45$ tipe menurut stars-and-bars. Tiap tipe memiliki jumlah susunan berbeda.

Jadi ada perbedaan antara jumlah tipe, jumlah string, dan jumlah susunan untuk tipe tertentu.

### Jalur langkah monoton

Sebuah robot abstrak hanya boleh melangkah satu unit ke arah positif salah satu sumbu $x,y,z$. Untuk pergi dari $(0,0,0)$ ke $(a,b,c)$ dengan semua koordinat akhir nonnegatif, setiap jalur memakai tepat $a$ langkah X, $b$ langkah Y, $c$ langkah Z.

Urutan langkah menentukan jalur secara unik dan setiap urutan dengan frekuensi tersebut menghasilkan jalur yang benar. Maka

```math
\#\text{jalur}=\binom{a+b+c}{a,b,c}.
```

Contoh dari $(1,2,0)$ ke $(4,4,2)$ memerlukan selisih $(3,2,2)$, sehingga $7!/(3!2!2!)=210$ jalur.

Jika satu koordinat akhir lebih kecil dari koordinat awal, tidak ada jalur dalam model monoton ini. Jika langkah mundur diperbolehkan tanpa batas panjang, ruang masalah berubah; formula tidak dapat dipakai.

Pada pohon Prüfer yang sudah dibuktikan, banyak pohon berlabel yang memiliki derajat tertentu $d_i\ge1$, dengan $\sum_i d_i=2n-2$, sama dengan jumlah kode panjang $n-2$ yang mengandung label $i$ sebanyak $d_i-1$. Maka

```math
\frac{(n-2)!}{\prod_{i=1}^n(d_i-1)!}.
```

Ini untuk derajat **yang dipasangkan dengan label tertentu**. Jika hanya multiset derajat yang diketahui, pertama alokasikan nilai derajat pada label, dengan pembagian bagi derajat berulang. Formula ini berlaku bagi $n\ge2$, termasuk pohon dua verteks berkode kosong.

Contoh: lima verteks masing-masing dengan derajat yang telah dikaitkan dengan label $(3,2,1,1,1)$, sehingga kode panjang 3 mempunyai dua kemunculan label 1 dan satu label 2. Jumlah 3. Jika derajat 3 dan 2 dapat diberikan kepada label mana saja, ada $5\cdot4=20$ alokasi derajat; total 60 pohon.

### Teorema binomial dan multinomial

Perhatikan ekspansi $(x+y)^n$. Sebelum suku seperti digabungkan, setiap suku dihasilkan dengan memilih $x$ atau $y$ dari masing-masing dari $n$ faktor.

Untuk memperoleh $x^ky^{n-k}$, pilih $k$ faktor yang menyumbang $x$. Posisi faktor sisanya pasti menyumbang $y$. Maka

```math
(x+y)^n=\sum_{k=0}^{n}\binom nk x^k y^{n-k}.
```

Penalaran yang sama berlaku bagi $m$ peubah yang komutatif:

```math
(x_1+\cdots+x_m)^n=
\sum_{\substack{k_1+\cdots+k_m=n\\k_i\ge0}}
\binom n{k_1,\ldots,k_m}
x_1^{k_1}\cdots x_m^{k_m}.
```

Koefisien menyatakan banyak cara memilih kontribusi dari faktor-faktor sehingga frekuensi setiap suku adalah $k_i$.

Contoh: koefisien $a^2bc^2$ pada $(2a-3b+c)^5$:

```math
\binom5{2,1,2}\,2^2(-3)^1
=30\cdot4\cdot(-3)=-360.
```

Banyak cara memilih suku tidak negatif (30), tetapi koefisien dapat negatif akibat bobot suku. Kita harus membedakan keduanya.

Jika suatu monomial yang diminta tidak mempunyai total derajat sesuai atau pangkat yang tidak mungkin, koefisiennya nol. Misalnya pada $(x^2+y^3)^4$, pangkat $x$ harus genap dan pangkat $y$ kelipatan tiga, dengan banyak pemilihan kedua suku berjumlah empat. Koefisien $x^4y^6$ adalah $\binom42=6$. Koefisien $x^3y^6$ adalah 0.

Banyak monomial berbeda pada ekspansi $(x_1+\cdots+x_m)^n$ ialah $\binom{n+m-1}{m-1}$ jika peubah formal berbeda dan semua koefisien 1 sebelum ekspansi. Jumlah koefisiennya adalah $m^n$: substitusi semua $x_i=1$. Kedua angka itu tidak sama.

### Teorema kecil Fermat melalui koefisien

Pada Bab A kita telah membuktikan hasil ini via kelas rotasi. Sekarang kita membuktikannya melalui koefisien, sebagai contoh satu gagasan dapat didukung dua jenis bukti.

Untuk prima $p$ dan $0<k<p$, $p!$ mempunyai faktor $p$, sedangkan $k!$ dan $(p-k)!$ tidak. Karena $\binom pk$ bilangan bulat, faktor prima $p$ tetap membagi koefisien.

Maka dari binomial,
$(a+b)^p\equiv a^p+b^p\pmod p$. Dengan induksi pada jumlah suku, untuk setiap bilangan bulat $x_i$,

```math
(x_1+\cdots+x_m)^p\equiv
x_1^p+\cdots+x_m^p\pmod p.
```

Dengan memilih $a$ suku masing-masing 1 untuk $a\ge1$, kita memperoleh $a^p\equiv a$. Untuk $a=0$ langsung benar; untuk semua bilangan bulat, gunakan perwakilan residu nonnegatif modulo $p$.

Alternatif langsung melalui multinomial: bila sebuah komposisi dari $p$ memiliki paling sedikit dua komponen positif, semua komponen kurang dari $p$, sehingga koefisien multinomialnya kelipatan $p$. Komponen nol memberi faktor $0!=1$, bukan masalah.

## RDI06.06 — Pencacahan campuran dan penanganan duplikasi

### Label dan jenis

Misalkan tersedia $n$ jenis barang dan $c$ varian berbeda untuk masing-masing jenis, sehingga setiap pasangan $(\text{jenis},\text{varian})$ unik. Kita memilih $k$ barang berbeda tanpa urutan.

Ruang semua hasil $\binom{nc}{k}$. Namun bila syaratnya menyangkut jumlah barang menurut jenis, rumus total tidak langsung menyelesaikan.

Ambil model lima jenis barang, masing-masing memiliki tiga varian. Pilih empat barang berbeda.

**Kasus semua berbeda jenis:** pilih empat jenis dan satu varian per jenis.

```math
\binom54\,3^4=405.
```

**Kasus tepat dua barang sama jenis, dua sisanya berlainan jenis dari itu dan satu sama lain:**

- Pilih jenis berulang: 5.
- Pilih dua variannya: $\binom32=3$.
- Pilih dua jenis lain: $\binom42=6$.
- Pilih satu varian bagi masing-masing: $3^2=9$.

Hasil $5\cdot3\cdot6\cdot9=810$.

**Kasus dua pasang jenis:** pilih dua jenis, masing-masing pilih dua varian. Hasil $\binom52\binom32^2=90$.

**Kasus tiga dari satu jenis dan satu dari jenis lain:** pilih jenis berulang, seluruh tiga varian, satu jenis lain, satu varian lain. Hasil $5\cdot1\cdot4\cdot3=60$.

Tidak mungkin empat dari satu jenis karena varian hanya tiga. Jumlah semua kasus $405+810+90+60=1365$, sama dengan $\binom{15}{4}=1365$.

Pemeriksaan total penting. Pola frekuensi jenis $(1,1,1,1),(2,1,1),(2,2),(3,1)$ saling lepas dan lengkap. Jika satu pola dilupakan, jumlah kasus tidak akan cocok.

Ini mengandung metode yang sama dengan pencacahan tangan kartu di K6 §14.7, tetapi contoh kita sengaja menggunakan varian barang yang berbeda.

### Pola berurutan dan jenis seragam

Jika jenisnya bernomor $1,\ldots,r$ dan tiap jenis mempunyai $c$ varian, maka memilih tepat $k$ jenis berturut-turut (tanpa putar balik di ujung rentang), satu barang per jenis, memberi $(r-k+1)c^k$ hasil untuk $1\le k\le r$.

Memilih $k$ barang dari satu varian yang sama tetapi jenis berbeda memberi $c\binom rk$.

Kedua syarat dapat bertemu: jenis berturut-turut dan varian sama. Banyaknya $(r-k+1)c$.

Contoh $r=6,c=3,k=3$. Pola jenis berturut-turut memiliki $4\cdot27=108$ hasil, pola varian sama $3\binom63=60$, keduanya $4\cdot3=12$. Hanya syarat pertama berjumlah 96, hanya syarat kedua 48. Gabungan berjumlah $108+60-12=156$.

Alasan pengurangan: irisan dihitung pada kedua kelompok. Generalisasi formal akan muncul di 06.08.

### Objek berbeda dan wadah berbeda

Tabel berikut membedakan empat model yang sering tertukar. Asumsikan ada $m$ objek, $n$ wadah berlabel, dan $n\ge1$.

| Objek | Wadah | Pembatas | Jumlah |
|---|---|---|---|
| Berbeda | Berlabel | Kapasitas bebas | $n^m$ |
| Identik | Berlabel | Kapasitas bebas | $\binom{m+n-1}{n-1}$ |
| Berbeda | Berlabel | Paling banyak satu objek per wadah | $P(n,m)$ |
| Identik | Berlabel | Paling banyak satu objek per wadah | $\binom nm$ |

Untuk dua baris terakhir, jumlah nol bila $m>n$. Pada dua baris pertama, beberapa wadah boleh kosong.

Mengapa jumlah pertama bukan stars-and-bars? Tiga bola A,B,C dimasukkan ke dua wadah. Alokasi A dan B ke wadah I serta C ke II berbeda dari B dan C ke I serta A ke II, walaupun tuple isi keduanya sama $(2,1)$. Objek berlabel membuat perbedaan ini bermakna.

Untuk syarat jumlah isi ditetapkan $(k_1,\ldots,k_n)$, objek berbeda memberi koefisien multinomial. Objek identik hanya memberi satu hasil untuk tuple isi itu.

### Validasi melalui kasus kecil dan dua deskripsi

Hitungan sering salah karena persoalan dirumuskan dalam bahasa yang kurang jelas. Periksa ruang hasil dengan contoh kecil:

- Ketika $m=0$, alokasi semua wadah kosong unik.
- Ketika $n=1$, semua objek yang diizinkan berada pada satu wadah yang sama.
- Ketika kapasitas 1 dan objek lebih banyak dari wadah, mustahil.
- Ketika label dihapus, jumlah dapat berkurang; menghapus label tidak selalu membagi dengan faktor yang sama.

Untuk penghitungan campuran, buat peta dari tuple pilihan ke hasil akhir dan tulis inversnya. Jika invers menghasilkan lebih dari satu tuple, kita belum mempunyai bijeksi. Mungkin diperlukan pengurutan kanonik atau pembagian serat.

Contoh: pilih sepasang jenis tanpa urutan, lalu pilih dua varian dari setiap jenis. Bila jenis awal dipilih secara berurutan, kita menghitung masing-masing hasil dua kali. Memilih pasangan subset jenis $\binom r2$ menghindari pembagian tersendiri.

## RDI06.07 — Prinsip pigeonhole, tabrakan dan keberadaan konstruktif

### Prinsip sarang merpati

*Pigeonhole* secara harfiah berarti lubang atau tempat kecil untuk merpati. Prinsip tersebut menyatakan bahwa apabila lebih banyak objek daripada tempat yang tersedia, ada tempat yang mendapat lebih dari satu objek.

Dalam bentuk fungsi: jika $f:A\to B$ total dengan $A,B$ berhingga dan $|A|>|B|$, maka $f$ bukan injektif. Ada dua elemen berbeda dengan citra sama.

Buktinya: andaikan setiap citra memiliki paling banyak satu asal. Maka $|A|\le|B|$, bertentangan dengan syarat.

Versi umum untuk $|B|=m\ge1$ dan $|A|=n$:

```math
\exists b\in B:\ |f^{-1}(\{b\})|
\ge\left\lceil\frac nm\right\rceil.
```

Andaikan setiap serat lebih kecil dari pembulatan atas tersebut. Maka setiap serat paling besar $\lceil n/m\rceil-1<n/m$ (untuk $n>0$). Jumlahnya kurang dari $n$, kontradiksi. Kasus $n=0$ memberikan batas 0. Jika $B$ kosong dan $A$ tidak kosong, tidak ada fungsi total, sehingga formula pembagian tidak dipakai.

Untuk menjamin sedikitnya $k$ objek pada suatu dari $m$ kategori, cukup $m(k-1)+1$ objek. Jika tidak ada batas kapasitas kategori yang lebih kecil dari $k-1$, jumlah ini juga minimal: dengan tepat $m(k-1)$, tiap kategori bisa memiliki $k-1$ objek.

Contoh: ada lima kelas status data. Bila 21 objek diberi status, sekurang-kurangnya lima objek memiliki status sama, sebab $\lceil21/5\rceil=5$.

Prinsip ini memberi kepastian keberadaan, bukan lokasi kelompok tersebut.

### Tabrakan kode, residu, dan transformasi pembatas

Dalam representasi, tabrakan (*collision*) berarti objek berbeda mendapat kode sama.

Ada 1.100 objek berbeda, tetapi kita ingin memberi kode biner panjang 10. Kode yang tersedia $2^{10}=1024$. Pengodean unik tidak mungkin. Sekurang-kurangnya satu kode mewakili dua objek.

Walaupun kita memakai fungsi yang canggih, hasil ini tidak berubah: prinsip bergantung pada kardinalitas, bukan metode menghitung kode.

Contoh residu: untuk 13 bilangan bulat, terdapat dua bilangan dengan selisih kelipatan 12. Pemetaan setiap bilangan ke residu modulo 12 mempunyai 12 kemungkinan. Dua yang berbagi residu mempunyai selisih habis dibagi 12.

Contoh faktor: pilih 11 bilangan berbeda dari $1,\ldots,20$. Setiap bilangan dapat ditulis unik $2^ju$ dengan $u$ ganjil. Ada 10 nilai ganjil mungkin. Dua angka mempunyai bagian ganjil sama, sehingga yang besar adalah yang kecil dikali pangkat positif 2. Pemilihan 'tempat' berupa bagian ganjil adalah inti bukti; pemetaan ke angka langsung tidak membantu.

Untuk graf sederhana tak berarah dengan $n\ge2$ verteks, derajat berada pada 0 sampai $n-1$. Namun derajat 0 dan $n-1$ tidak mungkin sama-sama ada: verteks derajat $n-1$ terhubung dengan semua verteks lain, sehingga tidak ada verteks terisolasi. Jadi paling banyak $n-1$ nilai derajat dapat hadir dalam graf tersebut. Dari $n$ verteks, dua berbagi derajat.

### Dua subset dengan jumlah sama

Ambil daftar $n$ bilangan bulat positif, setiap bilangan paling besar $M$. Anggap posisi daftar membedakan elemen saat terjadi pengulangan; subset posisi berbeda adalah objek yang berbeda.

Ada $2^n$ subset posisi. Jumlah setiap subset berada pada $0,\ldots,nM$, jadi paling banyak $nM+1$ nilai.

Jika

```math
2^n>nM+1,
```

maka ada dua subset posisi berbeda dengan jumlah sama.

Contoh: bila 12 bilangan positif masing-masing paling besar 100, $2^{12}=4096>1201$, sehingga pasti terdapat dua subset posisi dengan jumlah sama. Jika kita ingin subset yang saling lepas, hapus elemen yang berada di kedua subset dari masing-masing; jumlah sisanya tetap sama. Karena subset semula berbeda dan bilangan positif, kedua hasil sisa tidak bisa salah satunya kosong kecuali keduanya kosong (yang akan berarti subset semula sama). Kedua subset sisa berbeda dan tak kosong.

Kesimpulan ini tidak menyediakan algoritma efisien yang menemukan pasangan tersebut. Enumerasi subset mungkin mahal. Ini perbedaan epistemologis antara mengetahui keberadaan dan mengetahui saksi secara efisien.

### Pola persegi panjang dalam matriks warna

Misalkan setiap sel dari matriks memiliki satu dari dua warna dan terdapat 3 kolom. Setiap baris dengan tiga sel pasti memiliki dua kolom dengan warna sama.

Pilih secara kanonik untuk setiap baris pasangan pertama menurut urutan leksikografis yang berwarna sama. Catat pasangan kolom dan warnanya. Ada $\binom32\cdot2=6$ label yang mungkin.

Jika matriks mempunyai 7 baris, dua baris berbagi label. Pada dua kolom yang sama tersebut, keempat sel membentuk persegi panjang satu warna.

Dengan cara yang sama, matriks dengan $q$ warna dan $q+1$ kolom mempunyai persegi panjang satu warna jika barisnya lebih dari $q\binom{q+1}{2}$. Ini batas cukup. Kita tidak menyebut batas itu selalu minimal tanpa analisis tambahan.

### Kode pesan dengan menyembunyikan satu objek: batas dan konstruksi

Sebuah protokol memiliki himpunan $N$ token berbeda. Pengirim menerima subset $k$ token, harus menunjukkan $k-1$ token dalam urutan tertentu, dan penerima harus menentukan token yang tersembunyi hanya dari urutan tersebut. Identitas semua token diketahui sebelumnya.

Ruang pesan masuk adalah semua $k$-subset, berjumlah $\binom Nk$. Ruang sinyal keluar adalah semua urutan $k-1$ token berbeda, berjumlah $P(N,k-1)$.

Decoder yang selalu tepat membutuhkan fungsi pengodean injektif dari subset ke sinyal. Bila jumlah sinyal lebih kecil dari subset, mustahil.

```math
\frac{\binom Nk}{P(N,k-1)}
=\frac{N-k+1}{k!},\qquad N\ge k\ge1.
```

Syarat perlu agar pengodean injektif mungkin adalah $N-k+1\le k!$, yakni $N\le k!+k-1$.

Namun kita tidak bisa bebas memilih seluruh sinyal: pengirim hanya boleh menampilkan token yang benar-benar berada dalam subset yang diterima. Jumlah ruang sinyal yang cukup belum otomatis memberikan pengodean sesuai batasan. Kita perlu menunjukkan pencocokan yang menghormati pilihan sah.

### Konstruksi pencocokan berhingga

Modelkan masalah sebagai graf bipartit dengan verteks kiri semua $k$-subset, verteks kanan semua urutan $k-1$ token berbeda. Hubungkan subset ke urutan jika semua token urutan anggota subset.

Setiap verteks kiri mempunyai $k!$ tetangga: pilih token tersembunyi dengan $k$ cara dan susun yang tersisa dengan $(k-1)!$ cara. Setiap verteks kanan mempunyai $N-k+1$ tetangga kiri: pilih token tambahan mana saja yang tidak sudah tampak.

Untuk setiap himpunan kiri $S$, jumlah sisi dari $S$ adalah $k!|S|$. Semua sisi itu berakhir pada tetangga $N(S)$; masing-masing tetangga menerima paling banyak $N-k+1$ sisi dari S. Maka

```math
k!|S|\le(N-k+1)|N(S)|.
```

Jika $k!\ge N-k+1$, berlaku $|N(S)|\ge|S|$ bagi semua S. Ini tepat kondisi Hall, kriteria keberadaan pencocokan yang meliputi semua verteks kiri.

Untuk memahami arah cukup tanpa mengandalkan slogan, ambil pencocokan berukuran maksimum (ada karena graf berhingga). Jika ada verteks kiri $u$ belum terpasangkan, telusuri jalur berselang:

- Dari verteks kiri, ikuti sisi yang belum ada pada pencocokan.
- Dari verteks kanan, jika ada pasangan, ikuti sisi pasangan kembali ke kiri.

Jika jalur mencapai verteks kanan yang belum terpasangkan, tukar status sisi sepanjang jalur tersebut. Pencocokan bertambah satu sisi, bertentangan dengan maksimalitas ukuran.

Jika tidak, setiap verteks kanan yang terjangkau mempunyai pasangan terjangkau pada kiri. Setiap verteks kiri terjangkau selain akar berasal dari suatu pasangan kanan, sedangkan akar tidak terpasangkan. Semua tetangga himpunan kiri terjangkau termasuk dalam himpunan kanan terjangkau: sisi tak terpasangkan dilintasi langsung, dan sisi yang terpasangkan dari sebuah kiri nonakar sudah merupakan pasangan yang mengantar ke kiri itu. Maka himpunan kiri terjangkau memiliki tepat satu verteks lebih banyak daripada himpunan kanan tetangganya. Ini melanggar kondisi Hall.

Jadi tidak boleh ada verteks kiri belum terpasangkan. Pencocokan memberi aturan pengodean yang tepat; penerima mencari pasangan sinyal yang diamati.

Ini bukti keberadaan sekaligus metode konstruktif menggunakan jalur augmentasi, meski biaya membentuk graf lengkap bisa besar.

Contoh: dengan $k=4$, batas jumlah token $4!+3=27$. Untuk $N=28$, pemetaan injektif mustahil. Untuk $N=27$, derajat kiri dan kanan keduanya 24 sehingga kondisi Hall terpenuhi.

### Protokol sederhana yang bisa dijalankan tangan

Buat 15 token, dibagi tiga jenis, masing-masing bernilai residu $0,1,2,3,4$ melingkar modulo 5. Pengirim menerima empat token berbeda dan mengirim tiga.

Karena empat token berada dalam tiga jenis, ada dua token sejenis. Pilih dua token sejenis menurut aturan yang disepakati. Kedua residu berbeda, sehingga salah satu dari dua jarak terarah pada lingkaran adalah 1 atau 2. Pilih residu awal sedemikian rupa sehingga jarak ke token tersembunyi 1 atau 2. Tampilkan token awal terlebih dahulu.

Dua token lain tersisa dapat ditata dalam dua urutan. Dengan suatu urutan total yang disepakati atas seluruh token, urutan naik menyatakan jarak 1, urutan turun menyatakan jarak 2.

Penerima membaca jenis dan residu token pertama. Dari urutan dua token sisanya, ia mengetahui jarak. Tambahkan jarak modulo 5 untuk memperoleh token tersembunyi.

Contoh: dua token sejenis P mempunyai residu 4 dan 1. Jarak dari 4 ke 1 adalah 2, jadi tunjukkan P4 terlebih dahulu dan sembunyikan P1. Jika dua token lainnya adalah Q0 dan R3 dengan urutan Q<R, tunjukkan R3 lalu Q0. Penerima tahu jaraknya 2 dan menghitung $(4+2)\bmod5=1$.

Ini menunjukkan perbedaan antara bukti eksistensi pencocokan dan protokol sederhana yang langsung dapat diterapkan. Batas pencocokan $N\le27$ tidak berarti setiap pengaturan 27 token memiliki protokol semudah contoh 15 token.

## RDI06.08 — Inklusi–eksklusi, derangement, surjeksi dan totien

### Mengoreksi penghitungan ganda

Jika $A$ dan $B$ tumpang tindih, penjumlahan $|A|+|B|$ menghitung anggota irisan dua kali. Mengurangi ukurannya sekali memberi

```math
|A\cup B|=|A|+|B|-|A\cap B|.
```

Untuk tiga himpunan, koreksi menjadi

```math
|A\cup B\cup C|
=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|
+|A\cap B\cap C|.
```

Alasannya: anggota yang berada dalam tiga himpunan dihitung tiga kali pada bagian pertama, dikurangi tiga kali pada bagian irisan dua, lalu ditambahkan sekali oleh irisan tiga; total satu.

Secara umum, aturan inklusi–eksklusi (*inclusion* memasukkan, *exclusion* mengeluarkan) adalah

```math
\left|\bigcup_{i=1}^{m} A_i\right|
=\sum_{\varnothing\ne I\subseteq\{1,\ldots,m\}}
(-1)^{|I|+1}\left|\bigcap_{i\in I}A_i\right|.
```

Kita akan membuktikan dengan indikator, agar tidak sekadar menebak tanda plus/minus.

Untuk $u$ pada himpunan semesta berhingga $U$, tulis $I_A(u)=1$ bila $u\in A$, 0 jika tidak.

```math
I_{\cup_i A_i}(u)=1-\prod_{i=1}^m(1-I_{A_i}(u)).
```

Jika $u$ tidak berada di himpunan mana pun, semua indikator nol, produk 1, ruas kanan 0. Jika ia berada di minimal satu himpunan, faktor terkait nol, produk nol, ruas kanan 1.

Distribusikan produk. Setiap himpunan indeks $I$ memberi suku $(-1)^{|I|}\prod_{i\in I}I_{A_i}(u)$. Produk kosong adalah 1. Setelah mengurangi dari 1, suku kosong batal. Produk indikator adalah indikator irisan. Jumlahkan atas semua $u\in U$ dan kita memperoleh formula pencacahan di atas.

Ini versi aljabar dari pembuktian K6 Problem 14.52.

Pembuktian alternatif: jika $u$ muncul dalam tepat $r\ge1$ himpunan, ia memperoleh bobot total $\sum_{j=1}^r(-1)^{j+1}\binom rj=1$ melalui teorema binomial $(1-1)^r=0$. Jika $r=0$, bobot 0. Kedua bukti memberi alasan yang sama secara berbeda.

### Menghitung syarat terlarang secara menyeluruh

Jumlah konfigurasi sah ketika $A_i$ merupakan syarat pelanggaran adalah

```math
\left|U\setminus\bigcup_i A_i\right|
=\sum_{I\subseteq\{1,\ldots,m\}}
(-1)^{|I|}\left|\bigcap_{i\in I}A_i\right|,
```

dengan irisan kosong ditetapkan $U$.

Contoh: hitung string panjang 7 di atas empat simbol yang harus menggunakan tiga simbol tertentu sekurang-kurangnya sekali. Simbol keempat boleh absen.

Total $4^7$. Untuk masing-masing dari tiga simbol wajib yang absen, ada $3^7$ string; jika dua absen, $2^7$; jika ketiganya absen, $1^7$. Maka

```math
4^7-3\cdot3^7+3\cdot2^7-1
=10\,206.
```

Sebelum mengelompokkan tanda dengan koefisien binomial, pastikan setiap irisan dengan jumlah syarat sama memiliki ukuran sama. Tidak semua soal memenuhi keseragaman itu.

### Batas atas pada stars-and-bars

Hitung $x_1+\cdots+x_k=n$, masing-masing $0\le x_i\le u_i$.

Ambil $U$ sebagai semua solusi tanpa batas atas. Definisikan $A_i$ sebagai solusi dengan $x_i\ge u_i+1$.

Untuk irisan pelanggaran pada himpunan indeks $I$, kurangi $u_i+1$ dari variabel yang terkait. Total tersisa

```math
n_I=n-\sum_{i\in I}(u_i+1).
```

Jika $n_I\ge0$, irisan berukuran $\binom{n_I+k-1}{k-1}$; jika tidak, irisan kosong. Terapkan formula tanda bergantian.

Contoh: total 8 unit ke tiga kotak, masing-masing paling banyak 4.

Tanpa batas atas ada $\binom{10}{2}=45$. Pelanggaran satu kotak: kurangi 5, tersisa 3, sehingga $\binom52=10$ per kotak. Dua pelanggaran mustahil karena minimal total 10. Hasil $45-3\cdot10=15$.

Jika batas bawah juga ada, hilangkan batas bawah terlebih dahulu dan ubah batas atas sesuai substitusi variabel. Bila batas atas lebih kecil dari batas bawah, tidak ada solusi.

### Derangement: permutasi tanpa titik tetap

*Derangement* berarti permutasi yang tidak menempatkan unsur mana pun pada posisi asalnya. Sebut $D_n$ jumlah derangement pada $n$ objek berbeda.

Ambil ruang seluruh $n!$ permutasi. Definisikan $A_i$ sebagai permutasi yang membiarkan unsur ke-$i$ pada posisi $i$. Untuk himpunan $I$ dengan $|I|=j$, seluruh posisi I dipaksa tetap, sedangkan $n-j$ posisi lain bisa dipermutasikan bebas. Ukurannya $(n-j)!$.

Maka

```math
D_n=\sum_{j=0}^n(-1)^j\binom nj(n-j)!
=n!\sum_{j=0}^n\frac{(-1)^j}{j!}.
```

Contoh $n=4$:

```math
D_4=24-4\cdot6+6\cdot2-4+1=9.
```

Kasus kosong $D_0=1$ dan $D_1=0$. Tepat $r$ titik tetap: pilih posisi yang tetap dan lakukan derangement pada sisanya, yaitu $\binom nrD_{n-r}$.

Rasio $D_n/n!$ merupakan proporsi permutasi yang derangement. Deret eksponensial yang telah dibuktikan di kalkulus II menunjukkan

```math
\lim_{n\to\infty}\frac{D_n}{n!}=e^{-1}.
```

Ini limit proporsi, bukan berarti $D_n=n!/e$ tepat. Remainder deret selang-seling memberi galat kurang atau sama dengan $1/(n+1)!$ pada proporsi; maka galat untuk jumlah dibanding $n!/e$ paling besar $1/(n+1)$. Untuk $n\ge2$ batas di bawah 1/2, sehingga $D_n$ bilangan bulat terdekat ke $n!/e$.

### Surjeksi sebagai pengisian tanpa wadah kosong

Fungsi $f:A\to B$ surjektif jika setiap elemen kodomain memiliki sekurang-kurangnya satu asal. Asumsikan $|A|=n,|B|=m$, $m\ge1$.

Ruang seluruh fungsi total $m^n$. Untuk tiap elemen kodomain $b$, peristiwa pelanggaran adalah $b$ tidak digunakan. Jika $j$ elemen kodomain dilarang, hanya $m-j$ keluaran tersedia di setiap posisi, sehingga jumlah fungsi $(m-j)^n$.

Inklusi–eksklusi memberi

```math
\#\{\text{surjeksi}\}=
\sum_{j=0}^m(-1)^j\binom mj(m-j)^n.
```

Konvensi $0^0=1$ di sini berarti satu fungsi kosong; untuk $m=0$ tangani langsung: satu surjeksi jika $n=0$, tidak ada jika $n>0$.

Jika $n<m$, mustahil karena prinsip pigeonhole dalam arah pemenuhan semua wadah. Jika $n=m$, fungsi surjektif juga bijektif; jumlah $n!$.

Contoh dari 5 masukan ke 3 keluaran:

```math
3^5-3\cdot2^5+3\cdot1^5=150.
```

Persamaan ini juga menghitung alokasi lima objek berbeda ke tiga wadah berbeda dengan semua wadah terisi. Jika wadah tidak berlabel dan semua terisi, setiap partisi ke tiga kelompok tak kosong dapat diberi label $3!$ cara, sehingga jumlah partisi 25. Ukuran kelompok bisa berbeda namun semua label wadah bisa ditukar, karena tidak ada syarat ukuran khusus per label. Bilangan tersebut adalah contoh bilangan Stirling jenis kedua, dengan faktor $m!$ bila label kelompok ditambahkan.

### Totien Euler

Fungsi totien Euler $\varphi(n)$ menghitung banyak residu $0\le a<n$ yang relatif prima terhadap $n$. Istilah *totient* berasal dari Latin *tot*, sebanyak/jumlah. Untuk $n=1$, ada satu residu 0 dan $\gcd(0,1)=1$, sehingga $\varphi(1)=1$.

Untuk $n>1$, misalkan faktor prima berbeda dari $n$ adalah $p_1,\ldots,p_r$. Sebuah residu tidak relatif prima terhadap $n$ jika terbagi setidaknya satu $p_i$.

Untuk setiap subset indeks $I$, bilangan yang habis dibagi semua prima terkait adalah kelipatan produk $d_I=\prod_{i\in I}p_i$. Karena $d_I\mid n$, pada rentang $0,\ldots,n-1$ ada tepat $n/d_I$ kelipatan (termasuk 0).

Maka

```math
\begin{aligned}
\varphi(n)&=\sum_{I\subseteq\{1,\ldots,r\}}
(-1)^{|I|}\frac{n}{\prod_{i\in I}p_i}\\
&=n\prod_{i=1}^r\left(1-\frac1{p_i}\right).
\end{aligned}
```

Untuk contoh 72, faktor prima berbeda 2 dan 3, sehingga $\varphi(72)=72(1-1/2)(1-1/3)=24$.

Jika $a,b$ relatif prima, faktor prima berbeda pada keduanya tidak tumpang tindih; rumus produk memberi $\varphi(ab)=\varphi(a)\varphi(b)$. Tanpa syarat relatif prima, kesetaraan tidak selalu berlaku: $\varphi(4)=2$, tetapi $\varphi(2)\varphi(2)=1$.

### Menghitung nonprima dalam rentang

Setiap komposit $c\le N$ mempunyai faktor prima $p\le\sqrt N$. Jika kita menghitung semua angka $2,\ldots,N$ yang habis dibagi p, angka p sendiri tidak boleh dikurangi sebagai komposit.

Definisikan $C_p=\{2p,3p,\ldots,\lfloor N/p\rfloor p\}$. Maka $|C_p|=\lfloor N/p\rfloor-1$ bagi $p\le N$. Untuk irisan dua atau lebih prima berbeda, kelipatan produk otomatis lebih besar dari setiap prima, sehingga ukuran irisan adalah $\lfloor N/\prod p\rfloor$.

Contoh $N=30$. Prima yang tak melebihi $\sqrt{30}$ adalah 2,3,5. Ukuran tunggal 14,9,5. Irisan berdua masing-masing $\lfloor30/6\rfloor=5$, $\lfloor30/10\rfloor=3$, dan $\lfloor30/15\rfloor=2$. Irisan bertiga $\lfloor30/30\rfloor=1$. Komposit berjumlah $14+9+5-5-3-2+1=19$. Dari 29 bilangan pada interval 2 sampai 30, ada 10 prima.

Formula ini bukan pengganti semua algoritma saringan secara efisiensi. Ia menunjukkan teknik eksak menghitung gabungan kondisi pembagian.

### Lintasan dan pola yang tumpang tindih

Pada lintasan kisi monoton, menghitung jalur yang melewati titik tertentu dapat dilakukan dengan menyambungkan segmen awal dan akhir. Jika dua titik wajib dilewati, hanya mungkin jika keduanya terurut koordinat secara komponen (atau bertepatan). Jika titik-titik tidak dapat dilalui oleh satu jalur monoton, irisan jalur yang melewati keduanya kosong.

Contoh dari $(0,0)$ ke $(4,4)$, titik terlarang P=(1,2) dan Q=(3,3). Total $\binom84=70$. Lewat P: $\binom31\binom53=3\cdot10=30$. Lewat Q: $\binom63\binom21=20\cdot2=40$. Lewat kedua titik berurutan: $\binom31\binom32\binom21=3\cdot3\cdot2=18$. Jalur tidak lewat keduanya $70-30-40+18=18$.

Pada string, kemunculan substring dapat bertumpang tindih. Untuk pola 101 pada dua posisi awal berbeda:

- Selisih posisi 1 tidak mungkin karena satu sel dipaksa menjadi 0 dan 1 sekaligus.
- Selisih posisi 2 mungkin karena digit akhir dan awal sama-sama 1; lima sel menjadi 10101.
- Selisih minimal 3 membuat pola tidak tumpang tindih.

Dalam setiap irisan yang konsisten, hitung posisi yang benar-benar dipaksa (gabungan rentang), bukan tiga kali banyak kemunculan bila ada tumpang tindih. Sisa sel bebas memberi pangkat 2.

Contoh panjang 5: ada tiga posisi awal bagi 101, masing-masing mempunyai $2^2=4$ string. Irisan posisi 1 dan 3 berukuran 1, irisan bersebelahan kosong. Tidak ada irisan tiga. Jadi total string yang memuat 101 adalah $3\cdot4-1=11$.

## RDI06.09 — Identitas kombinatorial dan pembuktian dua cara

### Menghitung objek sama dengan dua metode

Pembuktian kombinatorial bukan sekadar menguji contoh kecil. Kita mendefinisikan himpunan $S$, lalu menunjukkan dua ekspresi berbeda menghitung semua anggota $S$ secara tepat. Karena keduanya sama dengan $|S|$, kedua ekspresi sama.

Pertama: simetri

```math
\binom nk=\binom n{n-k}.
```

Pemetaan sebuah subset berukuran $k$ ke komplemennya dalam himpunan $n$ unsur bijektif dengan subset ukuran $n-k$.

Kedua: identitas Pascal. Pilih $k$ unsur dari $n$ unsur dan tetapkan satu unsur khusus. Setiap subset atau memuat unsur tersebut (pilih $k-1$ dari $n-1$ sisanya), atau tidak memuatnya (pilih $k$).

```math
\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}.
```

Bukti berlaku untuk $n\ge1$ dan $0\le k\le n$ bila kombinasi di luar rentang bernilai nol. Inilah dasar menghitung segitiga Pascal.

### Identitas Vandermonde

Pilih $k$ unsur dari gabungan dua himpunan saling lepas berukuran $r$ dan $s$.

Menghitung langsung memberi $\binom{r+s}{k}$. Mengelompokkan berdasarkan jumlah $j$ yang dipilih dari himpunan pertama memberi

```math
\binom{r+s}{k}
=\sum_{j=0}^{k}\binom rj\binom s{k-j}.
```

Konvensi nol untuk pilihan di luar rentang memastikan suku yang tidak mungkin tidak menyumbang.

Contoh pilih tiga dari dua kelompok ukuran 2 dan 4:

```math
\binom63=\binom20\binom43+
\binom21\binom42+\binom22\binom41
=4+12+4=20.
```

### Menandai anggota terpilih

Hitung pasangan $(A,a)$, dengan $A$ subset himpunan $n$ unsur dan $a\in A$ merupakan anggota yang ditandai.

Berdasarkan ukuran A, jumlah pasangan adalah $\sum_{k=1}^n k\binom nk$.

Berdasarkan penanda lebih dahulu, ada $n$ pilihan a, lalu seluruh $n-1$ unsur lainnya bebas masuk A atau tidak. Jadi

```math
\sum_{k=1}^n k\binom nk=n2^{n-1},\qquad n\ge1.
```

Variasi dua penanda terurut berbeda: pilih dua anggota yang akan ditandai dan kelompok lain bebas. Maka

```math
\sum_{k=2}^n k(k-1)\binom nk=n(n-1)2^{n-2},
\qquad n\ge2.
```

Kita dapat membuktikan keduanya secara aljabar dengan menurunkan $(1+x)^n$ satu atau dua kali, lalu memasukkan $x=1$. Karena polinom berhingga, turunan tidak membutuhkan pertukaran limit deret. Bukti kombinatorial menjelaskan arti faktor penanda.

Identitas lain: pilih subset ukuran r, lalu tandai subset ukuran k di dalamnya, $0\le k\le r\le n$. Kalau pilih subset r dulu hasil $\binom nr\binom rk$. Kalau pilih k yang ditandai dulu, lalu $r-k$ dari sisa, hasil $\binom nk\binom{n-k}{r-k}$. Jadi kedua ekspresi sama.

### Jumlah koefisien dan pembatalan tanda

Mempartisi semua subset berdasarkan ukuran memberi

```math
\sum_{k=0}^n\binom nk=2^n.
```

Menghitung subset berukuran genap dan ganjil: untuk $n\ge1$, pilih unsur khusus. Operasi memasukkan unsur itu jika absen dan mengeluarkannya jika hadir mengubah paritas ukuran. Operasi tersebut involusi tanpa titik tetap dan memberi bijeksi antara kelompok genap dan ganjil.

Maka kedua kelompok sama besar, yaitu $2^{n-1}$. Sehingga

```math
\sum_{k=0}^n(-1)^k\binom nk=0,\qquad n\ge1.
```

Untuk $n=0$, satu subset kosong berukuran genap; jumlah berganti tanda bernilai 1. Jangan memasukkan $n=0$ ke rumus yang menuntut unsur khusus.

### Hockey-stick dan urutan penggabungan

Identitas berbentuk segitiga Pascal dikenal sebagai *hockey-stick identity*, dinamai dari bentuk pilihan diagonal dan ujungnya.

```math
\sum_{j=r}^{n}\binom jr=\binom{n+1}{r+1},\qquad 0\le r\le n.
```

Bukti: pilih subset $r+1$ dari $\{1,\ldots,n+1\}$. Jika unsur terbesarnya $j+1$, maka pilih $r$ unsur dari $\{1,\ldots,j\}$. Nilai maksimum unik, dan rentang j adalah r sampai n. Aturan jumlah menyelesaikan.

Contoh pilih tiga dari 6 unsur: $\binom63=\binom22+\binom32+\binom42+\binom52=1+3+6+10=20$.

Untuk pemisahan tiga kelompok ukuran $a,b,c$ dengan $a+b+c=n$, kita juga dapat menghitung berdasarkan kelompok yang didahulukan:

```math
\binom na\binom{n-a}b
=\binom n{a+c}\binom{a+c}a
=\binom n{a,b,c}.
```

Sisi pertama memilih A lalu B; sisi kedua menentukan gabungan A∪C lalu A di dalamnya. Keduanya menetapkan seluruh partisi yang sama.

### Identitas faktorial melalui posisi terakhir yang tidak tetap

Untuk $n$ objek berbeda yang ditempatkan dalam permutasi, perhatikan posisi terbesar $k$ yang tidak tetap. Jika seluruh posisi tetap, ada tepat satu permutasi.

Jika posisi terbesar yang tidak tetap adalah k, posisi $k+1,\ldots,n$ harus tetap; permutasi pada $1,\ldots,k$ mempunyai $\pi(k)\ne k$. Ada $k-1$ pilihan untuk citra $\pi(k)$, lalu $(k-1)!$ susunan sisa. Maka

```math
n!=1+\sum_{k=1}^n(k-1)(k-1)!.
```

Bukti lain: $(k-1)(k-1)!=k!-(k-1)!$, sehingga jumlah meneleskop menjadi $n!-1$. Pembuktian kombinatorial mengajarkan cara membagi ruang berdasarkan posisi kesalahan terakhir, yang juga berguna saat merancang keadaan rekursif.

### Dua warna pada graf lengkap

Contoh pengayaan pencacahan ganda dari keluarga masalah K6 Ch14: warnai setiap sisi graf lengkap enam verteks dengan salah satu dari dua warna. Kita akan membuktikan sekurang-kurangnya dua segitiga monokromatik (semua sisinya satu warna).

Di setiap verteks, terdapat lima sisi keluar, dengan $r$ merah dan $b=5-r$ biru. Jumlah pasangan sisi yang bertemu pada verteks dan berbeda warna adalah $rb\le6$ karena produk maksimum untuk bilangan bulat berjumlah 5 terjadi pada 2 dan 3.

Total pasangan sisi bertemu dan berbeda warna dalam seluruh graf paling banyak $6\cdot6=36$.

Setiap pasangan seperti itu menentukan tepat satu segitiga dengan menghubungkan kedua ujung lain. Sebuah segitiga campur warna dalam pewarnaan dua warna memiliki tepat dua sudut dengan warna kedua sisi yang bertemu berbeda. Karena itu jumlah segitiga campur warna paling banyak 18.

Total segitiga $\binom63=20$, maka minimal dua monokromatik.

Pembuktian tidak membutuhkan pencarian semua pewarnaan yang mungkin. Kita menghitung pasangan sisi berbeda warna, lalu menggunakan pemetaan dua-ke-satu ke segitiga campur warna. Ini contoh konkret bagaimana pencacahan mengubah klaim keberadaan menjadi argumen yang ketat.

## Latihan bertingkat

Tentukan peran label, urutan, dan syarat terlebih dahulu. Jika menggunakan pembagian, nyatakan ukuran serat yang konstan.

### Tingkat A — Multinomial

**1.** Alokasikan 10 tugas berbeda pada tiga tim berlabel dengan ukuran 2,3,5. Hitung.

**2.** Alokasikan delapan objek berbeda ke tiga kelompok tidak berlabel dengan ukuran 2,3,3. Jelaskan pembagian tambahan.

**3.** Hitung string panjang 7 dengan tepat tiga A, dua B, dua C.

**4.** Hitung semua tipe frekuensi string panjang 7 atas tiga simbol. Bedakan jawaban ini dari soal 3 dan jumlah semua string.

**5.** String terdiri dari huruf dalam kata MATEMATIKA. Hitung jumlah susunan berbeda tanpa label pada huruf yang sama.

**6.** Banyak jalur monoton dari $(1,1,1)$ ke $(3,4,2)$ dengan langkah positif satu per sumbu?

**7.** Banyak pohon berlabel pada 6 verteks dengan derajat masing-masing ditetapkan $(3,3,1,1,1,1)$? Berapa bila dua label derajat 3 belum ditentukan?

**8.** Cari koefisien $x^2y^3$ pada $(3x-2y)^5$.

**9.** Cari koefisien $a^2bc$ pada $(a+2b+3c)^4$.

**10.** Cari koefisien $x^4y^6$ pada $(x^2+2y^3)^4$. Mengapa koefisien $x^3y^6$ nol?

**11.** Berapa monomial berbeda dalam $(a+b+c+d)^5$ setelah penggabungan, dan berapa jumlah koefisiennya?

**12.** Buktikan $(x+y+z)^5\equiv x^5+y^5+z^5\pmod5$ bagi bilangan bulat x,y,z menggunakan multinomial.

### Tingkat B — Pencacahan campuran

Untuk soal 13–17, terdapat enam jenis token, masing-masing memiliki empat varian berbeda. Pilih tiga token berbeda tanpa urutan.

**13.** Berapa hasil dengan tiga jenis berbeda?

**14.** Berapa hasil dengan dua dari satu jenis dan satu dari jenis lain?

**15.** Berapa hasil ketika semua token sejenis?

**16.** Jumlahkan jawaban 13–15 dan cocokkan dengan jumlah seluruh hasil.

**17.** Berapa hasil dengan tiga jenis berturut-turut (jenis 1 sampai 6, tanpa melingkar), dan varian ketiganya sama?

**18.** Empat benda berbeda dimasukkan pada tiga kotak berlabel, tanpa batas kapasitas. Hitung. Bagaimana jika bendanya identik?

**19.** Empat objek berbeda dibagikan ke enam kotak berlabel, kapasitas satu. Hitung. Bagaimana jika objek identik?

**20.** Pilih 4 token dari 5 jenis dan masing-masing 2 varian. Tepat dua jenis harus digunakan, masing-masing dua token. Hitung. Apakah memilih urutan jenis lalu membagi dua sah?

### Tingkat C — Pigeonhole dan protokol

**21.** Di antara 46 objek berkategori salah satu dari 9 kategori, berapa minimal anggota suatu kategori yang dijamin?

**22.** Berapa minimal objek untuk menjamin 7 objek berada di satu dari 6 kategori, dengan tidak ada batas kapasitas?

**23.** Ada 2000 objek berbeda dengan kode biner 8 digit. Berapa minimal jumlah objek yang berbagi suatu kode yang dijamin?

**24.** Tunjukkan bahwa dari 18 bilangan bulat harus ada dua dengan selisih kelipatan 17.

**25.** Tunjukkan bahwa dari 9 bilangan berbeda dalam $1,\ldots,16$ ada dua yang hasil baginya pangkat positif 2.

**26.** Ada 10 bilangan bulat positif, masing-masing tidak melebihi 50. Buktikan ada dua subset posisi berbeda dengan jumlah sama, lalu jelaskan bagaimana memperoleh dua subset tak kosong yang saling lepas.

**27.** Dalam graf sederhana tak berarah pada 10 verteks, mengapa dua verteks memiliki derajat sama?

**28.** Matriks diwarnai dengan tiga warna, mempunyai empat kolom dan 19 baris. Buktikan ada persegi panjang satu warna.

**29.** Protokol menyembunyikan satu dari $k=3$ token dan mengirim dua dalam urutan. Untuk $N=9$ token, buktikan tidak mungkin selalu berhasil.

**30.** Untuk $k=3,N=8$, buktikan kondisi Hall melalui derajat graf dan simpulkan bahwa pengodean eksak secara teori ada.

**31.** Pada protokol tiga jenis dan lima residu yang dijelaskan di bab, pengirim menerima P1, P4, Q2, R0. Tentukan sinyal, gunakan urutan jenis P<Q<R, lalu dekode.

**32.** Prinsip pigeonhole membuktikan bahwa dua subset mempunyai jumlah sama. Apakah prinsip itu membuktikan pencarian pasangan selalu dapat dilakukan jauh lebih cepat daripada memeriksa semua subset? Jelaskan.

### Tingkat D — Inklusi–eksklusi

**33.** Sebuah ruang mempunyai 100 objek. Himpunan A berisi 30, B 49, irisan 19. Hitung gabungan dan jumlah di luar gabungan.

**34.** Tiga himpunan masing-masing mempunyai 15,20,23 unsur. Ukuran irisan AB=5, AC=7, BC=8, ABC=3. Hitung gabungan.

**35.** Hitung string panjang 6 dari alfabet 3 simbol yang memuat ketiganya.

**36.** Hitung solusi $x+y+z=7$ dengan $0\le x,y,z\le3$.

**37.** Hitung $D_3$ dan $D_5$ melalui formula derangement.

**38.** Berapa permutasi enam objek yang mempunyai tepat dua titik tetap?

**39.** Hitung surjeksi dari 4 objek ke 3 keluaran; lalu hitung pembagian empat objek tersebut ke tiga kelompok tak berlabel dan tak kosong.

**40.** Hitung $\varphi(90)$ melalui faktor prima berbeda.

**41.** Dengan inklusi–eksklusi, hitung banyak komposit pada interval 2 sampai 24, lalu jumlah prima.

**42.** Hitung jalur monoton dari $(0,0)$ ke $(3,3)$ yang tidak melewati $(1,1)$.

**43.** Hitung string biner panjang 4 yang mengandung pola 010. Perhatikan kemungkinan tumpang tindih.

### Tingkat E — Bukti kombinatorial

**44.** Buktikan $\binom n3=\binom n{n-3}$ untuk $n\ge3$ dengan bijeksi.

**45.** Buktikan identitas Pascal dengan mempartisi subset menurut apakah suatu elemen khusus terpilih.

**46.** Gunakan Vandermonde untuk menghitung $\sum_{j=0}^3\binom4j\binom5{3-j}$.

**47.** Gunakan argumen penanda untuk memperoleh nilai $\sum_{k=1}^6k\binom6k$; lalu, sebagai cek, gunakan turunan polinom.

**48.** Buktikan bahwa untuk $n\ge1$, banyak subset berukuran genap sama dengan ganjil.

**49.** Hitung $\binom33+\binom43+\binom53+\binom63$, menggunakan unsur terbesar sebuah subset.

**50.** Buktikan $n!=1+\sum_{k=1}^n(k-1)(k-1)!$ dengan partisi permutasi berdasarkan posisi terbesar yang tidak tetap. Verifikasi untuk $n=4$.

## Evaluasi bab

Setiap butir 4 poin: 1 poin model, 2 penalaran, 1 hasil. Target 32/40 dan minimal 3 poin pada E3, E5, E7, E8, E10.

**E1.** Dari sembilan modul berbeda, buat kelompok berlabel A,B,C berukuran 4,3,2. Hitung dengan koefisien multinomial dan buktikan aturan serat.

**E2.** Cari koefisien $x^3y^2z$ dalam $(x-2y+4z)^6$. Berapa jumlah semua koefisien jika peubah diset 1, dan mengapa berbeda dari banyak monomial?

**E3.** Ada empat jenis token dengan masing-masing empat varian. Pilih empat token berbeda. Hitung subset dengan pola frekuensi $(2,1,1)$ dan pola $(2,2)$. Jelaskan mengapa tidak boleh menghitung pasangan jenis pada pola kedua secara berurutan tanpa koreksi.

**E4.** Pilih 25 bilangan berbeda dari $1,\ldots,48$. Buktikan dua bilangan mempunyai hasil bagi pangkat positif 2. Nyatakan secara tepat fungsi pigeonhole.

**E5.** Pada protokol menyembunyikan satu dari $k$ token yang diterima, buktikan syarat perlu dan cukup $N\le k!+k-1$ bagi eksistensi pengodean injektif, untuk $N\ge k\ge1$. Untuk arah cukup gunakan sisi graf bipartit dan Hall, serta jelaskan bagaimana decoder memulihkan token.

**E6.** Hitung string biner panjang 6 yang memuat substring 101. Periksa semua pasangan posisi awal, konsistensi tumpang tindih, dan irisan tiga yang mungkin.

**E7.** Buktikan inklusi–eksklusi melalui indikator keanggotaan. Gunakan untuk menghitung solusi $u+v+w+t=9$, setiap variabel antara 0 dan 3 (inklusif).

**E8.** Turunkan derangement $D_n$ dan surjeksi $n$-ke-$m$ menggunakan keluarga himpunan pelanggaran yang berbeda. Hitung $D_6$ dan surjeksi dari lima ke empat.

**E9.** Turunkan formula $\varphi(n)$ dengan faktor prima yang berbeda, lalu hitung $\varphi(84)$. Mengapa eksponen prima tidak muncul sebagai faktor tambahan dalam produk selain melalui n?

**E10.** Beri bukti penanda untuk $\sum_{k=2}^n k(k-1)\binom nk$. Hitung nilainya untuk $n=7$, dan jelaskan bagaimana memilih penanda tidak terurut mengubah identitas.

## Pembahasan latihan

### Tingkat A

**1.** Tim berlabel dan ukuran ditetapkan. Ada $10!/(2!3!5!)=2520$ alokasi.

**2.** Jumlah berlabel $8!/(2!3!3!)=560$. Dua kelompok ukuran tiga dapat dipertukarkan tanpa mengubah hasil, tiap partisi dua penamaan. Hasil 280.

**3.** Susun semua posisi dengan frekuensi tertentu: $7!/(3!2!2!)=210$.

**4.** Tipe adalah tuple frekuensi $(a,b,c)$ nonnegatif berjumlah 7. Ada $\binom92=36$ tipe. Soal 3 menghitung string untuk satu tipe tertentu, sedangkan seluruh string panjang 7 atas tiga simbol ada $3^7=2187$.

**5.** MATEMATIKA terdiri dari 10 huruf: A tiga kali, M dua, T dua, E satu, I satu, K satu. Hasil $10!/(3!2!2!)=151200$.

**6.** Selisih koordinat $(2,3,1)$, setiap jalur menggunakan frekuensi tersebut. Hasil $6!/(2!3!1!)=60$.

**7.** Kode Prüfer panjang 4, label 1 dan 2 muncul masing-masing dua kali, lainnya nol. $4!/(2!2!)=6$. Jika label derajat tiga bebas dipilih, ada $\binom62=15$ pilihan, total 90.

**8.** Pilih dua dari lima faktor yang menghasilkan 3x. Sisa tiga menghasilkan −2y. Koefisien $\binom52 3^2(-2)^3=10\cdot9\cdot(-8)=-720$.

**9.** Frekuensi $(2,1,1)$: $\binom4{2,1,1}1^2\cdot2\cdot3=12\cdot6=72$.

**10.** Perlu dua faktor $x^2$ dan dua faktor $2y^3$. Koefisien $\binom42\,2^2=24$. Pangkat x selalu genap, sehingga monomial x berpangkat 3 tidak muncul.

**11.** Monomial: solusi empat pangkat nonnegatif berjumlah 5, yaitu $\binom83=56$. Jumlah koefisien: substitusi semua peubah 1, hasil $4^5=1024$.

**12.** Semua kontribusi pengeluaran dari lima faktor yang mencampur dua atau tiga peubah mempunyai frekuensi tiap peubah kurang dari 5. Pembilang 5! mengandung tepat satu faktor 5, sedangkan penyebut faktorial frekuensi tidak memilikinya. Karena koefisien bilangan bulat, ia habis dibagi 5. Tiga kasus murni dengan frekuensi (5,0,0) dan permutasi komponennya mempunyai koefisien 1. Maka kongruensi berlaku.

### Tingkat B

**13.** Pilih tiga jenis dari enam, satu varian per jenis: $\binom63\,4^3=20\cdot64=1280$.

**14.** Pilih jenis berulang, dua varian dari empat, jenis kedua dari lima, serta satu varian jenis kedua. Hasil $6\cdot6\cdot5\cdot4=720$.

**15.** Jenis dipilih enam cara dan tiga variannya $\binom43=4$ cara. Hasil 24.

**16.** Total $1280+720+24=2024=\binom{24}{3}$. Tiga pola frekuensi ini saling lepas dan lengkap.

**17.** Tiga jenis berturut-turut memiliki $6-3+1=4$ blok. Varian sama dipilih 4 cara. Hasil 16.

**18.** Benda berbeda: tiga pilihan wadah bagi masing-masing, $3^4=81$. Benda identik: tuple isi tiga kotak berjumlah 4, $\binom62=15$.

**19.** Benda berbeda: $P(6,4)=360$. Benda identik: $\binom64=15$.

**20.** Pilih dua jenis dari lima, masing-masing harus mengambil seluruh dua varian: $\binom52=10$. Jika memilih jenis secara berurutan, ada $5\cdot4=20$ deskripsi, tepat dua untuk setiap pasangan jenis, sehingga pembagian dua sah.

### Tingkat C

**21.** Pembulatan atas $46/9$ adalah 6. Jika tiap kategori paling banyak 5, total paling banyak 45, kontradiksi.

**22.** $6(7-1)+1=37$. Dengan 36 objek kategori berisi enam masing-masing masih mungkin, jadi batas minimal.

**23.** Ada $2^8=256$ kode. $\lceil2000/256\rceil=8$. Setidaknya delapan objek berbagi satu kode.

**24.** Peta ke residu modulo 17. Ada 17 residu; 18 bilangan memaksa satu residu diulang. Selisih dua bilangan itu habis dibagi 17.

**25.** Tuliskan setiap angka unik $2^j u$ dengan u ganjil. Ada delapan nilai ganjil 1,3,...,15. Dua dari sembilan bilangan punya bagian ganjil sama; karena angka berbeda, pangkat 2 berbeda. Hasil bagi yang besar terhadap kecil merupakan pangkat positif 2.

**26.** Sepuluh posisi memiliki $2^{10}=1024$ subset. Jumlah antara 0 dan 500, sehingga paling banyak 501 nilai. Dua subset berbeda mempunyai jumlah sama. Hilangkan irisan dari masing-masing; jumlah sisa tetap sama. Karena semua bilangan positif dan subset awal berbeda, tidak mungkin salah satu sisa kosong kecuali keduanya kosong, yang bertentangan dengan perbedaan subset. Maka dua subset sisa tak kosong dan lepas.

**27.** Nilai derajat pada interval 0–9. Tetapi bila ada derajat 9, semua verteks lain punya setidaknya satu tetangga, sehingga derajat 0 absen. Bila derajat 9 absen, juga paling banyak 9 kemungkinan. Sepuluh verteks memberi tabrakan derajat.

**28.** Pada empat kolom dengan tiga warna, setiap baris memiliki dua sel berwarna sama. Pilih satu pasangan kolom secara deterministik dan catat warnanya. Ada $\binom42\cdot3=18$ label. Sembilan belas baris membuat dua label cocok, membentuk empat sudut persegi panjang sewarna.

**29.** Jumlah pesan masuk $\binom93=84$; sinyal urutan dua token berbeda $9\cdot8=72$. Injeksi mustahil karena lebih banyak pesan dibanding sinyal.

**30.** Untuk $N=8,k=3$, setiap subset kiri memiliki $3!=6$ sinyal sah dan setiap sinyal kanan bertetangga dengan $8-2=6$ subset. Setiap kelompok S dari verteks kiri mempunyai $6|S|$ sisi ke tetangganya, paling banyak 6 per tetangga. Maka $|N(S)|\ge|S|$, kondisi Hall. Ada pencocokan meliputi kiri. Sinyal unik untuk setiap subset, sehingga penerima dapat memulihkan subset dan token yang tidak tampak.

**31.** Antara P4 dan P1, arah dari 4 ke 1 berjarak 2 modulo 5. Tunjukkan P4 dahulu dan sembunyikan P1. Q2 dan R0 dikirim dalam urutan menurun, yaitu R0 lalu Q2, untuk mengirim jarak 2. Sinyal $(P4,R0,Q2)$. Decoder menafsirkan jenis P dan $(4+2)\bmod5=1$, jadi P1.

**32.** Tidak. Prinsip tersebut menyatakan bahwa saksi ada, tetapi tidak menentukan waktunya untuk menemukan. Kita mungkin merancang algoritma lain yang memanfaatkan struktur, namun bukti jumlah objek dan jumlah tempat saja tidak membatasi biaya pencarian secara efisien.

### Tingkat D

**33.** Gabungan $30+49-19=60$. Komplemen dalam ruang 100 objek berjumlah 40.

**34.** $15+20+23-5-7-8+3=41$.

**35.** Total $3^6=729$. Hilangkan string yang absen satu simbol, tambahkan kembali string yang absen dua simbol. Yang absen semua tiga tidak ada karena panjang 6. Hasil $729-3\cdot2^6+3\cdot1=540$.

**36.** Semua solusi nonnegatif $\binom92=36$. Untuk tiap variabel minimal 4, kurangi 4, tersisa 3; ukuran pelanggaran $\binom52=10$. Dua pelanggaran sekaligus mustahil. Hasil $36-30=6$.

**37.** $D_3=6-3\cdot2+3-1=2$. Untuk lima:

```math
D_5=120-120+60-20+5-1=44.
```

**38.** Pilih dua posisi tetap, derangement empat sisanya. $\binom62 D_4=15\cdot9=135$.

**39.** Surjeksi $3^4-3\cdot2^4+3=81-48+3=36$. Setiap partisi ke tiga kelompok tidak kosong punya $3!=6$ pelabelan, sehingga 6 kelompok-partisi.

**40.** $90=2\cdot3^2\cdot5$. Totien $90(1-1/2)(1-1/3)(1-1/5)=24$.

**41.** Prima sampai $\sqrt{24}$ ialah 2 dan 3. Kelipatan komposit pertama sebanyak $\lfloor24/2\rfloor-1=11$, kedua 7. Irisan kelipatan 6 adalah 4. Komposit $11+7-4=14$. Dari 23 bilangan terdapat $23-14=9$ prima.

**42.** Semua jalur $\binom63=20$. Lewat $(1,1)$: $\binom21\binom42=2\cdot6=12$. Tidak lewat titik itu: 8.

**43.** Ada dua posisi awal, masing-masing memaksa tiga sel dan menyisakan satu sel bebas, jadi dua string per posisi. Jika keduanya terjadi, posisi 2 harus 1 dari kemunculan pertama dan 0 dari kemunculan kedua, kontradiksi. Irisan kosong. Total 4.

### Tingkat E

**44.** Ambil himpunan S dengan n unsur. Komplemen dari setiap 3-subset adalah $(n-3)$-subset. Komplemen kedua kali kembali ke subset semula. Jadi pemetaan bijektif, kedua jumlah sama.

**45.** Tetapkan satu unsur u. Subset k mempunyai dua kasus terpisah: memuat u (ambil k−1 dari n−1 lainnya) atau tidak (ambil k dari n−1). Jumlah kasus sama dengan semua k-subset, maka Pascal berlaku.

**46.** Sudah ada dua kelompok saling lepas ukuran 4 dan 5. Pilih 3 dari gabungan 9, lalu hitung juga menurut jumlah pilihan dari kelompok pertama. Hasil $\binom93=84$.

**47.** Hitung semua subset dari enam unsur dengan satu anggota ditandai. Pilih anggota pertama 6 cara, tiap lima unsur lain bebas ikut atau tidak, $6\cdot2^5=192$. Cek dengan menurunkan $(1+x)^6$ dan memasukkan $x=1$, menghasilkan $6(1+1)^5=192$.

**48.** Pilih satu unsur khusus, mungkin karena $n\ge1$. Pemetaan toggle menambah unsur tersebut jika absen dan menghapus jika hadir. Toggle dua kali mengembalikan subset asal, dan paritas ukuran berubah. Maka bijeksi antara kelompok genap dan ganjil, keduanya mempunyai $2^{n-1}$ objek.

**49.** Pertimbangkan semua 4-subset dari himpunan tujuh unsur. Ukuran terbesar mungkin 4,5,6,7. Jika unsur terbesar $j+1$, pilih tiga unsur lebih kecil dari j unsur, menghasilkan suku yang diminta. Total $\binom74=35$. Cek $1+4+10+20=35$.

**50.** Satu permutasi seluruhnya tetap. Untuk lainnya, posisi non-tetap terbesar k unik. Posisi lebih besar sudah tetap; pada k, pilih citra bukan k dari k−1 kemungkinan, kemudian permutasikan sisa k−1 bebas. Total kasus $(k-1)(k-1)!$. Jumlah seluruh kasus menjadi identitas. Untuk n=4: $1+0+1+4+18=24$.

## Pembahasan evaluasi

**E1.** Total daftar berlabel $9!$. Bagi daftar menjadi tiga blok ukuran 4,3,2. Setelah mengabaikan urutan internal, setiap alokasi mempunyai tepat $4!3!2!$ daftar asal, karena setiap blok dapat diurutkan bebas secara independen. Aturan serat memberi $9!/(4!3!2!)=1260$.

**E2.** Frekuensi $(3,2,1)$ memberi $\binom6{3,2,1}(-2)^2\cdot4=60\cdot16=960$. Jumlah koefisien dengan substitusi 1 adalah $(1-2+4)^6=3^6=729$. Monomial berbeda berjumlah $\binom82=28$, karena tiap triple pangkat nonnegatif berjumlah 6 memberi satu monomial dengan koefisien nonnol. Jumlah koefisien mempertimbangkan tanda dan bobot; bukan jumlah tipe pangkat.

**E3.** Pola $(2,1,1)$: pilih jenis berulang 4, pilih dua dari empat variannya 6, pilih dua dari tiga jenis lain 3, lalu satu dari empat varian masing-masing $4^2$. Hasil $4\cdot6\cdot3\cdot16=1152$. Pola $(2,2)$: pilih dua jenis dari empat, lalu masing-masing dua varian, hasil $\binom42\binom42^2=216$. Kedua jenis pada pola kedua mempunyai peran sama; pemilihan berurutan menghitung tiap subset dua kali. Pada pola pertama jenis berulang justru dapat dibedakan dari jenis tunggal.

**E4.** Fungsi dari bilangan terpilih ke bagian ganjilnya: tulis $a=2^ju$ dengan u ganjil, lalu $f(a)=u$. Ada paling banyak 24 nilai ganjil pada 1..48, tetapi ada 25 bilangan berbeda. Maka dua berbagi u. Pangkatnya berbeda karena bilangan berbeda. Rasio kontribusi u batal dan menjadi $2^{|i-j|}$ dengan eksponen positif.

**E5.** Ruang pesan $\binom Nk$ dan sinyal $P(N,k-1)$; rasio jumlah $ (N-k+1)/k!$. Jika lebih dari 1, tidak ada injeksi. Jadi perlu $N\le k!+k-1$. Untuk arah cukup, buat graf subset/sinyal, sisi berarti token dalam sinyal anggota subset. Setiap kiri memiliki $k!$ tetangga, kanan $N-k+1$. Bagi setiap himpunan kiri S, $k!|S|\le(N-k+1)|N(S)|$. Bila syarat batas dipenuhi, $|S|\le|N(S)|$. Kondisi Hall menjamin pencocokan semua kiri. Pengirim menggunakan sinyal yang dipasangkan dengan subset; penerima menginvers pencocokan dan mengambil token yang tidak ditampilkan. Untuk $k=1$, batasnya N=1; sinyal kosong cukup membedakan satu-satunya subset.

**E6.** Posisi awal 1..4 dan setiap kemunculan memaksa tiga sel, jadi 8 string per posisi; jumlah tunggal 32. Pasangan posisi berjarak 1 konflik. Pasangan jarak 2 adalah (1,3) dan (2,4), masing-masing memaksa 5 sel sehingga ukuran dua string. Pasangan jarak 3 adalah (1,4), memaksa seluruh 6 sel tanpa tumpang tindih sehingga ukuran 1. Tidak ada tiga posisi awal tanpa pasangan berjarak 1, maka irisan tiga kosong. Inklusi–eksklusi memberi $32-2-2-1=27$ string.

**E7.** Indikator gabungan $1-\prod_i(1-I_i)$. Distribusikan produk, hapus suku kosong, lalu jumlahkan atas seluruh objek; indikator irisan menjadi kardinalitas irisan, dengan tanda $(-1)^{|I|+1}$. Untuk masalah batas atas: tanpa batas ada $\binom{12}3=220$. Satu variabel minimal 4 menyisakan 5, memberi $\binom83=56$; ada empat pilihan variabel. Dua pelanggaran menyisakan 1, memberi $\binom43=4$; ada enam pasangan. Tiga pelanggaran membutuhkan minimal 12>9, sehingga kosong. Hasil $220-4\cdot56+6\cdot4=20$.

**E8.** Derangement: pelanggaran $A_i$ adalah permutasi yang membuat posisi i tetap; irisan j posisi tetap memiliki $(n-j)!$ permutasi, sehingga $D_n=\sum_{j=0}^n(-1)^j\binom nj(n-j)!$. Hitung $D_6=720-720+360-120+30-6+1=265$.

Surjeksi: pelanggaran $B_i$ adalah fungsi total yang tidak memakai keluaran i; irisan j keluaran hilang memiliki $(m-j)^n$ fungsi. Jumlah surjeksi $\sum_{j=0}^m(-1)^j\binom mj(m-j)^n$. Dari lima ke empat: $4^5-4\cdot3^5+6\cdot2^5-4=1024-972+192-4=240$.

Keduanya menggunakan pola tanda yang sama tetapi ukuran irisan berbeda karena objek dan syarat berbeda.

**E9.** Residu yang tidak relatif prima berada dalam gabungan kelipatan prima pembagi n. Untuk kumpulan prima berbeda I, irisan kelipatan memiliki ukuran $n/\prod_{i\in I}p_i$ karena produk membagi n. Komplemen melalui inklusi–eksklusi memberi $n\prod_i(1-1/p_i)$. Faktor prima berulang tidak memberikan kondisi keterbagian baru: a tidak relatif prima jika satu faktor prima membaginya, tak perlu semua pangkat. $84=2^2\cdot3\cdot7$, jadi $\varphi(84)=84(1-1/2)(1-1/3)(1-1/7)=24$.

**E10.** Definisikan himpunan triple $(A,a,b)$ dengan A subset n unsur dan dua penanda berbeda terurut $(a,b)$ di A. Kelompok berdasar ukuran k memberi $k(k-1)\binom nk$. Pilih penanda dahulu: $n(n-1)$ cara; sisa n−2 anggota bebas ikut atau tidak, memberi $n(n-1)2^{n-2}$ untuk $n\ge2$. Untuk 7, hasil $7\cdot6\cdot2^5=1344$. Jika penanda tidak terurut, setiap pasangan berbeda mempunyai tepat dua urutan. Faktor keduanya dibagi 2, memberi $\sum_{k=2}^n\binom k2\binom nk=\binom n2\,2^{n-2}$.

## Sumber dan cakupan

- [K6] Eric Lehman, F. Thomson Leighton dan Albert R. Meyer, [*Mathematics for Computer Science*](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), revisi 18 Mei 2015. Bagian aktual yang dipakai: §§14.6–14.10, pp564–591, dan keluarga latihan §§14.6–14.10 pp602–624. Lingkup meliputi pemisahan, multiset, teorema multinomial, derajat pohon, jalur kisi, frekuensi kartu, pigeonhole dan pengodean terbatas, pembuktian Hall, inklusi–eksklusi indikator, derangement, totien dan penghitungan prima, substring tumpang tindih, bukti Pascal/Vandermonde, identitas penanda, dan faktorial. Rincian alokasi sumber tidak berarti menyalin soal asli.
- Contoh, latihan, evaluasi dan penyelesaiannya menggunakan soal orisinal. Protokol 15 token dengan tiga jenis dan lima residu merupakan contoh pedagogis yang berbeda dari permainan 52 kartu K6. Rumus batas dan pembuktian umum graf disertakan agar syarat keberadaan dan metode eksplisit tidak tertukar.
- Konsep dasar graf, fungsi, modular, rekursi dan deret eksponensial yang telah diajarkan sebelumnya digunakan sebagai pengetahuan prasyarat. Teknik di sini berfokus pada pencacahan serta hubungan dengan representasi informasi; tidak mengklaim pengoptimalan algoritma atau keamanan sistem kriptografi.

**Checklist:** Saya bisa menghitung pola frekuensi dan koefisien, menemukan pemetaan yang menunjukkan tabrakan, membedakan bukti keberadaan dari konstruksi, menggunakan Hall dengan syarat derajat yang tepat, membangun inklusi–eksklusi dari indikator, dan membuktikan identitas melalui dua cara menghitung objek yang sama.

