# Bab 7.1 C dan 8.1 — Teorema lingkaran dan poligon

**Sumber:** R8 Bab 5 §3 hlm. 148–161; Bab 6 §§1–3 hlm. 162–176. Bagian ini memadukan sudut dari lingkaran dan konstruksi poligon beraturan. Bukti keliling dan luas lingkaran sendiri menunggu teori dilatasi (R8 Bab 8).

## 1. Istilah baru dan hubungan sudut

| Istilah | Asal | Definisi/status |
|---|---|---|
| Sudut pusat | Latin *centrum*, pusat. | Titik sudut terletak pada pusat lingkaran; dua sinar menuju titik keliling. |
| Sudut keliling (*inscribed angle*) | Latin *inscribere*, menulis di dalam. | Titik sudut serta dua titik yang menentukan sinarnya terletak pada lingkaran dan saling berbeda. |
| Busur (*arc*) | Latin *arcus*, bentuk lengkung. | Bagian lingkaran dibatasi dua titik, ada dua pilihan. |
| Diameter | Yunani *dia*, melintasi, *metron*, ukuran. | Tali busur yang melalui pusat, panjangnya 2r. |
| Tangen | Latin *tangere*, menyentuh. | Garis yang melalui titik P pada lingkaran dan tegak lurus jari-jari OP; sifat potong tunggal akan dibuktikan. |
| Sekan | Latin *secare*, memotong. | Garis yang memotong lingkaran di dua titik berbeda. |
| Konsentris | Latin *con*, bersama, *centrum*. | Lingkaran dengan pusat sama. |
| Siklik | Yunani *kyklos*, lingkaran. | Poligon yang seluruh titik sudutnya berada pada lingkaran yang sama. |
| Poligon | Yunani *polys*, banyak, *gōnia*, sudut. | Rantai tertutup ruas yang sederhana dan membatasi satu daerah. |
| Cembung/konveks | Latin *convexus*, melengkung ke luar. | Setiap ruas antara dua titik daerah tertutup tetap berada dalam daerah; R8 menggunakan titik-titik batas. |
| Cekung/konkaf | Latin *concavus*, berongga. | Poligon tidak cembung. |
| Beraturan | Inggris *regular*, Latin *regula*, aturan. | Semua sisi sama panjang dan semua sudut interior sama besar. |
| Apotema | *Apothem*, dari Yunani *apotithenai*, meletakkan. | Jarak tegak lurus dari pusat poligon beraturan ke salah satu sisi. |

Ambil tiga titik $P,Q,M$ berbeda pada lingkaran berpusat $O$. Ada dua busur yang menghubungkan $P$ dan $Q$. Sudut keliling $\angle PMQ$ mencegat busur $PQ$ yang **tidak memuat $M$**.

Ukuran busur dalam derajat adalah ukuran sudut pusat yang menyapu busur tersebut. Busur mayor dapat melebihi $180^\circ$. Misalnya dua busur antara titik ujung yang sama dapat berukuran $250^\circ$ dan $110^\circ$, yang jumlahnya satu putaran penuh $360^\circ$.

Ukuran busur dalam derajat tidak sama dengan panjang busur dalam meter. Pilihan titik sudut $M$ menentukan busur mana yang dicegat.
     
Eksperimen: gambar tiga lingkaran. Pilih titik M sehingga diameter melalui M berada tepat pada salah satu kaki sudut keliling, berada di antara kedua kaki, atau berada di luar sudut. Ukur sudut keliling dan sudut pusat yang menghadap busur sama. Hasilnya mendekati perbandingan 1:2. Eksperimen ini memotivasi teorema berikut, tetapi tidak menggantikan bukti.

## 2. Teorema sudut keliling (R8 5-4)

![Sudut pusat dan sudut keliling dengan tiga posisi diameter](assets/inscribed-angle.svg)

**Teorema.** $m(\angle PMQ)=\frac12 m(\widehat{PQ}_{\not\ni M})$.
     
Bukti: gambar diameter MR melalui pusat. Ada tiga konfigurasi.
     
1. **Diameter menjadi salah satu kaki sudut:** misalkan $Q=R$. Segitiga $MOP$ sama kaki karena $OM=OP=r$. Jadi $\angle MPO=\angle PMO=\alpha$. Jumlah sudut segitiga memberi $\angle MOP=180^\circ-2\alpha$. Sinar $OM$ dan $OQ$ berlawanan, sehingga $\angle POQ=180^\circ-\angle MOP=2\alpha$. Busur $PQ$ yang tidak memuat $M$ tepat merupakan busur yang dihadapinya. Jika sinar menuju $P$ yang melalui pusat, buktinya simetris.
2. **Diameter berada di dalam sudut:** apabila $P$ dan $Q$ pada sisi berbeda garis $MR$, sinar $MR$ berada di dalam $\angle PMQ$. Ukuran sudut tersebut adalah jumlah ukuran $\angle PMR$ dan $\angle RMQ$. Busur $PQ$ yang tidak memuat $M$ terdiri atas bagian $PR$ dan $RQ$ melalui $R$. Kasus pertama menunjukkan tiap sudut keliling bernilai setengah ukuran busur bagiannya. Jumlahkan kedua hasil itu. Bukti tetap berlaku ketika busur gabungan melebihi $180^\circ$.
3. **Diameter berada di luar sudut:** apabila $P,Q$ berada di sisi sama garis $MR$, salah satu sudut terhadap sinar $MR$ lebih besar. Misalkan $\angle RMQ\ge\angle RMP$. Selisih kedua sudut adalah $\angle PMQ$. Pada busur yang tidak memuat $M$, bagian $RQ$ mencakup bagian $RP$ menurut urutan titiknya. Ukuran busur $PQ$ adalah selisih keduanya. Terapkan kasus pertama pada masing-masing sudut, lalu kurangkan. Hasilnya tetap setengah ukuran busur yang dicegat.
   
P,Q,M berbeda; jika M=P atau M=Q, sudut tidak terdefinisi seperti di atas. Kasus P=Q dikeluarkan, tidak dianggap sudut pusat penuh/0 tanpa konvensi tambahan.

Contoh: jika busur $PQ$ yang tidak memuat $M$ berukuran $96^\circ$, sudut keliling $\angle PMQ=48^\circ$. Jika $M$ berpindah ke busur lawan, busur yang dicegat menjadi $264^\circ$, sehingga sudut barunya $132^\circ$, bukan $48^\circ$.

