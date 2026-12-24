# Bab 9.1 D — Nilai rata-rata integral, luas, ketaksamaan dan estimasi

Integral tertentu bukan hanya alat menghitung luas grafik. Ia juga memungkinkan kita merangkum nilai suatu fungsi pada selang, mengendalikan galat, dan membandingkan dua fungsi. Dalam bagian ini kita masih memakai hasil jumlah Darboux–Riemann serta integral dasar yang telah dibuktikan langsung.

## 9.1 D.1 — Nilai rata-rata dan teorema nilai rata-rata integral

### Rata-rata biasa

Untuk fungsi integrabel $f$ pada $[a,b]$, $a\lt b$, nilai rata-ratanya (*mean value*) adalah

```math
\bar f=\frac1{b-a}\int_a^b f(x)\,dx.
```

Ini dapat dipahami sebagai tinggi konstan sebuah persegi panjang yang memiliki luas bertanda sama dengan grafik fungsi pada selang yang sama. Jika fungsi mengambil nilai negatif, rata-ratanya juga boleh negatif.

Jika $m\le f(x)\le M$ pada selang dan $m,M$ batas hingga, urutan integral memberi

```math
m\le\bar f\le M.
```

Bukti ini tidak mengharuskan batas tersebut dicapai. Tetapi jika $f$ kontinu pada selang tertutup, teorema nilai ekstrem menjamin minimum $m$ dan maksimum $M$ dicapai. Teorema nilai antara menjamin bahwa setiap nilai antara ekstrem dicapai, sehingga terdapat $c\in[a,b]$ dengan

```math
\int_a^b f(x)\,dx=f(c)(b-a).
```

Inilah teorema nilai rata-rata integral tak berbobot. Meskipun namanya mirip dengan MVT diferensial, bukti ini tidak memakai turunan atau Teorema Fundamental Kalkulus, hanya urutan integral dan kontinuitas.

Contoh: pada $[0,3]$, $f(x)=x^2$. Integral $9$, rata-ratanya 3, dan terjadi pada $c=\sqrt3$. Jika $f$ konstan, semua titik merupakan saksi; tidak ada ketunggalan umum.

Jika fungsi hanya integrabel dan tidak kontinu, rata-rata tetap berada antara batas, tetapi mungkin tidak pernah dicapai. Contoh fungsi yang bernilai 2 pada $0\le x\lt 1/3$ dan bernilai 5 pada $1/3\le x\le1$. Integral rata-ratanya $(2/3)+(10/3)=4$, sedangkan tidak pernah bernilai 4.

### Rata-rata berbobot

Bobot adalah faktor yang memberi penekanan berbeda pada posisi dalam selang. Misalkan $f$ kontinu pada $[a,b]$ dan $w$ integrabel serta $w(x)\ge0$ di seluruh selang.

Jika $m=\min f$, $M=\max f$, maka setiap titik memenuhi $mw(x)\le f(x)w(x)\le Mw(x)$. Dari urutan dan integrabilitas produk:

```math
m\int_a^b w
\le\int_a^b fw
\le M\int_a^b w.
```

Jika $W=\int_a^b w\gt 0$, kita dapat membagi:

```math
m\le\frac1W\int_a^b f(x)w(x)\,dx\le M.
```

Kontinuitas $f$ dan IVT memberi suatu $c$ pada selang dengan $f(c)=\int fw/W$. Maka

```math
\int_a^b f(x)w(x)\,dx=f(c)\int_a^b w(x)\,dx.
```

Jika $W=0$, kedua batas memberikan $\int fw=0$. Kesamaan teorema masih benar untuk setiap $c$, tetapi rata-rata berbobot sebagai rasio $0/0$ tidak terdefinisi. Jangan membagi oleh nol.

Jika $w\le0$ di semua titik, gunakan $-w\ge0$, terapkan teorema, lalu kalikan kedua ruas dengan −1. Bila $\int w\ne0$, rata-rata rasio tetap berada antara $m$ dan $M$.

Contoh: $f(x)=x^2$, $w(x)=x$ pada $[0,2]$. Integral bobot $W=2$ dan integral berbobot $\int_0^2 x^3\,dx=4$. Jadi rata-rata berbobot adalah 2 dan dapat dicapai pada $c=\sqrt2$. Rata-rata tak berbobot $4/3$, berbeda karena titik-titik besar mendapat bobot lebih besar.

### Mengapa tanda bobot penting?

Jika $w$ berubah tanda, klaim umum tidak benar. Pada selang $[-1,1]$, ambil $f(x)=x$ dan $w(x)=x$. Integral $w$ nol (fungsi ganjil pada interval simetris) tetapi integral $fw=\int_{-1}^1x^2\,dx=2/3$. Tidak ada $c$ dengan $2/3=f(c)\cdot0$.

Bahkan pembagi tak nol tidak cukup. Pada $[0,1]$, ambil $f(x)=x$, $w(x)=4x-3/2$. Integral bobot $1/2$. Integral berbobot $4/3-3/4=7/12$, sehingga rata-rata berat adalah $7/6$. Ini berada di luar jangkauan $f([0,1])=[0,1]$.

Tanda bobot yang tetap adalah syarat cukup yang menjaga pertidaksamaan. Beberapa bobot berubah tanda mungkin kebetulan memenuhi hasil untuk fungsi tertentu, tetapi tidak ada teorema umum seperti di atas.

### Rata-rata jangka panjang

Jika $f$ integrabel pada setiap $[0,x]$ dengan $x\gt 0$ dan $f(x)\to L$ ketika $x\to+\infty$, maka

```math
\lim_{x\to+\infty}\frac1x\int_0^xf(t)\,dt=L.
```

Bukti: untuk setiap toleransi $\varepsilon\gt 0$, pilih $N\gt 0$ sehingga $|f(t)-L|\lt \varepsilon/2$ untuk $t\ge N$. Ambil $x\gt N$. Pisah:

```math
\left|\frac1x\int_0^x f-L\right|
\le\frac1x\left|\int_0^N(f-L)\right|
+\frac1x\int_N^x|f-L|.
```

Suku pertama menuju nol karena integral pada selang tetap merupakan bilangan hingga. Suku kedua paling besar $(x-N)\varepsilon/(2x)\le\varepsilon/2$. Untuk $x$ cukup besar, jumlahnya kurang dari epsilon.

Sebaliknya tidak otomatis. Misalnya $f(t)=\sin t$ tidak punya limit di tak hingga, tetapi rata-rata $(1-\cos x)/x\to0$.

**Rujukan:** R4, Bab 13 soal 23 hlm. 277 dan soal 40 hlm. 281; R3 Bab XIX hlm. 220–221 (ordinat rata-rata). Bukti tidak mengandalkan FTC.

## 9.1 D.2 — Ketaksamaan integral Cauchy–Schwarz dan RMS

### Pernyataan Cauchy–Schwarz

