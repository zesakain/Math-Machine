# Bab 3.1 B — Perkalian polinomial: distribusi ganda, FOIL dan derajat hasil kali

> **Tujuan:** memahami mengapa setiap suku dalam suatu faktor polinomial harus berinteraksi dengan setiap suku faktor lainnya, melacak tanda dan pangkat pada hasil kali, mengalikan faktor lebih dari dua, membedakan kuadrat dari tanda negatif di depannya, serta membuktikan aturan derajat. Bukan sekadar menghafal FOIL.

Prasyarat: [Bab 3.1 A](ch03-01-polynomials.md) tentang monomial, suku sejenis, derajat dan distribusi; [Bab 2.3 A](ch02-03-exponents.md) tentang pangkat integer positif/nol; [Bab 2.3 B](ch02-03b-integer-powers.md) tentang tanda dan eksponen integer. Kita menggunakan bilangan real sebagai koefisien, dengan syarat domain pada ekspresi asal bila diperlukan.

**Sumber utama:** R2, Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §4.6 hlm. 227–239 hingga sebelum §4.7. Seluruh contoh, latihan dan review dibaca; hlm. 228–229, 231–232, 237–239 diperiksa visual, termasuk contoh distribusi bergambar dan pangkat. Penjelasan, tabel, bukti tambahan serta soal dalam Math-Machine dibuat orisinal. [Register rujukan](../../REFERENCES.md).

## 1. Mengapa perkalian berbeda dari penjumlahan?

Bayangkan suatu toko menjual kartu dalam tiga paket. Paket pertama terdiri dari 4 kartu biru dan 2 kartu kuning. Jika kita membeli tiga paket identik, banyak kartu biru adalah $3\cdot4=12$, kuning $3\cdot2=6$, sehingga total 18. Mengalikan jumlah dengan 3 berarti setiap bagian ikut dikalikan. Kita tidak boleh mengalikan hanya bagian pertama, lalu membawa bagian kedua tanpa perubahan.

Sekarang pakai simbol. Setiap paket mengandung $a$ kartu biru dan $b$ kartu kuning. Jumlah tiga paket:

```math
(a+b)+(a+b)+(a+b)=3a+3b.
```

Aritmetika ini adalah intuisi bagi identitas $3(a+b)=3a+3b$. Namun hukum distributif bekerja jauh melampaui bilangan asli. Faktor pengali dapat berupa bilangan negatif, pecahan, ataupun sebuah ekspresi yang bergantung pada peubah. Model paket hanya menggambarkan bagian bilangan asli; hukum operasi bilangan real memberikan dasar pengetahuan aljabarnya.

Di bab sebelumnya kita menjumlahkan $3x^2+5x^2=8x^2$. Pangkat tidak berubah karena jenis kuantitas tetap sama. Jika kita **mengalikan**, kita memperoleh $(3x^2)(5x^2)=15x^4$. Angka 15 berasal dari hasil kali 3 dengan 5, sementara pangkat 4 berasal dari dua faktor $x^2$ yang masing-masing memuat dua salinan $x$. Dua operasi berbeda, dua hukum berbeda.

| Operasi | Yang terjadi |
|---|---|
| $3x^2+5x^2$ | Tambah koefisien, pertahankan bagian variabel. |
| $3x^2\cdot5x^2$ | Kali koefisien, jumlahkan eksponen peubah yang sama. |
| $3x^2+5x^3$ | Tidak dapat digabung menjadi satu monomial. |
| $3x^2\cdot5x^3$ | Dapat digabung menjadi satu monomial $15x^5$. |

**Epistemologi:** hasil kali pangkat berasal dari definisi pangkat dan hukum operasi; distribusi adalah hukum real. Representasi kartu adalah model dari kasus khusus. Pernyataan tentang semua real tidak dibuktikan oleh model tersebut. R2 §4.6.2–4.6.3 hlm. 228 menyediakan dasar perkalian melalui distribusi.

### Kartu istilah dan kebiasaan bahasa

- **Multiplication** atau perkalian: dari akar Latin yang mengandung gagasan memperbanyak; **product** adalah hasil, **factor** suatu bagian yang dikalikan. Kredit sejarah H6 dan H16 serta [Bab 0.2](ch00-02-arithmetic.md). Contoh pada $4(x+7)$, $4$ dan $(x+7)$ adalah faktor, seluruh ekspresi adalah hasil kali. $x$ dan $7$ bukan faktor dari bentuk itu secara langsung; keduanya suku dalam faktor $(x+7)$.
- **Distribute**: asal Latin berkaitan dengan membagikan atau membagi ke bagian-bagian (H15). Secara formal, $a(b+c)=ab+ac$ dan $(a+b)c=ac+bc$. Kita mendistribusikan faktor terhadap jumlah, bukan terhadap hasil kali tanpa alasan.
- **Expand** atau ekspansi: akar Latin *expandere* menyampaikan gagasan membuka atau merentangkan (H15). Di sini berarti menulis hasil kali sebagai jumlah suku menggunakan hukum operasi. Beda dari evaluasi: ekspansi $2(x+3)=2x+6$ tidak menetapkan nilai $x$.
- **FOIL**: singkatan dari *First, Outer, Inner, Last*. R2 hlm. 231 menamai empat pasangan hasil kali dua binomial. Ini suatu **mnemonik**, yaitu alat bantu mengingat; dari Yunani *mnēmonikos*, berkaitan dengan ingatan (H25). Bukan aksioma baru. Tidak cocok sebagai empat langkah lengkap ketika suatu faktor memiliki lebih dari dua suku.
- **Grid** atau kisi/tabel: dalam penggunaan ini, baris dan kolom memuat pasangan hasil kali; istilah Inggris terbentuk dari *gridiron* (H25). Tabel adalah alat mencatat, bukan operasi matematika baru.
- **Derajat hasil kali** ialah jumlah derajat kedua polinomial tak nol (teorema yang akan kita buktikan). Koefisien utama ialah koefisien dari suku derajat tertinggi dalam satu peubah. Untuk banyak peubah, jika derajat total sama, kita akan menggunakan urutan tertentu guna menghindari dugaan yang keliru tentang suku utama.

## 2. Perkalian dua monomial, tanda dan pangkat

Mulailah dari $(-7x^3y^2)(4xy^5)$. Kita dapat mengelompokkan bilangan, lalu faktor dengan peubah sama berkat asosiativitas dan komutativitas perkalian:

```math
\begin{aligned}
(-7x^3y^2)(4xy^5)
&=(-7)(4)(x^3x)(y^2y^5)\\
&=-28x^{3+1}y^{2+5}\\
&=-28x^4y^7.
\end{aligned}
```

Perhatikan bahwa eksponen tidak dikalikan. $x^3x=x^4$; $(x^3)^2=x^6$. Perbedaan pertama menggabungkan banyak faktor $x$ dari dua tempat, sedangkan kedua mengulang seluruh produk tiga faktor sebanyak dua kali. Jika faktor $z$ tidak tampak dalam salah satu monomial, kita boleh memperlakukan eksponennya nol di dalam notasi monomial formal.

Contoh: $(12a^3b)(-5a^4c^2)=-60a^7bc^2$. Suku $b$ dan $c^2$ bukan sejenis, tetapi dalam hasil kali keduanya tetap hadir sebagai faktor yang berbeda. Tidak ada alasan menggabungkan $bc^2$ menjadi $b^3$ atau $c^3$.

### Koefisien pecahan dan desimal

Kita juga dapat mengalikan koefisien rasional. Contoh:

```math
\left(-\frac{7}{9}r^2s^4\right)\left(\frac{6}{5}r^3s\right)
=-\frac{42}{45}r^5s^5=-\frac{14}{15}r^5s^5 .
```

Untuk desimal berhingga kita boleh kembali ke pecahan berpenyebut pangkat sepuluh. Misalnya $2{,}40(1{,}25x^2-3{,}15xy)$:

```math
\begin{aligned}
\frac{240}{100}\cdot\frac{125}{100}&=\frac{30000}{10000}=3,\\
\frac{240}{100}\cdot\left(-\frac{315}{100}\right)&=-\frac{75600}{10000}=-7.56.
\end{aligned}
```

Hasil $3x^2-7{,}56xy$. Kita memperlakukan data sebagai bilangan eksak dalam soal ini, bukan pengukuran yang mesti dibulatkan menurut angka penting. Jika soal menyatakan ketidakpastian pengukuran, lihat [Bab 2.3 C](ch02-03c-scientific-notation.md).

**Domain:** pada $(2r^3s^0)(5rs)$ dengan $s\ne0$, hasilnya $10r^4s$, syarat $s\ne0$ tetap dipertahankan. Penulisan formal monomial konstan dalam sebuah peubah berbeda dari menghitung $0^0$ pada ekspresi asal. Demikian pula $(3x^{-1})(2x^2)=6x$ hanya untuk $x\ne0$; bentuk asal bukan produk dua polinomial dalam $x$, walaupun hasil tereduksi mempunyai bentuk polinomial.

Kredit: R2 §4.6.2–4.6.4 hlm. 228–229; hukum pangkat dari Bab 2.3.

## 3. Monomial dikalikan polinomial: semua suku terkena faktor

### Distribusi dengan dua atau lebih suku

Identitas $M(A+B)=MA+MB$ berlaku bagi semua real. Karena jumlah tiga suku berarti $(A+B)+C$, kita dapat mendistribusikan dua kali:

```math
\begin{aligned}
M(A+B+C)&=M((A+B)+C)\\
&=M(A+B)+MC\\
&=MA+MB+MC.
\end{aligned}
```

Bagi empat suku, kelompokkan tiga suku pertama dan suku keempat. Ulangi alasan yang sama. Maka untuk jumlah berhingga, faktor luar selalu mengenai setiap suku. Ini bukan aturan yang hanya benar untuk tiga suku; pembuktiannya dapat diperpanjang satu suku pada setiap langkah. Prinsip induksi formal dibahas lebih jauh kelak.

**Contoh 1:** $-6(4x-7)$.

```math
-6(4x-7)=(-6)(4x)+(-6)(-7)=-24x+42.
```

Perhatikan tanda suku $-7$; hasil kali $-6$ dengan $-7$ positif.

