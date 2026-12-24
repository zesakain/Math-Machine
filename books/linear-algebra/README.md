# Linear Algebra

**Prasyarat:** [Basic Math](../basic-math/README.md), [Precalculus](../precalculus/README.md), [Calculus I](../calculus-1/README.md). Ketiganya telah mempunyai bukti lengkap dan gerbang strict terverifikasi. Sejumlah bukti menggunakan integral dan fungsi eksponensial dari Calculus I; jangan memakai teori Calc II yang belum dibangun.

## Status naskah

**LA-v1 — 147 unit pedagogis dalam 13 bab; 147/147 unit telah memiliki bukti lengkap.** [Peta lengkap dan ledger](COVERAGE.md). Penyebut dibekukan dari sumber yang telah dibaca aktual. Struktur berangkat dari sistem linear dan kombinasi vektor, menuju matriks, representasi ruang, determinan, spectral theory, ortogonalitas, SVD, quadratic forms, Jordan dan recurrence, dengan bukti dan aplikasi matematis tanpa perangkat lunak.

- [LA 1.1 A — Sistem linear dan eliminasi Gaussian](ch01-01a-gaussian-elimination.md)
- [LA 1.1 B — Vektor dan struktur sistem linear](ch01-01b-vector-system-structure.md)
- [LA 1.1 C — Evaluasi integratif](ch01-01c-mastery.md)
- [LA 2.1 A — Operasi matriks](ch02-01a-matrix-operations.md)
- [LA 2.1 B — Invers dan matriks elementer](ch02-01b-inverse-elementary.md)
- [LA 2.1 C — Evaluasi integratif aljabar matriks](ch02-01c-mastery.md)
- [LA 3.1 A — Faktorisasi LU, pivoting dan banyak ruas kanan](ch03-01a-lu-factorization.md)
- [LA 3.1 B — LDU, LDLᵀ, biaya dan ketelitian](ch03-01b-ldlt-cost.md)
- [LA 3.1 C — Evaluasi integratif](ch03-01c-mastery.md)
- [LA 4.1 A — Dependensi, span, subruang, basis dan dimensi](ch04-01a-dependence-subspaces.md)
- [LA 4.1 B — Basis, kernel, ruang kolom, rank-nullity](ch04-01b-basis-rank-nullity.md)
- [LA 4.1 C — Evaluasi integratif](ch04-01c-mastery.md)
- [LA 5.1 A — Determinan dan sifat-sifat](ch05-01a-determinant-properties.md)
- [LA 5.1 B — Adjugat, Cramer, cross product, Schur dan blok](ch05-01b-adjugate-cross-block.md)
- [LA 5.1 C — Evaluasi integratif determinan](ch05-01c-mastery.md)
- [LA 6.1 A — Transformasi linear, basis dan koordinat](ch06-01a-linear-maps-bases.md)
- [LA 6.1 B — Similaritas, proyeksi dan geometri afin](ch06-01b-similarity-affine.md)
- [LA 6.1 C — Evaluasi integratif transformasi](ch06-01c-mastery.md)
- [LA 7.1 A — Nilai eigen, polinomial karakteristik dan multiplicity](ch07-01a-eigen-characteristic.md)
- [LA 7.1 B — Diagonalisasi, kompleks, powers dan Cayley–Hamilton](ch07-01b-diagonalization.md)
- [LA 7.1 C — Evaluasi integratif eigen](ch07-01c-mastery.md)
- [LA 8.1 A — Produk dalam, norma dan proyeksi](ch08-01a-inner-products-projections.md)
- [LA 8.1 B — Komplemen ortogonal, Fredholm dan Gram](ch08-01b-complements-fredholm-gram.md)
- [LA 8.1 C — Evaluasi integratif produk dalam](ch08-01c-mastery.md)
- [LA 9.1 A — Gram–Schmidt, QR dan matriks ortogonal](ch09-01a-gram-schmidt-qr.md)
- [LA 9.1 B — Kuadrat terkecil, proyeksi dan pemodelan](ch09-01b-least-squares.md)
- [LA 9.1 C — Evaluasi integratif ortogonalitas dan least squares](ch09-01c-mastery.md)
- [LA 10.1 A — Teorema spektral, SVD dan pseudoinvers](ch10-01a-spectral-svd.md)
- [LA 10.1 B — Bentuk kuadratik, inersia dan Sylvester](ch10-01b-quadratic-inertia.md)
- [LA 10.1 C — Hasil bagi Rayleigh, kongruensi dan generalized eigen](ch10-01c-generalized-eigen.md)
- [LA 10.1 D — Evaluasi integratif spektral dan bentuk kuadratik](ch10-01d-mastery.md)
- [LA 11.1 A — Ruang abstrak, basis matriks/polinomial dan transformasi](ch11-01a-abstract-spaces.md)
- [LA 11.1 B — Integral produk dalam, Legendre, Rodrigues dan proyeksi](ch11-01b-legendre-projection.md)
- [LA 11.1 C — Evaluasi integratif ruang abstrak](ch11-01c-mastery.md)
- [LA 12.1 A — Jordan, ruang eigen tergeneralisasi dan bentuk normal](ch12-01a-jordan.md)
- [LA 12.1 B — Dinamika diskret, recurrence dan Markov](ch12-01b-discrete-dynamics.md)
- [LA 12.1 C — Gershgorin, Jacobi, norma dan eksponensial hingga](ch12-01c-matrix-norm-jacobi-exp.md)
- [LA 12.1 D — Evaluasi integratif Jordan dan dinamika](ch12-01d-mastery.md)
- [LA 13.1 A — Sintesis geometri, frame dan arah utama](ch13-01a-algebraic-geometry-synthesis.md)
- [LA 13.1 B — Audit validitas teorema dan koreksi sumber](ch13-01b-validity-audit.md)
- [LA 13.1 C — Gerbang akhir 13 bab: 52 soal dan 4 tantangan](ch13-01c-final-mastery.md)
- **Domain berikutnya:** [Calculus II](../calculus-2/README.md), termasuk jembatan wajib R5b yang belum dituntaskan di LA.

