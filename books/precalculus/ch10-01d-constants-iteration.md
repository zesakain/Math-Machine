# Bab PC 10.1 D — Bilangan e, poligon untuk pi, pecahan berlanjut dan iterasi akar

> **Pertanyaan utama:** bagaimana kita memastikan bahwa suatu barisan benar-benar menghasilkan bilangan tertentu, dan bagaimana kita membatasi galat bila penghitungannya dihentikan?

PC 6 memperkenalkan e sebagai basis pertumbuhan majemuk; bagian sebelumnya di PC 10 membangun limit barisan, jumlah geometri dan ketaksamaan. Sekarang kita gunakan fondasi itu untuk memberi jaminan aproksimasi, membuktikan irasionalitas e, dan memahami beberapa algoritme matematika tanpa mengandalkan turunan.

Ketika kita menggunakan prosedur numerik, yang kita cari bukan hanya deretan angka yang terlihat stabil. Kita memerlukan alasan tentang keberadaan target, galat, serta syarat agar prosedur mendekatinya.

## 1. Bilangan e dan taksiran faktorial

Kita telah mendefinisikan bilangan e di PC 6 melalui limit jumlah faktorial parsial,

```math
S_m=\sum_{k=0}^m\frac1{k!},\qquad
e=\sup\{S_m:m\ge0\}.
```

Barisan S meningkat karena tiap suku baru positif. Ia terbatas atas (misalnya oleh 3), sehingga kelengkapan real menjamin supremum. Pada PC 6 kita juga membuktikan bahwa jumlah parsial mendekati supremum dan bahwa barisan pertumbuhan majemuk $(1+1/n)^n$ mendekati e.

Kata *faktorial* berkaitan dengan faktor, yakni bilangan yang dikalikan. Untuk k bilangan bulat positif, $k!=1\cdot2\cdots k$, sedangkan 0!=1 adalah produk kosong. Suku faktorial berkurang cepat, membuat jumlah e lebih mudah diperkirakan daripada beberapa deret lain.

### 1.1 Batas sisa

Untuk m≥1, kita tulis bagian setelah suku ke-m sebagai ekor,

```math
R_m=e-S_m=\sum_{j=1}^\infty\frac1{(m+j)!}.
```

Untuk setiap j≥1,

```math
(m+j)!=m!(m+1)(m+2)\cdots(m+j)
\ge m!(m+1)^j.
```

Karena semua faktor positif, mengambil kebalikan menghasilkan batas atas untuk suku ekor. Jumlah geometri dengan rasio $1/(m+1)<1$ memberi

```math
0<R_m\le
\frac1{m!}\sum_{j=1}^\infty
\left(\frac1{m+1}\right)^j
=\frac1{m\,m!}.
```

Ketaksamaan sebenarnya ketat di sebelah kanan, karena untuk j≥2 terdapat faktor $m+2>m+1$. Maka

```math
0<e-S_m<\frac1{m\,m!}.
```

Ini jaminan untuk nilai sebenarnya, bukan hanya selisih dua hasil aproksimasi yang kebetulan berdekatan.

### 1.2 Menghitung tanpa kehilangan alasan

Ambil m=5.

```math
S_5=1+1+\frac12+\frac16+\frac1{24}+\frac1{120}
=\frac{163}{60}.
```

Batas ekor adalah $1/(5\cdot120)=1/600$. Maka

```math
\frac{163}{60}<e<\frac{163}{60}+\frac1{600}.
```

Secara desimal ini memberi $2.716666\ldots<e<2.718333\ldots$.

Untuk m=8, pilihan itu lebih tajam:

```math
S_8=\frac{109601}{40320},
\qquad
0<e-S_8<\frac1{322560}.
```

Lebar interval kurang dari 0,000003101. Namun, lebar sempit tidak otomatis memastikan sebanyak itu digit desimal awal sama. Jika interval menyeberangi batas pembulatan, kita perlu mempersempitnya lagi.

Prinsipnya: bila ingin menjamin pembulatan sampai k tempat desimal, tunjukkan bahwa seluruh interval pembatas jatuh dalam satu sel pembulatan yang sama.

## 2. Membuktikan irasionalitas e

Bilangan **irasional** adalah real yang tidak dapat dinyatakan sebagai hasil bagi dua bilangan bulat dengan penyebut taknol. Kita ingin membuktikan bahwa e termasuk kelas tersebut.

Sifat irasional tidak dapat dibuktikan dengan menunjukkan banyak digit desimal yang tampak tidak berulang. Kita memerlukan argumen terhadap setiap kemungkinan pecahan.

Andaikan, demi kontradiksi, bahwa $e=p/q$ untuk p,q bilangan bulat dengan q≥1. Pilih bilangan bulat $m\ge\max(q,2)$.

Karena q membagi m!, bilangan

```math
m!e=m!\frac pq
```

adalah bilangan bulat.

Di sisi lain, $m!S_m$ juga bulat, karena untuk setiap k≤m, bilangan k! membagi m!. Maka selisih

```math
m!(e-S_m)
```

harus bilangan bulat.

Tetapi ketaksamaan ekor membuktikan

```math
0<m!(e-S_m)<\frac1m<1.
```

Tidak ada bilangan bulat di antara 0 dan 1. Kontradiksi tersebut membuat asumsi e rasional runtuh. Jadi e irasional.

Perhatikan dua komponen pembuktian: pembagi faktorial memastikan sesuatu bulat; batas sisa memastikan angka yang sama berada ketat di antara dua bilangan bulat berurutan. Keduanya diperlukan.

Hasil ini tidak membuktikan e transendental. Irasionalitas hanya menolak pecahan bilangan bulat. Transendensi menolak akar setiap polinomial taknol dengan koefisien rasional; itu lebih kuat dan bukan sasaran Precalculus.

