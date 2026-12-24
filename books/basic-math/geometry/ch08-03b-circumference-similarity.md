# Bab 8.3 B — Keliling lingkaran dan kesebangunan

**Sumber:** R8 Bab 8 §§4–5 hlm. 235–260 sampai sebelum Bab 9; R1 Bab 7 §2 hlm. 180–185 (hlm.186 kosong). Semua latihan termasuk tambahan tentang lingkaran dicakup kembali dengan contoh baru. Bukti keliling menggunakan pendekatan poligon dan status limit yang dijelaskan, bukan mengasumsikan rumus yang hendak dibuktikan.

## 1. Keliling dari poligon

Kita sudah mendefinisikan π sebagai area cakram unit dan mendapatkan $A_r=\pi r^2$ melalui dilatasi. Lingkaran adalah batas cakram; keliling $C$ adalah panjang kurva batas. Apakah π yang sama memberi $C=2\pi r$? Hubungan ini bukan definisi area, melainkan hasil yang perlu dibuktikan. 

| Istilah | Asal | Makna/status |
|---|---|---|
| Circumference | Latin *circum* (sekitar) dan *ferre* (membawa). | Panjang batas lingkaran, satuan panjang. |
| Perimeter | Yunani *peri*, sekitar dan *metron*, ukuran. | Panjang jalur batas, poligon berupa jumlah sisi. |
| Inscribed | Latin *inscribere*, menuliskan di dalam. | Semua vertex poligon berada pada lingkaran. |
| Apotema | Yunani *apotithenai*, meletakkan. | Tinggi dari pusat ke chord sisi regular polygon. |
| Torus | Latin *torus*, bantalan. | Benda berbentuk cincin dengan penampang lingkaran; volume dan surface area melalui prinsip lanjut. |
| Kesebangunan | Latin *similis*, mirip, untuk istilah *similarity*. | Bangun satu kongruen dengan dilatasi positif bangun lain. |
| Faktor skala | Latin *scala*, tangga. | Rasio panjang pasangan bersesuaian yang positif dan konstan. |
| Transitivitas | Latin *transire*, melintasi. | Jika A berkaitan dengan B dan B dengan C, maka A berkaitan dengan C. |
| Midsegment | Latin *medius*, tengah. | Ruas penghubung dua midpoint sisi segitiga atau trapezoid. |

![Poligon inscribed dan circumscribed yang semakin rapat](assets/circle-limit.svg)

Bagi circle radius r>0 menjadi n sektor sama, sudut pusat 360/n, sambungkan endpoint menjadi regular n-gon. Dari tiap segitiga pusat, sisi alas b_n dan tinggi h_n. Rectangle? Tidak: triangle, jadi area setengah base×height. Perimeter polygon $P_n=nb_n$, area $A_n=n b_nh_n/2$, tepat sehingga

```math
A_n=\frac12P_nh_n.
```

Jika n=4, $b_4=r\sqrt2, h_4=r/\sqrt2, P_4=4r\sqrt2, A_4=2r^{2}$. Jika n=6, b₆=r, h₆=r√3/2, area $3r^{2}\sqrt3/2$, perimeter6r. Jika n=8, area $2\sqrt2r^{2}$, b₈=$r\sqrt{2-\sqrt2}$ (derivasi nanti). 
     
Saat n mengganda, b_n mengecil, dan $h_n=\sqrt{r^{2}-b_n^{2}/4}$ mendekati r. Untuk area, disc mengandung inscribed polygon dan termuat dalam circumscribed regular polygon tangent pada titik tengah busur tiap sisi. Bentuk tangent polygon dapat dipandang sebagai dilatasi inscribed polygon dengan faktor r/h_n (dengan orientasi yang sama, sisi garis digeser radial). Area bounds $A_n\le \pi r^{2}\le (r/h_n)^2A_n$. Ketika h_n→r, faktor→1 sehingga A_n→πr². Untuk panjang, definisi panjang kurva rectifiable sebagai supremum polygonal sums: polygon inscribed yang diperhalus menghasilkan panjang P_n meningkat oleh ketaksamaan segitiga. Circumference ditaksir dari atas oleh polygon tangent, dengan perimeter $(r/h_n)P_n$. Kesimpulan batas atas length bergantung pada fakta convexity bahwa perimeter convex inscribed polygon tidak melebihi perimeter convex polygon circumscribed; pembuktian melalui proyeksi atau definisi panjang kurva akan diperdalam kelak. Di tahap ini gunakan asumsi limit geometris yang dijelaskan R8/R1: P_n→C. Kita dapat menghindari klaim semua urutan polygonal arbitrary pasti konvergen; regular subdivisions pada circle terkontrol. 
     
Karena A_n=1/2 P_n h_n dan dua faktor mempunyai limit berhingga, aturan produk limit memberi $\pi r^{2}=\frac12 C r$. Bagi r>0:

```math
C=2\pi r.
```

Maka rasio C/d dengan diameter d=2r adalah π yang sama dengan area unit disk. Untuk r=0, batas titik dan C=0 secara degenerat; tidak boleh membagi r=0. Ini bukti geometris bersandar pada convergence assumptions, bukan definisi epsilon-delta; kalkulus memberi landasan lebih formal. Bukti lain pada luas sphere akan menggunakan pendekatan cincin. R1 §7.2 juga mengarahkan ke induksi dan penjumlahan (Bab 16) untuk fondasi perhitungan lebih lanjut; jangan mengklaim materi sum/induction sudah selesai.

