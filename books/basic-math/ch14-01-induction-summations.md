# Bab 14.1 — Induksi, penjumlahan dan deret geometri

Kita bergerak dari satu perhitungan ke pernyataan tentang semua bilangan asli. Kemudian kita menggunakan perhitungan terbatas untuk mengukur bentuk melengkung. Bab ini adalah jembatan menuju kalkulus, bukan pengenalan integral umum.

**Prasyarat:** aljabar, pembuktian, geometri ruang, fungsi dan bilangan kompleks. **Sumber:** R1 Serge Lang, *Basic Mathematics*, Bab 16 §§1–3, hlm. 383–399. Hlm. 400 kosong. Uraian, ilustrasi dan soal berikut dirancang secara mandiri.

## A. Induksi: bagaimana mengetahui sesuatu untuk seluruh bilangan asli?

Induksi (*induction*, dari Latin *inducere*, membimbing ke dalam) matematika adalah aturan pembuktian, bukan menebak pola dari beberapa contoh. Nyatakan proposisi $P(n)$ untuk setiap bilangan asli $n\ge1$. Prinsip induksi:

1. Buktikan $P(1)$.
2. Untuk **sembarang** $n\ge1$, dengan asumsi $P(1),\ldots,P(n)$, buktikan $P(n+1)$.

Dengan demikian, setiap anggota rantai tercapai.

- **Induksi biasa:** pada langkah 2 kita hanya memakai pernyataan $P(n)$.
- **Induksi kuat:** pada langkah 2 kita boleh memakai semua pernyataan dari $P(1)$ sampai $P(n)$.

Mengapa aturan ini sah? Andaikan ada indeks saat pernyataan gagal. Karena bilangan asli memiliki prinsip keterurutan baik, ada indeks kegagalan terkecil.

Indeks tersebut bukan 1, sebab basis sudah dibuktikan. Semua indeks sebelumnya benar. Namun langkah 2 menjamin pernyataan pada indeks berikutnya juga benar. Kita tiba pada kontradiksi.

Jadi kegagalan pertama tidak mungkin ada. Ini alasan logis, bukan kesimpulan dari beberapa contoh numerik.

Jika mulai $n=0$, sesuaikan basis. Jika langkah hanya $n\to n+2$, perlu dua kasus dasar untuk menjangkau genap maupun ganjil. Jangan memakai kesimpulan $P(n+1)$ sebagai asumsi.

**Contoh:** $1+\cdots+n=n(n+1)/2$. Basis $n=1$ memberi 1. Andaikan rumus berlaku pada $n$, maka

```math
S_{n+1}=S_n+n+1=\frac{n(n+1)+2(n+1)}2
=\frac{(n+1)(n+2)}2.
```

Langkah ini benar untuk setiap $n\ge1$. Jadi formula berlaku untuk semua $n\ge1$; kita tidak sekadar memeriksa 1, 2, 3.

**Induksi palsu.** Klaim semua kelereng dalam kelompok berwarna sama. Untuk $n+1$ kelereng, kelompok pertama $n$ dan terakhir $n$ mempunyai $n-1$ anggota bersama. Jika $n\ge2$, warna anggota bersama memang menghubungkan keduanya. Tetapi langkah pertama $n=1\to2$ tidak punya anggota bersama! Satu kelereng merah dan satu biru membantah. Uji kasus batas adalah bagian pembuktian, bukan kosmetik.

## B. Sigma, identitas jumlah, produk dan fungsi

Sigma $\Sigma$ adalah huruf Yunani yang dipakai untuk penjumlahan. Kita menulis batas bawah di bagian bawah tanda sigma, batas atas di bagian atas, dan bentuk suku di sebelah kanan.

Contoh:

```math
\sum_{k=1}^4k^2=1^2+2^2+3^2+4^2=30.
```

Indeks k adalah variabel lokal. Istilah *dummy index* berarti nama indeks tidak mempengaruhi nilai jumlah. Kita dapat mengubah nama dan titik awal jika bentuk sukunya juga disesuaikan:

```math
\sum_{k=a}^b f(k)=\sum_{j=0}^{b-a}f(j+a).
```

Jika batas bawah melampaui batas atas, tidak ada suku; jumlah kosong bernilai nol.

Contoh lain:

```math
\sum_{k=1}^{3}\sin k=\sin1+\sin2+\sin3.
```

Sudut dinyatakan dalam radian jika tidak disebutkan satuan lain.

```math
\sum_{k=0}^{3}2^k=1+2+4+8=15.
```

Distributivitas memberi $\sum_k(cf(k)+dg(k))=c\sum_k f(k)+d\sum_k g(k)$ untuk batas yang sama. Tidak boleh menyimpulkan $\sum f(k)g(k)=(\sum f(k))(\sum g(k))$: untuk $f=g=1$ dan 2 suku sisi kiri 2, kanan 4.

Tuliskan $S_j(n)=\sum_{k=1}^n k^j$. Selain $S_1=n(n+1)/2$, kita perlu

```math
S_2(n)=\frac{n(n+1)(2n+1)}6,\quad S_3(n)=\left[\frac{n(n+1)}2\right]^2.
```

Mari buktikan kedua rumus, bukan menghafalkannya. Pada n=1 keduanya menghasilkan 1, sesuai jumlah satu suku.

Untuk kuadrat, hipotesis induksi menyatakan $S_2(n)=n(n+1)(2n+1)/6$. Tambahkan suku baru $(n+1)^2$. Cara mengecek kandidat rumus untuk n+1 adalah menghitung selisih:

```math
\begin{aligned}
S_2(n+1)-S_2(n)
&=\frac{(n+1)[(n+2)(2n+3)-n(2n+1)]}{6}\\
&=\frac{(n+1)(6n+6)}6\\
&=(n+1)^2.
\end{aligned}
```

Dalam persamaan ini kita membandingkan bentuk rumus kandidat. Selisihnya persis suku yang harus ditambahkan. Jadi langkah induksi berhasil.

Untuk kubik, lakukan hal serupa dengan kandidat $S_3$. Selisih kedua rumus adalah

```math
\begin{aligned}
\frac{(n+1)^2(n+2)^2}{4}-\frac{n^2(n+1)^2}{4}
&=\frac{(n+1)^2[(n+2)^2-n^2]}4\\
&=(n+1)^3.
\end{aligned}
```

Sekali lagi, selisih sama dengan suku berikutnya. Basis dan langkah induksi membuktikan kedua rumus.

### Jumlah bilangan ganjil

Gunakan distributivitas sigma:

```math
\sum_{k=1}^n(2k-1)=2S_1(n)-n=n^2.
```

Untuk kuadrat bilangan ganjil, buka kuadrat $(2k-1)^2=4k^2-4k+1$. Jumlahkan setiap suku:

```math
\sum_{k=1}^n(2k-1)^2=4S_2(n)-4S_1(n)+n=\frac{4n^3-n}{3}.
```

