# Bab 8.2 — Kongruensi, pembuktian bangun, dan segitiga khusus

**Sumber:** R8 Bab 7 §§1–3 hlm. 177–209. Aksioma SSS, ASA dan SAS dipakai pada tahap ini sebagaimana sumber; pembuktiannya dari isometri ditunda sesuai R8 Bab 12. Dua teorema converse sama kaki/sama sisi yang sebelumnya ditunda sekarang diselesaikan. Uraian fisika gerak bersifat model diskret, bukan klaim simulasi nyata.

## 1. Kesamaan objek vs kongruensi

Bayangkan dua segitiga yang dipotong dari kertas. Letak dan orientasi keduanya mungkin berbeda. Jika salah satunya dapat dipindah atau dibalik sehingga tepat menutupi yang lain tanpa peregangan, keduanya disebut **kongruen**. Keduanya tidak harus sama sebagai himpunan titik.

Notasi $\triangle ABC\cong\triangle XYZ$ menyatakan korespondensi $A\leftrightarrow X$, $B\leftrightarrow Y$, $C\leftrightarrow Z$. Konsekuensinya, tiga sisi dan tiga sudut yang bersesuaian sama:

```math
AB=XY,\quad BC=YZ,\quad CA=ZX,
```

```math
\angle A=\angle X,\quad \angle B=\angle Y,\quad \angle C=\angle Z.
```

Keliling serta luasnya pun sama. Jangan mengambil kesimpulan dari urutan titik yang belum diperiksa.

Contoh: dua persegi sama ukuran pada lokasi berbeda kongruen, tetapi bukan himpunan titik yang sama. Dua segitiga dengan bentuk sama tetapi skala berbeda disebut sebangun, bukan kongruen, kecuali faktor skala panjangnya 1.
     
| Istilah | Asal | Makna/status |
|---|---|---|
| Kongruen | Latin *congruere*, sesuai/bertepatan. | Kesamaan bentuk dan ukuran melalui pemindahan kaku, definisi informal saat ini. |
| Korespondensi | Latin *correspondere*, saling berpadanan. | Pemetaan urutan titik sudut, sisi, dan sudut yang bersesuaian; diperlukan pada kriteria kongruensi. |
| SSS | *side-side-side*. | Tiga pasangan sisi sama panjang; postulat pada tahap ini. |
| SAS | *side-angle-side*. | Dua pasangan sisi dan sudut apit sama; postulat. |
| ASA | *angle-side-angle*. | Dua pasangan sudut dan satu sisi bersesuaian sama; versi apit sebagai postulat, nonapit mengikuti jumlah sudut. |
| Mediatriks dan median | Latin *medius*, tengah. | Mediatriks adalah garis tegak lurus ruas melalui titik tengahnya. Median segitiga ialah ruas dari titik sudut ke titik tengah sisi lawan. |
| Pusat lingkaran dalam (*incenter*) | Latin *in*, di dalam dan *centrum*. | Perpotongan garis bagi sudut dalam segitiga. |
| Lingkaran dalam (*incircle*) | *in* + *circulus*. | Lingkaran di dalam daerah segitiga yang menyinggung ketiga sisi. |
| Jajar genjang | Bentuk dua pasang sisi berhadapan sejajar. | Definisi, bukan semua sifat yang tampak di gambar. |
| Rasio sisi | Latin *ratio*, perbandingan. | Hubungan proporsional antara panjang, khusus segitiga 45–45 dan 30–60. |

## 2. Tiga postulat dan batasnya

![Korespondensi segitiga dan bukan kongruensi](assets/congruence-criteria.svg)

**Eksperimen dengan jangka.** Cobalah empat konstruksi berikut.

1. Buat segitiga dengan panjang sisi 5, 7, dan 9. Jika puncaknya dibuat di sisi seberang alas, kita hanya memperoleh refleksi, bukan ukuran baru.
2. Tentukan dua panjang sisi 5 dan 8 serta satu sudut $30^\circ$, tetapi jangan nyatakan letak sudut. Dapat muncul segitiga berbeda ukuran.
3. Tentukan dua sudut $48^\circ$ dan $62^\circ$ tanpa panjang sisi. Segitiga dapat diperbesar atau diperkecil sesuka hati.
4. Tambahkan panjang 4 pada konstruksi ketiga. Jika tidak dinyatakan sisi yang panjangnya 4, ukurannya masih dapat bervariasi. Tetapi jika 4 merupakan panjang sisi di antara kedua sudut yang diketahui, ukuran ditentukan.

Ini merupakan pengamatan yang memotivasi kriteria berikut, bukan pembuktian formal postulat.
     
**SSS (sisi-sisi-sisi).** Jika tiga pasang sisi bersesuaian sama panjang, dua segitiga kongruen.

Contoh: $\triangle ABC$ mempunyai $AB=4,BC=6,CA=7$, dan $\triangle XYZ$ mempunyai $XY=6,YZ=7,ZX=4$. Korespondensinya $A\leftrightarrow Z$, $B\leftrightarrow X$, $C\leftrightarrow Y$. Tuliskan $\triangle ABC\cong\triangle ZXY$, bukan $\triangle ABC\cong\triangle XYZ$.

Kriteria berlaku untuk segitiga yang tidak degenerat: panjang sisi positif dan memenuhi ketaksamaan segitiga secara ketat. Tripel panjang yang mustahil tidak menentukan segitiga yang dapat dikongruenkan.
     
**SAS (sisi-sudut-sisi).** Jika dua pasang sisi dan sudut di antara kedua sisi tersebut bersesuaian sama, kedua segitiga kongruen. Contoh: $AB=PQ,AC=PR$, dan $\angle A=\angle P$. Sudut di $A$ adalah sudut apit dari $AB$ dan $AC$.

Sudut di $B$ bukan sudut apit dari kedua sisi itu. Kriteria SSA (dua sisi dan satu sudut bukan sudut apit) tidak cukup secara umum.

**Contoh penyangkal SSA.** Letakkan $A=(0,0)$, sinar $AB$ mendatar positif, dan sinar $AC$ membentuk sudut $30^\circ$ dengan $AB$. Ambil $AC=8$. Menggunakan segitiga khusus yang akan dibuktikan di §5, diperoleh $C=(4\sqrt3,4)$.

Cari titik $B=(x,0)$ dengan $BC=5$. Rumus jarak memberi

```math
(x-4\sqrt3)^2+16=25.
```

Jadi

```math
x=4\sqrt3\pm3.
```

Kedua solusi positif dan berbeda. Kedua segitiga mempunyai $AC=8$, $BC=5$, dan sudut di $A$ sebesar $30^\circ$, tetapi panjang $AB$ berbeda.

Sebagian data SSA menentukan satu solusi, misalnya hipotenusa dan satu kaki pada segitiga siku-siku. Sebagian data menghasilkan nol atau dua solusi. Karena itu, jangan mengganti SAS dengan SSA tanpa pembuktian tambahan.
     
**ASA (sudut-sisi-sudut).** Jika dua pasangan sudut dan sisi apit yang bersesuaian sama, kedua segitiga kongruen.

Jika sisi yang diketahui bukan sisi apit kedua sudut, kita dapat menggunakan jumlah sudut dalam segitiga $180^\circ$ untuk memperoleh sudut ketiga. Pilih dua sudut yang mengapit sisi yang diketahui, lalu gunakan ASA. Dengan demikian AAS (sudut-sudut-sisi) adalah akibat ASA.

Contoh: $\angle A=42^\circ$, $\angle B=73^\circ$, dan $AC=9$. Sudut $C$ adalah $65^\circ$. Kini sisi $AC$ diapit oleh sudut $A$ dan $C$.
     
