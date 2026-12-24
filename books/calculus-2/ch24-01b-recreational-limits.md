# CII 24.1 B — Rekreasi matematika: lintasan, paradoks limit, dan fraktal

Dalam soal rekreasi, intuisi sering menghasilkan tebakan yang cepat. Nilai pendidikan terbesar muncul ketika kita mengubah tebakan itu menjadi model matematis yang jelas, lalu membuktikan hasilnya atau menunjukkan mengapa model tersebut tidak mempunyai solusi unik.

## CII24.03 — Lintasan gerak, waktu, dan batas model

### 1. Dari gerak linear ke masalah dua dimensi

Bayangkan dua titik mewakili dua pelari dalam permainan matematika. Pelari pertama bergerak pada garis lurus dengan kelajuan $u$, sedangkan pelari kedua selalu bergerak menuju posisi pelari pertama dengan kelajuan $v$. Kita ingin mengetahui jarak antarkeduanya sebagai fungsi waktu, bukan mencari teknik fisik tertentu di luar model ideal.

Pada satu garis, jika mereka berangkat searah dengan jarak awal $d\gt 0$ dan $v\gt u$, laju penutupan jarak adalah $v-u$. Jadi waktu pertemuan adalah

```math
T=\frac{d}{v-u}.
```

Cara lain ialah membagi perjalanan menjadi tahap-tahap: jarak yang masih tersisa menyusut secara geometri dengan rasio $u/v$. Ketika rasio kurang dari satu, deret waktu tahap memiliki jumlah berhingga. Ini menjelaskan mengapa paradoks Achilles dan kura-kura tidak meniadakan pertemuan. Ada tak berhingga banyak tahap yang dipilih dalam deskripsi matematis, tetapi waktu total tahap dapat berhingga.

Istilah **paradoks** berasal dari Yunani *paradoxos*, yaitu bertentangan dengan dugaan umum. Paradoks di sini adalah pertanyaan tentang penalaran, bukan pertentangan dalam bilangan real. Kita sudah mempunyai definisi konvergensi deret yang menangani kasus tersebut.

### 2. Lintasan lengkung sebagai model ideal

Misalkan pelari P bergerak ke arah sumbu horizontal positif dan posisi awal pelari Q adalah tepat di bawahnya. Dalam model titik ideal, tulis posisi P sebagai $(ut,d)$ dan Q sebagai $q(t)$, dengan $q(0)=(0,0)$. Untuk membedakan contoh ini dari gerak satu dimensi, gunakan vektor pemisah

```math
r(t)=(ut,d)-q(t).
```

Laju perubahan vektor pemisah adalah

```math
r'(t)=(u,0)-v\frac{r(t)}{\|r(t)\|}.
```

Persamaan ini hanya berlaku selama kedua posisi berbeda. Komponen kedua adalah negatif jika kedua titik masih terpisah secara vertikal. Asumsi kelajuan konstan dan perubahan arah seketika adalah bagian dari idealisasi; model tidak menyertakan keterbatasan akselerasi.

Untuk fokus pada sifat matematis, gunakan koordinat polar vektor pemisah $r=\rho(\cos\theta,\sin\theta)$, dengan $\rho\gt 0$ dan $\theta(0)=\pi/2$. Dot product terhadap arah radial dan tangent memberi

```math
\rho'=u\cos\theta-v,\qquad
\rho\theta'=-u\sin\theta.
```

Jika $u\gt 0$, selama $0\lt \theta\le\pi/2$ kedua persamaan menunjukkan bahwa sudut berkurang dan radius menyusut bila $v\gt u$. Hilangkan waktu:

```math
\frac{d\log\rho}{d\theta}
=\frac{v/u-\cos\theta}{\sin\theta}.
```

Tuliskan $k=v/u$. Integrasi menggunakan $\int\csc\theta\,d\theta=\log\tan(\theta/2)$ dan $\int \cot\theta\,d\theta=\log\sin\theta$ memberi

```math
\rho=d\frac{\tan^k(\theta/2)}{\sin\theta}.
```

