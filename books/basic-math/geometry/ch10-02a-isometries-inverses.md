# Bab 10.2 A — Isometri, komposisi, invers dan aljabar simetri

**Sumber:** R8 Bab 12 §§1–3 hlm. 356–376; R1 Bab 6 §§2–4 hlm. 143–163 hingga heading §5, termasuk soal permutasi dan tabel komposisi pada hlm.158–162. Bab ini menyelesaikan sifat dasar dan operasi isometri; karakterisasi semua isometri bidang dan fondasi kongruensi diberikan pada Bab 10.2 B.

## 1. Isometri: definisi, observasi dan pembuktian

| Istilah | Etimologi | Arti |
|---|---|---|
| Isometri | Yunani *isos* (sama), *metron* (ukuran). | Pemetaan F:Rⁿ→Rⁿ yang mempertahankan jarak setiap pasangan titik. |
| Rigid | Latin *rigidus*, kaku. | Sebutan intuitif bagi pemetaan yang tidak meregangkan jarak. Tidak berarti benda fisik selalu kaku. |
| Injektif | Latin *in-jacere*, melempar ke dalam. | Input berbeda memberi output berbeda. |
| Surjektif | Prancis *sur* (di atas) + akar *jacere*. | Setiap titik kodomain tercapai oleh sedikitnya satu input. |
| Komposisi | Latin *componere*, menyusun bersama. | Menerapkan pemetaan satu demi satu dengan urutan tertentu. |
| Asosiatif | Latin *associare*, menggabungkan. | Pengelompokan operasi tidak mengubah hasil; urutan operand tetap. |
| Invers | Latin *invertere*, membalik. | Pemetaan yang mengembalikan hasil ke input, sisi kiri dan kanan identitas. |
| Iterasi | Latin *iterare*, mengulang. | Komposisi berulang pemetaan dengan dirinya. |
| Permutasi | Latin *permutare*, mengubah susunan. | Bijeksi dari himpunan terbatas ke dirinya; menukar label tanpa menghilangkan/menambah. |
| Konjugasi | Latin *conjugare*, memasangkan. | Ekspresi H∘G∘H^{-1}, perubahan representasi oleh H. |
| Grup | Prancis *groupe*, kumpulan. | Himpunan dengan operasi tertutup, asosiatif, identitas, invers setiap elemen; definisi ini diperkenalkan sebagai jembatan, bukan teori aljabar abstrak lengkap. |

