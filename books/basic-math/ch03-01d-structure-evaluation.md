# Bab 3.1 D — Struktur ekspresi, faktor bersama, dan evaluasi rumus

> **Tujuan:** membaca sebuah ekspresi pada tingkat struktur yang tepat, mengenali faktor bersama bahkan ketika tersembunyi dalam kurung, membedakan koefisien numerik dari koefisien relatif, serta mengevaluasi rumus yang berasal dari berbagai bidang sambil memelihara domain, satuan, asumsi, dan ketepatan hasil.

Prasyarat: [Bab 1.1](ch01-01-language.md) tentang bahasa aljabar, [Bab 1.3 A](ch01-03-equations.md) tentang persamaan, [Bab 1.3 B](ch01-03b-models.md) tentang model, serta [Bab 3.1 A–C](ch03-01-polynomials.md) tentang polinomial dan identitas.

Kita kembali ke beberapa konsep awal dengan soal yang lebih kaya; kita belum memasuki faktorisasi lengkap atau kalkulus.

**Sumber utama:** R2, Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §4.2 hlm. 198–206 (sebelum §4.3) dan §4.3 hlm. 206–214 (sebelum §4.4). Seluruh teks, latihan dan review diperiksa; halaman cetak 202, 204–206, 210–214 diperiksa visual. Jawaban sumber hlm. 259–262 diperiksa sebagai rujukan batas konvensi; tidak berarti paket penguasaan E4 sudah selesai. Contoh, perhitungan, keterampilan dan soal di sini dikembangkan sendiri, bukan terjemahan kumpulan soal. [Register rujukan](../../REFERENCES.md).

## 1. Membaca struktur: operasi yang terluar

Bayangkan sebuah paket berisi tiga kantong. Dua kantong masing-masing berisi $x$ benda dan empat benda tambahan; kantong ketiga berisi $y$ benda. Banyak semua benda dapat ditulis $2(x+4)+y$. Pertanyaannya bukan langsung “berapa nilainya?”, sebab kita belum menetapkan nilai $x$ atau $y$. Pertanyaan pertama adalah: apa struktur ekspresi tersebut?

Dari luar ke dalam:

| Tingkat | Yang dibaca |
|---|---|
| Seluruh bentuk | Jumlah $2(x+4)$ dan $y$. |
| Suku pertama | Hasil kali $2$ dengan $(x+4)$. |
| Faktor kedua | Jumlah $x$ dan $4$. |
| Suku kedua | $y$; suatu ekspresi tunggal. |

Kita dapat menghitung banyak benda sekaligus sebagai $2x+8+y$, tetapi bentuk baru itu mempunyai tiga suku terluar. Kesamaan nilai tidak mewajibkan kesamaan susunan tulisan. Sebuah ekspresi boleh berbentuk simbol tunggal: $11$, $z$, $-5$; tidak ada syarat harus mempunyai dua operand. $11+0$ dan $11\cdot1$ memperlihatkan bagaimana nilai yang sama dapat disebut melalui operasi. $\frac{x+2}{y-1}$ juga ekspresi, dengan syarat $y\ne1$.

Sebaliknya $9/0$ tidak memberi bilangan real; tulisan tersebut dapat dibicarakan sebagai bentuk sintaksis, namun tidak terdefinisi sebagai nilai. $u+3=9$ adalah **persamaan**, bukan ekspresi tunggal: ia menghubungkan dua ekspresi dan menyatakan klaim kesamaan.

Kata **ekspresi**, **evaluasi**, **operand**, **notasi**, **variabel**, **konstanta**, **persamaan**, serta **domain** telah diberi riwayat kata dan definisi di Bab 1.1; rujuk kartunya. Istilah **struktur** di sini berarti susunan yang menunjukkan operasi dan hubungan bagian-bagian; kata *structure* telah digunakan di pembahasan bahasa aljabar. Ini bukan nama operasi baru.

### Tanda kurang milik suku, bukan tanda yang dapat dibuang

Misalkan

```math
8p^4-3p^2-2p-9.
```

Jumlah formal yang setara adalah $8p^4+(-3p^2)+(-2p)+(-9)$. Dengan demikian sukunya $8p^4,-3p^2,-2p,-9$. Menghilangkan tanda negatif mengubah ekspresi. Sekarang perhatikan

```math
7m^2+4(m-2)^3-5mn(n+1).
```

Ada tiga suku terluar: $7m^2$, $4(m-2)^3$, dan $-5mn(n+1)$. Pada suku kedua, faktor $m-2$ muncul tiga kali. Pada suku ketiga, $-5,m,n,(n+1)$ adalah salah satu pemilihan faktor yang sah. Tanda plus di dalam $(n+1)$ bukan pemisah dua suku pada tingkat seluruh ekspresi.

### Kurung tunggal dan pengelompokan

Kita harus menyatakan **tingkat struktur** yang sedang dibaca.

\(w+6\) memiliki dua suku. Tulisan \((w+6)\) menunjuk satu kelompok yang di dalamnya terdapat dua suku. Jika kurung tidak memiliki operasi di luarnya, kurung dapat dihilangkan; kedua tulisan tetap memiliki dua suku. Menghitung satu kelompok yang ditulis bukan berarti kelompok tersebut adalah monomial.

Contoh pertama:

$(w+6)+(v-2)=w+v+4.$

- Sebelum membuka kurung, ada dua kelompok aditif terluar.
- Di dalam setiap kelompok ada dua suku.
- Sesudah kurung dibuka dan konstanta digabungkan, ada tiga suku dalam bentuk baku.

Contoh kedua:

$4+(w+6)=w+10.$

Sebelum membuka kurung ada dua kelompok. Setelah membuka kurung ada tiga kontribusi \(4,w,6\), kemudian dua suku setelah konstanta digabungkan.

Menyatakan tingkat struktur menghindarkan kebingungan antara jumlah kelompok, jumlah suku sebelum penggabungan, dan jumlah suku bentuk baku.

**Epistemologi:** pengelompokan adalah konvensi pembacaan tulisan; pemeliharaan nilai saat membuka kurung berasal dari hukum asosiasi/distribusi. Kita tidak membuktikan asosiasi dengan menghitung satu contoh. Kredit: R2 §4.2.2–4.2.7 hlm. 198–200 dan latihan hlm. 203–204; sumber juga menyajikan latihan kurung tunggal. Pembahasan tingkat eksplisit adalah perluasan orisinal.

## 2. Faktor: satu nilai, banyak pemecahan

Sebuah suku $-18a^3b$ dapat ditulis sebagai $(-18)a^3b$, $(-3)(6)a\cdot a\cdot b\cdot a$, atau $(-6a)(3a^2b)$. Semua benar karena perkalian asosiatif dan komutatif. Kita memilih pemecahan yang membantu tugas. Pada suku $-14$ pun terdapat pilihan $(-14)\cdot1$, $(-7)\cdot2$, atau $14\cdot(-1)$.

Tidak ada daftar terbatas semua pemecahan real; misalnya $-14=\frac{-14}{r}\cdot r$ bagi setiap real $r\ne0$. Saat mencari faktor bulat atau polinomial, kita menentukan jenis faktor yang diizinkan terlebih dahulu.

Perhatikan $6(x-4)^2(y+1)$. Salah satu daftar faktor adalah $6$, $(x-4)$, $(x-4)$, $(y+1)$. Daftar lain $2,3,(x-4)^2,(y+1)$. Suku ini mempunyai faktor yang sendiri merupakan ekspresi tidak sederhana. “Faktor” tidak berarti “huruf tunggal”.

**Faktor bersama** (*common factor*) berarti suatu ekspresi $F$ dapat dikalikan dengan ekspresi sisa untuk membentuk masing-masing suku yang dinilai, pada domain yang disepakati. Perkalian adalah operasi, faktor adalah unsur yang dikalikan; padanan sejarah istilah *factor* dan *product* dalam H6 berasal dari Bab 0.2. Jika $T_1=FA$, $T_2=FB$, maka

```math
T_1+T_2=FA+FB=F(A+B).
```

Distribusi bekerja dari kiri ke kanan maupun dari kanan ke kiri; kita tidak membagi dengan $F$. Bahkan jika nilai $F$ nol, identitas tetap berlaku. Ini awal intuisi faktorisasi; metode lengkap akan dipelajari pada Bab 3.2.

### Contoh 1: bilangan dan pangkat

Cari faktor bersama dari $18r^4s^2-30r^2s^3+42r^3s$.

- Untuk koefisien bulat, FPB dari $18,30,42$ adalah 6.
- Untuk $r$, eksponen minimum $2$; untuk $s$, minimum $1$. Semua suku mempunyai $r^2s$.
- Jadi $6r^2s$ adalah faktor bersama yang praktis.

Cek dengan pemecahan eksplisit:

```math
18r^4s^2=6r^2s(3r^2s),\quad
-30r^2s^3=6r^2s(-5s^2),\quad
42r^3s=6r^2s(7r).
```

Faktorisasi $6r^2s(3r^2s-5s^2+7r)$ valid untuk semua real $r,s$. Misalnya jika $r=0$, kedua bentuk bernilai nol tanpa perlu pembagian dengan $r$.

### Contoh 2: faktor kelompok, bukan pembatalan kurung

