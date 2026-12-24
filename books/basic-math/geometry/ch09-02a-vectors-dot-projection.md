# Bab 9.2 A — Vektor, operasi koordinat, produk skalar, dan proyeksi

**Sumber:** R8 Bab 10 §§1–4 hlm. 295–312 sampai heading §5; R1 Bab 9 §2 hlm. 218–228 sampai sebelum §3. Konsep posisi dan perpindahan dipisahkan, termasuk koreksi bangun parallelogram subtraction dan contoh kecepatan angin. Persamaan garis/bidang 3D menjadi tahap berikut; pengenalan dot product nD di sini tidak menutup R8 §10.6 sebelum latihan lengkapnya.

## 1. Titik, arah, dan vektor

Titik P adalah posisi pada suatu sistem koordinat. Vektor terletak $\overrightarrow{PQ}$ mempunyai pangkal P dan ujung Q, dengan perpindahan bebas Q−P. Jika P=(2,1),Q=(5,3), perpindahan (3,2); jika M=(−1,7),N=(2,9), perpindahan juga (3,2).

Dua panah terletak berbeda tetapi vektor bebas sama. Panjang adalah jarak titik ujung $\sqrt{3^{2}+2^{2}}=\sqrt{13}$. Dalam pembahasan R1/R8, titik yang direpresentasikan oleh koordinat sering disebut vektor dari titik asal; kita mengikuti notasi komponen tetapi tidak menganggap penjumlahan dua posisi sebagai operasi bebas dari pilihan titik asal.
     
| Istilah | Asal | Makna/status |
|---|---|---|
| Vektor | Latin *vector*, pembawa. | Pada tahap ini tuple real yang menyatakan displacement, besaran berarah, atau representasi posisi relatif titik asal. |
| Magnitudo | Latin *magnitudo*, kebesaran. | Panjang/norma tak negatif, bukan komponen bertanda. |
| Resultan | Latin *resultare*, menghasilkan/mantul. | Jumlah vektor dalam model yang mengizinkan superposisi. |
| Skalar | Latin *scala*, tangga/skala. | Satu bilangan real yang mengalikan komponen atau hasil hasil kali titik. |
| Norm | Latin *norma*, aturan/siku. | Panjang vektor dalam model Euclidean. |
| Hasil kali titik | Nama dari tanda titik di antara vektor. | Jumlah hasil kali komponen corresponding, menghasilkan scalar. |
| Ortogonal | Yunani *orthos*, tegak/lurus dan *gōnia*, sudut. | Dalam aljabar hasil kali titik nol; untuk vektor tak nol, tegak lurus geometris. |
| Proyeksi | Latin *proicere*, melempar ke depan. | Komponen vektor sepanjang suatu garis arah, diperoleh melalui kaki tegak lurus. |
| Komponen | Latin *componere*, menyusun. | R1/R8 menyebut koefisien c terhadap vektor referensi B; komponen panjang bertanda berbeda jika B bukan unit. |
| Unit vector | Latin *unitas*, kesatuan. | Vektor yang norm-nya1. |
| Isometri | Yunani *isos*, sama, *metron*, ukuran. | Pemetaan yang mempertahankan jarak setiap pasangan. |
| Invers | Latin *invertere*, membalik. | Pemetaan G yang memenuhi F∘G=G∘F=id. |

## 2. Operasi vektor dan hukum parallelogram

![Jumlah, selisih, serta parallelogram yang sesuai](assets/vector-sums.svg)

Untuk A=(a₁,a₂), B=(b₁,b₂):

```math
A+B=(a_1+b_1,a_2+b_2),\quad -A=(-a_1,-a_2),\quad A-B=(a_1-b_1,a_2-b_2),\quad cA=(ca_1,ca_2).
```

Semua operasi menghasilkan vektor, kecuali hasil kali titik nanti. Misal A=(3,−1), B=(−2,5), A+B=(1,4), A−B=(5,−6). Untuk tuple n dimensi operasi sama per komponen. 3D: (1,4,−2)+(3,−1,5)=(4,3,3), selisih (−2,5,−7).
     
Hukum: komutativitas A+B=B+A, associativity A+(B+C)=(A+B)+C, identitas O=(0,0), additive invers A+(−A)=O. Buktikan tiap komponen memakai hukum bilangan: komponen i dari A+(B+C) adalah $a_i+(b_i+c_i)=(a_i+b_i)+c_i$. Demikian lainnya. Perkalian scalar: $b(cA)=(bc)A$, $(b+c)A=bA+cA$, $c(A+B)=cA+cB$, $1A=A$, $0A=O$. Bukti misal komponen i dari kiri distributivity terakhir $c(a_i+b_i)=ca_i+cb_i$. Juga $cA-cB=c(A-B)$ dari distributivity dan invers. 
     
Secara geometris, dari O ke A, lalu dari A berjalan displacement B, mencapai A+B. Dari O ke B kemudian A juga sama. Jika A,B nonkollinear, empat titik O,A,A+B,B membentuk jajargenjang. Jika one zero atau segaris, konstruksi menjadi degenerat tetapi identitas aljabar masih sah.

Untuk A−B, dari O ke −B, lalu A; jajargenjang O,A,A−B,−B. Atau karena $(A-B)+B=A$, jajargenjang O,B,A,A−B juga sah (jika not segaris). R1 hlm.220–221 dan R8 latihan p300 menyebut O,A,B,A−B tanpa konsisten urutan: empat titik itu memang dapat jadi jajargenjang dalam urutan O,B,A,A−B; O,A,B,A−B bukan urutan keliling dalam umum.

Vektor bebas A−B juga merupakan translasi panah dari B ke A. Misal A=(1,4),B=(3,2), A−B=(−2,2), bukan perubahan dari A ke B (itu B−A).
     
Dengan B≠0, $A+tB$ untuk semua t real adalah garis melalui A dengan arah B. Pilihan t=1,2,3,...,−1,−2,±1/2 hanya sebagian titik di garis. Jika B=0, semua A+tB=A, bukan garis. 
     
