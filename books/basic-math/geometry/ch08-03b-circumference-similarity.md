# Bab 8.3 B — Keliling lingkaran dan kesebangunan

**Sumber:** R8 Bab 8 §§4–5 hlm. 235–260 sampai sebelum Bab 9; R1 Bab 7 §2 hlm. 180–185 (hlm.186 kosong). Semua latihan termasuk tambahan tentang lingkaran dicakup kembali dengan contoh baru. Bukti keliling menggunakan pendekatan poligon dan status limit yang dijelaskan, bukan mengasumsikan rumus yang hendak dibuktikan.

## 1. Keliling dari poligon

Kita sudah mendefinisikan π sebagai luas cakram unit dan mendapatkan $A_r=\pi r^2$ melalui dilatasi. Lingkaran adalah batas cakram; keliling $C$ adalah panjang kurva batas. Apakah π yang sama memberi $C=2\pi r$? Hubungan ini bukan definisi luas, melainkan hasil yang perlu dibuktikan. 

| Istilah | Asal | Makna/status |
|---|---|---|
| Circumference | Latin *circum* (sekitar) dan *ferre* (membawa). | Panjang batas lingkaran, satuan panjang. |
| Keliling | Yunani *peri*, sekitar dan *metron*, ukuran. | Panjang jalur batas, poligon berupa jumlah sisi. |
| Inscribed | Latin *inscribere*, menuliskan di dalam. | Semua titik sudut poligon berada pada lingkaran. |
| Apotema | Yunani *apotithenai*, meletakkan. | Tinggi dari pusat ke tali busur sisi poligon beraturan. |
| Torus | Latin *torus*, bantalan. | Benda berbentuk cincin dengan penampang lingkaran; volume dan luas permukaan melalui prinsip lanjut. |
| Kesebangunan | Latin *similis*, mirip, untuk istilah *kesebangunan*. | Bangun satu kongruen dengan dilatasi positif bangun lain. |
| Faktor skala | Latin *scala*, tangga. | Rasio panjang pasangan bersesuaian yang positif dan konstan. |
| Transitivitas | Latin *transire*, melintasi. | Jika A berkaitan dengan B dan B dengan C, maka A berkaitan dengan C. |
| Midsegment | Latin *medius*, tengah. | Ruas penghubung dua titik tengah sisi segitiga atau trapezoid. |

![Poligon inscribed dan circumscribed yang semakin rapat](assets/circle-limit.svg)

Bagi lingkaran radius r>0 menjadi n sektor sama, sudut pusat 360/n, sambungkan titik ujung menjadi poligon beraturan bersisi n. Dari tiap segitiga pusat, sisi alas b_n dan tinggi h_n. Persegi panjang? Tidak: segitiga, jadi luas setengah alas×tinggi. Keliling poligon $P_n=nb_n$, luas $A_n=n b_nh_n/2$, tepat sehingga

```math
A_n=\frac12P_nh_n.
```

Jika n=4, $b_4=r\sqrt2, h_4=r/\sqrt2, P_4=4r\sqrt2, A_4=2r^{2}$. Jika n=6, b₆=r, h₆=r√3/2, luas $3r^{2}\sqrt3/2$, perimeter6r. Jika n=8, luas $2\sqrt2r^{2}$, b₈=$r\sqrt{2-\sqrt2}$ (derivasi nanti). 
     
Saat n mengganda, b_n mengecil, dan $h_n=\sqrt{r^{2}-b_n^{2}/4}$ mendekati r. Untuk luas, cakram mengandung inscribed poligon dan termuat dalam circumscribed poligon beraturan garis singgung pada titik tengah busur tiap sisi.

Bentuk garis singgung poligon dapat dipandang sebagai dilatasi inscribed poligon dengan faktor r/h_n (dengan orientasi yang sama, sisi garis digeser radial). Luas batas $A_n\le \pi r^{2}\le (r/h_n)^2A_n$. Ketika h_n→r, faktor→1 sehingga A_n→πr².

Untuk panjang, definisi panjang kurva yang dapat diukur panjang atau luasnya sebagai supremum polygonal sums: poligon inscribed yang diperhalus menghasilkan panjang P_n meningkat oleh ketaksamaan segitiga. Circumference ditaksir dari atas oleh poligon garis singgung, dengan keliling $(r/h_n)P_n$.

Kesimpulan batas atas panjang bergantung pada fakta convexity bahwa keliling cembung inscribed poligon tidak melebihi keliling cembung poligon circumscribed; pembuktian melalui proyeksi atau definisi panjang kurva akan diperdalam kelak. Di tahap ini gunakan asumsi limit geometris yang dijelaskan R8/R1: P_n→C.

Kita dapat menghindari klaim semua urutan polygonal sembarang pasti konvergen; beraturan subdivisions pada lingkaran terkontrol.
     
Karena A_n=1/2 P_n h_n dan dua faktor mempunyai limit berhingga, aturan produk limit memberi $\pi r^{2}=\frac12 C r$. Bagi r>0:

```math
C=2\pi r.
```

Maka rasio C/d dengan diameter d=2r adalah π yang sama dengan luas cakram satuan. Untuk r=0, batas titik dan C=0 secara degenerat; tidak boleh membagi r=0. Ini bukti geometris bersandar pada convergence assumptions, bukan definisi epsilon-delta; kalkulus memberi landasan lebih formal.

Bukti lain pada luas permukaan bola akan menggunakan pendekatan cincin. R1 §7.2 juga mengarahkan ke induksi dan penjumlahan (Bab 16) untuk fondasi perhitungan lebih lanjut; jangan mengklaim materi jumlah/induction sudah selesai.

**Ukuran arc** θ derajat pada radius r: $\ell=\theta C/360=\theta\pi r/180$. Sudut derajat berbeda dari panjang arc; dengan radius berbeda, sudut sama berarti panjang diskalakan. Jika $\ell$ diberikan, $\theta=180\ell/(\pi r)$; jika θ>0 dan $\ell$ diberikan, $r=180\ell/(\pi\theta)$. Jika θ=0 dan $\ell=0$, r tidak ditentukan. 
     
Invers luas/keliling:

```math
r=\frac{C}{2\pi},\quad A=\frac{C^2}{4\pi},\quad C=2\sqrt{\pi A}.
```

Contoh luas $50\pi$ cm² memberi r=√50 dan keliling10√2π cm. Keliling 18π m memberi r=9 dan area81π m². Satuan harus konsisten.

### 1.1 Eksperimen poligon dan pita

