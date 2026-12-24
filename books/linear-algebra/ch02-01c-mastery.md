# Bab LA 2.1 C — Evaluasi aljabar matriks dan invers

Matriks bukan hanya cara ringkas menulis sistem persamaan. Ia merupakan objek aljabar dengan dimensi, operasi dan syarat yang tidak selalu sama dengan bilangan biasa.

Evaluasi ini meminta kita memeriksa bentuk, urutan faktor, dan keberadaan invers sebelum menyederhanakan ekspresi. Jangan menukar faktor hanya karena pada bilangan real perkalian komutatif.

## 1. Petunjuk

Ada 24 soal utama, empat poin setiap soal, total 96. Empat tantangan opsional berada setelah soal utama. Nyatakan ukuran matriks saat relevan. Pada soal invers, verifikasi dua sisi atau gunakan pembuktian yang memang menjamin keduanya.

## 2. Soal utama

### A — Ukuran, operasi dan perkalian

1. Misalkan A berukuran 2×3 dan B berukuran 3×4. Tentukan ukuran AB dan apakah BA terdefinisi. Dapatkah A+B dihitung?
2. Diberikan

```math
A=\begin{bmatrix}1&2\\3&4\end{bmatrix},
\quad B=\begin{bmatrix}0&1\\2&0\end{bmatrix}.
```

Hitung AB dan BA. Apakah kedua matriks sama?

3. Untuk

```math
C=\begin{bmatrix}1&2&0\\-1&0&3\end{bmatrix},
\quad D=\begin{bmatrix}2&1\\0&-1\\1&2\end{bmatrix},
```

hitung CD dan DC. Jelaskan perbedaan ukuran.

4. Buktikan asosiativitas $(AB)C=A(BC)$ dari definisi indeks dan penjumlahan berhingga untuk ukuran kompatibel.
5. Untuk

```math
A=\begin{bmatrix}1&2\\3&4\end{bmatrix},
\quad S=\begin{bmatrix}2&0\\0&-1\end{bmatrix},
```

hitung SA dan AS; jelaskan mengapa diagonal kiri mengubah baris sedangkan diagonal kanan mengubah kolom.

6. Buktikan $(AB)^T=B^TA^T$ untuk A m×n dan B n×p.

### B — Struktur aljabar dan pembatasan identitas

7. Berikan dua matriks nonnol 2×2 dengan AB matriks nol. Apakah A nol atau B nol merupakan akibat dari AB=0?
8. Untuk

```math
N=\begin{bmatrix}0&1&0\\0&0&1\\0&0&0\end{bmatrix},
```

hitung $N^2,N^3$. Jelaskan arti nilpoten dan indeks nilpotensi.

9. Buktikan $(A+B)^2=A^2+AB+BA+B^2$ dan berikan syarat agar bentuk dapat ditulis $A^2+2AB+B^2$.
10. Untuk matriks rectangular A, buktikan $A^TA$ simetris. Buktikan $x^TA^TAx\ge0$ bagi semua x pada domain ukuran yang sesuai.
11. Misal $AB=AC$ untuk matriks kompatibel, A persegi singular. Beri penyangkal yang menunjukkan B tidak harus C.
12. Misal P matriks yang menukar koordinat pertama dan ketiga dalam $\mathbb R^3$. Tulis matriks P, hitung $P^2$ dan jelaskan bagaimana perkalian kiri PA menukar baris A.

### C — Invers dan eliminasi augmented

13. Buktikan invers dua sisi sebuah matriks persegi, jika ada, unik.
14. Cari invers matriks

```math
A=\begin{bmatrix}2&1\\5&3\end{bmatrix}
```

dengan eliminasi pada [A|I]. Verifikasi.

15. Cari invers matriks diagonal $D=\mathrm{diag}(-2,3,1/4)$. Apa yang berubah jika salah satu entri diagonal nol?
16. Tentukan apakah

```math
A=\begin{bmatrix}
1&2&1\\
2&4&2\\
0&1&3
\end{bmatrix}
```

memiliki invers. Beri bukti dari sistem homogen nontrivial atau eliminasi, tanpa memakai determinan.

