# Bab 11.1 A — Radian, sinus, kosinus dan grafik periodik

**Sumber:** R1 Serge Lang, *Basic Mathematics*, Bab 11 §§1–3 hlm. 249–266 sampai judul §4. Semua tipe konversi, tanda/special angles, aplikasi segitiga siku, polar coordinates, solusi restricted angle dan sketsa sin/cos multipel termuat. Fungsi tangen dan rumus penjumlahan/rotasi umum berikutnya.

## 1. Mengapa radian?

| Istilah | Etimologi | Arti |
|---|---|---|
| Trigonometri | Yunani *trigōnon* (segitiga) + *metron* (ukuran). | Studi hubungan sudut dan panjang; diperluas menjadi fungsi bilangan real. |
| Radian | Latin *radius*, jari-jari/ruji. | Ukuran sudut yang dinormalisasi terhadap radius lingkaran. |
| Busur | Latin *arcus*, lengkung. | Bagian keliling lingkaran. |
| Sektor | Latin *secare*, memotong. | Bagian cakram dibatasi dua radius dan busur pilihan. |
| Sinus | Latin *sinus*, lipatan/teluk; istilah trigonometri melewati sejarah penerjemahan Sanskrit dan Arab. | Ordinat titik unit circle pada sudut yang diberikan. |
| Kosinus | *Complementary sine*, sinus komplemen. | Absis titik unit circle. |
| Kuadran | Latin *quadrans*, seperempat. | Salah satu empat bagian bidang oleh dua axes, tidak termasuk axes. |
| Polar | Latin *polus*, poros/kutub (dari Yunani *polos*). | Koordinat jarak radial dan arah sudut dari origin. |
| Periodik | Yunani *periodos*, perjalanan mengelilingi. | Fungsi f dengan f(x+T)=f(x) semua x, untuk T>0. |
| Amplitudo | Latin *amplitudo*, keluasan. | Untuk gelombang sin/cos berskala, setengah selisih nilai maksimum-minimum. |

Derajat adalah pembagian satu putaran menjadi 360 bagian; nyaman historis dan ukur sudut, tetapi konstanta 360 bukan panjang alami pada lingkaran. Pada Bab 8.3 kita mendefinisikan π sebagai luas unit disk dan membuktikan keliling unit circle =2π, dan perubahan skala area r², panjang r. Radian memanfaatkan ukuran itu.

Untuk sektor S dari unit disk D berpusat C, definisikan θ∈[0,2π] sebagai bilangan dengan

```math
\frac{\operatorname{area}(S)}{\operatorname{area}(D)}=\frac{\theta}{2\pi}.
```

Karena area(D)=π, area(S)=θ/2. Definisi ini mengikuti R1 hlm.249–250. Dari hubungan rasio luas sektor dan busur pada Bab 8.3, 

```math
\frac{s}{2\pi}=\frac{\theta}{2\pi},\quad s=\theta
```

untuk radius1. Jika radius r>0, panjang busur = rθ, area sektor = r²θ/2 untuk θ∈[0,2π]. Bentuk yang familiar θ=s/r. Jika θ berorientasi negatif, panjang fisik lintasan |rθ| untuk satu gerak tanpa berbalik; nilai θ signed bukan panjang negatif.

Jika |θ|>2π, lintasan dapat memutar berulang, tetapi sektor sebagai himpunan dibatasi oleh satu lingkaran; rumus θr²/2 untuk total sweep menghitung multiplicity dan bukan lagi luas himpunan region sederhana. Sudut 1 radian menghadap busur sepanjang radius, kira-kira 57.2958°. Ini ukuran dari rasio dua panjang (dimensionless), bukan panjang satuan meter.

![Sektor unit dan panjang busur](assets/radian-sector.svg)

Konversi: satu putaran 360°=2π rad; setengah putaran 180°=π rad. Jika α dalam derajat, θ=απ/180. Sebaliknya α=180θ/π. Kalikan π/180 atau 180/π, jangan menggabungkan keduanya tanpa alasan. 
Contoh 110°=11π/18; −210°=−7π/6; 3π/8=67.5°; 19π/6=570° (arah akhir =210°). θ=7/4 rad bukan 7/4 derajat: α=315/π°. Jika ingin jawaban 0≤α<360°, reduksi modulo 360 setelah konversi. 
Untuk setiap real x, terdapat unik n integer dan w∈[0,2π) dengan x=2πn+w. Ambil n=floor(x/(2π)), lalu w=x−2πn. Bukti sama dengan modulo derajat Bab 10.1; |w−w'|<2π tidak mungkin kelipatan nonzero 2π. Arah akhir x sama w. Apabila x<0, urutan putaran fisik clockwise. Misal x=−9π/4: n=−2, w=7π/4; arah akhir QIV. θ=2π identitas putaran akhir; ukuran satu putaran penuh tetap 2π, berbeda dari perjalanan nol. 

R1 menyebut faktor 2 sebelum π sering membuat notasi sirkular lebih panjang. Beberapa orang memakai τ=2π untuk satu full turn; itu hanya konvensi notasi, tidak mengubah geometri. Jangan mengklaim asal penetapan π sebagai keputusan satu orang kuno tanpa bukti historis; kita gunakan definisi yang sudah ditetapkan.

## 2. Dari arah ray ke sinus dan kosinus

Diberikan ray dari origin O dengan arah sudut θ dari sumbu x positif. Pilih P=(a,b)≠O pada ray. r=√(a²+b²)>0. Definisikan

```math
\sin\theta=b/r,\quad \cos\theta=a/r.
```

Independensi dari pemilihan titik: bila Q=cP pada ray yang sama dengan c>0, jarak normanya √(c²(a²+b²))=c r, sehingga b'/r'=cb/(cr)=b/r. Demikian cos. Jika c<0, arah ray lawan; pembatalan tanda bukan pembuktian yang sama, karena √(c²)=|c|. Jika c=0 origin, pembagian tidak sah. Dengan c=1/r, titik unit U=(a/r,b/r) tepat satu pada ray; sehingga 

```math
U_\theta=(\cos\theta,\sin\theta).
```

Urutan ini penting: x adalah kosinus, y sinus. Definition unit circle mencakup semua arah tanpa mengasumsikan sisi segitiga selalu positif. Contoh P=(−3,4),r=5; cos=−3/5,sin=4/5, QII. P=(6,−8),r=10; cos3/5,sin−4/5,QIV.

![Unit circle dan tanda kuadran](assets/trig-unit-circle.svg)