Untuk r=3 cm, hitung θ=360/n untuk n=4,5,6,8,9 yaitu 90,72,60,45,40. Buat poligon memakai protractor dan ruler, ukur b,h (radius harus sama), hitung A_n dan P_n. Bandingkan model luas 9π≈28.274, keliling6π≈18.850.

Untuk n=4, A=18,P=12√2≈16.971; n=6, A=13.5√3≈23.383,P=18. Untuk n=8, A=18√2≈25.456,P=24√(2−√2)≈18.369. Nilai n=5,9 dapat diukur atau dihitung trig kelak; secara opsional kalkulator trig degree memberi formulasi $b_n=2r\sin(180/n), h_n=r\cos(180/n)$ (preview sin/cos; tidak perlu menganggap teori trig sudah selesai).
     
Ambil dua benda bundar, ukur diameter dan keliling dengan pita tidak melar. Rasio mendekati 3.14, mungkin error karena ujung benda, ketebalan pita atau skala alat. Contoh pengukuran hipotetis C=31.5 cm dan diameter10 cm memberi 3.15, cukup baik satu desimal. Ini bukan bukti nilai π universal; bukti skala dan limit di atas memberikan dasar.

## 2. Aplikasi keliling dan diameter

**Silinder dan half-silinder.** Buka permukaan lateral silinder radius r, tinggi h menjadi persegi panjang lebar2πr dan tinggi h; luas lateral $2\pi rh$. Jika kedua tutup ada, tambahkan $2\pi r^{2}$; satu tutup tambah satu.

Permukaan lengkung setengah silinder mempunyai luas $\pi rh$, yaitu setengah luas selimut silinder penuh. Jika bahan juga menutup bidang persegi panjang pada diameter dan kedua tutup setengah lingkaran, tambahkan $2rh$ serta $\pi r^2$ sesuai objek yang dimaksud.

Contoh silinder penuh r=4, h=7. Luas selimut $2\pi rh=56\pi$; dengan kedua tutup, luasnya $56\pi+2\pi r^2=88\pi$.

Contoh pondok dengan atap setengah silinder radius 3 dan panjang 10, di atas dinding tinggi 4 serta lebar 6:

- Permukaan atap melengkung: $30\pi$.
- Kedua ujung setengah lingkaran bersama: $9\pi$.
- Dua dinding panjang: $2(10)(4)=80$.
- Dua dinding ujung: $2(6)(4)=48$.

Total permukaan tanpa lantai adalah $128+39\pi$. Sebelum menghitung, nyatakan apakah istilah atap meliputi kedua ujung bulat. Definisi permukaan yang dihitung menentukan hasil.
     
**Pita kaleng.** Empat cakram sama radius r disusun 2×2 rapat. Pusat membentuk persegi sisi2r. Pita ketat di sekelilingnya terdiri dari empat tangents lurus total8r dan empat arc quarter dengan total satu putaran2πr; panjang $8r+2\pi r$.

Untuk enam cakram 3×2 rapat, centers persegi panjang sisi4r dan2r, segmen lurus total12r, curve 2πr, total12r+2πr. Jika r=4 cm, 48+8π cm. Box persegi yang memuat empat cakram r rapat memiliki sisi4r, area16r²; wasted luas $16r^{2}-4\pi r^{2}$. Untuk jari-jari3, waste144−36π. Pita tidak melar dan ketebalan cakram diabaikan.
     
**Roda tanpa slip.** Dalam satu putaran roda radius r, jarak melalui ground adalah C. Jika kecepatan v panjang/jam, jumlah putaran per jam N=v/C, asalkan unit sama dan tidak slip. Contoh sepeda 18 km/jam radius0.3 m: N=$18000/(0.6\pi)=30000/\pi$ putaran/jam. Jika wheel diameter0.5 m dan 240 rpm, speed120π m/menit. Kecepatan angular dalam rad/s dan energi roll dipelajari terpisah. 
     
**Belt mengelilingi permukaan bola ideal.** Great lingkaran radius r. Tambah pita panjang Δ m, atur kembali konsentris dengan radius r+h, maka $2\pi(r+h)-2\pi r=\Delta$, sehingga $h=\Delta/(2\pi)$. Tambah1 m memberi selisih≈0.159 m (15.9 cm), tak tergantung radius awal. Jika belt tidak konsentris atau tidak ditahan, bentuknya tidak mesti circular; ketinggian selisih tidak seragam.
     
**Torus (preview).** Penampang cakram radius b bergerak satu putaran dengan pusat lintasan radius a>b>0. Secara heuristik menggunakan pusat penampang, volume $2\pi a\cdot \pi b^{2}=2\pi^{2}ab^{2}$ dan luas permukaan $2\pi a\cdot2\pi b=4\pi^{2}ab$.

Ini teorema Pappus jika kondisi sesuai; derivasi integral belum diberikan, bukan sekadar mengalikan dua panjang sebagai bukti. R8 meminta dugaan volume dan luas, jadi statusnya preview. b≥a membuat self-perpotongan atau horn torus, rumus perlu konteks lain.

## 3. Lingkaran dan bangun kompleks

Segi delapan beraturan inscribed radius x. Central angle45. Ambil dua titik sudut berdekatan O=(0,0), A=(x,0), B=(x/√2,x/√2) karena segitiga 45–45. Jarak tali busur

```math
AB^2=(x-x/\sqrt2)^2+(x/\sqrt2)^2=x^2(2-\sqrt2),
```

maka AB=$x\sqrt{2-\sqrt2}$. R8 memberi panjang sisi segi sepuluh beraturan radius1 sebagai $(\sqrt5-1)/2$. Untuk **mengonstruksi panjang** ini, buat segitiga siku-siku kaki1 dan2 sehingga hipotenusa√5, kurangi ruas1 pada garis, bagi dua dengan mediatriks. Ini tidak membuktikan identitas panjang decagon tanpa bukti tambahan; sumber menyajikannya sebagai data untuk konstruksi panjang.
     
Dua lingkaran externally garis singgung dengan radius R,r, common external garis singgung menyentuh B,C. Pusat terpisah R+r; kedua radius tegak lurus garis singgung sejajar. Perpindahan relatif tegak lurus garis singgung |R−r|, segmen BC adalah komponen searah garis singgung. Pythagoras:

```math
BC^2=(R+r)^2-(R-r)^2=4Rr,
```

jadi $BC=2\sqrt{Rr}$. Jika R=16,r=9, BC=24. Untuk internally garis singgung, jarak pusat |R−r| dan panjang common external garis singgung terdegenarasi 0 pada titik sentuh bersama; jangan pakai rumus kasus external ke internal.
     
