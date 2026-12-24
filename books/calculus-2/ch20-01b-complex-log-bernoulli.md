# Bab 20.1 B — Logaritma kompleks, Bernoulli dan rumus penjumlahan

**Unit:** CII20.06–10. **Prasyarat:** deret pangkat kompleks, eksponensial, Euler, perkalian Cauchy, limit seragam lokal, integral, rumus Wallis.

Satu deret yang telah didefinisikan secara sah dapat menghasilkan berbagai identitas. Tetapi operasi simbolik baru boleh dipakai setelah kita mengetahui domain, cabang, dan alasan konvergensinya.

Di sini kita akan bergerak dari logaritma kompleks yang memiliki banyak nilai menuju bilangan Bernoulli, lalu memahami bagaimana Bernoulli memungkinkan kita menghubungkan jumlah diskret dan integral kontinu. Akhirnya kita akan membuktikan aproksimasi faktorial dengan konstanta yang benar dan galat yang dapat dikendalikan.

## Logaritma kompleks, cabang dan pangkat (CII20.06)

### Eksponensial dan persamaan inversnya

Bab sebelumnya mendefinisikan eksponensial kompleks melalui deret absolut:

```math
\exp z=\sum_{n=0}^{\infty}\frac{z^n}{n!}.
```

Perkalian Cauchy membuktikan $\exp(z+w)=\exp z\exp w$, dan pemisahan suku genap serta ganjil membuktikan identitas Euler. Untuk $z=x+iy$ dengan $x,y$ real,

```math
e^{x+iy}=e^x(\cos y+i\sin y),\qquad |e^{x+iy}|=e^x\gt 0.
```

Jadi eksponensial kompleks tidak pernah nol. Tetapi eksponensial tidak injektif: $e^{z+2\pi i}=e^z$.

Untuk $a\ne0$, tuliskan $a=r(\cos\theta+i\sin\theta)$, $r\gt 0$. Semua solusi $e^w=a$ adalah

```math
w=\ln r+i(\theta+2k\pi),\quad k\in\mathbb Z.
```

Sebab modulus menentukan bagian real $w=\ln r$, sementara sudut menentukan bagian imajiner modulo $2\pi$. Jadi eksponensial kompleks surjektif ke $\mathbb C\setminus\{0\}$, bukan ke seluruh bidang.

Kumpulan semua nilai tersebut disebut logaritma kompleks multivalued dari $a$. Dalam bab ini kita gunakan

```math
\log a=\{\ln|a|+i(\theta+2k\pi):k\in\mathbb Z\},
```

sedangkan $\ln r$ untuk $r\gt 0$ adalah logaritma real tunggal. Notasi *Log* akan digunakan untuk cabang utama pada domain yang cocok.

**Contoh.** Logaritma $-2$ adalah $\ln2+(2k+1)\pi i$. Logaritma $2i$ adalah $\ln2+i(\pi/2+2k\pi)$. Nol tidak mempunyai logaritma kompleks, karena tidak dicapai eksponensial.

### Cabang kontinu dan turunan

Pada bidang terpotong $D=\mathbb C\setminus(-\infty,0]$, argumen utama $\Theta(z)\in(-\pi,\pi)$ kontinu, sebagaimana dibuktikan pada bab sebelumnya. Definisikan

```math
\operatorname{Log}z=\ln|z|+i\Theta(z).
```

Maka $\exp(\operatorname{Log}z)=z$. Fungsi ini kontinu pada $D$. Tidak berarti cabang itu kontinu di seluruh bidang tak nol; ketika menyeberang sumbu real negatif, argumennya melompat sebesar $2\pi$.

Andaikan ada logaritma kontinu $L$ pada seluruh lingkaran satuan yang memenuhi $e^{L(z)}=z$. Karena $|e^{L(z)}|=1$, $\operatorname{Re}L(z)=0$. Maka $\operatorname{Im}L(z)$ merupakan argumen kontinu pada seluruh lingkaran, yang telah kita buktikan mustahil. Jadi tidak ada logaritma kontinu global pada $\mathbb C\setminus\{0\}$.

Turunan cabang log lokal dapat dibuktikan tanpa mengandaikan teorema fungsi invers kompleks. Karena $L$ kontinu, saat $h\to0$ kita punya $u=L(z+h)-L(z)\to0$. Persamaan eksponensial memberi

```math
e^u=\frac{z+h}{z},\qquad e^u-1=\frac{h}{z}.
```

Dari deret eksponensial, $(e^u-1)/u\to1$. Bila $h\ne0$ maka $u\ne0$, sehingga

```math
\frac{L(z+h)-L(z)}h
=\frac1z\,\frac{u}{e^u-1}\longrightarrow\frac1z.
```

Jadi setiap cabang kontinu logaritma pada domain terbuka memiliki turunan $1/z$. Cabang diferensiabel tidak hanya pilihan simbol; kontinuitas yang dipilih membuat hasil bagi limit sah.

Di dekat satu, kita juga dapat mengembangkan cabang ini. Untuk $|w|\lt 1$, deret $P(w)=\sum_{n\geq1}(-1)^{n-1}w^n/n$ mempunyai turunan $1/(1+w)$ dari geometri dan nilai $P(0)=0$. Fungsi $\operatorname{Log}(1+w)$ memiliki turunan sama pada cakram tersebut dan nilai yang sama di nol. Selisih keduanya mempunyai turunan kompleks nol; restriksi sepanjang segmen dari nol menunjukkan ia konstan (gunakan aturan rantai real). Maka

```math
\operatorname{Log}(1+w)=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}w^n}{n},\qquad |w|\lt 1.
```

Kita tidak menganggap kesamaan fungsi hanya dari kesamaan bentuk koefisien. Turunan dan nilai awal membuktikan identitas di cakram.

### Pangkat sebagai himpunan nilai

Untuk $a\ne0$ dan $b\in\mathbb C$, definisikan **himpunan nilai** pangkat kompleks

```math
a^b=\{\exp(bL):L\in\log a\}.
```

Dengan satu logaritma tetap $L_0$, semua nilai berbentuk

```math
\exp(bL_0)\exp(2\pi i k b),\quad k\in\mathbb Z.
```

Ini bukan selalu satu bilangan. Aturan untuk eksponen nol memberi himpunan $\{1\}$ saat basis tak nol. Basis nol memerlukan definisi khusus dalam konteks tertentu dan tidak dicakup oleh rumus logaritma ini.

Jika $b=m$ bilangan bulat, $\exp(2\pi ikm)=1$, sehingga semua nilai sama dan cocok dengan pangkat biasa.

Jika $b=m/n$ rasional dalam bentuk sederhana, $n\gt 0$, faktor tambahan merupakan $n$ akar kesatuan berbeda. Nilai-nilai persis pangkat ke-$m$ dari akar pangkat ke-$n$ basis. Untuk $m$ negatif, invers sah karena semua akar basis nonnol.

Jika $b$ real irasional, setiap faktor tambahan berbeda: kesamaan untuk dua indeks berarti $(k-j)b$ bilangan bulat, yang mustahil. Jadi ada tak hingga banyak nilai berbeda dengan modulus sama.

Jika $b=s+it$ dengan $t\ne0$, modulus faktor tambahan adalah $e^{-2\pi kt}$, berbeda untuk indeks berbeda. Lagi-lagi ada tak hingga banyak nilai, kini bahkan dengan modulus yang bervariasi.

**Contoh 1.** Semua nilai $(-1)^{1/2}$ adalah $\{i,-i\}$ sebagaimana akar kuadrat biasa.

**Contoh 2.** Semua nilai $i^i$:

```math
i^i=\{\exp(i\cdot i(\pi/2+2k\pi)):k\in\mathbb Z\}
=\{e^{-\pi/2-2k\pi}:k\in\mathbb Z\}.
```

Menariknya, semua hasil berupa bilangan real positif, tetapi bukan satu nilai.

### Aturan pangkat: mana yang masih aman?

Untuk suatu logaritma tetap $L$ dari basis $a$, berlaku $\exp(bL)\exp(cL)=\exp((b+c)L)$ karena eksponensial merupakan homomorfisme aditif ke perkalian.

Tetapi bila setiap pangkat bebas memilih cabang, kesamaan himpunan yang kita kenal dari real tidak otomatis berlaku.

Contoh pertama: $a=1$ dan $b=c=1/2$. Di sini $1^{b+c}=\{1\}$, tetapi perkalian bebas dua nilai dari $1^{1/2}=\{1,-1\}$ menghasilkan $\{1,-1\}$. Selalu ada pasangan pilihan konsisten yang memberi hukum pangkat; tidak semua pasangan bebas konsisten.

Contoh kedua: $a=1,b=c=i$. Pangkat langsung $1^{i\cdot i}=1^{-1}=\{1\}$. Sementara $1^i=\{e^{-2\pi k}:k\in\mathbb Z\}$. Untuk satu unsur positif $r=e^{-2\pi k}$, semua nilai $r^i$ adalah

```math
\exp(i(-2\pi k+2\pi i j))=e^{-2\pi j}.
```

