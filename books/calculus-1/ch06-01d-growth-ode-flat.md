# Bab 6.1 D — Pertumbuhan, persamaan diferensial, dan fungsi datar

## 6.1 D.1 Perbandingan pertumbuhan dengan limit

Kita telah membuktikan turunan eksponensial dan logaritma tanpa integral. Sekarang kita memakai teorema itu untuk memahami laju pertumbuhan dan persamaan yang menyatakan hubungan antara suatu fungsi dengan turunannya.

Namun kita mulai dengan hasil asimtotik yang tidak memerlukan kalkulus lanjut. Kata *asimtotik* berasal dari Yunani *asymptōtos*, tidak berjumpa; sekarang artinya perilaku ketika argumen mendekati batas tertentu, misalnya tak hingga.

Precalculus telah membuktikan bahwa eksponensial basis tetap $b\gt 1$ mengalahkan setiap pangkat positif tetap. Untuk meninjau bukti, misal $m\ge0$ bilangan bulat, $k\gt 0$ dan $n$ bilangan asli. Dari ekspansi binomial, dengan $c=e^k-1\gt 0$,

```math
e^{kn}=(1+c)^n\ge \binom n{m+1}c^{m+1}.
```

Untuk $n\ge2(m+1)$, setiap faktor dalam $n(n-1)\cdots(n-m)$ paling sedikit $n/2$. Maka

```math
\frac{e^{kn}}{n^m}\ge
\frac{c^{m+1}}{2^{m+1}(m+1)!}n\longrightarrow+\infty.
```

Untuk $x$ real besar, pilih $n=\lfloor x\rfloor$. Karena $e^{kx}\ge e^{kn}$ dan $x^m\le(n+1)^m$, diperoleh limit yang sama; faktor $n^m/(n+1)^m\to1$. Untuk pangkat real tetap $r\gt 0$, pilih $m$ bilangan bulat dengan $m\ge r$, dan gunakan $x^r\le x^m$ ketika $x\ge1$.

Kesimpulan yang akan kita perlukan:

```math
\lim_{x\to+\infty}x^r e^{-kx}=0\quad(k\gt 0),
\qquad
\lim_{x\to+\infty}\frac{(\ln x)^r}{x^k}=0\quad(r,k\gt 0).
```

Pernyataan kedua mengikuti pernyataan pertama dengan $u=\ln x$, sehingga $x=e^u$ dan $u\to+\infty$. Mengganti $x=1/t$ memberikan $t^k|\ln t|^r\to0$ ketika $t\to0^+$.

Contoh: $x^x=\exp(x\ln x)$ pada $x\gt 0$ menuju 1 ketika $x\to0^+$ karena $x\ln x\to0$. Sebaliknya $x^x/e^{5x}=\exp[x(\ln x-5)]$ menuju tak hingga saat $x\to+\infty$.

### Klasifikasi pertumbuhan

Untuk $f,g$ positif pada akhirnya dan keduanya menuju $+\infty$, katakan $f$ tumbuh lebih cepat dari $g$ bila $f/g\to+\infty$. Katakan orde pertumbuhan sama bila $f/g\to C$ dengan $0\lt C\lt \infty$. Tidak semua pasangan fungsi dapat dibandingkan dengan tiga kategori tersebut.

Misalnya $f(x)=x(2+\sin x)$ dan $g(x)=x$ untuk $x\gt 0$. Keduanya menuju tak hingga, tetapi rasionya $2+\sin x$ berosilasi antara 1 dan 3. Tidak ada kategori rasio-limit yang berlaku.

Jika $f/g\to+\infty$, maka $(f+g)/f=1+g/f\to1$. Penambahan bagian lebih lambat tidak mengubah orde dominan. Jika $\ln f/\ln g\ge c\gt 1$ untuk semua $x$ cukup besar, maka $f/g\ge g^{c-1}\to+\infty$. Syarat log berguna untuk membandingkan pangkat bertingkat.

Contoh urutan bertahap dari yang lambat:

```math
\ln x,\quad(\ln x)^3,\quad x,\quad x^2,\quad x^2\ln x,\quad e^x,\quad e^{3x},\quad x^x.
```

Setiap rasio fungsi sebelah kanan terhadap sebelah kirinya menuju tak hingga. Sebaliknya $x^2+\ln x$ mempunyai orde sama dengan $x^2$, dan $\ln(5x)$ mempunyai orde sama dengan $\ln x$.

Untuk fungsi seperti $(\ln x)^x$, tulis sebagai $\exp(x\ln\ln x)$ pada $x\gt 1$. Ia tumbuh lebih cepat daripada $e^{cx}$ untuk konstanta $c$, karena $\ln\ln x\to+\infty$, tetapi lebih lambat daripada $x^x=\exp(x\ln x)$.

Tidak ada fungsi kontinu yang tumbuh paling cepat di antara semua fungsi kontinu yang menuju tak hingga. Bahkan untuk setiap daftar $g_1,g_2,\ldots$ fungsi kontinu, kita dapat membangun fungsi kontinu $F$ yang mendominasi tiap anggota dengan magnitudo. Untuk setiap bilangan bulat $n\ge1$, tetapkan

```math
M_n=1+n+n\max_{\substack{1\le i\le n\\ n-1\le x\le n+1}}|g_i(x)|.
```

Maksimum ada dan berhingga melalui kontinuitas pada interval kompak. Hubungkan titik $(n,M_n)$ oleh garis lurus, dan definisikan $F$ kontinu secara konstan di bawah 1. Untuk $x\in[n,n+1]$ dan $i\le n$, kedua nilai ujung $M_n,M_{n+1}$ paling sedikit $1+n+n|g_i(x)|$, sehingga interpolasinya juga. Maka $F(x)/(1+|g_i(x)|)\ge n$ dan menuju tak hingga untuk tiap $i$ tetap. Tidak ada klaim tentang pertumbuhan suatu integral dari fungsi ini; integral belum dibangun.

