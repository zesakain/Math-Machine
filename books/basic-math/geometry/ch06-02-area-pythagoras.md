# Bab 6.2 — Luas, Pythagoras, dan bukti geometris

**Sumber utama:** R8 Bab 3 §§1–2 hlm. 81–109; R1 Bab 5 §3 hlm. 120–132. R1 memakai RT dan PD sebagai postulat; Bab 5 sudah mengembangkan sudut dan kesejajaran. Di sini kita membuktikan hubungan panjang, bukan menghafalnya. Semua gambar dan soal baru.

## 1. Ukuran dua dimensi

Bayangkan menutup lantai dengan ubin sisi 1 cm. Satu persegi unit itu luasnya 1 cm², bukan 1 cm. Ukuran luas bersifat aditif untuk daerah yang interiornya tidak bertumpang tindih; garis batas mempunyai luas nol dalam model biasa.

Ketika dua daerah berimpit melalui pemindahan kaku, luasnya sama. Kita menerima sifat pengukuran ini dan rumus luas persegi panjang, sesuai R8 dan R1. Jika ingin menurunkannya dari teori ukuran, diperlukan landasan tambahan; mengisi persegi dengan bilangan bulat atau rasional memberi intuisi, bukan pembuktian lengkap untuk panjang irasional.

| Istilah | Asal | Definisi/status |
|---|---|---|
| Luas (*area*) | Latin *area*, tempat lapang. | Ukuran daerah 2D; sifat additivitas asumsi ukur pada tahap ini. |
| Daerah segitiga | Latin *triangulum*, tiga sudut. | Interior beserta batas segitiga; istilah segitiga sendiri pada R1 dapat berarti tiga ruas batas saja. |
| Simpleks | Latin *simplex*, tunggal/sederhana. | Generalisasi segitiga terisi ke dimensi lainnya, misalnya tetrahedron (nanti). |
| Alas (*base*) | Yunani *basis*, landasan. | Sisi yang dipilih sebagai referensi, tidak harus mendatar. |
| Altitude | Latin *altitudo*, ketinggian. | Ruas tegak lurus dari vertex ke garis yang memuat alas; panjang ruas juga disebut tinggi. |
| Trapesium | Yunani *trapezion*, meja kecil. | Segiempat sederhana dengan paling sedikit satu pasang sisi sejajar menurut konvensi inklusif di sini. |
| Pythagoras | Nama tokoh Yunani Pythagoras; teorema dinamai secara tradisional. | Relasi kuadrat panjang pada segitiga kanan; dibuktikan dalam sistem Euclidean di sini, bukan klaim tentang siapa pertama kali menemukan relasi. |
| Tripel | Latin *triplus*, tiga kali. | Tiga bilangan bulat positif (a,b,c) dengan a²+b²=c² untuk tripel Pythagoras. |
| Mediatriks | Dari Latin *medius*, tengah; garis sumbu tegak lurus. | Garis yang melalui titik tengah ruas dan tegak lurus penyangganya. |
| Data cukup | Istilah bahasa sehari-hari, *datum* Latin berarti yang diberikan. | Informasi menentukan satu nilai sasaran; bukan berarti semua ukuran bangun diketahui. |

### 1.1 Dari ubin ke aljabar

Persegi sisi 4 mempunyai $4\cdot4=16$ unit persegi. Jika sisi $2\frac34$, bagi tiap arah menjadi 2 dan 3/4. Daerah terdiri dari 4 unit penuh, dua strip dengan luas masing-masing $2(3/4)=1.5$, serta sudut kecil luas $(3/4)^2=9/16$.

Total $4+3+9/16=121/16=(11/4)^2$. Ini distributivitas polinomial yang sekarang terlihat sebagai dekomposisi bidang. Persegi panjang dengan sisi $3.5$ dan $5.25$ memberi $18.375$ unit persegi; atau $(3+1/2)(5+1/4)=15+3/4+5/2+1/8$.

Untuk panjang $\sqrt5$ dan $\sqrt3$ positif, luas $\sqrt{15}$ unit persegi. Jangan mengkuadratkan satuan dua kali atau menambah sisi alih-alih mengalikan.

Saat menyebut luas segitiga, yang diukur ialah daerah yang dibatasi tiga ruas. Ruas, sinar dan garis adalah objek 1D; bukan daerah 2D itu sendiri. Demikian pula segiempat, persegi panjang, dan persegi dapat dipakai sebagai nama batas atau daerah dalam bahasa sehari-hari; konteks menjelaskan.

## 2. Luas segitiga dengan kaki tegak lurus

RT menyatakan dua segitiga kanan dengan kaki-kaki yang sama panjang memiliki luas, sudut bersesuaian dan hipotenusa sama. PD menyatakan jarak tegak lurus antara dua garis sejajar berbeda tetap di titik mana saja; karena itu sisi berhadapan persegi panjang sama panjang.

Definisi alternatif R1: segiempat dengan dua pasang sisi berhadapan sejajar dan sisi berdekatan membentuk siku di dua vertex yang dimaksud. Dari PERP2, siku di vertex lainnya juga. R1 menjelaskan alasan memilih asumsi: terlalu banyak membuat deduksi menjadi kosong, terlalu sedikit membuat langkah intuitif sulit ditangani. RT/PD digunakan eksplisit, kongruensi umum dibuktikan nanti.

Buat persegi panjang dengan sisi $a,b>0$. Diagonal membaginya menjadi dua segitiga kanan. Kaki-kaki bersesuaian sama, sehingga luas kedua segitiga sama menurut RT. Luas persegi panjang $ab$, jadi masing-masing

```math
A_{\rm kanan}=\frac{ab}{2}.
```

Sebarang segitiga kanan dengan kaki sama mempunyai luas tersebut oleh RT. Misalnya kaki 7 dan 8 cm, luas 28 cm²; kaki $3x,2x$ dengan $x>0$ memberi $3x^2$.

## 3. Luas segitiga sembarang

![Tinggi interior dan tinggi di luar alas](assets/triangle-area-cases.svg)

Pilih alas BC panjang b, vertex A, tarik perpendicular AN pada garis BC (PERP1). Tinggi $h=AN>0$ untuk segitiga nondegenerat. Tiga kasus:

1. N di interior BC: $BN=u,NC=v$, $b=u+v$. Dua daerah segitiga kanan tidak tumpang tindih interior. Jumlah luas $\frac12 uh+\frac12 vh=\frac12 bh$.
2. N di luar, misal di sisi C: $BN=b+v, CN=v$. Segitiga ABC adalah daerah besar ABN dikurangi daerah ACN, jadi $\frac12 (b+v)h-\frac12 vh=\frac12 bh$. Bila N di sisi B, tukar label B,C. 
3. N berimpit dengan B atau C: segitiga asal sendiri kanan, formula langsung berlaku.
   
