# Bab 5.1 B — Faktor kuadrat, pembagian polinomial, dan rasionalisasi

Pada bagian A kita mempelajari penguraian pecahan parsial. Jika penyebut memiliki faktor linear, antiturunan akhirnya umumnya berupa logaritma atau pangkat.

Tetapi polinomial real juga dapat memiliki faktor kuadrat yang tidak dapat diuraikan menjadi faktor linear real. Integrasi jenis itu memerlukan satu langkah tambahan: memisahkan pembilang menjadi kelipatan turunan penyebut dan suatu konstanta.

## Faktor kuadrat tak tereduksi dan antiturunan dasar (CII05.05)

Kata **tak tereduksi** berarti suatu polinomial tidak dapat ditulis sebagai hasil kali dua polinomial nonkonstan dengan koefisien dalam medan yang sedang digunakan.

Misalkan $Q(x)=ax^2+bx+c$, dengan $a\ne0$. Diskriminannya adalah $\Delta=b^2-4ac$.

Jika $\Delta\lt 0$, polinomial $Q$ tak tereduksi di $\mathbb R[x]$. Hal ini karena rumus kuadrat tidak memberikan akar real. Di medan kompleks, faktorisasi linear tetap ada. Jadi sifat tak tereduksi bergantung pada medan koefisien.

Perhatikan bahwa $Q$ tidak memiliki nol real. Tanda $Q$ selalu sama dengan tanda $a$.

### Melengkapkan kuadrat

Tuliskan

```math
Q(x)=a\left[\left(x+\frac{b}{2a}\right)^2+
\frac{4ac-b^2}{4a^2}\right].
```

Definisikan

```math
h=-\frac b{2a},\qquad
r=\frac{\sqrt{4ac-b^2}}{2|a|}.
```

Karena $\Delta\lt 0$, kita mempunyai $r\gt 0$. Jadi

```math
Q(x)=a((x-h)^2+r^2).
```

Rumus ini sengaja memakai $|a|$ supaya skala $r$ positif bahkan jika $a\lt 0$.

Untuk antiturunan $1/Q$, pilih $t=(x-h)/r$. Maka $dx=r\,dt$.

```math
\begin{aligned}
\int\frac{dx}{Q(x)}
&=\frac1{ar}\int\frac{dt}{1+t^2}\\
&=\frac1{ar}\arctan\left(\frac{x-h}{r}\right)+C.
\end{aligned}
```

Penyebut yang bertanda negatif menghasilkan faktor depan negatif, bukan nilai mutlak yang menghapus tanda itu.

### Mengapa pembilang harus linear?

Dalam pecahan parsial dengan faktor dasar kuadrat, pembilang setiap pecahan harus berderajat kurang dari dua. Jadi bentuk umumnya adalah $Mx+N$.

Mengapa masih ada suku $x$? Karena dua koefisien bebas diperlukan untuk mewakili setiap sisa pembagian oleh kuadrat. Jika kita hanya memakai konstanta, banyak pecahan rasional tidak dapat diuraikan dengan benar.

### Memisahkan turunan penyebut

Diketahui $Q'(x)=2ax+b$. Kita ingin menulis

```math
Mx+N=\alpha Q'(x)+\beta.
```

Samakan koefisien $x$ dan koefisien konstan:

```math
\alpha=\frac M{2a},\qquad
\beta=N-\frac{Mb}{2a}.
```

Karena $a\ne0$, kedua bilangan tersebut selalu ada dan unik.

Dengan demikian,

```math
\int\frac{Mx+N}{Q(x)}dx
=\alpha\ln|Q(x)|
+\frac{\beta}{ar}\arctan\left(\frac{x-h}{r}\right)+C.
```

Suku log pertama berasal dari turunan $\ln|Q|=Q'/Q$. Suku kedua berasal dari integral arctan. Kedua bagian diperlukan secara umum.

### Contoh 1: koefisien yang tidak langsung tampak

Hitung

```math
\int\frac{5x+1}{2x^2-8x+10}\,dx.
```

Penyebut $Q=2((x-2)^2+1)$, dengan $Q'=4x-8$.

Samakan pembilang.

```math
5x+1=\frac54(4x-8)+11.
```

Periksa: suku konstannya $-10+11=1$.

Maka

```math
\int\frac{5x+1}{Q(x)}dx
=\frac54\ln Q(x)+\frac{11}{2}\arctan(x-2)+C.
```

Log tidak memerlukan nilai mutlak di contoh ini karena $Q\gt 0$.

Pemeriksaan:

```math
\frac54\frac{4x-8}{Q(x)}
+\frac{11}{2}\frac1{1+(x-2)^2}
=\frac{5x+1}{Q(x)}.
```

### Contoh 2: faktor dengan koefisien utama negatif

Hitung $\int(3x-2)/(-x^2-2x-5)\,dx$.

Penyebut $Q=-((x+1)^2+4)$, $Q'=-2x-2$.

Pembilangnya dapat ditulis $(-3/2)Q'-5$.

```math
\begin{aligned}
\int\frac{3x-2}{Q(x)}dx
&=-\frac32\ln|Q(x)|-5\int\frac{dx}{Q(x)}\\
&=-\frac32\ln((x+1)^2+4)
+\frac52\arctan((x+1)/2)+C.
\end{aligned}
```

Dua tanda minus pada suku arctan saling membatalkan. Mengganti $Q$ dengan $|Q|$ di integran tanpa menyesuaikan pembilang akan menghasilkan fungsi yang berbeda.

### Contoh 3: dua kuadrat berbeda

Hitung

```math
\int\frac{dx}{(x^2+1)(x^2+4)}.
```

Karena penyebut genap dan pembilang konstan, kita dapat mencoba pembilang konstan saja. Ini bukan pengganti bentuk umum, tetapi sebuah pilihan yang akan diverifikasi.

Tuliskan

```math
\frac1{(x^2+1)(x^2+4)}
=\frac A{x^2+1}+\frac B{x^2+4}.
```

Kalikan kedua sisi dengan penyebut semula.

```math
1=A(x^2+4)+B(x^2+1).
```

Samakan koefisien: $A+B=0$ dan $4A+B=1$. Maka $A=1/3$, $B=-1/3$.

Jadi

```math
\frac13\arctan x-\frac16\arctan(x/2)+C
```

adalah antiturunan.

Sistem persamaan dapat diperkecil karena simetri, tetapi identitas hasil tetap harus diperiksa. Untuk pembilang sembarang, jangan meniadakan koefisien linear tanpa alasan.

## Kuadrat berulang: rumus reduksi dan faktor campuran (CII05.06)

