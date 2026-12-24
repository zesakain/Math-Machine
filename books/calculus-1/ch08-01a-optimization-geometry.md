# Bab 8.1 A — Optimisasi dan geometri: menemukan pilihan terbaik

## 8.1 A.1 Optimisasi bukan hanya menyelesaikan f′=0

Optimisasi (*optimization*) berasal dari Latin *optimus*, terbaik. Dalam matematika kita mencari nilai terbesar atau terkecil dari suatu fungsi tujuan pada himpunan pilihan yang diperbolehkan. Fungsi tujuan dan himpunan pilihan harus ditentukan terlebih dahulu; tanpa keduanya, kata terbaik tidak memiliki arti yang jelas.

Misalnya, sebuah kotak dapat dirancang untuk volume terbesar dengan bahan tetap, atau untuk penggunaan bahan terkecil dengan volume tetap. Kedua pertanyaan berbeda. Ukuran, batas fisik, dan komponen yang dihitung sebagai bahan menentukan fungsi yang harus dioptimalkan.

Kita akan menggunakan prosedur:

1. Nyatakan besaran tujuan dalam satuan yang sesuai, misalnya area dalam m².
2. Identifikasi kendala dan domain fisik. Nyatakan apakah ukuran nol diperbolehkan dan apakah semua pilihan dapat diwujudkan.
3. Eliminasi kendala bila mungkin agar fungsi tujuan bergantung pada satu variabel.
4. Periksa kontinuitas, titik stasioner (turunan nol), titik turunan gagal, dan batas domain.
5. Gunakan EVT (teorema nilai ekstrem), tanda turunan, konveksitas, ketaksamaan, atau limit untuk **membuktikan** pilihan terbaik.
6. Kembalikan nilai variabel ke semua ukuran fisik dan verifikasi satuan serta kendala.

Kata *stationary* berkaitan dengan Latin *stare*, berdiri. Titik stasioner berarti gradien/turunan nol pada titik yang dapat diturunkan. Ia bukan sinonim ekstremum. Fungsi $x^3$ mempunyai turunan nol di nol, tetapi tidak memiliki maksimum atau minimum lokal di sana.

## 8.1 A.2 Dari kandidat ke keputusan global

Jika $f$ kontinu pada interval tertutup terbatas $[a,b]$, EVT menjamin maksimum dan minimum global tercapai. Setiap ekstremum di titik interior yang terdiferensialkan harus stasioner (teorema Fermat). Maka cari semua titik interior dengan $f'=0$ atau turunan tidak ada, ditambah kedua ujung.

Jika himpunan kandidat berhingga, evaluasi fungsi tujuan di semua kandidat dan bandingkan. Bila ada tak terhingga kandidat, kita membutuhkan argumen struktur; jangan menganggap daftar kandidat selalu berhingga.

Contoh: $f(x)=x^3-3x$ pada $[-2,3]$.

```math
f'(x)=3(x^2-1).
```

Kandidat interior $x=-1,1$, ujung $-2,3$. Nilainya:

| $x$ | $f(x)$ |
| ---: | ---: |
| $-2$ | $-2$ |
| $-1$ | $2$ |
| $1$ | $-2$ |
| $3$ | $18$ |

Maksimum global 18 pada $x=3$, minimum global $-2$ pada $x=-2$ dan $x=1$. Maksimum lokal di $-1$ bukan maksimum global.

Contoh nondiferensial: $f(x)=|x-2|$ pada $[0,3]$. Kandidat interior $2$ bukan titik turunan nol: turunan justru gagal. Minimum nol di $2$, maksimum 2 di $0$. Mengabaikan sudut membuat solusi minimum hilang.

Pada fungsi bagian $g(x)=x^2$ untuk $x\ne1$, $g(1)=-4$, diskontinuitas ada di 1. Jika domain $[0,2]$, minimum di 1, maksimum 4 di 2; ini dapat dicek langsung, bukan membuktikan lewat EVT yang hipotesisnya gagal. Bahkan fungsi tak kontinu pada interval tertutup dapat tidak mencapai supremum, misalnya $H(x)=x$ untuk $0\le x\lt 1$, $H(1)=0$, supremumnya 1 tanpa maksimum.

### Rata-rata dan median sebagai hasil optimisasi

Diberikan pengukuran real $a_1,\ldots,a_n$, carilah angka $x$ yang meminimalkan jumlah kuadrat galat.

```math
S(x)=\sum_{i=1}^n(x-a_i)^2.
```

Menurunkan dan menyetarakan ke nol memberi

```math
S'(x)=2nx-2\sum_i a_i=0
\quad\Longrightarrow\quad
x=\bar a=\frac1n\sum_i a_i.
```

Karena $S''=2n\gt 0$ dan S kuadratik, ini minimum global tunggal. Pembuktian aljabar bahkan lebih kuat:

```math
S(x)=S(\bar a)+n(x-\bar a)^2.
```

Suku silang hilang karena $\sum_i(\bar a-a_i)=0$. Jadi meminimalkan jumlah galat kuadrat mempunyai makna yang konkret: memilih rata-rata aritmetika.

Untuk jumlah galat mutlak

```math
T(x)=\sum_i|x-a_i|,
```

urutan data berbeda perannya. Urutkan $a_1\le\cdots\le a_n$. Pada interval terbuka yang tidak memuat data, misalkan tepat $j$ data berada di kiri x. Suku-suku tersebut memiliki kemiringan 1, sisanya $-1$, sehingga $T'(x)=2j-n$. Sewaktu melewati data, kemiringan naik. Jika n ganjil, minimum di median $a_{(n+1)/2}$. Jika n genap, seluruh interval $[a_{n/2},a_{n/2+1}]$ meminimalkan T (interval bisa menyusut menjadi satu titik).