| Arah | cos (x) | sin (y) |
|---|---:|---:|
| QI 0<θ<π/2 | + | + |
| QII π/2<θ<π | − | + |
| QIII π<θ<3π/2 | − | − |
| QIV 3π/2<θ<2π | + | − |
| θ=0 | 1 | 0 |
| θ=π/2 | 0 | 1 |
| θ=π | −1 | 0 |
| θ=3π/2 | 0 | −1 |
| θ=2π | 1 | 0 |

Untuk sudut akut dalam triangle kanan, panjang hypotenuse r, adjacent a (kaki yang bersinggungan dengan sudut), opposite b (kaki di seberang). sin=b/r, cos=a/r. Ini **khusus rasio sisi positif** karena θ acute. Di QII-QIV, gunakan coordinate ray bertanda. "Adjacent" bukan dua sisi mana pun: hypotenuse juga menyentuh sudut, tetapi definisi adjacent memilih **kaki** non-hypotenuse. R1 p263 exercise9 secara tekstual menyebut angle antara dua legs, tetapi Fig.11-20 (diperiksa visual) menempatkan θ antara kaki a dan hypotenuse c; bila sudut legs satu sama lain, itu π/2 dan cos0, tidak sesuai data soal. Kita memakai figur yang benar, cosθ=a/c, sinθ=b/c.

Fungsi real: untuk sembarang x, ambil w∈[0,2π) searah akhir x. Definisikan sin x=sin w, cos x=cos w. Maka periodik:

```math
\sin(x+2k\pi)=\sin x,\quad\cos(x+2k\pi)=\cos x
```

untuk k integer. "Function" kini input bilangan real dalam radian kecuali ditandai degree; sin(30) berarti 30 radian, bukan 30°. Kalkulator mesin mode DEG vs RAD harus diperiksa. 

Identitas dasar:

```math
\sin^2x+\cos^2x=1.
```

Bukti: U=(cos x,sin x) pada unit circle, jadi x-coordinate²+y-coordinate²=1. Notasi sin²x=(sin x)² **bukan** sin(x²); sin 2x berarti sin(2x), berbeda dari 2 sin x. Misal x=π/2: sin(2x)=0,2sin x=2. Karena jumlah kuadrat1, |sin|,|cos|≤1; bila mengetahui satu nilai saja, yang lain ±√(1−known²), pilih tanda berdasarkan quadrant. Contoh sin x=3/5, x QII ⇒cos=−4/5; tanpa quadrant keduanya ± mungkin. sin x=1.2 mustahil real.

## 3. Nilai istimewa dari segitiga, refleksi dan rotasi

Triangle kanan dengan kedua kaki 1 (45–45–90) memiliki hypotenuse√2. Jadi sin(π/4)=cos(π/4)=1/√2=√2/2. Triangle equilateral side2 kemudia altitude membelah alas length1, tinggi√3 dari Pythagoras. Ini menghasilkan 30–60–90: untuk vertex angle 30°, opposite1, adjacent√3, hypotenuse2 →sinπ/6=1/2, cosπ/6=√3/2. Untuk 60° tukar kaki. Lihat Bab 8.2; bentuk khusus berasal dari geometri, bukan hafalan tabel.

Untuk menentukan semua tanda dan nilai multiples π/6 dan π/4, gambar ray reference angle antara 0 dan π/2 ke axis horizontal terdekat. Ambil nilai mutlak sin/cos reference, letakkan tanda berdasar quadrant. Misal θ=7π/6 (210°) referenceπ/6, sin−1/2, cos−√3/2. θ=−3π/4 arah akhir5π/4, sin−√2/2, cos−√2/2. Pada axes gunakan nilai tepat. Tabel lengkap berikut mencakup n=0 sampai satu putaran; untuk n negatif, gunakan rumus parity yang dibuktikan setelahnya. 


**Multiples π/6: positif, nol, negatif**

| n | x=nπ/6 | Derajat signed | sin x | cos x |
|---:|---|---:|---|---|
| -12 | -2·π | -360° | 0 | 1 |
| -11 | -11·π/6 | -330° | 1/2 | √3/2 |
| -10 | -5·π/3 | -300° | √3/2 | 1/2 |
| -9 | -3·π/2 | -270° | 1 | 0 |
| -8 | -4·π/3 | -240° | √3/2 | −1/2 |
| -7 | -7·π/6 | -210° | 1/2 | −√3/2 |
| -6 | −π | -180° | 0 | −1 |
| -5 | -5·π/6 | -150° | −1/2 | −√3/2 |
| -4 | -2·π/3 | -120° | −√3/2 | −1/2 |
| -3 | −π/2 | -90° | −1 | 0 |
| -2 | −π/3 | -60° | −√3/2 | 1/2 |
| -1 | −π/6 | -30° | −1/2 | √3/2 |
| 0 | 0 | 0° | 0 | 1 |
| 1 | π/6 | 30° | 1/2 | √3/2 |
| 2 | π/3 | 60° | √3/2 | 1/2 |
| 3 | π/2 | 90° | 1 | 0 |
| 4 | 2·π/3 | 120° | √3/2 | −1/2 |
| 5 | 5·π/6 | 150° | 1/2 | −√3/2 |
| 6 | π | 180° | 0 | −1 |
| 7 | 7·π/6 | 210° | −1/2 | −√3/2 |
| 8 | 4·π/3 | 240° | −√3/2 | −1/2 |
| 9 | 3·π/2 | 270° | −1 | 0 |
| 10 | 5·π/3 | 300° | −√3/2 | 1/2 |
| 11 | 11·π/6 | 330° | −1/2 | √3/2 |
| 12 | 2·π | 360° | 0 | 1 |

**Multiples π/4: positif, nol, negatif**

| n | x=nπ/4 | Derajat signed | sin x | cos x |
|---:|---|---:|---|---|
| -8 | -2·π | -360° | 0 | 1 |
| -7 | -7·π/4 | -315° | √2/2 | √2/2 |
| -6 | -3·π/2 | -270° | 1 | 0 |
| -5 | -5·π/4 | -225° | √2/2 | −√2/2 |
| -4 | −π | -180° | 0 | −1 |
| -3 | -3·π/4 | -135° | −√2/2 | −√2/2 |
| -2 | −π/2 | -90° | −1 | 0 |
| -1 | −π/4 | -45° | −√2/2 | √2/2 |
| 0 | 0 | 0° | 0 | 1 |
| 1 | π/4 | 45° | √2/2 | √2/2 |
| 2 | π/2 | 90° | 1 | 0 |
| 3 | 3·π/4 | 135° | √2/2 | −√2/2 |
| 4 | π | 180° | 0 | −1 |
| 5 | 5·π/4 | 225° | −√2/2 | −√2/2 |
| 6 | 3·π/2 | 270° | −1 | 0 |
| 7 | 7·π/4 | 315° | −√2/2 | √2/2 |
| 8 | 2·π | 360° | 0 | 1 |


