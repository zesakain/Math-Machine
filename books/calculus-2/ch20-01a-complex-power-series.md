# Bab 20.1 A — Deret pangkat kompleks dan fungsi elementer

**Cakupan:** CII20.01–05. Prasyarat: bilangan kompleks (Precalculus), konvergensi dan deret real (Bab 9–10), deret pangkat real (Bab 13), aljabar polinom.

**Sumber:** R4, Michael Spivak, *Calculus*, edisi 4 (2008), Bab 27, hlm. 555–572, khususnya Teorema 1–6, soal 1–9, 13–16. R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi 2 (1996), Bab VIII Supplement §3, hlm. 472–482 (audit sumber tim). Uraian, ilustrasi, dan soal latihan berikut disusun baru. Teori logaritma kompleks dan teorema tingkat analisis kompleks tidak dianggap terbukti hanya dengan uraian ini.

## CII20.01 — Barisan dan deret kompleks

### Mengapa kita memperluas domain?

Pada bab deret real, kita melihat bahwa suatu fungsi dapat direpresentasikan oleh deret pangkat pada sebuah interval.

Sekarang bayangkan setiap masukan sebagai titik di bidang, bukan hanya titik pada garis bilangan. Sebuah deret yang kehilangan konvergensi pada bilangan imajiner dapat menjelaskan mengapa deret Taylor real berhenti bekerja meskipun fungsi realnya masih terdefinisi.

Misalnya, fungsi $1/(4+x^2)$ terdefinisi bagi setiap $x$ real. Namun sebagai fungsi kompleks, penyebutnya nol pada $z=\pm2i$.

**Istilah.** Kata *kompleks* berasal dari bahasa Latin *complexus*, sesuatu yang terjalin. Kata *konvergensi* berakar pada *convergere*, bergerak menuju bersama. Dalam matematika, konvergensi bukan sekadar gerak mendekat: kita membutuhkan ukuran jarak, pusat sasaran, dan aturan untuk setiap toleransi.

### Definisi konvergensi

Untuk $z=x+iy$, modulus atau jarak dari nol adalah $|z|=\sqrt{x^2+y^2}$. Jarak antara $z$ dan $w$ ialah $|z-w|$.

Kita mengatakan $z_n\to z$ jika untuk setiap bilangan real $\varepsilon\gt 0$ terdapat bilangan asli $N$ sehingga

```math
n\ge N\implies |z_n-z|\lt \varepsilon.
```

Bayangkan lingkaran terbuka berpusat di $z$ dengan jari-jari $\varepsilon$. Setelah indeks $N$, semua titik barisan harus berada di dalamnya. Indeks $N$ boleh bergantung pada toleransi.

**Teorema koordinat.** Jika $z_n=x_n+iy_n$ dan $z=x+iy$, maka

```math
z_n\to z\quad\Longleftrightarrow\quad x_n\to x,\ y_n\to y.
```

Bukti: gunakan dua arah ketaksamaan.

```math
\max(|x_n-x|,|y_n-y|)\le |z_n-z|
\le |x_n-x|+|y_n-y|.
```

Arah pertama mengikuti dari ketaksamaan kiri. Pada arah kedua, pilih indeks yang membuat masing-masing selisih koordinat kurang dari $\varepsilon/2$.

**Contoh.** $z_n=(-1)^n/n+i(2+1/n^2)\to2i$. Tanda bagian real terus berubah, tetapi ukurannya menuju nol. Bagian imajiner menuju dua.

Barisan Cauchy didefinisikan dengan kondisi

```math
\forall\varepsilon\gt 0\ \exists N:\ m,n\ge N\implies |z_m-z_n|\lt \varepsilon.
```

Nama ini menghormati Augustin-Louis Cauchy (1789–1857). Syarat Cauchy membandingkan sesama anggota ekor, bukan dengan limit yang telah diketahui.

Ketaksamaan koordinat menunjukkan bahwa barisan kompleks Cauchy tepat ketika kedua barisan koordinat Cauchy. Kelengkapan $\mathbb R$ kemudian memberi limit masing-masing koordinat, dan teorema koordinat memberi limit kompleks. Dengan demikian $\mathbb C$ lengkap untuk modulus ini.

### Jumlah parsial dan konvergensi mutlak

Untuk deret $\sum_{n=0}^\infty a_n$, tulis

```math
S_N=\sum_{n=0}^N a_n.
```

Deret konvergen apabila $S_N$ konvergen. Jika $a_n=u_n+iv_n$, deret konvergen tepat ketika kedua deret koordinat konvergen. Jumlahnya diperoleh dengan menjumlahkan koordinat.

Kita menyebut deret konvergen mutlak jika deret real nonnegatif $\sum|a_n|$ konvergen. Karena

```math
|u_n|,|v_n|\le |a_n|\le|u_n|+|v_n|,
```

konvergensi mutlak setara dengan konvergensi mutlak kedua deret koordinat.

Ada juga bukti tanpa memisahkan koordinat. Untuk $m\gt n$,

```math
|S_m-S_n|\le\sum_{k=n+1}^m|a_k|.
```

Ekor kanan dapat dibuat sekecil apa pun. Maka $S_N$ Cauchy, dan kelengkapan memberi jumlah.

**Penataan ulang.** Jika deret mutlak konvergen, ambil $N$ sehingga jumlah modulus di luar $0,\ldots,N$ kurang dari $\varepsilon$. Setiap permutasi indeks akhirnya telah memasukkan semua $0,\ldots,N$. Perbedaan jumlah parsial permutasi dengan jumlah asli adalah ekor yang belum dimasukkan; modulusnya paling besar jumlah modulus ekor asli. Limit sama.

Tanpa konvergensi mutlak, kesimpulan penataan ulang tidak otomatis berlaku.

**Contoh.**

- $\sum (2+i)^n/n!$ mutlak konvergen: rasio modulus berturut-turut $\sqrt5/(n+1)\to0$.
- $\sum i^n/n$ konvergen tetapi tidak mutlak. Jumlah parsial $i^n$ dibatasi karena rumus geometri; penjumlahan parsial (Bab 10) dengan $1/n$ memberi konvergensi. Modulusnya $1/n$, yang menghasilkan deret harmonik.
- $\sum (1+i)/n$ divergen karena bagian real dan imajinernya masing-masing deret harmonik.
- $\sum(i/n+1/n^2)$ divergen meskipun bagian real konvergen.

