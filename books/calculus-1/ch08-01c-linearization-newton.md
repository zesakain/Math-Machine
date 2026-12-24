# Bab 8.1 C — Linearisasi, kendali galat, Newton dan model yang dapat diuji

Pada bagian sebelumnya kita mempelajari cara menyelesaikan persoalan optimisasi dan perubahan yang terkait. Sekarang orientasinya sedikit berubah. Kita ingin mengetahui bukan hanya **berapa** nilai perkiraan, tetapi juga **mengapa** perkiraan itu dapat dipercaya, dan **sejauh mana**.

Contoh: cepat menghitung akar kuadrat dekat bilangan kuadrat sempurna berguna. Tetapi bila hasil mendekati ambang keputusan, angka perkiraan tanpa batas galat belum cukup.

## 8.1 C.1 — Linearisasi dan diferensial

Kata *linear* berasal dari Latin *linea*, garis. Linearisasi adalah menggunakan sebuah fungsi afin untuk mendekati fungsi asli di sekitar titik acuan $a$. Turunan memberi fungsi pendekatan

```math
L(x)=f(a)+f'(a)(x-a).
```

Bila $f$ diferensiabel di $a$, definisi turunan menyatakan

```math
f(a+h)=f(a)+f'(a)h+r(h),
\quad\text{dengan}\quad
\lim_{h\to0}\frac{r(h)}{h}=0.
```

Di sini $r(h)$ adalah **residu** atau sisa (Latin *residuum*, yang tertinggal). Sisa dibagi $h$ mengecil menuju nol. Notasi $r(h)=o(h)$ berarti klaim limit ini, bukan sekadar bahwa $r(h)$ kecil.

Dalam notasi diferensial, untuk kenaikan masukan $dx=h$ kita menuliskan $dy=f'(a)dx$. Perubahan aktual adalah $\Delta y=f(a+h)-f(a)$, yang tidak selalu sama dengan $dy$.

**Contoh akar kuadrat.** Kita akan memperkirakan $\sqrt{102}$. Ambil $f(x)=\sqrt x$, $a=100$, $h=2$. Kita tahu $f(100)=10$ dan $f'(100)=1/20$. Maka

```math
\sqrt{102}\approx10+\frac2{20}=10{,}1.
```

Pythagoras tidak diperlukan di sini; kita memakai kemiringan grafik akar kuadrat dekat $100$.

Apakah angka tepat lebih besar atau lebih kecil? Karena $10{,}1^2=102{,}01\gt 102$, diperoleh $\sqrt{102}\lt 10{,}1$. Kita boleh memperhalus informasi ini dengan teorema nilai rata-rata.

## 8.1 C.2 — Batas perubahan dan galat linear

Jika $f$ kontinu pada $[a,b]$ dan diferensiabel dalam $(a,b)$, teorema nilai rata-rata memberi $f(b)-f(a)=f'(c)(b-a)$ untuk suatu $c$ di antara $a,b$.

Jika $|f'|\le M$ pada interval interior, diperoleh

```math
|f(b)-f(a)|\le M|b-a|.
```

Ini mengendalikan perubahan fungsi berdasarkan batas kepekaannya. Dalam bahasa model, ketidakpastian masukan sebesar $\varepsilon_x$ mengakibatkan ketidakpastian keluaran paling besar $M\varepsilon_x$, selama seluruh interval antara dua masukan memenuhi batas turunan itu.

### Membatasi sisa linear

Andaikan $f$ dua kali diferensiabel pada interval yang memuat $a$ dan $a+h$, serta $|f''(x)|\le K$ pada interior interval itu.

Pertama, sebuah bukti yang singkat. Terapkan MVT pada $F(x)=f(x)-f(a)-f'(a)(x-a)$. Karena $F(a)=0$,

```math
F(a+h)=[f'(c)-f'(a)]h
```

untuk $c$ di antara $a,a+h$. Terapkan MVT lagi pada $f'$:

```math
|f'(c)-f'(a)|\le K|c-a|\le K|h|.
```

Jadi $|r(h)|\le Kh^2$. Ini sudah memberi jaminan kuadratik.

Kita dapat memperoleh konstanta yang lebih baik dengan pembuktian dua kali Rolle. Bila $h\ne0$, tetapkan

```math
A=\frac{f(a+h)-f(a)-f'(a)h}{h^2}
```

dan definisikan

```math
G(x)=f(x)-f(a)-f'(a)(x-a)-A(x-a)^2.
```

Karena $G(a)=G(a+h)=0$, Teorema Rolle memberi titik $c$ di antara keduanya dengan $G'(c)=0$. Selain itu, dari definisi $G'(a)=0$. Terapkan Rolle kembali pada $G'$ di antara $a,c$. Ada $\xi$ di dalam interval awal dengan

```math
G''(\xi)=f''(\xi)-2A=0.
```

Karena $A=f''(\xi)/2$, kita memperoleh

```math
\boxed{f(a+h)=f(a)+f'(a)h+\tfrac12 f''(\xi)h^2}
```

dan akibatnya

```math
\boxed{|r(h)|\le\frac K2 h^2}.
```

Untuk $h=0$, ketaksamaan jelas benar. Bukti ini merupakan kasus orde kedua dari sisa yang kelak kita perluas dalam Calculus II. Tidak ada deret Taylor tak hingga yang diasumsikan.