**Kredit:** R7 Courant–Robbins, VI §2, hlm. 289–303 (PDF314–328), bagian e dan irasionalitasnya. Kita memakai kembali batas faktorial dari PC 6 dan memilih m≥q,2 untuk menghindari persoalan kasus penyebut kecil.

## 3. Pertumbuhan majemuk untuk laju sembarang

Pada PC 6, kita membuktikan $(1+1/n)^n\to e$. Saat itu kita menahan klaim laju r secara umum sampai memiliki fondasi barisan dan eksponen real. Sekarang kita dapat memperluas argumen tanpa turunan.

Kita ingin melihat bahwa untuk r real tetap,

```math
\left(1+\frac rn\right)^n\longrightarrow e^r,
```

dengan n cukup besar sehingga basis positif. Jika r=0, setiap suku bernilai 1, sama dengan $e^0$.

Ambil r>0. Untuk n besar, pilih bilangan bulat $m=\lfloor n/r\rfloor$, sehingga

```math
m\le n/r<m+1,
\qquad
\frac1{m+1}<\frac rn\le\frac1m.
```

Naikkan semua basis positif ke pangkat n:

```math
\left(1+\frac1{m+1}\right)^n
\le\left(1+\frac rn\right)^n
\le\left(1+\frac1m\right)^n.
```

Tuliskan batas kiri dan kanan dengan barisan majemuk B:

```math
B_{m+1}^{\,n/(m+1)}
\le\left(1+\frac rn\right)^n
\le B_m^{\,n/m}.
```

Dari definisi m, baik $n/m$ maupun $n/(m+1)$ mendekati r, dan kedua basis B mendekati e.

Mengapa mengganti basis/eksponen yang berubah dengan e dan r sah? Kita sudah memiliki hukum pangkat dan kontinuitas pangkat real terhadap eksponen di PC 6. Untuk basis positif yang mendekati e, ambil dua basis tetap mendekati e dari bawah dan atas. Pilih keduanya lebih besar dari 1. Untuk eksponen yang mendekati r, pilih dua **eksponen rasional positif** yang mengapitnya dan mendekati r. Monotonitas pangkat dalam basis positif untuk eksponen positif dan dalam eksponen untuk basis >1 mengapit hasil di antara pangkat rasional basis tetap.

Dengan memilih eksponen rasional cukup rapat, pangkat e pada keduanya dapat dibuat sedekat mungkin dengan $e^r$. Untuk eksponen rasional tetap, perubahan basis kecil juga membuat pangkat kecil perubahannya: akar positif dan pangkat bulat kontinu melalui identitas selisih pangkat dan batas positif pada basis. Pilih kedua basis tetap cukup dekat dengan e untuk memenuhi toleransi. Argumen ini membuktikan batas kiri dan kanan mendekati $e^r$ tanpa memakai klaim bahwa setiap operasi limit selalu boleh ditukar.

Jika r negatif, tulis r=-s dengan s>0. Untuk n>s,

```math
\left(1-\frac sn\right)^{-n}
=\left(1+\frac{s}{n-s}\right)^n.
```

Pilih m sebagai lantai $(n-s)/s$. Batas yang sama berlaku untuk basis kanan, dan $n/m$ serta $n/(m+1)$ mendekati s. Jadi ruas kanan mendekati $e^s>0$. Dengan mengambil kebalikan (karena nilai batas positif), hasil awal mendekati $e^{-s}=e^r$.

Ini menyediakan pembenaran untuk pertumbuhan majemuk dengan r tetap dan periode yang semakin kecil. Argumen tidak berarti bahwa suatu proses nyata selalu memiliki laju r konstan.

Rumus deret eksponensial untuk argumen real sembarang akan kembali dibahas ketika konvergensi deret fungsi dan teknik deret dipelajari dalam Calculus II. Dalam bagian ini kita hanya membuktikan limit majemuk laju tetap; definisi e dengan jumlah faktorial tetap sudah disahkan.

## 4. Pi melalui poligon beraturan

Konstanta π adalah rasio keliling lingkaran terhadap diameternya. Pada lingkaran satuan, keliling $2\pi$. Geometri memberi cara membatasi nilai tersebut dengan poligon beraturan dari dalam dan luar.

Kita tidak akan mengklaim bahwa satu perhitungan poligon menghasilkan seluruh digit π. Kita akan memberi dua batas yang semakin rapat.

### 4.1 Poligon dalam

Untuk poligon beraturan n sisi yang terinskripsi dalam lingkaran satuan (n≥3), sudut pusat antara dua titik berturutan adalah $2\pi/n$.

Tarik garis dari pusat menuju titik tengah suatu sisi. Segitiga siku-siku yang terbentuk memiliki hipotenusa 1 dan kaki di depan sudut $\pi/n$ sama dengan setengah panjang sisi.

Jadi panjang sisi dalam

```math
s_n=2\sin(\pi/n).
```

Keliling poligon dalam $2n\sin(\pi/n)$. Setengah keliling adalah

```math
L_n=n\sin(\pi/n).
```

### 4.2 Poligon luar

Untuk poligon beraturan yang sisi-sisinya menyinggung lingkaran, radius menuju titik singgung panjangnya 1. Setengah sisi poligon luar adalah $\tan(\pi/n)$, sehingga setengah keliling

```math
U_n=n\tan(\pi/n).
```

Dari ketaksamaan geometri PC 8,

```math
\sin(\pi/n)<\pi/n<\tan(\pi/n)
\qquad(n\ge3).
```

Maka

```math
L_n<\pi<U_n.
```

