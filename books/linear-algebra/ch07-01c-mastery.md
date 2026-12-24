# Bab LA 7.1 C — Evaluasi eigenvalue, eigenspace dan diagonalization

Eigenvalue dan eigenvector memberi cara memilih arah yang sederhana di bawah suatu transformasi. Jika tersedia basis eigenvector yang lengkap, matriks menjadi diagonal dalam koordinat tersebut. Akan tetapi, tidak setiap matriks dapat didiagonalkan dan pilihan field (real atau kompleks) penting.

Evaluasi ini menguji definisi, multiplicity, bukti independence, similarity, dan aplikasi pangkat matriks. Jangan menyebut vektor nol sebagai eigenvector; jangan menganggap nilai eigen menentukan matriks secara unik.

## 1. Petunjuk

Ada 24 soal utama, masing-masing empat poin (total 96). Empat tantangan opsional terpisah. Pada setiap soal eigen, nyatakan field jika memengaruhi jawaban; periksa vektor nonnol. Pada soal diagonalization, pasangkan kolom P dengan entri diagonal D dalam urutan yang sama.

## 2. Soal utama

### A — Definisi dan persamaan karakteristik

1. Diberikan $A=\begin{bmatrix}2&1\\0&3\end{bmatrix}$. Periksa apakah $(1,0)^T$ dan $(1,1)^T$ eigenvector, dan cari eigenvalue masing-masing.
2. Apakah vektor nol eigenvector untuk setiap eigenvalue? Jelaskan perbedaan eigenvector dengan eigenspace.
3. Untuk A pada soal 1, hitung polinomial karakteristik dengan konvensi $p_A(\lambda)=\det(\lambda I-A)$, kemudian cari semua eigenvalue.
4. Untuk $B=\begin{bmatrix}2&1\\0&2\end{bmatrix}$, cari multiplicity aljabar dan geometri eigenvalue. Apakah tersedia basis eigenvector lengkap di real?
5. Untuk $C=\mathrm{diag}(3,3,-1)$, temukan basis setiap eigenspace dan multiplicity. Apakah ada basis eigenvector yang bukan basis standar?
6. Jelaskan mengapa semua eigenvalue harus merupakan akar polinomial karakteristik dan sebaliknya. Nyatakan perbedaan apabila field yang digunakan real versus kompleks.

### B — Invariant dan sifat spektral

7. Untuk matriks segitiga upper dengan diagonal $2,-1,0,4$, temukan eigenvalue (beserta multiplicity), trace, determinant dan apakah invertibel.
8. Buktikan jika $Av=\lambda v$ dengan v≠0 dan A invertibel, maka $A^{-1}v=\lambda^{-1}v$. Mengapa λ tidak mungkin nol?
9. Jika $Av=\lambda v$, buktikan $q(A)v=q(\lambda)v$ bagi polinomial q. Apakah v dapat menjadi vektor nol setelah q(A) bekerja? Apakah statusnya sebagai eigenvector q(A) berubah?
10. Buktikan dua matriks similar mempunyai polinomial karakteristik yang sama, dan jelaskan bagaimana vektor eigen berubah.
11. Buktikan trace(AB)=trace(BA) bila A,B persegi ukuran sama; gunakan untuk menunjukkan tidak ada matriks real n×n dengan n≥1 dan $AB-BA=I$.
12. Jika jumlah kolom pada matriks persegi A semuanya sama dengan c, buktikan c adalah eigenvalue A. Apakah vektor semua-satu pasti merupakan eigenvector A (bukan Aᵀ)?

### C — Diagonalization dan complex eigenvalues