Kedua rumus juga dapat dibuktikan dengan membandingkan kandidat rumus pada n dan n+1. Misalnya selisih kandidat jumlah kuadrat ganjil adalah

```math
\frac{4(n+1)^3-(n+1)-(4n^3-n)}{3}=(2n+1)^2.
```

Ini suku ganjil berikutnya yang dikuadratkan.

Jika batas atasnya 2n atau m−1, cukup substitusikan batas tersebut ke formula yang sudah terbukti. Contohnya:

```math
S_2(2n)=\frac{2n(2n+1)(4n+1)}6.
```

```math
S_3(m-1)=\left[\frac{(m-1)m}{2}\right]^2.
```

Jumlah m bilangan ganjil pertama adalah $m^2$. Kita tidak mengubah batas indeks diam-diam.

Keterbagian: $P(n):6\mid n(n^2+5)$. Basis 1 memberikan 6. Selisih $f(n+1)-f(n)=3n(n+1)+6$, habis dibagi 6 karena satu dari $n,n+1$ genap. Cara kedua $n(n^2+5)=(n-1)n(n+1)+6n$, produk tiga bilangan berurutan memiliki faktor 2 dan 3.

Produk bertingkat:

```math
(1+x)(1+x^2)\cdots(1+x^{2^n}) = \frac{1-x^{2^{n+1}}}{1-x}\quad(x\ne1).
```

Kalikan dengan $1-x$: faktor pertama menghasilkan $1-x^2$, berikutnya $1-x^4$, terus $1-x^{2^{n+1}}$. Induksi atau teleskop (dari Yunani *tele*, jauh dan *skopein*, melihat; pembatalan berturut-turut) menjelaskan identitas. Pada $x=1$ produk bernilai $2^{n+1}$; hasil bagi tertulis tidak terdefinisi, meski identitas polinomial setelah dikali tetap benar.

### Induksi pada fungsi

Jika suatu fungsi memenuhi $f(x+y)=f(x)f(y)$ untuk semua x,y dalam domainnya, tetapkan $a=f(1)$. Untuk n positif, induksi memberi $f(n)=a^n$.

Basis n=1 benar menurut definisi a. Langkah berikutnya:

```math
f(n+1)=f(n)f(1)=a^na=a^{n+1}.
```

Jika f selalu nol, jangan memaksakan $f(0)=1$; pernyataan yang kita buktikan hanya untuk n positif.

Untuk fungsi lain dengan sifat $f(xy)=f(x)+f(y)$, induksi memberi $f(x^n)=nf(x)$ bagi n positif. Dalam langkah induksi, gunakan

```math
f(x^{n+1})=f(x^n x)=f(x^n)+f(x)=(n+1)f(x).
```

Jika persamaan tersebut berlaku untuk semua real termasuk nol, substitusi x=0 memberi $f(0)=f(0)+f(y)$. Jadi f(y)=0 untuk semua y. Fungsi logaritma nontrivial membutuhkan domain positif.

Untuk fungsi dengan $g(xy)=g(x)g(y)$, basis n=1 juga langsung. Langkah induksi:

```math
g(x^{n+1})=g(x^n)g(x)=g(x)^ng(x)=g(x)^{n+1}.
```

Tidak ada pembagian dengan $g(x)$. Karena itu kasus nilai nol tidak dikecualikan.

## C. Pilihan, koefisien binomial dan penghitung peta

Binomial (Latin *bi*, dua dan *nomen*, nama/suku) berarti dua suku. Faktorial $n!=1\cdot2\cdots n$ menghitung urutan seluruh $n$ objek berbeda; $0!=1$ karena ada satu urutan kosong. Koefisien $\binom nk$ menghitung himpunan bagian berukuran $k$ dari $n$ objek, tanpa memperhatikan urutan:

```math
\binom nk=\frac{n!}{k!(n-k)!},\qquad 0\le k\le n.
```

Bukti: memilih $k$ secara berurutan ada $n(n-1)\cdots(n-k+1)$ cara; setiap himpunan bagian muncul $k!$ kali. Dengan mengambil komplemen, $\binom nk=\binom n{n-k}$. Tetapkan nol bila $k<0$ atau $k>n$. Dengan memilih apakah objek terakhir masuk atau tidak,

```math
\binom {n+1}k=\binom nk+\binom n{k-1}.
```

Ini aturan Pascal dan berlaku juga di tepi tabel memakai konvensi nol. Secara aljabar, gabungkan penyebut $k!(n+1-k)!$; pembilang $n![(n+1-k)+k]=(n+1)!$.

Dalam produk $n$ faktor $(x+y)$, memilih $x$ dari $k$ faktor memberi $x^ky^{n-k}$ dan ada $\binom nk$ pilihan. Maka

```math
(x+y)^n=\sum_{k=0}^n\binom nk x^k y^{n-k}.
```

Ini juga dibuktikan induksi: kalikan ekspansi $n$ dengan $x+y$, gabungkan koefisien berdasarkan Pascal, dan basis $n=0$ bernilai 1. Misalnya koefisien untuk pangkat 3 adalah $1,3,3,1$; pangkat 4: $1,4,6,4,1$; pangkat 5: $1,5,10,10,5,1$. Jadi $(2t-u)^4=16t^4-32t^3u+24t^2u^2-8tu^3+u^4$. Selalu hitung tanda sebagai bagian suku.

Jika himpunan $E$ punya $n$ anggota dan $F$ punya $m$, ada $m^n$ fungsi dari $E$ ke $F$: tiap anggota E mempunyai m pilihan independen. Untuk induksi, satu anggota memberi m; anggota baru memperbanyak jumlah m kali. Bila E kosong ada satu fungsi kosong, bahkan jika F kosong (konvensi kombinatorial $0^0=1$); bila E tidak kosong dan F kosong, tidak ada fungsi. Ini bukan hitungan injeksi: fungsi boleh memakai target yang sama.

## D. Penjumlahan sebagai pengukuran: kerucut

Volume (Latin *volumen*, gulungan; kini ukuran ruang) tidak dihitung dengan mengambil setengah tinggi rata-rata bila penampang berbentuk lingkaran yang luasnya kuadrat radius. Gunakan pendekatan Archimedes: bentuk diapit oleh silinder kecil. Pada kerucut tinggi 1, radius dasar 1, gunakan sumbu x dan putar $y=x$ pada $0\le x\le1$.

![Penampang kerucut dan dua tingkat pendekatan](assets/ch14-01-cone.svg)

Partisi (Latin *partitio*, pembagian) menjadi **tepat $n$** interval $[(k-1)/n,k/n]$, $k=1,\ldots,n$, tiap panjang $1/n$. Luas cakram di ujung kiri $\pi((k-1)/n)^2$, ujung kanan $\pi(k/n)^2$. Karena radius naik, jumlah volume dalam dan luar memenuhi

