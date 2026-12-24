# Bab 19.1 A — Bilangan kompleks, akar, dan cabang fungsi

**Unit:** CII19.01–04. **Prasyarat:** medan real lengkap, polinomial, trigonometri, akar positif real, limit dan kontinuitas, teorema Bolzano–Weierstrass.

Sebelum bergerak ke deret dan turunan kompleks, kita harus memastikan bahwa bilangan yang dipakai benar-benar membentuk sistem aljabar yang sah. Setelah itu muncul pertanyaan baru: jika satu persamaan memiliki beberapa solusi, dapatkah kita memilih salah satunya dengan cara kontinu ketika masukannya berubah?

Bab ini memperlihatkan bagaimana aljabar, geometri, dan kontinuitas bertemu. Teorema Fundamental Aljabar dan diferensiasi kompleks akan dibuktikan pada bagian berikut, bukan diasumsikan di sini.

## Konstruksi medan kompleks, konjugasi dan modulus (CII19.01)

### Mengapa perlu memperluas bilangan real?

Persamaan $x^2+1=0$ tidak memiliki solusi real, karena setiap kuadrat real tak negatif. Salah satu jalan memperluas sistem tersebut ialah membuat objek baru yang kuadratnya $-1$.

Tetapi mengatakan "definisikan $i$ sebagai akar $-1$" belum cukup. Kita belum membuktikan bahwa objek ini ada. Seperti konstruksi bilangan real, kita akan membangun sistem melalui benda yang sudah ada.

Kata *kompleks* berasal dari Latin *complexus*, sesuatu yang dirangkai. Kata *imajiner* merupakan istilah historis; tidak berarti komponen itu bukan objek matematika yang sah.

### Definisi pasangan terurut

Definisikan $\mathbb C=\mathbb R^2$ sebagai himpunan pasangan terurut $(a,b)$ dari bilangan real. Kesamaan pasangan berarti kedua komponen sama. Definisikan operasi baru:

```math
(a,b)+(c,d)=(a+c,b+d),
\qquad
(a,b)(c,d)=(ac-bd,ad+bc).
```

Penjumlahan dan perkalian komponen di ruas kanan dilakukan di medan real yang telah tersedia.

Nol kompleks adalah $(0,0)$ dan satu kompleks $(1,0)$. Penyisipan $a\mapsto(a,0)$ mempertahankan penjumlahan dan perkalian serta injektif. Dengan mengidentifikasi citra penyisipan ini dengan bilangan real, tetapkan

```math
i=(0,1),\qquad i^2=(-1,0)=-1.
```

Setiap pasangan memiliki bentuk unik $(a,b)=a+bi$. Koordinat $a$ adalah bagian real $\operatorname{Re}z$, dan $b$ adalah bagian imajiner $\operatorname{Im}z$. Ingat $\operatorname{Im}(3-2i)=-2$, bukan $-2i$.

### Verifikasi sifat medan

Penjumlahan komutatif dan asosiatif dari operasi komponen real. Invers aditif pasangan $(a,b)$ adalah $(-a,-b)$; identitas nol diperoleh langsung.

Perkalian komutatif karena $ac-bd=ca-db$ dan $ad+bc=cb+da$. Untuk asosiativitas, salah satu cara ialah representasikan pasangan dengan matriks real

```math
T(a,b)=\begin{pmatrix}a&-b\\b&a\end{pmatrix}.
```

Peta $T$ injektif. Perkalian matriks memberi $T(a,b)T(c,d)=T(ac-bd,ad+bc)$, dan penjumlahan matriks memberi $T(z+w)=T(z)+T(w)$.

Karena perkalian matriks asosiatif dan distributif terhadap penjumlahan, melalui injektivitas $T$ sifat tersebut juga berlaku untuk pasangan. Matriks identitas bersesuaian dengan $(1,0)$.

Untuk pasangan nonnol, $a^2+b^2\gt 0$. Definisikan

```math
(a,b)^{-1}=\left(\frac{a}{a^2+b^2},\frac{-b}{a^2+b^2}\right).
```

Perkalian menurut definisi memberi $(1,0)$. Jadi setiap elemen nonnol mempunyai kebalikan; nol tidak memiliki kebalikan karena produknya selalu nol.

Kini semua aksioma medan berlaku. Manipulasi pecahan dan faktorisasi polinomial sah seperti pada medan lain. Tidak ada pembagi nol: jika $zw=0$ dan $z\ne0$, kalikan kebalikan $z$ untuk menyimpulkan $w=0$.

### Tidak ada urutan medan yang kompatibel

Walaupun unsur kompleks dapat diurutkan secara leksikografis sebagai pasangan, tidak ada urutan total yang membuat $\mathbb C$ menjadi medan terurut.

Andaikan ada. Kuadrat unsur tak nol harus positif, sehingga $i^2=-1\gt 0$. Juga $1=1^2\gt 0$. Jumlah dua bilangan positif harus positif, tetapi $1+(-1)=0$. Kontradiksi.

Jadi simbol $z\lt w$ tidak bermakna sebagai ketaksamaan medan kompleks tanpa mendefinisikan konteks lain. Ketaksamaan yang melibatkan modulus atau bagian real tetap rasional karena besaran itu berupa bilangan real.

### Konjugasi, norma dan kebalikan

Untuk $z=a+bi$, definisikan konjugat kompleks

```math
\overline z=a-bi,\qquad |z|=\sqrt{a^2+b^2}.
```

Konjugasi merupakan refleksi terhadap sumbu real. Modulus adalah jarak Euclidean dari nol; akar yang muncul di sini adalah **akar real nonnegatif** yang telah sah.

Dengan aturan perkalian,

```math
z\overline z=|z|^2,\qquad
\overline{z+w}=\overline z+\overline w,\qquad
\overline{zw}=\overline z\,\overline w.
```

Dua kali konjugasi mengembalikan unsur asal. $z=\overline z$ tepat bila $z$ real. Dari identitas perkalian, untuk $z\ne0$,

```math
z^{-1}=\frac{\overline z}{|z|^2},\qquad
\overline{z^{-1}}=(\overline z)^{-1}.
```

Rumus pembagian ini sekarang memiliki dasar konstruktif; kita tidak sekadar mengalikan simbol formal. Karena

```math
|zw|^2=zw\overline{zw}
=(z\overline z)(w\overline w),
```

dan kedua modulus tak negatif, $|zw|=|z||w|$. Juga $|\overline z|=|z|$.

Bagian real dan imajiner dapat diambil dari konjugat:

```math
\operatorname{Re}z=\frac{z+\overline z}{2},\qquad
\operatorname{Im}z=\frac{z-\overline z}{2i}.
```

**Contoh.** Hitung $(2-3i)/(1+2i)$. Kalikan pembilang dan penyebut dengan $1-2i$. Pembilang $(2-3i)(1-2i)=-4-7i$, penyebut lima. Hasil $-4/5-7i/5$.

### Ketaksamaan segitiga dan identitas jajargenjang

Untuk $z=a+bi$, $w=c+di$, produk dalam Euclidean pasangan adalah $ac+bd=\operatorname{Re}(z\overline w)$. Cauchy–Schwarz memberi $\operatorname{Re}(z\overline w)\leq |z||w|$. Maka

```math
|z+w|^2=|z|^2+2\operatorname{Re}(z\overline w)+|w|^2
\leq (|z|+|w|)^2.
```

Ambil akar nonnegatif, $|z+w|\leq |z|+|w|$. Kesamaan terjadi bila salah satu nol atau keduanya searah (kelipatan real tak negatif satu sama lain).

Dari $z=(z-w)+w$, didapat $|z|-|w|\leq|z-w|$; pertukarkan peran untuk memperoleh ketaksamaan segitiga terbalik:

```math
\big||z|-|w|\big|\leq |z-w|.
```

Untuk identitas jajargenjang, jumlahkan ekspansi $|z+w|^2$ dan $|z-w|^2$. Suku silang saling meniadakan.

```math
|z+w|^2+|z-w|^2=2(|z|^2+|w|^2).
```

Artinya, dalam jajargenjang dengan sisi berupa vektor $z,w$, jumlah kuadrat panjang diagonal sama dengan dua kali jumlah kuadrat panjang dua sisi berbeda.

### Konjugasi pada perluasan kuadrat real

Ada analog konjugasi yang bukan konjugasi kompleks biasa. Ambil bilangan bulat $c$ bukan kuadrat sempurna dan unsur $s$ dengan $s^2=c$ (pilih akar positif bila $c\gt 0$, atau $i\sqrt{-c}$ bila $c\lt 0$). Pada himpunan

```math
K=\{a+bs:a,b\in\mathbb Q\}
```