## 6.1 D.2 Lemma turunan nol tanpa mengasumsikan teorema nilai rata-rata

Persamaan diferensial di bawah memerlukan fakta bahwa fungsi dengan turunan nol pada interval bersambung harus konstan. Teorema nilai rata-rata penuh akan datang dalam CI07, sehingga kita buktikan kasus khusus ini secara mandiri.

**Lemma.** Jika $F$ kontinu pada $[p,q]$ dan terdiferensialkan di $(p,q)$ dengan $F'=0$ di sana, maka $F$ konstan pada interval itu.

Pilih dahulu dua titik interior sembarang $u\lt v$. Andaikan $F(u)\ne F(v)$; tanpa mengurangi umum, jika perlu ganti $F$ menjadi $-F$ agar kemiringan sekan $s=(F(v)-F(u))/(v-u)\gt 0$.

Belah interval $[u,v]$ menjadi dua bagian sama panjang. Kemiringan sekan interval besar adalah rata-rata kemiringan kedua interval kecil, maka sedikitnya satu interval kecil memiliki kemiringan setidaknya $s$. Pilih interval itu, lalu ulangi. Kita mendapatkan interval tertutup bersarang $[u_n,v_n]\subseteq[u,v]$, panjang $(v-u)/2^n\to0$, dengan semua kemiringan setidaknya $s$.

Dari kelengkapan/nested interval yang sudah dibuktikan, ada titik bersama tunggal $c\in[u,v]\subset(p,q)$. Karena $F'(c)=0$, untuk $\varepsilon=s/2$ ada $\delta\gt 0$ sehingga

```math
|F(t)-F(c)|\le\varepsilon|t-c|
\quad\text{bila }|t-c|\lt \delta .
```

Ketaksamaan juga benar pada $t=c$. Untuk $n$ cukup besar, kedua ujung interval dekat $c$; karena $u_n\le c\le v_n$,

```math
\begin{aligned}
|F(v_n)-F(u_n)|
&\le|F(v_n)-F(c)|+|F(c)-F(u_n)|\\
&\le\varepsilon[(v_n-c)+(c-u_n)]\\
&=\varepsilon(v_n-u_n).
\end{aligned}
```

Maka magnitudo kemiringan paling besar $\varepsilon=s/2$, kontradiksi. Jadi $F(u)=F(v)$ untuk semua titik interior. Kontinuitas pada kedua ujung memperluas kesamaan ke $p,q$.

Bukti tersebut juga berlaku pada interval terbuka atau tak terbatas dengan memilih sembarang subinterval tertutup di dalamnya. Jika domain terpisah menjadi beberapa interval, konstanta bisa berbeda pada tiap komponen; jangan menyimpulkan satu konstanta secara global tanpa syarat interval bersambung.


### Pengayaan: kapan dua pangkat saling bertukar?

Kita dapat memperkuat lemma pembelahan interval tadi menjadi kasus ketat tanda turunan tanpa memakai MVT penuh. Jika $F'(c)\gt 0$ di setiap titik interior, tidak mungkin $F(u)\ge F(v)$ untuk dua titik interior $u\lt v$. Jika sekan awal bernilai $s\le0$, pilih pada setiap pembelahan subinterval yang kemiringannya tidak melebihi $s$. Interval bersarang menuju titik interior $c$. Karena $F'(c)\gt 0$, untuk $t$ dekat $c$ dan $t\ne c$, kuosien di $c$ lebih besar dari $F'(c)/2\gt 0$. Untuk interval kecil $u_n\le c\le v_n$, kemiringan merupakan rata-rata berbobot kuosien dari kiri dan kanan di $c$ (jika salah satu ujung sama dengan $c$, gunakan kuosien ujung lain). Maka ia positif, kontradiksi. Dengan menerapkan hasil pada $-F$, tanda negatif menghasilkan fungsi menurun ketat. Ini cukup untuk contoh berikut; pembuktian MVT umum tetap pada bab CI07.

Untuk $x,y\gt 0$, persamaan $x^y=y^x$ ekuivalen dengan

```math
y\ln x=x\ln y,\quad \frac{\ln x}x=\frac{\ln y}y .
```

Definisikan $K(x)=\ln x/x$. Turunannya

```math
K'(x)=\frac{1-\ln x}{x^2}.
```

Karena log meningkat, $K$ meningkat ketat di $(0,e)$ dan menurun ketat di $(e,\infty)$. Ia bernilai nol di 1, negatif pada $(0,1)$, positif pada $(1,\infty)$, serta $K(e)=1/e$ maksimum. Limit di tak hingga nol (dominasi D.1), dan di $0^+$ negatif tak hingga karena $\ln x\lt 0$ untuk x kecil serta magnitudo $|\ln x|/x$ membesar.

Untuk $0\lt x\le1$ atau $x=e$, satu-satunya solusi positif $y$ adalah $y=x$. Untuk $1\lt x\lt e$, terdapat tepat satu $y\gt e$ dengan nilai $K(y)=K(x)$, karena kontinuitas, limit ujung 0, dan monotonitas ketat. Untuk $x\gt e$, terdapat tepat satu $1\lt y\lt e$ dengan sifat yang sama. Dengan demikian relasi terdiri dari diagonal $y=x$ dan dua cabang yang saling dipertukarkan oleh refleksi pada diagonal, mendekati pertemuan $(e,e)$ karena $K(x)\to1/e$ dan cabang menurun kontinu yang mempunyai nilai maksimum batas $K(e)=1/e$; titik pertemuan itu sendiri juga memenuhi relasi.