Akibat pertama: semua titik sudut $M$ pada busur yang sama antara $P,Q$ memberikan sudut keliling sama, karena semuanya menghadap busur lawan yang sama. R8 mengaitkan contoh ini dengan Apollonius.

Akibat kedua (R8 Teorema 5-5): jika $PQ$ merupakan diameter, busur yang dicegat adalah setengah lingkaran $180^\circ$. Maka sudut keliling $90^\circ$. Jadi setiap segitiga yang dibentuk oleh diameter dan satu titik lain pada keliling lingkaran adalah segitiga siku-siku.

Segiempat siklik sederhana $ABCD$ memiliki titik-titik sudut berurutan pada keliling lingkaran. Sudut di $A$ mencegat busur $BCD$, sedangkan sudut di $C$ mencegat busur $DAB$. Kedua busur itu bersama-sama membentuk lingkaran penuh $360^\circ$.

Maka $\angle A+\angle C=180^\circ$. Dengan cara yang sama, $\angle B+\angle D=180^\circ$.

Jumlah seluruh sudut tetap $360^\circ$, sebagaimana segiempat pada umumnya. Tidak berarti semua sisi sama atau semua sudut siku-siku. Jangan mengasumsikan semua segiempat sembarang bersifat siklik.

### 2.1 Dua chord berpotongan di dalam

Misalkan $P,Q,R,S$ adalah empat titik berbeda pada lingkaran, dan tali busur $PQ$ serta $RS$ berpotongan di interior lingkaran pada titik $X$.

Karena sinar $XR$ dan $XS$ berlawanan, $\angle RXP$ adalah sudut luar segitiga $PXS$ pada titik $X$. Teorema sudut luar memberi

```math
\angle RXP=\angle XPS+\angle PSX.
```

Dari $P$, sinar $PX$ menuju $Q$, sehingga $\angle XPS=\angle QPS$. Dari $S$, sinar $SX$ menuju $R$, sehingga $\angle PSX=\angle PSR$. Kedua sudut keliling tersebut menghadap busur $QS$ dan $PR$ yang sesuai. Terapkan teorema sudut keliling:

```math
m(\angle RXP)=\frac12(m(\widehat{RP})+m(\widehat{QS})).
```

Masing-masing busur tidak memuat titik sudut keliling terkait. Pasangan sudut bertolak belakang menghadap pasangan busur yang sama, sedangkan sudut tetangga menggunakan dua busur sisanya; jumlah ukuran kedua sudut tetangga $180^\circ$.

Jika $X$ adalah pusat, rumus tetap berlaku. Contoh: busur yang bersesuaian berukuran $84^\circ$ dan $46^\circ$, sehingga sudut perpotongannya $(84^\circ+46^\circ)/2=65^\circ$.

### 2.2 Dua sekan dari satu titik luar

Titik $A$ berada di luar lingkaran. Sinar pertama memotong lingkaran di $B$ (titik dekat) dan $D$ (titik jauh); sinar kedua memotong di $C$ (dekat) serta $E$ (jauh). Tarik ruas $DC$.

Sudut $\angle DCE$ adalah sudut luar segitiga $ACD$ pada titik $C$, sebab $CA$ dan $CE$ merupakan sinar berlawanan. Maka

```math
\angle DAE=\angle DCE-\angle ADC.
```

Dari $D$, sinar $DA$ juga menuju $B$, sehingga $\angle ADC=\angle BDC$. Kedua sudut keliling itu menghadap busur jauh $DE$ (tidak memuat $C$) dan busur dekat $BC$ (tidak memuat $D$). Oleh teorema sudut keliling,

```math
m(\angle A)=\frac12(m(\widehat{DE})-m(\widehat{BC})).
```

Pilih busur jauh dan busur dekat yang benar dalam susunan sekan; jangan sembarang memilih dua busur minor.

Contoh: jika busur jauh $130^\circ$ dan busur dekat $36^\circ$, sudut pada titik luar adalah $(130^\circ-36^\circ)/2=47^\circ$.

Jika kedua sinar sama, sudutnya degenerat (nol). Jika salah satunya tangen, dibutuhkan argumen tersendiri atau limit; tidak langsung memakai rumus yang mengandaikan dua titik potong berbeda pada setiap garis.

## 3. Chord dan tangen

Misalkan tali busur $AB$ berada pada jarak $d$ dari pusat lingkaran dengan jari-jari $r$. Untuk tali busur tak nol, $0\le d<r$.

Mediatriks membagi tali busur menjadi dua bagian sama. Segitiga siku-siku yang terbentuk mempunyai hipotenusa $r$, satu kaki $d$, dan kaki lainnya setengah panjang tali busur. Dari Pythagoras,

```math
AB=2\sqrt{r^2-d^2}.
```

Jika $d=0$, tali busurnya diameter dengan panjang $2r$. Jika $d=r$, hanya ada satu titik singgung; jika $d>r$, garis tidak berpotongan dengan lingkaran.

Untuk dua lingkaran konsentris berjari-jari $R>r$, tali busur lingkaran luar yang menyinggung lingkaran dalam berjarak $r$ dari pusat. Panjangnya $2\sqrt{R^2-r^2}$. Misalnya $R=13,r=5$ menghasilkan panjang 24.

**Definisi tangen pada lingkaran.** Tangen di titik $T$ adalah garis melalui $T$ yang tegak lurus jari-jari $OT$.

Untuk titik $X\ne T$ pada garis tangen, segitiga $OTX$ siku-siku. Pythagoras memberi

```math
OX^2=OT^2+TX^2>r^2.
```

Maka $X$ berada di luar lingkaran. Jadi garis tangen bertemu lingkaran hanya pada $T$.

**Kebalikan.** Misalkan sebuah garis melalui tepat satu titik lingkaran $T$. Proyeksi pusat ke garis adalah $H$. Jika $H\ne T$, maka $OH<r$. Terdapat dua titik pada garis yang berjarak $\sqrt{r^2-OH^2}>0$ dari $H$ di dua arah berlawanan; keduanya berada pada lingkaran. Ini bertentangan dengan hanya satu titik potong. Jadi $H=T$ dan garis tersebut merupakan tangen.

Sifat perpotongan tunggal ini khusus bagi lingkaran. Kita tidak menjadikannya definisi tangen untuk semua kurva:

