# Bab 14.2 — Matriks, determinan dan aturan Cramer

Kita pernah mengatur koordinat sebagai pasangan atau tiga bilangan, dan memecahkan sistem persamaan dengan eliminasi. Sekarang kita menata koefisien ke dalam satu objek; determinan menguji kapan solusi tunggal terjamin. Ini jembatan menuju aljabar linear, bukan pengganti domain Linear Algebra yang kelak membahas teori umum.

**Sumber utama:** R1 Serge Lang, *Basic Mathematics*, 1971, Bab 17 §§1–6 hlm. 401–426; bagian indeks mulai 427. Jawaban terpilih A-42–A-44 (PDF 490–492) dan sistem persamaan Bab 2 hlm. 53–59 ditelaah silang. Semua uraian, soal dan ilustrasi baru.

## A. Mengenal matriks dan vektor kolom/baris

*Matriks* berasal dari Latin *matrix*, induk/wadah. Dalam konteks matematika, ia adalah susunan entri teratur. Matriks berukuran $m\times n$ memiliki m baris dan n kolom. Kelak ia dapat merepresentasikan pemetaan linear setelah basis dipilih, tetapi saat ini kita mempelajari susunan 2×2 dan 3×3.

```math
A=\begin{pmatrix}4&-2\\7&1\end{pmatrix}
=\begin{pmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{pmatrix}.
```

Indeks pertama selalu **baris**, kedua **kolom**. Jadi $a_{12}=-2$, bukan 7. *Entri* berarti unsur di satu posisi; *komponen* (Latin *componere*, menyusun) menamai bagian objek. Baris $A_1=(4,-2), A_2=(7,1)$. Kolom $A^1=(4,7)^T,A^2=(-2,1)^T$.

Superskrip 1 atau 2 pada A di notasi ini adalah label, bukan pangkat. Vektor (Latin *vehere*, membawa) adalah susunan komponen; berbentuk baris atau kolom. Dalam bab ini cukup definisi komponen dan operasi dasar, tidak mengasumsikan teori ruang vektor.

![Pembacaan indeks dan transpose](assets/ch14-02-index.svg)

Contoh 3×3:

```math
M=\begin{pmatrix}2&1&-4\\5&0&3\\-2&9&6\end{pmatrix}.
```

Baris kedua $(5,0,3)$, kolom pertama $(2,5,-2)^T$, $m_{32}=9$. Diagonal utama berisi $m_{11}=2,m_{22}=0,m_{33}=6$. *Diagonal* berasal dari Yunani *dia*, melintasi dan *gonia*, sudut; di sini entri dengan indeks sama.

Jumlah dua vektor berdimensi sama diperoleh per komponen. $(2,5,-2)^T+(1,0,9)^T=(3,5,7)^T$; $3(2,5,-2)^T=(6,15,-6)^T$. Jumlah baris kedua dan ketiga $=(3,9,9)$. Jumlah kolom kedua dan ketiga $=(-3,3,15)^T$; kolom pertama dan ketiga $(-2,8,4)^T$. Tidak menjumlahkan dua panjang berbeda; baris dan kolom harus dinyatakan dengan orientasi yang sesuai.

*Transpose* (Latin *transponere*, memindahkan) menukar baris dengan kolom: $(A^T)_{ij}=a_{ji}$. Lang memakai notasi ${}^tA$; keduanya sama. Untuk M,

```math
M^T=\begin{pmatrix}2&5&-2\\1&0&9\\-4&3&6\end{pmatrix}.
```

Diagonal tidak berubah karena i=j. Transpose dua kali mengembalikan matriks semula, $((A^T)^T)_{ij}=((A^T)_{ji})=a_{ij}$. Ini fakta definisional, bukan tebakan dari contoh.

## B. Determinan 2×2: satu bilangan dan informasi sistem

*Determinan* (Latin *determinare*, menetapkan batas/menentukan) matriks persegi adalah skalar, bukan matriks atau nilai mutlak. Untuk 2×2 definisikan

```math
D(A)=\det A=\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc.
```

Tanda dua garis vertikal di sini berarti determinan; hasil boleh negatif. Misal $\det\begin{pmatrix}-3&7\\2&5\end{pmatrix}=-15-14=-29$. Jangan keliru menghitung $ad+bc$ atau hanya hasil kali diagonal utama.

Untuk matriks rotasi $R=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$, determinan $\cos^2\theta+\sin^2\theta=1$ untuk setiap real θ. Matriks simetris $S=\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ punya determinan $\cos^2\theta-\sin^2\theta=\cos2\theta$. Untuk θ=$\pi,\pi/2,\pi/3,\pi/4$ hasil S berturut-turut 1,−1,−1/2,0. Jadi bentuk serupa tidak selalu determinan 1.

Geometri memberi makna tambahan terhadap determinan. Dua kolom B dan C merupakan sisi-sisi jajargenjang.

Jika $B=(b_1,b_2)\ne0$, panjang alas adalah $|B|$. Vektor satuan tegak lurus alas dapat dipilih

```math
n=\frac{(-b_2,b_1)}{|B|}.
```

Tinggi jajargenjang adalah nilai mutlak proyeksi skalar C pada n. Oleh sebab itu, luasnya

```math
|B|\cdot|C\cdot n|=|b_1c_2-b_2c_1|=|D(B,C)|.
```

Jika B nol, luas dan determinan sama-sama nol. Jadi hubungan dengan luas benar berdasarkan definisi proyeksi dan rumus luas jajargenjang, bukan sekadar kesamaan gambar.

Misalnya B=(3,0) dan C=(1,2): alas 3 dan tinggi 2, sehingga luas 6. Determinan sebelum pertukaran kolom adalah 6; sesudah pertukaran menjadi −6. Tanda menyimpan informasi orientasi, sedangkan luas menggunakan nilai mutlak. Jika sisi-sisi sejajar, tingginya nol.

![Jajargenjang dua vektor](assets/ch14-02-parallelogram.svg)

Perhatikan sistem $ax+by=u,\ cx+dy=v$. *Koefisien* ialah pengali variabel; ruas kanan u,v adalah konstanta. Jika $\Delta=ad-bc\ne0$, eliminasi y dengan mengalikan persamaan pertama d dan kedua b lalu mengurangkan menghasilkan $\Delta x=du-bv$. Untuk y, gabungkan a kali persamaan kedua dikurangi c kali yang pertama: $\Delta y=av-cu$. Karena Δ bukan nol,

```math
x=\frac{du-bv}{\Delta},\quad y=\frac{av-cu}{\Delta}.
```

Ini memberi **keunikan** bila solusi ada. Keberadaan dibuktikan dengan substitusi:

```math
a x+b y=\frac{adu-abv+bav-bcu}{\Delta}=u,\quad
cx+dy=\frac{cdu-cbv+dav-dcu}{\Delta}=v.
```

Jadi keduanya pasti solusi. Dengan mengganti kolom koefisien x atau y oleh kolom konstanta:

```math
x=\frac{\det\begin{pmatrix}u&b\\v&d\end{pmatrix}}{\det A},\quad
y=\frac{\det\begin{pmatrix}a&u\\c&v\end{pmatrix}}{\det A}.
```

Contoh $4x-y=9,\ 2x+3y=1$: Δ=14; pembilang x=28 dan pembilang y=−14. Maka x=2,y=−1; cek 8+1=9,4−3=1. Bila Δ=0, rumus tidak berlaku: $x+y=2,2x+2y=5$ tidak konsisten, sedangkan $x+y=2,2x+2y=4$ punya tak berhingga solusi. Jangan menyamakan nol determinan dengan "pasti tidak ada solusi".

Hasil $\det A^T=ad-cb=ad-bc$ menggunakan komutativitas perkalian skalar. Transpose tidak mengubah determinan, meskipun umumnya mengubah matriks.

## C. Sifat D1–D6 dan alasan aturan determinan 2×2

Tuliskan $D(B,C)$ untuk determinan dengan kolom B,C. Jika $B=(b_1,b_2)^T,C=(c_1,c_2)^T$, $D(B,C)=b_1c_2-b_2c_1$. Sifat berikut diturunkan, bukan perintah hafalan.

**D1 (aditif terpisah):** $D(B+P,C)=D(B,C)+D(P,C)$, karena $(b_1+p_1)c_2-(b_2+p_2)c_1$ terurai. Di kolom kanan $D(B,C+Q)=b_1(c_2+q_2)-b_2(c_1+q_1)=D(B,C)+D(B,Q)$.

**D2 (homogen terpisah):** $D(tB,C)=(tb_1)c_2-(tb_2)c_1=tD(B,C)$; $D(B,tC)=b_1(tc_2)-b_2(tc_1)=tD(B,C)$. Gabungan D1 dan D2 disebut *bilinear* (dua argumen, linear pada tiap argumen bila yang lain tetap). Mengalikan semua entri dengan t mengalikan det dengan $t^2$, bukan t; terapkan D2 dua kali.

**D3 (normalisasi):** vektor satuan standar $e_1=(1,0)^T,e_2=(0,1)^T$; matriks identitas $I_2=(e_1,e_2)$ mempunyai det 1. Vektor satuan standar punya satu komponen 1 dan lainnya 0; vektor panjang 1 tidak harus salah satu dari keduanya. *Identitas* berarti objek yang mempertahankan unsur pada operasi yang sesuai.

**D4 (berganti/alternating):** $D(B,B)=b_1b_2-b_2b_1=0$. Kolom nol juga memberi nol; jika $C=tB$, D2 dan D4 memberi nol.

**D5 (tambah kelipatan kolom):** $D(B+tC,C)=D(B,C)+tD(C,C)=D(B,C)$, demikian pula $D(B,C+tB)=D(B,C)+tD(B,B)=D(B,C)$. Tidak boleh menerapkan ini terhadap pengalian kolom sendirian, karena operasi tersebut mengubah nilai menurut D2.

