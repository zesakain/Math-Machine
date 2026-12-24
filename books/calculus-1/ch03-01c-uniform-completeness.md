# Bab 3.1 C — Kontinuitas seragam, interval kompak dan kelengkapan

Pada bagian A kita membuktikan kontinuitas di sebuah titik. Pada bagian B kita memakai kelengkapan bilangan real untuk memperoleh teorema yang berlaku pada seluruh interval. Sekarang kita akan mempertajam pertanyaan: apakah satu ukuran kedekatan masukan dapat menjamin kedekatan keluaran di semua titik sekaligus?

Bayangkan kita hendak memilih ketelitian sebuah pengukur. Kalibrasinya diberikan oleh fungsi $f$. Jika rentang alat semakin luas, mungkin satu batas kesalahan masukan tidak lagi cukup. Kita perlu mengetahui kapan batas itu bisa ditetapkan sekali untuk seluruh domain yang relevan.

## 3.1 C.1 — Kontinuitas titik dan kontinuitas seragam

### Apa yang dimaksud seragam?

Kata *uniform* berasal dari Latin *uniformis*, yang tersusun dari *unus* (satu) dan *forma* (bentuk). Dalam istilah kontinuitas seragam, satu aturan radius dituntut berlaku pada seluruh domain.

Ambil fungsi $f:D\to\mathbb R$.

Kontinuitas di setiap titik $a\in D$ berarti:

```math
\forall a\in D\ \forall\varepsilon>0\
\exists\delta>0\ \forall x\in D:\quad
\lvert x-a\rvert<\delta
\Longrightarrow
\lvert f(x)-f(a)\rvert<\varepsilon.
```

Delta boleh bergantung pada titik $a$, selain bergantung pada toleransi epsilon dan fungsi. Tidak ada kewajiban memilih delta yang sama di dua titik berbeda.

Kontinuitas seragam (*uniform continuity*) pada $D$ berarti:

```math
\forall\varepsilon>0\ \exists\delta>0\
\forall x,y\in D:\quad
\lvert x-y\rvert<\delta
\Longrightarrow
\lvert f(x)-f(y)\rvert<\varepsilon.
```

Delta hanya boleh bergantung pada epsilon, fungsi dan domain yang sedang diperiksa. Setelah dipilih, ia harus bekerja bagi setiap pasangan $x,y$ di domain.

| Kontinuitas pada setiap titik | Kontinuitas seragam |
| --- | --- |
| Titik diperkenalkan sebelum delta. | Semua pasangan diperiksa setelah delta dipilih. |
| Radius boleh berubah dari titik ke titik. | Satu radius melayani semua pasangan. |
| Sifat lokal pada setiap pusat. | Kendali kedekatan global pada domain tertentu. |

Jika $f$ seragam kontinu, tetapkan $y=a$ dalam definisi. Langsung diperoleh kontinuitas di setiap $a\in D$. Sebaliknya belum tentu benar. Kedua sifat harus selalu disebut bersama domainnya.

Jika $D$ hanya terdiri dari satu titik, setiap fungsi pada $D$ seragam kontinu karena selisih keluaran untuk setiap pasangan adalah nol. Bahkan fungsi pada himpunan kosong memenuhi definisi secara kosong; kita tidak memerlukan syarat akumulasi karena kontinuitas bukan limit berlubang.

### Contoh: fungsi yang sama pada dua domain

Ambil $f(x)=3x^2$.

Pada interval $D=[-4,5]$, untuk sembarang $x,y\in D$:

```math
\begin{aligned}
\lvert 3x^2-3y^2\rvert
&=3\lvert x-y\rvert\lvert x+y\rvert\\
&\le30\lvert x-y\rvert.
\end{aligned}
```

Jadi untuk setiap epsilon positif, $\delta=\varepsilon/30$ bekerja seragam. Pemilihan ini tidak memakai letak $x$ atau $y$.

Pada seluruh garis real, fungsi itu tetap kontinu di setiap titik. Namun ia tidak seragam kontinu. Untuk membuktikannya, kita perlu menulis negasi yang tepat.

### Negasi kontinuitas seragam

Fungsi gagal kontinu seragam pada $D$ jika dan hanya jika

```math
\exists\varepsilon_0>0\ \forall\delta>0\
\exists x,y\in D:\quad
\lvert x-y\rvert<\delta
\quad\text{dan}\quad
\lvert f(x)-f(y)\rvert\ge\varepsilon_0.
```

Pemilihan pasangan tersebut boleh berubah menurut delta, tetapi toleransi penyangkal epsilon tidak boleh ikut berubah.

Untuk $f(x)=3x^2$ pada $\mathbb R$, ambil $\varepsilon_0=1$. Setelah sembarang delta diberikan, tetapkan $h=\delta/2$ dan $x=1/(3h)$, lalu $y=x+h$. Selisih masukan $h<\delta$.

```math
f(y)-f(x)=6xh+3h^2=2+3h^2>1.
```

Setiap pilihan delta gagal. Jelas perbedaannya dengan kontinuitas titik: pada bukti kontinuitas titik, pusat tidak boleh berpindah setelah delta dipilih.

### Cara penyangkalan dengan barisan

Berikut kriteria yang setara dan praktis. Fungsi $f$ tidak seragam kontinu pada $D$ tepat ketika terdapat dua barisan $x_n,y_n\in D$ dan $\varepsilon_0>0$ dengan

```math
\lvert x_n-y_n\rvert\longrightarrow0,\qquad
\lvert f(x_n)-f(y_n)\rvert\ge\varepsilon_0
\quad\text{untuk semua }n.
```

Jika pasangan barisan demikian ada, untuk setiap delta terdapat suku dengan jarak masukan kurang dari delta. Jadi negasi definisi terpenuhi.

Sebaliknya, jika negasi definisi berlaku, untuk setiap $n\ge1$ gunakan $\delta=1/n$ dan pilih pasangan yang dijamin oleh negasi tersebut. Jarak masukan kurang dari $1/n$ menuju nol; galat keluaran tetap minimal epsilon penyangkal. Argumen ini memakai prinsip Archimedes dan pemilihan pasangan secara berurutan.

Kriteria ini bukan definisi baru yang berdiri sendiri; ia adalah konsekuensi logis definisi epsilon–delta.

### Contoh radius seragam yang bukan kelipatan epsilon

Untuk $f(x)=\sqrt{x}$ pada $[0,\infty)$, jika $x\ge y\ge0$, maka

```math
(\sqrt{x}-\sqrt{y})^2=x+y-2\sqrt{xy}
\le x-y,
```

karena $y\le\sqrt{xy}$. Pertukarkan $x,y$ bila perlu. Jadi

```math
\lvert\sqrt{x}-\sqrt{y}\rvert\le\sqrt{\lvert x-y\rvert}.
```

Ambil $\delta=\varepsilon^2$. Meskipun domain tak terbatas, satu radius berlaku untuk semua pasangan.

Untuk $f(x)=\sqrt[3]{x}$ pada $[0,\infty)$, tulis $u=\sqrt[3]{x}$ dan $v=\sqrt[3]{y}$. Jika $u\ge v\ge0$,

```math
x-y=(u-v)^3+3uv(u-v)\ge(u-v)^3.
```

Maka $\lvert\sqrt[3]{x}-\sqrt[3]{y}\rvert\le\lvert x-y\rvert^{1/3}$ dan $\delta=\varepsilon^3$ bekerja.

Dengan cara yang sama, untuk $k\ge1$ bilangan bulat, fungsi akar ke-$k$ pada $[0,\infty)$ mempunyai batas galat $\lvert x-y\rvert^{1/k}$: jika $u\ge v\ge0$, ekspansi binomial $u^k=((u-v)+v)^k$ memberi $u^k-v^k\ge(u-v)^k$.

Bandingkan fungsi $x^k$ dengan $k\ge2$ pada $[0,\infty)$. Pasangan $x_n=n$ dan $y_n=n+1/n^{k-1}$ berselisih menuju nol, tetapi