- Garis $x=0$ memotong parabola $y=x^2$ hanya sekali, tetapi bukan tangen di titik asal.
- Garis $y=0$ merupakan tangen lokal kurva $y=x^2(x-1)$ pada $x=0$, sekaligus memotongnya pada $x=1$.
- Garis itu menyinggung kurva $y=x^2(x-1)^2$ pada dua titik.
- Sebuah garis merupakan tangen bagi dirinya sendiri pada semua titik dalam pengertian kalkulus.

Pembuktian formal melalui turunan diberikan pada Kalkulus I. Contoh ini hanya menunjukkan mengapa jumlah titik potong bukan definisi tangen yang umum.

Dari titik luar $M$, tarik tangen $MT$ ke lingkaran berpusat $O$. Segitiga $OTM$ siku-siku di $T$, sehingga

```math
MT^2=OM^2-r^2,\qquad MT=\sqrt{OM^2-r^2}.
```

Jika terdapat dua garis tangen $MT$ dan $MU$ dari titik yang sama, panjang keduanya sama karena $OM$ dan $r$ sama.

Contoh: $OM=17$ dan $r=8$ menghasilkan panjang tangen 15. Jika $M$ pada lingkaran, ada satu garis tangen di $M$. Jika $M$ di interior lingkaran, tidak ada garis tangen yang melaluinya.

Misalkan setiap sisi segiempat cembung menyinggung sebuah lingkaran di interior ruas sisi. Dari setiap titik sudut, kedua ruas tangen menuju lingkaran sama panjang.

Sebut panjang-panjang tangen dari empat titik sudut berurutan sebagai $a,b,c,d$. Keempat sisi segiempat memiliki panjang $a+b$, $b+c$, $c+d$, dan $d+a$. Jumlah panjang setiap pasangan sisi berhadapan adalah $a+b+c+d$.

Ini merupakan syarat yang diperlukan. Kita tidak langsung menyimpulkan kebalikannya untuk setiap segiempat.

Pertimbangkan lingkaran singgung luar segitiga (*excircle*) yang menyinggung tiga garis penyangga sisinya. Dua sinar dari titik $R$ menyangga lingkaran di $P,T$. Garis ketiga memotong kedua sinar di $Q,S$ sebelum titik singgung $P,T$, dan menyinggung lingkaran di $E$ yang berada antara $Q,S$.

Karena ruas tangen dari titik yang sama memiliki panjang yang sama, $QP=QE$ dan $ST=SE$. Maka keliling segitiga $RQS$ memenuhi

```math
RQ+RS+QS=(RP-QP)+(RT-ST)+(QE+ES)=RP+RT=2RP.
```

Jadi bila RP=8 cm, keliling segitiga RQS=16 cm, walau tidak tahu panjang tiap sisi. Susunan titik wajib sebagaimana dinyatakan; jika garis ketiga bersinggungan di luar ruas QS, hubungan penjumlahan/selisih harus disesuaikan.

**Tangen dan sekan yang melalui pusat.** Misalkan titik luar $M$ berjarak $d>r$ dari pusat $O$. Sekan sepanjang garis $MO$ memotong lingkaran di $Q$ (dekat) dan $R$ (jauh).

```math
MQ=d-r,\qquad MR=d+r.
```

Jika $MP$ ruas tangen, Pythagoras memberi

```math
MP^2=d^2-r^2=(d-r)(d+r)=MQ\cdot MR.
```

Ini membuktikan kasus ketika sekan melalui pusat. Teorema kuasa titik untuk sekan sembarang yang tidak melalui pusat belum kita buktikan.
     
Bentuk luas cakram dan keliling radius sembarang akan diturunkan melalui skala dan pendekatan pada bahasan dilatasi; tidak dicampurkan dengan ukuran busur dalam derajat.

## 4. Apa itu poligon?

Ambil titik-titik berbeda $P_1,\ldots,P_n$ dengan $n$ bilangan bulat dan $n\ge3$. Hubungkan berurutan hingga kembali ke $P_1$.

Poligon sederhana adalah gabungan $n$ ruas $P_1P_2,\ldots,P_nP_1$ yang hanya berpotongan pada titik ujung bersebelahan dan membatasi satu daerah. Rantai terbuka, lingkaran melengkung, rantai bercabang, bentuk dasi kupu-kupu yang bersilang sendiri, dua lintasan tertutup terpisah, dan tiga titik segaris yang tidak membatasi daerah bukanlah contoh poligon sederhana dalam definisi ini.

Untuk pembuktian sudut ketat, R8 berfokus pada poligon tanpa simpul datar tambahan yang tak diperlukan. Titik segaris pada suatu sisi dapat dipandang sebagai subdivisi sisi, bukan titik sudut baru.

Istilah *vertex* berasal dari Latin *vertex*, puncak. Poligon tiga sisi disebut segitiga. Poligon empat sisi disebut segiempat (*quadrilateral*, Latin *quattuor*, empat dan *latus*, sisi). Segi lima (*pentagon*, Yunani *pente*), segi enam (*hexagon*, *hex*), segi delapan (*octagon*, *oktō*), dan segi dua belas (*dodecagon*, *dōdeka*) dinamai menurut jumlah sisinya. Untuk jumlah sisi lain, cukup sebut poligon bersisi $n$.

![Cembung, cekung dan bukan poligon sederhana](assets/polygon-types.svg)

R8 mendefinisikan daerah cembung dengan mengambil dua titik $X,Y$ pada batasnya: seluruh ruas $XY$ harus berada di daerah tertutup.

Untuk poligon sederhana, definisi tersebut setara dengan syarat bagi semua pasangan titik pada daerah. Ambil garis melalui dua titik daerah. Karena daerah tertutup dan terbatas, terdapat titik-titik terluar dari irisannya dengan garis yang berada pada batas. Jika syarat R8 terpenuhi, seluruh ruas di antara kedua titik terluar berada dalam daerah, termasuk ruas antara dua titik awal. Kebalikannya langsung karena pasangan titik batas juga termasuk pasangan titik daerah.

Pada poligon cekung, kita dapat mencari dua titik pada kedua sisi lekukan sedemikian sehingga ruas yang menghubungkannya keluar dari daerah. Memeriksa beberapa pasangan acak yang kebetulan memenuhi syarat tidak cukup untuk membuktikan kecembungan.

