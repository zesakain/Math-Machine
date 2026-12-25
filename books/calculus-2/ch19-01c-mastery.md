# Bab 19.1 C — Evaluasi bilangan kompleks dan fungsi yang terdiferensialkan

Dalam bab ini, kita beralih dari operasi bilangan kompleks menuju analisis fungsi pada bidang kompleks. Ada dua perbedaan yang perlu dijaga: keberadaan akar tidak menjamin adanya pilihan akar yang kontinu, dan keberadaan turunan parsial tidak menjamin adanya turunan kompleks.

## 1. Petunjuk

Kerjakan setiap kelompok tanpa melihat pembahasan terlebih dahulu. Untuk limit dan turunan kompleks, periksa apakah kesimpulan berlaku untuk semua arah pendekatan. Untuk pemilihan cabang akar, nyatakan domainnya.

## 2. Soal utama

### A — Medan kompleks dan akar polinomial

**A1.** Hitung $(2+3i)(4-i)$ dan $(2+3i)^{-1}$.

**A2.** Tentukan ketiga akar kubik dari $8i$ dalam bentuk polar.

**A3.** Tentukan semua akar kesatuan pangkat enam dan pilih yang primitif, yaitu memiliki orde tepat enam.

**A4.** Tentukan lokasi geometris titik $z$ yang memenuhi $|z-2|=|z+2i|$.

**A5.** Gunakan substitusi Cardano untuk menyelesaikan $x^3-6x-4=0$. Pastikan hasil kali kedua bilangan yang dipilih memenuhi syarat pembatalan suku linear.

**A6.** Susun polinomial monik berkoefisien real berderajat empat dengan akar $2+i$ dan $-1+2i$.

### B — Limit, kekontinuan dan cabang

**B1.** Buktikan bahwa $z^2$ kontinu pada setiap $z_0\in\mathbb C$.

**B2.** Tunjukkan bahwa $\bar z/z$ tidak memiliki limit saat $z\to0$.

**B3.** Buktikan bahwa fungsi $z\mapsto |z|$ kontinu menggunakan ketaksamaan segitiga.

**B4.** Pada bidang tanpa sumbu real nonpositif, pilih akar kuadrat yang mempunyai bagian real positif. Berapa nilainya pada $z=4i$?

**B5.** Jelaskan mengapa pilihan akar kubik yang kontinu tidak dapat didefinisikan pada seluruh lingkaran satuan.

**B6.** Tentukan maksimum dan minimum $|z+1|$ pada disk tertutup $|z|\le2$.

### C — Teorema dasar aljabar

**C1.** Buktikan fungsi modulus polinomial $p(z)=3z^4+z+7$ semakin besar tanpa batas ketika $|z|\to\infty$.

**C2.** Tentukan sebuah disk tertutup yang di dalamnya terdapat titik minimum global $|p(z)|$ dari C1.

**C3.** Pada titik $a$, misalkan $p(a+h)=p(a)+ch^k+O(h^{k+1})$ dengan $p(a)c\ne0$. Pilih sudut $h$ sehingga $ch^k/p(a)$ real negatif.

**C4.** Tuliskan $x^4+6x^2+13$ sebagai jumlah dua kuadrat polinomial real.

**C5.** Buktikan bahwa polinomial real yang selalu nonnegatif dan bukan nol mempunyai setiap akar real dengan multiplicity genap.

**C6.** Akar $p$ berada pada disk $|z|\le1$. Dengan teorema Gauss–Lucas, di mana semua akar $p'$ berada? Jelaskan kondisi saat $p'$ merupakan polinomial konstan.

### D — Turunan kompleks

**D1.** Hitung turunan $f(z)=z^3$ langsung dari definisi limit.

**D2.** Buktikan $f(z)=\bar z$ tidak terdiferensialkan kompleks pada titik mana pun.

**D3.** Periksa persamaan Cauchy–Riemann untuk $f(x+iy)=(x^2-y^2)+i(2xy)$.

**D4.** Tentukan titik-titik tempat $f(z)=|z|^2$ memiliki turunan kompleks, beserta nilainya.

**D5.** Hitung turunan $g(z)=1/(z^2+1)$ dan nyatakan domainnya.

**D6.** Berikan fungsi yang turunannya nol di seluruh domain terbuka tetapi tidak konstan pada domain tersebut. Mengapa hal ini tidak berlawanan dengan teorema turunan nol?

## 3. Tantangan opsional

**T1.** Akar kubik $z^3=q$ dapat dipilih secara kontinu pada bidang yang dibuang suatu ray dari titik nol. Rancang pilihan pada bidang tanpa ray real nonpositif, lalu buktikan pilihan ini memang kontinu. Bandingkan dengan soal B5.

