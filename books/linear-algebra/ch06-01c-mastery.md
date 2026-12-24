# Bab LA 6.1 C — Evaluasi transformasi linear dan perubahan basis

Satu transformasi dapat memiliki banyak matriks representasi, karena matriks selalu bergantung pada pilihan koordinat. Tujuan evaluasi ini adalah membedakan objek geometris, koordinat vektor, matriks operator, serta perubahan basis. Kita juga akan menguji kapan suatu translasi atau peta affine dapat dituliskan sebagai matriks homogen.

## 1. Petunjuk

Ada 24 soal utama, masing-masing empat poin, total 96. Tulis domain dan codomain saat menyebut pemetaan; tulis basis input dan output ketika menghitung representasi. Untuk komposisi, perhatikan transformasi mana yang dilakukan pertama kali.

## 2. Soal utama

### A — Pemetaan dan representasi standar

1. Buktikan fungsi $T:\mathbb R^2\to\mathbb R^2$, $T(x,y)=(2x+y,x-y)$ adalah linear dan temukan matriks standarnya.
2. Apakah $S(x,y)=(2x+y+1,x-y)$ linear? Buktikan jawaban dengan satu syarat yang gagal.
3. Diketahui pemetaan linear $L:\mathbb R^3\to\mathbb R^2$ dengan $L(e_1)=(1,0)^T$, $L(e_2)=(2,1)^T$, $L(e_3)=(0,1)^T$. Tentukan L(x,y,z) serta matriks standar.
4. Untuk pemetaan soal 3, cari basis kernel dan image. Apakah injektif, surjektif atau keduanya?
5. Buktikan setiap pemetaan linear ditentukan secara unik oleh nilai-nilainya pada basis domain.
6. Beri contoh fungsi $T:\mathbb R^2\to\mathbb R$ yang memenuhi T(0)=0 tetapi tidak linear; periksa kegagalan salah satu aksioma.

### B — Basis input dan output berbeda

Gunakan transformasi T pada soal 1. Ambil basis terurut $\mathcal B=(v_1,v_2)$ dengan $v_1=(1,1)^T$, $v_2=(1,-1)^T$, dan basis standar $\mathcal E$.

7. Hitung matriks P yang mengubah koordinat $\mathcal B$ menjadi koordinat standar. Hitung inversnya.
8. Cari $[T]_{\mathcal E\leftarrow\mathcal B}$, matriks T dari koordinat input $\mathcal B$ ke output standar.
9. Cari $[T]_{\mathcal B\leftarrow\mathcal B}$ dan verifikasi dengan satu vektor jika koordinat masuk $(2,1)^T$.
10. Jika basis output diganti $\mathcal W=(e_2,e_1)$, cari $[T]_{\mathcal W\leftarrow\mathcal B}$. Apa beda dengan hasil soal 8?
11. Buktikan rumus umum $[T]_{\mathcal W\leftarrow\mathcal B}=Q^{-1}AP$ jika A adalah matriks standar T, P,Q masing-masing mengubah basis input dan output ke standar.
12. Mengapa menggunakan AP saja dapat salah ketika seseorang menyebutnya "matriks transformasi dalam basis baru" tanpa menyebut basis output?

### C — Similarity dan transformasi geometris

13. Buktikan matriks yang similar mempunyai rank, trace dan determinan yang sama, asalkan matriks transisi invertibel.
14. Tulis matriks refleksi terhadap sumbu x dan rotasi 90° berlawanan arah jarum jam pada $\mathbb R^2$. Hitung komposisi refleksi lalu rotasi, dan rotasi lalu refleksi. Apakah sama?
15. Untuk $P=\begin{bmatrix}1&2\\0&0\end{bmatrix}$, buktikan $P^2=P$. Cari image dan kernel; apakah ini proyeksi ortogonal?
16. Buktikan jika P adalah endomorfisme dengan P²=P, maka ruang domain adalah jumlah langsung image P dan kernel P.
17. Jika R refleksi linear dengan R²=I, tunjukkan R invertibel dan inversnya R. Apakah setiap matriks dengan R²=I merupakan refleksi ortogonal geometris?
18. Misalkan Q matriks orthogonal dengan QᵀQ=I. Buktikan bahwa Q menjaga hasil kali titik dan norma.

