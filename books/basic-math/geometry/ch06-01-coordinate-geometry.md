# Bab 6.1 — Koordinat, jarak pada garis, persamaan, ruas dan sinar

**Sumber:** R8 Bab 2 §§1–3 hlm. 65–80; R1 Bab 8 §1 hlm. 191–197 dan Bab 10 §§1–2 hlm. 229–236. Bab 4.4 C–G sudah melatih persamaan dan grafik dari R2. Di sini kita membangun jembatan geometri dan sistem koordinat, termasuk representasi titik, ruas dan sinar analitik. Bukti Pythagoras dan jarak Euclidean lengkap menyusul; penggunaan sebagai rumus sementara dalam latihan ditandai.

## 1. Koordinat adalah alamat, bukan titik itu sendiri

Kamu mempunyai peta lantai. Letakkan titik origin pada suatu ubin, gambar garis mendatar dan tegak lurus, lalu pilih 1 ubin sebagai unit panjang. Perpotongan kisi (3,2) berarti bergerak tiga unit dalam arah positif sumbu pertama, lalu dua unit dalam arah positif sumbu kedua. Memilih origin lain mengubah alamat meskipun ubinnya tidak bergerak.

| Istilah | Etimologi | Arti dan status |
|---|---|---|
| Koordinat | Latin *co-* (bersama), *ordinare* (mengatur). | Bilangan yang menyatakan posisi relatif sistem pilihan. Penamaan dan definisi. |
| Sumbu (*axis*) | Latin *axis*, poros. | Garis bilangan berarah, berunit dan berpangkal pada origin. |
| Origin | Latin *origo*, asal. | Titik perpotongan kedua sumbu, koordinat (0,0). |
| Kuadran | Latin *quadrans*, seperempat. | Salah satu dari empat daerah terbuka di luar kedua sumbu. |
| Kartesius | Nama Latin René Descartes, *Cartesius*. | Sistem koordinat dari sumbu-sumbu yang digunakan bersama untuk menentukan titik. Di sini sumbu ortogonal dan unit sama. |
| Pasangan terurut | Latin *ordo*, urutan. | Dua komponen dengan posisi pertama dan kedua; (a,b)=(c,d) iff a=c,b=d. |
| Parameter | Yunani *para* (di samping) dan *metron* (ukuran). | Bilangan yang memilih suatu titik atau objek dari keluarga. |
| Vektor terletak | Latin *vector*, pembawa. | Pasangan titik berurutan dengan pangkal/ujung; dibedakan dari perpindahan bebas. |
| Kemiringan (*slope*) | Dalam arti bahasa Inggris, lereng. | Perubahan koordinat kedua per perubahan koordinat pertama, apabila penyebut bukan nol. |

Ambil origin $O$, sumbu pertama $x$ dan kedua $y$. Arah positif $y$ diperoleh dengan rotasi $90^\circ$ berlawanan arah jarum jam dari positif $x$ dalam konvensi sumber. Unit kedua sumbu sama. Proyeksikan $P$ secara tegak lurus ke sumbu $x$ dan ke sumbu $y$.

Setiap garis tegak lurus ini unik dari PERP1; mereka memotong sumbu masing-masing untuk memberikan satu bilangan real (bukan hanya bilangan bulat). Sebaliknya, dari dua bilangan real $a,b$ tarik garis sejajar sumbu kedua melalui alamat $a$ pada sumbu pertama dan sejajar sumbu pertama melalui alamat $b$ pada kedua.

Kedua garis tegak lurus satu sama lain dan berpotongan di satu titik. Jadi hubungan titik geometris dan pasangan bilangan merupakan korespondensi dua arah satu-ke-satu. Ditulis $P=(a,b)$; dalam pendekatan analitik bidang justru *didefinisikan* sebagai himpunan $\mathbb R^2=\{(a,b):a,b\in\mathbb R\}$, dengan struktur jarak kemudian.

![Kisi koordinat standar, titik pecahan dan peta hipotetis](assets/coordinate-map.svg)

Urutan tetap penting: $(2,-3)$ di kanan bawah, $(-3,2)$ di kiri atas. Koordinat $(-\sqrt2,3/4)$ sah: kiri sekitar 1,414 lalu naik 0,75; angka pendekatan bukan nilai eksaknya. Titik (0,4) berada di sumbu $y$, bukan kuadran I atau II.

Kuadran I $x>0,y>0$; II $x<0,y>0$; III $x<0,y<0$; IV $x>0,y<0$. Origin berada pada kedua sumbu. Garis $x=a$ memuat semua $(a,t)$ dengan $t\in\mathbb R$; vertikal dalam gambar standar. Garis $y=b$ memuat $(t,b)$; horizontal.

Maka $x=0$ adalah *sumbu y*, bukan sumbu x; $y=0$ ialah sumbu x. Semua garis $x=a$ saling sejajar dalam konvensi inklusif R8; setiap garis $x=a$ tegak lurus setiap garis $y=b$.

Dua sumbu juga dapat dipasang miring terhadap arah halaman (tetap tegak lurus satu sama lain). Misal sumbu baru pertama menunjuk ke atas halaman, sumbu kedua ke kiri. Titik lama $(4,1)$ menjadi $(1,-4)$ pada sistem baru.

Bila origin dipindah ke alamat lama $(2,-1)$ tanpa mengubah arah, titik lama $(4,1)$ menjadi $(2,2)$. Bila unit baru 2 unit lama, titik lama $(4,1)$ menjadi $(2,1/2)$. Gerakan titik tidak diperlukan. Jangan mencampurkan translasi fisik dengan perubahan kerangka koordinat.