**Contoh 2:** $(3a^2-5b+8)(-2a)$.

```math
\begin{aligned}
&(-2a)(3a^2)+(-2a)(-5b)+(-2a)(8)\\
&=-6a^3+10ab-16a.
\end{aligned}
```

Faktor monomial terletak di kanan, tetapi komutativitas membuat kita bisa memindahkannya ke kiri. Tidak ada perbedaan hukum.

**Contoh 3:** $4p^2q^3(3p^4q-5p^2r^2+2q^5r+7)$.

| Suku dalam kurung | Dikalikan dengan $4p^2q^3$ |
|---|---|
| $3p^4q$ | $12p^6q^4$ |
| $-5p^2r^2$ | $-20p^4q^3r^2$ |
| $2q^5r$ | $8p^2q^8r$ |
| $7$ | $28p^2q^3$ |

Hasilnya, tulis derajat total menurun jika ingin konsisten dengan bab sebelumnya:

```math
8p^2q^8r+12p^6q^4-20p^4q^3r^2+28p^2q^3.
```

Tidak ada suku sejenis setelah produk, sehingga kita hanya mengurutkan. Jumlah suku hasil sama dengan jumlah suku faktor polinomial bila faktor monomial tidak nol dan bentuk awal tereduksi. Alasannya, penambahan eksponen monomial tetap pada dua daftar eksponen yang berbeda tidak dapat membuatnya sama. Jika faktor monomial nol, seluruh hasil nol.

### Hubungan dengan penjumlahan berulang

Untuk bilangan seperti $2+4$ di faktor kedua, $(a+b)(2+4)$ dapat dipahami sebagai dua salinan $(a+b)$ ditambah empat salinan lainnya. Mengelompokkan salinan dari tiap huruf menghasilkan $(2+4)a+(2+4)b=6a+6b$. Ini menjelaskan mengapa baik menghitung $2+4$ dahulu maupun mendistribusikan ke setiap suku konsisten. Untuk faktor seperti $(a+b)(c+d)$ kita tak lagi punya jumlah salinan integer tertentu, tetapi hukum distributif memberikan pola yang sama untuk semua real.

### Tanda pada kelompok utuh

Tanda $+$ di depan kurung dapat dipahami sebagai pengali $+1$. Tanda $-$ di depan kurung sebagai pengali $-1$:

```math
\begin{aligned}
+(5x^3-2x+9)&=5x^3-2x+9,\\
-(5x^3-2x+9)&=-5x^3+2x-9,\\
-(-7u^4+3uv-6)&=7u^4-3uv+6.
\end{aligned}
```

Jangan salah memahami tanda dalam kurung. Jika tanda minus berada di antara dua kelompok, $(A+B)-(C-D)=A+B-C+D$. Jika dua tanda negatif berurutan mengapit keseluruhan ekspresi, $-(-(A+B))=A+B$. Keduanya adalah hasil kali dengan invers aditif, bukan aturan visual tanpa dasar.

Kredit: R2 §4.6.2–4.6.7 hlm. 228–230, termasuk monomial di kanan, tanda plus/minus implisit dan eksplisit, eksponen nol, desimal, serta contoh bergambar yang diperiksa.

## 4. Perkalian dua binomial: FOIL sebagai akibat distribusi

Kita ingin mengetahui bentuk terbuka $(a+b)(c+d)$. Kita pilih faktor kanan sebagai satu objek sementara, lalu mendistribusikan faktor kiri. Sesudah itu buka tiap kelompok:

```math
\begin{aligned}
(a+b)(c+d)
&=a(c+d)+b(c+d)\\
&=ac+ad+bc+bd.
\end{aligned}
```

Empat hasil kali muncul secara wajib karena ada dua pilihan suku di kiri, dua di kanan. Tak satu pun boleh dihilangkan. Jika ada dua hasil kali sejenis, jumlahkan **setelah** membentuk semuanya.

| Pasangan | FOIL | Artinya |
|---|---|---|
| $a\cdot c$ | First | Suku awal setiap faktor. |
| $a\cdot d$ | Outer | Dua suku yang letaknya terluar. |
| $b\cdot c$ | Inner | Dua suku yang letaknya di tengah. |
| $b\cdot d$ | Last | Suku akhir setiap faktor. |

Tidak perlu menghafal keempat kata bila kamu sudah bisa menurunkan identitas. Mnemonik berguna sebagai daftar pemeriksaan saat menulis.

### Contoh bertanda

Hitung $(3x-8)(2x+5)$.

```math
\begin{aligned}
(3x-8)(2x+5)
&=3x(2x+5)-8(2x+5)\\
&=6x^2+15x-16x-40\\
&=6x^2-x-40.
\end{aligned}
```

Jika kamu menulis $6x^2-40$ saja, kamu telah melewatkan dua hasil kali silang. Jika kamu menulis $15x+16x$, tanda dari $-8$ hilang. Tulislah empat produk terlebih dulu; lebih lambat tetapi dapat diperiksa.

Dengan dua peubah, perhatikan monomial sejenis yang urutan hurufnya tidak sama:

```math
\begin{aligned}
(4u-3v)(2u+7v)
&=8u^2+28uv-6vu-21v^2\\
&=8u^2+22uv-21v^2.
\end{aligned}
```

$vu=uv$ berkat komutativitas, sehingga $28uv-6vu=22uv$. Perhatikan bahwa $u^2$ dan $v^2$ tidak sejenis jika peubah bebas. Apabila soal kemudian memberikan $u=v$, kita dapat menyederhanakan lagi pada domain terbatas itu, bukan sebagai identitas umum.

### Gambaran pembagian luas

Untuk $a,b,c,d\ge0$, persegi panjang dengan sisi $a+b$ dan $c+d$ dapat dibagi menjadi empat bagian. Area formal masing-masing adalah $ac$, $ad$, $bc$, $bd$. Tabel berikut merupakan ilustrasi orisinal dari struktur tersebut:

|   | Lebar $c$ | Lebar $d$ |
|---|---:|---:|
| Tinggi $a$ | $ac$ | $ad$ |
| Tinggi $b$ | $bc$ | $bd$ |

Menjumlah empat area memberi luas keseluruhan. Untuk bilangan negatif, panjang fisik tidak mempunyai interpretasi yang sama, tetapi distribusi aljabar tetap berlaku. Kita tidak membuktikan kasus negatif menggunakan persegi panjang; kita membuktikannya dari aksioma real.

Kredit: R2 §4.6.8–4.6.10 hlm. 230–233; struktur umum FOIL dan contoh visual hlm. 231–232. Bentuk tabel dan contoh merupakan elaborasi orisinal.

## 5. Dua polinomial dengan berapa pun suku: kisi perkalian

FOIL memiliki empat sel karena kedua faktor binomial. Misalkan faktor yang pertama memiliki tiga suku dan faktor yang kedua dua. Kita memerlukan enam. Misalnya:

```math
(2x^2-3x+4)(x-5).
```

Tulis tabel hasil kali dengan tanda pada setiap judul baris/kolom.

| Faktor kiri | $x$ | $-5$ |
|---|---|---|
| $2x^2$ | $2x^3$ | $-10x^2$ |
| $-3x$ | $-3x^2$ | $15x$ |
| $4$ | $4x$ | $-20$ |

Kumpulkan menurut pangkat:

```math
2x^3+(-10-3)x^2+(15+4)x-20
=2x^3-13x^2+19x-20.
```

Enam sel berbeda menghasilkan empat suku. Dua pasang bagian variabel sejenis bergabung. Bila faktor pertama memiliki $m$ suku dan faktor kedua $n$ suku, ada $mn$ hasil kali sebelum menggabungkan. Perhatikan bahwa pernyataan tentang $mn$ adalah banyak pasangan, bukan selalu jumlah suku **hasil akhir**.

### Ekspansi dua trinomial

Hitung $(x^2-2x+3)(4x^2+x-6)$.

```math
\begin{aligned}
&x^2(4x^2+x-6)-2x(4x^2+x-6)+3(4x^2+x-6)\\
&=4x^4+x^3-6x^2-8x^3-2x^2+12x+12x^2+3x-18\\
&=4x^4-7x^3+4x^2+15x-18.
\end{aligned}
```

Sembilan hasil kali sebelum penggabungan. Di kolom $x^2$ terkumpul tiga koefisien $-6,-2,12$; jumlahnya 4. Di kolom $x^3$ ada $1,-8$; jumlah -7. Kita dapat memakai tabel bila menulis satu baris panjang terasa sulit.

### Metode umum menggunakan indeks

Indeks hanyalah penanda tempat dalam daftar. Misalkan $P=a_1+\cdots+a_m$ dan $Q=b_1+\cdots+b_n$, dengan setiap $a_i,b_j$ adalah suku bertanda, termasuk bagian variabel. Distribusikan dulu $Q$ ke setiap $a_i$, lalu setiap $a_i$ ke semua $b_j$. Dalam notasi penjumlahan berhingga:

```math
\left(\sum_{i=1}^{m}a_i\right)\left(\sum_{j=1}^{n}b_j\right)
=\sum_{i=1}^{m}\sum_{j=1}^{n}a_ib_j.
```

Arti sisi kanan: ambil $i=1$, buat $n$ hasil kali untuk $j=1,\ldots,n$; lanjut $i=2$ sampai $i=m$. Hukum komutatif/asosiatif penjumlahan mengizinkan pengurutan kembali untuk menggabungkan suku sejenis. Tidak ada penjumlahan tak hingga di sini, tidak ada pertukaran limit, dan tidak ada aturan tambahan selain distribusi berhingga. Bentuk pangkat dalam satu peubah memberi jalur koefisien yang lebih terstruktur.

Misalkan $P(x)=\sum_{i=0}^{m}a_i x^i$ dan $Q(x)=\sum_{j=0}^{n}b_j x^j$. Jika ingin mengetahui koefisien $x^k$ pada $P(x)Q(x)$, kita hanya perlu pasangan $i+j=k$:

```math
c_k=\sum_{\substack{0\le i\le m,\ 0\le j\le n\\i+j=k}} a_i b_j.
```