```math
L_n=\frac{\pi}{n^3}\sum_{k=0}^{n-1}k^2\le V\le
U_n=\frac{\pi}{n^3}\sum_{k=1}^{n}k^2
=\frac\pi6(1+1/n)(2+1/n).
```

Selisih $U_n-L_n=\pi/n\to0$. Karena $U_n\to\pi/3$, $L_n\to\pi/3$ juga; prinsip apit memberi $V=\pi/3$. Ini menggunakan luas/volume yang monoton dan aditif untuk irisan tanpa interior bersama. Kita belum mengklaim teori integral untuk semua fungsi.

Untuk tinggi $h>0$ dan radius $r>0$, radius pada x adalah $rx/h$. Dengan $\Delta x=h/n$, radius titik kanan $rk/n$ dan volume luar $\pi r^2h S_2(n)/n^3$; selisih batas $\pi r^2h/n$. Maka $V=\pi r^2h/3$.

Bukti lain melalui dilatasi campuran $F_{a,b,c}(x,y,z)=(ax,by,cz)$ dengan faktor positif. Kotak berukuran $t,u,v$ berubah menjadi $at,bu,cv$, volume dikali $abc$. Pengapitan oleh jumlah kotak dalam/luar meneruskan faktor ini ke benda yang dapat diaproksimasi dengan kotak (misalnya benda mulus yang kita pakai). Bukan klaim tentang himpunan sembarang tanpa definisi volume.

Secara koordinat kerucut $C(r,h)$ memenuhi $0\le x\le h,\ y^2+z^2\le (rx/h)^2$.

Transformasi balik $x'=x/h,y'=y/r,z'=z/r$ memberi $0\le x'\le1,\ y'^2+z'^2\le x'^2$.

Syarat **x' nonnegatif** penting; hanya $x'^2\le1$ akan memasukkan kerucut kedua.

Kebalikannya substitusi menghasilkan syarat semula, sehingga himpunan tepat sama setelah F.

Faktor $hr^2$ memberi volume yang sama. R1 hlm. 394 mencetak $0\le x'^2\le1$; batas nonnegatif dipulihkan dari definisi hlm. 393.

## E. Luas dan benda putar lain dengan metode apit

Untuk $y=x^p$ pada $[0,h]$, $p=2,3$, jumlah persegi panjang kanan adalah $h^{p+1}S_p(n)/n^{p+1}$; jumlah kiri memakai $0,\ldots,n-1$. Selisih $h^{p+1}/n\to0$. Dengan rumus S2 dan S3, luas masing-masing $h^3/3$ dan $h^4/4$. Misalnya $y=2x^2$ sampai $h=3$ luas $2\cdot27/3=18$. Transformasi $(x,y)\mapsto(x,cy)$, $c>0$, mengalikan luas dengan c: untuk $y=cx^2$ sampai $h$, luas $ch^3/3$. Ini dapat diturunkan langsung dari jumlah.

![Persegi panjang bawah dan atas](assets/ch14-01-rectangles.svg)

Benda putar $y=ax$, $a>0$, pada $[0,h]$ adalah kerucut radius ah. Volumenya $\pi a^2h^3/3$. Untuk $y=\sqrt{x}$, kuadrat radius x, sehingga volume kanan $\pi h^2 S_1(n)/n^2\to\pi h^2/2$, selisih $\pi h^2/n$. Untuk $y=\sqrt{r^2-x^2}$, x dari 0 sampai r, radius turun; sekarang kanan merupakan **batas bawah**, kiri batas atas. Volume kanan

```math
\frac{\pi r}{n}\sum_{k=1}^n\left(r^2-r^2k^2/n^2\right)=\pi r^3[1-S_2(n)/n^3]\to 2\pi r^3/3.
```

Selisih apit $\pi r^3/n$; ini setengah bola. Dua hemisfer identik memberi $4\pi r^3/3$. Perhatikan benda setengah bola, bukan permukaan bola. Hasil konsisten dengan geometri Bab 9.2.

## F. Deret geometri terbatas, tak terbatas dan bilangan kompleks

Deret (*series*, Latin *series*, rangkaian) adalah jumlah suku; barisan (*sequence*) adalah daftar suku. Rasio konstan $c$ pada barisan geometri membuat jumlah parsial $G_n=1+c+\cdots+c^n$. Kalikan $1-c$; suku antara habis, sehingga $G_n=(1-c^{n+1})/(1-c)$ untuk $c\ne1$. Untuk c=1 ada n+1 suku, untuk c=0 hanya 1 (suku konstanta 1). Mulai indeks 1 tanpa suku konstanta memberi $cG_{n-1}$.

Konvergensi (Latin *convergere*, menuju bersama) berarti jumlah parsial mendekati satu nilai, bukan menambahkan simbol tak berhingga sebagai bilangan. Untuk $|c|<1$, $c^{n+1}\to0$. Buktinya untuk $0<|c|<1$, tulis $1/|c|=1+d, d>0$; binomial memberi $(1+d)^n\ge1+nd$, jadi $|c|^n\le1/(1+nd)\to0$. Berlaku pada bilangan kompleks juga sebab $|c^n|=|c|^n$. Maka

```math
\sum_{k=0}^{\infty}c^k=\frac1{1-c},\qquad \sum_{k=1}^{\infty}c^k=\frac c{1-c}.
```

Catatan sumber: R1 p397 mencetak indeks mulai 1 pada formula bernilai $1/(1-c)$, tetapi ekspansi berawal 1. Kami membedakan kedua indeks secara eksplisit.

Jika $c=-2/5$, jumlah berawal 1 bernilai $5/7$ dan jumlah berawal c bernilai $-2/7$. Jika $c=re^{i\theta}$, $0\le r<1$, jumlah parsial $(1-r^{n+1}e^{i(n+1)\theta})/(1-re^{i\theta})$ dan limit $1/(1-re^{i\theta})$; r=0 memberi 1. Contoh c=i/3, limit $1/(1-i/3)=(9+3i)/10$.

Bila $|c|\ge1$ tidak ada limit jumlah parsial: jika limit ada, beda jumlah parsial berturut-turut harus menuju 0, padahal modulus $c^n\ge1$. Contoh c=-1 berosilasi antara 1 dan 0; c=1 tumbuh. Divergensi berarti tidak konvergen; bukan selalu menuju $+\infty$.

Jika $c^m=1$ dan $c\ne1$, $\sum_{k=0}^{m-1}c^k=0$ dari rumus jumlah **terbatas**. Untuk $c=e^{2\pi i/m}$, berlaku m≥2; m=1 memberi c=1 dan jumlah 1. Ini menjelaskan simetri akar satuan tanpa menyamakan jumlah terbatas dengan deret tak berhingga.

## G. Kelompok suku: harmonik, kuadrat terbalik dan perjalanan memantul

Deret harmonik $\sum_{k=1}^\infty 1/k$ divergen meski suku menuju nol.