Contoh: poligon dengan titik $(0,0),(4,0),(4,4),(2,1),(0,4)$ adalah cekung karena ruas yang menghubungkan $(4,4)$ dan $(0,4)$ keluar melalui lekukan. Sebaliknya, persegi panjang adalah cembung karena setiap komponen pada interpolasi antara dua titiknya tetap dalam interval koordinat persegi panjang.

Poligon cembung ketat memiliki setiap sudut interior di antara $0^\circ$ dan $180^\circ$. Poligon cekung memiliki sedikitnya satu sudut refleks lebih besar dari $180^\circ$.

Jika definisi kecembungan lemah mengizinkan titik tambahan segaris, sudut lurus $180^\circ$ dapat muncul. Rumus jumlah sudut masih dapat diterapkan dengan menghitung titik tersebut sebagai titik sudut tambahan dan memperhitungkan dekomposisi degenerat. Dalam bab ini, kita menghapus titik segaris yang tidak diperlukan agar pembuktian melalui pembagian segitiga lebih sederhana.
     
Eksperimen: ukur semua sudut dalam persegi panjang, segi lima, dan segi enam. Jumlahnya mendekati 360°, 540°, dan 720°. Untuk membuktikan rumus yang berlaku bagi seluruh n, kita memerlukan argumen umum.

## 5. Jumlah sudut interior dan eksterior

![Triangulasi kipas dan poligon beraturan](assets/polygon-fan.svg)

Untuk poligon cembung yang tidak degenerat, tarik semua diagonal dari $P_1$ menuju $P_3,\ldots,P_{n-1}$. Semua diagonal berada dalam daerah karena kecembungan.

Diagonal tersebut membagi poligon menjadi $n-2$ segitiga, yaitu $P_1P_iP_{i+1}$ untuk $i=2,\ldots,n-1$. Interior segitiga-segitiga itu tidak tumpang tindih: urutan titik pada batas memisahkan sektor-sektor di $P_1$. Gabungan semua segitiga menutup daerah poligon.

Setiap sudut poligon terurai menjadi jumlah sudut segitiga pada titik sudut yang sama. Karena jumlah sudut satu segitiga adalah $180^\circ$, jumlah seluruh sudut interior poligon adalah

```math
S_n=(n-2)180^\circ.
```

Contoh jumlah sudut dalam:

- $n=3$: $180^\circ$.
- $n=4$: $360^\circ$.
- $n=5$: $540^\circ$.
- $n=6$: $720^\circ$.
- $n=7$: $900^\circ$.
- $n=13$: $1980^\circ$.

Dari setiap titik sudut, terdapat $n-3$ diagonal karena dua titik tetangga dan titik itu sendiri tidak menghasilkan diagonal. Jika seluruh titik sudut dihitung, setiap diagonal tercatat dua kali. Jadi jumlah diagonal adalah $n(n-3)/2$.

Jika jumlah sudut $S$ diketahui, selesaikan $n=S/180+2$. Hasilnya harus merupakan bilangan bulat minimal 3. Tidak semua angka $S$ sah.

Poligon cekung sederhana juga memenuhi rumus jumlah sudut ini melalui pembagian segitiga yang sah, tetapi tidak selalu dapat dibagi dengan kipas dari satu titik sudut. Bukti konstruksi pembagian umum tidak diperlukan pada tahap ini. Poligon bersilang sendiri dikecualikan.

Perhatikan dua jenis sudut luar:
- Sudut putar luar (antara perpanjangan sisi masuk dan sisi keluar) pada poligon cembung bernilai $180-\alpha$ untuk sudut interior α. Jumlah $n180-S_n=360^\circ$.
- Sektor luar besar di antara dua ray yang sama dengan interior, bernilai $360-\alpha$. R8 Latihan 13 hlm.175 memberi jumlah jenis ini: $n360-S_n=(n+2)180^\circ$. Ini bukan kontradiksi dengan 360: objeknya berbeda. Jangan pakai rumus sektor besar jika yang ditanya sudut putar kecil.
     
Contoh quadrilateral interior 90,90,90,90: sudut putar masing-masing90, jumlah360; sektor luar besar masing-masing270, jumlah1080.

## 6. Poligon beraturan

Poligon disebut beraturan jika dan hanya jika semua sisi sama panjang **dan** semua sudut interior sama besar.

Persegi panjang $2\times5$ memenuhi kesamaan sudut tetapi tidak kesamaan sisi. Belah ketupat miring memenuhi kesamaan sisi tetapi tidak kesamaan sudut. Persegi memenuhi keduanya, sebagaimana segitiga sama sisi dengan tiga sudut $60^\circ$.

Jika sebuah poligon beraturan memiliki $n$ sisi masing-masing panjang $s$, kelilingnya adalah $P=ns$.
     
Setiap sudut interior pada poligon beraturan bersisi $n$ mempunyai ukuran

```math
\alpha=(n-2)180/n=180-360/n,\qquad n=360/(180-\alpha).
```

Jika α=156°, n=360/24=15 sah. Jika α=154°, n=360/26=180/13 bukan integer, mustahil untuk poligon beraturan cembung. Jika α≥180 atau <60, n tak sah. Jika S=1440°, n=10; S=1800° n=12.
     
Keliling dan luas merupakan besaran berbeda. Segi lima beraturan dengan sisi 4 mempunyai keliling 20; luasnya tidak otomatis 80. Untuk bentuk tertentu, luas diperoleh melalui pembagian daerah menjadi segitiga.

### 6.1 Titik pada lingkaran dengan radius berjarak sudut sama

Pilih lingkaran berjari-jari $R>0$ serta titik $P_1$ pada keliling. Tandai $n$ titik sudut berurutan dengan selisih sudut pusat

```math
\theta=\frac{360^\circ}{n}.
```

Untuk $n\ge3$, selalu $\theta\le120^\circ<180^\circ$. Setiap segitiga $OP_iP_{i+1}$ sama kaki karena kedua sisi dari pusat merupakan jari-jari. Sudut alasnya

```math
\frac{180^\circ-\theta}{2}=90^\circ-\frac{180^\circ}{n}.
```

Sudut interior poligon merupakan jumlah dua sudut alas dari segitiga pusat yang bertetangga. Nilainya $180^\circ-360^\circ/n$.

Mengapa semua tali busur $P_iP_{i+1}$ sama panjang? Setiap pasangan segitiga pusat mempunyai dua jari-jari sama dan sudut pusat yang sama. Menyejajarkan salah satu sinar dan mengatur arah sinar kedua sebesar sudut yang ditentukan menghasilkan bangun yang bersesuaian melalui rotasi. Maka tali busurnya sama.