Maka $(1^i)^i$ adalah himpunan tak hingga, bukan $\{1\}$.

Secara umum semua nilai $a^{bc}$ memang merupakan nilai $(a^b)^c$: untuk logaritma $L$ dari $a$, pilih $w=e^{bL}$ dalam $a^b$, dan $bL$ sebagai salah satu logaritma $w$. Maka $(w)^c$ memuat $e^{cbL}$. Namun mungkin ada nilai tambahan dari logaritma $w$ lainnya. Bahkan mengambil irisan dengan $(a^c)^b$ tidak selalu memulihkan kesamaan; contoh $a=1,b=c=i$ menunjukkan kedua himpunan tersarang sama-sama lebih besar.

### Logaritma dan arctangen

Untuk $x$ real, titik $x+i$ selalu berada di setengah bidang atas, dan $x-i$ di bawah. Argumen kontinu yang sesuai adalah $\pi/2-\arctan x$ dan negatifnya. Jadi

```math
\begin{aligned}
L_+(x)&=\tfrac12\ln(1+x^2)+i(\pi/2-\arctan x),\\
L_-(x)&=\tfrac12\ln(1+x^2)-i(\pi/2-\arctan x).
\end{aligned}
```

Keduanya benar-benar logaritma dari $x+i$ dan $x-i$ pada seluruh garis real, karena sudutnya berada pada kuadran yang benar.

Dari pecahan parsial,

```math
\frac1{1+x^2}=\frac1{2i}\left(\frac1{x-i}-\frac1{x+i}\right).
```

Maka primitif menggunakan logaritma kontinu adalah $(L_-(x)-L_+(x))/(2i)=\arctan x-\pi/2$, yang berbeda dari $\arctan x$ hanya konstanta.

Pada domain kompleks, rumus arctangen melalui log juga harus memilih cabang dan mengecualikan titik yang membuat log tak terdefinisi. Secara lokal dekat nol, dari $\tan w=z$ diperoleh $e^{2iw}=(1+iz)/(1-iz)$, sehingga

```math
\arctan z=\frac1{2i}\left[\operatorname{Log}(1+iz)-\operatorname{Log}(1-iz)\right]
```

dengan pilihan cabang lokal yang memberi nol di pusat. Kita tidak mengklaim fungsi global pada seluruh bidang.

## Deret trigonometri hingga dan fungsi pembangkit Fibonacci (CII20.07)

### Jumlah eksponensial hingga

Untuk $x$ real dengan $e^{ix}\ne1$ (yakni $x$ bukan kelipatan $2\pi$), hasil geometri hingga:

```math
\sum_{k=1}^n e^{ikx}
=e^{ix}\frac{1-e^{inx}}{1-e^{ix}}.
```

Ubahlah pembilang dan penyebut menggunakan

```math
1-e^{it}=-2i e^{it/2}\sin(t/2).
```

Maka

```math
\sum_{k=1}^n e^{ikx}
=e^{i(n+1)x/2}\frac{\sin(nx/2)}{\sin(x/2)}.
```

Ambil bagian real dan imajiner. Karena rasio sinus real untuk $x$ real,

```math
\begin{aligned}
\sum_{k=1}^n\cos(kx)&=\frac{\sin(nx/2)\cos((n+1)x/2)}{\sin(x/2)},\\
\sum_{k=1}^n\sin(kx)&=\frac{\sin(nx/2)\sin((n+1)x/2)}{\sin(x/2)}.
\end{aligned}
```

Jika $x=2m\pi$, hitung langsung: jumlah kosinus $n$, jumlah sinus nol. Jangan membagi nol pada rumus.

Contoh: jumlah $k=1$ sampai $5$ dari $\cos(k\pi/3)$ sama dengan $-1$, karena enam akar kesatuan memiliki jumlah nol dan akar keenam adalah satu.

Rumus yang sama dapat diperluas sebagai identitas aljabar trigonometri kompleks ketika penyebut tidak nol, tetapi pemisahan bagian real/imajiner di atas secara khusus menggunakan $x$ real. Untuk $x$ kompleks, deduksi identitas sinus/kosinus dengan menjumlahkan atau mengurangkan formula untuk $x$ dan $-x$, bukan menyatakan bagian real $\cos(kx)$.

### Fungsi pembangkit dan radius Fibonacci

Deret pembangkit (*generating function*) mengemas urutan bilangan menjadi koefisien deret pangkat. Ambil $F_0=0,F_1=1,F_{n+2}=F_{n+1}+F_n$.

Dengan $F_n\leq2^{n-1}$ untuk $n\geq1$ (induksi), deret $\sum F_nz^n$ konvergen absolut untuk $|z|\lt 1/2$. Maka manipulasi berikut sah:

```math
G(z)=\sum_{n=0}^{\infty}F_nz^n,\qquad
(1-z-z^2)G(z)=z.
```

Jadi $G(z)=z/(1-z-z^2)$ dekat nol.

Tetapkan $\phi=(1+\sqrt5)/2$ dan $\psi=(1-\sqrt5)/2$. Faktorisasi $1-z-z^2=(1-\phi z)(1-\psi z)$ memberi

```math
G(z)=\frac1{\sqrt5}\left(\frac1{1-\phi z}-\frac1{1-\psi z}\right).
```

Ekspansi geometri dan keunikan koefisien memberikan Binet:

```math
F_n=\frac{\phi^n-\psi^n}{\sqrt5}.
```

Karena $|\psi/\phi|\lt 1$, diperoleh $\lim F_{n+1}/F_n=\phi$ dan uji rasio memberi radius tepat $1/\phi=(\sqrt5-1)/2$. Bahkan di seluruh lingkaran batas, $|F_n z^n|\to1/\sqrt5\ne0$, sehingga deret divergen.

Perhatikan pergeseran indeks: bila memulai $\sum_{n\geq1}F_nz^{n-1}$, pembilang fungsi pembangkit adalah satu; bila memakai pangkat $z^n$ seperti di sini, pembilangnya $z$.

### Bukti konvergensi rasio tanpa Binet

Sebagai latihan epistemologi, bagaimana bila fungsi pembangkit belum ditemukan? Rasio positif $r_n=F_{n+1}/F_n$, $n\geq1$, memenuhi $r_{n+1}=1+1/r_n$. Ia tidak monoton secara keseluruhan: $r_1=1,r_2=2,r_3=3/2$.

Pemetaan $T(r)=1+1/r$ menurun pada $r\gt 0$ dan mempunyai titik tetap $\phi$. Karena $T^2(r)=(2r+1)/(r+1)$ meningkat,

```math
T^2(r)-r=\frac{1+r-r^2}{r+1}.
```

Untuk $0\lt r\lt \phi$, ekspresi positif dan $T^2(r)\lt \phi$; untuk $r\gt \phi$, ekspresi negatif dan $T^2(r)\gt \phi$. Maka dua subsekuens ganjil/genap masing-masing monoton dan dibatasi. Limit keduanya memenuhi persamaan titik tetap $T^2(r)=r$, yang memiliki hanya satu solusi positif $\phi$. Karena kedua subsekuens menuju angka sama, rasio penuh konvergen.

Dua metode independen memberikan hasil sama. Pendekatan rasio menekankan urutan dan kekonvergenan; pendekatan fungsi pembangkit memberi formula koefisien serta radius eksak.

## Bilangan Bernoulli dan identitas deret (CII20.08)

### Fungsi pembangkit eksponensial

Bilangan Bernoulli dinamai dari Jacob Bernoulli, yang mempelajari pola jumlah pangkat bilangan bulat. Kita mendefinisikan $B_n$ melalui deret

```math
\frac{z}{e^z-1}=\sum_{n=0}^\infty B_n\frac{z^n}{n!}.
```

Di $z=0$, ruas kiri mula-mula berbentuk $0/0$; karena $(e^z-1)/z=1+z/2!+\cdots$ mendekati satu, singularitas dapat diisi dengan nilai satu.

Dengan teorema kebalikan deret pangkat lokal, deret fungsi pembangkit ini ada pada radius positif. Nol-nol $e^z-1$ adalah $2k\pi i$; di luar nol pusat, titik terdekat berjarak $2\pi$.

Teorema yang dinyatakan sebelumnya dalam pembahasan analisis kompleks (fungsi holomorf pada cakram sama dengan deret Taylor berpusat di pusat cakram) memberi radius sekurang-kurangnya $2\pi$, karena fungsi rasional eksponensial holomorf pada $|z|\lt 2\pi$ setelah nol diisi. Ia tidak dapat mempunyai radius lebih besar karena fungsi mempunyai kutub nyata di $2\pi i$ (pembilang tak nol di sana, penyebut nol sederhana). Jadi radius tepat $2\pi$.

Di sini kita memakai teorema analitik kompleks tersebut secara terbuka; keberadaan radius kecil sendiri dapat dibuktikan murni dengan perkalian deret lokal, tetapi klaim radius tepat memerlukan alasan tambahan seperti teorema itu.

### Rekurensi rasional