**Model angin.** Sumbu x Timur, y Utara. Kecepatan pesawat relatif udara $P=(60,80)$ km/jam, angin velocity relatif ground $W=(20,0)$ km/jam. Model Galilean kecepatan relatif udara + kecepatan medium terhadap ground = velocity ground $P+W=(80,80)$, speed $80\sqrt2$ km/jam dan arah45° timur dari utara. R8 hlm.299 menyebut resultan “gaya” dari besaran speed; jelas kita menggunakan *kecepatan* dengan satuan km/jam, bukan force yang satuannya newton.

Bila force digabung, resultan menentukan acceleration, bukan langsung ground velocity. Jika P relatif ground sudah diketahui, jangan menambahkan wind lagi. Vektor wind “westerly” pada konvensi biasanya datang dari barat, menuju timur; nyatakan tanda komponen.
     
Contoh orientasi heading30° timur utara dengan speed100 dan angin timur15: P=(50,50√3), W=(15,0), ground=(65,50√3); speed $\sqrt{4225+7500}=5\sqrt{469}$ km/jam. Sudut tidak perlu ditebak dari visual; dapat dicari lewat arah dan trigonometri kelak. Ini contoh pedagogis operasi vektor, bukan navigasi empiris. 

## 3. Translasi, refleksi dan hukum pemetaan (R1 §9.2)

$T_A(P)=P+A$, dengan A displacement tetap. Selisih citra $T_A(P)-T_A(Q)=P-Q$, jadi jarak tetap; isometry. Invers $T_A^{-1}=T_{-A}$, karena apply both orders menghasilkan P. Komposisi $T_A\circ T_B(P)=(P+B)+A=P+(A+B)$, jadi $T_{A+B}$. Dalam koordinat, translasi by zero identitas semua titik; jika A≠O, titik tetap P tidak ada (P+A=P gives A=0).
     
Norm $\|A\|=d(O,A)=\sqrt{\sum a_i^{2}}$, $\|cA\|=|c|\|A\|$, $\|-A\|=\|A\|$, $d(A,B)=\|A-B\|=\|B-A\|$. Unit vector dari A≠0 yaitu $\widehat A=A/\|A\|$; norm1 dari penskalaan teorema. Notasi dua garis vertikal A di sumber ditulis $\|A\|$ untuk membedakan nilai mutlak scalar. 

Lingkaran radius r pusat A adalah citra lingkaran pusat O under T_A: jika $\|X\|=r$, citra $Y=X+A$ memenuhi $\|Y-A\|=r$; sebaliknya letakkan X=Y−A. Untuk cakram, ganti = dengan ≤; dalam R³, permukaan bola dan bola analog. Tidak hanya inklusi, sudah terbukti equality of sets melalui kedua arah. 

Refleksi pusat R_Q(P)=Q−(P−Q)=2Q−P. Jika melalui titik asal, R_O(P)=−P. Q titik tengah antara P dan citra, dan displacement from Q berbalik. Selisih citra negative original, norm tetap, sehingga isometry; $R_Q^2(P)=2Q-(2Q-P)=P$, invers sendiri. Titik tetap exactly Q: 2Q−P=P gives P=Q. Komposisi translasi after refleksi: $T_A\circ R_O(P)=A-P=R_{A/2}(P)$. Demikian $R_Q=T_{2Q}\circ R_O$. 
     
Dilatasi positif pusat Q: $F_{r,Q}(P)=Q+r(P-Q)=rP+(1-r)Q$; yaitu $T_{(1-r)Q}\circ F_{r,O}$. Invers $F_{r,O}^{-1}=F_{1/r,O}$ (r>0). Konjugasi (menerapkan pemetaan, operasi, lalu invers dengan urutan yang dinyatakan) 

```math
F_{r,O}\circ T_A\circ F_{r,O}^{-1}(P)=r(P/r+A)=P+rA=T_{rA}(P).
```

Juga $R_O\circ T_A\circ R_O^{-1}(P)=-(-P+A)=P-A=T_{-A}(P)$. Faktor r=0 dikecualikan dari invers. Refleksi melalui x-axis $S_x(x,y)=(x,-y)$ preserves kuadrat jarak karena hanya beda tanda y; titik-titik tetap y=0. Refleksi melalui y-axis $S_y(x,y)=(-x,y)$, titik-titik tetap x=0; masing-masing involution. Untuk lingkaran pusat P, citra under R_Q has pusat $2Q-P$ sama radius: norm of translated displacement preserved. Untuk cakram sama inequality; bukti kebalikan from invers. 
     
3D: semua operasi di atas T_A,R_Q,F_r dan komposisi sama per komponen. Definisikan $S_{xy}(x,y,z)=(x,y,-z)$ refleksi melalui bidang xy; fixed z=0; analogous planes xz,yz. Isometry of R³ jika dan hanya jika semua pair distances preserved; bukti translasi and refleksi pusat unchanged, operations dot-free.

Lingkaran in 3D belongs to bidang; permukaan bola citra by translasi r,A as above. Aksioma abstrak transformasi/isometri lebih lengkap di Bab 10; di sini operasi coordinate yang diminta R1 §9.2 diselesaikan.

Basic vektor-vektor satuan $E_1=(1,0),E_2=(0,1)$; setiap A $a_1E_1+a_2E_2$. Scalar multiples cE1=(c,0), cE2=(0,c). Persegi axis-terselaraskan bawah left A and sisi s>0 titik-titik sudut A,A+sE1,A+sE1+sE2,A+sE2.

Under faktor r>0, new bawah left rA and sisi rs; luas r²s². Persegi panjang lebar w and tinggi h similarly wE1,hE2, luas scaled r²wh. If r negative, pojok order changes, still size |r| and "bawah-left" may no longer be citra of A; no false ordering claim. For 3D unit triple E1,E2,E3 and box rumus sebangun.
     
**Project writing exercise R1:** write full sentences on operations, permukaan bola/bola translations, titik refleksi, invers/komposisi and nD per komponen generalization. R1 exercise 34 refers to volume/mixed dilations in R1 §7.1, already audited in 8.3 A and permukaan bola bukti completed in 9.1; exercises below integrate them. 

