# Bab 10.2 B — Karakterisasi isometri dan fondasi deduktif kongruensi

**Sumber:** R8 Bab 12 §§4–6 hlm. 377–389 (hingga indeks); R1 Bab 6 §§5–6 hlm. 163–172 (hingga Bab 7). R8 membangun klasifikasi semua isometri sebagai paling banyak tiga refleksi; R1 memberikan dekomposisi translasi, rotasi, refleksi dan hubungan kongruensi. Bab ini menyatukan kedua pembuktian, menyelesaikan semua 55 seksi R8, bukan semua Basic Math.

## 1. Apa yang harus dibuktikan, dan apa yang belum boleh diasumsikan?

| Istilah | Etimologi | Arti |
|---|---|---|
| Karakterisasi | Yunani *charaktēr*, tanda/ciri. | Syarat yang ekuivalen dengan properti, bukan hanya kumpulan contoh. |
| Klasifikasi | Latin *classis*, golongan. | Mengelompokkan semua objek berdasarkan ciri yang dibuktikan. |
| Dekomposisi | Latin *de-* dan *componere*, mengurai yang tersusun. | Menulis objek sebagai hasil operasi pada bagian sederhana. |
| Kongruensi | Latin *congruere*, bersesuaian/bertemu. | Dua himpunan yang satu merupakan citra lainnya oleh suatu isometri. |
| Ekuivalensi | Latin *aequus* (sama), *valere* (bernilai). | Relasi refleksif, simetris, transitif. |
| Refleksi geser (*glide reflection*) | Inggris *glide*, meluncur. | Refleksi terhadap garis diikuti translasi sejajar garis tersebut. |
| Orientasi | Latin *oriens*, arah timur/asal. | Pilihan urutan arah positif dalam bidang; refleksi membalikkannya, rotasi dan translasi mempertahankannya. |

Kita sudah mendefinisikan F isometri iff setiap jarak d(F(P),F(Q))=d(P,Q). Kita tahu refleksi, rotasi, translasi adalah isometri dan memiliki inverse; komposisi juga isometri. Kita belum boleh menggunakan F^{-1} tanpa membuktikan tersedia bagi F sembarang. Tujuan pertama bab ini: membuktikan semua pemetaan bidang yang mempertahankan jarak **otomatis** dapat dibentuk dari refleksi/rotasi/translasi. Dari bentuk itu, inverse langsung tersedia; bukan dugaan dari injektivitas saja.

Bahan yang sah: Bab 7.1 mediatriks iff equidistant, Bab 9.2 norma dan proyeksi, Bab 10.1 transformasi, Bab 10.2 A SEG dan fixed points. Tidak memakai teorema kongruensi SSS/SAS/ASA sebagai postulat untuk membuktikan kembali dirinya; jika sebelumnya digunakan dalam cabang pedagogis tertentu, bagi bukti alternatif kini gunakan jarak koordinat dan isometri dasar yang dibuktikan tanpa kriteria tersebut, dengan asumsi Euclidean yang telah disebutkan.

**Kunci metode:** kita akan membuat komposisi yang makin banyak titiknya tetap. Untuk mencapai identity di bidang, perlu **tiga titik noncollinear**, bukan sembarang tiga titik. R8 hlm.386 mempunyai kalimat pengantar yang terlalu luas jika dibaca literal ("tiga atau lebih" tanpa mengulangi noncollinear); teoremanya sendiri menyebut syarat itu. Refleksi pada sebuah garis tetap memiliki tak hingga titik pada garis tersebut tetapi bukan identity. Kata "satu/two fixed points" pada konstruksi berarti sedikitnya satu/dua titik yang dibutuhkan, bukan tepat sejumlah itu. Ini penting karena fixed set bisa berupa seluruh garis.

## 2. Lemma fixed-point dan prosedur paling banyak tiga refleksi

**Lemma 1.** Dua titik berbeda P,Q tetap oleh isometri F ⇒ setiap titik garis L_PQ tetap. Bukti lengkap telah dikembangkan di 10.2 A §4. Pada ruas, jarak ke kedua ujung dan SEG menempatkan X' pada ruas, dengan jarak dari P yang menentukan tunggal. Di luar lewat Q, SEG memberi Q di antara P dan X', dan jarak P ke X' sama seperti P ke X; ray yang unik menghasilkan X'=X. Di luar lewat P, tukar nama. Kasus X=P/Q langsung.

**Lemma 2.** Tiga titik noncollinear tetap ⇒ F=I. Bukti geometris: garis PQ dan PM tetap seluruhnya oleh Lemma 1. Untuk X di luar kedua garis, pilih garis melalui X yang tidak sejajar keduanya dan tidak melalui P. Hanya berhingga arah dilarang; garis melalui X tak hingga arah, maka pilihan ada. Garis ini berpotongan masing-masing di Y,Z berbeda (jika sama tentu P). Kedua tetap ⇒ seluruh YZ tetap ⇒ X tetap. X pada salah satu garis sudah tetap. Karena X sembarang, F=I. Ini menggunakan pasangan garis yang konsisten; indeks garis dalam penjelasan R8 hlm.386–387 berubah antara QM dan PM, keduanya dapat dipakai asal titik perpotongan bersama dihindari.

**Lemma 3.** Jika F tidak identity dan belum diketahui titik tetap, pilih P dengan P'=F(P)≠P. L1 mediatriks PP'. Refleksi R1=R_L1 memetakan P'→P. Maka H1=R1∘F isometri dan H1(P)=P. Sudah diperoleh satu titik tetap. Jika F sudah memiliki fixed point lebih banyak, boleh memulai dari situ dan menghemat langkah.

**Lemma 4.** Isometri H dengan titik tetap P, pilih Q≠P. Jika H(Q)=Q, dua titik tetap tersedia. Jika Q'=H(Q)≠Q, karena H(P)=P, d(P,Q')=d(P,Q). Maka mediatriks L2 dari QQ' melalui P (teorema ekuadistan). Refleksi R2 terhadap L2 menetapkan P dan membawa Q'→Q. Jadi H2=R2∘H menetapkan P dan Q. Langkah kedua tidak merusak yang pertama.

**Lemma 5.** Isometri H yang menetapkan dua titik berbeda P,Q adalah identity atau refleksi pada L_PQ. Bukti: semua titik L_PQ tetap oleh Lemma 1. Bila H≠I, ada X bukan titik tetap, pasti di luar L_PQ. X'=H(X) berbeda X. P dan Q masing-masing berjarak sama ke X dan X', jadi keduanya berada pada mediatriks XX'; karena dua titik berbeda menentukan garis, mediatriks itu tepat L_PQ. R3=R_LPQ memetakan X'→X serta menetapkan P,Q. Komposisi R3∘H menetapkan tiga titik noncollinear P,Q,X sehingga identity oleh Lemma 2. Kalikan komposisi R3 dari kiri: R3∘R3∘H=R3, maka H=R3. Inverse H tidak diperlukan dalam bukti.

Alternatif R1 §6.5: pilih M di mediatriks PQ, di luar garis PQ. Bila H(M)=M, identity. Bila tidak, H(M)=M' di mediatriks karena P,Q tetap; midpoint O dari PQ tetap. d(O,M)=d(O,M') ⇒ M' titik di sisi lawan pada mediatriks dengan jarak sama; refleksi L_PQ. Lalu R∘H menetapkan tiga titik, sehingga H=R. Kedua bukti ekuivalen, yang pertama memakai titik bukan tetap sembarang, kedua memilih konstruksi khusus.

![Penaikan titik tetap melalui refleksi](assets/isometry-three-reflections.svg)

**Teorema klasifikasi refleksi.** F isometri bidang ⇒ F=I atau F=R1∘…∘Rk dengan k≤3, setiap Ri refleksi melalui garis. Bukti:
- Bila F=I, k=0 selesai.
- Bila F≠I tanpa fixed point yang dipilih, bentuk H1=R1∘F seperti Lemma3; H1 punya P tetap. Jika H1=I, F=R1.
- Jika H1 bukan identity, gunakan Lemma4. Jika sudah ada Q tetap, jangan menambahkan refleksi tak perlu; jika belum, bentuk H2=R2∘H1. Kini dua titik tetap. Jika H2=I, F=R1∘R2 (perhatikan urutan invers, R2 dikerjakan sebelum R1 dalam rekonstruksi).
- Jika H2≠I, Lemma5 memberi H2=R3. Maka R2∘R1∘F=R3 dan komposisikan R1∘R2 dari kiri: F=R1∘R2∘R3. Jika langkah sebelumnya tidak memerlukan refleksi, hilangkan faktor itu. Semua faktor yang dipakai refleksi dengan inverse dirinya sendiri.