Sekarang penyebut memiliki $Q(x)^k$ dengan bilangan bulat $k\ge2$.

Ingat aturan dari bagian A: untuk setiap pangkat $Q,Q^2,\ldots,Q^k$, harus disediakan pembilang linear yang terpisah. Menulis hanya satu pecahan dengan penyebut $Q^k$ tidak cukup untuk menjamin dekomposisi yang lengkap.

### Bagian turunan penyebut

Dengan $\alpha,\beta$ yang sama seperti bagian sebelumnya,

```math
\int\frac{Mx+N}{Q^k}dx
=\alpha\int\frac{Q'}{Q^k}dx
+\beta\int\frac{dx}{Q^k}.
```

Jika $k\gt 1$, pilih $u=Q(x)$. Kita memperoleh

```math
\int \frac{Q'}{Q^k}dx=\frac{Q^{1-k}}{1-k}+C.
```

Jika $k=1$, rumus berpangkat di atas tidak berlaku. Gunakan $\ln|Q|$.

Tinggal satu jenis integral dasar, yaitu $1/Q^k$.

### Menurunkan rumus reduksi kuadrat

Mulai dari bentuk ternormalisasi

```math
J_k(t)=\int\frac{dt}{(1+t^2)^k}.
```

Kita ingin menghubungkan $J_k$ dengan $J_{k-1}$.

Pertimbangkan turunan fungsi yang sederhana:

```math
\frac{d}{dt}\left[\frac{t}{(1+t^2)^{k-1}}\right]
=\frac1{(1+t^2)^{k-1}}
-\frac{2(k-1)t^2}{(1+t^2)^k}.
```

Gunakan identitas $t^2=(1+t^2)-1$ untuk menulis

```math
\frac{t^2}{(1+t^2)^k}
=\frac1{(1+t^2)^{k-1}}-\frac1{(1+t^2)^k}.
```

Masukkan identitas tersebut ke persamaan turunan.

```math
\frac{d}{dt}\left[\frac{t}{(1+t^2)^{k-1}}\right]
=(3-2k)(1+t^2)^{1-k}
+2(k-1)(1+t^2)^{-k}.
```

Pindahkan suku pertama, lalu bagi dengan $2(k-1)$.

```math
\boxed{J_k(t)=
\frac{t}{2(k-1)(1+t^2)^{k-1}}
+\frac{2k-3}{2k-2}J_{k-1}(t)}.
```

Di sini kesamaan berarti kesamaan pilihan antiturunan hingga konstanta, seperti telah dijelaskan pada bab integrasi parsial.

Indeks dasar adalah $J_1(t)=\arctan t$. Dengan induksi, rumus ini menunjukkan bahwa semua $J_k$ dapat dievaluasi melalui fungsi rasional dan arctan.

### Skala umum

Jika $Q(x)=a((x-h)^2+r^2)$, $r\gt 0$, maka dengan $t=(x-h)/r$,

```math
Q(x)=ar^2(1+t^2),\qquad dx=r\,dt.
```

Jadi

```math
\int \frac{dx}{Q(x)^k}
=\frac{1}{a^k r^{2k-1}}J_k\left(\frac{x-h}{r}\right)+C.
```

Semua faktor skala harus dipangkatkan. Untuk $a\lt 0$ dan $k$ ganjil, koefisien depan negatif.

### Contoh 4: pangkat dua

Ambil $k=2$. Rumus reduksi menjadi

```math
J_2(t)=\frac{t}{2(1+t^2)}+\frac12\arctan t+C.
```

Jadi untuk $\int dx/(x^2+9)^2$, ambil $r=3$, $a=1$, lalu

```math
\begin{aligned}
\int\frac{dx}{(x^2+9)^2}
&=\frac1{27}J_2(x/3)\\
&=\frac{x}{18(x^2+9)}
+\frac1{54}\arctan(x/3)+C.
\end{aligned}
```

Jika seseorang menulis hanya $(1/54)\arctan(x/3)$, ia kehilangan bagian rasional. Turunan arctan hanya mempunyai penyebut kuadrat pangkat satu, bukan pangkat dua.

### Contoh 5: faktor berulang dengan pembilang campuran

Hitung

```math
\int\frac{3x+5}{((x-1)^2+4)^2}\,dx.
```

Tetapkan $Q=(x-1)^2+4$, $Q'=2(x-1)$.

Karena $3x+5=(3/2)Q'+8$, hasilnya

```math
-\frac{3}{2Q}+8\int\frac{dx}{Q^2}.
```

Dari rumus skala, $r=2$.

```math
\int\frac{dx}{Q^2}
=\frac{x-1}{8Q}+\frac1{16}\arctan((x-1)/2)+C.
```

Masukkan kembali:

```math
-\frac{3}{2Q}+\frac{x-1}{Q}
+\frac12\arctan((x-1)/2)+C.
```

### Contoh 6: faktor linear dan kuadrat berulang

Hitung

```math
\int\frac{x^2+x+2}{x(x^2+1)^2}\,dx.
```

Bentuk dekomposisinya adalah

```math
\frac A x+\frac{Bx+C}{x^2+1}
+\frac{Dx+E}{(x^2+1)^2}.
```

Kalikan seluruh persamaan dengan $x(x^2+1)^2$:

```math
x^2+x+2=A(x^2+1)^2+(Bx+C)x(x^2+1)+(Dx+E)x.
```

Samakan koefisien dari konstanta hingga derajat empat.

```math
A=2,\quad C+E=1,\quad
2A+B+D=1,\quad C=0,\quad A+B=0.
```

Kita memperoleh $A=2$, $B=-2$, $C=0$, $D=-1$, $E=1$.

Jadi integral yang harus diselesaikan adalah

```math
\int\left[
\frac2x-\frac{2x}{x^2+1}+
\frac{-x+1}{(x^2+1)^2}\right]dx.
```

Masing-masing sekarang memiliki bentuk yang sudah kita kenal.

```math
2\ln|x|-\ln(x^2+1)
+\frac1{2(x^2+1)}
+\frac{x}{2(x^2+1)}
+\frac12\arctan x+C.
```

Asal setiap suku dapat ditelusuri: log dari faktor linear dan turunan kuadrat; bagian $1/(2(x^2+1))$ dari pembilang $-x$; dua suku terakhir dari $J_2$.

Domain asli ialah $x\ne0$. Konstanta pada interval positif dan negatif boleh berbeda.

### Catatan: faktor berderajat empat

Bentuk aljabar umum pada medan sembarang menggunakan pembilang dengan derajat lebih kecil dari derajat faktor tak tereduksi **dasar**, bukan faktor yang telah dipangkatkan.