Ketaksamaan ini dinamai dari Augustin-Louis Cauchy dan Hermann Amandus Schwarz. Ia menggeneralisasi ketaksamaan hasil kali dalam ruang vektor hingga yang telah dipelajari di Precalculus.

Untuk fungsi real integrabel $f,g$ pada $[a,b]$, kuadrat dan produk mereka integrabel menurut bagian C sebelumnya. Pernyataan Cauchy–Schwarz integral adalah

```math
\left|\int_a^b f(x)g(x)\,dx\right|^2
\le\left(\int_a^b f(x)^2\,dx\right)
\left(\int_a^b g(x)^2\,dx\right).
```

Tulis $A=\int f^2\ge0$, $B=\int fg$, $C=\int g^2\ge0$.

### Bukti pertama: kuadrat tak negatif

Untuk setiap $\lambda\in\mathbb R$,

```math
0\le\int_a^b(f-\lambda g)^2
=A-2\lambda B+\lambda^2C.
```

Jika $C\gt 0$, pilih $\lambda=B/C$ untuk meminimumkan ekspresi kuadrat. Diperoleh $0\le A-B^2/C$, sehingga $B^2\le AC$.

Jika $C=0$, ekspresi menjadi $A-2\lambda B$. Ini tidak negatif untuk setiap $\lambda$. Bila $B\ne0$, pilih $\lambda$ bertanda sama dengan $B$ dengan besaran cukup besar untuk membuat ekspresi negatif. Kontradiksi. Maka $B=0$ dan ketaksamaan juga berlaku.

Tidak ada pembagian oleh $C$ bila $C=0$. Inilah perbedaan kasus degenerat yang penting.

### Bukti kedua: kuadrat dari dua variabel

Untuk setiap $x,y$ di selang, $(f(x)g(y)-f(y)g(x))^2\ge0$. Perluas kuadratnya, lalu integralkan terhadap $y$ terlebih dahulu dan terhadap $x$ berikutnya.

Seluruh fungsi yang dipakai untuk integral satu variabel adalah integrabel karena berupa konstanta dikali produk/kuadrat fungsi yang integrabel. Tidak diperlukan teorema penukaran integral dua variabel umum; struktur hasil kali yang terpisah memungkinkan perhitungan berurutan.

```math
\begin{aligned}
&\int_a^b\left[\int_a^b
(f(x)g(y)-f(y)g(x))^2\,dy\right]dx\\
&=\int_a^b\bigl(f(x)^2C-2f(x)g(x)B+g(x)^2A\bigr)\,dx\\
&=AC-2B^2+CA=2(AC-B^2).
\end{aligned}
```

Ruas kiri tak negatif, karena integral dalam dan luar dari fungsi nonnegatif tak negatif. Karena itu $B^2\le AC$.

### Bukti ketiga: jumlah Riemann dan vektor hingga

Pilih partisi bertanda $P,\xi$. Bentuk vektor berdimensi hingga dengan komponen $u_i=f(\xi_i)\sqrt{\Delta_i}$ dan $v_i=g(\xi_i)\sqrt{\Delta_i}$.

Ketaksamaan Cauchy–Schwarz hingga pada vektor real memberi

```math
\left(\sum_i f(\xi_i)g(\xi_i)\Delta_i\right)^2
\le\left(\sum_i f(\xi_i)^2\Delta_i\right)
\left(\sum_i g(\xi_i)^2\Delta_i\right).
```

Ambil urutan partisi dengan mesh menuju nol (misalnya seragam). Setiap jumlah Riemann pada kedua ruas menuju integral fungsinya (produk dan kuadrat integrabel). Hukum limit mempertahankan ketaksamaan lemah. Hasilnya adalah Cauchy–Schwarz integral.

Ini menghubungkan konsep akumulasi kontinu dengan ketaksamaan yang sebelumnya dibuktikan untuk vektor berdimensi hingga.

### Kapan kesamaan terjadi?

Jika $C=\int g^2\gt 0$, bukti pertama menunjukkan kesamaan tepat jika

```math
\int_a^b (f-\lambda g)^2=0,\qquad \lambda=B/C.
```

Untuk fungsi kontinu $f,g$, fungsi kuadrat ini kontinu nonnegatif. Integral nol berarti kuadrat tersebut nol di seluruh selang: bila positif di satu titik, kontinuitas dan urutan integral akan memberi integral positif. Maka $f=\lambda g$ di seluruh selang.

Untuk fungsi yang hanya integrabel, kesimpulan titik demi titik tidak sah. Misalkan $g=1$ di $[0,1]$ dan $f=1$ kecuali $f(1/2)=4$. Karena perubahan nilai tunggal tidak memengaruhi integral, $A=B=C=1$, ketaksamaan adalah kesamaan; tetapi $f$ bukan kelipatan konstan dari $g$ di semua titik. Kesamaan dalam arti integral kuadrat nol adalah klaim yang lebih tepat untuk kelas fungsi ini.

Jika $C=0$, selalu $B=0$ sehingga kesamaan terjadi apa pun $A$. Bila $g$ kontinu, $C=0$ mengharuskan $g$ identik nol, tetapi $f$ dapat bukan nol. Jadi pernyataan "kesamaan jika $f=\lambda g$" hanya tepat di kasus $C\gt 0$ yang cukup reguler; pernyataan simetris untuk dua fungsi kontinu ialah keduanya bergantung linear (salah satu nol atau proporsional).

### Contoh perhitungan

Pada $[0,1]$, $f(x)=x$, $g(x)=1+x$. Ketiga integral:

```math
A=\frac13,\qquad
B=\frac12+\frac13=\frac56,\qquad
C=1+1+\frac13=\frac73.
```

Maka $B^2=25/36$, $AC=7/9=28/36$. Ketaksamaan ketat; memang fungsi-fungsi kontinu ini tidak saling proporsional.

Sebagai aplikasi ketaksamaan, gunakan $g=1$:

```math
\left(\int_a^b f(x)\,dx\right)^2
\le (b-a)\int_a^b f(x)^2\,dx.
```

Pada $[0,1]$ faktor panjang adalah 1. Tidak boleh menghapusnya untuk interval sebarang. Misalnya $f=1$ di $[0,2]$ menghasilkan ruas kiri 4, integral kuadrat 2, dan faktor panjang 2 membuat kesamaan.

### Root-mean-square dan variasi

Rata-rata kuadrat atau *root-mean-square* (RMS) didefinisikan bagi fungsi integrabel $f$ (kuadratnya integrabel) pada selang positif panjang sebagai

```math
\operatorname{RMS}(f)
=\sqrt{\frac1{b-a}\int_a^b f(x)^2\,dx}.
```

Ia tidak memiliki tanda negatif dan memiliki unit yang sama dengan $f$, karena kita mengambil akar kuadrat. Cauchy–Schwarz dengan $g=1$ memberikan

