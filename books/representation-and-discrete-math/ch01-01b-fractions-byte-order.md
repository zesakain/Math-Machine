# Bab 1.1 B — Pecahan, byte order dan format data

Kita telah menentukan nilai bilangan dari susunan digit berbobot pangkat basis. Sekarang kita menerapkan prinsip itu untuk bagian pecahan dan urutan data.

Pecahan matematika tidak selalu mempunyai representasi berhingga dalam setiap basis. Dan ketika numeral dikirim sebagai byte, urutan byte tidak ditentukan oleh nilainya sendiri.

## RDI01.05 — Pecahan radix, terminasi dan ekspansi berulang

### Bobot negatif

Untuk numeral dengan bagian bulat dan pecahan, posisi ke kanan dari tanda radix mempunyai pangkat negatif.

```math
V_b(d_k\cdots d_0.d_{-1}\cdots d_{-m})
=\sum_{i=-m}^{k}d_i b^i.
```

Contoh:

```math
10.101_2=2+2^{-1}+2^{-3}
=2+\frac12+\frac18=\frac{21}{8}.
```

Numeral 0.1 pada basis sepuluh berarti 1/10. Pada basis dua berarti 1/2. Bentuk cetak sama tidak berarti nilai sama.

Kata *fraction* berarti bagian yang dibagi. Untuk model ini, nilai bagian pecahan dihitung secara eksak sebagai bilangan rasional.

### Mengalikan pecahan dengan basis

Untuk mengonversi r dalam interval $[0,1)$ ke basis b, hitung:

```math
t=br,\qquad d=\lfloor t\rfloor,\qquad r'=t-d.
```

Digit d merupakan digit pecahan berikutnya. Nilai r' tetap dalam [0,1), siap diproses lagi.

Contoh r=5/8, b=2:

| Sisa awal | ×2 | Digit | Sisa baru |
|---|---|---:|---|
| 5/8 | 10/8 | 1 | 1/4 |
| 1/4 | 1/2 | 0 | 1/2 |
| 1/2 | 1 | 1 | 0 |

Hasil 0.101 biner.

Bukti invariant: jika r_0=r dan $br_i=d_{i+1}+r_{i+1}$, setelah m langkah:

```math
r=\sum_{j=1}^{m}d_jb^{-j}+r_m b^{-m}.
```

Basis m=0 jelas. Substitusi $r_m=(d_{m+1}+r_{m+1})/b$ memberi langkah berikutnya.

Karena $0\le r_m<1$, selisih antara nilai asli dan pemotongan m digit memenuhi:

```math
0\le r-\sum_{j=1}^m d_jb^{-j}<b^{-m}.
```

Ini batas galat absolut pemotongan bagian pecahan positif. Batas tersebut tidak mengatakan galat relatif kecil dekat nol.

### Kapan representasi berakhir?

Ambil rasional nonnegatif dalam bentuk tereduksi $p/q$, q>0 dan gcd(p,q)=1.

Jika representasi bagian pecahan berakhir setelah m digit, maka nilai tersebut bisa ditulis sebagai A/$b^m$, A bilangan bulat. Jadi:

```math
pb^m=Aq.
```

Karena p dan q relatif prima, q membagi $b^m$.

Sebaliknya, jika q membagi $b^m$, maka $p(b^m/q)$ adalah bilangan bulat A. Kita dapat menulis A dalam basis b, lalu menempatkan titik radix m posisi dari kanan. Hasil berhingga.

Dengan demikian:

```math
\frac pq \text{ memiliki representasi berhingga dalam basis }b
\iff q\mid b^m\text{ untuk suatu }m\ge0.
```

Dengan faktorisasi prima, semua faktor prima penyebut harus terdapat pada basis b. Jika suatu faktor prima q tidak membagi b, ia tidak membagi pangkat b mana pun.

Untuk basis 2, q harus berbentuk $2^k$. Rasional dengan penyebut pangkat dua disebut *dyadic rational*; dyadic berkaitan dengan pasangan atau dua.

