# Bab 3.3 B — Perkalian dan pembagian radikal, konjugat dan rasionalisasi

> **Sumber utama:** Ellis–Burzynski (R2), *Elementary Algebra*, §§9.4–9.5 hlm. 677–691 (PDF 685–699, sampai sebelum §9.6), jawaban terkait hlm. 717–721 (PDF 725–729). Hlm. 679, 683, 690–691 diperiksa visual termasuk gambar distributivitas yang tidak terambil sebagai teks dan grafik review. R1 Serge Lang, *Basic Mathematics*, Bab 3 §2 hlm. 67–70 (PDF 83–86), contoh rasionalisasi pembilang/penyebut dan latihan, melengkapi 3.3 A. R1 seksi ini belum ditutup hingga bentuk umum produk/invers a+b√d, seluruh variasi rasionalisasi latihan, dan persamaan akar dituntaskan. H6, H26, H28, H34 memberikan kredit bahasa. Penjelasan, latihan, diagram dan evaluasi berikut orisinal.

## 1. Perkalian dan pembagian sebagai pengembangan sifat akar

Pada Bab 3.3 A telah terbukti, untuk $a,b\ge0$,

```math
\sqrt a\sqrt b=\sqrt{ab};
```

dan untuk $a\ge0,b>0$,

```math
\frac{\sqrt a}{\sqrt b}=\sqrt{\frac ab}.
```

Sekarang kita memanfaatkan **dua arah** persamaan itu. Kadang dua radikal digabung sebelum simplifikasi; kadang masing-masing disederhanakan agar perhitungan lebih kecil. Karena keduanya identitas real pada domain yang sesuai, kedua urutan menghasilkan nilai sama.

Tujuan bab: mengalikan dan membagi akar dengan koefisien, peubah, kelompok/pangkat simbolik, tiga faktor dan kontribusi distributif; menyederhanakan quotient dengan domain mula-mula; mengenali konjugat, merasionalkan penyebut/pembilang tanpa mengubah domain atau membagi nol; membedakan bentuk ekivalen yang valid dari bentuk yang hanya kelihatan sederhana; dan menghubungkannya ke seluruh sepuluh review sumber.

**Bahasa.** *Product* dan *quotient* telah dijelaskan sejak Bab 0.2 dan 3.2 A: hasil kali dan hasil bagi. *Conjugate* (konjugat) berkaitan dengan Latin tentang pasangan/penyatuan (H26); di sini, konjugat dari binomial $A+B$ ialah $A-B$ dan sebaliknya.

Ini pasangan aljabar menurut identitas selisih dua kuadrat, bukan definisi konjugat kompleks. *Rationalization* berarti mengubah bentuk dengan tujuan menghilangkan akar dari letak tertentu, bukan mengubah bilangan irasional menjadi bilangan rasional. *Simplification* ialah memilih representasi yang lebih mudah untuk tujuan tertentu; R1 menekankan tidak semua penyebut berakar perlu dihilangkan dalam praktik.

Kredit asal istilah telah ada; teorema di sini bersandar pada distribusi, pembagian dengan angka nonnol, urutan, dan keunikan akar.

## 2. Dua urutan perkalian yang ekuivalen

Hitung $\sqrt{45}\sqrt{80}$.

**Urutan 1: sederhanakan dulu.**

```math
\sqrt{45}=3\sqrt5,\quad \sqrt{80}=4\sqrt5.
```

Kalikan:

```math
(3\sqrt5)(4\sqrt5)=12(\sqrt5)^2=60.
```

**Urutan 2: kalikan dulu.**

```math
\sqrt{45}\sqrt{80}=\sqrt{3600}=60.
```

Dua urutan sama sah karena semua radikan nonnegatif. Pada contoh tertentu, mengalikan dahulu memberi kuadrat sempurna yang jelas. Pada contoh lain, angka besar membutuhkan faktorisasi prima lebih panjang sehingga lebih cepat menyederhanakan dahulu. Ini pilihan strategi, bukan perbedaan makna.

Untuk koefisien luar, $(p\sqrt a)(q\sqrt b)=pq\sqrt{ab}$. Misalnya

```math
(-3\sqrt{28})(5\sqrt{18})=-15\sqrt{504}=-90\sqrt{14}.
```

Kuadratkan faktor radikal yang positif untuk memeriksa: $6^2\cdot14=504$. Tanda negatif berasal dari koefisien −3, bukan radikan negatif.

Untuk tiga faktor $\sqrt{2}\sqrt7\sqrt{14}=\sqrt{196}=14$. Menggabungkan produk radikan sama dengan menerapkan aturan dua faktor dua kali. Dalam domain semua radikan nonnegatif, aturan juga mencakup nol. Jika salah satu radikan negatif, produk boleh kebetulan memiliki produk radikan nonnegatif, tetapi bentuk asal tidak real; identitas tidak membenarkan perpanjangan domain.

## 3. Banyak peubah, kelompok dan pangkat simbolik

Dengan peubah nonnegatif,

```math
\begin{aligned}
\sqrt{12a^5b^7}\sqrt{18a^3b^2}
 &=\sqrt{216a^8b^9}\\
 &=6a^4b^4\sqrt{6b}.
\end{aligned}
```

Sederhanakan menggabungkan pangkat $5+3=8$, $7+2=9$, dan $216=36\cdot6$. Jika menyederhanakan masing-masing dulu, $2a^2b^3\sqrt{3ab}$ dikali $3ab\sqrt{2a}$ memberi $6a^3b^4\sqrt{6a^2b}=6a^4b^4\sqrt{6b}$ pada a≥0. Faktor luar $a$ muncul lagi saat menyederhanakan hasil akhir.

Kelompok yang berpangkat merupakan basis juga. Pertimbangkan $\sqrt{(p+4)^7}\sqrt{p-2}$. Domain asal p≥2 (radikan pertama sendiri p≥−4, kedua p≥2). Maka

```math
(p+4)^3\sqrt{(p+4)(p-2)}=(p+4)^3\sqrt{p^2+2p-8}.
```

Bentuk pertama memperlihatkan faktor; bentuk kedua hasil kali yang diperluas. Keduanya sah pada p≥2. Jika Anda memperluas radikan menjadi kuadrat, jangan mengganti domain asal dengan domain kuadrat radikan hasil kali bila lebih luas. Pada contoh tersebut, daerah p≤−4 dapat memenuhi produk radikan nonnegatif padahal setidaknya akar kedua mempunyai radikan negatif di sisi itu.

Contoh dengan kelompok $U=p-q$:

```math
\sqrt{20U^5}\sqrt{5U^3}=10 U^4 \quad(U\ge0).
```

Sumber latihan 9.243 memuat pangkat ganjil dari selisih kelompok; asumsi p,q≥0 saja tidak cukup untuk p−q≥0. Syarat ini perlu dinyatakan, meskipun akhir $10U^4$ terdefinisi pada U negatif. Ekspresi yang disederhanakan tidak otomatis memperluas domain awal.

### Indeks bilangan bulat simbolik

Untuk n integer nonnegatif dan a>0,

```math
\sqrt{a^{2n+5}}\sqrt{a^3}=\sqrt{a^{2n+8}}=a^{n+4}.
```

Koefisien dari bentuk $\sqrt{3m^{3n+1}}\sqrt{12m^{n+3}}$ adalah $\sqrt{36}=6$, pangkat total $4n+4$; sehingga $6m^{2n+2}$ jika m>0. n tidak perlu diberi nilai khusus untuk membuktikan hasil: gunakan aturan eksponen lalu bagi pangkat genap dua. Jika n=0 memperkenalkan $0^0$ pada contoh tertentu, kita gunakan basis positif atau menyebut kondisi n≥1 ketika mengizinkan basis nol.

## 4. Distribusi ketika salah satu faktor berupa jumlah atau selisih

R2 hlm. 679 memuat beberapa contoh sebagai gambar distribusi yang harus diperiksa visual. Aturannya sudah dikenal:

```math
\sqrt a(\sqrt b+\sqrt c)=\sqrt{ab}+\sqrt{ac}\quad(a,b,c\ge0).
```

Perhatikan dua langkah yang berbeda: **distribusikan perkalian** ke dua suku, kemudian gabungkan radikan pada setiap produk. Jangan menggabungkan akar jumlah seolah-olah $\sqrt b+\sqrt c=\sqrt{b+c}$.

Contoh:

```math
\sqrt7(3+\sqrt{14})=3\sqrt7+\sqrt{98}=3\sqrt7+7\sqrt2.
```

Radikan 7 dan 2 berbeda, sehingga tidak digabung menjadi satu suku sejenis.

Dengan minus:

```math
\sqrt{10}(\sqrt6-\sqrt{15})=\sqrt{60}-\sqrt{150}=2\sqrt{15}-5\sqrt6.
```

Contoh variabel:

```math
\sqrt{8x^5y^2}(\sqrt{2x} - 3\sqrt{6x^3y^2})
=4x^3y-12x^4y^2\sqrt3
```

untuk x,y≥0. Cara cek: produk pertama radikannya $16x^6y^2$; produk kedua $48x^8y^4$ dengan koefisien luar −3. Akar kedua $4x^4y^2\sqrt3$, sehingga akhir benar.

Kadang setelah distribusi dua radikan menjadi sejenis: $\sqrt3(\sqrt{12}+2\sqrt{27})=6+18=24$. Kita boleh menjumlahkan bilangan itu karena keduanya sudah sederhana. Operasi penjumlahan radikal umum akan diperdalam pada §9.6; sekarang hanya distribusi yang sudah kita buktikan.

## 5. Pembagian akar: bagi langsung atau rasionalkan lebih awal

Untuk a≥0,b>0, hasil bagi akar mengembalikan akar hasil bagi. Jika radikan menyederhana sebagai kuadrat sempurna, membagi dulu lebih efisien:

```math
\frac{\sqrt{176}}{\sqrt{11}}=\sqrt{16}=4.
```

Jika pecahan tetap di radikan, rasionalkan seperti Bab sebelumnya:

```math
\frac{\sqrt{14}}{\sqrt3}=\frac{\sqrt{14}\sqrt3}{3}=\frac{\sqrt{42}}3.
```

Bila koefisien luar tidak sama, misalnya

```math
\frac{-6\sqrt{10}}{4\sqrt3}=-\frac32\frac{\sqrt{30}}3=-\frac{\sqrt{30}}2.
```

Lakukan pembagian rasional pada angka di luar akar, jangan memasukkan tanda luar ke dalam radikan.