```math
|\bar f|\le\operatorname{RMS}(f).
```

Bahkan rata-rata nilai mutlak tidak melebihi RMS dengan mengganti $f$ menjadi $|f|$. Untuk fungsi kontinu, kesamaan $|\bar f|=\operatorname{RMS}(f)$ tepat ketika $f$ konstan pada selang.

Selisih kuadrat keduanya menyatakan rata-rata kuadrat penyimpangan dari mean:

```math
\frac1{b-a}\int_a^b(f-\bar f)^2
=\operatorname{RMS}(f)^2-\bar f^2.
```

Rumus ini diperoleh dari pengembangan kuadrat, linearitas integral, dan definisi $\bar f$.

Contoh $f(x)=x^2$ pada $[0,2]$: mean $4/3$, RMS $\sqrt{(1/2)(32/5)}=4/\sqrt5$, dan rata-rata kuadrat penyimpangannya $16/5-16/9=64/45$. Secara numerik RMS memberi ukuran besaran ketika tanda atau variasi fungsi penting.

Untuk gelombang $u(t)=A\sin t$ pada $[0,\pi]$, $A\gt 0$, mean $2A/\pi$ dari integral sinus. Dari identitas $\sin^2 t=(1-\cos(2t))/2$ dan integral kosinus (serta skala partisi), $\int_0^\pi\sin^2t\,dt=\pi/2$, sehingga RMS $A/\sqrt2$. Rasio RMS terhadap mean, disebut *form factor* pada konteks pengukuran gelombang ini, adalah $\pi/(2\sqrt2)\approx1.111$. Untuk interval satu periode penuh, mean sinus bertanda nol; jangan membagi dengan nol. Penggunaan *form factor* saat gelombang bertanda berganti lazim menggunakan mean nilai mutlak.

Hasil ini ialah fakta matematis tentang model gelombang sinus yang diberikan, bukan pernyataan bahwa setiap pengukuran fisik nyata mempunyai gelombang sinus.

**Rujukan:** R4, Bab 13 soal 37–39 hlm. 280–281 dan Lampiran soal 5 hlm. 284; R3 Bab XIX hlm. 224–226 tentang quadratic mean/RMS; R7 VIII §1 memberikan konteks akumulasi dari jumlah.

## 9.1 D.3 — Luas bertanda, luas geometris dan daerah terbatas kurva

### Luas negatif bukan luas benda yang negatif

Untuk fungsi kontinu $f$ pada $[a,b]$, integral tertentu memuat kontribusi bertanda. Daerah di atas sumbu horizontal memberi kontribusi nonnegatif, daerah di bawah memberi kontribusi nonpositif. Luas geometris antara grafik dan sumbu horizontal adalah

```math
A=\int_a^b|f(x)|\,dx.
```

Bila fungsi tidak berubah tanda, ini sama dengan nilai mutlak integralnya. Bila fungsi berubah tanda, integral bertanda dapat membatalkan sebagian atau seluruh luas sebenarnya.

Contoh $f(x)=x-1$ pada $[0,3]$. Nolnya di 1. Integral bertanda dari linearitas adalah $\int_0^3 x-\int_0^3 1=9/2-3=3/2$.

Untuk luas geometris, pecah di 1:

```math
\begin{aligned}
A&=\int_0^1(1-x)\,dx+\int_1^3(x-1)\,dx\\
&=(1-\tfrac12)+(4-2)=\frac52.
\end{aligned}
```

Luas bertanda $3/2$ bukan $5/2$; bagian kiri telah mengurangi hasil sebesar $1/2$.

### Luas antara dua grafik

Untuk fungsi kontinu $f,g$ dengan domain bersama memuat $[a,b]$, pada setiap $x$ jarak vertikal antara grafik adalah $|f(x)-g(x)|$. Luas daerah yang terletak di antara kedua grafik pada selang adalah

```math
A=\int_a^b|f(x)-g(x)|\,dx.
```

Jika $f\ge g$ pada seluruh selang, cukup $\int(f-g)$. Pembuktian melalui jumlah luas strip: trapesium/rectangular bounds pada tiap selang memberi batas bawah dan atas untuk tinggi $f-g$, dan karena tinggi kontinu, limit keduanya adalah integral. Jika kedua fungsi dapat negatif, tinggi selisih tetap positif, sehingga posisi relatif terhadap sumbu tidak relevan.

Untuk mencari daerah tertutup hanya oleh dua kurva, selesaikan dahulu $f(x)=g(x)$, identifikasi kurva atas pada setiap sela akar, pecah integral di perpotongan bila diperlukan. Persilangan harus ditemukan dalam domain bersama. Solusi yang muncul setelah menguadratkan atau membatalkan faktor perlu dicek pada persamaan semula.

### Contoh daerah dua parabola

Ambil $f(x)=4-x^2$ dan $g(x)=x^2$. Perpotongannya $(\pm\sqrt2,2)$, karena $4-x^2=x^2$. Pada $[-\sqrt2,\sqrt2]$, $f\ge g$.

```math
\begin{aligned}
A&=\int_{-\sqrt2}^{\sqrt2}(4-2x^2)\,dx\\
&=2\left(4\sqrt2-\frac{2(\sqrt2)^3}{3}\right)\\
&=\frac{16\sqrt2}{3}.
\end{aligned}
```

Kita memakai integral simetris fungsi genap, linearitas dan rumus pangkat yang terbukti melalui jumlah. Tidak perlu antiturunan.

Contoh beberapa tanda: $f(x)=x^2$, $g(x)=2x$ pada $[0,3]$. Titik temu 0 dan 2. Di $(0,2)$ garis di atas parabola; di $(2,3)$ parabola di atas garis. Maka

```math
A=\int_0^2(2x-x^2)\,dx+\int_2^3(x^2-2x)\,dx
=\frac43+\frac43=\frac83.
```

Jika hanya mengintegralkan $2x-x^2$ pada seluruh $[0,3]$, hasil nol karena pembatalan, padahal daerah yang dibatasi kedua grafik memiliki luas positif.

### Kurva dan tali busur

Untuk parabola $f(x)=kx^2$ dengan $k\gt 0$, ambil dua absis $a\lt b$. Persamaan tali busur melalui kedua titik grafik adalah $L(x)=k(a+b)x-kab$. Selisihnya

```math
L(x)-f(x)=k(x-a)(b-x)\ge0
```

pada $[a,b]$. Geser $x=a+t$, $0\le t\le d=b-a$. Integral luas segmen parabolik:

```math
\begin{aligned}
A&=k\int_0^d t(d-t)\,dt\\
&=k\left(d\cdot\frac{d^2}{2}-\frac{d^3}{3}\right)
=\frac{k(b-a)^3}{6}.
\end{aligned}
```

R7 membahas perhitungan luas segmen parabola melalui latihan ini sebagai pengembangan integral langsung.