### Contoh batas yang dapat dipercaya

Untuk $\sqrt{102}$, $f''(x)=-1/(4x^{3/2})$. Pada $[100,102]$, nilai mutlaknya paling banyak $1/4000$. Maka

```math
|\sqrt{102}-10{,}1|
\le\frac1{2\cdot4000}\cdot 2^2
=\frac1{2000}=0{,}0005.
```

Kita juga tahu galat bertanda negatif. Jadi

```math
10{,}0995\le\sqrt{102}\le10{,}1.
```

Sekarang angka perkiraan disertai interval yang dijamin benar oleh pembuktian.

### Contoh batas pengukuran

Diketahui jari-jari lingkaran $r$ berada di antara $10$ dan $10{,}1$ cm. Luas $A(r)=\pi r^2$. Karena $A'(r)=2\pi r$, batas turunan pada interval itu $20{,}2\pi$. Perubahan luas maksimum yang dijamin oleh MVT:

```math
|A(10{,}1)-A(10)|\le20{,}2\pi\cdot0{,}1=2{,}02\pi.
```

Perubahan linear di $10$ ialah $2\pi$. Sisa eksak kuadrat $\pi(0{,}1)^2=0{,}01\pi$, sehingga perubahan sebenarnya $2{,}01\pi$. MVT batasnya sedikit longgar, tetapi jaminan berlaku untuk setiap radius dalam interval.

## 8.1 C.3 — Lipschitz dan Hölder: ukuran kontrol galat

Rudolf Lipschitz dan Otto Hölder adalah matematikawan yang namanya digunakan untuk kelas ketaksamaan perubahan fungsi.

Untuk fungsi pada himpunan $D$, kita sebut fungsi memenuhi **ketaksamaan Hölder eksponen $\alpha\gt 0$** dengan konstanta $C\ge0$ bila

```math
|f(x)-f(y)|\le C|x-y|^\alpha
\quad\text{untuk semua }x,y\in D.
```

Kasus $\alpha=1$ disebut kondisi Lipschitz. Sumber R4 memakai istilah Lipschitz of order $\alpha$ untuk semua eksponen, sedangkan penggunaan modern sering menyebut Hölder bila $0\lt \alpha\lt 1$.

Ketaksamaan ini menyatakan batas keluaran bagi setiap pasangan masukan. Pengetahuan tersebut lebih kuat daripada hanya mengamati kemiringan di satu titik.

### Kontrol pada satu titik berbeda dari kontrol semua pasangan

Jika $f$ diferensiabel di $a$, hasil bagi beda menuju nilai hingga $f'(a)$. Maka ada radius $\delta\gt 0$ dengan

```math
\left|\frac{f(x)-f(a)}{x-a}\right|\le |f'(a)|+1
\quad(0\lt |x-a|\lt \delta).
```

Perkalian dengan $|x-a|$ menghasilkan kontrol Lipschitz terhadap titik acuan $a$. Namun ini belum menjamin batas untuk dua titik sembarang $x,y$ dekat $a$; syarat tersebut lebih kuat.

Penyangkal arah balik: $|x|$ memenuhi Lipschitz dengan konstanta $1$, karena

```math
\big||x|-|y|\big|\le|x-y|.
```

Akan tetapi fungsi ini tidak diferensiabel di nol.

Jika $f$ diferensiabel pada interval dengan batas $|f'|\le M$, MVT membuktikan Lipschitz pada interval. Sebaliknya, bila fungsi Lipschitz dan diferensiabel pada suatu titik interior, pembagian ketaksamaan dengan $|h|$ dan pengambilan limit menunjukkan $|f'(x)|\le M$ di titik tersebut.

Ini membantu membangun contoh kegagalan. Fungsi

```math
f(x)=\begin{cases}
x^2\sin(1/x^2),&x\ne0,\\
0,&x=0
\end{cases}
```

kontinu dan diferensiabel pada $[-1,1]$, termasuk nol (hasil bagi beda di nol dibatasi $|x|$). Namun untuk $x\ne0$,

```math
f'(x)=2x\sin(1/x^2)-\frac2x\cos(1/x^2).
```

Ambil $x_n=1/\sqrt{2\pi n}$. Turunannya di sana $-2/x_n$ yang tak terbatas mutlak. Karena fungsi Lipschitz yang diferensiabel harus punya turunan terbatas, $f$ tidak Lipschitz pada interval itu. Diferensiabilitas di semua titik interval tertutup saja tidak cukup.

### Hölder dan kontinuitas seragam

Jika $|f(x)-f(y)|\le C|x-y|^\alpha$ dengan $\alpha\gt 0$ pada seluruh domain, maka untuk $C\gt 0$ pilih

```math
\delta=(\varepsilon/C)^{1/\alpha}.
```

Semua pasangan dengan $|x-y|\lt \delta$ memenuhi $|f(x)-f(y)|\lt \varepsilon$. Jadi fungsi kontinu seragam. Jika $C=0$, fungsi konstan pada domain dan radius sebarang bekerja.

Contoh: pada $[0,\infty)$, akar kuadrat memenuhi

```math
|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}.
```

Bukti untuk $x\ge y$: $(\sqrt x-\sqrt y)^2=x+y-2\sqrt{xy}\le x-y$ karena $\sqrt{xy}\ge y$. Ambil akar kedua sisi. Kasus $x\lt y$ cukup tukar peran. Jadi Hölder eksponen $1/2$ dengan konstanta $1$.