**Batas kriteria.** AAA hanya menentukan sudut, bukan ukuran. Segitiga sama sisi dengan sisi 3 dan dengan sisi 5 sama-sama mempunyai tiga sudut $60^\circ$, tetapi tidak kongruen.

Panjang satu sisi juga harus dihubungkan dengan korespondensi yang benar. Dua segitiga $30$–$60$–$90$ dapat sama-sama memiliki suatu sisi panjang 6, tetapi pada segitiga pertama sisi itu terpendek dan pada segitiga kedua merupakan hipotenusa. Ukurannya tidak sama.

Untuk segitiga siku-siku, beberapa kriteria khusus dapat diturunkan:

- Dua kaki bersesuaian sama: gunakan SAS dengan sudut siku-siku sebagai sudut apit.
- Hipotenusa dan satu kaki bersesuaian sama: gunakan Pythagoras untuk mendapatkan kaki lain, lalu SSS.
- Satu sisi dan satu sudut lancip yang bersesuaian sama: gunakan ASA karena sudut siku-siku juga diketahui.

Jika hanya dikatakan bahwa dua sisi segitiga siku-siku panjangnya 2 dan 3 tanpa menyebut hipotenusa, ada dua kemungkinan. Keduanya dapat menjadi kaki sehingga hipotenusa $\sqrt{13}$; atau 3 merupakan hipotenusa dan 2 merupakan kaki, sehingga kaki lain $\sqrt5$. Panjang 2 tidak dapat menjadi hipotenusa yang lebih pendek dari sisi 3.

## 3. Menulis bukti

Cara menulis bukti kongruensi secara sistematis:

1. Tentukan tujuan.
2. Pisahkan fakta yang diberikan dari fakta hasil deduksi.
3. Tulis pasangan titik sudut dengan urutan benar.
4. Pilih kriteria yang syaratnya dapat dibuktikan.
5. Baru turunkan kesamaan sisi atau sudut yang belum diketahui.

Sisi yang sama karena dipakai kedua segitiga disebut **sisi bersama**. Kesamaan sudut bertolak belakang mengikuti teorema sudut, bukan gambar.

Contoh: ruas $PR$ dan $QS$ berpotongan di $O$ dan saling membagi dua. Maka $PO=OR$, $QO=OS$, dan $\angle POQ=\angle ROS$ karena sudut bertolak belakang. SAS memberi $\triangle POQ\cong\triangle ROS$. Jadi $PQ=RS$ dan sudut dalam berseberangan terhadap transversal $PR$ bersesuaian sama. Kesamaan sudut tersebut nantinya membuktikan kesejajaran.
     
**Garis bagi sudut.** Misalkan $M$ berada pada garis bagi sudut dalam $AOB$. Proyeksikan $M$ secara tegak lurus pada $OA$ dan $OB$, dengan kaki proyeksi $X,Y$.

Apabila $M$ bukan titik sudut, kedua proyeksi berada pada sinar terkait karena separuh sudut dalam kurang dari $90^\circ$. Kita memperoleh sudut $\angle XOM=\angle MOY$ serta $\angle OXM=\angle OYM=90^\circ$. Karena $OM$ merupakan sisi bersama, ASA (melalui AAS) memberi $\triangle OXM\cong\triangle OYM$.

Akibatnya $MX=MY$, yaitu $M$ berjarak sama dari kedua garis sisi. Jika $M=O$, kedua jaraknya nol.

Untuk sudut refleks atau jarak terhadap garis penyangga, perhatikan bahwa dua garis yang berpotongan memiliki dua garis bagi, yaitu garis bagi sudut dalam dan sudut luar.
     
**Segitiga sama kaki.** Misalkan $AB=BC$ dan $BN$ adalah garis bagi $\angle ABC$. Kita mempunyai dua sisi bersesuaian $AB=BC$, sisi bersama $BN$, dan sudut apit $\angle ABN=\angle NBC$.

SAS memberi $\triangle ABN\cong\triangle CBN$. Jadi $AN=NC$, dan $\angle ANB=\angle BNC$. Karena kedua sudut terakhir berpelurus, masing-masing berukuran $90^\circ$.

Alternatifnya, mulai dengan tinggi $BN$. Kedua segitiga siku-siku mempunyai hipotenusa sama panjang dan satu kaki bersama. Pythagoras memberikan kaki lainnya sama, sehingga SSS membuktikan bahwa $BN$ juga membagi sudut.
     
**Kebalikan teorema segitiga sama kaki.** Misalkan $\triangle PQR$ mempunyai $\angle P=\angle R$. Karena kedua sudut ini positif dan jumlah tiga sudut adalah $180^\circ$, masing-masing kurang dari $90^\circ$.

Tarik tinggi dari $Q$ menuju $PR$, dengan kaki $H$. Karena kedua sudut alas lancip, $H$ berada di interior ruas $PR$. Dua segitiga siku-siku $PHQ$ dan $RHQ$ mempunyai dua pasang sudut yang sama serta sisi bersama $QH$. ASA (melalui AAS) memberi kongruensi. Maka $PQ=RQ$.

Jika ketiga sudut sama, terapkan hasil tersebut dua kali untuk menyamakan ketiga sisi. Jadi segitiga sama sudut merupakan segitiga sama sisi.

Sebagai contoh, segitiga yang dibentuk oleh dua jari-jari lingkaran dengan sudut pusat $60^\circ$ adalah sama kaki. Dua sudut lainnya masing-masing $60^\circ$, sehingga menurut kebalikan teorema ini segitiga tersebut sama sisi.
     
Tinggi dari puncak segitiga sama kaki menghasilkan dua segitiga siku-siku yang kongruen. Maka ruas tersebut sekaligus menjadi median (ruas ke titik tengah alas), garis bagi sudut puncak, dan mediatriks alas. Pada segitiga sama sisi, sifat ini berlaku dari setiap titik sudut.

### 3.1 Model pengukuran dan alat

- **Lebar air:** anggap jarak dari $P$ ke $Q$ melintasi kolam tidak dapat diukur langsung. Pilih titik $C$ di darat dengan jalur pengukuran bebas menuju kedua titik. Perpanjang $PC$ melewati $C$ hingga titik $P'$ sehingga $CP'=CP$, dan lakukan hal serupa untuk memperoleh $Q'$. Sudut di $C$ bertolak belakang sama, sehingga SAS memberi $\triangle PCQ\cong\triangle P'CQ'$. Jarak $P'Q'=PQ$ dapat diukur jika berada di darat. Model ini memerlukan bidang datar dan jalur yang sesuai.
- **Model batang berputar Thales:** misalkan $A$ adalah pangkal batang vertikal di tanah dan $B$ ujung atasnya. Titik $D,D'$ berada pada bidang tanah horizontal melalui $A$. Dengan mempertahankan sudut pandang $\angle ABD=\angle ABD'$ saat arah pandangan diputar, kedua segitiga siku-siku mempunyai sisi bersama $BA$, sudut di $A$ siku-siku, serta sudut di $B$ yang sama. ASA memberi $AD=AD'$. Jika ketinggian tanah di titik sasaran berbeda, asumsi model ini tidak terpenuhi.
- **Garis dasar dan dua sudut:** pilih dua titik darat $X,Z$ dengan jarak $XZ$ yang diketahui. Ukur $\angle ZXY$ dan $\angle XZY$ terhadap titik jauh $Y$. Bentuk dua sinar dengan sudut yang bersesuaian pada sisi lain $XZ$, hingga bertemu di $Y'$. ASA menjamin $XY'=XY$ dan $ZY'=ZY$. Dibutuhkan dua garis pandang yang berbeda dan tidak sejajar, serta garis dasar yang dapat diukur. Ini adalah model pengukuran geometri ideal.
- **Mekanisme engsel:** dua batang berpotongan di H. Pada tiap batang, H merupakan titik tengah antara kedua ujung. Melalui SAS, segitiga di atas dan bawah H kongruen. Sudut dalam berseberangan kemudian membuktikan garis penghubung ujung atas sejajar garis penghubung ujung bawah. Jika garis bawah horizontal, garis atas juga horizontal. Engsel papan setrika dan rahang penjepit sejajar menggambarkan geometri ini, dengan mengabaikan kelonggaran dan deformasi nyata.

