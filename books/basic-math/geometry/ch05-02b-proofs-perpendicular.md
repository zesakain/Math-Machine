# Bab 5.2 B–C — Pembuktian dan tegak lurus: dari asumsi menuju konsekuensi

> Prasyarat 5.1 dan 5.2 A. Lang–Murrow memulai pembuktian lewat masalah konkret. Bagian ini mengajarkan argumen yang dapat diperiksa orang lain, bukan hafalan susunan kalimat.

## 1. Apa, mengapa, dan bagaimana suatu bukti?

*Proof* terkait Latin *probare*, menguji atau membuktikan; *teorema* dari Yunani *theōrēma*, sesuatu yang dipandang atau dipertimbangkan; *aksioma* dari *axiōma*, sesuatu yang dinilai layak diterima; *postulat* dari Latin *postulare*, meminta.

Dalam model yang ditetapkan, aksioma atau postulat adalah landasan yang diterima, sedangkan teorema adalah pernyataan yang dideduksi dari landasan dan hasil sebelumnya. *Deduksi* dari *deducere*, membawa turun atau menurunkan. Definisi menetapkan arti istilah; ia tidak otomatis menyatakan keberadaan objek.

Suatu bukti untuk S adalah rangkaian pernyataan yang masing-masing merupakan asumsi yang diizinkan, definisi atau hasil yang sudah diketahui, atau konsekuensi logis dari langkah sebelumnya; pernyataan terakhir ialah S. Hipotesis menyebut kondisi yang diberikan; konklusi menyebut target yang harus diikuti. Jangan memakai target sebagai alasan membuktikan target. 

Kita tidak membuktikan semua hal dari nol karena argumen memerlukan dasar. Kita tidak mempostulatkan setiap hasil karena itu menyembunyikan hubungan penting dan membuat teori kurang informatif. Pilihan landasan bergantung pada model dan tujuan. Di sini LIN, PAR, sifat jarak dan sifat operasi aljabar menjadi dasar; hasil sudut bertolak belakang dapat diturunkan dari penjumlahan sudut.

Pada tahap lanjut sebagian fakta dasar dapat dijelaskan dari struktur lain. Geometri lain dapat memakai aksioma berbeda.

Secara epistemologis, gambar dan pengukuran memiliki dua keterbatasan: ketepatan terbatas (alat/garis fisik tidak ideal) dan jumlah kasus terbatas (sejuta gambar pun tidak mencakup semua konfigurasi real). Bukti perlu alasan universal bagi semua konfigurasi yang memenuhi hipotesis. Eksperimen dapat menyarankan proposisi yang benar atau menemukan kontra-contoh, tapi tidak membuktikan kuantifikasi universal dengan sejumlah contoh saja. 

Contoh teorema bersyarat: bila dua garis berbeda memiliki dua titik bersama yang berbeda, LIN membuat kedua garis identik, kontradiksi. Sebagai argumen, ini memanfaatkan aksioma, bukan hasil percobaan. Dalam kehidupan sehari-hari, seperti menilai apakah kunci yang sama dapat membuka pintu yang identik, alasan mungkin hanya probabilistik: bedakan asumsi empiris yang bisa salah dengan deduksi matematika yang valid dari premis.

## 2. Menulis alasan dalam kalimat lengkap

Tiga bentuk dasar yang sering dipakai:

- Kesamaan transitif: jika $a=c$ dan $b=c$, maka $a=b$.
- Substitusi: jika $a=b$, mengganti salah satu dengan yang lain tidak mengubah nilai.
- Pengurangan: jika $a+c=b+c$, kurangi $c$ pada dua ruas dan hasil $a=b$.

Jangan berkata "jelas sama" ketika pembaca belum dapat melihat langkah yang dibutuhkan. Gunakan kata "karena", "dari hipotesis", "menurut definisi", "dengan mengurangkan", dan "maka". Tidak perlu mengutip aksioma untuk setiap penjumlahan kecil yang pembaca telah menguasai, tetapi alasan geometris harus jelas.

**Contoh teorema (sudut berhadapan).** Dua garis berbeda berpotongan di O. Beri nama sudut berurutan A,B,C,D yang semuanya merupakan daerah kecil di antara sinar bertetangga. A dan C berhadapan, B dan D berhadapan.

```math
m(A)+m(B)=180^\circ,\quad m(C)+m(B)=180^\circ.
```

Kedua jumlah adalah ukuran sudut lurus, karena sinar luar masing-masing berlawanan. Karena ruas kanan sama, $m(A)+m(B)=m(C)+m(B)$. Kurangi $m(B)$, sehingga $m(A)=m(C)$. Alasan yang sama pada pasangan lain memberi $m(B)=m(D)$. Terbukti. Jangan menulis A=C sebagai objek daerah; yang sama adalah ukuran.

![Sudut berhadapan dan penjumlahan atau pengurangan bagian sudut.](assets/proof-angle-parts.svg)

## 3. Penjumlahan bagian sama dan pengurangan bagian sama

Misal dari O empat sinar OA, OB, OC, OD berurutan CCW dalam suatu daerah dengan ukuran total di bawah 180°. Diketahui $m(AOB)=m(COD)$. Buktikan $m(AOC)=m(BOD)$. 
Karena $\angle AOC$ terbagi menjadi AOB dan BOC, $m(AOC)=m(AOB)+m(BOC)$. Karena $\angle BOD$ terbagi menjadi BOC dan COD, $m(BOD)=m(BOC)+m(COD)$. Dari hipotesis AOB=COD sebagai ukuran, kedua jumlah sama. Tidak perlu mengukur berapa derajat masing-masing. 

Metode kedua: $\angle AOD$ dibagi sebagai AOC+COD, atau sebagai AOB+BOD. Karena kedua jumlah sama dan $m(AOB)=m(COD)$, kurangi bagian yang ukurannya sama. Hasil $m(AOC)=m(BOD)$. Ini menunjukkan satu teorema dapat memiliki lebih dari satu bukti. 