Kalikan deret Bernoulli dengan $e^z-1$. Koefisien pangkat satu memberi $B_0=1$. Untuk $m\geq2$, koefisien $z^m/m!$ harus nol:

```math
\sum_{k=0}^{m-1}\binom mkB_k=0.
```

Dengan $n=m-1$, diperoleh

```math
B_n=-\frac1{n+1}\sum_{k=0}^{n-1}\binom{n+1}{k}B_k,\qquad n\geq1.
```

Induksi menunjukkan setiap $B_n$ rasional. Beberapa nilai dapat dihitung bertahap:

- $1+2B_1=0$, jadi $B_1=-1/2$.
- $1+3B_1+3B_2=0$, jadi $B_2=1/6$.
- $1+4B_1+6B_2+4B_3=0$, jadi $B_3=0$.

Berikutnya $B_4=-1/30$, $B_5=0$, $B_6=1/42$, $B_7=0$, $B_8=-1/30$.

Ada konvensi berbeda yang menetapkan $B_1=+1/2$; seluruh perhitungan di sini menggunakan $-1/2$ dan fungsi pembangkit $z/(e^z-1)$.

### Paritas

Tuliskan $B(z)=z/(e^z-1)$ dengan nilai di nol satu. Perhitungan memberi

```math
B(-z)=\frac{-z}{e^{-z}-1}=\frac{ze^z}{e^z-1}=B(z)+z.
```

Maka $B(z)+z/2$ genap. Keunikan deret Taylor menunjukkan semua koefisien pangkat ganjil dari bentuk genap itu nol. Jadi $B_1=-1/2$ dan $B_n=0$ untuk $n$ ganjil lebih besar dari satu.

### Ekspansi cotangen dan tangen

Bentuk genap bisa ditulis

```math
B(z)+\frac z2=\frac z2\frac{e^{z/2}+e^{-z/2}}{e^{z/2}-e^{-z/2}}.
```

Ganti $z$ dengan $2iw$ dan gunakan identitas Euler:

```math
w\cot w=\sum_{n=0}^\infty (-1)^n\frac{2^{2n}B_{2n}}{(2n)!}w^{2n},\qquad |w|\lt \pi.
```

Di nol, ruas kiri diperluas dengan nilai satu. Radius tepat $\pi$ karena substitusi membagi radius Bernoulli dengan dua; juga ada kutub pada $\pm\pi$.

Identitas trigonometri

```math
\tan w=\cot w-2\cot(2w)
```

berlaku di tempat kedua ruas terdefinisi, dan memiliki isian di titik pusat melalui pembatalan singularitas. Substitusi deret cotangen memberi

```math
\tan w=\sum_{n=1}^\infty (-1)^{n-1}
\frac{2^{2n}(2^{2n}-1)B_{2n}}{(2n)!}w^{2n-1},\qquad |w|\lt \pi/2.
```

Radius tepat $\pi/2$: rumus menghasilkan konvergensi di dalam cakram itu; tangen mempunyai kutub terdekat di $\pi/2$ dan $-\pi/2$, sehingga deret tidak bisa meluas dengan radius lebih besar.

Untuk tiga suku pertama:

```math
w\cot w=1-\frac{w^2}{3}-\frac{w^4}{45}+\cdots,\qquad
\tan w=w+\frac{w^3}{3}+\frac{2w^5}{15}+\cdots.
```

### Polinomial Bernoulli

Definisikan polinomial

```math
B_n(x)=\sum_{k=0}^n\binom nk B_k x^{n-k}.
```

Gunakan huruf $B_n$ tanpa argumen untuk bilangan Bernoulli, dan $B_n(x)$ untuk polinomial. Fungsi pembangkit

```math
\sum_{n=0}^\infty B_n(x)\frac{z^n}{n!}=\frac{z e^{xz}}{e^z-1}.
```

Koefisien dengan variabel $x$ berasal dari perkalian dua deret absolut di cakram $|z|\lt 2\pi$.

Identitas penting:
 

```math
\begin{aligned}
B_n(0)&=B_n,\\
B_n'(x)&=nB_{n-1}(x),\\
B_n(x+1)-B_n(x)&=n x^{n-1}\quad(n\geq1),\\
B_n(1-x)&=(-1)^nB_n(x).
\end{aligned}
```

Identitas turunan diperoleh dari bentuk polinomial. Identitas perbedaan berasal dari selisih dua fungsi pembangkit, yang sama dengan $ze^{xz}$. Refleksi berasal dari mengganti $z$ dengan $-z$ pada fungsi pembangkit. Khususnya $B_n(1)=B_n(0)$ untuk $n\gt 1$, sedangkan $B_1(1)-B_1(0)=1$. Rata-rata $\int_0^1B_n(x)\,dx=0$ untuk $n\geq1$, dari turunan polinomial tingkat berikut dan kesamaan nilai ujungnya.

Beberapa polinomial:
 

```math
B_1(x)=x-\frac12,\qquad
B_2(x)=x^2-x+\frac16,\qquad
B_3(x)=x^3-\frac32x^2+\frac12x.
```

```math
B_4(x)=x^4-2x^3+x^2-\frac1{30}.
```

### Jumlah pangkat dan operator perbedaan hingga

Identitas perbedaan polinomial langsung memberi rumus Faulhaber:

```math
\sum_{k=0}^{N-1}k^p
=\frac{B_{p+1}(N)-B_{p+1}(0)}{p+1},\qquad p\geq1.
```

Buktinya jumlahkan selisih teleskopik $B_{p+1}(k+1)-B_{p+1}(k)=(p+1)k^p$.

Contoh untuk $p=3$ memakai $B_4$:

```math
\sum_{k=0}^{N-1}k^3=\frac{N^4-2N^3+N^2}{4}
=\left(\frac{N(N-1)}2\right)^2.
```

Ada cara menjelaskan rumus penjumlahan secara aljabar lebih umum. Pada ruang polinomial, definisikan operator turunan $D$ dan operator perbedaan $\Delta f(x)=f(x+1)-f(x)$. Taylor polinomial berakhir, sehingga $e^D$ berarti jumlah operator $\sum_{k\geq0}D^k/k!$ yang secara efektif berhingga pada tiap polinomial. Maka $\Delta=e^D-I$.

Dari identitas deret $B(z)(e^z-1)=z$, kita boleh mengganti $z$ dengan operator $D$ pada polinomial karena hanya berhingga banyak turunan nonnol:

```math
Df=\sum_{k\geq0}\frac{B_k}{k!}D^k(\Delta f).
```

Tidak berarti operator $D$ invertibel: konstanta berada dalam kernelnya. Yang telah dibuktikan adalah identitas operator melalui produk deret formal yang berhingga pada setiap polinomial, bukan pembagian operator singular.

Ambil polinomial antiturunan $f$ dari $g$ dan jumlahkan identitas itu untuk $x=a,a+1,\ldots,b-1$ dengan $a,b$ bulat. Selisih teleskopik memberi

```math
\sum_{j=a}^{b-1}g(j)=
\int_a^b g(t)\,dt+
\sum_{k\geq1}\frac{B_k}{k!}\big[g^{(k-1)}(b)-g^{(k-1)}(a)\big].
```

Hanya berhingga banyak suku tak nol. Ini adalah formula penjumlahan eksak untuk polinomial; bagian berikut mengembangkan sisa bagi fungsi yang bukan polinomial.

## Euler–Maclaurin: menghubungkan jumlah diskret dan integral (CII20.09)

### Mengapa perlu rumus baru?

Untuk fungsi halus, jumlah $g(a)+g(a+1)+\cdots+g(b-1)$ sering dekat dengan integral $\int_a^b g(t)\,dt$. Namun integral saja tidak mengetahui bagaimana nilai di ujung interval ditimbang. Koreksi Bernoulli mencatat perbedaan itu.

Rumus Euler–Maclaurin (dinamai menurut Leonhard Euler dan Colin Maclaurin) adalah identitas jumlah dan integral dengan suku koreksi turunan serta sisa yang terukur. Ia bukan pernyataan umum bahwa setiap jumlah mempunyai deret koreksi tak hingga yang konvergen.

### Polinomial periodik Bernoulli

Definisikan bagian pecahan $\{t\}=t-\lfloor t\rfloor\in[0,1)$ dan

```math
\widetilde B_n(t)=B_n(\{t\}).
```

Fungsi ini berperiode satu. Untuk $n\geq2$, ia kontinu pada bilangan bulat karena $B_n(1)=B_n(0)$; untuk $n=1$ terjadi lompatan. Pada setiap interval di antara bilangan bulat,

```math
\frac d{dt}\widetilde B_n(t)=n\widetilde B_{n-1}(t).
```

Rata-rata satu periode adalah nol jika $n\geq1$. Refleksi polinomial memberikan $\widetilde B_n(-t)=(-1)^n\widetilde B_n(t)$ pada titik nonbulat. Untuk $n\geq2$ identitas juga berlaku di titik bulat (khusus ganjil lebih besar dari satu nilainya nol). Untuk $n=1$, definisi di titik bulat memilih nilai $-1/2$; jika ingin fungsi ganjil tepat di titik tersebut, kita dapat mendefinisikan nilainya nol di semua bilangan bulat. Perubahan finit banyak titik dalam interval tidak mengubah integral.