**D6 (tukar kolom):** $0=D(B+C,B+C)=D(B,B)+D(B,C)+D(C,B)+D(C,C)$, jadi $D(C,B)=-D(B,C)$. Disebut *antikomutatif* (Yunani *anti*, berlawanan; komutatif berarti boleh dipertukarkan). Bukti langsung komponen $c_1b_2-c_2b_1=-(b_1c_2-b_2c_1)$. Dengan transpose, semua sifat operasi kolom juga berlaku pada baris.

Contoh $D((2,3)^T,(5,7)^T)=14-15=-1$. Tambahkan −2 kali kolom pertama ke kedua: kolom kedua menjadi (1,1), determinan 2−3=−1. Tukar kolom memberi 1. Skala keduanya dengan 3 memberi −9.

**Pembuktian Cramer dari sifat.** Bentuk sistem menjadi $xA+yB=C$. D1, D2, D4 memberi

```math
D(C,B)=D(xA+yB,B)=xD(A,B)+yD(B,B)=xD(A,B).
```

Untuk y, $D(A,C)=D(A,xA+yB)=xD(A,A)+yD(A,B)=yD(A,B)$. Bagi dengan determinan nonnol. Ini juga menjelaskan mengapa posisi **kolom** yang diganti penting. Jika memakai $D(C,A)$, baik pembilang maupun penyebut harus urutan terbalik; $D(C,A)/D(A,B)$ memiliki tanda salah untuk y.

**Dot product berbeda dari determinan.** Untuk baris $U=(u_1,u_2),V=(v_1,v_2)$, $U\cdot V=u_1v_1+u_2v_2$. Komutatif karena perkalian skalar, distributif karena jumlah; $U\cdot U=u_1^2+u_2^2>0$ jika $U\ne0$. Vektor tidak nol dapat mempunyai dot nol: (2,1)·(−1,2)=0. Tidak demikian dengan det diri sendiri: D(U,U)=0 selalu. Contoh (−3,5)·(4,−2)=−22. Pengetahuan ini menyambung pembahasan geometri sebelumnya.

## D. Determinan orde tiga dan ekspansi kofaktor

*Orde* (Latin *ordo*, susunan) di sini ukuran matriks persegi. Untuk 3×3 $A=(a_{ij})$, **minor** (Latin *minor*, lebih kecil) $A_{ij}$ ialah matriks 2×2 tersisa setelah baris i dan kolom j dihapus; nilai determinannya adalah minor numerik. *Kofaktor* adalah $(-1)^{i+j}D(A_{ij})$, yaitu minor numerik diberi tanda. Tanda membentuk pola:

```math
\begin{pmatrix}+&-&+\\-&+&-\\+&-&+\end{pmatrix}.
```

![Pola tanda dan penghapusan baris/kolom](assets/ch14-02-cofactor.svg)

Definisi menurut baris pertama:

```math
D(A)=a_{11}(a_{22}a_{33}-a_{23}a_{32})
-a_{12}(a_{21}a_{33}-a_{23}a_{31})
+a_{13}(a_{21}a_{32}-a_{22}a_{31}).
```

Inilah ekspansi, dari Latin *expandere*, membentangkan. Enam suku setelah distributivitas:

```math
a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}
-a_{13}a_{22}a_{31}-a_{12}a_{21}a_{33}-a_{11}a_{23}a_{32}.
```

Setiap suku memilih satu entri dari tiap baris dan kolom; tanda sesuai paritas permutasi tiga indeks (Bab 12.2). Tidak perlu hafalkan enam suku: cukup minor dan tanda.

**Mengapa baris/kolom lain boleh?** Untuk baris kedua, ekspansi:

```math
-a_{21}(a_{12}a_{33}-a_{13}a_{32})
+a_{22}(a_{11}a_{33}-a_{13}a_{31})
-a_{23}(a_{11}a_{32}-a_{12}a_{31}).
```

Jika dibentangkan, enam suku sama (urutannya berbeda). Baris ketiga:

```math
a_{31}(a_{12}a_{23}-a_{13}a_{22})
-a_{32}(a_{11}a_{23}-a_{13}a_{21})
+a_{33}(a_{11}a_{22}-a_{12}a_{21}).
```

Setiap suku juga sama. Ekspansi kolom pertama memilih a11,a21,a31 beserta minor dan pola tanda +−+; kolom kedua memilih a12,a22,a32 dengan −+−; kolom ketiga memilih a13,a23,a33 dengan +−+. Untuk menguji eksplisit kolom kedua:

```math
-a_{12}(a_{21}a_{33}-a_{23}a_{31})
+a_{22}(a_{11}a_{33}-a_{13}a_{31})
-a_{32}(a_{11}a_{23}-a_{13}a_{21}).
```

Kolom pertama dan ketiga analog karena setiap suku terdiri dari satu entri kolom tersebut; tanda minor +/− sudah mengatur keenam kombinasi. Secara lengkap untuk kolom pertama:

```math
a_{11}(a_{22}a_{33}-a_{23}a_{32})
-a_{21}(a_{12}a_{33}-a_{13}a_{32})
+a_{31}(a_{12}a_{23}-a_{13}a_{22});
```

untuk kolom ketiga:

```math
a_{13}(a_{21}a_{32}-a_{22}a_{31})
-a_{23}(a_{11}a_{32}-a_{12}a_{31})
+a_{33}(a_{11}a_{22}-a_{12}a_{21}).
```

Masing-masing memuat persis enam suku definisi. Karena transpose menukar baris dengan kolom dan det 2×2 minor tetap, $\det A^T=\det A$.

Contoh

```math
T=\begin{pmatrix}2&0&-1\\3&4&5\\1&0&6\end{pmatrix}.
```

Ekspansi kolom kedua hanya satu kontribusi: $+4\det\begin{pmatrix}2&-1\\1&6\end{pmatrix}=4(12+1)=52$. Cek baris pertama: $2(24-0)-0+(-1)(0-4)=52$. Gunakan baris/kolom sebanyak nol mungkin, tetapi tetap perhatikan tanda.

Pada matriks diagonal diag(a,b,c), det abc. Pada matriks segitiga atas (semua entri di bawah diagonal nol) atau bawah (semua di atas nol), ekspansi mudah juga memberi $a_{11}a_{22}a_{33}$. Kata *segitiga* mengacu pada wilayah entri yang boleh nonnol; bukan bentuk geometris matriks.

## E. Sifat D1–D6 orde tiga, kombinasi linear dan Vandermonde

Tuliskan $D(P,Q,R)$ dengan kolom dimensi tiga. D1 dan D2 berlaku **untuk masing-masing dari tiga kolom**, bukan secara serentak. Buktikan dengan ekspansi enam suku: setiap suku memiliki tepat satu komponen dari P, sehingga mengganti P dengan B+C dan mendistribusikan setiap komponen memberi enam suku untuk B dan enam untuk C.

Ganti Q atau R argumen identik; contoh pada Q, dua suku $p_1(q_2+s_2)r_3-p_1(q_3+s_3)r_2$ terurai menjadi dua pasangan. D2: mengganti satu kolom dengan t kali kolom itu memberi tepat satu faktor t per monomial.

Argumen ini berlaku pada P,Q,R, termasuk t=0. Karena determinant linear di tiap kolom terpisah, disebut *multilinear* (Latin *multus*, banyak; linear dalam satu slot).

D3: tiga kolom satuan standar $e_1,e_2,e_3$ membentuk $I_3=\operatorname{diag}(1,1,1)$; det 1. D4: jika P=Q, ekspansi kolom ketiga memberikan minor dengan dua kolom sama setelah setiap penghapusan baris; semua nol. Jika Q=R, ekspansi kolom pertama; jika P=R, ekspansi kolom kedua. Jadi semua pasangan tercakup.

D5: $D(P,Q+tP,R)=D(P,Q,R)+tD(P,P,R)=D(P,Q,R)$. Demikian untuk menambah kolom ketiga ke pertama ($D(P+tR,Q,R)=D(P,Q,R)+tD(R,Q,R)$), kolom kedua ke pertama, kolom ketiga ke kedua, atau setiap pasangan berbeda; suku tambahan memuat kolom berulang.

D6: untuk dua kolom berdekatan, misal Q,R, $0=D(P,Q+R,Q+R)=D(P,Q,R)+D(P,R,Q)$ oleh D1 dan D4. Untuk P,Q: $0=D(P+Q,P+Q,R)$ dengan alasan sama. Menukar pertama dan ketiga: tiga pertukaran berdekatan $(P,Q,R)\to(Q,P,R)\to(Q,R,P)\to(R,Q,P)$, tanda $(-1)^3=-1$. Dengan transpose, pertukaran baris juga tanda negatif dan menambah kelipatan baris lain tidak mengubah det. Mengalikan semua komponen oleh t memberi $D(tA)=t^3D(A)$.

Contoh hitung cepat:

```math
D\begin{pmatrix}3&2&1\\6&5&4\\9&8&7\end{pmatrix}.
```

Baris kedua dikurangi 2 kali pertama menjadi (0,1,2); baris ketiga dikurangi 3 kali pertama menjadi (0,2,4); lalu baris ketiga dikurangi 2 kali baris kedua menjadi 0. Jadi determinan nol. Untuk contoh nonnol

```math
D\begin{pmatrix}2&1&4\\1&3&2\\3&4&5\end{pmatrix},
```

baris ketiga dikurangi baris pertama dan kedua menjadi (0,0,−1). Ekspansi baris ketiga $(-1)(2\cdot3-1\cdot1)=-5$. Ini operasi yang mempertahankan determinan, bukan eliminasi tanpa mencatat perubahan.

**Vandermonde.** Matriks dengan baris $(1,x_i,x_i^2)$ untuk $i=1,2,3$ dinamai dari matematikawan Alexandre-Théophile Vandermonde. Kurangi baris 1 dari baris 2 dan 3; ekspansi kolom pertama memberi

```math
\begin{vmatrix}x_2-x_1&(x_2-x_1)(x_2+x_1)\\x_3-x_1&(x_3-x_1)(x_3+x_1)\end{vmatrix}
=(x_2-x_1)(x_3-x_1)(x_3-x_2).
```

Faktor dengan selisih nol tidak dibagi; D2 sah bahkan jika faktor nol. Rumus berlaku juga bila dua x sama.