Untuk konfigurasi lain, bila sinar OB dan OC sama-sama membagi sudut yang tumpang tindih: OB membagi AOC, OC membagi BOD, masing-masing sudut yang dipilih kecil dan urutan A,B,C,D. Maka $m(AOB)=m(BOC)$ dan $m(BOC)=m(COD)$; transitivitas memberi $m(AOB)=m(COD)$. Jangan menganggap dua bisektor pada sudut lain selalu menghasilkan kesamaan tanpa kondisi keterurutan.

### Dua segitiga berbagi alas

Ambil dua segitiga $ABX$ dan $ABY$ dengan puncak di sisi yang sama dari AB. Asumsikan sinar AY terletak dalam XAB dan BY dalam XBA. Diketahui $m(XAB)=m(XBA)$ dan $m(YAB)=m(YBA)$. Karena
$m(XAY)=m(XAB)-m(YAB)$ dan $m(XBY)=m(XBA)-m(YBA)$, pengurangan ukuran sama di masing-masing ujung menghasilkan $m(XAY)=m(XBY)$. Tanpa informasi susunan sinar, ekspresi selisih ukuran mungkin perlu dibalik; sebab itu konfigurasi harus dinyatakan.

## 4. Pasangan sudut dari tiga garis, bisektor, dan garis potong

Tiga garis melalui O menghasilkan enam sinar; pilih urutan CCW A,B,C,D,E,F dengan OA berlawanan OD, OB berlawanan OE, OC berlawanan OF. Ukuran sektor kecil AOB=35°, BOC=55°, COD=90°. Jumlah tiga 180°. Karena vertikal, DOE=35°, EOF=55°, FOA=90°. Dengan ini pembaca dapat menentukan berbagai sudut tanpa mengukur. Jika AOB=x, BOC=2x, COD=3x dalam setengah putaran, $6x=180\Rightarrow x=30$. Sebut pasangan vertikal dari BOC: EOF. 

Jika garis OB–OE membagi sudut kecil AOC, $m(AOB)=m(BOC)$. Sudut berhadapan dengan kedua bagian itu ialah DOE dan EOF, sehingga ukuran keduanya sama. Sinar OE membagi sudut berhadapan DOF. Membuktikan bisektor sudut berhadapan menggunakan teorema vertikal, bukan gambar bahwa kedua sinar "terlihat tepat".

Jika satu garis potong melalui dua garis lain, dua pasang lokal yang suplementer tidak memerlukan bahwa dua garis yang dipotong paralel. Misalkan pada titik potong U, sudut a,b bertetangga linear. Pada titik V, sudut c,d juga linear.

Jika $m(b)=m(c)$, maka $m(a)=180-m(b)=180-m(c)=m(d)$. Jika $m(a)+m(c)=180$, dari $m(a)+m(b)=180$ didapat $m(b)=m(c)$; setiap pasangan vertikal dari b,c juga sama. Ini bentuk logis penalaran pada garis potong. Hubungan paralel dengan sudut potong dibuktikan/dinyatakan kemudian; jangan menyimpulkan semuanya dari kemiripan gambar.

## 5. Bukti jarak, cakram, dan dua sudut luar

Empat titik A,B,C,D pada satu garis dalam urutan tersebut. Diketahui $d(A,B)=d(C,D)$. Karena B pada ruas AC, $d(A,C)=d(A,B)+d(B,C)$; karena C pada ruas BD, $d(B,D)=d(B,C)+d(C,D)$. Dengan kesamaan dua bagian, hasil $d(A,C)=d(B,D)$. Urutan titik merupakan bagian hipotesis. Jika posisi diubah, SEG yang dipakai mungkin tidak berlaku.

Titik X,Y berada pada cakram beradius r dengan pusat O. Maka $d(X,O)\le r,d(O,Y)\le r$ dari definisi. Ketaksamaan segitiga memberi $d(X,Y)\le d(X,O)+d(O,Y)\le2r$. Kesamaan dapat dicapai dengan titik antipodal di batas. Teorema berlaku terlepas dari posisi relatif X dan Y.

Sekarang segitiga ABC dengan alas BC diperpanjang melewati B dan C. Misalkan ukuran sudut luar berdampingan dengan ABC dan ACB sama. Karena masing-masing suplementer terhadap sudut dalam di pangkalnya, ukuran sudut dalam itu sama. Jika BX membagi ABC dan CY membagi ACB, maka $m(XBC)=m(YCB)$ karena masing-masing adalah separuh dari sudut dalam yang sama. Jika X dan Y ternyata titik yang sama K, kesimpulan tetap benar; kita tidak membutuhkan sifat segitiga kongruen.

## 6. Tegak lurus dan aksioma yang membuatnya dapat digunakan

Dua garis tegak lurus jika berpotongan dan salah satu sudut antar-sinarnya siku-siku. Dengan teorema sudut berhadapan dan pasangan linear, ketiga sudut lain juga $90^\circ$. Kita tulis $K\perp L$. Pada gambar, simbol siku-siku kecil berbentuk sudut persegi dipakai sebagai pengganti busur; simbol ini menyatakan hipotesis atau hasil yang kita ketahui, bukan dibuat hanya karena gambar terlihat tegak.

Ruas atau sinar nondegenerat tegak lurus jika garis penyangganya tegak lurus; keduanya tidak harus bersentuhan sebagai ruas.

**PERP 1:** Untuk garis L dan titik P sembarang (pada atau di luar L), ada tepat satu garis melalui P dan tegak lurus pada L. Bandingkan PAR 2: untuk setiap P, tepat satu garis melalui P paralel dengan L. Jika P berada pada L, garis paralel itu L sendiri (konvensi inklusif), sedangkan garis tegak lurus berbeda dari L.

