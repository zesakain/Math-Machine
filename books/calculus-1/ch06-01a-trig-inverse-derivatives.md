# Bab 6.1 A — Turunan trigonometri, fungsi invers, dan pangkat rasional

Kita sudah memiliki definisi turunan serta aturan diferensiasi. Sekarang kita akan membangun lebih banyak fungsi yang dapat diturunkan. Pembuktian tidak hanya berisi daftar rumus: setiap rumus memerlukan domain yang tepat, sudut dengan ukuran yang tepat, serta cabang invers yang jelas.

Kita menggunakan identitas trigonometri yang telah dibuktikan secara geometri pada Precalculus, hukum limit, teorema nilai antara, teorema ekstrem pada interval tertutup, dan aturan rantai.

## 1. Turunan sinus dan kosinus dari limit trigonometri

### 1.1 Mengapa satuan sudut menentukan hasil

Untuk lingkaran berjari-jari $r$, sudut pusat dalam radian didefinisikan melalui rasio panjang busur $s$ terhadap radius:

```math
\theta=\frac{s}{r}.
```

Dalam lingkaran satuan, panjang busur yang bersesuaian dengan sudut $\theta$ adalah $|\theta|$, dengan arah sudut dinyatakan melalui tanda. Satu putaran penuh bernilai $2\pi$ radian atau $360^\circ$.

Istilah **radian** berasal dari *radius*. Ia mengukur sudut berdasarkan geometri lingkaran, bukan berdasarkan pembagian arbitrer satu putaran menjadi 360 bagian. Karena panjang busur dan radius memiliki satuan panjang yang sama, radian merupakan ukuran tak berdimensi.

Jika kita membangun fungsi real

```math
S(x)=\sin x,
```

kita menggunakan ukuran radian secara baku. Fungsi yang menerima masukan numerik dalam derajat adalah fungsi lain:

```math
S_{\mathrm{deg}}(x)=\sin\left(\frac{\pi x}{180}\right).
```

Keduanya memberikan koordinat lingkaran dari sudut yang bersesuaian. Namun untuk nilai masukan numerik yang sama, mereka umumnya menghasilkan keluaran berbeda. Turunannya pun tidak identik.

### 1.2 Pengapitan geometri

Untuk $0\lt h\lt \pi/2$, pertimbangkan lingkaran satuan dengan pusat $O=(0,0)$, titik $A=(1,0)$ dan titik $B=(\cos h,\sin h)$. Perpanjang sinar $OB$ sampai memotong garis vertikal $x=1$ di titik $C=(1,\tan h)$.

Ketiga daerah bertingkat adalah:

1. segitiga $OAB$ di dalam juring;
2. juring lingkaran dengan sudut $h$;
3. segitiga $OAC$ yang memuat juring.

Luas segitiga pertama adalah $\sin h/2$. Luas segitiga ketiga adalah $\tan h/2$. Dalam geometri yang telah dipelajari, luas juring lingkaran satuan adalah $h/2$ jika $h$ dalam radian.

Maka

```math
\frac{\sin h}2\lt \frac h2\lt \frac{\tan h}2.
```

Kalikan dengan dua:

```math
\sin h\lt h\lt \tan h.
```

Semua besaran yang diperlukan positif. Dari $\tan h=\sin h/\cos h$, kita mendapatkan

```math
\cos h\lt \frac{\sin h}{h}\lt 1.
```

Ketika $h\to0^+$, $\cos h\to1$. Teorema apit memberikan limit kanan bernilai satu. Karena $\sin(-h)=-\sin h$, rasio $\sin h/h$ genap pada domain berlubangnya. Limit kiri sama dengan limit kanan.

Jadi

```math
\boxed{\lim_{h\to0}\frac{\sin h}{h}=1.}
```

Bukti ini menggunakan rumus luas juring dari geometri, bukan turunan sinus atau integral. Dengan kata lain, prosesnya tidak berputar secara logis.

R4 juga menyusun trigonometri secara lebih analitis: luas juring didefinisikan melalui

```math
A(u)=\frac{u\sqrt{1-u^2}}2+
\int_u^1\sqrt{1-t^2}\,dt.
```

Kemudian kosinus pada $[0,\pi]$ ditentukan sebagai invers fungsi $2A$. Pendekatan tersebut mengandalkan integral dan Teorema Fundamental Kalkulus. Kita sengaja tidak menggunakannya sebagai pembuktian saat ini, karena integral belum dikembangkan pada urutan Calculus I kita. Hubungan itu akan dibuktikan setelah FTC.

### 1.3 Limit kedua yang diperlukan

Gunakan identitas

```math
1-\cos h=2\sin^2(h/2).
```

Untuk $h\ne0$,

```math
\frac{1-\cos h}{h}
=\sin(h/2)\frac{\sin(h/2)}{h/2}.
```

Faktor pertama menuju nol, faktor kedua menuju satu. Maka

```math
\lim_{h\to0}\frac{1-\cos h}{h}=0.
```

Kita juga mendapatkan

```math
\lim_{h\to0}\frac{1-\cos h}{h^2}
=\frac12.
```

Buktinya:

```math
\frac{1-\cos h}{h^2}
=\frac12\left(\frac{\sin(h/2)}{h/2}\right)^2.
```

Karena kedua limit di atas berasal dari pengapitan geometri, kita dapat menggunakannya untuk memperoleh turunan tanpa memakai aturan l'Hôpital. Menggunakan l'Hôpital sebelum turunan sinus diketahui akan menjadi pembuktian melingkar.

### 1.4 Turunan sinus dari definisi

Identitas penjumlahan sudut memberikan

```math
\sin(x+h)=\sin x\cos h+\cos x\sin h.
```

Maka

```math
\begin{aligned}
\frac{\sin(x+h)-\sin x}{h}
&=\sin x\frac{\cos h-1}{h}
+\cos x\frac{\sin h}{h}.
\end{aligned}
```

Ketika $h\to0$, faktor limit pertama menuju nol, dan faktor limit kedua menuju satu. Karena $x$ ditahan tetap,

```math
\boxed{\frac{d}{dx}\sin x=\cos x.}
```

Ini berlaku untuk setiap $x\in\mathbb R$.

Cara lain yang digunakan R3 adalah identitas selisih dua sinus:

```math
\sin(x+h)-\sin x
=2\cos(x+h/2)\sin(h/2).
```

Bagi dengan $h$, lalu gunakan kontinuitas kosinus dan limit $\sin(h/2)/(h/2)$. Hasilnya juga $\cos x$.

### 1.5 Turunan kosinus dari definisi

Gunakan

```math
\cos(x+h)=\cos x\cos h-\sin x\sin h.
```

Maka

```math
\frac{\cos(x+h)-\cos x}{h}
=\cos x\frac{\cos h-1}{h}
-\sin x\frac{\sin h}{h}.
```

Ambil limit:

```math
\boxed{\frac{d}{dx}\cos x=-\sin x.}
```

Tanda negatif sangat penting. Kosinus pada $(0,\pi)$ memang turun karena sinus positif di sana.

### 1.6 Bila masukan dinyatakan dalam derajat

Gunakan aturan rantai pada $S_{\mathrm{deg}}(x)=\sin(\pi x/180)$:

```math
S_{\mathrm{deg}}'(x)
=\frac{\pi}{180}\cos\left(\frac{\pi x}{180}\right).
```

Definisikan juga $C_{\mathrm{deg}}(x)=\cos(\pi x/180)$. Maka

```math
C_{\mathrm{deg}}'(x)
=-\frac{\pi}{180}\sin\left(\frac{\pi x}{180}\right).
```

Sebagai contoh, gradien fungsi sinus derajat di $x=0$ adalah $\pi/180$, bukan satu.

Hubungan limitnya pun berbeda:

```math
\lim_{h\to0}\frac{\sin(\pi h/180)}h
=\frac{\pi}{180}.
```

Faktor $\pi/180$ adalah konversi perubahan numerik derajat ke radian di dalam aturan rantai.


### Alat pembuktian sementara: turunan nol dan tanda turunan

Teorema nilai rata-rata akan dikaji sistematis pada Bab 7. Untuk beberapa pembuktian di bab ini, kita memerlukan konsekuensinya. Kita buktikan alat tersebut secara singkat sekarang agar argumen kita tidak bergantung pada teorema yang belum dijelaskan.

Jika fungsi $F$ kontinu pada $[a,b]$, diferensiabel pada $(a,b)$, dan $F(a)=F(b)$, ada suatu $c\in(a,b)$ dengan $F'(c)=0$. Jika fungsi konstan, langsung benar. Jika tidak, teorema nilai ekstrem menjamin adanya maksimum atau minimum yang berbeda dari nilai endpoint, sehingga ia dicapai di bagian dalam interval. Pada maksimum dalam, hasil bagi selisih dari kanan tidak positif dan dari kiri tidak negatif; karena keduanya menuju nilai sama, turunannya nol. Argumen minimum serupa.

Untuk fungsi $f$ dengan hipotesis kontinuitas/diferensiabilitas yang sama, kurangi garis sekan:

```math
F(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a).
```

Sekarang $F(a)=F(b)=0$, sehingga ada $c\in(a,b)$ dengan $F'(c)=0$. Maka

```math
f'(c)=\frac{f(b)-f(a)}{b-a}.
```

Ini teorema nilai rata-rata (*Mean Value Theorem*, MVT). Untuk fungsi yang diferensiabel pada sebuah interval, jika $f'=0$ di seluruh interior, teorema tersebut memberi $f(u)=f(v)$ bagi sembarang $u\lt v$ dalam interval (termasuk ujung jika fungsi kontinu di sana). Jadi fungsi konstan. Jika $f'\gt 0$ di seluruh interior, ia naik ketat; jika $f'\lt 0$, turun ketat.

Bab 7 akan membahas lebih rinci hipotesis, titik ekstrem tak diferensiabel, versi Cauchy, konsekuensi lain, dan contoh penyangkal. Pembuktian ringkas ini hanya memasok alat yang kita perlukan saat ini.

## 2. Turunan tangen, kotangen, sekan, dan kosekan

### 2.1 Domain sebelum aturan

Kita telah memiliki enam fungsi trigonometri pokok. Empat di antaranya didefinisikan melalui pembagian.

```math
\tan x=\frac{\sin x}{\cos x},\qquad
\sec x=\frac1{\cos x}.
```

