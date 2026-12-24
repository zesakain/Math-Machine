# Bab 9.2 B — Garis parametrik, persamaan normal dan bidang 3D

**Sumber:** R8 Bab 10 §§5–7 hlm. 312–320 sampai Bab 11; R1 Bab 10 §§3–4 hlm. 236–247, halaman 248 kosong. Semua keluarga perpotongan garis, lingkaran, proyeksi 3D dan persamaan bidang dipelajari eksplisit. Contoh lintasan dalam sumber dipakai sebagai model partikel abstrak; garis berpotongan tidak otomatis menyatakan dua benda bertemu pada waktu yang sama.

## 1. Satu garis, dua representasi

| Istilah | Asal | Definisi dan status |
|---|---|---|
| Sejajar (*sejajar*) | Yunani *para* (di samping), *semuaēlōn* (satu sama lain). | Untuk arah tak nol, salah satu kelipatan tak nol lainnya; untuk garis bidang dapat juga berimpit sesuai konvensi R1/R8. |
| Parametrik | *Parameter*, Yunani *para*, *metron*. | Bentuk yang memberi setiap titik dengan nilai t dari domain. |
| Intersep | Latin *intercipere*, memotong. | Perpotongan dengan sumbu/axis yang ditentukan. |
| Determinan | Latin *determinare*, membatasi/menentukan. | Untuk dua vektor 2D, ad−bc mengukur apakah keduanya saling kelipatan. |
| Normal | Latin *norma*, siku tukang. | Vektor tak nol tegak lurus arah garis atau seluruh arah suatu bidang. |
| Persamaan implisit | Latin *implicare*, melipat bersama. | Persamaan yang menggambarkan himpunan solusi tanpa parameter eksplisit. |
| Bidang | Dalam bahasa Inggris *bidang*, Latin *planus*, datar. | Di ruang R³, himpunan titik yang memenuhi satu linear persamaan tidak degenerat. |
| Hyperplane | Yunani *hyper*, di atas/melebihi. | Generalisasi bidang dari satu syarat linear dalam n-dimensi. |

Dua displacement tak nol A,B sejajar jika dan hanya jika A=cB untuk scalar c≠0; c>0 sama arah, c<0 berlawanan. Jika A=cB maka B=A/c, relasi symmetric. Jika B=dC, A=cdC, sehingga transitive. Untuk located vectors PQ,MN, bandingkan Q−P dan N−M. Definisi tidak berubah jika titik ujung dibalik, sebab hanya mengganti tanda faktor. Jika salah satu displacement nol, tidak memiliki arah; relasi sejajar geometris bukan didefinisikan melalui “0 selalu kelipatan”. 

Untuk A=(a,b), B=(c,d) tak nol, $A\parallel B$ jika dan hanya jika $ad-bc=0$. A=λB langsung memberi $\lambda cd-\lambda dc=0$. Kebalikan: jika c≠0, λ=a/c, dari ad=bc diperoleh b=λd; jika c=0 dan d≠0, ad=0 memaksa a=0, λ=b/d. Karena A≠0, λ≠0. Jangan gunakan pembagian c ketika c=0. Determinan zero condition ini tepat untuk arah tak nol, bukan klaim sudut 0 dalam segala kasus. Di R³, perlu cek semua minor pairs atau scalar multiple komponen, tidak hanya satu ad−bc.

![Parameter garis dan normal](assets/parametric-normal.svg)

Garis analitik melalui P dengan arah A≠0:

```math
L(P,A)=\{P+tA:t\in\mathbb R\}.
```

Jika P=(p,q),A=(a,b), koordinat $x(t)=p+ta,y(t)=q+tb$. Pada titik asal, P=O; garis melalui titik lain ialah translasi dari garis titik asal. t boleh negatif, nol positif; untuk sinar t≥0, untuk segment menuju P+A, t∈[0,1]. Jika diberikan P,Q berbeda, pilih A=Q−P. 
     
Ganti A dengan cA (c≠0) menghasilkan garis sama karena s=ct memetakan seluruh real bijektif, tetapi parameter berbeda. Jika pangkal P' berada pada garis, P'=P+t₀A, maka $P'+sA=P+(s+t₀)A$, garis sama. Jika arah berbeda yang bukan scalar multiple, dua garis tidak sejajar. Di 2D, dua garis dengan arah sejajar bisa berimpit jika titik salah satu berada di lainnya, atau tidak berpotongan. Di 3D, dua garis tak sejajar belum tentu berpotongan (miring), jadi teorema bidang jangan diterapkan blindly.
     
Contoh A=(1,−5),P=(−3,4), parameter $x=-3+t,y=4-5t$; t=1 gives (−2,−1). R1 hlm.238 salah konsistensi arah (1,−5) dan (1,−1); jika dipilih (1,−1) modelnya garis lain. Tetapkan arah pertama dan hitung sesuai definisi. 

Jika model partikel velocity A (unit panjang/waktu) mulai di P at time0, posisi $P+tA$. Speed $\|A\|$ unit panjang/waktu. cA>0 memperbesar speed faktor c, menelusuri global garis yang sama; arah berlawanan bila c<0. Tetapi jika hanya waktu masa depan t≥0, jalur fisik hanya sinar dan c<0 menghasilkan sinar lain. c=0 benda diam, bukan garis. Untuk time-varying velocity, linear parameter model tidak berlaku.

## 2. Intersep dan perpotongan

Untuk garis P+tA, x-axis y=0. Jika b≠0, t=−q/b dan x=p−aq/b. Jika b=0,q=0, garis itu x-axis (seluruh garis berpotongan), bukan satu titik; jika b=0,q≠0, tidak berpotongan. Analog y-axis: a≠0 memberi t=−p/a dan y=q−bp/a. Kalau a=0,p=0, coincide y-axis; kalau a=0,p≠0, tidak memotong y-axis. 
     
Contoh P=(2,1),Q=(−1,5), A=(−3,4). At y=0: t=−1/4, x=11/4. At x=0: t=2/3, y=11/3. Dua intersep berbeda cukup untuk sketsa garis. Jika titik asal menjadi satu-satunya intersep kedua sumbu pada garis nonaxis, pilih t berbeda untuk titik kedua. 
     
Dua garis $P+tA$ dan $Q+sB$ berpotongan jika dan hanya jika ada t,s real memenuhi

