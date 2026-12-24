# Bab 7.1 — Mediatriks, lingkar luar, dan segitiga sama kaki

**Sumber:** R8 Bab 5 §§1–2, hlm. 123–148 hingga sebelum §3. Jarak, Pythagoras dan mediatriks telah diperkenalkan pada Bab 6.2–6.3; sekarang kita gunakan untuk konstruksi, lingkar luar, dan bentuk berulang. Pada dua lingkaran berpotongan, klaim yang tepat mengenai garis pusat akan dibedakan dari ruas pusat.

## 1. Bahasa dan strategi

| Istilah | Asal | Definisi dan dasar |
|---|---|---|
| Lemma | Yunani *lēmma*, sesuatu yang diterima/diambil. | Hasil bantu yang dibuktikan untuk memungkinkan teorema utama. Bukan aksioma hanya karena disebut lemma. |
| Titik tengah | Latin *medius*, tengah, untuk padanan *midpoint*. | Titik di ruas dengan jarak sama ke dua ujung, unik dari SEG. |
| Mediatriks | Latin *medius*; juga garis sumbu atau *perpendicular bisector*. | Garis melalui titik tengah ruas nonnol dan perpendicular penyangganya. |
| Lingkar luar (*circumcircle*) | Latin *circum*, mengelilingi. | Lingkaran melalui semua vertex suatu segitiga nondegenerat. |
| Pusat lingkar luar | Latin *centrum*, pusat. | Titik perpotongan ketiga mediatriks, dibuktikan unik. |
| Belah ketupat (*rhombus*) | Yunani *rhombos*, benda berputar/bentuk belah. | Jajargenjang dengan empat sisi sama panjang. |
| Akor (*chord*) | Yunani *chordē*, senar. | Ruas dengan kedua ujung pada lingkaran. Bukan busur. |
| Sama kaki (*isosceles*) | Yunani *isos* (sama), *skelos* (kaki). | Segitiga yang mempunyai setidaknya dua sisi sama panjang, termasuk sama sisi. |
| Sama sisi (*equilateral*) | Latin *aequus* (sama), *latus* (sisi). | Ketiga sisi sama panjang. |
| Korolari | Latin *corollarium*, hadiah tambahan. | Hasil yang mudah diperoleh dari teorema sebelumnya, tetap perlu alasan. |
| Keliling | Panjang sepanjang batas. | Jumlah panjang sisi sebuah poligon, satuan panjang. |

Eksperimen: tandai dua titik berjarak 8 cm. Cari lima titik yang diperkirakan mempunyai jarak sama dari keduanya. Gambar garis melalui titik tengah, tegak lurus ruas. Ukur jarak dan sudut dua ruas dari salah satu titik yang ditemukan menuju ujung. Pengukuran mendukung dugaan bahwa titik ekuidistan membentuk satu garis, dan sudut terhadap garis tersebut berpasangan sama. Bukti berikut menjelaskan mengapa semua titik ideal berperilaku begitu, tanpa bergantung pada penggaris.

## 2. Lemma dan teorema mediatriks

Pilih P≠Q. Lemma: jika X berada di garis PQ dan PX=QX, maka X berada di ruas PQ. Bukti kontradiksi: bila X berada di luar pada sisi P, urutan X–P–Q memberi XQ=XP+PQ oleh SEG, dan XQ=XP memberi PQ=0, bertentangan P≠Q. Bila di luar sisi Q, urutan P–Q–X memberi PX=PQ+QX; kesamaan PX=QX memberi PQ=0 lagi. Jadi X di dalam garis ruas, dan kesamaan jarak membuatnya titik tengah. Titik tidak dapat berimpit salah satu ujung karena ujung berbeda.

**Teorema 5-1 R8.** Untuk P≠Q, M ekuidistan dari P,Q jika dan hanya jika M berada pada mediatriks PQ.

Arah pertama: andaikan M berada pada mediatriks melalui O midpoint. Jika M=O, definisi midpoint memberi MP=MQ. Jika tidak, MPO dan MQO kanan di O, kaki MO bersama dan OP=OQ. RT memberi hipotenusa MP=MQ, juga sudut PMO dan OMQ sama. 

Arah sebaliknya: jika M berada pada garis PQ dan MP=MQ, lemma membuatnya O. Jika tidak, proyeksikan M ke garis PQ melalui X. Dari Pythagoras, $MP^2=MX^2+XP^2$ dan $MQ^2=MX^2+XQ^2$; jika X=P/Q, suku sesuai nol, relasi tetap benar. Kurangi suku bersama dan pakai jarak nonnegatif: XP=XQ. Lemma memaksa X=O. Maka M berada pada garis melalui O yang tegak lurus PQ, yaitu mediatriks unik. Bukti ini sengaja tidak mengasumsikan sejak awal kaki proyeksi berada di interior ruas.

Contoh: P=(−5,0), Q=(5,0), mediatriks x=0. Titik M=(0,12) memberi MP=MQ=13; titik (2,12) tidak ekuidistan karena kuadrat jarak 49+144 vs 9+144. Dua titik berbeda A,B yang sama-sama ekuidistan dari X,Y menentukan mediatriks XY sebagai garis AB. Namun ruas AB tidak otomatis melewati midpoint XY atau midpoint AB sama dengan midpoint XY. Contoh X=(−2,0),Y=(2,0),A=(0,3),B=(0,7): AB berada pada mediatriks XY, tetapi XY tidak berada pada mediatriks AB, yakni y=5. 

Jika sebuah garis L tegak lurus XY dan **memuat** suatu titik A dengan AX=AY, teorema membuat A pada mediatriks dan keunikan perpendicular melalui A berarti L adalah mediatriks. Bila informasi A∈L hilang, kesimpulan tidak cukup.