## 4. Identitas perubahan sudut dari geometri

Refleksi terhadap x-axis membawa U_x=(cos x,sin x) ke (cos x,−sin x), yaitu U_{−x}. Maka

```math
\cos(-x)=\cos x,\quad\sin(-x)=-\sin x.
```

Kosinus fungsi genap (even: f(−x)=f(x)), sinus fungsi ganjil (odd: f(−x)=−f(x)). Hubungan tersebut berlakusemua real x dari modulo dan refleksi, bukan hanya x acute. 
Rotasi +π/2 memetakan (a,b)→(−b,a), sehingga U_{x+π/2}=(-sin x,cos x). Karena itu

```math
\sin(x+\pi/2)=\cos x,\quad \cos(x+\pi/2)=-\sin x.
```

Rotasi −π/2 memberi U_{x−π/2}=(sin x,−cos x), jadi cos(x−π/2)=sin x dan sin(x−π/2)=−cos x. Khusus x∈[0,π/2], sin(π/2−x)=cos x; secara identitas fungsi berlaku semua real (substitusi −x dan parity). Itulah makna "complementary sine". 
Rotasi π: U_{x+π}=−U_x ⇒sin(x+π)=−sin x,cos(x+π)=−cos x. Refleksi y-axis: U_{π−x}=(-cos x,sin x), sin(π−x)=sin x,cos(π−x)=−cos x. Identitas ini diperoleh dari transformasi, bukan rumus penjumlahan umum yang belum dipelajari.

Ketika memilih x dari nilai sin/cos, tentukan interval terlebih dahulu. Di [0,π/2], sin naik 0→1 dan cos turun 1→0, sehingga setiap nilai di [0,1] memberi satu sudut unik. Sine pada [−π/2,π/2] naik −1→1, jadi sin x=−√3/2 memiliki x=−π/3 di interval ini.

Cos restricted [0,π] menurun 1→−1; jika interval hanya [0,π/2], cos negative tidak ada solusi. Contoh cos x=√2/2 dan 0≤x≤π/2 ⇒x=π/4; jika 0≤x<2π, juga x=7π/4. Sin x=1/2 pada 0≤x<2π memberi π/6 dan 5π/6. Solusi semua real menambahkan 2kπ. Ini persiapan inverse trig; belum menggunakan arcsin sebagai fungsi tanpa menetapkan domain/range.

## 5. Aplikasi segitiga siku dan koordinat polar

Model jarak: sebuah benda bergerak sepanjang garis lurus dari P, observer O berjarak d tegak lurus terhadap lintasan di P. Pada suatu saat observer membentuk sudut θ antara ray OP dan OB. Triangle siku OPB, OB=c hypotenuse, BP=b opposite. cosθ=d/c, sinθ=b/c.
Contoh d=900 m dan cosθ=0.6=3/5. c=d/cos=1500 m; b=√(1500²−900²)=1200 m. Jika elapsed 5 menit, rata-rata speed sepanjang lintasan bila mulai P dan bergerak searah =240 m/menit, bukan c dibagi waktu (c jarak ke observer). Untuk target di arah belakang lintasan, jarak tetap positif; geometri ray memberi orientasi tersendiri. Model sumber tentang observasi perahu atau balloon diperlakukan sebagai model geometri hipotetis, bukan panduan real-time lokasi benda.

Model ascension vertikal: titik P di tanah, balloon naik tepat vertikal, observer O pada garis horizontal d=0.8 km dari P. Jika θ=π/3, cosθ=1/2, c=1.6 km, tinggi b=√(1.6²−0.8²)=0.8√3 km. Jika sinθ=0.6 dan c=500 m, opposite b=300 m; adjacent a=400 m dari cos=0.8.

Jika adjacent a=3 dan cosθ=0.2, c=15 dan opposite√216=6√6. Jika opposite b=4 dan sinθ=0.8, c=5, adjacent3. Domain umum: θ acute, sin/cos positive ≤1; denominator zero tidak dapat dipakai, sudut 0 atau π/2 menandakan degenerasi triangle. Tidak membulatkan hasil sebelum formula exact.
Ukuran sudut dengan alat ukur dapat mengurangi kebutuhan mengukur jarak langsung; hasil tetap bergantung keakuratan pengukuran d dan θ serta asumsi level/geometri ideal.

**Koordinat polar.** Titik Cartesian (x,y), r=√(x²+y²)≥0. Bila r>0, direction unit (x/r,y/r), pilih θ sehingga cosθ=x/r,sinθ=y/r. Maka

```math
x=r\cos\theta,\quad y=r\sin\theta.
```

Bentuk inverse r=norm dan sudut dari direction. Selalu pilih θ lewat kedua tanda, bukan cos saja. Jika r=0, semua θ memberi (0,0); arah tidak unik, tidak boleh hitung x/r. Konvensi standar r≥0 dan 0≤θ<2π memberi unik bagi r>0; alternatif θ+2kπ sama titik.

Sistem dengan radius signed mengizinkan (−r,θ)=(r,θ+π), tapi bukan konvensi r=norm. Cartesian berasal dari nama René Descartes (Latin Cartesius) dalam nomenklatur koordinat; sistem rectangular memakai axes perpendicular seperti di Bab 6.1.

Contoh polar (4,−π/6) → (2√3,−2), QIV; (3,5π/4) →(−3√2/2,−3√2/2). Dari Cartesian (−3,3√3), r=6, cos=−1/2,sin=√3/2 ⇒θ=2π/3. Dari (−5,0), r=5,θ=π. Dari (√5,−√5), r=√10, θ=7π/4 atau −π/4. 
Jika a²+b²=1 maka (a,b) ada di unit circle; ray menuju titik menentukan θ, unique modulo2π. Jika a>0, pilih θ∈(−π/2,π/2) (representasi signed) dengan tanda b; jika b=0, θ=0. Jika a<0, QII atau QIII, atau negative x-axis bila b=0.

Jika a=0, b=±1, arah π/2 atau 3π/2. R1 memakai bentuk signed angle ketika a positive; untuk w principal [0,2π) ubah sudut negative dengan tambah2π. Untuk nilai arbitrary seperti (a,b)=(2,3), dapat menentukan quadrant dan normalized pair tanpa menghitung sudut desimal; penulisan atan2(y,x) adalah fungsi komputasional yang akan dijelaskan setelah tangent dan inverse trig, bukan syarat pembelajaran sekarang.

## 6. Grafik sin dan cos