Dua segitiga sama sisi circumscribed dengan orientasi berlawanan terhadap lingkaran radius r sedemikian rupa perpotongan segi enam beraturan, outline gabungan membentuk bintang enam ujung. Segi enam memiliki apotema r, maka s=2r/√3.

Luas hex $3sr=2\sqrt3r^{2}$; perimeter6s=$4\sqrt3r$. Daerah gabungan terdiri dari segi enam (enam equilateral segitiga sisi s) plus enam segitiga luar sisi s dengan syarat konfigurasi simetris, jadi luas dua kali hex $4\sqrt3r^{2}$, keliling 12s=$8\sqrt3r$. Untuk r=6, hex area72√3, union144√3.
     
Lingkaran C=14π, radius7; inscribed segi enam perimeter42, inscribed persegi sisi7√2; circumscribed persegi sisi14, perimeter56. Persegi panjang 6×8 inscribed, diagonal10 diameter, radius5, area25π. Lingkaran A radius R, lingkaran B internally garis singgung A dan lewat pusat A: jarak pusat =r_B (karena O_A pada B), juga R−r_B, jadi r_B=R/2 dan luas B seperempat A. 
     
Quadrilateral PQRS cyclic radius 10 dengan sudut PQR=140° mencegat arc PR yang tidak memuat Q berukuran280°. Maka arc PQR yang memuat Q hanya80°, panjang $80/360(20\pi)=40\pi/9$. Pemilihan arc penting; bukan 280° yang ditanya.

## 4. Definisi dan tes kesebangunan

![Perbandingan sesuai dan midsegment](assets/similar-triangles.svg)

Bangun S dan T disebut sebangun jika ada dilatasi r>0 pada S sehingga citranya kongruen dengan T. Ini membolehkan posisi/rotasi/refleksi berbeda, asalkan bentuk sama. Semua lingkaran proper sebangun melalui skala radius dan translasi pusat; lingkaran radius sama kongruen.

Persegi panjang dengan panjang dan lebar berasio sama (setelah memilih orientation yang sesuai) sebangun; contoh 2×3 dan4×6. Persegi panjang 2×4 dan3×5 tidak sebangun karena rasio berbeda, meski sama-sama empat right sudut-sudut.

Jika dua segitiga sebangun, corresponding sisi-sisi $a',b',c'$ memenuhi

```math
\frac{a'}a=\frac{b'}b=\frac{c'}c=r>0,
```

sudut-sudut corresponding equal karena dilatasi dan kongruensi preserve sudut-sudut. Keliling rasio r, luas rasio r²; tinggi yang bersesuaian rasio r karena jarak dan tegak lurus preserved. 
     
**SSS kesebangunan kebalikan:** jika ketiga pasangan sisi-sisi proporsional dengan faktor sama r>0, dilate T dengan r; sisi hasil sama dengan sisi-sisi T', SSS memberi kongruen. Maka sebangun. 
     
**AAA/AA kesebangunan:** jika dua sudut-sudut corresponding sama, ketiga sudut sama dari jumlah180. Pilih satu sisi a↔a'; $r=a'/a>0$. Dilate T oleh r menghasilkan sisi ra=a', sudut-sudut tetap sama termasuk dua sudut-sudut mengapit sisi itu. ASA memberi kongruen dengan T', sehingga sebangun. 
     
**SAS kesebangunan (pengembangan):** jika dua sisi pairs proporsional dengan r dan sudut apit equal, dilate T dengan r dan gunakan SAS. Tidak berlaku dua sisi dan nonincluded sudut tanpa syarat tambahan. Tiga sudut saja tidak cukup untuk kongruensi, tetapi cukup kesebangunan.

Kesebangunan is reflexive (r=1), symmetric (r⁻¹) dan transitive karena rasio sisi-sisi komposisi r_1r_2 tetap dan SSS kesebangunan. Untuk bangun umum, komposisi dilatasi dan isometri mengubah semua jarak dengan faktor produk dan dapat dinormalisasi menjadi isometri (bukti manipulasi pemetaan pada Bab 10); untuk segment/segitiga sudah terbukti lewat rasio. Bila sebangun segitiga punya satu corresponding sisi sama, r=1 sehingga kongruen.

Contoh T sisi 4,6,9, T' sisi corresponding 10 pada a=4. r=2.5; lainnya 15,22.5. Jika current sisi terbesar 12, segitiga original sisi-sisi 5,8,10, r=12/10=6/5; sisi-sisi 6,9.6,12. Jangan membagi sisi yang bukan sesuai.

Contoh AA dengan susunan terbalik: ΔABC dan ΔADE dengan D pada AB, E pada AC, ∠ADE=∠ACB. Shared sudut A, korespondensi A↔A,D↔C,E↔B. Meski DE tidak sejajar BC pada umumnya, kesebangunan tetap sah karena sudut match yang tepat.

Maka $AD/AC=AE/AB=DE/CB$. Jika AD=6,AC=9,AE=8, maka AB=12. Membuat asumsi DE∥BC tanpa label adalah kesalahan.

## 5. Paralel dan perbandingan ruas

Pada segitiga ABC, P∈AB dan Q∈AC interior, PQ∥BC. Alternate/corresponding ∠APQ=∠ABC dan ∠AQP=∠ACB; AA membuat ΔAPQ~ΔABC. Maka

```math
\frac{AP}{AB}=\frac{AQ}{AC}=\frac{PQ}{BC}.
```

Jika AP=x,PB=y,AQ=u,QC=v semuanya positif, $x/(x+y)=u/(u+v)$; kali silang memberi $xu+xv=xu+yu$; sehingga $x/y=u/v$. Ini **hasil tambahan** dari proporsi whole, bukan mengganti penyebut sesuka hati. PQ/BC sama AP/AB, bukan AP/PB. 
     
Contoh AP=4, PB=6, QC=9. $AQ=u$: $4/10=u/(u+9)$ ⇒ 4u+36=10u ⇒ u=6. Jika PQ=7, BC=7·10/4=17.5. Jika P,Q titik tengah, r=1/2 dari ABC ke APQ; PQ=BC/2 dan sejajar karena dilatasi dari A dengan faktor1/2 memetakan B→P,C→Q.

Jika P,Q pada 1/3 posisi dari A, PQ=BC/3. Sebaliknya jika AP/AB=AQ/AC=t>0, gambar dilatasi pusat A, faktor t; PQ citra BC paralel. Di luar ruas (pada sinar yang sama), t>1 masih bekerja, tetapi rumus AP/PB partition memakai bertanda lengths atau konfigurasi interior; jangan memakai y=PB seolah dapat dikurangi pada urutan terbalik. Jika t=1, PQ=BC dan coincide; jika t=0 dilatasi kolaps bukan segitiga sebangun proper.