Pada $21a^2(a-4)^3(b+2)-14a(a-4)(b+2)^2$, kelompok $(a-4)$ muncul paling sedikit sekali dan $(b+2)$ paling sedikit sekali, demikian juga $a$. Faktor bersama $7a(a-4)(b+2)$.

```math
7a(a-4)(b+2)\bigl[3a(a-4)^2-2(b+2)\bigr].
```

Kita mendapatkan ekspresi ini dengan distribusi kebalikan. Kita tidak boleh “mencoret” $(a-4)$ dari suatu penjumlahan tanpa melaporkan faktor sisa. Jika hanya mencoret, hasil dianggap $21a^2(a-4)^2(b+2)-14a(b+2)^2$, yang biasanya bernilai berbeda dari ekspresi semula.

### Contoh 3: urutan selisih terbalik

Tentukan faktor bersama dalam

```math
\frac{5}{12}(u^2-v^2)+\frac{5}{18}(v^2-u^2).
```

Karena $v^2-u^2=-(u^2-v^2)$, bentuk kedua memiliki faktor $(u^2-v^2)$ dengan koefisien negatif. Dengan penyebut bersama 36:

```math
\begin{aligned}
&\frac{15}{36}(u^2-v^2)-\frac{10}{36}(u^2-v^2)\\
&=\frac5{36}(u^2-v^2)(3-2)=\frac5{36}(u^2-v^2).
\end{aligned}
```

Koefisien rasional dapat disepakati menurut kisi penyebut, misalnya FPB pembilang setelah disamakan penyebut. Dalam aljabar polinomial berkoefisien real, setiap konstanta tak nol dapat dikeluarkan, sehingga tidak ada “faktor konstanta terbesar” dalam arti urutan bilangan real.

Untuk keperluan aritmetika sekolah kita mencari koefisien rasional sederhana yang biasa dipakai. Demikian pula untuk $0{,}24c^3-0{,}18c$, tulis $0.24=12/50$, $0.18=9/50$ dan ambil $3/50=0.06$. Hasil $0.06c(4c^2-3)$. Tidak ada pembulatan di sini: desimal berhingga diperlakukan sebagai rasional eksak.

### Apa arti “tidak ada faktor bersama”?

$4p^2+7q$ tidak mempunyai faktor monomial bersama nontrivial di antara $p,q$ dan bilangan bulat lebih dari 1, sebab tidak ada peubah yang hadir pada semua suku dan $\gcd(4,7)=1$. Faktor $1$ selalu ada (serta $-1$). Bila $q=0$ terjadi pembatalan sebagai nilai, tetapi hal itu bukan bukti bahwa $p$ membagi suku $7q$ sebagai polinomial dua peubah. Kita harus menentukan apakah tugas membandingkan bentuk formal atau mengevaluasi pada nilai tertentu. Untuk polinomial real, konstanta tak nol disebut faktor yang dapat dibalik; pada bab faktorisasi pembahasan “faktor nontrivial” merujuk faktor yang bukan sekadar konstanta yang dapat dibalik.

Kredit: R2 §4.2.8–4.2.10 hlm. 200–201, latihan hlm. 204–205; konteks FPB polinomial, pembalikan tanda, koefisien rasional dan domain dibuat lebih eksplisit di naskah ini.

## 3. Koefisien relatif: apa yang sedang dijadikan satu unit?

Bab 1.1 membedakan jumlah $5z$ dan pangkat $z^5$. Keduanya memiliki angka 5, tetapi 5 pada yang pertama adalah pengali; pada yang kedua adalah jumlah faktor yang sama. Untuk $z=3$, $5z=15$ sedangkan $z^5=243$. Pada $z=0$, keduanya kebetulan sama; satu contoh tidak membuktikan identitas.

Istilah **koefisien** dari Latin *coefficient-* terkait tindakan bersama (lihat H21 dan Bab 1.1). Dalam bentuk $F\cdot G$, bila kita memilih $G$ sebagai bagian yang diperhatikan, faktor sisa $F$ menjadi koefisien relatifnya. Pada $18x^3y^2$:

| Fokus $G$ | Koefisien relatif $F$ |
|---|---|
| $x^3y^2$ | $18$ (koefisien numerik) |
| $y^2$ | $18x^3$ |
| $6xy$ | $3x^2y$ |
| $18$ | $x^3y^2$ |
| $-3x^2$ | $-6xy^2$ |

Cek hasil kali pada baris terakhir:

$(-3x^2)(-6xy^2)=18x^3y^2.$

Koefisien tidak selalu harus dituliskan sebagai bilangan tunggal. Bila kita menetapkan monomial lengkap sebagai fokus dan koefisien dari bilangan real, koefisien \(x^3y^2\) memang 18.

Dalam pertanyaan "koefisien dari \(y^2\)", kita boleh menganggap \(x\) sebagai parameter. Dengan demikian \(18x^3\) adalah koefisien relatif terhadap \(y\).

Untuk \(18x^3y^2+7x^2y^2-y\), kumpulkan suku berdasarkan pangkat \(y\):

$(18x^3+7x^2)y^2-y+0.$

- Koefisien \(y^2\): \(18x^3+7x^2\), bukan 18.
- Koefisien \(y\): \(-1\).
- Suku konstanta dalam \(y\): 0.

Ini dua cara menyusun polinomial yang konsisten dengan definisi, bukan dua nilai yang berbeda.

### Koefisien kelompok berpangkat

Dalam $-20a^2(a+5)^4(b-1)$, berapa koefisien dari $5a(a+5)^2$? Kita selesaikan melalui perkalian:

```math
5a(a+5)^2\cdot[-4a(a+5)^2(b-1)]
=-20a^2(a+5)^4(b-1).
```

Jadi jawabannya $-4a(a+5)^2(b-1)$. Dari fokus $(a+5)$ saja, koefisien adalah $-20a^2(a+5)^3(b-1)$. Dari fokus bilangan $-20$ saja, koefisien adalah $a^2(a+5)^4(b-1)$.

Jika pembaca memakai hasil bagi $T/G$, ia harus ingat syarat $G\ne0$ untuk menghitung hasil bagi nilai. Identitas faktor $T=FG$ dapat dibuktikan tanpa pembagian dan tetap valid saat $G=0$. Sebaliknya bila fokus $G=0$ sebagai polinomial nol, tidak ada koefisien unik untuk $T=0$ ($0=F\cdot0$ untuk setiap $F$); jika $T\ne0$, tidak ada faktor sisa yang memenuhi identitas.

Bila $G$ bukan faktor dalam kelas yang diminta, misalkan $T=x+1$ dan $G=x$ dalam polinomial real, kita tidak boleh menyebut $1+1/x$ sebagai koefisien polinomial. Bentuk tersebut hanya rasional dan domainnya kurang.

**Epistemologi:** koefisien relatif adalah definisi struktur. Kesamaan $T=FG$ harus dapat diperiksa dengan perkalian, bukan dengan “banyak benda” bila $F$ negatif atau pecahan. Untuk contoh $T=12x$ pada $x=0$, semua $F$ mungkin memenuhi persamaan nilai $0=F\cdot0$; tetapi sebagai identitas polinomial $T=12G$ dengan $G=x$, satu koefisien formal tetap 12. Bab 3.2 akan membahas arti pembagian formal lebih lanjut.

Kredit: R2 §4.2.11–4.2.16 hlm. 201–206 (koefisien bilangan, kelompok faktor, bilangan itu sendiri, perbedaan dari indeks, tanda dan faktor berpangkat); perluasan koefisien relatif polinomial, nol, dan domain orisinal. Pada hlm. 202 contoh 4.25 terjadi pertukaran huruf pada kalimat penjelas, sehingga kita jaga huruf yang sama ketika memeriksa hasil kali; pada kunci hlm. 260 contoh label 4.35 juga terdapat ketidakcocokan huruf. Pembuktian aljabar, bukan kunci cetak, menentukan kebenaran.

## 4. Persamaan dan rumus: menerjemahkan sebelum mengevaluasi

Persamaan memiliki ruas kiri, tanda kesamaan, dan ruas kanan. Pada $3h=2k+7$, pernyataannya: tiga kali $h$ sama dengan dua kali $k$ ditambah tujuh. Kita tidak mengucapkan “$h$ selalu tiga kali $k$” atau mengabaikan faktor 3.

Bila salah satu nilai diketahui, kita boleh mencari nilai yang lain menggunakan operasi ekuivalen yang telah dipelajari. $3h=2k+7$ sendiri tidak menetapkan satu pasangan tertentu tanpa kondisi tambahan.

**Rumus** (*formula*) berasal dari Latin *formula*, bentuk kecil dari *forma* (H27). Dalam matematika terapan, rumus adalah persamaan yang dipakai untuk menghubungkan besaran atau menghitung suatu nilai di bawah asumsi tertentu. Misalnya $Y=7X-5$ menghubungkan $Y$ dengan $X$ dalam model yang dipilih. Persamaan $X^2=16$ juga persamaan tetapi tidak berupa petunjuk deterministik untuk satu nilai real $X$. Rumus bisa memuat ruas kiri berpangkat, misalnya $U^2=3V^3+2W$. Ingat target: bila diminta $U^2$, hitung ruas kanan; jika diminta $U$ secara real, barulah periksa akar dan tanda. Tidak boleh mengambil satu akar positif tanpa dasar domain.