Pada awal $\theta=\pi/2$, formula memang memberi $\rho=d$. Ketika $\theta\downarrow0$, modulusnya berperilaku seperti konstanta kali $\theta^{k-1}$. Maka radius menuju nol untuk $k\gt 1$; kasus $k=1$ tidak memberi pertemuan berhingga, dan untuk $k\lt 1$ radius akhirnya membesar.

Untuk menghitung waktu, substitusi $s=\tan(\theta/2)$, dengan $\sin\theta=2s/(1+s^2)$ dan $d\theta=2ds/(1+s^2)$. Dari persamaan sudut,

```math
dt=-\frac{\rho}{u\sin\theta}\,d\theta
=-\frac{d}{2u}s^{k-2}(1+s^2)\,ds.
```

Bila $k\gt 1$, integral dari $s=1$ menuju nol konvergen:

```math
T=\frac{d}{2u}\left(\frac1{k-1}+\frac1{k+1}\right)
=\frac{dk}{u(k^2-1)}.
```

Panjang lintasan masing-masing pelari ialah kelajuan dikalikan waktu, yaitu $uT$ dan $vT$. Hasil ini merupakan konsekuensi matematis dari model geometris, bukan jaminan bagi gerak benda nyata dengan batasan fisik berbeda.

### 3. Spiral poligon beraturan

Di setiap sudut poligon beraturan bersisi $n\ge3$, letakkan sebuah titik. Setiap titik secara bersamaan bergerak dengan kelajuan sama $v\gt 0$ menuju tetangga searah jarum jam dalam permainan geometris ideal. Invariansi rotasi membuat semua titik tetap membentuk poligon beraturan yang menyusut dan berputar.

Jika radius poligon adalah $R$, arah sisi dari sebuah sudut ke tetangga membuat komponen radial ke dalam bernilai $v\sin(\pi/n)$. Komponen tangensial bernilai $v\cos(\pi/n)$, dengan tanda bergantung arah rotasi. Maka

```math
R'(t)=-v\sin(\pi/n),\qquad
R(t)\phi'(t)=v\cos(\pi/n).
```

Radius berkurang secara linear, sehingga waktu mencapai pusat ialah $R_0/(v\sin(\pi/n))$. Jika sisi awal $a=2R_0\sin(\pi/n)$, panjang setiap lintasan menjadi

```math
L=\frac{a}{2\sin^2(\pi/n)}.
```

Untuk persegi hasilnya $a$; untuk segitiga sama sisi $2a/3$; untuk segi enam $2a$.

Bagi sudut, hilangkan waktu dan integrasikan:

```math
\phi-\phi_0=-\cot(\pi/n)\log(R/R_0).
```

Inilah bentuk **spiral logaritmik**, yaitu kurva dengan hubungan linear antara sudut dan logaritma radius. Sudut dapat berputar tanpa batas hingga pusat, tetapi panjang lintasan tetap berhingga. Kita tidak menetapkan aturan arah di titik pertemuan, karena vektor menuju tetangga tidak lagi terdefinisi di sana.

### 4. Waktu minimum dan syarat domain

Sebuah titik di air berjarak tegak lurus $h\gt 0$ dari garis pantai. Tujuan berada sejauh $D\gt 0$ sepanjang pantai. Kelajuan berenang $u\gt 0$, dan kelajuan berjalan $v\gt 0$. Posisi tiba di pantai diukur dengan $x\in[0,D]$ dari proyeksi tegak lurus titik awal.

Waktu total:

```math
T(x)=\frac{\sqrt{x^2+h^2}}u+\frac{D-x}{v}.
```

Turunannya:

```math
T'(x)=\frac{x}{u\sqrt{x^2+h^2}}-\frac1v,\qquad
T''(x)=\frac{h^2}{u(x^2+h^2)^{3/2}}\gt 0.
```

Karena turunan kedua positif, fungsi konveks ketat. Jika $v\gt u$, titik stasioner yang mungkin adalah

```math
x_*=\frac{uh}{\sqrt{v^2-u^2}}.
```

