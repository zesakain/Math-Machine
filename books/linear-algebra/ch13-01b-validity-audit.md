# Bab 13.1 B — Audit teorema dan batas penggunaan

Selesainya satu rangkaian materi tidak berarti seluruh teorema dapat dipakai tanpa syarat. Bab penutup ini membuat daftar pertanyaan yang harus Anda ajukan sebelum menggunakan hasil linear algebra.

Apakah matriks persegi? Apakah field real atau kompleks? Apakah basis ortonormal? Apakah vektor tidak nol? Apakah matriks simetris atau definit positif? Apakah dinamika yang ditanyakan diskret atau kontinu?

Anda tidak perlu hafal semua jawaban saat pertama membaca. Gunakan audit ini sebagai jalan kembali ke bukti asli. Semua rujukan internal mengarah pada materi yang telah dipelajari, bukan definisi baru tanpa penjelasan.

## 1. Dari persamaan ke struktur: LA01–LA03

### Uji 1 — Operasi baris tidak selalu menjaga ruang kolom

Operasi baris elementer mempertahankan himpunan solusi dari sistem yang seluruh augmented matrix-nya ditransformasikan bersama. Untuk $A\in\mathbb R^{m\times n}$ dan $E$ invertibel,

```math
Ax=b\quad\Longleftrightarrow\quad EAx=Eb.
```

Tetapi ruang kolom $EA$ adalah $E(C(A))$, tidak harus sama dengan $C(A)$. Pilih kolom $A=(1,0)^T$ dan $E$ yang menukar dua baris; garis asal berubah dari sumbu pertama ke sumbu kedua.

**Remediasi:** LA01 bagian A–B, LA04 bagian B. Jangan mencari basis ruang kolom dengan mengambil pivot columns dari RREF sebagai vektor asli; gunakan indeks pivot RREF untuk memilih kolom matriks asli.

### Uji 2 — Matriks persegi dan rectangular

Jika $A$ berukuran $m\times n$, persamaan $Ax=b$ memetakan $\mathbb R^n$ ke $\mathbb R^m$. Kernel berada di domain, citra di codomain. Untuk matriks persegi, beberapa kondisi ekuivalen: invertibel, kernel nol, rank $n$, determinan tidak nol, semua ruas kanan mempunyai solusi unik.

Untuk matriks rectangular, injectivity dan surjectivity tidak ekuivalen. Matriks

```math
A=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}
```

injective tetapi tidak onto $\mathbb R^3$. $A^TA=I_2$ meski $AA^T\ne I_3$. Matriks ini tidak mempunyai invers dua sisi. Ia memiliki invers kiri, salah satunya $A^T$.

**Remediasi:** LA02 bagian A–B; LA04 bagian A–B. Tulis ukuran sebelum mengalikan.

### Uji 3 — LU tanpa pivot dan LDU/LDL

Eliminasi tanpa pertukaran baris menghasilkan $A=LU$ bila pivot yang diperlukan taknol. Matriks $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ invertibel tetapi tidak mempunyai faktorisasi $A=LU$ dengan $L$ segitiga bawah diagonal satu dan $U$ segitiga atas. Pada baris pertama $u_{11}=0,u_{12}=1$, maka entri kiri bawah hasil $LU$ selalu nol, bertentangan dengan satu.

Pertukaran baris memungkinkan $PA=LU$. Ketika menukar di tahap berikutnya, multiplier lama perlu ikut ditukar pada bagian kolom $L$ yang sudah dibangun. Untuk matriks simetris definit positif, faktorisasi $LDL^T$ dengan diagonal $D$ positif tersedia tanpa pivot nol; simetri saja tidak menjamin ini.

**Remediasi:** LA03 dan LA10 bagian B. Jangan membawa syarat SPD ke sembarang matriks simetris.

## 2. Basis dan determinan: LA04–LA05

### Uji 4 — Rank, dimensi dan pemilihan basis

Ruang vektor dapat memiliki banyak basis. Dimensinya invariant, bukan isi basisnya. Jika $v_1,v_2,v_3$ dependent, setidaknya satu dapat ditulis dari yang lain; tidak berarti setiap anggota redundant. Misalnya $(e_1,e_1,e_2)$ dependent, tapi menghapus $e_2$ menghilangkan arah kedua.

Teorema rank-nullity untuk $T:V\to W$, dengan $V$ berdimensi berhingga, ialah

