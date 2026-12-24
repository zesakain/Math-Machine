# Bab 10.1 B — Antiturunan, substitusi, dan batas integral berubah

## 10.1 B.1 Apa yang dimaksud keluarga antiturunan?

Turunan menghilangkan konstanta penjumlahan: jika $G'(x)=f(x)$, maka untuk setiap konstanta C, $(G+C)'=f$. Sebaliknya, bila G dan H sama-sama antiturunan f pada **interval bersambung**, $(G-H)'=0$, sehingga teorema turunan nol memberi G−H konstanta.

Bila satu antiturunan dikenal pada interval J, seluruh antiturunannya di J adalah satu keluarga

```math
G(x)+C,\qquad C\in\mathbb R.
```

Notasi yang lazim adalah

```math
\int f(x)\,dx=G(x)+C.
```

Ini disebut integral tak tentu. Tidak ada dua batas angka yang menentukan interval integrasi tertentu; notasi tersebut melambangkan keluarga fungsi yang turunannya sama dengan f pada domain yang ditetapkan. Tanda integral berasal dari huruf S panjang yang dipakai Leibniz untuk melambangkan penjumlahan. Notasi memiliki sejarah, tetapi definisi keluarga antiturunan berbeda dari definisi jumlah Darboux integral tentu.

Misalnya $\int 6x\,dx=3x^2+C$ pada seluruh real. Ini tidak berarti $\int_1^3 6x\,dx$ dapat memilih sembarang C. FTC II memberi

```math
[3x^2]_1^3=3(9)-3(1)=24.
```

Tanda kurung siku berarti evaluasi bagian atas dikurangi bagian bawah. Jika kita memakai $3x^2+C$ sebagai antiturunan, kedua C saling hapus. Integral tentu adalah satu bilangan, tidak ditambah “+C”.

### Domain dengan beberapa komponen

Untuk f(x)=1/x pada domain $\mathbb R\setminus\{0\}$, antiturunan $\ln|x|$ sudah dibuktikan di CI06. Namun seluruh antiturunan pada domain terpisah tersebut sebenarnya berbentuk

```math
F(x)=
\begin{cases}
\ln x+C_+,&x\gt 0,\\
\ln(-x)+C_-,&x\lt 0.
\end{cases}
```

Kedua konstanta bebas dan tidak harus sama. Jika kita menulis $\ln|x|+C$, secara diam-diam memilih konstanta yang sama pada kedua komponen, sehingga tidak mewakili semua kemungkinan. Pada satu interval yang tidak melintasi nol, satu C cukup.

Kondisi awal hanya menentukan konstanta pada komponen tempat kondisi itu diberikan. Misal F'=1/x, F(1)=4, maka pada x&gt;0, F=ln x+4; pada $x\lt 0$ konstanta belum ditentukan. Kita tidak menghubungkan kedua komponen dengan integral yang melintasi titik singular.

### Rekonstruksi dari laju dan kondisi awal

Misal u'(t)=3t²−2 dengan u(1)=7. Antiturunan u=t³−2t+C. Substitusi t=1 memberi $7=-1+C$ sehingga C=8. Verifikasi turunan serta kondisi awal. Ini menyelesaikan persamaan diferensial dasar dengan laju yang diketahui, tanpa mengasumsikan u(0)=0.

Dalam konteks kurva, memilih C berbeda menggeser grafik ke atas atau bawah tanpa mengubah kemiringan. Thompson memotivasi antiturunan dengan menyusun potongan kemiringan yang kecil. Kini kita dapat menegaskan bahwa fungsi akumulasi adalah konstruksi yang tepat untuk integran kontinu, bukan hanya gambar perkiraan.

## 10.1 B.2 Antiturunan pangkat, polinom, dan resiprokal

Untuk $x\gt 0$ dan eksponen real r≠−1, aturan pangkat yang telah dibuktikan memberi

```math
\frac{d}{dx}\left(\frac{x^{r+1}}{r+1}\right)=x^r.
```

Jadi

```math
\int x^r\,dx=\frac{x^{r+1}}{r+1}+C.
```

Jika r bilangan bulat nonnegatif, formula berlaku pada seluruh real. Jika r bilangan bulat negatif selain −1, berlaku pada tiap komponen x≠0. Untuk pangkat rasional dengan basis negatif yang mempunyai definisi real (penyebut ganjil dalam bentuk sederhana), formula dapat digunakan pada interval negatif di mana aturan pangkat sebelumnya terbukti; jangan menerapkan logaritma basis negatif untuk membenarkannya.

Pangkat akar pada x=0 memerlukan pemeriksaan endpoint. Contoh f(x)=√x kontinu pada [0,4], G=2x^(3/2)/3 kontinu pada ujung dan G'=√x di interior. Dengan FTC II,

```math
\int_0^4\sqrt x\,dx=\left[\frac23 x^{3/2}\right]_0^4=\frac{16}{3}.
```