13. Buktikan eigenvector yang terkait dengan eigenvalue berbeda saling independen, untuk tiga eigenvalue; nyatakan perluasan secara induksi.
14. Diagonalkan A pada soal 1 secara eksplisit, verifikasi AP=PD.
15. Untuk A pada soal 1, hitung A⁵ dengan diagonalization; beri formula umum Aⁿ untuk n bilangan bulat nonnegatif.
16. Matriks rotasi $R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$. Cari nilai eigen dan satu vektor eigen untuk masing-masing di $\mathbb C^2$. Mengapa tidak diagonalizable di real?
17. Buktikan jika matriks A real memiliki eigenvalue kompleks nonreal λ dengan eigenvector v dalam $\mathbb C^n$, maka conjugate λ juga eigenvalue.
18. Jelaskan alasan setiap matriks real berukuran ganjil mempunyai sekurang-kurangnya satu eigenvalue real, dengan menghitung derajat dan menggunakan fakta akar conjugate atau IVT.

### D — Kesamaan, pangkat, polynomial dan syarat

19. Buktikan jika A dan B memiliki basis bersama yang terdiri dari eigenvector keduanya, maka AB=BA.
20. Buktikan arah sebaliknya dengan hipotesis A,B diagonalizable pada field yang sama. Jelaskan mengapa ini tidak menyatakan seluruh himpunan eigenvector A dan B sama.
21. Jika A diagonalizable dan seluruh eigenvalue memiliki modulus kurang dari satu, buktikan $A^n\to0$ entrywise. Apa yang terjadi bila satu eigenvalue bermodulus tepat satu?
22. Cari dua akar kuadrat berbeda dari matriks $A=\begin{bmatrix}4&5\\0&9\end{bmatrix}$ dengan diagonalization. Verifikasi salah satunya.
23. Buktikan Cayley–Hamilton bagi matriks diagonalizable dari bentuk $A=PDP^{-1}$, dengan $p_A$ polinomial karakteristik.
24. Untuk matriks 2×2 $M=\begin{bmatrix}a&b\\c&d\end{bmatrix}$, buktikan langsung bahwa $M^2-(a+d)M+(ad-bc)I=0$. Mengapa ini berlaku sekalipun M defective?

## 3. Tantangan opsional

**T1.** Buktikan jika A dapat didiagonalkan menjadi D dan A mempunyai eigenvalue positif real, maka terdapat akar kuadrat matriks real $B$ dengan B²=A. Nyatakan kondisi bahwa basis diagonalization harus real, serta jelaskan pilihan tanda akar.

**T2.** Misalkan matriks A real dan A² memiliki eigenvalue -1 serta -4. Buktikan ukuran A paling sedikit 4, jika kedua nilai muncul. Berikan contoh matriks 4×4 yang memenuhi. Apa yang berubah bila field kompleks?

**T3.** Buktikan pada matriks A diagonalizable, jika A²=A maka semua eigenvalue 0 atau 1. Lalu buktikan bahwa matriks idempotent A pada field real atau kompleks memang diagonalizable, tanpa mengasumsikan sebelumnya, melalui dekomposisi image dan kernel.

**T4.** Misalkan A matriks persegi kompleks dan q polinomial nonkonstan. Buktikan bahwa himpunan eigenvalue q(A) tepat $\{q(\lambda):\lambda\text{ eigenvalue A}\}$. Gunakan factorizasi polinomial dan determinant product untuk arah yang tidak langsung.

## 4. Pembahasan A

**1.** $A(1,0)^T=(2,0)^T=2(1,0)^T$, jadi eigenvalue 2. $A(1,1)^T=(3,3)^T=3(1,1)^T$, jadi eigenvalue 3.

**2.** Vektor nol memenuhi A0=λ0 bagi setiap λ, tetapi dikecualikan dari definisi eigenvector agar definisinya tidak menjadikan semua λ eigenvalue. Eigenspace $E_\lambda=\ker(A-\lambda I)$ selalu memuat nol dan semua eigenvector terkait λ (jika λ benar eigenvalue). Eigenspace adalah subruang, sedangkan daftar eigenvector nonnol sendiri bukan subruang karena tidak memuat nol.

**3.**

```math
p_A(\lambda)=\det\begin{bmatrix}\lambda-2&-1\\0&\lambda-3\end{bmatrix}
=(\lambda-2)(\lambda-3).
```

Akar ialah 2 dan 3, masing-masing multiplicity aljabar satu.