Namun di medan real, semua faktor tak tereduksi berderajat satu atau dua, sesuai hasil faktorisasi polinomial real yang bersandar pada Teorema Dasar Aljabar.

Misalnya, $7x^4+1$ tampaknya tidak memiliki akar real, tetapi tetap dapat difaktorkan menjadi dua kuadrat. Ambil $d=1/\sqrt7$.

```math
7x^4+1
=7(x^2+\sqrt{2d}\,x+d)(x^2-\sqrt{2d}\,x+d).
```

Ini mengikuti identitas hasil kali sekawan $(x^2+d)^2-2dx^2=x^4+d^2$.

Kedua kuadrat mempunyai diskriminan $2d-4d=-2d\lt 0$. Dengan demikian, faktor kuadrat tersebut memang tak tereduksi di real. Tidak adanya akar real pada polinomial derajat empat tidak membuktikan tak tereduksi.

## Pecahan rasional tak sejati: pembagian dan integrasi (CII05.07)

Kata *tak sejati* di sini berarti derajat pembilang tidak lebih kecil dari derajat penyebut. Ini istilah tentang **bentuk rasional**, bukan tentang integral tak wajar.

Misalkan $P,Q$ polinomial, $Q$ bukan polinomial nol. Algoritme pembagian polinomial memberikan

```math
P(x)=Q(x)S(x)+R(x),
\quad
R=0\quad\text{atau}\quad\deg R\lt \deg Q.
```

Karena itu,

```math
\frac P Q=S+\frac RQ
```

pada domain asal $Q(x)\ne0$.

Jika $Q$ konstan, seluruh pecahan adalah polinomial. Jika $R=0$, tidak ada pecahan parsial yang perlu dicari. Jika $P=0$, integran nol pada domain asal.

Ingat: sederhanakan ekspresi jika menguntungkan, tetapi jangan lupa domain yang hilang karena pemfaktoran dan pencoretan.

### Contoh 7: derajat sama

Hitung $\int(3x^2+4x+2)/(x^2+1)dx$.

Pembagian memberikan

```math
\frac{3x^2+4x+2}{x^2+1}
=3+\frac{4x-1}{x^2+1}.
```

Jadi

```math
3x+2\ln(x^2+1)-\arctan x+C.
```

Jika kita langsung menebak pembilang linear dibagi $x^2+1$ tanpa polinomial 3, derajat tertinggi tidak dapat cocok.

### Contoh 8: pembagian bertahap

Hitung

```math
\int\frac{x^4+2x^3+4x^2+2x+3}{x^2+2}\,dx.
```

Langkah pertama: $x^4/x^2=x^2$. Kurangi $x^2(x^2+2)=x^4+2x^2$ dari pembilang.

Sisa sementara adalah $2x^3+2x^2+2x+3$.

Langkah kedua: $2x^3/x^2=2x$. Kurangi $2x(x^2+2)=2x^3+4x$.

Sisa sementara menjadi $2x^2-2x+3$.

Langkah ketiga: $2x^2/x^2=2$. Kurangi $2(x^2+2)=2x^2+4$.

Sisa akhir adalah $-2x-1$, berderajat satu.

```math
\frac{x^4+2x^3+4x^2+2x+3}{x^2+2}
=x^2+2x+2+\frac{-2x-1}{x^2+2}.
```

Integrasikan tiap bagian.

```math
\frac{x^3}{3}+x^2+2x
-\ln(x^2+2)-\frac1{\sqrt2}\arctan(x/\sqrt2)+C.
```

### Contoh 9: pembagian diikuti faktor campuran

Hitung

```math
\int\frac{x^4-x^3+2x^2+4x+1}{(x-1)(x^2+1)}dx.
```

Penyebut diperluas menjadi $x^3-x^2+x-1$.

Pembagian pertama menggunakan $x$ sebagai hasil bagi. Setelah dikurangi hasil kali $xQ$, sisa

```math
R=x^2+5x+1.
```

Derajat sisa dua, lebih kecil daripada tiga.

Sekarang uraikan

```math
\frac{x^2+5x+1}{(x-1)(x^2+1)}
=\frac A{x-1}+\frac{Bx+C}{x^2+1}.
```

Kalikan penyebut dan samakan koefisien.

```math
A+B=1,\quad C-B=5,\quad A-C=1.
```

Hasilnya $A=7/2$, $B=-5/2$, $C=5/2$.

Periksa dengan mengganti $x=1$ pada identitas polinomial: $7=2A$. Langkah ini sah untuk identitas setelah perkalian, meski pecahan asli tidak terdefinisi di $x=1$.

Antiturunan akhirnya

```math
\frac{x^2}{2}+\frac72\ln|x-1|
-\frac54\ln(x^2+1)+\frac52\arctan x+C.
```

### Apa yang selalu dapat dilakukan?

Untuk fungsi rasional dengan koefisien real, prosedur matematis adalah:

1. Bagi polinomial jika derajat pembilang setidaknya sebesar derajat penyebut.
2. Faktor penyebut ke faktor linear dan kuadrat tak tereduksi, setelah memisahkan konstanta utama.
3. Tentukan seluruh koefisien pecahan parsial dengan identitas polinomial.
4. Integrasikan suku polinomial, faktor linear, dan faktor kuadrat dengan rumus dasar/reduksi.

Ini membuktikan keberadaan antiturunan elementer pada setiap interval yang tidak memuat kutub. Akan tetapi, faktorisasi eksplisit suatu polinomial derajat tinggi belum tentu dapat dilakukan dengan rumus akar sederhana; hasil tersebut adalah jaminan keberadaan, bukan jaminan perhitungan tangan yang pendek.

Jangan menyamakan bentuk rasional tak sejati dengan integral tak wajar. Contoh $\int_0^1 (x^2+1)/2\,dx$ memiliki bentuk rasional tak sejati tetapi integral tentu biasa. Sebaliknya $\int_0^1 dx/x$ memiliki bentuk rasional sejati namun integral tak wajar yang divergen.

## Mengubah integran lain menjadi rasional (CII05.08)

Kita telah melihat beberapa rasionalisasi pada bab substitusi. Sekarang kita mengetahui mengapa perubahan itu sangat berguna: integrasi fungsi rasional selalu dapat direduksi ke sejumlah tipe dasar tadi.

Di bagian ini kita tidak mengulang seluruh teori substitusi. Kita akan melanjutkan hasil substitusi hingga pemecahan pecahan parsial selesai.

### Bentuk eksponensial yang berulang

