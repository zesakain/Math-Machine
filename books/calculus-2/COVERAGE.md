# Peta cakupan Calculus II

**CII-v1 — 245 unit pedagogis dalam 24 bab; 245/245 unit telah memiliki bukti naskah.**

Penyebut dibekukan dari lingkup yang dipetakan melalui pembacaan halaman sumber aktual, bukan dari jumlah halaman, jumlah soal, atau target persentase. Satu unit adalah kelompok konsep, metode, pembuktian, keluarga latihan dan kasus batas yang berbeda. Setiap unit terbit membutuhkan pembacaan lengkap halaman yang relevan, uraian orisinal, contoh/noncontoh, latihan dan solusi, lalu pemeriksaan bukti. Seluruh unit yang dipetakan kini memiliki naskah dan catatan audit berdasarkan pembacaan halaman dan keluarga latihan yang relevan. Pemeriksaan struktural otomatis tidak membuktikan setiap interpretasi matematika sempurna atau pembaca telah menguasainya.

## Sumber dan batas cakupan

- **R6** Mark Zegarelli, *Calculus II For Dummies*, Wiley 2008, ISBN 978-0-470-22522-6, PDF pengguna `Calculus II For Dummies(1).pdf` (387 halaman PDF; printed page +17). Bab 1–17 hlm.11–352 dibaca aktual. Ch1–4 bagian review Pra/Calculus I tidak dihitung ulang; Bab 3 kuadratur menjadi pendalaman. Bab 4–15 metode, aplikasi, deret dan pengantar lanjut dipetakan. Bab 16–17 ringkasan konsep, strategi ujian dan reality checks masuk gerbang asesmen, bukan 20 unit tambahan.
- **R4** Michael Spivak, *Calculus*, edisi keempat (2008), PDF pengguna 703 halaman, offset cetak +19. Ch16–17 hlm.324–338 (irasionalitas π dan orbit), Ch19 hlm.363–401 + Appendix hlm.402–408 (integrasi/cosmopolitan integral), Ch20–24 hlm.411–525 (aproksimasi, transendensi, barisan, deret, uniform convergence) dan Ch25–30 hlm.526–606 (kompleks, field, konstruksi/keunikan real) dipetakan berdasarkan teks aktual. Ch20,22–24 dicross-check isi aktual dan problem families; tiap unit masih wajib membaca penuh sumber/latihan yang berhubungan sebelum terbit. Penomoran edisi keempat berakhir Ch30, bukan Ch29 seperti pengelompokan lama. Kurva parametrik R4 Ch12 Appendix hlm.244–252 dan polar area problem Ch13 menjadi pendalaman berdasarkan prasyarat CI.
- **R3** Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi Gardner 1998, PDF pengguna 337 halaman offset +7. Bab XII hlm.132–138 (concavity/second derivative review), XVI hlm.184–190 (partials, total differential), XX–XXIII hlm.227–275 (teknik, ODE, kelengkungan, arclength) aktual dibaca, tabel hlm.276–278 dan jawaban relevan ditinjau. Appendix rekreasional hlm.296–325 dibaca aktual; kasus pursuit, minimal path, limit paradox/fraktal, extremum/geometry, cylinder/centroid/cycloid dan metode nonkalkulus masuk sintesis akhir. Pernyataan historis masalah terbuka tidak diubah menjadi klaim status terkini. Prasyarat CI tidak dihitung ulang.
- **R7** Courant dan Robbins, *What Is Mathematics?*, edisi 1996. Bab VIII (kalkulus) dasar telah diaudit di Calculus I, pendalaman ODE dan Supplement VIII §§1–4 hlm.462–486 (work/curve, orders/asymptotics, series/product, PNT heuristic) diperiksa aktual dan dialokasikan. ChIX mulai hlm.487 adalah pembaruan topik lain, bukan kelanjutan Bab VIII; jangan menyatakan seluruh buku R7 dituntaskan sebagai Calculus II.
- **R5a/b/c** Korman: LA-v1 telah selesai 147/147 unit aljabar, termasuk semua Ch1–5 dari PDF pengguna dan bagian aljabar Ch6–7 versi resmi. R5b manuskrip resmi penulis 20 Agustus 2023 lengkap Ch6 §§6.1–6.5 hlm.192–243, §6.6 hlm.244–253 (aljabar diskret sudah LA12) dan Ch7 §§7.1–7.6 hlm.254–296 telah ditinjau aktual. [Jembatan wajib LA](../linear-algebra/COVERAGE.md) dialokasikan ke CII16–18,21–23: matrix exp series, linear ODE, nonhomogeneous/periodic, adjoint/Wronskian/Hamiltonian, Jacobian/Hessian/integral berganda, surface metric dan curvature. LA generalized eigen, Jordan dan discrete recurrence tidak dihitung ulang.

Ini merupakan satu domain akhir matematika dari lima domain yang diminta. Lingkupnya lebih luas dari mata kuliah Calc II konvensional karena buku pengguna mencakup analisis lanjut, fungsi kompleks, sistem ODE dan geometri diferensial. Materi tersebut dibangun setelah prasyaratnya dan tetap matematika; tidak ada pemrograman/komputasi perangkat lunak. Teknik numerik kuadratur dan recurrence dipelajari sebagai metode dan bukti matematis secara manual. Tidak mengklaim cakupan seluruh analisis kompleks, PDE, teori bilangan, differential geometry atau masalah riset di luar sumber.

## Koreksi dan penanda epistemologi

- R6 Ch1–3: Riemann sum dengan mesh mengecil tidak berarti galat tiap aproksimasi menurun monoton; nilai tentu vs keluarga antiturunan; pp81–83,88 ada indeks/angka yang perlu dihitung ulang. Simpson n genap dan hipotesis error harus eksplisit.
- R6 Ch4–8: log absolut dan interval, inverse trig abs, pembagian faktor taknol; substitusi pullback tidak membutuhkan invers monoton; cyclic parts konstanta terikat, table hanya terminasi tertentu; trig root signs dan domain, irreducible real quadratic, repeated quadratic recurrence. Beberapa faktor/rumus sumber salah (pp107,129,139,146,153,167,169,171,177–185,191).
- R6 Ch9–10: improper two-sided terpisah, signed area tidak sama absolute total jika crossing, radius axis dan multiple coverage, volume tidak hanya cross sections congruent/similar; koreksi pp201–209,222–238.
- R6 Ch11–13: linearity series dengan convergence, start index r pada pp249,257, comparison positivity, ratio/root absolute, alternating specific hypotheses, Taylor series convergence tidak menjamin equality f; pp289,291–301 dan 302 memerlukan koreksi.
- R6 Ch14–15: cylindrical elevation signed, spherical colatitude, partials bukan total derivative, separable bukan identik autonomous, equilibrium dapat hilang saat membagi, domain log/IVP dan definisi ODE linear.
- R4 Ch16–17: π² irrational proof valid dengan derivative endpoint integer dan factorial; Kepler model mensyaratkan radius positif dan angular momentum nonnol untuk transformasi angle/conic. Tidak menganggap gerak radial memenuhi conic proof yang membagi dengan zero.
- R4 Ch20–30: formal Taylor tidak sama analytic, endpoint power series, absolute complex ratios, branch complex log/root, characteristic 2, real number constructions dengan well-defined order/multiplication, unique ordered isomorphism bukan literal equality. Ch27 asymptotic vs convergent and Stirling relative error.
- R3: domain, inflection/curvature at regular points, exact ODE/phase/transient, lost equilibrium dan square-root branches, PDE wave hypotheses, source table signs. Appendix recreational misleading explanation of limit (arc length not continuous under uniform convergence), fractal assertions dan historical open questions require precise boundaries.
- R5b: Frobenius exp bound needs separate I term (p213); complex generalized modes whole Re/Im, arbitrary greedy Jordan already corrected LA12; periodic solvability, Massera restricted linear setting, Floquet/log branches; Hessian unique critical point not global general; chart seams and rank, first/second form sign; p288 B⁻¹A not Euclidean symmetric and p294 tangent coordinate distinction.
- R7 §3 Euler sine product exact identity vs proof not provided by source; §4 PNT uses heuristic smooth density and differentiation of asymptotic equivalence invalid generally. PNT stated as theorem; do not pretend heuristic proves it.

## Ringkasan

| Bab | Unit | Terbit | Tersisa |
|---|---:|---:|---:|
| CII01 — Kuadratur, galat dan kesiapan Calculus II | 6 | 6 | 0 |
| CII02 — Strategi antiturunan dan substitusi lanjutan | 9 | 9 | 0 |
| CII03 — Integrasi parsial dan reduksi | 9 | 9 | 0 |
| CII04 — Integral trigonometri, trig substitution dan hiperbolik | 10 | 10 | 0 |
| CII05 — Rasional, pecahan parsial dan rasionalisasi | 9 | 9 | 0 |
| CII06 — Integral tak wajar, konvergensi dan integral khusus | 12 | 12 | 0 |
| CII07 — Aplikasi integral: luas, volume dan permukaan revolusi | 10 | 10 | 0 |
| CII08 — Kurva parametrik, panjang, kelengkungan dan orbit | 12 | 12 | 0 |
| CII09 — Barisan takhingga dan kelengkapan | 9 | 9 | 0 |
| CII10 — Deret numerik dan uji konvergensi | 15 | 15 | 0 |
| CII11 — Taylor polinomial, aproksimasi dan galat | 10 | 10 | 0 |
| CII12 — Konvergensi seragam dan pertukaran limit | 9 | 9 | 0 |
| CII13 — Power series real dan fungsi analitik | 11 | 11 | 0 |
| CII14 — Irasionalitas, transendensi dan batas heuristik | 9 | 9 | 0 |
| CII15 — Lapangan dan konstruksi bilangan real | 9 | 9 | 0 |
| CII16 — Kalkulus multivariabel: turunan, Hessian dan fungsi invers | 12 | 12 | 0 |
| CII17 — Integral berganda dan perubahan koordinat | 10 | 10 | 0 |
| CII18 — Permukaan, metric, integral permukaan dan kelengkungan | 12 | 12 | 0 |
| CII19 — Bilangan kompleks lanjutan dan fungsi kompleks | 9 | 9 | 0 |
| CII20 — Deret kompleks, fungsi elementer dan asimtotik | 11 | 11 | 0 |
| CII21 — Persamaan diferensial skalar dan pengantar PDE | 11 | 11 | 0 |
| CII22 — Sistem diferensial linear homogen dan matrix exponential | 11 | 11 | 0 |
| CII23 — Sistem berubah koefisien, periodik dan Hamiltonian | 12 | 12 | 0 |
| CII24 — Sintesis Calculus II dan gerbang akhir | 8 | 8 | 0 |
| **Total** | **245** | **245** | **0** |