17. Tuliskan matriks elementer 3×3 yang menambahkan 4 kali baris pertama pada baris ketiga melalui perkalian kiri. Tentukan inversnya; periksa hasil produk.
18. Buktikan bila eliminasi matriks persegi A menghasilkan EA=I, dengan E produk matriks elementer invertibel, maka A invertibel.

### D — Aturan invers dan solusi

19. Buktikan $(AB)^{-1}=B^{-1}A^{-1}$ jika A dan B invertibel. Jelaskan urutan kebalikan.
20. Buktikan $(A^T)^{-1}=(A^{-1})^T$ dan $(cA)^{-1}=c^{-1}A^{-1}$ ketika syarat terpenuhi.
21. Temukan invers matriks upper triangular

```math
U=\begin{bmatrix}1&2&0\\0&1&3\\0&0&2\end{bmatrix}.
```

Gunakan penyelesaian terhadap masing-masing kolom identitas atau eliminasi.

22. Untuk N pada soal 8, temukan invers I+N dengan polinomial berhingga dari N. Periksa bahwa metode tidak perlu pembagian matriks.
23. Buktikan jika A,B,A+B invertibel, maka

```math
(A^{-1}+B^{-1})^{-1}=A(A+B)^{-1}B.
```

24. Untuk A pada soal 14, gunakan invers yang ditemukan untuk menyelesaikan $Ax=(7,19)^T$. Verifikasi pada persamaan awal.

## 3. Tantangan opsional

**T1.** Jika D persegi dan $D^2=I$, buktikan D invertibel. Jika $D^2=0$ dan ukuran matriks n≥1, buktikan D tidak invertibel. Jelaskan hubungan dengan vektor nol.

**T2.** Andaikan A dan B persegi invertibel dan $(AB)^2=A^2B^2$. Buktikan AB=BA. Apakah invertibilitas penting? Beri contoh kegagalan implikasi tanpa invertibilitas.

**T3.** Jika $P$ invertibel dan $B=P^{-1}AP$, buktikan bahwa A invertibel iff B invertibel, serta $B^{-1}=P^{-1}A^{-1}P$ pada kasus invertibel.

**T4.** Andaikan N persegi dengan $N^k=0$ untuk bilangan bulat k≥1. Buktikan

```math
(I-N)^{-1}=I+N+N^2+\cdots+N^{k-1}.
```

Berikan analog untuk I+N dan jelaskan mengapa ini bukan deret tak hingga atau teknik aproksimasi.

## 4. Pembahasan A

**1.** A memiliki tiga kolom, B tiga baris. AB terdefinisi dengan ukuran 2×4. BA memerlukan empat kolom B sama dengan dua baris A, tidak cocok. A+B tidak terdefinisi karena ukurannya berbeda (2×3 dan 3×4).

**2.** Hitung tiap entri sebagai dot baris-kolom:

```math
AB=\begin{bmatrix}4&1\\8&3\end{bmatrix},
\qquad BA=\begin{bmatrix}3&4\\2&4\end{bmatrix}.
```

Berbeda, jadi perkalian matriks tidak komutatif secara umum.

**3.**

```math
CD=\begin{bmatrix}2&-1\\1&5\end{bmatrix},
\qquad
DC=\begin{bmatrix}
1&4&3\\
1&0&-3\\
-1&2&6
\end{bmatrix}.
```

C berukuran 2×3, D berukuran 3×2, maka CD persegi 2×2, DC persegi 3×3. Kedua produk sama-sama sah meskipun ukurannya berbeda. Mereka tidak dapat dikatakan sama.

**4.** Misalkan ukuran A m×n, B n×p, C p×q. Entri ke-i,j

```math
\begin{aligned}
[(AB)C]_{ij}
&=\sum_{k=1}^p \left(\sum_{\ell=1}^n a_{i\ell}b_{\ell k}\right)c_{kj}\\
&=\sum_{\ell=1}^n a_{i\ell}\left(\sum_{k=1}^p b_{\ell k}c_{kj}\right)\\
&=[A(BC)]_{ij}.
\end{aligned}
```