Contoh: $P=2x^2+3x-5$, $Q=-x^2+4x+8$. Untuk $x^2$, pasangan pangkat $(2,0),(1,1),(0,2)$ memberi $2\cdot8+3\cdot4+(-5)(-1)=33$. Untuk $x^4$, pasangan $(2,2)$ saja memberi $-2$. Hasil seluruh produk $-2x^4+5x^3+33x^2+4x-40$; kamu dapat memeriksa semua pasangan untuk masing-masing pangkat.

Cara ini juga menunjukkan mengapa tanda negatif dan suku konstan tidak boleh dilewatkan. Indeks 0 menunjuk koefisien konstan. Jika suatu pangkat tidak tampak, koefisiennya nol. Itu membuat formula tetap sah tanpa mengarang suku baru.

Kredit: R2 §4.6.8–4.6.10 hlm. 230–233 dan latihan 236–237; pembuktian dengan indeks serta formula koefisien adalah pengembangan orisinal dari distribusi.

## 6. Lebih dari dua faktor; kuadrat dan pangkat tiga

Asosiativitas perkalian real menyatakan $(AB)C=A(BC)$. Bila $A,B,C$ ekspresi polinomial, prinsip yang sama berlaku pada tiap nilai peubah. Karena itu kamu dapat memilih pasangan mana dahulu yang paling mudah dikalikan.

**Contoh:** $-3x^2(x-4)(2x+7)$. Kalikan dua binomial terlebih dahulu:

```math
\begin{aligned}
(x-4)(2x+7)&=2x^2+7x-8x-28=2x^2-x-28,\\
-3x^2(2x^2-x-28)&=-6x^4+3x^3+84x^2.
\end{aligned}
```

Mendistribusikan $-3x^2$ dulu ke $(x-4)$ memberi $-3x^3+12x^2$, lalu hasil kali binomial, juga memberikan hasil yang sama. Perbedaannya hanya pengelompokan kerja. Faktor lebih dari dua jangan diperlakukan dengan FOIL empat sel, karena FOIL bukan aturan untuk perkalian tiga faktor.

### Kuadrat berbeda dengan pengali dua

$(x+7)^2$ artinya $(x+7)(x+7)$, **bukan** $2(x+7)$ dan bukan $x^2+49$. Ekspansi:

```math
(x+7)^2=x^2+7x+7x+49=x^2+14x+49.
```

Kedua hasil kali silang menyumbang $14x$. Untuk $(2a-5)^2$, kedua faktor sama persis:

```math
(2a-5)(2a-5)=4a^2-10a-10a+25=4a^2-20a+25.
```

Jika tanda minus di luar pangkat, $( - (2a-5)^2)$ berarti negatif dari seluruh kuadrat: $-4a^2+20a-25$. Jika tanda negatif termasuk basis $(-(2a-5))^2$, hasil kembali positif $(2a-5)^2$. Prioritas pangkat dan tanda dibahas di Bab 2.3; jangan hilangkan kurung. 

Untuk pangkat tiga, ulangi proses. Hitung $(t-2)^3$. 

```math
\begin{aligned}
(t-2)^3&=(t-2)^2(t-2)\\
&=(t^2-4t+4)(t-2)\\
&=t^3-2t^2-4t^2+8t+4t-8\\
&=t^3-6t^2+12t-8.
\end{aligned}
```

Rumus cepat untuk beberapa hasil kali binomial khusus merupakan materi Bab 3.1 C. Saat ini prioritasnya memahami sumber hasil kali silang. Menulis semua sel akan tetap benar pada $(x^2-3y)^2$ atau $(x^2+2x+5)^3$; formula binomial khusus harus dipakai dengan syarat tepat.

### Pengembangan melalui faktor majemuk

Jika ada faktor monomial dan dua polinomial dua peubah, kelompokkan suku secara sistematis:

```math
\begin{aligned}
2a^2b(a-3b)(a^2+2b)
&=2a^2b(a^3+2ab-3a^2b-6b^2)\\
&=2a^5b+4a^3b^2-6a^4b^2-12a^2b^3\\
&=2a^5b-6a^4b^2+4a^3b^2-12a^2b^3.
\end{aligned}
```

Derajat tertinggi dua suku pertama sama-sama 6, tetapi bagian variabel berbeda. Urutan monomial derajat 6 lalu derajat 5 hanyalah konvensi. 

Kredit: R2 §4.6.9–4.6.10 hlm. 231–233 dan latihan hlm. 237–238; kuadrat bertanda negatif dan pangkat tiga dibahas secara eksplisit.

## 7. Teorema derajat, koefisien utama dan kasus nol

### Kasus satu peubah

Misalkan $P$ dan $Q$ polinomial real tak nol dengan derajat $m,n$. Tulis $a_m$ dan $b_n$ sebagai koefisien utama. Karena bukan nol, hasil kali $a_m b_n$ bukan nol pada bilangan real (hasil ini mengikuti hukum invers dari Bab 2.1 B).

**Klaim:**

```math
\deg(PQ)=\deg P+\deg Q=m+n.
```

Mengapa? Setiap suku hasil kali memiliki eksponen $i+j$ dengan $i\le m$ dan $j\le n$. Nilainya paling besar $m+n$. Kapan jumlah mencapai $m+n$? Hanya jika $i=m$ dan $j=n$; bila $i<m$ atau $j<n$, jumlah pasti kurang. Jadi koefisien pangkat tertinggi sama dengan $a_mb_n$, dan pasti bukan nol. Semua suku lain tidak bisa membatalkannya karena memiliki pangkat lebih kecil. Ini membuktikan klaim.

Misalnya $P=5x^7+2x-9$, $Q=-3x^4+8$. Tanpa ekspansi, kita tahu derajat 11 dan koefisien utama -15. Ekspansi dapat dipakai untuk menentukan suku lain, tetapi tidak diperlukan apabila soal hanya meminta derajat.

**Kasus batas:** jika $P=0$ maka $PQ=0$; derajat hasil tidak ditentukan oleh definisi derajat nol pada bab sebelumnya. Jika $P$ konstanta tak nol, derajat $P=0$; mengalikan dengan konstanta itu mempertahankan derajat $Q$. Tidak boleh membagi dengan koefisien nol.

### Kasus derajat total beberapa peubah

Batas atas derajat total hasil kali mudah: derajat monomial $MN$ adalah jumlah derajat $M,N$, karena setiap eksponen per peubah dijumlahkan. Tidak ada hasil kali yang melebihi $m+n$. Namun ada beberapa monomial yang dapat mencapai derajat total itu; apakah semuanya bisa saling membatalkan? Kita perlu alasan tambahan.

Untuk peubah yang sudah ditentukan urutannya, urutkan setiap daftar eksponen menurut dua aturan: (1) derajat total lebih besar didahulukan, (2) jika derajat total sama, lihat eksponen peubah pertama, lalu kedua, dan seterusnya; pada posisi pertama yang berbeda, nilai lebih besar didahulukan. Bilangan eksponen tidak diubah oleh pilihan urutan ini; kita hanya memilih satu suku tertinggi secara konsisten.

Contoh dalam urutan $x,y$: di antara $x^3y$ dan $x^2y^2$, kedua derajat 4. Kita memilih $x^3y$ karena eksponen pertama 3 lebih besar dari 2.

Sifat urutan itu: menambahkan daftar eksponen yang sama pada dua daftar yang terurut tidak mengubah urutannya. Jika tadinya derajat total berbeda, penambahan yang sama mempertahankan selisih derajat. Jika tadinya derajat sama, semua koordinat sebelum perbedaan pertama tetap sama dan pada koordinat berbeda selisihnya tetap. Jadi sifat itu terbukti.

Pilih suku tertinggi masing-masing faktor dengan aturan ini. Hasil kali keduanya lebih tinggi dalam urutan tersebut dibandingkan hasil kali yang salah satu sukunya lebih kecil. Alasannya, ganti suku yang lebih kecil dengan tertinggi meningkatkan daftar jumlah eksponen menurut sifat tadi; apabila keduanya lebih kecil, lakukan dua penggantian.

Akibatnya tidak ada pasangan lain yang memberikan daftar eksponen tertinggi yang sama. Koefisien hasil kali tersebut tak nol, sehingga setidaknya satu monomial berderajat total $m+n$ bertahan. Teorema derajat produk juga berlaku untuk derajat total beberapa peubah.

### Akibat penting: produk nol

Dari teorema, produk dua polinomial real tak nol tidak mungkin nol sebagai polinomial. Dengan kata lain, jika $PQ$ adalah polinomial nol, setidaknya salah satu faktor adalah polinomial nol. Ini **berbeda** dari pernyataan tentang suatu nilai $x$. Misal $(x-2)(x+3)$ bukan polinomial nol, tetapi hasilnya bernilai nol untuk $x=2$ dan $x=-3$.

Untuk setiap nilai tertentu yang terdefinisi, jika $P(x)Q(x)=0$, maka $P(x)=0$ atau $Q(x)=0$ (hukum hasil kali nol pada real; jika satu faktor tak nol, kalikan kedua sisi dengan inversnya). Inilah salah satu dasar menyelesaikan persamaan melalui faktorisasi kelak di Bab 3.2/4. 

Ingat contoh dari bab sebelumnya $1/(x^2+1)$. Andaikan ia identik dengan suatu polinomial $P(x)$ pada seluruh real. Maka $(x^2+1)P(x)=1$ pada seluruh real. Sebagai polinomial formal, hasil kali dengan $P$ tak nol tidak dapat memiliki derajat nol.

Untuk menyimpulkan ketidaksamaan sebagai fungsi, kita masih membutuhkan fakta bahwa dua polinomial yang sama nilainya pada semua real mempunyai koefisien identik (kelak dibuktikan dari sifat akar). Kita telah membuktikan batas formal, bukan mengandaikan teorema kesamaan fungsi tanpa menyatakan premisnya.

Kredit: R2 hlm. 215–217 memperkenalkan derajat dan §4.6 mengajarkan ekspansi; pembuktian sifat derajat dan hasil kali nol formal adalah pengembangan orisinal. Hukum real yang mendasari telah dibuktikan/ditetapkan di Bab 2.1.