**T2.** Lengkapi bukti teorema dasar aljabar: gunakan keberadaan minimum global $|p|$, lalu C3 untuk menunjukkan minimum tidak mungkin positif. Berikan alasan bahwa suku galat tidak membatalkan penurunan modulus.

**T3.** Buktikan Gauss–Lucas dengan logaritmik turunan, menggunakan fakta bahwa untuk titik di luar convex hull terdapat garis yang memisahkannya dari semua akar.

**T4.** Definisikan $f(0)=0$ dan untuk $z=x+iy\ne0$,

```math
f(z)=\frac{x^3+i y^3}{x^2+y^2}.
```

Buktikan bahwa persamaan Cauchy–Riemann berlaku di origin, tetapi turunan kompleks di origin tidak ada.

## 4. Pembahasan A

**A1.** Kalikan dengan aturan $i^2=-1$.

```math
(2+3i)(4-i)=8-2i+12i-3i^2=11+10i.
```

Untuk invers, gunakan konjugat.

```math
\frac1{2+3i}=\frac{2-3i}{4+9}=\frac{2-3i}{13}.
```

**A2.** Bilangan $8i$ memiliki modulus $8$ dan argumen $\pi/2$. Modulus setiap akar adalah $2$.

```math
z_k=2\left(\cos\left(\frac{\pi}{6}+\frac{2k\pi}{3}\right)+i\sin\left(\frac{\pi}{6}+\frac{2k\pi}{3}\right)\right),\quad k=0,1,2.
```

Ketiganya berbeda. Pangkat tiga masing-masing mengembalikan modulus $8$ dan argumen yang sama modulo $2\pi$.

**A3.** Akar kesatuan ialah $e^{ik\pi/3}$ untuk $k=0,1,2,3,4,5$. Orde akar tersebut adalah $6/\gcd(k,6)$. Jadi akar primitif tepat yang memiliki $k=1,5$.

**A4.** Tulis $z=x+iy$. Kuadratkan kedua modulus yang memang nonnegatif.

```math
(x-2)^2+y^2=x^2+(y+2)^2.
```

Sederhanakan menjadi $-4x=4y$. Lokasinya garis $y=-x$, yaitu pembagi tegak lurus ruas dari $(2,0)$ ke $(0,-2)$.

**A5.** Substitusi $x=u+v$ menghasilkan

```math
x^3-6x-4=u^3+v^3-4+(3uv-6)(u+v).
```

Ambil $uv=2$ dan $u^3+v^3=4$. Bilangan $U=u^3,V=v^3$ memenuhi $U+V=4$ dan $UV=8$. Jadi $U,V=2\pm2i$.

Salah satu cara memilih akar adalah menggunakan $u=\sqrt2 e^{i\pi/12}$ dan $v=\sqrt2 e^{-i\pi/12}$. Keduanya memenuhi pasangan syarat. Akar lainnya muncul dengan mengganti $u$ menjadi $\omega u$ dan $v$ menjadi $\omega^{-1}v$, dengan $\omega=e^{2\pi i/3}$.

```math
x_k=2\sqrt2\cos\left(\frac{\pi}{12}+\frac{2k\pi}{3}\right),\quad k=0,1,2.
```

Bentuk alternatif melalui faktorisasi adalah $-2,1+\sqrt3,1-\sqrt3$. Ketiganya sama dengan hasil trigonometrik tersebut. Jangan memilih cabang akar $u,v$ secara bebas karena hasil kali dapat berubah.

**A6.** Dua akar lain harus merupakan konjugat dari kedua akar yang diketahui.

```math
p(x)=((x-2)^2+1)((x+1)^2+4)
=(x^2-4x+5)(x^2+2x+5).
```

Perkalian memberi $p(x)=x^4-2x^3+2x^2-10x+25$.

## 5. Pembahasan B

**B1.** Gunakan selisih kuadrat.

```math
|z^2-z_0^2|=|z-z_0|\,|z+z_0|.
```

Ketika $|z-z_0|\lt1$, faktor kedua paling besar $1+2|z_0|$. Maka hasil kali menuju nol. Ini membuktikan kekontinuan untuk setiap arah pendekatan.

**B2.** Pada garis real, $z=t$ dengan $t\ne0$, sehingga $\bar z/z=1$. Pada garis imajiner, $z=it$, sehingga $\bar z/z=-1$. Kedua hasil berbeda. Syarat semua arah pendekatan gagal.

**B3.** Ketaksamaan segitiga memberikan $|z|\le |z-w|+|w|$ dan $|w|\le |z-w|+|z|$. Gabungkan:

```math
\big||z|-|w|\big|\le |z-w|.
```

