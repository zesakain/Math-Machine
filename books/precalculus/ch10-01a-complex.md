# Bab PC 10.1 A — Bilangan kompleks, akar kesatuan, dan geometri argumen

Di bilangan real, persamaan $x^2=-1$ tidak mempunyai solusi. Ini bukan kegagalan cara mencari, melainkan batas dari sistem bilangan real.

Kita akan membangun sistem yang lebih luas menggunakan pasangan bilangan real. Sistem yang baru ini memiliki aturan aljabar yang konsisten dan memungkinkan persamaan tersebut memiliki solusi. Geometri bidang juga memperoleh cara penulisan yang efisien: satu bilangan kompleks dapat mewakili satu titik, arah, perubahan skala, dan rotasi.

**Prasyarat:** pasangan koordinat, operasi polinomial, bentuk polar, radian, rumus penjumlahan trigonometrik, deret geometri berhingga, teorema faktor dan batas akar. Kita belum memakai deret tak berhingga ataupun kalkulus kompleks.

## 1. Membangun bilangan kompleks dari pasangan real

Himpunan bilangan kompleks, ditulis $\mathbb C$, dapat didefinisikan sebagai semua pasangan real $(a,b)$. Tetapi pasangan itu baru menjadi sistem bilangan dengan memilih operasi yang tepat.

Penjumlahan didefinisikan komponen demi komponen:

```math
(a,b)+(c,d)=(a+c,b+d).
```

Perkalian didefinisikan dengan aturan

```math
(a,b)(c,d)=(ac-bd,ad+bc).
```

Aturan ini bukan perkalian komponen demi komponen. Pemilihan tanda minus pada komponen pertama memungkinkan muncul unsur yang kuadratnya -1.

Identifikasikan bilangan real $a$ dengan pasangan $(a,0)$. Kita periksa:

```math
(a,0)+(c,0)=(a+c,0),\qquad
(a,0)(c,0)=(ac,0).
```

Dengan demikian operasi real yang sudah dikenal tetap dipertahankan.

Definisikan $i=(0,1)$. Maka

```math
i^2=(0,1)(0,1)=(-1,0)=-1.
```

Setiap pasangan $(a,b)$ dapat ditulis

```math
(a,b)=(a,0)+(b,0)(0,1)=a+bi.
```

Bilangan $a$ disebut bagian real, dan $b$ bagian imajiner:

```math
\operatorname{Re}(a+bi)=a,\qquad
\operatorname{Im}(a+bi)=b.
```

Perhatikan bahwa bagian imajiner ialah bilangan real $b$, bukan $bi$.

Penamaan *imajiner* bersifat historis. Bilangan kompleks adalah objek matematis yang didefinisikan dengan aturan aljabar yang jelas, bukan sekadar sesuatu yang dibayangkan tanpa definisi.

### Operasi dalam bentuk a+bi

Karena distributivitas, aturan pasangan cocok dengan pengembangan perkalian yang sudah dikenal:

```math
(a+bi)(c+di)=ac+adi+bci+bdi^2
=(ac-bd)+(ad+bc)i.
```

Contoh $z=2-3i$, $w=4+i$:

```math
z+w=6-2i,
\qquad
zw=(8+3)+(2-12)i=11-10i.
```

Dua bilangan kompleks sama tepat ketika bagian real dan imajinernya masing-masing sama. Ini akan membantu menyelesaikan persamaan kompleks dengan mengubahnya menjadi dua persamaan real.

### Hukum aljabar tetap konsisten

Komutativitas penjumlahan dan perkalian langsung mengikuti komutativitas operasi real dalam definisi pasangan. Identitas penjumlahan ialah $(0,0)$, identitas perkalian ialah $(1,0)$, dan invers aditif $(a,b)$ ialah $(-a,-b)$.

Untuk menjelaskan asosiativitas perkalian tanpa mengembangkan terlalu banyak suku, pasangkan matriks pada setiap bilangan:

```math
M(a,b)=\begin{pmatrix}a&-b\\ b&a\end{pmatrix}.
```

Perkalian langsung menunjukkan

```math
M(a,b)M(c,d)=M(ac-bd,ad+bc).
```

Penjumlahan matriks juga sesuai dengan penjumlahan pasangan. Karena dua matriks ini sama hanya jika kedua komponennya sama, pemetaan pasangan ke matriks tersebut injektif.

Asosiativitas perkalian matriks dan distributivitas matriks kemudian memberi asosiativitas serta distributivitas perkalian pasangan. Alternatifnya, setiap hukum dapat diverifikasi melalui perluasan komponen real.

Kita telah mendefinisikan operasi tanpa mengandaikan keberadaan akar negatif pada bilangan real. Jadi sistem baru tidak diperoleh dari satu aturan simbolis yang berdiri sendiri.

### Dua akar dari -1

Andaikan $(a+bi)^2=-1$. Maka

```math
a^2-b^2=-1,\qquad 2ab=0.
```

Jika $b=0$, persamaan meminta $a^2=-1$ dalam real, mustahil. Karena itu $a=0$. Lalu $b^2=1$, sehingga $b=1$ atau $b=-1$.

Jadi tepat dua solusi, $i$ dan $-i$. Kita tidak menulis $\sqrt{-1}=i$ sebagai pernyataan tanpa konvensi; persamaan $z^2=-1$ mempunyai dua akar. Jika simbol akar tunggal kompleks digunakan, pemilihan cabang harus dijelaskan nanti.

**Kredit:** R1 Serge Lang, *Basic Mathematics* (1971), §15.1 hlm. 375–379, konstruksi pasangan, bagian real/imajiner, operasi dan $i^2=-1$; R7 Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?* edisi kedua 1996, II §5 hlm. 88–103, bilangan kompleks dan makna geometris. Pembuktian hukum dengan matriks dikembangkan orisinal.

## 2. Konjugat, modulus, dan invers perkalian

Untuk $z=a+bi$, definisikan konjugat

```math
\overline z=a-bi.
```

Secara geometri, konjugat mencerminkan titik terhadap sumbu real. Konjugasi dua kali mengembalikan unsur asal.

Dengan mengalikan,

```math
z\overline z=a^2+b^2.
```

Hasilnya real nonnegatif. Ini memotivasi modulus (atau nilai mutlak) kompleks, yang didefinisikan oleh

```math
|z|=\sqrt{a^2+b^2}.
```

Modulus adalah jarak dari titik ke asal dalam bidang kompleks. Jadi $|z|\ge0$, dan $|z|=0$ tepat ketika $z=0$.

Dari definisi,

```math
z\overline z=|z|^2.
```

Bagian real dan imajiner juga dapat dipulihkan melalui konjugat:

```math
\operatorname{Re}z=\frac{z+\overline z}{2},\qquad
\operatorname{Im}z=\frac{z-\overline z}{2i}.
```

Identitas kedua mempunyai penyebut $2i$, bukan 2: selisih $z-\bar z=2bi$.

### Invers perkalian

Jika $z\ne0$, $|z|^2>0$. Maka definisikan

```math
z^{-1}=\frac{\overline z}{|z|^2}.
```

Perkalian oleh $z$ menghasilkan

```math
zz^{-1}=\frac{z\overline z}{|z|^2}=1.
```

Keunikan mengikuti sifat perkalian. Jika $zw=1$ dan $zu=1$, kalikan persamaan pertama dengan $u$: $uzw=u$; karena $uz=1$, hasilnya $w=u$.

Bilangan 0 tidak memiliki invers, karena $0w=0$ untuk setiap $w$.

Pembagian $w/z$ didefinisikan sebagai $wz^{-1}$ hanya untuk $z\ne0$.

Contoh:

```math
\frac{3+2i}{1-2i}
=\frac{(3+2i)(1+2i)}{(1-2i)(1+2i)}
=\frac{-1+8i}{5}.
```

Kita mengalikan dengan konjugat penyebut, bukan mencoba membagi bagian real dan bagian imajiner masing-masing.

Dengan semua hukum yang telah diperiksa dan invers perkalian untuk setiap unsur nonnol, $\mathbb C$ merupakan sebuah medan (field): sistem bilangan tempat penjumlahan, pengurangan, perkalian, pembagian nonnol, dan hukum aljabarnya bekerja sesuai definisi.