Sebagai contoh, jika $x,y$ bilangan asli dan $x\lt y$, maka mereka harus memenuhi $1\lt x\lt e\lt y$. Karena $2\lt e\lt 3$, satu-satunya kandidat x ialah 2. Nilai y=4 memenuhi $2^4=4^2$, dan keunikan cabang membuktikan tidak ada pasangan bilangan asli lainnya selain pertukaran ini dan pasangan diagonal. Untuk membandingkan $e^\pi$ dengan $\pi^e$, gunakan $\pi\gt e$ (dari $\pi\gt 3\gt e$) dan $K(\pi)\lt K(e)$, sehingga $e\ln\pi\lt \pi$, lalu $\pi^e\lt e^\pi$.

Definisikan cabang $y=g(x)\gt e$ ketika $1\lt x\lt e$. Tulis $g=K_2^{-1}\circ K_1$, dengan $K_1$ restriksi K pada $(1,e)$ dan $K_2$ restriksi K pada $(e,\infty)$. Keduanya injektif kontinu dan $K_2'(g(x))\ne0$, sehingga teorema turunan invers dan rantai memberi

```math
g'(x)=\frac{K'(x)}{K'(g(x))}
=\frac{g(x)^2(1-\ln x)}{x^2(1-\ln g(x))}\lt 0.
```

Ini bukan diferensiasi implisit yang mengasumsikan keberadaan cabang; cabang dan keterdiferensialannya sudah dibuktikan dengan invers restriksi. Pada pertemuan $x=e$, formula tersebut tidak langsung berlaku karena penyebut nol.

## 6.1 D.3 Persamaan diferensial orde pertama dan keunikan

Persamaan diferensial (*differential equation*) adalah hubungan yang melibatkan fungsi tak diketahui dan satu atau lebih turunannya. Orde ialah turunan tertinggi yang muncul. Dalam persamaan $y'=cy$, orde satu dan $c$ konstan.

Kita sudah memiliki satu kandidat solusi $y(x)=Ke^{cx}$, $K$ konstanta. Substitusi membuktikan bahwa $y'=cKe^{cx}=cy$.

Sekarang buktikan bahwa **setiap** solusi real terdiferensialkan di suatu interval bersambung berbentuk demikian. Misal $y'=cy$, dan definisikan $G(x)=y(x)e^{-cx}$. Turunannya

```math
G'(x)=y'(x)e^{-cx}-cy(x)e^{-cx}=0.
```

Lemma D.2 memberi $G(x)=K$ konstan, sehingga

```math
\boxed{y(x)=Ke^{cx}.}
```

Bukti ini tidak pernah membagi oleh $y$. Jadi ia juga menangani solusi nol dan titik saat $y(x)=0$.

Jika diketahui kondisi awal $y(x_0)=y_0$, maka $K=y_0e^{-cx_0}$ dan solusi tunggal adalah

```math
y(x)=y_0e^{c(x-x_0)}.
```

Kata *keunikan* berarti tidak ada dua fungsi berbeda yang memenuhi persamaan dan data awal pada interval yang sama, bukan hanya kita menemukan satu kandidat.

Pendekatan yang memakai $\ln|y|$ juga mungkin pada interval yang tidak memiliki nol: $(\ln|y|)'=c$, sehingga $|y|=Ke^{cx}$, $K\gt 0$. Namun ini tidak langsung menangani solusi nol maupun melintasi titik nol. Bukti faktor pengali di atas lebih kuat dan singkat.

Lebih umum, jika $H$ terdiferensialkan dan $y'=H'(x)y$, maka $(ye^{-H})'=0$ sehingga $y=Ke^{H(x)}$. Kita memakai fungsi $H$ yang telah diberikan, bukan mengasumsikan setiap koefisien kontinu sudah memiliki antiturunan (hal itu akan dibuktikan dalam bab integral).

### Karakterisasi eksponensial dan logaritma kontinu

Misal $F:\mathbb R\to\mathbb R$ kontinu dan memenuhi $F(x+y)=F(x)F(y)$. Jika $F(0)=0$, maka $F(x)=F(x)F(0)=0$ untuk semua $x$. Jika tidak, $F(0)=F(0)^2$ memaksa $F(0)=1$. Maka $F(x)F(-x)=1$, sehingga tak nol; dan $F(x)=F(x/2)^2\gt 0$.

Ambil $b=F(1)\gt 0$. Induksi memberi $F(n)=b^n$ untuk bilangan bulat positif, dan aturan invers memberi bilangan bulat negatif. Untuk $p/q$ rasional, $q\gt 0$, berlaku $F(p/q)^q=F(p)=b^p$; karena nilai positif, $F(p/q)=b^{p/q}$. Kepadatan rasional dan kontinuitas memperluas ke semua real: $F(x)=b^x$. Tanpa kontinuitas, kesimpulan ini tidak otomatis sah.

Jika ditambah $F'=F$, untuk kasus bukan nol kita sudah membuktikan $F=e^x$. Kasus nol juga memenuhi. Sebaliknya, jika sebuah solusi bukan nol dari $F'=F$ dianggap sebagai titik awal, konstruk faktor pengali atau lemma turunan nol menunjukkan fungsi tak pernah nol, dan normalisasi $F(0)=1$ memaksa solusi eksponensial. Jadi karakterisasi itu konsisten dengan definisi majemuk sebelumnya, bukan alasan untuk membuktikan majemuk dengan mengasumsikan turunannya.

