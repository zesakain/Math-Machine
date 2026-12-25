# Audit cakupan Linear Algebra

**LA-v1 — 147 unit pedagogis dalam 13 bab, 147/147 unit telah memiliki bukti naskah.**

Peta ini dibekukan dari pembacaan aktual sumber Korman, bukan sekadar daftar isi. Unit merupakan kelompok konsep, pembuktian, metode, kasus batas, serta keluarga latihan. Basic Math/Precalculus/Calculus I tidak dihitung ulang. Bagian yang menggunakan teori dasar adalah jembatan dan menambah struktur aljabar yang baru. Status terbit hanya berubah setelah naskah, sumber halaman, bukti dan latihan diperiksa.

## Sumber primer dan masalah versi

- **R5a:** Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip 15 Agustus 2023, PDF unggahan Space pengguna `lin-algebra(1).pdf` (197 halaman PDF; halaman cetak 1–191 setelah pengantar, offset PDF +6). Ch1–5, termasuk latihan, dibaca aktual. Daftar isi mencantumkan Ch6–7 sampai 296, tetapi kedua unggahan pengguna tidak memuat halaman tersebut.
- **R5b:** [Manuskrip lengkap, 20 Agustus 2023](https://homepages.uc.edu/~kormanp/Text1.pdf), publikasi resmi penulis di University of Cincinnati (304 halaman PDF; daftar isi dan nomor halaman cetak sesuai). Ch6 hlm.192–253 dan Ch7 hlm.254–296 dibaca aktual sebagai suplemen sumber yang hilang. Tidak diklaim sebagai bagian dari PDF yang diunggah pengguna.
- **R5c:** [Koreksi resmi penulis](https://homepages.uc.edu/~kormanp/Corrections-LA.pdf), untuk versi buku terbit; nomor halaman terbit berbeda dari manuskrip. Koreksi dipadankan dengan konsep/halaman manuskrip, bukan dipindahkan berdasarkan angka halaman saja.
- R8 geometri (Lang–Murrow), R1 dan R2 fondasi sebelumnya, serta Calculus I menjadi prasyarat. Vektor, determinan 2×2 dasar, trigonometri dan geometri yang sudah ditutup bukan unit baru kecuali benar-benar dibuktikan dalam struktur Linear Algebra.

## Batas 1:1 antardomain

Ch1–5 R5a seluruhnya menjadi cakupan LA-v1. Dari Ch6–7 R5b, semua keluarga aljabar yang tidak membutuhkan Calc II juga masuk LA-v1: Jordan, recurrence, Markov, Gershgorin/Jacobi, norma matriks, finite-mode matrix exponential, LDU/LDLᵀ, kriteria Sylvester, generalized symmetric eigenproblem, dan aljabar bentuk kuadratik. Bagian analisis lanjutan dicatat sebagai **jembatan wajib Calc II**, bukan dihapus atau dinyatakan selesai. Pembaca akan mempunyai alat aljabar sebelum menangani prasyarat deret, ODE, kalkulus multivariabel, integral berganda dan diferensial geometri.

| Sumber R5b | Lingkup aljabar LA-v1 | Jembatan wajib yang tetap terbuka untuk Calculus II |
|---|---|---|
| §6.1 hlm.192–201 | eigenmodes dan finite constant-coefficient verification LA12.13 | teori lengkap sistem diferensial linear homogen, matriks fundamental, IVP dan uniqueness pada sistem umum |
| §6.2 hlm.201–206 | conjugate spectra LA07.08, Jordan complex modes LA12.04 | orbit/periodisitas sistem real, stability classification continuous |
| §6.3 hlm.207–213 | norm/finite nilpotent LA12.12–13 | matrix exponential melalui deret power, konvergensi/diferensiasi, product commuting dengan absolute convergence, determinant–trace, skew/symmetric |
| §6.4 hlm.214–228 | generalized eigenspace, Jordan chain/basis/block, powers LA12.01–04 | seluruh mode polynomial-exponential, fundamental matrix, sistem variabel koefisien, orde diferensial dan complex real modes |
| §6.5 hlm.228–244 | prasyarat Fredholm LA08.08, invariant aljabar | nonhomogeneous IVP, resonance, variation of parameters/Duhamel, periodic monodromy/Fredholm, Floquet/Massera dengan syarat, Hamiltonian/symplectic, Liouville dan Wronskian |
| §6.6 hlm.244–253 | discrete recurrence, companion, Markov, Perron, affine fixed point, Gershgorin/Jacobi LA12.05–11 | tidak ada materi komputasi perangkat lunak; latihan coding dinyatakan ditunda, matematika algoritme dan bukti tetap diajarkan |
| §7.1 hlm.254–263 | LDU/LDLᵀ LA03.07, Sylvester LA10.11 | Hessian Taylor multivariabel, critical point tests dengan syarat, local vs global optimization |
| §7.2 hlm.263–268 | perubahan basis/chain sebagai aljabar prasyarat LA06 | Jacobian sebagai derivative linear, chain/inverse, IFT lokal, parameterisasi/rank, perubahan variabel integral berganda dan polar/spherical |
| §7.3 hlm.268–276 | vektor/base/normal sebagai prasyarat LA01/05/06 | vector-valued curves, arc length, unit speed, curvature, surfaces/seams, surface of revolution, tangent plane |
| §7.4 hlm.276–284 | Gram dan metric sebagai prasyarat LA08/10 | first fundamental form, angle, conformality/Mercator, elemen area dan surface integral dengan chart/multiplicity |
| §7.5 hlm.284–291 | generalized symmetric eigenproblem dan Rayleigh quotient LA10.14 | second fundamental form, normal curvature, orientation dan Taylor surface dengan syarat regular |
| §7.6 hlm.291–296 | eigendirections/kuadratik sebagai jembatan LA13.02 | Euler normal curvature, principal/Gaussian curvature, local second-order shape, torus/surface exercise families dan degenerate cases |

Pembuktian khusus Rodrigues polinomial Legendre dalam LA11 mencakup identitas product+FTC yang diperlukan untuk integrasi parsial berulang pada polinomial; teori umum teknik integration by parts tetap Calc II. LA12 dapat memverifikasi mode matrix exponential diagonal/Jordan dengan exp skalar dan polinomial nilpoten berhingga tanpa menyatakan konvergensi deret umum; pembuktian deret sesudah prasyarat. LA13 tidak mengklaim penguasaan Hessian/kelengkungan hanya dari aljabar generalized eigenproblem.

## Koreksi sumber yang wajib ditangani

Sumber R5 mengandung beberapa pernyataan yang perlu hipotesis atau koreksi. Catat dan buktikan bentuk yang benar dalam unit terkait, bukan menyalin pernyataan yang gagal.

- §1.1 skala baris memerlukan faktor taknol, operasi tambah adalah row replacement yang reversible; jumlah persamaan/variabel tidak cukup untuk klasifikasi.
- §1.2.1 RREF umum bukan diagonal penuh, koreksi contoh parametrik p18.
- §§2.2–2.5 inverse tidak boleh diasumsikan untuk membuktikan pivot; LU tanpa swap bersyarat, PA=LU melacak multiplier, basis subruang memerlukan nonempty/zero, pivot column basis memakai kolom asli.
- §3.3.2 formula blok p97 salah: untuk A₁=diag(1,2), A₄=diag(3,4), A₂=A₃=I₂, determinan aktual 14, bukan 23. Gunakan komplemen Schur dengan hipotesis invertibel dan kasus triangular/blok diagonal.
- §4.3 commuting diagonalizable memberi basis eigen bersama bila field dan diagonalizability berlaku, bukan seluruh himpunan eigenvectors sama; karakteristik n akar dihitung dengan multiplicity di C.
- §§5.1–5.5 panjang proyeksi harus absolut, GS memerlukan independensi, Q rectangular tidak berarti QQᵀ=I; transformasi di basis nonorthogonal memerlukan Gram, SVD eigenvalue 0 tidak memberi eigenvector Ax.
- §§5.6–5.7 inertia inkl nol, Rayleigh x≠0, Legendre P_n(1)=1 bukan P_n(0)=1.
- §6.4 basis eigen arbitrary tidak menjamin chain Jordan bisa diperpanjang; konstruksi melalui kernel filtration. §6.3 bound norma Frobenius e^A harus memperhitungkan ||I||_F=√n. §6.6 convergence Jacobi tidak dijamin oleh SPD saja.
- §7.1 Sylvester menggunakan leading principal minors, bedakan principal minor umum. §7.5 B⁻¹A tidak harus simetris; untuk B SPD, similar ke B^−1/2 A B^−1/2 yang simetris, sehingga generalized eigenvalues real dan B-orthonormal basis.

## Ringkasan

| Bab | Unit | Terbit | Tersisa |
|---|---:|---:|---:|
| LA01 — Sistem linear, vektor dan eliminasi Gaussian | 12 | 12 | 0 |
| LA02 — Aljabar matriks, invers dan operasi elementer | 13 | 13 | 0 |
| LA03 — Faktorisasi LU, pivoting dan struktur eliminasi | 9 | 9 | 0 |
| LA04 — Independensi, subruang, basis, kernel dan rank | 14 | 14 | 0 |
| LA05 — Determinan, orientasi dan blok matriks | 14 | 14 | 0 |
| LA06 — Transformasi linear dan perubahan basis | 10 | 10 | 0 |
| LA07 — Eigenvalue, eigenspace dan diagonalization | 13 | 13 | 0 |
| LA08 — Produk dalam, ortogonalitas dan proyeksi | 10 | 10 | 0 |
| LA09 — Gram–Schmidt, QR, ortogonal matrices dan least squares | 11 | 11 | 0 |
| LA10 — Simetri, spectral theorem, SVD dan bentuk kuadratik | 15 | 15 | 0 |
| LA11 — Ruang vektor abstrak dan ruang fungsi | 8 | 8 | 0 |
| LA12 — Jordan, matriks diskret dan jembatan dinamika | 14 | 14 | 0 |
| LA13 — Sintesis geometris, batas sumber dan gerbang akhir | 4 | 4 | 0 |
| **Total** | **147** | **147** | **0** |

## Rincian unit

### LA01 — Sistem linear, vektor dan eliminasi Gaussian

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA01.01 | Persamaan linear dan geometri irisan garis/bidang, klasifikasi solusi dan model | fondasi | R5a §1.1 hlm. 1–8 | Terbit: [Bab 1.1 A](ch01-01a-gaussian-elimination.md) |
| LA01.02 | Kesetaraan sistem dan tiga operasi baris reversibel, pembuktian dan batas skalar nol | pendalaman | R5a §1.1 hlm. 1–8 | Terbit: [Bab 1.1 A](ch01-01a-gaussian-elimination.md) |
| LA01.03 | Matriks augmented, indeks variabel, pivot, eliminasi maju dan bentuk tangga | pendalaman | R5a §1.2 hlm. 8–14 | Terbit: [Bab 1.1 A](ch01-01a-gaussian-elimination.md) |
| LA01.04 | Pivot nol, tukar baris, kolom bebas dan bentuk rectangular; langkah algoritmik matematis | pendalaman | R5a §1.2 hlm. 8–14 | Terbit: [Bab 1.1 A](ch01-01a-gaussian-elimination.md) |
| LA01.05 | Substitusi balik, kontradiksi kolom kanan, variabel bebas dan klasifikasi rank parametrik | pendalaman | R5a §1.2 hlm. 8–14 | Terbit: [Bab 1.1 A](ch01-01a-gaussian-elimination.md) |
| LA01.06 | Gauss–Jordan, normalisasi dan eliminasi balik, RREF serta bukti keunikan | pendalaman | R5a §1.2.1 hlm. 14–18; keunikan sebagai pengayaan orisinal | Terbit: [Bab 1.1 A](ch01-01a-gaussian-elimination.md) |
| LA01.07 | Vektor R^n, dimensi bentuk, komponen dan kombinasi linear; review geometri tanpa ulang cakupan | fondasi | R5a §1.3 hlm. 18–26; R8 Ch10 hlm. 295–319 | Terbit: [Bab 1.1 B](ch01-01b-vector-system-structure.md) |
| LA01.08 | Interpretasi kolom/row dot untuk Ax; kompatibilitas ukuran dan distributivitas | pendalaman | R5a §1.3 hlm. 18–26 | Terbit: [Bab 1.1 B](ch01-01b-vector-system-structure.md) |
| LA01.09 | Span/reachability dan kesetaraan sistem konsisten dengan kombinasi kolom | pendalaman | R5a §§1.3–1.4 hlm. 18–31 | Terbit: [Bab 1.1 B](ch01-01b-vector-system-structure.md) |
| LA01.10 | Sistem homogen, solusi trivial/nontrivial, free-variable vectors dan teorema n>m | pendalaman | R5a §1.4 hlm. 26–31 | Terbit: [Bab 1.1 B](ch01-01b-vector-system-structure.md) |
| LA01.11 | Solusi nonhomogen p+N(A), bukti dua arah, gabungan affine dan banyak ruas kanan | pendalaman | R5a §1.4 hlm. 26–31 | Terbit: [Bab 1.1 B](ch01-01b-vector-system-structure.md) |
| LA01.12 | Evaluasi eliminasi, geometri, klasifikasi, bentuk parametris dan bukti equivalensi | asesmen | R5a Ch1 §§1.1–1.4 hlm. 1–31 | Terbit: [Bab 1.1 C](ch01-01c-mastery.md) |

### LA02 — Aljabar matriks, invers dan operasi elementer

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA02.01 | Arti matriks sebagai tabel koefisien berukuran m×n, kesamaan dan penjumlahan | pendalaman | R5a §2.1 hlm. 39–46 | Terbit: [Bab 2.1 A](ch02-01a-matrix-operations.md) |
| LA02.02 | Skalar dan hasil kali matriks sebagai komposisi aksi kolom, dot baris, bentuk rectangular | pendalaman | R5a §2.1 hlm. 39–46 | Terbit: [Bab 2.1 A](ch02-01a-matrix-operations.md) |
| LA02.03 | Asosiativitas dan distributivitas dari definisi indeks, identitas dan matriks nol | pendalaman | R5a §2.1 hlm. 39–46 | Terbit: [Bab 2.1 A](ch02-01a-matrix-operations.md) |
| LA02.04 | Matriks diagonal, simetris, segitiga, permutation; efek perkalian kiri versus kanan | pendalaman | R5a §§2.1–2.2 hlm. 39–55 | Terbit: [Bab 2.1 A](ch02-01a-matrix-operations.md) |
| LA02.05 | Transpose, reversal of product, pangkat, BᵀB dan BBᵀ, positivity | pendalaman | R5a §2.1 hlm. 39–46 | Terbit: [Bab 2.1 A](ch02-01a-matrix-operations.md) |
| LA02.06 | Noncommutativity, zero divisors, nilpotent, counterexample binomial dan pembatalan | pendalaman | R5a §2.1 hlm. 39–46 | Terbit: [Bab 2.1 A](ch02-01a-matrix-operations.md) |
| LA02.07 | Invers dua sisi, bukti keunikan dan hubungan dengan Ax=b | pendalaman | R5a §2.2 hlm. 46–55 | Terbit: [Bab 2.1 B](ch02-01b-inverse-elementary.md) |
| LA02.08 | Matriks elementer sebagai perkalian baris, tiga jenis, invers dan batas indeks | pendalaman | R5a §§2.2–2.3 hlm. 46–62; errata resmi jenis ketiga | Terbit: [Bab 2.1 B](ch02-01b-inverse-elementary.md) |
| LA02.09 | Pivot penuh iff EA=I iff invertibel, invers satu sisi pada matriks persegi dan singular | pendalaman | R5a §2.2 hlm. 46–55 | Terbit: [Bab 2.1 B](ch02-01b-inverse-elementary.md) |
| LA02.10 | Algoritme [A|I]→[I|A⁻¹] dengan bukti, keluarga 2×2 dan diagonal/permutation | pendalaman | R5a §2.2 hlm. 46–55 | Terbit: [Bab 2.1 B](ch02-01b-inverse-elementary.md) |
| LA02.11 | Identitas invers produk/transpose/skalar, similarity transport dan sum inverse gagal | pendalaman | R5a §§2.2–2.3 hlm. 46–62 | Terbit: [Bab 2.1 B](ch02-01b-inverse-elementary.md) |
| LA02.12 | Invers dengan nilpotensi/geometri berhingga, identitas (A⁻¹+B⁻¹)⁻¹ dan hipotesis | pendalaman | R5a §§2.2–2.3 hlm. 46–62 | Terbit: [Bab 2.1 B](ch02-01b-inverse-elementary.md) |
| LA02.13 | Evaluasi matriks, invers, ukuran, bukti dan operasi elementer | asesmen | R5a §§2.1–2.3 hlm. 39–62 | Terbit: [Bab 2.1 C](ch02-01c-mastery.md) |

### LA03 — Faktorisasi LU, pivoting dan struktur eliminasi

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA03.01 | Matriks segitiga, solusi forward/back substitution dan syarat pivot taknol | pendalaman | R5a §2.3 hlm. 55–62 | Terbit: [Bab 3.1 A](ch03-01a-lu-factorization.md) |
| LA03.02 | Matriks elementer invers dan produk terurut, semua invertibel sebagai produk | pendalaman | R5a §2.3 hlm. 55–62 | Terbit: [Bab 3.1 A](ch03-01a-lu-factorization.md) |
| LA03.03 | Derivasi A=LU tanpa pertukaran, matriks multiplier L, U dan urutan | pendalaman | R5a §2.3 hlm. 55–62 | Terbit: [Bab 3.1 A](ch03-01a-lu-factorization.md) |
| LA03.04 | Syarat leading pivots, singular LU dapat ada, counterexample universal LU | pendalaman | R5a §2.3 hlm. 55–62 | Terbit: [Bab 3.1 A](ch03-01a-lu-factorization.md) |
| LA03.05 | PA=LU dengan pivoting, bukti pertukaran dan multiplier terdahulu pada L | pendalaman | R5a §2.3 hlm. 55–62 | Terbit: [Bab 3.1 A](ch03-01a-lu-factorization.md) |
| LA03.06 | Penyelesaian banyak ruas kanan dengan LU dan pemeriksaan faktor | pendalaman | R5a §2.3 hlm. 55–62 | Terbit: [Bab 3.1 A](ch03-01a-lu-factorization.md) |
| LA03.07 | Faktorisasi LDU unik (nonzero leading pivots) dan LDLᵀ simetris | pendalaman | R5b §7.1 hlm. 254–263 | Terbit: [Bab 3.1 B](ch03-01b-ldlt-cost.md) |
| LA03.08 | Batas biaya aljabar eliminasi vs cofactor, kestabilan/kepekaan ilustratif tanpa komputasi | pendalaman | R5a §§2.3,3.1 hlm. 55–62,77–82 | Terbit: [Bab 3.1 B](ch03-01b-ldlt-cost.md) |
| LA03.09 | Evaluasi LU/LDU, pivot, invers, struktur segitiga dan bukti | asesmen | R5a §2.3 hlm. 55–62; R5b §7.1 hlm. 254–263 | Terbit: [Bab 3.1 C](ch03-01c-mastery.md) |

### LA04 — Independensi, subruang, basis, kernel dan rank

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA04.01 | Dependensi iff ada anggota redundant, formulasi kombinasi nol dan kasus vektor nol | pendalaman | R5a §1.5 hlm. 31–38 | Terbit: [Bab 4.1 A](ch04-01a-dependence-subspaces.md) |
| LA04.02 | Uji pivot dependensi, vektor lebih banyak dari dimensi ambient, collinear/coplanar | pendalaman | R5a §1.5 hlm. 31–38 | Terbit: [Bab 4.1 A](ch04-01a-dependence-subspaces.md) |
| LA04.03 | Subset independen, append outside span, pairwise vs group, bukti dan keluarga contoh | pendalaman | R5a §1.5 hlm. 31–38 | Terbit: [Bab 4.1 A](ch04-01a-dependence-subspaces.md) |
| LA04.04 | Subruang nonempty, zero, closure skalar/jumlah, definisi linear vs affine | pendalaman | R5a §2.4 hlm. 62–69 | Terbit: [Bab 4.1 A](ch04-01a-dependence-subspaces.md) |
| LA04.05 | Span adalah subruang terkecil, closure proof, himpunan non-subruang dan contoh | pendalaman | R5a §2.4 hlm. 62–69 | Terbit: [Bab 4.1 A](ch04-01a-dependence-subspaces.md) |
| LA04.06 | Basis independent/spanning, koordinat unik/order, zero subspace empty basis | pendalaman | R5a §2.4 hlm. 62–69 | Terbit: [Bab 4.1 A](ch04-01a-dependence-subspaces.md) |
| LA04.07 | Eksistensi basis dengan greedy append, batas cardinality dan dimensi well-defined (bukti) | pendalaman | R5a §2.4 hlm. 62–69 | Terbit: [Bab 4.1 A](ch04-01a-dependence-subspaces.md) |
| LA04.08 | Basis extension/reduction, p independent dalam dim p iff spanning, koordinat via sistem | pendalaman | R5a §2.4 hlm. 62–69 | Terbit: [Bab 4.1 B](ch04-01b-basis-rank-nullity.md) |
| LA04.09 | Kernel N(A) sebagai subruang domain; basis dari variabel bebas dan bukti independensi | pendalaman | R5a §2.5 hlm. 69–76 | Terbit: [Bab 4.1 B](ch04-01b-basis-rank-nullity.md) |
| LA04.10 | Column space C(A) sebagai image, pivot kolom asli vs echelon dan preservation relations | pendalaman | R5a §2.5 hlm. 69–76 | Terbit: [Bab 4.1 B](ch04-01b-basis-rank-nullity.md) |
| LA04.11 | Row space dan row-rank/column-rank, bukti via echelon dan rank-nullity | pendalaman | R5a §2.5 hlm. 69–76; row-rank pengayaan orisinal dari eliminasi | Terbit: [Bab 4.1 B](ch04-01b-basis-rank-nullity.md) |
| LA04.12 | Rank dan dimensi null, kasus basis total/zero, reachability, injectivity, rectangular full rank | pendalaman | R5a §2.5 hlm. 69–76 | Terbit: [Bab 4.1 B](ch04-01b-basis-rank-nullity.md) |
| LA04.13 | Kernel/range intersection, N(A)⊆N(A²), rank product constraints dan kontra-contoh | pendalaman | R5a §2.5 hlm. 69–76; §2.1 hlm. 39–46 | Terbit: [Bab 4.1 B](ch04-01b-basis-rank-nullity.md) |
| LA04.14 | Evaluasi dependensi, basis, kernel, rank, span dan bukti dimensi | asesmen | R5a §1.5 hlm. 31–38; §§2.4–2.5 hlm. 62–76 | Terbit: [Bab 4.1 C](ch04-01c-mastery.md) |

### LA05 — Determinan, orientasi dan blok matriks

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA05.01 | Definisi determinan persegi, minor/kofaktor, tanda permutasi dan 1×1 hingga n×n | pendalaman | R5a §3.1 hlm. 77–82 | Terbit: [Bab 5.1 A](ch05-01a-determinant-properties.md) |
| LA05.02 | Ekspansi baris/kolom, pemilihan jalur sparsity, konsistensi dan nol/triangular/diagonal | pendalaman | R5a §3.1 hlm. 77–82 | Terbit: [Bab 5.1 A](ch05-01a-determinant-properties.md) |
| LA05.03 | Determinan struktur khusus: permutation, tridiagonal recurrence dan determinant integer | pendalaman | R5a §3.1 hlm. 77–82 | Terbit: [Bab 5.1 A](ch05-01a-determinant-properties.md) |
| LA05.04 | Sifat row scale/swap, determinant homogeneous k^n, row replace invariant dengan bukti | pendalaman | R5a §3.2 hlm. 82–91 | Terbit: [Bab 5.1 A](ch05-01a-determinant-properties.md) |
| LA05.05 | Kofaktor ortogonality, dependent/proportional rows, elimination record dan pivot iff invertibel | pendalaman | R5a §3.2 hlm. 82–91 | Terbit: [Bab 5.1 A](ch05-01a-determinant-properties.md) |
| LA05.06 | Multiplicativity, transpose, inverse, power, det additive false dan bukti umum | pendalaman | R5a §3.2 hlm. 82–91 | Terbit: [Bab 5.1 A](ch05-01a-determinant-properties.md) |
| LA05.07 | Vandermonde, skema det parity/structured matrices, skew odd singular dan hipotesis geometri | pendalaman | R5a §3.2 hlm. 82–91 | Terbit: [Bab 5.1 A](ch05-01a-determinant-properties.md) |
| LA05.08 | Adjugate transpose cofactor, dua sisi AV=det(A)I, singular cases n=1 vs n≥2 | pendalaman | R5a §§3.3, exercises hlm. 91–102 | Terbit: [Bab 5.1 B](ch05-01b-adjugate-cross-block.md) |
| LA05.09 | Cramer rule untuk det nonzero, fallback eliminasi ketika singular, unimodular integer inverses | pendalaman | R5a §3.3 hlm. 91–95,99–102 | Terbit: [Bab 5.1 B](ch05-01b-adjugate-cross-block.md) |
| LA05.10 | Cross product sebagai det, orientasi, scalar triple volume, vector triple dan Lagrange identity | pendalaman | R5a §3.3.1 hlm. 95–96, exercises hlm. 101–102; R8 Ch10 hlm. 295–319 (prasyarat) | Terbit: [Bab 5.1 B](ch05-01b-adjugate-cross-block.md) |
| LA05.11 | Blok kompatibel unequal sizes, block-diagonal/triangular determinant dan inverse | pendalaman | R5a §3.3.2 hlm. 96–102 | Terbit: [Bab 5.1 B](ch05-01b-adjugate-cross-block.md) |
| LA05.12 | Schur complement dengan invertibel A₁; koreksi formula determinant block p97, noncommuting counterexample | pendalaman | R5a §3.3.2 hlm. 96–102 (koreksi klaim p97) | Terbit: [Bab 5.1 B](ch05-01b-adjugate-cross-block.md) |
| LA05.13 | Area/volume linear transform, determinant orientation & collinearity plus robust nondegenerate constraints | pendalaman | R5a §§3.2–3.3 hlm. 89–102; R8 Ch8 dan Ch10 (prasyarat) | Terbit: [Bab 5.1 B](ch05-01b-adjugate-cross-block.md) |
| LA05.14 | Evaluasi determinant/cofactor/adjugate/Cramer/block/cross orientation | asesmen | R5a Ch3 hlm. 77–102 | Terbit: [Bab 5.1 C](ch05-01c-mastery.md) |

### LA06 — Transformasi linear dan perubahan basis

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA06.01 | Definisi linearitas dan ekuivalensi preserving combinations, domain/codomain dan zero | pendalaman | R5a §5.4 hlm. 155–161 | Terbit: [Bab 6.1 A](ch06-01a-linear-maps-bases.md) |
| LA06.02 | Pemetaan Ax sebagai linear, T ditentukan oleh basis dan matriks representasi standar | pendalaman | R5a §5.4 hlm. 155–161; §1.3 hlm. 18–26 | Terbit: [Bab 6.1 A](ch06-01a-linear-maps-bases.md) |
| LA06.03 | Kernel/range transformasi, injeksi/surjeksi dan hubungan rank | pendalaman | R5a §§2.5,5.4 hlm. 69–76,155–161 | Terbit: [Bab 6.1 A](ch06-01a-linear-maps-bases.md) |
| LA06.04 | Representasi matrix pada dua basis berbeda, kolom koordinat [T(v_i)]_W | pendalaman | R5a §5.4 hlm. 155–162 (koreksi basis p157); §5.7 hlm.187–189 | Terbit: [Bab 6.1 A](ch06-01a-linear-maps-bases.md) |
| LA06.05 | Koordinat basis dan transition matrices; P⁻¹AP vs AP saat codomain basis tak berubah | pendalaman | R5a §5.4 hlm. 155–161; §2.4 hlm. 62–69 | Terbit: [Bab 6.1 A](ch06-01a-linear-maps-bases.md) |
| LA06.06 | Similarity sebagai representasi transformasi sama, invariant rank trace det | pendalaman | R5a §§4.1.1,5.4 hlm. 107–113,155–161 | Terbit: [Bab 6.1 B](ch06-01b-similarity-affine.md) |
| LA06.07 | Geometri dilasi, reflection, rotation dan projection sebagai linear maps; komposisi | pendalaman | R5a §5.4 hlm. 155–162; R8 Ch10 hlm.295–319, Ch11 hlm.321–355, Ch12 §§1–3,6 hlm.356–376,384–390 | Terbit: [Bab 6.1 B](ch06-01b-similarity-affine.md) |
| LA06.08 | Idempotent/decomposition image+kernel, contoh proyeksi nonorthogonal dan reflection | pendalaman | R5a §5.4 hlm. 155–161; §4.3 hlm. 121–128 | Terbit: [Bab 6.1 B](ch06-01b-similarity-affine.md) |
| LA06.09 | Matriks afin/homogeneous coordinates sebagai derivasi aljabar orisinal dari translasi R8 | pendalaman | R5a §5.4 hlm. 155–162 (batas linear/afin); R8 Ch11 hlm.321–355, Ch12 §§1–3,6 hlm.356–376,384–390; pengayaan homogen | Terbit: [Bab 6.1 B](ch06-01b-similarity-affine.md) |
| LA06.10 | Evaluasi maps, representasi, domain/codomain, basis dan geometri | asesmen | R5a §§2.4–2.5,5.4 hlm. 62–76,155–161 | Terbit: [Bab 6.1 C](ch06-01c-mastery.md) |

### LA07 — Eigenvalue, eigenspace dan diagonalization

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA07.01 | Definisi eigenvalue/eigenvector, vektor taknol, eigenspace termasuk zero dan geometri | pendalaman | R5a §4.1 hlm. 103–107 | Terbit: [Bab 7.1 A](ch07-01a-eigen-characteristic.md) |
| LA07.02 | Persamaan karakteristik det(A−λI)=0 iff solusi nontrivial; degree n dan field kompleks | pendalaman | R5a §4.1 hlm. 103–107 | Terbit: [Bab 7.1 A](ch07-01a-eigen-characteristic.md) |
| LA07.03 | Mencari basis eigenspace, eigenvalue aljabar vs geometric multiplicity; verifikasi | pendalaman | R5a §§4.1–4.2 hlm. 103–116 | Terbit: [Bab 7.1 A](ch07-01a-eigen-characteristic.md) |
| LA07.04 | Triangular spectral diagonal, trace/det sebagai sum/product; bukti koefisien umum | pendalaman | R5a §4.1.1 hlm. 107–113 (bukti n umum pengayaan) | Terbit: [Bab 7.1 A](ch07-01a-eigen-characteristic.md) |
| LA07.05 | Invertibility/spectrum, inverse/power/polynomial same eigenvector, transpose eigenvalues not vectors | pendalaman | R5a §4.1.1 hlm. 107–113 | Terbit: [Bab 7.1 A](ch07-01a-eigen-characteristic.md) |
| LA07.06 | Similarity invariance characteristic, trace cyclic/linear, commutator constraints | pendalaman | R5a §4.1.1 hlm. 107–113 | Terbit: [Bab 7.1 A](ch07-01a-eigen-characteristic.md) |
| LA07.07 | Distinct eigenspaces independent (induksi), direct sum, repeated vs defective examples | pendalaman | R5a §4.2 hlm. 113–116 | Terbit: [Bab 7.1 B](ch07-01b-diagonalization.md) |
| LA07.08 | Kompleks eigenpairs pada matriks real, conjugate pairs/modulus, odd dimension dan rotation | pendalaman | R5a §4.2.1 hlm. 117–121 | Terbit: [Bab 7.1 B](ch07-01b-diagonalization.md) |
| LA07.09 | Diagonalization AP=PD iff complete eigenbasis, pairing/order/nonzero scale, field dependence | pendalaman | R5a §4.3 hlm. 121–128 | Terbit: [Bab 7.1 B](ch07-01b-diagonalization.md) |
| LA07.10 | Simultaneous diagonalization bagi commuting diagonalizable over same field; bukti invariant/projector | pendalaman | R5a §4.3 hlm. 121–128 (koreksi p125) | Terbit: [Bab 7.1 B](ch07-01b-diagonalization.md) |
| LA07.11 | Pangkat/polynomial matrix melalui D^n, convergence diagonalizable dan idempotent | pendalaman | R5a §4.3 hlm. 121–128 | Terbit: [Bab 7.1 B](ch07-01b-diagonalization.md) |
| LA07.12 | Akar kuadrat matrix dan Cayley–Hamilton (kasus diagonalizable, general proof dari adjugate enrichment) | pendalaman | R5a §4.3 hlm. 126–128; §3.3 hlm. 91–95 | Terbit: [Bab 7.1 B](ch07-01b-diagonalization.md) |
| LA07.13 | Evaluasi eigen, field, similarity, diagonalization dan aplikasi pangkat | asesmen | R5a Ch4 hlm. 103–128 | Terbit: [Bab 7.1 C](ch07-01c-mastery.md) |

### LA08 — Produk dalam, ortogonalitas dan proyeksi

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA08.01 | Dot product dan norma pada R^n, angle nonzero, sign komponen dan projection length | pendalaman | R5a §5.1 hlm. 129–133; R8 Ch10 hlm. 295–319 prasyarat | Terbit: [Bab 8.1 A](ch08-01a-inner-products-projections.md) |
| LA08.02 | Bilinear/symmetric positive definite, transpose identity dan Cauchy-Schwarz proof/equality | pendalaman | R5a §5.1 hlm. 129–133 | Terbit: [Bab 8.1 A](ch08-01a-inner-products-projections.md) |
| LA08.03 | Triangle/Pythagoras, direction cosine, projection on line dan residual orthogonality | pendalaman | R5a §5.1 hlm. 129–133 | Terbit: [Bab 8.1 A](ch08-01a-inner-products-projections.md) |
| LA08.04 | Nonzero orthogonal family independent, orthonormal normalization dan coordinates | pendalaman | R5a §5.2 hlm. 134–143 | Terbit: [Bab 8.1 A](ch08-01a-inner-products-projections.md) |
| LA08.05 | Proyeksi pada subruang, residual, eksistensi/keunikan dan least distance proof | pendalaman | R5a §5.2 hlm. 134–143 | Terbit: [Bab 8.1 A](ch08-01a-inner-products-projections.md) |
| LA08.06 | Orthogonal complement W⊥, null by rows, decomposition dan dimensi/double complement | pendalaman | R5a §5.2 hlm. 134–143 | Terbit: [Bab 8.1 B](ch08-01b-complements-fredholm-gram.md) |
| LA08.07 | Column space perpendicular N(Aᵀ) proof two sides, rank-row relation | pendalaman | R5a §5.2 hlm. 134–143 | Terbit: [Bab 8.1 B](ch08-01b-complements-fredholm-gram.md) |
| LA08.08 | Fredholm alternative matriks, consistency iff b⊥N(Aᵀ), affine solution, square/rectangular distinctions | pendalaman | R5a §5.2 hlm. 134–143 | Terbit: [Bab 8.1 B](ch08-01b-complements-fredholm-gram.md) |
| LA08.09 | Gram matrix positive semidefinite, determinant zero iff dependent, geometric volume prerequisites | pendalaman | R5a §§5.2,5.3.2 hlm. 134–143,148–154 | Terbit: [Bab 8.1 B](ch08-01b-complements-fredholm-gram.md) |
| LA08.10 | Evaluasi dot, ortogonal, projection, complement dan Fredholm | asesmen | R5a §§5.1–5.2 hlm. 129–143 | Terbit: [Bab 8.1 C](ch08-01c-mastery.md) |

### LA09 — Gram–Schmidt, QR, ortogonal matrices dan least squares

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA09.01 | Gram–Schmidt construction, nonzero residual prove prefix span preservation, normalization | pendalaman | R5a §5.3 hlm. 144–146 | Terbit: [Bab 9.1 A](ch09-01a-gram-schmidt-qr.md) |
| LA09.02 | Gram–Schmidt pada kernel/eigenspace, projection after orthogonalization dan koordinat | pendalaman | R5a §§5.2–5.3 hlm. 134–146,150–154 | Terbit: [Bab 9.1 A](ch09-01a-gram-schmidt-qr.md) |
| LA09.03 | Reduced QR m×n with independent columns, R triangular positive diagonal and reconstruction | pendalaman | R5a §5.3.1 hlm. 146–148 | Terbit: [Bab 9.1 A](ch09-01a-gram-schmidt-qr.md) |
| LA09.04 | Rectangular QᵀQ=I bukan QQᵀ; projector, rank deficiency and sign conventions | pendalaman | R5a §§5.3.1–5.3.2 hlm. 146–154 | Terbit: [Bab 9.1 A](ch09-01a-gram-schmidt-qr.md) |
| LA09.05 | Square orthogonal matrix iff inverse transpose, row/columns, preserved dot/norm/angle | pendalaman | R5a §5.3.2 hlm. 148–154 | Terbit: [Bab 9.1 A](ch09-01a-gram-schmidt-qr.md) |
| LA09.06 | O(2) rotation/reflection classification, determinant ±1, complex spectral modulus and triangular | pendalaman | R5a §5.3.2 hlm. 148–154; §4.2.1 hlm. 117–121 | Terbit: [Bab 9.1 A](ch09-01a-gram-schmidt-qr.md) |
| LA09.07 | Hadamard determinant inequality via QR, equality independent vs zero-column degeneracy | pendalaman | R5a §5.3.2 exercises hlm. 150–154 | Terbit: [Bab 9.1 A](ch09-01a-gram-schmidt-qr.md) |
| LA09.08 | Least squares nearest image even inconsistent; normal equations, uniqueness only full col rank | pendalaman | R5a §5.2 hlm. 134–143 | Terbit: [Bab 9.1 B](ch09-01b-least-squares.md) |
| LA09.09 | Projector A(AᵀA)⁻¹Aᵀ when full rank, QR solve, rank-deficient solution family | pendalaman | R5a §§5.2–5.3.1 hlm. 134–148 | Terbit: [Bab 9.1 B](ch09-01b-least-squares.md) |
| LA09.10 | Geometric least squares/fit residual and orthogonality; counterexamples and model units | pendalaman | R5a §5.2 exercises hlm. 140–143; CI08 prior model foundation | Terbit: [Bab 9.1 B](ch09-01b-least-squares.md) |
| LA09.11 | Evaluasi GS/QR/orthogonal matrix/least squares dan Hadamard | asesmen | R5a §§5.2–5.3.2 hlm. 134–154 | Terbit: [Bab 9.1 C](ch09-01c-mastery.md) |

### LA10 — Simetri, spectral theorem, SVD dan bentuk kuadratik

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA10.01 | Self-adjoint/symmetric in orthonormal basis, Gram matrix general change AᵀG=GA | pendalaman | R5a §5.5 hlm. 162–172 (koreksi p164); §5.4 hlm. 155–161 | Terbit: [Bab 10.1 A](ch10-01a-spectral-svd.md) |
| LA10.02 | Real eigenvalues symmetric over R, distinct eigenspaces orthogonal, complex proof caveat | pendalaman | R5a §5.5 hlm. 162–172 | Terbit: [Bab 10.1 A](ch10-01a-spectral-svd.md) |
| LA10.03 | Spectral theorem proof by invariant orthogonal complement induction, normalization | pendalaman | R5a §5.5 hlm. 162–172 | Terbit: [Bab 10.1 A](ch10-01a-spectral-svd.md) |
| LA10.04 | Orthogonal diagonalization, spectral projectors, powers and repeated spaces | pendalaman | R5a §5.5 hlm. 162–172 | Terbit: [Bab 10.1 A](ch10-01a-spectral-svd.md) |
| LA10.05 | AᵀA PSD and AAᵀ spectra relation for λ>0; singular value construction | pendalaman | R5a §5.5 hlm. 168–172 (koreksi zero eigenvector) | Terbit: [Bab 10.1 A](ch10-01a-spectral-svd.md) |
| LA10.06 | SVD full/reduced and rectangular/rank-deficient, orthonormal completion, reconstruction | pendalaman | R5a §5.5 hlm. 168–172 | Terbit: [Bab 10.1 A](ch10-01a-spectral-svd.md) |
| LA10.07 | SVD geometry/action, rank/pseudoinverse/least squares relation (pseudoinverse enrichment) | pendalaman | R5a §5.5 hlm. 168–172; §5.2 hlm. 134–143 | Terbit: [Bab 10.1 A](ch10-01a-spectral-svd.md) |
| LA10.08 | Quadratic form symmetric representation, cross coefficient split, geometry of diagonal form | pendalaman | R5a §5.6 hlm. 173–184 | Terbit: [Bab 10.1 B](ch10-01b-quadratic-inertia.md) |
| LA10.09 | Congruence vs similarity, canonical signs, Sylvester law inertia proof by dimension | pendalaman | R5a §5.6 hlm. 173–184 | Terbit: [Bab 10.1 B](ch10-01b-quadratic-inertia.md) |
| LA10.10 | Positive/negative definite and semi-definite, spectrum test, Hilbert matrix as integral Gram | pendalaman | R5a §5.6 hlm. 173–184 | Terbit: [Bab 10.1 B](ch10-01b-quadratic-inertia.md) |
| LA10.11 | Sylvester criterion via LDLᵀ, leading vs arbitrary principal minors, SPD submatrices | pendalaman | R5b §7.1 hlm. 254–263 | Terbit: [Bab 10.1 B](ch10-01b-quadratic-inertia.md) |
| LA10.12 | Rayleigh quotient x≠0, min/max and equality eigenspaces; symmetric spectral | pendalaman | R5a §5.6 hlm. 180–184 | Terbit: [Bab 10.1 C](ch10-01c-generalized-eigen.md) |
| LA10.13 | Simultaneous congruence diagonalization symmetric pair with SPD one, whitening proof | pendalaman | R5a §5.6 hlm. 173–184 | Terbit: [Bab 10.1 C](ch10-01c-generalized-eigen.md) |
| LA10.14 | Generalized symmetric eigenproblem Ax=λBx with SPD B, B-unit basis and generalized Rayleigh | pendalaman | R5b §7.5 hlm. 288–291 (koreksi nonsymmetric B⁻¹A) | Terbit: [Bab 10.1 C](ch10-01c-generalized-eigen.md) |
| LA10.15 | Evaluasi spectral theorem/SVD/inertia/Sylvester/generalized eigen and proof | asesmen | R5a §§5.5–5.6 hlm. 162–184; R5b §7.1 hlm. 254–263, §7.5 hlm. 288–291 | Terbit: [Bab 10.1 D](ch10-01d-mastery.md) |

### LA11 — Ruang vektor abstrak dan ruang fungsi

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA11.01 | Aksioma vector space over field, consequence proof zero/inverse, examples and nonexamples | pendalaman | R5a §5.7 hlm. 184–191 | Terbit: [Bab 11.1 A](ch11-01a-abstract-spaces.md) |
| LA11.02 | Ruang matriks dan polinomial degree ≤n, basis/dimensi/coordinates (degree exactly n bukan ruang) | pendalaman | R5a §5.7 hlm. 184–191 | Terbit: [Bab 11.1 A](ch11-01a-abstract-spaces.md) |
| LA11.03 | Linear maps antar ruang abstrak, matrix in arbitrary bases, derivative/integration fixed constant | pendalaman | R5a §5.7 hlm. 184–191 (koreksi kolom basis p188) | Terbit: [Bab 11.1 A](ch11-01a-abstract-spaces.md) |
| LA11.04 | Inner product ruang polynomial/functions via proper integral, positivity continuous, projection | pendalaman | R5a §5.7 hlm. 184–191; CI09–10 integrasi prasyarat | Terbit: [Bab 11.1 B](ch11-01b-legendre-projection.md) |
| LA11.05 | Legendre polynomials via Gram–Schmidt, orthogonality, normalisasi P_n(1)=1 | pendalaman | R5a §5.7 hlm. 184–191 (koreksi P_n(0)=1; errata author) | Terbit: [Bab 11.1 B](ch11-01b-legendre-projection.md) |
| LA11.06 | Rodrigues' formula dan orthogonality proof n kali integrasi parsial (bukti khusus from product/FTC, teknik umum Calc II) | pendalaman | R5a §5.7 hlm. 190–191 | Terbit: [Bab 11.1 B](ch11-01b-legendre-projection.md) |
| LA11.07 | Gram matrices Hilbert, projection approximation dan koefisien Legendre contoh | pendalaman | R5a §§5.6–5.7 hlm. 173–191 | Terbit: [Bab 11.1 B](ch11-01b-legendre-projection.md) |
| LA11.08 | Evaluasi ruang abstrak, perubahan basis/matrix map, integrasi dan Legendre | asesmen | R5a §5.7 hlm. 184–191 | Terbit: [Bab 11.1 C](ch11-01c-mastery.md) |

### LA12 — Jordan, matriks diskret dan jembatan dinamika

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA12.01 | Generalized eigenspace ker(A−λI)^k; filtration dimensi dan stabilization (field split) | pendalaman | R5b §6.4 hlm. 214–228 | Terbit: [Bab 12.1 A](ch12-01a-jordan.md) |
| LA12.02 | Jordan chain, construction compatible with kernel filtration; koreksi greedy arbitrary eigenvectors P6.4.1 | pendalaman | R5b §6.4 hlm. 214–228 | Terbit: [Bab 12.1 A](ch12-01a-jordan.md) |
| LA12.03 | Jordan block/basis, sizes from nullity increments, proof existence over C and field restrictions | pendalaman | R5b §6.4 hlm. 214–228 | Terbit: [Bab 12.1 A](ch12-01a-jordan.md) |
| LA12.04 | Jordan block powers finite binomial incl λ=0, real/complex pairing, generalized vectors vs generalized symmetric eigen | pendalaman | R5b §§6.4,6.6 hlm. 214–228,244–253 | Terbit: [Bab 12.1 A](ch12-01a-jordan.md) |
| LA12.05 | Linear difference recurrence x_{n+1}=Ax_n, spectral/Jordan stability, unit-modulus semisimple | pendalaman | R5b §6.6 hlm. 244–253 | Terbit: [Bab 12.1 B](ch12-01b-discrete-dynamics.md) |
| LA12.06 | Companion matrix, scalar recurrence/Fibonacci and Binet, characteristic polynomial | pendalaman | R5b §6.6 hlm. 244–253 | Terbit: [Bab 12.1 B](ch12-01b-discrete-dynamics.md) |
| LA12.07 | Markov column-stochastic, conserved mass, eigenvalue1/modulus≤1, positive case vs reducibility/periodicity | pendalaman | R5b §6.6 hlm. 244–253 | Terbit: [Bab 12.1 B](ch12-01b-discrete-dynamics.md) |
| LA12.08 | Perron–Frobenius positive special case with explicit hypotheses/proof, matrix recurrence convergence | pendalaman | R5b §6.6 hlm. 244–253 (bukti kasus positif dengan hipotesis eksplisit sebagai pengayaan orisinal) | Terbit: [Bab 12.1 B](ch12-01b-discrete-dynamics.md) |
| LA12.09 | Affine linear recurrence, fixed point (I−A)⁻¹b, convergence conditions, failure under λ=1 | pendalaman | R5b §6.6 hlm. 244–253 | Terbit: [Bab 12.1 B](ch12-01b-discrete-dynamics.md) |
| LA12.10 | Gershgorin closed disks, strict diagonal dominance invertible, symmetric positive diagonal ⇒ SPD | pendalaman | R5b §6.6 hlm. 244–253 | Terbit: [Bab 12.1 C](ch12-01c-matrix-norm-jacobi-exp.md) |
| LA12.11 | Jacobi splitting and convergence condition spectral radius/diagonal dominance, SPD counterexample, no coding | pendalaman | R5b §6.6 hlm. 244–253 | Terbit: [Bab 12.1 C](ch12-01c-matrix-norm-jacobi-exp.md) |
| LA12.12 | Frobenius matrix norm/submultiplicative, induced norm distinction; corrected exponential norm bound p213 | pendalaman | R5b §6.3 hlm. 207–213 | Terbit: [Bab 12.1 C](ch12-01c-matrix-norm-jacobi-exp.md) |
| LA12.13 | Finite exp action on diagonal/Jordan (scalar exp+nilpotent finite polynomial), verify constant-coefficient IVP, full series/ODE Calc II bridge | pendalaman | R5b §§6.1–6.4 hlm. 192–228; CI06 scalar ODE prasyarat | Terbit: [Bab 12.1 C](ch12-01c-matrix-norm-jacobi-exp.md) |
| LA12.14 | Evaluasi Jordan, recurrence, Markov, Gershgorin/Jacobi and limited continuous model | asesmen | R5b Ch6 hlm. 192–253 (algebra scope) | Terbit: [Bab 12.1 D](ch12-01d-mastery.md) |

### LA13 — Sintesis geometris, batas sumber dan gerbang akhir

| ID | Unit pedagogis | Tingkat | Sumber aktual | Status |
|---|---|---|---|---|
| LA13.01 | Sintesis koordinat frame, rank, transform composition, orientasi dan inverse; masalah geometri aljabar tanpa komputasi | pendalaman | R5a Ch1–5 hlm. 1–191; R8 Ch10–12 prasyarat terverifikasi Basic Math; original applied synthesis | Terbit: [Bab 13.1 A](ch13-01a-algebraic-geometry-synthesis.md) |
| LA13.02 | Geometri bentuk kuadratik dan generalized eigen sebagai arah utama; jembatan Hessian/fundamental forms tanpa mengklaim teori multivariabel | pendalaman | R5a §5.6 hlm. 173–184; R5b §§7.1,7.5–7.6 hlm. 254–263,284–296 | Terbit: [Bab 13.1 A](ch13-01a-algebraic-geometry-synthesis.md) |
| LA13.03 | Audit teorema seluruh bab, koreksi sumber aktual, nonexamples dan peta remediasi | pendalaman | R5a Ch1–5 hlm. 1–191; R5b Ch6–7 hlm. 192–296 (algebra scope) | Terbit: [Bab 13.1 B](ch13-01b-validity-audit.md) |
| LA13.04 | Evaluasi akhir lintas 13 bab: pembuktian, sistem, matrix, dimensi, spectral/orthogonal, invariants dan Jordan | asesmen | R5a Ch1–5 hlm. 1–191; R5b §§6.4,6.6,7.1,7.5 hlm. 214–228,244–263,288–291 | Terbit: [Bab 13.1 C](ch13-01c-final-mastery.md) |

## Gerbang akhir

Sebelum selesai, semua 147 unit harus memiliki bukti semantik yang ditautkan ke judul aktual naskah dan `python tools/check_linear_algebra.py --require-complete` lulus. Gerbang Basic Math, Precalculus, Calculus I serta validasi monolit, HTML dan MathJax tetap aktif. Cakupan naskah bukan hasil belajar atau bukti penguasaan pembaca. Jembatan Calc II tetap dihitung dalam domain itu saat peta domain tersebut dibekukan dari sumber aktual.

## Gerbang akhir LA-v1

Seluruh 147 unit telah memiliki bukti naskah dengan sumber aktual dan locator heading yang diperiksa. [Audit validitas lintas bab](ch13-01b-validity-audit.md) dan [evaluasi akhir, 52 soal utama + 4 tantangan dengan solusi](ch13-01c-final-mastery.md) tersedia. Gerbang build memakai `python tools/check_linear_algebra.py --require-complete` secara persisten. Status naskah tidak sama dengan penguasaan pribadi. Jembatan wajib Calc II di atas tetap terbuka sampai naskah domain berikutnya lengkap.