**Ukuran arc** θ derajat pada radius r: $\ell=\theta C/360=\theta\pi r/180$. Sudut derajat berbeda dari panjang arc; dengan radius berbeda, sudut sama berarti panjang diskalakan. Jika $\ell$ diberikan, $\theta=180\ell/(\pi r)$; jika θ>0 dan $\ell$ diberikan, $r=180\ell/(\pi\theta)$. Jika θ=0 dan $\ell=0$, r tidak ditentukan. 
     
Invers area/keliling:

```math
r=\frac{C}{2\pi},\quad A=\frac{C^2}{4\pi},\quad C=2\sqrt{\pi A}.
```

Contoh area $50\pi$ cm² memberi r=√50 dan keliling10√2π cm. Keliling 18π m memberi r=9 dan area81π m². Satuan harus konsisten.

### 1.1 Eksperimen poligon dan pita

Untuk r=3 cm, hitung θ=360/n untuk n=4,5,6,8,9 yaitu 90,72,60,45,40. Buat poligon memakai protractor dan ruler, ukur b,h (radius harus sama), hitung A_n dan P_n. Bandingkan model area 9π≈28.274, keliling6π≈18.850. Untuk n=4, A=18,P=12√2≈16.971; n=6, A=13.5√3≈23.383,P=18. Untuk n=8, A=18√2≈25.456,P=24√(2−√2)≈18.369. Nilai n=5,9 dapat diukur atau dihitung trig kelak; secara opsional kalkulator trig degree memberi formulasi $b_n=2r\sin(180/n), h_n=r\cos(180/n)$ (preview sin/cos; tidak perlu menganggap teori trig sudah selesai). 
     
Ambil dua benda bundar, ukur diameter dan keliling dengan pita tidak melar. Rasio mendekati 3.14, mungkin error karena ujung benda, ketebalan pita atau skala alat. Contoh pengukuran hipotetis C=31.5 cm dan diameter10 cm memberi 3.15, cukup baik satu desimal. Ini bukan bukti nilai π universal; bukti skala dan limit di atas memberikan dasar.

## 2. Aplikasi keliling dan diameter

**Silinder dan half-cylinder.** Buka permukaan lateral silinder radius r, tinggi h menjadi rectangle lebar2πr dan tinggi h; luas lateral $2\pi rh$. Jika kedua tutup ada, tambahkan $2\pi r^{2}$; satu tutup tambah satu. Half-cylinder adalah setengah permukaan lateral, area πrh; kalau bahan juga menutup bidang diameter dan endcaps, tambahkan 2rh dan πr², sesuai objek. Contoh silinder r=4,h=7 lateral56π, dua tutup88π. Roof pondok berbentuk half-cylinder radius3, panjang10, di atas dinding tinggi4 dengan width6: curved roof30π; dua gable semicircle bersama9π; dua dinding panjang2(10)(4)=80 dan dua ujung2(6)(4)=48; total tanpa lantai128+39π. Jika "roof" termasuk kedua ujung bulat, definisikan pembagian area sebelum menghitung.
     
**Pita kaleng.** Empat disk sama radius r disusun 2×2 rapat. Pusat membentuk square sisi2r. Pita ketat di sekelilingnya terdiri dari empat tangents lurus total8r dan empat arc quarter dengan total satu putaran2πr; panjang $8r+2\pi r$. Untuk enam disk 3×2 rapat, centers rectangle sisi4r dan2r, segmen lurus total12r, curve 2πr, total12r+2πr. Jika r=4 cm, 48+8π cm. Box square yang memuat empat disk r rapat memiliki sisi4r, area16r²; wasted area $16r^{2}-4\pi r^{2}$. Untuk jari-jari3, waste144−36π. Pita tidak melar dan ketebalan disk diabaikan. 
     
**Roda tanpa slip.** Dalam satu putaran roda radius r, jarak melalui ground adalah C. Jika kecepatan v panjang/jam, jumlah putaran per jam N=v/C, asalkan unit sama dan tidak slip. Contoh sepeda 18 km/jam radius0.3 m: N=$18000/(0.6\pi)=30000/\pi$ putaran/jam. Jika wheel diameter0.5 m dan 240 rpm, speed120π m/menit. Kecepatan angular dalam rad/s dan energi roll dipelajari terpisah. 
     
**Belt mengelilingi sphere ideal.** Great circle radius r. Tambah pita panjang Δ m, atur kembali konsentris dengan radius r+h, maka $2\pi(r+h)-2\pi r=\Delta$, sehingga $h=\Delta/(2\pi)$. Tambah1 m memberi gap≈0.159 m (15.9 cm), tak tergantung radius awal. Jika belt tidak konsentris atau tidak ditahan, bentuknya tidak mesti circular; ketinggian gap tidak seragam.
     
**Torus (preview).** Penampang disk radius b bergerak satu putaran dengan pusat lintasan radius a>b>0. Secara heuristik menggunakan pusat penampang, volume $2\pi a\cdot \pi b^{2}=2\pi^{2}ab^{2}$ dan surface area $2\pi a\cdot2\pi b=4\pi^{2}ab$. Ini teorema Pappus jika kondisi sesuai; derivasi integral belum diberikan, bukan sekadar mengalikan dua panjang sebagai bukti. R8 meminta dugaan volume dan area, jadi statusnya preview. b≥a membuat self-intersection atau horn torus, formula perlu konteks lain.

## 3. Lingkaran dan bangun kompleks