setiap representasi unik karena $s$ bukan rasional. Untuk $c\gt 0$ ini memakai ketakrasionalan akar bilangan bulat bukan kuadrat: bila $\sqrt c=p/q$ dalam bentuk sederhana, $p^2=cq^2$ memaksa $q=1$ dari faktorisasi prima, lalu $c$ kuadrat. Bila $c\lt 0$, tidak ada akar rasional real.

Peta $J(a+bs)=a-bs$ merupakan automorfisme medan: ia mempertahankan penjumlahan dan perkalian, involutif, serta mempertahankan invers nonnol. Penyebut saat mencari invers adalah $a^2-cb^2\ne0$ untuk unsur nonnol, oleh ketakrasionalan $s$ (atau karena $c\lt 0$).

Bila $c\gt 0$, unsur $K$ semuanya real sehingga konjugasi kompleks biasa identitas, tetapi $J$ dapat mengubah unsur. Jangan menyamakan dua operasi yang berbeda.

Sumber R4 hlm. 539–540 mulai dari koefisien bilangan bulat; penjumlahan dan perkalian memang tertutup pada $\mathbb Z[s]$, tetapi kebalikan tidak selalu demikian (misalnya kebalikan dua adalah $1/2$). Pernyataan tentang invers harus dilakukan dalam medan $K=\mathbb Q(s)$.

Bila polinomial berkoefisien rasional mempunyai akar $a+bs$, penerapan $J$ menunjukkan $a-bs$ juga akar. Kita sudah mengenal argumen analog untuk konjugasi kompleks pada polinomial real.

## Bentuk polar, akar kesatuan, dan geometri kompleks (CII19.02)

### Representasi radius dan sudut

Untuk $z\ne0$, $r=|z|\gt 0$; pasangan $z/r$ berada di lingkaran satuan. Maka ada sudut real $\theta$ dengan

```math
z=r(\cos\theta+i\sin\theta).
```

Singkatan $\operatorname{cis}\theta=\cos\theta+i\sin\theta$ berguna di bab ini. Kita belum mendefinisikan eksponensial kompleks; notasi $e^{i\theta}$ akan mendapat definisi melalui deret sesudah fondasi kompleks selesai.

Radius $r$ unik. Sudut tidak unik: semua argumen adalah $\theta+2k\pi$, $k\in\mathbb Z$. Argumen $0$ tidak terdefinisi untuk $z=0$.

Untuk mendapatkan kuadran yang benar, periksa tanda $a,b$. Ketika $a\gt 0$, $\arctan(b/a)$ sudah sesuai pada interval $(-\pi/2,\pi/2)$. Ketika $a\lt 0$, dapatkan sudut yang benar dengan menambahkan atau mengurangkan $\pi$ sesuai kuadran; ketika $a=0$ gunakan $\pi/2$ atau $-\pi/2$ sesuai tanda $b$.

Argumen berarti penanda sudut posisi, bukan argumentasi logis.

### Perkalian sebagai skala dan rotasi

Identitas penjumlahan sinus dan kosinus memberi

```math
\operatorname{cis}\theta\operatorname{cis}\phi
=\operatorname{cis}(\theta+\phi).
```

Maka perkalian $z\mapsto wz$ dengan $w=s\operatorname{cis}\phi\ne0$ merotasi sudut sebesar $\phi$ dan mengalikan jarak dari nol dengan $s$. Pembagian mengurangi argumen dan membagi modulus.

Dengan induksi,

```math
(r\operatorname{cis}\theta)^n=r^n\operatorname{cis}(n\theta)
```

untuk bilangan bulat $n\geq1$; perluasan untuk bilangan bulat negatif berlaku bila $r\gt 0$, dengan menggunakan invers. Ini teorema De Moivre.

### Akar pangkat $n$

Misalkan $w=s\operatorname{cis}\phi$ dengan $s\gt 0$. Persamaan $z^n=w$ setara dengan

```math
r^n=s,\qquad n\theta=\phi+2k\pi,\quad k\in\mathbb Z.
```

Karena akar positif real $s^{1/n}$ ada dan unik, seluruh solusi adalah

```math
z_k=s^{1/n}\operatorname{cis}\left(\frac{\phi+2k\pi}{n}\right),
\qquad k=0,1,\ldots,n-1.
```

Setiap solusi berbeda: selisih sudut dua indeks dalam rentang ini tidak kelipatan $2\pi$ kecuali indeks sama. Semua indeks lain mengulang salah satu dari daftar. Jadi ada tepat $n$ akar berbeda bila $w\ne0$.

Untuk $w=0$, hanya solusi $z=0$ (dengan multiplicity $n$ sebagai akar polinomial $z^n$). Ini teorema akar pangkat khusus, belum Teorema Fundamental Aljabar untuk polinomial umum.

**Contoh:** akar pangkat tiga dari $-8$ memiliki radius dua dan argumen $(\pi+2k\pi)/3$, sehingga akar-akarnya $1+\sqrt3i,-2,1-\sqrt3i$.

### Akar kuadrat tanpa trigonometri

Untuk $w=a+bi\ne0$, tulis $z=x+iy$ dengan $z^2=w$. Maka $x^2-y^2=a$ dan $2xy=b$. Selain itu $x^2+y^2=|w|=r$. Jadi

```math
x^2=\frac{r+a}{2},\qquad y^2=\frac{r-a}{2}.
```

Jika $b\ne0$, pilih $x\gt 0$ dari rumus pertama, kemudian $y=b/(2x)$; akar lain negatif keduanya. Jika $b=0,a\gt 0$, akar $\pm\sqrt a$; bila $b=0,a\lt 0$, akar $\pm i\sqrt{-a}$; untuk $w=0$ hanya nol.

Jangan memakai simbol $\sqrt w$ tanpa menyatakan apakah ia kumpulan akar atau satu cabang fungsi. Misalnya $\sqrt{w^2}$ tidak otomatis $w$ untuk pilihan cabang tunggal.

### Akar kesatuan primitif

Akar-akar $z^n=1$ membentuk himpunan

```math
\mu_n=\{\zeta^k:k=0,\ldots,n-1\},\qquad
\zeta=\operatorname{cis}(2\pi/n).
```

Mereka terletak di sudut-sudut segi-$n$ beraturan pada lingkaran satuan. Perkalian dan invers tertutup dalam himpunan ini.

Orde $\omega\in\mu_n$ adalah bilangan bulat positif minimum $m$ dengan $\omega^m=1$. Kata *primitif* berarti dapat membangkitkan seluruh akar kesatuan melalui pangkat-pangkatnya; ini setara dengan orde $n$.

Jika $\omega=\zeta^k$, maka $\omega^m=1$ tepat bila $n$ membagi $km$. Dengan $d=\gcd(n,k)$, ini setara dengan $n/d$ membagi $m$. Jadi orde $n/d$, dan $\omega$ primitif tepat bila $\gcd(n,k)=1$. Banyak akar primitif adalah fungsi totient Euler $\varphi(n)$.

Jika $n\gt 1$ dan $\omega^n=1$ dengan $\omega\ne1$,

```math
(1-\omega)\sum_{k=0}^{n-1}\omega^k=1-\omega^n=0,
```

sehingga jumlah tersebut nol. Untuk $\omega=1$, jumlahnya $n$, bukan nol.

### Konjugasi akar polinomial real

Jika $P$ mempunyai koefisien real, maka $\overline{P(z)}=P(\overline z)$. Jadi akar nonreal muncul bersama pasangannya, dan faktor

```math
(z-a-bi)(z-a+bi)=z^2-2az+(a^2+b^2)
```

memiliki koefisien real. Jika akar nonreal $a+bi$ memiliki multiplicity $m$, pasangannya juga demikian oleh penerapan konjugasi pada faktorisasi dan sisa. Kita belum memakai keberadaan semua akar; hanya menyatakan pasangan jika akar sudah ditemukan. Untuk $b\ne0$, kedua akar berbeda dan polinomial real habis dibagi faktor kuadratik ini.

### Lokus kompleks

Kata *lokus* dari Latin *locus*, tempat, adalah himpunan semua titik yang memenuhi syarat tertentu.

- $|z-a|=R$ melukiskan lingkaran berpusat $a$ dengan radius $R\gt 0$.
- $|z-a|=|z-b|$ untuk $a\ne b$ melukiskan garis sumbu tegak lurus ruas $ab$. Jika pusat sama, syarat berlaku untuk seluruh bidang.
- $|z-a|+|z-b|=c$ dengan $a\ne b$ adalah elips jika $c\gt |a-b|$, ruas $ab$ jika $c=|a-b|$, kosong jika $c\lt |a-b|$. Untuk pusat sama, bentuknya lingkaran jika $c\gt 0$, satu titik jika $c=0$, kosong jika negatif.
- $z=-\overline z$ melukiskan sumbu imajiner.
- $z=\overline z^{-1}$ dengan $z\ne0$ melukiskan lingkaran satuan, karena $z\overline z=1$.

