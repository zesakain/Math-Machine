# Bab LA 8.1 C — Evaluasi produk dalam, ortogonalitas dan proyeksi

Sebelumnya, arah dan panjang vektor sudah muncul dari geometri. Sekarang kita menggunakan produk dalam untuk membuktikan independensi, penguraian ruang, pencarian jarak terdekat, dan syarat keberadaan solusi melalui ruang orthogonal.

Evaluasi ini membedakan vektor proyeksi, komponen bertanda, dan panjang. Ia juga menguji peran domain/codomain dalam kernel transpose dan ruang kolom.

## 1. Petunjuk

Ada 24 soal utama, masing-masing empat poin, total 96. Empat tantangan terpisah tidak masuk nilai utama. Periksa vektor nol ketika menormalkan, menentukan sudut, atau menggunakan formula proyeksi. Dalam pembuktian kesetaraan subruang, tunjukkan dua arah.

## 2. Soal utama

### A — Dot product, norma, sudut dan proyeksi garis

1. Untuk $u=(1,2,2)^T$ dan $v=(2,-1,2)^T$, hitung dot product, norma kedua vektor dan kosinus sudut di antaranya.
2. Untuk $a=(2,1)^T$ dan $b=(1,3)^T$, cari proyeksi b ke garis span a dan residunya. Buktikan residu orthogonal terhadap a.
3. Untuk $a=(1,0)^T$, $b=(-3,4)^T$, tentukan komponen bertanda b sepanjang arah a, panjang proyeksi, dan vektor proyeksi. Jelaskan perbedaannya.
4. Buktikan ketaksamaan Cauchy–Schwarz pada ruang Euclidean real dengan menggunakan norma residu proyeksi. Nyatakan kondisi kesamaan termasuk vektor nol.
5. Gunakan Cauchy–Schwarz untuk membuktikan ketaksamaan segitiga norma Euclidean.
6. Tentukan vektor unit searah $u=(2,-2,1)^T$. Apakah vektor nol dapat dinormalisasi? Mengapa?

### B — Basis orthogonal dan proyeksi subruang

7. Periksa bahwa $u_1=(1,1,0)^T$, $u_2=(1,-1,0)^T$, $u_3=(0,0,2)^T$ merupakan basis orthogonal $\mathbb R^3$ tetapi bukan orthonormal.
8. Cari koordinat $v=(3,1,4)^T$ dalam basis soal 7 dengan formula produk dalam.
9. Subruang W=span$\{(1,1,0)^T,(0,0,1)^T\}$. Cari proyeksi orthogonal dari $x=(3,1,2)^T$ ke W dan jarak x ke W.
10. Untuk W soal 9, temukan basis W⊥. Verifikasi bahwa x−proj_W(x) berada dalam W⊥.
11. Buktikan bahwa W⊥ merupakan subruang. Buktikan $W\cap W^\perp=\{0\}$.
12. Jika $p\in W$ dan $x-p\perp W$, buktikan p adalah satu-satunya titik W terdekat ke x. Jelaskan mengapa kedua kondisi diperlukan.

### C — Ruang kolom, null transpose dan Fredholm

13. Buktikan $C(A)^\perp=N(A^T)$ untuk matriks real m×n.
14. Misalkan $A=\begin{bmatrix}1&2\\2&4\end{bmatrix}$. Temukan basis N(Aᵀ). Gunakan orthogonality untuk memeriksa konsistensi $Ax=(3,6)^T$ dan $Ax=(3,5)^T$.
15. Misal $B=\begin{bmatrix}1&0\\0&1\\1&1\end{bmatrix}$. Cari basis N(Bᵀ), kemudian periksa konsistensi $Bx=(1,2,3)^T$ dan $Bx=(1,2,4)^T$. Jika konsisten, nyatakan solusinya.
16. Jelaskan mengapa matriks persegi singular tidak bisa memiliki solusi unik untuk satu ruas kanan yang konsisten; kaitkan dengan alternatif Fredholm.
17. Untuk $W$ subruang dalam $\mathbb R^n$, buktikan $W^{\perp\perp}=W$ menggunakan penguraian orthogonal.
18. Misalkan $A$ m×n. Buktikan $(N(A))^\perp=C(A^T)$ dan jelaskan ambient space masing-masing.