Regular octagon inscribed radius x. Central angle45. Ambil dua vertex berdekatan O=(0,0), A=(x,0), B=(x/√2,x/√2) karena triangle 45–45. Jarak chord

```math
AB^2=(x-x/\sqrt2)^2+(x/\sqrt2)^2=x^2(2-\sqrt2),
```

maka AB=$x\sqrt{2-\sqrt2}$. R8 memberi panjang sisi regular decagon radius1 sebagai $(\sqrt5-1)/2$. Untuk **mengonstruksi panjang** ini, buat triangle kanan kaki1 dan2 sehingga hypotenuse√5, kurangi ruas1 pada garis, bagi dua dengan mediatriks. Ini tidak membuktikan identity panjang decagon tanpa bukti tambahan; sumber menyajikannya sebagai data untuk konstruksi panjang.
     
Dua circle externally tangent dengan radius R,r, common external tangent menyentuh B,C. Pusat terpisah R+r; kedua radius perpendicular tangent parallel. Perpindahan relatif tegak lurus tangent |R−r|, segmen BC adalah komponen searah tangent. Pythagoras:

```math
BC^2=(R+r)^2-(R-r)^2=4Rr,
```

jadi $BC=2\sqrt{Rr}$. Jika R=16,r=9, BC=24. Untuk internally tangent, jarak pusat |R−r| dan panjang common external tangent terdegenarasi 0 pada titik sentuh bersama; jangan pakai formula kasus external ke internal.
     
Dua segitiga sama sisi circumscribed dengan orientasi berlawanan terhadap lingkaran radius r sedemikian rupa intersection regular hexagon, outline union membentuk bintang enam ujung. Hexagon memiliki apotema r, maka s=2r/√3. Luas hex $3sr=2\sqrt3r^{2}$; perimeter6s=$4\sqrt3r$. Daerah union terdiri dari hexagon (enam equilateral triangles sisi s) plus enam triangle luar sisi s dengan syarat konfigurasi simetris, jadi area dua kali hex $4\sqrt3r^{2}$, perimeter 12s=$8\sqrt3r$. Untuk r=6, hex area72√3, union144√3. 
     
Circle C=14π, radius7; inscribed hexagon perimeter42, inscribed square sisi7√2; circumscribed square sisi14, perimeter56. Rectangle 6×8 inscribed, diagonal10 diameter, radius5, area25π. Circle A radius R, circle B internally tangent A dan lewat pusat A: jarak pusat =r_B (karena O_A pada B), juga R−r_B, jadi r_B=R/2 dan area B seperempat A. 
     
Quadrilateral PQRS cyclic radius 10 dengan angle PQR=140° mencegat arc PR yang tidak memuat Q berukuran280°. Maka arc PQR yang memuat Q hanya80°, panjang $80/360(20\pi)=40\pi/9$. Pemilihan arc penting; bukan 280° yang ditanya.

## 4. Definisi dan tes kesebangunan

![Perbandingan sesuai dan midsegment](assets/similar-triangles.svg)

Bangun S dan T disebut sebangun jika ada dilation r>0 pada S sehingga citranya kongruen dengan T. Ini membolehkan posisi/rotasi/refleksi berbeda, asalkan bentuk sama. Semua circle proper sebangun melalui skala radius dan translasi pusat; circle radius sama kongruen. Rectangle dengan panjang dan lebar berasio sama (setelah memilih orientation yang sesuai) sebangun; contoh 2×3 dan4×6. Rectangle 2×4 dan3×5 tidak sebangun karena rasio berbeda, meski sama-sama empat right angles. 

Jika dua triangles similar, corresponding sides $a',b',c'$ memenuhi

```math
\frac{a'}a=\frac{b'}b=\frac{c'}c=r>0,
```

angles corresponding equal karena dilation dan congruence preserve angles. Perimeter ratio r, area ratio r²; height yang bersesuaian ratio r karena distance dan perpendicular preserved. 
     
**SSS similarity converse:** jika ketiga pasangan sides proporsional dengan faktor sama r>0, dilate T dengan r; sisi hasil sama dengan sides T', SSS memberi congruent. Maka similar. 
     
**AAA/AA similarity:** jika dua angles corresponding sama, ketiga angle sama dari jumlah180. Pilih satu side a↔a'; $r=a'/a>0$. Dilate T oleh r menghasilkan side ra=a', angles tetap sama termasuk dua angles mengapit side itu. ASA memberi congruent dengan T', sehingga similar. 
     
**SAS similarity (pengembangan):** jika dua side pairs proporsional dengan r dan sudut apit equal, dilate T dengan r dan gunakan SAS. Tidak berlaku dua sisi dan nonincluded angle tanpa syarat tambahan. Tiga angle saja tidak cukup untuk congruence, tetapi cukup similarity. Similarity is reflexive (r=1), symmetric (r⁻¹) dan transitive karena rasio sides composition r_1r_2 tetap dan SSS similarity. Untuk bangun umum, komposisi dilatasi dan isometri mengubah semua jarak dengan faktor produk dan dapat dinormalisasi menjadi isometri (bukti manipulasi pemetaan pada Bab 10); untuk segment/triangle sudah terbukti lewat rasio. Bila similar triangles punya satu corresponding side sama, r=1 sehingga congruent.