## 8. Membaca perintah operasi campuran dan memeriksa pekerjaan

Ketika soal meminta “tambahkan polinomial $A$ kepada $B$”, operasinya $B+A$ (komutatif). Ketika soal meminta “kurangkan $A$ dari $B$”, operasinya **$B-A$**, bukan $A-B$. Perkalian juga sering diungkapkan dalam kalimat: “tambahkan tiga kali $U$ kepada lima kali $V$” menjadi $5V+3U$. Tulis kelompok secara eksplisit sebelum membuka.

**Contoh 1:** Kurangkan $7x^2-4x+9$ dari $2x^2+6x-3$.

```math
\begin{aligned}
&(2x^2+6x-3)-(7x^2-4x+9)\\
&=2x^2+6x-3-7x^2+4x-9\\
&=-5x^2+10x-12.
\end{aligned}
```

**Contoh 2:** Tambahkan empat kali $2a^2-3a+1$ kepada negatif tiga kali $a^2+2a-5$.

```math
-3(a^2+2a-5)+4(2a^2-3a+1)
=-3a^2-6a+15+8a^2-12a+4
=5a^2-18a+19.
```

**Contoh 3:** $2(x-3)(x+5)-(x^2-4x+1)$.

```math
\begin{aligned}
2(x^2+2x-15)-(x^2-4x+1)
&=2x^2+4x-30-x^2+4x-1\\
&=x^2+8x-31.
\end{aligned}
```

Perkalian faktor dilakukan dahulu, pengurangan seluruh kelompok dilakukan setelah itu. Memulai dengan mencoret $x$ dari dua faktor adalah salah; penjumlahan suku sejenis baru dapat dilakukan pada bentuk jumlah hasil kali yang sah.

### Pemeriksaan mandiri

1. Catat bentuk faktor dan domain, bukan hanya huruf. Jangan menghilangkan syarat pembagi atau pangkat negatif.
2. Tentukan banyak suku pada setiap faktor. Sediakan kisi $m$ baris dan $n$ kolom, atau susun satu monomial kali setiap kelompok.
3. Isi semua pasangan; koefisien bertanda tetap ikut. Jika ada faktor di depan seluruh ekspresi, distributif berlaku ke seluruh hasil kali.
4. Kelompokkan daftar eksponen yang sama. Tambahkan koefisien, jangan mengalikan lagi.
5. Urutkan, buang suku nol. Gunakan teorema derajat ketika kedua faktor tidak nol. Untuk jumlah dua produk, mungkin terjadi pembatalan, jadi teorema derajat produk hanya berlaku pada masing-masing produk sebelum penjumlahan.
6. Periksa melalui nilai khusus yang nyaman, misalnya $x=0$ atau $x=1$, bila masuk domain. $x=0$ memeriksa suku konstan; $x=1$ memeriksa jumlah koefisien. Kedua uji itu **bukan** bukti identitas umum. Pembuktian tetap berasal dari distribusi dan penggabungan.

Sebagai contoh uji, $(3x-8)(2x+5)$ pada $x=0$ memberi $-40$; pada $x=1$ memberi $(-5)(7)=-35$. Bentuk $6x^2-x-40$ menghasilkan -40 dan -35. Derajat 2 juga cocok. Jika seseorang menulis $6x^2-2x-40$, uji kedua memberi -36 sehingga terdapat kesalahan koefisien. Jika jawaban lain lolos keduanya, belum tentu benar: $x^2-x$ bernilai nol di kedua titik. Pemeriksaan itu membantu menemukan kesalahan; distribusi lengkap membuktikan identitas.

### Koneksi dengan model

Untuk sebuah kebun persegi panjang, lebar $x+4$ meter dan panjang $2x+3$ meter. Agar model masuk akal, misalkan $x\ge0$. Luas $A=(x+4)(2x+3)=2x^2+11x+12$ meter persegi. Jika dua perluasan lahan yang sama dilakukan, jangan mengalikan luas dengan luas lain; jumlahkan luas atau gunakan faktor 2 sesuai besaran yang dimodelkan. Unit dan domain model bukan sekadar dekorasi. 

Kredit: R2 §4.6.11–4.6.14 hlm. 233–239 menuntut penambahan/pengurangan lisan dan review dari bab sebelumnya; model serta pemeriksaan di sini orisinal.

## 9. Latihan bertingkat
Kerjakan semua kelompok secara bertahap. Untuk soal produk tulis seluruh hasil kali sementara atau isi kisi, lalu kelompokkan. Pada soal dengan domain, pertahankan syarat asal. Jangan melewatkan soal bahasa karena memahami urutan pengurangan sama pentingnya dengan operasi itu sendiri.

### A. Monomial, koefisien bertanda dan distribusi satu faktor

1. Sederhanakan $-11x^{3}y^{2}\cdot 7xy^{5}$.
2. Sederhanakan $13a^{4}b^{2}\cdot\left(-2a^{3}c\right)$.
3. Sederhanakan $\frac{5}{8}r^{4}s\cdot \frac{-12}{25}r^{2}s^{5}$.
4. Sederhanakan $12\left(x+13\right)$.
5. Sederhanakan $7\left(y+12\right)$.
6. Sederhanakan $5\left(r-14\right)$.
7. Sederhanakan $3\left(11x-7\right)$.
8. Sederhanakan $4\left(9m+11\right)$.
9. Sederhanakan $9\left(6t-13\right)$.
10. Sederhanakan $-11\left(a+4\right)$.
11. Sederhanakan $-7\left(b+12\right)$.
12. Sederhanakan $-8\left(x-3\right)$.
13. Sederhanakan $-3\left(k-13\right)$.
14. Sederhanakan $-9\left(7a+2\right)$.
15. Sederhanakan $-6\left(11y-7\right)$.
16. Sederhanakan $12\left(9-4x\right)$.
17. Sederhanakan $x\left(x+13\right)$.
18. Sederhanakan $y\left(y-12\right)$.
19. Sederhanakan $\left(m-9\right)m$.
20. Sederhanakan $k\left(k+17\right)$.
21. Sederhanakan $-7m\left(2m-11\right)$.
22. Sederhanakan $6x\left(5x-9\right)$.
23. Sederhanakan $-3a\left(4a+7\right)$.
24. Sederhanakan $12b\left(b-5\right)$.
25. Sederhanakan $\left(r^{2}-6s+3\right)\cdot\left(-4r\right)$.
26. Sederhanakan $4x^{3}\left(7x^{5}-2x^{2}+13\right)$.
27. Sederhanakan $-2y^{4}\left(3y^{3}+y^{2}-5y+1\right)$.
28. Sederhanakan $3a^{4}\left(9a^{3}-4a^{2}+2a-7\right)$.
29. Sederhanakan $-5b^{2}\left(6b^{4}+2b-9\right)$.
30. Sederhanakan $6x^{2}y^{3}\left(5x^{2}y-8y^{2}+3\right)$.
31. Sederhanakan $7a^{3}bc\left(2ab^{4}-5c^{2}+4b\right)$.
32. Sederhanakan $\left(8x^{2}y+5z\right)\cdot 3xy^{2}$.
33. Sederhanakan $2mn\left(4m^{2}n^{3}-m+n^{0}\right)$ (peubah berpangkat nol eksplisit tidak nol).
34. Sederhanakan $\left(4q^{3}s^{0}+3s\right)\cdot\left(-2q^{2}s\right)$ (peubah berpangkat nol eksplisit tidak nol).
35. Sederhanakan $3{,}24\left(1{,}25x^{3}-2{,}75x^{2}y\right)$.
36. Sederhanakan $-2{,}8\left(4{,}15r^{2}+1{,}6rs\right)$.
37. Sederhanakan $\frac{3}{7}x^{3}\left(14x^{2}-\frac{21}{5}x+\frac{7}{3}\right)$.
38. Sederhanakan $\frac{-5}{12}a^{2}\left(18a^{4}-9b^{2}+24\right)$.
39. Sederhanakan $3b^{4}x^{2}\left(5bx+13\right)$.
40. Sederhanakan $-2a^{3}b^{2}\left(5a^{4}b^{3}-3ab^{4}+b^{2}-2b+7\right)$.
41. Sederhanakan $0\left(12x^{3}-4x+3\right)$.

### B. Tanda plus dan minus di depan kelompok

42. Sederhanakan $+\left(7x-13\right)$.
43. Sederhanakan $+\left(3a^{2}-8a+11\right)$.
44. Sederhanakan $-\left(4x+7y\right)$.
45. Sederhanakan $-\left(12m-9n\right)$.
46. Sederhanakan $-\left(-4s^{2}-6s+7\right)$.
47. Sederhanakan $-\left(8u^{3}-5u^{2}+2u-9\right)$.
48. Sederhanakan $--\left(3r^{2}-7r+4\right)$.
49. Sederhanakan $+\left(3x^{2}y-2xy^{2}+9\right)$.
50. Sederhanakan $-\left(-4a^{3}b+2ab^{3}-11\right)$.
51. Sederhanakan $-\left(5x+3\right)-\left(-6x+7\right)$.
52. Sederhanakan $-1\left(3p^{2}+8p-4\right)$.
53. Sederhanakan $+1\left(-8p+5q-3\right)$.

### C. Dua binomial dan perluasan kisi