**4.** Polinomial karakteristik B adalah $(\lambda-2)^2$, jadi multiplicity aljabar 2. Untuk λ=2, $(B-2I)v=0$ memberi komponen kedua nol dan komponen pertama bebas. Eigenspace span $(1,0)^T$ berdimensi satu (geometri satu). Tidak ada dua eigenvector independen, sehingga B tidak diagonalizable pada real, juga tidak di kompleks.

**5.** λ=3 muncul dua kali. Eigenspace ialah span e₁,e₂, dimensi 2. λ=−1 multiplicity satu, eigenspace span e₃. Basis eigenvector lain misalnya $(1,1,0)^T,(1,-1,0)^T,(0,0,1)^T$. Dua vektor pertama independen di E₃ dan ketiga di E_{−1}. Ingat eigenspace E₃ berisi seluruh kombinasi dari dua arah pertama, bukan hanya satu vektor standar.

**6.** $Av=\lambda v$ untuk v≠0 iff $(A-\lambda I)v=0$ punya solusi nontrivial. Matriks persegi ini memiliki kernel nontrivial iff singular, iff determinant nol. Karena det$(\lambda I-A)=(-1)^n\det(A-\lambda I)$, akarnya sama. Pada field kompleks, polinomial degree n memiliki n akar dengan counting multiplicity. Pada field real, hanya akar real yang merupakan eigenvalue real; akar nonreal muncul ketika kita memperluas field ke kompleks.

## 5. Pembahasan B

**7.** Untuk triangular, polinomial karakteristik produk $(\lambda-a_{ii})$. Maka eigenvalue 2,−1,0,4 masing-masing sekali. Trace $2-1+0+4=5$, determinant produknya 0. Jadi singular; zero adalah eigenvalue iff tidak invertibel.

**8.** Jika λ=0, Av=0 dengan v≠0 bertentangan A invertibel. Jadi λ≠0. Kalikan Av=λv dengan A⁻¹ dari kiri: $v=\lambda A^{-1}v$. Bagi oleh λ untuk memperoleh $A^{-1}v=\lambda^{-1}v$.

**9.** Induksi memberi $A^kv=\lambda^kv$ untuk semua bilangan bulat nonnegatif k (termasuk k=0 ketika I bekerja). Untuk $q(t)=\sum_{k=0}^d c_kt^k$,

```math
q(A)v=\sum_{k=0}^d c_kA^kv
=\sum_{k=0}^d c_k\lambda^kv=q(\lambda)v.
```

Jika q(λ)=0, output q(A)v memang nol. Namun input v tetap nonnol dan merupakan eigenvector q(A) untuk eigenvalue 0. Tidak ada larangan nilai eigen nol.

**10.** Jika B=P⁻¹AP, maka

```math
\lambda I-B=P^{-1}(\lambda I-A)P.
```

Determinan multiplicative memberi $p_B(\lambda)=p_A(\lambda)$. Jika Av=λv, maka $B(P^{-1}v)=P^{-1}Av=\lambda P^{-1}v$. Karena P invertibel, koordinat baru $P^{-1}v\ne0$. Jadi eigenvector dipetakan, bukan harus sama daftar komponennya.

**11.** Trace(AB)=

```math
\sum_{i=1}^n(AB)_{ii}
=\sum_{i=1}^n\sum_{j=1}^n a_{ij}b_{ji}.
```

Pertukaran urutan indeks dan komutativitas skalar memberi $\sum_j\sum_i b_{ji}a_{ij}=\operatorname{tr}(BA)$. Maka trace(AB−BA)=0, sementara trace(I)=n≠0 di real untuk n≥1. Kontradiksi, jadi tidak ada A,B demikian.

**12.** Vektor semua-satu $\mathbf1$ memenuhi $A^T\mathbf1=c\mathbf1$ karena komponen ke-j adalah jumlah kolom ke-j dari A. Karena A dan Aᵀ mempunyai polinomial karakteristik sama, c juga eigenvalue A. Namun $\mathbf1$ tidak wajib eigenvector A; itu akan mengikuti jika jumlah baris sama c. Contoh $A=\begin{bmatrix}2&2\\0&0\end{bmatrix}$ memiliki semua jumlah kolom 2, tetapi $A(1,1)^T=(4,0)^T\ne2(1,1)^T$.