Kesimpulan setiap pilihan alas memberi $A=bh/2$. Tinggi selalu jarak tegak lurus ke *garis* alas, tidak selalu panjang sisi atau ruas di interior. Jika dua segitiga memiliki alas di garis yang sama dan vertex yang sama, tinggi mereka sama; rasio luas adalah rasio panjang alas.

Akibatnya median dari vertex membagi luas dua sama. Jika alas dibagi oleh N menjadi 1:3, luasnya 1:3, bukan 1:9; yang satu berubah hanya alas, tinggi tetap. Untuk dua titik N dan N' pada 1/3 dan 2/3 ruas, tiga segitiga kecil yang berbagi puncak memiliki luas sama.

Contoh terbalik: luas 35 cm² dan tinggi 7 cm; $35=7b/2$ memberi $b=10$. Jika tinggi seperempat alas dan luas 32, $32=b^2/8$, $b=16,h=4$ (pilih akar positif). Jika $b=0$, bangun degenerat, bukan segitiga.

### 3.1 Bukti sudut melalui tinggi

R1 meminta bukti kedua jumlah sudut, selain paralel pada 5.3. Untuk N interior BC, kedua segitiga kanan memberikan $\angle BAN+B=90$ dan $\angle NAC+C=90$. Tambah dan gunakan $\angle BAN+\angle NAC=A$, sehingga $A+B+C=180$.

Jika N di luar BC di sisi C, $\angle BAN=\angle BAC+\angle CAN$ dan $\angle ACN=180-C$ (sepasang sudut lurus). Dari ABN, $\angle BAN+B=90$; dari ACN, $\angle CAN+(180-C)=90$. Substitusi menghasilkan $A+B+C=180$.

Bila N di sisi B, tukar label; jika di ujung B/C gunakan teorema segitiga kanan. Ini bukti independen dari teorema transversal umum yang telah diajarkan.

### 3.2 Trapesium, jajargenjang dan diagonal

Trapesium mempunyai sisi sejajar panjang $b_1,b_2>0$ dan tinggi $h$ jarak antar garis. Tarik satu diagonal interior; luas dua segitiga masing-masing $b_1h/2,b_2h/2$ (mungkin salah satu tinggi jatuh di luar). Maka

```math
A_{\rm trapesium}=\frac{(b_1+b_2)h}{2}.
```

Rata-rata dua alas dikali tinggi, bukan rata-rata seluruh sisi. Jajargenjang merupakan kasus $b_1=b_2=b$, luas $bh$. Bila satu alas 9, tinggi 4, luas 42, $b_2=2(42)/4-9=12$. Jika hasil panjang tidak positif, data mustahil untuk trapesium proper.

Segiempat dengan diagonal tegak lurus panjang $d_1,d_2$: untuk cembung, bagi melalui diagonal pertama; tinggi dari dua vertex lain adalah dua bagian diagonal kedua, jumlahnya $d_2$. Maka luas $d_1d_2/2$. Untuk segiempat sederhana cekung, pilih diagonal interior sebagai alas pembagi, dan perhatikan bahwa kedua vertex lain pada sisi berbeda dari garis alas; jika memilih diagonal lain, luas dinyatakan sebagai selisih, nilai mutlak selisih tinggi adalah panjang diagonal kedua.

Ini juga memberi hasil sama. Secara khusus jika titik potong jatuh di luar ruas diagonal pertama, kedua segitiga bertumpu pada garis yang sama dengan tinggi yang tepat. Jangan gunakan pada bangun bersilangan sendiri tanpa definisi luas baru.

## 4. Luas dalam model

- Tenda: bagian depan segitiga alas 3 m, tinggi 2,4 m. Kain minimum untuk daerah datar = 3,6 m², belum memperhitungkan jahitan.
- Bak terbuka alas persegi sisi $l$, tinggi $h$: jaring-jaring terdiri dari satu persegi $l^2$ dan empat persegi panjang $lh$, total $l^2+4lh$. Tutup jika diminta menambah $l^2$. Jika $l=6,h=2$, luas 84.
- Jalur seragam selebar $w$ mengelilingi taman persegi panjang $a\times b$. Jika tepi luar berupa persegi panjang dengan sudut siku, luas jalur $(a+2w)(b+2w)-ab$. Contoh $a=12,b=7,w=1.5$ memberi $15\cdot10-84=66$ m². Jalur dengan sudut membulat memiliki formula lain.
- Kolam 5×8 m, ubin persegi 1/4 m sisi. Luas ubin 1/16 m², jumlah 640; dengan biaya hipotetis 20.000 rupiah per ubin, total 12.800.000 rupiah, tanpa cadangan. Jika panjang tidak kelipatan sisi, pembelian nyata perlu potongan dan persediaan, bukan jumlah area saja.
- Dinding samping kolam panjang 18 m, kedalaman naik linear dari 1 ke 4 m sepanjang 14 m, lalu datar 4 m terakhir: luas $\frac12(1+4)14+4\cdot4=51$ m².
- Tiga kavling dengan lebar 10 m masing-masing; panjang pada empat garis batas berturut-turut 12,15,20,17 m, bagian belakang berupa garis lurus tiap kavling. Luas total $\frac12(12+15)10+\frac12(15+20)10+\frac12(20+17)10=495$ m².
- Susun tiga persegi sisi 2,4,5 berjajar di atas garis dasar; selubung persegi panjang tinggi 5 dan lebar 11 mempunyai luas 55. Bagian kosong luas $55-(4+16+25)=10$. Definisi posisi dan daerah yang diukur diperlukan; gambar saja belum cukup.
- Jika rectangle panjang $3w$, luas 147, $3w^2=147$, $w=7,l=21$. Rasio 2:5 dan luas 90: $2t\cdot5t=90$, $t=3$, sisi 6,15. Persegi dengan luas 112 mempunyai sisi $\sqrt{112}=4\sqrt7$, bukan 112/4.
- Jika semua panjang segitiga kanan dikali r>0, luas menjadi $r^2$ kali; untuk kenaikan luas tiga kali suatu persegi, sisi dikali $\sqrt3$. Ini didefinisikan dari formula konkret, bukan generalisasi ke volume (nanti).

## 5. Pythagoras: pembuktian

![Empat segitiga kanan di dalam persegi](assets/pythagoras-dissection.svg)

Buat segitiga kanan dengan kaki $a,b>0$ dan hipotenusa $c$. Bentuk persegi besar sisi $a+b$. Pada tiap sisi tandai titik yang berjarak a dari vertex sebelumnya (bergerak mengelilingi persegi dengan orientasi tetap), sehingga bagian lain b.

Hubungkan empat titik tanda. Empat daerah sudut adalah segitiga kanan dengan kaki a,b, RT menyamakan hipotenusa semuanya c dan luas semuanya ab/2. Bangun dalam mempunyai empat sisi c, tetapi belum cukup untuk menyebut persegi (jajargenjang dengan semua sisi sama belum tentu siku). Di setiap titik tanda, sudut dalam bangun bersama dua sudut lancip tetangganya membentuk garis lurus.