**PERP 2:** Jika L dan M paralel dan K tegak lurus L, maka K tegak lurus M. Kita memakai aksioma ini dalam bidang Euclidean. 

**Teorema 1-2 (bukti tak langsung):** Dua garis g,h yang keduanya tegak lurus pada K mesti paralel. Andaikan keduanya tidak paralel. Dari PAR 1, keduanya berpotongan di suatu titik P. Maka ada dua garis berbeda melalui P yang keduanya tegak lurus K, bertentangan dengan keunikan PERP 1.

Jadi asumsi tidak paralel mustahil; keduanya paralel. Bila g,h bertemu K di titik yang sama, PERP 1 langsung memaksa g=h. *Kontradiksi* dari Latin *contradicere*, mengatakan lawan; bukti tak langsung mengasumsikan negasi konklusi sementara, lalu menunjukkan akibat yang mustahil berdasar premis. Tidak cukup bahwa akibatnya tidak disukai.

### PAR 3 sebagai konsekuensi

Pada awal Bab 5.1 kita memperlakukan PAR 3 (transitivitas kesejajaran) sebagai fakta dasar. Sekarang buktikan dari PAR 1 dan PAR 2. Jika $L_1\parallel L_2$, $L_2\parallel L_3$, tetapi $L_1$ tidak paralel $L_3$, PAR 1 memberi titik P perpotongan. $L_1,L_3$ adalah dua garis berbeda melalui P yang keduanya paralel dengan $L_2$; ini melanggar PAR 2.

Jadi $L_1\parallel L_3$. Dalam pengembangan yang ekonomis, PAR 3 dapat diperlakukan sebagai teorema. Ini menunjukkan pilihan antara postulat dan teorema tidak sewenang-wenang setelah dasar dipilih: jika konsekuensi dapat dibuktikan dari asumsi lain, kita tidak perlu menambahnya sebagai asumsi independen.

## 7. Jarak titik ke garis, jarak antar garis, segiempat dan persegi panjang

Untuk P dan garis L, gunakan PERP 1 memilih garis tegak lurus unik K melalui P. K berpotongan L di titik M. *Kaki tegak lurus* (foot of perpendicular) ialah M; jarak dari P ke L didefinisikan $d(P,M)$. Ini bukan sembarang panjang ruas dari P ke suatu titik di L. Bila P berada pada L, M=P dan jarak nol. Pada bab Pythagoras kita membuktikan bahwa jarak ini minimum terhadap semua titik pada L; sekarang cukup definisi dan keunikan.

**PD (parallel distance):** Jika g,h paralel, jarak dari setiap titik P pada g ke h sama dengan jarak setiap titik lain Q pada g ke h (diukur pada tegak lurus). Jika g=h, jarak nol. Untuk g,h berbeda, ukuran tetap positif. Kita menerima fakta PD pada tahap ini. Jangan menyatakan jarak antargaris melalui ruas miring yang ujungnya sembarang.

![Tegak lurus, jarak tetap, serta persegi panjang dan konstruksi.](assets/perpendicular-geometry.svg)

Empat bentuk berikut perlu dibedakan, sebab definisinya memiliki syarat yang berbeda.

- **Segiempat** (*quadrilateral*): dari Latin *quattuor*, empat, dan *latus*, sisi. Empat sisi menghubungkan empat titik sudut dalam urutan tertutup. Kita menggunakan segiempat sederhana yang tidak merosot, sehingga tidak ada sisi saling melintas.
- **Jajargenjang** (*parallelogram*): dari Yunani *parallēlos* dan *grammē*, garis. Kedua pasang sisi yang berhadapan berada pada garis-garis sejajar.
- **Persegi panjang** (*rectangle*): dari Latin *rectus*, lurus atau tegak, dan *angulus*, sudut. Segiempat ini memiliki empat sudut siku-siku.
- **Persegi** (*square*): persegi panjang dengan empat sisi sama panjang.

Perhatikan hubungan definisi tersebut: setiap persegi adalah persegi panjang, tetapi tidak setiap persegi panjang adalah persegi.

**Sifat 1:** Sisi berhadapan persegi panjang paralel. Bukti: pada ABCD empat sudut siku-siku. AB dan CD masing-masing tegak lurus BC, sehingga paralel berdasarkan Teorema 1-2. BC dan AD masing-masing tegak lurus AB, juga paralel. Jadi persegi panjang termasuk paralelogram.

**Sifat 2:** Panjang sisi berhadapannya sama. Karena AB dan CD paralel, ruas AD dan BC keduanya tegak lurus AB dan menghubungkan dua garis tersebut. PD memberi $d(A,D)=d(B,C)$. Karena AD dan BC paralel, AB dan DC merupakan ruas tegak lurus yang menghubungkan keduanya; PD memberi $d(A,B)=d(D,C)$. 

Kebalikannya yang berguna: paralelogram ABCD dengan satu sudut siku-siku adalah persegi panjang. Jika $AB\perp AD$, karena $AD\parallel BC$, PERP 2 memberi $AB\perp BC$; karena $AB\parallel CD$, dari $BC\perp AB$ dan PERP 2 didapat $BC\perp CD$; dari $AD\perp AB$ dan paralel AB–CD, didapat $AD\perp CD$.

Semua sudut siku-siku. Maka definisi alternatif ini ekuivalen. Jangan memperluas kesamaan panjang sisi berhadapan untuk paralelogram umum hanya lewat PD (sisi miring bukan jarak tegak lurus); pembuktian memakai fakta kongruensi menyusul.

## 8. Sudut dalam konfigurasi tegak lurus

Misalkan empat sinar berurutan OA, OB, OC, OD terletak dalam sektor dengan interior disjoint dan $\angle AOC=\angle BOD=90^\circ$. Maka $m(AOB)+m(BOC)=90$ dan $m(BOC)+m(COD)=90$; kurangi bagian bersama, $m(AOB)=m(COD)$. Ini bentuk pembuktian kesamaan sisa sudut dari dua sudut siku.

