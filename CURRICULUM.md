# Kurikulum Matematika Math-Machine

## Tujuan fase aktif

Menguasai lima domain matematika secara berurutan sebelum kembali ke komputasi. Seluruh materi adalah satu naskah terintegrasi dengan batas domain yang jelas; setiap domain dapat dibaca melalui navigasi sendiri. Komputasi, C/C++, compiler, LLVM, graphics dan Vulkan **ditunda**.

| Urutan | Domain | Batas materi |
|---|---|---|
| 1 | [Basic Math](books/basic-math/README.md) | Bilangan, aritmetika, aljabar elementer, pembuktian, seluruh geometri sekolah, dan fondasi jembatan Lang. |
| 2 | [Precalculus](books/precalculus/README.md) | Fungsi, grafik, polinomial, eksponensial, logaritma, trigonometri, dan jembatan limit. |
| 3 | [Calculus I](books/calculus-1/README.md) | Limit formal, kontinuitas, diferensial, turunan, dan integral dasar. |
| 4 | [Linear Algebra](books/linear-algebra/README.md) | Vektor, sistem persamaan, matriks, ruang vektor, transformasi, eigen, dan ortogonalitas. |
| 5 | [Calculus II](books/calculus-2/README.md) | Teknik integral lanjutan, deret, Taylor, kurva parametrik/polar, dan pengantar kalkulus lanjut. |

[Referensi dan kredit](REFERENCES.md) · [Naskah monolitik](BOOK.md)

## Metode pedagogis wajib

- Ajarkan dari objek konkret, pertanyaan pemicu, intuisi, simbol, dan definisi. Periksa prasyarat sebelum menaikkan abstraksi.
- Beri setiap jargon baru kartu istilah: padanan Indonesia/Inggris, etimologi yang dapat diperiksa, makna teknis formal, contoh, noncontoh, kondisi dan pembatasan. Tidak mengarang riwayat kata.
- Epistemologi: bedakan definisi, aksioma, teorema, asumsi model, contoh, eksperimen, dan bukti. Nyatakan apa yang membenarkan klaim dan apa yang belum dibuktikan. Jangan membuktikan hukum umum hanya dari contoh.
- Derivasi langkah demi langkah, sebutkan aturan dan syarat tiap perubahan; tunjukkan kasus batas dan penyangkal. Penjelasan tidak boleh berakhir pada "sudah jelas" untuk langkah penting.
- Latihan berjenjang dengan pembahasan yang dipisahkan; pemeriksaan penguasaan tanpa kunci di bagian yang sama.
- Setiap pengambilan konsep atau metode diberi kredit di subbagian, lengkap dengan sumber dan halaman yang telah diperiksa; daftar referensi memperjelas status sudah dibaca dan baru direncanakan.
- Pengembangan kontinu dan orisinal, tidak menyalin terjemahan buku. Tidak mengejar halaman dengan repetisi.

## Prasyarat dan rute

Basic Math mengintegrasikan seluruh cakupan 17 bab dan interlude R1 Lang, 11 bab ajar serta lampiran R2 Ellis–Burzynski, dan 12 bab/55 seksi [High School Geometry](books/basic-math/geometry/README.md) R8 Lang–Murrow. [Audit cakupan dan urutan belajar](books/basic-math/README.md) memetakan ketiganya (lihat [audit 243 entri seksi dan unit (242 daftar isi + R1 I.5)](books/basic-math/COVERAGE.md)), termasuk fondasi jembatan R1 (trigonometri, geometri analitik, fungsi, pemetaan, kompleks, induksi, penjumlahan, dan determinan dasar). Pendalaman di domain berikutnya tidak menggugurkan materi fondasi. Setelah prasyarat ini, Precalculus mengorganisasi fungsi dan trigonometri yang dibutuhkan Kalkulus. Calculus I membangun limit, turunan dan integral dasar. Linear Algebra memperluas geometri menjadi sistem linear dan ruang vektor. Calculus II meneruskan integrasi dan deret.

Kelulusan per domain: mampu menjelaskan definisi sendiri, melakukan derivasi, menyelesaikan soal baru, memberikan kontra-contoh, dan membaca syarat teorema. Target 80% dengan remediasi konsep kritis. Tidak ada jadwal wajib lulus.

## Penulisan