Contoh T sisi 4,6,9, T' sisi corresponding 10 pada a=4. r=2.5; lainnya 15,22.5. Jika current side terbesar 12, triangle original sides 5,8,10, r=12/10=6/5; sides 6,9.6,12. Jangan membagi side yang bukan sesuai. Contoh AA dengan susunan terbalik: ΔABC dan ΔADE dengan D pada AB, E pada AC, ∠ADE=∠ACB. Shared angle A, correspondence A↔A,D↔C,E↔B. Meski DE tidak sejajar BC pada umumnya, similarity tetap sah karena angle match yang tepat. Maka $AD/AC=AE/AB=DE/CB$. Jika AD=6,AC=9,AE=8, maka AB=12. Membuat asumsi DE∥BC tanpa label adalah kesalahan.

## 5. Paralel dan perbandingan ruas

Pada triangle ABC, P∈AB dan Q∈AC interior, PQ∥BC. Alternate/corresponding ∠APQ=∠ABC dan ∠AQP=∠ACB; AA membuat ΔAPQ~ΔABC. Maka

```math
\frac{AP}{AB}=\frac{AQ}{AC}=\frac{PQ}{BC}.
```

Jika AP=x,PB=y,AQ=u,QC=v semuanya positif, $x/(x+y)=u/(u+v)$; kali silang memberi $xu+xv=xu+yu$; sehingga $x/y=u/v$. Ini **hasil tambahan** dari proporsi whole, bukan mengganti denominator sesuka hati. PQ/BC sama AP/AB, bukan AP/PB. 
     
Contoh AP=4, PB=6, QC=9. $AQ=u$: $4/10=u/(u+9)$ ⇒ 4u+36=10u ⇒ u=6. Jika PQ=7, BC=7·10/4=17.5. Jika P,Q midpoint, r=1/2 dari ABC ke APQ; PQ=BC/2 dan parallel karena dilation dari A dengan faktor1/2 maps B→P,C→Q. Jika P,Q pada 1/3 posisi dari A, PQ=BC/3. Sebaliknya jika AP/AB=AQ/AC=t>0, gambar dilation pusat A, faktor t; PQ citra BC paralel. Di luar ruas (pada ray yang sama), t>1 masih bekerja, tetapi formula AP/PB partition memakai signed lengths atau konfigurasi interior; jangan memakai y=PB seolah dapat dikurangi pada urutan terbalik. Jika t=1, PQ=BC dan coincide; jika t=0 dilatasi kolaps bukan triangle similar proper.

Tiga garis parallel L₁,L₂,L₃ dipotong dua transversal K,K'. Pada masing-masing transversal, jarak antara L₁,L₂ adalah x,u, antara L₂,L₃ adalah y,v. Buat garis K₁ melalui titik potong K' dengan L₁ dan parallel K; jarak antar Lᵢ pada K₁ sama dengan K (rectangle/parallelogram opposite sides) sehingga x,y dipindah menjadi dua potongan di K₁. Sekarang K₁ dan K' membentuk dua ray dari titik pada L₁, L₂,L₃ memberi corresponding segments sejajar. Teorema AP/PB=AQ/QC memberi x/y=u/v. Jika transversal K'∥K, kedua potongan equal pairwise dan formula langsung; jika interseksi dan arah dipilih opposite, gunakan absolute lengths dari garis sejajar berurutan. 
     
Contoh K memotong jarak4,6; K' jarak9,u. $4/6=9/u$, u=13.5. Jika tiga garis berimpit atau titik perpotongan tidak berbeda, denominator dapat nol dan theorem tidak berlaku.

### 5.1 Aplikasi pengukuran dengan similar triangles

Bayangan: pada tanah datar dengan cahaya sinar parallel, tiang 1.5 m bayangan3 m, menara bayangan14 m. Kedua triangles right dan angle incidence sama, AA similarity, tinggi menara 1.5·14/3=7 m. Jika tanah miring, sumber cahaya titik dekat atau waktu pengukuran berbeda banyak, model gagal.
     
Mirror: letakkan mirror horizontal pada tanah, jarak ke kaki pohon12 m. Mata observer 1.6 m di atas tanah dan jarak mendatar2.4 m ke mirror saat melihat puncak. Hukum pantulan sudut datang=keluar, dua right triangles similar karena angle terhadap ground equal. $H/12=1.6/2.4$, H=8 m. Perlakukan jarak tanah, eye height dan posisi mirror dengan hati-hati. 
     
Survey dengan skala: baseline AB melintasi celah. Pilih C di tanah yang memungkinkan dua sightlines, buat P, Q pada perpanjangan CA, CB dengan CP=CA/3, CQ=CB/3 di sisi seberang C. Angle vertical C equal, SAS similarity dengan scale1/3, PQ=AB/3. Jika CP,CQ pada jalur aman dan PQ dapat diukur, AB=3 PQ. Ini model geometri yang mengasumsikan bidang datar dan garis pandang yang sesuai.

## 6. Tinggi right triangle, midsegment dan trapezoid

Right triangle ABC, siku di A, D proyeksi A ke hypotenuse BC. ∠BAC=∠ADC=90, sudut C sama, third angle follows. Dengan korespondensi $\triangle ABC\sim\triangle DAC$ (A→D,B→A,C→C); juga $\triangle ABC\sim\triangle DBA$ (A→D,B→B,C→A). Kedua small triangles similar secara transitive. Misal BD=p,DC=q, BC=c=p+q, AD=h, AB=u,AC=v. Dari pasangan sesuai:

```math
\frac{u}{c}=\frac{p}{u}\Rightarrow u^{2}=cp,\quad
\frac{v}{c}=\frac{q}{v}\Rightarrow v^{2}=cq,\quad
\frac{p}{h}=\frac{h}{q}\Rightarrow h^{2}=pq.
```

