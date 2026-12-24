# Bab LA 4.1 C — Evaluasi basis, subruang, kernel dan rank

Pada bab awal, sistem persamaan terlihat seperti pekerjaan menghilangkan variabel. Sekarang kita dapat melihat struktur yang tersembunyi: mana arah yang benar-benar baru, berapa dimensi ruang, dan berapa derajat kebebasan yang hilang ketika sebuah matriks bekerja.

Evaluasi ini menekankan definisi, argumentasi dan ukuran ruang yang tepat. Jangan menganggap "vektor-vektor berbeda" otomatis independen, atau bahwa setiap himpunan yang mengandung nol otomatis subruang.

## 1. Petunjuk

Ada 24 soal utama dengan empat poin per soal, total 96, serta empat tantangan opsional. Beri alasan ketika menyatakan subruang, independensi, basis, rank atau dimensi. Bila membaca pivot, bedakan kolom matriks asli dari kolom hasil operasi baris.

## 2. Soal utama

### A — Dependensi, span dan subruang

1. Tentukan apakah $(1,2)$ dan $(2,4)$ independen; berikan kombinasi linear nol yang nontrivial.
2. Beri tiga vektor pada $\mathbb R^2$ sedemikian hingga setiap pasangan independen, tetapi ketiganya dependen. Jelaskan.
3. Buktikan himpunan vektor yang memuat vektor nol pasti dependen. Jika himpunan hanya berisi vektor nol, apakah ia basis dari ruang nol?
4. Buktikan bila pasangan u,v independen, dan w tidak berada dalam span u,v, maka ketiganya independen.
5. Tentukan apakah $W=\{(x,y,z):x+2y-z=0\}$ merupakan subruang dari $\mathbb R^3$. Sebutkan basis dan dimensi.
6. Tentukan apakah $S=\{(x,y):x+y=1\}$ merupakan subruang. Apakah himpunan yang sama setelah ditranslasi ke asal bisa menjadi subruang?

### B — Basis, koordinat dan dimensi

7. Tentukan apakah $T=\{(x,y):xy=0\}$ merupakan subruang. Berikan u,v anggota T yang jumlahnya tidak termasuk T.
8. Buktikan bahwa span suatu himpunan vektor adalah subruang terkecil yang memuat himpunan tersebut.
9. Untuk $u=(1,1,0)^T,v=(0,1,1)^T,w=(1,2,1)^T$, tentukan basis bagi span ketiganya.
10. Jika B adalah basis yang terurut, buktikan representasi koordinat setiap vektor unik. Apa yang berubah jika urutan basis dipertukarkan?
11. Cari koordinat $(5,1)^T$ dalam basis $B=((1,1)^T,(2,-1)^T)$. Lakukan pemeriksaan rekonstruksi.
12. Buktikan himpunan independen pada ruang berdimensi n yang memiliki tepat n vektor merupakan basis.

### C — Kernel, ruang kolom dan rank

Untuk soal 13–17, gunakan matriks

```math
A=\begin{bmatrix}
1&2&0&3\\
0&1&1&2\\
1&3&1&5
\end{bmatrix}.
```

13. Reduksi A ke RREF dan temukan kolom pivot.
14. Berikan basis dan dimensi N(A).
15. Berikan basis C(A) dengan menggunakan kolom matriks asli, lalu tentukan dimensi ruang kolom.
16. Ekspresikan kolom ketiga dan keempat dari A sebagai kombinasi linear kolom pivot.
17. Berikan basis ruang baris menggunakan RREF. Periksa rank-nullity.
18. Buktikan mengapa hubungan dependensi antar kolom asli tetap sama setelah matriks dikalikan di kiri oleh hasil kali matriks elementer invertibel.

### D — Rank, ukuran dan kontra-contoh

19. Misalkan A berukuran 4×6 dengan rank 4. Tentukan nullity dan apakah Ax=b konsisten bagi setiap $b\in\mathbb R^4$. Apakah solusinya unik?
20. Misalkan B berukuran 5×3 dengan rank 3. Tentukan kernel B. Apakah B surjektif dari $\mathbb R^3$ ke $\mathbb R^5$?
21. Ambil $N=\begin{bmatrix}0&1\\0&0\end{bmatrix}$. Hitung N(N) (kernel N) dan C(N), serta N(N²). Apakah kernel dan ruang kolom bisa berpotongan nontrivial? Apakah kernel kuadrat dapat lebih besar?
22. Buktikan $\operatorname{rank}(AB)\le\operatorname{rank}(A)$ untuk matriks yang ukuran perkaliannya kompatibel.
23. Beri contoh matriks A,B nonnol 2×2 dengan rank masing-masing satu tetapi rank AB nol. Kemudian beri contoh lain dengan rank AB satu.
24. Buktikan untuk matriks m×n bahwa jumlah dimensi kernel dan dimensi ruang kolom adalah n menggunakan variabel bebas serta pivot.