**Contoh:** $|z|\leq2-\operatorname{Re}z$. Tulis $z=x+iy$. Syarat mengharuskan $x\leq2$. Kuadratkan kedua sisi nonnegatif: $x^2+y^2\leq4-4x+x^2$, atau $x\leq1-y^2/4$. Syarat terakhir otomatis memberi $x\leq2$. Daerahnya di sebelah kiri parabola termasuk batas. Jika kuadrat dilakukan tanpa memeriksa tanda, dalam soal lain dapat muncul solusi palsu.

### Refleksi terhadap garis miring

Konjugasi merefleksikan terhadap sumbu real. Untuk merefleksikan $z$ terhadap garis melalui nol yang membentuk sudut $\theta$ terhadap sumbu real, rotasikan dahulu dengan faktor $\operatorname{cis}(-\theta)$, konjugasikan, lalu rotasikan kembali dengan $\operatorname{cis}\theta$. Hasilnya

```math
\mathcal R_\theta(z)=\operatorname{cis}\theta\,
\overline{\operatorname{cis}(-\theta)z}
=\operatorname{cis}(2\theta)\overline z.
```

Sebagai contoh untuk $\theta=\pi/6$, faktor akhir adalah $\operatorname{cis}(\pi/3)$. Jika rotasi maju/balik ditentukan melalui akar kuadrat unit yang mempunyai dua nilai, kedua pilihan konsisten (mengganti keduanya dengan negatif) menghasilkan refleksi yang sama. Bila hanya satu pilihan diganti, hasilnya negatif dari refleksi sebelumnya, yakni refleksi terhadap garis tegak lurusnya. Ini alasan mengapa ekspresi dengan akar kuadrat kompleks ambigu tanpa hubungan antar cabang yang dijelaskan.

### Setengah bidang dan jumlah

Misalkan $z_1,\ldots,z_m$ semuanya terletak pada satu **setengah bidang terbuka** yang dibatasi garis melalui nol. Dengan rotasi kompleks satuan, keadaan itu dapat diubah menjadi $\operatorname{Re}(cz_j)\gt 0$ untuk semua $j$. Maka $\operatorname{Re}(c\sum_jz_j)\gt 0$, jadi jumlah tak nol.

Kebalikan dari semua $z_j$ juga berada di suatu setengah bidang terbuka: jika $w_j=cz_j$ mempunyai bagian real positif, maka $\operatorname{Re}(1/w_j)=\operatorname{Re}(w_j)/|w_j|^2\gt 0$. Rotasi balik yang sesuai memberi garis pembatas baru bagi $1/z_j$.

Syarat "terbuka" penting: $1$ dan $-1$ sama-sama berada dalam setengah bidang tertutup yang dibatasi sumbu real, tetapi jumlahnya nol.

Argumen ini nanti membantu memahami lokasi akar turunan polinomial. Di sini cukup membuktikan sifat geometrinya.

## Persamaan kuadrat dan kubik Cardano (CII19.03)

### Kuadrat di dalam medan kompleks

Persamaan $az^2+bz+c=0$, $a\ne0$, ekivalen dengan

```math
(2az+b)^2=b^2-4ac.
```

Setiap bilangan kompleks memiliki akar kuadrat; maka ambil seluruh solusi $r$ dari $r^2=b^2-4ac$, dan tetapkan $z=(-b+r)/(2a)$. Jika diskriminan nol, satu akar berlipat dua. Jika bukan nol, dua akar berbeda.

**Contoh:** $z^2+(2-i)z+(1-2i)=0$. Diskriminan $(2-i)^2-4(1-2i)=-1+4i$. Dengan rumus akar kuadrat nontrigonometri, satu akarnya $r=x+iy$ dengan $x=\sqrt{(\sqrt{17}-1)/2}$ dan $y=2/x$. Maka kedua solusi $z=[-2+i\pm(x+iy)]/2$. Tidak ada alasan kedua solusi harus saling konjugat, karena koefisiennya tidak semuanya real.

Persamaan bikubik atau bentuk khusus lain bisa direduksi ke kuadrat; misalnya $z^4+3z^2+2=0$ memberi $z^2=-1$ atau $-2$, sehingga $z=\pm i,\ \pm\sqrt2 i$.

### Menghilangkan suku kuadrat pada kubik

Kata *kubik* (Latin *cubus*) merujuk derajat tiga. Untuk polinomial kubik, bagi dulu dengan koefisien utama tak nol:

```math
z^3+Az^2+Bz+C=0.
```

Substitusikan $z=y-A/3$. Ekspansi dan pengumpulan koefisien menghasilkan

```math
y^3+py+q=0,\qquad
p=B-\frac{A^2}{3},\qquad q=C-\frac{AB}{3}+\frac{2A^3}{27}.
```

Bentuk ini disebut kubik terdepresi (*depressed cubic*): suku derajat dua telah dihilangkan, bukan persoalan suasana hati.

### Ide Cardano: memisahkan akar menjadi dua suku

Metode yang dikenal sebagai rumus Cardano memakai $y=u+v$. Ekspansi:

```math
(u+v)^3+p(u+v)+q=u^3+v^3+(3uv+p)(u+v)+q.
```

Pilih $uv=-p/3$ untuk menghapus suku campuran. Kita kemudian membutuhkan

```math
u^3+v^3=-q,\qquad u^3v^3=-\frac{p^3}{27}.
```

Jadi $U=u^3,V=v^3$ adalah dua akar (dengan multiplicity) persamaan kuadrat $T^2+qT-p^3/27=0$:

```math
U=-\frac q2+d,\qquad V=-\frac q2-d,\qquad d^2=\Delta=\frac{q^2}{4}+\frac{p^3}{27}.
```

Sekarang perhatian utama: jangan memilih dua akar kubik dari $U$ dan $V$ secara independen. Persamaan $uv=-p/3$ harus dipenuhi.

### Pemilihan cabang yang kompatibel dan kasus nol

Jika $p\ne0$, produk $UV=-p^3/27$ bukan nol, sehingga $U,V$ keduanya bukan nol. Pilih sebarang akar kubik $u$ dari $U$ dan tetapkan $v=-p/(3u)$. Maka $v^3=V$ otomatis.

Dengan $\omega=\operatorname{cis}(2\pi/3)$, seluruh pasangan yang kompatibel untuk pilihan $U$ adalah $(\omega^ku,\omega^{-k}v)$, $k=0,1,2$. Jadi kandidat akar adalah

```math
y_k=\omega^ku+\omega^{-k}v,\qquad k=0,1,2.
```

Mengganti $d$ menjadi $-d$ hanya menukar $U,V$, sehingga pasangan $u,v$ dapat ditukar; himpunan akar tidak berubah.

Jika $p=0$ kita tidak perlu membagi dengan $u$. Persamaan langsung $y^3=-q$; jika $q\ne0$ ada tiga berbeda dari teorema akar pangkat, jika $q=0$ ada akar nol dengan multiplicity tiga.

Untuk $p\ne0$ dan $\Delta=0$, $U=V=-q/2\ne0$. Pilihan $u=v$ tersedia dengan $u^3=-q/2$ dan $u^2=-p/3$: secara eksplisit $u=3q/(2p)$ memenuhi keduanya melalui $\Delta=0$. Maka akar $2u,-u,-u$. Akar kedua berlipat dua. Ini sebabnya kata "tiga solusi" harus dipahami dengan multiplicity; tidak selalu ada tiga nilai berbeda.

### Mengapa daftar Cardano lengkap?

Kita telah memeriksa setiap kandidat adalah akar. Lebih kuat, faktorisasi berikut identitas aljabar:

```math
\prod_{k=0}^2\left(Y-\omega^ku-\omega^{-k}v\right)
=Y^3-3uvY-(u^3+v^3).
```

Untuk memeriksanya, jumlah tiga kandidat nol karena $1+\omega+\omega^2=0$. Jumlah kuadrat mereka $6uv$ karena suku $u^2$ dan $v^2$ hilang dengan jumlah akar kesatuan. Maka jumlah hasil kali pasangan $-3uv$. Produk tiga kandidat $u^3+v^3$ melalui $(u+v)(\omega u+\omega^2v)(\omega^2u+\omega v)$. Jadi identitas berlaku, juga saat beberapa kandidat sama.

Dengan $uv=-p/3$ dan jumlah kubik $-q$, ruas kanan tepat polinomial terdepresi. Karena medan tidak punya pembagi nol, faktor menghasilkan seluruh akar tanpa perlu Teorema Fundamental Aljabar yang belum dibuktikan.

Untuk $p\ne0$, jika dua kandidat sama, misalkan $y_j=y_k$ untuk $j\ne k$, maka pengurangan menghasilkan kaitan antara $u$ dan $v$ dengan faktor akar kesatuan; atau lebih sederhana, faktor berulang memaksa polinomial dan turunannya berbagi akar. Untuk $y^3+py+q$, akar berulang $r$ memenuhi $3r^2+p=0$ dan $r^3+pr+q=0$. Dari $p=-3r^2,q=2r^3$ didapat $\Delta=0$. Jadi $\Delta\ne0$ menjamin tiga akar berbeda.

