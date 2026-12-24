# Bab 9.1 — Volume, prisma, kerucut, bola, dan luas permukaan

**Sumber:** R8 Bab 9 §§1–5 hlm. 261–294; seluruh latihan pada batas setiap seksi dibaca. R1 §7.1 mengasumsikan volume unit ball untuk latihan ellipsoid; di sini rumus itu dibuktikan. Pembuktian volume dan surface area memperjelas batas asumsi pengukuran/limit, bukan mengganti visualisasi dengan rumus hafalan.

## 1. Apa yang diukur?

Jika square sisi satu meter adalah satu m², cube sisi satu meter adalah satu m³. Tiga faktor panjang, bukan sekadar luas yang diberi satuan berbeda. Bayangkan menumpuk unit cube: 3 cube arah x, 4 arah y, 5 arah z, total 60 cube, volume60 m³ jika unit satu meter. Luas seluruh enam face rectangle solid bukan volume: area permukaan $2(ab+bc+ca)$, satuan m², sementara volume $abc$, satuan m³. 
     
| Istilah | Asal | Makna/status |
|---|---|---|
| Volume | Latin *volumen*, gulungan; makna matematis ukuran ruang. | Ukuran region 3D dalam unit cube, bersifat additif dan invariant isometri. |
| Kubus | Yunani *kybos*, dadu. | Box dengan tiga dimensi sisi sama. |
| Prisma | Yunani *prisma*, sesuatu yang digergaji. | Cylinder umum beralas polygon, irisan sejajar alas adalah translasi alas. |
| Silinder | Yunani *kylindros*, benda penggulung. | Solid hasil extrusi base dalam suatu arah dengan tinggi perpendicular tetap; circular cylinder adalah kasus alas disk. |
| Sejajar ruang | Dua bidang yang tidak berpotongan (atau coincident pada konvensi inklusif). | Tinggi antar bidang diukur perpendicular. |
| Shear | Bahasa Inggris *shear*, bergeser/menggeser. | Pemetaan lapisan yang menggeser sejajar arah tertentu secara linear, bukan arbitrary stretch. |
| Parallelepiped | Yunani *parallēlos*, sejajar, dan *epipedon*, bidang. | Prism beralas parallelogram; R8 memulai rectangle-base skew prism. |
| Kerucut | Yunani *kōnos*, untuk cone, bentuk runcing. | Gabungan semua ruas dari apex ke titik base plane. |
| Piramida | Yunani *pyramis*, piramida. | Cone umum dengan alas polygon. |
| Frustum | Latin *frustum*, potongan. | Bagian cone/pyramid di antara dua bidang parallel base, setelah ujung diambil. |
| Sphere | Yunani *sphaira*, benda bulat. | Permukaan semua titik pada jarak r dari center; *ball* ialah isi dan boundary. |
| Shell | Inggris kulit/cangkang. | Lapisan antara dua balls concentric. |
| Cavalieri | Nama Bonaventura Cavalieri, matematikawan. | Ideal pengukuran: solids dengan cross-sections equal area di tiap level dan equal height punya volume sama; dijelaskan melalui approximations. |
| Upper/lower sum | Penjumlahan batas atas/bawah. | Jumlah volume potongan yang mengapit solid, menuju nilai yang sama bila gap→0. |

Definisi volume menggunakan unit cube, additivity region yang interiornya disjoint, invariance under rigid motion, serta approximations oleh kotak untuk daerah yang cukup teratur. Formula rectangular box $V=abc$ diterima sebagai dasar (intuisi unit cubes bagi integer/rational, perluas dengan pengukuran/continuity untuk real). Satuan liter: 1 L=1 dm³=1000 cm³, 1 mL=1 cm³. Jadi mengubah meter ke centimeter untuk volume mengalikan faktor100³=1.000.000, bukan100. 

## 2. Prisma tegak dan miring

![Prisma tegak, miring, dan potongan tinggi](assets/prism-shear.svg)

Ambil daerah S di plane z=0, height H>0. Right cylinder adalah $\{(x,y,z):(x,y)\in S,0\le z\le H\}$. Alas area B, volume $BH$. Untuk rectangle base a,b: area ab, volume abh. Untuk disk radius r: B=πr², volumeπr²h. Untuk polygon, disebut prisma right. Jika triangle base sisi s sama sisi, area $s^{2}\sqrt3/4$; prisma length h volume $hs^{2}\sqrt3/4$. 
     
Alasan BH: bagi base menjadi kotak-kotak di grid. Extrude inner/outer union masing-masing, setiap kotak kecil area a mempunyai volume ah (box). Jadi lower dan upper volumes berbeda sebesar h kali gap area, yang dapat dibuat sewenang-wenang kecil bila S Jordan measurable. Maka volume base apa saja yang dapat diaproksimasi demikian adalah Bh. Ini adalah dasar yang lebih jelas daripada menganggap semua bentuk extruded sama rumus karena tampak serupa.

Cylinder skew: pilih arah D=(u,v,w), w>0 (jika menuju sisi bawah, kita reorientasi direction z). Dari setiap titik S, gerakkan sepanjang ray arah D hingga **jarak perpendicular ke plane** mencapai H. Set point dapat ditulis $(x+uz/w,y+vz/w,z)$, z dari0 sampaiH. Setiap horizontal cross-section adalah translasi S sebesar $(uz/w,vz/w)$, sehingga area sama B. Maka volume juga BH. Jika arah sejajar base (w=0), solid 3D height positif tidak dihasilkan; di luar definisi. Slant edge length L, sudut θ antara edge dan bidang base memberi perpendicular height $H=L\sin\theta$ (trig preview) atau dari right triangles khusus. Untuk edge slant10 dengan angle30°, height5. Jangan memakai slant=10 dalam formula BH.

### 2.1 Shearing sebagai transformasi

Dalam 2D $\mathcal S_k(x,y)=(x+ky,y)$; tiap garis horizontal digeser relatif y, x dan y tidak uniform scale. Rectangle a×b menjadi parallelogram dengan base a, height b, area tetap ab. Triangle dengan base b horizontal dan vertex mengubah x melalui shear dengan y tetap, height tetap sehingga area sama. Untuk region Jordan measurable, approximate by rectangles; shear images berupa parallelograms dengan area masing-masing sama, dan shear invertible serta preserving disjoint interiors. Lower & upper gap sama, sehingga area total tetap. Jika rotate koordinat, shear dalam arah lain sejenis. Tidak setiap stretching mempertahankan area: skala x dua kali menggandakan area, bukan shear. 