Secara sintetik, refleksi melalui garis $OP_{i+1}$ menukar kedua titik tetangganya, sebab keduanya berada pada jari-jari dengan simpangan sudut dan jarak yang sama. Refleksi mempertahankan jarak, sebagaimana dibuktikan dalam pembahasan transformasi.

Khusus $n=3$, sudut pusat minor antara $P_i$ dan $P_{i+2}$ adalah $120^\circ$; sinar pembaginya tidak melewati $P_{i+1}$. Gunakan garis refleksi secara utuh atau sinar lawannya. Jangan mengasumsikan $2\theta$ selalu kurang dari atau sama dengan $180^\circ$.

Karena sisi-sisinya sama panjang dan sudut-sudutnya sama besar, konstruksi ini menghasilkan poligon beraturan.

**Konstruksi jangka dan penggaris.**

- Segi enam beraturan: gunakan jari-jari $R$ sebagai bukaan jangka. Dari $P_1$, tandai perpotongan busur jangka dengan lingkaran sebagai $P_2$. Segitiga $OP_1P_2$ sama sisi, sehingga sudut pusat $60^\circ$. Ulangi dalam arah yang sama pada keliling; setelah enam langkah kembali ke $P_1$.
- Persegi: tarik dua diameter tegak lurus. Keempat ujungnya berselisih sudut pusat $90^\circ$.
- Segi delapan: bagi dua setiap sudut pusat $90^\circ$ menjadi $45^\circ$.

Segi lima dapat dibuat secara pendekatan dengan busur derajat $72^\circ$. Konstruksi eksaknya hanya dengan jangka dan penggaris lebih sulit. Tidak semua jumlah sisi memungkinkan konstruksi eksak tersebut; pembuktian syaratnya termasuk materi aljabar lanjut, bukan sekadar keterbatasan ketelitian alat.
     
Jika busur derajat diizinkan, bagi $360^\circ$ dengan $n$. Gambar jari-jari pada sudut pusat yang berulang, lalu hubungkan titik-titik pada keliling secara berurutan.

Untuk mengurangi akumulasi galat, ukur sudut dari satu garis acuan yang sama, yaitu $i\theta$, daripada mengukur sudut berikutnya dari jari-jari terakhir.

**Proyek desain:** gunakan segi lima beraturan sebagai rangka. Buat segi lima kecil sepusat, hubungkan titik-titik sudut yang bersesuaian, dan tebalkan beberapa daerah segitiga yang dibatasi jari-jari. Coba pula bentuk enam atau delapan sisi dengan pola sendiri.

Bentuk bintang dekoratif dapat memiliki sisi bersilangan. Namun, seluruh batas bintang yang bersilang sendiri bukan poligon sederhana dalam definisi yang digunakan di sini.

### 6.2 Hexagon, apotema, dan perimeter tetap

Segi enam beraturan tersusun dari enam segitiga sama sisi dengan panjang sisi $s=R$. Jumlah luasnya

```math
6\frac{s^2\sqrt3}{4}=\frac{3s^2\sqrt3}{2}.
```

Apotema $a$ adalah tinggi tiap segitiga kecil. Karena itu, luas juga dapat ditulis $6(sa/2)=3sa$.

Untuk poligon beraturan bersisi $n$ dengan panjang sisi $s$, pusat yang sama dan apotema $a$, pembagian serupa memberikan

```math
A=\frac{nsa}{2}=\frac{Pa}{2}.
```

Contoh segi enam beraturan dengan keliling 36 mempunyai $s=6$ dan luas $54\sqrt3$.

Jika diberikan $a=5$ dan $s=4$, memasukkannya ke $3sa$ menghasilkan 60. Namun, data tersebut tidak konsisten untuk segi enam beraturan, sebab apotema harus memenuhi $a=s\sqrt3/2$. Periksa keberadaan bangun sebelum memakai rumus.

Ambil lembar persegi panjang berukuran $W\times L$. Potong persegi bersisi $x$ pada setiap pojok, dengan

```math
0<x<\frac{\min(W,L)}{2}.
```

Pada tiap pojok, dua sisi dengan panjang $x$ hilang dan diganti dua sisi baru dengan panjang yang sama. Jadi keliling tetap $2(W+L)$.

Luasnya berkurang sebesar $4x^2$, sehingga luas baru $WL-4x^2$. Hasil potongan bukan poligon cembung, tetapi tetap sederhana selama syarat tersebut terpenuhi. Jika $x$ mencapai setengah sisi pendek, bagian penghubung dapat lenyap. Kasus degenerat itu memerlukan pemeriksaan keliling tersendiri.

## 7. Latihan

Nyatakan busur yang dicegat, tipe sudut luar, dan kondisi bangun.
1. Busur yang dicegat sudut keliling berukuran 34°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

2. Busur yang dicegat sudut keliling berukuran 57°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

3. Busur yang dicegat sudut keliling berukuran 82°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

4. Busur yang dicegat sudut keliling berukuran 96°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

5. Busur yang dicegat sudut keliling berukuran 125°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

6. Busur yang dicegat sudut keliling berukuran 148°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

7. Busur yang dicegat sudut keliling berukuran 180°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

8. Busur yang dicegat sudut keliling berukuran 210°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

9. Busur yang dicegat sudut keliling berukuran 260°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

10. Busur yang dicegat sudut keliling berukuran 314°. Berapa ukuran sudut keliling? Bagaimana jika titik sudut berpindah ke busur lain?

11. Sudut keliling 18°. Hitung ukuran busur yang dicegat.

12. Sudut keliling 37°. Hitung ukuran busur yang dicegat.

13. Sudut keliling 64°. Hitung ukuran busur yang dicegat.

14. Sudut keliling 75°. Hitung ukuran busur yang dicegat.

15. Sudut keliling 96°. Hitung ukuran busur yang dicegat.

16. Sudut keliling 118°. Hitung ukuran busur yang dicegat.

17. Sudut keliling 139°. Hitung ukuran busur yang dicegat.

18. Dua tali busur berpotongan di interior, busur yang dicegat sudut dan sudut bertolak belakangnya 45°,75°. Cari sudut.

19. Dua tali busur berpotongan di interior, busur yang dicegat sudut dan sudut bertolak belakangnya 82°,46°. Cari sudut.

