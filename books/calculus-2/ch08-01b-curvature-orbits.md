# Bab 8.1 B — Kelengkungan kurva dan hukum orbit planet

Panjang busur mengukur seberapa jauh kita bergerak sepanjang kurva. Tetapi dua kurva dengan panjang yang sama dapat berbelok dengan sangat berbeda. Di sini kita mempelajari ukuran perubahan arah tersebut, lalu menerapkan kalkulus kurva pada matematika astronomi.

## 6. Kelengkungan bertanda dan besarnya kelengkungan

### Arah tangen per satuan panjang busur

Misalkan kurva bidang $\mathbf c(t)=(x(t),y(t))$ terdiferensialkan dua kali kontinu, dan reguler: $\mathbf c'(t)\ne0$.

Kecepatan skalar $v=\|\mathbf c'(t)\|$ positif, dan panjang busur memenuhi $ds/dt=v$. Tangen satuan ialah

```math
\mathbf T=\frac{\mathbf c'}v.
```

Secara lokal, ada sudut arah kontinu $\phi$ sehingga $\mathbf T=(\cos\phi,\sin\phi)$. Sudut ini bukan selalu sudut polar dari titik $\mathbf c$; ia menunjukkan arah gerak.

Normal kiri didefinisikan sebagai $\mathbf N=(-\sin\phi,\cos\phi)$. Kita memperoleh

```math
\frac{d\mathbf T}{ds}=\frac{d\phi}{ds}\mathbf N.
```

Kelengkungan bertanda adalah $\kappa_s=d\phi/ds$. Besar kelengkungan adalah $\kappa=\lvert\kappa_s\rvert=\|d\mathbf T/ds\|$.

Jika arah tangen berputar berlawanan arah jarum jam sepanjang perjalanan, $\kappa_s\gt 0$; arah sebaliknya memberi tanda negatif.

Kata *kurvatur* berasal dari Latin *curvatura*: kelengkungan. Istilahnya mengukur perubahan arah per panjang, bukan perubahan posisi per waktu. Satuan kelengkungan adalah kebalikan panjang.

### Bukti rumus parameter

Karena $\mathbf c'=v\mathbf T$, diferensiasi memberi

```math
\mathbf c''=v'\mathbf T+v^2\kappa_s\mathbf N.
```

Ambil determinan terhadap $\mathbf c'$:

```math
\det(\mathbf c',\mathbf c'')=v^3\kappa_s,
```

sebab $\det(\mathbf T,\mathbf N)=1$ dan $\det(\mathbf T,\mathbf T)=0$. Maka

```math
\boxed{\kappa_s=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}}},\qquad
\kappa=\lvert\kappa_s\rvert.
```

Dalam ruang tiga dimensi, besar kelengkungan kurva reguler ialah

```math
\kappa=\frac{\|\mathbf c'\times\mathbf c''\|}{\|\mathbf c'\|^3}.
```

Buktinya memakai dekomposisi $\mathbf c''$ menjadi komponen sejajar dan tegak lurus $\mathbf T$. Hasil kali silang dengan $\mathbf c'$ menghapus komponen sejajar. Tanda kiri/kanan tunggal tidak tersedia secara alami di tiga dimensi tanpa pilihan bidang berorientasi.

Bila parameter dibalik, tangen dan arah perubahan sudut ikut menyesuaikan; tanda kelengkungan bidang berbalik, sedangkan besar kelengkungan tetap. Untuk perubahan parameter reguler yang mempertahankan orientasi, keduanya tetap.

### Grafik fungsi

Untuk $y=f(x)$, arah $x$ meningkat dan parameter $t=x$, sehingga

```math
\kappa_s=\frac{f''(x)}{(1+f'(x)^2)^{3/2}}.
```

Contoh: pada parabola $y=2x^2$, $f''=4$. Pada titik $x=0$, kelengkungan bernilai $4$; pada $x=1$, nilainya $4/17^{3/2}$. Turunan kedua sama pada kedua titik, tetapi kurva semakin landai dalam perubahan sudut per satuan panjang seiring membesarnya kemiringan.

Kelengkungan tidak sama dengan turunan kedua. Untuk grafik, tanda keduanya sama bila arah parameter $x$ meningkat; besar keduanya berbeda.

### Titik vertikal dan nonreguler

Jika tangen vertikal, rumus grafik $y=f(x)$ mungkin tidak tersedia. Gunakan parameter reguler atau grafik $x=g(y)$ dengan orientasi yang diperhatikan.

Contoh $\mathbf c(t)=(t^2,t)$ memiliki $\mathbf c'(0)=(0,1)$, reguler, dan kelengkungan bertanda $-2$. Tidak ada singularitas kelengkungan di titik vertikal ini.

Sebaliknya, kurva $\mathbf c(t)=(t^2,t^3)$ memiliki $\mathbf c'(0)=0$. Di sana rumus parameter memiliki penyebut nol. Untuk $t\ne0$, besar kelengkungannya adalah

```math
\kappa(t)=\frac{6}{\lvert t\rvert(4+9t^2)^{3/2}}.
```

Nilai ini divergen saat $t\to0$. Titik cusp, yaitu ujung tajam tempat arah lintasan berubah, tidak boleh diperlakukan sebagai titik reguler.

Kelengkungan nol pada sebuah titik tidak membuktikan bahwa suatu lingkungan di sekitarnya adalah garis lurus. Pada $y=x^4$, $\kappa(0)=0$ tetapi tanda kelengkungan tidak berganti. Pada $y=x^3$, tanda berganti di nol. Inilah perbedaan kelengkungan nol dan titik belok.

## 7. Lingkaran oskulasi dan pusat kelengkungan

Kata *oskulasi* berasal dari Latin *osculari*, mencium. Lingkaran oskulasi menyentuh kurva dan meniru perilakunya sampai orde kedua pada titik reguler dengan $\kappa\ne0$.