Untuk fungsi kontinu $L:(0,\infty)\to\mathbb R$ dengan $L(xy)=L(x)+L(y)$, pertimbangkan $A(t)=L(e^t)$. Maka $A(s+t)=A(s)+A(t)$. Induksi, invers, dan pembagian bulat memberi $A(r)=rA(1)$ pada rasional $r$; kontinuitas memberi $A(t)=tA(1)$ pada real. Karena $t=\ln x$, diperoleh $L(x)=L(e)\ln x$, termasuk fungsi nol.

## 6.1 D.4 Pertumbuhan dan peluruhan sebagai model

Jika persediaan $P(t)\gt 0$ diasumsikan berubah dengan laju sebanding dengan jumlah yang sedang ada, $P'=rP$ dengan $r$ konstan, solusi adalah

```math
P(t)=P_0e^{rt}.
```

Satuan $r$ adalah kebalikan satuan waktu, sehingga eksponen $rt$ tidak berdimensi. Untuk model pertumbuhan, $r\gt 0$; peluruhan memiliki $r=-k\lt 0$ dengan $k\gt 0$.

Pada model pertumbuhan diskret, membagi interval waktu $t$ menjadi $n$ bagian dan memakai faktor $1+rt/n$ pada tiap bagian memberi $P_n(t)=P_0(1+rt/n)^n$. Limit majemuk dari Bab C menunjukkan $P_n(t)\to P_0e^{rt}$. Ini menghubungkan model majemuk dengan persamaan laju kontinu. Keduanya memakai asumsi bahwa faktor pertumbuhan hanya bergantung jumlah saat ini dan laju nominal tetap.

**Contoh pertumbuhan.** Populasi awal 700 unit, laju model $r=0,04$ per jam. Setelah 10 jam, model memberi $700e^{0,4}\approx1044,28$ unit. Waktu penggandaan $T$ memenuhi $e^{0,04T}=2$, sehingga $T=\ln2/0,04\approx17,33$ jam.

Jika nominal bunga 6% setahun, modal Rp1.000.000, tanpa tambahan/penarikan/biaya dan dengan penggabungan kontinu selama tiga tahun, model nominal memberi $10^6e^{0,18}$ rupiah. Ini ilustrasi matematika, bukan pernyataan hasil investasi aktual atau anjuran finansial.

### Peluruhan, waktu paruh, dan konstanta waktu

Model $Q'= -kQ$ dengan $k\gt 0$ memiliki solusi $Q(t)=Q_0e^{-kt}$. Jika $Q_0\gt 0$, waktu paruh (*half-life*) $T_{1/2}$ ditetapkan dari $Q(t+T_{1/2})=Q(t)/2$.

```math
T_{1/2}=\frac{\ln2}{k}.
```

Konstanta waktu $\tau=1/k$ adalah waktu hingga jumlah tersisa $1/e$ dari jumlah awal. Kedua ukuran berbeda: $T_{1/2}=\tau\ln2$.

Misalnya $Q(0)=120$ unit dan $Q(4)=90$ unit, dengan waktu dalam menit. Maka $90/120=e^{-4k}$ memberi $k=\ln(4/3)/4$ per menit. Waktu paruh $4\ln2/\ln(4/3)\approx9,64$ menit. Kita tidak perlu mengestimasi laju hanya dari selisih aritmetika; model proporsional memerlukan log rasio.

Pada model radioaktivitas, peluruhan rata-rata sebanding jumlah inti yang belum meluruh. Persamaan ini adalah model statistik; ia tidak menentukan saat meluruhnya satu atom.

### Pendinginan Newton, sinyal, dan penyerapan

Jika suhu lingkungan konstan $M$ dan suhu benda $T(t)$ mengikuti model $T'=-k(T-M)$, definisikan selisih $U=T-M$. Karena $M$ konstan, $U'=T'=-kU$. Solusi adalah

```math
T(t)=M+(T_0-M)e^{-kt}.
```

Berlaku pula untuk benda yang mula-mula lebih dingin dari lingkungan: $T_0-M\lt 0$, sehingga suhu mendekati $M$ dari bawah. Jika $M$ berubah terhadap waktu atau laju perpindahan panas tidak proporsional, model ini tidak otomatis berlaku.

Contoh: $M=25^\circ\mathrm C$, $T_0=85^\circ\mathrm C$, dan setelah 6 menit $T=55^\circ\mathrm C$. Selisih awal 60°C turun menjadi 30°C, jadi $k=\ln2/6$ menit$^{-1}$. Setelah 12 menit suhu 40°C. Perhatikan bahwa waktu paruh berlaku pada **selisih suhu**, bukan suhu absolut.

Model muatan yang bocor dapat memakai $Q_0e^{-t/\tau}$. Model pengisian atau respon tingkat pertama dengan nilai akhir $I_\infty$ sering berbentuk $I(t)=I_\infty(1-e^{-t/\tau})$ dan memenuhi $I'=(I_\infty-I)/\tau$. Pada $t=\tau$, nilai awal nol telah mencapai fraksi $1-1/e$ dari nilai akhir. Model ini mengasumsikan sistem linear sederhana, bukan setiap rangkaian atau perangkat.

Untuk intensitas cahaya melalui medium homogen, model $I(L)=I_0e^{-\mu L}$ dengan $\mu\gt 0$ satuan panjang$^{-1}$ mengganti waktu dengan ketebalan. Jika intensitas turun menjadi 0,8 dari asal pada 2 cm, maka $\mu=-\ln(0,8)/2$ cm$^{-1}$. Ketebalan yang tersisa separuh ialah $\ln2/\mu$.

Damping gelombang dapat memiliki faktor amplitudo $e^{-kt}$ yang dikalikan sinus. Jika misalnya $y(t)=Ae^{-kt}\sin(\omega t)$, maka $|y(t)|\le|A|e^{-kt}\to0$ untuk $k\gt 0$. Perhatikan: $y$ tidak harus memenuhi $y'=-ky$, karena faktor sinus juga berubah. Model proporsional berlaku untuk amplop amplitudo yang diasumsikan, bukan otomatis untuk perpindahan lengkap.