```math
\dim V=\dim\ker T+\dim\operatorname{im}T.
```

Tidak perlu mengasumsikan $T$ invertibel. Pada subruang $U\subseteq V$, restriction dapat mempunyai kernel lebih kecil; gunakan rumus untuk domain $U$, bukan seluruh $V$.

### Uji 5 — Determinan blok

Rumus determinan untuk matriks blok segitiga berlaku tanpa syarat bahwa blok diagonal invertibel. Untuk matriks empat blok umum, tidak sah mengganti determinan dengan $\det(AD-BC)$ tanpa kondisi tambahan yang benar. Contoh $2\times2$ blok aktual yang sudah dibahas pada LA05 menunjukkan kegagalan bahkan ketika beberapa blok commute.

Jika $A$ blok persegi invertibel dan ukuran sesuai, identitas Schur yang aman adalah

```math
\det\begin{pmatrix}A&B\\C&D\end{pmatrix}
=\det A\cdot\det(D-CA^{-1}B).
```

Pembuktiannya melalui eliminasi blok, sehingga jelas hipotesis yang digunakan. Jika $A$ singular jangan memasukkan $A^{-1}$; cari pivot blok lain, atau metode determinan yang tidak membutuhkan inverse tersebut.

### Uji 6 — Adjugat dan orientasi

Identitas $A\operatorname{adj}A=\det(A)I$ berlaku pada matriks persegi, termasuk singular. Namun rumus invers $\operatorname{adj}A/\det A$ hanya untuk determinan nonnol. Untuk matriks ukuran satu, adjugat matriks $[a]$ adalah $[1]$ dengan konvensi determinan kosong satu.

Dalam geometri real, volume paralelotope adalah nilai absolut determinan; tanda determinan membawa orientasi. Volume nol berarti vektor tepi dependent. Mengambil akar atau nilai absolut tidak boleh menghapus informasi orientasi tanpa menyadari tujuan.

**Remediasi:** LA04–LA05, LA08 Gram volume.

## 3. Transformasi, eigen dan ortogonalitas: LA06–LA09

### Uji 7 — Keserupaan tidak sama dengan kongruensi

Matriks representasi pemetaan antara basis domain $P$ dan basis codomain $Q$ ialah $Q^{-1}AP$. Jika basis keduanya sama dan ukuran persegi, hasil $P^{-1}AP$ adalah keserupaan. Jika codomain tetap standar, hasil hanya $AP$. Jangan mengganti $AP$ dengan similarity dalam setiap perubahan basis.

Bentuk kuadratik $x^TAx$ berubah menjadi $y^TP^TAPy$ ketika $x=Py$. Ini kongruensi, bukan keserupaan. Determinan pada kongruensi berubah dengan faktor $\det(P)^2$. Pada keserupaan determinan tetap.

### Uji 8 — Nilai eigen berulang dan basis

Matriks dengan $n$ nilai eigen berbeda pada field yang digunakan memiliki basis eigen. Jika nilai berulang, diagonalizability perlu diperiksa. Matriks $I_2$ dan $J_2(1)$ sama-sama hanya memiliki nilai eigen satu dengan multiplicity aljabar dua. Yang pertama mempunyai eigenspace dua dimensi, yang kedua satu dimensi.

Dua matriks diagonalizable di field yang sama dan commute mempunyai sebuah basis eigen bersama. Pernyataan itu bukan bahwa **seluruh** eigenvector keduanya sama. Misalnya $I$ commute dengan setiap matriks; semua vektor nonnol eigenvector $I$, tetapi belum tentu eigenvector matriks lain.

Ketika polinomial karakteristik tidak split di $\mathbb R$, sebuah basis eigen kompleks mungkin ada tanpa basis eigen real. Rotasi real dengan sudut tidak kelipatan $\pi$ adalah contoh.

### Uji 9 — Proyeksi dan hasil bagi nol

Koefisien proyeksi $\langle v,u\rangle/\langle u,u\rangle$ mensyaratkan $u\ne0$. Komponen bertanda $\langle v,u/\|u\|\rangle$ bisa negatif. Panjang proyeksi adalah nilai absolutnya. Sudut antara dua vektor melalui arccos membutuhkan kedua vektor nonnol.

Cauchy–Schwarz mencakup kasus nol. Untuk dua vektor nonnol, kesamaan berarti dependent. Gram matrix dari keluarga bebas linear definit positif; jika keluarga dependent, ia semidefinit positif singular.