## 4. Dot product

For A,B berdimensi sama:

```math
A\cdot B=\sum_i a_i b_i.
```

In 2D A=(3,−2),B=(4,5), dot=12−10=2. Hasil kali titik yields one scalar, not (12,−10), not a titik. Positive, zero, negative mungkin; when A tak nol, self-dot positive. SP1 commutative; SP2 bilinear distribution over addition in both arguments; SP3 scalar factoring; SP4 positive definite ($A\cdot A\ge0$ with equality jika dan hanya jika A=0). Buktikan dari real:

```math
A\cdot(B+C)=\sum a_i(b_i+c_i)=\sum a_ib_i+\sum a_ic_i,
```

```math
(tA)\cdot B=\sum(ta_i)b_i=t\sum a_ib_i=A\cdot(tB).
```

SP1 follows commutative per komponen, SP4 jumlah squares tak negatif and if semua zero then vector zero. This works in 2D, 3D, nD. Not claiming a full abstract dalam product theory covered now.
     
Rumus $\|A\|^{2}=A\cdot A$; write $A^{2}$ as shorthand only if defined, not $A^{3}$ or $A\cdot B\cdot C$, which are type errors because A·B scalar, dot expects two vectors. However $(A\cdot B)C$ is scalar multiplication of C and sah. 
     
Using SP1–SP3:

```math
(A+B)\cdot(A+B)=\|A\|^{2}+2A\cdot B+\|B\|^{2},
```

```math
(A-B)\cdot(A-B)=\|A\|^{2}-2A\cdot B+\|B\|^{2},
```

```math
(A+B)\cdot(A-B)=\|A\|^{2}-\|B\|^{2}.
```

Derivation first: distribute A over two terms and B over two terms; cross terms equal by komutativitas. Second cross terms negative; third cancel. Therefore

```math
\|A+B\|^{2}+\|A-B\|^{2}=2\|A\|^{2}+2\|B\|^{2}.
```

This is jajargenjang law for kuadrat lengths: two diagonals are A+B and A−B (taking O as a pojok), sisi lengths setiap duplicated. Also selisih $\|A+B\|^{2}-\|A-B\|^{2}=4A\cdot B$. 
     
Caution hukum pembatalan: A·B=A·C need not imply B=C. A=(1,0), B=(3,2), C=(3,−5), dot both3. If X⊥A algebraically, A·(B+X)=A·B, so infinitely many contoh for tak nol A in 2D.

## 5. Orthogonality and geometrical meaning

![Dot product zero, equal diagonals and perpendicular directions](assets/vector-orthogonal.svg)

For two tak nol vectors A,B, sinar-sinar OA and OB tegak lurus jika dan hanya jika A is on mediatriks of titik-titik ujung B and −B, which is garis through O tegak lurus B (B≠0). By titik tengah/permukaan bola teorema, $d(A,B)=d(A,-B)$, i.e. $\|A-B\|=\|A+B\|$.

Persegi both (tak negatif), expansion selisih shows jika dan hanya jika 4A·B=0 jika dan hanya jika A·B=0. Conversely follows sama steps. This does not assert zero vector defines a geometris sinar; in algebra, 0 is ortogonal to every vector (0·A=0), but no arah, hence not a proper geometris tegak lurus.
     
Given A=(a,b)≠0, B₀=(-b,a) tegak lurus because dot −ab+ba=0 and $\|B_0\|=\|A\|$. Semua perpendiculars $tB_0$ real; if t=0 zero aljabar, t≠0 geometrical. To show completeness: if a≠0, condition au+bv=0 gives u=−bv/a, t=v/a; if a=0,b≠0 then v=0 and t=−u/b. 
     
Dua vektor yang berpangkal pada titik berbeda, yaitu $Q-P$ dan $N-M$, mempunyai arah tegak lurus jika kedua vektor tak nol dan hasil kali titiknya nol. Membalik urutan kedua ujung suatu vektor mengubah tandanya, tetapi tidak mengubah kesimpulan bahwa hasil kali titik nol.

Contoh: $P=(1,2)$, $Q=(4,6)$, $M=(-2,0)$, $N=(2,-3)$. Vektor perpindahannya:

```math
Q-P=(3,4),\qquad N-M=(4,-3).
```

Keduanya bernorma 5, dan hasil kali titiknya

```math
(3,4)\cdot(4,-3)=12-12=0.
```

Untuk mencari semua titik $N$ dengan pangkal tetap $M$, panjang perpindahan sama dengan $D=(d_x,d_y)\ne0$, dan arah tegak lurus $D$, gunakan $M\pm(-d_y,d_x)$. Ada dua kemungkinan. Jika $D=(3,4)$ dan $M=(2,3)$, titik ujungnya $(-2,6)$ dan $(6,0)$. Jika panjang yang diminta adalah $k>0$, kalikan arah satuan tegak lurus dengan $k$.
     
Sifat-sifat aljabar berikut mengikuti distributivitas hasil kali titik.

Jika $A\cdot B=A\cdot C=0$, maka $A\cdot(B+C)=0$. Jika $A\cdot B=0$, maka $A\cdot(tB)=0$ untuk semua skalar $t$. Namun, secara geometris kita tidak mendefinisikan sudut antara sinar dengan vektor nol. Jadi kasus $t=0$ atau $B+C=0$ memerlukan pembedaan.

Pythagoras secara analitik:

```math
\|A+B\|^2=\|A\|^2+\|B\|^2\quad\Longleftrightarrow\quad A\cdot B=0,
```

yang diperoleh melalui ekspansi kuadrat norma.

Sepasang vektor tak nol yang ortogonal juga bebas linear. Artinya, jika $xA+yB=0$, hasil kali titik persamaan itu dengan $A$ memberi $x\|A\|^2=0$, sehingga $x=0$. Dengan $B$, diperoleh $y=0$. Argumen yang sama berlaku untuk sejumlah berhingga vektor tak nol yang saling ortogonal dalam dimensi berapa pun. Teori bebas linear akan diperluas di aljabar linear.