Jika $z\to w$, ruas kanan menuju nol.

**B4.** Argumen pada domain tersebut dipilih dalam $(-\pi,\pi)$. Untuk $z=4i$, argumennya $\pi/2$. Akar dengan bagian real positif adalah

```math
2e^{i\pi/4}=\sqrt2+i\sqrt2.
```

**B5.** Misalkan $g(e^{it})^3=e^{it}$. Fungsi $g(e^{it})e^{-it/3}$ kontinu pada $[0,2\pi]$ dan nilainya hanya tiga akar kesatuan pangkat tiga. Karena interval terhubung dan himpunan tiga titik terpisah, fungsi itu harus konstan. Akibatnya

```math
g(e^{2\pi i})=e^{2\pi i/3}g(1)\ne g(1).
```

Padahal $e^{2\pi i}=1$. Kontradiksi ini membuktikan ketidakmungkinan cabang kontinu global, bukan ketidakadaan akar.

**B6.** Titik $-1$ termasuk dalam disk, sehingga minimum $0$ tercapai di sana. Dengan ketaksamaan segitiga, $|z+1|\le3$; nilai $3$ tercapai di $z=2$.

## 6. Pembahasan C

**C1.** Ketaksamaan segitiga terbalik memberi

```math
|3z^4+z+7|\ge3|z|^4-|z|-7.
```

Ruas kanan menuju tak hingga ketika $|z|\to\infty$.

**C2.** Nilai di origin ialah $7$. Untuk $r=|z|\ge2$, diperoleh $3r^4-r-7\ge39\gt7$ karena $3r^4-r$ meningkat untuk $r\ge2$. Jadi minimum global dicapai dalam disk $|z|\le2$. Disk tertutup dan terbatas ini kompak; kekontinuan modulus menjamin minimum.

**C3.** Tulis $c/p(a)=\rho e^{i\theta}$ dengan $\rho\gt0$. Pilih $h=re^{i(\pi-\theta)/k}$. Maka

```math
\frac{ch^k}{p(a)}=-\rho r^k.
```

Sudut ini dipilih agar suku pertama sesudah konstanta mengurangi modulus.

**C4.** Lengkapi kuadrat.

```math
x^4+6x^2+13=(x^2+3)^2+2^2.
```

Tidak perlu mencari akar kompleks satu per satu pada contoh ini.

**C5.** Misalkan $p(x)=(x-a)^m q(x)$ dengan $q(a)\ne0$. Kontinuitas $q$ membuat tandanya tetap dekat $a$. Jika $m$ ganjil, faktor $(x-a)^m$ berganti tanda ketika melintasi $a$. Polinomial akan negatif pada salah satu sisi. Karena itu $m$ harus genap.

**C6.** Convex hull dari akar-akar $p$ berada dalam disk satuan, sebab disk tersebut konveks. Gauss–Lucas menempatkan semua akar $p'$ di hull tersebut. Jika $p$ berderajat satu, $p'$ adalah konstanta bukan nol dan tidak mempunyai akar. Jika $p$ konstanta, $p'=0$ identik; pernyataan Gauss–Lucas mensyaratkan $p$ tidak konstan.

## 7. Pembahasan D

**D1.** Untuk $h\ne0$,

```math
\frac{(z+h)^3-z^3}{h}=3z^2+3zh+h^2.
```

Saat $h\to0$ dalam bidang kompleks, dua suku terakhir menuju nol. Maka $f'(z)=3z^2$.

**D2.** Selisih fungsi memenuhi $f(z+h)-f(z)=\bar h$. Hasil bagi $\bar h/h$ adalah $1$ pada arah real dan $-1$ pada arah imajiner. Limit tidak ada untuk titik dasar mana pun.

**D3.** Dengan $u=x^2-y^2,v=2xy$, hitung

```math
u_x=2x=v_y,\qquad u_y=-2y=-v_x.
```

Karena kedua komponen polinomial, turunan total real ada dan persamaan Cauchy–Riemann cukup. Turunan kompleks ialah $u_x+i v_x=2x+2iy=2z$.

**D4.** Untuk $f(x+iy)=x^2+y^2$, komponen imajiner nol. Kondisi Cauchy–Riemann meminta $2x=0$ dan $2y=0$. Pada origin periksa langsung:

```math
\left|\frac{|h|^2}{h}\right|=|h|\to0.
```

Turunan hanya ada di origin dan nilainya nol.

**D5.** Domain $\mathbb C\setminus\{i,-i\}$. Aturan rantai dan invers menghasilkan

```math
g'(z)=-\frac{2z}{(z^2+1)^2}.
```

Turunan tidak diperluas melalui pole hanya dengan menyederhanakan ekspresi.