Contoh 3/8 berakhir dalam biner. 1/10 tidak: penyebut tereduksi 10=2×5 memiliki faktor prima 5. Desimal 0.1 adalah nilai rasional yang tepat, namun representasi biner berhingga tidak dapat memuat nilai yang persis sama.

### Ekspansi akhirnya periodik

Ambil bagian pecahan p/q. Setelah mengalikan dengan basis dan mengambil digit, sisa dapat disimpan sebagai integer $s_i$ dibagi q.

```math
bs_i=qd_{i+1}+s_{i+1},
\qquad 0\le s_{i+1}<q.
```

Hanya ada q kemungkinan sisa. Jika muncul nol, seluruh digit berikutnya nol. Jika suatu sisa nonnol berulang, semua digit setelahnya akan berulang dengan pola sama karena aturan transisi deterministik.

Ini menjelaskan mengapa setiap bilangan rasional mempunyai ekspansi radix yang berhenti atau akhirnya periodik.

Contoh 1/3 dalam basis 2:

| Sisa | Hasil kali 2 | Digit | Sisa berikutnya |
|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 |
| 2 | 4 | 1 | 1 |

Sisa awal kembali. Ekspansi biner menghasilkan 0.010101… dengan periode 01.

Nilai eksaknya dapat diperoleh dari jumlah deret geometri:

```math
\sum_{j=1}^{\infty}2^{-2j}
=\frac{1/4}{1-1/4}=\frac13.
```

Contoh 1/10 dalam basis dua juga periodik setelah bagian awal; bukan angka acak.

### Dua ekspansi yang serupa

Dalam representasi tak hingga terdapat ambiguitas batas. Contohnya dalam basis 2:

```math
0.1000\ldots_2=0.0111\ldots_2.
```

Ruas kanan bernilai $\sum_{j=2}^{\infty}2^{-j}=1/2$.

Umum: sebuah representasi yang berakhir dapat memiliki bentuk alternatif yang akhirnya berisi digit b−1 terus-menerus. Untuk bentuk kanonis, kita memilih representasi berakhir atau yang tidak memakai ekor tak hingga semua digit b−1.

Dalam storage mesin, pola berhingga mengikuti konvensi format. Dua pola berbeda dapat menghasilkan nilai sama jika format mengizinkan, misalnya nol bertanda kelak. Kanonisasi merupakan bagian kontrak, bukan hukum bahwa setiap pola fisik harus berbeda nilai.

## RDI01.06 — Urutan byte, serialisasi dan batas format

### Bobot byte bukan alamat

Suatu nilai unsigned 32 bit dapat dinyatakan sebagai empat octet.

Misalkan nilai heksadesimal 1234ABCD. Byte paling signifikan 12 dan paling rendah CD.

Ada dua aturan umum menempatkan byte pada alamat berurutan mulai a.

| Alamat | Big-endian | Little-endian |
|---|---|---|
| a | 12 | CD |
| a+1 | 34 | AB |
| a+2 | AB | 34 |
| a+3 | CD | 12 |

Nama endian mengacu pada ujung (end) mana dari kata multi-byte yang ditempatkan dahulu. Big-endian menempatkan byte berbobot tinggi di alamat rendah; little-endian menempatkan byte berbobot rendah di alamat rendah.

Nilai abstrak tidak berubah. Fungsi pembacaan harus sesuai aturan penyimpanan.

### Definisi matematis

Untuk array byte $c_0,\ldots,c_{n-1}$ dengan $0\le c_i\le255$, indeksnya mengikuti urutan alamat atau file.

Big-endian memberi nilai:

```math
V_{\mathrm{BE}}=\sum_{i=0}^{n-1}c_i256^{n-1-i}.
```

Little-endian memberi nilai:

```math
V_{\mathrm{LE}}=\sum_{i=0}^{n-1}c_i256^i.
```