Dalam 3D $\mathcal T(x,y,z)=(x+az,y+bz,z)$, image unit depth boxes menjadi skew boxes; horizontal slices bergeser tetapi area sama. Deck kartu menggambarkan: jika tiap kartu digeser sejajar, jumlah kartu dan thickness tidak berubah. Untuk kontinum, bagi solid menjadi thin box layers dan gunakan lower/upper slice approximations; tiap layer memiliki volume sama setelah shear, dalam limit volume tetap, dengan asumsi region cukup regular. Alternatif menganggap prinsip Cavalieri bahwa equal cross-section at each height berarti equal volume; di kalkulus dibuktikan melalui integrasi cross-section. Theorems R8 9-2,9-3 menggunakan argumen ini secara informal; ketelitian prinsip di sini diberi status. Formula cylinder miring mengikuti transforming right cylinder via shear di atas. 
     
Contoh parallelepiped base rectangle a=4,b=7, tinggi H=6, shift mendatar along arah panjang a sehingga slant edge membentuk 60° terhadap base. Edge length $L=6/( \sqrt3/2)=4\sqrt3$. Volume $4\cdot7\cdot6=168$. Permukaan: dua base $2ab=56$, dua lateral faces yang sejajar arah shear mempunyai base4 dan perpendicular height6 (area48 total); dua lateral faces dengan base7 tegak lurus arah shear, height di bidang face L, area $14(4\sqrt3)=56\sqrt3$. Total $104+56\sqrt3$. Jangan pakai formula rectangular SA untuk skew box; perlu angle/shift atau slant untuk cukup menentukan area. Volume bisa diketahui hanya dengan B,H, surface area umumnya tidak.

Cylinder right base r=2.5 cm, length12 cm memberi V=75π cm³. Jika r doubled dan h halved, V baru π(2r)²(h/2)=2V; bukan sama. Jika semua length ×2, volume ×8 dan lateral/total surface area ×4. Silinder umum miring dengan circular base dan H diketahui volumenya πr²H, tetapi curved lateral area tidak otomatis 2πrH bila miring. 

### 2.2 Model

- Prisma tent base triangle alt=4,base=7, length9. Volume $7\cdot4/2\cdot9=126$ unit³. Bangunan length30 m, width10 m, eaves tinggi4 m dan peak tinggi7 m. Penampang rectangle 10×4 dan triangle roof tinggi3, base10; volume $(40+15)30=1650$ m³. Ini volume geometris dari ruang ideal, bukan perhitungan tagihan pemanas nyata yang juga dipengaruhi insulasi dan sirkulasi.
- Right prism regular hexagon sisi5, tinggi12. Base $3(25)\sqrt3/2=75\sqrt3/2$, volume $450\sqrt3$. Lateral area perimeter base ×H =30×12=360; total =360+75√3. Jika skew prism, lateral formula itu perlu face heights yang tepat.
- Graduated cylinder radius2 cm, tiap mark menunjukkan 10 mL. $\Delta V=10$ cm³ dan base4π cm², jarak antar marking $10/(4\pi)=5/(2\pi)$ cm. Jika cylinder diameter4, radius2 bukan4. Jika vessel berubah radius terhadap tinggi, intervals tidak seragam.
- Untuk triangles dengan alas AB pada satu garis dan puncak X di garis parallel lain, altitude tetap h, area BH/2 sama; ini prototipe shear. Jangan mengira bentuk dan perimeternya ikut sama.

## 3. Dilatasi volume seragam dan parsial

Uniform dilation r>0 maps box a,b,c →ra,rb,rc, V'=r³V. Untuk Jordan-measurable solid, inner/outer box approximations masing-masing berubah faktor r³, maka volume baru sama. Surface area dan panjang edge masing-masing scale r² dan r (untuk surfaces rectifiable yang pengukuran areanya kompatibel). Ini membedakan tiga dimensi. Untuk cube sisi4, factor3, volume64×27=1728 dan surface96×9=864. Faktor <1 memperkecil; r=0 kolaps, r negatif sejauh dibahas coordinate multiplication faktor volume |r|³, bukan negatif volume. 
     
Partial dilation in one axis: $(x,y,z)\mapsto(x,y,rz)$, r>0, box a×b×c menjadi a×b×rc sehingga V'=rV. Untuk plane $F(x,y)=(x,ry)$, area A'=rA. Mixed scaling $(ax,by,cz)$ maps volume factor abc; coordinate proof pada boxes dan approximations sama. Dalam R^4, uniform scale r→r⁴ V, umum nD hypervolume rⁿV (n integer positif). Mixed volume factor product seluruh scalar factors; n=1 length, n=2 area, n=3 volume. 
     
Catatan: teorema volume ball akan memakai scaling seragam r³, **bukan** theorem volume cone yang kadang salah dirujuk di R8 hlm.281 (seharusnya Theorem 9-4, bukan9-7). Partial one-axis dilation berguna untuk mengubah height pyramid tanpa mengubah base.

## 4. Kerucut, piramida dan faktor sepertiga

![Dua dekomposisi kubus menjadi piramida](assets/pyramid-decomposition.svg)

Untuk S pada plane z=0 dan P=(p_x,p_y,H) dengan H>0, generalized cone ialah gabungan ruas dari P ke tiap X∈S. Semua points dapat ditulis $P+t(X-P)$, 0≤t≤1. Plane yang parallel base pada jarak h dari apex memotong cone pada t=h/H, sehingga cross-section adalah dilatasi base dengan faktor h/H relative P (ditambah posisi plane). Area cross-section $B(h/H)^2$. Jika base polygon, pyramid; jika base circle dan P di atas pusat, right circular cone. Jika apex horizontally offset dari pusat, skew cone. Height H selalu jarak perpendicular apex ke base plane. 
     
**Theorem 9-8** $V=\frac13BH$.
     
Bukti pertama (cube berpusat): cube side a. Hubungkan center P dengan semua points pada enam faces, membagi cube menjadi enam pyramids yang congruent via cubic symmetry. Interior mereka tidak overlap (setiap ray dari center sampai boundary memilih satu face kecuali edge/corner batas). Volume tiap pyramid $a^{3}/6$. Base a², height a/2, sehingga $a^{3}/6=(a^{2})(a/2)/3=BH/3$. Dengan partial dilation only perpendicular direction, ubah height a/2 ke H sambil base tetap; volume berubah faktor yang sama 2H/a, formula $a^{2}H/3$. Dengan shear, geser apex horizontal sebesar shift sambil base tetap; volume unchanged, formula berlaku untuk square-base pyramid arbitrary apex projection. 
     
