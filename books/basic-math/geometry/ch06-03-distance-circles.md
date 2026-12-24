# Bab 6.3 — Jarak banyak dimensi, lingkaran, dan titik rasional

**Sumber:** R8 Bab 4 §§1–3 hlm. 110–122 dan R1 Bab 8 §§2–4 hlm. 197–211 (latihan hlm.211 diselesaikan pada Bab 8.3 A). R1 §8.4 ditulis saat Teorema Terakhir Fermat belum terbukti; pembaruan sejarah dipisahkan dari pembuktian elementer. Semua contoh dan latihan merupakan uraian baru.

## 1. Dari koordinat ke jarak

Titik P=(2,−3) dan Q=(−4,5) memiliki perpindahan bertanda (−6,8). Komponen pertama negatif tidak berarti jarak negatif. Bayangkan dua ruas tegak lurus: satu mendatar dari P ke R=(−4,−3), satu vertikal dari R ke Q. Panjangnya masing-masing 6 dan 8; hipotenusa adalah PQ, panjangnya 10. Pythagoras yang sudah dibuktikan dapat diterapkan karena R adalah siku. Dalam definisi analitik dengan origin dan sumbu ortogonal berunit sama,

```math
d(P,Q)=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}.
```

Bukti: jika kedua koordinat berbeda, konstruksi R=(x₂,y₁) memberikan dua kaki $|x_2-x_1|, |y_2-y_1|$. Jika satu selisih nol, kedua titik pada satu garis koordinat, rumus mengurangi menjadi nilai mutlak. Jika dua selisih nol, jaraknya nol. Dengan demikian tak perlu memaksakan segitiga kanan degenerat. Rumus ini diturunkan dalam geometri bidang dan dapat dipakai sebagai **definisi analitik** dari jarak di $\mathbb R^2$.

| Istilah | Asal | Definisi dan status |
|---|---|---|
| Metrik | Yunani *metron*, ukuran. | Fungsi jarak yang memenuhi nonnegatif, identitas, simetri, ketaksamaan segitiga. |
| Euclidean | Nama Euclides. | Jarak dari akar jumlah kuadrat komponen pada ruang koordinat ortonormal. |
| Ekuidistan | Latin *aequus* (sama), *distare* (berjarak). | Titik X dengan jarak sama ke dua objek yang ditentukan. |
| Proyeksi | Latin *proicere*, melempar ke depan. | Di sini proyeksi ortogonal: hilangkan komponen tegak lurus bidang. |
| Dimensi | Latin *dimensio*, pengukuran. | Dalam $\mathbb R^n$, jumlah koordinat yang independen. Tidak semua model fisik mengizinkan seminorm yang sama. |
| Dilatasi | Latin *dilatare*, memperluas. | Perkalian semua komponen relatif pusat dengan faktor skala; untuk r>0 panjang dikali r. |
| Lokus | Latin *locus*, tempat. | Himpunan seluruh titik yang memenuhi kondisi tertentu. |
| Lingkaran | Istilah Indonesia untuk kurva tertutup berjarak konstan ke pusat; Latin *circulus*, lingkar kecil. | Batas, bukan cakram berisi. |
| Sphere | Yunani *sphaira*, bola. | Permukaan bola, jarak tepat r dari pusat di ruang 3D. |
| Rasional | Latin *ratio*, perbandingan. | Bilangan hasil bagi dua integer dengan penyebut bukan nol; titik rasional jika semua koordinat rasional. |
| Parametrisasi | Yunani *para*, *metron*. | Aturan yang menghasilkan titik berdasarkan parameter; kelengkapan perlu dibuktikan. |

Kesalahan lazim: $d((-3,-5),(2,-1))=\sqrt{(2-(-3))^2+(-1-(-5))^2}=\sqrt{25+16}=\sqrt{41}$, bukan $\sqrt{(-1)^2+(-6)^2}$. Tanda kurung menangani pengurangan bilangan negatif. Jarak kuadrat dan jarak berbeda satuan.

Untuk P=(4,−1), Q=(4,7), d=8; jika keduanya P, d=0. Rumus memberi d(P,Q)=d(Q,P) karena membalik dua selisih membalik tanda yang hilang setelah kuadrat. Jika d(P,Q)=0, jumlah dua kuadrat nol, masing-masing nonnegatif sehingga kedua selisih nol, yaitu P=Q.

Ketaksamaan segitiga geometris dari DIST1 dipertahankan pada koordinat karena formula mengukur jarak sintetik yang sama. Untuk bukti analitik di n dimensi, §3 memberi cara.

![Segitiga koordinat dan proyeksi ruang](assets/distance-components.svg)

## 2. Menentukan kondisi jarak

Jika A=(0,0), B=(6,0), C=(8,4), D=(2,4), maka AB²=CD²=36, AD²=BC²=20. Selisih komponen sisi berhadapan juga sama sebagai perpindahan (6,0) dan (2,4), jadi jajargenjang. Jangan menyimpulkan persegi panjang: sudut di A tidak siku karena AD miring terhadap AB; atau diagonal kuadrat 80 dan 32 tidak sama. 

Untuk segitiga A=(2,5), B=(2,−1), C=(−6,−1), BC mendatar panjang 8, AB vertikal panjang 6, AC panjang 10, luas 24. Bila alas horizontal pada y=b dan puncak y=c, tinggi $|c-b|$. Misal puncak (1,9), alas (4,2),(8,2) memberi luas $4\cdot7/2=14$ walaupun proyeksi berada di luar alas.

Persegi dengan pusat origin dan satu vertex (5,0) memiliki vertex (0,5),(−5,0),(0,−5): diagonal melalui pusat, keduanya saling tegak lurus dan panjang sama, sehingga diagonal lain vertikal panjang 10, sisi $5\sqrt2$, luas 50. Untuk persegi sumbu sejajar dengan vertex (−1,1),(5,1),(5,7),(−1,7), luas 36.