Syarat $a_n\to0$ diperlukan karena $a_N=S_N-S_{N-1}$, tetapi syarat itu saja tidak cukup.

## CII20.02 — Radius, cakram, dan lingkaran konvergensi

### Bentuk dan geometri

Deret pangkat berpusat di $a\in\mathbb C$ berbentuk

```math
f(z)=\sum_{n=0}^\infty c_n(z-a)^n.
```

Untuk suatu $R\gt 0$, himpunan $D(a,R)=\{z:|z-a|\lt R\}$ disebut cakram terbuka. Lingkaran batas adalah $\{z:|z-a|=R\}$. Cakram memuat semua titik interior; lingkaran tidak.

**Istilah.** *Radius* berasal dari Latin dan berarti tongkat atau jari-jari. Radius konvergensi mengukur jarak dari pusat, bukan panjang lintasan menuju sebuah titik.

Misalkan deret konvergen pada $w\ne a$. Karena suku-sukunya menuju nol, terdapat $M$ dengan $|c_n(w-a)^n|\le M$ bagi semua $n$.

Jika $|z-a|\lt |w-a|$, tetapkan $q=|z-a|/|w-a|\lt 1$. Maka

```math
|c_n(z-a)^n|\le Mq^n.
```

Deret geometri konvergen. Pembandingan membuktikan konvergensi mutlak di setiap titik yang lebih dekat ke pusat.

Hal yang sama berlaku seragam pada setiap cakram tertutup $|z-a|\le r\lt |w-a|$, sebab batas $M(r/|w-a|)^n$ tidak bergantung pada $z$.

Ambil supremum semua jarak titik tempat deret konvergen. Namai supremum ini $R$, dengan nilai $\infty$ jika jarak tidak terbatas. Di setiap titik dengan jarak kurang dari $R$, kita dapat memilih titik konvergen yang lebih jauh. Bukti sebelumnya berlaku.

Di luar jarak $R$, deret divergen. Bahkan sukunya tidak terbatas: bila suku terbatas di suatu titik di luar $R$, bukti pembandingan akan memberi konvergensi di titik lain yang jaraknya masih melebihi $R$.

Jadi ada tiga kemungkinan:

- $R=0$: hanya pusat yang konvergen.
- $0\lt R\lt \infty$: interior konvergen mutlak, eksterior divergen; batas perlu diperiksa.
- $R=\infty$: seluruh bidang konvergen mutlak.

### Rumus Cauchy–Hadamard

Tetapkan $L=\limsup_{n\to\infty}|c_n|^{1/n}$. Maka

```math
R=\frac1L,\qquad 1/0=\infty,\quad 1/\infty=0.
```

Bukti: bagi $r\gt 0$, limsup akar ke-$n$ modulus suku adalah $rL$. Jika $rL\lt 1$, pilih batas $q\lt 1$ untuk semua akar pada ekor dan gunakan geometri. Jika $rL\gt 1$, tak berhingga banyak akar melebihi suatu $q\gt 1$, sehingga suku tidak terbatas. Kasus $L=0,\infty$ mengikuti dengan $r$ positif sembarang.

Uji rasio menjadi jalan pintas jika koefisien akhirnya tidak nol dan $\lim |c_{n+1}/c_n|=L$ ada. Tapi rumus limsup tetap berguna ketika banyak koefisien nol.

**Contoh.** $\sum_{k=0}^\infty(3z)^{2^k}$ memiliki radius $1/3$. Tulis koefisien menurut pangkat biasa: pada indeks $n=2^k$, akar modulus koefisien sama dengan tiga; pada semua indeks lain nol. Uji rasio koefisien biasa tidak dapat dipakai.

### Apa yang terjadi di batas?

Tiga contoh berikut sama-sama beradius satu.

- $\sum z^n/n^2$ konvergen mutlak di semua titik $|z|=1$.
- $\sum z^n$ divergen di semua titik batas karena modulus suku satu.
- $\sum z^n/n$ divergen pada $z=1$ dan konvergen bersyarat pada setiap titik batas lain.

Untuk contoh terakhir, jika $|z|=1$ dan $z\ne1$, semua jumlah parsial dari $z^n$ dibatasi oleh $2/|1-z|$. Gunakan penjumlahan parsial dengan barisan $1/n$. Konvergensi tidak mutlak karena deret harmonik.

**Makna pengetahuan.** Radius tidak menjawab seluruh pertanyaan domain. Bahkan dua titik dengan modulus identik dapat berperilaku berbeda, karena fase koefisien turut menentukan pembatalan pada batas.

### Contoh lanjutan: deret Fibonacci

Tuliskan $F_0=0,F_1=1,F_{n+2}=F_{n+1}+F_n$. Dengan $\varphi=(1+\sqrt5)/2$ dan $\psi=(1-\sqrt5)/2$, kedua bilangan memenuhi $r^2=r+1$. Ekspresi

```math
F_n=\frac{\varphi^n-\psi^n}{\sqrt5}
```

memenuhi rekursi dan dua nilai awal. Induksi memberi identitas untuk semua $n$.

Karena $|\psi/\varphi|\lt 1$, akar ke-$n$ dari $F_n$ menuju $\varphi$. Oleh sebab itu radius $\sum F_nz^n$ adalah $1/\varphi$.

Di dalam cakram, manipulasi deret mutlak memberi

```math
(1-z-z^2)\sum_{n=0}^\infty F_nz^n=z.
```

Jadi jumlahnya $z/(1-z-z^2)$. Konvergensi batas juga dapat diperiksa: untuk setiap $|z|=1/\varphi$, modulus $F_nz^n$ menuju $1/\sqrt5$, sehingga deret divergen.

## CII20.03 — Diferensiasi kompleks langsung dan keunikan koefisien

### Turunan dengan pendekatan dari segala arah

Untuk suatu titik interior domain, turunan kompleks didefinisikan sebagai

```math
f'(z)=\lim_{\substack{h\to0\\h\ne0}}\frac{f(z+h)-f(z)}h.
```

Di sini $h$ kompleks. Mendapat limit sepanjang garis real saja belum cukup.

Contoh: untuk $f(z)=\overline z$, hasil bagi adalah $\overline h/h$. Jika $h=t$ real, nilainya $1$. Jika $h=it$ dengan $t$ real, nilainya $-1$. Turunan kompleks tidak ada di titik mana pun.

