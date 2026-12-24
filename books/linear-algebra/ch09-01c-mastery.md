# Bab LA 9.1 C — Evaluasi Gram–Schmidt, QR dan least squares

Basis orthogonal menyederhanakan proyeksi, tetapi matriks awal sering tidak mempunyai kolom-kolom orthogonal. Gram–Schmidt membuat arah orthogonal secara bertahap tanpa mengubah span setiap awalan keluarga. QR mencatat perubahan itu dalam bentuk matriks. Least squares menggunakan proyeksi ke ruang kolom untuk menyelesaikan masalah yang mungkin tidak konsisten.

Evaluasi ini menguji pembuktian, kompatibilitas ukuran, hasil faktorisasi dan interpretasi residu. Faktor QR bukan invers umum matriks rectangular, dan residu nol bukan syarat sebuah pendekatan menjadi least squares.

## 1. Petunjuk

Ada 24 soal utama dengan empat poin masing-masing (total 96), plus empat tantangan opsional. Jika menggunakan QR, nyatakan apakah Q persegi atau rectangular; hitung atau periksa $Q^TQ=I$ dan $QR=A$. Bila rank kurang penuh, jangan memaksakan solusi least squares unik.

## 2. Soal utama

### A — Gram–Schmidt dan orthogonal basis

1. Terapkan Gram–Schmidt pada $v_1=(1,1,0)^T,v_2=(1,0,1)^T$. Berikan keluarga orthogonal dan orthonormal yang menjangkau span sama.
2. Tambahkan $v_3=(0,1,1)^T$ ke keluarga soal 1 dan lanjutkan proses sampai mendapat tiga vektor orthogonal. Periksa dot silang.
3. Buktikan secara induksi bahwa setiap residual Gram–Schmidt nonnol bila input independen, dan span awalan output sama dengan span awalan input.
4. Apa yang terjadi bila masukan v₁=(1,2)^T dan v₂=(2,4)^T? Dapatkah residual kedua dinormalisasi?
5. Cari basis orthonormal untuk $W=\operatorname{span}\{(1,0,1)^T,(1,1,0)^T\}$. Gunakan untuk menulis formula proyeksi sembarang x ke W.
6. Sebuah basis eigenspace terdiri dari dua vektor independen tetapi tidak orthogonal. Apakah Gram–Schmidt di dalam eigenspace mempertahankan eigenvalue? Buktikan.

### B — QR dan orthogonal matrix

7. Bentuk reduced QR untuk

```math
A=\begin{bmatrix}1&1\\1&0\\0&1\end{bmatrix}.
```

Gunakan Gram–Schmidt, kemudian periksa R=QᵀA.

8. Pada soal 7, tentukan ukuran Q,R dan apa arti $QQ^T$. Apakah QQᵀ=I₃?
9. Buktikan reduced QR untuk A m×n dengan kolom independen menghasilkan R upper triangular; mengapa diagonalnya positif dalam konvensi standard Gram–Schmidt?
10. Jika Q persegi orthogonal, buktikan kolom dan barisnya orthonormal serta $Q^{-1}=Q^T$.
11. Matriks orthogonal 2×2 mempunyai kolom pertama $(3/5,4/5)^T$. Tentukan dua kemungkinan kolom kedua dan tanda determinan masing-masing.
12. Buktikan jika Q persegi orthogonal dan upper triangular, maka Q diagonal dengan semua entri diagonal ±1.

### C — Least squares

13. Untuk sistem $Ax=b$ dengan

```math
A=\begin{bmatrix}1&0\\1&1\\1&2\end{bmatrix},
\qquad b=\begin{bmatrix}1\\2\\2\end{bmatrix},
```

buktikan sistem tidak konsisten; bentuk normal equations.

14. Selesaikan normal equations soal 13, temukan p=Ax̂ dan residu r=b−p.
15. Periksa bahwa residu soal 14 orthogonal terhadap masing-masing kolom A.
16. Buktikan normal equations $A^TA\hat x=A^Tb$ perlu dan cukup agar $A\hat x$ proyeksi orthogonal b ke C(A).
17. Bila A mempunyai kolom independen, buktikan $A^TA$ invertibel dan formula least-squares $\hat x=(A^TA)^{-1}A^Tb$ unik.
18. Untuk

```math
B=\begin{bmatrix}1&2\\1&2\\0&0\end{bmatrix},
\qquad c=\begin{bmatrix}2\\4\\3\end{bmatrix},
```

