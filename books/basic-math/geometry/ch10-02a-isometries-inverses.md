# Bab 10.2 A — Isometri, komposisi, invers dan aljabar simetri

**Sumber:** R8 Bab 12 §§1–3 hlm. 356–376; R1 Bab 6 §§2–4 hlm. 143–163 hingga heading §5, termasuk soal permutasi dan tabel komposisi pada hlm.158–162. Bab ini menyelesaikan sifat dasar dan operasi isometri; karakterisasi semua isometri bidang dan fondasi kongruensi diberikan pada Bab 10.2 B.

## 1. Isometri: definisi, observasi dan pembuktian

| Istilah | Etimologi | Arti |
|---|---|---|
| Isometri | Yunani *isos* (sama), *metron* (ukuran). | Pemetaan F:Rⁿ→Rⁿ yang mempertahankan jarak setiap pasangan titik. |
| Rigid | Latin *rigidus*, kaku. | Sebutan intuitif bagi pemetaan yang tidak meregangkan jarak. Tidak berarti benda fisik selalu kaku. |
| Injektif | Latin *in-jacere*, melempar ke dalam. | Masukan berbeda memberi keluaran berbeda. |
| Surjektif | Prancis *sur* (di atas) + akar *jacere*. | Setiap titik kodomain tercapai oleh sedikitnya satu masukan. |
| Komposisi | Latin *componere*, menyusun bersama. | Menerapkan pemetaan satu demi satu dengan urutan tertentu. |
| Asosiatif | Latin *associare*, menggabungkan. | Pengelompokan operasi tidak mengubah hasil; urutan operand tetap. |
| Invers | Latin *invertere*, membalik. | Pemetaan yang mengembalikan hasil ke masukan, sisi kiri dan kanan identitas. |
| Iterasi | Latin *iterare*, mengulang. | Komposisi berulang pemetaan dengan dirinya. |
| Permutasi | Latin *permutare*, mengubah susunan. | Bijeksi dari himpunan terbatas ke dirinya; menukar label tanpa menghilangkan/menambah. |
| Konjugasi | Latin *conjugare*, memasangkan. | Ekspresi H∘G∘H^{-1}, perubahan representasi oleh H. |
| Grup | Prancis *groupe*, kumpulan. | Himpunan dengan operasi tertutup, asosiatif, identitas, invers setiap elemen; definisi ini diperkenalkan sebagai jembatan, bukan teori aljabar abstrak lengkap. |

Isometri adalah pemetaan $F$ yang mempertahankan jarak untuk **setiap** pasangan titik $P,Q$:

```math
d(F(P),F(Q))=d(P,Q).
```

Definisi ini lebih kuat daripada mempertahankan panjang satu sisi dari suatu bangun. Contoh pemetaan yang gagal:

- Fungsi konstan $F(P)=C$ membawa dua titik berbeda ke titik yang sama, sehingga jarak citra nol.
- Dilatasi dengan faktor $r>0$ mengalikan seluruh jarak dengan $r$. Karena itu, dilatasi tersebut adalah isometri tepat ketika $r=1$. Jika faktor negatif diizinkan, syaratnya menjadi $|r|=1$; faktor $r=-1$ menghasilkan refleksi pusat.
- Proyeksi ke sumbu $x$ memetakan $(x,y)$ ke $(x,0)$. Titik $(2,1)$ dan $(2,4)$ semula berjarak 3, tetapi kedua citranya sama, yaitu $(2,0)$. Jadi proyeksi bukan isometri.

Proyeksi ke sumbu $y$ memetakan $(x,y)$ ke $(0,y)$. Untuk dua titik $(x,y)$ dan $(u,v)$, bandingkan jarak citra dengan jarak asli:

```math
|y-v|\le\sqrt{(x-u)^2+(y-v)^2}.
```

Kesetaraan berlaku jika dan hanya jika $x=u$.

Citra daerah segitiga, atau batas segitiga, melalui proyeksi ke sumbu $y$ adalah ruas dari ordinat terkecil hingga terbesar. Setiap ordinat antara kedua batas tercapai pada sisi yang menghubungkan dua titik sudut ekstrem. Ruas tersebut menyusut menjadi satu titik hanya jika semua ordinat sama.

**Eksperimen.** Gambarkan titik $P=(0,0)$, $Q=(3,0)$, dan $M=(3,4)$.

Jarak $PQ=3$, $QM=4$, $PM=5$, dan sudut di $Q$ siku-siku. Terapkan masing-masing transformasi secara terpisah:

1. Refleksi pada garis $x=1$.
2. Rotasi $90^\circ$ berpusat di $(1,1)$.
3. Translasi dengan vektor $(-2,3)$.
4. Dilatasi dengan faktor 3 berpusat di titik asal.

Hitung ulang ketiga jarak pada setiap hasil. Tiga transformasi pertama mempertahankan himpunan jarak $\{3,4,5\}$. Dilatasi menghasilkan $\{9,12,15\}$. Sudut siku-siku dipertahankan oleh keempatnya.

Ulangi dengan garis sejajar $y=1$ dan $y=3$. Refleksi pada $x=1$ mempertahankan arah horizontal. Rotasi $90^\circ$ mengubah keduanya menjadi garis vertikal $x=-1$ dan $x=-3$. Translasi menghasilkan dua garis horizontal lain.

Eksperimen ini memberi ilustrasi. Bukti universal tetap diperlukan.

Sumber R8 menerima refleksi, rotasi, translasi, sudut dan pemetaan ruas/garis sebagai postulat pada urutan pedagogis itu; R1 memakai postulat pelestarian jarak transformasi dasar lalu membuktikan ruas. Kita sudah mempunyai rumus jarak koordinat, hasil kali titik dan definisi ruas, sehingga dapat memberi pembuktian langsung dengan jelas.

Ini bukan menuduh sumber salah; pilihan aksioma dan urutan deduksi berbeda. Hindari membuktikan SAS dengan rotasi memakai SAS lagi. Bila mendasari kongruensi dari isometri, pelestarian jarak rotasi dibuktikan dari koordinat dan identitas trig atau geometri lingkaran yang sudah dipilih sebagai fondasi.

## 2. Norma dan jarak; contoh isometri dibuktikan

Dalam koordinat |A|=√(a₁²+a₂²), |A|=|−A|. Maka 

```math
d(A,B)=|A-B|=|B-A|.
```

Contoh A=(−2,4), B=(1,−3); A−B=(−3,7), d=√58. Contoh titik irasional (√2,√3) norm √5. Untuk vektor U, d(A,A+U)=|(A+U)−A|=|U|, aturan komutatif dan asosiatif komponen memperjelas perpindahan bebas. Pada R³,nD gunakan jumlah kuadrat seluruh komponen.

Definisi isometri setara dengan |F(P)−F(Q)|=|P−Q|.
1. Translasi T_v: beda citra P+v−Q−v=P−Q (jarak).
2. Refleksi titik asal S_O: beda citra −(P−Q), norm sama. Refleksi pusat lain juga demikian (konstanta 2C membatalkan).
3. Refleksi x-axis: P=(x,y),Q=(u,v), beda citra (x−u,−(y−v)); kuadrat norma sama. Refleksi terhadap L sembarang memakai dekomposisi normal dan komponen paralel yang telah dibuktikan pada Bab 10.1.
4. Rotasi pusat O: dengan c=cosθ,s=sinθ dari lingkaran satuan, Qθ(x,y)=(cx−sy,sx+cy). Untuk perpindahan (u,v),

```math
(cu-sv)^2+(su+cv)^2=(c^2+s^2)(u^2+v^2)=u^2+v^2.
```

Karena (c,s) pada lingkaran satuan, c²+s²=1. Rumus rotasi koordinat memakai dasar representasi ortogonal dan arah positif Bab 10.1; teori trig lanjutan akan mengembangkannya. Ini bukti aljabar jarak setelah representasi tersebut diketahui, bukan memohon SAS. Pusat lain hanya menambah dan mengurangi C. Invers menggunakan θ berlawanan, sah untuk semua θ.
    
Untuk F isometri, bila P≠Q, d(P,Q)>0; d(F(P),F(Q))>0 sehingga F(P)≠F(Q). Jadi injektif. Tidak boleh menyimpulkan surjektif hanya dari injektif; pemetaan R→R contoh x↦e^x injektif tetapi tidak surjektif. Untuk isometri seluruh Euclidean space, surjektivitas benar namun membutuhkan pembuktian. Bab 10.2 B akan membuktikan melalui karakterisasi, bukan asumsi diam-diam.

## 3. Citra ruas, sinar, garis, sudut, area dan lingkaran

Untuk titik berbeda P,Q, definisikan P'=F(P),Q'=F(Q). Jika M∈[P,Q], teorema SEG menyatakan d(P,M)+d(M,Q)=d(P,Q). Karena F mempertahankan jarak, M'=F(M) memenuhi persamaan yang sama dengan P',Q'; arah balik SEG memberi M'∈[P',Q']. Ini membuktikan inklusi pertama.