### 2.1 Titik ekuidistan dan akar

P=(1,2), A=(−2,6), B=(5,−1). $PA^2=(-3)^2+4^2=25$, $PB^2=4^2+(-3)^2=25$. Jadi P ekuidistan dari A,B. Untuk mencari titik pada y-axis yang berjarak sama dari A=(−2,1), B=(4,3), tulis K=(0,k):

```math
4+(k-1)^2=16+(k-3)^2.
```

Ekspansi $k^2-2k+5=k^2-6k+25$ sehingga $4k=20$, k=5. Cek jarak kuadrat 20 di kedua sisi. K berada pada garis sumbu AB; telah dibuktikan secara sintetik di 6.2. Dengan titik pada garis horizontal y=c, ganti komponen pertama dengan parameter. Jika koefisien parameter hilang, dapat terjadi tak ada solusi atau seluruh garis jika pusat simetris terhadap garis tersebut. 

Cari k agar jarak dari A=(1,2) ke B=(4,k) adalah 5: $9+(k-2)^2=25$, $k=2\pm4=-2,6$. Untuk r yang lebih kecil dari selisih horizontal 3, tidak ada solusi; jika r=3 hanya k=2. Jangan membagi dengan k atau memilih hanya akar utama ketika menyelesaikan persamaan kuadrat. Rujuk radikal dasar.

**Jarak dengan rasio.** K=(0,y), A=(3,1), B=(−6,4). Cari K dengan $d(B,K)=2d(A,K)$. Karena kedua nonnegatif, ekuivalen kuadrat:

```math
36+(y-4)^2=4[9+(y-1)^2].
```

Kembangkan $y^2-8y+52=4y^2-8y+40$, jadi $3y^2=12$, $y=\pm2$. Untuk y=2, B²=40, A²=10; y=−2, B²=72, A²=18. Keduanya sah. Rasio negatif tidak masuk model panjang kecuali kedua nol; kuadratkan hanya sesudah memeriksa syarat. 

### 2.2 Converse Pythagoras lengkap tanpa SSS

Untuk segitiga sembarang, pilih sistem dengan satu vertex C sebagai origin, CA arah positif x, A=(a,0), B=(u,v), a>0, v≠0. Definisikan b=CB dan c=AB. 

```math
c^2=(u-a)^2+v^2=a^2+[u^2+v^2]-2au=a^2+b^2-2au.
```

Jika c²=a²+b², maka $2au=0$, dan a>0 memberi u=0. Jadi B pada sumbu y, CA tegak lurus CB. Sebaliknya telah dibuktikan di Bab 6.2. Sekarang tidak perlu menunggu SSS, karena formula jarak terbukti tanpa converse. 

## 3. Jarak 3D dan n dimensi

P=(3,−2,4), proyeksi pada bidang xy adalah pasangan (3,−2), atau triple (3,−2,0) jika dipandang sebagai titik dalam ruang semula. Pada xz: (3,4) atau (3,0,4); pada yz: (−2,4) atau (0,−2,4). Proyeksi bukan sekadar mengganti tanda; komponen yang tegak lurus bidang dihapus.

Jarak dari origin menuju proyeksi xy adalah $\sqrt{13}$; dari proyeksi ke P, 4. Dua ruas itu siku karena sumbu z tegak lurus bidang xy. Pythagoras dua kali menghasilkan $d(O,P)=\sqrt{13+16}=\sqrt{29}$. Untuk P=(a,b,c), Q=(d,e,f), translasi oleh −P memindahkan P ke origin dan Q ke (d−a,e−b,f−c) dengan koordinat perubahan sama, sehingga

```math
d(P,Q)=\sqrt{(d-a)^2+(e-b)^2+(f-c)^2}.
```

Secara analitik rumus itu juga definisi. Dua titik sama satu atau dua koordinat masih sah. Dalam $\mathbb R^n$, n integer positif, titik berupa tuple $X=(x_1,\ldots,x_n)$, dan

```math
d(X,Y)=\sqrt{\sum_{i=1}^n(y_i-x_i)^2}.
```

Simetri, nonnegatif dan nol hanya jika seluruh komponen sama mengikuti aljabar seperti 2D. Untuk r>0, $d(rX,rY)^2=r^2d(X,Y)^2$, sehingga $d(rX,rY)=r\,d(X,Y)$; jika r real sembarang nilainya $|r|d(X,Y)$. Translasi oleh A: $(Y+A)-(X+A)=Y-X$, jarak tetap. 

**Perluasan metrik.** Untuk membuktikan ketaksamaan segitiga nD, misalkan $u=Y-X,v=Z-Y$; $\|u\|^2=\sum u_i^2$. Jika $\|v\|=0$, relasi trivial. Jika tidak, $0\le\sum(u_i-tv_i)^2$ untuk $t=\sum u_iv_i/\sum v_i^2$.

Substitusi memberi $\left(\sum u_iv_i\right)^2\le\|u\|^2\|v\|^2$. Jadi $\sum u_iv_i\le\|u\|\|v\|$. Kembangkan $\|u+v\|^2=\|u\|^2+2\sum u_iv_i+\|v\|^2\le(\|u\|+\|v\|)^2$. Kedua ruas nonnegatif sehingga $\|u+v\|\le\|u\|+\|v\|$, yaitu d(X,Z)≤d(X,Y)+d(Y,Z).

Inilah bentuk awal Cauchy–Schwarz (dua nama matematikawan; teori dot product formal nanti). Bukti aljabar tidak memerlukan visualisasi 4D.

Tidak semua tuple menggambarkan posisi fisik. Suatu event dapat ditulis (x,y,z,t) dengan origin waktu dipilih, termasuk waktu negatif bila sebelum origin. R8 hlm. 117–118 mengutip gagasan historis d'Alembert tentang durasi sebagai dimensi tambahan (Encyclopédie, vol. 4, 1754, hlm. 1010).