temukan proyeksi c ke C(B) dan semua solusi least squares. Jelaskan mengapa tidak unik.

### D — Faktor QR, Hadamard dan interpretasi

19. Jika A berkolom independen dan A=QR reduced, buktikan least squares bisa diselesaikan lewat sistem triangular $R\hat x=Q^Tb$. Jangan membentuk AᵀA secara eksplisit dalam proof.
20. Buktikan bila matriks persegi A mempunyai kolom-kolom orthogonal nonnol, maka $|\det A|$ sama dengan produk panjang kolom.
21. Buktikan ketaksamaan Hadamard $|\det A|\le\prod_i\|a_i\|$ melalui Gram–Schmidt untuk kolom independen; tangani pula kolom dependen.
22. Apakah kesamaan dalam Hadamard selalu berarti semua kolom pairwise orthogonal? Periksa kasus salah satu kolom nol dan beri versi syarat yang benar.
23. Misalkan data fitting mempunyai nilai target b dan prediksi dari model $A\hat x$. Jelaskan mengapa residu least squares yang tidak nol belum tentu berarti metode gagal.
24. Berikan dua cara untuk memeriksa suatu kandidat QR yang diklaim benar, dan satu alasan mengapa pembuktian QR tidak sama dengan mengklaim Q persegi.

## 3. Tantangan opsional

**T1.** Buktikan untuk A berkolom independen, reduced QR dengan diagonal R positif unik. Gunakan hubungan antara dua Q orthonormal yang menjangkau ruang kolom sama dan fakta matriks orthogonal upper triangular harus diagonal ±1.

**T2.** Untuk $Q$ real m×n dengan QᵀQ=Iₙ, buktikan $P=QQ^T$ adalah proyeksi orthogonal ke C(Q), serta idempotent dan simetris. Tunjukkan P belum tentu identitas.

**T3.** Misalkan sistem Ax=b konsisten. Buktikan setiap solusi eksak adalah solusi least squares dan setiap solusi least squares juga solusi eksak. Bagaimana jika sistem inkonsisten, tetapi A tidak berkolom independen?

**T4.** Buktikan untuk matriks persegi orthogonal Q, eigenvalue realnya jika ada hanya ±1. Untuk eigenvalue kompleks, buktikan modulusnya satu menggunakan inner product Hermitian, bukan bilinear dot product real yang diperluas secara naif.

## 4. Pembahasan A

**1.** Ambil $w_1=v_1=(1,1,0)^T$. Residu kedua

```math
w_2=v_2-\frac{v_2\cdot w_1}{w_1\cdot w_1}w_1
=(1,0,1)^T-\tfrac12(1,1,0)^T
=(1/2,-1/2,1)^T.
```

Dot dengan w₁ nol. Norma w₁=√2, norma w₂=√6/2. Maka keluarga orthonormal:

```math
q_1=\frac1{\sqrt2}(1,1,0)^T,\quad
q_2=\frac1{\sqrt6}(1,-1,2)^T.
```

Span sama karena w₂ berbeda dari v₂ hanya dengan kombinasi w₁, dan v₂ dapat diperoleh kembali dari w₂ serta w₁.

**2.** Kurangi proyeksi v₃ ke kedua w:

```math
w_3=v_3-\frac12w_1-\frac{1/2}{3/2}w_2
=(0,1,1)^T-\tfrac12(1,1,0)^T-\tfrac13(1/2,-1/2,1)^T
=(-2/3,2/3,2/3)^T.
```

Dot dengan w₁ nol, dengan w₂ $-1/3-1/3+2/3=0$. w₃ nonnol, sehingga ketiganya orthogonal independen. Normalisasi w₃ menghasilkan $q_3=(-1,1,1)^T/\sqrt3$.

**3.** Basis tahap pertama: w₁=v₁ nonnol karena keluarga independen. Andaikan span w₁,…,wₖ₋₁ sama dengan span v₁,…,vₖ₋₁ dan semuanya orthogonal nonnol. Definisikan wₖ=vₖ−jumlah proyeksi pada w_j. Maka wₖ orthogonal terhadap masing-masing w_j karena semua dot silang nol. Jika wₖ=0, vₖ kombinasi w_j yang berada dalam span v sebelumnya, bertentangan independensi. Jadi wₖ nonnol. Karena wₖ berada dalam span v awalan dan vₖ=wₖ+gabungan w sebelumnya, span keduanya sama. Induksi selesai.