**Evaluasi numerik** (*numerical evaluation*) telah diperkenalkan pada Bab 1.1 dan 2.1 C; mengganti setiap peubah dengan nilai yang diberikan dan menghitung ekspresi tersebut. Ia berbeda dari menyelesaikan persamaan untuk peubah yang belum diketahui, serta berbeda dari penyederhanaan formal. Misalnya $P=3q^3-2q^2+q-4$, $q=-2$:

```math
\begin{aligned}
P&=3(-2)^3-2(-2)^2+(-2)-4\\
 &=3(-8)-2(4)-2-4\\
 &=-24-8-2-4=-38.
\end{aligned}
```

Pakai tanda kurung untuk semua substitusi negatif. $(-2)^2=4$ tetapi $-2^2=-4$ karena prioritas notasi, sehingga penyalinan tanpa kurung berbahaya.

Langkah yang dapat diulang:

1. Salin rumus secara lengkap; tandai target, satuan, dan domain.
2. Tulis pengganti dengan tanda kurung. Pertahankan pecahan dan eksponen.
3. Kerjakan kelompok terdalam, pangkat, kali/bagi, lalu tambah/kurang.
4. Simpan rasional eksak bila memungkinkan; bulatkan di langkah terakhir ketika diminta.
5. Periksa skala, tanda, satuan, dan apakah hasil betul-betul menjawab target. Evaluasi kedua ruas bila perlu.

Kalkulator adalah alat, bukan pembuktian. Untuk $z=(-8)/(2.5)$, masukkan `(-8)/(2.5)` sebagai dua kelompok. Untuk $3(-2)^3-2(-2)^2-2-4$, masukkan kurung, gunakan operator pangkat yang didukung kalkulator dan periksa kuadrat/kubik secara terpisah.

Tidak semua kalkulator mengikuti format input yang sama; jika layar menunjukkan notasi `3.2E-4`, tafsirkan sebagai $3.2\cdot10^{-4}$, bukan perkalian dengan huruf $E$. Lihat Bab 2.3 C untuk notasi ilmiah.

Kredit: R2 §4.3.2–4.3.5 hlm. 207–209 dan latihan relasi hlm. 209–210. Bentuk multi-peubah, target berpangkat dan prosedur cek domain orisinal dari fondasi sebelumnya.

## 5. Rumus dalam model sederhana: tabel besaran

Rumus yang digunakan oleh ilmu pengetahuan tidak memperoleh kebenaran fisiknya hanya karena perhitungan aritmetika benar. **Empiris** (*empirical*, akar Yunani *empeirikos*, berkaitan dengan pengalaman/observasi; H27) berarti berlandaskan pengamatan.

Suatu rumus empiris dicocokkan terhadap data dan dapat gagal di luar rentang. Rumus matematis yang dibuktikan dari definisi berbeda dari model empiris. Bagian ini memberikan formula sebagai asumsi belajar, bukan klaim bahwa setiap benda nyata persis mengikuti formula tersebut. Kita belum membuktikan hasil geometri secara lengkap; Bab geometri akan menurunkannya.

### 5.1 Geometri, ukuran yang berbeda

Keliling lingkaran $K=2\pi r$, luas $L=\pi r^2$. *Circumference* dari Latin *circumferre*, membawa mengelilingi (H27). Jari-jari $r$ adalah jarak dari pusat ke lingkaran. Keliling berukuran panjang, luas berukuran persegi. Misalkan $r=7.5$ cm dan $\pi\approx3.14$. Maka

```math
K\approx2(3.14)(7.5)=47.1\,\mathrm{cm},\quad
L\approx3.14(7.5)^2=176.625\,\mathrm{cm}^2.
```

Luas bukan hasil menguadratkan keliling. Kedua jawaban menggunakan pendekatan \(\pi\), jadi keduanya merupakan pendekatan terhadap luas dan keliling sejati, meskipun perhitungan dengan 3.14 dilakukan secara eksak.

**Persegi panjang.** Panjangnya \(5\frac34=\frac{23}{4}\) m dan lebarnya \(2\frac25=\frac{12}{5}\) m. Kelilingnya:

$2\left(\frac{23}{4}+\frac{12}{5}\right)=\frac{163}{10}=16.3\ \mathrm{m}.$

Luasnya:

$\frac{23}{4}\cdot\frac{12}{5}=\frac{69}{5}=13.8\ \mathrm{m^2}.$

**Jajar genjang dan segitiga.** Jika alas 9.2 cm dan tinggi tegak 4 cm, luas jajar genjang ialah \(9.2(4)=36.8\ \mathrm{cm^2}\). Segitiga dengan alas dan tinggi yang sama memiliki luas \(18.4\ \mathrm{cm^2}\).

Istilah *parallelogram* berasal dari Yunani terkait garis-garis sejajar (H27). Jajar genjang adalah bangun empat sisi dengan dua pasangan sisi berhadapan sejajar. Tinggi adalah jarak tegak lurus terhadap alas, bukan otomatis panjang sisi miring.

Definisi dan pembuktian rumus luas menunggu geometri. Di sini formula luas dipakai sebagai landasan latihan substitusi.

### 5.2 Laju, gaya, momentum, energi dan arus

Kita memerlukan unit yang konsisten sebelum memasukkan angka. Diberikan model sederhana $F=ma$ dalam SI, gaya $F$ newton, massa $m$ kilogram, percepatan $a$ meter per detik kuadrat. Jika $a=6$ dan $m=1.25$, $F=7.5$ N. Bilamana percepatan ditetapkan tetap, misalnya $a=9$, maka $F=9m$ adalah proporsi; ini bukan rumus gaya universal tanpa syarat.

Istilah *force* berasal dari Latin *fortis* (kuat; H27), namun pada fisika gaya bukan sekadar “kekuatan” subjektif.

Momentum pada gerak satu dimensi diberikan oleh $p=mv$, dengan kecepatan bertanda $v$. Jika $m=4.2$ kg dan $v=-3$ m/s, $p=-12.6$ kg m/s. Tanda memberi arah relatif terhadap sumbu yang telah dipilih. *Momentum* dari Latin mengenai gerak; *energy* dari Yunani *energeia*, aktivitas, dan *kinetic* dari kata Yunani terkait bergerak (H27).

Energi kinetik nonrelativistik pada model ini $E_k=\frac12mv^2$, besaran tidak negatif untuk $m\ge0$. Dengan data yang sama $E_k=\frac12(4.2)(9)=18.9$ J; tidak ada tanda minus pada hasil energi meskipun arah gerak negatif. Keduanya contoh bagaimana operasi aljabar berbeda memberi karakter keluaran berbeda.

Rangkaian sederhana dengan hambatan tetap $R>0$ ohm dan beda potensial $U$ volt mempunyai arus $I=U/R$ ampere dalam model Ohm. Jika $U=13$ V dan $R=4$ ohm, $I=3.25$ A. *Circuit* dari Latin *circuitus*, perjalanan mengelilingi, yakni jalur rangkaian (H27). “Arus” ialah laju aliran muatan; “hambatan” parameter yang menghubungkan beda potensial dengan arus pada model ini.

Jangan menafsirkan rumus sederhana sebagai panduan merakit perangkat listrik. Jika $R=0$, pembagian tidak terdefinisi; bukan berarti kalkulator dapat memilih angka sangat besar yang benar.

Model gas ideal pada temperatur dan jumlah gas tetap menggunakan hubungan invers $p=C/V$ dengan $V>0$. *Pressure* dari akar Latin yang berkaitan dengan menekan (H27); tekanan ialah gaya normal per satuan luas dalam konteks mekanika.

Ambil konstanta hipotetis $C=840$ kPa·L, $V=14$ L, maka $p=60$ kPa. Bila volume menjadi 28 L, tekanan model menjadi 30 kPa. Ini evaluasi hasil bagi berpeubah, bukan rekomendasi operasi tabung gas.

### 5.3 Statistik dan keuangan: arti angka keluaran

Jika suatu nilai $x$ dibandingkan dengan pusat $\mu$ dan skala positif $s$, bentuk $z=(x-\mu)/s$ melaporkan berapa satuan skala perbedaan itu. Saat $s$ merupakan simpangan baku, bentuk ini dikenal sebagai skor baku (*standard score*); *standard* telah dijelaskan di Bab 2.3 C, dan *deviation* berhubungan dengan Latin *deviare*, menyimpang dari jalan (H27).

Simpangan baku mengukur sebaran, belum kita hitung dalam bab aljabar ini; gunakan sebagai data yang diberikan. Dengan $x=27,\mu=32,s=1.7$:

```math
z=\frac{27-32}{1.7}=-\frac{50}{17}\approx-2.94.
```

Tanda negatif menyatakan nilai berada di bawah pusat. Skor ini tidak mempunyai satuan bila pembilang dan penyebut bersatuan sama. Pembulatan dua desimal hanya dilakukan pada keluaran terakhir. Jika $s=0$, tidak ada nilai skor melalui rumus itu.

Dalam model bunga sederhana $I=Prt$, $P$ pokok, $r$ laju bunga per satuan waktu sebagai bilangan desimal, $t$ banyak satuan waktu. *Interest* melalui Latin *interesse*, mempunyai kepentingan, adalah istilah umum bunga dalam keuangan (H27); rumus ini khusus bunga sederhana, tidak memuat biaya atau bunga majemuk.