### D — Peta affine, koordinat homogen dan batas

19. Jelaskan perbedaan $T(x)=Mx$ dan $F(x)=Mx+t$, dengan t≠0. Mengapa yang kedua bukan linear?
20. Tuliskan matriks homogen 3×3 untuk peta affine 2D $F(x)=Rx+t$ dengan R rotasi 90° dan $t=(2,3)^T$. Hitung hasil pada titik $(1,2)^T$.
21. Untuk peta yang sama, terapkan matriks homogen pada vektor displacement $(1,2)$ yang direpresentasikan dengan komponen terakhir 0; bandingkan dengan titik.
22. Misalkan $F(x)=Ax+b$ dan $G(x)=Cx+d$ pada ruang dengan ukuran kompatibel. Derivasikan komposisi G∘F dan matriks homogen gabungannya.
23. Buktikan peta affine $F(x)=Ax+b$ dari $\mathbb R^n$ ke dirinya sendiri invertibel iff A invertibel, dan beri rumus invers.
24. Beri contoh dua matriks yang similar tetapi tidak sama, dan jelaskan makna keduanya sebagai representasi operator yang sama pada basis berbeda. Jangan menyatakan keduanya memiliki semua komponen vektor eigen yang sama.

## 3. Tantangan opsional

**T1.** Misalkan dua pemetaan linear S,T dari V ke W mempunyai nilai sama pada setiap vektor basis B dari V. Buktikan S=T. Lalu jelaskan bagaimana hal itu memungkinkan kita mendefinisikan peta linear dari pemberian citra basis sembarang.

**T2.** Untuk P²=P, buktikan operator $I-P$ juga idempotent, dengan $\operatorname{im}(I-P)=\ker P$ dan $\ker(I-P)=\operatorname{im}P$.

**T3.** Misalkan suatu matriks 2×2 nyata M menjaga norma setiap vektor. Buktikan MᵀM=I tanpa menguji vektor tak hingga satu per satu. Gunakan identitas polarisasi atau vektor standar dan jumlahnya.

**T4.** Derivasikan bentuk matriks homogen invers untuk peta affine invertibel 3D $F(x)=Ax+b$. Jelaskan bahwa matriks homogen di tipe ini berbeda dari transformasi perspektif umum, terutama peran komponen terakhir.

## 4. Pembahasan A

**1.** Untuk dua vektor u,v dan skalar α,β, setiap komponen T(αu+βv) adalah gabungan linear koordinat. Mendistibusikan menunjukkan $T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)$. Kolom standar T(e₁)=(2,1)^T dan T(e₂)=(1,−1)^T. Jadi

```math
A=\begin{bmatrix}2&1\\1&-1\end{bmatrix}.
```

**2.** S(0,0)=(1,0)≠0. Setiap pemetaan linear mengirim nol ke nol (karena T(0)=T(0+0)=2T(0)). Jadi S bukan linear; ia peta affine.

**3.** Karena $(x,y,z)^T=xe_1+ye_2+ze_3$, linearitas memberi $L(x,y,z)=(x+2y,y+z)^T$. Matriks standar

```math
\begin{bmatrix}1&2&0\\0&1&1\end{bmatrix}.
```

Ukuran 2×3, memetakan real tiga dimensi ke real dua dimensi.

**4.** Kernel memenuhi x+2y=0 dan y+z=0. Ambil y=t, x=−2t,z=−t; basis kernel $(-2,1,-1)^T$, dimensi 1. Kolom pertama $(1,0)^T$ dan ketiga $(0,1)^T$ menjangkau codomain, sehingga image = $\mathbb R^2$ dan surjektif. Kernel nonzero, maka tidak injektif.

**5.** Setiap x memiliki representasi unik $x=\sum_i c_i v_i$ dalam basis. Linearitas memberi $T(x)=\sum_i c_iT(v_i)$. Jadi nilai pada basis menentukan nilai pada setiap vektor secara unik.

