# Bab 17.1 A — Integral berganda, daerah variabel, dan perubahan koordinat

Pada bab sebelumnya, fungsi beberapa variabel dianalisis melalui perubahan lokal. Sekarang kita akan mengakumulasi nilai fungsi di seluruh daerah pada bidang atau ruang.

Tujuan integral berganda bukan semata-mata melakukan integral biasa berkali-kali. Kita perlu mendefinisikan ukuran irisan, memahami mengapa urutan integrasi dapat diubah, serta memastikan perubahan koordinat menghitung setiap bagian daerah tepat satu kali.

**Prasyarat:** integral Riemann satu variabel, Teorema Dasar Kalkulus, kontinuitas seragam pada himpunan kompak, luas/volume Jordan, transformasi linear dan determinan, diferensial total, matriks Jacobian, aturan rantai dan Teorema Fungsi Invers.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 14 hlm. 323–326 (integral ganda, integral rangkap tiga, batas variabel). R5b, Philip Korman, *Lectures on Linear Algebra and its Applications*, versi lengkap revisi 20 Agustus 2023, §7.2 hlm. 263–268, khususnya hlm. 265–266 dan latihan 2–4 (determinan Jacobian, polar, elips dan perubahan linear). Sumber R5b resmi penulis: [Text1.pdf](https://homepages.uc.edu/~kormanp/Text1.pdf). Contoh, latihan dan pembuktian tambahan disusun sendiri. Koordinat silinder dan bola serta aplikasi fisik lebih lanjut diteruskan pada bagian berikutnya.

## CII17.01 — Integral Riemann dua dan tiga dimensi

### Dari luas menuju akumulasi dalam banyak dimensi

Pada suatu selang $[a,b]$, integral Riemann menjumlahkan nilai fungsi dikali panjang potongan kecil. Dalam dua dimensi, panjang potongan diganti luas. Dalam tiga dimensi, ia diganti volume.

Kata *integral* berakar dari istilah Latin *integer*, utuh. Dalam konteks ini kita menyatukan kontribusi kecil menjadi ukuran total.

Ambil persegi panjang

```math
R=[a,b]\times[c,d].
```

Bagi sisi pertama menjadi $a=x_0\lt \cdots\lt x_m=b$, dan sisi kedua menjadi $c=y_0\lt \cdots\lt y_n=d$. Potongan bidang adalah

```math
R_{ij}=[x_{i-1},x_i]\times[y_{j-1},y_j],
\qquad
\Delta A_{ij}=\Delta x_i\Delta y_j.
```

Pilih satu titik sampel $(\xi_{ij},\eta_{ij})$ di setiap sel. Jumlah Riemann dua dimensi:

```math
S(P)=\sum_{i=1}^{m}\sum_{j=1}^{n}
f(\xi_{ij},\eta_{ij})\Delta x_i\Delta y_j.
```

Bila $f$ kontinu pada persegi panjang tertutup, ia kontinu seragam. Jika semua diameter sel kecil, osilasi fungsi pada setiap sel paling banyak suatu $\varepsilon\gt 0$. Jumlah atas dikurangi jumlah bawah lalu paling banyak $\varepsilon(b-a)(d-c)$. Refinement partisi memperbesar jumlah bawah dan memperkecil jumlah atas, sehingga keduanya memiliki batas bersama. Setiap jumlah sampel berada di antaranya.

Limit itulah definisi integral ganda Riemann:

```math
\iint_R f(x,y)\,dA
=\lim_{\operatorname{mesh}(P)\to0}
\sum_{i,j} f(\xi_{ij},\eta_{ij})\Delta A_{ij}.
```

*Mesh* berarti ukuran sel terbesar, misalnya diameter terbesar. Ketika mesh menuju nol, semua potongan mengecil, bukan hanya jumlah potongan bertambah pada satu arah.

Jika $f\ge0$, setiap suku adalah taksiran volume sebuah balok kecil dengan alas $\Delta A$ dan tinggi $f$. Jika $f$ dapat negatif, integral merupakan akumulasi bertanda, bukan volume geometris total di antara grafik dan bidang $xy$. Untuk volume total gunakan $|f|$.

### Dimensi dan satuan

Jika $f=1$, integral ganda mengembalikan luas $R$. Jika $f$ adalah tebal benda dalam meter, integral $f\,dA$ mempunyai satuan meter kubik.

Jika $f$ massa per satuan luas, integral ganda memberi massa. Jadi integral ganda tidak harus selalu memiliki satuan volume. Bergantung pada satuan fungsi yang diakumulasi dan ukuran daerah.

Contoh: $f(x,y)=5$ pada $R=[0,3]\times[0,2]$. Setiap potongan menyumbang $5\Delta A$, sehingga jumlahnya tepat $5\cdot6=30$ tanpa memerlukan limit lebih lanjut.

### Integral rangkap tiga

Untuk balok

```math
B=[a,b]\times[c,d]\times[e,g],
```

bagi tiga sisi. Setiap sel $B_{ijk}$ memiliki volume $\Delta x_i\Delta y_j\Delta z_k$.

```math
\iiint_B f(x,y,z)\,dV
=\lim_{\operatorname{mesh}(P)\to0}
\sum_{i,j,k} f(\xi_{ijk},\eta_{ijk},\zeta_{ijk})
\Delta x_i\Delta y_j\Delta z_k.
```

Pembuktian keberadaan untuk $f$ kontinu sama: celah jumlah atas-bawah dibatasi oleh osilasi maksimum fungsi kali volume balok.

Jika integran satu, nilai integral adalah volume daerah; jika integran massa per satuan volume, hasilnya massa. Pernyataan "integral rangkap tiga menghitung volume empat dimensi" hanya salah satu interpretasi geometris apabila integran sebuah tinggi tambahan, bukan definisi yang wajib.

### Daerah umum dan ukuran Jordan

Tidak semua daerah berbentuk persegi panjang. Kita memerlukan definisi yang dapat menangani segitiga, disk, elips dan benda padat teratur.

Himpunan terbatas disebut terukur Jordan apabila dapat diaproksimasi dari dalam dan luar oleh gabungan berhingga sel persegi panjang atau balok dengan selisih luas/volume arbitrer kecil. Syarat cukup yang sering dipakai: batas daerah dapat ditutup oleh berhingga sel dengan total luas/volume sekecil apa pun. Kita sebut batas demikian berukuran Jordan nol.

Untuk daerah Jordan $D\subset R$ dan fungsi kontinu $f$ pada daerah tersebut (diasumsikan kompak), definisikan fungsi perluasan

```math
\widetilde f(x,y)=
\begin{cases}
f(x,y),&(x,y)\in D,\\
0,&(x,y)\notin D.
\end{cases}
```

Lalu $\iint_Df:=\iint_R\widetilde f$. Fungsi ini mungkin tidak kontinu di batas $D$, tetapi tetap Riemann-integrabel: di sel yang jauh dari batas, gunakan kontinuitas seragam $f$ atau fungsi nol; di sel yang menyentuh batas, osilasi dibatasi konstanta kali luas total penutup batas yang dapat dibuat kecil.

Definisi ini tidak bergantung pada persegi panjang pembungkus. Memperluas pembungkus hanya menambah integral nol.

Daerah dengan bebas menentukan bagian interior dan batas tidak melalui pola teratur bisa gagal terukur Jordan. Misalnya titik-titik rasional di sebuah bidang persegi memiliki titik rasional dan irasional berdekatan di mana pun, sehingga batasnya seluruh persegi. Jangan menganggap rumus Riemann otomatis berlaku untuk setiap himpunan arbitrer.

### Sifat dasar

Linearitas, monotonicitas dan aditivitas pada bagian yang interiornya tidak tumpang tindih mengikuti sifat jumlah hingga dan limit Riemann. Jika bagian-bagian hanya beririsan pada batas yang berukuran nol, tidak terjadi perhitungan ganda bermakna.

```math
\left|\iint_D f\,dA\right|\le\iint_D|f|\,dA.
```

Ketaksamaan ini muncul dari ketaksamaan segitiga pada tiap jumlah Riemann. Batas sama berlaku bagi integral tiga dimensi.

## CII17.02 — Integral teriterasi dan teorema Fubini

### Makna teriterasi

*Iterasi* dari Latin *iterare*, mengulang. Integral teriterasi berarti melakukan integral satu variabel, kemudian memakai hasilnya sebagai integran berikutnya.

Misalkan $f$ kontinu pada $R=[a,b]\times[c,d]$. Bentuk

```math
g(x)=\int_c^d f(x,y)\,dy
```

memperlakukan $x$ tetap selama integrasi terhadap $y$. Karena $f$ kontinu seragam, untuk $x'$ dekat $x$, selisih $|f(x',y)-f(x,y)|$ kecil secara seragam terhadap seluruh $y\in[c,d]$. Maka $g$ kontinu.