Dengan pokok hipotetis Rp480.000, $r=0.05$ per tahun, dan $t=3$ tahun, hasil bunga Rp72.000; total pokok dan bunga Rp552.000. Ini latihan angka, bukan nasihat investasi. Jika waktu enam bulan dan laju tahunan, $t=1/2$ tahun.

Laba model $P=R-C$ berasal dari penerimaan dikurangi biaya, yang mungkin negatif. Bila $R=3500$ satuan uang dan $C=4120$, $P=-620$ berarti kerugian, tidak boleh mengubahnya menjadi $620$ tanpa menyebut nilai mutlak.

### 5.4 Target kuadrat dan skala ilmiah

Pada model hubungan periode orbit dan ukuran orbit $T^2=ka^3$, $k$ positif dengan satuan yang konsisten, $a$ panjang skala orbit, $T$ periode (waktu satu siklus). Ini bentuk hubungan Kepler yang digunakan oleh sumber; model fisik mempunyai kondisi, misalnya gerak orbit ideal dengan parameter yang sesuai.

Bila soal memberikan $k=2.5$ dan $a=4$, hitung *kuadrat periode*: $T^2=2.5(64)=160$ dalam satuan waktu kuadrat. Jika ditanya periode positifnya, $T=\sqrt{160}=4\sqrt{10}$ dalam satuan waktu, bukan 160. Kita tidak mengambil akar ketika targetnya $T^2$.

Rumus kesetaraan massa-energi $E=mc^2$ dapat dipakai sebagai latihan notasi ilmiah dengan satuan SI. Dalam contoh hipotetis $m=0.003$ kg dan $c\approx3\cdot10^8$ m/s,

```math
E\approx(3\cdot10^{-3})(3\cdot10^8)^2
=(3\cdot10^{-3})(9\cdot10^{16})=2.7\cdot10^{14}\,\mathrm{J}.
```

Tujuan kita mengevaluasi pangkat dan skala, bukan membahas proses pelepasan energi. Jangan mengombinasikan massa dalam gram dengan kecepatan mil per detik tanpa konversi dan menyebut jawabannya joule.

Kredit: R2 §4.3.4–4.3.6 hlm. 207–213 mencakup gas, skor statistik, keliling/luas, arus, bunga, gaya, momentum, energi, hubungan periode dan skala, laba serta penghitungan ilmiah. Angka, kondisi dan langkah penjelasan dikembangkan sendiri.

## 6. Model majemuk: pembatasan yang memiliki makna

Satu jenis soal lebih menuntut karena beberapa operasi berinteraksi dalam satu formula. Kita menuliskan domain komputasional dan domain konteks secara terpisah.

### 6.1 Waktu kuadrat dan model yang hanya berlaku pada rentang tertentu

Diberikan posisi suatu objek di garis selama $0\le t\le8$ detik, $x=3t^2-6t+12$ meter. Nilainya pada $t=5$ ialah $3(25)-30+12=57$ m. Jika ditanyakan perubahan posisi dari awal, $x(0)=12$, jadi $57-12=45$ m. Nilai koordinat dan jarak yang sungguh ditempuh adalah konsep berbeda; posisi dapat berkurang dulu, sehingga jarak tempuh tidak selalu selisih posisi.

Polinomial dapat dievaluasi untuk setiap real, tetapi model ini hanya diberikan pada interval tertentu. $t=-1$ tidak masuk konteks. Sumber menggunakan contoh jarak polynomial; kita memakai koordinat sebagai model aman agar tidak mencampur koordinat dengan jarak tempuh.

Contoh formula empiris: suatu penyusun model mainan menerima perkiraan keluaran $Y=2.8L-72$ pada $25\le L\le60$ dalam unit yang telah ditentukan. Jika $L=48$, $Y=134.4-72=62.4$. Pada $L=10$, rumus aritmetis menghasilkan $-44$, tetapi tidak sah sebagai prediksi model yang diberikan.

Ini tidak memberi bukti bahwa seluruh data dunia mengikuti model linear. Rumus yang hanya berlaku dalam rentang tertentu tidak menjadi universal semata karena ekspresinya polinomial.

### 6.2 Skala rasional

Ambil kegiatan simulasi, besaran keluaran $Q=\frac{n}{n+5}A$, $n$ banyak tahap (bilangan bulat tak negatif), $A$ adalah kapasitas hipotetis. Jika $n=15,A=80$, maka $Q=(15/20)80=60$. Domain alami dari ekspresi rasional terhadap real $n$ mengecualikan $-5$, tetapi domain model lebih sempit. $n=0$ memberi 0; untuk $n\ge0$, $0\le n/(n+5)<1$, sehingga $Q<A$ jika $A>0$. Ketaksamaan dibuktikan dengan $n<n+5$ dan penyebut positif, bukan sekadar contoh.

R2 hlm. 213 menyertakan konteks historis medis memakai struktur rasional serupa. Di Math-Machine keterampilan evaluasi rasional diajarkan melalui model kapasitas nonmedis; tidak mengajarkan, membenarkan atau menghitung dosis obat. Kita tidak membutuhkan domain medis untuk menguasai struktur aljabarnya.

### 6.3 Tangki semibola

Diberikan volume ideal semibola dengan jari-jari $R$ dan ketinggian cairan $0\le h\le R$,

```math
V=\pi\left(Rh^2-\frac{h^3}{3}\right).
```

**Semibola** (*hemisphere*) dari Yunani *hemi-* (setengah) dan *sphaira* (bola), lihat H27. $R$ dan $h$ harus dalam satuan panjang yang sama; kedua suku di dalam kurung berdimensi panjang pangkat tiga. Untuk $R=9$ cm, $h=3$ cm, dan aproksimasi $\pi\approx3.14$:

```math
V\approx3.14\left[9(3)^2-\frac{(3)^3}{3}\right]
=3.14(81-9)=226.08\,\mathrm{cm}^3.
```

Uji batas: $h=0$ memberi $0$. Jika $h=R$, $V=\frac23\pi R^3$, volume penuh dari setengah bola menurut rumus volume bola; pembuktiannya menyusul dalam geometri/kalkulus. $h>R$ bukan konteks model ini meski ekspresinya dapat dihitung. Ini bukan formula desain tangki yang diturunkan di sini, melainkan latihan evaluasi rumus.

### 6.4 Bentuk polinomial dan rasional dari geometri model

**Defleksi** (*deflection*) terkait Latin *deflectere*, membengkok atau berbelok (H27); secara sederhana jarak penyimpangan terhadap acuan. Misalkan suatu model matematika benda virtual menetapkan $D=\frac{30x^2-x^3}{18000}$ dalam unit tertentu untuk $0\le x\le20$. Tentukan $D$ pada $x=12$:

```math
D=\frac{30(144)-1728}{18000}=\frac{2592}{18000}
=\frac{18}{125}=0.144.
```

Penyebut konstanta; model tidak boleh dipakai untuk merancang struktur sebenarnya, sebab parameter, bahan dan satuan fisiknya tidak ditentukan.

Bentuk model panjang kurva hipotetis:

```math
C=d+\frac{8s^2}{3d}-\frac{32s^4}{5d^3},
\qquad d>0,\quad 0\le s\le d/5.
```

Ini contoh bentuk yang muncul saat model panjang memakai jarak horizontal $d$ dan lendut $s$; domain rentang kecil dinyatakan sebagai asumsi ilustrasi. Dalam satuan panjang seragam, $s^2/d$ dan $s^4/d^3$ juga panjang. Misal $d=60,s=6$,

```math
\begin{aligned}
C&=60+\frac{8(36)}{180}-\frac{32(1296)}{5(216000)}\\
 &=60+\frac85-\frac{24}{625}=61.5616.
\end{aligned}
```

Ini nilai formula pendekatan yang diberikan, bukan panjang sebuah jembatan nyata yang dijamin tepat. $d=0$ tidak diperbolehkan. Bila $s=0$ model kembali $C=d$; dimensi dapat digunakan sebagai pengecekan kesalahan. Tidak boleh memakai $5d$ sebagai penyebut suku terakhir, karena pangkat tiga bukan pengali 3. **Epistemologi:** hasil perhitungan dari masukan dan formula yang diasumsikan adalah deduktif; status formula sebagai deskripsi kondisi fisik berbeda, memerlukan penurunan/fakta dan validasi. Pembaca tidak boleh memperoleh keputusan rekayasa hanya dari latihan ini.

Kredit: R2 §4.3.6 hlm. 212–214 mencakup formula kuadrat waktu, rasio, volume, model linear berjangkauan, penyimpangan bentuk polinomial dan panjang kurva rasional; konteks model, domain, contoh dan peringatan interpretasi di sini dibuat orisinal.

## 7. Jembatan review dan daftar kesalahan

- Pangkat hasil bagi: $[4x^7(x-2)^4/(x^3(x-2)^2)]^2=16x^8(x-2)^4$, dengan $x\ne0,2$ dari bentuk asal. Pencoretan tidak menghapus syarat.
- Nilai mutlak menjawab besar jarak dari nol; $-\lvert-9\rvert=-9$, sedangkan $\lvert-9\rvert=9$. Tanda minus di luar tidak masuk begitu saja.
- Ekspresi negatif bertingkat: $-[-3(2-5)+2(-4+6)]=-(9+4)=-13$. Baca kurung terdalam dulu.
- Pangkat negatif: $(3^4\cdot2^{-3})/3^{-1}=3^5/8=243/8$. Koefisien tetap harus dikalikan sesuai operasi.
- Notasi ilmiah: $0.000064=6.4\cdot10^{-5}$. Jangan mengacaukan tanda angka dan tanda indeks.
- Hasil kali monomial: $(5a^2b^3)(-4ab^2)=-20a^3b^5$. Koefisien dari $a^2b$ adalah $-20ab^4$.
- Hubungan peubah berpangkat belum tentu solusi satu nilai; $q^2=4x^3+2y$ mengungkapkan nilai $q^2$, bukan otomatis $q$.

