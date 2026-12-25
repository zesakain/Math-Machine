# Bab 11.1 B — Produk dalam fungsi, Legendre dan pendekatan ortogonal

Sebelumnya kita memandang polinomial sebagai vektor melalui koefisiennya. Hari ini kita akan mengukur kemiripan berdasarkan nilai fungsi di suatu interval, bukan sekadar kemiripan antar-koefisien.

Bayangkan dua grafik yang berbeda bentuk tetapi dekat di sepanjang interval. Kita ingin mendefinisikan jarak yang mempertimbangkan seluruh interval, bukan hanya satu titik. Integral kuadrat menyediakan ukuran tersebut.

## 4. Produk dalam pada ruang fungsi (LA11.04)

### Dari penjumlahan diskret menuju akumulasi kontinu

Pada $\mathbb R^m$, produk titik menjumlahkan hasil perkalian komponen:

```math
\langle u,v\rangle=\sum_{j=1}^m u_jv_j.
```

Fungsi real $f$ dan $g$ pada interval $[a,b]$ memiliki banyak nilai yang dapat dibandingkan. Untuk fungsi kontinu dan $a\lt b$, definisikan

```math
\langle f,g\rangle=\int_a^b f(t)g(t)\,dt.
```

Kita memakai semua fungsi kontinu pada interval tertutup, atau suatu subruang seperti $\mathcal P_n$, ruang polinomial real berderajat paling tinggi $n$ beserta fungsi nol. Pada polinomial, menulis interval terbuka seperti $(-1,1)$ tidak mengubah integral kontinu yang dievaluasi di kedua batas.

Istilah **produk dalam** (inner product) menunjuk pada operasi yang memasangkan dua vektor menjadi skalar dan memenuhi aksioma khusus. Etymologi tidak menggantikan definisi; yang menentukan kegunaannya adalah sifat matematis berikut.

1. Bilinearitas real: integral linear, sehingga untuk skalar $\alpha,\beta$,

```math
\langle\alpha f+\beta h,g\rangle
=\alpha\langle f,g\rangle+\beta\langle h,g\rangle.
```

2. Simetri: $f(t)g(t)=g(t)f(t)$, sehingga $\langle f,g\rangle=\langle g,f\rangle$.

3. Definit positif: $\langle f,f\rangle=\int_a^bf(t)^2dt\ge0$. Lebih penting, kesamaan berarti $f$ identik nol.

Untuk langkah ketiga, jika $f$ bukan fungsi nol, ada titik $t_0$ dengan $f(t_0)\ne0$. Kekontinuan menjamin $|f(t)|\ge |f(t_0)|/2$ pada sebagian interval dengan panjang positif (termasuk jika $t_0$ merupakan ujung). Karena kuadratnya positif pada interval tersebut, integralnya positif.

Hipotesis kontinu tidak kosmetik. Untuk fungsi dengan nilai berbeda hanya di satu titik, integral Riemann kuadrat bisa nol walaupun fungsi itu tidak identik nol. Dalam teori lanjutan, fungsi seperti itu dikelompokkan berdasarkan kesamaan hampir di mana-mana, tetapi kita belum memerlukan konstruksi itu. Pada ruang fungsi kompleks, perlu konjugasi pada salah satu argumen untuk memperoleh produk dalam Hermitian; kita membatasi pembahasan real.

### Norma, jarak, dan ortogonalitas

Dari produk dalam tadi diperoleh norma

```math
\|f\|=\sqrt{\int_a^b f(t)^2\,dt}
```

serta jarak $\|f-g\|$. Ketaksamaan Cauchy–Schwarz, segitiga dan Pythagoras berlaku dengan pembuktian aljabar di LA08: aksioma produk dalam yang mereka gunakan telah diverifikasi.

Untuk interval $[-2,2]$, hitung norma fungsi $f(t)=t+1$.

```math
\|f\|^2=\int_{-2}^2(t+1)^2dt
=\frac{16}{3}+4=\frac{28}{3}.
```

Suku $2t$ berintegral nol karena ganjil. Jadi normanya $\sqrt{28/3}$.

Dua fungsi ortogonal jika produk dalamnya nol. Mereka tidak harus bernilai nol di titik yang sama. Pada interval $[-a,a]$ dengan $a\gt 0$, fungsi genap dan fungsi ganjil kontinu ortogonal karena produknya ganjil dan integral simetrisnya nol. Pada interval yang tidak simetris, kesimpulan tersebut bisa gagal.

**Contoh.** Pada $[-1,1]$, $\langle x,x^2+3\rangle=0$, tetapi pada $[0,1]$,

```math
\langle x,x^2+3\rangle
=\frac14+\frac32=\frac74.
```

Perubahan interval mengubah geometrinya.

### Proyeksi dan pendekatan

Jika $g\ne0$, proyeksi $f$ ke garis $\operatorname{span}\{g\}$ adalah

```math
\Pi_gf=\frac{\langle f,g\rangle}{\langle g,g\rangle}g.
```

Pembilang mengukur kemiripan bertanda, penyebut memperbaiki skala $g$. Residu $f-\Pi_gf$ ortogonal terhadap $g$.