### Contoh dengan akar berulang

Ambil $y^3-12y+16=0$. $p=-12,q=16$ dan $\Delta=64-64=0$. Di sini $U=V=-8$, pilih $u=v=-2$. Kandidat $-4$ serta $2$ dua kali. Faktorisasi $(y+4)(y-2)^2$.

### Contoh tiga akar real melalui bilangan kompleks

Ambil $y^3-21y+20=0$. $\Delta=100-343=-243$, sehingga $d=9\sqrt3i$. Pilih

```math
u=2+\sqrt3 i,\qquad v=2-\sqrt3 i.
```

Hitung $uv=4+3=7=-p/3$, dan $u^3=-10+9\sqrt3 i,\ v^3=-10-9\sqrt3 i$. Pasangan ini memenuhi $U,V$ untuk $q=20$ dan menghasilkan $y=4$.

Pasangan dengan rotasi $\omega=\frac{-1+\sqrt3 i}{2}$ menghasilkan $y_1=-5,\ y_2=1$. Verifikasi:

```math
(y-4)(y+5)(y-1)=y^3-21y+20.
```

Untuk polinomial dengan konstanta negatif, semua akar merupakan negatif dari tiga akar ini. Contoh ini menunjukkan bahwa perantara kompleks dapat menghasilkan akar real. Fenomena kasus tiga akar real berbeda dengan $\Delta\lt 0$ dikenal sebagai *casus irreducibilis* dalam pembahasan historis Cardano.

### Klasifikasi diskriminan untuk koefisien real

Untuk $p,q$ real, jika $\Delta\gt 0$, $U,V$ real dan ada pasangan akar kubik real dengan produk $-p/3$. Jika $\Delta\ne0$, tiga akar berbeda. Dua lainnya merupakan pasangan kompleks nonreal: untuk $u,v$ real, $\operatorname{Im}(\omega u+\omega^{-1}v)=(\sqrt3/2)(u-v)$, tidak nol karena $U\ne V$.

Jika $\Delta=0$, semua akar real dan ada akar berulang (atau triple bila $p=q=0$).

Jika $\Delta\lt 0$, maka $p\lt 0$ dan $U,V$ merupakan konjugat kompleks. Pilih akar kubik $u$ dari $U$; karena $|U|^2=UV=(-p/3)^3$, $|u|^2=-p/3$. Jadi $v=\overline u$ memenuhi produk yang diperlukan. Setiap kandidat $\omega^ku+\overline{\omega^ku}$ real. Karena $\Delta\ne0$, ketiganya berbeda.

Klasifikasi tanda $\Delta$ ini hanya berlaku bila koefisien real. Untuk $\Delta$ kompleks tidak ada ketaksamaan medan yang sesuai. Pemilihan cabang kompatibel tetap berlaku untuk koefisien kompleks.

## Fungsi kompleks, limit, kontinuitas, dan cabang akar (CII19.04)

### Fungsi sebagai pemetaan dua koordinat

Fungsi $f:D\subseteq\mathbb C\to\mathbb C$ dapat selalu ditulis

```math
f(x+iy)=u(x,y)+iv(x,y)
```

dengan fungsi komponen real $u,v$. Domain mungkin seluruh bidang, cakram, garis, atau himpunan lain.

Grafik lengkap terdiri dari empat koordinat $(x,y,u,v)$. Karena tidak mudah digambar dalam ruang tiga dimensi, kita dapat memakai dua bidang, satu bidang masukan dan satu keluaran. Misalnya $f(z)=z^2$ memetakan lingkaran radius $r$ ke lingkaran radius $r^2$ dengan sudut keluaran dua kali sudut masukan; satu putaran masukan menjadi dua putaran keluaran.

Fungsi $\operatorname{Re}z$ konstan pada garis vertikal, $\operatorname{Im}z$ pada garis horizontal, dan modulus pada lingkaran-lingkaran konsentris. Semua merupakan fungsi real-valued dari variabel kompleks.

### Definisi limit

Untuk titik akumulasi $a$ dari $D$ (agar limit tidak menjadi pernyataan hampa), kita tulis $\lim_{z\to a} f(z)=L$ bila

```math
\forall\varepsilon\gt 0\ \exists\delta\gt 0\ \forall z\in D,\quad
0\lt |z-a|\lt \delta\Longrightarrow |f(z)-L|\lt \varepsilon.
```

$\varepsilon,\delta$ adalah bilangan real positif. Secara geometri, setiap cakram keluaran berpusat $L$ dapat dicapai dengan memilih cakram masukan cukup kecil berpusat $a$, tanpa memasukkan titik pusatnya. Tidak hanya dua arah kiri dan kanan: pendekatan boleh datang melalui semua arah dan lintasan yang tersedia di domain.

Limit unik dengan argumen ketaksamaan segitiga. Jika $L_1,L_2$ berbeda, pilih $\varepsilon=|L_1-L_2|/3$ dan satu titik domain cukup dekat $a$ untuk kedua syarat. Maka $|L_1-L_2|\lt 2|L_1-L_2|/3$, kontradiksi.

Kriteria urutan juga berlaku: limit $L$ tepat bila untuk setiap urutan $z_n\in D\setminus\{a\}$ dengan $z_n\to a$, $f(z_n)\to L$. Arah maju langsung dari definisi; arah balik melalui kontraposisi, memilih titik $0\lt |z_n-a|\lt 1/n$ yang melanggar $\varepsilon$ tetap.

### Buktikan lewat komponen

Jika $f=u+iv$ dan $L=A+iB$, maka

```math
|u-A|\leq |f-L|,\quad |v-B|\leq |f-L|,\quad
|f-L|\leq |u-A|+|v-B|.
```

Maka limit kompleks sama dengan $A+iB$ tepat bila kedua limit komponen masing-masing menuju $A,B$ saat $(x,y)$ menuju koordinat $a$ secara bersama-sama.

Limit komponen ini adalah limit multivariabel, bukan mengambil $x$ dahulu lalu $y$, atau sebaliknya.

**Contoh yang menunjukkan perlunya semua lintasan.** Fungsi $f(x+iy)=x^2y/(x^4+y^2)$ untuk $z\ne0$ bernilai nol di kedua sumbu. Bahkan pada semua garis $y=mx$, limitnya nol: bila $m\ne0$, ekspresi menjadi $mx/(x^2+m^2)\to0$. Namun sepanjang $y=x^2$, nilai $1/2$ untuk $x\ne0$. Jadi limit gagal. Mengecek semua garis saja belum cukup.

**Contoh positif.** Untuk $z\ne0$, ambil $f(z)=z^3/\overline z$. Modulusnya $|z|^2$, sehingga $f(z)\to0$ di nol. Pilih $\delta=\sqrt\varepsilon$; tidak diperlukan analisis arah.

### Hukum limit dan kontinuitas

Penjumlahan, perkalian, dan kebalikan nonnol mengikuti ketaksamaan modulus sama seperti untuk bilangan real.

Sebagai contoh, jika $f\to A$ dan $g\to B$, maka $f$ terbatas dekat titik ($|f|\leq|A|+1$ untuk lingkungan cukup kecil). Gunakan

```math
|fg-AB|\leq |f|\,|g-B|+|B|\,|f-A|.
```

Jika $B\ne0$, dekat titik kita punya $|g-B|\lt |B|/2$, sehingga $|g|\geq |B|/2$ dan

```math
\left|\frac1g-\frac1B\right|
=\frac{|g-B|}{|g||B|}\leq\frac{2|g-B|}{|B|^2}.
```

Jadi kebalikan dan pembagian sah selama limit penyebut tidak nol.

Kontinuitas di $a\in D$ berarti setiap $\varepsilon\gt 0$ mempunyai $\delta\gt 0$ sehingga untuk semua $z\in D$ dengan $|z-a|\lt \delta$, $|f(z)-f(a)|\lt \varepsilon$. Jika titik itu terisolasi, kontinuitas otomatis; jika merupakan titik akumulasi, ini ekivalen dengan limit sama dengan nilai fungsi. 

Polinomial kompleks kontinu di seluruh bidang, fungsi rasional kontinu pada titik penyebut tak nol. Konjugat dan modulus kontinu karena

```math
|\overline z-\overline w|=|z-w|,\qquad
\big||z|-|w|\big|\leq|z-w|.
```

Jika $f$ kontinu pada bidang atau sebagian bidang, restriksi pada kurva kontinu juga kontinu. Tetapi kontinuitas di setiap garis koordinat secara terpisah tidak cukup untuk menjamin kontinuitas bersama; contoh lintasan parabola tadi menjelaskannya.

### Argumen dan cabang