Bukti kedua (cube dari corner): cube [0,a]³, vertex P=(0,0,0). Tiga pyramid beralas faces x=a, y=a, z=a. Setiap point nonzero berada di salah satu pyramid berdasarkan koordinat maksimum (jika tie, di boundary bersama). Permutasi x,y,z rigid symmetry membuat volume ketiganya sama. Jadi masing-masing volume a³/3, base a², height a. Partial dilation dan shear seperti sebelumnya, memperoleh semua square-base pyramids.
     
Kedua metode punya keuntungan pedagogis: pertama menghasilkan right pyramid langsung lalu shear; kedua memperlihatkan angka 1/3 langsung. Dari square base arbitrary regions, grid inner/outer decomposition base; bergabung semua pyramids kecil dengan shared apex P, interiors disjoint karena ray dari P memotong base sekali. Volume bounds hasil dari formula square pyramids, $\frac13 H B_{\rm in}\le V\le\frac13 H B_{\rm out}$. Gap→0 bila base Jordan measurable. Jadi $V=BH/3$ untuk cone umum. Atau jika memakai cross-section integral, $V=\int_0^H B(h/H)^2dh=BH/3$, namun integral belum digunakan sebagai dasar pembuktian di tahap ini.
     
Contoh circular cone radius5, height9: V=75π. Square pyramid sisi6, height8: V=96. Jika r base double dengan H fixed, volume ×4; jika seluruh lengths ×2, volume×8. Jika cone slant height s diketahui untuk right circular cone, H=$\sqrt{s^{2}-r^{2}}$ (syarat s>r); slant s bukan height. Volume skew cone dengan height H dan area base B tetap BH/3. 

### 4.1 Surface area pyramid dan model slicing

Right regular hexagonal pyramid sisi alas s, height H, apex projection center. Base apothem $a=s\sqrt3/2$, slant height of lateral triangular face $\ell=\sqrt{H^{2}+a^{2}}$, not lateral edge from apex to corner. Base area $3sa$, lateral total $6(s\ell/2)=3s\ell$, total surface $3s(a+\ell)$, volume $saH$. Contoh s=6,H=8, a=3√3, $\ell=\sqrt{91}$, total $18(3\sqrt3+\sqrt{91})$, volume $144\sqrt3$. Jika apex tidak di atas center, side faces slant heights bisa berbeda; H dan base saja tidak cukup untuk SA. 
     
Square pyramid dengan base side s dan empat lateral triangles sama sisi side s. Semua lateral edges s membuat apex projection center O (sama jarak ke empat vertices; proyeksi equidistant). Jarak center ke corner $s/\sqrt2$, maka height $s/\sqrt2$ dari $H^{2}+(s/\sqrt2)^2=s^{2}$. Volume $s^{3}/(3\sqrt2)$. Surface area base s² ditambah 4 equilateral face masing-masing $s^{2}\sqrt3/4$, total $s^{2}(1+\sqrt3)$.
     
Data ukuran pyramid sejarah R8 hlm.280 menyebut “220 m² at base” dan height146.59m; wording area vs side ambigu. Sebagai **soal model**: jika base area benar 220 m², volume $\frac13(220)(146.59)$≈10,750 m³; jika base square dengan side220m, volume $\frac13(220^{2})(146.59)$≈2,365,000 m³. Dua interpretasi sangat berbeda, jadi jangan diam-diam mengubah satuan atau mengklaim ukuran sejarah. Jumlah blocks unit cube ≈ volume dalam m³ bila fully filled dan block unit, tetapi susunan, mortar, ruang kosong dan pemotongan menentukan jumlah sebenarnya.
     
Slice parallel base: setiap ray apex memotong pada parameter sama h/H; in base triangular pyramid, each cross-section triangle similar base dengan scale h/H (SSS ratios, atau dilation). Area ratio $(h/H)^{2}$, volume small top to whole $(h/H)^3$. Frustum cut dengan top height h from apex: volume total minus top. Jika H=12,h=3,B=48, total192, top ratio1/64 gives3, frustum189. Jangan mengurangi $(H-h)^3$ secara langsung, frustum bukan pyramid dari apex yang sama. 
     
Contoh right circular cone base r=6, height10, potong top dengan plane 4 dari apex. Radius top=2.4, V_whole=120π, V_top=(4/10)^3 120π=7.68π, remaining112.32π. Jika diketahui radius kedua ends dan height frustum, formula general $V=\pi H_f(R^{2}+Rr+r^{2})/3$ dapat diturunkan dengan subtraction similar cones; bukan asumsi bahwa volume average radii times height.

## 5. Volume bola: bukti melalui tumpukan silinder

![Silinder dalam dan luar mendekati setengah bola](assets/ball-slices.svg)

Ball unit radius1 center origin: $x^{2}+y^{2}+z^{2}\le1$. Symmetry upper half z≥0 and lower half sama volume, cukup hitung hemisphere. Potong plane pada level $z=k/n$ untuk k=0,...,n; height tiap layer 1/n. Cross-section pada z adalah disk radius $\sqrt{1-z^{2}}$, area $\pi(1-z^{2})$. Karena z≥0, fungsi area menurun. Cylinder dengan radius upper endpoint $\sqrt{1-(k/n)^2}$ berada di dalam layer; radius lower endpoint $\sqrt{1-((k-1)/n)^2}$ meliputi layer dari luar. Maka volume hemisphere H memenuhi lower/upper sums

```math
L_n=\frac{\pi}{n}\sum_{k=1}^{n}\left(1-\frac{k^{2}}{n^{2}}\right)
\le H\le
U_n=\frac{\pi}{n}\sum_{k=0}^{n-1}\left(1-\frac{k^{2}}{n^{2}}\right).
```

Gap telescopes: $U_n-L_n=\pi/n$. Misal n=4, squared radii lower values 15/16,12/16,7/16,0; L₄=34π/64=17π/32, U₄=L₄+π/4=25π/32. Kedua bounds mengapit volume aktual. n=6 seperti sumber: squared radii 35/36,32/36,27/36,20/36,11/36,0; sum125/36; L₆=125π/216, U₆=161π/216. Jangan menyebutnya exact volume hemisphere.

### 5.1 Mengapa sum kuadrat menuju sepertiga?

