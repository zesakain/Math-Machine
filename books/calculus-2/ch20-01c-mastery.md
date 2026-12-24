# CII 20.1 C — Evaluasi deret kompleks, cabang fungsi, dan asimtotik

Di bidang kompleks, disk konvergensi menggantikan interval terbuka deret pangkat real. Fungsi logaritma membutuhkan pemilihan cabang, sedangkan deret pangkat yang konvergen dapat dijumlahkan dan diturunkan dengan kontrol seragam pada setiap disk kompak di interior. Bagian terakhir mempertemukan deret dengan aproksimasi jumlah berhingga melalui bilangan Bernoulli dan rumus Stirling.

## 1. Petunjuk

Pada setiap pertanyaan, tentukan terlebih dahulu domain dan jenis representasi yang digunakan. Bedakan kesetaraan fungsi, deret formal, deret konvergen, dan ekspansi asimtotik. Untuk pernyataan limit, nyatakan variabel yang menuju tak hingga.

## 2. Soal utama

### A — Deret pangkat kompleks

**A1.** Tentukan radius konvergensi $\sum_{n=0}^\infty z^n/3^n$ dan jumlahnya di interior disk.

**A2.** Tentukan radius konvergensi $\sum_{n=1}^\infty n!z^n$.

**A3.** Hitung deret turunan dari $\sum_{n=0}^\infty z^{2n}$ di $|z|\lt1$.

**A4.** Tentukan koefisien $z^4$ pada $e^z\cos z$.

**A5.** Kembangkan $1/(3-z)$ di sekitar $z=1$, dan tentukan radius.

**A6.** Buktikan bahwa $\sum_{n=1}^\infty z^n/n^2$ konvergen seragam pada disk tertutup satuan. Apakah hasil tersebut otomatis menjamin konvergensi seragam deret turunan pada seluruh disk tertutup?

### B — Fungsi kompleks elementer

**B1.** Hitung $e^{2+i\pi/3}$.

**B2.** Selesaikan $e^z=-3$ untuk seluruh $z\in\mathbb C$.

**B3.** Tentukan nol kompleks fungsi $\sin z$ dengan memakai representasi eksponensial.

**B4.** Tentukan semua nilai logaritma kompleks dari $-2i$.

**B5.** Tentukan semua nilai $i^i$ melalui logaritma multivalued.

**B6.** Tunjukkan dengan sebuah contoh bahwa identitas $\operatorname{Log}(zw)=\operatorname{Log}z+\operatorname{Log}w$ tidak berlaku secara global untuk cabang argumen utama.

### C — Fungsi pembangkit dan bilangan Bernoulli

**C1.** Definisikan $a_0=1,a_1=2$ dan $a_{n+2}=a_{n+1}+a_n$. Temukan fungsi pembangkit $A(z)=\sum_{n=0}^\infty a_nz^n$.

**C2.** Hitung $\sum_{k=0}^5 e^{ik\pi/3}$. Jelaskan apakah rumus geometri tersebut juga dapat langsung dipakai dalam kasus rasio satu.

**C3.** Turunkan $B_0,B_1,B_2$ dari definisi fungsi pembangkit Bernoulli

```math
\frac{z}{e^z-1}=\sum_{n=0}^{\infty}B_n\frac{z^n}{n!}.
```

**C4.** Buktikan bahwa $B_{2m+1}=0$ untuk $m\ge1$ menggunakan simetri fungsi pembangkit.

**C5.** Dengan definisi polinomial Bernoulli melalui $ze^{xz}/(e^z-1)$, tentukan $B_2(x)$ dan buktikan $B_2'(x)=2 B_1(x)$.

**C6.** Gunakan selisih hingga polinomial $B_3(x)$ untuk menghitung $\sum_{k=1}^{n}k^2$.

### D — Euler–Maclaurin dan Stirling

**D1.** Terapkan Euler–Maclaurin dengan koreksi turunan pertama pada $f(x)=x^2$ di $[0,3]$ dan bandingkan dengan jumlah langsung.

**D2.** Untuk $f(x)=x^4$, gunakan koreksi turunan pertama dan ketiga pada $[1,3]$. Tunjukkan jumlah tepat.

**D3.** Jelaskan mengapa batas galat Euler–Maclaurin yang memuat integral turunan orde tinggi membutuhkan keberadaan dan integrabilitas turunan tersebut.

**D4.** Dari rumus Stirling $n!\sim\sqrt{2\pi n}(n/e)^n$, tentukan limit $n!e^n/(n^n\sqrt n)$.

**D5.** Gunakan Stirling untuk menentukan ekuivalensi asimtotik $\binom{2n}{n}$.