Kedua sudut lancip itu sesuai dengan dua sudut selain siku segitiga awal oleh RT, jumlah 90. Maka sudut bangun $180-90=90$. Ulang pada keempat vertex; bangun dalam benar-benar persegi.

Additivitas luas memberi persamaan:

```math
(a+b)^2=4\frac{ab}{2}+c^2=2ab+c^2.
```

Ekspansi ruas kiri, kurangi $2ab$ dari dua ruas:

```math
a^2+b^2=c^2.
```

Bukti hanya menggunakan RT, rumus luas dan teorema sudut kanan. Bukan dari pengukuran empat segitiga atau aturan yang diasumsikan untuk c sejak awal.

**Kebalikan.** Jika segitiga dengan panjang positif a,b,c memenuhi $a^2+b^2=c^2$, bentuk satu segitiga kanan dengan kaki a,b dan hipotenusa d (konstruksi tegak lurus). Pythagoras memberi $d^2=a^2+b^2=c^2$, jadi d=c.

Untuk menyimpulkan segitiga awal kanan, diperlukan kesamaan bentuk dari ketiga sisi (SSS, akan dibuktikan pada Bab kongruensi). Dengan teorema SSS, keduanya kongruen dan sudut di hadapan c siku. Tanpa SSS, relasi ini sudah cukup membangun contoh segitiga kanan tetapi belum memberikan bukti lengkap converse untuk setiap segitiga.

Jangan menyembunyikan prasyarat. Sebagai pembuktian alternatif setelah rumus jarak dan koordinat: taruh C di origin, A=(a,0), B=(x,y), b²=x²+y², c²=(x−a)²+y². Maka c²=a²+b²−2ax; kesamaan memaksa x=0, jadi CA dan CB tegak lurus. Cara ini akan sah setelah Bab 6.3 tanpa SSS.

Karena b>0, c²>a² sehingga c>a; simetris c>b. Untuk kaki degenerat nol, relasi kesamaan mungkin tetapi bukan segitiga proper. Untuk a=8,b=15, c=17. Untuk c=13,a=5, b=$\sqrt{169-25}=12$. Data c≤a tidak mungkin pada segitiga kanan nondegenerat. Jika kaki 6,7, c=$\sqrt{85}$ bukan 13. Lakukan satu pengukuran dengan kaki 7 dan 9, lalu bandingkan dengan $\sqrt{130}$; selisih alat tidak menentukan validitas bukti.

### 5.1 Diagonal bidang dan ruang

Persegi sisi s memiliki diagonal $s\sqrt2$; area $s^2=d^2/2$. Persegi panjang sisi a,b memiliki diagonal $\sqrt{a^2+b^2}$. Balok sisi a,b,c positif: diagonal alas $e=\sqrt{a^2+b^2}$, lalu diagonal ruang $d=\sqrt{e^2+c^2}=\sqrt{a^2+b^2+c^2}$.

Alas berada pada satu bidang, tinggi tegak lurus alas; perlu asumsi struktur balok, bukan sembarang parallelepiped. Kubus sisi s memberi $s\sqrt3$. Jika semua panjang dikali r>0, kuadrat panjang diagonal dikali $r^2$, sehingga diagonal dikali r. Untuk r<0 faktor panjang $|r|$ secara aljabar, tetapi sisi bangun tetap nonnegatif.

Dua persegi: yang kecil dibentuk menyambung titik tengah empat sisi persegi besar sisi s. Masing-masing segitiga sudut mempunyai dua kaki $s/2$ dan luas $s^2/8$. Empat sudut total $s^2/2$. Daerah tengah persegi karena RT menyamakan sisi dan sudut lancip 45°, sehingga luas s²/2, rasio kecil:besar 1:2.

### 5.2 Keluarga bilangan dan spiral

Jika kaki-kaki berbanding $p:q$, tulis $pa,qa$ dengan $a>0$. Dari luas $A=pqa^2/2$, $a^2=2A/(pq)$. Hipotenusa kuadrat $(p^2+q^2)a^2=(p^2+q^2)2A/(pq)$. Misal rasio 5:7, luas 70, $a^2=4$, kaki 10,14 dan hipotenusa $2\sqrt{74}$. Jika diagonal TV hipotetis mempunyai rasio 16:9, $d^2=(16^2+9^2)a^2=337a^2$, luas $144d^2/337$. Menggandakan diagonal menggandakan dua panjang, luas menjadi empat kali. R8 memakai rasio historis 4:3; bukan klaim aturan regulator saat ini.

Untuk bilangan bulat m>n>0, gunakan identitas

```math
(m^2-n^2)^2+(2mn)^2=(m^2+n^2)^2.
```

Ekspansi kiri menghasilkan $m^4+2m^2n^2+n^4$, sama dengan kanan. Jadi $m^2-n^2,2mn,m^2+n^2$ tripel, misal m=4,n=1 memberi 15,8,17; m=5,n=2 memberi 21,20,29. Cara terkait titik rasional: ambil $t=n/m$ dengan $0<t<1$, $x=(1-t^2)/(1+t^2),y=2t/(1+t^2)$; $x^2+y^2=1$. Kalikan pembilang dan penyebut oleh $m^2$, memperoleh tripel. Bila t>1, komponen x negatif; gunakan panjang absolut. Ini menghasilkan banyak tripel, bukan bukti semua tripel primitif hingga Bab 6.3.

Spiral akar: mulai QA₀ panjang 1 dan buat QA₁ dari segitiga kanan berkaki QA₀ dan 1. Maka QA₁=$\sqrt2$. Buat lagi kaki unit tegak lurus QA₁ pada A₁, memperoleh QA₂=$\sqrt3$. Secara umum QA_n²=QA_{n−1}²+1, sehingga QA_n=$\sqrt{n+1}$ bila indeks awal n=0, bukan $\sqrt n$; jika indeks awal A₁ adalah hasil pertama, rumus tetap $\sqrt{n+1}$. 

## 6. Jarak terpendek, garis sumbu, dan teorema terkait

P di luar garis L, N proyeksi perpendicular. Untuk X≠N pada L, segitiga PNX kanan sehingga $PX^2=PN^2+NX^2>PN^2$. Karena jarak positif, $PX>PN$. N unik oleh PERP1. Jika P di L, jarak minimum 0 pada P. Ini menjelaskan mengapa tinggi adalah jarak terpendek, bukan jarak ke endpoint yang tampak dekat.

Untuk ruas PQ, P≠Q, mediatriks melalui titik tengah O dan tegak lurus PQ. Klaim $MP=MQ$ iff M di mediatriks. Jika M di garis sumbu dan M≠O, segitiga MOP dan MOQ kanan, kaki bersama MO dan OP=OQ; Pythagoras memberi MP²=MQ² sehingga sama.