```math
y_n^k-x_n^k\ge k n^{k-1}\frac{1}{n^{k-1}}=k
```

dari ekspansi binomial. Jadi fungsi pangkat tersebut tidak seragam kontinu pada domain itu.

### Tiga jenis kegagalan

**Penyebut dekat nol.** Fungsi $1/x$ kontinu pada $(0,2]$. Ambil $x_n=1/n$ dan $y_n=1/(n+1)$, $n\ge1$. Jarak keduanya $1/(n(n+1))\to0$, sedangkan galat keluaran selalu 1. Maka tidak seragam kontinu.

**Osilasi dekat ujung yang hilang.** Fungsi $g(x)=\cos(3/x)$ kontinu dan terbatas pada $(0,2]$. Pilih $x_n=3/(2\pi n)$ dan $y_n=3/((2n+1)\pi)$, $n\ge1$. Kedua barisan menuju nol, sehingga selisihnya menuju nol; tetapi $g(x_n)=1$ dan $g(y_n)=-1$. Keterbatasan fungsi tidak cukup.

**Osilasi makin rapat menuju tak hingga.** Fungsi $h(x)=\sin(2x^2)$ kontinu dan terbatas pada $[0,\infty)$. Pilih

```math
x_n=\sqrt{\frac{\pi}{4}+n\pi},\qquad
y_n=\sqrt{\frac{3\pi}{4}+n\pi}.
```

Nilai fungsi masing-masing $1$ dan $-1$. Dengan pasangan sekawan,

```math
y_n-x_n=\frac{\pi/2}{y_n+x_n}\longrightarrow0.
```

Jadi fungsi tersebut juga tidak seragam kontinu. Bukan hanya fungsi yang nilainya meledak yang dapat gagal; fungsi terbatas pun dapat berubah makin cepat.

Sebaliknya, $f(x)=5x-1$ tidak terbatas pada $\mathbb R$ tetapi seragam kontinu karena $\lvert f(x)-f(y)\rvert=5\lvert x-y\rvert$.

### Batas Lipschitz dan Hölder

Nama Lipschitz berasal dari matematikawan Rudolf Lipschitz; nama Hölder dari Otto Hölder. Sebuah fungsi disebut Lipschitz jika ada konstanta $C\ge0$ dengan

```math
\lvert f(x)-f(y)\rvert\le C\lvert x-y\rvert
\quad(x,y\in D).
```

Ia disebut memenuhi syarat Hölder orde $\alpha>0$ jika batas kanan diganti $C\lvert x-y\rvert^\alpha$. Untuk pembahasan berikut, cukup $0<\alpha\le1$.

Kedua syarat menjamin kontinuitas seragam. Pilih $\delta=(\varepsilon/C)^{1/\alpha}$ ketika $C>0$, atau radius positif sembarang ketika $C=0$. Lipschitz adalah kasus $\alpha=1$.

Tetapi $\sqrt{x}$ tidak Lipschitz pada $[0,1]$. Jika konstanta $C$ bekerja, pasangan $0,x$ menuntut $\sqrt{x}\le Cx$ untuk semua $x>0$ kecil. Artinya $1/\sqrt{x}\le C$, mustahil. Fungsi ini tetap seragam kontinu melalui syarat Hölder.

Kelak Lipschitz memberi kendali kesalahan linear, termasuk perkiraan galat. Untuk saat ini, kita membedakan teorema matematis dari pengukuran alat: jaminan tersebut berlaku bila model fungsi dan domain yang diasumsikan memang benar.

**Rujukan:** R4, Bab 8 Lampiran, hlm. 144–146 dan soal 1. Contoh Lipschitz/Hölder digunakan untuk pengayaan definisi.

## 3.1 C.2 — Aturan dan penyatuan interval

### Pembatasan domain

Jika $f$ seragam kontinu pada $D$ dan $E\subseteq D$, maka pembatasannya pada $E$ seragam kontinu. Radius semula berlaku untuk subset pasangan yang lebih kecil.

Arah sebaliknya tidak berlaku: fungsi $x^2$ seragam kontinu pada setiap interval terbatas, tetapi tidak pada seluruh garis real. Serangkaian jaminan lokal yang berbeda tidak otomatis menghasilkan satu jaminan global.

### Jumlah, selisih dan kelipatan

Misalkan $f,g$ seragam kontinu pada $D$. Untuk setiap toleransi $\varepsilon$, pilih radius masing-masing untuk tuntutan galat $\varepsilon/2$. Ambil minimum kedua radius.

```math
\begin{aligned}
\lvert(f+g)(x)-(f+g)(y)\rvert
&\le \lvert f(x)-f(y)\rvert+\lvert g(x)-g(y)\rvert\\
&<\varepsilon.
\end{aligned}
```

Selisih menggunakan argumen sama, dan kelipatan konstanta $c\ne0$ menggunakan tuntutan $\varepsilon/\lvert c\rvert$. Jika $c=0$, fungsi hasil konstan.

Maksimum dan minimum dua fungsi seragam kontinu juga seragam kontinu, karena dapat dibentuk dari jumlah, pengurangan, kelipatan, dan nilai mutlak. Nilai mutlak mempertahankan kontinuitas seragam oleh ketaksamaan:

```math
\bigl\lvert\,\lvert f(x)\rvert-\lvert f(y)\rvert\,\bigr\rvert
\le \lvert f(x)-f(y)\rvert.
```

### Hasil kali dan batas fungsi

Misalkan $\lvert f(x)\rvert\le A$ dan $\lvert g(x)\rvert\le B$ pada seluruh $D$, dengan $A,B\ge0$. Tulis

```math
\begin{aligned}
f(x)g(x)-f(y)g(y)
&=f(x)(g(x)-g(y))\\
&\quad+g(y)(f(x)-f(y)).
\end{aligned}
```

Dari kontinuitas seragam, pilih radius minimum sehingga

```math
\lvert g(x)-g(y)\rvert<\frac{\varepsilon}{2(A+1)},
\qquad
\lvert f(x)-f(y)\rvert<\frac{\varepsilon}{2(B+1)}.
```

Maka galat produk kurang dari epsilon. Jadi produk dua fungsi seragam kontinu yang keduanya terbatas adalah seragam kontinu.

Batas tersebut tidak boleh diabaikan: $f(x)=g(x)=x$ pada $\mathbb R$ adalah Lipschitz, tetapi produknya $x^2$ gagal seragam kontinu. Bahkan jika hanya satu faktor yang tidak terbatas, kegagalan mungkin terjadi: $f(x)=x$, $g(x)=\cos x$ pada $\mathbb R$.

Untuk melihat contoh terakhir, ambil $x_n=2\pi n+\pi/2$ dan $y_n=x_n+1/n$. Maka $f(x_n)g(x_n)=0$ dan $f(y_n)g(y_n)=-(x_n+1/n)\sin(1/n)$. Galatnya menuju $2\pi$ karena $\sin t/t\to1$. Jarak masukan $1/n\to0$. Fungsi cosinus terbatas dan Lipschitz, namun produk tersebut tidak seragam kontinu.

### Kebalikan dan komposisi

Jika $g$ seragam kontinu dan $\lvert g(x)\rvert\ge m>0$ pada $D$, maka $1/g$ seragam kontinu sebab

```math
\left\lvert\frac1{g(x)}-\frac1{g(y)}\right\rvert
=\frac{\lvert g(x)-g(y)\rvert}{\lvert g(x)g(y)\rvert}
\le \frac{\lvert g(x)-g(y)\rvert}{m^2}.
```

Gunakan tuntutan galat $g$ sebesar $\varepsilon m^2$. Bila $g(x)\ne0$ tetapi tidak ada batas bawah positif seragam, kesimpulan bisa gagal: $g(x)=x$ pada $(0,1]$.

Jika $f,g$ seragam kontinu dan terbatas pada $D$, serta $\lvert g\rvert\ge m>0$, maka $f/g$ seragam kontinu melalui aturan hasil kali untuk $f$ dan $1/g$, keduanya terbatas. Syarat-syarat ini cukup, bukan syarat yang harus selalu berlaku.