## 6. Pembahasan C

**13.** Misal $Av_i=\lambda_i v_i$ dengan λ₁,λ₂,λ₃ berbeda. Andaikan

```math
c_1v_1+c_2v_2+c_3v_3=0.
```

Kalikan A dan kurangi λ₃ kali relasi awal:

```math
c_1(\lambda_1-\lambda_3)v_1+
c_2(\lambda_2-\lambda_3)v_2=0.
```

Dua eigenvector dengan nilai berbeda independen: jika $\alpha v_1+\beta v_2=0$, lakukan operasi sama untuk menghilangkan yang kedua, dan karena selisih eigenvalue serta v₁ taknol, α=0, lalu β=0. Karena itu pada relasi baru, c₁=c₂=0, sehingga c₃=0. Untuk n eigenvalue berbeda, gunakan induksi dengan menghilangkan suku terakhir lewat $A-\lambda_n I$. Bukti yang lebih umum juga berlaku pada kumpulan vektor dari eigenspaces berbeda dalam direct sum.

**14.** Dari soal 1, pilih kolom $(1,0)^T,(1,1)^T$:

```math
P=\begin{bmatrix}1&1\\0&1\end{bmatrix},
\qquad D=\begin{bmatrix}2&0\\0&3\end{bmatrix}.
```

P invertibel, dan AP=PD karena kolom pertama masing-masing (2,0)^T dan kolom kedua (3,3)^T. Maka $P^{-1}AP=D$.

**15.** $P^{-1}=\begin{bmatrix}1&-1\\0&1\end{bmatrix}$. Maka

```math
A^n=PD^nP^{-1}
=\begin{bmatrix}2^n&3^n-2^n\\0&3^n\end{bmatrix}.
```

Untuk n=5, hasil $\begin{bmatrix}32&211\\0&243\end{bmatrix}$. Ini menunjukkan manfaat basis eigen: menghitung pangkat cukup menghitung pangkat bilangan diagonal, lalu konversi koordinat.

**16.** $p_R(\lambda)=\lambda^2+1$, akar i dan −i. Untuk λ=i, v=(1,−i)^T karena Rv=(i,1)^T=i(1,−i)^T. Untuk λ=−i, v=(1,i)^T. Keduanya independen di kompleks (eigenvalue berbeda), sehingga diagonalizable di C. Tidak ada eigenvalue real, maka tidak mungkin diagonalization dengan matriks dan diagonal real.

**17.** Karena entri A real, konjugasi komponen memberi $\overline{Av}=A\overline v$. Konjugasi identitas Av=λv memberi $A\bar v=\bar\lambda\bar v$. Karena v≠0, konjugatnya juga tidak nol. Maka $\bar\lambda$ eigenvalue.

**18.** Polinomial karakteristik real berderajat ganjil dan leading coefficient satu dengan konvensi monic. Untuk t cukup besar positif, nilainya positif; untuk t cukup besar negatif, nilainya negatif. Karena polinomial kontinu, IVT memberi akar real. Alternatif: n akar kompleks dengan multiplicity; akar nonreal berpasangan conjugate, sehingga jumlah ganjil memerlukan setidaknya satu akar real.

## 7. Pembahasan D

**19.** Jika P kolom basis eigenvector bersama, maka $P^{-1}AP=D_A$ dan $P^{-1}BP=D_B$ diagonal. Diagonal komutatif, sehingga

```math
AB=P D_AD_B P^{-1}
=P D_BD_A P^{-1}=BA.
```

**20.** Misalkan AB=BA dan keduanya diagonalizable pada field yang sama. Untuk tiap eigenspace $E_\lambda(A)$, jika Av=λv maka $A(Bv)=BAv=\lambda Bv$ (termasuk kemungkinan Bv=0). Jadi setiap Eλ invariant di bawah B.

