# Bab 7.1 C dan 8.1 — Teorema lingkaran dan poligon

**Sumber:** R8 Bab 5 §3 hlm. 148–161; Bab 6 §§1–3 hlm. 162–176. Bagian ini memadukan sudut dari lingkaran dan konstruksi poligon beraturan. Bukti keliling dan luas lingkaran sendiri menunggu teori dilatasi (R8 Bab 8).

## 1. Istilah baru dan hubungan sudut

| Istilah | Asal | Definisi/status |
|---|---|---|
| Sudut pusat | Latin *centrum*, pusat. | Vertex terletak pada pusat lingkaran; dua ray menuju titik pada keliling. |
| Sudut keliling (*inscribed*) | Latin *inscribere*, menulis di dalam. | Vertex dan dua ujung ruas sinarnya terletak pada lingkaran, berbeda satu sama lain. |
| Busur (*arc*) | Latin *arcus*, bentuk lengkung. | Bagian lingkaran dibatasi dua titik, ada dua pilihan. |
| Diameter | Yunani *dia*, melintasi, *metron*, ukuran. | Chord melalui pusat, panjang 2r. |
| Tangen | Latin *tangere*, menyentuh. | Untuk lingkaran pada P: garis melalui P perpendicular radius OP; sifat potong tunggal dibuktikan. |
| Sekan | Latin *secare*, memotong. | Garis yang memotong lingkaran di dua titik berbeda. |
| Konsentris | Latin *con*, bersama, *centrum*. | Lingkaran dengan pusat sama. |
| Siklik | Yunani *kyklos*, lingkaran. | Poligon yang semua vertex-nya terletak pada lingkaran yang sama. |
| Poligon | Yunani *polys*, banyak, *gōnia*, sudut. | Rantai tertutup ruas yang sederhana dan membatasi satu daerah. |
| Cembung/konveks | Latin *convexus*, melengkung ke luar. | Setiap ruas antara dua titik daerah tertutup tetap berada dalam daerah; R8 menggunakan titik-titik batas. |
| Cekung/konkaf | Latin *concavus*, berongga. | Poligon tidak cembung. |
| Beraturan | Inggris *regular*, Latin *regula*, aturan. | Semua sisi sama panjang dan semua sudut interior sama besar. |
| Apotema | *Apothem*, dari Yunani *apotithenai*, meletakkan. | Jarak perpendicular dari pusat poligon beraturan ke salah satu sisi. |

Ambil tiga titik P,Q,M berbeda pada lingkaran pusat O. Busur PQ memiliki dua kandidat; sudut keliling PMQ mencegat busur PQ yang **tidak memuat M**. Ukuran busur dalam derajat adalah ukuran sudut pusat yang menyapu busur tersebut, termasuk busur mayor yang >180. Ukuran derajat busur bukan panjang busur dalam meter. Satu putaran penuh 360°. Misal busur 250° dan 110° adalah dua busur pelengkap antara endpoints yang sama. Vertex M menentukan yang mana dicegat. 
     
Eksperimen: gambar tiga lingkaran dan pilih M sehingga garis MO membagi, berada di sisi luar, atau tepat menjadi satu kaki sudut keliling. Ukur sudut keliling dan busur pusat penghubung. Hasil mendekati faktor setengah dalam ketiga kasus; ini dugaan yang akan dibuktikan, bukan syarat memakai busur derajat dalam semua soal.

## 2. Teorema sudut keliling (R8 5-4)

![Sudut pusat dan sudut keliling dengan tiga posisi diameter](assets/inscribed-angle.svg)

**Teorema.** $m(\angle PMQ)=\frac12 m(\widehat{PQ}_{\not\ni M})$.
     
Bukti: gambar diameter MR melalui pusat. Ada tiga konfigurasi.
     
1. Salah satu ray melewati O, misal Q=R. Segitiga MOP sama kaki (OM=OP=r), sehingga sudut ∠MPO sama dengan ∠PMO=α. Jumlah sudut segitiga memberi ∠MOP=180−2α; ray OM dan OQ berlawanan, sehingga ∠POQ=180−∠MOP=2α. Busur PQ yang tidak memuat M tepat busur ini. Kasus ray P melewati O simetris.
2. P dan Q berada pada sisi berbeda garis MR. Ray MR berada di dalam sudut PMQ, sehingga sudut keliling adalah jumlah dua sudut PMR dan RMQ. Busur yang tidak memuat M juga terdiri dari dua bagian PR dan RQ melalui R. Dari kasus pertama masing-masing sudut setengah busurnya; penjumlahan membuktikan hasil untuk busur gabungan, termasuk yang melebihi 180°. Tidak otomatis mengambil sudut pusat minor.
3. P,Q di sisi sama garis MR. Salah satu sudut terhadap ray MR lebih besar, katakan ∠RMQ≥∠RMP; selisihnya ∠PMQ. Busur RQ yang tidak memuat M mencakup RP yang tidak memuat M (pilih orientasi mengikuti urutan endpoint). Maka ukuran busur PQ adalah selisih keduanya. Dari kasus pertama, selisih dua sudut setengah selisih dua busur, sehingga hasil.
   
P,Q,M berbeda; jika M=P atau M=Q, sudut tidak terdefinisi seperti di atas. Kasus P=Q dikeluarkan, tidak dianggap sudut pusat penuh/0 tanpa konvensi tambahan.

Misal busur PQ yang tidak memuat M 96°, sudut PMQ 48°. Jika M berpindah ke busur lawannya, sudut baru mencegat busur 264° sehingga 132°, bukan 48°. Akibat (R8 menyebut contoh Apollonius): seluruh vertex M pada busur yang sama di antara P,Q memberikan sudut keliling yang sama, karena semuanya mencegat busur lawan yang sama.

Jika PQ diameter, busur dicegat setengah lingkaran 180°, sudut keliling 90° (Teorema 5-5). Ini membuktikan segitiga dalam setengah lingkaran selalu kanan tanpa mengukur.

Segiempat siklik sederhana ABCD dalam urutan mengelilingi lingkaran: sudut A mencegat busur BCD, sudut C mencegat busur DAB, kedua busur bersama penuh 360. Maka A+C=180°. Demikian pula B+D=180°. Jumlah semua 360 seperti segiempat umum; sisi mungkin tidak sama dan sudut mungkin tidak siku. Jangan mengasumsikan segiempat sembarang siklik.

