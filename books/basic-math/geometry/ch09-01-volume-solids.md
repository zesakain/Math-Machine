# Bab 9.1 — Volume, prisma, kerucut, bola, dan luas permukaan

**Sumber:** R8 Bab 9 §§1–5 hlm. 261–294; seluruh latihan pada batas setiap seksi dibaca. R1 §7.1 mengasumsikan volume unit ball untuk latihan ellipsoid; di sini rumus itu dibuktikan. Pembuktian volume dan surface area memperjelas batas asumsi pengukuran/limit, bukan mengganti visualisasi dengan rumus hafalan.

## 1. Apa yang diukur?

Jika persegi sisi satu meter adalah satu m², kubus sisi satu meter adalah satu m³. Tiga faktor panjang, bukan sekadar luas yang diberi satuan berbeda. Bayangkan menumpuk kubus satuan: 3 kubus arah x, 4 arah y, 5 arah z, total 60 kubus, volume60 m³ jika unit satu meter. Luas seluruh enam bidang sisi persegi panjang solid bukan volume: luas permukaan $2(ab+bc+ca)$, satuan m², sementara volume $abc$, satuan m³. 
     
| Istilah | Asal | Makna/status |
|---|---|---|
| Volume | Latin *volumen*, gulungan; makna matematis ukuran ruang. | Ukuran daerah 3D dalam kubus satuan, bersifat additif dan invarian isometri. |
| Kubus | Yunani *kybos*, dadu. | Box dengan tiga dimensi sisi sama. |
| Prisma | Yunani *prisma*, sesuatu yang digergaji. | Silinder umum beralas poligon, irisan sejajar alas adalah translasi alas. |
| Silinder | Yunani *kylindros*, benda penggulung. | Solid hasil extrusi alas dalam suatu arah dengan tinggi tegak lurus tetap; circular silinder adalah kasus alas cakram. |
| Sejajar ruang | Dua bidang yang tidak berpotongan (atau coincident pada konvensi inklusif). | Tinggi antar bidang diukur tegak lurus. |
| Geseran | Bahasa Inggris *geseran*, bergeser/menggeser. | Pemetaan lapisan yang menggeser sejajar arah tertentu secara linear, bukan sembarang stretch. |
| Parallelepiped | Yunani *parallēlos*, sejajar, dan *epipedon*, bidang. | Prism beralas jajargenjang; R8 memulai persegi panjang-alas prisma miring. |
| Kerucut | Yunani *kōnos*, untuk kerucut, bentuk runcing. | Gabungan semua ruas dari puncak ke titik alas bidang. |
| Piramida | Yunani *pyramis*, piramida. | Kerucut umum dengan alas poligon. |
| Bangun terpancung | Latin *bangun terpancung*, potongan. | Bagian kerucut/piramida di antara dua bidang sejajar alas, setelah ujung diambil. |
| Permukaan bola | Yunani *sphaira*, benda bulat. | Permukaan semua titik pada jarak r dari pusat; *bola* ialah isi dan batas. |
| Lapisan | Inggris kulit/cangkang. | Lapisan antara dua balls concentric. |
| Cavalieri | Nama Bonaventura Cavalieri, matematikawan. | Ideal pengukuran: solids dengan penampang-penampang equal luas di tiap level dan equal tinggi punya volume sama; dijelaskan melalui pendekatan. |
| Atas/jumlah bawah | Penjumlahan batas atas/bawah. | Jumlah volume potongan yang mengapit solid, menuju nilai yang sama bila selisih→0. |

Definisi volume dimulai dengan kubus satuan. Kita memakai sifat penjumlahan volume untuk daerah yang interiornya tidak tumpang tindih, dan ketidakberubahan volume oleh gerak kaku. Untuk daerah yang cukup teratur, volume dapat didekati dengan kotak-kotak kecil.

Rumus dasar sebuah balok adalah $V=abc$. Bayangkan kubus-kubus satuan pada balok dengan panjang sisi bilangan bulat. Pengukuran memperluas gagasan ini ke panjang rasional dan real.

Satuan volume juga mengikuti ketiga dimensi. Satu liter adalah $1\,\mathrm{dm}^3=1000\,\mathrm{cm}^3$. Satu mililiter adalah $1\,\mathrm{cm}^3$. Mengubah meter kubik ke sentimeter kubik mengalikan nilai numeriknya dengan $100^3=1.000.000$, bukan 100.

## 2. Prisma tegak dan miring

![Prisma tegak, miring, dan potongan tinggi](assets/prism-shear.svg)

Ambil daerah $S$ pada bidang $z=0$, dengan luas alas $B$. Silinder tegak setinggi $H>0$ terdiri atas titik-titik

```math
\{(x,y,z):(x,y)\in S,\ 0\le z\le H\}.
```

Jika alasnya persegi panjang dengan sisi $a,b$, volumenya $abH$. Jika alasnya cakram berjari-jari $r$, luas alasnya $\pi r^2$ dan volumenya $\pi r^2H$. Jika alasnya berupa poligon, bangunnya disebut prisma tegak.

Untuk prisma beralas segitiga sama sisi dengan panjang sisi $s$, luas alasnya $s^2\sqrt3/4$. Jadi volumenya $Hs^2\sqrt3/4$.
     
Mengapa seluruh contoh ini mempunyai bentuk $V=BH$? Bagi bidang alas menjadi kotak-kotak kecil. Bentuk gabungan kotak dalam dan gabungan kotak luar yang mengapit $S$.

Bentangkan masing-masing kotak secara tegak setinggi $H$. Kotak alas berluas $a$ menghasilkan balok bervolume $aH$. Karena itu, volume gabungan dalam dan luar berbeda sebesar $H$ kali selisih luas alasnya.

Jika $S$ terukur Jordan, selisih luas tersebut dapat dibuat sekecil apa pun. Prinsip apit memberi

```math
V=BH.
```

Argumen ini memakai definisi volume dan pendekatan, bukan penampilan bangun.

**Silinder miring.** Pilih arah $D=(u,v,w)$ dengan $w>0$, dan gerakkan setiap titik $(x,y,0)$ pada alas sepanjang arah itu hingga mencapai tinggi tegak lurus $H$.

Pada ketinggian $z$, posisinya menjadi

```math
\left(x+\frac{uz}{w},\ y+\frac{vz}{w},\ z\right),\qquad 0\le z\le H.
```

Setiap penampang horizontal merupakan translasi alas sebesar $(uz/w,vz/w)$. Jadi luas semua penampang sama, yaitu $B$. Dengan prinsip penampang sama yang dijelaskan di bawah, volumenya juga $BH$.