**D6.** Berikan dua barisan positif $a_n,b_n$ dengan $a_n\sim b_n$ tetapi $a_n-b_n\to\infty$. Apa yang sebenarnya dijamin oleh notasi $\sim$?

## 3. Tantangan opsional

**T1.** Deret $\sum z^n/n^2$ dari A6 mendefinisikan fungsi kontinu pada disk tertutup. Buktikan turunan dalam disk adalah $-\log(1-z)/z$ dengan nilai terisi di origin, dan tunjukkan turunan tidak memiliki limit berhingga ketika $z\to1$ sepanjang sumbu real dari kiri.

**T2.** Jika $F_n$ ialah deret Fibonacci dengan $F_0=0,F_1=1$, gunakan faktorisasi fungsi pembangkit untuk memperoleh rumus eksplisit $F_n$. Nyatakan radius konvergensi.

**T3.** Buktikan identitas $B_n(x+1)-B_n(x)=n x^{n-1}$ untuk $n\ge1$ dari fungsi pembangkit. Kemudian turunkan Faulhaber umum untuk $\sum_{k=0}^{m-1}k^r$, $r\ge1$.

**T4.** Dengan Stirling, turunkan limit

```math
\lim_{n\to\infty}\frac{4^n(n!)^2}{(2n)!\sqrt n}.
```

Jelaskan mengapa kontradiksi dengan nilai Wallis akan berarti salah satu bukti atau normalisasi konstanta perlu diperiksa, bukan bahwa dua hasil asimtotik yang valid dapat memberi dua limit berbeda.

## 4. Pembahasan A

**A1.** Deret geometri mempunyai rasio $z/3$. Konvergensi mutlak terjadi saat $|z|\lt3$. Jumlahnya

```math
\frac{1}{1-z/3}=\frac3{3-z}.
```

Di lingkaran batas $|z|=3$, suku tidak menuju nol. Radiusnya $R=3$.

**A2.** Untuk $z\ne0$, perbandingan modulus suku bertetangga ialah $(n+1)|z|\to\infty$. Suku tidak menuju nol. Konvergensi hanya di origin, sehingga radius nol.

**A3.** Pada setiap disk kompak interior, operasi turunan per suku dijamin. Maka

```math
\sum_{n=1}^\infty2nz^{2n-1}=\frac{2z}{(1-z^2)^2}.
```

Persamaan kanan diperoleh dengan mendiferensialkan jumlah geometri $1/(1-z^2)$.

**A4.** Gunakan koefisien Cauchy product. Kontribusi ke $z^4$ dari $(n,m)=(4,0),(2,2),(0,4)$, dengan koefisien kosinus berturut-turut $1,-1/2!,1/4!$.

```math
[z^4]e^z\cos z=\frac1{24}-\frac1{4}+\frac1{24}=-\frac16.
```

**A5.** Tulis $w=z-1$. Lalu $3-z=2-w$. Dengan demikian

```math
\frac1{3-z}=\sum_{n=0}^\infty\frac{(z-1)^n}{2^{n+1}},\qquad |z-1|\lt2.
```

Radius $2$; titik singular $z=3$ berada tepat pada lingkaran batas ini.

**A6.** Modulus setiap suku pada disk tertutup satuan tidak melebihi $1/n^2$. Deret mayoran konvergen, sehingga M-test menjamin konvergensi seragam. Deret turunan $\sum z^{n-1}/n$ gagal konvergen di $z=1$ karena menjadi deret harmonik. Jadi hasil mengenai deret semula tidak otomatis berlaku pada batas untuk turunannya.

## 5. Pembahasan B

**B1.** Eksponensial kompleks memisahkan modulus real dan sudut imajiner.

```math
e^{2+i\pi/3}=e^2\left(\frac12+i\frac{\sqrt3}{2}\right).
```

**B2.** Tulis $z=x+iy$. Syarat modulus meminta $e^x=3$, sehingga $x=\log3$. Bagian sudut meminta $y=\pi+2k\pi$. Jadi

```math
z=\log3+i(2k+1)\pi,\qquad k\in\mathbb Z.
```

**B3.** Karena $\sin z=(e^{iz}-e^{-iz})/(2i)$, persamaan $\sin z=0$ setara dengan $e^{2iz}=1$. Tulis $z=x+iy$. Modul $e^{-2y}$ harus satu, sehingga $y=0$. Sudut $2x$ harus kelipatan $2\pi$. Akar tepat $z=k\pi$.

**B4.** Argumen $-2i$ ialah $-\pi/2$ modulo $2\pi$. Semua nilai logaritma adalah