### 2.1 Dua chord berpotongan di dalam

P,Q,R,S empat titik berbeda mengelilingi lingkaran dengan chord PQ dan RS benar-benar berpotongan di X. Sudut $\angle RXP$ menjadi sudut luar segitiga PXS pada X, karena XR dan XS sinar berlawanan. Maka $\angle RXP=\angle XPS+\angle PSX$. Karena XP mengarah ke Q dan XS mengarah ke R dari S, $\angle XPS=\angle QPS$, $\angle PSX=\angle PSR$. Kedua sudut keliling masing-masing setengah busur QS dan PR yang sesuai. Jadi

```math
m(\angle RXP)=\frac12(m(\widehat{RP})+m(\widehat{QS})).
```

Busur tersebut tidak memuat vertex masing-masing, dan pasangan sudut bertolak belakang memotong pasangan busur yang sama. Pasangan sudut tetangga memakai dua busur sisa sehingga jumlahnya 180. Jika X adalah pusat pun formula berlaku dan menyesuaikan busur yang diperlukan. Contoh arcnya 84° dan 46°, sudut 65°.

### 2.2 Dua sekan dari satu titik luar

A di luar lingkaran. Ray pertama memotong di B (dekat), D (jauh), ray kedua di C (dekat), E (jauh). Tarik DC. Sudut luar segitiga ACD pada C adalah ∠DCE (karena CA dan CE berlawanan), sehingga ∠DAE=∠DCE−∠ADC. Di D, ray DA menuju B, jadi ∠ADC=∠BDC. Kedua sudut keliling menghadap DE (busur jauh yang tidak memuat C) dan BC (busur dekat yang tidak memuat D). Maka 

```math
m(\angle A)=\frac12(m(\widehat{DE})-m(\widehat{BC})).
```

Gunakan busur jauh dan dekat yang tepat dalam susunan sekan, bukan sembarang busur minor. Contoh 130° dan 36° memberi 47°. Jika kedua ray sama, sudut nol (degenerat); jika tangen, perlu limit atau argumen terpisah, tidak langsung memakai dua titik potong berbeda.

## 3. Chord dan tangen

Chord AB panjang $2\sqrt{r^2-d^2}$ bila jarak pusat ke garis chord d, $0\le d<r$. Mediatriks dari §7.1 membagi chord menjadi dua, dan segitiga kanan dengan hipotenusa r dan kaki d memberi separuh chord. Jika d=0 diameter panjang 2r; jika d=r satu titik tangen, bukan chord nonnol.

Jika d>r tidak ada perpotongan. Untuk dua lingkaran konsentris radius R>r, chord lingkaran luar yang tangen lingkaran dalam berjarak r dari pusat, panjang $2\sqrt{R^2-r^2}$. Misal R=13,r=5, panjang24.

Definisi tangen lingkaran di T: garis melalui T dan perpendicular OT. Untuk X≠T pada tangen, segitiga OTX kanan, $OX^2=OT^2+TX^2>r^2$, maka X di luar lingkaran. Jadi garis tangen memotong di T saja. Converse: jika garis melalui satu titik lingkaran saja, proyeksi pusat ke garis pada H; jika H≠T, OH<r, sehingga titik pada garis berjarak $\sqrt{r^2-OH^2}>0$ di kedua sisi H memberi dua potongan.

Jadi H=T dan tangen. Tidak memperluas definisi ini ke kurva sembarang: garis x=0 memotong parabola y=x² sekali tetapi bukan tangen di origin; garis y=0 tangen lokal kurva $y=x^2(x-1)$ di 0, sekaligus memotong di x=1; garis y=0 tangen pada dua titik kurva $y=x^2(x-1)^2$; garis itu sendiri tangen terhadap dirinya di semua titik dalam makna kalkulus.

Bukti turunan datang pada Kalkulus I; di sini contoh mengingatkan bahwa jumlah perpotongan bukan definisi umum tangen.

Dari titik M di luar lingkaran, tangen MT memberi kanan OTM, sehingga $MT^2=OM^2-r^2$ dan $MT=\sqrt{OM^2-r^2}$. Jika dari M ada dua tangen MT dan MU, karena OM,r sama, MT=MU. Misal OM=17,r=8, panjang tangennya15. Jika M pada lingkaran, satu tangen di M; jika M di interior, tak ada tangen yang melalui M.

Untuk segiempat cembung yang seluruh sisi menyinggung lingkaran di interior sisi, setiap vertex mengirim dua ruas tangen yang panjangnya sama. Namai panjang tangen dari empat vertex a,b,c,d. Sisi-sisinya a+b, b+c, c+d, d+a. Jadi jumlah sisi berhadapan masing-masing a+b+c+d. Ini perlu, bukan klaim converse otomatis untuk semua segiempat.

Segitiga dengan lingkar luar-tangen pada tiga garis sisi (*excircle*): R vertex luar, dua ray dari R menyangga lingkaran di P,T. Garis ketiga memotong dua ray di Q,S sebelum titik singgung P,T dan tangent di E antara Q,S. Karena QP=QE dan ST=SE, berlaku

```math
RQ+RS+QS=(RP-QP)+(RT-ST)+(QE+ES)=RP+RT=2RP.
```

Jadi bila RP=8 cm, keliling segitiga RQS=16 cm, walau tidak tahu panjang tiap sisi. Susunan titik wajib sebagaimana dinyatakan; jika garis ketiga bersinggungan di luar ruas QS, hubungan penjumlahan/selisih harus disesuaikan.

**Tangen dan sekan pusat.** M di luar, OM=d>r, sekan sepanjang garis MO memotong lingkaran di Q dekat dan R jauh. MQ=d−r, MR=d+r. Tangen MP memenuhi $MP^2=d^2-r^2=(d-r)(d+r)=MQ\cdot MR$. Ini membuktikan kasus garis sekan melalui pusat. Teorema kuasa titik umum untuk sekan tak melalui pusat bukan sesuatu yang telah dibuktikan di sini. 
     
Bentuk luas cakram dan keliling radius sembarang akan diturunkan melalui skala dan pendekatan pada bahasan dilatasi; tidak dicampurkan dengan ukuran busur dalam derajat.

## 4. Apa itu poligon?