## 3. Lingkar luar dan konstruksi

Untuk segitiga PQR, dua mediatriks PQ dan QR berpotongan: keduanya tidak sejajar karena jika sejajar, sisi PQ dan QR yang masing-masing tegak lurusnya akan sejajar, padahal titik P,Q,R nonkollinear. Misalkan O titik potong unik.

Teorema memberi OP=OQ dan OQ=OR, sehingga OP=OR. Jadi O berada juga pada mediatriks PR. Radius $r=OP>0$ menghasilkan lingkaran dengan ketiga vertex. Jika ada lingkaran lain melalui P,Q,R dengan pusat M, kesamaan ketiga jarak menempatkan M pada dua mediatriks awal, sehingga M=O dan radius sama. Itulah bukti keberadaan dan keunikan.
     
Tiga titik segaris berbeda tidak dapat berada pada sebuah lingkaran proper: substitusi garis menjadi persamaan kuadrat maksimum dua titik, atau mediatriks dua pasang berbeda sejajar tanpa perpotongan. Satu atau dua titik saja umumnya memberi tak hingga pusat potensial.

Pusat lingkar luar tidak selalu di interior segitiga: untuk A=(0,0),B=(8,0),C=(2,1), persamaan sumbu AB adalah x=4; samakan jarak ke A,C menghasilkan $16+y^2=(4-2)^2+(y-1)^2$, jadi y=−11/2, pusat di bawah alas.

Untuk segitiga kanan A=(0,0),B=(6,0),C=(0,8), pusat (3,4) berada di titik tengah hipotenusa, radius5. Kasus interior misal segitiga sama sisi. Hubungan klasifikasi sudut dan lokasi pusat akan diperdalam.

![Mediatriks, pusat lingkar luar, dan chord bersama](assets/bisectors.svg)

### 3.1 Langkah jangka dan penggaris

1. Beri ruas AB nonnol.
2. Atur jangka radius r lebih besar daripada AB/2. Pusat A dan B, gambarkan sepasang busur di satu sisi, perpotongan X. Dengan radius sama untuk kedua busur, AX=BX.
3. Dari A dan B gambarkan busur di sisi lainnya, radius pasangan sama (boleh berbeda dari langkah 2 tetapi tetap >AB/2). Perpotongan Y≠X. X,Y sama-sama ekuidistan dari A,B.
4. Tarik garis XY; oleh teorema dan dua titik unik, ini mediatriks AB. Titik potong dengan AB adalah midpoint.
   
Radius =AB/2 menghasilkan satu titik sentuh, tidak cukup untuk garis; radius lebih kecil tidak berpotongan. Jika kedua perpotongan dipilih pada sisi yang sama, gunakan radius pasangan berbeda agar X,Y berbeda. Keberadaan dua titik untuk r>AB/2 dapat dibuktikan secara analitik dengan menempatkan A=(−d/2,0),B=(d/2,0), lalu X,Y=(0,±√(r²−d²/4)); konstruksi tidak mengandalkan gambar yang kebetulan tepat.

Untuk menggambar lingkar luar, bangun dua mediatriks, perpotongannya O, atur jangka sepanjang OP, tarik lingkaran. Jika tiga titik mewakili kota pada peta datar, O sama jarak Euclidean; bukan selalu tempat terbaik secara biaya atau jaringan jalan.

Pusat cakram logam dapat diperoleh dengan menggambar dua chord yang tidak sejajar, mengonstruksi sumbu masing-masing, dan menemukan perpotongan. Jangan memilih dua chord sejajar: sumbu keduanya bisa berimpit, memberi satu garis bukan satu titik.

Perpendicular dari P di luar garis L: jangka pusat P radius melebihi jarak P ke L, potong L di A,B berbeda. Bangun titik Q dari dua busur sama radius pusat A dan B di sisi lain garis, lalu PQ mediatriks AB (P,Q ekuidistan); karena AB pada L, PQ⊥L.

Untuk paralel melalui P, buat garis perpendicular terhadap PQ pada P dengan prosedur dari titik pada garis; karena dua garis perpendicular pada PQ berarti sejajar, hasil sah. Bila P berada pada L cukup gunakan konstruksi tegak lurus dari titik pada garis, bukan memaksa "di luar".

## 4. Geometri jarak sama dalam aplikasi

Dua bangunan A=(2,3), B=(8,5) di dekat tepi lurus y=0. Lokasi dermaga M=(x,0) sama jarak bila $(x-2)^2+9=(x-8)^2+25$, sehingga $12x=76$ dan $x=19/3$. Ini titik perpotongan mediatriks AB dengan tepi. Bila mediatriks sejajar tepi dan berbeda, tidak ada solusi; bila berimpit, semua titik tepi memenuhi. Berbeda dari minimisasi total jarak; tujuan sini kesamaan, bukan jumlah.

Model menara penerima: pemancar berpusat O=(0,0), jangkauan cakram radius R=10. Dua tempat A=(1,2),B=(5,2). Jarak kabel sama iff x=3. Titik terjauh dari O yang masih berada dalam cakram ialah titik potong mediatriks dengan lingkar: $(3,\pm\sqrt{91})$.

Keduanya memenuhi d=10, tak ada lokasi dengan d>10 yang masih dalam cakram. Jika mediatriks singgung hanya satu; jika tidak memotong cakram tidak ada solusi, bukan memaksa tower di luar. Ini model hipotetis, tidak menyatakan aturan industri.

## 5. Belah ketupat dan chord

Belah ketupat PQMN memiliki PQ=QM=MN=NP. P dan M sama jauh dari Q,N, maka garis PM menjadi mediatriks QN. Q dan N sama jauh dari P,M, sehingga QN juga mediatriks PM. Diagonal saling tegak lurus dan saling membagi dua.