Fungsi ini tidak Lipschitz pada $[0,1]$: untuk $x\gt 0$ dengan $y=0$, rasio $\sqrt x/x=1/\sqrt x$ tak terbatas saat $x\to0^+$.

### Eksponen lebih besar dari satu dan domain interval

Jika Hölder dengan $\alpha\gt 1$ pada interval, fungsi harus konstan. Kita tidak perlu mengasumsikan diferensiabilitas.

Bagi interval $[x,y]$ menjadi $n$ bagian sama panjang dengan titik $x_j$. Ketaksamaan segitiga memberi

```math
\begin{aligned}
|f(y)-f(x)|
&\le\sum_{j=1}^n|f(x_j)-f(x_{j-1})|\\
&\le nC\left(\frac{|y-x|}{n}\right)^\alpha\\
&=C|y-x|^\alpha n^{1-\alpha}.
\end{aligned}
```

Karena $\alpha\gt 1$, ruas kanan menuju nol. Maka $f(x)=f(y)$ untuk sebarang pasangan di interval.

Kondisi interval diperlukan. Pada domain dua titik $\{0,1\}$, fungsi $f(0)=0,f(1)=1$ memenuhi ketaksamaan dengan $C=1$ dan setiap eksponen positif, tetapi tidak konstan.

## 8.1 C.4 — Metode Newton untuk mendekati akar

Kita ingin menyelesaikan $f(x)=0$, tetapi tidak memiliki bentuk aljabar sederhana bagi akarnya. Metode Newton, juga dikenal sebagai Newton–Raphson, memakai garis tangen untuk memperkirakan letak akar berikutnya.

Ambil tebakan $x_n$ dan andaikan $f'(x_n)\ne0$. Linearisasi di $x_n$:

```math
L_n(x)=f(x_n)+f'(x_n)(x-x_n).
```

Cari titik potong garis tersebut dengan sumbu horizontal:

```math
0=f(x_n)+f'(x_n)(x_{n+1}-x_n).
```

Maka iterasi yang diperoleh ialah

```math
\boxed{x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}}.
```

Ini adalah aturan mendapat **tebakan baru**, bukan jaminan akar telah ditemukan. Bukti konvergensi harus dipisahkan dari derivasi rumus.

### Contoh menghitung akar

Untuk $f(x)=x^2-7$, akar positif $r=\sqrt7$. Dengan $x_0=3$,

```math
x_{n+1}=\frac12\left(x_n+\frac7{x_n}\right).
```

Tebakan pertama $x_1=(3+7/3)/2=8/3$. Tebakan berikutnya

```math
x_2=\frac12\left(\frac83+\frac{21}8\right)
=\frac{127}{48}.
```

Nilai cepat mendekati $\sqrt7$ karena akar ini sederhana dan tebakan awal positif dekat akar. Secara khusus, bila $x\gt 0$,

```math
\frac12(x+7/x)-\sqrt7=\frac{(x-\sqrt7)^2}{2x}\ge0.
```

Setelah satu langkah, tebakan tidak kurang dari akar. Jika $x\ge\sqrt7$, maka $7/x\le x$, sehingga langkah berikutnya tidak lebih besar dari tebakan sekarang. Barisan positif turun dan dibatasi bawah oleh akar; kelengkapan real memberi limit, dan persamaan iterasi kontinu memastikan limit adalah $\sqrt7$. Jadi untuk kasus ini kita bahkan membuktikan konvergensi dari setiap tebakan awal positif.

### Kondisi konvergensi lokal yang dapat dibuktikan

Misalkan $f$ diferensiabel pada lingkungan akar $r$, $f(r)=0$, $f'(r)\ne0$, dan $f'$ kontinu di $r$.

Ketika $x$ dekat $r$, pilih $c$ di antara $r,x$ menurut MVT:

```math
f(x)=f'(c)(x-r).
```

Tuliskan galat setelah satu iterasi $N(x)=x-f(x)/f'(x)$:

```math
N(x)-r=(x-r)\frac{f'(x)-f'(c)}{f'(x)}.
```

Karena $f'$ kontinu di $r$, untuk suatu radius yang cukup kecil, baik $f'(x)$ maupun $f'(c)$ berbeda dari $f'(r)$ paling banyak $|f'(r)|/8$. Maka

```math
|f'(x)|\ge\frac78|f'(r)|,\quad
|f'(x)-f'(c)|\le\frac14|f'(r)|.
```

Akibatnya

```math
|N(x)-r|\le\frac27|x-r|.
```

Ini adalah kontrol kontraksi terhadap akar. Jika tebakan awal berada dalam radius tersebut, galat setelah setiap langkah tidak tumbuh dan tetap berada dalam radius; dengan induksi, 

```math
|x_n-r|\le(2/7)^n|x_0-r|\to0.
```

Kita telah membuktikan konvergensi lokal tanpa mengasumsikan algoritme selalu berhasil.

### Konvergensi kuadratik bila turunan kedua terbatas

Jika tambahan $|f''|\le K$ dan $|f'|\ge m\gt 0$ pada interval yang memuat akar dan iterasi, sisa linear dari B.2 di titik $x$ menuju $r$ memberi