Ambil titik-titik berbeda $P_1,\ldots,P_n$, n integer≥3, hubungkan berurutan sampai kembali ke P₁. Poligon sederhana adalah gabungan n ruas $P_1P_2,\ldots,P_nP_1$ yang hanya berpotongan pada endpoint bersebelahan dan menutup satu daerah.

Bentuk terbuka, lingkaran melengkung, rantai dengan cabang, bentuk "dasi kupu-kupu" bersilang sendiri, dua loops terpisah tidak memenuhi definisi ini. Tiga titik segaris tidak menutup daerah segitiga. Dalam R8, kita fokus poligon tanpa simpul datar yang tidak perlu untuk rumus sudut ketat; sebuah simpul tambahan kollinear pada sisi boleh dianggap satu subdivisi, bukan vertex sudut proper. *Vertex* berasal Latin *vertex*, puncak. 3-gon segitiga; 4-gon quadrilateral (Latin *quattuor*, empat dan *latus*, sisi); 5-gon pentagon (Yunani *pente*); 6-gon hexagon (*hex*); 8-gon octagon (*oktō*); 12-gon dodecagon (*dōdeka*). Untuk n besar, cukup gunakan n-gon.

![Cembung, cekung dan bukan poligon sederhana](assets/polygon-types.svg)

R8 mendefinisikan cembung dengan mengambil dua titik X,Y pada batas: seluruh ruas XY harus berada di daerah tertutup. Ini setara dengan definisi semua titik daerah untuk poligon sederhana: pada garis melalui sebarang dua titik interior/batas, titik terluar dari irisan pada garis ada di batas karena daerah tertutup dan terbatas; bila kondisi batas berlaku semua ruas di antara kedua titik terluar ada di daerah, termasuk dua titik awal.

Sebaliknya jelas. Pada poligon cekung, temukan dua titik batas di kedua sisi lekukan sehingga ruasnya keluar daerah. Jangan uji hanya beberapa pasangan kebetulan dan mengklaim cembung sudah dibuktikan. Contoh poligon (0,0),(4,0),(4,4),(2,1),(0,4) mempunyai ruas antara (4,4),(0,4) melintasi luar lekukan, sehingga cekung.

Rectangle cembung karena setiap komponen pada titik interpolasi tetap di dalam interval koordinat rectangle.

Untuk poligon strictly convex, setiap sudut interior kurang dari 180° (dan >0); bentuk cekung memiliki setidaknya satu refleks >180°. Pada konvensi cembung lemah, titik kollinear dapat menghasilkan sudut lurus180, tetapi rumus umum tetap jika titik itu dihitung sebagai vertex tambahan dan dekomposisi ditangani dengan segitiga degenerat. Di sini hapus titik kollinear agar bukti triangulasi sederhana, sesuai R8 yang memusatkan pada bentuk cembung. 
     
Eksperimen ukur sudut rectangle sembarang, pentagon, hexagon. Dengan busur derajat jumlahnya dekat 360,540,720; klaim untuk semua n hanya lewat bukti.

## 5. Jumlah sudut interior dan eksterior

![Triangulasi kipas dan poligon beraturan](assets/polygon-fan.svg)

Dalam poligon cembung nondegenerat, semua diagonal dari P₁ ke P₃,...,Pₙ₋₁ berada di dalam daerah. Membagi poligon menjadi $n-2$ segitiga $P_1P_iP_{i+1}$ untuk i=2..n−1 dengan interior tak bertumpang tindih. Karena tiap diagonal berada dalam daerah (cembung), urutan vertex di batas memisahkan semua sektor di P₁, dan gabungan segitiga menutup poligon. Setiap sudut polygon terurai menjadi jumlah sudut segitiga pada vertex yang sama; maka

```math
S_n=(n-2)180^\circ.
```

Khusus n=3:180; n=4:360; n=5:540; n=6:720; n=7:900; n=13:1980. Jumlah diagonal dari satu vertex n−3, jumlah *seluruh* diagonal n(n−3)/2 karena setiap vertex punya n−3 kandidat nonbertetangga, setiap diagonal dihitung dua kali.

Jika $S$ diberikan, $n=S/180+2$ harus integer≥3. Tidak setiap angka S sah. Bentuk cekung tidak selalu bisa dipotong kipas dari satu vertex; rumus jumlah sudut juga berlaku untuk poligon sederhana melalui triangulasi yang sah, pembuktian konstruksi umum tidak diperlukan di sini. Bentuk silang tidak termasuk.

Perhatikan dua jenis sudut luar:
- Sudut putar luar (antara perpanjangan sisi masuk dan sisi keluar) pada poligon cembung bernilai $180-\alpha$ untuk sudut interior α. Jumlah $n180-S_n=360^\circ$.
- Sektor luar besar di antara dua ray yang sama dengan interior, bernilai $360-\alpha$. R8 Latihan 13 hlm.175 memberi jumlah jenis ini: $n360-S_n=(n+2)180^\circ$. Ini bukan kontradiksi dengan 360: objeknya berbeda. Jangan pakai rumus sektor besar jika yang ditanya sudut putar kecil.
     
Contoh quadrilateral interior 90,90,90,90: sudut putar masing-masing90, jumlah360; sektor luar besar masing-masing270, jumlah1080.

## 6. Poligon beraturan

Beraturan iff semua sisi sama **dan** semua sudut sama. Rectangle 2×5 punya empat sudut sama tetapi sisi tidak semua sama; belah ketupat miring punya empat sisi sama tetapi sudut tidak semua sama; persegi memenuhi keduanya. Segitiga sama sisi memenuhi sifat sudut 60 dari Bab 7.1. Keliling poligon adalah jumlah panjang sisi; beraturan dengan panjang sisi s memiliki P=ns. 
     
Setiap sudut regular n-gon

```math
\alpha=(n-2)180/n=180-360/n,\qquad n=360/(180-\alpha).
```

Jika α=156°, n=360/24=15 sah. Jika α=154°, n=360/26=180/13 bukan integer, mustahil untuk poligon beraturan cembung. Jika α≥180 atau <60, n tak sah. Jika S=1440°, n=10; S=1800° n=12.
     
Perimeter dan area tidak sama: regular pentagon sisi4 keliling20, area tidak otomatis 80. Segitiga dan hexagon formula area tersedia dari dekomposisi.

### 6.1 Titik pada lingkaran dengan radius berjarak sudut sama