### D — Gram, pembuktian dan kondisi

19. Untuk $v_1=(1,1,0)^T,v_2=(1,0,1)^T$, bentuk matriks Gram G. Hitung determinannya dan jelaskan apakah kedua vektor independen.
20. Untuk $w_1=(1,2,0)^T,w_2=(2,4,0)^T$, temukan Gram matrix. Mengapa determinant nol?
21. Buktikan untuk A real, matriks $A^TA$ invertibel iff kolom-kolom A independen.
22. Misalkan u,v nonnol dan orthogonal. Buktikan u,v independen dan bahwa $\|u+v\|^2=\|u\|^2+\|v\|^2$.
23. Jika basis suatu subruang terdiri dari vektor b₁,b₂ yang tidak orthogonal, apakah kita boleh memakai formula proyeksi sebagai jumlah $\frac{x\cdot b_i}{\|b_i\|^2}b_i$? Buat penyangkal pada $\mathbb R^2$.
24. Buktikan untuk peta matriks real A kompatibel, $(Ax)\cdot y=x\cdot(A^Ty)$. Sebutkan ukuran x,y dan alasan transpose muncul.

## 3. Tantangan opsional

**T1.** Misalkan W berdimensi r dan subruang dari $\mathbb R^n$. Dengan basis orthonormal W, buktikan setiap x memiliki penguraian unik x=p+q dengan p∈W dan q∈W⊥. Kemudian buktikan dim W⊥=n−r.

**T2.** Untuk vektor v₁,…,vₖ dalam $\mathbb R^n$ (k≤n), definisikan Gram matrix G dengan $G_{ij}=v_i\cdot v_j$. Buktikan G positive semidefinite, dan positive definite iff keluarga independen. Jelaskan juga G singular iff keluarga dependen.

**T3.** Buktikan luas jajargenjang u,v dalam $\mathbb R^n$ (n≥2) adalah

```math
\sqrt{\|u\|^2\|v\|^2-(u\cdot v)^2}
```

dengan mendefinisikan tinggi melalui residu proyeksi. Hubungkan kuadrat luas dengan determinant Gram 2×2. Tangani kasus u=0.

**T4.** Misalkan W subruang, p adalah proyeksi orthogonal x ke W. Buktikan $\|p\|\le\|x\|$ dengan kesamaan iff x∈W, dan buktikan operator proyeksi tersebut linear.

## 4. Pembahasan A

**1.** Dot product $2-2+4=4$. Norma u dan v masing-masing $\sqrt{1+4+4}=3$ dan $\sqrt{4+1+4}=3$. Maka $\cos\theta=4/9$. Kedua vektor nonnol, jadi sudut terdefinisi.

**2.** Koefisien proyeksi $c=(a\cdot b)/(a\cdot a)=(2+3)/(4+1)=1$. Proyeksi p=(2,1)^T. Residu $r=b-p=(-1,2)^T$. Periksa $a\cdot r=-2+2=0$.

**3.** Arah unit a adalah (1,0)^T. Komponen bertanda $b\cdot a=-3$. Vektor proyeksi $p=(-3,0)^T$ dan panjangnya $\|p\|=3$. Nilai −3 menunjukkan arah berlawanan pada garis; panjang geometris tidak negatif.

**4.** Untuk u≠0, letakkan $r=v-(u\cdot v/\|u\|^2)u$. Maka $r\perp u$ dan

```math
0\le\|r\|^2
=\|v\|^2-\frac{(u\cdot v)^2}{\|u\|^2}.
```

Kalikan $\|u\|^2\gt 0$ dan ambil akar nonnegatif untuk memperoleh $|u\cdot v|\le\|u\|\|v\|$. Kesamaan iff r=0, yakni v kelipatan u. Bila u=0 atau v=0, kedua ruas nol dan pasangan dependen. Dengan demikian kondisi kesamaan mencakup semua pasangan dependen.

**5.** 

```math
\begin{aligned}
\|u+v\|^2
&=\|u\|^2+2u\cdot v+\|v\|^2\\
&\le \|u\|^2+2\|u\|\|v\|+\|v\|^2\\
&=(\|u\|+\|v\|)^2.
\end{aligned}
```