Komposisi: jika $f:D\to E$ dan $g:E\to\mathbb R$ keduanya seragam kontinu, maka $g\circ f$ juga seragam kontinu.

1. Untuk epsilon yang diinginkan pada keluaran akhir, pilih radius $\rho>0$ dari kontinuitas seragam $g$.
2. Gunakan $\rho$ sebagai toleransi keluaran pada $f$, lalu cari radius $\delta>0$ dari kontinuitas seragam $f$.
3. Setiap $x,y\in D$ dengan jarak kurang dari delta memiliki $f(x),f(y)\in E$ dengan jarak kurang dari $\rho$.
4. Maka $\lvert g(f(x))-g(f(y))\rvert<\varepsilon$.

Domain komposisi merupakan bagian hipotesis. Sebuah formula tidak otomatis membuat komposisi terdefinisi.

### Menyatukan dua interval yang bersebelahan

Misalkan $a<c<b$. Fungsi $f$ seragam kontinu pada $[a,c]$ dan pada $[c,b]$, dengan nilai yang sama pada titik bersama $c$ karena kita sedang membahas satu fungsi.

Untuk suatu epsilon, gunakan radius $\delta_1,\delta_2$ masing-masing yang menjamin galat kurang dari $\varepsilon/2$. Tetapkan $\delta=\min(\delta_1,\delta_2)$.

Jika $x,y$ berada pada sisi yang sama, gunakan satu radius langsung. Jika $x<c<y$ dan $y-x<\delta$, maka $c-x<\delta$ dan $y-c<\delta$. Ketaksamaan segitiga memberi

```math
\lvert f(x)-f(y)\rvert
\le\lvert f(x)-f(c)\rvert+\lvert f(c)-f(y)\rvert
<\varepsilon.
```

Kasus $y<c<x$ hanya menukar nama pasangan. Karena itu $f$ seragam kontinu pada $[a,b]$.

Kita juga memerlukan versi untuk toleransi yang sudah tetap: anggap terdapat radius pada masing-masing interval yang menjamin galat kurang dari $\varepsilon$ (belum tentu $\varepsilon/2$). Bila $f$ kontinu pada titik sambung $c$, kita dapat memilih radius ketiga dari kontinuitas titik untuk galat kurang dari $\varepsilon/2$ terhadap $f(c)$. Minimum tiga radius bekerja di seluruh interval. Ini akan digunakan pada bukti kelengkapan berikutnya.

Perhatikan, jika kedua interval tidak memuat nilai sambung yang sama, kita tidak boleh langsung menggunakan argumen ini. Fungsi bertangga dengan nilai 0 untuk $x<0$ dan 1 untuk $x\ge0$ mempunyai pembatasan konstan pada masing-masing domain tersebut, tetapi tidak seragam kontinu pada gabungannya.

### Contoh dua bagian dengan batas terukur

Fungsi

```math
f(x)=
\begin{cases}
2x+3,&x\le1,\\
x^2+4,&x>1
\end{cases}
\qquad (0\le x\le3)
```

memiliki nilai sambung 5. Pada $[0,1]$ galat dibatasi $2\lvert x-y\rvert$. Pada $[1,3]$ galat dibatasi $6\lvert x-y\rvert$, termasuk nilai $f(1)=5$.

Jika masukan berbeda sisi, jembatani melalui 1. Galat paling besar $2(1-x)+6(y-1)\le6(y-x)$. Maka fungsi bahkan Lipschitz dengan konstanta 6 pada gabungan.

Argumen penyatuan berlaku bagi sejumlah **hingga** interval bersebelahan dengan nilai sambung konsisten, melalui induksi. Jangan menyimpulkan hal yang sama untuk gabungan tak hingga; radius dapat menyusut menuju nol (misalnya $x^2$ pada $[0,n]$ untuk setiap $n$).

**Rujukan:** R4, Bab 8 Lampiran, hlm. 145–146 dan soal 2; R7, VI §4, hlm. 310–312 (definisi kontinuitas titik yang dibandingkan dengan kendali seragam).

## 3.1 C.3 — Teorema Heine–Cantor dan peran kelengkapan

### Pernyataan teorema

*Compact* berakar dari Latin *compactus*, terhimpun rapat. Dalam analisis real satu dimensi, himpunan kompak adalah himpunan yang setiap penutup terbukanya memiliki subpenutup hingga. Interval tertutup dan terbatas $[a,b]$ merupakan contoh fundamental. Bukti berikut tidak mengandaikan teori ruang metrik lengkap; kita bekerja langsung dengan sifat supremum.

**Teorema Heine–Cantor (kasus interval):** setiap fungsi kontinu pada interval tertutup dan terbatas $[a,b]$ seragam kontinu pada interval tersebut. Nama teorema menghormati Eduard Heine dan Georg Cantor.

Jika $a=b$, hanya ada satu titik dan kesimpulan langsung. Selanjutnya anggap $a<b$.

### Bukti dengan supremum (arah lokal menjadi global)

Untuk satu $\varepsilon>0$ yang telah ditetapkan, sebut sebuah subinterval sebagai interval terkendali jika suatu radius positif menjamin galat keluaran kurang dari epsilon bagi semua pasangan titik di subinterval itu.

Definisikan himpunan titik akhir yang sudah tercakup:

```math
S=\{s\in[a,b]: f\text{ terkendali pada }[a,s]\}.
```

Karena $[a,a]$ hanya satu titik, $a\in S$. Karena $S\subseteq[a,b]$, ia terbatas atas oleh $b$. Dari **sifat batas atas terkecil** bilangan real, terdapat $\sigma=\sup S$ dengan $a\le\sigma\le b$.

Tujuan kita bukan hanya menunjukkan supremum bernilai $b$, tetapi juga membuktikan titik $b$ benar-benar termasuk $S$.

Kontinuitas $f$ di $\sigma$ memberi radius $r>0$ sehingga

```math
\lvert f(t)-f(\sigma)\rvert<\frac{\varepsilon}{2}
\quad(t\in[a,b],\ \lvert t-\sigma\rvert<r).
```

Ambil $u=\max(a,\sigma-r/2)$ dan $v=\min(b,\sigma+r/2)$. Setiap dua titik di $[u,v]$ masing-masing berjarak kurang dari $r$ dari $\sigma$, sehingga galat antarkeduanya kurang dari $\varepsilon$ oleh ketaksamaan segitiga.

Jika $\sigma>a$, maka $u<\sigma$. Definisi supremum menjamin suatu $s\in S$ dengan $u<s\le\sigma$; jika tidak, $u$ menjadi batas atas yang lebih kecil daripada $\sigma$. Dalam kasus $\sigma=a$, pilih $s=a$.

Interval $[a,s]$ terkendali menurut definisi $S$. Interval $[s,v]\subseteq[u,v]$ juga terkendali. Gunakan lemma penyatuan dengan toleransi tetap dari bagian sebelumnya (atau langsung gunakan kontinuitas titik sambung $s$). Hasilnya $[a,v]$ terkendali; jadi $v\in S$.

Jika $\sigma<b$, maka $v>\sigma$, bertentangan dengan $\sigma$ sebagai batas atas $S$. Jadi $\sigma=b$. Dalam keadaan ini $v=b$; argumen yang sama telah menunjukkan $b\in S$, bukan sekadar supremum.

Artinya untuk epsilon tadi ada satu radius yang bekerja pada seluruh interval. Karena epsilon dipilih sembarang, $f$ seragam kontinu.

### Bukti kedua dengan interval bersarang

Anda sudah mengetahui teorema interval bersarang dari bagian B. Gunakan hasil ini sebagai cara alternatif memperoleh kesimpulan yang sama.

Andaikan $f$ tidak seragam kontinu pada $[a,b]$. Ada epsilon penyangkal yang tetap. Untuk setiap interval $I$, sebut $I$ buruk bila untuk setiap radius positif terdapat pasangan titik di $I$ yang berjarak kurang dari radius tetapi galat keluaran sedikitnya epsilon penyangkal.