Pada peta hipotetis di gambar, lokasi K, M, N mempunyai alamat tersendiri. Baca dari kisi, bukan mengira panjang dari gambar yang tidak berskala. Peta adalah model: kota dapat dipetakan secara terdistorsi, sehingga selisih koordinat yang tampil tidak otomatis merupakan jarak fisik sebenarnya.

Untuk ruang tiga dimensi, gunakan tiga arah saling tegak lurus dan origin $(0,0,0)$. Titik $(2,-1,5)$ mempunyai tiga komponen; $\mathbb R^3$ adalah himpunan semua triple real. Urutan wajib, ilustrasi perspektif hanya proyeksi.

Proyek panjang R1: lanjutkan setiap konsep koordinat ke 3D ketika dibahas, mencatat persamaan, sifat, bukti dan hal yang berubah. Pada bab ini mulai dari titik, ruas, sinar; jarak/lingkaran/bola, dilatasi/translasi, garis dan transformasi diperdalam selanjutnya.

## 2. Jarak pada satu garis

Dari $u= -4$ menuju $v=3$, perpindahan bertanda $v-u=7$. Arah berbalik memberi $u-v=-7$, namun panjang tetap 7. Definisikan nilai mutlak sebagai $\lvert z\rvert=z$ bila $z\ge0$, dan $-z$ bila $z<0$. Karena $\sqrt{z^2}=\lvert z\rvert$ (akar utama), berlaku

```math
d(u,v)=|v-u|=\sqrt{(v-u)^2}.
```

Jika $v\ge u$ dan kedua titik berada pada garis berunit, additivitas panjang SEG memberi $v-u$ (pakai origin atau titik terluar sebagai referensi). Jika $v<u$, tukar urutan oleh DIST2. Jarak kuadrat adalah $(v-u)^2$; satuannya unit kuadrat, bukan jarak. Nol sah tepat ketika titik berimpit, jadi jarak tidak selalu *strictly positive* sebagaimana frasa informal sumber. 

Contoh: $d(-3.5,1.25)=4.75$. $d(a,b)=d(b,a)$ karena membalik tanda di dalam nilai mutlak. Cari titik berjarak 6 dari −2: $|x+2|=6$ sehingga $x+2=6$ atau $-6$, yaitu $4,-8$. Secara umum $d(x,p)=h$ menghasilkan $x=p\pm h$ jika $h>0$, hanya $p$ jika $h=0$, tidak ada solusi bila $h<0$. Sebagai perluasan, $|x-p|\le h$ untuk $h\ge0$ menyatakan interval tertutup $[p-h,p+h]$; jangan keliru menafsirkan tanda negatif dalam pusat.

Pada satu garis horizontal, dua titik $(a,b),(c,b)$ mempunyai jarak $|c-a|$; vertikal analog. Ini memungkinkan menemukan segitiga kanan dengan kaki horizontal/vertikal, misal $(0,0),(0,4),(3,0)$ siku di origin.

Untuk panjang sisi miring, Bab 6.2 memberi Pythagoras, Bab 6.3 memberi formula jarak. Sebagai preview **gunakan** $d((a,b),(c,d))^2=(c-a)^2+(d-b)^2$, bukan mengklaim telah membuktikannya sekarang. Contoh $(0,0),(3,4),(6,0)$ mempunyai dua sisi miring dengan jarak kuadrat 25, jadi sama kaki.

Segitiga $(0,0),(4,0),(1,3)$ tidak kanan: tiga kuadrat sisi 16,10,18; tidak ada jumlah dua yang sama ketiga, menggunakan converse Pythagoras sebagai preview.

## 3. Grafik dan persamaan garis

Untuk ekspresi $F(x,y)$ dengan domain yang dinyatakan, grafik persamaan $F(x,y)=c$ adalah semua pasangan di domain yang memenuhi kesamaan. Ini himpunan, bukan sembarang sketsa. Jika persamaan $y=f(x)$, semua titiknya $(x,f(x))$.

Misal $y=2x$ mempunyai (−1,−2),(0,0),(1,2), dan semua $(t,2t)$ real. Analitik, pakai definisi garis $P+tD$ dengan $D\ne0,t\in\mathbb R$; maka grafik ini merupakan garis melalui origin dengan arah $(1,2)$. Hubungan definisi analitik dengan geometri sintetik akan diaudit pada unit garis lanjutan R1 dan R8.

Untuk $y=mx$, semua titik $(t,mt)$; kemiringan positif garis naik ke kanan, negatif turun ke kanan, nol mendatar. $y=-x$ membentuk segitiga dengan sumbu yang memiliki kaki sama panjang karena $|x|=|-x|$. $y=mx+b$ terdiri dari $(t,mt+b)=(0,b)+t(1,m)$; pergeseran semua titik vertikal sebesar $b$ memberi garis sejajar.

Garis melalui $(0,b)$, intersep $y$. $m_1=m_2$ berarti arah $(1,m)$ sama; bila $b_1=b_2$ berimpit, jika tidak maka garis paralel berbeda. Pada skala unit sama, membesarnya $|m|$ membuat garis lebih curam; jika skala gambar berlainan, tampilan saja bisa menipu.

**Contoh grafik:** $y=-3x+6$ memotong sumbu $y$ di $(0,6)$, sumbu $x$ di $(2,0)$, karena $0=-3x+6$. Titik ketiga $(1,3)$ memeriksa arah. Dua titik yang berbeda cukup bagi garis; tiga titik digunakan untuk menguji aritmetika. Bila $b=0$, kedua intersep dapat berimpit pada origin, sehingga pilih $x=1$ untuk titik kedua. Bila $m=0,b\ne0$, tidak ada intersep x; grafik mendatar.

