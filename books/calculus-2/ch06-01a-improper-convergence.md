# Bab 6.1 A — Integral tak wajar — memberi makna pada batas yang tidak biasa

Dalam Kalkulus I, integral Riemann diperkenalkan pada selang tertutup dan terbatas, dengan fungsi yang terbatas dan Riemann-integrabel. Sekarang kita memperluas gagasan tersebut melalui limit.

Bayangkan debit air yang menurun sepanjang waktu, tetapi tidak pernah benar-benar berhenti. Mungkinkah jumlah air yang mengalir selama waktu yang tak berbatas tetap berhingga? Atau pertimbangkan fungsi yang melonjak di dekat satu titik. Apakah luas di sekitar lonjakan pasti tak berhingga?

Kedua pertanyaan ini tidak dapat dijawab hanya dengan melihat penampilan grafik. Kita harus memisahkan integral biasa dari limitnya.

**Prasyarat:** integral tentu dan FTC, limit satu sisi dan di tak hingga, kelengkapan real, uji monotonicitas, ketaksamaan integral, substitusi, integrasi parsial dan fungsi rasional.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 9, hlm. 197–204. R4, Michael Spivak, *Calculus*, Bab 19, hlm. 388–398, khususnya soal 35–39 dan 43(a) hlm. 391–394,397; Bab 23 hlm. 471–482 dan soal 17 hlm. 494 sebagai jembatan deret, perbandingan, dan konvergensi absolut. Contoh dan latihan bab ini adalah susunan asli. Evaluasi eksak integral khusus, gamma/Wallis/Gaussian, dan hubungan dengan deret dipelajari tersendiri, bukan dinyatakan selesai di sini.

## CII06.01 — Ujung tak berhingga dan limit independen

### Arti istilah

Integral *improper*, diterjemahkan sebagai integral tak wajar, bukan integral yang salah. Kata *proper* berkaitan dengan sesuatu yang memenuhi sifat atau kondisi asal. Kita meninggalkan sebagian hipotesis integral tentu biasa, lalu mendefinisikan objek baru menggunakan limit integral biasa.

*Konvergen* berakar dari Latin *convergere*, menuju bersama atau mendekat. Dalam konteks integral tak wajar, konvergen berarti limit yang mendefinisikan integral ada sebagai bilangan real berhingga. *Divergen* berarti gagal mencapai limit real berhingga. Divergensi dapat terjadi karena limit menuju $+\infty$, menuju $-\infty$, atau karena tidak ada limit bahkan dalam pengertian extended real.

Perbedaan ini penting. R6 hlm. 201–204 menyebut batas yang menuju tak hingga sebagai DNE (*does not exist*). Secara real berhingga itu benar, tetapi dalam analisis kita perlu membedakan divergent ke $+\infty$ dari osilasi tanpa batas tunggal.

### Definisi pada satu ujung

Andaikan $f$ Riemann-integrabel pada setiap selang terbatas $[a,R]$ dengan $R\gt a$. Definisikan

```math
\int_a^\infty f(x)\,dx
:=\lim_{R\to+\infty}\int_a^R f(x)\,dx,
```

jika limit ada berhingga.

Definisi serupa pada ujung kiri:

```math
\int_{-\infty}^b f(x)\,dx
:=\lim_{L\to-\infty}\int_L^b f(x)\,dx.
```

Perhatikan bahwa simbol tak hingga bukan bilangan yang dimasukkan ke antiturunan. Kita menghitung dengan $R,L$ berhingga, baru mengambil limit.

### Contoh: laju menurun yang jumlahnya berhingga

Hitung $\int_0^\infty 6e^{-3x}\,dx$.

```math
\int_0^R6e^{-3x}\,dx
=[-2e^{-3x}]_0^R=2(1-e^{-3R}).
```

Ketika $R\to+\infty$, eksponensial menuju nol. Hasil integral tak wajar adalah 2.

Jika $x$ adalah detik dan laju $6e^{-3x}$ liter per detik, nilai integral adalah 2 liter. Selang waktu tak berhingga tidak mengharuskan jumlah air tak berhingga.

Sebaliknya,

```math
\int_1^R\frac{dx}{x}=\ln R.
```

Fungsi $1/x$ menuju nol, tetapi integralnya menuju $+\infty$. Peluruhan menuju nol saja tidak cukup.

Contoh limit yang bukan $\pm\infty$:

```math
\int_0^R\cos x\,dx=\sin R.
```

Ada barisan $R\to\infty$ yang memberikan nilai 1 dan barisan lain yang memberikan nilai $-1$. Limit tidak ada. Jangan menyebutnya $+\infty$ atau $-\infty$.

### Apakah integrasi konvergen memaksa fungsi menuju nol?

Tidak, tanpa hipotesis tambahan. Misalkan fungsi kontinu terdiri dari puncak segitiga tinggi satu di setiap bilangan bulat $n\ge1$, dengan setengah lebar $h_n=2^{-n-2}$, dan nol di luar segitiga. Setiap luas segitiga ialah $h_n$. Semua segitiga terpisah, sehingga luas total berhingga (jumlah geometrik).

Namun $f(n)=1$ untuk semua $n$. Jadi $\lim_{x\to\infty}f(x)$ tidak nol, bahkan tidak ada.

Jika $f$ nonnegatif dan tak meningkat, konvergensi memang memaksa limitnya nol. Fungsi monoton nonnegatif memiliki limit $l\ge0$; bila $l\gt 0$, integral dari $a$ ke $R$ paling sedikit $l(R-a)$ dan divergen.

### Dua ujung tak berhingga

Untuk $\int_{-\infty}^{\infty} f$, pilih titik pisah real $c$. Definisi biasa mensyaratkan kedua integral

```math
\int_{-\infty}^c f(x)\,dx,\qquad
\int_c^\infty f(x)\,dx
```

konvergen **secara independen** dan berhingga. Jumlah kedua limit itulah integral.

Jika keduanya konvergen, pilihan $c$ tidak mengubah jumlah: mengganti titik pisah hanya memindahkan satu integral biasa berhingga dari satu bagian ke bagian lain. Kebalikannya: bila satu bagian divergen, pemindahan titik pisah tidak memperbaiki divergensi, karena hanya menambah atau mengurangi bilangan berhingga.