Jika M=O langsung. Sebaliknya proyeksikan M ke garis PQ pada H. Jika M di luar garis, Pythagoras memberi $MP^2=MH^2+HP^2$ dan $MQ^2=MH^2+HQ^2$ (jika H berimpit P atau Q, persamaan menjadi trivial dengan nol). Dari MP=MQ, HP=HQ. Di garis PQ, jika H di luar ruas, SEG akan memberi jarak yang lebih jauh sebesar PQ>0; kontradiksi.

Jadi H di ruas dan HP=HQ, H=O. Jika M sendiri di garis PQ, kesamaan langsung memaksa M=O. Ini membuktikan kedua arah dengan cabang batas. Implikasi: bila dua mediatriks sisi segitiga nondegenerat bertemu di O, d(O,P)=d(O,Q) dan d(O,Q)=d(O,R) memberi d(O,P)=d(O,R), jadi O juga pada mediatriks ketiga.

Kedua mediatriks awal pasti berpotongan: jika sejajar, tegak lurus masing-masing sisi yang tidak sejajar akan memaksa sisi sejajar lewat PERP2, bertentangan dengan nonkollinear.

Pada segitiga sama kaki, CA=CB, tarik CN perpendicular ke AB. Dari teorema mediatriks N titik tengah, atau kurangkan persamaan CA²=CN²+NA² dan CB²=CN²+NB², sehingga NA=NB. Sama juga untuk dua segitiga kanan dengan satu kaki dan hipotenusa yang sama: kaki sisa positif diberikan secara unik oleh akar $\sqrt{c^2-a^2}$. RT lalu memberi kesamaan sudut dan luas.

### 6.1 Relasi tinggi ke hipotenusa

ABC kanan di C, H kaki tinggi ke AB. Misalkan $AH=p,HB=q,CH=h$; p,q>0. Tiga penerapan:

```math
AC^2=p^2+h^2,\quad BC^2=q^2+h^2,\quad AC^2+BC^2=(p+q)^2.
```

Substitusi: $p^2+q^2+2h^2=p^2+2pq+q^2$, maka

```math
h^2=pq,\qquad AC^2=p^2+pq=p(p+q),\quad BC^2=q(p+q).
```

Tidak memakai kesebangunan. Jika p=4,q=9, h=6, AC=$2\sqrt{13}$, BC=$3\sqrt{13}$. 
Contoh lain: A,D ujung sisi bawah persegi panjang, B,C ujung atas, Q di antara B,C. Tinggi $AB=a$, $BQ=b,QC=c$; $AD=b+c$. Jika AQD kanan di Q, $AQ^2=a^2+b^2$, $DQ^2=a^2+c^2$, $AD^2=2a^2+b^2+c^2$ (melalui Pythagoras). Bandingkan dengan $(b+c)^2$ untuk memperoleh $a^2=bc$. 
Untuk dua ruas sejajar berpusat pada satu garis sumbu yang sama, tempatkan pusat pertama di (0,0), pusat kedua di (0,h), ujung-ujung P=(−a,0),Q=(a,0), X=(−b,h),Y=(b,h). Dengan kaki horizontal dan vertikal, $PX^2=QY^2=(a-b)^2+h^2$, dan $PY^2=QX^2=(a+b)^2+h^2$. Jadi refleksi kiri/kanan mempertahankan dua pasangan jarak ini. Transformasi umum dibuktikan lagi di Bab 10.

## 7. Model jarak dan kecukupan data

Tiang 12 m pada tanah datar, patok 5 m dari pangkal, kabel ideal lurus dari puncak: $\sqrt{12^2+5^2}=13$ m. Diagonal kawat dari puncak tiang 9 m pada sudut lapangan 12×16 m ke sudut lawan ialah $\sqrt{9^2+12^2+16^2}=\sqrt{481}$ m.

Ketinggian layang-layang dengan tali lurus 25 m, jarak horizontal 7 m adalah $\sqrt{625-49}=24$ m *di atas ketinggian tangan* bila tangan dijadikan pangkal; angin dan tali melengkung melanggar model. Menara tinggi 8 m, pengamat 15 m horizontal dari pangkal pada tanah datar dengan tinggi mata diabaikan, jarak garis pandang 17 m.

Lapangan persegi sisi 14 m, jarak sudut lawan $14\sqrt2$; titik pada perpanjangan salah satu sisi sejauh 6 m dari sudutnya, jarak ke vertex di sisi seberang pangkal perpanjangan dapat dihitung dari komponen horizontal 20 dan vertikal 14 (tentukan diagram!), $\sqrt{596}$. Bukan panjang lintasan berkelok.

Bergerak Selatan 4 km, Timur 7 km, Selatan 3 km pada peta lokal bidang: perpindahan (7,−7), jarak langsung $7\sqrt2$ km, lintasan 14 km. Bila mulai di kutub utara pada idealisasi bola, perjalanan selatan mengubah jarak sepanjang meridian dari kutub, timur sepanjang paralel tidak mengubah lintang. Jarak permukaan akhir dari kutub 4+3=7 km, tidak sama chord ruang; jika permukaan bumi sesungguhnya atau arah tidak mengikuti paralel diperlukan model lain.

Eksperimen koordinat: P=(−2,4), Q=(5,4), R=(−2,−1) membentuk siku di P; PQ=7, PR=5, QR=$\sqrt{74}$. Untuk A=(a,b), X=(x,y), gunakan segitiga kanan dengan kaki $|x-a|,|y-b|$ (jika salah satu nol, kasus garis). Maka $d^2=(x-a)^2+(y-b)^2$. Bab 6.3 akan membangun pengertian metrik dan generalisasi secara eksplisit.

**Kecukupan data.** Gambarkan tiga persegi yang dibangun keluar pada sisi-sisi segitiga kanan, luasnya u,v,w dengan w=u+v. Jika ditanya luas daerah segitiga, $A=\sqrt{uv}/2$. Jika hanya w=25, data belum cukup: pasangan u=9,v=16 memberi luas 6; u=12,v=13 memberi luas $\sqrt{156}/2$.

Jika u=9 dan w=25, v=16 dan A=6. Jika u=v dan w=32, u=v=16, A=8. Jika diketahui u+v=36 saja, tidak cukup; jika diketahui luas persegi sisi kaki u=4 dan v=9, A=3. Jika daerah yang ditanya luas persegi hipotenusa, cukup mengetahui total dua luas kaki; kebutuhan informasi bergantung sasaran. Latihan kecukupan ini sengaja baru, bukan rekonstruksi gambar R8.

Untuk contoh kecukupan berbasis perpotongan persegi (keluarga latihan R8 3.2 nomor 31), buat persegi bawah berlebar $s$, sisi atasnya horizontal, titik tengahnya H. Titik U terletak sejauh $s/2$ secara vertikal di atas H; V sama jauh di bawah H.

