# Bab 10.1 — Transformasi, simetri, refleksi, rotasi dan translasi

**Sumber:** R8 Bab 11 §§1–8 hlm. 321–355 (termasuk tambahan Bab 11); R1 Bab 6 §1 hlm. 133–143 sampai heading §2. Bab ini memadukan konstruksi, koordinat, bukti dan pemodelan. Bab 12 R8 dan Bab 6 §§2–6 R1 akan membuktikan teori isometri umum.

## 1. Hubungan antarfigur: bukan hanya daftar bentuk

Pada bab geometri awal kita mempertanyakan bentuk satu segitiga: berapa sudut, apa sisi, apakah siku-siku. Sekarang perhatikan **hubungan** antara dua segitiga. Satu mungkin diperbesar dengan faktor 3; satu mungkin digeser; satu mungkin dibalik terhadap garis. Kita tidak harus membangun ulang masing-masing bentuk; kita dapat memberikan aturan bagi semua titik sekaligus.

| Istilah | Etimologi | Arti dan landasan |
|---|---|---|
| Transformasi | Latin *trans-* (melintasi), *formare* (membentuk). | Aturan yang memetakan objek/titik ke objek/titik lain. Definisi, tidak menjanjikan jarak tetap. |
| Pemetaan (*mapping*) | Kiasan peta: setiap lokasi diberi representasi. | Fungsi yang memasangkan setiap input tepat satu output. |
| Citra (*image*) | Latin *imago*, rupa/citra. | Nilai dari pemetaan pada titik atau himpunan titik. |
| Simetri | Yunani *symmetria*, ukuran bersama/sepadan. | Ketidakberubahan terhadap transformasi tertentu. |
| Palindrom | Yunani *palin* (kembali), *dromos* (lintasan). | Susunan simbol yang tetap dibaca sama jika urutannya dibalik; bukan otomatis simetri optik huruf. |
| Refleksi | Latin *reflectere*, membengkokkan kembali. | Pemetaan pencerminan dengan pusat titik atau sumbu garis. |
| Rotasi | Latin *rotare*, menggelinding/berputar. | Memutar semua arah tentang pusat yang diberikan dengan sudut berorientasi sama. |
| Translasi | Latin *translatus*, dibawa melintas. | Menggeser semua titik dengan satu perpindahan. |
| Titik tetap | *Fixed point*. | P yang memenuhi F(P)=P. Ini persamaan, bukan klaim benda sedang diam fisik. |
| Identitas | Latin *identitas*, kesamaan. | Pemetaan I yang memberi I(P)=P untuk setiap P. |

Contoh segitiga siku-siku S berkaki 5 dan 12, hipotenusa √(25+144)=13. Segitiga T berkaki 15 dan 36, hipotenusa 39. Korelasi sisi dengan faktor 3; keliling 30 →90; luas 30 →270 (faktor 9); sudut pasangan tetap. Ini **dilatasi**, bukan pemindahan dengan panjang tetap. Kedua segitiga sebangun, tidak kongruen. Sebaliknya jika titik S digeser dengan vektor (4,−2), setiap pasangan titik berubah lokasi tetapi beda koordinat tetap; bentuk dan ukuran tetap.

Untuk melihat simetri, gambar potongan kertas bentuk segitiga sama kaki; lipat di sumbu tengah. Jika batas dan interior dari kedua bagian tepat berimpit, kita menduga simetri. Pengamatan ini bukan bukti bahwa benda alam benar-benar simetris; wajah, bunga dan kristal hanya model pendekatan. Definisi geometris berikut akan memungkinkan bukti, bukan sekadar dugaan visual.

**Eksperimen 10.1.** Gambar dua titik A dan B di atas garis horizontal L (seperti dua tempat penyimpanan dan tepi saluran). Pilih titik X pada L, ukur panjang AX+XB. Ulangi pada lima kandidat berbeda. Jangan anggap kandidat dengan pengukuran terkecil pasti global minimum; §4 membuktikan titik optimal dengan refleksi dan ketaksamaan segitiga. Catat skala gambar dan galat penggaris.

## 2. Pemetaan, citra, kesetaraan dan simetri garis

Pemetaan bidang ke bidang ditulis F:R²→R². Setiap P di bidang harus mempunyai tepat satu F(P) di bidang. Notasi P↦P' menjelaskan aksi, F(P)=P' menyatakan nilai.

- F(x,y)=(x+2,y−1) berlaku untuk semua input real dan tepat satu output.
- G(x,y)=(0,3) fungsi konstan. Semua input memiliki citra sama; bukan pelanggaran definisi.
- H(x,y)=(x,0) proyeksi tegak lurus ke sumbu x. Dua titik dengan x sama dapat bercitra sama.
- Aturan “beri titik mana pun dengan jarak 1 dari P” bukan pemetaan tanpa aturan pemilihan yang unik. Banyak output mungkin.
- R(x,y)=(1/x,y) hanya fungsi pada x≠0; bukan pemetaan seluruh bidang ke bidang kecuali nilai untuk x=0 ditentukan.

Untuk himpunan S, citra F(S)={F(P):P∈S}. Titik tetap F(P)=P berbeda dari himpunan invarian F(S)=S. Misalnya rotasi seperempat putaran bujur sangkar tentang pusatnya mengirim sudut-sudut ke sudut lain; himpunan bujur sangkar invarian, tetapi titik sudut tidak tetap. Definisi pemetaan tidak mewajibkan semua titik kodomain tercapai (surjektif) atau citra titik berbeda berbeda (injektif); kedua kata ini akan dipelajari sistematis dalam teori fungsi. Konstan bukan injektif, identitas memenuhi kedua properti.

Dua pemetaan F,G dengan domain dan kodomain sama disebut **sama jika dan hanya jika** F(P)=G(P) untuk setiap P. Ini kesetaraan nilai, bukan kemiripan simbol; deskripsi berlainan dapat memberi fungsi sama. Untuk menolak kesamaan cukup satu titik saksi; membuktikan kesamaan memerlukan argumen semua titik.

Sumbu simetri L untuk S ialah garis sehingga R_L(S)=S. Artinya setiap titik dari S mempunyai citra refleksi di S, dan karena R_L merupakan invers sendiri, syarat itu juga memastikan cakupan tepat seluruh S. Tidak semua titik dalam S berada di L; yang harus sama ialah himpunan.

Eksperimen dengan huruf harus menyebut model font: buat huruf balok tanpa serif, lebar goresan konsisten. H mempunyai sumbu vertikal dan horizontal; E horizontal bila ruas atas/bawah sama panjang, M vertikal, O ideal berbentuk elips mempunyai dua, jika lingkaran mempunyai tak terhingga. Tulisan dengan urutan simbol terbalik sama disebut palindrom; tetapi untuk pencerminan pada sumbu vertikal, urutan **dan setiap bentuk simbol** harus cocok. Contoh ideal “OTTO” simetri vertikal (O dan T sendiri simetri vertikal), “RADAR” palindrom tetapi R,D tidak simetri vertikal dalam font biasa; “TOO” huruf simetris tetapi urutan berbeda. Huruf ideal O berbentuk lingkaran memiliki sumbu melalui semua diameter, sedangkan logo font tidak harus demikian.

Geometri reguler: segitiga sama sisi memiliki 3 sumbu, persegi 4, pentagon beraturan 5, hexagon beraturan 6, poligon beraturan n sisi memiliki n. Alasannya setiap refleksi yang mempertahankan poligon harus memetakan titik pusat ke dirinya (pusat unik lingkar luar). Sumbu harus melalui pusat; untuk n ganjil setiap sumbu melewati satu vertex dan midpoint sisi berhadapan, n genap separuh melewati dua vertex opposite, separuh dua midpoint sisi opposite. Masing-masing memenuhi kestabilan posisi sudut yang berjarak 360/n. Tidak ada sumbu lain karena vertex harus dipetakan tepat ke vertex; setelah indeks citra satu vertex ditentukan, garis sumbu unik. Bujur sangkar mempunyai dua sumbu diagonal dan dua garis melalui midpoint sisi. Persegi panjang nonpersegi dua saja. Jajargenjang miring yang bukan rhombus/rectangle umumnya nol; contoh (0,0),(4,0),(5,2),(1,2) tidak memiliki refleksi diri karena panjang sisinya 4 dan √5 berbeda; sumbu yang memetakan sisi panjang ke sisi panjang harus tegak lurus atau sejajar sisi panjang, dan keduanya gagal pada pergeseran x=1.