**6.** $T(x,y)=x^2$ memberi T(0,0)=0, tetapi T(2,0)=4 sedangkan 2T(1,0)=2. Homogenitas skalar gagal; pemetaan tidak linear.

## 5. Pembahasan B

**7.** Susun vektor basis sebagai kolom:

```math
P=\begin{bmatrix}1&1\\1&-1\end{bmatrix},
\qquad P^{-1}=\frac12\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
```

Perkalian PP⁻¹=I. Jika c adalah koordinat dalam B, vektor standar x=Pc.

**8.** Setiap kolom representasi ini adalah T(v_i) dalam standar. 

```math
AP=\begin{bmatrix}2&1\\1&-1\end{bmatrix}
\begin{bmatrix}1&1\\1&-1\end{bmatrix}
=\begin{bmatrix}3&1\\0&2\end{bmatrix}.
```

Perhatikan bahwa kolom output belum diubah ke koordinat B.

**9.** Untuk input dan output B,

```math
P^{-1}AP=\frac12
\begin{bmatrix}1&1\\1&-1\end{bmatrix}
\begin{bmatrix}3&1\\0&2\end{bmatrix}
=\begin{bmatrix}3/2&3/2\\3/2&-1/2\end{bmatrix}.
```

Koordinat input $(2,1)^T$ merepresentasikan x=2v₁+v₂=(3,1)^T. T(x)=(7,2)^T. Output dalam B adalah $P^{-1}(7,2)^T=(9/2,5/2)^T$. Produk matriks B tadi dengan $(2,1)^T$ juga memberi $(9/2,5/2)^T$.

**10.** Matriks basis output $Q=\begin{bmatrix}0&1\\1&0\end{bmatrix}$, invers sama dengan dirinya. Maka

```math
Q^{-1}AP=\begin{bmatrix}0&2\\3&1\end{bmatrix}.
```

Ia menukar baris representasi AP karena koordinat output W menukar urutan standar. Dengan transformasi sama, matriks dapat berubah sesuai basis yang dipilih.

**11.** Untuk koordinat input c dalam B, vektor standar x=Pc. Pemetaan standar menghasilkan y=Ax=APc. Koordinat output d dalam W memenuhi y=Qd, sehingga d=Q⁻¹APc. Karena berlaku untuk setiap c, matriks representasi adalah $Q^{-1}AP$. Ukuran juga sesuai: bila input berdimensi n dan output m, P n×n, A m×n, Q⁻¹ m×m.

**12.** AP mengubah input koordinat B ke output standar. Jika yang dimaksud representasi operator endomorfisme dalam basis B untuk input dan output, wajib mengubah keluaran kembali dengan P⁻¹. Menulis AP sebagai representasi basis B untuk keduanya salah kecuali kondisi khusus (misalnya P identitas). Selalu tanyakan basis output.

## 6. Pembahasan C

**13.** Misalkan B=P⁻¹AP dengan P invertibel. Perkalian kiri/right invertibel menjaga rank, karena mengubah basis codomain/domain atau tidak menambah/menghapus relasi independen yang relevan. Maka rank B=rank A.

Sifat trace cyclic memberi $\operatorname{tr}(P^{-1}AP)=\operatorname{tr}(PP^{-1}A)=\operatorname{tr}A$. Multiplicativity determinant memberi $\det B=(\det P)^{-1}\det A\det P=\det A$. Ketiganya invariant terhadap similarity.

**14.** Refleksi terhadap sumbu x adalah $F=\begin{bmatrix}1&0\\0&-1\end{bmatrix}$; rotasi 90° CCW adalah $R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$. Refleksi lalu rotasi berarti RF, sedangkan sebaliknya FR:

```math
RF=\begin{bmatrix}0&1\\1&0\end{bmatrix},
\qquad
FR=\begin{bmatrix}0&-1\\-1&0\end{bmatrix}.
```

Keduanya berbeda; komposisi transformasi tidak komutatif secara umum.

**15.** 