Integral teriterasi adalah $\int_a^b g(x)dx$. Kita harus membuktikan bahwa ini sama dengan integral ganda Riemann, bukan mengasumsikannya.

### Bukti Fubini untuk fungsi kontinu pada kotak

Teorema Fubini dinamai dari Guido Fubini. Pada versi yang kita perlukan:

```math
\iint_R f\,dA
=\int_a^b\left(\int_c^d f(x,y)dy\right)dx
=\int_c^d\left(\int_a^b f(x,y)dx\right)dy.
```

Bukti: pada setiap sel $R_{ij}$ sebut $m_{ij}$ infimum $f$ dan $M_{ij}$ supremumnya. Jika $x$ berada pada potongan $i$, maka untuk setiap $j$ nilai integral dalam pada potongan $y$ memenuhi

```math
m_{ij}\Delta y_j
\le \int_{y_{j-1}}^{y_j}f(x,y)dy
\le M_{ij}\Delta y_j.
```

Jumlahkan atas $j$, lalu integralkan $x$ pada potongan $i$. Kita peroleh batas bawah $\sum_j m_{ij}\Delta y_j\Delta x_i$ dan batas atas dengan $M_{ij}$. Jumlahkan atas $i$. Integral teriterasi terjepit oleh jumlah Darboux dua dimensi.

Ketika mesh menuju nol, celah jumlah bawah dan atas menuju nol. Maka integral teriterasi sama dengan integral ganda. Tukar peran $x,y$ untuk membuktikan kesamaan urutan lain.

Untuk fungsi kontinu pada balok tiga dimensi, gunakan argumen serupa atau kelompokkan dua variabel sebagai satu persegi panjang. Setelah memperoleh integral dalam yang kontinu pada parameter yang tersisa, ulangi Fubini. Semua enam urutan integrasi pada balok memberi hasil sama.

Teorema dengan asumsi lebih umum juga tersedia, tetapi menukar integral tak wajar atau fungsi tak terbatas memerlukan pemeriksaan tambahan. Versi kontinu di atas cukup bagi contoh kita.

### Contoh dua urutan

Hitung integral $f(x,y)=x+2y$ pada $[0,2]\times[0,1]$.

Jika $y$ di dalam, maka $\int_0^1(x+2y)dy=x+1$. Integral terhadap $x$ memberi

```math
\int_0^2(x+1)dx=4.
```

Jika $x$ di dalam, $\int_0^2(x+2y)dx=2+4y$. Integral terhadap $y$ dari nol sampai satu memberi empat juga.

Perhatikan urutan notasi: $\int_a^b\int_c^d f\,dy\,dx$ berbeda dengan $\int_c^d\int_a^b f\,dx\,dy$ sebagai instruksi evaluasi, tetapi nilainya sama menurut Fubini dengan hipotesis di atas.

### Fungsi berbentuk produk

Jika $f(x,y)=u(x)v(y)$ pada kotak dan kedua faktor kontinu, Fubini memberi

```math
\iint_R u(x)v(y)dA
=\left(\int_a^b u(x)dx\right)
 \left(\int_c^d v(y)dy\right).
```

Untuk $f(x,y,z)=u(x)v(y)w(z)$ pada balok, hasilnya produk tiga integral satu variabel.

Jangan memisahkan hasil produk integran jika daerah bukan produk Kartesius. Daerah segitiga memiliki batas variabel yang menghubungkan $x$ dan $y$, meskipun integran bisa difaktorkan.

### Keperluan hipotesis

Contoh bahwa integral teriterasi yang ada tidak cukup untuk pertukaran urutan pada kasus tak wajar ialah

```math
f(x,y)=\frac{x^2-y^2}{(x^2+y^2)^2}\quad ((x,y)\ne(0,0))
```

pada persegi $[0,1]^2$. Fungsi tak terbatas dekat asal.

Untuk $y\gt 0$, antiturunan terhadap $x$ adalah $-x/(x^2+y^2)$, sehingga integral dari nol ke satu ialah $-1/(1+y^2)$. Integrasi luar (sebagai limit dari $y\gt 0$) memberi $-\pi/4$.

Untuk $x\gt 0$, antiturunan terhadap $y$ adalah $y/(x^2+y^2)$, sehingga integral dari nol ke satu ialah $1/(1+x^2)$. Integrasi luar memberi $\pi/4$.

Kedua hasil tak wajar teriterasi berbeda. Jadi tidak boleh mengatakan bahwa integral ganda biasa selalu dapat dipertukarkan tanpa syarat. Fungsi ini tidak Riemann-integrabel biasa pada persegi karena tidak terbatas. Kita juga tidak menyimpulkan integral berganda tak wajar tunggal dari kedua nilai tersebut.

## CII17.03 — Daerah dengan batas variabel dan urutan integrasi

### Daerah tipe vertikal dan horizontal

Daerah sederhana vertikal (sering disebut tipe I) adalah

```math
D=\{(x,y): a\le x\le b,\quad g_1(x)\le y\le g_2(x)\},
```

dengan batas kontinu $g_1\le g_2$. Maka

```math
\iint_D f(x,y)dA
=\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y)dy\,dx.
```

Daerah sederhana horizontal (tipe II) dapat dinyatakan sebagai $c\le y\le d$ dan $h_1(y)\le x\le h_2(y)$. Rumus teriterasi:

```math
\iint_D f(x,y)dA
=\int_c^d\int_{h_1(y)}^{h_2(y)}f(x,y)dx\,dy.
```

Istilah "tipe" hanya memudahkan pengenalan arah irisan; kedua rumus mengukur objek yang sama bila daerah identik.

### Mengapa rumus berlaku?

Batas berupa grafik kontinu pada selang tertutup berukuran Jordan dua dimensi nol: partisi domain $x$ rapat, setiap grafik pada satu subselang tertutup oleh persegi panjang dengan tinggi osilasi yang semakin kecil, sehingga total luas penutup menuju nol. Sisi vertikal pada ujung juga berukuran nol. Maka daerah tipe I dan II terukur Jordan.

Perluas $f$ dengan nol ke persegi panjang pembungkus seperti pada bagian sebelumnya. Untuk tiap $x$, fungsi dalam variabel $y$ memiliki paling banyak dua titik batas yang mungkin melompat, dan kontinu di antara titik tersebut. Ia Riemann-integrabel pada selang pembungkus.