Batas "at most three" bukan janji minimal untuk semua F. Identity dapat ditulis R∘R tetapi bentuk kosong lebih hemat. Translasi nonzero memerlukan minimal dua refleksi karena satu refleksi memiliki fixed line. Rotasi nonidentity dapat dibuat dua refleksi; refleksi geser nonzero tidak punya fixed point dan membalik orientasi sehingga memerlukan tiga. Klasifikasi orientasi akan dijelaskan §4.

**Akibat: setiap isometri bidang memiliki inverse** dengan urutan dibalik: jika F=R1∘R2∘R3 maka F^{-1}=R3∘R2∘R1, untuk k<3 analog. Jadi surjektif, karena setiap Y=F(F^{-1}(Y)). Ini menyelesaikan celah pada Bab 10.2 A. Kini tanpa syarat tambahan, seluruh isometri memenuhi citra circle/disc tepat circle/disc, dan jika dua isometri sama pada tiga titik noncollinear, mereka sama (inv F tersedia). Jika F(P)=P maka F^{-1}(P)=F^{-1}(F(P))=P. Kebalikannya terapkan F. Fixed sets F dan inverse sama.

## 3. Klasifikasi alternatif: translasi, rotasi, refleksi

R1 membangun alternatif berikut, dan soal akhir R8 juga memintanya. 

Jika F menetapkan O, pilih P≠O. Karena d(O,F(P))=d(O,P), ada rotasi G pusat O yang membawa P→F(P). Jika F(P)=P, gunakan G=I. Maka H=G^{-1}∘F menetapkan O,P, sehingga menurut Lemma5 H=I atau R_L_OP. Jadi F=G atau F=G∘R. Ini membuktikan kasus fixed point setidaknya satu, tanpa asumsi F inversibel.

Jika F tidak diketahui mempunyai fixed point, pilih O sembarang, O'=F(O); translasi T_v dengan v=O'−O membawa O→O'. H=T_v^{-1}∘F menetapkan O, sebab T_v^{-1}(F(O))=O. H=G atau G∘R menurut kasus pertama. Maka

```math
F=T_v\circ G \quad\text{atau}\quad F=T_v\circ G\circ R.
```

Jika G atau T_v identity, bentuk lebih singkat; refleksi murni adalah kasus G=I,T=I, rotasi murni kasus T=I, translation murni G=I, identity keduanya I. Bentuk R1 §6.5 (T, G, T∘G, T∘G∘R) tidak mengklaim semua parameterisasi unik atau bahwa T∘G selalu tidak punya fixed point; parameter dapat redundan. Pilih O=origin untuk koordinat.

Aplikasi numeric: F(x,y)=(−y+4,x−2) dari formula sudah jelas T_{(4,−2)}∘G_{90}. Jika ingin fixed point, selesaikan x=−y+4,y=x−2 ⇒ x=3,y=1. Jadi F adalah rotasi 90° tentang (3,1), karena substitusi pusat C memberi F(P)=C+G_{90}(P−C). Meskipun ditulis translasi sesudah rotasi, hasilnya bukan translasi murni. Contoh F(x,y)=(x+3,−y+4)=T_{(3,4)}∘R_x. Fixed equations x=x+3 tidak mungkin; komponen normal (+4) menggeser sumbu refleksi ke y=2, komponen sejajar (+3) memberi glide. Jadi F=T_{(3,0)}∘R_{y=2}. Ini bukan rotasi ataupun refleksi tunggal.

## 4. Dua refleksi, rotasi, translasi dan glide reflection

Ini pendalaman dari teorema klasifikasi. Dua garis L,K berpotongan di C. Definisikan sudut berarah α dari L ke K, modulo180° (garis tak berorientasi memiliki dua arah opposite). Dalam koordinat polar relatif C, arah θ dipantulkan ke 2ℓ−θ oleh refleksi pada garis bersudut ℓ, lalu pada K bersudut k menjadi 2k−(2ℓ−θ)=θ+2(k−ℓ). Radius tetap. Jadi

```math
R_K\circ R_L=G_{C,2\alpha}.
```

Urutan terbalik menghasilkan −2α. Untuk L=K, α=0 ⇒identity. Untuk perpendicular, 2α=180 mod360, refleksi pusat. Ini bukti dari definisi sudut arah, tidak bergantung gambar. 

Jika L,K paralel, gunakan koordinat dengan normal unit N dan L:N·X=a, K:N·X=b. Refleksi R_L(X)=X−2(N·X−a)N. Komposisi:
N·R_L(X)=2a−N·X, 

```math
R_K(R_L(X))=X+2(b-a)N.
```

Translasi dua kali jarak signed antara garis, perpendicular. Contoh y=1 kemudian y=4 memberi T_{(0,6)}, urutan terbalik T_{(0,−6)}. Translasi setiap v bisa ditulis dua refleksi paralel dengan normal searah v dan selisih |v|/2 (v=0 ambil garis sama). Rotasi θ bisa ditulis dua refleksi garis berpotongan di pusat dengan sudut θ/2.

![Komposisi refleksi paralel dan berpotongan](assets/reflection-products.svg)

Setiap isometri bidang adalah affine: F(X)=QX+v dengan Q matriks orthogonal 2×2 (pengantar representasi, teori matriks nanti). Penjelasan tanpa asumsi besar: dari bentuk T_v∘G∘R, G merupakan operasi linear tentang origin, R melalui garis lewat origin dalam klasifikasi yang memakai O=origin; T_v menambahkan v. Setiap G,R linear dalam dua komponen dan menjaga dot product/norma, sehingga Q^T Q=I. Determinannya ±1 karena det(Q^TQ)=(det Q)²=1 (identitas determinan 2×2 dapat diuji ekspansi). Rotasi det+1, refleksi garis det−1; translasi tidak mengubah bagian linear, det+1. Komposisi mengalikan det, sehingga parity jumlah refleksi mendeteksi orientasi; identitas det+1. Ini jembatan ke aljabar linear, bukan klaim semua affine map isometri.

Klasifikasi lebih tajam:
- det+1: Q rotasi. Jika Q=I, F=T_v (termasuk I). Jika Q≠I, satu fixed point C memenuhi (I−Q)C=v, karena det(I−Q)=2−2cosθ>0 untuk θ tidak kelipatan360. Jadi F rotasi about C.
- det−1: Q refleksi garis melalui origin (rotasi G∘R melalui origin hasil refleksi melalui garis berarah setengah sudut sintetis; pada sudut polar θ↦2ℓ−θ+φ =2(ℓ+φ/2)−θ). Pecah v=v_parallel+v_perp terhadap garis L. Refleksi pada garis L yang dipindah v_perp/2 adalah R'=T_{v_perp}∘R_L; lalu F=T_{v_parallel}∘R'. Jika v_parallel=0, F refleksi murni pada garis baru. Jika nonzero, F glide reflection (komponen sejajar tidak bisa dibatalkan oleh refleksi). 
- Glide mempunyai no fixed point; jika X=F(X), proyeksi sepanjang L harus bertambah v_parallel padahal tetap, kontradiksi. Ia membalik orientasi, sehingga tidak mungkin dua refleksi (dua membalik memberi mempertahankan) atau satu refleksi (punya fixed line). Oleh batas≤3, tepat tiga dibutuhkan. 
- Fixed set lengkap: identity semua, translation nonzero kosong, rotation nonidentity satu center, reflection satu line, glide kosong. Tidak ada kasus “tepat dua” fixed point dalam bidang. Klaim ini adalah karakterisasi global, tidak sekadar daftar contoh.

Contoh F(x,y)=(x−5,−y+8), glide sumbu y=4 dan translasi sejajar (−5,0). Bentuk tiga refleksi: R_{x=−2.5}∘R_{x=0}∘R_{y=4}, karena dua garis vertikal menghasilkan T_{(−5,0)}. Urutan kanan dulu. F^{-1}(x,y)=(x+5,−y+8). Cek komposisi kedua arah identity. F²=T_{(−10,0)}, sebab refleksi y-axis tidak digunakan, sumbu horizontal y=4 commute translasi horizontal. Periksa secara formula (x−5,−y+8) diterapkan dua kali ⇒(x−10,y).

## 5. Kongruensi sebagai relasi ekuivalensi

