# Bab CI 4.1 C — Evaluasi turunan dari definisi, regularitas dan gerak

Turunan berangkat dari satu masalah: apakah laju perubahan dapat diberi nilai hingga pada satu titik? Rumus cepat baru masuk bab berikutnya. Pada evaluasi ini, tunjukkan limit dan alasan pilihan domain.

## 1. Petunjuk

Ada 24 soal utama, masing-masing empat poin. Empat tantangan tambahan tidak masuk nilai utama.

Tulis hasil bagi beda sebelum menyederhanakan. Sederhanakan hanya untuk kenaikan input tidak nol. Lalu ambil limit. Bedakan turunan di titik, fungsi turunan, dan tangen vertikal.

## 2. Soal utama (24 soal)

### A — Definisi dan hasil bagi beda

1. Dari definisi, hitung turunan $f(x)=7$ pada setiap real.
2. Dari definisi, hitung turunan $f(x)=5-3x$ pada setiap real.
3. Dari definisi, hitung turunan $f(x)=3x^2-2x+4$ di titik sembarang $a$.
4. Hitung turunan $f(x)=x^3$ di $a=-2$ dengan ekspansi binomial.
5. Buktikan dari definisi bahwa untuk bilangan bulat $m\ge1$, turunan $x^m$ di $a$ adalah $ma^{m-1}$. Jelaskan kasus $a=0,m=1$.
6. Hitung turunan $1/x$ di titik $a\ne0$ tanpa aturan hasil bagi.

### B — Domain dan geometri lokal

7. Hitung turunan $\sqrt{x}$ di $a=9$ dengan merasionalkan pembilang. Apa yang terjadi di nol?
8. Tentukan tangen dan normal grafik $y=x^2-3$ di $x=2$, memakai hasil bagi beda.
9. Grafik $y=x^3$ di nol memiliki garis tangen horizontal. Buktikan bahwa grafik menyeberangi tangen.
10. Untuk $f(x)=x^2+5x$, tulis kenaikan sebenarnya saat $x=3$ dan input bertambah $h$. Pisahkan perubahan linear dan sisa. Apakah keduanya identik?
11. Buktikan bahwa jika fungsi mempunyai turunan hingga di $a$, maka fungsi kontinu di titik itu.
12. Fungsi berikut diberikan:

```math
p(x)=\begin{cases}x^2+1,&x\le1,\\cx+d,&x\gt 1.\end{cases}
```

Cari $c,d$ agar kontinu dan mempunyai turunan di $1$.

### C — Regularitas dan kontra-contoh

13. Buktikan $f(x)=|x-4|$ tidak mempunyai turunan di $4$ tetapi kontinu di sana.
14. Bandingkan hasil bagi beda $|x|^{2/3}$ dan $\sqrt[3]{x}$ di nol. Jelaskan mengapa keduanya tidak punya turunan hingga dan bedanya dari segi tangen.
15. Untuk $f(x)=x\sin(2/x)$ ketika $x\ne0$ dan $f(0)=0$, buktikan kontinuitas di nol tetapi gagal diferensiabel.
16. Untuk $g(x)=x^2\sin(2/x)$ ketika $x\ne0$ dan $g(0)=0$, buktikan $g'(0)=0$.
17. Cari fungsi kontinu yang hasil bagi beda simetrisnya di nol menuju nol, tetapi turunan biasa di nol tidak ada.
18. Definisikan $u(x)=x^2$ jika $x$ rasional dan $u(x)=0$ jika $x$ irasional. Tentukan semua titik tempat $u$ mempunyai turunan.

### D — Fungsi turunan, keteraturan dan kinematika