54. Sederhanakan $\left(x+8\right)\left(x+13\right)$.
55. Sederhanakan $\left(a+9\right)\left(a+14\right)$.
56. Sederhanakan $\left(m-8\right)\left(m-13\right)$.
57. Sederhanakan $\left(r-11\right)\left(r+6\right)$.
58. Sederhanakan $\left(t+13\right)\left(t-7\right)$.
59. Sederhanakan $\left(u-4\right)\left(u+15\right)$.
60. Sederhanakan $\left(2x+7\right)\left(x+9\right)$.
61. Sederhanakan $\left(3a-4\right)\left(5a-9\right)$.
62. Sederhanakan $\left(6y+13\right)\left(4y-7\right)$.
63. Sederhanakan $\left(9t-7\right)\left(2t+11\right)$.
64. Sederhanakan $\left(5-x\right)\left(3+x\right)$.
65. Sederhanakan $\left(8+a\right)\left(9-a\right)$.
66. Sederhanakan $\left(u+v\right)\left(4u-7v\right)$.
67. Sederhanakan $\left(3x-y\right)\left(5x+6y\right)$.
68. Sederhanakan $\left(9s+2t\right)\left(4s-7t\right)$.
69. Sederhanakan $\left(x^{2}+8\right)\left(x-7\right)$.
70. Sederhanakan $\left(y^{3}-4\right)\left(y+6\right)$.
71. Sederhanakan $\left(7x^{2}-3\right)\left(5x^{2}+9\right)$.
72. Sederhanakan $\left(5a^{2}+2b\right)\left(3ab^{2}-4a\right)$.
73. Sederhanakan $\left(3x^{3}y+7x\right)\left(2x^{2}y^{3}-6y\right)$.
74. Sederhanakan $\left(2x^{2}y^{3}-8xy^{2}\right)\left(3x^{3}y-2x^{2}y^{2}\right)$.
75. Sederhanakan $\left(\frac{3}{4}x-\frac{7}{9}\right)\left(\frac{8}{3}x+\frac{9}{7}\right)$.
76. Sederhanakan $\left(1{,}25a+0{,}8\right)\left(3{,}2a-1{,}5\right)$.
77. Sederhanakan $\left(x+2\right)\left(x^{2}+4x+7\right)$.
78. Sederhanakan $\left(y-4\right)\left(3y^{3}-y^{2}+2y-7\right)$.
79. Sederhanakan $\left(3a-8\right)\left(4a^{2}+6a+11\right)$.
80. Sederhanakan $\left(7x^{2}+3\right)\left(2x^{4}-5x^{2}+4x+1\right)$.
81. Sederhanakan $\left(x+3y\right)\left(4x^{2}-7xy+2y^{2}\right)$.
82. Sederhanakan $\left(4a+b\right)\left(3a^{2}-5a^{2}b+b+9\right)$.
83. Sederhanakan $\left(x^{2}-3x+7\right)\left(2x^{2}+x-8\right)$.
84. Sederhanakan $\left(2u^{2}-5uv+3v^{2}\right)\left(u^{2}+uv-4v^{2}\right)$.
85. Sederhanakan $\left(5ab-2a^{2}+9\right)\left(3a^{2}b-4ab^{2}-7\right)$.
86. Sederhanakan $\left(x^{4}+2x^{2}-3\right)\left(x^{3}-x+1\right)$.
87. Sederhanakan $\left(k-5\right)\left(k+5\right)$.
88. Sederhanakan $\left(x^{3}+4x+1\right)\left(x^{2}+2\right)$.
89. Sederhanakan $\left(8a^{2}+2\right)\left(3a^{5}-4a^{3}-2a+7\right)$.

### D. Lebih dari dua faktor, kuadrat dan kubik

90. Sederhanakan $7\left(x-8\right)\left(x-2\right)$.
91. Sederhanakan $-4\left(a+3\right)\left(a-9\right)$.
92. Sederhanakan $a\left(a-7\right)\left(a+12\right)$.
93. Sederhanakan $x\left(x+8\right)\left(x-6\right)$.
94. Sederhanakan $-3x^{2}\left(x+11\right)\left(x+4\right)$.
95. Sederhanakan $y^{4}\left(y-5\right)\left(y-9\right)$.
96. Sederhanakan $6a^{3}\left(a+8\right)\left(a-7\right)$.
97. Sederhanakan $-7y^{5}\left(y+4\right)\left(y+11\right)$.
98. Sederhanakan $a^{2}b^{3}\left(a^{3}-5b\right)\left(2a+b^{4}\right)$.
99. Sederhanakan $-4x^{3}y^{2}\left(3x^{2}y-7\right)\left(5xy+2\right)$.
100. Sederhanakan $\left(x-7\right)^{2}$.
101. Sederhanakan $\left(x+11\right)^{2}$.
102. Sederhanakan $\left(a-12\right)^{2}$.
103. Sederhanakan $\left(a+8\right)^{2}$.
104. Sederhanakan $-\left(4x-7\right)^{2}$.
105. Sederhanakan $-\left(5t+9\right)^{2}$.
106. Sederhanakan $\left(-\left(2r-5\right)\right)^{2}$.
107. Sederhanakan $\left(3x^{2}-2y\right)^{2}$.
108. Sederhanakan $\left(x-4\right)^{3}$.
109. Sederhanakan $\left(2t+3\right)^{3}$.
110. Sederhanakan $\left(x^{2}+2x-5\right)^{2}$.
111. Sederhanakan $\left(a+3b\right)\left(a-2b\right)\left(2a+5b\right)$.
112. Sederhanakan $\left(x+2\right)\left(x-5\right)\left(x+7\right)$.
113. Sederhanakan $-2\left(x+3\right)^{2}\left(x-1\right)$.

### E. Campuran tambah/kurang dan terjemahan perintah

114. Sederhanakan $8x^{2}-3x+7+5x^{2}-9x+2$.
115. Sederhanakan $-4x^{3}-5x^{2}+9x-5+8x^{3}+4x^{2}-12x-6$.
116. Sederhanakan $-6x-9xy+5y^{2}+-3x+2xy-8y^{2}$.
117. Sederhanakan $7a^{2}-5a+4-9a^{2}+7a-3$.
118. Sederhanakan $8x^{2}-6x-11+x^{2}-7x+5$.
119. Sederhanakan $7x^{3}-4x^{2}+13+2x^{3}-6$.
120. Sederhanakan $5a^{2}b-4ab+7ab^{2}+3ab^{2}-6ab$.
121. Sederhanakan $9x^{2}-2x+4x^{2}-8x-3+7x^{2}-5x+9$.
122. Sederhanakan $7a^{3}-4a-31+3a^{3}-6a^{2}+5a-9a+2a^{3}+12$.
123. Sederhanakan $5xy-18-\left(8xy+7\right)$.
124. Sederhanakan $4\left(x-5\right)+9\left(x+3\right)$.
125. Sederhanakan $3\left(x+7\right)\left(x-5\right)-\left(2x^{2}-9x+4\right)$.
126. Sederhanakan $r^{2}-4-\left(r^{2}-4\right)$.
127. Sederhanakan $-\left(3u-8\right)\left(2u+7\right)+4u$.
128. Tambahkan $7x-15$ kepada $12x+3$.
129. Tambahkan $4y^2-7y+6$ kepada $-10y^2+8y-9$.
130. Tambahkan negatif tiga kali $(x^2-8)$ kepada enam kali $(x^2+2x-5)$.
131. Tambahkan lima kali $(7x-3)$ kepada empat kali $(2x+9)$.
132. Tambahkan enam kali $-4x+7$ kepada delapan kali $3x-5$.
133. Tambahkan negatif lima kali $(8x-3)$ kepada negatif tiga kali $(-6x+4)$.
134. Kurangkan $8x^2-7x+3$ dari $5x^2+4x-11$.
135. Kurangkan $a^2-25$ dari ekspresi itu sendiri.
136. Kurangkan dua kali $(a+7)$ dari $(a-2)(3a+4)$.

### F. Review, derajat, domain dan penalaran

137. Sederhanakan $\left(\dfrac{24r^3s^7}{8rs^2}\right)^3$, $r,s\ne0$.
138. Nyatakan $7.420.000$ dalam notasi ilmiah.
139. Berapa banyak kelompok $6a^2x^3$ di dalam $-30a^5x^7$ secara aljabar, jika $a,x\ne0$?
140. Tentukan derajat total dan koefisien $7xy^4-3x^6y+8x^2y^3$.
141. Tanpa ekspansi, tentukan derajat dan koefisien utama $(7x^8-3x+4)(-2x^5+9)$.
142. Apakah derajat $P+Q$ selalu $\deg P+\deg Q$? Berikan alasan dan noncontoh.
143. Apakah FOIL empat produk lengkap untuk $(a+b+c)(d+e)$?
144. Jelaskan mengapa $-(x-8)^2$ tidak sama dengan $(-(x-8))^2$.
145. Tentukan derajat total $(3a^4b^2-2a^3b^3)(5a^2b^7-3)$ tanpa ekspansi.
146. Jika $(P Q)=0$ sebagai polinomial formal dengan koefisien real, buktikan salah satu faktor harus nol.
147. Buktikan mengapa dua titik evaluasi sama tidak membuktikan identitas polinomial.
148. Tentukan koefisien $x^3$ pada $(4x^3-2x^2+5)(2x^2+7x-3)$ tanpa ekspansi lengkap.
149. Tentukan luas persegi panjang dengan panjang $3x+5$ dan lebar $x+7$ meter, $x\ge0$.
150. Jika $s\ne0$, sederhanakan $(5r^2s^0)(-3rs+4s^2)$; apakah syarat hilang?
151. Sederhanakan $4\left(8x-3\right)-3\left(5x+7\right)+2x-9$.

## 10. Pembahasan latihan
Periksa setiap pasangan suku dan koefisien, bukan hanya bentuk akhir. Jika bentuk sementara sudah sama dengan hasil terurut, jawaban langsung menunjukkan produk tereduksi. Pada pengelompokan, tiap bagian variabel diikuti daftar koefisien dan jumlahnya.

### A. Monomial, koefisien bertanda dan distribusi satu faktor