**4.** w₁=v₁, proyeksi v₂ pada w₁ sama dengan v₂ karena v₂=2v₁. Jadi w₂=0. Tidak dapat dinormalisasi karena norma nol; keluarga masukan dependen. Untuk mendapatkan basis span tersebut, pertahankan satu vektor nonnol independen, bukan membagi dengan nol.

**5.** Masukan dua vektor adalah v₂,v₁ dari soal 1 dalam urutan terbalik, tetapi span sama. Basis orthonormal soal 1 tetap sah untuk W. Maka

```math
\operatorname{proj}_W x=(x\cdot q_1)q_1+(x\cdot q_2)q_2,
```

dengan q₁=(1,1,0)/√2, q₂=(1,−1,2)/√6.

**6.** Jika kedua vektor berada pada eigenspace Eλ, setiap kombinasi linear keduanya juga di Eλ (karena A linear dan eigenvalue sama). Semua langkah Gram–Schmidt hanya mengambil kombinasi linear dan normalisasi nonzero. Maka hasil orthogonal tetap berada di Eλ, eigenvalue tidak berubah.

## 5. Pembahasan B

**7.** Q berasal dari soal 1:

```math
Q=\begin{bmatrix}
1/\sqrt2&1/\sqrt6\\
1/\sqrt2&-1/\sqrt6\\
0&2/\sqrt6
\end{bmatrix}.
```

R dari koefisien kolom A pada basis orthonormal Q:

```math
R=\begin{bmatrix}
\sqrt2&1/\sqrt2\\
0&\sqrt6/2
\end{bmatrix}.
```

Kolom pertama A adalah √2 q₁, kolom kedua $(1/\sqrt2)q_1+(\sqrt6/2)q_2$. Jadi QR=A. Karena QᵀQ=I₂, kalikan A=QR dari kiri Qᵀ untuk memperoleh R=QᵀA.

**8.** Q berukuran 3×2, R 2×2. QQᵀ adalah matriks 3×3 proyeksi orthogonal onto ruang kolom Q. Rank paling banyak dua, sehingga tidak mungkin I₃ yang rank tiga; QᵀQ=I₂ bukan QQᵀ=I₃.

**9.** Gram–Schmidt membuat span q₁,…,qⱼ sama dengan span a₁,…,aⱼ. Maka kolom a_j dapat diekspansi hanya dengan q₁ hingga q_j. Koefisien $r_{ij}=q_i\cdot a_j$ nol bila i&gt;j. Jadi R upper triangular. $r_{jj}=\|w_j\|\gt 0$ dari $q_j=w_j/\|w_j\|$ dan a_j=w_j+komponen sebelumnya. Dengan konvensi sign standar, diagonal R positif.

**10.** QᵀQ=I menunjukkan kolom orthonormal. Karena Q persegi, satu sisi inverse sudah menjamin invertibel, maka $Q^{-1}=Q^T$ dan QQᵀ=I. Entri QQᵀ adalah dot antarbaris, sehingga baris orthonormal. Tidak demikian untuk Q rectangular karena ukuran dan rank.

**11.** Vektor unit yang orthogonal terhadap $(3/5,4/5)^T$ adalah $(-4/5,3/5)^T$ atau negatifnya $(4/5,-3/5)^T$. Untuk pilihan pertama, determinant $(3/5)(3/5)-(4/5)(-4/5)=1$. Pilihan kedua determinant -1. Keduanya orthogonal, yang pertama rotasi dan yang kedua perubahan orientasi (refleksi).

**12.** Invers matriks upper triangular invertibel juga upper triangular (selesaikan tiap kolom inverse dari substitusi balik; elemen di bawah diagonal nol). Jika Q orthogonal, invers Qᵀ lower triangular. Jadi Qᵀ sekaligus lower dan upper, sehingga diagonal. Q sendiri diagonal. Dari QᵀQ=I, setiap entri diagonal kuadratnya satu, jadi ±1.

## 6. Pembahasan C

**13.** Baris pertama menyatakan x₁=1, baris kedua x₁+x₂=2 memberi x₂=1, tetapi baris ketiga x₁+2x₂=2 akan memberi 3=2. Tidak konsisten. Normal equations:

```math
A^TA=\begin{bmatrix}3&3\\3&5\end{bmatrix},\qquad
A^Tb=\begin{bmatrix}5\\6\end{bmatrix}.
```

**14.** Sistem $3x_1+3x_2=5$, $3x_1+5x_2=6$. Selisih memberi $2x_2=1$, jadi $x_2=1/2$, $x_1=7/6$. Prediksi dan residu:

```math
p=\begin{bmatrix}7/6\\5/3\\13/6\end{bmatrix},
\qquad
r=b-p=\begin{bmatrix}-1/6\\1/3\\-1/6\end{bmatrix}.
```

**15.** Kolom pertama $(1,1,1)^T$, dot r adalah −1/6+1/3−1/6=0. Kolom kedua $(0,1,2)^T$, dot r ialah 1/3−2/6=0. Jadi r orthogonal seluruh C(A).

**16.** Normal equations setara dengan $A^T(b-A\hat x)=0$. Artinya residu b−A x̂ berada di N(Aᵀ)=C(A)⊥. Karena A x̂ memang berada di C(A), karakterisasi proyeksi orthogonal menunjukkan A x̂ adalah proyeksi unik. Sebaliknya jika A x̂ proyeksi, residu orthogonal terhadap seluruh C(A), maka Aᵀ residu nol dan normal equations berlaku.

**17.** Jika kolom independen, Ax=0 hanya untuk x=0. Jika AᵀAx=0, kalikan dengan xᵀ: $\|Ax\|^2=0$ sehingga x=0. Karena AᵀA matriks persegi n×n dengan kernel trivial, ia invertibel. Jadi normal equations memiliki solusi unik $(A^TA)^{-1}A^Tb$, dan dari soal 16 ini tepat satu-satunya least squares.

**18.** C(B)=span$(1,1,0)^T$. Proyeksi c ke arah itu memiliki koefisien $(2+4)/2=3$, sehingga p=(3,3,0)^T. Semua solusi least squares memenuhi Bx=p, yakni $x_1+2x_2=3$. Keluarga $x=(3-2t,t)^T$. Residu c−p=(-1,1,3)^T orthogonal kepada $(1,1,0)^T$. Semua kandidat menghasilkan proyeksi yang sama; parameter bebas berasal dari kernel B nontrivial.

## 7. Pembahasan D

**19.** Dari A=QR dan QᵀQ=I, normal equations menjadi $R^TQ^TQR\hat x=R^TQ^Tb$, yaitu $R^TR\hat x=R^TQ^Tb$. Karena R invertibel (diagonal positif), kalikan invers Rᵀ dari kiri untuk memperoleh $R\hat x=Q^Tb$; sistem triangular bisa diselesaikan dengan substitusi balik. Argumen alternatif: C(A)=C(Q), proyeksi b ialah QQᵀb; A x̂=Q R x̂=QQᵀb. Kalikan Qᵀ memberi sistem R. Tidak perlu menghitung produk AᵀA.

**20.** Untuk kolom a_i orthogonal nonnol, tulis $a_i=q_i\|a_i\|$ dengan q_i unit. Matriks Q kolom q_i orthogonal persegi, jadi $|\det Q|=1$. A=QD, D diagonal norma positif. Maka $|\det A|=|\det Q|\prod_i\|a_i\|=\prod_i\|a_i\|$.

**21.** Untuk kolom independen, A=QR persegi dengan Q orthogonal. Maka $|\det A|=|\det R|=\prod_i r_{ii}=\prod_i\|w_i\|$. Residual w_i berasal dari a_i dikurangi proyeksi ke subruang kolom-kolom sebelumnya. Dengan Pythagoras, $\|w_i\|\le\|a_i\|$. Kalikan batas untuk semua i, memberi Hadamard.

Untuk kolom dependen, det A=0 dan produk panjang nonnegatif, sehingga ketaksamaan langsung sah.

**22.** Tidak selalu tanpa hipotesis nonzero. Contoh 3×3 dengan salah satu kolom nol dan dua kolom lain tidak orthogonal. Det nol dan produk panjang juga nol, jadi kesamaan meskipun dua kolom nonnol tersebut tidak orthogonal. Jika semua kolom nonnol, produk panjang positif. Kesamaan memerlukan det nonzero (jadi independen), serta setiap residual Gram–Schmidt memiliki panjang sama dengan kolom awal. Ini terjadi tepat saat setiap kolom orthogonal terhadap span kolom sebelumnya, setara pairwise orthogonal.

**23.** Jika b tidak berada di C(A), tidak ada x dengan Ax=b. Least squares mencari p=Ax̂ di dalam C(A) yang berjarak paling kecil dari b. Maka residu mungkin bukan nol, tetapi orthogonal terhadap seluruh C(A). Itu merupakan kondisi keberhasilan proyeksi, bukan kegagalan algoritme. Kecocokan data/model perlu dinilai lagi dari besar residu, satuan, asumsi, dan data validasi.