Domain keduanya adalah

```math
\{x\in\mathbb R:x\ne\pi/2+k\pi,\ k\in\mathbb Z\}.
```

Kotangen dan kosekan:

```math
\cot x=\frac{\cos x}{\sin x},\qquad
\csc x=\frac1{\sin x},
```

dengan domain $\mathbb R\setminus\{k\pi:k\in\mathbb Z\}$.

Istilah **tangen** dan **sekan** juga dipakai dalam geometri garis dan lingkaran. Istilah **kotangen** dan **kosekan** menggunakan awalan *co-* untuk menunjukkan hubungan dengan sudut komplementer.

Setiap turunan di bawah hanya berlaku pada domain fungsi asalnya. Ekspresi hasil turunan yang dapat disederhanakan tidak memberi izin menambah titik yang semula dikeluarkan.

### 2.2 Tangen

Gunakan aturan hasil bagi:

```math
\begin{aligned}
(\tan x)'
&=\frac{(\cos x)(\cos x)-(\sin x)(-\sin x)}
{\cos^2x}\\
&=\frac{\cos^2x+\sin^2x}{\cos^2x}\\
&=\frac1{\cos^2x}.
\end{aligned}
```

Jadi

```math
\boxed{(\tan x)'=\sec^2x.}
```

Perhatikan bahwa turunannya positif pada seluruh cabang yang terdefinisi. Dengan teorema nilai rata-rata, tangen naik ketat pada setiap interval

```math
(k\pi-\pi/2,\ k\pi+\pi/2).
```

Ia tidak naik ketat pada seluruh domain terpecah karena tiap lompatan antar cabang.

Cara langsung tanpa aturan hasil bagi memakai identitas

```math
\tan(x+h)-\tan x
=\frac{\sin h}{\cos(x+h)\cos x}.
```

Setelah dibagi $h$ dan diambil limit, hasilnya sama. Identitas ini berlaku dalam lingkungan $x$ yang menjauh dari nol kosinus.

### 2.3 Kotangen, sekan, dan kosekan

Untuk kotangen,

```math
\begin{aligned}
(\cot x)'
&=\frac{(-\sin x)\sin x-\cos x\cos x}{\sin^2x}\\
&=-\frac1{\sin^2x}=-\csc^2x.
\end{aligned}
```

Untuk sekan, gunakan aturan resiprokal:

```math
(\sec x)'=-\frac{-\sin x}{\cos^2x}
=\sec x\tan x.
```

Untuk kosekan,

```math
(\csc x)'=-\frac{\cos x}{\sin^2x}
=-\csc x\cot x.
```

Rangkuman:

| Fungsi | Turunan | Syarat masukan |
|---|---|---|
| $\sin x$ | $\cos x$ | semua real |
| $\cos x$ | $-\sin x$ | semua real |
| $\tan x$ | $\sec^2x$ | $\cos x\ne0$ |
| $\cot x$ | $-\csc^2x$ | $\sin x\ne0$ |
| $\sec x$ | $\sec x\tan x$ | $\cos x\ne0$ |
| $\csc x$ | $-\csc x\cot x$ | $\sin x\ne0$ |

Jangan menghafal enam rumus sebagai fakta terpisah. Sinus dan kosinus merupakan fondasi; empat lainnya dapat dikonstruksi dari aturan hasil bagi dan resiprokal.

### 2.4 Komposisi trigonometri

Jika $u$ diferensiabel di $x$, aturan rantai memberikan

```math
\frac{d}{dx}\sin(u(x))=\cos(u(x))u'(x),
```

dan rumus sejenis untuk fungsi trigonometri lain.

Contoh:

```math
\frac{d}{dx}\cos(3x^2-2)
=-6x\sin(3x^2-2).
```

Contoh kedua:

```math
\frac{d}{dx}[\tan(2x+1)]^3
=6\tan^2(2x+1)\sec^2(2x+1).
```

Domain:

```math
2x+1\ne\pi/2+k\pi.
```

Pangkat tiga berlaku terhadap nilai tangen, bukan terhadap sudut. Bandingkan dengan

```math
\frac{d}{dx}\tan(3(2x+1))
=6\sec^2(6x+3).
```

Keduanya berbeda fungsi, berbeda domain, dan berbeda turunan.

Contoh ketiga:

```math
F(x)=\sqrt{1+2\cot^2x}.
```

Karena $1+2\cot^2x\ge1$, akar selalu menerima masukan positif ketika kotangen terdefinisi. Turunannya

```math
F'(x)
=\frac{-2\cot x\csc^2x}{\sqrt{1+2\cot^2x}},
\qquad x\ne k\pi.
```

Jalur komposisinya: $x\mapsto\cot x\mapsto 1+2(\cot x)^2\mapsto\sqrt{1+2(\cot x)^2}$. Menuliskan jalur membantu ketika terdapat beberapa lapis fungsi.

## 3. Turunan tingkat tinggi dan identitas diferensial harmonik

### 3.1 Siklus empat turunan

Untuk sinus,

```math
\sin x\;\longrightarrow\;\cos x
\;\longrightarrow\;-\sin x
\;\longrightarrow\;-\cos x
\;\longrightarrow\;\sin x.
```

Untuk kosinus,

```math
\cos x\;\longrightarrow\;-\sin x
\;\longrightarrow\;-\cos x
\;\longrightarrow\;\sin x
\;\longrightarrow\;\cos x.
```

Maka untuk setiap bilangan bulat $n\ge0$,

```math
\frac{d^n}{dx^n}\sin x=\sin(x+n\pi/2),
\qquad
\frac{d^n}{dx^n}\cos x=\cos(x+n\pi/2).
```

Pembuktiannya dengan induksi. Basis $n=0$ adalah fungsi semula. Bila rumus benar pada tahap $n$, diferensiasi menggeser fase dengan tambahan $\pi/2$ melalui $\cos t=\sin(t+\pi/2)$ atau $-\sin t=\cos(t+\pi/2)$.

Contoh: turunan ke-23 sinus sama dengan turunan ketiga karena $23=4\cdot5+3$, sehingga $-\cos x$.

### 3.2 Fase, amplitudo, dan frekuensi

Pertimbangkan gelombang

```math
y(t)=A\sin(\omega t+\phi),
```

dengan konstanta real $A,\omega,\phi$.

- $A$ adalah faktor amplitudo; amplitudo nonnegatif adalah $|A|$.
- $\omega$ adalah frekuensi sudut.
- $\phi$ adalah fase awal.
- Jika $A\ne0$ dan $\omega\ne0$, periode positif terkecil $T=2\pi/|\omega|$.

Jika $t$ dalam detik, frekuensi biasa $\nu=1/T$ dalam hertz (putaran per detik), dan $|\omega|=2\pi\nu$. Simbol fase dan frekuensi sudut dinyatakan dalam ukuran radian.

Turunan pertama dan kedua:

```math
y'(t)=A\omega\cos(\omega t+\phi),
```

```math
y''(t)=-A\omega^2\sin(\omega t+\phi)
=-\omega^2y(t).
```

Dengan demikian

```math
\boxed{y''+\omega^2y=0.}
```

Contoh: $y(t)=3\sin(4t-\pi/6)$ meter. Amplitudo $3$ m, frekuensi sudut $4$ rad/s, periode $\pi/2$ s. Kecepatan $12\cos(4t-\pi/6)$ m/s dan percepatan $-48\sin(4t-\pi/6)$ m/s². Pada $t=0$, posisi $-3/2$ dan kecepatan $6\sqrt3$.

Jika $A=0$ atau $\omega=0$, fungsi konstan. Ia memiliki setiap bilangan positif sebagai periode, bukan satu periode positif terkecil.

### 3.3 Identitas diferensial sebagai karakterisasi

Tidak hanya benar bahwa sinus dan kosinus memenuhi persamaan $y''+y=0$. Mereka juga membentuk seluruh solusi dua kali diferensiabel dari persamaan ini.

Buktikan terlebih dahulu keunikan solusi nol.

Misalkan fungsi $u$ dua kali diferensiabel pada interval yang memuat $0$, dan memenuhi

```math
u''+u=0,\qquad u(0)=0,\qquad u'(0)=0.
```

Pertimbangkan besaran

```math
E(x)=u'(x)^2+u(x)^2.
```

Turunannya

```math
E'(x)=2u'(x)u''(x)+2u(x)u'(x)
=2u'(x)[u''(x)+u(x)]=0.
```

Teorema nilai rata-rata menunjukkan bahwa $E$ konstan pada interval. Karena $E(0)=0$, kita memperoleh

```math
u'(x)^2+u(x)^2=0.
```

Kedua kuadrat nonnegatif, sehingga $u(x)=0$ di seluruh interval.

Sekarang misalkan $y''+y=0$ dan $y(0)=a,\ y'(0)=b$. Bentuk

```math
v(x)=a\cos x+b\sin x
```

memenuhi persamaan dan kondisi awal yang sama. Selisih $u=y-v$ memenuhi kasus solusi nol. Maka

```math
\boxed{y(x)=a\cos x+b\sin x.}
```

Ini adalah pembuktian keberadaan dan keunikan untuk persamaan khusus tersebut. Kita telah membangun solusi eksplisit dan membuktikan tidak ada solusi lain dengan kondisi awal sama, tanpa mengandalkan teorema persamaan diferensial umum.

Untuk $\omega\ne0$, persamaan $y''+\omega^2y=0$ diselesaikan oleh

```math
y(t)=a\cos(\omega t)+\frac b\omega\sin(\omega t)
```

dengan $y(0)=a$ dan $y'(0)=b$. Argumen energi serupa memakai $u'^2+\omega^2u^2$.

Jika $\omega=0$, persamaan menjadi $y''=0$. Teorema nilai rata-rata menyatakan $y'$ konstan, sehingga $y(t)=a+bt$. Jangan mengganti $\omega=0$ langsung ke rumus yang mengandung $b/\omega$.

### 3.4 Identitas penjumlahan dapat diperoleh kembali dari turunan

Pada bagian 1 kita memakai identitas penjumlahan dari geometri untuk membuktikan turunan. Sekarang, setelah turunan tersedia, kita dapat memeriksa ketertautan lebih dalam antara persamaan diferensial dan identitas itu.

Untuk suatu konstanta $c$, definisikan $F(x)=\sin(x+c)$. Fungsi ini memenuhi