Contoh $\int_{-\infty}^{\infty}e^{-|x|}\,dx$: pisahkan di nol, peroleh $\int_{-\infty}^0e^x dx=1$ dan $\int_0^\infty e^{-x}dx=1$. Jumlah 2.

Namun

```math
\int_{-R}^{R}\frac{x}{1+x^2}\,dx=0
```

untuk setiap $R\gt 0$. Mengapa ini tidak membuktikan konvergensi? Karena antiturunan $\frac12\ln(1+x^2)$ menunjukkan bagian kiri menuju $-\infty$ dan bagian kanan menuju $+\infty$. Kedua limit terpisah gagal.

Limit simetris ini disebut nilai utama Cauchy (*Cauchy principal value*). Ia dapat bermakna dalam teori lain, tetapi bukan definisi integral tak wajar biasa. Kita tidak boleh melakukan operasi $-\infty+\infty=0$.

### Kriteria Cauchy untuk ekor integral

Untuk fungsi yang lokal Riemann-integrabel, definisikan $F(R)=\int_a^R f$. Kelengkapan real memberi ekuivalensi:

```math
\int_a^\infty f\ \text{konvergen}
\iff
\forall\varepsilon\gt 0\ \exists R_0
\ \forall v\gt u\ge R_0:
\left|\int_u^v f(x)\,dx\right|\lt \varepsilon.
```

Jika limit $F(R)$ ada, selisih $F(v)-F(u)$ kecil karena keduanya dekat limit. Sebaliknya, ambil barisan $R_n=a+n$; kondisi di atas membuat $F(R_n)$ barisan Cauchy, maka konvergen. Untuk $R$ di antara dua anggota yang cukup besar, selisih dengan $F(R_n)$ juga kecil, sehingga seluruh limit $F(R)$ ada.

Kriteria ini sangat berguna ketika antiturunan tidak diketahui. Yang kita kendalikan bukan seluruh luas, melainkan semua ekor yang cukup jauh. Versi satu sisi dekat titik singular memakai $a\lt u\lt v\lt a+\delta$ sebagai ganti ekor besar.

## CII06.02 — Ujung singular, pemisahan internal dan uji pangkat

### Singularitas

Kata *singular* berasal dari Latin *singularis*, sesuatu yang tersendiri. Di sini singularitas menunjuk titik tempat fungsi tidak memenuhi keteraturan yang kita perlukan, misalnya tidak terbatas atau tidak didefinisikan.

Asimtot vertikal adalah perilaku limit tak hingga pada salah satu sisi. Tidak berarti nilai fungsi di titik tersebut sama dengan tak hingga; nilai tersebut bisa tidak didefinisikan sama sekali.

Tidak semua ketakteraturan adalah asimtot vertikal. Fungsi $\sin(1/x)$ terdefinisi untuk $x\ne0$ dan berosilasi dekat nol, tetapi tetap terbatas. Jika kita memberikan nilai apa saja di nol, fungsi tersebut Riemann-integrabel pada $[0,1]$: ia kontinu kecuali di satu titik, dan kontribusi selang kecil di sekitar nol dikendalikan oleh panjang selangnya. Limit integral terpotong pun ada.

### Definisi dekat ujung

Jika $f$ integrabel pada setiap $[a+\varepsilon,b]$ untuk $\varepsilon\gt 0$ cukup kecil tetapi tidak memenuhi hipotesis di $a$, kita definisikan

```math
\int_a^b f(x)\,dx
:=\lim_{\varepsilon\downarrow0}\int_{a+\varepsilon}^b f(x)\,dx
```

apabila limit berhingga. Untuk ujung kanan yang singular gunakan $b-\varepsilon$ dan limit dari kiri.

Contoh:

```math
\int_0^4\frac{dx}{\sqrt{x}}
=\lim_{\varepsilon\downarrow0}
[2\sqrt{x}]_\varepsilon^4=4.
```

Integran tumbuh tanpa batas di nol, tetapi luas berhingga. Perhatikan: limit dihitung sebelum substitusi nilai nol pada integran. Antiturunan memiliki limit berhingga, yang menjadi dasar hasil.

### Titik singular di interior

Jika $c$ berada antara $a$ dan $b$ dan merupakan titik singular, dua limit harus dihitung terpisah.

```math
\int_a^b f(x)\,dx=
\lim_{u\uparrow c}\int_a^u f(x)\,dx+
\lim_{v\downarrow c}\int_v^b f(x)\,dx.
```

Syaratnya kedua limit berhingga. Jika ada beberapa titik singular, pisahkan di semuanya. Jika dua ujung pada suatu potongan bermasalah, gunakan satu titik aman di dalam dan periksa masing-masing ujung secara independen.

Misalnya $\int_{-1}^2 |x|^{-1/2}\,dx$ mempunyai satu singularitas di nol. Bagian kiri, dengan substitusi $t=-x$, menjadi $\int_0^1 t^{-1/2}dt=2$. Bagian kanan $\int_0^2x^{-1/2}dx=2\sqrt2$. Jumlah $2+2\sqrt2$.

Untuk $\int_{-1}^1 dx/x$, bagian kiri menuju $-\infty$ dan kanan $+\infty$. Limit simetris nol tidak menyelamatkan integral biasa. Untuk $\int_{-1}^1 dx/x^2$, kedua bagian menuju $+\infty$; bahkan nilai utama simetris divergen.

### Uji pangkat di tak hingga

Untuk $p$ real dan $a\gt 0$,

```math
\int_a^R x^{-p}\,dx
=\begin{cases}
\dfrac{R^{1-p}-a^{1-p}}{1-p}, & p\ne1,\\[4pt]
\ln R-\ln a, & p=1.
\end{cases}
```

Jika $p\gt 1$, eksponen $1-p$ negatif, sehingga $R^{1-p}\to0$. Jika $p\lt 1$, suku tersebut membesar tanpa batas. Jika $p=1$, logaritma membesar.

Maka

```math
\int_a^\infty x^{-p}\,dx\ \text{konvergen}
\iff p\gt 1,
\qquad I=\frac{a^{1-p}}{p-1}\quad (p\gt 1).
```

### Uji pangkat dekat nol