## 6.1 D.5 Pengayaan: persamaan diferensial linear orde lebih tinggi

Bagian ini memperlihatkan hubungan eksponensial dengan persamaan linear, tetapi belum mengembangkan teori persamaan diferensial umum. Misal $P(z)=a_nz^n+\cdots+a_1z+a_0$ polinom dengan koefisien tetap. Operator linear terdiferensial

```math
P(D)y=a_n y^{(n)}+\cdots+a_1y'+a_0y
```

adalah kombinasi linear turunan. Simbol $D$ berarti operasi menurunkan fungsi, bukan bilangan real yang dapat diganti sembarang.

Jika $y=e^{\lambda x}$, induksi memberi $y^{(j)}=\lambda^j e^{\lambda x}$. Maka $P(D)y=P(\lambda)e^{\lambda x}$. Jadi setiap akar real $\lambda$ dari polinom karakteristik memberi sebuah solusi $e^{\lambda x}$ dari $P(D)y=0$.

Jika akar memiliki multiplisitas $r$, fungsi $x^j e^{\lambda x}$ juga solusi untuk $0\le j\lt r$. Untuk membuktikannya, aturan produk memberi $(D-\lambda)(e^{\lambda x}u)=e^{\lambda x}u'$. Dengan induksi,

```math
(D-\lambda)^r(e^{\lambda x}u)=e^{\lambda x}u^{(r)}.
```

Pilih $u=x^j$, $j\lt r$, sehingga turunan ke-$r$ nol. Karena $P(z)=(z-\lambda)^rR(z)$ dan semua kombinasi operator turunan berkoefisien tetap saling komutatif pada fungsi yang cukup terdiferensialkan, $P(D)y=R(D)(D-\lambda)^ry=0$. Linearitas menjamin kombinasi linear solusi juga solusi.

Kita belum membuktikan bahwa daftar solusi ini lengkap untuk setiap persamaan orde $n$ atau akar kompleks. Kasus akar kompleks, struktur ruang solusi umum, dan teorema keberadaan-keunikan lengkap diletakkan pada tingkat lanjut.

Untuk kasus $y''-y=0$, pembuktian keunikan dapat dibuat eksplisit. Definisikan $u=y'+y$ dan $v=y'-y$, maka $u'=u$ dan $v'=-v$. Dari D.3, $u=Ae^x$ dan $v=Be^{-x}$. Selisihnya $u-v=2y$, sehingga

```math
y=C_1e^x+C_2e^{-x}.
```

Dari $y(0)=y_0,\ y'(0)=v_0$, dapatkan $C_1=(y_0+v_0)/2$, $C_2=(y_0-v_0)/2$. Ini merupakan pembuktian lengkap bahwa semua solusi kasus tersebut berbentuk demikian, bukan hanya verifikasi dua solusi. Bentuk ekuivalennya $y=y_0\cosh x+v_0\sinh x$.

Jika $y^{(n)}=y^{(n-1)}$ untuk $n\ge2$, tetapkan $w=y^{(n-1)}$, maka $w'=w$, sehingga $w=Ce^x$. Turunan ke-$(n-1)$ dari $y-Ce^x$ nol. Dengan lemma D.2 berulang, hasilnya polinom derajat paling tinggi $n-2$. Jadi $y=Ce^x+P_{n-2}(x)$.

Jika $y^{(n)}=y^{(n-2)}$, $n\ge2$, ambil $w=y^{(n-2)}$ sehingga $w''=w$. Solusi berbentuk $Ae^x+Be^{-x}$; menyusun turunan asal memberi $y=C_1e^x+C_2e^{-x}+P_{n-3}(x)$, dengan istilah polinom absen ketika $n=2$. Faktor tanda $(-1)^{n-2}$ yang muncul dalam turunan $e^{-x}$ diserap ke dalam konstanta bebas. Pembuktian polinom melalui induksi: jika $H^{(m)}=0$ pada interval, $H^{(m-1)}$ konstan. Kurangkan monomial dengan koefisien yang menghasilkan konstanta itu pada orde $m-1$, lalu ulang hingga $H$ tersisa konstan.

## 6.1 D.6 Fungsi halus tak hingga yang datar di satu titik

Keteraturan dan analitik adalah dua hal yang berbeda. Fungsi disebut $C^\infty$ jika semua turunan berorde bilangan bulat tak negatif ada dan kontinu. Disebut **datar** (*flat*) di $a$ jika seluruh turunan di sana bernilai nol termasuk fungsi itu sendiri.

Definisikan

```math
F(x)=
\begin{cases}
e^{-1/x^2},&x\ne0,\\
0,&x=0.
\end{cases}
```

Kita akan membuktikan $F^{(k)}(0)=0$ untuk semua $k\ge0$, bukan hanya menunjukkan beberapa turunan pertama.

### Estimasi dominasi dekat nol

Untuk setiap bilangan bulat $m\ge0$,

```math
\lim_{x\to0}|x|^{-m}e^{-1/x^2}=0.
```

Substitusi $u=1/x^2\to+\infty$ mengubah ekspresi menjadi $u^{m/2}e^{-u}$, yang menuju nol menurut D.1. Jika $P(z)$ polinom, setiap suku $P(1/x)$ adalah kelipatan pangkat $1/x$, sehingga $e^{-1/x^2}P(1/x)\to0$. Ini juga benar setelah dikalikan $1/x$ karena hanya meningkatkan pangkat berhingga.

### Induksi bentuk turunan

Di $x\ne0$, klaim untuk setiap $k\ge0$ ada polinom $P_k$ dengan