## 6. Projection onto direction

![Projection along line and residual](assets/vector-projection.svg)

Given A, B≠0, seek P=cB on garis through titik asal with arah B such that A−P tegak lurus B. Condition $(A-cB)\cdot B=0$ yields $A\cdot B=c(B\cdot B)$. SP4 implies penyebut positive, hence unique

```math
c=\frac{A\cdot B}{B\cdot B},\qquad \operatorname{proj}_B A=cB.
```

Check kebalikan: chosen c satisfies dot-zero by substitusi. Residual $E=A-cB$ ortogonal; decomposition A=P+E. For B=(2,1) and A=(3,4), dot10, B·B=5, c=2, P=(4,2), E=(−1,2), dot E·B=−2+2=0. c may negative if A projects toward berhadapan sinar; e.g A=(−3,1), B=(2,0), c=−3/2, P=(−3,0), residual (0,1). c is coordinate **multiplier** relatif B, source calls komponen; bertanda projected panjang = c‖B‖ = A·B/‖B‖, not selalu c.

Projection vector arah is along garis, bertanda. Actual magnitude $|c|\|B\|$. If B unit, coefficient equals bertanda panjang and dot A·B. If B zero, denominator0, no reference arah; projection onto zero subspace could define zero separately but rumus not sah.
     
Basic axes E1,E2 unit, A·E1=a₁,A·E2=a₂, projections a₁E1,a₂E2. For 3D unit basis E₁,E₂,E₃ similarly. For A=(−2,5,1),B=(1,2,−1), dot=7, B²=6, c=7/6, P=(7/6,7/3,−7/6), E=(−19/6,8/3,13/6), dot E·B=−19/6+16/3−13/6=0. Norm and titik terdekat: for any other tB,

```math
A-tB=E+(c-t)B,\quad \|A-tB\|^{2}=\|E\|^{2}+(c-t)^2\|B\|^{2}.
```

Thus P unique closest titik to A on entire garis. If projecting onto sinar t≥0 and c<0, titik terdekat sinar titik asal, not negative P; onto segment t∈[0,1], clamp c to interval. (Extension; distinguish geometris projection garis vs closest constrained.) 
     
Skala B by any k≠0: projection vector unchanged because coefficient relatif kB becomes c/k. Bertanda projected panjang relatif orientation flips when k<0, magnitudes sama. A navigator or physical model can decompose wind velocity W along chosen tak nol course arah B and crosswind residual ortogonal; longitudinal komponen might oppose travel, do not assume it selalu pushes forward as in source drawing.

Contoh W=(−3,4), desired arah B=(1,0), W_parallel=(−3,0), W_perp=(0,4). Headwind magnitude3, tegak lurus magnitude4. This is vector decomposition, not physical bukti about thrust.

## 7. Latihan

Tuliskan tiap komponen dan periksa penyebut; jika istilah "tegak lurus" digunakan untuk arah, pastikan vektor bukan nol.
1. Plot jika 2D, hitung A+B dan A−B untuk A=(1,3),B=(4,2).

2. Hitung dot A=(1,3),B=(4,2), apakah ortogonal secara aljabar?

3. Plot jika 2D, hitung A+B dan A−B untuk A=(-2,5),B=(3,1).

4. Hitung dot A=(-2,5),B=(3,1), apakah ortogonal secara aljabar?

5. Plot jika 2D, hitung A+B dan A−B untuk A=(3,-2),B=(-4,-3).

6. Hitung dot A=(3,-2),B=(-4,-3), apakah ortogonal secara aljabar?

7. Plot jika 2D, hitung A+B dan A−B untuk A=(-3,-4),B=(2,5).

8. Hitung dot A=(-3,-4),B=(2,5), apakah ortogonal secara aljabar?

9. Plot jika 2D, hitung A+B dan A−B untuk A=(2,7),B=(2,1).

10. Hitung dot A=(2,7),B=(2,1), apakah ortogonal secara aljabar?

11. Plot jika 2D, hitung A+B dan A−B untuk A=(1,2),B=(2,4).

12. Hitung dot A=(1,2),B=(2,4), apakah ortogonal secara aljabar?

13. Plot jika 2D, hitung A+B dan A−B untuk A=(0,0),B=(3,2).

14. Hitung dot A=(0,0),B=(3,2), apakah ortogonal secara aljabar?

15. Plot jika 2D, hitung A+B dan A−B untuk A=(5,-1),B=(-3,6).

16. Hitung dot A=(5,-1),B=(-3,6), apakah ortogonal secara aljabar?

17. Plot jika 2D, hitung A+B dan A−B untuk A=(2,-5),B=(-2,-5).

18. Hitung dot A=(2,-5),B=(-2,-5), apakah ortogonal secara aljabar?

19. Plot jika 2D, hitung A+B dan A−B untuk A=(-6,3),B=(-1,-2).

20. Hitung dot A=(-6,3),B=(-1,-2), apakah ortogonal secara aljabar?

21. Plot jika 2D, hitung A+B dan A−B untuk A=(3,1,4),B=(2,-1,5).

22. Hitung dot A=(3,1,4),B=(2,-1,5), apakah ortogonal secara aljabar?

23. Plot jika 2D, hitung A+B dan A−B untuk A=(0,2,-3),B=(4,1,1).

24. Hitung dot A=(0,2,-3),B=(4,1,1), apakah ortogonal secara aljabar?

25. A=(2,3),B=(-1,5), c=3. Hitung cA−cB dan c(A−B).

26. A=(4,-2),B=(2,7), $c=\frac{1}{2}$. Hitung cA−cB dan c(A−B).

27. A=(-3,4),B=(1,-2), c=-2. Hitung cA−cB dan c(A−B).

28. A=(3,4,5),B=(1,2,3), $c=\frac{2}{3}$. Hitung cA−cB dan c(A−B).

29. A=(-2,-5),B=(1,1), c=0. Hitung cA−cB dan c(A−B).

30. Plot A=(1,3), B=(4,2), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

31. Plot A=(-2,5), B=(3,1), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