Untuk $b\gt 0$,

```math
\int_\varepsilon^b x^{-p}\,dx
=\frac{b^{1-p}-\varepsilon^{1-p}}{1-p}\quad(p\ne1).
```

Sekarang $\varepsilon$ menuju nol, bukan tak hingga. Jika $p\lt 1$, pangkat $1-p$ positif dan suku bawah menuju nol. Jika $p\gt 1$, suku bawah membesar; untuk $p=1$, $-\ln\varepsilon$ membesar.

```math
\int_0^b x^{-p}\,dx\ \text{konvergen}
\iff p\lt 1,
\qquad I=\frac{b^{1-p}}{1-p}\quad(p\lt 1).
```

Jangan tertukar: di tak hingga perlu peluruhan cepat ($p\gt 1$), dekat nol perlu lonjakan tidak terlalu kuat ($p\lt 1$). Tidak ada $p$ yang membuat $\int_0^\infty x^{-p}dx$ konvergen di kedua ujung.

Uji pangkat dekat $c$ memakai perubahan variabel $t=|x-c|$ pada tiap sisi.

### Contoh dua singularitas

Pertimbangkan $\int_0^1 x^{-2/3}(1-x)^{-1/4}dx$. Kita belum memerlukan antiturunan.

Pada $(0,1/2]$, faktor $(1-x)^{-1/4}$ terbatas oleh $2^{1/4}$. Karena $2/3\lt 1$, singularitas nol dapat ditangani. Pada $[1/2,1)$, faktor $x^{-2/3}$ terbatas oleh $2^{2/3}$, dan $1/4\lt 1$. Jadi integral konvergen pada kedua ujung. Argumen ini akan diformalkan dalam uji perbandingan.

## CII06.03 — Uji perbandingan, absolut dan kondisional

### Pengetahuan tanpa antiturunan

Kita tidak selalu dapat mencari nilai integral dalam bentuk elementer. Tetapi sering kali kita dapat membuktikan konvergensinya. Ini adalah pengetahuan yang berbeda: mengetahui integral ada bukan mengetahui nilai tepatnya.

Misalkan $0\le f(x)\le g(x)$ untuk semua $x\ge A$, dan kedua fungsi integrabel pada setiap potongan terbatas. Kita periksa bagian ekor saja; potongan awal yang regular menambah bilangan berhingga.

Karena $f\ge0$, $F(R)=\int_A^R f$ merupakan fungsi tak menurun. Jika $\int_A^\infty g$ konvergen, $F$ dibatasi dari atas, maka memiliki limit real berhingga menurut kelengkapan.

```math
0\le f\le g,\quad
\int_A^\infty g\lt \infty
\quad\Longrightarrow\quad
\int_A^\infty f\lt \infty.
```

Sebaliknya, bila $\int_A^\infty f=+\infty$, maka integral $g$ juga divergen ke $+\infty$, karena taksirannya selalu lebih besar.

Tidak berlaku implikasi sebaliknya. Fungsi kecil dapat konvergen meski pembanding besar divergen ($x^{-2}\le x^{-1}$ pada $x\ge1$). Fungsi besar dapat divergen meski pembanding kecil konvergen.

Prinsip yang sama berlaku di dekat ujung singular: ganti integrasi sampai $R$ menjadi integrasi dari $\varepsilon$, gunakan fungsi batas monoton.

### Contoh perbandingan

Untuk $x\ge1$, $e^{-x^2}\le e^{-x}$. Karena ekor eksponensial konvergen dan bagian $[0,1]$ kontinu, $\int_0^\infty e^{-x^2}dx$ konvergen. Kita belum menghitung nilainya.

Sebaliknya, untuk $x\ge1$,

```math
\frac{1}{\sqrt{x^2+4}}\ge\frac{1}{\sqrt5\,x}.
```

Karena perbandingan dengan $1/x$, integral pertama divergen pada tak hingga.

### Uji perbandingan limit

Andaikan $f,g$ nonnegatif dekat ujung yang diperiksa, dan $g\gt 0$. Jika

```math
\lim_{x\to\infty}\frac{f(x)}{g(x)}=L,
\qquad 0\lt L\lt \infty,
```

maka terdapat angka $m,M\gt 0$ sehingga $mg(x)\le f(x)\le Mg(x)$ untuk semua $x$ cukup besar. Misalnya, dari definisi limit ambil $m=L/2$ dan $M=3L/2$.

Akibatnya kedua integral konvergen bersama atau divergen bersama. Untuk singularitas ujung, ganti limit dengan limit satu sisi menuju titik tersebut.

Jika $L=0$, kita hanya memperoleh batas atas bagi $f$ oleh kelipatan $g$. Jadi konvergensi $g$ menyiratkan konvergensi $f$, dan divergensi $f$ menyiratkan divergensi $g$. Jika $g$ divergen, belum ada keputusan.

Jika $L=+\infty$, diperoleh batas bawah bagi $f$ oleh kelipatan $g$. Divergensi $g$ menyiratkan divergensi $f$, dan konvergensi $f$ menyiratkan konvergensi $g$. Jika $g$ konvergen, belum ada keputusan.

Contoh:

```math
\frac{(2x+3)/(x^3+5)}{x^{-2}}\longrightarrow2
\qquad(x\to\infty).
```

Karena $\int_1^\infty x^{-2}dx$ konvergen, integral fungsi rasional tersebut juga konvergen.

Dekat nol, $(e^x-1)/x\to1$, sehingga $(e^x-1)/x^{3/2}$ sebanding dengan $x^{-1/2}$ dan integrabel. Sebaliknya $(e^x-1)/x^2$ sebanding dengan $x^{-1}$, sehingga divergen.

### Konvergensi absolut

Jika integral dari $|f|$ konvergen, kita menyebut $f$ terintegralkan secara absolut pada daerah itu. *Absolut* berkaitan dengan Latin *absolutus*, lepas dari yang lain: di sini besar kontribusi dihitung tanpa tanda yang dapat saling membatalkan.

Dari ketaksamaan segitiga integral,

```math
\left|\int_u^v f(x)\,dx\right|
\le\int_u^v |f(x)|\,dx.
```