19. Andaikan $f$ diferensiabel pada seluruh real dan fungsi genap. Buktikan $f'$ ganjil berdasarkan definisi.
20. Andaikan $f$ diferensiabel di $b$. Definisikan $g(x)=f(4x-3)$. Hitung $g'((b+3)/4)$ dengan perubahan variabel dalam hasil bagi beda, tanpa menyebut aturan rantai.
21. Misalkan $v(x)=x^4$ untuk $x\gt 0$ dan $v(x)=0$ untuk $x\le0$. Tentukan sampai tingkat berapa turunan di nol ada dan kontinu.
22. Posisi benda di garis lurus dimodelkan $s(t)=t^2-6t+8$ meter setelah $t$ detik, $t\ge0$. Hitung kecepatan sesaat dari definisi dan percepatan. Kapan kecepatan nol?
23. Berdasarkan soal 22, hitung perpindahan dan jarak tempuh dari detik 1 ke detik 5; jelaskan perbedaannya menggunakan perubahan arah.
24. Suhu diukur oleh model $T(t)=20+2t-t^2/10$ derajat Celsius, $t$ dalam menit. Hitung laju perubahan suhu di menit 5 dan perubahan aktual selama satu menit berikutnya. Bedakan satuan dan nilainya.

## 3. Tantangan opsional

**T1.** Misalkan untuk tiap $x$ di sekitar $a$, $f(x)=f(a)+L(x-a)+r(x)$, dengan $|r(x)|\le C|x-a|^{1+\alpha}$, $C\ge0$ dan $\alpha\gt 0$. Buktikan turunan di $a$ ada dan unik sama dengan $L$.

**T2.** Untuk polinomial $P$, buktikan bahwa $P(a)=P'(a)=0$ jika dan hanya jika $(x-a)^2$ membagi $P(x)$. Gunakan pembagian polinomial dan definisi turunan; pembuktian aturan produk umum tidak dibutuhkan.

**T3.** Andaikan fungsi $f$ kontinu di nol dan untuk setiap $h\ne0$ cukup kecil, $(f(2h)-f(h))/h$ mempunyai limit $L$ saat $h\to0$. Buktikan $f'(0)=L$ dengan membagi kenaikan menjadi deret teleskopik berhingga, lalu ambil batas melalui kontinuitas.

**T4.** Misalkan $f$ diferensiabel pada seluruh real dan berperiode $T\gt 0$. Buktikan $f'$ juga berperiode $T$. Apakah jika turunan berperiode $T$ maka fungsi harus berperiode $T$? Beri penyangkal.

## 4. Pembahasan A

**1.** Untuk $h\ne0$, 

```math
\frac{f(a+h)-f(a)}h=\frac{7-7}h=0.
```

Limit nol. Turunan konstanta nol.

**2.** Pembilang $(5-3(a+h))-(5-3a)=-3h$. Setelah dibagi $h\ne0$, hasilnya $-3$. Karena nilai konstan terhadap $h$, turunannya $-3$ pada setiap titik.

**3.** Ekspansi kenaikan memberi

```math
\begin{aligned}
f(a+h)-f(a)&=3(2ah+h^2)-2h\\
&=h(6a-2+3h).
\end{aligned}
```

Hasil bagi beda adalah $6a-2+3h$, sehingga limit $6a-2$. Sebagai fungsi turunan, $f'(x)=6x-2$.

**4.** Pada $a=-2$, kenaikan kubik ialah

```math
(-2+h)^3-(-2)^3=12h-6h^2+h^3.
```

Bagi dengan $h$ dan ambil limit: $12-6h+h^2\to12$.

**5.** Untuk $m\ge2$, binomial memberi

```math
(a+h)^m-a^m=ma^{m-1}h+\sum_{k=2}^{m}\binom{m}{k}a^{m-k}h^k.
```

Pada hasil bagi beda, semua suku penjumlahan memiliki pangkat $h$ minimal satu. Karena penjumlahan berhingga, bagian itu menuju nol. Limitnya $ma^{m-1}$.

Untuk $m=1$, fungsi adalah identitas; hasil bagi beda tepat $1$. Menulis $ma^{m-1}$ di nol dalam kasus ini berarti turunan polinomial konstan $1$, tidak membutuhkan evaluasi bentuk $0^0$.

**6.** Ambil $|h|\lt |a|/2$, $h\ne0$, sehingga $a+h\ne0$. Perhitungannya

```math
\frac{1/(a+h)-1/a}{h}=-\frac1{a(a+h)}.
```

