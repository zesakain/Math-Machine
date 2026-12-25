# Bab 2.1 B — Operasi integer, perubahan lebar dan batas aritmetika mesin

Sebuah kata delapan bit bisa menyatakan -1 atau 255. Jika kita memperluasnya menjadi enam belas bit, pola apa yang harus ditambahkan? Jika dua bilangan bertanda dikalikan, bagaimana menentukan apakah hasil masih muat? Dan mengapa pembagian integer di perangkat RISC-V bisa mempunyai hasil kasus khusus yang tidak boleh diasumsikan berlaku bagi program C?

Bab ini menghubungkan aritmetika modulo dengan pola bit, lebar komputasi, konversi dan kontrak operasi. Contoh lebar kecil dipakai agar seluruh langkah dapat diperiksa dengan tangan.

**Prasyarat.** Bab 1 sistem radix serta RDI02.01–05, yaitu interpretasi unsigned dan komplemen dua, kalkulasi modulo, dan dasar limpahan.

**Sumber.** K19 [RISC-V Unprivileged ISA, edisi 20240411](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), RV32I §§1.4.1–1.4.2, 1.5.2 termasuk perbandingan, pergeseran, operasi register dan contoh pemeriksaan overflow; [M Extension v2.0](https://docs.riscv.org/reference/isa/v20240411/unpriv/m-st-ext.html), §§12.1–12.2, perkalian lebar penuh/separuh, pembagian menuju nol dan hasil khusus. K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), draf 1 April 2023, §§6.2.5, 6.2.6.2, 6.3.1.1, 6.3.1.3, 6.5, 6.5.5, 6.5.7; ini bukan teks standar final semua edisi C. K6 [Mathematics for Computer Science, MIT 2015](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), Ch8 khususnya §§8.7, 8.9 pp271–272, dan algoritma Euclid §8.2.2. Semua contoh, model bit kecil, dan latihan disusun baru; tidak ada klaim pengujian perangkat RISC-V atau eksekusi kompilator C.

## RDI02.06 — Perluasan tanda, zero extension dan penyempitan

### Dua tafsir kata bit

Untuk kata n-bit, tafsir unsigned adalah U dalam rentang 0 sampai $2^n-1$.

Tafsir komplemen dua dapat dihitung:

```math
S_n(U)=
\begin{cases}
U,&U<2^{n-1},\\
U-2^n,&U\ge2^{n-1}.
\end{cases}
```

Kedua tafsir memakai bit yang sama, tetapi makna berbeda jika bit tertinggi 1.

Contoh kata 11010101 mempunyai U=213 karena:

```math
U=128+64+16+4+1=213.
```

Sementara tafsir signed:

```math
S_8(U)=213-256=-43.
```

Jika memperbesar lebar dari delapan ke enam belas bit, kita harus memilih tafsir mana yang hendak dipertahankan.

### Zero extension

Zero extension berarti menyisipkan bit 0 pada posisi tinggi untuk memperluas kata tanpa mengubah nilai unsigned.

Contoh:

```math
11010101_2\longrightarrow0000000011010101_2.
```

Nilai unsigned tetap 213. Jika hasil 16-bit ditafsirkan signed, ia juga +213, bukan -43.

### Sign extension

Sign extension berarti memperluas kata komplemen dua dengan menyalin bit tanda ke posisi tinggi tambahan. Untuk 11010101, hasil 16-bit:

```math
1111111111010101_2.
```

Word heksadesimal 0xFFD5. Nilai unsigned $65536-43=65493$, tetapi nilai signed tetap -43.

**Bukti.** Misalkan n-bit unsigned U dengan bit tanda t. Jika diperluas menjadi m bit, m>n, nilai unsigned setelah penyalinan tanda adalah:

```math
U'=U+t(2^m-2^n).
```

Karena t juga menjadi bit tanda m-bit:

```math
S_m(U')=U'-t2^m
=U-t2^n=S_n(U).
```

Bukti ini berlaku baik untuk t=0 maupun t=1.

Perluasan tanda bukan berarti mengubah tanda matematis. Ia mempertahankan nilai bertanda dengan menyesuaikan representasi untuk lebar baru.

### Penyempitan

Narrowing atau penyempitan mengurangi lebar kata. Jika kita memilih model yang mempertahankan m bit paling rendah dari n bit, m<n, pola hasil adalah:

```math
U'=U\bmod2^m.
```

Sebagai contoh, 0x01D3 (467) dipersempit menjadi delapan bit:

```math
467\bmod256=211.
```

Pola 0xD3. Tafsir signed menjadi -45.

Dalam model ini, nilai dipertahankan tepat jika nilai asal dapat direpresentasikan pada format tujuan dengan interpretasi relevan. Jika kata yang diperluas tanda dari delapan bit kemudian dipersempit ke delapan bit, pola mentah asal dikembalikan.

Jangan menganggap penyempitan nilai signed di luar rentang adalah wrap universal. Pada K23 N3096 §6.3.1.3, konversi integer ke unsigned di luar rentang dilakukan modulo lebar tipe tujuan. Jika tujuan signed tidak mampu mewakili nilai, hasil atau sinyal ditentukan implementasi. Ini berbeda dari operasi memotong field bit dalam model kita.

### Immediate RISC-V dan lebar

Register integer RV32I menyimpan 32 bit. Bilangan konstan yang ditempatkan dalam instruction field disebut immediate. Ukuran field lebih kecil dari register untuk banyak bentuk instruksi.

K19 §1.4.1 menjelaskan ADDI memakai immediate biasa 12-bit yang diperluas tanda sebelum penjumlahan 32-bit. Pola immediate 0xFFF dengan interpretasi 12-bit memiliki nilai -1, bukan 4095.

SLTIU melakukan perluasan tanda immediate terlebih dahulu, baru membandingkan hasil sebagai unsigned. Jadi immediate dengan bit tanda 1 dapat menghasilkan nilai unsigned besar setelah perluasan. Instruksi pergeseran konstan mempunyai field shift khusus; jangan memakai aturan immediate penjumlahan untuk menafsirkan semua bagian pengkodean instruksi.

**Epistemologi.** Bukti sign extension di atas benar untuk komplemen dua. Penerapannya pada instruksi tertentu bergantung spesifikasi arsitektur yang telah dibaca, bukan nama operator yang mirip pada bahasa lain.

**Sumber.** K19 RV32I §1.4.1; K23 N3096 §§6.2.6.2, 6.3.1.1, 6.3.1.3. Model pemotongan bit dibuat baru.

## RDI02.07 — Perbandingan signed/unsigned dan pergeseran

### Perbandingan tergantung tafsir

Anggap dua kata delapan bit:

```math
a=11111100_2,\qquad b=00000010_2.
```

Unsigned a=252 dan b=2, sehingga a>b. Signed a=-4 dan b=2, sehingga a<b.

Perbandingan kesamaan bit a=b tidak berubah antara kedua tafsir bila kedua operand lebar sama. Tetapi relasi kurang-dari perlu mengetahui interpretasi.

Pada RV32I, SLT membandingkan register sebagai signed, SLTU sebagai unsigned, dan keduanya menulis 1 atau 0. Pada perintah cabang, BLT dan BLTU berbeda tafsir, BGE dan BGEU juga demikian. BEQ dan BNE menentukan sama atau berbeda.

### Perbandingan campuran pada bahasa C

Model register fixed-width tidak memberikan aturan konversi tipe bahasa C.

Dalam draf WG14 N3096, integer promotion untuk tipe standar dengan rank yang sesuai mengusahakan nilai tetap: ke int jika dapat memuat seluruh nilai tipe asal, jika tidak ke unsigned int. Setelah promosi, konversi aritmetika biasa dapat memilih tipe bersama sesuai rank dan rentang.

Contoh asumsi: int dan unsigned int sama-sama 32-bit. Bandingkan int -1 dengan unsigned int 1. Karena rank sama dan salah satunya unsigned, -1 dikonversi ke unsigned int, yaitu $2^{32}-1$. Maka perbandingan kurang-dari memberikan false dalam kasus ini.

Namun jika operand memiliki tipe lebih lebar yang dapat mewakili seluruh nilai unsigned yang dipasangkan, aturan konversinya bisa berbeda. Jangan menganggap semua pencampuran signed dan unsigned otomatis memilih satu tipe dengan nama sama.

### Pergeseran kiri

Pergeseran kiri logis sebanyak k, pada kata n-bit, mengisi posisi rendah yang kosong dengan nol dan membuang bit yang melampaui posisi n-1.

Untuk unsigned, model matematisnya:

```math
U'=(U2^k)\bmod2^n.
```

Misalkan n=8, U=0b00110110=54, k=2.

```math
54\cdot4=216.
```

216 terwakili sebagai unsigned 8-bit (0xD8). Bila ditafsir signed hasilnya -40, walau nilai asal +54.

Jika perkalian oleh pangkat dua tidak muat dalam rentang bertanda yang dimaksud, pergeseran bit tidak bisa diperlakukan sebagai perkalian signed eksak.

### Pergeseran kanan logis

Pergeseran kanan logis mengisi posisi tinggi kosong dengan nol.

Untuk unsigned:

```math
U'=\left\lfloor\frac{U}{2^k}\right\rfloor.
```

Ambil kata 11110011 (243), k=2:

```math
\lfloor243/4\rfloor=60.
```

Pola hasil 00111100.

### Pergeseran kanan aritmetis

Pergeseran kanan aritmetis menyalin bit tanda ke posisi tinggi yang kosong. Untuk komplemen dua, nilai signed hasil sama dengan floor dari pembagian oleh pangkat dua jika k berada antara 0 dan n-1.

```math
S'=\left\lfloor\frac S{2^k}\right\rfloor.
```

Contoh kata 11110011 merepresentasikan -13 dalam signed 8-bit. Pergeseran aritmetis k=2:

```math
11110011_2\longrightarrow11111100_2.
```

Hasil signed -4.

Mengapa bukan -3? Karena floor dari -13/4 adalah -4. Pembagian integer yang membulatkan menuju nol akan menghasilkan -3. Perbedaan terjadi ketika operand negatif tidak habis dibagi oleh pangkat dua.

**Bukti floor.** Untuk nilai negatif $S=U-2^n$, pergeseran logis memberi $\lfloor U/2^k\rfloor$. Penyisipan bit tanda pada k posisi tinggi menambahkan $2^n-2^{n-k}$ ke pola itu. Setelah dekode signed kita mengurangi $2^n$:

```math
S'=\lfloor U/2^k\rfloor-2^{n-k}.
```

Karena $U=S+2^n$, bagian bulat menjadi:

```math
S'=\lfloor S/2^k+2^{n-k}\rfloor-2^{n-k}
=\lfloor S/2^k\rfloor.
```

### Batas shift count

Dalam RV32I, SLL, SRL dan SRA register-register menggunakan lima bit paling rendah dari register yang memuat jumlah pergeseran. Jadi register memuat 32 akan menjadi shift count nol pada instruksi tersebut. Ini perilaku ISA lebar 32, bukan aturan umum matematika atau bahasa C.

Pada draf WG14 N3096 §6.5.7, integer promotions diterapkan lebih dahulu. Jumlah pergeseran negatif atau mencapai/melebihi lebar operand kiri yang telah dipromosikan memberi perilaku tak terdefinisi. Left shift terhadap signed negatif, atau hasil signed di luar rentang, juga tidak didefinisikan oleh draft itu. Right shift signed negatif merupakan implementation-defined dalam draft ini, sedangkan arithmetic shift tertentu pada RV32I mempunyai aturan jelas.

Contoh: pada C dengan int 32-bit, ekspresi shift suatu int sebesar 32 tidak setara dengan instruksi RV32I yang memakai bit rendah shift count. Kompiler tidak wajib menghasilkan perilaku sama bagi ekspresi C yang undefined.

**Sumber.** K19 RV32I §§1.4.1–2 dan 1.5.2; K23 N3096 §§6.3.1.1, 6.3.1.8 dan 6.5.7. Model floor dibuktikan sendiri.

## RDI02.08 — Perkalian, lebar hasil dan pembagian integer

### Produk lebar penuh

Perkalian dua word n-bit menghasilkan bilangan yang dapat membutuhkan sampai 2n bit.

Untuk unsigned:

```math
0\le a,b\le 2^n-1.
```

Produk terbesar:

```math
(2^n-1)^2<2^{2n}.
```

Maka word unsigned 2n-bit cukup.

Untuk signed komplemen dua, nilai minimum $-2^{n-1}$ dan maksimum $2^{n-1}-1$. Perkalian dua nilai negatif minimum menghasilkan:

```math
(-2^{n-1})^2=2^{2n-2}.
```

Nilai ini muat pada signed 2n-bit, tetapi umumnya tidak muat pada n-bit. Untuk n≥2, semua kemungkinan produk memenuhi rentang signed 2n-bit karena magnitudo hasil tidak lebih dari $2^{2n-2}$.

### Separuh tinggi dan separuh rendah

Ambil dua unsigned delapan bit 230 dan 17.

```math
P=230\cdot17=3910.
```

Pisahkan hasil menjadi word rendah dan word tinggi:

```math
P=15\cdot256+70.
```

Jadi low=70 (0x46), high=15 (0x0F). Word 16-bit 0x0F46.

Jika operand a=230 ditafsir signed, ia menjadi -26. Produk dengan +17:

```math
P_s=-26\cdot17=-442.
```

Pola komplemen dua 16-bit adalah $65536-442=65094$, yaitu 0xFE46. Separuh tinggi 0xFE, separuh rendah 0x46.

Mengapa separuh rendah sama? Mengubah tafsir satu operand menambahkan atau mengurangi $2^n$. Selisih produk merupakan kelipatan $2^n$.

```math
(U-2^n)V=UV-2^n V.
```

Kedua produk kongruen modulo $2^n$. Namun separuh tinggi tidak sama.

K19 M extension mendefinisikan MUL untuk separuh rendah; MULH untuk separuh tinggi signed×signed, MULHU untuk unsigned×unsigned dan MULHSU untuk signed×unsigned. Nama instruksi berlaku pada extension tersebut. Keberadaan base RV32I sendiri tidak menjamin M terpasang.

### Pembagian bilangan bulat

Untuk pembagi b bukan nol, pembagian bulat menuju nol memberi quotient q dan remainder r:

```math
q=\operatorname{trunc}(a/b),\qquad r=a-bq.
```

Dengan pembagian signed yang sesuai, jika r bukan nol, tandanya mengikuti a (dividen). Magnitudo remainder memenuhi:

```math
\lvert r\rvert<\lvert b\rvert.
```

Contoh:

```math
-19=(-5)\cdot3+(-4)
```

memenuhi identitas, tetapi bukan pembagian menuju nol yang benar karena sisa -4 melanggar batas magnitudo dan hasil bagi untuk -19/3 adalah -6. Identitas benar:

```math
-19=(-6)\cdot3+(-1).
```

Di sisi lain, untuk algoritma Euclidean dengan modulus positif 3, remainder kanonik berada dalam 0 sampai 2:

```math
-19=(-7)\cdot3+2.
```

Keduanya memenuhi identitas bilangan bulat, tetapi konvensi quotient/remainder berbeda. Jangan memakai remainder negatif dari pembagian truncating sebagai nilai kanonik tanpa normalisasi bila algoritma memerlukan remainder tidak negatif.

### Kasus khusus RV32I+M

Untuk DIV dan DIVU, K19 extension M menetapkan pembagian menuju nol. REM dan REMU memberi sisanya.

Pada lebar 32 bit, kondisi khusus:

| Kondisi | Quotient yang didefinisikan M | Remainder |
| --- | --- | --- |
| Pembagi nol | Seluruh bit 1 | Pola dividend |
| Signed minimum dibagi -1 | Pola signed minimum | 0 |

Untuk pembagian unsigned oleh nol, word seluruh bit 1 adalah $2^{32}-1$. Untuk DIV signed, pola tersebut adalah -1.

Ini semantik hasil ISA, bukan teorema pembagian dengan nol. Operasi C integer dengan pembagi nol adalah undefined. Jika quotient signed minimum dibagi -1 tidak representabel, division dan remainder juga tidak didefinisikan oleh C draft yang dibahas.

Pada RV32 min=-$2^{31}$. Hasil matematis min/-1 adalah +$2^{31}$, yang melampaui maksimum signed $2^{31}-1$. ISA M menentukan hasil pola khusus, sehingga identitas pembagian matematis dengan quotient signed terdekode tidak berlaku pada overflow tersebut.

**Sumber.** K19 M extension §§12.1–12.2 dan K23 N3096 §6.5.5 (pembagian, remainder, kasus tak terwakili). Contoh perkalian delapan bit adalah model analogi, bukan instruksi perangkat 8-bit nyata.


## RDI02.09 — Kongruensi, invers modular dan batas pembatalan

### Bilangan sama modulo lebar

Kongruensi berasal dari Latin *congruere*, bersesuaian. Untuk modulus positif M:

```math
a\equiv b\pmod M
\iff M\mid(a-b).
```

Tanda pembagian tegak berarti “membagi tepat”.

Jika model word 8-bit memakai modulus 256, maka -9 dan 247 kongruen:

```math
247-(-9)=256.
```

Mereka merepresentasikan pola bit sama meskipun nilai signed dan unsigned yang biasa kita gunakan berbeda.

Kongruensi dipertahankan oleh tambah, kurang dan kali. Jika a-a' dan b-b' kelipatan M, maka:

```math
ab-a'b'=a(b-b')+b'(a-a')
```

juga kelipatan M.

Inilah alasan separuh rendah hasil perkalian tidak bergantung pada interpretasi signed atau unsigned, selama pola operand dan lebar sama.

### Invers aditif dan invers multiplikatif

Invers aditif x adalah unsur yang jika ditambahkan menghasilkan nol modulo M: -x modulo M.

Invers multiplikatif berbeda. Ia adalah y yang memenuhi:

```math
xy\equiv1\pmod M.
```

Tidak setiap x mempunyai invers multiplikatif. Misalnya di modulo 16:

```math
3\cdot11=33\equiv1\pmod{16}.
```

Maka invers 3 adalah 11.

Tetapi 6 tidak mempunyai invers modulo 16: produk $6y$ selalu genap, sedangkan bilangan kongruen 1 modulo 16 selalu ganjil.

### Kriteria FPB dan bukti

FPB adalah faktor persekutuan terbesar, *greatest common divisor* (gcd). Dua bilangan disebut koprima jika gcd-nya 1.

**Teorema.** Untuk M≥2, a memiliki invers multiplikatif modulo M jika dan hanya jika gcd(a,M)=1.

**Arah perlu.** Andaikan a memiliki invers v, berarti ada k bilangan bulat dengan

```math
av=1+kM.
```

Jika d membagi a dan M, ia membagi av-kM=1. Maka d=1 untuk d positif terbesar.

**Arah cukup.** Jika gcd(a,M)=1, identitas Bézout menyatakan ada u,v bilangan bulat dengan:

```math
au+Mv=1.
```

Reduksi modulo M menghapus Mv:

```math
au\equiv1\pmod M.
```

Jadi u merupakan invers a.

Untuk modulus $M=2^n$ dengan n≥1, satu-satunya faktor prima M adalah 2. Maka gcd(a,M)=1 tepat jika a ganjil. Dengan demikian, word mentah ganjil selalu memiliki invers modular, dan word mentah genap tidak.

### Menghitung invers dengan algoritma Euclid diperluas

Temukan invers 13 modulo 32.

Jalankan pembagian Euclid:

```math
32=2\cdot13+6.
```

```math
13=2\cdot6+1.
```

Substitusi balik:

```math
1=13-2(32-2\cdot13)=5\cdot13-2\cdot32.
```

Maka invers 13 adalah 5 modulo 32. Pemeriksaan:

```math
13\cdot5=65=2\cdot32+1.
```

### Pembatalan yang tidak sah dan modulus yang dapat diperkecil

Dalam bilangan real, jika $ax=ay$ dan $a\ne0$, maka x=y.

Dalam modulo 16, contoh:

```math
4\cdot1=4,\qquad4\cdot5=20\equiv4\pmod{16}.
```

Kita memiliki $4\cdot1\equiv4\cdot5\pmod{16}$ tetapi $1\not\equiv5\pmod{16}$.

Jika a memiliki invers, kita dapat mengalikan kedua ruas dengan invers sehingga pembatalan sah dalam modulus yang sama.

Jika a tidak dapat dibalik, ada hasil yang lebih terbatas. Untuk $d=\gcd(a,M)$, berlaku:

```math
ax\equiv ay\pmod M
\iff x\equiv y\pmod{M/d}.
```

**Bukti.** Tuliskan $a=da_1$ dan $M=dM_1$ dengan gcd(a_1,M_1)=1. Kongruensi awal berarti $dM_1$ membagi $da_1(x-y)$. Bagi faktor d dari persamaan divisibilitas:

```math
M_1\mid a_1(x-y).
```

Karena a_1 relatif prima terhadap M_1, inversnya ada. Maka $M_1\mid(x-y)$. Arah balik langsung: jika $M_1$ membagi x-y, maka M=dM_1 membagi a(x-y).

Kasus M_1=1 berarti semua bilangan kongruen modulo satu; bahan bukti tidak memerlukan invers modulo satu.

Contoh 4x ≡ 4y modulo 16. d=4, sehingga kesimpulan yang sah ialah $x\equiv y\pmod4$, bukan modulo 16.

Pembagian integer truncating, invers modular, dan pemeriksaan overflow adalah tiga operasi berbeda. Meskipun sebuah word 13 memiliki invers 5 dalam modulo 32, pembagian integer 13/5 tidak berarti perkalian invers modulo itu.

**Sumber.** K6 *Mathematics for Computer Science* Ch8 §§8.7, 8.9 (Lemma 8.9.1, 8.9.2, 8.9.4 dan Theorem 8.9.5 pp271–272), §8.2.2 algoritma Euclid. Bukti spesialisasi modulus pangkat dua, contoh dan modulus yang mengecil dibuat tersendiri.

## RDI02.10 — Kontrak aritmetika, cek overflow dan batas bahasa/ISA

### Pilih kontrak, bukan hanya hasil bit

Kontrak sebuah operasi menetapkan input sah, hasil yang diinginkan, dan apa yang dilakukan jika batas dilanggar.

Ambil n=8 dan operasi penjumlahan 120+20. Matematis 140.

- Model modulo 256 (unsigned) dapat merepresentasikan 140.
- Model signed delapan bit tidak dapat merepresentasikan 140, tetapi pola mentah low 8 bit didekode -116.
- Operasi signed yang memerlukan saturasi memberi 127.
- Operasi checked (diperiksa) melaporkan overflow dan tidak mengembalikan hasil seolah-olah sah.

Dalam model ISA, ADD dan SUB RV32I mengembalikan low XLEN bits, tanpa exception aritmetika integer akibat overflow. C signed biasa tidak mengambil perilaku itu sebagai kontrak universal. K23 N3096 §6.5 menyatakan perilaku tak didefinisikan jika hasil ekspresi tidak terwakili menurut tipenya pada situasi normal; aritmetika unsigned memakai modulo menurut §6.2.5.

**Penting.** Undefined behavior berarti aturan bahasa tidak menetapkan keluaran tertentu. Bukan berarti harus menghasilkan nilai acak, crash atau wrap. Kebetulan satu kompilasi memberi pola tertentu bukan jaminan.

### Cek overflow unsigned

Misalkan a,b berada dalam 0 sampai M-1, M=$2^n$. Hasil mentah wrap:

```math
s=(a+b)\bmod M.
```

Karena a+b paling besar 2M-2, hanya ada dua keadaan.

Jika a+b<M, maka s=a+b≥a.

Jika a+b≥M, maka:

```math
s=a+b-M=a-(M-b)<a
```

karena M-b≥1.

Jadi:

```math
s<a\iff a+b\ge M.
```

Ini menjelaskan tes setelah ADD pada RV32I dengan perbandingan unsigned (K19 contoh BLTU), bukan pemeriksaan signed.

Untuk mengecek tanpa melakukan penjumlahan terlebih dahulu:

```math
a+b>M-1\iff a>M-1-b.
```

Sisi kanan aman dihitung pada bilangan unsigned yang berada pada rentang legal.

### Cek overflow signed melalui tanda

Ambil dua operand n-bit signed. Rentang -H sampai H-1, H=$2^{n-1}$.

Jika kedua operand berbeda tanda, hasil penjumlahan berada dalam rentang: menambahkan nilai negatif ke nonnegatif memberi hasil antara keduanya.

Jika kedua operand nonnegatif dan jumlah eksak melewati H-1, low n-bit memiliki tanda negatif.

Jika kedua operand negatif dan jumlah eksak turun di bawah -H, wrap modulo 2H menghasilkan nilai nonnegatif.

Maka overflow signed penjumlahan terdeteksi dalam model bit dengan kondisi:

- tanda kedua operand sama;
- tanda hasil bit berbeda dari tanda operand.

Contoh 100+40 pada signed delapan bit: operand positif, hasil word 0x8C memiliki tanda 1, sehingga overflow.

Sebaliknya -50+80 menghasilkan 30 tanpa overflow. Tanda operand berbeda, sehingga tidak memenuhi kondisi.

### Cek sebelum melakukan signed addition

Untuk format signed, tetapkan L minimum dan H maksimum (H pada rumus berikut merupakan maksimum, bukan setengah modulus).

Jika b>0, syarat sebelum menambah:

```math
a\le H-b.
```

Jika b<0:

```math
a\ge L-b.
```

Jika b=0, penjumlahan aman selama a berada dalam rentang.

Mengapa kedua ambang aman? Jika b>0 dan b≤H, H-b berada antara 0 dan H. Jika b<0 dan b≥L, L-b berada antara L dan 0. Tidak perlu menghitung -b langsung yang mungkin melimpah ketika b=L.

Model pseudocode:

```text
jika b > 0 dan a > H - b: laporkan overflow
jika b < 0 dan a < L - b: laporkan overflow
selain itu: hasil = a + b
```

Ini pseudocode matematis dengan semua operand asli berada dalam rentang signed yang sama. Translasi ke C harus memperhatikan tipe evaluasi serta representasi konstanta.

Jangan cek signed overflow C dengan lebih dulu menghitung a+b dalam tipe signed yang mungkin tidak mampu menampung hasil. Bila terjadi overflow, operasi yang ingin diperiksa sudah keluar dari kontrak bahasa.

### Pengurangan dan perkalian

Pengurangan unsigned a-b dapat underflow bila a<b, dan operasi modulo wrap memberi nilai sisa nonnegatif dalam rentang.

Pengurangan signed dapat gagal pada contoh minimum dikurangi 1. Pemeriksaan konsep serupa perlu dilakukan sebelum menghitung atau memakai operasi checked.

Untuk perkalian signed, salah satu cara paling sederhana adalah menghitung produk eksak pada tipe lebih lebar yang terbukti cukup, lalu periksa apakah produk berada dalam rentang tipe tujuan. Ini memerlukan bahwa lebar yang lebih besar benar-benar tersedia dan konversi terjadi sebelum operasi.

K19 M extension memberikan low dan high product. Untuk produk unsigned n×n, jika high bukan nol, hasil tidak muat pada n bit unsigned. Untuk signed full product, hasil muat pada n bit signed bila seluruh high word sama dengan pengulangan bit tanda low word.

Contoh n=8, 120×2=240. Produk signed 16-bit memiliki pola 0x00F0. Low bit tanda 1, tetapi high 0x00, tidak sama dengan semua bit 1. Maka hasil tidak muat signed 8-bit.

Contoh -20×5=-100. Pola produk 16-bit 0xFF9C. Low bit tanda 1, high 0xFF, sehingga -100 muat.

### Integer promotions dan pemeriksaan kontrak

Anggap model C memiliki int 32-bit dan tipe uint8_t yang tersedia. Dua operand uint8_t bernilai 200 dan 100 dapat dipromosikan ke int, karena seluruh nilai 0–255 muat pada int.

Penjumlahan di int menghasilkan 300 dengan benar. Saat hasil dikonversi kembali ke uint8_t, ia direduksi modulo 256 sehingga menjadi 44.

Jadi ada dua tahap: tipe evaluasi aritmetika dan tipe penyimpanan hasil. Jangan menyatakan penjumlahan dua uint8_t selalu langsung beroperasi modulo 256 sebelum memeriksa promosi.

Contoh berbeda: pada int yang cukup lebar, 50.000 dikalikan 50.000 dapat melampaui rentang int signed walaupun tujuan akhir penyimpanan merupakan tipe 64-bit; jika perkalian tidak diperluas dahulu, tipe tujuan belakangan tidak mencegah overflow ekspresi.

Draf C2023 N3096 sudah memakai representasi komplemen dua dalam §6.2.6.2. Akan tetapi, perubahan representasi itu tidak menjadikan semua signed overflow, signed shift, dan narrowing signed di luar rentang perilaku wrap terdefinisi.

Ketika memecahkan soal pemrograman tingkat rendah, tulis terlebih dahulu:

1. Lebar bit dan jenis interpretasi operand.
2. Aturan promosi/konversi sebelum operasi.
3. Kontrak operasi matematis atau modulo.
4. Apa yang dilakukan pada overflow, pembagi nol dan shift count tidak sah.
5. Bagaimana nilai hasil disimpan/diperluas/dipersempit.

Dengan lima langkah ini, kita dapat membuktikan properti pada tingkat yang benar. Instruksi mesin, tipe C dan model matematika adalah lapisan berbeda.

**Sumber.** K19 RV32I §1.4–1.4.2, contoh cek overflow dan §1.5.2; M §§12.1–2; K23 N3096 §§6.2.5, 6.2.6.2, 6.3.1.1, 6.3.1.3, 6.3.1.8, 6.5–6.5.7. Seluruh pemeriksaan adalah model matematika, bukan hasil menjalankan kompilator atau CPU.


## Latihan bertahap

### A. Lebar dan interpretasi
**1.** Dekode 0xB7 sebagai unsigned dan signed delapan bit.

**2.** Zero-extend 0xB7 ke 16 bit dan tafsirkan unsigned.

**3.** Sign-extend 0xB7 ke 16 bit dan tafsirkan signed.

**4.** Sign-extend 0x7F ke 16 bit.

**5.** Sign-extend kata n=4, 1000, ke 8 bit dan dekode signed.

**6.** Zero-extend kata pada latihan 5 dan dekode unsigned.

**7.** Potong 0x1234 menjadi low 8 bit. Dekode unsigned.

**8.** Potong 0x0181 menjadi low 8 bit. Dekode signed.

**9.** Elemen signed asli -9 pada delapan bit diperluas tanda menjadi enam belas bit, lalu dipotong kembali. Word asal dan hasil?

**10.** Immediate signed 12-bit 0xFFE pada contoh ADDI RV32I bernilai berapa?

### B. Perbandingan dan pergeseran

**11.** Bandingkan a=0xFA dan b=0x0A dalam unsigned 8-bit.

**12.** Bandingkan kedua pola latihan 11 dalam signed.

**13.** Apakah 0x80 sama dengan 0x80 pada perbandingan kesamaan kata yang sama lebar, terlepas dari tafsir?

**14.** Pada asumsi int dan unsigned int 32-bit, bandingkan int -2 dengan unsigned int 3 setelah konversi bersama ke unsigned.

**15.** Geser kiri logis pola 00101101 sebanyak 2 pada word delapan bit.

**16.** Geser kiri logis pola 11100011 sebanyak 3 pada word delapan bit.

**17.** Geser kanan logis 0xE5 sebanyak 2 pada word delapan bit.

**18.** Geser kanan aritmetis 0xE5 sebanyak 2; dekode signed.

**19.** Untuk signed -27, bandingkan pergeseran aritmetis 2 dengan pembagian menuju nol oleh 4.

**20.** Pada RV32I register shift count 35. Berapa jumlah pergeseran efektif? Apakah shift C pada operand int 32-bit dengan jumlah 35 memiliki aturan yang sama?

### C. Perkalian dan pembagian

**21.** Kalikan unsigned 8-bit 200 dengan 13. Berikan high dan low word dalam desimal.

**22.** Tafsir 200 sebagai signed delapan bit, kalikan dengan +13. Berikan pola hasil signed 16-bit serta high/low word.

**23.** Mengapa low word soal 21 dan 22 harus sama?

**24.** Tentukan maksimum produk dua operand unsigned 8-bit; apakah hasil penuh memuat dalam 16 bit?

**25.** Produk minimum signed 8-bit dengan dirinya sendiri membutuhkan hasil berapa? Apakah signed 8-bit cukup?

**26.** Pembagian signed menuju nol: 27 oleh -5. Tentukan q,r dan verifikasi identitas.

**27.** Pembagian signed menuju nol: -27 oleh 5. Tentukan q,r.

**28.** Tentukan remainder kanonik -27 modulo 5.

**29.** Pada RV32I+M, DIV dan REM dividend 123, pembagi 0. Tentukan hasil pola atau nilai signed.

**30.** Pada RV32I+M signed, minimum 32-bit dibagi -1. Apa hasil DIV dan REM? Apakah hasil C integer signed boleh diasumsikan sama?

### D. Invers dan kongruensi

**31.** Tentukan apakah 37 dan 5 kongruen modulo 16.

**32.** Tentukan residue kanonik -45 modulo 16.

**33.** Temukan invers multiplikatif 7 modulo 16.

**34.** Temukan invers multiplikatif 11 modulo 32.

**35.** Apakah 12 memiliki invers modulo 256? Jelaskan dengan FPB.

**36.** Apakah setiap bilangan ganjil memiliki invers modulo 32? Berikan alasan.

**37.** Berikan pasangan x,y berbeda modulo 16 yang memenuhi $8x\equiv8y\pmod{16}$.

**38.** Dari $6x\equiv6y\pmod{24}$, modulus lebih kecil apa yang sah untuk x≡y?

**39.** Selesaikan $3x\equiv5\pmod8$ menggunakan invers.

**40.** Selesaikan $4x\equiv8\pmod{16}$ sebagai kelas modulo 16. Mengapa tidak boleh langsung membatalkan 4 dengan mempertahankan modulus 16?

### E. Kontrak dan overflow

**41.** Unsigned 8-bit a=220,b=55. Tentukan nilai wrap s dan hasil tes s<a.

**42.** Unsigned 8-bit a=70,b=90. Lakukan tes sebelum operasi dan tes s<a.

**43.** Signed 8-bit a=110,b=30. Tentukan hasil matematis, pola low 8 bit dan tafsir signed. Apakah overflow?

**44.** Signed 8-bit a=-110,b=-30. Lakukan hal yang sama.

**45.** Signed 8-bit a=-100,b=80. Apakah overflow menurut tanda? Periksa hasil.

**46.** Gunakan cek sebelum operasi untuk signed 8-bit a=110,b=18. Apakah aman?

**47.** Gunakan cek sebelum operasi untuk signed 8-bit a=-100,b=-29. Apakah aman?

**48.** Apa yang menunjukkan hasil produk signed 8-bit dengan pola full product 0xFF80 dapat dimuat pada 8 bit?

**49.** Dua uint8_t bernilai 150 dan 150 pada C dengan int 32-bit. Tentukan hasil setelah promotion dan setelah konversi ke uint8_t.

**50.** Jelaskan mengapa pemeriksaan signed overflow C yang menghitung a+b dahulu, lalu memeriksa tanda, tidak aman secara umum.

## Pembahasan latihan

### A. Lebar dan interpretasi

**1.** 0xB7=183. Signed $183-256=-73$.

**2.** 0x00B7, unsigned 183.

**3.** 0xFFB7. Signed -73 karena $65463-65536=-73$.

**4.** 0x007F, signed 127.

**5.** Bit tanda 1 disalin: 11111000. Signed delapan bit -8.

**6.** 00001000. Unsigned 8.

**7.** Low byte 0x34, unsigned 52.

**8.** Low byte 0x81=129, signed $129-256=-127$.

**9.** Word asal 0xF7 (256-9=247). Perluasan 0xFFF7, potong kembali 0xF7. Nilai -9 dipertahankan.

**10.** 0xFFE=4094 sebagai unsigned 12-bit. Nilai signed $4094-4096=-2$.

### B. Perbandingan dan pergeseran

**11.** a=250,b=10, sehingga a>b.

**12.** a=-6,b=10, sehingga a<b.

**13.** Ya. Kesamaan pola word yang identik tidak berubah menurut tafsir yang sama pada kedua operand.

**14.** Diubah ke unsigned, -2 menjadi $2^{32}-2$, lebih besar dari 3. Hasil perbandingan -2<3 pada contoh tipe itu false setelah konversi.

**15.** Nilai 45 dikalikan 4 menjadi 180. Pola 10110100.

**16.** Nilai 227 dikalikan 8 menjadi 1816. Modulo 256:

```math
1816-7\cdot256=24.
```

Pola 00011000.

**17.** 0xE5=229. Floor 229/4=57, pola 0x39.

**18.** Signed input -27. Floor -27/4=-7, pola 0xF9.

**19.** Pergeseran aritmetis memberi -7; pembagian menuju nol memberi -6. Keduanya memakai aturan pembulatan berbeda.

**20.** Lima bit rendah 35 adalah 3, maka instruksi RV32I register shift memakai 3. C dengan operand int 32-bit yang tidak berubah lebar oleh promosi memberi undefined bila shift count 35; aturan itu berbeda.

### C. Perkalian dan pembagian

**21.**

```math
200\cdot13=2600=10\cdot256+40.
```

High 10, low 40.

**22.** Signed 200 berarti -56. Produk -728. Pola unsigned 16-bit $65536-728=64808=$ 0xFD28. High 253, low 40.

**23.** Kedua interpretasi berbeda 256. Setelah dikali 13, selisih produk kelipatan 256 sehingga residu low word sama.

**24.** $255^2=65025$ yang kurang dari 65536, sehingga muat pada unsigned 16-bit.

**25.** $(-128)^2=16384$. Tidak cukup pada signed delapan bit (maksimum 127); signed 16-bit cukup.

**26.** q=-5,r=2. Verifikasi $(-5)(-5)+2=27$ dan $2<5$.

**27.** q=-5,r=-2. Verifikasi $5(-5)+(-2)=-27$.

**28.** Remainder kanonik 3 karena $-27=(-6)5+3$.

**29.** DIV mengembalikan pola 0xFFFFFFFF, yaitu -1 jika ditafsir signed. REM mengembalikan 123.

**30.** DIV menghasilkan pola signed minimum (0x80000000), REM=0. Pada C integer dengan quotient signed tak terwakili, tidak boleh diasumsikan hasil tertentu; operasi berada di luar kontrak terdefinisi.

### D. Invers dan kongruensi

**31.** Ya, selisih 32 kelipatan 16.

**32.** $-45+3\cdot16=3$, residue 3.

**33.** Invers 7 adalah 7 karena $7\cdot7=49=3\cdot16+1$.

**34.** Invers 11 adalah 3 karena $11\cdot3=33=32+1$.

**35.** gcd(12,256)=4, bukan 1. Tidak ada invers.

**36.** Ya. Modulus 32=$2^5$ hanya punya faktor prima 2. Bilangan ganjil tidak berbagi faktor 2 sehingga FPB=1.

**37.** Contoh x=1,y=3. Produk 8 dan 24 kongruen modulo 16, meski 1 dan 3 tidak kongruen modulo 16.

**38.** d=gcd(6,24)=6. Modulus yang sah $24/6=4$.

**39.** Invers 3 modulo 8 adalah 3, karena 9≡1. Maka:

```math
x\equiv3\cdot5\equiv7\pmod8.
```

**40.** Artinya 16 membagi $4(x-2)$, setara 4 membagi x-2. Maka $x\equiv2\pmod4$. Wakil modulo 16 adalah 2,6,10,14. Pembatalan dengan modulus tetap 16 akan kehilangan solusi karena gcd(4,16)=4.

### E. Kontrak dan overflow

**41.** Jumlah 275, wrap 19. Tes 19<220 benar, menandai carry/overflow unsigned pada model lebar 8.

**42.** Maksimum 255; ambang $255-90=165$. a=70 tidak melampaui. s=160, tes 160<70 salah, tidak ada overflow.

**43.** Matematis 140. Pola 0x8C, signed $140-256=-116$. Kedua operand positif dan hasil bit bertanda negatif: overflow.

**44.** Matematis -140. Modulo 256 memberi 116 (0x74), signed +116. Kedua operand negatif tetapi hasil bit positif: overflow.

**45.** Tanda berbeda dan hasil -20 muat. Tidak overflow.

**46.** b positif, cek $127-18=109$. a=110 melampaui 109. Tidak aman.

**47.** b negatif, ambang $-128-(-29)=-99$. a=-100 di bawah ambang. Tidak aman.

**48.** Low 0x80 mempunyai bit tanda 1 dan high 0xFF seluruhnya 1, yaitu perluasan tanda yang cocok. Produk -128 tepat muat.

**49.** Setelah promotion kedua operand int, jumlah int 300. Konversi unsigned 8-bit memberi $300\bmod256=44$.

**50.** Jika jumlah signed keluar dari rentang bahasa C, evaluasi a+b itu sendiri dapat undefined. Pemeriksaan berikutnya tidak mengembalikan perilaku terdefinisi. Gunakan cek sebelum operasi atau tipe/operasi checked yang memang sesuai.

## Evaluasi mandiri

**E1.** Word 10-bit mempunyai pola 1100010110. Dekode signed dan unsigned, perluas tanda ke 12 bit, perluas nol ke 12 bit, lalu verifikasi masing-masing nilai yang dipertahankan.

**E2.** Word 8-bit 0xD9. Hitung pergeseran kiri logis 3, kanan logis 3 dan kanan aritmetis 3. Bandingkan aritmetis dengan pembagian signed menuju nol oleh 8.

**E3.** Buktikan bahwa perkalian dua interpretasi word n-bit yang hanya berbeda pada tafsir signed satu operand memberi low n-bit sama. Gunakan contoh 216×9 pada lebar 8 bit.

**E4.** Tentukan hasil bagi menuju nol dan remainder untuk -38 dibagi -7. Bandingkan remainder kanonik -38 modulo 7. Beri identitas pembagian keduanya.

**E5.** Dengan algoritma Euclid diperluas, temukan invers 19 modulo 64. Verifikasi hasil melalui perkalian.

**E6.** Buktikan bahwa untuk modul $2^n$, n≥1, unsur yang dapat dibatalkan secara multiplikatif pada modulus tetap adalah tepat unsur ganjil. Beri contoh kegagalan pembatalan untuk unsur 6 modulo 32.

**E7.** Tulis bukti tes overflow unsigned s<a, dengan s hasil wrap (a+b) modulo M. Uji a=235,b=21 dan a=235,b=20 pada word unsigned 8-bit.

**E8.** Pada signed 8-bit, cek sebelum operasi a=100,b=27 dan a=-120,b=-9. Tulis kondisi, hasil atau laporan overflow. Jelaskan mengapa kondisi tidak perlu mengevaluasi jumlah keluar rentang.

**E9.** Produk penuh signed 16-bit 0xFEFF hendak dipersempit menjadi signed 8-bit. Periksa kecocokan sign extension low word dan tentukan apakah hasil penuh representabel.

**E10.** Sebuah program C menyimpan dua uint8_t lalu menambah, melakukan shift signed negatif, dan membagi integer nol. Pengembang menyatakan perilaku pasti sama dengan ADD, SRA, DIV RISC-V. Sebutkan tiga alasan kontrak itu tidak boleh diasumsikan.

## Pembahasan evaluasi

**E1.** Unsigned:

```math
512+256+16+4+2=790.
```

Signed 10-bit $790-1024=-234$. Zero extension ke 12 bit: 001100010110, unsigned 790. Sign extension: 111100010110, unsigned $4096-234=3862$, signed tetap -234.

**E2.** 0xD9=217 unsigned, signed -39. Left shift 3 modulo 256: $217\cdot8=1736$, sisa 200 atau 0xC8. Logical right floor 217/8=27 (0x1B). Arithmetic right floor -39/8=-5 (0xFB); truncation integer memberi -4. Aturan floor berbeda dengan menuju nol.

**E3.** Tafsir signed satu operand berbeda dari unsigned oleh 0 atau $2^n$. Produk berubah sebanyak 0 atau kelipatan $2^n$, sehingga residu low word sama. Contoh 216×9=1944, residu modulo 256=152. Signed 216=-40, produk -360; residu $-360+2\cdot256=152$.

**E4.** Menuju nol dari -38/-7 adalah 5. Remainder $-38-5(-7)=-3$:

```math
-38=5(-7)-3.
```

Dengan modulus positif 7, remainder kanonik 4:

```math
-38=(-6)7+4.
```

Perbedaan terjadi pada konvensi quotient serta tanda pembagi.

**E5.** Algoritma Euclid:

```math
64=3\cdot19+7,\quad19=2\cdot7+5,
\quad7=1\cdot5+2,\quad5=2\cdot2+1.
```

Substitusi balik:

```math
1=5-2(7-5)=3\cdot5-2\cdot7.
```

```math
1=3(19-2\cdot7)-2\cdot7
=3\cdot19-8\cdot7.
```

```math
1=3\cdot19-8(64-3\cdot19)
=27\cdot19-8\cdot64.
```

Invers 27; $19\cdot27=513=8\cdot64+1$.

**E6.** a ganjil ⇒ gcd(a,$2^n$)=1 ⇒ invers ada ⇒ kalikan kedua ruas kongruensi dengan invers untuk pembatalan. Untuk a genap, ambil x=0,y=$2^{n-1}$, yang berbeda modulo $2^n$. Karena a genap, $ay$ kelipatan $2^n$, sehingga $ax\equiv ay$. Tidak dapat dibatalkan.

Untuk 6 modulo 32, 6×0=0 dan 6×16=96 ≡0, meskipun 0 dan 16 berbeda modulo 32.

**E7.** Karena 0≤a,b<M, jika a+b<M maka s=a+b≥a. Jika a+b≥M, s=a+b-M<a karena b<M. Kedua kondisi saling lepas dan mencakup semua kemungkinan.

235+21=256, s=0, s<a benar. 235+20=255, s=255, s<a salah.

**E8.** a=100,b=27, b>0. Ambang 127-27=100, a sama dengan ambang, aman; hasil 127. a=-120,b=-9, b<0. Ambang -128+9=-119; a=-120 di bawah ambang, overflow. Tes hanya menghitung ambang yang terwakili dan perbandingan, bukan jumlah yang berpotensi tidak terdefinisi.

**E9.** 0xFEFF mempunyai signed full value $65279-65536=-257$. Low word 0xFF mempunyai tanda 1, sehingga high harus 0xFF jika muat; high aktual 0xFE. Tidak muat. Memotong memberi -1, bukan -257.

**E10.** Pertama, uint8_t dapat dipromosikan ke int sebelum penjumlahan, sehingga lebar hasil ekspresi berbeda dari lebar penyimpanan. Kedua, right shift signed negatif pada draf C yang dibaca merupakan implementation-defined, tidak wajib sama dengan SRA, dan shift count juga memiliki syarat. Ketiga, pembagian integer nol pada C undefined, sedangkan DIV extension M mempunyai hasil pola tertentu. Semantik bahasa harus dipertahankan walaupun kompilator menargetkan ISA dengan operasi yang namanya mirip.

## Rangkuman

- Perluasan nol mempertahankan unsigned; perluasan tanda mempertahankan nilai komplemen dua. Pemotongan bit adalah reduksi modulo, tidak sama dengan setiap konversi signed dalam C.
- Perbandingan dan pergeseran membutuhkan interpretasi signed/unsigned. Arithmetic shift menuju floor pada model komplemen dua, berbeda dari pembagian menuju nol.
- Produk penuh membutuhkan lebar cukup; low word modulo sama untuk tafsir operand yang berbeda satu modulus, tetapi high word dapat berubah.
- Invers modular ada tepat bagi unsur relatif prima terhadap modulus. Pada pangkat dua, unsur ganjil mempunyai invers; pembatalan faktor genap tidak boleh mempertahankan modulus semula secara sembarang.
- Kontrak mesin, tipe bahasa, promosi, dan aturan undefined behavior menentukan operasi mana yang sah. Cek overflow harus mencegah operasi yang tidak sah, bukan hanya memeriksa hasil setelahnya.

### Kredit sumber

K19 RISC-V Unprivileged ISA 20240411, RV32I §§1.4.1–1.4.2, 1.5.2 dan M §§12.1–12.2. K23 WG14 N3096 draf April 2023, §§6.2.5, 6.2.6.2, 6.3.1.1–3, 6.3.1.8, 6.5, 6.5.5 dan 6.5.7. K6 MIT *Mathematics for Computer Science* 2015, Ch8 khususnya §§8.2.2, 8.7 dan 8.9. Semua hitungan, contoh dan pembahasan orisinal, tidak mengklaim pengujian runtime C atau perangkat fisik.