Dengan pengukuran 1, 4, 5, rata-rata $10/3$ adalah minimizer kuadrat, median 4 minimizer absolut. Tidak ada satu nilai “terbaik” tanpa memilih cara mengukur galat.

## 8.1 A.3 Optimisasi bentuk dengan kendala panjang

### Persegi panjang dengan keliling tetap

Misalkan pagar dengan panjang total $P\gt 0$ dipakai untuk empat sisi persegi panjang. Tetapkan lebar $x$ dan panjang $y=P/2-x$, dengan $0\lt x\lt P/2$. Luas

```math
A(x)=x(P/2-x).
```

Pada perluasan tertutup $[0,P/2]$, luas kontinu; di kedua ujung luas nol. Turunan $A'(x)=P/2-2x$, sehingga kandidat $x=P/4$. Nilainya $P^2/16\gt 0$, lebih baik dari ujung degenerasi. Jadi maksimum tercapai pada persegi dengan sisi $P/4$.

Kita juga dapat melengkapkan kuadrat: $A(x)=P^2/16-(x-P/4)^2$. Ini membuktikan maksimum global langsung.

Jika satu sisi sudah disediakan dinding sehingga pagar hanya tiga sisi, kendalanya berubah menjadi $2x+y=P$. Luas $x(P-2x)$ maksimum pada $x=P/4$, $y=P/2$. Persegi tidak lagi optimal. Perbedaan berasal dari kendala, bukan perbedaan kalkulus.

### Persegi panjang terinskripsi pada lingkaran

Misalkan persegi panjang terletak pada lingkaran jari-jari $R\gt 0$ dengan semua sudut menyentuh lingkaran. Diagonalnya diameter $2R$; jika sisi-sisinya x,y, maka $x^2+y^2=4R^2$. Luas $A=xy$ dengan x,y positif.

Karena akar kuadrat meningkat pada bilangan nonnegatif, memaksimalkan $A$ sama dengan memaksimalkan $A^2=x^2(4R^2-x^2)$. Ambil $u=x^2$, $0\lt u\lt 4R^2$. Fungsi $4R^2u-u^2$ maksimum pada $u=2R^2$. Maka $x=y=\sqrt2R$, luas maksimum $2R^2$.

Transformasi kuadrat hanya aman bila besaran nonnegatif, seperti area atau jarak. Untuk fungsi bertanda, maksimum f tidak selalu maksimum $f^2$.

### Segitiga dengan keliling tetap

Jika panjang tali $P\gt 0$ membentuk segitiga nondegenerat dengan sisi a,b,c, semikeliling $p=P/2$. Heron memberi

```math
A^2=p(p-a)(p-b)(p-c).
```

Ketiga faktor $p-a,p-b,p-c$ positif dan jumlahnya p. AM-GM memberi produknya paling besar $(p/3)^3$ dengan kesamaan ketika semuanya sama. Jadi a=b=c=P/3, dan luas maksimal $\sqrt3P^2/36$. Ini bukti global tanpa harus mendiferensialkan fungsi dua variabel.

Kendala pertidaksamaan segitiga penting: kita tidak boleh memberikan arti luas pada tiga angka yang tidak bisa membentuk segitiga.

### Persegi di dalam persegi

Untuk persegi luar sisi L, letakkan persegi dalam berpusat sama dan berotasi $\theta\in[0,\pi/2]$ terhadap sisi luar, dengan keempat sudut menyentuh sisi-sisi persegi luar. Proyeksi lebar persegi sisi s adalah $s(\cos\theta+\sin\theta)$. Maka $s=L/(\cos\theta+\sin\theta)$.

Meminimalkan s atau luasnya setara dengan memaksimalkan $\cos\theta+\sin\theta=\sqrt2\cos(\theta-\pi/4)$, yang maksimum $\sqrt2$ pada $\theta=\pi/4$. Luas minimal $L^2/2$. Asumsi semua sudut menyentuh sisi berbeda memastikan persegi tidak dapat sekadar menyusut bebas ke satu titik.

## 8.1 A.4 Bentuk tiga dimensi: volume, luas, dan asumsi penutup

### Silinder tertutup dengan volume tetap

Ambil silinder tegak berjari-jari r dan tinggi h positif, volume tetap $V\gt 0$ dan luas bahan **termasuk** dua tutup bulat.

```math
V=\pi r^2h,\qquad S=2\pi r^2+2\pi rh.
```

Eliminasi h: $h=V/(\pi r^2)$, sehingga

```math
S(r)=2\pi r^2+\frac{2V}{r},\qquad r\gt 0.
```

Pada kedua ujung terbuka ($r\to0^+$ dan $r\to\infty$), S menuju $+\infty$. Turunan

```math
S'(r)=4\pi r-\frac{2V}{r^2}
=\frac{4\pi r^3-2V}{r^2}
```

negatif sebelum $r_*=(V/(2\pi))^{1/3}$ dan positif sesudahnya. MVT menjamin S menurun lalu meningkat, sehingga minimum global tunggal. Pada r tersebut, $V=2\pi r^3$ sehingga $h=2r$.

Jika silinder tanpa tutup atas, luas menjadi $\pi r^2+2V/r$. Kondisi optimal $2\pi r^3=2V$, sehingga $h=r$. Menggunakan hasil “tinggi dua kali radius” untuk wadah tanpa tutup salah karena fungsi tujuan berbeda.

### Kerucut dari segitiga siku-siku

Segitiga siku-siku dengan hipotenusa panjang tetap L diputar terhadap salah satu sisi siku-siku sehingga terbentuk kerucut tegak tinggi h dan jari-jari r. Kendalanya $r^2+h^2=L^2$, $0\lt h\lt L$. Volume

```math
V(h)=\frac{\pi}{3}(L^2-h^2)h.
```