Limitnya $-1/a^2$. Nol bukan titik domain.

## 5. Pembahasan B

**7.** Karena $a=9\gt 0$, kedua arah masukan kecil tersedia. Untuk $h\ne0$ yang cukup kecil,

```math
\frac{\sqrt{9+h}-3}{h}=\frac1{\sqrt{9+h}+3}\longrightarrow\frac16.
```

Di nol, hasil bagi beda kanan $1/\sqrt h$ menuju tak hingga. Ada arah vertikal, tetapi bukan turunan real hingga.

**8.** Titik grafik $(2,1)$. Hasil bagi beda $((2+h)^2-4)/h=4+h$ menuju $4$. Maka

```math
\text{tangen: } y-1=4(x-2).
```

Normal tegak lurus tangen, kemiringannya $-1/4$, sehingga $y-1=-(x-2)/4$.

**9.** Hasil bagi beda di nol ialah $h^2\to0$. Tangen $y=0$ mendatar. Untuk $x\lt 0$ grafik kubik di bawah garis; untuk $x\gt 0$ grafik di atas. Tangen bukan didefinisikan sebagai garis yang tidak pernah dipotong kurva. Ia menggambarkan pendekatan linear lokal.

**10.** Kenaikan sebenarnya $f(3+h)-f(3)=11h+h^2$. Jadi bagian linear $11h$ dan sisa $h^2$. Jika $h\ne0$, sisa positif, tidak identik. Namun $h^2/h=h\to0$, sehingga sisa dapat diabaikan relatif terhadap skala kenaikan input dalam limit tersebut.

**11.** Untuk $h\ne0$,

```math
f(a+h)-f(a)=h\frac{f(a+h)-f(a)}h.
```

Karena faktor pertama menuju nol, dan faktor kedua mempunyai limit hingga menurut asumsi, hukum produk limit menunjukkan kenaikan fungsi menuju nol. Ini tepat kontinuitas di $a$.

**12.** Nilai kiri di $1$ adalah $2$. Kontinuitas memerlukan $c+d=2$. Hasil bagi beda kiri di $1$ adalah $2+h$ dan menuju $2$. Sesudah kontinuitas diperoleh, hasil bagi beda kanan sama dengan $c$. Maka $c=2,d=0$. Kedua limit sisi sama. Jadi syarat cukup dan perlu.

## 6. Pembahasan C

**13.** Fungsi nilai mutlak kontinu karena identitas $|f(x)-f(4)|=|x-4|$. Di titik $4$, hasil bagi beda adalah $|h|/h$. Nilai $1$ dari kanan dan $-1$ dari kiri. Limit dua sisi tidak ada.

**14.** Untuk $h\gt 0$, kedua hasil bagi beda sama dengan $h^{-1/3}$ untuk fungsi pertama dan $h^{-2/3}$ untuk fungsi kedua; keduanya menuju positif tak hingga. Untuk $h\lt 0$, fungsi pertama memberi $-|h|^{-1/3}$, menuju negatif tak hingga. Arah yang berlawanan menciptakan ujung runcing. Fungsi kubik akar memberi $|h|^{-2/3}$, positif tak hingga dari kedua sisi, sehingga arah tangen vertikal sama. Tidak satu pun merupakan turunan real hingga.

**15.** Untuk $x\ne0$, $|x\sin(2/x)|\le|x|$; apitan membuktikan kontinuitas di nol. Hasil bagi beda $\sin(2/h)$ tidak memiliki limit. Ambil dua barisan

```math
h_n=\frac{2}{\pi/2+2\pi n},\qquad
k_n=\frac{2}{3\pi/2+2\pi n}.
```

Keduanya menuju nol, tetapi nilai hasil bagi masing-masing $1$ dan $-1$.

**16.** Hasil bagi beda $h\sin(2/h)$ dibatasi mutlak oleh $|h|$. Maka limit oleh apitan ialah nol dan $g'(0)=0$.

**17.** Ambil fungsi $f(x)=|x|$. Hasil bagi simetris

```math
\frac{f(h)-f(-h)}{2h}=\frac{|h|-|-h|}{2h}=0.
```