Hitung

```math
\int\frac{dx}{(1+e^x)(2+e^x)}.
```

Pilih $u=e^x\gt 0$. Karena $dx=du/u$, integral berubah menjadi

```math
\int\frac{du}{u(u+1)(u+2)}.
```

Urai dengan substitusi akar pada identitas polinomial:

```math
\frac1{u(u+1)(u+2)}
=\frac1{2u}-\frac1{u+1}+\frac1{2(u+2)}.
```

Jadi

```math
\frac x2-\ln(1+e^x)+\frac12\ln(2+e^x)+C.
```

Semua argumen log positif.

Secara umum, jika $R(u)$ rasional, maka $\int R(e^x)\,dx$ menjadi $\int R(u)/u\,du$ pada $u\gt 0$. Kutub asli tetap harus diperhatikan; substitusi tidak membuang singularitas.

### Akar bertingkat dan pembagian polinomial

Hitung

```math
\int \frac{dx}{\sqrt{1+\sqrt x}\,(2+\sqrt x)}.
```

Pada $x\gt 0$, ambil $u=\sqrt{1+\sqrt x}\gt 1$. Maka $x=(u^2-1)^2$ dan $dx=4u(u^2-1)du$. Penyebut menjadi $u(u^2+1)$.

```math
\begin{aligned}
\int\frac{dx}{\sqrt{1+\sqrt x}(2+\sqrt x)}
&=4\int\frac{u^2-1}{u^2+1}du\\
&=4\int\left(1-\frac2{u^2+1}\right)du\\
&=4u-8\arctan u+C.
\end{aligned}
```

Masukkan kembali $u=\sqrt{1+\sqrt x}$. Penting: ekspresi yang mula-mula mengandung dua akar telah menjadi fungsi rasional yang bahkan tidak membutuhkan dekomposisi panjang.

### Parameter akar kuadrat yang tidak memiliki tanda ambigu

Integral bentuk rasional yang melibatkan $\sqrt{x^2+a^2}$ kadang dapat dirasionalisasi sekaligus tanpa trigonometri.

Untuk $a\gt 0$, definisikan

```math
t=\sqrt{x^2+a^2}+x\gt 0.
```

Dari $t-x=\sqrt{x^2+a^2}$, kuadratkan:

```math
t^2-2tx=a^2,\quad
x=\frac{t^2-a^2}{2t}.
```

Peroleh pula

```math
\sqrt{x^2+a^2}=\frac{t^2+a^2}{2t},
\qquad dx=\frac{t^2+a^2}{2t^2}dt.
```

Karena $t\gt 0$, hasil akar tersebut positif; ini memastikan langkah kuadrat tidak memilih cabang yang keliru. Substitusi ini dikenal sebagai salah satu **substitusi Euler** untuk akar kuadrat.

Contoh, untuk $a=1$:

```math
\begin{aligned}
\int\frac{dx}{1+\sqrt{x^2+1}+x}
&=\int\frac{t^2+1}{2t^2(t+1)}dt\\
&=\frac12\int\left(-\frac1t+\frac1{t^2}+\frac2{t+1}\right)dt\\
&=-\frac12\ln t-\frac1{2t}+\ln(t+1)+C.
\end{aligned}
```

Di sini kita memakai $t=\sqrt{x^2+1}+x$ setelah selesai. Faktorisasi rasional baris kedua dapat diperiksa dengan penyebut bersama.

### Substitusi setengah sudut sebagai alat terakhir

Untuk integran rasional dalam $\sin x$ dan $\cos x$, ambil

```math
t=\tan(x/2).
```

Pada setiap interval $((2k-1)\pi,(2k+1)\pi)$, dengan $k$ bilangan bulat, fungsi tersebut satu-ke-satu dan terdefinisi. Inversnya $x=2\arctan t+2k\pi$.

Dengan identitas setengah sudut,

```math
\sin x=\frac{2t}{1+t^2},
\quad
\cos x=\frac{1-t^2}{1+t^2},
\quad
dx=\frac{2}{1+t^2}dt.
```

Bukti dua identitas pertama dapat diperoleh dengan menuliskan $\sin x=2\sin(x/2)\cos(x/2)$ dan $\cos x=\cos^2(x/2)-\sin^2(x/2)$, kemudian membagi pembilang dan penyebut oleh $\cos^2(x/2)$ pada domain tempat kosinus setengah sudut tidak nol. Rumus $dx$ berasal dari turunan invers arctan.

Setiap ekspresi yang diperoleh melalui penjumlahan, pengurangan, perkalian, dan pembagian $\sin x,\cos x$ berubah menjadi fungsi rasional dalam $t$, selama penyebut tidak nol. Tetapi ini tidak mengatakan bahwa semua fungsi trigonometrik yang dikomposisikan sembarang dapat dirasionalisasi: misalnya $\sin(x^2)$ bukan fungsi rasional dari $\sin x$ dan $\cos x$.

### Contoh 10: integran yang memang menjadi lebih sederhana

Hitung

```math
\int\frac{dx}{3+\cos x}.
```

Substitusi setengah sudut memberikan

```math
\int
\frac{2\,dt}{3(1+t^2)+1-t^2}
=\int\frac{dt}{2+t^2}.
```

Hasilnya

```math
\frac1{\sqrt2}\arctan\left(\frac{\tan(x/2)}{\sqrt2}\right)+C
```

pada masing-masing interval cabang.

Integran asli positif dan kontinu untuk semua real. Tetapi formula arctan di atas melompat di $x=(2k+1)\pi$. Untuk mendapatkan antiturunan global, konstanta pada cabang-cabang bertetangga harus dipilih agar nilai sambungan cocok.

Jika memakai cabang $k$ dengan konstanta $k\pi/\sqrt2$, maka limit dari sisi kiri dan kanan titik sambungan sama. Nilai di titik sambungan didefinisikan melalui limit.

### Contoh 11: batas melintasi kutub parameter

Hitung $\int_0^{2\pi}dx/(3+\cos x)$.

Jangan menggunakan $t(0)=t(2\pi)=0$ dan menyimpulkan hasil nol. Parameter tidak terdefinisi di $\pi$. Pecah integral di sana dan hitung limit dari masing-masing sisi.

Pada bagian kiri, $t$ bergerak dari 0 menuju $+\infty$.

Pada bagian kanan, $t$ bergerak dari $-\infty$ menuju 0.

```math
\begin{aligned}
\int_0^{2\pi}\frac{dx}{3+\cos x}
&=\int_0^\infty\frac{dt}{t^2+2}
+\int_{-\infty}^0\frac{dt}{t^2+2}\\
&=\frac{\pi}{\sqrt2}.
\end{aligned}
```