Tiga garis sejajar L₁,L₂,L₃ dipotong dua transversal K,K'. Pada masing-masing transversal, jarak antara L₁,L₂ adalah x,u, antara L₂,L₃ adalah y,v. Buat garis K₁ melalui titik potong K' dengan L₁ dan sejajar K; jarak antar Lᵢ pada K₁ sama dengan K (persegi panjang/jajargenjang sisi-sisi berhadapan) sehingga x,y dipindah menjadi dua potongan di K₁.

Sekarang K₁ dan K' membentuk dua sinar dari titik pada L₁, L₂,L₃ memberi corresponding segments sejajar. Teorema AP/PB=AQ/QC memberi x/y=u/v. Jika transversal K'∥K, kedua potongan equal pairwise dan rumus langsung; jika interseksi dan arah dipilih berhadapan, gunakan absolute lengths dari garis sejajar berurutan.
     
Contoh K memotong jarak4,6; K' jarak9,u. $4/6=9/u$, u=13.5. Jika tiga garis berimpit atau titik perpotongan tidak berbeda, penyebut dapat nol dan teorema tidak berlaku.

### 5.1 Aplikasi pengukuran dengan similar triangles

Bayangan: pada tanah datar dengan cahaya sinar sejajar, tiang 1.5 m bayangan3 m, menara bayangan14 m. Kedua segitiga right dan sudut incidence sama, AA kesebangunan, tinggi menara 1.5·14/3=7 m. Jika tanah miring, sumber cahaya titik dekat atau waktu pengukuran berbeda banyak, model gagal.
     
Mirror: letakkan mirror horizontal pada tanah, jarak ke kaki pohon12 m. Mata observer 1.6 m di atas tanah dan jarak mendatar2.4 m ke mirror saat melihat puncak. Hukum pantulan sudut datang=keluar, dua segitiga siku-siku sebangun karena sudut terhadap ground equal. $H/12=1.6/2.4$, H=8 m. Perlakukan jarak tanah, eye tinggi dan posisi mirror dengan hati-hati. 
     
Survey dengan skala: baseline AB melintasi celah. Pilih C di tanah yang memungkinkan dua sightlines, buat P, Q pada perpanjangan CA, CB dengan CP=CA/3, CQ=CB/3 di sisi seberang C. Sudut vertical C equal, SAS kesebangunan dengan scale1/3, PQ=AB/3. Jika CP,CQ pada jalur aman dan PQ dapat diukur, AB=3 PQ. Ini model geometri yang mengasumsikan bidang datar dan garis pandang yang sesuai.

## 6. Tinggi right triangle, midsegment dan trapezoid

Segitiga siku-siku ABC, siku di A, D proyeksi A ke hipotenusa BC. ∠BAC=∠ADC=90, sudut C sama, third sudut follows. Dengan korespondensi $\triangle ABC\sim\triangle DAC$ (A→D,B→A,C→C); juga $\triangle ABC\sim\triangle DBA$ (A→D,B→B,C→A). Kedua small segitiga sebangun secara transitive. Misal BD=p,DC=q, BC=c=p+q, AD=h, AB=u,AC=v. Dari pasangan sesuai:

```math
\frac{u}{c}=\frac{p}{u}\Rightarrow u^{2}=cp,\quad
\frac{v}{c}=\frac{q}{v}\Rightarrow v^{2}=cq,\quad
\frac{p}{h}=\frac{h}{q}\Rightarrow h^{2}=pq.
```

Untuk rumus terakhir, korespondensi D siku, B↔A di small segitiga lain, maka sisi BD berhadapan sudut A kecil di ADC? Rasio dapat diturunkan eksplisit dari $\triangle DBA\sim\triangle DAC$: D↔D, B↔A, A↔C, sehingga DB/DA=DA/DC. Jadi tepat. Ini memberi bukti alternatif Pythagoras: u²+v²=c(p+q)=c².
     
Contoh q=9,h=6, p=h²/q=4, c=13,u=2√13,v=3√13. Keliling $13+5\sqrt{13}$. Jika h=10,p=5, q=20, c=25, u=5√5,v=10√5. Dome semicircle diameter8 m, wall vertikal di titik pembagi diameter pada jarak2 dari tepi, proyeksi membagi p=2,q=6; segitiga dalam semicircle kanan di puncak, tinggi wall $h=\sqrt{12}=2\sqrt3$ m. Model penampang ideal. 

### 6.1 Midsegments

Segitiga ABC, D,E titik tengah AB,AC, dilatasi pusat A r=1/2 memetakan B→D,C→E, jadi DE∥BC dan DE=BC/2. Tiga titik tengah F pada BC: DE=BC/2, EF=AB/2, FD=AC/2; SSS kesebangunan memberi central segitiga DEF sebangun ABC dengan korespondensi tepat dan faktor1/2, area1/4.

Untuk quadrilateral WXYZ simple (cembung dalam R8), hubungkan titik tengah sisi-sisi P,Q,R,S. Dari diagonal WY, midsegments PQ dan RS sejajar WY dan equal WY/2; dari diagonal XZ pasangan lain sejajar. Maka titik tengah jajargenjang. Ini Teorema Varignon (nama matematikawan) sebagai label, bukan syarat pemahaman.
     
Trapezoid ABCD dengan AB dan DC sejajar, bases b1=AB,b2=DC. Hubungkan titik tengah kaki AD,BC, sebut M,N. Tarik diagonal AC, titik tengah K. Dalam ADC, MK∥DC dan MK=DC/2; dalam ABC, KN∥AB dan KN=AB/2. Karena kedua garis melalui K sejajar garis yang sama, MK dan KN lie on sama garis; K di antara M,N pada setup cembung, sehingga $MN=(b1+b2)/2$. Luas trapezoid dari teorema luas sebelumnya equals $hb$ dengan b=MN. Midsegment membagi tinggi dua, bukan selalu luas dua sama. 
     
Trapezoid bases a≥b, tinggi h, diagonals bertemu O. Segitiga OAB dan OCD sebangun dari vertical sudut-sudut di O, alternate sudut-sudut di bases, sehingga $d(O,AB)/d(O,CD)=a/b$ (altitudes corresponding skala, dapat dibuktikan dari segitiga siku-siku dengan sama sudut). Dua tinggi jumlah h. Maka jarak dari alas panjang $ha/(a+b)$ dan dari alas pendek $hb/(a+b)$. Contoh a=18,b=6,h=8, jarak dari long base6, short base2. 

## 7. Latihan