Akibat penting: tidak ada pembagi nol yang nonnol. Jika $zw=0$ dan $z\ne0$, kalikan dengan $z^{-1}$ untuk mendapatkan $w=0$.

### Konjugasi dan modulus pada operasi

Untuk setiap $z,w\in\mathbb C$, dari aturan pasangan diperoleh

```math
\overline{z+w}=\overline z+\overline w,
\qquad
\overline{zw}=\overline z\,\overline w.
```

Konjugasi perkalian dapat diverifikasi langsung: jika $z=a+bi,w=c+di$, kedua ruas sama dengan $(ac-bd)-(ad+bc)i$.

Akibatnya

```math
|zw|^2=zw\,\overline{zw}
=(z\overline z)(w\overline w)=|z|^2|w|^2.
```

Karena kedua modulus nonnegatif, ambil akar kuadrat:

```math
|zw|=|z||w|.
```

Untuk $w\ne0$, ini memberi $|z/w|=|z|/|w|$.

Ketaksamaan segitiga juga berlaku. Titik $z+w$ diperoleh dengan menjumlahkan kedua vektor bidang. Panjang perpindahan langsung tidak lebih besar dari panjang dua perpindahan berturut-turut:

```math
|z+w|\le|z|+|w|.
```

Bukti aljabar tambahan: $|z+w|^2=|z|^2+|w|^2+2\operatorname{Re}(z\bar w)$, dan $\operatorname{Re}(z\bar w)\le|z\bar w|=|z||w|$. Maka $|z+w|^2\le(|z|+|w|)^2$. Kedua ruas nonnegatif memberi hasil setelah akar kuadrat.

**Kredit:** R1 §15.1 hlm. 377–379, konjugat, invers unik, nilai mutlak, perkalian modulus dan ketaksamaan segitiga. Hasil OCR pada formula bagian imajiner hlm. 378 menampilkan notasi kurang jelas; identitas di sini diverifikasi langsung dari definisi.

## 3. Bentuk polar dan argumen

Ambil $z=a+bi\ne0$. Radius $\rho=|z|>0$. Karena

```math
(a/\rho)^2+(b/\rho)^2=1,
```

pasangan $(a/\rho,b/\rho)$ berada pada lingkaran satuan. Maka ada sudut real $\theta$ dengan

```math
z=\rho(\cos\theta+i\sin\theta).
```

Sudut $\theta$ disebut argumen (argument) dari $z$. Jika $\theta$ merupakan argumen, maka semua $\theta+2k\pi$, $k\in\mathbb Z$, juga argumen. Argumen sebagai kelas sudut ditentukan modulo $2\pi$.

Kita dapat memilih satu argumen utama $\operatorname{Arg}z\in(-\pi,\pi]$. Pilihan cabang lain mungkin; naskah ini menggunakan konvensi tersebut.

Untuk $z=0$, modulusnya 0 tetapi tidak ada arah dari asal ke dirinya sendiri. Jadi $\operatorname{Arg}0$ tidak didefinisikan. Menulis $0=\rho(\cos\theta+i\sin\theta)$ dengan $\rho=0$ untuk sembarang $\theta$ hanyalah representasi perkalian nol, bukan pemberian argumen yang unik.

### Menghitung argumen dengan kuadran

Contoh $z=-\sqrt3+i$: modulus $\sqrt{3+1}=2$. Titik berada di kuadran kedua. Kosinus sudut $-\sqrt3/2$ dan sinus $1/2$, maka argumen utama $5\pi/6$.

Jangan hanya menghitung arktangen rasio $b/a$ tanpa memeriksa tanda keduanya. Untuk contoh tersebut, $\arctan(-1/\sqrt3)=-\pi/6$ menunjuk kuadran keempat, bukan arah titiknya.

Jika $a=0,b>0$, argumen utama $\pi/2$; jika $a=0,b<0$, argumen utama $-\pi/2$.

Untuk real positif, argumen utama 0; untuk real negatif, argumen utama $\pi$. Simetri konjugat membalik sudut modulo $2\pi$. Perhatikan bahwa $\operatorname{Arg}(\overline z)=-\operatorname{Arg}z$ sebagai kesamaan bilangan real dapat gagal pada sumbu real negatif karena cabang memilih $\pi$, bukan $-\pi$.

### Notasi cis dan eksponensial sudut

Gunakan singkatan

```math
\operatorname{cis}\theta=\cos\theta+i\sin\theta.
```

Cis hanyalah notasi untuk titik lingkaran satuan. Kita juga boleh menggunakan $e^{i\theta}$ sebagai notasi yang didefinisikan dalam bab ini oleh

```math
e^{i\theta}:=\operatorname{cis}\theta.
```

Kita belum membuktikan definisi eksponensial kompleks umum melalui deret, termasuk kesetaraannya dengan bentuk ini. Dalam bagian ini, notasi $e^{i\theta}$ hanya ditetapkan untuk sudut real $\theta$, dan aturan perkaliannya segera dibuktikan dari identitas trigonometrik.

Contoh $\operatorname{cis}(\pi/2)=i$, $\operatorname{cis}(\pi)=-1$, dan $\operatorname{cis}(2\pi)=1$. Menuliskan $e^{i\pi}=-1$ sesuai definisi sudut tersebut, bukan penerapan mekanis hukum pangkat real pada kompleks yang belum dibangun.

**Kredit:** R1 §15.2 hlm. 380–382, bentuk polar dan notasi eksponensial sudut; R7 II §5 hlm. 88–103, representasi dan argumen geometris.

## 4. Perkalian polar berarti rotasi dan perubahan skala

Dari rumus penjumlahan sudut,

```math
\operatorname{cis}\theta\operatorname{cis}\phi
=\operatorname{cis}(\theta+\phi).
```

Untuk membuktikan, perluas produk $(\cos\theta+i\sin\theta)(\cos\phi+i\sin\phi)$. Bagian realnya $\cos\theta\cos\phi-\sin\theta\sin\phi=\cos(\theta+\phi)$. Bagian imajinernya $\sin\theta\cos\phi+\cos\theta\sin\phi=\sin(\theta+\phi)$.

Maka untuk $z=r\operatorname{cis}\theta,w=s\operatorname{cis}\phi$, dengan $r,s>0$,

```math
zw=rs\operatorname{cis}(\theta+\phi).
```

Modulus dikalikan, argumen dijumlahkan modulo $2\pi$. Jika salah satu faktor nol, produk nol dan argumennya tidak terdefinisi; kita tidak menjumlahkan argumen bilangan nol.

Contoh:

```math
(2\operatorname{cis}(\pi/6))
(3\operatorname{cis}(\pi/3))
=6\operatorname{cis}(\pi/2)=6i.
```

### Interpretasi geometri

Perkalian sebuah titik $z$ dengan konstanta $w=s\operatorname{cis}\phi\ne0$ mengubah jarak titik dari asal dengan faktor $s$ dan memutar arahnya sebesar $\phi$.

Jika $s=1$, transformasinya rotasi murni. Dengan $w=i$, kita mendapat

```math
i(a+bi)=-b+ai.
```

Ini tepat rotasi berlawanan arah jarum jam sebesar $\pi/2$. Jika $w=-1$, rotasinya $\pi$. Jika $w>0$ real, hanya terjadi dilatasi positif; jika $w<0$ real, dilatasi faktor $|w|$ sekaligus rotasi $\pi$.

Pusat tetap dipetakan ke pusat. Jarak antartitik juga dikalikan $s$: $|wz_1-wz_2|=|w||z_1-z_2|$.

Untuk $z,w$ nonnol,

```math
\frac zw=\frac rs\operatorname{cis}(\theta-\phi).
```

Sebab invers $w$ adalah $(1/s)\operatorname{cis}(-\phi)$, yang membalik rotasi dan skala.

Jadi fungsi $z\mapsto wz$ adalah bijeksi bidang kompleks, dengan invers $z\mapsto z/w$ bila $w\ne0$. Jika $w=0$, semua titik dipetakan ke asal, tidak invertibel.