Definisi: U≅V iff ada isometri bidang F sehingga F(U)=V. U,V set titik, boleh boundary, region atau lainnya. Kesetaraan himpunan citra berarti setiap u∈U dipetakan ke v∈V dan semua v∈V tercapai dari U. Tidak harus identik lokasi; dua disk sama radius dengan pusat berbeda kongruen. Contoh dua rectangle 3×5 dan 3×6 tidak kongruen karena maksimum jaraknya (diagonal) √34 vs√45. Kesamaan area saja tidak cukup: rectangle 1×12 dan 3×4 luas12 tetapi diagonal √145 vs5; bukan kongruen. Untuk setiap isometri F, himpunan S≅F(S). Karena itu boleh "menggeser" satu figur lalu mengatakan cukup memeriksa pasangan baru; prinsip ini bukan asumsi bentuk yang sama tanpa alasan.

Bukti refleksif: I(U)=U. Simetris: jika F(U)=V, inverse yang telah dibuktikan memberi F^{-1}(V)=U. Transitif: F(U)=V dan G(V)=W ⇒ (G∘F)(U)=W; komposisi isometri. Jadi kongruensi equivalence relation. Bukan kesamaan literal U=V; jika U=V memang kongruen lewat I.

Segmen: [P,Q] dan [M,N] sama panjang. Translasi T dengan M→P membawa N ke N' dengan d(P,N')=d(M,N)=d(P,Q). Jika panjang positif, rotasi G pusat P membawa N'→Q. Komposisi G∘T membawa seluruh segmen tepat [P,Q] melalui pelestarian ruas. Jika panjang0 masing-masing singleton, translasi cukup. Pilihan correspondence boleh endpoint terbalik, untuk kongruensi sebagai himpunan satu isometri cukup. Dua segmen kongruen ⇒ panjang sama (jarak diameter maksimum ujung), syarat lengkap.