1. Hasil $-77x^{4}y^{7}$.
2. Hasil $-26a^{7}b^{2}c$.
3. Hasil $-\frac{3}{10}r^{6}s^{6}$.
4. Hasil $12x+156$.
5. Hasil $7y+84$.
6. Hasil $5r-70$.
7. Hasil $33x-21$.
8. Hasil $36m+44$.
9. Hasil $54t-117$.
10. Hasil $-11a-44$.
11. Hasil $-7b-84$.
12. Hasil $-8x+24$.
13. Hasil $-3k+39$.
14. Hasil $-63a-18$.
15. Hasil $-66y+42$.
16. Produk terdistribusi: $108-48x$. Hasil $-48x+108$.
17. Hasil $x^{2}+13x$.
18. Hasil $y^{2}-12y$.
19. Hasil $m^{2}-9m$.
20. Hasil $k^{2}+17k$.
21. Hasil $-14m^{2}+77m$.
22. Hasil $30x^{2}-54x$.
23. Hasil $-12a^{2}-21a$.
24. Hasil $12b^{2}-60b$.
25. Hasil $-4r^{3}+24rs-12r$.
26. Hasil $28x^{8}-8x^{5}+52x^{3}$.
27. Hasil $-6y^{7}-2y^{6}+10y^{5}-2y^{4}$.
28. Hasil $27a^{7}-12a^{6}+6a^{5}-21a^{4}$.
29. Hasil $-30b^{6}-10b^{3}+45b^{2}$.
30. Hasil $30x^{4}y^{4}-48x^{2}y^{5}+18x^{2}y^{3}$.
31. Hasil $14a^{4}b^{5}c-35a^{3}bc^{3}+28a^{3}b^{2}c$.
32. Hasil $24x^{3}y^{3}+15xy^{2}z$.
33. Hasil $8m^{3}n^{4}-2m^{2}n+2mn$. Syarat peubah berpangkat nol eksplisit tetap berlaku.
34. Hasil $-8q^{5}s-6q^{2}s^{2}$. Syarat peubah berpangkat nol eksplisit tetap berlaku.
35. Hasil $\frac{81}{20}x^{3}-\frac{891}{100}x^{2}y$.
36. Hasil $-\frac{581}{50}r^{2}-\frac{112}{25}rs$.
37. Hasil $6x^{5}-\frac{9}{5}x^{4}+x^{3}$.
38. Hasil $-\frac{15}{2}a^{6}+\frac{15}{4}a^{2}b^{2}-10a^{2}$.
39. Hasil $15b^{5}x^{3}+39b^{4}x^{2}$.
40. Hasil $-10a^{7}b^{5}+6a^{4}b^{6}-2a^{3}b^{4}+4a^{3}b^{3}-14a^{3}b^{2}$.
41. Hasil $0$.

### B. Tanda plus dan minus di depan kelompok

42. Hasil $7x-13$.
43. Hasil $3a^{2}-8a+11$.
44. Hasil $-4x-7y$.
45. Hasil $-12m+9n$.
46. Hasil $4s^{2}+6s-7$.
47. Hasil $-8u^{3}+5u^{2}-2u+9$.
48. Hasil $3r^{2}-7r+4$.
49. Hasil $3x^{2}y-2xy^{2}+9$.
50. Hasil $4a^{3}b-2ab^{3}+11$.
51. Produk terdistribusi: $-5x-3+6x-7$. Kelompok koefisien: $x: -5+6=1;\quad 1: -3-7=-10$. Hasil $x-10$.
52. Hasil $-3p^{2}-8p+4$.
53. Hasil $-8p+5q-3$.

### C. Dua binomial dan perluasan kisi

54. Produk terdistribusi: $x^{2}+13x+8x+104$. Kelompok koefisien: $x: 13+8=21$. Hasil $x^{2}+21x+104$.
55. Produk terdistribusi: $a^{2}+14a+9a+126$. Kelompok koefisien: $a: 14+9=23$. Hasil $a^{2}+23a+126$.
56. Produk terdistribusi: $m^{2}-13m-8m+104$. Kelompok koefisien: $m: -13-8=-21$. Hasil $m^{2}-21m+104$.
57. Produk terdistribusi: $r^{2}+6r-11r-66$. Kelompok koefisien: $r: 6-11=-5$. Hasil $r^{2}-5r-66$.
58. Produk terdistribusi: $t^{2}-7t+13t-91$. Kelompok koefisien: $t: -7+13=6$. Hasil $t^{2}+6t-91$.
59. Produk terdistribusi: $u^{2}+15u-4u-60$. Kelompok koefisien: $u: 15-4=11$. Hasil $u^{2}+11u-60$.
60. Produk terdistribusi: $2x^{2}+18x+7x+63$. Kelompok koefisien: $x: 18+7=25$. Hasil $2x^{2}+25x+63$.
61. Produk terdistribusi: $15a^{2}-27a-20a+36$. Kelompok koefisien: $a: -27-20=-47$. Hasil $15a^{2}-47a+36$.
62. Produk terdistribusi: $24y^{2}-42y+52y-91$. Kelompok koefisien: $y: -42+52=10$. Hasil $24y^{2}+10y-91$.
63. Produk terdistribusi: $18t^{2}+99t-14t-77$. Kelompok koefisien: $t: 99-14=85$. Hasil $18t^{2}+85t-77$.
64. Produk terdistribusi: $15+5x-3x-x^{2}$. Kelompok koefisien: $x: 5-3=2$. Hasil $-x^{2}+2x+15$.
65. Produk terdistribusi: $72-8a+9a-a^{2}$. Kelompok koefisien: $a: -8+9=1$. Hasil $-a^{2}+a+72$.
66. Produk terdistribusi: $4u^{2}-7uv+4uv-7v^{2}$. Kelompok koefisien: $uv: -7+4=-3$. Hasil $4u^{2}-3uv-7v^{2}$.
67. Produk terdistribusi: $15x^{2}+18xy-5xy-6y^{2}$. Kelompok koefisien: $xy: 18-5=13$. Hasil $15x^{2}+13xy-6y^{2}$.
68. Produk terdistribusi: $36s^{2}-63st+8st-14t^{2}$. Kelompok koefisien: $st: -63+8=-55$. Hasil $36s^{2}-55st-14t^{2}$.
69. Hasil $x^{3}-7x^{2}+8x-56$.
70. Hasil $y^{4}+6y^{3}-4y-24$.
71. Produk terdistribusi: $35x^{4}+63x^{2}-15x^{2}-27$. Kelompok koefisien: $x^{2}: 63-15=48$. Hasil $35x^{4}+48x^{2}-27$.
72. Produk terdistribusi: $15a^{3}b^{2}-20a^{3}+6ab^{3}-8ab$. Hasil $15a^{3}b^{2}+6ab^{3}-20a^{3}-8ab$.
73. Produk terdistribusi: $6x^{5}y^{4}-18x^{3}y^{2}+14x^{3}y^{3}-42xy$. Hasil $6x^{5}y^{4}+14x^{3}y^{3}-18x^{3}y^{2}-42xy$.
74. Hasil $6x^{5}y^{4}-4x^{4}y^{5}-24x^{4}y^{3}+16x^{3}y^{4}$.
75. Produk terdistribusi: $2x^{2}+\frac{27}{28}x-\frac{56}{27}x-1$. Kelompok koefisien: $x: \frac{27}{28}-\frac{56}{27}=- \frac{839}{756}$. Hasil $2x^{2}-\frac{839}{756}x-1$.
76. Produk terdistribusi: $4a^{2}-\frac{15}{8}a+\frac{64}{25}a-\frac{6}{5}$. Kelompok koefisien: $a: -\frac{15}{8}+\frac{64}{25}=\frac{137}{200}$. Hasil $4a^{2}+\frac{137}{200}a-\frac{6}{5}$.
77. Produk terdistribusi: $x^{3}+4x^{2}+7x+2x^{2}+8x+14$. Kelompok koefisien: $x^{2}: 4+2=6;\quad x: 7+8=15$. Hasil $x^{3}+6x^{2}+15x+14$.
78. Produk terdistribusi: $3y^{4}-y^{3}+2y^{2}-7y-12y^{3}+4y^{2}-8y+28$. Kelompok koefisien: $y^{3}: -1-12=-13;\quad y^{2}: 2+4=6;\quad y: -7-8=-15$. Hasil $3y^{4}-13y^{3}+6y^{2}-15y+28$.
79. Produk terdistribusi: $12a^{3}+18a^{2}+33a-32a^{2}-48a-88$. Kelompok koefisien: $a^{2}: 18-32=-14;\quad a: 33-48=-15$. Hasil $12a^{3}-14a^{2}-15a-88$.
80. Produk terdistribusi: $14x^{6}-35x^{4}+28x^{3}+7x^{2}+6x^{4}-15x^{2}+12x+3$. Kelompok koefisien: $x^{4}: -35+6=-29;\quad x^{2}: 7-15=-8$. Hasil $14x^{6}-29x^{4}+28x^{3}-8x^{2}+12x+3$.
81. Produk terdistribusi: $4x^{3}-7x^{2}y+2xy^{2}+12x^{2}y-21xy^{2}+6y^{3}$. Kelompok koefisien: $x^{2}y: -7+12=5;\quad xy^{2}: 2-21=-19$. Hasil $4x^{3}+5x^{2}y-19xy^{2}+6y^{3}$.
82. Produk terdistribusi: $12a^{3}-20a^{3}b+4ab+36a+3a^{2}b-5a^{2}b^{2}+b^{2}+9b$. Hasil $-20a^{3}b-5a^{2}b^{2}+12a^{3}+3a^{2}b+4ab+b^{2}+36a+9b$.
83. Produk terdistribusi: $2x^{4}+x^{3}-8x^{2}-6x^{3}-3x^{2}+24x+14x^{2}+7x-56$. Kelompok koefisien: $x^{3}: 1-6=-5;\quad x^{2}: -8-3+14=3;\quad x: 24+7=31$. Hasil $2x^{4}-5x^{3}+3x^{2}+31x-56$.
84. Produk terdistribusi: $2u^{4}+2u^{3}v-8u^{2}v^{2}-5u^{3}v-5u^{2}v^{2}+20uv^{3}+3u^{2}v^{2}+3uv^{3}-12v^{4}$. Kelompok koefisien: $u^{3}v: 2-5=-3;\quad u^{2}v^{2}: -8-5+3=-10;\quad uv^{3}: 20+3=23$. Hasil $2u^{4}-3u^{3}v-10u^{2}v^{2}+23uv^{3}-12v^{4}$.
85. Produk terdistribusi: $15a^{3}b^{2}-20a^{2}b^{3}-35ab-6a^{4}b+8a^{3}b^{2}+14a^{2}+27a^{2}b-36ab^{2}-63$. Kelompok koefisien: $a^{3}b^{2}: 15+8=23$. Hasil $-6a^{4}b+23a^{3}b^{2}-20a^{2}b^{3}+27a^{2}b-36ab^{2}+14a^{2}-35ab-63$.
86. Produk terdistribusi: $x^{7}-x^{5}+x^{4}+2x^{5}-2x^{3}+2x^{2}-3x^{3}+3x-3$. Kelompok koefisien: $x^{5}: -1+2=1;\quad x^{3}: -2-3=-5$. Hasil $x^{7}+x^{5}+x^{4}-5x^{3}+2x^{2}+3x-3$.
87. Produk terdistribusi: $k^{2}+5k-5k-25$. Kelompok koefisien: $k: 5-5=0$. Hasil $k^{2}-25$.
88. Produk terdistribusi: $x^{5}+2x^{3}+4x^{3}+8x+x^{2}+2$. Kelompok koefisien: $x^{3}: 2+4=6$. Hasil $x^{5}+6x^{3}+x^{2}+8x+2$.
89. Produk terdistribusi: $24a^{7}-32a^{5}-16a^{3}+56a^{2}+6a^{5}-8a^{3}-4a+14$. Kelompok koefisien: $a^{5}: -32+6=-26;\quad a^{3}: -16-8=-24$. Hasil $24a^{7}-26a^{5}-24a^{3}+56a^{2}-4a+14$.