```math
ta-sc=q_x-p_x,\quad tb-sd=q_y-p_y
```

dengan A=(a,b),B=(c,d); koefisien matriks determinan $bc-ad$. Jika A dan B tidak sejajar, ad−bc≠0, sistem punya solusi unik (Bab 4.5 tentang eliminasi); jadi perpotongan exactly one in bidang. Jika determinan nol: either none or sama garis; uji apakah Q−P kelipatan A. Bukti korespondensi: setiap solusi parameter menghasilkan titik bersama; setiap titik bersama punya parameter di masing-masing garis. 
     
Contoh L₁=(0,2)+t(2,1), L₂=(5,0)+s(−1,2). Persamaan 2t+s=5, t−2s=−2. Dari s=5−2t, substitusi t−10+4t=−2, 5t=8 sehingga t=8/5, s=9/5. Titik (16/5,18/5) pada kedua garis. Untuk model dua partikel yang mulai pada t=s=0 dan velocity A,B, perpotongan path belum menjamin encounter: perlu t=s≥0 (dan unit waktu sama), sementara contoh ini t≠s.

Jika parameter salah satu negatif, perpotongan berada pada extension sebelum waktu awal. Gunakan istilah "potensial perpotongan lintasan", bukan collision pasti; soal sumber 7–10 diadaptasi menjadi particle geometry abstrak.

## 3. Garis dan circle

![Sekan, tangent dan external line](assets/line-circle-intersections.svg)

Untuk lingkaran pusat C, radius r>0, garis P+tA, A≠0. Substitusikan into $d(P+tA,C)^2=r^{2}$. Definisikan $U=P-C$. Expand hasil kali titik:

```math
\|A\|^{2}t^{2}+2(U\cdot A)t+\|U\|^{2}-r^{2}=0.
```

Koefisien utama positive. Diskriminan 

```math
\Delta=4[(U\cdot A)^2-\|A\|^{2}(\|U\|^{2}-r^{2})].
```

Jika positif ada dua real t distinct ⇒ dua titik; nol satu t ⇒ garis singgung; negatif tidak ada perpotongan. Parameter rumus:

```math
t=\frac{-U\cdot A\pm\sqrt{(U\cdot A)^2+\|A\|^{2}(r^{2}-\|U\|^{2})}}{\|A\|^{2}}.
```

Setelah mendapatkan t, substitusikan back untuk titik. Jangan menukar akar t dengan koordinat x hanya jika a=1,p=0. Jika P di dalam cakram, $\|U\|\le r$, radikan tak negatif, jadi setidaknya satu perpotongan. P interior strict ⇒ radikan>0 ⇒ dua. P on batas gives one known t=0; jika U·A=0 juga t=0 double, garis singgung, jika not0 second titik. Ini bukti R1 soal18, termasuk semua batas branches dan pusat sembarang. 
     
Jarak minimum dari C ke garis (norm residual projection U onto A) juga mengklasifikasi: 

```math
d_\perp^2=\|U\|^{2}-(U\cdot A)^2/\|A\|^{2},
```

karena dari P closest parameter −(U·A)/‖A‖². Radikan $=\|A\|^{2}(r^{2}-d_\perp^{2})$. Jika $d_\perp>r$, garis tidak berpotongan dengan lingkaran. Jika $d_\perp=r$, garis menyinggung lingkaran. Jika $d_\perp<r$, ada dua titik potong. Dua cara — persamaan kuadrat aljabar dan bukti geometri dengan titik terdekat — memberikan hasil yang sama. 

**Contoh 1.** Lingkaran titik asal r=5, garis (−4,3)+t(2,0). Substitusikan (−4+2t)²+9=25 ⇒ (−4+2t)²=16 ⇒ t=0,4; titik-titik (−4,3),(4,3). 
     
**Contoh 2.** Lingkaran pusat (2,−1), r=1, garis (0,0)+t(1,0). Substitusikan (t−2)²+1=1⇒t=2, garis singgung (2,0).
     
**Contoh 3.** Lingkaran titik asal r=2, garis (−5,0)+t(1,1), expanded $2t^{2}-10t+21=0$, discriminant100−168=−68, no real t. 
     
**Koreksi R1 p242.** Untuk garis (−1,2)+t(3,−4), lingkaran r=2 pusat O, expansion $25t^{2}-22t+1=0$ memang benar; roots $\frac{22\pm\sqrt{384}}{50}=\frac{11\pm4\sqrt6}{25}$. Sumber lanjut salah mengganti 22 menjadi14 dan constant11 menjadi7. Cek dengan rumus quadratic atau product roots=1/25 dan jumlah=22/25. Titik-titik $( -1+3t,2-4t)$ evaluated on correct roots; not reconstruct wrong contoh.
     
## 4. Ordinary equation untuk garis

Normal vector N=(a,b)≠0, titik alas P=(p,q). Himpunan X=(x,y) yang memenuhi $(X-P)\cdot N=0$

```math
ax+by=ap+bq=c.
```

Jika X=P, displacement zero (kesetaraan aljabar sah), titik alas termasuk garis; jika X≠P, displacement geometris tegak lurus. Arah untuk garis adalah D=(-b,a) (atau negative) karena dot=0. **Bukti dua arah**: semua P+tD memenuhi persamaan, sebab dot(D,N)=0. Sebaliknya jika (X-P)·N=0, general solution tegak lurus dari 9.2 A memberi X-P=tD. Jadi equality of sets, bukan hanya satu implication. 
     
Dari parametric $P=(p,q),D=(u,v)\ne0$, pilih normal $N=(v,-u)$, ordinary persamaan:

```math
v x-u y=vp-uq.
```

Ini sama dengan menghilangkan parameter dari x=p+tu,y=q+tv melalui multiplikasi v dan −u. Jika salah satu komponen arah zero, metode tetap sah. Sebaliknya dari ax+by=c dengan (a,b)≠(0,0), jika b≠0 ambil P=(0,c/b), jika b=0 ambil P=(c/a,0), arah (-b,a). Jika a=b=0, persamaan 0=c memberi seluruh bidang jika c=0 atau empty jika c≠0, bukan garis. R1 p247 menuliskan bentuk umum tanpa syarat ini; syarat perlu. 
     
Contoh P=(1,−2),D=(3,4). N=(4,−3), c=4+6=10, garis $4x-3y=10$. Dari persamaan to slope: y=(4/3)x−10/3, arah rasio 4/3. Beda arah dan normal: arah sejajar garis, normal tegak lurus garis; tidak interchangeable. 
     