Jika $w=0$, arah sejajar dengan alas dan tidak menghasilkan bangun ruang dengan tinggi positif.

Panjang rusuk miring $L$ tidak sama dengan tinggi tegak lurus. Jika rusuk membentuk sudut $\theta$ terhadap bidang alas, berlaku $H=L\sin\theta$. Misalnya rusuk panjang 10 dengan sudut $30^\circ$ memberikan tinggi 5. Jangan mengganti $H$ dengan 10 pada rumus volume.

### 2.1 Shearing sebagai transformasi

Dalam bidang, definisikan transformasi geseran

```math
\mathcal S_k(x,y)=(x+ky,y).
```

Setiap garis horizontal digeser menurut koordinat tingginya. Persegi panjang dengan alas $a$ dan tinggi $b$ berubah menjadi jajargenjang dengan alas serta tinggi yang sama. Luasnya tetap $ab$. Untuk segitiga beralas horizontal, tinggi juga tetap, sehingga luasnya tidak berubah.

Jika daerah terukur Jordan, kita dapat mengapitnya dengan gabungan persegi panjang. Hasil transformasi kotak-kotak itu berupa jajargenjang dengan luas masing-masing tetap. Geseran mempunyai invers dan mempertahankan ketidaktumpangtindihan interior, sehingga selisih luas batas dalam dan luar sama.

Geseran dalam arah lain mempunyai sifat serupa setelah kita merotasi sistem koordinat. Jangan anggap semua peregangan adalah geseran: menggandakan koordinat $x$ saja akan menggandakan luas.

Dalam ruang, transformasi geseran dapat ditulis

```math
\mathcal T(x,y,z)=(x+az,y+bz,z).
```

Penampang horizontal bergeser, tetapi luasnya tetap. Bayangkan susunan kartu yang setiap kartunya digeser mendatar. Jumlah kartu dan ketebalan susunan tidak berubah.

Untuk benda kontinu, kita dapat mendekatinya dengan lapisan-lapisan tipis. Pada setiap ketinggian, geseran mempertahankan luas penampang. Jika ukuran volume sesuai dengan pendekatan lapisan tersebut, volume juga tetap. Secara alternatif kita dapat memakai **prinsip Cavalieri**: jika dua benda mempunyai luas penampang yang sama pada setiap ketinggian, volumenya sama.

R8 Teorema 9-2 dan 9-3 menggunakan gagasan ini secara intuitif. Bukti melalui integral penampang akan kita pelajari dalam kalkulus. Silinder miring diperoleh dari silinder tegak dengan transformasi geseran ini, sehingga mempunyai volume yang sama.
     
**Contoh.** Sebuah paralelepiped mempunyai alas persegi panjang $a=4,b=7$, tinggi $H=6$, dan geseran mendatar searah sisi $a$. Rusuk miring membentuk sudut $60^\circ$ terhadap bidang alas.

Panjang rusuk miring:

```math
L=\frac{6}{\sin 60^\circ}=\frac{6}{\sqrt3/2}=4\sqrt3.
```

Volumenya:

```math
V=4\cdot7\cdot6=168.
```

Luas permukaan harus dihitung per pasangan sisi:

- Dua alas memiliki jumlah luas $2ab=56$.
- Dua sisi lateral yang memuat arah geseran memiliki alas 4 dan tinggi tegak lurus 6. Jumlah luasnya $2\cdot4\cdot6=48$.
- Dua sisi lateral dengan alas 7 yang tegak lurus terhadap arah geseran memiliki tinggi dalam bidang sisi sebesar $L$. Jumlah luasnya $2\cdot7\cdot4\sqrt3=56\sqrt3$.

Luas permukaan total adalah $104+56\sqrt3$. Volume cukup ditentukan oleh luas alas dan tinggi tegak lurus, tetapi luas permukaan benda miring pada umumnya memerlukan informasi tambahan.

Silinder tegak alas r=2.5 cm, length12 cm memberi V=75π cm³. Jika r dikalikan dua dan h dibagi dua, V baru π(2r)²(h/2)=2V; bukan sama. Jika semua panjang ×2, volume ×8 dan lateral/total luas permukaan ×4. Silinder umum miring dengan circular alas dan H diketahui volumenya πr²H, tetapi curved luas lateral tidak otomatis 2πrH bila miring. 

### 2.2 Model

- Prisma tent alas segitiga alt=4,alas=7, length9. Volume $7\cdot4/2\cdot9=126$ unit³. Bangunan length30 m, width10 m, eaves tinggi4 m dan peak tinggi7 m. Penampang persegi panjang 10×4 dan segitiga roof tinggi3, base10; volume $(40+15)30=1650$ m³. Ini volume geometris dari ruang ideal, bukan perhitungan tagihan pemanas nyata yang juga dipengaruhi insulasi dan sirkulasi.
- Prisma tegak segi enam beraturan sisi5, tinggi12. Alas $3(25)\sqrt3/2=75\sqrt3/2$, volume $450\sqrt3$. Luas lateral keliling alas ×H =30×12=360; total =360+75√3. Jika prisma miring, lateral rumus itu perlu bidang sisi heights yang tepat.
- Graduated silinder radius2 cm, tiap mark menunjukkan 10 mL. $\Delta V=10$ cm³ dan base4π cm², jarak antar marking $10/(4\pi)=5/(2\pi)$ cm. Jika silinder diameter4, radius2 bukan4. Jika vessel berubah radius terhadap tinggi, intervals tidak seragam.
- Untuk segitiga dengan alas AB pada satu garis dan puncak X di garis sejajar lain, tinggi tetap h, luas BH/2 sama; ini prototipe geseran. Jangan mengira bentuk dan perimeternya ikut sama.

## 3. Dilatasi volume seragam dan parsial

Pada dilatasi seragam berfaktor $r>0$, balok dengan panjang sisi $a,b,c$ berubah menjadi balok dengan panjang sisi $ra,rb,rc$. Jadi

```math
V'=(ra)(rb)(rc)=r^3V.
```

Untuk benda terukur Jordan, pendekatan kotak-kotak dalam dan luar masing-masing berubah dengan faktor $r^3$, sehingga volume total juga berubah dengan faktor tersebut.

Panjang rusuk berubah dengan faktor $r$, sedangkan luas permukaan biasa berubah dengan faktor $r^2$.

Contoh kubus sisi 4 yang dilatasi dengan faktor 3:

- Volume semula 64, volume baru $64\cdot27=1728$.
- Luas permukaan semula 96, luas baru $96\cdot9=864$.