Review ini mencakup seluruh lima keluarga soal review masing-masing R2 §§4.2.17 dan 4.3.7. Gunakan Bab 2.1–2.3 untuk hukum yang mendasari. Jangan menghafal hasil angka: jelaskan alasan setiap aturan.
## 8. Latihan bertingkat
Tulis perhitungan sendiri. Untuk soal faktor bersama, salah satu faktor bersama nontrivial yang sah diterima; kunci memilih bentuk yang praktis, bukan “faktor real terbesar”. Angka dalam model bersifat hipotetis.

### A. Membaca suku dan faktor

1. Tulis suku terluar $13x^4-6x^2+2x-15$.
2. Tulis suku terluar $9p^3q+3(p-q)^5-11$.
3. Bandingkan $v+8$ dan $(v+8)$ pada tingkat kelompok serta setelah membuang kurung redundan.
4. Bandingkan $6t+(t-4)$ sebelum dan sesudah disederhanakan.
5. Tulis suku terluar $(a+2)+(b-9)$. Lalu buka kurung.
6. Apakah $-23$, $z$ dan $z+3=12$ semuanya ekspresi tunggal?
7. Sebutkan satu pemecahan faktor tiap suku $12x^2-21x+10$.
8. Faktor suku pertama dan kedua pada $17+5(b-3)(b+2)^3$.
9. Faktor mana yang berulang di $-3(x+2)^4(y-1)^2$?
10. Berikan dua pemecahan faktor dari $-35u^2$.
11. Tulis suku dan faktor yang tampak pada $2m-4mn(k+2)-3$.
12. Mengapa $13/0$ bukan nilai real, walaupun tanda-tandanya dikenali?
13. Sama atau berbeda: $7a$ dan $a^7$? Uji $a=2$.
14. Tulis tingkat kelompok dan jumlah suku sesudah ekspansi $3(m+5)^2-1$.

### B. Faktor bersama

15. Tentukan faktor bersama yang sederhana, kemudian faktorkan $24a^3-36a^2$.
16. Tentukan faktor bersama yang sederhana, kemudian faktorkan $45m^2n^4+30mn^2$.
17. Tentukan faktor bersama yang sederhana, kemudian faktorkan $18p^5q^2-42p^2q^3$.
18. Tentukan faktor bersama yang sederhana, kemudian faktorkan $6r^4-15r^2$.
19. Tentukan faktor bersama yang sederhana, kemudian faktorkan $14(u+3)^2+21(u+3)$.
20. Tentukan faktor bersama yang sederhana, kemudian faktorkan $12s^2(t-2)-18s(t-2)^3$.
21. Tentukan faktor bersama yang sederhana, kemudian faktorkan $35a^2b(a+4)(b-3)+15ab^3(b-3)$.
22. Tentukan faktor bersama yang sederhana, kemudian faktorkan $16x^3y(x-1)^2-24x^2y^2(x-1)$.
23. Tentukan faktor bersama yang sederhana, kemudian faktorkan $7(c+2)(d-3)+21c(d-3)^2$.
24. Tentukan faktor bersama yang sederhana, kemudian faktorkan $0.36a^2b^3+0.24ab$.
25. Tentukan faktor bersama yang sederhana, kemudian faktorkan $0.84(x+1)^3-0.18(x+1)^2$.
26. Tentukan faktor bersama yang sederhana, kemudian faktorkan $\frac{10}{21}u^4v+\frac{5}{14}u^2v^2$.
27. Tentukan faktor bersama yang sederhana, kemudian faktorkan $\frac{7}{20}(p^2-q^2)+\frac{7}{30}(q^2-p^2)$.
28. Tentukan faktor bersama yang sederhana, kemudian faktorkan $32r^2(r-5)^2+8(r-5)^3$.
29. Tentukan faktor bersama yang sederhana, kemudian faktorkan $9x^2(y+2)(z-1)+6x(y+2)^2(z-1)^3$.
30. Tentukan faktor bersama yang sederhana, kemudian faktorkan $5m^2+7n^2$.
31. Tentukan faktor bersama yang sederhana, kemudian faktorkan $11x^3+13y$.
32. Tentukan faktor bersama yang sederhana, kemudian faktorkan $\frac34 a^3b^2-\frac58 a^2b^4$.
33. Cari faktor bersama $16x^3y^2-24x^2y+40xy^3$.
34. Apakah faktor bersama $v$ pada $4v(v+3)-v^2$ boleh dikeluarkan saat $v=0$?

### C. Koefisien relatif

35. Dalam suku $21x^4y^2$, tentukan koefisien dari $x^4y^2$.
36. Dalam suku $-28m^3n^2$, tentukan koefisien dari $mn$.
37. Dalam suku $36u^5v$, tentukan koefisien dari $12u^2$.
38. Dalam suku $16x^2(y-4)$, tentukan koefisien dari $16$.
39. Dalam suku $16x^2(y-4)$, tentukan koefisien dari $y-4$.
40. Dalam suku $18a^3(b+5)^4$, tentukan koefisien dari $3a(b+5)^2$.
41. Dalam suku $-15p^2(p-2)^3$, tentukan koefisien dari $-5p(p-2)$.
42. Dalam suku $\frac7{12}x^2z^4$, tentukan koefisien dari $x^2z^4$.
43. Dalam suku $\frac7{12}x^2z^4$, tentukan koefisien dari $\frac7{6}xz^2$.
44. Dalam suku $0.42a^2c^5$, tentukan koefisien dari $0.07ac^2$.
45. Dalam suku $30r^3s^4$, tentukan koefisien dari $6r^2s^3$.
46. Dalam suku $24(a+b)^3(a-b)$, tentukan koefisien dari $(a+b)^2$.
47. Dalam suku $9(u-3)^2$, tentukan koefisien dari $9$.
48. Dalam suku $11y^5$, tentukan koefisien dari $y^2$.
49. Dalam suku $21x^3y^5$, tentukan koefisien dari $xy^3$.
50. Dalam suku $-4a^2b$, tentukan koefisien dari $-4a^2b$.
51. Dalam suku $5(q-2)^3$, tentukan koefisien dari $q-2$.
52. Dalam suku $6(x-y)^3$, tentukan koefisien dari $3(x-y)$.
53. Pada $5x^2y^3-3xy^3+y-1$ anggap $x$ parameter dan $y$ peubah. Apa koefisien $y^3$ dan $y$?
54. Jika $x=0$, dapatkah menentukan koefisien formal $x$ di $12x$ melalui nilai $T/G$?
55. Apakah $x$ faktor polinomial $x+2$ dengan sisa polinomial?

### D. Nyatakan hubungan dan target

56. Nyatakan dengan kata-kata hubungan $q=8p$.
57. Nyatakan dengan kata-kata hubungan $b=a+15$.
58. Nyatakan dengan kata-kata hubungan $z=c-11$.
59. Nyatakan dengan kata-kata hubungan $5m=12n$.
60. Nyatakan dengan kata-kata hubungan $d=h/7$.
61. Nyatakan dengan kata-kata hubungan $w=\frac78k$.
62. Nyatakan dengan kata-kata hubungan $P=0.65c+18$.
63. Nyatakan dengan kata-kata hubungan $r=6t^3-8$.
64. Nyatakan dengan kata-kata hubungan $u^2=7a^5+4b$.
65. Nyatakan dengan kata-kata hubungan $I=3m^2q^4+0.82n$.

### E. Evaluasi rumus secara eksak