## Rincian unit

Tingkat **pendalaman** berarti konsep/metode/pembuktian baru atau aplikasi substantif; **asesmen** menguji integrasi keterampilan bab. Status terbit bukan klaim personal mastery.

### CII01 — Kuadratur, galat dan kesiapan Calculus II

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII01.01 | Jumlah kiri/kanan/titik tengah sebagai estimasi numerik, monotone bounds dan mesh | pendalaman | R6 Ch3 hlm.73–91; R4 Ch19 hlm.399–401 | Terbit: [Bab 1.1 A](ch01-01a-quadrature.md) |
| CII01.02 | Trapesium komposit, partisi tidak seragam, interpolasi linear dan bukti bobot | pendalaman | R6 Ch3 hlm.79–83; R4 Ch19 hlm.399–401 | Terbit: [Bab 1.1 A](ch01-01a-quadrature.md) |
| CII01.03 | Simpson dari interpolasi kuadrat, n genap, ketepatan kubik dan syarat | pendalaman | R6 Ch3 hlm.81–84; R4 Ch19 hlm.399–401 | Terbit: [Bab 1.1 A](ch01-01a-quadrature.md) |
| CII01.04 | Galat trap/midpoint/Simpson melalui sisa interpolasi dan integral, exactness dan tanda | pendalaman | R4 Ch19 hlm.399–401; R6 Ch3 hlm.73–91; pengayaan midpoint | Terbit: [Bab 1.1 A](ch01-01a-quadrature.md) |
| CII01.05 | Pilih langkah untuk toleransi, perbandingan aturan, keterbatasan non-smooth dan estimasi manual | pendalaman | R6 Ch3 hlm.73–102; R4 Ch19 hlm.399–401 | Terbit: [Bab 1.1 A](ch01-01a-quadrature.md) |
| CII01.06 | Asesmen kuadratur dan kesiapan: domain, L’Hôpital, FTC, signed area dan antiturunan (review tidak dihitung sebagai materi baru) | asesmen | R6 Ch1–4 hlm.11–116, Ch16–17 hlm.343–352; R4 Ch19 hlm.399–401; CI/PC prasyarat | Terbit: [Bab 1.1 B](ch01-01b-mastery.md) |

### CII02 — Strategi antiturunan dan substitusi lanjutan

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII02.01 | Keluarga antiturunan sebagai strategi, domain dan verifikasi, aljabar awal, inverse trig dan tanda | pendalaman | R6 Ch4 hlm.105–116; R4 Ch19 hlm.363–388; R3 tabel hlm.276–278 | Terbit: [Bab 2.1 A](ch02-01a-substitution-strategy.md) |
| CII02.02 | Substitusi pullback lewat FTC dan chain rule, kondisi komposisi dan g tidak perlu monoton | pendalaman | R6 Ch5 hlm.117–134; R4 Ch19 hlm.363–388; R3 XX hlm.227–234 | Terbit: [Bab 2.1 A](ch02-01a-substitution-strategy.md) |
| CII02.03 | Substitusi afin a≠0, faktor skala, mengenali derivative matching | pendalaman | R6 Ch5 hlm.117–134; R3 XX hlm.227–234 | Terbit: [Bab 2.1 A](ch02-01a-substitution-strategy.md) |
| CII02.04 | Pencocokan nonlinear: akar, pangkat, trig, exp, log dan interval domain | pendalaman | R6 Ch5 hlm.117–134; R4 Ch19 hlm.363–388 | Terbit: [Bab 2.1 A](ch02-01a-substitution-strategy.md) |
| CII02.05 | Faktor yang tampak hilang, rewrite yang sah, pilih inner function dan noncontoh | pendalaman | R6 Ch4–5 hlm.105–134; R3 XX hlm.227–234 | Terbit: [Bab 2.1 A](ch02-01a-substitution-strategy.md) |
| CII02.06 | Substitusi invers, cabang satu-satu dan regularitas, tanda akar serta konstanta per interval | pendalaman | R4 Ch19 hlm.363–388; R6 Ch5 hlm.117–134 | Terbit: [Bab 2.1 B](ch02-01b-inverse-definite-substitution.md) |
| CII02.07 | Substitusi integral tentu, endpoint dan orientasi, no mixed variable, improper via limit terpisah | pendalaman | R6 Ch5 hlm.128–134; R4 Ch19 hlm.363–388 | Terbit: [Bab 2.1 B](ch02-01b-inverse-definite-substitution.md) |
| CII02.08 | Substitusi bertingkat, rationalizing akar dan exp, bentuk non-elementer dan keputusan metode | pendalaman | R4 Ch19 hlm.363–388; R3 XX hlm.227–234; R6 Ch5 hlm.117–134 | Terbit: [Bab 2.1 B](ch02-01b-inverse-definite-substitution.md) |
| CII02.09 | Asesmen strategi, domain, perubahan variabel dan verifikasi | asesmen | R6 Ch4–5 hlm.105–134; R4 Ch19 hlm.363–388; R3 XX hlm.227–234 | Terbit: [Bab 2.1 C](ch02-01c-mastery.md) |

### CII03 — Integrasi parsial dan reduksi

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII03.01 | Identitas parts dari product rule/FTC, indefinite dan definite, kelayakan suku batas | pendalaman | R6 Ch6 hlm.135–150; R4 Ch19 hlm.363–388; R3 XX hlm.227–234 | Terbit: [Bab 3.1 A](ch03-01a-integration-by-parts.md) |
| CII03.02 | Memilih u/dv sebagai heuristik dan bukan hukum, log/invers/trig/aljabar/exp | pendalaman | R6 Ch6 hlm.135–150; R4 Ch19 hlm.363–388 | Terbit: [Bab 3.1 A](ch03-01a-integration-by-parts.md) |
| CII03.03 | Log dan inverse trig tunggal serta komposisi pangkat, interval dan konstanta | pendalaman | R6 Ch6 hlm.138–146; R4 Ch19 hlm.363–388 | Terbit: [Bab 3.1 A](ch03-01a-integration-by-parts.md) |
| CII03.04 | Polynomial × exp/trig, parts berulang, tabel finite dengan remainder sah | pendalaman | R6 Ch6 hlm.140–147; R4 Ch19 hlm.363–388 | Terbit: [Bab 3.1 A](ch03-01a-integration-by-parts.md) |
| CII03.05 | Cyclic exp×sin/cos, konstanta tetap, solusi identitas dan parameter nol/resonance | pendalaman | R6 Ch6 hlm.147–150; R3 XXI hlm.239–242; R4 Ch19 hlm.363–388 | Terbit: [Bab 3.1 B](ch03-01b-reduction-oscillation.md) |
| CII03.06 | Rumus reduksi xⁿeˣ, (ln x)ⁿ, higher primitives dan convolution | pendalaman | R4 Ch19 hlm.363–398; R3 XX hlm.227–234 | Terbit: [Bab 3.1 B](ch03-01b-reduction-oscillation.md) |
| CII03.07 | Integral fungsi inverse melalui parts/cabang, hubungan primitif dan geometri | pendalaman | R4 Ch19 hlm.363–388; R6 Ch6 hlm.135–150 | Terbit: [Bab 3.1 B](ch03-01b-reduction-oscillation.md) |
| CII03.08 | Parts untuk estimasi: Riemann–Lebesgue via C¹ dan approximation step; batas generalisasi | pendalaman | R4 Ch19 hlm.388–398 | Terbit: [Bab 3.1 B](ch03-01b-reduction-oscillation.md) |
| CII03.09 | Asesmen parts, reduksi, siklik dan pemilihan teknik | asesmen | R6 Ch6 hlm.135–150; R4 Ch19 hlm.363–398; R3 XX hlm.227–234 | Terbit: [Bab 3.1 C](ch03-01c-mastery.md) |

### CII04 — Integral trigonometri, trig substitution dan hiperbolik

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII04.01 | Enam primitive trigonometri dasar, log abs, perioda singular, derivasi | pendalaman | R6 Ch7 hlm.151–172; R3 tabel hlm.276–278 | Terbit: [Bab 4.1 A](ch04-01a-trigonometric-integrals.md) |
| CII04.02 | Sin/cos pangkat ganjil-genap, pilih faktor, domain pangkat noninteger dan negatif | pendalaman | R6 Ch7 hlm.152–160; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 A](ch04-01a-trigonometric-integrals.md) |
| CII04.03 | Half-angle/product-to-sum, sin mx cos nx dan kasus resonance m=±n | pendalaman | R6 Ch7 hlm.154–160; R3 tabel hlm.276–278 | Terbit: [Bab 4.1 A](ch04-01a-trigonometric-integrals.md) |
| CII04.04 | Tan/sec parity dan recurrence odd sec/even powers/pure tan; cot/csc tanda dan recurrence | pendalaman | R6 Ch7 hlm.160–164; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 A](ch04-01a-trigonometric-integrals.md) |
| CII04.05 | Substitusi √(a²−bx²) dengan sin, cabang dan inverse triangle | pendalaman | R6 Ch7 hlm.164–172; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 B](ch04-01b-trig-hyperbolic-substitution.md) |
| CII04.06 | Substitusi √(a²+bx²) dengan tan, skala a/√b, domain dan tanda | pendalaman | R6 Ch7 hlm.164–172; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 B](ch04-01b-trig-hyperbolic-substitution.md) |
| CII04.07 | Substitusi √(bx²−a²) dengan sec, cabang negatif/positif dan singularitas | pendalaman | R6 Ch7 hlm.164–172; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 B](ch04-01b-trig-hyperbolic-substitution.md) |
| CII04.08 | Complete square, memilih trig atau substitution sederhana, rational trig t=tan(x/2) dan cabang | pendalaman | R6 Ch7 hlm.164–172; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 B](ch04-01b-trig-hyperbolic-substitution.md) |
| CII04.09 | Hiperbolik sinh/cosh dan invers log, √(a²+x²)/√(x²−a²), perbandingan metode | pendalaman | R3 XX,XXIII hlm.227–234,263–275; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 B](ch04-01b-trig-hyperbolic-substitution.md) |
| CII04.10 | Asesmen semua keluarga trig, substitusi, domain dan reduksi | asesmen | R6 Ch7 hlm.151–172; R3 XX,XXIII hlm.227–234,263–275; R4 Ch19 hlm.363–388 | Terbit: [Bab 4.1 C](ch04-01c-mastery.md) |