Pilih lingkaran radius R>0, titik P₁, kemudian n vertex berurutan dengan selisih sudut pusat θ=360/n. Untuk n≥3, θ≤120<180. Setiap segitiga pusat O,P_i,P_{i+1} sama kaki karena dua radius sama. Sudut alasnya $(180-\theta)/2=90-180/n$, maka sudut interior poligon adalah dua sudut alas, $180-360/n$.

Untuk menyamakan chord P_iP_{i+1} dan chord berikutnya, kita tidak mengasumsikan lingkaran beraturan: kedua segitiga radius sama r dan sudut puncak θ sama. Letakkan satu segitiga di puncak dan sejajarkan sinar pertama; sinar kedua pada sisi ditentukan unik oleh θ, endpoint pada masing-masing sinar ditentukan oleh jarak r.

Jadi bangun bersesuaian sama melalui rotasi, chord sama. Secara sintetik, refleksikan terhadap garis yang membagi sudut pusat di antara kedua chord: dua radius sejajar simetri terhadap ray OP_{i+1}; titik pada radius yang sama panjang dipertukarkan oleh refleksi garis (yang dibuktikan preserving distance pada pembahasan refleksi/6.2).

Maka jarak ke P_{i+1} sama. Untuk n=3, sudut pusat minor antara P_i dan P_{i+2} justru 120, dan bisektor interior minor tidak melewati P_{i+1}; gunakan sinar lawan dari bisektor atau garis sumbu secara utuh. Hindari asumsi palsu bahwa 2θ selalu ≤180. Konstruksi menghasilkan poligon regular.

Dengan jangka: untuk hexagon, ambil radius R sebagai bukaan jangka. Dari P₁ pada lingkaran, tanda P₂ pada perpotongan busur dari P₁ dengan lingkaran; segitiga O P₁ P₂ sama sisi, sudut pusat60. Ulang dalam arah yang sama dan selalu pilih intersection baru, kembali ke P₁ setelah enam langkah.

Konstruksi square: dua diameter perpendicular, empat ujung memberi selisih90; octagon dengan membagi masing-masing sudut pusat90 menjadi dua45. Untuk pentagon, dapat menggunakan protractor 72° sebagai konstruksi aproksimasi; konstruksi jangka/penggaris eksak lebih sulit.

Tidak setiap n-gon dapat dikonstruksi eksak hanya dengan jangka/penggaris; pembuktian syaratnya memerlukan aljabar lanjut, bukan dari ketidaktelitian alat.
     
Bila protractor diizinkan, bagi 360 dengan n, radius sepanjang sudut yang berulang, sambungkan titik berurutan. Akurasi sudut berkurang bila pengukuran berantai; lebih baik baca sudut total iθ terhadap satu baseline setiap kali.

Projek desain: regular 5-gon sebagai rangka, tarik satu pentagon kecil sepusat, hubungkan vertex luar dan tegaskan bidang segitiga antar radius. Bentuk bintang dekoratif boleh bersilangan, namun jangan menyebut seluruh outline bintang self-intersect sebagai poligon sederhana tanpa definisi baru. Coba alternatif n=6 atau n=8 dengan desain orisinal.

### 6.2 Hexagon, apotema, dan perimeter tetap

Regular hexagon tersusun dari enam segitiga sama sisi masing-masing sisi s=R. Luas $6(s^2\sqrt3/4)=3s^2\sqrt3/2$. Apotema a adalah tinggi segitiga kecil, sehingga $A=6(sa/2)=3sa$. Pada regular n-gon yang mempunyai pusat dengan tinggi ke setiap sisi a, dekomposisi serupa memberi $A=nsa/2=Pa/2$.

Misal hexagon keliling36, s=6, luas $54\sqrt3$; bila a diberikan 5 dan sisi 4 (data mungkin tidak konsisten untuk hexagon reguler), secara formal 3sa=60 tetapi nilai a harus sesuai $a=s\sqrt3/2$ supaya bangun itu benar ada.

Lembar rectangle W×L dengan empat persegi pojok dipotong sisi x, $0<x<\min(W,L)/2$. Di tiap pojok, dua sisi sepanjang x yang hilang digantikan dua sisi baru sepanjang x, sehingga keliling tetap $2(W+L)$. Area berkurang $4x^2$, jadi $WL-4x^2$. Hasilnya bukan poligon cembung lagi, tetapi tetap sederhana dalam interval tersebut. Bila x mencapai setengah sisi pendek, bagian penghubung bisa lenyap; formula perimeter perlu tinjau kasus degenerat.

## 7. Latihan

Nyatakan busur yang dicegat, tipe sudut luar, dan kondisi bangun.
1. Busur dicegat sudut keliling 34°. Sudut keliling? Jika vertex berpindah ke busur lain?

2. Busur dicegat sudut keliling 57°. Sudut keliling? Jika vertex berpindah ke busur lain?

3. Busur dicegat sudut keliling 82°. Sudut keliling? Jika vertex berpindah ke busur lain?

4. Busur dicegat sudut keliling 96°. Sudut keliling? Jika vertex berpindah ke busur lain?

5. Busur dicegat sudut keliling 125°. Sudut keliling? Jika vertex berpindah ke busur lain?

6. Busur dicegat sudut keliling 148°. Sudut keliling? Jika vertex berpindah ke busur lain?

7. Busur dicegat sudut keliling 180°. Sudut keliling? Jika vertex berpindah ke busur lain?

8. Busur dicegat sudut keliling 210°. Sudut keliling? Jika vertex berpindah ke busur lain?

9. Busur dicegat sudut keliling 260°. Sudut keliling? Jika vertex berpindah ke busur lain?

10. Busur dicegat sudut keliling 314°. Sudut keliling? Jika vertex berpindah ke busur lain?

11. Sudut keliling 18°. Ukuran busur yang dicegat?

12. Sudut keliling 37°. Ukuran busur yang dicegat?

13. Sudut keliling 64°. Ukuran busur yang dicegat?

14. Sudut keliling 75°. Ukuran busur yang dicegat?

15. Sudut keliling 96°. Ukuran busur yang dicegat?

16. Sudut keliling 118°. Ukuran busur yang dicegat?

17. Sudut keliling 139°. Ukuran busur yang dicegat?