**Eksperimen simetri.** Ambil bentuk setengah segiempat yang dibatasi titik (0,0),(2,1),(3,3),(0,4); lengkapi terhadap x=0 dengan (−2,1),(−3,3). Buat pola tinta abstrak dari dua set titik yang dipasangkan demikian. Sumber R8 menghubungkan pola simetris dengan historis inkblot psikologi; simetri adalah ciri geometri, **bukan bukti validitas diagnosis**. R8 juga mengusulkan bacaan George Gamow *One, Two, Three... Infinity* untuk pertanyaan simetri ruang; dalam bab ini kita batasi pada model terdefinisi dan tidak mengklaim membaca buku tambahan tersebut.

## 3. Refleksi melalui garis: konstruksi dan aljabar

Diberikan garis L. Untuk titik P di luar L, tarik garis K melalui P tegak lurus L; karena proyeksi tegak lurus unik, L dan K bertemu di H. Definisikan P' pada K di sisi berlawanan dari H dengan d(H,P')=d(H,P). Ini tunggal; jika P∈L, P'=P. Tuliskan R_L(P)=P'. Secara ekuivalen L merupakan mediatriks PP' bila P≠P'. Jika P=P', kita tidak menyebut ruas nol memiliki mediatriks unik; syaratnya P∈L.

**Konstruksi jangka-penggaris.** Gunakan konstruksi Bab 7.1 untuk garis K tegak lurus; pusat jangka H dengan radius HP; ambil perpotongan lingkaran dengan K yang bukan P. Refleksi seluruh figur dilakukan dengan memetakan setiap titik, bukan hanya vertex tanpa alasan. Mengapa memetakan verteks cukup untuk sebuah poligon? Rumus koordinat di bawah bersifat affine: citra parameter ruas adalah parameter ruas antara citra ujung. Bukti ini menutup pertanyaan klasik “mungkinkah citra ruas menjadi lengkung?”

Refleksi pada sumbu: R_x(x,y)=(x,−y), R_y(x,y)=(−x,y). Dari midpoints dan garis normal, refleksi x=c ialah (2c−x,y), refleksi y=c ialah (x,2c−y). Pada y=x menjadi (y,x); pada y=−x menjadi (−y,−x). Semua berlaku untuk tanda apa pun dan titik di sumbu tetap. Dalam R³, refleksi pada bidang xy ialah (x,y,−z), pada xz ialah (x,−y,z), pada yz ialah (−x,y,z), karena hanya komponen perpendicular bidang berubah tanda.

![Refleksi tegak lurus dan konstruksi](assets/reflection-transform.svg)

**Rumus garis sembarang.** Misalkan L: N·X=k, N=(a,b)≠0. Kaki proyeksi H=P−sN dengan s=(N·P−k)/(N·N). Periksa N·H=k; P−H=sN perpendicular L. Maka

```math
R_L(P)=P-2\frac{N\cdot P-k}{N\cdot N}N.
```

Contoh L:x+2y=5, P=(4,3). N·P=10, k=5, N·N=5. s=1, H=(3,1), P'=(2,−1). Midpoint P,P'=(3,1), benar memenuhi x+2y=5. Vektor P−P'=(2,4) sejajar N; jarak HP=HP'=√5. Coba titik P=(1,2) yang sudah pada L: s=0, P' tetap.

Titik tetap persis L: dari R_L(P)=P berarti sN=0, N≠0 sehingga s=0, N·P=k; sebaliknya langsung. Refleksi dua kali memberi P kembali, karena s berubah tanda setelah refleksi. Untuk setiap Q∈L, PHQ dan P'HQ sama kaki dan siku-siku, sehingga d(P,Q)=d(P',Q); jika Q=H atau P∈L kesamaan langsung.

Bukti untuk dua titik bebas P,Q: tulis W=P−Q. Selisih citra =W−2cN, c=(W·N)/(N·N). Kuadrat normanya

```math
|W-2cN|^2=|W|^2-4c(W\cdot N)+4c^2|N|^2=|W|^2.
```

Akar nonnegatif keduanya sama. Alternatif: pisahkan komponen W paralel L dan normal, refleksi hanya membalik komponen normal. Ketegaklurusan dan Pythagoras menjamin norma tetap. Ini bukti jarak, bukan asumsi gambar.

Untuk ruas P+t(Q−P), 0≤t≤1, substitusi rumus:

```math
R_L(P+t(Q-P))=R_L(P)+t(R_L(Q)-R_L(P)).
```

Rentang t tetap; karena refleksi invers sendiri, citra seluruh ruas tepat ruas antara citra ujung. Demikian pula sinar dan garis, menggunakan domain t sesuai.

Misal garis x=5, refleksi pada x-axis tetap (5,−y) semua y; pada y-axis menjadi x=−5. Perhatikan perbedaan transformasi himpunan/individual point. Pada R³ titik (2,−3,4) dipantulkan pada yz menjadi (−2,−3,4), tidak mengubah y,z.

**Konstruksi penggaris lurus saja dengan pasangan diketahui.** Diberikan L dan X'=R_L(X) dengan X di luar L. Ingin R_L(Y), tanpa mengukur panjang. Dalam posisi umum M=XY∩L dan K=X'Y∩L ada dan berbeda. Karena M,K tetap, citra garis XY adalah X'M dan citra garis X'Y adalah XK. Tarik kedua garis; perpotongannya ialah Y'. Jika Y∈L atau Y=X/X', jawab langsung. Jika Y berada di garis XX' atau suatu garis paralel L sehingga konstruksi gagal, pilih titik bantu Z di luar semua garis degenerat yang terbatas; temukan Z' dengan langkah umum, lalu pakai pasangan Z,Z'. Bukti citra garis telah diberikan; tidak mengasumsikan jangka tersembunyi. Model sumber p335 memakai posisi umum itu.

## 4. Jarak terpendek melalui batas: refleksi sebagai pembuktian

Misalkan A dan B ada pada sisi yang sama dari garis L; tujuan mencari X∈L sehingga d(A,X)+d(X,B) minimum. Bentuk A'=R_L(A). Untuk setiap X∈L, d(A,X)=d(A',X). Maka

```math
d(A,X)+d(X,B)=d(A',X)+d(X,B)\ge d(A',B).
```

Ketaksamaan segitiga memberi batas bawah. Karena A',B berada di sisi berlawanan, ruas A'B memotong L tepat sekali, di X*. Di sana kesamaan berlaku. Untuk X lain ketaksamaan ketat karena titik X tidak di ruas A'B. Jika satu titik di L, optimum dapat di titik itu; jika keduanya di L, setiap titik di ruas AB optimum. Jika A dan B berlawanan sisi sejak awal, gunakan ruas AB, bukan pencerminan artifisial.