### Luas elips melalui skala

Elips $x^2/A^2+y^2/B^2=1$ dengan $A,B\gt 0$ memiliki tinggi vertikal $2B\sqrt{1-(x/A)^2}$ untuk $|x|\le A$. Karena transformasi skala partisi,

```math
\int_{-A}^{A}2B\sqrt{1-(x/A)^2}\,dx
=AB\int_{-1}^{1}2\sqrt{1-u^2}\,du.
```

Integral terakhir adalah luas lingkaran satuan, yaitu $\pi$ dari definisi geometris/hasil geometri yang telah dipelajari. Jadi luas elips $\pi AB$. Kita tidak perlu antiturunan akar lingkaran untuk membuktikan hubungan elips–lingkaran ini.

### Daerah invers dan ketaksamaan Young

Anggap $f$ kontinu meningkat ketat dari $[u,v]$ ke $[a,b]$ dengan $a=f(u)$, $b=f(v)$, dan $g=f^{-1}$. Invers kontinu serta meningkat ketat. Kedua fungsi integrabel.

Rumus area invers:

```math
\int_u^v f(x)\,dx+\int_a^b g(y)\,dy=vb-ua.
```

Bukti Darboux: pilih partisi $x_i$ dari $[u,v]$ dan buat partisi $y_i=f(x_i)$ dari $[a,b]$. Karena kedua fungsi meningkat,

```math
\begin{aligned}
U(f,P_x)+L(g,P_y)
&=\sum_i y_i(x_i-x_{i-1})+x_{i-1}(y_i-y_{i-1})\\
&=\sum_i(x_i y_i-x_{i-1}y_{i-1})\\
&=vb-ua.
\end{aligned}
```

Demikian pula $L(f,P_x)+U(g,P_y)=vb-ua$. Ambil partisi $P_x$ yang meshnya menuju nol; kontinuitas seragam $f$ memastikan mesh $P_y$ juga menuju nol. Teorema Riemann (atau kriteria Darboux) membuat kedua jumlah bawah/atas menuju integral masing-masing. Rumus terbukti.

Untuk $f(x)=x^2$ pada $[0,3]$, rumus dengan $g(y)=\sqrt{y}$ di $[0,9]$ memberi $\int_0^9\sqrt y\,dy=3\cdot9-\int_0^3 x^2\,dx=27-9=18$. Nilai ini dapat diverifikasi melalui rumus pangkat rasional pada bagian C. Ini adalah bukti lain, tidak mengasumsikan antiturunan.

Ketaksamaan Young (nama William Henry Young) berikut muncul sebagai konsekuensi area invers. Misalkan $f:[0,\infty)\to[0,\infty)$ kontinu, meningkat ketat, onto dan $f(0)=0$. Maka untuk $p,q\gt 0$,

```math
pq\le \int_0^p f(x)\,dx+\int_0^q f^{-1}(y)\,dy,
```

dengan kesamaan tepat ketika $q=f(p)$.

Tetapkan $r=f^{-1}(q)$ sehingga dari area invers, $\int_0^q f^{-1}=rq-\int_0^r f$. Selisih ruas kanan dari $pq$ adalah

```math
q(r-p)+\int_r^p f(x)\,dx.
```

Jika $p\ge r$, selisih ini sama dengan $\int_r^p[f(x)-q]\,dx\ge0$ karena $f(x)\ge f(r)=q$. Jika $p\lt r$, selisihnya $\int_p^r[q-f(x)]\,dx\ge0$. Monotonisitas ketat membuat integran positif di interior selang nontrivial, sehingga kesamaan tepat jika $p=r$.

Contoh $f(x)=x$ memberi $pq\le(p^2+q^2)/2$, kesamaan $p=q$. Ini bentuk sederhana ketaksamaan yang sudah dikenal dari $(p-q)^2\ge0$.

Jika $f$ tidak injektif, invers biasa tidak tersedia. Jangan memakai area invers atau Young dalam bentuk ini tanpa syarat yang menjamin invers.

### Model, unit, dan batas aplikasi

Jika $v(t)$ menunjukkan kecepatan **bertanda** satu dimensi dengan satuan m/s, $\int v(t)\,dt$ menghasilkan perpindahan dengan satuan meter, sedangkan $\int|v(t)|\,dt$ memberi total jarak dalam model gerak tersebut. Bila $v$ adalah laju aliran masuk dikurangi keluar, satuannya misalnya liter/menit; integral memberi volume bersih, bukan jumlah seluruh liter yang pernah melewati dua saluran.

Kita masih harus menjamin domain model. Misalnya integrasi $1/x$ melintasi nol tidak sah sebagai integral Riemann biasa, meskipun ada upaya mengimbangi area kiri dan kanan. Ketidakberhinggaan fungsi di dekat titik singular tidak hilang oleh pembatalan simbolis atau simetri. Integral tak wajar merupakan prosedur limit terpisah di Kalkulus II.

Luas polar dan volume dari penampang memerlukan definisi elemen geometri yang berbeda. R3 Bab XIX memperluas ide akumulasi menjadi sektor tipis dan volume irisan; R4 soal 24–25 serta Lampiran juga mengembangkan area polar dan panjang kurva. Bagian ini hanya menyelesaikan luas bertanda vertikal dan area antara grafik; aplikasi polar, volume dan panjang kurva disimpan untuk Kalkulus II agar kita tidak menyatakan rumus tanpa bukti yang sesuai.

**Rujukan:** R3 Bab XIX hlm. 210–226 (terutama hlm. 210–221 strip, batas, area dan rata-rata); R4 Bab 13 soal 8 hlm. 273–274, soal 17 hlm. 275, soal 21–22 hlm. 276; R7 VIII §1 hlm. 399–413, terutama area bertanda hlm. 404–405 dan segmen parabola hlm. 411. Contoh-contoh asli menggunakan integral hasil partisi sebelumnya.


## 9.1 D.4 — Estimasi berhingga, ukuran jaring dan galat

### Batas yang dapat diperiksa

Dalam integral, galat diskretisasi berarti perbedaan antara nilai integral ideal dan pendekatan menggunakan pembagian berhingga. Istilah *diskret* berasal dari Latin *discretus*, terpisah. Galat ini berbeda dari galat karena data atau model salah.

Jika $f$ integrabel, partisi $P$ memberi sertifikat

```math
L(f,P)\le I=\int_a^b f\le U(f,P).
```

Setiap jumlah Riemann $R$ pada partisi yang sama terletak dalam selang tersebut. Jadi $|R-I|\le U-L$. Bahkan bila $R$ tidak persis mudah dihitung, titik tengah $Q=(L+U)/2$ memiliki jaminan yang lebih baik:

```math
|Q-I|\le\frac{U-L}{2}.
```