### Bukti mendasar melalui integrasi parsial

Ambil $a\lt b$ bilangan bulat dan fungsi real atau kompleks $g$ kelas $C^m$ pada $[a,b]$. Untuk fungsi kompleks, integral dan turunan diterapkan komponen demi komponen.

Pada setiap $[j,j+1]$, integrasikan $(t-j-1/2)g'(t)$ dengan bagian:

```math
\int_j^{j+1}\left(t-j-\frac12\right)g'(t)\,dt
=\frac{g(j)+g(j+1)}2-\int_j^{j+1}g(t)\,dt.
```

Menjumlahkan memberikan rumus trapezoid dengan sisa orde pertama

```math
\frac{g(a)+g(b)}2+\sum_{j=a+1}^{b-1}g(j)
=\int_a^b g(t)\,dt+\int_a^b\widetilde B_1(t)g'(t)\,dt.
```

Untuk mengubahnya menjadi jumlah setengah terbuka, tambahkan $(g(a)-g(b))/2=B_1[g(b)-g(a)]$ ke kedua sisi.

Sekarang integrasikan dengan bagian suku sisa, memakai $\widetilde B_2'(t)=2\widetilde B_1(t)$ di setiap interval satuan. Karena $\widetilde B_2$ kontinu di ujung-ujung dan bernilai $B_2$ pada bilangan bulat, kontribusi batas interior saling hapus:

```math
\int_a^b\widetilde B_1(t)g'(t)\,dt
=\frac{B_2}{2!}\big[g'(b)-g'(a)\big]
-\frac1{2!}\int_a^b\widetilde B_2(t)g''(t)\,dt.
```

Ulangi $m-1$ kali. Tanda batas yang muncul bergantian, tetapi semua $B_k$ ganjil dengan $k\geq3$ bernilai nol. Karena itu untuk jumlah setengah terbuka berlaku:

```math
\boxed{\displaystyle
\sum_{j=a}^{b-1}g(j)=
\int_a^b g(t)\,dt+
\sum_{k=1}^{m}\frac{B_k}{k!}[g^{(k-1)}(b)-g^{(k-1)}(a)]
+R_m}
```

dengan

```math
R_m=\frac{(-1)^{m+1}}{m!}
\int_a^b \widetilde B_m(t)g^{(m)}(t)\,dt.
```

Bukti induksi ini berlaku untuk setiap bilangan bulat $m\geq1$. Untuk jumlah inklusif $a$ sampai $b$, tambahkan $g(b)$; koreksi ujung orde pertama menjadi $(g(a)+g(b))/2$.

Bila titik awal bukan bilangan bulat dan kita menjumlahkan $x,x+1,\ldots,x+N$, lakukan translasi $t=x+s$ pada rumus untuk $a=0,b=N+1$. Turunan di batas menjadi $x,x+N+1$, dan sisa memakai $\widetilde B_m(t-x)$. Inilah bentuk translasi umum, dengan tanda refleksi yang konsisten dengan sumber R4.

### Batas sisa

Polinomial $B_m$ kontinu pada interval kompak $[0,1]$, jadi $C_m=\max_{0\leq s\leq1}|B_m(s)|$ hingga. Maka

```math
|R_m|\leq \frac{C_m}{m!}\int_a^b |g^{(m)}(t)|\,dt.
```

Jika $g$ polinomial derajat $p$, pilih $m\gt p$ sehingga $g^{(m)}=0$; formula menjadi eksak dan cocok dengan identitas operator sebelumnya.

Untuk fungsi umum, tidak otomatis benar bahwa $R_m\to0$ bila $m\to\infty$ pada interval tetap. Besar turunan dan polinomial Bernoulli dapat meningkat dengan $m$. Rumus selalu sah secara berhingga untuk kelancaran yang diperlukan; kegunaan asimtotik biasanya menganalisis parameter besar dengan orde koreksi ditetapkan, bukan membiarkan orde tak hingga tanpa kontrol.

### Contoh polinomial

Untuk $g(t)=t^2$ pada $[0,N]$ dan jumlah dari nol sampai $N-1$, ambil $m=3$. Turunan tingkat tiga nol.

```math
\sum_{j=0}^{N-1}j^2
=\frac{N^3}{3}-\frac{N^2}{2}+\frac{N}{6}
=\frac{N(N-1)(2N-1)}6.
```

Tanda suku tengah negatif muncul karena konvensi jumlah setengah terbuka, bukan salah hitung.

### Contoh harmonik

Untuk $g(t)=1/t$, interval $[1,N]$, dan jumlah inklusif, ambil $m=2$:

```math
H_N=\ln N+\frac12\left(1+\frac1N\right)
+\frac1{12}\left(1-\frac1{N^2}\right)
-\int_1^N\frac{\widetilde B_2(t)}{t^3}\,dt.
```

Karena $|\widetilde B_2|\leq1/6$, integral tak wajar ke tak hingga konvergen absolut. Jadi terdapat konstanta $\gamma$ dengan

```math
H_N=\ln N+\gamma+\frac1{2N}-\frac1{12N^2}
+\int_N^\infty\frac{\widetilde B_2(t)}{t^3}\,dt.
```

Rumus ini mempunyai pendekatan yang terkait konstanta Euler–Mascheroni $\gamma=\lim(H_N-\ln N)$. Batas sederhana ekor adalah $1/(12N^2)$; perbaikan orde tinggi dapat diperoleh dari orde Euler–Maclaurin lebih besar dan sifat rata-rata nol.

Perhatikan bagaimana jumlah diskret menghasilkan integral, dua koreksi batas, dan sisa terintegrasi yang dapat dipelajari.

## Rumus Stirling kuat dan normalisasi Wallis (CII20.10)

### Tujuan aproksimasi faktorial

Faktorial $n!=1\cdot2\cdots n$ tumbuh sangat cepat. Logaritmanya merupakan jumlah

```math
\ln(n!)=\sum_{k=1}^n\ln k.
```

Bandingkan integral $\int_1^n\ln t\,dt=n\ln n-n+1$. Ketaksamaan integral untuk fungsi monoton memberi pendekatan tingkat pertama $\ln(n!)\sim n\ln n$. Tetapi ini terlalu kasar untuk menduga **rasio** dari $n!$ dan suatu formula eksplisit. Selisih relatif pada logaritma kecil masih dapat menjadi faktor multiplikatif yang besar.

Kata *asimtotik* berasal dari Yunani *asymptotos*, tidak bertemu. Dalam konteks ini $a_n\sim b_n$ berarti $a_n/b_n\to1$, bukan sekadar dua urutan sama-sama membesar.

### Euler–Maclaurin untuk logaritma

Ambil jumlah inklusif dari satu sampai $n$, $g(t)=\ln t$, dan $m=2$. Maka $g'=1/t,\ g''=-1/t^2$. Formula sebelumnya memberi

```math
\begin{aligned}
\ln(n!)
&=n\ln n-n+1+\frac12\ln n
+\frac1{12}\left(\frac1n-1\right)
+\int_1^n\frac{\widetilde B_2(t)}{2t^2}\,dt\\
&=\left(n+\frac12\right)\ln n-n
+\frac{11}{12}+\frac1{12n}
+\int_1^n\frac{\widetilde B_2(t)}{2t^2}\,dt.
\end{aligned}
```

Karena $B_2(s)=s^2-s+1/6$ mempunyai nilai antara $-1/12$ dan $1/6$ pada $[0,1]$, integral tak wajar

```math
I=\int_1^\infty\frac{\widetilde B_2(t)}{2t^2}\,dt
```

konvergen absolut. Tetapkan $C=e^{11/12+I}\gt 0$, sebuah konstanta independen dari $n$. Maka

```math
\ln\frac{n!}{C\,n^{n+1/2}e^{-n}}
=\frac1{12n}-I_n,\qquad
I_n=\int_n^\infty\frac{\widetilde B_2(t)}{2t^2}\,dt.
```

Batas absolut $|I_n|\leq1/(12n)$ sudah cukup menunjukkan $I_n\to0$. Jadi

```math
n!\sim C\,n^{n+1/2}e^{-n}.
```

Namun kita belum mengetahui $C$ numeriknya. Memperoleh konstanta itu adalah bagian penting pembuktian; tidak boleh hanya mencocokkan beberapa nilai faktorial.

### Normalisasi melalui produk Wallis

Produk Wallis telah dibuktikan sebelumnya melalui integral pangkat sinus. Kita dapat memperoleh konsekuensi yang diperlukan secara ringkas.

Tuliskan $J_m=\int_0^{\pi/2}\sin^m t\,dt$. Integrasi parsial memberi $J_m=(m-1)J_{m-2}/m$ untuk $m\geq2$, dengan $J_0=\pi/2,J_1=1$. Definisikan

```math
c_n=\frac{(2n)!}{4^n(n!)^2}
=\frac{1\cdot3\cdots(2n-1)}{2\cdot4\cdots(2n)}.
```

Dari rekurensi,