Interval awal buruk. Bagilah menjadi dua bagian tertutup di titik tengah. Jika kedua bagian bukan buruk, tiap bagian mempunyai radius yang mengendalikan galat untuk epsilon penyangkal. Karena $f$ kontinu di titik tengah, lemma penyatuan toleransi tetap menghasilkan radius untuk interval awal. Ini kontradiksi. Jadi sedikitnya satu bagian buruk.

Ulangi pembagian pada bagian buruk yang dipilih. Terbentuk interval tertutup bersarang $I_n$ dengan panjang $(b-a)/2^n$.

Teorema interval bersarang memastikan ada sebuah $c$ yang termasuk semua $I_n$. Karena panjang interval menuju nol, setiap titik di $I_n$ cukup dekat dengan $c$ untuk $n$ besar. Kontinuitas $f$ di $c$ dengan toleransi $\varepsilon_0/2$ memberi

```math
\lvert f(x)-f(y)\rvert
\le\lvert f(x)-f(c)\rvert+\lvert f(c)-f(y)\rvert
<\varepsilon_0
\quad(x,y\in I_n)
```

untuk $n$ yang cukup besar. Jadi interval itu bukan buruk, kontradiksi.

Bukti ini juga memperlihatkan bahwa interval bersarang memerlukan kelengkapan bilangan real. Panjang yang menuju nol tanpa titik persekutuan tidak memberikan titik $c$ yang diperlukan.

### Kompak dalam bahasa barisan

Courant–Robbins memakai karakterisasi berurutan (*sequential compactness*) pada hlm. 315–316: setiap barisan di himpunan memiliki suatu subbarisan yang konvergen ke titik yang juga berada dalam himpunan. Untuk himpunan bagian garis real, karakterisasi ini setara dengan pengertian kompak melalui penutup terbuka. Kita buktikan kasus interval, tanpa memerlukan teori ruang topologis umum.

Ambil sembarang barisan $x_n\in[a,b]$. Untuk $a=b$, barisan konstan; anggap $a<b$. Bagi $[a,b]$ menjadi dua interval tertutup. Setidaknya satu bagian memuat tak hingga banyak **indeks** $n$ dengan $x_n$ berada di dalamnya. Nilai yang sama boleh muncul berulang kali.

Pilih bagian tersebut, lalu bagi dua lagi. Ulangi. Diperoleh interval bersarang $I_k$ yang setiap anggotanya memuat tak hingga banyak indeks dan panjangnya $(b-a)/2^k$. Dari teorema interval bersarang, ada $c\in\bigcap_{k=1}^{\infty}I_k$.

Pilih $n_1<n_2<\cdots$ dengan $x_{n_k}\in I_k$. Pada setiap tahap pemilihan indeks yang lebih besar mungkin karena terdapat tak hingga banyak indeks di $I_k$.

Maka

```math
\lvert x_{n_k}-c\rvert\le\frac{b-a}{2^k}\longrightarrow0.
```

Jadi subbarisan tersebut konvergen ke $c\in[a,b]$. Inilah teorema Bolzano–Weierstrass untuk barisan dalam interval kompak. Barisan awal tidak harus konvergen; misalnya $1,0,1,0,\ldots$ memiliki dua subbarisan konstan yang berbeda.

Selanjutnya, kita dapat membuktikan kembali Heine–Cantor dengan kriteria barisan. Jika fungsi kontinu pada interval itu tidak seragam kontinu, terdapat dua barisan $x_n,y_n$ dengan jarak menuju nol dan galat keluaran minimal epsilon tetap. Ekstrak $x_{n_k}\to c\in[a,b]$. Karena $\lvert y_{n_k}-c\rvert\le\lvert y_{n_k}-x_{n_k}\rvert+\lvert x_{n_k}-c\rvert$, barisan pasangan $y_{n_k}$ juga menuju $c$.

Kontinuitas $f$ di $c$ berarti $f(x_{n_k})\to f(c)$ dan $f(y_{n_k})\to f(c)$. Galat antara keduanya menuju nol, kontradiksi.

### Kompak dalam bahasa penutup

Suatu keluarga himpunan terbuka $\mathcal U$ disebut penutup interval jika setiap titik interval berada di setidaknya satu anggota keluarga itu. Subpenutup hingga berarti sejumlah anggota yang terbatas jumlahnya sudah cukup menutupi interval.

Mengapa interval $[a,b]$ punya sifat ini? Andaikan terdapat penutup terbuka yang tidak memiliki subpenutup hingga. Bagi interval menjadi dua bagian tertutup. Jika keduanya dapat ditutupi oleh sejumlah hingga anggota, gabungkan keluarga-keluarga hingga itu untuk memperoleh subpenutup hingga seluruh interval. Jadi satu bagian masih tidak memiliki subpenutup hingga.

Ulangi sehingga terbentuk interval bersarang dengan panjang menuju nol dan tidak ada subpenutup hingga pada setiap tahap. Ada $c$ yang termasuk semuanya. Karena penutup meliputi $c$, terdapat anggota terbuka $U$ yang memuat $c$ serta suatu lingkungan terbuka di sekitarnya. Untuk tahap cukup besar interval bersarang seluruhnya berada di lingkungan ini, sehingga satu anggota $U$ sudah menutupnya. Kontradiksi.

Ini membuktikan kekompakan interval menurut definisi penutup. Syarat terbuka penting untuk memperoleh lingkungan sekitar $c$, dan kelengkapan penting untuk memperoleh $c$.

### Sedikit generalisasi yang dibatasi

Pada ruang metrik $(X,d)$, jarak $d$ menggantikan nilai mutlak selisih. Metrik berasal dari Yunani *metron*, ukuran. Jarak metrik tidak negatif, simetris, nol hanya pada pasangan objek identik, dan memenuhi ketaksamaan segitiga.

Contoh sumber R7 adalah segitiga berlabel dalam bidang. Untuk dua segitiga dengan titik $A,B,C$ dan $A',B',C'$, tentukan jarak sebagai jumlah panjang $AA'+BB'+CC'$. Identitas label harus ditetapkan; jika label diabaikan, rumus itu tidak lagi langsung menentukan jarak satu nilai antara objek yang sama. Himpunan semua tripel titik berlabel dalam sebuah cakram tertutup adalah kompak secara berurutan (ekstrak bertahap subbarisan koordinat); jika hanya menerima segitiga **tidak degenerat**, sifat itu mungkin gagal karena luas dapat menyusut ke nol.

Dalam ruang metrik, kontinuitas di titik $p$ setara dengan syarat berurutan: bila $z_n\to p$ maka $f(z_n)\to f(p)$. Arah dari definisi epsilon–delta langsung. Untuk arah balik, jika kontinuitas gagal, pilih epsilon tetap dan untuk setiap $n$ sebuah titik dalam jarak $1/n$ yang keluarannya melanggar toleransi. Barisan ini menuju $p$ tetapi keluarannya tidak menuju $f(p)$.

Bila sebuah ruang metrik tak kosong kompak secara berurutan, fungsi real yang kontinu padanya terbatas dan mencapai ekstrem. Jika tidak terbatas atas, pilih titik $x_n$ dengan nilai $f(x_n)>n$. Subbarisan menuju suatu titik domain akan memiliki nilai yang konvergen ke bilangan hingga, mustahil. Untuk supremum hingga $M$, pilih titik dengan $M-1/n<f(x_n)\le M$ lalu ekstrak subbarisan konvergen; kontinuitas memberi nilai $M$ di limit. Gunakan $-f$ untuk minimum.

Bukti seragam kontinu melalui barisan juga berlaku pada ruang metrik kompak secara berurutan. Teori ruang metrik dan kesetaraan kekompakan umum disimpan untuk pembelajaran analisis lanjut; kasus nyata di atas cukup untuk Kalkulus I.

### Mengapa tidak cukup tertutup saja atau terbatas saja?