Kelompokkan setelah suku pertama: $1/2;\ 1/3+1/4;\ 1/5+\cdots+1/8$; tiap kelompok dari $2^{d-1}+1$ sampai $2^d$ punya $2^{d-1}$ suku, masing-masing ≥$1/2^d$, jumlah ≥1/2.

Setelah D kelompok jumlah ≥ $1+D/2$.

Varian pengelompokan pertama dua suku, lalu empat, delapan, dst, berakhir pada $2^{d+1}-2$; tiap kelompok $2^d$ suku bernilai setidaknya $2^d/(2^{d+1}-2)>1/2$.

Kedua cara menjamin pertumbuhan tak terbatas.

Sebaliknya $\sum 1/k^2$ positif dan meningkat, tetapi kelompok $k=2^d,\ldots,2^{d+1}-1$ berisi $2^d$ suku, tiap suku ≤$1/2^{2d}$. Dengan suku pertama, jumlah ≤ $1+\sum_{d=1}^\infty(1/2)^d=2$. Barisan meningkat dan berbatas atas konvergen (sifat kelengkapan real); kita belum menghitung nilai tepatnya. Suku menuju nol perlu untuk konvergen, tetapi tidak cukup.

![Kelompok dyadik](assets/ch14-01-dyadic.svg)

### Model perjalanan memantul

Perhatikan dua skenario yang berbeda.

**Skenario pertama: dilempar dari tanah.** Benda naik ke ketinggian h lalu jatuh ke tanah. Sentuhan pertama terjadi setelah jarak 2h. Jika tinggi pantulan berikutnya dikalikan rasio $q\in[0,1)$, setiap pantulan menambah jarak dua kali tingginya.

Jarak hingga sentuhan ke-m adalah

```math
D_m=2h(1+q+\cdots+q^{m-1})=\frac{2h(1-q^m)}{1-q}.
```

**Skenario kedua: dijatuhkan dari ketinggian h.** Sentuhan pertama hanya menempuh h. Pantulan berikutnya menambah jarak naik dan turun.

```math
D_m=h+2h\sum_{j=1}^{m-1}q^j.
```

Pada limit, gunakan deret geometri yang dimulai dengan q, bukan dengan 1:

```math
D_\infty=h+\frac{2hq}{1-q}=\frac{h(1+q)}{1-q}.
```

Contoh h=8 dan q=1/2. Pada sentuhan ketiga:

- Skenario lemparan: $16(1+1/2+1/4)=28$.
- Skenario jatuh: $8+16(1/2+1/4)=20$.

Jarak total model masing-masing 32 dan 24.

Jika q=0, tidak terjadi pantulan fisik berikutnya, walaupun suku tambahan dalam model nol. Jika q=1, tidak ada peluruhan dan jarak bertambah tanpa batas. Model ini menghitung jarak, bukan durasi pantulan, gesekan atau dinamika benda secara lengkap.

## H. Latihan bertahap

Kerjakan dengan menuliskan batas indeks, rumus, substitusi dan hasil. Untuk soal volume, nyatakan satuan kubik; untuk luas, satuan persegi.