Untuk diagonal p,q, sisi $\sqrt{(p/2)^2+(q/2)^2}$. Jika p=10,q=24, sisi13. Sebaliknya jika dua diagonal segiempat sederhana saling membagi dua dan perpendicular, maka setiap sisi hipotenusa segitiga dengan kaki p/2 dan q/2, sehingga keempat sisi sama.

Diagonal yang saling membagi dua juga membuat sisi berhadapan perpindahan berlawanan/sama (koordinat ujung A=−C relatif midpoint, B=−D), jadi jajargenjang. Kedua relasi perlu; dua diagonal perpendicular saja tidak memaksa belah ketupat.

Untuk chord XY dari lingkaran pusat O, OX=OY=r. Teorema memberi O pada mediatriks chord. Jadi garis melalui O perpendicular chord pasti membagi chord dua (keunikan pada O); bila chord diameter, O adalah midpoint.

Dua lingkaran dengan pusat P≠Q, berpotongan di X,Y, masing-masing pusat sama jarak ke X,Y, jadi **garis** PQ adalah mediatriks XY. Akan tetapi ruas PQ belum tentu memuat midpoint chord seperti klaim tanpa batas pada R8 hlm.132: P=(0,0),r=3,Q=(1,0),s=2.2 menghasilkan x chord $(9-4.84+1)/2=2.58>1$, dan y=±√(9−2.58²) real bukan nol.

Garis pusat memotong midpoint di luar ruas pusat. Ruas PQ memuat midpoint hanya jika posisi proyeksi berada di antara kedua pusat. Lingkaran konsentris berbeda tidak punya dua perpotongan; jika identik, perpotongan tak hingga dan garis pusat tidak unik.

## 6. Segitiga sama kaki dan sama sisi

![Tinggi, pembagian alas dan sudut pada segitiga sama kaki](assets/isosceles.svg)

Misal ABC dengan AB=AC=s dan BC=b, dengan $0<b<2s$. A ekuidistan dari B,C. Jadi tinggi AH dari A adalah mediatriks BC, $BH=CH=b/2$. Segitiga ABH dan ACH kanan berbagi AH dan kaki separuh alas sama. RT memberi ∠B=∠C dan ∠BAH=∠HAC. Jadi tinggi dari puncak sekaligus median dan bisektor. Sudut di alas sama, $\angle B=\angle C=(180-\angle A)/2$. Sebaliknya kesamaan sudut alas memaksa sisi lawan sama akan dibuktikan pada kongruensi Bab 7 R8, bukan diasumsikan. 
     
Pythagoras memberi $h=\sqrt{s^2-b^2/4}$, luas $bh/2$. Jika s=13 dan b=10, h=12, luas60. Jika b=2s, h=0 dan bangun degenerat; b>2s tidak mungkin. Segitiga sama sisi sisi s: b=s, sehingga $h=\frac{s\sqrt3}{2}$, $A=s^2\sqrt3/4$.

Semua sudut sama karena setiap pasang sisi memberi kesamaan dua sudut berhadapan; bersama jumlah 180, masing-masing 60. Jika keliling p, s=p/3, luas $p^2\sqrt3/36$. Jika luas dikali k>0, sisi dikali √k. Jika seluruh sisi dikali r, luas r² kali.

Sama kaki kanan: kaki s,s, kedua sudut lain 45°, hipotenusa $s\sqrt2$; jika hipotenusa d, kaki $d/\sqrt2$.

Di lingkaran, dua radius OA=OB membentuk segitiga sama kaki. Jika ∠AOB=60°, dua sudut alas juga 60. Untuk menyimpulkan semua sisi sama sekarang kita dapat menggunakan koordinat/proyeksi atau konstruksi: bentuk AB dengan radius r dan segitiga sama sisi beralas AB, sudut di dua vertex alas 60.

Tetapi karena converse sudut sama belum diajarkan, lebih lurus gunakan RT: bagi chord AB di H dengan tinggi OH; ∠AOH=30. Dalam segitiga sama sisi sisi r, setelah dibagi dua, setengah sudut puncak juga 30 dan hipotenusa r.

Dua segitiga kanan memiliki satu sudut lancip 30 dan hipotenusa sama. Kesamaan kaki belum RT saja; dapat melalui kongruensi ASA nanti atau konstruksi sinar unik dengan koordinat yang ditumpangkan: sejajarkan puncak, salin kedua sinar membentuk sudut 60 dan letakkan masing-masing endpoint pada jarak r yang unik di sinarnya; bangun sama sisi berpusat puncak tersebut memiliki endpoint sama.

Maka AB=r, area $r^2\sqrt3/4$. Argumen terakhir menggunakan kesetaraan posisi oleh rotasi kaku sebagai intuisi yang akan diformalisasi pada transformasi; untuk konstruksi jangka, bangun segitiga sama sisi terlebih dulu dan salin sinar menurut ukuran sudut unik.

### 6.1 Salin sudut dan bisektor dengan jangka

Untuk sudut asli POQ dengan O puncak, pilih P,Q pada sinar masing-masing dengan OP=OQ=r. Salin ke O' dengan dua endpoint P',Q' pada jarak r dan chord P'Q'=PQ melalui konstruksi jangka. Tinggi OM dan O'M' membagi chord dua sama panjang, dan Pythagoras memberi tinggi sama. RT menyamakan setengah sudut puncak; jumlah memberi ∠POQ=∠P'O'Q'.

Untuk sudut refleks, tentukan sektor luar sebagai 360 dikurangi sudut minor, bukan hanya chord; untuk nol/lurus tangani langsung karena segitiga degenerat. Bukti ini melengkapi Construction 1-3 dari Bab 5.2.
     