Integral asli tidak tak wajar. Hanya integral dalam parameter baru menjadi tak wajar. Karena kita mengganti variabel pada interval terpotong dahulu dan kemudian mengambil limit, hasilnya tetap sah.

### Mengapa metode universal bukan selalu pilihan terbaik

Ambil $\int\cos x\,dx$. Menggunakan setengah sudut menghasilkan

```math
\int\frac{2(1-t^2)}{(1+t^2)^2}\,dt.
```

Bentuk tersebut rasional dan dapat diselesaikan, bahkan sebagai turunan langsung dari $2t/(1+t^2)$. Tetapi kita sudah tahu bahwa $\sin x$ adalah antiturunannya. Tidak ada alasan memperpanjang perhitungan.

Aturan praktisnya: lakukan substitusi setengah sudut jika identitas lain dan substitusi komposisi yang sederhana tidak cukup.

**Batas metode.** Integran yang berhasil diubah menjadi fungsi rasional mempunyai antiturunan elementer (setelah substitusi kembali yang juga elementer pada domainnya). Jika metode ini gagal, kita belum membuktikan bahwa antiturunan elementer tidak ada. Pembuktian nonelementer memerlukan teori lain.

## Latihan bertingkat

Hitung antiturunan pada masing-masing interval domain. Jika menjumpai logaritma, periksa tandanya. Jika memakai pecahan parsial, jangan berhenti sebelum semua pecahan telah diintegralkan.

### A. Kuadrat tak tereduksi (1–12)

1. Putuskan apakah $x^2+4x+8$ tak tereduksi di real dan tulis bentuk kuadrat lengkap.
2. Untuk $Q=-3x^2+6x-15$, tentukan $a,h,r$ dari $Q=a((x-h)^2+r^2)$.
3. Hitung $\int dx/(x^2+16)$.
4. Hitung $\int dx/(2x^2+4x+10)$.
5. Hitung $\int(4x+3)/(x^2+4x+5)\,dx$.
6. Hitung $\int(2x-5)/(3x^2-6x+15)\,dx$.
7. Hitung $\int(7x+1)/(-2x^2+4x-10)\,dx$.
8. Hitung $\int dx/((x^2+4)(x^2+9))$.
9. Hitung $\int x/((x^2+1)(x^2+9))\,dx$.
10. Hitung $\int (x+3)/(x^2-2x+5)\,dx$.
11. Tunjukkan mengapa $x^4+4$ tereduksi di real, walaupun tidak memiliki nol real.
12. Seorang pelajar menyatakan $\int dx/(x^2+a^2)=\arctan(x/a)+C$ untuk $a\ne0$. Koreksi konstanta depan serta nyatakan rumus dengan skala positif.

### B. Pangkat kuadrat dan faktor campuran (13–27)

13. Hitung $\int dx/(x^2+1)^2$ melalui rumus reduksi.
14. Hitung $\int dx/(x^2+1)^3$ melalui rumus reduksi dua kali.
15. Hitung $\int dx/(x^2+4)^2$.
16. Hitung $\int dx/((x+2)^2+9)^2$.
17. Hitung $\int dx/[-2(x^2+1)]^3$.
18. Hitung $\int x/(x^2+9)^3\,dx$.
19. Hitung $\int (2x+5)/((x+1)^2+1)^2\,dx$.
20. Hitung $\int (6x-3)/(3x^2+3)^2\,dx$.
21. Hitung $\int dx/[x(x^2+4)]$.
22. Hitung $\int (x^2+2)/[x(x^2+1)]\,dx$.
23. Hitung $\int dx/[x(x^2+1)^2]$.
24. Hitung $\int dx/[(x-2)(x^2+4)]$.
25. Hitung $\int (x^2+3x+2)/[(x+1)(x^2+1)]\,dx$. Catat domain semula, meski terjadi pencoretan.
26. Tuliskan bentuk dekomposisi lengkap bagi pecahan sejati dengan penyebut $(x-2)^2(x^2+4)^3(x^2+x+2)$, tanpa mencari koefisien.
27. Buktikan rumus reduksi $J_k$ kembali dengan mendiferensialkan calon antiturunan di ruas kanan, untuk $k\gt 1$.

### C. Pembagian polinomial (28–39)

28. Klasifikasikan $3/(x^2+1)$, $(x^2+2)/(x^2+1)$, $(x^3+1)/(x-2)$ sebagai sejati atau tak sejati.
29. Hitung $\int(x^2+2)/(x^2+1)dx$.
30. Hitung $\int(x^3+2x)/(x^2+1)dx$.
31. Hitung $\int(2x^3+3x^2+4x+5)/(x^2+2)dx$.
32. Hitung $\int(x^4+3)/(x^2+1)dx$.
33. Hitung $\int(x^4+x+1)/(x^2+1)dx$.
34. Hitung $\int(x^3-x^2+1)/(x-1)dx$.
35. Hitung $\int(x^4-1)/(x^2-1)dx$ dengan memperhatikan domain.
36. Hitung $\int(x^4+x^3+x+2)/[(x+1)(x^2+1)]dx$.
37. Hitung $\int(x^4+2x^3+3x^2+4x+4)/(x^2+2x+2)dx$.
38. Bagi $P=x^3+2$ oleh $Q=2x^2+1$. Nyatakan hasil bagi/sisa, lalu integrasikan $P/Q$.
39. Mengapa pembagian polinomial secara matematis selalu berhenti? Jelaskan mengapa hal itu tidak menjamin bahwa pemfaktoran penyebut mudah dihitung.

### D. Rasionalisasi (40–50)

40. Hitung $\int dx/(1+e^x)$ melalui $u=e^x$.
41. Hitung $\int e^{2x}/(e^x+2)\,dx$ melalui $u=e^x$ dan pembagian.
42. Hitung $\int dx/(e^x(1+e^x))$ melalui $u=e^x$.
43. Hitung $\int dx/(1+\sqrt x)^2$ pada $x\gt 0$ melalui $t=\sqrt x$.
44. Hitung $\int dx/(\sqrt x(2+\sqrt x)^2)$ pada $x\gt 0$.
45. Hitung $\int dx/(\sqrt{1+\sqrt x}(3+\sqrt x))$ pada $x\gt 0$.
46. Dengan $t=\sqrt{x^2+4}+x$, ubah $\int dx/\sqrt{x^2+4}$ menjadi integral rasional dan selesaikan.
47. Hitung $\int dx/(5+\cos x)$ dengan substitusi setengah sudut, nyatakan interval cabangnya.
48. Hitung $\int dx/(4+\sin x)$ dengan substitusi setengah sudut dan melengkapkan kuadrat.
49. Hitung $\int_0^{2\pi} dx/(5+\cos x)$; jelaskan perubahan batas di $\pi$.
50. Jelaskan mengapa substitusi setengah sudut dapat merasionalisasi $\int dx/(2+\sin x+\cos x)$ tetapi tidak secara langsung menjamin bahwa $\int dx/(2+\sin(x^2))$ menjadi rasional.