```math
P^2=\begin{bmatrix}1&2\\0&0\end{bmatrix}
\begin{bmatrix}1&2\\0&0\end{bmatrix}
=\begin{bmatrix}1&2\\0&0\end{bmatrix}=P.
```

Image adalah sumbu horizontal span $(1,0)^T$. Kernel memenuhi x+2y=0, jadi span $(-2,1)^T$. Kernel tidak orthogonal terhadap image (dot dengan $(1,0)$ ialah −2), sehingga ini proyeksi oblique, bukan orthogonal.

**16.** Untuk tiap vektor v,

```math
v=Pv+(v-Pv).
```

Suku pertama dalam image P. Suku kedua dalam kernel, karena $P(v-Pv)=Pv-P^2v=0$. Maka setiap v terurai. Jika w dalam image dan kernel sekaligus, w=Pu untuk suatu u, sehingga Pw=P²u=Pu=w, tetapi kernel memberi Pw=0, jadi w=0. Dengan perpotongan hanya nol, jumlah langsung dan penguraian unik.

**17.** R²=I menunjukkan R R=I, sehingga R invers dua sisi dirinya sendiri. Tetapi involusi tidak otomatis refleksi ortogonal. Contoh $R=\begin{bmatrix}1&2\\0&-1\end{bmatrix}$ memiliki R²=I, namun kolom tidak orthonormal; R mengirim $(0,1)^T$ ke $(2,-1)^T$ dengan norma berbeda. Ia bisa dipahami sebagai refleksi oblique terhadap subruang tertentu, bukan isometri refleksi Euclidean.

**18.** Untuk u,v,

```math
(Qu)\cdot(Qv)=u^TQ^TQv=u^Tv=u\cdot v.
```

Ambil u=v, memperoleh $\|Qu\|^2=\|u\|^2$ dan kedua norma nonnegatif, jadi norma sama.

## 7. Pembahasan D

**19.** Jika T(x)=Mx, ia linear karena matriks mendistribusikan kombinasi. F(x)=Mx+t dengan t nonnol mengirim nol ke t, sehingga bukan linear. F masih mempertahankan kombinasi affine dengan jumlah koefisien satu, dan disebut peta affine.

**20.** Rotasi 90° R membawa (x,y) ke (-y,x). Representasi homogen:

```math
H_F=
\begin{bmatrix}
0&-1&2\\
1&0&3\\
0&0&1
\end{bmatrix}.
```

Titik $(1,2)$ direpresentasikan $(1,2,1)^T$. Hasil $H_F(1,2,1)^T=(0,4,1)^T$, sesuai rotasi (-2,1) lalu tambah (2,3).

**21.** Displacement $(1,2,0)^T$ menghasilkan $(-2,1,0)^T$. Komponen terakhir 0 menghilangkan kolom translasi; vektor perpindahan hanya berotasi, sedangkan titik mendapat translasi tambahan. Perbedaan penting dalam koordinat homogen affine.

**22.** $G(F(x))=C(Ax+b)+d=CAx+Cb+d$. Pada blok homogen (anggap representasi affine sesuai ukuran),

```math
H_GH_F=
\begin{bmatrix}C&d\\0&1\end{bmatrix}
\begin{bmatrix}A&b\\0&1\end{bmatrix}
=\begin{bmatrix}CA&Cb+d\\0&1\end{bmatrix}.
```

Urutan produk G kali F karena F bekerja dahulu terhadap vektor kolom.

**23.** Jika A invertibel, untuk setiap output y, persamaan Ax+b=y memberi solusi unik x=A⁻¹(y−b). Jadi $F^{-1}(y)=A^{-1}y-A^{-1}b$. Jika A tidak invertibel, ada z≠0 dengan Az=0 (square singular). Maka F(x+z)=A(x+z)+b=F(x) untuk setiap x. Jadi tidak injektif dan tidak punya invers. Ekuivalensi terbukti.