Untuk membagi sudut nondegenerat, ambil P,Q pada kedua sinar dengan radius sama dari O; gambar dua busur sama radius bertemu X pada sisi chord yang dipilih. O,X ekuidistan dari P,Q, sehingga OX mediatriks chord; bagian sinar dari O menuju midpoint membagi sudut minor berdasarkan hasil sama kaki.

Jika X berada di sisi O atau arah berlawanan, pilih sinar yang menuju midpoint, karena garis memiliki dua arah. Untuk sudut refleks pilih sinar lawan. Sebagai latihan konstruksi, buat sudut 90 dengan tegak lurus, 60 dengan segitiga sama sisi, 45 dengan membagi 90, 30 dengan membagi 60, 15 dengan selisih 60−45 atau pembagian 30; gabungkan 60+45=105, 90+30=120, 90+45=135, 60+90=150, 180−15=165. Ukuran ideal dibuktikan dengan teorema, bukan dari ketelitian busur.

### 6.2 Penalaran sudut bertingkat

Dua sisi kongruen dari sebuah segitiga sama kaki membentuk puncak. Jika perpanjang kedua sisi alas, sudut luar masing-masing suplementer sudut interior yang sama, jadi sama. Jika tarik garis sejajar alas memotong dua kaki, sudut yang sehadap dengan masing-masing sudut alas sama.

Jika dua titik X,Y pada alas BC memenuhi BX=YC, dengan X≠Y, keduanya simetris relatif midpoint H dari BC. Bahkan bila posisi X,Y tertukar, HX=HY; tinggi AH tegak lurus alas. Pythagoras memberi AX=AY; segitiga AXY sama kaki.

Rangkaian sudut: E,A,B segaris dalam urutan itu; D,C,B segaris dalam urutan itu; C dan D di sisi yang sama relatif garis AB. Misal BC=CA=AD, dan ∠ABC=x. Dalam ABC, BC=CA, sehingga ∠BAC=x dan ∠BCA=180−2x. Sudut ∠ACD=2x sebagai suplementer. CA=AD dalam ACD memberi ∠ADC=2x, ∠CAD=180−4x. Di A, ∠EAD=180−∠DAC−∠CAB=3x. Syarat susunan titik menjamin sektor yang ditambah tidak bertumpang tindih; jangan menjumlahkan sudut bernama sama di gambar yang berbeda tanpa konfigurasi.

## 7. Model luas permukaan

Rumah: fasad persegi panjang lebar 12 m, tinggi tembok 8 m; atap segitiga sama kaki dengan tiap kaki miring 10 m. Tinggi segitiga $\sqrt{100-36}=8$ m, luas segitiga48 m²; total fasad144 m². Jika satu kaleng cat menutup 11 m² dan harga hipotetis 35.000 rupiah, kebutuhan $\lceil144/11\rceil=14$ kaleng, total490.000. Model tidak mengurangi jendela/pintu atau menambah lapisan; kebutuhan nyata dapat berbeda.
     
Kabin alas rectangle W×L, tinggi dinding H, atap dua persegi panjang miring dengan panjang miring s, dua gable segitiga sama kaki di muka dan belakang. Tinggi gable $h=\sqrt{s^2-(W/2)^2}$. Luas tanpa lantai: dua dinding panjang $2LH$, dua dinding ujung $2WH$, dua gable $Wh$, dua bidang atap $2Ls$. Contoh W=6,L=9,H=4,s=5: h=4, total 72+48+24+90=234 m². 
     
Ambil $O=(0,0)$, $M=(0,1)$, $P=(1,0)$ dan $Q=(1+\sqrt2,0)$. Segitiga MOP siku-siku dengan $MO=OP=1$, sehingga $MP=\sqrt2=PQ$.

Untuk panjang MQ, gunakan segitiga siku-siku OMQ. Panjang kaki-kakinya 1 dan $1+\sqrt2$.

```math
MQ=\sqrt{1+(1+\sqrt2)^2}=\sqrt{4+2\sqrt2}.
```

Pada segitiga MPQ yang sama kaki, sudut di P adalah suplemen dari 45°, yaitu 135°. Dua sudut alas sama besar, masing-masing 22,5°.

Sudut QMO pada M adalah $45^\circ+22{,}5^\circ=67{,}5^\circ$. Contoh ini menghubungkan perhitungan akar dengan penalaran sudut.

## 8. Latihan

Tulis alasan teorema, bukan hanya angka.
1. Belah ketupat diagonal 6 dan 8. Sisi?

2. Belah ketupat diagonal 10 dan 24. Sisi?

3. Belah ketupat diagonal 14 dan 48. Sisi?

4. Belah ketupat diagonal 8 dan 12. Sisi?

5. Belah ketupat diagonal 18 dan 80. Sisi?

6. Belah ketupat diagonal 20 dan 30. Sisi?

7. Belah ketupat diagonal 4 dan 22. Sisi?

8. Segitiga sama kaki dengan sudut puncak 20°. Cari sudut alas.

9. Segitiga sama kaki dengan sudut puncak 32°. Cari sudut alas.

10. Segitiga sama kaki dengan sudut puncak 42°. Cari sudut alas.

11. Segitiga sama kaki dengan sudut puncak 55°. Cari sudut alas.

12. Segitiga sama kaki dengan sudut puncak 60°. Cari sudut alas.

13. Segitiga sama kaki dengan sudut puncak 76°. Cari sudut alas.

14. Segitiga sama kaki dengan sudut puncak 90°. Cari sudut alas.

15. Segitiga sama kaki dengan sudut puncak 112°. Cari sudut alas.

16. Segitiga sama kaki dengan sudut puncak 126°. Cari sudut alas.

17. Segitiga sama kaki dengan sudut puncak 152°. Cari sudut alas.

