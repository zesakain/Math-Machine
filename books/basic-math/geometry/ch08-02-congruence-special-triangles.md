# Bab 8.2 — Kongruensi, pembuktian bangun, dan segitiga khusus

**Sumber:** R8 Bab 7 §§1–3 hlm. 177–209. Aksioma SSS, ASA dan SAS dipakai pada tahap ini sebagaimana sumber; pembuktiannya dari isometri ditunda sesuai R8 Bab 12. Dua teorema converse sama kaki/sama sisi yang sebelumnya ditunda sekarang diselesaikan. Uraian fisika gerak bersifat model diskret, bukan klaim simulasi nyata.

## 1. Kesamaan objek vs kongruensi

Dua segitiga dari kertas dapat berada di tempat dan orientasi berbeda, namun ketika dipindah atau dibalik menutupi satu sama lain tanpa peregangan. Kita menyebut kedua segitiga kongruen, bukan sama sebagai himpunan titik.

Lambang $\triangle ABC\cong\triangle XYZ$ menyatakan urutan pasangan A↔X, B↔Y, C↔Z. Maka enam relasi: AB=XY,BC=YZ,CA=ZX; ∠A=∠X, ∠B=∠Y, ∠C=∠Z. Keliling dan luas pun sama. Jika urutan tertulis berbeda, periksa korespondensi sebelum mengambil kesimpulan.

Persegi pada lokasi berbeda dapat kongruen tetapi bukan set titik yang sama. Dua segitiga bentuk sama skala berbeda sebangun, tidak kongruen (kecuali faktor skala panjang 1).
     
| Istilah | Asal | Makna/status |
|---|---|---|
| Kongruen | Latin *congruere*, sesuai/bertepatan. | Kesamaan bentuk dan ukuran melalui pemindahan kaku, definisi informal saat ini. |
| Korespondensi | Latin *correspondere*, saling berpadanan. | Pemetaan urutan vertex dan sisi/angle yang bersesuaian; syarat tes. |
| SSS | *side-side-side*. | Tiga pasangan sisi sama panjang; postulat pada tahap ini. |
| SAS | *side-angle-side*. | Dua pasangan sisi dan sudut apit sama; postulat. |
| ASA | *angle-side-angle*. | Dua pasangan sudut dan satu sisi bersesuaian sama; versi apit sebagai postulat, nonapit mengikuti jumlah sudut. |
| Mediatriks dan median | Latin *medius*, tengah. | Mediatriks garis tegak lurus midpoint; median segitiga ruas vertex ke midpoint sisi lawan. |
| Incenter | Latin *in*, di dalam dan *centrum*. | Perpotongan bisektor sudut interior, pusat lingkar dalam. |
| Incircle | *in* + *circulus*. | Lingkaran berada di daerah segitiga dan tangent pada ketiga sisi. |
| Jajar genjang | Bentuk dua pasang sisi berhadapan sejajar. | Definisi, bukan semua sifat yang tampak di gambar. |
| Rasio sisi | Latin *ratio*, perbandingan. | Hubungan proporsional antara panjang, khusus segitiga 45–45 dan 30–60. |

## 2. Tiga postulat dan batasnya

![Korespondensi segitiga dan bukan kongruensi](assets/congruence-criteria.svg)

Eksperimen: bangun segitiga dengan panjang 5,7,9 memakai jangka. Bentuk lain jika puncak di sisi seberang alas adalah refleksi; tidak muncul ukuran baru. Coba dua sisi panjang 5 dan 8 serta sudut 30°, tetapi jangan menentukan letak sudut.

Dapat berbeda ukuran. Coba dua sudut 48°,62° tanpa panjang: ubah skala sesuka hati. Tambahkan sisi 4, tetapi tidak dinyatakan sisi berhadapan sudut mana: masih bisa membentuk bentuk yang sama dengan skala berbeda.

Jika sisi 4 ditentukan di antara angle 48 dan 62, konstruksi terkunci. Ini observasi yang mengilhami tes berikut, bukan pembuktian formal postulat itu.
     
**SSS.** Jika tiga pasang sisi bersesuaian sama panjang, dua segitiga kongruen. Jika ΔABC mempunyai AB=4, BC=6, CA=7 dan ΔXYZ mempunyai XY=6,YZ=7,ZX=4, maka pasangan A↔Z, B↔X,C↔Y; tulis ΔABC≅ΔZXY, bukan ΔXYZ tanpa memeriksa urutan. Syarat segitiga proper, ketiga sisi >0 dan memenuhi ketaksamaan ketat. Jika suatu tripel data mustahil, tidak ada segitiga untuk dikongruenkan.
     
**SAS.** Jika dua sisi dan sudut di antara keduanya bersesuaian sama, kongruen. Contoh AB=PQ, AC=PR dan ∠A=∠P. Sudut ∠B bukan sudut yang mengapit AB dan AC; SSA tidak cukup secara umum. Counterexample konstruktif: letakkan titik A=(0,0), ray AB mendatar positif, ray AC membentuk 30° dengan AB dan AC=8.

Dengan segitiga khusus yang akan dibuktikan pada §5, C=(4√3,4). Cari B=(x,0) dengan BC=5: $(x-4\sqrt3)^2+16=25$, sehingga $x=4\sqrt3\pm3$, dua positif berbeda. Kedua segitiga punya AC=8, BC=5 dan sudut A=30°, tetapi AB berbeda.

Ini memperlihatkan dua sisi dan sudut nonapit tidak cukup; beberapa data SSA punya satu solusi (misal right hypotenuse-leg), beberapa nol, jangan mengganti SAS begitu saja.
     
**ASA.** Dua sudut bersesuaian dan satu sisi bersesuaian sama. Jika sisi itu sisi apit, gunakan langsung. Jika bukan, sudut ketiga sama dari jumlah180, sehingga kita dapat memilih pasangan dua sudut yang mengapit sisi diketahui. Itulah AAS sebagai konsekuensi ASA. Contoh ∠A=42, ∠B=73 dan AC=9; sudut C=65 sehingga ∠A,∠C mengapit AC. 
     
AAA hanya menetapkan sudut, bukan ukuran: segitiga sama sisi 3 dan 5 keduanya 60° tapi tidak kongruen. Sisi satu panjang yang tidak dipetakan juga tidak cukup: misal satu segitiga 30–60–90 memiliki sisi terpendek 6, yang lain hipotenusa 6.