Ambil koordinat busur lokal $s$ dengan titik yang dibahas pada $s=0$. Ekspansi Taylor orde kedua memberi

```math
\mathbf c(s)=\mathbf c(0)+s\mathbf T(0)
+\frac{s^2}{2}\kappa_s(0)\mathbf N(0)+o(s^2).
```

Lingkaran beradius $R\gt 0$ mempunyai besar kelengkungan konstan $1/R$. Agar lingkaran mempunyai posisi, tangen, dan turunan kedua yang sama pada panjang busur lokal, kita perlu memilih

```math
R=\frac1{\lvert\kappa_s(0)\rvert},\qquad
\mathbf C=\mathbf c(0)+\frac{\mathbf N(0)}{\kappa_s(0)}.
```

Di sini $\mathbf C$ adalah pusat kelengkungan. Tanda kelengkungan menentukan sisi pusat terhadap tangen.

Persamaan kedua dapat diverifikasi menggunakan lingkaran berpusat pada $\mathbf C$, berawal di $\mathbf c(0)$, dan bergerak dengan tangen $\mathbf T(0)$ serta kelengkungan bertanda yang sama. Lingkaran dan kurva memiliki ekspansi Taylor hingga orde dua yang identik. Ini tidak berarti keduanya berimpit pada seluruh lingkungan.

Untuk grafik $y=f(x)$ dengan arah $x$ meningkat,

```math
\mathbf N=\frac{(-f',1)}{\sqrt{1+f'^2}}.
```

Maka, jika $f''(x)\ne0$,

```math
\begin{aligned}
C_x&=x-\frac{f'(x)(1+f'(x)^2)}{f''(x)},\\
C_y&=f(x)+\frac{1+f'(x)^2}{f''(x)}.
\end{aligned}
```

Untuk $y=2x^2$ pada $x=0$, pusatnya $(0,1/4)$, dengan radius $1/4$.

Jika kelengkungan nol, radius formal menuju tak hingga; tidak ada lingkaran oskulasi beradius berhingga yang memenuhi kontak orde kedua tersebut. Garis tangen meniru posisi, arah, dan turunan kedua terhadap panjang busur pada titik itu.

### Contoh: elips

Parameterisasi $\mathbf c(t)=(a\cos t,b\sin t)$, $a,b\gt 0$, memberi pembilang determinan $ab$. Maka

```math
\kappa(t)=\frac{ab}{(a^2\sin^2t+b^2\cos^2t)^{3/2}}.
```

Pada ujung sumbu $x$, yaitu $t=0$, radius kelengkungan $b^2/a$. Pusatnya $(a-b^2/a,0)$. Pada ujung sumbu $y$, radius $a^2/b$.

Untuk lingkaran $a=b$, radius kelengkungan menjadi radius lingkaran dan pusat lokal adalah pusat lingkaran di setiap titik.

## 8. Kurva khusus: catenary, tractrix, cycloid dan astroid

### Catenary

Catenary berasal dari Latin *catena*, rantai. Kurva ideal rantai homogen yang menggantung bebas dalam gravitasi memiliki bentuk hiperbolik. Dalam koordinat yang sesuai, tulis $y=a\cosh(x/a)$, $a\gt 0$.

```math
y'=\sinh(x/a),\qquad y''=\frac1a\cosh(x/a).
```

Karena $1+\sinh^2u=\cosh^2u$, panjang busur dari $0$ ke $x\ge0$ adalah $a\sinh(x/a)$. Untuk sembarang $u\lt v$, panjangnya $a(\sinh(v/a)-\sinh(u/a))$.

Kelengkungan:

```math
\kappa(x)=\frac1{a\cosh^2(x/a)}.
```

Di titik terendah $(0,a)$, radius kelengkungan $a$, sehingga pusatnya $(0,2a)$.

Grafik ini tidak sama dengan parabola meskipun keduanya menyerupai bentuk U di dekat puncak. Parabola $y=a+x^2/(2a)$ adalah pendekatan Taylor orde dua pada titik rendah; kurva berbeda di luar orde tersebut.

### Tractrix

Nama *tractrix* berkaitan dengan Latin *trahere*, menarik. Secara geometris, kurva ini memiliki sifat berikut: ruas tangen dari titik kurva ke garis acuan mendatar mempunyai panjang tetap $a\gt 0$.

Salah satu cabangnya dapat ditulis

```math
x=a(t-\tanh t),\qquad y=a\operatorname{sech}t,\qquad t\gt 0,
```

dengan $\operatorname{sech}t=1/\cosh t$. Diferensiasi:

```math
x'=a\tanh^2t,\qquad y'=-a\operatorname{sech}t\tanh t.
```

Kecepatan $v=a\tanh t$ karena $\tanh^2t+\operatorname{sech}^2t=1$ dan $t\gt 0$.

Vektor tangen satuan $\mathbf T=(\tanh t,-\operatorname{sech}t)$. Untuk mencapai sumbu $x$, bergerak sejauh $a$ sepanjang tangen: komponen vertikal turun sebanyak $a\operatorname{sech}t=y$. Itulah sifat panjang tangen tetap.