Jika byte 12,34 dalam basis hex, nilainya masing-masing 18 dan 52 desimal.

Big-endian:

```math
18\cdot256+52=4660.
```

Little-endian:

```math
18+52\cdot256=13330.
```

Karena itu pembaca yang salah memilih aturan dapat memulihkan bilangan lain secara diam-diam.

### Menyusun byte

Untuk N dalam interval 0 sampai $256^n-1$, pembagian berulang dengan 256 menghasilkan byte dari yang paling rendah.

Pada little-endian, simpan sesuai urutan perolehan. Pada big-endian, balik urutannya. Tambahkan nol di ujung tinggi yang tepat untuk memperoleh panjang n.

Contoh N=0x010203, lebar empat byte:

- Little-endian: 03 02 01 00.
- Big-endian: 00 01 02 03.

Keduanya mengodekan nilai sama. Pembuangan byte nol dalam format yang menetapkan empat byte merusak kontrak panjang, walaupun nilai matematis dapat tetap sama.

### Batas pemahaman bit order

Endianness multi-byte tidak berkata bahwa bit dalam satu octet harus dibalik. Satu byte bernilai hex 83 mempunyai bit menurut bobot 10000011.

Jika protokol mentransmisikan bit-by-bit, ia dapat menentukan bit paling signifikan atau paling rendah dahulu. Itu konvensi berbeda dari penempatan octet pada alamat.

RFC 4648 Base32 menentukan urutan bit masukan paling signifikan dahulu. Ini aturan encoding data, bukan bukti bahwa host yang menjalankan encoder harus menggunakan endian tertentu.

### Spesifikasi nyata: RV32I

RISC-V 20240411, RV32I §1.6, menyatakan bahwa environment eksekusi menentukan memory little-endian atau big-endian. Byte addressing invariant berarti satu byte yang disimpan di alamat tertentu dapat dibaca kembali dari alamat tersebut sebagai byte tak tergantung cara menafsirkan multi-byte.

Operasi load dapat mengambil satu byte, halfword atau word. Beberapa bentuk memperluas nilai dengan nol, bentuk lain memperluas tanda. Detail signed nanti di RDI02.

Spesifikasi membedakan pula misalignment: alamat word empat byte yang tidak habis dibagi empat bisa diperlakukan berbeda oleh lingkungan eksekusi. Kita tidak boleh menyimpulkan setiap akses tak selaras selalu sah, lambat, cepat atau atomik.

Domain arsitektur akan mempelajari instruksi load/store dan memori secara rinci. Di sini kita hanya membaca kontrak representasi.

### Format data dan panjang buffer

Bayangkan record sederhana terdiri dari header dua byte big-endian menyatakan banyak byte payload, diikuti payload.

Jika header adalah 00 03, format membutuhkan tiga byte payload. Seorang pembaca harus memeriksa bahwa file memang memiliki setidaknya tiga byte tersisa sebelum membaca.

Jika file berisi 00 03 41 42, record tidak lengkap. Decoder seharusnya menghasilkan kegagalan, bukan menerka byte ketiga atau membaca melewati batas.

Contoh record sah 00 03 41 42 43. Nilai header 3 dan payload tiga byte. Kita tidak menyimpulkan bahwa payload teks tertentu sebelum format menyatakan encoding teks.

Verifikasi desain ini dapat dilakukan dengan memeriksa panjang, bukan hanya hasil konversi nilai.

**Epistemologi.** Suatu integer, susunan byte pada file, susunan byte dalam memori, dan urutan bit pada kabel adalah tingkat yang berbeda. Kontrak representasi harus menyebutkan masing-masing tingkat yang relevan.

## Latihan berjenjang