Turunan $\pi(L^2-3h^2)/3$ berubah tanda dari positif ke negatif pada $h=L/\sqrt3$. Kedua ujung degenerasi volume nol; kandidat interior memberi maksimum global. Radius $r=L\sqrt{2/3}$.

### Silinder di dalam kerucut

Ambil kerucut tegak tinggi H dan radius dasar R. Silinder memiliki sumbu sama, dasar pada bidang dasar kerucut dan lingkaran atas menyentuh sisi kerucut. Dari segitiga sebangun, $h=H(1-r/R)$ dengan $0\lt r\lt R$.

- **Volume:** $V=\pi H r^2(1-r/R)$. Turunannya $\pi H r(2-3r/R)$, maksimum pada $r=2R/3$ dan $h=H/3$.
- **Luas selimut:** $S=2\pi H r(1-r/R)$, maksimum pada $r=R/2$ dan $h=H/2$.
- **Luas total:** $S_{\mathrm{total}}=2\pi r^2+2\pi rh$. Jika H=R, ia menyederhana menjadi $2\pi Rr$, yang meningkat ketat pada $(0,R)$. Supremumnya $2\pi R^2$ ketika $r\to R^-$, tetapi tidak tercapai oleh silinder bertinggi positif.

Kasus terakhir menunjukkan bahwa bentuk optimum tidak selalu ada. Kita tidak boleh memasukkan tinggi nol sebagai “silinder” tanpa mengubah domain fisik. Jika bentuk degenerasi diperbolehkan, nilai batas bisa tercapai sebagai model matematika yang berbeda.

### Silinder dan kerucut di dalam bola

Ambil bola radius R, silinder tegak bersumbu melalui pusat bola, dengan setengah tinggi z&gt;0, radius r&gt;0 dan kedua lingkaran tepi menyentuh bola. Pythagoras memberi $r^2+z^2=R^2$.

Volume $V=2\pi z(R^2-z^2)$ maksimum pada $z=R/\sqrt3$, $r=R\sqrt{2/3}$, dengan tanda turunan seperti pada contoh kerucut sebelumnya.

Luas selimut $S_{\mathrm{selimut}}=4\pi rz$, maksimum pada $r=z=R/\sqrt2$ karena kendala kuadrat dan AM–GM. Luas total $S_{\mathrm{total}}=2\pi r^2+4\pi rz$ berbeda. Tetapkan $t=z/r\gt 0$ sehingga $r^2=R^2/(1+t^2)$:

```math
S_{\mathrm{total}}(t)=2\pi R^2\frac{1+2t}{1+t^2}.
```

Turunan pecahan sebanding $1-t-t^2$, sehingga maksimum global terjadi pada $t=(\sqrt5-1)/2$; turunan positif sebelum dan negatif sesudah. Ini memberi $r=R/\sqrt{1+t^2}$ dan $h=2tr$.

Untuk kerucut dalam bola dengan puncak di titik atas bola, tinggi h diukur ke arah bidang alas yang tegak lurus sumbu melalui pusat. Nilai tinggi antara 0 dan $2R$, dan $r^2=R^2-(R-h)^2=2Rh-h^2$. Volume

```math
V(h)=\frac{\pi}{3}(2Rh^2-h^3)
```

mempunyai turunan $\frac{\pi}{3}h(4R-3h)$; maksimum pada $h=4R/3$ dan $r=2\sqrt2R/3$. Verifikasi ujung-ujung degenerasi memberi nol. Semua bentuk ini berdasarkan geometri ideal; toleransi bahan, tebal dinding, dan batas manufaktur dapat mengubah optimum.

## 8.1 A.5 Jarak, lintasan, refleksi, dan refraksi

### Jarak titik ke garis

Untuk titik $P=(u,v)$ dan garis $y=mx+b$, kandidat titik kaki $Q=(x,mx+b)$. Kuadrat jarak

```math
D^2(x)=(x-u)^2+(mx+b-v)^2.
```

Fungsi ini kuadratik dengan koefisien utama $1+m^2\gt 0$. Turunannya nol tepat ketika

```math
x-u+m(mx+b-v)=0,
\quad x_*=\frac{u+m(v-b)}{1+m^2}.
```

Ini minimum global, dan secara geometris kondisi tersebut menyatakan vektor $Q-P$ ortogonal terhadap arah garis $(1,m)$. Untuk garis umum $Ax+By+C=0$, $(A,B)\ne(0,0)$, vektor normalnya $(A,B)$; proyeksi tegak lurus memberi jarak

```math
d=\frac{|Au+Bv+C|}{\sqrt{A^2+B^2}}.
```

Nilai mutlak penting karena jarak tidak negatif. Rumus ini berlaku juga pada garis vertikal. Bila kita meminimalkan jarak ke **ruas** garis yang dibatasi, kaki proyeksi mungkin berada di luar ruas; ujung-ujung perlu diperiksa.

### Hukum refleksi dari lintasan terpendek

Dalam bidang, ambil titik $P=(0,a)$ dan $Q=(L,b)$ dengan a,b,L positif, serta garis cermin horizontal $y=0$. Jalur dari P lewat $X=(x,0)$ ke Q mempunyai panjang

```math
\ell(x)=\sqrt{x^2+a^2}+\sqrt{(L-x)^2+b^2}.
```

Jika titik pantul bebas pada seluruh garis, $\ell\to+\infty$ saat $|x|\to+\infty$. Turunan

```math
\ell'(x)=\frac{x}{\sqrt{x^2+a^2}}-\frac{L-x}{\sqrt{(L-x)^2+b^2}}.
```

Untuk $x\lt 0$, turunan negatif; untuk $x\gt L$, positif. Di interval $(0,L)$, turunan kedua adalah

```math
\ell''(x)=\frac{a^2}{(x^2+a^2)^{3/2}}
+\frac{b^2}{((L-x)^2+b^2)^{3/2}}\gt 0.
```