32. Plot A=(3,-2), B=(-4,-3), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

33. Plot A=(-3,-4), B=(2,5), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

34. Plot A=(2,7), B=(2,1), dan A+tB untuk t=−2,−1,1/2,2. Apa hasil umum?

35. T_A(P) untuk P=(1,3), A=(4,2). Invers?

36. Refleksi P=(1,3) terhadap Q=(4,2). Titik tetap?

37. T_A(P) untuk P=(-2,5), A=(3,1). Invers?

38. Refleksi P=(-2,5) terhadap Q=(3,1). Titik tetap?

39. T_A(P) untuk P=(3,-2), A=(-4,-3). Invers?

40. Refleksi P=(3,-2) terhadap Q=(-4,-3). Titik tetap?

41. T_A(P) untuk P=(-3,-4), A=(2,5). Invers?

42. Refleksi P=(-3,-4) terhadap Q=(2,5). Titik tetap?

43. T_A(P) untuk P=(2,7), A=(2,1). Invers?

44. Refleksi P=(2,7) terhadap Q=(2,1). Titik tetap?

45. T_A(P) untuk P=(1,2), A=(2,4). Invers?

46. Refleksi P=(1,2) terhadap Q=(2,4). Titik tetap?

47. T_A(P) untuk P=(0,0), A=(3,2). Invers?

48. Refleksi P=(0,0) terhadap Q=(3,2). Titik tetap?

49. Konjugasi translasi A=(3,-5) dengan dilatasi r=2 (r≠0; perkalian bila negatif). Translasi akhir?

50. Konjugasi translasi A=(4,2) dengan dilatasi r=-1 (r≠0; perkalian bila negatif). Translasi akhir?

51. Konjugasi translasi A=(-3,1) dengan dilatasi r=0.5 (r≠0; perkalian bila negatif). Translasi akhir?

52. Konjugasi translasi A=(1,2,3) dengan dilatasi r=4 (r≠0; perkalian bila negatif). Translasi akhir?

53. Lingkaran pusat P=(1,3), radius4; translasi oleh A=(4,2), juga refleksi titik asal. Centers?

54. Lingkaran pusat P=(-2,5), radius4; translasi oleh A=(3,1), juga refleksi titik asal. Centers?

55. Lingkaran pusat P=(3,-2), radius4; translasi oleh A=(-4,-3), juga refleksi titik asal. Centers?

56. Lingkaran pusat P=(-3,-4), radius4; translasi oleh A=(2,5), juga refleksi titik asal. Centers?

57. Cari norm A=(3,5) dan norm −A.

58. Cari norm A=(-3,5) dan norm −A.

59. Cari norm A=(3,-5) dan norm −A.

60. Cari norm A=(-3,-5) dan norm −A.

61. Cari norm A=(0,4) dan norm −A.

62. Cari norm A=(5,12) dan norm −A.

63. Cari norm A=(4,6) dan norm −A.

64. Cari norm A=(-7,-2) dan norm −A.

65. Cari norm A=(1,2,3) dan norm −A.

66. Cari norm A=(-4,0,2) dan norm −A.

67. Untuk A=(1,3),B=(4,2), cari norm(A+B)², norm(A−B)² dan verifikasi identitas selisih.

68. Untuk A=(-2,5),B=(3,1), cari norm(A+B)², norm(A−B)² dan verifikasi identitas selisih.

69. Untuk A=(3,-2),B=(-4,-3), cari norm(A+B)², norm(A−B)² dan verifikasi identitas selisih.

70. Untuk A=(-3,-4),B=(2,5), cari norm(A+B)², norm(A−B)² dan verifikasi identitas selisih.

71. Untuk A=(2,7),B=(2,1), cari norm(A+B)², norm(A−B)² dan verifikasi identitas selisih.

72. A=(3,4); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

73. A=(-2,5); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

74. A=(0,8); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

75. A=(6,0); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

76. A=(-4,-3); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

77. A=(1,2); cari dua vektor tegak lurus sama panjang; apakah tegak lurus pada 2A juga?

78. P=(1,3),Q=(4,7),M=(5,1). Cari dua N sehingga MN⊥PQ dan panjang equal.

79. P=(2,1),Q=(6,2),M=(-3,4). Cari dua N sehingga MN⊥PQ dan panjang equal.

80. P=(-2,7),Q=(1,2),M=(3,-1). Cari dua N sehingga MN⊥PQ dan panjang equal.

81. P=(4,4),Q=(4,8),M=(2,5). Cari dua N sehingga MN⊥PQ dan panjang equal.

82. P=(1,2),Q=(5,2),M=(0,0). Cari dua N sehingga MN⊥PQ dan panjang equal.

83. Uji PQ⊥MN: P=(1,2),Q=(4,6),M=(0,0),N=(4,-3).

84. Uji PQ⊥MN: P=(2,5),Q=(3,7),M=(3,1),N=(4,4).

85. Uji PQ⊥MN: P=(-2,1),Q=(1,1),M=(2,3),N=(2,8).

86. Uji PQ⊥MN: P=(0,0),Q=(1,4),M=(4,5),N=(8,4).

87. A=(3,4),B=(2,1). Hitung c, projection, residual.

88. A=(5,-4),B=(2,-3). Hitung c, projection, residual.

89. A=(1,7),B=(3,2). Hitung c, projection, residual.

90. A=(-3,2),B=(2,5). Hitung c, projection, residual.

91. A=(3,2),B=(-2,4). Hitung c, projection, residual.

92. A=(3,4),B=(1,0). Hitung c, projection, residual.

93. A=(1,5),B=(0,2). Hitung c, projection, residual.

94. A=(0,0),B=(2,3). Hitung c, projection, residual.

95. A=(1,7),B=(0,0). Hitung c, projection, residual.

96. A=(1,2,3),B=(2,1,-1). Hitung c, projection, residual.

97. Buktikan empat hukum penjumlahan vektor di R² dan R³.

98. Buktikan distributivity (r+s)A dan r(A+B), scalar associativity.

99. Buktikan cA−cB=c(A−B).