```math
J_{2n}=\frac\pi2 c_n,\qquad
J_{2n+1}=\frac1{(2n+1)c_n},\qquad
J_{2n-1}=\frac1{2n c_n}.
```

Karena $0\leq\sin t\leq1$, berlaku $J_{2n+1}\leq J_{2n}\leq J_{2n-1}$. Substitusikan bentuk di atas:

```math
\frac{2}{\pi(2n+1)}\leq c_n^2\leq\frac1{\pi n}.
```

Dengan teorema apit, $c_n\sqrt n\to1/\sqrt\pi$.

Di sisi lain, dari rumus asimtotik faktorial dengan konstanta $C$ yang belum diketahui,

```math
c_n\sqrt n=
\frac{(2n)!\sqrt n}{4^n(n!)^2}
\longrightarrow \frac{\sqrt2}{C}.
```

Samakan kedua limit positif: $C=\sqrt{2\pi}$. Dengan demikian

```math
n!\sim \sqrt{2\pi n}\left(\frac ne\right)^n.
```

Inilah rumus Stirling. Kita memperoleh konstanta dari Wallis, bukan memperkirakannya secara empiris. Tidak ada penalaran melingkar: pembuktian Wallis menggunakan integral pangkat sinus, tidak mengasumsikan Stirling.

### Batas galat kuat

Bentuk sebelumnya memberi galat logaritmik eksak

```math
E_n=\ln\frac{n!}{\sqrt{2\pi n}(n/e)^n}
=\frac1{12n}-I_n.
```

Kita ingin membuktikan $0\lt E_n\lt 1/(12n)$, bukan hanya $E_n\to0$.

Bentuk $\widetilde B_2$ mempunyai rata-rata nol dalam setiap sel satuan dan simetri $B_2(1-s)=B_2(s)$. Definisikan untuk $s\in[0,1]$:

```math
A(s)=\int_0^s B_2(t)\,dt=\frac{s^3}{3}-\frac{s^2}{2}+\frac s6
=\frac{s(s-1)(2s-1)}6.
```

Maka $A(0)=A(1/2)=A(1)=0$. Ia positif pada $(0,1/2)$ dan negatif pada $(1/2,1)$. Perpanjang $A$ periodik; ini kontinu karena nilai ujung sama.

Antiturunan berikutnya adalah

```math
P(s)=\int_0^s A(t)\,dt=\frac{s^2(1-s)^2}{12}.
```

Ini positif di interior dan nol pada ujung, sehingga perpanjangan periodiknya juga kontinu.

Integrasikan $I_n$ dengan bagian pada interval $[n,M]$ dengan $M$ bulat, lalu ambil $M\to\infty$. Karena $A'(t)=\widetilde B_2(t)$ di sel dan $A$ nol pada bilangan bulat, serta $P'=A$, $P$ nol pada bilangan bulat:

```math
\begin{aligned}
I_n&=\int_n^\infty\frac{A(t)}{t^3}\,dt\\
&=3\int_n^\infty\frac{P(t)}{t^4}\,dt\gt 0.
\end{aligned}
```

Semua fungsi periodik ini terbatas, sehingga langkah integral tak wajar sah. Ketaksamaan ketat karena $P\gt 0$ di bagian dalam tiap sel. Di sisi lain, $B_2(s)\leq1/6$ di seluruh sel dan ketat di interior, maka

```math
I_n\lt \int_n^\infty\frac{1}{12t^2}\,dt=\frac1{12n}.
```

Jadi

```math
0\lt E_n\lt \frac1{12n}.
```

Eksponensial mempertahankan ketaksamaan real, sehingga untuk bilangan bulat positif $n$,

```math
\boxed{\displaystyle
\sqrt{2\pi n}(n/e)^n\lt n!
\lt \sqrt{2\pi n}(n/e)^n e^{1/(12n)}.}
```

Batas ini menjamin arah galat: formula Stirling dasar selalu kurang dari faktorial sebenarnya untuk $n\geq1$, dan memberi faktor koreksi maksimum.

Kita juga mendapat estimasi lebih tajam dari $P(s)\leq1/192$ (karena $s(1-s)\leq1/4$):

```math
0\lt I_n\leq\frac1{192n^3}.
```

Akibatnya $E_n=1/(12n)+O(n^{-3})$, dengan koreksi negatif yang dibatasi. Batas ini bukan konstanta terbaik, tetapi terbukti langsung.

### Deret asimtotik dengan lebih banyak suku

Untuk orde tetap $m\geq2$, terapkan Euler–Maclaurin pada $\ln t$. Derivatif orde $j\geq1$ adalah

```math
g^{(j)}(t)=(-1)^{j-1}\frac{(j-1)!}{t^j}.
```

Koreksi pada batas $n$ dari $B_k\,g^{(k-1)}(n)/k!$ untuk $k\geq2$ menjadi $B_k/[k(k-1)n^{k-1}]$ karena $B_k$ ganjil tinggi nol. Setelah memisahkan konstanta dan integral ekor (konvergen absolut bila $m\geq2$), serta menentukan konstanta limit yang sama dari Wallis, diperoleh

```math
E_n=\sum_{k=2}^{m}\frac{B_k}{k(k-1)n^{k-1}}
-\frac1m\int_n^\infty\frac{\widetilde B_m(t)}{t^m}\,dt.
```

Tanda minus di ekor berasal dari mengurangkan integral dari $n$ sampai tak hingga setelah menentukan konstanta total; tanda $(-1)^{m+1}$ pada rumus Euler–Maclaurin dibatalkan oleh tanda turunan logaritma.

Untuk $m$ tetap, $|\widetilde B_m|\leq C_m$ memberi sisa absolut paling besar $C_m/[m(m-1)n^{m-1}]$. Memilih orde sedikit lebih tinggi memberi taksiran yang lebih tajam untuk truncation pada suku sebelumnya. Misalnya gunakan $m=6$ dan serap suku orde $n^{-5}$ serta sisa ke dalam $O(n^{-5})$:

```math
E_n=\frac1{12n}-\frac1{360n^3}+O(n^{-5}).
```

Secara umum, suku-suku Bernoulli genap membentuk ekspansi asimtotik. Ini tidak mengklaim bahwa menjumlahkan semua suku pada $n$ tetap akan menghasilkan deret konvergen. Konstanta batas bertambah dengan orde; manfaat diperoleh dengan memilih jumlah suku yang tepat untuk ukuran $n$.

### Contoh besaran galat tanpa menghitung faktorial besar

Misalkan $n=100$. Formula utama $S_n=\sqrt{2\pi n}(n/e)^n$ memiliki $1\lt n!/S_n\lt e^{1/1200}$. Dari geometri deret eksponensial, untuk $0\lt u\lt 1$, $e^u=\sum u^k/k!\lt \sum u^k=1/(1-u)$. Maka $n!/S_n\lt 1200/1199$ dan galat relatif terhadap aproksimasi kurang dari $1/1199$. Kita bisa menilai kualitas aproksimasi tanpa menghitung seluruh faktorial.

Untuk perkiraan lebih tajam, kalikan $S_n$ dengan $e^{1/(12n)}$; rasio terhadap faktorial $e^{I_n}$ yang sangat dekat dengan satu karena $I_n=O(n^{-3})$ (dan aproksimasi baru sedikit lebih besar dari nilai sebenarnya).

### Epistemologi: limit rasio, bukan sekadar skala logaritmik

Rumus $\ln(n!)\sim n\ln n$ adalah informasi skala utama. Rumus Stirling $n!\sim \sqrt{2\pi n}(n/e)^n$ adalah klaim jauh lebih kuat, yang menuntut selisih logaritma menuju nol setelah semua faktor utama termasuk konstanta diperhitungkan. Euler–Maclaurin menyediakan koreksi, dan Wallis menyediakan normalisasi konstanta. Itulah alasan kedua alat diperlukan.

## Latihan bertingkat

### Logaritma dan pangkat kompleks

1. Temukan semua logaritma $-3$.
2. Temukan semua logaritma $1+i$.
3. Tentukan semua logaritma $-2i$.
4. Jelaskan mengapa $\exp$ tidak injektif dan tidak surjektif ke seluruh $\mathbb C$.
5. Selesaikan $e^z=-4$.
6. Hitung semua nilai $(-1)^{1/3}$.
7. Hitung semua nilai $(-8)^{2/3}$.
8. Hitung $1^{1/5}$ sebagai himpunan nilai.
9. Hitung semua nilai $(-i)^i$.
10. Hitung semua nilai $2^i$.
11. Berapa banyak nilai $3^{\sqrt2}$? Apakah modulusnya semua sama?
12. Buktikan cabang logaritma kontinu pada domain terbuka memiliki turunan $1/z$.
13. Beri contoh pilihan pangkat multivalued yang membuat $(a^b)^c\ne a^{bc}$.
14. Pada garis real, hitung $(L_-(1)-L_+(1))/(2i)$ menggunakan cabang di unit .06.
15. Tunjukkan deret lokal $\arctan z$ yang berasal dari dua logaritma di sekitar nol mempunyai suku pertama $z-z^3/3$.