Bukti Fubini dengan apitan jumlah Darboux tetap bekerja: celah jumlah atas-bawah untuk fungsi perluasan menuju nol karena keterukuran Jordan dan kontinuitas di bagian dalam. Integral dalam menjadi fungsi kontinu terhadap $x$ jika batas-batas $g_1,g_2$ kontinu: bagian vertikal yang beririsan memakai kontinuitas seragam $f$, sedangkan bagian yang berubah panjang memberi galat paling banyak batas $|f|$ kali perubahan panjang selang. Maka integral luar ada, dan apitan menunjukkan nilai yang sama.

Jika batas daerah berganti atau irisan terputus, bagi menjadi sejumlah daerah sederhana dengan interior tidak bertumpang tindih. Tidak perlu memaksa satu rumus batas bawah dan atas menutupi celah.

### Contoh batas variabel

Hitung

```math
\int_0^2\int_x^{2x}xy\,dy\,dx.
```

Variabel $x$ dianggap konstanta ketika integrasi dalam:

```math
\int_x^{2x}xy\,dy=x\left[\frac{y^2}2\right]_x^{2x}
=\frac{3x^3}2.
```

Integral luar $\frac32\int_0^2x^3dx=6$.

R6 hlm. 324–325 memberi contoh batas $4x$ dan $5x$ dengan integran $y^2/x$ pada $1\le x\le3$. Integral dalam ialah $61x^2/3$, dan integral luar $61(3^3-1)/9=1586/9$, bukan $488/9$ seperti hasil substitusi angka pada halaman tersebut. Pemeriksaan nilai batas tetap penting setelah menghitung integral dalam.

### Menukar urutan dengan menggambarkan daerah

Ambil

```math
I=\int_0^2\int_x^{2x}f(x,y)\,dy\,dx.
```

Daerahnya $0\le x\le2$, $x\le y\le2x$. Untuk $y$ tetap, syarat berubah menjadi $y/2\le x\le y$, tetapi $x\le2$ masih harus berlaku. Maka

- pada $0\le y\le2$, batas kanan $x=y$;
- pada $2\le y\le4$, batas kanan $x=2$;
- batas kiri selalu $x=y/2$.

```math
I=\int_0^2\int_{y/2}^{y}f(x,y)\,dx\,dy+
\int_2^4\int_{y/2}^{2}f(x,y)\,dx\,dy.
```

Menukar simbol $dx,dy$ tanpa menggambar ulang daerah tidak sah.

### Kadang satu urutan jauh lebih mudah

Pertimbangkan

```math
I=\int_0^1\int_y^1 e^{x^2}\,dx\,dy.
```

Integral dalam terhadap $x$ tidak memiliki antiturunan elementer yang langsung diketahui. Daerah adalah segitiga $0\le y\le x\le1$. Tukar urutan:

```math
I=\int_0^1\int_0^xe^{x^2}\,dy\,dx
=\int_0^1xe^{x^2}\,dx=\frac{e-1}{2}.
```

Menemukan representasi integral yang berbeda dapat lebih berguna daripada mencari antiturunan yang sulit.

### Integral rangkap tiga pada daerah variabel

Misalkan benda $V$ dapat dinyatakan sebagai dua batas $z=\ell(x,y)$ dan $z=u(x,y)$ di atas proyeksi bidang $D$. Dengan asumsi terukur Jordan dan fungsi kontinu,

```math
\iiint_V f(x,y,z)dV
=\iint_D\int_{\ell(x,y)}^{u(x,y)}f(x,y,z)\,dz\,dA.
```

Jika $D$ tipe I, hasil menjadi

```math
\int_a^b\int_{g_1(x)}^{g_2(x)}
\int_{\ell(x,y)}^{u(x,y)} f(x,y,z)\,dz\,dy\,dx.
```

Batas terdalam dapat bergantung pada dua variabel luar; batas tengah dapat bergantung pada variabel luar; batas terluar harus konstanta. Jika mengganti urutan, temukan proyeksi dan batas baru. Pembuktian melalui perluasan nol pada balok lalu apitan jumlah Darboux tiga dimensi berlaku seperti kasus dua dimensi, dengan asumsi penampang dan integral luar yang digunakan integrabel.

Contoh volume tetrahedron pada oktan pertama $x+y+z\le2$. Proyeksinya segitiga $x+y\le2$, dan $0\le z\le2-x-y$. Maka

```math
V=\int_0^2\int_0^{2-x}\int_0^{2-x-y}1\,dz\,dy\,dx
=\int_0^2\frac{(2-x)^2}{2}dx=\frac43.
```

Pemeriksaan geometri: alas segitiga siku-siku sisi dua luas dua, tinggi dua, volume piramida $2\cdot2/3=4/3$.

Contoh bertingkat: $1\le z\le2$, $z\le y\le2z$, $0\le x\le y/z$.

```math
\int_1^2\int_z^{2z}\int_0^{y/z}xz\,dx\,dy\,dz
=\int_1^2\int_z^{2z}\frac{y^2}{2z}\,dy\,dz
=\frac76\int_1^2 z^2\,dz=\frac{49}{18}.
```

Urutan dari terdalam ke terluar secara eksplisit menentukan variabel mana yang dianggap tetap. Ini keluarga batas bertingkat seperti R6 hlm. 325–326.

## CII17.04 — Determinan Jacobian dan teorema perubahan variabel

### Dari diferensial total menjadi faktor luas

Matriks Jacobian, dinamai dari Carl Gustav Jacob Jacobi, menyusun turunan parsial dari transformasi koordinat.

Untuk transformasi $T(u,v)=(x(u,v),y(u,v))$,

```math
DT=
\begin{pmatrix}
x_u&x_v\\
y_u&y_v
\end{pmatrix}.
```

Matriks tersebut merupakan pendekatan linear bagi perubahan kecil koordinat. Determinan $J=\det DT$ adalah faktor luas bertanda dari pendekatan linear. Untuk menghitung luas biasa gunakan $|J|$, bukan $J$, karena transformasi dapat membalik orientasi.

Jika transformasi linear $T(s)=As$ di dimensi dua atau tiga, luas/volume setiap persegi/box berubah menjadi $|\det A|$ kali ukuran asal. Ini akibat geometri determinan dari Linear Algebra: kolom matriks membentuk sisi jajargenjang atau paralelepiped, dan determinan mengukur volume berorientasi. Translasi tidak mengubah ukuran.

Untuk transformasi umum terdiferensialkan kontinu, dekat suatu titik $s_0$,

```math
T(s_0+h)=T(s_0)+DT(s_0)h+o(\|h\|).
```

Maka secara lokal transformasi menyerupai peta linear. Tetapi ini baru intuisi; untuk membangun teorema integral kita harus mengendalikan galat ukuran dan penghitungan ganda.

### Hipotesis teorema

Versi yang dipakai: $D$ adalah daerah kompak terukur Jordan di $\mathbb R^d$, $d=2$ atau 3. Andaikan $T$ adalah difeomorfisme $C^1$ dari lingkungan terbuka yang memuat $D$ ke citranya. Artinya $T$ bijektif antara kedua lingkungan dan $T,T^{-1}$ memiliki turunan kontinu. Maka $\det DT\ne0$ di sana (aturan rantai).

Jika $f$ kontinu pada $R=T(D)$,

```math
\boxed{\int_R f(x)\,dV_x
=\int_D f(T(s))\,|\det DT(s)|\,dV_s.}
```