100. Mengapa semua A+tB segaris? Kapan tidak?

101. Vektor A,B segaris. Apakah hukum jajargenjang gagal?

102. Apa beda A−B dan B−A?

103. Vektor velocity relatif medium (60,80) dan medium ground (20,0). Resultant speed?

104. Buktikan translasi isometry dan invers.

105. Buktikan T_A∘T_B=T_{A+B}.

106. Buktikan R_Q=2Q−P dan invers.

107. Buktikan T_A∘R_O=R_{A/2}.

108. Buktikan F_{r,Q}=T_{(1−r)Q}∘F_r.

109. Buktikan F_r∘T_A∘F_r^{-1}=T_{rA}.

110. Buktikan R_O∘T_A∘R_O^{-1}=T_{−A}.

111. Plot refleksi Sx and Sy of (−2,7),(5,−3).

112. Buktikan Sx dan Sy isometry serta fixed sets.

113. Translasi T_A titik-titik tetap? Refleksi R_Q?

114. Buktikan translasi lingkaran/cakram dari titik asal ke A dua arah.

115. Buktikan refleksi R_Q of lingkaran pusat P has pusat 2Q−P and unchanged radius.

116. Dalam 3D tunjukkan T_A dan R_Q isometry, komposisi sama.

117. Permukaan bola pusat C=(1,−2,3) radius4 reflected through Q=(−1,1,2). New pusat?

118. Tuliskan A=(−3,5) via basis E1,E2 and plot A+2E1,A+3E2,A+2E1+3E2.

119. Axis-terselaraskan persegi bawah-left A=(2,−1), side3, dilate2. Corners?

120. Persegi panjang bawah-left (−2,5), width4 height3, dilate3. Corners?

121. Buktikan normalized A/||A|| norm1.

122. Mixed skala 2D (ax,by), 3D (ax,by,cz), factors?

123. Prove SP1–4 in 2D and nD.

124. Prove (A+B)² and (A+B)·(A−B).

125. Buktikan dot hukum pembatalan tak berlaku dengan A tak nol.

126. Jika A·X=0, apa A·(B+X)?

127. Buktikan A·B=0 jika dan hanya jika ||A+B||=||A−B||.

128. Buktikan geometris tegak lurus jika dan hanya jika aljabar for tak nol A,B.

129. Zero vector dot every vector=0. Geometris tegak lurus sinar?

130. A⊥B and A⊥C, then A⊥B+C?

131. A⊥B and c scalar. Prove A⊥cB.

132. Buktikan analytic Pythagoras.

133. Buktikan jajargenjang identitas.

134. Ortogonal A,B tak nol, xA+yB=0 implies?

135. Derive semua perpendiculars to (a,b)≠0.

136. Buktikan projection rumus.

137. Why c not selalu bertanda projected panjang?

138. Show projection onto kB unchanged vector k≠0.

139. Buktikan projection titik terdekat.

140. A projects garis to c<0, nearest on sinar t≥0?

141. Wind W=(5,−3), desired B=(0,1). Along/cross komponen?

## 8. Evaluasi mandiri

1. A=(1,3),B=(4,2); jumlah and dot?

2. A=(-2,5),B=(3,1); jumlah and dot?

3. A=(3,-2),B=(-4,-3); jumlah and dot?

4. A=(-3,-4),B=(2,5); jumlah and dot?

5. Cari tegak lurus A=(4,7) panjang sama.

6. Cari tegak lurus A=(-3,5) panjang sama.

7. Cari tegak lurus A=(0,4) panjang sama.

8. A=(2,5),B=(3,1), projection?

9. A=(4,-2),B=(0,3), projection?

10. A=(1,2),B=(0,0), projection?

11. Buktikan distributivity scalar terhadap jumlah.

12. Vektor A+B jajargenjang degenerat kapan?

13. Buktikan translasi preserves d.

14. Refleksi Q=(1,2), P=(5,−1), citra dan titik tetap?

15. Conjugate translasi A=(2,−3) by skala factor3.

16. R_O∘T_A∘R_O^-1 dengan A=(2,4).

17. Lingkaran pusat (4,−1), reflect titik asal.

18. A tak nol, normalize A/||A||; norm?

19. Buktikan SP3.

20. Buktikan jika dan hanya jika dot zero dan norm(A+B)=norm(A−B).

21. Dot zero bila salah satu vector zero; tegak lurus sinar-sinar?

22. Buktikan jajargenjang kuadrat identitas.

23. Jika A⊥B tak nol dan xA+yB=0, apa x,y?

24. Bedakan coefficient projection c dan bertanda projected panjang.

25. Buktikan projection residual ortogonal.

## 9. Pembahasan latihan

1. $(5,5)$, $(-3,1)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

2. $A\cdot B=10$. Tidak secara aljabar.

3. $(1,6)$, $(-5,4)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

4. $A\cdot B=-1$. Tidak secara aljabar.

5. $(-1,-5)$, $(7,1)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

6. $A\cdot B=-6$. Tidak secara aljabar.

7. $(-1,1)$, $(-5,-9)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

8. $A\cdot B=-26$. Tidak secara aljabar.

9. $(4,8)$, $(0,6)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

10. $A\cdot B=11$. Tidak secara aljabar.

11. $(3,6)$, $(-1,-2)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

12. $A\cdot B=10$. Tidak secara aljabar.

13. $(3,2)$, $(-3,-2)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

14. $A\cdot B=0$. Ortogonal secara aljabar.

15. $(2,5)$, $(8,-7)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

16. $A\cdot B=-21$. Tidak secara aljabar.

17. $(0,-10)$, $(4,0)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

18. $A\cdot B=21$. Tidak secara aljabar.

19. $(-7,1)$, $(-5,5)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

20. $A\cdot B=0$. Ortogonal secara aljabar.

21. $(5,0,9)$, $(1,2,-1)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

22. $A\cdot B=25$. Tidak secara aljabar.

23. $(4,3,-2)$, $(-4,1,-4)$. O,A,A+B,B urutan jajargenjang jumlah bila tidak degenerat; O,B,A,A−B urutan selisih.