Ini contoh gagasan historis, bukan bukti bahwa waktu adalah satu-satunya dimensi keempat atau bahwa jarak spacetime adalah jarak Euclidean. Contoh lain: kendaraan dalam model $(x,y,v,t)$ mencatat posisi, kecepatan skalar dan waktu; fitur tidak memiliki satuan sama.

Data hipotetis empat sektor usaha tahun T dapat ditulis $(2,-3,1,0,T)$ dengan angka selisih untung/rugi dalam unit tertentu. Tahun bukan otomatis komponen jarak yang dapat dijumlahkan dengan keuntungan. Jika ingin mengukur kesamaan dataset, pilih normalisasi/satuan/bobot yang sah dan jelaskan tujuan.

## 4. Persamaan lingkaran dan cakram

![Lingkaran sebagai lokus dan garis melalui titik tetap](assets/circle-rational.svg)

Lingkaran pusat C=(h,k) radius r>0 ialah himpunan P=(x,y) dengan d(C,P)=r. Karena r positif, kedua ruas nonnegatif; kuadrat dan akar utama memberikan kesetaraan dua arah:

```math
(x-h)^2+(y-k)^2=r^2.
```

Contoh pusat (−3,2), r=4 memberi $(x+3)^2+(y-2)^2=16$. Persamaan $(x-4)^2+(y+5)^2=6$ berarti pusat (4,−5), r=√6. Pusat origin memberi $x^2+y^2=r^2$. R8 hlm. 120 dan R1 hlm. 203 mempunyai contoh salah tulis dua ekspresi x; variabel kedua seharusnya y agar membentuk lingkaran. Jangan meniru salah cetak: $(x+2)^2+(x+3)^2=7$ tidak membatasi y sehingga bukan lingkaran biasa. 

Untuk r>0: $d<r$ daerah interior terbuka; $d\le r$ cakram tertutup; $d>r$ eksterior. Persamaan kuadrat jumlah =0 memberi satu titik pusat; = negatif tidak mempunyai solusi real, bukan radius negatif. Bentuk umum $x^2+y^2+Ax+By+C=0$ dapat melengkapkan kuadrat:

```math
(x+A/2)^2+(y+B/2)^2=A^2/4+B^2/4-C.
```

Misal $x^2+y^2-6x+4y+4=0$ menjadi $(x-3)^2+(y+2)^2=9$; pusat (3,−2), radius 3. Syarat ruas kanan positif untuk lingkaran proper. Jika koefisien kuadrat tidak sama atau muncul xy, formula ini bukan otomatis lingkaran.

### 4.1 Potongan dengan garis

Pusat (2,3) dan lingkaran melalui (0,1): r²=(−2)²+(−2)²=8. Persamaan $(x-2)^2+(y-3)^2=8$. Pada sumbu y, x=0 memberi $(y-3)^2=4$, y=1,5. Pada sumbu x, y=0 memberi $(x-2)^2=-1$, tidak ada. Pada garis x=3, y=3±√7. Umumnya garis x=a memotong jika $r^2-(a-h)^2\ge0$: dua titik bila positif, satu bila nol (tangen), nihil bila negatif. Pada y=b serupa. Jika hanya satu potongan, jangan menyebut dua titik berimpit tanpa menjelaskan kasus akar nol.

**Bola permukaan 3D.** Pusat (h,k,l), radius r>0:

```math
(x-h)^2+(y-k)^2+(z-l)^2=r^2.
```

Jika z=0, irisan dengan bidang xy menjadi $(x-h)^2+(y-k)^2=r^2-l^2$, lingkaran bila positif, titik bila nol, kosong bila negatif. Isi bola memakai $\le$, bukan persamaan. Contoh pusat (−2,3,1), radius 4, persamaan $(x+2)^2+(y-3)^2+(z-1)^2=16$; irisan z=0 radius √15. Rumus volume dan luas permukaan sphere dipelajari kemudian dan tidak diturunkan dari persamaan ini saja.

## 5. Titik rasional dan semua tripel Pythagoras

Tripel positif a²+b²=c² memberi titik rasional (a/c,b/c) pada lingkaran satuan. Sebaliknya jika x,y rasional dan x²+y²=1, pilih penyebut bersama c>0 dan integer a=cx,b=cy; kalikan persamaan dengan c² memberi a²+b²=c².

Untuk segitiga proper, x,y bukan nol dan ambil panjang absolut; tanda mengatur posisi titik di kuadran. Jika a,b,c punya faktor bersama, pembagian dengan FPB memberi tripel primitif, tetapi argumen tidak mengklaim semua nilai parameter menghasilkan tripel primitif.

Buat garis melalui titik khusus S=(−1,0) dengan slope t, $y=t(x+1)$. Substitusikan ke lingkaran:

```math
t^2(x+1)^2=1-x^2=(1+x)(1-x).
```

S selalu merupakan satu solusi. Jika x≠−1, bagi tepat dengan x+1, lalu $t^2(x+1)=1-x$, sehingga

```math
x=\frac{1-t^2}{1+t^2}, \qquad y=t(x+1)=\frac{2t}{1+t^2}.
```

Penyebut 1+t²>0 untuk semua t real. Identitas $(1-t^2)^2+4t^2=(1+t^2)^2$ membuktikan hasil memenuhi lingkaran. Jika t rasional, x,y rasional. Sebaliknya untuk titik rasional (x,y) dengan x≠−1, t=y/(x+1) rasional, perhitungan di atas memulihkan titik tersebut.

Jadi **semua** titik rasional kecuali (−1,0) terparametrisasi. Titik khusus itu harus ditambahkan; garis vertikal melalui S menjelaskan mengapa tak ada slope real berhingga yang mewakilinya. Jika dua t berbeda memberi titik sama, rumus balik t=y/(x+1) memberi nilai sama, kontradiksi.