Angka sudut dan salah satu sisi sama, tetapi ukurannya berbeda. Dalam segitiga kanan, dua kaki sama memberi SAS (siku apit), satu kaki dan hypotenuse sama memberi kaki lainnya sama melalui Pythagoras lalu SSS, dan satu sisi bersesuaian serta satu sudut lancip bersesuaian memberi ASA karena sudut kanan sudah sama.

Jika diketahui panjang sisi 2 dan3 tanpa menyebut hypotenuse, ada dua right triangles proper: keduanya kaki memberi hypotenuse√13, atau 3 hypotenuse dan2 kaki memberi kaki√5. Tidak boleh 2 hypotenuse karena lebih pendek dari3.

## 3. Menulis bukti

Tentukan tujuan, pisahkan diberikan dari deduksi, beri pasangan vertex dengan urutan benar, pilih kriteria, baru turunkan sisi atau sudut lain. Sisi yang sama diberi alasan **sisi bersama**; kesamaan sudut vertikal diturunkan sebelumnya, bukan karena gambar tampak sama.

Contoh ruas PR dan QS berpotongan di O dan saling membagi dua. PO=OR, QO=OS, ∠POQ=∠ROS (vertical), sehingga ΔPOQ≅ΔROS oleh SAS. Maka PQ=RS, serta sudut alternat pada diagonal PR dan PQ/RS sama. Ini nanti menjadi bukti paralel.
     
Angle bisector: M pada bisektor sudut AOB. Proyeksikan M ke OA dan OB di X,Y. Untuk M interior bukan vertex, masing-masing berada pada sisi ray (karena separuh sudut <90). ∠XOM=∠MOY, ∠OXM=∠OYM=90, OM bersama. ASA memberi ΔOXM≅ΔOYM, lalu MX=MY. M=O trivially jarak nol. Jika sinar asli membentuk sudut refleks, gunakan bisektor sudut interior yang dimaksud; jarak ke *garis* penyangga punya dua bisektor, internal dan external.
     
Segitiga ABC dengan AB=BC, BN bisektor ∠ABC. AB=BC, BN bersama, ∠ABN=∠NBC; SAS memberi ΔABN≅ΔCBN. Jadi AN=NC, dan sudut ∠ANB=∠BNC suplementer sehingga keduanya90. Alternatif mulai tinggi BN: kedua segitiga kanan punya hypotenuse sama dan BN sama, lalu SSS, sehingga bisektor. 
     
Segitiga PQR dengan ∠P=∠R: karena kedua sudut sama positif dan jumlah total180, masing-masing <90, kaki tinggi dari Q jatuh di interior PR. Dua segitiga kanan memiliki sudut di P dan R sama, tinggi QH bersama, ASA memberi ΔPHQ≅ΔRHQ, maka PQ=RQ.

Ini converse yang ditunda. Jika ketiga sudut equal, dua penerapan converse menyamakan semua sisi, jadi sama sisi. Sekarang pembuktian sudut 60 pada dua radius langsung: triangle pusat dengan dua radius sama serta angle puncak60, angles lain60; oleh converse ketiga sisi sama.
     
Segitiga sama kaki dengan tinggi dari puncak ke alas mempunyai dua right triangles kongruen (kaki sama dari midpoint dan tinggi bersama). Ini menegaskan sudut apex dibagi dua, base angle sama, dan median-perpendicular-bisector berimpit pada puncak. Pada segitiga sama sisi, berlaku di setiap vertex.

### 3.1 Model pengukuran dan alat

- **Lebar air:** andaikan jarak P ke Q melintasi kolam tidak bisa diukur langsung, cari C di darat yang mempunyai garis ukur bebas ke kedua titik. Pada perpanjangan CP ke sisi seberang C, tandai P' dengan CP'=CP, lakukan Q' dari CQ. Sudut di C vertikal sama, SAS ΔPCQ≅ΔP'CQ'. Ruas P'Q'=PQ boleh diukur jika benar berada pada darat. Model mengasumsikan bidang datar dan jalur lain aman/tersedia, bukan selalu konstruksi fisik mungkin.
- **Rod berputar ala Thales:** A di shore, B titik atas rod tegak lurus tanah. A,D dan A,D' pada bidang mendatar, angle BAD dan BAD' 90. Sighting B–D dipertahankan sudut terhadap BA lalu diputar, sehingga ∠ABD=∠ABD'. BA bersama, ASA memberi AD=AD'. Tinggi mata/rod dan kebutuhan ground datar harus sama. Jika titik D di permukaan yang berbeda ketinggian, model tidak sah.
- **Baseline dua sudut:** X,Z dua titik darat. Ukur ∠ZXY dan ∠XZY terhadap titik Y jauh. Buat dua ray dengan sudut bersesuaian pada sisi lain XZ yang bertemu Y'. ASA menjamin XY'=XY dan ZY'=ZY. Butuh dua sightline distinct tidak paralel dan baseline terukur. Ini model survey hypotetis, bukan teknik operasional untuk tujuan berbahaya.
- **Mekanisme engsel:** dua batang berpotongan di H, panjang bagian di masing-masing batang berpasangan sama pada kedua sisi (H midpoint). Dari SAS, segitiga di atas dan bawah H kongruen; sudut alternat membuktikan batang garis penghubung ujung atas sejajar penghubung ujung bawah. Jika bawah horizontal, atas horizontal. Engsel papan setrika dan alat penjepit rahang sejajar memakai geometri ini; kelonggaran dan deformasi nyata diabaikan.

### 3.2 Model area orbit diskret

R8 hlm.186–188 mengadaptasi argumen geometri Newton melalui Richard Feynman, *The Character of Physical Law* (MIT Press). Kita gunakan model langkah berwaktu sama. S=(0,0) pusat, posisi awal P₀, berikutnya P₁. Jika bergerak dengan kecepatan tetap, prediksi P₂*=P₁+(P₁−P₀). P₀,P₁,P₂* segaris dan P₀P₁=P₁P₂*.

Segitiga SP₀P₁ dan SP₁P₂* memiliki alas bersama SP₁; tinggi masing-masing sama karena proyeksi P₀,P₂* ke penyangga SP₁ membentuk dua segitiga kanan dengan hipotenusa sama (P₁P₀=P₁P₂*) dan sudut sesuai (vertical atau suplementer, sudut lancip sama); ASA, atau hasil area dari alas yang berada pada satu garis dan vertex S yang sama.