*Komposisi* (Latin *componere*, menyusun) penjumlahan vektor dengan skalar dinamakan kombinasi linear. Jika $P=\sum_{j=1}^n t_j B_j$, D1 berulang dan D2 menghasilkan

```math
D(P,Q,R)=\sum_{j=1}^n t_j D(B_j,Q,R).
```

Bukti induksi: satu suku D2; pisahkan suku terakhir dengan D1 lalu gunakan hipotesis. Untuk Q, $D(P,\sum t_j B_j,R)=\sum t_jD(P,B_j,R)$; untuk R, $D(P,Q,\sum t_jB_j)=\sum t_jD(P,Q,B_j)$. Tepat n suku bila hanya satu kolom berupa kombinasi. Jika dua kolom masing-masing jumlah dua suku, hasil empat suku, bukan dua. Jebakan: det tidak linear terhadap seluruh matriks secara bersamaan karena banyak slot berubah.

## F. Aturan Cramer orde tiga: kandidat, keberadaan, keunikan

Nama Cramer merujuk matematikawan Gabriel Cramer. Sistem tiga persamaan $a_{i1}x_1+a_{i2}x_2+a_{i3}x_3=b_i$ disusun dengan kolom koefisien $P,Q,R$ dan ruas kanan B:

```math
x_1 P+x_2Q+x_3R=B.
```

Jika $\Delta=D(P,Q,R)\ne0$, kandidat:

```math
x_1=\frac{D(B,Q,R)}{\Delta},\quad x_2=\frac{D(P,B,R)}{\Delta},\quad x_3=\frac{D(P,Q,B)}{\Delta}.
```

Untuk x1, $D(B,Q,R)=x_1D(P,Q,R)+x_2D(Q,Q,R)+x_3D(R,Q,R)=x_1\Delta$. Untuk x2, $D(P,B,R)=x_1D(P,P,R)+x_2D(P,Q,R)+x_3D(P,R,R)=x_2\Delta$. Untuk x3, $D(P,Q,B)=x_1D(P,Q,P)+x_2D(P,Q,Q)+x_3D(P,Q,R)=x_3\Delta$. Perhatikan semua penyebut sama. Ini **keunikan bersyarat**, belum membuktikan keberadaan.

R1 membedakan teorema kandidat dan keberadaan, menyatakan keberadaan untuk nonnol determinan tanpa bukti. Kita berikan argumen konstruktif setara dengan eliminasi, tanpa memakai teorema lanjut. Δ nonnol berarti kolom pertama P tidak nol, jadi ada entri nonnol. Tukar baris agar pivot $p=a_{11}\ne0$. Pertukaran tanda saja tetap nonnol. Kurangi kelipatan baris pertama dari baris dua dan tiga agar entri pertama keduanya nol; lakukan operasi yang sama pada B. Matriks hasil:

```math
\begin{pmatrix}p&u&v\\0&a&b\\0&c&d\end{pmatrix}.
```

Det = $p(ad-bc)\ne0$. Jadi blok bawah punya det nonnol, dan teorema 2×2 sebelumnya menjamin solusi tunggal x2,x3 untuk dua persamaan bawah. Karena p nonnol, persamaan atas memberi nilai x1 tunggal. Operasi baris dapat dibalik, jadi solusi hasil memenuhi sistem asli. Karena kandidat Cramer diperlukan untuk semua solusi, ia adalah solusi tersebut. *Pivot* (Prancis *pivot*, poros) ialah entri nonnol yang digunakan untuk eliminasi. Bukti ini tidak memerlukan matriks invers.

Contoh:

```math
\begin{cases}
2x+y-z=1\\x+3y+2z=3\\3x-y+z=2
\end{cases}
```

$\Delta=2(3+2)-1(1-6)+(-1)(-1-9)=25$.
Penggantian kolom memberi tiga pembilang, dihitung secara terpisah:

```math
\Delta_x=\begin{vmatrix}1&1&-1\\3&3&2\\2&-1&1\end{vmatrix}=5-(3-4)+(-1)(-3-6)=15;
\quad
\Delta_y=\begin{vmatrix}2&1&-1\\1&3&2\\3&2&1\end{vmatrix}
=2(3-4)-(1-6)+(-1)(2-9)=10;
\quad
\Delta_z=\begin{vmatrix}2&1&1\\1&3&3\\3&-1&2\end{vmatrix}
=2(6+3)-(2-9)+(-1-9)=15.
```

Jadi (x,y,z)=(3/5,2/5,3/5). Cek: $6/5+2/5-3/5=1$; $3/5+6/5+6/5=3$; $9/5-2/5+3/5=2$. Pola penggantian kolom tidak menjamin aritmetika benar; substitusi independen mendeteksi kekeliruan hitung.

**Ketergantungan linear.** Jika $x_1P+x_2Q+x_3R=0$ dengan minimal satu $x_i\ne0$, pilih slot terkait, ganti kolom itu oleh kombinasi, dan gunakan homogenitas serta D4. Misal x2 nonnol: $0=D(P,0,R)=x_2D(P,Q,R)$, sehingga Δ=0.

Bila Δ nonnol, solusi homogen hanya nol. Sebaliknya jika Δ=0, rumus Cramer tidak sah; eliminasi dapat menunjukkan tidak ada solusi atau tak berhingga. Contoh tiga persamaan x+y+z=1, 2x+2y+2z=2, x−y=0 punya keluarga (t,t,1−2t); ganti ruas kedua menjadi 3 menjadi tak konsisten. Jangan menganggap $\Delta=0$ memberi tiga jawaban 0/0.

Untuk koefisien pecahan, kalikan seluruh persamaan termasuk ruas kanan dengan penyebut bersama nonnol, bukan hanya satu entri. Misal $x/2+y-z=3$, kalikan 2: $x+2y-2z=6$, solusi tidak berubah. Secara komputasi eliminasi sering lebih hemat dibanding menghitung beberapa determinan; Cramer penting untuk teori kecil dan mengetahui struktur solusi. Dalam aljabar linear umum, stabilitas numerik dan kompleksitas akan dibahas terpisah.

## G. Latihan bertahap

Mulailah dari pembacaan matriks; lanjutkan ke perhitungan dua dan tiga dimensi; akhiri dengan pembuktian sifat. Setiap hasil determinan dan solusi sistem sebaiknya diperiksa dengan metode kedua atau substitusi.

1. Diketahui $A=\begin{pmatrix}3&2\\-1&4\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

2. Diketahui $A=\begin{pmatrix}-4&5\\2&-3\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

3. Diketahui $A=\begin{pmatrix}0&7\\-2&1\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

4. Diketahui $A=\begin{pmatrix}5&-3\\4&0\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

5. Diketahui $A=\begin{pmatrix}2&6\\1&3\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

6. Diketahui $A=\begin{pmatrix}-2&0\\0&-7\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

7. Diketahui $A=\begin{pmatrix}2&1&0\\-1&3&4\\5&2&-2\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

8. Diketahui $A=\begin{pmatrix}0&3&1\\2&-1&4\\5&0&2\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

9. Diketahui $A=\begin{pmatrix}1&2&3\\4&0&1\\-1&2&5\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

10. Diketahui $A=\begin{pmatrix}3&2&-1\\0&4&2\\0&0&-5\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

11. Diketahui $A=\begin{pmatrix}2&0&0\\1&-3&0\\4&6&2\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

12. Diketahui $A=\begin{pmatrix}0&-1&3\\4&2&5\\2&1&0\end{pmatrix}$. Tuliskan baris kedua, kolom pertama, diagonal utama, dan transpose.

13. Diketahui $A=\begin{pmatrix}2&1&0\\-1&3&4\\5&2&-2\end{pmatrix}$. Hitung jumlah kolom 1+2, baris 2+3, kolom 2+3 dan kolom 1+3.

14. Diketahui $A=\begin{pmatrix}0&3&1\\2&-1&4\\5&0&2\end{pmatrix}$. Hitung jumlah kolom 1+2, baris 2+3, kolom 2+3 dan kolom 1+3.

15. Diketahui $A=\begin{pmatrix}1&2&3\\4&0&1\\-1&2&5\end{pmatrix}$. Hitung jumlah kolom 1+2, baris 2+3, kolom 2+3 dan kolom 1+3.

16. Diketahui $A=\begin{pmatrix}3&2&-1\\0&4&2\\0&0&-5\end{pmatrix}$. Hitung jumlah kolom 1+2, baris 2+3, kolom 2+3 dan kolom 1+3.

17. Diketahui $A=\begin{pmatrix}2&0&0\\1&-3&0\\4&6&2\end{pmatrix}$. Hitung jumlah kolom 1+2, baris 2+3, kolom 2+3 dan kolom 1+3.

18. Hitung determinan $\begin{vmatrix}3&2\\-1&4\end{vmatrix}$, lalu cek dengan transpose.

19. Hitung determinan $\begin{vmatrix}-4&5\\2&-3\end{vmatrix}$, lalu cek dengan transpose.

20. Hitung determinan $\begin{vmatrix}0&7\\-2&1\end{vmatrix}$, lalu cek dengan transpose.

21. Hitung determinan $\begin{vmatrix}5&-3\\4&0\end{vmatrix}$, lalu cek dengan transpose.

22. Hitung determinan $\begin{vmatrix}2&6\\1&3\end{vmatrix}$, lalu cek dengan transpose.

23. Hitung determinan $\begin{vmatrix}-2&0\\0&-7\end{vmatrix}$, lalu cek dengan transpose.

24. Hitung determinan $\begin{vmatrix}1&-4\\-3&6\end{vmatrix}$, lalu cek dengan transpose.

25. Hitung determinan $\begin{vmatrix}0&0\\3&2\end{vmatrix}$, lalu cek dengan transpose.

26. Hitung determinan $\begin{vmatrix}7&1\\2&5\end{vmatrix}$, lalu cek dengan transpose.

27. Hitung determinan $\begin{vmatrix}-5&4\\6&-2\end{vmatrix}$, lalu cek dengan transpose.

28. Hitung determinan $\begin{vmatrix}3&0\\0&8\end{vmatrix}$, lalu cek dengan transpose.