Mulai dari lebih sederhana: $\sum_{k=1}^n (k/n)(1/n)$ adalah area tangga pada unit square di atas garis diagonal. Luas triangle half square =1/2. Upper-lower rows difference 1/n, jadi tangga mendekati 1/2. Aljabar pairing $\sum k=n(n+1)/2$ memberi nilai $(n+1)/(2n)\to1/2$.
     
Untuk squared sum $\frac1n\sum_{k=1}^n(k/n)^2$, tangga 3D terdiri dari box height1/n dan square base side k/n. Bayangkan pyramid square base unit dan vertex pada corner cube lainnya: horizontal cross-section pada fraction t dari apex merupakan square side t. Pada slice k−1 hingga k, inner/outer cross-sections side (k−1)/n,k/n. Upper sum dan lower sum berbeda1/n, telescopes. Karena pyramid volume tepat1/3 dari §4, kedua bounds converge ke1/3. Ini bukti yang sesuai dengan intuisi sumber staircase, tidak mengasumsikan volume ball. 
     
Bukti aljabar tambahan: $\sum_{k=1}^n k^{2}=n(n+1)(2n+1)/6$, dapat diturunkan dari telescoping $(k+1)^3-k^3=3k^{2}+3k+1$ dan sum k. Maka 

```math
\frac1{n^{3}}\sum k^{2}=\frac{(n+1)(2n+1)}{6n^{2}}
=\frac13+\frac{1}{2n}+\frac1{6n^{2}}\to\frac13.
```

Kesetaraan sum finite eksak; limit menuju1/3. Induksi dan sum dibahas lebih formal di R1 Bab16 nanti.
     
Substitusi:

```math
L_n=\pi\left(1-\frac1{n^{3}}\sum k^{2}\right)\to\pi(1-1/3)=\frac{2\pi}3.
```

Karena U_n−L_n→0, squeeze memaksa hemisphere volume $2\pi/3$, ball unit $4\pi/3$. Dilation 3D oleh r memberi

```math
V_{\rm ball}=\frac43\pi r^{3}.
```

Sekarang hipotesis yang sebelumnya dipakai untuk ellipsoid terbukti melalui prinsip approximation pada solid biasa. Sphere adalah permukaan; jika ditanya volume bola, yang diukur adalah interior plus boundary, bukan surface saja. Contoh r=3, V=36π; jika diameter8, radius4, V=256π/3. 
     
## 6. Luas sphere: argumen lapisan tipis

![Annulus dan shell: selisih, dibagi tebal](assets/thin-shell.svg)

Sumber R8 9.5 memberi argument kedua untuk circle circumference: jika outer radius r+h, h>0, annulus area

```math
B_h=\pi[(r+h)^{2}-r^{2}]=2\pi rh+\pi h^{2}.
```

Pikirkan rectangle length C(r),width h dibungkus di sisi dalam; area underestimate, sisi luar C(r+h) memberi overestimate. Secara geometris pada annulus halus, bounds

```math
C(r)h < B_h < C(r+h)h.
```

Perlu prinsip tidak memotong dan tidak menyusut area ketika membentangkan shell secara radial, yang pada sumber intuitif; bisa didukung melalui sectors kecil dan estimasi polygon di Bab 8.3 B. Bagi h>0, C(r)<2πr+πh<C(r+h). Karena C(r+h)=(r+h)/r C(r) dari uniform dilation length (r>0), limit h→0 memberi C(r)=2πr. Jadi ini alternative proof memakai area saja dan scaling panjang, bukan mengambil rumus C sejak awal. Untuk circle, ketaksamaan akhirnya juga dapat diverifikasi dengan formula yang sudah kita buktikan sebelumnya.
     
Sekarang sphere area s(r). Volume shell antara radii r,r+h:

```math
V_h=\frac43\pi[(r+h)^3-r^3]
=\frac43\pi(3r^{2}+3rh+h^{2})h.
```

Untuk surface sphere smooth, radial thickness h sama. R8 memakai bounds $s(r)h<V_h<s(r+h)h$ dengan analogi inner/outer surface: saat melebarkan radial, patch surface area meningkat. Sebagai justifikasi yang lebih eksplisit, ambil polyhedral patches kecil pada sphere, buat truncated pyramids dengan apex center dan patch inner/outer corresponding; sepanjang radial thickness, patch area antara inner dan outer karena scaling. Refinement memberi bounds pada sphere; membutuhkan surface-area approximation yang benar (patches tidak ganda, angular diameters mengecil). Ini prinsip geometric limit, bukan bukti untuk arbitrary rough/fractal surfaces. Kita nyatakan asumsi smooth sphere dan ordinary surface area tepat. 
     
Bagi h dan gunakan s(r+h)=((r+h)/r)^2s(r) (surface area under uniform dilation), sehingga upper/lower converge ke s(r). Tengah converge ke

```math
\frac43\pi\cdot3r^{2}=4\pi r^{2}.
```

Maka formula area sphere:

```math
S=4\pi r^{2}.
```

Ini juga hubungan geometris bahwa derivative vol terhadap radius adalah surface area, tetapi formal derivative definition menyusul Calculus I. Contoh sphere radius4 area64π, ball volume256π/3; berbeda satuan. Jika sphere area16π, radius2, volume32π/3. Gap shell radius3 to3.1 volume $\frac43\pi(3.1^{3}-27)$, pendekatan tipis s(3)·0.1=3.6π, tetapi exact slightly larger.
     
### 6.1 Binomial powers yang dipakai

R8 9.5 mengakhiri Bab 9 dengan latihan algebra untuk powers. 

```math
(a+b)^2=a^{2}+2ab+b^{2},\qquad (a+b)^3=(a+b)(a^{2}+2ab+b^{2})=a^{3}+3a^{2}b+3ab^{2}+b^{3}.
```

Kali dengan (a+b):

```math
(a+b)^4=a^4+4a^{3}b+6a^{2}b^{2}+4ab^{3}+b^4.
```

Kembali kali (a+b):

```math
(a+b)^5=a^5+5a^4b+10a^{3}b^{2}+10a^{2}b^{3}+5ab^4+b^5.
```

Periksa coefficient melalui penjumlahan dua term adjacent (Pascal). Contoh a=2,b=1: 16+32+24+8+1=81=3⁴; power5 32+80+80+40+10+1=243=3⁵. Untuk h→0 dengan r fixed, membagi selisih cubic oleh h menyisakan 3r² + suku yang menuju nol; inilah mekanisme shell. Tidak memerlukan pembuktian binomial theorem untuk semua n sekarang.
     