Sebuah fungsi yang terdiferensialkan kompleks di setiap titik himpunan terbuka disebut holomorfik, dari Yunani *holos* (utuh) dan *morphē* (bentuk). Sebuah fungsi holomorfik pada seluruh $\mathbb C$ disebut *entire* (seluruh). Kita hanya memakai pengertian ini; pembuktian holomorfik selalu analitik memakai teori lebih lanjut yang tidak boleh disimpulkan dari definisi semata.

### Teorema diferensiasi deret pangkat

Andaikan $f(z)=\sum c_n(z-a)^n$ memiliki radius $R\gt 0$. Maka untuk $|z-a|\lt R$,

```math
f'(z)=\sum_{n=1}^\infty nc_n(z-a)^{n-1}.
```

Mari buktikan dengan hasil bagi selisih, tidak menggunakan teorema nilai rata-rata real yang tidak dapat dipindahkan begitu saja ke bilangan kompleks.

Geser pusat menjadi nol. Ambil $|z|\lt r\lt s\lt R$. Untuk $|h|$ cukup kecil, $|z+h|\le r$.

Identitas beda pangkat memberi

```math
\frac{(z+h)^n-z^n}{h}
=\sum_{k=0}^{n-1}(z+h)^{n-1-k}z^k.
```

Modulus ruas kanan paling besar $nr^{n-1}$. Di sisi lain, konvergensi di radius $s$ memberi batas $|c_n|s^n\le M$.

Maka

```math
|c_n|nr^{n-1}\le\frac{M}{s}n(r/s)^{n-1}.
```

Jumlah batas kanan konvergen karena $r/s\lt 1$. Dengan demikian, ekor dari deret hasil bagi selisih dapat dibuat kurang dari $\varepsilon/3$, seragam terhadap $h$ kecil. Ekor deret calon turunan juga dapat dibuat kurang dari $\varepsilon/3$.

Setelah memilih indeks pemotong $N$, tersisa polinom berhingga. Hasil bagi selisih polinom itu menuju turunannya, sehingga untuk $h$ cukup kecil kesalahannya kurang dari $\varepsilon/3$.

Ketaksamaan segitiga menggabungkan tiga galat menjadi kurang dari $\varepsilon$. Ini membuktikan limit kompleks yang diperlukan.

**Radius turunan sama dengan radius asli.** Untuk deret turunan, koefisien pangkat $m$ adalah $(m+1)c_{m+1}$. Konvergensi interior sudah terbukti. Di luar radius asli, $c_n z^n$ tidak terbatas (setelah geser pusat); karenanya $nc_nz^{n-1}$ juga tidak terbatas untuk $z\ne0$. Radius tidak bisa membesar. Kasus $R=0$ mengikuti argumen eksterior, sedangkan $R=\infty$ mengikuti argumen interior.

Kita dapat mengulangi diferensiasi sebanyak apa pun di dalam cakram.

### Keunikan koefisien

Evaluasi turunan berulang pada pusat menghilangkan semua pangkat yang masih positif. Hanya suku dengan indeks yang tepat tersisa.

```math
f^{(k)}(a)=k!c_k,\qquad
c_k=\frac{f^{(k)}(a)}{k!}.
```

Maka dua representasi deret pangkat yang sama pada lingkungan pusat memiliki koefisien identik.

Contoh: jika $f(z)=4-iz+2z^3+\cdots$, kita langsung memperoleh $f'(0)=-i$, $f''(0)=0$ dan $f^{(3)}(0)=12$.

**Batas kesimpulan.** Fungsi real $e^{-1/x^2}$ yang diperluas menjadi nol pada $x=0$ memiliki semua turunan nol di sana. Tetapi perluasan formula ke garis imajiner memberi $e^{-1/(iy)^2}=e^{1/y^2}$, yang tidak memiliki limit hingga saat $y\to0$. Jadi fenomena deret Taylor real yang gagal merepresentasikan fungsi tidak hilang hanya karena kita mengganti $x$ dengan $z$.

## CII20.04 — Produk, kebalikan, komposisi, dan perubahan pusat

### Operasi yang dijamin konvergen

Misalkan dua deret berpusat sama memiliki radius $R_f,R_g$. Pada setiap titik dengan jarak kurang dari $\min(R_f,R_g)$, keduanya mutlak konvergen.

Penjumlahan koefisien diperbolehkan. Untuk produk, gunakan

```math
\left(\sum_{n=0}^\infty a_nw^n\right)
\left(\sum_{n=0}^\infty b_nw^n\right)
=\sum_{n=0}^\infty
\left(\sum_{k=0}^n a_kb_{n-k}\right)w^n.
```

Bukti: jumlah ganda modulus dibatasi oleh produk kedua jumlah modulus. Dengan demikian kita boleh mengelompokkan berdasarkan total pangkat $n$. Ini adalah produk Cauchy, bukan perkalian koefisien dengan indeks sama.

Radius hasil bisa lebih besar daripada radius minimum. Misalnya $1/(1-z)$ dan $-1/(1-z)$ beradius satu di nol, tetapi jumlahnya fungsi nol, yang mempunyai radius tak hingga.

### Kebalikan lokal

Jika $f(w)=a_0+a_1w+\cdots$ dan $a_0\ne0$, tulis $f(w)=a_0(1+u(w))$ dengan $u(0)=0$.

Pilih $r\gt 0$ cukup kecil sehingga jumlah modulus deret $u$ di radius $r$ kurang dari satu. Ini mungkin karena pada suatu radius tetap yang lebih besar deret mutlak konvergen, dan semua suku $u$ memiliki pangkat positif; mengecilkan radius mengecilkan jumlah modulus menuju nol.

Lalu

```math
\frac1{f(w)}=\frac1{a_0}\sum_{j=0}^\infty(-u(w))^j.
```

Ekspansi ulang sebagai deret pangkat dibenarkan oleh batas geometri terhadap jumlah modulus. Secara koefisien, jika $1/f=\sum b_nw^n$,

```math
b_0=\frac1{a_0},\qquad
b_n=-\frac1{a_0}\sum_{k=1}^na_kb_{n-k}\quad(n\ge1).
```

Ini algoritma aljabar untuk setiap koefisien, tetapi bukan jaminan bahwa radius tetap sama.

**Contoh.** Untuk $f(w)=2+w+w^2$, $b_0=1/2$, $b_1=-1/4$, $b_2=-1/8$ dan $b_3=3/16$. Periksa produk sampai pangkat tiga: koefisien nol kecuali konstanta satu.