Contoh L:y=0, A=(1,3), B=(9,5). A'=(1,−3). Ruas A'+t(B−A')=(1+8t,−3+8t). y=0 pada t=3/8, maka X*=(4,0). Panjang minimum √(8²+8²)=8√2. Ukur AX*=√18=3√2, X*B=√50=5√2. Untuk titik alternatif Y=(5,0), AY=5, BY=√41; jumlah >8√2 (tanpa perlu mengandalkan desimal). Pada model saluran/terminal atau dua rumah dengan sambungan bersama di satu garis, asumsi panjang lurus sama dengan biaya per satuan panjang dan tidak ada rintangan; bila biaya/tanah berbeda atau garis dibatasi interval, optimum dapat berbeda.

Dua garis L1,L2 dan titik A,B dengan jalur A→X∈L1→Y∈L2→B. Pantulkan A terhadap L1 menjadi A' dan B terhadap L2 menjadi B'. Untuk setiap X,Y:

```math
d(A,X)+d(X,Y)+d(Y,B)=d(A',X)+d(X,Y)+d(Y,B')\ge d(A',B').
```

Jika ruas A'B' memotong L1 lalu L2 dalam urutan yang tepat, titik potong X*,Y* mencapai batas bawah. Jika tidak, resep garis-potong tidak memberi lintasan feasible; perlu optimisasi dengan kendala sebenarnya. Contoh L1:y=−2, L2:y=4, A=(0,1), B=(12,2). A'=(0,−5), B'=(12,6). Ruas parameter t memotong L1 pada 3/11, L2 pada 9/11, X*=(36/11,−2), Y*=(108/11,4). Minimum √(12²+11²)=√265. Ini bukti model dua pantulan; bukan sekadar “ambil jalan yang terlihat lurus”.

## 5. Refleksi melalui titik, dilatasi dan titik tetap

Untuk pusat C, refleksi titik S_C mengasosiasikan P' pada garis CP di arah berlawanan dengan CP dan jarak sama. Dengan vektor perpindahan, C menjadi midpoint:

```math
C=(P+P')/2,\quad S_C(P)=2C-P.
```

P=C tetap. Koordinat origin: S_O(x,y)=(−x,−y), di R³ semua tiga tanda berbalik. Rangkaian contoh C=(2,−1), P=(5,3): P'=(−1,−5), midpoint (2,−1). Pemetaan ini invers sendiri; S_C(P)−S_C(Q)=−(P−Q) →jarak tetap. Satu titik tetap C; bukan setiap titik garis melalui C.

Untuk rectangle dengan verteks A=(0,0),B=(6,0),C=(6,2),D=(0,2), pusat M=(3,1): S_M(A)=C, S_M(B)=D, jadi himpunan rectangle tetap. Refleksi melalui A sendiri: (0,0),(−6,0),(−6,−2),(0,−2), hanya verteks A sama lokasi. Melalui pusat luar O=(−2,1): verteks berubah lagi dengan 2O−P. Sisi AB menjadi CD (urutan bisa terbalik) karena parameter ruas dipertahankan; tidak perlu mengasumsikan gambar. Citra garis x=4 melalui origin adalah x=−4, setiap y berubah tanda.

Dilatasi relatif C dengan faktor r>0, D_{C,r}(P)=C+r(P−C). P'=P iff (r−1)(P−C)=0; jika r=1 semua, selain itu hanya C. R1 §6.1 memakai faktor positif, Bab 8.3 telah memperluas r=0 (konstan C) dan r<0 (refleksi pusat dikombinasikan skala). Titik P=C didefinisikan langsung, karena sinar CP tidak unik. Contoh C=(1,2),P=(5,−1): r=2 memberi (9,−4), r=1/2 memberi (3,1/2), r=0 memberi C. Ukuran panjang faktor |r|; luas r². Tidak semua transformasi isometri. 

## 6. Rotasi dan sudut berorientasi

Tetapkan pusat C dan sudut real θ dalam derajat. Putaran positif berlawanan arah jarum jam di bidang standar sumbu x ke kanan, y ke atas; putaran negatif searah. Untuk P≠C, pilih titik P' pada lingkaran berpusat C berjari-jari d(C,P), dengan perpindahan arah radial sebesar θ modulo 360°. Untuk P=C, definisikan P'=C. Notasinya G_{C,θ}; jika pusat sudah tetap, G_θ.

Pembedaan penting: sudut geometris tak berorientasi antara dua sinar biasanya 0–180°, sedangkan **sudut rotasi** merupakan perpindahan berorientasi, boleh lebih 180°, negatif, hingga banyak siklus. Jadi ukuran sudut kecil ∠PCP' saja tidak membedakan G_90 dan G_270. Pilihan arah dan posisi modulo satu putaran melengkapi definisi.

Untuk setiap real θ, pembagian oleh 360 memberi n∈Z dan w∈[0,360) dengan θ=360n+w. Cara mencari n ialah mengambil floor θ/360 (bilangan bulat terbesar ≤θ/360), lalu w=θ−360n. Bukti batas 0≤w<360: n≤θ/360<n+1, kalikan 360 dan kurangi 360n. Keunikan: jika θ=360m+v dengan 0≤v<360, maka w−v=360(m−n); karena |w−v|<360, satu-satunya kelipatan 360 mungkin 0, sehingga w=v, m=n.

Contoh θ=−810: n=−3, w=270. Maka G_{−810}=G_{270}. θ=925: n=2,w=205; θ=−9.5: n=−1,w=350.5. G_{360}=G_0=I, G_{−180}=G_180=S_C. Perlu dipahami: pemetaan akhir rotasi 360° sama dengan identitas, **proses fisik selama putaran** mungkin berbeda. Fungsi akhir tidak menyimpan lintasan waktu. Untuk pusat yang sama:

```math
G_{C,\theta}=G_{C,\phi}\iff\theta-\phi\in360\mathbb Z.
```

Arah maju mengikuti modulo; arah balik, pilih P≠C, jika pencitraan radial sama maka selisih sudut berorientasi satu kelipatan putaran penuh.

Titik tetap selain pusat hanya ada bila rotasi identitas: untuk P≠C dan sudut sisa nonzero, arah radial berubah. Rotasi pusat lain pada sudut sama belum tentu sama, pusat merupakan bagian dari definisi.

![Rotasi arah positif dan negatif](assets/rotation-modulo.svg)

Untuk sudut 90°, gunakan simetri koordinat: v=(x,y), v'=(−y,x), dot 0, norma sama dan orientasi positif; 270° atau −90° memberi (y,−x), 180°⇒(−x,−y). Untuk pusat C, kurangi C dulu, putar perpindahan, tambah C. Sebagai jembatan, rotasi umum menggunakan kosinus dan sinus:

```math
Q_\theta(x,y)=(x\cos\theta-y\sin\theta,\;x\sin\theta+y\cos\theta).
```

Di sini cosθ,sinθ adalah koordinat titik pada lingkaran unit dari arah positif x dengan sudut θ; teori fungsi trigonometri akan dibangun kemudian. Kolom pertama adalah citra (1,0), kolom kedua adalah citra (0,1) setelah 90° tambahan. Linearitas rumus dapat dipahami melalui dekomposisi arah tegak lurus dan kesamaan proyeksi; bukti formal identitas trig dan representasi matriks disimpan di bab terkait. Untuk 45° dan 135°, gunakan √2/2 dari segitiga siku-siku sama kaki; untuk 30°,60°, gunakan rasio 30–60–90. Tidak perlu menghafal tabel sebelum memahami unit circle.

Contoh P=(3,−5) melalui O: G_90=(5,3), G_180=(−3,5), G_270=(−5,−3), G_0=P. Melalui C=(2,1), perpindahan P−C=(1,−6): G_{C,90}(P)=C+(6,1)=(8,2). Untuk P=(4,0), G_135(P)=(−2√2,2√2) dengan radius 4 dan kuadran II.

Rotasi polygon: petakan setiap vertex, kemudian hubungkan citra sisi. Misal segitiga siku (0,0),(2,0),(0,3) diputar 270° terhadap (1,1), hasil (0,2),(0,0),(3,2). Bentuk L gabungan dua persegi panjang juga diputar melalui titik-titik sudut. Untuk equilateral triangle dengan pusat salah satu vertex, rotasi 120° memindahkan dua vertex lainnya menurut arah yang ditetapkan, bukan berarti selalu berimpit dengan triangle asal (pusat simetri rotasi biasanya circumcenter).

Kongruensi himpunan tidak selalu mempertahankan correspondence berlabel. Triangle A=(4,3),B=(4,−3),C=(8,0) setelah refleksi y-axis menjadi A'=(−4,3),B'=(−4,−3),C'=(−8,0). Rotasi 180° origin mengirim A→B',B→A',C→C'; sebagai **himpunan** triangle cocok, tetapi label A tidak menuju A'. Jika diminta correspondence semua A→A',B→B' noncollinear, refleksi membalik orientasi sedangkan rotasi mempertahankan, jadi tidak ada rotasi yang menghasilkan correspondence itu. Penjelasan orientasi lengkap menggunakan determinan 2×2 nanti; dalam contoh cukup melihat urutan sudut.

Regular n-gon: pusat O, sudut putaran untuk vertex j→k berurutan berlawanan jarum jam ialah 360(k−j)/n modulo 360. Contoh octagon, vertex 1→4 memerlukan 135°; hexagon vertex 1→3 ialah 120°. Putaran sekitar vertex, bukan pusat, menggunakan sudut di vertex itu. Hexagon beraturan berjajar counterclockwise: ∠P1P2P3 interior=120°, dari arah P2→P1 ke P2→P3 adalah clockwise 120° (−120°≡240°). Sebaliknya label clockwise mengubah tanda. Radius P2P1=P2P3, sehingga rotasi ini memetakan vertex yang diminta. Tidak mengasumsikan pusat polygon sama dengan P2.

## 7. Translasi: dari vektor bebas ke aturan koordinat

Diberikan pasangan titik berurutan A,B, vektor terletak AB dengan komponen B−A menunjukkan jarak dan arah. Translasi T_AB mengirim P ke P' sehingga P'−P=B−A. Jika A≠B, PP' sejajar AB, arah dan panjangnya sama. Jika A=B, vektor nol tidak punya arah geometris, tetapi aturan menghasilkan identitas. Jelas:

```math
T_{AB}(P)=P+(B-A).
```

Pada gambar, AP P'B membentuk jajargenjang bila A,B,P noncollinear; jika collinear, bentuk degenerat tetapi persamaan tetap. Translasi T_BA memakai perpindahan kebalikan. T_AB(A)=B; T_BA(B)=A; T_AA=I. Untuk A=(1,−3),B=(4,2),P=(−2,5), v=(3,5), P'=(1,10). Jika T_v shorthand untuk translasi O→v, T_v(P)=P+v. Ini tidak menjumlahkan dua lokasi fisik tanpa arti; P dipandang sebagai koordinat relatif origin, v sebagai perpindahan.

![Translasi empat titik dan pola periodik](assets/translation-parallelogram.svg)

Eksperimen untuk memahami B−A: gambar O=(0,0),A=(2,−1),B=(5,3),D=B−A=(3,4). Urutkan O,A,B,D. Selisih D−O=B−A dan B−D=A−O, jadi sisi berhadapan paralel dan sama. Jika A,B collinear dengan O, parallelogram degenerat. Di sini AB dapat digeser ke OD tanpa mengubah vektor bebas; karena itu T_AB=T_{OD}. Ini memberikan koordinat translasi dengan asal mana pun.

Dua translasi sama iff B−A=D−C. Bukti: jika sama pada semua P, khusus P=O berikan kedua perpindahan sama. Jika perpindahan sama, rumus memberi output sama untuk setiap P. Contoh A=(1,2),B=(4,1),C=(−2,5),D=(1,4), kedua perpindahan (3,−1) →sama. T_BA tidak sama kecuali A=B, karena v=−v iff v=0. T_AB dapat sama dengan T_BC bila B midpoint AC. Komposisi pemetaan G∘F berarti kerjakan F dulu, G kemudian. Untuk translasi, T_w∘T_v(P)=P+v+w=T_{v+w}(P), sehingga urutan dua translasi bebas dan inversnya T_{−v}. Secara umum urutan transformasi tidak boleh diasumsikan bisa dipertukarkan. Invers F^{-1}, bila ada, mengembalikan tiap output ke input unik; syarat dan teori isometri umum berikutnya.

Bukti pelestarian jarak: T(P)−T(Q)=P+v−(Q+v)=P−Q; semua komponen beda sama. Bukti geometris: PP' dan QQ' parallellogram, panjang sama arah, sehingga PQ P'Q' yang diurutkan benar P,Q,Q',P' ialah jajargenjang; sisi PQ dan P'Q' sama. Jika collinear, gunakan ukuran koordinat satu dimensi. 

Contoh gambar segitiga (1,2),(−3,5),(4,−1) ditranslasi v=(−2,3): citra (−1,5),(−5,8),(2,2). Garis x=7 menjadi x=5, garis y=−4 menjadi y=−1. Lingkaran pusat (3,1),r=4 menjadi pusat (1,4),r=4 karena jarak tetap dan transformasi invers T_{−v}. Cakram pun demikian. Titik tetap: P+v=P iff v=0; translasi nonidentity tidak memiliki titik tetap. Translasi nol semua titik tetap.

Pola berulang tak terbatas, misalnya F={(x,y): y=sin(2πx/3)} memiliki simetri translasi (3,0). Tanpa trig: motif segitiga di interval [0,2] diulang untuk setiap kelipatan 4, himpunan semua salinan tetap jika ditranslasi v=(4,0). Batas pola yang berhingga **tidak** tetap di bawah translasi nonzero: titik dengan proyeksi maksimal di arah v akan berpindah keluar jika maksimum tersedia; jika bounded tapi maksimum tidak dicapai, supremum pun bergeser. Jadi gambar border finite hanya representasi motif tak berhingga, bukan invariant global. Dapat membuat dua pola: deretan berlian diselingi lingkaran berulang setiap 5 unit, dan gelombang zigzag berulang setiap 4 unit.

Simetri hukum fisika versus objek: R8 hlm. 351–352 merujuk Feynman, *The Character of Physical Law*, Bab 4, dan mengilustrasikan simetri translasi ruang/waktu serta rotasi. Inti konsep: jika model gaya dua objek hanya bergantung pada beda posisi, menggeser **keduanya dan semua kondisi relevan** dengan vektor sama tidak mengubah jarak dan persamaan model. Mengubah satu objek saja bukan transformasi konfigurasi lengkap. Rotasi harus mencakup lingkungan relevan, seperti arah gravitasi dalam model ayunan. Simetri hukum merupakan klaim tentang model/dunia yang diuji secara empiris, bukan akibat otomatis setiap figur tampak simetris. Kutipan buku tidak direproduksi, pembahasan ini adalah derivasi dari persamaan geometri dan interpretasi yang dibatasi model.

## 8. Rangkuman titik tetap dan latihan gabungan

| Pemetaan bidang | Titik tetap |
|---|---|
| I | seluruh bidang |
| Konstan ke C | hanya C |
| R_L | persis garis L |
| S_C | hanya C |
| G_{C,θ} bukan identitas | hanya C |
| G_{C,360k} | seluruh bidang |
| T_v,v≠0 | tidak ada |
| T_0 | seluruh bidang |
| D_{C,r},r≠1 | hanya C |
| D_{C,1} | seluruh bidang |
| Proyeksi ke L | persis L |

Tiga pemetaan orisinal: F(x,y)=(x+1,y), tidak tetap; G(x,y)=(x²,y), titik tetap x²=x ⇒ x∈{0,1}, yaitu dua garis; H(x,y)=(x,2y+1), titik tetap y=−1. Ketiganya memetakan setiap titik secara tunggal. G bukan injektif, misal x=±2 bercitra x'=4. Uji bersama segitiga P=(0,0),Q=(2,1),R=(−1,2): citra F=(1,0),(3,1),(0,2); G=(0,0),(4,1),(1,2); H=(0,1),(2,3),(−1,5). Ingat bahwa untuk G, menghubungkan tiga citra sudut dengan garis tidak otomatis memberi citra seluruh sisi, karena G non-affine (x²); misalnya midpoint PR berubah menjadi titik yang bukan midpoint citra P,R. Itu bukan kesalahan fungsi, hanya tidak memelihara parameter ruas.

Latihan campuran representatif: A=(2,3),B=(7,3); A'=R_x(A)=(2,−3); B'=T_AB(B)=(12,3); B''=G_{B,90}(B')=(7,8). d(A',B'')=√(5²+11²)=√146. Luas triangle AB''B' dari determinan (B''−A)=(5,5), (B'−A)=(10,0): |−50|/2=25. Sudut di B'' antara A−B''=(−5,−5) dan B'−B''=(5,−5): dot=−25+25=0, jadi 90°. Ini memperlihatkan bagaimana transformasi memberi titik, sementara jarak, area dan sudut diuji dengan alat bab sebelumnya.