**D6.** Ambil domain gabungan dua disk terpisah $U=\{|z|\lt1\}\cup\{|z-4|\lt1\}$. Tetapkan $f=0$ pada disk pertama dan $f=1$ pada disk kedua. Fungsi konstan secara lokal sehingga turunannya nol di semua titik domain. Teorema turunan nol menjadi fungsi konstan global membutuhkan domain terhubung.

## 8. Pembahasan tantangan

**T1.** Pada bidang tanpa ray real nonpositif, argumen utama $\operatorname{Arg}z$ dapat dipilih kontinu dalam $(-\pi,\pi)$. Modulus juga kontinu dan positif. Definisikan

```math
g(z)=|z|^{1/3}\left(\cos\frac{\operatorname{Arg}z}{3}+i\sin\frac{\operatorname{Arg}z}{3}\right).
```

Fungsi komposisi tersebut kontinu, dan rumus De Moivre memberi $g(z)^3=z$. Tidak ada kontradiksi dengan B5: domain ini tidak mengandung seluruh lingkaran satuan yang melintasi ray terbuang.

**T2.** Untuk polinomial tak konstan, koefisien utama memberi pertumbuhan $|p(z)|\to\infty$. Maka minimum global dicapai di titik $a$. Jika $p(a)\ne0$, ambil $k\ge1$ terkecil dengan koefisien $c$ tidak nol dalam ekspansi polinomial di sekitar $a$.

Pilih $h$ seperti C3 sehingga

```math
\frac{p(a+h)}{p(a)}=1-\rho r^k+R(r),\qquad |R(r)|\le C r^{k+1}.
```

Untuk $r$ cukup kecil, $0\lt\rho r^k\lt1$ dan $Cr\lt\rho/2$. Dengan demikian

```math
\left|\frac{p(a+h)}{p(a)}\right|
\le 1-\rho r^k+Cr^{k+1}
\le1-\frac{\rho r^k}{2}\lt1.
```

Ini bertentangan dengan sifat minimum. Jadi $p(a)=0$, yang membuktikan keberadaan akar. Pembagian polinomial berulang memberi faktorisasi penuh.

**T3.** Tulis polinomial sebagai $p(z)=c\prod_{j=1}^n(z-a_j)$, dengan akar berulang dicatat sesuai multiplicity. Untuk $z$ bukan akar,

```math
\frac{p'(z)}{p(z)}=\sum_{j=1}^n\frac1{z-a_j}.
```

Jika $z$ di luar convex hull akar, ada arah unit $w$ dengan $\operatorname{Re}(\bar w(z-a_j))\gt0$ bagi semua $j$. Tetapkan $b_j=\bar w(z-a_j)$. Karena $\operatorname{Re}b_j\gt0$, maka

```math
\operatorname{Re}(1/b_j)=\frac{\operatorname{Re}b_j}{|b_j|^2}\gt0.
```

Tetapi $w/(z-a_j)=1/b_j$. Maka bagian real dari $w p'(z)/p(z)$ positif, sehingga $p'(z)\ne0$. Sebaliknya, titik yang merupakan akar polinomial sendiri sudah ada di dalam hull. Seluruh akar $p'$ harus berada di hull.

**T4.** Pada sumbu real, $f(t)=t$ sehingga $u_x(0)=1$ dan $v_x(0)=0$. Pada sumbu imajiner, $f(it)=it$ sehingga $u_y(0)=0$ dan $v_y(0)=1$. Persamaan Cauchy–Riemann terpenuhi.

Namun untuk $h=t+it$,

```math
f(h)=\frac{t^3+it^3}{2t^2}=\frac{h}{2}.
```

Hasil bagi $f(h)/h$ bernilai $1/2$ pada diagonal, tetapi $1$ pada sumbu real. Jadi turunan kompleks tidak ada. Syarat terdiferensialkan total secara real yang diperlukan bagi kecukupan Cauchy–Riemann juga tidak terpenuhi.

## 9. Gerbang penguasaan dan sumber

Lulus bila pembaca dapat membedakan pilihan akar aljabar dari cabang kontinu, membuktikan limit dengan semua arah pendekatan, menjelaskan bukti minimum modulus, serta melakukan uji Cauchy–Riemann tanpa melupakan hipotesis turunan total.

Rujukan akademik: Michael Spivak, *Calculus*, edisi keempat, Ch25–26 hlm.526–554. Bab PC10 telah memberi dasar bilangan kompleks dan bentuk polar. Materi ini melanjutkannya dengan pembuktian teorema dasar aljabar, cabang akar dan turunan kompleks. Seluruh soal dan pembahasan di sini disusun orisinal.