Kedua sisi nonnegatif, jadi ambil akar: $\|u+v\|\le\|u\|+\|v\|$. Kesamaan bila salah satu nol atau v kelipatan nonnegatif dari u; Cauchy–Schwarz saja juga mencakup kelipatan negatif, sehingga kita perlu syarat tanda dot product tambahan untuk kesamaan triangle.

**6.** $\|u\|=\sqrt{4+4+1}=3$. Vektor unit searah $u/3=(2/3,-2/3,1/3)^T$. Vektor nol tidak dapat dinormalisasi karena normanya nol, dan setiap skalar kali nol tetap panjang nol, bukan satu.

## 5. Pembahasan B

**7.** Dot silang:
$u_1\cdot u_2=1-1=0$, $u_1\cdot u_3=0$, $u_2\cdot u_3=0$. Ketiganya nonnol. Keluarga orthogonal nonnol independen; tiga vektor independen dalam R³ merupakan basis. Normanya $\sqrt2,\sqrt2,2$, tidak semua satu, jadi bukan orthonormal.

**8.** Koefisien koordinat $\alpha_i=(v\cdot u_i)/(u_i\cdot u_i)$. Untuk v:

```math
\alpha_1=\frac{3+1}{2}=2,\quad
\alpha_2=\frac{3-1}{2}=1,\quad
\alpha_3=\frac{8}{4}=2.
```

Periksa $2(1,1,0)+(1,-1,0)+2(0,0,2)=(3,1,4)$. Koordinatnya (2,1,2)^T dalam basis tersebut, bukan komponen standar.

**9.** Basis W orthogonal. Koefisien pada $(1,1,0)$ adalah $(3+1)/2=2$, pada $(0,0,1)$ adalah 2. Proyeksi p=(2,2,2)^T. Residu x−p=(1,−1,0)^T; jarak $\sqrt2$.

**10.** Vektor q=(a,b,c) berada di W⊥ iff a+b=0 dan c=0, sehingga W⊥=span$(1,-1,0)^T$. Residu soal 9 persis arah tersebut.

**11.** Nol orthogonal terhadap setiap w. Bila x,y di W⊥, setiap w∈W memenuhi $(\alpha x+\beta y)\cdot w=\alpha(x\cdot w)+\beta(y\cdot w)=0$. Maka closure, subruang. Jika z∈W∩W⊥, ia ortogonal terhadap setiap anggota W, termasuk dirinya sendiri. Jadi $\|z\|^2=z\cdot z=0$, maka z=0.

**12.** Untuk sembarang $w\in W$, 

```math
x-w=(x-p)+(p-w).
```

Suku pertama orthogonal terhadap W, suku kedua berada di W. Pythagoras memberi

```math
\|x-w\|^2=\|x-p\|^2+\|p-w\|^2
\ge\|x-p\|^2.
```

Kesamaan iff p=w. Jadi p titik terdekat unik. Jika p tidak di W, ia bahkan bukan kandidat. Jika residu tidak orthogonal, pemisahan Pythagoras tidak berlaku; titik p yang dipilih sembarangan belum pasti terdekat.

## 6. Pembahasan C

**13.** Ambil y∈C(A)⊥. Ia orthogonal terhadap setiap kolom $a_j$ A karena kolom adalah anggota C(A). Komponen j dari Aᵀy adalah $a_j\cdot y$, semua nol. Jadi y∈N(Aᵀ).

Sebaliknya jika Aᵀy=0, y orthogonal terhadap setiap kolom A. Maka untuk semua w∈C(A), $w=\sum_jc_ja_j$, berlaku $y\cdot w=\sum_j c_j y\cdot a_j=0$. Jadi y∈C(A)⊥. Kedua subruang hidup di $\mathbb R^m$.

**14.** Aᵀ=A mengikuti simetri, kernel memenuhi $x+2y=0$. Basis $(-2,1)^T$. Dot dengan b pertama $-2(3)+6=0$, maka konsisten. Solusi $x+2y=3$, parameter bebas. Dot dengan b kedua $-2(3)+5=-1$, tidak nol, maka inkonsisten. Ini syarat keberadaan solusi dari Fredholm/orthogonal complement, berbeda dari ketunggalan.