Panjang busur dari $u$ ke $v$, $0\lt u\lt v$, adalah $a\ln(\cosh v/\cosh u)$. Kelengkungan bertanda dapat diperoleh dari $\det(\mathbf T,\mathbf T')/v$ (penyebut di sini kecepatan skalar):

```math
\kappa_s(t)=\frac1{a\sinh t}.
```

Titik ujung $t=0$ nonreguler; jangan memberikan nilai kelengkungan berhingga di sana.

### Cycloid

Cycloid berasal dari Yunani *kyklos*, lingkaran. Kurva ini merupakan jejak satu titik pada lingkaran yang menggelinding tanpa slip pada garis mendatar.

Untuk radius $a\gt 0$, satu lengkungan adalah

```math
x=a(t-\sin t),\qquad y=a(1-\cos t),\qquad 0\le t\le2\pi.
```

Kecepatan $2a\sin(t/2)$ pada interval terbuka ini. Panjang lengkung:

```math
L=2a\int_0^{2\pi}\sin(t/2)\,dt=8a.
```

Determinannya bernilai $-2a^2\sin^2(t/2)$, sehingga

```math
\kappa_s(t)=-\frac1{4a\sin(t/2)},\qquad 0\lt t\lt 2\pi.
```

Radius kelengkungan $4a\sin(t/2)$, dan pada bagian tertinggi $t=\pi$ radiusnya $4a$. Titik-titik ujung merupakan cusp dengan parameter tidak reguler.

Untuk satu lengkungan, luas di bawahnya diperoleh dari $\int y\,dx$:

```math
A=a^2\int_0^{2\pi}(1-\cos t)^2\,dt=3\pi a^2.
```

Integral luas ini sah karena $x$ tidak menurun sepanjang lengkungan tunggal.

### Astroid

Astroid berasal dari Yunani *astron*, bintang, karena bentuk empat cusp-nya. Parameterisasi

```math
x=a\cos^3t,\qquad y=a\sin^3t,\qquad a\gt 0.
```

Pada kuadran pertama, $0\lt t\lt \pi/2$, kecepatan $3a\sin t\cos t$. Panjang busur kuadran pertama $3a/2$, sehingga panjang keseluruhan $6a$.

Kelengkungan bertanda pada kuadran pertama ialah

```math
\kappa_s(t)=-\frac1{3a\sin t\cos t}.
```

Tanda negatif di sini muncul dari arah belok lokal di bagian sisi cekung ke dalam, bukan dari arah keliling keseluruhan. Pada semua bagian reguler, besar kelengkungan $1/(3a\lvert\sin t\cos t\rvert)$.

Kecepatan nol di empat cusp. Panjang setiap potongan masih dapat dihitung melalui limit, walau kelengkungan tidak terdefinisi di cusp.

Luas dalam astroid adalah empat kali luas kuadran pertama. Karena $x$ menurun pada kuadran pertama,

```math
A=4\int_0^{\pi/2} y(-x')\,dt
=12a^2\int_0^{\pi/2}\sin^4t\cos^2t\,dt
=\frac{3\pi a^2}{8}.
```

Nilai integral trig berasal dari selisih integral $\sin^4t$ dan $\sin^6t$ melalui rekurensi Wallis.

### Spiral logaritmik dan kurva grafik lain

Untuk spiral polar $r(\theta)=c e^{k\theta}$, $c\gt 0$, $k$ real, tulis $\mathbf c=r\mathbf e_r$. Turunan terhadap $\theta$ memberi $\mathbf c'=r(k\mathbf e_r+\mathbf e_\theta)$ dan $\mathbf c''=r((k^2-1)\mathbf e_r+2k\mathbf e_\theta)$.

Kecepatan $r\sqrt{1+k^2}$, determinan $r^2(1+k^2)$. Oleh karena itu

```math
\kappa=\frac1{r\sqrt{1+k^2}}.
```

Panjang busur antara $\alpha$ dan $\beta$ dengan $\alpha\lt \beta$ adalah

```math
L=\begin{cases}
\frac{c\sqrt{1+k^2}}k(e^{k\beta}-e^{k\alpha}), & k\ne0,\\
c(\beta-\alpha), & k=0.
\end{cases}
```

Sebagai contoh lain, hiperbola $y=b\sqrt{1+x^2/a^2}$, $a,b\gt 0$, mempunyai $f'(0)=0$ dan $f''(0)=b/a^2$. Radius kelengkungan di puncak atas adalah $a^2/b$. Untuk grafik $y=\ln\sin x$, $0\lt x\lt \pi$, kelengkungan bertanda $-\sin x$ karena $f'=\cot x$, $f''=-\csc^2x$, dan $\sin x\gt 0$. Panjang antara dua titik interior dapat dihitung dari $\int\csc x\,dx=\ln\tan(x/2)+C$; mendekati ujung nol atau $\pi$, panjang divergen. Ini memperlihatkan bahwa kelengkungan yang mendekati nol tidak menjamin panjang berhingga.

## 9. Gerak planet dan hukum luas Kepler

Kita beralih ke model matematika astronomi ideal: sebuah benda kecil bergerak di sekitar pusat gravitasi tetap. Kita abaikan gangguan benda lain, gerak pusat, dan koreksi relativistik. Hukum yang kita buktikan dalam model ini tidak menyatakan seluruh sistem astronomi nyata adalah persis sama.

Misalkan posisi bidang $\mathbf c(t)=(x(t),y(t))$ adalah kurva $C^2$, dengan $r(t)=\|\mathbf c(t)\|\gt 0$. Notasi polar lokal:

```math
\mathbf c(t)=r(t)\mathbf e_r(\theta(t)),\qquad
\mathbf e_r(\theta)=(\cos\theta,\sin\theta).
```

Landasan penting ialah sudut dapat diangkat menjadi fungsi kontinu sepanjang interval waktu walau benda melampaui $2\pi$. Vektor tangensial polar $\mathbf e_\theta=(-\sin\theta,\cos\theta)$.

### Luas berorientasi

Untuk selang waktu, definisikan luas sapuan berorientasi

```math
A(t)=\frac12\int_{t_0}^{t}\det(\mathbf c(u),\mathbf c'(u))\,du.
```

Jika sudut monoton dan sapuan tidak berulang, ini sesuai dengan luas sektor bertanda; rumus polar memberi

```math
A(t)=\frac12\int_{\theta(t_0)}^{\theta(t)}r(\theta)^2\,d\theta.
```

Bila lintasan berulang, luas berorientasi menghitung sapuan berulang; bukan luas gabungan himpunan yang hanya dihitung sekali.

Diferensiasi posisi:

```math
\mathbf c'=r'\mathbf e_r+r\theta'\mathbf e_\theta.
```

Maka determinan $\det(\mathbf c,\mathbf c')=r^2\theta'$. Laju luas

```math
A'(t)=\frac12r^2\theta'.
```

Besaran $M=r^2\theta'$ disebut momentum sudut per satuan massa terhadap pusat pada model bidang. Satuannya panjang kuadrat per waktu.

### Hukum luas jika dan hanya jika percepatan sentral

Percepatan sentral berarti $\mathbf c''$ sejajar garis posisi $\mathbf c$. Arah dapat masuk, keluar, atau nol. Gravitasi Newton mengambil arah masuk.

Diferensiasi determinan:

```math
2A''=\det(\mathbf c',\mathbf c')+\det(\mathbf c,\mathbf c'')
=\det(\mathbf c,\mathbf c'').
```

Karena $\mathbf c\ne0$, determinan terakhir nol jika dan hanya jika percepatan sejajar posisi. Maka

```math
\boxed{A' \text{ konstan}\ \Longleftrightarrow\
\mathbf c''\text{ sentral}.}
```

Ini hukum luas Kepler: luas berorientasi yang sama disapu dalam selang waktu yang sama.

Jika $M\ne0$, maka $\theta'=M/r^2$ selalu memiliki tanda tetap dan tidak nol. Besar laju luas $|M|/2$. Jika $M=0$, sudut tetap pada setiap interval tanpa tumbukan ke pusat dan gerak radial menyapu luas nol. Kasus radial memenuhi hukum luas tetapi tidak menggambarkan orbit elips periodik.

## 10. Hukum kuadrat terbalik dan orbit konik

Hukum gravitasi model ideal adalah

```math
\mathbf c''=-\frac{\mu}{r^2}\mathbf e_r,\qquad \mu\gt 0.
```

Parameter $\mu$ menyatakan kekuatan gravitasi pusat dalam model; dimensinya panjang kubik per waktu kuadrat. Karena gaya sentral, $M=r^2\theta'$ konstan. Untuk derivasi bentuk orbit, asumsikan $M\ne0$.

Kita dapat menggunakan sudut sebagai variabel karena $\theta'$ tidak nol. Misalkan $u(\theta)=1/r$. Tanda prima pada $u$ berikut berarti turunan terhadap $\theta$, bukan terhadap waktu.

Dari aturan rantai,

```math
\frac{dr}{dt}=-\frac{u'}{u^2}\theta'=-M u',
\qquad
\frac{d^2r}{dt^2}=-M^2u^2u''.
```

Percepatan polar memiliki bentuk

```math
\mathbf c''=(r''-r\theta'^2)\mathbf e_r+(2r'\theta'+r\theta'')\mathbf e_\theta.
```

Komponen tangensial nol karena turunan $r^2\theta'$ nol. Komponen radial menjadi

```math
r''-r\theta'^2=-M^2u^2(u''+u).
```

Samakan dengan $-\mu u^2$. Karena $u\gt 0$, kita dapat membagi dengan $u^2$ dan memperoleh persamaan linear sederhana

```math
u''+u=\frac{\mu}{M^2}.
```

Solusinya

```math
u(\theta)=\frac{\mu}{M^2}+C\cos\theta+D\sin\theta.
```

Kita dapat memverifikasi bentuk ini secara langsung. Untuk kelengkapan, setiap solusi selisih homogen dengan nilai awal nol dan turunan awal nol mempunyai energi $u'^2+u^2$ konstan nol; jadi bentuk dua konstanta memang mencakup semua solusi.

Gabungkan sinus dan kosinus menjadi amplitudo dan fase. Dengan rotasi pilihan sumbu polar, diperoleh

```math
\boxed{r(\theta)=\frac{p}{1+e\cos(\theta-\theta_0)}},\qquad
p=\frac{M^2}{\mu}\gt 0,\quad e\ge0.
```

Kuantitas $e$ adalah eksentrisitas, yaitu parameter yang mengukur penyimpangan bentuk konik dari lingkaran. Pada koordinat polar dengan satu fokus sebagai pusat, ini persis bentuk konik yang telah kita pelajari.

- $e=0$: lingkaran.
- $0\lt e\lt 1$: elips.
- $e=1$: parabola.
- $e\gt 1$: cabang hiperbola, pada bagian sudut dengan penyebut positif.

Kita tidak mengizinkan radius negatif dalam derivasi ini: $r$ adalah norma posisi. Titik dengan penyebut nol merupakan batas menuju jarak tak hingga, bukan titik pada lintasan beradius hingga.

### Bentuk lintasan versus waktunya

Rumus $r(\theta)$ menjelaskan bentuk geometris orbit, bukan waktu eksplisit sebagai fungsi posisi. Untuk waktu, hukum luas memberi

```math
dt=\frac{r(\theta)^2}{M}\,d\theta.
```

Orientasi tetap diperhatikan; bila $M\lt 0$, sudut menurun ketika waktu meningkat.

### Konvers hukum konik

Misalkan benda bergerak pada busur konik fokus di pusat,

```math
r(\theta)=\frac{p}{1+e\cos(\theta-\theta_0)},\qquad p\gt 0,
```

dan percepatannya sentral serta $M\ne0$. Maka $u''+u=1/p$. Komponen radial percepatan dari perhitungan sebelumnya menjadi

```math
\mathbf c''=-\frac{M^2}{pr^2}\mathbf e_r.
```

Jadi percepatan memang mengikuti hukum kuadrat terbalik dengan $\mu=M^2/p$. Bentuk kurva konik saja tidak cukup; asumsi hukum luas atau percepatan sentral menentukan cara lintasan dilalui dalam waktu.

## 11. Hukum ketiga Kepler dan batas model

Untuk elips dengan semisumbu mayor $a$ dan semisumbu minor $b$, hubungan parameter polar dengan geometri adalah

```math
b^2=a^2(1-e^2),\qquad p=a(1-e^2)=\frac{b^2}{a}.
```

Luas elips $\pi ab$. Jika benda melintasi elips satu putaran lengkap dalam periode $T$, hukum luas memberi

```math
\pi ab=\frac{\lvert M\rvert}2 T.
```

Kuadratkan dan gunakan $p=M^2/\mu$:

```math
\frac{4\pi^2a^2b^2}{T^2}=\mu\frac{b^2}{a}.
```

Karena $a,b\gt 0$, susun kembali.

```math
\boxed{T^2=\frac{4\pi^2}{\mu}a^3.}
```

Semua elips nondegenerat dalam medan pusat yang sama mempunyai rasio $a^3/T^2=\mu/(4\pi^2)$ yang sama. Di sini $a$ adalah semisumbu mayor, bukan diameter elips.

### Konvers untuk keluarga orbit

Jika setiap orbit adalah elips fokus di pusat, hukum luas berlaku, dan semua rasio $a^3/T^2$ sama, hukum konik balik memberi percepatan kuadrat terbalik masing-masing dengan parameter

```math
\mu=\frac{M^2}{p}=\frac{4\pi^2a^3}{T^2}.
```

Karena rasionya sama, parameter gravitasi juga sama. Hukum ketiga sendiri, tanpa asumsi bentuk dan cara lintasan dilalui, belum menentukan medan percepatan.

### Contoh perbandingan dua planet ideal

Andaikan dua planet ideal berada di medan pusat yang sama dan semisumbu mayor kedua empat kali semisumbu mayor pertama. Hukum ketiga memberi $T_2/T_1=4^{3/2}=8$.

Jika kedua planet mempunyai semisumbu mayor sama tetapi eksentrisitas berbeda, periodenya tetap sama dalam model ini. Kecepatan sesaat dapat berbeda, tetapi luas disapu sesuai konstanta momentum sudut masing-masing.

### Kasus radial dan singularitas pusat

Jika $M=0$ dan $r\gt 0$, arah sudut konstan. Persamaan geraknya menjadi $r''=-\mu/r^2$ pada cabang radial. Kita tidak boleh membagi dengan $M$ atau memakai variabel $\theta$ untuk menentukan lintasan.

Pada $r=0$, hukum kuadrat terbalik tidak terdefinisi; model ideal tidak menentukan kelanjutan melalui titik tersebut. Hukum periode elips yang dibuktikan di atas memerlukan elips nondegenerat, sehingga tidak dapat diterapkan ke kasus radial.

Dari sudut epistemologi, yakni kajian dasar pengetahuan yang sah, keberhasilan model bukan sekadar kecocokan satu persamaan dengan bentuk orbit. Setiap langkah bergantung pada hipotesis tentang regularitas, pusat tetap, arah percepatan, nonkolisi, dan parameter waktu. Konvers memiliki hipotesis tersendiri dan tidak boleh diasumsikan dari kesamaan bentuk saja.

## Latihan bertahap

Untuk kelengkungan bidang, nyatakan tanda dan besar bila keduanya diminta. Dalam soal astronomi gunakan model pusat tetap dan satuan konsisten; parameter simbolik hanya digunakan untuk menurunkan sifat orbit ideal.


1. Hitung kelengkungan garis $y=3x-1$.
2. Hitung kelengkungan bertanda $y=-x^2$ di $x=0$.
3. Hitung kelengkungan $y=3x^2$ di $x=1$.
4. Hitung kelengkungan bertanda $y=x^3$ di $x=1$ dan $x=-1$.
5. Hitung kelengkungan $y=x^4$ di nol dan jelaskan mengapa bukan bukti garis lurus.
6. Hitung kelengkungan $y=\sin x$ di $x=\pi/2$ dan $x=3\pi/2$.
7. Hitung kelengkungan $y=e^x$ di nol.
8. Hitung kelengkungan lingkaran $\mathbf c(t)=(4\cos t,4\sin t)$.
9. Balik orientasi lingkaran soal 8 dan hitung kembali kelengkungan bertanda.
10. Hitung kelengkungan $\mathbf c(t)=(t,t^2)$ di $t=1$.
11. Hitung kelengkungan bertanda $\mathbf c(t)=(3t^2,t)$ di $t=0$.
12. Hitung kelengkungan heliks $\mathbf c(t)=(2\cos t,2\sin t,3t)$.
13. Untuk $\mathbf c(t)=(t^3,t^4)$, tentukan apakah parameter reguler pada nol. Bolehkah langsung memakai rumus kelengkungan di nol?
14. Berikan satu kurva halus dengan kelengkungan nol di sebuah titik tetapi tanpa perubahan tanda di sekitarnya.
15. Tentukan pusat dan radius kelengkungan $y=x^2$ pada $x=0$.
16. Tentukan pusat dan radius kelengkungan $y=-2x^2$ pada $x=0$.
17. Tentukan pusat kelengkungan $y=x^2$ di $x=1$.
18. Tentukan pusat kelengkungan $y=\ln x$ di $x=1$.
19. Hitung radius kelengkungan elips $(a,b)=(6,2)$ pada ujung sumbu mayor.
20. Hitung radius kelengkungan elips soal 19 pada ujung sumbu minor.
21. Tentukan pusat kelengkungan elips soal 19 pada $t=0$.
22. Mengapa lingkaran oskulasi radius berhingga tidak tersedia di $x=0$ untuk $y=x^3$?
23. Untuk kurva reguler satuan busur, tunjukkan $\mathbf c''\perp\mathbf c'$.
24. Pada catenary $y=3\cosh(x/3)$, hitung kelengkungan di $x=0$.
25. Tentukan pusat oskulasi catenary soal 24 di titik rendah.
26. Hitung panjang catenary $y=2\cosh(x/2)$ dari $x=0$ sampai $x=2\ln2$.
27. Untuk tractrix dengan $a=4$, hitung panjang dari $t=\ln2$ sampai $t=\ln4$.
28. Hitung kelengkungan tractrix dengan $a=2,t=\ln2$.
29. Buktikan ruas tangen menuju garis $y=0$ pada tractrix panjangnya $a$.
30. Hitung panjang satu lengkungan cycloid radius $3$.
31. Hitung luas di bawah lengkungan cycloid radius $2$.
32. Tentukan kelengkungan bertanda cycloid $a=2$ pada $t=\pi$.
33. Jelaskan mengapa rumus reguler cycloid tidak boleh dipakai langsung di ujung lengkungan.
34. Hitung panjang astroid dengan $a=5$.
35. Hitung luas dalam astroid $a=2$.
36. Hitung besar kelengkungan astroid $a=4$ pada $t=\pi/4$.
37. Hitung panjang seperempat astroid dengan $a=6$.
38. Buktikan $\det(\mathbf e_r,\mathbf e_\theta)=1$.
39. Untuk lintasan polar dengan $r=3$ konstan dan $\theta=2t$, hitung $M$ dan laju luas berorientasi.
40. Ubah soal 39 menjadi $\theta=-2t$. Hitung laju luas bertanda dan besarnya.
41. Jika momentum sudut per massa $M=8$ konstan, berapa luas sapuan selama selang waktu $5$?
42. Jika $r\gt 0$ dan $\det(\mathbf c,\mathbf c'')=0$, jelaskan sebab $M$ konstan.
43. Jika $M=0$ sepanjang interval, apa yang dapat disimpulkan tentang arah polar?
44. Buktikan bahwa $\mathbf c''$ sentral untuk gerak $\mathbf c(t)=(R\cos\omega t,R\sin\omega t)$.
45. Untuk orbit ideal $u''+u=1/p$, periksa $u=1/p+C\cos\theta+D\sin\theta$.
46. Berikan klasifikasi konik untuk eksentrisitas $0,1/3,1,3/2$.
47. Untuk $p\gt 0$ dan $e=2$, mengapa sudut dengan $1+2\cos\theta\le0$ tidak termasuk cabang beradius positif?
48. Jika lintasan berbentuk konik dengan parameter $p$ dan $M\ne0$, tunjukkan nilai parameter gravitasi menurut konvers.
49. Tunjukkan bahwa luas sapuan satu putaran elips adalah $\pi ab$.
50. Untuk dua elips di medan pusat yang sama, jika perbandingan semisumbu mayor $9$, hitung perbandingan periode.
51. Jika perbandingan periode dua planet ideal adalah $8$, tentukan perbandingan semisumbu mayor.
52. Jika semisumbu mayor sama dan eksentrisitas berbeda, apakah periode ideal sama? Jelaskan.
53. Tunjukkan dimensi $\mu$ dari $T^2=4\pi^2a^3/\mu$.
54. Mengapa hukum ketiga Kepler tanpa hukum luas dan asumsi elips tidak membuktikan percepatan kuadrat terbalik?
55. Mengapa tidak sah membagi persamaan orbit dengan $M$ ketika gerak radial?
56. Berikan contoh lintasan berorientasi ulang yang menyapu luas geometris sama tetapi mempunyai luas bertanda berlawanan.
57. Tunjukkan bahwa untuk elips $b^2/a=p$ menggunakan $e^2=1-b^2/a^2$.
58. Jika dua orbit elips memiliki $a^3/T^2$ sama dan memenuhi hukum luas, buktikan bahwa parameter gravitasi konvers keduanya sama.

## Pembahasan latihan

1. Turunan kedua nol, kelengkungan nol pada setiap titik.
2. $f'(0)=0,f''=-2$. Kelengkungan bertanda $-2$, besar $2$.
3. $f'(1)=6,f''=6$. Hasil $6/37^{3/2}$.
4. $f'(\pm1)=3$, $f''(\pm1)=\pm6$. Kelengkungan bertanda masing-masing $6/10^{3/2}$ dan $-6/10^{3/2}$.
5. Kelengkungan di nol bernilai nol. Tetapi $f''(x)=12x^2$ positif untuk $x\ne0$, sehingga kurva tidak lurus di lingkungan titik.
6. Di $\pi/2$, $f'=0$ dan $f''=-1$, hasil $-1$. Di $3\pi/2$ hasil $+1$.
7. $f'(0)=f''(0)=1$. Hasil $1/(2\sqrt2)$.
8. Determinan turunan $16$ dan kecepatan $4$, sehingga $\kappa_s=\kappa=1/4$.
9. Ambil $(4\cos t,-4\sin t)$. Determinan berubah menjadi $-16$; $\kappa_s=-1/4$, besar tetap $1/4$.
10. Determinan $2$, kecepatan $\sqrt5$, hasil $2/5^{3/2}$.
11. Turunan $(6t,1)$ dan $(6,0)$; di nol determinan $-6$, kecepatan $1$. Hasil $-6$.
12. Turunan pertama $(-2\sin t,2\cos t,3)$, kedua $(-2\cos t,-2\sin t,0)$. Besar hasil kali silang $2\sqrt{13}$, kecepatan $\sqrt{13}$. Kelengkungan $2/13$.
13. Kecepatan nol di nol; parameter tidak reguler dan rumus mempunyai penyebut nol. Perlu analisis tersendiri.
14. $y=x^4$ mempunyai $\kappa_s(0)=0$ tetapi $\kappa_s(x)\gt 0$ untuk $x\ne0$.
15. $\kappa_s=2$ di nol, radius $1/2$ dan pusat $(0,1/2)$.
16. $\kappa_s=-4$, radius $1/4$, pusat $(0,-1/4)$.
17. Pada $(1,1)$, $f'=2,f''=2$. Pusat $(1-2(5)/2,1+5/2)=(-4,7/2)$.
18. Pada $(1,0)$, $f'=1,f''=-1$. Pusat $(1+2,-2)=(3,-2)$.
19. Radius $b^2/a=2/3$.
20. Radius $a^2/b=18$.
21. Titik elips $(6,0)$ dan normal masuk; pusat $(6-2/3,0)=(16/3,0)$.
22. Kelengkungan nol. Setiap lingkaran beradius berhingga mempunyai kelengkungan positif besar, sehingga tidak dapat menyamai turunan kedua terhadap panjang busur.
23. Karena $\|\mathbf c'\|^2=1$, diferensiasi terhadap panjang busur memberi $2\mathbf c'\cdot\mathbf c''=0$.
24. $\kappa(0)=1/3$.
25. Titik rendah $(0,3)$, pusatnya $(0,6)$.
26. Panjang $2\sinh(\ln2)=2(2-1/2)/2=3/2$.
27. Panjang $4\ln(\cosh(\ln4)/\cosh(\ln2))=4\ln(17/10)$.
28. $\sinh(\ln2)=3/4$, maka $\kappa=1/[2(3/4)]=2/3$.
29. $\mathbf T=(\tanh t,-\operatorname{sech}t)$ adalah vektor satuan. Titik $\mathbf c(t)+a\mathbf T$ memiliki koordinat vertikal $a\operatorname{sech}t-a\operatorname{sech}t=0$. Jarak dari $\mathbf c(t)$ ke titik tersebut adalah $a$.
30. $8a=24$.
31. $3\pi a^2=12\pi$.
32. $\kappa_s=-1/(4a)=-1/8$.
33. Kecepatan $2a\sin(t/2)$ nol di ujung, sehingga penyebut formula kelengkungan nol. Nilai pada bagian reguler divergen saat mendekati ujung.
34. $6a=30$.
35. $3\pi a^2/8=3\pi/2$.
36. $\lvert\sin(\pi/4)\cos(\pi/4)\rvert=1/2$, sehingga besar kelengkungan $1/6$.
37. $3a/2=9$.
38. Determinan adalah $\cos^2\theta+\sin^2\theta=1$.
39. $M=r^2\theta'=9(2)=18$. Laju luas $9$.
40. $M=-18$, laju luas bertanda $-9$ dan besarnya $9$.
41. $(M/2)(5)=20$ satuan luas.
42. Turunan $\det(\mathbf c,\mathbf c')$ adalah $\det(\mathbf c',\mathbf c')+\det(\mathbf c,\mathbf c'')=0$, sehingga konstanta.
43. $\theta'=M/r^2=0$ karena $r\gt 0$. Sudut tetap.
44. Percepatan $(-R\omega^2\cos\omega t,-R\omega^2\sin\omega t)=-\omega^2\mathbf c(t)$, sejajar garis posisi.
45. Dua turunan dari suku sinus dan kosinus adalah negatif suku asal; konstanta tetap memberikan $1/p$ pada jumlah.
46. Lingkaran, elips, parabola, hiperbola.
47. Radius adalah panjang positif. Jika penyebut nol, bentuknya tidak terdefinisi pada radius hingga; jika negatif, hasilnya tidak memenuhi model $r\gt 0$. Gunakan interval penyebut positif.
48. Dari konik $u''+u=1/p$ dan percepatan sentral, $\mathbf c''=-M^2/(pr^2)\mathbf e_r$, sehingga $\mu=M^2/p$.
49. Satu putaran dengan sudut monoton tanpa pengulangan interior menyapu seluruh elips. Luas elips diperoleh dengan penskalaan lingkaran satuan oleh $a,b$, yaitu $\pi ab$.
50. $T_2/T_1=9^{3/2}=27$.
51. $a_2/a_1=8^{2/3}=4$.
52. Sama karena $T^2$ hanya bergantung pada $a^3$ dan parameter pusat $\mu$.
53. $[a^3/T^2]=\mathrm{L^3/T^2}$, sehingga dimensi $\mu$ panjang kubik per waktu kuadrat.
54. Hukum ketiga hanya membatasi rasio dua besaran global. Bentuk elips fokus dan hukum luas diperlukan untuk memperoleh percepatan radial dari persamaan konik dan menentukan parameter.
55. Gerak radial memiliki $M=r^2\theta'=0$, $\theta'=0$. Sudut bukan variabel yang dapat dibalik; pembagian dengan $M$ tidak terdefinisi.
56. Lingkaran $(\cos t,\sin t)$ dan $(\cos t,-\sin t)$ masing-masing pada $[0,2\pi]$ menyapu cakram yang sama. Luas bertanda pertama $\pi$, kedua $-\pi$.
57. $p=a(1-e^2)=a(b^2/a^2)=b^2/a$.
58. Konvers memberi $\mu_i=M_i^2/p_i$. Hukum luas dan geometri elips memberi $\mu_i=4\pi^2a_i^3/T_i^2$. Bila rasionya sama, $\mu_1=\mu_2$.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Jelaskan hipotesis regularitas, orientasi, atau perbedaan variabel sudut dan waktu pada langkah yang memerlukannya.

1. Untuk $y=2x^3$, hitung kelengkungan bertanda di $x=1$ dan tentukan pusat kelengkungan.
2. Hitung kelengkungan bidang $\mathbf c(t)=(2\cos t,5\sin t)$ serta radius kelengkungan di $t=\pi/2$.
3. Untuk $\mathbf c(t)=(t^2,2t)$, jelaskan mengapa titik $t=0$ mempunyai tangen vertikal tetapi reguler. Hitung kelengkungan.
4. Hitung pusat dan radius oskulasi catenary $y=4\cosh(x/4)$ di titik rendah, serta panjang dari $x=0$ hingga $x=4\ln3$.
5. Hitung panjang dan luas satu lengkungan cycloid radius $a=4$; tentukan radius kelengkungan di bagian tertinggi.
6. Hitung panjang, luas dan kelengkungan bertanda astroid $a=3$ pada bagian reguler kuadran pertama di $t=\pi/4$.
7. Buktikan hukum luas Kepler jika dan hanya jika percepatan sentral untuk kurva $C^2$ dengan $r\gt 0$.
8. Dengan $u=1/r$ dan $M=r^2\theta'\ne0$, turunkan persamaan $u''+u=\mu/M^2$ serta bentuk solusi koniknya.
9. Buktikan konvers: konik fokus di pusat ditambah hukum luas dan $M\ne0$ mengakibatkan percepatan kuadrat terbalik.
10. Dari luas elips dan hukum kuadrat terbalik, turunkan hukum ketiga Kepler. Jelaskan keadaan radial yang tidak termasuk.

## Pembahasan evaluasi

**1.** $f(1)=2$, $f'(1)=6$, $f''(1)=12$. Kelengkungan bertanda $12/37^{3/2}$. Pusat

```math
C_x=1-\frac{6\cdot37}{12}=-\frac{35}2,\qquad
C_y=2+\frac{37}{12}=\frac{61}{12}.
```

Periksa bahwa vektor dari titik kurva menuju pusat sejajar normal kiri $(-6,1)$.

**2.** Determinan turunan $ab=10$ dan kecepatan $\sqrt{4\sin^2t+25\cos^2t}$.

```math
\kappa(t)=\frac{10}{(4\sin^2t+25\cos^2t)^{3/2}}.
```

Pada $t=\pi/2$, $\kappa=10/8=5/4$, radius $4/5$. Parameter reguler karena $a,b$ positif.

**3.** $\mathbf c'(0)=(0,2)$, bukan vektor nol dan arah vertikal. Determinan dengan $\mathbf c''(0)=(2,0)$ ialah $-4$. Kelengkungan bertanda $-4/8=-1/2$. Besar $1/2$.

**4.** Di $x=0$ nilai $y=4$, turunan pertama nol dan turunan kedua $1/4$. Radius oskulasi $4$, pusat $(0,8)$. Panjang $4\sinh(\ln3)=4(3-1/3)/2=16/3$.

**5.** Panjang $8a=32$, luas $3\pi a^2=48\pi$. Radius kelengkungan tertinggi $4a=16$. Ujung-ujung cusp tidak reguler.

**6.** Panjang seluruh kurva $6a=18$, luas $3\pi a^2/8=27\pi/8$. Kelengkungan bertanda pada $t=\pi/4$ adalah $-1/(3a/2)=-2/9$.

**7.** Dari definisi luas berorientasi,

```math
A'=\frac12\det(\mathbf c,\mathbf c'),\quad
A''=\frac12\det(\mathbf c,\mathbf c'').
```

Laju luas tetap tepat saat $A''=0$. Karena $\mathbf c\ne0$, determinan nol tepat ketika $\mathbf c''$ adalah kelipatan $\mathbf c$. Ini definisi percepatan sentral dalam bidang. Tidak diperlukan gaya menarik secara khusus.

**8.** Karena $M$ konstan, $\theta'=Mu^2$. Dari aturan rantai $dr/dt=-M u'$ dan $r''=-M^2u^2u''$. Selanjutnya $r\theta'^2=M^2u^3$. Komponen tangensial nol, sehingga

```math
-M^2u^2(u''+u)=-\mu u^2.
```

Bagi dengan $-M^2u^2$ yang bukan nol. Solusi $u=\mu/M^2+C\cos\theta+D\sin\theta$ memberi $r=p/[1+e\cos(\theta-\theta_0)]$, $p=M^2/\mu$, dengan radius positif.

**9.** Untuk bentuk konik tersebut, $u=(1+e\cos(\theta-\theta_0))/p$, sehingga $u''+u=1/p$. Hukum luas menjaga $M$ konstan dan nonnol. Perhitungan radial menjadi

```math
\mathbf c''=-\frac{M^2}{pr^2}\mathbf e_r.
```

Inilah bentuk kuadrat terbalik dengan $\mu=M^2/p$.

**10.** Dalam satu periode, $|M|T/2=\pi ab$. Kuadratkan, $M^2=4\pi^2a^2b^2/T^2$. Bentuk konik memberi $M^2=\mu p=\mu b^2/a$. Bandingkan dan peroleh $T^2=4\pi^2a^3/\mu$ karena $a,b\gt 0$. Pada gerak radial, $M=0$ dan sudut tetap; tidak ada sapuan satu elips nondegenerat. Karena itu derivasi periode ini tidak berlaku.

### Kriteria penguasaan

Target minimal $32/40$. Bila soal 1–3 belum benar, ulangi syarat regularitas dan perbedaan kelengkungan bertanda serta besarnya. Bila soal 7–10 belum benar, periksa kembali definisi luas berorientasi dan perbedaan turunan terhadap sudut dengan turunan terhadap waktu.

## Referensi dan audit cakupan

R3 Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy* (1998), Bab XXII–XXIII hlm. 249–275 untuk arah tangen, kelengkungan, pusat kelengkungan, parameter kurva, panjang busur, catenary, tractrix, cycloid dan kurva khusus. R5b Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 20 Agustus 2023, §7.3 hlm. 268–276, untuk kurva reguler, kecepatan, panjang busur, tangen satuan dan kelengkungan; sumber resmi: https://homepages.uc.edu/~kormanp/Text1.pdf. R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 17 hlm. 330–338 untuk hukum luas, orbit konik, hukum ketiga dan konvers, serta Bab 19 hlm. 388–398 untuk aplikasi integral kurva.

Bukti konik menggunakan persamaan dalam $u=1/r$ sebagai derivasi alternatif terhadap integrasi vektor kecepatan dalam variabel sudut pada R4. Kasus $M=0$, tanda luas, dan sudut nonunik dipisahkan secara eksplisit. Semua contoh dan latihan baru. Geometri diferensial permukaan umum ditangani pada bab selanjutnya.