## Urutan bab

- **LA01** — Sistem linear, vektor dan eliminasi Gaussian (12 unit)
- **LA02** — Aljabar matriks, invers dan operasi elementer (13 unit)
- **LA03** — Faktorisasi LU, pivoting dan struktur eliminasi (9 unit)
- **LA04** — Independensi, subruang, basis, kernel dan rank (14 unit)
- **LA05** — Determinan, orientasi dan blok matriks (14 unit)
- **LA06** — Transformasi linear dan perubahan basis (10 unit)
- **LA07** — Eigenvalue, eigenspace dan diagonalization (13 unit)
- **LA08** — Produk dalam, ortogonalitas dan proyeksi (10 unit)
- **LA09** — Gram–Schmidt, QR, ortogonal matrices dan least squares (11 unit)
- **LA10** — Simetri, spectral theorem, SVD dan bentuk kuadratik (15 unit)
- **LA11** — Ruang vektor abstrak dan ruang fungsi (8 unit)
- **LA12** — Jordan, matriks diskret dan jembatan dinamika (14 unit)
- **LA13** — Sintesis geometris, batas sumber dan gerbang akhir (4 unit)

## Peta sumber

R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, 15 Agustus 2023, PDF pengguna Ch1–5 hlm.1–191 aktual dibaca. PDF tersebut hanya 197 halaman, meskipun daftar isi memuat Ch6–7. Untuk bagian yang tidak tercakup, R5b [manuskrip lengkap resmi penulis, 20 Agustus 2023](https://homepages.uc.edu/~kormanp/Text1.pdf) 304 halaman, Ch6 pp192–253 dan Ch7 pp254–296 aktual dibaca; [koreksi resmi](https://homepages.uc.edu/~kormanp/Corrections-LA.pdf) memisahkan pagination buku terbit dari manuskrip. Tidak menyatakan dua versi identik byte-for-byte.

R5a adalah jangkar utama Linear Algebra. R5b menyediakan unit aljabar lanjutan dan jembatan yang memerlukan Calculus II; bagian continuous ODE/series, Hessian/Jacobian/IFT, vector curves/surfaces, multiple integrals dan fundamental forms lengkap dipetakan dengan halaman dan batasnya pada [cakupan 1:1](COVERAGE.md). Tidak ada unit sumber yang sengaja dihilangkan; penempatan prasyarat dipisahkan. R8 geometri, Basic Math, PC dan CI mendukung konsep tanpa dihitung ulang.

[Register referensi dan kredit](../../REFERENCES.md). Setiap naskah baru memakai halaman aktual yang relevan, bukti/hypotesis/counterexample, latihan orisinal dengan solusi, dan tidak menandai bukti untuk judul semata. Gerbang akhir menguji eliminasi, basis, rank, transformasi, eigen, ortogonality, quadratic forms, generalized eigenvalue, Jordan dan aplikasi diskret.