**15.** Bᵀ berupa matriks 2×3, kernel memenuhi $y_1+y_3=0$, $y_2+y_3=0$, sehingga basis $(-1,-1,1)^T$. Dot dengan $(1,2,3)^T$ adalah -1-2+3=0, maka konsisten; dua baris pertama memberi $x=(1,2)^T$, baris ketiga 3, benar. Untuk $(1,2,4)^T$, dot -1−2+4=1≠0, sehingga tidak konsisten. B memiliki kolom independen; bila konsisten, solusinya unik.

**16.** Matriks persegi singular memiliki setidaknya satu vektor kernel nonnol z. Jika $Ax=b$ konsisten dengan p solusi, setiap $p+tz$ untuk t real juga solusi. Jadi tidak unik. Alternatif Fredholm memisahkan kasus invertibel (solusi unik untuk tiap b) dari singular (nonzero kernel dan syarat b orthogonal terhadap N(Aᵀ); bila syarat terpenuhi, solusi tak hingga).

**17.** Setiap w∈W orthogonal terhadap semua anggota W⊥, sehingga W⊆W⊥⊥. Sebaliknya ambil x∈W⊥⊥. Dari penguraian orthogonal, tulis x=p+q, p∈W,q∈W⊥. Maka x·q=0 karena x∈W⊥⊥, dan p·q=0. Akibatnya q·q=0, jadi q=0. Maka x=p∈W.

**18.** Dari identitas yang dibuktikan pada soal 13, terapkan ke matriks Aᵀ: $C(A^T)^\perp=N((A^T)^T)=N(A)$. Ambil orthogonal complement kedua sisi; karena ruang berhingga, double complement mengembalikan C(Aᵀ). Maka $(N(A))^\perp=C(A^T)$. Keduanya subruang Rⁿ (domain A), bukan Rᵐ.

## 7. Pembahasan D

**19.** 

```math
G=\begin{bmatrix}v_1\cdot v_1&v_1\cdot v_2\\
v_2\cdot v_1&v_2\cdot v_2\end{bmatrix}
=\begin{bmatrix}2&1\\1&2\end{bmatrix}.
```

Det G=4−1=3&gt;0. Karena Gram determinant nonzero iff keluarga independen, kedua vektor independen. Juga dapat dibuktikan langsung: komponen kedua pada $c_1v_1+c_2v_2=0$ memberi c₁=0, komponen ketiga c₂=0.

**20.** $w_1\cdot w_1=5$, $w_1\cdot w_2=10$, $w_2\cdot w_2=20$. Maka $G=\begin{bmatrix}5&10\\10&20\end{bmatrix}$, determinant 100−100=0. Karena $w_2=2w_1$, keluarga dependen, Gram singular.

**21.** Jika kolom A independen, Ax=0 hanya untuk x=0. Bila AᵀAx=0, kalikan xᵀ di kiri:
$x^TA^TAx=\|Ax\|^2=0$, maka Ax=0 dan x=0. Jadi kernel AᵀA trivial; matriks persegi ini invertibel.

Sebaliknya bila A kolom dependen, ada x≠0 dengan Ax=0, sehingga AᵀAx=0. Jadi AᵀA singular. Ekuivalensi terbukti.

**22.** Andaikan $\alpha u+\beta v=0$. Dot dengan u memberi $\alpha\|u\|^2=0$ karena u·v=0. u nonnol, sehingga α=0. Analog dot dengan v memberi β=0. Maka independen. Untuk norma, ekspansi $\|u+v\|^2=\|u\|^2+2u\cdot v+\|v\|^2=\|u\|^2+\|v\|^2$.

**23.** Ambil basis b₁=(1,0)^T, b₂=(1,1)^T dari seluruh R² dan x=(1,0)^T. Formula salah memberi

```math
\frac{x\cdot b_1}{\|b_1\|^2}b_1+
\frac{x\cdot b_2}{\|b_2\|^2}b_2
=(1,0)^T+\tfrac12(1,1)^T=(3/2,1/2)^T.
```

Padahal proyeksi ke seluruh R² harus x sendiri. Formula jumlah proyeksi komponen hanya sah untuk basis orthogonal (atau ketika penyelesaian sistem Gram memberikan koefisien yang benar).

**24.** Jika A m×n, x∈Rⁿ dan y∈Rᵐ. Karena dot product vektor kolom u,v adalah uᵀv,