Untuk $d=2$, $dV$ dibaca $dA$. Untuk $d=3$, ia volume. Dengan hipotesis di atas citra daerah juga terukur Jordan; alasannya turunan terbatas pada lingkungan kompak membuat transformasi lokal Lipschitz, sehingga citra batas berukuran nol tetap berukuran nol.

Teorema juga berlaku dalam banyak situasi yang melanggar injektivitas atau determinan nonnol pada sejumlah bagian **batas berukuran nol**, melalui pemisahan dan limit. Contoh utama adalah polar, di mana seluruh garis $r=0$ dipetakan ke asal dan dua sisi sudut dapat berimpit. Kita akan menangani ini secara eksplisit.

### Alasan kuantitatif perubahan ukuran

Berikut pembuktian untuk versi kompak yang teratur, menggunakan jumlah Riemann dan fakta volume linear.

Pertama, fakta bantu ukuran: jika $G$ Lipschitz pada suatu himpunan kompak di $\mathbb R^d$ terhadap norma maksimum $\|x\|_\infty=\max_i|x_i|$ dengan konstanta $L$, maka citra setiap himpunan kecil yang berada dalam kubus sisi $\ell$ dapat ditutup dengan kubus sisi paling banyak $L\ell$ (setiap rentang koordinat citra panjangnya $\le L\ell$). Dengan menutup suatu daerah Jordan menggunakan grid kubus dari luar dan mengambil limit, ukuran citra tidak melebihi $L^d$ kali ukuran asal, selama citra juga terukur Jordan. Argumen yang sama menunjukkan citra himpunan berukuran Jordan nol tetap berukuran nol.

Kedua, pilih kubus kecil $Q$ di dalam $D$ dan titik $s_0\in Q$. Tuliskan $A=DT(s_0)$ invertibel. Normalkan transformasi:

```math
G(s)=A^{-1}[T(s)-T(s_0)].
```

Karena $DT$ kontinu seragam pada lingkungan kompak dan $A^{-1}$ dibatasi seragam (determinannya nonnol dan invers matriks kontinu), untuk ukuran kubus cukup kecil kita dapat membuat

```math
\sup_{s\in Q}\|DG(s)-I\|_\infty\le\eta,
\qquad 0\lt \eta\lt 1.
```

Untuk dua titik $s,t$ di dalam kubus, integralkan diferensial sepanjang ruas garis dari $s$ ke $t$, yang berada dalam kubus. Diperoleh

```math
\|G(s)-G(t)-(s-t)\|_\infty\le\eta\|s-t\|_\infty.
```

Akibat ketaksamaan segitiga dan kebalikannya,

```math
(1-\eta)\|s-t\|_\infty
\le\|G(s)-G(t)\|_\infty
\le(1+\eta)\|s-t\|_\infty.
```

Jadi $G$ Lipschitz dengan konstanta $1+\eta$, dan invers pada $G(Q)$ Lipschitz dengan konstanta $1/(1-\eta)$. Tidak perlu ruas garis antartitik citra berada di dalam citra untuk batas invers tersebut; ketaksamaan pasangan titik sudah cukup.

Citra kubus terukur Jordan: batas citra terletak pada citra batas kubus, karena Teorema Fungsi Invers memberi peta terbuka pada bagian interior; citra batas berukuran nol dari sifat Lipschitz. Maka fakta bantu ukuran berlaku dua arah,

```math
(1-\eta)^d\operatorname{vol}(Q)
\le\operatorname{vol}(G(Q))
\le(1+\eta)^d\operatorname{vol}(Q).
```

Transformasi kembali oleh matriks $A$ dan translasi mengalikan ukuran tepat dengan $|\det A|$. Hasilnya

```math
(1-\eta)^d|\det DT(s_0)|\operatorname{vol}(Q)
\le\operatorname{vol}(T(Q))
\le(1+\eta)^d|\det DT(s_0)|\operatorname{vol}(Q).
```

Faktor galat relatif dapat dibuat seragam sekecil yang diinginkan ketika ukuran grid mengecil. Ini lebih dari sekadar menyatakan bahwa potongan melengkung "mirip jajargenjang".

Terakhir, partisi bagian dalam $D$ menggunakan grid kubus. Kubus yang menyentuh batas dapat ditutup dengan total volume sekecil apa pun; citra mereka juga mempunyai volume kecil karena transformasi Lipschitz lokal dengan batas seragam pada lingkungan kompak. Interior citra kubus berbeda tidak tumpang tindih sebab $T$ injektif, dan batas potongan citra berukuran nol.

Untuk setiap kubus, nilai $f(T(s))$ hampir konstan pada grid halus karena kontinuitas seragam. Jadi integral di citra kubus berbeda dari $f(T(s_0))\operatorname{vol}(T(Q))$ dengan galat paling banyak osilasi $f$ dikali volumenya. Gunakan apitan ukuran di atas dan jumlahkan. Semua galat menuju nol: volume total terbatas, faktor determinan terbatas, $\eta\to0$, osilasi fungsi menuju nol. Jumlah yang tersisa adalah jumlah Riemann $f(T(s_0))|\det DT(s_0)|\operatorname{vol}(Q)$. Limit memberi teorema.

Pembuktian menggunakan hipotesis nyata: regularitas $C^1$, nonsingularitas/invers lokal, ukuran Jordan, dan injektivitas untuk mencegah penghitungan ganda. R5b hlm. 265–266 memberi formula area magnification; alasan kuantitatif ini memperjelas mengapa nilai absolut dan semua hipotesis diperlukan.

### Perubahan linear

Ambil $x=2u+v$, $y=u-v$ dengan $(u,v)\in[0,1]\times[0,2]$. Determinan

```math
J=\det\begin{pmatrix}2&1\\1&-1\end{pmatrix}=-3.
```

Citra adalah jajargenjang berluas $3\cdot2=6$. Jika hendak mengintegralkan $x+y$ pada daerah citra, substitusi memberi $x+y=3u$ dan

```math
I=\int_0^1\int_0^2 3u\cdot3\,dv\,du=9.
```

Menggunakan determinan bertanda $-3$ akan memberi $-9$, padahal integran nonnegatif di daerah ini.

Jika transformasi diberikan dalam arah terbalik $(x,y)\mapsto(u,v)$, pastikan memakai determinan yang sesuai. Dari aturan rantai,

```math
D(T^{-1})(T(s))DT(s)=I,\qquad
|\det DT|=\frac1{|\det D(T^{-1})|}.
```

Peta komposisi memenuhi $D(T\circ H)=DT(H(s))DH(s)$, dan determinan total adalah hasil kali determinan kedua tahap. Ini memungkinkan perubahan bertingkat, misalnya elips menjadi disk, kemudian disk menjadi koordinat polar.

### Nonsingular lokal bukan injektif global

Peta $T(u,v)=(e^u\cos v,e^u\sin v)$ memiliki determinan $e^{2u}\gt 0$ di seluruh bidang. Teorema Fungsi Invers menjamin invers lokal di setiap titik. Namun $v$ dan $v+2\pi$ memberikan titik sama. Jadi peta tidak injektif global.

Jika domain $v$ mencakup dua putaran penuh, integral dengan $|\det DT|$ menghitung citra dua kali. Harus memilih domain injektif (atau memecah dan menghitung dengan multiplikitas yang memang diinginkan).

Sebaliknya, $T(u,v)=(u^3,v)$ bijektif real global, tetapi determinan nol pada $u=0$. Invers tidak terdiferensialkan di sana. Teorema versi difeomorfisme tidak langsung berlaku di seluruh domain, tetapi pada bagian $u\ne0$ dapat diterapkan, lalu mengambil limit di sekitar garis nol jika fungsi dan daerah memenuhi syarat. Ini menunjukkan hipotesis adalah kondisi yang cukup, bukan klaim bahwa setiap pelanggaran otomatis membatalkan hasil.