```math
0=f(x)+f'(x)(r-x)+R,\qquad
|R|\le\frac K2|r-x|^2.
```

Maka

```math
|N(x)-r|=\frac{|R|}{|f'(x)|}
\le\frac{K}{2m}|x-r|^2.
```

Jika syarat terpenuhi, galat kecil berlipat kuadrat. Ini alasan metode Newton sering memperbaiki banyak digit per langkah saat sudah dekat akar sederhana. Tidak berarti kecepatannya demikian dari semua tebakan atau untuk akar berulang.

### Kapan metode gagal?

- **Penyebut nol.** Untuk $f(x)=x^3-1$ dengan $x_0=0$, turunan nol, sehingga langkah tidak terdefinisi.
- **Siklus.** Untuk $f(x)=x^3-2x+2$, $N(0)=1$ dan $N(1)=0$. Tebakan awal nol berputar antara nol dan satu; keduanya bukan akar.
- **Akar berulang.** Untuk $f(x)=(x-r)^m$ dengan $m\ge2$, dan $x\ne r$, dihitung $N(x)-r=(1-1/m)(x-r)$. Konvergensi linear, bukan kuadratik.

Periksa domain dan nilai turunan sebelum setiap langkah. Bila tidak diketahui sisi aman, metode biseksi dengan perubahan tanda dapat menjadi alternatif yang lebih lambat namun mempunyai batas interval terjamin.

## 8.1 C.5 — Residu model, estimasi dan ketidakpastian

Model matematis adalah representasi dengan asumsi tentang bagaimana masukan dan keluaran saling berhubungan. Data tidak menentukan model unik tanpa informasi tambahan.

Misalkan percobaan berlangsung dalam menit, dan hasil dicatat:

| Waktu (menit) | Pengamatan (unit) |
|---:|---:|
| 0 | 2 |
| 1 | 5 |
| 2 | 10 |

Model linear yang melalui titik pertama dan terakhir adalah $L(t)=2+4t$. Model kuadrat $Q(t)=t^2+2t+2$ melewati ketiga titik.

Pada $t=1$, model linear menghasilkan 6, berbeda satu dari pengamatan. Model kuadrat menghasilkan 5, dengan residu nol. Namun ini tidak membuktikan model kuadrat benar bagi semua waktu.

Definisikan residu pengamatan $r_i=y_i-M(t_i)$. Residu menunjukkan ketidakcocokan model dengan data pada titik yang diamati. Ia tidak sendirian menunjukkan mana yang lebih berlaku di masa depan.

Sebagai contoh, fungsi

```math
R(t)=Q(t)+C\,t(t-1)(t-2)
```

dengan konstanta sembarang $C$ juga melewati ketiga pengamatan. Di luar data, nilai prediksinya bisa berbeda jauh. Ini adalah alasan melakukan validasi pada data lain dan mempertimbangkan asumsi fisik, bukan hanya kecocokan pada tiga titik.

### Membedakan galat absolut dan relatif

Jika nilai acuan $v$ bukan nol dan perkiraan $\hat v$, maka

```math
\text{galat absolut}=|\hat v-v|,\qquad
\text{galat relatif}=\frac{|\hat v-v|}{|v|}.
```

Galat absolut memiliki satuan yang sama dengan nilai acuan. Galat relatif tidak memiliki satuan. Ia tidak didefinisikan bila nilai acuan nol.

Misalnya perkiraan luas $100{,}5$ cm persegi terhadap acuan $100$ cm persegi mempunyai galat absolut $0{,}5$ cm persegi dan relatif $0{,}005=0{,}5\%$. Galat absolut yang sama pada acuan $2$ cm persegi relatif jauh lebih besar, yaitu $25\%$.

### Membandingkan model pertumbuhan

Misalkan dua pengukuran positif $P(0)=20$, $P(5)=40$. Bila mengasumsikan pertumbuhan linear, hasilnya $L(t)=20+4t$. Bila mengasumsikan pertumbuhan proporsional, $E(t)=20e^{kt}$ dan 

```math
k=\frac{\ln2}{5}.
```

Keduanya tepat pada dua pengamatan, tetapi pada $t=10$, model linear memberi $60$ sedangkan eksponensial $80$. Pada $t=15$, masing-masing $80$ dan $160$.

Jika pengukuran berikutnya berada dekat $60$ pada menit 10, itu mendukung model linear dalam rentang tersebut; jika dekat $80$, mendukung model eksponensial. Tidak ada jaminan salah satu berlaku di luar rentang tanpa asumsi tambahan.

Untuk data positif, kita dapat memeriksa model proporsional dengan melihat apakah $\ln P(t)$ mendekati fungsi linear waktu. Namun galat logaritmik tidak identik dengan galat pada skala asli, sehingga kriteria penilaian harus sesuai tujuan pengukuran.

## 8.1 C.6 — Persamaan diferensial dan model dinamis

*Diferensial* berasal dari gagasan selisih atau perubahan. Suatu persamaan diferensial menghubungkan fungsi yang belum diketahui dengan satu atau lebih turunannya. Pada tahap ini, kita menggunakan model yang dapat diturunkan dan diverifikasi dengan alat Calculus I.

### Pertumbuhan, peluruhan dan kesetimbangan

Model $y'=ky$ berarti laju perubahan sebanding dengan nilai sekarang. Solusinya pada interval yang memuat $t=0$ adalah $y(t)=y_0e^{kt}$.