Dari dua titik berbeda $P=(x_1,y_1),Q=(x_2,y_2)$ pada garis tak vertikal, $y_2-y_1=m(x_2-x_1)$ dengan mengurangkan dua persamaan. Karena $x_1\ne x_2$, 

```math
m=\frac{y_2-y_1}{x_2-x_1}.
```

Membalik urutan membalik tanda pembilang dan penyebut, hasil tetap. Geometris, pembilang adalah perubahan vertikal bertanda dan penyebut perubahan horizontal bertanda, bukan selalu panjang positif kaki segitiga.

Untuk $P=(-2,1),Q=(4,-2)$, $m=(-2-1)/(4+2)=-1/2$; $y-1=-\frac12(x+2)$, jadi $y=-x/2$. Dengan satu titik $P$ dan kemiringan $m$ diberikan, bentuk titik-kemiringan $y-y_1=m(x-x_1)$; penyebut tidak diperlukan. Jika menulis $(y-y_1)/(x-x_1)=m$, bentuk ini hanya berlaku untuk $x\ne x_1$; jangan membuang titik $P$ dari garis aslinya. Bentuk dua titik tanpa pembagian

```math
(x_2-x_1)(y-y_1)=(y_2-y_1)(x-x_1)
```

meliputi kasus vertikal juga. Bila $x_1=x_2$ tetapi $y_1\ne y_2$, hasil $x=x_1$, kemiringan tidak terdefinisi (bukan nol atau bilangan tak terhingga). Jika kedua titik sama, informasi tidak cukup untuk memutuskan satu garis.

Contoh irasional: $P=(\sqrt2,1),Q=(\sqrt2,5)$ membentuk garis vertikal $x=\sqrt2$. $P=(0,-2),Q=(\sqrt3,4)$ membentuk $m=6/\sqrt3=2\sqrt3$, $y=2\sqrt3 x-2$. Untuk $P=(\pi,2),Q=(1,5)$ bentuk $y-2=3(x-\pi)/(1-\pi)$ sah, karena $\pi\ne1$. Mengganti $\pi$ dengan desimal di tengah proses menghasilkan garis pendekatan lain.

Bentuk umum $Ax+By=C$ dengan $A,B$ tidak keduanya nol. Jika $B\ne0$, dapatkan $m=-A/B,b=C/B$; jika $B=0,A\ne0$, vertikal $x=C/A$. Bila A=B=0, $C=0$ menghasilkan seluruh bidang dan $C\ne0$ himpunan kosong, bukan garis. 

## 4. Ruas, sinar, garis dan vektor terletak

![Parameter yang sama, himpunan berbeda](assets/segment-ray-parameter.svg)

Untuk titik $P,Q$, tulis $D=Q-P$ sebagai perpindahan komponen demi komponen. Dengan notasi koordinat $P=(p_1,p_2)$ dan $Q=(q_1,q_2)$, $P+tD=(p_1+t(q_1-p_1),p_2+t(q_2-p_2))$. Skalar adalah satu bilangan pengali, bukan titik. Di sini penjumlahan pasangan berarti koordinat per koordinat; tidak berarti menjumlahkan dua titik fisik tanpa origin yang telah dipilih.

- Ruas $PQ$: $\{P+t(Q-P):0\le t\le1\}$, termasuk kedua ujung. Jika P=Q, hanya satu titik. Panjang ruas adalah $d(P,Q)$.
- Sinar dari $P$ melalui $Q$ untuk $Q\ne P$: formula yang sama dengan $t\ge0$.
- Garis melalui P,Q berbeda: formula yang sama dengan semua $t\in\mathbb R$ (preview untuk R1 §10.3).
- Vektor terletak $\overrightarrow{PQ}$ adalah pasangan titik berurutan; pangkal P dan ujung Q. Bila P≠Q, $\overrightarrow{PQ}\ne\overrightarrow{QP}$. Perpindahan bebasnya $D$ dan $-D$.

Untuk $P=(-3,1),Q=(3,7)$, $D=(6,6)$. Titik tengah $t=1/2$ adalah $(0,4)$, sepertiga $t=1/3$ adalah $(-1,3)$, dua pertiga $(1,5)$. $t=2$ di sinar dan garis tetapi tidak di ruas. $t=-1$ pada garis tetapi di luar sinar. Ruas dapat ditulis $(1-t)P+tQ$. Dengan $s=1-t$, ketika t bergerak dari 0 sampai 1, s bergerak dari 1 sampai 0. Jadi $PQ=QP$ sebagai himpunan. Bukan kesamaan vektor terletak.

Untuk $D=(3,-2)$ dan $P=(1,5)$, sinar $P+tD$ berisi $(7,1)$ untuk $t=2$, $(2,13/3)$ untuk $t=1/3$, dan pangkal jika $t=0$. Sinar dari $P$ dengan arah $cD$ untuk $c>0$ sama: jika $P+tD$ berada di sinar pertama, ambil $s=t/c\ge0$ agar $P+s(cD)=P+tD$. Sebaliknya ambil $t=sc$. Jika $c<0$, sinar lawan (berbagi pangkal saja). Jika $c=0$ arah hilang, himpunan hanya titik, bukan sinar.

Dua arah bukan nol $D,E$ sama arah iff $E=cD,c>0$; berlawanan iff $c<0$. Untuk vektor terletak di pangkal berbeda bandingkan simpangan $Q-P$ dan $N-M$, bukan posisi pangkalnya. Misalnya $D=(-2,3),E=(-6,9)$ sama arah dan E tiga kali panjang D; $(-4,6)$ juga sama, $(2,-3)$ justru lawan.