66. linear: $T=7a-9$, dengan $a=-6$. Hitung $T$.
67. polinomial: $P=4x^3-3x^2+x+2$, dengan $x=-3$. Hitung $P$.
68. polinomial majemuk: $Q=2a^2b-3b^3+4$, dengan $a=-2$, $b=3$. Hitung $Q$.
69. tekanan model: $p=C/V$, dengan $C=990$, $V=18$ (C dalam kPa·L, V dalam liter). Hitung $p$.
70. tekanan model: $p=C/V$, dengan $C=990$, $V=55$ (C dalam kPa·L, V dalam liter). Hitung $p$.
71. suhu model konversi: $F=\frac95C+32$, dengan $C=-15$ (C dalam derajat Celsius). Hitung $F$.
72. suhu model konversi: $F=\frac95C+32$, dengan $C=\frac{25}{2}$ (C dalam derajat Celsius). Hitung $F$.
73. skor baku: $z=(x-u)/s$, dengan $x=53$, $u=61$, $s=\frac{12}{5}$. Hitung $z$ dan bulatkan dua desimal.
74. skor baku: $z=(x-u)/s$, dengan $x=18$, $u=12$, $s=\frac{14}{5}$. Hitung $z$ dan bulatkan dua desimal.
75. keliling lingkaran: $K=2\pi r$, dengan $\pi\approx\frac{157}{50}$, $r=\frac{25}{4}$ (semua panjang dalam sentimeter). Hitung $K$.
76. luas lingkaran: $A=\pi r^2$, dengan $\pi\approx\frac{157}{50}$, $r=\frac{17}{2}$ (semua panjang dalam sentimeter). Hitung $A$.
77. luas persegi panjang: $A=lw$, dengan $l=13$, $w=\frac{15}{2}$ (semua panjang dalam meter). Hitung $A$.
78. keliling persegi panjang: $K=2l+2w$, dengan $l=\frac{11}{3}$, $w=\frac{25}{6}$ (semua panjang dalam meter). Hitung $K$.
79. keliling persegi panjang: $K=2l+2w$, dengan $l=\frac{17}{4}$, $w=\frac{23}{5}$ (semua panjang dalam meter). Hitung $K$.
80. luas jajar genjang: $A=bh$, dengan $b=\frac{25}{2}$, $h=6$ (semua panjang dalam sentimeter). Hitung $A$.
81. luas segitiga: $A=\frac12 bh$, dengan $b=13$, $h=\frac{15}{2}$ (semua panjang dalam sentimeter). Hitung $A$.
82. model arus: $I=U/R$, dengan $U=27$, $R=6$ (U dalam volt dan R dalam ohm). Hitung $I$.
83. model arus: $I=U/R$, dengan $U=92$, $R=16$ (U dalam volt dan R dalam ohm). Hitung $I$.
84. bunga sederhana hipotetis: $I=Prt$, dengan $P=720000$, $r=\frac{9}{200}$, $t=2$ (P rupiah, r per tahun, t tahun). Hitung $I$.
85. bunga sederhana hipotetis: $I=Prt$, dengan $P=1250000$, $r=\frac{2}{25}$, $t=\frac{1}{2}$ (P rupiah, r per tahun, t tahun). Hitung $I$.
86. gaya pada percepatan tetap: $F=12m$, dengan $m=\frac{7}{8}$ (m kg, percepatan dalam m/s²). Hitung $F$.
87. gaya pada percepatan tetap: $F=12m$, dengan $m=\frac{127}{20}$ (m kg, percepatan dalam m/s²). Hitung $F$.
88. gaya model SI: $F=ma$, dengan $m=14$, $a=6$ (m kg, percepatan dalam m/s²). Hitung $F$.
89. momentum bertanda: $p=mv$, dengan $m=8$, $v=-7$ (m kg, v m/s). Hitung $p$.
90. momentum: $p=mv$, dengan $m=\frac{17}{4}$, $v=\frac{32}{5}$ (m kg, v m/s). Hitung $p$.
91. energi kinetik klasik: $E=\frac12mv^2$, dengan $m=\frac{13}{2}$, $v=-4$ (m kg, v m/s). Hitung $E$.
92. energi kinetik klasik: $E=\frac12mv^2$, dengan $m=\frac{36}{5}$, $v=\frac{19}{2}$ (m kg, v m/s). Hitung $E$.
93. hubungan periode: $T^2=ka^3$, dengan $k=3$, $a=7$ (P rupiah, r per tahun, t tahun). Hitung $T^2$.
94. hubungan periode: $T^2=ka^3$, dengan $k=\frac{3}{2}$, $a=\frac{12}{5}$ (P rupiah, r per tahun, t tahun). Hitung $T^2$.
95. hubungan periode: $T^2=ka^3$, dengan $k=\frac{7}{10}$, $a=\frac{5}{2}$ (P rupiah, r per tahun, t tahun). Hitung $T^2$.
96. laba model: $P=R-C$, dengan $R=7200$, $C=6850$. Hitung $P$.
97. laba model: $P=R-C$, dengan $R=3150$, $C=3580$. Hitung $P$.
98. model linear: $w=19t+8$, dengan $t=73$. Hitung $w$.
99. skala massa-energi, c pendekatan SI: $E=mc^2$, dengan $m=\frac{3}{500}$, $c=300000000$ (m kg, c m/s). Hitung $E$.
100. skala massa-energi, c pendekatan SI: $E=mc^2$, dengan $m=\frac{1}{40}$, $c=300000000$ (m kg, c m/s). Hitung $E$.
101. posisi hipotetis pada 0 sampai 8 detik: $x=2t^2-3t+15$, dengan $t=7$ (t detik). Hitung $x$.
102. skala kapasitas nonmedis: $Q=\frac{nA}{n+7}$, dengan $n=21$, $A=96$. Hitung $Q$.
103. semibola, pi pendekatan: $V=\pi(Rh^2-h^3/3)$, dengan $\pi\approx\frac{157}{50}$, $R=12$, $h=6$ (R dan h dalam cm). Hitung $V$.
104. model linear hanya 25 sampai 60: $Y=2.8L-72$, dengan $L=52$. Hitung $Y$.
105. penyimpangan benda virtual: $D=\frac{30x^2-x^3}{18000}$, dengan $x=9$. Hitung $D$.
106. panjang kurva pendekatan, d>0 dan 0≤s≤d/5: $C=d+\frac{8s^2}{3d}-\frac{32s^4}{5d^3}$, dengan $d=90$, $s=9$. Hitung $C$.
107. Pada model $Y=2.8L-72$ hanya untuk $25\le L\le60$, bolehkah $L=12$ sebagai prediksi?
108. Pada model $p=C/V$, apakah $V=0$ boleh?
109. Pada $z=(x-u)/s$ diketahui $s=0$. Apakah dapat melaporkan skor?
110. Jika posisi $x=2t^2-3t+15$ pada $t=7$ bernilai 92 m, tentukan perubahan posisi dari awal.
111. Model panjang $C=d+8s^2/(3d)-32s^4/(5d^3)$ bagaimana jika $s=0$ dan $d=48$?
112. Pada tangki $R=8$ cm, apakah $h=11$ cm sah untuk rumus semibola?

### F. Review kumulatif

113. Sederhanakan $[3x^9(x-3)^5/(x^4(x-3)^2)]^3$.
114. Mana yang dijelaskan oleh nilai mutlak: arah atau besar jarak? Evaluasi $-\lvert-13\rvert$.
115. Hitung $-[-5(3-7)+4(-6+8)]$.
116. Hitung $4^3\cdot2^{-2}/4^{-1}$.
117. Nyatakan $0.00000934$ dalam notasi ilmiah.
118. Sederhanakan $(3x^4y^2)(-7x^2y^5)$.
119. Hitung $-\lvert-14\rvert+\lvert-6\rvert$.
120. Hitung $5^{-2}\cdot10^2-2^3$.
121. Tulis suku terluar $7(a+b)+5x^3$.
122. Berapa koefisien $xy^2$ dalam $12x^4y^7$?

## 9. Pembahasan latihan


### A. Membaca suku dan faktor

**1.** Empat suku: $13x^4,-6x^2,2x,-15$. Tanda negatif ikut suku.
**2.** Tiga: $9p^3q,3(p-q)^5,-11$. Di dalam $(p-q)$ ada dua suku, bukan dua suku baru terluar.
**3.** Yang pertama dua suku; yang kedua satu kelompok, isinya dua suku. Setelah kurung redundan dibuang, dua suku pada keduanya.
**4.** Dua kelompok terluar: $6t,(t-4)$. Setelah dibuka dan digabung, $7t-4$ mempunyai dua suku.
**5.** Dua kelompok $(a+2),(b-9)$; bentuk baku $a+b-7$ mempunyai tiga suku.
**6.** $-23$ dan $z$ ya; $z+3=12$ persamaan antara dua ekspresi.
**7.** $12,x,x$; $-21,x$; $2,5$. Perkalian tiap daftar memberi suku asal.
**8.** Pertama $17,1$; kedua $5,(b-3),(b+2),(b+2),(b+2)$.
**9.** $(x+2)$ empat kali dan $(y-1)$ dua kali, dengan koefisien $-3$.
**10.** Misal $(-35),u,u$ atau $(-5u),(7u)$.
**11.** Tiga suku $2m,-4mn(k+2),-3$. Faktor suku kedua $-4,m,n,(k+2)$.
**12.** Hasil bagi mencari bilangan $z$ sehingga $0z=13$. Tidak ada real yang memenuhi.
**13.** $7a=14$ sedangkan $a^7=128$. Koefisien mengalikan; indeks menyatakan pengulangan faktor.
**14.** Dua kelompok terluar $3(m+5)^2,-1$. Ekspansi $3m^2+30m+74$ tiga suku.

### B. Faktor bersama