```math
F''+F=0,\qquad F(0)=\sin c,\qquad F'(0)=\cos c.
```

Dari karakterisasi solusi,

```math
F(x)=\sin c\cos x+\cos c\sin x.
```

Maka

```math
\sin(x+c)=\sin x\cos c+\cos x\sin c.
```

Bukti yang sama untuk $\cos(x+c)$ menghasilkan identitas penjumlahan kosinus.

Ini bukan pembuktian awal yang independen dalam urutan kita, karena pembuktian turunan memakai identitas geometri. Ia menjadi jalur alternatif bila turunan sinus dan kosinus terlebih dahulu diperoleh melalui definisi integral atau persamaan diferensial.

### 3.5 Mengubah kombinasi menjadi satu gelombang

Untuk konstanta $a,b$, bentuk

```math
a\cos x+b\sin x
```

dapat ditulis sebagai $R\cos(x-\phi)$ dengan $R=\sqrt{a^2+b^2}$, dan jika $R\gt 0$, pilih fase $\phi$ agar

```math
\cos\phi=\frac aR,\qquad\sin\phi=\frac bR.
```

Identitas kosinus selisih memberikan kesamaan tersebut. Jika $a=b=0$, fungsi konstan nol dan fase bebas.

Sebagai contoh,

```math
3\cos x+4\sin x=5\cos(x-\phi),
\qquad \cos\phi=3/5,\quad\sin\phi=4/5.
```

Amplitudo lima, periode $2\pi$. Gradien maksimum bernilai lima dan gradien minimum negatif lima; maksimum nilai fungsi juga lima, tetapi kejadian kedua maksimum tidak harus pada masukan yang sama.

## 4. Fungsi invers kontinu dan injektif pada interval

### 4.1 Invers sebagai fungsi yang membalik pasangan

Ingat dari Precalculus: sebuah fungsi $f:I\to\mathbb R$ adalah injektif jika

```math
x_1\ne x_2\Longrightarrow f(x_1)\ne f(x_2).
```

Citra $f(I)=\{f(x):x\in I\}$. Jika $f$ injektif, fungsi invers $g:f(I)\to I$ ditentukan dengan

```math
g(f(x))=x\quad(x\in I),\qquad
f(g(y))=y\quad(y\in f(I)).
```

Notasi $g=f^{-1}$ berarti invers fungsional, bukan $1/f$. Misalnya invers $x^3$ adalah $\sqrt[3]x$; resiprokalnya adalah $1/x^3$, fungsi yang sangat berbeda.

Istilah **injektif** berasal dari Latin *iniicere*, memasukkan. Setiap keluaran berasal dari paling banyak satu masukan. **Invers** berasal dari *invertere*, membalik. Secara geometris grafik invers diperoleh dengan menukar pasangan $(x,y)$ menjadi $(y,x)$, yaitu pencerminan terhadap garis $y=x$.

Untuk komposisi dua fungsi injektif dengan domain-kodomain yang cocok,

```math
(f\circ g)^{-1}=g^{-1}\circ f^{-1}.
```

Urutannya terbalik. Kita harus membatalkan operasi yang terakhir dilakukan terlebih dahulu.

### 4.2 Kontinu dan injektif pada interval berarti monoton ketat

**Teorema.** Jika $f$ kontinu dan injektif pada sebuah interval $I$, maka ia naik ketat atau turun ketat.

Bukti dimulai dengan tiga titik $a\lt b\lt c$ dalam $I$. Karena injektif, ketiga nilai berbeda. Kita klaim $f(b)$ pasti berada ketat di antara $f(a)$ dan $f(c)$.

Jika $f(a)\lt f(c)$ tetapi $f(b)\lt f(a)$, maka IVT pada $[b,c]$ memberi titik $t\in(b,c)$ dengan $f(t)=f(a)$, melanggar injektivitas.

Jika $f(b)\gt f(c)$, IVT pada $[a,b]$ memberi titik dengan nilai $f(c)$, juga melanggar injektivitas.

Maka

```math
f(a)\lt f(b)\lt f(c)
```

ketika $f(a)\lt f(c)$. Jika urutan endpoint dibalik, terapkan argumen pada $-f$. Dengan demikian, setiap tiga titik terurut memiliki nilai yang urutannya juga konsisten.

Pilih dua titik sembarang $p\lt q$ pada interval. Jika $f(p)\lt f(q)$, maka dengan menyusun titik $p,q$ bersama sembarang $u\lt v$ dalam urutan naik, dan menerapkan sifat tiga titik pada rangkaian yang bertumpang tindih, seluruh urutan nilai harus searah dengan $f(p)\lt f(q)$. Jadi $f(u)\lt f(v)$. Jika $f(p)\gt f(q)$, seluruh arah turun.

Untuk interval yang hanya terdiri atas satu titik, sifat naik/turun ketat berlaku secara vakum; invers satu titik trivial.

Perhatikan pentingnya interval. Fungsi yang kontinu dan injektif pada domain terpecah belum tentu monoton pada seluruh domain.

### 4.3 Citra interval dan status endpoint

Karena $f$ kontinu, IVT menjamin citra sebuah interval juga interval.

Jika $f$ naik ketat dan $I=[a,b]$, maka

```math
f(I)=[f(a),f(b)].
```

Jika turun ketat, citra $[f(b),f(a)]$.

Jika $I=(a,b)$ dan $f$ naik ketat, definisikan

```math
L=\inf f(I),\qquad U=\sup f(I),
```

dengan $L,U$ boleh tak berhingga sesuai sifat citra.

Setiap $y$ yang ketat di antara kedua batas dapat dijepit oleh dua nilai fungsi. IVT menjamin ia diambil. Tidak ada nilai endpoint berhingga yang dapat diambil, karena selalu ada titik lebih kiri dan lebih kanan yang memberi nilai lebih kecil dan lebih besar. Jadi $f(I)=(L,U)$.

Jika salah satu endpoint domain termasuk, nilai yang bersesuaian juga termasuk pada citra. Jika interval tidak terbatas, gunakan infimum/supremum atau limit ujung yang sesuai; tidak ada masukan real bernama $\infty$ yang dapat ditambahkan.

Contoh: $f(x)=1/x$ pada $(0,2]$ menurun ketat. Nilai terkecil $1/2$ tercapai di $2$, sedangkan keluaran dapat arbitrer besar dekat nol. Citra $[1/2,\infty)$.

Contoh lain: $f(x)=x/(1+|x|)$ pada $\mathbb R$ naik ketat dan kontinu, dengan citra $(-1,1)$. Invers tidak didefinisikan pada $\pm1$.

### 4.4 Invers kontinu melalui pengapitan

**Teorema.** Jika $f$ kontinu dan injektif pada sebuah interval $I$, maka $g=f^{-1}$ kontinu pada citra $J=f(I)$.

Bukti untuk $f$ naik ketat. Ambil $y_0=f(x_0)$, dan toleransi $\varepsilon\gt 0$ untuk keluaran invers, yakni untuk $|g(y)-x_0|$.

Bila $x_0$ titik dalam $I$, pilih $p,q\in I$ dengan

```math
x_0-\varepsilon\lt p\lt x_0\lt q\lt x_0+\varepsilon.
```

Naik ketat memberikan

```math
f(p)\lt f(x_0)\lt f(q).
```

Pilih

```math
\delta=\min\{y_0-f(p),\,f(q)-y_0\}\gt 0.
```

Jika $y\in J$ dan $|y-y_0|\lt \delta$, maka $f(p)\lt y\lt f(q)$. Karena invers juga naik ketat (ini langsung dari urutan dari fungsi asal),

```math
p\lt g(y)\lt q.
```

Akibatnya $|g(y)-x_0|\lt \varepsilon$. Jadi invers kontinu.

Pada endpoint kiri yang termasuk di $I$, hanya diperlukan pembatas dari kanan; dari kiri, masukan invers yang lebih kecil tidak ada di $J$. Demikian pula pada endpoint kanan. Untuk fungsi turun ketat, urutan pertidaksamaan berbalik atau kita gunakan fungsi $-f$.

Inilah bukti pengapitan invers berdasarkan urutan, bukan berdasarkan tampilan gambar yang dicerminkan.

### 4.5 Kontracontoh untuk domain bukan interval

Ambil $I=(0,1)\cup\{2\}$ dan fungsi

```math
f(x)=
\begin{cases}
x,&0\lt x\lt 1,\\
1,&x=2.
\end{cases}
```

Fungsi kontinu relatif terhadap $I$, termasuk di titik terisolasi $2$, dan injektif. Citranya $(0,1]$.

Namun inversnya $g(y)=y$ untuk $0\lt y\lt 1$ dan $g(1)=2$. Ketika $y\to1^-$, limit invers adalah satu, bukan dua.

Jadi asumsi interval pada teorema tidak bisa dibuang sembarangan.

## 5. Turunan fungsi invers: bukti yang tidak melingkar

### 5.1 Rumus dan syaratnya

**Teorema turunan invers.** Misalkan $f$ kontinu dan injektif pada interval $I$, $a$ titik dalam $I$, dan $f$ diferensiabel di $a$ dengan $f'(a)\ne0$. Tuliskan $b=f(a)$ dan $g=f^{-1}$.

Maka $g$ diferensiabel di $b$ dan

```math
\boxed{g'(b)=\frac1{f'(a)}
=\frac1{f'(g(b))}.}
```

Jika endpoint yang termasuk diperiksa, rumus berlaku pada turunan satu sisi yang bersesuaian asalkan turunan $f$ berhingga tidak nol pada sisi itu. Bila $f$ turun, sisi domain fungsi dan sisi domain invers bertukar.

### 5.2 Bukti langsung

Karena $g$ kontinu, bila $h\to0$ dengan $b+h$ dalam domain invers, bilangan

```math
k=g(b+h)-g(b)
```

menuju nol. Jika $h\ne0$, injektivitas memastikan $k\ne0$.

Kita mempunyai

```math
g(b+h)=a+k,
\qquad f(a+k)=b+h.
```

Maka $h=f(a+k)-f(a)$. Hasil bagi selisih invers menjadi

```math
\begin{aligned}
\frac{g(b+h)-g(b)}h
&=\frac{k}{f(a+k)-f(a)}\\
&=\frac1{\dfrac{f(a+k)-f(a)}{k}}.
\end{aligned}
```