Gaya sentral dalam pendekatan impuls pada P₁ mengubah posisi prediksi dengan perpindahan sejajar SP₁, sehingga P₂ pada garis melalui P₂* sejajar SP₁. Tinggi terhadap SP₁ tidak berubah oleh perpindahan sejajar; luas triangle SP₁P₂ sama dengan SP₁P₂*.

Jadi dua luas langkah sama. Contoh P₀=(0,2),P₁=(3,2), P₂*=(6,2); area pertama=3, kedua prediksi=3. Jika P₂=P₂*−P₁=(3,0), area kedua juga3. Efek lintasan lengkung kontinu dan limit langkah kecil belum dibuktikan.

Tidak menyatakan orbit fisik hanya segitiga, dan gaya bukan selalu menentukan arah gerak. Ide ini memperlihatkan fungsi kongruensi/area dalam model, bukan eksperimen baru.

## 4. Aplikasi parallelogram, rhombus dan incircle

![Diagonal membagi dua dan garis bisektor](assets/congruent-applications.svg)

ABCD parallelogram sederhana. Tarik AC. Karena AB∥DC dan AD∥BC, sudut alternat pada AC berpasangan sama, AC bersama, ASA memberi ΔABC≅ΔCDA. Maka AB=CD dan BC=DA. Luas keduanya masing-masing bh/2 dengan alas AB,CD dan tinggi h yang sama (PD), sehingga area parallelogram bh.

Ini bukti R8 7-1 dan 7-2. Bukti kedua via potong-pindah: andaikan AB horizontal, DC digeser mendatar p dari AB, dengan 0≤p≤AB. Turunkan tinggi dari D dan C ke garis AB di M,N. Kedua segitiga ADM dan BCN kanan, kaki DM=CN=h, AM=BN=p, RT sama luas.

Daerah MBCD ditambah ADM (parallelogram) sama luas dengan daerah MBCD ditambah BCN (rectangle M–N–C–D). Bila p<0, cerminkan; jika p>b, dekomposisi sederhana ini perlu potongan lebih panjang, tetapi bukti dua segitiga melalui diagonal selalu berlaku.
     
**Diagonal membagi dua (langsung):** jika O perpotongan AC dan BD, AB=CD dan sudut alternat ∠BAO=∠DCO, ∠ABO=∠CDO. ASA memberi ΔAOB≅ΔCOD; AO=CO, BO=DO. **Converse:** jika diagonal saling membagi dua maka ΔAOB≅ΔCOD via SAS, sudut alternat sama sehingga AB∥CD. Ulangi ΔAOD≅ΔCOB untuk AD∥CB. 
     
**Converse sisi lawan sama:** quadrilateral sederhana dengan AB=CD, AD=BC. Pilih diagonal AC, SSS memberi ΔABC≅ΔCDA; sudut alternat sesuai memberikan dua pasang sisi sejajar jika vertex B,D pada sisi berbeda garis AC.

Jika bangun sederhana tetapi cekung, data dua pasangan sisi lawan sama dan diagonal AC dapat memastikan B,D berbeda sisi: bila pada sisi sama, gunakan diagonal BD atau koordinat perpotongan dua circles dan urutan; untuk kasus cembung seperti R8 Bab 6, B,D memang di sisi berbeda. Di sini tetapkan syarat cembung sebagaimana konvensi R8.

**Converse satu pasangan sisi:** AB=CD dan AB∥CD; diagonal AC, sudut apit alternat sama dan AC bersama, SAS memberi ΔABC≅ΔCDA. Maka pasangan sisi lain parallel dari alternat.
     
Belah ketupat: sisi semua sama, diagonal AC membagi dua triangles ABC dan ADC kongruen SSS, sehingga ∠BAC=∠CAD dan ∠BCA=∠ACD. Hal serupa diagonal BD, jadi keduanya membagi sudut di endpoint. Tegak lurus dan saling membagi dua sudah diperoleh dari mediatriks.

Converse: bila parallelogram diagonal AC membagi angle A (dan lawannya), ∠BAC=∠CAD. Dari AD∥BC, ∠CAD=∠BCA. Maka ∠BAC=∠BCA, converse isosceles memberi BC=BA atau sisi tetangga sama. Sisi berhadapan juga sama, semua empat sisi sama, rhombus.
     
Model empat vertex X,Y,Z,W dua diagonal XZ,YW berpotongan dimana bisektor sudut di X dan Z terletak sepanjang XZ. ∠YXZ=∠ZXW, ∠YZX=∠XZW, XZ bersama. ASA memberi ΔXYZ≅ΔXWZ, sehingga XY=XW dan ZY=ZW. Maka X,Z berada pada mediatriks YW; jadi titik potong O adalah midpoint YW. Ini contoh dua tahap kongruensi + mediatriks (atau SAS pada XOY, XOW). 
     
Contoh perpanjangan parallelogram: E,C,B,F tersusun membentuk parallelogram (E–C–B–F urut). D,C,B segaris dalam urutan D–C–B; E,F,A segaris dalam urutan E–F–A. D dan A dibentuk sedemikian rupa sehingga ∠EDC=∠FAB.

Karena EF∥CB, EC∥FB, ray CD berlawanan CB dan ray FA berlawanan FE, sudut ECD=∠BFA (kedua sudut ditentukan sisi sejajar dengan ray yang sesuai). EC=BF (sisi berhadapan). Sudut D=A diberikan; dua sudut dan sisi bersesuaian ASA memberi ΔEDC≅ΔBAF dengan E↔B,C↔F,D↔A. Ini menjaga korespondensi, bukan menebak tulisan urutan.

### 4.1 Bisektor dan lingkar dalam

Jika I interior angle PQR, Q vertex, jarak perpendicular ke penyangga PQ dan QR sama, buktikan QI membagi angle. Kaki proyeksi X,Y dapat berada pada perpanjangan jika sudut Q tumpul. Jika I≠Q dan kedua kaki bukan Q, right triangles QIX dan QIY memiliki hypotenuse QI sama dan satu kaki IX=IY; kongruen (HL melalui Pythagoras), sehingga sudut lancip antara QI dan masing-masing penyangga sama.

Jika satu kaki pada perpanjangan negatif ray, sudut interior terhadap salah satu ray ialah supplement sudut lancip itu, sehingga jumlah dua sudut =180, bertentangan angle PQR<180. Jadi keduanya di ray masing-masing dan dua sudut internal sama.