1. Hitung $0.011_2$.
2. Hitung $11.01_2$.
3. Hitung $0.24_5$.
4. Konversi 3/4 ke biner.
5. Konversi 7/16 ke biner.
6. Apakah 5/12 mempunyai representasi biner berhingga?
7. Apakah 7/25 berakhir pada basis 10?
8. Apakah 7/25 berakhir pada basis 2?
9. Apakah 13/18 berakhir pada basis 6?
10. Untuk 2/3 dalam biner, tulis empat digit pecahan awal.
11. Untuk 1/3 dalam biner, tulis enam digit awal.
12. Batas galat absolut pemotongan sepuluh digit biner?
13. Jelaskan mengapa dua ekspansi 0.1000… dan 0.0111… sama.
14. Mengapa penyebut harus direduksi sebelum menguji pembagian pangkat basis?
15. Untuk byte 01 02, hitung nilai big-endian.
16. Untuk byte 01 02, hitung nilai little-endian.
17. Untuk byte FF 00, hitung BE dan LE.
18. Tulis 0x1234 sebagai dua byte Little-endian dan Big-endian.
19. Tulis 0x5A tinggi empat-byte untuk kedua endian.
20. Tulis 0xABCDEF dengan panjang empat byte untuk kedua endian.
21. Apakah pembalikan urutan byte mengharuskan membalik bit di setiap byte?
22. Mengapa 0x0007 dan 0x07 mungkin berbeda sebagai data?
23. Record header BE 00 02 lalu payload 6A 6B. Apakah sah?
24. Header BE 00 04 lalu payload 31 32. Apakah sah?
25. Header LE 01 00 menunjukkan berapa byte?
26. Bila header 00 01 terbaca LE, berapa panjang yang salah ditafsirkan?
27. Bedakan urutan bit di Base32 dan endian host.
28. Hitung 4-byte natural alignment untuk alamat 12 dan 14.
29. Apakah RV32I mewajibkan semua load misaligned berhasil?
30. Apakah byte-order menentukan encoding teks UTF-8?

## Evaluasi

E1. Buktikan syarat berhingga bagi p/q tereduksi dalam basis b.

E2. Konversi 13/16 ke biner, lalu cek dengan bobot pecahan. Apakah 13/24 berhingga dalam biner?

E3. Dengan invariant sisa, buktikan galat pemotongan setelah m digit berada pada $[0,b^{-m})$.

E4. Buktikan ekspansi rasional akhirnya periodik melalui jumlah keadaan sisa berhingga. Berikan contoh 1/3.

E5. Encode nilai 0xC0FFEE sebagai empat byte BE dan LE, lalu pulihkan menggunakan rumus.

E6. Record header dua-byte BE menentukan panjang payload. Rancang validasi yang menolak input terpotong dan kelebihan karakter/binary trailing data jika format meminta persis satu record.

E7. Jelaskan beda MSB, LSB, endian, bit order, alignment.

E8. Bedakan definisi data format dan klaim implementasi fisik yang memerlukan pengujian nyata, gunakan contoh misaligned load.

## Pembahasan latihan

1. 1/4+1/8=3/8.
2. 3+1/4=13/4.
3. 2/5+4/25=14/25.
4. 0.11.
5. 0.0111.
6. Tidak, q=12 mengandung faktor 3.
7. Ya, 25 membagi 100.
8. Tidak, faktor 5 tidak membagi pangkat 2.
9. Ya, 18 membagi $6^2=36$.
10. 1010.
11. 010101.
12. Galat kurang dari $2^{-10}=1/1024$.
13. Deret ekor semua 1 dari posisi −2 berjumlah 1/2.
14. Karena faktor yang sama dapat dibatalkan. Contoh 3/6=1/2 berakhir meski 6 mengandung faktor 3.
15. $1\cdot256+2=258$.
16. $1+2\cdot256=513$.
17. BE 65280; LE 255.
18. LE 34 12; BE 12 34.
19. LE 5A 00 00 00; BE 00 00 00 5A.
20. LE EF CD AB 00; BE 00 AB CD EF.
21. Tidak; byte tetap sama, hanya posisi byte yang berbeda.
22. Panjang byte berbeda walaupun nilai numerik sama jika interpretasinya konsisten.
23. Ya, header 2 dan dua byte tersedia.
24. Tidak, dua byte hilang.
25. Satu byte.
26. 256.
27. Base32 memerlukan urutan bit tertentu dari stream; endian host adalah aturan menyimpan kata multi-byte pada alamat.
28. 12 habis dibagi empat; 14 tidak.
29. Tidak, bergantung environment eksekusi.
30. UTF-8 menggunakan unit delapan bit; pengodean teks bukan ditentukan endian host, meskipun format multi-byte lain dapat memerlukan endian.