Arah nol tidak punya orientasi. Cari $N$ dari pangkal $M=(5,2)$ sehingga MN sama arah dan tiga kali panjang PQ, dengan $P=(1,3),Q=(-1,7)$. Maka $D=(-2,4)$, $N=M+3D=(-1,14)$. Jika panjangnya sepertiga, $N=(13/3,10/3)$.

Perbandingan panjang dari pengalian positif mengikuti homogeneitas jarak: dilatasi koordinat dengan faktor c mengubah panjang menjadi $c$ kali panjang semula; bukti dengan formula jarak nanti.

### 4.1 Citra ruas dan sinar

Untuk translasi $T(X)=X+B$:

```math
T(P+tD)=P+B+tD.
```

Jadi citra ruas adalah ruas antara $T(P)$ dan $T(Q)$; parameter tetap $[0,1]$. Citra sinar berawal di $T(P)$, arah D, parameter $\ge0$. Citra garis juga garis untuk semua real. Untuk refleksi origin $F(x,y)=(-x,-y)$, refleksi sumbu x $F(x,y)=(x,-y)$, refleksi sumbu y $F(x,y)=(-x,y)$, dan dilatasi $F(X)=rX$ ($r>0$), tiap aturan komponen memenuhi $F(P+tD)=F(P)+tF(D)$.

Karena $D\ne0$, semuanya mempertahankan arah baru bukan nol. Interval parameter tidak diganti, sehingga masing-masing dari empat jenis transformasi membawa ruas, sinar dan garis ke tipe yang sama. Bersama translasi, ini membuktikan seluruh sepuluh kasus ruas/sinar, plus lima kasus garis.

Bukti dua arah: setiap titik citra mempunyai parameter dari domain semula, dan setiap parameter di domain menghasilkan titik semula yang memiliki citra tersebut. Ini tidak menyatakan dilatasi mempertahankan panjang; hanya tipe himpunan.

Di ruang tiga dimensi, semua operasi dilakukan pada tiga komponen, misal P=(1,−2,5), Q=(7,4,−1), D=(6,6,−6). Titik sepertiga $(3,0,3)$, tengah $(4,1,2)$, dua pertiga $(5,2,1)$. Bukti pertukaran parameter dan kelipatan positif sama persis; arah tiga komponen nol tetap tidak sah. Di visualisasi fisika, vektor terletak di titik dapat mewakili gaya dengan besar dan arah, dan resultan ideal adalah penjumlahan vektor gaya.

Jangan menyimpulkan bahwa kecepatan langsung menunjuk resultan gaya: dalam model Newtonian resultan menentukan percepatan (pembagian massa), sedangkan kecepatan juga tergantung keadaan awal. Ini memperbaiki ambiguitas uraian fisik R1, bukan fakta yang diturunkan dari aljabar koordinat.

### 4.2 Tiga titik jajargenjang

Diberi tiga titik nonkollinear A,B,C tanpa urutan keliling. Bila A vertex yang bertetangga dengan B dan C, vertex lawan A adalah B+C−A; jika B vertex bersama, A+C−B; jika C, A+B−C. Bukti dengan parameter: dari C bergerak arah B−A menuju B+C−A, sedangkan dari B bergerak arah C−A menuju hasil sama.

Sisi yang berhadapan mempunyai perpindahan sama dan sejajar. Contoh A=(1,1),B=(4,2),C=(2,5), tiga kemungkinan (5,6),(−1,4),(3,−2). Untuk titik kollinear, konstruksi bisa degenerat menjadi garis dan bukan jajargenjang proper. Perhatikan soal sering tidak menentukan vertex mana yang dianggap diagonal.

## 5. Latihan

Kerjakan dengan kertas kisi berunit sama, dan gunakan bentuk eksak kecuali diminta estimasi.
1. Plot $(1,4)$ dan sebut letak.

2. Plot $(-3,2)$ dan sebut letak.

3. Plot $(-5,-4)$ dan sebut letak.

4. Plot $(2,-3)$ dan sebut letak.

5. Plot $(0,5)$ dan sebut letak.

6. Plot $(-4,0)$ dan sebut letak.

7. Plot $(0,0)$ dan sebut letak.

8. Plot $(0.5,-0.75)$ dan sebut letak.

9. Plot $(-2.4,1.6)$ dan sebut letak.

10. Plot $(1.3,3.5)$ dan sebut letak.

11. Plot $(-3.5,-1.2)$ dan sebut letak.

12. Plot $(5.5,-1.5)$ dan sebut letak.

13. Cari jarak dan kuadrat jarak antara -7 dan -2.

14. Cari jarak dan kuadrat jarak antara -5 dan 4.

15. Cari jarak dan kuadrat jarak antara 6 dan -3.

16. Cari jarak dan kuadrat jarak antara 3 dan 9.

17. Cari jarak dan kuadrat jarak antara 0 dan -8.

18. Cari jarak dan kuadrat jarak antara 2 dan 2.

19. Cari jarak dan kuadrat jarak antara -4.5 dan 1.5.

20. Cari jarak dan kuadrat jarak antara 0.75 dan -1.25.

21. Cari jarak dan kuadrat jarak antara 7 dan 15.

22. Cari jarak dan kuadrat jarak antara -9 dan -12.

23. Cari semua x pada garis dengan jarak 4 dari -3.

24. Cari semua x pada garis dengan jarak 3 dari 5.

25. Cari semua x pada garis dengan jarak 7 dari -2.

26. Cari semua x pada garis dengan jarak 0 dari 3.

27. Cari semua x pada garis dengan jarak -3 dari 4.

28. Cari semua x pada garis dengan jarak 9 dari 2.

29. Cari semua x pada garis dengan jarak 5 dari -5.

30. Cari semua x pada garis dengan jarak 2.5 dari 0.5.

31. Sketsa $y=2x+(3)$. Berikan tiga titik, slope dan intersep.