Jadi $\ell'$ meningkat ketat, berubah tanda antara 0 dan L. Akar tunggal adalah minimum global.

Sudut masuk dan pantul terhadap **normal** (garis tegak lurus cermin) adalah $\alpha,\beta$, dengan $\sin\alpha=x/\sqrt{x^2+a^2}$ dan $\sin\beta=(L-x)/\sqrt{(L-x)^2+b^2}$. Kondisi stasioner memberi $\sin\alpha=\sin\beta$, sehingga $\alpha=\beta$ pada rentang sudut lancip. Ini hukum refleksi dalam model lintasan terpendek.

Pembuktian geometri alternatif: cerminkan P ke $(0,-a)$. Panjang dari P ke X sama dengan panjang dari bayangan ke X. Jumlah dua ruas dari bayangan ke Q paling kecil bila membentuk garis lurus (ketaksamaan segitiga). Titik perpotongan garis dengan cermin memiliki $x_*=La/(a+b)$. Kedua metode cocok.

### Refraksi: ketika kecepatan di kedua medium berbeda

Sekarang P dan Q berada di sisi berlawanan batas lurus antara dua medium homogen, dengan laju rambat positif tetap $v_1,v_2$. Ambil $P=(0,a)$, $Q=(L,-b)$, dan titik potong X di garis batas. Model optika geometris meminimalkan waktu:

```math
\mathcal T(x)=\frac{\sqrt{x^2+a^2}}{v_1}
+\frac{\sqrt{(L-x)^2+b^2}}{v_2}.
```

Turunan kedua positif, sehingga argumen minimum global seperti sebelumnya berlaku. Kondisi turunan nol:

```math
\frac{\sin\alpha}{v_1}=\frac{\sin\beta}{v_2}.
```

Jika didefinisikan indeks bias $n_i=c/v_i$ terhadap laju acuan c yang sama, didapat $n_1\sin\alpha=n_2\sin\beta$ (hukum Snell). Sudut terhadap normal, bukan permukaan. Saat cepat rambat sama, kondisi memberi arah lurus; saat $v_2\lt v_1$, sudut di medium kedua lebih kecil terhadap normal.

Penurunan ini memakai asumsi dua medium homogen, batas lurus, titik penyeberangan bebas, dan model prinsip waktu minimum. Kita tidak menyimpulkan semua lintasan cahaya selalu minimum global dalam konfigurasi sembarang; batas geometris, refleksi total internal, dan optika gelombang memerlukan kondisi lain.

### Model lintasan gabungan

Pada danau bulat radius R, anggap titik keberangkatan dan tujuan saling berseberangan, perahu dapat mendarat pada tepi di antara keduanya, dan orang mendayung dengan laju $v_r\gt 0$ serta berjalan di busur dengan laju $v_w\gt 0$. Parameter $\theta\in[0,\pi]$ adalah sudut pusat antara titik awal dan titik pendaratan.

Panjang jalur $D=2R\sin(\theta/2)+R(\pi-\theta)$. Turunannya $R(\cos(\theta/2)-1)\le0$. Panjang terbesar dicapai dengan berjalan seluruh busur, terkecil dengan mendayung diameter.

Waktu total

```math
T(\theta)=\frac{2R\sin(\theta/2)}{v_r}
+\frac{R(\pi-\theta)}{v_w}.
```

Turunan kedua $-R\sin(\theta/2)/(2v_r)\le0$; fungsi konkaf pada interval ini. Jadi minimum terjadi pada salah satu ujung: waktu seluruh dayung $2R/v_r$, atau seluruh jalan $\pi R/v_w$. Titik stasioner interior, jika ada, justru maksimum waktu. Fungsi tujuan “lihat sebanyak mungkin pemandangan” di sini diproksi dengan panjang perjalanan, bukan ukuran subjektif yang telah terbukti.

## 8.1 A.6 Optimisasi bentuk dan posisi dengan sudut

### Sektor lingkaran

Sektor jari-jari R dengan sudut pusat $\theta$ radian memiliki luas tetap $A\gt 0$, dengan $0\lt \theta\le2\pi$. Untuk sektor dengan dua sisi radial sebagai bagian pagar, secara fisik pilih $0\lt \theta\lt 2\pi$. Rumus panjang pagar $P=2R+R\theta$, dan $A=R^2\theta/2$ memberi

```math
P(R)=2R+\frac{2A}{R},
\qquad R\gt \sqrt{A/\pi}.
```

Turunan $2-2A/R^2$ berubah tanda dari negatif ke positif di $R=\sqrt A$, yang memenuhi domain. Maka minimum global untuk model sektor bersisi radial dicapai pada $\theta=2$ radian, dengan $P=4\sqrt A$.

Jika $\theta=2\pi$ diizinkan sebagai lingkaran utuh **tanpa pagar radial**, fungsi tujuan berubah di titik tersebut: keliling lingkaran $2\sqrt{\pi A}$, bukan $2R+2\pi R$. Ia lebih kecil dari $4\sqrt A$. Bentuk optimum bergantung pada definisi pagar.

### Trapesium dalam setengah lingkaran

Ambil setengah lingkaran radius R dan trapesium dengan alas bawah sepanjang diameter $2R$, alas atas sejajar diameter dan kedua ujung menyentuh busur. Jika setengah panjang alas atas x, tinggi $\sqrt{R^2-x^2}$ dengan $0\le x\le R$.

```math
A(x)=(R+x)\sqrt{R^2-x^2}.
```

Kuadrat area mempunyai turunan $2(R+x)^2(R-2x)$ (mengembangkan $(R+x)^2(R^2-x^2)$ dan memfaktorkan). Tanda positif sebelum $x=R/2$, negatif sesudahnya. Maksimum global terjadi pada $x=R/2$, tinggi $\sqrt3 R/2$, area $3\sqrt3R^2/4$. Jika alas bawah tidak ditetapkan tetapi boleh menjadi bagian diameter, memilih seluruh diameter tidak memperkecil area pada ketinggian tetap.