## 7. Latihan

Berikan satuan, bedakan perpendicular height/slant, dan nyatakan kapan limit atau approximation digunakan.
1. Box right 3×5×7 cm. Volume dan area surface tertutup?

2. Box right 4×6×8 cm. Volume dan area surface tertutup?

3. Box right 2×7×11 cm. Volume dan area surface tertutup?

4. Box right 5×5×5 cm. Volume dan area surface tertutup?

5. Box right 6×8×10 cm. Volume dan area surface tertutup?

6. Box right 2×3×4 cm. Volume dan area surface tertutup?

7. Box right 9×12×15 cm. Volume dan area surface tertutup?

8. Box right 4×5×13 cm. Volume dan area surface tertutup?

9. Right circular cylinder r=3,h=5, cari volume dan surface area tertutup.

10. Right circular cylinder r=4,h=7, cari volume dan surface area tertutup.

11. Right circular cylinder r=5,h=8, cari volume dan surface area tertutup.

12. Right circular cylinder r=2,h=12, cari volume dan surface area tertutup.

13. Right circular cylinder r=6,h=10, cari volume dan surface area tertutup.

14. Right circular cylinder r=7,h=9, cari volume dan surface area tertutup.

15. Right circular cylinder r=2.5,h=4, cari volume dan surface area tertutup.

16. Prisma right dengan alas triangle base 4 dan altitude 7, panjang extrusi 10. Volume?

17. Prisma right dengan alas triangle base 6 dan altitude 5, panjang extrusi 8. Volume?

18. Prisma right dengan alas triangle base 3 dan altitude 12, panjang extrusi 6. Volume?

19. Prisma right dengan alas triangle base 8 dan altitude 9, panjang extrusi 11. Volume?

20. Right prism regular hexagon side 4,height 10. V dan total SA?

21. Right prism regular hexagon side 6,height 8. V dan total SA?

22. Right prism regular hexagon side 5,height 12. V dan total SA?

23. Right prism regular hexagon side 8,height 11. V dan total SA?

24. Prisma alas equilateral triangle sisi 2, tinggi 6. Volume?

25. Prisma alas equilateral triangle sisi 4, tinggi 9. Volume?

26. Prisma alas equilateral triangle sisi 6, tinggi 8. Volume?

27. Prisma alas equilateral triangle sisi 8, tinggi 10. Volume?

28. Prisma alas equilateral triangle sisi 9, tinggi 3. Volume?

29. Graduated cylinder radius3 cm. Mark increment 10 mL. Jarak mark?

30. Graduated cylinder radius2 cm. Mark increment 5 mL. Jarak mark?

31. Graduated cylinder radius4 cm. Mark increment 12 mL. Jarak mark?

32. Graduated cylinder radius1 cm. Mark increment 2 mL. Jarak mark?

33. Graduated cylinder radius5 cm. Mark increment 100 mL. Jarak mark?

34. Skew parallelepiped rectangle base 4×7, height6; shear searah a, slant edge angle60° ke base. V, slant L, total SA?

35. Skew parallelepiped rectangle base 5×6, height8; shear searah a, slant edge angle30° ke base. V, slant L, total SA?

36. Skew parallelepiped rectangle base 3×5, height5; shear searah a, slant edge angle45° ke base. V, slant L, total SA?

37. Skew parallelepiped rectangle base 6×4, height9; shear searah a, slant edge angle60° ke base. V, slant L, total SA?

38. Solid volume9, uniform dilation 2. Volume baru?

39. Solid volume30, uniform dilation 3. Volume baru?

40. Solid volume64, uniform dilation 0.5. Volume baru?

41. Solid volume100, uniform dilation 1.5. Volume baru?

42. Solid volume80, uniform dilation 0.25. Volume baru?

43. Solid volume40, scale mixed (2,3,0.5). V baru?

44. Solid volume12, scale mixed (0.5,2,4). V baru?

45. Solid volume100, scale mixed (2,2,2). V baru?

46. Solid volume36, scale mixed (1,3,2). V baru?

47. Right cone radius3, perpendicular height7. V?

48. Right cone radius5, perpendicular height9. V?

49. Right cone radius8, perpendicular height12. V?

50. Right cone radius4, perpendicular height15. V?

51. Right cone radius6, perpendicular height10. V?

52. Right cone radius2, perpendicular height5. V?

53. Right cone radius3, slant height5. Vertical height dan V?

54. Right cone radius5, slant height13. Vertical height dan V?

55. Right cone radius8, slant height17. Vertical height dan V?

56. Right cone radius6, slant height10. Vertical height dan V?

57. Right cone radius7, slant height25. Vertical height dan V?

58. Square pyramid base side3, height7 (right atau skew). Volume?

59. Square pyramid base side4, height8 (right atau skew). Volume?

60. Square pyramid base side6, height10 (right atau skew). Volume?

61. Square pyramid base side5, height9 (right atau skew). Volume?

62. Square pyramid base side7, height12 (right atau skew). Volume?

63. Square pyramid base side8, height5 (right atau skew). Volume?

64. Right regular hexagonal pyramid base side4, height6. V dan total surface?

65. Right regular hexagonal pyramid base side6, height8. V dan total surface?

66. Right regular hexagonal pyramid base side8, height10. V dan total surface?

67. Right regular hexagonal pyramid base side10, height12. V dan total surface?

68. Square pyramid dengan lateral faces equilateral sisi2. Height dan volume?

69. Square pyramid dengan lateral faces equilateral sisi4. Height dan volume?

70. Square pyramid dengan lateral faces equilateral sisi6. Height dan volume?

71. Square pyramid dengan lateral faces equilateral sisi8. Height dan volume?

72. Pyramid height12, base area48. Cut top height3 dari apex. V_top dan V_frustum?

73. Pyramid height15, base area27. Cut top height5 dari apex. V_top dan V_frustum?

74. Pyramid height10, base area25. Cut top height2 dari apex. V_top dan V_frustum?

75. Pyramid height12, base area36. Cut top height6 dari apex. V_top dan V_frustum?

76. Pyramid height9, base area18. Cut top height3 dari apex. V_top dan V_frustum?

77. Ball radius1. V dan sphere surface area?

78. Ball radius2. V dan sphere surface area?

79. Ball radius3. V dan sphere surface area?

80. Ball radius4. V dan sphere surface area?

81. Ball radius6. V dan sphere surface area?