32. Sketsa $y=-3x+(4)$. Berikan tiga titik, slope dan intersep.

33. Sketsa $y=1x+(0)$. Berikan tiga titik, slope dan intersep.

34. Sketsa $y=-1x+(-6)$. Berikan tiga titik, slope dan intersep.

35. Sketsa $y=0x+(2)$. Berikan tiga titik, slope dan intersep.

36. Sketsa $y=4x+(-5)$. Berikan tiga titik, slope dan intersep.

37. Sketsa $y=-2x+(-1)$. Berikan tiga titik, slope dan intersep.

38. Sketsa $y=1x+(7)$. Berikan tiga titik, slope dan intersep.

39. Sketsa $y=3x+(1)$. Berikan tiga titik, slope dan intersep.

40. Sketsa $y=2x+(-5)$. Berikan tiga titik, slope dan intersep.

41. Sketsa $y=-4x+(0)$. Berikan tiga titik, slope dan intersep.

42. Cari slope dan persamaan garis melalui $(1,3),(4,8)$.

43. Cari slope dan persamaan garis melalui $(-3,2),(1,-4)$.

44. Cari slope dan persamaan garis melalui $(2,7),(2,-1)$.

45. Cari slope dan persamaan garis melalui $(4,1),(-2,1)$.

46. Cari slope dan persamaan garis melalui $(-5,-5),(1,-2)$.

47. Cari slope dan persamaan garis melalui $(0,4),(6,-2)$.

48. Cari slope dan persamaan garis melalui $(7,2),(-1,-3)$.

49. Cari slope dan persamaan garis melalui $(2,-1),(5,2)$.

50. Cari slope dan persamaan garis melalui $(0,0),(2,3)$.

51. Cari slope dan persamaan garis melalui $(-2,7),(-2,-3)$.

52. Cari slope dan persamaan garis melalui $(3,6),(3,6)$.

53. Slope -3 dan titik $(2,1)$. Tulis persamaan garis.

54. Slope 4 dan titik $(-1,5)$. Tulis persamaan garis.

55. Slope 0 dan titik $(3,-2)$. Tulis persamaan garis.

56. Slope 2 dan titik $(4,-3)$. Tulis persamaan garis.

57. Slope -1 dan titik $(-3,2)$. Tulis persamaan garis.

58. Slope 3 dan titik $(0,-4)$. Tulis persamaan garis.

59. Pada ruas $P=(-4,7),Q=(2,1)$, cari titik $t=1/3,1/2,2/3$.

60. Pada ruas $P=(3,-5),Q=(6,7)$, cari titik $t=1/3,1/2,2/3$.

61. Pada ruas $P=(0,1),Q=(-6,-5)$, cari titik $t=1/3,1/2,2/3$.

62. Pada ruas $P=(5,3),Q=(2,8)$, cari titik $t=1/3,1/2,2/3$.

63. Pada ruas $P=(1,2),Q=(9,4)$, cari titik $t=1/3,1/2,2/3$.

64. Pada ruas $P=(-3,-2),Q=(5,6)$, cari titik $t=1/3,1/2,2/3$.

65. P=(1,-3), Q=(4,6), M=(-2,5). Cari ujung agar MN sama arah PQ dan panjangnya (a) tiga kali, (b) sepertiga.

66. P=(0,2), Q=(-6,-1), M=(3,4). Cari ujung agar MN sama arah PQ dan panjangnya (a) tiga kali, (b) sepertiga.

67. P=(-2,1), Q=(2,3), M=(-1,8). Cari ujung agar MN sama arah PQ dan panjangnya (a) tiga kali, (b) sepertiga.

68. P=(1,2), Q=(7,5), M=(0,0). Cari ujung agar MN sama arah PQ dan panjangnya (a) tiga kali, (b) sepertiga.

69. P=(3,1), Q=(3,7), M=(4,2). Cari ujung agar MN sama arah PQ dan panjangnya (a) tiga kali, (b) sepertiga.

70. Ruas 3D $P=(0,2,1),Q=(6,-4,7)$. Cari sepertiga, tengah, dua pertiga.

71. Ruas 3D $P=(4,1,-5),Q=(-2,10,1)$. Cari sepertiga, tengah, dua pertiga.

72. Ruas 3D $P=(1,-3,2),Q=(4,3,-1)$. Cari sepertiga, tengah, dua pertiga.

73. Ruas 3D $P=(0,0,0),Q=(4,5,6)$. Cari sepertiga, tengah, dua pertiga.

74. P=(1,2,-3),Q=(4,5,0),M=(2,1,1). Dalam ruang, cari ujung MN dengan arah PQ dan panjang 3 atau 1/3 kali PQ.

75. P=(2,3,4),Q=(-1,3,-2),M=(5,-2,1). Dalam ruang, cari ujung MN dengan arah PQ dan panjang 3 atau 1/3 kali PQ.

76. P=(0,1,2),Q=(3,-2,5),M=(1,2,0). Dalam ruang, cari ujung MN dengan arah PQ dan panjang 3 atau 1/3 kali PQ.

77. Tiga vertex jajargenjang A=0,0, B=2,1, C=1,5 tanpa urutan. Cari tiga vertex keempat.

78. Tiga vertex jajargenjang A=2,3, B=6,4, C=1,7 tanpa urutan. Cari tiga vertex keempat.

79. Tiga vertex jajargenjang A=-3,1, B=0,2, C=-1,-2 tanpa urutan. Cari tiga vertex keempat.

80. Gambarkan $x=7$, $y=-2$. Hubungan arah dan titik potong?

81. Gambarkan $x=-3$, $y=5$. Hubungan arah dan titik potong?

82. Gambarkan $x=0$, $y=4$. Hubungan arah dan titik potong?