24. $A\cdot B=-1$. Tidak secara aljabar.

25. Keduanya $(9,-6)$.

26. Keduanya $(1,\frac{-9}{2})$.

27. Keduanya $(8,-12)$.

28. Keduanya $(\frac{4}{3},\frac{4}{3},\frac{4}{3})$.

29. Keduanya $(0,0)$.

30. $(-7,-1)$; $(-3,1)$; $(3,4)$; $(9,7)$. Segaris dengan arah B≠0.

31. $(-8,3)$; $(-5,4)$; $(-0.5,5.5)$; $(4,7)$. Segaris dengan arah B≠0.

32. $(11,4)$; $(7,1)$; $(1,-3.5)$; $(-5,-8)$. Segaris dengan arah B≠0.

33. $(-7,-14)$; $(-5,-9)$; $(-2,-1.5)$; $(1,6)$. Segaris dengan arah B≠0.

34. $(-2,5)$; $(0,6)$; $(3,7.5)$; $(6,9)$. Segaris dengan arah B≠0.

35. $(5,5)$; invers $T_{(-4,-2)}$.

36. $2Q-P=(7,1)$, fixed hanya Q.

37. $(1,6)$; invers $T_{(-3,-1)}$.

38. $2Q-P=(8,-3)$, fixed hanya Q.

39. $(-1,-5)$; invers $T_{(4,3)}$.

40. $2Q-P=(-11,-4)$, fixed hanya Q.

41. $(-1,1)$; invers $T_{(-2,-5)}$.

42. $2Q-P=(7,14)$, fixed hanya Q.

43. $(4,8)$; invers $T_{(-2,-1)}$.

44. $2Q-P=(2,-5)$, fixed hanya Q.

45. $(3,6)$; invers $T_{(-2,-4)}$.

46. $2Q-P=(3,6)$, fixed hanya Q.

47. $(3,2)$; invers $T_{(-3,-2)}$.

48. $2Q-P=(6,4)$, fixed hanya Q.

49. $T_{rA}=T_{(6,-10)}$.

50. $T_{rA}=T_{(-4,-2)}$.

51. $T_{rA}=T_{(-1.5,0.5)}$.

52. $T_{rA}=T_{(4,8,12)}$.

53. Translasi pusat $(5,5)$, refleksi pusat $(-1,-3)$, radius4 tetap.

54. Translasi pusat $(1,6)$, refleksi pusat $(2,-5)$, radius4 tetap.

55. Translasi pusat $(-1,-5)$, refleksi pusat $(-3,2)$, radius4 tetap.

56. Translasi pusat $(-1,1)$, refleksi pusat $(3,4)$, radius4 tetap.

57. $\|A\|=\|-A\|=\sqrt{34}$.

58. $\|A\|=\|-A\|=\sqrt{34}$.

59. $\|A\|=\|-A\|=\sqrt{34}$.

60. $\|A\|=\|-A\|=\sqrt{34}$.

61. $\|A\|=\|-A\|=4$.

62. $\|A\|=\|-A\|=13$.

63. $\|A\|=\|-A\|=2\sqrt{13}$.

64. $\|A\|=\|-A\|=\sqrt{53}$.

65. $\|A\|=\|-A\|=\sqrt{14}$.

66. $\|A\|=\|-A\|=2\sqrt{5}$.

67. $50$, $10$; selisih $40=4(10)$.

68. $37$, $41$; selisih $-4=4(-1)$.

69. $26$, $50$; selisih $-24=4(-6)$.

70. $2$, $106$; selisih $-104=4(-26)$.

71. $80$, $36$; selisih $44=4(11)$.

72. $(-4,3)$ dan $(4,-3)$, norms equal, dot0. Yes, dot terhadap 2A=2dot(A,B)=0.

73. $(-5,-2)$ dan $(5,2)$, norms equal, dot0. Yes, dot terhadap 2A=2dot(A,B)=0.

74. $(-8,0)$ dan $(8,0)$, norms equal, dot0. Yes, dot terhadap 2A=2dot(A,B)=0.

75. $(0,6)$ dan $(0,-6)$, norms equal, dot0. Yes, dot terhadap 2A=2dot(A,B)=0.

76. $(3,-4)$ dan $(-3,4)$, norms equal, dot0. Yes, dot terhadap 2A=2dot(A,B)=0.

77. $(-2,1)$ dan $(2,-1)$, norms equal, dot0. Yes, dot terhadap 2A=2dot(A,B)=0.

78. $(1,4)$ dan $(9,-2)$; perpindahan ±(-4,3).

79. $(-4,8)$ dan $(-2,0)$; perpindahan ±(-1,4).

80. $(8,2)$ dan $(-2,-4)$; perpindahan ±(5,3).

81. $(-2,5)$ dan $(6,5)$; perpindahan ±(-4,0).

82. $(0,4)$ dan $(0,-4)$; perpindahan ±(0,4).

83. Displacements (3,4) dan (4,-3), dot0; ya.

84. Displacements (1,2) dan (1,3), dot7; tidak.

85. Displacements (3,0) dan (0,5), dot0; ya.

86. Displacements (1,4) dan (4,-1), dot0; ya.

87. $c=2, P=(4,2), E=(-1,2)$; $E\cdot B=0$.

88. $c=\frac{22}{13}, P=(\frac{44}{13},\frac{-66}{13}), E=(\frac{21}{13},\frac{14}{13})$; $E\cdot B=0$.

89. $c=\frac{17}{13}, P=(\frac{51}{13},\frac{34}{13}), E=(\frac{-38}{13},\frac{57}{13})$; $E\cdot B=0$.

90. $c=\frac{4}{29}, P=(\frac{8}{29},\frac{20}{29}), E=(\frac{-95}{29},\frac{38}{29})$; $E\cdot B=0$.

91. $c=\frac{1}{10}, P=(\frac{-1}{5},\frac{2}{5}), E=(\frac{16}{5},\frac{8}{5})$; $E\cdot B=0$.

92. $c=3, P=(3,0), E=(0,4)$; $E\cdot B=0$.