```math
(Ax)\cdot y=(Ax)^Ty=x^TA^Ty=x\cdot(A^Ty).
```

Aᵀ berukuran n×m, sehingga Aᵀy memang dalam Rⁿ; transpose mengubah aksi pada sisi kanan inner product.

## 8. Pembahasan tantangan

**T1.** Ambil basis orthonormal $u_1,\ldots,u_r$ dari W. Definisikan

```math
p=\sum_{i=1}^r(x\cdot u_i)u_i,\qquad q=x-p.
```

p∈W dan untuk setiap u_j, $q\cdot u_j=x\cdot u_j-(x\cdot u_j)=0$, karena orthonormal. Jadi q orthogonal terhadap seluruh W. Setiap x terurai. Jika x=p₁+q₁=p₂+q₂ dengan kedua komponen benar, selisih p₁−p₂=q₂−q₁ berada di W∩W⊥={0}, jadi unik.

Karena jumlah langsung $\mathbb R^n=W\oplus W^\perp$, basis gabungan dari masing-masing subruang independen dan menjangkau Rⁿ. Jika basis W r buah dan basis W⊥ s buah, maka r+s=n, jadi s=n−r.

**T2.** Susun A kolom vᵢ sehingga G=AᵀA. Untuk koefisien c,

```math
c^TGc=\|Ac\|^2\ge0.
```

Positive definite berarti ketaksamaan ketat untuk c≠0. Itu setara dengan Ac≠0 setiap c nonnol, yaitu keluarga vᵢ independen. Jika ada hubungan linear nontrivial Ac=0, Gc=0 dan G singular. Sebaliknya jika G singular, ada c≠0 dengan Gc=0; gunakan persamaan kuadrat di atas untuk memperoleh Ac=0, jadi keluarga dependen.

**T3.** Jika u≠0, tinggi terhadap alas u ialah norma residu $r=v-\frac{u\cdot v}{\|u\|^2}u$. Luas jajargenjang $\|u\|\|r\|$. Kuadratnya

```math
\|u\|^2\|r\|^2
=\|u\|^2\|v\|^2-(u\cdot v)^2,
```

dari penguraian orthogonal. Ini determinant $\begin{bmatrix}\|u\|^2&u\cdot v\\u\cdot v&\|v\|^2\end{bmatrix}$. Ambil akar nonnegatif. Jika u=0, jajargenjang degenerat luas nol dan ruas kanan juga nol, tanpa membagi dengan norma nol.

**T4.** x=p+q, dengan p∈W,q∈W⊥. Pythagoras $\|x\|^2=\|p\|^2+\|q\|^2$, sehingga $\|p\|\le\|x\|$, kesamaan iff q=0, yaitu x∈W.

Untuk linearitas, ambil penguraian x=p_x+q_x dan y=p_y+q_y. Kombinasi $\alpha x+\beta y=(\alpha p_x+\beta p_y)+(\alpha q_x+\beta q_y)$ adalah penguraian dengan komponen masing-masing W dan W⊥. Keunikan penguraian memberi $\operatorname{Proj}_W(\alpha x+\beta y)=\alpha p_x+\beta p_y$. Jadi proyeksi linear.

## 9. Gerbang penguasaan dan sumber

Ambang 77/96 serta minimum 17/24 tiap kelompok. Bila A kurang, ulangi Cauchy–Schwarz, norma dan makna proyeksi bertanda. Bila B kurang, ulangi basis orthogonal dan residual. Bila C kurang, latihan kembali ukuran ambient space dan dua inklusi pada orthogonal complement. Bila D kurang, ulangi Gram positivity dan bukti independence.

Kredit sumber aktual R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip pengguna 15 Agustus 2023, §§5.1–5.2 hlm.129–143 (PDF135–149) termasuk keluarga latihan. Sifat proyeksi dan vektor geometris di R8 Ch10 sudah diberikan dalam Basic Math, tetapi di sini dipakai pada dimensi umum, subruang, proof, Fredholm dan Gram. Seluruh soal serta pembahasan dibuat baru. Gram–Schmidt dan QR digunakan lebih lanjut pada bab berikutnya.

[Kembali ke peta Linear Algebra](README.md).