Argumen adalah banyak nilai $\theta+2k\pi$. Kita dapat **memilih** salah satu sebagai fungsi tunggal, misalnya nilai di $(-\pi,\pi]$. Ini dikenal sebagai argumen utama dalam salah satu konvensi. Ia kontinu di bidang terpotong $\mathbb C\setminus(-\infty,0]$, tetapi mengalami lompatan pada sumbu real negatif ketika dilihat sebagai fungsi di semua $z\ne0$.

Coba dekati $-1$ melalui bagian atas dan bawah lingkaran satuan. Argumen utama masing-masing mendekati $\pi$ dan $-\pi$. Selisih $2\pi$ besar, walaupun titik dalam bidang mendekati titik sama.

Memilih interval $[0,2\pi)$ memindahkan jahitan (branch cut) ke sumbu real nonnegatif. Ini tidak menghilangkan masalah global.

Istilah *cabang* (*branch*) berarti salah satu pilihan fungsi tunggal dari hubungan yang memiliki banyak keluaran potensial.

### Akar kontinu pada bidang terpotong

Di $D=\mathbb C\setminus(-\infty,0]$, argumen $\Theta(z)\in(-\pi,\pi)$ kontinu. Salah satu pembuktian eksplisit: tulis $z=x+iy$, $r=|z|$. Karena $x+r\gt 0$ pada $D$,

```math
\Theta(z)=2\arctan\left(\frac{y}{r+x}\right).
```

Identitas sudut setengah menunjukkan $\cos\Theta=x/r,\ \sin\Theta=y/r$. Ruas kanan komposisi fungsi kontinu di domain itu.

Untuk $n\geq2$,

```math
g(z)=|z|^{1/n}\operatorname{cis}(\Theta(z)/n)
```

merupakan cabang akar pangkat $n$ kontinu pada $D$. Semua cabang kontinu lain pada domain terhubung ini berbeda dari $g$ dengan satu faktor akar kesatuan konstan: hasil bagi dua cabang kontinu mengambil nilai dalam himpunan terpisah hingga $\mu_n$, sehingga konstan pada setiap komponen terhubung. Ini tidak menyatakan ada cabang kontinu bila potongan dihapus.

Untuk akar kuadrat, pilihan cabang juga dapat diberikan oleh rumus aljabar dengan bagian real positif di domain ini. Pada sumbu real negatif, dua pendekatan sisi memberi batas berbeda: dari atas menuju $+i\sqrt{|x|}$, dari bawah menuju $-i\sqrt{|x|}$. Cabang tidak dapat diteruskan secara kontinu sekaligus dari kedua sisi.

### Bukti mustahil memilih akar kontinu di seluruh lingkaran satuan

Kita sudah tahu setiap bilangan nonnol memiliki tepat $n$ akar. Apakah bisa memilih salah satunya secara kontinu untuk seluruh lingkaran satuan? Tidak untuk $n\geq2$.

Andaikan $g:S^1\to\mathbb C$ kontinu dan $g(z)^n=z$. Karena $|g(z)|^n=1$, semua keluarannya juga bermodulus satu.

Definisikan $\gamma(t)=\operatorname{cis}t$ pada $[0,2\pi]$. Fungsi

```math
h(t)=\frac{g(\gamma(t))}{\operatorname{cis}(t/n)}
```

kontinu dan $h(t)^n=1$. Maka nilainya hanya berada dalam himpunan akar kesatuan $\mu_n$ yang terdiri dari berhingga banyak titik terpisah.

Fungsi kontinu pada interval dengan citra hingga harus konstan: jika dua nilai berbeda muncul, salah satu komponen real atau imajiner memiliki dua nilai berbeda; teorema nilai antara akan memaksanya mengambil tak hingga banyak nilai, kontradiksi.

Jadi $h(t)=h(0)$ untuk semua $t$. Tetapi $\gamma(0)=\gamma(2\pi)=1$, sehingga $g(\gamma(0))=g(\gamma(2\pi))$. Persamaan $h$ konstan justru memberi

```math
g(\gamma(2\pi))=g(\gamma(0))\operatorname{cis}(2\pi/n).
```

Karena $g(1)\ne0$ dan $\operatorname{cis}(2\pi/n)\ne1$, kontradiksi.

Jadi tidak ada pilihan akar kontinu global pada lingkaran satuan, apalagi seluruh bidang tak nol. Namun pilihan fungsi tunggal yang tidak kontinu global tetap **ada**, misalnya pilih suatu argumen utama. Bedakan keberadaan solusi per titik, pilihan fungsi, dan kontinuitas pilihan tersebut.

Bukti bahwa argumen kontinu global tidak ada sejenis: andaikan $\Theta(\operatorname{cis}t)$ kontinu, selisihnya dengan $t$ mengambil nilai di $2\pi\mathbb Z$, sehingga konstan oleh nilai antara. Di ujung $0,2\pi$ fungsi harus bernilai sama karena titik sama, sedangkan selisih konstan menuntut beda $2\pi$.

### Kekompakan di bidang kompleks

Bilangan kompleks adalah pasangan real dengan norma Euclidean. Persegi panjang tertutup

```math
K=\{x+iy:a\leq x\leq b,\ c\leq y\leq d\}
```

memiliki sifat setiap urutan di dalamnya mempunyai subsekuens konvergen dengan limit tetap di dalam. Salah satu bukti: dari urutan bagian real yang terbatas pilih subsekuens konvergen, lalu dari bagian imajiner subsekuens itu pilih lagi subsekuens konvergen. Kedua bagian konvergen bersama dan interval tertutup menahan limitnya.

Pembuktian geometris langsung memakai pembelahan bergantian secara vertikal dan horizontal. Bila suatu himpunan titik dalam persegi panjang tak hingga, sedikitnya salah satu bagian tertutup hasil pembelahan masih memuat tak hingga titik. Ulangi; diperoleh persegi panjang bersarang dengan lebar dan tinggi menuju nol. Kelengkapan real memberi tepat satu titik pada perpotongan. Pilih titik-titik berbeda dari himpunan secara bertahap dalam persegi panjang tersebut; jaraknya ke titik perpotongan menuju nol. Jadi titik perpotongan adalah titik akumulasi, bahkan bila bukan anggota himpunan asal.

Lebih umum, himpunan tertutup dan berbatas di $\mathbb C$ mempunyai sifat yang sama: tempatkan dalam persegi panjang tertutup, pilih subsekuens konvergen, lalu gunakan ketertutupan untuk mempertahankan limit di himpunan.

### Teorema ekstrem modulus

Jika $f:K\to\mathbb C$ kontinu pada himpunan kompak tak kosong, maka $f$ terbatas. Andaikan tidak, pilih $z_n$ dengan $|f(z_n)|\gt n$. Kekompakan memberi subsekuens $z_{n_k}\to z_*\in K$, kontinuitas memberi $f(z_{n_k})\to f(z_*)$, sehingga modulusnya terbatas. Kontradiksi.

Fungsi real $\lvert f\rvert$ kontinu. Misalkan $M=\sup_{z\in K}|f(z)|$, yang ada dari kelengkapan real. Pilih $z_n$ sehingga $|f(z_n)|\gt M-1/n$. Ambil subsekuens konvergen ke $z_*\in K$. Kontinuitas menunjukkan $|f(z_*)|=M$. Bukti untuk minimum analog dengan infimum.

Karena kompleks tidak mempunyai urutan medan, tidak tepat mengatakan $f$ kompleks "mempunyai nilai maksimum" tanpa menentukan besaran yang diukur. Yang dipastikan adalah maksimum dan minimum modulus (atau ekstrem fungsi bernilai real lain).

Ini tidak menyatakan bahwa maksimum modulus selalu di batas domain; teorema maksimum modulus untuk fungsi holomorf adalah hasil lain dengan hipotesis tambahan. Di sini hanya teorema nilai ekstrem berbasis kekompakan dan kontinuitas.

### Nilai antara dan jebakannya

Jika $f$ bernilai real kontinu pada daerah konveks (misalnya persegi panjang), setiap dua titik $z,w$ di domain dihubungkan ruas $z+t(w-z)$. Fungsi satu variabel $t\mapsto f(z+t(w-z))$ kontinu, sehingga setiap nilai real di antara $f(z)$ dan $f(w)$ dicapai.

Untuk fungsi kompleks tidak ada urutan yang sama. Bahkan klaim "setiap titik pada ruas antara dua nilai keluaran dicapai" tidak benar. Contohnya $f(z)=\operatorname{cis}(\operatorname{Re}z)$ pada persegi panjang $\{x+iy:0\leq x\leq\pi,\ 0\leq y\leq1\}$. Ia mengambil nilai $1$ dan $-1$, tetapi tidak pernah nol karena seluruh citra bermodulus satu.

Kekompakan dan akar pangkat yang telah dibuktikan memberikan fondasi berikutnya: pembuktian keberadaan akar setiap polinomial kompleks nonkonstan. Kita belum melakukan pembuktian umum tersebut di bagian ini.