29. Hitung determinan $\begin{vmatrix}1&2\\2&1\end{vmatrix}$, lalu cek dengan transpose.

30. Untuk $\theta=0$, tentukan determinan matriks $\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ dan matriks rotasi biasa.

31. Untuk $\theta=\pi/6$, tentukan determinan matriks $\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ dan matriks rotasi biasa.

32. Untuk $\theta=\pi/3$, tentukan determinan matriks $\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ dan matriks rotasi biasa.

33. Untuk $\theta=\pi/2$, tentukan determinan matriks $\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ dan matriks rotasi biasa.

34. Untuk $\theta=3\pi/4$, tentukan determinan matriks $\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ dan matriks rotasi biasa.

35. Untuk $\theta=\pi$, tentukan determinan matriks $\begin{pmatrix}\cos\theta&\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ dan matriks rotasi biasa.

36. Selesaikan sistem $\begin{cases}(3)x+(2)y=4\\(-1)x+(4)y=-6\end{cases}$ dengan aturan Cramer, lalu substitusi.

37. Selesaikan sistem $\begin{cases}(-4)x+(5)y=22\\(2)x+(-3)y=-12\end{cases}$ dengan aturan Cramer, lalu substitusi.

38. Selesaikan sistem $\begin{cases}0+(7)y=28\\(-2)x+(1)y=2\end{cases}$ dengan aturan Cramer, lalu substitusi.

39. Selesaikan sistem $\begin{cases}(5)x+(-3)y=-7\\(4)x+0=-8\end{cases}$ dengan aturan Cramer, lalu substitusi.

40. Selesaikan sistem $\begin{cases}(-2)x+0=-6\\0+(-7)y=0\end{cases}$ dengan aturan Cramer, lalu substitusi.

41. Selesaikan sistem $\begin{cases}(1)x+(-4)y=16\\(-3)x+(6)y=-24\end{cases}$ dengan aturan Cramer, lalu substitusi.

42. Selesaikan sistem $\begin{cases}(7)x+(1)y=37\\(2)x+(5)y=20\end{cases}$ dengan aturan Cramer, lalu substitusi.

43. Selesaikan sistem $\begin{cases}(-\frac{5}{2})x+(2)y=-15\\(2)x+(-\frac{2}{3})y=\frac{22}{3}\end{cases}$ dengan aturan Cramer, lalu substitusi.

44. Selesaikan sistem $\begin{cases}(\frac{3}{2})x+0=-\frac{3}{2}\\0+(\frac{8}{3})y=-\frac{16}{3}\end{cases}$ dengan aturan Cramer, lalu substitusi.

45. Selesaikan sistem $\begin{cases}(\frac{1}{2})x+(1)y=5\\(\frac{2}{3})x+(\frac{1}{3})y=\frac{11}{3}\end{cases}$ dengan aturan Cramer, lalu substitusi.

46. Hitung hasil kali titik $(4,-2)\cdot(-3,5)$ dan jelaskan jika nilainya nol.

47. Hitung hasil kali titik $(-2,6)\cdot(7,1)$ dan jelaskan jika nilainya nol.

48. Hitung hasil kali titik $(2,3)\cdot(3,-2)$ dan jelaskan jika nilainya nol.

49. Hitung hasil kali titik $(0,0)\cdot(4,5)$ dan jelaskan jika nilainya nol.

50. Hitung hasil kali titik $(5,-4)\cdot(5,-4)$ dan jelaskan jika nilainya nol.

51. Hitung determinan $\begin{vmatrix}2&1&0\\-1&3&4\\5&2&-2\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

52. Hitung determinan $\begin{vmatrix}0&3&1\\2&-1&4\\5&0&2\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

53. Hitung determinan $\begin{vmatrix}1&2&3\\4&0&1\\-1&2&5\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

54. Hitung determinan $\begin{vmatrix}3&2&-1\\0&4&2\\0&0&-5\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

55. Hitung determinan $\begin{vmatrix}2&0&0\\1&-3&0\\4&6&2\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

56. Hitung determinan $\begin{vmatrix}0&-1&3\\4&2&5\\2&1&0\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

57. Hitung determinan $\begin{vmatrix}1&2&1\\3&4&2\\1&2&1\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

58. Hitung determinan $\begin{vmatrix}5&0&2\\0&-1&3\\0&0&4\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

59. Hitung determinan $\begin{vmatrix}1&0&2\\3&0&4\\2&5&1\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

60. Hitung determinan $\begin{vmatrix}2&4&1\\3&1&-2\\0&5&3\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

61. Hitung determinan $\begin{vmatrix}4&1&2\\-3&2&-1\\1&0&5\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

62. Hitung determinan $\begin{vmatrix}2&0&0\\0&-3&0\\0&0&7\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

63. Hitung determinan $\begin{vmatrix}3&1&2\\1&4&5\\2&5&6\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

64. Hitung determinan $\begin{vmatrix}0&4&0\\2&1&3\\0&-2&5\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

65. Hitung determinan $\begin{vmatrix}1&2&3\\2&4&6\\4&1&0\end{vmatrix}$ dengan ekspansi baris kedua dan kolom ketiga. Bandingkan hasil.

66. Hitung determinan Vandermonde $\begin{vmatrix}1&1&1\\1&3&9\\1&5&25\end{vmatrix}$ dengan selisih baris.

67. Hitung determinan Vandermonde $\begin{vmatrix}1&-3&9\\1&2&4\\1&4&16\end{vmatrix}$ dengan selisih baris.

68. Hitung determinan Vandermonde $\begin{vmatrix}1&0&0\\1&2&4\\1&7&49\end{vmatrix}$ dengan selisih baris.

69. Hitung determinan Vandermonde $\begin{vmatrix}1&3&9\\1&3&9\\1&8&64\end{vmatrix}$ dengan selisih baris.

70. Hitung determinan Vandermonde $\begin{vmatrix}1&4&16\\1&1&1\\1&-2&4\end{vmatrix}$ dengan selisih baris.

71. Hitung determinan Vandermonde $\begin{vmatrix}1&2&4\\1&5&25\\1&1&1\end{vmatrix}$ dengan selisih baris.

72. Selesaikan sistem $\begin{cases}(2)x+(1)y+0=-6\\(-1)x+(3)y+(4)z=-8\\(5)x+(2)y+(-2)z=-12\end{cases}$ dengan Cramer dan cek solusi.

73. Selesaikan sistem $\begin{cases}0+(3)y+(1)z=2\\(2)x+(-1)y+(4)z=6\\(5)x+0+(2)z=-1\end{cases}$ dengan Cramer dan cek solusi.

74. Selesaikan sistem $\begin{cases}(1)x+(2)y+(3)z=-2\\(4)x+0+(1)z=-2\\(-1)x+(2)y+(5)z=-6\end{cases}$ dengan Cramer dan cek solusi.

75. Selesaikan sistem $\begin{cases}(3)x+(2)y+(-1)z=-4\\0+(4)y+(2)z=-10\\0+0+(-5)z=-5\end{cases}$ dengan Cramer dan cek solusi.

76. Selesaikan sistem $\begin{cases}(2)x+0+0=4\\(1)x+(-3)y+0=5\\(4)x+(6)y+(2)z=-4\end{cases}$ dengan Cramer dan cek solusi.

77. Selesaikan sistem $\begin{cases}0+(-1)y+(3)z=-1\\(4)x+(2)y+(5)z=-6\\(2)x+(1)y+0=-3\end{cases}$ dengan Cramer dan cek solusi.

78. Selesaikan sistem $\begin{cases}(5)x+0+(2)z=1\\0+(-1)y+(3)z=6\\0+0+(4)z=12\end{cases}$ dengan Cramer dan cek solusi.

79. Selesaikan sistem $\begin{cases}(\frac{1}{2})x+0+(1)z=-1\\(1)x+0+(\frac{4}{3})z=-\frac{4}{3}\\(\frac{1}{2})x+(\frac{5}{4})y+(\frac{1}{4})z=-\frac{11}{4}\end{cases}$ dengan Cramer dan cek solusi.

80. Selesaikan sistem $\begin{cases}(1)x+(2)y+(\frac{1}{2})z=2\\(1)x+(\frac{1}{3})y+(-\frac{2}{3})z=-\frac{1}{3}\\0+(\frac{5}{4})y+(\frac{3}{4})z=\frac{3}{2}\end{cases}$ dengan Cramer dan cek solusi.

81. Selesaikan sistem $\begin{cases}(2)x+(\frac{1}{2})y+(1)z=3\\(-1)x+(\frac{2}{3})y+(-\frac{1}{3})z=0\\(\frac{1}{4})x+0+(\frac{5}{4})z=-2\end{cases}$ dengan Cramer dan cek solusi.

82. Selesaikan sistem $\begin{cases}(1)x+0+0=-2\\0+(-1)y+0=3\\0+0+(\frac{7}{4})z=\frac{7}{4}\end{cases}$ dengan Cramer dan cek solusi.

83. Buktikan transposisi dua kali mengembalikan matriks.

84. Buktikan D1 pada kolom kedua untuk ordo 2.

85. Buktikan D2 pada kolom kedua.

86. Buktikan D5 pada kolom kedua.

87. Buktikan D6 dengan definisi komponen dan dengan D1/D4.

88. Jika D(A)=−4 untuk 2×2, berapa D(3A)?

89. Turunkan y pada aturan Cramer 2×2 dari $xA+yB=C$.

90. Tunjukkan hasil kali titik komutatif dan distributif.

91. Buktikan $U\cdot U>0$ untuk U nonnol.

92. Berikan dua vektor nonnol hasil kali titik nol tetapi determinan nonnol.

93. Tuliskan ekspansi determinan 3×3 menurut baris ketiga secara simbolik.

94. Tuliskan ekspansi menurut kolom kedua dan ketiga.

95. Buktikan det transpose pada 3×3.

96. Hitung determinan diagonal diag(a,b,c) dan segitiga atas/bawah dengan diagonal sama.

97. Buktikan D1 bagi kolom kedua dan ketiga orde 3.

98. Buktikan D2 bagi kolom kedua dan ketiga orde 3.