82. Ball radius8. V dan sphere surface area?

83. Ball radius10. V dan sphere surface area?

84. Ball radius12. V dan sphere surface area?

85. Sphere diameter3. Volume ball dan surface?

86. Sphere diameter4. Volume ball dan surface?

87. Sphere diameter6. Volume ball dan surface?

88. Sphere diameter10. Volume ball dan surface?

89. Sphere diameter12. Volume ball dan surface?

90. Sphere diameter18. Volume ball dan surface?

91. Unit hemisphere, n=2 cylinders under/over. Hitung L_n, U_n dan gap.

92. Unit hemisphere, n=3 cylinders under/over. Hitung L_n, U_n dan gap.

93. Unit hemisphere, n=4 cylinders under/over. Hitung L_n, U_n dan gap.

94. Unit hemisphere, n=5 cylinders under/over. Hitung L_n, U_n dan gap.

95. Unit hemisphere, n=6 cylinders under/over. Hitung L_n, U_n dan gap.

96. Unit hemisphere, n=8 cylinders under/over. Hitung L_n, U_n dan gap.

97. Unit hemisphere, n=10 cylinders under/over. Hitung L_n, U_n dan gap.

98. Spherical shell inner radius2, width1. Volume exact dan lower approximation area inner×h?

99. Spherical shell inner radius3, width1. Volume exact dan lower approximation area inner×h?

100. Spherical shell inner radius4, width2. Volume exact dan lower approximation area inner×h?

101. Spherical shell inner radius6, width1. Volume exact dan lower approximation area inner×h?

102. Spherical shell inner radius1, width1. Volume exact dan lower approximation area inner×h?

103. 1 dm³ berapa cm³, mL,L?

104. Jelaskan beda surface area dan volume suatu box.

105. Buktikan formula volume right cylinder arbitrary area B lewat grid.

106. Skew cylinder direction horizontal w=0, height>0. Apakah definisi valid?

107. Mengapa deck cards yang digeser tidak mengubah volume?

108. Buktikan 2D shear preserves area rectangle dan general measurable bounded region.

109. Jika semua triangles berbagi base AB dan apex pada parallel line L, luas?

110. Dua skew prisms same B,H tetapi slant lain. V dan SA sama?

111. Can radius doubled, height half. Faktor V?

112. Bangunan width12,length30, eaves3, peak5. Volume?

113. Tent triangle base8 height5, length6. Volume?

114. Uniform dilation cube factor3: volume, surface area, edge factors?

115. R4 hypervolume unit box factor2. V?

116. General nD region dilated factor r>0, prove formula.

117. Partial dilation one x-direction factor 4 in R2 and R3. Area/volume factor?

118. Buktikan centered cube decomposition formula pyramid.

119. Buktikan corner cube decomposition formula pyramid.

120. General base S bukan square bagaimana prove pyramid formula?

121. Cone r=6, height8, slant10. Volume?

122. Pyramid base regular hex side4, height9, skew apex uncertain. Volume? Surface area unique?

123. Pyramid base square side6, all lateral faces equilateral. Surface area?

124. Cone base area changes ×9, height unchanged. V factor?

125. Cross-section pyramid at h from apex and H full, ratio lengths and area?

126. Frustum of pyramid height12 with top cut from apex3, V_total128. V_top/remaining?

127. Jika sebuah soal memberi 'base 220m²' vs 'side220m' dengan height yang sama, mengapa tak boleh menukar?

128. Buat cylinder approximations hemisphere radius1. Mengapa lower radius ujung atas, upper ujung bawah?

129. Untuk n=6, list squared radii lower cylinders.

130. Buktikan upper minus lower hemisphere equals π/n.

131. Buktikan sum tanpa kuadrat menuju 1/2 via staircase.

132. Buktikan sum dengan kuadrat menuju1/3 via square pyramid.

133. Verifikasi exact formula ∑k²=n(n+1)(2n+1)/6 via telescoping.

134. Derive unit hemisphere volume then ball radius r.

135. Kenapa radius r sphere area formula hasil surface, bukan volume?

136. Buktikan thin annulus expression B/h=2πr+πh dan limit.

137. Gunakan thin shell limit derive area.

138. Tuliskan dan buktikan power4 binomial by multiplying power3.

139. Buktikan power5 expansion dari power4.

140. Jika radius ball r doubled, V,SA factors?

141. Volume ball radius4 previously hypothesis. Sekarang exact?

142. Berikan CSA formula right cone jika slant s.

143. Given surface area sphere 100π. Radius and volume?

## 8. Evaluasi mandiri

1. Box 5×7×9, V and SA?

2. Box 4×8×12, V and SA?

3. Box 2×4×8, V and SA?

4. Cylinder and cone same r=5,h=6. V each?

5. Cylinder and cone same r=8,h=9. V each?

6. Cylinder and cone same r=3,h=7. V each?

7. Ball radius3, V and sphere area?

8. Ball radius5, V and sphere area?

9. Ball radius8, V and sphere area?

10. n=3 undercylinders hemisphere unit. Compute L_n and bounds gap.

11. n=5 undercylinders hemisphere unit. Compute L_n and bounds gap.

12. Apa difference perpendicular height and slant height?

13. Buktikan cylinder volume BH untuk base arbitrary regular region.

14. Shear x+ky,y preserve area? Proof.

15. If prism skew changes but base,height same, V or SA?

16. Buktikan cube corner partition memberi pyramid volume1/3.

17. Buktikan general cone formula via square approximation.

18. Pyramid original V=216, cut top height 1/3 H. Top and frustum?

19. Derive sphere volume from lower sums.

20. Why sum k²/n³→1/3 geometrically?

21. Derive circumference from thin annulus.

22. Derive sphere area from thin shell and state assumption.

23. Expand (a+b)^4, show coefficients.

24. Expand (a+b)^5 from power4.

25. Mixed scale 3D factors 2,1/2,5. Factor V?

## 9. Pembahasan latihan

1. $V=105$ cm³, $A=2(15+21+35)=142$ cm².

2. $V=192$ cm³, $A=2(24+32+48)=208$ cm².

3. $V=154$ cm³, $A=2(14+22+77)=226$ cm².

4. $V=125$ cm³, $A=2(25+25+25)=150$ cm².

5. $V=480$ cm³, $A=2(48+60+80)=376$ cm².

6. $V=24$ cm³, $A=2(6+8+12)=52$ cm².

7. $V=1620$ cm³, $A=2(108+135+180)=846$ cm².