1. Hitung $\sum_{k=1}^{4} k$.
2. Hitung $\sum_{k=1}^{4} k^2$.
3. Hitung $\sum_{k=1}^{4} k^3$.
4. Hitung $\sum_{k=1}^{4} (2k-1)$.
5. Hitung $\sum_{k=1}^{4} (2k-1)^2$.
6. Hitung $\sum_{k=1}^{7} k$.
7. Hitung $\sum_{k=1}^{7} k^2$.
8. Hitung $\sum_{k=1}^{7} k^3$.
9. Hitung $\sum_{k=1}^{7} (2k-1)$.
10. Hitung $\sum_{k=1}^{7} (2k-1)^2$.
11. Hitung $\sum_{k=1}^{9} k$.
12. Hitung $\sum_{k=1}^{9} k^2$.
13. Hitung $\sum_{k=1}^{9} k^3$.
14. Hitung $\sum_{k=1}^{9} (2k-1)$.
15. Hitung $\sum_{k=1}^{9} (2k-1)^2$.
16. Hitung $\sum_{k=1}^{12} k$.
17. Hitung $\sum_{k=1}^{12} k^2$.
18. Hitung $\sum_{k=1}^{12} k^3$.
19. Hitung $\sum_{k=1}^{12} (2k-1)$.
20. Hitung $\sum_{k=1}^{12} (2k-1)^2$.
21. Hitung $\sum_{k=1}^{14} k$.
22. Hitung $\sum_{k=1}^{14} k^2$.
23. Hitung $\sum_{k=1}^{14} k^3$.
24. Hitung $\sum_{k=1}^{14} (2k-1)$.
25. Hitung $\sum_{k=1}^{14} (2k-1)^2$.
26. Hitung $\sum_{k=1}^{18} k$.
27. Hitung $\sum_{k=1}^{18} k^2$.
28. Hitung $\sum_{k=1}^{18} k^3$.
29. Hitung $\sum_{k=1}^{18} (2k-1)$.
30. Hitung $\sum_{k=1}^{18} (2k-1)^2$.
31. Hitung $\sum_{k=1}^{21} k$.
32. Hitung $\sum_{k=1}^{21} k^2$.
33. Hitung $\sum_{k=1}^{21} k^3$.
34. Hitung $\sum_{k=1}^{21} (2k-1)$.
35. Hitung $\sum_{k=1}^{21} (2k-1)^2$.
36. Hitung $\sum_{k=1}^{25} k$.
37. Hitung $\sum_{k=1}^{25} k^2$.
38. Hitung $\sum_{k=1}^{25} k^3$.
39. Hitung $\sum_{k=1}^{25} (2k-1)$.
40. Hitung $\sum_{k=1}^{25} (2k-1)^2$.
41. Hitung $\sum_{k=1}^{30} k$.
42. Hitung $\sum_{k=1}^{30} k^2$.
43. Hitung $\sum_{k=1}^{30} k^3$.
44. Hitung $\sum_{k=1}^{30} (2k-1)$.
45. Hitung $\sum_{k=1}^{30} (2k-1)^2$.
46. Hitung $\sum_{k=1}^{35} k$.
47. Hitung $\sum_{k=1}^{35} k^2$.
48. Hitung $\sum_{k=1}^{35} k^3$.
49. Hitung $\sum_{k=1}^{35} (2k-1)$.
50. Hitung $\sum_{k=1}^{35} (2k-1)^2$.
51. Hitung $\binom{5}{2}$.
52. Hitung $\binom{6}{4}$.
53. Hitung $\binom{7}{3}$.
54. Hitung $\binom{8}{2}$.
55. Hitung $\binom{9}{4}$.
56. Hitung $\binom{10}{5}$.
57. Hitung $\binom{11}{2}$.
58. Hitung $\binom{12}{6}$.
59. Hitung $\binom{13}{4}$.
60. Hitung $\binom{14}{5}$.
61. Hitung $\binom{15}{7}$.
62. Hitung $\binom{16}{4}$.
63. Hitung $\binom{7}{0}$.
64. Hitung $\binom{8}{8}$.
65. Hitung $\binom{5}{-1}$.
66. Hitung $\binom{6}{7}$.
67. Berapa banyak fungsi dari himpunan 7 anggota ke himpunan 2 anggota?
68. Berapa banyak fungsi dari himpunan 4 anggota ke himpunan 3 anggota?
69. Berapa banyak fungsi dari himpunan 5 anggota ke himpunan 4 anggota?
70. Berapa banyak fungsi dari himpunan 3 anggota ke himpunan 5 anggota?
71. Berapa banyak fungsi dari himpunan 2 anggota ke himpunan 6 anggota?
72. Berapa banyak fungsi dari himpunan 3 anggota ke himpunan 0 anggota?
73. Berapa banyak fungsi dari himpunan 0 anggota ke himpunan 7 anggota?
74. Berapa banyak fungsi dari himpunan 0 anggota ke himpunan 0 anggota?
75. Tuliskan koefisien berurutan $(x+y)^{3}$ mulai dari pangkat x terbesar.
76. Tuliskan koefisien berurutan $(x+y)^{4}$ mulai dari pangkat x terbesar.
77. Tuliskan koefisien berurutan $(x+y)^{5}$ mulai dari pangkat x terbesar.
78. Tuliskan koefisien berurutan $(x+y)^{6}$ mulai dari pangkat x terbesar.
79. Tuliskan koefisien berurutan $(x+y)^{7}$ mulai dari pangkat x terbesar.
80. Tuliskan koefisien berurutan $(x+y)^{8}$ mulai dari pangkat x terbesar.
81. Luas bawah $y=x^2$ sampai x=3?
82. Luas bawah $y=x^3$ sampai x=3?
83. Volume kerucut tinggi 3 dan radius 2?
84. Luas bawah $y=x^2$ sampai x=4?
85. Luas bawah $y=x^3$ sampai x=4?
86. Volume kerucut tinggi 4 dan radius 3?
87. Luas bawah $y=x^2$ sampai x=6?
88. Luas bawah $y=x^3$ sampai x=6?
89. Volume kerucut tinggi 6 dan radius 4?
90. Luas bawah $y=x^2$ sampai x=2?
91. Luas bawah $y=x^3$ sampai x=2?
92. Volume kerucut tinggi 2 dan radius 5?
93. Luas bawah $y=x^2$ sampai x=7?
94. Luas bawah $y=x^3$ sampai x=7?
95. Volume kerucut tinggi 7 dan radius 3?
96. Luas bawah $y=x^2$ sampai x=8?
97. Luas bawah $y=x^3$ sampai x=8?
98. Volume kerucut tinggi 8 dan radius 2?
99. Luas bawah $y=x^2$ sampai x=9?
100. Luas bawah $y=x^3$ sampai x=9?
101. Volume kerucut tinggi 9 dan radius 6?
102. Luas bawah $y=x^2$ sampai x=5?
103. Luas bawah $y=x^3$ sampai x=5?
104. Volume kerucut tinggi 5 dan radius 7?
105. Putar y=4x pada [0,2] terhadap x. Volume?
106. Putar y=√x pada [0,2]. Volume?
107. Volume hemisfer dengan radius 2?
108. Luas bawah y=4x² pada [0,2]?
109. Putar y=2x pada [0,3] terhadap x. Volume?
110. Putar y=√x pada [0,3]. Volume?
111. Volume hemisfer dengan radius 3?
112. Luas bawah y=2x² pada [0,3]?
113. Putar y=5x pada [0,4] terhadap x. Volume?
114. Putar y=√x pada [0,4]. Volume?
115. Volume hemisfer dengan radius 4?
116. Luas bawah y=5x² pada [0,4]?
117. Putar y=2x pada [0,5] terhadap x. Volume?
118. Putar y=√x pada [0,5]. Volume?
119. Volume hemisfer dengan radius 5?
120. Luas bawah y=2x² pada [0,5]?
121. Putar y=3x pada [0,6] terhadap x. Volume?
122. Putar y=√x pada [0,6]. Volume?
123. Volume hemisfer dengan radius 6?
124. Luas bawah y=3x² pada [0,6]?
125. Putar y=2x pada [0,7] terhadap x. Volume?
126. Putar y=√x pada [0,7]. Volume?
127. Volume hemisfer dengan radius 7?
128. Luas bawah y=2x² pada [0,7]?
129. Nilai deret geometri c=1/2 mulai k=0 dan k=1?
130. Nilai deret geometri c=2/3 mulai k=0 dan k=1?
131. Nilai deret geometri c=3/7 mulai k=0 dan k=1?
132. Nilai deret geometri c=4/9 mulai k=0 dan k=1?
133. Nilai deret geometri c=5/8 mulai k=0 dan k=1?
134. Nilai deret geometri c=7/10 mulai k=0 dan k=1?
135. Nilai deret geometri c=-1/2 mulai k=0 dan k=1?
136. Nilai deret geometri c=-2/3 mulai k=0 dan k=1?
137. Nilai deret geometri c=-3/7 mulai k=0 dan k=1?
138. Nilai deret geometri c=-4/9 mulai k=0 dan k=1?
139. Nilai deret geometri c=-5/8 mulai k=0 dan k=1?
140. Nilai deret geometri c=-7/10 mulai k=0 dan k=1?
141. Nilai deret geometri c=0/3 mulai k=0 dan k=1?
142. Dijatuhkan dari 4, pantulan 1/2 tinggi sebelumnya. Jarak sampai kontak ke-3?
143. Dijatuhkan dari 4, pantulan 1/2 tinggi sebelumnya. Jarak sampai kontak ke-5?
144. Dijatuhkan dari 4, pantulan 1/2 tinggi sebelumnya. Jarak sampai kontak ke-20?
145. Benda dilempar ke atas setinggi 4, rasio 1/2. Jarak total model?
146. Dijatuhkan dari 6, pantulan 1/3 tinggi sebelumnya. Jarak sampai kontak ke-3?
147. Dijatuhkan dari 6, pantulan 1/3 tinggi sebelumnya. Jarak sampai kontak ke-5?
148. Dijatuhkan dari 6, pantulan 1/3 tinggi sebelumnya. Jarak sampai kontak ke-20?
149. Benda dilempar ke atas setinggi 6, rasio 1/3. Jarak total model?
150. Dijatuhkan dari 8, pantulan 1/4 tinggi sebelumnya. Jarak sampai kontak ke-3?
151. Dijatuhkan dari 8, pantulan 1/4 tinggi sebelumnya. Jarak sampai kontak ke-5?
152. Dijatuhkan dari 8, pantulan 1/4 tinggi sebelumnya. Jarak sampai kontak ke-20?
153. Benda dilempar ke atas setinggi 8, rasio 1/4. Jarak total model?
154. Dijatuhkan dari 10, pantulan 1/5 tinggi sebelumnya. Jarak sampai kontak ke-3?
155. Dijatuhkan dari 10, pantulan 1/5 tinggi sebelumnya. Jarak sampai kontak ke-5?
156. Dijatuhkan dari 10, pantulan 1/5 tinggi sebelumnya. Jarak sampai kontak ke-20?
157. Benda dilempar ke atas setinggi 10, rasio 1/5. Jarak total model?
158. Dijatuhkan dari 12, pantulan 1/2 tinggi sebelumnya. Jarak sampai kontak ke-3?
159. Dijatuhkan dari 12, pantulan 1/2 tinggi sebelumnya. Jarak sampai kontak ke-5?
160. Dijatuhkan dari 12, pantulan 1/2 tinggi sebelumnya. Jarak sampai kontak ke-20?
161. Benda dilempar ke atas setinggi 12, rasio 1/2. Jarak total model?
162. Dijatuhkan dari 14, pantulan 1/3 tinggi sebelumnya. Jarak sampai kontak ke-3?
163. Dijatuhkan dari 14, pantulan 1/3 tinggi sebelumnya. Jarak sampai kontak ke-5?
164. Dijatuhkan dari 14, pantulan 1/3 tinggi sebelumnya. Jarak sampai kontak ke-20?
165. Benda dilempar ke atas setinggi 14, rasio 1/3. Jarak total model?