### 3.2 Model area orbit diskret

R8 hlm. 186–188 mengadaptasi argumen geometri Newton melalui Richard Feynman, *The Character of Physical Law* (MIT Press). Kita gunakan model langkah dengan selang waktu sama. Misalkan $S=(0,0)$ pusat, $P_0$ posisi awal, dan $P_1$ posisi berikutnya.

Jika geraknya tetap, prediksi posisi selanjutnya adalah

```math
P_2^*=P_1+(P_1-P_0).
```

Titik $P_0,P_1,P_2^*$ segaris, dan $P_0P_1=P_1P_2^*$. Segitiga $SP_0P_1$ dan $SP_1P_2^*$ mempunyai alas dengan panjang sama pada satu garis. Tinggi dari $S$ terhadap garis itu juga sama. Maka luas kedua segitiga sama.

Dalam model gaya sentral dengan pendekatan impuls di $P_1$, perpindahan tambahan dari $P_2^*$ ke $P_2$ sejajar $SP_1$. Ini tidak mengubah tinggi terhadap garis $SP_1$, sehingga luas $SP_1P_2$ sama dengan luas $SP_1P_2^*$.

Contoh $P_0=(0,2),P_1=(3,2),P_2^*=(6,2)$. Luas langkah pertama adalah 3 dan luas prediksi langkah kedua juga 3. Jika $P_2=P_2^*-P_1=(3,0)$, luas langkah kedua tetap 3.

Argumen tersebut membuktikan kesamaan luas pada model segitiga diskret. Limit langkah kecil dan lintasan kontinu belum kita buktikan. Kita juga tidak menyatakan bahwa gaya selalu menentukan arah gerak; model memisahkan gerak tanpa perubahan kecepatan dari perpindahan tambahan sejajar arah pusat.

## 4. Aplikasi parallelogram, rhombus dan incircle

![Diagonal membagi dua dan garis bisektor](assets/congruent-applications.svg)

Misalkan $ABCD$ sebuah jajargenjang sederhana. Tarik diagonal $AC$. Karena $AB\parallel DC$ dan $AD\parallel BC$, dua pasang sudut dalam berseberangan terhadap $AC$ sama. Sisi $AC$ merupakan sisi bersama. Dengan ASA, $\triangle ABC\cong\triangle CDA$.

Jadi $AB=CD$ dan $BC=DA$. Luas kedua segitiga adalah $bh/2$, dengan alas bersesuaian $AB,CD$ dan tinggi $h$ yang sama. Luas jajargenjang adalah

```math
A=2\cdot\frac{bh}{2}=bh.
```

Ini membuktikan R8 Teorema 7-1 dan 7-2.

**Alternatif potong-pindah.** Andaikan $AB$ horizontal dan sisi $DC$ bergeser mendatar sejauh $p$, dengan $0\le p\le AB$. Proyeksikan $D$ dan $C$ ke garis $AB$, menghasilkan $M,N$. Segitiga siku-siku $ADM$ dan $BCN$ mempunyai kaki $DM=CN=h$ dan $AM=BN=p$, sehingga kongruen secara SAS.

Luas daerah $MBCD$ ditambah $ADM$ (jajargenjang) sama dengan luas $MBCD$ ditambah $BCN$ (persegi panjang $MNCD$). Jika pergeseran negatif, cerminkan konstruksinya. Pergeseran yang melebihi panjang alas membutuhkan pembagian tambahan, tetapi bukti melalui diagonal selalu berlaku.
     
**Diagonal saling membagi dua.** Misalkan $O$ titik perpotongan diagonal $AC$ dan $BD$ pada jajargenjang. Karena $AB=CD$ dan sudut dalam berseberangan $\angle BAO=\angle DCO$, $\angle ABO=\angle CDO$, ASA memberi $\triangle AOB\cong\triangle COD$. Maka $AO=CO$ dan $BO=DO$.

**Kebalikannya.** Jika diagonal suatu segiempat saling membagi dua, SAS memberi $\triangle AOB\cong\triangle COD$, dari kedua pasangan bagian diagonal dan sudut bertolak belakang. Kesamaan sudut dalam berseberangan memberi $AB\parallel CD$. Ulangi argumen untuk $\triangle AOD\cong\triangle COB$ agar memperoleh $AD\parallel CB$. Jadi segiempat tersebut merupakan jajargenjang.
     
**Kebalikan: dua pasang sisi lawan sama panjang.** Anggap segiempat cembung $ABCD$ dengan $AB=CD$ dan $AD=BC$. Pilih diagonal $AC$. SSS memberi $\triangle ABC\cong\triangle CDA$. Karena $B,D$ berada di sisi berlainan garis $AC$, kesamaan sudut dalam berseberangan membuktikan bahwa dua pasang sisi lawan sejajar.

Kecembungan memastikan susunan titik yang dibutuhkan dan merupakan konvensi R8 Bab 6. Untuk bangun cekung, posisi titik terhadap diagonal harus dianalisis secara terpisah; jangan membaca sudut dalam berseberangan langsung dari gambar cembung.

**Kebalikan: satu pasang sisi lawan sama panjang sekaligus sejajar.** Jika $AB=CD$ dan $AB\parallel CD$, pilih diagonal $AC$. Sudut apit dalam berseberangan sama, $AC$ merupakan sisi bersama, sehingga SAS memberi kongruensi. Kesamaan pasangan sudut dalam berseberangan yang lain membuktikan $AD\parallel BC$.
     
Pada belah ketupat, keempat sisi sama. Diagonal $AC$ membagi bangun menjadi dua segitiga kongruen karena SSS. Akibatnya $\angle BAC=\angle CAD$ dan $\angle BCA=\angle ACD$. Hal serupa berlaku untuk diagonal $BD$. Jadi kedua diagonal membagi sudut pada titik ujung masing-masing. Ketegaklurusan serta sifat saling membagi dua diperoleh dari mediatriks.

**Kebalikannya.** Misalkan diagonal $AC$ pada jajargenjang membagi sudut di $A$ menjadi dua bagian sama. Maka $\angle BAC=\angle CAD$. Karena $AD\parallel BC$, berlaku $\angle CAD=\angle BCA$. Jadi $\angle BAC=\angle BCA$.

Kebalikan teorema segitiga sama kaki memberi $BC=BA$. Sisi-sisi yang berhadapan pada jajargenjang juga sama, sehingga keempat sisi sama. Maka bangun tersebut adalah belah ketupat.
     
Misalkan segiempat $XYZW$ dengan diagonal $XZ$ dan $YW$ berpotongan. Diagonal $XZ$ merupakan garis bagi sudut di $X$ dan $Z$. Jadi $\angle YXZ=\angle ZXW$ serta $\angle YZX=\angle XZW$, dan $XZ$ adalah sisi bersama.

ASA memberi $\triangle XYZ\cong\triangle XWZ$. Akibatnya $XY=XW$ dan $ZY=ZW$. Kedua titik $X,Z$ berada pada mediatriks $YW$. Garis $XZ$ merupakan mediatriks tersebut, sehingga titik perpotongan $O$ adalah titik tengah $YW$. Ini contoh pembuktian dua tahap: kongruensi, kemudian mediatriks.
     