83. Gambarkan $x=-1$, $y=0$. Hubungan arah dan titik potong?

84. Plot $(-\sqrt3,1/2)$ dan $(\sqrt2,-2)$ secara eksak atau perkiraan yang diberi label.

85. Baca lokasi K,M,N pada peta hipotetis ilustrasi.

86. Titik layar lama (3,−5). Sumbu baru pertama mengarah ke atas, kedua ke kiri. Koordinat baru?

87. Titik lama (6,−2) dengan origin baru pada (2,3). Arah/skala sama. Koordinat baru?

88. Titik (7,4) dan unit baru setengah unit lama. Koordinat baru?

89. Pada kuadran II dan III, tentukan tanda pertama dan kedua. Apakah x=0 boleh di kuadran?

90. Apakah $(2,0)$ pada garis y=0 atau x=0? Mana sumbu x?

91. Segitiga dengan A=(0,0), B=(5,0), C=(0,2). Tunjukkan siku tanpa formula jarak.

92. Segitiga A=(0,0), B=(2,5), C=(4,0). Sama kaki? Gunakan rumus jarak sebagai preview.

93. Segitiga A=(0,0), B=(3,1), C=(4,4). Apakah siku? Formula jarak dan converse sebagai preview.

94. Gambarkan semua $(a,a)$ dan semua $(a,2a)$.

95. Tuliskan persamaan garis melalui $(\sqrt3,2)$ dan $(\sqrt3,-4)$.

96. Carilah slope dari $(0,2)$ ke $(\sqrt5,7)$.

97. Tuliskan garis melalui $(\pi,1)$ dan $(\sqrt2,3)$.

98. Garis dengan slope −1/3 melalui $(\sqrt3,2)$.

99. Gambarkan $y=3x+b$ untuk b=−4,−1,0,2,5. Apa hubungan?

100. Buktikan $PQ=QP$ sebagai ruas; bedakan vektor terletak.

101. Buktikan citra ruas dan sinar di bawah translasi, refleksi O, refleksi x, refleksi y, dilatasi r>0. Ulangi untuk garis.

102. Tentukan arah relatif (2,−6), (−1,3), (4,−12), dan (0,0).

103. Buktikan dua sinar pangkal sama dengan D dan 5D sama himpunan.

104. Untuk P=(2,5), Q=(6,1), titik (10,−3) dan (−2,9) pada ruas, sinar atau garis?

105. Mengapa koordinat ruang butuh triple, bukan pasangan?

106. Arah resultan dua gaya (2,−3) dan (−1,5) dari origin? Apakah pasti arah kecepatan?

## 6. Evaluasi mandiri

1. Hitung jarak dari -8 ke 3.

2. Hitung jarak dari 2 ke 6.

3. Hitung jarak dari -5 ke -1.

4. Sketsa $y=3x+(-2)$ dengan tiga titik.

5. Sketsa $y=-4x+(1)$ dengan tiga titik.

6. Sketsa $y=0x+(-3)$ dengan tiga titik.

7. Garis melalui $(-1,5),(3,-3)$.

8. Garis melalui $(2,7),(2,3)$.

9. Garis melalui $(-1,-2),(7,0)$.

10. Jarak x ke -4 adalah 3. Cari solusi.

11. Jarak x ke 1 adalah 0. Cari solusi.

12. Jarak x ke 2 adalah -1. Cari solusi.

13. Cari titik sepertiga ruas -1,4 ke 5,10.

14. Cari titik sepertiga ruas 3,2,-1 ke 0,5,8.

15. Apa koordinat K,M,N pada peta? Apakah jarak gambar pasti jarak asli?

16. Jelaskan pergantian koordinat bila origin baru pada (1,2), titik lama (4,6).

17. Berikan persamaan sumbu x dan sumbu y.

18. Buktikan slope tidak bergantung urutan dua titik berbeda x.

19. Apakah persamaan $(y-y_1)/(x-x_1)=m$ adalah seluruh garis?

20. Tentukan keanggotaan t=−2,0,1,3 pada ketiga objek parametrik.

21. Buktikan sinar arah D dan −D berbeda kecuali pangkal.

22. Hitung vertex lawan A=(1,2) dengan B=(3,5),C=(2,8) sebagai tetangga.

23. Apa citra sinar P+tD di bawah refleksi x?

24. Buktikan segitiga dengan satu kaki horizontal dan satu vertikal pada vertex yang sama adalah kanan.

25. Vektor arah (2,3,1) dan (−4,−6,−2) sama atau berlawanan?

## 7. Pembahasan latihan

1. Dari origin 1 unit kanan, 4 unit atas; I.

2. Dari origin 3 unit kiri, 2 unit atas; II.

3. Dari origin 5 unit kiri, 4 unit bawah; III.

4. Dari origin 2 unit kanan, 3 unit bawah; IV.

5. Dari origin 0 unit kanan, 5 unit atas; sumbu y.

6. Dari origin 4 unit kiri, 0 unit atas; sumbu x.

7. Dari origin 0 unit kanan, 0 unit atas; kedua sumbu/origin.

8. Dari origin 0.5 unit kanan, 0.75 unit bawah; IV.

9. Dari origin 2.4 unit kiri, 1.6 unit atas; II.

10. Dari origin 1.3 unit kanan, 3.5 unit atas; I.

11. Dari origin 3.5 unit kiri, 1.2 unit bawah; III.

12. Dari origin 5.5 unit kanan, 1.5 unit bawah; IV.

13. $|-2-(-7)|=5$; kuadrat 25.

14. $|4-(-5)|=9$; kuadrat 81.

15. $|-3-(6)|=9$; kuadrat 81.