## Pembahasan latihan

### A. Kuadrat tak tereduksi

1. $x^2+4x+8=(x+2)^2+4\gt 0$. Diskriminan $16-32=-16\lt 0$, maka tak tereduksi di real.
2. $Q=-3((x-1)^2+4)$; jadi $a=-3,h=1,r=2$.
3. $\frac14\arctan(x/4)+C$ dari substitusi $t=x/4$.
4. $2x^2+4x+10=2((x+1)^2+4)$. Hasil $\frac14\arctan((x+1)/2)+C$.
5. $4x+3=2(2x+4)-5$, dan penyebut $(x+2)^2+1$. Hasil $2\ln(x^2+4x+5)-5\arctan(x+2)+C$.
6. $Q=3((x-1)^2+4)$, $Q'=6x-6$. Pembilang $(1/3)Q'-3$. Hasil $\frac13\ln Q-\frac12\arctan((x-1)/2)+C$.
7. $Q=-2((x-1)^2+4)$, $Q'=-4x+4$. Pembilang $(-7/4)Q'+8$. Jadi $-\frac74\ln|Q|-2\arctan((x-1)/2)+C$.
8. Urai $1/[(x^2+4)(x^2+9)]=(1/5)(1/(x^2+4)-1/(x^2+9))$. Hasil $\frac1{10}\arctan(x/2)-\frac1{15}\arctan(x/3)+C$.
9. Urai $x/[(x^2+1)(x^2+9)]=(1/8)(x/(x^2+1)-x/(x^2+9))$. Hasil $\frac1{16}\ln((x^2+1)/(x^2+9))+C$.
10. $Q=(x-1)^2+4$. Pembilang $(1/2)Q'+4$. Hasil $\frac12\ln Q+2\arctan((x-1)/2)+C$.
11. $x^4+4=(x^2+2)^2-(2x)^2=(x^2+2x+2)(x^2-2x+2)$. Keduanya diskriminan negatif. Jadi polinomial derajat empat tereduksi, meski tidak memiliki akar real.
12. Rumus sah $\frac1{|a|}\arctan(x/|a|)+C$. Bentuk $\frac1a\arctan(x/a)+C$ juga sama untuk $a\lt 0$ karena arctan ganjil. Tanpa faktor $1/a$, turunan salah skala.

### B. Kuadrat berulang

13. $J_2=x/[2(1+x^2)]+\arctan x/2+C$.
14. $J_3=x/[4(1+x^2)^2]+(3/4)J_2$, sehingga hasil $x/[4(1+x^2)^2]+3x/[8(1+x^2)]+3\arctan x/8+C$.
15. Skala $r=2$: $x/[8(x^2+4)]+\arctan(x/2)/16+C$.
16. Skala $r=3$: $(x+2)/[18((x+2)^2+9)]+\arctan((x+2)/3)/54+C$.
17. $(-2)^3=-8$. Hasil $-(1/8)J_3(x)+C$, dengan $J_3$ eksplisit pada jawaban 14 tanpa konstanta.
18. $u=x^2+9$, $du=2x\,dx$. Hasil $-1/[4(x^2+9)^2]+C$.
19. $Q=(x+1)^2+1$. Pembilang $Q'+3$. Hasil $-1/Q+3(x+1)/(2Q)+(3/2)\arctan(x+1)+C$.
20. Letakkan $Q=3(x^2+1)$. Pembilang $Q'-3$. Hasil $-1/Q-3\int dx/Q^2=-1/[3(x^2+1)]-(1/3)J_2(x)+C$. Gunakan hasil 13 untuk menulis semua suku.
21. Identitas $1/[x(x^2+4)]=(1/4)(1/x-x/(x^2+4))$. Hasil $\frac14\ln|x|-\frac18\ln(x^2+4)+C$.
22. Identitas $(x^2+2)/[x(x^2+1)]=2/x-x/(x^2+1)$. Hasil $2\ln|x|-\frac12\ln(x^2+1)+C$.
23. Pecahan parsial $1/x-x/(x^2+1)-x/(x^2+1)^2$. Hasil $\ln|x|-\frac12\ln(x^2+1)+1/[2(x^2+1)]+C$.
24. Tuliskan $A/(x-2)+(Bx+C)/(x^2+4)$; dari $x=2$ didapat $A=1/8$. Koefisien $B=-1/8,C=-1/4$. Hasil $\frac18\ln|x-2|-\frac1{16}\ln(x^2+4)-\frac18\arctan(x/2)+C$.
25. Pembilang $(x+1)(x+2)$, sehingga integran setara $(x+2)/(x^2+1)$ hanya untuk $x\ne-1$. Hasil $\frac12\ln(x^2+1)+2\arctan x+C$ pada setiap sisi $-1$.
26. Bentuknya

```math
\frac A{x-2}+\frac B{(x-2)^2}
+\sum_{j=1}^3\frac{C_jx+D_j}{(x^2+4)^j}
+\frac{Ex+F}{x^2+x+2}.
```

Semua koefisien real harus ditentukan terpisah. Derajat pembilang atas dasar $Q^j$ tetap kurang dari dua, bukan $2j$.

27. Turunkan $t/[2(k-1)(1+t^2)^{k-1}]$ dan tambahkan $(2k-3)J_{k-1}'/(2k-2)$. Suku $(1+t^2)^{1-k}$ yang muncul dari turunan pertama dibatalkan oleh suku kedua; sisanya $(1+t^2)^{-k}$. Karena turunan sama, selisih antiturunan konstan pada interval.

### C. Pembagian polinomial