Baca [rencana Basic Math](books/basic-math/README.md), lalu halaman domain berikutnya dari tabel. Naskah 0.1, 0.2, 0.3, [0.4/E1](books/basic-math/ch00-04-e1-mastery.md), 1.1, 1.2, 1.3 A–B, [1.4](books/basic-math/ch01-04-logic.md), [2.1 A](books/basic-math/ch02-01-real.md), [2.1 B](books/basic-math/ch02-01b-laws.md), [2.1 C](books/basic-math/ch02-01c-signed.md), [2.2 A](books/basic-math/ch02-02-inequalities.md), [2.2 B](books/basic-math/ch02-02b-order-proofs.md), [2.3 A](books/basic-math/ch02-03-exponents.md), [2.3 B](books/basic-math/ch02-03b-integer-powers.md), [2.3 C](books/basic-math/ch02-03c-scientific-notation.md), [2.3 D](books/basic-math/ch02-03d-rational-powers.md), [2.4 A/E2](books/basic-math/ch02-04a-e2-mastery.md), [2.4 B/E3](books/basic-math/ch02-04b-e3-mastery.md), [3.1 A](books/basic-math/ch03-01-polynomials.md), [3.1 B](books/basic-math/ch03-01b-polynomial-products.md), [3.1 C](books/basic-math/ch03-01c-special-products.md), [3.1 D](books/basic-math/ch03-01d-structure-evaluation.md), [3.1 E/E4](books/basic-math/ch03-01e-e4-mastery.md), [3.2 A](books/basic-math/ch03-02a-missing-factors.md) dan [3.2 B](books/basic-math/ch03-02b-gcf-grouping.md) dan [3.2 C](books/basic-math/ch03-02c-special-factors.md) dan [3.2 D](books/basic-math/ch03-02d-monic-trinomials.md) dan [3.2 E](books/basic-math/ch03-02e-nonmonic-trinomials.md) dan [3.2 F/E6](books/basic-math/ch03-02f-e6-mastery.md) dan [3.3 A](books/basic-math/ch03-03a-square-roots.md) dan [3.3 B](books/basic-math/ch03-03b-radical-products-quotients.md) dan [3.3 C](books/basic-math/ch03-03c-radical-sums-inverse.md) dan [3.4 A](books/basic-math/ch03-04a-radical-equations.md) dan [3.4 B/E9](books/basic-math/ch03-04b-e9-mastery.md) dan [4.1 A](books/basic-math/ch04-01a-rational-expressions.md) dan [4.1 B](books/basic-math/ch04-01b-rational-products.md) dan [4.1 C](books/basic-math/ch04-01c-rational-lcd.md) dan [4.1 D](books/basic-math/ch04-01d-rational-sums.md) dan [4.1 E](books/basic-math/ch04-01e-complex-fractions.md), [4.1 F](books/basic-math/ch04-01f-polynomial-division.md), [4.2 A](books/basic-math/ch04-02a-rational-equations.md), [4.2 B](books/basic-math/ch04-02b-rational-models.md), [4.2 C/E8](books/basic-math/ch04-02c-e8-mastery.md), [4.3 A](books/basic-math/ch04-03a-quadratic-factoring.md), [4.3 B](books/basic-math/ch04-03b-extraction-completing-square.md), [4.3 C](books/basic-math/ch04-03c-quadratic-formula.md), [4.3 D](books/basic-math/ch04-03d-quadratic-applications.md), [4.3 E](books/basic-math/ch04-03e-graph-parabola.md), [4.3 F/E10](books/basic-math/ch04-03f-e10-mastery.md), [4.4 A](books/basic-math/ch04-04a-linear-pairs.md), [4.4 B/E5](books/basic-math/ch04-04b-e5-mastery.md), [4.4 C](books/basic-math/ch04-04c-coordinate-plane.md), [4.4 D](books/basic-math/ch04-04d-linear-graphs.md), [4.4 E](books/basic-math/ch04-04e-slope-intercept.md), [4.4 F](books/basic-math/ch04-04f-equations-halfplanes.md), [4.4 G/E7](books/basic-math/ch04-04g-e7-mastery.md), [4.5 A](books/basic-math/ch04-05a-linear-systems.md), [4.5 B](books/basic-math/ch04-05b-system-applications.md), [4.5 C/E11](books/basic-math/ch04-05c-e11-mastery.md), [4.6](books/basic-math/ch04-06-reference-glossary.md) serta [geometri 5.1](books/basic-math/geometry/ch05-01-points-lines-distance.md), [5.1 B](books/basic-math/geometry/ch05-01b-distance-constructions.md), [5.2 A](books/basic-math/geometry/ch05-02a-angles.md), [5.2 B–C](books/basic-math/geometry/ch05-02b-proofs-perpendicular.md), [5.3](books/basic-math/geometry/ch05-03-triangle-angles-reflection.md), [6.1](books/basic-math/geometry/ch06-01-coordinate-geometry.md) sudah tersedia; urutan penulisan selanjutnya seluruh geometri yang tersisa (mulai Bab 6.2), dan fondasi jembatan, sebelum Precalculus. Buku berkembang secara bertahap.

[Rencana komputasi sebelumnya disimpan untuk fase berikutnya](roadmap/COMPUTING-DEFERRED.md). Arsip itu bukan urutan aktif.
