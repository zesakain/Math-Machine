# Bab 7.1 C — Evaluasi aplikasi integral geometris

Satu gambar dapat menghasilkan beberapa integral yang berbeda: luas di bidang, volume dalam ruang, luas permukaan, kerja, dan momen. Pilihan irisan atau koordinat harus sesuai dengan besaran yang dicari.

## 1. Petunjuk

Empat kelompok, enam soal masing-masing. Gambarkan atau jelaskan region sebelum memilih integral. Pada volume putar, nyatakan sumbu, radius, tinggi, dan interval. Jika region melintasi sumbu putar, jangan menghitung radius yang sama dua kali. Catat satuan hasil bila tersedia.

## 2. Soal utama

### A — Luas dan koordinat polar

**A1.** Hitung luas antara $y=x$ dan $y=x^2$ pada $0\le x\le1$.

**A2.** Hitung luas di antara $y=x^2-1$ dan $y=0$ pada $[-2,2]$. Pecah interval pada titik potong.

**A3.** Hitung luas daerah dibatasi $x=y^2$ dan $x=4$ dari $y=-2$ hingga $y=2$, menggunakan $dy$.

**A4.** Hitung luas cardioid $r=2(1+\cos\theta)$ sepanjang satu putaran $0\le\theta\le2\pi$.

**A5.** Hitung luas kelopak tunggal kurva polar $r=\sin2\theta$ dengan $0\le\theta\le\pi/2$.

**A6.** Jelaskan mengapa formula polar $A=\frac12\int r(\theta)^2d\theta$ membutuhkan interval yang tidak menduplikasi region atau interpretasi multiplicity.

### B — Volume irisan dan revolusi

**B1.** Sebuah solid mempunyai cross-section persegi pada posisi $x\in[0,3]$ dengan sisi $2x$. Hitung volume.

**B2.** Turunkan volume piramida dengan tinggi $h\gt 0$ dan luas alas $A_0$, memakai similarity penampang yang sejajar alas.

**B3.** Putar daerah $0\le y\le x^2$, $0\le x\le2$ terhadap sumbu $x$. Hitung dengan disk.

**B4.** Putar daerah antara $y=x$ dan $y=x^2$ pada $0\le x\le1$ terhadap sumbu $x$. Hitung dengan washer.

**B5.** Putar daerah $0\le x\le1$, $0\le y\le 1-x$ terhadap sumbu $y$. Hitung volume dengan shell, lalu disk memakai $dy$.

**B6.** Putar daerah persegi panjang $-1\le y\le2, 0\le x\le3$ terhadap sumbu $x$. Apakah washer dengan outer radius dua dan inner radius satu benar? Hitung volume.

### C — Geometri ruang dan luas permukaan

**C1.** Hitung volume ellipsoid $x^2/a^2+y^2/b^2+z^2/c^2\le1$ untuk $a,b,c\gt 0$ menggunakan irisan $x$.

**C2.** Sebuah torus terbentuk dari memutar disk radius $r$ berpusat di $(R,0)$ pada bidang $xy$ terhadap sumbu $y$, dengan $R\gt r\gt 0$. Gunakan shell atau centroid untuk memperoleh volume dengan pembuktian.

**C3.** Dua silinder unit radius pada sumbu $x$ dan $y$ berpotongan. Hitung volume bersama menggunakan irisan pada $z$.

**C4.** Putar garis $y=x$ pada $0\le x\le2$ terhadap sumbu $x$. Hitung luas permukaan lateral dengan formula frustum; jangan sertakan tutup.

**C5.** Putar $y=\sqrt{a^2-x^2}$ dari $x=u$ hingga $x=v$, dengan $-a\lt u\lt v\lt a$, terhadap sumbu $x$. Hitung luas zona bola, $a\gt 0$.

**C6.** Untuk $y=1/x$, $x\ge1$, hitung volume revolusi terhadap sumbu $x$ dan buktikan luas permukaan lateral takhingga.

### D — Kerja, centroid dan pilihan metode

**D1.** Gaya $F(x)=k x$, $k\gt 0$, bekerja dari $x=0$ ke $x=d\gt 0$ searah gerak. Hitung kerja, dan jelaskan satuan.

**D2.** Sebuah tangki silinder radius $r$ dan tinggi $H$ terisi air sampai tinggi $H$. Hitung kerja memompa seluruh air ke ketinggian puncak tangki. Gunakan massa jenis $\rho$ dan percepatan gravitasi $g$.

**D3.** Cari centroid lamina densitas seragam pada daerah $0\le x\le2$, $0\le y\le x$.

**D4.** Untuk batang pada $0\le x\le L$ dengan densitas linear $\lambda(x)=cx$ dan $c\gt 0,L\gt 0$, cari massa dan pusat massanya.