Variabel dengan domain:

```math
\frac{\sqrt{98m^{11}n^8}}{\sqrt{2m^3n^2}}=\sqrt{49m^8n^6}=7m^4n^3\quad (m,n>0).
```

Meskipun hasil akhir terdefinisi n=0 atau m=0, ekspresi asal mempunyai penyebut nol di sana. Domain yang dinyatakan tetap positif pada m, n menurut pertanyaan. Untuk tanda bebas, numerator dan denominator harus terbukti bermakna; nilai mutlak mungkin diperlukan dan bentuk sederhana bisa memiliki cabang lain.

Jika pembilang merupakan rasional yang mengandung kelompok:

```math
\frac{\sqrt{50(p-4)^8}}{\sqrt{2(p-4)^3}}=\sqrt{25(p-4)^5}=5(p-4)^2\sqrt{p-4},\quad p>4.
```

Syarat awal: pembilang selalu nonnegatif, penyebut radikan pangkat ganjil harus positif, jadi p>4. Hasil akhir memiliki nilai pada p=4 tetapi bentuk asal tidak. Jangan mengabaikan batas yang hilang karena penyederhanaan.

Jika polinomial di bawah akar dapat difaktorkan, gunakan hasil kali dan pembagian dengan syarat:

```math
\frac{\sqrt{x^2+x-12}}{\sqrt{x+4}}=\sqrt{x-3},\quad x\ge3.
```

Asal memerlukan x+4>0 dan $(x+4)(x-3)\ge0$, jadi x≥3. Menghapus faktor x+4 sah karena positif pada domain. Untuk

```math
\frac{\sqrt{m(m-5)-m^2+5m}}{\sqrt{2m-3}}=\frac{\sqrt0}{\sqrt{2m-3}}=0,
```

domain tetap m>3/2. Nol pada pembilang bukan izin untuk membagi dengan nol atau mengambil akar denominator negatif. Sumber memuat contoh serupa dengan identitas pembilang nol.

## 6. Konjugat: mengapa dua pilihan tanda menghilangkan radikal denominator

Dari faktorisasi polinomial, $(A+B)(A-B)=A^2-B^2$. Jika denominator berbentuk jumlah dua akar atau bilangan dan akar, hasil kuadrat menghilangkan masing-masing tanda akar. Misalnya:

```math
\frac4{7+\sqrt3}\cdot\frac{7-\sqrt3}{7-\sqrt3}
=\frac{28-4\sqrt3}{49-3}=\frac{14-2\sqrt3}{23}.
```

Kita membagi faktor rasional bersama 2 setelahnya, bukan membuang akar atau tanda.

Jika kedua bagian berakar:

```math
\frac5{\sqrt{11}-\sqrt2}
=\frac{5(\sqrt{11}+\sqrt2)}{11-2}
=\frac{5\sqrt{11}+5\sqrt2}{9}.
```

Penyebut bukan hasil penjumlahan 11+2: tanda konjugat menyisakan selisih kuadrat. Jika selisih kuadrat negatif, pindahkan tanda dengan benar:

```math
\frac2{\sqrt5+\sqrt7}=\frac{2(\sqrt5-\sqrt7)}{5-7}=\sqrt7-\sqrt5.
```

Nilai asal positif; hasil ternyata positif karena $\sqrt7>\sqrt5$. Pemeriksaan tanda membantu menangkap kesalahan.

Rasionalisasi dengan pembilang berakar juga memakai distribusi:

```math
\frac{\sqrt{3x}}{\sqrt5+\sqrt{2x}}
=\frac{\sqrt{15x}-x\sqrt6}{5-2x}
```

pada x≥0 dan x≠5/2. Akar numerator dan denominator masing-masing real; konjugat tidak boleh nol. Di x=5/2, denominator asal positif, sehingga bentuk rasionalisasi yang diperoleh tidak mencakup titik itu. Nilai asal pada x=5/2 adalah $\sqrt{15/2}/(2\sqrt5)=\sqrt6/4$, dihitung langsung. Kita bisa menuliskan cabang terpisah.

## 7. Konjugat nol: syarat yang sering terlupakan

Konjugat A−B dari A+B dapat bernilai nol, meskipun A+B nonnol. Mengalikan dengan $(A-B)/(A-B)$ hanya sah jika $A-B\ne0$. Ini perbedaan antara identitas hasil kali dan operasi pembagian.

Contoh $\frac{\sqrt a}{\sqrt a+\sqrt b}$ pada a,b≥0 dan a+b>0. Untuk a≠b:

```math
\frac{\sqrt a}{\sqrt a+\sqrt b}=\frac{a-\sqrt{ab}}{a-b}.
```

Di a=b>0, nilai asal tepat 1/2. Rumus kanan memberi 0/0 dan tidak terdefinisi. Jangan menyatakan domain hasil adalah semua a,b≥0 setelah rasionalisasi. Tuliskan:

```math
\begin{cases}
\dfrac{a-\sqrt{ab}}{a-b},&a,b\ge0,\ a\ne b,\\
\tfrac12,&a=b>0.
\end{cases}
```

Sumber jawaban 9.340 hlm. 721 memberi bentuk pertama; cabang kesamaan a=b perlu dinyatakan agar seluruh domain asal terjaga. Batas ini juga mengena pada soal 9.338, ketika denominator berupa $1+\sqrt{3y}$ dan konjugat bisa nol pada y=1/3; bentuk asal tetap bermakna.

Untuk denominator **selisih** A−B pada A,B nonnegatif, denominator asal nonnol berarti A≠B. Konjugat A+B otomatis positif kecuali A=B=0, yang sudah dilarang. Jadi tidak perlu menambahkan cabang konjugat nol di luar domain asal untuk kasus itu. Tetapi bila A,B tidak selalu nonnegatif, jangan memakai alasan ini tanpa memeriksa.

Kadang lebih sederhana menarik faktor bersama daripada konjugat. Misal

```math
\frac{\sqrt{18x}}{\sqrt{8x}+\sqrt{2x}}=\frac{3\sqrt{2x}}{2\sqrt{2x}+\sqrt{2x}}=1,\quad x>0.
```

Menggunakan konjugat dapat menghasilkan pecahan yang kemudian menyederhana 1, namun domain tetap. Di x=0 kedua akar denominator nol, sehingga bentuk asal tidak sah meskipun hasil akhir 1.

Dengan radikal numerator banyak peubah:

```math
\frac{\sqrt{18a^3b^5}}{5-\sqrt{2ab}}
=\frac{15ab^2\sqrt{2ab}+6a^2b^3}{25-2ab}
```

untuk a,b≥0 dan 2ab≠25. Kuadrat numerator $\sqrt{18a^3b^5}$ menyederhanakan $3ab^2\sqrt{2ab}$, produk dengan konjugat $5+\sqrt{2ab}$ memberi $15ab^2\sqrt{2ab}+6a^2b^3$. Karena denominator selisih, konjugat 5+akar selalu positif.

## 8. R1: rasionalisasi pembilang juga sah

R1 hlm. 67–68 memperlihatkan dua arah: hilangkan radikal pada denominator atau pada numerator. Alasan pemilihan tergantung masalah. Contoh pembilang yang memuat selisih:

```math
\frac{\sqrt{x+h}-\sqrt x}{h}
\cdot\frac{\sqrt{x+h}+\sqrt x}{\sqrt{x+h}+\sqrt x}
=\frac{(x+h)-x}{h(\sqrt{x+h}+\sqrt x)}
=\frac1{\sqrt{x+h}+\sqrt x}.
```

Syarat x≥0, x+h≥0, h≠0; kedua akar tidak dapat sama-sama nol bila h≠0, jadi konjugat jumlah positif. Pencoretan h sah karena h≠0. Bentuk terakhir mungkin punya makna di h=0 untuk x>0, tetapi bentuk asal tidak; bila kelak menghitung limit, perbedaan domain itu penting. Kita tidak sedang mendefinisikan limit di sini.

Untuk pembilang jumlah, gunakan konjugat selisih hanya bila nonnol:

```math
\frac{\sqrt{x+5}+2}{x+1}
=\frac{x+1}{(x+1)(\sqrt{x+5}-2)}
=\frac1{\sqrt{x+5}-2},
```

dengan x≥−5 dan x≠−1. Konjugat pembilang nol tepat saat x=-1, sudah dikecualikan oleh denominator asal. Jika denominator awal berbeda, titik konjugat nol mungkin masih merupakan cabang yang harus dipisahkan. Ini latihan dari jenis R1, bukan transkripsi latihan aslinya.

Kita akan kembali ke semua bentuk R1 termasuk invers $a+b\sqrt d$, bentuk dua radikal pada pembilang dan denominator, produk bentuk aljabar dan domain simbolik, pada bab 3.3 C dan persamaan akar 3.4. Menutup satu bagian yang mirip tidak sama dengan menutup seluruh seksi R1.

## 9. Sepuluh review sumber: operasi yang mendukung akar

**Faktorisasi selisih kuadrat:** $81a^4b^6-49c^2=(9a^2b^3+7c)(9a^2b^3-7c)$.

**Kemiringan horizontal:** dari titik (-7,3) ke (-2,3), perubahan y=0 dan perubahan x=5, maka kemiringan 0. Jika perubahan x nol, tidak ada kemiringan real terhingga.

**Produk/pembagian rasional campuran:** 

```math
\frac{6x^2-24x}{x^2-x-12}\cdot\frac{x+3}{x^2-4}\div\frac{3x}{x-2}.
```

Domain awal x≠4,-3,±2,0 (denominator awal dan pembagi tak boleh nol). Faktorkan:

```math
\frac{6x(x-4)}{(x-4)(x+3)}\cdot\frac{x+3}{(x-2)(x+2)}\cdot\frac{x-2}{3x}=\frac2{x+2}.
```

Simpan semua pengecualian asal.

**Akar monomial genap:** $\sqrt{a^4b^6c^{10}}=a^2|b|^3|c|^5$ pada real bebas; bila semua nonnegatif hilangkan nilai mutlak. **Akar monomial ganjil:** $\sqrt{20x^5y^7z^8}=2x^2y^3z^4\sqrt{5xy}$ pada peubah nonnegatif.

**Hukum pangkat:** $(x^7y^5)\frac{x^4y^9}{x^3y^2}=x^8y^{12}$ pada x,y≠0. Tanda pangkat dan domain pembagian dipertahankan.