### CII05 — Rasional, pecahan parsial dan rasionalisasi

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII05.01 | Proper rational, polynomial long division, aljabar dekomposisi PC sebagai prasyarat | pendalaman | R6 Ch8 hlm.173–194; R4 Ch19 hlm.363–388 | Terbit: [Bab 5.1 A](ch05-01a-rational-linear-factors.md) |
| CII05.02 | Bukti bentuk dekomposisi faktor koprima real, unik dan degree numerator, klarifikasi irreducible | pendalaman | R6 Ch8 hlm.173–184; R4 Ch19 hlm.363–388 | Terbit: [Bab 5.1 A](ch05-01a-rational-linear-factors.md) |
| CII05.03 | Linear factor berbeda, root plugging pada identitas cleared denominators, coefficient system | pendalaman | R6 Ch8 hlm.177–186; R3 XIII,XX hlm.139–149,227–234 | Terbit: [Bab 5.1 A](ch05-01a-rational-linear-factors.md) |
| CII05.04 | Linear factor repeated, log dan inverse powers, domain per komponen | pendalaman | R6 Ch8 hlm.177–186; R4 Ch19 hlm.363–388 | Terbit: [Bab 5.1 A](ch05-01a-rational-linear-factors.md) |
| CII05.05 | Irreducible quadratic, derivative splitting, complete square, arctan dengan kondisi discriminant | pendalaman | R6 Ch8 hlm.179–186; R4 Ch19 hlm.363–388 | Terbit: [Bab 5.1 B](ch05-01b-rational-quadratic-factors.md) |
| CII05.06 | Repeated quadratic Qᵏ dan recurrence arctan/trig, mixed factors | pendalaman | R6 Ch8 hlm.173–194; R4 Ch19 hlm.363–388 | Terbit: [Bab 5.1 B](ch05-01b-rational-quadratic-factors.md) |
| CII05.07 | Improper rational expression (degree) dan quotient polynomial, gabung teknik | pendalaman | R6 Ch8 hlm.187–194; R3 XX hlm.227–234 | Terbit: [Bab 5.1 B](ch05-01b-rational-quadratic-factors.md) |
| CII05.08 | Rasionalisasi nested radical/exponential, rational trig universal branch dan contoh non-elementer | pendalaman | R4 Ch19 hlm.363–388; R3 XX hlm.227–234 | Terbit: [Bab 5.1 B](ch05-01b-rational-quadratic-factors.md) |
| CII05.09 | Asesmen dekomposisi integrasi, domain, verifikasi dan metode gabungan | asesmen | R6 Ch8 hlm.173–194; R4 Ch19 hlm.363–388; R3 XX hlm.227–234 | Terbit: [Bab 5.1 C](ch05-01c-mastery.md) |

### CII06 — Integral tak wajar, konvergensi dan integral khusus

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII06.01 | Improper di ±∞ satu/dua endpoint, setiap limit independen dan nilai extended vs DNE | pendalaman | R6 Ch9 hlm.197–204; R4 Ch19 hlm.388–398 | Terbit: [Bab 6.1 A](ch06-01a-improper-convergence.md) |
| CII06.02 | Endpoint singular/internal split, tidak ada principal-value cancellation, p-test dekat nol vs ∞ | pendalaman | R6 Ch9 hlm.199–204; R4 Ch19 hlm.388–398 | Terbit: [Bab 6.1 A](ch06-01a-improper-convergence.md) |
| CII06.03 | Comparison integral positive, limit comparison dan convergence absolut/conditional | pendalaman | R6 Ch9 hlm.199–204; R4 Ch19 hlm.388–398; Ch23 hlm.471–498 | Terbit: [Bab 6.1 A](ch06-01a-improper-convergence.md) |
| CII06.04 | Integral osilasi sin x/x, Dirichlet/parts dengan boundary, convergence vs absolute | pendalaman | R4 Ch19 hlm.388–398; Ch23 hlm.471–498 | Terbit: [Bab 6.1 A](ch06-01a-improper-convergence.md) |
| CII06.05 | Weighted mean value theorem kedua dan finite Abel summation, monotone weights | pendalaman | R4 Ch19 hlm.388–398; Ch23 hlm.471–498 | Terbit: [Bab 6.1 B](ch06-01b-weighted-gamma.md) |
| CII06.06 | Approximating identity compact/noncompact, limit under integral dengan estimasi dan counterexample | pendalaman | R4 Ch19 hlm.388–398; Ch24 hlm.499–525 | Terbit: [Bab 6.1 B](ch06-01b-weighted-gamma.md) |
| CII06.07 | Integral refleksi/simetri dan log sin, double-angle/trig improper | pendalaman | R4 Ch19 hlm.388–398 | Terbit: [Bab 6.1 B](ch06-01b-weighted-gamma.md) |
| CII06.08 | Gamma integral convergence, recurrence dan factorial, special values dengan prasyarat | pendalaman | R4 Ch19 hlm.388–398; Ch21 hlm.442–451 | Terbit: [Bab 6.1 B](ch06-01b-weighted-gamma.md) |
| CII06.09 | Frullani dengan hipotesis endpoint/regularity dan pembuktian limit | pendalaman | R4 Ch19 hlm.388–398 | Terbit: [Bab 6.1 C](ch06-01c-frullani-wallis.md) |
| CII06.10 | Wallis integrals/product dan bounds, hubung factorial asymptotics | pendalaman | R4 Ch19 hlm.388–398; Ch27 hlm.575–578; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 6.1 C](ch06-01c-frullani-wallis.md) |
| CII06.11 | Improper parts, substitution dengan limit, integral parameter; Gaussian hanya setelah integrasi ganda | pendalaman | R4 Ch19 hlm.388–398; R6 Ch9 hlm.197–204 | Terbit: [Bab 6.1 C](ch06-01c-frullani-wallis.md) |
| CII06.12 | Asesmen konvergensi, osilasi, singularitas, integral khusus dan hipotesis | asesmen | R6 Ch9 hlm.197–204; R4 Ch19 hlm.388–398 | Terbit: [Bab 6.1 D](ch06-01d-mastery.md) |

### CII07 — Aplikasi integral: luas, volume dan permukaan revolusi

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII07.01 | Piecewise area, intersections dan switching sign, ∫|f−g|, dx/dy dan inverse branches | pendalaman | R6 Ch9 hlm.204–214; R4 Ch19 hlm.388–408 | Terbit: [Bab 7.1 A](ch07-01a-area-volume.md) |
| CII07.02 | Area polar dari sektor dan syarat ray coverage, nonoverlap dan signed orientation | pendalaman | R4 Ch13 P24 hlm.253–281, Ch19 hlm.388–408; R6 Ch2 hlm.50–51 | Terbit: [Bab 7.1 A](ch07-01a-area-volume.md) |
| CII07.03 | Slicing cross-section area A(x), volume prism/pyramid/scaled/noncongruent, model piecewise | pendalaman | R6 Ch10 hlm.219–226; R4 Ch19 Appendix hlm.402–408 | Terbit: [Bab 7.1 A](ch07-01a-area-volume.md) |
| CII07.04 | Disk/washer arbitrary axis, inner/outer radial distance, crossed curves, axis crossing | pendalaman | R6 Ch10 hlm.226–234; R4 Ch19 Appendix hlm.402–408 | Terbit: [Bab 7.1 A](ch07-01a-area-volume.md) |
| CII07.05 | Shell method limit annulus, radius/h, axis crossing dan duplicate radius, dx/dy | pendalaman | R6 Ch10 hlm.234–240; R4 Ch19 Appendix hlm.402–408 | Terbit: [Bab 7.1 A](ch07-01a-area-volume.md) |
| CII07.06 | Disk/shell equivalence, choose by region, ellipsoid, torus, drilled sphere dan cylinder intersection | pendalaman | R4 Ch19 Appendix hlm.402–408; R6 Ch10 hlm.219–240 | Terbit: [Bab 7.1 B](ch07-01b-revolution-centroid.md) |
| CII07.07 | Permukaan revolusi dari frustum, radius absolut, regularitas, caps dan parameter | pendalaman | R6 Ch10 hlm.229–230; R4 Ch19 Appendix hlm.402–408 | Terbit: [Bab 7.1 B](ch07-01b-revolution-centroid.md) |
| CII07.08 | Sphere/zone area, volume/surface of Gabriel horn dan paint caveat | pendalaman | R4 Ch19 Appendix hlm.402–408 | Terbit: [Bab 7.1 B](ch07-01b-revolution-centroid.md) |
| CII07.09 | Kerja dan momen/centroid: akumulasi weighted, invarian unit, pendalaman beyond CI | pendalaman | R7 VIII Supplement §1 hlm.462–468; R6 Ch9–10 hlm.197–240; CI11 prasyarat | Terbit: [Bab 7.1 B](ch07-01b-revolution-centroid.md) |
| CII07.10 | Asesmen luas, volume, shell/washer, permukaan dan model weighted | asesmen | R6 Ch9–10 hlm.197–240; R4 Ch19 Appendix hlm.402–408; R7 VIII Supplement §1 hlm.462–468 | Terbit: [Bab 7.1 C](ch07-01c-mastery.md) |