## 9. Latihan bertingkat

1. Segitiga siku berkaki 3,4; dilatasi faktor 2. Cari hipotenusa, keliling, luas sebelum/sesudah.
2. Segitiga siku berkaki 6,8; dilatasi faktor 3. Cari hipotenusa, keliling, luas sebelum/sesudah.
3. Segitiga siku berkaki 9,12; dilatasi faktor 4. Cari hipotenusa, keliling, luas sebelum/sesudah.
4. Segitiga siku berkaki 12,16; dilatasi faktor 5. Cari hipotenusa, keliling, luas sebelum/sesudah.
5. Segitiga siku berkaki 15,20; dilatasi faktor 2. Cari hipotenusa, keliling, luas sebelum/sesudah.
6. Segitiga siku berkaki 18,24; dilatasi faktor 3. Cari hipotenusa, keliling, luas sebelum/sesudah.
7. Segitiga siku berkaki 21,28; dilatasi faktor 4. Cari hipotenusa, keliling, luas sebelum/sesudah.
8. Segitiga siku berkaki 24,32; dilatasi faktor 5. Cari hipotenusa, keliling, luas sebelum/sesudah.
9. Refleksikan P=(-5, -2) terhadap sumbu x, sumbu y, x=-3, y=-3 secara terpisah.
10. Refleksikan P=(-4, -1) terhadap sumbu x, sumbu y, x=-2, y=-2 secara terpisah.
11. Refleksikan P=(-3, 0) terhadap sumbu x, sumbu y, x=-1, y=-1 secara terpisah.
12. Refleksikan P=(-2, 1) terhadap sumbu x, sumbu y, x=0, y=0 secara terpisah.
13. Refleksikan P=(-1, -2) terhadap sumbu x, sumbu y, x=1, y=1 secara terpisah.
14. Refleksikan P=(0, -1) terhadap sumbu x, sumbu y, x=2, y=2 secara terpisah.
15. Refleksikan P=(1, 0) terhadap sumbu x, sumbu y, x=3, y=3 secara terpisah.
16. Refleksikan P=(2, 1) terhadap sumbu x, sumbu y, x=4, y=4 secara terpisah.
17. Refleksikan P=(3, -2) terhadap sumbu x, sumbu y, x=5, y=5 secara terpisah.
18. Refleksikan P=(4, -1) terhadap sumbu x, sumbu y, x=6, y=6 secara terpisah.
19. Refleksi P=(-6, -3) pada garis 1x+(-2)y=-5; cari kaki H dan citra.
20. Refleksi P=(-5, -2) pada garis 2x+(-1)y=-4; cari kaki H dan citra.
21. Refleksi P=(-4, -1) pada garis 3x+(0)y=-3; cari kaki H dan citra.
22. Refleksi P=(-3, 0) pada garis 1x+(1)y=-2; cari kaki H dan citra.
23. Refleksi P=(-2, 1) pada garis 2x+(-2)y=-1; cari kaki H dan citra.
24. Refleksi P=(-1, 2) pada garis 3x+(-1)y=0; cari kaki H dan citra.
25. Refleksi P=(0, 3) pada garis 1x+(0)y=1; cari kaki H dan citra.
26. Refleksi P=(1, -3) pada garis 2x+(1)y=2; cari kaki H dan citra.
27. Refleksi P=(2, -2) pada garis 3x+(-2)y=3; cari kaki H dan citra.
28. Refleksi P=(3, -1) pada garis 1x+(-1)y=4; cari kaki H dan citra.
29. Refleksi P=(4, 0) pada garis 2x+(0)y=5; cari kaki H dan citra.
30. Refleksi P=(5, 1) pada garis 3x+(1)y=6; cari kaki H dan citra.
31. P=(-4, -2, 3). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
32. P=(-3, -1, 2). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
33. P=(-2, 0, 1). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
34. P=(-1, 1, 0). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
35. P=(0, -2, -1). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
36. P=(1, -1, -2). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
37. P=(2, 0, 3). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
38. P=(3, 1, 2). Refleksikan melalui bidang xy,xz,yz dan origin secara terpisah.
39. Refleksi (-4, 2) melalui pusat (0, 2); buktikan pusat midpoint.
40. Refleksi (-3, 1) melalui pusat (1, 1); buktikan pusat midpoint.
41. Refleksi (-2, 0) melalui pusat (2, 0); buktikan pusat midpoint.
42. Refleksi (-1, -1) melalui pusat (0, 2); buktikan pusat midpoint.
43. Refleksi (0, -2) melalui pusat (1, 1); buktikan pusat midpoint.
44. Refleksi (1, 2) melalui pusat (2, 0); buktikan pusat midpoint.
45. Refleksi (2, 1) melalui pusat (0, 2); buktikan pusat midpoint.
46. Refleksi (3, 0) melalui pusat (1, 1); buktikan pusat midpoint.
47. Tuliskan -1035°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
48. Tuliskan -680°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
49. Tuliskan -365.5°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
50. Tuliskan -0.5°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
51. Tuliskan 0°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
52. Tuliskan 359.75°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
53. Tuliskan 460°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
54. Tuliskan 825°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
55. Tuliskan 1445°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
56. Tuliskan 3630°=360k+w, 0≤w<360; beri arti dan sketsa arah akhir.
57. Putar P=(-5, 4) sekitar C=(0, 1) sebesar 90°,180°,−90°,360° masing-masing.
58. Putar P=(-4, 3) sekitar C=(1, 0) sebesar 90°,180°,−90°,360° masing-masing.
59. Putar P=(-3, 2) sekitar C=(2, -1) sebesar 90°,180°,−90°,360° masing-masing.
60. Putar P=(-2, 1) sekitar C=(0, -2) sebesar 90°,180°,−90°,360° masing-masing.
61. Putar P=(-1, 0) sekitar C=(1, 1) sebesar 90°,180°,−90°,360° masing-masing.
62. Putar P=(0, -1) sekitar C=(2, 0) sebesar 90°,180°,−90°,360° masing-masing.
63. Putar P=(1, -2) sekitar C=(0, -1) sebesar 90°,180°,−90°,360° masing-masing.
64. Putar P=(2, 4) sekitar C=(1, -2) sebesar 90°,180°,−90°,360° masing-masing.
65. Putar P=(3, 3) sekitar C=(2, 1) sebesar 90°,180°,−90°,360° masing-masing.
66. Putar P=(4, 2) sekitar C=(0, 0) sebesar 90°,180°,−90°,360° masing-masing.
67. Putar P=(5, 1) sekitar C=(1, -1) sebesar 90°,180°,−90°,360° masing-masing.
68. Putar P=(6, 0) sekitar C=(2, -2) sebesar 90°,180°,−90°,360° masing-masing.
69. Poligon beraturan 5 sisi dengan label positif. Sudut rotasi pusat vertex 1→3; berapa sumbu refleksi?
70. Poligon beraturan 6 sisi dengan label positif. Sudut rotasi pusat vertex 2→4; berapa sumbu refleksi?
71. Poligon beraturan 7 sisi dengan label positif. Sudut rotasi pusat vertex 3→5; berapa sumbu refleksi?
72. Poligon beraturan 8 sisi dengan label positif. Sudut rotasi pusat vertex 1→3; berapa sumbu refleksi?
73. Poligon beraturan 9 sisi dengan label positif. Sudut rotasi pusat vertex 2→4; berapa sumbu refleksi?
74. Poligon beraturan 10 sisi dengan label positif. Sudut rotasi pusat vertex 3→5; berapa sumbu refleksi?
75. Poligon beraturan 11 sisi dengan label positif. Sudut rotasi pusat vertex 1→3; berapa sumbu refleksi?
76. Poligon beraturan 12 sisi dengan label positif. Sudut rotasi pusat vertex 2→4; berapa sumbu refleksi?
77. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(-6, 0), B=(2, 0), P=(-2, 4).
78. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(-5, 1), B=(3, -1), P=(-1, 3).
79. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(-4, 2), B=(4, -2), P=(0, 2).
80. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(-3, 3), B=(5, -3), P=(-2, 1).
81. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(-2, 0), B=(6, -4), P=(-1, 0).
82. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(-1, 1), B=(2, -5), P=(0, -1).
83. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(0, 2), B=(3, -6), P=(-2, 4).
84. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(1, 3), B=(4, 0), P=(-1, 3).
85. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(2, 0), B=(5, -1), P=(0, 2).
86. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(3, 1), B=(6, -2), P=(-2, 1).
87. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(4, 2), B=(2, -3), P=(-1, 0).
88. Cari T_AB(P), T_BA(P), T_AB(A) untuk A=(5, 3), B=(3, -4), P=(0, -1).
89. Apakah T_AB=T_CD untuk A=(-2, 0), B=(-3, 2), C=(0, 0), D=(0, 1)?
90. Apakah T_AB=T_CD untuk A=(-1, 1), B=(-2, 1), C=(-1, 1), D=(-2, 1)?
91. Apakah T_AB=T_CD untuk A=(0, 2), B=(-1, 0), C=(-2, 2), D=(-2, -1)?
92. Apakah T_AB=T_CD untuk A=(1, 3), B=(0, -1), C=(-3, 0), D=(-4, -4)?
93. Apakah T_AB=T_CD untuk A=(-2, 4), B=(1, -2), C=(-4, 1), D=(0, -6)?
94. Apakah T_AB=T_CD untuk A=(-1, 5), B=(2, -3), C=(-5, 2), D=(-2, -6)?
95. Apakah T_AB=T_CD untuk A=(0, 6), B=(3, -4), C=(-6, 0), D=(-2, -11)?
96. Apakah T_AB=T_CD untuk A=(1, 0), B=(4, 2), C=(-7, 1), D=(-4, 3)?
97. Apakah T_AB=T_CD untuk A=(-2, 1), B=(5, 1), C=(-8, 2), D=(0, 1)?
98. Apakah T_AB=T_CD untuk A=(-1, 2), B=(6, 0), C=(-9, 0), D=(-2, -2)?
99. Apakah T_AB=T_CD untuk A=(0, 3), B=(7, -1), C=(-10, 1), D=(-2, -4)?
100. Apakah T_AB=T_CD untuk A=(1, 4), B=(8, -2), C=(-11, 2), D=(-4, -4)?
101. Translasi v=(-1, -2) terhadap lingkaran pusat (-4, 5) radius 2; garis x=2 dan y=-3; serta titik (2, -3).
102. Translasi v=(0, -1) terhadap lingkaran pusat (-3, 4) radius 3; garis x=3 dan y=-2; serta titik (3, -2).
103. Translasi v=(1, 0) terhadap lingkaran pusat (-2, 3) radius 4; garis x=4 dan y=-1; serta titik (4, -1).
104. Translasi v=(-1, 1) terhadap lingkaran pusat (-1, 2) radius 2; garis x=5 dan y=0; serta titik (5, 0).
105. Translasi v=(0, 2) terhadap lingkaran pusat (0, 1) radius 3; garis x=2 dan y=1; serta titik (2, 1).
106. Translasi v=(1, -2) terhadap lingkaran pusat (1, 5) radius 4; garis x=3 dan y=2; serta titik (3, 2).
107. Translasi v=(-1, -1) terhadap lingkaran pusat (2, 4) radius 2; garis x=4 dan y=3; serta titik (4, 3).
108. Translasi v=(0, 0) terhadap lingkaran pusat (3, 3) radius 3; garis x=5 dan y=4; serta titik (5, 4).
109. Dua titik (-2,1), (6,3) di atas y=0; cari X optimum dan panjang total.
110. Dua titik (-1,2), (8,4) di atas y=0; cari X optimum dan panjang total.
111. Dua titik (0,3), (10,5) di atas y=0; cari X optimum dan panjang total.
112. Dua titik (1,4), (12,6) di atas y=0; cari X optimum dan panjang total.
113. Dua titik (2,5), (14,7) di atas y=0; cari X optimum dan panjang total.
114. Dua titik (3,6), (16,8) di atas y=0; cari X optimum dan panjang total.
115. Dua titik (4,7), (18,9) di atas y=0; cari X optimum dan panjang total.
116. Dua titik (5,8), (20,10) di atas y=0; cari X optimum dan panjang total.
117. Tentukan simetri huruf ideal H, T, E, O berbentuk lingkaran.
118. Apakah palindrom selalu simetris terhadap garis vertikal?
119. Buat dua palindrom sekaligus simetris optik dalam font blok ideal.
120. Gambar setengah polygon [(0,0),(2,1),(3,2),(0,4)] dan lengkapi terhadap x=0.
121. Buat contoh quadrilateral tanpa simetri garis.
122. Buktikan sumbu simetri n-gon reguler ada n.
123. Apa beda pola inkblot simetri dengan inferensi klinis?
124. Pilih satu objek nyata nyaris simetris, jelaskan cara menguji.
125. Apakah aturan 'pilih titik pada lingkaran radius 2 dari P' merupakan mapping?
126. Apakah F:R²→R² dengan F(x,y)=(x²,y) injektif dan apa fixed set?
127. Bedakan F(P)=P dengan F(S)=S.
128. Bukti R_L dua kali identitas.
129. Rumus R_L dalam terminologi mediatriks.
130. Buktikan d(P,Q)=d(R_L(P),Q) jika Q∈L.
131. Bagaimana menentukan R_L(Y) hanya straightedge jika pasangan X,X' sudah ada?
132. Mengapa refleksi citra garis tidak bisa melengkung?
133. Garis x=9 direfleksi dalam x-axis dan y-axis.
134. Buktikan rumus S_C melalui midpoint dan titik tetap.
135. Refleksi rectangle (1,0),(5,0),(5,2),(1,2) pada midpoint.
136. Bukti G_180=S_C untuk semua titik.
137. Rotasi sudut φ bukan kelipatan 360 memiliki fixed point apa?
138. Perbedaan G_0 dan G_360 jika dilihat sebagai mapping dan sebagai gerak.
139. Buktikan Gθ=Gφ iff θ−φ kelipatan 360 (pusat sama).
140. Rotasi hexagon berlabel CCW dari P1 ke P3 sekitar P2, pilih sudut berorientasi.
141. Dua triangle cermin mempunyai bentuk sama. Kapan rotasi dapat memetakan himpunan tetapi bukan label?
142. Buktikan translasi melalui vektor AB sama dengan translasi O(B−A).
143. Buktikan translasi mempertahankan jarak tanpa visual.
144. Buat dua motif simetri translasi tak terbatas, dan jelaskan batas.
145. Berikan fixed set bagi konstan, identitas, proyeksi x-axis, dilatasi r=1 dan r=2.
146. Bukti minimal jalur A→L→B bagi A,B sisi sama dengan refleksi.
147. Jika kedua titik A,B berada di garis L, apakah minimizer unik?
148. A=(0,1), B=(8,2), L1:y=−3,L2:y=5. Cari shortest A→L1→L2→B.
149. Jelaskan simetri translasi hukum jarak model dua objek.
150. Apakah F(x,y)=(x²,y) memetakan ruas sembarang ke ruas?