8. $V=260$ cm³, $A=2(20+52+65)=274$ cm².

9. $V=45\pi$, $A=48\pi$.

10. $V=112\pi$, $A=88\pi$.

11. $V=200\pi$, $A=130\pi$.

12. $V=48\pi$, $A=56\pi$.

13. $V=360\pi$, $A=192\pi$.

14. $V=441\pi$, $A=224\pi$.

15. $V=25\pi$, $A=32.5\pi$.

16. $V=14\cdot10=140$.

17. $V=15\cdot8=120$.

18. $V=18\cdot6=108$.

19. $V=36\cdot11=396$.

20. $B=24\sqrt3$; $V=240\sqrt3$, $SA=240+48\sqrt3$.

21. $B=54\sqrt3$; $V=432\sqrt3$, $SA=288+108\sqrt3$.

22. $B=\frac{75}{2}\sqrt3$; $V=450\sqrt3$, $SA=360+75\sqrt3$.

23. $B=96\sqrt3$; $V=1056\sqrt3$, $SA=528+192\sqrt3$.

24. $6\sqrt3$.

25. $36\sqrt3$.

26. $72\sqrt3$.

27. $160\sqrt3$.

28. $\frac{243}{4}\sqrt3$.

29. $\Delta h=\frac{10}{9}/\pi$ cm.

30. $\Delta h=\frac{5}{4}/\pi$ cm.

31. $\Delta h=\frac{3}{4}/\pi$ cm.

32. $\Delta h=2/\pi$ cm.

33. $\Delta h=4/\pi$ cm.

34. $V=168$, $L=4\sqrt3$; $SA=2ab+2ah+2bL=104+14(4\sqrt3)$.

35. $V=240$, $L=16$; $SA=2ab+2ah+2bL=140+12(16)$.

36. $V=75$, $L=5\sqrt2$; $SA=2ab+2ah+2bL=60+10(5\sqrt2)$.

37. $V=216$, $L=6\sqrt3$; $SA=2ab+2ah+2bL=156+8(6\sqrt3)$.

38. $9(2)^3=72$.

39. $30(3)^3=810$.

40. $64(0.5)^3=8$.

41. $100(1.5)^3=337.5$.

42. $80(0.25)^3=1.25$.

43. $40(2)(3)(0.5)=120$.

44. $12(0.5)(2)(4)=48$.

45. $100(2)(2)(2)=800$.

46. $36(1)(3)(2)=216$.

47. $21\pi$.

48. $75\pi$.

49. $256\pi$.

50. $80\pi$.

51. $120\pi$.

52. $\frac{20}{3}\pi$.

53. $H=4$, $V=12\pi$.

54. $H=12$, $V=100\pi$.

55. $H=15$, $V=320\pi$.

56. $H=8$, $V=96\pi$.

57. $H=24$, $V=392\pi$.

58. $21$.

59. $\frac{128}{3}$.

60. $120$.

61. $75$.

62. $196$.

63. $\frac{320}{3}$.

64. $a=2\sqrt3, \ell=4\sqrt{3}$; $V=48\sqrt3$, $SA=12(2\sqrt3+4\sqrt{3})$.

65. $a=3\sqrt3, \ell=\sqrt{91}$; $V=144\sqrt3$, $SA=18(3\sqrt3+\sqrt{91})$.

66. $a=4\sqrt3, \ell=2\sqrt{37}$; $V=320\sqrt3$, $SA=24(4\sqrt3+2\sqrt{37})$.

67. $a=5\sqrt3, \ell=\sqrt{219}$; $V=600\sqrt3$, $SA=30(5\sqrt3+\sqrt{219})$.

68. $H=1\sqrt2$, $V=\frac{4}{3}\sqrt2$.

69. $H=2\sqrt2$, $V=\frac{32}{3}\sqrt2$.

70. $H=3\sqrt2$, $V=36\sqrt2$.

71. $H=4\sqrt2$, $V=\frac{256}{3}\sqrt2$.

72. $V_{whole}=192$, $V_{top}=3$, $V_{remaining}=189$.

73. $V_{whole}=135$, $V_{top}=5$, $V_{remaining}=130$.

74. $V_{whole}=83.33333333333333$, $V_{top}=\frac{2}{3}$, $V_{remaining}=\frac{248}{3}$.

75. $V_{whole}=144$, $V_{top}=18$, $V_{remaining}=126$.

76. $V_{whole}=54$, $V_{top}=2$, $V_{remaining}=52$.

77. $V=\frac{4}{3}\pi$, $SA=4\pi$.

78. $V=\frac{32}{3}\pi$, $SA=16\pi$.

79. $V=36\pi$, $SA=36\pi$.

80. $V=\frac{256}{3}\pi$, $SA=64\pi$.

81. $V=288\pi$, $SA=144\pi$.

82. $V=\frac{2048}{3}\pi$, $SA=256\pi$.

83. $V=\frac{4000}{3}\pi$, $SA=400\pi$.

84. $V=2304\pi$, $SA=576\pi$.

85. $r=\frac{3}{2}$, $V=\frac{9}{2}\pi$, $SA=9\pi$.

86. $r=2$, $V=\frac{32}{3}\pi$, $SA=16\pi$.

87. $r=3$, $V=36\pi$, $SA=36\pi$.

88. $r=5$, $V=\frac{500}{3}\pi$, $SA=100\pi$.

89. $r=6$, $V=288\pi$, $SA=144\pi$.

90. $r=9$, $V=972\pi$, $SA=324\pi$.

91. $L_n=\pi(1-5/8)=\frac{3}{8}\pi$, $U_n=L_n+\pi/2=\frac{7}{8}\pi$, gap $\pi/2$.

92. $L_n=\pi(1-14/27)=\frac{13}{27}\pi$, $U_n=L_n+\pi/3=\frac{22}{27}\pi$, gap $\pi/3$.

93. $L_n=\pi(1-30/64)=\frac{17}{32}\pi$, $U_n=L_n+\pi/4=\frac{25}{32}\pi$, gap $\pi/4$.

94. $L_n=\pi(1-55/125)=\frac{14}{25}\pi$, $U_n=L_n+\pi/5=\frac{19}{25}\pi$, gap $\pi/5$.

95. $L_n=\pi(1-91/216)=\frac{125}{216}\pi$, $U_n=L_n+\pi/6=\frac{161}{216}\pi$, gap $\pi/6$.

96. $L_n=\pi(1-204/512)=\frac{77}{128}\pi$, $U_n=L_n+\pi/8=\frac{93}{128}\pi$, gap $\pi/8$.