### CII08 — Kurva parametrik, panjang, kelengkungan dan orbit

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII08.01 | Kurva vektor, parameter, velocity/acceleration/speed dan orientasi regular, basis LA prasyarat | pendalaman | R4 Ch12 Appendix hlm.244–252; R5b §7.3 hlm.268–276; R3 XXII–XXIII hlm.249–275 | Terbit: [Bab 8.1 A](ch08-01a-curve-arclength.md) |
| CII08.02 | Arc length graph via polygon sums, C¹ dan uniform continuity, chord vs arc | pendalaman | R6 Ch9 hlm.215–217; R4 Ch19 hlm.388–398; R3 XXIII hlm.263–275 | Terbit: [Bab 8.1 A](ch08-01a-curve-arclength.md) |
| CII08.03 | Arc length parametrik/inverse graph dan monotone reparam invariance, vertical tangents | pendalaman | R4 Ch19 hlm.388–398; R5b §7.3 hlm.268–276; R3 XXIII hlm.263–275 | Terbit: [Bab 8.1 A](ch08-01a-curve-arclength.md) |
| CII08.04 | Polar arc length dan improper endpoints, cardioid/spiral/astroid/circle | pendalaman | R3 XXIII hlm.263–275; R4 Ch19 hlm.388–398 | Terbit: [Bab 8.1 A](ch08-01a-curve-arclength.md) |
| CII08.05 | Unit speed, arc-length parameter, unit tangent dan derivative normal | pendalaman | R5b §7.3 hlm.268–276; R3 XXII hlm.249–262 | Terbit: [Bab 8.1 A](ch08-01a-curve-arclength.md) |
| CII08.06 | Signed curvature vs magnitude, κ formula graph/param, cusp/κ=0 boundary, concavity not curvature | pendalaman | R3 XXII hlm.249–262; R5b §7.3 hlm.268–276 | Terbit: [Bab 8.1 B](ch08-01b-curvature-orbits.md) |
| CII08.07 | Osculating center through second-order contact, radius/sign, graph/vertical branch, circle/catenary/cycloid | pendalaman | R3 XXII–XXIII hlm.249–275; R4 Ch19 hlm.388–398 | Terbit: [Bab 8.1 B](ch08-01b-curvature-orbits.md) |
| CII08.08 | Catenary, tractrix, cycloid dan hyperbolic arc cases, nonoverlap/multiplicity and units | pendalaman | R3 XXII–XXIII hlm.249–275; R4 Ch19 hlm.388–398 | Terbit: [Bab 8.1 B](ch08-01b-curvature-orbits.md) |
| CII08.09 | Kepler area law from polar area + determinant, central acceleration iff constant angular momentum with r>0 | pendalaman | R4 Ch17 hlm.330–338 | Terbit: [Bab 8.1 B](ch08-01b-curvature-orbits.md) |
| CII08.10 | Inverse-square orbit conic using angle parameter, M≠0, monotone angle branch, radial degeneracy | pendalaman | R4 Ch17 hlm.334–338 | Terbit: [Bab 8.1 B](ch08-01b-curvature-orbits.md) |
| CII08.11 | Kepler third law for elliptical orbits, converse conic under central force, physical assumptions | pendalaman | R4 Ch17 hlm.336–338 | Terbit: [Bab 8.1 B](ch08-01b-curvature-orbits.md) |
| CII08.12 | Asesmen curve/length/curvature/orbit with hypotheses | asesmen | R6 Ch9 hlm.215–217; R3 XXII–XXIII hlm.249–275; R4 Ch17 hlm.330–338, Ch19 hlm.388–408; R5b §7.3 hlm.268–276 | Terbit: [Bab 8.1 C](ch08-01c-mastery.md) |

### CII09 — Barisan takhingga dan kelengkapan

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII09.01 | Definisi ε–N dan index, limit uniqueness/laws and boundedness, sequential function limits with precise domain | pendalaman | R6 Ch11 hlm.243–260; R4 Ch22 hlm.452–470 | Terbit: [Bab 9.1 A](ch09-01a-sequence-completeness.md) |
| CII09.02 | Monotone bounded convergence, subsequence, peak points dan monotone subsequence theorem | pendalaman | R4 Ch22 hlm.452–470 | Terbit: [Bab 9.1 A](ch09-01a-sequence-completeness.md) |
| CII09.03 | Bolzano–Weierstrass for bounded sequences, extraction, proofs and nonexample | pendalaman | R4 Ch22 hlm.452–470; CI03 completeness prasyarat | Terbit: [Bab 9.1 A](ch09-01a-sequence-completeness.md) |
| CII09.04 | Cauchy criterion iff convergence in R, proof via completeness/BW | pendalaman | R4 Ch22 hlm.452–470 | Terbit: [Bab 9.1 A](ch09-01a-sequence-completeness.md) |
| CII09.05 | limsup/liminf and extended values, characterization via tail sup/inf, oscillation | pendalaman | R4 Ch22 hlm.452–470 | Terbit: [Bab 9.1 B](ch09-01b-iteration-asymptotic-sampling.md) |
| CII09.06 | Nested sequences, fixed point/contraction proof, rates and Newton example conditions | pendalaman | R4 Ch22 hlm.452–470 | Terbit: [Bab 9.1 B](ch09-01b-iteration-asymptotic-sampling.md) |
| CII09.07 | Asymptotic scales exp/powers/log, factorial and log factorial bounds, sequence ratios | pendalaman | R7 VIII Supplement §2 hlm.469–472; R4 Ch22 hlm.452–470 | Terbit: [Bab 9.1 B](ch09-01b-iteration-asymptotic-sampling.md) |
| CII09.08 | Riemann sum limits and extension real exponent, Stirling preliminary only | pendalaman | R4 Ch22 hlm.452–470; R7 VIII Supplement §2 hlm.469–472 | Terbit: [Bab 9.1 B](ch09-01b-iteration-asymptotic-sampling.md) |
| CII09.09 | Asesmen sequential convergence, Cauchy, subsequence, estimates dan asymptotic | asesmen | R6 Ch11 hlm.243–260; R4 Ch22 hlm.452–470; R7 VIII Supplement §2 hlm.469–472 | Terbit: [Bab 9.1 C](ch09-01c-mastery.md) |

### CII10 — Deret numerik dan uji konvergensi

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII10.01 | Partial sums vs terms, index shift finite prefix, linearity only convergent, nth-term necessary not sufficient | pendalaman | R6 Ch11–12 hlm.243–264; R4 Ch23 hlm.471–498; R7 VIII Supplement §3 hlm.472–481 | Terbit: [Bab 10.1 A](ch10-01a-series-comparison.md) |
| CII10.02 | Geometric series finite proof, r=±1, |r|<1 and a=0, telescoping general | pendalaman | R6 Ch11 hlm.243–260; R4 Ch23 hlm.471–498 | Terbit: [Bab 10.1 A](ch10-01a-series-comparison.md) |
| CII10.03 | Positive series monotone partial sums and harmonic/p-series proof, dyadic condensation | pendalaman | R6 Ch11–12 hlm.243–282; R4 Ch23 hlm.471–498; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 10.1 A](ch10-01a-series-comparison.md) |
| CII10.04 | Direct comparison eventual nonnegative, proof and direction, finite-prefix | pendalaman | R6 Ch12 hlm.261–282; R4 Ch23 hlm.471–498 | Terbit: [Bab 10.1 A](ch10-01a-series-comparison.md) |
| CII10.05 | Limit comparison positive finite, 0/∞ one-way extensions, polynomial dominant order | pendalaman | R6 Ch12 hlm.261–282; R4 Ch23 hlm.471–498 | Terbit: [Bab 10.1 A](ch10-01a-series-comparison.md) |
| CII10.06 | Integral test with eventually positive continuous decreasing, rectangle and remainder bounds | pendalaman | R6 Ch12 hlm.261–282; R4 Ch23 hlm.471–498 | Terbit: [Bab 10.1 B](ch10-01b-convergence-alternating.md) |
| CII10.07 | Ratio test absolute, nonzero eventual and limsup variants, threshold inconclusive | pendalaman | R6 Ch12 hlm.261–282; R4 Ch23 hlm.471–498 | Terbit: [Bab 10.1 B](ch10-01b-convergence-alternating.md) |
| CII10.08 | Root test and limsup, comparison to ratio and sparse terms, threshold 1 | pendalaman | R6 Ch12 hlm.261–282; R4 Ch23 hlm.471–498 | Terbit: [Bab 10.1 B](ch10-01b-convergence-alternating.md) |
| CII10.09 | Alternating series even/odd proof, eventual monotonic/tending zero, remainder bounds | pendalaman | R6 Ch12 hlm.261–282; R4 Ch23 hlm.471–498 | Terbit: [Bab 10.1 B](ch10-01b-convergence-alternating.md) |
| CII10.10 | Absolute convergence via Cauchy, conditional, regrouping and rearrangement theorem | pendalaman | R4 Ch23 hlm.471–488; R6 Ch12 hlm.261–282 | Terbit: [Bab 10.1 B](ch10-01b-convergence-alternating.md) |
| CII10.11 | Dirichlet and Abel summation by parts, bounded partial sum hypotheses | pendalaman | R4 Ch23 hlm.471–498; Ch19 hlm.388–398 | Terbit: [Bab 10.1 C](ch10-01c-products-abel-zeta.md) |
| CII10.12 | Cauchy product/double product convergence absolute; conditional boundary | pendalaman | R4 Ch23 hlm.486–498 | Terbit: [Bab 10.1 C](ch10-01c-products-abel-zeta.md) |
| CII10.13 | Cesàro summation, infinite products via logs and decimal/repeating/Egyptian fractions families | pendalaman | R4 Ch23 hlm.471–498; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 10.1 C](ch10-01c-products-abel-zeta.md) |
| CII10.14 | ζ(s), Euler prime product for s>1 via finite factorization, harmonic contradiction to finite primes | pendalaman | R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 10.1 C](ch10-01c-products-abel-zeta.md) |
| CII10.15 | Asesmen uji deret, remainder, conditional/rearrangement dan produk | asesmen | R6 Ch11–12 hlm.243–282; R4 Ch23 hlm.471–498; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 10.1 D](ch10-01d-mastery.md) |