20. Dua tali busur berpotongan di interior, busur yang dicegat sudut dan sudut bertolak belakangnya 100°,150°. Cari sudut.

21. Dua tali busur berpotongan di interior, busur yang dicegat sudut dan sudut bertolak belakangnya 32°,98°. Cari sudut.

22. Dua tali busur berpotongan di interior, busur yang dicegat sudut dan sudut bertolak belakangnya 68°,120°. Cari sudut.

23. Dua tali busur berpotongan di interior, busur yang dicegat sudut dan sudut bertolak belakangnya 14°,124°. Cari sudut.

24. Dua sekan dari satu titik luar, busur jauh 130°, dekat 30°; hitung ukuran sudut pada titik luar.

25. Dua sekan dari satu titik luar, busur jauh 142°, dekat 78°; hitung ukuran sudut pada titik luar.

26. Dua sekan dari satu titik luar, busur jauh 180°, dekat 40°; hitung ukuran sudut pada titik luar.

27. Dua sekan dari satu titik luar, busur jauh 114°, dekat 62°; hitung ukuran sudut pada titik luar.

28. Dua sekan dari satu titik luar, busur jauh 94°, dekat 22°; hitung ukuran sudut pada titik luar.

29. Dua sekan dari satu titik luar, busur jauh 205°, dekat 45°; hitung ukuran sudut pada titik luar.

30. Segiempat siklik sudut A=47°. Cari C.

31. Segiempat siklik sudut A=68°. Cari C.

32. Segiempat siklik sudut A=90°. Cari C.

33. Segiempat siklik sudut A=113°. Cari C.

34. Segiempat siklik sudut A=156°. Cari C.

35. Lingkaran jari-jari 13, garis berjarak 5 dari pusat. Panjang tali busur jika ada?

36. Lingkaran jari-jari 17, garis berjarak 8 dari pusat. Panjang tali busur jika ada?

37. Lingkaran jari-jari 10, garis berjarak 6 dari pusat. Panjang tali busur jika ada?

38. Lingkaran jari-jari 8, garis berjarak 3 dari pusat. Panjang tali busur jika ada?

39. Lingkaran jari-jari 25, garis berjarak 7 dari pusat. Panjang tali busur jika ada?

40. Lingkaran jari-jari 12, garis berjarak 4 dari pusat. Panjang tali busur jika ada?

41. Lingkaran jari-jari 14, garis berjarak 0 dari pusat. Panjang tali busur jika ada?

42. Lingkaran jari-jari 13, garis berjarak 12 dari pusat. Panjang tali busur jika ada?

43. Lingkaran jari-jari 6, garis berjarak 6 dari pusat. Panjang tali busur jika ada?

44. Lingkaran jari-jari 7, garis berjarak 8 dari pusat. Panjang tali busur jika ada?

45. Titik M jarak 13 dari pusat jari-jari 5. Panjang tangen dari M jika ada?

46. Titik M jarak 17 dari pusat jari-jari 8. Panjang tangen dari M jika ada?

47. Titik M jarak 15 dari pusat jari-jari 9. Panjang tangen dari M jika ada?

48. Titik M jarak 26 dari pusat jari-jari 10. Panjang tangen dari M jika ada?

49. Titik M jarak 9 dari pusat jari-jari 4. Panjang tangen dari M jika ada?

50. Titik M jarak 12 dari pusat jari-jari 7. Panjang tangen dari M jika ada?

51. Titik M jarak 5 dari pusat jari-jari 5. Panjang tangen dari M jika ada?

52. Titik M jarak 4 dari pusat jari-jari 7. Panjang tangen dari M jika ada?

53. Lingkaran konsentris jari-jari luar 10, dalam 6. Tali busur luar tangen lingkar dalam?

54. Lingkaran konsentris jari-jari luar 13, dalam 12. Tali busur luar tangen lingkar dalam?

55. Lingkaran konsentris jari-jari luar 17, dalam 15. Tali busur luar tangen lingkar dalam?

56. Lingkaran konsentris jari-jari luar 15, dalam 9. Tali busur luar tangen lingkar dalam?

57. Lingkaran konsentris jari-jari luar 5, dalam 3. Tali busur luar tangen lingkar dalam?

58. Beraturan 3-gon: jumlah interior, masing-masing sudut, sudut putar luar?

59. Beraturan 4-gon: jumlah interior, masing-masing sudut, sudut putar luar?

60. Beraturan 5-gon: jumlah interior, masing-masing sudut, sudut putar luar?

61. Beraturan 6-gon: jumlah interior, masing-masing sudut, sudut putar luar?

62. Beraturan 7-gon: jumlah interior, masing-masing sudut, sudut putar luar?

63. Beraturan 8-gon: jumlah interior, masing-masing sudut, sudut putar luar?

64. Beraturan 10-gon: jumlah interior, masing-masing sudut, sudut putar luar?

65. Beraturan 11-gon: jumlah interior, masing-masing sudut, sudut putar luar?

66. Beraturan 12-gon: jumlah interior, masing-masing sudut, sudut putar luar?

67. Beraturan 13-gon: jumlah interior, masing-masing sudut, sudut putar luar?

68. Beraturan 14-gon: jumlah interior, masing-masing sudut, sudut putar luar?

69. Beraturan 20-gon: jumlah interior, masing-masing sudut, sudut putar luar?

70. Beraturan 25-gon: jumlah interior, masing-masing sudut, sudut putar luar?

71. Sudut interior poligon beraturan 120°. Tentukan n atau tunjukkan mustahil.

72. Sudut interior poligon beraturan 144°. Tentukan n atau tunjukkan mustahil.

73. Sudut interior poligon beraturan 150°. Tentukan n atau tunjukkan mustahil.

74. Sudut interior poligon beraturan 156°. Tentukan n atau tunjukkan mustahil.

75. Sudut interior poligon beraturan 162°. Tentukan n atau tunjukkan mustahil.

76. Sudut interior poligon beraturan 168°. Tentukan n atau tunjukkan mustahil.

77. Sudut interior poligon beraturan 154°. Tentukan n atau tunjukkan mustahil.

78. Sudut interior poligon beraturan 151°. Tentukan n atau tunjukkan mustahil.

79. Sudut interior poligon beraturan 130°. Tentukan n atau tunjukkan mustahil.

80. Sudut interior poligon beraturan 180°. Tentukan n atau tunjukkan mustahil.