Penalaran ini mengikat antara nilai π sebagai ukuran geometri dan panjang poligon, bukan mendefinisikan π dari kalkulator fungsi sinus. Pada metode Archimedes, panjang sisi setelah menggandakan jumlah sisi diperoleh dengan geometri dan akar kuadrat, sehingga tidak memerlukan nilai numerik π sebagai masukan.

### 4.3 Menggandakan jumlah sisi

Tuliskan $\theta=\pi/n$. Untuk poligon dengan 2n sisi, sudut setengahnya $\theta/2$.

```math
L_{2n}=2n\sin(\theta/2).
```

Karena $\sin\theta=2\sin(\theta/2)\cos(\theta/2)$ dan $0<\cos(\theta/2)<1$,

```math
L_n=L_{2n}\cos(\theta/2)<L_{2n}.
```

Batas bawah naik ketika jumlah sisi digandakan.

Untuk batas atas, rumus tangen ganda memberi

```math
\tan\theta=\frac{2\tan(\theta/2)}
{1-\tan^2(\theta/2)}.
```

Karena $0<\theta\le\pi/3$, penyebut positif dan kurang dari 1. Maka $U_n>U_{2n}$. Batas atas turun.

### 4.4 Mengukur lebar interval

Kita ingin menunjukkan bahwa perbedaan dua batas dapat dibuat kecil.

```math
\begin{aligned}
U_n-L_n
&=n(\tan\theta-\sin\theta)\\
&=n\sin\theta\frac{1-\cos\theta}{\cos\theta}.
\end{aligned}
```

Pada n≥3, $0<\theta\le\pi/3$ dan $\cos\theta\ge1/2$. Selain itu, $\sin\theta\le\theta$ dan $1-\cos\theta\le\theta^2/2$ dari estimasi PC 8.

Maka

```math
0<U_n-L_n\le n\theta^3=\frac{\pi^3}{n^2}.
```

Dari poligon luar persegi (n=4), $U_4=4$ sehingga $\pi<4$. Akibatnya

```math
U_n-L_n<\frac{64}{n^2}.
```

Jika ingin lebar interval kurang dari 0,001 berdasarkan batas konservatif ini, cukup n lebih besar daripada $\sqrt{64000}$. Kita dapat memilih n=256 atau menggandakan mulai n=4 hingga 256. Batas ini bukan ukuran galat tajam Archimedes, tetapi jaminan eksplisit.

### 4.5 Perhitungan dengan segi enam dan segi dua belas

Untuk n=6, sudut $\theta=\pi/6$. Kita tahu $\sin\theta=1/2$ dan $\tan\theta=1/\sqrt3$, sehingga

```math
3<\pi<2\sqrt3.
```

Jika n=12, dari identitas sudut selisih atau setengah sudut,

```math
\sin(\pi/12)=\frac{\sqrt6-\sqrt2}{4},
\qquad \tan(\pi/12)=2-\sqrt3.
```

Maka

```math
3(\sqrt6-\sqrt2)<\pi<12(2-\sqrt3).
```

Secara kasar interval kedua sekitar (3,1058;3,2154), lebih sempit daripada interval pertama (3;3,4642). Kita dapat mempersempitnya melalui setengah sudut, menggunakan akar kuadrat serta tanda positif yang sesuai.


Untuk memulai dari persegi, gunakan panjang sisi dalam $s_4=\sqrt2$. Jika panjang sisi saat ini s_n dan radius 1, setengah sisi adalah $\sin\theta=s_n/2$. Karena $\theta=\pi/n$ berada pada kuadran I untuk n≥3,

```math
\cos\theta=\sqrt{1-s_n^2/4},\qquad
s_{2n}=\sqrt{2-2\sqrt{1-s_n^2/4}}.
```

Rumus ini memungkinkan kita menghitung sisi poligon 8,16,32 dan seterusnya dengan akar kuadrat, tanpa perlu mengetahui angka π lebih dahulu. Bentuk akar bersarang muncul karena kita menerapkan rumus berulang; sifat s_n positif membuat pilihan akar tidak ambigu.

Setengah sisi luar $t_n=\tan\theta$ dapat juga diperbarui melalui

```math
t_{2n}=\frac{t_n}{1+\sqrt{1+t_n^2}},
```

sebab $\tan(\theta/2)=\sin\theta/(1+\cos\theta)$ untuk sudut terkait. Mulailah dengan $t_4=1$; batas atasnya $U_n=nt_n$.

R7 hlm. 300 juga menyebut deret Leibniz untuk π/4, jumlah kebalikan kuadrat yang berkaitan dengan π², serta produk Wallis. Ketiganya merupakan hubungan lain antara π dan bilangan bulat. Bukti deret dan produk tersebut tidak mengikuti dari rumus poligon saja, sehingga pembuktiannya ditunda ke Calculus II. Irasionalitas dan transendensi π juga bukan hasil dari estimasi poligon ini.

Kita tidak membuktikan irasionalitas π dengan prosedur ini. Dua barisan poligon yang mendekati nilai sama belum menyatakan apakah limit itu rasional atau irasional.

## 5. Pecahan berlanjut

Pecahan berlanjut (*continued fraction*) menyusun pembagian secara bertingkat. Bentuk sederhana dimulai dari bilangan bulat $a_0$ dan dilanjutkan oleh bilangan bulat positif $a_1,a_2,\ldots$

```math
[a_0;a_1,a_2,\ldots]
=a_0+\cfrac1{a_1+\cfrac1{a_2+\cdots}}.
```

Untuk bentuk berhingga, kita menghitung dari bagian terdalam ke luar. Untuk bentuk takhingga, simbol tersebut baru bermakna setelah menunjukkan bahwa pecahan berhingga yang memotongnya mendekati nilai tertentu.