### CII11 — Taylor polinomial, aproksimasi dan galat

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII11.01 | Taylor polynomial uniqueness/order contact, o((x−a)^n), distinguish exact finite and infinite | pendalaman | R4 Ch20 hlm.411–419; R6 Ch13 hlm.283–304 | Terbit: [Bab 11.1 A](ch11-01a-taylor-remainder.md) |
| CII11.02 | Higher derivative extremum and flat-function counterexample, first nonzero derivative | pendalaman | R4 Ch20 hlm.411–419 | Terbit: [Bab 11.1 A](ch11-01a-taylor-remainder.md) |
| CII11.03 | Taylor remainder integral proof via parts and smoothness | pendalaman | R4 Ch20 hlm.420–430 | Terbit: [Bab 11.1 A](ch11-01a-taylor-remainder.md) |
| CII11.04 | Lagrange/CMVT proof and Cauchy remainder with location ξ and domain | pendalaman | R4 Ch20 hlm.420–441; R6 Ch13 hlm.301–304 | Terbit: [Bab 11.1 A](ch11-01a-taylor-remainder.md) |
| CII11.05 | Bound on exp/sin/cos/log/arctan, interval and x<0 signs, choose degree for tolerance | pendalaman | R4 Ch20 hlm.420–430; R6 Ch13 hlm.291–304 | Terbit: [Bab 11.1 A](ch11-01a-taylor-remainder.md) |
| CII11.06 | Finite geometric identity arctan/log approximation, Leibniz π remainder and precision | pendalaman | R4 Ch20 hlm.420–430; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 11.1 B](ch11-01b-taylor-approximation.md) |
| CII11.07 | Algebra of truncations: recenter, product, reciprocal, composition, limit evaluation | pendalaman | R4 Ch20 problems hlm.431–441 | Terbit: [Bab 11.1 B](ch11-01b-taylor-approximation.md) |
| CII11.08 | Taylor applied root approximation, second derivative symmetry example and conditions | pendalaman | R4 Ch20 problems hlm.431–441 | Terbit: [Bab 11.1 B](ch11-01b-taylor-approximation.md) |
| CII11.09 | Convergence of Taylor series not equality f; smooth flat exp(−1/x²), prove remainder→0 for elementary targets | pendalaman | R4 Ch20 hlm.428–441; Ch24 hlm.499–525; R6 Ch13 hlm.298–304 | Terbit: [Bab 11.1 B](ch11-01b-taylor-approximation.md) |
| CII11.10 | Asesmen Taylor, error, approximation vs representation, examples boundary | asesmen | R4 Ch20 hlm.411–441; R6 Ch13 hlm.283–304 | Terbit: [Bab 11.1 C](ch11-01c-mastery.md) |

### CII12 — Konvergensi seragam dan pertukaran limit

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII12.01 | Pointwise vs uniform quantifiers, sup norm and examples near endpoints | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 A](ch12-01a-uniform-convergence.md) |
| CII12.02 | Uniform limit continuous, comparison to prior uniform continuity, proof | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 A](ch12-01a-uniform-convergence.md) |
| CII12.03 | Uniform convergence and integrability/integral interchange with bound, counterexamples | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 A](ch12-01a-uniform-convergence.md) |
| CII12.04 | Uniform convergence derivative plus convergence at one point, theorem and counterexample | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 A](ch12-01a-uniform-convergence.md) |
| CII12.05 | Uniform Cauchy criterion, Weierstrass M-test, series of functions | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 A](ch12-01a-uniform-convergence.md) |
| CII12.06 | Dini monotone convergence of continuous functions on compact, proof and counterexamples | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 B](ch12-01b-dini-regulated-fractal.md) |
| CII12.07 | Step/regulated approximations, continuity issues and length example | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 B](ch12-01b-dini-regulated-fractal.md) |
| CII12.08 | Continuous nowhere differentiable construction and proof family with explicit conditions | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 B](ch12-01b-dini-regulated-fractal.md) |
| CII12.09 | Asesmen uniform convergence/limit interchange and hypotheses | asesmen | R4 Ch24 hlm.499–525 | Terbit: [Bab 12.1 C](ch12-01c-mastery.md) |

### CII13 — Power series real dan fungsi analitik

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII13.01 | Power series center, radius 0/R/∞, inside/outside proof using comparison, both endpoints individually | pendalaman | R6 Ch13 hlm.286–290; R4 Ch24 hlm.499–525 | Terbit: [Bab 13.1 A](ch13-01a-power-series.md) |
| CII13.02 | Radius Cauchy–Hadamard real limsup and ratio special case, zero coefficients | pendalaman | R4 Ch24 hlm.499–525; Ch27 hlm.555–578; R6 Ch13 hlm.286–290 | Terbit: [Bab 13.1 A](ch13-01a-power-series.md) |
| CII13.03 | Termwise integral & derivative interior via compact-uniform bounds, same radius and constants | pendalaman | R6 Ch13 hlm.286–304; R4 Ch24 hlm.499–525 | Terbit: [Bab 13.1 A](ch13-01a-power-series.md) |
| CII13.04 | Taylor/Maclaurin coefficient uniqueness, analytic vs smooth, identity principle real local | pendalaman | R4 Ch24 hlm.499–525; R6 Ch13 hlm.291–304 | Terbit: [Bab 13.1 A](ch13-01a-power-series.md) |
| CII13.05 | exp/sin/cos rigorous representations from remainder and ODE, integration successive bounds | pendalaman | R4 Ch20 hlm.420–430; Ch24 hlm.499–525; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 13.1 A](ch13-01a-power-series.md) |
| CII13.06 | Geometric/log/arctan series, endpoints, alternating errors, symmetric log acceleration | pendalaman | R7 VIII Supplement §3 hlm.472–482; R4 Ch20,24 hlm.420–441,499–525 | Terbit: [Bab 13.1 B](ch13-01b-binomial-abel-products.md) |
| CII13.07 | Generalized binomial proof via ODE/coefficient recurrence, radius and endpoint classification | pendalaman | R4 Ch23–24 hlm.471–525; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 13.1 B](ch13-01b-binomial-abel-products.md) |
| CII13.08 | Absolute product, reciprocal, composition/recenter local, power series identity boundary | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 13.1 B](ch13-01b-binomial-abel-products.md) |
| CII13.09 | Abel endpoint theorem and Abel summation, Cauchy product limit boundary | pendalaman | R4 Ch24 hlm.499–525 | Terbit: [Bab 13.1 B](ch13-01b-binomial-abel-products.md) |
| CII13.10 | Sine infinite product convergence and Wallis deduction, exact identity vs heuristic/theorem | pendalaman | R7 VIII Supplement §3 hlm.472–482; R4 Ch19 hlm.388–398 | Terbit: [Bab 13.1 B](ch13-01b-binomial-abel-products.md) |
| CII13.11 | Asesmen power series radius, endpoints, operations, error and representation | asesmen | R6 Ch13 hlm.283–304; R4 Ch24 hlm.499–525; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 13.1 C](ch13-01c-mastery.md) |

### CII14 — Irasionalitas, transendensi dan batas heuristik

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII14.01 | Polynomial integral device, derivative integers at endpoints and factorial domination | pendalaman | R4 Ch16 hlm.324–329 | Terbit: [Bab 14.1 A](ch14-01a-irrational-transcendental.md) |
| CII14.02 | Proof π² irrational via integral identity; polygon area recursion and Viète product | pendalaman | R4 Ch16 hlm.324–329 | Terbit: [Bab 14.1 A](ch14-01a-irrational-transcendental.md) |
| CII14.03 | Algebraic vs transcendental, elementary e irrational, Hermite integral scheme and factorial | pendalaman | R4 Ch21 hlm.442–451 | Terbit: [Bab 14.1 A](ch14-01a-irrational-transcendental.md) |
| CII14.04 | Detailed e transcendence proof prime choice, divisibility and shifted integral control | pendalaman | R4 Ch21 hlm.442–451 | Terbit: [Bab 14.1 A](ch14-01a-irrational-transcendental.md) |
| CII14.05 | Countability integers/rationals/algebraic, Cantor diagonal decimal, uncountable reals | pendalaman | R4 Ch21 hlm.442–451 | Terbit: [Bab 14.1 B](ch14-01b-countability-heuristic.md) |
| CII14.06 | Liouville lower bound and explicit transcendental factorial decimal, proof | pendalaman | R4 Ch21 hlm.442–451 | Terbit: [Bab 14.1 B](ch14-01b-countability-heuristic.md) |
| CII14.07 | Monotone discontinuities countable and convex derivative except countably, local extrema exercise families | pendalaman | R4 Ch21 hlm.442–451 | Terbit: [Bab 14.1 B](ch14-01b-countability-heuristic.md) |
| CII14.08 | Legendre valuation log(n!), PNT heuristic, asymptotic derivative invalid and proof-vs-heuristic | pendalaman | R7 VIII Supplement §4 hlm.482–486 | Terbit: [Bab 14.1 B](ch14-01b-countability-heuristic.md) |
| CII14.09 | Asesmen irrationality, transcendence, countability and heuristic boundaries | asesmen | R4 Ch16,21 hlm.324–329,442–451; R7 VIII Supplement §4 hlm.482–486 | Terbit: [Bab 14.1 C](ch14-01c-mastery.md) |