Namun hasil bagi beda biasa $|h|/h$ mempunyai limit kiri dan kanan berbeda. Jadi nilai simetris tidak merupakan syarat cukup untuk turunan.

**18.** Di nol, $|u(h)/h|\le|h|$. Apitan memberi $u'(0)=0$. Di titik $a\ne0$, gunakan kerapatan rasional dan irasional: sepanjang barisan rasional menuju $a$, nilai $u$ menuju $a^2\gt 0$; sepanjang barisan irasional, nilainya nol. Maka $u$ tidak kontinu di titik nonnol. Oleh soal 11, ia tidak mungkin diferensiabel di sana. Satu-satunya titik ialah nol.

## 7. Pembahasan D

**19.** Karena genap, $f(-a+h)=f(a-h)$ dan $f(-a)=f(a)$. Dengan $k=-h$,

```math
\begin{aligned}
f'(-a)&=\lim_{h\to0}\frac{f(a-h)-f(a)}h\\
&=-\lim_{k\to0}\frac{f(a+k)-f(a)}k=-f'(a).
\end{aligned}
```

Jadi fungsi turunan ganjil.

**20.** Titik $a=(b+3)/4$ memberi $4a-3=b$. Hasil bagi beda adalah

```math
\frac{g(a+h)-g(a)}h
=4\frac{f(b+4h)-f(b)}{4h}.
```

Karena $k=4h\to0$ dan tidak nol untuk $h\ne0$, limit ialah $4f'(b)$. Kita belum mengasumsikan aturan rantai umum.

**21.** Di kedua sisi nol, turunan berulang dapat dihitung dari rumus pangkat yang dibuktikan. Dari kanan, untuk tiga tingkat pertama, diperoleh $4x^3$, $12x^2$, dan $24x$; di kiri semua nol. Pada nol, turunan berturut-turut adalah nol, karena hasil bagi beda masing-masing sebanding dengan $h^3$, $h^2$ dan $h$ dari kanan, nol dari kiri. Ketiganya kontinu pada nol.

Untuk tingkat keempat, hasil bagi beda dari turunan ketiga di nol sama dengan $24$ dari kanan dan nol dari kiri. Limit gagal. Jadi fungsi punya tiga turunan kontinu, tetapi turunan keempat tidak ada di nol.

**22.** Kenaikan posisi adalah

```math
s(t+h)-s(t)=h(2t-6)+h^2.
```

Kecepatan $v(t)=2t-6$ meter/detik, dan pada nol maknanya turunan kanan. Hasil bagi kenaikan kecepatan selalu $2$, maka percepatan $2$ meter/detik kuadrat. Kecepatan nol saat $t=3$ detik.

**23.** Posisi $s(1)=3$, $s(3)=-1$, $s(5)=3$. Perpindahan $s(5)-s(1)=0$ meter. Pada $1\le t\le3$ benda bergerak ke arah negatif; pada $3\le t\le5$ ke arah positif. Ini juga dapat dilihat langsung dari $s(t)=(t-3)^2-1$, yang menurun sebelum 3 dan naik sesudahnya. Jarak tempuh $4+4=8$ meter. Perpindahan bertanda, jarak tidak.

**24.** Hasil bagi beda umum $2-t/5-h/10$ menuju $2-t/5$. Jadi di menit 5, laju perubahan ialah $1$ derajat Celsius per menit. Perubahan aktual hingga menit 6:

```math
T(6)-T(5)=\left(20+12-\frac{36}{10}\right)
-\left(20+10-\frac{25}{10}\right)=0{,}9.
```

Nilainya $0{,}9$ derajat Celsius, bukan laju. Perkiraan linear satu menit menghasilkan $1$ derajat, dengan galat senilai $0{,}1$.

## 8. Pembahasan tantangan

**T1.** Untuk $h\ne0$ kecil, bagi identitas dengan $h$ setelah mengurangi $f(a)$.

```math
\left|\frac{f(a+h)-f(a)}h-L\right|
=\frac{|r(a+h)|}{|h|}
\le C|h|^\alpha\longrightarrow0.
```