Definisi: d(F(P),F(Q))=d(P,Q) untuk seluruh P,Q. Artinya bukan hanya mempertahankan panjang satu sisi atau satu figur tertentu. Konstan F(P)=C gagal karena dua titik berbeda menjadi berjarak nol; dilatasi faktor r>0 ialah isometri iff r=1 (untuk P≠Q, d'=r d menuntut r=1). Jika r negatif yang diizinkan dari Bab 8.3, iff |r|=1; r=−1 adalah refleksi pusat. Proyeksi x-axis P_x(x,y)=(x,0) bukan isometri: P=(2,1),Q=(2,4) mempunyai jarak3, kedua citra (2,0). Proyeksi y-axis P_y(x,y)=(0,y): jarak citra |y−v| ≤√((x−u)²+(y−v)²); sama iff x=u. P_y(A)=P_y(B) hanya menunjukkan y_A=y_B, bukan A=B. Citra triangle (region atau batas) di y-axis adalah ruas dari ordinat minimum hingga maksimum, karena tiap titik segitiga mempunyai ordinat di interval itu, dan sisi yang menghubungkan dua titik ekstrem menerima setiap ordinat di antaranya; degenerat jika semua ordinat sama.

Eksperimen: gambar P=(0,0),Q=(3,0),M=(3,4). Jarak PQ=3,QM=4,PM=5; sudut Q=90°. Gambar refleksi pada x=1, rotasi 90° pusat (1,1), translasi (−2,3), dilatasi r=3 pusat O. Hitung/ukur ulang semua pasangan: tiga pertama jarak {3,4,5}, terakhir {9,12,15}. Sudut kanan bertahan pada semuanya. Pilih dua garis paralel y=1 dan y=3; refleksi x=1 tetap horizontal, rotasi 90° origin menjadi x=−1 dan x=−3, translasi memberi dua horizontal lagi. Kesimpulan eksperimen bersifat ilustrasi: bukti universal di bawah.

Sumber R8 menerima refleksi, rotasi, translasi, sudut dan pemetaan ruas/garis sebagai postulat pada urutan pedagogis itu; R1 memakai postulat pelestarian jarak transformasi dasar lalu membuktikan ruas. Kita sudah mempunyai rumus jarak koordinat, dot product dan definisi ruas, sehingga dapat memberi pembuktian langsung dengan jelas. Ini bukan menuduh sumber salah; pilihan aksioma dan urutan deduksi berbeda. Hindari membuktikan SAS dengan rotasi memakai SAS lagi. Bila mendasari kongruensi dari isometri, pelestarian jarak rotasi dibuktikan dari koordinat dan identitas trig atau geometri lingkaran yang sudah dipilih sebagai fondasi.

## 2. Norma dan jarak; contoh isometri dibuktikan

Dalam koordinat |A|=√(a₁²+a₂²), |A|=|−A|. Maka 

```math
d(A,B)=|A-B|=|B-A|.
```

Contoh A=(−2,4), B=(1,−3); A−B=(−3,7), d=√58. Contoh titik irasional (√2,√3) norm √5. Untuk vektor U, d(A,A+U)=|(A+U)−A|=|U|, aturan komutatif dan asosiatif komponen memperjelas perpindahan bebas. Pada R³,nD gunakan jumlah kuadrat seluruh komponen.

Definisi isometri setara dengan |F(P)−F(Q)|=|P−Q|.
1. Translasi T_v: beda citra P+v−Q−v=P−Q (jarak).
2. Refleksi origin S_O: beda citra −(P−Q), norm sama. Refleksi pusat lain juga demikian (konstanta 2C membatalkan).
3. Refleksi x-axis: P=(x,y),Q=(u,v), beda citra (x−u,−(y−v)); kuadrat norma sama. Refleksi terhadap L sembarang memakai dekomposisi normal dan komponen paralel yang telah dibuktikan pada Bab 10.1.
4. Rotasi pusat O: dengan c=cosθ,s=sinθ dari unit circle, Qθ(x,y)=(cx−sy,sx+cy). Untuk perpindahan (u,v),

```math
(cu-sv)^2+(su+cv)^2=(c^2+s^2)(u^2+v^2)=u^2+v^2.
```

Karena (c,s) pada unit circle, c²+s²=1. Rumus rotasi koordinat memakai dasar representasi orthogonal dan arah positif Bab 10.1; teori trig lanjutan akan mengembangkannya. Ini bukti algebraic jarak setelah representasi tersebut diketahui, bukan memohon SAS. Pusat lain hanya menambah dan mengurangi C. Invers menggunakan θ berlawanan, valid untuk semua θ.
    
Untuk F isometri, bila P≠Q, d(P,Q)>0; d(F(P),F(Q))>0 sehingga F(P)≠F(Q). Jadi injektif. Tidak boleh menyimpulkan surjektif hanya dari injektif; pemetaan R→R contoh x↦e^x injektif tetapi tidak surjektif. Untuk isometri seluruh Euclidean space, surjektivitas benar namun membutuhkan pembuktian. Bab 10.2 B akan membuktikan melalui karakterisasi, bukan asumsi diam-diam.

## 3. Citra ruas, sinar, garis, sudut, area dan lingkaran

Untuk titik berbeda P,Q, definisikan P'=F(P),Q'=F(Q). Jika M∈[P,Q], teorema SEG menyatakan d(P,M)+d(M,Q)=d(P,Q). Karena F mempertahankan jarak, M'=F(M) memenuhi persamaan yang sama dengan P',Q'; arah balik SEG memberi M'∈[P',Q']. Ini membuktikan inklusi pertama.

Untuk inklusi sebaliknya, pilih Y∈[P',Q']; r=d(P',Y) antara 0 dan d(P',Q')=d(P,Q). Pada [P,Q] ada tepat satu M dengan d(P,M)=r, yakni M=P+(r/d(P,Q))(Q−P). Dari inklusi pertama, F(M) berada pada [P',Q'] dan jarak r dari P'; satu-satunya titik demikian ialah Y. Jadi **F([P,Q])=[P',Q']**. Jika P=Q, keduanya singleton. Perhatikan teknik umum: kesetaraan himpunan dibuktikan dengan dua inklusi; satu inklusi saja tidak cukup.

Garis melalui P,Q terdiri atas [P,Q], sinar dari P menjauhi Q, dan sinar dari Q menjauhi P. Untuk M di luar ruas dan Q di antara P,M, SEG menyatakan d(P,M)=d(P,Q)+d(Q,M); citra memenuhi Q' di antara P',M'. Dengan demikian citra berada pada sinar bersesuaian. Untuk surjektivitas pada sinar, pilih Y di sinar citra dan pilih titik M di sinar asli dengan jarak sama dari P; keunikan posisi membuat F(M)=Y. Kasus sisi P simetris. Maka F(L)=garis melalui P',Q', dan citra setiap sinar adalah sinar dengan vertex citra dan arah melalui citra titik dalam sinar.

Bila M=P+t(Q−P) dengan real t, rasio jarak dan arah sinar/ruas memastikan F(M)=P'+t(Q'−P') untuk t apa pun. Ini bukan pernyataan semua fungsi affine; ini akibat langsung isometri dan garis. Dengan mengatur P=origin, F dilanjutkan pada seluruh bidang di bab berikut.

Untuk dua sinar dari B melalui A,C, keduanya nonzero, dot product dapat dihitung dari tiga jarak:

```math
(A-B)\cdot(C-B)=\frac{d(A,B)^2+d(C,B)^2-d(A,C)^2}{2}.
```

Jika isometri, pembilang dan norma kedua sisi tetap; rasio cosinus sudut tetap. Pada setengah lingkaran atas unit, tiap absis x menentukan ordinat unik y=√(1−x²), sehingga dua titik arah berbeda untuk θ∈[0,180°] tidak dapat mempunyai x yang sama; cosinus injektif di interval tersebut. Maka ukuran sudut sama. Untuk sudut siku, cukup dot0 atau converse Pythagoras dari tiga kuadrat jarak. Citra sinar telah pasti. Orientasi tanda sudut rotasi tidak selalu tetap karena refleksi dapat membalik.

Garis paralel L,K yang berbeda tidak bersilangan. Andaikan F(L),F(K) berpotongan di X. Karena definisi image, X=F(P)=F(Q) untuk P∈L,Q∈K. Injektivitas memberi P=Q, kontradiksi. Citra keduanya garis, sehingga paralel; jika asli berimpit maka citra berimpit. Perpendicular: pilih titik potong B, A∈L,C∈K berbeda B. d(A,C)²=d(A,B)²+d(B,C)²; jarak citra sama, converse Pythagoras membuat sudut citra siku. Maka dua pasangan sisi rectangle tetap paralel dan empat sudut tetap siku; panjang sisi tetap, luas panjang×lebar sama. Untuk region rectangle, tunjukkan interior via ruas yang menghubungkan sisi berhadapan; hasil mencakup rectangle penuh. Triangle juga dipetakan ke triangle sebagai union ruas dari satu vertex ke sisi opposite, area sama melalui tinggi dan alas.

![Pelestarian ruas, garis dan sudut](assets/isometry-segments.svg)

Untuk lingkaran S pusat C radius r, jika F isometri maka F(S)⊆lingkaran pusat F(C) radius r. Jika F diketahui memiliki invers, pilih Y pada lingkaran target, X=F^{-1}(Y); d(X,C)=d(Y,F(C))=r, sehingga X∈S, Y∈F(S). Untuk cakram ganti =r menjadi ≤r. Tidak mengklaim hasil dua arah dengan injektif saja. Untuk transformasi dasar (telah terbukti invers), lingkaran/cakram selalu bercitra lingkaran/cakram dengan pusat citra C dan radius sama. Contoh S pusat (2,3), r=2:
- refleksi melalui C: pusat tetap; semua titik dipasangkan antipodal;
- refleksi x=−1: pusat (−4,3);
- rotasi pusat O 90°,180°,270°: masing-masing pusat (−3,2),(−2,−3),(3,−2);
- translasi (−2,5): pusat (0,8).
Radius selalu 2. Sphere dan ball 3D analog jika F memiliki invers; tidak meringkas bola sebagai permukaan.

## 4. Titik tetap: dari satu hingga tiga, lalu ruang

Jika F isometri dan Q tetap, untuk M dengan r=d(M,Q), maka F(M) harus di lingkaran pusat Q, radius r. **Semua** titik lingkaran mungkin sebagai citra karena rotasi tentang Q dengan sudut yang mengirim M ke titik target (r>0) ada, dan r=0 hanya Q. Jika P,Q dua titik tetap berbeda, setiap M pada garis PQ tetap. Buktikan kasus ruas, di luar lewat Q, dan di luar lewat P menggunakan SEG §3 dan sifat jarak menuju P/Q. Pada ruas, F(M) harus di ruas dan distance dari P sama; di luar melalui Q, Q'＝Q di antara P'=P dan M', dan jarak dari P sama; pada sisi satunya tukar P,Q. Ini menutup bukan cuma titik tengah, melainkan seluruh garis.

Untuk M di luar garis PQ, kemungkinan citranya adalah M atau refleksi M terhadap PQ. Ini mengikuti dua lingkaran pusat P,Q dan radius masing-masing d(P,M),d(Q,M); irisan maksimal dua titik. Cari koordinat dengan P=(0,0),Q=(d,0),d>0; jika M=(x,y) dan M'=(u,v), dari
u²+v²=x²+y² dan (u−d)²+v²=(x−d)²+y²,
pengurangan memberi u=x, lalu v²=y². Maka v=±y. Dua kemungkinan **untuk tiap titik** bukan berarti pilihan boleh bebas berbeda per titik: pelestarian jarak semua pasangan mengikatnya. Bab berikut membuktikan klasifikasi global.

**Teorema tiga titik.** Jika F meninggalkan tiga titik P,Q,M yang noncollinear tetap, maka F identitas. Bukti geometris R1: semua titik pada garis PQ dan QM tetap. Untuk X di luar kedua garis, pilih Y∈PQ dan Z∈QM sehingga X,Y,Z collinear dan Y≠Z. Konstruksi: pilih Z∈QM bukan Q, dan hindari pilihan yang menghasilkan XZ sejajar PQ; hanya berhingga kandidat dilarang, garis QM mempunyai tak hingga titik. Maka garis XZ memotong PQ di Y≠Z. Karena Y,Z tetap, seluruh garis YZ tetap, khususnya X. Jika X di salah satu garis, sudah tetap. Jadi untuk tiap X, F(X)=X. Alternatif aljabar: F(X)=X atau refleksi terhadap PQ; jarak ke M off-line menghilangkan ambiguitas kecuali X pada PQ. 

Di R³, teorema ruas/garis dua titik tetap tetap valid dari SEG atau koordinat. Tiga titik noncollinear tetap memaksa **bidang** yang melaluinya tetap pointwise, dengan konstruksi garis yang sama di bidang, tetapi tidak seluruh ruang (refleksi melalui bidang memberi counterexample). Empat titik noncoplanar tetap memaksa identitas seluruh ruang. Bukti koordinat lebih umum: tetapkan titik P0, P1,…,Pn dengan v_i=P_i−P0 membentuk basis Rⁿ (linearly independent spanning, basis formal nanti). Untuk X dan Y=F(X), d(X,P_i)=d(Y,P_i) semua i. Kurangi persamaan kuadrat untuk i dari persamaan i=0; diperoleh 2(Y−X)·v_i=0. Karena v_i basis, Y−X orthogonal ke semua ruang, khususnya diri sendiri, sehingga |Y−X|²=0, X=Y. Di n=3 gunakan tiga vektor tidak coplanar. Asumsi yang dipakai: Euclidean squared distance, dot product positif, dan basis span. Generalisasi tidak menyatakan sembarang ruang metrik punya sifat demikian.

Aplikasi:
- Dua ruas berpotongan di midpoint O ⇒ S_O(P)=Q dan S_O(M)=N; d(P,M)=d(Q,N).
- Sumbu L mediatriks PP' dan QQ' ⇒ R_L(P)=P',R_L(Q)=Q', d(P,Q)=d(P',Q').
- Jika d(O,A)=d(O,A'),d(O,B)=d(O,B') dan sudut AOB sama dengan A'OB', rotasi tentang O membawa A ke A'. B mungkin ke B' atau refleksinya pada OA'; jika yang kedua, tambahkan refleksi OA'. Seluruh pasangan target tercapai, maka d(A,B)=d(A',B'). Kasus radial nol dikerjakan langsung. Ini memberi bukti SAS tanpa memakai SAS sebagai premis setelah isometri dasar dibuktikan.

## 5. Komposisi, urutan, identitas, asosiatif

Dua pemetaan F,G dapat dikomposisikan jika output G berada dalam domain F. Di sini semua bidang→bidang. Definisi

```math
(F\circ G)(P)=F(G(P)).
```

G dikerjakan lebih dulu. Ini posisi penulisan fungsi bersarang, bukan pilihan "kiri ke kanan". Eksperimen: R refleksi y-axis, G rotasi +90° sekitar origin. P=(3,1): R(P)=(−3,1), G(R(P))=(−1,−3). Tetapi G(P)=(−1,3), R(G(P))=(1,3). Jadi G∘R≠R∘G. Keduanya mewarisi isometri: untuk tiap P,Q,

```math
d(F(G(P)),F(G(Q)))=d(G(P),G(Q))=d(P,Q).
```

Sangat penting: ketertutupan komposisi isometri tidak menyiratkan komutatif.

![Urutan pemetaan dan hasil berbeda](assets/isometry-composition.svg)

I∘F=F∘I=F, karena I(P)=P. Asosiatif untuk semua fungsi dengan domain/kodomain sesuai:
((F∘G)∘H)(P)=F(G(H(P)))=(F∘(G∘H))(P).
Artinya boleh hilangkan tanda kurung, tetap urutan H dulu,G lalu,F terakhir. Komposisi 3–k isometri tetap isometri dengan induksi.

Refleksi yang sama dua kali R_L²=I, tiga kali R_L³=R_L. Untuk dua garis perpendicular L,K berpotongan di O, pilih L x-axis, K y-axis; R_L∘R_K(x,y)=(−x,−y)=S_O, dan urutan terbalik sama. Bukti geometris: jika P memproyeksi pada L dan K menjadi kaki U,V, keempat proyeksi menghasilkan persegi panjang sejajar sumbu; tanda jarak dari sumbu berubah satu per satu, lekuk P→P'→P'' membuat O midpoint PP''; hasil refleksi pusat. Kasus P pada salah satu sumbu langsung. 

Rotasi pusat sama: G_θ∘G_φ=G_{θ+φ}. Argumentasi arah: perpindahan radial φ diikuti θ menambah sudut berorientasi, modulo 360. Radius tidak berubah; pusat tetap. Untuk P,Q pada lingkaran pusat O radius r>0, terdapat rotasi unik G_PQ (sebagai pemetaan akhir, sudut modulo 360) dengan P→Q. Jika P,Q,M radius sama, G_QM∘G_PQ=G_PM, karena komposisi rotasi pusat sama dan mengirim P→M; G_PP=I. r=0 tidak menjamin unik (semua rotasi pusat sama menetapkan O).
    
Translasi T_u∘T_v=T_{u+v}=T_v∘T_u. Untuk sembarang P,Q ada tepat satu translasi T_PQ, v=Q−P; T_QM∘T_PQ=T_PM karena (M−Q)+(Q−P)=M−P, T_PP=I. Dari sini T_BA∘T_AB=I dan T_CA∘T_BC=T_BA. 

Refleksi R_L dengan normal N, translasi T_v:
R_L(P+v)=R_L(P)+v−2(N·v)/(N·N)N.
T_v(R_L(P))=R_L(P)+v. Keduanya sama untuk semua P iff N·v=0, yaitu v paralel L, termasuk v=0. Ini menjawab keluarga sumber R8 hlm.375 soal 7. Untuk S_O(P)=−P, S_O∘T_v∘S_O(P)=−(−P+v)=P−v=T_{−v}(P), bukan T_v kecuali v=0. Untuk S_C, komposisi S_C∘T_v∘S_C tetap T_{−v} karena konstanta pusat batal.

Contoh komposisi rotasi dan refleksi: pada sumbu H(x,y)=(x,−y), V(x,y)=(−x,y), G(x,y)=(−y,x). H∘G(x,y)=(−y,−x), G∘H(x,y)=(y,x). V∘G(x,y)=(y,x), G∘V(x,y)=(−y,−x); H∘V=V∘H=G². H∘V∘G=G³, H∘V∘G²=I. Ini membantu praktik 12 urutan dan dua titik berbeda tanpa bergantung grafik.

## 6. Iterasi, orde, invers dan hukum eksponen

F^0=I, F^1=F, F^2=F∘F, F^n komposisi n kali untuk n natural. Hukum F^m∘F^n=F^{m+n} untuk m,n≥0 mengikuti penggabungan urutan n+m. Bukan perkalian nilai koordinat! Contoh T_v^3(P)=P+3v, bukan (P+v)^3. Jika G rotasi 90°, G^k=rotasi 90k°, urutan G,G²,G³,I berulang. Orde (order, Latin *ordo*, urutan) adalah bilangan bulat positif terkecil k dengan F^k=I jika ada. Refleksi garis/pusat nonidentity orde2. Rotasi 90° orde4, 60° orde6, 45° orde8, 30° orde12, 15° orde24. Untuk sudut θ/360 rasional a/b bentuk tereduksi, orde b; jika θ/360 irasional tidak ada orde hingga (kθ/360 integer bertentangan irasional). Translasi v≠0 tidak memiliki orde hingga sebab nv=0 tidak mungkin n positif. Identitas orde 1.

Invers F^{-1} dari F memenuhi F^{-1}∘F=F∘F^{-1}=I. Diperlukan dua sisi. Untuk pemetaan umum, proyeksi dan konstan tidak memiliki invers karena tidak injektif; jika inverse ada, F(P)=F(Q) ⇒ terapkan inverse memberi P=Q; setiap Y=F(F^{-1}(Y)) ⇒ surjektif. Sebaliknya jika F injektif dan surjektif, definisikan F^{-1}(Y) sebagai satu-satunya X dengan F(X)=Y; persamaan dua sisi langsung. Jika F isometri dan inverse ada, inverse juga isometri:

```math
d(F^{-1}(Y),F^{-1}(Z))=d(F(F^{-1}(Y)),F(F^{-1}(Z)))=d(Y,Z).
```

Bab ini belum memakai klaim bahwa semua isometri bidang inversibel tanpa bukti; bab berikut menunjukkan itu.

Uniqueness: jika U,V dua inverse F, U=U∘I=U∘(F∘V)=(U∘F)∘V=I∘V=V. Relasi Y=F(X) iff X=F^{-1}(Y). "Prapeta" bisa himpunan lebih dari satu input untuk fungsi umum; inverse image titik dari isometri invertibel tepat satu titik. 

Contoh inverse: R_L^{-1}=R_L, S_C^{-1}=S_C, G_{C,θ}^{-1}=G_{C,−θ}, T_v^{-1}=T_{−v}, T_AB^{-1}=T_BA. Untuk F,G invertibel,

```math
(F\circ G)^{-1}=G^{-1}\circ F^{-1}.
```

Cek kedua komposisi F∘G∘G^{-1}∘F^{-1}=I dan G^{-1}∘F^{-1}∘F∘G=I. Dengan 3 atau n fungsi, urutan semua dibalik. Khusus F=R1∘R2∘R3, F^{-1}=R3∘R2∘R1. 

Definisikan F^{−k}=(F^{-1})^k untuk k>0. Hukum F^m∘F^n=F^{m+n} untuk integer semua tanda: jika tanda sama, gabungkan iterasi F atau inverse; jika berbeda, setiap pasangan F∘F^{-1}=I menghapus satu iterasi dari masing-masing. Sisa adalah jumlah bertanda; jika m+n=0, I. Tidak memakai komutatif global; F dan inverse memang saling membatalkan kedua arah. Contoh G_90^{-5}=G_{−450}=G_270, T_{(2,−1)}^{-3} adalah T_{(−6,3)}. 

Bila F^n=I, maka F^{n−1} inverse (kedua sisi F^n), bahkan tanpa mengasumsikan sebelumnya inverse ada. Jika n=1, F=I dan inverse juga F^0 atau F (pangkat positif 1). Bila F^4=F^7=I, F^7∘(F^4)^{-1}=F³=I; F^4∘(F³)^{-1}=F=I. Secara umum jika F^a=F^b=I dan gcd(a,b)=1, algoritma Euclid mengurangi dua eksponen hingga 1, jadi F=I. Jika gcd d>1, hanya dapat simpulkan F^d=I, misal rotasi180° memenuhi F^4=F^6=I tetapi bukan identitas. 

Cancellation: jika F invertibel dan F∘G=F∘H, komposisikan F^{-1} di kiri untuk G=H. Demikian cancellation kanan untuk G∘F=H∘F. Untuk fungsi injektif, cancellation kiri juga langsung; fungsi surjektif cancellation kanan langsung. Tidak boleh mencoret fungsi tanpa kondisi tersebut.

Jika F,G isometri dan sama pada tiga titik noncollinear P,Q,M, **dengan F^{-1} tersedia**, maka F^{-1}∘G isometri yang menetapkan P,Q,M sehingga identitas; komposisikan F di kiri: F=G. Teorema ini berguna ketika menguji kesetaraan aksi pada vertex tiga dari polygon: cukup tiga noncollinear, bukan hanya satu atau dua titik. Untuk sembarang fungsi nonisometri, 3 sampel belum cukup.

Jika dua pasangan titik P,Q dan P',Q' mempunyai jarak sama, ada isometri yang mengirim keduanya secara berlabel. Translasi v=P'−P membawa P→P', Q→X. Karena d(P',X)=d(P,Q)=d(P',Q'), rotasi sekitar P' yang memindahkan X→Q' ada. Jika P=Q, maka P'=Q' dan translasi saja cukup. Komposisi adalah isometri. Banyak pilihan mungkin jika mengizinkan refleksi, aspek klasifikasi dibahas kemudian.

Uji T=T^{-1}: T_{v}=T_{−v} ⇒ v=−v ⇒ v=0, harus identitas. Untuk rotasi G_θ=G_{−θ} iff 2θ kelipatan 360 ⇒ θ kelipatan 180; contoh rotasi180 nonidentity.

## 7. Tabel komposisi dan permutasi poligon beraturan

Bagian ini menyiapkan aljabar simetri R1 hlm.158–162. Operasi dalam tabel bukan kali panjang. Entri baris A, kolom B berarti A∘B, yaitu B dikerjakan dahulu. Kita ingin menghitung semua isometri simetri suatu poligon beraturan, bukan mengira semua isometri bidang mempertahankan poligonnya.

Label vertex regular n-gon dengan i=0,1,…,n−1 berurutan CCW. Itulah notasi indeks (sumber memakai 1 sampai n; penomoran tidak mengubah komposisi). G=rotasi 360/n derajat, sehingga G(i)=i+1 mod n. S=refleksi pada garis melalui pusat dan vertex 0, sehingga S(i)=−i mod n. Untuk n ganjil, vertex 0 terletak di sumbu vertikal agar S=V. Untuk n genap, vertex 0 dapat terletak pada sumbu horizontal agar S=H. Maka

```math
G^n=I,\quad S^2=I,\quad SG^k(i)=-(i+k)\pmod n.
```

Coba S G S(i)=−(−i+1)=i−1, sehingga SGS=G^{-1}; argumen kesetaraan: kedua isometri sama pada setiap vertex, lebih dari tiga noncollinear. Akibat SG^k=G^{-k}S; inilah cara mengganti posisi refleksi tanpa menganggap komutatif (k=1: G dan S biasanya tidak komutatif).
    
Semua komposisi di tabel dapat disederhanakan ke G^k atau SG^k (k=0,…,n−1), karena dua S membatalkan, G powers ditambahkan, dan SGS=G^{-1}. Rumus baris×kolom:

```math
\begin{aligned}
G^aG^b&=G^{a+b},\\
G^a(SG^b)&=SG^{b-a},\\
(SG^a)G^b&=SG^{a+b},\\
(SG^a)(SG^b)&=G^{b-a}.
\end{aligned}
```

Semua eksponen direduksi modulo n. Contoh n=5: (SG^4)G^3=SG^7=SG²; G^4(SG²)=SG^{-2}=SG³. (SG³)(SG¹)=G^{−2}=G³. Invers setiap SG^k ialah dirinya, karena kuadrat I. Invers G^k=G^{n-k} untuk k bukan nol. Himpunan 2n aksi berbeda untuk n≥3 karena G^k menggeser urutan label dan SG^k membalik; jika keduanya sama untuk seluruh label, i+u=−i−v untuk semua i ⇒2≡0 mod n, mustahil n≥3. Setiap aksi simetri isometri poligon harus mengirim vertex ke vertex, tetangga vertex 0 ke salah satu dua tetangga vertex citra. Ini paling banyak 2n kemungkinan, dan yang terdaftar semuanya memenuhi, maka lengkap. Dalam argumen terakhir, isometri mempertahankan boundary dan jarak, dan vertex mesti dikenali sebagai titik dengan perubahan arah di boundary; dari tiga vertex yang berurutan/constraint tetangga, seluruh urutan ditentukan. Tidak mengklaim semua isometri bidang hanya 2n.

Untuk bujur sangkar pusat O, H refleksi horizontal, V vertikal. H,V commute dan HV=G² (rotasi180). Subgrup empat elemen:
    
| ∘ | I | H | V | HV |
|---|---|---|---|---|
| I | I | H | V | HV |
| H | H | I | HV | V |
| V | V | HV | I | H |
| HV | HV | V | H | I |

Untuk square dengan vertex 0 di +x, H=S dan V=SG². Jika vertex awal di diagonal kanan atas (1,1) dan urutan CCW, H(i)=−i−1 mod4, V(i)=1−i mod4; lalu H=[3,2,1,0], V=[1,0,3,2], HV=VH=[2,3,0,1]. G=[1,2,3,0] tetap. Perubahan label hanya mengganti representasi, bukan isometri.
Bagi n=4 ataupun n=6, V=G^{n/2}H=HG^{n/2}, sehingga tabel menggunakan V alih-alih H didapat dengan mengganti setiap SG^k menjadi VG^{k−n/2} dan sebaliknya. Khusus n=4, H G H=G³, HG=G³H. Untuk n=6, HG=G⁵H, G^6=I pertama. Untuk pentagon, G^5=I dan G^{-1}=G⁴. Tabel berikut lengkap dan verifikasi permutasi independen.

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

Tabel merupakan alat bukti: setiap baris dan kolom mengandung semua elemen sekali (cancellation dan inverse), baris/kolom identitas menyalin nama; tidak semua tabel simetris terhadap diagonal, karena SG≠GS. Istilah grup simetri/dihedral (Yunani di- dua, hedra sisi/dudukan dalam nomenklatur geometri) hanya label jembatan untuk kumpulan 2n dengan struktur tersebut; konvensi D_n atau D_{2n} bervariasi, maka tulis jumlah elemen dengan eksplisit. Teori grup sistematis disimpan untuk pembahasan permutasi.

## 8. Latihan bertingkat

1. A=(-6, -3), B=(4, -2). Norma A, B, A−B; uji jarak setelah refleksi origin.
2. A=(-5, -2), B=(3, -1). Norma A, B, A−B; uji jarak setelah refleksi origin.
3. A=(-4, -1), B=(2, 0). Norma A, B, A−B; uji jarak setelah refleksi origin.
4. A=(-3, 0), B=(1, 1). Norma A, B, A−B; uji jarak setelah refleksi origin.
5. A=(-2, 1), B=(0, 2). Norma A, B, A−B; uji jarak setelah refleksi origin.
6. A=(-1, 2), B=(-1, 3). Norma A, B, A−B; uji jarak setelah refleksi origin.
7. A=(0, -3), B=(-2, 4). Norma A, B, A−B; uji jarak setelah refleksi origin.
8. A=(1, -2), B=(-3, 5). Norma A, B, A−B; uji jarak setelah refleksi origin.
9. A=(2, -1), B=(-4, 6). Norma A, B, A−B; uji jarak setelah refleksi origin.
10. A=(3, 0), B=(4, 7). Norma A, B, A−B; uji jarak setelah refleksi origin.
11. A=(4, 1), B=(3, 8). Norma A, B, A−B; uji jarak setelah refleksi origin.
12. A=(5, 2), B=(2, 9). Norma A, B, A−B; uji jarak setelah refleksi origin.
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
73. Sederhanakan G_-730∘G_250 dan inverse-nya (pusat sama).
74. Sederhanakan G_-180∘G_180 dan inverse-nya (pusat sama).
75. Sederhanakan G_45∘G_-100 dan inverse-nya (pusat sama).
76. Sederhanakan G_92∘G_-92 dan inverse-nya (pusat sama).
77. Sederhanakan G_360∘G_5 dan inverse-nya (pusat sama).
78. Sederhanakan G_735∘G_-5 dan inverse-nya (pusat sama).
79. Sederhanakan G_610∘G_170 dan inverse-nya (pusat sama).
80. Sederhanakan G_-615∘G_375 dan inverse-nya (pusat sama).
81. Sederhanakan G_270∘G_180 dan inverse-nya (pusat sama).
82. Sederhanakan G_30∘G_-400 dan inverse-nya (pusat sama).
83. Sederhanakan G_780∘G_260 dan inverse-nya (pusat sama).
84. Sederhanakan G_1030∘G_210 dan inverse-nya (pusat sama).
85. P=(-4, 0), Q=(-2, 5), M=(0, 2). Cari single translation T_QM∘T_PQ dan inverse.
86. P=(-3, 1), Q=(-1, 4), M=(1, 1). Cari single translation T_QM∘T_PQ dan inverse.
87. P=(-2, 2), Q=(0, 3), M=(2, 0). Cari single translation T_QM∘T_PQ dan inverse.
88. P=(-1, 0), Q=(1, 2), M=(3, -1). Cari single translation T_QM∘T_PQ dan inverse.
89. P=(0, 1), Q=(-2, 1), M=(4, -2). Cari single translation T_QM∘T_PQ dan inverse.
90. P=(1, 2), Q=(-1, 0), M=(0, -3). Cari single translation T_QM∘T_PQ dan inverse.
91. P=(2, 0), Q=(0, -1), M=(1, -4). Cari single translation T_QM∘T_PQ dan inverse.
92. P=(3, 1), Q=(1, -2), M=(2, 2). Cari single translation T_QM∘T_PQ dan inverse.
93. P=(4, 2), Q=(-2, -3), M=(3, 1). Cari single translation T_QM∘T_PQ dan inverse.
94. P=(5, 0), Q=(-1, -4), M=(4, 0). Cari single translation T_QM∘T_PQ dan inverse.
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
105. Orde rotasi 15°, dan inverse sebagai pangkat positif?
106. Orde rotasi 20°, dan inverse sebagai pangkat positif?
107. Orde rotasi 24°, dan inverse sebagai pangkat positif?
108. Orde rotasi 72°, dan inverse sebagai pangkat positif?
109. Orde rotasi 120°, dan inverse sebagai pangkat positif?
110. Orde rotasi 150°, dan inverse sebagai pangkat positif?
111. Orde rotasi 210°, dan inverse sebagai pangkat positif?
112. Orde rotasi 270°, dan inverse sebagai pangkat positif?
113. Orde rotasi 225°, dan inverse sebagai pangkat positif?
114. Orde rotasi 300°, dan inverse sebagai pangkat positif?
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
125. Pada n=3, sederhanakan G^1(SG^0) dan sebut inverse.
126. Pada n=4, sederhanakan G^2(SG^2) dan sebut inverse.
127. Pada n=5, sederhanakan G^3(SG^4) dan sebut inverse.
128. Pada n=6, sederhanakan G^4(SG^0) dan sebut inverse.
129. Pada n=3, sederhanakan G^2(SG^2) dan sebut inverse.
130. Pada n=4, sederhanakan G^2(SG^2) dan sebut inverse.
131. Pada n=5, sederhanakan G^2(SG^2) dan sebut inverse.
132. Pada n=6, sederhanakan G^2(SG^2) dan sebut inverse.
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
143. Citra triangle ordinat −3,5,2 oleh proyeksi y-axis?
144. Dilatasi r≥0 mana isometri?
145. Buktikan |A|=|−A| dengan koordinat.
146. Pembuktian rotasi sebagai isometri tanpa SAS?
147. Jelaskan citra ruas sama bukan hanya contained.
148. Buktikan citra garis penuh dari ruas dan dua sinar.
149. Buktikan sudut siku-siku terpelihara.
150. Mengapa paralel berbeda tetap paralel?
151. Apa yang dibutuhkan untuk membuktikan cakram image = cakram?
152. P,Q dua titik tetap, M di luar ruas melalui Q. Bukti M tetap.
153. Apa semua titik mungkin bagi F(M) bila hanya Q tetap?
154. Buktikan tiga titik noncollinear tetap memaksa identitas.
155. Dalam R³, apakah 3 titik noncollinear tetap membuat seluruh mapping identity?
156. Dua ruas PQ dan MN saling membagi di O, apa d(P,M) vs d(Q,N)?
157. Jika L mediatriks PP' dan QQ', apa d(P,Q) vs d(P',Q')?
158. Dua triangle radial dari O dengan panjang pasangan dan sudut sama: isometri apa membuktikan jarak ujung?
159. Beri counterexample komutatif umum isometri.
160. Bukti asosiatif komposisi fungsi.
161. Kapan T_v commute dengan R_L?
162. Bukti dua refleksi melalui perpendicular lines sama dengan S_O.
163. Komposisi G_QM∘G_PQ dengan P,Q,M pada lingkaran radius positif?
164. G_QM unik jika Q=M=pusat?
165. Jika T=T^{-1}, apakah T identitas?
166. Jika G=G^{-1}, apakah G identitas?
167. F^5=I, F^8=I. Buktikan F=I.
168. F^9=I. Tulis inverse sebagai pangkat.
169. Beri inverse dari F=R1∘R2∘R3.
170. Bukti cancellation jika F invertibel.
171. Buktikan F=G jika F inverse tersedia dan sama pada 3 titik noncollinear.
172. Proyeksi P_x(x,y)=(x,0) memiliki inverse?
173. Satu mapping yang menunjukkan F∘G=I tetapi G∘F≠I di domain nonfinite?
174. P=(1,2),Q=(4,2),P'=(−1,3),Q'=(−1,6). Bentuk isometri pasangan.
175. Buat pola lattice: T kanan 2,U atas3; posisi T³U², T²U^{-1} dari (0,0).
176. Pada square dengan vertex 0 diagonal kanan atas, daftar H,V,HV,VH.
177. Mengapa tabel komposisi square H,V,HG² dst bukan tabel angka?
178. Pada n=4, H G H =? HG=G^kH untuk k positif minimum?
179. Pada n=6, HG=G^kH, orde G?
180. Pada n=5, orde G72 dan inverse?
181. Tuliskan sendiri seluruh tabel 2n elemen n=3 tanpa melihat §7.
182. Tuliskan seluruh tabel n=4 memakai S, lalu pakai V.
183. Tuliskan seluruh tabel n=5 dan n=6, beserta permutasi V untuk hexagon.
184. Buktikan semua SG^k punya orde2, untuk n≥3.
185. Sebut inverse dari T_v∘G∘H.
186. Apa beda involusi dan inverse?
187. Jika F^4=F^6=I, apakah F identitas?
188. Injektif pada domain tak hingga apakah otomatis surjektif?
189. Gambar L-shape berverteks (1,1),(4,1),(4,2),(2,2),(2,5),(1,5), lakukan V, S_O∘H, H∘S_O, V². Beri semua vertex citra.
190. Dari P=(1,1), T kanan2,U atas3; plot salinan motif pada T^k,U^k (k=1..4), T∘U,T²∘U,T³∘U,T∘U²,T∘U³,T²∘U².
191. Untuk ruas [P,Q] dengan P=(1,−2),Q=(4,3) hitung citra setelah refleksi pusat C=(2,1), refleksi y, rotasi90, rotasi180, dan translasi (3,−1).
192. Lingkaran pusat (−2,3),r=5: refleksi pusat, refleksi x=8, rotasi origin 90,180,270, translasi (4,−2).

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
13. P'=(-3, -2), Q'=(3, 1), midpoint=(0,-0.5), panjang √45.
14. P'=(-3, 0), Q'=(3, 1), midpoint=(0,0.5), panjang √37.
15. P'=(-3, 2), Q'=(3, 1), midpoint=(0,1.5), panjang √37.
16. P'=(-3, 1), Q'=(3, -2), midpoint=(0,-0.5), panjang √45.
17. P'=(-3, 3), Q'=(3, 2), midpoint=(0,2.5), panjang √37.
18. P'=(-3, 5), Q'=(-2, 2), midpoint=(-2.5,3.5), panjang √10.
19. P'=(3, 4), Q'=(4, -1), midpoint=(3.5,1.5), panjang √26.
20. P'=(3, -1), Q'=(4, -1), midpoint=(3.5,-1), panjang √1.
21. P'=(3, 1), Q'=(4, 3), midpoint=(3.5,2), panjang √5.
22. P'=(3, 0), Q'=(4, 0), midpoint=(3.5,0), panjang √1.
23. P'=(3, 2), Q'=(-1, 0), midpoint=(1,1), panjang √20.
24. P'=(3, 4), Q'=(-1, 0), midpoint=(1,2), panjang √32.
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
73. G_240; inverse G_120.
74. G_0; inverse G_0.
75. G_305; inverse G_55.
76. G_0; inverse G_0.
77. G_5; inverse G_355.
78. G_10; inverse G_350.
79. G_60; inverse G_300.
80. G_120; inverse G_240.
81. G_90; inverse G_270.
82. G_350; inverse G_10.
83. G_320; inverse G_40.
84. G_160; inverse G_200.
85. T_PM, v=(4, 2); inverse T_MP, v=(-4, -2).
86. T_PM, v=(4, 0); inverse T_MP, v=(-4, 0).
87. T_PM, v=(4, -2); inverse T_MP, v=(-4, 2).
88. T_PM, v=(4, -1); inverse T_MP, v=(-4, 1).
89. T_PM, v=(4, -3); inverse T_MP, v=(-4, 3).
90. T_PM, v=(-1, -5); inverse T_MP, v=(1, 5).
91. T_PM, v=(-1, -4); inverse T_MP, v=(1, 4).
92. T_PM, v=(-1, 1); inverse T_MP, v=(1, -1).
93. T_PM, v=(-1, -1); inverse T_MP, v=(1, 1).
94. T_PM, v=(-1, 0); inverse T_MP, v=(1, 0).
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
125. SG^2; [1, 0, 2]; inverse sendiri.
126. SG^0; [0, 3, 2, 1]; inverse sendiri.
127. SG^1; [4, 3, 2, 1, 0]; inverse sendiri.
128. SG^2; [4, 3, 2, 1, 0, 5]; inverse sendiri.
129. SG^0; [0, 2, 1]; inverse sendiri.
130. SG^0; [0, 3, 2, 1]; inverse sendiri.
131. SG^0; [0, 4, 3, 2, 1]; inverse sendiri.
132. SG^0; [0, 5, 4, 3, 2, 1]; inverse sendiri.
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
145. Kuadrat tiap tanda negatif sama, akar principal nonnegative.
146. Gunakan representasi cos,sin unit circle; kuadrat norma citra ekspansi membatalkan suku campuran karena c²+s²=1.
147. Gunakan SEG untuk inklusi; pilih Y pada ruas citra, ambil M pada ruas asal jarak sama dari ujung P; keunikan titik dengan jarak itu memberi F(M)=Y.
148. Citra ruas serta dua sinar sesuai posisi lewat SEG, keunikan pada jarak dari vertex memberi cakupan penuh.
149. Tiga jarak terpelihara, converse Pythagoras pada triangle citra.
150. Jika citra berpotongan, ada P,Q dengan citra sama; injektif memberi titik potong asli, kontradiksi.
151. Jarak memberi inklusi; inverse atau surjektivitas untuk tiap titik target.
152. Q terletak antara P dan F(M) karena SEG; jaraknya dari P sama dan arah sama ⇒ M'=M.
153. Lingkaran pusat Q radius d(Q,M); rotasi pusat Q mencapai setiap titik, kasus r=0 hanya Q.
154. Garis dua pasangan tetap pointwise; untuk X pilih garis melalui X memotong kedua garis pada titik berbeda; kedua titik tetap ⇒ X tetap.
155. Tidak, refleksi terhadap bidang tiga titik mempertahankan mereka; 4 noncoplanar cukup.
156. Sama, refleksi pusat O menukar masing-masing pasangan.
157. Sama, refleksi L membawa pasangan ke citra.
158. Rotasi menyelaraskan ray pertama, jika posisi ray kedua berlawanan orientasi tambahkan refleksi pada ray pertama; radius sama.
159. H∘G(1,2)=(−2,−1), G∘H(1,2)=(2,1), sehingga beda.
160. Kedua sides pada P sama-sama F(G(H(P))).
161. iff v paralel L atau nol, karena N·v=0 iff komponen normal tidak berubah refleksi.
162. Koordinat sumbu keduanya membalik tanda x dan y, hasil (−x,−y).
163. G_PM; komposisi pusat sama, mengirim P→M dan rotasi demikian unik.
164. Tidak semua rotasi pusat sama menetapkan pusat.
165. Ya, v=−v ⇒ v=0.
166. Tidak selalu; θ modulo 360 =0 atau180.
167. F³=I, F²=I, F=I via selisih eksponen; inverse tersedia dari F^5.
168. F^8.
169. R3∘R2∘R1, setiap Ri inverse dirinya.
170. F∘G=F∘H; kalikan komposisi F^{-1} kiri.
171. F^{-1}∘G menetapkan tiga titik, maka I.
172. Tidak, (2,1),(2,8) kedua (2,0), inverse tidak dapat memberi dua input.
173. Pada N={0,1,...}, G(n)=n+1, F(n)=max(n−1,0). F∘G=I, G∘F(0)=1≠0.
174. Translasi (−2,1) memberi P' dan X=(2,3); rotasi90° tentang P' mengirim X ke Q'.
175. (6,6),(4,−3); komutatif translasi.
176. [3,2,1,0], [1,0,3,2], [2,3,0,1], [2,3,0,1].
177. Entri adalah fungsi, aturan komposisi; kesamaan fungsi diuji dari tindakan, bukan perkalian nilai.
178. G³; k=3.
179. k=5, orde6.
180. 5, inverse G⁴.
181. Gunakan empat formula komposisi dan modulo3; hasil persis tabel §7.
182. Empat formula modulo4; V=SG²; bandingkan tabel kedua §7.
183. Empat formula modulo5 dan6; V=SG³ pada hexagon, lihat jawaban tabel lengkap §7.
184. (SG^k)(SG^k)=G^{k−k}=I dan SG^k bukan identity karena membalik urutan label.
185. H∘G^{-1}∘T_{−v}.
186. Involusi adalah fungsi yang inverse-nya dirinya sendiri; inverse umum bisa berbeda.
187. Tidak; gcd=2 hanya memberi F²=I. Refleksi nonidentity contoh.
188. Tidak, G:N→N, n↦n+1 tidak mencapai 0.
189. V: (−1,1),(−4,1),(−4,2),(−2,2),(−2,5),(−1,5). S_O∘H=V, H∘S_O=V memberi daftar yang sama; V² kembali original.
190. T^k(P)=(1+2k,1), U^k(P)=(1,1+3k); campuran berturut (3,4),(5,4),(7,4),(3,7),(3,10),(5,7), geser seluruh motif sesuai v.
191. Endpoint berturut: (3,4),(0,−1); (−1,−2),(−4,3); (2,1),(−3,4); (−1,2),(−4,−3); (4,−3),(7,2). Setiap citra ruas antara pasangan tersebut.
192. Pusat berturut (−2,3),(18,3),(−3,−2),(2,−3),(3,2),(2,1), radius5 semua.

## 10. Evaluasi mandiri

Target 20/25, khusus bukti harus memberi alasan serta domain dan kasus batas.

1. Norma (−5,12), jarak dari (−5,12) ke origin?
2. Apakah F(x,y)=(x,2y) isometri?
3. Proyeksi y-axis dari (4,−2),(−7,−2) sama? Apakah dua input sama?
4. Bukti F isometri injektif.
5. Bukti F([P,Q])=[FP,FQ] dengan dua inklusi.
6. Jika F(P)=P,F(Q)=Q, apakah F(M)=M untuk M di perpanjangan garis PQ?
7. Jika F menetapkan semua titik satu garis, apakah F=I?
8. Di R³, berapa titik noncoplanar tetap cukup?
9. G∘H dan H∘G di (2,−1) (G rotasi90,H refleksi x-axis).
10. Apakah F∘G selalu G∘F? Apakah komposisi asosiatif?
11. Sederhanakan G_−135∘G_765 dan inverse.
12. T_v dengan v=(2,−3), T_v^−4(P) untuk P=(1,2).
13. Jika G=rotasi 40°, berapa orde?
14. Inverse F∘G∘H?
15. Jika F^6=I, inverse F apa?
16. Jika F^6=F^9=I, apakah F=I?
17. Bukti inverse unik.
18. R_L dan T_v commute jika L:y=2, v=(4,0)?
19. R_L dan T_v commute jika L:y=2, v=(4,1)?
20. Untuk n=5, (SG³)(SG¹)=?
21. Untuk n=6, G⁴(SG²)=?
22. Permutasi SG² pada n=4.
23. Apa invers SG⁴ di n=5, buktikan?
24. Lingkaran pusat (0,2),r=4, citra rotasi180 origin kemudian translasi (1,3).
25. Bukti F=G dari agreement pada tiga titik noncollinear jika F invertibel.

## 11. Pembahasan evaluasi dan audit

1. 13, sama 13.
2. Tidak; (0,0),(0,1) jarak1 menjadi2.
3. Ya citra (0,−2), tidak inputnya.
4. d(FP,FQ)=0 ⇒ d(P,Q)=0 ⇒P=Q.
5. SEG memberi inklusi; pilih titik target dengan jarak dari FP r, pilih titik asal unik jarak r dari P, citranya unik target.
6. Ya, SEG dan jarak yang sama menentukan arah luar serta posisi unik.
7. Belum tentu, refleksi garis tersebut counterexample.
8. Empat; 4 titik tidak coplanar menentukan seluruh ruang dengan tiga beda vektor basis.
9. H lalu G: (−1,2). G lalu H: (1,−2).
10. Tidak selalu komutatif, ya asosiatif bila domain cocok.
11. G_270; inverse G_90.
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
25. F^{-1}∘G menetapkan tiga titik ⇒ identity ⇒G=F.

**Audit:** R8 §§12.1–12.3 dan R1 §§6.2–6.4 seluruh keluarga definisi, inklusi, fixed points, 3D, norma, lingkaran/cakram, komposisi, urutan, iterasi, inverse, cancellation, orde, permutasi/tabel simetri n=3,4,5,6, dan hubungan refleksi–translasi telah dicakup. Sifat surjektif isometri bidang secara umum belum digunakan tanpa syarat; bab berikut membuktikannya lewat klasifikasi global. Semua soal latihan menggunakan ekspresi atau konfigurasi baru. Tabel lengkap diuji melalui komposisi permutasi independen.