## 3. Tantangan opsional

**T1.** Andaikan v₁,…,vₖ bebas linear. Definisikan $w_j=v_1+\cdots+v_j$ untuk j=1,…,k. Buktikan keluarga w₁,…,wₖ juga independen. Buktikan pula span kedua keluarga sama.

**T2.** Misalkan V ruang berhingga dimensi n, W subruang berdimensi r. Buktikan setiap basis W dapat diperluas menjadi basis V. Apakah r dapat lebih besar dari n?

**T3.** Jika A berukuran m×n dan E invertibel m×m, buktikan N(EA)=N(A), rank(EA)=rank(A), tetapi C(EA) mungkin berbeda dari C(A). Beri contoh perubahan ruang kolom.

**T4.** Untuk matriks A m×n dan B n×p, buktikan $\operatorname{rank}(AB)\le\operatorname{rank}(B)$ dengan menulis basis C(B) dan melihat citranya di bawah A. Gabungkan dengan soal 22.

## 4. Pembahasan A

**1.** Karena $(2,4)=2(1,2)$, kombinasi $2(1,2)-(2,4)=0$ memiliki koefisien tidak semuanya nol. Maka dependen.

**2.** Ambil $u=(1,0)$, $v=(0,1)$, $w=(1,1)$. Setiap pasangan independen sebab tidak ada vektor yang merupakan skalar kelipatan vektor lain pada pasangan tersebut. Namun u+v−w=0 dengan koefisien nontrivial, sehingga ketiganya dependen. Independensi pasangan tidak cukup untuk seluruh keluarga.

**3.** Bila salah satu anggota adalah nol, pilih koefisien satu untuk anggota itu dan nol bagi yang lain. Kombinasi menjadi nol dan koefisien tidak semuanya nol, jadi dependen. Himpunan $\{0\}$ bukan basis ruang nol karena tidak independen. Basis ruang nol adalah keluarga kosong: ia independen secara vakum dan span dari keluarga kosong hanya vektor nol.

**4.** Andaikan $\alpha u+\beta v+\gamma w=0$. Jika $\gamma\ne0$, dapat diselesaikan $w=-(\alpha/\gamma)u-(\beta/\gamma)v$, bertentangan w di luar span u,v. Jadi $\gamma=0$. Karena u,v independen, $\alpha=\beta=0$. Maka semua koefisien nol dan keluarga baru independen.

**5.** W mengandung nol. Jika dua vektor memenuhi x+2y−z=0, jumlahnya juga memenuhi karena operasi penjumlahan linear; begitu pula skalar kali anggota. Jadi W subruang.

Persamaan memberi x=−2y+z. Tetapkan y=s,z=t, maka 

```math
(x,y,z)=s(-2,1,0)+t(1,0,1).
```

Dua vektor arah independen karena komponen y dan z membentuk pola identitas untuk koefisien. Jadi keduanya basis, dimensi 2.

**6.** S tidak mengandung $(0,0)$, sehingga bukan subruang. Ia garis affine. Pilih p=(1,0) yang anggota S. Translasi $S-p=\{(x-1,y):x+y=1\}$ memenuhi $(x-1)+y=0$. Ini garis melalui nol dan merupakan subruang.

## 5. Pembahasan B

**7.** Ambil u=(1,0) dan v=(0,1). Keduanya memenuhi xy=0. Tetapi u+v=(1,1) memberikan xy=1, bukan nol. T tidak tertutup terhadap penjumlahan, sehingga bukan subruang walau mengandung nol.

**8.** Span berisi semua kombinasi linear berhingga dari himpunan generator. Kombinasi dengan seluruh koefisien nol memberikan vektor nol. Jumlah dua kombinasi dapat digabung sebagai kombinasi linear yang sama jenis; perkalian skalar mengubah setiap koefisien dan masih dalam span. Jadi span subruang. Ia memuat setiap generator karena koefisien satu pada generator tersebut dan nol pada yang lain.

Jika U subruang lain memuat semua generator, closure skalar/jumlah memastikan setiap kombinasi linear generator juga di U. Maka span termuat dalam U, sehingga span subruang terkecil yang memuat himpunan.

**9.** $w=u+v$, maka w redundant. Dua vektor u,v independen: dari $\alpha u+\beta v=0$, komponen pertama memberi α=0 dan ketiga β=0. Karena span u,v sama dengan span u,v,w, basis yang dicari ialah $\{u,v\}$.