Satu sudut t sebagai real radian menjadi absis horizontal grafik; ordinat adalah sin t (tinggi titik unit circle), bukan menggambar circle itu sendiri. Interval [0,2π]:
- sin: 0 naik ke1 di π/2; turun ke0 diπ; turun ke−1 di3π/2; naik ke0 di2π.
- cos: 1 turun ke0 diπ/2; turun ke−1 diπ; naik ke0 di3π/2; naik ke1 di2π.
Bukti monotonicity dari posisi pada quarter circle: ketika bergerak counterclockwise, koordinat vertikal/horizontal berubah monotonic sesuai quadrant. Pada quarter circle bisa juga gunakan y=±√(1−x²), x bergerak dari 1 ke0 dan seterusnya. Ini **bukan** bukti derivative; calculus akan membuktikan rate perubahan dan continuum lebih formal.
Setiap grafik diulang per2π; period terkecil adalah 2π (untuk sinus, sin T=0 ⇒T integer π; agar f(x+T)=f(x) untuk semua x perlu juga sin(π/2+T)=1, sehingga T=2πk; cos, cos T=cos0=1 sudah memaksa kelipatan 2π). Amplitudo1, range [−1,1], domain seluruh real. Zeros sin kπ; cos π/2+kπ. Max/min sin pada π/2+2kπ dan3π/2+2kπ; cos pada 2kπ danπ+2kπ.

![Grafik sinus dan kosinus](assets/trig-periodic-graphs.svg)

Untuk y=sin nx atau cos nx, n positive integer seperti 2,3,4,5 (seluruh keluarga source §3), period T=2π/n, amplitude unchanged. Di x=0 sampai 2π/n, sampel quarter positions 0,π/(2n),π/n,3π/(2n),2π/n, ordinat same sequence dasar. Dalam interval 0…2π terdapat n siklus. Jika n<0, |n| period denominator dan parity: sin(−nx)=−sin nx, cos(−nx)=cos nx. n=0 fungsi constant (0 atau1), every positive T is period, tidak ada least positive period. 
Perluasan y=A sin(Bx)+D (or cos) dengan B≠0, A≠0: amplitudo |A|, centerline D, range [D−|A|,D+|A|], period2π/|B|. Contoh 2sin3x−1 →range[−3,1], period2π/3, zero saat sin3x=1/2. Ini belum model time-frequency applied full; x dalam radian, kalau x adalah waktu, parameter B harus memiliki unit rad/time. 

Untuk sin(−x), cermin grafik sin pada x-axis atau y-axis (odd); cos(−x)=cos x, mirror y-axis tidak mengubah. Untuk sin(2x), compress horizontal factor 1/2 (jangan multiply amplitude). Cos(3x) compress to period2π/3. Buat tabel sample lima titik sebelum smooth sketch; grafik di sini ialah fungsi exact yang didefinisikan dengan unit circle, bukan polylines yang menghubungkan sampel. Diagram sampel numerik hanya ilustrasi. 

## 7. Latihan bertingkat