## I. Evaluasi penguasaan

Tutup bagian solusi dan jelaskan alasan setiap jawaban.

1. Buktikan jumlah 1+3+…+(2n−1)=n² dengan induksi, bukan rumus S1.
2. Buktikan identitas jumlah kuadrat ganjil dengan induksi.
3. Buktikan 6 membagi n(n²+5).
4. Tuliskan S2(2n) dan S3(m−1).
5. Tuliskan jumlah ganjil hingga indeks 2n dan m.
6. Buktikan identitas produk pangkat dua sampai x^(2^n), periksa x=1.
7. Dalam klaim g(x+y)=g(x)g(y), apa g(8)?
8. Jika f(xy)=f(x)+f(y) untuk semua real, apa f(3)?
9. Buktikan f(x^n)=f(x)^n jika f(xy)=f(x)f(y).
10. Mengapa induksi klaim semua kelereng sama warna gagal?
11. Tuliskan G_5 untuk c=−1 dan c=1.
12. Jika c=2i/5, jumlah deret dari k=0?
13. Untuk c=e^(2πi/7), jumlah tujuh pangkat dari k=0?
14. Untuk c=e^(2πi/1), jumlah satu pangkat?
15. Mengapa 1/k→0 tidak cukup agar jumlah konvergen?
16. Mengapa jumlah 1/k² dibatasi 2?
17. Dari kerucut unit, buktikan faktor volume r²h lewat koordinat.
18. Sebutkan syarat mengapa sisi kanan penampang hemisfer menjadi batas bawah.
19. Volume benda putar y=√x dari 0 sampai 2 dengan n=4; beri batas atas dan bawah.
20. Buktikan c^n→0 untuk |c|<1 termasuk kompleks.
21. Apa beda jumlah parsial dengan nilai deret tak hingga?
22. Berapa jumlah parsial ∑ dari k=0 hingga 4 untuk c=2?
23. Jika x=1 dalam produk pangkat dua, mengapa tidak boleh membagi 1−x?
24. Sebuah bukti induksi memulai n=4. Apakah menyimpulkan pernyataan untuk n=2?
25. Jika deret geometri mulai k=1 dengan c=1/4, apa nilainya?

## J. Solusi latihan dan evaluasi

### Latihan