- Kontinuitas $x^2$ pada $[0,\infty)$ tidak menjamin kontinuitas seragam; interval tertutup namun tidak terbatas.
- Kontinuitas $1/(2-x)$ pada $[0,2)$ tidak menjamin kontinuitas seragam; interval terbatas tetapi tidak tertutup.
- Kontinuitas $\sqrt{x}$ pada $[0,\infty)$ tetap seragam. Maka kompak bukan syarat perlu untuk sebuah fungsi tertentu.
- Suatu interval kompak tidak menjamin semua fungsi padanya seragam kontinu; masih perlu kontinuitas.

Kompak menjamin teorema untuk **setiap fungsi kontinu** yang sesuai, bukan menetapkan domain wajib bagi semua fungsi yang seragam kontinu.

### Keterbatasan sebagai konsekuensi

Gunakan kontinuitas seragam pada $[a,b]$ dengan toleransi 1. Ada radius delta positif yang bekerja bagi semua pasangan. Pilih bilangan bulat $N$ cukup besar sehingga $(b-a)/N<\delta$. Bagi interval menjadi $N$ bagian sama panjang.

Titik sembarang $x\in[a,b]$ bisa dihubungkan ke $a$ oleh paling banyak $N$ langkah, masing-masing kurang dari delta: titik-titik kisi di sebelah kiri $x$, lalu langkah terakhir menuju $x$.

Setiap langkah menyebabkan galat keluaran kurang dari 1. Dengan ketaksamaan segitiga berulang, $\lvert f(x)-f(a)\rvert\le N$. Jadi $\lvert f(x)\rvert\le\lvert f(a)\rvert+N$ untuk semua $x$.

Argumen ini adalah bukti keterbatasan global tanpa langsung mencari maksimum. Bentuknya penting kelak dalam aproksimasi fungsi dan integral: satu radius memungkinkan pembagian interval hingga yang mengendalikan perubahan fungsi.

### Aksioma dan konsekuensi: jangan tertukar

Kelengkapan bilangan real di sini merujuk pada sifat supremum: setiap himpunan real tak kosong yang terbatas atas mempunyai batas atas terkecil yang real. Istilah *supremum* berasal dari Latin *supremus*, paling atas. Tidak semua himpunan bilangan terurut memiliki sifat ini. Pada Precalculus kita telah melihat ketidaklengkapan $\mathbb Q$ menggunakan batas akar kuadrat.

Dalam bukti di atas, peran aksioma bukan kosmetik. Ia menjamin adanya $\sigma$ sebagai calon batas wilayah kendali. Kontinuitas lokal saja tidak menjamin bahwa suatu wilayah tanpa celah dapat dijalarkan hingga ujung; sifat supremum menutup celah logis tersebut.

Dari sifat supremum juga diperoleh teorema lain pada bagian B: interval bersarang, keterbatasan fungsi kontinu pada interval tertutup-terbatas, nilai ekstrem yang dicapai, serta nilai antara. Kita tidak sedang menggunakan keberhasilan numerik sebagai bukti keberadaan titik.

**Rujukan:** R4, Bab 8 hlm. 133–139, soal 14–16 hlm. 142, Lampiran hlm. 144–146 khususnya Teorema 1 dan soal 3–4; R7, VI §5 hlm. 312–316, khususnya hlm. 315–316 untuk kekompakan berurutan dan generalisasi ruang metrik. §§4 dan 6 hlm. 310–312, 317–321 dibaca sebagai konteks bagian A/B. Bukti pertama menutup secara eksplisit kasus supremum di ujung dan bukti kedua mengikuti strategi pembelahan sumber.

## 3.1 C.4 — Kelengkapan dan Lemma Matahari Terbit

Bagian ini merupakan pengayaan aplikasi teorema global. Kita akan membuktikan sebuah hasil menarik yang menghubungkan kontinuitas, maksimum global pada interval, dan struktur himpunan terbuka.

### Titik bayangan

Untuk fungsi kontinu $f:\mathbb R\to\mathbb R$, sebut $x$ **titik bayangan** (*shadow point*) jika ada $y>x$ dengan $f(y)>f(x)$.

Istilah itu berasal dari analogi grafik sebagai profil ketinggian yang menerima cahaya dari arah kanan. Namun definisi matematis hanya memakai dua pertidaksamaan tersebut. Bukan asumsi tentang sinar fisik.

Jika $x$ tidak merupakan titik bayangan, maka

```math
\forall y>x,\quad f(y)\le f(x).
```

Jadi suatu titik bukan bayangan memiliki tinggi yang tidak akan dilampaui oleh titik mana pun di kanannya.

Misalnya untuk $f(x)=-x$, tidak ada titik bayangan. Untuk $f(x)=x$, semua titik adalah bayangan. Untuk $f(x)=-x^2$, titik $x<0$ adalah bayangan (titik 0 lebih tinggi), sedangkan $x\ge0$ bukan bayangan.

### Himpunan bayangan bersifat terbuka

Jika $x$ bayangan, pilih saksi $y>x$ dengan $f(y)>f(x)$. Ambil $\varepsilon=(f(y)-f(x))/2$.

Kontinuitas di $x$ memberikan radius $r_0$ sehingga $\lvert f(t)-f(x)\rvert<\varepsilon$ jika $\lvert t-x\rvert<r_0$. Perkecil radius menjadi $r=\min(r_0,(y-x)/2)$. Untuk setiap $t$ dalam jendela itu, $t<y$ dan $f(t)<f(x)+\varepsilon<f(y)$.

Saksi yang sama $y$ membuat setiap titik $t$ di jendela menjadi bayangan. Maka himpunan semua titik bayangan terbuka.

Himpunan terbuka di garis real tersusun atas komponen berupa interval terbuka, dengan ujung mungkin berhingga atau tak hingga. Untuk kasus sebuah titik bayangan $p$ pada komponen berhingga, carilah interval terbuka maksimal yang berisi $p$ dan seluruh titiknya bayangan. Ujung adalah infimum/supremum wilayah yang dapat diperluas dari $p$. Kelengkapan menjamin ujung berhingga itu real, dan keterbukaan memastikan ujung yang berhingga tidak termasuk himpunan bayangan; bila termasuk, interval dapat diperluas lagi.

### Pernyataan Lemma Matahari Terbit

R4, Bab 8, soal 20 hlm. 143 menyatakan: jika $f$ kontinu pada seluruh $\mathbb R$, $a<b$, semua titik di $(a,b)$ merupakan bayangan, dan kedua titik $a,b$ bukan bayangan, maka

```math
f(a)=f(b).
```

Nama Inggrisnya *Rising Sun Lemma*. Kata *lemma* berasal dari Yunani *lemma*, sesuatu yang diambil atau diterima untuk membantu pembuktian.

Intuisi: dua ujung membatasi lembah bayangan; bila salah satu ujung lebih tinggi daripada ujung lainnya, terdapat titik di sebelah dalam yang seharusnya tidak lagi menjadi bayangan.

### Pembuktian rinci

Karena $a$ bukan bayangan dan $b>a$, kita sudah tahu $f(a)\ge f(b)$.

Andaikan $f(a)>f(b)$. Kontinuitas di $a$ dan ketaksamaan ketat tersebut menghasilkan $x_0\in(a,b)$ dengan $f(x_0)>f(b)$. Contohnya, gunakan toleransi $(f(a)-f(b))/2$ dan pilih $x_0$ sedikit di kanan $a$ dalam jendela.

Fungsi kontinu pada $[x_0,b]$, sebuah interval kompak. Teorema nilai ekstrem memberi titik $z\in[x_0,b]$ yang mencapai maksimum pada interval itu. Karena $f(z)\ge f(x_0)>f(b)$, kita memiliki $z<b$; juga $z\ge x_0>a$.

Sekarang ambil sembarang $y>z$.

- Jika $y\le b$, maka $f(y)\le f(z)$ karena $z$ adalah pemaksimum pada $[x_0,b]$.
- Jika $y>b$, maka $f(y)\le f(b)<f(z)$ karena $b$ bukan bayangan.

Tidak ada $y>z$ dengan $f(y)>f(z)$. Jadi $z$ bukan bayangan. Padahal $z\in(a,b)$ dan semua titik interior adalah bayangan. Kontradiksi.