Untuk rumus terakhir, correspondence D siku, B↔A di small triangle lain, maka side BD berhadapan angle A kecil di ADC? Rasio dapat diturunkan eksplisit dari $\triangle DBA\sim\triangle DAC$: D↔D, B↔A, A↔C, sehingga DB/DA=DA/DC. Jadi tepat. Ini memberi bukti alternatif Pythagoras: u²+v²=c(p+q)=c².
     
Contoh q=9,h=6, p=h²/q=4, c=13,u=2√13,v=3√13. Perimeter $13+5\sqrt{13}$. Jika h=10,p=5, q=20, c=25, u=5√5,v=10√5. Dome semicircle diameter8 m, wall vertikal di titik pembagi diameter pada jarak2 dari tepi, proyeksi membagi p=2,q=6; triangle dalam semicircle kanan di puncak, tinggi wall $h=\sqrt{12}=2\sqrt3$ m. Model penampang ideal. 

### 6.1 Midsegments

Triangle ABC, D,E midpoint AB,AC, dilation pusat A r=1/2 maps B→D,C→E, jadi DE∥BC dan DE=BC/2. Tiga midpoint F pada BC: DE=BC/2, EF=AB/2, FD=AC/2; SSS similarity memberi central triangle DEF similar ABC dengan korespondensi tepat dan faktor1/2, area1/4. Untuk quadrilateral WXYZ simple (cembung dalam R8), hubungkan midpoint sides P,Q,R,S. Dari diagonal WY, midsegments PQ dan RS parallel WY dan equal WY/2; dari diagonal XZ pasangan lain parallel. Maka midpoint parallelogram. Ini Teorema Varignon (nama matematikawan) sebagai label, bukan syarat pemahaman. 
     
Trapezoid ABCD dengan AB dan DC parallel, bases b1=AB,b2=DC. Hubungkan midpoint legs AD,BC, sebut M,N. Tarik diagonal AC, midpoint K. Dalam ADC, MK∥DC dan MK=DC/2; dalam ABC, KN∥AB dan KN=AB/2. Karena kedua garis melalui K parallel garis yang sama, MK dan KN lie on same line; K di antara M,N pada setup convex, sehingga $MN=(b1+b2)/2$. Area trapezoid dari theorem area sebelumnya equals $hb$ dengan b=MN. Midsegment membagi tinggi dua, bukan selalu area dua sama. 
     
Trapezoid bases a≥b, tinggi h, diagonals bertemu O. Triangle OAB dan OCD similar dari vertical angles di O, alternate angles di bases, sehingga $d(O,AB)/d(O,CD)=a/b$ (altitudes corresponding scale, dapat dibuktikan dari right triangles dengan same angle). Dua tinggi jumlah h. Maka jarak dari base panjang $ha/(a+b)$ dan dari base pendek $hb/(a+b)$. Contoh a=18,b=6,h=8, jarak dari long base6, short base2. 

## 7. Latihan

Pisahkan perhitungan yang eksak dari pengukuran dan nyatakan pasangan sisi yang corresponding.
1. Cakram radius 2. Area dan keliling?

2. Cakram radius 3. Area dan keliling?

3. Cakram radius 4. Area dan keliling?

4. Cakram radius 5. Area dan keliling?

5. Cakram radius 6. Area dan keliling?

6. Cakram radius 7. Area dan keliling?

7. Cakram radius 8. Area dan keliling?

8. Cakram radius 11. Area dan keliling?

9. Cakram radius 13. Area dan keliling?

10. Disk area 8π. Radius dan keliling?

11. Disk area 12π. Radius dan keliling?

12. Disk area 18π. Radius dan keliling?

13. Disk area 25π. Radius dan keliling?

14. Disk area 50π. Radius dan keliling?

15. Disk area 64π. Radius dan keliling?

16. Disk area 81π. Radius dan keliling?

17. Disk area 121π. Radius dan keliling?

18. Circumference 3π. Radius, area?

19. Circumference 7π. Radius, area?

20. Circumference 12π. Radius, area?

21. Circumference 16π. Radius, area?

22. Circumference 20π. Radius, area?

23. Circumference 35π. Radius, area?

24. Arc θ=45°, radius 4. Panjang arc?

25. Arc θ=30°, radius 6. Panjang arc?

26. Arc θ=150°, radius 8. Panjang arc?

27. Arc θ=120°, radius 10. Panjang arc?

28. Arc θ=270°, radius 5. Panjang arc?

29. Arc θ=300°, radius 7. Panjang arc?

30. Arc θ=60°, radius 9. Panjang arc?

31. Arc θ=0°, radius 4. Panjang arc?

32. Arc θ=360°, radius 2. Panjang arc?

33. Circle radius 6, arc panjang 4π. Tentukan central angle.

34. Circle radius 8, arc panjang 5π. Tentukan central angle.

35. Circle radius 10, arc panjang 8π. Tentukan central angle.

36. Circle radius 12, arc panjang 6π. Tentukan central angle.

37. Circle radius 4, arc panjang 3π. Tentukan central angle.

38. Arc length 2π, central angle 45°. Radius?

39. Arc length 3π, central angle 60°. Radius?

40. Arc length 4π, central angle 90°. Radius?

41. Arc length 5π, central angle 120°. Radius?

42. Arc length 6π, central angle 180°. Radius?

43. Silinder r=3, h=7. Luas lateral, tertutup dan half-cylinder roof?

44. Silinder r=4, h=10. Luas lateral, tertutup dan half-cylinder roof?