1. Substitusi n=4 ke rumus S1 memberi 10.
2. Substitusi n=4 ke rumus S2 memberi 30.
3. Substitusi n=4 ke rumus S3 memberi 100.
4. Substitusi n=4 ke rumus jumlah ganjil memberi 16.
5. Substitusi n=4 ke rumus kuadrat ganjil memberi 84.
6. Substitusi n=7 ke rumus S1 memberi 28.
7. Substitusi n=7 ke rumus S2 memberi 140.
8. Substitusi n=7 ke rumus S3 memberi 784.
9. Substitusi n=7 ke rumus jumlah ganjil memberi 49.
10. Substitusi n=7 ke rumus kuadrat ganjil memberi 455.
11. Substitusi n=9 ke rumus S1 memberi 45.
12. Substitusi n=9 ke rumus S2 memberi 285.
13. Substitusi n=9 ke rumus S3 memberi 2025.
14. Substitusi n=9 ke rumus jumlah ganjil memberi 81.
15. Substitusi n=9 ke rumus kuadrat ganjil memberi 969.
16. Substitusi n=12 ke rumus S1 memberi 78.
17. Substitusi n=12 ke rumus S2 memberi 650.
18. Substitusi n=12 ke rumus S3 memberi 6084.
19. Substitusi n=12 ke rumus jumlah ganjil memberi 144.
20. Substitusi n=12 ke rumus kuadrat ganjil memberi 2300.
21. Substitusi n=14 ke rumus S1 memberi 105.
22. Substitusi n=14 ke rumus S2 memberi 1015.
23. Substitusi n=14 ke rumus S3 memberi 11025.
24. Substitusi n=14 ke rumus jumlah ganjil memberi 196.
25. Substitusi n=14 ke rumus kuadrat ganjil memberi 3654.
26. Substitusi n=18 ke rumus S1 memberi 171.
27. Substitusi n=18 ke rumus S2 memberi 2109.
28. Substitusi n=18 ke rumus S3 memberi 29241.
29. Substitusi n=18 ke rumus jumlah ganjil memberi 324.
30. Substitusi n=18 ke rumus kuadrat ganjil memberi 7770.
31. Substitusi n=21 ke rumus S1 memberi 231.
32. Substitusi n=21 ke rumus S2 memberi 3311.
33. Substitusi n=21 ke rumus S3 memberi 53361.
34. Substitusi n=21 ke rumus jumlah ganjil memberi 441.
35. Substitusi n=21 ke rumus kuadrat ganjil memberi 12341.
36. Substitusi n=25 ke rumus S1 memberi 325.
37. Substitusi n=25 ke rumus S2 memberi 5525.
38. Substitusi n=25 ke rumus S3 memberi 105625.
39. Substitusi n=25 ke rumus jumlah ganjil memberi 625.
40. Substitusi n=25 ke rumus kuadrat ganjil memberi 20825.
41. Substitusi n=30 ke rumus S1 memberi 465.
42. Substitusi n=30 ke rumus S2 memberi 9455.
43. Substitusi n=30 ke rumus S3 memberi 216225.
44. Substitusi n=30 ke rumus jumlah ganjil memberi 900.
45. Substitusi n=30 ke rumus kuadrat ganjil memberi 35990.
46. Substitusi n=35 ke rumus S1 memberi 630.
47. Substitusi n=35 ke rumus S2 memberi 14910.
48. Substitusi n=35 ke rumus S3 memberi 396900.
49. Substitusi n=35 ke rumus jumlah ganjil memberi 1225.
50. Substitusi n=35 ke rumus kuadrat ganjil memberi 57155.
51. Faktorial n!/(k!(n−k)!) = 10; juga jumlah dua entri Pascal sebelumnya.
52. Faktorial n!/(k!(n−k)!) = 15; juga jumlah dua entri Pascal sebelumnya.
53. Faktorial n!/(k!(n−k)!) = 35; juga jumlah dua entri Pascal sebelumnya.
54. Faktorial n!/(k!(n−k)!) = 28; juga jumlah dua entri Pascal sebelumnya.
55. Faktorial n!/(k!(n−k)!) = 126; juga jumlah dua entri Pascal sebelumnya.
56. Faktorial n!/(k!(n−k)!) = 252; juga jumlah dua entri Pascal sebelumnya.
57. Faktorial n!/(k!(n−k)!) = 55; juga jumlah dua entri Pascal sebelumnya.
58. Faktorial n!/(k!(n−k)!) = 924; juga jumlah dua entri Pascal sebelumnya.
59. Faktorial n!/(k!(n−k)!) = 715; juga jumlah dua entri Pascal sebelumnya.
60. Faktorial n!/(k!(n−k)!) = 2002; juga jumlah dua entri Pascal sebelumnya.
61. Faktorial n!/(k!(n−k)!) = 6435; juga jumlah dua entri Pascal sebelumnya.
62. Faktorial n!/(k!(n−k)!) = 1820; juga jumlah dua entri Pascal sebelumnya.
63. Faktorial n!/(k!(n−k)!) = 1; juga jumlah dua entri Pascal sebelumnya.
64. Faktorial n!/(k!(n−k)!) = 1; juga jumlah dua entri Pascal sebelumnya.
65. Nol; indeks di luar batas.
66. Nol; indeks di luar batas.
67. 2^7 = 128, menggunakan satu pilihan kosong saat domain kosong.
68. 3^4 = 81, menggunakan satu pilihan kosong saat domain kosong.
69. 4^5 = 1024, menggunakan satu pilihan kosong saat domain kosong.
70. 5^3 = 125, menggunakan satu pilihan kosong saat domain kosong.
71. 6^2 = 36, menggunakan satu pilihan kosong saat domain kosong.
72. 0^3 = 0, menggunakan satu pilihan kosong saat domain kosong.
73. 7^0 = 1, menggunakan satu pilihan kosong saat domain kosong.
74. 0^0 = 1, menggunakan satu pilihan kosong saat domain kosong.
75. Baris Pascal: 1, 3, 3, 1; suku ke-j adalah koefisien dikali x^(n−j)y^j.
76. Baris Pascal: 1, 4, 6, 4, 1; suku ke-j adalah koefisien dikali x^(n−j)y^j.
77. Baris Pascal: 1, 5, 10, 10, 5, 1; suku ke-j adalah koefisien dikali x^(n−j)y^j.
78. Baris Pascal: 1, 6, 15, 20, 15, 6, 1; suku ke-j adalah koefisien dikali x^(n−j)y^j.
79. Baris Pascal: 1, 7, 21, 35, 35, 21, 7, 1; suku ke-j adalah koefisien dikali x^(n−j)y^j.
80. Baris Pascal: 1, 8, 28, 56, 70, 56, 28, 8, 1; suku ke-j adalah koefisien dikali x^(n−j)y^j.
81. Gunakan apit, hasil 27/3 = 9.
82. Gunakan apit, hasil 81/4.
83. πr²h/3 = 12π/3.
84. Gunakan apit, hasil 64/3.
85. Gunakan apit, hasil 256/4 = 64.
86. πr²h/3 = 36π/3.
87. Gunakan apit, hasil 216/3 = 72.
88. Gunakan apit, hasil 1296/4 = 324.
89. πr²h/3 = 96π/3.
90. Gunakan apit, hasil 8/3.
91. Gunakan apit, hasil 16/4 = 4.
92. πr²h/3 = 50π/3.
93. Gunakan apit, hasil 343/3.
94. Gunakan apit, hasil 2401/4.
95. πr²h/3 = 63π/3.
96. Gunakan apit, hasil 512/3.
97. Gunakan apit, hasil 4096/4 = 1024.
98. πr²h/3 = 32π/3.
99. Gunakan apit, hasil 729/3 = 243.
100. Gunakan apit, hasil 6561/4.
101. πr²h/3 = 324π/3.
102. Gunakan apit, hasil 125/3.
103. Gunakan apit, hasil 625/4.
104. πr²h/3 = 245π/3.
105. πa²h³/3 = 128π/3.
106. πh²/2 = 4π/2.
107. 2πr³/3 = 16π/3.
108. Dilatasi vertikal a: 32/3.
109. πa²h³/3 = 108π/3.
110. πh²/2 = 9π/2.
111. 2πr³/3 = 54π/3.
112. Dilatasi vertikal a: 54/3.
113. πa²h³/3 = 1600π/3.
114. πh²/2 = 16π/2.
115. 2πr³/3 = 128π/3.
116. Dilatasi vertikal a: 320/3.
117. πa²h³/3 = 500π/3.
118. πh²/2 = 25π/2.
119. 2πr³/3 = 250π/3.
120. Dilatasi vertikal a: 250/3.
121. πa²h³/3 = 1944π/3.
122. πh²/2 = 36π/2.
123. 2πr³/3 = 432π/3.
124. Dilatasi vertikal a: 648/3.
125. πa²h³/3 = 1372π/3.
126. πh²/2 = 49π/2.
127. 2πr³/3 = 686π/3.
128. Dilatasi vertikal a: 686/3.
129. Masing-masing q/(q−p)=2/1 dan p/(q−p)=1/1.
130. Masing-masing q/(q−p)=3/1 dan p/(q−p)=2/1.
131. Masing-masing q/(q−p)=7/4 dan p/(q−p)=3/4.
132. Masing-masing q/(q−p)=9/5 dan p/(q−p)=4/5.
133. Masing-masing q/(q−p)=8/3 dan p/(q−p)=5/3.
134. Masing-masing q/(q−p)=10/3 dan p/(q−p)=7/3.
135. Masing-masing q/(q−p)=2/3 dan p/(q−p)=-1/3.
136. Masing-masing q/(q−p)=3/5 dan p/(q−p)=-2/5.
137. Masing-masing q/(q−p)=7/10 dan p/(q−p)=-3/10.
138. Masing-masing q/(q−p)=9/13 dan p/(q−p)=-4/13.
139. Masing-masing q/(q−p)=8/13 dan p/(q−p)=-5/13.
140. Masing-masing q/(q−p)=10/17 dan p/(q−p)=-7/17.
141. Masing-masing q/(q−p)=3/3 dan p/(q−p)=0/3.
142. h+2h∑q₀^k = 4+8(1-2^(-2))/(2-1), dengan q₀=1/2.
143. h+2h∑q₀^k = 4+8(1-2^(-4))/(2-1), dengan q₀=1/2.
144. h+2h∑q₀^k = 4+8(1-2^(-19))/(2-1), dengan q₀=1/2.
145. 2h/(1−1/2)=16/1.
146. h+2h∑q₀^k = 6+12(1-3^(-2))/(3-1), dengan q₀=1/3.
147. h+2h∑q₀^k = 6+12(1-3^(-4))/(3-1), dengan q₀=1/3.
148. h+2h∑q₀^k = 6+12(1-3^(-19))/(3-1), dengan q₀=1/3.
149. 2h/(1−1/3)=36/2.
150. h+2h∑q₀^k = 8+16(1-4^(-2))/(4-1), dengan q₀=1/4.
151. h+2h∑q₀^k = 8+16(1-4^(-4))/(4-1), dengan q₀=1/4.
152. h+2h∑q₀^k = 8+16(1-4^(-19))/(4-1), dengan q₀=1/4.
153. 2h/(1−1/4)=64/3.
154. h+2h∑q₀^k = 10+20(1-5^(-2))/(5-1), dengan q₀=1/5.
155. h+2h∑q₀^k = 10+20(1-5^(-4))/(5-1), dengan q₀=1/5.
156. h+2h∑q₀^k = 10+20(1-5^(-19))/(5-1), dengan q₀=1/5.
157. 2h/(1−1/5)=100/4.
158. h+2h∑q₀^k = 12+24(1-2^(-2))/(2-1), dengan q₀=1/2.
159. h+2h∑q₀^k = 12+24(1-2^(-4))/(2-1), dengan q₀=1/2.
160. h+2h∑q₀^k = 12+24(1-2^(-19))/(2-1), dengan q₀=1/2.
161. 2h/(1−1/2)=48/1.
162. h+2h∑q₀^k = 14+28(1-3^(-2))/(3-1), dengan q₀=1/3.
163. h+2h∑q₀^k = 14+28(1-3^(-4))/(3-1), dengan q₀=1/3.
164. h+2h∑q₀^k = 14+28(1-3^(-19))/(3-1), dengan q₀=1/3.
165. 2h/(1−1/3)=84/2.