1. Ubah 25° ke radian exact dan arah akhir [0,360).
2. Ubah 35° ke radian exact dan arah akhir [0,360).
3. Ubah 50° ke radian exact dan arah akhir [0,360).
4. Ubah 65° ke radian exact dan arah akhir [0,360).
5. Ubah 80° ke radian exact dan arah akhir [0,360).
6. Ubah 95° ke radian exact dan arah akhir [0,360).
7. Ubah 115° ke radian exact dan arah akhir [0,360).
8. Ubah 125° ke radian exact dan arah akhir [0,360).
9. Ubah 155° ke radian exact dan arah akhir [0,360).
10. Ubah 170° ke radian exact dan arah akhir [0,360).
11. Ubah 200° ke radian exact dan arah akhir [0,360).
12. Ubah 255° ke radian exact dan arah akhir [0,360).
13. Ubah 305° ke radian exact dan arah akhir [0,360).
14. Ubah 335° ke radian exact dan arah akhir [0,360).
15. Ubah -35° ke radian exact dan arah akhir [0,360).
16. Ubah -725° ke radian exact dan arah akhir [0,360).
17. Ubah 750° ke radian exact dan arah akhir [0,360).
18. Ubah 1020° ke radian exact dan arah akhir [0,360).
19. Ubah π/12 rad ke derajat signed, dan arah akhir principal.
20. Ubah 7·π/18 rad ke derajat signed, dan arah akhir principal.
21. Ubah 19·π/8 rad ke derajat signed, dan arah akhir principal.
22. Ubah −π/3 rad ke derajat signed, dan arah akhir principal.
23. Ubah 17·π/6 rad ke derajat signed, dan arah akhir principal.
24. Ubah -11·π/4 rad ke derajat signed, dan arah akhir principal.
25. Ubah 31·π/9 rad ke derajat signed, dan arah akhir principal.
26. Ubah 25·π/12 rad ke derajat signed, dan arah akhir principal.
27. Ubah -31·π/6 rad ke derajat signed, dan arah akhir principal.
28. Ubah 13·π/3 rad ke derajat signed, dan arah akhir principal.
29. Ubah 7·π/5 rad ke derajat signed, dan arah akhir principal.
30. Ubah -9·π/8 rad ke derajat signed, dan arah akhir principal.
31. Ubah 49·π/12 rad ke derajat signed, dan arah akhir principal.
32. Ubah 11·π/10 rad ke derajat signed, dan arah akhir principal.
33. Ubah 15·π/7 rad ke derajat signed, dan arah akhir principal.
34. Ubah 3·π/2 rad ke derajat signed, dan arah akhir principal.
35. Radius 2, sudut π/6. Cari panjang busur dan area sektor (θ≤2π).
36. Radius 3, sudut π/2. Cari panjang busur dan area sektor (θ≤2π).
37. Radius 4, sudut π/2. Cari panjang busur dan area sektor (θ≤2π).
38. Radius 5, sudut π. Cari panjang busur dan area sektor (θ≤2π).
39. Radius 6, sudut 5·π/6. Cari panjang busur dan area sektor (θ≤2π).
40. Radius 7, sudut 3·π/2. Cari panjang busur dan area sektor (θ≤2π).
41. Radius 8, sudut 7·π/6. Cari panjang busur dan area sektor (θ≤2π).
42. Radius 9, sudut π/4. Cari panjang busur dan area sektor (θ≤2π).
43. Radius 10, sudut π/3. Cari panjang busur dan area sektor (θ≤2π).
44. Radius 11, sudut 3·π/4. Cari panjang busur dan area sektor (θ≤2π).
45. Tentukan sin,cos −π dan sketsa arah.
46. Tentukan sin,cos -5·π/4 dan sketsa arah.
47. Tentukan sin,cos -2·π/3 dan sketsa arah.
48. Tentukan sin,cos -3·π/4 dan sketsa arah.
49. Tentukan sin,cos −π/3 dan sketsa arah.
50. Tentukan sin,cos −π/4 dan sketsa arah.
51. Tentukan sin,cos 0 dan sketsa arah.
52. Tentukan sin,cos π/4 dan sketsa arah.
53. Tentukan sin,cos π/3 dan sketsa arah.
54. Tentukan sin,cos 3·π/4 dan sketsa arah.
55. Tentukan sin,cos 2·π/3 dan sketsa arah.
56. Tentukan sin,cos 5·π/4 dan sketsa arah.
57. Ray melalui (3,4). Hitung r, sin θ dan cos θ.
58. Ray melalui (-3,4). Hitung r, sin θ dan cos θ.
59. Ray melalui (-5,-12). Hitung r, sin θ dan cos θ.
60. Ray melalui (5,-12). Hitung r, sin θ dan cos θ.
61. Ray melalui (0,7). Hitung r, sin θ dan cos θ.
62. Ray melalui (-8,0). Hitung r, sin θ dan cos θ.
63. Ray melalui (9,12). Hitung r, sin θ dan cos θ.
64. Ray melalui (8,-15). Hitung r, sin θ dan cos θ.
65. Ray melalui (-20,21). Hitung r, sin θ dan cos θ.
66. Ray melalui (7,24). Hitung r, sin θ dan cos θ.
67. Sudut Q1, |sin θ|=3/5. Cari sin dan cos.
68. Sudut Q2, |sin θ|=3/5. Cari sin dan cos.
69. Sudut Q3, |sin θ|=3/5. Cari sin dan cos.
70. Sudut Q4, |sin θ|=3/5. Cari sin dan cos.
71. Sudut Q1, |sin θ|=5/13. Cari sin dan cos.
72. Sudut Q2, |sin θ|=5/13. Cari sin dan cos.
73. Sudut Q3, |sin θ|=5/13. Cari sin dan cos.
74. Sudut Q4, |sin θ|=5/13. Cari sin dan cos.
75. Sudut Q1, |sin θ|=8/17. Cari sin dan cos.
76. Sudut Q2, |sin θ|=8/17. Cari sin dan cos.
77. Sudut Q3, |sin θ|=8/17. Cari sin dan cos.
78. Sudut Q4, |sin θ|=8/17. Cari sin dan cos.
79. Sudut Q1, |sin θ|=7/25. Cari sin dan cos.
80. Sudut Q2, |sin θ|=7/25. Cari sin dan cos.
81. Sudut Q3, |sin θ|=7/25. Cari sin dan cos.
82. Sudut Q4, |sin θ|=7/25. Cari sin dan cos.
83. Observer berjarak perpendicular 300 m dari awal lintasan, sudut ke objek π/6. Cari jarak observer-object.
84. Observer berjarak perpendicular 400 m dari awal lintasan, sudut ke objek π/4. Cari jarak observer-object.
85. Observer berjarak perpendicular 500 m dari awal lintasan, sudut ke objek π/3. Cari jarak observer-object.
86. Observer berjarak perpendicular 600 m dari awal lintasan, sudut ke objek π/6. Cari jarak observer-object.
87. Observer berjarak perpendicular 700 m dari awal lintasan, sudut ke objek π/4. Cari jarak observer-object.
88. Observer berjarak perpendicular 800 m dari awal lintasan, sudut ke objek π/3. Cari jarak observer-object.
89. Observer berjarak perpendicular 900 m dari awal lintasan, sudut ke objek π/6. Cari jarak observer-object.
90. Observer berjarak perpendicular 1000 m dari awal lintasan, sudut ke objek π/4. Cari jarak observer-object.
91. Observer berjarak perpendicular 1100 m dari awal lintasan, sudut ke objek π/3. Cari jarak observer-object.
92. Observer berjarak perpendicular 1200 m dari awal lintasan, sudut ke objek π/6. Cari jarak observer-object.
93. Observer 5 km dari dasar benda naik vertikal. Jika cos θ=1/5, jarak observer-object?
94. Observer 6 km dari dasar benda naik vertikal. Jika cos θ=3/10, jarak observer-object?
95. Observer 7 km dari dasar benda naik vertikal. Jika cos θ=2/5, jarak observer-object?
96. Observer 8 km dari dasar benda naik vertikal. Jika cos θ=1/2, jarak observer-object?
97. Observer 9 km dari dasar benda naik vertikal. Jika cos θ=3/5, jarak observer-object?
98. Observer 10 km dari dasar benda naik vertikal. Jika cos θ=7/10, jarak observer-object?
99. Observer 11 km dari dasar benda naik vertikal. Jika cos θ=4/5, jarak observer-object?
100. Observer 12 km dari dasar benda naik vertikal. Jika cos θ=1/5, jarak observer-object?
101. Observer 13 km dari dasar benda naik vertikal. Jika cos θ=3/10, jarak observer-object?
102. Observer 14 km dari dasar benda naik vertikal. Jika cos θ=2/5, jarak observer-object?
103. Adjacent a=5, cos θ=1/10; hypotenuse?
104. Opposite b=6, sin θ=1/5; hypotenuse?
105. Hypotenuse c=7, cos θ=3/10; adjacent?
106. Hypotenuse c=8, sin θ=2/5; opposite?
107. Adjacent a=9, cos θ=1/2; hypotenuse?
108. Opposite b=10, sin θ=3/5; hypotenuse?
109. Hypotenuse c=11, cos θ=7/10; adjacent?
110. Hypotenuse c=12, sin θ=1/10; opposite?
111. Adjacent a=13, cos θ=1/5; hypotenuse?
112. Opposite b=14, sin θ=3/10; hypotenuse?
113. Hypotenuse c=15, cos θ=2/5; adjacent?
114. Hypotenuse c=16, sin θ=1/2; opposite?
115. Plot polar (1,−π) dan ubah Cartesian.
116. Plot polar (2,-5·π/4) dan ubah Cartesian.
117. Plot polar (3,-2·π/3) dan ubah Cartesian.
118. Plot polar (4,-3·π/4) dan ubah Cartesian.
119. Plot polar (5,−π/3) dan ubah Cartesian.
120. Plot polar (1,−π/4) dan ubah Cartesian.
121. Plot polar (2,0) dan ubah Cartesian.
122. Plot polar (3,π/4) dan ubah Cartesian.
123. Plot polar (4,π/3) dan ubah Cartesian.
124. Plot polar (5,3·π/4) dan ubah Cartesian.
125. Plot polar (1,2·π/3) dan ubah Cartesian.
126. Plot polar (2,5·π/4) dan ubah Cartesian.
127. Cartesian (2,2), cari polar principal.
128. Cartesian (-4,-4), cari polar principal.
129. Cartesian (3,3√3), cari polar principal.
130. Cartesian (-2,2√3), cari polar principal.
131. Cartesian (0,-7), cari polar principal.
132. Cartesian (8,0), cari polar principal.
133. Cartesian (-9,0), cari polar principal.
134. Cartesian (√5,−√5), cari polar principal.
135. Cartesian (0,0), cari polar principal.
136. Cartesian (-4,−4√3), cari polar principal.
137. Temukan semua θ dengan sin θ=√2/2, [0,π/2].
138. Temukan semua θ dengan sin θ=1/2, [0,π/2].
139. Temukan semua θ dengan sin θ=√3/2, [0,π/2].
140. Temukan semua θ dengan cos θ=1/2, [0,π/2].
141. Temukan semua θ dengan cos θ=√2/2, [0,π/2].
142. Temukan semua θ dengan cos θ=√3/2, [0,π/2].
143. Temukan semua θ dengan sin θ=−1/2, [−π/2,π/2].
144. Temukan semua θ dengan sin θ=−√2/2, [−π/2,π/2].
145. Temukan semua θ dengan sin θ=−√3/2, [−π/2,π/2].
146. Temukan semua θ dengan sin θ=0, [−π/2,π/2].
147. Temukan semua θ dengan cos θ=0, [0,π/2].
148. Temukan semua θ dengan cos θ=1, [0,π/2].
149. Temukan semua θ dengan cos θ=−1/2, [0,π/2].
150. Temukan semua θ dengan sin θ=1, [0,2π).
151. Temukan semua θ dengan sin θ=−1/2, [0,2π).
152. Temukan semua θ dengan cos θ=1/2, [0,2π).
153. Sketsa y=sin(1x). Beri period dan lima sample satu siklus.
154. Sketsa y=cos(1x). Beri period dan lima sample satu siklus.
155. Sketsa y=sin(2x). Beri period dan lima sample satu siklus.
156. Sketsa y=cos(2x). Beri period dan lima sample satu siklus.
157. Sketsa y=sin(3x). Beri period dan lima sample satu siklus.
158. Sketsa y=cos(3x). Beri period dan lima sample satu siklus.
159. Sketsa y=sin(4x). Beri period dan lima sample satu siklus.
160. Sketsa y=cos(4x). Beri period dan lima sample satu siklus.
161. Sketsa y=sin(5x). Beri period dan lima sample satu siklus.
162. Sketsa y=cos(5x). Beri period dan lima sample satu siklus.
163. Sketsa y=sin(-1x). Beri period dan lima sample satu siklus.
164. Sketsa y=cos(-1x). Beri period dan lima sample satu siklus.
165. Sketsa y=sin(-2x). Beri period dan lima sample satu siklus.
166. Sketsa y=cos(-2x). Beri period dan lima sample satu siklus.
167. Sketsa y=sin(-3x). Beri period dan lima sample satu siklus.
168. Sketsa y=cos(-3x). Beri period dan lima sample satu siklus.
169. Sketsa y=sin(-4x). Beri period dan lima sample satu siklus.
170. Sketsa y=cos(-4x). Beri period dan lima sample satu siklus.
171. Sketsa y=sin(-5x). Beri period dan lima sample satu siklus.
172. Sketsa y=cos(-5x). Beri period dan lima sample satu siklus.
173. Mengapa radian ratio s/r tak berdimensi?
174. Area sector radius r dengan angle 3π?
175. Mengapa √(c²)=|c| penting dalam proof independence ray?
176. Ray (0,0) dapat mendefinisikan sin,cos?
177. Proof sin²+cos²=1.
178. sin²x sama dengan sin(x²)?
179. Proof parity sin odd dan cos even.
180. Proof sin(x+π/2)=cos x.
181. Proof cos(x−π/2)=sin x.
182. Apa range sin,cos?
183. Cos input −1.2 mungkin real?
184. Polar point r=0 mempunyai berapa arah?
185. Jika a²+b²=1 apakah ada θ dengan cos θ=a, sin θ=b?
186. Bedakan y=sin2x vs y=2sinx.
187. Buktikan period terkecil cos=2π.
188. Mengapa sin(kπ)=0 belum membuat π period?
189. Sebut interval monotonic sin dan cos selama [0,2π].
190. Grafik sin(−x), cos(−x) dibanding asli?
191. Apa mode kalkulator jika input π/3?
192. Jika θ angle di antara dua legs right triangle, cosθ=0.3 mungkin?