Jika $x_*\le D$, itulah minimum. Jika $x_*\gt D$, minimum terjadi pada ujung $x=D$. Untuk $v\le u$, $T'(x)\lt 0$ pada seluruh interval, sehingga minimum juga terjadi pada $D$. Hanya menyelesaikan $T'=0$ tanpa membatasi domain dapat memberi jawaban yang tidak layak.

Masalah orang yang bergerak melintasi daerah dengan kelajuan berbeda memiliki struktur sama: panjang segmen dibagi kelajuan, baru minimalkan jumlah waktunya. Tidak perlu menganggap semua lintasan lurus global paling cepat saat kelajuan pada bagian-bagian medan berbeda.

### 5. Gerak bolak-balik dan pembalikan waktu

Dua penanda pada garis sepanjang jarak $D$ bergerak saling mendekat dengan kelajuan $a,b\gt 0$. Sebuah titik lain bergerak bolak-balik di antara penanda dengan kelajuan $c\gt \max(a,b)$ dan membalik arah seketika. Jika titik terus bergerak sampai keduanya bertemu, waktu yang tersedia $D/(a+b)$. Maka panjang total lintasan adalah

```math
L=\frac{cD}{a+b}.
```

Kita tidak perlu menjumlahkan setiap zigzag satu per satu. Namun syarat kelajuan dan posisi awal penting. Jika titik tidak cukup cepat untuk mencapai salah satu penanda sebelum tertabrak penanda lain atau sebelum penanda bertemu, uraian bolak-balik tersebut tidak berlaku.

Masalah kebalikan dapat dimulai saat kedua penanda berimpit dan menjauh pada kelajuan berbeda. Bila titik ideal selalu membalik arah saat mencapai salah satu penanda, pada waktu nol selang yang tersedia memiliki panjang nol. Aturan "perjalanan berikutnya menuju penanda lain" tidak menentukan peristiwa pertama secara biasa.

Salah satu metode penalaran ialah memilih keadaan akhir yang sah, lalu membalik waktu. Sekumpulan sejarah yang berbeda dapat mendekati posisi awal yang sama; posisi awal tersebut tidak cukup menentukan fase zigzag. Ini tidak membuktikan bahwa sistem fisik nyata memiliki ketidakpastian serupa. Model ideal mengandung perubahan arah seketika dan akumulasi peristiwa di waktu awal.

Analogi lain adalah **loxodrome** (dari Yunani yang berarti lintasan miring), yakni kurva di bola yang memotong meridian dengan sudut konstan. Jika sudut terhadap arah utara ialah $\alpha\in(0,\pi/2)$ dan bola berjari-jari $R$, untuk kelajuan $v$ berlaku

```math
R\dot\phi=v\cos\alpha,\qquad
R\cos\phi\,\dot\lambda=v\sin\alpha.
```

Di sini $\phi$ adalah lintang geografis dan $\lambda$ bujur. Lintang mencapai kutub dalam waktu berhingga; tetapi

```math
\frac{d\lambda}{d\phi}=\frac{\tan\alpha}{\cos\phi}
```

terintegrasi menuju bujur tak terbatas ketika $\phi$ mendekati $\pi/2$. Kutub bukan chart bujur reguler. Membalik lintasan dari kutub saja tidak menentukan bujur saat kembali ke ekuator; fase angular hilang dari keadaan limit.

### Latihan bertahap 1

**1.** Dua titik searah pada garis terpisah 12 satuan, dengan kelajuan 2 dan 5. Hitung waktu pertemuan.

**2.** Bagi tahap gerak pada soal 1 menjadi deret geometri dengan rasio $2/5$. Hitung waktu total dari deret.

**3.** Pada model dua dimensi di atas, ambil $d=6,u=1,v=3$. Hitung waktu dan kedua panjang lintasan.

**4.** Jelaskan mengapa integral waktu di bagian 2 divergen ketika $k=1$.

**5.** Pusat poligon segi delapan berjarak $R_0=4$ dari sudut. Nyatakan panjang lintasan setiap titik dengan sudut simbolik.

**6.** Untuk segitiga sama sisi panjang sisi 9, hitung panjang lintasan masing-masing titik.