### Jumlah trigonometri dan Fibonacci

16. Hitung $\sum_{k=1}^5\cos(2k\pi/5)$.
17. Hitung $\sum_{k=1}^3\sin(k\pi/2)$.
18. Hitung $\sum_{k=1}^{7}e^{ik\pi/4}$.
19. Deduksi formula $\sum_{k=0}^{n-1}e^{ikx}$ untuk $x\notin2\pi\mathbb Z$.
20. Jelaskan nilai jumlah $\sum_{k=1}^ne^{ikx}$ pada $x=2\pi$.
21. Dari rekurensi Fibonacci, buktikan batas $F_n\leq2^{n-1}$ untuk $n\geq1$.
22. Turunkan $\sum_{n\geq0}F_nz^n=z/(1-z-z^2)$ dekat nol.
23. Tentukan radius $\sum_{n\geq1}F_n z^{n-1}$ dan jelaskan titik batasnya.
24. Buktikan rasio Fibonacci ganjil meningkat dan genap menurun.
25. Urutan $u_0=1,u_1=4,u_{n+2}=4u_{n+1}-3u_n$. Temukan fungsi pembangkit, formula $u_n$, dan radius.

### Bernoulli

26. Tentukan $B_1,B_2,B_3$ dengan rekurensi.
27. Hitung $B_4$ dari nilai sebelumnya.
28. Hitung $B_6$ menggunakan rekurensi dan paritas.
29. Buktikan $B_n=0$ untuk semua $n$ ganjil lebih besar dari satu.
30. Mengapa radius fungsi pembangkit Bernoulli bukan tak hingga?
31. Hitung suku orde $z^6$ dari $z\cot z$.
32. Hitung koefisien $z^7$ dari $\tan z$.
33. Tulis $B_3(x)$ dan periksa $B_3(1-x)=-B_3(x)$.
34. Hitung $B_4(0),B_4(1),B_4(1/2)$.
35. Evaluasi $\int_0^1 B_3(x)\,dx$ menggunakan turunan polinomial Bernoulli.
36. Buktikan identitas $B_n(x+1)-B_n(x)=nx^{n-1}$.
37. Gunakan Faulhaber untuk $\sum_{k=1}^{N}k^2$.
38. Gunakan Faulhaber untuk $\sum_{k=0}^{N-1}k^4$.

### Euler–Maclaurin

39. Untuk $g(t)=t$, hitung $\sum_{j=2}^{6}g(j)$ menggunakan formula setengah terbuka yang tepat.
40. Untuk $g(t)=t^3$, turunkan jumlah dari $0$ sampai $N-1$ melalui Euler–Maclaurin berhingga.
41. Buktikan identitas satu sel untuk $\int_j^{j+1}(t-j-1/2)g'(t)\,dt$.
42. Buktikan rata-rata $\widetilde B_2$ dalam tiap periode nol dan batas absolutnya $1/6$.
43. Tentukan formula jumlah inklusif dari $a$ sampai $b$ melalui orde dua, beserta sisa.
44. Untuk $g(t)=e^{-t}$, estimasikan batas sisa Euler–Maclaurin orde dua pada $[1,N]$.
45. Hitung $\sum_{j=0}^{N-1}1$ menggunakan formula, dan jelaskan mengapa semua koreksi nol.
46. Untuk $g(t)=t^2$ dan $N=3$, bandingkan integral utama dengan koreksi orde satu dan dua.
47. Tuliskan formula orde dua untuk jumlah $g(x)+g(x+1)+g(x+2)$ dengan $x$ real sebarang.
48. Mengapa kelancaran $C^m$ tidak otomatis menjamin konvergensi deret koreksi tak hingga?

### Stirling

49. Gunakan hasil Euler–Maclaurin untuk menuliskan $\ln(n!)$ dengan integral $\widetilde B_2$ dan konstanta $11/12$.
50. Buktikan integral $\int_1^\infty\widetilde B_2(t)/(2t^2)\,dt$ konvergen absolut.
51. Turunkan ekspresi $J_{2n},J_{2n+1},J_{2n-1}$ dalam koefisien pusat $c_n$.
52. Buktikan $c_n\sqrt n\to1/\sqrt\pi$ dan tentukan konstanta Stirling.
53. Hitung primitif periodik $A(s)$ dan $P(s)$ dari $B_2$ pada satu periode, periksa tanda $P$.
54. Gunakan batas $0\lt E_n\lt 1/(12n)$ untuk memberi batas faktor galat Stirling dasar pada $n=10$ tanpa faktorial.
55. Jelaskan mengapa $\ln(n!)\sim n\ln n$ tidak cukup menyimpulkan rasio Stirling mendekati satu.

## Penyelesaian latihan

### Logaritma dan pangkat

1. $\ln3+i(\pi+2k\pi)$ untuk seluruh $k$ bulat.
2. Modulus $\sqrt2$, argumen $\pi/4$; log $\tfrac12\ln2+i(\pi/4+2k\pi)$.
3. $\ln2+i(-\pi/2+2k\pi)$.
4. Periodik $2\pi i$ sehingga berbeda masukan $z,z+2\pi i$ mempunyai keluaran sama. Modulus $e^{\operatorname{Re}z}\gt 0$, sehingga tidak mencapai nol. Semua nonnol dicapai oleh logaritma yang telah dikonstruksi.
5. $z=\ln4+i(\pi+2k\pi)$.
6. $\operatorname{cis}((\pi+2k\pi)/3)$ untuk $k=0,1,2$, yaitu $1/2\pm i\sqrt3/2$ dan $-1$.
7. Akar kubik $-8$ ialah $1\pm i\sqrt3,-2$, kuadratkan: $-2\pm2i\sqrt3,4$.
8. $\{\operatorname{cis}(2k\pi/5):k=0,\ldots,4\}$.
9. Log $-i$ adalah $i(-\pi/2+2k\pi)$. Pangkat $i$ menghasilkan $e^{\pi/2-2k\pi}$.
10. $\{e^{-2k\pi}\operatorname{cis}(\ln2):k\in\mathbb Z\}$ karena $i(\ln2+2k\pi i)=i\ln2-2k\pi$.
11. Nilai $3^{\sqrt2}\operatorname{cis}(2k\pi\sqrt2)$, tak hingga banyak karena $\sqrt2$ irasional; semua modulus $3^{\sqrt2}$ yang real positif.
12. Untuk cabang $L$, tetapkan $u=L(z+h)-L(z)\to0$. Karena $e^u=(z+h)/z$, $h=z(e^u-1)$. Maka hasil bagi turunan $u/h=(1/z)u/(e^u-1)\to1/z$ melalui deret eksponensial.
13. $a=1,b=c=i$: $(1^i)^i=\{e^{-2k\pi}:k\in\mathbb Z\}$, sementara $1^{i\cdot i}=1^{-1}=\{1\}$.
14. $\arctan(1)-\pi/2=\pi/4-\pi/2=-\pi/4$.
15. $\operatorname{Log}(1+iz)=iz-(iz)^2/2+(iz)^3/3+\cdots$ dan $\operatorname{Log}(1-iz)$ analog. Selisih dua deret menghapus pangkat genap, menyisakan $2iz-2iz^3/3+\cdots$. Bagi $2i$, hasil $z-z^3/3+\cdots$.

### Jumlah dan Fibonacci

16. Ini jumlah bagian real dari lima akar kesatuan, termasuk satu ($k=5$), sehingga nol.
17. $\sin(\pi/2)+\sin\pi+\sin(3\pi/2)=1+0-1=0$.
18. Delapan akar kesatuan berjumlah nol. Mengambil tujuh yang bukan satu menghasilkan $-1$.
19. Perkalian dengan $1-e^{ix}$ meneleskop menjadi $1-e^{inx}$; bagi penyebut nonnol untuk hasil $(1-e^{inx})/(1-e^{ix})$.
20. Setiap suku $e^{ik2\pi}=1$, jumlah $n$; rumus rasio tak dapat disubstitusi langsung.
21. $F_1=1=2^0$, $F_2=1\leq2$. Jika batas untuk dua indeks berurutan berlaku, $F_{n+2}\leq2^n+2^{n-1}\lt 2^{n+1}$, induksi selesai.
22. Deret absolut untuk $|z|\lt 1/2$ dari batas tadi. Dari rekurensi, koefisien pangkat $\geq2$ dalam $(1-z-z^2)G$ nol, konstanta nol, koefisien $z$ satu. Jadi produk sama dengan $z$.
23. $\sum_{n\geq1}F_nz^{n-1}=1/(1-z-z^2)$; uji rasio dari $F_{n+1}/F_n\to\phi$ memberi radius $1/\phi$. Di batas, besar suku $F_n|z|^{n-1}\to\phi/\sqrt5\ne0$, divergen di setiap titik.
24. Rasio $r_n$ mengikuti $T(r)=1+1/r$. $r_1=1\lt \phi$, $r_2=2\gt \phi$. $T^2(r)=(2r+1)/(r+1)$ monoton naik dan memperbesar nilai $r\lt \phi$ tetapi tetap di bawah $\phi$; memperkecil $r\gt \phi$ tetapi tetap di atas $\phi$. Maka dua subsekuens sesuai klaim.
25. Fungsi pembangkit $U(z)=1/(1-4z+3z^2)$, sah lokal karena misalnya $|u_n|\leq7^n$ dengan induksi. Pecahan parsial $U(z)=\frac{3/2}{1-3z}-\frac{1/2}{1-z}$. Maka $u_n=(3^{n+1}-1)/2$. Radius $1/3$; uji rasio atau bentuk pecahan, dengan batas divergen karena suku tidak nol.