Perlu dibedakan $Q$ sebagai titik tengah selang **nilai batas** dari aturan titik tengah jumlah Riemann, yang memakai nilai fungsi pada titik tengah setiap subinterval. Keduanya tidak identik pada fungsi umum.

### Fungsi monoton dan jaring

Jika $f$ monoton tidak menurun, maka supremum/infimum pada $[t_{i-1},t_i]$ adalah nilai ujung kanan/kiri (termasuk jika ada loncatan), sehingga

```math
U-L=\sum_i(f(t_i)-f(t_{i-1}))\Delta_i.
```

Karena semua selisih nilai nonnegatif dan $\Delta_i\le\|P\|$,

```math
U-L\le\|P\|\sum_i(f(t_i)-f(t_{i-1}))
=\|P\|(f(b)-f(a)).
```

Untuk fungsi tidak meningkat, ganti selisih dengan arah terbalik, sehingga batas menjadi $\|P\|(f(a)-f(b))$. Secara ringkas batas $\|P\||f(b)-f(a)|$. Pada partisi seragam, ketaksamaan ini menjadi kesamaan.

Contoh: estimasi $\int_0^2 x^2\,dx$ menggunakan lima subinterval sama panjang. $\Delta=2/5$. Jumlah bawah/atas:

```math
L=(2/5)^3(0^2+1^2+2^2+3^2+4^2)=\frac{48}{25},
\qquad
U=(2/5)^3(1^2+2^2+3^2+4^2+5^2)=\frac{88}{25}.
```

Integral tepat $8/3$ berada di antara keduanya. Celah $8/5$ sama dengan $\Delta(f(2)-f(0))=(2/5)\cdot4$. Titik tengah batas $Q=68/25=2.72$, galat sebenarnya $|68/25-8/3|=4/75$, jauh lebih kecil dari batas atas galat $4/5$.

Untuk jaminan umum $U-L\le0.01$, cukup pilih partisi seragam dengan $n\ge 800$ sebab $\Delta\cdot4=(2/n)4=8/n$. Untuk syarat ketat $U-L\lt 0.01$, pilih $n\gt 800$. Batas ini memastikan, bukan menebak, ketelitian yang diminta.

### Fungsi Lipschitz dan kontinu seragam

Jika $f$ Lipschitz dengan konstanta $K\ge0$ pada $[a,b]$, maka osilasi pada subinterval ke-$i$ tidak lebih dari $K\Delta_i$. Karena itu

```math
\begin{aligned}
U-L&\le K\sum_i\Delta_i^2\\
&\le K\|P\|\sum_i\Delta_i=K\|P\|(b-a).
\end{aligned}
```

Jika turunan $f'$ ada dan terbatas mutlak oleh $K$ pada interior yang relevan serta $f$ kontinu di ujung, MVT memberi syarat Lipschitz tersebut.

Contoh $f(x)=3x^2+1$ pada $[0,2]$: $|f'|=|6x|\le12$. Jika memakai partisi seragam dengan $n$ bagian, celah paling besar $12(2/n)2=48/n$. Untuk jaminan galat kurang dari 0.1 pada jumlah Riemann sembarang, cukup $n\gt 480$.

Batas fungsi monoton pada kasus sama lebih tajam karena $f(2)-f(0)=12$ memberi $24/n$; cukup $n\gt 240$. Ini menunjukkan pilihan sertifikat berdasarkan struktur fungsi dapat mengurangi jumlah sampel.

Jika fungsi hanya kontinu, bukan Lipschitz, kontinuitas seragam tetap memberi kendali osilasi. Untuk toleransi integral $\varepsilon\gt 0$, pilih delta agar jarak masukan kurang dari delta menyebabkan galat fungsi kurang dari $\varepsilon/[2(b-a)]$. Bila mesh kurang dari delta, osilasi pada setiap subinterval paling besar $\varepsilon/[2(b-a)]$. Maka celah Darboux paling besar $\varepsilon/2$. Batas ini menjamin keterpaduan jumlah seluruh subinterval, meskipun turunan tidak ada.

Secara umum kita bisa menulis modulus kontinuitas $\omega(h)=\sup\{|f(x)-f(y)|:x,y\in[a,b], |x-y|\le h\}$. Untuk fungsi kontinu pada selang kompak, $\omega(h)\to0$ saat $h\downarrow0$. Maka $U-L\le(b-a)\omega(\|P\|)$. Ini menggambarkan laju penyempitan pita batas.

### Sensitivitas terhadap pemilihan partisi dan tanda

Fungsi $f(x)=x$ pada $[0,2]$. Ambil partisi tak seragam $P=\{0,0.2,2\}$. Nilai bawah $L=0(0.2)+0.2(1.8)=0.36$; nilai atas $U=0.2(0.2)+2(1.8)=3.64$. Integral tepat 2. Celah 3.28 masih besar.

Jika kita menyisipkan banyak titik hanya di $[0,0.2]$, subinterval lebar 1.8 tetap ada dan menyumbang celah $1.8\cdot1.8=3.24$. Menambah jumlah subinterval saja tidak menjamin ketelitian. Ukuran jaring harus mengecil atau, untuk tujuan komputasi khusus, osilasi kali panjang tiap subinterval harus dikendalikan.

Pada fungsi kontinu yang bervariasi lebih tajam di daerah tertentu, partisi adaptif bisa lebih efisien: perhalus subinterval yang menyumbang celah terbesar. Tetapi harus ada sertifikat keseluruhan melalui jumlah celah, bukan hanya melihat dua perkiraan berturut-turut yang kebetulan dekat.

### Ketidakpastian data berbeda dari diskretisasi

Jika sampel pengukuran $\tilde f_i$ pada titik $\xi_i$ mempunyai galat diketahui $|\tilde f_i-f(\xi_i)|\le\eta$, maka

```math
\left|\sum_i\tilde f_i\Delta_i-\sum_i f(\xi_i)\Delta_i\right|
\le\eta\sum_i\Delta_i=\eta(b-a).
```

Dengan batas diskretisasi $D=U(f,P)-L(f,P)$, kita memperoleh

```math
\left|\sum_i\tilde f_i\Delta_i-\int_a^b f\right|
\le \eta(b-a)+D.
```

Contoh laju aliran pada selang waktu 10 detik: sampel memiliki galat maksimal 0.02 liter/detik, dan batas diskretisasi 0.15 liter. Total galat akumulasi paling banyak $0.02\cdot10+0.15=0.35$ liter. Menambah frekuensi sampel dapat memperkecil diskretisasi, tetapi tidak otomatis mengurangi batas galat sensornya.

Jika fungsi model sendiri berbeda dari fungsi nyata sebesar paling banyak $\zeta$ pada seluruh selang, urutan dan nilai mutlak integral memberi batas galat model $\zeta(b-a)$. Jika tidak ada batas yang sah atas perbedaan model, ketelitian komputasi saja tidak membuktikan akurasi pengukuran di dunia nyata.

### Catatan epistemologis: dari bukti ke angka