Faktor di antara 0 dan 1 memperkecil benda. Faktor 0 membuat benda menyusut menjadi titik. Apabila faktor negatif diperbolehkan, faktor volume adalah $|r|^3$, bukan volume negatif.
     
Dilatasi parsial pada satu sumbu dapat ditulis $(x,y,z)\mapsto(x,y,rz)$, dengan $r>0$. Balok $a\times b\times c$ berubah menjadi $a\times b\times rc$, sehingga volumenya hanya dikalikan $r$.

Dalam bidang, pemetaan $(x,y)\mapsto(x,ry)$ juga mengalikan luas dengan $r$. Secara umum, penskalaan campuran $(x,y,z)\mapsto(ax,by,cz)$ mengalikan volume dengan $abc$ untuk faktor positif $a,b,c$. Buktinya sama melalui balok dan pendekatan.

Pada ruang berdimensi empat, dilatasi seragam mengalikan ukuran empat dimensi dengan $r^4$. Dalam dimensi $n$, faktor yang bersesuaian adalah $r^n$. Panjang, luas, dan volume merupakan kasus dimensi 1, 2, dan 3.
     
Catatan: teorema volume bola akan memakai penskalaan seragam r³, **bukan** teorema volume kerucut yang kadang salah dirujuk di R8 hlm.281 (seharusnya Teorema 9-4, bukan9-7). Partial one-axis dilatasi berguna untuk mengubah tinggi piramida tanpa mengubah alas.

## 4. Kerucut, piramida dan faktor sepertiga

![Dua dekomposisi kubus menjadi piramida](assets/pyramid-decomposition.svg)

Untuk S pada bidang z=0 dan P=(p_x,p_y,H) dengan H>0, generalized kerucut ialah gabungan ruas dari P ke tiap X∈S. Semua titik-titik dapat ditulis $P+t(X-P)$, 0≤t≤1. Bidang yang sejajar alas pada jarak h dari puncak memotong kerucut pada t=h/H, sehingga penampang adalah dilatasi alas dengan faktor h/H relatif P (ditambah posisi bidang). Luas penampang $B(h/H)^2$. Jika alas poligon, piramida; jika alas lingkaran dan P di atas pusat, kerucut lingkaran tegak. Jika puncak horizontally bergeser dari pusat, kerucut miring. Tinggi H selalu jarak tegak lurus puncak ke alas bidang. 
     
**Teorema 9-8** $V=\frac13BH$.
     
**Bukti pertama: kubus dengan puncak di pusat.** Ambil kubus dengan panjang sisi $a$ dan pusat $P$. Hubungkan $P$ ke seluruh titik pada enam sisi kubus. Terbentuk enam piramida kongruen.

Interior piramida tidak tumpang tindih. Setiap sinar dari pusat hingga permukaan kubus bertemu salah satu sisi, kecuali sinar yang tepat melalui rusuk atau pojok batas bersama. Keenam piramida mempunyai volume yang sama karena simetri kubus.

Volume tiap piramida adalah $a^3/6$. Luas alasnya $a^2$ dan tingginya $a/2$. Maka

```math
\frac{a^3}{6}=\frac{a^2(a/2)}3=\frac{BH}3.
```

Dengan dilatasi parsial pada arah tegak lurus alas, tinggi $a/2$ dapat diubah menjadi $H$ tanpa mengubah alas. Volume berubah dengan faktor $2H/a$, sehingga hasilnya $a^2H/3$. Melalui geseran, puncak dapat digeser secara horizontal tanpa mengubah volume. Jadi rumus berlaku juga untuk piramida miring beralas persegi.
     
**Bukti kedua: kubus dengan puncak di pojok.** Ambil kubus $[0,a]^3$ dan titik puncak $P=(0,0,0)$. Hubungkan $P$ dengan tiga sisi pada bidang $x=a$, $y=a$, dan $z=a$.

Setiap titik selain $P$ berada pada salah satu piramida berdasarkan koordinat terbesarnya. Bila dua koordinat sama pada nilai maksimum, titik tersebut berada pada batas bersama. Pertukaran sumbu koordinat menunjukkan ketiga piramida kongruen.

Volume tiap piramida adalah $a^3/3$, dengan luas alas $a^2$ dan tinggi $a$. Melalui dilatasi parsial dan geseran seperti pada bukti pertama, rumus diperluas ke semua piramida beralas persegi.
     
Bukti pertama membentuk piramida tegak lalu memperluasnya melalui geseran. Bukti kedua membuat faktor $1/3$ terlihat langsung.

Untuk daerah alas yang bukan persegi, gunakan gabungan persegi kecil dari dalam dan luar yang mengapit alas. Hubungkan masing-masing persegi kecil ke puncak $P$ yang sama. Interior piramida-piramida itu tidak tumpang tindih karena setiap sinar dari $P$ memotong bidang alas tepat sekali.

Jika luas gabungan persegi dalam dan luar berturut-turut $B_{\rm in}$ dan $B_{\rm out}$, batas volume menjadi

```math
\frac13HB_{\rm in}\le V\le\frac13HB_{\rm out}.
```

Karena selisih luas dapat dibuat sekecil apa pun untuk alas terukur Jordan, prinsip apit memberi $V=BH/3$.

Cara lain menggunakan integral penampang, $V=\int_0^HB(h/H)^2\,dh=BH/3$. Cara tersebut akan dibuktikan dalam kalkulus; kita tidak menjadikannya premis di sini.
     
Contoh circular kerucut radius5, height9: V=75π. Piramida beralas persegi sisi6, height8: V=96. Jika r alas double dengan H fixed, volume ×4; jika seluruh lengths ×2, volume×8. Jika kerucut tinggi miring s diketahui untuk kerucut lingkaran tegak, H=$\sqrt{s^{2}-r^{2}}$ (syarat s>r); miring s bukan tinggi. Volume kerucut miring dengan tinggi H dan luas alas B tetap BH/3. 

### 4.1 Surface area pyramid dan model slicing

Piramida tegak beralas segi enam beraturan sisi alas s, tinggi H, puncak projection pusat. Alas apothem $a=s\sqrt3/2$, tinggi miring of lateral triangular bidang sisi $\ell=\sqrt{H^{2}+a^{2}}$, not rusuk lateral from puncak to pojok. Alas luas $3sa$, lateral total $6(s\ell/2)=3s\ell$, total surface $3s(a+\ell)$, volume $saH$. Contoh s=6,H=8, a=3√3, $\ell=\sqrt{91}$, total $18(3\sqrt3+\sqrt{91})$, volume $144\sqrt3$. Jika puncak tidak di atas pusat, sisi-sisi lateral miring heights bisa berbeda; H dan alas saja tidak cukup untuk SA. 
     