## 10. Pembahasan latihan

1. Hipotenusa 5→10; keliling 12→24; luas 6→24.
2. Hipotenusa 10→30; keliling 24→72; luas 24→216.
3. Hipotenusa 15→60; keliling 36→144; luas 54→864.
4. Hipotenusa 20→100; keliling 48→240; luas 96→2400.
5. Hipotenusa 25→50; keliling 60→120; luas 150→600.
6. Hipotenusa 30→90; keliling 72→216; luas 216→1944.
7. Hipotenusa 35→140; keliling 84→336; luas 294→4704.
8. Hipotenusa 40→200; keliling 96→480; luas 384→9600.
9. Berturut-turut (-5, 2), (5, -2), (-1, -2), (-5, -4).
10. Berturut-turut (-4, 1), (4, -1), (0, -1), (-4, -3).
11. Berturut-turut (-3, 0), (3, 0), (1, 0), (-3, -2).
12. Berturut-turut (-2, -1), (2, 1), (2, 1), (-2, -1).
13. Berturut-turut (-1, 2), (1, -2), (3, -2), (-1, 4).
14. Berturut-turut (0, 1), (0, -1), (4, -1), (0, 5).
15. Berturut-turut (1, 0), (-1, 0), (5, 0), (1, 6).
16. Berturut-turut (2, -1), (-2, 1), (6, 1), (2, 7).
17. Berturut-turut (3, 2), (-3, -2), (7, -2), (3, 12).
18. Berturut-turut (4, 1), (-4, -1), (8, -1), (4, 13).
19. s=1, H=(-7, -1), P'=(-8, 1).
20. s=-4/5, H=(-17/5, -14/5), P'=(-9/5, -18/5).
21. s=-1, H=(-1, -1), P'=(2, -1).
22. s=-1/2, H=(-5/2, 1/2), P'=(-2, 1).
23. s=-5/8, H=(-3/4, -1/4), P'=(1/2, -3/2).
24. s=-1/2, H=(1/2, 3/2), P'=(2, 1).
25. s=-1, H=(1, 3), P'=(2, 3).
26. s=-3/5, H=(11/5, -12/5), P'=(17/5, -9/5).
27. s=7/13, H=(5/13, -12/13), P'=(-16/13, 2/13).
28. s=0, H=(3, -1), P'=(3, -1).
29. s=3/4, H=(5/2, 0), P'=(1, 0).
30. s=1, H=(2, 0), P'=(-1, -1).
31. (-4, -2, -3); (-4, 2, 3); (4, -2, 3); (4, 2, -3).
32. (-3, -1, -2); (-3, 1, 2); (3, -1, 2); (3, 1, -2).
33. (-2, 0, -1); (-2, 0, 1); (2, 0, 1); (2, 0, -1).
34. (-1, 1, 0); (-1, -1, 0); (1, 1, 0); (1, -1, 0).
35. (0, -2, 1); (0, 2, -1); (0, -2, -1); (0, 2, 1).
36. (1, -1, 2); (1, 1, -2); (-1, -1, -2); (-1, 1, 2).
37. (2, 0, -3); (2, 0, 3); (-2, 0, 3); (-2, 0, -3).
38. (3, 1, -2); (3, -1, 2); (-3, 1, 2); (-3, -1, -2).
39. (4, 2); rata-rata pasangan koordinat = (0, 2).
40. (5, 1); rata-rata pasangan koordinat = (1, 1).
41. (6, 0); rata-rata pasangan koordinat = (2, 0).
42. (1, 5); rata-rata pasangan koordinat = (0, 2).
43. (2, 4); rata-rata pasangan koordinat = (1, 1).
44. (3, -2); rata-rata pasangan koordinat = (2, 0).
45. (-2, 3); rata-rata pasangan koordinat = (0, 2).
46. (-1, 2); rata-rata pasangan koordinat = (1, 1).
47. k=-3, w=45°, G_-1035=G_45; plot w dari arah awal dengan orientasi positif.
48. k=-2, w=40°, G_-680=G_40; plot w dari arah awal dengan orientasi positif.
49. k=-2, w=354.5°, G_-365.5=G_354.5; plot w dari arah awal dengan orientasi positif.
50. k=-1, w=359.5°, G_-0.5=G_359.5; plot w dari arah awal dengan orientasi positif.
51. k=0, w=0°, G_0=G_0; plot w dari arah awal dengan orientasi positif.
52. k=0, w=359.75°, G_359.75=G_359.75; plot w dari arah awal dengan orientasi positif.
53. k=1, w=100°, G_460=G_100; plot w dari arah awal dengan orientasi positif.
54. k=2, w=105°, G_825=G_105; plot w dari arah awal dengan orientasi positif.
55. k=4, w=5°, G_1445=G_5; plot w dari arah awal dengan orientasi positif.
56. k=10, w=30°, G_3630=G_30; plot w dari arah awal dengan orientasi positif.
57. (-3, -4), (5, -2), (3, 6), (-5, 4).
58. (-2, -5), (6, -3), (4, 5), (-4, 3).
59. (-1, -6), (7, -4), (5, 4), (-3, 2).
60. (-3, -4), (2, -5), (3, 0), (-2, 1).
61. (2, -1), (3, 2), (0, 3), (-1, 0).
62. (3, -2), (4, 1), (1, 2), (0, -1).
63. (1, 0), (-1, 0), (-1, -2), (1, -2).
64. (-5, -1), (0, -8), (7, -3), (2, 4).
65. (0, 2), (1, -1), (4, 0), (3, 3).
66. (-2, 4), (-4, -2), (2, -4), (4, 2).
67. (-1, 3), (-3, -3), (3, -5), (5, 1).
68. (0, 2), (-2, -4), (4, -6), (6, 0).
69. 144° modulo 360; 5 sumbu.
70. 120° modulo 360; 6 sumbu.
71. 720/7° modulo 360; 7 sumbu.
72. 90° modulo 360; 8 sumbu.
73. 80° modulo 360; 9 sumbu.
74. 72° modulo 360; 10 sumbu.
75. 720/11° modulo 360; 11 sumbu.
76. 60° modulo 360; 12 sumbu.
77. (6, 4), (-10, 4), (2, 0).
78. (7, 1), (-9, 5), (3, -1).
79. (8, -2), (-8, 6), (4, -2).
80. (6, -5), (-10, 7), (5, -3).
81. (7, -4), (-9, 4), (6, -4).
82. (3, -7), (-3, 5), (2, -5).
83. (1, -4), (-5, 12), (3, -6).
84. (2, 0), (-4, 6), (4, 0).
85. (3, 1), (-3, 3), (5, -1).
86. (1, -2), (-5, 4), (6, -2).
87. (-3, -5), (1, 5), (2, -3).
88. (-2, -8), (2, 6), (3, -4).
89. B−A=(-1, 2), D−C=(0, 1); berbeda.
90. B−A=(-1, 0), D−C=(-1, 0); sama.
91. B−A=(-1, -2), D−C=(0, -3); berbeda.
92. B−A=(-1, -4), D−C=(-1, -4); sama.
93. B−A=(3, -6), D−C=(4, -7); berbeda.
94. B−A=(3, -8), D−C=(3, -8); sama.
95. B−A=(3, -10), D−C=(4, -11); berbeda.
96. B−A=(3, 2), D−C=(3, 2); sama.
97. B−A=(7, 0), D−C=(8, -1); berbeda.
98. B−A=(7, -2), D−C=(7, -2); sama.
99. B−A=(7, -4), D−C=(8, -5); berbeda.
100. B−A=(7, -6), D−C=(7, -6); sama.
101. Pusat (-5, 3) radius 2; x=1, y=-5; titik (1, -5).
102. Pusat (-3, 3) radius 3; x=3, y=-3; titik (3, -3).
103. Pusat (-1, 3) radius 4; x=5, y=-1; titik (5, -1).
104. Pusat (-2, 3) radius 2; x=4, y=1; titik (4, 1).
105. Pusat (0, 3) radius 3; x=2, y=3; titik (2, 3).
106. Pusat (2, 3) radius 4; x=4, y=0; titik (4, 0).
107. Pusat (1, 3) radius 2; x=3, y=2; titik (3, 2).
108. Pusat (3, 3) radius 3; x=5, y=4; titik (5, 4).
109. Refleksi titik awal (-2,-1); t=1/4, X=(0,0); minimum √80.
110. Refleksi titik awal (-1,-2); t=1/3, X=(2,0); minimum √117.
111. Refleksi titik awal (0,-3); t=3/8, X=(15/4,0); minimum √164.
112. Refleksi titik awal (1,-4); t=2/5, X=(27/5,0); minimum √221.
113. Refleksi titik awal (2,-5); t=5/12, X=(7,0); minimum √288.
114. Refleksi titik awal (3,-6); t=3/7, X=(60/7,0); minimum √365.
115. Refleksi titik awal (4,-7); t=7/16, X=(81/8,0); minimum √452.
116. Refleksi titik awal (5,-8); t=4/9, X=(35/3,0); minimum √549.
117. H:2 (vertikal,horizontal); T:vertikal; E:horizontal jika atas/bawah seimbang; O: tak terhingga diameter; font berbeda bisa mengubah.
118. Tidak. RADAR palindrome tetapi R tidak simetri vertikal pada font umum.
119. OTTO dan HOOH; setiap huruf vertikal simetris dan urutan terbalik sama.
120. Pasangkan (2,1)→(−2,1), (3,2)→(−3,2), kedua titik x=0 tetap; sambung batas.
121. (0,0),(4,0),(5,2),(1,2), panjang sisi 4 dan√5, sudut tak siku, bukan rhombus; cek sumbu kandidat tidak memenuhi.
122. Pusat lingkar luar harus tetap; orbit vertex pertama dan urutan berbalik menentukan n kemungkinan sumbu; semua kandidat memang cocok karena gap sudut sama.
123. Refleksi geometris menguji kesetaraan himpunan; tidak membuktikan validitas penilaian psikologi.
124. Contoh daun: plot titik pada kedua sisi, gunakan jarak normal dan pasangan citra; ukur galat, jangan klaim tepat dari pandangan.
125. Bukan tanpa pemilihan tunggal. Definisikan misalnya P+(2,0) untuk memberi tepat satu output.
126. Tidak (±2,0) sama citra; fixed x=0,1, dua garis vertikal.
127. Pertama satu titik tetap; kedua seluruh himpunan tetap tetapi boleh permutasi titik.
128. Proyeksi kaki H tetap, perpindahan normal berubah tanda sekali, berubah balik kedua.
129. P∉L ⇒ L mediatriks PP'; P∈L ⇒ P'=P.
130. Q tetap dan refleksi melestarikan jarak; alternatif dua segitiga siku PHQ,P'HQ kongruen, kasus degenerat langsung.
131. M=XY∩L,K=X'Y∩L; Y'=X'M∩XK. Alasan: dua garis dicitrakan menjadi garis; kasus degenerat pilih pasangan bantu.
132. Formula affine memenuhi R(P+tD)=R(P)+t(R(P+D)−R(P)); t real dan arah citra nonzero.
133. x=9 tetap pada x-axis; x=−9 pada y-axis.
134. 2C=P+P' ⇒ P'=2C−P. P'=P iff P=C.
135. Pusat (3,1); pasangan vertex berlawanan saling bertukar; himpunan tetap.
136. Arah radial berbalik dengan panjang tetap, pusat tetap; hasil 2C−P.
137. Hanya pusat C, karena arah radial nonzero berubah.
138. Mapping akhir sama. Riwayat gerak berbeda; fungsi akhir bukan lintasan waktu.
139. Sisa sudut modulo 360 sama iff beda kelipatan. Jika sisa tidak sama, satu titik nonpusat memiliki arah radial citra berbeda.
140. −120° atau 240°; interior 120°, arah P2→P1 ke P2→P3 searah jarum jam.
141. Contoh triangle isosceles dengan simetri internal: rotasi dapat cocok setelah dua vertex tertukar; label yang terbalik bukan correspondence rotasi.
142. Komponen perpindahan identik; T(P)=P+B−A untuk setiap P.
143. T(P)−T(Q)=P−Q; norma kedua beda sama.
144. Ulangi triangle berjarak 4 atau pola titik dua tinggi berulang periode 6. Gambar finite hanya potongan; bounded set tidak invarian nonzero.
145. C; seluruh bidang; sumbu x; seluruh bidang; pusat C.
146. AX=A'X; ketaksamaan segitiga memberi batas A'B; X* ruas A'B∩L mencapai, untuk X lain ketat.
147. Tidak, semua X di ruas AB memberi panjang AB.
148. A'=(0,−7), B'=(8,8); Δ=(8,15); t1=4/15,t2=12/15; X=(32/15,−3),Y=(96/15,5), minimum17.
149. P,Q keduanya ditambah v, beda P−Q tidak berubah; hukum hanya bergantung jarak sama dalam model. Lingkungan relevan harus ikut dipindah.
150. Tidak umum; contoh P=(−1,0),Q=(1,2), midpoint(0,1) bercitra (0,1); citra ujung (1,0),(1,2) pada x=1, jadi citra tidak pada ruas tersebut.