Ketika $h\to0$, $k\to0$. Penyebut dalam bentuk resiprokal menuju $f'(a)\ne0$. Hukum limit resiprokal menghasilkan

```math
\lim_{h\to0}\frac{g(b+h)-g(b)}h=\frac1{f'(a)}.
```

Jadi turunan invers ada dan memenuhi rumus.

Mengapa tidak mulai dengan mendiferensiasi $f(g(y))=y$? Jika kita melakukan itu, aturan rantai mengandaikan bahwa $g$ sudah diferensiabel. Padahal yang hendak kita buktikan justru diferensiabilitas $g$. Setelah teorema di atas dibuktikan, identitas rantai

```math
f'(g(y))g'(y)=1
```

dapat digunakan sebagai pemeriksaan atau untuk menghitung turunannya.

### 5.3 Jika turunan fungsi asal nol

Jika $f'(a)=0$, fungsi invers tidak mungkin memiliki turunan real berhingga di $b=f(a)$ (dengan hipotesis kontinuitas dan injektivitas yang sama).

Dari hasil bagi langsung, rasio invers adalah resiprokal dari rasio $f$. Rasio $f$ menuju nol dan tidak bernilai nol ketika $k\ne0$ karena $f$ injektif. Maka nilai mutlak resiprokalnya meningkat tanpa batas. Tidak mungkin ada turunan berhingga.

Contoh paling sederhana adalah $f(x)=x^3$ pada $\mathbb R$. Turunan di nol adalah nol. Invers $g(y)=\sqrt[3]y$ memiliki gradien sekan yang menuju $+\infty$ di nol, seperti telah dihitung sebelumnya.

Sebaliknya, jika rumus turunan fungsi asal tidak ada di suatu titik, kita tidak bisa langsung menyimpulkan bahwa invers juga tidak dapat diturunkan di sana. Contoh $f(x)=\sqrt[3]x$ tidak mempunyai turunan berhingga di nol, tetapi inversnya $x^3$ diferensiabel dengan turunan nol.

### 5.4 Menghitung tanpa rumus eksplisit invers

Misalkan

```math
f(x)=x^5+2x+1.
```

Fungsi ini kontinu dan naik ketat pada seluruh $\mathbb R$ karena

```math
f'(x)=5x^4+2\gt 0.
```

Suku utama memastikan citranya $\mathbb R$. Maka invers ada dan kontinu.

Untuk mencari $g'(4)$, kita tidak perlu menyelesaikan persamaan derajat lima secara umum. Cukup perhatikan $f(1)=4$.

```math
g'(4)=\frac1{f'(1)}
=\frac1{5+2}=\frac17.
```

Untuk keluaran umum $y$, kita dapat menulis

```math
g'(y)=\frac1{5g(y)^4+2}.
```

Ekspresi tersebut lengkap sebagai turunan dalam bentuk fungsi invers, walaupun $g(y)$ belum dinyatakan lewat rumus akar elementer.

### 5.5 Contoh pecahan linear dan cabangnya

Misalkan

```math
f(x)=\frac{2x+1}{x-3},
\qquad x\ne3.
```

Karena determinan koefisien $2(-3)-1=-7\ne0$, persamaan $y=f(x)$ dapat dipecahkan untuk $x$:

```math
y(x-3)=2x+1
\quad\Longrightarrow\quad
x=\frac{3y+1}{y-2}.
```

Jadi $g(y)=(3y+1)/(y-2)$ dengan $y\ne2$.

Walaupun domain asal bukan interval tunggal, kita dapat menerapkan teorema pada masing-masing komponennya. Turunan fungsi asal $-7/(x-3)^2$, tidak pernah nol pada komponennya.

Turunan eksplisit invers

```math
g'(y)=-\frac7{(y-2)^2}
```

cocok dengan $1/f'(g(y))$ sebab $g(y)-3=7/(y-2)$.

Perhatikan bahwa nilai yang dikeluarkan dari domain invers ($y=2$) berbeda dari titik yang dikeluarkan dari domain asal ($x=3$).

## 6. Turunan pangkat rasional dan akar melalui invers

### 6.1 Akar sebagai invers fungsi pangkat

Untuk bilangan bulat $n\ge2$:

- bila $n$ genap, fungsi $p(x)=x^n$ harus dibatasi pada $[0,\infty)$ untuk mendapat akar nonnegatif sebagai invers;
- bila $n$ ganjil, fungsi $p(x)=x^n$ naik ketat pada seluruh $\mathbb R$ dan inversnya $y^{1/n}$ untuk semua real.

Pada titik $a\ne0$, $p'(a)=na^{n-1}\ne0$. Teorema turunan invers memberikan

```math
\frac{d}{dy}y^{1/n}
=\frac1{n(y^{1/n})^{n-1}}
=\frac1n y^{1/n-1},
```

untuk $y\gt 0$, dan juga $y\lt 0$ jika $n$ ganjil.

Contoh untuk $f(x)=\sqrt[5]{x}$ pada $x=-32$: akar kelima $-2$, sehingga

```math
f'(-32)=\frac1{5(-2)^4}=\frac1{80}.
```

Kita telah menghitung turunan akar dari identitas beda pangkat pada bab sebelumnya. Teorema ini menyediakan cara kedua yang lebih umum.

### 6.2 Pangkat rasional, pecahan dalam bentuk sederhana

Tuliskan $r=p/q$ dengan $p$ integer dan $q\gt 0$ integer, dan pecahan disederhanakan.

Untuk $x\gt 0$, definisikan

```math
x^{p/q}=(x^{1/q})^p.
```

Karena turunan akar dan aturan pangkat integer diketahui, aturan rantai memberikan

```math
\begin{aligned}
\frac{d}{dx}x^{p/q}
&=p(x^{1/q})^{p-1}\,
\frac1q x^{1/q-1}\\
&=\frac pq x^{p/q-1}.
\end{aligned}
```

Bagi $q$ ganjil, rumus juga berlaku di $x\lt 0$ karena akar ganjil real tersedia dan turunan akar pada titik itu berhingga. Eksponen $p\lt 0$ menambahkan syarat bahwa basis tidak nol.

Untuk $q$ genap (pecahan sudah disederhanakan), basis negatif tidak diperbolehkan dalam sistem bilangan real. Untuk $p\gt 0$, nol diperbolehkan sebagai nilai fungsi; untuk $p\lt 0$, nol tidak diperbolehkan.

Mengapa perlu menyederhanakan pecahan? Karena $2/6=1/3$. Jika kita membaca $(-8)^{2/6}$ dengan sembarangan sebagai akar keenam dari $(-8)^2$, hasilnya $2$, sementara definisi berpangkat $1/3$ memberi $-2$. Kita memilih definisi konsisten berdasarkan pecahan sederhana dan akar real yang tepat.

### 6.3 Apa yang terjadi di nol?

Misalkan $r=p/q\gt 0$. Nilai $f(0)=0$. Rasio perubahan di nol adalah $h^r/h$ pada sisi domain yang tersedia.

- Bila $r\gt 1$, nilai mutlak rasio adalah $|h|^{r-1}\to0$. Turunan berhingga nol dari sisi yang tersedia, dan dua sisi jika domain mencakup keduanya.
- Bila $r=1$, rasio satu.
- Bila $0\lt r\lt 1$, nilai mutlak rasio menuju tak berhingga. Tidak ada turunan real berhingga.
- Bila $r\lt 0$, fungsi tidak didefinisikan di nol.

Untuk eksponen nol, gunakan fungsi konstan satu dengan konvensi yang telah dinyatakan bila domain mencakup nol; turunannya nol. Jangan menyubstitusikan nol ke bentuk $0\cdot x^{-1}$.

Jika eksponen bukan rasional, definisi pada basis positif akan dibangun melalui eksponensial dan logaritma:

```math
x^r=\exp(r\ln x).
```

Definisi itu dan pembuktian turunannya merupakan materi lanjutan. Memperluas definisi basis negatif ke semua eksponen real tidak sah secara otomatis.

### 6.4 Contoh campuran dan domain

Untuk

```math
F(x)=\frac1{\sqrt[3]{x-2}},
```

domain real adalah $\mathbb R\setminus\{2\}$. Dengan aturan pangkat rasional dan rantai,

```math
F'(x)=-\frac13(x-2)^{-4/3}.
```

Untuk

```math
G(x)=\sqrt{x^2+4},
```

masukan akar selalu positif. Turunannya $x/\sqrt{x^2+4}$ pada seluruh $\mathbb R$.

Untuk

```math
H(x)=\sqrt{x^2-4},
```

domain adalah $(-\infty,-2]\cup[2,\infty)$. Turunannya $x/\sqrt{x^2-4}$ hanya pada $|x|\gt 2$. Pada $x=2$, hasil bagi kanan membesar tanpa batas; pada $x=-2$, hasil bagi kiri juga tidak memiliki limit berhingga.

Perbedaan domain fungsi dan domain turunan merupakan konsekuensi nyata dari definisi, bukan sekadar formalitas.

## 7. Turunan invers trigonometri dan syarat cabang

### 7.1 Cabang utama

Sinus tidak injektif pada seluruh garis real. Untuk mendefinisikan invers, kita memilih cabang utama. Begitu pula kosinus dan tangen.

| Fungsi invers | Cabang fungsi asal (sudut) | Domain fungsi invers |
|---|---|---|
| $\arcsin$ | $[-\pi/2,\pi/2]$ | $[-1,1]$ |
| $\arccos$ | $[0,\pi]$ | $[-1,1]$ |
| $\arctan$ | $(-\pi/2,\pi/2)$ | $\mathbb R$ |

Awalan **arc-** mengingatkan bahwa keluaran adalah sudut yang menentukan busur pada lingkaran satuan. Nilai $\arcsin x$ adalah sudut utama yang sinusnya $x$, bukan nilai $1/\sin x$.

Pada cabang utama, fungsi asal kontinu dan monoton ketat. Jadi inversnya kontinu berkat teorema sebelumnya. Turunan dapat ditentukan di titik tempat turunan fungsi asal tidak nol.

### 7.2 Arcsin

Tuliskan $y=\arcsin x$, berarti $x=\sin y$, dengan $-\pi/2\le y\le\pi/2$.

Untuk $-1\lt x\lt 1$, sudut $y$ berada ketat di dalam cabang, sehingga $\cos y\gt 0$. Teorema turunan invers memberikan

```math
\frac{dy}{dx}=\frac1{\cos y}.
```