Contoh numerik: sumbu horizontal dan vertikal berpotongan di O. Sinar OE di arah timur, ON utara, OW barat, OS selatan. Sinar OR berada di antara OE–ON dan sinar OT di antara ON–OW. Namai a=EOR,b=RON,c=NOT,d=TOW (ukuran sudut kecil).
- $a+b=90^\circ$, $c+d=90^\circ$, seluruh empat sudut menjumlah $180^\circ$.
- Jika $c=42^\circ$, $d=48^\circ$.
- EOT dan TOW suplementer (sinar luar OE dan OW berlawanan); $m(EOT)=a+b+c=90+c$.
- Jika $a=28^\circ$, $b=62^\circ$.
- Sudut b bertetangga dengan a dan c di sekitar O (interior disjoint).
- Dari $a+d=90^\circ$ diperoleh $c=90-d=a$, lalu sudut antara OR dan OT melalui ON adalah $b+c=90-a+a=90^\circ$, jadi garis penyangga OR dan OT tegak lurus. Jika data hanya $a+d=90^\circ$ tanpa susunan sinar, kesimpulan tidak otomatis.

Segiempat dengan siku-siku pada dua vertex B,C: jika sudut dalam tambahan x,y masing-masing membagi sudut siku dengan cara yang sama dan $m(x)=m(y)$, bagian komplemen sama. Jika sinar luar merupakan perpanjangan sisi yang membuat pasangan linear, sudut luar juga sama setelah mengurangkan dari 180°.

Contoh eksplisit: $m(PBQ)=m(PCQ)=90^\circ$, sinar BT dalam PBQ dan CU dalam PCQ, $m(PBT)=m(PCU)$. Maka $m(TBQ)=m(UCQ)$; bila BA berlawanan BT dan CD berlawanan CU, $m(ABQ)=m(DCQ)$. Semua penjumlahan didasarkan pada urutan dan sinar bersama, bukan sudut pada segiempat secara kebetulan berukuran sama.

## 9. Konstruksi tegak lurus dan segitiga siku-siku

Diberikan garis L dan titik P pada L. Pilih radius r>0, buat dua titik M,Q di kedua sisi P pada L, sama jauh dari P. Dengan radius lebih besar dari r, gambar dua busur berpusat M dan Q. Pilih titik perpotongan T pada salah satu sisi L.

Tarik garis PT. Karena $PM=PQ$, $TM=TQ$, dan PT sisi bersama, dua segitiga MPT dan QPT mempunyai tiga sisi bersesuaian sama. SSS yang akan dibuktikan di Bab 7 menjamin kedua sudut di P sama; keduanya bersama-sama membentuk lurus, maka masing-masing 90°.

Prosedur sama dengan membelah sudut lurus. SSS dipakai sebagai hasil yang dinyatakan sumber untuk konstruksi dan akan dibuktikan kemudian, bukan diklaim telah dibuktikan di sini.

Untuk membuat segitiga siku-siku dengan kaki 5 dan 9 cm, buat ruas dasar PB sepanjang 5 cm. Di P, konstruksi garis tegak lurus ke PB. Pilih A sepanjang 9 cm dari P pada garis itu. Hubungkan A dan B. Vertex P siku-siku. *Kaki* (leg) ialah sisi yang membentuk sudut siku-siku, sedangkan *hipotenusa* dari Yunani *hypoteinousa* (yang membentang di bawah) adalah sisi di depan sudut siku-siku.

Ukur sudut lancip dengan busur derajat. Ulangi kaki 3 dan 7 serta 6 dan 10. Prediksi jumlah kedua sudut lancip 90°. Jangan mengklaim dari tiga pengukuran saja; dasar penguat adalah teorema jumlah sudut segitiga di §1.6.

Buat dua salinan segitiga siku-siku kaki 5 dan 9. Potong dari kertas dan coba tumpangkan kaki yang bersesuaian. Dapatkah bentuk berbeda dengan kaki yang sama? Eksperimen menyarankan aksioma RT (dua segitiga siku-siku berkaki bersesuaian sama panjang memiliki ukuran sudut, hipotenusa dan luas sama), yang formal pada §1.6.

Putar salah satu potongan 180° sehingga hipotenusa kedua menumpuk; dua segitiga menutup persegi panjang. Ini intuisi area segitiga siku-siku. Bukti formal menggunakan RT dan sifat persegi panjang berikutnya.

Untuk segitiga umum, potong tiga sudut kecil dari salinan kertas dan susun ketiganya dengan vertex bersama dan sisi-sisi bertetangga. Dugaan: membentuk sudut lurus. Uji konfigurasi lancip, tumpul dan siku. Pengamatan tidak membuktikan jumlah 180°; nanti deduksi akan memanfaatkan sifat paralel/perp dan RT sesuai konstruksi R8.

## 10. Latihan bertingkat: bukti, bukan hanya angka