Courant–Robbins menekankan bahwa konsep integral didirikan dari limit jumlah; tidak cukup menganggap terlebih dahulu bahwa luas di bawah setiap kurva pasti ada, lalu memakai intuisi itu untuk membuktikan limit.

Karenanya, kita membedakan tiga pernyataan:

- Integral ada karena definisi dan teorema integrabilitas.
- Perkiraan angka tertentu mendapat batas galat dari jaring/osilasi yang diketahui.
- Model pengukuran tertentu benar-benar sesuai kenyataan merupakan soal asumsi, data dan pengujian, bukan hanya teorema kalkulus.

Batas galat berikutnya untuk metode trapezoid atau Simpson memerlukan regularitas tambahan dan analisis tersendiri. Di sini kita hanya mengklaim batas Darboux–Riemann yang telah dibuktikan.

**Rujukan:** R4, Bab 13 Lampiran hlm. 282–284 (kontrol jaring dan jumlah Riemann), soal 20 hlm. 275 (celah fungsi monoton); R3 Bab XIX hlm. 210–217 (pendekatan strip dan grid); R7, VIII Supplement **§2**, hlm. 464–465 (definisi integral berfondasi limit, kebutuhan komputasi numerik). Batas galat sensor dan model merupakan penerapan matematika yang disusun khusus untuk buku ini.


## Latihan rata-rata, ketaksamaan, luas dan estimasi


### A — Nilai rata-rata integral

1. Tentukan nilai rata-rata $f(x)=3x^2$ pada $[0,2]$, serta satu titik saksi.
2. Tentukan rata-rata $f(x)=2x-1$ pada $[-1,3]$.
3. Fungsi bernilai 1 untuk $0\le x\lt 1/4$ dan 5 untuk $1/4\le x\le1$. Temukan rata-rata dan tanyakan apakah dicapai.
4. Hitung nilai rata-rata berbobot $f(x)=x$ dengan $w(x)=x^2$ pada $[0,3]$.
5. Tentukan saksi weighted MVT bila $f(x)=x^2$, $w(x)=2$ pada $[1,3]$.
6. Jika $w\ge0$ integrabel dan $\int w=0$, apa yang dapat disimpulkan untuk setiap $f$ kontinu?
7. Dengan $f(x)=x$ dan $w(x)=5-12x$ pada $[0,1]$, apakah rata-rata berbobot terletak dalam jangkauan $f$?
8. Jika $f(t)=5+1/(1+t)$ pada $[0,\infty)$, tentukan limit rata-rata saat panjang selang menuju tak hingga tanpa antiturunan.

### B — Cauchy–Schwarz dan RMS

9. Buktikan Cauchy–Schwarz dengan kasus $C=\int g^2=0$ tidak dapat memakai pembagian oleh $C$.
10. Hitung kedua ruas Cauchy–Schwarz untuk $f(x)=x$, $g(x)=x^2$ di $[0,1]$.
11. Hitung kedua ruas bila $f=2g$, $g(x)=x$ di $[0,3]$.
12. Beri contoh kesamaan Cauchy–Schwarz jika $C\gt 0$ tetapi tidak ada skalar yang membuat $f=\lambda g$ di setiap titik.
13. Apakah faktor panjang interval bisa dihapus pada batas $(\int_a^b f)^2\le(b-a)\int_a^b f^2$?
14. Hitung RMS $f(x)=2x$ pada $[0,3]$ serta nilai rata-ratanya.
15. Hitung RMS fungsi konstan −4 pada $[2,7]$ dan bandingkan dengan mean.
16. Untuk $f(x)=x$ pada $[0,6]$, hitung rata-rata kuadrat penyimpangan dari mean.

### C — Area bertanda dan kurva

17. Tentukan integral bertanda dan luas geometris $f(x)=x-2$ pada $[0,5]$.
18. Tentukan luas daerah antara $f(x)=9-x^2$ dan $g(x)=0$.
19. Tentukan luas antara $f=x^2$, $g=3x$ pada $[0,4]$.
20. Cari luas segmen parabola $y=2x^2$ yang dibatasi tali busur antara absis 1 dan 4.
21. Tentukan luas elips $x^2/25+y^2/9=1$ melalui skala.
22. Dengan area invers untuk $f(x)=x^3$ pada $[0,2]$, hitung $\int_0^8\sqrt[3]{y}\,dy$.
23. Gunakan Young untuk $f(x)=x^2$ pada $[0,\infty)$, $p=1,q=4$.

### D — Galat dan jaring

24. Untuk $f=x^2$ pada $[0,3]$ dengan partisi seragam $n=6$, beri celah Darboux.
25. Untuk fungsi meningkat $f$ dengan $f(4)-f(0)=20$, berapa mesh cukup agar celah kurang dari 0.05?
26. Jika fungsi Lipschitz konstanta 7 pada $[1,6]$, tentukan mesh yang cukup agar galat jumlah Riemann sembarang kurang dari 0.01.
27. Jika jumlah bawah 4.72 dan atas 4.80, pilih estimasi tengah dan jaminan galat.
28. Untuk partisi yang mesh-nya tetap 0.8, apakah mengubah jumlah subinterval dari 5 ke 100 menjamin galat integral cepat menuju nol?
29. Sampel kecepatan selama 20 s memiliki galat maksimal 0.03 m/s; galat diskretisasi integral 0.2 m. Beri batas galat perpindahan.
30. Model debit berjarak paling besar 0.015 liter/s dari debit nyata selama 80 s, serta pendekatan integral model memiliki galat 0.4 liter. Beri batas total.
31. Jelaskan mengapa menghitung $\int_{-1}^1 dx/x$ sebagai nol karena fungsi ganjil tidak sah dalam integral Riemann biasa.

## Kunci latihan

1. Integral 8, rata-rata 4. Saksi $c=2/\sqrt3$ di selang.

2. Integral $\int_{-1}^3 2x-1=8-4=4$, panjang 4, rata-rata 1; saksi $c=1$.

3. Rata-rata $1/4+15/4=4$. Tidak pernah dicapai, kontinuitas gagal karena ada lompatan.

4. $W=\int_0^3 x^2=9$, pembilang $\int_0^3 x^3=81/4$, hasil $9/4$.

5. $W=4$, pembilang $2(27-1)/3=52/3$, rata-rata $13/3$, sehingga $c=\sqrt{13/3}\in[1,3]$.

6. Karena $f$ terbatas antara $m$ dan $M$, integral $fw$ diapit 0 dan 0. Maka $\int fw=0$, tetapi rata-rata berupa rasio tak terdefinisi.

7. Integral bobot $5-6=-1$, pembilang $5/2-4=-3/2$. Rasio $3/2$ di luar $[0,1]$; bobot berubah tanda.

8. Karena $f(t)\to5$, teorema rata-rata jangka panjang memastikan limit rata-rata 5.

