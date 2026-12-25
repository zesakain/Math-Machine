# Cakupan Representation of Information & Discrete Mathematics

**RDI-v1: 129/129 unit dalam 14 bab.** Penyebut dibekukan dari unit kompetensi yang didukung sumber primer yang ditinjau. Semua unit memiliki naskah, latihan dan pembahasan. Ini cakupan kurikulum yang ditetapkan, bukan klaim membaca seluruh buku atau conformance perangkat.

| Bab | Unit | Naskah | Sisa |
|---|---:|---:|---:|
| RDI01 — Bit, basis dan representasi | 6 | 6 | 0 |
| RDI02 — Integer mesin dan modulo | 10 | 10 | 0 |
| RDI03 — Fixed-point dan floating-point | 11 | 11 | 0 |
| RDI04 — Teks, Unicode dan byte encoding | 10 | 10 | 0 |
| RDI05 — Boolean, kode galat dan representasi keadaan | 8 | 8 | 0 |
| RDI06 — Pencacahan kombinatorial | 9 | 9 | 0 |
| RDI07 — Deret pembangkit dan rekurensi | 8 | 8 | 0 |
| RDI08 — Graf, poset, jaringan dan struktur | 28 | 28 | 0 |
| RDI09 — Peluang diskret dasar | 6 | 6 | 0 |
| RDI10 — Peluang bersyarat dan independensi | 7 | 7 | 0 |
| RDI11 — Variabel acak dan ekspektasi | 10 | 10 | 0 |
| RDI12 — Variansi, sampling dan batas ekor | 8 | 8 | 0 |
| RDI13 — Random walk | 4 | 4 | 0 |
| RDI14 — Sintesis dan evaluasi akhir | 4 | 4 | 0 |