93. $c=\frac{5}{2}, P=(0,5), E=(1,0)$; $E\cdot B=0$.

94. $c=0, P=(0,0), E=(0,0)$; $E\cdot B=0$.

95. B=0, rumus undefined.

96. $c=\frac{1}{6}, P=(\frac{1}{3},\frac{1}{6},\frac{-1}{6}), E=(\frac{2}{3},\frac{11}{6},\frac{19}{6})$; $E\cdot B=0$.

97. Setiap komponen diwarisi dari associative/commutative addition, 0, dan invers bilangan real; misal aᵢ+(bᵢ+cᵢ)=(aᵢ+bᵢ)+cᵢ.

98. Per komponen gunakan (r+s)aᵢ=raᵢ+saᵢ; r(aᵢ+bᵢ)=raᵢ+rbᵢ; r(saᵢ)=(rs)aᵢ.

99. Setiap komponen caᵢ−cbᵢ=c(aᵢ−bᵢ).

100. B≠0: parameter garis. Jika B=0 semua A, bukan garis.

101. Identitas A+B sah, hanya bangun degenerat.

102. Perpindahan B ke A vs A ke B, negatif satu sama lain.

103. (80,80), norm80√2; satuan speed bukan force.

104. Selisih (P+A)−(Q+A)=P−Q. Invers T_{−A} dua arah.

105. P→P+B→P+B+A.

106. P=Q+A; refleksi Q−A=2Q−P; apply twice →P.

107. P→−P→A−P=2(A/2)−P.

108. rP+(1−r)Q=Q+r(P−Q).

109. P→P/r→P/r+A→P+rA; r≠0.

110. P→−P→−P+A→P−A.

111. Sx: (−2,−7),(5,3). Sy: (2,7),(−5,−3).

112. Kuadrat differences unchanged. Sx fixed jika dan hanya jika y=0; Sy jika dan hanya jika x=0.

113. T_A semua jika A=0, none jika A≠0. R_Q only Q.

114. Y=X+A, norm(Y−A)=normX. Kebalikan X=Y−A. Equality r lingkaran, inequality ≤r cakram.

115. R_Q preserves jarak; invers itself gives both inklusi.

116. Sama selisih algebra with three coordinates; sama invers and komposisi.

117. 2Q−C=(−3,4,1), radius4; bola sama.

118. A=−3E1+5E2; (−1,5),(−3,8),(−1,8).

119. (4,−2),(10,−2),(10,4),(4,4), area36.

120. (−6,15),(6,15),(6,24),(−6,24). Area108.

121. Absolute factor1/||A||, product1, A≠0.

122. ab,abc untuk positive factors, bukti grid in 8.3 A and 9.1.

123. Per komponen komutativitas/distributivity/scalar factoring. Jumlah squares tak negatif, zero jika dan hanya jika each0.

124. Distribute four terms and use SP1; cross terms add for first, cancel for second.

125. A=(1,0),B=(2,1),C=(2,−8), both dots2 while B≠C.

126. A·B+A·X=A·B.

127. Squares difference4A·B; norm tak negatif.

128. A lies on mediator of B,−B jika dan hanya jika berjarak sama; equal norms jumlah/selisih; expansion gives dot0.

129. No sinar defined; ortogonal algebraically only.

130. Dot linear, equals0; resultant zero only aljabar relation.

131. A·cB=c A·B=0, geometris only if cB tak nol.

132. Expand norm(A+B)²=S+2dot, dot0 gives jumlah squares.

133. Add kuadrat expansions; cross terms cancel, diagonal squares twice jumlah sisi kuadrat.

134. Dot with A then B: x||A||²=0,y||B||²=0, so x=y=0.

135. Condition au+bv=0, solve one coordinate; solutions t(−b,a).

136. (A−cB)·B=0, solve c=A·B/(B·B), den positive jika dan hanya jika B≠0, substitusikan.

137. If B not unit, c multiplies B; bertanda panjang c||B||. If unit, equal.

138. Coefficient becomes c/k; keluaran sama cB.

139. Residual E ortogonal B, norm(A−tB)²=||E||²+(c−t)²||B||², minimum at c.

140. Titik asal via minimizing persegi; constrained projection differs.

141. (0,−3), (5,0), bertanda panjang−3, headwind.

## 10. Pembahasan evaluasi

1. $(5,5)$, dot 10.

2. $(1,6)$, dot -1.

3. $(-1,-5)$, dot -6.

4. $(-1,1)$, dot -26.

5. $(-7,4)$.

6. $(-5,-3)$.

7. $(-4,0)$.

8. $c=\frac{11}{10}$, $P=(\frac{33}{10},\frac{11}{10})$.

9. $c=\frac{-2}{3}$, $P=(0,-2)$.

10. Undefined, B=0.

11. Per coordinate r(aᵢ+bᵢ)=raᵢ+rbᵢ.

12. A,B segaris atau salah satu nol.

13. Selisih after adding sama vector unchanged.

14. (−3,5), fixed Q.

15. T_{(6,−9)}.

16. T_{(−2,−4)}.

17. Pusat (−4,1), radius unchanged.

18. 1.

19. (cA)·B=∑caᵢbᵢ=c∑aᵢbᵢ.

20. Selisih kuadrat 4dot; tak negatif norms.

21. Tidak proper, zero vector no sinar.

22. Expand norm jumlah and selisih; cross terms cancel.

23. Keduanya 0 dengan dot terhadap A dan B.

24. c=(A·B)/||B||²; bertanda panjang c||B||.

25. Substitusikan c into (A−cB)·B, result A·B−A·B=0.

## 11. Gerbang penguasaan

Sasaran 20/25, benar soal arah, zero vector, hukum pembatalan, invers dan projection. R8 §§10.1–10.4 dan R1 §9.2 seluruh halaman dan latihan dibaca, termasuk tiga-dimensional exercise akhir. R8 §§10.5–10.7 dan R1 §§10.3–10.4 tetap terbuka sampai naskah garis/bidang dan latihan lengkap tersedia.