18. Sudut alas segitiga sama kaki 17°. Cari puncak.

19. Sudut alas segitiga sama kaki 24°. Cari puncak.

20. Sudut alas segitiga sama kaki 35°. Cari puncak.

21. Sudut alas segitiga sama kaki 42°. Cari puncak.

22. Sudut alas segitiga sama kaki 47°. Cari puncak.

23. Sudut alas segitiga sama kaki 52°. Cari puncak.

24. Sudut alas segitiga sama kaki 60°. Cari puncak.

25. Sudut alas segitiga sama kaki 72°. Cari puncak.

26. Sudut alas segitiga sama kaki 84°. Cari puncak.

27. Segitiga sama kaki, kaki 5, alas 6. Tinggi dan luas?

28. Segitiga sama kaki, kaki 13, alas 10. Tinggi dan luas?

29. Segitiga sama kaki, kaki 10, alas 12. Tinggi dan luas?

30. Segitiga sama kaki, kaki 8, alas 6. Tinggi dan luas?

31. Segitiga sama kaki, kaki 15, alas 18. Tinggi dan luas?

32. Segitiga sama kaki, kaki 7, alas 4. Tinggi dan luas?

33. Segitiga sama kaki, kaki 9, alas 10. Tinggi dan luas?

34. Segitiga sama kaki, kaki 6, alas 8. Tinggi dan luas?

35. Segitiga sama kaki, kaki 12, alas 14. Tinggi dan luas?

36. Segitiga sama sisi panjang 2. Tinggi, luas?

37. Segitiga sama sisi panjang 4. Tinggi, luas?

38. Segitiga sama sisi panjang 5. Tinggi, luas?

39. Segitiga sama sisi panjang 8. Tinggi, luas?

40. Segitiga sama sisi panjang 9. Tinggi, luas?

41. Segitiga sama sisi panjang 12. Tinggi, luas?

42. Segitiga sama sisi panjang 14. Tinggi, luas?

43. Segitiga sama sisi panjang 16. Tinggi, luas?

44. Segitiga sama sisi keliling 15. Panjang sisi, luas?

45. Segitiga sama sisi keliling 21. Panjang sisi, luas?

46. Segitiga sama sisi keliling 24. Panjang sisi, luas?

47. Segitiga sama sisi keliling 36. Panjang sisi, luas?

48. Segitiga sama sisi keliling 45. Panjang sisi, luas?

49. Segitiga sama sisi keliling 60. Panjang sisi, luas?

50. Segitiga siku sama kaki hipotenusa 4. Kaki?

51. Segitiga siku sama kaki hipotenusa 7. Kaki?

52. Segitiga siku sama kaki hipotenusa 9. Kaki?

53. Segitiga siku sama kaki hipotenusa 12. Kaki?

54. Segitiga siku sama kaki hipotenusa 15. Kaki?

55. Dua radius lingkaran panjang 3 membentuk sudut pusat 60°. Luas segitiga antara radius dan chord?

56. Dua radius lingkaran panjang 5 membentuk sudut pusat 60°. Luas segitiga antara radius dan chord?

57. Dua radius lingkaran panjang 9 membentuk sudut pusat 60°. Luas segitiga antara radius dan chord?

58. Dua radius lingkaran panjang 12 membentuk sudut pusat 60°. Luas segitiga antara radius dan chord?

59. Ruas AB panjang 8 dengan M pada mediatriks, tinggi dari midpoint 3. Cari MA,MB.

60. Ruas AB panjang 24 dengan M pada mediatriks, tinggi dari midpoint 5. Cari MA,MB.

61. Ruas AB panjang 30 dengan M pada mediatriks, tinggi dari midpoint 8. Cari MA,MB.

62. Ruas AB panjang 48 dengan M pada mediatriks, tinggi dari midpoint 7. Cari MA,MB.

63. Ruas AB panjang 18 dengan M pada mediatriks, tinggi dari midpoint 4. Cari MA,MB.

64. Kabin W=8, L=10, H=5, sisi atap miring 5. Hitung area tanpa lantai.

65. Kabin W=6, L=8, H=3, sisi atap miring 5. Hitung area tanpa lantai.

66. Kabin W=10, L=12, H=4, sisi atap miring 13. Hitung area tanpa lantai.

67. Kabin W=12, L=9, H=4, sisi atap miring 10. Hitung area tanpa lantai.

68. Fasad rumah lebar 6, tembok 5, dua sisi atap 5. Cari luas muka.

69. Fasad rumah lebar 8, tembok 7, dua sisi atap 5. Cari luas muka.

70. Fasad rumah lebar 10, tembok 8, dua sisi atap 13. Cari luas muka.

71. Fasad rumah lebar 12, tembok 4, dua sisi atap 10. Cari luas muka.

72. P=(-3,0),Q=(5,0). Cari persamaan mediatriks dan satu titik ekuadistan.

73. P=(1,0),Q=(7,0). Cari persamaan mediatriks dan satu titik ekuadistan.

74. P=(-8,0),Q=(-2,0). Cari persamaan mediatriks dan satu titik ekuadistan.

75. P=(-6,0),Q=(6,0). Cari persamaan mediatriks dan satu titik ekuadistan.

76. Buktikan lemma di kedua kemungkinan X berada di luar PQ.

77. Buktikan teorema mediatriks dua arah dan kasus M=O.

78. Garis L perpendicular PQ dan M∈L, MP=MQ. Apakah L mediatriks?

79. Jika A,B pada mediatriks X,Y, apakah X,Y juga harus berada di mediatriks AB?

80. Buktikan belah ketupat mempunyai diagonal saling membagi dua tegak lurus.

81. Buktikan converse jika dua diagonal saling membagi dua dan perpendicular.