**10.** Karena B basis, setiap x dapat ditulis sebagai kombinasi linear. Andaikan x=$\sum c_i v_i=\sum d_i v_i$. Pengurangan memberi $\sum(c_i-d_i)v_i=0$. Independensi memaksa $c_i=d_i$ untuk semua i. Jadi koordinat unik.

Jika urutan basis ditukar, vektor geometris x tetap, tetapi urutan komponen koordinat berubah dengan permutasi yang sama. Matriks representasi koordinat harus menghormati urutan basis yang dipilih.

**11.** Cari c,d dengan $c+2d=5, c-d=1$. Kurangkan, $3d=4$, d=4/3; c=7/3. Koordinat

```math
[(5,1)^T]_B=\begin{bmatrix}7/3\\4/3\end{bmatrix}.
```

Periksa $7/3(1,1)+4/3(2,-1)=(15/3,3/3)=(5,1)$.

**12.** Karena ruang berdimensi n, tidak ada keluarga independen yang memiliki n+1 vektor (dibuktikan dalam teorema dimensi). Jika keluarga n independen belum menjangkau seluruh ruang, pilih w di luar spannya. Soal 4 beserta argumen umum append menunjukkan keluarga n+1 tetap independen, kontradiksi. Maka keluarga n independen menjangkau ruang, jadi basis.

## 6. Pembahasan C

**13.** Operasi $R_3\leftarrow R_3-R_1-R_2$ memberi baris nol. Kemudian $R_1\leftarrow R_1-2R_2$:

```math
R=\begin{bmatrix}
1&0&-2&-1\\
0&1&1&2\\
0&0&0&0
\end{bmatrix}.
```

RREF dengan pivot kolom 1 dan 2.

**14.** Untuk Ax=0, sistem ekuivalen R memberi $x_1=2x_3+x_4$, $x_2=-x_3-2x_4$. Tetapkan $x_3=s,x_4=t$:

```math
x=s\begin{bmatrix}2\\-1\\1\\0\end{bmatrix}
+t\begin{bmatrix}1\\-2\\0\\1\end{bmatrix}.
```

Dua vektor independen dari komponen bebas yang membentuk identitas. Maka basis N(A) adalah keduanya dengan dimensi 2.

**15.** Kolom pivot asli adalah $a_1=(1,0,1)^T,a_2=(2,1,3)^T$. Keduanya basis C(A), rank=2. Vektor kolom RREF yang tampak seperti unit standar tidak otomatis mempunyai ruang yang sama dalam koordinat asli.

**16.** Dari RREF, kolom 3 adalah (-2) kolom 1 + kolom 2 dan kolom 4 adalah (-1) kolom 1 + 2 kolom 2. Karena operasi baris invertibel menjaga hubungan linear antar kolom, relasi berlaku pada A asli:

```math
a_3=-2a_1+a_2=(0,1,1)^T,
\quad a_4=-a_1+2a_2=(3,2,5)^T.
```

**17.** Dua baris nonnol RREF $(1,0,-2,-1)$ dan $(0,1,1,2)$ merupakan basis ruang baris: independen dari pivot yang berbeda, menjangkau semua baris R dan ruang baris asli karena row operations reversible. Dimensi ruang baris 2, sama dengan rank kolom. Nullity 2; jumlah 2+2=4, jumlah kolom A.

**18.** Misal E invertibel dan $a_1,\ldots,a_n$ kolom A. Kolom EA adalah $Ea_j$. Jika $\sum c_j a_j=0$, kalikan E memberi $\sum c_j Ea_j=0$. Sebaliknya, jika $\sum c_j Ea_j=0$, karena E linear dan invertibel, kalikan E⁻¹ memberi $\sum c_j a_j=0$. Jadi seluruh himpunan relasi koefisien sama dan sifat independensi subset kolom terjaga.

## 7. Pembahasan D

**19.** Nullity =6−4=2. C(A) subruang $\mathbb R^4$ berdimensi 4, maka sama dengan seluruh $\mathbb R^4$. Jadi sistem konsisten untuk semua b dalam codomain (surjektif). Namun kernel nonzero (dimensi 2), sehingga setiap sistem konsisten memiliki tak hingga solusi, bukan unik.

**20.** Nullity 3−3=0, sehingga kernel hanya nol dan fungsi injektif. C(B) berdimensi 3 di ruang berdimensi 5, jadi bukan seluruh R⁵. Tidak surjektif.

**21.** N mengirim $(x,y)^T$ ke $(y,0)^T$. Kernel terdiri dari $(x,0)^T$ dan ruang kolom terdiri dari $(y,0)^T$. Jadi keduanya sama, yakni span $(1,0)^T$; perpotongan nontrivial. Karena N²=0, N(N²)=seluruh $\mathbb R^2$, lebih besar dari N(N).