28. Derajat pembilang/penyebut masing-masing $0/2$, $2/2$, $3/1$. Pertama sejati, kedua dan ketiga tak sejati.
29. Bentuk $1+1/(x^2+1)$. Hasil $x+\arctan x+C$.
30. Bentuk $x+x/(x^2+1)$. Hasil $x^2/2+\ln(x^2+1)/2+C$.
31. Pembagian memberi $2x+3$ dengan sisa $-1$, sehingga integran $2x+3-1/(x^2+2)$. Hasil $x^2+3x-\arctan(x/\sqrt2)/\sqrt2+C$.
32. $x^4+3=(x^2-1)(x^2+1)+4$. Hasil $x^3/3-x+4\arctan x+C$.
33. $x^4+x+1=(x^2-1)(x^2+1)+(x+2)$. Hasil $x^3/3-x+\frac12\ln(x^2+1)+2\arctan x+C$.
34. $x^3-x^2+1=x^2(x-1)+1$. Hasil $x^3/3+\ln|x-1|+C$, $x\ne1$.
35. $x^4-1=(x^2-1)(x^2+1)$. Hasil $x^3/3+x+C$, hanya pada interval domain $x\ne\pm1$.
36. Penyebut $x^3+x^2+x+1$. Hasil bagi $x$, sisa $2-x^2$. Pecahan sisa $A/(x+1)+(Bx+C)/(x^2+1)$; identitas $2-x^2=A(x^2+1)+(Bx+C)(x+1)$ memberi $A=1/2$, $B=-3/2$, $C=3/2$. Hasil $x^2/2+\frac12\ln|x+1|-\frac34\ln(x^2+1)+\frac32\arctan x+C$.
37. Periksa pembagian: $x^2(x^2+2x+2)=x^4+2x^3+2x^2$. Sisa $x^2+4x+4$. Kurangi sekali lagi penyebut; sisa $2x+2=Q'$. Hasil $x^3/3+x+\ln(x^2+2x+2)+C$.
38. Pembagian utama $S=x/2$, karena $(x/2)(2x^2+1)=x^3+x/2$. Sisanya $R=2-x/2$. Pecah $R=-(1/8)Q'+2$. Hasil $x^2/4-\ln(2x^2+1)/8+\sqrt2\arctan(\sqrt2x)+C$.
39. Setiap langkah menghapus suku pangkat tertinggi, sehingga derajat sisa turun. Derajat adalah bilangan bulat nonnegatif sampai sisa nol; proses tidak bisa berlangsung selamanya. Tetapi algoritme pembagian berbeda dari menemukan semua akar/faktor tak tereduksi. Keberadaan faktor real linear/kuadrat tidak menjamin rumus sederhana untuk koefisien faktornya.

### D. Rasionalisasi

40. $u=e^x$ memberi $du/[u(1+u)]=(1/u-1/(1+u))du$. Hasil $x-\ln(1+e^x)+C$.
41. $u=e^x$ memberi $u/(u+2)\,du=(1-2/(u+2))du$. Hasil $e^x-2\ln(e^x+2)+C$.
42. $u=e^x$ memberi $du/[u^2(1+u)]$. Pecah $1/u^2-1/u+1/(u+1)$. Hasil $-e^{-x}-x+\ln(1+e^x)+C$.
43. $t=\sqrt x$ memberi $2t/(1+t)^2=2/(1+t)-2/(1+t)^2$. Hasil $2\ln(1+\sqrt x)+2/(1+\sqrt x)+C$.
44. $t=\sqrt x$, maka $dx=2t\,dt$. Hasil $\int2/(2+t)^2dt=-2/(2+\sqrt x)+C$.
45. $u=\sqrt{1+\sqrt x}$, $dx=4u(u^2-1)du$. Penyebut baru $u(u^2+2)$. Integran $4-12/(u^2+2)$. Hasil $4u-6\sqrt2\arctan(u/\sqrt2)+C$, substitusi kembali.
46. $t=\sqrt{x^2+4}+x\gt 0$ memberi $\sqrt{x^2+4}=(t^2+4)/(2t)$ dan $dx=(t^2+4)/(2t^2)dt$. Integral baru $dt/t$, hasil $\ln(\sqrt{x^2+4}+x)+C$.
47. Setengah sudut memberi $2dt/(6+4t^2)=dt/(3+2t^2)$. Hasil $\arctan(\sqrt{2/3}\tan(x/2))/\sqrt6+C$ pada masing-masing cabang $((2k-1)\pi,(2k+1)\pi)$.
48. Integran baru $2dt/(4t^2+2t+4)=(1/2)dt/[(t+1/4)^2+15/16]$. Hasil $2\arctan((4\tan(x/2)+1)/\sqrt{15})/\sqrt{15}+C$ per cabang.
49. Pada dua bagian interval, parameter $t$ bergerak $0\to+\infty$ dan $-\infty\to0$. Hasil $\int_{-\infty}^{\infty}dt/(3+2t^2)=\pi/\sqrt6$. Jangan menggunakan batas nol ke nol melalui titik tempat fungsi parameter tidak terdefinisi.
50. Setelah setengah sudut, penyebut $2(1+t^2)+2t+1-t^2=t^2+2t+3$, sehingga integran pertama menjadi $2dt/(t^2+2t+3)$. Untuk integran kedua, $\sin(x^2)$ masih mengandung $\sin((2\arctan t+2k\pi)^2)$; bentuk ini bukan ekspresi rasional yang dijamin oleh identitas setengah sudut. Kegagalan jaminan tidak membuktikan nonelementer.

## Evaluasi penguasaan

1. Untuk kuadrat tak tereduksi $Q=ax^2+bx+c$, turunkan koefisien unik $\alpha,\beta$ pada $Mx+N=\alpha Q'+\beta$ dan rumus antiturunan lengkap.
2. Hitung $\int(7x-4)/(2x^2+8x+10)\,dx$.
3. Hitung $\int dx/(x^2+16)^2$ secara rinci dari rumus reduksi.
4. Hitung $\int(2x+1)/[(x-1)^2+9]^2\,dx$.
5. Uraikan dan integralkan $\int dx/[x(x^2+9)^2]$.
6. Hitung $\int(x^4+x^3+3x^2+3x+2)/[(x+2)(x^2+1)]dx$.
7. Hitung $\int dx/[(2+e^x)(3+e^x)]$.
8. Hitung $\int dx/[(1+\sqrt x)(3+\sqrt x)]$ pada $x\gt 0$.
9. Hitung $\int_0^{2\pi}dx/(2+\sin x)$ dengan substitusi setengah sudut, termasuk pemisahan batas.
10. Jelaskan syarat bahwa suatu rasionalisasi menghasilkan jaminan antiturunan elementer. Bedakan dari klaim setiap fungsi elementer dapat diintegralkan secara elementer. Berikan satu contoh yang memerlukan penanganan konstanta cabang.

### Pembahasan evaluasi