Jika ekor integral $|f|$ menuju nol menurut kriteria Cauchy, maka ekor integral $f$ pun memenuhi kriteria itu. Jadi konvergensi absolut menyiratkan konvergensi. Untuk daerah yang memiliki beberapa ujung singular, gunakan argumen pada setiap ujung.

Contoh:

```math
\left|\frac{\cos x}{x^2+1}\right|
\le\frac1{x^2+1}\le\frac1{x^2}\quad(x\ge1).
```

Maka $\int_0^\infty \cos x/(1+x^2)\,dx$ konvergen absolut. Tidak perlu mengetahui nilai tepatnya.

Konvergensi *kondisional* berarti integral bertanda konvergen, tetapi integral nilai absolutnya tidak. Kata ini tidak berarti konvergensi hanya benar jika kita memilih pemotongan simetris: setiap ujung biasa tetap harus konvergen sendiri. Ia berarti pembatalan tanda diperlukan agar ekor kecil. Contoh penting dibuktikan pada bagian berikut.

## CII06.04 — Osilasi, Dirichlet dan batas ekor

*Osilasi* berakar dari kata Latin yang berkaitan dengan ayunan. Fungsi osilatori berulang kali berubah tanda atau nilai. Pembatalan positif dan negatif dapat membuat integral bertanda konvergen walaupun luas absolut tak berhingga.

### Contoh pusat: integral sinus dibagi x

Pertimbangkan

```math
I=\int_0^\infty\frac{\sin x}{x}\,dx.
```

Dekat nol, $\sin x/x\to1$. Berikan nilai satu di nol untuk memperoleh perluasan kontinu. Bagian awal integrabel.

Untuk ekor, gunakan integral tentu pada $1\le A\lt B$. Integrasi parsial dengan $u=1/x,dv=\sin x\,dx$ memberi

```math
\int_A^B\frac{\sin x}{x}\,dx
=\left[-\frac{\cos x}{x}\right]_A^B
-\int_A^B\frac{\cos x}{x^2}\,dx.
```

Taksir nilai absolut:

```math
\left|\int_A^B\frac{\sin x}{x}\,dx\right|
\le\frac1A+\frac1B+\int_A^B\frac{dx}{x^2}
=\frac2A.
```

Karena $A$ dapat dibuat sebesar apa pun dan $B\gt A$ bebas, kriteria Cauchy menyatakan integral konvergen. Inilah argumen yang melandasi R4 soal 43(a) hlm. 397. Bentuk ini juga memberi batas galat ekor $2/A$ bila integral dipotong pada $A$.

**Kita belum menghitung nilai tepat integral.** Soal 43(b–d) mengembangkan langkah tambahan untuk mendapatkan nilai $\pi/2$. Pembuktian eksak tersebut dibahas terpisah, bukan disimpulkan dari batas Cauchy.

### Mengapa tidak absolut?

Untuk setiap bilangan bulat $k\ge1$, ambil selang

```math
J_k=[k\pi+\pi/6,\ k\pi+5\pi/6].
```

Di seluruh selang ini $|\sin x|\ge1/2$, dan $x\le(k+1)\pi$. Panjang selang $2\pi/3$, sehingga

```math
\int_{J_k}\frac{|\sin x|}{x}\,dx
\ge\frac{1}{3(k+1)}.
```

Jumlah kontribusi dari selang yang saling terpisah itu tak terbatas, sebab jumlah harmonik divergen: kumpulkan bilangan bulat $k+1$ pada blok dari $2^j$ hingga $2^{j+1}-1$, setiap blok mempunyai $2^j$ suku masing-masing paling sedikit $1/2^{j+1}$, sehingga sumbangan minimal $1/2$.

Dengan demikian integral absolut divergen; integral sinus dibagi x konvergen kondisional.

### Uji Dirichlet

Dirichlet adalah nama matematikawan Peter Gustav Lejeune Dirichlet. Dalam versi integral yang kita perlukan, kondisi pertama mengendalikan akumulasi osilasi, kondisi kedua memperkecil amplitudo.

Misalkan $f$ kontinu pada $[a,\infty)$, dan primitif terakumulasi

```math
F(x)=\int_a^x f(t)\,dt
```

terbatas: $|F(x)|\le M$. Misalkan $g\in C^1[a,\infty)$ nonnegatif, tak meningkat, dan $g(x)\to0$.

Untuk $a\le A\lt B$, gunakan parsial tentu:

```math
\int_A^B f(x)g(x)\,dx
=[F(x)g(x)]_A^B-\int_A^B F(x)g'(x)\,dx.
```

Karena $g'\le0$, berlaku

```math
\left|\int_A^B fg\right|
\le M(g(A)+g(B))+M\int_A^B(-g'(x))\,dx
=2Mg(A).
```

Limit $g(A)\to0$ memberi kriteria Cauchy, jadi $\int_a^\infty fg$ konvergen. Kita tidak menuntut $f(x)\to0$; yang terbatas adalah integral parsial $F$.

Sumber R4 hlm. 391–393 juga memakai teorema nilai rata-rata integral kedua dan analog Abel untuk bobot monoton yang lebih umum. Pembuktian di sini memakai versi terdiferensialkan yang cukup bagi contoh kita; tidak secara diam-diam menganggap semua bobot monoton mempunyai turunan kontinu.

### Keluarga sinus dan pangkat

Untuk $p\gt 0$, $\int_1^\infty \sin x/x^p$ konvergen menurut Dirichlet karena $x^{-p}$ menurun menuju nol dan integral parsial sinus terbatas.

Jika $p\gt 1$, perbandingan nilai absolut dengan $x^{-p}$ memberi konvergensi absolut. Jika $0\lt p\le1$, argumen selang $J_k$ sebelumnya memberi

```math
\int_{J_k}\frac{|\sin x|}{x^p}\,dx
\ge\frac{\pi}{3[(k+1)\pi]^p}.
```

Untuk $k\ge1$ dan $p\le1$, ini sekurang-kurangnya suatu konstanta positif kali $1/(k+1)$. Maka divergen absolut, sehingga konvergen kondisional.

Untuk $p=0$, $\int_1^R\sin x\,dx$ berosilasi. Untuk $p\lt 0$, pada setiap $J_{2k}$ (tempat sinus positif), integral minimal sebanding dengan $(2k\pi)^{-p}$ dan bahkan membesar. Potongan tersebut melanggar kriteria Cauchy. Jadi integral tidak konvergen bagi $p\le0$.