Oleh karena itu $f(a)>f(b)$ tidak mungkin, sehingga $f(a)=f(b)$.

Langkah maksimum merupakan penggunaan teorema nilai ekstrem secara tepat. Kita butuh maksimum yang benar-benar dicapai pada interval tertutup-terbatas, bukan hanya nilai yang mendekati supremum.

### Nilai interior dan kondisi ujung

Dari lemma, tulis tinggi ujung bersama $H=f(a)=f(b)$. Karena $a$ bukan bayangan, $f(t)\le H$ untuk $t>a$. Jika ada $t\in(a,b)$ dengan $f(t)=H$, tidak ada titik lebih tinggi di kanannya, sehingga $t$ bukan bayangan. Kontradiksi. Maka

```math
f(t)<H\qquad(a<t<b).
```

Contoh konkret: fungsi berikut kontinu pada seluruh garis real.

```math
f(x)=
\begin{cases}
1,&x\le1,\\
1-(x-1)(4-x),&1<x<4,\\
1,&x\ge4.
\end{cases}
```

Untuk $x\in(1,4)$, faktor $(x-1)(4-x)>0$. Nilai $f(x)<1=f(4)$, sehingga setiap titik interior bayangan. Titik 1 dan 4 bukan bayangan. Lemma memberi nilai ujung yang sama, sesuai formula.

Hipotesis tidak boleh ditiadakan. Untuk $f(x)=-x$ pada seluruh garis real, kedua ujung bukan bayangan, namun interior bukan bayangan pula; nilai ujung berbeda. Untuk $f(x)=x$, semua interior bayangan tetapi kedua ujung juga bayangan; nilai ujung berbeda. Untuk $f(x)=-x^2$, komponen bayangan $(-\infty,0)$ tidak mempunyai dua ujung berhingga, sehingga kesimpulan kesamaan nilai dua ujung tidak dapat diterapkan.

Jika sebuah fungsi hanya didefinisikan pada $[l,r]$, kita boleh mendefinisikan bayangan **relatif** terhadap domain itu. Pembuktian berlaku ketika saksi hanya boleh berada di $[l,r]$ dan kedua titik ujung komponen tidak bayangan relatif; tetapi ujung $l$ dapat menjadi titik bayangan. Jangan menganggap setiap komponen domain relatif memiliki dua ujung nonbayangan seperti pada garis real penuh.

### Aplikasi: tanda dan level

Misalkan $f$ kontinu pada $[p,q]$ dan $f(p)=f(q)=T$. Jika terdapat $x_0\in(p,q)$ dengan $f(x_0)>T$, maka kita dapat menemukan interval kecil yang berisi $x_0$ dengan kedua ujung tepat pada level $T$, dan seluruh interior di atas $T$.

Definisikan $Z_L=\{x\in[p,x_0]: f(x)=T\}$ dan $Z_R=\{x\in[x_0,q]: f(x)=T\}$. Kedua himpunan tak kosong (masing-masing memuat $p$ atau $q$), serta tertutup dan terbatas.

Ambil $c=\sup Z_L$ dan $d=\inf Z_R$. Kontinuitas memastikan $f(c)=f(d)=T$: titik supremum/infimum dapat didekati oleh anggota himpunan dan limit nilainya sama dengan nilai fungsi di ujung. Karena $f(x_0)>T$, kontinuitas memastikan $c<x_0<d$.

Andaikan suatu $t\in(c,x_0)$ memiliki $f(t)\le T$. Jika sama dengan $T$, ini bertentangan dengan pemilihan $c$ sebagai nol terakhir di kiri. Jika kurang dari $T$, teorema nilai antara di $[t,x_0]$ akan memberi nol lebih kanan daripada $c$. Kontradiksi. Argumen sisi kanan sama. Jadi semua $t\in(c,d)$ memenuhi $f(t)>T$.

Ini bukan pernyataan identik dengan Lemma Matahari Terbit, sebab kita tidak memakai tinggi masa depan di seluruh garis. Namun keduanya memperlihatkan mekanisme yang serupa: kontinuitas dan kelengkapan membantu menemukan interval batas yang bisa diteliti secara tepat, bukan hanya berdasarkan gambar.

**Rujukan:** R4, Bab 8 soal 4 hlm. 140 dan soal 20 hlm. 143. Pembuktian utama serta contoh profil dan domain relatif disusun ulang secara orisinal; aplikasi level menggunakan metode supremum dan nilai antara. Tidak ada klaim bahwa seluruh materi analisis lanjut yang menggunakan lemma ini telah dibahas.


## Latihan bertingkat

Kerjakan dahulu setiap alasan, terutama urutan kuantor dan pemilihan radius. Pada soal penyangkalan, tetapkan satu epsilon sebelum mencari pasangan masukan.


### A — Definisi dan radius

1. Tuliskan kontinuitas di setiap titik untuk $f:D\to\mathbb R$ dengan urutan kuantor.
2. Tuliskan kontinuitas seragam dan jelaskan apa yang boleh memengaruhi delta.
3. Tuliskan negasi kontinuitas seragam.
4. Buktikan bahwa kontinuitas seragam mengakibatkan kontinuitas titik.
5. Adakah fungsi pada domain singleton yang tidak seragam kontinu?
6. Tentukan radius seragam untuk $f(x)=11-8x$ pada $\mathbb R$.
7. Buktikan $f(x)=4x^2$ seragam kontinu pada $[-2,3]$ dan beri radius.
8. Tentukan radius seragam untuk $f(x)=x^3$ pada $[-2,2]$.

### B — Contoh pembeda dan kegagalan

9. Buktikan $f(x)=x^2+x$ gagal seragam pada $[0,\infty)$ menggunakan pasangan barisan.
10. Buktikan $f(x)=x^4$ gagal seragam pada $[0,\infty)$.
11. Beri radius seragam untuk $f(x)=\sqrt{5x}$ pada $[0,\infty)$.
12. Beri radius seragam untuk $f(x)=3\sqrt[3]{x}$ pada $[0,\infty)$.
13. Apakah $\sqrt{x}$ Lipschitz pada $[4,\infty)$? Beri konstanta.
14. Buktikan $\sqrt[3]{x}$ tidak Lipschitz pada $[0,1]$.
15. Buktikan $f(x)=2/x$ seragam kontinu pada $[3,\infty)$.
16. Buktikan $f(x)=3/(1-x)$ gagal seragam pada $[0,1)$.
17. Buat pasangan barisan untuk menyangkal seragam kontinu $\sin(4/x)$ pada $(0,2]$.
18. Buat pasangan barisan untuk menyangkal $\cos(x^2)$ seragam kontinu pada $[0,\infty)$.
19. Apakah fungsi terbatas pasti seragam kontinu? Apakah fungsi seragam kontinu pasti terbatas?
20. Bukti bahwa $\lvert x\rvert$ seragam kontinu pada $\mathbb R$.

### C — Hukum dan penyatuan

21. Anda tahu radius $f$ untuk galat $\eta$ adalah $\eta^2$, radius $g$ adalah $\eta/5$. Pilih radius jumlah $f+g$.
22. Jika $f$ seragam kontinu, buktikan $-7f$ seragam kontinu.
23. Jika $g$ seragam kontinu dan $\lvert g\rvert\ge4$, bagaimana memilih radius untuk $1/g$?
24. Jika $f,g$ seragam kontinu dengan $\lvert f\rvert\le2$, $\lvert g\rvert\le5$, beri tuntutan yang menjamin produk.
25. Beri contoh dua faktor seragam kontinu tetapi produk gagal karena keduanya tidak terbatas.
26. Beri contoh hanya satu faktor yang tidak terbatas, tetapi produk masih seragam kontinu.
27. Buktikan komposisi $h(x)=\sqrt{9x+1}$ seragam kontinu pada $[0,\infty)$ dan beri radius.
28. Beri radius seragam untuk $f(x)=\max(3x,2-x)$ pada $\mathbb R$.
29. Fungsi $f(x)=3x$ pada $x\le2$ dan $f(x)=x+4$ pada $x>2$. Buktikan Lipschitz pada $\mathbb R$.
30. Fungsi $f$ seragam kontinu pada $[0,4]$ dan $[4,7]$, radius untuk epsilon/2 pada masing-masing adalah $r,s$. Tentukan radius gabungan.
31. Beri contoh fungsi seragam kontinu pada masing-masing interval $(-1,0)$ dan $[0,1]$, tapi gagal pada gabungannya.