Contoh P=(2,5), N=(−3,7), persamaan −3x+7y=29. R8 p313 menulis koefisien 7; pemeriksaan visual dan substitusi P memberi −6+35=29. Contoh persamaan 5x−7y=9: jika x=2, −7y=−1 ⇒ y=1/7 (positive), verify 10−1=9. R8 p314 penulisan tanda harus dihasilkan oleh aljabar ini.

### 4.1 Line–line perpendicular

Garis N·X=c and M·X=d ordinary persamaan tidak degenerat. Arah masing-masing (-n_y,n_x), (-m_y,m_x). Dot directions equal N·M (expand komponen), maka garis-garis tegak lurus jika dan hanya jika N·M=0. Sejajar jika dan hanya jika normals sejajar tak nol; if ratios semua terms including c match then coincide. Contoh L1 normal(2,3), L2 normal(−3,2), dot0, tegak lurus. Normal(2,3),(4,6), sejajar.
     
Untuk kedua garis bentuk y=m₁x+b₁, y=m₂x+b₂, normal $(m_1,-1),(m_2,-1)$, dot $m_1m_2+1$. Jadi tegak lurus jika dan hanya jika $m_1m_2=-1$. Vertical garis-garis tidak punya slope berhingga, sehingga jangan mengalikan "∞" dengan zero. Garis x=a vertical dengan normal(1,0) tegak lurus horizontal y=b dengan normal(0,1). Dua vertical sejajar, dan dua horizontal sejajar. 
     
Menemukan garis melalui P tegak lurus segment QR: ambil N=R−Q (if Q≠R), persamaan N·X=N·P. Untuk garis melalui P sejajar segment QR, arah D=R−Q, normal rotasi D. Contoh Q=(−1,2), R=(4,0), P=(3,2); tegak lurus garis normal(5,−2) gives $5x-2y=11$, sejajar garis normal(−2,−5) gives $2x+5y=16$.
     
## 5. 3D dan nD: dot, norm, proyeksi

R8 §10.6 meminta mengulangi semua SP1–SP4 dan identitas di dimensi lebih tinggi. Untuk A=(a₁,a₂,a₃), B=(b₁,b₂,b₃), dot $\sum_{i=1}^3a_ib_i$, addition, scalar multiply per komponen; norm √(A·A), d(A,B)=‖A−B‖. Perkalian skalar komutatif distributive: $(tA)\cdot B=t(A\cdot B)$, karena setiap term linear. Contoh A=(3,−1,4), B=(−2,5,3), dot=1. $\|A\|=\sqrt{26}$, d²=25+36+1=62, jarak√62. Projection coefficient A·B/B·B=1/38, projection=(−2/38,5/38,3/38).
     
Secara aljabar, dua vektor ortogonal jika $A\cdot B=0$. Untuk dua vektor tak nol yang berpangkal sama, ini berarti sudut siku-siku pada bidang yang direntang keduanya, termasuk ketika ruang sekitarnya berdimensi tiga.

Teorema tentang norma jumlah dan selisih, Pythagoras, jajargenjang, bilinearitas, ketertutupan pada himpunan vektor tegak lurus, dan batas hukum pembatalan mengikuti sifat hasil kali titik yang tidak bergantung pada dimensi.

Contoh kegagalan pembatalan di ruang tiga dimensi: $A=(1,0,0)$, $B=(3,2,1)$, dan $C=(3,7,4)$. Walaupun $B\ne C$, berlaku $A\cdot B=A\cdot C=3$.

Tiga vektor tak nol yang saling ortogonal $A,B,C$ bebas linear. Jika $xA+yB+zC=0$, ambil hasil kali titik dengan masing-masing vektor:

```math
x\|A\|^2=0,\quad y\|B\|^2=0,\quad z\|C\|^2=0.
```

Norma kuadrat masing-masing positif, sehingga $x=y=z=0$.

Untuk basis satuan $E_1,E_2,E_3$, hasil kali titik $A\cdot E_i$ adalah komponen $a_i$. Dalam $\mathbb R^4$, misalnya $A=(1,-2,3,4)$ dan $B=(2,1,-4,5)$ memberi hasil kali titik $2-2-12+20=8$. Dalam dimensi $n$, definisinya tetap jumlah $n$ hasil kali komponen, dan bukti sifat dasarnya sama.
     
Projection onto tak nol B: $c=(A\cdot B)/(B\cdot B), cB$ and residual dot0. In R³, tegak lurus subspace to B is a bidang through titik asal, rather than a garis as 2D. Contoh A=(4,−2,1), B=(2,1,−1), dot=5, B²=6, projection=(5/3,5/6,−5/6), residual=(7/3,−17/6,11/6); dot=14/3−17/6−11/6=0. Norm A=√21, jarak A−B=(2,−3,2), norm√17. Normalized A/√21 length1. 

## 6. Plane as one normal equation in R³

![Line direction and 3D plane normal](assets/plane-normal.svg)

Bidang through P=(p,q,r) with tak nol normal N=(a,b,c):

```math
\Pi=\{X:(X-P)\cdot N=0\},\quad ax+by+cz=ap+bq+cr.
```

By geometris interpretation, every displacement P→X in bidang is tegak lurus N. Algebraically this is one linear kendala and two free coordinates: if c≠0, $z=(K-ax-by)/c$ with K=N·P. Parameter form

```math
X=(0,0,K/c)+u(1,0,-a/c)+v(0,1,-b/c).
```

Both arah vectors tegak lurus N and independent (first coordinate identifies u, second v), so every solution belongs to this bidang. If c=0, pick a or b tak nol instead; no pembagian by zero. If N=0, $0=K$ gives entire space if K=0, else empty, not a bidang. 
     
Contoh P=(−2,1,4), N=(3,−1,2), K=−6−1+8=1, persamaan 3x−y+2z=1. Test P:1. Another solution (0,−1,0), and (1,2,0). 
     
Two planes (tak nol normals) tegak lurus jika dan hanya jika normals dot0 (sudut dihedral as sudut between normals up to supplement). Contoh N=(2,3,1), M=(1,−2,4), dot2−6+4=0, hence planes tegak lurus regardless constants. To see geometry, pick arah perpotongan $D\ne0$ both tegak lurus normals (when normals not sejajar); in a bidang normal to D, normals N,M lie in that bidang and garis-garis representing cross sections tegak lurus those normals.