### Bernoulli

26. Rekurensi berturut-turut $1+2B_1=0$, $1+3B_1+3B_2=0$, $1+4B_1+6B_2+4B_3=0$. Hasil $-1/2,1/6,0$.
27. $1+5(-1/2)+10(1/6)+5B_4=0$, sehingga $B_4=-1/30$.
28. $1+7B_1+21B_2+35B_3+35B_4+21B_5+7B_6=0$. Substitusi menghasilkan $1-7/2+21/6-35/30=-1/6$, jadi $7B_6=1/6$ dan $B_6=1/42$.
29. $B(-z)=B(z)+z$ sehingga $B(z)+z/2$ genap. Dengan keunikan koefisien, semua pangkat ganjil dari deret genap nol; hanya pangkat satu dari $B$ bisa bersisa $-1/2$.
30. Penyebut $e^z-1$ memiliki nol $z=2\pi i\ne0$ sedangkan pembilang tak nol. Fungsi tidak terbatas saat mendekati titik tersebut; deret dengan radius melampauinya akan memberi fungsi kontinu di titik itu, kontradiksi.
31. Dari $n=3$ pada formula cotangen, $(-1)^3 2^6 B_6/6!=-64/(42\cdot720)=-2/945$.
32. Dari $n=4$, $(-1)^3 2^8(2^8-1)B_8/8!=256\cdot255/(30\cdot40320)=17/315$.
33. $B_3(x)=x^3-3x^2/2+x/2$. Substitusi $1-x$ dan pengumpulan koefisien menghasilkan $-x^3+3x^2/2-x/2=-B_3(x)$.
34. $B_4(0)=B_4(1)=-1/30$. Di setengah, $1/16-1/4+1/4-1/30=7/240$.
35. $B_4'=4B_3$, sehingga integral $(B_4(1)-B_4(0))/4=0$.
36. Fungsi pembangkit selisih adalah $ze^{xz}$. Koefisien $z^n/n!$ di kanan ialah $nx^{n-1}$ untuk $n\geq1$, membuktikan identitas.
37. Jumlah dari satu sampai $N$ sama dengan nol sampai $N$ untuk pangkat dua. Faulhaber memberi $[B_3(N+1)-B_3(0)]/3=N(N+1)(2N+1)/6$.
38. $B_5(x)=x^5-5x^4/2+5x^3/3-x/6$. Maka jumlah $[B_5(N)-B_5(0)]/5=N^5/5-N^4/2+N^3/3-N/30$.

### Euler–Maclaurin

39. Jumlah yang dimaksud $j=2,\ldots,6$ memakai $a=2,b=7$. Integral $(49-4)/2=45/2$, koreksi $B_1(7-2)=-5/2$. Semua beda turunan lebih tinggi nol dan sisa orde dua nol, hasil 20.
40. Ambil $m=4$; integral $N^4/4$, koreksi $-N^3/2$, suku kedua $(3N^2)/12=N^2/4$. Suku ganjil tinggi nol, suku keempat beda turunan ketiga konstan nol, sisa nol. Hasil $N^2(N-1)^2/4$.
41. Integrasi parsial pada $[j,j+1]$: batas $(t-j-1/2)g(t)$ bernilai $g(j+1)/2-(-g(j)/2)$, dikurangi integral $g$.
42. $\int_0^1(s^2-s+1/6)\,ds=1/3-1/2+1/6=0$. Minimum di setengah bernilai $-1/12$, maksimum di kedua ujung $1/6$, sehingga batas absolut $1/6$.
43. Untuk $\sum_{j=a}^b g(j)$, hasil $\int_a^b g+(g(a)+g(b))/2+(g'(b)-g'(a))/12-\frac12\int_a^b\widetilde B_2g''$. Suku terakhir adalah sisa lengkap orde dua.
44. $g''=e^{-t}$, sehingga $|R_2|\leq(1/12)\int_1^N e^{-t}\,dt=(e^{-1}-e^{-N})/12$.
45. Integral dari nol sampai $N$ adalah $N$. Beda nilai fungsi konstanta nol, semua turunan nol; sisa nol. Tepat $N$ suku.
46. Integral $\int_0^3t^2dt=9$. Koreksi pertama $-9/2$, kedua $(6-0)/12=1/2$, jumlah lima, sama dengan $0+1+4$. Dengan $m=3$ sisa nol.
47. Dari translasi interval $[x,x+3]$, hasil $\int_x^{x+3}g-\frac12[g(x+3)-g(x)]+\frac1{12}[g'(x+3)-g'(x)]-\frac12\int_x^{x+3}\widetilde B_2(t-x)g''(t)\,dt$.
48. $C^m$ hanya memastikan turunan tersedia hingga orde terbatas $m$. Bahkan bila semua orde tersedia, $\max|B_m|$ dan norma turunan orde tinggi dapat membesar dengan $m$; tidak ada batas seragam yang memastikan sisa menuju nol. Formula berhingga dan ekspansi asimtotik tidak sama dengan deret koreksi konvergen.

### Stirling

49. $\ln(n!)=(n+1/2)\ln n-n+11/12+1/(12n)+\int_1^n\widetilde B_2(t)/(2t^2)\,dt$.
50. $|\widetilde B_2|\leq1/6$, sehingga modulus integran $\leq1/(12t^2)$; integral pembanding konvergen pada $[1,\infty)$.
51. Dari $J_m=(m-1)J_{m-2}/m$, $J_0=\pi/2,J_1=1$, ekspansi produk memberi $J_{2n}=(\pi/2)c_n$ dan $J_{2n+1}=1/[(2n+1)c_n]$. Menggunakan $J_{2n+1}=2n J_{2n-1}/(2n+1)$, diperoleh $J_{2n-1}=1/(2nc_n)$.
52. Ketaksamaan $J_{2n+1}\leq J_{2n}\leq J_{2n-1}$ menghasilkan $2/[\pi(2n+1)]\leq c_n^2\leq1/(\pi n)$. Apit memberi $c_n\sqrt n\to1/\sqrt\pi$. Jika $n!\sim Cn^{n+1/2}e^{-n}$, masukkan ke $(2n)!\sqrt n/[4^n(n!)^2]$, hanya konstanta $\sqrt2/C$ tersisa. Maka $C=\sqrt{2\pi}$.
53. $A(s)=s^3/3-s^2/2+s/6$; ia nol pada nol dan satu, sehingga perpanjangan periodiknya kontinu. $P(s)=s^4/12-s^3/6+s^2/12=s^2(1-s)^2/12\geq0$, dengan nilai positif di interior dan nol di ujung. Perpanjangan periodik juga kontinu.
54. Dengan $S_{10}=\sqrt{20\pi}(10/e)^{10}$, rasio $10!/S_{10}$ antara satu dan $e^{1/120}$, yang lebih kecil dari $120/119$. Jadi galat relatif terhadap aproksimasi kurang dari $1/119$ atau sekitar $0,84\%$.
55. Rasio logaritma menuju satu hanya menyatakan $\ln(n!)-n\ln n=o(n\ln n)$, yang masih dapat divergen besar. Agar rasio faktorial dan aproksimasi menuju satu, diperlukan selisih logaritma keduanya menuju nol. Suku $-n$, $\tfrac12\ln n$, konstanta $\tfrac12\ln(2\pi)$ dan kontrol ekor diperlukan.

## Evaluasi mandiri

1. Tuliskan semua nilai logaritma $-1+i$ dan semua nilai $(-1+i)^{1/2}$.
2. Buktikan bahwa tidak ada logaritma kontinu pada seluruh lingkaran satuan; beri satu domain yang memiliki cabang kontinu dan buktikan turunannya.
3. Tentukan semua nilai $(-1)^{1+i}$ dan jelaskan perilaku modulusnya.
4. Turunkan rumus jumlah $\sum_{k=1}^n\sin(kx)$ dari geometri eksponensial dan perlakukan penyebut nol.
5. Buktikan rasio Fibonacci konvergen memakai dua subsekuens monoton, dan deduksi radius deret Fibonacci tanpa menduga dari kutub saja.
6. Gunakan fungsi pembangkit Bernoulli untuk membuktikan rekurensi dan paritas; hitung $B_4$ dan $B_6$.
7. Turunkan koefisien hingga pangkat lima dari $\tan z$ menggunakan identitas antara tangen dan cotangen, sertai radius.
8. Dengan integrasi parsial periodik Bernoulli, buktikan Euler–Maclaurin orde dua dan batas sisanya; lanjutkan argumen induksi untuk orde umum.
9. Dapatkan formula eksak $\ln(n!)$, buktikan adanya konstanta Stirling, dan tunjukkan bagaimana Wallis menentukan konstanta itu.
10. Buktikan ketaksamaan kuat $0\lt E_n\lt 1/(12n)$, kemudian gunakan untuk memberikan faktor galat relatif Stirling pada $n=50$.