### CII15 — Lapangan dan konstruksi bilangan real

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII15.01 | Field axioms and characteristic, finite fields F2/F3/GF4 versus Z/4, ordered field limitations | pendalaman | R4 Ch28 hlm.581–587; LA11 field prasyarat | Terbit: [Bab 15.1 A](ch15-01a-fields-extensions.md) |
| CII15.02 | Adjoining nonsquare root F(√a), inverse norms, char2 root caveat, quaternion division ring noncommutative | pendalaman | R4 Ch28 hlm.581–587 | Terbit: [Bab 15.1 A](ch15-01a-fields-extensions.md) |
| CII15.03 | Dedekind cut four properties, Q embedding, sqrt2 cut, total order and supremum union | pendalaman | R4 Ch29 hlm.588–600 | Terbit: [Bab 15.1 B](ch15-01b-dedekind-cuts.md) |
| CII15.04 | Cut addition/negative and additive crossing-grid proof, order preservation | pendalaman | R4 Ch29 hlm.588–600 | Terbit: [Bab 15.1 B](ch15-01b-dedekind-cuts.md) |
| CII15.05 | Positive multiplication cut and signed extension, inverse, distributive proof and mixed sign caveats | pendalaman | R4 Ch29 hlm.588–600 | Terbit: [Bab 15.1 B](ch15-01b-dedekind-cuts.md) |
| CII15.06 | Cauchy completion quotient, well-defined operations/inverse, positivity and completeness via diagonal | pendalaman | R4 Ch29 hlm.588–600 | Terbit: [Bab 15.1 C](ch15-01c-cauchy-uniqueness.md) |
| CII15.07 | Decimal construction not eventually nine, lex order, approaching/truncation and field operations | pendalaman | R4 Ch29 hlm.588–600 | Terbit: [Bab 15.1 C](ch15-01c-cauchy-uniqueness.md) |
| CII15.08 | Ordered field isomorphism existence uniqueness via Q dense, complete→Archimedean, rational bounds, structural invariance | pendalaman | R4 Ch30 hlm.601–606 | Terbit: [Bab 15.1 C](ch15-01c-cauchy-uniqueness.md) |
| CII15.09 | Asesmen field, construction/completeness and uniqueness proof | asesmen | R4 Ch28–30 hlm.581–606 | Terbit: [Bab 15.1 D](ch15-01d-mastery.md) |

### CII16 — Kalkulus multivariabel: turunan, Hessian dan fungsi invers

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII16.01 | R^n domains, Cartesian/cylindrical/spherical coordinate chart and singular axes; graph, level set, partial slice | pendalaman | R6 Ch14 hlm.307–323; R5b §7.2 hlm.263–268; R3 XVI hlm.184–190 | Terbit: [Bab 16.1 A](ch16-01a-multivariable-derivative.md) |
| CII16.02 | Limit in several variables, paths vs all directions, continuity and counterexamples to partials imply differentiable | pendalaman | R6 Ch14 hlm.319–323; R5b §7.2 hlm.263–268; pengayaan rigorous | Terbit: [Bab 16.1 A](ch16-01a-multivariable-derivative.md) |
| CII16.03 | Total derivative as linear map, Jacobian matrix, o(||h||), C¹ sufficient, partial vs total differential | pendalaman | R5b §7.2 hlm.263–268; R3 XVI hlm.184–190 | Terbit: [Bab 16.1 A](ch16-01a-multivariable-derivative.md) |
| CII16.04 | Gradient, directional derivative, tangent plane and radial examples (∇r, Δr off origin) | pendalaman | R3 XVI hlm.184–190; R5b §§7.1–7.3 hlm.254–276 | Terbit: [Bab 16.1 A](ch16-01a-multivariable-derivative.md) |
| CII16.05 | Chain rule multivariable matrix proof, composite variable dependence and implicit relations | pendalaman | R5b §7.2 hlm.263–268; R3 XVI hlm.184–190 | Terbit: [Bab 16.1 A](ch16-01a-multivariable-derivative.md) |
| CII16.06 | Mixed partial equality under C², nonexample under missing regularity | pendalaman | R3 XVI hlm.184–190; R5b §7.1 hlm.254–263 | Terbit: [Bab 16.1 A](ch16-01a-multivariable-derivative.md) |
| CII16.07 | Inverse function theorem C¹ and nonsingular Jacobian, local vs global, proof via contraction or bounds | pendalaman | R5b §7.2 hlm.263–268 | Terbit: [Bab 16.1 B](ch16-01b-ift-hessian-optimization.md) |
| CII16.08 | Implicit function theorem/regular level set and parameter graph, Jacobian rank | pendalaman | R5b §7.2,7.3 hlm.263–276; pengayaan from IFT | Terbit: [Bab 16.1 B](ch16-01b-ift-hessian-optimization.md) |
| CII16.09 | Multivariate Taylor through line restriction, Hessian symmetry, little-o of norm² | pendalaman | R5b §7.1 hlm.254–263 | Terbit: [Bab 16.1 B](ch16-01b-ift-hessian-optimization.md) |
| CII16.10 | Second derivative test SPD/ND/indefinite, semidefinite inconclusive and local/global counterexample | pendalaman | R5b §7.1 hlm.254–263; R3 XII,XVI hlm.132–138,184–190 | Terbit: [Bab 16.1 B](ch16-01b-ift-hessian-optimization.md) |
| CII16.11 | Constrained optimization elimination, Lagrange multiplier regular hypersurface, boundary and compactness | pendalaman | R3 XVI hlm.184–190; R5b §7.1 hlm.254–263; pengayaan Lagrange | Terbit: [Bab 16.1 B](ch16-01b-ift-hessian-optimization.md) |
| CII16.12 | Asesmen partial/total, Jacobian/IFT, chain, Taylor and optimization | asesmen | R6 Ch14 hlm.307–323; R3 XVI hlm.184–190; R5b §§7.1–7.2 hlm.254–268 | Terbit: [Bab 16.1 C](ch16-01c-mastery.md) |

### CII17 — Integral berganda dan perubahan koordinat

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII17.01 | Double integral via partition/Riemann sums on rectangle, signed volume and Fubini continuous proof | pendalaman | R6 Ch14 hlm.323–326; R5b §7.2 hlm.263–268 | Terbit: [Bab 17.1 A](ch17-01a-multiple-integrals.md) |
| CII17.02 | Iterated integrals variable limits/Type I-II regions and changing order, piecewise | pendalaman | R6 Ch14 hlm.323–326; R5b §7.2 hlm.263–268 | Terbit: [Bab 17.1 A](ch17-01a-multiple-integrals.md) |
| CII17.03 | Triple integrals, region slicing and order/solid volume, cross sections earlier | pendalaman | R6 Ch14 hlm.323–326; R5b §7.2 hlm.263–268 | Terbit: [Bab 17.1 A](ch17-01a-multiple-integrals.md) |
| CII17.04 | Jacobian change variables theorem rationale via linear approximation/volume, |det| and orientation | pendalaman | R5b §7.2 hlm.263–268 | Terbit: [Bab 17.1 A](ch17-01a-multiple-integrals.md) |
| CII17.05 | Polar integration r dr dθ, sector/range, multiple coverage and radial integrals | pendalaman | R5b §7.2 hlm.263–268; R6 Ch14 hlm.314–326 | Terbit: [Bab 17.1 A](ch17-01a-multiple-integrals.md) |
| CII17.06 | Cylindrical and spherical Jacobians with ρ,φ bounds and singularities | pendalaman | R5b §7.2 hlm.263–268; R6 Ch14 hlm.314–326 | Terbit: [Bab 17.1 B](ch17-01b-change-variables-gaussian.md) |
| CII17.07 | Linear ellipsoid/cylinder/parallelogram transforms, density and normalization | pendalaman | R5b §7.2 hlm.263–268 | Terbit: [Bab 17.1 B](ch17-01b-change-variables-gaussian.md) |
| CII17.08 | Improper multiple integral positive and exhaustion, Gaussian integral via polar and gamma half | pendalaman | R4 Ch19 hlm.388–398; R5b §7.2 hlm.263–268 | Terbit: [Bab 17.1 B](ch17-01b-change-variables-gaussian.md) |
| CII17.09 | Volume intersection cylinders, weighted mass/centroid and region splitting | pendalaman | R4 Ch19 Appendix hlm.402–408; R6 Ch10,14 hlm.219–240,323–326 | Terbit: [Bab 17.1 B](ch17-01b-change-variables-gaussian.md) |
| CII17.10 | Asesmen double/triple, Jacobian, region/density and Gaussian | asesmen | R6 Ch14 hlm.323–326; R5b §7.2 hlm.263–268; R4 Ch19 hlm.388–408 | Terbit: [Bab 17.1 C](ch17-01c-mastery.md) |