| Unit | Kompetensi | Sumber dan locator | Bukti |
|---|---|---|---|
| RDI01.01 | Bit, pola, nilai dan kapasitas representasi | K4 Pendahuluan; K19 RV32I §1.1; K6 Problem3.5 pp63–64; pengayaan capacity | Terbit: [Naskah](ch01-01a-radix-foundations.md) |
| RDI01.02 | Sistem posisional dan nilai suatu digit | K6 §8.1.2 pp245–246; K20 RFC4648 §8; derivasi positional orisinal | Terbit: [Naskah](ch01-01a-radix-foundations.md) |
| RDI01.03 | Konversi basis dengan pembagian Euclid dan Horner | K6 §8.1.2 pp245–246; pembuktian konversi/Horner orisinal | Terbit: [Naskah](ch01-01a-radix-foundations.md) |
| RDI01.04 | Panjang numeral dan pengelompokan basis pangkat | K20 RFC4648 §§4,6,8; K6 §8.1.2 pp245–246 | Terbit: [Naskah](ch01-01a-radix-foundations.md) |
| RDI01.05 | Pecahan radix, terminasi dan ekspansi berulang | K6 §8.1.2 pp245–246, §§8.6–8.7 pp263–268; derivasi pecahan radix | Terbit: [Naskah](ch01-01b-fractions-byte-order.md) |
| RDI01.06 | Urutan byte, serialisasi dan batas format | K19 RV32I §1.6; K20 RFC4648 §6; serialisasi orisinal | Terbit: [Naskah](ch01-01b-fractions-byte-order.md) |
| RDI02.01 | Integer unsigned dan aritmetika modulo | K6 §§8.1.2,8.6–8.7 pp245–246,263–268; K23 N3096 §6.2.5 | Terbit: [Naskah](ch02-01a-integer-representation.md) |
| RDI02.02 | Sign-magnitude, one's complement dan two's complement | K23 N3096 §6.2.6.2 pp41–42; perbandingan kode matematis orisinal | Terbit: [Naskah](ch02-01a-integer-representation.md) |
| RDI02.03 | Bobot tanda, rentang dan invers two's complement | K23 N3096 §6.2.6.2 pp41–42; K6 §§8.6–8.7 | Terbit: [Naskah](ch02-01a-integer-representation.md) |
| RDI02.04 | Penjumlahan, pengurangan dan negasi berlebar tetap | K19 RV32I §§1.4.1–2; K6 §§8.6–8.7 | Terbit: [Naskah](ch02-01a-integer-representation.md) |
| RDI02.05 | Carry, borrow dan signed overflow | K19 RV32I §1.4.2; K23 N3096 §§6.2.5,6.5; bukti batas orisinal | Terbit: [Naskah](ch02-01a-integer-representation.md) |
| RDI02.06 | Perluasan tanda, zero extension dan penyempitan | K19 RV32I §§1.4.1–2; K23 N3096 §§6.2.6.2,6.3.1.1,6.3.1.3 | Terbit: [Naskah](ch02-01b-integer-operations.md) |
| RDI02.07 | Perbandingan signed/unsigned dan pergeseran | K19 RV32I §§1.4.1–2,1.5.2; K23 N3096 §§6.3.1.8,6.5.7 | Terbit: [Naskah](ch02-01b-integer-operations.md) |
| RDI02.08 | Perkalian, lebar hasil dan pembagian integer | K19 M §§12.1–2; K23 N3096 §6.5.5 | Terbit: [Naskah](ch02-01b-integer-operations.md) |
| RDI02.09 | Kongruensi, invers modular dan batas pembatalan | K6 §8.9 pp271–272; pembuktian Euclid dan invers orisinal | Terbit: [Naskah](ch02-01b-integer-operations.md) |
| RDI02.10 | Kontrak aritmetika, cek overflow dan batas bahasa/ISA | K19 RV32I §1.4.2 dan M §§12.1–2; K23 N3096 §§6.2.5,6.5,6.5.5,6.5.7 | Terbit: [Naskah](ch02-01b-integer-operations.md) |
| RDI03.01 | Fixed-point sebagai bilangan bulat berskala | K23 WG14 N1275 draft TR §4.1.1,§4.2; K24 ARM CMSIS-DSP fixed-point aliases | Terbit: [Naskah](ch03-01a-fixed-point.md) |
| RDI03.02 | Penyelarasan skala, pembulatan dan saturasi fixed-point | K23 N1275 draft §4 pp6,14–15; K24 ARM CMSIS-DSP fixed point/BasicShift | Terbit: [Naskah](ch03-01a-fixed-point.md) |
| RDI03.03 | Floating-point ternormalisasi dan rentang | K22 Oracle NCG Ch2 dan Goldberg §Floating Point Formats; K23 N3096 Annex F | Terbit: [Naskah](ch03-01b-float-formats.md) |
| RDI03.04 | Format binary32 dan batas eksponen | K22 Oracle NCG Ch2 Single Format; K21 IEEE754 metadata dan background | Terbit: [Naskah](ch03-01b-float-formats.md) |
| RDI03.05 | Format binary64, presisi dan tata letak | K22 Oracle NCG Ch2 Double Format; K21 IEEE754 metadata dan background | Terbit: [Naskah](ch03-01b-float-formats.md) |
| RDI03.06 | Subnormal dan gradual underflow | K22 Oracle NCG Ch2, Underflow; Goldberg §Denormalized Numbers | Terbit: [Naskah](ch03-01b-float-formats.md) |
| RDI03.07 | Nol bertanda, tak hingga dan NaN | K22 Oracle NCG Ch2; Goldberg §Special Quantities; K21 background | Terbit: [Naskah](ch03-01b-float-formats.md) |
| RDI03.08 | Mode pembulatan dan ties-to-even | K22 Goldberg rounding dan Oracle Ch4; K23 N3096 Annex F.3–F.10 pp506–518 | Terbit: [Naskah](ch03-01c-float-rounding.md) |
| RDI03.09 | ULP, galat absolut dan relatif | K22 Goldberg §§Relative Error and Ulps, Guard Digits; Oracle Ch2 | Terbit: [Naskah](ch03-01c-float-rounding.md) |
| RDI03.10 | Flag pengecualian, overflow dan underflow | K21 WG background exceptions; K22 Oracle Ch4; K23 N3096 Annex F.3–F.10 pp506–518 | Terbit: [Naskah](ch03-01c-float-rounding.md) |
| RDI03.11 | Nonasosiativitas, cancellation, FMA dan reproduktibilitas | K22 Goldberg & Oracle Ch2/4; K23 N3096 Annex F.3–F.10; derivasi FMA orisinal | Terbit: [Naskah](ch03-01c-float-rounding.md) |
| RDI04.01 | Karakter abstrak, glyph, code point dan scalar value | K25 Unicode17 Ch2 §§2.1–2.7, Ch3 §3.4 | Terbit: [Naskah](ch04-01a-unicode-foundations.md) |
| RDI04.02 | ASCII, kodifikasi dan kompatibilitas | K26 RFC20 §§2–3; K25 Unicode17 Ch2 §§2.1–2.7 | Terbit: [Naskah](ch04-01a-unicode-foundations.md) |
| RDI04.03 | UTF-8 validasi, encode dan decode | K25 Unicode17 Ch3 §3.9; K26 RFC3629 §§1,3–4,6 | Terbit: [Naskah](ch04-01a-unicode-foundations.md) |
| RDI04.04 | UTF-16 surrogate dan UTF-32 | K25 Unicode17 Ch3 §3.9 | Terbit: [Naskah](ch04-01a-unicode-foundations.md) |
| RDI04.05 | Encoding schemes, BOM dan urutan byte | K25 Unicode17 Ch3 §§3.8–3.10; K26 RFC3629 §6 | Terbit: [Naskah](ch04-01a-unicode-foundations.md) |
| RDI04.06 | Normalisasi kanonis dan kompatibilitas | K25 Unicode17 Ch3 §3.11; UAX15 rev57 §§1.1–1.4 | Terbit: [Naskah](ch04-01b-normalization-data-encoding.md) |
| RDI04.07 | Grapheme cluster dan batas panjang teks | K25 UAX29 rev47 §§1,3,3.1.1 | Terbit: [Naskah](ch04-01b-normalization-data-encoding.md) |
| RDI04.08 | Base16, Base32 dan Base64 encoding data | K20 RFC4648 §§4,6,8 | Terbit: [Naskah](ch04-01b-normalization-data-encoding.md) |
| RDI04.09 | Padding, validasi, canonical dan base64url | K20 RFC4648 §§3–8 | Terbit: [Naskah](ch04-01b-normalization-data-encoding.md) |
| RDI04.10 | Roundtrip, kegagalan decoding dan desain kontrak teks | K25 Unicode17 Ch3 §§3.9–3.11; K26 RFC3629 §§3–4,6; K20 RFC4648 §§3–8 | Terbit: [Naskah](ch04-01b-normalization-data-encoding.md) |
| RDI05.01 | Operasi bitwise, mask dan ekstraksi field | K19 RV32I §§1.4.1–2; K6 §§3.3–4 pp48–55 | Terbit: [Naskah](ch05-01a-bitwise-boolean.md) |
| RDI05.02 | Aljabar Boolean sebagai aljabar himpunan bit | K6 §§3.3–4 pp48–55; K9 §II reprint pp472–476 | Terbit: [Naskah](ch05-01a-bitwise-boolean.md) |
| RDI05.03 | Tabel kebenaran, sintesis dan batas penyederhanaan | K6 §§3.3–4 dan Problems 3.5–6,3.13–16; K9 §II reprint pp472–476 | Terbit: [Naskah](ch05-01a-bitwise-boolean.md) |
| RDI05.04 | Kode Gray dan jarak transisi | K27 Princeton COS226 Fall 2010 slides30–32; proof reflected Gray orisinal | Terbit: [Naskah](ch05-01a-bitwise-boolean.md) |
| RDI05.05 | Jarak Hamming dan batas deteksi galat | K28 MIT18.200 S24 L21–22 pp1–5 | Terbit: [Naskah](ch05-01b-error-state-coding.md) |
| RDI05.06 | Paritas, pengulangan dan kode koreksi Hamming | K28 MIT18.200 S24 L21–22 pp1–5; penurunan SECDED orisinal | Terbit: [Naskah](ch05-01b-error-state-coding.md) |
| RDI05.07 | Pengodean keadaan binary, one-hot dan keadaan tidak sah | K28b MIT6.004 S17 Ch6; K6 §§5.4,9.2–9.4 | Terbit: [Naskah](ch05-01b-error-state-coding.md) |
| RDI05.08 | Invarian representasi dan batas jumlah keadaan | K28b MIT6.004 S17 Ch6; K6 §§5.4,9.2–9.4 | Terbit: [Naskah](ch05-01b-error-state-coding.md) |
| RDI06.01 | Bijection, aturan jumlah dan hasil kali | K6 §14.1–2 pp551–555, problems591–599 | Terbit: [Naskah](ch06-01a-counting-foundations.md) |
| RDI06.02 | Aturan hasil kali umum, percabangan dan permutasi parsial | K6 §14.3 pp555–559, problems591–599 | Terbit: [Naskah](ch06-01a-counting-foundations.md) |
| RDI06.03 | Pencacahan k-ke-satu, penempatan tak berlabel dan siklus | K6 §14.4 pp559–562, problems591–599 | Terbit: [Naskah](ch06-01a-counting-foundations.md) |
| RDI06.04 | Subset, kombinasi dan stars-and-bars | K6 §14.5 pp562–564, problems591–599 | Terbit: [Naskah](ch06-01a-counting-foundations.md) |
| RDI06.05 | Pemisahan berurutan, multiset dan teorema multinomial | K6 §14.6 pp564–567; problem families602–624 | Terbit: [Naskah](ch06-01b-counting-arguments.md) |
| RDI06.06 | Pencacahan campuran dan penanganan duplikasi | K6 §14.7 pp567–572; problem families602–624 | Terbit: [Naskah](ch06-01b-counting-arguments.md) |
| RDI06.07 | Prinsip pigeonhole, tabrakan dan keberadaan konstruktif | K6 §14.8 pp572–581; problem families602–624 | Terbit: [Naskah](ch06-01b-counting-arguments.md) |
| RDI06.08 | Inklusi–eksklusi, derangement, surjeksi dan totien | K6 §14.9 pp581–587; problem families602–624 | Terbit: [Naskah](ch06-01b-counting-arguments.md) |
| RDI06.09 | Identitas kombinatorial dan pembuktian dua cara | K6 §14.10 pp587–591; problem families602–624 | Terbit: [Naskah](ch06-01b-counting-arguments.md) |
| RDI07.01 | Deret pembangkit formal dan aljabar koefisien | K6 Ch15 pp627–646; deret formal | Terbit: [Naskah](ch07-01a-generating-functions.md) |
| RDI07.02 | Produk, konvolusi dan pencacahan komposisi | K6 Ch15 pp627–646; produk dan konvolusi | Terbit: [Naskah](ch07-01a-generating-functions.md) |
| RDI07.03 | Pembatasan pilihan dan ekstraksi koefisien | K6 Ch15 pp627–646; pencacahan dengan batas | Terbit: [Naskah](ch07-01a-generating-functions.md) |
| RDI07.04 | Fungsi rasional, pecahan parsial dan pole berulang | K6 Ch15 pp627–646; pecahan parsial formal | Terbit: [Naskah](ch07-01a-generating-functions.md) |
| RDI07.05 | Rekurensi diskret, ekspansi dan pembuktian induktif | K6 Ch21 pp867–889; induksi rekurensi | Terbit: [Naskah](ch07-01b-recurrences.md) |
| RDI07.06 | Rekurensi linear homogen dan akar karakteristik | K6 Ch21 pp867–889; akar karakteristik | Terbit: [Naskah](ch07-01b-recurrences.md) |
| RDI07.07 | Rekurensi nonhomogen dan deret pembangkit | K6 Ch15 pp627–646 dan Ch21 pp867–889 | Terbit: [Naskah](ch07-01b-recurrences.md) |
| RDI07.08 | Rekurensi divide-and-conquer dan batas pertumbuhan | K6 Ch21 pp867–889; analisis divide-and-conquer | Terbit: [Naskah](ch07-01b-recurrences.md) |
| RDI08.01 | Pengurutan topologis dan DAG | K6 §9.5 pp327–331 | Terbit: [Naskah](ch08-01a-posets.md) |
| RDI08.02 | Rantai, kedalaman dan penjadwalan unit | K6 §9.5 pp331–334 | Terbit: [Naskah](ch08-01a-posets.md) |
| RDI08.03 | Partisi antirantai dan batas tinggi-lebar | K6 §9.5 pp333–337 | Terbit: [Naskah](ch08-01a-posets.md) |
| RDI08.04 | Poset, penutupan dan diagram Hasse | K6 §9.6 pp337–338 | Terbit: [Naskah](ch08-01a-posets.md) |
| RDI08.05 | Downset, containment dan isomorfisme poset | K6 §§9.6–9.8 pp337–340 | Terbit: [Naskah](ch08-01a-posets.md) |
| RDI08.06 | Urutan total, produk dan keterbandingan | K6 §§9.8–9.9 pp340–341 | Terbit: [Naskah](ch08-01a-posets.md) |
| RDI08.07 | Relasi ekuivalen, quotient dan SCC | K6 §§9.10–9.11 pp341–343; SCC enrichment | Terbit: [Naskah](ch08-01a-posets.md) |
| RDI08.08 | Routing permutasi dan metrik jaringan | K6 Ch10 pp373–386, problems387–392; routing | Terbit: [Naskah](ch08-01b-networks.md) |
| RDI08.09 | Jaringan pohon biner dan array | K6 Ch10 pp373–386, problems387–392; jaringan pohon dan array | Terbit: [Naskah](ch08-01b-networks.md) |
| RDI08.10 | Jaringan butterfly dan batas kongesti | K6 Ch10 pp373–386, problems387–392; butterfly | Terbit: [Naskah](ch08-01b-networks.md) |
| RDI08.11 | Jaringan Beneš dan routing bebas kongesti | K6 Ch10 pp373–386, problems387–392; Beneš | Terbit: [Naskah](ch08-01b-networks.md) |
| RDI08.12 | Graf sederhana, derajat dan paritas | K6 Ch11 pp393–401; graf dan degree | Terbit: [Naskah](ch08-02a-undirected-graphs.md) |
| RDI08.13 | Isomorfisme dan batas invarian graf | K6 Ch11 pp393–401; isomorfisme | Terbit: [Naskah](ch08-02a-undirected-graphs.md) |
| RDI08.14 | Walk, path, siklus dan subgraf | K6 Ch11 pp393–401; path dan walk | Terbit: [Naskah](ch08-02a-undirected-graphs.md) |
| RDI08.15 | Komponen dan batas konektivitas | K6 Ch11 pp393–401; konektivitas | Terbit: [Naskah](ch08-02a-undirected-graphs.md) |
| RDI08.16 | Siklus ganjil dan pewarnaan dua warna | K6 Ch11 pp393–401; bipartit dan odd cycle | Terbit: [Naskah](ch08-02a-undirected-graphs.md) |
| RDI08.17 | Bridge, edge-connectivity dan lintasan saling bebas | K6 Ch11 pp393–401; bridge dan connectivity | Terbit: [Naskah](ch08-02a-undirected-graphs.md) |
| RDI08.18 | Matching bipartit dan teorema Hall | K6 §§11.5–7 pp401–417; Hall | Terbit: [Naskah](ch08-02b-matching-coloring.md) |
| RDI08.19 | Stabilitas matching dan contoh kegagalan | K6 §§11.5–7 pp401–417; stable matching | Terbit: [Naskah](ch08-02b-matching-coloring.md) |
| RDI08.20 | Deferred acceptance, invariant dan terminasi | K6 §§11.5–7 pp401–417; deferred acceptance | Terbit: [Naskah](ch08-02b-matching-coloring.md) |
| RDI08.21 | Optimalitas proposer dan batas utilitas | K6 §§11.5–7 pp401–417; optimalitas proposer | Terbit: [Naskah](ch08-02b-matching-coloring.md) |
| RDI08.22 | Pewarnaan graf dan batas greedy | K6 §§11.5–7 pp401–417; coloring | Terbit: [Naskah](ch08-02b-matching-coloring.md) |
| RDI08.23 | Pohon, hutan dan spanning tree | K6 §11.10 pp424–432; trees | Terbit: [Naskah](ch08-03a-trees-planarity.md) |
| RDI08.24 | Minimum spanning tree dan cut exchange | K6 §11.10 pp424–432; minimum spanning tree | Terbit: [Naskah](ch08-03a-trees-planarity.md) |
| RDI08.25 | Embedding planar dan rumus Euler | K6 Ch12 pp473–492; Euler | Terbit: [Naskah](ch08-03a-trees-planarity.md) |
| RDI08.26 | Derajat muka dan batas planar | K6 Ch12 pp473–492; planar bounds | Terbit: [Naskah](ch08-03a-trees-planarity.md) |
| RDI08.27 | Teorema lima warna dan batas | K6 Ch12 pp473–492; five-color | Terbit: [Naskah](ch08-03a-trees-planarity.md) |
| RDI08.28 | Polihedron regular, minor dan subdivision | K6 Ch12 pp473–492; regular polyhedra/minor/subdivision | Terbit: [Naskah](ch08-03a-trees-planarity.md) |
| RDI09.01 | Ruang sampel, kejadian dan ukuran peluang | K6 §16.1–2 pp667–674 | Terbit: [Naskah](ch09-01a-probability-foundations.md) |
| RDI09.02 | Hasil tidak ekuiprobabel dan pohon kejadian | K6 §16.2 pp670–674 | Terbit: [Naskah](ch09-01a-probability-foundations.md) |
| RDI09.03 | Model kebijakan observasi dan peristiwa tersembunyi | K6 §16.1,16.2 pp667–674 | Terbit: [Naskah](ch09-01a-probability-foundations.md) |
| RDI09.04 | Komplemen, tabrakan dan batas union | K6 §§16.3–16.4 pp675–684 | Terbit: [Naskah](ch09-01a-probability-foundations.md) |
| RDI09.05 | Kejadian tak hingga terhitung dan pengulangan | K6 §16.5 pp684–690 | Terbit: [Naskah](ch09-01a-probability-foundations.md) |
| RDI09.06 | Perbandingan distribusi dan batas model | K6 §§16.2–16.5 pp670–690; problem family pp691–696 | Terbit: [Naskah](ch09-01a-probability-foundations.md) |
| RDI10.01 | Peluang bersyarat dan informasi pengamatan | K6 §§17.1–17.2 pp697–701 | Terbit: [Naskah](ch10-01a-conditional-independence.md) |
| RDI10.02 | Aturan rantai dan pohon bersyarat | K6 §§17.3–17.4 pp701–704 | Terbit: [Naskah](ch10-01a-conditional-independence.md) |
| RDI10.03 | Sampling tanpa pengembalian dan campuran | K6 §17.4 pp704–712; source order-stat counterexample p704 | Terbit: [Naskah](ch10-01a-conditional-independence.md) |
| RDI10.04 | Bayes, base rate dan invers likelihood | K6 §§17.4–17.5 pp704–711 | Terbit: [Naskah](ch10-01a-conditional-independence.md) |
| RDI10.05 | Paradoks Simpson dan interpretasi peluang | K6 §§17.6–17.7 pp712–714 | Terbit: [Naskah](ch10-01a-conditional-independence.md) |
| RDI10.06 | Independensi pasangan dan peristiwa | K6 §17.8 pp714–717 | Terbit: [Naskah](ch10-01a-conditional-independence.md) |
| RDI10.07 | Independensi k-arah dan batas asumsi | K6 §17.8 pp717–720; problem family pp721–738 | Terbit: [Naskah](ch10-01a-conditional-independence.md) |
| RDI11.01 | Variabel acak, kejadian dan indikator | K6 §18.1 pp739–742 | Terbit: [Naskah](ch11-01a-random-variables.md) |
| RDI11.02 | Distribusi gabungan, independensi dan transformasi | K6 §18.1 pp740–743 | Terbit: [Naskah](ch11-01a-random-variables.md) |
| RDI11.03 | PMF, CDF dan dukungan | K6 §§18.2–18.3 pp743–746 | Terbit: [Naskah](ch11-01a-random-variables.md) |
| RDI11.04 | Bernoulli, uniform diskret dan binomial | K6 §18.3 pp745–750 | Terbit: [Naskah](ch11-01a-random-variables.md) |
| RDI11.05 | Ambang acak dan perbandingan distribusi | K6 §18.3.3 pp746–749; problem families772–788 | Terbit: [Naskah](ch11-01a-random-variables.md) |
| RDI11.06 | Ekspektasi dan transformasi nonlinear | K6 Ch18 pp751–771; nonlinear transforms | Terbit: [Naskah](ch11-01b-expectation.md) |
| RDI11.07 | Ekspektasi bersyarat dan hukum total | K6 Ch18 pp751–771; conditional expectation | Terbit: [Naskah](ch11-01b-expectation.md) |
| RDI11.08 | Waktu tunggu geometrik dan kegagalan | K6 Ch18 pp751–771; geometric response | Terbit: [Naskah](ch11-01b-expectation.md) |
| RDI11.09 | Linearitas, produk independen dan pencacahan indikator | K6 Ch18 pp751–771; linearity/product/indicators | Terbit: [Naskah](ch11-01b-expectation.md) |
| RDI11.10 | Coupon collector dan ekspektasi tak hingga | K6 Ch18 pp751–771; coupon collector | Terbit: [Naskah](ch11-01b-expectation.md) |
| RDI12.01 | Ketaksamaan Markov, shift dan ketajaman | K6 Ch19 pp789–817, exercises818–837; Markov | Terbit: [Naskah](ch12-01a-variance-tail-bounds.md) |
| RDI12.02 | Simpangan baku, Chebyshev dan Cantelli | K6 Ch19 pp789–817, exercises818–837; Chebyshev dan Cantelli orisinal | Terbit: [Naskah](ch12-01a-variance-tail-bounds.md) |
| RDI12.03 | Variansi, kovariansi dan korelasi | K6 Ch19 pp789–817, exercises818–837; variance/covariance | Terbit: [Naskah](ch12-01a-variance-tail-bounds.md) |
| RDI12.04 | Variansi Bernoulli, binomial dan geometrik | K6 Ch19 pp789–817, exercises818–837; Bernoulli/binomial/geometric | Terbit: [Naskah](ch12-01a-variance-tail-bounds.md) |
| RDI12.05 | Estimator sampling dan ukuran sampel | K6 Ch19 pp789–817, exercises818–837; sampling | Terbit: [Naskah](ch12-01b-sampling-concentration.md) |
| RDI12.06 | Confidence dan posterior: batas interpretasi | K6 Ch19 pp789–817, exercises818–837; interpretasi confidence | Terbit: [Naskah](ch12-01b-sampling-concentration.md) |
| RDI12.07 | Chernoff dan kejadian independen nol | K6 Ch19 pp789–817, exercises818–837; Chernoff | Terbit: [Naskah](ch12-01b-sampling-concentration.md) |
| RDI12.08 | Ekor berat, ekspektasi tak hingga dan pengulangan | K6 Ch19 pp789–817, exercises818–837; heavy tail | Terbit: [Naskah](ch12-01b-sampling-concentration.md) |
| RDI13.01 | Random walk berhingga dan hitting probability | K6 Ch20 pp839–853, exercises854–864; finite walk | Terbit: [Naskah](ch13-01a-random-walk.md) |
| RDI13.02 | Waktu serap rata-rata, drift dan batas | K6 Ch20 pp839–853, exercises854–864; absorption | Terbit: [Naskah](ch13-01a-random-walk.md) |
| RDI13.03 | Random walk tak berbatas dan mean tak hingga | K6 Ch20 pp839–853, exercises854–864; unbounded walk | Terbit: [Naskah](ch13-01a-random-walk.md) |
| RDI13.04 | Transisi graf, distribusi stasioner dan damping | K6 Ch20 pp839–853, exercises854–864; graph transition/stationary | Terbit: [Naskah](ch13-01a-random-walk.md) |
| RDI14.01 | Spesifikasi format data dan bukti roundtrip | K19 RV32I §1.1; K20 RFC4648; K25 Unicode Ch3; K26 RFC3629 §§3–4; kontrak orisinal | Terbit: [Naskah](ch14-01a-representation-audit.md) |
| RDI14.02 | Pemodelan diskret, batas keadaan dan ketepatan numerik | K6 §§14.1–14.5,14.8–14.9 pp551–564,572–587; K23 N1275 §4, K24 | Terbit: [Naskah](ch14-01a-representation-audit.md) |
| RDI14.03 | Audit klaim probabilitas dan representasi | K6 Ch16–19 pp667–817; audit probabilitas dan checksum orisinal | Terbit: [Naskah](ch14-01a-representation-audit.md) |
| RDI14.04 | Evaluasi akhir Representation of Information & Discrete Mathematics | Sintesis naskah RDI01–14 dan locator K6,K19–K28b; soal orisinal | Terbit: [Naskah](ch14-01b-final-assessment.md) |

## Batas cakupan

K6 MIT Mathematics for Computer Science revisi 2015: pembagian/kongruensi, graf, pencacahan, fungsi pembangkit/rekurensi dan peluang; konsep logika, himpunan, ketakterhinggaan, automata dan computability telah diajarkan di PCO, bukan dihitung lagi. Bagian teori bilangan seperti RSA atau kriptografi bukan sasaran domain ini. Standar IEEE754 lengkap belum tersedia; detail numerical didukung K21 background, K22 sumber aktual dan K23 draf, bukan klaim konformansi norma. K18 Petzold 2000 hanya sampel resmi dan errata yang terbaca. K25 Unicode17 dan RFC dikutip per bagian; pengujian matematis/JS bukan validasi konformansi semua versi. Arsitektur, transistor dan C sesungguhnya dibahas pada domain selanjutnya. 942 unit matematika dan 129 PCO tidak dihitung kembali.