## Pembahasan evaluasi

E1. Jika p/q berakhir setelah m digit, $p/q=A/b^m$, jadi $pb^m=Aq$. Karena gcd(p,q)=1, q membagi $b^m$. Jika q membagi $b^m$, maka A=$p b^m/q$ integer. Numeral A dalam basis b dengan titik m posisi dari kanan memberi ekspansi berhingga.

E2. 13/16=8/16+4/16+1/16, sehingga 0.1101 biner. 13/24 tereduksi dengan penyebut 24=8×3, memiliki faktor 3, tidak berakhir.

E3. Tulis $br_i=d_{i+1}+r_{i+1}$ dengan sisa selalu antara 0 dan 1. Induksi memberi $r=\sum_{j=1}^{m}d_j b^{-j}+r_m b^{-m}$. Selisih tepat suku terakhir; karena $0\le r_m<1$, batas berlaku.

E4. Integer sisa s_i berada pada 0 sampai q−1. Jika nol, ekspansi berhenti. Jika nonnol, kondisi deterministik dan berhingga memaksa pengulangan; digit setelah sisa yang sama berulang identik. Untuk 1/3 basis 2, sisa 1→2→1, digit 0→1; periode 01.

E5. BE 00 C0 FF EE; LE EE FF C0 00. Nilai BE $192\cdot256^2+255\cdot256+238$. LE mengalikan byte rendah EE dengan $256^0$, FF dengan $256^1$, C0 dengan $256^2$ dan 00 dengan $256^3$, memberi nilai identik 12648430.

E6. Sebelum membaca header, pastikan panjang file minimal dua. Baca dua byte BE menjadi n; periksa bahwa jumlah byte setelah header tepat n bila hanya satu record diperbolehkan. Jika lebih kecil, terpotong; lebih besar, trailing data tidak sah menurut kontrak itu. Jangan membaca payload sebelum pemeriksaan panjang.

E7. MSB/LSB adalah bobot digit tertinggi/terendah dalam kata. Endian adalah urutan byte multi-byte pada data. Bit order adalah urutan bit dalam stream. Alignment menyangkut posisi alamat relatif ukuran atau syarat akses.

E8. Definisi BE dan LE menentukan pemulihan nilai. RV32I menyatakan lingkungan menentukan perilaku misaligned. Tanpa mengetahui lingkungan konkret dan mencoba dengan syarat yang sah, tidak boleh mengklaim akses tertentu berhasil, berlatensi tertentu, atau atomik. Bukti spesifikasi bukan pengukuran hardware.

## Rujukan

- K6 *Mathematics for Computer Science* 2015 §8.1.2 pp245–246, teorema pembagian, §8.6–8.7 pp263–268 aritmetika sisa actual; bukti representasi rasional, invariant dan contoh diderivasi orisinal menggunakan faktorisasi yang sudah diajarkan dalam matematika.
- K19 [RISC-V Unprivileged ISA 20240411, RV32I §1.6](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html) actual: byte-address invariant, little/big endian dan alignment. Tidak ada klaim eksekusi instruksi.
- K20 [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html) §6 actual tentang bit order. Format record adalah konstruksi orisinal.
- Operasi rasional, pembacaan byte dan kasus format diuji menggunakan aritmetika BigInt. Tidak menyimpulkan perilaku platform dari simulasi.