### CII18 — Permukaan, metric, integral permukaan dan kelengkungan

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII18.01 | Regular parametrized surface chart rank2, tangent plane cross product, orientation and chart transitions | pendalaman | R5b §7.3 hlm.268–276 | Terbit: [Bab 18.1 A](ch18-01a-surface-metric.md) |
| CII18.02 | Coordinate examples sphere/torus/revolution/helicoid/Mercator, seam/pole & nonunique coordinates | pendalaman | R5b §7.3 hlm.268–276 | Terbit: [Bab 18.1 A](ch18-01a-surface-metric.md) |
| CII18.03 | First fundamental form Gram metric E,F,G, positive definiteness, curve length on surface | pendalaman | R5b §7.4 hlm.276–284; LA08/13 prasyarat | Terbit: [Bab 18.1 A](ch18-01a-surface-metric.md) |
| CII18.04 | Angles and orthogonal coordinate iff F=0, conformal factor and Mercator/loxodrome caveats | pendalaman | R5b §7.4 hlm.276–284 | Terbit: [Bab 18.1 A](ch18-01a-surface-metric.md) |
| CII18.05 | Surface area element sqrt(EG−F²), local parallelogram limit, injectivity/multiplicity and surface scalar integrals | pendalaman | R5b §7.4 hlm.276–284 | Terbit: [Bab 18.1 A](ch18-01a-surface-metric.md) |
| CII18.06 | Second fundamental form L,M,N, normal displacement through second jet and oriented normal | pendalaman | R5b §7.5 hlm.284–291 | Terbit: [Bab 18.1 B](ch18-01b-normal-curvature.md) |
| CII18.07 | Normal curvature II/I and path independence given tangent direction, graph/revolution examples | pendalaman | R5b §7.5 hlm.284–291 | Terbit: [Bab 18.1 B](ch18-01b-normal-curvature.md) |
| CII18.08 | Principal curvatures/directions generalized symmetric eigenproblem relative I-metric; sign and repetition | pendalaman | R5b §§7.5–7.6 hlm.284–296; LA10/13 prasyarat | Terbit: [Bab 18.1 B](ch18-01b-normal-curvature.md) |
| CII18.09 | Euler formula normal curvature and true orthogonality of directions, sphere/cylinder/plane | pendalaman | R5b §7.6 hlm.291–296 | Terbit: [Bab 18.1 B](ch18-01b-normal-curvature.md) |
| CII18.10 | Gaussian curvature determinant ratio, elliptic/hyperbolic/parabolic/flat/umbilic, orientation invariance | pendalaman | R5b §7.6 hlm.291–296 | Terbit: [Bab 18.1 B](ch18-01b-normal-curvature.md) |
| CII18.11 | Local graph quadratic model via IFT and physical tangent coordinates, torus sign/degenerate cases | pendalaman | R5b §7.6 hlm.291–296 | Terbit: [Bab 18.1 B](ch18-01b-normal-curvature.md) |
| CII18.12 | Asesmen regular surface, metric, area, second form and curvature | asesmen | R5b §§7.3–7.6 hlm.268–296 | Terbit: [Bab 18.1 C](ch18-01c-mastery.md) |

### CII19 — Bilangan kompleks lanjutan dan fungsi kompleks

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII19.01 | Complex field construction, Cardano depressed cubic branch pairing and zero/repeated cases | pendalaman | R4 Ch25 hlm.526–540; PC10 prasyarat | Terbit: [Bab 19.1 A](ch19-01a-complex-roots-branches.md) |
| CII19.02 | Nth roots and primitive roots unity, conjugation/real factors, complex plane loci and half-plane | pendalaman | R4 Ch25 hlm.526–540; PC10 prasyarat | Terbit: [Bab 19.1 A](ch19-01a-complex-roots-branches.md) |
| CII19.03 | Complex limit and continuity componentwise/all paths, topology compact rectangle and extreme modulus | pendalaman | R4 Ch26 hlm.541–554 | Terbit: [Bab 19.1 A](ch19-01a-complex-roots-branches.md) |
| CII19.04 | Argument/root branches and no global continuous root even on circle, algebraic vs continuous choice | pendalaman | R4 Ch26 hlm.541–554 | Terbit: [Bab 19.1 A](ch19-01a-complex-roots-branches.md) |
| CII19.05 | Fundamental theorem algebra minimum modulus proof via coercivity and leading local term direction | pendalaman | R4 Ch26 hlm.541–554 | Terbit: [Bab 19.1 B](ch19-01b-fta-complex-derivative.md) |
| CII19.06 | Real factorization and nonnegative polynomial sum of squares, Gauss–Lucas convex hull proof | pendalaman | R4 Ch26 hlm.541–554 | Terbit: [Bab 19.1 B](ch19-01b-fta-complex-derivative.md) |
| CII19.07 | Complex derivative, conjugate non-differentiable, Cauchy–Riemann necessary and sufficient under real differentiability | pendalaman | R4 Ch26 hlm.541–554 | Terbit: [Bab 19.1 B](ch19-01b-fta-complex-derivative.md) |
| CII19.08 | Derivative zero on connected domain constant, power/rational derivative and modulus counterexamples | pendalaman | R4 Ch26 hlm.541–554 | Terbit: [Bab 19.1 B](ch19-01b-fta-complex-derivative.md) |
| CII19.09 | Asesmen complex algebra, branches, FTA and derivative | asesmen | R4 Ch25–26 hlm.526–554 | Terbit: [Bab 19.1 C](ch19-01c-mastery.md) |

### CII20 — Deret kompleks, fungsi elementer dan asimtotik

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII20.01 | Complex sequences/series Cauchy, absolute comparison and componentwise convergence/rearrangement | pendalaman | R4 Ch27 hlm.555–560,567–571 | Terbit: [Bab 20.1 A](ch20-01a-complex-power-series.md) |
| CII20.02 | Power disks radius limsup proof/0/∞ and boundary cases, sparse coefficient ratio cautions | pendalaman | R4 Ch27 hlm.557–560,568–569 | Terbit: [Bab 20.1 A](ch20-01a-complex-power-series.md) |
| CII20.03 | Complex series derivative direct tail estimate, same radius, all derivatives and coefficient uniqueness, recenter radius bound | pendalaman | R4 Ch27 hlm.560–567 | Terbit: [Bab 20.1 A](ch20-01a-complex-power-series.md) |
| CII20.04 | Complex product/reciprocal/composition, analytic identity and singularity, holomorphic→analytic flagged theorem beyond proof scope | pendalaman | R4 Ch27 hlm.560–567 | Terbit: [Bab 20.1 A](ch20-01a-complex-power-series.md) |
| CII20.05 | Entire exp/sin/cos by series, addition formulas, imaginary-axis growth, Euler and range | pendalaman | R4 Ch27 hlm.563–571; R7 VIII Supplement §3 hlm.472–482 | Terbit: [Bab 20.1 A](ch20-01a-complex-power-series.md) |
| CII20.06 | Complex log and branch multivalued powers, rational/irrational exponents and exponent law failures | pendalaman | R4 Ch27 hlm.563–571 | Terbit: [Bab 20.1 B](ch20-01b-complex-log-bernoulli.md) |
| CII20.07 | Generating functions Fibonacci, trig finite sums/resonance, series composition/division examples | pendalaman | R4 Ch27 problems hlm.570–572 | Terbit: [Bab 20.1 B](ch20-01b-complex-log-bernoulli.md) |
| CII20.08 | Bernoulli numbers z/(e^z−1), parity/recurrence, cot/tan series and polynomial finite differences/Faulhaber | pendalaman | R4 Ch27 hlm.572–575 | Terbit: [Bab 20.1 B](ch20-01b-complex-log-bernoulli.md) |
| CII20.09 | Bernoulli polynomials, Euler–Maclaurin remainder via integral, periodic extension, not universal series convergence | pendalaman | R4 Ch27 hlm.575–578 | Terbit: [Bab 20.1 B](ch20-01b-complex-log-bernoulli.md) |
| CII20.10 | Stirling strong formula and Wallis normalization/remainder, relative asymptotic vs convergent expansion | pendalaman | R4 Ch27 hlm.575–578; R7 VIII Supplement §2–3 hlm.469–482 | Terbit: [Bab 20.1 B](ch20-01b-complex-log-bernoulli.md) |
| CII20.11 | Asesmen complex series, branches, generating functions and asymptotic | asesmen | R4 Ch27 hlm.555–578; R7 VIII Supplement §2–3 hlm.469–482 | Terbit: [Bab 20.1 C](ch20-01c-mastery.md) |

### CII21 — Persamaan diferensial skalar dan pengantar PDE

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII21.01 | ODE/PDE classification, order vs degree, linear/nonlinear and solution family/domain/IVP verification | pendalaman | R6 Ch15 hlm.327–340; R3 XXI hlm.235–248 | Terbit: [Bab 21.1 A](ch21-01a-scalar-first-order.md) |
| CII21.02 | Separable vs autonomous, equilibria lost by division, implicit integrals/log abs and branch intervals | pendalaman | R6 Ch15 hlm.333–336; R3 XXI hlm.235–248 | Terbit: [Bab 21.1 A](ch21-01a-scalar-first-order.md) |
| CII21.03 | First-order linear integrating factor derive, variable coefficients and isolated singularities, uniqueness interval | pendalaman | R6 Ch15 hlm.336–339; R3 XXI hlm.235–248 | Terbit: [Bab 21.1 A](ch21-01a-scalar-first-order.md) |
| CII21.04 | Constant forcing equilibrium/transient and asymptotic only with sign condition, initial conditions | pendalaman | R3 XXI hlm.235–248; R6 Ch15 hlm.333–339 | Terbit: [Bab 21.1 A](ch21-01a-scalar-first-order.md) |
| CII21.05 | Sinusoidal forcing via cyclic parts, phase and transient, resonance/zero parameter distinctions | pendalaman | R3 XXI hlm.239–242 | Terbit: [Bab 21.1 A](ch21-01a-scalar-first-order.md) |
| CII21.06 | Exact differential Mdx+Ndy=0, mixed partial condition and rectangle/simply connected, potential | pendalaman | R3 XXI hlm.242–243; R3 XVI hlm.184–190 | Terbit: [Bab 21.1 B](ch21-01b-exact-second-order-wave.md) |
| CII21.07 | Integrating factor μ(x) or μ(y) condition and singular domains | pendalaman | R3 XXI hlm.242–243 | Terbit: [Bab 21.1 B](ch21-01b-exact-second-order-wave.md) |
| CII21.08 | Second order constant linear homogeneous, characteristic distinct/repeated/complex roots and IVP | pendalaman | R3 XXI hlm.244–246; R6 Ch15 hlm.327–340 | Terbit: [Bab 21.1 B](ch21-01b-exact-second-order-wave.md) |
| CII21.09 | Harmonic/exp/hyperbolic solutions, conserved energy sign/turning points and damped discriminant | pendalaman | R3 XXI hlm.244–246 | Terbit: [Bab 21.1 B](ch21-01b-exact-second-order-wave.md) |
| CII21.10 | Wave PDE d'Alembert characteristics ξ,η, chain proof, domain and initial data; classify not all PDE theory | pendalaman | R3 XVI,XXI hlm.184–190,246–248 | Terbit: [Bab 21.1 B](ch21-01b-exact-second-order-wave.md) |
| CII21.11 | Asesmen scalar ODE, exactness, forcing, second order and wave | asesmen | R6 Ch15 hlm.327–340; R3 XVI,XXI hlm.184–190,235–248 | Terbit: [Bab 21.1 C](ch21-01c-mastery.md) |