### Perubahan pusat dengan pembuktian

Misalkan deret $f(z)=\sum a_n(z-a)^n$ memiliki radius $R$ dan $|b-a|\lt R$.

Tuliskan $v=z-b$ dan $d=b-a$. Maka $z-a=d+v$. Perluasan binomial berhingga tiap suku memberi

```math
f(b+v)=\sum_{n=0}^\infty a_n\sum_{k=0}^n
\binom nk d^{n-k}v^k.
```

Bila $|v|+|d|\lt R$, jumlah ganda modulus dibatasi oleh $\sum|a_n|(|d|+|v|)^n$, yang hingga. Oleh sebab itu pertukaran urutan sah:

```math
f(b+v)=\sum_{k=0}^\infty B_kv^k,\qquad
B_k=\sum_{n=k}^\infty \binom nk a_nd^{n-k}.
```

Dari diferensiasi berulang, $B_k=f^{(k)}(b)/k!$. Radius baru paling sedikit $R-|b-a|$, tetapi mungkin lebih besar.

**Contoh.** $1/(1-z)$ beradius satu di pusat nol. Pada pusat $b=i$, perluasan langsung

```math
\frac1{1-z}
=\frac1{1-i}\sum_{n=0}^\infty
\left(\frac{z-i}{1-i}\right)^n
```

memiliki radius $\sqrt2$. Teorema perubahan pusat tadi tidak dapat diterapkan dari pusat nol ke $i$, sebab $|i|=1$. Namun formula rasional memungkinkan konstruksi langsung.

Untuk $b=i/2$, teorema menjamin paling sedikit $1/2$, sedangkan ekspansi langsung memiliki radius $\sqrt5/2$.

Bila sebuah perluasan yang diklaim memiliki cakram lebih besar memuat titik singular rasional, kontinuitasnya gagal. Sebagai contoh, $1/(4+z^2)$ berpusat nol mempunyai radius dua persis: ekspansi geometri benar untuk $|z|\lt 2$, sedangkan pendekatan $z=it$ dengan $t\uparrow2$ membuat nilainya menuju tak hingga. Tidak mungkin deret dengan radius lebih dari dua memberi fungsi kontinu yang sama dekat $2i$.

### Komposisi lokal

Jika $f(w)=\sum a_n(w-a)^n$, $g(z)=a+u(z)$ dan $u(b)=0$, ambil radius kecil $\delta$ sehingga jumlah modulus deret $u$ pada radius $\delta$ kurang dari radius $f$.

Kemudian

```math
f(g(z))=\sum_{n=0}^\infty a_nu(z)^n.
```

Jumlah modulus ganda hingga, sehingga pengelompokan koefisien sah. Karena $u$ dimulai setidaknya dari pangkat satu, koefisien pangkat $k$ hanya melibatkan $n\le k$. Jika $u$ identik nol, komposisi konstanta ini tetap benar.

Contoh: $\exp(z^2-iz^3)$ memiliki tiga suku awal tidak nol $1+z^2-iz^3$. Pangkat kedua dari $z^2-iz^3$ baru mulai pada pangkat empat.

Pada manipulasi yang tampak membagi dengan $z$, pusat nol harus diperlakukan hati-hati. Misalnya $\sin(z^2)/z=z-z^5/6+\cdots$ pada $z\ne0$, dan deret ini menentukan perluasan kontinu dan holomorfik bernilai nol pada pusat. Rumus awal dan perluasannya bukan domain yang identik.

## CII20.05 — Eksponensial, sinus, dan kosinus kompleks

### Definisi, diferensiasi, dan identitas Euler

Ketiga deret berikut memiliki radius tak hingga berdasarkan uji rasio atau perbandingan dengan $\sum|z|^n/n!$.

```math
\exp z=\sum_{n=0}^\infty\frac{z^n}{n!},
```

```math
\sin z=\sum_{n=0}^\infty\frac{(-1)^nz^{2n+1}}{(2n+1)!},
\qquad
\cos z=\sum_{n=0}^\infty\frac{(-1)^nz^{2n}}{(2n)!}.
```

Pada garis real definisi berimpit dengan fungsi real yang telah dibuktikan pada Bab 11 dan 13. Inilah perluasan domain, bukan definisi yang bertentangan.

Diferensiasi per suku memberi $(\exp z)'=\exp z$, $(\sin z)'=\cos z$ dan $(\cos z)'=-\sin z$.

Karena $i^{2n}=(-1)^n$ dan $i^{2n+1}=i(-1)^n$, pemisahan suku genap dan ganjil (sah karena konvergensi mutlak) memberi identitas Euler, dinamai dari Leonhard Euler (1707–1783).

```math
e^{iz}=\cos z+i\sin z.
```

Mengganti $z$ dengan $-z$ dan menjumlah atau mengurangkan memberi

```math
\cos z=\frac{e^{iz}+e^{-iz}}2,\qquad
\sin z=\frac{e^{iz}-e^{-iz}}{2i}.
```

Pada $z=\pi$, $e^{i\pi}=-1$. Identitas ini menghubungkan eksponensial, putaran geometri, dan deret.

### Hukum penjumlahan dan modulus

Produk Cauchy untuk $e^ze^w$ memiliki jumlah derajat total $n$ sebesar

```math
\sum_{k=0}^n\frac{z^kw^{n-k}}{k!(n-k)!}=\frac{(z+w)^n}{n!}.
```

Dengan konvergensi mutlak, maka $e^{z+w}=e^ze^w$. Khususnya $e^ze^{-z}=1$, sehingga eksponensial tidak pernah nol.

Menggunakan dua formula eksponensial untuk sinus dan kosinus, diperoleh

```math
\sin(z+w)=\sin z\cos w+\cos z\sin w,
```

```math
\cos(z+w)=\cos z\cos w-\sin z\sin w.
```

Jangan mencoba memisahkan 'bagian real' dan 'bagian imajiner' dari $\cos z+i\sin z$ bila $z$ kompleks, karena kedua besaran itu sendiri kompleks. Formula dengan $e^{\pm iz}$ membuktikan identitas tanpa kekeliruan tersebut.

Untuk $z=x+iy$ dengan $x,y$ real,

```math
e^z=e^x(\cos y+i\sin y),\qquad |e^z|=e^x.
```