### Osilasi di dekat titik singular

Substitusi dapat mengubah masalah dekat nol menjadi masalah tak hingga. Contoh:

```math
\int_\varepsilon^1\frac{\sin(1/x)}{x}\,dx
=\int_1^{1/\varepsilon}\frac{\sin t}{t}\,dt,
\qquad t=\frac1x.
```

Karena integral ekor sinus dibagi t konvergen kondisional, integral awal pun konvergen kondisional. Berlawanan dengan fungsi $\sin(1/x)$ yang terbatas, fungsi $\sin(1/x)/x$ tidak terbatas di dekat nol dan memerlukan definisi tak wajar.

Contoh lain: $\int_1^\infty \sin(x^2)\,dx$. Substitusi $t=x^2$ menghasilkan $\frac12\int_1^\infty t^{-1/2}\sin t\,dt$, konvergen kondisional. Walaupun amplitudo integran asal tidak turun, osilasi makin rapat dan memberikan pembatalan. Ini sekaligus contoh bahwa fungsi yang terintegralkan secara kondisional tidak harus menuju nol.

### Integrasi parsial pada batas tak wajar

R4 soal 39 hlm. 394 menyajikan versi parsial tak wajar. Kita harus menyebut hipotesis secara eksplisit: jika $u,v$ cukup mulus pada semua selang terbatas, $\lim_{R\to\infty}u(R)v(R)$ berhingga, dan salah satu dari $\int_a^\infty u'v$ atau $\int_a^\infty uv'$ konvergen, maka yang lain konvergen dan identitas parsial berlaku dengan batas tersebut.

Buktinya langsung: tulis identitas tentu pada $[a,R]$. Dua dari tiga komponen di hubungan itu memiliki limit berhingga; akibatnya komponen ketiga juga mempunyai limit dan sama dengan selisih yang tepat.

Tanpa hipotesis ini tidak sah mengurangi dua kuantitas tak berhingga untuk menghasilkan angka berhingga. Pada contoh sinus dibagi x, hasil kali batas $-\cos R/R$ menuju nol dan integral sisa $\cos x/x^2$ konvergen absolut. Semua kondisi telah diperiksa.

### Diagnosis singkat

Jika menghadapi integral tak wajar, tanyakan: apakah ujung tak terbatas, apakah ada singularitas internal, apakah fungsi nonnegatif, apakah ada pembanding sederhana, atau apakah tanda berosilasi sehingga perlu Cauchy/Dirichlet? Pemilihan metode bergantung pada jawaban itu.

## Latihan bertahap

Jika integral divergen, tentukan apakah limit menuju $+\infty$, $-\infty$, atau tidak ada limit tunggal bila dapat ditentukan. Jangan menggunakan antiturunan pada titik tak terdefinisi.

### A. Ujung tak hingga (1–12)

1. Hitung $\int_0^\infty 4e^{-2x}dx$.
2. Hitung $\int_{-\infty}^1 e^{2x}dx$.
3. Hitung $\int_2^\infty x^{-3}dx$.
4. Tentukan $\int_1^\infty -dx/x$.
5. Tentukan konvergensi $\int_0^\infty\sin x\,dx$ dan jelaskan jenis divergensinya.
6. Hitung $\int_{-\infty}^\infty (1+x^2)^{-1}dx$ dengan dua limit.
7. Hitung $\int_{-\infty}^\infty e^{-2|x|}dx$.
8. Apakah $\int_{-\infty}^\infty x/(x^2+4)dx$ konvergen? Bandingkan dengan pemotongan simetris.
9. Buktikan bahwa perubahan titik pisah dari 0 ke 2 tidak mengubah jumlah integral dua sisi yang konvergen.
10. Andaikan $f\ge0$ tak meningkat di $[1,\infty)$ dan $\int_1^\infty f$ konvergen. Buktikan $f(x)\to0$.
11. Buat fungsi kontinu nonnegatif dengan luas ekor berhingga dan nilai $f(n)=2$ pada setiap bilangan asli.
12. Gunakan definisi Cauchy untuk membuktikan konvergensi $\int_1^\infty x^{-4}dx$, tanpa memasukkan nilai tak hingga ke antiturunan.

### B. Ujung singular dan uji pangkat (13–24)

13. Hitung $\int_0^9 x^{-1/2}dx$.
14. Hitung $\int_0^8 x^{-2/3}dx$.
15. Tentukan $\int_0^2 -x^{-5/4}dx$.
16. Hitung $\int_1^3 (3-x)^{-1/2}dx$.
17. Hitung $\int_{-2}^3 |x-1|^{-1/3}dx$ dengan pemisahan.
18. Tentukan konvergensi $\int_0^\infty x^{-1/4}dx$ pada kedua ujung.
19. Tentukan konvergensi $\int_0^\infty x^{-3/2}dx$ pada kedua ujung.
20. Hitung $\int_0^1\ln x\,dx$ dan jelaskan limit $x\ln x$ di nol.
21. Hitung $\int_0^1(-\ln x)^2dx$ melalui parsial tentu dan limit.
22. Tentukan konvergensi $\int_0^{2\pi}\sec^2x\,dx$; identifikasi semua titik singular.
23. Hitung $\int_{-2}^2 dx/x$ jika dimaknai nilai utama simetris; apakah integral tak wajar biasa ada?
24. Untuk $\sin(1/x)$ pada $0\lt x\le1$, apakah limit fungsi di nol ada? Apakah integral dekat nol konvergen? Buktikan.

### C. Perbandingan (25–38)