Pisahkan perhitungan yang eksak dari pengukuran dan nyatakan pasangan sisi yang corresponding.
1. Cakram radius 2. Luas dan keliling?

2. Cakram radius 3. Luas dan keliling?

3. Cakram radius 4. Luas dan keliling?

4. Cakram radius 5. Luas dan keliling?

5. Cakram radius 6. Luas dan keliling?

6. Cakram radius 7. Luas dan keliling?

7. Cakram radius 8. Luas dan keliling?

8. Cakram radius 11. Luas dan keliling?

9. Cakram radius 13. Luas dan keliling?

10. Cakram luas 8π. Radius dan keliling?

11. Cakram luas 12π. Radius dan keliling?

12. Cakram luas 18π. Radius dan keliling?

13. Cakram luas 25π. Radius dan keliling?

14. Cakram luas 50π. Radius dan keliling?

15. Cakram luas 64π. Radius dan keliling?

16. Cakram luas 81π. Radius dan keliling?

17. Cakram luas 121π. Radius dan keliling?

18. Circumference 3π. Radius, luas?

19. Circumference 7π. Radius, luas?

20. Circumference 12π. Radius, luas?

21. Circumference 16π. Radius, luas?

22. Circumference 20π. Radius, luas?

23. Circumference 35π. Radius, luas?

24. Arc θ=45°, radius 4. Panjang arc?

25. Arc θ=30°, radius 6. Panjang arc?

26. Arc θ=150°, radius 8. Panjang arc?

27. Arc θ=120°, radius 10. Panjang arc?

28. Arc θ=270°, radius 5. Panjang arc?

29. Arc θ=300°, radius 7. Panjang arc?

30. Arc θ=60°, radius 9. Panjang arc?

31. Arc θ=0°, radius 4. Panjang arc?

32. Arc θ=360°, radius 2. Panjang arc?

33. Lingkaran radius 6, arc panjang 4π. Tentukan central sudut.

34. Lingkaran radius 8, arc panjang 5π. Tentukan central sudut.

35. Lingkaran radius 10, arc panjang 8π. Tentukan central sudut.

36. Lingkaran radius 12, arc panjang 6π. Tentukan central sudut.

37. Lingkaran radius 4, arc panjang 3π. Tentukan central sudut.

38. Arc panjang 2π, central sudut 45°. Radius?

39. Arc panjang 3π, central sudut 60°. Radius?

40. Arc panjang 4π, central sudut 90°. Radius?

41. Arc panjang 5π, central sudut 120°. Radius?

42. Arc panjang 6π, central sudut 180°. Radius?

43. Silinder r=3, h=7. Luas lateral, tertutup dan half-silinder roof?

44. Silinder r=4, h=10. Luas lateral, tertutup dan half-silinder roof?

45. Silinder r=5, h=8. Luas lateral, tertutup dan half-silinder roof?

46. Silinder r=6, h=9. Luas lateral, tertutup dan half-silinder roof?

47. Empat cakram radius 2 tersusun 2×2 rapat. Panjang pita, enam cakram 3×2, waste dalam persegi box4?

48. Empat cakram radius 4 tersusun 2×2 rapat. Panjang pita, enam cakram 3×2, waste dalam persegi box4?

49. Empat cakram radius 6 tersusun 2×2 rapat. Panjang pita, enam cakram 3×2, waste dalam persegi box4?

50. Empat cakram radius 7 tersusun 2×2 rapat. Panjang pita, enam cakram 3×2, waste dalam persegi box4?

51. Roda radius 0.2 m, speed 12 km/jam no-slip. Putaran/jam?

52. Roda radius 0.3 m, speed 18 km/jam no-slip. Putaran/jam?

53. Roda radius 0.4 m, speed 24 km/jam no-slip. Putaran/jam?

54. Roda radius 0.25 m, speed 30 km/jam no-slip. Putaran/jam?

55. Torus model a=4,b=1. Beri dugaan volume/luas permukaan beserta status.

56. Torus model a=6,b=2. Beri dugaan volume/luas permukaan beserta status.

57. Torus model a=10,b=3. Beri dugaan volume/luas permukaan beserta status.

58. Two external garis singgung lingkaran radius 25,16. Jarak titik garis singgung pada common external garis singgung?

59. Two external garis singgung lingkaran radius 20,5. Jarak titik garis singgung pada common external garis singgung?

60. Two external garis singgung lingkaran radius 9,4. Jarak titik garis singgung pada common external garis singgung?

61. Two external garis singgung lingkaran radius 36,1. Jarak titik garis singgung pada common external garis singgung?

62. Bintang dua segitiga sama sisi circumscribed radius 2, perpotongan segi enam beraturan. Luas/keliling hex, luas/keliling gabungan?

63. Bintang dua segitiga sama sisi circumscribed radius 5, perpotongan segi enam beraturan. Luas/keliling hex, luas/keliling gabungan?

64. Bintang dua segitiga sama sisi circumscribed radius 8, perpotongan segi enam beraturan. Luas/keliling hex, luas/keliling gabungan?

65. Bintang dua segitiga sama sisi circumscribed radius 10, perpotongan segi enam beraturan. Luas/keliling hex, luas/keliling gabungan?

66. Bintang dua segitiga sama sisi circumscribed radius 12, perpotongan segi enam beraturan. Luas/keliling hex, luas/keliling gabungan?

67. Sebangun segitiga: pair corresponding 3→9. Sisi lain 7→berapa?

68. Sebangun segitiga: pair corresponding 4→6. Sisi lain 9→berapa?

69. Sebangun segitiga: pair corresponding 5→8. Sisi lain 12→berapa?

70. Sebangun segitiga: pair corresponding 9→4. Sisi lain 15→berapa?

71. Sebangun segitiga: pair corresponding 12→8. Sisi lain 18→berapa?

72. Sebangun segitiga: pair corresponding 7→5. Sisi lain 4→berapa?

73. Segitiga sisi-sisi 3,5,7. Sebangun dengan sisi terpanjang 14. Sisi-sisi baru?

74. Segitiga sisi-sisi 5,7,8. Sebangun dengan sisi terpanjang 12. Sisi-sisi baru?

75. Segitiga sisi-sisi 4,6,9. Sebangun dengan sisi terpanjang 18. Sisi-sisi baru?

76. Segitiga sisi-sisi 6,8,10. Sebangun dengan sisi terpanjang 15. Sisi-sisi baru?

77. Segitiga sisi-sisi 2,3,4. Sebangun dengan sisi terpanjang 11. Sisi-sisi baru?

78. PQ∥BC, P pada AB, Q pada AC. AP=4,PB=6,QC=9. Cari AQ.