Sebagai contoh baru, cari konstanta terbaik untuk mendekati $f(x)=x^2+2x$ di $[0,1]$. Karena $g(x)=1$ mempunyai norma kuadrat satu,

```math
\Pi_1f=\int_0^1(x^2+2x)dx=\frac43.
```

Untuk setiap konstanta $c$, Pythagoras memberikan

```math
\|f-c\|^2=\|f-4/3\|^2+(c-4/3)^2\|1\|^2.
```

Minimum unik tercapai di $c=4/3$. Hasil ini mengoptimalkan integral kuadrat kesalahan, bukan memaksa semua titik dekat dengan toleransi maksimum. Dua ukuran kesalahan itu berbeda.

Jika $(q_0,\ldots,q_k)$ sebuah basis ortogonal dari subruang berhingga $W$, maka

```math
\Pi_Wf=\sum_{j=0}^k
\frac{\langle f,q_j\rangle}{\|q_j\|^2}q_j.
```

Pembuktian: residu ortogonal terhadap setiap $q_j$, karena semua suku silang nol. Jadi residu ortogonal terhadap seluruh $W$. Untuk $w\in W$, pecah $f-w=(f-\Pi_Wf)+(\Pi_Wf-w)$. Pythagoras menjamin minimum unik.

Kita tidak sedang membuktikan keberadaan proyeksi untuk setiap subruang takberhingga, hanya untuk subruang yang memiliki basis berhingga.

### Bobot

Jika $w:[a,b]\to\mathbb R$ kontinu dan positif di seluruh interval, kita juga bisa mendefinisikan

```math
\langle f,g\rangle_w=\int_a^b w(x)f(x)g(x)\,dx.
```

Bobot memberi penting lebih besar pada bagian interval tertentu. Definit positif terbukti dengan argumen kontinuitas yang sama. Bobot negatif dapat membuat integral kuadrat berbobot negatif; bobot identik nol jelas tidak menentukan norma. Bobot taknegatif yang lenyap pada suatu subinterval dapat gagal memberi definit positif pada seluruh ruang fungsi kontinu.

## 5. Polinomial Legendre melalui Gram–Schmidt (LA11.05)

### Mengapa mengganti basis monomial?

Basis $(1,x,x^2,\ldots,x^n)$ alami untuk menuliskan koefisien, tetapi tidak ortogonal terhadap produk dalam integral di $[-1,1]$. Misalnya

```math
\langle1,x^2\rangle=\frac23\ne0.
```

Gram–Schmidt mengubah basis menjadi keluarga ortogonal tanpa mengubah subruang yang dibentang pada setiap tahap. Pada tahap ke-$k$, kita mulai dari $x^k$ lalu kurangkan komponen dalam $\mathcal P_{k-1}$. Residu tetap mempunyai derajat $k$, karena suku yang dikurangkan berderajat kurang dari $k$.

Keluarga yang berasal dari prosedur ini, dengan normalisasi nilai ujung $P_k(1)=1$, disebut **polinomial Legendre**, dinamai dari matematikawan Adrien-Marie Legendre. Normalisasi nilai ujung tidak sama dengan norma satu. Jika hendak membuat basis ortonormal, bagi lagi dengan $\|P_k\|$ masing-masing.

### Empat tahap pertama

Untuk $k=0$, ambil $P_0(x)=1$.

Untuk $k=1$, $x$ ortogonal terhadap $1$ karena ganjil. Maka $P_1(x)=x$.

Untuk $k=2$, kurangkan proyeksi pada $1$ dan $x$. Perhitungannya:

```math
\frac{\langle x^2,1\rangle}{\langle1,1\rangle}=\frac13,
\qquad
\frac{\langle x^2,x\rangle}{\langle x,x\rangle}=0.
```

Residu $r_2=x^2-1/3$. Karena $r_2(1)=2/3$, skala menjadi

```math
P_2(x)=\frac32\left(x^2-\frac13\right)
=\frac{3x^2-1}{2}.
```

Untuk $k=3$, fungsi $x^3$ ganjil, sehingga hanya perlu mengurangkan proyeksi pada $P_1=x$ dari keluarga sebelumnya. Hitung

```math
\frac{\langle x^3,x\rangle}{\langle x,x\rangle}
=\frac{2/5}{2/3}=\frac35.
```

Residu $r_3=x^3-3x/5$ bernilai $2/5$ pada satu. Maka

```math
P_3(x)=\frac{5x^3-3x}{2}.
```

### Tahap keempat yang lebih panjang

Untuk $x^4$, bagian ganjil $P_1,P_3$ otomatis ortogonal. Hitung proyeksi pada $P_0$:

```math
\frac{\langle x^4,1\rangle}{\|1\|^2}=\frac15.
```

Untuk $P_2$, gunakan $\|P_2\|^2=2/5$, yang diperoleh dengan menguadratkan polinomial dan mengintegralkan. Pembilang

```math
\langle x^4,P_2\rangle
=\frac12\int_{-1}^1(3x^6-x^4)dx
=\frac{8}{35}.
```

Maka koefisiennya $(8/35)/(2/5)=4/7$. Residu