**15.** Faktor $12 a^{2}$; sisa $2 a$ dan $-3$. Hasil $\left(12 a^{2}\right)\cdot\left(2 a - 3\right)$. Cek dengan distribusi.
**16.** Faktor $15 m n^{2}$; sisa $3 m n^{2}$ dan $2$. Hasil $\left(15 m n^{2}\right)\cdot\left(3 m n^{2} + 2\right)$. Cek dengan distribusi.
**17.** Faktor $6 p^{2} q^{2}$; sisa $3 p^{3}$ dan $- 7 q$. Hasil $\left(6 p^{2} q^{2}\right)\cdot\left(3 p^{3} - 7 q\right)$. Cek dengan distribusi.
**18.** Faktor $3 r^{2}$; sisa $2 r^{2}$ dan $-5$. Hasil $\left(3 r^{2}\right)\cdot\left(2 r^{2} - 5\right)$. Cek dengan distribusi.
**19.** Faktor $7 \left(u + 3\right)$; sisa $2 \left(u + 3\right)$ dan $3$. Hasil $\left(7 \left(u + 3\right)\right)\cdot\left(2 u + 9\right)$. Cek dengan distribusi.
**20.** Faktor $6 s \left(t - 2\right)$; sisa $2 s$ dan $- 3 \left(t - 2\right)^{2}$. Hasil $\left(6 s \left(t - 2\right)\right)\cdot\left(2 s - 3 t^{2} + 12 t - 12\right)$. Cek dengan distribusi.
**21.** Faktor $5 a b \left(b - 3\right)$; sisa $7 a \left(a + 4\right)$ dan $3 b^{2}$. Hasil $\left(5 a b \left(b - 3\right)\right)\cdot\left(7 a^{2} + 28 a + 3 b^{2}\right)$. Cek dengan distribusi.
**22.** Faktor $8 x^{2} y \left(x - 1\right)$; sisa $2 x \left(x - 1\right)$ dan $- 3 y$. Hasil $\left(8 x^{2} y \left(x - 1\right)\right)\cdot\left(2 x^{2} - 2 x - 3 y\right)$. Cek dengan distribusi.
**23.** Faktor $7 \left(d - 3\right)$; sisa $c + 2$ dan $3 c \left(d - 3\right)$. Hasil $\left(7 \left(d - 3\right)\right)\cdot\left(3 c d - 8 c + 2\right)$. Cek dengan distribusi.
**24.** Faktor $\frac{3 a b}{25}$; sisa $3 a b^{2}$ dan $2$. Hasil $\left(\frac{3 a b}{25}\right)\cdot\left(3 a b^{2} + 2\right)$. Cek dengan distribusi.
**25.** Faktor $\frac{3 \left(x + 1\right)^{2}}{50}$; sisa $14 \left(x + 1\right)$ dan $-3$. Hasil $\left(\frac{3 \left(x + 1\right)^{2}}{50}\right)\cdot\left(14 x + 11\right)$. Cek dengan distribusi.
**26.** Faktor $\frac{5 u^{2} v}{42}$; sisa $4 u^{2}$ dan $3 v$. Hasil $\left(\frac{5 u^{2} v}{42}\right)\cdot\left(4 u^{2} + 3 v\right)$. Cek dengan distribusi.
**27.** Faktor $\frac{7 \left(p - q\right) \left(p + q\right)}{60}$; sisa $3$ dan $-2$. Hasil $\left(\frac{7 \left(p - q\right) \left(p + q\right)}{60}\right)\cdot\left(1\right)$. Cek dengan distribusi.
**28.** Faktor $8 \left(r - 5\right)^{2}$; sisa $4 r^{2}$ dan $r - 5$. Hasil $\left(8 \left(r - 5\right)^{2}\right)\cdot\left(4 r^{2} + r - 5\right)$. Cek dengan distribusi.
**29.** Faktor $3 x \left(y + 2\right) \left(z - 1\right)$; sisa $3 x$ dan $2 \left(y + 2\right) \left(z - 1\right)^{2}$. Hasil $\left(3 x \left(y + 2\right) \left(z - 1\right)\right)\cdot\left(3 x + 2 y z^{2} - 4 y z + 2 y + 4 z^{2} - 8 z + 4\right)$. Cek dengan distribusi.
**30.** Tidak ada faktor monomial bersama nontrivial berkoefisien bulat; faktor 1 selalu sah.
**31.** Tidak ada faktor monomial bersama nontrivial berkoefisien bulat; faktor 1 selalu sah.
**32.** Faktor $\frac{a^{2} b^{2}}{8}$; sisa $6 a$ dan $- 5 b^{2}$. Hasil $\left(\frac{a^{2} b^{2}}{8}\right)\cdot\left(6 a - 5 b^{2}\right)$. Cek dengan distribusi.
**33.** $8xy$; sisa $2x^2y,-3x,5y^2$. Hasil $8xy(2x^2y-3x+5y^2)$.
**34.** Boleh. $v[4(v+3)-v]=v(3v+12)$ adalah identitas distribusi, tanpa membagi $v$.

### C. Koefisien relatif

**35.** $21$. Periksa dengan mengalikan faktor yang diminta $x^4y^2$ dengan sisa ini.
**36.** $- 28 m^{2} n$. Periksa dengan mengalikan faktor yang diminta $mn$ dengan sisa ini.
**37.** $3 u^{3} v$. Periksa dengan mengalikan faktor yang diminta $12u^2$ dengan sisa ini.
**38.** $x^{2} \left(y - 4\right)$. Periksa dengan mengalikan faktor yang diminta $16$ dengan sisa ini.
**39.** $16 x^{2}$. Periksa dengan mengalikan faktor yang diminta $y-4$ dengan sisa ini.
**40.** $6 a^{2} \left(b + 5\right)^{2}$. Periksa dengan mengalikan faktor yang diminta $3a(b+5)^2$ dengan sisa ini.
**41.** $3 p \left(p - 2\right)^{2}$. Periksa dengan mengalikan faktor yang diminta $-5p(p-2)$ dengan sisa ini.
**42.** $\frac{7}{12}$. Periksa dengan mengalikan faktor yang diminta $x^2z^4$ dengan sisa ini.
**43.** $\frac{x z^{2}}{2}$. Periksa dengan mengalikan faktor yang diminta $\frac7{6}xz^2$ dengan sisa ini.
**44.** $6 a c^{3}$. Periksa dengan mengalikan faktor yang diminta $0.07ac^2$ dengan sisa ini.
**45.** $5 r s$. Periksa dengan mengalikan faktor yang diminta $6r^2s^3$ dengan sisa ini.
**46.** $24 \left(a - b\right) \left(a + b\right)$. Periksa dengan mengalikan faktor yang diminta $(a+b)^2$ dengan sisa ini.
**47.** $\left(u - 3\right)^{2}$. Periksa dengan mengalikan faktor yang diminta $9$ dengan sisa ini.
**48.** $11 y^{3}$. Periksa dengan mengalikan faktor yang diminta $y^2$ dengan sisa ini.
**49.** $21 x^{2} y^{2}$. Periksa dengan mengalikan faktor yang diminta $xy^3$ dengan sisa ini.
**50.** $1$. Periksa dengan mengalikan faktor yang diminta $-4a^2b$ dengan sisa ini.
**51.** $5 \left(q - 2\right)^{2}$. Periksa dengan mengalikan faktor yang diminta $q-2$ dengan sisa ini.
**52.** $2 \left(x - y\right)^{2}$. Periksa dengan mengalikan faktor yang diminta $3(x-y)$ dengan sisa ini.
**53.** $5x^2-3x$ dan $1$. Koefisien relatif terhadap pilihan peubah.
**54.** Tidak, nilai hasil bagi menjadi $0/0$. Tetapi identitas formal $12x=12\cdot x$ memberi koefisien 12.
**55.** Tidak. Jika $xG=x+2$ untuk seluruh real maka $x=0$ memberi $0=2$, kontradiksi.

### D. Nyatakan hubungan dan target

**56.** Nilai q adalah delapan kali p.
**57.** Nilai b lima belas lebih besar dari a.
**58.** Nilai z sebelas lebih kecil dari c.
**59.** Lima kali m sama dengan dua belas kali n.
**60.** d sama dengan h dibagi tujuh.
**61.** w adalah tujuh per delapan kali k.
**62.** P sama dengan 18 ditambah 0,65 kali c.
**63.** r sama dengan enam kali kubik t dikurangi delapan.
**64.** Kuadrat u sama dengan tujuh kali pangkat lima a ditambah empat kali b; belum menentukan tanda u.
**65.** I adalah jumlah tiga kali kuadrat m kali pangkat empat q dan 0,82 kali n.

### E. Evaluasi rumus secara eksak