99. Buktikan D4 ketika kolom pertama sama ketiga atau kolom kedua sama ketiga.

100. Buktikan D5 jika kelipatan kolom ketiga ditambahkan ke pertama, atau kedua ke pertama, atau ketiga ke kedua.

101. Buktikan D6 untuk penukaran kolom pertama dan kedua.

102. Bagaimana tanda det jika kolom pertama dan ketiga ditukar? Bagaimana jika baris pertama dan ketiga ditukar?

103. Nyatakan D5 dan D6 untuk operasi baris.

104. Jika $Δ=7$ untuk 3×3, berapa determinan matriks setelah semua entri dikali −2?

105. Jika P adalah jumlah empat vektor, tulis ekspansi D(P,Q,R).

106. Buktikan multilinearitas untuk kombinasi linear pada slot pertama dan tulis untuk dua slot lain.

107. Turunkan rumus Cramer x2 dan x3 secara eksplisit.

108. Buktikan ketergantungan linear menyiratkan det nol.

109. Mengapa rumus kandidat Cramer belum membuktikan solusi ada?

110. Berikan sistem singular 3×3 tak konsisten dan konsisten.

### Latihan tambahan: operasi yang mempertahankan determinan

111. Diketahui vektor baris $U=(3,-2)$ dan $V=(1,5)$. Hitung $-2U+V$; tuliskan hasil sebagai vektor kolom.

112. Diketahui vektor baris $U=(1,4,-3)$ dan $V=(-2,0,1)$. Hitung $3U+V$; tuliskan hasil sebagai vektor kolom.

113. Diketahui vektor baris $U=(0,-5,2)$ dan $V=(4,2,-1)$. Hitung $-1U+V$; tuliskan hasil sebagai vektor kolom.

114. Diketahui vektor baris $U=(2,-3)$ dan $V=(3,7)$. Hitung $0U+V$; tuliskan hasil sebagai vektor kolom.

115. Dengan $\Delta=ad-bc\ne0$, selesaikan sistem $ax+by=2$, $cx+dy=-3$ secara simbolik dan jelaskan verifikasi.

116. Dengan $\Delta=ad-bc\ne0$, selesaikan sistem $ax+by=-4$, $cx+dy=1$ secara simbolik dan jelaskan verifikasi.

117. Dengan $\Delta=ad-bc\ne0$, selesaikan sistem $ax+by=7$, $cx+dy=5$ secara simbolik dan jelaskan verifikasi.

118. Dengan $\Delta=ad-bc\ne0$, selesaikan sistem $ax+by=0$, $cx+dy=0$ secara simbolik dan jelaskan verifikasi.

119. Hitung $\begin{vmatrix}2&1&3\\4&2&7\\1&3&2\end{vmatrix}$ seefisien mungkin memakai D5 dan ekspansi pada baris/kolom yang memiliki nol.

120. Hitung $\begin{vmatrix}3&2&1\\6&4&2\\1&-2&5\end{vmatrix}$ seefisien mungkin memakai D5 dan ekspansi pada baris/kolom yang memiliki nol.

121. Hitung $\begin{vmatrix}2&5&1\\1&3&2\\3&8&4\end{vmatrix}$ seefisien mungkin memakai D5 dan ekspansi pada baris/kolom yang memiliki nol.

122. Hitung $\begin{vmatrix}4&1&0\\3&2&0\\-2&5&7\end{vmatrix}$ seefisien mungkin memakai D5 dan ekspansi pada baris/kolom yang memiliki nol.

123. Hitung $\begin{vmatrix}1&2&4\\2&5&5\\3&7&7\end{vmatrix}$ seefisien mungkin memakai D5 dan ekspansi pada baris/kolom yang memiliki nol.

124. Hitung $\begin{vmatrix}3&1&4\\1&0&2\\4&1&5\end{vmatrix}$ seefisien mungkin memakai D5 dan ekspansi pada baris/kolom yang memiliki nol.

125. Buktikan keberadaan untuk sistem 2×2 dengan determinan nonnol tanpa mengutip aturan Cramer sebagai hasil akhir.

126. Jika suatu 3×3 memiliki kolom nol, apa determinannya? Jelaskan dari D2 maupun ekspansi.

## H. Evaluasi penguasaan

Kerjakan tanpa melihat solusi; target 20/25. Jika salah pada syarat determinan nonnol, bukti keberadaan atau aturan operasi kolom, ulangi bagian terkait.

1. Diketahui $A=\begin{pmatrix}5&-2\\1&4\end{pmatrix}$. Tuliskan a12 dan A transpose.

2. Hitung determinan $\begin{vmatrix}2&-3\\4&1\end{vmatrix}$.

3. Apakah determinan selalu nonnegatif? Beri contoh.

4. Buktikan determinan matriks rotasi bidang bernilai 1.

5. Selesaikan $2x+3y=7$, $x-y=1$.

6. Mengapa determinan nol tidak selalu berarti tidak ada solusi?

7. Jika D(B,C)=8, hitung D(B+3C,C).

8. Jika D(B,C)=8, hitung D(C,B).

9. Jika D(B,C)=8, hitung D(2B,-3C).

10. Berikan alasan D(B,B)=0.

11. Hitung $(3,-4)\cdot(4,3)$; jelaskan makna.

12. Tuliskan pola tanda kofaktor 3×3.

13. Hitung determinan $\begin{vmatrix}2&3&4\\0&-1&5\\0&0&6\end{vmatrix}$.

14. Hitung determinan $\begin{vmatrix}1&0&2\\2&3&1\\4&0&5\end{vmatrix}$.

15. Buktikan bahwa $\det A^T=\det A$ pada 3×3.

16. Jika det A=9 pada 3×3, hitung det(−A).

17. Jika kolom ketiga merupakan dua kali kolom kedua, apa det A?

18. Jika det A=6, tukar baris 1 dan 3, lalu tambahkan 5 kali baris 2 ke baris 1. Apa hasil det?

19. Hitung determinan matriks Vandermonde dengan x1=−1, x2=2, x3=4.

20. Jika kolom pertama $2U-3V$, tulis perluasan D.

21. Selesaikan sistem $x+y+z=6, x-y+z=2, x+y-z=0$ dengan determinan.

22. Buktikan rumus Cramer bagi x1 dengan D1–D4.

23. Buktikan kombinasi linear nontrivial nol memaksa determinan nol.

24. Jelaskan bukti keberadaan solusi bila determinan 3×3 nonnol.

25. Mengapa kita tidak selalu ingin memakai Cramer untuk sistem besar?

## I. Pembahasan latihan

1. Baris kedua $(-1,4)$; kolom pertama $\begin{pmatrix}3\\-1\end{pmatrix}$; diagonal $(3,4)$. Transpose $A^T=\begin{pmatrix}3&-1\\2&4\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

2. Baris kedua $(2,-3)$; kolom pertama $\begin{pmatrix}-4\\2\end{pmatrix}$; diagonal $(-4,-3)$. Transpose $A^T=\begin{pmatrix}-4&2\\5&-3\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

3. Baris kedua $(-2,1)$; kolom pertama $\begin{pmatrix}0\\-2\end{pmatrix}$; diagonal $(0,1)$. Transpose $A^T=\begin{pmatrix}0&-2\\7&1\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

4. Baris kedua $(4,0)$; kolom pertama $\begin{pmatrix}5\\4\end{pmatrix}$; diagonal $(5,0)$. Transpose $A^T=\begin{pmatrix}5&4\\-3&0\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

5. Baris kedua $(1,3)$; kolom pertama $\begin{pmatrix}2\\1\end{pmatrix}$; diagonal $(2,3)$. Transpose $A^T=\begin{pmatrix}2&1\\6&3\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

6. Baris kedua $(0,-7)$; kolom pertama $\begin{pmatrix}-2\\0\end{pmatrix}$; diagonal $(-2,-7)$. Transpose $A^T=\begin{pmatrix}-2&0\\0&-7\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

7. Baris kedua $(-1,3,4)$; kolom pertama $\begin{pmatrix}2\\-1\\5\end{pmatrix}$; diagonal $(2,3,-2)$. Transpose $A^T=\begin{pmatrix}2&-1&5\\1&3&2\\0&4&-2\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

8. Baris kedua $(2,-1,4)$; kolom pertama $\begin{pmatrix}0\\2\\5\end{pmatrix}$; diagonal $(0,-1,2)$. Transpose $A^T=\begin{pmatrix}0&2&5\\3&-1&0\\1&4&2\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

9. Baris kedua $(4,0,1)$; kolom pertama $\begin{pmatrix}1\\4\\-1\end{pmatrix}$; diagonal $(1,0,5)$. Transpose $A^T=\begin{pmatrix}1&4&-1\\2&0&2\\3&1&5\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

10. Baris kedua $(0,4,2)$; kolom pertama $\begin{pmatrix}3\\0\\0\end{pmatrix}$; diagonal $(3,4,-5)$. Transpose $A^T=\begin{pmatrix}3&0&0\\2&4&0\\-1&2&-5\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

11. Baris kedua $(1,-3,0)$; kolom pertama $\begin{pmatrix}2\\1\\4\end{pmatrix}$; diagonal $(2,-3,2)$. Transpose $A^T=\begin{pmatrix}2&1&4\\0&-3&6\\0&0&2\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

12. Baris kedua $(4,2,5)$; kolom pertama $\begin{pmatrix}0\\4\\2\end{pmatrix}$; diagonal $(0,2,0)$. Transpose $A^T=\begin{pmatrix}0&4&2\\-1&2&1\\3&5&0\end{pmatrix}$, karena setiap entri berpindah dari (i,j) ke (j,i).

13. Jumlah komponen yang menempati posisi sama: kolom 1+2 $\begin{pmatrix}3\\2\\7\end{pmatrix}$; baris 2+3 $(4,5,2)$; kolom 2+3 $\begin{pmatrix}1\\7\\0\end{pmatrix}$; kolom 1+3 $\begin{pmatrix}2\\3\\3\end{pmatrix}$.