**Contoh dengan perpanjangan jajargenjang.** Titik $E,C,B,F$ membentuk jajargenjang dalam urutan tersebut. Titik $D,C,B$ segaris, berurutan $D$–$C$–$B$, sedangkan $E,F,A$ segaris dengan urutan $E$–$F$–$A$. Diberikan $\angle EDC=\angle FAB$.

Karena $EF\parallel CB$ dan $EC\parallel FB$, serta sinar $CD$ berlawanan dengan $CB$ dan sinar $FA$ berlawanan dengan $FE$, sudut $\angle ECD=\angle BFA$. Sisi $EC=BF$ karena keduanya sisi berhadapan.

Dua pasang sudut dan satu sisi bersesuaian sama, sehingga ASA (melalui AAS) memberi $\triangle EDC\cong\triangle BAF$. Korespondensi yang benar adalah $E\leftrightarrow B$, $D\leftrightarrow A$, $C\leftrightarrow F$.

### 4.1 Bisektor dan lingkar dalam

**Kebalikan teorema garis bagi sudut.** Titik $I$ berada dalam interior sudut $PQR$ yang besarnya kurang dari $180^\circ$, dan berjarak sama dari garis penyangga $PQ$ serta $QR$. Kita akan membuktikan $QI$ membagi sudut tersebut.

Tarik proyeksi tegak lurus dari $I$ menuju kedua garis, dengan kaki $X,Y$. Jika sudut tumpul, mula-mula kaki proyeksi mungkin berada pada perpanjangan salah satu sinar.

Untuk $I\ne Q$ dan $X,Y\ne Q$, segitiga siku-siku $QIX$ dan $QIY$ mempunyai hipotenusa bersama $QI$ serta kaki $IX=IY$. Pythagoras memberi kaki lain yang sama panjang, sehingga SSS memberi kongruensi. Jadi sudut lancip antara $QI$ dan masing-masing garis penyangga sama.

Jika salah satu kaki berada di perpanjangan arah negatif, sudut interior terhadap sinar terkait merupakan suplementer sudut lancip itu. Jumlah kedua sudut akan menjadi $180^\circ$, bertentangan dengan asumsi sudut awal kurang dari $180^\circ$. Maka kedua kaki berada pada sinar masing-masing, sehingga kedua sudut dalam sama.

Jika $X=Q$, maka $IX=QI$. Kesamaan jarak memaksa $Y=Q$ juga. Kedua garis harus tegak lurus $QI$; sinar-sinar tersebut lalu berimpit atau berlawanan, bukan sudut dalam yang tidak degenerat. Kasus itu tidak terjadi bagi $I$ di interior sudut yang dimaksud.

Arah langsung telah dibuktikan pada §3.
     
**Titik perpotongan tiga garis bagi sudut dalam.** Dalam segitiga $ABC$, garis bagi sudut $A$ memotong ruas sisi lawan $BC$ di suatu titik interior $M$. Ini karena sinarnya terletak di antara $AB,AC$ dan daerah segitiga cembung.

Sinar garis bagi sudut $B$ menuju sisi $AC$ memotong ruas $AM$. Alasannya, kedua ujung ruas garis bagi tersebut berada di sisi yang berbeda dari garis penyangga $AM$. Misalkan titik potongnya $I$, yang berada di dalam segitiga.

Menurut teorema garis bagi sudut,

```math
d(I,AB)=d(I,AC),\qquad d(I,AB)=d(I,BC).
```

Jadi $d(I,AC)=d(I,BC)$. Kebalikan teorema pada sudut $C$ memastikan bahwa $I$ juga terletak pada garis bagi sudut dalam $C$. Ketiga garis bagi bertemu di $I$.

Karena $I$ interior, jarak bersama ke ketiga garis sisi positif. Sebut jarak itu $r$. Lingkaran berpusat $I$ berjari-jari $r$ menyinggung masing-masing garis sisi.

Kaki proyeksi pada $AB$ terletak pada sinar $AB$ dan sinar $BA$, karena $I$ berada pada garis bagi sudut $A$ dan $B$. Maka kaki tersebut berada pada ruas $AB$. Dengan alasan yang sama, titik singgung pada sisi lain berada pada ruasnya masing-masing.

Cakram berada di dalam daerah segitiga karena tersimpan dalam ketiga setengah bidang yang membatasinya. Lingkaran lain yang berada di dalam segitiga dan menyinggung ketiga sisi harus mempunyai pusat yang berjarak sama dari semua sisi. Pusat itu harus terletak pada ketiga garis bagi sudut dalam, yaitu $I$. Jadi lingkaran dalam unik. Lingkaran singgung luar tidak termasuk definisi ini.
     
**Segitiga medial.** Misalkan $ABC$ sama sisi dengan panjang sisi $s$, dan $D,E,F$ adalah titik tengah $BC,CA,AB$.

Segitiga $AEF,BFD,CDE$ masing-masing mempunyai dua sisi panjang $s/2$ dan sudut apit $60^\circ$. SAS memberi kongruensi. Setiap segitiga juga sama sisi, karena mempunyai dua sisi sama panjang dan sudut puncak $60^\circ$. Maka $DE=EF=FD=s/2$, sehingga segitiga medial $DEF$ beraturan.
     
**Menyalin sudut dengan jangka.** Misalkan $O$ titik sudut awal. Busur berjari-jari $r$ berpusat di $O$ memotong kedua sinar di $S,T$.

Buat sinar baru dari $P$ dan ambil $Q$ sejauh $r$ dari $P$. Dengan jangka berpusat $Q$ dan berjari-jari $ST$, potong busur berpusat $P$ berjari-jari $r$ di titik $R$ pada sisi yang dipilih.

Sekarang $OS=PQ=r$, $OT=PR=r$, dan $ST=QR$. SSS memberi $\triangle OST\cong\triangle PQR$, sehingga sudut di $O$ sama dengan sudut di $P$. Untuk sudut luar atau nol, sesuaikan konvensi arah yang telah dibahas sebelumnya.

## 5. Segitiga khusus

![Dua pola segitiga khusus](assets/special-triangles.svg)

### 5.1 45–45–90
Jika satu sudut lancip berukuran $45^\circ$, sudut lancip lainnya juga $45^\circ$. Kebalikan teorema segitiga sama kaki memastikan kedua kakinya sama.

Misalkan panjang kaki $a$ dan hipotenusa $h$. Pythagoras memberi

```math
h^2=2a^2,\qquad h=a\sqrt2.
```

Rasionya $1:1:\sqrt2$ untuk kaki pertama, kaki kedua, dan hipotenusa.

Jika hipotenusa 10, tiap kaki $10/\sqrt2=5\sqrt2$, keliling $10+10\sqrt2$, dan luas $(5\sqrt2)^2/2=25$.

Sebaliknya, segitiga siku-siku yang memiliki dua kaki sama panjang selalu mempunyai dua sudut lancip $45^\circ$.

### 5.2 30–60–90
Ambil segitiga $ABC$ siku-siku di $B$, dengan $\angle A=30^\circ$ dan $\angle C=60^\circ$. Perpanjang $CB$ melewati $B$ hingga $C'$ dengan $BC'=BC$.

Sisi $AB$ bersama, kedua kaki $BC,BC'$ sama, dan sudut apitnya siku-siku. SAS memberi $\triangle ABC\cong\triangle ABC'$. Maka $\angle C'=60^\circ$ dan $\angle C'AB=30^\circ$.

Akibatnya $\angle CAC'=60^\circ$. Segitiga $ACC'$ mempunyai tiga sudut $60^\circ$, sehingga sama sisi. Jadi $AC=CC'=2BC$.