1. **L1.** Dua garis berpotongan; satu sudut 2 kali tetangga linearnya. Cari keempat ukuran.
2. **L2.** Dua garis berpotongan; satu sudut 3 kali tetangga linearnya. Cari keempat ukuran.
3. **L3.** Dua garis berpotongan; satu sudut 4 kali tetangga linearnya. Cari keempat ukuran.
4. **L4.** Dua garis berpotongan; satu sudut 5 kali tetangga linearnya. Cari keempat ukuran.
5. **L5.** Dua garis berpotongan; satu sudut 6 kali tetangga linearnya. Cari keempat ukuran.
6. **L6.** Dua garis berpotongan; satu sudut 7 kali tetangga linearnya. Cari keempat ukuran.
7. **L7.** Dua garis berpotongan; satu sudut 8 kali tetangga linearnya. Cari keempat ukuran.
8. **L8.** Dua garis berpotongan; satu sudut 9 kali tetangga linearnya. Cari keempat ukuran.
9. **L9.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=20^\circ,m(B)=30^\circ$. Temukan C dan sektor lawan.
10. **L10.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=23^\circ,m(B)=34^\circ$. Temukan C dan sektor lawan.
11. **L11.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=26^\circ,m(B)=38^\circ$. Temukan C dan sektor lawan.
12. **L12.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=29^\circ,m(B)=42^\circ$. Temukan C dan sektor lawan.
13. **L13.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=32^\circ,m(B)=46^\circ$. Temukan C dan sektor lawan.
14. **L14.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=35^\circ,m(B)=50^\circ$. Temukan C dan sektor lawan.
15. **L15.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=38^\circ,m(B)=54^\circ$. Temukan C dan sektor lawan.
16. **L16.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=41^\circ,m(B)=58^\circ$. Temukan C dan sektor lawan.
17. **L17.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=44^\circ,m(B)=62^\circ$. Temukan C dan sektor lawan.
18. **L18.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=47^\circ,m(B)=66^\circ$. Temukan C dan sektor lawan.
19. **L19.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=15° dan c=22°, tentukan b,d,EOT, dan sudut OR–OT.
20. **L20.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=20° dan c=26°, tentukan b,d,EOT, dan sudut OR–OT.
21. **L21.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=25° dan c=30°, tentukan b,d,EOT, dan sudut OR–OT.
22. **L22.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=30° dan c=34°, tentukan b,d,EOT, dan sudut OR–OT.
23. **L23.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=35° dan c=38°, tentukan b,d,EOT, dan sudut OR–OT.
24. **L24.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=40° dan c=42°, tentukan b,d,EOT, dan sudut OR–OT.
25. **L25.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=45° dan c=46°, tentukan b,d,EOT, dan sudut OR–OT.
26. **L26.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=50° dan c=50°, tentukan b,d,EOT, dan sudut OR–OT.
27. **L27.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=55° dan c=54°, tentukan b,d,EOT, dan sudut OR–OT.
28. **L28.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=60° dan c=58°, tentukan b,d,EOT, dan sudut OR–OT.
29. **L29.** Empat sinar berurutan A,B,C,D, ukuran AOB=10°, BOC=15°, COD=10°. Buktikan AOC=BOD sebagai ukuran dan hitung.
30. **L30.** Empat sinar berurutan A,B,C,D, ukuran AOB=14°, BOC=18°, COD=14°. Buktikan AOC=BOD sebagai ukuran dan hitung.
31. **L31.** Empat sinar berurutan A,B,C,D, ukuran AOB=18°, BOC=21°, COD=18°. Buktikan AOC=BOD sebagai ukuran dan hitung.
32. **L32.** Empat sinar berurutan A,B,C,D, ukuran AOB=22°, BOC=24°, COD=22°. Buktikan AOC=BOD sebagai ukuran dan hitung.
33. **L33.** Empat sinar berurutan A,B,C,D, ukuran AOB=26°, BOC=27°, COD=26°. Buktikan AOC=BOD sebagai ukuran dan hitung.
34. **L34.** Empat sinar berurutan A,B,C,D, ukuran AOB=30°, BOC=30°, COD=30°. Buktikan AOC=BOD sebagai ukuran dan hitung.
35. **L35.** Empat sinar berurutan A,B,C,D, ukuran AOB=34°, BOC=33°, COD=34°. Buktikan AOC=BOD sebagai ukuran dan hitung.
36. **L36.** Empat sinar berurutan A,B,C,D, ukuran AOB=38°, BOC=36°, COD=38°. Buktikan AOC=BOD sebagai ukuran dan hitung.
37. **L37.** Definisikan postulat dan beri satu contoh geometri serta aljabar.
38. **L38.** Mengapa mengukur 30 pasang sudut vertikal tidak membuktikan semuanya sama?
39. **L39.** Tulis bukti sudut vertikal sama.
40. **L40.** OB membagi AOC, OC membagi BOD, sinar urut A,B,C,D. Apa yang dapat dibuktikan?
41. **L41.** Tiga garis melalui O; OB bisektor AOC. Buktikan sinar lawannya membagi sudut berhadapan.
42. **L42.** Urutan A,B,C,D segaris dan AB=CD sebagai panjang. Buktikan AC=BD sebagai panjang.
43. **L43.** X,Y dalam cakram radius 11; buktikan batas jarak.
44. **L44.** Dua garis dipotong transversal. Pada titik U, a dan b suplementer; pada V, c dan d suplementer. Diketahui b=c. Buktikan a=d.
45. **L45.** Dalam ABX dan ABY dengan sinar AY,BY di dalam sudut alas masing-masing, kedua segitiga memiliki ukuran sudut alas sama per segitiga. Buktikan XAY=XBY.
46. **L46.** Sudut luar di B dan C sama; dalamnya dibagi BK dan CK. Buktikan KBC=KCB sebagai ukuran.
47. **L47.** Apa definisi dua garis tegak lurus?
48. **L48.** Dua ruas tidak bersentuhan, garis penyangga tegak lurus. Apakah ruas tegak lurus?
49. **L49.** Sebut PERP 1 dan analog PAR 2.
50. **L50.** Jika g⊥K dan h⊥K, mengapa g∥h?
51. **L51.** Jika g∥h dan K⊥g, bagaimana hubungan K,h?
52. **L52.** Dua garis melalui titik P dan tegak lurus K. Apa hubungan keduanya?
53. **L53.** Buktikan PAR3 dari PAR1 dan PAR2.
54. **L54.** Jarak P ke L, P di L?
55. **L55.** Jarak antara dua garis paralel di titik A adalah 7 cm. Di titik B pada garis pertama?
56. **L56.** Buktikan persegi panjang adalah paralelogram.
57. **L57.** Buktikan panjang sisi berhadapan persegi panjang sama.
58. **L58.** Paralelogram satu sudut siku: buktikan empat siku.
59. **L59.** Adakah bukti panjang sisi paralelogram umum dengan hanya PD?
60. **L60.** Buktikan sisa dua sudut siku sama jika bagian bersama sama.
61. **L61.** Dua sudut siku PBQ,PCQ dibagi masing-masing dengan BT,CU, dan PBT=PCU. Jika BA berlawanan BT, CD berlawanan CU, buktikan ABQ=DCQ.
62. **L62.** Dua garis tegak lurus, empat sudut yang terbentuk?
63. **L63.** Pada konfigurasi §8, jika a+d=90°, buktikan OR⊥OT.
64. **L64.** Buat garis tegak lurus dari titik P pada L dengan jangka.
65. **L65.** Buat segitiga siku-siku kaki 4,7 cm.
66. **L66.** Ukur dua sudut lancip pada tiga segitiga siku-siku; apa prediksi?
67. **L67.** Dua potong segitiga siku-siku dengan kaki bersesuaian sama: bagaimana menguji bentuk?
68. **L68.** Susun tiga sudut segitiga dari potongan kertas. Apa yang diuji?
69. **L69.** Beri contoh penalaran tak langsung dalam kehidupan dan pisahkan premis.
70. **L70.** Jelaskan konstruksi tegak lurus dan pembagi sudut.
71. **L71.** Jika dua garis berbeda mempunyai dua titik sama berbeda, kesalahan hipotesis apa?