25. Buktikan konvergensi $\int_1^\infty dx/(x^3+2)$.
26. Buktikan divergensi $\int_1^\infty dx/\sqrt{x^2+9}$.
27. Tentukan konvergensi $\int_0^1 dx/[x^{1/3}(1+x)]$.
28. Tentukan konvergensi $\int_0^1 (1+x^2)/x\,dx$.
29. Gunakan perbandingan limit untuk $\int_1^\infty(3x^2+1)/(x^5+1)dx$.
30. Gunakan perbandingan limit bagi $\int_0^1 \sin x/x^{3/2}dx$.
31. Gunakan perbandingan limit bagi $\int_0^1 (1-\cos x)/x^3\,dx$.
32. Jika $f/g\to0$ dan integral $g$ divergen, berikan dua contoh $f$ nonnegatif: satu konvergen, satu divergen.
33. Jika $f/g\to\infty$ dan integral $g$ konvergen, berikan dua contoh $f$ nonnegatif: satu konvergen, satu divergen.
34. Tentukan konvergensi absolut $\int_1^\infty\sin(x^2)/(x^2+2)dx$.
35. Tentukan konvergensi $\int_0^\infty dx/[\sqrt x(1+x)]$ pada dua ujung.
36. Tentukan konvergensi $\int_2^\infty dx/[x(\ln x)^2]$ dan hitung nilai.
37. Tentukan konvergensi $\int_2^\infty dx/[x\ln x]$ melalui substitusi.
38. Buktikan konvergensi $\int_0^\pi\ln(\sin x)dx$ secara absolut, tanpa menghitung nilai.

### D. Osilasi (39–50)

39. Dengan parsial tentu, turunkan rumus ekor $\int_A^B\cos x/x\,dx$ untuk $1\le A\lt B$. Beri batas $2/A$.
40. Tentukan konvergensi $\int_1^\infty \cos x/\sqrt{x}\,dx$.
41. Tentukan konvergensi absolut $\int_1^\infty\cos x/x^3\,dx$.
42. Tentukan konvergensi $\int_1^\infty x\sin x\,dx$ dengan kriteria Cauchy.
43. Beri batas galat pemotongan $\int_1^\infty\sin x/x\,dx$ jika dipotong di $A=400$.
44. Buktikan $\int_1^\infty|\cos x|/x\,dx$ divergen dengan memilih selang yang memenuhi $|\cos x|\ge1/2$.
45. Tentukan konvergensi $\int_0^1\cos(1/x)/x\,dx$.
46. Tentukan konvergensi absolut $\int_0^1 \sin(1/x)/\sqrt{x}\,dx$.
47. Tentukan konvergensi $\int_1^\infty\cos(x^3)\,dx$.
48. Tentukan konvergensi $\int_1^\infty\sin x/\ln(1+x)\,dx$; buktikan juga apakah absolut.
49. Jika $|F|\le3$, $F'=f$, dan $g=1/x^2$ untuk $x\ge1$, beri batas ekor $|\int_A^B fg|$ menurut Dirichlet.
50. Beri contoh pemakaian parsial tak wajar yang sah dan satu situasi yang gagal karena batas hasil kali tidak ada.

## Solusi latihan