Untuk inklusi sebaliknya, pilih Y∈[P',Q']; r=d(P',Y) antara 0 dan d(P',Q')=d(P,Q). Pada [P,Q] ada tepat satu M dengan d(P,M)=r, yakni M=P+(r/d(P,Q))(Q−P). Dari inklusi pertama, F(M) berada pada [P',Q'] dan jarak r dari P'; satu-satunya titik demikian ialah Y. Jadi **F([P,Q])=[P',Q']**. Jika P=Q, keduanya singleton. Perhatikan teknik umum: kesetaraan himpunan dibuktikan dengan dua inklusi; satu inklusi saja tidak cukup.

Garis melalui P,Q terdiri atas [P,Q], sinar dari P menjauhi Q, dan sinar dari Q menjauhi P. Untuk M di luar ruas dan Q di antara P,M, SEG menyatakan d(P,M)=d(P,Q)+d(Q,M); citra memenuhi Q' di antara P',M'. Dengan demikian citra berada pada sinar bersesuaian.

Untuk surjektivitas pada sinar, pilih Y di sinar citra dan pilih titik M di sinar asli dengan jarak sama dari P; keunikan posisi membuat F(M)=Y. Kasus sisi P simetris. Maka F(L)=garis melalui P',Q', dan citra setiap sinar adalah sinar dengan titik sudut citra dan arah melalui citra titik dalam sinar.

Bila M=P+t(Q−P) dengan real t, rasio jarak dan arah sinar/ruas memastikan F(M)=P'+t(Q'−P') untuk t apa pun. Ini bukan pernyataan semua fungsi afin; ini akibat langsung isometri dan garis. Dengan mengatur P=titik asal, F dilanjutkan pada seluruh bidang di bab berikut.

Untuk dua sinar dari B melalui A,C, keduanya tak nol, hasil kali titik dapat dihitung dari tiga jarak:

```math
(A-B)\cdot(C-B)=\frac{d(A,B)^2+d(C,B)^2-d(A,C)^2}{2}.
```

Jika $F$ adalah isometri, ketiga jarak dalam persamaan di atas tetap. Norma kedua vektor juga tetap, sehingga kosinus sudut antara keduanya tidak berubah.

Untuk sudut antara $0^\circ$ dan $180^\circ$, setiap absis pada setengah lingkaran satuan bagian atas menentukan satu ordinat, yaitu $\sqrt{1-x^2}$. Karena itu, fungsi kosinus injektif pada interval tersebut. Dua sudut yang memiliki kosinus sama pada interval itu harus sama.

Untuk sudut siku-siku, kita juga dapat langsung memakai hasil kali titik nol atau kebalikan teorema Pythagoras. Ukuran sudut dipertahankan, tetapi arah putaran dapat dibalik oleh refleksi.

Misalkan $L,K$ dua garis sejajar yang berbeda. Kita akan membuktikan bahwa kedua citranya juga sejajar. Andaikan ada titik $X$ yang terletak pada kedua citra.

Berdasarkan definisi citra, terdapat $P\in L$ dan $Q\in K$ dengan $F(P)=X=F(Q)$. Karena isometri injektif, diperoleh $P=Q$. Ini bertentangan dengan asumsi bahwa $L$ dan $K$ adalah garis sejajar yang berbeda. Jadi kedua garis citra tidak berpotongan sehingga sejajar.

Untuk garis tegak lurus, pilih titik potong $B$ serta titik $A,C$ yang masing-masing berada pada kedua garis. Teorema Pythagoras memberi

```math
d(A,C)^2=d(A,B)^2+d(B,C)^2.
```

Karena jarak dipertahankan, persamaan yang sama berlaku pada titik-titik citra. Kebalikan teorema Pythagoras memastikan sudut citra tetap siku-siku.

Dengan demikian, dua pasangan sisi sejajar dan empat sudut siku-siku pada persegi panjang tetap dipertahankan, begitu pula panjang sisi dan luasnya. Daerah interior persegi panjang dapat dipandang sebagai gabungan ruas yang menghubungkan sisi berhadapan. Untuk segitiga, gunakan gabungan ruas dari satu titik sudut ke sisi di hadapannya. Luas segitiga tetap karena alas dan tinggi dipertahankan.

![Pelestarian ruas, garis dan sudut](assets/isometry-segments.svg)

Untuk lingkaran S pusat C radius r, jika F isometri maka F(S)⊆lingkaran pusat F(C) radius r. Jika F diketahui memiliki invers, pilih Y pada lingkaran sasaran, X=F^{-1}(Y); d(X,C)=d(Y,F(C))=r, sehingga X∈S, Y∈F(S). Untuk cakram ganti =r menjadi ≤r. Tidak mengklaim hasil dua arah dengan injektif saja. Untuk transformasi dasar (telah terbukti invers), lingkaran/cakram selalu bercitra lingkaran/cakram dengan pusat citra C dan radius sama. Contoh S pusat (2,3), r=2:
- refleksi melalui C: pusat tetap; semua titik dipasangkan antipodal;
- refleksi x=−1: pusat (−4,3);
- rotasi pusat O 90°,180°,270°: masing-masing pusat (−3,2),(−2,−3),(3,−2);
- translasi (−2,5): pusat (0,8).
Radius selalu 2. Permukaan bola dan bola 3D analog jika F memiliki invers; tidak meringkas bola sebagai permukaan.

## 4. Titik tetap: dari satu hingga tiga, lalu ruang

Jika $F$ adalah isometri dan titik $Q$ tetap, setiap titik $M$ yang berjarak $r$ dari $Q$ harus mempunyai citra pada lingkaran berpusat $Q$ berjari-jari $r$. Semua titik pada lingkaran itu memang dapat dicapai oleh suatu rotasi yang sesuai.

Jika $P,Q$ merupakan dua titik tetap berbeda, setiap titik pada garis $PQ$ juga tetap. Untuk membuktikannya, ada tiga kasus.

- Titik $M$ pada ruas $[P,Q]$ mempunyai citra pada ruas yang sama, dengan jarak dari $P$ tetap. Posisi tersebut tunggal.
- Untuk $M$ di luar ruas melalui $Q$, pelestarian jarak memastikan $Q$ berada di antara $P$ dan citra $M$, dan jarak citra $M$ dari $P$ tetap. Posisi pada sinar itu tunggal.
- Untuk $M$ di luar ruas melalui $P$, tukar peran $P$ dan $Q$.

Jadi yang dipertahankan bukan hanya titik tengah, melainkan seluruh garis.

Untuk M di luar garis PQ, kemungkinan citranya adalah M atau refleksi M terhadap PQ. Ini mengikuti dua lingkaran pusat P,Q dan radius masing-masing d(P,M),d(Q,M); irisan maksimal dua titik. Cari koordinat dengan P=(0,0),Q=(d,0),d>0; jika M=(x,y) dan M'=(u,v), dari
u²+v²=x²+y² dan (u−d)²+v²=(x−d)²+y²,
pengurangan memberi u=x, lalu v²=y². Maka v=±y. Dua kemungkinan **untuk tiap titik** bukan berarti pilihan boleh bebas berbeda per titik: pelestarian jarak semua pasangan mengikatnya. Bab berikut membuktikan klasifikasi global.

**Teorema tiga titik.** Jika isometri $F$ mempertahankan tiga titik $P,Q,M$ yang tidak segaris, maka $F$ merupakan identitas.

Seluruh garis $PQ$ dan $QM$ tetap berdasarkan hasil sebelumnya. Untuk titik $X$ di luar kedua garis, pilih $Z$ pada garis $QM$ yang berbeda dari $Q$ dan sedemikian sehingga garis $XZ$ tidak sejajar dengan $PQ$. Hanya sejumlah berhingga pilihan yang dilarang, sedangkan garis $QM$ memiliki tak terhingga titik.

Garis $XZ$ memotong $PQ$ di titik $Y$ yang berbeda dari $Z$. Karena $Y$ dan $Z$ tetap, seluruh garis $YZ$ tetap. Khususnya $X$ tetap.

Jika $X$ sudah berada pada salah satu garis, ia langsung tetap. Dengan demikian $F(X)=X$ untuk setiap titik $X$.

Bukti alternatif memakai koordinat: setelah $P,Q$ dipertahankan, setiap citra titik $X$ adalah $X$ sendiri atau refleksinya pada garis $PQ$. Jarak ke titik $M$ yang tidak berada pada garis tersebut menghilangkan pilihan kedua, kecuali saat $X$ sudah berada pada garis.

Dalam ruang tiga dimensi, dua titik tetap yang berbeda juga membuat seluruh garisnya tetap. Tiga titik yang tidak segaris membuat seluruh bidang yang melalui ketiganya tetap, tetapi belum tentu seluruh ruang: refleksi terhadap bidang tersebut adalah contoh penyangkal. Empat titik yang tidak sebidang memaksa isometri menjadi identitas seluruh ruang.

Berikut bukti koordinat yang lebih umum. Pilih titik $P_0,P_1,\ldots,P_n$ dengan vektor $v_i=P_i-P_0$ untuk $i=1,\ldots,n$ membentuk basis $\mathbb R^n$, yaitu sekumpulan vektor bebas linear yang merentang ruang. Definisi basis akan dipelajari lebih lanjut dalam aljabar linear.

Misalkan $Y=F(X)$. Jika semua titik pilihan tetap, maka

```math
d(X,P_i)=d(Y,P_i)\qquad(i=0,\ldots,n).
```

Kuadratkan persamaan, kemudian kurangkan persamaan untuk $i$ dari persamaan untuk $i=0$. Setelah suku-suku yang sama dihilangkan, diperoleh

```math
2(Y-X)\cdot v_i=0.
```

Karena vektor-vektor $v_i$ membentuk basis, $Y-X$ tegak lurus semua vektor di ruang, termasuk dirinya sendiri. Maka $|Y-X|^2=0$, sehingga $X=Y$.

Bukti ini memakai jarak Euclidean, perkalian titik positif, dan sifat basis merentang ruang. Tidak semua ruang metrik memiliki sifat serupa.

Aplikasi:
- Dua ruas berpotongan di titik tengah O ⇒ S_O(P)=Q dan S_O(M)=N; d(P,M)=d(Q,N).
- Sumbu L mediatriks PP' dan QQ' ⇒ R_L(P)=P',R_L(Q)=Q', d(P,Q)=d(P',Q').
- Jika d(O,A)=d(O,A'),d(O,B)=d(O,B') dan sudut AOB sama dengan A'OB', rotasi tentang O membawa A ke A'. B mungkin ke B' atau refleksinya pada OA'; jika yang kedua, tambahkan refleksi OA'. Seluruh pasangan sasaran tercapai, maka d(A,B)=d(A',B'). Kasus radial nol dikerjakan langsung. Ini memberi bukti SAS tanpa memakai SAS sebagai premis setelah isometri dasar dibuktikan.

## 5. Komposisi, urutan, identitas, asosiatif

Dua pemetaan F,G dapat dikomposisikan jika keluaran G berada dalam domain F. Di sini semua bidang→bidang. Definisi

```math
(F\circ G)(P)=F(G(P)).
```

G dikerjakan lebih dulu. Ini posisi penulisan fungsi bersarang, bukan pilihan "kiri ke kanan". Eksperimen: R refleksi y-axis, G rotasi +90° sekitar titik asal. P=(3,1): R(P)=(−3,1), G(R(P))=(−1,−3). Tetapi G(P)=(−1,3), R(G(P))=(1,3). Jadi G∘R≠R∘G. Keduanya mewarisi isometri: untuk tiap P,Q,

```math
d(F(G(P)),F(G(Q)))=d(G(P),G(Q))=d(P,Q).
```

Sangat penting: ketertutupan komposisi isometri tidak menyiratkan komutatif.

![Urutan pemetaan dan hasil berbeda](assets/isometry-composition.svg)

I∘F=F∘I=F, karena I(P)=P. Asosiatif untuk semua fungsi dengan domain/kodomain sesuai:
((F∘G)∘H)(P)=F(G(H(P)))=(F∘(G∘H))(P).
Artinya boleh hilangkan tanda kurung, tetap urutan H dulu,G lalu,F terakhir. Komposisi 3–k isometri tetap isometri dengan induksi.

Refleksi yang sama dua kali R_L²=I, tiga kali R_L³=R_L. Untuk dua garis tegak lurus L,K berpotongan di O, pilih L x-axis, K y-axis; R_L∘R_K(x,y)=(−x,−y)=S_O, dan urutan terbalik sama. Bukti geometris: jika P memproyeksi pada L dan K menjadi kaki U,V, keempat proyeksi menghasilkan persegi panjang sejajar sumbu; tanda jarak dari sumbu berubah satu per satu, lekuk P→P'→P'' membuat O titik tengah PP''; hasil refleksi pusat. Kasus P pada salah satu sumbu langsung. 

Rotasi pusat sama: G_θ∘G_φ=G_{θ+φ}. Argumentasi arah: perpindahan radial φ diikuti θ menambah sudut berorientasi, modulo 360. Radius tidak berubah; pusat tetap. Untuk P,Q pada lingkaran pusat O radius r>0, terdapat rotasi unik G_PQ (sebagai pemetaan akhir, sudut modulo 360) dengan P→Q. Jika P,Q,M radius sama, G_QM∘G_PQ=G_PM, karena komposisi rotasi pusat sama dan mengirim P→M; G_PP=I. r=0 tidak menjamin unik (semua rotasi pusat sama menetapkan O).
    
Translasi T_u∘T_v=T_{u+v}=T_v∘T_u. Untuk sembarang P,Q ada tepat satu translasi T_PQ, v=Q−P; T_QM∘T_PQ=T_PM karena (M−Q)+(Q−P)=M−P, T_PP=I. Dari sini T_BA∘T_AB=I dan T_CA∘T_BC=T_BA. 

Refleksi R_L dengan normal N, translasi T_v:
R_L(P+v)=R_L(P)+v−2(N·v)/(N·N)N.
T_v(R_L(P))=R_L(P)+v. Keduanya sama untuk semua P jika dan hanya jika N·v=0, yaitu v paralel L, termasuk v=0. Ini menjawab keluarga sumber R8 hlm.375 soal 7. Untuk S_O(P)=−P, S_O∘T_v∘S_O(P)=−(−P+v)=P−v=T_{−v}(P), bukan T_v kecuali v=0. Untuk S_C, komposisi S_C∘T_v∘S_C tetap T_{−v} karena konstanta pusat batal.

Contoh komposisi rotasi dan refleksi: pada sumbu H(x,y)=(x,−y), V(x,y)=(−x,y), G(x,y)=(−y,x). H∘G(x,y)=(−y,−x), G∘H(x,y)=(y,x). V∘G(x,y)=(y,x), G∘V(x,y)=(−y,−x); H∘V=V∘H=G². H∘V∘G=G³, H∘V∘G²=I. Ini membantu praktik 12 urutan dan dua titik berbeda tanpa bergantung grafik.

## 6. Iterasi, orde, invers dan hukum eksponen

Pangkat suatu pemetaan menyatakan komposisi berulang, bukan perpangkatan nilai koordinat.

```math
F^0=I,\quad F^1=F,\quad F^2=F\circ F.
```

Untuk bilangan bulat tak negatif $m,n$, menggabungkan dua rangkaian komposisi menghasilkan $F^m\circ F^n=F^{m+n}$.

Contoh: jika $T_v(P)=P+v$, maka $T_v^3(P)=P+3v$, bukan $(P+v)^3$.

**Orde** (Latin *ordo*, urutan) adalah bilangan bulat positif terkecil $k$ sehingga $F^k=I$, jika bilangan demikian ada. Refleksi garis atau pusat yang bukan identitas berorde 2. Rotasi $90^\circ$ berorde 4, $60^\circ$ berorde 6, $45^\circ$ berorde 8, $30^\circ$ berorde 12, dan $15^\circ$ berorde 24.

Secara umum, jika $\theta/360=a/b$ merupakan pecahan yang sudah disederhanakan, rotasi bersudut $\theta$ berorde $b$. Jika $\theta/360$ irasional, tidak ada orde berhingga. Translasi dengan vektor $v\ne0$ tidak memiliki orde berhingga karena $nv=0$ tidak mungkin untuk bilangan bulat positif $n$. Identitas berorde 1.

Invers pemetaan $F$ adalah pemetaan $F^{-1}$ yang memenuhi kedua persamaan berikut:

```math
F^{-1}\circ F=I,\qquad F\circ F^{-1}=I.
```

Kedua sisi diperlukan. Fungsi proyeksi dan fungsi konstan pada bidang tidak memiliki invers karena tidak injektif.

Jika invers ada dan $F(P)=F(Q)$, menerapkan invers memberi $P=Q$. Setiap titik $Y$ juga tercapai karena $Y=F(F^{-1}(Y))$. Jadi $F$ injektif sekaligus surjektif.

Sebaliknya, jika $F$ injektif dan surjektif, definisikan $F^{-1}(Y)$ sebagai satu-satunya $X$ yang memenuhi $F(X)=Y$. Definisi ini langsung memenuhi kedua persamaan invers.

Jika $F$ adalah isometri dan inversnya ada, inversnya juga merupakan isometri:

```math
d(F^{-1}(Y),F^{-1}(Z))=d(F(F^{-1}(Y)),F(F^{-1}(Z)))=d(Y,Z).
```

Bab ini belum memakai klaim bahwa semua isometri bidang inversibel tanpa bukti; bab berikut menunjukkan itu.

Keunikan: jika U,V dua invers F, U=U∘I=U∘(F∘V)=(U∘F)∘V=I∘V=V. Relasi Y=F(X) jika dan hanya jika X=F^{-1}(Y). "Prapeta" bisa himpunan lebih dari satu masukan untuk fungsi umum; invers citra titik dari isometri invertibel tepat satu titik. 

Contoh invers: R_L^{-1}=R_L, S_C^{-1}=S_C, G_{C,θ}^{-1}=G_{C,−θ}, T_v^{-1}=T_{−v}, T_AB^{-1}=T_BA. Untuk F,G invertibel,

```math
(F\circ G)^{-1}=G^{-1}\circ F^{-1}.
```

Cek kedua komposisi F∘G∘G^{-1}∘F^{-1}=I dan G^{-1}∘F^{-1}∘F∘G=I. Dengan 3 atau n fungsi, urutan semua dibalik. Khusus F=R1∘R2∘R3, F^{-1}=R3∘R2∘R1. 

Definisikan F^{−k}=(F^{-1})^k untuk k>0. Hukum F^m∘F^n=F^{m+n} untuk bilangan bulat semua tanda: jika tanda sama, gabungkan iterasi F atau invers; jika berbeda, setiap pasangan F∘F^{-1}=I menghapus satu iterasi dari masing-masing. Sisa adalah jumlah bertanda; jika m+n=0, I. Tidak memakai komutatif global; F dan invers memang saling membatalkan kedua arah. Contoh G_90^{-5}=G_{−450}=G_270, T_{(2,−1)}^{-3} adalah T_{(−6,3)}. 

Bila F^n=I, maka F^{n−1} invers (kedua sisi F^n), bahkan tanpa mengasumsikan sebelumnya invers ada. Jika n=1, F=I dan invers juga F^0 atau F (pangkat positif 1). Bila F^4=F^7=I, F^7∘(F^4)^{-1}=F³=I; F^4∘(F³)^{-1}=F=I. Secara umum jika F^a=F^b=I dan gcd(a,b)=1, algoritma Euclid mengurangi dua eksponen hingga 1, jadi F=I. Jika gcd d>1, hanya dapat simpulkan F^d=I, misal rotasi180° memenuhi F^4=F^6=I tetapi bukan identitas. 

Hukum pembatalan: jika F invertibel dan F∘G=F∘H, komposisikan F^{-1} di kiri untuk G=H. Demikian hukum pembatalan kanan untuk G∘F=H∘F. Untuk fungsi injektif, hukum pembatalan kiri juga langsung; fungsi surjektif hukum pembatalan kanan langsung. Tidak boleh mencoret fungsi tanpa kondisi tersebut.

Jika F,G isometri dan sama pada tiga titik tidak segaris P,Q,M, **dengan F^{-1} tersedia**, maka F^{-1}∘G isometri yang menetapkan P,Q,M sehingga identitas; komposisikan F di kiri: F=G. Teorema ini berguna ketika menguji kesetaraan aksi pada titik sudut tiga dari poligon: cukup tiga tidak segaris, bukan hanya satu atau dua titik. Untuk sembarang fungsi nonisometri, 3 sampel belum cukup.

Jika dua pasangan titik P,Q dan P',Q' mempunyai jarak sama, ada isometri yang mengirim keduanya secara berlabel. Translasi v=P'−P membawa P→P', Q→X. Karena d(P',X)=d(P,Q)=d(P',Q'), rotasi sekitar P' yang memindahkan X→Q' ada. Jika P=Q, maka P'=Q' dan translasi saja cukup. Komposisi adalah isometri. Banyak pilihan mungkin jika mengizinkan refleksi, aspek klasifikasi dibahas kemudian.

Uji T=T^{-1}: T_{v}=T_{−v} ⇒ v=−v ⇒ v=0, harus identitas. Untuk rotasi G_θ=G_{−θ} jika dan hanya jika 2θ kelipatan 360 ⇒ θ kelipatan 180; contoh rotasi180 bukan identitas.

## 7. Tabel komposisi dan permutasi poligon beraturan

Bagian ini menyiapkan aljabar simetri R1 hlm.158–162. Operasi dalam tabel bukan kali panjang. Entri baris A, kolom B berarti A∘B, yaitu B dikerjakan dahulu. Kita ingin menghitung semua isometri simetri suatu poligon beraturan, bukan mengira semua isometri bidang mempertahankan poligonnya.

Label titik sudut poligon beraturan bersisi n dengan i=0,1,…,n−1 berurutan CCW. Itulah notasi indeks (sumber memakai 1 sampai n; penomoran tidak mengubah komposisi). G=rotasi 360/n derajat, sehingga G(i)=i+1 mod n. S=refleksi pada garis melalui pusat dan titik sudut 0, sehingga S(i)=−i mod n. Untuk n ganjil, titik sudut 0 terletak di sumbu vertikal agar S=V. Untuk n genap, titik sudut 0 dapat terletak pada sumbu horizontal agar S=H. Maka

```math
G^n=I,\quad S^2=I,\quad SG^k(i)=-(i+k)\pmod n.
```

Coba S G S(i)=−(−i+1)=i−1, sehingga SGS=G^{-1}; argumen kesetaraan: kedua isometri sama pada setiap titik sudut, sedikitnya tiga titik sudut yang tidak segaris. Akibat SG^k=G^{-k}S; inilah cara mengganti posisi refleksi tanpa menganggap komutatif (k=1: G dan S biasanya tidak komutatif).
    
Semua komposisi di tabel dapat disederhanakan ke G^k atau SG^k (k=0,…,n−1), karena dua S membatalkan, G pangkat ditambahkan, dan SGS=G^{-1}. Rumus baris×kolom:

```math
\begin{aligned}
G^aG^b&=G^{a+b},\\
G^a(SG^b)&=SG^{b-a},\\
(SG^a)G^b&=SG^{a+b},\\
(SG^a)(SG^b)&=G^{b-a}.
\end{aligned}
```

Semua eksponen dalam tabel direduksi modulo $n$. Sebagai contoh, jika $n=5$:

```math
(SG^4)G^3=SG^7=SG^2.
```

```math
G^4(SG^2)=SG^{-2}=SG^3.
```

```math
(SG^3)(SG)=G^{-2}=G^3.
```

Invers setiap $SG^k$ adalah dirinya sendiri karena kuadratnya identitas. Invers $G^k$ untuk $k\ne0$ ialah $G^{n-k}$.

Ada tepat $2n$ aksi simetri yang berbeda untuk $n\ge3$. Rotasi $G^k$ menggeser urutan label, sedangkan $SG^k$ membaliknya. Jika salah satu rotasi sama dengan salah satu refleksi pada semua label, kita akan memperoleh $2\equiv0\pmod n$, yang tidak mungkin untuk $n\ge3$.

Mengapa tidak ada aksi lain? Setiap isometri yang mempertahankan poligon harus membawa titik sudut ke titik sudut. Citra titik sudut 0 mempunyai $n$ pilihan, dan citra tetangganya mempunyai dua pilihan. Ini memberikan paling banyak $2n$ kemungkinan. Semua aksi tersebut telah terdaftar.

Argumen ini hanya mengklasifikasikan simetri poligon tertentu, bukan semua isometri bidang.

Untuk bujur sangkar pusat O, H refleksi horizontal, V vertikal. H,V komutatif dan HV=G² (rotasi180). Subgrup empat elemen:
    
| ∘ | I | H | V | HV |
|---|---|---|---|---|
| I | I | H | V | HV |
| H | H | I | HV | V |
| V | V | HV | I | H |
| HV | HV | V | H | I |

Untuk persegi dengan titik sudut 0 di +x, H=S dan V=SG². Jika titik sudut awal di diagonal kanan atas (1,1) dan urutan CCW, H(i)=−i−1 mod4, V(i)=1−i mod4; lalu H=[3,2,1,0], V=[1,0,3,2], HV=VH=[2,3,0,1]. G=[1,2,3,0] tetap. Perubahan label hanya mengganti representasi, bukan isometri.
Bagi n=4 ataupun n=6, V=G^{n/2}H=HG^{n/2}, sehingga tabel menggunakan V alih-alih H didapat dengan mengganti setiap SG^k menjadi VG^{k−n/2} dan sebaliknya. Khusus n=4, H G H=G³, HG=G³H. Untuk n=6, HG=G⁵H, G^6=I pertama. Untuk segi lima, G^5=I dan G^{-1}=G⁴. Tabel berikut lengkap dan verifikasi permutasi independen.

Notasi singkat dalam tabel: G2 berarti G², SGk berarti S∘G^k. Daftar [a,b,c,…] menunjukkan citra indeks 0,1,2,… secara berurutan.

### Poligon 3 sisi: sudut interior 60°, orde G=3

| Aksi | Citra label 0…2 |
|---|---|
| I | [0, 1, 2] |
| G | [1, 2, 0] |
| G2 | [2, 0, 1] |
| S | [0, 2, 1] |
| SG1 | [2, 1, 0] |
| SG2 | [1, 0, 2] |

| ∘ | I | G | G2 | S | SG1 | SG2 |
|---|---|---|---|---|---|---|
| I | I | G | G2 | S | SG1 | SG2 |
| G | G | G2 | I | SG2 | S | SG1 |
| G2 | G2 | I | G | SG1 | SG2 | S |
| S | S | SG1 | SG2 | I | G | G2 |
| SG1 | SG1 | SG2 | S | G2 | I | G |
| SG2 | SG2 | S | SG1 | G | G2 | I |

### Poligon 4 sisi: sudut interior 90°, orde G=4

| Aksi | Citra label 0…3 |
|---|---|
| I | [0, 1, 2, 3] |
| G | [1, 2, 3, 0] |
| G2 | [2, 3, 0, 1] |
| G3 | [3, 0, 1, 2] |
| S | [0, 3, 2, 1] |
| SG1 | [3, 2, 1, 0] |
| SG2 | [2, 1, 0, 3] |
| SG3 | [1, 0, 3, 2] |

| ∘ | I | G | G2 | G3 | S | SG1 | SG2 | SG3 |
|---|---|---|---|---|---|---|---|---|
| I | I | G | G2 | G3 | S | SG1 | SG2 | SG3 |
| G | G | G2 | G3 | I | SG3 | S | SG1 | SG2 |
| G2 | G2 | G3 | I | G | SG2 | SG3 | S | SG1 |
| G3 | G3 | I | G | G2 | SG1 | SG2 | SG3 | S |
| S | S | SG1 | SG2 | SG3 | I | G | G2 | G3 |
| SG1 | SG1 | SG2 | SG3 | S | G3 | I | G | G2 |
| SG2 | SG2 | SG3 | S | SG1 | G2 | G3 | I | G |
| SG3 | SG3 | S | SG1 | SG2 | G | G2 | G3 | I |

Dengan V refleksi pada sumbu yang tegak lurus S, daftar aksi VG^k untuk k=0…3:

- VG0: [2, 1, 0, 3].
- VG1: [1, 0, 3, 2].
- VG2: [0, 3, 2, 1].
- VG3: [3, 2, 1, 0].

Tabel penuh memakai V diperoleh secara eksplisit dengan penggantian label di bawah:

| ∘ | I | G | G2 | G3 | V | VG1 | VG2 | VG3 |
|---|---|---|---|---|---|---|---|---|
| I | I | G | G2 | G3 | V | VG1 | VG2 | VG3 |
| G | G | G2 | G3 | I | VG3 | V | VG1 | VG2 |
| G2 | G2 | G3 | I | G | VG2 | VG3 | V | VG1 |
| G3 | G3 | I | G | G2 | VG1 | VG2 | VG3 | V |
| V | V | VG1 | VG2 | VG3 | I | G | G2 | G3 |
| VG1 | VG1 | VG2 | VG3 | V | G3 | I | G | G2 |
| VG2 | VG2 | VG3 | V | VG1 | G2 | G3 | I | G |
| VG3 | VG3 | V | VG1 | VG2 | G | G2 | G3 | I |

### Poligon 5 sisi: sudut interior 108°, orde G=5

| Aksi | Citra label 0…4 |
|---|---|
| I | [0, 1, 2, 3, 4] |
| G | [1, 2, 3, 4, 0] |
| G2 | [2, 3, 4, 0, 1] |
| G3 | [3, 4, 0, 1, 2] |
| G4 | [4, 0, 1, 2, 3] |
| S | [0, 4, 3, 2, 1] |
| SG1 | [4, 3, 2, 1, 0] |
| SG2 | [3, 2, 1, 0, 4] |
| SG3 | [2, 1, 0, 4, 3] |
| SG4 | [1, 0, 4, 3, 2] |

| ∘ | I | G | G2 | G3 | G4 | S | SG1 | SG2 | SG3 | SG4 |
|---|---|---|---|---|---|---|---|---|---|---|
| I | I | G | G2 | G3 | G4 | S | SG1 | SG2 | SG3 | SG4 |
| G | G | G2 | G3 | G4 | I | SG4 | S | SG1 | SG2 | SG3 |
| G2 | G2 | G3 | G4 | I | G | SG3 | SG4 | S | SG1 | SG2 |
| G3 | G3 | G4 | I | G | G2 | SG2 | SG3 | SG4 | S | SG1 |
| G4 | G4 | I | G | G2 | G3 | SG1 | SG2 | SG3 | SG4 | S |
| S | S | SG1 | SG2 | SG3 | SG4 | I | G | G2 | G3 | G4 |
| SG1 | SG1 | SG2 | SG3 | SG4 | S | G4 | I | G | G2 | G3 |
| SG2 | SG2 | SG3 | SG4 | S | SG1 | G3 | G4 | I | G | G2 |
| SG3 | SG3 | SG4 | S | SG1 | SG2 | G2 | G3 | G4 | I | G |
| SG4 | SG4 | S | SG1 | SG2 | SG3 | G | G2 | G3 | G4 | I |

### Poligon 6 sisi: sudut interior 120°, orde G=6

| Aksi | Citra label 0…5 |
|---|---|
| I | [0, 1, 2, 3, 4, 5] |
| G | [1, 2, 3, 4, 5, 0] |
| G2 | [2, 3, 4, 5, 0, 1] |
| G3 | [3, 4, 5, 0, 1, 2] |
| G4 | [4, 5, 0, 1, 2, 3] |
| G5 | [5, 0, 1, 2, 3, 4] |
| S | [0, 5, 4, 3, 2, 1] |
| SG1 | [5, 4, 3, 2, 1, 0] |
| SG2 | [4, 3, 2, 1, 0, 5] |
| SG3 | [3, 2, 1, 0, 5, 4] |
| SG4 | [2, 1, 0, 5, 4, 3] |
| SG5 | [1, 0, 5, 4, 3, 2] |

| ∘ | I | G | G2 | G3 | G4 | G5 | S | SG1 | SG2 | SG3 | SG4 | SG5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I | I | G | G2 | G3 | G4 | G5 | S | SG1 | SG2 | SG3 | SG4 | SG5 |
| G | G | G2 | G3 | G4 | G5 | I | SG5 | S | SG1 | SG2 | SG3 | SG4 |
| G2 | G2 | G3 | G4 | G5 | I | G | SG4 | SG5 | S | SG1 | SG2 | SG3 |
| G3 | G3 | G4 | G5 | I | G | G2 | SG3 | SG4 | SG5 | S | SG1 | SG2 |
| G4 | G4 | G5 | I | G | G2 | G3 | SG2 | SG3 | SG4 | SG5 | S | SG1 |
| G5 | G5 | I | G | G2 | G3 | G4 | SG1 | SG2 | SG3 | SG4 | SG5 | S |
| S | S | SG1 | SG2 | SG3 | SG4 | SG5 | I | G | G2 | G3 | G4 | G5 |
| SG1 | SG1 | SG2 | SG3 | SG4 | SG5 | S | G5 | I | G | G2 | G3 | G4 |
| SG2 | SG2 | SG3 | SG4 | SG5 | S | SG1 | G4 | G5 | I | G | G2 | G3 |
| SG3 | SG3 | SG4 | SG5 | S | SG1 | SG2 | G3 | G4 | G5 | I | G | G2 |
| SG4 | SG4 | SG5 | S | SG1 | SG2 | SG3 | G2 | G3 | G4 | G5 | I | G |
| SG5 | SG5 | S | SG1 | SG2 | SG3 | SG4 | G | G2 | G3 | G4 | G5 | I |

Dengan V refleksi pada sumbu yang tegak lurus S, daftar aksi VG^k untuk k=0…5:

- VG0: [3, 2, 1, 0, 5, 4].
- VG1: [2, 1, 0, 5, 4, 3].
- VG2: [1, 0, 5, 4, 3, 2].
- VG3: [0, 5, 4, 3, 2, 1].
- VG4: [5, 4, 3, 2, 1, 0].
- VG5: [4, 3, 2, 1, 0, 5].

Tabel penuh memakai V diperoleh secara eksplisit dengan penggantian label di bawah:

| ∘ | I | G | G2 | G3 | G4 | G5 | V | VG1 | VG2 | VG3 | VG4 | VG5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I | I | G | G2 | G3 | G4 | G5 | V | VG1 | VG2 | VG3 | VG4 | VG5 |
| G | G | G2 | G3 | G4 | G5 | I | VG5 | V | VG1 | VG2 | VG3 | VG4 |
| G2 | G2 | G3 | G4 | G5 | I | G | VG4 | VG5 | V | VG1 | VG2 | VG3 |
| G3 | G3 | G4 | G5 | I | G | G2 | VG3 | VG4 | VG5 | V | VG1 | VG2 |
| G4 | G4 | G5 | I | G | G2 | G3 | VG2 | VG3 | VG4 | VG5 | V | VG1 |
| G5 | G5 | I | G | G2 | G3 | G4 | VG1 | VG2 | VG3 | VG4 | VG5 | V |
| V | V | VG1 | VG2 | VG3 | VG4 | VG5 | I | G | G2 | G3 | G4 | G5 |
| VG1 | VG1 | VG2 | VG3 | VG4 | VG5 | V | G5 | I | G | G2 | G3 | G4 |
| VG2 | VG2 | VG3 | VG4 | VG5 | V | VG1 | G4 | G5 | I | G | G2 | G3 |
| VG3 | VG3 | VG4 | VG5 | V | VG1 | VG2 | G3 | G4 | G5 | I | G | G2 |
| VG4 | VG4 | VG5 | V | VG1 | VG2 | VG3 | G2 | G3 | G4 | G5 | I | G |
| VG5 | VG5 | V | VG1 | VG2 | VG3 | VG4 | G | G2 | G3 | G4 | G5 | I |

Tabel komposisi merupakan alat pembuktian, bukan hanya cara menampilkan nama-nama transformasi.

Setiap baris dan kolom mengandung setiap elemen tepat satu kali. Ini mengikuti hukum pembatalan dan keberadaan invers. Baris dan kolom identitas mempertahankan nama elemen.

Tabel tidak harus simetris terhadap diagonal. Misalnya $SG\ne GS$.

Istilah **grup simetri dihedral** memakai akar Yunani *di*, dua, dan *hedra*, sisi atau dudukan. Di sini nama tersebut menandai kelompok berisi 2n transformasi dengan struktur tadi. Konvensi penulisan $D_n$ dan $D_{2n}$ berbeda antar-sumber; karena itu selalu sebut jumlah elemen secara eksplisit.

Teori grup secara sistematis akan dipelajari lebih lanjut pada pembahasan permutasi.

## 8. Latihan bertingkat

1. A=(-6, -3), B=(4, -2). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
2. A=(-5, -2), B=(3, -1). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
3. A=(-4, -1), B=(2, 0). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
4. A=(-3, 0), B=(1, 1). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
5. A=(-2, 1), B=(0, 2). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
6. A=(-1, 2), B=(-1, 3). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
7. A=(0, -3), B=(-2, 4). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
8. A=(1, -2), B=(-3, 5). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
9. A=(2, -1), B=(-4, 6). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
10. A=(3, 0), B=(4, 7). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
11. A=(4, 1), B=(3, 8). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
12. A=(5, 2), B=(2, 9). Norma A, B, A−B; uji jarak setelah refleksi titik asal.
13. Translasikan ruas PQ dengan v=(2, 1), P=(-5, -3),Q=(1, 0); titik tengah dan panjang citra.
14. Translasikan ruas PQ dengan v=(1, 2), P=(-4, -2),Q=(2, -1); titik tengah dan panjang citra.
15. Translasikan ruas PQ dengan v=(0, 3), P=(-3, -1),Q=(3, -2); titik tengah dan panjang citra.
16. Translasikan ruas PQ dengan v=(-1, 1), P=(-2, 0),Q=(4, -3); titik tengah dan panjang citra.
17. Translasikan ruas PQ dengan v=(-2, 2), P=(-1, 1),Q=(5, 0); titik tengah dan panjang citra.
18. Translasikan ruas PQ dengan v=(-3, 3), P=(0, 2),Q=(1, -1); titik tengah dan panjang citra.
19. Translasikan ruas PQ dengan v=(2, 1), P=(1, 3),Q=(2, -2); titik tengah dan panjang citra.
20. Translasikan ruas PQ dengan v=(1, 2), P=(2, -3),Q=(3, -3); titik tengah dan panjang citra.
21. Translasikan ruas PQ dengan v=(0, 3), P=(3, -2),Q=(4, 0); titik tengah dan panjang citra.
22. Translasikan ruas PQ dengan v=(-1, 1), P=(4, -1),Q=(5, -1); titik tengah dan panjang citra.
23. Translasikan ruas PQ dengan v=(-2, 2), P=(5, 0),Q=(1, -2); titik tengah dan panjang citra.
24. Translasikan ruas PQ dengan v=(-3, 3), P=(6, 1),Q=(2, -3); titik tengah dan panjang citra.
25. Urutan H∘G pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
26. Urutan G∘H pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
27. Urutan V∘G pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
28. Urutan G∘V pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
29. Urutan H∘V∘G pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
30. Urutan V∘H∘G pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
31. Urutan H∘J pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
32. Urutan J∘H pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
33. Urutan J∘V pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
34. Urutan V∘J pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
35. Urutan H∘V∘J pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
36. Urutan V∘H∘J pada P=(5, 2), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
37. Urutan H∘G pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
38. Urutan G∘H pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
39. Urutan V∘G pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
40. Urutan G∘V pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
41. Urutan H∘V∘G pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
42. Urutan V∘H∘G pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
43. Urutan H∘J pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
44. Urutan J∘H pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
45. Urutan J∘V pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
46. Urutan V∘J pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
47. Urutan H∘V∘J pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
48. Urutan V∘H∘J pada P=(-3, 7), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
49. Urutan H∘G pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
50. Urutan G∘H pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
51. Urutan V∘G pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
52. Urutan G∘V pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
53. Urutan H∘V∘G pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
54. Urutan V∘H∘G pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
55. Urutan H∘J pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
56. Urutan J∘H pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
57. Urutan J∘V pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
58. Urutan V∘J pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
59. Urutan H∘V∘J pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
60. Urutan V∘H∘J pada P=(-2, -4), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
61. Urutan H∘G pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
62. Urutan G∘H pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
63. Urutan V∘G pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
64. Urutan G∘V pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
65. Urutan H∘V∘G pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
66. Urutan V∘H∘G pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
67. Urutan H∘J pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
68. Urutan J∘H pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
69. Urutan J∘V pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
70. Urutan V∘J pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
71. Urutan H∘V∘J pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
72. Urutan V∘H∘J pada P=(1, -6), H refleksi x-axis, V y-axis, G rotasi90, J rotasi180.
73. Sederhanakan G_-730∘G_250 dan invers-nya (pusat sama).
74. Sederhanakan G_-180∘G_180 dan invers-nya (pusat sama).
75. Sederhanakan G_45∘G_-100 dan invers-nya (pusat sama).
76. Sederhanakan G_92∘G_-92 dan invers-nya (pusat sama).
77. Sederhanakan G_360∘G_5 dan invers-nya (pusat sama).
78. Sederhanakan G_735∘G_-5 dan invers-nya (pusat sama).
79. Sederhanakan G_610∘G_170 dan invers-nya (pusat sama).
80. Sederhanakan G_-615∘G_375 dan invers-nya (pusat sama).
81. Sederhanakan G_270∘G_180 dan invers-nya (pusat sama).
82. Sederhanakan G_30∘G_-400 dan invers-nya (pusat sama).
83. Sederhanakan G_780∘G_260 dan invers-nya (pusat sama).
84. Sederhanakan G_1030∘G_210 dan invers-nya (pusat sama).
85. P=(-4, 0), Q=(-2, 5), M=(0, 2). Cari single translasi T_QM∘T_PQ dan invers.
86. P=(-3, 1), Q=(-1, 4), M=(1, 1). Cari single translasi T_QM∘T_PQ dan invers.
87. P=(-2, 2), Q=(0, 3), M=(2, 0). Cari single translasi T_QM∘T_PQ dan invers.
88. P=(-1, 0), Q=(1, 2), M=(3, -1). Cari single translasi T_QM∘T_PQ dan invers.
89. P=(0, 1), Q=(-2, 1), M=(4, -2). Cari single translasi T_QM∘T_PQ dan invers.
90. P=(1, 2), Q=(-1, 0), M=(0, -3). Cari single translasi T_QM∘T_PQ dan invers.
91. P=(2, 0), Q=(0, -1), M=(1, -4). Cari single translasi T_QM∘T_PQ dan invers.
92. P=(3, 1), Q=(1, -2), M=(2, 2). Cari single translasi T_QM∘T_PQ dan invers.
93. P=(4, 2), Q=(-2, -3), M=(3, 1). Cari single translasi T_QM∘T_PQ dan invers.
94. P=(5, 0), Q=(-1, -4), M=(4, 0). Cari single translasi T_QM∘T_PQ dan invers.
95. Hitung S_O∘T_(-1, 2)∘S_O(P) untuk P=(-4, -3).
96. Hitung S_O∘T_(0, 1)∘S_O(P) untuk P=(-3, -2).
97. Hitung S_O∘T_(1, 0)∘S_O(P) untuk P=(-2, -1).
98. Hitung S_O∘T_(-1, -1)∘S_O(P) untuk P=(-1, 0).
99. Hitung S_O∘T_(0, -2)∘S_O(P) untuk P=(0, 1).
100. Hitung S_O∘T_(1, 2)∘S_O(P) untuk P=(1, -3).
101. Hitung S_O∘T_(-1, 1)∘S_O(P) untuk P=(2, -2).
102. Hitung S_O∘T_(0, 0)∘S_O(P) untuk P=(3, -1).
103. Hitung S_O∘T_(1, -1)∘S_O(P) untuk P=(4, 0).
104. Hitung S_O∘T_(-1, -2)∘S_O(P) untuk P=(5, 1).
105. Orde rotasi 15°, dan invers sebagai pangkat positif?
106. Orde rotasi 20°, dan invers sebagai pangkat positif?
107. Orde rotasi 24°, dan invers sebagai pangkat positif?
108. Orde rotasi 72°, dan invers sebagai pangkat positif?
109. Orde rotasi 120°, dan invers sebagai pangkat positif?
110. Orde rotasi 150°, dan invers sebagai pangkat positif?
111. Orde rotasi 210°, dan invers sebagai pangkat positif?
112. Orde rotasi 270°, dan invers sebagai pangkat positif?
113. Orde rotasi 225°, dan invers sebagai pangkat positif?
114. Orde rotasi 300°, dan invers sebagai pangkat positif?
115. Pada n=3, sederhanakan (SG^0)(SG^2) dan beri permutasi indeks.
116. Pada n=4, sederhanakan (SG^1)(SG^3) dan beri permutasi indeks.
117. Pada n=5, sederhanakan (SG^2)(SG^4) dan beri permutasi indeks.
118. Pada n=6, sederhanakan (SG^3)(SG^5) dan beri permutasi indeks.
119. Pada n=3, sederhanakan (SG^1)(SG^0) dan beri permutasi indeks.
120. Pada n=4, sederhanakan (SG^1)(SG^3) dan beri permutasi indeks.
121. Pada n=5, sederhanakan (SG^1)(SG^3) dan beri permutasi indeks.
122. Pada n=6, sederhanakan (SG^1)(SG^3) dan beri permutasi indeks.
123. Pada n=3, sederhanakan (SG^2)(SG^1) dan beri permutasi indeks.
124. Pada n=4, sederhanakan (SG^1)(SG^3) dan beri permutasi indeks.
125. Pada n=3, sederhanakan G^1(SG^0) dan sebut invers.
126. Pada n=4, sederhanakan G^2(SG^2) dan sebut invers.
127. Pada n=5, sederhanakan G^3(SG^4) dan sebut invers.
128. Pada n=6, sederhanakan G^4(SG^0) dan sebut invers.
129. Pada n=3, sederhanakan G^2(SG^2) dan sebut invers.
130. Pada n=4, sederhanakan G^2(SG^2) dan sebut invers.
131. Pada n=5, sederhanakan G^2(SG^2) dan sebut invers.
132. Pada n=6, sederhanakan G^2(SG^2) dan sebut invers.
133. T translasi perpindahan (1, 0), P=(2, -1). T^-3(P)?
134. T translasi perpindahan (2, -1), P=(2, -1). T^-2(P)?
135. T translasi perpindahan (3, -2), P=(2, -1). T^-1(P)?
136. T translasi perpindahan (4, -3), P=(2, -1). T^0(P)?
137. T translasi perpindahan (5, -4), P=(2, -1). T^1(P)?
138. T translasi perpindahan (6, -5), P=(2, -1). T^2(P)?
139. Eksperimen ruas PQ empat titik: mengapa mengecek sampel tidak membuktikan seluruh ruas?
140. Buktikan isometri injektif.
141. Apakah definisi isometri menyatakan secara eksplisit surjektif?
142. Untuk proyeksi y-axis, hitung citra A=(3,4), B=(−2,−1), jarak mula/citra.
143. Citra segitiga ordinat −3,5,2 oleh proyeksi y-axis?
144. Dilatasi r≥0 mana isometri?
145. Buktikan |A|=|−A| dengan koordinat.
146. Pembuktian rotasi sebagai isometri tanpa SAS?
147. Jelaskan citra ruas sama bukan hanya contained.
148. Buktikan citra garis penuh dari ruas dan dua sinar.
149. Buktikan sudut siku-siku terpelihara.
150. Mengapa paralel berbeda tetap paralel?
151. Apa yang dibutuhkan untuk membuktikan cakram citra = cakram?
152. P,Q dua titik tetap, M di luar ruas melalui Q. Bukti M tetap.
153. Apa semua titik mungkin bagi F(M) bila hanya Q tetap?
154. Buktikan tiga titik tidak segaris tetap memaksa identitas.
155. Dalam R³, apakah 3 titik tidak segaris tetap membuat seluruh pemetaan identitas?
156. Dua ruas PQ dan MN saling membagi di O, apa d(P,M) vs d(Q,N)?
157. Jika L mediatriks PP' dan QQ', apa d(P,Q) vs d(P',Q')?
158. Dua segitiga radial dari O dengan panjang pasangan dan sudut sama: isometri apa membuktikan jarak ujung?
159. Beri contoh penyangkal komutatif umum isometri.
160. Bukti asosiatif komposisi fungsi.
161. Kapan T_v komutatif dengan R_L?
162. Bukti dua refleksi melalui tegak lurus garis-garis sama dengan S_O.
163. Komposisi G_QM∘G_PQ dengan P,Q,M pada lingkaran radius positif?
164. G_QM unik jika Q=M=pusat?
165. Jika T=T^{-1}, apakah T identitas?
166. Jika G=G^{-1}, apakah G identitas?
167. F^5=I, F^8=I. Buktikan F=I.
168. F^9=I. Tulis invers sebagai pangkat.
169. Beri invers dari F=R1∘R2∘R3.
170. Bukti hukum pembatalan jika F invertibel.
171. Buktikan F=G jika F invers tersedia dan sama pada 3 titik tidak segaris.
172. Proyeksi P_x(x,y)=(x,0) memiliki invers?
173. Satu pemetaan yang menunjukkan F∘G=I tetapi G∘F≠I di domain nonfinite?
174. P=(1,2),Q=(4,2),P'=(−1,3),Q'=(−1,6). Bentuk isometri pasangan.
175. Buat pola lattice: T kanan 2,U atas3; posisi T³U², T²U^{-1} dari (0,0).
176. Pada persegi dengan titik sudut 0 diagonal kanan atas, daftar H,V,HV,VH.
177. Mengapa tabel komposisi persegi H,V,HG² dst bukan tabel angka?
178. Pada n=4, H G H =? HG=G^kH untuk k positif minimum?
179. Pada n=6, HG=G^kH, orde G?
180. Pada n=5, orde G72 dan invers?
181. Tuliskan sendiri seluruh tabel 2n elemen n=3 tanpa melihat §7.
182. Tuliskan seluruh tabel n=4 memakai S, lalu pakai V.
183. Tuliskan seluruh tabel n=5 dan n=6, beserta permutasi V untuk segi enam.
184. Buktikan semua SG^k punya orde2, untuk n≥3.
185. Sebut invers dari T_v∘G∘H.
186. Apa beda involusi dan invers?
187. Jika F^4=F^6=I, apakah F identitas?
188. Injektif pada domain tak hingga apakah otomatis surjektif?
189. Gambar L-shape berverteks (1,1),(4,1),(4,2),(2,2),(2,5),(1,5), lakukan V, S_O∘H, H∘S_O, V². Beri semua titik sudut citra.
190. Dari P=(1,1), T kanan2,U atas3; plot salinan motif pada T^k,U^k (k=1..4), T∘U,T²∘U,T³∘U,T∘U²,T∘U³,T²∘U².
191. Untuk ruas [P,Q] dengan P=(1,−2),Q=(4,3) hitung citra setelah refleksi pusat C=(2,1), refleksi y, rotasi90, rotasi180, dan translasi (3,−1).
192. Lingkaran pusat (−2,3),r=5: refleksi pusat, refleksi x=8, rotasi titik asal 90,180,270, translasi (4,−2).

## 9. Pembahasan latihan

1. |A|=√45, |B|=√20, jarak=√101; beda citra negatif dari A−B, norma sama.
2. |A|=√29, |B|=√10, jarak=√65; beda citra negatif dari A−B, norma sama.
3. |A|=√17, |B|=√4, jarak=√37; beda citra negatif dari A−B, norma sama.
4. |A|=√9, |B|=√2, jarak=√17; beda citra negatif dari A−B, norma sama.
5. |A|=√5, |B|=√4, jarak=√5; beda citra negatif dari A−B, norma sama.
6. |A|=√5, |B|=√10, jarak=√1; beda citra negatif dari A−B, norma sama.
7. |A|=√9, |B|=√20, jarak=√53; beda citra negatif dari A−B, norma sama.
8. |A|=√5, |B|=√34, jarak=√65; beda citra negatif dari A−B, norma sama.
9. |A|=√5, |B|=√52, jarak=√85; beda citra negatif dari A−B, norma sama.
10. |A|=√9, |B|=√65, jarak=√50; beda citra negatif dari A−B, norma sama.
11. |A|=√17, |B|=√73, jarak=√50; beda citra negatif dari A−B, norma sama.
12. |A|=√29, |B|=√85, jarak=√58; beda citra negatif dari A−B, norma sama.
13. P'=(-3, -2), Q'=(3, 1), titik tengah=(0,-0.5), panjang √45.
14. P'=(-3, 0), Q'=(3, 1), titik tengah=(0,0.5), panjang √37.
15. P'=(-3, 2), Q'=(3, 1), titik tengah=(0,1.5), panjang √37.
16. P'=(-3, 1), Q'=(3, -2), titik tengah=(0,-0.5), panjang √45.
17. P'=(-3, 3), Q'=(3, 2), titik tengah=(0,2.5), panjang √37.
18. P'=(-3, 5), Q'=(-2, 2), titik tengah=(-2.5,3.5), panjang √10.
19. P'=(3, 4), Q'=(4, -1), titik tengah=(3.5,1.5), panjang √26.
20. P'=(3, -1), Q'=(4, -1), titik tengah=(3.5,-1), panjang √1.
21. P'=(3, 1), Q'=(4, 3), titik tengah=(3.5,2), panjang √5.
22. P'=(3, 0), Q'=(4, 0), titik tengah=(3.5,0), panjang √1.
23. P'=(3, 2), Q'=(-1, 0), titik tengah=(1,1), panjang √20.
24. P'=(3, 4), Q'=(-1, 0), titik tengah=(1,2), panjang √32.
25. (-2, -5); norm tetap √29.
26. (2, 5); norm tetap √29.
27. (2, 5); norm tetap √29.
28. (-2, -5); norm tetap √29.
29. (2, -5); norm tetap √29.
30. (2, -5); norm tetap √29.
31. (-5, 2); norm tetap √29.
32. (-5, 2); norm tetap √29.
33. (5, -2); norm tetap √29.
34. (5, -2); norm tetap √29.
35. (5, 2); norm tetap √29.
36. (5, 2); norm tetap √29.
37. (-7, 3); norm tetap √58.
38. (7, -3); norm tetap √58.
39. (7, -3); norm tetap √58.
40. (-7, 3); norm tetap √58.
41. (7, 3); norm tetap √58.
42. (7, 3); norm tetap √58.
43. (3, 7); norm tetap √58.
44. (3, 7); norm tetap √58.
45. (-3, -7); norm tetap √58.
46. (-3, -7); norm tetap √58.
47. (-3, 7); norm tetap √58.
48. (-3, 7); norm tetap √58.
49. (4, 2); norm tetap √20.
50. (-4, -2); norm tetap √20.
51. (-4, -2); norm tetap √20.
52. (4, 2); norm tetap √20.
53. (-4, 2); norm tetap √20.
54. (-4, 2); norm tetap √20.
55. (2, -4); norm tetap √20.
56. (2, -4); norm tetap √20.
57. (-2, 4); norm tetap √20.
58. (-2, 4); norm tetap √20.
59. (-2, -4); norm tetap √20.
60. (-2, -4); norm tetap √20.
61. (6, -1); norm tetap √37.
62. (-6, 1); norm tetap √37.
63. (-6, 1); norm tetap √37.
64. (6, -1); norm tetap √37.
65. (-6, -1); norm tetap √37.
66. (-6, -1); norm tetap √37.
67. (-1, -6); norm tetap √37.
68. (-1, -6); norm tetap √37.
69. (1, 6); norm tetap √37.
70. (1, 6); norm tetap √37.
71. (1, -6); norm tetap √37.
72. (1, -6); norm tetap √37.
73. G_240; invers G_120.
74. G_0; invers G_0.
75. G_305; invers G_55.
76. G_0; invers G_0.
77. G_5; invers G_355.
78. G_10; invers G_350.
79. G_60; invers G_300.
80. G_120; invers G_240.
81. G_90; invers G_270.
82. G_350; invers G_10.
83. G_320; invers G_40.
84. G_160; invers G_200.
85. T_PM, v=(4, 2); invers T_MP, v=(-4, -2).
86. T_PM, v=(4, 0); invers T_MP, v=(-4, 0).
87. T_PM, v=(4, -2); invers T_MP, v=(-4, 2).
88. T_PM, v=(4, -1); invers T_MP, v=(-4, 1).
89. T_PM, v=(4, -3); invers T_MP, v=(-4, 3).
90. T_PM, v=(-1, -5); invers T_MP, v=(1, 5).
91. T_PM, v=(-1, -4); invers T_MP, v=(1, 4).
92. T_PM, v=(-1, 1); invers T_MP, v=(1, -1).
93. T_PM, v=(-1, -1); invers T_MP, v=(1, 1).
94. T_PM, v=(-1, 0); invers T_MP, v=(1, 0).
95. T_(1, -2)(P)=(-3, -5).
96. T_(0, -1)(P)=(-3, -3).
97. T_(-1, 0)(P)=(-3, -1).
98. T_(1, 1)(P)=(0, 1).
99. T_(0, 2)(P)=(0, 3).
100. T_(-1, -2)(P)=(0, -5).
101. T_(1, -1)(P)=(3, -3).
102. T_(0, 0)(P)=(3, -1).
103. T_(-1, 1)(P)=(3, 1).
104. T_(1, 2)(P)=(6, 3).
105. Orde 24; G^{-1}=G^{23}.
106. Orde 18; G^{-1}=G^{17}.
107. Orde 15; G^{-1}=G^{14}.
108. Orde 5; G^{-1}=G^{4}.
109. Orde 3; G^{-1}=G^{2}.
110. Orde 12; G^{-1}=G^{11}.
111. Orde 12; G^{-1}=G^{11}.
112. Orde 4; G^{-1}=G^{3}.
113. Orde 8; G^{-1}=G^{7}.
114. Orde 6; G^{-1}=G^{5}.
115. G^2; [2, 0, 1].
116. G^2; [2, 3, 0, 1].
117. G^2; [2, 3, 4, 0, 1].
118. G^2; [2, 3, 4, 5, 0, 1].
119. G^2; [2, 0, 1].
120. G^2; [2, 3, 0, 1].
121. G^2; [2, 3, 4, 0, 1].
122. G^2; [2, 3, 4, 5, 0, 1].
123. G^2; [2, 0, 1].
124. G^2; [2, 3, 0, 1].
125. SG^2; [1, 0, 2]; invers sendiri.
126. SG^0; [0, 3, 2, 1]; invers sendiri.
127. SG^1; [4, 3, 2, 1, 0]; invers sendiri.
128. SG^2; [4, 3, 2, 1, 0, 5]; invers sendiri.
129. SG^0; [0, 2, 1]; invers sendiri.
130. SG^0; [0, 3, 2, 1]; invers sendiri.
131. SG^0; [0, 4, 3, 2, 1]; invers sendiri.
132. SG^0; [0, 5, 4, 3, 2, 1]; invers sendiri.
133. (-1, -1).
134. (-2, 1).
135. (-1, 1).
136. (2, -1).
137. (7, -5).
138. (14, -11).
139. Pencitraan titik lain belum diuji; bukti dua inklusi memakai SEG dan jarak.
140. F(P)=F(Q) ⇒ d(P,Q)=d(F(P),F(Q))=0 ⇒ P=Q.
141. Tidak, tetapi untuk bidang Euclidean akan dibuktikan di bab B. Jangan menyimpulkan surjektif dari injektif umum.
142. (0,4),(0,−1); asal √50, citra5; bukan isometri.
143. Ruas vertikal x=0 dengan y∈[−3,5]; bukti titik di sisi ekstrem memenuhi interval.
144. r=1; bila negative factors juga diizinkan, r=−1 juga.
145. Kuadrat tiap tanda negatif sama, akar principal tak negatif.
146. Gunakan representasi cos,sin lingkaran satuan; kuadrat norma citra ekspansi membatalkan suku campuran karena c²+s²=1.
147. Gunakan SEG untuk inklusi; pilih Y pada ruas citra, ambil M pada ruas asal jarak sama dari ujung P; keunikan titik dengan jarak itu memberi F(M)=Y.
148. Citra ruas serta dua sinar sesuai posisi lewat SEG, keunikan pada jarak dari titik sudut memberi cakupan penuh.
149. Tiga jarak terpelihara, kebalikan Pythagoras pada segitiga citra.
150. Jika citra berpotongan, ada P,Q dengan citra sama; injektif memberi titik potong asli, kontradiksi.
151. Jarak memberi inklusi; invers atau surjektivitas untuk tiap titik sasaran.
152. Q terletak antara P dan F(M) karena SEG; jaraknya dari P sama dan arah sama ⇒ M'=M.
153. Lingkaran pusat Q radius d(Q,M); rotasi pusat Q mencapai setiap titik, kasus r=0 hanya Q.
154. Garis dua pasangan tetap pada setiap titik; untuk X pilih garis melalui X memotong kedua garis pada titik berbeda; kedua titik tetap ⇒ X tetap.
155. Tidak, refleksi terhadap bidang tiga titik mempertahankan mereka; 4 tidak sebidang cukup.
156. Sama, refleksi pusat O menukar masing-masing pasangan.
157. Sama, refleksi L membawa pasangan ke citra.
158. Rotasi menyelaraskan sinar pertama, jika posisi sinar kedua berlawanan orientasi tambahkan refleksi pada sinar pertama; radius sama.
159. H∘G(1,2)=(−2,−1), G∘H(1,2)=(2,1), sehingga beda.
160. Kedua sisi-sisi pada P sama-sama F(G(H(P))).
161. jika dan hanya jika v paralel L atau nol, karena N·v=0 jika dan hanya jika komponen normal tidak berubah refleksi.
162. Koordinat sumbu keduanya membalik tanda x dan y, hasil (−x,−y).
163. G_PM; komposisi pusat sama, mengirim P→M dan rotasi demikian unik.
164. Tidak semua rotasi pusat sama menetapkan pusat.
165. Ya, v=−v ⇒ v=0.
166. Tidak selalu; θ modulo 360 =0 atau180.
167. F³=I, F²=I, F=I via selisih eksponen; invers tersedia dari F^5.
168. F^8.
169. R3∘R2∘R1, setiap Ri invers dirinya.
170. F∘G=F∘H; kalikan komposisi F^{-1} kiri.
171. F^{-1}∘G menetapkan tiga titik, maka I.
172. Tidak, (2,1),(2,8) kedua (2,0), invers tidak dapat memberi dua masukan.
173. Pada N={0,1,...}, G(n)=n+1, F(n)=max(n−1,0). F∘G=I, G∘F(0)=1≠0.
174. Translasi (−2,1) memberi P' dan X=(2,3); rotasi90° tentang P' mengirim X ke Q'.
175. (6,6),(4,−3); komutatif translasi.
176. [3,2,1,0], [1,0,3,2], [2,3,0,1], [2,3,0,1].
177. Entri adalah fungsi, aturan komposisi; kesamaan fungsi diuji dari tindakan, bukan perkalian nilai.
178. G³; k=3.
179. k=5, orde6.
180. 5, invers G⁴.
181. Gunakan empat rumus komposisi dan modulo3; hasil persis tabel §7.
182. Empat rumus modulo4; V=SG²; bandingkan tabel kedua §7.
183. Empat rumus modulo5 dan6; V=SG³ pada segi enam, lihat jawaban tabel lengkap §7.
184. (SG^k)(SG^k)=G^{k−k}=I dan SG^k bukan identitas karena membalik urutan label.
185. H∘G^{-1}∘T_{−v}.
186. Involusi adalah fungsi yang invers-nya dirinya sendiri; invers umum bisa berbeda.
187. Tidak; gcd=2 hanya memberi F²=I. Refleksi bukan identitas contoh.
188. Tidak, G:N→N, n↦n+1 tidak mencapai 0.
189. V: (−1,1),(−4,1),(−4,2),(−2,2),(−2,5),(−1,5). S_O∘H=V, H∘S_O=V memberi daftar yang sama; V² kembali original.
190. T^k(P)=(1+2k,1), U^k(P)=(1,1+3k); campuran berturut (3,4),(5,4),(7,4),(3,7),(3,10),(5,7), geser seluruh motif sesuai v.
191. Titik ujung berturut: (3,4),(0,−1); (−1,−2),(−4,3); (2,1),(−3,4); (−1,2),(−4,−3); (4,−3),(7,2). Setiap citra ruas antara pasangan tersebut.
192. Pusat berturut (−2,3),(18,3),(−3,−2),(2,−3),(3,2),(2,1), radius5 semua.

## 10. Evaluasi mandiri

Sasaran 20/25, khusus bukti harus memberi alasan serta domain dan kasus batas.

1. Norma (−5,12), jarak dari (−5,12) ke titik asal?
2. Apakah F(x,y)=(x,2y) isometri?
3. Proyeksi y-axis dari (4,−2),(−7,−2) sama? Apakah dua masukan sama?
4. Bukti F isometri injektif.
5. Bukti F([P,Q])=[FP,FQ] dengan dua inklusi.
6. Jika F(P)=P,F(Q)=Q, apakah F(M)=M untuk M di perpanjangan garis PQ?
7. Jika F menetapkan semua titik satu garis, apakah F=I?
8. Di R³, berapa titik tidak sebidang tetap cukup?
9. G∘H dan H∘G di (2,−1) (G rotasi90,H refleksi x-axis).
10. Apakah F∘G selalu G∘F? Apakah komposisi asosiatif?
11. Sederhanakan G_−135∘G_765 dan invers.
12. T_v dengan v=(2,−3), T_v^−4(P) untuk P=(1,2).
13. Jika G=rotasi 40°, berapa orde?
14. Invers F∘G∘H?
15. Jika F^6=I, invers F apa?
16. Jika F^6=F^9=I, apakah F=I?
17. Bukti invers unik.
18. R_L dan T_v komutatif jika L:y=2, v=(4,0)?
19. R_L dan T_v komutatif jika L:y=2, v=(4,1)?
20. Untuk n=5, (SG³)(SG¹)=?
21. Untuk n=6, G⁴(SG²)=?
22. Permutasi SG² pada n=4.
23. Apa invers SG⁴ di n=5, buktikan?
24. Lingkaran pusat (0,2),r=4, citra rotasi180 titik asal kemudian translasi (1,3).
25. Bukti F=G dari agreement pada tiga titik tidak segaris jika F invertibel.

## 11. Pembahasan evaluasi dan audit

1. 13, sama 13.
2. Tidak; (0,0),(0,1) jarak1 menjadi2.
3. Ya citra (0,−2), tidak inputnya.
4. d(FP,FQ)=0 ⇒ d(P,Q)=0 ⇒P=Q.
5. SEG memberi inklusi; pilih titik sasaran dengan jarak dari FP r, pilih titik asal unik jarak r dari P, citranya unik sasaran.
6. Ya, SEG dan jarak yang sama menentukan arah luar serta posisi unik.
7. Belum tentu, refleksi garis tersebut contoh penyangkal.
8. Empat; 4 titik tidak sebidang menentukan seluruh ruang dengan tiga beda vektor basis.
9. H lalu G: (−1,2). G lalu H: (1,−2).
10. Tidak selalu komutatif, ya asosiatif bila domain cocok.
11. G_270; invers G_90.
12. P−4v=(−7,14).
13. 9 karena 9×40=360.
14. H^{-1}∘G^{-1}∘F^{-1}.
15. F^5.
16. Tidak harus; gcd3, rotasi120° contoh memenuhi.
17. U=U(FV)=(UF)V=V.
18. Ya, v paralel L (normal (0,1) dot v=0).
19. Tidak karena dot normal≠0.
20. G^{−2}=G³.
21. SG^{2−4}=SG⁴.
22. [2,1,0,3], karena i↦−(i+2) mod4.
23. SG⁴, kuadrat G^{4−4}=I.
24. Pusat (1,1), radius4.
25. F^{-1}∘G menetapkan tiga titik ⇒ identitas ⇒G=F.

**Audit:** R8 §§12.1–12.3 dan R1 §§6.2–6.4 seluruh keluarga definisi, inklusi, titik-titik tetap, 3D, norma, lingkaran/cakram, komposisi, urutan, iterasi, invers, hukum pembatalan, orde, permutasi/tabel simetri n=3,4,5,6, dan hubungan refleksi–translasi telah dicakup.

Sifat surjektif isometri bidang secara umum belum digunakan tanpa syarat; bab berikut membuktikannya lewat klasifikasi global. Semua soal latihan menggunakan ekspresi atau konfigurasi baru. Tabel lengkap diuji melalui komposisi permutasi independen.