97. $L_n=\pi(1-385/1000)=\frac{123}{200}\pi$, $U_n=L_n+\pi/10=\frac{143}{200}\pi$, gap $\pi/10$.

98. $V_h=\frac{76}{3}\pi$, $hS(r)=16\pi$.

99. $V_h=\frac{148}{3}\pi$, $hS(r)=36\pi$.

100. $V_h=\frac{608}{3}\pi$, $hS(r)=128\pi$.

101. $V_h=\frac{508}{3}\pi$, $hS(r)=144\pi$.

102. $V_h=\frac{28}{3}\pi$, $hS(r)=4\pi$.

103. 1000 cm³, 1000mL, 1L.

104. Surface area jumlah six faces dengan unit²; volume isi dengan unit³.

105. Extrude inner/outer rectangular sets; masing-masing V=B h dari boxes, approximation gap h(Aupper−Alower)→0.

106. Tidak, ray sejajar base tidak mencapai jarak perpendicular positif.

107. Same cards and thickness; each horizontal cross-section translates with equal area. Continuum case relies on slice approximation/Cavalieri.

108. Parallelogram citra base a height b. Approximate by finite disjoint rectangles; image parallelograms preserve area and gap.

109. Setiap perpendicular height dari L ke AB sama; area AB·h/2 tetap.

110. V sama; SA tidak harus sama. Face heights berubah.

111. 4×1/2=2.

112. Base profile rectangle36 + roof triangle12=48; volume1440 m³.

113. 8·5/2·6=120.

114. 27,9,3.

115. 16.

116. Each n-box product n sides multiplies by rⁿ; approximate region by boxes.

117. 4 and4, not16 or64.

118. 6 congruent pyramids base a² height a/2 share center; volume a³/6=(1/3)BH. Partial vertical scale and shear generalize.

119. Three regions by largest coordinate share apex origin, face x=a,y=a,z=a, congruent symmetric; each a³/3.

120. Inner/outer base-grid square union approximation, each cone to same apex volume H B_i/3, sum bounds and gap→0.

121. π36·8/3=96π. Slant tidak digunakan sebagai height.

122. Base24√3, V72√3; surface not unique without apex positioning/slant.

123. Base36 +4·9√3 =36+36√3.

124. 9.

125. h/H dan (h/H)².

126. vtop=128(1/4)^3=2, remaining126.

127. Area 220 m² vs area 48,400 m², beda faktor220; satuan menentukan hubungan.

128. Radius√(1−z²) decreases for z≥0; upper endpoint smallest cross-section in slice.

129. 35/36,32/36,27/36,20/36,11/36,0.

130. Sum area differences telescope, only top and bottom cross-sections remain: π(1−0)/n.

131. Upper-lower rectangle stairs on unit square enclose diagonal triangle area 1/2, gap1/n.

132. Upper/lower boxes height1/n, square side k/n or (k−1)/n. Enclose square-base pyramid height1, volume1/3, gap1/n.

133. Jumlahkan (k+1)^3−k³=3k²+3k+1, substitute ∑k=n(n+1)/2, solve ∑k².

134. L_n=π(1−sum k²/n³)→2π/3. Gap→0, double hemisphere to4π/3, scale by r³.

135. Area unit squared; shell difference volume divided by thickness unit length yields area; sphere boundary vs ball content.

136. Expand π[(r+h)²−r²] =2πrh+πh²; divide h>0, h→0.

137. Vdiff/h=4π/3(3r²+3rh+h²)→4πr²; bounds inner/outer surface via smooth shell; this is area formula.

138. Multiply (a+b)(a³+3a²b+3ab²+b³), collect =a⁴+4a³b+6a²b²+4ab³+b⁴.

139. Multiply by (a+b), collect coefficients1,5,10,10,5,1.

140. 8 and4.

141. 4π·64/3 =256π/3, proved via sums/cylinder and scaling.

142. Surface lateral πrs (derived later via sector when unrolled; not used for volume here), base πr². Volume formula uses perpendicular height H.

143. r=5, V=500π/3.

## 10. Pembahasan evaluasi

1. $315$ and $286$.

2. $384$ and $352$.

3. $64$ and $112$.

4. $150\pi$ and $50\pi$.

5. $576\pi$ and $192\pi$.

6. $63\pi$ and $21\pi$.

7. $36\pi$, $36\pi$.

8. $\frac{500}{3}\pi$, $100\pi$.

9. $\frac{2048}{3}\pi$, $256\pi$.

10. $L_n=\frac{13}{27}\pi$, gap $\pi/3$.

11. $L_n=\frac{14}{25}\pi$, gap $\pi/5$.

12. Height jarak shortest perpendicular plane, slant along inclined side/edge. V formula uses perpendicular.

13. Extrude grid boxes, area bounds multiply H; gap→0.

14. Rectangle→parallelogram base and height same, approximations preserve area.

15. V unchanged by shear; SA may vary.

16. Tiga regions maximal coordinate corresponding to face, congruent symmetry and fill cube; each a³/3.

17. Sum pyramid from common apex over grid base partitions, volume H/3 times area; bounds converge.

18. 8 and208.

19. L_n=π(1−sum k²/n³)→2π/3, U_n−L_n→0. Double half and scale r³.

20. Box staircase encloses unit square pyramid of volume1/3, lower/upper gap1/n.

21. ch<B<Ch, divide h, expansion 2πr+πh; scaling implies C→c, squeeze.

22. Smooth surface patch inner/outer volume bounds; expand and divide h, middle→4πr². Invariance area scale helps outer tends inner, requires surface approximation.

23. Multiplication power3 by a+b yields a⁴+4a³b+6a²b²+4ab³+b⁴.

24. a⁵+5a⁴b+10a³b²+10a²b³+5ab⁴+b⁵.

25. 5 (product), not 7.5.

## 11. Gerbang penguasaan dan kredit

Target 20/25, benar seluruh faktor dimension, height/slant, proof pyramid and sphere. Kembali ke §3–5 jika tertukar faktor r²/r³. R8 Bab 9 seluruh §§1–5 hlm.261–294 dibaca termasuk latihan akhir power4 dan power5. Satuan historis ambigu pada soal pyramid dijelaskan sebagai dua model, bukan klaim real. Limit shell berdasarkan smooth surface dan approximation principle; teori integral formal menyusul. Selanjutnya vektor dan dot product pada R8 Bab10.