## 8. Pembahasan latihan

1. 5·π/36 rad; arah akhir 25°.
2. 7·π/36 rad; arah akhir 35°.
3. 5·π/18 rad; arah akhir 50°.
4. 13·π/36 rad; arah akhir 65°.
5. 4·π/9 rad; arah akhir 80°.
6. 19·π/36 rad; arah akhir 95°.
7. 23·π/36 rad; arah akhir 115°.
8. 25·π/36 rad; arah akhir 125°.
9. 31·π/36 rad; arah akhir 155°.
10. 17·π/18 rad; arah akhir 170°.
11. 10·π/9 rad; arah akhir 200°.
12. 17·π/12 rad; arah akhir 255°.
13. 61·π/36 rad; arah akhir 305°.
14. 67·π/36 rad; arah akhir 335°.
15. -7·π/36 rad; arah akhir 325°.
16. -145·π/36 rad; arah akhir 355°.
17. 25·π/6 rad; arah akhir 30°.
18. 17·π/3 rad; arah akhir 300°.
19. 15°; principal 15°.
20. 70°; principal 70°.
21. 855/2°; principal 135/2°.
22. -60°; principal 300°.
23. 510°; principal 150°.
24. -495°; principal 225°.
25. 620°; principal 260°.
26. 375°; principal 15°.
27. -930°; principal 150°.
28. 780°; principal 60°.
29. 252°; principal 252°.
30. -405/2°; principal 315/2°.
31. 735°; principal 15°.
32. 198°; principal 198°.
33. 2700/7°; principal 180/7°.
34. 270°; principal 270°.
35. s=π/3; A=π/3.
36. s=3·π/2; A=9·π/4.
37. s=2·π; A=4·π.
38. s=5·π; A=25·π/2.
39. s=5·π; A=15·π.
40. s=21·π/2; A=147·π/4.
41. s=28·π/3; A=112·π/3.
42. s=9·π/4; A=81·π/8.
43. s=10·π/3; A=50·π/3.
44. s=33·π/4; A=363·π/8.
45. sin=0, cos=−1, sudut principal π.
46. sin=√2/2, cos=−√2/2, sudut principal 3·π/4.
47. sin=−√3/2, cos=−1/2, sudut principal 4·π/3.
48. sin=−√2/2, cos=−√2/2, sudut principal 5·π/4.
49. sin=−√3/2, cos=1/2, sudut principal 5·π/3.
50. sin=−√2/2, cos=√2/2, sudut principal 7·π/4.
51. sin=0, cos=1, sudut principal 0.
52. sin=√2/2, cos=√2/2, sudut principal π/4.
53. sin=√3/2, cos=1/2, sudut principal π/3.
54. sin=√2/2, cos=−√2/2, sudut principal 3·π/4.
55. sin=√3/2, cos=−1/2, sudut principal 2·π/3.
56. sin=−√2/2, cos=−√2/2, sudut principal 5·π/4.
57. r=5, sin=4/5, cos=3/5.
58. r=5, sin=4/5, cos=-3/5.
59. r=13, sin=-12/13, cos=-5/13.
60. r=13, sin=-12/13, cos=5/13.
61. r=7, sin=1, cos=0.
62. r=8, sin=0, cos=-1.
63. r=15, sin=4/5, cos=3/5.
64. r=17, sin=-15/17, cos=8/17.
65. r=29, sin=21/29, cos=-20/29.
66. r=25, sin=24/25, cos=7/25.
67. 3/5, 4/5.
68. 3/5, -4/5.
69. -3/5, -4/5.
70. -3/5, 4/5.
71. 5/13, 12/13.
72. 5/13, -12/13.
73. -5/13, -12/13.
74. -5/13, 12/13.
75. 8/17, 15/17.
76. 8/17, -15/17.
77. -8/17, -15/17.
78. -8/17, 15/17.
79. 7/25, 24/25.
80. 7/25, -24/25.
81. -7/25, -24/25.
82. -7/25, 24/25.
83. cos=√3/2; c=300/cos=600√3/3 m.
84. cos=√2/2; c=400/cos=400√2 m.
85. cos=1/2; c=500/cos=1000 m.
86. cos=√3/2; c=600/cos=1200√3/3 m.
87. cos=√2/2; c=700/cos=700√2 m.
88. cos=1/2; c=800/cos=1600 m.
89. cos=√3/2; c=900/cos=1800√3/3 m.
90. cos=√2/2; c=1000/cos=1000√2 m.
91. cos=1/2; c=1100/cos=2200 m.
92. cos=√3/2; c=1200/cos=2400√3/3 m.
93. 25 km (a/cos).
94. 20 km (a/cos).
95. 35/2 km (a/cos).
96. 16 km (a/cos).
97. 15 km (a/cos).
98. 100/7 km (a/cos).
99. 55/4 km (a/cos).
100. 60 km (a/cos).
101. 130/3 km (a/cos).
102. 35 km (a/cos).
103. 50.
104. 30.
105. 21/10.
106. 16/5.
107. 18.
108. 50/3.
109. 77/10.
110. 6/5.
111. 65.
112. 140/3.
113. 6.
114. 8.
115. (1·−1, 1·0); gunakan perkalian exact yang ditunjukkan; radius 1.
116. (2·−√2/2, 2·√2/2); gunakan perkalian exact yang ditunjukkan; radius 2.
117. (3·−1/2, 3·−√3/2); gunakan perkalian exact yang ditunjukkan; radius 3.
118. (4·−√2/2, 4·−√2/2); gunakan perkalian exact yang ditunjukkan; radius 4.
119. (5·1/2, 5·−√3/2); gunakan perkalian exact yang ditunjukkan; radius 5.
120. (1·√2/2, 1·−√2/2); gunakan perkalian exact yang ditunjukkan; radius 1.
121. (2·1, 2·0); gunakan perkalian exact yang ditunjukkan; radius 2.
122. (3·√2/2, 3·√2/2); gunakan perkalian exact yang ditunjukkan; radius 3.
123. (4·1/2, 4·√3/2); gunakan perkalian exact yang ditunjukkan; radius 4.
124. (5·−√2/2, 5·√2/2); gunakan perkalian exact yang ditunjukkan; radius 5.
125. (1·−1/2, 1·√3/2); gunakan perkalian exact yang ditunjukkan; radius 1.
126. (2·−√2/2, 2·−√2/2); gunakan perkalian exact yang ditunjukkan; radius 2.
127. (2√2, π/4).
128. (4√2, 5π/4).
129. (6, π/3).
130. (4, 2π/3).
131. (7, 3π/2).
132. (8, 0).
133. (9, π).
134. (√10, 7π/4).
135. (0, sebarang θ).
136. (8, 4π/3).
137. π/4.
138. π/6.
139. π/3.
140. π/3.
141. π/4.
142. π/6.
143. −π/6.
144. −π/4.
145. −π/3.
146. 0.
147. π/2.
148. 0.
149. tidak ada.
150. π/2.
151. 7π/6,11π/6.
152. π/3,5π/3.
153. T=2·π; x=[0, π/2, π, 3·π/2, 2·π], y=[0, 1, 0, -1, 0]; amplitude1.
154. T=2·π; x=[0, π/2, π, 3·π/2, 2·π], y=[1, 0, -1, 0, 1]; amplitude1.
155. T=π; x=[0, π/4, π/2, 3·π/4, π], y=[0, 1, 0, -1, 0]; amplitude1.
156. T=π; x=[0, π/4, π/2, 3·π/4, π], y=[1, 0, -1, 0, 1]; amplitude1.
157. T=2·π/3; x=[0, π/6, π/3, π/2, 2·π/3], y=[0, 1, 0, -1, 0]; amplitude1.
158. T=2·π/3; x=[0, π/6, π/3, π/2, 2·π/3], y=[1, 0, -1, 0, 1]; amplitude1.
159. T=π/2; x=[0, π/8, π/4, 3·π/8, π/2], y=[0, 1, 0, -1, 0]; amplitude1.
160. T=π/2; x=[0, π/8, π/4, 3·π/8, π/2], y=[1, 0, -1, 0, 1]; amplitude1.
161. T=2·π/5; x=[0, π/10, π/5, 3·π/10, 2·π/5], y=[0, 1, 0, -1, 0]; amplitude1.
162. T=2·π/5; x=[0, π/10, π/5, 3·π/10, 2·π/5], y=[1, 0, -1, 0, 1]; amplitude1.
163. T=2·π; x=[0, π/2, π, 3·π/2, 2·π], y=[0, -1, 0, 1, 0]; amplitude1.
164. T=2·π; x=[0, π/2, π, 3·π/2, 2·π], y=[1, 0, -1, 0, 1]; amplitude1.
165. T=π; x=[0, π/4, π/2, 3·π/4, π], y=[0, -1, 0, 1, 0]; amplitude1.
166. T=π; x=[0, π/4, π/2, 3·π/4, π], y=[1, 0, -1, 0, 1]; amplitude1.
167. T=2·π/3; x=[0, π/6, π/3, π/2, 2·π/3], y=[0, -1, 0, 1, 0]; amplitude1.
168. T=2·π/3; x=[0, π/6, π/3, π/2, 2·π/3], y=[1, 0, -1, 0, 1]; amplitude1.
169. T=π/2; x=[0, π/8, π/4, 3·π/8, π/2], y=[0, -1, 0, 1, 0]; amplitude1.
170. T=π/2; x=[0, π/8, π/4, 3·π/8, π/2], y=[1, 0, -1, 0, 1]; amplitude1.
171. T=2·π/5; x=[0, π/10, π/5, 3·π/10, 2·π/5], y=[0, -1, 0, 1, 0]; amplitude1.
172. T=2·π/5; x=[0, π/10, π/5, 3·π/10, 2·π/5], y=[1, 0, -1, 0, 1]; amplitude1.
173. Numerator dan denominator keduanya panjang satuan sama, sehingga rasio angka tak berdimensi.
174. Jika sweep dihitung multiplicity, 3πr²/2; bukan region sector biasa, satu putaran sudah cakram lalu half overlap.
175. c>0 untuk ray sama, denominator c r. c<0 menghasilkan arah opposite dan tanda sin/cos berbeda.
176. Tidak, origin tidak memberi arah dan pembagi r=0.
177. Unit point memiliki koordinat cos,sin dan norm1.
178. Tidak, yang pertama kuadrat nilai sinus.
179. R_x maps (cos x,sin x)→(cos x,−sin x) pada direction −x.
180. Quarter CCW maps (a,b)→(−b,a), coordinate sin baru ialah a.
181. Quarter CW maps (a,b)→(b,−a), coordinate cos baru ialah b.
182. [−1,1]. Dari norm unit dan setiap coordinate value tercapai.
183. Tidak, |cos|≤1.
184. Semua θ memetakan origin, arah tidak unik.
185. Ya, (a,b) pada unit circle menentukan ray dan sudut unique modulo2π.
186. Pertama periodπ dan amplitude1; kedua period2π dan amplitude2.
187. Untuk period T, cosT=cos0=1 ⇒T=2πk; positive smallest 2π.
188. Karena sin(π/2+π)=−1 sedangkan sinπ/2=1.
189. Sin naik [0,π/2] dan[3π/2,2π], turun [π/2,3π/2]. Cos turun [0,π], naik [π,2π].
190. Sin reflected, cos sama karena parity.
191. RAD; derajat ekuivalen60° di DEG.
192. Tidak, θ=π/2, cos0; rasio cos a/c berlaku angle antara adjacent leg dan hypotenuse.