## CII17.05 — Polar dalam integral ganda

### Transformasi dan Jacobian

Koordinat polar memakai radius fisik $r\ge0$ dan sudut $\theta$ dalam radian.

```math
x=r\cos\theta,\qquad y=r\sin\theta,
\qquad
D T=\begin{pmatrix}
\cos\theta&-r\sin\theta\\
\sin\theta&r\cos\theta
\end{pmatrix}.
```

Determinan $r(\cos^2\theta+\sin^2\theta)=r$, sehingga pada $r\gt 0$

```math
dA=r\,dr\,d\theta.
```

Faktor $r$ tidak berasal dari diferensiasi $x$ atau $y$ secara terpisah, melainkan perubahan luas dari dua koordinat sekaligus. Di radius positif, peta injektif pada rentang sudut terbuka yang tidak lebih panjang dari $2\pi$ dengan satu seam dipilih. Di $r=0$, determinan nol dan semua sudut bertemu; jika memakai kedua batas sudut satu putaran penuh, kedua sinar batas berimpit.

Untuk integral daerah terbatas dan fungsi kontinu, kita dapat memotong radius $r\ge\varepsilon\gt 0$ dan sudut menghindari seam, menerapkan teorema pada bagian difeomorfik, lalu melepas pemotongan. Cakram kecil berluas $\pi\varepsilon^2$ dan sektor seam berluas yang menuju nol memberi galat yang terkendali oleh batas fungsi. Pada domain parameter, integran $f(T(r,\theta))r$ juga terbatas dan daerah pemotongan mempunyai ukuran menuju nol. Maka rumus berlaku pada batas-batas tersebut dengan limit yang sah.

Untuk daerah radial sederhana $D=\{(r,\theta):\alpha\le\theta\le\beta,\ r_1(\theta)\le r\le r_2(\theta)\}$, ambil $0\le r_1\le r_2$ dan sinar interior tidak berulang. Maka

```math
\iint_{T(D)} f(x,y)\,dA
=\int_\alpha^\beta\int_{r_1(\theta)}^{r_2(\theta)}
f(r\cos\theta,r\sin\theta)\,r\,dr\,d\theta.
```

Jika daerah mencakup beberapa selang radius terpisah pada satu sinar, pecah sesuai irisan radial yang benar.

### Contoh area dan fungsi radial

Luas disk radius $R$:

```math
\iint_D1\,dA=\int_0^{2\pi}\int_0^R r\,dr\,d\theta=\pi R^2.
```

Tanpa faktor $r$, hasil yang salah adalah $2\pi R$ (bahkan satuannya salah). Ini juga mengonfirmasi formula luas polar yang dipelajari sebelumnya.

Untuk fungsi $f(x,y)=x^2+y^2$ pada disk radius dua, transformasi memberi $f=r^2$. Maka

```math
I=\int_0^{2\pi}\int_0^2 r^3\,dr\,d\theta=8\pi.
```

Pada cincin $1\le x^2+y^2\le9$, integral fungsi $e^{-(x^2+y^2)}$ menjadi

```math
\int_0^{2\pi}\int_1^3e^{-r^2}r\,dr\,d\theta
=\pi(e^{-1}-e^{-9}).
```

### Lingkaran bergeser dari asal

Daerah disk $x^2+y^2\le2x$ dapat ditulis $r^2\le2r\cos\theta$. Untuk $r\gt 0$, bagi dengan $r$: $r\le2\cos\theta$. Agar batas atas nonnegatif, gunakan $-\pi/2\le\theta\le\pi/2$.

Contoh integral $f=x$ di daerah itu:

```math
\iint_D x\,dA
=\int_{-\pi/2}^{\pi/2}\int_0^{2\cos\theta}
r^2\cos\theta\,dr\,d\theta
=\frac83\int_{-\pi/2}^{\pi/2}\cos^4\theta\,d\theta
=\pi.
```

Pemeriksaan: disk berpusat $(1,0)$ radius satu. Dengan simetri relatif terhadap pusat, rata-rata koordinat $x$ adalah satu; luasnya $\pi$, jadi integral $x$ ialah $\pi$.

### Elips kemudian polar

Untuk elips $x^2/a^2+y^2/b^2\le1$, $a,b\gt 0$, ganti koordinat $x=au,y=bv$. Peta membawa disk satuan pada bidang $uv$ ke elips. Determinan $ab$. Setelah itu gunakan $u=r\cos\theta,v=r\sin\theta$.

Contoh

```math
\iint_D\left(1-\frac{x^2}{a^2}-\frac{y^2}{b^2}\right)dA
=ab\int_0^{2\pi}\int_0^1 (1-r^2)r\,dr\,d\theta
=\frac{\pi ab}{2}.
```

R5b hlm. 266 menggunakan keluarga elips ke disk yang sama; arah pemetaan dari disk ke elips harus selaras dengan Jacobian yang digunakan. Jika kita memakai invers $u=x/a,v=y/b$, determinan invers ialah $1/(ab)$, maka elemen luas asal masih $ab\,du\,dv$.

### Jangan hitung dua putaran

Disk radius satu dapat dituliskan $0\le r\le1$, $0\le\theta\lt 2\pi$. Jika kita memilih $0\le\theta\le4\pi$, seluruh disk terpetakan dua kali dan integral menjadi $2\pi$ meskipun luas disk $\pi$.

Jika radius bertanda negatif diizinkan, koordinat fisiknya $|r|$ di sudut $\theta+\pi$. Rumus Jacobian absolute menjadi $|r|$. Namun mengizinkan radius positif dan negatif dalam domain yang sama tanpa membatasi sudut dapat mengulang setiap titik. Untuk menghindari masalah, pada integral biasa di bab ini selalu gunakan radius nonnegatif dan satu pelacakan sinar yang tepat.

**Catatan sumber:** R5b §7.2 hlm. 267 juga memuat koordinat bola dengan Jacobian $\rho^2\sin\varphi$; itu akan dibuktikan dan dipakai pada bagian koordinat tiga dimensi berikutnya. Tidak diasumsikan selesai hanya karena sudah menuliskan teorema perubahan variabel dimensi tiga.

## Latihan bertahap

Sebelum menghitung, sebutkan daerah dan variabel yang terintegrasi. Untuk perubahan koordinat, tentukan arah peta, batas domain baru, determinan dan apakah citra dihitung tepat satu kali.

### A. Definisi dan Fubini (1–10)

1. Bagi $[0,2]\times[0,3]$ menjadi dua potongan sama lebar pada setiap sumbu. Berapa luas tiap sel?
2. Pakai grid soal 1 dan sampel pojok kiri bawah pada $f(x,y)=x+y$. Hitung jumlah Riemann.
3. Untuk $f=4$ pada persegi panjang dengan luas enam, berapa nilai integral ganda?
4. Jelaskan mengapa kontinuitas seragam pada persegi panjang kompak menjamin celah jumlah atas-bawah menuju nol.
5. Jika $f$ mempunyai satuan kg/m², apa satuan $\iint_D f\,dA$?
6. Hitung $\int_0^1\int_0^2 (x+3y)\,dy\,dx$.
7. Hitung soal 6 dengan urutan sebaliknya.
8. Hitung $\iint_{[0,1]\times[0,2]}x^2y^3dA$ memakai pemisahan produk.
9. Hitung $\iiint_{[0,1]\times[0,2]\times[0,3]}xyz\,dV$.
10. Mengapa keberadaan dua integral bertingkat saja tidak menjamin keduanya dapat ditukar untuk fungsi tak terbatas? Gunakan ide contoh singular dari bab ini.