79. PQ∥BC, P pada AB, Q pada AC. AP=5,PB=3,QC=6. Cari AQ.

80. PQ∥BC, P pada AB, Q pada AC. AP=7,PB=4,QC=8. Cari AQ.

81. PQ∥BC, P pada AB, Q pada AC. AP=6,PB=5,QC=10. Cari AQ.

82. PQ∥BC, P pada AB, Q pada AC. AP=2,PB=9,QC=12. Cari AQ.

83. PQ∥BC, AP=4,PB=6,PQ=7. BC?

84. PQ∥BC, AP=7,PB=3,PQ=5. BC?

85. PQ∥BC, AP=3,PB=9,PQ=6. BC?

86. PQ∥BC, AP=5,PB=4,PQ=8. BC?

87. Tiga garis sejajar; jarak antar garis-garis pada K adalah 4,6, pada K' adalah 9,x. Temukan x.

88. Tiga garis sejajar; jarak antar garis-garis pada K adalah 2,5, pada K' adalah 8,x. Temukan x.

89. Tiga garis sejajar; jarak antar garis-garis pada K adalah 7,3, pada K' adalah 14,x. Temukan x.

90. Tiga garis sejajar; jarak antar garis-garis pada K adalah 8,5, pada K' adalah 12,x. Temukan x.

91. Trapezoid bases 12,8, tinggi 10; diagonal meet O. Jarak dari dua bases?

92. Trapezoid bases 18,6, tinggi 8; diagonal meet O. Jarak dari dua bases?

93. Trapezoid bases 15,9, tinggi 12; diagonal meet O. Jarak dari dua bases?

94. Trapezoid bases 20,10, tinggi 15; diagonal meet O. Jarak dari dua bases?

95. Segitiga siku-siku dengan hipotenusa segments p=4,q=9 setelah tinggi. Hipotenusa, tinggi, dua kaki?

96. Segitiga siku-siku dengan hipotenusa segments p=5,q=20 setelah tinggi. Hipotenusa, tinggi, dua kaki?

97. Segitiga siku-siku dengan hipotenusa segments p=3,q=12 setelah tinggi. Hipotenusa, tinggi, dua kaki?

98. Segitiga siku-siku dengan hipotenusa segments p=9,q=16 setelah tinggi. Hipotenusa, tinggi, dua kaki?

99. Segitiga siku-siku dengan hipotenusa segments p=2,q=8 setelah tinggi. Hipotenusa, tinggi, dua kaki?

100. Rumus keliling lingkaran dari inscribed poligon? Tunjukkan A_n=1/2 P_n h_n dan langkah limit.

101. Apa status convergence poligon beraturan keliling menuju circumference?

102. Untuk r=2, n=4,6,8. Hitung A/P masing-masing dan bandingkan.

103. Bagi lingkaran menjadi n=4,5,6,8,9 sectors; sudut pusat?

104. Ukur diameter pan 20.2cm, circumference 63.4cm. Estimasi π?

105. Derive luas cakram dari keliling saja.

106. Roof half-silinder radius2, length8, dinding tinggi3, width4. Luas curved roof dan total tanpa floor?

107. Tambahkan pita 2m pada band di great lingkaran ideal. Jarak baru ke bumi berapa?

108. Segi delapan beraturan radius r, buktikan tali busur r√(2−√2).

109. Konstruksi ruas $(\sqrt5-1)/2$ eksak.

110. Externally garis singgung two lingkaran: buktikan garis singgung panjang 2√(Rr).

111. Lingkaran radius9: keliling inscribed segi enam, sisi inscribed persegi, keliling circumscribed persegi.

112. Rectangle8×15 inscribed lingkaran. Luas cakram?

113. Lingkaran A internally garis singgung B, B lies inside A and passes through pusat A. Luas A=64. Luas B?

114. Siklik PQRS radius12, sudut PQR=135°. Panjang arc PQR?

115. Buktikan SSS kesebangunan kebalikan.

116. Buktikan AA kesebangunan.

117. Buktikan sebangun segitiga dengan satu sisi corresponding equal ⇒ kongruen.

118. Jika ΔABC sebangun ΔDEF dengan faktor2 dari ABC ke DEF. Rasio areas dan perimeters?

119. Sebangun persegi panjang rasio area9:16. Rasio keliling?

120. Sebangun persegi panjang panjang 18 dan12. Lebar and keliling rasio?

121. Cukup kondisi persegi panjang sebangun?

122. P,Q titik-titik tengah AB,AC. Prove PQ sejajar dan half BC.

123. P,Q one-third dari A ke B,C. PQ=8. BC?

124. Bila AP=6,PB=4,PQ=5, BC apakah 5·4/6?

125. ΔABC dan ΔADE, D on AB, E on AC, sudut ADE=sudut ACB. Which pemetaan?

126. Buktikan intercept teorema untuk 3 sejajar dan 2 transversal.

127. Stick1.2m shadow2.4m, tower shadow15m. Tinggi?

128. Mirror jarak ke pohon15m, observer eye1.8m dan distance3m. Tinggi?

129. Survey dengan dua sisi CA,CB disalin pada 1/4 panjang dan vertical sudut. Jika jarak salinan 7m, original jarak?

130. Buktikan corresponding heights skala r.

131. Buktikan three segitiga siku-siku tinggi ke hipotenusa semuanya sebangun.

132. Buktikan h²=pq dan u²=cp dari sebangun.

133. Buktikan Pythagoras dari dua projection formulas.

134. Dome diameter10, wall 3 dari tepi. Tinggi?

135. Buktikan titik tengah segitiga sebangun ke original.

136. Buktikan titik tengah quadrilateral membentuk jajargenjang.

137. Buktikan trapezoid midsegment b=(b1+b2)/2 dan luas bh.

138. Trapezoid diagonal perpotongan, tinggi ratios ke bases?

139. Apakah luas two parts trapezoid yang dipisahkan midsegment selalu sama?

## 8. Evaluasi mandiri

1. Cakram radius3. Luas dan circumference?

2. Cakram radius7. Luas dan circumference?

3. Cakram radius12. Luas dan circumference?

4. Arc radius6, angle90°. Panjang?

5. Arc radius8, angle135°. Panjang?

6. Arc radius10, angle180°. Panjang?

7. Corresponding sisi 4→6, side8→berapa?

8. Corresponding sisi 6→12, side9→berapa?

9. Corresponding sisi 2→5, side7→berapa?

10. Segitiga siku-siku projection p=4,q=16. Tinggi and kaki?

11. Segitiga siku-siku projection p=3,q=27. Tinggi and kaki?

12. Jelaskan mengapa π luas konstanta juga circumf rasio.