## Latihan bertingkat

### Medan, konjugasi, dan modulus

1. Hitung $(4-2i)+(1+5i)$ dan $(4-2i)(1+5i)$.
2. Hitung $(3+i)/(2-i)$.
3. Cari invers $-2+3i$.
4. Buktikan $i^4=1$ dan hitung $i^{47}$.
5. Untuk $z=-4+3i$, tulis $\overline z$, $|z|$, $\operatorname{Re}z$, dan $\operatorname{Im}z$.
6. Jika $z,w$ nonnol dan $zw=0$, peroleh kontradiksi dari aksioma medan.
7. Buktikan $|z/w|=|z|/|w|$ untuk $w\ne0$.
8. Buktikan identitas jajargenjang, dan evaluasi kedua ruas untuk $z=2-i,w=1+3i$.
9. Kapan $|z+w|=|z|+|w|$? Jelaskan dengan Cauchy–Schwarz dan tanda produk dalam.
10. Buktikan tidak ada urutan medan kompleks.
11. Dalam $\mathbb Q(\sqrt3)$, cari citra $2+\sqrt3$ oleh konjugasi kuadrat dan kebalikannya.
12. Jelaskan mengapa $\mathbb Z[\sqrt5]$ bukan medan sekalipun tertutup terhadap penjumlahan dan perkalian.

### Polar, akar, dan lokus

13. Tentukan modulus serta semua argumen $-1-\sqrt3i$.
14. Hitung $(1-\sqrt3i)^4$ melalui bentuk polar.
15. Hitung semua akar pangkat tiga dari $27i$.
16. Hitung semua akar pangkat empat dari $-16$.
17. Temukan akar kuadrat $5-12i$ tanpa trigonometri.
18. Temukan akar pangkat enam dari satu dan banyak akar primitifnya.
19. Tentukan orde $\operatorname{cis}(2\pi\cdot6/15)$.
20. Hitung banyak akar kesatuan primitif untuk $n=12$.
21. Jika $\omega=\operatorname{cis}(2\pi/5)$, hitung $1+\omega+\omega^2+\omega^3+\omega^4$ dan $1+\omega^2+\omega^4+\omega^6+\omega^8$.
22. Deskripsikan lokus $|z-2i|=3$.
23. Deskripsikan lokus $|z-1|=|z+3|$.
24. Deskripsikan $|z-1|+|z+1|=2$ dan $=1$.
25. Deskripsikan daerah $|z|\lt 3-\operatorname{Re}z$.
26. Deskripsikan lokus $z\overline z=4$ dan $z+\overline z=0$.
27. Buktikan bila bilangan kompleks terletak dalam setengah bidang terbuka yang dibatasi garis melalui nol, jumlahnya tidak nol.
28. Jika $z_1,z_2,z_3$ nonnol, modulusnya sama, dan jumlahnya nol, buktikan ketiganya adalah titik sudut segitiga sama sisi.

### Kuadrat dan kubik

29. Selesaikan $z^2-2iz-5=0$.
30. Selesaikan $z^2+(1+i)z+i=0$.
31. Selesaikan $z^4+5z^2+4=0$.
32. Selesaikan sistem $(1+i)x+y=2$, $x+(1-i)y=i$.
33. Jika $3-2i$ akar polinomial real, beri faktor kuadratik real yang terkait.
34. Depresikan kubik $z^3+6z^2+9z+1=0$ dan berikan hubungan $z,y$.
35. Selesaikan $y^3-27=0$.
36. Selesaikan $y^3-3y+2=0$ dan jelaskan multiplicity.
37. Selesaikan $y^3-7y+6=0$ dengan metode Cardano (boleh gunakan tebakan pasangan dari akar kubik kompleks, lalu verifikasi).
38. Untuk $y^3+3y-4=0$, pilih pasangan Cardano real kompatibel dan tulis seluruh akar.
39. Mengapa tidak sah memilih akar kubik $U,V$ secara terpisah? Berikan contoh pada $y^3-3y+2=0$.
40. Buktikan jika kubik terdepresi memiliki akar berulang maka $\Delta=0$.

### Limit, kontinuitas, dan cabang

41. Hitung $\lim_{z\to2-i}(z^2+\overline z)$.
42. Hitung $\lim_{z\to0}z^2/\overline z$.
43. Tunjukkan $\lim_{z\to0} z/\overline z$ tidak ada.
44. Untuk $f(x+iy)=xy/(x^2+y^2)$ di $z\ne0$, cek dua lintasan yang membuktikan limit tidak ada di nol.
45. Periksa kontinuitas $f(z)=\overline z^2/(1+|z|^2)$ hingga seluruh bidang.
46. Tuliskan cabang akar pangkat tiga kontinu pada bidang tanpa sumbu real negatif, nyatakan interval argumennya.
47. Hitung nilai cabang akar kuadrat utama di $z=1+i$.
48. Jelaskan lompatan argumen utama pada sumbu real negatif melalui lingkaran satuan.
49. Buktikan tidak ada akar kontinu pangkat dua pada lingkaran satuan.
50. Buktikan komposisi $t\mapsto f(z_0+tv)$ kontinu untuk $f$ kontinu dan ruas yang termuat dalam domain.
51. Buktikan setiap urutan kompleks terbatas mempunyai subsekuens konvergen.
52. Tentukan maksimum dan minimum modulus $f(z)=z-2$ pada cakram tertutup $|z|\leq1$.
53. Berikan contoh fungsi kompleks kontinu yang mengambil nilai $i,-i$ tetapi tidak mengambil titik tengah ruas keduanya.
54. Berikan contoh fungsi kontinu yang tak mencapai supremum modulus pada himpunan berbatas tetapi tidak tertutup.
55. Jika dua cabang kontinu akar pangkat empat pada domain terhubung memiliki akar pangkat empat sama di setiap titik dan fungsi yang diakarkan tak nol, buktikan hasil bagi keduanya konstan.

## Penyelesaian latihan

### Medan, konjugasi, dan modulus

1. Jumlah $5+3i$. Produk $4+20i-2i-10i^2=14+18i$.
2. Kalikan konjugat $2+i$: pembilang $6+3i+2i+i^2=5+5i$, penyebut lima; hasil $1+i$.
3. Konjugat $-2-3i$, modulus kuadrat 13, hasil $(-2-3i)/13$.
4. $i^4=(i^2)^2=1$. Karena $47=4\cdot11+3$, hasil $i^3=-i$.
5. Konjugat $-4-3i$, modulus lima, bagian real $-4$, bagian imajiner tiga.
6. Jika $z\ne0$, kalikan $z^{-1}$ pada $zw=0$ memberi $w=0$, kontradiksi.
7. $|w^{-1}|=1/|w|$ karena $|ww^{-1}|=1$; gunakan multiplicativitas pada $zw^{-1}$.
8. Buka dua kuadrat modulus; suku silang $+2\operatorname{Re}(z\overline w)$ dan negatifnya saling meniadakan. Di contoh, $z+w=3+2i$ bermodulus kuadrat 13, $z-w=1-4i$ bermodulus kuadrat 17. Jumlah 30; dua kali jumlah kuadrat sisi $2(5+10)=30$.
9. Jika salah satu nol, kesamaan otomatis. Jika keduanya nonnol, kesamaan memerlukan $\operatorname{Re}(z\overline w)=|z||w|$. Cauchy–Schwarz pada vektor real memberi ketergantungan linear, dan tanda positif memastikan kelipatan positif, bukan negatif.
10. Andaikan terurut. Kuadrat nonnol positif, maka $1\gt 0$ dan $-1=i^2\gt 0$, jumlahnya nol. Bertentangan dengan penjumlahan positif.
11. Konjugasi kuadrat mengirim $2+\sqrt3$ ke $2-\sqrt3$. Karena produknya satu, kebalikan unsur awal juga $2-\sqrt3$.
12. Dua anggota tetapi invers $1/2$ bukan bentuk $a+b\sqrt5$ dengan $a,b$ bulat: keunikan bentuk rasional memaksa $b=0,a=1/2$. Jadi operasi invers tidak tertutup.

### Polar, akar, dan lokus