```math
r_4=x^4-\frac15-\frac47P_2
=x^4-\frac67x^2+\frac3{35}.
```

Pada satu, $r_4(1)=8/35$. Dengan normalisasi,

```math
P_4(x)=\frac{35x^4-30x^2+3}{8}.
```

Perhatikan bahwa koefisien monomial dan koefisien basis Legendre tidak sama. Ekspansi $x^4$ tadi justru dapat dibaca kembali sebagai

```math
x^4=\frac15P_0+\frac47P_2+\frac8{35}P_4.
```

### Apa yang menjamin normalisasi selalu dapat dilakukan?

Pada polinomial hasil Gram–Schmidt dengan koefisien terdepan satu, belum cukup hanya mengatakan $r_n(1)$ pasti tidak nol tanpa bukti. Kita akan membangun polinomial Rodrigues yang ortogonal terhadap $\mathcal P_{n-1}$, berderajat $n$ dan bernilai satu di ujung.

Ruang $\mathcal P_n\cap(\mathcal P_{n-1})^\perp$ berdimensi satu berdasarkan proyeksi ortogonal dan dimensi. Maka residu Gram–Schmidt sebanding dengan polinomial Rodrigues, dan nilai akhirnya tidak nol. Inilah alasan normalisasi $P_n(1)=1$ sah bagi semua $n$.

## 6. Rumus Rodrigues dan pembuktian ortogonalitas (LA11.06)

Rumus ini dinamai dari Olinde Rodrigues. Alih-alih menghitung semua proyeksi terdahulu, kita memperoleh polinomial ke-$n$ melalui turunan berulang:

```math
P_n(x)=\frac{1}{2^n n!}
\frac{d^n}{dx^n}(x^2-1)^n,\qquad n=0,1,2,\ldots.
```

Ketika $n=0$, rumus memberi $P_0=1$.

**Langkah 1 — derajat.** Polinomial $(x^2-1)^n$ mempunyai derajat $2n$ dan koefisien terdepan satu. Setelah turunan ke-$n$, koefisien terdepan menjadi $(2n)!/n!$. Jadi $P_n$ berderajat $n$ dengan koefisien terdepan

```math
a_n=\frac{(2n)!}{2^n(n!)^2}\ne0.
```

**Langkah 2 — nilai ujung.** Faktorkan $(x^2-1)^n=(x-1)^n(x+1)^n$. Pada turunan ke-$n$ di $x=1$, semua suku aturan Leibniz lenyap kecuali suku yang memberikan seluruh $n$ turunan kepada $(x-1)^n$.

Suku yang bertahan ialah $n!2^n$. Pembagian dengan $2^nn!$ memberi

```math
P_n(1)=1.
```

Karena bentuk awal genap, turunan ke-$n$ memiliki paritas $(-1)^n$, sehingga $P_n(-1)=(-1)^n$. Dalam sumber R5a petunjuk latihan 8 hlm.191 tertulis $P_n(0)=1$; ini salah, terlihat dari $P_1(0)=0$. Normalisasi yang benar ialah pada $1$, konsisten dengan hlm.187 dan rumus Rodrigues.

**Langkah 3 — identitas integral khusus.** Dari aturan produk $(uv)'=u'v+uv'$ dan FTC, untuk polinomial $u,v$,

```math
\int_{-1}^1 uv'\,dx
=[uv]_{-1}^1-\int_{-1}^1u'v\,dx.
```

Kita telah memperoleh identitas dari Calculus I. Di sini pemakaiannya khusus untuk polinomial; pembahasan teknik integrasi parsial umum tetap pada Calculus II.

Ambil $q\in\mathcal P_{n-1}$. Dengan $F(x)=(x^2-1)^n$,

```math
\langle q,P_n\rangle
=\frac1{2^nn!}\int_{-1}^1q(x)F^{(n)}(x)\,dx.
```

Setiap turunan $F^{(j)}$ dengan $0\le j\lt n$ lenyap di $x=\pm1$, karena masih memiliki faktor dari akar berkelipatan $n$. Pada pemindahan turunan pertama, suku batas $qF^{(n-1)}$ nol. Ulangi pemindahan hingga seluruh $n$ turunan berpindah ke $q$. Semua suku batas nol:

```math
\langle q,P_n\rangle
=\frac{(-1)^n}{2^nn!}\int_{-1}^1q^{(n)}F\,dx=0.
```

Sebab $q$ berderajat kurang dari $n$, turunan ke-$n$ identik nol. Jadi Rodrigues menghasilkan polinomial ortogonal terhadap seluruh $\mathcal P_{n-1}$.

**Langkah 4 — identifikasi.** Polinomial Rodrigues tidak nol dan ortogonal terhadap $\mathcal P_{n-1}$. Oleh keunikan arah komplemen berdimensi satu, ia merupakan kelipatan dari polinomial Gram–Schmidt ke-$n$. Normalisasi pada satu menyamakan keduanya. Ini membuktikan rumus, bukan sekadar memeriksa beberapa kasus pertama.

### Norma kuadrat Legendre

Kita juga dapat memperoleh panjang setiap polinomial. Karena $P_n-a_nx^n$ berada dalam $\mathcal P_{n-1}$,