**Kredit:** R1 §15.2 hlm. 380–382, teorema perkalian polar dengan rumus sudut; R7 II §5 hlm. 88–103, perkalian geometris serta rotasi.

## 5. Rumus De Moivre untuk pangkat bulat

Untuk setiap sudut real $\theta$ dan bilangan bulat $n$, berlaku

```math
(\operatorname{cis}\theta)^n=\operatorname{cis}(n\theta).
```

Inilah rumus De Moivre pada lingkaran satuan.

### Pangkat positif

Untuk $n=1$, pernyataan langsung benar. Andaikan formula berlaku untuk $n=k>0$, maka

```math
(\operatorname{cis}\theta)^{k+1}
=\operatorname{cis}(k\theta)\operatorname{cis}\theta
=\operatorname{cis}((k+1)\theta).
```

Induksi membuktikan semua pangkat bulat positif.

### Pangkat nol dan negatif

Karena $\operatorname{cis}\theta$ bermodulus 1, unsur itu tidak nol. Maka pangkat nolnya terdefinisi sebagai 1, sama dengan $\operatorname{cis}(0)$.

Jika $n=-m$ dengan $m>0$, invers $\operatorname{cis}\theta$ adalah $\operatorname{cis}(-\theta)$, sehingga

```math
(\operatorname{cis}\theta)^{-m}
=(\operatorname{cis}(-\theta))^m
=\operatorname{cis}(-m\theta).
```

Jadi rumus benar juga untuk bilangan bulat negatif.

Untuk $z=r\operatorname{cis}\theta\ne0$ dengan $r>0$,

```math
z^n=r^n\operatorname{cis}(n\theta),
\qquad n\in\mathbb Z.
```

Kasus $z=0$ berbeda: $0^n=0$ untuk $n>0$, tetapi $0^n$ tidak didefinisikan untuk $n<0$. Untuk $0^0$, kita tidak membuat konvensi di sini; aturan pangkat bulat untuk unsur nonnol tidak boleh diterapkan tanpa syarat.

Contoh:

```math
(\sqrt2\operatorname{cis}(\pi/4))^6
=8\operatorname{cis}(3\pi/2)=-8i.
```

Dan

```math
(2\operatorname{cis}(\pi/3))^{-2}
=\frac14\operatorname{cis}(-2\pi/3)
=-\frac18-\frac{\sqrt3}{8}i.
```

Rumus tersebut tidak menyatakan bahwa pemangkatan kompleks dengan eksponen real sebarang selalu bermakna tunggal. Misalnya akar pangkat dua dari kompleks nonnol justru mempunyai dua nilai; kita akan membahasnya sebagai persamaan.

**Kredit:** R1 §15.2 hlm. 381–382, pangkat dan perkalian polar; R7 II §5 hlm. 88–103, rumus De Moivre. Bukti semua pangkat bulat serta pembatasan nol dijabarkan di sini.

## 6. Akar pangkat n: mencari seluruh solusi

Misalkan $n$ bilangan bulat positif dan $z=r\operatorname{cis}\theta\ne0$ dengan $r>0$. Kita mencari semua $w$ yang memenuhi $w^n=z$.

Jika $w=s\operatorname{cis}\phi$, maka $w\ne0$ dan $s>0$. Rumus De Moivre memberi

```math
w^n=s^n\operatorname{cis}(n\phi).
```

Kesamaan modulus memerlukan $s^n=r$, sehingga $s=r^{1/n}$, akar real positif yang unik.

Kesamaan arah memerlukan $n\phi=\theta+2k\pi$ untuk suatu $k\in\mathbb Z$. Maka

```math
w_k=r^{1/n}\operatorname{cis}\left(\frac{\theta+2k\pi}{n}\right).
```

Jika indeks $k$ ditambah $n$, sudut bertambah $2\pi$ dan titik tidak berubah. Karenanya cukup mengambil $k=0,1,\ldots,n-1$.

### Mengapa tepat n akar berbeda?

Untuk dua indeks $j,k$ pada rentang tersebut, jika $w_j=w_k$, argumen berbeda kelipatan $2\pi$. Selisih argumen ialah $2\pi(j-k)/n$. Jadi $j-k$ habis dibagi $n$.

Tetapi $|j-k|<n$, sehingga $j=k$. Semua $n$ akar berbeda.

Sebaliknya, jika $w$ berakar pada $z$, kesamaan modulus dan argumen yang kita turunkan memaksanya berbentuk $w_k$ untuk suatu $k$ bulat. Setiap bilangan bulat mempunyai sisa di antara 0 dan $n-1$ setelah dibagi $n$. Semua solusi sudah tercantum.

Pembuktian ini tidak memakai Teorema Dasar Aljabar. Ia memakai bentuk polar dan hukum pangkat untuk persamaan khusus $w^n=z$.

Jika $z=0$, satu-satunya akar adalah $w=0$: jika $w\ne0$, modulus $|w|^n>0$. Akar 0 memiliki multiplikitas $n$ dalam polinomial $w^n$, tetapi hanya satu akar berbeda.

### Contoh akar kuadrat dan kubik

Cari akar kuadrat dari $8i=8\operatorname{cis}(\pi/2)$. Besar modulus akar $\sqrt8=2\sqrt2$; sudutnya

```math
\pi/4,\qquad5\pi/4.
```

Bentuk Kartesiusnya $2+2i$ dan $-2-2i$. Kuadrat keduanya sama dengan $8i$, sehingga keduanya sah.

Cari akar kubik dari -27. Bentuk polar $27\operatorname{cis}\pi$, sehingga modulus akar 3 dan sudut

```math
\pi/3,\qquad\pi,\qquad5\pi/3.
```

Hasilnya $\frac32+\frac{3\sqrt3}{2}i,\ -3,\ \frac32-\frac{3\sqrt3}{2}i$.

Akar real -3 adalah salah satu dari tiga akar kompleks. Jadi mencari akar dengan bilangan kompleks bukan berarti menghilangkan solusi real; real terkandung dalam kompleks.

### Ambiguitas akar ketika ditulis sebagai fungsi

Jika sebuah buku menuliskan $z^{1/n}$ sebagai satu nilai kompleks, konvensi cabang diperlukan. Pada bab ini $r^{1/n}$ untuk modulus positif selalu berarti akar real positif, sedangkan semua nilai akar kompleks ditulis sebagai himpunan $w_k$.

Tidak boleh menggunakan aturan $(z^{1/n})^n=z$ untuk menyimpulkan bahwa $(z^n)^{1/n}=z$ tanpa mengetahui pilihan cabang. Bahkan pada bilangan real nonnegatif, akar kuadrat utama membutuhkan pembatasan arah tanda.

**Kredit:** R1 §15.2 hlm. 381–382, problems 3–5, jumlah akar pangkat dan akar kesatuan; R7 II §5 hlm. 88–103, pembagian sudut dan akar kompleks. Bukti kelengkapan daftar menggunakan modulus serta kongruensi sudut secara eksplisit.

## 7. Akar kesatuan dan pentagon beraturan

Akar kesatuan berorde $n$ adalah solusi persamaan

```math
w^n=1.
```

Kata kesatuan mengacu pada unsur identitas perkalian 1. Dari bagian sebelumnya, semua akar ialah

```math
w_k=\operatorname{cis}(2k\pi/n),\qquad
k=0,1,\ldots,n-1.
```

Seluruhnya terletak pada lingkaran satuan, dengan jarak sudut antartitik berturutan $2\pi/n$ radian. Jika $n\ge3$, titik-titik menjadi simpul poligon beraturan bersisi $n$; untuk $n=2$ hanya dua titik berlawanan, dan $n=1$ satu titik.

Definisikan $\zeta=\operatorname{cis}(2\pi/n)$. Semua akar adalah $\zeta^k$. Perkalian dua akar memberi akar lain, karena

```math
(\zeta^j)(\zeta^k)=\zeta^{j+k}.
```

Pangkat dapat direduksi modulo $n$ karena $\zeta^n=1$.

Akar yang pangkat-pangkatnya menghasilkan semua akar kesatuan disebut akar kesatuan primitif. Secara umum, $\zeta^k$ primitif tepat ketika $\gcd(k,n)=1$.