16. $|9-(3)|=6$; kuadrat 36.

17. $|-8-(0)|=8$; kuadrat 64.

18. $|2-(2)|=0$; kuadrat 0.

19. $|1.5-(-4.5)|=6$; kuadrat 36.

20. $|-1.25-(0.75)|=2$; kuadrat 4.

21. $|15-(7)|=8$; kuadrat 64.

22. $|-12-(-9)|=3$; kuadrat 9.

23. $|x-(-3)|=4$; x=-7 atau x=1.

24. $|x-(5)|=3$; x=2 atau x=8.

25. $|x-(-2)|=7$; x=-9 atau x=5.

26. $|x-(3)|=0$; x=3.

27. $|x-(4)|=-3$; tidak ada solusi.

28. $|x-(2)|=9$; x=-7 atau x=11.

29. $|x-(-5)|=5$; x=-10 atau x=0.

30. $|x-(0.5)|=2.5$; x=-2 atau x=3.

31. Titik $(-1,1),(0,3),(1,5)$; slope 2, intersep y $(0,3)$; intersep x $(\frac{-3}{2},0)$.

32. Titik $(-1,7),(0,4),(1,1)$; slope -3, intersep y $(0,4)$; intersep x $(\frac{4}{3},0)$.

33. Titik $(-1,-1),(0,0),(1,1)$; slope 1, intersep y $(0,0)$; intersep x $(0,0)$.

34. Titik $(-1,-5),(0,-6),(1,-7)$; slope -1, intersep y $(0,-6)$; intersep x $(-6,0)$.

35. Titik $(-1,2),(0,2),(1,2)$; slope 0, intersep y $(0,2)$; tidak memotong sumbu x.

36. Titik $(-1,-9),(0,-5),(1,-1)$; slope 4, intersep y $(0,-5)$; intersep x $(\frac{5}{4},0)$.

37. Titik $(-1,1),(0,-1),(1,-3)$; slope -2, intersep y $(0,-1)$; intersep x $(\frac{-1}{2},0)$.

38. Titik $(-1,6),(0,7),(1,8)$; slope 1, intersep y $(0,7)$; intersep x $(-7,0)$.

39. Titik $(-1,-2),(0,1),(1,4)$; slope 3, intersep y $(0,1)$; intersep x $(\frac{-1}{3},0)$.

40. Titik $(-1,-7),(0,-5),(1,-3)$; slope 2, intersep y $(0,-5)$; intersep x $(\frac{5}{2},0)$.

41. Titik $(-1,4),(0,0),(1,-4)$; slope -4, intersep y $(0,0)$; intersep x $(0,0)$.

42.  $m=\frac{5}{3}$, $y-(3)=\frac{5}{3}(x-(1))$.

43.  $m=\frac{-3}{2}$, $y-(2)=\frac{-3}{2}(x-(-3))$.

44.  vertikal $x=2$, slope tak terdefinisi.

45.  $m=0$, $y-(1)=0(x-(4))$.

46.  $m=\frac{1}{2}$, $y-(-5)=\frac{1}{2}(x-(-5))$.

47.  $m=-1$, $y-(4)=-1(x-(0))$.

48.  $m=\frac{5}{8}$, $y-(2)=\frac{5}{8}(x-(7))$.

49.  $m=1$, $y-(-1)=1(x-(2))$.

50.  $m=\frac{3}{2}$, $y-(0)=\frac{3}{2}(x-(0))$.

51.  vertikal $x=-2$, slope tak terdefinisi.

52.  titik identik, garis tidak unik.

53. $y-(1)=-3(x-(2))$, yakni $y=-3x+(7)$.

54. $y-(5)=4(x-(-1))$, yakni $y=4x+(9)$.

55. $y-(-2)=0(x-(3))$, yakni $y=0x+(-2)$.

56. $y-(-3)=2(x-(4))$, yakni $y=2x+(-11)$.

57. $y-(2)=-1(x-(-3))$, yakni $y=-1x+(-1)$.

58. $y-(-4)=3(x-(0))$, yakni $y=3x+(-4)$.

59. $(-2,5)$, $(-1,4)$, $(0,3)$.

60. $(4,-1)$, $(\frac{9}{2},1)$, $(5,3)$.

61. $(-2,-1)$, $(-3,-2)$, $(-4,-3)$.

62. $(4,\frac{14}{3})$, $(\frac{7}{2},\frac{11}{2})$, $(3,\frac{19}{3})$.

63. $(\frac{11}{3},\frac{8}{3})$, $(5,3)$, $(\frac{19}{3},\frac{10}{3})$.

64. $(\frac{-1}{3},\frac{2}{3})$, $(1,2)$, $(\frac{7}{3},\frac{10}{3})$.

65. (a) $(7,32)$; (b) $(-1,8)$. Gunakan $M+c(Q-P)$.

66. (a) $(-15,-5)$; (b) $(1,3)$. Gunakan $M+c(Q-P)$.

67. (a) $(11,14)$; (b) $(\frac{1}{3},\frac{26}{3})$. Gunakan $M+c(Q-P)$.

68. (a) $(18,9)$; (b) $(2,1)$. Gunakan $M+c(Q-P)$.

69. (a) $(4,20)$; (b) $(4,4)$. Gunakan $M+c(Q-P)$.

70. $(2,0,3)$; $(3,-1,4)$; $(4,-2,5)$.

71. $(2,4,-3)$; $(1,\frac{11}{2},-2)$; $(0,7,-1)$.

72. $(2,-1,1)$; $(\frac{5}{2},0,\frac{1}{2})$; $(3,1,0)$.

73. $(\frac{4}{3},\frac{5}{3},2)$; $(2,\frac{5}{2},3)$; $(\frac{8}{3},\frac{10}{3},4)$.