82. Jika hanya diagonal tegak lurus, apakah rhombus selalu?

83. Buktikan tiga mediatriks segitiga memiliki perpotongan tunggal.

84. Mengapa lingkar luar unik?

85. Tiga titik collinear berbeda, ada circle proper melalui semua?

86. Bagaimana mencari pusat disk logam yang bulat dengan jangka/penggaris?

87. Buktikan chord perpendicular dari pusat terbagi dua.

88. Dua lingkaran berpotongan di X,Y, buktikan garis pusat membagi chord; apakah ruas pusat selalu?

89. Dua busur pusat A,B dengan radius tepat AB/2: dapatkah membuat mediatriks dua titik?

90. Konstruksi perpendicular dari P di luar L dan garis paralel melalui P.

91. Penerima sinyal radius 5, pemancar origin, dua rumah A=(1,2),B=(5,2). Lokasi terjauh tetapi jarak kabel sama?

92. Tepi sungai y=0 dan lokasi A=(0,3),B=(4,1). Cari titik dermaga sama jarak.

93. Tiga kota pada A=(0,0),B=(8,0),C=(0,6). Pembangkit sama jarak di mana?

94. Segitiga sama kaki puncak A: buktikan tinggi dari A membagi alas dan sudut puncak.

95. Jika sudut puncak 180°, apakah segitiga sama kaki proper?

96. Buktikan sudut alas sama.

97. Buktikan ketiga sudut segitiga sama sisi 60°.

98. Buktikan formula luas sama sisi tanpa menghafal.

99. Buktikan salin sudut menggunakan dua radius sama dan chord sama.

100. Buktikan konstruksi bisektor dengan jangka.

101. Konstruksi sudut 15°,105°,135°,165° tanpa protractor.

102. Dua titik X,Y di alas sama kaki dengan BX=YC. Buktikan AX=AY.

103. Perpanjang dua alas sudut sama kaki. Mengapa sudut luar sama?

104. Garis sejajar alas memotong dua kaki, buktikan dua base angles segitiga kecil sama.

105. Buktikan panjang hipotenusa > kaki segitiga kanan proper.

106. Pada konfigurasi triple-angle §6.2, jika B=18°, hitung C pada ABC, C pada ACD, D, dan EAD.

107. Dua segitiga sama kaki kanan seperti §7: MO=OP=1, MP=PQ dan O,P,Q segaris. Cari MQ, Q, QMO.

108. Dobel semua sisi sama sisi. Faktor perubahan luas?

109. Fasad 8×5 m, atap dua kaki 5 m dan alas8. Area dan kaleng jika 10 m²/kaleng, harga 20.000.

110. Buktikan jika hipotenusa sama kaki kanan d maka kaki d/√2.

111. Tiga titik sama jarak dari satu vertex A pada radius r, apakah semuanya berpasangan sama jarak?

112. Buktikan area segitiga dari dua radius r dan sudut pusat60° adalah r²√3/4, tanpa mengasumsikan converse umum.

## 9. Evaluasi mandiri

1. Sudut puncak 28°; sudut alas?

2. Sudut puncak 64°; sudut alas?

3. Sudut puncak 95°; sudut alas?

4. Sudut puncak 128°; sudut alas?

5. Kaki 10, alas 16, tinggi dan area.

6. Kaki 17, alas 16, tinggi dan area.

7. Kaki 15, alas 24, tinggi dan area.

8. Kaki 8, alas 10, tinggi dan area.

9. Diagonal rhombus 12,16. Sisi?

10. Diagonal rhombus 18,24. Sisi?

11. Diagonal rhombus 16,30. Sisi?

12. Buktikan lemma dua arah urutan luar.

13. Jelaskan mengapa mediatriks iff dan kasus M di garis.

14. Buktikan pusat lingkar luar unik.

15. Circle A,B berpotongan dua titik. Apakah ruas pusat selalu memotong chord?

16. Konstruksi midpoint dengan busur radius > setengah ruas; apa yang terjadi bila radius lebih kecil?

17. Mediatriks AB x=4. Jangkauan penerima radius 5 dari origin; lokasi terjauh sama jarak?

18. Bagaimana membangun paralel melalui titik luar tanpa mengukur angle?

19. Buktikan segitiga sama kaki tinggi puncak adalah bisektor.

20. Sama sisi keliling 18, area?

21. Kabin lebar6 panjang8 tinggi dinding3, sisi atap5: area tanpa bawah.

22. Buktikan teorema salin sudut dengan panjang chord dan radius sama.

23. B=14° pada model triple-angle, EAD?

24. Dua base angle sama; apakah converse sudah boleh digunakan hanya karena pola?

25. Segitiga sama kaki memiliki sisi5, alas11. Sah?

## 10. Pembahasan latihan

1. $\sqrt{(6/2)^2+(8/2)^2}=5$.

2. $\sqrt{(10/2)^2+(24/2)^2}=13$.

3. $\sqrt{(14/2)^2+(48/2)^2}=25$.

4. $\sqrt{(8/2)^2+(12/2)^2}=2\sqrt{13}$.

5. $\sqrt{(18/2)^2+(80/2)^2}=41$.

6. $\sqrt{(20/2)^2+(30/2)^2}=5\sqrt{13}$.

7. $\sqrt{(4/2)^2+(22/2)^2}=5\sqrt{5}$.

8. $(180-20)/2=80^\circ$ masing-masing.

9. $(180-32)/2=74^\circ$ masing-masing.

10. $(180-42)/2=69^\circ$ masing-masing.

11. $(180-55)/2=62.5^\circ$ masing-masing.

12. $(180-60)/2=60^\circ$ masing-masing.

13. $(180-76)/2=52^\circ$ masing-masing.