Untuk membuktikan, perhatikan orde (pangkat positif terkecil yang kembali ke 1) dari $\zeta^k$: kita perlu $n\mid km$. Jika $g=\gcd(k,n)$, tuliskan $k=gk', n=gn'$ dengan $\gcd(k',n')=1$. Kondisi setara $n'\mid k'm$, sehingga menurut aturan pembagian bilangan bulat relatif prima, $n'\mid m$. Pangkat positif terkecil ialah $m=n/g$. Ini sama dengan $n$ tepat ketika $g=1$.

Contoh untuk $n=6$, $\zeta^2$ hanya berorde 3, sedangkan $\zeta^5$ berorde 6.

### Jumlah semua akar kesatuan

Untuk $n\ge2$, $\zeta\ne1$. Identitas jumlah geometri berhingga memberi

```math
(1-\zeta)(1+\zeta+\cdots+\zeta^{n-1})=1-\zeta^n=0.
```

Karena $1-\zeta\ne0$, kita boleh membagi. Maka jumlah semua $n$ akar kesatuan adalah 0.

Ini merupakan identitas aljabar; kita tidak mengandalkan gambar simetri saja. Untuk $n=1$, jumlahnya 1, sehingga syarat $n\ge2$ penting.

### Mencari nilai eksak kosinus sudut 72 derajat

Untuk pentagon beraturan, ambil $n=5$ dan $\zeta=\operatorname{cis}(2\pi/5)$. Sudut $2\pi/5$ sama dengan $72^\circ$.

Dari jumlah akar kesatuan,

```math
1+\zeta+\zeta^2+\zeta^3+\zeta^4=0.
```

Bagi dengan $\zeta^2\ne0$. Gunakan $\zeta^5=1$:

```math
\zeta^{-2}+\zeta^{-1}+1+\zeta+\zeta^2=0.
```

Letakkan $t=\zeta+\zeta^{-1}$. Karena $\zeta^{-1}=\overline\zeta$, kita mempunyai $t=2\cos(2\pi/5)$.

Kuadratkan $t$:

```math
t^2=\zeta^2+2+\zeta^{-2}.
```

Maka identitas jumlah akar berubah menjadi

```math
(t^2-2)+t+1=0,
\qquad t^2+t-1=0.
```

Rumus kuadrat memberikan $t=(-1\pm\sqrt5)/2$. Sudut $2\pi/5$ berada di kuadran pertama, sehingga kosinusnya positif, dan $t>0$. Ambil akar bertanda plus:

```math
\cos(2\pi/5)=\frac{\sqrt5-1}{4}.
```

Karena sudut berada di kuadran pertama,

```math
\sin(2\pi/5)=\frac{\sqrt{10+2\sqrt5}}4.
```

Nilai sinus diperoleh dengan mengambil akar positif dari $1-\cos^2(2\pi/5)$.

Panjang sisi pentagon pada lingkaran satuan ialah jarak antara 1 dan $\zeta$:

```math
|\zeta-1|^2
=2-\zeta-\overline\zeta
=2-\frac{\sqrt5-1}{2}
=\frac{5-\sqrt5}{2}.
```

Jadi panjang sisi ialah $\sqrt{(5-\sqrt5)/2}$. Ini menghubungkan nilai aljabar akar kesatuan dengan geometri poligon beraturan.

**Kredit:** R7 II §5 hlm. 88–103, akar kesatuan dan pentagon; R1 §15.2 hlm. 382, problem 5, akar kesatuan untuk n=2,3,4,5. Derivasi kuadrat serta pemilihan tanda dikerjakan eksplisit.

## 8. Argumen selisih dan hasil bagi sebagai ukuran sudut

Bilangan kompleks dapat digunakan untuk menuliskan arah suatu ruas pada bidang.

Untuk dua titik berbeda $a,b\in\mathbb C$, vektor dari $a$ menuju $b$ adalah $b-a$. Karena $b-a\ne0$, kita dapat membicarakan argumen vektor tersebut.

Jika $a,b,c$ tiga titik dengan $b\ne a$ dan $c\ne a$, besar sudut berarah dari vektor $b-a$ menuju vektor $c-a$, sebagai kelas modulo $2\pi$, ialah

```math
\arg\frac{c-a}{b-a}
\equiv \arg(c-a)-\arg(b-a)\pmod{2\pi}.
```

Tanda $\arg$ di sini menyatakan kelas sudut, bukan bilangan utama yang harus selalu berada dalam satu interval.

Contoh $a=1+i,b=3+i,c=1+3i$. Vektor $b-a=2$, vektor $c-a=2i$. Hasil bagi ialah $i$; argumen $\pi/2$, jadi sudut dari arah pertama menuju arah kedua adalah siku-siku berlawanan arah jarum jam.

Jika hasil bagi $(c-a)/(b-a)$ real nonnol, argumennya 0 atau $\pi$ modulo $2\pi$. Artinya ketiga titik segaris. Jika hasil bagi imajiner murni nonnol, argumennya $\pi/2$ atau $-\pi/2$, sehingga arah kedua vektor tegak lurus.

Jika kita hanya membandingkan arah garis tak berorientasi, sudut diambil modulo $\pi$, karena arah vektor dan kebalikannya menyatakan garis yang sama. Hal ini penting pada kriteria rasio silang.

### Argumen utama dapat membutuhkan reduksi

Jika $\operatorname{Arg}z=3\pi/4$ dan $\operatorname{Arg}w=-3\pi/4$, selisihnya $3\pi/2$. Tetapi $\operatorname{Arg}(z/w)=-\pi/2$ pada cabang $(-\pi,\pi]$. Kedua sudut setara modulo $2\pi$.

Jadi aturan hasil bagi argumen merupakan aturan kongruensi sudut, bukan kesamaan angka utama tanpa pemeriksaan cabang.

## 9. Rasio silang kompleks dan kondisi segaris atau selingkaran

Untuk empat titik kompleks berbeda $p,q,r,s$, gunakan konvensi rasio silang dari bab pemetaan proyektif:

```math
\chi=[p,q;r,s]=\frac{(p-r)(q-s)}{(p-s)(q-r)}.
```

Semua selisih dalam formula nonnol karena titik-titik berbeda. Jadi $\chi$ terdefinisi dan nonnol.

Kita dapat mengelompokkan:

```math
\chi=\frac{(p-r)/(q-r)}{(p-s)/(q-s)}.
```

Dengan aturan argumen hasil bagi, $\arg\chi$ adalah selisih antara dua sudut berarah: sudut dari arah $q-r$ menuju $p-r$, dan sudut dari arah $q-s$ menuju $p-s$.

Untuk bilangan kompleks nonnol, menjadi real berarti argumen sama dengan 0 modulo $\pi$. Maka

```math
\chi\in\mathbb R
\quad\Longleftrightarrow\quad
\arg\frac{p-r}{q-r}\equiv
\arg\frac{p-s}{q-s}\pmod{\pi}.
```

Artinya dua sudut yang memandang ruas $pq$ sama sebagai sudut berarah modulo $\pi$. Modulo $\pi$ penting: kesamaan sudut biasa tanpa orientasi tidak selalu merupakan pembacaan yang tepat untuk titik di dua sisi chord.

### Kriteria segaris atau selingkaran: pembuktian aljabar lengkap

Definisikan konstanta nonnol

```math
K=\frac{p-r}{q-r}.
```

Untuk titik variabel $z\ne p$, rumus

```math
W(z)=K\frac{q-z}{p-z}
```

sama dengan rasio silang $[p,q;r,z]$. Kita hendak menemukan semua titik yang membuat $W(z)$ real.

Sebuah bilangan kompleks real tepat ketika sama dengan konjugatnya. Dengan mengalikan penyebut nonnol $p-z$ serta konjugatnya, kondisi $W(z)=\overline{W(z)}$ setara dengan

```math
K(q-z)(\bar p-\bar z)
-\bar K(\bar q-\bar z)(p-z)=0.
```

Ruas kiri berupa suatu kompleks dikurangi konjugatnya. Membagi dengan $2i$ memberi persamaan real yang sama dengan bagian imajiner hasil kali pertama bernilai nol.

Tuliskan $z=x+iy$. Perluas