Jika proyeksi tepat Q pada satu sisi, IX=QI, kesamaan memaksa proyeksi lain juga Q sehingga kedua ray perpendicular QI; mereka akan sama atau lawan, bukan angle proper. Jadi kasus itu tidak muncul untuk I interior. Arah langsung sudah dibuktikan §3.
     
Pada segitiga ABC, dua bisektor internal berpotongan di I dalam interior: ray bisektor dari A memotong BC di titik interior M (karena ray terletak di antara AB,AC, dan daerah convex). Bisektor B dari B menuju sisi lawannya memotong AM karena kedua ujung berada pada sisi berbeda penyangga AM (B dan C berbeda sisi; endpoint di AC sisi C).

Titik potong berada di kedua ruas bisektor. I sama jarak ke AB dan AC, serta ke AB dan BC. Maka jarak AC=BC; converse pada angle C membuat I di bisektor ketiga. Jarak ke semua sisi positif karena I interior, sebut r.

Lingkaran pusat I radius r tangent pada penyangga tiap sisi, kaki tangent sebenarnya pada ruas sisi: proyeksi ke AB berada pada ray dari A menuju B (I di bisektor A) dan dari B menuju A (bisektor B), jadi di antara A,B; demikian lainnya.

Cakram berada di segitiga karena tersimpan dalam tiga half-plane yang membatasinya. Jika lingkar lain di dalam segitiga tangent pada semua sisi, pusatnya interior dan sama jarak tiga sisi, jadi pada semua bisektor internal, pusat I unik dan radius ditentukan. Excircle berada di luar, tidak masuk definisi incircle.
     
**Segitiga medial:** pada sama sisi ABC, D,E,F midpoint BC,CA,AB. Segitiga AEF, BFD dan CDE memiliki dua kaki s/2 dan angle apit60, SAS memberi kongruen. Masing-masing segitiga juga sama sisi (isosceles dengan apex60), jadi setiap sisi DE,EF,FD=s/2; medial regular. 
     
**Salin sudut alternatif:** O vertex, arc radius r memotong ray di S,T. Buat ray dari P, ambil Q sejauh r dari P. Dengan jangka radius ST dari Q, potong arc radius r dari P di R pada sisi sesuai. OS=PQ=r, OT=PR=r, ST=QR. SSS ΔOST≅ΔPQR, maka angle O=P. Untuk sektor luar atau nol gunakan konvensi sebelumnya.

## 5. Segitiga khusus

![Dua pola segitiga khusus](assets/special-triangles.svg)

### 5.1 45–45–90
Jika salah satu sudut lancip 45°, sudut lain 45°. Converse isosceles memberi kaki sama. Misal a panjang kaki, h²=2a², h=a√2. Rasio pendek:panjang:hipotenusa $1:1:\sqrt2$. Jika hypotenuse 10, kaki masing-masing $10/\sqrt2=5\sqrt2$. Keliling $10+10\sqrt2$, luas $(5\sqrt2)^2/2=25$. Sebaliknya segitiga kanan dengan kaki sama selalu 45–45.

### 5.2 30–60–90
Ambil ABC kanan di B, ∠A=30°, ∠C=60°. Perpanjang CB melalui B ke C' dengan BC'=BC. AB bersama, sudut apit siku, SAS memberi ΔABC≅ΔABC'. Maka ∠C'=60 dan ∠C'AB=30; ∠CAC'=60, sehingga triangle ACC' sama sisi (converse).

Jadi CC'=2BC=AC, BC=a, AC=2a, AB=$\sqrt{4a^2-a^2}=a\sqrt3$. Urutan berdasarkan lawan sudut: sisi di hadapan 30 adalah a (terpendek), di hadapan 60 adalah a√3, di hadapan 90 adalah 2a. Rasio $1:\sqrt3:2$ bila urut panjang.

Sumber juga menulis $1:2:\sqrt3$ dengan urutan kaki pendek–hypotenuse–kaki panjang; selalu sebut urutan. Jika kaki panjang 12, a=12/√3=4√3, hypotenuse 8√3. Keliling $a(3+\sqrt3)$, luas $a^2\sqrt3/2$.
     
Sudut pusat120° pada lingkaran radius10, segitiga radius 10-10 dengan alas chord, base angles30°. Setelah tinggi dari pusat, hypotenuse10, kaki pendek tinggi5 (di hadapan 30°), separuh chord5√3, chord10√3, luas25√3. 
     
Model: tali layang lurus panjang 40 m, sudut terhadap tanah datar60°, tinggi relatif pangkal $20\sqrt3$ m dan jarak mendatar20 m. Jika sudut30°, tinggi20 dan mendatar20√3. Atap bersudut60° terhadap lantai, ingin dinding vertikal tinggi h=2.4 m: jarak mendatar dari tepi $h/\sqrt3=0.8\sqrt3$; jika lebar6 m, ruang tengah $6-1.6\sqrt3$. Syarat ruang positif dan kerangka atap ideal.
     
Trapesium 1: basis atas b=8, dari sisi kiri turun membentuk 60 terhadap horizontal dengan panjang miring6; tinggi $3\sqrt3$, offset horizontal3. Sisi kanan membentuk 45°, tinggi yang sama (PD), offset $3\sqrt3$.

Asumsi kaki melebar ke bawah; basis bawah $11+3\sqrt3$, luas $\frac12(19+3\sqrt3)3\sqrt3=(57\sqrt3+27)/2$. Jika kaki miring inward, offset dikurangi. Trapesium 2: alas bawah8, dua sudut atas45, kaki miring kanan 4√2; tinggi4, offset horizontal masing-masing4, alas atas16, luas48.

Triangle gabungan: J=(0,0),Y=(14,0), B=(7,7); BO sejajar (−1,−1) dan BY=(7,−7). Garis kemiringan 1 dan −1 berpotongan perpendicular (terbukti dari segitiga kaki sama di arah berlawanan, atau dot product nanti).

Ambil O=(3,3) pada JB, tinggi ke alas JY=3 dan area JOY=21. Jangan memasukkan panjang diagonal sebagai tinggi.
     
Parallelogram dengan sisi alas s=9, tinggi h=5√3, maka luas45√3; jika sisi miring 10 dan membentuk 60°, tinggi diketahui dari pola 30–60–90. Untuk bentuk dengan ekstensi, gunakan garis perpendicular dan hitung offset, lalu basis dari sisi berhadapan sama.