**7.** Pada pantai, ambil $h=3,D=10,u=1,v=2$. Tentukan $x_*$ dan periksa batas.

**8.** Ulangi soal 7 dengan $D=1$. Mengapa hasil perlu berubah?

**9.** Dua penanda berjarak 30, bergerak saling mendekat dengan kelajuan 2 dan 3. Titik bergerak bolak-balik dengan kelajuan 7. Hitung panjang total lintasan.

**10.** Untuk loxodrome dari ekuator, $R=2,v=1,\alpha=\pi/3$. Hitung waktu menuju kutub.

**11.** Berikan satu alasan keadaan kutub tidak memiliki bujur yang terdefinisi unik.

**12.** Jelaskan perbedaan jumlah tak berhingga peristiwa dalam interval berhingga dan panjang lintasan tak berhingga.

### Pembahasan latihan 1

**1.** $T=12/(5-2)=4$.

**2.** Tahap pertama sepanjang waktu $12/5$, lalu sisa jarak diperkecil dengan rasio $2/5$. Jumlah $T=(12/5)/(1-2/5)=4$.

**3.** $k=3$, sehingga $T=18/8=9/4$. Panjangnya $9/4$ dan $27/4$.

**4.** Integran mempunyai suku $s^{-1}$ pada $k=1$, dan integral dari nol ke satu divergen.

**5.** $L=R_0/\sin(\pi/8)=4/\sin(\pi/8)$.

**6.** $L=2a/3=6$.

**7.** $x_*=3/\sqrt3=\sqrt3$, yang termasuk $[0,10]$, sehingga itulah minimumnya.

**8.** Titik stasioner berada di luar interval; minimum pada $x=1$.

**9.** Waktu adalah $30/(2+3)=6$; panjang total $7\cdot6=42$.

**10.** Laju lintang $\dot\phi=v\cos\alpha/R=1/4$. Waktu mencapai $\pi/2$ ialah $2\pi$.

**11.** Seluruh nilai bujur menggambarkan posisi kutub yang sama. Koordinat bujur kehilangan keunikan di sana.

**12.** Banyaknya tahap bukan ukuran panjang. Jika panjang tahap membentuk deret konvergen, jumlahnya berhingga walau tahap tak berhingga; jika tidak, panjang dapat divergen.

## CII24.04 — Paradoks deret, konvergensi kurva dan fraktal

### 1. Mengapa manipulasi deret divergen menyesatkan

Ambil deret $1+2+4+8+\cdots$. Andaikan jumlahnya bilangan real $S$, maka mengalikan dengan dua dan menggeser indeks seolah memberi $2S=S-1$, sehingga $S=-1$. Namun premisnya salah.

Jumlah parsial sebenarnya adalah $S_N=2^{N+1}-1$, yang menuju positif tak hingga. Karena tidak ada limit berhingga, simbol $S$ bukan bilangan real yang boleh dimanipulasi tersebut.

Contoh lain memisahkan deret harmonik menjadi suku berindeks ganjil dan genap. Jumlah keduanya divergen. Jika kedua simbol tak hingga diperlakukan sebagai angka yang bisa dikurangkan, kita dapat menyimpulkan kontradiksi.

Sebaliknya, selisih berpasangan

```math
\sum_{k=1}^\infty\left(\frac1{2k-1}-\frac1{2k}\right)=\log2
```

konvergen karena merupakan deret harmonik alternatif. Nilai itu bukan hasil pengurangan dua limit real yang masing-masing ada. Dua deret divergen tidak boleh disubstitusi menjadi bilangan hanya karena selisih parsial tertentu mempunyai limit.

Deret $1-1+1-1+\cdots$ mempunyai jumlah parsial berganti antara satu dan nol. Mengelompokkannya menjadi pasangan dapat menghasilkan nol atau satu, tetapi deret asal tidak konvergen secara biasa. Nilai Cesàro $1/2$ adalah definisi penjumlahan melalui rata-rata, bukan limit jumlah parsial deret asal.

### 2. Tangga yang mendekati diagonal