Maka setiap $w\ne0$ dapat ditulis $e^z$ dengan $z=\ln|w|+i\theta$, jika $\theta$ argumen $w$. Semua pra-citranya diperoleh dengan mengganti $\theta$ oleh $\theta+2\pi k$ untuk $k\in\mathbb Z$. Eksponensial kompleks surjektif ke $\mathbb C\setminus\{0\}$ tetapi tidak injektif.

### Sine dan cosine: himpunan nilai serta nol

Untuk membuktikan sinus mencapai semua $w\in\mathbb C$, tulis $t=e^{iz}$. Persamaan $\sin z=w$ setara dengan

```math
t^2-2iwt-1=0.
```

Persamaan kuadrat memiliki akar di $\mathbb C$, dan akar mana pun tidak nol karena hasil kali akar $-1$. Eksponensial mencapai setiap $t\ne0$, sehingga ada $z$ dengan $e^{iz}=t$. Argumen analog untuk kosinus menggunakan $t^2-2wt+1=0$.

Nol sinus: $\sin z=0$ tepat ketika $e^{2iz}=1$. Berdasarkan modulus, bagian imajiner $z$ harus nol, lalu argumen memberi $z=k\pi$.

Nol kosinus: $e^{2iz}=-1$ memberi $z=\pi/2+k\pi$. Tidak ada nol nonreal untuk kedua fungsi.

Pada garis imajiner,

```math
\sin(iy)=i\frac{e^y-e^{-y}}2,\qquad
\cos(iy)=\frac{e^y+e^{-y}}2.
```

Kedua modulus tak terbatas saat $y\to+\infty$. Batas $|\sin x|\le1$ untuk real tidak boleh digunakan pada bidang kompleks.

### Deret lokal dan aplikasi

Fungsi $\tan z=\sin z/\cos z$ memiliki deret lokal di nol karena $\cos0=1$. Dengan pembagian koefisien, mulai dari $\sin z=z-z^3/6+\cdots$ dan $\cos z=1-z^2/2+\cdots$, kita mendapat $z+z^3/3+\cdots$.

Untuk fungsi Bernoulli $B(z)=z/(e^z-1)$, rumus awal tidak terdefinisi pada nol. Tetapi $g(z)=(e^z-1)/z=1+z/2!+z^2/3!+\cdots$ memiliki perluasan dengan $g(0)=1$; kebalikannya memberikan

```math
B(z)=1-\frac z2+\frac{z^2}{12}+0z^3+\cdots.
```

Identitas $B(-z)=B(z)+z$ pada domain bersama, kemudian di lingkungan nol berdasarkan deret, menunjukkan $B(z)+z/2$ genap. Semua koefisien pangkat ganjil selain pangkat satu hilang.

Nol nonzero terdekat dari $e^z-1$ ialah $\pm2\pi i$. Kontinuitas melarang radius Taylor $B$ melampaui $2\pi$. Kesamaan radius tepat dengan jarak singularitas memerlukan prinsip analitik lebih luas (dinyatakan sebagai teorema lanjutan; tidak dianggap dibuktikan di sini).

**Jumlah trigonometri berhingga.** Untuk $x$ real dengan $e^{ix}\ne1$, rumus geometri memberi

```math
\sum_{k=1}^N e^{ikx}
=e^{ix}\frac{1-e^{iNx}}{1-e^{ix}}
=e^{i(N+1)x/2}\frac{\sin(Nx/2)}{\sin(x/2)}.
```

Bagian real menghasilkan jumlah kosinus, bagian imajiner jumlah sinus. Bila $x=2\pi m$, semua suku bernilai satu sehingga jumlah $N$; jangan bagi dengan nol.

**Koneksi PDB.** Jika operator diferensial memiliki koefisien real dan $P(\lambda)=0$, maka $e^{\lambda x}$ memenuhi $P(D)y=0$ sebab diferensiasi berulang menghasilkan $\lambda^ke^{\lambda x}$. Bagian real dan imajinernya juga solusi karena operator real. Dengan $\lambda=b+ic$, ini menghasilkan $e^{bx}\cos(cx)$ serta $e^{bx}\sin(cx)$. Konstruksi basis lengkap dan kasus akar berulang dibahas pada domain PDB.

**Catatan sumber.** R4 hlm. 555–563 memberikan fondasi Cauchy, radius dan turunan langsung; hlm. 564–567 mengembangkan Euler, perubahan pusat, dan pengantar analisis kompleks. Soal hlm. 568–572 mencakup batas lingkaran, rumus radius, nilai eksponensial/trigonometri, manipulasi deret lokal, PDB, jumlah geometri dan deret Bernoulli. Soal logaritma kompleks dan pangkat bernilai banyak (hlm. 570–571) disediakan bagian selanjutnya. Teorema Liouville dan Teorema Fundamental Aljabar dari hlm. 567 adalah konteks, bukan bukti yang telah diperoleh di unit ini.

## Latihan bertahap

Kerjakan bagian A sebelum B. Di bagian C dan D, tulis alasan sahnya pertukaran deret atau penggunaan limit. Di bagian E, bedakan fungsi real dan kompleks.

### A — Barisan dan deret kompleks (1–10)

1. Tentukan limit $z_n=3/n+i(4-2/n)$.
2. Tentukan limit $(-1)^n(1+i)/n$.
3. Apakah $z_n=i^n$ konvergen? Berikan dua subbarisan.
4. Apakah $z_n=1+i/n$ Cauchy? Buktikan dari definisi.
5. Jumlahkan $\sum_{n=0}^\infty (i/3)^n$.
6. Tentukan apakah $\sum_{n=1}^\infty(3-2i)/n^3$ mutlak konvergen.
7. Tentukan konvergensi $\sum_{n=1}^\infty (-i)^n/n$ dan konvergensi mutlaknya.
8. Apakah $\sum_{n=1}^\infty (1/n^2-i/n)$ konvergen?
9. Jumlahkan deret teleskopik $\sum_{n=1}^\infty(2+i)/(n(n+1))$.
10. Buktikan bahwa $\sum(1-3i)^n/(n!)^2$ mutlak konvergen.

### B — Cakram dan batas (11–20)