### D — Kekompakan dan teorema

32. Mengapa keterbatasan interval harus disertakan pada teorema Heine–Cantor versi interval?
33. Mengapa ketertutupan interval harus disertakan untuk jaminan umum?
34. Dalam bukti supremum, mengapa tidak cukup menunjukkan $\sup S=b$?
35. Pada bukti interval bersarang, mengapa minimal satu bagian tetap buruk?
36. Jika radius untuk toleransi 1 pada $[1,6]$ adalah $0.6$, beri batas global menggunakan pembagian hingga.
37. Kenapa $(-2,3)$ tidak kompak berurutan?
38. Barisan $x_n=(-1)^n+1/(n+1)$ memiliki limit atau tidak? Beri dua subbarisan konvergen.
39. Dalam argumen kekompakan berurutan, mengapa memilih indeks yang meningkat penting?
40. Buktikan jika $f$ kontinu pada interval kompak dan $f(x)>0$ di semua titik, maka $1/f$ seragam kontinu.

### E — Lemma Matahari Terbit

41. Tentukan himpunan titik bayangan fungsi $f(x)=-(x-2)^2$.
42. Tentukan himpunan bayangan $f(x)=\min(0,x-1)$ di seluruh garis.
43. Pada fungsi $f(x)=-(x^2-4)^2$, tunjukkan bahwa −2 dan 2 membatasi komponen bayangan.
44. Mengapa asumsi $b$ bukan bayangan dibutuhkan ketika membuktikan lemma?
45. Pada $f(x)=(x-1)(5-x)$ di $[0,6]$, tentukan interval interior yang seluruh nilainya positif dan batasnya nol.

## Kunci dan pembahasan latihan

1. $\forall a\in D\;\forall\varepsilon>0\;\exists\delta>0\;\forall x\in D$: bila $\lvert x-a\rvert<\delta$, maka $\lvert f(x)-f(a)\rvert<\varepsilon$.

2. $\forall\varepsilon>0\;\exists\delta>0\;\forall x,y\in D$: jika $\lvert x-y\rvert<\delta$ maka $\lvert f(x)-f(y)\rvert<\varepsilon$. Delta boleh bergantung pada epsilon, fungsi, domain; tidak pada pasangan.

3. Ada $\varepsilon_0>0$ sehingga untuk setiap $\delta>0$ terdapat $x,y\in D$ dengan $\lvert x-y\rvert<\delta$ tetapi $\lvert f(x)-f(y)\rvert\ge\varepsilon_0$.

4. Tetapkan sembarang $a\in D$ dan gunakan pasangan $x,y=a$ dalam definisi seragam. Radius yang diberikan bekerja pada titik $a$.

5. Tidak. Untuk setiap pasangan domain, kedua titik identik sehingga galat keluaran nol.

6. Galat $8\lvert x-y\rvert$. Ambil $\delta=\varepsilon/8$.

7. Galat $4\lvert x+y\rvert\lvert x-y\rvert\le24\lvert x-y\rvert$. Ambil $\varepsilon/24$.

8. Selisih mutlak $\lvert x-y\rvert\lvert x^2+xy+y^2\rvert\le12\lvert x-y\rvert$. Ambil $\varepsilon/12$.

9. Ambil $x_n=n$, $y_n=n+1/n$. Jarak $1/n\to0$ dan galat $2+1/n^2+1/n\ge2$.

10. Ambil $x_n=n$, $y_n=n+1/n^3$. Ekspansi binomial memastikan $y_n^4-x_n^4\ge4$ sedangkan jarak menuju nol.

11. Galat $\sqrt5\,\lvert\sqrt{x}-\sqrt y\rvert\le\sqrt{5\lvert x-y\rvert}$. Ambil $\delta=\varepsilon^2/5$.

12. Galat $\le3\lvert x-y\rvert^{1/3}$. Ambil $(\varepsilon/3)^3$.

13. Ya. Galat $\lvert x-y\rvert/(\sqrt{x}+\sqrt{y})\le\lvert x-y\rvert/4$.

14. Pasangan $0,x$ menuntut $x^{1/3}\le Cx$, sehingga $x^{-2/3}\le C$. Tidak ada batas hingga ketika $x\to0^+$.

15. Galat $2\lvert x-y\rvert/(xy)\le 2\lvert x-y\rvert/9$. Radius $9\varepsilon/2$.

16. Ambil $x_n=1-1/n$, $y_n=1-1/(n+1)$; keduanya domain untuk $n\ge1$. Jarak $1/(n(n+1))\to0$ dan galat selalu 3.

17. Ambil $x_n=4/(\pi/2+2\pi n)$ dan $y_n=4/(3\pi/2+2\pi n)$, $n\ge1$. Kedua titik menuju nol, nilai berlawanan 1 dan −1.

18. Ambil $x_n=\sqrt{2\pi n}$, $y_n=\sqrt{(2n+1)\pi}$. Jarak $\pi/(x_n+y_n)\to0$, nilai 1 dan −1.

19. Keduanya salah. $\sin(4/x)$ pada $(0,2]$ terbatas tetapi gagal. Fungsi $x$ pada $\mathbb R$ seragam kontinu tetapi tidak terbatas.

20. Ketaksamaan segitiga terbalik memberi $\bigl\lvert\lvert x\rvert-\lvert y\rvert\bigr\rvert\le\lvert x-y\rvert$. Radius epsilon.

21. Gunakan $\eta=\varepsilon/2$ masing-masing; $\delta=\min(\varepsilon^2/4,\varepsilon/10)$.

22. Ambil radius $f$ untuk galat $\varepsilon/7$; perkalian nilai mutlak dengan 7 menghasilkan galat kurang dari epsilon.

23. Gunakan radius $g$ untuk toleransi $16\varepsilon$ karena galat kebalikan dibatasi galat fungsi dibagi 16.

24. Minta galat $g<\varepsilon/6$ dan galat $f<\varepsilon/12$. Ambil minimum radius. Galat produk $<2\varepsilon/6+5\varepsilon/12=3\varepsilon/4<\varepsilon$.

25. $f(x)=2x$, $g(x)=3x$ pada $\mathbb R$; produk $6x^2$ gagal sebagaimana contoh pangkat.

26. $f(x)=x$, $g(x)=2$, produk $2x$ Lipschitz. Hipotesis keterbatasan kedua faktor cukup untuk jaminan umum, bukan syarat perlu.

27. Selisih akar $\le\sqrt{\lvert (9x+1)-(9y+1)\rvert}=3\sqrt{\lvert x-y\rvert}$. Ambil $\delta=\varepsilon^2/9$.

28. Karena kedua operand Lipschitz dengan konstanta maksimal 3, untuk setiap pasangan masing-masing berubah paling banyak $3\lvert x-y\rvert$. Maka maksimum juga berubah paling banyak jumlah itu: masing-masing nilai di $x$ tak melebihi maksimum di $y$ ditambah batas, dan balik. Ambil $\varepsilon/3$.

29. Nilai sambung 6. Untuk pasangan berbeda sisi gunakan $3(2-x)+(y-2)\le3(y-x)$; satu sisi langsung. Konstanta 3.

30. $\min(r,s)$ bekerja, gunakan titik 4 sebagai perantara jika pasangan berada beda sisi dan ketaksamaan segitiga.

31. $f(x)=0$ jika $x<0$, $f(x)=5$ jika $x\ge0$. Ambil pasangan $-1/n$ dan 0 untuk $n\ge2$.

32. Fungsi $x^2$ kontinu pada interval tertutup $[0,\infty)$, tetapi tidak seragam kontinu.