### B. Batas variabel (11–24)

11. Cari luas segitiga $0\le x\le3$, $0\le y\le x$ memakai integral ganda.
12. Tulis ulang daerah soal 11 dengan $x$ sebagai variabel terdalam dan hitung luas.
13. Hitung $\int_0^2\int_0^x y\,dy\,dx$.
14. Cari daerah integral $\int_0^1\int_{x^2}^x f(x,y)\,dy\,dx$; tukar urutan.
15. Hitung integral soal 14 bila $f=1$ melalui kedua urutan.
16. Tukar urutan $\int_0^2\int_x^{x+1}f(x,y)\,dy\,dx$ dengan memecah selang $y$.
17. Hitung integral soal 16 untuk $f=y$ dengan urutan awal.
18. Hitung $\int_0^2\int_y^2 \cos(x^2)\,dx\,dy$ melalui urutan yang lebih mudah.
19. Temukan batas integrasi terhadap $x$ terdalam untuk disk $x^2+y^2\le4$.
20. Daerah $0\le x\le1$ mempunyai irisan $y\in[0,x]$ dan $y\in[2,3]$. Hitung integral satu pada union.
21. Tentukan volume daerah oktan pertama $x+y+z\le3$ dengan triple integral.
22. Hitung $\int_0^1\int_0^x\int_0^y 2z\,dz\,dy\,dx$.
23. Tuliskan integral $f$ pada benda $x^2+y^2\le1$, $0\le z\le1-x^2-y^2$ (Kartesius, $dz$ terdalam).
24. Pada balok $[0,1]^3$, hitung integral $xy+yz+zx$.

### C. Jacobian dan perubahan variabel (25–38)

25. Tentukan matriks Jacobian dan determinannya untuk $T(u,v)=(3u+v,u-2v)$.
26. Peta soal 25 membawa persegi satuan ke suatu daerah. Berapa luas citranya?
27. Untuk $x=2u$, $y=3v$, $0\le u,v\le1$, hitung $\iint_D(x+y)dA$.
28. Peta $x=u+v,y=u-v$ membawa $0\le u\le2$, $0\le v\le1$ ke jajargenjang. Hitung luas dan integral $x$ pada citra.
29. Daerah $0\le x+y\le2$, $1\le x-y\le3$. Pilih $u=x+y,v=x-y$, cari invers dan luas daerah.
30. Hitung $\iint_D(x-y)dA$ pada daerah soal 29.
31. Untuk $T(u,v)=(e^u\cos v,e^u\sin v)$, hitung determinan Jacobian.
32. Mengapa hasil soal 31 tidak menjamin injektivitas pada seluruh $\mathbb R^2$?
33. Berikan peta bijektif pada real bidang dengan determinan nol pada suatu titik atau garis; apakah IFT berlaku di sana?
34. Jika Jacobian transformasi $(x,y)\to(u,v)$ bernilai $-5$, berapa faktor luas $dx\,dy$ terhadap $du\,dv$ (pada domain invers yang sah)?
35. Komposisi transformasi linear memiliki determinan $-2$ dan $3$. Tentukan determinan dan faktor luas keseluruhan.
36. Tentukan determinan peta tiga dimensi $(u,v,w)\mapsto(2u,3v,-4w)$ dan volume citra kubus satuan.
37. Dalam pembuktian perubahan variabel, jika peta normalisasi $G$ memenuhi $1-\eta\le$ rasio jarak maksimum $\le1+\eta$, bagaimana memperoleh batas atas dan bawah volume $G(Q)$ bagi kubus $Q$?
38. Jika permukaan parametrik mempunyai turunan matriks $3\times2$ berperingkat dua, bolehkah kita menyebut determinannya sebagai Jacobian untuk volume perubahan koordinat $3\to3$? Jelaskan.

### D. Koordinat polar (39–50)

39. Hitung Jacobian polar dengan urutan variabel $(r,\theta)$.
40. Apa determinan jika urutan berubah menjadi $(\theta,r)$? Apa faktor luas?
41. Cari luas sektor $0\le r\le3$, $0\le\theta\le\pi/3$ lewat integral ganda.
42. Cari luas cincin $2\le r\le4$, satu putaran.
43. Hitung integral $x^2+y^2$ pada disk satuan.
44. Hitung integral $1/(1+x^2+y^2)$ pada disk radius dua.
45. Hitung $\int\!\!\int_D e^{-(x^2+y^2)}dA$ pada sektor $0\le r\le1$, $0\le\theta\le\pi/2$.
46. Tentukan batas polar daerah $x^2+y^2\le4y$; hitung luasnya.
47. Hitung integral $y$ pada daerah soal 46 menggunakan polar.
48. Hitung luas elips $x^2/9+y^2/4\le1$ melalui transformasi ke disk.
49. Hitung $\iint_D\sqrt{1-x^2/9-y^2/4}\,dA$ pada elips soal 48.
50. Jika ingin menghitung luas disk radius dua dengan sudut $0\le\theta\le6\pi$, berapa hasil integral jika langsung memakai Jacobian $r$? Apakah hasil tersebut luas disk?

## Solusi latihan