11. Tentukan pusat dan radius $\sum_{n=0}^\infty (2i)^n(z-1+i)^n$.
12. Tentukan radius $\sum_{n=1}^\infty n^4(z+2)^n/5^n$ dan perilaku di seluruh batas.
13. Tentukan radius $\sum_{n=0}^\infty z^n/(3n)!$.
14. Tentukan radius $\sum_{n=0}^\infty (n!)^2z^n$.
15. Tentukan radius $\sum_{n=1}^\infty (z-2i)^{3n}/8^n$.
16. Tentukan radius $\sum_{k=0}^\infty 4^{2^k}z^{2^k}$ dengan Cauchy–Hadamard.
17. Tentukan titik batas yang divergen untuk $\sum_{n=1}^\infty (2z)^n/n$.
18. Tentukan seluruh himpunan konvergensi $\sum_{n=1}^\infty (iz)^n/n^2$.
19. Deret pangkat di nol konvergen pada $3i$. Apa yang dijamin pada $z=-2$? Bagaimana dengan $z=3$?
20. Tentukan radius $\sum_{n=1}^\infty F_{n+1}(2z)^n$, dengan $F_n$ Fibonacci seperti definisi bab ini.

### C — Turunan dan koefisien (21–30)

21. Dari definisi, buktikan turunan kompleks $z^2$ adalah $2z$.
22. Dari dua arah, tunjukkan fungsi $\operatorname{Re}z$ tidak memiliki turunan kompleks.
23. Turunkan $\sum_{n=1}^\infty z^n/(n2^n)$ dan tentukan radius turunannya.
24. Jika $f(z)=\sum_{n=0}^\infty(1+i)^nz^n$, tentukan $f^{(4)}(0)$.
25. Jika $f(z)=\sum_{n=0}^\infty z^{3n}/n!$, tentukan $f^{(6)}(0)$.
26. Tentukan $f'''(i)$ jika $f(z)=2+3(z-i)^2-iz(z-i)^3$.
27. Buktikan $f(z)=|z|^2$ memiliki turunan kompleks di nol.
28. Tunjukkan fungsi soal 27 tidak memiliki turunan kompleks pada $z\ne0$.
29. Tetapkan $a_n=1/n^2$ bagi $n\ge1$. Apakah $\sum a_nz^n$ dan deret turunannya memiliki radius sama? Bandingkan perilakunya pada $z=1$.
30. Buktikan bahwa jika $f(z)=\sum a_n(z-i)^n$ identik nol di suatu cakram kecil berpusat $i$, semua $a_n=0$.

### D — Aljabar dan representasi lokal (31–40)

31. Hitung tiga koefisien pertama produk $(1+iz+z^2)(2-z+3z^2)$.
32. Hitung suku pangkat nol hingga tiga dari $1/(1-2z+z^2)$.
33. Hitung suku pangkat nol hingga dua dari $1/(3+iz)$.
34. Ekspansikan $1/(3-z)$ di sekitar $z=i$ dan tentukan radius.
35. Ekspansikan $(z+1)^3$ di sekitar $z=-i$.
36. Deret berpusat $2$ beradius lima. Berapa radius minimal yang dijamin jika pusat dipindah ke $2+3i$?
37. Hitung suku hingga pangkat empat dari $e^{z+z^2}$.
38. Hitung tiga suku pertama tidak nol dari $\sin(z^2)/z^2$ dengan perluasan pada nol.
39. Hitung suku hingga pangkat lima dari $\tan z$.
40. Tentukan koefisien $z^4$ pada $B(z)=z/(e^z-1)$ yang diperluas pada nol.

### E — Eksponensial dan trigonometri (41–50)

41. Tentukan $e^{2+i\pi/2}$.
42. Tentukan semua solusi $e^z=-4$.
43. Tentukan semua solusi $e^{2z}=i$.
44. Selesaikan $\sin(iz)$ untuk $z=2$ real, dan nyatakan modulus.
45. Tentukan semua nol $\cos(2z-i)$.
46. Buktikan $\sin^2z+\cos^2z=1$ untuk kompleks.
47. Hitung $\sum_{k=1}^4e^{ik\pi/3}$.
48. Tentukan dua akar kompleks dari $e^{2iz}-4e^{iz}+1=0$ dalam variabel $t=e^{iz}$, kemudian semua $z$.
49. Buktikan $e^{\overline z}=\overline{e^z}$ dan $\sin\overline z=\overline{\sin z}$.
50. Jika $y''-2y'+5y=0$, tunjukkan bahwa $e^x\cos(2x)$ dan $e^x\sin(2x)$ adalah solusi.

## Pembahasan latihan

### A

1. Kedua koordinat menuju $0$ dan $4$; hasil $4i$.
2. Modulus $\sqrt2/n\to0$; limit nol.
3. Tidak. Subbarisan $n=4k$ bernilai satu, $n=4k+2$ bernilai $-1$.
4. Ya. Untuk $m,n\ge N$, $|1/m-1/n|\le1/m+1/n\le2/N$. Pilih $N\gt 2/\varepsilon$.
5. Rasio $i/3$ bermodulus kurang dari satu. Jumlah $1/(1-i/3)=(9+3i)/10$.
6. Modulus suku $\sqrt{13}/n^3$. Deret $p$ dengan $p=3\gt 1$, sehingga mutlak konvergen.
7. Jumlah parsial $(-i)^n$ terbatas; penjumlahan parsial dengan $1/n$ memberi konvergensi. Modulus harmonik divergen.
8. Tidak. Bagian imajiner adalah negatif deret harmonik; konvergensi bagian real saja tidak cukup.
9. $1/(n(n+1))=1/n-1/(n+1)$. Jumlah parsial $(2+i)(1-1/(N+1))$ menuju $2+i$.
10. Rasio modulus $\sqrt{10}/(n+1)^2\to0$.

### B

11. $z-1+i=z-(1-i)$, jadi pusat $1-i$. Rasio suku bermodulus $2|z-(1-i)|$ dan radius $1/2$.
12. Akar ke-$n$ koefisien menuju $1/5$, jadi radius lima. Pada $|z+2|=5$, modulus suku $n^4$, tidak menuju nol.
13. Rasio modulus suku $|z|/((3n+1)(3n+2)(3n+3))\to0$, untuk setiap $z$; radius tak hingga.
14. Bila $z\ne0$, rasio modulus $(n+1)^2|z|\to\infty$; radius nol.
15. Deret geometri dengan rasio $(z-2i)^3/8$; radius dua. Batas divergen karena modulus suku satu.
16. Koefisien pada indeks $n=2^k$ adalah $4^n$; lainnya nol. Limsup akar empat; radius $1/4$.
17. Batas $|z|=1/2$. Bila $2z=1$, harmonik divergen. Jika $2z\ne1$, penjumlahan parsial dengan $1/n$ memberi konvergensi bersyarat.
18. Radius satu; konvergen mutlak juga pada batas karena $|(iz)^n|=1$. Himpunan konvergensi $\{z:|z|\le1\}$.
19. Pada $-2$ dijamin mutlak konvergen karena jarak dua lebih kecil dari tiga. Pada $3$ tidak ada jaminan; misalnya $\sum(z/3)^n/n$ konvergen pada $3i$ tetapi divergen pada $3$.
20. $\lim F_{n+1}^{1/n}=\varphi$, sehingga limsup akar koefisien $2\varphi$. Radius $1/(2\varphi)$.

### C

21. Hasil bagi $((z+h)^2-z^2)/h=2z+h\to2z$, untuk semua arah $h$.
22. Hasil bagi $\operatorname{Re}h/h$. Sepanjang $h=t$ real nilainya satu; sepanjang $h=it$ nilainya nol. Limit berbeda.
23. Turunan $\sum_{n=1}^\infty z^{n-1}/2^n=(1/2)/(1-z/2)=1/(2-z)$, dengan radius dua.
24. Koefisien pangkat empat $(1+i)^4=-4$; $f^{(4)}(0)=4!(-4)=-96$.
25. Pangkat enam berasal dari $n=2$, koefisien $1/2!$. Turunan keenam $6!/2=360$.
26. Tulis $w=z-i$. Maka $-izw^3=-i(i+w)w^3=w^3-iw^4$. Turunan ketiga $3!=6$.
27. Hasil bagi pada nol $|h|^2/h=\overline h\to0$. Jadi $f'(0)=0$.
28. Pada $z=a+ib$, hasil bagi adalah $\overline z+z\overline h/h+\overline h$. Sepanjang garis real limit $\overline z+z$; sepanjang garis imajiner $\overline z-z$. Keduanya berbeda bila $z\ne0$.
29. Radius keduanya satu. Deret asli konvergen mutlak pada satu; turunan $\sum z^{n-1}/n$ divergen di titik itu.
30. Fungsi nol memiliki semua turunan nol di pusat. Rumus $a_n=f^{(n)}(i)/n!$ memberi hasil.

### D

31. Konstanta $2$; pangkat satu $-1+2i$; pangkat dua $3-i+2=5-i$.
32. Karena penyebut $(1-z)^2$, koefisien berasal dari produk dua deret geometri; $1+2z+3z^2+4z^3+\cdots$.
33. $1/(3+iz)=(1/3)(1+iz/3)^{-1}$, sehingga $1/3-iz/9-z^2/27+\cdots$.
34. $3-z=(3-i)-(z-i)$. Deret $\sum_{n=0}^\infty (z-i)^n/(3-i)^{n+1}$ mempunyai radius $|3-i|=\sqrt{10}$.
35. Tulis $w=z+i$. Maka $(z+1)^3=(w+1-i)^3=w^3+3(1-i)w^2-6iw-2-2i$.
36. Radius minimal lima dikurangi tiga, yaitu dua. Bisa lebih besar.
37. Dengan $u=z+z^2$, gunakan $1+u+u^2/2+u^3/6+u^4/24$. Hasil $1+z+(3/2)z^2+(7/6)z^3+(25/24)z^4+\cdots$.
38. $\sin(z^2)=z^2-z^6/6+z^{10}/120-\cdots$, sehingga $1-z^4/6+z^8/120+\cdots$.
39. Misalkan $\tan z=z+az^3+bz^5+\cdots$. Kalikan dengan $1-z^2/2+z^4/24+\cdots$. Pangkat tiga memberi $a-1/2=-1/6$, jadi $a=1/3$. Pangkat lima memberi $b-a/2+1/24=1/120$, jadi $b=2/15$.
40. $B(z)(1+z/2+z^2/6+z^3/24+z^4/120+\cdots)=1$. Dengan koefisien sebelumnya, $b_4+(1/12)(1/6)-(1/2)(1/24)+1/120=0$, sehingga $b_4=-1/720$.

### E

41. $e^2(\cos(\pi/2)+i\sin(\pi/2))=ie^2$.
42. $z=\ln4+i(\pi+2\pi k)$ untuk $k\in\mathbb Z$.
43. $2z=i(\pi/2+2\pi k)$, sehingga $z=i(\pi/4+\pi k)$.
44. $\sin(2i)=i(e^2-e^{-2})/2$; modulus $(e^2-e^{-2})/2$.
45. $2z-i=\pi/2+k\pi$, maka $z=\pi/4+k\pi/2+i/2$.
46. Masukkan rumus eksponensial. Jumlah kuadrat menjadi $((e^{iz}+e^{-iz})^2-(e^{iz}-e^{-iz})^2)/4=e^{iz}e^{-iz}=1$.
47. Dengan $q=e^{i\pi/3}$, $q+q^2+q^3+q^4=(-3+i\sqrt3)/2$. Bisa diperiksa dari empat sudut $\pi/3,2\pi/3,\pi,4\pi/3$.
48. $t=2\pm\sqrt3$; keduanya positif. Karena $iz=\ln t+2\pi ik$, semua $z=2\pi k-i\ln(2+\sqrt3)$ atau $2\pi k-i\ln(2-\sqrt3)$.
49. Konjugasi kontinu dan koefisien deret real. Konjugasi jumlah parsial sama dengan mengganti $z$ oleh $\overline z$; ambil limit.
50. Polinom karakteristik $\lambda^2-2\lambda+5$ memiliki akar $1\pm2i$. $e^{(1+2i)x}$ memenuhi PDB melalui diferensiasi. Operator real, sehingga bagian real dan imajiner memenuhi PDB.

## Evaluasi penguasaan

Kerjakan tanpa melihat kunci. Total 40 poin, masing-masing 4 poin. Target 32 poin; jangan hanya menghafal rumus radius dan Euler.

1. Buktikan kompleks Cauchy jika dan hanya jika kedua barisan koordinat Cauchy. Dari sini jelaskan kelengkapannya.
2. Klasifikasikan konvergensi mutlak atau bersyarat dari $\sum_{n=1}^\infty e^{in\pi/4}/n$.
3. Tentukan radius dan semua titik batas konvergensi $\sum_{n=1}^\infty (1-i)^n(z+3)^n/n$.
4. Tentukan radius $\sum_{k=0}^\infty z^{k^2+1}/2^{k^2}$ tanpa uji rasio koefisien berurutan.
5. Buktikan batas seragam ekor hasil bagi selisih untuk deret pangkat interior. Jelaskan peran dua radius $r\lt s$.
6. Tentukan $f^{(5)}(0)$ bila $f(z)=e^{z^2}\sin z$.
7. Ekspansikan $1/(z^2+1)$ berpusat di $z=2$, dengan radius tepat dan rumus koefisien. Jelaskan mengapa ia lebih besar dari radius satu di pusat nol.
8. Buktikan, untuk $w$ kompleks sembarang, ada $z$ kompleks dengan $\cos z=w$. Tunjukkan bahwa metode tidak pernah membutuhkan logaritma dari nol.
9. Hitung $\sum_{k=1}^N\sin(kx)$ untuk $x$ real, termasuk kasus $x=2\pi m$.
10. Buktikan ruang seluruh fungsi kompleks dengan deret pangkat radius tak hingga tertutup terhadap penjumlahan, perkalian, diferensiasi dan komposisi. Berikan contoh mengapa tidak tertutup terhadap kebalikan.

### Kunci evaluasi

1. Jika barisan kompleks Cauchy, modulus menguasai selisih setiap koordinat, sehingga keduanya Cauchy. Sebaliknya, pilih indeks dengan kedua selisih koordinat kurang dari $\varepsilon/2$ dan gunakan ketaksamaan segitiga. Karena $\mathbb R$ lengkap, koordinat mempunyai limit. Teorema koordinat memberi limit kompleks.
2. $q=e^{i\pi/4}$ mempunyai modulus satu dan bukan satu. Rumus geometri membatasi jumlah parsial $q^n$ dengan $2/|1-q|$. Penjumlahan parsial dengan $1/n$ memberi konvergensi. Modulus suku $1/n$, sehingga tidak mutlak.
3. Radius $1/\sqrt2$. Di batas, $q=(1-i)(z+3)$ bermodulus satu. Divergensi hanya pada $q=1$, yaitu $z=-3+(1+i)/2$. Titik lainnya konvergen bersyarat.
4. Pangkat yang muncul $n=k^2+1$, dengan koefisien $2^{-(n-1)}$. Akar ke-$n$ pada indeks ini menuju $1/2$, sedangkan koefisien lain nol. Radius dua. (Indeks $k=0$ memberi pangkat satu.)
5. Geser pusat nol. Untuk $|z|\le r$ dan $|z+h|\le r$, identitas beda pangkat memberi modulus hasil bagi paling besar $nr^{n-1}$. Jika $r\lt s\lt R$, konvergensi di radius $s$ memberi $|a_n|s^n\le M$. Maka ekor hasil bagi dan ekor calon turunan dikuasai $\sum_{n\gt N}(M/s)n(r/s)^{n-1}\to0$. Radius kecil membatasi kedua titik; radius besar membuat rasio kurang dari satu. Sisa berhingga adalah polinom.
6. $e^{z^2}=1+z^2+z^4/2+\cdots$. Koefisien pangkat lima pada produk adalah $1/120-1/6+1/2=41/120$. Turunan kelima bernilai $41$.
7. Pecah $1/(z^2+1)=(1/(2i))(1/(z-i)-1/(z+i))$. Tulis $v=z-2$; masing-masing penyebut $(2\mp i)+v$. Deret hasil
```math
\sum_{n=0}^\infty\frac{(-1)^n}{2i}
\left(\frac1{(2-i)^{n+1}}-\frac1{(2+i)^{n+1}}\right)v^n.
```
   Kedua komponen konvergen bila $|v|\lt \sqrt5$. Titik singular $i$ berada pada batas ini; mendekatinya dari interior membuat fungsi tak terbatas, sehingga radius tidak lebih besar. Radius tepat $\sqrt5$, melebihi satu karena pusat dua lebih jauh dari kedua titik singular daripada pusat nol.
8. Jika $t=e^{iz}$ maka $\cos z=w$ setara dengan $t^2-2wt+1=0$. Akar kuadrat kompleks tersedia dan hasil kali akar satu, sehingga setiap akar tidak nol. Eksponensial mencapai setiap bilangan nonzero, maka terdapat $iz$ dengan eksponensial $t$. Membagi dengan $i$ memberi $z$ yang dicari.
9. Jika $x\notin2\pi\mathbb Z$, ambil bagian imajiner dari jumlah geometri pada pelajaran E.
```math
\sum_{k=1}^N\sin(kx)=
\frac{\sin(Nx/2)\sin((N+1)x/2)}{\sin(x/2)}.
```
   Pada $x=2\pi m$, setiap suku sinus nol, jadi jumlah nol.
10. Untuk penjumlahan, perkalian dan diferensiasi, teorema radius membuktikan radius tak hingga. Untuk komposisi $f(g(z))$, mula-mula geser pusat deret $f$ ke $g(0)$. Bukti perubahan pusat memberi radius tetap tak hingga. Untuk setiap $r$ berhingga, jumlah modulus deret $g(z)-g(0)$ pada $|z|\le r$ berhingga. Deret $f$ konvergen mutlak pada besaran itu karena seluruh radius tak hingga. Argumen komposisi dengan batas jumlah modulus berlaku pada setiap $r$, dengan koefisien yang sama. Maka radius komposisi tak hingga. Kebalikan tidak selalu demikian: $f(z)=z-1$ entire, tetapi $1/f$ tidak terdefinisi pada satu dan deret Taylor di nol beradius satu.

## Daftar periksa sebelum melanjutkan

- Saya dapat membuktikan konvergensi kompleks melalui koordinat dan Cauchy.
- Saya dapat memisahkan radius dari perilaku titik batas.
- Saya memahami mengapa pembatasan ekor dengan dua radius membuktikan turunan kompleks dari semua arah.
- Saya tidak menukar jumlah ganda tanpa konvergensi mutlak atau argumen lain yang sah.
- Saya dapat mengubah pusat, menghitung koefisien kebalikan, dan menerangkan perluasan di titik yang awalnya tidak terdefinisi.
- Saya dapat membuktikan hukum eksponensial dan Euler dari deret, serta menentukan seluruh pra-citra dan nol.
- Saya tidak menganggap fungsi kompleks terbatas hanya karena pembatas realnya terbatas.