Piramida beralas persegi dengan alas sisi s dan empat lateral segitiga sama sisi sisi s. Semua lateral rusuk s membuat puncak projection pusat O (sama jarak ke empat titik-titik sudut; proyeksi berjarak sama). Jarak pusat ke pojok $s/\sqrt2$, maka tinggi $s/\sqrt2$ dari $H^{2}+(s/\sqrt2)^2=s^{2}$. Volume $s^{3}/(3\sqrt2)$. Luas permukaan alas s² ditambah 4 equilateral bidang sisi masing-masing $s^{2}\sqrt3/4$, total $s^{2}(1+\sqrt3)$.
     
R8 hlm. 280 menyebut ukuran piramida sejarah dengan frasa “220 m² at base” dan tinggi 146,59 m. Tidak jelas apakah yang dimaksud luas alas atau panjang sisi alas persegi.

Sebagai **soal model**, mari hitung kedua kemungkinan:

- Jika luas alas benar-benar $220\,\mathrm m^2$, volume $\frac13(220)(146.59)\approx10.750\,\mathrm m^3$.
- Jika alas persegi mempunyai sisi $220\,\mathrm m$, volume $\frac13(220^2)(146.59)\approx2.365.000\,\mathrm m^3$.

Kedua interpretasi sangat berbeda. Jangan diam-diam mengubah satuan atau mengklaim hasil sebagai ukuran sejarah yang pasti. Jika bangunan terisi penuh oleh kubus satuan, jumlah kubus secara ideal sama dengan volume dalam meter kubik. Pada kenyataannya susunan, mortar, ruang kosong, dan pemotongan turut menentukan jumlah bahan.
     
Irisan sejajar alas: setiap sinar puncak memotong pada parameter sama h/H; in alas triangular piramida, setiap penampang segitiga sebangun alas dengan skala h/H (SSS ratios, atau dilatasi). Luas rasio $(h/H)^{2}$, volume small top to whole $(h/H)^3$. Bangun terpancung cut dengan top tinggi h from puncak: volume total minus top. Jika H=12,h=3,B=48, total192, top ratio1/64 gives3, frustum189. Jangan mengurangi $(H-h)^3$ secara langsung, bangun terpancung bukan piramida dari puncak yang sama. 
     
Contoh kerucut lingkaran tegak alas r=6, height10, potong top dengan bidang 4 dari puncak. Radius top=2.4, V_whole=120π, V_top=(4/10)^3 120π=7.68π, remaining112.32π. Jika diketahui radius kedua ends dan tinggi bangun terpancung, rumus general $V=\pi H_f(R^{2}+Rr+r^{2})/3$ dapat diturunkan dengan subtraction sebangun cones; bukan asumsi bahwa volume average radii times tinggi.

## 5. Volume bola: bukti melalui tumpukan silinder

![Silinder dalam dan luar mendekati setengah bola](assets/ball-slices.svg)

Untuk bola satuan yang berpusat di titik asal, berlaku $x^2+y^2+z^2\le1$. Karena bagian atas dan bawah mempunyai volume yang sama, cukup hitung volume setengah bola di bagian $z\ge0$.

Potong secara horizontal pada ketinggian $z=k/n$ untuk $k=0,1,\ldots,n$. Ketebalan setiap irisan adalah $1/n$. Penampang pada ketinggian $z$ berupa cakram berjari-jari $\sqrt{1-z^2}$ dan luas $\pi(1-z^2)$.

Pada bagian $z\ge0$, luas penampang menurun saat ketinggian naik. Silinder yang memakai jari-jari ujung atas $\sqrt{1-(k/n)^2}$ terletak di dalam irisan bola. Silinder dengan jari-jari ujung bawah $\sqrt{1-((k-1)/n)^2}$ meliputi irisan dari luar.

Jadi volume setengah bola $H$ diapit oleh dua jumlah berikut:

```math
L_n=\frac{\pi}{n}\sum_{k=1}^{n}\left(1-\frac{k^{2}}{n^{2}}\right)
\le H\le
U_n=\frac{\pi}{n}\sum_{k=0}^{n-1}\left(1-\frac{k^{2}}{n^{2}}\right).
```

Selisih menyusut melalui pembatalan suku: $U_n-L_n=\pi/n$. Misal n=4, kuadrat radii bawah values 15/16,12/16,7/16,0; L₄=34π/64=17π/32, U₄=L₄+π/4=25π/32. Kedua batas mengapit volume aktual. n=6 seperti sumber: kuadrat radii 35/36,32/36,27/36,20/36,11/36,0; sum125/36; L₆=125π/216, U₆=161π/216. Jangan menyebutnya eksak volume hemisphere.

### 5.1 Mengapa sum kuadrat menuju sepertiga?

Mulai dari lebih sederhana: $\sum_{k=1}^n (k/n)(1/n)$ adalah luas tangga pada persegi satuan di atas garis diagonal. Luas segitiga half persegi =1/2. Atas-bawah rows selisih 1/n, jadi tangga mendekati 1/2. Aljabar pairing $\sum k=n(n+1)/2$ memberi nilai $(n+1)/(2n)\to1/2$.
     
Untuk jumlah kuadrat

```math
\frac1n\sum_{k=1}^n(k/n)^2,
```

bayangkan tumpukan balok dengan ketebalan $1/n$ dan alas persegi bersisi $k/n$. Piramida beralas persegi satuan mempunyai penampang persegi bersisi $t$ pada jarak relatif $t$ dari puncaknya.

Pada setiap irisan dari $(k-1)/n$ sampai $k/n$, gunakan dua persegi dengan panjang sisi $(k-1)/n$ dan $k/n$ sebagai batas dalam dan luar. Selisih jumlah volume atas dan bawah adalah $1/n$, setelah suku-sukunya saling menghapus.

Karena volume piramida tepat $1/3$ berdasarkan §4, kedua batas konvergen ke $1/3$. Ini membuktikan limit yang diperlukan tanpa menggunakan volume bola sebagai premis.
     
Bukti aljabar tambahan: $\sum_{k=1}^n k^{2}=n(n+1)(2n+1)/6$, dapat diturunkan dari telescoping $(k+1)^3-k^3=3k^{2}+3k+1$ dan jumlah k. Maka 

```math
\frac1{n^{3}}\sum k^{2}=\frac{(n+1)(2n+1)}{6n^{2}}
=\frac13+\frac{1}{2n}+\frac1{6n^{2}}\to\frac13.
```

Kesetaraan jumlah berhingga eksak; limit menuju1/3. Induksi dan jumlah dibahas lebih formal di R1 Bab16 nanti.
     