## 11. Evaluasi mandiri

Target 20/25. Untuk soal bukti, jawaban akhir tidak cukup: tulis definisi, alasan dan kesimpulan, untuk konstruksi tunjukkan tiap tahap.

1. Segitiga kanan kaki 9,12 didilatasi 2/3. Tentukan hipotenusa, luas sebelum dan sesudah.
2. Apakah G(x,y)=(2x,2y) transformasi? Apakah isometri?
3. F(x,y)=(0,y) dan G(x,y)=(x,0); apakah sama?
4. Tentukan simetri garis bentuk persegi panjang tidak persegi, dan persegi.
5. Buat palindrom tanpa simetri vertikal.
6. Refleksi P=(−4,6) melalui sumbu x/y / y=x.
7. Refleksi P=(7,−2) pada x=3 dan y=1.
8. Untuk L:2x+y=3, P=(4,0), cari H dan P'.
9. Refleksi P=(1,2,−3) dalam bidang xz.
10. Jelaskan bukti fixed set R_L=L.
11. C=(−3,1), P=(2,−5). Cari refleksi melalui C.
12. Apa citra garis y=−3 di refleksi origin?
13. Selesaikan −1441°=360k+w.
14. Rotasi P=(2,0) melalui O sebesar 135°.
15. Rotasi P=(4,−2) melalui C=(1,1) sebesar 90°.
16. Rotasi poligon beraturan 12-gon vertex 2→7 CCW; jumlah sumbu?
17. Jika G_{C,θ}=I, θ apa?
18. A=(−2,1), B=(3,−4), P=(6,6). Cari TAB(P).
19. C=(1,2), D=(−2,7), dan A=(4,0),B=(1,5). Apakah TCD=TAB?
20. Translasikan lingkaran pusat (1,−4),r=5, dengan v=(3,2).
21. Translasi nonzero memiliki titik tetap?
22. A=(1,4),B=(7,2), L:y=0. Titik optimum?
23. Untuk A=(1,1),B=(7,2), L1:y=−2,L2:y=4 cari minimum jalur urut.
24. Buktikan refleksi melestarikan jarak dengan dekomposisi normal.
25. Buat mapping sendiri yang mempunyai dua garis titik tetap; beri contoh dan bukti.