Untuk melihat keunikan, definisikan $z(t)=e^{-kt}y(t)$ bagi solusi sembarang. Maka

```math
z'(t)=e^{-kt}(y'-ky)=0.
```

MVT menunjukkan $z$ konstan, sehingga $z=y_0$. Bukti ini tidak membagi dengan $y$, maka solusi awal nol juga tercakup.

Model menuju kesetimbangan bernilai $B$ dapat ditulis

```math
y'=-k(y-B),\qquad k\gt 0.
```

Substitusi $u=y-B$ memberi

```math
y(t)=B+(y_0-B)e^{-kt}.
```

Jika $y_0\gt B$, fungsi menurun menuju $B$; bila $y_0\lt B$, naik menuju $B$. Waktu yang dibutuhkan untuk mengurangi selisih terhadap kesetimbangan menjadi separuh adalah $\ln2/k$.

### Contoh model suhu dan batas waktu

Misalkan suhu perangkat $90^\circ$C segera setelah beban dihentikan, dalam ruang bersuhu tetap $30^\circ$C. Model ideal memilih konstanta pendinginan $k=\ln2/8$ per menit, karena selisih suhu turun separuh setelah delapan menit.

```math
T(t)=30+60e^{-kt}.
```

Kapan suhu mencapai $45^\circ$C? Persamaan memberi $e^{-kt}=15/60=1/4$. Maka $t=(\ln4)/k=16$ menit. Model memprediksi suhu mendekati $30^\circ$C tetapi tidak melampauinya.

Dengan diferensiasi, $T'=-60ke^{-kt}=-k(T-30)$, sehingga rumus memenuhi persamaan. Verifikasi ini perlu; menyelesaikan persamaan dan menaksir konstanta tidak boleh hanya berupa tebakan numerik.

### Osilasi harmonik

Model ideal simpangan $q(t)$ yang memenuhi $q''+\omega^2 q=0$ dengan $\omega\gt 0$ memiliki solusi

```math
q(t)=a\cos(\omega t)+b\sin(\omega t).
```

Diferensiasi dua kali memverifikasi persamaan. Untuk kondisi awal $q(0)=q_0$, $q'(0)=v_0$, diperoleh $a=q_0,b=v_0/\omega$.