### Uji 10 — Orthogonal matrices dan least squares

Jika $Q$ kolom ortonormal dan berukuran $m\times r$, maka $Q^TQ=I_r$. $QQ^T$ adalah proyektor ke ruang kolom, tidak otomatis $I_m$.

QR tereduksi dari kolom bebas linear dapat dipilih unik dengan diagonal $R$ positif. Pada rank-deficient, bentuk dan syarat keunikan itu tidak boleh dipaksakan. Gram–Schmidt perlu memastikan residu nonnol sebelum normalisasi.

Untuk least squares, solusi $(A^TA)^{-1}A^Tb$ hanya sah bila $A$ memiliki rank kolom penuh. Normal equation $A^TAx=A^Tb$ tetap mencirikan peminimum walaupun rank kurang. Dalam kasus itu prediksi $Ax$ unik, tetapi parameter bisa tidak unik. Pseudoinvers memilih peminimum norma paling kecil.

**Remediasi:** LA06–LA09. Buktikan ortogonalitas residual sebelum memilih rumus tertentu.

## 4. Spektrum, bentuk kuadratik dan fungsi: LA10–LA11

### Uji 11 — Simetri bergantung pada produk dalam

Pada basis ortonormal standar, matriks real self-adjoint berarti $A^T=A$. Pada basis tidak ortonormal dengan Gram $G$ SPD, uji yang tepat $A^TG=GA$. Karena itu tampilan entri matriks bukan seluruh informasi tentang geometri.

Teorema spektral untuk matriks real simetris memberi basis eigen ortonormal. Matriks diagonalizable sembarang dapat mempunyai basis eigen miring. Bukti teorema spektral memerlukan real eigenvalue dan invariant orthogonal complement, bukan hanya jumlah akar polinomial karakteristik.

### Uji 12 — SVD dan singular value nol

SVD berlaku bagi matriks real rectangular dan rank-deficient. Nilai singular adalah akar nonnegatif dari eigenvalue $A^TA$. Untuk $\sigma\gt 0$, membentuk $u=Av/\sigma$ sah. Untuk $\sigma=0$, $Av=0$ sehingga pembagian tidak sah. Ruang komplemen di sisi kiri perlu dilengkapi terpisah.

Jika matriks tidak persegi, tidak mempunyai definisi eigenvalue biasa dari persamaan $Ax=\lambda x$ tanpa identifikasi domain/codomain. Nilai singular tetap terdefinisi.

### Uji 13 — Definiteness dan generalized eigen

Matriks simetris definit positif berarti $x^TAx\gt 0$ untuk semua vektor nonnol. Syarat semua leading principal minors positif ekuivalen untuk simetris. Syarat semua leading principal minors taknegatif **bukan** kriteria PSD; matriks $\operatorname{diag}(0,-1)$ counterexample. Untuk PSD, seluruh principal minors diperlukan.

Pada masalah $Ax=\lambda Bx$ dengan $A$ simetris dan $B$ SPD, nilai eigen real dan terdapat basis $B$-ortonormal. $B^{-1}A$ tidak harus simetris; ia serupa dengan $B^{-1/2}AB^{-1/2}$. Jika $B$ hanya invertibel tetapi indefinite, spektrum kompleks dapat muncul.

Hasil bagi Rayleigh mensyaratkan $x\ne0$; untuk generalized quotient, denominator positif di bawah SPD. Ekstremum pada unit sphere, bukan segala vektor dalam unit ball termasuk nol.

### Uji 14 — Ruang fungsi dan normalisasi

Ruang polinomial $\mathcal P_n$ memuat derajat paling tinggi $n$ dan polinomial nol. Turunan linear tetapi penambahan konstanta tetap yang nonnol tidak linear. Antiturunan menjadi pemetaan linear tunggal setelah konstanta ditentukan melalui titik dasar, misalnya $\int_a^x p(t)dt$.

Integral $\int f g$ merupakan produk dalam pada fungsi kontinu real pada interval nondegenerate. Tanpa regularitas atau identifikasi fungsi hampir di mana-mana, integral kuadrat bisa nol pada fungsi yang tidak identik nol.

Polinomial Legendre dinormalisasi melalui $P_n(1)=1$, bukan $P_n(0)=1$, dan bukan norma satu. Rumus Rodrigues memanfaatkan akar kelipatan pada kedua batas. Jangan membuang suku batas hanya karena menginginkan hasil ortogonal.