Sudut cross sections equals normal sudut. In the tegak lurus case both 90. Keberadaan of D follows from solving two homogeneous persamaan in three komponen with independent rows (or hasil kali silang in later vector theory), no hasil kali silang rumus required here. If normals sejajar, planes sejajar or coincide (test constants).
     
Geometris garis in R³ cannot be defined by one normal persamaan (unless additional constraints); one persamaan defines bidang. Garis defined parametrically P+tD with D≠0. A pair of nonparallel planes intersects along garis, subject to linear-system consistency (nonparallel normals give rank2 and solution). For illustration consider x+y+z=3 and x−y=1. Set y=t, then x=t+1,z=2−2t. Garis $X=(1,0,2)+t(1,1,-2)$. 
     
Garis-bidang perpotongan extension: plug P+tD into bidang N·X=K, $t(N\cdot D)=K-N\cdot P$. If N·D≠0 unique t; if N·D=0 and K=N·P semua t (garis in bidang); if N·D=0 but K≠N·P no perpotongan. Contoh P=(0,1,2),D=(1,2,-1), bidang x+y+z=7, denominator2, initial sum3, t=2, titik (2,5,0). 
     
Jarak from titik X to bidang (extension): project displacement X−P onto N (normal), magnitude $|(X-P)\cdot N|/\|N\|=|N\cdot X-K|/\|N\|$. Ortogonal residual lies in bidang by dot0; minimum via Pythagoras as for garis projection. Similarly jarak from titik to ordinary garis in R² $|ax+by-c|/\sqrt{a^{2}+b^{2}}$. Do not use dengan N=0. 

## 7. Latihan

Gunakan beragam tanda, kasus degenerat, dan parameter yang benar. Jangan menganggap dua path intersections sama dengan pertemuan pada waktu yang sama.