Lingkaran dan cakram radius r sama: translasi T_{C'−C} membawa pusat C→C'; jarak ke pusat tetap. Untuk setiap Y di target, X=T^{-1}(Y) pada awal, jadi dua inklusi. Untuk r=0 singleton, cocok. Dua lingkaran radius berbeda tidak kongruen karena diameter 2r berbeda. Untuk dua garis bebas berarah L,M, pilih P,Q pada L dengan jarak1; P',Q' pada M jarak1. Ada isometri pasangan dua titik (Bab 10.2 A), citra garis tepat M. Jadi setiap garis tak berhingga kongruen dengan garis lain, tetapi segmen tidak kongruen dengan garis tak terbatas.

Kongruensi dua rectangle dengan pasangan sisi sama: cocokkan dua vertex adjacent dengan translasi/rotasi. Vertex ketiga harus pada salah satu dari dua ray perpendicular yang berawal dari vertex tertentu dan panjang sama. Jika di sisi yang salah, refleksi pada garis sisi yang sudah cocok. Vertex keempat ditentukan oleh parallelogram opposite sides; semua vertex sesuai, citra boundary tepat (ruas). Untuk region, definisikan rectangle titik P+t(Q−P)+s(S−P) untuk 0≤t,s≤1; atau union ruas menghubungkan titik pada dua sisi opposite dalam rasio sama. Isometri membawa masing-masing ruas dan parameter, dua inklusi memastikan region juga tepat. Square kasus kedua sisi sama. 

Kite ABCD dengan AB=BC dan AD=DC, A≠C dan B≠D. B,D ekuadistan dari A,C, maka garis BD mediatriks AC. R_BD(A)=C,R_BD(C)=A,B dan D tetap. Citra empat sisi kembali ke empat sisi; ∠A=∠C oleh pelestarian sudut. **Catatan sumber:** R8 hlm.381, exercise4 tercetak F(A)=F(C); untuk A≠C itu mustahil karena isometri injektif, sebagaimana diperiksa visual. Maksud yang konsisten dengan geometri adalah F(A)=C (dan F(C)=A). Kita membuktikan klaim yang dikoreksi, tidak menyalin kontradiksi. Kite degenerat A=C tidak masuk bentuk quadrilateral sederhana.

## 6. SSS, SAS, ASA/AAS tanpa circular reasoning

Misal dua triangle noncollinear ABC dan XYZ dengan correspondence A↔X,B↔Y,C↔Z. Langkah umum 1, translasi A→X; langkah 2, rotasi tentang X sehingga B→Y jika AB=XY. Sebut C' citra C. Pertanyaannya apakah C'=Z, mungkin perlu langkah3 refleksi pada garis XY yang mempertahankan X,Y. 

### SSS

AB=XY, AC=XZ, BC=YZ. Setelah align base, d(X,C')=d(X,Z) dan d(Y,C')=d(Y,Z). Jika C'≠Z, X,Y berada pada mediatriks C'Z sehingga mediatriks =XY. Maka R_XY(C')=Z. Jika C'=Z, tak perlu refleksi. Dengan komposisi T,G dan mungkin R, tiga vertex sesuai. Pelestarian ruas menjamin boundary tepat. Untuk triangle region, 

```math
\operatorname{Tri}(A,B,C)=\bigcup_{W\in[B,C]}[A,W].
```

Karena F(B,C) mencakup seluruh target side dan F([A,W])=[F(A),F(W)], kedua inklusi langsung, jadi region kongruen. Ini tidak menggunakan SSS untuk membuktikan underlying mediatriks; bukti mediatriks berasal dari squared distance/converse Pythagoras.  

### SAS

AB=XY, AC=XZ dan sudut ∠BAC=∠YXZ di antara sisi yang diketahui. Setelah align AB, ray XC' mempunyai sudut geometris dengan XY yang sama seperti XZ, dan panjang XC'=XZ. Jika ray pada sisi XY sama, arah unik →C'=Z. Jika sisi berbeda, refleksi pada XY mengubah ke ray yang tepat; jarak sama menjadikan titik tunggal. Jadi kedua triangle kongruen. Jika diberi dua sisi dan sudut **bukan included**, langkah ini tidak memaksa ray/length sekaligus; SSA dapat ambigu (lihat 8.2).

### ASA dan AAS

AB=XY, sudut ∠A=∠X, ∠B=∠Y. Setelah align base, C' dan Z berada pada sisi sama atau sisi lawan dari garis XY. Jika sisi lawan, refleksi XY terlebih dahulu. Karena sudut di X sama, sinar XC' dan XZ coincide; karena sudut di Y sama, sinar YC' dan YZ coincide. Dua garis pembentuknya berbeda dan tidak paralel (triangle nondegenerate memiliki perpotongan), sehingga titik perpotongan tunggal C'=Z. AAS dengan sisi bukan common side: dua sudut menentukan ketiga via angle sum180, jadi dapat pilih dua sudut adjacent sisi yang diketahui dan gunakan ASA. Deduksi mengasumsikan teorema jumlah sudut Euclidean, tidak berlaku literal di geometri ruang melengkung. AAA saja tidak menentukan scale: triangle dan hasil dilatasi r≠1 mempunyai sudut sama tetapi sides berbeda.

### Triangle kanan dan RT

Untuk triangle kanan P-Q-M dan P'-Q'-M', siku di Q,Q', dua kaki sesuai PQ=P'Q', QM=Q'M'. Tanpa SSS: translasi Q→Q', rotasi align ray QP dengan Q'P'; ray QM harus perpendicular, hanya dua arah, refleksi garis Q'P' jika orientasi salah, dan sama panjang memastikan M→M'. Maka kongruen. Alternatif menggunakan SSS **setelah** terbukti: Pythagoras memberi hypotenuse yang sama, sehingga ketiga sisi sesuai. Ini mengaitkan postulat RT dari awal pembelajaran dengan teorema kongruensi dalam fondasi koordinat; jangan menggunakannya sebagai pembuktian melingkar. 

### Triangle equiangular

Jika ketiga sudut 60°, buktikan sides sama tanpa mengasumsikan converse yang belum dibuktikan: dari vertex A tarik perpendicular ke BC, kaki H berada di dalam BC karena dua sudut alas akut. Triangle ABH, ACH siku di H. ∠BAH=180−90−60=30 dan ∠HAC=30; refleksi garis AH menukar ray AB dan AC, serta meninggalkan line BC sebagai himpunan karena perpendicular AH. Oleh perpotongan unik, B→C; maka AB=AC. Ulangi dari B untuk AB=BC, semua sama. Ini pembuktian geometri dari isometri, bukan kesimpulan dari gambar.

### Bisektor tiga sudut bertemu

Ambil triangle nondegenerate, dua bisektor interior pada A,B bertemu O di interior (bukti keberadaan/letak dan keunikan dibangun Bab 8.2; dapat dilihat melalui masing-masing garis dari vertex menuju sisi opposite, kedua cevian interior berpotongan). Jika garis bisektor A, O ekuadistan dari garis sisi AB dan AC, sebab refleksi pada bisektor menukar kedua garis, O tetap dan perpendicular foot bercermin. Demikian bisektor B memberi d(O,BA)=d(O,BC). Maka O ekuadistan AC dan BC. Lokus titik ekuadistan dari dua garis berpotongan adalah dua bisektor internal/external; karena O di interior sudut C, O pada bisektor internal C, bukan external. Tiga bisektor concurrent. Tiga kaki perpendicular pada sisi sebenarnya dalam ruas, karena sudut antara bisektor interior dan ray sisi kurang90°, sehingga proyeksi sepanjang ray positif pada dua endpoint relevan; periksa juga sudut di vertex lain melalui dua bisektor. Radius incircle jarak sama. Ini tidak menyimpulkan dari sekadar kesamaan jarak ke garis tanpa memastikan cabang interior.

## 7. Region sudut, area, orientasi dan batas fondasi

Angle region konveks dengan vertex P dan dua ray R_PQ,R_PM yang sudut kecilnya <180°. Definisikan sebagai union semua ruas [X,Y] untuk X pada ray pertama,Y pada ray kedua. Ini memberi wedge termasuk kedua ray dan P: setiap kombinasi nonnegative dua arah dapat ditulis sebagai titik pada ruas (contoh aD+bE=(1/2)(2aD)+(1/2)(2bE)); sebaliknya convex combination memberi koefisien nonnegative. Karena citra setiap ray/ruas tepat, isometri mengirim angle region ke region angle dengan kedua ray citra. Definisi harus menyebut sudut konveks (≤180 kasus lurus tersendiri); wedge mayor/reflex angle bukan convex hull dari dua ray tersebut.

Contoh ray arah 20° dan 75° relative origin, sudut kecil55°:
- rotasi 60° → arah80°,135°;
- rotasi90° →110°,165°;
- rotasi120° →140°,195°;
- refleksi pusat →200°,255°;
- refleksi garis arah 40° →60°,5°; urutan terbalik.
- refleksi terhadap sisi pertama arah20° →20°,−35°≡325°; kecil tetap55°.
Derivasi arah refleksi 2ℓ−θ, dan sudut tak berarah tetap. Ini tidak mengatakan ukuran berorientasi tetap; selisih signed membalik setelah refleksi. Jika pusat/garis bukan origin, geser koordinat sesuai aturan Bab 10.1.

R1 hlm.170 menyatakan area region terukur invariant under isometry sebagai aksioma natural; status epistemik ini harus dipertahankan. Untuk rectangle/triangle kita sudah membuktikan dari panjang & altitude. Untuk finite polygon triangulable, dekomposisi ke triangle disjoint interior memberi area sama melalui additivity. Untuk region Jordan measurable yang didekati inner/outer polygon dengan gap area arbitrer kecil, citra polygon oleh isometri tetap polygon dan inclusion dipertahankan. Maka area bound yang sama, jika definisi pengukuran mengakui pendekatan polygon tersebut. Teori ukuran lengkap tidak dapat disimpulkan hanya dari "tak berubah bentuk" visual; region tak terukur tidak dibahas sebagai mempunyai luas finite biasa.

Definisi sudut dari sektor unit circle: isometri mengirim disk ke disk dan ray ke ray, sehingga mengirim sektor konveks ke sektor dengan luas sama, dan rasio bagian disk tetap menurut asumsi invariant area. Itu memberi pembuktian pelestarian ukuran sudut sebagai alternatif R1; kita juga telah membuktikan melalui dot product di 10.2 A. Jarak, area, angle mempunyai jalur epistemik berbeda; pilih satu sistem dasar dan sebutkan asumsi.

**Gerbang geometri:** dari titik, garis, SEG dan Pythagoras, kita membangun koordinat, circle, polygon, similarity, volume dan vectors, kemudian mengklasifikasi isometri dan mendasari kongruensi. Penguasaan pembaca diuji tidak dengan hafalan teorema saja, melainkan dengan mampu menghasilkan isometri yang diminta, menunjukkan dua inklusi region, mengenali syarat noncollinear, membedakan congruence dan similarity, serta memeriksa counterexamples.
    
## 8. Latihan bertingkat

1. P=(-4, -2), Q=P+(1,1). Transformasi R_x lalu T_(-2, 4). Cari dua citra dan buktikan panjang sama.
2. P=(-3, -1), Q=P+(1,1). Transformasi G90 lalu T_(-1, 3). Cari dua citra dan buktikan panjang sama.
3. P=(-2, 0), Q=P+(1,1). Transformasi R_y lalu T_(0, 2). Cari dua citra dan buktikan panjang sama.
4. P=(-1, 1), Q=P+(1,1). Transformasi R_{y=x} lalu T_(-2, 1). Cari dua citra dan buktikan panjang sama.
5. P=(0, 2), Q=P+(1,1). Transformasi S_O lalu T_(-1, 0). Cari dua citra dan buktikan panjang sama.
6. P=(1, -2), Q=P+(1,1). Transformasi G270 lalu T_(0, -1). Cari dua citra dan buktikan panjang sama.
7. P=(2, -1), Q=P+(1,1). Transformasi R_x lalu T_(-2, -2). Cari dua citra dan buktikan panjang sama.
8. P=(3, 0), Q=P+(1,1). Transformasi G90 lalu T_(-1, 4). Cari dua citra dan buktikan panjang sama.
9. P=(4, 1), Q=P+(1,1). Transformasi R_y lalu T_(0, 3). Cari dua citra dan buktikan panjang sama.
10. P=(5, 2), Q=P+(1,1). Transformasi R_{y=x} lalu T_(-2, 2). Cari dua citra dan buktikan panjang sama.
11. P=(6, -2), Q=P+(1,1). Transformasi S_O lalu T_(-1, 1). Cari dua citra dan buktikan panjang sama.
12. P=(7, -1), Q=P+(1,1). Transformasi G270 lalu T_(0, 0). Cari dua citra dan buktikan panjang sama.
13. Refleksi pada y=-4, kemudian y=2. Deskripsikan isometri dan citra (3, 0).
14. Refleksi pada x=-3, kemudian x=3. Deskripsikan isometri dan citra (2, 1).
15. Refleksi pada y=-2, kemudian y=4. Deskripsikan isometri dan citra (1, 2).
16. Refleksi pada x=-1, kemudian x=5. Deskripsikan isometri dan citra (0, 3).
17. Refleksi pada y=0, kemudian y=6. Deskripsikan isometri dan citra (-1, 4).
18. Refleksi pada x=1, kemudian x=7. Deskripsikan isometri dan citra (-2, 0).
19. Refleksi pada y=2, kemudian y=8. Deskripsikan isometri dan citra (-3, 1).
20. Refleksi pada x=3, kemudian x=2. Deskripsikan isometri dan citra (-4, 2).
21. Refleksi pada y=4, kemudian y=3. Deskripsikan isometri dan citra (-5, 3).
22. Refleksi pada x=5, kemudian x=4. Deskripsikan isometri dan citra (-6, 4).
23. Refleksi pada y=6, kemudian y=5. Deskripsikan isometri dan citra (-7, 0).
24. Refleksi pada x=7, kemudian x=6. Deskripsikan isometri dan citra (-8, 1).
25. Refleksi melalui garis arah 0° kemudian 45° yang bertemu di C. Rotasi tunggal apa?
26. Refleksi melalui garis arah 20° kemudian 70° yang bertemu di C. Rotasi tunggal apa?
27. Refleksi melalui garis arah 90° kemudian 0° yang bertemu di C. Rotasi tunggal apa?
28. Refleksi melalui garis arah 135° kemudian 45° yang bertemu di C. Rotasi tunggal apa?
29. Refleksi melalui garis arah -15° kemudian 45° yang bertemu di C. Rotasi tunggal apa?
30. Refleksi melalui garis arah 75° kemudian 15° yang bertemu di C. Rotasi tunggal apa?
31. Refleksi melalui garis arah 180° kemudian 0° yang bertemu di C. Rotasi tunggal apa?
32. Refleksi melalui garis arah 240° kemudian 330° yang bertemu di C. Rotasi tunggal apa?
33. Refleksi melalui garis arah -45° kemudian 15° yang bertemu di C. Rotasi tunggal apa?
34. Refleksi melalui garis arah 60° kemudian 60° yang bertemu di C. Rotasi tunggal apa?
35. Refleksi melalui garis arah 25° kemudian 115° yang bertemu di C. Rotasi tunggal apa?
36. Refleksi melalui garis arah 110° kemudian 5° yang bertemu di C. Rotasi tunggal apa?
37. Klasifikasikan F(x,y)=(x+(-4), −y+(-2)); fixed set dan inverse.
38. Klasifikasikan F(x,y)=(x+(-3), −y+(-1)); fixed set dan inverse.
39. Klasifikasikan F(x,y)=(x+(-2), −y+(0)); fixed set dan inverse.
40. Klasifikasikan F(x,y)=(x+(-1), −y+(1)); fixed set dan inverse.
41. Klasifikasikan F(x,y)=(x+(0), −y+(2)); fixed set dan inverse.
42. Klasifikasikan F(x,y)=(x+(1), −y+(-2)); fixed set dan inverse.
43. Klasifikasikan F(x,y)=(x+(2), −y+(-1)); fixed set dan inverse.
44. Klasifikasikan F(x,y)=(x+(3), −y+(0)); fixed set dan inverse.
45. Klasifikasikan F(x,y)=(x+(4), −y+(1)); fixed set dan inverse.
46. Klasifikasikan F(x,y)=(x+(5), −y+(2)); fixed set dan inverse.
47. F=T_(-7, 1)∘G_90 (origin). Cari fixed set dan F((2, 0)).
48. F=T_(-6, -4)∘G_180 (origin). Cari fixed set dan F((1, 1)).
49. F=T_(-1, -3)∘G_270 (origin). Cari fixed set dan F((0, 2)).
50. F=T_(0, 0)∘G_0 (origin). Cari fixed set dan F((-1, 0)).
51. F=T_(1, 1)∘G_90 (origin). Cari fixed set dan F((-2, 1)).
52. F=T_(2, 4)∘G_180 (origin). Cari fixed set dan F((-3, 2)).
53. F=T_(5, -1)∘G_270 (origin). Cari fixed set dan F((-4, 0)).
54. F=T_(0, 0)∘G_0 (origin). Cari fixed set dan F((-5, 1)).
55. F=T_(3, -5)∘G_90 (origin). Cari fixed set dan F((-6, 2)).
56. F=T_(10, 0)∘G_180 (origin). Cari fixed set dan F((-7, 0)).
57. Rectangle vertex (1, 0), (3, 0), (3, 1), (1, 1). Apakah target (-1, 5), (1, 5), (1, 4), (-1, 4) kongruen? Beri isometri.
58. Rectangle vertex (0, 1), (3, 1), (3, 3), (0, 3). Apakah target (-2, 4), (-2, 7), (-4, 7), (-4, 4) kongruen? Beri isometri.
59. Rectangle vertex (-1, 2), (3, 2), (3, 5), (-1, 5). Apakah target (1, 5), (-3, 5), (-3, 8), (1, 8) kongruen? Beri isometri.
60. Rectangle vertex (-2, 3), (3, 3), (3, 7), (-2, 7). Apakah target (1, 0), (1, 5), (5, 5), (5, 0) kongruen? Beri isometri.
61. Rectangle vertex (-3, 4), (3, 4), (3, 5), (-3, 5). Apakah target (2, 1), (-4, 1), (-4, 0), (2, 0) kongruen? Beri isometri.
62. Rectangle vertex (-4, 0), (3, 0), (3, 2), (-4, 2). Apakah target (0, 8), (0, 1), (2, 1), (2, 8) kongruen? Beri isometri.
63. Rectangle vertex (-5, 1), (3, 1), (3, 4), (-5, 4). Apakah target (-7, 2), (1, 2), (1, -1), (-7, -1) kongruen? Beri isometri.
64. Rectangle vertex (-6, 2), (3, 2), (3, 6), (-6, 6). Apakah target (-3, -4), (-3, 5), (-7, 5), (-7, -4) kongruen? Beri isometri.
65. Rectangle vertex (-7, 3), (3, 3), (3, 4), (-7, 4). Apakah target (7, 8), (-3, 8), (-3, 9), (7, 9) kongruen? Beri isometri.
66. Rectangle vertex (-8, 4), (3, 4), (3, 6), (-8, 6). Apakah target (2, -4), (2, 7), (4, 7), (4, -4) kongruen? Beri isometri.
67. Triangle A,B,C=(-1, -5), (1, -5), (0, -4) dan X,Y,Z=(-2, 5), (0, 5), (-1, 4). Tunjukkan SSS dan konstruksi isometri.
68. Triangle A,B,C=(0, -4), (3, -4), (1, -2) dan X,Y,Z=(4, -1), (4, 2), (2, 0). Tunjukkan SSS dan konstruksi isometri.
69. Triangle A,B,C=(1, -3), (5, -3), (2, 0) dan X,Y,Z=(0, -5), (-4, -5), (-1, -2). Tunjukkan SSS dan konstruksi isometri.
70. Triangle A,B,C=(-1, -2), (4, -2), (0, 2) dan X,Y,Z=(0, -4), (0, 1), (4, -3). Tunjukkan SSS dan konstruksi isometri.
71. Triangle A,B,C=(0, -1), (6, -1), (1, 4) dan X,Y,Z=(-1, -3), (-7, -3), (-2, -8). Tunjukkan SSS dan konstruksi isometri.
72. Triangle A,B,C=(1, 0), (8, 0), (2, 1) dan X,Y,Z=(0, -6), (0, -13), (1, -7). Tunjukkan SSS dan konstruksi isometri.
73. Triangle A,B,C=(-1, 1), (7, 1), (0, 3) dan X,Y,Z=(0, -7), (8, -7), (1, -9). Tunjukkan SSS dan konstruksi isometri.
74. Triangle A,B,C=(0, 2), (9, 2), (1, 5) dan X,Y,Z=(0, 0), (0, 9), (-3, 1). Tunjukkan SSS dan konstruksi isometri.
75. Triangle A,B,C=(1, 3), (11, 3), (2, 7) dan X,Y,Z=(-2, 2), (-12, 2), (-3, 6). Tunjukkan SSS dan konstruksi isometri.
76. Triangle A,B,C=(-1, 4), (10, 4), (0, 9) dan X,Y,Z=(4, -3), (4, 8), (9, -2). Tunjukkan SSS dan konstruksi isometri.
77. Buktikan segmen (-3, 2)→(0, 6) kongruen (3, 3)→(-1, 6) dengan isometri eksplisit.
78. Buktikan segmen (-2, 1)→(1, 5) kongruen (2, 2)→(-2, 5) dengan isometri eksplisit.
79. Buktikan segmen (-1, 0)→(2, 4) kongruen (1, 1)→(-3, 4) dengan isometri eksplisit.
80. Buktikan segmen (0, -1)→(3, 3) kongruen (0, 0)→(-4, 3) dengan isometri eksplisit.
81. Buktikan segmen (1, 2)→(4, 6) kongruen (-1, 3)→(-5, 6) dengan isometri eksplisit.
82. Buktikan segmen (2, 1)→(5, 5) kongruen (-2, 2)→(-6, 5) dengan isometri eksplisit.
83. Buktikan segmen (3, 0)→(6, 4) kongruen (-3, 1)→(-7, 4) dengan isometri eksplisit.
84. Buktikan segmen (4, -1)→(7, 3) kongruen (-4, 0)→(-8, 3) dengan isometri eksplisit.
85. Circle dan disk radius 2, pusat (-4, -3) serta pusat (0, 3). Beri isometri dan inverse.
86. Circle dan disk radius 3, pusat (-3, -2) serta pusat (-1, 2). Beri isometri dan inverse.
87. Circle dan disk radius 4, pusat (-2, -1) serta pusat (-2, 1). Beri isometri dan inverse.
88. Circle dan disk radius 5, pusat (-1, 0) serta pusat (-3, 0). Beri isometri dan inverse.
89. Circle dan disk radius 2, pusat (0, 1) serta pusat (-4, -1). Beri isometri dan inverse.
90. Circle dan disk radius 3, pusat (1, 2) serta pusat (0, -2). Beri isometri dan inverse.
91. Circle dan disk radius 4, pusat (2, 3) serta pusat (-1, -3). Beri isometri dan inverse.
92. Circle dan disk radius 5, pusat (3, -3) serta pusat (-2, -4). Beri isometri dan inverse.
93. Angle wedge dengan arah ray 5°,40°. Cari citra rotasi 0°, refleksi sumbu arah 0° melalui vertex.
94. Angle wedge dengan arah ray 15°,55°. Cari citra rotasi 60°, refleksi sumbu arah 20° melalui vertex.
95. Angle wedge dengan arah ray 25°,70°. Cari citra rotasi 90°, refleksi sumbu arah 50° melalui vertex.
96. Angle wedge dengan arah ray 35°,70°. Cari citra rotasi 120°, refleksi sumbu arah 60° melalui vertex.
97. Angle wedge dengan arah ray 45°,85°. Cari citra rotasi 180°, refleksi sumbu arah 80° melalui vertex.
98. Angle wedge dengan arah ray 55°,100°. Cari citra rotasi 30°, refleksi sumbu arah -30° melalui vertex.
99. Angle wedge dengan arah ray 65°,100°. Cari citra rotasi 150°, refleksi sumbu arah 90° melalui vertex.
100. Angle wedge dengan arah ray 75°,115°. Cari citra rotasi -45°, refleksi sumbu arah 45° melalui vertex.
101. Buktikan isometri F yang mempertahankan tiga titik collinear belum tentu identity.
102. Bukti dua fixed point ⇒ semua garis termasuk di luar ruas fixed.
103. Bukti tiga noncollinear fixed ⇒ identity melalui garis.
104. Jika F(P)≠P, bagaimana membuat komposisi baru yang menetapkan P?
105. Bila H menetapkan P, Q'≠Q, mengapa mediatriks QQ' melalui P?
106. Bila H menetapkan P,Q dan X'≠X, mengapa R_LPQ∘H=I?
107. Buktikan setiap F isometri memiliki bentuk paling banyak tiga refleksi.
108. Mengapa inverse otomatis setelah klasifikasi?
109. Apa hasil fixed set F^{-1} jika F memiliki fixed points?
110. Bentuk isometri dengan fixed O sebagai G atau G∘R.
111. Bentuk isometri F tanpa fixed points menjadi T∘G atau T∘G∘R.
112. Buktikan dua refleksi garis parallel hasil translasi melalui koordinat normal unit.
113. Buktikan dua refleksi intersect menjadi rotasi dua kali sudut.
114. Glide nonzero mengapa memerlukan 3 refleksi?
115. Apakah F=T_v∘Gθ dengan θ bukan 0 modulo360 dapat tidak punya fixed point?
116. Klasifikasi fixed set isometri bidang tanpa membuktikan satu per satu lagi.
117. T menunjukkan S≅U, G menunjukkan U≅V. Beri bukti S≅V.
118. Dua rectangle luas sama tetapi tidak kongruen: contoh.
119. Buktikan symmetry relasi congruence.
120. Buktikan dua garis tak berhingga kongruen.
121. Buktikan dua square side sama kongruen.
122. Kite AB=BC,AD=DC. Apakah F(A)=F(C) mungkin untuk A≠C? Koreksi.
123. SSS: mengapa C' harus Z atau refleksi Z terhadap XY?
124. SAS: setelah align AB, apa dua kemungkinan ray AC'?
125. ASA: mengapa intersection dua rays memberi C'?
126. AAS dapat diturunkan menjadi ASA dengan apa?
127. Jika AAA tanpa side, apakah kongruen?
128. Buktikan RT (dua kaki) tanpa SSS.
129. Buktikan RT hanya dengan SSS setelah Pythagoras.
130. Triangle 60°,60°,60° berikan proof equilateral melalui altitude.
131. Bukti region triangle image tepat triangle region.
132. Berikan definisi region rectangle sebagai union ruas.
133. Angle region convex dapat ditulis union ruas dua rays. Apakah sudut mayor juga?
134. Kapan area invariant dapat dibuktikan lewat finite triangulation?
135. Untuk region umum, apakah intuition area sama adalah bukti formal?
136. Mengapa refleksi membalik signed angle tetapi bukan unsigned?
137. Buktikan ketiga bisektor interior concurrent dari dua bisektor.
138. Bagaimana membedakan circle vs disk congruence?
139. Tiga titik noncollinear F,T citra sama, bukti tanpa asumsi baru.
140. Mengapa p381 R8 formula F(A)=F(C) tidak valid untuk kite umum?
141. Apakah kalimat tiga titik atau lebih yang ditinggalkan tetap ⇒ I benar tanpa syarat?
142. Berikan pola bentuk yang kongruen setelah translasi, rotasi, refleksi dan satu yang bukan.
143. Gambar shape L dengan vertex (0,0),(3,0),(3,1),(1,1),(1,2),(0,2); target translate (2,4), rotate90, reflect y, scale2. Klasifikasikan.
144. T kanan2, U atas3. Plot P=(1,2) pada T^{-1},T^{-2},T^{-3}, U^{-1},U^{-2},U^{-3},T^{-1}∘U^{-1}.
145. Pada rectangle 3×7 dan 7×3, apakah sisi correspondence cocok?
146. Untuk dua circles radius sama, apakah hanya translasi yang bisa memetakan?
147. Bagaimana menunjukkan dua triangle dengan corresponding angles semua sama dan satu side sama congruent?
148. Dalam step classifier H2=R2∘R1∘F=R3, rekonstruksi F apa?
149. Apakah refleksi melalui titik orientasi reversing di plane?
150. F(x,y)=(x+6,−y−2). Tulis tepat tiga refleksi dan F².
151. Bila F sama dua titik tetap, apa pernyataan paling tepat?

## 9. Pembahasan latihan

1. (-6, 6), (-5, 5); jarak √2, karena kedua operasi isometri.
2. (0, 0), (-1, 1); jarak √2, karena kedua operasi isometri.
3. (2, 2), (1, 3); jarak √2, karena kedua operasi isometri.
4. (-1, 0), (0, 1); jarak √2, karena kedua operasi isometri.
5. (-1, -2), (-2, -3); jarak √2, karena kedua operasi isometri.
6. (-2, -2), (-1, -3); jarak √2, karena kedua operasi isometri.
7. (0, -1), (1, -2); jarak √2, karena kedua operasi isometri.
8. (-1, 7), (-2, 8); jarak √2, karena kedua operasi isometri.
9. (-4, 4), (-5, 5); jarak √2, karena kedua operasi isometri.
10. (0, 7), (1, 8); jarak √2, karena kedua operasi isometri.
11. (-7, 3), (-8, 2); jarak √2, karena kedua operasi isometri.
12. (-1, -7), (0, -8); jarak √2, karena kedua operasi isometri.
13. Translasi (0, 12); citra (3, 12).
14. Translasi (12, 0); citra (14, 1).
15. Translasi (0, 12); citra (1, 14).
16. Translasi (12, 0); citra (12, 3).
17. Translasi (0, 12); citra (-1, 16).
18. Translasi (12, 0); citra (10, 0).
19. Translasi (0, 12); citra (-3, 13).
20. Translasi (-2, 0); citra (-6, 2).
21. Translasi (0, -2); citra (-5, 1).
22. Translasi (-2, 0); citra (-8, 4).
23. Translasi (0, -2); citra (-7, -2).
24. Translasi (-2, 0); citra (-10, 1).
25. G_{C,90}; radius ke C tetap.
26. G_{C,100}; radius ke C tetap.
27. G_{C,180}; radius ke C tetap.
28. G_{C,180}; radius ke C tetap.
29. G_{C,120}; radius ke C tetap.
30. G_{C,240}; radius ke C tetap.
31. G_{C,0}; radius ke C tetap, dalam kasus ini identity.
32. G_{C,180}; radius ke C tetap.
33. G_{C,120}; radius ke C tetap.
34. G_{C,0}; radius ke C tetap, dalam kasus ini identity.
35. G_{C,180}; radius ke C tetap.
36. G_{C,150}; radius ke C tetap.
37. glide reflection sumbu y=-1, geser (-4,0), tidak ada fixed point; inverse (x−(-4),−y+(-2)).
38. glide reflection sumbu y=-0.5, geser (-3,0), tidak ada fixed point; inverse (x−(-3),−y+(-1)).
39. glide reflection sumbu y=0, geser (-2,0), tidak ada fixed point; inverse (x−(-2),−y+(0)).
40. glide reflection sumbu y=0.5, geser (-1,0), tidak ada fixed point; inverse (x−(-1),−y+(1)).
41. refleksi sumbu y=1, fixed set garis tersebut; inverse (x−(0),−y+(2)).
42. glide reflection sumbu y=-1, geser (1,0), tidak ada fixed point; inverse (x−(1),−y+(-2)).
43. glide reflection sumbu y=-0.5, geser (2,0), tidak ada fixed point; inverse (x−(2),−y+(-1)).
44. glide reflection sumbu y=0, geser (3,0), tidak ada fixed point; inverse (x−(3),−y+(0)).
45. glide reflection sumbu y=0.5, geser (4,0), tidak ada fixed point; inverse (x−(4),−y+(1)).
46. glide reflection sumbu y=1, geser (5,0), tidak ada fixed point; inverse (x−(5),−y+(2)).
47. pusat (-4, -3); rotasi 90°; F(P)=(-7, 3).
48. pusat (-3, -2); rotasi 180°; F(P)=(-7, -5).
49. pusat (-2, -1); rotasi 270°; F(P)=(1, -3).
50. semua titik (identity); F(P)=(-1, 0).
51. pusat (0, 1); rotasi 90°; F(P)=(0, -1).
52. pusat (1, 2); rotasi 180°; F(P)=(5, 2).
53. pusat (2, -3); rotasi 270°; F(P)=(5, 3).
54. semua titik (identity); F(P)=(-5, 1).
55. pusat (4, -1); rotasi 90°; F(P)=(1, -11).
56. pusat (5, 0); rotasi 180°; F(P)=(17, 0).
57. Ya, lakukan R_x kemudian T_(-2, 5); sisi 2,1; area 2.
58. Ya, lakukan G90 kemudian T_(-1, 4); sisi 3,2; area 6.
59. Ya, lakukan R_y kemudian T_(0, 3); sisi 4,3; area 12.
60. Ya, lakukan R_{y=x} kemudian T_(-2, 2); sisi 5,4; area 20.
61. Ya, lakukan S_O kemudian T_(-1, 5); sisi 6,1; area 6.
62. Ya, lakukan G270 kemudian T_(0, 4); sisi 7,2; area 14.
63. Ya, lakukan R_x kemudian T_(-2, 3); sisi 8,3; area 24.
64. Ya, lakukan G90 kemudian T_(-1, 2); sisi 9,4; area 36.
65. Ya, lakukan R_y kemudian T_(0, 5); sisi 10,1; area 10.
66. Ya, lakukan R_{y=x} kemudian T_(-2, 4); sisi 11,2; area 22.
67. Kuadrat sisi AB=4, BC=2, AC=2, sama dengan target; R_x lalu T_(-1, 0) juga memetakan tiga vertex.
68. Kuadrat sisi AB=9, BC=8, AC=5, sama dengan target; G90 lalu T_(0, -1) juga memetakan tiga vertex.
69. Kuadrat sisi AB=16, BC=18, AC=10, sama dengan target; R_y lalu T_(1, -2) juga memetakan tiga vertex.
70. Kuadrat sisi AB=25, BC=32, AC=17, sama dengan target; R_{y=x} lalu T_(2, -3) juga memetakan tiga vertex.
71. Kuadrat sisi AB=36, BC=50, AC=26, sama dengan target; S_O lalu T_(-1, -4) juga memetakan tiga vertex.
72. Kuadrat sisi AB=49, BC=37, AC=2, sama dengan target; G270 lalu T_(0, -5) juga memetakan tiga vertex.
73. Kuadrat sisi AB=64, BC=53, AC=5, sama dengan target; R_x lalu T_(1, -6) juga memetakan tiga vertex.
74. Kuadrat sisi AB=81, BC=73, AC=10, sama dengan target; G90 lalu T_(2, 0) juga memetakan tiga vertex.
75. Kuadrat sisi AB=100, BC=97, AC=17, sama dengan target; R_y lalu T_(-1, -1) juga memetakan tiga vertex.
76. Kuadrat sisi AB=121, BC=125, AC=26, sama dengan target; R_{y=x} lalu T_(0, -2) juga memetakan tiga vertex.
77. Translasi (6, 1) membawa pangkal; rotasi90° sekitar (3, 3) membawa arah (3,4)→(−4,3); panjang5.
78. Translasi (4, 1) membawa pangkal; rotasi90° sekitar (2, 2) membawa arah (3,4)→(−4,3); panjang5.
79. Translasi (2, 1) membawa pangkal; rotasi90° sekitar (1, 1) membawa arah (3,4)→(−4,3); panjang5.
80. Translasi (0, 1) membawa pangkal; rotasi90° sekitar (0, 0) membawa arah (3,4)→(−4,3); panjang5.
81. Translasi (-2, 1) membawa pangkal; rotasi90° sekitar (-1, 3) membawa arah (3,4)→(−4,3); panjang5.
82. Translasi (-4, 1) membawa pangkal; rotasi90° sekitar (-2, 2) membawa arah (3,4)→(−4,3); panjang5.
83. Translasi (-6, 1) membawa pangkal; rotasi90° sekitar (-3, 1) membawa arah (3,4)→(−4,3); panjang5.
84. Translasi (-8, 1) membawa pangkal; rotasi90° sekitar (-4, 0) membawa arah (3,4)→(−4,3); panjang5.
85. T_(4, 6) dan inverse T_(-4, -6). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
86. T_(2, 4) dan inverse T_(-2, -4). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
87. T_(0, 2) dan inverse T_(0, -2). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
88. T_(-2, 0) dan inverse T_(2, 0). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
89. T_(-4, -2) dan inverse T_(4, 2). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
90. T_(-1, -4) dan inverse T_(1, 4). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
91. T_(-3, -6) dan inverse T_(3, 6). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
92. T_(-5, -1) dan inverse T_(5, 1). Jarak ke pusat tetap, inverse memberi cakupan dua arah.
93. Rotasi arah 5°,40°; refleksi 355°,320°; sudut kecil tetap 35°, orientasi berbalik pada refleksi.
94. Rotasi arah 75°,115°; refleksi 25°,345°; sudut kecil tetap 40°, orientasi berbalik pada refleksi.
95. Rotasi arah 115°,160°; refleksi 75°,30°; sudut kecil tetap 45°, orientasi berbalik pada refleksi.
96. Rotasi arah 155°,190°; refleksi 85°,50°; sudut kecil tetap 35°, orientasi berbalik pada refleksi.
97. Rotasi arah 225°,265°; refleksi 115°,75°; sudut kecil tetap 40°, orientasi berbalik pada refleksi.
98. Rotasi arah 85°,130°; refleksi 245°,200°; sudut kecil tetap 45°, orientasi berbalik pada refleksi.
99. Rotasi arah 215°,250°; refleksi 115°,80°; sudut kecil tetap 35°, orientasi berbalik pada refleksi.
100. Rotasi arah 30°,70°; refleksi 15°,335°; sudut kecil tetap 40°, orientasi berbalik pada refleksi.
101. Counterexample R_L menetapkan seluruh titik garis L termasuk tiga titik, tetapi titik luar terpindah.
102. SEG memberi posisi dan jarak unik pada ruas dan dua ray; isometri mempertahankan kedua jarak ke P,Q.
103. Garis PQ dan PM fixed; X di luar, pilih garis bukan parallel keduanya dan bukan melalui P; dua titik potong berbeda fixed, maka X fixed.
104. R mediatriks P,F(P); H=R∘F, H(P)=P.
105. d(P,Q')=d(H(P),H(Q))=d(P,Q).
106. P,Q equidistant X,X', mediator XX'=line PQ; R membawa X'→X, P,Q tetap; 3 noncollinear fixed.
107. Prosedur fixed points 0→1→2→3; jika intermediate identity berhenti; kalau dua fixed bukan I, lemma memberi refleksi; balik urutan komposisi yang dipasang kiri.
108. Refleksi inverse sendiri; untuk F=R1∘R2∘R3, inverse R3∘R2∘R1.
109. Sama; F(P)=P iff F^{-1}(P)=P.
110. Pilih P≠O, G pusat O membawa P ke F(P); G^{-1}F memiliki O,P fixed ⇒ I atau R.
111. T membawa O→F(O); T^{-1}F fixes O, terapkan bentuk sebelumnya.
112. N·R_a(X)=2a−N·X; substitusi R_b∘R_a=X+2(b−a)N.
113. Arah θ→2ℓ−θ→2k−(2ℓ−θ)=θ+2(k−ℓ); radius tetap.
114. Tidak punya fixed point sehingga bukan satu refleksi; det−1 tidak dapat dibuat dua refleksi, batas ≤3 memberi tepat3.
115. Tidak; (I−Q)C=v invertible karena det=2−2cosθ>0, satu center.
116. I: seluruh bidang; T nonzero kosong; rotation nonidentity satu; reflection line; glide kosong.
117. G∘T isometri, memetakan S→V.
118. 1×18 dan3×6, area18, diagonal√325 vs√45.
119. F(U)=V dan inverse tersedia, sehingga F^{-1}(V)=U.
120. Pilih pasangan titik berjarak1 pada masing-masing; align dengan translasi/rotasi, image seluruh line.
121. Align salah satu sisi, gunakan refleksi sumbu sisi jika orientation opposite, vertex sisa determined oleh right angles dan side.
122. Mustahil injective. Refleksi pada BD menukar A,C karena BD mediatriks AC, fixed B,D.
123. X,Y sama jarak dari C',Z; jika berbeda, XY mediatriksnya.
124. Ray sama sudut di satu dari dua sisi garis XY; refleksi menyelaraskan sisi jika perlu, panjang sama menentukan vertex.
125. Masing-masing arah dari X,Y diketahui pada sisi yang sama; triangle nondegenerate, kedua garis bukan sama/parallel, perpotongan tunggal.
126. Jumlah tiga sudut Euclidean180 menentukan yang ketiga; sisi diketahui menjadi di antara dua sudut yang telah diketahui.
127. Tidak, dilatasi faktor2 mengubah semua side lengths.
128. Align vertex siku dan satu ray; ray lain perpendicular punya dua arah, refleksi jika perlu, kaki sama panjang.
129. Dua legs sama memberi hypotenuse sama dari sqrt(sum squares), semua sides sama.
130. Altitude dari A memberi right triangles, sudut di A masing-masing30, refleksi altitude menukar rays, base line tetap ⇒ B↔C dan AB=AC; siklus.
131. Definisikan union A→W seluruh W∈[B,C]; F maps side onto side dan tiap segment onto segment; semua target diperoleh.
132. Untuk titik P+t(Q−P) dan S+t(R−S) pada dua sisi sejajar, ambil seluruh connecting segment t∈[0,1].
133. Tidak; union dua rays convex hull menghasilkan wedge kecil, bukan reflex angle mayor.
134. Untuk polygon sederhana yang dapat ditriangulasi, disjoint interiors dan area additivity; setiap triangle area invariant.
135. Tidak; R1 mengambil aksioma. Pendekatan Jordan polygon dapat memberi proof dengan asumsi measurability.
136. θ↦2ℓ−θ, sehingga selisih angles negated, magnitude kecil tetap.
137. O pada keduanya ⇒ d ke AB=AC=BC; equidistant AC,BC pada salah satu bisector C, interior memilih internal.
138. Keduanya oleh translation equal radius; circle boundary, disk region closed; dua inklusi sesuai =r atau ≤r.
139. Inverse semua isometri tersedia dari klasifikasi; F^{-1}T fixes three ⇒ I.
140. Isometri injective; A≠C; maksud yang benar F(A)=C.
141. Tidak, harus ada tiga noncollinear; refleksi garis punya fixed line.
142. Poligon P=(0,0),(2,0),(2,1),(0,1) digeser/putar/cermin kongruen; dilatasi2 tidak karena sides/diagonal doubled.
143. 3 pertama congruent (isometri eksplisit); scale2 bukan, diameter berubah. Plot tiap vertex dan sambung citra ruas.
144. (−1,2),(−3,2),(−5,2),(1,−1),(1,−4),(1,−7),(−1,−1).
145. Ya, align side panjang7 ke side panjang7 dengan rotasi; sides 3 juga cocok.
146. Tidak, setelah center align bisa tambah rotasi atau refleksi melalui pusat; existence satu cukup.
147. Gunakan ASA/AAS dengan sisi itu dan pasangan sudutnya.
148. F=R1∘R2∘R3, kalikan kiri R1∘R2 dan gunakan Ri²=I.
149. Tidak, S_C=G180 det+1, berbeda dari refleksi garis det−1.
150. R_{x=3}∘R_{x=0}∘R_{y=−1}; F²=T_{(12,0)}.
151. Identity atau reflection pada garis melalui kedua fixed points (mungkin kedua titik saja dalam data, fixed set sebenarnya seluruh line).

## 10. Evaluasi mandiri

Target 20/25; bukti harus menyebut syarat, langkah, kesimpulan. Jika sebuah statement salah, berikan counterexample jelas.

1. Isometri F meninggalkan dua titik berbeda; sebut dua kemungkinan keseluruhan.
2. Apakah tiga fixed points collinear membuat F=I?
3. F(P)=P'≠P. Buat refleksi sehingga composite fixes P.
4. H fixes P dan H(Q)=Q'≠Q. Mengapa reflection mediatriks QQ' tidak memindah P?
5. Buktikan inverse dari F=R1∘R2∘R3.
6. Refleksi y=−1 lalu y=5 setara?
7. Refleksi garis arah 15° lalu 70° (intersect C).
8. Tulis F(x,y)=(x+3,−y−6) sebagai glide dan fixed set.
9. Tulis F(x,y)=(−y+6,x+2) sebagai rotasi pusat apa?
10. Tulis inverse glide (x+3,−y−6).
11. Kongruensi reflexive, symmetric, transitive: isometri pembuktian?
12. Circle r=4 pusat (−2,3) dan pusat (5,−1), beri isometri.
13. Segmen (1,1)→(5,4), (2,−2)→(−1,2). Isometri eksplisit?
14. Dua rectangle 2×6,3×4 luas sama, kongruen?
15. Kite A=(−2,0),C=(2,0),B=(0,3),D=(0,−4); isometri menukar A,C?
16. SSS: setelah align dua vertex, alasan cukup refleksi untuk yang ketiga?
17. SAS: apa peran included angle?
18. ASA: mengapa dua sudut dan side di antara cukup?
19. RT dua kaki tanpa SSS?
20. Triangle AAA dengan side belum diketahui kongruen?
21. Bukti region triangle tetap region triangle.
22. Bagaimana membuktikan equiangular triangle equilateral lewat reflection?
23. Ray arah 10°,80° direfleksi garis 30°; arah dan besar angle?
24. Kenapa C bisector internal pada concurrency tidak otomatis hanya dari equal distance ke lines?
25. Apakah F=T∘G∘R selalu membutuhkan 3 refleksi minimal?

## 11. Pembahasan evaluasi dan gerbang akhir geometri

1. I atau refleksi pada garis yang melalui keduanya.
2. Tidak, refleksi garis itu counterexample. Harus tiga noncollinear.
3. Refleksi mediatriks PP'; R∘F(P)=P.
4. d(P,Q)=d(P,Q') oleh isometri, jadi P di mediatriks.
5. R3∘R2∘R1, komposisi kedua arah menghapus Ri².
6. Translasi (0,12).
7. Rotation C +110°.
8. R_{y=−3} lalu T_(3,0); tidak ada fixed point.
9. Fixed point (2,4) karena x=−y+6, y=x+2; rotation90 sekitar (2,4).
10. (x−3,−y−6).
11. I; inverse F^{-1}; comp G∘F.
12. T_(7,−4), inverse T_(−7,4).
13. Translasi (1,−3), lalu rotasi90 sekitar (2,−2), arah(4,3)→(−3,4).
14. Tidak, diagonal √40 vs5 berbeda.
15. Refleksi pada x=0, B,D tetap.
16. Mediatriks dari C'Z adalah line dua vertex yang di-align karena keduanya equidistant.
17. Menentukan ray vertex ketiga terhadap base hingga refleksi, dan side menentukan posisi.
18. Setelah matching side, pilih sisi yang sama dan rays di kedua ujung; perpotongan tunggal.
19. Align right vertex dan satu leg, perpendicular direction untuk leg lain, refleksi jika diperlukan, length memberi endpoint.
20. Tidak, bisa sebangun melalui dilation r≠1.
21. Union ruas dari vertex ke setiap titik opposite side; isometri membawa seluruh side dan seluruh tiap ruas.
22. Altitude dari vertex ke side, dua sudut di vertex terbagi30+30 dari right triangle; reflection menukar rays dan menetapkan base line, menukar endpoints, memberi side equal; ulangi.
23. 50°,−20°≡340°, sudut kecil70° tetap.
24. Ada dua bisector internal/external; O interior memastikan cabang internal.
25. Tidak, mungkin identity/rotasi/translation/reflection karena parameter bisa redup; glide nonzero det−1 dan no fixed point memerlukan 3.

**Audit:** R8 §§12.4–12.6 sampai p389 dan R1 §§6.5–6.6 sampai p172 meliputi relasi kongruensi, pasangan circle/disc/segment/line/square/rectangle, kite, semua kriteria Euclid (dan RT), region, equiangular dan incenter, angle/area epistemik, fixed point lemmas dan klasifikasi ≤3 refleksi plus alternatif T/G/R, invers, dan seluruh keluarga latihan. Koreksi p381 F(A)=F(C) dan p386 noncollinear dipastikan visual secara kontekstual; komposisi p389 urutan benar. Semua contoh, latihan, solusi, ilustrasi dihasilkan orisinal, bukan menyalin soal sumber. R8 lengkap secara cakupan semantik; materi R1 dan domain Basic Math lainnya masih dilanjutkan.