### Dua ruas bersudut siku-siku dalam lingkaran

Ambil lingkaran berpusat asal radius R, dan titik P=(x,0) bergerak sepanjang diameter horizontal. Dua sinar dari P mengarah ke atas dengan vektor satuan $(1/\sqrt2,1/\sqrt2)$ dan $(-1/\sqrt2,1/\sqrt2)$, sehingga sudut keduanya tetap siku-siku. Panjang ruas sampai tepi lingkaran berturut-turut adalah

```math
t_\pm=\mp\frac{x}{\sqrt2}+\sqrt{R^2-x^2/2}.
```

Rumus didapat dengan mensubstitusikan koordinat $P+t v$ ke persamaan lingkaran dan memilih akar nonnegatif. Jumlah $t_++t_-=2\sqrt{R^2-x^2/2}$ maksimum di $x=0$, yaitu $2R$. Arah kedua sinar ditetapkan eksplisit; jika sudutnya ikut berotasi tanpa batas, persoalan pengoptimalannya berbeda.

### Poligon terinskripsi

Untuk poligon cembung dengan n≥3 titik berbeda pada lingkaran radius R, urutkan titik menurut sudut putar. Misal selisih sudut berurutan $\theta_i\gt 0$ dengan $\sum_i\theta_i=2\pi$. Formula luas bertanda dari determinan memberi

```math
A=\frac{R^2}{2}\sum_{i=1}^n\sin\theta_i.
```

Formula berlaku walaupun pusat di luar poligon: suku dengan celah sudut besar dapat negatif, tetapi luas total orientasi berlawanan jarum jam positif. Perluasan ke domain kompak $\theta_i\ge0$, $\sum\theta_i=2\pi$ memungkinkan memakai EVT untuk fungsi kontinu pada simplex (atau ambil barisan maksimum dengan subbarisan konvergen; sifat kompak sudah dibahas dalam Precalculus).

Jika dua celah bersebelahan $\alpha,\beta$ tidak sama dan $0\lt \alpha+\beta\lt 2\pi$, gantikan keduanya oleh rata-rata. Identitas

```math
\sin\alpha+\sin\beta
=2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}
\lt 2\sin\frac{\alpha+\beta}{2}
```

menunjukkan luas total meningkat. Jika semua celah nol kecuali satu bernilai $2\pi$, luas nol dan bukan maksimum (poligon beraturan memiliki luas positif). Pada kandidat maksimum lainnya, ada paling sedikit dua celah positif. Selama tidak semua celah sama, terdapat pasangan bersebelahan tidak sama dengan jumlah di antara 0 dan $2\pi$: bila dua celah positif berjumlah seluruh $2\pi$, pilih salah satu bersebelahan dengan celah nol (n≥3). Jadi maksimum tidak mungkin memiliki celah-celah tak sama. Semua $\theta_i=2\pi/n$.

Kesimpulan: poligon beraturan memaksimalkan luas, dengan $A_{\max}=\tfrac12 nR^2\sin(2\pi/n)$. Untuk dua segitiga bersebelahan dengan jumlah sudut tetap $\alpha+\beta$ antara 0 dan $2\pi$, argumen yang sama memberi luas maksimal ketika kedua sudut sama.

### Benda kaku melewati koridor

Dua koridor tegak lurus dengan lebar a,b&gt;0, lantai horizontal. Untuk batang tipis kaku dan tanpa tebal, pada orientasi lancip $\theta\in(0,\pi/2)$ ketika batang menyentuh sudut dalam, panjang terbesar yang tersedia untuk orientasi itu dalam model adalah

```math
L(\theta)=\frac a{\sin\theta}+\frac b{\cos\theta}.
```

Dasar geometri berasal dari dua segitiga siku-siku: panjang bagian batang yang melintasi lebar a adalah a/sin θ, bagian lainnya b/cos θ. Untuk memutar batang melalui semua orientasi, panjangnya tidak boleh melebihi **batas paling ketat** di sepanjang orientasi tersebut; maka kita minimalkan L, bukan memaksimalkannya.

Diferensiasi memberi $L'= -a\cos\theta/\sin^2\theta+b\sin\theta/\cos^2\theta$. Kondisi nol setara $b\sin^3\theta=a\cos^3\theta$, atau $\tan^3\theta=a/b$. Karena tan meningkat pada rentang ini, kandidat tunggal, dan turunan berubah dari negatif ke positif. Kedua ujung menuju tak hingga.

Dengan substitusi sin dan cos dari rasio tersebut,

```math
L_{\min}=(a^{2/3}+b^{2/3})^{3/2}.
```

Ini merupakan ambang panjang batang dalam model koridor tak terbatas, tanpa ketebalan, tanpa rintangan lain, dan gerakan yang dapat diatur pada tiap orientasi. Untuk koridor nyata dengan kusen, ketebalan, atau ruang terbatas, rumus itu tidak otomatis menjamin dapat lewat.

### Lipatan segitiga pada kertas

Misalkan lebar lembar panjang adalah a. Sudut kanan bawah (a,0) dipindahkan dengan lipatan lurus ke (0,b) pada sisi kiri, dengan $b\gt 0$. Garis lipatan adalah pembagi tegak lurus ruas antara dua titik tersebut, melewati $(a/2,b/2)$ dan memiliki gradien a/b.

Untuk **lipatan satu sudut berbentuk segitiga** yang memotong sisi bawah dan sisi kanan, diperlukan $0\lt b\le a$ dan panjang lembar melebihi titik potong pada sisi kanan. Titik potong bawah $((a^2-b^2)/(2a),0)$ dan kanan $(a,(a^2+b^2)/(2b))$. Panjang lipatan