### 5.1 Contoh berhingga dan algoritme Euclid

Hitung $[1;2,3]$. Dari dalam, $2+1/3=7/3$, sehingga

```math
[1;2,3]=1+\frac37=\frac{10}{7}.
```

Sebaliknya, untuk bilangan rasional positif, algoritme Euclid menemukan bagi bulat dan sisa. Untuk 17/5,

```math
17=3\cdot5+2,\qquad
5=2\cdot2+1,\qquad
2=2\cdot1.
```

Dengan membalik hasil bagi pada tiap sisa,

```math
\frac{17}5=3+\frac25
=3+\frac1{2+1/2}=[3;2,2].
```

Algoritme berakhir karena sisa positif menurun sebagai bilangan bulat. Representasi berhingga tidak sepenuhnya unik jika bagian akhir diizinkan bernilai 1: $[a_0;\ldots,a_k]=[a_0;\ldots,a_k-1,1]$ untuk $a_k\ge2$.

### 5.2 Konvergen dan rekurensi

Pecahan berhingga sampai indeks n disebut **konvergen** dalam konteks continued fraction. Kita tulis $p_n/q_n$. Kata konvergen menunjukkan arah menuju satu nilai, tetapi untuk bagian ini ia juga nama setiap pemotongan, bukan klaim bahwa semua pemotongan sama.

Inisialisasi

```math
p_{-2}=0,\ p_{-1}=1,\qquad
q_{-2}=1,\ q_{-1}=0.
```

Untuk n≥0, tetapkan

```math
p_n=a_np_{n-1}+p_{n-2},\quad
q_n=a_nq_{n-1}+q_{n-2}.
```

Dari perkalian matriks

```math
\begin{pmatrix}a_0&1\\1&0\end{pmatrix}
\cdots
\begin{pmatrix}a_n&1\\1&0\end{pmatrix}
=
\begin{pmatrix}p_n&p_{n-1}\\q_n&q_{n-1}\end{pmatrix},
```

yang dapat dibuktikan dengan induksi, kolom pertama memberikan pembilang/penyebut pecahan berlanjut berhingga. Matriks setiap faktor merepresentasikan operasi $z\mapsto a+1/z$ pada argumen sah; untuk tahap terakhir, pembacaan nilai a_n dapat dipandang langsung sebagai kolom $(a_n,1)$, sehingga tidak perlu membuat pembagian real oleh nol.

Setiap matriks faktor berdeterminan -1. Maka

```math
p_nq_{n-1}-p_{n-1}q_n=(-1)^{n+1}.
```

Untuk n≥1, kedua penyebut positif, sehingga

```math
\frac{p_n}{q_n}-\frac{p_{n-1}}{q_{n-1}}
=\frac{(-1)^{n+1}}{q_nq_{n-1}}.
```

Selisih pemotongan berturutan berganti tanda dan magnitudonya kecil jika penyebut besar.

### 5.3 Mengapa pemotongan takhingga mendekati satu nilai

Untuk n≥2, rekurensi menulis konvergen baru sebagai rata-rata berbobot dua sebelumnya:

```math
\frac{p_n}{q_n}
=\frac{a_nq_{n-1}(p_{n-1}/q_{n-1})
+q_{n-2}(p_{n-2}/q_{n-2})}
{a_nq_{n-1}+q_{n-2}}.
```

Bobotnya positif. Maka konvergen baru berada di antara dua konvergen sebelumnya. Dengan tanda selisih tadi, pemotongan indeks genap membentuk batas bawah yang naik; indeks ganjil membentuk batas atas yang turun. Interval yang dibentuk setiap pasangan berturutan bersarang.

Untuk n≥2, $q_n\ge q_{n-1}+q_{n-2}$ dengan $q_0=1$ dan $q_1\ge1$, sehingga q_n menuju tak hingga. Lebar interval $1/(q_nq_{n-1})$ menuju nol.

Kelengkapan real memastikan ada satu nilai yang berada pada semua interval bersarang; lebarnya yang menuju nol menjamin hanya satu. Ini membuktikan konvergensi pecahan berlanjut sederhana takhingga dengan koefisien positif setelah $a_0$.

### 5.4 Dua contoh terkenal

Dari

```math
\sqrt2=1+(\sqrt2-1)
=1+\frac1{1+\sqrt2},
```

dan $1+\sqrt2=2+1/(1+\sqrt2)$, kita memperoleh pola

```math
\sqrt2=[1;2,2,2,\ldots].
```

Untuk memverifikasi bahwa hasil ini adalah limit pemotongan, perhatikan bahwa $\sqrt2$ terletak di antara dua konvergen pertama 1 dan 3/2. Rekurensi lengkap dari bentuk tail yang positif menempatkan $\sqrt2$ di antara konvergen berturutan berikutnya; atau alternatifnya, gunakan bahwa pemotongan ekor memenuhi fungsi $u\mapsto1/(2+u)$ pada [0,1], yang berkontraksi, dan nilai tetapnya $\sqrt2-1$.

Konvergen awal adalah 1,3/2,7/5,17/12,41/29. Setiap pasangan genap/ganjil memberi batas.

Untuk rasio emas positif $\varphi=(1+\sqrt5)/2$, berlaku $\varphi=1+1/\varphi$. Maka pecahan berlanjutnya $[1;1,1,\ldots]$. Konvergen 1,2,3/2,5/3,8/5,13/8 dan seterusnya memberi rasio bilangan Fibonacci berturutan.

Kita tidak menggeneralisasi bahwa setiap bilangan irasional mempunyai pola periodik dalam pecahan berlanjutnya. Periodisitas untuk irasional kuadrat merupakan hasil yang lebih khusus, dengan bukti yang tidak dibangun dalam bab ini.