Jika segitiga ABC sama sisi dan ABD kanan di A, C pada BD dan AC ray 30° dari AD, maka ∠ACD=180−60=120. AB vertikal, AD mendatar, C di BD. ∠BAC=60, jadi ∠CAD=30; ∠ABD=60 karena C pada BD; ∠ADB=30. ΔACD memiliki sudut A=30 dan D=30, jadi AC=CD; AB=BC=AC sehingga BC=CD. Sudut 120 di C benar. Ini menggabungkan converse isosceles dan special triangles.
     
Kartu ingatan: 45–45 memiliki dua kaki sama dan hypotenuse √2 kali; 30–60 memiliki hypotenuse dua kali kaki pendek dan kaki panjang √3 kali. Uji dengan rekonstruksi, jangan hanya menyebut rasio.

Parallelogram QUYE dengan Q=(0,9), U=(7,9), E=(4,0), Y=(11,0); QU∥EY, QE∥UY. Sisi bawah EY=7, tinggi dari Q ke garis EY=9, luas63. Sisi miring UY=QE dari pasangan sisi berhadapan, $QE=\sqrt{4^2+9^2}=\sqrt{97}$. Pada parallelogram XMAS dengan O pada perpanjangan garis XM, OX=3, OS=6 dan OS⊥OM, serta AS=8, gunakan XM=AS=8 dan tinggi dari S pada garis perpanjangan adalah 6; luas48. OX tidak ikut alas atau tinggi. 
     
## 6. Latihan

Perhatikan syarat korespondensi dan jangan menjadikan gambar sebagai hipotesis.
1. 45–45–90 kaki 2. Temukan hypotenuse, perimeter, area.

2. 45–45–90 kaki 3. Temukan hypotenuse, perimeter, area.

3. 45–45–90 kaki 5. Temukan hypotenuse, perimeter, area.

4. 45–45–90 kaki 6. Temukan hypotenuse, perimeter, area.

5. 45–45–90 kaki 8. Temukan hypotenuse, perimeter, area.

6. 45–45–90 kaki 11. Temukan hypotenuse, perimeter, area.

7. 45–45–90 kaki 14. Temukan hypotenuse, perimeter, area.

8. 45–45–90 kaki 20. Temukan hypotenuse, perimeter, area.

9. 45–45–90 hypotenuse 3. Kaki dan area?

10. 45–45–90 hypotenuse 6. Kaki dan area?

11. 45–45–90 hypotenuse 9. Kaki dan area?

12. 45–45–90 hypotenuse 10. Kaki dan area?

13. 45–45–90 hypotenuse 12. Kaki dan area?

14. 45–45–90 hypotenuse 16. Kaki dan area?

15. 30–60–90 kaki pendek 1. Kaki panjang, hypotenuse, area?

16. 30–60–90 kaki pendek 3. Kaki panjang, hypotenuse, area?

17. 30–60–90 kaki pendek 4. Kaki panjang, hypotenuse, area?

18. 30–60–90 kaki pendek 5. Kaki panjang, hypotenuse, area?

19. 30–60–90 kaki pendek 7. Kaki panjang, hypotenuse, area?

20. 30–60–90 kaki pendek 9. Kaki panjang, hypotenuse, area?

21. 30–60–90 kaki pendek 12. Kaki panjang, hypotenuse, area?

22. 30–60–90 kaki pendek 15. Kaki panjang, hypotenuse, area?

23. 30–60–90 hypotenuse 5. Kedua kaki dan luas?

24. 30–60–90 hypotenuse 6. Kedua kaki dan luas?

25. 30–60–90 hypotenuse 8. Kedua kaki dan luas?

26. 30–60–90 hypotenuse 10. Kedua kaki dan luas?

27. 30–60–90 hypotenuse 15. Kedua kaki dan luas?

28. 30–60–90 hypotenuse 18. Kedua kaki dan luas?

29. 30–60–90 kaki panjang 3. Kaki pendek dan hypotenuse?

30. 30–60–90 kaki panjang 6. Kaki pendek dan hypotenuse?

31. 30–60–90 kaki panjang 9. Kaki pendek dan hypotenuse?

32. 30–60–90 kaki panjang 12. Kaki pendek dan hypotenuse?

33. 30–60–90 kaki panjang 15. Kaki pendek dan hypotenuse?

34. Lingkaran radius 2, angle pusat 120°. Luas triangle dua radius?

35. Lingkaran radius 4, angle pusat 120°. Luas triangle dua radius?

36. Lingkaran radius 6, angle pusat 120°. Luas triangle dua radius?

37. Lingkaran radius 8, angle pusat 120°. Luas triangle dua radius?

38. Lingkaran radius 10, angle pusat 120°. Luas triangle dua radius?

39. Lingkaran radius 12, angle pusat 120°. Luas triangle dua radius?

40. Tali layang ideal 20 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

41. Tali layang ideal 24 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

42. Tali layang ideal 30 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

43. Tali layang ideal 40 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

44. Tali layang ideal 50 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

45. Atap miring 60°, tinggi dinding 2, lebar dasar 6. Offset dan lebar tengah?

46. Atap miring 60°, tinggi dinding 3, lebar dasar 8. Offset dan lebar tengah?

47. Atap miring 60°, tinggi dinding 4, lebar dasar 10. Offset dan lebar tengah?

48. Atap miring 60°, tinggi dinding 3, lebar dasar 12. Offset dan lebar tengah?

49. Trapesium symmetric alas atas b=6, kedua kaki miring panjang 4 melebar ke bawah pada45°. Tinggi dan area?

50. Trapesium symmetric alas atas b=10, kedua kaki miring panjang 6 melebar ke bawah pada45°. Tinggi dan area?

51. Trapesium symmetric alas atas b=8, kedua kaki miring panjang 8 melebar ke bawah pada45°. Tinggi dan area?

52. Trapesium symmetric alas atas b=12, kedua kaki miring panjang 5 melebar ke bawah pada45°. Tinggi dan area?

53. Trapesium alas atas 4, kaki kiri panjang 6 pada60°, kaki kanan45° ke luar. Area?

54. Trapesium alas atas 5, kaki kiri panjang 8 pada60°, kaki kanan45° ke luar. Area?

55. Trapesium alas atas 10, kaki kiri panjang 4 pada60°, kaki kanan45° ke luar. Area?