**D5.** Bandingkan luas permukaan putar dengan volume putar. Mengapa $\pi\int y^2dx$ tidak boleh digunakan untuk luas permukaan?

**D6.** Pada shell method, region berada di kedua sisi sumbu putar. Jelaskan dengan contoh bagaimana menggunakan $|x|$ sebagai radius tanpa memperhitungkan overlap dapat menghitung volume dua kali.

## 3. Tantangan opsional

**T1.** Buktikan secara matematis prinsip irisan volume untuk solid bersusunan baik melalui Riemann sums, dan jelaskan kapan tidak cukup mengetahui bahwa semua penampang mempunyai bentuk yang sama.

**T2.** Derivasikan area permukaan revolusi dari luas lateral frustum dengan parameter kurva regular, termasuk radius nonnegatif. Jelaskan batas formula pada overlap.

**T3.** Sebuah lubang silinder radius $a$ dibor melalui pusat bola radius $R$, $0\lt a\lt R$. Buktikan volume yang tersisa bergantung hanya pada tinggi cincin $h=2\sqrt{R^2-a^2}$, yaitu $\pi h^3/6$.

**T4.** Buktikan formula centroid dari integral pertama untuk lamina dengan density seragam dan gunakan untuk volume torus dengan pusat disk $R\gt r$; jelaskan mengapa sumbu tidak boleh memotong disk untuk formula sederhana tersebut.

## 4. Pembahasan A

**A1.** Pada $[0,1]$, $x\ge x^2$. Luas $\int_0^1(x-x^2)dx=1/2-1/3=1/6$.

**A2.** Akar $x=\pm1$. Fungsi $x^2-1$ positif pada sisi luar dan negatif di tengah. Karena genap,

```math
A=2\left(\int_0^1(1-x^2)dx+\int_1^2(x^2-1)dx\right)
=2(2/3+4/3)=4.
```

**A3.** Irisan horizontal dari kiri $x=y^2$ ke kanan $x=4$. Luas

```math
\int_{-2}^2(4-y^2)dy=16-\frac{16}{3}=\frac{32}{3}.
```

**A4.** Radius nonnegatif dan satu putaran menelusuri region sekali (kecuali titik awal/ujung). Area

```math
A=\frac12\int_0^{2\pi}4(1+\cos\theta)^2d\theta
=2(2\pi+0+\pi)=6\pi.
```

**A5.** Pada interval diberikan, radius nonnegatif dan menjadi nol di kedua ujung, membentuk satu kelopak. Luas $\frac12\int_0^{\pi/2}\sin^2 2\theta\,d\theta=\pi/8$. Kelopak lain bukan bagian dari integral ini.

**A6.** Formula diturunkan dari penjumlahan sektor pada rentang sudut. Jika region yang sama terjangkau dua kali, elemen luas dapat dihitung dua kali. Misalnya lingkaran $r=1$ pada $0\le\theta\le4\pi$ memberi integral $2\pi$, tetapi luas geometrisnya hanya $\pi$. Pilih interval satu cakupan atau nyatakan bahwa integral menghitung dengan multiplicity.

## 5. Pembahasan B

**B1.** Luas penampang $A(x)=(2x)^2=4x^2$. Volume $\int_0^34x^2dx=36$ satuan kubik.

**B2.** Ukur $x$ dari puncak. Penampang pada jarak $x$ sebangun dengan alas dengan faktor panjang $x/h$, sehingga area $A_0(x/h)^2$. Integral

```math
V=\int_0^hA_0\frac{x^2}{h^2}dx=\frac{A_0 h}{3}.
```

Kesamaan bentuk saja belum cukup: kita perlu skala area pada setiap $x$.

**B3.** Radius disk $y=x^2$. Jadi $V=\pi\int_0^2x^4dx=32\pi/5$.

**B4.** Outer radius $x$, inner radius $x^2$ untuk $0\le x\le1$. Jadi $V=\pi\int_0^1(x^2-x^4)dx=2\pi/15$.

**B5.** Shell radius $x$, tinggi $1-x$. Maka $V=2\pi\int_0^1x(1-x)dx=\pi/3$. Disk horizontal pada $0\le y\le1$ mempunyai radius $1-y$. Hasil $\pi\int_0^1(1-y)^2dy=\pi/3$, cocok.

**B6.** Region melintasi sumbu. Setiap irisan menghasilkan seluruh disk sampai radius dua, bukan washer berlubang radius satu. Maka $V=\pi\cdot2^2\cdot3=12\pi$. Mengurangi inner radius satu akan menghapus bagian yang sesungguhnya terisi.

## 6. Pembahasan C