14. $(180-90)/2=45^\circ$ masing-masing.

15. $(180-112)/2=34^\circ$ masing-masing.

16. $(180-126)/2=27^\circ$ masing-masing.

17. $(180-152)/2=14^\circ$ masing-masing.

18. $180-2(17)=146^\circ$.

19. $180-2(24)=132^\circ$.

20. $180-2(35)=110^\circ$.

21. $180-2(42)=96^\circ$.

22. $180-2(47)=86^\circ$.

23. $180-2(52)=76^\circ$.

24. $180-2(60)=60^\circ$.

25. $180-2(72)=36^\circ$.

26. $180-2(84)=12^\circ$.

27. $h=\sqrt{16}=4$, $A=6/2\cdot 4$.

28. $h=\sqrt{144}=12$, $A=10/2\cdot 12$.

29. $h=\sqrt{64}=8$, $A=12/2\cdot 8$.

30. $h=\sqrt{55}=\sqrt{55}$, $A=6/2\cdot \sqrt{55}$.

31. $h=\sqrt{144}=12$, $A=18/2\cdot 12$.

32. $h=\sqrt{45}=3\sqrt{5}$, $A=4/2\cdot 3\sqrt{5}$.

33. $h=\sqrt{56}=2\sqrt{14}$, $A=10/2\cdot 2\sqrt{14}$.

34. $h=\sqrt{20}=2\sqrt{5}$, $A=8/2\cdot 2\sqrt{5}$.

35. $h=\sqrt{95}=\sqrt{95}$, $A=14/2\cdot \sqrt{95}$.

36. $h=2\sqrt3/2$, $A=4\sqrt3/4$.

37. $h=4\sqrt3/2$, $A=16\sqrt3/4$.

38. $h=5\sqrt3/2$, $A=25\sqrt3/4$.

39. $h=8\sqrt3/2$, $A=64\sqrt3/4$.

40. $h=9\sqrt3/2$, $A=81\sqrt3/4$.

41. $h=12\sqrt3/2$, $A=144\sqrt3/4$.

42. $h=14\sqrt3/2$, $A=196\sqrt3/4$.

43. $h=16\sqrt3/2$, $A=256\sqrt3/4$.

44. $s=5$, $A=25\sqrt3/4$.

45. $s=7$, $A=49\sqrt3/4$.

46. $s=8$, $A=64\sqrt3/4$.

47. $s=12$, $A=144\sqrt3/4$.

48. $s=15$, $A=225\sqrt3/4$.

49. $s=20$, $A=400\sqrt3/4$.

50. $4/\sqrt2=4\sqrt2/2$.

51. $7/\sqrt2=7\sqrt2/2$.

52. $9/\sqrt2=9\sqrt2/2$.

53. $12/\sqrt2=12\sqrt2/2$.

54. $15/\sqrt2=15\sqrt2/2$.

55. Sama sisi; $A=9\sqrt3/4$.

56. Sama sisi; $A=25\sqrt3/4$.

57. Sama sisi; $A=81\sqrt3/4$.

58. Sama sisi; $A=144\sqrt3/4$.

59. Sama, $\sqrt{4^2+3^2}=5$.

60. Sama, $\sqrt{12^2+5^2}=13$.

61. Sama, $\sqrt{15^2+8^2}=17$.

62. Sama, $\sqrt{24^2+7^2}=25$.

63. Sama, $\sqrt{9^2+4^2}=\sqrt{97}$.

64. $h=3$, luas $2(10)(5)+2(8)(5)+8(3)+2(10)(5)=280+8(3)$.

65. $h=4$, luas $2(8)(3)+2(6)(3)+6(4)+2(8)(5)=164+6(4)$.

66. $h=12$, luas $2(12)(4)+2(10)(4)+10(12)+2(12)(13)=488+10(12)$.

67. $h=8$, luas $2(9)(4)+2(12)(4)+12(8)+2(9)(10)=348+12(8)$.

68. $h=4$, total $6(5)+6(4)/2=42$.

69. $h=3$, total $8(7)+8(3)/2=68$.

70. $h=12$, total $10(8)+10(12)/2=140$.

71. $h=8$, total $12(4)+12(8)/2=96$.

72. $x=1$, contoh $(1,4)$.

73. $x=4$, contoh $(4,4)$.

74. $x=-5$, contoh $(-5,4)$.

75. $x=0$, contoh $(0,4)$.

76. Jika X–P–Q: XQ=XP+PQ. Jika P–Q–X: PX=PQ+QX. Kesamaan jarak akan memberi PQ=0 pada keduanya, kontradiksi P≠Q.

77. Arah langsung RT pada dua segitiga kanan dengan kaki sama atau definisi midpoint. Converse: proyeksi X, Pythagoras memberi XP²=XQ²; lemma menunjukkan X midpoint. Jika M pada garis, lemma langsung.

78. Ya, teorema memberi M pada mediatriks dan PERP1 memberi keunikan garis itu.

79. Tidak. X=(−1,0),Y=(1,0),A=(0,3),B=(0,5): mediator AB y=4, tidak memuat X,Y.

80. Ujung satu diagonal sama jarak ke dua ujung lain, garis mereka mediatriks; ulangi untuk diagonal kedua.

81. Keempat sisi hypotenusa dari pasangan kaki separuh diagonal yang sama, RT memberi semua sama; perpindahan vertex yang berhadapan menunjukkan jajargenjang.

82. Tidak: A=(0,4),B=(3,0),C=(0,−2),D=(−3,0). Diagonal tegak lurus tetapi potong bukan midpoint AC, panjang sisi berbeda.

83. Dua tidak sejajar (sisi tidak sejajar), titik potong sama jarak tiga vertex, teorema memberi mediatriks ketiga.