Substitusi:

```math
L_n=\pi\left(1-\frac1{n^{3}}\sum k^{2}\right)\to\pi(1-1/3)=\frac{2\pi}3.
```

Karena U_n−L_n→0, prinsip apit memaksa hemisphere volume $2\pi/3$, bola unit $4\pi/3$. Dilatasi 3D oleh r memberi

```math
V_{\rm ball}=\frac43\pi r^{3}.
```

Sekarang hipotesis yang sebelumnya dipakai untuk ellipsoid terbukti melalui prinsip pendekatan pada solid biasa. Permukaan bola adalah permukaan; jika ditanya volume bola, yang diukur adalah interior plus batas, bukan surface saja. Contoh r=3, V=36π; jika diameter8, radius4, V=256π/3. 
     
## 6. Luas sphere: argumen lapisan tipis

![Annulus dan shell: selisih, dibagi tebal](assets/thin-shell.svg)

Sumber R8 9.5 memberi argumen kedua untuk lingkaran circumference: jika luar radius r+h, h>0, annulus luas

```math
B_h=\pi[(r+h)^{2}-r^{2}]=2\pi rh+\pi h^{2}.
```

Pikirkan persegi panjang panjang C(r),lebar h dibungkus di sisi dalam; luas underestimate, sisi luar C(r+h) memberi overestimate. Secara geometris pada annulus halus, batas

```math
C(r)h < B_h < C(r+h)h.
```

Prinsip bahwa luas tidak berkurang saat membentangkan lapisan secara radial digunakan secara intuitif oleh sumber. Untuk lingkaran halus, prinsip ini dapat didukung dengan estimasi sektor kecil dan poligon dari Bab 8.3 B.

Bagi ketaksamaan di atas dengan $h>0$:

```math
C(r)<2\pi r+\pi h<C(r+h).
```

Dari dilatasi seragam, $C(r+h)=\frac{r+h}{r}C(r)$ untuk $r>0$. Saat $h$ mendekati nol, kedua batas mendekati $C(r)$. Maka prinsip apit memberi $C(r)=2\pi r$.

Ini pembuktian alternatif berdasarkan luas dan penskalaan panjang, bukan mengambil rumus keliling sebagai premis.
     
Sekarang permukaan bola luas s(r). Volume lapisan antara radii r,r+h:

```math
V_h=\frac43\pi[(r+h)^3-r^3]
=\frac43\pi(3r^{2}+3rh+h^{2})h.
```

Untuk permukaan bola yang mulus, ketebalan radial lapisan adalah $h$. R8 menggunakan batas berikut:

```math
s(r)h<V_h<s(r+h)h.
```

Sebuah cara memahami batas tersebut adalah membangun piramida terpancung yang kecil dengan puncak bersama di pusat bola. Luas penampang setiap piramida meningkat secara radial, sehingga volumenya diapit oleh luas penampang dalam dan luar dikalikan ketebalan.

Dengan memperhalus pembagian permukaan, batas di atas diperoleh dengan asumsi pengukuran luas permukaan yang sesuai. Potongan-potongan harus tidak tumpang tindih dan ukuran sudutnya semakin kecil. Ini argumen limit untuk permukaan bola mulus, bukan bukti umum untuk permukaan kasar atau fraktal.
     
Bagi h dan gunakan s(r+h)=((r+h)/r)^2s(r) (luas permukaan under seragam dilatasi), sehingga atas/bawah konvergen ke s(r). Tengah konvergen ke

```math
\frac43\pi\cdot3r^{2}=4\pi r^{2}.
```

Maka rumus luas permukaan bola:

```math
S=4\pi r^{2}.
```

Rumus luas permukaan bola menyatakan sebuah besaran berdimensi luas. Rumus volume bola menyatakan besaran berdimensi volume; jangan tertukar.

Contoh: bola berjari-jari 4 mempunyai luas permukaan $64\pi$ dan volume $256\pi/3$. Jika luas permukaannya $16\pi$, jari-jari 2 dan volume $32\pi/3$.

Untuk lapisan antara jari-jari 3 dan 3,1, volume eksaknya $\frac43\pi(3.1^3-27)$. Pendekatan tipis melalui luas permukaan dalam adalah $s(3)\cdot0.1=3.6\pi$, sedikit lebih kecil daripada volume eksak.

Hubungan ini juga memberi gambaran bahwa turunan volume terhadap jari-jari adalah luas permukaan. Definisi dan pembuktian formal turunan akan dipelajari pada Calculus I.
     
### 6.1 Binomial powers yang dipakai

R8 9.5 mengakhiri Bab 9 dengan latihan algebra untuk pangkat. 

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

Periksa coefficient melalui penjumlahan dua term bersebelahan (Pascal). Contoh a=2,b=1: 16+32+24+8+1=81=3⁴; power5 32+80+80+40+10+1=243=3⁵. Untuk h→0 dengan r fixed, membagi selisih cubic oleh h menyisakan 3r² + suku yang menuju nol; inilah mekanisme lapisan. Tidak memerlukan pembuktian binomial teorema untuk semua n sekarang.
     
## 7. Latihan

Berikan satuan, bedakan tegak lurus tinggi/miring, dan nyatakan kapan limit atau pendekatan digunakan.
1. Box right 3×5×7 cm. Volume dan luas surface tertutup?

2. Box right 4×6×8 cm. Volume dan luas surface tertutup?

3. Box right 2×7×11 cm. Volume dan luas surface tertutup?

4. Box right 5×5×5 cm. Volume dan luas surface tertutup?

5. Box right 6×8×10 cm. Volume dan luas surface tertutup?

6. Box right 2×3×4 cm. Volume dan luas surface tertutup?

7. Box right 9×12×15 cm. Volume dan luas surface tertutup?

8. Box right 4×5×13 cm. Volume dan luas surface tertutup?

9. Right circular silinder r=3,h=5, cari volume dan luas permukaan tertutup.

10. Right circular silinder r=4,h=7, cari volume dan luas permukaan tertutup.

11. Right circular silinder r=5,h=8, cari volume dan luas permukaan tertutup.

12. Right circular silinder r=2,h=12, cari volume dan luas permukaan tertutup.

13. Right circular silinder r=6,h=10, cari volume dan luas permukaan tertutup.

14. Right circular silinder r=7,h=9, cari volume dan luas permukaan tertutup.

15. Right circular silinder r=2.5,h=4, cari volume dan luas permukaan tertutup.

16. Prisma right dengan alas segitiga alas 4 dan tinggi 7, panjang extrusi 10. Volume?