**C1.** Pada $x\in[-a,a]$, irisan elips memenuhi $y^2/b^2+z^2/c^2\le1-x^2/a^2$. Kedua semisumbu adalah $b\sqrt{1-x^2/a^2}$ dan $c\sqrt{1-x^2/a^2}$. Luas $\pi bc(1-x^2/a^2)$. Jadi

```math
V=\pi bc\int_{-a}^a (1-x^2/a^2)dx
=\frac43\pi abc.
```

**C2.** Shell radius $x$, tinggi $2\sqrt{r^2-(x-R)^2}$ pada $x\in[R-r,R+r]$. Karena $R\gt r$, radius positif dan tidak ada duplicate crossing. Dengan $u=x-R$,

```math
V=4\pi\int_{-r}^r(R+u)\sqrt{r^2-u^2}\,du.
```

Suku ganjil hilang. Integral akar adalah luas setengah lingkaran $\pi r^2/2$. Maka $V=2\pi^2Rr^2$.

**C3.** Silinder sepanjang $x$ memenuhi $y^2+z^2\le1$, dan sepanjang $y$ memenuhi $x^2+z^2\le1$. Pada $z$ tetap, masing-masing $x,y$ berada di antara $\pm\sqrt{1-z^2}$. Penampang persegi area $4(1-z^2)$. Maka $V=\int_{-1}^14(1-z^2)dz=16/3$.