```math
\log2+i(-\pi/2+2k\pi),\qquad k\in\mathbb Z.
```

**B5.** Semua logaritma $i$ adalah $i(\pi/2+2k\pi)$. Dengan definisi pangkat melalui eksponensial logaritma,

```math
i^i=\exp\big(i\cdot i(\pi/2+2k\pi)\big)=e^{-\pi/2-2k\pi},\quad k\in\mathbb Z.
```

Semua nilai ini real positif, tetapi bukan satu nilai tunggal tanpa pilihan cabang.

**B6.** Ambil $z=w=e^{3\pi i/4}$ pada domain argumen utama $(-\pi,\pi)$. Jumlah log adalah $3\pi i/2$. Produk $zw=e^{3\pi i/2}=-i$, sehingga log utama produk ialah $-\pi i/2$. Kedua hasil berbeda $2\pi i$. Semua titik contoh berada pada domain utama, jadi masalahnya bukan sekadar nilai yang tak terdefinisi.

## 6. Pembahasan C

**C1.** Kalikan fungsi pembangkit sehingga relasi rekurens membatalkan koefisien mulai orde dua.

```math
(1-z-z^2)A(z)=1+z.
```

Dengan demikian $A(z)=(1+z)/(1-z-z^2)$. Sebagai deret konvergen, identitas berlaku cukup dekat origin; juga dapat dibaca sebagai identitas deret formal tanpa syarat numerik.

**C2.** Rasio $q=e^{i\pi/3}\ne1$, tetapi $q^6=1$. Rumus geometri memberi

```math
\sum_{k=0}^{5}q^k=\frac{1-q^6}{1-q}=0.
```

Bila $q=1$, pembagian tidak sah dan jumlah harus dihitung langsung, yaitu enam.

**C3.** Kalikan deret Bernoulli dengan $(e^z-1)/z=1+z/2+z^2/6+\cdots$. Hasil kali identik satu. Koefisien konstanta $B_0=1$. Koefisien $z$ memberi $B_1+1/2=0$. Koefisien $z^2$ memberi

```math
\frac{B_2}{2}+ \frac{B_1}{2}+\frac16=0.
```

Jadi $B_1=-1/2$ dan $B_2=1/6$.

**C4.** Fungsi $H(z)=z/(e^z-1)+z/2$ genap, sebab

```math
H(-z)=\frac{-z}{e^{-z}-1}-\frac z2
=\frac{ze^z}{e^z-1}-\frac z2=H(z).
```

Keunikan koefisien menunjukkan semua koefisien orde ganjil pada $H$ nol. Suku $z/2$ membatalkan $B_1=-1/2$, sedangkan orde ganjil lebih tinggi sama dengan deret asal, sehingga semuanya nol.

**C5.** Ambil koefisien dengan mengalikan fungsi pembangkit Bernoulli dan $e^{xz}$. Diperoleh

```math
B_1(x)=x-\frac12,\qquad B_2(x)=x^2-x+\frac16.
```

Turunan $B_2$ ialah $2x-1=2B_1(x)$.

**C6.** Dari perkalian deret, $B_3(x)=x^3-\tfrac32 x^2+\tfrac12 x$. Hitung

```math
B_3(x+1)-B_3(x)=3x^2.
```

Jumlahkan untuk $x=1,\ldots,n$. Semua suku tengah hilang.

```math
\sum_{k=1}^{n}k^2=\frac{B_3(n+1)-B_3(1)}3
=\frac{n(n+1)(2n+1)}6.
```

## 7. Pembahasan D

**D1.** Euler–Maclaurin untuk jumlah tertutup dengan koreksi pertama adalah

```math
\sum_{k=a}^b f(k)
=\int_a^b f(x)\,dx+\frac{f(a)+f(b)}2+\frac{1}{12}(f'(b)-f'(a))+R.
```

Untuk polinomial kuadrat, koreksi tersebut tepat karena turunan yang lebih tinggi hilang dan galat integral periodik bernilai nol. Di $[0,3]$ hasilnya $9+9/2+6/12=14$, sama dengan $0+1+4+9$.

**D2.** Suku koreksi ketiga memakai $B_4/4!=-1/720$. Integral $\int_1^3 x^4dx=242/5$, suku ujung $(1+81)/2=41$, koreksi pertama $(108-4)/12=26/3$ dan ketiga $-(72-24)/720=-1/15$.

```math
\frac{242}{5}+41+\frac{26}{3}-\frac1{15}=98.
```

Jumlah langsung $1+16+81=98$. Suku lebih tinggi hilang bagi polinomial ini.