Jadi injektif. Ada tak hingga bilangan rasional t, sehingga tak hingga titik rasional, dan setelah mengabaikan sumbu serta tanda, masih tak hingga tripel tak serupa.

Contoh t=−2: x=−3/5,y=−4/5, panjang 3,4,5; t=3/2: x=−5/13,y=12/13; t=2/7: x=45/53,y=28/53. Untuk t=n/m rasional dengan integer m≠0, clearing denominators memberikan $(m^2-n^2,2mn,m^2+n^2)$. Ambil absolut bagian kaki; m=±n atau n=0 menghasilkan satu kaki nol dan tidak memberi segitiga proper.

Semua tripel positif dapat diperoleh dari titik rasional dengan penyebut bersama, lalu pengalian apabila diperlukan; tidak harus setiap tripel mentah dari formula primitif. Contoh t=−3/4 memberi (7/25,−24/25); tripel (7,24,25).

Jangan berpikir menemukan formula secara kebetulan adalah syarat bakat. Di sini penemuan dituntun konstruksi: lingkaran punya titik rasional yang diketahui; garis melalui titik itu memaksa satu akar polinomial kuadrat diketahui; akar lain dapat diekspresikan rasional dengan faktorisasi. Prinsip yang sama memotivasi metode aljabar pada kurva lainnya, namun tidak otomatis berlaku untuk semua kurva.

**Batas historis.** R1 hlm. 210 mengajukan pertanyaan tentang persamaan $x^k+y^k=1$ untuk x,y rasional positif dan k bilangan bulat lebih dari 2.

Menggunakan penyebut bersama, pertanyaan ini setara dengan mencari bilangan bulat positif A,B,C yang memenuhi $A^k+B^k=C^k$.

Pada saat sumber diterbitkan, masalah Fermat belum diselesaikan secara umum. Kini Teorema Terakhir Fermat menyatakan tidak ada solusi bilangan bulat positif demikian untuk k>2.