**22.** Setiap kolom AB merupakan A dikalikan salah satu kolom B. Maka setiap kolom AB dalam ruang kolom A; setiap kombinasinya juga dalam ruang kolom A. Jadi C(AB)⊆C(A), sehingga dimensi C(AB)≤dimensi C(A), yakni ketaksamaan rank.

**23.** Ambil A=diag(1,0), B=diag(0,1). Keduanya rank satu tetapi AB=0, rank nol. Contoh kedua A=B=diag(1,0), maka AB=diag(1,0), rank satu. Jadi rank AB dapat lebih kecil daripada kedua rank faktor.

**24.** Jika RREF memiliki r pivot dan n−r variabel bebas, pivot asli membentuk basis ruang kolom, sehingga dim C(A)=r. Vektor homogen khusus yang diperoleh dari setiap variabel bebas bernilai satu dan lain nol independen (komponen bebas membentuk identitas) serta menjangkau setiap solusi (nilai bebas menentukan pivot dengan unik). Maka dim N(A)=n−r. Jumlah r+(n−r)=n. Ini bukti rank-nullity dari eliminasi, bukan asumsi jumlah dimensi.

## 8. Pembahasan tantangan

**T1.** Anggap $\sum_{j=1}^k c_jw_j=0$. Karena $w_j=v_1+\cdots+v_j$, koefisien vₖ adalah cₖ, koefisien vₖ₋₁ adalah cₖ₋₁+cₖ, dan umumnya koefisien v_i ialah $\sum_{j=i}^kc_j$. Independensi keluarga v memaksa semua jumlah tersebut nol. Dimulai dari cₖ=0, substitusi mundur memberi cₖ₋₁=0, dan seterusnya semua c_j=0. Maka w independen.

Setiap w kombinasi v, jadi span w termuat dalam span v. Sebaliknya $v_1=w_1$ dan $v_j=w_j-w_{j-1}$ untuk j≥2. Maka setiap v dalam span w dan kedua span sama.

**T2.** Basis W independen juga dalam V, karena hubungan linear yang sama. Jika belum menjangkau V, pilih satu vektor dari V di luar span; hasil append tetap independen. Ulang selama masih belum menjangkau. Tidak mungkin memiliki lebih dari n vektor independen dalam V, jadi proses berhenti paling lambat ketika terdapat n anggota dan menjangkau V. Hasilnya basis V yang memuat basis awal W. Dengan demikian r≤n; r&gt;n bertentangan dengan batas jumlah independen.

**T3.** Untuk setiap x, $EAx=0$ iff $Ax=0$ karena E invertibel. Maka kernel sama. Rank-nullity memberi rank(EA)=rank(A) karena keduanya mempunyai jumlah kolom sama dan nullity sama.

Contoh ruang kolom berubah: ambil $A=\begin{bmatrix}1\\0\end{bmatrix}$ dan $E=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. C(A) sumbu horizontal; EA adalah $(0,1)^T$, jadi C(EA) sumbu vertikal. Dimensi sama, subruang berbeda.

**T4.** Misal C(B) punya basis $w_1,\ldots,w_r$, dengan r=rank(B). Setiap kolom B adalah kombinasi linear basis itu. Maka setiap kolom AB merupakan kombinasi linear $Aw_1,\ldots,Aw_r$. Keluarga r tersebut menjangkau C(AB) (bahkan citra ruang C(B)), meskipun beberapa hasil A dapat nol atau dependen. Jadi dim C(AB)≤r. Gabungkan soal 22:

```math
\operatorname{rank}(AB)\le
\min(\operatorname{rank}(A),\operatorname{rank}(B)).
```

Kesamaan tidak selalu terjadi (lihat soal 23).

## 9. Gerbang penguasaan

Ambang 77/96, minimum 17/24 kelompok. Jika A gagal, ulangi definisi dependensi dan subruang. Jika B gagal, ulangi basis dan bukti dimensi. Jika C gagal, kerjakan lagi perbedaan ruang baris dan kolom serta basis dari RREF. Jika D gagal, ulangi rank-nullity, domain/codomain, dan kondisi full rank.

Kredit sumber aktual: R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip unggahan 15 Agustus 2023, §1.5 hlm.31–38 (PDF37–44), §§2.4–2.5 hlm.62–76 (PDF68–82). Sumber lengkap pada rentang ini dibaca aktual termasuk keluarga latihan; pembuktian basis existence, ukuran dimensi, ruang nol, dan rank baris dari eliminasi diperjelas di naskah. Semua soal di evaluasi ini orisinal, dengan contoh yang berbeda dari teks sumber.

Berikutnya determinan akan menyediakan invariant numerik untuk matriks persegi dan membantu membaca orientasi, invertibilitas serta perubahan volume.

[Kembali ke peta Linear Algebra](README.md).