18. Dua chord berpotongan di interior, busur yang dicegat sudut/baliknya 45°,75°. Cari sudut.

19. Dua chord berpotongan di interior, busur yang dicegat sudut/baliknya 82°,46°. Cari sudut.

20. Dua chord berpotongan di interior, busur yang dicegat sudut/baliknya 100°,150°. Cari sudut.

21. Dua chord berpotongan di interior, busur yang dicegat sudut/baliknya 32°,98°. Cari sudut.

22. Dua chord berpotongan di interior, busur yang dicegat sudut/baliknya 68°,120°. Cari sudut.

23. Dua chord berpotongan di interior, busur yang dicegat sudut/baliknya 14°,124°. Cari sudut.

24. Dua sekan dari satu vertex luar, busur jauh 130°, dekat 30°. Sudut luar?

25. Dua sekan dari satu vertex luar, busur jauh 142°, dekat 78°. Sudut luar?

26. Dua sekan dari satu vertex luar, busur jauh 180°, dekat 40°. Sudut luar?

27. Dua sekan dari satu vertex luar, busur jauh 114°, dekat 62°. Sudut luar?

28. Dua sekan dari satu vertex luar, busur jauh 94°, dekat 22°. Sudut luar?

29. Dua sekan dari satu vertex luar, busur jauh 205°, dekat 45°. Sudut luar?

30. Segiempat siklik sudut A=47°. Cari C.

31. Segiempat siklik sudut A=68°. Cari C.

32. Segiempat siklik sudut A=90°. Cari C.

33. Segiempat siklik sudut A=113°. Cari C.

34. Segiempat siklik sudut A=156°. Cari C.

35. Lingkaran radius 13, garis berjarak 5 dari pusat. Panjang chord jika ada?

36. Lingkaran radius 17, garis berjarak 8 dari pusat. Panjang chord jika ada?

37. Lingkaran radius 10, garis berjarak 6 dari pusat. Panjang chord jika ada?

38. Lingkaran radius 8, garis berjarak 3 dari pusat. Panjang chord jika ada?

39. Lingkaran radius 25, garis berjarak 7 dari pusat. Panjang chord jika ada?

40. Lingkaran radius 12, garis berjarak 4 dari pusat. Panjang chord jika ada?

41. Lingkaran radius 14, garis berjarak 0 dari pusat. Panjang chord jika ada?

42. Lingkaran radius 13, garis berjarak 12 dari pusat. Panjang chord jika ada?

43. Lingkaran radius 6, garis berjarak 6 dari pusat. Panjang chord jika ada?

44. Lingkaran radius 7, garis berjarak 8 dari pusat. Panjang chord jika ada?

45. Titik M jarak 13 dari pusat radius 5. Panjang tangen dari M jika ada?

46. Titik M jarak 17 dari pusat radius 8. Panjang tangen dari M jika ada?

47. Titik M jarak 15 dari pusat radius 9. Panjang tangen dari M jika ada?

48. Titik M jarak 26 dari pusat radius 10. Panjang tangen dari M jika ada?

49. Titik M jarak 9 dari pusat radius 4. Panjang tangen dari M jika ada?

50. Titik M jarak 12 dari pusat radius 7. Panjang tangen dari M jika ada?

51. Titik M jarak 5 dari pusat radius 5. Panjang tangen dari M jika ada?

52. Titik M jarak 4 dari pusat radius 7. Panjang tangen dari M jika ada?

53. Lingkaran konsentris radius luar 10, dalam 6. Chord luar tangent lingkar dalam?

54. Lingkaran konsentris radius luar 13, dalam 12. Chord luar tangent lingkar dalam?

55. Lingkaran konsentris radius luar 17, dalam 15. Chord luar tangent lingkar dalam?

56. Lingkaran konsentris radius luar 15, dalam 9. Chord luar tangent lingkar dalam?

57. Lingkaran konsentris radius luar 5, dalam 3. Chord luar tangent lingkar dalam?

58. Regular 3-gon: jumlah interior, masing-masing sudut, sudut putar luar?

59. Regular 4-gon: jumlah interior, masing-masing sudut, sudut putar luar?

60. Regular 5-gon: jumlah interior, masing-masing sudut, sudut putar luar?

61. Regular 6-gon: jumlah interior, masing-masing sudut, sudut putar luar?

62. Regular 7-gon: jumlah interior, masing-masing sudut, sudut putar luar?

63. Regular 8-gon: jumlah interior, masing-masing sudut, sudut putar luar?

64. Regular 10-gon: jumlah interior, masing-masing sudut, sudut putar luar?

65. Regular 11-gon: jumlah interior, masing-masing sudut, sudut putar luar?

66. Regular 12-gon: jumlah interior, masing-masing sudut, sudut putar luar?

67. Regular 13-gon: jumlah interior, masing-masing sudut, sudut putar luar?

68. Regular 14-gon: jumlah interior, masing-masing sudut, sudut putar luar?

69. Regular 20-gon: jumlah interior, masing-masing sudut, sudut putar luar?

70. Regular 25-gon: jumlah interior, masing-masing sudut, sudut putar luar?

71. Sudut interior regular polygon 120°. Tentukan n atau tunjukkan mustahil.

72. Sudut interior regular polygon 144°. Tentukan n atau tunjukkan mustahil.

73. Sudut interior regular polygon 150°. Tentukan n atau tunjukkan mustahil.

74. Sudut interior regular polygon 156°. Tentukan n atau tunjukkan mustahil.

75. Sudut interior regular polygon 162°. Tentukan n atau tunjukkan mustahil.

76. Sudut interior regular polygon 168°. Tentukan n atau tunjukkan mustahil.

77. Sudut interior regular polygon 154°. Tentukan n atau tunjukkan mustahil.

78. Sudut interior regular polygon 151°. Tentukan n atau tunjukkan mustahil.

79. Sudut interior regular polygon 130°. Tentukan n atau tunjukkan mustahil.

80. Sudut interior regular polygon 180°. Tentukan n atau tunjukkan mustahil.

81. Sudut interior regular polygon 54°. Tentukan n atau tunjukkan mustahil.

82. Sudut interior regular polygon 165°. Tentukan n atau tunjukkan mustahil.

83. Jumlah sudut interior cembung 540°. Berapa sisi?

84. Jumlah sudut interior cembung 720°. Berapa sisi?