```math
\ell(b)=\frac{(a^2+b^2)^{3/2}}{2ab}.
```

Untuk b&gt;0, turunan logaritmik

```math
\frac{\ell'(b)}{\ell(b)}
=\frac{3b}{a^2+b^2}-\frac1b
=\frac{2b^2-a^2}{b(a^2+b^2)}.
```

Tandanya negatif hingga $b=a/\sqrt2$, lalu positif. Panjang minimum $3\sqrt3 a/4$. Bila lembar terlalu pendek atau diizinkan lipatan yang melintasi dua sisi panjang sekaligus, himpunan lipatan dan masalah minimum berbeda; syarat segitiga tidak boleh disembunyikan.

## 8.1 A.7 Domain terbuka, tak terbatas, dan kegagalan pencapaian

Pada interval terbuka, supremum atau infimum tidak harus tercapai. Contoh $f(x)=x$ pada $(0,1)$ mempunyai infimum 0 dan supremum 1, tetapi tidak memiliki minimum atau maksimum. Tidak ada alasan menambahkan ujung yang dikeluarkan domain.

Sebaliknya $f(x)=x+1/x$ pada $(0,\infty)$ mempunyai minimum 2 di 1, walaupun domain terbuka dan tak terbatas. Buktinya $x+1/x-2=(x-1)^2/x\ge0$, atau gunakan tanda $1-1/x^2$. Supremumnya tidak berhingga, bukan maksimum.

**Pemotongan ke interval kompak.** Jika f kontinu pada real dan $f(x)\to+\infty$ saat $x\to\pm\infty$, pilih nilai acuan $f(0)$. Ada M sehingga $f(x)\gt f(0)$ untuk $|x|\gt M$. EVT pada $[-M,M]$ memberi minimum yang tidak lebih dari $f(0)$; karena semua nilai di luar interval lebih besar, ia minimum global. Argumen berlaku pada polinom berderajat genap dengan koefisien utama positif.

Untuk fungsi positif kontinu dengan $f(x)\to0$ di kedua arah tak hingga, pilih titik a dengan $f(a)\gt 0$. Di luar interval cukup besar, nilai lebih kecil dari $f(a)$; EVT memberi maksimum global di dalam interval. Infimum nol tidak tercapai karena fungsi positif. Contoh $1/(1+x^2)$ memiliki maksimum 1 dan infimum 0 tanpa minimum.

### Konveksitas memberi pemeriksaan global

Untuk f terdiferensialkan pada interval dan turunan meningkat, f konveks. Jika $f'(c)=0$, turunan tidak positif di kiri c, tidak negatif di kanan c. Dengan MVT, fungsi menurun lalu meningkat secara nonketat. Ini cukup untuk minimum global di c. Konveksitas ketat atau tanda ketat pada kedua sisi memberikan keunikan. Namun hipotesis titik stasioner harus diperiksa: $e^x$ konveks ketat di seluruh real tetapi tidak memiliki minimum real.

Fungsi $f(x)=x/(1+x^2)$ pada real memiliki turunan $(1-x^2)/(1+x^2)^2$, sehingga maksimum lokal di 1 dan minimum di −1. Limit di kedua arah nol; kedua nilai ekstrem juga global, masing-masing $1/2,-1/2$. Fungsi rasional dengan titik pole memerlukan analisis tiap komponen domain. Misalnya $x+1/(x-1)$ mempunyai domain x≠1; jika kita menemukan minimum pada x&gt;1, itu tidak berarti minimum global pada seluruh domain karena sisi kiri dapat tak berbatas bawah.

Untuk fungsi yang tidak mulus, perhatikan topologi domain. Ambil kurva $(y-x^2)^2=x^5$. Domain real x≥0 dan dua cabang $y=x^2\pm x^{5/2}$. Pada x=0, kedua cabang menuju y=0, dan keduanya positif pada x&gt;0 cukup kecil. Jadi titik asal merupakan minimum lokal relatif kurva terhadap koordinat y, meskipun cabangnya tidak memiliki lingkungan dua sisi di x. Pada cabang bawah, turunan $2x-\tfrac52x^{3/2}$ nol pada x=0 dan $x=(4/5)^2$; titik kedua adalah maksimum lokal cabang tersebut, sementara pada cabang atas tidak demikian. Sebuah relasi dua cabang bukan satu fungsi tunggal sampai cabang dipilih. Ini memperbaiki kebiasaan lama yang mensyaratkan tetangga kiri dan kanan bagi setiap ekstremum, termasuk endpoint.

## 8.1 A.8 Latihan bertingkat