Sebaliknya $1/\sqrt x$ tidak terbatas dekat nol, sehingga integral Riemann biasa pada [0,4] tidak terdefinisi, meskipun $2\sqrt x$ memiliki turunan tersebut untuk x&gt;0. Integral tak wajar baru akan didefinisikan nanti.

### Linearitas keluarga antiturunan

Jika G'=f dan H'=g pada interval yang sama, $(\alpha G+\beta H)'=\alpha f+\beta g$. Maka integrasi tak tentu boleh dilakukan per suku dengan konstanta tetap.

```math
\int(\alpha f(x)+\beta g(x))\,dx=\alpha G(x)+\beta H(x)+C.
```

Kita hanya perlu satu konstanta sebarang pada komponen interval yang sama, sebab jumlah konstanta apa pun tetap konstanta bebas.

Contoh:

```math
\int(4x^3-6x+8)\,dx=x^4-3x^2+8x+C.
```

Bukti jawaban: turunkan kembali $x^4-3x^2+8x+C$ menjadi $4x^3-6x+8$. Cara memeriksa antiturunan yang paling langsung adalah diferensiasi.

Bila ekspresi hasil kali polinom, perluas terlebih dahulu. Contoh:

```math
\int(x+4)(x-1)\,dx
=\int(x^2+3x-4)\,dx
=\frac{x^3}{3}+\frac{3x^2}{2}-4x+C.
```

Tidak ada aturan $\int fg=(\int f)(\int g)$. Misalnya untuk f=g=x, integral produk adalah $x^3/3+C$, sedangkan hasil kali dua pilihan antiturunan $x^2/2$ adalah $x^4/4$, yang turunannya $x^3$, bukan $x^2$.

### Pengecualian penting r=−1

Formula pangkat gagal ketika r=−1 karena pembagi r+1=0. Fungsi $x^0$ konstan, sehingga turunannya nol, bukan $x^{-1}$. Kita sudah mempunyai antiturunan khusus:

```math
\int\frac1x\,dx=\ln|x|+C\quad(x\ne0,\ \text{per komponen}).
```

Rumus lain mengikuti translasi/skala yang sah. Misalnya

```math
\int\frac{3}{2x-5}\,dx=\frac32\ln|2x-5|+C
\quad(x\ne5/2,\ \text{per komponen}).
```

Jika interval integrasi [a,b] memotong x=5/2, formula evaluasi FTC II tidak bisa dipakai untuk integral Riemann biasa karena integran tidak terbatas. Jika interval seluruhnya berada di satu sisi, evaluasi log berlaku.

Hubungan dengan konstruksi log integral akan disusun pada bagian C; saat ini antiturunan 1/x dibuktikan melalui turunan log yang berasal dari limit majemuk.

## 10.1 B.3 Antiturunan trigonometri, eksponensial, dan invers

Turunan yang dibuktikan sebelumnya dapat dibalik pada domain yang tepat. Tabel ini menyajikan pilihan satu antiturunan, bukan seluruh keluarga (tambahkan C pada setiap komponen interval).

| Integran f(x) | Salah satu antiturunan G(x) | Domain |
| --- | --- | --- |
| $e^x$ | $e^x$ | semua real |
| $e^{kx}$, k≠0 | $e^{kx}/k$ | semua real |
| $a^x$, a&gt;0, a≠1 | $a^x/\ln a$ | semua real |
| $\sin x$ | $-\cos x$ | semua real |
| $\cos x$ | $\sin x$ | semua real |
| $\sec^2 x$ | $\tan x$ | $\cos x\ne0$ |
| $\csc^2 x$ | $-\cot x$ | $\sin x\ne0$ |
| $\sec x\tan x$ | $\sec x$ | $\cos x\ne0$ |
| $\csc x\cot x$ | $-\csc x$ | $\sin x\ne0$ |
| $1/(1+x^2)$ | $\arctan x$ | semua real |
| $1/\sqrt{1-x^2}$ | $\arcsin x$ | $-1\lt x\lt 1$ |
| $1/\sqrt{1+x^2}$ | $\operatorname{arsinh}x$ | semua real |
| $1/\sqrt{x^2-1}$ | $\operatorname{arcosh}x$ | $x\gt 1$ |
| $1/(1-x^2)$ | $\operatorname{artanh}x$ | $-1\lt x\lt 1$ |

Untuk k=0, $e^{kx}=1$ dan antiturunan adalah x+C, bukan pembagian oleh k=0. Untuk a=1, $a^x=1$ juga memiliki antiturunan x+C.

Pada domain $x\lt -1$, $1/\sqrt{x^2-1}$ memiliki antiturunan $-\operatorname{arcosh}(-x)$; rantai memberi dua tanda negatif yang saling membatalkan. Pada komponen $x\gt 1$ maupun $x\lt -1$, fungsi $1/(1-x^2)$ memiliki antiturunan $\frac12\ln|(1+x)/(1-x)|$. Formula log ini berlaku juga pada (−1,1), dan turunannya dapat diperiksa dari aturan log nilai mutlak. Kita tidak mengisi celah singular untuk memakai FTC II lintas komponen.

Contoh nilai integral tentu:

```math
\int_0^1\frac{dx}{1+x^2}=[\arctan x]_0^1=\frac\pi4.
```

Integrannya kontinu pada [0,1], sehingga FTC II berlaku. Hasil $\pi/4$ memakai radian, sebab turunan inverse trig sebelumnya diturunkan dengan konvensi radian.

### Menggunakan skala dan translasi

Jika k≠0, $\int\cos(kx+b)\,dx=\sin(kx+b)/k+C$, dan $\int\sin(kx+b)\,dx=-\cos(kx+b)/k+C$. Verifikasi dengan aturan rantai.

Jika k=0, integran masing-masing konstan cos b atau sin b; antiturunannya $(\cos b)x+C$ atau $(\sin b)x+C$.

Contoh:

```math
\int_0^{\pi/4}\cos(2x)\,dx
=\left[\tfrac12\sin(2x)\right]_0^{\pi/4}=\frac12.
```

Fungsi trig dengan eksponen kuadrat dapat diubah dengan identitas sebelum mengintegrasikan. Karena $\cos^2x=(1+\cos2x)/2$ dan $\sin^2x=(1-\cos2x)/2$,

```math
\int\cos^2x\,dx=\frac x2+\frac{\sin2x}{4}+C,
\qquad
\int\sin^2x\,dx=\frac x2-\frac{\sin2x}{4}+C.
```

Untuk integran $\sin x\cos x$, identitas $\sin(2x)=2\sin x\cos x$ memberi $-\cos(2x)/4+C$, atau pilih $\sin^2x/2+C$ dengan aturan rantai. Kedua bentuk berbeda hanya dengan konstanta $1/4$.

### Satuan, arah, dan verifikasi

Jika f(t) laju aliran liter/menit, integrasi terhadap t dalam menit menghasilkan liter. Kondisi awal menentukan jumlah awal. Untuk laju $f(t)=4+2t$ liter/menit, total masuk dari t=1 ke t=3 adalah

```math
\int_1^3(4+2t)\,dt=[4t+t^2]_1^3=(12+9)-(4+1)=16.
```

Laju bertanda negatif berarti keluar (dalam konvensi ini). Integral tentu berorientasi memberikan perubahan neto; volume yang benar-benar berpindah tanpa tanda memerlukan perhatian terhadap tanda laju. Metode pengukuran area dan volume lebih umum menyusul.

## 10.1 B.4 Substitusi sebagai aturan rantai yang dibalik

Kata *substitution* berasal dari Latin *substituere*, menempatkan sebagai pengganti. Dalam integral, substitusi bukan perubahan huruf arbitrer. Ia memakai hubungan fungsi luar dan dalam yang tepat.

Jika H'=f pada suatu interval J dan g terdiferensialkan pada interval I dengan citranya di J, aturan rantai telah membuktikan

```math
(H\circ g)'(x)=f(g(x))g'(x).
```

Maka pada tiap interval tersambung yang sah:

```math
\int f(g(x))g'(x)\,dx=H(g(x))+C.
```

Notasi praktis $u=g(x)$, $du=g'(x)\,dx$ boleh digunakan untuk melacak faktor, tetapi bukan pembuktian yang menganggap du dan dx faktor real bebas untuk dicoret. Identitas antiturunan di atas adalah pembuktiannya.

### Contoh pangkat dan log

```math
\int 6x(3x^2+2)^4\,dx.
```

Pilih u=3x²+2, sehingga g'=6x. Antiturunan u⁴ adalah u⁵/5. Maka $(3x^2+2)^5/5+C$. Turunkan kembali: faktor 5 membatalkan /5, dan aturan rantai memunculkan 6x. Hasil benar pada seluruh real.

Jika kita gembira melihat bagian dalam dan lupa faktor turunannya, misalnya menulis $\int(3x^2+2)^4dx=(3x^2+2)^5/5+C$, pemeriksaan diferensiasi menghasilkan integran asli dikalikan 6x. Itu bukan jawaban.

Contoh dengan log:

```math
\int\frac{4x}{x^2-9}\,dx
=2\ln|x^2-9|+C.
```

g=x²−9, g'=2x; faktor tambahan 2. Domain asli x≠±3, konstanta bebas pada setiap komponen interval. Ekspresi log tidak mendefinisikan antiturunan di titik yang dikeluarkan.

Contoh dengan akar:

```math
\int \frac{x}{\sqrt{4+x^2}}\,dx=\sqrt{4+x^2}+C.
```

Pilih u=4+x², du=2x dx. Antiturunan $u^{-1/2}$ pada u&gt;0 adalah $2\sqrt u$, faktor 1/2 memberi hasil di atas.

### Memilih substitusi yang efisien

Mulailah dari bagian dalam fungsi yang muncul (pangkat, akar, eksp, log, trig), lalu cek apakah faktor turunannya ada hingga kelipatan konstanta. Kadang substitusi diikuti penyederhanaan aljabar.

Contoh:

```math
\int\frac{x^3}{1+x^2}\,dx.
```