Jika $BC=a$, maka $AC=2a$ dan Pythagoras memberi

```math
AB=\sqrt{4a^2-a^2}=a\sqrt3.
```

Urutkan menurut sudut di hadapan masing-masing sisi:

- $30^\circ$: kaki pendek $a$.
- $60^\circ$: kaki panjang $a\sqrt3$.
- $90^\circ$: hipotenusa $2a$.

Rasio panjang meningkat adalah $1:\sqrt3:2$. Sumber juga menulis $1:2:\sqrt3$ dengan urutan kaki pendek, hipotenusa, kaki panjang. Selalu tulis urutannya.

Contoh jika kaki panjang 12, maka $a=12/\sqrt3=4\sqrt3$ dan hipotenusa $8\sqrt3$. Secara umum kelilingnya $a(3+\sqrt3)$ dan luasnya $a^2\sqrt3/2$.
     
Contoh lingkaran berjari-jari 10 dengan sudut pusat $120^\circ$. Segitiga yang dibentuk dua jari-jari mempunyai sudut alas masing-masing $30^\circ$. Tarik tinggi dari pusat menuju tali busur. Kedua segitiga siku-siku mempunyai hipotenusa 10, tinggi 5 (di hadapan sudut $30^\circ$), dan setengah tali busur $5\sqrt3$.

Jadi tali busur panjangnya $10\sqrt3$ dan luas segitiga pusat $\frac12(10\sqrt3)(5)=25\sqrt3$.
     
**Model segitiga khusus.** Tali layang-layang lurus panjang 40 m membentuk sudut $60^\circ$ terhadap tanah datar. Tinggi relatif terhadap pangkal tali adalah $20\sqrt3$ m dan jarak mendatar 20 m. Jika sudutnya $30^\circ$, tinggi dan jarak mendatarnya bertukar nilai.

Untuk model atap yang membentuk $60^\circ$ terhadap lantai, dinding setinggi 2,4 m membutuhkan jarak mendatar dari tepi $2.4/\sqrt3=0.8\sqrt3$ m. Jika lebar total lantai 6 m dan atap simetris, ruang mendatar di tengah adalah $6-1.6\sqrt3$ m. Rumus memerlukan ruang positif dan bentuk atap ideal.
     
**Trapesium 1.** Panjang alas atas 8. Kaki kiri sepanjang 6 membentuk sudut $60^\circ$ terhadap horizontal.

Tinggi trapesium $3\sqrt3$ dan pergeseran mendatar kaki kiri 3. Jika kaki kanan membentuk $45^\circ$, pergeseran mendatarnya juga $3\sqrt3$, karena kedua alas sejajar dan tingginya sama.

Asumsikan kedua kaki melebar ke bawah. Alas bawah $11+3\sqrt3$, sehingga luas

```math
\frac12(19+3\sqrt3)(3\sqrt3)=\frac{57\sqrt3+27}{2}.
```

Jika kaki mengarah ke dalam, pergeseran mendatar harus dikurangi, bukan ditambahkan.

**Trapesium 2.** Alas bawah panjang 8, dua sudut atas $45^\circ$, dan kaki miring kanan panjang $4\sqrt2$. Tingginya 4, kedua pergeseran mendatarnya 4, dan alas atas 16. Luasnya $\frac12(8+16)4=48$.

**Gabungan segitiga.** Ambil $J=(0,0), Y=(14,0), B=(7,7)$ dan $O=(3,3)$ pada ruas $JB$. Arah $BO$ sejajar $(-1,-1)$, sedangkan arah $BY$ searah $(7,-7)$. Kedua arah tegak lurus karena gradiennya 1 dan -1, atau kelak dapat diperiksa dengan hasil kali titik. Tinggi dari $O$ ke alas $JY$ adalah 3, sehingga luas $\triangle JOY=21$. Panjang diagonal bukan tinggi tegak lurus.
     
Untuk jajargenjang beralas $s=9$ dan tinggi $h=5\sqrt3$, luasnya $45\sqrt3$. Jika sisi miring sepanjang 10 membentuk sudut $60^\circ$, tinggi tersebut diperoleh melalui pola segitiga $30$–$60$–$90$. Bila diperlukan perpanjangan alas, gunakan proyeksi tegak lurus dan hitung pergeseran mendatar, bukan mengubah panjang sisi lawan.

Contoh gabungan: $\triangle ABC$ sama sisi, $\triangle ABD$ siku-siku di $A$, titik $C$ berada pada ruas $BD$, dan sinar $AC$ membentuk sudut $30^\circ$ dari $AD$. Karena $AB$ tegak lurus $AD$ serta $\angle BAC=60^\circ$, maka $\angle CAD=30^\circ$. Sudut di $B$ pada $\triangle ABD$ adalah $60^\circ$, sehingga sudut di $D$ adalah $30^\circ$.

Jadi pada $\triangle ACD$ kedua sudut di $A,D$ berukuran $30^\circ$. Sudut di $C$ adalah $120^\circ$, dan kebalikan teorema segitiga sama kaki memberi $AC=CD$. Karena $\triangle ABC$ sama sisi, $BC=AC=CD$.
     
Kartu ingatan: segitiga 45–45 mempunyai dua kaki sama dan hipotenusa √2 kali panjang kaki. Segitiga 30–60 mempunyai hipotenusa dua kali kaki pendek dan kaki panjang √3 kali kaki pendek. Uji dengan merekonstruksi segitiga dari rasio, jangan hanya menghafalkan angka.

Jajargenjang $QUYE$ mempunyai $Q=(0,9),U=(7,9),E=(4,0),Y=(11,0)$. Sisi $QU\parallel EY$, dan $QE\parallel UY$.

Panjang alas $EY=7$, tinggi dari $Q$ ke garis $EY=9$, sehingga luasnya 63. Sisi miring $UY=QE$ karena keduanya berhadapan, dan $QE=\sqrt{4^2+9^2}=\sqrt{97}$.

Pada jajargenjang $XMAS$, misalkan $O$ berada pada perpanjangan $XM$, $OX=3$, $OS=6$, $OS\perp OM$, dan $AS=8$. Sisi berhadapan memberi $XM=AS=8$. Tinggi dari $S$ ke garis penyangga $XM$ adalah 6, sehingga luasnya $8(6)=48$. Panjang $OX$ tidak ikut menjadi alas atau tinggi.
     
## 6. Latihan

Perhatikan syarat korespondensi dan jangan menjadikan gambar sebagai hipotesis.
1. Segitiga 45–45–90 dengan panjang kaki 2. Temukan hipotenusa, keliling, luas.

2. Segitiga 45–45–90 dengan panjang kaki 3. Temukan hipotenusa, keliling, luas.

3. Segitiga 45–45–90 dengan panjang kaki 5. Temukan hipotenusa, keliling, luas.

4. Segitiga 45–45–90 dengan panjang kaki 6. Temukan hipotenusa, keliling, luas.

5. Segitiga 45–45–90 dengan panjang kaki 8. Temukan hipotenusa, keliling, luas.

6. Segitiga 45–45–90 dengan panjang kaki 11. Temukan hipotenusa, keliling, luas.

7. Segitiga 45–45–90 dengan panjang kaki 14. Temukan hipotenusa, keliling, luas.

8. Segitiga 45–45–90 dengan panjang kaki 20. Temukan hipotenusa, keliling, luas.

9. Segitiga 45–45–90 dengan hipotenusa 3. Hitung panjang kaki dan luasnya.

10. Segitiga 45–45–90 dengan hipotenusa 6. Hitung panjang kaki dan luasnya.

11. Segitiga 45–45–90 dengan hipotenusa 9. Hitung panjang kaki dan luasnya.