84. Pusat harus sama jarak semua vertex; titik potong dua sumbu unik, radius satu jarak ke vertex.

85. Tidak, dua mediatriks pasangan berturut sejajar distinct; tidak ada pusat.

86. Gambar dua chord tak sejajar; perpotongan mediatriks adalah pusat.

87. Pusat ekuadistan endpoint, berarti berada di mediatriks; garis perpendicular di pusat unik.

88. Kedua pusat ekuadistan X,Y, garis pusat mediatriks. Ruas tidak selalu melalui midpoint, contoh pusat dan radius tak simetris pada §5.

89. Tidak, hanya tangent di midpoint; radius harus >AB/2 atau pilih dua radius berbeda.

90. Lingkar radius lebih besar dari jarak P-L memotong L di X,Y. Cari titik Q kedua ekuadistan. PQ perpendicular L. Buat garis perpendicular PQ melalui P, paralel L.

91. Mediatriks x=3. Potong x²+y²=25: (3,±4), dua lokasi sah.

92. x²+9=(x−4)²+1 ⇒8x=8 ⇒x=1.

93. Sumbu AB x=4, AC y=3, pusat (4,3), radius5.

94. A ekuadistan endpoint, berada pada mediatriks, tinggi lewat midpoint. Dua RT sama kaki-kaki, sudut puncak yang bersesuaian sama.

95. Tidak, dua sisi segaris menghasilkan degenerat.

96. Dua RT di kedua sisi tinggi memiliki kaki sama, RT memberi sudut alas bersesuaian sama.

97. Setiap pasangan sisi sama memberi pasangan sudut lawan sama; jumlah 180, masing-masing 60.

98. Tinggi separuh alas, h²=s²−s²/4=3s²/4, area sh/2=s²√3/4.

99. Tinggi segitiga sama kaki membagi chord; separuh chord dan hipotenusa sama, Pythagoras memberi tinggi sama; RT membuat sudut setengah sama.

100. P,Q pada dua sinar dengan OP=OQ. Titik busur X juga berjarak sama ke P,Q, garis OX mediatriks chord. Pada sudut minor arah menuju midpoint membagi sudut puncak.

101. 15=30/2; 105=60+45; 135=90+45; 165=180−15. 60 dari segitiga sama sisi, 90 perpendicular, 45 bisektor 90.

102. X,Y simetris relatif midpoint H, HX=HY. Pythagoras pada AHX,AHY atau kasus midpoint langsung.

103. Masing-masing suplementer dari sudut alas yang sama.

104. Sudut sehadap dengan sudut alas besar masing-masing sama, sehingga keduanya sama.

105. Kuadrat hypotenuse = kuadrat kaki + kuadrat kaki lain > kuadrat kaki; akar monoton positif.

106. 144°,36°,36°,54°; dua segitiga sama kaki dan supplement.

107. $MQ=\sqrt{4+2\sqrt2}$; sudut Q=22.5°, QMO=67.5°.

108. 4 karena A∝s².

109. h=3; atap12; total52; 6 kaleng, 120.000.

110. d²=2s², s positif.

111. Tidak; radius sama hanya menjamin segitiga A dengan dua endpoint sama kaki; chord tergantung sudut.

112. Buat segitiga sama sisi sisi r; angle puncak60, salin kedua sinar dan tempatkan endpoint jarak r yang unik. Bentuk sama; luas dari formula sama sisi.

## 11. Pembahasan evaluasi

1. $76^\circ$ masing-masing.

2. $58^\circ$ masing-masing.

3. $42.5^\circ$ masing-masing.

4. $26^\circ$ masing-masing.

5. $h=6$; $A=16/2\cdot6$.

6. $h=15$; $A=16/2\cdot15$.

7. $h=9$; $A=24/2\cdot9$.

8. $h=\sqrt{39}$; $A=10/2\cdot\sqrt{39}$.

9. $10$.

10. $15$.

11. $17$.

12. SEG memberi jarak lebih jauh sebesar PQ>0, jadi tidak mungkin sama.

13. RT pertama; converse proyeksi dan Pythagoras, lemma menunjukkan midpoint. M di garis langsung lemma.

14. Dua mediatriks tidak sejajar, potongan tunggal, titik sama jarak ketiganya dan setiap pusat wajib titik itu.

15. Garis pusat pasti mediatriks, ruas tidak selalu. Chord midpoint bisa berada di luar ruas pusat, misal §5.

16. Dua titik busur ekuadistan menetapkan mediatriks; jika terlalu kecil busur tidak berpotongan.

17. (4,±3).

18. Bangun perpendicular melalui titik itu ke garis awal; lalu perpendicular ke garis baru di titik tersebut.

19. Mediatriks membagi alas; dua segitiga kanan dengan kaki sama memberi sudut puncak sama.

20. s=6; 9√3.

21. h=4; 48+36+24+80=188.

22. Dua isosceles dibelah, hypotenuse dan separuh chord sama, Pythagoras tinggi sama, RT sudut sama.

23. 42°; C di ACD=28°, D=28°, A di ACD=124°, sudut luar A=180−124−14=42°.

24. Tidak, harus dibuktikan; pembuktian kongruensi menyusul. Teorema yang terbukti sekarang sisi sama ⇒ sudut lawan sama.

25. Tidak; b>2s, triangle inequality gagal.

## 12. Gerbang penguasaan

Target 20/25, benar seluruh soal implikasi dua arah dan konstruksi. Ulangi jangka jika masih memilih radius ≤ separuh alas; ulangi §2–3 jika menyamakan satu arah teorema dengan converse. Kredit R8 §§5.1–5.2 dan Construction 5-3, hlm. 123–148. Selanjutnya teorema sudut keliling, tangent, dan chord R8 §5.3.