Perubahan urutan penjumlahan berhingga dan asosiativitas perkalian skalar sah. Karena semua entri sama, kedua matriks sama.

**5.** 

```math
SA=\begin{bmatrix}2&4\\-3&-4\end{bmatrix},
\qquad AS=\begin{bmatrix}2&-2\\6&-4\end{bmatrix}.
```

Pada SA, setiap baris A dikalikan entri diagonal S yang sesuai. Pada AS, setiap kolom A dikali entri diagonal S yang sesuai. Ini berasal dari definisi produk dan fakta bahwa entri di luar diagonal S nol.

**6.** Ukuran (AB)^T p×m. Entri (j,i) adalah

```math
[(AB)^T]_{ji}=(AB)_{ij}
=\sum_{k=1}^n a_{ik}b_{kj}.
```

Entri (j,i) pada $B^TA^T$ ialah $\sum_{k=1}^n b_{kj}a_{ik}$, sama karena perkalian skalar komutatif. Maka identitas. Perhatikan bahwa transpose membalik urutan faktor.

## 5. Pembahasan B

**7.** Ambil

```math
A=\begin{bmatrix}1&0\\0&0\end{bmatrix},
\quad B=\begin{bmatrix}0&0\\0&1\end{bmatrix}.
```

Keduanya berbeda dari matriks nol, tetapi AB=0 karena masing-masing mempertahankan arah koordinat yang berbeda. Jadi sifat bilangan real "produk nol ⇒ salah satu faktor nol" tidak selalu berlaku pada matriks.

**8.**

```math
N^2=\begin{bmatrix}0&0&1\\0&0&0\\0&0&0\end{bmatrix},
\qquad N^3=0_{3\times3}.
```

Nilpoten berarti terdapat k positif sehingga $N^k=0$. Indeks nilpotensi adalah k positif terkecil yang memenuhi. Karena $N^2\ne0$ dan $N^3=0$, indeksnya tiga.

**9.** Distribusikan $(A+B)(A+B)=A^2+AB+BA+B^2$. Bentuk $A^2+2AB+B^2$ setara jika $BA=AB$. Karena nonkomutatif secara umum, tidak boleh menggabungkan dua suku campuran tanpa memeriksa kondisi itu.

**10.** Transpose $(A^TA)^T=A^T(A^T)^T=A^TA$, sehingga simetris. Untuk vektor kolom x,

```math
x^TA^TAx=(Ax)^T(Ax)=\sum_i[(Ax)_i]^2\ge0.
```

Kesamaan nol iff Ax=0, bukan otomatis x=0 bila A mempunyai kernel nontrivial. Jadi positive semidefinite, belum tentu positive definite.

**11.** Ambil A=diag(1,0), B=I, C=diag(1,0). AB=A dan AC=A, tetapi B≠C. Pembatalan A gagal karena A singular.

**12.**

```math
P=\begin{bmatrix}0&0&1\\0&1&0\\1&0&0\end{bmatrix}.
```

Akibatnya $P(x_1,x_2,x_3)^T=(x_3,x_2,x_1)^T$. Jika diterapkan dua kali, urutan kembali semula, sehingga $P^2=I$. Perkalian kiri PA untuk matriks dengan tiga baris mengambil baris ketiga A menjadi pertama, mempertahankan baris kedua, dan baris pertama menjadi ketiga.

## 6. Pembahasan C

**13.** Andaikan B dan C invers dua sisi dari A. Maka BA=I dan AC=I. Dengan asosiativitas,

```math
B=BI=B(AC)=(BA)C=IC=C.
```

Maka invers unik.

**14.** Bentuk augmented:

```math
\left[\begin{array}{cc|cc}
2&1&1&0\\
5&3&0&1
\end{array}\right].
```

Operasi $R_2\leftarrow R_2-2R_1$ memberi baris kedua $(1,1|-2,1)$. Tukar baris, lalu $R_2\leftarrow R_2-2R_1$ (menggunakan urutan baru):