### D. Lebih dari dua faktor, kuadrat dan kubik

90. Produk terdistribusi: $7x^{2}-14x-56x+112$. Kelompok koefisien: $x: -14-56=-70$. Hasil $7x^{2}-70x+112$.
91. Produk terdistribusi: $-4a^{2}+36a-12a+108$. Kelompok koefisien: $a: 36-12=24$. Hasil $-4a^{2}+24a+108$.
92. Produk terdistribusi: $a^{3}+12a^{2}-7a^{2}-84a$. Kelompok koefisien: $a^{2}: 12-7=5$. Hasil $a^{3}+5a^{2}-84a$.
93. Produk terdistribusi: $x^{3}-6x^{2}+8x^{2}-48x$. Kelompok koefisien: $x^{2}: -6+8=2$. Hasil $x^{3}+2x^{2}-48x$.
94. Produk terdistribusi: $-3x^{4}-12x^{3}-33x^{3}-132x^{2}$. Kelompok koefisien: $x^{3}: -12-33=-45$. Hasil $-3x^{4}-45x^{3}-132x^{2}$.
95. Produk terdistribusi: $y^{6}-9y^{5}-5y^{5}+45y^{4}$. Kelompok koefisien: $y^{5}: -9-5=-14$. Hasil $y^{6}-14y^{5}+45y^{4}$.
96. Produk terdistribusi: $6a^{5}-42a^{4}+48a^{4}-336a^{3}$. Kelompok koefisien: $a^{4}: -42+48=6$. Hasil $6a^{5}+6a^{4}-336a^{3}$.
97. Produk terdistribusi: $-7y^{7}-77y^{6}-28y^{6}-308y^{5}$. Kelompok koefisien: $y^{6}: -77-28=-105$. Hasil $-7y^{7}-105y^{6}-308y^{5}$.
98. Produk terdistribusi: $2a^{6}b^{3}+a^{5}b^{7}-10a^{3}b^{4}-5a^{2}b^{8}$. Hasil $a^{5}b^{7}-5a^{2}b^{8}+2a^{6}b^{3}-10a^{3}b^{4}$.
99. Hasil $-60x^{6}y^{4}-24x^{5}y^{3}+140x^{4}y^{3}+56x^{3}y^{2}$.
100. Produk terdistribusi: $x^{2}-7x-7x+49$. Kelompok koefisien: $x: -7-7=-14$. Hasil $x^{2}-14x+49$.
101. Produk terdistribusi: $x^{2}+11x+11x+121$. Kelompok koefisien: $x: 11+11=22$. Hasil $x^{2}+22x+121$.
102. Produk terdistribusi: $a^{2}-12a-12a+144$. Kelompok koefisien: $a: -12-12=-24$. Hasil $a^{2}-24a+144$.
103. Produk terdistribusi: $a^{2}+8a+8a+64$. Kelompok koefisien: $a: 8+8=16$. Hasil $a^{2}+16a+64$.
104. Produk terdistribusi: $-16x^{2}+28x+28x-49$. Kelompok koefisien: $x: 28+28=56$. Hasil $-16x^{2}+56x-49$.
105. Produk terdistribusi: $-25t^{2}-45t-45t-81$. Kelompok koefisien: $t: -45-45=-90$. Hasil $-25t^{2}-90t-81$.
106. Produk terdistribusi: $4r^{2}-10r-10r+25$. Kelompok koefisien: $r: -10-10=-20$. Hasil $4r^{2}-20r+25$.
107. Produk terdistribusi: $9x^{4}-6x^{2}y-6x^{2}y+4y^{2}$. Kelompok koefisien: $x^{2}y: -6-6=-12$. Hasil $9x^{4}-12x^{2}y+4y^{2}$.
108. Produk terdistribusi: $x^{3}-4x^{2}-4x^{2}+16x-4x^{2}+16x+16x-64$. Kelompok koefisien: $x^{2}: -4-4-4=-12;\quad x: 16+16+16=48$. Hasil $x^{3}-12x^{2}+48x-64$.
109. Produk terdistribusi: $8t^{3}+12t^{2}+12t^{2}+18t+12t^{2}+18t+18t+27$. Kelompok koefisien: $t^{2}: 12+12+12=36;\quad t: 18+18+18=54$. Hasil $8t^{3}+36t^{2}+54t+27$.
110. Produk terdistribusi: $x^{4}+2x^{3}-5x^{2}+2x^{3}+4x^{2}-10x-5x^{2}-10x+25$. Kelompok koefisien: $x^{3}: 2+2=4;\quad x^{2}: -5+4-5=-6;\quad x: -10-10=-20$. Hasil $x^{4}+4x^{3}-6x^{2}-20x+25$.
111. Produk terdistribusi: $2a^{3}+5a^{2}b-4a^{2}b-10ab^{2}+6a^{2}b+15ab^{2}-12ab^{2}-30b^{3}$. Kelompok koefisien: $a^{2}b: 5-4+6=7;\quad ab^{2}: -10+15-12=-7$. Hasil $2a^{3}+7a^{2}b-7ab^{2}-30b^{3}$.
112. Produk terdistribusi: $x^{3}+7x^{2}-5x^{2}-35x+2x^{2}+14x-10x-70$. Kelompok koefisien: $x^{2}: 7-5+2=4;\quad x: -35+14-10=-31$. Hasil $x^{3}+4x^{2}-31x-70$.
113. Produk terdistribusi: $-2x^{3}+2x^{2}-6x^{2}+6x-6x^{2}+6x-18x+18$. Kelompok koefisien: $x^{2}: 2-6-6=-10;\quad x: 6+6-18=-6$. Hasil $-2x^{3}-10x^{2}-6x+18$.

### E. Campuran tambah/kurang dan terjemahan perintah

114. Produk terdistribusi: $8x^{2}-3x+7+5x^{2}-9x+2$. Kelompok koefisien: $x^{2}: 8+5=13;\quad x: -3-9=-12;\quad 1: 7+2=9$. Hasil $13x^{2}-12x+9$.
115. Produk terdistribusi: $-4x^{3}-5x^{2}+9x-5+8x^{3}+4x^{2}-12x-6$. Kelompok koefisien: $x^{3}: -4+8=4;\quad x^{2}: -5+4=-1;\quad x: 9-12=-3;\quad 1: -5-6=-11$. Hasil $4x^{3}-x^{2}-3x-11$.
116. Produk terdistribusi: $-6x-9xy+5y^{2}-3x+2xy-8y^{2}$. Kelompok koefisien: $xy: -9+2=-7;\quad y^{2}: 5-8=-3;\quad x: -6-3=-9$. Hasil $-7xy-3y^{2}-9x$.
117. Produk terdistribusi: $7a^{2}-5a+4-9a^{2}+7a-3$. Kelompok koefisien: $a^{2}: 7-9=-2;\quad a: -5+7=2;\quad 1: 4-3=1$. Hasil $-2a^{2}+2a+1$.
118. Produk terdistribusi: $8x^{2}-6x-11+x^{2}-7x+5$. Kelompok koefisien: $x^{2}: 8+1=9;\quad x: -6-7=-13;\quad 1: -11+5=-6$. Hasil $9x^{2}-13x-6$.
119. Produk terdistribusi: $7x^{3}-4x^{2}+13+2x^{3}-6$. Kelompok koefisien: $x^{3}: 7+2=9;\quad 1: 13-6=7$. Hasil $9x^{3}-4x^{2}+7$.
120. Produk terdistribusi: $5a^{2}b-4ab+7ab^{2}+3ab^{2}-6ab$. Kelompok koefisien: $ab^{2}: 7+3=10;\quad ab: -4-6=-10$. Hasil $5a^{2}b+10ab^{2}-10ab$.
121. Produk terdistribusi: $9x^{2}-2x+4x^{2}-8x-3+7x^{2}-5x+9$. Kelompok koefisien: $x^{2}: 9+4+7=20;\quad x: -2-8-5=-15;\quad 1: -3+9=6$. Hasil $20x^{2}-15x+6$.
122. Produk terdistribusi: $7a^{3}-4a-31+3a^{3}-6a^{2}+5a-9a+2a^{3}+12$. Kelompok koefisien: $a^{3}: 7+3+2=12;\quad a: -4+5-9=-8;\quad 1: -31+12=-19$. Hasil $12a^{3}-6a^{2}-8a-19$.
123. Produk terdistribusi: $5xy-18-8xy-7$. Kelompok koefisien: $xy: 5-8=-3;\quad 1: -18-7=-25$. Hasil $-3xy-25$.
124. Produk terdistribusi: $4x-20+9x+27$. Kelompok koefisien: $x: 4+9=13;\quad 1: -20+27=7$. Hasil $13x+7$.
125. Produk terdistribusi: $3x^{2}-15x+21x-105-2x^{2}+9x-4$. Kelompok koefisien: $x^{2}: 3-2=1;\quad x: -15+21+9=15;\quad 1: -105-4=-109$. Hasil $x^{2}+15x-109$.
126. Produk terdistribusi: $r^{2}-4-r^{2}+4$. Kelompok koefisien: $r^{2}: 1-1=0;\quad 1: -4+4=0$. Hasil $0$.
127. Produk terdistribusi: $-6u^{2}-21u+16u+56+4u$. Kelompok koefisien: $u: -21+16+4=-1$. Hasil $-6u^{2}-u+56$.
128. Bentuk yang diminta $12x+3+7x-15$. Produk terdistribusi: $12x+3+7x-15$. Kelompok koefisien: $x: 12+7=19;\quad 1: 3-15=-12$. Hasil $19x-12$.
129. Bentuk yang diminta $-10y^{2}+8y-9+4y^{2}-7y+6$. Produk terdistribusi: $-10y^{2}+8y-9+4y^{2}-7y+6$. Kelompok koefisien: $y^{2}: -10+4=-6;\quad y: 8-7=1;\quad 1: -9+6=-3$. Hasil $-6y^{2}+y-3$.
130. Bentuk yang diminta $6\left(x^{2}+2x-5\right)-3\left(x^{2}-8\right)$. Produk terdistribusi: $6x^{2}+12x-30-3x^{2}+24$. Kelompok koefisien: $x^{2}: 6-3=3;\quad 1: -30+24=-6$. Hasil $3x^{2}+12x-6$.
131. Bentuk yang diminta $4\left(2x+9\right)+5\left(7x-3\right)$. Produk terdistribusi: $8x+36+35x-15$. Kelompok koefisien: $x: 8+35=43;\quad 1: 36-15=21$. Hasil $43x+21$.
132. Bentuk yang diminta $8\left(3x-5\right)+6\left(-4x+7\right)$. Produk terdistribusi: $24x-40-24x+42$. Kelompok koefisien: $x: 24-24=0;\quad 1: -40+42=2$. Hasil $2$.
133. Bentuk yang diminta $-3\left(-6x+4\right)-5\left(8x-3\right)$. Produk terdistribusi: $18x-12-40x+15$. Kelompok koefisien: $x: 18-40=-22;\quad 1: -12+15=3$. Hasil $-22x+3$.
134. Bentuk yang diminta $5x^{2}+4x-11-\left(8x^{2}-7x+3\right)$. Produk terdistribusi: $5x^{2}+4x-11-8x^{2}+7x-3$. Kelompok koefisien: $x^{2}: 5-8=-3;\quad x: 4+7=11;\quad 1: -11-3=-14$. Hasil $-3x^{2}+11x-14$.
135. Bentuk yang diminta $a^{2}-25-\left(a^{2}-25\right)$. Produk terdistribusi: $a^{2}-25-a^{2}+25$. Kelompok koefisien: $a^{2}: 1-1=0;\quad 1: -25+25=0$. Hasil $0$.
136. Bentuk yang diminta $\left(a-2\right)\left(3a+4\right)-2\left(a+7\right)$. Produk terdistribusi: $3a^{2}+4a-6a-8-2a-14$. Kelompok koefisien: $a: 4-6-2=-4;\quad 1: -8-14=-22$. Hasil $3a^{2}-4a-22$.