1. Lebar potongan $x=1$ dan $y=3/2$. Tiap sel luas $3/2$, empat sel total enam.
2. Sampel pojok kiri bawah $(0,0),(1,0),(0,3/2),(1,3/2)$. Nilai fungsi $0,1,3/2,5/2$, jumlah lima. Kali luas sel $3/2$, hasil $15/2$.
3. $4\cdot6=24$.
4. Kontinuitas seragam memberi osilasi $f$ pada sel kecil kurang dari $\varepsilon$. Celah jumlah atas-bawah adalah jumlah osilasi tiap sel kali luasnya, sehingga $\le\varepsilon$ kali luas persegi panjang. Karena $\varepsilon$ dapat dipilih sembarang kecil, celah menuju nol.
5. kg, karena kg/m² dikali m².
6. Integral dalam $[xy+3y^2/2]_0^2=2x+6$. Luar $\int_0^1(2x+6)dx=7$.
7. $\int_0^2\int_0^1(x+3y)\,dx\,dy=\int_0^2(1/2+3y)dy=7$.
8. $\int_0^1x^2dx\cdot\int_0^2y^3dy=(1/3)(4)=4/3$.
9. Produk $(1/2)(2)(9/2)=9/2$.
10. Pada $f=(x^2-y^2)/(x^2+y^2)^2$ di persegi satuan, perhitungan teriterasi di ekor tanpa titik asal memberi nilai $-\pi/4$ dan $\pi/4$ untuk dua urutan. Fungsi tak terbatas dekat asal, jadi hipotesis Fubini kontinu/Riemann biasa gagal. Integral yang dimaksud tak wajar dan tidak boleh ditukar otomatis.
11. $\int_0^3\int_0^x 1\,dy\,dx=\int_0^3x\,dx=9/2$.
12. Daerah $0\le y\le3$, $y\le x\le3$. Luas $\int_0^3(3-y)dy=9/2$.
13. Integral dalam $x^2/2$; luar $\int_0^2x^2/2\,dx=4/3$.
14. Daerah di antara parabola dan garis pada $0\le x\le1$. Karena $x^2\le y\le x$, untuk $0\le y\le1$, $y\le x\le\sqrt y$. Jadi $\int_0^1\int_y^{\sqrt y}f(x,y)dxdy$.
15. Urutan awal $\int_0^1(x-x^2)dx=1/6$. Urutan kedua $\int_0^1(\sqrt y-y)dy=2/3-1/2=1/6$.
16. Syarat $0\le x\le2$, $x\le y\le x+1$ menjadi $\max(0,y-1)\le x\le\min(y,2)$. Untuk $0\le y\le1$, $0\le x\le y$. Untuk $1\le y\le2$, $y-1\le x\le y$. Untuk $2\le y\le3$, $y-1\le x\le2$. Jumlah tiga integral teriterasi sesuai rentang itu.
17. Dalam $[(x+1)^2-x^2]/2=x+1/2$. Luar $\int_0^2(x+1/2)dx=3$.
18. Daerah $0\le y\le x\le2$. Tukar: $\int_0^2\int_0^x\cos(x^2)dy\,dx=\int_0^2x\cos(x^2)dx=\sin4/2$.
19. $-2\le y\le2$, $-\sqrt{4-y^2}\le x\le\sqrt{4-y^2}$.
20. Panjang irisan $x+1$; luas $\int_0^1 (x+1)dx=3/2$.
21. $0\le x\le3$, $0\le y\le3-x$, $0\le z\le3-x-y$. Integrasi berurutan memberi $\int_0^3(3-x)^2/2\,dx=9/2$.
22. Integrasi $z$ memberi $y^2$. Integrasi $y$ memberi $x^3/3$. Integrasi $x$ memberi $1/12$.
23. $\int_{-1}^1\int_{-\sqrt{1-x^2}}^{\sqrt{1-x^2}}\int_0^{1-x^2-y^2} f(x,y,z)\,dz\,dy\,dx$.
24. Tiap suku, misalnya $xy$, memberi $(1/2)(1/2)(1)=1/4$ lewat pemisahan produk. Jumlah $3/4$.
25. $DT=\begin{pmatrix}3&1\\1&-2\end{pmatrix}$, determinan $-7$.
26. Faktor luas tujuh, luas persegi satuan satu, hasil tujuh.
27. Jacobian enam, integran $2u+3v$. Integral $6\int_0^1\int_0^1(2u+3v)\,dv\,du=15$.
28. Determinan $-2$, luas citra $2\cdot2=4$. Integral $2\int_0^2\int_0^1(u+v)\,dv\,du=6$.
29. $x=(u+v)/2,y=(u-v)/2$. Determinan invers $-1/2$, domain baru $[0,2]\times[1,3]$ luas empat. Total luas dua.
30. Integran $v$; $I=\frac12\int_0^2\int_1^3v\,dv\,du=4$.
31. $DT=e^u\begin{pmatrix}\cos v&-\sin v\\\sin v&\cos v\end{pmatrix}$. Determinan $e^{2u}$.
32. Label $v$ dan $v+2\pi$ memberi citra sama. Determinan nonnol menjamin invers lokal, bukan global.
33. $T(u,v)=(u^3,v)$, bijektif karena kubik monotonic. Determinan $3u^2$, nol pada $u=0$. Asumsi IFT gagal di sana; invers akar kubik tidak terdiferensialkan pada koordinat pertama nol.
34. Determinan invers adalah kebalikan determinan peta maju, yaitu $-1/5$, sehingga faktor luas positif $1/5$.
35. Determinan total $(-2)3=-6$; faktor luas $6$. Orientasi dibalik.
36. Determinan $2\cdot3\cdot(-4)=-24$. Volume citra $24$.
37. Peta $G$ Lipschitz dengan konstanta $1+\eta$, sehingga dengan penutupan grid, ukurannya paling besar $(1+\eta)^d\operatorname{vol}(Q)$. Invers pada citra Lipschitz dengan konstanta $1/(1-\eta)$, sehingga $\operatorname{vol}(Q)\le(1-\eta)^{-d}\operatorname{vol}(G(Q))$. Gabungkan.
38. Tidak. Matriks rectangular tidak mempunyai determinan biasa. Luas permukaan dimensi dua di ruang tiga berkaitan dengan Gram $\sqrt{\det(J^\mathsf TJ)}$ atau hasil kali silang, bukan volume perubahan koordinat dimensi tiga. Jika sebuah minor dua-kali-dua nonnol, dua koordinat keluaran dapat menjadi koordinat lokal permukaan lewat IFT; ini pernyataan berbeda.
39. Matriks kolom $(\cos\theta,\sin\theta)$ dan $(-r\sin\theta,r\cos\theta)$. Determinan $r(\cos^2\theta+\sin^2\theta)=r$.
40. Penukaran kolom membalik tanda, determinan $-r$. Faktor luas tetap $|-r|=r$ untuk radius nonnegatif.
41. $\int_0^{\pi/3}\int_0^3r\,dr\,d\theta=(9/2)(\pi/3)=3\pi/2$.
42. $\int_0^{2\pi}\int_2^4r\,dr\,d\theta=2\pi(16-4)/2=12\pi$.
43. $\int_0^{2\pi}\int_0^1 r^3drd\theta=\pi/2$.
44. $\int_0^{2\pi}\int_0^2 r/(1+r^2)drd\theta=\pi\ln5$.
45. $\int_0^{\pi/2}\int_0^1e^{-r^2}r\,dr\,d\theta=\pi(1-e^{-1})/4$.
46. $r^2\le4r\sin\theta$ memberi $0\le r\le4\sin\theta$ untuk $0\le\theta\le\pi$. Luas $\frac12\int_0^\pi16\sin^2\theta d\theta=4\pi$. Disk berpusat $(0,2)$ radius dua.
47. Integran $y=r\sin\theta$, faktor Jacobian $r$. Integral $\frac{64}3\int_0^\pi\sin^4\theta\,d\theta=(64/3)(3\pi/8)=8\pi$. Sesuai luas $4\pi$ kali rata-rata koordinat $y=2$ dari simetri.
48. Peta $x=3u,y=2v$, determinan enam. Disk satuan luas $\pi$, elips luas $6\pi$.
49. Setelah transformasi elips ke disk lalu polar: $6\int_0^{2\pi}\int_0^1\sqrt{1-r^2}\,r\,dr\,d\theta=6(2\pi)(1/3)=4\pi$.
50. $\int_0^{6\pi}\int_0^2r\,dr\,d\theta=12\pi$. Disk sebenarnya luas $4\pi$, dan tiga putaran menyebabkan perhitungan tiga kali.

## Evaluasi mandiri

1. Definisikan integral ganda Riemann untuk fungsi kontinu pada persegi panjang. Buktikan Fubini melalui jumlah Darboux.
2. Hitung $\iint_D (x+2y)\,dA$ pada $D=\{(x,y):0\le x\le1,x^2\le y\le x\}$ melalui dua urutan.
3. Tukar urutan $\int_0^2\int_y^2\sin(x^2)\,dx\,dy$ sehingga dapat dihitung dan tentukan nilainya.
4. Hitung volume tetrahedron $x,y,z\ge0$, $2x+y+z\le4$ melalui integral rangkap tiga.
5. Temukan Jacobian dan luas citra dari $T(u,v)=(2u-v,u+2v)$ dengan $0\le u\le1,0\le v\le3$, lalu hitung integral $x+y$ pada citra.
6. Jelaskan pembuktian arah luas lokal Jacobian dengan normalisasi $G=A^{-1}(T-T(s_0))$, batas bi-Lipschitz, dan pengambilan limit jumlah Riemann. Sebutkan alasan injektivitas penting.
7. Hitung integral $\iint_D(x^2+y^2)dA$ pada cincin $1\le x^2+y^2\le4$ dalam polar.
8. Hitung $\iint_D1\,dA$ dan $\iint_D(x^2/4+y^2/9)dA$ pada elips $x^2/4+y^2/9\le1$.
9. Tentukan batas polar daerah di kuadran pertama dengan $1\le x^2+y^2\le4$ dan $y\le x$, lalu hitung $\iint_D xy\,dA$.
10. Buktikan bahwa determinan nonnol tidak cukup untuk memakai teorema perubahan variabel secara global dengan menggunakan peta $(r,\theta)\mapsto(r\cos\theta,r\sin\theta)$ pada $1\le r\le2$, $0\le\theta\le4\pi$. Berikan perbaikan domain dan bandingkan luas.