45. Silinder r=5, h=8. Luas lateral, tertutup dan half-cylinder roof?

46. Silinder r=6, h=9. Luas lateral, tertutup dan half-cylinder roof?

47. Empat disk radius 2 tersusun 2×2 rapat. Panjang pita, enam disk 3×2, waste dalam square box4?

48. Empat disk radius 4 tersusun 2×2 rapat. Panjang pita, enam disk 3×2, waste dalam square box4?

49. Empat disk radius 6 tersusun 2×2 rapat. Panjang pita, enam disk 3×2, waste dalam square box4?

50. Empat disk radius 7 tersusun 2×2 rapat. Panjang pita, enam disk 3×2, waste dalam square box4?

51. Roda radius 0.2 m, speed 12 km/jam no-slip. Putaran/jam?

52. Roda radius 0.3 m, speed 18 km/jam no-slip. Putaran/jam?

53. Roda radius 0.4 m, speed 24 km/jam no-slip. Putaran/jam?

54. Roda radius 0.25 m, speed 30 km/jam no-slip. Putaran/jam?

55. Torus model a=4,b=1. Beri dugaan volume/surface area beserta status.

56. Torus model a=6,b=2. Beri dugaan volume/surface area beserta status.

57. Torus model a=10,b=3. Beri dugaan volume/surface area beserta status.

58. Two external tangent circles radius 25,16. Jarak titik tangent pada common external tangent?

59. Two external tangent circles radius 20,5. Jarak titik tangent pada common external tangent?

60. Two external tangent circles radius 9,4. Jarak titik tangent pada common external tangent?

61. Two external tangent circles radius 36,1. Jarak titik tangent pada common external tangent?

62. Bintang dua triangle sama sisi circumscribed radius 2, intersection regular hexagon. Luas/perimeter hex, area/perimeter union?

63. Bintang dua triangle sama sisi circumscribed radius 5, intersection regular hexagon. Luas/perimeter hex, area/perimeter union?

64. Bintang dua triangle sama sisi circumscribed radius 8, intersection regular hexagon. Luas/perimeter hex, area/perimeter union?

65. Bintang dua triangle sama sisi circumscribed radius 10, intersection regular hexagon. Luas/perimeter hex, area/perimeter union?

66. Bintang dua triangle sama sisi circumscribed radius 12, intersection regular hexagon. Luas/perimeter hex, area/perimeter union?

67. Similar triangles: pair corresponding 3→9. Side lain 7→berapa?

68. Similar triangles: pair corresponding 4→6. Side lain 9→berapa?

69. Similar triangles: pair corresponding 5→8. Side lain 12→berapa?

70. Similar triangles: pair corresponding 9→4. Side lain 15→berapa?

71. Similar triangles: pair corresponding 12→8. Side lain 18→berapa?

72. Similar triangles: pair corresponding 7→5. Side lain 4→berapa?

73. Triangles sides 3,5,7. Similar dengan sisi terpanjang 14. Sides baru?

74. Triangles sides 5,7,8. Similar dengan sisi terpanjang 12. Sides baru?

75. Triangles sides 4,6,9. Similar dengan sisi terpanjang 18. Sides baru?

76. Triangles sides 6,8,10. Similar dengan sisi terpanjang 15. Sides baru?

77. Triangles sides 2,3,4. Similar dengan sisi terpanjang 11. Sides baru?

78. PQ∥BC, P pada AB, Q pada AC. AP=4,PB=6,QC=9. Cari AQ.

79. PQ∥BC, P pada AB, Q pada AC. AP=5,PB=3,QC=6. Cari AQ.

80. PQ∥BC, P pada AB, Q pada AC. AP=7,PB=4,QC=8. Cari AQ.

81. PQ∥BC, P pada AB, Q pada AC. AP=6,PB=5,QC=10. Cari AQ.

82. PQ∥BC, P pada AB, Q pada AC. AP=2,PB=9,QC=12. Cari AQ.

83. PQ∥BC, AP=4,PB=6,PQ=7. BC?

84. PQ∥BC, AP=7,PB=3,PQ=5. BC?

85. PQ∥BC, AP=3,PB=9,PQ=6. BC?

86. PQ∥BC, AP=5,PB=4,PQ=8. BC?

87. Tiga garis parallel; jarak antar lines pada K adalah 4,6, pada K' adalah 9,x. Temukan x.

88. Tiga garis parallel; jarak antar lines pada K adalah 2,5, pada K' adalah 8,x. Temukan x.

89. Tiga garis parallel; jarak antar lines pada K adalah 7,3, pada K' adalah 14,x. Temukan x.

90. Tiga garis parallel; jarak antar lines pada K adalah 8,5, pada K' adalah 12,x. Temukan x.

91. Trapezoid bases 12,8, height 10; diagonal meet O. Jarak dari dua bases?

92. Trapezoid bases 18,6, height 8; diagonal meet O. Jarak dari dua bases?

93. Trapezoid bases 15,9, height 12; diagonal meet O. Jarak dari dua bases?

94. Trapezoid bases 20,10, height 15; diagonal meet O. Jarak dari dua bases?

95. Right triangle dengan hypotenuse segments p=4,q=9 setelah altitude. Hypotenuse, height, dua legs?

96. Right triangle dengan hypotenuse segments p=5,q=20 setelah altitude. Hypotenuse, height, dua legs?

97. Right triangle dengan hypotenuse segments p=3,q=12 setelah altitude. Hypotenuse, height, dua legs?

98. Right triangle dengan hypotenuse segments p=9,q=16 setelah altitude. Hypotenuse, height, dua legs?