```math
K(q-z)(\bar p-\bar z)
=K|z|^2-K\bar p\,z-Kq\,\bar z+Kq\bar p.
```

Bagian imajiner ruas kanan mempunyai bentuk

```math
A(x^2+y^2)+Bx+Cy+D=0,
```

dengan konstanta real $A,B,C,D$ dan $A=\operatorname{Im}K$.

Jika $p,q,r$ tidak segaris, rasio $(p-r)/(q-r)$ tidak real (lihat bagian 8), sehingga $A\ne0$. Bagi dengan $A$ dan lengkapi kuadrat pada $x,y$. Persamaan itu adalah persamaan lingkaran, atau bisa merosot menjadi titik/kosong jika konstanta radius kuadrat tidak positif.

Tetapi substitusi $p,q,r$ ke persamaan yang sudah diperluas memberi nol:

- pada $z=p$, faktor $\bar p-\bar z$ nol;
- pada $z=q$, faktor $q-z$ nol;
- pada $z=r$, hasil kali pertama real karena $W(r)=1$ dan pengali penyebut $|p-r|^2$ real.

Jadi ada tiga titik nyata berbeda di dalam lokus. Radius kuadrat harus positif. Lingkaran tersebut melalui $p,q,r$. Karena tiga titik tidak segaris menentukan tepat satu lingkaran, ini adalah lingkaran mereka.

Maka untuk $s\ne p,q,r$, rasio silang real tepat ketika $s$ berada pada lingkaran yang melalui $p,q,r$. Semua langkah setelah syarat $z\ne p$ bersifat ekuivalen, sehingga arah kebalikan juga berlaku.

Jika $p,q,r$ segaris, $K$ real nonnol. Dalam kasus ini $W(s)$ real iff $(q-s)/(p-s)$ real, yang setara dengan $p,q,s$ segaris. Maka keempat titik segaris.

Kesimpulan untuk empat titik berbeda:

```math
[p,q;r,s]\in\mathbb R
\quad\Longleftrightarrow\quad
p,q,r,s\text{ segaris atau selingkaran}.
```

Kondisi perbedaan titik perlu disebutkan; jika penyebut nol, rasio silang dalam formula tersebut tidak terdefinisi.

### Contoh pada lingkaran dan contoh penolakan

Ambil $p=1,q=-1,r=i,s=-i$. Empat titik berbeda berada pada lingkaran satuan. Hitung

```math
\chi=\frac{(1-i)(-1+i)}{(1+i)(-1-i)}=-1.
```

Nilainya real negatif; real tidak harus positif karena argumen hanya dibandingkan modulo $\pi$.

Jika diganti $s=2i$, kita memperoleh

```math
\chi=\frac{(1-i)(-1-2i)}{(1-2i)(-1-i)}
=\frac{-3-i}{-3+i}
=\frac{4+3i}{5}.
```

Bagian imajiner yang tidak nol menunjukkan empat titik ini tidak segaris atau selingkaran. Karena tiga titik pertama menentukan lingkaran satuan, $2i$ memang bukan anggota lingkaran tersebut.

**Kredit:** R7 II §5 hlm. 88–103, geometri hasil bagi kompleks, sudut, dan hubungan rasio silang dengan titik-titik pada garis/lingkaran. Pembuktian lokus melalui bagian imajiner dan contoh disusun orisinal; konvensi rasio silang disamakan dengan bab proyektif sebelumnya.

## 10. Polinomial kompleks dan batas jumlah akar

Pada bab polinomial real, kita membuktikan pembagian, teorema faktor, dan batas jumlah akar. Pembuktian tersebut menggunakan operasi medan, hukum derajat produk, dan pencoretan faktor nonnol.

Semua sifat itu telah kita periksa pada bilangan kompleks. Maka sebagian teori aljabar berpindah ke $\mathbb C$ tanpa perlu kalkulus.

Polinomial kompleks adalah ekspresi

```math
P(z)=a_nz^n+a_{n-1}z^{n-1}+\cdots+a_0,
\qquad a_j\in\mathbb C.
```

Jika $a_n\ne0$, derajatnya $n$. Konstanta nonnol mempunyai derajat 0. Polinomial nol memiliki seluruh koefisien nol dan tidak diberi derajat nonnegatif seperti polinomial nonnol.

### Teorema faktor dalam bilangan kompleks

Untuk setiap $c\in\mathbb C$, identitas selisih pangkat masih berlaku:

```math
z^k-c^k=(z-c)\sum_{j=0}^{k-1}z^{k-1-j}c^j,
\qquad k\ge1.
```

Maka $P(z)-P(c)$ kelipatan $z-c$. Jadi ada polinomial $Q$ sehingga

```math
P(z)=(z-c)Q(z)+P(c).
```

Dari sini $P(c)=0$ tepat ketika $z-c$ merupakan faktor polinomial. Bukti dua arah sama dengan kasus real; tidak ada pembagian oleh nol.

Jika $P$ nonnol berderajat $n$, ia mempunyai paling banyak $n$ akar kompleks berbeda. Buktinya melalui induksi: konstanta nonnol tidak berakar; jika $P$ punya akar $c$, faktorkan $(z-c)Q$, dengan $\deg Q=n-1$. Untuk setiap akar lain $d\ne c$, $0=(d-c)Q(d)$. Karena $d-c\ne0$ memiliki invers, $Q(d)=0$. Hipotesis induksi membatasi akar lain sebanyak $n-1$.

Polinomial nol adalah pengecualian: setiap kompleks merupakan akar.

### Multiplikitas

Jika $c$ akar $P$ nonnol, faktorkan berulang sampai sisa faktor $Q$ tidak nol nilainya di $c$:

```math
P(z)=(z-c)^mQ(z),\qquad Q(c)\ne0.
```

Pangkat $m$ disebut multiplikitas. Prosedur berhenti karena setiap pembagian tepat menurunkan derajat satu.

Jika pangkat lebih tinggi $(z-c)^{m+1}$ juga membagi $P$, pencoretan faktor polinomial nonnol akan memberi $Q(c)=0$, bertentangan dengan definisi. Jadi $m$ maksimum.

Jumlah multiplikitas akar berbeda paling besar derajat. Sejauh ini, semua hasil merupakan batas jumlah akar. Kita belum membuktikan bahwa setiap polinomial kompleks nonkonstan sungguh mempunyai akar.

### Teorema Dasar Aljabar (FTA)

Pernyataan Teorema Dasar Aljabar (*Fundamental Theorem of Algebra*) adalah:

Setiap polinomial satu variabel dengan koefisien kompleks, berderajat positif, mempunyai setidaknya satu akar kompleks.

Jika menerima teorema ini, kita dapat menerapkan teorema faktor dan mengulang pada hasil bagi nonkonstan sampai memperoleh

```math
P(z)=a_n\prod_{j=1}^{n}(z-c_j).
```

Jadi seluruh akar kompleks, dihitung dengan multiplikitas, berjumlah tepat derajat. Akar yang muncul berulang pada daftar $c_j$ dihitung sesuai berapa kali faktornya muncul.

Teorema Dasar Aljabar **belum dibuktikan di bab ini**. Pernyataan adanya $n$ akar untuk persamaan khusus $z^n=w$ sudah terbukti melalui polar, tetapi tidak membuktikan FTA untuk setiap polinomial.

Salah contoh penalaran: mengatakan bahwa karena polinomial derajat $n$ memiliki paling banyak $n$ akar, maka ia pasti mempunyai $n$ akar. Batas atas tidak pernah secara otomatis menjamin batas bawah. FTA memberi keberadaan yang belum diberikan oleh teorema batas akar.

### Akar konjugat dari polinomial real

Jika semua koefisien $P$ adalah real, maka konjugasi memberi

```math
P(\overline z)=\overline{P(z)}.
```

Ini karena $\overline{a_j}=a_j$ dan konjugasi menjaga penjumlahan serta perkalian.

Jika $P(c)=0$, maka $P(\bar c)=\overline0=0$. Jadi setiap akar nonreal muncul bersama konjugatnya.

Multiplikitasnya pun sama. Jika $P(z)=(z-c)^mQ(z)$ dengan $Q(c)\ne0$, konjugasikan identitas yang telah dievaluasi pada $\bar z$:

```math
P(z)=(z-\bar c)^m\overline{Q(\bar z)}.
```

Polinomial kedua bernilai $\overline{Q(c)}\ne0$ pada $z=\bar c$, sehingga multiplikitas $\bar c$ tepat $m$.

Jika $c=a+bi$ dengan $b\ne0$, produk faktor konjugat adalah

```math
(z-c)(z-\bar c)=(z-a)^2+b^2.
```

Ini faktor kuadrat berkoefisien real dan tidak memiliki akar real.

Contoh:

```math
P(z)=(z-1)^2(z^2+4z+13).
```

Faktor kuadrat adalah $(z+2)^2+9$, sehingga akar kompleksnya $-2+3i,-2-3i$, masing-masing sederhana. Akar 1 bermultiplikitas dua. Jumlah multiplikitas $1+1+2=4$, sama dengan derajat.

Untuk polinomial berkoefisien kompleks umum, aturan pasangan konjugat tidak berlaku. Contoh $P(z)=z-(1+i)$ mempunyai satu akar $1+i$, tetapi $1-i$ tidak berakar. Syarat semua koefisien real diperlukan.

**Kredit:** R4 Ch3 problem 7 hlm. 49–50, teorema sisa, faktor dan batas akar; R1 §15.2 hlm. 382, problem 4, penerapan batas akar pada kompleks; R7 II §5 hlm. 88–103, pernyataan Teorema Dasar Aljabar dan konteks akar kompleks. Multiplikitas dan pasangan konjugat dibuktikan melalui sifat medan, tanpa menyatakan telah membuktikan FTA.

## 11. Catatan istilah dan cara mengetahui hasil

- **Kompleks** terkait Latin *complexus*, yang terjalin atau mencakup banyak bagian. Bilangan kompleks memiliki dua komponen real dengan operasi khusus.
- **Imajiner** terkait *imaginary*. Ini sebutan historis yang tidak menilai apakah konstruksi matematisnya sah.
- **Konjugat** terkait akar Latin dengan makna mengikat atau memasangkan; dalam kompleks, ia mengganti tanda bagian imajiner.
- **Modulus** berkaitan dengan Latin *modulus*, ukuran kecil. Modulus kompleks adalah besaran jarak.
- **Argumen** secara historis menunjukkan besaran masukan atau arah. Dalam kompleks, ia adalah sudut yang hanya ditentukan modulo satu putaran.
- **Medan** (*field*) adalah nama struktur aljabar dengan operasi dan invers tertentu. Istilah ini bukan medan fisik.
- **Primitif** berkaitan dengan asal pertama; pada akar kesatuan, pangkat-pangkatnya menghasilkan semua akar kelompok yang dimaksud.
- **Modulo** berarti menurut ukuran tertentu; pada argumen kita membandingkan selisih sudut sebagai kelipatan $2\pi$ atau $\pi$ sesuai konteks.
- **Fundamental** berkaitan dengan dasar. Nama Teorema Dasar Aljabar tidak menghilangkan kewajiban membedakan pernyataan dan pembuktian.