Kedua ujung sisi atas bersama U dan V membentuk persegi miring dengan diagonal s. Di kanan atas ada persegi kecil dengan sisi $s/2$.

Segitiga yang ingin kita ukur mempunyai alas sisi atas dan puncak V. Luasnya $s^2/4$.

Masalah ini dapat memberi lima jenis data alternatif. Kita hanya perlu salah satu data berikut:

1. Jika panjang sisi bawah adalah L, maka $s=L$.
2. Jika diagonal persegi miring adalah D, maka $s=D$.
3. Jika jarak vertikal total dari dasar persegi bawah ke U adalah J, maka $s=2J/3$.
4. Jika luas persegi kecil adalah K, maka $s^2=4K$.
5. Jika luas bagian persegi bawah di luar segitiga yang diminta adalah E, maka $3s^2/4=E$. Luas segitiga yang dicari adalah $E/3$.

Setiap hubungan digunakan secara terpisah. Tidak perlu menganggap kelima data diketahui sekaligus.

Jika yang diberikan jumlah luas dua daerah yang tidak berhubungan dan tidak memiliki relasi ukuran tetap, itu belum tentu cukup. Periksa syarat konstruksi, bukan hanya nama bangun.

## 8. Latihan

Sertakan satuan, asumsi siku-siku, panjang positif, dan alasan formula.

1. Persegi panjang 7×4 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

2. Persegi panjang 3×9 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

3. Persegi panjang 5×11 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

4. Persegi panjang 4.5×2 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

5. Persegi panjang 2.5×3.5 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

6. Persegi panjang 7×12 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

7. Persegi panjang 12×15 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

8. Persegi panjang 1.25×4 cm. Cari luas; jika dibagi diagonal berapa masing-masing?

9. Segitiga alas 3, tinggi 8. Luas?

10. Segitiga alas 9, tinggi 7. Luas?

11. Segitiga alas 12, tinggi 5. Luas?

12. Segitiga alas 2.5, tinggi 7. Luas?

13. Segitiga alas 12, tinggi 12. Luas?

14. Segitiga alas 4, tinggi 3. Luas?

15. Luas segitiga 35, tinggi 4, cari alas.

16. Luas segitiga 24, tinggi 3, cari alas.

17. Luas segitiga 42, tinggi 12, cari alas.

18. Luas segitiga 56, tinggi 7, cari alas.

19. Luas segitiga 15, tinggi 2.5, cari alas.

20. Trapesium alas 5,9, tinggi 4. Luas?

21. Trapesium alas 9,13, tinggi 7. Luas?

22. Trapesium alas 4,11, tinggi 6. Luas?

23. Trapesium alas 8,8, tinggi 3. Luas?

24. Trapesium alas 2.5,5.5, tinggi 4. Luas?

25. Trapesium alas 10,14, tinggi 5. Luas?

26. Trapesium satu alas 4, tinggi 6, luas 39. Cari alas lain.

27. Trapesium satu alas 7, tinggi 8, luas 76. Cari alas lain.

28. Trapesium satu alas 8, tinggi 2, luas 21. Cari alas lain.

29. Trapesium satu alas 9, tinggi 4, luas 28. Cari alas lain.

30. Segitiga kanan dengan kaki 2,3. Cari hipotenusa.

31. Segitiga kanan dengan kaki 5,9. Cari hipotenusa.

32. Segitiga kanan dengan kaki 7,11. Cari hipotenusa.

33. Segitiga kanan dengan kaki 8,15. Cari hipotenusa.

34. Segitiga kanan dengan kaki 7,24. Cari hipotenusa.

35. Segitiga kanan dengan kaki 10,24. Cari hipotenusa.

36. Segitiga kanan dengan kaki 4,12. Cari hipotenusa.

37. Segitiga kanan dengan kaki 12,16. Cari hipotenusa.

38. Segitiga kanan dengan kaki 6,6. Cari hipotenusa.

39. Segitiga kanan dengan kaki 13,14. Cari hipotenusa.

40. Segitiga kanan dengan kaki 9,40. Cari hipotenusa.

41. Segitiga kanan dengan kaki 11,60. Cari hipotenusa.

42. Kaki 5, hipotenusa 13, cari kaki lain.

43. Kaki 12, hipotenusa 13, cari kaki lain.

44. Kaki 8, hipotenusa 17, cari kaki lain.

45. Kaki 9, hipotenusa 15, cari kaki lain.

46. Kaki 7, hipotenusa 10, cari kaki lain.

47. Kaki 11, hipotenusa 19, cari kaki lain.

48. Kaki 20, hipotenusa 29, cari kaki lain.

49. Kaki 7, hipotenusa 25, cari kaki lain.

50. Persegi dan kubus masing-masing sisi 2. Diagonal bidang dan ruang?

51. Persegi dan kubus masing-masing sisi 3. Diagonal bidang dan ruang?

52. Persegi dan kubus masing-masing sisi 5. Diagonal bidang dan ruang?

53. Persegi dan kubus masing-masing sisi 7. Diagonal bidang dan ruang?

54. Persegi dan kubus masing-masing sisi 9. Diagonal bidang dan ruang?

55. Persegi dan kubus masing-masing sisi 13. Diagonal bidang dan ruang?

56. Balok 2×4×9. Diagonal ruang?

57. Balok 3×5×7. Diagonal ruang?

58. Balok 6×8×10. Diagonal ruang?

59. Balok 9×12×20. Diagonal ruang?

60. Balok 2×2×3. Diagonal ruang?

61. Balok 4×4×4. Diagonal ruang?

62. Rasio kaki 2:3, luas 48. Cari kedua kaki dan hipotenusa.

63. Rasio kaki 3:4, luas 150. Cari kedua kaki dan hipotenusa.

64. Rasio kaki 5:7, luas 70. Cari kedua kaki dan hipotenusa.

65. Rasio kaki 4:5, luas 160. Cari kedua kaki dan hipotenusa.

66. Rasio kaki 1:2, luas 36. Cari kedua kaki dan hipotenusa.

67. Tinggi dari sudut kanan membagi hipotenusa menjadi 4 dan 9. Cari tinggi dan kedua kaki.

68. Tinggi dari sudut kanan membagi hipotenusa menjadi 1 dan 16. Cari tinggi dan kedua kaki.

69. Tinggi dari sudut kanan membagi hipotenusa menjadi 9 dan 25. Cari tinggi dan kedua kaki.

70. Tinggi dari sudut kanan membagi hipotenusa menjadi 6 dan 10. Cari tinggi dan kedua kaki.

71. Tinggi dari sudut kanan membagi hipotenusa menjadi 3 dan 7. Cari tinggi dan kedua kaki.

72. Bangun tripel dari m=5,n=1. Verifikasi.

73. Bangun tripel dari m=5,n=3. Verifikasi.

74. Bangun tripel dari m=6,n=2. Verifikasi.

75. Bangun tripel dari m=7,n=2. Verifikasi.