74. $(11,10,10)$ atau $(3,2,2)$.

75. $(-4,-2,-17)$ atau $(4,-2,-1)$.

76. $(10,-7,9)$ atau $(2,1,1)$.

77. $(3,6)$; $(-1,4)$; $(1,-4)$.

78. $(5,8)$; $(-3,6)$; $(7,0)$.

79. $(2,-1)$; $(-4,-3)$; $(-2,5)$.

80. Tegak lurus, berpotongan di $(7,-2)$; garis pertama vertikal dan kedua horizontal.

81. Tegak lurus, berpotongan di $(-3,5)$; garis pertama vertikal dan kedua horizontal.

82. Tegak lurus, berpotongan di $(0,4)$; garis pertama vertikal dan kedua horizontal.

83. Tegak lurus, berpotongan di $(-1,0)$; garis pertama vertikal dan kedua horizontal.

84. Pertama II, kiri sekitar 1,732 naik 0,5. Kedua IV, kanan sekitar 1,414 turun 2; nilainya tetap eksak dalam bentuk akar.

85. $K=(-3,2), M=(2,-1), N=(4,3)$ dari kisi; distorsi peta tidak menyatakan jarak fisik.

86. (−5,−3); komponen lama y menjadi baru pertama, negatif lama x menjadi baru kedua.

87. (4,−5), kurangi origin baru dari koordinat lama.

88. (14,8); alamat numerik dua kali, tempat fisik sama.

89. II negatif/positif; III negatif/negatif; x=0 pada sumbu y, tidak masuk interior kuadran.

90. y=0, sumbu x.

91. AB mendatar dan AC vertikal, tegak lurus.

92. AB²=29 dan BC²=29, jadi panjang sama; AC²=16.

93. AB²=10, BC²=10, AC²=32; bukan siku karena 10+10≠32.

94. Masing-masing garis y=x dan y=2x melalui origin, garis kedua lebih curam pada skala sama.

95. $x=\sqrt3$ karena x tetap; slope tidak terdefinisi.

96. $5/\sqrt5=\sqrt5$.

97. $y-1=2(x-\pi)/(\sqrt2-\pi)$, penyebut tidak nol.

98. $y-2=-(x-\sqrt3)/3$.

99. Semua memiliki arah (1,3) yang sama dan intersep y berbeda; paralel berbeda.

100. Ganti t dengan 1−t, rentang [0,1] sama, himpunan sama. Vektor terletak membedakan pangkal dan ujung.

101. Rumus citra F(P+tD)=F(P)+tD untuk translasi, F(P)+tF(D) pada empat lainnya. Arah bukan nol, parameter [0,1], [0,∞), atau real tetap.

102. Vektor kedua lawan pertama (−1/2), ketiga sama (2); nol tidak berarah.

103. t→t/5 dan s→5s menjaga parameter nonnegatif.

104. t=2 untuk pertama: sinar dan garis, bukan ruas. t=−1 untuk kedua: hanya garis.

105. Tiga sumbu independen menentukan tiga bilangan. Dua koordinat tetap tidak membedakan perpindahan di sumbu ketiga.

106. (1,2); tidak, percepatan ditentukan gaya resultan dan massa, kecepatan juga keadaan awal.

## 8. Pembahasan evaluasi

1. $|3-(-8)|=11$.

2. $|6-(2)|=4$.

3. $|-1-(-5)|=4$.

4. $(-1,-5),(0,-2),(1,1)$.

5. $(-1,5),(0,1),(1,-3)$.

6. $(-1,-3),(0,-3),(1,-3)$.

7. $y-(5)=-2(x-(-1))$; slope -2.

8. $x=2$; vertikal.

9. $y-(-2)=\frac{1}{4}(x-(-1))$; gradien $\frac{1}{4}$.

10. x=-7 atau -1

11. x=1

12. kosong

13. $(1,6)$.

14. $(2,3,2)$.

15. K=(−3,2), M=(2,−1), N=(4,3), gambar model hipotetis, tak menjamin jarak fisik.

16. Koordinat baru (3,4); lokasi lama tidak bergerak.

17. y=0 dan x=0.

18. Tukar titik, pembilang dan penyebut berubah tanda sekaligus; nilai rasio sama.

19. Tidak, titik dengan x=x1 termasuk P terhapus karena penyebut nol. Gunakan bentuk hasil kali.

20. Ruas 0,1; sinar 0,1,3; garis semua.

21. Jika tD=−sD untuk t,s≥0 dan D≠0, t+s=0, sehingga keduanya nol.

22. B+C−A=(4,11).

23. (p_x,−p_y)+t(d_x,−d_y), t≥0; sinar lagi.

24. Sumbu tegak lurus; kaki sejajar masing-masing sumbu. PERP2 mempertahankan tegak lurus.

25. Kelipatan −2, berlawanan; panjang kedua dua kali panjang pertama.

## 9. Gerbang penguasaan, sumber dan checkpoint

Target 20/25 evaluasi, benar semua butir syarat penyebut, parameter dan titik vs alamat. R8 Bab 2 seluruh seksi dibaca, R1 §8.1 mencakup tugas ruang tiga dimensi yang berlanjut pada bab berikutnya, R1 §§10.1–10.2 (termasuk latihan bersama, seluruh variasi 2D/3D serta citra transformasi) diaudit. R1 hlm. 232 mencantumkan perpindahan yang tidak cocok pada contoh P,Q; gunakan Q−P, bukan Q.

Tidak menutup §10.3/4 yang mempunyai tujuan tambahan. Bukti jarak Euclidean, dilatasi, transformasi dan ekuivalensi geometri analitik dibangun terpisah sesuai urutan.