**Remediasi:** LA10 bagian A–D dan LA11 bagian A–C.

## 5. Jordan dan dinamika: LA12

### Uji 15 — Pemilihan generalized Jordan chain

Generalized eigenspace dari $\lambda$ ialah $\ker(A-\lambda I)^k$ untuk $k$ cukup besar. Generalized eigenvector bukan eigenvector generalized symmetric problem $Ax=\lambda Bx$.

Pemilihan sembarang basis pada eigenspace tidak selalu dapat diperpanjang menjadi rantai dengan panjang yang diperlukan. Pada $J_2(0)\oplus[0]$, vektor eigen $e_3$ tidak berada dalam citra nilpotent, sehingga tidak memiliki preimage untuk menjadi bagian bawah rantai panjang dua. Pembuktian Jordan yang sah memakai kernel filtration dan compatibility antar lapisan.

Ukuran blok dapat dipulihkan dari selisih nullity $\dim\ker N^k-\dim\ker N^{k-1}$; selisih itu menghitung jumlah rantai dengan panjang paling sedikit $k$.

### Uji 16 — Kestabilan diskret dan kontinu

Untuk sistem diskret linear $x_{k+1}=Ax_k$, semua orbit menuju nol jika dan hanya jika seluruh nilai eigen berada di dalam disk satuan terbuka. Untuk semua orbit bounded, perlu $\rho(A)\le1$ dan setiap blok pada lingkaran satuan berukuran satu. Sekadar $|\lambda|\le1$ tidak cukup.

Untuk sistem kontinu konstant $x'=Ax$ yang telah dibangun lewat Jordan finite, eigenvalue dengan bagian real negatif menghasilkan faktor eksponensial yang menyusut. Bagian real nol perlu memperhatikan rantai; faktor polinomial dapat tumbuh. Jangan memakai uji disk satuan dari model diskret untuk waktu kontinu.

### Uji 17 — Positivitas Markov dan konvergensi Jacobi

Matriks Markov kolom-stokastik nonnegatif mempertahankan massa distribusi. Positivitas ketat memungkinkan kontraksi pada selisih distribusi dan konvergensi. Nonnegativitas atau irreducibility tanpa aperiodisitas tidak cukup; matriks pertukaran dua keadaan memberi orbit periodik.

Jacobi konvergen untuk setiap tebakan awal jika iteration matrix mempunyai spectral radius kurang dari satu. Diagonal dominance ketat merupakan syarat cukup. SPD saja tidak menjamin konvergensi; contoh matriks diagonal satu dengan semua off-diagonal $3/4$ memiliki iteration eigenvalue $-3/2$.

### Uji 18 — Norma Frobenius versus norma operator

Keduanya submultiplikatif, tetapi norma Frobenius pada identitas ukuran $n$ adalah $\sqrt n$; norma induced pada identitas adalah satu. Karena itu batas $\|e^{At}\|_F\le e^{|t|\|A\|_F}$ salah untuk $n\gt 1$, bahkan $A=0$. Batas yang berasal dari penjumlahan seri perlu mempertahankan suku konstan yang benar. Pembuktian umum konvergensi eksponensial matriks adalah jembatan Calc II, sedangkan verifikasi polinomial nilpoten hingga sudah sah di LA12.

**Remediasi:** LA12 bagian A–D. Sebelum menguji stabilitas, tulis recurrence atau ODE yang benar.

## 6. Catatan audit sumber dan penempatan materi

Sumber R5a ialah PDF pengguna Korman bertanggal 15 Agustus 2023, cetak hlm.1–191. Berkas tersebut berhenti setelah Ch5, meskipun daftar isi memuat Ch6–7. Untuk mencegah klaim berdasarkan halaman hilang, R5b adalah manuskrip lengkap resmi penulis bertanggal 20 Agustus 2023, cetak hlm.192–296 untuk kelanjutan. Dua versi dicatat terpisah, tidak dianggap identik byte-for-byte. R5c ialah koreksi resmi penulis.

Audit sepanjang pembelajaran telah memperbaiki beberapa hal berikut. Tabel ini menempatkan koreksi di bagian yang dapat dibaca ulang; tidak mengutip soal sumber secara verbatim.