**D3.** Galat berasal dari integral fungsi Bernoulli periodik dikalikan turunan tertentu, diperoleh melalui integrasi parsial. Jika turunan tersebut belum ada atau tidak dapat diintegralkan pada interval, formula galat tidak otomatis sah. Polinomial tidak menghadapi kesulitan ini, tetapi fungsi bersudut tajam dapat melanggar hipotesis.

**D4.** Substitusi bentuk asimtotik memberikan

```math
\frac{n!e^n}{n^n\sqrt n}\to\sqrt{2\pi}.
```

**D5.** Substitusi Stirling pada pembilang dan penyebut.

```math
\binom{2n}{n}
\sim\frac{\sqrt{4\pi n}(2n/e)^{2n}}{2\pi n(n/e)^{2n}}
=\frac{4^n}{\sqrt{\pi n}}.
```

Ini kesetaraan asimtotik relatif, bukan persamaan tepat setiap $n$.

**D6.** Ambil $a_n=n^2+n$ dan $b_n=n^2$. Rasio $a_n/b_n=1+1/n\to1$, tetapi selisihnya $n\to\infty$. Notasi $\sim$ memang menyatakan rasio menuju satu, bukan galat absolut menuju nol.

## 8. Pembahasan tantangan

**T1.** Di disk interior, diferensiasi per suku sah.

```math
F'(z)=\sum_{n=1}^\infty\frac{z^{n-1}}n
=-\frac{\log(1-z)}z.
```

Log di sini adalah cabang analitik yang diperoleh dengan mengintegrasikan deret geometri dan bernilai nol di $z=0$ untuk $\log(1-z)$. Karena $-\log(1-z)=z+O(z^2)$, nilai terisi di origin ialah $1$.

Untuk $z=x$ real dan $x\uparrow1$, pembilang $-\log(1-x)\to\infty$, sedangkan penyebut menuju satu. Jadi turunan tidak meluas secara kontinu hingga titik batas itu, walaupun $F$ sendiri kontinu di sana.

**T2.** Fungsi pembangkit memenuhi $F(z)=z/(1-z-z^2)$. Definisikan $\alpha=(1+\sqrt5)/2$ dan $\beta=(1-\sqrt5)/2$. Karena $\alpha+\beta=1$ dan $\alpha\beta=-1$,

```math
F(z)=\frac{1}{\alpha-\beta}\left(\frac{1}{1-\alpha z}-\frac{1}{1-\beta z}\right).
```

Koefisien deret geometri memberi

```math
F_n=\frac{\alpha^n-\beta^n}{\sqrt5}.
```

Radius $1/\alpha=(\sqrt5-1)/2$, karena $|\alpha|\gt|\beta|$ dan suku dominan tidak dibatalkan.

**T3.** Selisih fungsi pembangkit polinomial Bernoulli adalah

```math
\frac{ze^{(x+1)z}}{e^z-1}-\frac{ze^{xz}}{e^z-1}=ze^{xz}.
```

Koefisien $z^n/n!$ ruas kanan adalah $n x^{n-1}$. Untuk $n=r+1$, jumlahkan selisih pada $x=0,1,\ldots,m-1$.

```math
\sum_{k=0}^{m-1}k^r=\frac{B_{r+1}(m)-B_{r+1}(0)}{r+1}.
```

Dengan cara ini formula jumlah pangkat diperoleh dari identitas polinomial, bukan asumsi konvergensi ekspansi tak hingga pada titik batas.

**T4.** Dari D5,

```math
\frac{4^n(n!)^2}{(2n)!\sqrt n}
=\frac{4^n}{\binom{2n}{n}\sqrt n}\to\sqrt\pi.
```

Hasil tersebut sesuai dengan normalisasi Wallis yang dipakai dalam pembuktian konstanta Stirling. Limit suatu barisan, bila ada, unik; ketidaksesuaian menandakan kesalahan di salah satu langkah, bukan adanya dua limit benar.

## 9. Gerbang penguasaan dan sumber

Lulus bila pembaca mampu menjelaskan domain konvergensi, operasi interior, cabang logaritma, koefisien fungsi pembangkit, pembuktian identitas Bernoulli dan perbedaan galat absolut dari asimtotik relatif.

Rujukan: Spivak, *Calculus*, edisi keempat, Ch27 hlm.555–578; Courant–Robbins, *What Is Mathematics?*, edisi kedua, VIII Supplement §§2–3 hlm.469–482. Keluarga soal mencakup deret kompleks, cabang, fungsi pembangkit, bilangan Bernoulli, Euler–Maclaurin dan normalisasi Stirling. Seluruh soal dan solusi disusun orisinal.