17. Prisma right dengan alas segitiga alas 6 dan tinggi 5, panjang extrusi 8. Volume?

18. Prisma right dengan alas segitiga alas 3 dan tinggi 12, panjang extrusi 6. Volume?

19. Prisma right dengan alas segitiga alas 8 dan tinggi 9, panjang extrusi 11. Volume?

20. Prisma tegak segi enam beraturan sisi 4,tinggi 10. V dan total SA?

21. Prisma tegak segi enam beraturan sisi 6,tinggi 8. V dan total SA?

22. Prisma tegak segi enam beraturan sisi 5,tinggi 12. V dan total SA?

23. Prisma tegak segi enam beraturan sisi 8,tinggi 11. V dan total SA?

24. Prisma alas segitiga sama sisi sisi 2, tinggi 6. Volume?

25. Prisma alas segitiga sama sisi sisi 4, tinggi 9. Volume?

26. Prisma alas segitiga sama sisi sisi 6, tinggi 8. Volume?

27. Prisma alas segitiga sama sisi sisi 8, tinggi 10. Volume?

28. Prisma alas segitiga sama sisi sisi 9, tinggi 3. Volume?

29. Graduated silinder radius3 cm. Mark increment 10 mL. Jarak mark?

30. Graduated silinder radius2 cm. Mark increment 5 mL. Jarak mark?

31. Graduated silinder radius4 cm. Mark increment 12 mL. Jarak mark?

32. Graduated silinder radius1 cm. Mark increment 2 mL. Jarak mark?

33. Graduated silinder radius5 cm. Mark increment 100 mL. Jarak mark?

34. Miring parallelepiped persegi panjang alas 4×7, height6; geseran searah a, rusuk miring angle60° ke alas. V, miring L, total SA?

35. Miring parallelepiped persegi panjang alas 5×6, height8; geseran searah a, rusuk miring angle30° ke alas. V, miring L, total SA?

36. Miring parallelepiped persegi panjang alas 3×5, height5; geseran searah a, rusuk miring angle45° ke alas. V, miring L, total SA?

37. Miring parallelepiped persegi panjang alas 6×4, height9; geseran searah a, rusuk miring angle60° ke alas. V, miring L, total SA?

38. Solid volume9, seragam dilatasi 2. Volume baru?

39. Solid volume30, seragam dilatasi 3. Volume baru?

40. Solid volume64, seragam dilatasi 0.5. Volume baru?

41. Solid volume100, seragam dilatasi 1.5. Volume baru?

42. Solid volume80, seragam dilatasi 0.25. Volume baru?

43. Solid volume40, skala mixed (2,3,0.5). V baru?

44. Solid volume12, skala mixed (0.5,2,4). V baru?

45. Solid volume100, skala mixed (2,2,2). V baru?

46. Solid volume36, skala mixed (1,3,2). V baru?

47. Right kerucut radius3, tegak lurus height7. V?

48. Right kerucut radius5, tegak lurus height9. V?

49. Right kerucut radius8, tegak lurus height12. V?

50. Right kerucut radius4, tegak lurus height15. V?

51. Right kerucut radius6, tegak lurus height10. V?

52. Right kerucut radius2, tegak lurus height5. V?

53. Right kerucut radius3, miring height5. Vertical tinggi dan V?

54. Right kerucut radius5, miring height13. Vertical tinggi dan V?

55. Right kerucut radius8, miring height17. Vertical tinggi dan V?

56. Right kerucut radius6, miring height10. Vertical tinggi dan V?

57. Right kerucut radius7, miring height25. Vertical tinggi dan V?

58. Piramida beralas persegi alas side3, height7 (right atau miring). Volume?

59. Piramida beralas persegi alas side4, height8 (right atau miring). Volume?

60. Piramida beralas persegi alas side6, height10 (right atau miring). Volume?

61. Piramida beralas persegi alas side5, height9 (right atau miring). Volume?

62. Piramida beralas persegi alas side7, height12 (right atau miring). Volume?

63. Piramida beralas persegi alas side8, height5 (right atau miring). Volume?

64. Piramida tegak beralas segi enam beraturan alas side4, height6. V dan total surface?

65. Piramida tegak beralas segi enam beraturan alas side6, height8. V dan total surface?

66. Piramida tegak beralas segi enam beraturan alas side8, height10. V dan total surface?

67. Piramida tegak beralas segi enam beraturan alas side10, height12. V dan total surface?

68. Piramida beralas persegi dengan lateral bidang-bidang sisi equilateral sisi2. Tinggi dan volume?

69. Piramida beralas persegi dengan lateral bidang-bidang sisi equilateral sisi4. Tinggi dan volume?

70. Piramida beralas persegi dengan lateral bidang-bidang sisi equilateral sisi6. Tinggi dan volume?

71. Piramida beralas persegi dengan lateral bidang-bidang sisi equilateral sisi8. Tinggi dan volume?

72. Piramida height12, alas area48. Cut top height3 dari puncak. V_top dan V_frustum?

73. Piramida height15, alas area27. Cut top height5 dari puncak. V_top dan V_frustum?

74. Piramida height10, alas area25. Cut top height2 dari puncak. V_top dan V_frustum?

75. Piramida height12, alas area36. Cut top height6 dari puncak. V_top dan V_frustum?

76. Piramida height9, alas area18. Cut top height3 dari puncak. V_top dan V_frustum?

77. Bola radius1. V dan permukaan bola luas permukaan?

78. Bola radius2. V dan permukaan bola luas permukaan?

79. Bola radius3. V dan permukaan bola luas permukaan?

80. Bola radius4. V dan permukaan bola luas permukaan?

81. Bola radius6. V dan permukaan bola luas permukaan?

82. Bola radius8. V dan permukaan bola luas permukaan?

83. Bola radius10. V dan permukaan bola luas permukaan?

84. Bola radius12. V dan permukaan bola luas permukaan?

85. Permukaan bola diameter3. Volume bola dan surface?

86. Permukaan bola diameter4. Volume bola dan surface?

87. Permukaan bola diameter6. Volume bola dan surface?

88. Permukaan bola diameter10. Volume bola dan surface?

89. Permukaan bola diameter12. Volume bola dan surface?

90. Permukaan bola diameter18. Volume bola dan surface?

91. Unit hemisphere, n=2 cylinders under/over. Hitung L_n, U_n dan selisih.

92. Unit hemisphere, n=3 cylinders under/over. Hitung L_n, U_n dan selisih.

93. Unit hemisphere, n=4 cylinders under/over. Hitung L_n, U_n dan selisih.

94. Unit hemisphere, n=5 cylinders under/over. Hitung L_n, U_n dan selisih.