81. Sudut interior poligon beraturan 54°. Tentukan n atau tunjukkan mustahil.

82. Sudut interior poligon beraturan 165°. Tentukan n atau tunjukkan mustahil.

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

96. Segi enam beraturan sisi 2: keliling, luas, apotema?

97. Segi enam beraturan sisi 4: keliling, luas, apotema?

98. Segi enam beraturan sisi 5: keliling, luas, apotema?

99. Segi enam beraturan sisi 6: keliling, luas, apotema?

100. Segi enam beraturan sisi 8: keliling, luas, apotema?

101. Segi enam beraturan sisi 12: keliling, luas, apotema?

102. Persegi panjang 4×7, potong empat persegi sudut sisi 1. Luas dan keliling baru?

103. Persegi panjang 6×8, potong empat persegi sudut sisi 2. Luas dan keliling baru?

104. Persegi panjang 7×9, potong empat persegi sudut sisi 1.5. Luas dan keliling baru?

105. Persegi panjang 5×12, potong empat persegi sudut sisi 2. Luas dan keliling baru?

106. Beraturan 7-gon sisi 3. Keliling dan jumlah diagonal dari satu titik sudut?

107. Beraturan 9-gon sisi 2. Keliling dan jumlah diagonal dari satu titik sudut?

108. Beraturan 11-gon sisi 4. Keliling dan jumlah diagonal dari satu titik sudut?

109. Beraturan 13-gon sisi 5. Keliling dan jumlah diagonal dari satu titik sudut?

110. Beraturan 20-gon sisi 2. Keliling dan jumlah diagonal dari satu titik sudut?

111. Jelaskan beda ukuran busur 120° dan panjangnya.

112. Buktikan kasus satu sinar sudut keliling melewati pusat.

113. Buktikan kasus sinar di antara dua sinar lainnya dan kasus di luar.

114. Dua titik M,N pada busur yang sama AB. Mengapa ∠AMB=∠ANB?

115. Jika AB diameter dan titik sudut P di lingkaran bukan ujung, buktikan siku.

116. Lingkaran dibagi empat busur mengelilingi oleh X,Y,Z,W. Jumlah empat busur?

117. Buktikan sudut berhadapan segiempat siklik saling suplementer.

118. Buktikan rumus dua tali busur berpotongan di dalam.

119. Buktikan rumus sudut antara dua sekan luar.

120. Buktikan tangen lingkaran hanya potong di T.

121. Apakah garis menyentuh kurva tepat sekali selalu tangen?

122. Buktikan dua tangen dari M yang sama panjang.

123. Segiempat circumscribed: buktikan jumlah sisi berhadapan sama.

124. Segitiga lingkaran singgung luar seperti §3: panjang tangen R ke lingkaran 11. Keliling?

125. Buktikan MP²=MQ·MR jika sekan melalui pusat.

126. Lingkaran radius6: tali busur melalui pusat, panjang? Tali busur berjarak6?

127. Sudut keliling 90° dan satu segitiga sama kaki di lingkaran, diameter sebagai alas; cari sudut lain.

128. Klasifikasi persegi panjang, C-shape simple, boomerang bersilangan, lingkaran, rantai terbuka.

129. Buktikan persegi panjang memenuhi definisi cembung dengan komponen.

130. Berikan titik yang membantah cembung pada contoh (0,0),(4,0),(4,4),(2,1),(0,4).

131. Buktikan rumus jumlah sudut dari fan triangulation.

132. Buktikan perbedaan jumlah luar mayor dan turning sudut.

133. Contoh sama sisi poligon tidak beraturan, dan equiangular poligon tidak beraturan.

134. Sama kaki satu sisi 12, satu sisi 5. Keliling unik?

135. Sisi segitiga n+2,2n−1,3n−5. Cari semua n real sehingga sama kaki proper dan kemungkinan sama sisi.

136. Beraturan segitiga keliling 30, persegi perimeter30. Luas kedua?

137. Buktikan poligon beraturan bisa dibentuk dengan central sudut-sudut sama.

138. Buat segi enam beraturan dengan jangka.

139. Buat persegi dan segi delapan inscribed.

140. Gambar segi lima beraturan dengan protractor, langkah sudut?

141. Buktikan luas segi enam 3sa dan 3s²√3/2.

142. Segi enam beraturan perimeter30. Luas?

143. Buktikan keliling sheet metal tetap ketika cut corners x.

144. Gambar poligon beraturan n=8, buat bintang dekoratif dengan pentahapan titik sudut. Apa beda outline dan poligon sederhana?

## 8. Evaluasi mandiri

1. Busur 72°, sudut keliling?

2. Busur 180°, sudut keliling?

3. Busur 252°, sudut keliling?

4. Tali busur berpotongan interior, busur 42,86. Sudut?

5. Tali busur berpotongan interior, busur 118,24. Sudut?

6. Sekan luar, busur jauh 136, dekat 64. Sudut?

7. Sekan luar, busur jauh 172, dekat 26. Sudut?

8. Tali busur jari-jari 25, jarak 15 dari pusat. Panjang?

9. Tali busur jari-jari 10, jarak 6 dari pusat. Panjang?

10. Beraturan 9-gon. Total sudut, satu interior?

11. Beraturan 16-gon. Total sudut, satu interior?

12. Beraturan 24-gon. Total sudut, satu interior?

13. Poligon beraturan α=168°. n?

14. Poligon beraturan α=152°. n?

15. Buktikan sudut keliling ketika diameter berada di dalam sudut.

16. Diameter titik-titik ujung P,Q, sudut keliling M?

17. Buktikan supplementary berhadapan siklik.

18. Segiempat bersinggung, sisi 8,11,13,x. Cari x bila urutan benar.

19. Tangen MP=8, sekan pusat MQ=4. MR?

20. Sektor luar mayor pada segi enam: total? Turning sudut?

21. Tunjukkan contoh poligon equiangular tetapi tidak sama sisi.

22. Buktikan rumus n(n−3)/2.

23. Cut corners pada 6×8 dengan x=2. Luas dan keliling?

24. Segi enam beraturan sisi 10, luas?

25. Jelaskan mengapa garis sepintas yang berpotongan sekali tidak menjadi definisi tangen umum.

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

43. Tangen, satu titik bukan tali busur nonnol.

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

77. $n=360/26=\frac{180}{13}$ bukan bilangan bulat ≥3. Tidak sah.