### F. Review, derajat, domain dan penalaran

137. Pembagian memberi $3r^2s^5$, kemudian kubik: $27r^6s^{15}$, dengan syarat asal.
138. $7{,}42\times10^6$.
139. Rasio $-30a^5x^7/(6a^2x^3)=-5a^3x^4$. Ini koefisien relatif aljabar, bukan banyak objek fisik.
140. Derajat suku berturut-turut 5, 7, 5, maksimum 7; koefisien 7, -3, 8.
141. Derajat $8+5=13$, koefisien utama $7(-2)=-14$.
142. Tidak; contoh $P=x^2$, $Q=-x^2+4$; jumlah 4 berderajat 0, bukan 4. Teorema penjumlahan memberi batas maksimum, bukan jumlah.
143. Tidak; distribusi menghasilkan enam: $ad+ae+bd+be+cd+ce$.
144. Kiri negatif dari kuadrat, kanan kuadrat dari negatif. Misalnya $x=0$, kiri -64, kanan 64.
145. Derajat faktor 6 dan 9; produk berderajat 15. Suku derajat tertinggi tidak semuanya dapat batal menurut teorema.
146. Andaikan kedua faktor tak nol. Teorema derajat memberi suku tertinggi tak nol pada hasil kali, kontradiksi.
147. Ambil $P=0$, $Q=x(x-1)$. Keduanya sama pada 0 dan 1 namun hasil Q pada 2 adalah 2.
148. Pasangan (3,0) dan (2,1); koefisien $4(-3)+(-2)7=-26$.
149. $(3x+5)(x+7)=3x^2+26x+35$ meter persegi, domain model $x\ge0$.
150. $-15r^3s+20r^2s^2$ untuk $s\ne0$. Bentuk hasil punya perluasan polinomial tetapi domain asal tetap.
151. Produk terdistribusi: $32x-12-15x-21+2x-9$. Kelompok koefisien: $x: 32-15+2=19;\quad 1: -12-21-9=-42$. Hasil $19x-42$.

## 11. Evaluasi penguasaan tanpa kunci

Kerjakan satu kali tanpa catatan, kemudian periksa kembali cara menghitung. Nilai setiap soal 2 poin: satu atas hasil yang benar, satu atas langkah, alasan atau syarat domain yang benar. Total 40 poin. Target penguasaan 34/40 serta semua soal tanda, domain dan bukti derajat benar. Untuk kesalahan jenis tertentu, ulangi kelompok latihan yang bersesuaian.

1. Hitung $(-9a^3b^5)(6a^4b^2c)$. Jelaskan bagaimana koefisien dan pangkat berubah.
2. Hitung $\left(\frac{7}{12}x^4y\right)(-\frac{18}{35}x^2y^6)$.
3. Sederhanakan $(3y^2-8y+4)(-7y^3)$.
4. Hitung $2{,}75(3{,}4u^2-1{,}2uv)$ dengan koefisien eksak.
5. Sederhanakan $-(-8r^4+3r^2-7r+11)$.
6. Sederhanakan $(5a^2b^0+7b)(-2a^3b)$ untuk $b\ne0$. Pertahankan domain.
7. Tuliskan keempat hasil kali FOIL dari $(4x+3)(7x-5)$ dan gabungkan suku sejenis.
8. Sederhanakan $(3x-4y)(5x+9y)$; mana dua hasil kali sejenis?
9. Gunakan kisi untuk $(2t^2-7t+6)(3t-4)$.
10. Gunakan kisi untuk $(x^2-4xy+2y^2)(3x^2+2xy-5y^2)$.
11. Sederhanakan $-3a^2b(a+2b)(4a-5b)$.
12. Ekspansikan $-(3u^2-2v)^2$ dan bedakan dari $(-(3u^2-2v))^2$.
13. Ekspansikan $(2q-5)^3$ menggunakan distribusi bertahap, bukan rumus yang belum dibahas.
14. Tentukan koefisien $x^4$ pada $(3x^4-7x^3+2x^2+5)(x^3-2x^2+4x-6)$ tanpa menghitung semua suku.
15. Tanpa ekspansi, tentukan derajat dan koefisien utama $(9x^{12}+3x-5)(-4x^7+2x^4-1)$ dan derajat total $(3a^2b^5-2ab^6)(4a^4b^2+7)$.
16. Buktikan aturan derajat hasil kali polinomial satu peubah yang tak nol. Jelaskan mengapa syarat tak nol diperlukan.
17. Kurangkan $7x^2-9x+4$ dari $-2x^2+8x-11$.
18. Tambahkan negatif empat kali $(3m^2-5m+1)$ kepada enam kali $(m^2+2m-7)$.
19. Suatu persegi panjang mempunyai panjang $4x+2$ dan lebar $3x+5$ meter dengan $x\ge0$. Tentukan luas tereduksi dan jelaskan derajat totalnya.
20. Seseorang memakai hanya dua hasil kali pada $(x+3)(x-5)$ dan mengklaim $x^2-15$. Temukan nilai yang menolak klaim, lalu buktikan ekspansi yang benar dengan distribusi.

**Gerbang penguasaan:** sebelum maju, kamu harus mampu menerangkan dalam kalimat sendiri mengapa FOIL hanya cukup untuk dua binomial, mengapa kuadrat binomial memiliki produk silang, mengapa derajat produk tak nol bertambah, dan mengapa pemeriksaan pada sejumlah titik tidak menggantikan pembuktian. Jika hasil belum memenuhi target, ulangi §2–§8 dan latihan. Lanjut ke Bab 3.1 C untuk identitas binomial khusus.

**Audit installment** — R2 §4.6 hlm. 227–239 (PDF 235–247, sebelum §4.7). Seluruh tipe konsep dan soal diperiksa: perkalian monomial (bilangan positif/negatif, pecahan/desimal, kiri/kanan, pangkat tinggi, beberapa huruf dan eksponen nol), distribusi plus/minus implisit dan eksplisit, pembuktian distribusi dua faktor dari hukum dasar dan contoh kelompok salinan, FOIL, dua binomial dengan tanda dan beberapa peubah, binomial dengan pangkat tidak berurutan, monomial dan dua binomial, binomial × trinomial/polinomial lebih panjang, kuadrat bertanda di luar/dalam serta pangkat tiga berulang, penjumlahan/pengurangan beberapa kelompok, perintah verbal tambah/kurang dengan faktor bertanda, dan semua lima review (hasil bagi dipangkatkan, notasi ilmiah, koefisien relatif, derajat/koefisien, penyederhanaan campuran).

Teorema derajat total/satu peubah, koefisien utama, kisi dan formula koefisien serta batas uji substitusi adalah perluasan orisinal. 151 latihan dengan pembahasan, 20 evaluasi, 139 rekonsiliasi simbolik eksak (pengumpul koefisien rasional independen dibanding SymPy) dengan 417 pembandingan substitusi numerik terdefinisi serta review manual. R2 §§4.7–4.8 dan baca ulang penuh §§4.2–4.3 masih menyusul.

**Kredit:** R2 Ellis–Burzynski, halaman 227–239, H6/H15/H16 serta H25 untuk terminologi dan asal kata. [Register referensi](../../REFERENCES.md) · [Peta bukti cakupan](COVERAGE.md).