12. Segitiga 45–45–90 dengan hipotenusa 10. Hitung panjang kaki dan luasnya.

13. Segitiga 45–45–90 dengan hipotenusa 12. Hitung panjang kaki dan luasnya.

14. Segitiga 45–45–90 dengan hipotenusa 16. Hitung panjang kaki dan luasnya.

15. Segitiga 30–60–90 dengan kaki pendek 1. Hitung kaki panjang, hipotenusa, dan luas.

16. Segitiga 30–60–90 dengan kaki pendek 3. Hitung kaki panjang, hipotenusa, dan luas.

17. Segitiga 30–60–90 dengan kaki pendek 4. Hitung kaki panjang, hipotenusa, dan luas.

18. Segitiga 30–60–90 dengan kaki pendek 5. Hitung kaki panjang, hipotenusa, dan luas.

19. Segitiga 30–60–90 dengan kaki pendek 7. Hitung kaki panjang, hipotenusa, dan luas.

20. Segitiga 30–60–90 dengan kaki pendek 9. Hitung kaki panjang, hipotenusa, dan luas.

21. Segitiga 30–60–90 dengan kaki pendek 12. Hitung kaki panjang, hipotenusa, dan luas.

22. Segitiga 30–60–90 dengan kaki pendek 15. Hitung kaki panjang, hipotenusa, dan luas.

23. Segitiga 30–60–90 dengan hipotenusa 5. Hitung panjang kedua kaki dan luasnya.

24. Segitiga 30–60–90 dengan hipotenusa 6. Hitung panjang kedua kaki dan luasnya.

25. Segitiga 30–60–90 dengan hipotenusa 8. Hitung panjang kedua kaki dan luasnya.

26. Segitiga 30–60–90 dengan hipotenusa 10. Hitung panjang kedua kaki dan luasnya.

27. Segitiga 30–60–90 dengan hipotenusa 15. Hitung panjang kedua kaki dan luasnya.

28. Segitiga 30–60–90 dengan hipotenusa 18. Hitung panjang kedua kaki dan luasnya.

29. Segitiga 30–60–90 dengan kaki panjang 3. Hitung kaki pendek dan hipotenusanya.

30. Segitiga 30–60–90 dengan kaki panjang 6. Hitung kaki pendek dan hipotenusanya.

31. Segitiga 30–60–90 dengan kaki panjang 9. Hitung kaki pendek dan hipotenusanya.

32. Segitiga 30–60–90 dengan kaki panjang 12. Hitung kaki pendek dan hipotenusanya.

33. Segitiga 30–60–90 dengan kaki panjang 15. Hitung kaki pendek dan hipotenusanya.

34. Lingkaran jari-jari 2, sudut pusat 120°. Hitung luas segitiga yang dibentuk oleh kedua jari-jari.

35. Lingkaran jari-jari 4, sudut pusat 120°. Hitung luas segitiga yang dibentuk oleh kedua jari-jari.

36. Lingkaran jari-jari 6, sudut pusat 120°. Hitung luas segitiga yang dibentuk oleh kedua jari-jari.

37. Lingkaran jari-jari 8, sudut pusat 120°. Hitung luas segitiga yang dibentuk oleh kedua jari-jari.

38. Lingkaran jari-jari 10, sudut pusat 120°. Hitung luas segitiga yang dibentuk oleh kedua jari-jari.

39. Lingkaran jari-jari 12, sudut pusat 120°. Hitung luas segitiga yang dibentuk oleh kedua jari-jari.

40. Tali layang ideal 20 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

41. Tali layang ideal 24 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

42. Tali layang ideal 30 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

43. Tali layang ideal 40 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

44. Tali layang ideal 50 m membentuk60° terhadap tanah. Tinggi relatif pangkal dan horizontal?

45. Atap miring 60°, tinggi dinding 2, lebar dasar 6. Pergeseran dan lebar tengah?

46. Atap miring 60°, tinggi dinding 3, lebar dasar 8. Pergeseran dan lebar tengah?

47. Atap miring 60°, tinggi dinding 4, lebar dasar 10. Pergeseran dan lebar tengah?

48. Atap miring 60°, tinggi dinding 3, lebar dasar 12. Pergeseran dan lebar tengah?

49. Trapesium simetris alas atas b=6, kedua kaki miring panjang 4 melebar ke bawah pada45°. Tinggi dan luas?

50. Trapesium simetris alas atas b=10, kedua kaki miring panjang 6 melebar ke bawah pada45°. Tinggi dan luas?

51. Trapesium simetris alas atas b=8, kedua kaki miring panjang 8 melebar ke bawah pada45°. Tinggi dan luas?

52. Trapesium simetris alas atas b=12, kedua kaki miring panjang 5 melebar ke bawah pada45°. Tinggi dan luas?

53. Trapesium alas atas 4, kaki kiri panjang 6 pada60°, kaki kanan45° ke luar. Luas?

54. Trapesium alas atas 5, kaki kiri panjang 8 pada60°, kaki kanan45° ke luar. Luas?

55. Trapesium alas atas 10, kaki kiri panjang 4 pada60°, kaki kanan45° ke luar. Luas?

56. Trapesium alas atas 8, kaki kiri panjang 10 pada60°, kaki kanan45° ke luar. Luas?

57. Jajargenjang alas 7, tinggi 5 (bisa jatuh pada perpanjangan alas). Luas?

58. Jajargenjang alas 9, tinggi 6 (bisa jatuh pada perpanjangan alas). Luas?

59. Jajargenjang alas 12, tinggi 8 (bisa jatuh pada perpanjangan alas). Luas?

60. Jajargenjang alas 4, tinggi 3 (bisa jatuh pada perpanjangan alas). Luas?

61. Jajargenjang alas 8, tinggi 14 (bisa jatuh pada perpanjangan alas). Luas?

62. Jika ΔABC≅ΔDEF, tulis enam kesamaan dan dua kesamaan tambahan.

63. AB=ZX,BC=XY,CA=YZ. Pemetaan SSS yang dijamin?

64. AB=XY,AC=XZ,∠B=∠Y. Cukup?

65. ∠A=∠X,∠B=∠Y,∠C=∠Z. Cukup?

66. ∠A=∠X,∠B=∠Y,AC=XZ. Cukup?

67. ∠B=∠Y,∠C=∠Z,BC=XZ. Cukup dalam urutan?

68. BC=ZY,CA=YX,∠C=∠Y. Korespondensi?

69. Buat contoh penyangkal SSA numerik.

70. Dua sudut 45 dan70 serta satu sisi panjang9 tanpa posisi yang ditentukan. Mengapa belum cukup?

71. Segitiga siku-siku mempunyai dua sisi panjang4 dan5, berapa bentuk nonkongruen?

72. Buktikan segitiga siku-siku satu kaki dan hipotenusa sama memberi kongruen.

73. Buktikan segitiga siku-siku satu sudut lancip bersesuaian dan satu sisi bersesuaian cukup.

74. Dua diagonal saling membagi dua di H. Buktikan segitiga berhadapan kongruen.

75. Buktikan titik pada dalam garis bagi sama jarak ke sisi.

76. Buktikan kebalikan jika titik interior sudut dan jarak ke dua penyangga sama.

77. Buktikan sama kaki tinggi puncak membagi sudut dengan kongruensi.

78. Buktikan kebalikan sama kaki dari sama alas sudut-sudut.

79. Buktikan equiangular segitiga sama sisi.

80. Survey kolam: refleksi melalui titik C untuk P,Q pada garis CP,CQ. Mengapa jarak salinan sama?

81. Rod vertikal AB, titik D dan D' di permukaan tanah horizontal, sudut ABD=ABD'. Buktikan AD=AD'.