## 9. Evaluasi mandiri

Target 20/25. Nyatakan domain, interval sudut, unit, exact radicals sebelum desimal. Grafik harus menunjukkan nol, ekstrem, period dan skala.

1. Ubah 155° ke radian.
2. Ubah −17π/6 ke derajat signed dan principal.
3. R=5, θ=2π/3, panjang busur dan area sektor?
4. Jika x=−13π/4, representasi 2πn+w?
5. Ray melalui (−7,24), sin/cos?
6. Ray di QIV, sin=−5/13. cos?
7. sin 5π/6 dan cos 5π/6?
8. sin −π/4, cos −π/4.
9. sin 23π/6, cos 23π/6.
10. Mengapa x=r cosθ, y=r sinθ valid r=0?
11. Polar (6,5π/6) menjadi Cartesian?
12. Cartesian (−2,−2√3) jadi polar principal?
13. Jika (a,b)=(0,1), direction θ?
14. Selesaikan sin θ=−√2/2, θ∈[−π/2,π/2].
15. Selesaikan cos θ=−√3/2, θ∈[0,2π).
16. Buktikan sin(x+π/2)=cos x.
17. Buktikan sin²x+cos²x=1.
18. Observer adjacent120 m, cos θ=3/5; hypotenuse dan opposite?
19. Hypotenuse 30 cm, sin θ=0.8, opposite dan adjacent?
20. Graph y=sin4x, period dan amplitude?
21. Graph y=cos(−5x), period dan nilai x=0?
22. Graph y=3sin2x−4, range/period?
23. Apakah cos(−x)=−cos x?
24. Di [0,2π] kapan sin mencapai minimum?
25. Apakah cos θ=1.1 mungkin bagi θ real?