9. Kuadrat $\int(f-\lambda g)^2=A-2\lambda B\ge0$ untuk setiap real lambda. Jika $B\ne0$, pilihan lambda besar bertanda sama memberi kontradiksi. Jadi $B=0$; ketaksamaan berlaku tanpa pembagian.

10. $A=1/3$, $C=1/5$, $B=1/4$. Maka $B^2=1/16$ dan $AC=1/15$.

11. $C=9$, $A=36$, $B=18$. Keduanya 324; kesamaan sesuai proporsionalitas.

12. Ambil $g=1$ di $[0,2]$ dan $f=1$ kecuali di 1, di mana $f=5$. $A=B=C=2$, kesamaan berlaku, tetapi tidak proporsional titik demi titik.

13. Tidak, fungsi konstan 1 pada $[0,3]$ menghasilkan 9 di kiri, 3 pada integral kuadrat; faktor panjang 3 diperlukan.

14. RMS $\sqrt{(1/3)\int_0^3 4x^2}=\sqrt{12}=2\sqrt3$. Mean $(1/3)\int_0^3 2x=3$.

15. RMS 4, mean −4. $|\bar f|=\operatorname{RMS}(f)$, sesuai kesamaan untuk fungsi konstan.

16. Mean 3, RMS kuadrat $(1/6)(216/3)=12$. Variasi kuadrat $12-9=3$.

17. Integral $(25/2)-10=5/2$. Luas $\int_0^2(2-x)+\int_2^5(x-2)=2+9/2=13/2$.

18. Perpotongan $\pm3$, fungsi nonnegatif di antaranya. Luas $2(27-27/3)=36$.

19. Perpotongan 0,3. Luas $\int_0^3(3x-x^2)+\int_3^4(x^2-3x)=9/2+11/6=19/3$.

20. Rumus segmen $k(b-a)^3/6=2\cdot27/6=9$.

21. Setengah sumbu 5 dan 3; luas $15\pi$.

22. $2\cdot8-\int_0^2 x^3=16-4=12$.

23. $pq=4$. Ruas kanan $\int_0^1 x^2+\int_0^4\sqrt y=1/3+16/3=17/3\gt 4$, ketat karena $q=4\ne f(p)=1$.

24. Lebar $1/2$, beda nilai ujung 9; celah $9/2$.

25. $U-L\le20\|P\|$, sehingga cukup $\|P\|\lt 0.0025$.

26. $U-L\le35\|P\|$. Cukup mesh kurang dari $1/3500$.

27. Estimasi 4.76 dengan galat mutlak paling besar 0.04.

28. Tidak, mesh yang tetap dapat menyisakan selang lebar berosilasi. Gunakan kendali mesh atau celah Darboux total.

29. $20\cdot0.03+0.2=0.8$ m.

30. Galat model $0.015\cdot80=1.2$ liter. Tambahkan galat integral 0.4, total paling besar 1.6 liter.

31. Fungsi tidak terdefinisi di nol dan tidak terbatas dekat nol; hipotesis integrabilitas Riemann biasa gagal. Simetri nilai formal bukan bukti adanya integral.

## 9.1 D.5 — Evaluasi integratif Bab 9

Kerjakan tanpa melihat kunci. Jangan memakai FTC atau antiturunan umum sebagai jalan pintas: gunakan hasil integral dasar yang telah dibuktikan dari partisi dan aturan Bab 9.

1. Tentukan $U,L$ untuk $f(x)=x^2$ pada partisi $P=\{0,1,2,4\}$ dan interval jaminan integral.
2. Beri contoh penyempurnaan partisi soal 1 dan cek bahwa celah menyusut.
3. Jika f konstan 7 pada $[-1,3]$, cari nilai integral tanpa batas limit.
4. Fungsi bernilai 1 pada rasional dan 2 pada irasional di $[0,3]$. Hitung integral bawah dan atas, tentukan integrabilitas.
5. Buktikan fungsi monoton tidak menurun pada selang tertutup terbatas integrabel.
6. Fungsi bernilai 4 pada satu titik dan nol di luar titik itu. Pada $[0,1]$, buktikan integral nol tanpa mengasumsikan kontinu.
7. Diketahui $f,g$ integrabel dengan $|f|\le2$, $|g|\le6$. Jika celah masing-masing 0.01 dan 0.03 pada partisi sama, beri batas celah produk.
8. Jika suatu fungsi kontinu di seluruh $[a,b]$, alasan teoretis apa menjamin Darboux integrabel?
9. Tulis definisi batas jumlah Riemann yang mengendalikan setiap pilihan tanda.
10. Mengapa fakta semua jumlah Riemann dari satu urutan partisi berujung kanan menuju 5 tidak membuktikan integral fungsi bernilai 5?
11. Hitung $\int_0^4 x^3\,dx$ melalui hasil power sums dan nilai batas galat selang Darboux pada jaring seragam $n$.
12. Hitung $\int_{-3}^2x^2\,dx$.
13. Hitung $\int_1^8 x^{1/3}\,dx$ melalui partisi geometri.
14. Hitung $\int_1^4 1/x\,dx$ dan beri alasan tidak boleh memakai $x^{p+1}/(p+1)$ secara formal.
15. Hitung $\lim_{n\to\infty}\sum_{j=1}^n 1/(3n+j)$.
16. Hitung rata-rata $f(x)=x^3$ pada $[0,4]$ dan satu titik saksi.
17. Hitung rata-rata berbobot $f(x)=x^2,w(x)=x$ pada $[1,2]$.
18. Buktikan weighted MVT jika $w\le0$, dan tangani $\int w=0$.
19. Buktikan Cauchy–Schwarz dengan jumlah Riemann berbobot $\sqrt{\Delta_i}$.
20. Untuk $f(x)=3x$ pada $[0,2]$, hitung RMS serta mean.
21. Hitung luas geometris dan integral bertanda $f(x)=x-3$ pada $[0,4]$.
22. Hitung luas daerah yang dibatasi parabola $y=x^2$ dan garis $y=4$.
23. Jika $f(x)=x^2$ pada $[0,5]$, gunakan rumus area invers untuk menghitung $\int_0^{25}\sqrt y\,dy$.
24. Beri estimasi titik tengah batas jika $L=15.4$ dan $U=15.7$, serta jaminan galat.
25. Jika $f$ monoton dengan perubahan nilai 12 pada selang panjang 3, tentukan banyak bagian seragam yang cukup agar celah Darboux kurang dari 0.03.
26. Jika $f$ Lipschitz konstanta 2 pada selang panjang 10, beri mesh yang cukup untuk galat Riemann kurang dari 0.001.
27. Kecepatan bertanda suatu benda −2 m/s selama 3 s, lalu 5 m/s selama 2 s. Hitung perpindahan dan jarak.
28. Sampel laju aliran selama 60 s berketelitian absolut 0.01 liter/s, celah Darboux model 0.05 liter, dan model diketahui meleset maksimal 0.002 liter/s dari debit sebenarnya sepanjang waktu. Beri batas total (gunakan ketiga batas secara konservatif).
29. Bisakah fungsi tak terbatas dekat titik interior dianggap integrabel Riemann biasa hanya karena jumlah bertanda tertentu terlihat konvergen?
30. Buktikan jika $f,g$ integrabel, $f\le g$, dan $g-f$ kontinu pada suatu titik interior dengan nilai positif, maka $\int f\lt \int g$.