99. Right triangle dengan hypotenuse segments p=2,q=8 setelah altitude. Hypotenuse, height, dua legs?

100. Rumus perimeter circle dari inscribed polygon? Tunjukkan A_n=1/2 P_n h_n dan langkah limit.

101. Apa status convergence regular polygon perimeter menuju circumference?

102. Untuk r=2, n=4,6,8. Hitung A/P masing-masing dan bandingkan.

103. Bagi lingkaran menjadi n=4,5,6,8,9 sectors; sudut pusat?

104. Ukur diameter pan 20.2cm, circumference 63.4cm. Estimasi π?

105. Derive area disk dari perimeter saja.

106. Roof half-cylinder radius2, length8, dinding tinggi3, width4. Area curved roof dan total tanpa floor?

107. Tambahkan pita 2m pada band di great circle ideal. Jarak baru ke bumi berapa?

108. Regular octagon radius r, buktikan chord r√(2−√2).

109. Konstruksi ruas $(\sqrt5-1)/2$ eksak.

110. Externally tangent two circles: buktikan tangent length 2√(Rr).

111. Circle radius9: perimeter inscribed hexagon, side inscribed square, perimeter circumscribed square.

112. Rectangle8×15 inscribed circle. Area disk?

113. Circle A internally tangent B, B lies inside A and passes through center A. Area A=64. Area B?

114. Siklik PQRS radius12, angle PQR=135°. Panjang arc PQR?

115. Buktikan SSS similarity converse.

116. Buktikan AA similarity.

117. Buktikan similar triangles dengan satu side corresponding equal ⇒ congruent.

118. Jika ΔABC similar ΔDEF dengan faktor2 dari ABC ke DEF. Rasio areas dan perimeters?

119. Similar rectangles ratio area9:16. Ratio perimeter?

120. Similar rectangles panjang 18 dan12. Width and perimeter ratio?

121. Cukup kondisi rectangle similar?

122. P,Q midpoints AB,AC. Prove PQ parallel dan half BC.

123. P,Q one-third dari A ke B,C. PQ=8. BC?

124. Bila AP=6,PB=4,PQ=5, BC apakah 5·4/6?

125. ΔABC dan ΔADE, D on AB, E on AC, angle ADE=angle ACB. Which mapping?

126. Buktikan intercept theorem untuk 3 parallel dan 2 transversal.

127. Stick1.2m shadow2.4m, tower shadow15m. Height?

128. Mirror jarak ke pohon15m, observer eye1.8m dan distance3m. Height?

129. Survey dengan dua sisi CA,CB disalin pada 1/4 panjang dan vertical angle. Jika distance salinan 7m, original distance?

130. Buktikan corresponding heights scale r.

131. Buktikan three right triangles altitude ke hypotenuse semuanya similar.

132. Buktikan h²=pq dan u²=cp dari similar.

133. Buktikan Pythagoras dari dua projection formulas.

134. Dome diameter10, wall 3 dari tepi. Height?

135. Buktikan midpoint triangle similar ke original.

136. Buktikan midpoint quadrilateral membentuk parallelogram.

137. Buktikan trapezoid midsegment b=(b1+b2)/2 dan area bh.

138. Trapezoid diagonal intersection, altitude ratios ke bases?

139. Apakah area two parts trapezoid yang dipisahkan midsegment selalu sama?

## 8. Evaluasi mandiri

1. Disk radius3. Area dan circumference?

2. Disk radius7. Area dan circumference?

3. Disk radius12. Area dan circumference?

4. Arc radius6, angle90°. Length?

5. Arc radius8, angle135°. Length?

6. Arc radius10, angle180°. Length?

7. Corresponding side 4→6, side8→berapa?

8. Corresponding side 6→12, side9→berapa?

9. Corresponding side 2→5, side7→berapa?

10. Right triangle projection p=4,q=16. Height and legs?

11. Right triangle projection p=3,q=27. Height and legs?

12. Jelaskan mengapa π area konstanta juga circumf ratio.

13. Wheel radius0.5m, speed 18km/h, no-slip. Revolutions/hour?

14. Empat cans radius5, strip panjang?

15. Circle tangent external R=25,r=4, external common tangent bridge?

16. Trapesium bases18,6 tinggi12; diagonal cross distance long base?

17. Buktikan AA similarity via dilation and ASA.

18. Jika sides proportional r=3, area ratio?

19. AP=3,PB=5,QC=10, PQ∥BC. AQ?

20. Buktikan formula AP/PB=AQ/QC tidak sama dengan AP/PB=PQ/BC.

21. Buktikan midpoint connection triangle half side dan parallel.

22. Buktikan Pythagoras via projections.

23. Apa status rumus torus pada bab ini?

24. Tulis relation circumference to area and radius.

25. Apakah satu same side dari triangles similar cukup untuk congruent?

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

62. Hex $A=8\sqrt3,P=8\sqrt3$; union $A=16\sqrt3,P=16\sqrt3$.

63. Hex $A=50\sqrt3,P=20\sqrt3$; union $A=100\sqrt3,P=40\sqrt3$.

64. Hex $A=128\sqrt3,P=32\sqrt3$; union $A=256\sqrt3,P=64\sqrt3$.

65. Hex $A=200\sqrt3,P=40\sqrt3$; union $A=400\sqrt3,P=80\sqrt3$.

66. Hex $A=288\sqrt3,P=48\sqrt3$; union $A=576\sqrt3,P=96\sqrt3$.