```math
\left[\begin{array}{cc|cc}
1&1&-2&1\\
0&-1&5&-2
\end{array}\right].
```

Skalakan R₂ dengan -1, lalu $R_1\leftarrow R_1-R_2$:

```math
\left[\begin{array}{cc|cc}
1&0&3&-1\\
0&1&-5&2
\end{array}\right].
```

Jadi $A^{-1}=\begin{bmatrix}3&-1\\-5&2\end{bmatrix}$. Periksa:

```math
AA^{-1}=\begin{bmatrix}6-5&-2+2\\15-15&-5+6\end{bmatrix}=I.
```

Perkalian arah balik juga memberi I. Karena operasi baris reversibel telah memberi EA=I dengan E invertibel, bukti dari soal 18 juga menjamin dua sisi.

**15.** Invers diagonal mengambil kebalikan setiap entri diagonal, sehingga $D^{-1}=\mathrm{diag}(-1/2,1/3,4)$. Bila entri ke-i nol, $De_i=0$ untuk vektor standar $e_i\ne0$. Jika invers ada, mengalikan $D^{-1}$ memberi $e_i=0$, kontradiksi. Jadi matriks diagonal dengan salah satu nol singular.

**16.** Persamaan kedua dua kali pertama. Dalam sistem homogen, baris ketiga memberi $x_2=-3x_3$. Baris pertama memberi $x_1= -2x_2-x_3=5x_3$. Pilih $x_3=1$, solusi nontrivial $(5,-3,1)^T$. Jika A inversibel, $Ax=0$ akan memaksa x=0, kontradiksi. Jadi tidak memiliki invers.

**17.** Matriks elementer

```math
E=\begin{bmatrix}1&0&0\\0&1&0\\4&0&1\end{bmatrix}.
```

Pada perkalian kiri EA, baris ketiga menjadi 4R₁+R₃. Operasi invers mengurangkan 4 kali baris pertama dari ketiga, sehingga

```math
E^{-1}=\begin{bmatrix}1&0&0\\0&1&0\\-4&0&1\end{bmatrix}.
```

Kedua produk E dengan matriks ini menghasilkan I; entri luar diagonal (3,1) saling hapus.

**18.** Karena E produk matriks invertibel, E invertibel. Dari EA=I, kalikan kiri dengan E⁻¹: A=E⁻¹. Maka A invertibel dan A⁻¹=E. Tidak ada asumsi awal A invertibel, sehingga argumen tidak sirkular.

## 7. Pembahasan D

**19.** Perkalian dalam kedua arah:

```math
(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=I,
\quad
(B^{-1}A^{-1})(AB)=B^{-1}(A^{-1}A)B=I.
```

Jadi $B^{-1}A^{-1}$ merupakan invers dua sisi. Kita membatalkan B lebih dahulu dari kanan produk AB, lalu A.

**20.** Dari AA⁻¹=I dan A⁻¹A=I, ambil transpose:

```math
(A^{-1})^TA^T=I,\qquad A^T(A^{-1})^T=I.
```

Maka $(A^T)^{-1}=(A^{-1})^T$. Untuk c≠0, $(cA)(c^{-1}A^{-1})=AA^{-1}=I$ dan produk terbalik juga I. Jika c=0 atau A singular, rumus tidak mempunyai hipotesis yang diperlukan.

**21.** Kolom ke-j invers adalah solusi Ux=e_j. Karena U upper triangular, substitusi balik dapat dikerjakan:

- Untuk e₁, $2x_3=0$, $x_2+3x_3=0$, $x_1+2x_2=1$: $(1,0,0)^T$.
- Untuk e₂, $x_3=0$, $x_2=1$, $x_1=-2$: $(-2,1,0)^T$.
- Untuk e₃, $x_3=1/2$, $x_2=-3/2$, $x_1=3$: $(3,-3/2,1/2)^T$.

Maka

```math
U^{-1}=\begin{bmatrix}
1&-2&3\\
0&1&-3/2\\
0&0&1/2
\end{bmatrix}.
```