```math
\|P_n\|^2=a_n\langle P_n,x^n\rangle.
```

Pemindahan $n$ turunan seperti di atas memberikan

```math
\langle P_n,x^n\rangle=\frac1{2^n}\int_{-1}^1(1-x^2)^n\,dx.
```

Definisikan $I_n$ sebagai integral terakhir tanpa faktor $2^{-n}$. Turunan $x(1-x^2)^n$ berintegral nol untuk $n\ge1$, karena nilai ujung nol:

```math
0=I_n-2n\int_{-1}^1x^2(1-x^2)^{n-1}\,dx
=(2n+1)I_n-2nI_{n-1}.
```

Dari $I_0=2$ dan recurrence ini,

```math
I_n=\frac{2^{2n+1}(n!)^2}{(2n+1)!}.
```

Kalikan dengan $a_n/2^n$ dan sederhanakan untuk memperoleh

```math
\|P_n\|^2=\frac2{2n+1}.
```

Basis ortonormal yang bersesuaian ialah $L_n=\sqrt{(2n+1)/2}\,P_n$. Formula norma ini pengayaan dari teori sumber, dengan pembuktian lengkap agar normalisasi tidak hanya dihafal.

## 7. Matriks Gram dan koefisien pendekatan (LA11.07)

### Jika basis tidak ortogonal

Misalkan hendak mendekati $f$ dengan polinomial $p=c_0+c_1x+\cdots+c_kx^k$ pada $[0,1]$. Syarat residual ortogonal terhadap setiap monomial ialah

```math
\langle f-p,x^i\rangle=0,\qquad i=0,\ldots,k.
```

Maka koefisien memenuhi sistem $Gc=b$ dengan

```math
G_{ij}=\langle x^i,x^j\rangle
=\frac1{i+j+1},\quad b_i=\langle f,x^i\rangle,
\qquad 0\le i,j\le k.
```

Matriks $G$ adalah Hilbert dengan indeks mulai nol. Ini bukan matriks transformasi pemetaan $f\mapsto p$ untuk seluruh ruang fungsi; ia matriks Gram basis domain koefisien.

Bukti definit positif: untuk $c\ne0$,

```math
c^TGc=\left\|\sum_{j=0}^kc_jx^j\right\|^2\gt 0,
```

oleh independensi monomial dan sifat produk dalam. Jadi sistem normal selalu mempunyai solusi unik untuk basis itu.

**Contoh baru.** Dekati $f(x)=x^2+x^3$ dengan $a+bx$ pada $[0,1]$. Hitung

```math
\begin{pmatrix}1&1/2\\1/2&1/3\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}
=\begin{pmatrix}7/12\\9/20\end{pmatrix}.
```

Persamaan pertama memberi $a=7/12-b/2$. Substitusi ke persamaan kedua:

```math
\frac{7}{24}+\frac{b}{12}=\frac9{20},
\qquad b=\frac{19}{10}.
```

Maka $a=7/12-19/20=-11/30$. Periksa residual ortogonal pada $1,x$. Dari persamaan normal, pendekatan tersebut unik dalam ukuran integral kuadrat.

### Jika basis sudah ortogonal

Pada $[-1,1]$, basis Legendre membuat matriks Gram diagonal:

```math
G_{ij}=\begin{cases}
0,&i\ne j,\\
2/(2i+1),&i=j.
\end{cases}
```

Koefisien pendekatan oleh $\mathcal P_k$ menjadi

```math
c_j=\frac{2j+1}{2}\int_{-1}^1 f(x)P_j(x)\,dx.
```

Kita dapat menentukan tiap koefisien secara independen. Perubahan basis tidak mengubah polinomial peminimum, hanya membuat cara menentukan koefisien lebih sederhana.

Untuk $f(x)=x^4+x^3$, cari proyeksi pada $\mathcal P_2$. Dari hasil ekspansi,

```math
x^4+x^3=
\frac15P_0+\frac35P_1+\frac47P_2
+\frac25P_3+\frac8{35}P_4.
```

Buang komponen ortogonal $P_3,P_4$. Maka

```math
\Pi_{\mathcal P_2}f=\frac15+\frac35x+\frac47P_2(x)
=\frac67x^2+\frac35x-\frac3{35}.
```

Kuadrat norma residual diperoleh dari ortogonalitas:

```math
\|f-\Pi_{\mathcal P_2}f\|^2
=\frac4{25}\frac27+\frac{64}{1225}\frac29
=\frac8{175}+\frac{128}{11025}.
```

Pengembangan berhingga ini eksak. Apabila $f$ bukan polinomial, tiap proyeksi $\mathcal P_k$ tetap sah jika integralnya terdefinisi dengan baik, tetapi pernyataan tentang konvergensi seri takhingga memerlukan teori tambahan. Tidak kita asumsikan di sini.

### Kesalahan dan diagnosis