78. $n=360/29=\frac{360}{29}$ bukan bilangan bulat ≥3. Tidak sah.

79. $n=360/50=\frac{36}{5}$ bukan bilangan bulat ≥3. Tidak sah.

80. Penyebut tidak positif, mustahil.

81. $n=360/126=\frac{20}{7}$ bukan bilangan bulat ≥3. Tidak sah.

82. $n=360/15=24$.

83. $n=540/180+2=5$.

84. $n=720/180+2=6$.

85. $n=900/180+2=7$.

86. $n=1080/180+2=8$.

87. $n=1440/180+2=10$.

88. $n=2700/180+2=17$.

89. $n=1800/180+2=12$.

90. Tidak mungkin, n=S/180+2 bukan bilangan bulat.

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

111. 120° ukuran sudut pusat yang menyapu busur. Panjang tergantung jari-jari, satuannya panjang.

112. MOP sama kaki dengan dua sudut α, pusat ∠MOP=180−2α; sudut pusat suplementer yang menghadap busur =2α.

113. Tarik diameter dari titik sudut, gunakan kasus diameter untuk tiap bagian; pada interior tambah dua sudut/busur, pada luar kurangi.

114. Keduanya mencegat busur lain AB yang sama, jadi setengah ukuran sama.

115. Busur yang dicegat berukuran180, sudut keliling90.

116. 360°, satu putaran penuh.

117. Busur lawan yang dicegat dua sudut bersama seluruh lingkaran, setengah jumlah=180.

118. Tentukan segitiga dari X dan dua titik ujung yang sesuai, sudut RXP adalah sudut luar. Dua sudut jauh sudut keliling terhadap RP dan QS; tambah setengah.

119. Pada segitiga ACD, luar di C=sudut A + sudut ADC. Keduanya sudut keliling terhadap busur jauh/near; kurangkan.

120. OX²=OT²+TX²>r² untuk X lain di garis.

121. Tidak: garis x=0 dan parabola y=x² hanya satu perpotongan tetapi bukan tangen di titik asal. Kalkulus membuktikan definisi lokal.

122. Pythagoras memberi keduanya akar OM²−r².

123. Parameter panjang tangen dari titik sudut a,b,c,d, sisi a+b,b+c,c+d,d+a, dua jumlah a+b+c+d.

124. 22, karena QP=QE, ST=SE dan RP=RT; substitusi jumlah keliling.

125. OM=d, MQ=d−r, MR=d+r, Pythagoras MP²=d²−r².

126. 12; pada jarak6 hanya tangen titik, bukan tali busur panjang positif.

127. 45°,45° karena sudut siku di titik sudut dan dua alas sudut-sudut sama.

128. Persegi panjang poligon cembung; C-shape simple cekung; tiga terakhir bukan poligon sederhana (persilangan, kurva, tidak tertutup).

129. Setiap titik interpolasi t∈[0,1] antara x,y yang dalam interval sumbu tetap dalam masing-masing interval.

130. X=(4,4),Y=(0,4), bagian ruas (2,4) di luar notch.

131. Diagonal P1 ke P3...P(n−1) membagi cembung poligon menjadi n−2 segitiga yang interiornya disjoint; semua sudut terbagi tanpa overlap.

132. Mayor=360−α; turning=180−α. Jumlahkan α=(n−2)180; hasil (n+2)180 dan 360.

133. Belah ketupat miring; persegi panjang non-persegi.

134. Sisi kembar tidak boleh 5 karena 5+5<12; jadi 12,12,5 dan perimeter29.

135. Samakan pasangan: n+2=2n−1→n=3 memberi 5,5,4 sah; n+2=3n−5→n=3.5 memberi 5.5,6,5.5 sah; 2n−1=3n−5→n=4 memberi 6,7,7 sah. Tidak ada satu n memenuhi semua pasangan.

136. Segitiga sisi10 →25√3; persegi sisi7.5→56.25.

137. Setiap segitiga pusat sama kaki, alas sudut-sudut 90−180/n, jadi interior dua kali. Dua tali busur bersesuaian sama melalui simetri atau kesamaan jari-jari dan sudut pusat; ulangi semua.

138. Jari-jari r sebagai bukaan; enam segitiga sama sisi pusat, 6×60° menutup satu putaran, pilih perpotongan baru arah konsisten.

139. Dua diameter tegak lurus untuk persegi; bagi dua masing-masing sudut pusat 90° untuk segi delapan.

140. 360/5=72°, tandai jari-jari pada sudut 0,72,144,216,288; sambung urutan. Ini pendekatan alat, bukan bukti keterbangunan eksak dengan jangka dan penggaris.

141. Enam segitiga dengan alas s tinggi a memberi 3sa. Pada segi enam beraturan a=s√3/2, substitusi.

142. s=5, A=75√3/2.

143. Masing-masing pojok dua sisi panjang x hilang, dua sisi baru x datang. Total keliling tidak berubah; luas turun 4x².

144. Hubungkan titik sudut terurut untuk segi delapan cembung; sambung titik sudut bergantian menghasilkan motif yang mungkin berpotongan; tidak otomatis batas poligon sederhana.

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

15. Pisahkan dengan diameter, masing-masing setengah busur; tambahkan yang tidak memuat titik sudut.

16. 90°, karena busur dicegat 180.

17. Busur yang dicegat dua sudut berhadapan punya total360 jadi sudutnya180.

18. 8+13=11+x ⇒ x=10.

19. MP²=MQ·MR ⇒ MR=16.

20. (6+2)180=1440°, jumlah sudut putar 360°.

21. Persegi panjang 2×5.

22. Dari setiap titik sudut n−3 diagonal ke titik sudut yang bukan tetangga, hitung dua kali tiap diagonal.

23. 48−16=32, 28.

24. 150√3.

25. Tangen lokal, dapat memotong kurva di titik lain, dan sekan yang kebetulan satu perpotongan belum tentu tangen.

## 11. Gerbang penguasaan

Sasaran 20/25 evaluasi, benar semua pemilihan busur, syarat tali busur/tangen, konveksitas dan tipe luar. Gunakan konstruksi ulang bila diagram membingungkan. Kredit R8 §5.3 hlm. 148–161 dan seluruh Bab 6 hlm. 162–176; latihan dibuat orisinal. Selanjutnya kriteria kongruensi R8 Bab 7.