Ketiga kolom memeriksa UU⁻¹=I. Karena U memiliki pivot penuh (setiap entri diagonal nonnol), ia invertibel, sehingga dua sisi dijamin.

**22.** N³=0, maka

```math
(I+N)(I-N+N^2)=I+N^3=I.
```

Produk balik sama karena polinomial N saling komutatif. Jadi invers $I-N+N^2$. Tidak membagi oleh N; N bahkan singular. Hasilnya eksak dan berhingga.

**23.** Identitas awal:

```math
B^{-1}(A+B)A^{-1}=B^{-1}+A^{-1}.
```

Ketiga faktor kiri invertibel menurut asumsi. Balik seluruh produk:

```math
(A^{-1}+B^{-1})^{-1}
=A(A+B)^{-1}B.
```

Urutan tidak dapat diacak. Asumsi invertibilitas A+B penting: jika B=−A, keduanya invertibel bila A invertibel tetapi $A^{-1}+B^{-1}=0$.

**24.** 

```math
x=A^{-1}b=
\begin{bmatrix}3&-1\\-5&2\end{bmatrix}
\begin{bmatrix}7\\19\end{bmatrix}
=\begin{bmatrix}2\\3\end{bmatrix}.
```

Periksa $2(2)+3=7$, $5(2)+3(3)=19$. Jadi solusi benar dan unik.

## 8. Pembahasan tantangan

**T1.** D²=I berarti D sendiri invers dua sisi D. Jika D²=0 dan D invertibel, kalikan D⁻¹ di kiri untuk memperoleh D=0, yang tidak invertibel bila n≥1. Atau D invertibel akan membuat D² invertibel, sedangkan matriks nol mengirim setiap vektor ke nol, termasuk vektor nonnol.

**T2.** Dari ABAB=AABB, kalikan kiri A⁻¹ dan kanan B⁻¹ sehingga BA=AB. Kedua operasi pembatalan membutuhkan invers.

Tanpa hipotesis, ambil $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ dan $B=\begin{bmatrix}1&0\\0&0\end{bmatrix}$. Maka AB=0, BA=A≠0, tetapi $(AB)^2=0=A^2B^2$ karena A²=0. Jadi invertibilitas penting.

**T3.** Jika A invertibel, susun kandidat $C=P^{-1}A^{-1}P$. Maka

```math
BC=P^{-1}AP P^{-1}A^{-1}P=I,\qquad
CB=P^{-1}A^{-1}PP^{-1}AP=I.
```

Jadi B invertibel dengan invers C. Sebaliknya, jika B invertibel, A=PBP⁻¹ merupakan produk invertibel, sehingga A invertibel. Ini membuktikan ekuivalensi.

**T4.** Definisikan $S=I+N+\cdots+N^{k-1}$. Karena S polinomial N, S dan N komutatif. Maka

```math
(I-N)S=S(I-N)=I-N^k=I.
```

S adalah invers. Untuk I+N, gantikan N dengan −N: invers $I-N+N^2-\cdots+(-1)^{k-1}N^{k-1}$. Semua suku berhenti karena pangkat k nol. Ini perhitungan eksak berhingga, tidak memerlukan limit atau konvergensi.

## 9. Gerbang penguasaan dan sumber

Minimal 77/96, minimal 17/24 tiap kelompok. Bila kurang pada A, ulangi bentuk matriks, indeks dan reversal transpose. Bila B salah, ulangi nonkomutativitas, nilpotensi dan syarat pembatalan. Bila C atau D salah, ulangi pembuktian bahwa setiap operasi kiri invertibel, dan periksa urutan invers produk.

Sumber aktual R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip 15 Agustus 2023, Ch2 §§2.1–2.3 hlm.39–62 (PDF45–68); semua keluarga operasi matriks, inverse/elementary matrices, identitas inverse, produk tidak komutatif, nilpotent finite inverse, matrix shape dan kombinasi faktor diperiksa. LU dan pivoting dilanjutkan pada LA03; determinant dan teori eigen akan datang kemudian. Soal, pembahasan dan penyangkal di evaluasi ini ditulis baru.

[Kembali ke peta Linear Algebra](README.md).