**24.** Pertama, periksa ulang $QR=A$. Kedua, periksa $Q^TQ=I$ dan R upper triangular (serta diagonal nonzero/positif untuk konvensi yang ditetapkan). Jika semua cocok, kandidat memenuhi faktorisasi yang dimaksud. Q dapat rectangular m×n, m≥n, dengan kolom orthonormal. QᵀQ=Iₙ tidak mengharuskan QQᵀ=Iₘ, sehingga definisi orthogonal persegi tidak boleh dipindahkan begitu saja.

## 8. Pembahasan tantangan

**T1.** Andaikan A=Q₁R₁=Q₂R₂ dengan Qᵢ berkolom orthonormal, Rᵢ upper triangular dengan diagonal positif. Karena Rᵢ invertibel, C(Q₁)=C(A)=C(Q₂). Maka $Q_2=Q_1S$ dengan $S=Q_1^TQ_2$; S persegi orthogonal sebab kedua basis orthonormal dari ruang sama. Dari $Q_1R_1=Q_1S R_2$ dan Q₁ᵀQ₁=I, diperoleh $S=R_1R_2^{-1}$, upper triangular. Matriks orthogonal upper triangular diagonal ±1. Diagonal S = r_{1,ii}/r_{2,ii}&gt;0, sehingga semuanya +1 dan S=I. Jadi Q₁=Q₂,R₁=R₂. Tanda diagonal positif menghilangkan kebebasan sign.

**T2.** Misalkan P=QQᵀ. Maka $P^2=QQ^TQQ^T=Q I Q^T=P$ dan Pᵀ=P. Untuk setiap x, p=Px berada C(Q), serta $Q^T(x-p)=Q^Tx-Q^TQQ^Tx=0$. Jadi residu orthogonal ke C(Q) dan p proyeksi unik. Jika m&gt;n, rank P≤n&lt;m, sehingga P bukan identitas m×m.

**T3.** Jika Ax=b, residu nol sehingga norma residu mencapai nilai minimum nol. Jadi solusi eksak pasti least squares. Jika sistem konsisten, ada satu x dengan residu nol; karena nilai minimum adalah nol, setiap solusi least squares juga mempunyai residu nol, maka eksak. Jika sistem inkonsisten tetapi A tidak berkolom independen, proyeksi p ke C(A) tetap unik (subruang berhingga), tetapi setiap solusi x dari Ax=p dapat ditambah vektor kernel A tanpa mengubah hasil, sehingga keluarga least squares umumnya tidak unik. Dengan A singular atau rectangular rank-deficient, jangan menggunakan formula inverse AᵀA.

**T4.** Untuk eigenvector nyata nonnol v, Qv=λv. Norm preservation memberi $\|v\|=\|Qv\|=|\lambda|\|v\|$, maka |λ|=1 dan λ∈{−1,1} jika real.

Pada v kompleks, gunakan norma Hermitian $\|v\|^2=v^*v$, bukan $v^Tv$ yang dapat nol untuk v nonnol kompleks. Karena Q real orthogonal, $Q^*=Q^T$ dan $Q^*Q=I$. Maka $\|Qv\|^2=v^*v=\|v\|^2$. Sementara $Qv=\lambda v$ memberi $\|Qv\|^2=|\lambda|^2\|v\|^2$. Karena norma positif untuk v≠0, |λ|²=1.

## 9. Gerbang penguasaan dan sumber

Ambang 77/96, minimum 17/24 tiap kelompok. Jika A kurang, ulangi residual Gram–Schmidt serta nonzero. Jika B kurang, ulangi ukuran QR dan diagonal R. Jika C kurang, ulangi proyeksi dan kernel. Jika D kurang, ulangi Hadamard dan interpretasi residu, serta kondisi full column rank.

Kredit sumber aktual R5a Philip Korman, manuscript 15 Agustus 2023, §§5.2–5.3.2 hlm.134–154 (PDF140–160) termasuk seluruh keluarga latihan; proof orthogonal basis, Gram–Schmidt, reduced QR, orthogonal matrices, Hadamard, least squares. Seluruh data, matriks dan latihan evaluasi dibuat orisinal. Kasus equality Hadamard pada kolom nol dan perbedaan Q rectangular/persegi dibatasi secara eksplisit. SVD dan least squares rank-deficient melalui pseudoinverse akan dikembangkan pada bab berikut.

[Kembali ke peta Linear Algebra](README.md).