**24.** Ambil $A=\mathrm{diag}(2,3)$ dan P yang menukar basis standar. Maka $P^{-1}AP=\mathrm{diag}(3,2)$ berbeda dari A, tetapi merupakan matriks operator yang sama ketika kedua basis dipertukarkan. Eigenvalue yang sama; vektor eigen dalam koordinat berubah menurut $P^{-1}v$. Vektor geometris dapat sama jika ditafsirkan dalam basis masing-masing; daftar koordinatnya tidak wajib identik.

## 8. Pembahasan tantangan

**T1.** Untuk x dalam V, tulis x=∑ cᵢvᵢ secara unik. Karena S,T linear, $S(x)=\sum_i c_iS(v_i)=\sum_i c_iT(v_i)=T(x)$. Jadi S=T. Sebaliknya, setiap daftar wᵢ dalam W dapat mendefinisikan $T(x)=\sum_i c_iw_i$. Koordinat cᵢ unik, sehingga definisi tidak ambigu; operasi kombinasi linear pada c membuktikan T linear.

**T2.** $(I-P)^2=I-2P+P^2=I-P$. Untuk setiap v, $P(I-P)v=Pv-P^2v=0$, jadi im(I−P)⊆ker P. Jika v dalam ker P, (I−P)v=v, maka v di image. Jadi kesamaan. Jika v dalam ker(I−P), v=Pv, maka v dalam im P. Sebaliknya bila v=Pu, $(I-P)v=Pu-P^2u=0$. Maka kernel (I−P) tepat image P.

**T3.** Norma setiap x dijaga, sehingga $\|Mx\|^2=\|x\|^2$. Secara khusus, untuk vektor standar eᵢ, kolom mᵢ=Meᵢ memiliki norma satu. Untuk i≠j, $\|M(e_i+e_j)\|^2=\|e_i+e_j\|^2=2$. Ekspansi ruas kiri $\|m_i\|^2+\|m_j\|^2+2m_i\cdot m_j=2+2m_i\cdot m_j$, sehingga dot product silang nol. Maka kolom M orthonormal, berarti MᵀM=I.

**T4.** Dalam notasi blok, 

```math
H_F=\begin{bmatrix}A&b\\0&1\end{bmatrix}.
```

Dari invers affine $F^{-1}(y)=A^{-1}y-A^{-1}b$, kandidat matriks homogen

```math
H_F^{-1}=\begin{bmatrix}A^{-1}&-A^{-1}b\\0&1\end{bmatrix}.
```

Perkalian kedua arah menghasilkan identitas blok: bagian kanan atas $-b+b=0$ atau $A^{-1}b-A^{-1}b=0$, bagian kiri atas I. Pada peta affine, baris terakhir [0 0 0 1] mempertahankan komponen homogen: titik w=1 tetap 1, displacement w=0 tetap 0. Transformasi perspektif umum dapat mengubah w sesuai titik; pemulihan koordinat membutuhkan pembagian dengan w jika taknol, tidak sama dengan model affine ini. Teori projective/perspective lanjut di luar Linear Algebra dasar.

## 9. Gerbang penguasaan dan sumber

Ambang 77/96, minimal 17/24 tiap kelompok. Jika A kurang, ulangi definisi linear, domain/codomain, kernel dan image. Jika B kurang, gambar urutan konversi input ke basis standar, aksi matriks, lalu output ke basis pilihan. Jika C kurang, ulangi bukti similarity dan komposisi/struktur image-kernel. Jika D kurang, ulangi perbedaan titik dengan displacement dan syarat invers affine.

Sumber aktual R5a Philip Korman, §5.4 hlm.155–161 (PDF161–167), pendukung §§1.3,2.4–2.5 hlm.18–26,62–76, §§4.1.1/4.3 hlm.107–113,121–128; §5.7 hlm.187–189 untuk notasi basis. R8 Lang–Murrow Ch11–12 telah ditutup pada Basic Math untuk transformasi, isometri dan simetri. Representasi homogeneous coordinates dibangun secara orisinal dari aksi affine dan perkalian blok; bukan klaim bahwa sumber Korman mengajarkan grafika atau sistem projective. Semua contoh dan soal baru.

[Kembali ke peta Linear Algebra](README.md).