## 12. Pembahasan evaluasi dan gerbang

1. Hyp 15→10; luas54→24.
2. Pemetaan pada seluruh R²; bukan isometri (jarak faktor 2).
3. Tidak, P=(1,2) memberi (0,2) vs (1,0).
4. Masing-masing 2 dan 4.
5. KAKAK; K biasa tidak simetris vertikal walau urutan terbalik sama.
6. (−4,−6), (4,6), (6,−4).
7. (−1,−2), (7,4).
8. s=(8−3)/5=1; H=(2,−1), P'=(0,−2).
9. (1,−2,−3).
10. R_L(P)=P iff sN=0 iff s=0 iff N·P=k.
11. 2C−P=(−8,7).
12. y=3, x tetap menjangkau semua real.
13. k=−5,w=359.
14. (−√2,√2).
15. u=(3,−3), u'=(3,3); P'=(4,4).
16. 5·360/12=150°; 12 sumbu.
17. θ=360k,k∈Z.
18. v=(5,−5), P'=(11,1).
19. Ya, perpindahan kedua (−3,5).
20. Pusat (4,−2),r=5.
21. Tidak, P+v=P memaksa v=0.
22. A'=(1,−4),t=4/6, X=(5,0), minimum √72=6√2.
23. A'=(1,−5),B'=(7,6), t1=3/11,t2=9/11; X=(29/11,−2),Y=(65/11,4); minimum√157.
24. Beda P−Q = W_parallel+W_normal; refleksi membalik W_normal, norma kuadrat jumlah dua kuadrat sama.
25. F(x,y)=(x,y²), fixed y²=y⇔y=0 atau 1. Output tepat satu tiap input, misalnya F(2,−3)=(2,9).

**Audit:** R8 Bab 11 dan R1 Bab 6 §1 dibaca lengkap. Pemetaan dan kesamaan, semua transformasi, fixed set dan refleksi konstruksi, model jarak minimum satu/dua garis, eksperimen simetri dan translasi, sudut modulo, citra figur, hingga keluarga tambahan termasuk urutan transformasi, jarak, area dan sudut. Semua soal orisinal; kesalahan konvensi seperti sudut tak berorientasi vs putaran >180°, pola terbatas vs periodik, dan kondisi minimum dua batas dijelaskan. Bab berikutnya membuktikan karakterisasi umum isometri dan dasar formal kongruensi.