- **Menggunakan $\mathcal P_n$ sebagai polinomial berderajat tepat $n$.** Ruang ini mencakup derajat lebih rendah dan nol. Gram–Schmidt berjalan lewat rantai subruang.
- **Menganggap ortogonalitas dua fungsi tidak pernah berubah.** Produk dalam tergantung interval dan bobot.
- **Menganggap $P_n(1)=1$ berarti $\|P_n\|=1$.** Normalisasi nilai ujung dan norma berbeda.
- **Mengambil koefisien sebagai integral saja.** Pada basis ortogonal tidak satuan, selalu bagi dengan norma kuadrat.
- **Melewatkan suku batas Rodrigues.** Faktor kelipatan pada kedua ujung menjamin suku batas nol; tanpa itu pemindahan turunan bisa keliru.
- **Menganggap proyeksi integral selalu cocok di semua titik.** Minimum mean-square bukan minimum maksimum dan bukan interpolasi.

## Latihan bertingkat

### A — Produk dalam, norma, dan proyeksi dasar

**A1.** Hitung $\|x^2+1\|^2$ pada $[-1,1]$.

**A2.** Hitung $\langle 1+x,1-x\rangle$ pada $[-1,1]$.

**A3.** Periksa apakah $x^3$ dan $x^2+x^4$ ortogonal pada $[-2,2]$.

**A4.** Hitung $\langle x^2,x^3\rangle$ pada $[0,2]$.

**A5.** Tentukan norma fungsi konstan $-3$ di $[1,5]$.

**A6.** Cari proyeksi $x^3$ pada $1$ di $[0,2]$.

**A7.** Cari proyeksi $x^3$ pada $x$ di $[-2,2]$.

**A8.** Cari proyeksi $x^2$ pada $x$ di $[0,1]$.

**A9.** Apakah $\langle f,g\rangle=\int_0^1-fg$ merupakan produk dalam? Buktikan.

**A10.** Jelaskan mengapa $\langle f,g\rangle=\int_0^1 xfg$ merupakan produk dalam pada fungsi kontinu, meskipun bobot lenyap di titik nol.

### B — Gram–Schmidt dan Legendre

**B1.** Terapkan satu langkah Gram–Schmidt pada $(1,x^2)$ di $[-1,1]$.

**B2.** Terapkan Gram–Schmidt pada $(1,x+3)$ di $[-1,1]$ dan normalisasi secara ortonormal.

**B3.** Terapkan Gram–Schmidt pada $(1,2x-1,x^2+x)$ di $[-1,1]$. Berikan keluarga ortogonal tanpa perlu norma satu.

**B4.** Hitung $\|P_0\|^2$, $\|P_1\|^2$, $\|P_2\|^2$ dengan integral.

**B5.** Periksa secara langsung $\langle P_2,1\rangle=\langle P_2,x\rangle=0$.

**B6.** Hitung $\langle P_3,x^3\rangle$.

**B7.** Nyatakan $x^2+4x$ sebagai kombinasi Legendre.

**B8.** Nyatakan $x^3-2x$ sebagai kombinasi Legendre.

**B9.** Tentukan $\Pi_{\mathcal P_1}(x^3+x^2)$ pada $[-1,1]$.

**B10.** Tentukan $\Pi_{\mathcal P_2}(2x^4-x)$ pada $[-1,1]$.

### C — Rodrigues, paritas dan norma

**C1.** Hitung $P_0,P_1$ langsung dari Rodrigues.

**C2.** Hitung $P_2$ langsung dari Rodrigues.

**C3.** Hitung $P_5$ dari Rodrigues.

**C4.** Hitung $P_5(1)$ dan $P_5(-1)$.

**C5.** Tentukan koefisien terdepan $P_5$.

**C6.** Jelaskan mengapa $P_n(0)=0$ untuk $n$ ganjil.

**C7.** Tentukan $\|P_5\|^2$ dan normanya.

**C8.** Hitung $I_2=\int_{-1}^1(1-x^2)^2dx$ melalui recurrence dan integral langsung.

**C9.** Hitung $\langle P_4,x^4\rangle$ melalui koefisien terdepan dan norma.

**C10.** Buktikan bahwa dua polinomial berderajat tepat $n$, keduanya ortogonal terhadap $\mathcal P_{n-1}$ dan bernilai satu di $1$, harus identik.

### D — Pendekatan dan Gram

**D1.** Tulis matriks Gram basis $(1,x)$ pada $[-1,1]$.

**D2.** Tulis matriks Gram basis $(1,x^2)$ pada $[0,1]$.

**D3.** Buktikan matriks Gram pada D2 invertibel dan hitung determinannya.

**D4.** Cari konstanta terbaik untuk mendekati $x^4$ di $[-1,1]$.

**D5.** Cari pendekatan terbaik $a+bx$ bagi $x^2$ di $[0,1]$ melalui Gram.

**D6.** Cari pendekatan terbaik $a+bx$ bagi $x^3$ di $[0,1]$.

**D7.** Cari proyeksi $x^4$ pada $\operatorname{span}\{1,x^2\}$ di $[-1,1]$.

**D8.** Cari kuadrat norma residu dari D4.

**D9.** Cari kuadrat norma residu dari B9.

**D10.** Jelaskan mengapa ekspansi Legendre dari $x^m$ berhenti pada $P_m$.

### E — Bukti dan kontraexample

**E1.** Buktikan bahwa proyeksi pada suatu subruang berhingga linear.