Dari $\sin^2y+\cos^2y=1$,

```math
\cos y=\sqrt{1-\sin^2y}=\sqrt{1-x^2}.
```

Akar positif dipilih karena kita tahu sudutnya berada dalam cabang utama. Maka

```math
\boxed{(\arcsin x)'=\frac1{\sqrt{1-x^2}}},
\qquad -1\lt x\lt 1.
```

Di $x=\pm1$, fungsi arcsin terdefinisi tetapi tidak memiliki turunan satu sisi berhingga. Fungsi asal sinus memiliki turunan nol di endpoint sudut $\pm\pi/2$, dan hasil bagi invers menjadi resiprokal dari hasil bagi yang menuju nol.

### 7.3 Arccos

Tuliskan $y=\arccos x$, berarti $x=\cos y$, $0\le y\le\pi$.

Untuk $-1\lt x\lt 1$, $0\lt y\lt \pi$ dan $\sin y\gt 0$. Turunan kosinus di $y$ adalah $-\sin y$, sehingga

```math
\boxed{(\arccos x)'=-\frac1{\sqrt{1-x^2}}},
\qquad -1\lt x\lt 1.
```

Tanda negatif cocok dengan fungsi arccos yang turun ketat.

Sama seperti arcsin, fungsi terdefinisi di kedua endpoint, tetapi tidak memiliki turunan berhingga dari sisi domain.

### 7.4 Arctan

Tuliskan $y=\arctan x$, berarti $x=\tan y$, dengan $-\pi/2\lt y\lt \pi/2$.

Karena turunan tangen $\sec^2 y=1+\tan^2y$,

```math
\boxed{(\arctan x)'=\frac1{1+x^2}}
\qquad(x\in\mathbb R).
```

Tidak ada penyebut nol. Turunannya berhingga positif di setiap bilangan real.

Arctan sendiri terbatas antara $-\pi/2$ dan $\pi/2$ tetapi tetap injektif. Tidak ada kontradiksi: fungsi yang mengambil nilai dalam interval terbatas dapat tetap mengambil tak berhingga banyak nilai berbeda.

### 7.5 Arccot, arcsec, dan arccsc

Konvensi untuk ketiga fungsi ini tidak selalu sama antar buku, jadi kita tetapkan cabang secara eksplisit.

**Arccot.** Pilih invers kotangen pada $(0,\pi)$, sehingga domain arccot seluruh $\mathbb R$ dan hasilnya $(0,\pi)$. Karena turunan kotangen $-\csc^2y=-(1+\cot^2y)$,

```math
(\operatorname{arccot}x)'=-\frac1{1+x^2}.
```

Dengan konvensi ini, $\operatorname{arccot}x=\pi/2-\arctan x$.

**Arcsec.** Pilih invers sekan pada $[0,\pi]\setminus\{\pi/2\}$. Domain inversnya $(-\infty,-1]\cup[1,\infty)$. Untuk $|x|\gt 1$, jika $y=\operatorname{arcsec}x$, maka $\sec y=x$ dan $\tan^2y=x^2-1$.

Pada cabang utama tersebut, $\sec y$ dan $\tan y$ memiliki tanda yang sama. Maka

```math
\sec y\tan y=|x|\sqrt{x^2-1}.
```

Jadi

```math
(\operatorname{arcsec}x)'=
\frac1{|x|\sqrt{x^2-1}}.
```

**Arccsc.** Pilih invers kosekan pada $[-\pi/2,0)\cup(0,\pi/2]$. Domain inversnya $(-\infty,-1]\cup[1,\infty)$. Pada bagian dalam cabang, $\csc y$ dan $\cot y$ mempunyai tanda sama; maka turunan fungsi asal $-\csc y\cot y=-|x|\sqrt{x^2-1}$.

```math
(\operatorname{arccsc}x)'=
-\frac1{|x|\sqrt{x^2-1}}.
```

Kedua rumus terakhir tidak berlaku di $x=\pm1$ sebagai turunan berhingga. Untuk membuktikan kontinuitas dan turunan invers pada domain terpecah ini, kita menggunakan masing-masing cabang interval, bukan menerapkan teorema interval langsung kepada domain yang terpisah.

### 7.6 Cabang lain dapat membalik tanda turunan

Misalkan kita ingin membalik fungsi sinus pada interval naik $[2k\pi-\pi/2,2k\pi+\pi/2]$. Inversnya

```math
g(x)=2k\pi+\arcsin x.
```

Turunannya sama dengan fungsi arcsin utama pada $-1\lt x\lt 1$.

Sebaliknya, pada interval turun $[\pi/2+2k\pi,3\pi/2+2k\pi]$, inversnya

```math
h(x)=\pi+2k\pi-\arcsin x,
```

dan turunannya $-1/\sqrt{1-x^2}$.

Jadi sekadar mengetahui $y$ adalah "sudut dengan sinus $x$" tidak cukup untuk menentukan turunan. Kita harus tahu cabang yang dipilih.

Panjang maksimum interval tempat sinus bisa injektif ialah $\pi$. Karena sinus naik atau turun dari satu ekstrem ke ekstrem bertetangga selama jarak $\pi$, interval tersebut memang bisa dipilih. Jika interval memiliki panjang lebih besar dari $\pi$, salah satu ekstrem berada di interior. Titik-titik di kiri dan kanan ekstrem yang berjarak sama memberikan nilai sinus sama. Maka injektivitas gagal.

Argumen ini juga menunjukkan mengapa endpoint ekstrem boleh disertakan untuk keberadaan invers, walaupun turunan invers di endpoint tersebut tidak berhingga.

### 7.7 Perbedaan komposisi kiri dan kanan

Kita selalu mempunyai

```math
\sin(\arcsin x)=x,\qquad -1\le x\le1.
```

Namun $\arcsin(\sin x)=x$ hanya jika $x$ berada pada cabang utama $[-\pi/2,\pi/2]$. Sebagai contoh,

```math
\arcsin(\sin(5\pi/6))=\arcsin(1/2)=\pi/6.
```

Untuk $0\le x\le\pi$,

```math
\arcsin(\cos x)=\frac\pi2-x,
```

karena $\pi/2-x$ berada di cabang utama arcsin. Untuk $-\pi/2\le x\le\pi/2$,

```math
\arccos(\sin x)=\frac\pi2-x.
```

Di luar interval tersebut, ekspresi harus disesuaikan agar hasil tetap berada pada citra cabang utama.

Sebagai contoh lebih lanjut, kita dapat menulis

```math
\sin(\arctan x)=\frac{x}{\sqrt{1+x^2}},
\qquad
\cos(\arctan x)=\frac1{\sqrt{1+x^2}}.
```

Buktinya: jika $y=\arctan x$, $\tan y=x$, dan $\cos y\gt 0$. Dari $\sec^2y=1+x^2$ kita mendapatkan kosinus positifnya, lalu sinus adalah $x\cos y$.

### 7.8 Identitas penjumlahan invers dan batasnya

Dari identitas tangen,

```math
\tan(u+v)=\frac{\tan u+\tan v}{1-\tan u\tan v}
```

asalkan tangen yang terlibat terdefinisi dan penyebut tidak nol.

Dengan $u=\arctan x$, $v=\arctan y$, jika $xy\lt 1$, maka

```math
\arctan x+\arctan y
=\arctan\left(\frac{x+y}{1-xy}\right).
```

Alasannya, $\cos(u+v)=\cos u\cos v(1-xy)\gt 0$. Karena $u+v\in(-\pi,\pi)$, nilai ini berada dalam $(-\pi/2,\pi/2)$ ketika kosinus positif.

Bila $xy=1$, jumlah sudut adalah $\pi/2$ atau $-\pi/2$ menurut tanda $x,y$; penyebut pecahan nol sehingga identitas pecahan tidak dipakai.

Bila $xy\gt 1$, kedua bilangan bertanda sama dan jumlah sudut berada di luar cabang utama. Jika $x,y\gt 0$, kita perlu menambahkan $\pi$ pada nilai arctan dari pecahan. Jika keduanya negatif, kurangi $\pi$.

Untuk arcsin, identitas penjumlahan sinus menghasilkan

```math
\sin(u+v)=x\sqrt{1-y^2}+y\sqrt{1-x^2},
\qquad
u=\arcsin x,\quad v=\arcsin y.
```

Maka $\arcsin$ dari ruas kanan sama dengan $u+v$ **jika** $u+v\in[-\pi/2,\pi/2]$. Tanpa syarat ini, operasi mengambil arcsin hanya memberikan sudut utama dengan sinus yang sama, bukan otomatis jumlah sudut semula.

### 7.9 Contoh campuran dan titik yang memerlukan perhatian

Untuk

```math
F(x)=\arctan(\sqrt x),
```

domain $[0,\infty)$. Pada $x\gt 0$, aturan rantai memberi

```math
F'(x)=\frac1{2\sqrt x(1+x)}.
```

Di $x=0$, rumus tidak boleh dipakai. Dari $\arctan z/z\to1$ ketika $z\to0$ (karena turunan arctan di nol adalah satu),

```math
\frac{\arctan\sqrt h}{h}
=\frac{\arctan\sqrt h}{\sqrt h}\frac1{\sqrt h}
\to+\infty
\quad(h\to0^+).
```

Jadi turunan kanan berhingga tidak ada.

Untuk

```math
G(x)=\arcsin\left(\frac1{\sqrt{1+x^2}}\right),
```

seluruh real berada pada domain fungsi. Ketika $x\ne0$, aturan rantai memberi

```math
G'(x)
=\frac{-x}{(1+x^2)^{3/2}}
\frac1{\sqrt{1-\frac1{1+x^2}}}
=-\frac{x}{|x|(1+x^2)}.
```

Mengapa muncul $|x|$? Karena $\sqrt{x^2}=|x|$. Ini bukan $x$ pada seluruh real.

Pada $x=0$, aturan rantai dengan turunan arcsin tidak dapat digunakan. Namun dengan identitas cabang,

```math
G(x)=\frac\pi2-\arctan|x|.
```

Rasio selisih di nol menuju $-1$ dari kanan dan $1$ dari kiri. Jadi fungsi tidak diferensiabel di nol.