Apitan memberi limit $L$. Jika ada dua nilai $L$ yang memenuhi kondisi serupa, keduanya akan menjadi limit dari hasil bagi beda yang sama. Ketunggalan limit memaksa sama.

**T2.** Pembagian polinomial memberi

```math
P(x)=(x-a)^2Q(x)+B(x-a)+D.
```

Substitusi $x=a$ menghasilkan $D=P(a)$. Hasil bagi beda di $a$ adalah $hQ(a+h)+B$. Karena polinomial kontinu, limit $B=P'(a)$. Jadi $P(a)=P'(a)=0$ setara dengan $D=B=0$, yakni divisibilitas yang dimaksud.

**T3.** Tetapkan $D(h)=(f(2h)-f(h))/h$. Untuk tiap $h\ne0$ cukup kecil dan bilangan bulat positif $N$,

```math
\begin{aligned}
f(h)-f(h/2^N)
&=\sum_{k=1}^N [f(h/2^{k-1})-f(h/2^k)]\\
&=h\sum_{k=1}^N2^{-k}D(h/2^k).
\end{aligned}
```

Dari limit $D(h)\to L$, untuk setiap $\varepsilon\gt 0$ terdapat radius $\delta$ sehingga $|D(t)-L|\lt \varepsilon/2$ bagi $0\lt |t|\lt \delta$. Bila $0\lt |h|\lt \delta$, semua $h/2^k$ memenuhi syarat. Maka

```math
\left|\frac{f(h)-f(h/2^N)}h
-L\sum_{k=1}^N2^{-k}\right|
\le\frac{\varepsilon}{2}\sum_{k=1}^N2^{-k}
\le\frac{\varepsilon}{2}.
```

Untuk $h$ tetap, ambil $N\to\infty$. Kontinuitas di nol memberi $f(h/2^N)\to f(0)$ dan jumlah geometri menuju $1$. Jadi

```math
\left|\frac{f(h)-f(0)}h-L\right|
\le\frac{\varepsilon}{2}\lt \varepsilon.
```

Karena berlaku untuk semua $h$ cukup kecil, turunan adalah $L$. Perhatikan urutan limit: pilih radius terlebih dahulu; ambil $N$ besar dengan $h$ tetap; kemudian definisi turunan berlaku terhadap semua $h$ dalam radius. Tidak ada pertukaran limit tanpa alasan.

**T4.** Dari periodisitas, $f(a+T+h)=f(a+h)$ dan $f(a+T)=f(a)$. Hasil bagi beda pada $a+T$ identik dengan hasil bagi beda pada $a$. Maka $f'(a+T)=f'(a)$.

Kebalikannya salah. Fungsi $f(x)=x$ memiliki turunan konstan $1$, yang memenuhi kesamaan pergeseran untuk setiap $T\gt 0$. Fungsi sendiri tidak periodik.

## 9. Gerbang penguasaan dan sumber

Ambang utama 77 dari 96 dan sedikitnya 17 dari 24 pada setiap kelompok. Tantangan opsional tidak memperbaiki skor minimum kelompok. Ulangi derivasi dasar bila A belum dikuasai; ulangi CI4.1 A untuk B; ulangi CI4.1 B untuk C dan D.

Kredit: R4 Michael Spivak, *Calculus*, Ch9 hlm.149–167 (PDF168–186), definisi dan permasalahan satu sisi, turunan sebagai fungsi, bentuk hasil bagi beda, kegagalan kontinuitas dan regularitas. R3 Thompson–Gardner, *Calculus Made Easy*, III–IV hlm.45–58, VII–VIII hlm.79–93 dan X hlm.103–115; R7 Courant–Robbins, *What Is Mathematics?*, VIII §§2,4 hlm.414–427,433–436, OCR aktual tim. Semua soal dan pembahasan disusun baru; setiap formula limit dapat diuji langsung melalui definisi.

Berikutnya, aturan diferensiasi akan dibuktikan dari definisi supaya kita dapat menghindari ekspansi panjang setiap kali menemukan fungsi gabungan.

[Kembali ke peta Calculus I](README.md).