76. Bangun tripel dari m=8,n=3. Verifikasi.

77. Bangun tripel dari m=9,n=4. Verifikasi.

78. Jaring-jaring kotak tanpa tutup alas persegi sisi 5, tinggi 2. Cari area bahan.

79. Jaring-jaring kotak tanpa tutup alas persegi sisi 8, tinggi 3. Cari area bahan.

80. Jaring-jaring kotak tanpa tutup alas persegi sisi 12, tinggi 4. Cari area bahan.

81. Jaring-jaring kotak tanpa tutup alas persegi sisi 9, tinggi 2. Cari area bahan.

82. Taman persegi panjang 8×12, jalur sudut siku lebar 1. Luas jalur?

83. Taman persegi panjang 10×15, jalur sudut siku lebar 2. Luas jalur?

84. Taman persegi panjang 5×9, jalur sudut siku lebar 1.5. Luas jalur?

85. Taman persegi panjang 6×7, jalur sudut siku lebar 0.5. Luas jalur?

86. Segiempat sederhana mempunyai diagonal tegak lurus panjang 7,8. Luas?

87. Segiempat sederhana mempunyai diagonal tegak lurus panjang 10,12. Luas?

88. Segiempat sederhana mempunyai diagonal tegak lurus panjang 9,14. Luas?

89. Segiempat sederhana mempunyai diagonal tegak lurus panjang 4,15. Luas?

90. Persegi sisi 4 1/2. Hitung unit penuh, strip, dan sudut.

91. Persegi panjang panjang √7, lebar √2. Luas?

92. Buktikan luas segitiga kanan dari RT dan persegi panjang.

93. Buktikan luas segitiga ketika kaki tinggi jatuh di luar alas.

94. Buktikan luas trapesium, termasuk tinggi yang jatuh di luar satu triangle.

95. Tenda segitiga alas 4, tinggi 3 m. Luas kain minimum?

96. Tiga persegi sisi 2,3,6 berjajar dengan dasar bersama. Selubung rectangle tinggi6; cari area kosong.

97. Dinding kolam panjang 20 m, kedalaman 2→6 m linear selama 15 m, lalu 5 m datar. Cari luas profil.

98. Tiga kavling lebar 8 m, panjang batas tegak lurus muka berturut 10,13,16,14. Area total?

99. Kolam 7×8 m, tile persegi sisi 0.5 m, harga hipotetis 15.000/unit. Berapa tile dan biaya?

100. Bila tinggi segitiga separuh alas dan luas 49, cari alas.

101. Rectangle sisi berbanding 2:7, luas 126. Dimensi?

102. Persegi luas sama dengan rectangle 5×20. Sisi?

103. Persegi sisi 6, luas baru 5 kali, sisi baru?

104. Bagi alas dalam lima bagian sama; buktikan rasio luas dua segitiga dari titik 1/5.

105. Dua segitiga kanan semua kaki dikali 5. Rasio lama:baru?

106. Dua kaki sama, area 18. Panjang kedua kaki dan hipotenusa?

107. Salah satu kaki 3/4 lainnya, luas 54. Panjang kaki?

108. Buktikan Pythagoras menggunakan empat RT; jelaskan mengapa bangun dalam persegi.

109. Buktikan c>a bila a,b>0.

110. Buktikan jarak minimum dari P ke garis dicapai oleh proyeksi N.

111. Buktikan dua arah mediatriks dengan M pada garis PQ sebagai kasus terpisah.

112. Buktikan tiga mediatriks segitiga bertemu.

113. Buktikan sudut segitiga 180 lewat tinggi di luar alas.

114. Buktikan dua sisi miring segitiga sama kaki memiliki proyeksi alas sama panjang.

115. Dua segitiga kanan memiliki hipotenusa 17 dan satu kaki 8. Buktikan kaki lain sama.

116. Dalam ABC kanan di C, tinggi CH membagi hipotenusa menjadi p,q. Buktikan h²=pq tanpa kesebangunan.

117. Segiempat dengan AD bawah, BC atas, Q pada BC, AQD kanan di Q. Tinggi t, BQ=4, QC=9. Cari t.

118. Dua ruas sejajar pada y=0,y=7, ujung x=±2 serta x=±5. Bandingkan dua jarak sisi yang sama dan silang.

119. Trapesium sisi kiri/kanan vertikal 5 dan 11, atas miring panjang 10 dan bawah mendatar. Cari panjang bawah.

120. Persegi area 81, diagonal? Persegi diagonal 12, area?

121. Persegi dalam dibentuk dari titik tengah sisi persegi luar. Buktikan rasio.

122. Mulai spiral panjang 1, tambah 1 tegak lurus panjang terakhir sebanyak 8 kali. Hasil?

123. Jarak peta datar: barat 8 km, selatan 6 km, timur 3 km. Jarak langsung?

124. Mulai di kutub utara, bergerak selatan 5 km, timur sepanjang paralel 4 km, selatan lagi 6 km. Jarak permukaan dari kutub pada bola ideal?

125. Kabel ideal dari puncak menara 24 m ke patok 7 m dari pangkal.

126. Tali layang 35 m lurus, jarak horizontal 21 m. Tinggi dari tangan?

127. TV rasio panjang:lebar 4:3, diagonal 20 cm. Area dan perubahan bila d dikali3?

128. Diagonal rectangle 20×21, diagonal persegi 9, diagonal kubus s.

129. Balok sisi a,b,c beralih ke ra,rb,rc, r>0. Rumus diagonal dan perubahan.

130. Buat segitiga dengan kaki 5 dan 11. Estimasikan hipotenusa lalu ukur.

131. Apakah data satu persegi hipotenusa luas 50 cukup untuk luas segitiga kanan?

132. Pada konfigurasi perpotongan persegi §7, luas persegi kecil 36. Luas segitiga bawah?

133. Konfigurasi sama; E bagian bawah tersisa 45. Cari luas segitiga.

134. Buktikan sifat sehadap, alternat, vertikal menggunakan hasil 5.2–5.3.

135. Cari jarak antara A=(−3,2), B=(4,−2) dari kaki sejajar sumbu.

136. Sketsa kaki horizontal/vertikal untuk A=(a,b) dan titik sebarang X=(x,y).

137. Buat persamaan rasional unit circle dari t=2/3; verifikasi tripel.

## 9. Evaluasi mandiri

1. Kaki kanan 12,35. Cari hipotenusa.

2. Kaki kanan 7,14. Cari hipotenusa.

3. Kaki kanan 8,6. Cari hipotenusa.

4. Kaki kanan 10,11. Cari hipotenusa.

5. Kaki 15, hipotenusa 17, kaki lain?

6. Kaki 13, hipotenusa 19, kaki lain?

7. Kaki 20, hipotenusa 25, kaki lain?

8. Trapesium alas 6,10, tinggi 4. Luas?

9. Trapesium alas 9,12, tinggi 8. Luas?