13. Wheel radius0.5m, speed 18km/h, no-slip. Revolutions/hour?

14. Empat cans radius5, strip panjang?

15. Lingkaran garis singgung external R=25,r=4, external common garis singgung bridge?

16. Trapesium bases18,6 tinggi12; diagonal cross jarak long alas?

17. Buktikan AA kesebangunan via dilatasi and ASA.

18. Jika sisi-sisi proportional r=3, luas rasio?

19. AP=3,PB=5,QC=10, PQ∥BC. AQ?

20. Buktikan rumus AP/PB=AQ/QC tidak sama dengan AP/PB=PQ/BC.

21. Buktikan titik tengah connection segitiga half sisi dan sejajar.

22. Buktikan Pythagoras via projections.

23. Apa status rumus torus pada bab ini?

24. Tulis relation circumference to luas and radius.

25. Apakah satu sama sisi dari segitiga sebangun cukup untuk kongruen?

## 9. Pembahasan latihan

1. $4\pi$, $4\pi$.

2. $9\pi$, $6\pi$.

3. $16\pi$, $8\pi$.

4. $25\pi$, $10\pi$.

5. $36\pi$, $12\pi$.

6. $49\pi$, $14\pi$.

7. $64\pi$, $16\pi$.

8. $121\pi$, $22\pi$.

9. $169\pi$, $26\pi$.

10. $r=2\sqrt{2}$, $C=2\pi(2\sqrt{2})$.

11. $r=2\sqrt{3}$, $C=2\pi(2\sqrt{3})$.

12. $r=3\sqrt{2}$, $C=2\pi(3\sqrt{2})$.

13. $r=5$, $C=2\pi(5)$.

14. $r=5\sqrt{2}$, $C=2\pi(5\sqrt{2})$.

15. $r=8$, $C=2\pi(8)$.

16. $r=9$, $C=2\pi(9)$.

17. $r=11$, $C=2\pi(11)$.

18. $r=\frac{3}{2}$, $A=\frac{9}{4}\pi$.

19. $r=\frac{7}{2}$, $A=\frac{49}{4}\pi$.

20. $r=6$, $A=36\pi$.

21. $r=8$, $A=64\pi$.

22. $r=10$, $A=100\pi$.

23. $r=\frac{35}{2}$, $A=\frac{1225}{4}\pi$.

24. $1\pi$.

25. $1\pi$.

26. $\frac{20}{3}\pi$.

27. $\frac{20}{3}\pi$.

28. $\frac{15}{2}\pi$.

29. $\frac{35}{3}\pi$.

30. $3\pi$.

31. $0\pi$.

32. $4\pi$.

33. $120^\circ$.

34. $\frac{225}{2}^\circ$.

35. $144^\circ$.

36. $90^\circ$.

37. $135^\circ$.

38. $8$.

39. $9$.

40. $8$.

41. $\frac{15}{2}$.

42. $6$.

43. $42\pi$, $60\pi$, $21\pi$ (curved only).

44. $80\pi$, $112\pi$, $40\pi$ (curved only).

45. $80\pi$, $130\pi$, $40\pi$ (curved only).

46. $108\pi$, $180\pi$, $54\pi$ (curved only).

47. $16+4\pi$, $24+4\pi$, $64-16\pi$.

48. $32+8\pi$, $48+8\pi$, $256-64\pi$.

49. $48+12\pi$, $72+12\pi$, $576-144\pi$.

50. $56+14\pi$, $84+14\pi$, $784-196\pi$.

51. $N=12000/(0.4\pi)=30000/\pi$.

52. $N=18000/(0.6\pi)=30000/\pi$.

53. $N=24000/(0.8\pi)=30000/\pi$.

54. $N=30000/(0.5\pi)=60000/\pi$.

55. $V=8\pi^{2}$, $S=16\pi^{2}$; teorema Pappus sebagai preview, belum bukti integral.

56. $V=48\pi^{2}$, $S=48\pi^{2}$; teorema Pappus sebagai preview, belum bukti integral.

57. $V=180\pi^{2}$, $S=120\pi^{2}$; teorema Pappus sebagai preview, belum bukti integral.

58. $2\sqrt{400}=2(20)$.

59. $2\sqrt{100}=2(10)$.

60. $2\sqrt{36}=2(6)$.

61. $2\sqrt{36}=2(6)$.

62. Hex $A=8\sqrt3,P=8\sqrt3$; gabungan $A=16\sqrt3,P=16\sqrt3$.

63. Hex $A=50\sqrt3,P=20\sqrt3$; gabungan $A=100\sqrt3,P=40\sqrt3$.

64. Hex $A=128\sqrt3,P=32\sqrt3$; gabungan $A=256\sqrt3,P=64\sqrt3$.

65. Hex $A=200\sqrt3,P=40\sqrt3$; gabungan $A=400\sqrt3,P=80\sqrt3$.

66. Hex $A=288\sqrt3,P=48\sqrt3$; gabungan $A=576\sqrt3,P=96\sqrt3$.

67. $r=3$, sisi $21$.

68. $r=\frac{3}{2}$, sisi $\frac{27}{2}$.

69. $r=\frac{8}{5}$, sisi $\frac{96}{5}$.

70. $r=\frac{4}{9}$, sisi $\frac{20}{3}$.

71. $r=\frac{2}{3}$, sisi $12$.

72. $r=\frac{5}{7}$, sisi $\frac{20}{7}$.

73. $r=2$, $( 6,10,14)$.

74. $r=\frac{3}{2}$, $( \frac{15}{2},\frac{21}{2},12)$.

75. $r=2$, $( 8,12,18)$.

76. $r=\frac{3}{2}$, $( 9,12,15)$.

77. $r=\frac{11}{4}$, $( \frac{11}{2},\frac{33}{4},11)$.

78. $x/y=u/v$, $u=6$.

79. $x/y=u/v$, $u=10$.

80. $x/y=u/v$, $u=14$.

81. $x/y=u/v$, $u=12$.

82. $x/y=u/v$, $u=\frac{8}{3}$.

83. $PQ/BC=AP/AB=\frac{2}{5}$, $BC=\frac{35}{2}$.

84. $PQ/BC=AP/AB=\frac{7}{10}$, $BC=\frac{50}{7}$.

85. $PQ/BC=AP/AB=\frac{1}{4}$, $BC=24$.

86. $PQ/BC=AP/AB=\frac{5}{9}$, $BC=\frac{72}{5}$.

87. $4/6=9/x$, $x=\frac{27}{2}$.

88. $2/5=8/x$, $x=20$.

89. $7/3=14/x$, $x=6$.