### CII22 — Sistem diferensial linear homogen dan matrix exponential

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII22.01 | x′=Ax over real vectors, superposition, solution basis, initial value and independence constant | pendalaman | R5b §6.1 hlm.192–201 | Terbit: [Bab 22.1 A](ch22-01a-homogeneous-modes.md) |
| CII22.02 | Real distinct/repeated semisimple eigenmodes, symmetric and defective rank2, preimage family | pendalaman | R5b §6.1 hlm.192–201 | Terbit: [Bab 22.1 A](ch22-01a-homogeneous-modes.md) |
| CII22.03 | Complex realification Re/Im entire conjugate pair, sinusoidal/spiral/trace-det 2D stability | pendalaman | R5b §6.2 hlm.201–206 | Terbit: [Bab 22.1 A](ch22-01a-homogeneous-modes.md) |
| CII22.04 | Bounded ±∞ iff Re spectrum zero semisimple, skew 3D periodic, incommensurate frequencies and zero matrix | pendalaman | R5b §6.2 hlm.201–206 | Terbit: [Bab 22.1 A](ch22-01a-homogeneous-modes.md) |
| CII22.05 | Matrix exponential power series convergence absolute/compact-uniform and Frobenius I-term correction, termwise derivative | pendalaman | R5b §6.3 hlm.207–213; R4 Ch24 hlm.499–525 | Terbit: [Bab 22.1 B](ch22-01b-matrix-exponential.md) |
| CII22.06 | Matrix exponential semigroup/inverse/commuting via Cauchy product; noncommuting counterexample | pendalaman | R5b §6.3 hlm.207–213 | Terbit: [Bab 22.1 B](ch22-01b-matrix-exponential.md) |
| CII22.07 | Spectrum/determinant trace via Jordan, symmetric SPD, skew orthogonal, matrix sin and transpose | pendalaman | R5b §6.3 hlm.207–213 | Terbit: [Bab 22.1 B](ch22-01b-matrix-exponential.md) |
| CII22.08 | Jordan exponential general chains, realification, asymptotic decays vs discrete criterion, rank3/4 cases | pendalaman | R5b §6.4 hlm.214–228; LA12 prasyarat | Terbit: [Bab 22.1 B](ch22-01b-matrix-exponential.md) |
| CII22.09 | Global IVP x=e^{A(t−t0)}x0 and uniqueness via inverse derivative product | pendalaman | R5b §§6.3–6.4 hlm.207–228 | Terbit: [Bab 22.1 A](ch22-01a-homogeneous-modes.md) |
| CII22.10 | Fundamental matrix normalized/arbitrary, propagator X(t)X(s)^−1, continuous-coefficient bridge and skew pairing | pendalaman | R5b §6.4 hlm.223–228 | Terbit: [Bab 22.1 A](ch22-01a-homogeneous-modes.md) |
| CII22.11 | Asesmen linear systems, series exp, Jordan and continuous stability | asesmen | R5b §§6.1–6.4 hlm.192–228 | Terbit: [Bab 22.1 C](ch22-01c-mastery.md) |

### CII23 — Sistem berubah koefisien, periodik dan Hamiltonian

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII23.01 | Linear continuous A(t),f(t) on intervals, existence/uniqueness via Picard/integral factorial majorant | pendalaman | R5b §6.5 hlm.228–233; pengayaan rigorous | Terbit: [Bab 23.1 A](ch23-01a-nonhomogeneous-adjoint.md) |
| CII23.02 | Nonhomogeneous solution difference plus kernel, undetermined coefficients polynomial/exp/sine and resonance | pendalaman | R5b §6.5 hlm.228–233,240–242 | Terbit: [Bab 23.1 A](ch23-01a-nonhomogeneous-adjoint.md) |
| CII23.03 | Variation of parameters/Duhamel derivation, propagator and verification initial values | pendalaman | R5b §6.5 hlm.228–233 | Terbit: [Bab 23.1 A](ch23-01a-nonhomogeneous-adjoint.md) |
| CII23.04 | Wronskian Liouville via multilinearity without circular invertibility, trace/determinant | pendalaman | R5b §6.5 hlm.241–242 | Terbit: [Bab 23.1 A](ch23-01a-nonhomogeneous-adjoint.md) |
| CII23.05 | Adjoint z′=−Aᵀz, inverse transpose fundamental, conserved pairing | pendalaman | R5b §6.5 hlm.242–243 | Terbit: [Bab 23.1 A](ch23-01a-nonhomogeneous-adjoint.md) |
| CII23.06 | Periodic coeff/forcing, monodromy, phase similarity and affine fixed point | pendalaman | R5b §6.5 hlm.233–236 | Terbit: [Bab 23.1 B](ch23-01b-periodic-floquet.md) |
| CII23.07 | Periodic Fredholm condition via adjoint integrals, singular cases and Massera restricted | pendalaman | R5b §6.5 hlm.233–236 | Terbit: [Bab 23.1 B](ch23-01b-periodic-floquet.md) |
| CII23.08 | Floquet multiplier stability, semisimple unit circle and compact interpolation; factorization via complex matrix log as enrichment | pendalaman | R5b §6.5 hlm.233–236; LA12 recurrence prasyarat | Terbit: [Bab 23.1 B](ch23-01b-periodic-floquet.md) |
| CII23.09 | Hamiltonian Newton potential, canonical q,p, energy ∂tH, autonomous only | pendalaman | R5b §6.5 hlm.237–240 | Terbit: [Bab 23.1 C](ch23-01c-hamiltonian.md) |
| CII23.10 | Linear Hamiltonian JS, symplectic invariant XᵀJX=J, trace zero and determinant one | pendalaman | R5b §6.5 hlm.237–240,243 | Terbit: [Bab 23.1 C](ch23-01c-hamiltonian.md) |
| CII23.11 | Symplectic reciprocal/conjugate spectrum and multiplicity, bounded/unstable modes, energy caveat | pendalaman | R5b §6.5 hlm.237–240,243 | Terbit: [Bab 23.1 C](ch23-01c-hamiltonian.md) |
| CII23.12 | Asesmen nonhomogeneous, periodic/Fredholm/Floquet and Hamiltonian | asesmen | R5b §6.5 hlm.228–243 | Terbit: [Bab 23.1 D](ch23-01d-mastery.md) |

### CII24 — Sintesis Calculus II dan gerbang akhir

| ID | Sasaran | Tingkat | Sumber cetak | Status |
|---|---|---|---|---|
| CII24.01 | Sintesis pemilihan teknik integral, aplikasi geometri, improper dan galat with explicit hypotheses | pendalaman | R6 Ch1–10 hlm.11–240; R4 Ch19 hlm.363–408; R3 XX–XXIII hlm.227–275 | Terbit: [Bab 24.1 A](ch24-01a-synthesis.md) |
| CII24.02 | Sintesis sequence/series/Taylor, analytic vs formal, multivariable/complex/ODE cross-links and proof boundaries | pendalaman | R6 Ch11–17 hlm.243–352; R4 Ch20–30 hlm.411–606; R5b Ch6–7 hlm.192–296; R7 VIII Supplement hlm.462–486 | Terbit: [Bab 24.1 A](ch24-01a-synthesis.md) |
| CII24.03 | Masalah rekreasional pursuit/regular polygon spiral, laju dan minimal path, Zeno dan time-reversal ambiguity (matematika tanpa komputasi) | pendalaman | R3 Appendix hlm.296–304; R5b §7.4 hlm.276–284 | Terbit: [Bab 24.1 B](ch24-01b-recreational-limits.md) |
| CII24.04 | Recreational limit/series paradox, stair-step arc vs uniform limit, fractal area/perimeter, attached cubes dan correction tetrahedron | pendalaman | R3 Appendix hlm.304–308; R4 Ch24 hlm.499–525 | Terbit: [Bab 24.1 B](ch24-01b-recreational-limits.md) |
| CII24.05 | Recreational extremum casebook, reflection/AM–GM/Heron/minimal route, constrained domain, isoperimetric as stated theorem and historic questions | pendalaman | R3 Appendix hlm.308–317; R3 XI,XVI hlm.116–131,184–190 | Terbit: [Bab 24.1 C](ch24-01c-recreational-extrema.md) |
| CII24.06 | Recreational cylinder intersection/Cavalieri/cork, centroid, rolling cycloid/hypocycloid, area and geometric alternatives | pendalaman | R3 Appendix hlm.315–325; R4 Ch19 Appendix hlm.402–408 | Terbit: [Bab 24.1 C](ch24-01c-recreational-extrema.md) |
| CII24.07 | Audit hipotesis, koreksi sumber dan remedi lintas bab; readiness vs mastery, review earlier domains | pendalaman | R6 Ch1–17 hlm.11–352; R4 Ch16–17,19–30 hlm.324–338,363–606; R3/R5b/R7 analisis lanjut | Terbit: [Bab 24.1 D](ch24-01d-validity-audit.md) |
| CII24.08 | Evaluasi akhir seluruh Calculus II dengan derivation, applications, counterexamples and solutions | asesmen | R6 Ch1–17 hlm.11–352; R4 Ch16–17,19–30 hlm.324–338,363–606; R3/R5b/R7 scopes actual | Terbit: [Bab 24.1 E](ch24-01e-final-mastery.md) |


## Gerbang akhir

Seluruh 245 unit memiliki bukti dengan heading kanonik. `python tools/check_calculus_2.py --require-complete` diwajibkan pada CI bersama keempat domain lain. [Audit hipotesis dan remedi](ch24-01d-validity-audit.md) serta [evaluasi akhir 96+4](ch24-01e-final-mastery.md) melengkapi pemeriksaan. Seluruh lima domain: 942/942 entri/unit sesuai penyebut masing-masing. Komputasi tetap ditunda. Bukti build dan deployment melekat pada workflow commit final.