Dalam setiap masalah optimisasi, tuliskan fungsi tujuan, domain pilihan, kandidat (termasuk ujung dan titik nonsmooth), kemudian bukti global. Hasil ukuran tanpa alasan optimum belum merupakan jawaban yang lengkap.
1. Cari maksimum/minimum $f=x^2-4x+1$ pada [0,5].
2. Untuk $f=|x+1|$ pada [−3,2], tentukan ekstrem dan alasan perlu memeriksa titik nondiferensial.
3. Cari minimum $f=x^4$ pada R. Apakah uji turunan kedua positif diperlukan?
4. Fungsi $f(x)=1/x$ pada domain (0,∞). Apakah maksimum atau minimum tercapai?
5. Temukan minimum jumlah kuadrat galat data 2,3,10.
6. Minimalkan jumlah galat mutlak data 1,4,6,9.
7. Untuk $a\gt 0$, tunjukkan $F(x)=1/(1+|x|)+1/(1+|x-a|)$ maksimum pada x=0 atau a.
8. Perimeter 48 m untuk persegi panjang tertutup. Berapa ukuran dan luas terbesar?
9. Pagar 36 m tiga sisi persegi panjang di dekat dinding; cari panjang dan lebar serta luas maksimum.
10. Lingkaran radius 5 cm. Cari area maksimum persegi panjang terinskripsi.
11. Keliling segitiga tetap 24 cm; berapa luas maksimum?
12. Persegi dalam memiliki sudut menyentuh tiap sisi persegi luar sisi 10. Tentukan luas minimumnya.
13. Silinder tertutup volume $54\pi$ cm³; tentukan radius, tinggi dan luas minimum.
14. Silinder tanpa tutup volume $64\pi$ cm³; tentukan ukuran luas minimum.
15. Segitiga siku-siku dengan hipotenusa $6\sqrt3$ cm menghasilkan kerucut. Temukan h/r terbaik untuk volume.
16. Silinder inskripsi kerucut dengan R=9, H=12 cm. Tentukan radius/tinggi untuk memaksimalkan volume.
17. Untuk kerucut yang sama, tentukan silinder luas selimut maksimum.
18. Jika R=H=10 cm, apakah luas total silinder positif-tinggi di dalam kerucut mempunyai maksimum?
19. Bola R=6 cm. Cari volume maksimum silinder inskripsi dan h/r.
20. Bola R=4 cm. Cari kerucut inskripsi volume terbesar.
21. Jarak titik (2,1) ke garis y=2x+3. Cari kaki proyeksi dan panjangnya.
22. Tentukan jarak (−2,4) ke garis 3x+4y−5=0.
23. Jarak titik (3,4) ke ruas sumbu x dari x=0 hingga x=1. Apakah kaki tegak lurus solusi?
24. Cermin horizontal, P=(0,2) dan Q=(9,4). Cari titik pantul minimum dan panjang lintasan.
25. Pada model dua medium, v2=v1/2. Jika sudut masuk α=30°, cari sin β dan jelaskan.
26. Danau radius 2 km; laju dayung 4 km/jam, jalan 8 km/jam. Pilih rute waktu minimum model seberang.
27. Sektor luas A=36 m² dengan dua pagar radial. Tentukan R, θ, perimeter minimal.
28. Apabila lingkaran penuh tanpa pagar radial juga diizinkan pada A=36, bandingkan total pagar.
29. Trapesium dalam setengah lingkaran R=8 cm dengan alas penuh diameter. Cari ukuran area maksimum.
30. Dua ruas siku-siku dengan arah seperti A.6 pada radius 7 cm. Carilah panjang total maksimal.
31. Poligon segi enam beraturan inskripsi R=3 cm: berapa area maksimum semua segi enam inskripsi?
32. Dua koridor lebar 3 m dan 4 m; nyatakan ambang panjang batang tipis.
33. Kertas lebar a=8 cm, lipatan segitiga satu sudut seperti A.6. Berapa b optimum dan panjang lipatan?
34. Buktikan $f(x)=x^4-3x^2+2$ memiliki minimum global tanpa menilai grafik.
35. Untuk $f(x)=1/(1+x^4)$ pada real, apa supremum/infimum?
36. Untuk kurva relasi $y^2=x^3$, periksa ekstrem y di titik asal relatif seluruh kurva.

## 8.1 A.9 Solusi latihan

1. Turunan $2x-4=0$ di 2. f(0)=1, f(2)=−3, f(5)=6; minimum −3, maksimum 6.
2. f(−1)=0 minimum; f(−3)=2, f(2)=3 maksimum. Turunan tidak ada di −1 tetapi titik interior ini kandidat.
3. Minimum 0 pada x=0 dari nonnegativitas; f''(0)=0, sehingga uji turunan kedua tidak menyelesaikan namun minimum tetap ada.
4. Menurun ketat; tak terbatas di atas, infimum 0 tidak tercapai.
5. Rata-rata 5. Galat kuadrat $9+4+25=38$ (minimum global).
6. Setiap x∈[4,6] meminimalkan, dengan jumlah 10. Kemiringan nol di antara dua median.
7. Di $x\lt 0$ kedua suku meningkat, di $x\gt a$ keduanya menurun. Di $[0,a]$ fungsi $1/(1+x)+1/(1+a-x)$ konveks ketat (kedua turunan kedua positif), jadi maksimum pada ujung; nilai $1+1/(1+a)$.
8. Sisi 12 m, luas 144 m². Gunakan kuadrat lengkap atau tanda turunan.
9. Lebar tegak dinding 9 m, sisi sejajar dinding 18 m; luas 162 m².
10. Sisi masing-masing $5\sqrt2$ cm dan luas 50 cm².
11. Segitiga sama sisi 8 cm; luas $16\sqrt3$ cm² dari Heron dan AM–GM.
12. Rotasi 45°, sisi $10/\sqrt2$, luas 50.
13. r=(V/(2π))^(1/3)=3 cm, h=6 cm, S=$54\pi$ cm².
14. r=(V/π)^(1/3)=4 cm, h=4 cm, S=$48\pi$ cm².
15. h=6 cm, r=$6\sqrt2$ cm; volume $144\pi$ cm³.
16. r=6 cm, h=4 cm, volume $144\pi$ cm³.
17. r=4,5 cm, h=6 cm, selimut $54\pi$ cm².
18. Tidak; $S=20\pi r$ pada $0\lt r\lt 10$, supremum 200π cm² tidak tercapai.
19. z=2√3 cm, h=4√3 cm, r=2√6 cm. V=$96\sqrt3\pi$ cm³.
20. h=16/3 cm, r=8√2/3 cm, volume $2048\pi/81$ cm³.
21. x_*=(2+2(1−3))/5=−2/5, y=11/5. Jarak $|2(2)-1+3|/\sqrt5=6/\sqrt5$.
22. $|-6+16-5|/5=1$.
23. Proyeksi x=3 di luar ruas. Minimum di (1,0), jarak √20=2√5.
24. Refleksi P ke (0,−2), titik potong x=9·2/(2+4)=3, panjang $\sqrt{9^2+6^2}=3\sqrt{13}$.
25. Hukum refraksi $\sin\beta=(v_2/v_1)\sin\alpha=1/4$; β lancip lebih kecil dari α, dalam asumsi batas dua medium.
26. Dayung diameter waktu 4/4=1 jam. Jalan setengah busur waktu 2π/8=π/4 jam, lebih cepat; interior tidak dapat minimum karena konkaf.
27. R=√A=6 m, θ=2 rad, panjang 24 m.
28. Keliling lingkaran $12\sqrt\pi\lt 24$, sehingga lebih hemat daripada sektor radial; beda aturan pagar.
29. Setengah alas atas x=4 cm, tinggi $4\sqrt3$ cm, alas bawah 16 cm, atas 8 cm, area $48\sqrt3$ cm².
30. P di pusat; total 14 cm.
31. $(6/2)9\sin(\pi/3)=27\sqrt3/2$ cm².
32. $(3^{2/3}+4^{2/3})^{3/2}$ m, dari minimum orientasi; asumsi koridor ideal.
33. b=$4\sqrt2$ cm, panjang minimum $6\sqrt3$ cm, asumsikan panjang kertas cukup.
34. f→∞ pada kedua arah; EVT setelah membatasi interval. f'=$2x(2x^2-3)$ dengan titik 0, ±√(3/2). f(0)=2 dan f(±√(3/2))=−1/4; minimum global −1/4.
35. Maksimum/supremum 1 di 0, infimum 0 tidak tercapai; f positif dan menuju nol kedua arah.
36. Domain x≥0, dua cabang y=±x^(3/2) memberi nilai positif dan negatif arbitrer dekat asal. Asal bukan ekstrem y pada seluruh relasi, tetapi menjadi minimum cabang atas dan maksimum cabang bawah relatif domain cabangnya.