## 6. Iterasi akar dan syarat titik tetap

**Iterasi** adalah pengulangan penerapan aturan yang sama; dari Latin *iterare*, mengulang. Penerapan berulang suatu fungsi F dimulai dari nilai awal yang jelas:

```math
x_0=c,\qquad x_{n+1}=F(x_n).
```

Jika barisan konvergen ke L dan F cukup kontinu di L, kita dapat memperoleh $L=F(L)$. Namun persamaan titik tetap saja tidak membuktikan bahwa barisan konvergen, juga tidak menjamin memilih akar yang benar.

### 6.1 Akar bersarang yang terbukti konvergen

Ambil

```math
a_0=0,\qquad a_{n+1}=\sqrt{1+a_n}.
```

Semua suku terdefinisi karena $a_0$ nonnegatif dan akar menghasilkan nonnegatif.

Akan kita buktikan urutan naik dan terbatas. Pertama, $a_1=1\ge a_0$. Jika $a_n\ge a_{n-1}$, monotonitas akar positif memberi

```math
a_{n+1}=\sqrt{1+a_n}\ge
\sqrt{1+a_{n-1}}=a_n.
```

Kedua, jika a_n≤2, maka $a_{n+1}\le\sqrt3<2$. Dengan induksi semua suku berada dalam [0,2]. Jadi barisan monoton terbatas dan konvergen ke L≥0.

Dari relasi $a_{n+1}^2=1+a_n$, dengan mengambil pendekatan nilai pada polinomial, kita peroleh $L^2=1+L$. Solusi kuadrat

```math
L=\frac{1\pm\sqrt5}{2}.
```

Karena L nonnegatif, L adalah rasio emas positif.

Perhatikan urutan alasan: pertama konvergensi, baru persamaan limit, lalu pemilihan akar. Jika hanya menyelesaikan persamaan kuadrat, kita belum membuktikan bahwa akar bersarang mendekati akar tersebut.

### 6.2 Iterasi kubik dengan batas eksplisit

Sumber R7 Supplement VI memberi contoh iterasi

```math
x_0=0,\qquad x_{n+1}=\frac1{3-x_n^2}.
```

Periksa domain terlebih dahulu. Untuk $x\in[0,1/2]$, penyebut berada antara 11/4 dan 3. Maka

```math
\frac13\le F(x)\le\frac4{11}<\frac12.
```

F memetakan interval [0,1/2] ke dirinya sendiri. Karena F meningkat pada interval tersebut, x₁≥x₀ mengakibatkan barisan naik melalui induksi. Ia dibatasi 1/2, sehingga konvergen. Nilai L dalam interval memenuhi

```math
L(3-L^2)=1,
\qquad L^3-3L+1=0.
```

Tidak semua akar kubik adalah hasil iterasi dari nilai awal itu. Untuk melihat keunikan titik tetap dalam interval, ambil u,v di [0,1/2]:

```math
|F(u)-F(v)|
=\frac{|u-v||u+v|}{(3-u^2)(3-v^2)}
\le\frac{16}{121}|u-v|.
```

Jika u dan v dua titik tetap berbeda, ketaksamaan itu akan menuntut $1\le16/121$, mustahil. Jadi hanya satu titik tetap dalam interval.

Bahkan kita dapat membatasi galat iterasi. Untuk q=16/121 dan titik tetap L,

```math
|x_{n+1}-L|\le q|x_n-L|,
\qquad
|x_n-L|\le \frac12q^n.
```

Ini membuktikan galat berkurang setidaknya menurut batas tersebut. Kita tidak mengklaim q merupakan konstanta optimal.

### 6.3 Tidak semua iterasi konvergen

Untuk $x_{n+1}=1-x_n$ dengan $x_0=0$, urutannya 0,1,0,1,... tidak memiliki limit. Fungsi itu memiliki titik tetap 1/2, tetapi keberadaannya tidak membuat semua nilai awal mengarah ke sana.

Untuk $x_{n+1}=2x_n$ dan $x_0=0$, barisan konstan nol dan konvergen. Untuk x₀=1, barisan $2^n$ tidak terbatas. Nilai awal dan interval yang dipertahankan penting.

Di PC 11, kita akan mengembangkan pengertian kontinuitas dan mengapa batas titik demi titik dari fungsi-fungsi tidak selalu mempertahankan sifat kontinu. Di sini fokus kita pada iterasi bilangan dengan pembuktian konvergensi spesifik.

## 7. Latihan bertahap

### A. Faktorial, e dan aproksimasi

1. Hitung $S_3$ dan $S_4$ sebagai pecahan.
2. Hitung $S_6$ sebagai pecahan, kemudian tulis interval pembatas untuk e.
3. Berapa batas ekor setelah suku $1/7!$?
4. Jika m=9, periksa apakah batas ekor kurang dari $10^{-6}$.
5. Dengan menggunakan $S_5$, apakah interval pembatas menjamin pembulatan e sampai tiga desimal? Jelaskan.
6. Buktikan $e<3$ menggunakan ketaksamaan $k!\ge2^{k-1}$ untuk k≥1, dengan ketaksamaan ketat setidaknya pada satu suku.
7. Jelaskan mengapa $m!S_m$ bulat untuk setiap m bulat taknegatif.
8. Andaikan e=p/15. Gunakan m tertentu untuk menunjukkan kontradiksi faktorial. Tidak perlu mengetahui p.
9. Mengapa pembuktian bahwa e irasional tidak membuktikan e transendental?
10. Untuk r=2, tulis pembatas pada $(1+2/n)^n$ dari prinsip bagian 3 ketika n genap. Apa nilai limitnya?
11. Untuk r=-1 dan n>1, tulis kembali $(1-1/n)^{-n}$ dalam bentuk faktor majemuk positif. Apa nilai yang didekati bentuk awalnya?
12. Jelaskan mengapa basis $1+r/n$ harus positif bagi argumen laju majemuk umum (walaupun pangkat n bulat).