## Pembahasan evaluasi integratif

1. Panjang 1,1,2. $L=0+1+4\cdot2=9$, $U=1+4+16\cdot2=37$. Integral berada di $[9,37]$.

2. Tambah titik 3. $L=0+1+4+9=14$, $U=1+4+9+16=30$; celah 16 dari sebelumnya 28.

3. Setiap jumlah bawah dan atas sama $7\cdot4=28$.

4. Semua selang nontrivial memuat keduanya, sehingga jumlah bawah 3 dan atas 6 untuk semua partisi. Integral bawah dan atas berbeda; tidak integrabel.

5. Ia terbatas oleh nilai ujung. Partisi seragam mesh $(b-a)/n$ memiliki celah $(b-a)[f(b)-f(a)]/n\to0$, sehingga kriteria Darboux berlaku.

6. Jumlah bawah nol. Dengan mengurung titik khusus dalam subinterval (atau dua subinterval) berjumlah panjang kurang dari $\varepsilon/4$, jumlah atas kurang dari epsilon. Maka integral nol.

7. $2(0.03)+6(0.01)=0.12$.

8. Kontinuitas seragam pada selang kompak: untuk setiap epsilon, pilih mesh kecil sehingga osilasi setiap subinterval tidak lebih dari $\varepsilon/[2(b-a)]$, maka celah Darboux kurang dari epsilon.

9. Ada bilangan $I$ sehingga $\forall\varepsilon\gt 0\exists\delta\gt 0$ dan untuk setiap partisi bertanda dengan mesh kurang dari delta berlaku $|\sum_i f(\xi_i)\Delta_i-I|\lt \varepsilon$.

10. Definisi mensyaratkan semua partisi/tanda yang cukup halus. Fungsi indikator rasional pada interval berujung rasional dapat memberi jumlah ujung kanan 1 pada seluruh partisi seragam, sementara tanda irasional memberi nol.

11. Nilai $4^4/4=64$; celah $4^4/n=256/n$.

12. Dari paritas dan aditivitas, $(27+8)/3=35/3$.

13. Rumus pangkat rasional: $[8^{4/3}-1]/(4/3)=(16-1)(3/4)=45/4$.

14. Nilainya $\ln4$ dari partisi geometri untuk $p=-1$; pembagi $p+1=0$ sehingga formula pangkat tak berlaku.

15. Jumlah Riemann dari $1/(3+x)$ pada $[0,1]$, limit $\ln(4/3)$.

16. Integral $64$, panjang 4, rata-rata 16, terjadi di $c=\sqrt[3]{16}$.

17. $W=(4-1)/2=3/2$; pembilang $(16-1)/4=15/4$; hasil $5/2$, saksi $c=\sqrt{5/2}$.

18. Terapkan kasus nonnegatif pada $-w$, kemudian ubah tanda kedua ruas kesamaan. Jika bobot total nol, urutan integral memberi pembilang nol dan setiap $c$ memenuhi kesamaan; rasio tidak terdefinisi.

19. Pilih $u_i=f(\xi_i)\sqrt{\Delta_i},v_i=g(\xi_i)\sqrt{\Delta_i}$. Cauchy–Schwarz hingga memberi batas untuk jumlah produk. Ketiga jumlah Riemann konvergen ketika mesh menuju nol karena produk/kuadrat integrabel; ambil limit.

20. RMS $\sqrt{(1/2)\int_0^2 9x^2}=\sqrt{12}=2\sqrt3$; mean $(1/2)\int_0^2 3x=3$.

21. Integral $8-12=-4$; luas $\int_0^3(3-x)+\int_3^4(x-3)=9/2+1/2=5$.

22. Perpotongan $x=\pm2$, tinggi $4-x^2$. Luas $2(8-8/3)=32/3$.

23. $5\cdot25-\int_0^5x^2=125-125/3=250/3$.

24. Estimasi 15.55, galat paling besar 0.15.

25. Celah $36/n$, sehingga $n\gt 1200$; ambil 1201.

26. Batas celah $20\|P\|$, ambil $\|P\|\lt 1/20000$.

27. Perpindahan $-2\cdot3+5\cdot2=4$ m; jarak $2\cdot3+5\cdot2=16$ m.

28. Galat sampel $0.01\cdot60=0.6$, diskretisasi 0.05, model $0.002\cdot60=0.12$. Jumlah batas 0.77 liter.

29. Tidak. Keterbatasan fungsi pada selang adalah syarat definisi Darboux/Riemann biasa yang dipakai. Integral tak wajar perlu limit terpisah dan tidak boleh disamakan dengan pilihan sampel tertentu.

30. Selisih nonnegatif integrabel melalui linearitas. Kontinuitas di titik positif memberi subinterval panjang positif dengan batas bawah positif, sehingga integral selisih positif. Linearitas memberi ketaksamaan ketat.


## Cek penguasaan

Anda siap maju ketika dapat membangun dua jumlah Darboux untuk sebuah partisi, membuktikan integrabilitas dengan celah, membedakan ukuran jaring dari jumlah subinterval, menjelaskan ekuivalensi tagged Riemann–Darboux, menghitung integral dasar dari limit, memakai urutan/linearitas/aditivitas dengan syarat, membuktikan tanda dan nilai rata-rata, menghitung luas nyata (bukan hanya area bertanda), serta menentukan jaminan galat yang sesuai. Model fisik memerlukan unit dan asumsi yang diperiksa secara terpisah dari komputasi integral.

## Catatan sumber

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 13 & Lampiran hlm. 253–284, khususnya soal 8, 13, 17, 20–23, 31–40 hlm. 273–281 dan Lampiran hlm. 282–284. Contoh area invers, Young, rata-rata, Cauchy–Schwarz dan batas mesh dibuktikan ulang secara orisinal.
- R3, Silvanus P. Thompson, *Calculus Made Easy*, revisi Martin Gardner, Bab XVII–XIX hlm. 191–226: konsep penjumlahan elemen, area, ordinat rata-rata dan RMS; hubungan antiturunan/FTC terpisah pada Bab 10, area polar dan volume pada Kalkulus II.
- R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, VIII §1 hlm. 399–413 dan VIII Supplement §2 hlm. 464–465: fondasi analitis integral, area bertanda dan estimasi sebagai limit. Nomor halaman adalah halaman cetak.