### Evaluasi

1. Basis 1; selisih (n+1)²−n²=2n+1, persis suku baru.
2. Basis (4−1)/3=1. Selisih kandidat (4n³−n)/3 pada n+1 adalah (2n+1)².
3. Basis 6; beda langkah =3n(n+1)+6, kelipatan 6.
4. 2n(2n+1)(4n+1)/6 dan [(m−1)m/2]².
5. 4n² dan m².
6. Kalikan 1−x; beruntun 1−x², 1−x⁴,..., 1−x^(2^(n+1)). x=1 produk 2^(n+1).
7. g(1)^8; ulangi persamaan dengan y=1.
8. Nol: x=0 memberi f(0)=f(0)+f(3).
9. Basis 1; f(x^(n+1))=f(x^n)f(x), pakai hipotesis. Tidak ada pembagian.
10. Kelompok awal dan akhir tidak beririsan pada langkah n=1→2.
11. 0 dan 6, masing-masing enam suku.
12. 1/(1−2i/5)=(25+10i)/29.
13. 0, karena c^7=1 dan c≠1.
14. 1, kasus c=1.
15. Kelompok harmonik dyadik masing-masing ≥1/2.
16. Kelompok k=2^d hingga 2^(d+1)−1 berjumlah ≤2^(−d); tambah suku pertama.
17. x'=x/h,y'=y/r,z'=z/r; 0≤x'≤1, y'²+z'²≤x'². Faktor kotak hr².
18. r²−x² menurun di [0,r], sehingga penampang ujung kanan paling kecil.
19. U/π=4 S1(4)/16=2,5; L/π=4 S1(3)/16=1,5. Limit 2π.
20. |c|=0 langsung; lainnya kebalikan =1+d, Bernoulli (1+d)^n≥1+nd.
21. Jumlah parsial berhingga; nilai deret ialah limit bila ada.
22. 31. Deret tak hingga tidak konvergen.
23. Penyebut nol; gunakan produk langsung.
24. Tidak. Hanya menjangkau n≥4.
25. (1/4)/(3/4)=1/3; bukan 4/3.

## K. Audit sumber dan batas pengetahuan

R1 §16.1 hlm. 383–388: induksi, sigma, fungsi, pilihan, Pascal/binomial, jumlah dan produk, keterbagian, contoh salah, peta. §16.2 hlm. 388–396: pendekatan silinder, koordinat/dilatasi campuran, kerucut unit dan umum, kurva akar, hemisfer/bola, persegi panjang di bawah kurva pangkat 2 dan 3, variasi faktor vertikal. §16.3 hlm. 396–399: deret berhingga dan limit, rasio real positif/negatif/kompleks, bentuk polar dan akar kesatuan, dua pengelompokan, aplikasi pantulan.

Catatan koreksi indeks dan tanda batas didasarkan pada pemeriksaan visual halaman.

Pemahaman batas volume mengasumsikan ukuran bentuk elementer; konvergensi barisan menggunakan kelengkapan bilangan real.

Kalkulus akan mengembangkan definisi limit dan integral secara sistematik.

### Istilah tambahan

- **Aproksimasi:** dari Latin *approximare*, mendekat. Nilai pendekatan yang dapat disertai batas galat.
- **Galat:** selisih nilai pendekatan dan nilai tepat, bukan otomatis kesalahan logika.
- **Identitas:** dari Latin *identitas*, kesamaan. Berlaku untuk semua nilai dalam domain, tidak sama dengan persamaan yang meminta solusi.
- **Harmonik:** dari Yunani *harmonia*, keselarasan. Nama ini berkaitan dengan relasi rasio; di sini kita mempelajari jumlah kebalikan bilangan asli.
- **Hemisfer:** dari Yunani *hemi*, separuh, dan *sphaira*, bola. Artinya setengah bola.
- **Dyadik:** dari Yunani *dyas*, dua. Pengelompokan yang memakai bilangan berpangkat dua.
- **Rasio:** dari Latin *ratio*, perhitungan atau perbandingan. Dalam model pantulan, rasio merupakan faktor pengali ketinggian.

**Tolok ukur:** mampu membuktikan rumus, menemukan langkah induksi yang gagal, menyatakan indeks dengan tepat, mengapit benda putar dengan dua jumlah, memisah deret berhingga dari konvergensi, dan menjelaskan kapan formula tidak berlaku.