**E2.** Buktikan bahwa $\Pi_W^2=\Pi_W$.

**E3.** Buktikan bahwa basis ortogonal nonnol bebas linear dalam ruang fungsi.

**E4.** Berikan dua fungsi nonnol ortogonal pada $[-1,1]$, tetapi tidak ortogonal pada $[0,1]$, selain contoh dalam penjelasan.

**E5.** Jika $f\in C[0,1]$ dan $\int_0^1 f^2=0$, buktikan $f=0$.

**E6.** Berikan contoh fungsi tidak kontinu dengan integral kuadrat nol tetapi bukan fungsi nol.

**E7.** Jika $q\in\mathcal P_2$, jelaskan mengapa $\langle q,P_4\rangle=0$ tanpa menghitung integral.

**E8.** Mengapa $\langle P_n,P_m\rangle=0$ untuk $n\ne m$ mengikuti ortogonalitas terhadap semua polinomial berderajat kurang dari indeks itu?

**E9.** Buktikan matriks Gram dari keluarga bebas linear pada ruang produk dalam definit positif.

**E10.** Jika $\Pi_Wf$ merupakan proyeksi ortogonal, buktikan $\|f\|^2=\|\Pi_Wf\|^2+\|f-\Pi_Wf\|^2$.

## Pembahasan latihan

### A

**A1.** Ekspansi memberi $x^4+2x^2+1$. Maka $\|x^2+1\|^2=2/5+4/3+2=56/15$.

**A2.** Produk $1-x^2$, sehingga integral $2-2/3=4/3$.

**A3.** Yang pertama ganjil dan yang kedua genap; produk ganjil. Integral pada interval simetris nol. Jadi ortogonal.

**A4.** Integral $x^5$ dari nol hingga dua adalah $2^6/6=32/3$.

**A5.** Norma kuadrat $9(5-1)=36$, sehingga normanya $6$.

**A6.** Koefisien konstanta $[\int_0^2x^3dx]/2=4/2=2$. Proyeksi ialah fungsi konstan dua.

**A7.** Koefisien $\int_{-2}^2x^4dx/\int_{-2}^2x^2dx=(64/5)/(16/3)=12/5$. Hasil $(12/5)x$.

**A8.** Koefisien $\langle x^2,x\rangle/\|x\|^2=(1/4)/(1/3)=3/4$. Hasil $(3/4)x$.

**A9.** Tidak: untuk $f=1$, $\langle f,f\rangle=-1$. Definit positif gagal.

**A10.** Fungsi kontinu nonnol pasti nonnol pada sebagian interval sepanjang positif di dalam $(0,1]$. Karena bobot $x\gt 0$ di sana, integral $xf^2$ positif. Bilinearitas dan simetri jelas dari integral.

### B

**B1.** Ambil $r_0=1$. Residu kedua $x^2-1/3$, karena koefisien proyeksi pada $1$ adalah $1/3$.

**B2.** Setelah mengurangkan proyeksi tiga pada $1$, residu $x$. Norma masing-masing $\sqrt2$ dan $\sqrt{2/3}$; basis ortonormal $(1/\sqrt2,\sqrt{3/2}x)$.

**B3.** Residu kedua $(2x-1)-(-1)=2x$. Pada $x^2+x$, proyeksi pada $1$ adalah $1/3$ dan pada $2x$ adalah $x$. Residu ketiga $x^2-1/3$. Keluarga $(1,2x,x^2-1/3)$ ortogonal dan nonnol.

**B4.** $\|P_0\|^2=2$ dan $\|P_1\|^2=2/3$. Untuk $P_2$, integral kuadrat adalah $(9(2/5)-6(2/3)+2)/4=2/5$.

**B5.** Integral $P_2$ ialah $(3(2/3)-2)/2=0$. Produk $xP_2$ ganjil, sehingga integral nol.

**B6.** $\langle P_3,x^3\rangle=(5(2/7)-3(2/5))/2=4/35$.

**B7.** $x^2=(2/3)P_2+(1/3)P_0$. Maka $(1/3)P_0+4P_1+(2/3)P_2$.

**B8.** Dari $x^3=(2/5)P_3+(3/5)P_1$ diperoleh $(2/5)P_3-(7/5)P_1$.

**B9.** Ambil komponen derajat paling tinggi satu dari ekspansi $x^3+x^2$. Hasil $(1/3)+(3/5)x$.

**B10.** Ekspansi $2x^4-x=(2/5)P_0-P_1+(8/7)P_2+(16/35)P_4$. Proyeksi membuang $P_4$ dan menghasilkan $2/5-x+(8/7)P_2$.

### C

**C1.** Untuk $n=0$, Rodrigues memberi satu. Untuk $n=1$, $\frac12(x^2-1)'=x$.

**C2.** $(x^2-1)^2=x^4-2x^2+1$. Turunan kedua $12x^2-4$, dibagi $2^2\cdot2!=8$, menghasilkan $(3x^2-1)/2$.

**C3.** Ekspansi yang bertahan setelah turunan kelima adalah $x^{10}-5x^8+10x^6$. Turunan kelima memberi $30240x^5-33600x^3+7200x$. Pembagi $2^5\cdot5!=3840$. Maka $P_5=(63x^5-70x^3+15x)/8$.