14. Jumlah komponen yang menempati posisi sama: kolom 1+2 $\begin{pmatrix}3\\1\\5\end{pmatrix}$; baris 2+3 $(7,-1,6)$; kolom 2+3 $\begin{pmatrix}4\\3\\2\end{pmatrix}$; kolom 1+3 $\begin{pmatrix}1\\6\\7\end{pmatrix}$.

15. Jumlah komponen yang menempati posisi sama: kolom 1+2 $\begin{pmatrix}3\\4\\1\end{pmatrix}$; baris 2+3 $(3,2,6)$; kolom 2+3 $\begin{pmatrix}5\\1\\7\end{pmatrix}$; kolom 1+3 $\begin{pmatrix}4\\5\\4\end{pmatrix}$.

16. Jumlah komponen yang menempati posisi sama: kolom 1+2 $\begin{pmatrix}5\\4\\0\end{pmatrix}$; baris 2+3 $(0,4,-3)$; kolom 2+3 $\begin{pmatrix}1\\6\\-5\end{pmatrix}$; kolom 1+3 $\begin{pmatrix}2\\2\\-5\end{pmatrix}$.

17. Jumlah komponen yang menempati posisi sama: kolom 1+2 $\begin{pmatrix}2\\-2\\10\end{pmatrix}$; baris 2+3 $(5,3,2)$; kolom 2+3 $\begin{pmatrix}0\\-3\\8\end{pmatrix}$; kolom 1+3 $\begin{pmatrix}2\\1\\6\end{pmatrix}$.

18. Gunakan $ad-bc$: $(3)(4)-(2)(-1)=14$. Transpose memberi $\begin{vmatrix}3&-1\\2&4\end{vmatrix}=14$.

19. Gunakan $ad-bc$: $(-4)(-3)-(5)(2)=2$. Transpose memberi $\begin{vmatrix}-4&2\\5&-3\end{vmatrix}=2$.

20. Gunakan $ad-bc$: $(0)(1)-(7)(-2)=14$. Transpose memberi $\begin{vmatrix}0&-2\\7&1\end{vmatrix}=14$.

21. Gunakan $ad-bc$: $(5)(0)-(-3)(4)=12$. Transpose memberi $\begin{vmatrix}5&4\\-3&0\end{vmatrix}=12$.

22. Gunakan $ad-bc$: $(2)(3)-(6)(1)=0$. Transpose memberi $\begin{vmatrix}2&1\\6&3\end{vmatrix}=0$.

23. Gunakan $ad-bc$: $(-2)(-7)-(0)(0)=14$. Transpose memberi $\begin{vmatrix}-2&0\\0&-7\end{vmatrix}=14$.

24. Gunakan $ad-bc$: $(1)(6)-(-4)(-3)=-6$. Transpose memberi $\begin{vmatrix}1&-3\\-4&6\end{vmatrix}=-6$.

25. Gunakan $ad-bc$: $(0)(2)-(0)(3)=0$. Transpose memberi $\begin{vmatrix}0&3\\0&2\end{vmatrix}=0$.

26. Gunakan $ad-bc$: $(7)(5)-(1)(2)=33$. Transpose memberi $\begin{vmatrix}7&2\\1&5\end{vmatrix}=33$.

27. Gunakan $ad-bc$: $(-5)(-2)-(4)(6)=-14$. Transpose memberi $\begin{vmatrix}-5&6\\4&-2\end{vmatrix}=-14$.

28. Gunakan $ad-bc$: $(3)(8)-(0)(0)=24$. Transpose memberi $\begin{vmatrix}3&0\\0&8\end{vmatrix}=24$.

29. Gunakan $ad-bc$: $(1)(1)-(2)(2)=-3$. Transpose memberi $\begin{vmatrix}1&2\\2&1\end{vmatrix}=-3$.

30. Determinannya $\cos^2\theta-\sin^2\theta=\cos2\theta=1$; untuk matriks rotasi biasa selalu $\cos^2\theta+\sin^2\theta=1$.

31. Determinannya $\cos^2\theta-\sin^2\theta=\cos2\theta=1/2$; untuk matriks rotasi biasa selalu $\cos^2\theta+\sin^2\theta=1$.

32. Determinannya $\cos^2\theta-\sin^2\theta=\cos2\theta=-1/2$; untuk matriks rotasi biasa selalu $\cos^2\theta+\sin^2\theta=1$.

33. Determinannya $\cos^2\theta-\sin^2\theta=\cos2\theta=-1$; untuk matriks rotasi biasa selalu $\cos^2\theta+\sin^2\theta=1$.

34. Determinannya $\cos^2\theta-\sin^2\theta=\cos2\theta=0$; untuk matriks rotasi biasa selalu $\cos^2\theta+\sin^2\theta=1$.

35. Determinannya $\cos^2\theta-\sin^2\theta=\cos2\theta=1$; untuk matriks rotasi biasa selalu $\cos^2\theta+\sin^2\theta=1$.

36. Matriks koefisien $\begin{pmatrix}3&2\\-1&4\end{pmatrix}$, ruas kanan $\begin{pmatrix}4\\-6\end{pmatrix}$. Determinan 14; penggantian kolom memberi 28 dan -14. Jadi $x=2,y=-1$. Substitusi menghasilkan $\begin{pmatrix}4\\-6\end{pmatrix}$ pada sistem yang telah dibersihkan.

37. Matriks koefisien $\begin{pmatrix}-4&5\\2&-3\end{pmatrix}$, ruas kanan $\begin{pmatrix}22\\-12\end{pmatrix}$. Determinan 2; penggantian kolom memberi -6 dan 4. Jadi $x=-3,y=2$. Substitusi menghasilkan $\begin{pmatrix}22\\-12\end{pmatrix}$ pada sistem yang telah dibersihkan.

38. Matriks koefisien $\begin{pmatrix}0&7\\-2&1\end{pmatrix}$, ruas kanan $\begin{pmatrix}28\\2\end{pmatrix}$. Determinan 14; penggantian kolom memberi 14 dan 56. Jadi $x=1,y=4$. Substitusi menghasilkan $\begin{pmatrix}28\\2\end{pmatrix}$ pada sistem yang telah dibersihkan.

39. Matriks koefisien $\begin{pmatrix}5&-3\\4&0\end{pmatrix}$, ruas kanan $\begin{pmatrix}-7\\-8\end{pmatrix}$. Determinan 12; penggantian kolom memberi -24 dan -12. Jadi $x=-2,y=-1$. Substitusi menghasilkan $\begin{pmatrix}-7\\-8\end{pmatrix}$ pada sistem yang telah dibersihkan.

40. Matriks koefisien $\begin{pmatrix}-2&0\\0&-7\end{pmatrix}$, ruas kanan $\begin{pmatrix}-6\\0\end{pmatrix}$. Determinan 14; penggantian kolom memberi 42 dan 0. Jadi $x=3,y=0$. Substitusi menghasilkan $\begin{pmatrix}-6\\0\end{pmatrix}$ pada sistem yang telah dibersihkan.

41. Matriks koefisien $\begin{pmatrix}1&-4\\-3&6\end{pmatrix}$, ruas kanan $\begin{pmatrix}16\\-24\end{pmatrix}$. Determinan -6; penggantian kolom memberi 0 dan 24. Jadi $x=0,y=-4$. Substitusi menghasilkan $\begin{pmatrix}16\\-24\end{pmatrix}$ pada sistem yang telah dibersihkan.

42. Matriks koefisien $\begin{pmatrix}7&1\\2&5\end{pmatrix}$, ruas kanan $\begin{pmatrix}37\\20\end{pmatrix}$. Determinan 33; penggantian kolom memberi 165 dan 66. Jadi $x=5,y=2$. Substitusi menghasilkan $\begin{pmatrix}37\\20\end{pmatrix}$ pada sistem yang telah dibersihkan.

43. Kalikan persamaan pertama dengan 2 dan kedua dengan 3 untuk membersihkan penyebut. Matriks koefisien $\begin{pmatrix}-5&4\\6&-2\end{pmatrix}$, ruas kanan $\begin{pmatrix}-30\\22\end{pmatrix}$. Determinan -14; penggantian kolom memberi -28 dan 70. Jadi $x=2,y=-5$. Substitusi menghasilkan $\begin{pmatrix}-30\\22\end{pmatrix}$ pada sistem yang telah dibersihkan.

44. Kalikan persamaan pertama dengan 2 dan kedua dengan 3 untuk membersihkan penyebut. Matriks koefisien $\begin{pmatrix}3&0\\0&8\end{pmatrix}$, ruas kanan $\begin{pmatrix}-3\\-16\end{pmatrix}$. Determinan 24; penggantian kolom memberi -24 dan -48. Jadi $x=-1,y=-2$. Substitusi menghasilkan $\begin{pmatrix}-3\\-16\end{pmatrix}$ pada sistem yang telah dibersihkan.

45. Kalikan persamaan pertama dengan 2 dan kedua dengan 3 untuk membersihkan penyebut. Matriks koefisien $\begin{pmatrix}1&2\\2&1\end{pmatrix}$, ruas kanan $\begin{pmatrix}10\\11\end{pmatrix}$. Determinan -3; penggantian kolom memberi -12 dan -9. Jadi $x=4,y=3$. Substitusi menghasilkan $\begin{pmatrix}10\\11\end{pmatrix}$ pada sistem yang telah dibersihkan.

46. Jumlah hasil kali komponen: $(4)(-3)+(-2)(5)=-22$. Kedua vektor tidak tegak lurus.

47. Jumlah hasil kali komponen: $(-2)(7)+(6)(1)=-8$. Kedua vektor tidak tegak lurus.

48. Jumlah hasil kali komponen: $(2)(3)+(3)(-2)=0$. Kedua vektor nonnol dan saling tegak lurus.

49. Jumlah hasil kali komponen: $(0)(4)+(0)(5)=0$. Salah satu vektor nol; ini tidak menentukan arah.

50. Jumlah hasil kali komponen: $(5)(5)+(-4)(-4)=41$. Kedua vektor tidak tegak lurus.

51. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(-1)(2)+(3)(-4)+(4)(1)=-10$. Kolom ketiga: $(0)(-17)+(4)(1)+(-2)(7)=-10$. Kedua hasil sama, yaitu -10.

52. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(2)(-6)+(-1)(-5)+(4)(15)=53$. Kolom ketiga: $(1)(5)+(4)(15)+(2)(-6)=53$. Kedua hasil sama, yaitu 53.

53. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(4)(-4)+(0)(8)+(1)(-4)=-20$. Kolom ketiga: $(3)(8)+(1)(-4)+(5)(-8)=-20$. Kedua hasil sama, yaitu -20.

54. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(0)(10)+(4)(-15)+(2)(0)=-60$. Kolom ketiga: $(-1)(0)+(2)(0)+(-5)(12)=-60$. Kedua hasil sama, yaitu -60.

55. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(1)(0)+(-3)(4)+(0)(-12)=-12$. Kolom ketiga: $(0)(18)+(0)(-12)+(2)(-6)=-12$. Kedua hasil sama, yaitu -12.

56. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(4)(3)+(2)(-6)+(5)(-2)=-10$. Kolom ketiga: $(3)(0)+(5)(-2)+(0)(4)=-10$. Kedua hasil sama, yaitu -10.

57. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(3)(0)+(4)(0)+(2)(0)=0$. Kolom ketiga: $(1)(2)+(2)(0)+(1)(-2)=0$. Kedua hasil sama, yaitu 0.

58. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(0)(0)+(-1)(20)+(3)(0)=-20$. Kolom ketiga: $(2)(0)+(3)(0)+(4)(-5)=-20$. Kedua hasil sama, yaitu -20.

59. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(3)(10)+(0)(-3)+(4)(-5)=10$. Kolom ketiga: $(2)(15)+(4)(-5)+(1)(0)=10$. Kedua hasil sama, yaitu 10.

60. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(3)(-7)+(1)(6)+(-2)(-10)=5$. Kolom ketiga: $(1)(15)+(-2)(-10)+(3)(-10)=5$. Kedua hasil sama, yaitu 5.

61. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(-3)(-5)+(2)(18)+(-1)(1)=50$. Kolom ketiga: $(2)(-2)+(-1)(1)+(5)(11)=50$. Kedua hasil sama, yaitu 50.

62. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(0)(0)+(-3)(14)+(0)(0)=-42$. Kolom ketiga: $(0)(0)+(0)(0)+(7)(-6)=-42$. Kedua hasil sama, yaitu -42.

63. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(1)(4)+(4)(14)+(5)(-13)=-5$. Kolom ketiga: $(2)(-3)+(5)(-13)+(6)(11)=-5$. Kedua hasil sama, yaitu -5.

64. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(2)(-20)+(1)(0)+(3)(0)=-40$. Kolom ketiga: $(0)(-4)+(3)(0)+(5)(-8)=-40$. Kedua hasil sama, yaitu -40.

65. Kofaktor sudah memuat tanda selang-seling. Baris kedua: $(2)(3)+(4)(-12)+(6)(7)=0$. Kolom ketiga: $(3)(-14)+(6)(7)+(0)(0)=0$. Kedua hasil sama, yaitu 0.

66. Kurangi baris pertama dari baris kedua dan ketiga. Faktor keluar menjadi $(3-(1))(5-(1))(5-(3))=16$. Bila dua nilai sama, determinan nol tanpa perlu membagi faktor.

67. Kurangi baris pertama dari baris kedua dan ketiga. Faktor keluar menjadi $(2-(-3))(4-(-3))(4-(2))=70$. Bila dua nilai sama, determinan nol tanpa perlu membagi faktor.

68. Kurangi baris pertama dari baris kedua dan ketiga. Faktor keluar menjadi $(2-(0))(7-(0))(7-(2))=70$. Bila dua nilai sama, determinan nol tanpa perlu membagi faktor.

69. Kurangi baris pertama dari baris kedua dan ketiga. Faktor keluar menjadi $(3-(3))(8-(3))(8-(3))=0$. Bila dua nilai sama, determinan nol tanpa perlu membagi faktor.

70. Kurangi baris pertama dari baris kedua dan ketiga. Faktor keluar menjadi $(1-(4))(-2-(4))(-2-(1))=-54$. Bila dua nilai sama, determinan nol tanpa perlu membagi faktor.

71. Kurangi baris pertama dari baris kedua dan ketiga. Faktor keluar menjadi $(5-(2))(1-(2))(1-(5))=12$. Bila dua nilai sama, determinan nol tanpa perlu membagi faktor.

72. Gunakan determinan koefisien $\begin{vmatrix}2&1&0\\-1&3&4\\5&2&-2\end{vmatrix}=-10$. Penggantian kolom menghasilkan 20, 20, 10. Bagi masing-masing dengan -10: $(x,y,z)=(-2,-2,-1)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}-6\\-8\\-12\end{pmatrix}$.

73. Gunakan determinan koefisien $\begin{vmatrix}0&3&1\\2&-1&4\\5&0&2\end{vmatrix}=53$. Penggantian kolom menghasilkan -53, 0, 106. Bagi masing-masing dengan 53: $(x,y,z)=(-1,0,2)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}2\\6\\-1\end{pmatrix}$.

74. Gunakan determinan koefisien $\begin{vmatrix}1&2&3\\4&0&1\\-1&2&5\end{vmatrix}=-20$. Penggantian kolom menghasilkan 0, -40, 40. Bagi masing-masing dengan -20: $(x,y,z)=(0,2,-2)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}-2\\-2\\-6\end{pmatrix}$.

75. Gunakan determinan koefisien $\begin{vmatrix}3&2&-1\\0&4&2\\0&0&-5\end{vmatrix}=-60$. Penggantian kolom menghasilkan -60, 180, -60. Bagi masing-masing dengan -60: $(x,y,z)=(1,-3,1)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}-4\\-10\\-5\end{pmatrix}$.

76. Gunakan determinan koefisien $\begin{vmatrix}2&0&0\\1&-3&0\\4&6&2\end{vmatrix}=-12$. Penggantian kolom menghasilkan -24, 12, 36. Bagi masing-masing dengan -12: $(x,y,z)=(2,-1,-3)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}4\\5\\-4\end{pmatrix}$.

77. Gunakan determinan koefisien $\begin{vmatrix}0&-1&3\\4&2&5\\2&1&0\end{vmatrix}=-10$. Penggantian kolom menghasilkan 20, -10, 0. Bagi masing-masing dengan -10: $(x,y,z)=(-2,1,0)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}-1\\-6\\-3\end{pmatrix}$.

78. Gunakan determinan koefisien $\begin{vmatrix}5&0&2\\0&-1&3\\0&0&4\end{vmatrix}=-20$. Penggantian kolom menghasilkan 20, -60, -60. Bagi masing-masing dengan -20: $(x,y,z)=(-1,3,3)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}1\\6\\12\end{pmatrix}$.

79. Bersihkan penyebut dengan mengalikan persamaan masing-masing dengan 2, 3, 4. Gunakan determinan koefisien $\begin{vmatrix}1&0&2\\3&0&4\\2&5&1\end{vmatrix}=10$. Penggantian kolom menghasilkan 0, -20, -10. Bagi masing-masing dengan 10: $(x,y,z)=(0,-2,-1)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}-2\\-4\\-11\end{pmatrix}$.

80. Bersihkan penyebut dengan mengalikan persamaan masing-masing dengan 2, 3, 4. Gunakan determinan koefisien $\begin{vmatrix}2&4&1\\3&1&-2\\0&5&3\end{vmatrix}=5$. Penggantian kolom menghasilkan 5, 0, 10. Bagi masing-masing dengan 5: $(x,y,z)=(1,0,2)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}4\\-1\\6\end{pmatrix}$.

81. Bersihkan penyebut dengan mengalikan persamaan masing-masing dengan 2, 3, 4. Gunakan determinan koefisien $\begin{vmatrix}4&1&2\\-3&2&-1\\1&0&5\end{vmatrix}=50$. Penggantian kolom menghasilkan 100, 100, -100. Bagi masing-masing dengan 50: $(x,y,z)=(2,2,-2)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}6\\0\\-8\end{pmatrix}$.

82. Bersihkan penyebut dengan mengalikan persamaan masing-masing dengan 2, 3, 4. Gunakan determinan koefisien $\begin{vmatrix}2&0&0\\0&-3&0\\0&0&7\end{vmatrix}=-42$. Penggantian kolom menghasilkan 84, 126, -42. Bagi masing-masing dengan -42: $(x,y,z)=(-2,-3,1)$. Substitusi ke sistem yang dibersihkan memberi $\begin{pmatrix}-4\\9\\7\end{pmatrix}$.

83. Entri $(A^T)^T_{ij}=a_{ij}$; pertukaran indeks dilakukan dua kali.

84. Ekspansi $b_1(c_2+q_2)-b_2(c_1+q_1)$ lalu distribusi memberi $D(B,C)+D(B,Q)$.

85. $b_1(tc_2)-b_2(tc_1)=tD(B,C)$.

86. $D(B,C+tB)=D(B,C)+tD(B,B)=D(B,C)$ oleh D1,D2,D4.

87. Definisi memberi $D(C,B)=c_1b_2-c_2b_1=-D(B,C)$. Sebaliknya $D(B+C,B+C)=0$, buka jumlah dan buang dua kolom sama.

88. $(3)^2(-4)=-36$, karena dua kolom diskala.

89. $D(A,C)=xD(A,A)+yD(A,B)=yD(A,B)$; bagi dengan determinan nonnol.

90. Komutativitas skalar menukar $u_iv_i=v_iu_i$. Distributivitas komponen memberi $U\cdot(V+W)=U\cdot V+U\cdot W$.

91. Jumlah kuadrat komponen nonnegatif dan minimal satu kuadrat positif.

92. $(2,1)$ dan $(-1,2)$ memberi dot 0, det $2\cdot2-1(-1)=5$.

93. $a_{31}D(A_{31})-a_{32}D(A_{32})+a_{33}D(A_{33})$. Buka tiga minor untuk memperoleh enam monomial definisi.