## Solusi evaluasi

1. Partisi persegi panjang menjadi sel-sel kecil dengan $\Delta A_{ij}=\Delta x_i\Delta y_j$, ambil jumlah sampel $\sum f(\xi_{ij},\eta_{ij})\Delta A_{ij}$. Kontinuitas seragam pada kompak membuat selisih jumlah atas-bawah tidak lebih dari osilasi maksimum kali luas kotak, menuju nol; limit memberi integral. Untuk Fubini, jika $m_{ij},M_{ij}$ ekstrem pada sel, maka bagi $x$ dalam potongan $i$, integral $y$ pada potongan $j$ berada di antara $m_{ij}\Delta y_j$ dan $M_{ij}\Delta y_j$. Jumlah atas $j$ lalu integrasikan dalam $x$ dan jumlah atas $i$, menghasilkan apitan jumlah Darboux ganda. Kontinuitas integral dalam terhadap $x$ berasal dari kontinuitas seragam $f$. Mesh menuju nol memaksa integral teriterasi sama dengan integral ganda. Tukar peran $x,y$ untuk urutan lain.
2. Urutan $dy\,dx$:

```math
\int_0^1\left[xy+y^2\right]_{y=x^2}^{y=x}dx
=\int_0^1(2x^2-x^3-x^4)\,dx
=\frac{13}{60}.
```

   Urutan $dx\,dy$ memakai $0\le y\le1$, $y\le x\le\sqrt y$:

```math
\int_0^1\left[\frac{x^2}{2}+2xy\right]_{x=y}^{x=\sqrt y}dy
=\int_0^1\left(\frac y2+2y^{3/2}-\frac52y^2\right)dy
=\frac{13}{60}.
```

3. Daerah $0\le y\le x\le2$. Tukar menjadi $\int_0^2\int_0^x\sin(x^2)\,dy\,dx=\int_0^2x\sin(x^2)dx=(1-\cos4)/2$.
4. Proyeksi $0\le x\le2$, $0\le y\le4-2x$, dan $0\le z\le4-2x-y$. Setelah mengintegralkan $z$ dan $y$, tersisa $\int_0^2(4-2x)^2/2\,dx$. Substitusi $w=4-2x$ memberi $\frac14\int_0^4w^2dw=16/3$. Pemeriksaan geometri: intersep sumbu 2,4,4, volume tetrahedron $2\cdot4\cdot4/6=16/3$.
5. $DT=\begin{pmatrix}2&-1\\1&2\end{pmatrix}$, determinan lima. Luas domain tiga sehingga luas citra 15. Integran $x+y=3u+v$; integral $5\int_0^1\int_0^3(3u+v)\,dv\,du$. Integral dalam $9u+9/2$, integral luar $9$, hasil 45.
6. Pada kubus kecil $Q$, $A=DT(s_0)$ invertibel. Diferensial $DG=A^{-1}DT$ mendekati $I$ seragam; integrasi di ruas garis antara dua titik dalam kubus memberi batas $(1-\eta)\|s-t\|_\infty\le\|G(s)-G(t)\|_\infty\le(1+\eta)\|s-t\|_\infty$. Penutupan grid memberi batas volume atas untuk $G$, dan penerapan kepada invers memberi batas bawah; jadi ukuran citra dalam faktor $(1\pm\eta)^d$ dari ukuran $Q$. Transformasi linear $A$ mengalikan ukuran dengan $|\det A|$. Dengan $\eta$ kecil seragam, kontinuitas fungsi dan determinant, serta total volume batas yang kecil, jumlah galat menuju nol. Injektivitas memastikan citra sel interior tidak tumpang tindih, sehingga penjumlahan tidak menghitung satu bagian dua kali. Hasilnya rumus integral dengan determinan absolut.
7. Radius $1\le r\le2$, sudut penuh. Integral $\int_0^{2\pi}\int_1^2r^3drd\theta=2\pi(16-1)/4=15\pi/2$.
8. Ganti $x=2u,y=3v$, Jacobian enam, lalu polar pada disk satuan. Integral satu $6\int_0^{2\pi}\int_0^1r\,drd\theta=6\pi$. Integral kedua mempunyai integran $u^2+v^2=r^2$, jadi $6\int_0^{2\pi}\int_0^1 r^3drd\theta=3\pi$.
9. Kuadran pertama dan $y\le x$ berarti $0\le\theta\le\pi/4$. Radius $1\le r\le2$. Integral

```math
\int_0^{\pi/4}\int_1^2 r^3\cos\theta\sin\theta\,dr\,d\theta
=\frac{15}{4}\cdot\frac14=\frac{15}{16}.
```

10. Pada $1\le r\le2$, determinan polar $r\gt 0$, tetapi terdapat dua nilai sudut berbeda untuk setiap titik interior karena rentang sudut dua putaran. Integral satu dengan faktor Jacobian pada domain yang diberikan memberi $\int_0^{4\pi}\int_1^2r\,drd\theta=6\pi$. Cincin sebenarnya berluas $\pi(4-1)=3\pi$. Gunakan rentang $0\le\theta\lt 2\pi$ (atau potong seam dan ambil limit), sehingga setiap titik interior tercakup tepat satu kali dan luas menjadi $3\pi$.

## Ringkasan dan audit belajar

Integral berganda berasal dari limit jumlah Riemann atas potongan luas dan volume. Kontinuitas seragam memberi konvergensi pada kotak. Daerah Jordan yang mempunyai batas berukuran nol dapat diintegralkan melalui perluasan fungsi dengan nol. Fubini untuk fungsi kontinu pada kotak dibuktikan lewat apitan Darboux; pada daerah sederhana, batas variabel mengikuti definisi irisan. Contoh singular menunjukkan kegagalan menukar integral tak wajar tanpa hipotesis.

Determinan Jacobian mengukur perubahan ukuran lokal; nilai absolut menjaga area/volume tetap nonnegatif. Pembuktian perubahan variabel membutuhkan regularitas, kontrol galat lokal seragam, dan injektivitas agar citra sel tidak dihitung ganda. Polar memakai faktor $r$ dan harus menangani seam, asal serta rentang sudut secara benar.

**Batas cakupan sumber:** R5b §7.2 juga memuat koordinat bola, volume ellipsoid tiga dimensi, serta representasi lokal permukaan menggunakan minor Jacobian. Prinsip lokal dan aturan invers/komposisi digunakan di sini, sedangkan koordinat bola/silinder dan aplikasi integral ruang diteruskan setelahnya. R6 hlm. 325 dikoreksi pada evaluasi angka contoh batas variabel; langkah integrasi rangkap tiga bertingkat hlm. 325–326 telah dicakup melalui contoh baru. Tidak ada klaim tentang pertukaran integral tak wajar umum yang tidak memenuhi hipotesis Fubini yang dibuktikan di bagian ini.