90. $8/5=12/x$, $x=\frac{15}{2}$.

91. Long $6$, short $4$.

92. Long $6$, short $2$.

93. Long $\frac{15}{2}$, short $\frac{9}{2}$.

94. Long $10$, short $5$.

95. $c=13, h=6, u=2\sqrt{13}, v=3\sqrt{13}$.

96. $c=25, h=10, u=5\sqrt{5}, v=10\sqrt{5}$.

97. $c=15, h=6, u=3\sqrt{5}, v=6\sqrt{5}$.

98. $c=25, h=12, u=15, v=20$.

99. $c=10, h=4, u=2\sqrt{5}, v=4\sqrt{5}$.

100. n segitiga centres luas b_n h_n/2, P_n=n b_n. Dengan A_n→πr²,h_n→r,P_n→C, ambil limit lalu bagi r>0 →C=2πr.

101. Asumsi/argumen geometris limit yang perlu fondasi formal; dalam/luar poligon mengapit, panjang supremum dibahas sebelumnya. Jangan menyamakan poligon berhingga dengan circumference.

102. 4-gon A8,P8√2; 6-gon A6√3,P12; 8-gon A8√2,P16√(2−√2); target4π dan4π.

103. 90°,72°,60°,45°,40°. Ukur b,h dan pakai A=n b h/2,P=n b; semakin halus mendekati lingkaran.

104. 63.4/20.2≈3.1386. Angka model hipotetis; alat ukur tidak membuktikan eksak.

105. r=C/(2π), substitusi A=πr²=C²/(4π).

106. Roof=πrh=16π. End gables4π, walls 2(8)(3)+2(4)(3)=72. Total72+20π.

107. Δ/(2π)=1/π m≈31.8cm, independent radius.

108. Coordinate bersebelahan titik-titik sudut (r,0),(r/√2,r/√2). Kuadrat jarak=r²(2−√2).

109. Segitiga right legs1,2 gives hipotenusa√5, subtract unit1, bisect remainder. Nilai sisi decagon disediakan sumber, belum bukti.

110. Pusat jarak R+r, komponen perp garis singgung |R−r|; Pythagoras garis singgung kuadrat=(R+r)²−(R−r)²=4Rr.

111. 54, 9√2,72.

112. Diagonal17 diameter, radius17/2, area289π/4.

113. r_B=R/2, luas B16.

114. Arc yang intercepted tanpa Q=270°, arc PQR=90°, length6π.

115. Skala original by constant sisi-rasio r, sisi-sisi become equal with sasaran, SSS.

116. Ketiga corresponding sudut-sudut equal, choose r for corresponding sisi, skala, ASA.

117. Faktor r=1, skala identitas, kongruen.

118. Luas DEF:ABC=4, keliling=2.

119. 3:4.

120. 3:2 untuk keduanya.

121. Rasio sisi bersebelahan sama, setelah urutan terselaraskan; penskalaan membuat masing-masing lengths sama.

122. Dilatasi pusat A r=1/2 memetakan BC ke PQ; segment citra sejajar and half-panjang.

123. 24 oleh dilatasi faktor3.

124. Tidak. AP/AB=6/10=PQ/BC, BC=25/3, AP/PB hanya sesuai dengan AQ/QC.

125. A↔A,D↔C,E↔B (AA). Bukan otomatis DE∥BC.

126. Garis sejajar K melalui titik K'∩L1; interval equal oleh jajargenjang, lalu AP/PB=AQ/QC.

127. 1.2·15/2.4=7.5m.

128. 9m, segitiga siku-siku sebangun dengan equal incidence/refleksi.

129. 28m oleh SAS kesebangunan.

130. Dilatasi sends tegak lurus garis ke tegak lurus dan jarak faktor r; atau dua small segitiga siku-siku AAA pada corresponding sisi-sisi.

131. Shared acute sudut di B/C dan semua right, AA; transitivity.

132. Corresponding rasio p/h=h/q dan u/c=p/u (urutan sesuai).

133. u²=cp, v²=cq, jumlah c(p+q)=c².

134. √(3·7)=√21.

135. Three midsegments masing-masing half corresponding sisi-sisi; SSS kesebangunan.

136. Berhadapan midsegments sejajar diagonal sama dan equal separuh; ulang diagonal lain.

137. Diagonal titik tengah membagi midsegment menjadi dua segitiga midsegments; sejajar yang melalui satu titik berimpit. Jumlah setengah masing-masing alas. Luas=average bases×tinggi.

138. Segitiga kedua sisi sebangun (vertical and alternate sudut-sudut); tinggi ratios sama as bases.

139. Tidak: tinggi sama, tetapi rata-rata alas tiap bagian umumnya berbeda jika bases original unequal.

## 10. Pembahasan evaluasi

1. $9\pi$, $6\pi$.

2. $49\pi$, $14\pi$.

3. $144\pi$, $24\pi$.

4. $3\pi$.

5. $6\pi$.

6. $10\pi$.

7. $12$.

8. $18$.

9. $\frac{35}{2}$.

10. $h=8,u=4\sqrt{5},v=8\sqrt{5}$.

11. $h=9,u=3\sqrt{10},v=9\sqrt{10}$.

12. Limit inscribed poligon A_n=1/2P_n h_n →πr²=Cr/2, sehingga C/d=π.

13. 18000/π.

14. 40+10π.

15. 2√100=20.

16. 12*18/24=9.

17. Skala one segitiga so corresponding sisi equal, two sudut equal because skala preserves, ASA kongruen.

18. 9:1 jika segitiga scaled dari original.

19. AQ/QC=AP/PB=3/5 ⇒ AQ6.

20. Dari x/(x+y)=u/(u+v), cross multiply xv=yu; PQ/BC tetap x/(x+y), bukan x/y.

21. Dilatasi pusat titik sudut r=1/2 memetakan sisi di hadapan.

22. u²=cp,v²=cq, jumlah c(p+q)=c².

23. Preview Pappus yang membutuhkan derivasi lanjut; bukan bukti dari sekadar keliling dikali luas tanpa syarat.

24. A=C²/(4π), r=C/(2π).

25. Ya jika corresponding, skala r=1.

## 11. Gerbang penguasaan

Sasaran 20/25 evaluasi, benar semua soal prasyarat/rasio whole vs part/parameter limit dan pilihan model. Kredit R8 §§8.4–8.5, seluruh latihan tambahan lingkaran, R1 §7.2. R8 Bab 8 dan R1 Bab 7 lengkap. Selanjutnya volume dan luas permukaan ruang, termasuk bukti volume bola yang sebelumnya hanya dipakai sebagai hipotesis.