Pilih u=1+x², lalu $x^3dx=x^2(xdx)=(u-1)du/2$. Maka

```math
\int\frac{x^3}{1+x^2}\,dx
=\frac12(u-\ln u)+C
=\frac12(x^2-\ln(1+x^2))+C.
```

Konstanta tambahan 1/2 dari u diserap dalam C. Cek dengan diferensiasi memberi $x-x/(1+x^2)=x^3/(1+x^2)$.

Contoh trigonometri:

```math
\int e^{\sin x}\cos x\,dx=e^{\sin x}+C.
```

Pilih u=sin x. Walau sin berosilasi dan tidak injektif secara global, aturan antiturunan rantai sah pada seluruh real; tidak dibutuhkan invers sin.

### Substitusi tidak menyelesaikan semua integran

Integran $e^{-x^2}$ kontinu, sehingga FTC I menjamin mempunyai antiturunan berupa $F(x)=\int_0^x e^{-t^2}dt$. Namun aturan substitusi sederhana u=−x² tidak menghasilkan bentuk $e^u du$ karena faktor −2x tidak ada. Kita tidak boleh menambah faktor x tanpa mengubah masalah. Keberadaan antiturunan tidak berarti pasti terdapat ekspresi elementer yang kita kenal.

Pada contoh seperti $e^{-x^2}$, jangan mengklaim bukti ketidak-elementeran jika belum mengembangkan teori yang relevan. Kita cukup menyatakan metode dasar ini tidak langsung menyelesaikannya.

## 10.1 B.5 Substitusi integral tentu dan batas baru