## 11. Pembahasan latihan

1. **L1.** Misalkan sudut kecil $u$, maka $u+2u=180$; $u=60^\circ$, sudut lain $120^\circ$. Tiap pasangan berhadapan sama.
2. **L2.** Misalkan sudut kecil $u$, maka $u+3u=180$; $u=45^\circ$, sudut lain $135^\circ$. Tiap pasangan berhadapan sama.
3. **L3.** Misalkan sudut kecil $u$, maka $u+4u=180$; $u=36^\circ$, sudut lain $144^\circ$. Tiap pasangan berhadapan sama.
4. **L4.** Misalkan sudut kecil $u$, maka $u+5u=180$; $u=30^\circ$, sudut lain $150^\circ$. Tiap pasangan berhadapan sama.
5. **L5.** Misalkan sudut kecil $u$, maka $u+6u=180$; $u=180/7^\circ$, sudut lain $1080/7^\circ$. Tiap pasangan berhadapan sama.
6. **L6.** Misalkan sudut kecil $u$, maka $u+7u=180$; $u=180/8^\circ$, sudut lain $1260/8^\circ$. Tiap pasangan berhadapan sama.
7. **L7.** Misalkan sudut kecil $u$, maka $u+8u=180$; $u=20^\circ$, sudut lain $160^\circ$. Tiap pasangan berhadapan sama.
8. **L8.** Misalkan sudut kecil $u$, maka $u+9u=180$; $u=18^\circ$, sudut lain $162^\circ$. Tiap pasangan berhadapan sama.
9. **L9.** C=130°, A′=20°, B′=30°, C′=130°. Tiga awal membentuk lurus; sudut vertikal sama.
10. **L10.** C=123°, A′=23°, B′=34°, C′=123°. Tiga awal membentuk lurus; sudut vertikal sama.
11. **L11.** C=116°, A′=26°, B′=38°, C′=116°. Tiga awal membentuk lurus; sudut vertikal sama.
12. **L12.** C=109°, A′=29°, B′=42°, C′=109°. Tiga awal membentuk lurus; sudut vertikal sama.
13. **L13.** C=102°, A′=32°, B′=46°, C′=102°. Tiga awal membentuk lurus; sudut vertikal sama.
14. **L14.** C=95°, A′=35°, B′=50°, C′=95°. Tiga awal membentuk lurus; sudut vertikal sama.
15. **L15.** C=88°, A′=38°, B′=54°, C′=88°. Tiga awal membentuk lurus; sudut vertikal sama.
16. **L16.** C=81°, A′=41°, B′=58°, C′=81°. Tiga awal membentuk lurus; sudut vertikal sama.
17. **L17.** C=74°, A′=44°, B′=62°, C′=74°. Tiga awal membentuk lurus; sudut vertikal sama.
18. **L18.** C=67°, A′=47°, B′=66°, C′=67°. Tiga awal membentuk lurus; sudut vertikal sama.
19. **L19.** b=75°, d=68°, EOT=112°, sudut OR–OT melalui ON=97°. Dari dua sudut siku dan penjumlahan.
20. **L20.** b=70°, d=64°, EOT=116°, sudut OR–OT melalui ON=96°. Dari dua sudut siku dan penjumlahan.
21. **L21.** b=65°, d=60°, EOT=120°, sudut OR–OT melalui ON=95°. Dari dua sudut siku dan penjumlahan.
22. **L22.** b=60°, d=56°, EOT=124°, sudut OR–OT melalui ON=94°. Dari dua sudut siku dan penjumlahan.
23. **L23.** b=55°, d=52°, EOT=128°, sudut OR–OT melalui ON=93°. Dari dua sudut siku dan penjumlahan.
24. **L24.** b=50°, d=48°, EOT=132°, sudut OR–OT melalui ON=92°. Dari dua sudut siku dan penjumlahan.
25. **L25.** b=45°, d=44°, EOT=136°, sudut OR–OT melalui ON=91°. Dari dua sudut siku dan penjumlahan.
26. **L26.** b=40°, d=40°, EOT=140°, sudut OR–OT melalui ON=90°. Dari dua sudut siku dan penjumlahan.
27. **L27.** b=35°, d=36°, EOT=144°, sudut OR–OT melalui ON=89°. Dari dua sudut siku dan penjumlahan.
28. **L28.** b=30°, d=32°, EOT=148°, sudut OR–OT melalui ON=88°. Dari dua sudut siku dan penjumlahan.
29. **L29.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=25^\circ$.
30. **L30.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=32^\circ$.
31. **L31.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=39^\circ$.
32. **L32.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=46^\circ$.
33. **L33.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=53^\circ$.
34. **L34.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=60^\circ$.
35. **L35.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=67^\circ$.
36. **L36.** Keduanya memiliki bagian BOC bersama dan bagian lainnya sama. $m(AOC)=m(BOD)=74^\circ$.
37. **L37.** Premis dasar; LIN (dua titik berbeda menentukan garis) dan komutatif penjumlahan $a+b=b+a$.
38. **L38.** Alat berketerbatasan dan jumlah kasus terbatas; deduksi harus berlaku umum.
39. **L39.** Ambil tetangga B; A+B=180 dan C+B=180, kurangi B.
40. **L40.** AOB=BOC=COD sebagai ukuran, sehingga AOB=COD.
41. **L41.** Bagian lawan masing-masing sama ukurannya dengan AOB/BOC melalui teorema vertikal.
42. **L42.** SEG: AC=AB+BC, BD=BC+CD. Substitusikan.
43. **L43.** $d(X,Y)\le d(X,O)+d(O,Y)\le22$.
44. **L44.** Keduanya 180 minus ukuran yang sama.
45. **L45.** Kurangi sudut alas ABY dari sudut alas ABX pada masing-masing pangkal.
46. **L46.** Kedua sudut dalam komplemen terhadap 180 dari luar yang sama; masing-masing bisektor separuh.
47. **L47.** Berpotongan dengan sudut antar-sinar 90°.
48. **L48.** Ya menurut definisi garis penyangga.
49. **L49.** Tepat satu tegak lurus melalui P ke L; tepat satu paralel melalui P ke L.
50. **L50.** Asumsikan tidak, maka PAR1 memberi perpotongan dan PERP1 melarang dua tegak lurus berbeda lewat titik itu.
51. **L51.** K⊥h dari PERP 2.
52. **L52.** Identik dari PERP1.
53. **L53.** Asumsikan garis pertama dan ketiga tidak paralel, maka melalui titik perpotongan terdapat dua paralel berbeda terhadap garis kedua, kontradiksi.
54. **L54.** Nol; kaki tegak lurus P sendiri.
55. **L55.** 7 cm, PD.
56. **L56.** Sisi berhadapan masing-masing tegak lurus satu sisi tetangga yang sama, jadi paralel.
57. **L57.** PD pada dua pasang garis berhadapan; sisi yang tegak lurus menghubungkannya memiliki panjang tetap.
58. **L58.** Transfer tegak lurus melalui tiap pasangan paralel dengan PERP2.
59. **L59.** Tidak dari argumen persegi panjang; sisi penghubung bisa miring. Perlu teorema tambahan.
60. **L60.** Kurangi bagian bersama dari masing-masing 90°.
61. **L61.** Komplemen TBQ=UCQ; pasangan linear memberi ABQ=180−TBQ dan DCQ=180−UCQ.
62. **L62.** Semua 90° dari satu siku dan pasangan linear/vertikal.
63. **L63.** d=90−a; c=a, b=90−a, maka b+c=90.
64. **L64.** Tandai M,Q simetris dari P, buat busur radius sama yang bertemu pada T, tarik PT; dua sudut di P sama dan menjumlah 180.
65. **L65.** Buat PB=4, tegak lurus melalui P, pilih A berjarak 7, hubungkan A-B.
66. **L66.** Jumlah mendekati 90°. Ini observasi; teorema dibuktikan kemudian.
67. **L67.** Tumpangkan sisi bersesuaian; dugaan RT. Gabungkan pada hipotenusa dengan rotasi 180° untuk persegi panjang.
68. **L68.** Dugaan jumlah 180°, bukan bukti.
69. **L69.** Jika aturan laci terkunci mengatakan kunci hanya di dalam laci dan laci tidak dapat dibuka tanpa kunci itu, anggapan berhasil membuka tanpa jalur lain bertentangan dengan aturan. Dalam kenyataan premis dapat salah, jadi bukan teorema.
70. **L70.** Tegak lurus pada titik L adalah bisektor satu sudut lurus; hasil 180/2=90.
71. **L71.** LIN memaksa mereka sama; hipotesis berbeda tidak mungkin bersamaan.