**C4.** Di $1$, $(63-70+15)/8=1$. Karena ganjil, nilai di $-1$ ialah $-1$.

**C5.** Dari C3, $63/8$. Rumus umum $(10)!/(2^5(5!)^2)$ memberi sama.

**C6.** Rodrigues memberi paritas ganjil bagi indeks ganjil. Maka $P_n(0)=-P_n(0)$; hanya mungkin nol.

**C7.** $\|P_5\|^2=2/11$, norma $\sqrt{2/11}$.

**C8.** $I_1=(2/3)I_0=4/3$, $I_2=(4/5)I_1=16/15$. Secara langsung, $2-2(2/3)+2/5=16/15$.

**C9.** $P_4$ memiliki koefisien terdepan $35/8$. Ortogonalitas memberi $\|P_4\|^2=(35/8)\langle P_4,x^4\rangle$. Jadi $\langle P_4,x^4\rangle=(8/35)(2/9)=16/315$.

**C10.** Keduanya berada dalam komplemen satu dimensi $\mathcal P_n\cap(\mathcal P_{n-1})^\perp$. Jadi saling kelipatan. Nilai satu pada titik yang sama memaksa kelipatan itu satu.

### D

**D1.** Matriks diagonal $\operatorname{diag}(2,2/3)$ karena $1,x$ ortogonal.

**D2.** $G=\begin{pmatrix}1&1/3\\1/3&1/5\end{pmatrix}$.

**D3.** Determinan $1/5-1/9=4/45\gt 0$. Selain itu, dua basis bebas linear menjamin Gram definit positif.

**D4.** Konstanta $\int_{-1}^1x^4dx/\|1\|^2=(2/5)/2=1/5$.

**D5.** Persamaan normal $a+b/2=1/3$, $a/2+b/3=1/4$. Substitusi memberi $b=1$, $a=-1/6$.

**D6.** Persamaan normal $a+b/2=1/4$, $a/2+b/3=1/5$. Substitusi memberi $b=9/10$, $a=-1/5$.

**D7.** Ruang itu sama dengan $\operatorname{span}\{P_0,P_2\}$. Proyeksi $1/5+(4/7)P_2=(6/7)x^2-3/35$.

**D8.** $\|x^4-1/5\|^2=\|x^4\|^2-\|1/5\|^2=2/9-2/25=32/225$.

**D9.** Residu $(2/5)P_3+(2/3)P_2$. Kuadrat norma $(4/25)(2/7)+(4/9)(2/5)=8/175+8/45=352/1575$.

**D10.** Polinomial $x^m$ berada pada $\mathcal P_m$, dan $(P_0,\ldots,P_m)$ basis ruang itu karena independensi serta derajat. Semua koefisien lebih tinggi nol oleh ortogonalitas.

### E

**E1.** Gunakan basis ortogonal nonnol $q_i$ dari $W$. Rumus $\Pi_Wf=\sum_i\langle f,q_i\rangle q_i/\|q_i\|^2$ linear oleh bilinearitas.

**E2.** Karena $\Pi_Wf$ sudah dalam $W$, proyeksinya pada $W$ adalah dirinya, sehingga $\Pi_W(\Pi_Wf)=\Pi_Wf$.

**E3.** Jika $\sum_i c_iq_i=0$, ambil produk dalam dengan $q_j$. Suku lain nol, menyisakan $c_j\|q_j\|^2=0$. Karena $q_j\ne0$, $c_j=0$ untuk setiap $j$.

**E4.** Pilih $f=x$ dan $g=1$. Pada interval simetris integral $x$ nol. Pada $[0,1]$, integral $x$ ialah $1/2$.

**E5.** Jika ada titik dengan $f(x_0)\ne0$, kekontinuan memberi interval dengan $f^2$ dibatasi positif dari bawah; integral positif, bertentangan dengan hipotesis. Jadi fungsi identik nol.

**E6.** Ambil $f(1/2)=1$ dan nol pada titik lain dalam $[0,1]$. Fungsi Riemann-integrabel dengan integral kuadrat nol, tetapi tidak identik nol.

**E7.** $q$ berderajat paling tinggi dua, sehingga berada dalam $\mathcal P_3$. Rodrigues menunjukkan $P_4$ ortogonal terhadap $\mathcal P_3$.

**E8.** Jika $n\gt m$, maka $P_m\in\mathcal P_{n-1}$ dan ortogonal terhadap $P_n$. Jika $m\gt n$, tukar peran menggunakan simetri.

**E9.** Jika $G_{ij}=\langle v_i,v_j\rangle$, maka $c^TGc=\|\sum_i c_iv_i\|^2$. Untuk $c\ne0$, independensi menyatakan vektor dalam norma bukan nol. Maka kuadrat norma positif.

**E10.** Pecah $f=\Pi_Wf+(f-\Pi_Wf)$. Komponen pertama di $W$ dan kedua di $W^\perp$. Pythagoras memberi identitas.

## Evaluasi mandiri