85. Jumlah sudut interior cembung 900°. Berapa sisi?

86. Jumlah sudut interior cembung 1080°. Berapa sisi?

87. Jumlah sudut interior cembung 1440°. Berapa sisi?

88. Jumlah sudut interior cembung 2700°. Berapa sisi?

89. Jumlah sudut interior cembung 1800°. Berapa sisi?

90. Jumlah sudut interior cembung 1000°. Berapa sisi?

91. 5-gon cembung: jumlah sudut putar luar dan sektor luar mayor?

92. 7-gon cembung: jumlah sudut putar luar dan sektor luar mayor?

93. 8-gon cembung: jumlah sudut putar luar dan sektor luar mayor?

94. 10-gon cembung: jumlah sudut putar luar dan sektor luar mayor?

95. 13-gon cembung: jumlah sudut putar luar dan sektor luar mayor?

96. Regular hexagon sisi 2: keliling, area, apotema?

97. Regular hexagon sisi 4: keliling, area, apotema?

98. Regular hexagon sisi 5: keliling, area, apotema?

99. Regular hexagon sisi 6: keliling, area, apotema?

100. Regular hexagon sisi 8: keliling, area, apotema?

101. Regular hexagon sisi 12: keliling, area, apotema?

102. Rectangle 4×7, potong empat persegi sudut sisi 1. Luas dan keliling baru?

103. Rectangle 6×8, potong empat persegi sudut sisi 2. Luas dan keliling baru?

104. Rectangle 7×9, potong empat persegi sudut sisi 1.5. Luas dan keliling baru?

105. Rectangle 5×12, potong empat persegi sudut sisi 2. Luas dan keliling baru?

106. Regular 7-gon sisi 3. Keliling dan jumlah diagonal dari satu vertex?

107. Regular 9-gon sisi 2. Keliling dan jumlah diagonal dari satu vertex?

108. Regular 11-gon sisi 4. Keliling dan jumlah diagonal dari satu vertex?

109. Regular 13-gon sisi 5. Keliling dan jumlah diagonal dari satu vertex?

110. Regular 20-gon sisi 2. Keliling dan jumlah diagonal dari satu vertex?

111. Jelaskan beda ukuran busur 120° dan panjangnya.

112. Buktikan kasus satu ray sudut keliling melewati pusat.

113. Buktikan kasus ray di antara dua ray lainnya dan kasus di luar.

114. Dua titik M,N pada busur yang sama AB. Mengapa ∠AMB=∠ANB?

115. Jika AB diameter dan vertex P di circle bukan ujung, buktikan siku.

116. Lingkaran dibagi empat busur mengelilingi oleh X,Y,Z,W. Jumlah empat busur?

117. Buktikan sudut berhadapan segiempat siklik saling suplementer.

118. Buktikan rumus dua chord berpotongan di dalam.

119. Buktikan rumus sudut antara dua sekan luar.

120. Buktikan tangen lingkaran hanya potong di T.

121. Apakah garis menyentuh kurva tepat sekali selalu tangen?

122. Buktikan dua tangen dari M yang sama panjang.

123. Segiempat circumscribed: buktikan jumlah sisi berhadapan sama.

124. Segitiga excircle seperti §3: panjang tangent R ke lingkaran 11. Keliling?

125. Buktikan MP²=MQ·MR jika sekan melalui pusat.

126. Lingkaran radius6: chord melalui pusat, panjang? Chord berjarak6?

127. Sudut keliling 90° dan satu segitiga sama kaki di circle, diameter sebagai alas; cari sudut lain.

128. Klasifikasi rectangle, C-shape simple, boomerang bersilangan, lingkaran, rantai terbuka.

129. Buktikan rectangle memenuhi definisi convex dengan komponen.

130. Berikan titik yang membantah convex pada contoh (0,0),(4,0),(4,4),(2,1),(0,4).

131. Buktikan formula jumlah sudut dari fan triangulation.

132. Buktikan perbedaan jumlah exterior mayor dan turning angle.

133. Contoh equilateral polygon tidak regular, dan equiangular polygon tidak regular.

134. Sama kaki satu sisi 12, satu sisi 5. Perimeter unik?

135. Sisi segitiga n+2,2n−1,3n−5. Cari semua n real sehingga isosceles proper dan kemungkinan equilateral.

136. Regular triangle perimeter 30, square perimeter30. Luas kedua?

137. Buktikan regular polygon bisa dibentuk dengan central angles sama.

138. Buat regular hexagon dengan jangka.

139. Buat square dan octagon inscribed.

140. Gambar regular pentagon dengan protractor, langkah sudut?

141. Buktikan area hexagon 3sa dan 3s²√3/2.

142. Hexagon regular perimeter30. Area?

143. Buktikan perimeter sheet metal tetap ketika cut corners x.

144. Gambar regular polygon n=8, buat bintang dekoratif dengan pentahapan vertex. Apa beda outline dan polygon sederhana?

## 8. Evaluasi mandiri

1. Busur 72°, sudut keliling?

2. Busur 180°, sudut keliling?

3. Busur 252°, sudut keliling?

4. Chord berpotongan interior, busur 42,86. Sudut?

5. Chord berpotongan interior, busur 118,24. Sudut?

6. Sekan luar, busur jauh 136, dekat 64. Sudut?

7. Sekan luar, busur jauh 172, dekat 26. Sudut?

8. Chord radius 25, jarak 15 dari pusat. Panjang?

9. Chord radius 10, jarak 6 dari pusat. Panjang?

10. Regular 9-gon. Total sudut, satu interior?

11. Regular 16-gon. Total sudut, satu interior?

12. Regular 24-gon. Total sudut, satu interior?

13. Regular polygon α=168°. n?

14. Regular polygon α=152°. n?

15. Buktikan sudut keliling ketika diameter berada di dalam sudut.

16. Diameter endpoints P,Q, sudut keliling M?

17. Buktikan supplementary opposite siklik.

18. Segiempat bersinggung, sisi 8,11,13,x. Cari x bila urutan benar.

19. Tangen MP=8, sekan pusat MQ=4. MR?

20. Sektor luar mayor pada hexagon: total? Turning angle?

21. Tunjukkan contoh polygon equiangular tetapi tidak equilateral.

22. Buktikan formula n(n−3)/2.

23. Cut corners pada 6×8 dengan x=2. Area dan keliling?