**66.** Substitusi: $T=7\cdot \left(-6\right)-9=-51$.
**67.** Substitusi: $P=4\cdot \left(-3\right)^{3}-3\cdot \left(-3\right)^{2}+\left(-3\right)+2=-136$.
**68.** Substitusi: $Q=2\cdot \left(-2\right)^{2}\cdot 3-3\cdot 3^{3}+4=-53$.
**69.** Substitusi: $p=\frac{990}{18}=55$ kPa.
**70.** Substitusi: $p=\frac{990}{55}=18$ kPa.
**71.** Substitusi: $F=\frac{9\cdot \left(-15\right)}{5}+32=5$ derajat Fahrenheit.
**72.** Substitusi: $F=\frac{9\cdot \frac{25}{2}}{5}+32=\frac{109}{2}$ = $54.5$ derajat Fahrenheit.
**73.** Substitusi: $z=\frac{53-61}{\frac{12}{5}}=\frac{-10}{3}$; dua desimal $-3.33$.
**74.** Substitusi: $z=\frac{18-12}{\frac{14}{5}}=\frac{15}{7}$; dua desimal $2.14$.
**75.** Substitusi: $K \approx 2\cdot \frac{157}{50}\cdot \frac{25}{4}=\frac{157}{4}$ = $39.25$ cm. Nilai tersebut adalah pendekatan terhadap besaran model sebenarnya.
**76.** Substitusi: $A \approx \frac{157}{50}\cdot \left(\frac{17}{2}\right)^{2}=\frac{45373}{200}$ = $226.865$ cm². Nilai tersebut adalah pendekatan terhadap besaran model sebenarnya.
**77.** Substitusi: $A=13\cdot \frac{15}{2}=\frac{195}{2}$ = $97.5$ m².
**78.** Substitusi: $K=2\cdot \frac{11}{3}+2\cdot \frac{25}{6}=\frac{47}{3}$ m.
**79.** Substitusi: $K=2\cdot \frac{17}{4}+2\cdot \frac{23}{5}=\frac{177}{10}$ = $17.7$ m.
**80.** Substitusi: $A=\frac{25}{2}\cdot 6=75$ cm².
**81.** Substitusi: $A=\frac{13\cdot \frac{15}{2}}{2}=\frac{195}{4}$ = $48.75$ cm².
**82.** Substitusi: $I=\frac{27}{6}=\frac{9}{2}$ = $4.5$ A.
**83.** Substitusi: $I=\frac{92}{16}=\frac{23}{4}$ = $5.75$ A.
**84.** Substitusi: $I=720000\cdot \frac{9}{200}\cdot 2=64800$ rupiah.
**85.** Substitusi: $I=1250000\cdot \frac{2}{25}\cdot \frac{1}{2}=50000$ rupiah.
**86.** Substitusi: $F=12\cdot \frac{7}{8}=\frac{21}{2}$ = $10.5$ N.
**87.** Substitusi: $F=12\cdot \frac{127}{20}=\frac{381}{5}$ = $76.2$ N.
**88.** Substitusi: $F=14\cdot 6=84$ N.
**89.** Substitusi: $p=8\cdot \left(-7\right)=-56$ kg m/s.
**90.** Substitusi: $p=\frac{17}{4}\cdot \frac{32}{5}=\frac{136}{5}$ = $27.2$ kg m/s.
**91.** Substitusi: $E=\frac{\frac{13}{2}\cdot \left(-4\right)^{2}}{2}=52$ J.
**92.** Substitusi: $E=\frac{\frac{36}{5}\cdot \left(\frac{19}{2}\right)^{2}}{2}=\frac{3249}{10}$ = $324.9$ J.
**93.** Substitusi: $T^2=3\cdot 7^{3}=1029$ s². Ini kuadrat periode, bukan periode.
**94.** Substitusi: $T^2=\frac{3}{2}\cdot \left(\frac{12}{5}\right)^{3}=\frac{2592}{125}$ = $20.736$ s². Ini kuadrat periode, bukan periode.
**95.** Substitusi: $T^2=\frac{7}{10}\cdot \left(\frac{5}{2}\right)^{3}=\frac{175}{16}$ = $10.9375$ s². Ini kuadrat periode, bukan periode.
**96.** Substitusi: $P=7200-6850=350$ unit uang.
**97.** Substitusi: $P=3150-3580=-430$ unit uang. Tanda negatif berarti kerugian.
**98.** Substitusi: $w=19\cdot 73+8=1395$.
**99.** Substitusi: $E \approx \frac{3}{500}\cdot 300000000^{2}=540000000000000$ (notasi ilmiah $5.4\cdot10^{14}$) J. Nilai tersebut adalah pendekatan terhadap besaran model sebenarnya.
**100.** Substitusi: $E \approx \frac{1}{40}\cdot 300000000^{2}=2250000000000000$ (notasi ilmiah $2.25\cdot10^{15}$) J. Nilai tersebut adalah pendekatan terhadap besaran model sebenarnya.
**101.** Substitusi: $x=2\cdot 7^{2}-3\cdot 7+15=92$ m.
**102.** Substitusi: $Q=\frac{21\cdot 96}{21+7}=72$ unit.
**103.** Substitusi: $V \approx \frac{157}{50}\cdot \left(12\cdot 6^{2}-\frac{6^{3}}{3}\right)=\frac{5652}{5}$ = $1130.4$ cm³. Nilai tersebut adalah pendekatan terhadap besaran model sebenarnya.
**104.** Substitusi: $Y=\frac{14}{5}\cdot 52-72=\frac{368}{5}$ = $73.6$ unit.
**105.** Substitusi: $D=\frac{30\cdot 9^{2}-9^{3}}{18000}=\frac{189}{2000}$ = $0.0945$ unit.
**106.** Substitusi: $C \approx 90+\frac{8\cdot 9^{2}}{3\cdot 90}-\frac{32\cdot 9^{4}}{5\cdot 90^{3}}=\frac{57714}{625}$ = $92.3424$ unit panjang. Nilai tersebut adalah pendekatan terhadap besaran model sebenarnya.
**107.** Tidak, meski ekspresi polinomial dapat dievaluasi. Nilai 12 di luar domain model.
**108.** Tidak, penyebut nol, juga volume model gas harus positif.
**109.** Tidak karena pembagian nol.
**110.** $x(0)=15$, jadi $92-15=77$ m. Bukan otomatis panjang lintasan.
**111.** $C=48+0-0=48$. Domain $d>0$ terpenuhi.
**112.** Tidak, model menetapkan $0\le h\le R$.

### F. Review kumulatif

**113.** $27x^{15}(x-3)^9$; $x\ne0,3$.
**114.** Besar jarak dari nol. $-\lvert-13\rvert=-13$.
**115.** $-[20+8]=-28$.
**116.** $64\cdot1/4\cdot4=64$.
**117.** $9.34\cdot10^{-6}$.
**118.** $-21x^6y^7$.
**119.** $-14+6=-8$.
**120.** $4-8=-4$.
**121.** $7(a+b)$ dan $5x^3$; dua suku terluar.
**122.** $12x^3y^5$.

## 10. Evaluasi penguasaan tanpa kunci
Kerjakan tanpa melihat pembahasan. Jelaskan struktur atau domain dan langkah pemeriksaan; angka akhir saja bukan cukup.

1. Tulis suku terluar $11x^2-4(x-y)^3+8$, lalu jelaskan perbedaan dengan suku di dalam $(x-y)$.
2. Jelaskan mengapa $(a+8)$ satu kelompok tetapi memiliki dua suku internal.
3. Tentukan dua daftar faktor dari $-24p^3q$.
4. Faktor bersama dari $36m^4n^2-48m^2n^5+60m^3n$; periksa dengan distribusi.
5. Faktor bersama dari $14(a-6)^2+21(a-6)^4$.
6. Ubah pembalikan tanda lalu cari faktor bersama $\frac58(u^2-v^2)+\frac5{12}(v^2-u^2)$.
7. Koefisien relatif $5x^2(y+3)$ dalam $-35x^4(y+3)^3$.
8. Koefisien $y^2$ dalam $4xy^2-6x^3y^2+7y$.
9. Jelaskan satu contoh saat identitas faktor tetap benar meski faktor yang dipilih bernilai nol.
10. Nyatakan hubungan $g^2=9a^3+5b$ dalam kalimat. Apa beda mencari $g^2$ dan $g$?
11. Evaluasi $P=5x^3-4x^2+2x+1$ pada $x=-2$.
12. Hitung skor $z=(x-\mu)/s$ dengan $x=34,\mu=41,s=2.3$ hingga dua desimal.
13. Keliling dan luas lingkaran $r=9.5$ cm dengan $\pi\approx3.14$; nyatakan satuannya.
14. Persegi panjang panjang $7\frac18$ m dan lebar $3\frac25$ m; keliling tepat.
15. Momentum serta energi kinetik klasik $m=3.6$ kg, $v=-5$ m/s; jelaskan tanda.
16. Hitung $T^2=ka^3$ untuk $k=1.7,a=3.5$. Jangan mencari $T$.
17. Model nonmedis $Q=\frac{n}{n+4}A$ untuk $n=12,A=72$; domain dan interpretasi.
18. Volume semibola model $\pi(Rh^2-h^3/3)$ dengan $R=10,h=4$ cm dan $\pi\approx3.14$.
19. Panjang kurva model $d+8s^2/(3d)-32s^4/(5d^3)$ dengan $d=50,s=5$ (unit seragam); periksa domain.
20. Model berlaku untuk $30\le L\le50$: $Y=3L-80$. Jelaskan perhitungan untuk $L=45$ dan kenapa $L=10$ tidak sah.

**Gerbang penguasaan:** target minimal 16/20, tetapi harus benar pada konsep struktur, faktor bersama, koefisien relatif, domain dan perbedaan evaluasi versus bukti. Apabila kesalahan menyangkut tanda atau satuan, ulangi bagian terkait; bila menganggap model berlaku di luar konteks, ulangi §4–6.

## 11. Ringkasan dan arah berikutnya
R2 §§4.2–4.3 diperiksa penuh. Bab ini menutup jenis keterampilan yang belum lengkap dalam Bab 1.1, 1.3 A–B, 2.1–2.3 dan 3.1 A–C. E4 (tujuan, ringkasan, latihan tambahan, kompetensi dan solusi terkait) tetap merupakan paket terpisah yang wajib dibaca dan diaudit. Lanjutkan paket tersebut sebelum Bab 3.2.

**Audit:** 122 latihan baru dengan pembahasan, 20 evaluasi, 63 pemeriksaan identitas simbolik eksak dan 188 substitusi rasional independen (AST Fraction vs hasil simbolik), 44 evaluasi numerik eksak dibandingkan dua implementasi; 6 identitas dan 22 perhitungan naratif juga diperiksa independen; soal konseptual diteliti manual. Kredit R2 §§4.2–4.3 hlm. 198–214, sejarah istilah H27 serta referensi sebelumnya.