Rujukan leksikal: [complex](https://www.merriam-webster.com/dictionary/complex), [imaginary](https://www.merriam-webster.com/dictionary/imaginary), [conjugate](https://www.merriam-webster.com/dictionary/conjugate), [modulus](https://www.merriam-webster.com/dictionary/modulus), [argument](https://www.merriam-webster.com/dictionary/argument), [primitive](https://www.merriam-webster.com/dictionary/primitive), [modulo](https://www.merriam-webster.com/dictionary/modulo), [fundamental](https://www.merriam-webster.com/dictionary/fundamental). Riwayat eponim rumus: [MacTutor, Abraham de Moivre](https://mathshistory.st-andrews.ac.uk/Biographies/De_Moivre/).

Cara mengetahui hasil:

- Konstruksi pasangan dan pembuktian hukum memastikan bilangan kompleks merupakan struktur konsisten, bukan pernyataan simbolik $i^2=-1$ yang berdiri sendiri.
- Argumen tentang arah harus memakai selisih sudut modulo periode dan mengecualikan unsur nol.
- Bentuk polar menghasilkan semua akar persamaan pangkat khusus karena modulus dan arah diperiksa dua arah.
- Rasio silang real iff sudut sama modulo $\pi$ dibuktikan dari argumen; keadaan segaris atau selingkaran diperiksa melalui lokus Kartesius.
- Batas akar adalah teorema ketaksamaan, sedangkan FTA merupakan pernyataan keberadaan. Kita membedakan apa yang telah dibuktikan dan apa yang baru dinyatakan untuk studi lanjut.

## 12. Latihan bertingkat

**Tingkat A — konstruksi, operasi dan modulus.**

1. Tuliskan pasangan $(5,-2)$ sebagai bilangan kompleks dan sebutkan Re serta Im.

2. Hitung $(3+4i)+(-2+5i)$ dan $(3+4i)-(-2+5i)$.

3. Hitung $(2+5i)(3-2i)$.

4. Hitung $(1-3i)^2$.

5. Cari $a,b$ real agar $(a+bi)(2+i)=7+6i$.

6. Buktikan $(a,b)(1,0)=(a,b)$ dari definisi pasangan.

7. Tentukan semua $z$ dengan $z^2=-9$ melalui komponen real dan imajiner.

8. Cari konjugat dan modulus $z=-5+12i$.

9. Hitung $z\bar z$ untuk $z=4-7i$.

10. Tentukan Re dan Im dari $z$ bila $z+\bar z=8$ dan $z-\bar z=-6i$.

11. Hitung invers $2+3i$.

12. Hitung $(1+4i)/(2-i)$.

13. Hitung modulus $(3+4i)/(1+\sqrt3 i)$.

14. Buktikan jika $zw=0$ dan $w\ne0$, maka $z=0$.

15. Tentukan apakah konjugasi menjaga perkalian dengan membuktikan langsung untuk $z=a+bi,w=c+di$.

16. Untuk $z=1-i,w=2+3i$, verifikasi ketaksamaan segitiga.

**Tingkat B — polar, rotasi, pangkat.**

17. Tuliskan $z=-2-2i$ dalam bentuk polar dengan argumen utama.

18. Tuliskan $z=3-\sqrt3 i$ dalam bentuk polar utama.

19. Tentukan argumen utama $-7$, $5i$, dan $-4i$.

20. Mengapa $\operatorname{Arg}0$ tidak didefinisikan?

21. Hitung $4\operatorname{cis}(2\pi/3)$ dalam bentuk Kartesius.

22. Hitung $2\operatorname{cis}(\pi/4)\cdot5\operatorname{cis}(-\pi/4)$.

23. Hitung $12\operatorname{cis}(5\pi/6)/(3\operatorname{cis}(\pi/3))$.

24. Apakah hasil kali $i(3-2i)$ merupakan rotasi atau skala? Cari titik akhirnya.

25. Untuk $w=2\operatorname{cis}(\pi/2)$ dan $z=1+i$, tentukan $wz$ dan jelaskan perubahan geometri.

26. Hitung $(2\operatorname{cis}(\pi/4))^4$.

27. Hitung $(3\operatorname{cis}(-\pi/3))^{-3}$.

28. Apakah $0^{-2}$ adalah bilangan kompleks? Apa arti $z^0$ jika $z\ne0$?

29. Hitung $(1+i)^8$ menggunakan bentuk polar.

**Tingkat C — akar dan akar kesatuan.**

30. Cari dua akar kuadrat dari $16\operatorname{cis}(2\pi/3)$.

31. Cari semua akar kubik dari $8i$.

32. Cari empat akar dari -16.

33. Tentukan semua solusi $w^5=0$ dan banyak akar berbeda.

34. Buktikan indeks $k$ dan $k+n$ pada rumus akar memberi titik sama.

35. Tuliskan semua akar kesatuan keempat.

36. Tuliskan semua akar kesatuan ketiga dalam bentuk Kartesius.

37. Jika $\zeta=\operatorname{cis}(2\pi/8)$, tentukan orde $\zeta^6$.

38. Untuk $\zeta$ akar kesatuan primitif ke-7, hitung $1+\zeta+\cdots+\zeta^6$.

39. Buktikan $\cos(2\pi/5)$ memenuhi persamaan $4u^2+2u-1=0$.

40. Berapa panjang sisi pentagon beraturan pada lingkaran radius 2?

**Tingkat D — geometri argumen dan faktor polinomial.**

41. Ambil titik $a=2+i,b=5+i,c=2-2i$. Hitung sudut berarah dari $b-a$ ke $c-a$.

42. Apakah $1+i,3+3i,5+5i$ segaris? Gunakan hasil bagi selisih.

43. Hitung Arg dari hasil bagi bila Arg pembilang $5\pi/6$ dan Arg penyebut $-5\pi/6$.

44. Hitung rasio silang $[0,2;3,5]$ dan tafsirkan.

45. Hitung rasio silang $[1,-1;i,-i]$.

46. Hitung rasio silang $[0,1;i,1+i]$ dan jelaskan geometrinya.

47. Periksa apakah empat titik $1,-1,i,3i$ selingkaran dengan menentukan lingkaran tiga titik pertama.

48. Cari sisa pembagian polinomial $P(z)=z^3+2z+1$ oleh $z-i$.

49. Faktorkan $z^2+6z+13$ di kompleks.

50. Tentukan akar dan multiplikitas $P(z)=(z^2+1)^3(z-2)^2$.

51. Apakah $P(z)=z-2i$ harus berakar di $-2i$? Jelaskan.

52. Jika polinomial real nonnol memiliki akar $4+i$ bermultiplikitas 2, akar lain apa yang dijamin?

53. Apakah polinomial kompleks derajat 3 dapat mempunyai empat akar berbeda? Apakah batas tersebut sendiri membuktikan adanya tiga akar?

54. Bandingkan akar polinomial nol dengan akar polinomial konstanta nonnol.

## 13. Pembahasan latihan

1. $5-2i$, bagian real 5 dan bagian imajiner -2.

2. Jumlah $1+9i$, selisih $5-i$.

3. Bagian real $6+10=16$, bagian imajiner $-4+15=11$. Hasil $16+11i$.

4. $1-6i+9i^2=-8-6i$.

5. $2a-b=7$, $a+2b=6$. Dari $b=2a-7$, diperoleh $5a=20$, jadi $a=4,b=1$.

6. Produk memberi $(a\cdot1-b\cdot0,a\cdot0+b\cdot1)=(a,b)$.

7. Jika $z=a+bi$, $2ab=0$ dan $a^2-b^2=-9$. Kasus $b=0$ mustahil, sehingga $a=0,b=\pm3$. Solusi $\pm3i$.

8. $\bar z=-5-12i$ dan modulus $\sqrt{25+144}=13$.

9. $4^2+7^2=65$.

10. $\operatorname{Re}z=8/2=4$, $\operatorname{Im}z=(-6i)/(2i)=-3$. Jadi $z=4-3i$.

11. Konjugat $2-3i$, modulus kuadrat 13. Invers $(2-3i)/13$.

12. Kalikan pembilang dan penyebut dengan $2+i$. Hasil pembilang $-2+9i$, penyebut 5. Jadi $-2/5+9i/5$.

13. Modulus pembilang 5, penyebut 2, sehingga modulus hasil bagi $5/2$.

14. Kalikan dengan $w^{-1}$ yang ada karena $w\ne0$. Asosiativitas memberi $z=0w^{-1}=0$.

15. Konjugat produk $(ac-bd)-(ad+bc)i$; perkalian konjugat $(a-bi)(c-di)$ memberi hasil yang sama.

16. $|z+w|=|3+2i|=\sqrt{13}$, ruas kanan $\sqrt2+\sqrt{13}$. Ketaksamaan jelas karena $\sqrt2>0$.

17. Modulus $2\sqrt2$, kuadran ketiga, argumen utama $-3\pi/4$. Bentuk $2\sqrt2\operatorname{cis}(-3\pi/4)$.

18. Modulus $\sqrt{9+3}=2\sqrt3$, kosinus $\sqrt3/2$, sinus $-1/2$, argumen $-\pi/6$.

19. Berturut-turut $\pi,\pi/2,-\pi/2$.

20. Modulus nol membuat arah tidak unik. Semua sudut memberi produk nol dengan radius nol; tidak ada satu arah yang ditentukan oleh titik asal.

21. Kosinus $-1/2$, sinus $\sqrt3/2$. Hasil $-2+2\sqrt3 i$.

22. Modulus produk 10, sudut 0; hasil 10.

23. Modulus 4, sudut $5\pi/6-\pi/3=\pi/2$. Hasil $4i$.

24. Modulus $i$ adalah 1, argumen $\pi/2$, jadi rotasi. Produk $2+3i$.

25. $w=2i$, hasil $-2+2i$. Rotasi $\pi/2$ dan skala jarak faktor 2.

26. Modulus $2^4=16$, sudut $4\pi/4=\pi$, hasil -16.

27. Modulus $3^{-3}=1/27$, sudut $(-3)(-\pi/3)=\pi$. Hasil $-1/27$.

28. Pangkat negatif 0 tidak terdefinisi karena 0 tak memiliki invers. Untuk $z\ne0$, $z^0=1$.

29. $1+i=\sqrt2\operatorname{cis}(\pi/4)$. Pangkat delapan memberi $(\sqrt2)^8=16$, sudut $2\pi$, hasil 16.

30. Modulus 4, sudut $\pi/3$ dan $4\pi/3$. Bentuk $2+2\sqrt3i$ serta $-2-2\sqrt3i$.

31. Modulus 2, sudut $\pi/6,5\pi/6,3\pi/2$. Bentuk $\sqrt3+i,-\sqrt3+i,-2i$.

32. Modulus 2, sudut $\pi/4,3\pi/4,5\pi/4,7\pi/4$. Keempat akar $\pm\sqrt2\pm\sqrt2 i$, dengan semua kombinasi tanda.

33. Hanya $w=0$, satu akar berbeda. Dalam polinomial $w^5$, multiplikitasnya 5.

34. Sudut $(\theta+2(k+n)\pi)/n$ sama dengan sudut indeks $k$ ditambah $2\pi$. Cis tidak berubah.

35. $1,i,-1,-i$, sesuai sudut $0,\pi/2,\pi,3\pi/2$.

36. $1,-1/2+\sqrt3 i/2,-1/2-\sqrt3 i/2$.

37. Orde $8/\gcd(8,6)=8/2=4$.

38. Identitas geometri memberi $(1-\zeta)$ kali jumlah = $1-\zeta^7=0$. Karena $\zeta\ne1$, jumlah 0.

39. Dari $\zeta^2+\zeta^{-2}+\zeta+\zeta^{-1}+1=0$, tetapkan $t=\zeta+\zeta^{-1}=2u$. Maka $t^2+t-1=0$, sehingga $4u^2+2u-1=0$.

40. Pada lingkaran satuan panjang sisi $\sqrt{(5-\sqrt5)/2}$. Dilatasi faktor 2 memberi $2\sqrt{(5-\sqrt5)/2}=\sqrt{10-2\sqrt5}$.

41. Vektor $3$ dan $-3i$. Hasil bagi $-i$; argumen $-\pi/2$ (searah jarum jam).

42. Dari titik pertama, vektor $2+2i$ dan $4+4i$. Hasil bagi 2 real nonnol, sehingga ketiganya segaris.

43. Selisih $5\pi/3$. Reduksi ke $(-\pi,\pi]$ memberi $-\pi/3$.

44. $(-3)(-3)/[(-5)(-1)]=9/5$, real. Keempat titik berada pada garis real.

45. Pembilang $(1-i)(-1+i)=2i$; penyebut $(1+i)(-1-i)=-2i$. Hasil -1, real; empat titik selingkaran.

46. Pembilang $(-i)(-i)=-1$; penyebut $(-1-i)(1-i)=-2$, hasil $1/2$. Empat titik adalah simpul persegi, selingkaran.

47. Tiga titik pertama berbeda dan tidak segaris, menentukan lingkaran satuan. Modulus $3i$ ialah 3, bukan 1, sehingga tidak selingkaran. Kriteria rasio silang memberi hasil nonreal.

48. Sisa $P(i)=i^3+2i+1=1+i$.

49. Bentuk $(z+3)^2+4$, akar $-3\pm2i$. Faktor $(z+3-2i)(z+3+2i)$.

50. $z^2+1=(z-i)(z+i)$. Akar $i,-i$ masing-masing bermultiplikitas 3; 2 bermultiplikitas 2. Total 8 sesuai derajat.

51. Tidak. $P(-2i)=-4i\ne0$. Koefisien bukan semuanya real, sehingga pasangan konjugat tidak dijamin.

52. Akar $4-i$ dengan multiplikitas sama 2, karena konjugasi terhadap identitas faktorisasi menjaga koefisien real.

53. Tidak dapat, menurut teorema batas akar. Batas atas tidak menjamin keberadaan; untuk jumlah tepat tiga dihitung multiplikitas perlu FTA dan faktor berulang.

54. Polinomial nol bernilai nol pada semua kompleks, memiliki tak terhingga banyak akar, tanpa derajat nonnegatif biasa. Konstanta nonnol berderajat nol, tidak memiliki akar.

## 14. Evaluasi mandiri

Tuliskan operasi komponen, syarat unsur nonnol, reduksi argumen modulo satu putaran, dan alasan seluruh akar telah ditemukan. Untuk rasio silang, periksa semua titik berbeda dan interpretasi lokusnya.

1. Hitung $(4-3i)(2+5i)$, konjugat produk, dan modulus produk. Periksa konsistensinya dengan sifat modulus.

2. Selesaikan $(2-3i)z=1+4i$ dan jelaskan keabsahan pembagian.

3. Buktikan rumus invers setiap $z=a+bi\ne0$ dan tunjukkan mengapa nol tidak dapat dibagi.

4. Ubah $-1-\sqrt3 i$ ke bentuk polar utama dan hitung pangkat -3.

5. Cari semua akar keempat dari $81i$ dalam bentuk polar dan jelaskan mengapa tidak ada duplikasi.

6. Jika $\zeta=\operatorname{cis}(2\pi/12)$, tentukan orde $\zeta^8$ dan daftar pangkat yang dihasilkannya.

7. Turunkan nilai $\cos(2\pi/5)$ dari jumlah akar kesatuan, lalu sebutkan syarat pemilihan akar kuadrat.

8. Hitung $[0,2;i,2+i]$ dan tentukan apakah empat titik segaris atau selingkaran.

9. Tentukan $[0,1;2,i]$ dan jelaskan apakah empat titik memenuhi kriteria selingkaran/segaris.

10. Polinomial real berderajat 5 mempunyai akar $1+2i$ bermultiplikitas dua dan akar 3 sederhana. Berikan faktorisasi hingga koefisien utama dan jelaskan jumlah akar berbeda/multiplikitas.

## 15. Pembahasan evaluasi dan audit sumber

1. Produk $(8+15)+(20-6)i=23+14i$. Konjugat $23-14i$. Modulus $\sqrt{529+196}=\sqrt{725}=5\sqrt{29}$. Modulus faktor pertama 5, faktor kedua $\sqrt{29}$, hasil kali sama.

2. Pembagi nonnol. $z=(1+4i)(2+3i)/13=(-10+11i)/13$. Perkalian kembali dengan $2-3i$ memberikan bagian real $( -20+33)/13=1$, imajiner $(30+22)/13=4$.

3. Karena $a^2+b^2>0$, kandidat invers ialah $\bar z/|z|^2$. Perkaliannya $z(\bar z/|z|^2)=z\bar z/|z|^2=1$. Jika $z=0$, $0w=0$ untuk semua $w$, sehingga tidak ada invers.

4. Modulus 2, argumen $-2\pi/3$. Pangkat $-3$ memberi modulus $1/8$ serta sudut $2\pi$, jadi $1/8$.

5. Modulus 3, argumen $\theta=\pi/2$. Sudut $\pi/8+k\pi/2$, $k=0,1,2,3$. Jika dua titik sama, beda sudut harus kelipatan $2\pi$, sehingga beda indeks kelipatan 4; pada rentang indeks tersebut berarti sama. Setiap solusi pasti demikian dari kesamaan modulus dan argumen.

6. Orde $12/\gcd(12,8)=3$. Tiga unsur $1,\zeta^8,\zeta^{16}=\zeta^4$. Pangkat berikutnya kembali ke 1.

7. Ambil $\zeta^5=1,\zeta\ne1$; jumlah lima pangkat nol. Bagi dengan $\zeta^2$, tetapkan $t=\zeta+\zeta^{-1}=2\cos(2\pi/5)$. Persamaan menjadi $t^2+t-1=0$. Karena sudut kuadran pertama, $t>0$, sehingga $t=(\sqrt5-1)/2$ dan kosinus $(\sqrt5-1)/4$.

8. Pembilang $(-i)(-i)=-1$; penyebut $(-2-i)(2-i)=-5$. Rasio $1/5$ real. Titik $0,2,i$ tidak segaris, maka keempatnya selingkaran (mereka adalah simpul persegi panjang).

9. Pembilang $(-2)(1-i)=-2+2i$. Penyebut $(-i)(-1)=i$. Hasil $2+2i$, bukan real. Ketiga titik real segaris, tetapi titik $i$ tidak berada pada garis itu; tidak ada lingkaran yang melalui tiga titik segaris berbeda.

10. Akar konjugat $1-2i$ bermultiplikitas dua. Jadi $P(z)=a(z-3)((z-1)^2+4)^2$, dengan $a$ real nonnol. Tiga akar berbeda (1+2i,1-2i,3), total multiplikitas $2+2+1=5$. Derajat telah habis, sehingga tidak ada faktor nonkonstan lain; ini tidak membutuhkan pengulangan pembuktian FTA.

### Audit cakupan dan sumber

- **PC10.01:** Bagian 1–3 memuat konstruksi pasangan real sebagai medan kompleks, identitas $i^2=-1$, bagian real/imajiner, operasi, konjugasi, invers nonnol, modulus, ketaksamaan segitiga, argumen nonnol dan cabang utama.
- **PC10.02:** Bagian 4–5 memuat perkalian polar, interpretasi rotasi/dilatasi, hasil bagi dan invers rotasi, serta bukti De Moivre untuk pangkat positif, nol dan negatif dengan pembatasan unsur nol.
- **PC10.03:** Bagian 6–7 memuat semua akar pangkat positif, bukti kelengkapan dan ketidakduplikasian, kasus akar nol, akar kesatuan serta orde primitif, jumlah akar kesatuan, pentagon dan derivasi eksak nilai kosinus 72 derajat.
- **PC10.04:** Bagian 8–9 memuat argumen selisih/hasil bagi, sudut berarah modulo satu putaran dan $\pi$, rasio silang kompleks, bukti kriteria real ekuivalen segaris/selingkaran melalui lokus Kartesius serta syarat titik berbeda.
- **PC10.05:** Bagian 10 memuat polinomial kompleks, pembuktian teorema sisa/faktor dan batas akar, multiplikitas, FTA sebagai pernyataan belum dibuktikan, serta pasangan akar konjugat dengan multiplikitas sama pada koefisien real.
- **Bukti sumber:** R1 §§15.1–15.2 hlm. 375–382 (PDF Library 391–398), R4 Ch3 problem 7 hlm. 49–50 (PDF 68–69) dibaca ulang. R7 II §5 hlm. 88–103 telah diaudit penuh melalui OCR oleh tim pada fase pemetaan. Formula bagian imajiner R1 hlm. 378 kurang jelas pada OCR; pembagian oleh $2i$ diverifikasi langsung dari definisi. Penalaran matriks, kuantifikasi orde akar kesatuan, kriteria rasio silang dua arah, dan pasangan multiplikitas konjugat merupakan pengembangan orisinal.
- Terdapat 54 latihan dan 10 evaluasi dengan 64 pembahasan terpisah. Tidak ada penggunaan kalkulus kompleks atau pembuktian Teorema Dasar Aljabar. Definisi eksponensial kompleks melalui deret tak berhingga tetap merupakan materi lanjutan.