### B. Aproksimasi pi

13. Untuk poligon dalam dan luar n=4 pada lingkaran satuan, hitung $L_4$ dan $U_4$ tanpa kalkulator trig.
14. Untuk n=6, turunkan panjang sisi dalam dan setengah keliling luar dari segitiga siku-siku.
15. Untuk n=8, gunakan rumus akar setengah sudut dari persegi. Tentukan panjang sisi dan $L_8$.
16. Untuk n=8, hitung $t_8$ dari $t_4=1$ dan tentukan $U_8$.
17. Buktikan $L_{2n}>L_n$ dari identitas sudut ganda.
18. Buktikan $U_{2n}<U_n$ dengan rumus tangen ganda.
19. Pilih jumlah sisi dengan batas lebar interval kurang dari 0,01 menggunakan $64/n^2$. Berikan satu pilihan pangkat dua.
20. Untuk n=12, gunakan $2-\sqrt3$ sebagai tangen dan tulis interval pembatas π dalam bentuk eksak.
21. Jelaskan mengapa sebuah batas interval π yang semakin sempit tidak dengan sendirinya membuktikan irasionalitasnya.

### C. Pecahan berlanjut dan iterasi

22. Ubah $[2;3,4]$ menjadi pecahan.
23. Ubah 29/12 ke pecahan berlanjut melalui algoritme Euclid.
24. Hitung lima konvergen pertama $[2;1,1,1,\ldots]$ dengan rekurensi.
25. Untuk $[1;3,3,3,\ldots]$, hitung empat konvergen pertama dan interval berdasarkan dua yang terakhir.
26. Buktikan bahwa determinan dua konvergen berturutan bernilai mutlak 1 dengan rekurensi.
27. Hitung lima konvergen pertama $[1;2,2,\ldots]$. Beri batas √2 dari dua yang terakhir.
28. Untuk $\varphi=[1;1,\ldots]$, gunakan persamaan titik tetap dan pilih akar yang sah.
29. Dengan $x_0=0$ dan $x_{n+1}=\sqrt{2+x_n}$, buktikan urutan naik dan dibatasi 2, lalu temukan limit.
30. Untuk iterasi $x_{n+1}=1/(3-x_n^2)$ dan $x_0=0$, hitung $x_1$ dan $x_2$ secara eksak.
31. Gunakan batas q=16/121 untuk memperkirakan galat sesudah tiga iterasi pada soal 30.
32. Berikan contoh fungsi yang mempunyai titik tetap tetapi iterasi dari suatu nilai awal tidak konvergen.
33. Untuk $x_{n+1}=(x_n+3)/2$ dan $x_0=0$, temukan bentuk eksplisit serta limit; buktikan rumus dengan induksi.
34. Mengapa menyelesaikan $L=\sqrt{1+L}$ tidak cukup untuk membuktikan bahwa akar bersarang yang bersangkutan mempunyai limit?
35. Untuk $F(x)=1/(2+x)$ di [0,1], buktikan $|F(u)-F(v)|\le |u-v|/4$. Gunakan untuk menjelaskan konvergensi nilai ekor pecahan berlanjut √2.
36. Jelaskan kapan kita boleh menggunakan pembagian dalam rekurensi $x_{n+1}=1/(3-x_n^2)$. Apakah setiap nilai awal real sah untuk semua iterasi?

## 8. Evaluasi penguasaan

1. Hitung jumlah faktorial hingga $1/5!$ dan interval jaminan untuk e. Bandingkan dengan batas bila dihentikan pada m=4.
2. Tunjukkan dengan argumen faktorial bahwa e tidak mungkin berbentuk p/8.
3. Jika $r=3$ dan n kelipatan 3, tuliskan $(1+3/n)^n$ dengan barisan $B_m=(1+1/m)^m$. Deduksi limit dengan alasan.
4. Hitung $L_8$ dan $U_8$ dalam akar kuadrat. Jelaskan mengapa keduanya mengapit π.
5. Pilih n=128. Apakah rumus $64/n^2$ menjamin lebar interval π kurang dari 0,005? Tunjukkan.
6. Ubah 43/19 ke pecahan berlanjut melalui Euclid, lalu hitung kembali nilainya dari bentuk berlanjut.
7. Untuk pecahan berlanjut $[0;2,2,\ldots]$, tentukan empat konvergen pertama dan nilai yang didekati dengan persamaan titik tetap serta argumen kontraksi.
8. Buktikan bahwa pada continued fraction sederhana takhingga, penyebut konvergen tidak mungkin tetap terbatas.
9. Untuk akar bersarang $x_{n+1}=\sqrt{3+x_n}$ dari $x_0=0$, buktikan konvergensi dengan batas 3 dan temukan nilai limit.
10. Bandingkan $x_{n+1}=1-x_n$ dari $x_0=0$ dan x₀=1/2. Apakah nilai titik tetap saja memprediksi perilaku keduanya dengan benar?

## 9. Pembahasan latihan

### A. Faktorial, e dan aproksimasi