24. Regular hexagon sisi 10, area?

25. Jelaskan mengapa garis sepintas yang berpotongan sekali tidak menjadi definisi tangent umum.

## 9. Pembahasan latihan

1. $34/2=17^\circ$; baru $(360-34)/2=163^\circ$.

2. $57/2=28.5^\circ$; baru $(360-57)/2=151.5^\circ$.

3. $82/2=41^\circ$; baru $(360-82)/2=139^\circ$.

4. $96/2=48^\circ$; baru $(360-96)/2=132^\circ$.

5. $125/2=62.5^\circ$; baru $(360-125)/2=117.5^\circ$.

6. $148/2=74^\circ$; baru $(360-148)/2=106^\circ$.

7. $180/2=90^\circ$; baru $(360-180)/2=90^\circ$.

8. $210/2=105^\circ$; baru $(360-210)/2=75^\circ$.

9. $260/2=130^\circ$; baru $(360-260)/2=50^\circ$.

10. $314/2=157^\circ$; baru $(360-314)/2=23^\circ$.

11. $2(18)=36^\circ$.

12. $2(37)=74^\circ$.

13. $2(64)=128^\circ$.

14. $2(75)=150^\circ$.

15. $2(96)=192^\circ$.

16. $2(118)=236^\circ$.

17. $2(139)=278^\circ$.

18. $(45+75)/2=60^\circ$.

19. $(82+46)/2=64^\circ$.

20. $(100+150)/2=125^\circ$.

21. $(32+98)/2=65^\circ$.

22. $(68+120)/2=94^\circ$.

23. $(14+124)/2=69^\circ$.

24. $(130-30)/2=50^\circ$.

25. $(142-78)/2=32^\circ$.

26. $(180-40)/2=70^\circ$.

27. $(114-62)/2=26^\circ$.

28. $(94-22)/2=36^\circ$.

29. $(205-45)/2=80^\circ$.

30. $180-47=133^\circ$.

31. $180-68=112^\circ$.

32. $180-90=90^\circ$.

33. $180-113=67^\circ$.

34. $180-156=24^\circ$.

35. $2\sqrt{144}=2(12)$.

36. $2\sqrt{225}=2(15)$.

37. $2\sqrt{64}=2(8)$.

38. $2\sqrt{55}=2(\sqrt{55})$.

39. $2\sqrt{576}=2(24)$.

40. $2\sqrt{128}=2(8\sqrt{2})$.

41. $2\sqrt{196}=2(14)$.

42. $2\sqrt{25}=2(5)$.

43. Tangent, satu titik bukan chord nonnol.

44. Tidak berpotongan.

45. $\sqrt{144}=12$.

46. $\sqrt{225}=15$.

47. $\sqrt{144}=12$.

48. $\sqrt{576}=24$.

49. $\sqrt{65}=\sqrt{65}$.

50. $\sqrt{95}=\sqrt{95}$.

51. Tangen di M, ruas panjang0.

52. Tidak ada (interior).

53. $2\sqrt{64}=2(8)$.

54. $2\sqrt{25}=2(5)$.

55. $2\sqrt{64}=2(8)$.

56. $2\sqrt{144}=2(12)$.

57. $2\sqrt{16}=2(4)$.

58. $180^\circ$, $60^\circ$, $120^\circ$.

59. $360^\circ$, $90^\circ$, $90^\circ$.

60. $540^\circ$, $108^\circ$, $72^\circ$.

61. $720^\circ$, $120^\circ$, $60^\circ$.

62. $900^\circ$, $\frac{900}{7}^\circ$, $\frac{360}{7}^\circ$.

63. $1080^\circ$, $135^\circ$, $45^\circ$.

64. $1440^\circ$, $144^\circ$, $36^\circ$.

65. $1620^\circ$, $\frac{1620}{11}^\circ$, $\frac{360}{11}^\circ$.

66. $1800^\circ$, $150^\circ$, $30^\circ$.

67. $1980^\circ$, $\frac{1980}{13}^\circ$, $\frac{360}{13}^\circ$.

68. $2160^\circ$, $\frac{1080}{7}^\circ$, $\frac{180}{7}^\circ$.

69. $3240^\circ$, $162^\circ$, $18^\circ$.

70. $4140^\circ$, $\frac{828}{5}^\circ$, $\frac{72}{5}^\circ$.

71. $n=360/60=6$.

72. $n=360/36=10$.

73. $n=360/30=12$.

74. $n=360/24=15$.

75. $n=360/18=20$.

76. $n=360/12=30$.

77. $n=360/26=\frac{180}{13}$ bukan integer ≥3. Tidak sah.

78. $n=360/29=\frac{360}{29}$ bukan integer ≥3. Tidak sah.

79. $n=360/50=\frac{36}{5}$ bukan integer ≥3. Tidak sah.

80. Penyebut tidak positif, mustahil.

81. $n=360/126=\frac{20}{7}$ bukan integer ≥3. Tidak sah.

82. $n=360/15=24$.

83. $n=540/180+2=5$.

84. $n=720/180+2=6$.

85. $n=900/180+2=7$.

86. $n=1080/180+2=8$.

87. $n=1440/180+2=10$.

88. $n=2700/180+2=17$.

89. $n=1800/180+2=12$.

90. Tidak mungkin, n=S/180+2 bukan integer.

91. $360^\circ$, $(n+2)180=1260^\circ$.

92. $360^\circ$, $(n+2)180=1620^\circ$.

93. $360^\circ$, $(n+2)180=1800^\circ$.

94. $360^\circ$, $(n+2)180=2160^\circ$.

95. $360^\circ$, $(n+2)180=2700^\circ$.

96. $P=12$, $A=6\sqrt3$, $a=1\sqrt3$.

97. $P=24$, $A=24\sqrt3$, $a=2\sqrt3$.

98. $P=30$, $A=\frac{75}{2}\sqrt3$, $a=\frac{5}{2}\sqrt3$.

99. $P=36$, $A=54\sqrt3$, $a=3\sqrt3$.

100. $P=48$, $A=96\sqrt3$, $a=4\sqrt3$.

101. $P=72$, $A=216\sqrt3$, $a=6\sqrt3$.

102. $A=28-4(1)^2=24$; keliling tetap 22.

103. $A=48-4(2)^2=32$; keliling tetap 28.