**Teorema substitusi.** Misalkan f kontinu pada suatu interval J, dan g kontinu pada [a,b], terdiferensialkan pada (a,b), dengan citra g dalam J. Untuk memastikan integran $f(g(x))g'(x)$ Riemann terintegralkan, cukup mengasumsikan g' kontinu pada [a,b] (atau lebih umum g' terbatas dan Riemann terintegralkan; f∘g kontinu sehingga produknya terintegralkan). Maka

```math
\int_a^b f(g(x))g'(x)\,dx
=\int_{g(a)}^{g(b)} f(u)\,du.
```

**Bukti:** karena f kontinu, FTC I memberi antiturunan H pada interval J. Aturan rantai memberi turunan H(g(x)) sama dengan integran kiri. FTC II pada [a,b] memberi $H(g(b))-H(g(a))$. FTC II pada interval antara g(a),g(b), menggunakan orientasi bila urutan terbalik, memberi nilai yang sama di ruas kanan.

Tidak ada keharusan g meningkat atau injektif untuk formula ini. Jika g menurun, batas baru terbalik sehingga tanda negatif otomatis ditangani. Jika g berbalik arah di interior, kontribusi neto dalam variabel u dapat saling membatalkan; integral berorientasi, bukan panjang perjalanan u.

Contoh:

```math
\int_0^2 2x(1+x^2)^3\,dx
=\int_1^5 u^3\,du
=\left[\frac{u^4}{4}\right]_1^5=156.
```

Batas x=0,2 diubah menjadi u=1,5. Jangan mengevaluasi antiturunan dalam u pada batas x lama.

Contoh g menurun:

```math
\int_0^1 -2x\,e^{4-x^2}\,dx
=\int_4^3 e^u\,du=e^3-e^4\lt 0.
```

Jika kita membalik batas menjadi 3 ke 4 tanpa tanda minus, hasilnya salah. Kita dapat mengecek tanda integran asal negatif untuk x&gt;0.

Contoh g tidak monoton:

```math
\int_{-2}^2 2x\,e^{x^2}\,dx
=\int_4^4 e^u\,du=0.
```

g=x² kembali ke nilai awal, sehingga kontribusi negatif dari bagian kiri dan positif dari bagian kanan saling hapus. Karena integran ganjil, hasil juga bisa dibuktikan dari simetri. Jika tujuan kita memperoleh integral tak bertanda dengan faktor $|g'(x)|$, diperlukan pemisahan bagian monoton dan perhitungan sesuai definisi; teorema di atas tidak membolehkan menghapus tanda secara bebas.

### Dua praktik yang sama sah

Setelah menemukan antiturunan $H(g(x))$ dari integral tak tentu, kita boleh kembali ke x dan memakai batas a,b, **atau** tetap pada u dan memakai batas g(a),g(b). Jangan campurkan kedua cara.

Untuk integral

```math
\int_0^{\pi/4}\frac{2\cos2x}{1+\sin^2(2x)}\,dx,
```

substitusi u=sin2x memberi batas 0 ke 1, hasil arctan(1)−arctan(0)=π/4. Cara kedua: antiturunan x ialah arctan(sin2x); evaluasi di x=π/4 dan 0 memberikan nilai yang sama.

### Domain dan singularitas

Pertimbangkan

```math
\int_{-1}^1\frac{2x}{x^2}\,dx.
```

Substitusi u=x² terlihat menghasilkan batas sama 1 ke 1. Tetapi f(u)=1/u tidak kontinu pada rentang u=[0,1] dan integran asal 2/x tak terbatas di nol. Teorema substitusi integral Riemann biasa tidak berlaku. Kita tidak menyimpulkan hasil nol karena batas sama. Bahkan limit simetris yang mungkin dibentuk nantinya berbeda dari definisi integral tak wajar yang harus memeriksa kedua sisi secara terpisah.

Model substitusi hendaknya menghormati domain asal dan domain fungsi luar. Periksa apakah seluruh jalur g(x) melewati titik singular, bukan hanya kedua ujungnya.

## 10.1 B.6 Turunan integral dengan satu atau dua batas berubah

Misal f kontinu pada interval J, dan u(x),v(x) terdiferensialkan dengan citra di J. Definisikan

```math
K(x)=\int_{u(x)}^{v(x)} f(t)\,dt.
```

Pilih titik tetap c dalam J dan fungsi akumulasi $F(y)=\int_c^y f(t)\,dt$. Dari aditivitas berorientasi,

```math
K(x)=F(v(x))-F(u(x)).
```

FTC I memberi $F'=f$, dan aturan rantai berlaku pada kedua komposisi. Maka

```math
\boxed{
K'(x)=f(v(x))v'(x)-f(u(x))u'(x).
}
```

Kedua batas dapat saling melewati, orientasi integral menangani tandanya. Jika u atau v konstan, turunan batas tersebut nol. Teorema juga berlaku secara lokal jika f Riemann terintegralkan pada semua ruas yang dibutuhkan dan kontinu di u(x_0),v(x_0), meskipun mungkin diskontinu di bagian tengah. Untuk penerapan sederhana, pastikan kedua batas pada titik interior J atau gunakan versi satu sisi yang sesuai.

Contoh:

```math
K(x)=\int_{x^2}^{3x}\frac{dt}{1+t^2}.
```

Turunannya adalah

```math
K'(x)=\frac3{1+9x^2}-\frac{2x}{1+x^4}.
```

Tidak perlu mengevaluasi integral untuk memperoleh turunan. Jika x=0, kedua batas sama sehingga K(0)=0, tetapi K'(0)=3. Kesamaan nilai integral nol di satu titik tidak menjamin turunannya nol.

### Komposisi integral dan fungsi luar

Untuk $H(x)=\left(\int_0^x e^{-t^2}\,dt\right)^3$, FTC I dan aturan rantai memberi

```math
H'(x)=3\left(\int_0^x e^{-t^2}\,dt\right)^2 e^{-x^2}.
```

Perhatikan perbedaan $\int_0^{x^3}f(t)\,dt$ (batas atas kubik) dan $(\int_0^x f(t)\,dt)^3$ (nilai akumulasi kubik). Turunan pertama $3x^2 f(x^3)$; turunan kedua $3(\int_0^x f)^2 f(x)$.

Jika fungsi akumulasi $F(x)=\int_0^x (1+t^2)^{-1}dt$, maka F' positif pada real, sehingga F meningkat ketat. Fungsi invers $F^{-1}$ pada citranya memiliki turunan

```math
(F^{-1})'(y)=\frac1{F'(F^{-1}(y))}
=1+(F^{-1}(y))^2.
```

Kita tidak perlu menemukan invers eksplisit untuk menulis rumus tersebut. Teorema invers memastikan citra dan domain diperiksa.

Jika f kontinu, nested integral seperti

```math
J(x)=\int_0^{\sin x}\left(\int_1^{u^2} f(t)\,dt\right)du
```

mempunyai fungsi integran luar kontinu karena fungsi akumulasi dari f kontinu. FTC I pada integral luar dan aturan rantai bagi batas $\sin x$ memberi

```math
J'(x)=\cos x\int_1^{\sin^2x} f(t)\,dt.
```

Kita tidak mendiferensialkan integral di dalam secara otomatis saat hanya diperlukan nilainya di batas luar. Jika lalu mencari J'', baru gunakan hasil kali dan rantai lagi:

```math
J''(x)=-\sin x\int_1^{\sin^2x} f(t)\,dt+
2\sin x\cos^2x f(\sin^2x).
```

Contoh komposisi tiga tingkat: untuk akumulasi F kontinu terdiferensialkan dengan F'=f, fungsi $F(F(x^2))$ memiliki turunan $f(F(x^2))f(x^2)2x$ pada domain tempat kedua masukan sah. Tetap periksa bahwa nilai F(x²) berada pada interval definisinya.

### Batas datar dan kontinuitas integran

Jika f diskontinu di suatu batas, formula FTC I tidak otomatis dapat digunakan. Namun karena F akumulasi dari f terbatas memiliki sifat Lipschitz, mungkin komposisinya terdiferensialkan ketika batas itu sendiri mempunyai turunan nol.

Misal $f(t)=0$ jika $t\lt 0$ dan 1 jika $t\ge0$ pada [-1,1], dan $F(y)=\int_0^y f(t)dt=\max(y,0)$. F tidak terdiferensialkan di 0. Tetapi $F(x^2)=x^2$ pada lingkungan x=0 sehingga komposisi terdiferensialkan dengan turunan 0. Hasil tidak boleh dijelaskan melalui aturan rantai biasa F'(0) yang tidak ada.

Secara umum jika $g(x_0)=c$, $g'(x_0)=0$ dan F Lipschitz dengan konstanta M, maka

```math
\left|\frac{F(g(x_0+h))-F(g(x_0))}{h}\right|
\le M\left|\frac{g(x_0+h)-g(x_0)}h\right|\longrightarrow0.
```

Ini bukti langsung tanpa syarat terdiferensialkan pada fungsi luar di c. Perlu domain g(x_0+h) tetap di interval tempat F Lipschitz.

### Ketika x juga muncul di integran

Untuk $J(x)=\int_a^x x f(t)\,dt$, x adalah parameter tetap terhadap integrasi t. Linearitas memberi $J(x)=x\int_a^x f(t)dt$. Turunannya dengan hasil kali:

```math
J'(x)=\int_a^x f(t)\,dt+x f(x).
```

Mengambil hanya nilai integran di t=x akan kehilangan suku pertama. Rumus umum diferensiasi di bawah tanda integral memerlukan teorema dan hipotesis tambahan; contoh ini hanya memakai pemisahan faktor dan FTC I.

Contoh integral berbobot yang dapat dianalisis melalui pemisahan:

```math
G(x)=\int_0^x (x-t)f(t)\,dt
=x\int_0^x f(t)\,dt-\int_0^x tf(t)\,dt.
```

Jika f kontinu, FTC I dan hasil kali memberi $G'(x)=\int_0^x f(t)dt$ (suku $xf(x)$ saling membatalkan), sehingga $G''(x)=f(x)$. Karena G(0)=0 dan G'(0)=0, G sama dengan integral iteratif $\int_0^x(\int_0^u f(t)dt)du$ melalui teorema turunan nol atas selisihnya.

Untuk $H(x)=\int_0^x(x-t)^2f(t)dt$, kembangkan polinom x²−2xt+t² dan turunkan tiap bagian yang terpisah. H'=2G karena suku batas $x^2f(x)-2x^2f(x)+x^2f(x)=0$. Maka H''=2G' dan H'''=2f. Ini menunjukkan bagaimana akumulasi berulang menghasilkan antiturunan berorde lebih tinggi tanpa memakai teori pertukaran urutan integral ganda.

## 10.1 B.7 Rata-rata lokal dan konstruksi antiturunan

FTC I segera memberi satu identitas limit berguna: jika f kontinu di c dan terintegralkan pada ruas sekitar,

```math
\lim_{h\to0}\frac1h\int_c^{c+h} f(t)dt=f(c).
```

Misal f kontinu pada [0,1]. Untuk $x\gt 0$,

```math
x\int_0^{1/x} f(t)dt
=\frac1{1/x}\int_0^{1/x} f(t)dt
\longrightarrow f(0)
\quad(x\to+\infty).
```

Pada x≥1, setiap integral adalah integral Riemann biasa pada ruas dalam [0,1]; limit terhadap x tidak mengubahnya menjadi integral tak wajar.

Secara serupa, jika f kontinu di a, maka $\frac1h\int_a^{a+2h}f(t)dt\to2f(a)$ dari kedua sisi yang sah. Pembuktian dengan mengganti perubahan panjang $k=2h$ identik dengan FTC I. Untuk batas $a+h^2$ sebagai gantinya, kuosien $\frac1h\int_a^{a+h^2}f\to0$ oleh pembatas magnitudo $M|h|$, konsisten dengan turunan rantai saat batas dalam mempunyai turunan nol.

Jika diminta menemukan suatu fungsi y dengan $y^{(3)}=f$ dan f kontinu, salah satu konstruksi adalah integrasikan f tiga kali dengan titik awal tetap, menggunakan FTC I pada setiap tahap. Menemukan formula elementer tidak selalu diperlukan. Konstanta bebas dari setiap tahap dapat berupa polinom derajat paling tinggi 2 pada hasil akhir; kondisi awal tambahan akan menentukan koefisien tersebut. Persamaan integral dasar dan syarat awal yang lebih kompleks akan dibahas di CI10 lanjut.

## 10.1 B.8 Latihan bertingkat

Pada setiap integral tak tentu, tambahkan konstanta pada komponen domain yang relevan. Pada integral tentu, periksa integrabilitas sebelum mengevaluasi. Jangan memakai integral tak wajar atau teorema diferensiasi di bawah tanda integral yang belum dibangun.
1. Temukan semua antiturunan $9x^2-5$.
2. Jika y'=8x−1 dan y(2)=10, cari y.
3. Pada domain R\{0}, jelaskan keluarga antiturunan 1/x.
4. Integralkan $5x^{3/2}$ pada x&gt;0.
5. Integralkan $3x^{-4}$ pada komponen x≠0.
6. Hitung $\int_0^9\sqrt x\,dx$.
7. Hitung $\int_{-2}^{-1}1/x\,dx$.
8. Mengapa integral Riemann biasa ∫₀¹ x^(−1/2) tidak ada?
9. Integralkan $(x-2)^2(x+1)$ dengan ekspansi.
10. Integralkan $e^{−5x}$.
11. Integralkan $3^x$.
12. Integralkan $\sin(4x+1)$.
13. Integralkan $\cos^2(3x)$.
14. Hitung $\int_0^{\pi/2}\sin^2xdx$.
15. Hitung $\int_0^{\sqrt3}\frac{dx}{1+x^2}$.
16. Hitung $\int_0^{1/2}(1-x^2)^{-1/2}dx$.
17. Integralkan $6/(3x+2)$ pada komponen domain x≠−2/3.
18. Integralkan $8x(x^2+1)^3$.
19. Integralkan $x e^{2x^2}$.
20. Integralkan $3x^2/\sqrt{2+x^3}$ pada domain tepat.
21. Integralkan $\sin(2x)\cos(2x)$.
22. Hitung $\int_1^2 3x^2(1+x^3)^2dx$ dengan batas baru.
23. Hitung $\int_0^1 -3e^{2-3x}dx$.
24. Hitung $\int_{-1}^1 2x\cos(x^2)dx$.
25. Buktikan teorema substitusi untuk f kontinu dan g C¹.
26. Hitung $\int_0^{\pi/6}\frac{3\cos3x}{1+\sin^2(3x)}dx$.
27. Mengapa substitusi u=x² tidak membuktikan ∫₋₁¹2/x dx=0 sebagai integral Riemann?
28. Cari turunan $\int_0^{x^3}\cos(t^2)dt$.
29. Cari turunan $\int_{2x}^{x+1}e^{t^2}dt$.
30. Cari turunan $\left(\int_0^x\sin(t^2)dt\right)^2$.
31. Cari turunan $\int_1^{x^2}(\int_0^{u^3} e^{-t^2}dt)du$.
32. Jika F(x)=∫₀ˣ e^(t²) dt, cari F''(0) tanpa menghitung F.
33. Jika F(x)=∫₀ˣ f(t)dt dan f kontinu, cari turunan $xF(x)$.
34. Jika G(x)=∫₀ˣ (x−t)f(t)dt dan f kontinu, cari G''.
35. Jika F akumulasi integran terbatas, dan g terdiferensialkan dengan g'(a)=0, apakah F∘g dapat diturunkan di a?
36. Hitung limit $\lim_{h\to0} h^{-1}\int_0^{4h}\cos t\,dt$.
37. Jika $F(x)=\int_0^x (2+t^2)dt$, cari $(F^{-1})'(y)$ pada citranya.
38. Bila f kontinu, berikan fungsi dengan turunan kedua = f dan nilai awal y(0)=y'(0)=0.

## 10.1 B.9 Solusi latihan

1. $3x^3-5x+C$ pada real.
2. y=4x²−x+C; di x=2 memberi 14+C=10, C=−4.
3. F(x)=ln x+C₊ untuk x&gt;0, ln(−x)+C₋ untuk $x\lt 0$; konstanta independen.
4. $2x^{5/2}+C$.
5. $-x^{-3}+C$ (konstanta per komponen).
6. $[2x^{3/2}/3]_0^9=18$.
7. $[\ln|x|]_{-2}^{-1}=0-\ln2=-\ln2$, interval seluruhnya negatif.
8. Integran tidak terbatas di dekat 0, meskipun memiliki antiturunan 2√x pada x&gt;0. Perlu definisi tak wajar.
9. Ekspansi x³−3x²+4. Antiturunan $x^4/4-x^3+4x+C$.
10. $-e^{-5x}/5+C$.
11. $3^x/\ln3+C$.
12. $-\cos(4x+1)/4+C$.
13. $x/2+\sin(6x)/12+C$ dari identitas setengah sudut.
14. $[x/2-\sin2x/4]_0^{\pi/2}=\pi/4$.
15. $[\arctan x]_0^{\sqrt3}=\pi/3$.
16. $[\arcsin x]_0^{1/2}=\pi/6$.
17. $2\ln|3x+2|+C$.
18. u=x²+1, du=2x dx; hasil $(x^2+1)^4+C$.
19. u=2x², du=4x dx; hasil $e^{2x^2}/4+C$.
20. u=2+x³, du=3x²dx; hasil $2\sqrt{2+x^3}+C$ saat x&gt;−∛2.
21. u=sin2x, du=2cos2x dx; hasil $\sin^2(2x)/4+C$.
22. u=1+x³; batas 2 ke 9. $[u^3/3]_2^9=(729-8)/3=721/3$.
23. u=2−3x, batas 2 ke −1; $e^{-1}-e^2$.
24. u=x², batas 1 ke 1, hasil nol. Integran asal kontinu ganjil; g tidak perlu injektif.
25. H antiturunan f dari FTC I. Aturan rantai memberi (H∘g)'=f(g)g', integral kiri dari FTC II sama H(g(b))−H(g(a)), yang melalui FTC II berorientasi sama integral kanan.
26. u=sin3x, 0 ke1, hasil arctan1−arctan0=π/4.
27. f(u)=1/u singular pada rentang u [0,1], integran asal tak terbatas di 0. Hipotesis gagal.
28. $3x^2\cos(x^6)$.
29. $e^{(x+1)^2}-2e^{4x^2}$.
30. $2(\int_0^x\sin(t^2)dt)\sin(x^2)$.
31. $2x\int_0^{x^6}e^{-t^2}dt$.
32. F'=e^(x²), F''=2x e^(x²), nilai 0.
33. $F(x)+xf(x)$, bukan hanya xf(x).
34. Pisahkan $x\int_0^x f-\int_0^x tf$; turunan pertama ∫₀ˣf, turunan kedua f(x).
35. Ya jika g(x) tetap pada domain F sekitar a, oleh Lipschitz: magnitudo kuosien ≤M|kuosien g|→0.
36. 4, karena rata-rata lokal integran pada 0 menuju cos0=1.
37. F'&gt;0, sehingga invers ada; teorema invers memberi $1/(2+(F^{-1}(y))^2)$.
38. $y(x)=\int_0^x (\int_0^u f(t)dt)du$; kedua diferensiasi FTC I memberi f dan kondisi awal langsung.

## 10.1 B.10 Evaluasi penguasaan

1. Jika y'=3x²+4 dan y(1)=1, tentukan y pada R.
2. Integralkan 1/(x−2) dan jelaskan konstanta pada domain terpisah.
3. Hitung $\int_0^{\pi/2}\cos^2xdx$.
4. Hitung $\int_0^1\frac{2x}{1+x^2}dx$ dengan batas baru dan cek.
5. Buktikan mengapa substitusi integral tentu tidak mensyaratkan g monoton.
6. Cari turunan $\int_{\cos x}^{x^2}e^{-t^2}dt$.
7. Cari turunan kedua $J(x)=\int_0^{x^2}(\int_0^u f(t)dt)du$, f kontinu.
8. Apakah FTC II membenarkan $\int_{-1}^2 1/x^2dx=[-1/x]_{-1}^2$?

## 10.1 B.11 Kunci evaluasi

1. y=x³+4x+C, kondisi awal 1=5+C memberi C=−4.
2. ln|x−2|+C pada masing-masing (−∞,2),(2,∞); kedua konstanta independen.
3. $[x/2+\sin2x/4]_0^{\pi/2}=\pi/4$.
4. u=1+x², batas 1 ke2; [ln u]₁²=ln2. Turunan ln(1+x²) memberi integran.
5. Hasil dari aturan rantai dan FTC II adalah H(g(b))−H(g(a)); bentuk itu berlaku terlepas arah g dan sama integral berorientasi antara g(a),g(b). Perlu integrabilitas dan domain, bukan injektivitas.
6. $2x e^{-x^4}+\sin x\,e^{-\cos^2 x}$ (tanda minus dari batas bawah lalu cos'−sin).
7. J'=$2x\int_0^{x^2}f(t)dt$. J''=$2\int_0^{x^2}f(t)dt+4x^2f(x^2)$.
8. Tidak, integran tidak terbatas di 0 dan G tidak kontinu/terdefinisi pada seluruh interval. Integral Riemann tidak ada; pembahasan tak wajar memerlukan definisi lain.

Target pribadi minimal 7 dari 8, termasuk pembuktian teorema dan syarat domain. Evaluasi lintas CI10 disusun setelah semua unit ditutup.

## 10.1 B.12 Kredit dan batas sumber

- R4 Michael Spivak, *Calculus* edisi keempat (2008), Ch14 pp.285–302, dibaca langsung: antiturunan dan FTC pp.285–290, komposisi dan batas integral berubah pp.292–294, latihan pp.296–300 (batas bertingkat, invers akumulasi, faktor parameter x, integral berulang, kondisi integran dan limit rata-rata lokal); substitusi dasar dibuktikan melalui rantai dan FTC. Persamaan integral lanjut, area geometri/invers, dan integral tak wajar dari latihan bab tersebut diletakkan di unit CI10 selanjutnya atau Calculus II.
- R3 Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Ch XVII–XIX pp.191–226, dibaca langsung; khususnya Ch XVIII pp.198–209 (konstanta integrasi, antiturunan pangkat, linearitas, log, eksponensial, trig, identitas), Ch XIX pp.210–215 (orientasi/batas tentu dan pembatalan konstanta). Area, volume, polar dan RMS mengikuti lingkup tersendiri, bukan dianggap selesai oleh bab teknik ini.
- R7 Courant–Robbins, revisi Stewart, *What Is Mathematics?* edisi kedua (1996), VIII §5 pp.436–442, audit OCR halaman aktual tim penulis: antiturunan pangkat/radikal, sinus/kosinus, arctan dan nilai π/4, transformasi variabel melalui rantai, perbedaan primitive dan integral tentu. Pembuktian serta contoh dan soal di sini orisinal; log integral dan derivasi alternatif trig dikerjakan pada unit berikutnya.