1. $S_3=8/3$, $S_4=65/24$.
2. $S_6=(163/60)+1/720=1957/720$. Jadi $1957/720<e<1957/720+1/4320$.
3. $7!=5040$, sehingga batas $1/(7\cdot5040)=1/35280$.
4. $9!=362880$, sehingga batas $1/(9\cdot362880)=1/3265920<10^{-6}$.
5. Tidak. Interval $(2.716666\ldots,2.718333\ldots)$ menyeberangi batas pembulatan pada tiga desimal. Perlu m lebih besar atau batas ekor lebih tajam.
6. Induksi: dari $k!\ge2^{k-1}$ dan k+1≥2, didapat $(k+1)!\ge2^k$. Ketaksamaan ketat untuk k≥3. Jumlah semua suku terbalik dibatasi oleh $1+\sum_{k=1}^\infty 2^{-(k-1)}=3$. Karena misalnya suku 1/3! lebih kecil dari batas 1/4, selisih positif tetap, sehingga e<3.
7. $m!S_m=\sum_{k=0}^m m!/k!$. Setiap hasil bagi ialah produk bilangan bulat k+1 sampai m (atau 1 jika k=m).
8. Pilih m=15. Karena 15 membagi 15!, $m!e$ bulat, begitu juga $m!S_m$. Selisih di antara 0 dan $1/m=1/15$, tidak mungkin bulat.
9. Irasional hanya berarti bukan pecahan rasional. Bilangan √2 irasional tetapi akar polinomial $x^2-2$ berkoefisien bulat, jadi tidak transendental. Sifat lebih kuat memerlukan bukti tambahan.
10. Jika n=2m, maka $(1+2/n)^n=((1+1/m)^m)^2=B_m^2$. Karena $B_m\to e$, limit $e^2$ (perkalian bilangan mendekati e sah karena faktor terbatas).
11. $(1-1/n)^{-n}=(1+1/(n-1))^n=B_{n-1}^{n/(n-1)}$ mendekati e. Basis awal positif; bentuk awal kebalikan dari bentuk tersebut, sehingga mendekati 1/e.
12. Untuk n besar relatif terhadap |r|, $1+r/n>0$. Pembuktian memakai eksponen real dan monotonitas pangkat pada basis positif. Jika basis nol atau negatif, hukum pangkat real tersebut tidak selalu berlaku; kasus awal yang berhingga tidak menentukan limit.

### B. Aproksimasi pi

13. $L_4=4\sin(\pi/4)=2\sqrt2$. $U_4=4\tan(\pi/4)=4$.
14. Setengah sisi dalam $\sin(\pi/6)=1/2$, sisi dalam 1. Setengah sisi luar $\tan(\pi/6)=1/\sqrt3$, jadi $U_6=6/\sqrt3=2\sqrt3$.
15. Sisi dalam $s_8=\sqrt{2-\sqrt2}$ dari rumus setengah sudut. $L_8=4s_8=4\sqrt{2-\sqrt2}$.
16. $t_8=1/(1+\sqrt2)=\sqrt2-1$, sehingga $U_8=8(\sqrt2-1)$.
17. Dengan $\theta=\pi/n$, $L_n=n\sin\theta=2n\sin(\theta/2)\cos(\theta/2)=L_{2n}\cos(\theta/2)<L_{2n}$.
18. $U_n=n\tan\theta=2n\tan(\theta/2)/(1-\tan^2(\theta/2))$. Penyebut positif kurang dari satu, jadi $U_n>2n\tan(\theta/2)=U_{2n}$.
19. Perlu n²>6400, n>80. Pilih n=128, sehingga $64/n^2=1/256<0.01$.
20. Batas eksak $3(\sqrt6-\sqrt2)<\pi<12(2-\sqrt3)$.
21. Bilangan rasional juga dapat diperkirakan oleh interval bersarang yang lebarnya menuju nol. Prosedur tersebut menjelaskan letak target, tidak menguji apakah ia memiliki representasi sebagai pecahan.

### C. Pecahan berlanjut dan iterasi

22. $[2;3,4]=2+1/(3+1/4)=2+4/13=30/13$.
23. $29=2\cdot12+5$, $12=2\cdot5+2$, $5=2\cdot2+1$, $2=2\cdot1$, sehingga $[2;2,2,2]$.
24. Pembilang/penyebut berturut-turut 2/1,3/1,5/2,8/3,13/5.
25. Konvergen 1/1,4/3,13/10,43/33. Batas terakhir $13/10$ dan $43/33$, dengan lebar $1/(10\cdot33)$.
26. Tulis $D_n=p_nq_{n-1}-p_{n-1}q_n$. Rekurensi memberi $D_n=p_{n-2}q_{n-1}-p_{n-1}q_{n-2}=-D_{n-1}$. Pada n=0, $D_0=-1$. Maka $D_n=(-1)^{n+1}$, magnitudo 1.
27. Konvergen 1,3/2,7/5,17/12,41/29. Dua yang terakhir memberi $41/29<\sqrt2<17/12$. Verifikasi alternatif: kuadrat 41/29 lebih kecil dari 2 karena 1681<1682; kuadrat 17/12 lebih besar karena 289>288.
28. Ekor identik memberi $\varphi=1+1/\varphi$. Kalikan φ positif, $\varphi^2-\varphi-1=0$. Pilih $(1+\sqrt5)/2$ karena konvergen positif dan batas 1 sampai 2.
29. $x_1=\sqrt2>x_0$. F(x)=√(2+x) meningkat di [0,2] dan memetakan [0,2] kembali ke [0,2], sebab √(2+2)=2. Jadi naik terbatas. Limit memenuhi $L^2=2+L$, akar 2 atau -1; L≥0 sehingga 2.
30. $x_1=1/3$, $x_2=1/(3-1/9)=9/26$.
31. Dari estimasi galat bagian 6.2, $|x_3-L|\le\frac12(16/121)^3$.
32. F(x)=1-x mempunyai titik tetap x=1/2. Dari $x_0=0$, urutan 0,1,0,1,... divergen. Ini penyangkal terhadap klaim semua iterasi konvergen jika titik tetap ada.
33. Bentuk eksplisit $x_n=3(1-2^{-n})$. Pada n=0, hasil nol. Jika rumus benar pada n, maka $(x_n+3)/2=3(1-2^{-(n+1)})$. Karena $2^{-n}\to0$, limit 3.
34. Persamaan itu hanya kondisi perlu bagi limit yang ada dan nonnegatif. Kita harus memastikan barisan terdefinisi, konvergen, dan operasi akar dapat diterapkan pada limit; bukti monoton terbatas memenuhi syarat tersebut pada contoh ini.
35. $|F(u)-F(v)|=|u-v|/((2+u)(2+v))\le|u-v|/4$. F menjaga [0,1] dan memiliki titik tetap α=√2-1 di dalam interval. Dari $|x_{n+1}-\alpha|\le|x_n-\alpha|/4$, induksi menghasilkan galat paling besar $4^{-n}|x_0-\alpha|$. Jadi ekor mendekati α, dan pecahan penuh mendekati 1+α=√2.
36. Setiap langkah harus memenuhi $3-x_n^2\ne0$. Nilai awal ±√3 langsung tidak sah. Ada pula nilai awal lain yang suatu saat dapat menghasilkan nilai terlarang; interval [0,1/2] dipilih untuk menjamin semua iterasi sah.