95. Unit hemisphere, n=6 cylinders under/over. Hitung L_n, U_n dan selisih.

96. Unit hemisphere, n=8 cylinders under/over. Hitung L_n, U_n dan selisih.

97. Unit hemisphere, n=10 cylinders under/over. Hitung L_n, U_n dan selisih.

98. Spherical lapisan dalam radius2, width1. Volume eksak dan bawah pendekatan luas dalam×h?

99. Spherical lapisan dalam radius3, width1. Volume eksak dan bawah pendekatan luas dalam×h?

100. Spherical lapisan dalam radius4, width2. Volume eksak dan bawah pendekatan luas dalam×h?

101. Spherical lapisan dalam radius6, width1. Volume eksak dan bawah pendekatan luas dalam×h?

102. Spherical lapisan dalam radius1, width1. Volume eksak dan bawah pendekatan luas dalam×h?

103. 1 dm³ berapa cm³, mL,L?

104. Jelaskan beda luas permukaan dan volume suatu box.

105. Buktikan rumus volume silinder tegak sembarang luas B lewat grid.

106. Silinder miring arah horizontal w=0, tinggi>0. Apakah definisi sah?

107. Mengapa deck cards yang digeser tidak mengubah volume?

108. Buktikan 2D geseran preserves luas persegi panjang dan general measurable bounded daerah.

109. Jika semua segitiga berbagi alas AB dan puncak pada sejajar garis L, luas?

110. Dua miring prisms sama B,H tetapi miring lain. V dan SA sama?

111. Can radius dikalikan dua, tinggi half. Faktor V?

112. Bangunan width12,length30, eaves3, peak5. Volume?

113. Tent segitiga base8 height5, length6. Volume?

114. Seragam dilatasi kubus factor3: volume, luas permukaan, rusuk factors?

115. R4 hypervolume unit box factor2. V?

116. General nD daerah dilated faktor r>0, prove rumus.

117. Partial dilatasi one x-arah faktor 4 in R2 and R3. Luas/volume faktor?

118. Buktikan centered kubus decomposition rumus piramida.

119. Buktikan pojok kubus decomposition rumus piramida.

120. General alas S bukan persegi bagaimana prove piramida rumus?

121. Kerucut r=6, height8, slant10. Volume?

122. Piramida alas beraturan hex side4, height9, miring puncak uncertain. Volume? Luas permukaan unique?

123. Piramida alas persegi side6, semua lateral bidang-bidang sisi equilateral. Luas permukaan?

124. Kerucut alas luas changes ×9, tinggi unchanged. V faktor?

125. Penampang piramida at h from puncak and H full, rasio lengths and luas?

126. Bangun terpancung of piramida height12 with top cut from apex3, V_total128. V_top/remaining?

127. Jika sebuah soal memberi 'alas 220m²' vs 'side220m' dengan tinggi yang sama, mengapa tak boleh menukar?

128. Buat silinder pendekatan hemisphere radius1. Mengapa bawah radius ujung atas, atas ujung bawah?

129. Untuk n=6, list kuadrat radii bawah cylinders.

130. Buktikan atas minus bawah hemisphere equals π/n.

131. Buktikan jumlah tanpa kuadrat menuju 1/2 via staircase.

132. Buktikan jumlah dengan kuadrat menuju1/3 via piramida beralas persegi.

133. Verifikasi eksak rumus ∑k²=n(n+1)(2n+1)/6 via telescoping.

134. Derive unit hemisphere volume then bola radius r.

135. Kenapa radius r permukaan bola luas rumus hasil surface, bukan volume?

136. Buktikan thin annulus expression B/h=2πr+πh dan limit.

137. Gunakan lapisan tipis limit derive luas.

138. Tuliskan dan buktikan power4 binomial by multiplying power3.

139. Buktikan power5 expansion dari power4.

140. Jika radius bola r dikalikan dua, V,SA factors?

141. Volume bola radius4 previously hypothesis. Sekarang eksak?

142. Berikan CSA rumus right kerucut jika miring s.

143. Given luas permukaan permukaan bola 100π. Radius and volume?

## 8. Evaluasi mandiri

1. Box 5×7×9, V and SA?

2. Box 4×8×12, V and SA?

3. Box 2×4×8, V and SA?

4. Silinder and kerucut sama r=5,h=6. V setiap?

5. Silinder and kerucut sama r=8,h=9. V setiap?

6. Silinder and kerucut sama r=3,h=7. V setiap?

7. Bola radius3, V and permukaan bola luas?

8. Bola radius5, V and permukaan bola luas?

9. Bola radius8, V and permukaan bola luas?

10. n=3 undercylinders hemisphere unit. Compute L_n and batas selisih.

11. n=5 undercylinders hemisphere unit. Compute L_n and batas selisih.

12. Apa selisih tegak lurus tinggi and tinggi miring?

13. Buktikan silinder volume BH untuk alas sembarang beraturan daerah.

14. Geseran x+ky,y preserve luas? Bukti.

15. If prism miring changes but alas,tinggi sama, V or SA?

16. Buktikan kubus pojok partition memberi piramida volume1/3.

17. Buktikan general kerucut rumus via persegi pendekatan.

18. Piramida original V=216, cut top tinggi 1/3 H. Top and bangun terpancung?

19. Derive permukaan bola volume from bawah sums.

20. Why jumlah k²/n³→1/3 geometrically?

21. Derive circumference from thin annulus.

22. Derive permukaan bola luas from lapisan tipis and state assumption.

23. Expand (a+b)^4, show coefficients.

24. Expand (a+b)^5 from power4.

25. Mixed skala 3D factors 2,1/2,5. Faktor V?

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

91. $L_n=\pi(1-5/8)=\frac{3}{8}\pi$, $U_n=L_n+\pi/2=\frac{7}{8}\pi$, selisih $\pi/2$.

92. $L_n=\pi(1-14/27)=\frac{13}{27}\pi$, $U_n=L_n+\pi/3=\frac{22}{27}\pi$, selisih $\pi/3$.

93. $L_n=\pi(1-30/64)=\frac{17}{32}\pi$, $U_n=L_n+\pi/4=\frac{25}{32}\pi$, selisih $\pi/4$.

94. $L_n=\pi(1-55/125)=\frac{14}{25}\pi$, $U_n=L_n+\pi/5=\frac{19}{25}\pi$, selisih $\pi/5$.

95. $L_n=\pi(1-91/216)=\frac{125}{216}\pi$, $U_n=L_n+\pi/6=\frac{161}{216}\pi$, selisih $\pi/6$.