Sebaliknya, menggabungkan fungsi luar yang tidak diferensiabel dengan fungsi dalam yang sangat datar dapat menghasilkan komposisi diferensiabel. Contoh $\arcsin(1-x^4)$ dekat nol. Untuk membuktikan turunan di nol tanpa aturan rantai, tulis $u=\pi/2-\arcsin(1-x^4)$, sehingga $u\to0^+$ dan $\cos u=1-x^4$. Karena $(1-\cos u)/u^2\to1/2$,

```math
\frac{x^4}{u^2}\to\frac12
\quad\Longrightarrow\quad
\frac{u}{|x|}\to0.
```

Penjelasan langkah terakhir: $u^2/x^4\to2$, sehingga $u/|x|^2\to\sqrt2$ dan kalikan dengan $|x|\to0$. Dengan demikian hasil bagi selisih $-u/x$ menuju nol. Komposisi mempunyai turunan nol di titik itu.

Ini memperlihatkan bahwa jika syarat aturan rantai tidak berlaku, kita tidak boleh langsung menyatakan komposisi tidak diferensiabel. Yang hilang adalah jaminan rumus, bukan otomatis keberadaan turunan.

## 8. Latihan bertahap

### A. Limit dan turunan trig

1. Dari $\sin h\lt h\lt \tan h$ bagi $0\lt h\lt \pi/2$, turunkan pengapitan untuk $\sin h/h$ dan jelaskan pendekatan dari kiri.
2. Hitung $\lim_{h\to0}\sin(5h)/h$.
3. Hitung $\lim_{h\to0}(1-\cos(3h))/h^2$.
4. Buktikan turunan sinus dari identitas selisih dua sinus.
5. Buktikan turunan kosinus dari identitas penjumlahan.
6. Hitung turunan $f(x)=\sin(\pi x/180)$ pada $x=60$.
7. Hitung turunan $g(x)=\cos(\pi x/180)$ pada $x=30$.
8. Hitung $\lim_{x\to\infty}x\sin(4/x)$.
9. Buktikan $\lim_{x\to0}\sin(\pi x/180)/x=\pi/180$.
10. Jelaskan mengapa aturan l'Hôpital belum boleh dipakai untuk membuktikan limit dasar $\sin h/h$ dalam jalur pembuktian kita.

### B. Empat fungsi trig lainnya dan rantai

11. Buktikan turunan tangen dari aturan hasil bagi.
12. Buktikan turunan kotangen dan nyatakan domainnya.
13. Buktikan turunan sekan dan kosekan.
14. Hitung turunan $f(x)=\tan(3x-2)$ dan domainnya.
15. Hitung turunan $g(x)=\sec^2(2x)$ dan domainnya.
16. Hitung turunan $h(x)=\cot(x^2+1)$ dan nyatakan titik yang perlu dikeluarkan.
17. Hitung turunan $f(x)=\sin^3(2x)$.
18. Hitung turunan $g(x)=\cos(2x)^3$ (pangkat tiga di luar kosinus); bandingkan dengan $\cos(8x^3)$.
19. Hitung turunan $y=\sqrt{2+\tan^2x}$ dengan domain.
20. Untuk $x\in(-\pi/2,\pi/2)$, buktikan tangen naik ketat menggunakan turunannya dan MVT.

### C. Gelombang dan persamaan harmonik

21. Hitung turunan ke-29 sinus dan turunan ke-14 kosinus.
22. Hitung $y',y''$ untuk $y(t)=4\cos(3t+\pi/3)$. Tentukan amplitudo, periode dan frekuensi biasa.
23. Untuk $y(t)=2\sin(2\pi t)$ meter, hitung posisi, kecepatan dan percepatan pada $t=1/4$ detik.
24. Tunjukkan bahwa $y=3\cos(5t)-2\sin(5t)$ memenuhi $y''+25y=0$.
25. Buktikan bahwa jika $u''+9u=0$ dan $u(0)=u'(0)=0$, maka $u=0$ pada interval domain.
26. Selesaikan $y''+4y=0$ dengan $y(0)=5$, $y'(0)=-6$.
27. Selesaikan $y''=0$ dengan $y(0)=2$, $y'(0)=-1$.
28. Nyatakan $5\cos x+12\sin x$ sebagai $R\cos(x-\phi)$ dengan syarat fase yang tepat.
29. Gunakan karakterisasi persamaan $y''+y=0$ untuk memperoleh identitas $\cos(x+c)$.
30. Untuk $y(t)=7\sin(0\cdot t+\phi)$, jelaskan status periode terkecil dan turunannya.

### D. Kontinuitas dan turunan invers

31. Buktikan bahwa invers $f(x)=x^3+1$ pada seluruh real ada dan tentukan rumusnya.
32. Tentukan citra dan domain invers $f(x)=x^2$ pada $[-3,0]$; tuliskan inversnya.
33. Tentukan citra $f(x)=1/(x-1)$ pada $(1,4]$ dan monotoni invers.
34. Buat contoh fungsi kontinu dan injektif pada domain bukan interval tetapi invers tidak kontinu.
35. Buktikan bahwa untuk fungsi kontinu injektif pada interval, nilai fungsi di antara tiga titik terurut berada di antara nilai fungsi kedua endpoint.
36. Jelaskan pilihan $\delta$ dalam bukti kontinuitas invers untuk fungsi naik ketat di titik dalam.
37. Jika $f(x)=x^3+4x$ dan $g=f^{-1}$, cari $g'(5)$ tanpa mencari rumus aljabar invers.
38. Untuk $f(x)=3x-7$, temukan turunan invers melalui rumus langsung dan melalui teorema.
39. Buktikan bahwa invers $f(x)=x^5$ tidak memiliki turunan berhingga di nol.
40. Tentukan turunan invers $f(x)=x^2$ pada cabang $[0,\infty)$, termasuk status endpoint.
41. Tentukan invers $f(x)=(4x+3)/(x-2)$ dan turunan invers pada domain.
42. Jelaskan mengapa mendiferensiasi $f(g(y))=y$ saja bukan bukti keberadaan turunan $g$.

### E. Pangkat rasional

43. Hitung turunan $x^{1/7}$ di $x=-128$.
44. Hitung turunan $x^{5/3}$ di $x=-8$.
45. Hitung turunan $x^{-2/5}$ di $x=-32$.
46. Tentukan domain fungsi dan domain turunan $\sqrt[4]{x-3}$.
47. Apakah fungsi $x^{7/3}$ diferensiabel di nol? Buktikan dari definisi.
48. Apakah fungsi $x^{2/3}$ diferensiabel di nol? Periksa kedua sisi.
49. Jelaskan mengapa $(-27)^{2/6}$ harus dibaca sesuai definisi pecahan sederhana, dan hitung nilainya.
50. Hitung turunan $f(x)=(x^2+1)^{-3/2}$.

### F. Invers trigonometri dan komposisi

51. Hitung $\frac{d}{dx}\arcsin(2x)$ dan domain turunan.
52. Hitung $\frac{d}{dx}\arccos(x^2)$ pada domain tempat rumus rantai sah; jelaskan endpoint.
53. Hitung turunan $\arctan(3x^2+2)$.
54. Hitung turunan arcsec dan arccsc di $x=-2$ dengan cabang utama yang dipakai bab ini.
55. Tentukan $\arcsin(\sin(7\pi/6))$ dan $\arccos(\cos(5\pi/3))$.
56. Tentukan $\sin(\arctan(-3))$ dan $\cos(\arctan(-3))$.
57. Tentukan $\arctan 2+\arctan 3$ dalam bentuk arctan dari bilangan rasional dengan koreksi cabang.
58. Tentukan $\arcsin(1/2)+\arcsin(\sqrt3/2)$ dan periksa apakah identitas penjumlahan dari bagian 7.8 sah.
59. Hitung turunan $f(x)=\arctan(\arcsin x)$ dan domain.
60. Hitung turunan $f(x)=\arcsin(1/\sqrt{1+x^2})$ untuk $x\ne0$ dan buktikan status turunan di nol.

## 9. Pembahasan latihan