Bukti Andrew Wiles, dengan hasil tambahan bersama Richard Taylor, diterbitkan pada 1995: [Wiles, Annals of Mathematics 141(3)](https://annals.math.princeton.edu/1995/141-3/p01) dan [Taylor–Wiles, edisi yang sama](https://annals.math.princeton.edu/1995/141-3).

Bila nol diizinkan, (0,1),(1,0) adalah solusi nonnegatif trivial. Bila memilih rasional bertanda dan k ganjil, (0,1),(1,0) tetap, tetapi pembatasan positif harus dinyatakan; jangan mengubah teorema sesuka hati.

Kasus k=1 mempunyai tak hingga solusi linear, k=2 baru kita parametrisasi. Bukti Wiles tidak diajarkan di sini, dan identitas lingkaran tidak membuktikan Fermat.

## 6. Latihan

Gunakan bentuk akar atau pecahan eksak jika tidak diminta desimal.
1. Plot P=(2,4),Q=(7,-1), cari jarak dan kuadrat.

2. Plot P=(-3,5),Q=(2,-2), cari jarak dan kuadrat.

3. Plot P=(-5,-4),Q=(-1,-1), cari jarak dan kuadrat.

4. Plot P=(4,2),Q=(-3,7), cari jarak dan kuadrat.

5. Plot P=(0,0),Q=(6,8), cari jarak dan kuadrat.

6. Plot P=(2,-4),Q=(2,7), cari jarak dan kuadrat.

7. Plot P=(3,1),Q=(-8,1), cari jarak dan kuadrat.

8. Plot P=(5,5),Q=(5,5), cari jarak dan kuadrat.

9. Plot P=(3,-7),Q=(-4,-1), cari jarak dan kuadrat.

10. Plot P=(-2,5),Q=(3,-7), cari jarak dan kuadrat.

11. Plot P=(0,3),Q=(4,0), cari jarak dan kuadrat.

12. Plot P=(9,-3),Q=(-2,6), cari jarak dan kuadrat.

13. Plot P=(1,5),Q=(3,2), cari jarak dan kuadrat.

14. Cari jarak dalam R3 dari (2,-1,4) ke (-2,5,1).

15. Cari jarak dalam R3 dari (-5,1,2) ke (2,3,-1).

16. Cari jarak dalam R3 dari (0,0,0) ke (2,3,6).

17. Cari jarak dalam R3 dari (4,-3,1) ke (4,-3,7).

18. Cari jarak dalam R3 dari (8,2,-2) ke (-1,-2,3).

19. Cari jarak dalam R3 dari (2,-5,-6) ke (-3,2,5).

20. Cari jarak dalam R4 dari (3,-4,6,2) ke (1,-1,-2,4).

21. Cari jarak dalam R5 dari (0,1,-2,3,4) ke (3,5,1,-2,2).

22. P=(4,-2,3). Proyeksi xy,xz,yz dan jarak ke origin?

23. P=(-5,1,-2). Proyeksi xy,xz,yz dan jarak ke origin?

24. P=(0,3,4). Proyeksi xy,xz,yz dan jarak ke origin?

25. P=(2,0,-5). Proyeksi xy,xz,yz dan jarak ke origin?

26. P=(-1,-4,7). Proyeksi xy,xz,yz dan jarak ke origin?

27. Cari k agar jarak (0,1) ke (3,k) adalah 5.

28. Cari k agar jarak (4,-2) ke (8,k) adalah 5.

29. Cari k agar jarak (-3,3) ke (1,k) adalah 5.

30. Cari k agar jarak (2,-1) ke (2,k) adalah 4.

31. Cari k agar jarak (3,4) ke (9,k) adalah 5.

32. Cari k agar jarak (2,1) ke (5,k) adalah 3.

33. Cari K=(0,k) ekuidistan dari (2,1) dan (4,3).

34. Cari K=(0,k) ekuidistan dari (-3,0) dan (5,2).

35. Cari K=(0,k) ekuidistan dari (4,-2) dan (1,2).

36. Cari K=(0,k) ekuidistan dari (2,4) dan (-4,-1).

37. Cari K=(0,k) ekuidistan dari (3,1) dan (3,1).

38. Cari K=(0,k) ekuidistan dari (4,2) dan (-4,2).

39. Cari K=(0,k) ekuidistan dari (1,3) dan (4,3).

40. Lingkaran pusat (1,2), radius 3. Persamaan?

41. Lingkaran pusat (-2,3), radius 4. Persamaan?

42. Lingkaran pusat (4,-5), radius 2. Persamaan?

43. Lingkaran pusat (0,0), radius 7. Persamaan?

44. Lingkaran pusat (0,-2), radius 3. Persamaan?

45. Lingkaran pusat (-6,0), radius 5. Persamaan?

46. Lingkaran pusat (2,3), radius 0.5. Persamaan?

47. Lingkaran pusat (-3,-4), radius 1.5. Persamaan?

48. Klasifikasi $(x-(1))^2+(y-(-2))^2=9$.

49. Klasifikasi $(x-(-4))^2+(y-(7))^2=3$.

50. Klasifikasi $(x-(0))^2+(y-(2))^2=25$.

51. Klasifikasi $(x-(5))^2+(y-(0))^2=10$.

52. Klasifikasi $(x-(-1))^2+(y-(-1))^2=13$.

53. Klasifikasi $(x-(2))^2+(y-(-3))^2=0$.

54. Klasifikasi $(x-(1))^2+(y-(5))^2=-2$.

55. Lengkapi kuadrat $x^2+y^2+(-4)x+(-6)y+(-3)=0$.

56. Lengkapi kuadrat $x^2+y^2+(6)x+(4)y+(-12)=0$.

57. Lengkapi kuadrat $x^2+y^2+(-8)x+(2)y+(8)=0$.

58. Lengkapi kuadrat $x^2+y^2+(0)x+(-4)y+(-7)=0$.

59. Lengkapi kuadrat $x^2+y^2+(-6)x+(-8)y+(25)=0$.

60. Lengkapi kuadrat $x^2+y^2+(-10)x+(2)y+(33)=0$.

61. Potong lingkaran pusat (2,1), r²=25, dengan x=5.

62. Potong lingkaran pusat (-3,4), r²=16, dengan x=1.

63. Potong lingkaran pusat (0,2), r²=9, dengan x=4.

64. Potong lingkaran pusat (1,-2), r²=13, dengan x=3.

65. Potong lingkaran pusat (4,5), r²=18, dengan x=0.

66. Potong lingkaran pusat (0,0), r²=4, dengan x=0.

67. Sphere pusat (2,3,-1), radius 4. Persamaan?

68. Sphere pusat (-3,1,2), radius 2. Persamaan?

69. Sphere pusat (0,0,0), radius 5. Persamaan?

70. Sphere pusat (0,-2,4), radius 3. Persamaan?

71. Sphere pusat (7,0,-1), radius 2. Persamaan?

72. Sphere pusat (-1,-3,-4), radius 1. Persamaan?

73. Temukan pusat, radius dan irisan z=0 dari $(x-(-5))^2+(y-(2))^2+(z-(1))^2=7$.

74. Temukan pusat, radius dan irisan z=0 dari $(x-(3))^2+(y-(0))^2+(z-(-2))^2=16$.

75. Temukan pusat, radius dan irisan z=0 dari $(x-(0))^2+(y-(0))^2+(z-(0))^2=1$.

76. Temukan pusat, radius dan irisan z=0 dari $(x-(7))^2+(y-(-2))^2+(z-(4))^2=11$.

77. Temukan pusat, radius dan irisan z=0 dari $(x-(4))^2+(y-(0))^2+(z-(3))^2=8$.

78. Dengan $t=\frac{1}{3}$, cari titik rasional unit circle. Tripel nondegenerat?

79. Dengan $t=\frac{2}{5}$, cari titik rasional unit circle. Tripel nondegenerat?

80. Dengan $t=\frac{3}{7}$, cari titik rasional unit circle. Tripel nondegenerat?

81. Dengan $t=\frac{4}{5}$, cari titik rasional unit circle. Tripel nondegenerat?

82. Dengan $t=\frac{5}{2}$, cari titik rasional unit circle. Tripel nondegenerat?

83. Dengan $t=\frac{-2}{3}$, cari titik rasional unit circle. Tripel nondegenerat?

84. Dengan $t=\frac{7}{4}$, cari titik rasional unit circle. Tripel nondegenerat?

85. Dengan $t=0$, cari titik rasional unit circle. Tripel nondegenerat?

86. Dengan $t=1$, cari titik rasional unit circle. Tripel nondegenerat?

87. Dengan $t=-4$, cari titik rasional unit circle. Tripel nondegenerat?

88. Dengan $t=1$, cari titik rasional unit circle. Tripel nondegenerat?

89. Dengan $t=\frac{2}{9}$, cari titik rasional unit circle. Tripel nondegenerat?

90. Titik rasional $(\frac{3}{5},\frac{4}{5})$. Cari t jika ada.

91. Titik rasional $(\frac{-8}{17},\frac{15}{17})$. Cari t jika ada.

92. Titik rasional $(\frac{5}{13},\frac{-12}{13})$. Cari t jika ada.

93. Titik rasional $(\frac{7}{25},\frac{24}{25})$. Cari t jika ada.

94. Titik rasional $(\frac{20}{29},\frac{21}{29})$. Cari t jika ada.

95. Titik rasional $(-1,0)$. Cari t jika ada.

96. Tunjukkan dua sisi berhadapan jajargenjang A=(0,0),B=(5,0),C=(8,3),D=(3,3) sama panjang.

97. Segitiga A=(5,4),B=(5,−2),C=(−3,−2). Nyatakan ruas horizontal, vertikal dan diagonal.

98. P=(1,5), A=(4,1), B=(−3,2). Apakah ekuidistan?

99. P=(k,3) ekuidistan dari A=(0,0), B=(4,2). Cari k.

100. A=(3,1), B=(−6,4), K=(0,y). Jarak BK dua kali AK. Buktikan kedua solusi.

101. Persegi pusat origin salah satu vertex (3,0). Titik lain, sisi, luas?

102. Segitiga puncak (−2,7), alas (2,1) dan (9,1). Area?

103. Persegi vertices (1,2),(4,2),(4,5),(1,5). Area?

104. Buktikan jarak nol hanya bila titik sama.

105. Buktikan d(rP,rQ)=r d(P,Q) untuk r>0 di 2D dan 3D.

106. Tuliskan lingkaran dengan pusat (−2,3), radius 2/5 dan sphere pusat (0,2,−1), radius √7.

107. Pusat C=(−1,2), potong y-axis di (0,4). Cari radius, potong lain y-axis, potong x-axis, titik x=1.

108. Klasifikasi x²+y²<9, ≤9, =0, =−2.

109. Beri contoh tuple empat fitur tidak semuanya meter; apa risiko jarak Euclidean mentah?

110. Buktikan ketaksamaan segitiga melalui jumlah kuadrat.

111. Buktikan converse Pythagoras dengan menempatkan titik C di origin dan A di x-axis.

112. Buktikan parametrisasi lingkaran unit mencakup semua titik rasional kecuali satu.

113. Buktikan dua nilai t berbeda memberi titik berbeda.

114. Mengapa titik rasional pada unit circle memberi tripel integer?

115. Apakah Fermat k>2 masih terbuka seperti kalimat dalam R1 lama? Jelaskan domain.

## 7. Evaluasi mandiri

1. Hitung jarak (2,3) ke (-4,8).

2. Hitung jarak (2,1,4) ke (-1,5,3).

3. Hitung jarak (0,0,0,0) ke (1,2,3,4).

4. Klasifikasi $(x-(-2))^2+(y-(4))^2=9$.

5. Klasifikasi $(x-(5))^2+(y-(-3))^2=6$.

6. Klasifikasi $(x-(0))^2+(y-(0))^2=-4$.

7. Lengkapi kuadrat $x^2+y^2+(-6)x+(-2)y+(6)=0$.

8. Lengkapi kuadrat $x^2+y^2+(-4)x+(2)y+(-11)=0$.

9. Lengkapi kuadrat $x^2+y^2+(-2)x+(-8)y+(17)=0$.

10. Parametrisasi dengan $t=\frac{2}{3}$.

11. Parametrisasi dengan $t=\frac{4}{7}$.

12. Parametrisasi dengan $t=\frac{-1}{5}$.

13. Buktikan jarak d(P,Q) tak berubah ketika titik ditukar.

14. Proyeksi (−2,3,5) ke yz dan xz?

15. Cari k agar d((0,1),(4,k))=5.

16. Cari titik (0,k) ekuidistan dari (2,1) dan (2,5).

17. Lingkaran pusat (1,2), radius3; potong x=1 dan y=5.

18. Sphere pusat (2,−1,4), radius3. Irisan z=0?

19. Buktikan ketaksamaan segitiga di R^n secara analitik.

20. Apa perbedaan cakram terbuka, tertutup dan lingkaran?

21. Temukan parameter titik (−15/17,8/17).

22. Mengapa (−1,0) tidak punya parameter t berhingga?

23. Tunjukkan (1−t²)²+4t²=(1+t²)².

24. Jelaskan dua arah hubungan tripel dan titik rasional.

25. Apakah jarak Euclidean cocok untuk tuple (x,y,z,waktu)?

## 8. Pembahasan latihan

1. $d^2=50$; $d=5\sqrt{2}$. Pertukaran P,Q tidak mengubah hasil.

2. $d^2=74$; $d=\sqrt{74}$. Pertukaran P,Q tidak mengubah hasil.

3. $d^2=25$; $d=5$. Pertukaran P,Q tidak mengubah hasil.

4. $d^2=74$; $d=\sqrt{74}$. Pertukaran P,Q tidak mengubah hasil.

5. $d^2=100$; $d=10$. Pertukaran P,Q tidak mengubah hasil.

6. $d^2=121$; $d=11$. Pertukaran P,Q tidak mengubah hasil.

7. $d^2=121$; $d=11$. Pertukaran P,Q tidak mengubah hasil.

8. $d^2=0$; $d=0$. Pertukaran P,Q tidak mengubah hasil.

9. $d^2=85$; $d=\sqrt{85}$. Pertukaran P,Q tidak mengubah hasil.

10. $d^2=169$; $d=13$. Pertukaran P,Q tidak mengubah hasil.

11. $d^2=25$; $d=5$. Pertukaran P,Q tidak mengubah hasil.

12. $d^2=202$; $d=\sqrt{202}$. Pertukaran P,Q tidak mengubah hasil.

13. $d^2=13$; $d=\sqrt{13}$. Pertukaran P,Q tidak mengubah hasil.

14. $d^2=61$; $d=\sqrt{61}$.

15. $d^2=62$; $d=\sqrt{62}$.

16. $d^2=49$; $d=7$.

17. $d^2=36$; $d=6$.

18. $d^2=122$; $d=\sqrt{122}$.

19. $d^2=195$; $d=\sqrt{195}$.

20. $d^2=81$; $d=9$.

21. $d^2=63$; $d=3\sqrt{7}$.

22. $(4,-2,0),(4,0,3),(0,-2,3)$; $d=\sqrt{29}$.

23. $(-5,1,0),(-5,0,-2),(0,1,-2)$; $d=\sqrt{30}$.

24. $(0,3,0),(0,0,4),(0,3,4)$; $d=5$.

25. $(2,0,0),(2,0,-5),(0,0,-5)$; $d=\sqrt{29}$.

26. $(-1,-4,0),(-1,0,7),(0,-4,7)$; $d=\sqrt{66}$.

27. $(k-(1))^2=16$. $k=1\pm 4$.

28. $(k-(-2))^2=9$. $k=-2\pm 3$.

29. $(k-(3))^2=9$. $k=3\pm 3$.

30. $(k-(-1))^2=16$. $k=-1\pm 4$.

31. $(k-(4))^2=-11$. Tidak ada solusi real.

32. $(k-(1))^2=0$. $k=1$.

33. $4k=20$; $k=5$.

34. $4k=20$; $k=5$.

35. $8k=-15$; $k=\frac{-15}{8}$.

36. $-10k=-3$; $k=\frac{3}{10}$.

37. $0k=0$; semua k.

38. $0k=0$; semua k.

39. $0k=15$; tidak ada k.

40. $(x-(1))^2+(y-(2))^2=9$.

41. $(x-(-2))^2+(y-(3))^2=16$.

42. $(x-(4))^2+(y-(-5))^2=4$.

43. $(x-(0))^2+(y-(0))^2=49$.

44. $(x-(0))^2+(y-(-2))^2=9$.

45. $(x-(-6))^2+(y-(0))^2=25$.

46. $(x-(2))^2+(y-(3))^2=0.25$.

47. $(x-(-3))^2+(y-(-4))^2=2.25$.

48. Pusat (1,-2) radius $3$.

49. Pusat (-4,7) radius $\sqrt{3}$.

50. Pusat (0,2) radius $5$.

51. Pusat (5,0) radius $\sqrt{10}$.

52. Pusat (-1,-1) radius $\sqrt{13}$.

53. Pusat (2,-3) satu titik.

54. Pusat (1,5) tidak memberi titik real; bukan lingkaran.

55. $(x-(2))^2+(y-(3))^2=16$; pusat (2,3), radius $4$.

56. $(x-(-3))^2+(y-(-2))^2=25$; pusat (-3,-2), radius $5$.

57. $(x-(4))^2+(y-(-1))^2=9$; pusat (4,-1), radius $3$.

58. $(x-(0))^2+(y-(2))^2=11$; pusat (0,2), radius $\sqrt{11}$.

59. $(x-(3))^2+(y-(4))^2=0$; satu titik.

60. $(x-(5))^2+(y-(-1))^2=-7$; kosong.

61. $(y-(1))^2=16$; $(5,1\pm 4)$.

62. $(y-(4))^2=0$; (1,4).

63. $(y-(2))^2=-7$; nihil.

64. $(y-(-2))^2=9$; $(3,-2\pm 3)$.

65. $(y-(5))^2=2$; $(0,5\pm \sqrt{2})$.

66. $(y-(0))^2=4$; $(0,0\pm 2)$.

67. $(x-(2))^2+(y-(3))^2+(z-(-1))^2=16$.

68. $(x-(-3))^2+(y-(1))^2+(z-(2))^2=4$.

69. $(x-(0))^2+(y-(0))^2+(z-(0))^2=25$.

70. $(x-(0))^2+(y-(-2))^2+(z-(4))^2=9$.

71. $(x-(7))^2+(y-(0))^2+(z-(-1))^2=4$.

72. $(x-(-1))^2+(y-(-3))^2+(z-(-4))^2=1$.

73. Pusat (-5,2,1), radius $\sqrt{7}$; irisan $(x-(-5))^2+(y-(2))^2=6$ (lingkaran).

74. Pusat (3,0,-2), radius $4$; irisan $(x-(3))^2+(y-(0))^2=12$ (lingkaran).

75. Pusat (0,0,0), radius $1$; irisan $(x-(0))^2+(y-(0))^2=1$ (lingkaran).

76. Pusat (7,-2,4), radius $\sqrt{11}$; irisan $(x-(7))^2+(y-(-2))^2=-5$ (kosong).

77. Pusat (4,0,3), radius $2\sqrt{2}$; irisan $(x-(4))^2+(y-(0))^2=-1$ (kosong).

78. $(\frac{4}{5},\frac{3}{5})$. Karena $64+36=100$, tripel $( 8,6,10)$ sebelum reduksi FPB.

79. $(\frac{21}{29},\frac{20}{29})$. Karena $441+400=841$, tripel $( 21,20,29)$ sebelum reduksi FPB.

80. $(\frac{20}{29},\frac{21}{29})$. Karena $1600+1764=3364$, tripel $( 40,42,58)$ sebelum reduksi FPB.

81. $(\frac{9}{41},\frac{40}{41})$. Karena $81+1600=1681$, tripel $( 9,40,41)$ sebelum reduksi FPB.

82. $(\frac{-21}{29},\frac{20}{29})$. Karena $441+400=841$, tripel $( 21,20,29)$ sebelum reduksi FPB.

83. $(\frac{5}{13},\frac{-12}{13})$. Karena $25+144=169$, tripel $( 5,12,13)$ sebelum reduksi FPB.

84. $(\frac{-33}{65},\frac{56}{65})$. Karena $1089+3136=4225$, tripel $( 33,56,65)$ sebelum reduksi FPB.

85. $(1,0)$. Karena $1+0=1$, degenerat, bukan segitiga proper sebelum reduksi FPB.

86. $(0,1)$. Karena $0+324=324$, degenerat, bukan segitiga proper sebelum reduksi FPB.

87. $(\frac{-15}{17},\frac{-8}{17})$. Karena $225+64=289$, tripel $( 15,8,17)$ sebelum reduksi FPB.

88. $(0,1)$. Karena $0+4=4$, degenerat, bukan segitiga proper sebelum reduksi FPB.

89. $(\frac{77}{85},\frac{36}{85})$. Karena $5929+1296=7225$, tripel $( 77,36,85)$ sebelum reduksi FPB.

90. $t=y/(x+1)=\frac{1}{2}$.

91. $t=y/(x+1)=\frac{5}{3}$.

92. $t=y/(x+1)=\frac{-2}{3}$.

93. $t=y/(x+1)=\frac{3}{4}$.

94. $t=y/(x+1)=\frac{3}{7}$.

95. Tidak ada t hingga, titik (−1,0) pengecualian.

96. AB=CD=5, AD=BC=√18; perpindahan pasangan sisi sama, sehingga jajargenjang.

97. BC mendatar 8, AB tegak 6, AC=10; right di B.

98. Jarak kuadrat A:9+16=25, B:16+9=25; ya.

99. k²+9=(k−4)²+1; 8k=8, k=1.

100. 36+(y−4)²=4[9+(y−1)²]→3y²=12→y=±2; cek kuadrat 40/10 dan72/18.

101. (0,3),(−3,0),(0,−3), sisi 3√2, luas18.

102. Alas7 tinggi6, luas21.

103. 9.

104. Jumlah kuadrat nol dengan semua suku nonnegatif memberi setiap selisih nol.

105. Ekspansi tiap komponen mengeluarkan r²; akar utama |r|=r. Sama dalam n dimensi.

106. $(x+2)^2+(y-3)^2=4/25$ dan $x^2+(y-2)^2+(z+1)^2=7$.

107. r²=5; y-axis kedua (0,0); x-axis x=−1±1, yaitu (0,0),(−2,0); x=1 memberi y=2±1, (1,1),(1,3).

108. Cakram interior terbuka radius3; cakram tertutup radius3; origin; kosong.

109. (x,y,kecepatan,waktu) memakai satuan berbeda; norm tanpa skala bisa membandingkan besaran yang tidak sepadan.

110. Minimalkan ∑(uᵢ−tvᵢ)²≥0 pada t=(u·v)/||v||² jika v≠0, memberi |u·v|≤||u||||v||. Ekspansi ||u+v||² memberi kesimpulan; v=0 langsung.

111. c²=(u−a)²+v²=a²+b²−2au; kesamaan memaksa u=0 karena a>0.

112. Jika x≠−1, t=y/(x+1) rasional. Substitusikan y=t(x+1) pada lingkaran, bagi x+1, dapatkan dua formula. Pengecualian (−1,0).

113. Rumus t=y/(x+1) memulihkan t secara unik; x=−1 tidak di citra.

114. Penyebut bersama c, tulis a=cx,b=cy; kalikan persamaan dengan c². Ambil absolut untuk panjang dan abaikan kaki nol.

115. Tidak; Teorema Terakhir Fermat, terbit 1995, meniadakan solusi integer positif a^k+b^k=c^k sehingga juga pasangan rasional positif x^k+y^k=1. Solusi dengan nol tidak dibatasi oleh klaim itu.

## 9. Pembahasan evaluasi

1. $\sqrt{61}$.

2. $\sqrt{26}$.

3. $\sqrt{30}$.

4. Pusat (-2,4), radius $3$.

5. Pusat (5,-3), radius $\sqrt{6}$.

6. Kosong.

7. $(x-(3))^2+(y-(1))^2=4$, radius 2.

8. $(x-(2))^2+(y-(-1))^2=16$, radius 4.

9. $(x-(1))^2+(y-(4))^2=0$, titik tunggal.

10. $(\frac{5}{13},\frac{12}{13})$.

11. $(\frac{33}{65},\frac{56}{65})$.

12. $(\frac{12}{13},\frac{-5}{13})$.

13. Setiap selisih koordinat berubah tanda; setiap kuadrat tetap.

14. (0,3,5) dan (−2,0,5).

15. (k−1)²=9, k=−2,4.

16. 4+(k−1)²=4+(k−5)² ⇒ k=3.

17. x=1: y=−1,5; y=5: x=1, tangen.

18. Ruas kanan 9−16=−7, kosong.

19. Pertidaksamaan jumlah kuadrat dari u−tv memberi Cauchy–Schwarz, lalu ekspansi norma u+v.

20. d<r, d≤r dan d=r masing-masing; batas termasuk hanya pada dua terakhir.

21. $t=(8/17)/(2/17)=4$.

22. Penyebut x+1=0; garis x=−1 vertikal; formula x=−1 memaksa 1=−1 setelah aljabar.

23. Kembangkan sisi kiri 1−2t²+t⁴+4t²=1+2t²+t⁴, sama sisi kanan.

24. Bagi triple dengan c>0; sebaliknya kalikan koordinat dengan common denominator positif dan kuadrat dengan c², pastikan kaki bukan nol.

25. Tidak otomatis; unit dan struktur fisik perlu didefinisikan; koordinat banyak tidak memaksa metrik Euclidean.

## 10. Gerbang penguasaan

Target 20/25 evaluasi, semua soal prasyarat dan parametrisasi balik benar. Jika belum, kembali ke §2.1 (persamaan), §4 (kuadrat dan lokus), atau §5 (pembagian x+1 dan penambahan pengecualian). Kredit R8 Bab 4 §§1–3 hlm. 110–122 dan R1 Bab 8 §§2–4 hlm. 197–210; sumber Fermat historis dibarui dengan karya primer 1995 sebagaimana tercantum. Selanjutnya aplikasi garis sumbu, segitiga sama kaki dan teorema lingkaran R8 Bab 5.

**Pemutakhiran audit:** halaman terakhir latihan R1 §8.4 ialah hlm.211. Seluruh keluarga tambahan halaman itu kini tercakup dalam [Bab 8.3 A, §6](ch08-03a-dilation-area-length.md), termasuk monotonicity x(t), evaluasi parameter, perilaku limit kedua tanda dan triple primitif baru. Bukti locator diperbarui, tidak dihitung dua kali.