Ambil persegi satuan, dan buat lintasan horizontal-vertikal dari $(0,0)$ ke $(1,1)$ yang masing-masing langkahnya sepanjang $1/n$. Panjang setiap lintasan adalah $2$. Secara visual, ketika $n$ bertambah, tangga makin mendekati diagonal.

Buat parameter pada setiap subinterval $[k/n,(k+1)/n]$: selama setengah subinterval bergerak horizontal, lalu selama sisanya bergerak vertikal. Kurva tangga $\gamma_n(t)$ berjarak paling banyak $\sqrt2/n$ dari $\gamma(t)=(t,t)$ secara seragam. Jadi $\gamma_n\to\gamma$ dalam norma supremum.

Namun panjang limit ialah $\sqrt2$, bukan $2$. Pernyataan yang benar dari CII12 adalah semicontinuity bawah:

```math
L(\gamma)\le\liminf_{n\to\infty} L(\gamma_n).
```

Panjang tidak kontinu terhadap konvergensi seragam saja. Contoh setengah lingkaran kecil yang disusun sepanjang diameter memiliki gejala serupa: jika keliling-keliling setengah lingkaran ditambahkan, panjang tetap $\pi D/2$, sedang garis diameter panjangnya $D$. Perubahan bentuk yang kecil tidak memaksa turunan atau panjang ikut mendekati.

### 3. Keping salju Koch

Istilah **fraktal** diperkenalkan dari Latin *fractus*, yang berarti pecah atau terfragmentasi. Ini berkaitan dengan pola detail pada berbagai skala, bukan syarat bahwa setiap kurva yang memiliki detail kecil harus memenuhi definisi tunggal tertentu.

Mulai dari segitiga sama sisi panjang sisi $a$. Ganti setiap segmen dengan empat segmen panjang sepertiga segmen asal, dengan membangun tonjolan segitiga pada sepertiga tengah. Setelah tahap $n$, banyak segmen adalah $3\cdot4^n$ dan panjang tiap segmen $a/3^n$.

```math
P_n=3a(4/3)^n\to\infty.
```

Luas segitiga awal $A_0=\sqrt3 a^2/4$. Pada tahap $n\ge1$, jumlah segitiga baru adalah $3\cdot4^{n-1}$ dan luas masing-masing $A_0/9^n$. Maka

```math
\Delta A_n=\frac{A_0}{3}(4/9)^{n-1}.
```

Jumlah seluruh penambahan luas adalah $(A_0/3)/(1-4/9)=3A_0/5$. Dengan demikian luas daerah limit $A_\infty=8A_0/5$.

Perimeter batas limit memang tak berhingga. Titik sudut dari poligon tahap $n$ tetap berada pada kurva limit dan terurut sepanjang parameter kurva, sehingga dapat dipakai sebagai partisi dalam definisi panjang. Jumlah panjang chord pada partisi itu $P_n$, yang tak terbatas.

Pada skala dekat sebuah titik, belokan dengan sudut tetap muncul berulang. Ini menunjukkan mengapa konsep tangent dan diferensiasi klasik membutuhkan pemeriksaan jauh lebih halus daripada sekadar gambar yang terlihat mulus. Dari pembahasan panjang saja kita sudah dapat membuktikan sifat tak-terektifikasi, yakni panjang parametrik tak berhingga. Tidak perlu mengklaim seluruh teorema regularitas fraktal umum.

### 4. Batas analogi geometris dan contoh ruang tiga dimensi

Sumber rekreasi menyebut sebuah dugaan bahwa penambahan tetrahedron kecil pada wajah tetrahedron besar menghasilkan analog keping salju dengan luas permukaan tak berhingga. Catatan historis pada sumber sendiri mengoreksi dugaan itu: untuk konstruksi khusus yang dilukiskan, bentuk limit ternyata permukaan kubus. Ini adalah laporan dan koreksi sumber, bukan bukti yang dibuat di sini bahwa setiap konstruksi tetrahedral serupa menghasilkan kubus.