1. Dari $\sin h\lt h$, rasio kurang dari satu. Dari $h\lt \tan h=\sin h/\cos h$, rasio lebih besar dari $\cos h$. Karena $\cos h\to1$, limit kanan satu. Fungsi rasio genap, sehingga limit kiri sama.
2. $\sin(5h)/h=5[\sin(5h)/(5h)]\to5$.
3. $(1-\cos3h)/h^2=9[(1-\cos3h)/(3h)^2]\to9/2$.
4. Hasil bagi $2\cos(x+h/2)\sin(h/2)/h=\cos(x+h/2)[\sin(h/2)/(h/2)]$. Limitnya $\cos x$.
5. Hasil bagi $\cos x(\cos h-1)/h-\sin x\sin h/h$. Limit $-\sin x$.
6. Turunan $(\pi/180)\cos(\pi x/180)$; di $60$ nilainya $\pi/360$.
7. Turunan $-(\pi/180)\sin(\pi x/180)$; di $30$ nilainya $-\pi/360$.
8. Tulis $x\sin(4/x)=4[\sin(4/x)/(4/x)]\to4$.
9. Substitusi $u=\pi x/180$. Rasio menjadi $(\pi/180)(\sin u/u)\to\pi/180$.
10. Aturan l'Hôpital memerlukan turunan pembilang, yaitu turunan sinus, yang sedang hendak dibuktikan dengan limit ini. Memakainya akan mengasumsikan hasil yang hendak dibuktikan.
11. Aturan hasil bagi memberikan $(\cos^2x+\sin^2x)/\cos^2x=\sec^2x$, pada $\cos x\ne0$.
12. Pembilang turunan $-\sin^2x-\cos^2x=-1$, penyebut $\sin^2x$. Hasil $-\csc^2x$, dengan $x\ne k\pi$.
13. $(1/\cos x)'=\sin x/\cos^2x=\sec x\tan x$ dan $(1/\sin x)'=-\cos x/\sin^2x=-\csc x\cot x$, masing-masing pada domain asal.
14. $3\sec^2(3x-2)$; domain $3x-2\ne\pi/2+k\pi$, atau $x\ne(2+\pi/2+k\pi)/3$.
15. $4\sec^2(2x)\tan(2x)$; domain $2x\ne\pi/2+k\pi$.
16. $-2x\csc^2(x^2+1)$; keluarkan titik yang memenuhi $x^2+1=k\pi$, yakni $x=\pm\sqrt{k\pi-1}$ bagi integer $k\ge1$.
17. $6\sin^2(2x)\cos(2x)$.
18. $-6\cos^2(2x)\sin(2x)$. Fungsi pembanding $\cos(8x^3)$ memiliki turunan $-24x^2\sin(8x^3)$.
19. $\tan x\sec^2x/\sqrt{2+\tan^2x}$; domain $x\ne\pi/2+k\pi$.
20. Pada interval tersebut, $\sec^2x\gt 0$. MVT untuk sembarang $u\lt v$ dalam interval memberi $\tan v-\tan u=\sec^2(c)(v-u)\gt 0$.
21. $29\equiv1\pmod4$, turunan sinus $\cos x$. $14\equiv2\pmod4$, turunan kosinus $-\cos x$.
22. $y'=-12\sin(3t+\pi/3)$, $y''=-36\cos(3t+\pi/3)$. Amplitudo empat, periode $2\pi/3$, frekuensi $3/(2\pi)$.
23. Posisi $2\sin(\pi/2)=2$ m. Kecepatan $4\pi\cos(\pi/2)=0$. Percepatan $-8\pi^2\sin(\pi/2)=-8\pi^2$ m/s².
24. Diferensiasi dua kali memberi $y''=-75\cos(5t)+50\sin(5t)=-25y$, sehingga identitas berlaku.
25. $E=u'^2+9u^2$ memiliki turunan $2u'(u''+9u)=0$. Karena $E(0)=0$ dan interval terhubung, MVT memberi $E=0$. Kedua kuadrat nonnegatif sehingga $u=0$.
26. $\omega=2$. Solusi $5\cos(2t)-3\sin(2t)$. Nilai awal lima, turunan awal $-6$, dan turunan kedua $-4$ kali fungsi. Keunikan dari argumen energi.
27. $y''=0$ memaksa $y'$ konstan dengan nilai $-1$. Maka $y=2-t$.
28. $R=\sqrt{25+144}=13$. Pilih $\phi$ sehingga $\cos\phi=5/13,\sin\phi=12/13$, misalnya sudut di kuadran pertama. Identitas kosinus memberi hasil.
29. $F(x)=\cos(x+c)$ memenuhi $F''+F=0$ serta $F(0)=\cos c$, $F'(0)=-\sin c$. Karakterisasi memberi $\cos x\cos c-\sin x\sin c$.
30. Fungsi konstan $7\sin\phi$. Turunan nol. Semua bilangan positif merupakan periode, sehingga periode positif terkecil tidak ada.
31. $x^3+1$ kontinu naik ketat dan mengambil seluruh real; invers $g(y)=\sqrt[3]{y-1}$.
32. $x^2$ turun ketat pada $[-3,0]$, citra $[0,9]$. Invers $-\sqrt y$ pada $[0,9]$.
33. Fungsi menurun ketat. Ketika $x\to1^+$, nilai menuju $+\infty$, sedangkan $f(4)=1/3$. Citra dan domain invers $[1/3,\infty)$; invers menurun.
34. Gunakan $f(x)=x$ pada $(-1,0)$ dan $f(1)=0$ pada domain $(-1,0)\cup\{1\}$. Fungsi injektif dan kontinu relatif, tetapi invers di nol bernilai satu, sedangkan limit dari kiri nol.
35. Misalkan $a\lt b\lt c$ dan $f(a)\lt f(c)$. Jika $f(b)\lt f(a)$, IVT pada $[b,c]$ memberi prapeta tambahan dari $f(a)$. Jika $f(b)\gt f(c)$, IVT pada $[a,b]$ memberi prapeta tambahan dari $f(c)$. Keduanya mustahil; kesamaan pun melanggar injektivitas. Jadi $f(a)\lt f(b)\lt f(c)$. Urutan terbalik dibuktikan dengan $-f$.
36. Untuk toleransi $\varepsilon$, pilih $p,q$ dalam interval dengan $x_0-\varepsilon\lt p\lt x_0\lt q\lt x_0+\varepsilon$. Pilih $\delta=\min\{f(x_0)-f(p),f(q)-f(x_0)\}\gt 0$. Masukan invers yang berjarak kurang dari $\delta$ dari $f(x_0)$ berada di antara $f(p)$ dan $f(q)$, sehingga hasil invers di antara $p,q$ dan berada dalam toleransi.
37. $f(1)=5$ dan $f'(1)=3+4=7$. Fungsi naik pada seluruh real, sehingga $g'(5)=1/7$.
38. Invers $g(y)=(y+7)/3$ memiliki turunan $1/3$. Teorema juga memberi $g'(y)=1/f'(g(y))=1/3$.
39. $f'(0)=0$ dan $f$ kontinu injektif. Rasio invers di nol adalah $h^{1/5}/h$ dengan besar $|h|^{-4/5}$, yang membesar tanpa batas. Tidak ada turunan berhingga.
40. Invers $\sqrt y$, domain $[0,\infty)$. Turunan $1/(2\sqrt y)$ bagi $y\gt 0$. Di $0$ hasil bagi kanan $1/\sqrt h$ divergen.
41. $y(x-2)=4x+3$ memberi $x=(2y+3)/(y-4)$, domain $y\ne4$. Turunan melalui aturan hasil bagi $[2(y-4)-(2y+3)]/(y-4)^2=-11/(y-4)^2$. Untuk memakai teorema invers, tangani setiap cabang interval secara terpisah.
42. Aturan rantai mensyaratkan $g$ diferensiabel. Menggunakannya untuk membuktikan diferensiabilitas $g$ mengasumsikan kesimpulan. Bukti yang sah memakai hasil bagi invers, kontinuitas invers, dan turunan asal tidak nol.
43. Akar ketujuh $-128$ adalah $-2$. Turunan invers pangkat tujuh $1/(7(-2)^6)=1/448$.
44. $(5/3)x^{2/3}$; pada $x=-8$ akar kubik $-2$, sehingga $(5/3)\cdot4=20/3$.
45. Turunan $(-2/5)x^{-7/5}$. Akar kelima $-32$ adalah $-2$, maka $x^{-7/5}=(-2)^{-7}=-1/128$. Hasil $( -2/5)(-1/128)=1/320$.
46. Domain $[3,\infty)$. Turunan $(1/4)(x-3)^{-3/4}$ bagi $x\gt 3$. Di $3$ hasil bagi kanan divergen; domain turunan $(3,\infty)$.
47. Karena $x^{7/3}$ didefinisikan melalui akar kubik pada seluruh real, hasil bagi di nol adalah $h^{7/3}/h=(\sqrt[3]h)^4\to0$, sehingga turunan nol.
48. Untuk $h\gt 0$, hasil bagi $h^{-1/3}\to+\infty$; untuk $h\lt 0$ hasil bagi negatif dengan besar $|h|^{-1/3}\to\infty$. Tidak ada turunan berhingga di nol.
49. $2/6=1/3$, maka menurut definisi akar pangkat real yang konsisten, nilainya $\sqrt[3]{-27}=-3$. Mengambil akar keenam dari kuadrat menghasilkan $3$, sebuah operasi lain yang tidak identik pada basis negatif.
50. $-\frac32(x^2+1)^{-5/2}\cdot2x=-3x/(x^2+1)^{5/2}$ pada seluruh real.
51. Turunan $2/\sqrt{1-4x^2}$ bagi $|x|\lt 1/2$. Fungsi asal menerima $|x|\le1/2$, tetapi endpoint tidak berhingga.
52. Pada $|x|\lt 1$, turunan $-2x/\sqrt{1-x^4}$. Fungsi asal terdefinisi pada $[-1,1]$. Di $x=\pm1$, perubahan masukan fungsi dalam $x^2$ terhadap $x$ memiliki turunan tak nol, sehingga hasil bagi komposisi membesar tanpa batas karena turunan satu sisi arccos di satu tak berhingga. Tidak ada turunan berhingga di endpoint.
53. $6x/[1+(3x^2+2)^2]$ pada seluruh real.
54. Arcsec: $1/(2\sqrt3)$. Arccsc: $-1/(2\sqrt3)$. Faktor $|x|=2$, bukan $-2$.
55. $\sin(7\pi/6)=-1/2$, maka arcsin $=-\pi/6$. $\cos(5\pi/3)=1/2$, maka arccos $=\pi/3$.
56. $\sin(\arctan(-3))=-3/\sqrt{10}$ dan $\cos(\arctan(-3))=1/\sqrt{10}$.
57. $xy=6\gt 1$ dan keduanya positif. Jumlahnya $\pi+\arctan[(2+3)/(1-6)]=\pi+\arctan(-1)=3\pi/4$.
58. Jumlah $\pi/6+\pi/3=\pi/2$, masih berada di endpoint cabang utama. Argumen arcsin dari identitas adalah $(1/2)(1/2)+(\sqrt3/2)(\sqrt3/2)=1$, sehingga hasil benar $\arcsin1=\pi/2$.
59. Pada $|x|\lt 1$,

```math
f'(x)=\frac1{[1+(\arcsin x)^2]\sqrt{1-x^2}}.
```

Domain fungsi $[-1,1]$, domain turunan $(-1,1)$. Di endpoint, turunan arctan terhadap sudut keluaran arcsin berhingga positif, sehingga hasil bagi komposisi tetap divergen (dengan mengambil limit faktor hasil bagi), tidak memiliki turunan berhingga.

60. Untuk $x\ne0$, $f'(x)=-x/[|x|(1+x^2)]$. Gunakan identitas $f(x)=\pi/2-\arctan|x|$. Turunan kanan di nol $-1$, kiri $1$. Jadi titik nol tidak diferensiabel meskipun fungsi kontinu.

## 10. Evaluasi mandiri Bab 6.1 A

Tiap soal bernilai empat poin. Periksa cabang dan domain terlebih dahulu; pada bukti, pastikan alasan pembatas penting dicantumkan.