| Lokator | Risiko atau koreksi | Rujukan belajar |
|---|---|---|
| R5a hlm.2,15,18 | Skala taknol; RREF tidak selalu identitas; variabel bebas | LA01 |
| R5a hlm.32,47,49,57,61,63–73 | Dependensi bukan sembarang redundant; pivot; invers; urutan multiplier; basis dan rank | LA02–04 |
| R5a hlm.79,90,97,101 | Biaya cofactor, geometri degenerat, determinan blok dengan syarat | LA05 |
| R5a hlm.125,128,157–158 | Common eigenbasis; CH umum; basis domain dan codomain | LA06–07 |
| R5a hlm.129,144,148–154 | Komponen proyeksi bertanda; residu Gram–Schmidt; Hadamard dan nol | LA08–09 |
| R5a hlm.164,168–170,177,179,181 | Gram untuk self-adjoint; singular value nol; geometri; Rayleigh | LA10 |
| R5a hlm.188–191 | Representasi basis dan turunan; antiturunan; Legendre normalisasi | LA11 |
| R5b hlm.213,218,220,223 | Norma Frobenius, preimage, pemilihan rantai, bagian real-imajiner | LA12 |
| R5b hlm.244–253 | Recurrence, PF dan Jacobi dengan hipotesis | LA12 |
| R5b hlm.254–263,288–291 | Minor terdepan vs principal; generalized eigenproblem dan reciprocal | LA10, LA13 |

Kenapa tidak seluruh Ch6–7 dimasukkan sebagai teori selesai dalam LA? Karena beberapa bagian memerlukan teknik integral, deret dan diferensiasi multivariabel yang belum pernah dibangun pada domain ini. Peta jembatan terperinci pada [cakupan LA-v1](COVERAGE.md) tetap mengalokasikan bagian sumber tersebut ke Calculus II. Termasuk eksponensial matriks melalui deret konvergen, ODE nonhomogen/Wronskian/periodisitas, Hessian/Jacobian/IFT, kurva dan permukaan, integral berganda, fundamental forms dan kurvatur. Akan dipelajari sesuai prasyarat, bukan sekadar diperkenalkan sebagai kata.

## 7. Audit mandiri

Untuk setiap klaim di bawah, tentukan benar atau salah dan jelaskan mengapa. Pakai counterexample atau teorema dengan hipotesis.

1. Semua matriks rectangular dengan kolom bebas linear mempunyai invers dua sisi.
2. Similarity mempertahankan trace dan determinan.
3. Semua eigenvalue matriks real simetris adalah real.
4. Semua matriks real diagonalizable mempunyai basis eigen ortonormal standar.
5. Proyeksi ortogonal ke subruang berhingga meminimumkan jarak secara unik.
6. Matriks Gram dari dua vektor dependent selalu invertibel.
7. SPD menjamin konvergensi Jacobi.
8. Semua fungsi kontinu real pada interval tertutup mempunyai integral kuadrat nonnegatif.
9. Polinomial Legendre ganjil selalu bernilai satu di titik nol.
10. Jika setiap Jordan block dalam disk satuan terbuka, pangkat matriks menuju nol.
11. Jika setiap nilai eigen bermodulus satu, setiap orbit pasti bounded.
12. Dalam generalized symmetric eigenproblem dengan $B$ SPD, $B^{-1}A$ selalu simetris biasa.

**Pembahasan singkat.** 1 salah (Uji 2); 2 benar, karena trace siklik dan determinan produk; 3 benar (Uji 11); 4 salah, hanya simetris standar bila real orthogonally diagonalizable; 5 benar melalui Pythagoras; 6 salah karena Gram singular; 7 salah (Uji 17); 8 benar, dengan equality hanya fungsi nol untuk interval positif panjang; 9 salah (Uji 14); 10 benar (Uji 16); 11 salah, Jordan block nontrivial; 12 salah (Uji 13).

Gerbang sebelum evaluasi akhir: pilih setidaknya satu counterexample buatan sendiri untuk setiap klaim salah dan satu bukti untuk setiap klaim benar. Jangan menyalin pembahasan sebelumnya; hasilkan alasan yang dapat Anda jelaskan ulang.

Kredit: audit aktual R5a Ch1–5 dan R5b Ch6–7 dalam cakupan aljabar, serta R5c koreksi penulis. R8 geometri merupakan prasyarat yang telah dituntaskan pada Basic Math. Seluruh rumusan audit dan counterexample di sini merupakan sintesis orisinal. Ledger mencatat cakupan naskah, bukan jaminan bahwa pembaca sudah menguasai semua materi atau bahwa seluruh bagian kalkulus dalam R5b selesai.