## 12. Evaluasi penguasaan (25 soal)

1. **U1.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=17^\circ,m(B)=30^\circ$. Temukan C dan sektor lawan.
2. **U2.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=25^\circ,m(B)=33^\circ$. Temukan C dan sektor lawan.
3. **U3.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=33^\circ,m(B)=36^\circ$. Temukan C dan sektor lawan.
4. **U4.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=41^\circ,m(B)=39^\circ$. Temukan C dan sektor lawan.
5. **U5.** Tiga garis berpotongan menghasilkan sektor berurutan A,B,C,A′,B′,C′. $m(A)=49^\circ,m(B)=42^\circ$. Temukan C dan sektor lawan.
6. **U6.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=16° dan c=21°, tentukan b,d,EOT, dan sudut OR–OT.
7. **U7.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=23° dan c=26°, tentukan b,d,EOT, dan sudut OR–OT.
8. **U8.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=30° dan c=31°, tentukan b,d,EOT, dan sudut OR–OT.
9. **U9.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=37° dan c=36°, tentukan b,d,EOT, dan sudut OR–OT.
10. **U10.** Gunakan konfigurasi empat sudut a,b,c,d pada §8. Jika a=44° dan c=41°, tentukan b,d,EOT, dan sudut OR–OT.
11. **U11.** Dua garis berpotongan; satu sudut 2 kali tetangga linearnya. Cari keempat ukuran.
12. **U12.** Dua garis berpotongan; satu sudut 3 kali tetangga linearnya. Cari keempat ukuran.
13. **U13.** Dua garis berpotongan; satu sudut 4 kali tetangga linearnya. Cari keempat ukuran.
14. **U14.** Definisikan postulat dan beri satu contoh geometri serta aljabar.
15. **U15.** Mengapa mengukur 30 pasang sudut vertikal tidak membuktikan semuanya sama?
16. **U16.** OB membagi AOC, OC membagi BOD, sinar urut A,B,C,D. Apa yang dapat dibuktikan?
17. **U17.** Tiga garis melalui O; OB bisektor AOC. Buktikan sinar lawannya membagi sudut berhadapan.
18. **U18.** Urutan A,B,C,D segaris dan AB=CD sebagai panjang. Buktikan AC=BD sebagai panjang.
19. **U19.** Jika g⊥K dan h⊥K, mengapa g∥h?
20. **U20.** Buktikan PAR3 dari PAR1 dan PAR2.
21. **U21.** Buktikan panjang sisi berhadapan persegi panjang sama.
22. **U22.** Paralelogram satu sudut siku: buktikan empat siku.
23. **U23.** Dua sudut siku PBQ,PCQ dibagi masing-masing dengan BT,CU, dan PBT=PCU. Jika BA berlawanan BT, CD berlawanan CU, buktikan ABQ=DCQ.
24. **U24.** Buat garis tegak lurus dari titik P pada L dengan jangka.
25. **U25.** Beri contoh penalaran tak langsung dalam kehidupan dan pisahkan premis.