```math
F^{(k)}(x)=e^{-1/x^2}P_k(1/x).
```

Untuk $k=0$, ambil $P_0=1$. Andaikan rumus berlaku untuk $k$ pada $x\ne0$. Aturan produk dan rantai memberi

```math
\frac{d}{dx}[e^{-1/x^2}P_k(1/x)]
=e^{-1/x^2}\big[2x^{-3}P_k(1/x)-x^{-2}P_k'(1/x)\big].
```

Tulis $z=1/x$, lalu definisikan $P_{k+1}(z)=2z^3P_k(z)-z^2P_k'(z)$. Ini memang polinom. Jadi bentuknya berlaku untuk semua $k$ pada titik nonnol.

Kita sekaligus melakukan induksi pada nol. Untuk $k=0$, $F(0)=0$ sesuai definisi. Jika $F^{(k)}(0)=0$ dan rumus nonnol telah dibuktikan, kuosien perubahan untuk memperoleh turunan berikutnya di nol adalah

```math
\frac{F^{(k)}(h)-F^{(k)}(0)}h
=\frac{e^{-1/h^2}P_k(1/h)}h.
```

Limitnya nol berdasarkan estimasi dominasi, sehingga $F^{(k+1)}(0)=0$. Turunan ke-$(k+1)$ juga kontinu di nol, sebab rumus di titik nonnol berupa eksponensial dikali polinom $1/x$, yang limitnya nol. Di luar nol semua fungsi penyusun halus. Maka $F$ memang $C^\infty$.

### Bahkan osilasi tak berhingga dapat dibuat sangat halus

Definisikan $G(x)=e^{-1/x^2}\sin(1/x)$ untuk $x\ne0$, dan $G(0)=0$. Pada $x\ne0$, setiap turunan memiliki bentuk

```math
G^{(k)}(x)
=e^{-1/x^2}\big[A_k(1/x)\sin(1/x)+B_k(1/x)\cos(1/x)\big]
```

dengan $A_k,B_k$ polinom. Pada $k=0$ ambil $A_0=1,B_0=0$. Untuk $z=1/x$, aturan produk memberi rekurensi

```math
\begin{aligned}
A_{k+1}(z)&=2z^3A_k(z)-z^2 A_k'(z)+z^2B_k(z),\\
B_{k+1}(z)&=2z^3B_k(z)-z^2 B_k'(z)-z^2A_k(z).
\end{aligned}
```

Alasannya $dz/dx=-z^2$, turunan sinus memberi $-z^2\cos z$, dan turunan kosinus memberi $z^2\sin z$. Jadi kedua polinom tetap berhingga derajat.

Magnitudo sinus/kosinus paling besar 1; estimasi dominasi sama berlaku. Dengan induksi yang sama, setiap turunan $G^{(k)}(0)=0$ dan setiap fungsi turunan kontinu. Padahal $G$ memiliki nol-nol sebanyak tak hingga dan berganti tanda arbitrer dekat nol, misalnya pada $x=1/(\pi/2+2n\pi)$ dan $x=1/(3\pi/2+2n\pi)$ yang memberi tanda berlawanan.

### Halus tidak sama dengan analitik

Kata *analytic* berasal dari Yunani *analysis*, penguraian. Dalam pengertian fungsi real, analitik pada titik berarti ada lingkungan tempat fungsi sama dengan deret pangkat konvergen yang berpusat di titik itu; koefisiennya akan dibuktikan sama dengan $F^{(k)}(a)/k!$ melalui teori deret dan diferensiasi suku demi suku pada Calculus II.

Jika fungsi datar di nol tadi analitik, semua koefisien deret Taylor di nol harus nol. Deret dengan semua koefisien nol memberikan fungsi nol pada lingkungan. Tetapi $F(x)\gt 0$ untuk setiap $x\ne0$, sehingga tidak mungkin sama dengan deret tersebut di lingkungan nol.

Kesimpulan ini membedakan keberadaan turunan tak hingga dengan kemampuan merekonstruksi fungsi dari seluruh nilai turunannya di satu titik. Definisi formal dan pembuktian teorema koefisien deret akan dilengkapi pada Calculus II; di sini kita telah membuktikan seluruh regularitas dan kondisi datarnya secara eksplisit.

### Mengapa penalaran deret perlu hati-hati?

Dari persamaan $y'=y$, Thompson memotivasi deret formal

```math
1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots.
```

Jika kita mengandaikan suatu ekspansi pangkat yang dapat diturunkan suku per suku, perbandingan koefisien memaksa bentuk faktorial. Ini alasan intuitif, bukan bukti bahwa ekspansinya memang konvergen ke eksponensial untuk semua real atau boleh diturunkan demikian. Bukti analitik lengkap akan menyusul. Pada $x=1$, kesamaan jumlah faktorial dengan $e$ sudah terbukti di Precalculus tanpa teorema deret umum.

Serupa, deret geometri berhingga dapat ditulis $1/(1+t)=1-t+\cdots+(-t)^n+(-t)^{n+1}/(1+t)$ untuk $t\ne-1$. Integrasi dan pengendalian sisa untuk memperoleh deret logaritma akan disusun setelah FTC dan teori deret, bukan dipakai di sini sebagai jalan pintas.

## 6.1 D.7 Latihan bertingkat