33. $1/(1+x)$ kontinu pada $(-1,0]$ yang terbatas, namun pasangan $-1+1/n$ dan $-1+1/(n+1)$ memiliki galat 1, jarak menuju nol.

34. Supremum belum tentu termasuk himpunannya. Misal $\sup[0,1)=1$ tetapi 1 tidak termasuk. Perlu memperlihatkan $b\in S$ dengan penyatuan lokal di ujung.

35. Jika kedua bagian mempunyai radius baik untuk epsilon penyangkal, kontinuitas di titik tengah menyediakan radius bagi pasangan lintas sisi. Minimum radius membuktikan interval induk baik; kontradiksi.

36. Pilih $N=9$ karena panjang langkah $5/9<0.6$. Setiap rantai memiliki paling banyak 9 langkah; $\lvert f(x)\rvert\le\lvert f(1)\rvert+9$.

37. Barisan $x_n=3-1/n$ berada di dalamnya dan semua subbarisan berlimit 3, yang tidak termasuk domain.

38. Tidak, suku indeks genap menuju 1 dan indeks ganjil menuju −1. Keduanya berada dalam interval terbatas tertutup, misalnya $[-1,2]$.

39. Subbarisan harus mengambil suku dengan urutan indeks asli yang meningkat. Banyaknya indeks tak hingga memastikan selalu ada indeks lebih besar dari yang telah dipilih.

40. Minimum dicapai dan positif, misalnya $m>0$. Kontinuitas seragam $f$ dari Heine–Cantor dan batas bawah $m$ memberi aturan kebalikan, atau langsung gunakan kontinuitas $1/f$ dan teorema tersebut.

41. $(-\infty,2)$; titik 2 lebih tinggi dari semua titik sebelumnya, sementara untuk $x\ge2$ fungsi tidak meningkat ke kanan.

42. $(-\infty,1)$; titik $x<1$ memiliki nilai negatif, titik 1 dan semua yang lebih kanan bernilai 0.

43. Nilai keduanya 0 dan tidak ada nilai positif di mana pun, sehingga keduanya bukan bayangan. Untuk $-2<x<2$, nilai negatif, sehingga 2 menjadi saksi bayangan. Jadi interval itu komponen terbuka dengan kedua batas nonbayangan.

44. Tanpa itu, mungkin ada $y>b$ yang lebih tinggi dari maksimum pada subinterval $[x_0,b]$. Pemaksimum interior bisa tetap merupakan bayangan. Fungsi $f(x)=x$ menunjukkan kegagalan kesimpulan ketika kedua ujung bayangan.

45. Akar 1 dan 5. Perkalian kedua faktor positif tepat pada $(1,5)$ di domain. Supremum nol kiri dan infimum nol kanan adalah batas-batas tersebut.

## Evaluasi penguasaan bagian C

1. Buktikan kontinuitas seragam $f(x)=7/(x+2)$ pada $[0,\infty)$ dengan radius eksplisit.
2. Buktikan $f(x)=2x^3$ kontinu titik pada $\mathbb R$ tetapi gagal seragam pada domain sama.
3. Buktikan $f(x)=\sqrt{x+4}$ seragam kontinu pada $[-4,\infty)$, tetapi bukan Lipschitz pada domain tersebut.
4. Diketahui $f$ dan $g$ seragam kontinu, $\lvert f\rvert\le5$ dan $\lvert g\rvert\ge2$. Apakah $f/g$ seragam kontinu jika $g$ mungkin tak terbatas?
5. Buktikan fungsi kontinu pada $[0,1]$ seragam kontinu melalui dua barisan penyangkal.
6. Fungsi $f$ seragam kontinu pada $[3,11]$ dengan radius $0.9$ untuk toleransi 1, dan $f(3)=-2$. Beri batas absolut global.
7. Beri contoh himpunan tertutup yang tidak kompak dan himpunan terbatas yang tidak kompak, serta barisan penyangkal masing-masing.
8. Pada $f(x)=-\lvert x-4\rvert$, tentukan himpunan bayangan dan jelaskan apakah lemma dua ujung dapat dipakai pada komponennya.
9. Buktikan bahwa himpunan bayangan terbuka menggunakan suatu saksi $y>x$ dengan $f(y)>f(x)$.
10. Misalkan $a<b$ bukan bayangan, seluruh $(a,b)$ bayangan, dan $f$ kontinu pada $\mathbb R$. Mengapa nilai interior lebih kecil secara ketat dari nilai ujung bersama?

## Pembahasan evaluasi bagian C

1. Galat $7\lvert x-y\rvert/((x+2)(y+2))\le7\lvert x-y\rvert/4$. Pilih $\delta=4\varepsilon/7$.

2. Kontinuitas polinomial mengikuti hukum limit. Untuk pasangan $n,n+1/n^2$, jarak menuju nol dan galat $2[(n+1/n^2)^3-n^3]\ge6$. Ambil epsilon penyangkal 6.

3. Galat $\le\sqrt{\lvert x-y\rvert}$, delta $\varepsilon^2$. Untuk Lipschitz, pasangan $x=-4+t$, $y=-4$ menuntut $\sqrt t\le Ct$, mustahil ketika $t\downarrow0$.

4. Ya. $1/g$ seragam kontinu dengan faktor galat $1/4$, dan terbatas oleh $1/2$. Fungsi $f$ juga terbatas sehingga aturan produk berlaku. Tidak perlu batas atas $g$.

5. Andaikan gagal, pilih pasangan $x_n,y_n$ berjarak kurang dari $1/n$ dengan galat minimal epsilon tetap. Bolzano–Weierstrass memberi $x_{n_k}\to c\in[0,1]$, lalu $y_{n_k}\to c$. Kontinuitas memberi kedua nilai fungsi menuju $f(c)$, sehingga galat menuju nol. Kontradiksi.

6. Panjang interval 8, pilih $N=9$ karena $8/9<0.9$. Maka $\lvert f(x)\rvert\le2+9=11$ untuk seluruh interval.

7. $[0,\infty)$ tertutup, barisan $n$ tidak mempunyai subbarisan konvergen hingga. $(0,1)$ terbatas, barisan $1/(n+1)$ menuju 0 di luar domain.

8. Semua $x<4$ bayangan dengan saksi 4, untuk $x\ge4$ fungsi tidak meningkat. Komponen $(-\infty,4)$ tak mempunyai dua ujung berhingga, maka lemma dua ujung tidak dapat dipakai.

9. Pilih galat keluaran kurang dari $(f(y)-f(x))/2$ melalui kontinuitas di $x$ dan radius kurang atau sama dengan $(y-x)/2$. Setiap titik $t$ cukup dekat memenuhi $t<y$ dan $f(t)<f(y)$; $y$ menjadi saksi untuk seluruh jendela.

10. Lemma memberi $f(a)=f(b)=H$. Karena $a$ bukan bayangan, $f(t)\le H$ untuk $t>a$. Jika $f(t)=H$ dengan $t\in(a,b)$, semua $y>t>a$ juga bernilai $\le H$, sehingga $t$ bukan bayangan, kontradiksi.


## Catatan sumber dan batas lingkup

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 8 hlm. 133–146: khususnya sifat supremum, teorema global dan interval bersarang (hlm. 133–142), soal 4 dan 20 (hlm. 140, 143), Lampiran *Uniform Continuity* (hlm. 144–146) dan seluruh keluarga empat soal lampiran.
- R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, VI §§4–6 hlm. 310–321: kontinuitas dan teorema global sebagai prasyarat serta kekompakan barisan/ruang metrik khususnya hlm. 315–316. Aplikasi Bolzano pada hlm. 317–321 menjadi ranah bagian B.
- Kontinuitas seragam, bukti Heine–Cantor, aturan, serta Lemma Matahari Terbit merupakan fokus bagian ini. Subbab sebelumnya mencakup supremum dan teorema global secara khusus; evaluasi lintas semua subbagian Bab 3 dikerjakan terpisah. Contoh dan soal dalam bagian ini ditulis orisinal.