1. Tuliskan parametrik garis lewat (2, 5), (5, 3) dan intersepsi kedua sumbu.
2. Tuliskan parametrik garis lewat (-3, 1), (-1, 5) dan intersepsi kedua sumbu.
3. Tuliskan parametrik garis lewat (4, -1), (2, 2) dan intersepsi kedua sumbu.
4. Tuliskan parametrik garis lewat (0, 6), (4, 6) dan intersepsi kedua sumbu.
5. Tuliskan parametrik garis lewat (-5, 2), (-5, 5) dan intersepsi kedua sumbu.
6. Tuliskan parametrik garis lewat (0, 0), (0, -2) dan intersepsi kedua sumbu.
7. Tuliskan parametrik garis lewat (0, 0), (3, 0) dan intersepsi kedua sumbu.
8. Tuliskan parametrik garis lewat (1, -4), (3, -1) dan intersepsi kedua sumbu.
9. Tuliskan parametrik garis lewat (3, 2), (2, 0) dan intersepsi kedua sumbu.
10. Tuliskan parametrik garis lewat (4, 4), (5, 5) dan intersepsi kedua sumbu.
11. Cari perpotongan (2, 5)+t(3, -2) dan (0, 6)+u(4, 0). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
12. Cari perpotongan (-3, 1)+t(2, 4) dan (-5, 2)+u(0, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
13. Cari perpotongan (4, -1)+t(-2, 3) dan (0, 0)+u(0, -2). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
14. Cari perpotongan (0, 6)+t(4, 0) dan (0, 0)+u(3, 0). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
15. Cari perpotongan (-5, 2)+t(0, 3) dan (1, -4)+u(2, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
16. Cari perpotongan (0, 0)+t(0, -2) dan (3, 2)+u(-1, -2). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
17. Cari perpotongan (0, 0)+t(3, 0) dan (4, 4)+u(1, 1). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
18. Cari perpotongan (1, -4)+t(2, 3) dan (2, 5)+u(3, -2). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
19. Cari perpotongan (3, 2)+t(-1, -2) dan (-3, 1)+u(2, 4). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
20. Cari perpotongan (4, 4)+t(1, 1) dan (4, -1)+u(-2, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
21. Cari perpotongan (2, 5)+t(3, -2) dan (0, 6)+u(4, 0). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
22. Cari perpotongan (-3, 1)+t(2, 4) dan (-5, 2)+u(0, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
23. Ubah (2, 5)+t(3, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
24. Ubah (-3, 1)+t(2, 4) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
25. Ubah (4, -1)+t(-2, 3) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
26. Ubah (0, 6)+t(4, 0) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
27. Ubah (-5, 2)+t(0, 3) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
28. Ubah (0, 0)+t(0, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
29. Ubah (0, 0)+t(3, 0) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
30. Ubah (1, -4)+t(2, 3) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
31. Ubah (3, 2)+t(-1, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
32. Ubah (4, 4)+t(1, 1) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
33. Ubah (2, 5)+t(3, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
34. Ubah (-3, 1)+t(2, 4) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
35. Garis lewat P=(2, 5) dengan normal N=(3, -2): berikan persamaan dan arah.
36. Garis lewat P=(-3, 1) dengan normal N=(2, 4): berikan persamaan dan arah.
37. Garis lewat P=(4, -1) dengan normal N=(-2, 3): berikan persamaan dan arah.
38. Garis lewat P=(0, 6) dengan normal N=(4, 0): berikan persamaan dan arah.
39. Garis lewat P=(-5, 2) dengan normal N=(0, 3): berikan persamaan dan arah.
40. Garis lewat P=(0, 0) dengan normal N=(0, -2): berikan persamaan dan arah.
41. Garis lewat P=(0, 0) dengan normal N=(3, 0): berikan persamaan dan arah.
42. Garis lewat P=(1, -4) dengan normal N=(2, 3): berikan persamaan dan arah.
43. Garis lewat P=(3, 2) dengan normal N=(-1, -2): berikan persamaan dan arah.
44. Garis lewat P=(4, 4) dengan normal N=(1, 1): berikan persamaan dan arah.
45. Garis lewat P=(2, 5) dengan normal N=(3, -2): berikan persamaan dan arah.
46. Garis lewat P=(-3, 1) dengan normal N=(2, 4): berikan persamaan dan arah.
47. Apakah garis 2x+3y=-2 dan 4x-2y=1 tegak lurus?
48. Apakah garis -4x+2y=-1 dan 2x+4y=2 tegak lurus?
49. Apakah garis -3x-2y=0 dan -1x+3y=3 tegak lurus?
50. Apakah garis 4y=1 dan 4x=4 tegak lurus?
51. Apakah garis -3x=2 dan 1x+3y=5 tegak lurus?
52. Apakah garis 2x=3 dan -2y=6 tegak lurus?
53. Apakah garis 3y=4 dan 4x=7 tegak lurus?
54. Apakah garis -3x+2y=5 dan 2x+3y=8 tegak lurus?
55. Apakah garis 2x-1y=6 dan -2y=9 tegak lurus?
56. Apakah garis -1x+1y=7 dan 1x+1y=10 tegak lurus?
57. Apakah garis 2x+3y=8 dan 4x-2y=11 tegak lurus?
58. Apakah garis -4x+2y=9 dan 2x+4y=12 tegak lurus?
59. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (0, 0), r=7; sketsa.
60. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (0, 0), r=3; sketsa.
61. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (2, 1), r=2; sketsa.
62. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (-2, 4), r=3; sketsa.
63. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (0, 0), r=7; sketsa.
64. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (0, 0), r=3; sketsa.
65. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (2, 1), r=2; sketsa.
66. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (-2, 4), r=3; sketsa.
67. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (0, 0), r=7; sketsa.
68. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (0, 0), r=3; sketsa.
69. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (2, 1), r=2; sketsa.
70. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (-2, 4), r=3; sketsa.
71. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (0, 0), r=7; sketsa.
72. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (0, 0), r=3; sketsa.
73. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (2, 1), r=2; sketsa.
74. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (-2, 4), r=3; sketsa.
75. A=(-5, -2, 3), B=(1, 2, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
76. A=(-4, -1, 2), B=(2, 1, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
77. A=(-3, 0, 1), B=(3, 0, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
78. A=(-2, 1, 0), B=(4, -1, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
79. A=(-1, 2, -1), B=(1, -2, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
80. A=(0, -2, -2), B=(2, -3, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
81. A=(1, -1, -3), B=(3, 2, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
82. A=(2, 0, 3), B=(4, 1, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
83. A=(3, 1, 2), B=(1, 0, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
84. A=(4, 2, 1), B=(2, -1, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
85. A=(5, -2, 0), B=(3, -2, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
86. A=(6, -1, -1), B=(4, -3, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
87. A=(7, 0, -2), B=(1, 2, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
88. A=(8, 1, -3), B=(2, 1, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
89. A=(9, 2, 3), B=(3, 0, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
90. A=(10, -2, 2), B=(4, -1, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
91. Bidang melalui (-3, -2, 4), normal (1, 2, -2); cari persamaan dan satu titik lain.
92. Bidang melalui (-2, -1, 3), normal (2, 1, -1); cari persamaan dan satu titik lain.
93. Bidang melalui (-1, 0, 2), normal (3, 0, 0); cari persamaan dan satu titik lain.
94. Bidang melalui (0, 1, 1), normal (1, -1, 1); cari persamaan dan satu titik lain.
95. Bidang melalui (1, 2, 0), normal (2, 2, 2); cari persamaan dan satu titik lain.
96. Bidang melalui (2, -2, -1), normal (3, 1, -2); cari persamaan dan satu titik lain.
97. Bidang melalui (3, -1, -2), normal (1, 0, -1); cari persamaan dan satu titik lain.
98. Bidang melalui (4, 0, 4), normal (2, -1, 0); cari persamaan dan satu titik lain.
99. Bidang melalui (5, 1, 3), normal (3, 2, 1); cari persamaan dan satu titik lain.
100. Bidang melalui (6, 2, 2), normal (1, 1, 2); cari persamaan dan satu titik lain.
101. Bidang melalui (7, -2, 1), normal (2, 0, -2); cari persamaan dan satu titik lain.
102. Bidang melalui (8, -1, 0), normal (3, -1, -1); cari persamaan dan satu titik lain.
103. Apakah bidang 1x-2y=0 tegak lurus bidang 1x-2y+1z=1?
104. Apakah bidang 2x-1y+1z=1 tegak lurus bidang -1x-2y=0?
105. Apakah bidang 3x+2z=2 tegak lurus bidang 3x+3z=-1?
106. Apakah bidang 1x+1y+3z=3 tegak lurus bidang 1x-1y=-2?
107. Apakah bidang 2x-2y+4z=4 tegak lurus bidang 2x-2y+5z=-3?
108. Apakah bidang 3x-1y=5 tegak lurus bidang -1x-3y=-4?
109. Apakah bidang 1x+1z=6 tegak lurus bidang 1x+2z=-5?
110. Apakah bidang 2x+1y+2z=7 tegak lurus bidang 1x-2y=-6?
111. Apakah bidang 3x-2y+3z=8 tegak lurus bidang 3x-2y+4z=-7?
112. Apakah bidang 1x-1y+4z=9 tegak lurus bidang -1x-1y=-8?
113. Potong garis (-2, 0, 3)+t(1, -1, -1) dengan bidang 1x+1y+1z=2.
114. Potong garis (-1, 1, 3)+t(1, 0, -1) dengan bidang 1x+1y+1z=3.
115. Potong garis (0, 2, 3)+t(1, 1, -1) dengan bidang 1x+1y+1z=4.
116. Potong garis (1, 0, 3)+t(1, -1, -1) dengan bidang 1x+1y+1z=5.
117. Potong garis (2, 1, 3)+t(1, 0, -1) dengan bidang 1x+1y+1z=6.
118. Potong garis (3, 2, 3)+t(1, 1, -1) dengan bidang 1x+1y+1z=7.
119. Potong garis (4, 0, 3)+t(1, -1, -1) dengan bidang 1x+1y+1z=8.
120. Potong garis (5, 1, 3)+t(1, 0, -1) dengan bidang 1x+1y+1z=9.
121. Buktikan determinan nol jika dan hanya jika kedua vektor tak nol sejajar.
122. Buktikan dua garis nonsejajar mempunyai tepat satu titik bersama.
123. Buktikan garis lewat titik dalam cakram berjari-jari r>0 memotong batasnya.
124. Apakah intersep sumbu x dapat berupa satu garis?
125. Bukti ekspansi (A+B)·(A−B).
126. Tunjukkan |A+B|² dan |A−B|² memberi hukum jajargenjang.
127. Untuk |A+B|=|A−B|, buktikan A·B=0.
128. Buktikan |A·B|≤|A||B| dari proyeksi.
129. Jika A,B,C tak nol dan saling ortogonal, xA+yB+zC=0, apa koefisiennya?
130. Jika A=(a,b,c), apa A·e1,A·e2,A·e3?
131. Definisikan hasil kali titik di R4 dan sifat SP1–4.
132. Buktikan sifat SP di R^n.
133. Apakah 0x+0y+0z=0 bidang?
134. Mengapa normal yang proporsional belum cukup untuk memastikan dua bidang sama?
135. Apakah garis berbentuk P+tD termasuk titik P−D?
136. Apakah perpindahan dua partikel yang bertemu pada satu koordinat selalu berarti pertemuan serentak?
137. Tunjukkan proyeksi tidak bergantung pada skala normal tak nol.

## 8. Kunci latihan dan pembahasan

1. (2, 5)+t(3, -2); sumbu x: t=5/2, X=(19/2, 0); sumbu y: t=-2/3, Y=(0, 19/3).
2. (-3, 1)+t(2, 4); sumbu x: t=-1/4, X=(-7/2, 0); sumbu y: t=3/2, Y=(0, 7).
3. (4, -1)+t(-2, 3); sumbu x: t=1/3, X=(10/3, 0); sumbu y: t=2, Y=(0, 5).
4. (0, 6)+t(4, 0); sumbu x: tidak ada; sumbu y: t=0, Y=(0, 6).
5. (-5, 2)+t(0, 3); sumbu x: t=-2/3, X=(-5, 0); sumbu y: tidak ada.
6. (0, 0)+t(0, -2); sumbu x: t=0, X=(0, 0); sumbu y: seluruh garis.
7. (0, 0)+t(3, 0); sumbu x: seluruh garis; sumbu y: t=0, Y=(0, 0).
8. (1, -4)+t(2, 3); sumbu x: t=4/3, X=(11/3, 0); sumbu y: t=-1/2, Y=(0, -11/2).
9. (3, 2)+t(-1, -2); sumbu x: t=1, X=(2, 0); sumbu y: t=3, Y=(0, -4).
10. (4, 4)+t(1, 1); sumbu x: t=-4, X=(0, 0); sumbu y: t=-4, Y=(0, 0).
11. t=-1/2, u=1/8, titik (1/2, 6); tidak terbukti bertemu pada waktu yang sama.
12. t=-1, u=-5/3, titik (-5, -3); tidak terbukti bertemu pada waktu yang sama.
13. t=2, u=-5/2, titik (0, 5); tidak terbukti bertemu pada waktu yang sama.
14. sejajar berbeda, kosong
15. t=-5, u=-3, titik (-5, -13); tidak terbukti bertemu pada waktu yang sama.
16. t=2, u=3, titik (0, -4); tidak terbukti bertemu pada waktu yang sama.
17. t=0, u=-4, titik (0, 0); tidak terbukti bertemu pada waktu yang sama.
18. t=29/13, u=15/13, titik (71/13, 35/13); tidak terbukti bertemu pada waktu yang sama.
19. sejajar berbeda, kosong
20. t=-2, u=1, titik (2, 2); tidak terbukti bertemu pada waktu yang sama.
21. t=-1/2, u=1/8, titik (1/2, 6); tidak terbukti bertemu pada waktu yang sama.
22. t=-1, u=-5/3, titik (-5, -3); tidak terbukti bertemu pada waktu yang sama.
23. 2x+3y=19; N=(2, 3), N·D=0, N·P=19; arah balik mengikuti solusi satu persamaan linear.
24. -4x+2y=14; N=(-4, 2), N·D=0, N·P=14; arah balik mengikuti solusi satu persamaan linear.
25. -3x-2y=-10; N=(-3, -2), N·D=0, N·P=-10; arah balik mengikuti solusi satu persamaan linear.
26. 4y=24; N=(0, 4), N·D=0, N·P=24; arah balik mengikuti solusi satu persamaan linear.
27. -3x=15; N=(-3, 0), N·D=0, N·P=15; arah balik mengikuti solusi satu persamaan linear.
28. 2x=0; N=(2, 0), N·D=0, N·P=0; arah balik mengikuti solusi satu persamaan linear.
29. 3y=0; N=(0, 3), N·D=0, N·P=0; arah balik mengikuti solusi satu persamaan linear.
30. -3x+2y=-11; N=(-3, 2), N·D=0, N·P=-11; arah balik mengikuti solusi satu persamaan linear.
31. 2x-1y=4; N=(2, -1), N·D=0, N·P=4; arah balik mengikuti solusi satu persamaan linear.
32. -1x+1y=0; N=(-1, 1), N·D=0, N·P=0; arah balik mengikuti solusi satu persamaan linear.
33. 2x+3y=19; N=(2, 3), N·D=0, N·P=19; arah balik mengikuti solusi satu persamaan linear.
34. -4x+2y=14; N=(-4, 2), N·D=0, N·P=14; arah balik mengikuti solusi satu persamaan linear.
35. 3x-2y=-4; arah (2, 3).
36. 2x+4y=-2; arah (-4, 2).
37. -2x+3y=-11; arah (-3, -2).
38. 4x=0; arah (0, 4).
39. 3y=6; arah (-3, 0).
40. -2y=0; arah (2, 0).
41. 3x=0; arah (0, 3).
42. 2x+3y=-10; arah (-3, 2).
43. -1x-2y=-7; arah (2, -1).
44. 1x+1y=8; arah (-1, 1).
45. 3x-2y=-4; arah (2, 3).
46. 2x+4y=-2; arah (-4, 2).
47. N·M=2; tidak.
48. N·M=0; ya.
49. N·M=-3; tidak.
50. N·M=0; ya.
51. N·M=-3; tidak.
52. N·M=0; ya.
53. N·M=0; ya.
54. N·M=0; ya.
55. N·M=2; tidak.
56. N·M=0; ya.
57. N·M=2; tidak.
58. N·M=0; ya.
59. Persamaan 13t² -8t -20=0; Δ=1104; t=(8±√1104)/26; titik diberikan dengan memasukkan tiap t ke (2, 5)+t(3, -2).
60. Persamaan 13t² -8t +20=0; Δ=-976; tidak ada.
61. Persamaan 13t² -16t +12=0; Δ=-368; tidak ada.
62. Persamaan 13t² +20t +8=0; Δ=-16; tidak ada.
63. Persamaan 13t² -22t -32=0; Δ=2148; t=(22±√2148)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
64. Persamaan 13t² -22t +8=0; Δ=68; t=(22±√68)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
65. Persamaan 13t² -20t +4=0; Δ=192; t=(20±√192)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
66. Persamaan 13t² -54t +52=0; Δ=212; t=(54±√212)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
67. Persamaan 16t² +0t -13=0; Δ=832; t=(0±√832)/32; titik diberikan dengan memasukkan tiap t ke (0, 6)+t(4, 0).
68. Persamaan 16t² +0t +27=0; Δ=-1728; tidak ada.
69. Persamaan 16t² -16t +25=0; Δ=-1344; tidak ada.
70. Persamaan 16t² +16t -1=0; Δ=320; t=(-16±√320)/32; titik diberikan dengan memasukkan tiap t ke (0, 6)+t(4, 0).
71. Persamaan 9t² +12t -20=0; Δ=864; t=(-12±√864)/18; titik diberikan dengan memasukkan tiap t ke (-5, 2)+t(0, 3).
72. Persamaan 9t² +12t +20=0; Δ=-576; tidak ada.
73. Persamaan 9t² +6t +46=0; Δ=-1620; tidak ada.
74. Persamaan 9t² -12t +4=0; Δ=0; t=2/3 (tangen); titik diberikan dengan memasukkan tiap t ke (-5, 2)+t(0, 3).
75. Dot=-12; koefisien=-2; proyeksi=(-2, -4, 2); sisa=(-3, 2, 1); norma √38, jarak √68; sisa·B=0.
76. Dot=-9; koefisien=-9/5; proyeksi=(-18/5, -9/5, 0); sisa=(-2/5, 4/5, 2); norma √21, jarak √44; sisa·B=0.
77. Dot=-8; koefisien=-4/5; proyeksi=(-12/5, 0, -4/5); sisa=(-3/5, 0, 9/5); norma √10, jarak √36; sisa·B=0.
78. Dot=-9; koefisien=-1/2; proyeksi=(-2, 1/2, 1/2); sisa=(0, 1/2, -1/2); norma √5, jarak √41; sisa·B=0.
79. Dot=-5; koefisien=-1; proyeksi=(-1, 2, 0); sisa=(0, 0, -1); norma √6, jarak √21; sisa·B=0.
80. Dot=4; koefisien=2/7; proyeksi=(4/7, -6/7, 2/7); sisa=(-4/7, -8/7, -16/7); norma √8, jarak √14; sisa·B=0.
81. Dot=4; koefisien=2/7; proyeksi=(6/7, 4/7, -2/7); sisa=(1/7, -11/7, -19/7); norma √11, jarak √17; sisa·B=0.
82. Dot=8; koefisien=8/17; proyeksi=(32/17, 8/17, 0); sisa=(2/17, -8/17, 3); norma √13, jarak √14; sisa·B=0.
83. Dot=5; koefisien=5/2; proyeksi=(5/2, 0, 5/2); sisa=(1/2, 1, -1/2); norma √14, jarak √6; sisa·B=0.
84. Dot=5; koefisien=5/6; proyeksi=(5/3, -5/6, -5/6); sisa=(7/3, 17/6, 11/6); norma √21, jarak √17; sisa·B=0.
85. Dot=19; koefisien=19/13; proyeksi=(57/13, -38/13, 0); sisa=(8/13, 12/13, 0); norma √29, jarak √4; sisa·B=0.
86. Dot=26; koefisien=1; proyeksi=(4, -3, 1); sisa=(2, 2, -2); norma √38, jarak √12; sisa·B=0.
87. Dot=9; koefisien=3/2; proyeksi=(3/2, 3, -3/2); sisa=(11/2, -3, -1/2); norma √53, jarak √41; sisa·B=0.
88. Dot=17; koefisien=17/5; proyeksi=(34/5, 17/5, 0); sisa=(6/5, -12/5, -3); norma √74, jarak √45; sisa·B=0.
89. Dot=30; koefisien=3; proyeksi=(9, 0, 3); sisa=(0, 2, 0); norma √94, jarak √44; sisa·B=0.
90. Dot=40; koefisien=20/9; proyeksi=(80/9, -20/9, -20/9); sisa=(10/9, 2/9, 38/9); norma √108, jarak √46; sisa·B=0.
91. 1x+2y-2z=-15; titik lain (-1, -3, 4).
92. 2x+1y-1z=-8; titik lain (-1, -3, 3).
93. 3x=-3; titik lain (-1, -3, 2).
94. 1x-1y+1z=0; titik lain (-1, 0, 1).
95. 2x+2y+2z=6; titik lain (3, 0, 0).
96. 3x+1y-2z=6; titik lain (3, -5, -1).
97. 1x-1z=5; titik lain (3, -2, -2).
98. 2x-1y=8; titik lain (3, -2, 4).
99. 3x+2y+1z=20; titik lain (7, -2, 3).
100. 1x+1y+2z=12; titik lain (7, 1, 2).
101. 2x-2z=12; titik lain (7, -4, 1).
102. 3x-1y-1z=25; titik lain (7, -4, 0).
103. Dot normal 5; tidak.
104. Dot normal 0; ya.
105. Dot normal 15; tidak.
106. Dot normal 0; ya.
107. Dot normal 28; tidak.
108. Dot normal 0; ya.
109. Dot normal 3; tidak.
110. Dot normal 0; ya.
111. Dot normal 25; tidak.
112. Dot normal 0; ya.
113. t=-1, X=(-3, 1, 4).
114. semua titik.
115. t=-1, X=(-1, 1, 4).
116. t=-1, X=(0, 1, 4).
117. semua titik.
118. t=-1, X=(2, 1, 4).
119. t=-1, X=(3, 1, 4).
120. semua titik.
121. Jika B=kA maka determinan nol. Sebaliknya pilih koordinat A yang tak nol, pakai determinan nol untuk menunjukkan B=kA; k≠0.
122. Sistem tD-uE=Q-P memiliki determinan tak nol, sehingga solusi unik, dan satu titik tersebut ada.
123. Untuk W=P-C, |W|²≤r², diskriminan/4=(W·D)²+|D|²(r²-|W|²)≥0. Semua akar memberi titik batas.
124. Ya, garis y=0 berimpit dengan sumbu; jika paralel tak berimpit tidak ada.
125. Distribusi dan simetri membatalkan suku campuran; hasil |A|²−|B|².
126. Jumlah kedua norma kuadrat =2|A|²+2|B|², karena suku campuran berlawanan.
127. Kuadratkan, ekspansi dan kurangi: 4A·B=0. Untuk arah geometris keduanya tak nol.
128. B tak nol: |A−cB|²=|A|²−(A·B)²/|B|²≥0; B=0 langsung.
129. Dot dengan A memberi x|A|²=0, sehingga x=0; analog y=z=0.
130. a,b,c, karena basis unit hanya satu koordinat 1.
131. Dot=jumlah a_i b_i; simetri, distributif, homogen, positif definit mengikuti masing-masing sifat bilangan real.
132. Setiap identitas SP1–3 berlaku per komponen, lalu jumlahkan. SP4: jumlah a_i²≥0, nol jika dan hanya jika setiap a_i=0.
133. Bukan, seluruh R³. Jika konstanta tidak nol, himpunan kosong.
134. Konstanta harus mengalami faktor proporsional yang sama; jika tidak bidang sejajar berbeda.
135. Ya, t=−1. Pada sinar t≥0 titik tersebut tidak masuk.
136. Tidak, parameter masing-masing dapat berbeda, dan harus diperiksa domain waktu.
137. Untuk kB, koefisien menjadi c/k; dikalikan kB kembali cB.

## 9. Evaluasi mandiri

Kerjakan tanpa melihat kunci. Bedakan representasi, operasi, dan kondisi eksistensi. Sasaran 20/25; soal bukti harus menuliskan alasan.

1. Parametrik dari (3,−1) ke (−1,7); uji apakah (1,3) ada.
2. Intersep dari (2,−4)+t(1,2).
3. Intersep garis x=4.
4. Cari perpotongan (1,1)+t(2,3) dan (5,1)+u(−2,3).
5. Kenapa (0,0)+t(1,1) dan (0,3)+u(2,2) tidak bertemu?
6. Cari t dan u bagi (0,0)+t(3,1) dan (6,2)+u(−3,−1).
7. Bandingkan dua lintasan melalui (0,0) arah (1,2), dan melalui (2,2) arah (−1,0).
8. Ubah (−2,1)+t(3,5) ke persamaan biasa.
9. Persamaan garis melalui (1,4) normal (−2,3).
10. Apakah garis 2x+y=5 dan −x+2y=8 tegak lurus?
11. Garis horizontal dan vertikal apakah tegak lurus walau slope vertikal tak terdefinisi?
12. Potong garis (0,2)+t(1,0) dengan x²+y²=4.
13. Potong garis (0,4)+t(1,0) dengan x²+y²=9.
14. Potong garis (2,1)+t(0,1) dengan lingkaran pusat (2,3), r=4.
15. Buktikan setiap garis melalui titik interior cakram menghasilkan dua titik berbeda.
16. Hitung dot, norma, jarak A=(2,−3,4), B=(−1,1,2).
17. Proyeksikan A=(2,3,4) ke B=(1,1,0).
18. Proyeksikan A=(1,−1,2) ke B=(0,0,0).
19. Buktikan |A+B|²=|A|²+|B|² jika A·B=0 di R4.
20. Apakah tiga vektor unit standar R³ bebas linear?
21. Bidang melalui (1,2,3) normal (2,−1,4).
22. Tentukan apakah bidang x+y−z=1 dan x−y=4 tegak lurus.
23. Apakah 2x−4y+6z=8 dan x−2y+3z=5 sama?
24. Potong P=(1,2,0), D=(1,1,−1) dengan x+y+z=6.
25. Jarak (2,3,−1) ke bidang x+2y+2z=0.

## 10. Kunci evaluasi dan audit sumber

1. (3,−1)+t(−4,8); t=1/2, ya.
2. x-axis t=2, (4,0); y-axis t=−2, (0,−8).
3. (4,0) pada x; tidak ada pada y.
4. t=u=1; (3,4).
5. Arah proporsional, perpindahan (0,3) tidak proporsional dengan arah.
6. Garis berimpit, t+u=2. Jika t=u≥0, t=u=1.
7. Perpotongan (1,2), t=1,u=1: serentak jika satuan waktu sama.
8. 5x−3y=−13; normal (5,−3).
9. −2x+3y=10.
10. 2(−1)+1(2)=0, ya.
11. Ya, arah (1,0),(0,1) dot0.
12. t=0, satu titik (0,2).
13. t²=−7, tidak ada.
14. (1+t−3)²=16, t=6 atau −2; (2,7),(2,−1).
15. Δ/4=(W·D)²+|D|²(r²−|W|²)>0.
16. Dot=3; |A|=√29; A−B=(3,−4,2), jarak √29.
17. c=5/2, proyeksi (5/2,5/2,0), sisa (−1/2,1/2,4), dot sisa dan B=0.
18. Tak terdefinisi, penyebut nol.
19. Distribusi dan simetri; suku campuran 2A·B=0.
20. Ya, dot dengan tiap vektor memberikan masing-masing koefisien nol.
21. 2x−y+4z=12.
22. Dot (1,1,−1)·(1,−1,0)=0, ya.
23. Tidak, konstanta pertama semestinya 10 untuk berimpit; sejajar berbeda.
24. P dot N=3,D dot N=1,t=3, titik (4,5,−3).
25. |2+6−2|/√9=2.

**Audit:** R8 §§10.5–10.7 meliputi normal, konversi koordinat, perpendicularity, SP1–4 di R³/Rⁿ, proyeksi, norma/jarak, kebebasan tiga vektor ortogonal, basis koordinat, persamaan bidang dan normal pasangan bidang. R1 §§10.3–10.4 mencakup sejajar jika dan hanya jika determinan nol, garis parametrik, intersep kedua sumbu, perpotongan lintasan, lingkaran berpusat sembarang dan bukti cakram, serta ekuivalensi persamaan biasa.

Sumber p238 dan p242 diuji secara aljabar; koreksi ditulis eksplisit. Semua soal latihan dan evaluasi merupakan contoh baru; tidak menyalin kumpulan soal sumber.