## Penyelesaian evaluasi

1. Modulus $\sqrt2$ dan argumen $3\pi/4$. Logaritma $\tfrac12\ln2+i(3\pi/4+2k\pi)$. Akar kuadrat $2^{1/4}\operatorname{cis}(3\pi/8)$ dan negatifnya.
2. Jika $L$ kontinu dan $e^{L(z)}=z$ pada lingkaran, $\operatorname{Re}L=0$ dan $\operatorname{Im}L$ argumen kontinu. Komposisi dengan $\operatorname{cis}t$ dikurangi $t$ mengambil nilai di $2\pi\mathbb Z$ dan kontinu pada interval, maka konstan. Titik awal dan akhir sama tetapi nilai argumen dituntut beda $2\pi$, kontradiksi. Bidang tanpa sumbu real negatif mempunyai argumen utama kontinu $\Theta=2\arctan(y/(|z|+x))$, maka $L=\ln|z|+i\Theta$ kontinu. Untuk $u=L(z+h)-L(z)\to0$, $h=z(e^u-1)$, sehingga turunan $(1/z)u/(e^u-1)\to1/z$.
3. Log $-1=i(\pi+2k\pi)$. Kalikan dengan $1+i$ memberi $-(\pi+2k\pi)+i(\pi+2k\pi)$. Eksponen menghasilkan $-e^{-\pi-2k\pi}$, semua real negatif, modulus berbeda dan menuju nol untuk $k\to+\infty$ serta tak terbatas untuk $k\to-\infty$.
4. Untuk $x\notin2\pi\mathbb Z$, jumlah eksponensial $e^{ix}(1-e^{inx})/(1-e^{ix})$. Gunakan $1-e^{it}=-2ie^{it/2}\sin(t/2)$ sehingga hasil $e^{i(n+1)x/2}\sin(nx/2)/\sin(x/2)$. Karena rasio real, bagian imajiner adalah $\sin((n+1)x/2)\sin(nx/2)/\sin(x/2)$. Untuk $x\in2\pi\mathbb Z$, setiap sinus nol.
5. $r_{n+1}=1+1/r_n$ dan $r_1=1\lt \phi\lt 2=r_2$. Peta kuadrat iterasi $T^2(r)=(2r+1)/(r+1)$ monoton naik, selisih terhadap $r$ bertanda $1+r-r^2$, sehingga di bawah $\phi$ subsekuens meningkat dan tetap di bawah; di atas menurun dan tetap di atas. Limit subsekuens positif dan memenuhi $T^2(r)=r$; satu-satunya akar positif $\phi$. Maka rasio penuh konvergen ke $\phi$. Uji rasio deret $\sum F_n z^n$ memberi konvergensi absolut jika $\phi|z|\lt 1$, divergensi jika $\gt 1$, sehingga radius $1/\phi$.
6. Kalikan $\sum B_kz^k/k!$ dengan $e^z-1$; koefisien orde $n+1$ untuk $n\geq1$ nol, memberi $(n+1)B_n=-\sum_{k=0}^{n-1}\binom{n+1}kB_k$. Dari $B(-z)=B(z)+z$ bentuk $B(z)+z/2$ genap, sehingga $B_1=-1/2$, ganjil lebih tinggi nol. Rekurensi memberi $B_2=1/6$, $B_4=-1/30$, $B_6=1/42$ seperti perhitungan bertahap latihan.
7. $z\cot z=1-z^2/3-z^4/45-2z^6/945+\cdots$ dari Bernoulli. Bagi $z$ lalu gunakan $\tan z=\cot z-2\cot(2z)$. Istilah $1/z$ saling hapus. Koefisien $z$ adalah $(-1/3)(1-4)=1$, $z^3$ adalah $(-1/45)(1-16)=1/3$, $z^5$ adalah $(-2/945)(1-64)=2/15$. Berlaku pada $|z|\lt \pi/2$ karena argumen $2z$ harus berada dalam radius $\pi$. Kutub di $\pm\pi/2$ memastikan radius tidak dapat lebih besar.
8. Pada tiap sel integrasi $\widetilde B_1g'$ memberi $(g(j)+g(j+1))/2-\int g$. Jumlahkan, lalu integrasikan dengan bagian memakai $(\widetilde B_2)'=2\widetilde B_1$; nilai batas interior saling hapus karena kontinuitas $\widetilde B_2$, nilai ujung $B_2$. Diperoleh rumus jumlah inklusif $\int g+(g(a)+g(b))/2+(g'(b)-g'(a))/12-\frac12\int\widetilde B_2g''$. Sisa absolut $\leq(1/12)\int|g''|$. Untuk orde umum, ulangi integrasi parsial menggunakan $\widetilde B_{k+1}'=(k+1)\widetilde B_k$. Nilai batas $\widetilde B_{k+1}$ sama pada semua bilangan bulat. Karena Bernoulli ganjil dengan indeks lebih dari satu nol, faktor tanda pada koreksi batas tidak mengubah rumus, dan tanda sisa menjadi $(-1)^{m+1}/m!$ untuk $\int\widetilde B_m g^{(m)}$.
9. Untuk $g=\ln t$, substitusi ke Euler–Maclaurin orde dua memberi $\ln(n!)=(n+1/2)\ln n-n+11/12+1/(12n)+\int_1^n\widetilde B_2(t)/(2t^2)\,dt$. Konvergensi absolut integral hingga tak hingga menghasilkan konstanta $C=e^{11/12+\int_1^\infty\widetilde B_2/(2t^2)}$ sehingga $n!\sim Cn^{n+1/2}e^{-n}$. Dari Wallis atau apit $J_{2n+1}\leq J_{2n}\leq J_{2n-1}$, $\sqrt n(2n)!/[4^n(n!)^2]\to1/\sqrt\pi$. Menggunakan aproksimasi faktorial dalam limit ini memberi $\sqrt2/C$, sehingga $C=\sqrt{2\pi}$.
10. $E_n=1/(12n)-I_n$. Integrasi parsial dua kali pada sel integer, dengan primitif periodik $A(s)=s(s-1)(2s-1)/6$ dan $P(s)=s^2(1-s)^2/12$, keduanya nol di ujung bilangan bulat, memberi $I_n=3\int_n^\infty P(t)/t^4\,dt\gt 0$. Karena $\widetilde B_2(t)\leq1/6$ dengan ketaksamaan ketat di interior sel, $I_n\lt 1/(12n)$. Maka $0\lt E_n\lt 1/(12n)$. Untuk $n=50$, rasio faktorial terhadap Stirling dasar berada antara satu dan $e^{1/600}\lt 600/599$, sehingga galat relatif terhadap aproksimasi lebih kecil dari $1/599$ (sekitar $0,167\%$).

## Referensi dan batas materi

- [R4] Michael Spivak, *Calculus*, edisi keempat, Ch27 hlm. 563–567 (fungsi kompleks dan hambatan analitik), 569–572 latihan 7–15 (eksponensial, log multivalued, pangkat, pecahan parsial arctangen, jumlah trigonometri, Fibonacci), 572–575 latihan 16–17 (Bernoulli, cotangen/tangen, operator perbedaan dan jumlah pangkat), 575–578 latihan 18–19 (polinomial Bernoulli periodik, Euler–Maclaurin, Stirling, sisa dan batas). Bukti Euler–Maclaurin di sini memakai integrasi parsial per sel alih-alih rangkaian sisa Taylor; keduanya memberikan identitas yang sama. Radius pembangkit Bernoulli memakai hasil analitik kompleks yang dinyatakan sebelumnya, tidak diklaim terbukti hanya dari rekurensi. Normalisasi Stirling diberikan dari apit integral Wallis dan batas galat dari dua primitif periodik.
- [R7] Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi 2, Supplement VIII §2–3 hlm. 472–482. Hlm. 472 memberi gambaran skala pertama $\ln n!$; hlm. 477–479 menekankan Euler melalui manipulasi formal belum menjadi pembuktian sampai eksponensial kompleks ditetapkan, serta hubungan radius Taylor dengan singularitas kompleks. Di sini operasi deret kompleks didasarkan pada konvergensi absolut yang telah dibuktikan di unit sebelumnya, dan Wallis digunakan dengan pembuktian integral independen. Pembahasan produk Euler dan zeta sudah ditangani di unit CII13, bukan diduplikasi sebagai unit baru.
- Nama Bernoulli, konvensi $B_1=-1/2$, dan notasi jumlah setengah terbuka dipertahankan konsisten. Hukum pangkat dan klaim konvergensi untuk orde Euler–Maclaurin tak hingga dibatasi dengan hipotesis yang diperlukan. Semua contoh, latihan, serta penyelesaian disusun mandiri.