67. $r=3$, side $21$.

68. $r=\frac{3}{2}$, side $\frac{27}{2}$.

69. $r=\frac{8}{5}$, side $\frac{96}{5}$.

70. $r=\frac{4}{9}$, side $\frac{20}{3}$.

71. $r=\frac{2}{3}$, side $12$.

72. $r=\frac{5}{7}$, side $\frac{20}{7}$.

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

100. n triangle centres area b_n h_n/2, P_n=n b_n. Dengan A_n→πr²,h_n→r,P_n→C, ambil limit lalu bagi r>0 →C=2πr.

101. Asumsi/argumen geometris limit yang perlu fondasi formal; inner/outer polygon mengapit, length supremum dibahas sebelumnya. Jangan menyamakan polygon finite dengan circumference.

102. 4-gon A8,P8√2; 6-gon A6√3,P12; 8-gon A8√2,P16√(2−√2); target4π dan4π.

103. 90°,72°,60°,45°,40°. Ukur b,h dan pakai A=n b h/2,P=n b; semakin halus mendekati circle.

104. 63.4/20.2≈3.1386. Angka model hipotetis; alat ukur tidak membuktikan eksak.

105. r=C/(2π), substitusi A=πr²=C²/(4π).

106. Roof=πrh=16π. End gables4π, walls 2(8)(3)+2(4)(3)=72. Total72+20π.

107. Δ/(2π)=1/π m≈31.8cm, independent radius.

108. Coordinate adjacent vertices (r,0),(r/√2,r/√2). Squared distance=r²(2−√2).

109. Triangle right legs1,2 gives hypotenuse√5, subtract unit1, bisect remainder. Nilai sisi decagon disediakan sumber, belum proof.

110. Center distance R+r, component perp tangent |R−r|; Pythagoras tangent squared=(R+r)²−(R−r)²=4Rr.

111. 54, 9√2,72.

112. Diagonal17 diameter, radius17/2, area289π/4.

113. r_B=R/2, area B16.

114. Arc yang intercepted tanpa Q=270°, arc PQR=90°, length6π.

115. Scale original by constant side-ratio r, sides become equal with target, SSS.

116. Ketiga corresponding angles equal, choose r for corresponding side, scale, ASA.

117. Faktor r=1, scale identity, congruent.

118. Area DEF:ABC=4, perimeter=2.

119. 3:4.

120. 3:2 untuk keduanya.

121. Rasio sisi adjacent sama, setelah urutan aligned; scaling membuat masing-masing lengths sama.

122. Dilation center A r=1/2 memetakan BC ke PQ; segment image parallel and half-length.

123. 24 oleh dilation faktor3.

124. Tidak. AP/AB=6/10=PQ/BC, BC=25/3, AP/PB hanya sesuai dengan AQ/QC.

125. A↔A,D↔C,E↔B (AA). Bukan otomatis DE∥BC.

126. Garis parallel K melalui titik K'∩L1; interval equal oleh parallelogram, lalu AP/PB=AQ/QC.

127. 1.2·15/2.4=7.5m.

128. 9m, right triangles similar dengan equal incidence/reflection.

129. 28m oleh SAS similarity.

130. Dilation sends perpendicular line ke perpendicular dan distance factor r; atau dua small right triangles AAA pada corresponding sides.

131. Shared acute angle di B/C dan all right, AA; transitivity.

132. Corresponding ratio p/h=h/q dan u/c=p/u (urutan sesuai).

133. u²=cp, v²=cq, jumlah c(p+q)=c².

134. √(3·7)=√21.

135. Three midsegments masing-masing half corresponding sides; SSS similarity.

136. Opposite midsegments sejajar diagonal sama dan equal separuh; ulang diagonal lain.

137. Diagonal midpoint membagi midsegment menjadi dua triangle midsegments; parallel yang melalui satu titik berimpit. Jumlah setengah masing-masing base. Area=average bases×height.

138. Triangle kedua sisi similar (vertical and alternate angles); altitude ratios same as bases.

139. Tidak: tinggi sama, tetapi rata-rata base tiap bagian umumnya berbeda jika bases original unequal.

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

12. Limit inscribed polygons A_n=1/2P_n h_n →πr²=Cr/2, sehingga C/d=π.

13. 18000/π.

14. 40+10π.

15. 2√100=20.

16. 12*18/24=9.

17. Scale one triangle so corresponding side equal, two angle equal because scale preserves, ASA congruent.

18. 9:1 jika triangle scaled dari original.

19. AQ/QC=AP/PB=3/5 ⇒ AQ6.

20. Dari x/(x+y)=u/(u+v), cross multiply xv=yu; PQ/BC tetap x/(x+y), bukan x/y.

21. Dilation center vertex r=1/2 maps opposite side.

22. u²=cp,v²=cq, sum c(p+q)=c².

23. Preview Pappus yang membutuhkan derivasi lanjut; bukan proof dari sekadar keliling dikali area tanpa syarat.

24. A=C²/(4π), r=C/(2π).

25. Ya jika corresponding, scale r=1.

## 11. Gerbang penguasaan

Target 20/25 evaluasi, benar semua soal prasyarat/ratio whole vs part/parameter limit dan pilihan model. Kredit R8 §§8.4–8.5, seluruh latihan tambahan lingkaran, R1 §7.2. R8 Bab 8 dan R1 Bab 7 lengkap. Selanjutnya volume dan luas permukaan ruang, termasuk bukti volume ball yang sebelumnya hanya dipakai sebagai hipotesis.