56. Trapesium alas atas 8, kaki kiri panjang 10 pada60°, kaki kanan45° ke luar. Area?

57. Parallelogram alas 7, tinggi 5 (bisa jatuh pada perpanjangan alas). Area?

58. Parallelogram alas 9, tinggi 6 (bisa jatuh pada perpanjangan alas). Area?

59. Parallelogram alas 12, tinggi 8 (bisa jatuh pada perpanjangan alas). Area?

60. Parallelogram alas 4, tinggi 3 (bisa jatuh pada perpanjangan alas). Area?

61. Parallelogram alas 8, tinggi 14 (bisa jatuh pada perpanjangan alas). Area?

62. Jika ΔABC≅ΔDEF, tulis enam kesamaan dan dua kesamaan tambahan.

63. AB=ZX,BC=XY,CA=YZ. Pemetaan SSS yang dijamin?

64. AB=XY,AC=XZ,∠B=∠Y. Cukup?

65. ∠A=∠X,∠B=∠Y,∠C=∠Z. Cukup?

66. ∠A=∠X,∠B=∠Y,AC=XZ. Cukup?

67. ∠B=∠Y,∠C=∠Z,BC=XZ. Cukup dalam urutan?

68. BC=ZY,CA=YX,∠C=∠Y. Korespondensi?

69. Buat counterexample SSA numerik.

70. Dua angle 45 dan70 serta satu sisi panjang9 tanpa posisi yang ditentukan. Mengapa belum cukup?

71. Right triangle mempunyai dua sisi panjang4 dan5, berapa bentuk nonkongruen?

72. Buktikan right triangle satu kaki dan hypotenuse sama memberi kongruen.

73. Buktikan right triangle satu sudut lancip corresponding dan satu sisi corresponding cukup.

74. Dua diagonal saling membagi dua di H. Buktikan triangle opposite kongruen.

75. Buktikan titik pada internal bisector sama jarak ke sisi.

76. Buktikan converse jika titik interior angle dan jarak ke dua penyangga sama.

77. Buktikan isosceles height apex membagi angle dengan kongruensi.

78. Buktikan converse isosceles dari equal base angles.

79. Buktikan equiangular triangle sama sisi.

80. Survey kolam: refleksi melalui titik C untuk P,Q pada garis CP,CQ. Mengapa jarak salinan sama?

81. Rod vertical AB, titik D dan D' di permukaan tanah horizontal, angle ABD=ABD'. Buktikan AD=AD'.

82. Dua titik baseline X,Z, ray sightline ke Y dan ke Y' direproduksi sudutnya. Bukti?

83. Engsel dua batang di midpoint menghasilkan rahang atas/bawah parallel. Jelaskan.

84. Model orbit diskret: mengapa perpindahan akhir sejajar sisi S–P1 tidak mengubah swept triangle area?

85. Buktikan sisi opposite parallelogram sama.

86. Buktikan area parallelogram dua cara.

87. Buktikan diagonal parallelogram membagi dua dan converse.

88. Jika satu pair opposite sides parallel dan equal, buktikan parallelogram.

89. Jika opposite sides sama pada convex quadrilateral, buktikan parallelogram.

90. Buktikan diagonal rhombus bisector angle dan perpendicular.

91. Diagonal satu parallelogram membagi angle vertex A. Cukup rhombus?

92. Kedua bisector internal A,B meet I; buktikan I pada C.

93. Buktikan incircle ada dan unik.

94. Apa yang salah jika memakai excenter dalam bukti incircle?

95. Buktikan medial triangle dari sama sisi ABC juga sama sisi.

96. Pada dua triangles YXZ dan WXZ, angle X dan Z masing-masing dibagi diagonal XZ. Buktikan sumbu YW.

97. Konfigurasi E–C–B–F parallelogram, D–C–B dan E–F–A collinear, angle EDC=FAB. Buktikan triangles exterior kongruen.

98. Buktikan copying angle dengan SSS.

99. Derive 30–60–90 dari mirror di kaki yang pendek.

100. Derive 45–45–90 dari converse isosceles.

101. Jika right triangle sisi 4,4,4√2 dan triangle lain right dengan satu kaki4 dan acute45, congruent?

102. Roof pitch60, sidewalls tinggi 3, floor width6. Jarak tepi dan lebar ruang?

103. Trapesium kaki 6 dan6, masing-masing angle45 terhadap horizontal, lower base6, melebar ke atas. Area?

104. J=(0,0),Y=(14,0),B=(7,7),O=(3,3). Cari area JOY.

105. ABC equilateral, C∈BD, ABD right at A, angle CAD30°. Prove BC=CD.

106. Parallelogram Q=(0,9),U=(7,9),E=(4,0),Y=(11,0) (order Q,U,Y,E). Area and UY?

107. O on extension of XM, OS perpendicular OM, OS=6, AS=8 in parallelogram XMAS. Area?

108. Tentukan perbedaan panjang sisi berhadapan angle30 dan60 pada right triangle hypotenuse 14.

## 7. Evaluasi mandiri

1. 45–45–90 kaki 4. Area dan hypotenuse?

2. 45–45–90 kaki 7. Area dan hypotenuse?

3. 45–45–90 kaki 11. Area dan hypotenuse?

4. 30–60–90 kaki terpendek 3. Kaki lainnya dan hypotenuse?

5. 30–60–90 kaki terpendek 6. Kaki lainnya dan hypotenuse?

6. 30–60–90 kaki terpendek 9. Kaki lainnya dan hypotenuse?

7. 30–60–90 hypotenuse 8, area?

8. 30–60–90 hypotenuse 14, area?

9. SSS: AB=YZ, BC=ZX, CA=XY. Urutan kongruen?

10. SSA cukup? Buat contoh.

11. SAS: AB=XY,AC=XZ,∠A=∠X. Simpulan?

12. Dua right triangle satu hypotenuse equal dan corresponding acute angle equal. Mengapa congruent?

13. Buktikan converse same base angles → isosceles.

14. Buktikan opposite sides parallelogram equal.

15. Buktikan diagonal midpoint ⇒ parallelogram.

16. Buktikan satu diagonal bisects angle parallelogram ⇒ rhombus.

17. Buktikan incenter exists and unique.

18. Buktikan incircle tangent pada segment, bukan sekadar lines.

19. Survey dua rays menyalin baseline angles, apa test?