**M1.** Hitung $\|2x^2-x\|^2$ pada $[-1,1]$.

**M2.** Tentukan proyeksi $x^4$ pada garis $\operatorname{span}\{x^2\}$ pada $[-1,1]$.

**M3.** Gram–Schmidt pada $(1,x-2,x^2+2x)$ di $[-1,1]$: temukan keluarga ortogonal.

**M4.** Tentukan $P_2,P_3$ dan nilai pada satu. Jelaskan perbedaan normalisasi itu dengan ortonormal.

**M5.** Buktikan $P_4$ ortogonal terhadap $x^3$ dengan argumen Rodrigues (bukan sekadar paritas).

**M6.** Tentukan $\|P_6\|^2$ serta nilai $P_6(-1)$.

**M7.** Bentuk matriks Gram basis $(1,x,x^2)$ pada $[-1,1]$ dan buktikan definit positif.

**M8.** Hitung proyeksi $x^3+x$ ke $\mathcal P_1$ pada $[0,1]$ melalui sistem normal.

**M9.** Hitung kuadrat norma residu saat memproyeksikan $x^4$ ke $\mathcal P_2$ pada $[-1,1]$.

**M10.** Jelaskan mengapa rumus Rodrigues membuktikan nilai ujung $P_n(1)=1$ dan bukan $P_n(0)=1$.

## Pembahasan evaluasi

**M1.** Kuadrat $4x^4-4x^3+x^2$. Suku ganjil hilang; integral $8/5+2/3=34/15$.

**M2.** Koefisien $\langle x^4,x^2\rangle/\|x^2\|^2=(2/7)/(2/5)=5/7$. Proyeksi $(5/7)x^2$.

**M3.** Residu pertama $1$. Residu kedua $(x-2)-(-2)=x$. Pada ketiga, proyeksi pada $1$ ialah $1/3$ dan pada $x$ ialah $2x$. Maka keluarga $(1,x,x^2-1/3)$.

**M4.** $P_2=(3x^2-1)/2$, $P_3=(5x^3-3x)/2$. Keduanya bernilai satu di satu. Norma masing-masing $\sqrt{2/5}$ dan $\sqrt{2/7}$, jadi belum ortonormal.

**M5.** $P_4$ sebanding turunan keempat $(x^2-1)^4$. Pindahkan empat turunan ke $x^3$ menggunakan identitas produk–FTC. Semua suku batas lenyap karena $F,F',F'',F'''$ nol di kedua ujung. Turunan keempat $x^3$ nol, sehingga integral nol.

**M6.** Norma kuadrat $2/(2(6)+1)=2/13$. Paritas genap dan $P_6(1)=1$ memberikan $P_6(-1)=1$.

**M7.** Gram adalah

```math
G=\begin{pmatrix}2&0&2/3\\0&2/3&0\\2/3&0&2/5\end{pmatrix}.
```

Untuk koefisien nonnol $c$, bentuk kuadratiknya $\int_{-1}^1(c_0+c_1x+c_2x^2)^2dx\gt 0$, karena polinomial bukan nol dan kontinu. Matriks definit positif.

**M8.** Untuk $x^3$, solusi D6 ialah $-1/5+(9/10)x$. Karena proyeksi linear dan $x\in\mathcal P_1$, hasil $-1/5+(19/10)x$. Verifikasi persamaan normal: $a+b/2=3/4$, $a/2+b/3=8/15$.

**M9.** Residu $(8/35)P_4$. Norma kuadrat $(64/1225)(2/9)=128/11025$.

**M10.** Faktorkan $(x-1)^n(x+1)^n$. Di $x=1$, hanya terma turunan yang memberikan semua $n$ turunan ke faktor pertama bertahan, bernilai $n!2^n$. Pembagi Rodrigues tepat $n!2^n$. Ini memberi nilai satu. Tidak ada alasan serupa pada nol; bahkan $P_1(0)=0$.

## Gerbang penguasaan dan kredit

Anda siap ke evaluasi integratif jika dapat melakukan Gram–Schmidt pada tiga polinomial, mencari proyeksi dengan Gram atau basis ortogonal, dan menjelaskan mengapa setiap suku batas pada bukti Rodrigues lenyap. Pada evaluasi M1–M10, target minimal 8 benar dengan alasan, bukan hanya hasil angka.

Sumber utama R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, versi pengguna 15 Agustus 2023, §5.7 hlm.184–191 (khususnya hlm.186–187 dan latihan hlm.190–191). R5a §5.6 hlm.173–184 memasok bukti matriks Hilbert definit positif (hlm.184). Source lengkap aktual telah dibaca; keluarga latihan norma, Gram–Schmidt, proyeksi dan Rodrigues seluruhnya tercakup dengan soal berbeda. R5c koreksi resmi penulis dan konsistensi internal §5.7 menetapkan normalisasi Legendre pada $1$. Bukti norma kuadrat umum, bobot, proyeksi terbaik dan batas fungsi tak kontinu ialah pengayaan yang diturunkan secara eksplisit. Materi ruang abstrak dan transformasi polinomial/matriks berada pada bagian A, sedangkan integrasi parsial umum dan deret takhingga masih milik Calculus II.