Pelajaran pentingnya ialah menghitung area setiap tahap belum menentukan area limit. Kita harus memahami bagian yang tetap menjadi permukaan luar, tumpang tindih, dan topologi himpunan limit.

Untuk contoh yang dapat dibuktikan tanpa dugaan tumpang tindih, susun kubus-kubus berukuran sisi $a_n=n^{-1/2}$ sepanjang satu sumbu, masing-masing menempel melalui wajah horizontal yang ukurannya lebih kecil daripada wajah horizontal sebelumnya. Interior kedua kubus tidak tumpang tindih. Volumenya

```math
V=\sum_{n=1}^{\infty}a_n^3
=\sum_{n=1}^{\infty}\frac1{n^{3/2}},
```

berhingga. Panjang susunan $\sum_n a_n=\sum_n n^{-1/2}$ divergen. Setiap sisi vertikal satu kubus tetap terbuka, sehingga paling sedikit ada area luar

```math
A\ge\sum_{n=1}^{\infty}a_n^2=\sum_{n=1}^{\infty}\frac1n=\infty.
```

Dengan analisis deret $p$, benda ini mempunyai volume berhingga tetapi area permukaan tak berhingga. Kita menyebut apa yang dihitung: sisi vertikal yang tidak tertutup, bukan sembarang penjumlahan enam wajah yang mungkin menumpuk.

### Latihan bertahap 2

**13.** Hitung jumlah parsial $S_n=1+3+\cdots+3^n$ dan tentukan apakah nilai biasa deret ada.

**14.** Jelaskan mengapa hasil $S=-1/2$ dari $3S=S-1$ tidak benar sebagai jumlah biasa pada soal 13.

**15.** Hitung rata-rata Cesàro dari jumlah parsial $1-1+1-\cdots$.

**16.** Untuk persegi sisi $a$, hitung panjang tangga dan diagonal. Apakah konvergensi seragam panjang kurva berlaku?

**17.** Jelaskan mengapa menyebut sekumpulan setengah lingkaran kecil "sama dengan garis" di limit tidak membuktikan panjangnya sama.

**18.** Untuk keping salju Koch sisi awal 2, hitung $P_3$.

**19.** Hitung luas limit keping salju dari soal 18.

**20.** Jika sisi kubus $a_n=n^{-2/5}$, tentukan konvergensi deret volume dan deret area sisi luar.

**21.** Untuk $a_n=n^{-p}$ dengan $p\gt 0$, tentukan semua $p$ dengan volume total berhingga tetapi jumlah area satu sisi tiap kubus divergen.

**22.** Mengapa contoh tetrahedron dari sumber tidak cukup membuktikan teorema tentang seluruh konstruksi fraktal ruang?

**23.** Jika $\gamma_n\to\gamma$ seragam dan $L(\gamma_n)\le3$ untuk semua $n$, berapa batas atas $L(\gamma)$? Beri alasannya.

**24.** Dapatkah deret harmonik alternatif dijumlahkan dengan mengurangi dua limit deret ganjil dan genap masing-masing? Jelaskan.

### Pembahasan latihan 2

**13.** $S_n=(3^{n+1}-1)/2$. Divergen menuju tak hingga.

**14.** Persamaan mengandaikan jumlah biasa berhingga yang tidak ada. Pergeseran tanda di sini tidak mengubah kenyataan bahwa jumlah parsial divergen.

**15.** Rata-rata jumlah parsial yang bergantian $1,0$ menuju $1/2$.

**16.** Tangga panjang $2a$; diagonal panjang $a\sqrt2$. Kurva dapat konvergen seragam tetapi panjang tidak ikut konvergen ke panjang diagonal.

**17.** Konvergensi posisi tidak mengontrol panjang kecuali hipotesis tambahan mengenai turunannya atau variasi. Jumlah panjang chord dan panjang lintasan lengkung merupakan kuantitas berbeda.

**18.** $P_3=6(4/3)^3=128/9$.

**19.** Luas awal $A_0=\sqrt3$, luas limit $8\sqrt3/5$.

**20.** Deret volume ber-eksponen $6/5\gt 1$, sehingga konvergen. Deret area ber-eksponen $4/5\lt 1$, sehingga divergen.