94. Kolom kedua $-a_{12}D(A_{12})+a_{22}D(A_{22})-a_{32}D(A_{32})$; kolom ketiga $a_{13}D(A_{13})-a_{23}D(A_{23})+a_{33}D(A_{33})$.

95. Ekspansi baris i pada transpose berpasangan dengan ekspansi kolom i asli; minor 2×2 ikut ditranspose dan nilai tetap.

96. abc; ekspansi mengikuti kolom/baris yang hanya memiliki satu entri nonnol.

97. Dalam enam monomial, setiap monomial mengandung satu komponen dari kolom yang diganti. Distribusi terhadap jumlah tersebut memisahkan menjadi dua determinan.

98. Setiap monomial mengandung tepat satu entri dari kolom yang diskala. Faktor t dapat dikeluarkan dari setiap suku.

99. Ekspansi terhadap kolom yang tersisa memberi minor 2×2 dengan dua kolom sama; semua minor nol.

100. Buka dengan D1 dan D2. Suku tambahan memiliki sepasang kolom sama sehingga nol oleh D4.

101. Ekspansi $D(P+Q,P+Q,R)=0$ memberi $D(P,Q,R)+D(Q,P,R)=0$.

102. Masing-masing tanda negatif, sebab tiga pertukaran berdekatan; untuk baris gunakan transpose.

103. Menambah kelipatan baris berbeda tidak mengubah determinan. Menukar dua baris berbeda mengganti tanda.

104. $(-2)^3\cdot7=-56$.

105. Dengan $P=\sum_{j=1}^4 B_j$, hasil $\sum_{j=1}^4D(B_j,Q,R)$. Ada empat suku.

106. D1 berulang memisahkan jumlah; D2 mengeluarkan koefisien. Contoh $D(\sum t_jB_j,Q,R)=\sum t_jD(B_j,Q,R)$. Bentuk slot kedua/ketiga sama dengan posisi kombinasi dipertahankan.

107. $D(P,B,R)=x_2D(P,Q,R)$ dan $D(P,Q,B)=x_3D(P,Q,R)$ setelah dua suku berkolom sama hilang; bagi Δ nonnol.

108. Jika kombinasi nontrivial nol, pilih indeks dengan koefisien nonnol; ganti slot itu dengan kombinasi, D1/D2/D4 memberi $0=x_jD(A)$.

109. Derivasi dimulai dengan andaikan solusi. Bukti keberadaan memerlukan substitusi atau eliminasi pivot nonnol dan sistem 2×2 bawah.

110. $x+y+z=1$, $2x+2y+2z=3$, $x-y=0$ tak konsisten. Ganti ruas kedua menjadi 2: solusi $(t,t,1-2t)$, tak hingga.

### Pembahasan latihan tambahan

111. Kalikan komponen U dengan -2, kemudian tambahkan komponen V. Hasil baris $(-5,9)$, kolom $\begin{pmatrix}-5\\9\end{pmatrix}$.

112. Kalikan komponen U dengan 3, kemudian tambahkan komponen V. Hasil baris $(1,12,-8)$, kolom $\begin{pmatrix}1\\12\\-8\end{pmatrix}$.

113. Kalikan komponen U dengan -1, kemudian tambahkan komponen V. Hasil baris $(4,7,-3)$, kolom $\begin{pmatrix}4\\7\\-3\end{pmatrix}$.

114. Kalikan komponen U dengan 0, kemudian tambahkan komponen V. Hasil baris $(3,7)$, kolom $\begin{pmatrix}3\\7\end{pmatrix}$.

115. Aturan Cramer memberi $x=\frac{2d-(-3)b}{\Delta}$, $y=\frac{-3a-(2)c}{\Delta}$. Substitusi dan distributivitas memulihkan masing-masing ruas kanan 2 dan -3; karena Δ nonnol, solusi tunggal. 

116. Aturan Cramer memberi $x=\frac{-4d-(1)b}{\Delta}$, $y=\frac{1a-(-4)c}{\Delta}$. Substitusi dan distributivitas memulihkan masing-masing ruas kanan -4 dan 1; karena Δ nonnol, solusi tunggal. 

117. Aturan Cramer memberi $x=\frac{7d-(5)b}{\Delta}$, $y=\frac{5a-(7)c}{\Delta}$. Substitusi dan distributivitas memulihkan masing-masing ruas kanan 7 dan 5; karena Δ nonnol, solusi tunggal. 

118. Aturan Cramer memberi $x=\frac{0d-(0)b}{\Delta}$, $y=\frac{0a-(0)c}{\Delta}$. Substitusi dan distributivitas memulihkan masing-masing ruas kanan 0 dan 0; karena Δ nonnol, solusi tunggal. Khusus sistem homogen, x=y=0.

119. Kurangi 2 kali baris pertama dari baris kedua; baris kedua menjadi (0,0,1), lalu ekspansi pada baris tersebut. Determinan setara $\begin{vmatrix}2&1&3\\0&0&1\\1&3&2\end{vmatrix}$; ekspansi menghasilkan -5. Penambahan kelipatan baris/kolom lain tidak mengubah nilai.

120. Kurangi 2 kali baris pertama dari baris kedua; baris kedua menjadi nol. Determinan setara $\begin{vmatrix}3&2&1\\0&0&0\\1&-2&5\end{vmatrix}$; ekspansi menghasilkan 0. Penambahan kelipatan baris/kolom lain tidak mengubah nilai.

121. Kurangi baris pertama dan kedua dari baris ketiga; baris ketiga menjadi (0,0,1). Determinan setara $\begin{vmatrix}2&5&1\\1&3&2\\0&0&1\end{vmatrix}$; ekspansi menghasilkan 1. Penambahan kelipatan baris/kolom lain tidak mengubah nilai.

122. Ekspansi kolom ketiga; hanya entri 7 berkontribusi. Determinan setara $\begin{vmatrix}4&1&0\\3&2&0\\-2&5&7\end{vmatrix}$; ekspansi menghasilkan 35. Penambahan kelipatan baris/kolom lain tidak mengubah nilai.

123. Kurangi dua kali kolom pertama dari kolom kedua. Lalu kurangi baris pertama dan kedua dari baris ketiga untuk membuat (0,0,−2). Determinan setara $\begin{vmatrix}1&0&4\\2&1&5\\0&0&-2\end{vmatrix}$; ekspansi menghasilkan -2. Penambahan kelipatan baris/kolom lain tidak mengubah nilai.

124. Kurangi baris pertama dan kedua dari baris ketiga; baris ketiga (0,0,−1). Determinan setara $\begin{vmatrix}3&1&4\\1&0&2\\0&0&-1\end{vmatrix}$; ekspansi menghasilkan 1. Penambahan kelipatan baris/kolom lain tidak mengubah nilai.

125. Turunkan kandidat melalui eliminasi, kemudian substitusi eksplisit ke kedua persamaan. Kedua ruas kiri menyederhana menjadi u dan v; denominasi Δ nonnol menjamin langkah sah.

126. D2 dengan skalar nol memberi nol untuk matriks dengan satu kolom nol. Ekspansi pada kolom tersebut juga memiliki tiga koefisien nol.

## J. Pembahasan evaluasi

1. $a_{12}=-2$ dan $A^T=\begin{pmatrix}5&1\\-2&4\end{pmatrix}$.

2. $2-(-12)=14$.

3. Tidak; $\det\operatorname{diag}(-2,3)=-6$.

4. $\cos^2\theta+\sin^2\theta=1$.

5. Δ=−5, Δx=−10, Δy=−5; x=2,y=1. Cek 4+3=7 dan 2−1=1.

6. Dua persamaan dapat ekuivalen sehingga banyak solusi, atau bertentangan.

7. 8 karena D5.

8. −8 karena D6.

9. −48 karena D2 di kedua kolom.

10. Dari definisi $b_1b_2-b_2b_1=0$.

11. $12-12=0$; kedua vektor nonnol tegak lurus.

12. $\begin{pmatrix}+&-&+\\-&+&-\\+&-&+\end{pmatrix}$.

13. Segitiga atas: $2(-1)6=-12$.

14. Kolom kedua hanya 3: $3(5-8)=-9$.

15. Ekspansi baris dan kolom memberikan enam monomial yang sama; minor 2×2 tidak berubah oleh transpose.

16. $(-1)^3\cdot9=-9$.

17. 0, keluarkan faktor 2 dari kolom ketiga, lalu D4.

18. Pertukaran memberi −6; penambahan kelipatan tidak mengubahnya.

19. $(2+1)(4+1)(4-2)=30$.

20. $D(2U-3V,Q,R)=2D(U,Q,R)-3D(V,Q,R)$.

21. Δ=4; pembilang x=4, y=8,z=12. Jadi (1,2,3); cek ketiga persamaan.

22. $D(B,Q,R)=D(x_1P+x_2Q+x_3R,Q,R)=x_1D(P,Q,R)$.

23. Ganti kolom berkoefisien nonnol oleh kombinasi; suku lain hilang karena dua kolom sama, sehingga 0=koefisien·det.

24. Pilih pivot pertama, eliminasi kolom pertama di dua baris bawah. Determinan blok bawah nonnol karena det keseluruhan nonnol; selesaikan blok 2×2, lalu variabel pertama.

25. Perlu banyak determinan; eliminasi lebih efisien untuk perhitungan numerik. Nilai teoritis Cramer tetap penting.

## K. Audit sumber

R1 Bab 17 §§1–6 hlm. 401–426 dibaca hingga indeks hlm. 427. Jawaban terpilih A-42–A-44 diperiksa, dan latihan sistem persamaan R1 Bab 2 §§1–2 hlm. 53–59 dicocokkan. Semua keluarga konsep dan pembuktian dan latihan direpresentasikan melalui penjelasan orisinal, termasuk notasi baris/kolom/transposisi, determinan 2×2 dan 3×3, ekspansi semua posisi, D1–D6, hasil kali titik, matriks segitiga, kombinasi linear, Vandermonde, Cramer, sistem pecahan, serta keberadaan/keunikan dan ketergantungan linear. Bukti keberadaan 3×3 merupakan elaborasi atas teorema yang sumber nyatakan tanpa bukti.