82. Dua titik baseline X,Z, sinar sightline ke Y dan ke Y' direproduksi sudutnya. Bukti?

83. Engsel dua batang di titik tengah menghasilkan rahang atas/bawah sejajar. Jelaskan.

84. Model orbit diskret: mengapa perpindahan akhir sejajar sisi S–P1 tidak mengubah swept segitiga luas?

85. Buktikan sisi berhadapan jajargenjang sama.

86. Buktikan luas jajargenjang dua cara.

87. Buktikan diagonal jajargenjang membagi dua dan kebalikan.

88. Jika satu pair sisi-sisi berhadapan sejajar dan sama, buktikan jajargenjang.

89. Jika sisi-sisi berhadapan sama pada cembung quadrilateral, buktikan jajargenjang.

90. Buktikan diagonal rhombus garis bagi sudut dan tegak lurus.

91. Diagonal satu jajargenjang membagi sudut titik sudut A. Cukup rhombus?

92. Kedua garis bagi dalam A,B meet I; buktikan I pada C.

93. Buktikan lingkaran dalam ada dan unik.

94. Apa yang salah jika memakai excenter dalam bukti lingkaran dalam?

95. Buktikan medial segitiga dari sama sisi ABC juga sama sisi.

96. Pada dua segitiga YXZ dan WXZ, sudut X dan Z masing-masing dibagi diagonal XZ. Buktikan sumbu YW.

97. Konfigurasi E–C–B–F jajargenjang, D–C–B dan E–F–A segaris, sudut EDC=FAB. Buktikan segitiga luar kongruen.

98. Buktikan copying sudut dengan SSS.

99. Derive 30–60–90 dari mirror di kaki yang pendek.

100. Derive 45–45–90 dari kebalikan sama kaki.

101. Jika segitiga siku-siku sisi 4,4,4√2 dan segitiga lain right dengan satu kaki4 dan acute45, kongruen?

102. Roof pitch60, sidewalls tinggi 3, floor width6. Jarak tepi dan lebar ruang?

103. Trapesium kaki 6 dan6, masing-masing angle45 terhadap horizontal, bawah base6, melebar ke atas. Luas?

104. J=(0,0),Y=(14,0),B=(7,7),O=(3,3). Cari luas JOY.

105. ABC sama sisi, C∈BD, ABD right at A, sudut CAD30°. Buktikan BC=CD.

106. Jajargenjang Q=(0,9),U=(7,9),E=(4,0),Y=(11,0) (order Q,U,Y,E). Luas and UY?

107. O on extension of XM, OS tegak lurus OM, OS=6, AS=8 in jajargenjang XMAS. Luas?

108. Tentukan perbedaan panjang sisi berhadapan angle30 dan60 pada segitiga siku-siku hipotenusa 14.

## 7. Evaluasi mandiri

1. Segitiga 45–45–90 dengan panjang kaki 4. Luas dan hipotenusa?

2. Segitiga 45–45–90 dengan panjang kaki 7. Luas dan hipotenusa?

3. Segitiga 45–45–90 dengan panjang kaki 11. Luas dan hipotenusa?

4. 30–60–90 kaki terpendek 3. Kaki lainnya dan hipotenusa?

5. 30–60–90 kaki terpendek 6. Kaki lainnya dan hipotenusa?

6. 30–60–90 kaki terpendek 9. Kaki lainnya dan hipotenusa?

7. Segitiga 30–60–90 dengan hipotenusa 8, luas?

8. Segitiga 30–60–90 dengan hipotenusa 14, luas?

9. SSS: AB=YZ, BC=ZX, CA=XY. Urutan kongruen?

10. SSA cukup? Buat contoh.

11. SAS: AB=XY,AC=XZ,∠A=∠X. Simpulan?

12. Dua segitiga siku-siku satu hipotenusa sama dan bersesuaian acute sudut sama. Mengapa kongruen?

13. Buktikan kebalikan same alas sudut-sudut → sama kaki.

14. Buktikan sisi-sisi berhadapan jajargenjang sama.

15. Buktikan diagonal titik tengah ⇒ jajargenjang.

16. Buktikan satu diagonal bisects sudut jajargenjang ⇒ rhombus.

17. Buktikan pusat lingkaran dalam exists and unique.

18. Buktikan lingkaran dalam tangen pada segment, bukan sekadar garis-garis.

19. Survey dua sinar-sinar menyalin baseline sudut-sudut, apa test?

20. Model engsel: mengapa top horizontal jika bottom horizontal?

21. Trapezoid base8 dan16, height4. Luas?

22. Lingkaran radius6 central 120°, tali busur dan luas segitiga pusat?

23. Derive rumus hipotenusa 2a tidak memakai trig.

24. Kaki panjang30–60 adalah9, cari pendek/hipotenusa.

25. Model sama-luas orbit diskret: apakah membuktikan hukum kontinu?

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

34. Tinggi 1, tali busur $2\sqrt3$; luas $1\sqrt3$.

35. Tinggi 2, tali busur $4\sqrt3$; luas $4\sqrt3$.

36. Tinggi 3, tali busur $6\sqrt3$; luas $9\sqrt3$.

37. Tinggi 4, tali busur $8\sqrt3$; luas $16\sqrt3$.

38. Tinggi 5, tali busur $10\sqrt3$; luas $25\sqrt3$.

39. Tinggi 6, tali busur $12\sqrt3$; luas $36\sqrt3$.

40. $10\sqrt3$ dan 10 m.

41. $12\sqrt3$ dan 12 m.

42. $15\sqrt3$ dan 15 m.

43. $20\sqrt3$ dan 20 m.

44. $25\sqrt3$ dan 25 m.

45. Pergeseran $\frac{2}{3}\sqrt3$ di tiap sisi, lebar $6-\frac{4}{3}\sqrt3$.

46. Pergeseran $1\sqrt3$ di tiap sisi, lebar $8-2\sqrt3$.

47. Pergeseran $\frac{4}{3}\sqrt3$ di tiap sisi, lebar $10-\frac{8}{3}\sqrt3$.

48. Pergeseran $1\sqrt3$ di tiap sisi, lebar $12-2\sqrt3$.

49. $h=2\sqrt2$, bawah $6+4\sqrt2$; luas $12\sqrt2+8$.

50. $h=3\sqrt2$, bawah $10+6\sqrt2$; luas $30\sqrt2+18$.

51. $h=4\sqrt2$, bawah $8+8\sqrt2$; luas $32\sqrt2+32$.

52. $h=\frac{5}{2}\sqrt2$, bawah $12+5\sqrt2$; luas $30\sqrt2+\frac{25}{2}$.

53. $h=3\sqrt3$, pergeseran kiri 3, kanan h; luas $(4+\frac{3}{2}+h/2)h$.

54. $h=4\sqrt3$, pergeseran kiri 4, kanan h; luas $(5+2+h/2)h$.

55. $h=2\sqrt3$, pergeseran kiri 2, kanan h; luas $(10+1+h/2)h$.

56. $h=5\sqrt3$, pergeseran kiri 5, kanan h; luas $(8+\frac{5}{2}+h/2)h$.

57. $35$.

58. $54$.

59. $96$.

60. $12$.

61. $112$.

62. AB=DE,BC=EF,AC=DF; ∠A=D,B=E,C=F; keliling dan luas sama.

63. A↔Z,B↔X,C↔Y, jadi ΔABC≅ΔZXY.

64. Tidak umum; sudut bukan apit, SSA.

65. Tidak, AAA hanya bentuk. Contoh segitiga sisi2 dan4 sama sudut.

66. Ya, AAS mengikuti ASA karena ∠C=∠Z.