**Pertidaksamaan majemuk:** $-7\le 9-4x\le-18$ tidak mungkin karena bilangan tengah harus sekaligus ≥−7 dan ≤−18, sedangkan −7>−18. Sumber review 9.345 juga memiliki batas bawah lebih besar daripada batas atas; jawabannya himpunan kosong tanpa memaksa interval. Untuk bentuk yang sah seperti $-7\le9-4x\le13$, kurangi 9 dan bagi -4 dengan membalik kedua arah, menghasilkan $-1\le x\le4$.

**Grafik garis:** $y=\frac23x-2$ mempunyai potong sumbu y pada (0,-2) dan kemiringan 2/3. Tiga titik yang tepat: (-3,-4), (0,-2), (3,0). Hubungkan titik dengan garis lurus, perpanjang ke kedua arah.
```
 3 ·  ·  ·  ·  │  ·  ·  ·  ·  ·  ·
 2 ·  ·  ·  ·  │  ·  ·  ·  ·  ·  ●
 1 ·  ·  ·  ·  │  ·  ·  ·  /  /  ·
 0 ─  ─  ─  ─  +  ─  ─  ●  ─  ─  ─
-1 ·  ·  ·  ·  │  /  /  ·  ·  ·  ·
-2 ·  ·  ·  ·  ●  ·  ·  ·  ·  ·  ·
-3 ·  ·  /  /  │  ·  ·  ·  ·  ·  ·
-4 ·  ●  ·  ·  │  ·  ·  ·  ·  ·  ·
-5 /  ·  ·  ·  │  ·  ·  ·  ·  ·  ·
   -4 -3 -2 -1  0  1  2  3  4  5  6 → x
```
Sketsa hanya petunjuk arah, gunakan tabel koordinat berikut untuk posisi yang eksak:

| x | y |
|---:|---:|
| -3 | -4 |
| 0 | -2 |
| 3 | 0 |
| 6 | 2 |

**Akar utama:** $\sqrt x$ menyatakan akar nonnegatif ketika x≥0, bukan kedua akar sekaligus.

**Kuadrat sempurna:** $\sqrt{a^2+14a+49}=\sqrt{(a+7)^2}=|a+7|$. Sifat berlaku pada seluruh real. Bila a≥0, kelompok a+7 positif, maka dapat ditulis a+7.

Review ini menerapkan konsep yang telah diperiksa dalam bab sebelumnya dan memberi jembatan untuk sumber grafik/ekspresi rasional lanjutan, bukan mengklaim seluruh unit lain sudah ditutup.

## 10. Latihan bertingkat (152 soal)

Nomor 1–45: perkalian dua/tiga radikal, koefisien, pangkat dan banyak peubah; 46–56 distribusi terhadap jumlah/selisih; 57–98 pembagian angka, radikan pecahan, variabel dan rasionalisasi satu akar; 99–118 konjugat dengan angka; 119–152 kelompok berpangkat, indeks simbolik, domain, konjugat variabel, rasionalisasi pembilang dan seluruh review.

Untuk latihan standar tanda peubah dinyatakan eksplisit. Jika denominator berisi radikal, pertahankan syarat bukan nol. Jika konjugat bisa nol, tulis cabang yang masih bermakna dalam bentuk asal. Kerjakan satu keluarga contoh dulu lalu campurkan metode.