Keunikan mengikuti energi selisih dua solusi: bila $w$ memiliki kondisi awal nol dan memenuhi persamaan yang sama, $E=(w')^2+\omega^2w^2$ memiliki turunan nol. MVT memberi $E$ konstan nol; maka $w=0$.

Misalnya sistem ideal memiliki $\omega=2$ rad/detik, simpangan awal $3$ cm, dan kecepatan awal nol. Solusinya $q(t)=3\cos(2t)$ cm. Kecepatan $-6\sin(2t)$ cm/detik, percepatan $-12\cos(2t)$ cm/detik kuadrat. Periode $2\pi/\omega=\pi$ detik.

Model ini mengabaikan redaman, gaya luar dan non-linearitas. Jika amplitudo pengamatan berkurang, persamaan harmonik ideal belum cukup, karena energi model tetap.

## Latihan bertingkat

### A — linearisasi dan batas

1. Gunakan linearisasi di $x=64$ untuk menaksir $\sqrt{65}$.
2. Beri batas galat kuadratik untuk soal 1 menggunakan batas mutlak turunan kedua pada $[64,65]$.
3. Taksir $(1{,}02)^4$ dengan linearisasi di 1. Berapa sisa eksak jika dihitung dari binomial?
4. Untuk soal 3, beri batas galat melalui $|f''|$ pada interval.
5. Jika $|f'|\le7$ pada $[1,4]$, berikan batas $|f(3)-f(1{,}5)|$.
6. Sebuah lingkaran memiliki radius antara 4 dan 4,05 m. Gunakan MVT untuk membatasi perubahan luas dari radius 4.
7. Taksir $1/4{,}02$ dengan linearisasi dari $a=4$.
8. Berikan batas galat dari turunan kedua untuk soal 7.
9. Jika $f''$ tak negatif pada interval dan $f(a),f'(a)$ diketahui, buktikan sisa linear tidak negatif (dengan rumus Rolle dua kali).
10. Apakah diferensiabilitas di satu titik menjamin sisa dibatasi oleh konstanta kali $h^2$? Beri contoh penyangkal.

### B — Lipschitz, Hölder dan bukti

11. Buktikan $f(x)=5x-7$ Lipschitz pada seluruh real; tentukan konstanta yang sah.
12. Buktikan $x^2$ Lipschitz pada $[-3,3]$ dengan konstanta 6.
13. Mengapa $x^2$ tidak Lipschitz pada seluruh real?
14. Buktikan $\sqrt x$ Hölder eksponen $1/2$ pada domain nonnegatif.
15. Untuk soal 14, pilih radius seragam bagi toleransi $\varepsilon=0{,}02$.
16. Misalkan $f$ Hölder eksponen $2/3$ dengan $C=4$. Berapa batas keluaran jika jarak masukan $0{,}008$?
17. Beri contoh fungsi Lipschitz yang tidak diferensiabel di satu titik.
18. Buktikan fungsi diferensiabel di $a$ mempunyai kontrol Lipschitz terhadap $a$ pada radius kecil.
19. Buktikan fungsi $x^2\sin(1/x^2)$ diperluas nol di nol diferensiabel di nol tetapi gagal Lipschitz pada $[-1,1]$.
20. Buktikan kondisi eksponen $3/2$ pada interval memaksa fungsi konstan.

### C — Newton dan keandalan

21. Turunkan rumus Newton untuk $f(x)=x^2-10$; hitung dua langkah dari $x_0=3$ dengan pecahan eksak.
22. Untuk soal 21, buktikan setelah satu langkah dari setiap tebakan awal positif, nilai iterasi tidak kurang dari $\sqrt{10}$.
23. Untuk $f(x)=(x-4)^3$, hitung faktor galat setiap langkah, bila $x_n\ne4$.
24. Beri contoh tebakan awal yang membuat Newton tidak terdefinisi.
25. Verifikasi siklus $0\to1\to0$ untuk $f(x)=x^3-2x+2$.
26. Misal Newton lokal memiliki batas $|e_{n+1}|\le0{,}4|e_n|$ dan galat awal paling besar 0,1. Berikan batas galat setelah empat langkah.
27. Jika $|e_{n+1}|\le2|e_n|^2$, $|e_0|\le0{,}1$, berikan batas $|e_1|,|e_2|$.
28. Tunjukkan mengapa nilai $f(x_n)$ yang kecil tidak selalu berarti $x_n$ dekat akar tanpa tambahan kontrol. Buat contoh dengan skala koefisien kecil.

### D — Model dan ODE

29. Data $P(0)=30,P(2)=60$. Bandingkan model linear dan eksponensial pada $t=4$.
30. Berikan tiga model berbeda yang melewati titik $(0,1)$ dan $(1,2)$.
31. Perkiraan panjang 10,1 cm dan acuan 10 cm; hitung galat absolut dan relatif.
32. Solusi $y'=-2y$, $y(0)=5$. Hitung $y(t)$ dan waktu paruh.
33. Untuk $y'=-0{,}25(y-12)$, $y(0)=4$, hitung solusi. Apakah naik atau turun?
34. Suhu awal 75 C, lingkungan 15 C, beda suhu paruh dalam 6 menit. Berapa waktu saat suhu 30 C menurut model?
35. Verifikasi $q(t)=2\cos(3t)+\sin(3t)$ memenuhi $q''+9q=0$. Berapa nilai awal dan kecepatan awal?
36. Model $q''+4q=0$, kondisi awal $q(0)=0$, $q'(0)=6$. Berikan solusi.
37. Buktikan model harmonik ideal mempertahankan $E=(q')^2+\omega^2q^2$.
38. Jelaskan alasan mengapa sinyal yang amplitudonya menurun dari periode ke periode tidak sesuai model harmonik ideal dengan parameter tetap.
39. Untuk data $(0,1),(1,3),(2,5)$, buat model kuadrat atau polinomial non-linear yang juga melewati semua titik. Jelaskan implikasinya.
40. Ketika pengamatan nilai waktu berbeda dengan prediksi, sebutkan tiga alasan yang berbeda: galat pengukuran, galat numerik dan asumsi model yang salah. Jelaskan cara membedakannya melalui percobaan.

## Pembahasan latihan

**1.** $f(64)=8$, $f'(64)=1/16$, $h=1$. Perkiraan $8+1/16=8{,}0625$.

**2.** $|f''|=1/(4x^{3/2})\le1/(4\cdot512)=1/2048$. Batas sisa $1/4096$, sekitar 0,0002442.

**3.** $L=1+4(0{,}02)=1{,}08$. Sisa eksak $6(0{,}02)^2+4(0{,}02)^3+(0{,}02)^4=0{,}00243216$.

**4.** $f''=12x^2$, sehingga $K=12(1{,}02)^2=12{,}4848$. Batas $K(0{,}02)^2/2=0{,}00249696$, lebih besar dari sisa eksak.

**5.** $|f(3)-f(1{,}5)|\le7(1{,}5)=10{,}5$.

**6.** $A' =2\pi r$, batas $8{,}1\pi$ pada interval. Batas perubahan adalah $8{,}1\pi(0{,}05)=0{,}405\pi$ meter persegi.

**7.** $f(4)=1/4$, $f'(4)=-1/16$. Perkiraan $1/4-(0{,}02)/16=0{,}24875$.

**8.** $f''=2/x^3$ dibatasi $2/64=1/32$. Batas $0{,}02^2/64=0{,}00000625$.

**9.** Sisa $r(h)=f''(\xi)h^2/2\ge0$ karena kedua faktor tidak negatif. Ini tidak menyatakan sisa selalu positif jika turunan kedua bisa nol.

**10.** $f(x)=|x|^{3/2}$ pada nol memiliki turunan nol. Sisa $|h|^{3/2}=o(h)$ tetapi rasio terhadap $h^2$ sama dengan $1/\sqrt{|h|}\to+\infty$. Jadi tidak ada konstanta kuadratik lokal.

**11.** $|f(x)-f(y)|=5|x-y|$, konstanta 5.

**12.** $|x^2-y^2|=|x-y||x+y|\le6|x-y|$ pada interval.

**13.** Ambil $x=y+1$ dan biarkan $y\to+\infty$. Rasio $|(y+1)^2-y^2|=2y+1$ tidak terbatas.

**14.** Untuk $x\ge y$, $(\sqrt x-\sqrt y)^2\le x-y$, karena $\sqrt{xy}\ge y$. Akar kedua sisi memberi hasil; tukar $x,y$ untuk urutan lain.

**15.** $C=1,\alpha=1/2$. Pilih $\delta=\varepsilon^2=0{,}0004$.

**16.** $0{,}008=(0{,}2)^3$. Pangkat $2/3$ menghasilkan $0{,}04$, lalu dikali 4: batas 0,16.

**17.** $|x|$: ketaksamaan segitiga terbalik membuktikan Lipschitz konstanta satu; limit sisi hasil bagi beda di nol berbeda.

**18.** Dari limit hasil bagi beda, ada radius dengan $|(f(x)-f(a))/(x-a)-f'(a)|\lt 1$ pada $x\ne a$. Maka $|f(x)-f(a)|\le(|f'(a)|+1)|x-a|$.

**19.** Di nol $|f(x)/x|=|x\sin(1/x^2)|\le|x|$, jadi turunan nol. Di luar nol, $f'=2x\sin(1/x^2)-2\cos(1/x^2)/x$. Pada $x_n=1/\sqrt{2\pi n}$ nilai mutlaknya menuju tak hingga. Lipschitz akan memberi batas turunan di setiap titik interior; kontradiksi.

**20.** Bagi $[x,y]$ menjadi $n$ bagian. Jumlah ketaksamaan memberi $|f(x)-f(y)|\le C|x-y|^{3/2}/\sqrt n$. Biarkan $n\to\infty$; kedua nilai sama.

**21.** $x_{n+1}=(x_n+10/x_n)/2$. $x_1=(3+10/3)/2=19/6$, lalu

```math
x_2=\tfrac12(19/6+60/19)=721/228.
```

**22.** $N(x)-\sqrt{10}=(x-\sqrt{10})^2/(2x)\ge0$ untuk $x\gt 0$.

**23.** $N(x)=x-(x-4)/3$, sehingga $N(x)-4=(2/3)(x-4)$. Konvergensi linear dengan faktor $2/3$. Hentikan ketika tepat akar.

**24.** $f(x)=x^3-1$ dengan $x_0=0$, karena $f'(0)=0$.

**25.** $N(0)=0-2/(-2)=1$; $N(1)=1-1/1=0$. Memang siklus, karena nilai fungsi tidak nol di kedua titik.

**26.** Batas $0{,}1(0{,}4)^4=0{,}00256$.

**27.** $|e_1|\le2(0{,}1)^2=0{,}02$, $|e_2|\le2(0{,}02)^2=0{,}0008$.

**28.** Fungsi $f(x)=10^{-6}(x-100)$ mempunyai akar 100; pada $x=0$, nilai mutlak $0{,}0001$, cukup kecil tetapi jarak dari akar 100. Batas residu memerlukan batas bawah kepekaan atau informasi interval untuk dikonversi menjadi batas galat akar.

**29.** Model linear $30+15t$, sehingga $L(4)=90$. Eksponensial $30e^{(\ln2)t/2}$, sehingga $E(4)=120$.

**30.** Misalnya $1+t$, $1+t^2$, $2^t$. Semua memenuhi nilai di 0 dan 1, tetapi berbeda di titik lain.

**31.** Absolut $0{,}1$ cm; relatif $0{,}1/10=0{,}01=1\%$.

**32.** $y(t)=5e^{-2t}$, waktu paruh $\ln2/2$ dalam satuan waktu model.

**33.** $y=12-8e^{-t/4}$. Karena $y'=2e^{-t/4}\gt 0$, meningkat menuju 12 dari bawah.

**34.** $T-15=60e^{-(\ln2)t/6}$. Saat $T=30$, selisih tinggal 15 atau seperempat awal. Maka dua waktu paruh: 12 menit.

**35.** Turunan $q'=-6\sin(3t)+3\cos(3t)$, turunan kedua $q''=-18\cos(3t)-9\sin(3t)=-9q$. Nilai awal 2, kecepatan awal 3.

**36.** Dengan $\omega=2$, $q(t)=A\cos(2t)+B\sin(2t)$. Awal nol memberi $A=0$, kecepatan awal 6 memberi $2B=6$, jadi $q=3\sin(2t)$.

**37.** $E'=2q'(q''+\omega^2q)=0$. MVT menunjukkan $E$ tetap pada interval.

**38.** Selama persamaan ideal berlaku dan $\omega$ tetap, $E$ konstan; solusi sinusoidal mempunyai amplitudo tetap. Penyusutan amplitudo mengisyaratkan redaman, faktor lain atau kesalahan data; model perlu diverifikasi.

**39.** Model linear $1+2t$ diperluas menjadi $1+2t+t(t-1)(t-2)$. Suku tambahan nol pada ketiga waktu, bukan nol pada umumnya. Kecocokan data pada titik terbatas tidak memastikan prediksi unik.

**40.** Pengukuran dapat menyimpang karena instrumen atau variasi ulangan; ulangi pengamatan dengan alat/kalibrasi berbeda. Galat numerik berasal dari aproksimasi perhitungan; perketat toleransi, kecilkan langkah atau bandingkan metode dengan batas analitik. Asumsi salah berarti model tidak mewakili sistem meskipun pengukuran/perhitungan presisi; uji data di rentang berbeda dan model alternatif.

## Evaluasi bagian B

1. Taksir $\sqrt{145}$ dari linearisasi di 144 dan batas galat.
2. Jika $f''$ dibatasi mutlak 5 dan $|h|\le0{,}2$, berapa batas sisa linear?
3. Buktikan $|x|^{1/2}$ Hölder eksponen $1/2$ pada seluruh real dengan konstanta satu, tetapi tidak Lipschitz pada interval yang memuat nol sebagai interior.
4. Beri contoh fungsi diferensiabel pada interval kompak tapi tidak Lipschitz, dan jelaskan bukti.
5. Turunkan Newton untuk $x^2-13$ dan hitung langkah dari $x_0=4$.
6. Jelaskan asumsi konvergensi lokal Newton dan alasan tebakan di luar radius mungkin gagal.
7. Jika model linear dan eksponensial memenuhi dua pengamatan, apakah ini memastikan prediksi yang sama untuk ketiga pengamatan? Beri contoh.
8. Solusi $y'=3y$ dengan $y(0)=2$. Buktikan keunikan.
9. Model $q''+16q=0$ dengan $q(0)=1,q'(0)=8$. Temukan dan verifikasi solusi.
10. Beri contoh angka yang tampak presisi (banyak digit) tetapi tidak dapat dipercaya karena asumsi model salah.

## Kunci evaluasi

**1.** $L=12+1/24$. Pada $[144,145]$, $|f''|\le1/(4\cdot1728)=1/6912$. Galat paling banyak $1/13824$.

**2.** $|r(h)|\le5(0{,}2)^2/2=0{,}1$.

**3.** Gunakan ketaksamaan akar untuk $u=|x|,v=|y|$, lalu $\big||x|-|y|\big|\le |x-y|$. Maka $|\sqrt{|x|}-\sqrt{|y|}|\le\sqrt{|x-y|}$. Dengan $y=0,x\to0^+$, rasio perubahan terhadap $|x|$ tak terbatas, sehingga tidak Lipschitz.

**4.** Contoh $f(x)=x^2\sin(1/x^2)$ jika $x\ne0$ dan nol di nol. Diferensiabel di nol oleh apit, di titik nonnol oleh rantai. Turunan tak terbatas sepanjang $x_n=1/\sqrt{2\pi n}$. Pada fungsi Lipschitz dan diferensiabel, turunan wajib dibatasi.

**5.** $N(x)=(x+13/x)/2$. Dari 4, $N(4)=(4+13/4)/2=29/8$.

**6.** Akar $r$ sederhana, $f(r)=0,f'(r)\ne0$, $f'$ kontinu dekat $r$. Pilih radius agar $f'(x)$ tidak mendekati nol dan variasi turunan relatif cukup kecil. MVT kemudian membuktikan faktor kontraksi terhadap $r$. Di luar radius, penyebut mungkin nol, iterasi bisa berputar atau berpindah domain.

**7.** Tidak. Contoh $L(t)=1+t$ dan $E(t)=2^t$ sama di 0 dan 1, tetapi pada 2 masing-masing 3 dan 4.

**8.** $y(t)=2e^{3t}$. Untuk setiap solusi, $z=e^{-3t}y$ memiliki turunan nol. MVT menunjukkan $z$ konstan, dan $z(0)=2$, sehingga solusi unik.

**9.** $\omega=4$, $q(t)=A\cos(4t)+B\sin(4t)$; $A=1,B=2$. Turunan kedua $-16\cos(4t)-32\sin(4t)=-16q$. Nilai awal 1 dan kecepatan awal 8.

**10.** Misalkan dua data pertumbuhan dipasangkan dengan rumus eksponensial, kemudian prediksi waktu sangat jauh dicetak dengan 12 digit. Ketelitian aritmetika bukan bukti bahwa laju proporsional tetap; hambatan sumber daya dapat membuat prediksi salah jauh. Gunakan validasi data baru dan rentang asumsi, bukan jumlah digit.

**Gerbang:** 32/40 dan dapat menjelaskan perbedaan nilai pendekatan, batas galat, konvergensi lokal dan kecocokan data dengan asumsi. Angka tanpa alasan bukan penguasaan.

## Catatan sumber

R4 Michael Spivak, *Calculus*, Ch9 hlm.149–167 (definisi, pendekatan lokal), Ch11 hlm.192–218 khususnya problems36–37 hlm.210 (kontrol Lipschitz/Hölder, diferensiabel titik versus interval, eksponen lebih dari satu), problems45–46 hlm.211–212 (Rolle berulang dan sisa polinomial), Ch15 hlm.303–323 dan Ch18 hlm.339–362 (persamaan harmonik dan eksponensial). R3 Thompson–Gardner, *Calculus Made Easy*, Bab II–III hlm.41–50, X hlm.103–115, XI hlm.116–131, XIV–XV hlm.150–183 tentang perubahan, grafik, model, pertumbuhan proporsional, peluruhan dan gelombang. Sumber aktual tim telah dibaca.

Metode Newton dalam naskah ini diturunkan secara orisinal dari tangen dan MVT, bukan dinyatakan sebagai salinan bagian tertentu dari sumber. Sisa kuadrat dibuktikan melalui Rolle; teori Taylor umum serta metode iteratif dan analisis konvergensi lanjut akan diperluas pada domain berikut bila sesuai.

[Kembali ke peta Calculus I](README.md).