**21.** Volume konvergen jika $3p\gt 1$, sedangkan area divergen jika $2p\le1$. Jadi $1/3\lt p\le1/2$.

**22.** Koreksi sumber berlaku untuk konstruksi tertentu; bentuk lain dapat mempunyai aturan penempelan, pengulangan, dan limit geometris yang berbeda.

**23.** $L(\gamma)\le3$ dari semicontinuity bawah panjang. Pada setiap partisi berhingga, jumlah chord limit adalah limit jumlah chord, yang paling besar tiga; supremumnya juga paling besar tiga.

**24.** Tidak. Kedua limit divergen. Penjumlahan harmonik alternatif memakai urutan parsial tertentu yang memang konvergen.

## Evaluasi mandiri

**E1.** Dalam gerak linear, kecepatan belakang sama dengan kecepatan depan dan jarak awal positif. Apakah pertemuan terjadi?

**E2.** Dalam model lengkung, $d=4,u=2,v=4$. Gunakan formula waktu dan hitung panjang lintasan kedua titik.

**E3.** Poligon segi enam sisi awal tiga memiliki titik-titik bergerak seragam seperti model. Hitung panjang lintasan masing-masing.

**E4.** Pada masalah pantai, $u=2,v=1,h=2,D=4$. Tentukan posisi tiba optimal.

**E5.** Penanda saling mendekat dari jarak 50 dengan kelajuan 2 dan 3. Jika titik bolak-balik berkelajuan 6, hitung panjang total.

**E6.** Mengapa keadaan awal berimpit dalam model pembalikan waktu tidak memberi ketetapan fase?

**E7.** Apakah $\sum_{n=0}^\infty(-2)^n$ konvergen sebagai deret biasa? Buktikan.

**E8.** Untuk keping salju sisi 3, hitung luas limit.

**E9.** Susun kubus dengan $a_n=n^{-1/3}$. Apakah volume total berhingga?

**E10.** Jelaskan secara tepat apa yang dapat dibuktikan tentang panjang limit jika semua pendekatan memiliki panjang sepuluh dan konvergen seragam.

## Pembahasan evaluasi

**E1.** Tidak, jarak tetap positif karena kelajuan relatif nol.

**E2.** $k=2$, sehingga $T=dk/(u(k^2-1))=8/6=4/3$. Panjang tiap lintasan $8/3$ dan $16/3$.

**E3.** $L=2a=6$.

**E4.** Karena $v\le u$, fungsi waktu menurun pada interval. Minimum pada $x=D=4$.

**E5.** Waktu $50/5=10$, panjang $60$.

**E6.** Keadaan awal tidak menunjukkan penanda mana yang dituju atau fase rangkaian reversal yang terakumulasi. Aturan ideal tidak memiliki langkah waktu pertama biasa.

**E7.** Suku $(-2)^n$ tidak menuju nol. Syarat perlu konvergensi gagal.

**E8.** $A_0=9\sqrt3/4$ dan $A_\infty=8A_0/5=18\sqrt3/5$.

**E9.** Volume $\sum 1/n$ divergen.

**E10.** Yang dijamin adalah $L(\gamma)\le10$, bukan kesamaan. Contoh tangga menunjukkan bahwa panjang limit dapat lebih kecil.

## Referensi dan batas cakupan

Rujukan: Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, Appendix hlm.296–308, dibaca lengkap. Bagian lintasan mengikuti keluarga soal gerak linear dan lengkung, poligon, lintasan waktu minimum, zigzag dan pembalikan waktu; semua nilai, derivasi, serta soal di sini disusun orisinal. Loxodrome terkait metrik permukaan yang telah diajarkan dari Korman, §7.4 hlm.276–284. Bagian limit memakai teori konvergensi dan panjang dari Spivak, Ch24 hlm.499–525. Catatan historis mengenai tetrahedron dikreditkan sesuai koreksi sumber, bukan diklaim sebagai hasil sendiri; tidak ada implementasi atau komputasi yang dimasukkan.