67. Tidak secara umum: BC mestinya YZ, bukan XZ. Sisi yang sama panjang tidak bersesuaian.

68. SAS C↔Y, B↔Z,A↔X. ΔABC≅ΔXZY.

69. A=(0,0),C=(4√3,4),B=(4√3±3,0); AC=8,BC=5, ∠A=30, AB berbeda.

70. Bisa memilih sisi 9 berhadapan 45 atau70, menghasilkan skala berbeda; harus menetapkan sisi bersesuaian.

71. Dua: keduanya kaki → hipotenusa√41; 5 hipotenusa dan4 kaki → kaki3.

72. Pythagoras memberi kaki lain akar unik, SSS (atau RT).

73. Sudut kanan sama, sudut lancip diketahui, ASA/AAS.

74. Dua pair bagian diagonal sama, sudut vertikal sama, SAS.

75. Dua segitiga siku-siku shared hipotenusa dan sama half-sudut; ASA.

76. HL via Pythagoras/SSS membuat sudut lancip antar penyangga sama. Jika salah satu foot berada pada perpanjangan, dua sudut interior suplementer →180 contradiction; sehingga sudut dalam sama.

77. Tinggi berada di mediatriks, dua kaki segitiga siku-siku sama, RT memberi half-sudut sama.

78. Kedua sudut alas<90; turun tinggi interior, dua segitiga siku-siku shared tinggi/sudut correspond, ASA, sisi miring sama.

79. Ulang dua kali kebalikan sama kaki.

80. Dua sisi terhadap C sama, sudut vertikal sama, SAS. Pastikan jalur ukur salinan di darat.

81. Kedua sudut A siku, BA sama, ASA.

82. XZ sisi bersama dan dua sudut bersesuaian sama → ASA.

83. SAS segitiga above/below; sama sudut dalam berseberangan → sejajar. Diperlukan engsel tepat titik tengah dan batang kaku.

84. Alas SP1 tetap, jarak tegak lurus titik ujung ke garis alas tetap; luas bh/2 sama.

85. Diagonal AC, dua pasangan dalam berseberangan sama, AC bersama, ASA → sisi-sisi berhadapan sama.

86. Dua segitiga diagonal masing-masing bh/2. Atau potong segitiga sudut dan pindah ke sisi lain menjadi persegi panjang dengan tinggi sama pada pergeseran sesuai.

87. Langsung ASA dari sisi berhadapan sama dan dua pasangan dalam berseberangan. Kebalikan SAS dari titik tengah dan vertikal sudut, sudut dalam berseberangan imply sejajar.

88. Diagonal AC, sudut dalam berseberangan sama, AC bersama, sisi berhadapan sama, SAS; another pasangan dalam berseberangan sama → sejajar.

89. Diagonal AC, SSS dua segitiga, sudut dalam berseberangan sama sehingga keduanya pasangan sejajar.

90. SSS memberi segitiga kongruen, menyamakan half sudut-sudut; masing-masing titik ujung sama jarak other diagonal titik-titik ujung memberi mediatriks.

91. Ya. Dalam berseberangan sudut dari sejajar memberi sama sudut-sudut sebuah segitiga, kebalikan sama kaki dua bersebelahan sisi-sisi sama; semua sisi sama.

92. Sama jarak ke AB,AC serta AB,BC; transitive equality → AC,BC sama → kebalikan dalam garis bagi C.

93. I perpotongan garis bagi, r=jarak tiap sisi; kaki di segmen karena garis bagi bersebelahan; tangen. Setiap pusat interior tangen ketiganya sama jarak ke sisi-sisi, hence I unique.

94. Excenter di luar dan dapat tangen pada perpanjangan sisi, tidak memenuhi lingkaran di dalam segitiga.

95. Tiga pojok segitiga SAS dengan dua sisi s/2 dan included angle60; tiap segitiga sama sisi. Dalam rusuk identik s/2.

96. ASA memberi XY=XW dan ZY=ZW; X,Z keduanya berjarak sama, maka garis XZ mediatriks.

97. EC=BF, ∠ECD=∠BFA karena arah sejajar dan suplementer yang sesuai, ∠EDC=∠FAB diberikan; ASA membuktikan ΔEDC≅ΔBAF.

98. Dua jari-jari OS,OT disalin ke PQ,PR; tali busur ST=QR dengan compass. SSS → ∠SOT=∠QPR.

99. Extend C past B with BC'=BC. Two segitiga SAS via AB and right sudut-sudut; large ACC' punya 3 angle60 sehingga sama sisi. AC=CC'=2BC; sisanya Pythagoras.

100. Dua acute angle45 sama, kaki sama; Pythagoras c=a√2.

101. Ya, pola45–45 memberi kedua kaki4 dan c=4√2; SSS atau ASA.

102. Pergeseran √3, lebar 6−2√3.

103. h=3√2, selisih alas 6√2; atas6+6√2, luas (6+3√2)3√2=18√2+18.

104. Tinggi 3, base14, area21.

105. Sudut D=30 since B=60. Segitiga ACD has sudut-sudut A,D=30; AC=CD. Since ABC sama sisi AC=BC, done.

106. Base7, height9, area63. UY=QE=√97.

107. XM=AS=8 dan OS menghasilkan tinggi 6, luas 48.

108. 7√3−7, karena kaki-kakinya 7,7√3.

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

12. Sudut siku-siku juga sama; ASA dengan sisi hipotenusa bersesuaian.

13. Tinggi interior, dua segitiga siku-siku sama sudut, tinggi bersama, ASA.

14. Diagonal AC, dalam berseberangan sudut pasangan sama, AC bersama, ASA.

15. SAS pasangan berhadapan, sudut dalam berseberangan sama menghasilkan keduanya pasangan sejajar.

16. Kesamaan sudut dalam berseberangan dan sudut hasil pembagian menunjukkan segitiga sama kaki. Sisi-sisi bertetangga sama, demikian pula sisi-sisi berhadapan.

17. Dua garis bagi sudut dalam bertemu di interior segitiga. Karena jarak ke ketiga sisi sama, kebalikan teorema garis bagi sudut memastikan titik tersebut juga berada di garis bagi ketiga. Pusat setiap lingkaran dalam harus berada di titik perpotongan yang sama.

18. Kaki proyeksi dari I ke setiap sisi terletak pada kedua sinar dari kedua ujung sisi tersebut. Karena I berada pada garis bagi sudut dalam, kaki proyeksi terletak pada ruas sisi.

19. ASA, garis dasar bersama dan dua sudut-sudut bersesuaian.

20. SAS berhadapan segitiga, sudut dalam berseberangan membuktikan kesejajaran. Hal ini bergantung pada engsel di titik tengah dan batang yang kaku.

21. 48.

22. Tali busur 6√3, tinggi 3, dan luas 9√3.

23. Refleksikan segitiga siku-siku melalui kaki yang bersebelahan dengan sudut 30°. Kedua segitiga kongruen berdasarkan SAS. Segitiga besar memiliki tiga sudut 60°, sehingga sama sisi dan panjang alasnya dua kali kaki pendek.

24. 3√3 dan6√3.

25. Tidak, model diskret menggunakan impuls sejajar arah pusat dan kesamaan luas segitiga; limit kontinu memerlukan argumen lanjutan.

## 10. Gerbang penguasaan dan sumber

Sasaran 20/25, semua soal tentang syarat SSS/ASA/SAS/SSA, pusat lingkaran dalam dan pembuktian kebalikan harus benar. Ulangi §5 untuk rasio 30–60 dan 45–45. Kredit R8 Bab 7 §§1–3 hlm.177–209. Bukti postulat melalui isometri tetap menjadi kewajiban Bab 12; selanjutnya dilatasi dan kesebangunan.