## 10. Pembahasan evaluasi dan audit

1. 31π/36.
2. −510°, principal210°.
3. 10π/3,25π/3.
4. n=−2,w=3π/4.
5. sin24/25, cos−7/25.
6. +12/13.
7. 1/2,−√3/2.
8. −√2/2,√2/2.
9. −1/2,√3/2 (principal11π/6).
10. Kedua right side 0, semua θ memetakan origin; rumus direction divide by r tidak valid.
11. (−3√3,3).
12. (4,4π/3).
13. π/2 modulo2π.
14. −π/4.
15. 5π/6,7π/6.
16. Rotasi +π/2 pada unit vector (cos x,sin x) memberi (−sin x,cos x).
17. Norm titik unit circle=1, kuadrat norm ialah jumlah dua kuadrat koordinat.
18. 200 m,160 m.
19. 24 cm,18 cm.
20. π/2,1.
21. 2π/5,1.
22. [−7,−1],π.
23. Tidak, cos even; x=0 memberi 1≠−1.
24. x=3π/2, nilai −1.
25. Tidak, unit circle memberi |coordinate|≤1.

**Audit:** R1 §§11.1–11.3 dibaca penuh hlm.249–266, termasuk semua keluarga latihan akhir. Pengukuran sudut melalui ratio area dan busur, konversi rational multiple π, arah arbitrary signed/periodic, unit circle dan independence ray, tanda empat quadrant, triangle special, identitas π/2/parity, seluruh tabel positive/negative multiples π/6 dan π/4, model jarak/ketinggian, polar dua arah dan origin, solusi restricted, grafik sin/cos, n=2…5 dan parity.

Kekeliruan tekstual p263 angle di antara kedua kaki diperjelas sesuai gambar aslinya. Elaborasi period minimum dan skala grafik orisinal. Tangen belum ditutup dalam bagian ini.