96. $L_n=\pi(1-204/512)=\frac{77}{128}\pi$, $U_n=L_n+\pi/8=\frac{93}{128}\pi$, selisih $\pi/8$.

97. $L_n=\pi(1-385/1000)=\frac{123}{200}\pi$, $U_n=L_n+\pi/10=\frac{143}{200}\pi$, selisih $\pi/10$.

98. $V_h=\frac{76}{3}\pi$, $hS(r)=16\pi$.

99. $V_h=\frac{148}{3}\pi$, $hS(r)=36\pi$.

100. $V_h=\frac{608}{3}\pi$, $hS(r)=128\pi$.

101. $V_h=\frac{508}{3}\pi$, $hS(r)=144\pi$.

102. $V_h=\frac{28}{3}\pi$, $hS(r)=4\pi$.

103. 1000 cm³, 1000mL, 1L.

104. Luas permukaan jumlah six bidang-bidang sisi dengan unit²; volume isi dengan unit³.

105. Bentangkan dalam/luar rectangular sets; masing-masing V=B h dari boxes, pendekatan selisih h(Aupper−Alower)→0.

106. Tidak, sinar sejajar alas tidak mencapai jarak tegak lurus positif.

107. Sama cards and thickness; setiap horizontal penampang translates with equal luas. Continuum case relies on irisan pendekatan/Cavalieri.

108. Jajargenjang citra alas a tinggi b. Approximate by berhingga disjoint persegi panjang; citra parallelograms preserve luas and selisih.

109. Setiap tegak lurus tinggi dari L ke AB sama; luas AB·h/2 tetap.

110. V sama; SA tidak harus sama. Bidang sisi heights berubah.

111. 4×1/2=2.

112. Alas profile rectangle36 + roof triangle12=48; volume1440 m³.

113. 8·5/2·6=120.

114. 27,9,3.

115. 16.

116. Setiap n-box product n sisi-sisi multiplies by rⁿ; approximate daerah by boxes.

117. 4 and4, not16 or64.

118. 6 kongruen piramida alas a² tinggi a/2 share pusat; volume a³/6=(1/3)BH. Partial vertical skala and geseran generalize.

119. Three regions by largest coordinate share puncak titik asal, bidang sisi x=a,y=a,z=a, kongruen symmetric; setiap a³/3.

120. Dalam/luar alas-grid persegi gabungan pendekatan, setiap kerucut to sama puncak volume H B_i/3, jumlah batas and selisih→0.

121. π36·8/3=96π. Miring tidak digunakan sebagai tinggi.

122. Base24√3, V72√3; surface not unique without puncak positioning/miring.

123. Base36 +4·9√3 =36+36√3.

124. 9.

125. h/H dan (h/H)².

126. vtop=128(1/4)^3=2, remaining126.

127. Luas 220 m² vs luas 48,400 m², beda faktor220; satuan menentukan hubungan.

128. Radius√(1−z²) decreases for z≥0; ujung atas smallest penampang in irisan.

129. 35/36,32/36,27/36,20/36,11/36,0.

130. Jumlah luas differences telescope, only top and bottom penampang-penampang remain: π(1−0)/n.

131. Atas-bawah persegi panjang stairs on persegi satuan enclose diagonal segitiga luas 1/2, gap1/n.

132. Atas/bawah boxes height1/n, persegi sisi k/n or (k−1)/n. Enclose piramida beralas persegi height1, volume1/3, gap1/n.

133. Jumlahkan (k+1)^3−k³=3k²+3k+1, substitusikan ∑k=n(n+1)/2, solve ∑k².

134. L_n=π(1−jumlah k²/n³)→2π/3. Selisih→0, double hemisphere to4π/3, skala by r³.

135. Luas unit kuadrat; lapisan selisih volume divided by thickness unit panjang yields luas; permukaan bola batas vs bola content.

136. Expand π[(r+h)²−r²] =2πrh+πh²; divide h>0, h→0.

137. Vdiff/h=4π/3(3r²+3rh+h²)→4πr²; batas dalam/luar surface via mulus lapisan; this is luas rumus.

138. Multiply (a+b)(a³+3a²b+3ab²+b³), collect =a⁴+4a³b+6a²b²+4ab³+b⁴.

139. Multiply by (a+b), collect coefficients1,5,10,10,5,1.

140. 8 and4.

141. 4π·64/3 =256π/3, proved via sums/silinder and penskalaan.

142. Surface lateral πrs (derived later via sector when unrolled; not used for volume here), alas πr². Volume rumus uses tegak lurus tinggi H.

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

10. $L_n=\frac{13}{27}\pi$, selisih $\pi/3$.

11. $L_n=\frac{14}{25}\pi$, selisih $\pi/5$.

12. Tinggi jarak shortest tegak lurus bidang, miring along inclined sisi/rusuk. V rumus uses tegak lurus.

13. Bentangkan grid boxes, luas batas multiply H; selisih→0.

14. Persegi panjang→jajargenjang alas and tinggi sama, pendekatan preserve luas.

15. V unchanged by geseran; SA may vary.

16. Tiga regions maximal coordinate corresponding to bidang sisi, kongruen symmetry and fill kubus; setiap a³/3.

17. Jumlah piramida from common puncak over grid alas partitions, volume H/3 times luas; batas konvergen.

18. 8 and208.

19. L_n=π(1−jumlah k²/n³)→2π/3, U_n−L_n→0. Double half and skala r³.

20. Box staircase encloses persegi satuan piramida of volume1/3, bawah/atas gap1/n.

21. ch<B<Ch, divide h, expansion 2πr+πh; penskalaan implies C→c, prinsip apit.

22. Mulus surface patch dalam/luar volume batas; expand and divide h, middle→4πr². Invariance luas skala helps luar tends dalam, requires surface pendekatan.

23. Multiplication power3 by a+b yields a⁴+4a³b+6a²b²+4ab³+b⁴.

24. a⁵+5a⁴b+10a³b²+10a²b³+5ab⁴+b⁵.

25. 5 (product), not 7.5.

## 11. Gerbang penguasaan dan kredit

Sasaran 20/25, benar seluruh faktor dimension, tinggi/miring, bukti piramida and permukaan bola. Kembali ke §3–5 jika tertukar faktor r²/r³. R8 Bab 9 seluruh §§1–5 hlm.261–294 dibaca termasuk latihan akhir power4 dan power5. Satuan historis ambigu pada soal piramida dijelaskan sebagai dua model, bukan klaim real. Limit lapisan berdasarkan mulus surface dan pendekatan principle; teori integral formal menyusul. Selanjutnya vektor dan hasil kali titik pada R8 Bab10.