## 13. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** C=133°, A′=17°, B′=30°, C′=133°. Tiga awal membentuk lurus; sudut vertikal sama.
2. **U2.** C=122°, A′=25°, B′=33°, C′=122°. Tiga awal membentuk lurus; sudut vertikal sama.
3. **U3.** C=111°, A′=33°, B′=36°, C′=111°. Tiga awal membentuk lurus; sudut vertikal sama.
4. **U4.** C=100°, A′=41°, B′=39°, C′=100°. Tiga awal membentuk lurus; sudut vertikal sama.
5. **U5.** C=89°, A′=49°, B′=42°, C′=89°. Tiga awal membentuk lurus; sudut vertikal sama.
6. **U6.** b=74°, d=69°, EOT=111°, sudut OR–OT melalui ON=95°. Dari dua sudut siku dan penjumlahan.
7. **U7.** b=67°, d=64°, EOT=116°, sudut OR–OT melalui ON=93°. Dari dua sudut siku dan penjumlahan.
8. **U8.** b=60°, d=59°, EOT=121°, sudut OR–OT melalui ON=91°. Dari dua sudut siku dan penjumlahan.
9. **U9.** b=53°, d=54°, EOT=126°, sudut OR–OT melalui ON=89°. Dari dua sudut siku dan penjumlahan.
10. **U10.** b=46°, d=49°, EOT=131°, sudut OR–OT melalui ON=87°. Dari dua sudut siku dan penjumlahan.
11. **U11.** Misalkan sudut kecil $u$, maka $u+2u=180$; $u=60^\circ$, sudut lain $120^\circ$. Tiap pasangan berhadapan sama.
12. **U12.** Misalkan sudut kecil $u$, maka $u+3u=180$; $u=45^\circ$, sudut lain $135^\circ$. Tiap pasangan berhadapan sama.
13. **U13.** Misalkan sudut kecil $u$, maka $u+4u=180$; $u=36^\circ$, sudut lain $144^\circ$. Tiap pasangan berhadapan sama.
14. **U14.** Premis dasar; LIN (dua titik berbeda menentukan garis) dan komutatif penjumlahan $a+b=b+a$.
15. **U15.** Alat berketerbatasan dan jumlah kasus terbatas; deduksi harus berlaku umum.
16. **U16.** AOB=BOC=COD sebagai ukuran, sehingga AOB=COD.
17. **U17.** Bagian lawan masing-masing sama ukurannya dengan AOB/BOC melalui teorema vertikal.
18. **U18.** SEG: AC=AB+BC, BD=BC+CD. Substitusikan.
19. **U19.** Asumsikan tidak, maka PAR1 memberi perpotongan dan PERP1 melarang dua tegak lurus berbeda lewat titik itu.
20. **U20.** Asumsikan garis pertama dan ketiga tidak paralel, maka melalui titik perpotongan terdapat dua paralel berbeda terhadap garis kedua, kontradiksi.
21. **U21.** PD pada dua pasang garis berhadapan; sisi yang tegak lurus menghubungkannya memiliki panjang tetap.
22. **U22.** Transfer tegak lurus melalui tiap pasangan paralel dengan PERP2.
23. **U23.** Komplemen TBQ=UCQ; pasangan linear memberi ABQ=180−TBQ dan DCQ=180−UCQ.
24. **U24.** Tandai M,Q simetris dari P, buat busur radius sama yang bertemu pada T, tarik PT; dua sudut di P sama dan menjumlah 180.
25. **U25.** Jika aturan laci terkunci mengatakan kunci hanya di dalam laci dan laci tidak dapat dibuka tanpa kunci itu, anggapan berhasil membuka tanpa jalur lain bertentangan dengan aturan. Dalam kenyataan premis dapat salah, jadi bukan teorema.

## 14. Remediasi

Jika kesamaan ukuran diperlakukan sebagai kesamaan daerah, ulangi definisi. Jika memakai aturan suplementer tanpa memeriksa sinar luar berlawanan, gambar ulang. Jika bukti menggunakan konklusi sebagai premis, tandai setiap langkah dengan asalnya. Jika penggaris dipakai menggantikan deduksi, bedakan observasi dan argumen. Berikutnya jumlah sudut segitiga dan aplikasi refleksi.

**Kredit:** R8 Serge Lang–Gene Murrow, *Geometry: A High School Course*, Bab 1 §§4–5 hlm. 29–46 hingga heading §6. Seluruh pembuktian, konfigurasi, ukuran, diagram dan latihan dikembangkan secara orisinal; sumber dipakai sebagai peta metode dan hasil. R8 §1.6, RT lengkap serta bukti Pythagoras dan kongruensi menyusul. 