1. $[-2e^{-2x}]_0^R=2-2e^{-2R}\to2$.
2. $[e^{2x}/2]_L^1\to e^2/2$, karena $L\to-\infty$.
3. $[-1/(2x^2)]_2^R\to1/8$.
4. $-\ln R\to-\infty$. Divergen ke negatif tak hingga.
5. $1-\cos R$ berubah antara nol dan dua sepanjang barisan yang tak berbatas. Limit tidak ada; bukan divergensi ke tak hingga.
6. Antiturunan $\arctan x$, pilih titik pisah nol. Limit kiri $\pi/2$, kanan $\pi/2$, jumlah $\pi$.
7. $\int_{-\infty}^0e^{2x}dx=1/2$, $\int_0^\infty e^{-2x}dx=1/2$. Jumlah satu.
8. Primitif $\frac12\ln(x^2+4)$. Kiri menuju $-\infty$, kanan $+\infty$. Limit simetris nol karena ganjil, tetapi integral biasa divergen.
9. Bagian kiri baru = bagian kiri lama $+\int_0^2 f$; bagian kanan baru = bagian kanan lama $-\int_0^2 f$. Suku integral biasa saling hapus.
10. Karena $f$ nonnegatif dan tak meningkat, limit $l\ge0$ ada. Jika $l\gt 0$, $\int_1^R f\ge l(R-1)\to\infty$, kontradiksi. Jadi $l=0$.
11. Puncak segitiga tinggi dua di $n$, setengah lebar $2^{-n-3}$, nol di luar masing-masing segitiga. Segitiga terpisah, luas $2(2^{-n-3})$, jumlah geometriknya berhingga. Kontinu, tetapi nilai di $n$ selalu dua.
12. Untuk $B\gt A\ge1$, $|\int_A^B x^{-4}dx|=(A^{-3}-B^{-3})/3\le1/(3A^3)$. Ini menuju nol seragam terhadap $B\gt A$, memenuhi Cauchy.
13. $[2\sqrt x]_\varepsilon^9\to6$.
14. Primitif $3x^{1/3}$, sehingga hasil enam.
15. Primitif $4x^{-1/4}$. Nilai batas $4(2^{-1/4}-\varepsilon^{-1/4})\to-\infty$.
16. Substitusi $t=3-x$, integral dari nol sampai dua $t^{-1/2}$, hasil $2\sqrt2$.
17. Kiri singular $x=1$ memberi $\int_0^3 t^{-1/3}dt=(3/2)3^{2/3}$. Kanan memberi $(3/2)2^{2/3}$. Jumlah keduanya.
18. Pangkat $p=1/4\lt 1$: dekat nol konvergen; tak hingga divergen ke positif tak hingga.
19. Pangkat $p=3/2\gt 1$: dekat nol divergen; tak hingga konvergen.
20. Primitif $x\ln x-x$. Tulis $x=e^{-t}$, maka $x\ln x=-te^{-t}\to0$. Hasil $-1$.
21. Primitif $x[(\ln x)^2-2\ln x+2]$. Masing-masing $x(\ln x)^k$ dengan $k=0,1,2$ menuju nol pada $x\downarrow0$, dari dominasi eksponensial atas pangkat. Nilai atas dua, bawah nol, hasil dua.
22. Singular di $\pi/2,3\pi/2$. Pada $[0,\pi/2)$, $\int_0^R\sec^2x\,dx=\tan R\to+\infty$; sekurang-kurangnya satu bagian divergen dan semua bagian nonnegatif, sehingga integral tidak konvergen.
23. Pemotongan $[-2,-\varepsilon]$ dan $[\varepsilon,2]$ memberi jumlah nol. Namun bagian kiri menuju $-\infty$ dan kanan $+\infty$, jadi integral biasa tidak ada.
24. Ambil $x=1/(\pi/2+2k\pi)$ dan $x=1/(3\pi/2+2k\pi)$; nilai fungsi masing-masing $1,-1$, sehingga limit tidak ada. Tetapi $|\sin(1/x)|\le1$, maka integral dekat nol konvergen absolut.
25. Untuk $x\ge1$, $0\lt 1/(x^3+2)\le x^{-3}$. Uji pangkat.
26. $x^2+9\le10x^2$ untuk $x\ge1$. Jadi integran $\ge1/(\sqrt{10}x)$ dan divergen.
27. Faktor $1/(1+x)\le1$, sehingga integran $\le x^{-1/3}$, yang konvergen dekat nol.
28. Integran $\ge1/x$ pada $(0,1]$, jadi divergen.
29. Bandingkan $g=x^{-3}$. Rasio $(3x^5+x^3)/(x^5+1)\to3$. Konvergen.
30. Bandingkan $g=x^{-1/2}$. Rasio $\sin x/x\to1$, jadi konvergen.
31. Bandingkan $g=x^{-1}$. Rasio $(1-\cos x)/x^2\to1/2$; misalnya dari identitas $1-\cos x=2\sin^2(x/2)$. Divergen.
32. Pilih $g=1/x$ di $x\ge2$. Jika $f=x^{-2}$, rasio menuju nol dan integral konvergen. Jika $f=1/[x\ln x]$, rasio juga menuju nol tetapi substitusi log menunjukkan divergensi.
33. Pilih $g=x^{-3}$ di $x\ge1$. Untuk $f=x^{-2}$ rasio $x\to\infty$ dan integral konvergen. Untuk $f=x^{-1}$ rasio $x^2\to\infty$ dan integral divergen.
34. Nilai absolut integran paling banyak $1/x^2$ untuk $x\ge1$, sehingga konvergen absolut.
35. Dekat nol pembanding $x^{-1/2}$ memiliki rasio limit satu; di tak hingga pembanding $x^{-3/2}$ juga rasio satu. Kedua bagian konvergen.
36. $t=\ln x$. Integral $\int_{\ln2}^\infty dt/t^2=1/\ln2$, konvergen.
37. Substitusi sama memberi $\int_{\ln2}^\infty dt/t$, divergen.
38. Pada $0\lt x\lt \pi/2$ dekat nol, $\sin x/x\to1$ sehingga rasio terbatas antara dua konstanta positif. Maka $\ln(\sin x)=\ln x+\ln(\sin x/x)$, dan suku kedua terbatas dekat nol. Karena $|\ln x|=-\ln x$ di $(0,1)$ dan soal 20 membuktikan integrabilitasnya, nilai absolut log sinus integrabel dekat nol. Dekat $\pi$ pakai $\sin(\pi-x)=\sin x$. Bagian tengah kontinu.
39. Parsial memberi $[\sin x/x]_A^B+\int_A^B\sin x/x^2\,dx$. Nilai absolut $\le1/B+1/A+\int_A^B x^{-2}dx=2/A$.
40. Dirichlet dengan bobot $x^{-1/2}$ memberi konvergensi. Pada selang dekat kelipatan $\pi$ dengan $|\cos x|\ge1/2$, kontribusi absolut sedikitnya konstanta kali $(k+1)^{-1/2}$, yang lebih besar daripada kelipatan $1/(k+1)$. Maka kondisional.
41. Pembanding $x^{-3}$ konvergen, jadi absolut.
42. Pada $[2k\pi+\pi/6,2k\pi+5\pi/6]$, $\sin x\ge1/2$ dan $x\ge2k\pi$. Integral minimal $(2\pi/3)k\pi$, membesar. Ekor tidak memenuhi Cauchy.
43. $2/A=2/400=1/200=0.005$; batas, bukan nilai galat tepat.
44. Pada $[k\pi,k\pi+\pi/3]$, $|\cos x|\ge1/2$ dan $x\le(k+1)\pi$. Integral minimal $1/[6(k+1)]$, jumlah harmonik divergen.
45. Substitusi $t=1/x$ memberi $\int_1^\infty \cos t/t\,dt$. Konvergen oleh nomor 39, bukan absolut oleh nomor 44. Jadi kondisional.
46. Nilai absolut paling banyak $x^{-1/2}$ yang integrabel di nol. Konvergen absolut.
47. $t=x^3$, $dx=\tfrac13t^{-2/3}dt$. Dirichlet memberi konvergensi; pembuktian selang cosinus seperti nomor 40 menunjukkan tidak absolut karena $p=2/3$. Jadi kondisional.
48. Bobot $1/\ln(1+x)$ positif, turun ke nol; Dirichlet memberi konvergensi. Pada selang $J_k$, kontribusi absolut minimal $(\pi/3)/\ln(1+(k+1)\pi)$. Karena $\ln(1+z)\le z$ untuk $z\ge0$, jumlahnya dibatasi dari bawah kelipatan harmonik. Jadi kondisional.
49. Batas $2Mg(A)=6/A^2$.
50. Sah: parsial $\int_1^\infty xe^{-x}dx$, hasil kali $-xe^{-x}\to0$ dan sisa $\int e^{-x}$ konvergen. Gagal: parsial $\int_1^\infty\sin x\,dx$ dengan $u=1,v=-\cos x$; suku batas tidak memiliki limit. Identitas pada setiap selang terbatas tetap benar, tetapi tidak memberi nilai tak wajar berhingga.

## Evaluasi mandiri