**C4.** Dari frustum limit, $dS=2\pi y\sqrt{1+(y')^2}dx$ karena $y\ge0$. Dengan $y=x$, $S=2\pi\sqrt2\int_0^2 xdx=4\pi\sqrt2$. Ini sama dengan luas lateral cone radius dua dan slant height $2\sqrt2$.

**C5.** $y'=-x/\sqrt{a^2-x^2}$. Maka

```math
y\sqrt{1+(y')^2}=\sqrt{a^2-x^2}\frac{a}{\sqrt{a^2-x^2}}=a.
```

Area zona $S=2\pi a(v-u)$. Bila rentang diperpanjang ke endpoint $\pm a$, gunakan limit dan kontinuitas hasil.

**C6.** Volume $V=\pi\int_1^\infty x^{-2}dx=\pi$. Luas lateral

```math
S=2\pi\int_1^\infty \frac1x\sqrt{1+\frac1{x^4}}dx
\ge2\pi\int_1^\infty\frac{dx}{x}=+\infty.
```

Ini Gabriel's horn. Membandingkan volume isi dengan cat lapisan berketebalan positif konstan memerlukan model fisik berbeda; luas takhingga tidak sama dengan volume bahan cat sembarang thickness.

## 7. Pembahasan D

**D1.** Kerja ialah $W=\int_0^dkx\,dx=kd^2/2$. Jika gaya newton dan posisi meter, unit $k$ adalah newton per meter, hasil joule. Tanda positif karena gaya searah perpindahan.

**D2.** Gunakan ketinggian $y$ dari dasar tangki, $0\le y\le H$. Elemen volume $\pi r^2dy$, massa $\rho\pi r^2dy$, berat $\rho g\pi r^2dy$. Jarak pompa $H-y$. Maka

```math
W=\rho g\pi r^2\int_0^H (H-y)dy
=\frac12\rho g\pi r^2H^2.
```

Model mengabaikan kehilangan mesin/gesekan; ini kerja ideal melawan gravitasi.

**D3.** Luas daerah $A=\int_0^2x\,dx=2$. Momen terhadap sumbu $y$ adalah $\int_0^2x\cdot x\,dx=8/3$. Jadi $\bar x=4/3$. Momen terhadap sumbu $x$, menggunakan irisan vertikal dengan centroid $x/2$, adalah $\int_0^2 x(x/2)dx=4/3$. Maka $\bar y=2/3$. Cocok dengan rata-rata koordinat tiga vertex segitiga $(0,0),(2,0),(2,2)$.

**D4.** Massa $M=\int_0^Lcx\,dx=cL^2/2$. Momen pertama $\int_0^Lx(cx)dx=cL^3/3$. Jadi pusat massa $(cL^3/3)/(cL^2/2)=2L/3$, lebih dekat ke ujung padat.

**D5.** Volume disk menjumlahkan area penampang $\pi y^2$ dikalikan tebal $dx$, sehingga unit panjang kubik. Luas permukaan menjumlahkan keliling $2\pi|y|$ dikalikan elemen panjang lintasan $ds$, unit panjang kuadrat. Faktor $ds/dx=\sqrt{1+(y')^2}$ memperhitungkan kemiringan. Rumus volume tidak mengukur luas.

**D6.** Ambil rectangle $-1\le x\le1$, $0\le y\le1$, diputar terhadap sumbu $y$. Radius $x$ positif dan negatif menghasilkan shell yang sama pada setiap $|x|$. Volume sebenarnya silinder unit radius/height, $\pi$. Tetapi $2\pi\int_{-1}^1|x|dx=2\pi$ menghitung dua kali. Gunakan satu sisi atau tinggi union shell per radius.

## 8. Pembahasan tantangan

**T1.** Untuk solid yang mempunyai penampang dengan area $A(x)$ kontinu dan tersedia pendekatan irisan tipis yang konsisten, volume tiap slab di sekitar $x_i$ dapat dibatasi melalui luas penampang minimum dan maksimum di interval dikalikan tebal, di bawah hipotesis regularitas region yang membuat perbandingan slab sah (misalnya cross-section yang nested di tiap interval). Menjumlahkan menghasilkan lower/upper sums atas $A(x)$ yang konvergen saat mesh menuju nol. Dalam kasus umum yang kontinu secara sesuai, pendekatan Riemann tiga dimensi atau Fubini mengukuhkan $V=\int A(x)dx$; tidak boleh mengklaim continuity of area saja mengatasi semua masalah measurability. Penampang sebangun tetapi luas berubah memerlukan skala yang tepat. Persamaan area tiap penampang dengan solid lain sepanjang tinggi yang sama memberi volume sama melalui integral (Cavalieri).

**T2.** Pada potongan parametrik kecil, dengan radius $r_i,r_{i+1}\ge0$ dan jarak chord $s_i$, frustum lateral memiliki area $\pi(r_i+r_{i+1})s_i$ (dengan cylinder sebagai kasus sama radius). Untuk kurva $C^1$ regular, chord length divided by langkah parameter mendekati speed secara seragam pada interval kompak. Radius kontinu. Maka sum frusta menuju

```math
S=2\pi\int r(t)\sqrt{x'(t)^2+y'(t)^2}\,dt,
```

dengan $r(t)$ jarak ke sumbu dan komponen kurva pada bidang meridian. Untuk graph terhadap sumbu horizontal, $r=|y|$. Ini memberi parameter area dengan multiplicity; jika region permukaan dilalui dua kali, luas geometris harus menghitungnya sekali. Caps tidak termasuk dan perlu ditambahkan sesuai permintaan.

**T3.** Ambil koordinat sepanjang lubang $z$. Cincin sisa pada $|z|\le h/2$ punya outer radius $\sqrt{R^2-z^2}$ dan inner radius $a$. Area washer

```math
\pi(R^2-z^2-a^2)=\pi(h^2/4-z^2).
```

Maka

```math
V=\pi\int_{-h/2}^{h/2}(h^2/4-z^2)dz
=\pi(h^3/4-h^3/12)=\frac{\pi h^3}{6}.
```

Tidak ada sisa di luar interval karena radius bola di sana kurang dari radius bor. Hasil bergantung hanya pada $h$.

**T4.** Untuk lamina densitas seragam dan area $A\gt 0$, momen pertama terhadap sumbu $y$ adalah $\int_{\mathcal R}x\,dA$. Pusat massa memiliki koordinat $\bar x=\frac1A\int_{\mathcal R}x\,dA$ melalui limit jumlah elemen area. Jika $\mathcal R$ berada sepenuhnya di sisi $x\gt 0$ dari sumbu putar dan tidak menghasilkan overlap, shell method memberi

```math
V=2\pi\int_{\mathcal R}x\,dA=2\pi A\bar x.
```

Disk torus area $\pi r^2$ dan $\bar x=R$ lewat simetri; jadi $V=2\pi^2Rr^2$. Jika sumbu memotong disk, bagian $x\lt 0$ dan $x\gt 0$ dapat memberi volume shell yang sama; integral signed tidak lagi volume biasa, dan menggunakan absolute tanpa memperhitungkan union juga dapat salah.

## 9. Gerbang penguasaan dan kredit

Target minimal 77/96 dan 17/24 tiap kelompok. Jika salah memilih radius, buat sketsa dan tulis jarak ke sumbu. Jika salah unit, identifikasi apakah besaran adalah luas, panjang, volume, massa, atau kerja sebelum menghitung.

Kredit R6 Zegarelli Ch9–10 hlm.204–240, R4 Spivak Ch13 problem polar area dan Ch19 Appendix hlm.402–408, R7 Courant–Robbins Supplement VIII §1 hlm.462–468. Semua soal dan solusi orisinal; sumber mengandung kasus axis crossing dan faktor numerik yang memerlukan koreksi. Teori integral berganda/Fubini yang lebih umum tetap dibangun kemudian; derivasi irisan dan volume di sini memakai region reguler yang sesuai.