20. Model engsel: mengapa top horizontal jika bottom horizontal?

21. Trapezoid base8 dan16, height4. Area?

22. Circle radius6 central 120°, chord dan area triangle pusat?

23. Derive formula hypotenuse 2a tidak memakai trig.

24. Kaki panjang30–60 adalah9, cari pendek/hypotenuse.

25. Model equal-area orbit diskret: apakah membuktikan hukum kontinu?

## 8. Pembahasan latihan

1. $c=2\sqrt2$, $P=4+2\sqrt2$, $A=2$.

2. $c=3\sqrt2$, $P=6+3\sqrt2$, $A=\frac{9}{2}$.

3. $c=5\sqrt2$, $P=10+5\sqrt2$, $A=\frac{25}{2}$.

4. $c=6\sqrt2$, $P=12+6\sqrt2$, $A=18$.

5. $c=8\sqrt2$, $P=16+8\sqrt2$, $A=32$.

6. $c=11\sqrt2$, $P=22+11\sqrt2$, $A=\frac{121}{2}$.

7. $c=14\sqrt2$, $P=28+14\sqrt2$, $A=98$.

8. $c=20\sqrt2$, $P=40+20\sqrt2$, $A=200$.

9. $a=\frac{3}{2}\sqrt2$, $A=\frac{9}{4}$.

10. $a=3\sqrt2$, $A=9$.

11. $a=\frac{9}{2}\sqrt2$, $A=\frac{81}{4}$.

12. $a=5\sqrt2$, $A=25$.

13. $a=6\sqrt2$, $A=36$.

14. $a=8\sqrt2$, $A=64$.

15. $1\sqrt3$, $2$, $\frac{1}{2}\sqrt3$.

16. $3\sqrt3$, $6$, $\frac{9}{2}\sqrt3$.

17. $4\sqrt3$, $8$, $8\sqrt3$.

18. $5\sqrt3$, $10$, $\frac{25}{2}\sqrt3$.

19. $7\sqrt3$, $14$, $\frac{49}{2}\sqrt3$.

20. $9\sqrt3$, $18$, $\frac{81}{2}\sqrt3$.

21. $12\sqrt3$, $24$, $72\sqrt3$.

22. $15\sqrt3$, $30$, $\frac{225}{2}\sqrt3$.

23. $\frac{5}{2}$, $\frac{5}{2}\sqrt3$, $\frac{25}{8}\sqrt3$.

24. $3$, $3\sqrt3$, $\frac{9}{2}\sqrt3$.

25. $4$, $4\sqrt3$, $8\sqrt3$.

26. $5$, $5\sqrt3$, $\frac{25}{2}\sqrt3$.

27. $\frac{15}{2}$, $\frac{15}{2}\sqrt3$, $\frac{225}{8}\sqrt3$.

28. $9$, $9\sqrt3$, $\frac{81}{2}\sqrt3$.

29. $1\sqrt3$, $2\sqrt3$.

30. $2\sqrt3$, $4\sqrt3$.

31. $3\sqrt3$, $6\sqrt3$.

32. $4\sqrt3$, $8\sqrt3$.

33. $5\sqrt3$, $10\sqrt3$.

34. Tinggi 1, chord $2\sqrt3$; area $1\sqrt3$.

35. Tinggi 2, chord $4\sqrt3$; area $4\sqrt3$.

36. Tinggi 3, chord $6\sqrt3$; area $9\sqrt3$.

37. Tinggi 4, chord $8\sqrt3$; area $16\sqrt3$.

38. Tinggi 5, chord $10\sqrt3$; area $25\sqrt3$.

39. Tinggi 6, chord $12\sqrt3$; area $36\sqrt3$.

40. $10\sqrt3$ dan 10 m.

41. $12\sqrt3$ dan 12 m.

42. $15\sqrt3$ dan 15 m.

43. $20\sqrt3$ dan 20 m.

44. $25\sqrt3$ dan 25 m.

45. Offset $\frac{2}{3}\sqrt3$ di tiap sisi, lebar $6-\frac{4}{3}\sqrt3$.

46. Offset $1\sqrt3$ di tiap sisi, lebar $8-2\sqrt3$.

47. Offset $\frac{4}{3}\sqrt3$ di tiap sisi, lebar $10-\frac{8}{3}\sqrt3$.

48. Offset $1\sqrt3$ di tiap sisi, lebar $12-2\sqrt3$.

49. $h=2\sqrt2$, bawah $6+4\sqrt2$; area $12\sqrt2+8$.

50. $h=3\sqrt2$, bawah $10+6\sqrt2$; area $30\sqrt2+18$.

51. $h=4\sqrt2$, bawah $8+8\sqrt2$; area $32\sqrt2+32$.

52. $h=\frac{5}{2}\sqrt2$, bawah $12+5\sqrt2$; area $30\sqrt2+\frac{25}{2}$.

53. $h=3\sqrt3$, offset kiri 3, kanan h; area $(4+\frac{3}{2}+h/2)h$.

54. $h=4\sqrt3$, offset kiri 4, kanan h; area $(5+2+h/2)h$.

55. $h=2\sqrt3$, offset kiri 2, kanan h; area $(10+1+h/2)h$.

56. $h=5\sqrt3$, offset kiri 5, kanan h; area $(8+\frac{5}{2}+h/2)h$.

57. $35$.

58. $54$.

59. $96$.

60. $12$.

61. $112$.

62. AB=DE,BC=EF,AC=DF; ∠A=D,B=E,C=F; perimeter dan area sama.

63. A↔Z,B↔X,C↔Y, jadi ΔABC≅ΔZXY.

64. Tidak umum; sudut bukan apit, SSA.

65. Tidak, AAA hanya bentuk. Contoh triangle sisi2 dan4 sama sudut.

66. Ya, AAS mengikuti ASA karena ∠C=∠Z.

67. Tidak secara umum: BC mestinya YZ, bukan XZ. Sisi yang sama panjang tidak bersesuaian.

68. SAS C↔Y, B↔Z,A↔X. ΔABC≅ΔXZY.

69. A=(0,0),C=(4√3,4),B=(4√3±3,0); AC=8,BC=5, ∠A=30, AB berbeda.

70. Bisa memilih sisi 9 berhadapan 45 atau70, menghasilkan skala berbeda; harus menetapkan sisi corresponding.