1. Samakan koefisien: $2a\alpha=M$, $b\alpha+\beta=N$. Karena $a\ne0$, $\alpha=M/(2a)$ dan $\beta=N-Mb/(2a)$. Tulis $Q=a((x-h)^2+r^2)$ dengan $h=-b/(2a)$, $r=\sqrt{4ac-b^2}/(2|a|)\gt 0$. Antiturunan $\alpha\ln|Q|+(\beta/(ar))\arctan((x-h)/r)+C$.
2. $Q=2((x+2)^2+1)$ dan $Q'=4x+8$. Pembilang $(7/4)Q'-18$. Hasil $(7/4)\ln Q-9\arctan(x+2)+C$.
3. Dengan $t=x/4$, hasil $\frac1{64}J_2(t)$. Maka $x/[32(x^2+16)]+\arctan(x/4)/128+C$. Suku pertama muncul dari bagian rasional rumus reduksi.
4. $Q=(x-1)^2+9$, $Q'=2x-2$, pembilang $Q'+3$. Hasil $-1/Q+3(x-1)/(18Q)+(3/54)\arctan((x-1)/3)+C$.
5. Tulis $A/x+Bx/(x^2+9)+Dx/(x^2+9)^2$; karena pembilang dan penyebut memiliki simetri ganjil, uji bentuk ini. Identitas $1=A(x^2+9)^2+Bx^2(x^2+9)+Dx^2$ memberi $A=1/81$, $B=-1/81$, $D=-1/9$. Hasil $\ln|x|/81-\ln(x^2+9)/162+1/[18(x^2+9)]+C$.
6. Perluas penyebut $x^3+2x^2+x+2$. Pembagian memberikan $S=x-1$ dan $R=4x^2+2x+4$. Pecahan sisa $A/(x+2)+(Bx+C)/(x^2+1)$; identitas memberi $A=16/5$, $B=4/5$, $C=2/5$. Hasil $x^2/2-x+(16/5)\ln|x+2|+(2/5)\ln(x^2+1)+(2/5)\arctan x+C$.
7. $u=e^x\gt 0$, integral baru $1/[u(u+2)(u+3)]$. Dekomposisi $1/(6u)-1/[2(u+2)]+1/[3(u+3)]$. Hasil $x/6-\ln(e^x+2)/2+\ln(e^x+3)/3+C$.
8. $t=\sqrt x$, integran baru $2t/[(t+1)(t+3)]$. Pecahan parsial $-1/(t+1)+3/(t+3)$. Hasil $-\ln(1+\sqrt x)+3\ln(3+\sqrt x)+C$.
9. Dengan $t=\tan(x/2)$, integran $dt/(t^2+t+1)=dt/[(t+1/2)^2+3/4]$. Gabungkan dua limit $0\to+\infty$ dan $-\infty\to0$ setelah memecah pada $\pi$. Antiturunan dalam $t$ ialah $(2/\sqrt3)\arctan((2t+1)/\sqrt3)$; evaluasi ujung tak hingga memberi $2\pi/\sqrt3$.
10. Jika substitusi dan invers pada cabang yang dipakai mengubah seluruh integran menjadi fungsi rasional, teori pecahan parsial menjamin antiturunan dalam variabel baru; komposisi kembali dengan fungsi elementer tetap elementer jika cabang yang dipakai juga elementer. Tidak setiap fungsi elementer demikian; $e^{-x^2}$ tidak memiliki antiturunan elementer meskipun memiliki antiturunan melalui Teorema Dasar Kalkulus. Contoh konstanta cabang: formula arctan untuk $\int dx/(3+\cos x)$ per cabang $\tan(x/2)$ melompat pada kelipatan ganjil $\pi$ kecuali konstanta tetangga disesuaikan.

## Ringkasan dan pemeriksaan diri

- Apakah saya bisa membedakan kuadrat tak tereduksi dari kuadrat yang harus difaktorkan lagi?
- Apakah koefisien $\alpha,\beta$ yang saya pilih mengembalikan pembilang semula?
- Jika penyebut berpangkat $k$, sudahkah semua pangkat dasar dan pembilang yang sesuai dimasukkan?
- Apakah saya menangani indeks $k=1$ sebagai logaritma atau arctan, bukan membagi dengan nol?
- Dapatkah saya membagi polinomial hingga sisa benar-benar sejati?
- Ketika substitusi melewati kutub parameter, sudahkah interval dan batas dipisahkan?
- Apakah saya mampu menjelaskan jaminan antiturunan rasional tanpa menyatakan semua integral elementer memiliki bentuk tertutup?

## Kredit sumber dan batas cakupan

- **R6, Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 8, hlm. 173–194:** empat pola penyebut, koefisien pecahan parsial, pemisahan pembilang, melengkapkan kuadrat dan pembagian polinomial. Beberapa koreksi penting: hlm. 179 memakai label kuadrat yang seharusnya linear pada kalimat pembuka dan memunculkan inkonsistensi bentuk faktor pada contoh terakhir; hlm. 180 menyebut $7x^4+1$ tidak dapat difaktorkan lagi, padahal ia dapat diuraikan menjadi dua kuadrat real; hlm. 181 aturan derajat pembilang harus merujuk faktor dasar, bukan seluruh pangkat penyebut; hlm. 185 diferensial $u=ax^2+c$ seharusnya $du=2ax\,dx$, dan rumus arctan sederhana adalah untuk kuadrat pangkat satu. Rumus kuadrat berulang di sini dibuktikan tersendiri. Hlm. 191 menyebut 'integrasi parsial' saat konteksnya pecahan parsial: pembagian adalah cara langsung menyiapkan pecahan sejati, bukan bukti bahwa teknik lain selalu mustahil.
- **R4, Michael Spivak, *Calculus*, edisi keempat, Bab 19, hlm. 363–388 (khususnya 373–381, latihan 5–6, 8, 10–13, 20–21 hlm. 383–388):** substitusi invers, rasionalisasi, reduksi kuadrat berulang, faktorisasi real dan pola pecahan parsial, pembagian polinomial, substitusi setengah sudut, perbandingan metode, dan jaminan keberadaan antiturunan rasional. Algoritme dekomposisi lengkap diajarkan pada bagian A; di sini hasilnya diintegralkan. Teorema tentang fungsi nonelementer dikutip dengan batas pembuktian jelas.
- **R3, Silvanus P. Thompson, *Calculus Made Easy*, Bab XX hlm. 227–234, khususnya 230–231 dan latihan XIX:** substitusi eksponensial, melengkapkan kuadrat, faktor penyebut, pemecahan pecahan dan rasionalisasi.

Seluruh contoh dan latihan disusun mandiri. Bagian ini mencakup CII05.05–08.