Karena B diagonalizable, operator B pada ruang penuh memiliki dekomposisi langsung menjadi eigenspaces. Untuk memastikan pembatasan pada Eλ juga diagonalizable, gunakan polinomial proyektor spektral: bagi setiap nilai eigen berbeda μ_j B,

```math
P_j(B)=\prod_{k\ne j}\frac{B-\mu_kI}{\mu_j-\mu_k}.
```

Pada eigenvector B ber-nilai μ_j, proyektor ini identitas; pada eigenspace lain nol. Karena Eλ invariant terhadap B, ia invariant terhadap semua polinomial B. Jadi setiap v dalam Eλ terurai sebagai jumlah $P_j(B)v$ yang berada di Eλ dan juga eigenspaces B. Pilih basis tiap irisan Eλ(A)∩Eμ(B); gabung di semua λ,μ. Karena dekomposisi langsung, hasilnya basis eigen bersama.

Namun himpunan semua eigenvector individual bisa berbeda. A=I mempunyai setiap vektor nonnol sebagai eigenvector. Matriks diagonal B=diag(1,2) hanya memiliki arah sumbu sebagai eigenvector, tetapi keduanya commuting dan memiliki basis bersama.

**21.** $A=PDP^{-1}$ dengan D diagonal. Maka $A^n=PD^nP^{-1}$. Jika setiap $|\lambda_i|\lt 1$, entri diagonal $\lambda_i^n\to0$, sehingga semua entri Dⁿ menuju nol. Entri produk dengan P tetap dan P⁻¹ merupakan jumlah berhingga kelipatan entri Dⁿ, jadi menuju nol. Bila terdapat eigenvalue bermodulus 1, Aⁿ tidak menuju nol (karena $A^nv=\lambda^nv$, norma kompleksnya tidak menuju nol). Contoh λ=1 memberi komponen tetap; λ=−1 memberi osilasi dua nilai; λ kompleks modulus 1 dapat berosilasi dalam berbagai pola.

**22.** Kolom eigen untuk A adalah $(1,0)^T$ (λ=4) dan $(1,1)^T$ (λ=9). Dengan P dari soal 14, $A=P\operatorname{diag}(4,9)P^{-1}$. Dua pilihan akar diagonal, misalnya diag(2,3) dan diag(−2,3), menghasilkan

```math
B_1=\begin{bmatrix}2&1\\0&3\end{bmatrix},
\qquad B_2=\begin{bmatrix}-2&5\\0&3\end{bmatrix}.
```

Cek $B_1^2=\begin{bmatrix}4&5\\0&9\end{bmatrix}=A$. Pilihan tanda tidak unik; tidak diklaim semua akar matriks dapat diperoleh dengan pilihan diagonal ini pada setiap situasi.

**23.** Polinomial p_A memiliki nilai nol di setiap eigenvalue diagonal λ_i. Dari aturan polinomial matrix, $p_A(A)=P p_A(D)P^{-1}$. Matriks p_A(D) diagonal berisi $p_A(\lambda_i)=0$, sehingga $p_A(A)=0$. Ini membuktikan Cayley–Hamilton untuk matriks diagonalizable; kasus umum tidak boleh disimpulkan hanya dari pembuktian tersebut.

**24.** Hitung

```math
M^2=\begin{bmatrix}a^2+bc&ab+bd\\ac+dc&bc+d^2\end{bmatrix}.
```

Kurangi $(a+d)M$, lalu tambahkan $(ad-bc)I$. Entri (1,1) menjadi $a^2+bc-(a^2+ad)+(ad-bc)=0$; entri (2,2) juga nol; kedua entri luar diagonal menjadi $(a+d)b-(a+d)b=0$, dan demikian pula c. Identitas berlaku tanpa asumsi diagonalization, bahkan pada matriks defective.

## 8. Pembahasan tantangan

**T1.** Dengan basis eigen nyata yang lengkap, tuliskan $A=PDP^{-1}$, D mempunyai entri $\lambda_i\gt 0$ real. Pilih salah satu akar real $\mu_i=\pm\sqrt{\lambda_i}$ untuk setiap i. Definisikan $B=P\operatorname{diag}(\mu_i)P^{-1}$. Maka