## 10. Pembahasan evaluasi penguasaan

1. $S_5=163/60$. Interval $(163/60,\,163/60+1/600)$. Untuk m=4, $S_4=65/24$ dan lebar $1/96$; interval m=5 jauh lebih sempit.
2. Jika e=p/8, pilih m=8. Bilangan $8! e$ dan $8! S_8$ keduanya bulat. Selisih $8!(e-S_8)$ lebih dari 0 dan kurang dari 1/8, kontradiksi.
3. Jika n=3m, maka $(1+3/n)^n=(1+1/m)^{3m}=B_m^3$. Karena $B_m\to e$ dan pangkat tiga kontinu (identitas selisih kubik dan keterbatasan), limit $e^3$.
4. $L_8=4\sqrt{2-\sqrt2}$ dan $U_8=8(\sqrt2-1)$. Poligon dalam memiliki sisi 2sin(π/8), poligon luar 2tan(π/8); ketaksamaan $\sin\theta<\theta<\tan\theta$ mengapit π.
5. $64/128^2=1/256=0.00390625<0.005$. Ya, jaminan cukup.
6. $43=2(19)+5$, $19=3(5)+4$, $5=1(4)+1$, $4=4(1)$. Bentuk $[2;3,1,4]$. Dari dalam: $1+1/4=5/4$, $3+4/5=19/5$, $2+5/19=43/19$.
7. Konvergen 0,1/2,2/5,5/12. Ekor memenuhi $u=1/(2+u)$ dengan akar positif $\sqrt2-1$. Fungsi kontraksi pada [0,1] dengan konstanta 1/4, sehingga pemotongan yang mulai dari 0 mendekati akar itu.
8. Karena semua a_n≥1 untuk n≥1, $q_n\ge q_{n-1}+q_{n-2}$. $q_0=1$ dan $q_1\ge1$; selanjutnya setiap dua langkah paling sedikit menggandakan penyebut awal pasangan karena barisan tidak menurun. Maka penyebut membesar tanpa batas.
9. F meningkat pada [0,3] dan memetakan interval itu ke dalamnya, karena $\sqrt{3+3}=\sqrt6<3$. x₁≥x₀, sehingga urutan naik dan terbatas. Limit L≥0 memenuhi $L^2=3+L$, jadi $L=(1+\sqrt{13})/2$.
10. Dari 0, nilai bergantian 0 dan 1, tidak konvergen. Dari 1/2, nilai tetap 1/2 untuk semua n. Persamaan titik tetap sama tidak membedakan perilaku dari nilai awal. Karena itu titik tetap perlu dipisahkan dari bukti konvergensi iterasi.

## 11. Kredit dan titik berhenti

R7 Courant–Robbins, *What Is Mathematics?*, VI §2 hlm.289–303 (PDF314–328), Supplement VI hlm.322–328 (PDF347–353), dan Appendix hlm.537–538 (PDF562–563), menjadi sumber untuk definisi e dari jumlah parsial, estimasi dan irasionalitas e, poligon dalam/luar serta rumus akar bersarang, continued fractions √2/rasio emas, dan iterasi akar serta kubik. Pemaparan dan latihan dibuat baru, dengan estimasi eksplisit dan pembuktian kondisi konvergensi, termasuk kontraksi kubik pada interval yang dipertahankan.

R3 *Calculus Made Easy*, Bab XIV hlm.150–156, diperiksa langsung pada PC6 untuk konteks pemajemukan. Limit majemuk laju umum dibuktikan sekarang dengan pengapitan; deret eksponensial argumen real sembarang serta rumus Leibniz, jumlah kuadrat balik dan produk Wallis masih menunggu teori deret. Sifat irasionalitas π, transendensi π dan e, serta teorema umum periodic continued fraction tidak diklaim telah dibuktikan. Supplement VI mengenai limit pointwise dan peran kontinuitas ditangani pada PC11.

Sebelum menuju evaluasi integratif, pastikan Anda dapat membedakan nilai pasti, batas galat, dan perkiraan; menurunkan ketaksamaan poligon tanpa kalkulator π; membaca rekurensi konvergen serta membuktikan interval bersarang; dan tidak menyimpulkan konvergensi iterasi hanya dari adanya titik tetap.

[Kembali ke peta Precalculus](README.md).