71. Dua: keduanya kaki → hipotenusa√41; 5 hipotenusa dan4 kaki → kaki3.

72. Pythagoras memberi kaki lain akar unik, SSS (atau RT).

73. Sudut kanan sama, sudut lancip diketahui, ASA/AAS.

74. Dua pair bagian diagonal equal, sudut vertical equal, SAS.

75. Dua right triangles shared hypotenuse dan equal half-angle; ASA.

76. HL via Pythagoras/SSS membuat sudut lancip antar penyangga sama. Jika salah satu foot berada pada perpanjangan, dua sudut interior suplementer →180 contradiction; sehingga angle internal equal.

77. Height berada di mediatriks, dua kaki right triangle sama, RT memberi half-angle equal.

78. Kedua angle alas<90; turun height interior, dua right triangles shared height/angle correspond, ASA, sisi miring sama.

79. Ulang dua kali converse isosceles.

80. Dua sisi terhadap C sama, angle vertical equal, SAS. Pastikan jalur ukur salinan di darat.

81. Kedua angle A siku, BA sama, ASA.

82. XZ common side dan dua angle corresponding equal → ASA.

83. SAS triangles above/below; equal alternate angles → parallel. Diperlukan engsel tepat midpoint dan batang kaku.

84. Base SP1 tetap, jarak perpendicular endpoint ke garis base tetap; area bh/2 sama.

85. Diagonal AC, dua pairs alternate equal, AC common, ASA → opposite sides equal.

86. Dua triangles diagonal masing-masing bh/2. Atau potong segitiga sudut dan pindah ke sisi lain menjadi rectangle dengan tinggi sama pada offset sesuai.

87. Langsung ASA dari sisi opposite equal dan dua pasangan alternate. Converse SAS dari midpoint dan vertical angle, alternate angles imply parallel.

88. Diagonal AC, angle alternate equal, AC common, sisi opposite equal, SAS; another pairs alternate equal → parallel.

89. Diagonal AC, SSS dua triangle, sudut alternate equal sehingga both pairs parallel.

90. SSS memberi triangle congruent, menyamakan half angles; masing-masing endpoint equal distance other diagonal endpoints memberi mediatriks.

91. Ya. Alternate angle dari parallel memberi equal angles sebuah triangle, converse isosceles dua adjacent sides equal; semua sisi equal.

92. Equal distance ke AB,AC serta AB,BC; transitive equality → AC,BC equal → converse internal bisector C.

93. I intersection bisectors, r=distance tiap side; feet di segmen karena bisectors adjacent; tangent. Setiap center interior tangent ketiganya sama jarak ke sides, hence I unique.

94. Excenter di luar dan dapat tangent pada perpanjangan sisi, tidak memenuhi circle inside segitiga.

95. Tiga corner triangles SAS dengan dua side s/2 dan included angle60; tiap triangle sama sisi. Inner edges identik s/2.

96. ASA memberi XY=XW dan ZY=ZW; X,Z keduanya equidistant, maka garis XZ mediatriks.

97. EC=BF, ∠ECD=∠BFA karena arah parallel dan suplementer yang sesuai, ∠EDC=∠FAB diberikan; ASA membuktikan ΔEDC≅ΔBAF.

98. Dua radius OS,OT disalin ke PQ,PR; chord ST=QR dengan compass. SSS → ∠SOT=∠QPR.

99. Extend C past B with BC'=BC. Two triangles SAS via AB and right angles; large ACC' punya 3 angle60 sehingga equilateral. AC=CC'=2BC; sisanya Pythagoras.

100. Dua acute angle45 equal, legs equal; Pythagoras c=a√2.

101. Ya, pola45–45 memberi kedua kaki4 dan c=4√2; SSS atau ASA.

102. Offset √3, width 6−2√3.

103. h=3√2, selisih alas 6√2; atas6+6√2, area (6+3√2)3√2=18√2+18.

104. Height 3, base14, area21.

105. Angle D=30 since B=60. Triangle ACD has angles A,D=30; AC=CD. Since ABC equilateral AC=BC, done.

106. Base7, height9, area63. UY=QE=√97.

107. XM=AS=8 and OS gives height 6, area48.

108. 7√3−7, karena legs7,7√3.

## 9. Pembahasan evaluasi

1. $8$, $4\sqrt2$.

2. $\frac{49}{2}$, $7\sqrt2$.

3. $\frac{121}{2}$, $11\sqrt2$.

4. $3\sqrt3$, 6.

5. $6\sqrt3$, 12.

6. $9\sqrt3$, 18.

7. $8\sqrt3$.

8. $\frac{49}{2}\sqrt3$.

9. A↔Y,B↔Z,C↔X, ΔABC≅ΔYZX.

10. Tidak, §2 dua solusi B=(4√3±3,0) dengan AC=8,BC=5, ∠A=30.

11. ΔABC≅ΔXYZ.

12. Angle right juga equal; ASA dengan sisi hypotenuse corresponding.

13. Height interior, dua right triangle sama sudut, tinggi common, ASA.

14. Diagonal AC, alternate angle pairs equal, AC common, ASA.

15. SAS pairs opposite, alternate angles equal gives both pairs parallel.

16. Alternate + half-angle equality implies isosceles triangle adjacent sides equal; opposite sides equal.

17. Dua internal bisectors meet inside; equal distances transitive to three sides; third via converse. Any incircle center same distances hence same intersection.

18. Feet from I on each side lie on appropriate rays from both endpoints because I on internal bisectors, therefore on segment.

19. ASA, baseline common dan dua angles corresponding.

20. SAS opposite triangles, alternate angles yield parallel. Depends midpoint hinge and stiff bars.

21. 48.

22. Chord6√3, height3; area9√3.

23. Refleksi right triangle through leg with adjacent30, two triangles SAS; large triangle equiangular60, thus equilateral; side on base doubled.

24. 3√3 dan6√3.

25. Tidak, langkah discrete dengan impulse pusat dan area triangles sama; limit continuous memerlukan argument lanjutan.

## 10. Gerbang penguasaan dan sumber

Target 20/25, semua soal tentang syarat SSS/ASA/SAS/SSA, incenter dan pembuktian converse harus benar. Ulangi §5 untuk rasio 30–60 dan 45–45. Kredit R8 Bab 7 §§1–3 hlm.177–209. Bukti postulat melalui isometri tetap menjadi kewajiban Bab 12; selanjutnya dilatasi dan kesebangunan.