## 8.1 A.10 Evaluasi penguasaan

1. Maksimalkan $f=x(10-x)$ pada (0,6), periksa endpoint terbuka.
2. Diberikan empat angka 2,5,7,14. Bandingkan minimizer galat kuadrat dan absolut.
3. Silinder tertutup volume $128\pi$ cm³, cari ukuran minimum luas dan buktikan global.
4. Buktikan bentuk kerucut volume maksimum dalam bola radius R mempunyai tinggi 4R/3.
5. P=(0,3), Q=(8,1), cermin y=0. Tentukan titik refleksi minimum dengan bukti geometris.
6. Dua koridor masing-masing lebar 2 m. Turunkan panjang ambang model batang.
7. Tentukan maksimum luas trapesium terinskripsi setengah lingkaran radius 4 dengan alas bawah diameter.
8. Jelaskan mengapa silinder h&gt;0 dalam kerucut R=H tidak mempunyai maksimum luas total.

## 8.1 A.11 Kunci evaluasi

1. Stasioner x=5, f=25, maksimum global dari kuadrat lengkap. Infimum 0 saat x→0⁺ tidak tercapai; x→6 menghasilkan 24, bukan minimum.
2. Rata-rata 7 meminimalkan kuadrat; semua x∈[5,7] meminimalkan absolut. Bukti kuadrat lengkap dan kemiringan bagian.
3. S=2πr²+256π/r. Turunan memiliki nol r=4, tanda negatif lalu positif; h=8, S=96π. Kedua batas menuju ∞.
4. $V(h)=\pi h^2(2R-h)/3$, h∈[0,2R]; turunan πh(4R−3h)/3 positif lalu negatif, ujung nol. Maksimum di 4R/3.
5. Cerminkan P=(0,−3); segmen ke Q memotong y=0 pada x=6. Jumlah ruas paling pendek adalah segmen lurus dengan panjang √(64+16)=4√5.
6. L=2/sin θ+2/cos θ, turunan nol θ=π/4, negatif lalu positif. Ambang $4\sqrt2$ m.
7. A=(4+x)√(16−x²), A²'=$2(4+x)^2(4-2x)$, maksimum x=2, tinggi $2\sqrt3$, area $12\sqrt3$.
8. S=2πRr pada r∈(0,R), meningkat; batas 2πR² hanya tercapai jika r=R,h=0 yang melanggar domain.

Target pribadi 7 dari 8 benar dengan rumus, asumsi, domain dan alasan. Ulangi contoh yang terkait dengan jawaban salah; evaluasi CI08 lengkap menyusul.

## 8.1 A.12 Kredit dan batas sumber

- R4 Michael Spivak, *Calculus* edisi keempat (2008), Ch7 pp.122–132 dan Ch11 pp.188–218, dibaca langsung: jaminan ekstrem, Fermat, tanda turunan dan kondisi global, khususnya latihan 4–20 pp.206–208 (rata-rata/median, jarak, refleksi, bentuk ideal, sektor, danau, poligon, lipatan, koridor), teknik pemodelan dan interval terbuka; pembuktian umum MVT, konveksitas, sketsa, L'Hôpital dan galat sudah atau akan dipelajari dalam unit terkait. Tidak mengklaim seluruh latihan Ch11 diselesaikan di sini.
- R3 Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Bab XI pp.116–131, dibaca langsung: pencarian ekstrem, contoh polinom/rasional dan fungsi bercabang, luas persegi panjang/segitiga, persegi terinskripsi, kerucut/silinder/bola. Definisi ekstrem relatif endpoint/cusp diperiksa; kasus degenerasi dan batas terbuka dibedakan secara eksplisit.
- R7 Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?* edisi kedua (1996), VIII §3 pp.427–433, berdasarkan audit OCR halaman aktual tim penulis sebelumnya: aturan turunan dan contoh refleksi/refraksi. Semua model, pembuktian, latihan dan angka ditulis ulang secara orisinal dengan asumsi dinyatakan.