10. Trapesium alas 4,7, tinggi 2. Luas?

11. Diagonal balok 2,3,6?

12. Diagonal balok 4,8,19?

13. Diagonal balok 5,12,84?

14. Buktikan luas semua segitiga dengan N di luar dan di dalam.

15. Buktikan Pythagoras tanpa gambar asumsi persegi dalam.

16. Jika diagonal persegi 10, cari luas.

17. Uji data: satu kaki 12 dan hipotenusa 11. Sah?

18. Buktikan iff mediatriks, jelaskan proyeksi.

19. Tinggi membagi hipotenusa 5 dan 20. Semua ukuran utama?

20. Kolam profil 12 m, dari 1 ke3 secara linear selama 8 m, lalu 4 m mendatar. Luas?

21. Tiga squares model §7, diagonal miring 16, area segitiga?

22. Bila diketahui luas dua persegi kaki berjumlah 40, apakah area segitiga unik?

23. Bukti relasi tinggi dan sisi di persegi panjang AQD kanan di Q.

24. Arah kutub dan bidang: mengapa hasil berbeda?

25. Buktikan cukup satu hipotenusa dan satu kaki untuk menyamakan segitiga kanan pada RT.

## 10. Pembahasan latihan

1. $7\cdot4=28$ cm²; tiap segitiga 14 cm².

2. $3\cdot9=27$ cm²; tiap segitiga 13.5 cm².

3. $5\cdot11=55$ cm²; tiap segitiga 27.5 cm².

4. $4.5\cdot2=9$ cm²; tiap segitiga 4.5 cm².

5. $2.5\cdot3.5=8.75$ cm²; tiap segitiga 4.375 cm².

6. $7\cdot12=84$ cm²; tiap segitiga 42 cm².

7. $12\cdot15=180$ cm²; tiap segitiga 90 cm².

8. $1.25\cdot4=5$ cm²; tiap segitiga 2.5 cm².

9. $3\cdot8/2=12$.

10. $9\cdot7/2=31.5$.

11. $12\cdot5/2=30$.

12. $2.5\cdot7/2=8.75$.

13. $12\cdot12/2=72$.

14. $4\cdot3/2=6$.

15. $b=2(35)/4=17.5$.

16. $b=2(24)/3=16$.

17. $b=2(42)/12=7$.

18. $b=2(56)/7=16$.

19. $b=2(15)/2.5=12$.

20. $(5+9)4/2=28$.

21. $(9+13)7/2=77$.

22. $(4+11)6/2=45$.

23. $(8+8)3/2=24$.

24. $(2.5+5.5)4/2=16$.

25. $(10+14)5/2=60$.

26. $2(39)/6-4=9$.

27. $2(76)/8-7=12$.

28. $2(21)/2-8=13$.

29. $2(28)/4-9=5$.

30. $c=\sqrt{2^2+3^2}=\sqrt{13}$.

31. $c=\sqrt{5^2+9^2}=\sqrt{106}$.

32. $c=\sqrt{7^2+11^2}=\sqrt{170}$.

33. $c=\sqrt{8^2+15^2}=17$.

34. $c=\sqrt{7^2+24^2}=25$.

35. $c=\sqrt{10^2+24^2}=26$.

36. $c=\sqrt{4^2+12^2}=4\sqrt{10}$.

37. $c=\sqrt{12^2+16^2}=20$.

38. $c=\sqrt{6^2+6^2}=6\sqrt{2}$.

39. $c=\sqrt{13^2+14^2}=\sqrt{365}$.

40. $c=\sqrt{9^2+40^2}=41$.

41. $c=\sqrt{11^2+60^2}=61$.

42. $\sqrt{13^2-5^2}=12$.

43. $\sqrt{13^2-12^2}=5$.

44. $\sqrt{17^2-8^2}=15$.

45. $\sqrt{15^2-9^2}=12$.

46. $\sqrt{10^2-7^2}=\sqrt{51}$.

47. $\sqrt{19^2-11^2}=4\sqrt{15}$.

48. $\sqrt{29^2-20^2}=21$.

49. $\sqrt{25^2-7^2}=24$.

50. $2\sqrt2$ dan $2\sqrt3$.

51. $3\sqrt2$ dan $3\sqrt3$.

52. $5\sqrt2$ dan $5\sqrt3$.

53. $7\sqrt2$ dan $7\sqrt3$.

54. $9\sqrt2$ dan $9\sqrt3$.

55. $13\sqrt2$ dan $13\sqrt3$.

56. $\sqrt{4+16+81}=\sqrt{101}$.

57. $\sqrt{9+25+49}=\sqrt{83}$.

58. $\sqrt{36+64+100}=10\sqrt{2}$.

59. $\sqrt{81+144+400}=25$.

60. $\sqrt{4+4+9}=\sqrt{17}$.

61. $\sqrt{16+16+16}=4\sqrt{3}$.

62. $k^2=2(48)/(2\cdot3)=16$; kaki 8,12; hipotenusa $4\sqrt{13}$.

63. $k^2=2(150)/(3\cdot4)=25$; kaki 15,20; hipotenusa $25$.

64. $k^2=2(70)/(5\cdot7)=4$; kaki 10,14; hipotenusa $2\sqrt{74}$.

65. $k^2=2(160)/(4\cdot5)=16$; kaki 16,20; hipotenusa $4\sqrt{41}$.

66. $k^2=2(36)/(1\cdot2)=36$; kaki 6,12; hipotenusa $6\sqrt{5}$.

67. $h=\sqrt{36}=6$, $a=\sqrt{4(13)}=2\sqrt{13}$, $b=3\sqrt{13}$.

68. $h=\sqrt{16}=4$, $a=\sqrt{1(17)}=\sqrt{17}$, $b=4\sqrt{17}$.

69. $h=\sqrt{225}=15$, $a=\sqrt{9(34)}=3\sqrt{34}$, $b=5\sqrt{34}$.

70. $h=\sqrt{60}=2\sqrt{15}$, $a=\sqrt{6(16)}=4\sqrt{6}$, $b=4\sqrt{10}$.

71. $h=\sqrt{21}=\sqrt{21}$, $a=\sqrt{3(10)}=\sqrt{30}$, $b=\sqrt{70}$.

72. $(24,10,26)$, karena $576+100=676$.

73. $(16,30,34)$, karena $256+900=1156$.

74. $(32,24,40)$, karena $1024+576=1600$.

75. $(45,28,53)$, karena $2025+784=2809$.

76. $(55,48,73)$, karena $3025+2304=5329$.

77. $(65,72,97)$, karena $4225+5184=9409$.

78. $5^2+4(5)(2)=65$.

79. $8^2+4(8)(3)=160$.

80. $12^2+4(12)(4)=336$.

81. $9^2+4(9)(2)=153$.

82. $(8+2\cdot1)(12+2\cdot1)-96=44$.

83. $(10+2\cdot2)(15+2\cdot2)-150=116$.