```math
B^2=P\operatorname{diag}(\mu_i^2)P^{-1}
=PDP^{-1}=A.
```

P dan D harus real jika menghendaki konstruksi ini langsung menghasilkan matriks real. Berbagai pilihan tanda memberi akar berbeda; jika eigenvalue berulang, kemungkinan akar lain tidak diklaim tertutup oleh konstruksi sederhana ini.

**T2.** Jika -1 adalah eigenvalue A², maka $\det(A^2+I)=0$. Di kompleks, $A^2+I=(A-iI)(A+iI)$, sehingga setidaknya salah satu i atau -i eigenvalue A. Karena A real, keduanya muncul. Dengan cara sama, -4 eigenvalue A² mengakibatkan setidaknya salah satu ±2i, dan conjugate memaksa keduanya. Jadi ada empat eigenvalue kompleks berbeda $i,-i,2i,-2i$, sehingga ukuran n≥4.

Contoh real 4×4 adalah block diagonal dari R dan 2R, dengan $R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$. Kuadratnya block diagonal −I₂ dan −4I₂. Di field kompleks, matriks diag(i,2i) ukuran 2×2 sudah memenuhi kedua nilai negatif. Pernyataan minimum empat memerlukan A real.

**T3.** Bila A²=A dan Av=λv dengan v≠0, maka $\lambda^2v=\lambda v$, sehingga λ²=λ dan λ=0 atau 1.

Untuk membuktikan diagonalizable tanpa mengasumsikannya, setiap v terurai $v=Av+(v-Av)$. Bagian pertama dalam image A, bagian kedua dalam kernel A karena A(v−Av)=Av−A²v=0. Perpotongan nol: jika w=Au dan Aw=0, maka Aw=A²u=Au=w, sehingga w=0. Pada image A, aksi A adalah identitas (λ=1), pada kernel A aksi nol (λ=0). Pilih basis dari kedua subruang dan gabung; itu basis eigenvector lengkap.

**T4.** Jika λ eigenvalue A dengan eigenvector nonnol, identitas soal 9 memberi q(λ) eigenvalue q(A).

Sebaliknya, jika μ eigenvalue q(A), maka $\det(q(A)-\mu I)=0$. Karena q nonkonstan dan field C, faktorkan $q(t)-\mu=c\prod_{j=1}^d(t-r_j)$ dengan c≠0. Evaluasi polinomial pada A sah karena semua faktor merupakan polinomial A dan komutatif sesamanya:

```math
q(A)-\mu I=c\prod_{j=1}^d(A-r_jI).
```

Determinannya nol. Multiplicativity memberi produk determinant faktor nol (termasuk skalar cⁿ taknol), sehingga ada r_j dengan $\det(A-r_jI)=0$. Maka r_j eigenvalue A dan q(r_j)=μ. Jadi kedua himpunan saling memuat.

## 9. Gerbang penguasaan dan sumber

Ambang 77/96, minimum 17/24 tiap kelompok. Bila soal A gagal, perbaiki definisi dan eigenspace. Bila B salah, periksa bukti determinant/trace dan perbedaan eigenvalue dengan representasi eigenvector. Bila C gagal, ulangi basis lengkap, multiplicity dan field. Bila D gagal, ulangi hipotesis diagonalization/commutation, pangkat dan batas polynomial. Tantangan opsional tidak menutupi kekurangan grup.

Kredit sumber aktual R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip pengguna 15 Agustus 2023, Ch4 §§4.1–4.3 hlm.103–128 (PDF109–134), seluruh tubuh serta keluarga latihan. Koreksi eksplisit quantitative source: n akar dihitung dengan multiplicity di kompleks, conditional trace/det spectral invariants, basis bersama bukan seluruh daftar eigenvector sama p125, minimum dimensi real pada kuadrat negative eigenpairs, dan Cayley–Hamilton diagonalizable di p128 dibedakan dari teorema umum. Seluruh contoh dan proof exercise orisinal.

[Kembali ke peta Linear Algebra](README.md).