1. Hitung $\int_{-\infty}^\infty 3/(1+4x^2)\,dx$ dengan limit independen.
2. Tentukan konvergensi semua ujung dari $\int_0^\infty dx/[x^p(1+x)]$ sebagai fungsi $p$ real.
3. Hitung $\int_{-1}^4|x+1/2|^{-1/2}dx$ dan sertakan dua limit.
4. Tentukan konvergensi $\int_0^1(e^x-1)/x^{5/2}dx$ dan $\int_0^1(e^x-1)/x^{4/3}dx$.
5. Buktikan uji perbandingan positif pada ujung singular dengan kelengkapan real.
6. Buktikan konvergensi absolut $\int_0^\infty\sin x/[x(1+x)]\,dx$ di kedua ujung.
7. Dengan integrasi parsial tentu, buktikan batas $\left|\int_A^B\sin x/x^p\,dx\right|\le2/A^p$ untuk $B\gt A\ge1$, $p\gt 0$. Klasifikasikan absolut/kondisional.
8. Tentukan konvergensi $\int_0^1 \sin(1/x)/x^{3/2}dx$ dan $\int_0^1 \sin(1/x)/x^2dx$ melalui substitusi.
9. Buktikan bahwa integral tak wajar $\int_1^\infty \sin x/x$ tidak konvergen absolut tanpa menggunakan nilai eksak integral sinus.
10. Gunakan parsial untuk menghitung $\int_0^\infty xe^{-2x}dx$, dan nyatakan mengapa setiap suku limit sah.

## Solusi evaluasi

1. Antiturunan $(3/2)\arctan(2x)$, pisah di nol. Bagian kiri limit $3\pi/4$, kanan $3\pi/4$. Jumlah $3\pi/2$.
2. Dekat nol rasio integran terhadap $x^{-p}$ menuju satu, sehingga konvergen bila $p\lt 1$. Di tak hingga rasio terhadap $x^{-(p+1)}$ menuju satu, sehingga syarat $p+1\gt 1$, yaitu $p\gt 0$. Integral dua ujung konvergen tepat bila $0\lt p\lt 1$.
3. Singular di $-1/2$. Substitusi $t=-x-1/2$ pada kiri dan $t=x+1/2$ pada kanan. Limit kiri $\lim_{\varepsilon\downarrow0}\int_\varepsilon^{1/2}t^{-1/2}dt=2\sqrt{1/2}=\sqrt2$. Limit kanan $\lim_{\delta\downarrow0}\int_\delta^{9/2}t^{-1/2}dt=3\sqrt2$. Jumlah $4\sqrt2$.
4. Karena $(e^x-1)/x\to1$, pembanding pertama $x^{-3/2}$ divergen dan kedua $x^{-1/3}$ konvergen. Kedua integran positif pada $(0,1]$.
5. Jika $0\le f\le g$ pada $(a,b]$, $F(\varepsilon)=\int_{a+\varepsilon}^b f$ meningkat ketika $\varepsilon$ turun. Jika integral $g$ berhingga, semua $F$ dibatasi dari atas oleh nilai tersebut. Supremumnya real berhingga dan limit saat $\varepsilon\downarrow0$ sama dengan supremum: untuk setiap selisih positif, ada nilai yang berada lebih dekat supremum, dan semua nilai dengan $\varepsilon$ lebih kecil tidak lebih jauh. Jadi $f$ konvergen. Arah divergensi mengikuti ketaksamaan yang sama.
6. Dekat nol, $|\sin x|/x\le1$, sehingga integran absolut $\le1/(1+x)\le1$. Di tak hingga $|\sin x|/[x(1+x)]\le x^{-2}$. Kedua ujung konvergen absolut.
7. Parsial: $[-x^{-p}\cos x]_A^B-p\int_A^B x^{-p-1}\cos x\,dx$. Taksir $A^{-p}+B^{-p}+p\int_A^B x^{-p-1}dx=2A^{-p}$. Ini memberi konvergensi untuk semua $p\gt 0$. Absolut bila $p\gt 1$ dari perbandingan; bila $p\le1$, selang $J_k$ memberi batas bawah deret harmonik.
8. $t=1/x$, $dx=-t^{-2}dt$. Kasus pertama menjadi $\int_1^\infty t^{-1/2}\sin t\,dt$, konvergen kondisional. Kasus kedua menjadi $\int_1^\infty\sin t\,dt$, tidak konvergen (osilasi).
9. Gunakan selang $[k\pi+\pi/6,k\pi+5\pi/6]$ yang panjang $2\pi/3$, dengan $|\sin x|\ge1/2$ dan $x\le(k+1)\pi$. Luas masing-masing paling sedikit $1/(3(k+1))$. Jumlah atas selang-selang terpisah tersebut membesar tanpa batas, sebab blok harmonik berkontribusi paling sedikit konstanta positif. Jadi integral absolut divergen, tanpa perlu nilai integral bertanda.
10. Pada $[0,R]$, $u=x,dv=e^{-2x}dx$, $v=-e^{-2x}/2$. Maka $\int_0^Rxe^{-2x}dx=[-xe^{-2x}/2]_0^R+\frac12\int_0^Re^{-2x}dx$. Batas produk menuju nol dari dominasi eksponensial terhadap pangkat; integral sisa menuju $1/2$. Hasil $1/4$.

## Ringkasan dan audit belajar

Integral tak wajar adalah limit integral biasa. Dua ujung tak berhingga dan dua sisi singular internal tidak boleh dibatalkan dengan pemotongan simetris. Konvergen berarti limit real berhingga; divergensi ke tak hingga dan osilasi dibedakan.

Uji pangkat memberikan pembanding dasar, dengan batas $p\gt 1$ pada tak hingga dan $p\lt 1$ dekat nol. Untuk integran nonnegatif, monotonicitas jumlah parsial dan kelengkapan real membenarkan uji perbandingan. Konvergensi absolut mengendalikan integral bertanda melalui ketaksamaan segitiga. Osilasi memungkinkan konvergensi kondisional, yang dibuktikan menggunakan Cauchy atau Dirichlet.

**Batas cakupan sumber:** R4 hlm. 393–398 juga berisi evaluasi integral log sinus, gamma, Wallis, Gaussian, nilai eksak integral sinus, serta identitas integral berbeda skala. Bagian ini membuktikan keterintegralan dan syarat limit yang akan diperlukan untuk metode khusus tersebut; evaluasi khusus tidak diklaim selesai. R4 Bab 23 hlm. 473–482 membahas perbandingan, integral test dan konvergensi absolut bagi **deret**; prinsip analitis terkait dikenalkan di sini pada integral, sedangkan semua uji deret diajarkan pada domain bab deret. Tidak ada penggabungan dua limit yang gagal hanya karena ekspresi aljabarnya tampak dapat disederhanakan.