1. Kalikan dan sederhanakan $\sqrt{3}\cdot \sqrt{14}$ dengan peubah nonnegatif.
2. Kalikan dan sederhanakan $\sqrt{5}\cdot \sqrt{18}$ dengan peubah nonnegatif.
3. Kalikan dan sederhanakan $\sqrt{12}\cdot \sqrt{7}$ dengan peubah nonnegatif.
4. Kalikan dan sederhanakan $\sqrt{45}\cdot \sqrt{12}$ dengan peubah nonnegatif.
5. Kalikan dan sederhanakan $\sqrt{75}\cdot \sqrt{28}$ dengan peubah nonnegatif.
6. Kalikan dan sederhanakan $\sqrt{98}\cdot \sqrt{50}$ dengan peubah nonnegatif.
7. Kalikan dan sederhanakan $\sqrt{18}\cdot \sqrt{8}$ dengan peubah nonnegatif.
8. Kalikan dan sederhanakan $\sqrt{20}\cdot \sqrt{45}$ dengan peubah nonnegatif.
9. Kalikan dan sederhanakan $\sqrt{24}\cdot \sqrt{54}$ dengan peubah nonnegatif.
10. Kalikan dan sederhanakan $\sqrt{32}\cdot \sqrt{18}$ dengan peubah nonnegatif.
11. Kalikan dan sederhanakan $\sqrt{11}\cdot \sqrt{11}$ dengan peubah nonnegatif.
12. Kalikan dan sederhanakan $\sqrt{13}\cdot \sqrt{13}$ dengan peubah nonnegatif.
13. Kalikan dan sederhanakan $\sqrt{27}\cdot \sqrt{27}$ dengan peubah nonnegatif.
14. Kalikan dan sederhanakan $\sqrt{22}\cdot \sqrt{22}$ dengan peubah nonnegatif.
15. Kalikan dan sederhanakan $\sqrt{72}\cdot \sqrt{50}$ dengan peubah nonnegatif.
16. Kalikan dan sederhanakan $\sqrt{63}\cdot \sqrt{28}$ dengan peubah nonnegatif.
17. Kalikan dan sederhanakan $\sqrt{2}\cdot \sqrt{125}$ dengan peubah nonnegatif.
18. Kalikan dan sederhanakan $\sqrt{75}\cdot \sqrt{3}$ dengan peubah nonnegatif.
19. Kalikan dan sederhanakan $\sqrt{6}\cdot \sqrt{15}$ dengan peubah nonnegatif.
20. Kalikan dan sederhanakan $\sqrt{21}\cdot \sqrt{14}$ dengan peubah nonnegatif.
21. Kalikan dan sederhanakan $-1\sqrt{7}\cdot \sqrt{m}$ dengan peubah nonnegatif.
22. Kalikan dan sederhanakan $\sqrt{11}\cdot \sqrt{a}$ dengan peubah nonnegatif.
23. Kalikan dan sederhanakan $\sqrt{32}\cdot \sqrt{x}$ dengan peubah nonnegatif.
24. Kalikan dan sederhanakan $3\sqrt{45}\cdot \sqrt{y}$ dengan peubah nonnegatif.
25. Kalikan dan sederhanakan $\sqrt{98}\cdot \sqrt{p}$ dengan peubah nonnegatif.
26. Kalikan dan sederhanakan $-2\sqrt{a}\cdot \sqrt{a}$ dengan peubah nonnegatif.
27. Kalikan dan sederhanakan $\sqrt{x^{3}}\cdot \sqrt{x}$ dengan peubah nonnegatif.
28. Kalikan dan sederhanakan $\sqrt{y^{5}}\cdot \sqrt{y^{7}}$ dengan peubah nonnegatif.
29. Kalikan dan sederhanakan $-1\sqrt{m^{2}}\cdot \sqrt{m}$ dengan peubah nonnegatif.
30. Kalikan dan sederhanakan $\sqrt{p^{9}}\cdot \sqrt{p^{5}}$ dengan peubah nonnegatif.
31. Kalikan dan sederhanakan $\sqrt{q^{4}}\cdot \sqrt{q^{7}}$ dengan peubah nonnegatif.
32. Kalikan dan sederhanakan $3\sqrt{k^{2}}\cdot \sqrt{k^{9}}$ dengan peubah nonnegatif.
33. Kalikan dan sederhanakan $\sqrt{8 m^{5} n^{3}}\cdot \sqrt{18 m^{2} n}$ dengan peubah nonnegatif.
34. Kalikan dan sederhanakan $-2\sqrt{12 a^{7} b^{4}}\cdot \sqrt{15 a^{2} b^{5}}$ dengan peubah nonnegatif.
35. Kalikan dan sederhanakan $\sqrt{75 x^{5} y^{4} z^{7}}\cdot \sqrt{8 x^{6} z^{3}}$ dengan peubah nonnegatif.
36. Kalikan dan sederhanakan $\sqrt{21 p^{4} q^{8}}\cdot \sqrt{14 p^{7} q^{3}}$ dengan peubah nonnegatif.
37. Kalikan dan sederhanakan $-1\sqrt{5 a^{3} b^{5}}\cdot \sqrt{10 a^{7} b^{9}}$ dengan peubah nonnegatif.
38. Kalikan dan sederhanakan $\sqrt{27 u^{9} v^{4}}\cdot \sqrt{12 u^{10} w}$ dengan peubah nonnegatif.
39. Kalikan dan sederhanakan $\sqrt{2 m^{3} n^{5} r}\cdot \sqrt{10 m^{7} n^{8} r^{3}}$ dengan peubah nonnegatif.
40. Kalikan dan sederhanakan $3\sqrt{24 a^{4} b^{11}}\cdot \sqrt{50 a^{7} b^{3}}$ dengan peubah nonnegatif.
41. Kalikan dan sederhanakan $\sqrt{y^{3}}\cdot \sqrt{y^{5}}$ dengan peubah nonnegatif.
42. Kalikan dan sederhanakan $\sqrt{2 a^{5}}\cdot \sqrt{7 a^{3}}\cdot \sqrt{8 a^{4}}$ dengan peubah nonnegatif.
43. Kalikan dan sederhanakan $\sqrt{x^{7}}\cdot \sqrt{x^{5}}\cdot \sqrt{x^{4}}$ dengan peubah nonnegatif.
44. Kalikan dan sederhanakan $\sqrt{3 m^{2} n^{7}}\cdot \sqrt{15 m^{5}}\cdot \sqrt{5 n^{3}}$ dengan peubah nonnegatif.
45. Kalikan dan sederhanakan $\sqrt{12}\cdot \sqrt{18}\cdot \sqrt{3}$ dengan peubah nonnegatif.
46. Kembangkan dan sederhanakan $\sqrt{3}\left(\sqrt{12}+\sqrt{5}\right)$ (semua peubah nonnegatif).
47. Kembangkan dan sederhanakan $\sqrt{5}\left(\sqrt{7}-\sqrt{20}\right)$ (semua peubah nonnegatif).
48. Kembangkan dan sederhanakan $\sqrt{7}\left(2\sqrt{14}+\sqrt{3}\right)$ (semua peubah nonnegatif).
49. Kembangkan dan sederhanakan $\sqrt{12}\left(\sqrt{x}-\sqrt{3 x}\right)$ (semua peubah nonnegatif).
50. Kembangkan dan sederhanakan $\sqrt{2 a^{3}}\left(\sqrt{8 a}-\sqrt{3 a^{5}}\right)$ (semua peubah nonnegatif).
51. Kembangkan dan sederhanakan $\sqrt{5 m}\left(\sqrt{10 m^{7}}+\sqrt{2 m^{3}}\right)$ (semua peubah nonnegatif).
52. Kembangkan dan sederhanakan $\sqrt{18 p^{5}}\left(\sqrt{8 p^{3} q}-3\sqrt{6 p^{7}}\right)$ (semua peubah nonnegatif).
53. Kembangkan dan sederhanakan $\sqrt{4 x^{4} y^{3}}\left(2\sqrt{5 x y}-5\sqrt{11 x}\right)$ (semua peubah nonnegatif).
54. Kembangkan dan sederhanakan $\sqrt{6 u^{2}}\left(\sqrt{24 u^{3}}+\sqrt{15 v^{3}}\right)$ (semua peubah nonnegatif).
55. Kembangkan dan sederhanakan $\sqrt{2}\left(\sqrt{8}-\sqrt{18}\right)$ (semua peubah nonnegatif).
56. Kembangkan dan sederhanakan $\sqrt{3}\left(\sqrt{12}+2\sqrt{27}\right)$ (semua peubah nonnegatif).
57. Bagi dan sederhanakan $\sqrt{\frac{75}{3}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
58. Bagi dan sederhanakan $\frac{\sqrt{180}}{\sqrt{20}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
59. Bagi dan sederhanakan $\sqrt{\frac{84}{7}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
60. Bagi dan sederhanakan $\frac{\sqrt{48}}{\sqrt{8}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
61. Bagi dan sederhanakan $\sqrt{\frac{200}{18}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
62. Bagi dan sederhanakan $\frac{\sqrt{243}}{\sqrt{27}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
63. Bagi dan sederhanakan $\sqrt{\frac{192}{12}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
64. Bagi dan sederhanakan $-\frac{\sqrt{32}}{\sqrt{3}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
65. Bagi dan sederhanakan $\sqrt{\frac{49}{5}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
66. Bagi dan sederhanakan $\frac{\sqrt{3}}{\sqrt{11}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
67. Bagi dan sederhanakan $\sqrt{\frac{12}{7}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
68. Bagi dan sederhanakan $\frac{\sqrt{225}}{\sqrt{49}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
69. Bagi dan sederhanakan $\sqrt{\frac{169}{81}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
70. Bagi dan sederhanakan $\frac{\sqrt{64}}{\sqrt{121}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
71. Bagi dan sederhanakan $\sqrt{\frac{5}{18}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
72. Bagi dan sederhanakan $-\frac{\sqrt{7}}{\sqrt{16}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
73. Bagi dan sederhanakan $\sqrt{\frac{98}{27}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
74. Bagi dan sederhanakan $\frac{\sqrt{17}}{\sqrt{36}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
75. Bagi dan sederhanakan $\sqrt{\frac{18}{125}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
76. Bagi dan sederhanakan $\frac{\sqrt{32}}{\sqrt{45}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
77. Bagi dan sederhanakan $\sqrt{\frac{63}{49}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
78. Bagi dan sederhanakan $\frac{\sqrt{121}}{\sqrt{50}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
79. Bagi dan sederhanakan $\sqrt{\frac{27}{81}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
80. Bagi dan sederhanakan $\sqrt{\frac{72 m^{9}}{2 m^{3}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
81. Bagi dan sederhanakan $\frac{\sqrt{125 x^{11}}}{\sqrt{5 x^{5}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
82. Bagi dan sederhanakan $\frac{\sqrt{108 a^{15}}}{\sqrt{3 a^{7}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
83. Bagi dan sederhanakan $-\sqrt{\frac{150 y^{14}}{6 y^{8}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
84. Bagi dan sederhanakan $\frac{\sqrt{80 p^{9}}}{\sqrt{5 p^{4}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
85. Bagi dan sederhanakan $\frac{\sqrt{98 q^{17}}}{\sqrt{2 q^{6}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
86. Bagi dan sederhanakan $\sqrt{\frac{45 a^{5} b^{9} c^{6}}{5 a b^{5} c^{4}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
87. Bagi dan sederhanakan $\frac{\sqrt{108 x^{12} y^{11}}}{\sqrt{3 x^{3} y^{5}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
88. Bagi dan sederhanakan $-\frac{\sqrt{66 m^{15} n^{12}}}{\sqrt{6 m^{4} n^{7}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
89. Bagi dan sederhanakan $\sqrt{\frac{48 p^{7} q^{14}}{3 q^{5}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
90. Bagi dan sederhanakan $\frac{\sqrt{b}}{\sqrt{7}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
91. Bagi dan sederhanakan $\frac{\sqrt{13 x}}{\sqrt{5}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
92. Bagi dan sederhanakan $\sqrt{\frac{3 a^{7} b^{3}}{14 a^{2}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
93. Bagi dan sederhanakan $-\frac{\sqrt{5 m^{6} n^{3}}}{\sqrt{8 m n^{7}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
94. Bagi dan sederhanakan $\frac{\sqrt{45 a^{5} b^{11}}}{\sqrt{32 a^{3} b^{2}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
95. Bagi dan sederhanakan $\sqrt{\frac{3}{5 u^{3}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
96. Bagi dan sederhanakan $\frac{\sqrt{8 v^{2}}}{\sqrt{27 w^{5}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
97. Bagi dan sederhanakan $\frac{\sqrt{98 m^{9} p^{4} q^{5}}}{\sqrt{49 a^{7} b^{11}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
98. Bagi dan sederhanakan $-\sqrt{\frac{3 x^{5} y^{8}}{16 x^{4} z^{7}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
99. Rasionalkan penyebut $\frac{3}{5+\sqrt{7}}$.
100. Rasionalkan penyebut $\frac{4}{6-\sqrt{11}}$.
101. Rasionalkan penyebut $\frac{5}{7+\sqrt{13}}$.
102. Rasionalkan penyebut $\frac{6}{\sqrt{2}+\sqrt{7}}$.
103. Rasionalkan penyebut $\frac{7}{\sqrt{11}-\sqrt{5}}$.
104. Rasionalkan penyebut $\frac{1}{\sqrt{3}-2 \sqrt{2}}$.
105. Rasionalkan penyebut $\frac{5}{2 \sqrt{3}+\sqrt{7}}$.
106. Rasionalkan penyebut $\frac{3 \sqrt{2}}{\sqrt{3}-\sqrt{11}}$.
107. Rasionalkan penyebut $\frac{4 \sqrt{2}}{\sqrt{5}+\sqrt{13}}$.
108. Rasionalkan penyebut $\frac{3 \sqrt{5}}{\sqrt{7}-\sqrt{2}}$.
109. Rasionalkan penyebut $\frac{3}{11+\sqrt{10}}$.
110. Rasionalkan penyebut $\frac{2}{4-\sqrt{17}}$.
111. Rasionalkan penyebut $\frac{2 \sqrt{2}}{\sqrt{7}-\sqrt{3}}$.
112. Rasionalkan penyebut $\frac{2 \sqrt{3}}{\sqrt{15}+\sqrt{6}}$.
113. Rasionalkan penyebut $\frac{\sqrt{7}}{2 \sqrt{2}-\sqrt{3}}$.
114. Rasionalkan penyebut $\frac{5}{3+\sqrt{10}}$.
115. Rasionalkan penyebut $\frac{6}{\sqrt{2}-5}$.
116. Rasionalkan penyebut $\frac{4}{\sqrt{6}+7}$.
117. Rasionalkan penyebut $\frac{2 \sqrt{5}}{3 \sqrt{2}-\sqrt{11}}$.
118. Rasionalkan penyebut $\frac{\sqrt{3}}{\sqrt{5}+2 \sqrt{3}}$.
119. Kalikan $\sqrt{(m+5)^6}\sqrt{(m+5)^3}$ dan tentukan domain asal.
120. Kalikan $\sqrt{12(p-q)^5}\sqrt{3(p-q)^7}$ dengan syarat yang tepat.
121. Kalikan $\sqrt{8a^4(b+3)^6}\sqrt{18a^3(b+3)^5}$ untuk a≥0,b≥−3.
122. Jika n integer nonnegatif dan x>0, sederhanakan $\sqrt{x^{3n+4}}\sqrt{x^{n+2}}$.
123. Jika n integer nonnegatif dan y>0, kalikan $\sqrt{y^{2n}}\sqrt{y^{6n}}\sqrt{y^{2n+2}}$.
124. Kalikan $\sqrt{(x-7)}\sqrt{(x+1)}$. Mengapa bentuk $\sqrt{x^2-6x-7}$ tidak memperluas domain?
125. Untuk m≥0,n≥0, kalikan $\sqrt{20m^5n^4}(\sqrt{5mn^2}-2\sqrt{3m^3n})$.
126. Sederhanakan $\frac{\sqrt{72(x-5)^9}}{\sqrt{8(x-5)^3}}$ dan tentukan domain.
127. Dengan x>0 dan n integer nonnegatif, hitung $\frac{\sqrt{x^{5n+2}}}{\sqrt{x^{3n}}}$.
128. Untuk a>0 dan n integer minimal 3, sederhanakan $\frac{\sqrt{a^{5n-4}}}{\sqrt{a^{3n+2}}}$.
129. Tentukan domain $\frac{\sqrt{p(p-2)-p^2+2p}}{\sqrt{7p-1}}$ dan sederhanakan.
130. Sederhanakan $\frac{\sqrt{x^2-4x-12}}{\sqrt{x+2}}$ beserta domain.
131. Sederhanakan $\frac{\sqrt{3x^2-2x-1}}{\sqrt{x-1}}$.
132. Sederhanakan $\frac{\sqrt{a+9}}{\sqrt{a-4}}$ dan rasionalkan penyebut.
133. Sederhanakan $\frac{\sqrt{15(p-q)^6(r+s)^8}}{\sqrt{3(r+s)^5}}$ dengan p,q real bebas dan r+s>0.
134. Rasionalkan $\frac{2}{1-\sqrt{5x}}$ dan sebut domain asal.
135. Rasionalkan $\frac{7}{2+\sqrt{3x}}$ tanpa kehilangan titik ketika konjugat nol.
136. Rasionalkan $\frac{\sqrt{5x}}{\sqrt7-\sqrt{2x}}$ dan tentukan domain.
137. Sederhanakan $\frac{\sqrt{18y}}{\sqrt{8y}-\sqrt{2y}}$.
138. Rasionalkan $\frac{\sqrt{14a^3b^5}}{3-\sqrt{2ab}}$ untuk a,b≥0.
139. Rasionalkan pembilang $\frac{\sqrt{2x+7}-3}{x-1}$, nyatakan domain.
140. Rasionalkan pembilang $\frac{\sqrt{x+h}-\sqrt{x-h}}{h}$, dengan h≠0.
141. Rasionalkan denominator $\frac{\sqrt{x+2}-\sqrt x}{\sqrt{x+2}+\sqrt x}$ untuk x≥0.
142. Rasionalkan pembilang $\frac{\sqrt{u+4}+\sqrt u}{\sqrt{u+4}-\sqrt u}$ untuk u≥0.
143. Review faktorisasi: $49p^6q^4-36r^2$.
144. Review kemiringan: titik (−8,5) dan (2,5).
145. Review operasi rasional campuran: $\frac{10x(x-5)}{(x-5)(x+1)}\cdot\frac{x+1}{(x+3)(x-3)}\div\frac{5x}{x-3}$.
146. Review: sederhanakan $\sqrt{16a^{10}b^4c^{14}}$ pada real bebas.
147. Review: sederhanakan $\sqrt{75x^3y^9z^6}$ pada peubah nonnegatif.
148. Review pangkat: $(a^8b^5)\frac{a^3b^7}{a^4b^2}$.
149. Review pertidaksamaan majemuk: $-5\le 8-3x\le-12$.
150. Review buat grafik $y=\frac32x-3$ dengan potong sumbu dan sekurangnya tiga titik.
151. Review: apakah simbol $\sqrt x$ dengan x≥0 menunjukkan kedua akar?
152. Review: sederhanakan $\sqrt{p^2-18p+81}$ untuk semua real p.

## 11. Pembahasan latihan

Buka setelah mencoba. Produk dengan tiga akar dapat digabung bertahap; pada distribusi, koefisien luar diterapkan pada semua suku. Pada pembagian, hasil akhir boleh dituliskan sebagai pecahan ekuivalen jika tidak ada akar di denominator dan semua faktor kuadrat telah dikeluarkan. Kunci menyebut domain asal atau menggunakan asumsi positif/nonnegatif yang tercantum dalam soal. Pada konjugat angka, faktor rasional bersama telah dikurangi jika ada.

1. Kalikan radikan: $42$. Pisahkan kuadrat; faktor luar $1$ dan radikan sisa $42$. Hasil $\sqrt{42}$.
2. Kalikan radikan: $90$. Pisahkan kuadrat; faktor luar $3$ dan radikan sisa $10$. Hasil $3\sqrt{10}$.
3. Kalikan radikan: $84$. Pisahkan kuadrat; faktor luar $2$ dan radikan sisa $21$. Hasil $2\sqrt{21}$.
4. Kalikan radikan: $540$. Pisahkan kuadrat; faktor luar $6$ dan radikan sisa $15$. Hasil $6\sqrt{15}$.
5. Kalikan radikan: $2100$. Pisahkan kuadrat; faktor luar $10$ dan radikan sisa $21$. Hasil $10\sqrt{21}$.
6. Kalikan radikan: $4900$. Pisahkan kuadrat; faktor luar $70$ dan radikan sisa $1$. Hasil $70$.
7. Kalikan radikan: $144$. Pisahkan kuadrat; faktor luar $12$ dan radikan sisa $1$. Hasil $12$.
8. Kalikan radikan: $900$. Pisahkan kuadrat; faktor luar $30$ dan radikan sisa $1$. Hasil $30$.
9. Kalikan radikan: $1296$. Pisahkan kuadrat; faktor luar $36$ dan radikan sisa $1$. Hasil $36$.
10. Kalikan radikan: $576$. Pisahkan kuadrat; faktor luar $24$ dan radikan sisa $1$. Hasil $24$.
11. Kalikan radikan: $121$. Pisahkan kuadrat; faktor luar $11$ dan radikan sisa $1$. Hasil $11$.
12. Kalikan radikan: $169$. Pisahkan kuadrat; faktor luar $13$ dan radikan sisa $1$. Hasil $13$.
13. Kalikan radikan: $729$. Pisahkan kuadrat; faktor luar $27$ dan radikan sisa $1$. Hasil $27$.
14. Kalikan radikan: $484$. Pisahkan kuadrat; faktor luar $22$ dan radikan sisa $1$. Hasil $22$.
15. Kalikan radikan: $3600$. Pisahkan kuadrat; faktor luar $60$ dan radikan sisa $1$. Hasil $60$.
16. Kalikan radikan: $1764$. Pisahkan kuadrat; faktor luar $42$ dan radikan sisa $1$. Hasil $42$.
17. Kalikan radikan: $250$. Pisahkan kuadrat; faktor luar $5$ dan radikan sisa $10$. Hasil $5\sqrt{10}$.
18. Kalikan radikan: $225$. Pisahkan kuadrat; faktor luar $15$ dan radikan sisa $1$. Hasil $15$.
19. Kalikan radikan: $90$. Pisahkan kuadrat; faktor luar $3$ dan radikan sisa $10$. Hasil $3\sqrt{10}$.
20. Kalikan radikan: $294$. Pisahkan kuadrat; faktor luar $7$ dan radikan sisa $6$. Hasil $7\sqrt{6}$.
21. Kalikan radikan: $7 m$. Pisahkan kuadrat; faktor luar $-1$ dan radikan sisa $7 m$. Hasil $-\sqrt{7 m}$.
22. Kalikan radikan: $11 a$. Pisahkan kuadrat; faktor luar $1$ dan radikan sisa $11 a$. Hasil $\sqrt{11 a}$.
23. Kalikan radikan: $32 x$. Pisahkan kuadrat; faktor luar $4$ dan radikan sisa $2 x$. Hasil $4\sqrt{2 x}$.
24. Kalikan radikan: $45 y$. Pisahkan kuadrat; faktor luar $9$ dan radikan sisa $5 y$. Hasil $9\sqrt{5 y}$.
25. Kalikan radikan: $98 p$. Pisahkan kuadrat; faktor luar $7$ dan radikan sisa $2 p$. Hasil $7\sqrt{2 p}$.
26. Kalikan radikan: $a^{2}$. Pisahkan kuadrat; faktor luar $- 2 a$ dan radikan sisa $1$. Hasil $- 2 a$.
27. Kalikan radikan: $x^{4}$. Pisahkan kuadrat; faktor luar $x^{2}$ dan radikan sisa $1$. Hasil $x^{2}$.
28. Kalikan radikan: $y^{12}$. Pisahkan kuadrat; faktor luar $y^{6}$ dan radikan sisa $1$. Hasil $y^{6}$.
29. Kalikan radikan: $m^{3}$. Pisahkan kuadrat; faktor luar $- m$ dan radikan sisa $m$. Hasil $- m\sqrt{m}$.
30. Kalikan radikan: $p^{14}$. Pisahkan kuadrat; faktor luar $p^{7}$ dan radikan sisa $1$. Hasil $p^{7}$.
31. Kalikan radikan: $q^{11}$. Pisahkan kuadrat; faktor luar $q^{5}$ dan radikan sisa $q$. Hasil $q^{5}\sqrt{q}$.
32. Kalikan radikan: $k^{11}$. Pisahkan kuadrat; faktor luar $3 k^{5}$ dan radikan sisa $k$. Hasil $3 k^{5}\sqrt{k}$.
33. Kalikan radikan: $144 m^{7} n^{4}$. Pisahkan kuadrat; faktor luar $12 m^{3} n^{2}$ dan radikan sisa $m$. Hasil $12 m^{3} n^{2}\sqrt{m}$.
34. Kalikan radikan: $180 a^{9} b^{9}$. Pisahkan kuadrat; faktor luar $- 12 a^{4} b^{4}$ dan radikan sisa $5 a b$. Hasil $- 12 a^{4} b^{4}\sqrt{5 a b}$.
35. Kalikan radikan: $600 x^{11} y^{4} z^{10}$. Pisahkan kuadrat; faktor luar $10 x^{5} y^{2} z^{5}$ dan radikan sisa $6 x$. Hasil $10 x^{5} y^{2} z^{5}\sqrt{6 x}$.
36. Kalikan radikan: $294 p^{11} q^{11}$. Pisahkan kuadrat; faktor luar $7 p^{5} q^{5}$ dan radikan sisa $6 p q$. Hasil $7 p^{5} q^{5}\sqrt{6 p q}$.
37. Kalikan radikan: $50 a^{10} b^{14}$. Pisahkan kuadrat; faktor luar $- 5 a^{5} b^{7}$ dan radikan sisa $2$. Hasil $- 5 a^{5} b^{7}\sqrt{2}$.
38. Kalikan radikan: $324 u^{19} v^{4} w$. Pisahkan kuadrat; faktor luar $18 u^{9} v^{2}$ dan radikan sisa $u w$. Hasil $18 u^{9} v^{2}\sqrt{u w}$.
39. Kalikan radikan: $20 m^{10} n^{13} r^{4}$. Pisahkan kuadrat; faktor luar $2 m^{5} n^{6} r^{2}$ dan radikan sisa $5 n$. Hasil $2 m^{5} n^{6} r^{2}\sqrt{5 n}$.
40. Kalikan radikan: $1200 a^{11} b^{14}$. Pisahkan kuadrat; faktor luar $60 a^{5} b^{7}$ dan radikan sisa $3 a$. Hasil $60 a^{5} b^{7}\sqrt{3 a}$.
41. Kalikan radikan: $y^{8}$. Pisahkan kuadrat; faktor luar $y^{4}$ dan radikan sisa $1$. Hasil $y^{4}$.
42. Kalikan radikan: $112 a^{12}$. Pisahkan kuadrat; faktor luar $4 a^{6}$ dan radikan sisa $7$. Hasil $4 a^{6}\sqrt{7}$.
43. Kalikan radikan: $x^{16}$. Pisahkan kuadrat; faktor luar $x^{8}$ dan radikan sisa $1$. Hasil $x^{8}$.
44. Kalikan radikan: $225 m^{7} n^{10}$. Pisahkan kuadrat; faktor luar $15 m^{3} n^{5}$ dan radikan sisa $m$. Hasil $15 m^{3} n^{5}\sqrt{m}$.
45. Kalikan radikan: $648$. Pisahkan kuadrat; faktor luar $18$ dan radikan sisa $2$. Hasil $18\sqrt{2}$.
46. Distribusikan faktor ke kedua suku; hasil masing-masing $6$ dan $\sqrt{15}$. Jadi $6+\left(\sqrt{15}\right)$.
47. Distribusikan faktor ke kedua suku; hasil masing-masing $\sqrt{35}$ dan $-10$. Jadi $\sqrt{35}+\left(-10\right)$.
48. Distribusikan faktor ke kedua suku; hasil masing-masing $14\sqrt{2}$ dan $\sqrt{21}$. Jadi $14\sqrt{2}+\left(\sqrt{21}\right)$.
49. Distribusikan faktor ke kedua suku; hasil masing-masing $2\sqrt{3 x}$ dan $-6\sqrt{x}$. Jadi $2\sqrt{3 x}+\left(-6\sqrt{x}\right)$.
50. Distribusikan faktor ke kedua suku; hasil masing-masing $4 a^{2}$ dan $- a^{4}\sqrt{6}$. Jadi $4 a^{2}+\left(- a^{4}\sqrt{6}\right)$.
51. Distribusikan faktor ke kedua suku; hasil masing-masing $5 m^{4}\sqrt{2}$ dan $m^{2}\sqrt{10}$. Jadi $5 m^{4}\sqrt{2}+\left(m^{2}\sqrt{10}\right)$.
52. Distribusikan faktor ke kedua suku; hasil masing-masing $12 p^{4}\sqrt{q}$ dan $- 18 p^{6}\sqrt{3}$. Jadi $12 p^{4}\sqrt{q}+\left(- 18 p^{6}\sqrt{3}\right)$.
53. Distribusikan faktor ke kedua suku; hasil masing-masing $4 x^{2} y^{2}\sqrt{5 x}$ dan $- 10 x^{2} y\sqrt{11 x y}$. Jadi $4 x^{2} y^{2}\sqrt{5 x}+\left(- 10 x^{2} y\sqrt{11 x y}\right)$.
54. Distribusikan faktor ke kedua suku; hasil masing-masing $12 u^{2}\sqrt{u}$ dan $3 u v\sqrt{10 v}$. Jadi $12 u^{2}\sqrt{u}+\left(3 u v\sqrt{10 v}\right)$.
55. Distribusikan faktor ke kedua suku; hasil masing-masing $4$ dan $-6$. Jadi $-2$.
56. Distribusikan faktor ke kedua suku; hasil masing-masing $6$ dan $18$. Jadi $24$.
57. Radikan hasil bagi $25$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $5$ dan radikan sisa $1$. Hasil $5$. Penyebut asli tetap bukan nol.
58. Radikan hasil bagi $9$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $3$ dan radikan sisa $1$. Hasil $3$. Penyebut asli tetap bukan nol.
59. Radikan hasil bagi $12$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $2$ dan radikan sisa $3$. Hasil $2\sqrt{3}$. Penyebut asli tetap bukan nol.
60. Radikan hasil bagi $6$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $1$ dan radikan sisa $6$. Hasil $\sqrt{6}$. Penyebut asli tetap bukan nol.
61. Radikan hasil bagi $\frac{100}{9}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{10}{3}$ dan radikan sisa $1$. Hasil $\frac{10}{3}$. Penyebut asli tetap bukan nol.
62. Radikan hasil bagi $9$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $3$ dan radikan sisa $1$. Hasil $3$. Penyebut asli tetap bukan nol.
63. Radikan hasil bagi $16$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $4$ dan radikan sisa $1$. Hasil $4$. Penyebut asli tetap bukan nol.
64. Radikan hasil bagi $\frac{32}{3}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $- \frac{4}{3}$ dan radikan sisa $6$. Hasil $- \frac{4}{3}\sqrt{6}$. Penyebut asli tetap bukan nol.
65. Radikan hasil bagi $\frac{49}{5}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{7}{5}$ dan radikan sisa $5$. Hasil $\frac{7}{5}\sqrt{5}$. Penyebut asli tetap bukan nol.
66. Radikan hasil bagi $\frac{3}{11}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{1}{11}$ dan radikan sisa $33$. Hasil $\frac{1}{11}\sqrt{33}$. Penyebut asli tetap bukan nol.
67. Radikan hasil bagi $\frac{12}{7}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{2}{7}$ dan radikan sisa $21$. Hasil $\frac{2}{7}\sqrt{21}$. Penyebut asli tetap bukan nol.
68. Radikan hasil bagi $\frac{225}{49}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{15}{7}$ dan radikan sisa $1$. Hasil $\frac{15}{7}$. Penyebut asli tetap bukan nol.
69. Radikan hasil bagi $\frac{169}{81}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{13}{9}$ dan radikan sisa $1$. Hasil $\frac{13}{9}$. Penyebut asli tetap bukan nol.
70. Radikan hasil bagi $\frac{64}{121}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{8}{11}$ dan radikan sisa $1$. Hasil $\frac{8}{11}$. Penyebut asli tetap bukan nol.
71. Radikan hasil bagi $\frac{5}{18}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{1}{6}$ dan radikan sisa $10$. Hasil $\frac{1}{6}\sqrt{10}$. Penyebut asli tetap bukan nol.
72. Radikan hasil bagi $\frac{7}{16}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $- \frac{1}{4}$ dan radikan sisa $7$. Hasil $- \frac{1}{4}\sqrt{7}$. Penyebut asli tetap bukan nol.
73. Radikan hasil bagi $\frac{98}{27}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{7}{9}$ dan radikan sisa $6$. Hasil $\frac{7}{9}\sqrt{6}$. Penyebut asli tetap bukan nol.
74. Radikan hasil bagi $\frac{17}{36}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{1}{6}$ dan radikan sisa $17$. Hasil $\frac{1}{6}\sqrt{17}$. Penyebut asli tetap bukan nol.
75. Radikan hasil bagi $\frac{18}{125}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{3}{25}$ dan radikan sisa $10$. Hasil $\frac{3}{25}\sqrt{10}$. Penyebut asli tetap bukan nol.
76. Radikan hasil bagi $\frac{32}{45}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{4}{15}$ dan radikan sisa $10$. Hasil $\frac{4}{15}\sqrt{10}$. Penyebut asli tetap bukan nol.
77. Radikan hasil bagi $\frac{9}{7}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{3}{7}$ dan radikan sisa $7$. Hasil $\frac{3}{7}\sqrt{7}$. Penyebut asli tetap bukan nol.
78. Radikan hasil bagi $\frac{121}{50}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{11}{10}$ dan radikan sisa $2$. Hasil $\frac{11}{10}\sqrt{2}$. Penyebut asli tetap bukan nol.
79. Radikan hasil bagi $\frac{1}{3}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{1}{3}$ dan radikan sisa $3$. Hasil $\frac{1}{3}\sqrt{3}$. Penyebut asli tetap bukan nol.
80. Radikan hasil bagi $36 m^{6}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $6 m^{3}$ dan radikan sisa $1$. Hasil $6 m^{3}$. Penyebut asli tetap bukan nol.
81. Radikan hasil bagi $25 x^{6}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $5 x^{3}$ dan radikan sisa $1$. Hasil $5 x^{3}$. Penyebut asli tetap bukan nol.
82. Radikan hasil bagi $36 a^{8}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $6 a^{4}$ dan radikan sisa $1$. Hasil $6 a^{4}$. Penyebut asli tetap bukan nol.
83. Radikan hasil bagi $25 y^{6}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $- 5 y^{3}$ dan radikan sisa $1$. Hasil $- 5 y^{3}$. Penyebut asli tetap bukan nol.
84. Radikan hasil bagi $16 p^{5}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $4 p^{2}$ dan radikan sisa $p$. Hasil $4 p^{2}\sqrt{p}$. Penyebut asli tetap bukan nol.
85. Radikan hasil bagi $49 q^{11}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $7 q^{5}$ dan radikan sisa $q$. Hasil $7 q^{5}\sqrt{q}$. Penyebut asli tetap bukan nol.
86. Radikan hasil bagi $9 a^{4} b^{4} c^{2}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $3 a^{2} b^{2} c$ dan radikan sisa $1$. Hasil $3 a^{2} b^{2} c$. Penyebut asli tetap bukan nol.
87. Radikan hasil bagi $36 x^{9} y^{6}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $6 x^{4} y^{3}$ dan radikan sisa $x$. Hasil $6 x^{4} y^{3}\sqrt{x}$. Penyebut asli tetap bukan nol.
88. Radikan hasil bagi $11 m^{11} n^{5}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $- m^{5} n^{2}$ dan radikan sisa $11 m n$. Hasil $- m^{5} n^{2}\sqrt{11 m n}$. Penyebut asli tetap bukan nol.
89. Radikan hasil bagi $16 p^{7} q^{9}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $4 p^{3} q^{4}$ dan radikan sisa $p q$. Hasil $4 p^{3} q^{4}\sqrt{p q}$. Penyebut asli tetap bukan nol.
90. Radikan hasil bagi $\frac{b}{7}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{1}{7}$ dan radikan sisa $7 b$. Hasil $\frac{1}{7}\sqrt{7 b}$. Penyebut asli tetap bukan nol.
91. Radikan hasil bagi $\frac{13 x}{5}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{1}{5}$ dan radikan sisa $65 x$. Hasil $\frac{1}{5}\sqrt{65 x}$. Penyebut asli tetap bukan nol.
92. Radikan hasil bagi $\frac{3 a^{5} b^{3}}{14}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{a^{2} b}{14}$ dan radikan sisa $42 a b$. Hasil $\frac{a^{2} b}{14}\sqrt{42 a b}$. Penyebut asli tetap bukan nol.
93. Radikan hasil bagi $\frac{5 m^{5}}{8 n^{4}}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $- \frac{m^{2}}{4 n^{2}}$ dan radikan sisa $10 m$. Hasil $- \frac{m^{2}}{4 n^{2}}\sqrt{10 m}$. Penyebut asli tetap bukan nol.
94. Radikan hasil bagi $\frac{45 a^{2} b^{9}}{32}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{3 a b^{4}}{8}$ dan radikan sisa $10 b$. Hasil $\frac{3 a b^{4}}{8}\sqrt{10 b}$. Penyebut asli tetap bukan nol.
95. Radikan hasil bagi $\frac{3}{5 u^{3}}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{1}{5 u^{2}}$ dan radikan sisa $15 u$. Hasil $\frac{1}{5 u^{2}}\sqrt{15 u}$. Penyebut asli tetap bukan nol.
96. Radikan hasil bagi $\frac{8 v^{2}}{27 w^{5}}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{2 v}{9 w^{3}}$ dan radikan sisa $6 w$. Hasil $\frac{2 v}{9 w^{3}}\sqrt{6 w}$. Penyebut asli tetap bukan nol.
97. Radikan hasil bagi $\frac{2 m^{9} p^{4} q^{5}}{a^{7} b^{11}}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{m^{4} p^{2} q^{2}}{a^{4} b^{6}}$ dan radikan sisa $2 a b m q$. Hasil $\frac{m^{4} p^{2} q^{2}}{a^{4} b^{6}}\sqrt{2 a b m q}$. Penyebut asli tetap bukan nol.
98. Radikan hasil bagi $\frac{3 x y^{8}}{16 z^{7}}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $- \frac{y^{4}}{4 z^{4}}$ dan radikan sisa $3 x z$. Hasil $- \frac{y^{4}}{4 z^{4}}\sqrt{3 x z}$. Penyebut asli tetap bukan nol.
99. Kalikan dengan konjugat $5-\sqrt{7}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $18$. Hasil $\frac{5-\sqrt{7}}{6}$.
100. Kalikan dengan konjugat $6+\sqrt{11}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $25$. Hasil $\frac{24+4\sqrt{11}}{25}$.
101. Kalikan dengan konjugat $7-\sqrt{13}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $36$. Hasil $\frac{35-5\sqrt{13}}{36}$.
102. Kalikan dengan konjugat $\sqrt{2}-\sqrt{7}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-5$. Hasil $\frac{-6\sqrt{2}+6\sqrt{7}}{5}$.
103. Kalikan dengan konjugat $\sqrt{11}+\sqrt{5}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $6$. Hasil $\frac{7\sqrt{11}+7\sqrt{5}}{6}$.
104. Kalikan dengan konjugat $\sqrt{3}+2 \sqrt{2}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-5$. Hasil $\frac{-\sqrt{3}-2\sqrt{2}}{5}$.
105. Kalikan dengan konjugat $2 \sqrt{3}-\sqrt{7}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $5$. Hasil $\frac{2\sqrt{3}-\sqrt{7}}{1}$.
106. Kalikan dengan konjugat $\sqrt{3}+\sqrt{11}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-8$. Hasil $\frac{-3\sqrt{6}-3\sqrt{22}}{8}$.
107. Kalikan dengan konjugat $\sqrt{5}-\sqrt{13}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-8$. Hasil $\frac{-\sqrt{10}+\sqrt{26}}{2}$.
108. Kalikan dengan konjugat $\sqrt{7}+\sqrt{2}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $5$. Hasil $\frac{3\sqrt{35}+3\sqrt{10}}{5}$.
109. Kalikan dengan konjugat $11-\sqrt{10}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $111$. Hasil $\frac{11-\sqrt{10}}{37}$.
110. Kalikan dengan konjugat $4+\sqrt{17}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-1$. Hasil $\frac{-8-2\sqrt{17}}{1}$.
111. Kalikan dengan konjugat $\sqrt{7}+\sqrt{3}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $4$. Hasil $\frac{\sqrt{14}+\sqrt{6}}{2}$.
112. Kalikan dengan konjugat $\sqrt{15}-\sqrt{6}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $9$. Hasil $\frac{2\sqrt{5}-2\sqrt{2}}{3}$.
113. Kalikan dengan konjugat $2 \sqrt{2}+\sqrt{3}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $5$. Hasil $\frac{2\sqrt{14}+\sqrt{21}}{5}$.
114. Kalikan dengan konjugat $3-\sqrt{10}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-1$. Hasil $\frac{-15+5\sqrt{10}}{1}$.
115. Kalikan dengan konjugat $\sqrt{2}+5$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-23$. Hasil $\frac{-6\sqrt{2}-30}{23}$.
116. Kalikan dengan konjugat $\sqrt{6}-7$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-43$. Hasil $\frac{-4\sqrt{6}+28}{43}$.
117. Kalikan dengan konjugat $3 \sqrt{2}+\sqrt{11}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $7$. Hasil $\frac{6\sqrt{10}+2\sqrt{55}}{7}$.
118. Kalikan dengan konjugat $\sqrt{5}-2 \sqrt{3}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-7$. Hasil $\frac{-\sqrt{15}+6}{7}$.
119. $m\ge-5$ karena pangkat kedua ganjil. Hasil $(m+5)^4\sqrt{m+5}$. Kuadrat kedua sisi $(m+5)^9$, dan keduanya nonnegatif pada domain.
120. $p-q\ge0$. Hasil $\sqrt{36(p-q)^{12}}=6(p-q)^6$. Bentuk akhir tidak memperluas domain asal.
121. $\sqrt{144a^7(b+3)^{11}}=12a^3(b+3)^5\sqrt{a(b+3)}$.
122. $\sqrt{x^{4n+6}}=x^{2n+3}$. Uji pangkat total dan tanda.
123. $y^{5n+1}$, karena pangkat total $10n+2$.
124. Domain asal x≥7. Hasil $\sqrt{x^2-6x-7}$ pada domain tersebut. Untuk x≤−1, produk radikan nonnegatif tetapi kedua akar asal tidak semuanya real.
125. $10m^3n^3-4m^4n^2\sqrt{15n}$; distribusi ke dua suku, produk radikan masing-masing $100m^6n^6$ dan $60m^8n^5$.
126. $x>5$ agar penyebut akar positif. Hasil $\sqrt{9(x-5)^6}=3(x-5)^3$ pada domain tersebut.
127. $\sqrt{x^{2n+2}}=x^{n+1}$. x>0 menjaga penyebut tidak nol, termasuk n=0.
128. $\sqrt{a^{2n-6}}=a^{n-3}$. Pangkat selisih nonnegatif pada n≥3; bila n lebih kecil, pembagian tetap mungkin untuk basis a>0 tetapi sisa pangkat negatif.
129. Pembilang 0, denominator memerlukan p>1/7. Nilai 0 hanya pada domain tersebut.
130. Faktor $(x+2)(x-6)$; x+2>0 dan hasil radikan tak negatif berarti x≥6. Hasil $\sqrt{x-6}$ pada domain tersebut.
131. $(3x+1)(x-1)$; domain x>1; hasil $\sqrt{3x+1}$. Batas x=1 dilarang walaupun hasil akhir real.
132. Domain a>4. Hasil $\sqrt{(a+9)(a-4)}/(a-4)=\sqrt{a^2+5a-36}/(a-4)$.
133. $\sqrt{5(p-q)^6(r+s)^3}=|p-q|^3(r+s)\sqrt{5(r+s)}$ pada domain tersebut.
134. x≥0,x≠1/5. Hasil $2(1+\sqrt{5x})/(1-5x)$. Konjugat positif sehingga tidak ada cabang tambahan.
135. Domain x≥0. Jika x≠4/3, hasil $7(2-\sqrt{3x})/(4-3x)$. Bila x=4/3, original $7/4$; bentuk rasionalisasi 0/0 dan tidak boleh dipakai.
136. x≥0,x≠7/2. Hasil $(\sqrt{35x}+x\sqrt{10})/(7-2x)$.
137. Domain y>0; $(3\sqrt{2y})/(\sqrt{2y})=3$. Menarik faktor bersama lebih mudah daripada konjugat.
138. Domain tambahan 2ab≠9. Numerator awal $ab^2\sqrt{14ab}$. Hasil $(3ab^2\sqrt{14ab}+2a^2b^3\sqrt7)/(9-2ab)$.
139. x≥−7/2,x≠1. Kalikan konjugat jumlah, pembilang menjadi 2(x−1). Hasil $2/(\sqrt{2x+7}+3)$ pada domain asal.
140. Syarat x+h≥0,x−h≥0. Konjugat jumlah tidak nol pada h≠0. Hasil $2/(\sqrt{x+h}+\sqrt{x-h})$ pada domain asal.
141. Konjugat denominator $\sqrt{x+2}-\sqrt x$ positif; kalikan kedua bagian. Hasil $\frac{(\sqrt{x+2}-\sqrt x)^2}{2}=x+1-\sqrt{x(x+2)}$, domain x≥0.
142. Konjugat numerator denominator yang sama, nonnol; hasil $4/(\sqrt{u+4}-\sqrt u)^2$. Ini menghilangkan radikal dari pembilang, bukan sekaligus denominator. Jika ingin denominator rasional, pilih tujuan lain; nilai tetap sama.
143. $(7p^3q^2+6r)(7p^3q^2-6r)$.
144. $(5-5)/(2-(-8))=0$; garis horizontal.
145. Batalkan faktor yang nonnol pada domain asal, hasil $2/(x+3)$, dengan x≠5,−1,−3,3,0. Tidak boleh menambahkan kembali titik yang dikeluarkan.
146. $4|a|^5b^2|c|^7$.
147. $5xy^4z^3\sqrt{3xy}$.
148. $a^7b^{10}$, denominator asli a,b≠0.
149. Tidak ada solusi; batas bawah −5 lebih besar daripada batas atas −12.
150. (0,−3),(2,0),(4,3), dan (−2,−6); tarik garis lurus melalui titik-titik. Kemiringan 3/2, potong y −3 dan x 2.
151. Tidak. Ini akar utama nonnegatif; persamaan $t^2=x$ memiliki dua solusi jika x>0 dan satu bila x=0.
152. $\sqrt{(p-9)^2}=|p-9|$. Jika p≥9, hasil p−9.

## 12. Evaluasi penguasaan (25 soal)

Kerjakan tanpa melihat pembahasan. Nomor 1–6 produk/distribusi; 7–10 pembagian; 11–13 konjugat angka; 14–25 pangkat simbolik, tanda, domain, konjugat variabel, rasionalisasi pembilang dan review. Target 21/25, wajib benar 15,16,17,18,20,25 karena menguji domain awal dan kesahihan konjugat; pembaca yang belum dapat menyatakan syarat harus mengulang §3–§8.

1. Kalikan dan sederhanakan $-1\sqrt{7}\cdot \sqrt{18}$ dengan peubah nonnegatif.
2. Kalikan dan sederhanakan $-1\sqrt{81}\cdot \sqrt{12}$ dengan peubah nonnegatif.
3. Kalikan dan sederhanakan $-1\sqrt{24}\cdot \sqrt{50}$ dengan peubah nonnegatif.
4. Kalikan dan sederhanakan $3\sqrt{12 m^{3} n^{7}}\cdot \sqrt{27 m^{5} n}$ dengan peubah nonnegatif.
5. Kalikan dan sederhanakan $\sqrt{4 a^{5}}\cdot \sqrt{3 a^{7}}\cdot \sqrt{5 b^{6}}$ dengan peubah nonnegatif.
6. Kembangkan dan sederhanakan $\sqrt{5 p^{3}}\left(\sqrt{20 p}-2\sqrt{3 p^{7}}\right)$ (semua peubah nonnegatif).
7. Bagi dan sederhanakan $\frac{\sqrt{125 x^{13}}}{\sqrt{5 x^{7}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
8. Bagi dan sederhanakan $\frac{\sqrt{60 a^{4} b^{9}}}{\sqrt{7 a b^{4}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
9. Bagi dan sederhanakan $\frac{\sqrt{25}}{\sqrt{14}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
10. Bagi dan sederhanakan $\frac{\sqrt{18 m^{3}}}{\sqrt{5 m^{8} n^{5}}}$ (semua peubah yang ada di penyebut positif, lainnya nonnegatif).
11. Rasionalkan penyebut $\frac{5}{6+\sqrt{13}}$.
12. Rasionalkan penyebut $\frac{7}{\sqrt{11}-3}$.
13. Rasionalkan penyebut $\frac{3 \sqrt{2}}{\sqrt{5}+\sqrt{7}}$.
14. Dengan n≥1 integer dan x>0, hitung $\sqrt{x^{3n+2}}\sqrt{x^{n+6}}$.
15. Kalikan $\sqrt{x-3}\sqrt{x+4}$ dengan domain asal.
16. Sederhanakan $\frac{\sqrt{u^2-9u+20}}{\sqrt{u-4}}$.
17. Tentukan nilai dan domain $\frac{\sqrt{m(m+7)-m^2-7m}}{\sqrt{2m+1}}$.
18. Rasionalkan $\frac{\sqrt{3p}}{1+\sqrt{3p}}$ untuk p≥0, termasuk titik konjugat nol.
19. Rasionalkan $\frac{\sqrt{14x}}{\sqrt7-\sqrt{2x}}$ dan nyatakan domain.
20. Rasionalkan pembilang $\frac{\sqrt{2x+5}-3}{x-2}$.
21. Review operasi rasional: $\frac{3x(x-4)}{(x-4)(x+2)}\cdot\frac{x+2}{x^2-9}\div\frac{x}{x-3}$.
22. Review pertidaksamaan majemuk: $-6\le4-2x\le-19$.
23. Review grafik $y=-\frac23x+3$: sebut tiga titik dan tanda kemiringan.
24. Review sederhanakan $\sqrt{(w-5)^2}$ untuk w real bebas, dan nyatakan akar utama.
25. Buktikan mengapa mengalikan konjugat selisih pada denominator jumlah memerlukan kasus khusus ketika kedua komponennya sama.

## 13. Pembahasan evaluasi (buka sesudah selesai)

1. Kalikan radikan: $126$. Pisahkan kuadrat; faktor luar $-3$ dan radikan sisa $14$. Hasil $-3\sqrt{14}$.
2. Kalikan radikan: $972$. Pisahkan kuadrat; faktor luar $-18$ dan radikan sisa $3$. Hasil $-18\sqrt{3}$.
3. Kalikan radikan: $1200$. Pisahkan kuadrat; faktor luar $-20$ dan radikan sisa $3$. Hasil $-20\sqrt{3}$.
4. Kalikan radikan: $324 m^{8} n^{8}$. Pisahkan kuadrat; faktor luar $54 m^{4} n^{4}$ dan radikan sisa $1$. Hasil $54 m^{4} n^{4}$.
5. Kalikan radikan: $60 a^{12} b^{6}$. Pisahkan kuadrat; faktor luar $2 a^{6} b^{3}$ dan radikan sisa $15$. Hasil $2 a^{6} b^{3}\sqrt{15}$.
6. Distribusikan faktor ke kedua suku; hasil masing-masing $10 p^{2}$ dan $- 2 p^{5}\sqrt{15}$. Jadi $10 p^{2}+\left(- 2 p^{5}\sqrt{15}\right)$.
7. Radikan hasil bagi $25 x^{6}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $5 x^{3}$ dan radikan sisa $1$. Hasil $5 x^{3}$. Penyebut asli tetap bukan nol.
8. Radikan hasil bagi $\frac{60 a^{3} b^{5}}{7}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{2 a b^{2}}{7}$ dan radikan sisa $105 a b$. Hasil $\frac{2 a b^{2}}{7}\sqrt{105 a b}$. Penyebut asli tetap bukan nol.
9. Radikan hasil bagi $\frac{25}{14}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{5}{14}$ dan radikan sisa $14$. Hasil $\frac{5}{14}\sqrt{14}$. Penyebut asli tetap bukan nol.
10. Radikan hasil bagi $\frac{18}{5 m^{5} n^{5}}$. Ekstraksi kuadrat dan rasionalisasi menghasilkan faktor luar $\frac{3}{5 m^{3} n^{3}}$ dan radikan sisa $10 m n$. Hasil $\frac{3}{5 m^{3} n^{3}}\sqrt{10 m n}$. Penyebut asli tetap bukan nol.
11. Kalikan dengan konjugat $6-\sqrt{13}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $23$. Hasil $\frac{30-5\sqrt{13}}{23}$.
12. Kalikan dengan konjugat $\sqrt{11}+3$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $2$. Hasil $\frac{7\sqrt{11}+21}{2}$.
13. Kalikan dengan konjugat $\sqrt{5}-\sqrt{7}$ pada pembilang dan penyebut. Penyebut sebelum menyederhanakan koefisien $-2$. Hasil $\frac{-3\sqrt{10}+3\sqrt{14}}{2}$.
14. $\sqrt{x^{4n+8}}=x^{2n+4}$.
15. x≥3; hasil $\sqrt{x^2+x-12}$ pada domain itu, bukan semua x yang membuat produk radikan nonnegatif.
16. $(u-4)(u-5)$ dan denom radikan positif mengharuskan u>4; radikan numerator nonnegatif memaksa u≥5. Hasil $\sqrt{u-5}$ dengan u≥5.
17. 0 hanya pada m>−1/2, karena denominator asal harus positif.
18. Untuk p≠1/3, $(\sqrt{3p}-3p)/(1-3p)$. Bila p=1/3, nilai asli 1/2; bentuk rasionalisasi tadi tidak terdefinisi.
19. x≥0,x≠7/2. Hasil $(7\sqrt{2x}+2x\sqrt7)/(7-2x)$.
20. x≥−5/2,x≠2. Kalikan konjugat; hasil $2/(\sqrt{2x+5}+3)$.
21. Hasil $3/(x+3)$, domain asal x≠4,−2,−3,3,0.
22. Himpunan kosong, karena −6>−19.
23. (0,3),(3,1),(−3,5). Kemiringan −2/3; garis turun dari kiri ke kanan.
24. $|w-5|$, nonnegatif; tidak sama dengan w−5 jika w<5.
25. Jika A=B>0, denominator A+B=2A tidak nol, namun konjugat A−B=0. Mengalikan dengan 0/0 tidak sah; evaluasi denominator asal secara langsung pada cabang kesamaan.

## 14. Ringkasan dan arah berikutnya

- Produk dua akar dari radikan nonnegatif adalah akar produk; hasil bagi akar membutuhkan denominator radikan positif. Membalik arah identitas memilih bentuk yang efisien, tetapi tidak memperluas domain.
- Faktor angka luar dan tanda tetap di luar; distribusi perkalian ke jumlah/selisih kemudian simplifikasi tiap produk. Jangan mendistribusikan akar ke jumlah.
- Faktor polinomial di bawah radikal dapat membantu dalam pembagian; semua pengecualian domain awal dipertahankan, termasuk pembilang nol dan denominator akar nol/negatif.
- Konjugat dari $A+B$ ialah $A-B$, hasil kali selisih kuadrat. Mulai dari persamaan yang tepat dan kalikan pembilang serta denominator dengan angka nonnol yang sama. Bila konjugat nol tetapi denominator asal nonnol, evaluasi cabang itu dari bentuk asal.
- Rasionalkan numerator maupun denominator sesuai tujuan. Pembatalan perubahan radikal harus dibuktikan, bukan dihafal.

**Jejak audit.** R2 §9.4.1–9.4.5: sifat produk dua arah, simplify-first/multiply-first, angka/koefisien/tanda, banyak peubah, kelompok, distribusi (contoh 9.34–9.36 visual) dan praktik. §9.4.6–9.4.7: seluruh keluarga angka, peubah, kuadrat, pangkat tinggi/kelompok, tiga akar dan indeks simbolik, distribusi dengan plus/minus dan kelima review. R2 §9.5.1–9.5.5: hasil bagi dua arah, rasionalisasi denominator satu akar, angka/pecahan/peubah/kelompok, polinomial faktorisasi dan indeks; §9.5.6–9.5.8: konjugat, denominator binomial, numerator angka/radikal, peubah dan praktik; §9.5.9–9.5.10: seluruh keluarga quotient, denominator monomial/polinomial, numerator nol, dua akar/konstanta serta banyak peubah, kelima review termasuk pertidaksamaan majemuk kosong dan grafik slope-intercept.

Domain penyebut, cabang konjugat nol (termasuk 9.338,9.340), pembilang dan denominator rasionalisasi R1, pembagian/produk campuran serta bukti berasal dari pengembangan orisinal. 152 latihan, 25 evaluasi, 177 pembahasan terpisah. 131 pemeriksaan simbolik tepat (dekomposisi akar koefisien/pangkat vs SymPy), 393 substitusi, 23 cek konjugat, 58 pemeriksaan formula narasi/manual (identitas eksak atau substitusi eksak pada domain), 19 instansiasi indeks. Soal domain/konsep dipertimbangkan terpisah.

Berikutnya Bab 3.3 C, R2 §9.6: jumlah dan selisih akar, distribusi, bentuk sejenis, produk binomial dan kuadrat, serta bentuk umum a+b√d dan invers/produk/rasionalisasi R1. Lalu 3.4 (§9.7) persamaan akar dengan seluruh latihan R1 yang tersisa dan E9. Jangan menutup R1 3 §2 sampai seluruh cakupannya benar-benar terbukti.