Tentukan dulu apakah pernyataan membutuhkan hipotesis interval, domain positif, atau asumsi model fisika. Untuk pembuktian fungsi datar, jangan cukup menghitung dua turunan pertama.
1. $\lim_{x\to\infty}x^6e^{-2x}$.
2. $\lim_{x\to\infty}(\ln x)^4/x^{1/2}$.
3. $\lim_{x\to0^+}x^2|\ln x|^5$.
4. Bandingkan orde $x^3+2\ln x$ dan $x^3$.
5. Urutkan $e^{2x}, (\ln x)^4,x^3,x^x$ dari pertumbuhan lambat ke cepat.
6. Apakah $f=x(3+\cos x)$ dan g=x selalu dapat dibandingkan berdasarkan limit rasio?
7. Jika $\ln f\ge2\ln g$ untuk g positif dan g→∞, buktikan f/g→∞.
8. Untuk daftar g_i kontinu, mengapa memilih M_n dari maksimum interval [n−1,n+1] cukup pada interpolasi?
9. Jika $y'=4y$ dan y(0)=3, cari y.
10. Jika $y'=-2y$ dan y(1)=5, cari y.
11. Untuk $y'=3y,y(2)=0$, buktikan y nol.
12. Selesaikan $y'=(2x+1)y$, y(0)=4.
13. Pada domain terpisah $(-\infty,0)\cup(0,\infty)$, apakah $y'=0$ memaksa satu konstanta?
14. Jika F kontinu dan F(x+y)=F(x)F(y) serta F(1)=4, cari F(3/2).
15. Jika L kontinu pada x&gt;0, L(xy)=L(x)+L(y), L(e)=3, cari L(x).
16. Model populasi P0=200, r=0,1/jam; cari P setelah 5 jam.
17. Model P tumbuh dengan r=0,02/menit. Cari waktu dua kali lipat.
18. Model peluruhan berwaktu paruh 8 hari. Cari konstanta peluruhan dan fraksi tersisa setelah 24 hari.
19. Q turun dari 50 ke 40 unit dalam 9 menit; cari k dan konstanta waktu.
20. Jika $T_0=10^\circ C$, lingkungan 30°C, k=ln2/5 per menit, cari suhu setelah 10 menit.
21. Respon $I(t)=15(1-e^{-t/4})$ ampere, t detik. Cari I'(t) serta nilai saat t=4.
22. Intensitas turun separuh pada 5 cm. Cari intensitas awal sebagai fraksi setelah 15 cm.
23. Jika $y=2e^{-3t}\cos(5t)$, apakah y'=-3y?
24. Tunjukkan $y=e^{2x}$ memenuhi $y''-4y=0$.
25. Untuk karakteristik $(z-3)^2$, tunjukkan $xe^{3x}$ menyelesaikan persamaan terkait.
26. Selesaikan $y''-y=0$, y(0)=4 dan y'(0)=2.
27. Selesaikan semua $y'''=y''$.
28. Selesaikan $y^{(4)}=y''$.
29. Untuk F datar dari D.6, temukan P1(z) dan P2(z).
30. Buktikan $\lim_{h\to0} e^{-1/h^2}/h^5=0$.
31. Jika $G=e^{-1/x^2}\sin(1/x)$ pada x≠0, cari A1,B1 dalam rekurensi D.6.
32. Buktikan F dari D.6 memiliki turunan pertama dan kedua nol di titik 0 tanpa memakai rumus nonnol pada titik itu.
33. Mengapa seluruh turunan nol di 0 tidak menyatakan F nol dekat 0?
34. Berikan dua barisan masukan positif mendekati nol yang membuat G bertanda berlawanan.
35. Model historis Napier dengan panjang L=10, s(t)=10e^{-t}, perjalanan kedua q(t)=10t. Nyatakan q sebagai fungsi s.

## 6.1 D.8. Solusi latihan

1. 0; eksponensial mengalahkan pangkat.
2. 0 dengan u=ln x.
3. 0, substitusi u=−ln x; hasil $u^5e^{-2u}$.
4. Rasio menuju 1, orde sama.
5. $(\ln x)^4,x^3,e^{2x},x^x$; logaritma lebih lambat daripada pangkat, pangkat lebih lambat daripada eksponensial tetap, dan eksponensial tetap lebih lambat daripada $\exp(x\ln x)$.
6. Tidak. Rasio 3+cos x berosilasi antara 2 dan 4.
7. Eksponensial menjaga urutan, f≥g², sehingga f/g≥g→∞.
8. Pada x∈[n,n+1], kedua interval yang dipakai M_n,M_(n+1) memuat x; untuk i≤n, kedua ujung ≥n(1+|g_i(x)|), dan kombinasi convex mempertahankan batas.
9. $3e^{4x}$.
10. $5e^{-2(x-1)}$.
11. $(ye^{-3x})'=0$; lemma konstanta memberi $ye^{-3x}=0$ pada interval.
12. Gunakan H=x²+x; $y=4e^{x^2+x}$.
13. Tidak. Contoh $y=1$ untuk $x\lt 0$, $y=2$ untuk $x\gt 0$; tiap komponen konstan.
14. $4^{3/2}=8$ dari sifat rasional dan positif.
15. $L(x)=3\ln x$.
16. $200e^{0,5}$ unit, sekitar 329,74.
17. $\ln2/0,02\approx34,66$ menit.
18. k=ln2/8 hari⁻¹; tiga waktu paruh, fraksi 1/8.
19. $k=\ln(5/4)/9$ menit⁻¹ dan $\tau=9/\ln(5/4)$ menit.
20. $30-20(1/2)^2=25^\circ C$.
21. $I'=15e^{-t/4}/4$ A/s; $I(4)=15(1-1/e)$ A.
22. Fraksi tersisa $e^{-(\ln2/5)15}=1/8$.
23. Tidak umumnya. $y'=-6e^{-3t}\cos(5t)-10e^{-3t}\sin(5t)$.
24. $y''=4e^{2x}=4y$.
25. $(D-3)(xe^{3x})=e^{3x}$, aplikasi kedua memberi 0; persamaannya $y''-6y'+9y=0$.
26. $y=3e^x+e^{-x}$, atau $4\cosh x+2\sinh x$.
27. $y''=Ce^x$ memberi $y=Ce^x+Ax+B$, lemma turunan nol dua kali.
28. $y''=Ae^x+Be^{-x}$, sehingga $y=Ae^x+Be^{-x}+Cx+D$.
29. P0=1, P1=2z³; P2=2z³(2z³)−z²(6z²)=4z⁶−6z⁴.
30. Magnitudo $u^{5/2}e^{-u}$ dengan u=h⁻²→∞; menuju nol.
31. A0=1,B0=0 sehingga A1=2z³, B1=−z².
32. Kuosien awal $e^{-1/h^2}/h$ menuju nol. Di luar 0, F'=2h⁻³e^{-1/h²}. Kuosien turunan di nol $2h^{-4}e^{-1/h^2}$ menuju nol.
33. F=e^{-1/x²}&gt;0 untuk nonnol, seluruh turunan di nol nol melalui induksi. Rekonstruksi dari Taylor memerlukan analitik, bukan sekadar $C^\infty$.
34. $x_n=1/(\pi/2+2n\pi)$ dan $y_n=1/(3\pi/2+2n\pi)$; faktor exp positif, sinus 1 dan −1.
35. $t=\ln(10/s)$, jadi $q=10\ln(10/s)$. Domain $0\lt s\le10$ jika $t\ge0$.

## 6.1 D.9. Evaluasi penguasaan

1. Buktikan $(\ln x)^5/x^2\to0$ saat x→∞ tanpa L'Hôpital.
2. Buktikan $y'=cy,y(x_0)=y_0$ hanya mempunyai satu solusi pada interval bersambung.
3. Model Q0=80 dan Q(3)=60 dengan waktu jam. Cari Q(6) serta waktu paruh.
4. Benda mula-mula 90°C, lingkungan 20°C; selisih turun menjadi 1/e setelah 7 menit. Cari suhu setelah 14 menit.
5. Selesaikan $y''-y=0$, dengan $y(0)=0,y'(0)=6$, serta alasan kelengkapan solusi.
6. Tunjukkan $x^2e^{4x}$ menyelesaikan persamaan karakteristik $(z-4)^3$.
7. Buktikan $F(x)=e^{-1/x^2}$ untuk x≠0, F(0)=0 mempunyai semua turunan nol di 0.
8. Jika fungsi C∞ datar di 0 tetapi positif pada setiap x≠0, mengapa tidak mungkin analitik di 0?

## 6.1 D.10. Kunci evaluasi

1. u=ln x→∞; rasio $u^5e^{-2u}\to0$ melalui dominasi exp terhadap pangkat.
2. $(ye^{-cx})'=0$; lemma turunan nol memberi konstanta K, dari kondisi awal $K=y_0e^{-cx_0}$. Solusi $y=y_0e^{c(x-x_0)}$, tanpa membagi y.
3. $e^{-3k}=3/4$; Q(6)=80(3/4)^2=45; $T_{1/2}=3\ln2/\ln(4/3)$ jam.
4. τ=7 menit; $T(14)=20+70e^{-2}\approx29,47^\circ C$.
5. Tetapkan $u=y'+y$, $v=y'-y$ sehingga u'=u, v'=-v; semua solusi berbentuk $Ae^x+Be^{-x}$. Kondisi awal A+B=0, A−B=6 memberi $3e^x-3e^{-x}=6\sinh x$.
6. $(D-4)^3[e^{4x}x^2]=e^{4x}D^3x^2=0$; operator polinom terkait $D^3-12D^2+48D-64$.
7. Induksi bentuk nonnol $F^{(k)}=e^{-1/x^2}P_k(1/x)$, $P_{k+1}=2z^3P_k-z^2P_k'$. Kuosien di nol jika turunan ke-k bernilai nol adalah $e^{-1/h^2}P_k(1/h)/h$, limit nol melalui dominasi. Kontinuitas setiap turunan mengikuti estimasi sama.
8. Jika analitik, koefisien Taylor ditentukan turunan di 0, semuanya nol; deret akan bernilai nol di lingkungan, bertentangan dengan positif. Teori koefisien analitik diperdalam Calc II.

Kerjakan kembali soal yang gagal beserta alasan syarat dan domain sebelum melanjutkan; target pribadi minimal 7 dari 8 evaluasi benar. Evaluasi lengkap CI06 akan disusun terpisah.

## 6.1 D.11 Kredit dan batas materi

- R4 Michael Spivak, *Calculus* edisi keempat (2008), Ch18 pp.339–362 (dibaca langsung), khususnya pp.349–351 serta problem 21–23, 37–48 pp.355–362: persamaan diferensial, model, karakterisasi kontinu, dominasi asimtotik, induksi bentuk turunan fungsi datar dan osilatif, operator linear orde tinggi dengan batas teori. Masalah dengan integral dan Gronwall memerlukan FTC dan tidak diklaim selesai di sini; penggunaan Jensen, L'Hôpital, serta analitik/deret pangkat formal dilanjutkan pada bab yang sesuai.
- R3 Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Ch XIV pp.150–174 (dibaca langsung), terutama pp.167–174: pertumbuhan, kurva log/eksp, peluruhan, waktu-paruh, konstanta waktu, penyerapan dan model respon. Asumsi model dan hukum matematika dibedakan.
- R7 Courant–Robbins, revisi Stewart, *What Is Mathematics?* edisi kedua (1996), VIII §6 pp.443–452, berdasarkan audit halaman lengkap OCR tim penulis: makna exp dan log, ODE proporsional, hiperbolik dan motivasi deret. Teori deret formal ditunda. Semua contoh, latihan, dan argumen dalam bagian ini ditulis ulang secara orisinal.