104. $A=63-4(1.5)^2=54$; keliling tetap 32.

105. $A=60-4(2)^2=44$; keliling tetap 34.

106. $P=21$, $n-3=4$. Seluruh diagonal 14.

107. $P=18$, $n-3=6$. Seluruh diagonal 27.

108. $P=44$, $n-3=8$. Seluruh diagonal 44.

109. $P=65$, $n-3=10$. Seluruh diagonal 65.

110. $P=40$, $n-3=17$. Seluruh diagonal 170.

111. 120° ukuran sudut pusat yang menyapu busur. Panjang tergantung radius, satuannya panjang.

112. MOP sama kaki dengan dua sudut α, pusat ∠MOP=180−2α; sudut pusat suplementer yang menghadap busur =2α.

113. Tarik diameter dari vertex, gunakan kasus diameter untuk tiap bagian; pada interior tambah dua sudut/busur, pada exterior kurangi.

114. Keduanya mencegat busur lain AB yang sama, jadi setengah ukuran sama.

115. Busur yang dicegat berukuran180, sudut keliling90.

116. 360°, satu putaran penuh.

117. Busur lawan yang dicegat dua sudut bersama seluruh lingkaran, setengah jumlah=180.

118. Tentukan segitiga dari X dan dua endpoint yang sesuai, sudut RXP adalah sudut luar. Dua sudut jauh sudut keliling terhadap RP dan QS; tambah setengah.

119. Pada segitiga ACD, exterior di C=angle A + angle ADC. Keduanya sudut keliling terhadap busur jauh/near; kurangkan.

120. OX²=OT²+TX²>r² untuk X lain di garis.

121. Tidak: garis x=0 dan parabola y=x² hanya satu intersection tetapi bukan tangen di origin. Kalkulus membuktikan definisi lokal.

122. Pythagoras memberi keduanya akar OM²−r².

123. Parameter panjang tangen dari vertex a,b,c,d, sisi a+b,b+c,c+d,d+a, dua jumlah a+b+c+d.

124. 22, karena QP=QE, ST=SE dan RP=RT; substitusi jumlah perimeter.

125. OM=d, MQ=d−r, MR=d+r, Pythagoras MP²=d²−r².

126. 12; pada jarak6 hanya tangent point, bukan chord panjang positif.

127. 45°,45° karena sudut siku di vertex dan dua base angles sama.

128. Rectangle poligon cembung; C-shape simple cekung; tiga terakhir bukan poligon sederhana (persilangan, kurva, tidak tertutup).

129. Setiap titik interpolasi t∈[0,1] antara x,y yang dalam interval sumbu tetap dalam masing-masing interval.

130. X=(4,4),Y=(0,4), bagian ruas (2,4) di luar notch.

131. Diagonal P1 ke P3...P(n−1) membagi convex polygon menjadi n−2 triangle yang interiornya disjoint; semua sudut terbagi tanpa overlap.

132. Mayor=360−α; turning=180−α. Jumlahkan α=(n−2)180; hasil (n+2)180 dan 360.

133. Belah ketupat miring; rectangle non-square.

134. Sisi kembar tidak boleh 5 karena 5+5<12; jadi 12,12,5 dan perimeter29.

135. Samakan pasangan: n+2=2n−1→n=3 memberi 5,5,4 sah; n+2=3n−5→n=3.5 memberi 5.5,6,5.5 sah; 2n−1=3n−5→n=4 memberi 6,7,7 sah. Tidak ada satu n memenuhi semua pasangan.

136. Triangle sisi10 →25√3; square sisi7.5→56.25.

137. Setiap segitiga pusat isosceles, base angles 90−180/n, jadi interior dua kali. Dua chord bersesuaian sama melalui simetri atau kesamaan radius dan sudut pusat; ulangi semua.

138. Radius r sebagai bukaan; enam segitiga sama sisi pusat, 6×60° menutup satu putaran, pilih intersection baru arah konsisten.

139. Dua diameter perpendicular untuk square; bisek masing-masing sudut pusat90 untuk octagon.

140. 360/5=72°, tandai spokes 0,72,144,216,288; sambung urutan. Ini pendekatan alat, bukan bukti constructibility eksak.

141. Enam segitiga dengan alas s tinggi a memberi 3sa. Pada hexagon reguler a=s√3/2, substitusi.

142. s=5, A=75√3/2.

143. Masing-masing pojok dua sisi panjang x hilang, dua sisi baru x datang. Total perimeter tidak berubah; area turun 4x².

144. Hubungkan vertex terurut untuk octagon cembung; sambung vertex bergantian menghasilkan motif yang mungkin berpotongan; tidak otomatis batas polygon sederhana.

## 10. Pembahasan evaluasi

1. $36^\circ$.

2. $90^\circ$.

3. $126^\circ$.

4. $64^\circ$.

5. $71^\circ$.

6. $36^\circ$.

7. $73^\circ$.

8. $2(20)$.

9. $2(8)$.

10. $1260^\circ$ dan $140^\circ$.

11. $2520^\circ$ dan $\frac{315}{2}^\circ$.

12. $3960^\circ$ dan $165^\circ$.

13. 30.

14. Bukan bilangan bulat; $n=\frac{90}{7}$.

15. Pisahkan dengan diameter, masing-masing setengah busur; tambahkan yang tidak memuat vertex.

16. 90°, karena busur dicegat 180.

17. Busur yang dicegat dua sudut berhadapan punya total360 jadi sudutnya180.

18. 8+13=11+x ⇒ x=10.

19. MP²=MQ·MR ⇒ MR=16.

20. (6+2)180=1440°, turning360°.

21. Rectangle 2×5.

22. Dari setiap vertex n−3 diagonal ke non-neighbor, hitung dua kali tiap diagonal.

23. 48−16=32, 28.

24. 150√3.

25. Tangent lokal, dapat memotong kurva di titik lain, dan sekant yang kebetulan satu intersection belum tentu tangent.

## 11. Gerbang penguasaan

Target 20/25 evaluasi, benar semua pemilihan busur, syarat chord/tangent, konveksitas dan tipe exterior. Gunakan konstruksi ulang bila diagram membingungkan. Kredit R8 §5.3 hlm. 148–161 dan seluruh Bab 6 hlm. 162–176; latihan dibuat orisinal. Selanjutnya kriteria kongruensi R8 Bab 7.