13. Modulus dua; sudut $4\pi/3+2k\pi$, $k\in\mathbb Z$ (atau $-2\pi/3+2k\pi$).
14. Bentuk $2\operatorname{cis}(-\pi/3)$. Pangkat empat $16\operatorname{cis}(-4\pi/3)=-8+8\sqrt3i$.
15. Radius tiga, sudut $\pi/6,5\pi/6,3\pi/2$. Akar $3\sqrt3/2+3i/2,-3\sqrt3/2+3i/2,-3i$.
16. Radius dua, sudut $\pi/4,3\pi/4,5\pi/4,7\pi/4$. Akar $\sqrt2(1+i),\sqrt2(-1+i),\sqrt2(-1-i),\sqrt2(1-i)$.
17. $r=13$. $x^2=9,y^2=4$, dan $2xy=-12$. Pilih $x=3,y=-2$; akar $\pm(3-2i)$.
18. $\operatorname{cis}(k\pi/3)$, $k=0,\ldots,5$. Primitif hanya $k=1,5$, sebanyak dua.
19. $\gcd(6,15)=3$, orde $15/3=5$.
20. Indeks relatif prima dengan 12 di rentang nol hingga sebelas adalah $1,5,7,11$. Banyak empat.
21. Keduanya nol karena $\omega^5=1$, $\omega\ne1$, dan $\omega^2\ne1$ juga akar kesatuan kelima.
22. Lingkaran pusat $(0,2)$ radius tiga.
23. Sumbu tegak lurus ruas pusat satu dan negatif tiga, yakni garis $x=-1$.
24. Kasus jumlah jarak dua adalah ruas $[-1,1]$ pada sumbu real karena kesamaan ketaksamaan segitiga. Kasus satu kosong, karena jarak antar pusat dua.
25. Tulis $x^2+y^2\lt (3-x)^2$ dengan syarat $x\lt 3$. Ini menghasilkan $x\lt (9-y^2)/6=3/2-y^2/6$ yang otomatis memenuhi $x\lt 3$. Daerah sebelah kiri parabola, tanpa batas.
26. Syarat pertama lingkaran radius dua. Syarat kedua $2\operatorname{Re}z=0$, yakni sumbu imajiner. Jika kedua syarat sekaligus, titik $\pm2i$.
27. Rotasi satuan $c$ membawa setengah bidang terbuka ke $\operatorname{Re}(cz)\gt 0$. Jumlah bagian real positif, jadi $c\sum z_j\ne0$ dan $\sum z_j\ne0$.
28. Bagi semua $z_j$ dengan $z_1$ (rotasi dan penskalaan), sehingga satu titik menjadi satu, dua lainnya $\alpha,\beta$ dengan modulus satu dan $1+\alpha+\beta=0$. Maka $|\beta|^2=|1+\alpha|^2=2+2\operatorname{Re}\alpha=1$. Jadi $\operatorname{Re}\alpha=-1/2$, bagian imajiner $\pm\sqrt3/2$; $\beta$ pasangan lain. Semuanya akar kesatuan ketiga dan berjarak sama. Kembalikan skala/rotasi.

### Kuadrat dan kubik

29. $(z-i)^2=4$, sehingga $z=i\pm2$.
30. Faktor $(z+1)(z+i)$, akar $-1,-i$.
31. Suku $z^2$ memenuhi $(z^2+1)(z^2+4)=0$, akar $\pm i,\pm2i$.
32. Dari $y=2-(1+i)x$, substitusi kedua memberi $x+(1-i)(2-(1+i)x)=i$, yaitu $-x+2-2i=i$. Jadi $x=2-3i$, $y=2-(1+i)(2-3i)=-3+i$.
33. Pasangannya $3+2i$. Faktor $z^2-6z+13$.
34. $z=y-2$, $p=9-36/3=-3$, $q=1-6\cdot9/3+2\cdot216/27=-1$. Bentuk $y^3-3y-1=0$.
35. $y=3\operatorname{cis}(2k\pi/3)$ untuk $k=0,1,2$: $3,-3/2\pm3\sqrt3i/2$.
36. $\Delta=1-1=0$, pilih $u=v=-1$, hasil $-2,1,1$. Faktor $(y+2)(y-1)^2$, akar satu berlipat dua.
37. $p=-7,q=6$, $\Delta=9-343/27=-100/27$. Akar $U,V=-3\pm(10\sqrt3/9)i$. Pilih $u=1+2\sqrt3 i/3$ dan $v=\overline u$. Maka $uv=7/3$, $u^3=1-4+(2\sqrt3-8\sqrt3/9)i=-3+10\sqrt3 i/9$. Jadi $y_0=2$. Rotasi kompatibel memberi $y_1=-3,y_2=1$. Verifikasi $(y-2)(y+3)(y-1)=y^3-7y+6$.
38. $p=3,q=-4,\Delta=5$. Ambil $u=\sqrt[3]{2+\sqrt5}$ real positif dan $v=-1/u$, akar kubik real $2-\sqrt5$. Maka $y_0=u+v=1$ karena $(u+v)^3+3(u+v)-4=0$ dan $y^3+3y-4$ naik ketat, mempunyai akar satu. Dua lainnya dari faktor $(y-1)(y^2+y+4)$ adalah $(-1\pm i\sqrt{15})/2$.
39. Di soal 36, $U=V=-1$. Pilih $u=-1$, $v=-\omega$ secara independen; keduanya berpangkat tiga $-1$, tetapi $uv=\omega\ne1=-p/3$. Penjumlahan $-1-\omega$ bukan akar karena identitas $(u+v)^3-3(u+v)+2=3(uv-1)(u+v)$ dan kedua faktor tak nol.
40. Akar berulang $r$ membuat turunan polinomial nol, jadi $p=-3r^2$. Persamaan polinomial memberi $q=2r^3$. Maka $\Delta=q^2/4+p^3/27=r^6-r^6=0$.

### Limit, kontinuitas, dan cabang

41. Kontinuitas memberi $(2-i)^2+(2+i)=3-4i+2+i=5-3i$.
42. Modulus hasil bagi $|z|^2/|z|=|z|$, menuju nol. Jadi limit nol.
43. Sepanjang real nonnol, rasio satu; sepanjang imajiner murni nonnol, rasio negatif satu. Tidak ada limit tunggal.
44. Sepanjang $y=0$, nilai nol. Sepanjang $y=x$, rasio $1/2$. Tidak ada limit.
45. Konjugasi, modulus, dan operasi polinomial kontinu; penyebut $1+|z|^2\geq1$ tidak pernah nol. Jadi kontinu seluruhnya.
46. Pilih $\Theta(z)\in(-\pi,\pi)$ pada bidang tanpa $(-\infty,0]$, definisikan $g(z)=|z|^{1/3}\operatorname{cis}(\Theta(z)/3)$. Fungsi kontinu karena komponennya kontinu, dan $g^3=z$ oleh De Moivre.
47. Modulus $r=\sqrt2$ dan argumen $\pi/4$, maka cabang utama $2^{1/4}\operatorname{cis}(\pi/8)$. Secara aljabar bagian real $\sqrt{(\sqrt2+1)/2}\gt 0$, bagian imajiner $\sqrt{(\sqrt2-1)/2}\gt 0$.
48. Mendekati sudut $\pi$ dari bawah memberi argumen hampir $\pi$; mendekati dari sisi sudut sedikit lebih besar dari $\pi$ harus ditulis sudut hampir $-\pi$ dalam interval utama. Kedua lintasan mendekati titik $-1$, tetapi limit argumen berbeda.
49. Andaikan $g(\operatorname{cis}t)^2=\operatorname{cis}t$. Hasil bagi $h(t)=g(\operatorname{cis}t)/\operatorname{cis}(t/2)$ kontinu dan hanya mengambil nilai $\pm1$, sehingga konstan. Di $t=2\pi$ dan nol, persamaan untuk $g$ menuntut nilai sama, tetapi faktor $\operatorname{cis}\pi=-1$ membuatnya negatif. Kontradiksi.
50. Peta affine $t\mapsto z_0+tv$ kontinu; komposisi dengan $f$ kontinu pada setiap $t$ yang berada di interval domain tersebut.
51. Bagian real dan imajiner masing-masing terbatas. Pilih subsekuens bagian real konvergen menggunakan BW real, kemudian subsekuens lanjut dengan bagian imajiner konvergen. Kedua komponen konvergen, sehingga norma selisih kompleks menuju nol.
52. $|z-2|\leq|z|+2\leq3$, tercapai di $z=-1$. Ketaksamaan terbalik $|z-2|\geq2-|z|\geq1$, tercapai di $z=1$. Maka maksimum modulus tiga, minimum satu.
53. $f(x+iy)=\operatorname{cis}x$ pada persegi panjang $-\pi/2\leq x\leq\pi/2,\ 0\leq y\leq1$. Ia mengambil $i,-i$, tetapi nol tidak tercapai karena semua modulus satu.
54. $f(z)=z$ pada cakram terbuka $|z|\lt 1$. Supremum modulus satu, tidak dicapai.
55. Hasil bagi $h=g_1/g_2$ kontinu karena penyebut tak nol, dan $h^4=1$, sehingga mengambil nilai dalam himpunan hingga $\{1,-1,i,-i\}$. Pada domain terhubung, citra kontinu terhubung; himpunan hingga dengan lebih dari satu titik tidak terhubung. Secara elementer, tiap preimage nilai tersebut terbuka relatif (isolasi nilai) dan komplemennya juga terbuka, sehingga jika dua preimage tak kosong domain terpisah. Maka konstan.