84. $(5+2\cdot1.5)(9+2\cdot1.5)-45=51$.

85. $(6+2\cdot0.5)(7+2\cdot0.5)-42=14$.

86. $7\cdot8/2=28$.

87. $10\cdot12/2=60$.

88. $9\cdot14/2=63$.

89. $4\cdot15/2=30$.

90. 16 + dua strip masing-masing 2 + sudut 1/4 = 20 1/4.

91. √14 satuan persegi; formula diasumsikan untuk panjang real positif.

92. Bagi persegi panjang oleh diagonal, dua segitiga RT sama luas; satu adalah setengah hasil kali kaki.

93. Segitiga besar dikurangi segitiga ekstra kanan: 1/2(b+v)h−1/2 vh=bh/2.

94. Diagonal interior membagi dua segitiga dengan tinggi sama h; formula segitiga sah bahkan jika kaki tinggi pada perpanjangan.

95. 6 m²; abaikan lipatan/jahitan.

96. 6(2+3+6)−(4+9+36)=17.

97. Trapesium (2+6)15/2=60, rectangle 5×6=30, total 90 m².

98. 8/2[(10+13)+(13+16)+(16+14)]=328 m².

99. 56/0.25=224, biaya 3.360.000 rupiah, abaikan cadangan.

100. 49=b²/4, b=14.

101. 14t²=126, t=3, sisi 6 dan21.

102. √100=10.

103. 6√5.

104. Tinggi sama, luas 1:4. Jika pada 1/4, rasio 1:3.

105. 1:25; hipotenusa berubah 1:5.

106. a²/2=18, a=6, c=6√2.

107. 3k·4k/2=54, k=3, kaki 9,12, c=15.

108. Empat sisi c, setiap sudut bersama dua sudut lancip membentuk lurus; karena dua lancip berjumlah 90, sudut dalam 90. Luas besar=2ab+c²; ekspansi menghasilkan a²+b²=c².

109. c²=a²+b²>a²; c,a positif, sehingga c>a.

110. Untuk X≠N, PX²=PN²+NX²>PN².

111. Jika M pada mediatriks, RT/Pythagoras menyamakan jarak (jika M=O langsung). Jika jarak sama, proyeksi pada PQ mempunyai jarak sama ke P dan Q; tidak bisa di luar karena SEG. Maka titik tengah. Jika M pada PQ sendiri, M=O.

112. Dua mediatriks pertama berpotongan sebab tidak sejajar; kesamaan jarak berantai ke tiga vertex menyatakan titik itu di mediatriks ketiga.

113. Untuk posisi C–N dan B di sisi lain, ∠BAN=A+∠CAN. Dua segitiga kanan memberi ∠BAN+B=90, ∠CAN+180−C=90; eliminasi menghasilkan A+B+C=180.

114. C berjarak sama ke A,B, maka di mediatriks; kaki perpendicular di midpoint.

115. Keduanya √(289−64)=15; RT menyamakan lainnya.

116. Jumlah AC²=p²+h² dan BC²=q²+h² sama (p+q)². Kurangi p²+q², bagi2.

117. Relasi t²=4·9=36; t=6.

118. Pasangan sisi sama √(3²+7²)=√58, pasangan melintang √(7²+7²)=7√2.

119. Selisih ketinggian 6; kaki horizontal √(100−36)=8.

120. 9√2; 12²/2=72.

121. 4 segitiga sudut luas masing-masing s²/8; s²−4(s²/8)=s²/2.

122. √(1+8)=3.

123. √(5²+6²)=√61 km; lintasan 17 km.

124. 11 km; timur tidak mengubah lintang, chord belum dihitung.

125. √(576+49)=25 m.

126. √(1225−441)=28 m.

127. t=4, area 16·12=192 cm²; 9 kali.

128. 29; 9√2; s√3.

129. √(a²+b²+c²); baru r kali lama.

130. Teori √146≈12.08; pengukuran bergantung alat dan bukan bukti.

131. Tidak; u=25,v=25 memberi 12.5, u=1,v=49 memberi 3.5.

132. s²=144, s²/4=36.

133. E/3=15.

134. Untuk garis sejajar pilih perpendicular bersama yang sah dan dua right triangles memiliki sudut sama di Q, sehingga komplemen sama. Sudut alternat via vertikal. Vertikal sama karena kedua suplementer sudut bersama.

135. Kaki 7,4, jarak √65.

136. Kaki |x−a| dan |y−b|, d²=(x−a)²+(y−b)²; jika satu nol gunakan jarak garis.

137. x=5/13,y=12/13; 25+144=169. Klasifikasi semua tripel nanti.

## 11. Pembahasan evaluasi

1. $37$.

2. $7\sqrt{5}$.

3. $10$.

4. $\sqrt{221}$.

5. $8$.

6. $8\sqrt{3}$.

7. $15$.

8. $32$.

9. $84$.

10. $11$.

11. $7$.

12. $21$.

13. $85$.

14. Dalam: tambah dua luas kanan, alas bagian u+v=b. Luar: kurangi luas kanan besar dan kecil, selisih alas b. Ujung: RT.

15. RT memberi empat hipotenusa sama; di tiap vertex dua sudut lancip komplemen, sehingga sudut dalam siku. Bandingkan luas.

16. 100/2=50.

17. Tidak: c harus >a pada segitiga proper.

18. Proyeksi H, kuadrat jarak ke P,Q beda hanya HP²−HQ²; kesamaan memaksa midpoint oleh SEG. Arah sebaliknya sama. Kasus M pada garis: midpoint.

19. h=√100=10, hipotenusa25, kaki √125=5√5 dan √500=10√5.

20. (1+3)8/2+3·4=28.

21. s=16, s²/4=64.

22. Tidak; misal 20,20 vs 16,24 memberi luas berbeda.

23. AD²=(b+c)², juga AQ²+DQ²=2a²+b²+c², sehingga a²=bc.

24. Model bola mempertahankan jarak meridian dari kutub saat bergerak di paralel; geometri bidang memakai Pythagoras pada perpindahan kartesius.

25. Kaki tersisa akar unik positif dari c²−a², kedua kaki sama, RT berlaku.

## 12. Gerbang penguasaan dan kredit

Target 20/25 evaluasi, benar seluruh butir bukti dan kecukupan. Jika salah model, gambar ulang; jika salah akar, kembali ke Bab 3.3. R8 §§3.1–3.2 dan R1 §5.3 dibaca lengkap; audit silang Bab 5 melengkapi RT, PD, sudut dan transversal.

Aksioma pengukuran, teorema dan model fisik dipisahkan. Bukti converse analitik dan pengembangan distance metric dilanjutkan pada Bab 6.3; kesamaan tiga sisi menyusul pada kongruensi. Materi R1 §8.2 dan R8 Bab 4 tidak ditandai selesai sebelum seluruh konsep dan latihan khususnya ditulis.