1. Buktikan limit $\sin h/h\to1$ melalui geometri, kemudian gunakan identitas penjumlahan untuk membuktikan $(\sin x)'=\cos x$ dan $(\cos x)'=-\sin x$.
2. Hitung $\frac d{dx}\sqrt{1+\tan^2(2x)}$. Jelaskan mengapa penyederhanaan menjadi $\sec(2x)$ tidak sah pada seluruh domain.
3. Suatu osilator mengikuti $y(t)=2\cos(6t)+3\sin(6t)$. Buktikan persamaan diferensialnya, tentukan $y(0),y'(0)$ dan periode terkecil.
4. Buktikan dengan argumen energi bahwa solusi dua kali diferensiabel dari $y''+16y=0$ dengan $y(0)=0$, $y'(0)=4$ adalah unik dan berikan solusinya.
5. Buktikan bahwa fungsi kontinu injektif pada interval naik ketat atau turun ketat, kemudian jelaskan pengapitan untuk membuktikan kontinuitas invers di titik dalam.
6. Buktikan teorema turunan invers secara langsung dari hasil bagi selisih, tanpa mengasumsikan invers sudah diferensiabel. Gunakan untuk mencari turunan invers $f(x)=x^7+5x$ di keluaran $6$.
7. Hitung turunan $x^{-3/5}$ pada $x=-32$ dan jelaskan domain realnya. Tunjukkan perilaku di nol.
8. Turunkan rumus arcsin, arccos, dan arctan dari turunan fungsi asal dan cabang utamanya. Jelaskan mengapa arcsin tidak mempunyai turunan berhingga di endpoint.
9. Hitung $\arctan(-2)+\arctan(-3)$ dengan koreksi cabang. Hitung pula $\arcsin(\sin(3\pi/4))$.
10. Untuk $f(x)=\arcsin(1-x^4)$ pada domain realnya, temukan domain fungsi, turunan pada titik tempat aturan rantai berlaku, dan buktikan dari definisi turunan di nol ada meskipun turunan fungsi luar di satu tidak berhingga.

## 11. Kunci evaluasi

1. Pada $0\lt h\lt \pi/2$, luas segitiga dalam, juring, dan segitiga luar memberi $\sin h\lt h\lt \tan h$. Susun menjadi $\cos h\lt \sin h/h\lt 1$, sehingga limit kanan satu dan karena genap, limit kiri sama. Identitas $1-\cos h=2\sin^2(h/2)$ memberi $(1-\cos h)/h\to0$. Gunakan identitas penjumlahan untuk menyederhanakan hasil bagi kedua fungsi. Untuk sinus, hasil bagi sama dengan $\sin x(\cos h-1)/h+\cos x\sin h/h$, menuju $\cos x$. Untuk kosinus, hasil bagi $\cos x(\cos h-1)/h-\sin x\sin h/h$, menuju $-\sin x$.

2. Domain $\cos(2x)\ne0$. Turunan dari aturan rantai

```math
\frac{2\tan(2x)\sec^2(2x)}{\sqrt{1+\tan^2(2x)}}.
```

Karena $1+\tan^2(2x)=\sec^2(2x)$, akar tersebut sama dengan $|\sec(2x)|$, bukan selalu $\sec(2x)$. Hasil bisa ditulis $2\tan(2x)|\sec(2x)|$.

3. $y'=-12\sin(6t)+18\cos(6t)$, $y''=-72\cos(6t)-108\sin(6t)=-36y$. Jadi $y''+36y=0$. $y(0)=2$, $y'(0)=18$. Karena amplitudo $\sqrt{13}\gt 0$ dan $\omega=6$, periode $\pi/3$.

4. Kandidat $y(t)=\sin(4t)$ memenuhi persamaan, $y(0)=0$, $y'(0)=4$. Jika ada solusi lain, selisih $u$ memenuhi $u''+16u=0$ dan kondisi awal nol. Besaran $u'^2+16u^2$ memiliki turunan nol, sehingga konstan nol. Maka $u=0$. Solusi unik adalah $\sin(4t)$.

5. Untuk tiga titik $a\lt b\lt c$, jika nilai tengah tidak berada di antara kedua endpoint, IVT pada salah satu subinterval memberi prapeta tambahan suatu endpoint, kontradiksi dengan injektivitas. Sifat ini memaksa urutan nilai konsisten untuk setiap koleksi titik terurut, sehingga fungsi naik atau turun ketat. Untuk kasus naik, ambil titik $p\lt x_0\lt q$ dalam jarak $\varepsilon$ dari $x_0$. Nilai $f(p)\lt f(x_0)\lt f(q)$. Pilih $\delta$ minimum selisih positif terhadap kedua batas keluaran. Setiap $y$ dalam domain invers yang memenuhi $|y-f(x_0)|\lt \delta$ mempunyai $p\lt f^{-1}(y)\lt q$, sehingga invers kontinu. Kasus turun sama melalui pembalikan urutan.

6. Untuk $b=f(a)$ dan $k=g(b+h)-a$, kontinuitas $g$ memastikan $k\to0$. Injektivitas memastikan $k\ne0$ jika $h\ne0$, dan $h=f(a+k)-f(a)$. Hasil bagi invers adalah resiprokal dari hasil bagi $f$ pada $a$; karena limit penyebut $f'(a)\ne0$, limit invers ada dan sama dengan $1/f'(a)$. Pada $f(x)=x^7+5x$, $f(1)=6$, $f'(1)=7+5=12$. Karena fungsi naik ketat dan mencakup seluruh real, turunan invers di $6$ adalah $1/12$.

7. Pecahan $-3/5$ sederhana dengan penyebut ganjil. Domain $\mathbb R\setminus\{0\}$. Turunan $(-3/5)x^{-8/5}$. Akar kelima $-32$ adalah $-2$, sehingga nilai turunan $(-3/5)(-2)^{-8}=-3/1280$. Fungsi asal tidak terdefinisi pada nol; karenanya tidak ada turunan di sana. Nilai fungsi membesar tanpa batas dalam nilai mutlak ketika mendekati nol.

8. Untuk $y=\arcsin x$, $\sin y=x$ dan $\cos y=\sqrt{1-x^2}\gt 0$ bagi $|x|\lt 1$. Maka turunan $1/\sqrt{1-x^2}$. Untuk $y=\arccos x$, $\cos y=x$ dan $\sin y=\sqrt{1-x^2}\gt 0$ dalam cabang; turunan $-1/\sqrt{1-x^2}$. Untuk $y=\arctan x$, $\tan y=x$ dan $\sec^2y=1+x^2$, sehingga turunan $1/(1+x^2)$. Pada endpoint arcsin, turunan sinus pada sudut bersangkutan nol. Hasil bagi invers memiliki besar yang divergen ketika mendekat dari sisi domain, jadi tidak ada turunan berhingga.

9. Karena hasil kali kedua masukan $6\gt 1$ dan tandanya negatif, jumlah berada di $(-\pi,-\pi/2)$. Pecahan $(x+y)/(1-xy)=(-5)/(-5)=1$. Maka jumlah $\arctan1-\pi=-3\pi/4$. Arcsin dari $\sin(3\pi/4)=\sqrt2/2$ adalah $\pi/4$.

10. Syarat $-1\le1-x^4\le1$ memberi $|x|\le2^{1/4}$. Pada $0\lt |x|\lt 2^{1/4}$, aturan rantai memberi

```math
f'(x)=\frac{-4x^3}{\sqrt{1-(1-x^4)^2}}
=\frac{-4x}{\sqrt{2-x^4}},
```

karena $\sqrt{x^4}=x^2$ dan $x\ne0$. Di nol, ambil $u=\pi/2-f(x)\ge0$, sehingga $u\to0$ dan $x^4=1-\cos u$. Dari limit $(1-\cos u)/u^2\to1/2$, diperoleh $u/|x|^2\to\sqrt2$. Maka

```math
\left|\frac{f(x)-f(0)}x\right|
=\frac{u}{|x|}=\frac{u}{|x|^2}|x|\to0.
```

Jadi $f'(0)=0$. Pada kedua endpoint luar $|x|=2^{1/4}$, fungsi dalam memiliki turunan tak nol, sedangkan arcsin tidak memiliki turunan berhingga di $-1$. Hasil bagi satu sisi divergen, sehingga tidak ada turunan berhingga di endpoint.

**Gerbang penguasaan:** target minimal 32 dari 40 poin. Soal 1–2 menguji fondasi radian, turunan dan domain. Soal 3–4 menguji tingkat tinggi dan karakterisasi harmonik. Soal 5–7 menguji teorema invers dan eksponen. Soal 8–10 menguji cabang invers dan situasi khusus ketika hipotesis aturan rantai gagal.

## 12. Atribusi dan batas pembahasan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 12 hlm. cetak 230–243 (PDF 249–262) dibaca penuh, landasan injektivitas, monotoni, citra, kontinuitas invers, bukti turunan invers, akar dan pangkat rasional. Bab 15 hlm. cetak 303–323 (PDF 322–342) dibaca penuh; khususnya definisi trig, turunan, identitas harmonik dan keunikan, invers trig, serta Problem 27 hlm. 320–321 tentang pengapitan geometri. Jalur integral juring hlm. 305–307 dan jalur integral invers/arc length hlm. 315 serta Problems 28–29 hlm. 321 tidak diklaim selesai: pembuktian juring dibawa ke pembahasan FTC, sedangkan panjang busur dan integral tak wajar ke pembahasan yang relevan. Keluarga latihan l'Hôpital, grafik ekstrem, integral trig, Fourier, dan masalah persamaan diferensial lanjut dibahas dalam bab domain terkait. Bab 18 hlm. 339–362 merupakan referensi untuk turunan eksponensial/logaritma berikutnya, bukan penutupan pada bab ini.
- **R3:** Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy*, 1998. Bab IV hlm. cetak 51–58 (PDF 58–65), Bab XIII hlm. 147–149 (PDF 154–156), Bab XV hlm. 175–183 (PDF 182–190) dibaca langsung. Landasan aturan pangkat, metode invers, turunan trig dan campuran, serta fase, frekuensi dan turunan harmonik. Manipulasi melalui infinitesimal diganti argumen limit dan aturan rantai yang sah. Turunan log trig/eksponensial trig dan fungsi hiperbolik dari Bab XV diteruskan setelah fondasi eksponensial-logaritma.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab VI hlm. 307–309 mengenai limit trigonometri, dan Bab VIII §2–3 hlm. cetak 421–433 (PDF 446–458), diperiksa melalui OCR sumber scan. Landasan limit radian, sinus, kosinus, aturan invers, akar, komposisi dan fungsi trig invers; kondisi domain, cabang, dan nonnol pada bukti invers dibuat eksplisit.
- Contoh, latihan, solusi, tabel dan pembuktian sintesis disusun secara orisinal. Identitas matematika dan teorema yang digunakan diberi pembuktian atau rujukan fondasi; latihan tidak menyalin susunan soal buku sumber.