## Evaluasi mandiri

1. Bangun perkalian kompleks dari matriks real $T(a,b)$, buktikan asosiativitas, distributivitas, dan kebalikan, serta jelaskan mengapa ini bukan argumen sirkular.
2. Temukan semua akar pangkat lima dari $32\operatorname{cis}(\pi/2)$, lalu jelaskan jarak sudut antar akar.
3. Tentukan semua akar kesatuan kedelapan yang primitif, serta jumlah keempatnya.
4. Selesaikan $z^2+(2+2i)z+2i=0$ dan klasifikasikan kedua akar.
5. Gunakan Cardano untuk $y^3-9y+10=0$. Tulis pasangan $u,v$ kompatibel dan faktorisasi lengkap.
6. Untuk kubik terdepresi dengan $p\ne0$, buktikan rumus faktorisasi tiga kandidat Cardano, termasuk kasus $\Delta=0$.
7. Teliti limit $f(x+iy)=x^2y/(x^4+y^2)$ pada nol melalui semua garis dan satu lintasan nonlinier; simpulkan.
8. Buktikan tidak ada pemilihan argumen kontinu pada seluruh lingkaran satuan. Jelaskan cara membentuk cabang argumen kontinu pada bidang terpotong.
9. Buktikan teorema ekstrem modulus untuk fungsi kompleks kontinu pada himpunan tertutup berbatas tak kosong di $\mathbb C$.
10. Tentukan lokus $|z-2|+|z+2|=6$ dan berikan contoh yang membedakan konjugasi kompleks dengan konjugasi kuadrat real.

## Penyelesaian evaluasi

1. Bentuk matriks $T(a,b)=\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ dan amati hasil kali dua matriks itu $T(ac-bd,ad+bc)$; jumlah pun mempunyai bentuk $T(a+c,b+d)$. Jadi himpunan matriks ini tertutup terhadap operasi. Matriks menentukan $a,b$ dengan unik, sehingga asosiativitas dan distributivitas matriks real diturunkan ke pasangan. Untuk $(a,b)\ne(0,0)$, determinan $a^2+b^2\gt 0$; invers matriks memberi $T(a/(a^2+b^2),-b/(a^2+b^2))$, masih di himpunan. Identitas matriks adalah $T(1,0)$. Argumen hanya memakai aljabar matriks real, bukan mengasumsikan medan kompleks sebelum dibangun.
2. Modulus akar $32^{1/5}=2$ dan semua akar $2\operatorname{cis}(\pi/10+2k\pi/5)$, $k=0,1,2,3,4$. Selisih sudut berurutan $2\pi/5$, termasuk sela dari akar terakhir kembali ke pertama modulo satu putaran.
3. Indeks yang relatif prima terhadap delapan adalah $1,3,5,7$. Jadi akar $\operatorname{cis}(\pi/4),\operatorname{cis}(3\pi/4),\operatorname{cis}(5\pi/4),\operatorname{cis}(7\pi/4)$. Akar-akar berpasangan antipodal (indeks beda empat), jumlah nol.
4. Diskriminan $(2+2i)^2-8i=8i-8i=0$, sehingga satu akar berulang $z=-1-i$ dengan multiplicity dua. Frasa kedua akar merujuk dua salinan, bukan dua nilai berbeda.
5. $p=-9,q=10,\Delta=25-27=-2$, sehingga $U=-5+\sqrt2 i,V=\overline U$. Pilih $u=1+\sqrt2 i$, $v=1-\sqrt2 i$; produk tiga, dan $u^3=1-6+i(3\sqrt2-2\sqrt2)=-5+\sqrt2 i$. Maka $y_0=2$. Rotasi kompatibel memberi $-1-\sqrt6$ dan $-1+\sqrt6$, sehingga faktorisasi $(y-2)(y^2+2y-5)$. Semuanya real dan berbeda.
6. Dengan $\omega^3=1$ dan $1+\omega+\omega^2=0$, kandidat $r_k=\omega^ku+\omega^{-k}v$ mempunyai jumlah nol, jumlah kuadrat $6uv$, sehingga jumlah produk pasangan $-3uv$. Produknya $(u+v)(\omega u+\omega^2v)(\omega^2u+\omega v)=(u+v)(u^2-uv+v^2)=u^3+v^3$. Maka $\prod(Y-r_k)=Y^3-3uvY-(u^3+v^3)=Y^3+pY+q$. Identitas berlaku bahkan jika beberapa kandidat sama. Jika $\Delta=0,p\ne0$, pilih $u=v=3q/(2p)$, yang kuadrat dan kubiknya memenuhi syarat; menghasilkan $2u,-u,-u$.
7. Pada garis $y=mx$ dengan $m\ne0$, ekspresi menjadi $mx/(x^2+m^2)$ untuk $x\ne0$, menuju nol. Pada $m=0$ atau garis vertikal $x=0$, nilai nol. Tetapi sepanjang $y=x^2$, $x\ne0$, nilai $1/2$. Jadi tidak ada limit walaupun semua garis memberikan limit sama.
8. Jika argumen kontinu $\Theta$ ada pada lingkaran, fungsi $h(t)=\Theta(\operatorname{cis}t)-t$ kontinu dan mengambil nilai di $2\pi\mathbb Z$. Oleh teorema nilai antara ia konstan. Maka $\Theta(\operatorname{cis}2\pi)-\Theta(\operatorname{cis}0)=2\pi$, bertentangan dengan titik masukan sama. Pada bidang tanpa sumbu real negatif, rumus $\Theta=2\arctan(y/(|z|+x))$ kontinu karena penyebut positif, dan identitas sudut setengah menunjukkan bahwa ia memang argumen. Interval nilainya $(-\pi,\pi)$.
9. Himpunan tertutup berbatas adalah kompak dalam arti urutan: masukkan ke persegi panjang berbatas, pilih subsekuens konvergen dari masing-masing komponen dengan BW real, lalu limit tetap dalam himpunan oleh ketertutupan. Jika modulus tidak terbatas, pilih titik dengan modulus keluaran lebih besar dari $n$; subsekuens konvergen dan kontinuitas bertentangan dengan pertumbuhan itu. Karena modulus real kontinu dan terbatas, supremum dan infimum ada. Pilih urutan mendekati tiap ekstrem, ambil subsekuens konvergen dalam domain; kontinuitas memberi titik pencapaian.
10. Pusat $\pm2$ pada sumbu real terpisah sejauh empat, jumlah jarak enam. Maka elips semi-sumbu utama tiga dan jarak fokus dua; semi-sumbu minor $\sqrt{9-4}=\sqrt5$, persamaan $x^2/9+y^2/5=1$. Untuk contoh perbedaan konjugasi, unsur $1+\sqrt2$ real sehingga konjugasi kompleks mempertahankannya, sedangkan konjugasi pada medan kuadrat $\mathbb Q(\sqrt2)$ mengirimnya ke $1-\sqrt2$.

## Rujukan dan batas pembuktian

- [R4] Michael Spivak, *Calculus*, edisi keempat, Ch25 hlm. 526–540: motivasi kuadrat/kubik, reduksi Cardano, konstruksi pasangan, medan dan ketiadaan urutan, konjugasi/modulus, bentuk polar, akar pangkat, latihan lokus, akar kesatuan, setengah bidang serta analog konjugasi kuadrat. Di sini contoh dikembangkan baru; pemilihan akar Cardano diperjelas agar pasangan kompatibel, titik nol dan akar berulang dinyatakan secara eksplisit, dan faktorisasi tiga kandidat dibuktikan tanpa memakai Teorema Fundamental Aljabar. Untuk konjugasi perluasan kuadrat, invers diperlakukan pada medan koefisien rasional, bukan mengasumsikan cincin koefisien bulat tertutup terhadap invers. Argumen segitiga sama sisi mensyaratkan radius tak nol.
- [R4] Ch26 hlm. 541–547, 551–553 latihan 1, 2, 5: fungsi kompleks, limit komponen, kontinuitas, argumen dan cabang akar, kekompakan serta ekstrem modulus. Bukti BW bidang dan ekstrem yang didelegasikan ke latihan pada sumber diberikan di sini secara lengkap. Argumen global dan akar kontinu seluruh lingkaran diperjelas melalui hasil bagi diskret.
- Ch26 hlm. 548–551 dan latihan 3, 4, 6–10 dibaca sebagai batas materi: Teorema Fundamental Aljabar, faktorisasi umum, jumlah kuadrat, bukti alternatif akar tanpa trigonometri, akar turunan, dan diferensiasi kompleks akan dibahas di bagian berikut. Kita hanya memakai teorema akar pangkat khusus dari trigonometri yang telah terbukti. Eksponensial, sinus, logaritma dan pangkat kompleks via deret akan mendapat definisi yang tepat pada bab seri kompleks.
