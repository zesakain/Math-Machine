# Bab 7.1 B — Darboux, teorema nilai rata-rata Cauchy dan aturan L'Hôpital

Teorema nilai rata-rata biasa menghubungkan perubahan fungsi pada sebuah selang dengan turunan pada suatu titik di dalamnya. Pada bagian ini kita akan memperluas hubungan tersebut: bagaimana mengetahui turunan pada titik yang sebelumnya belum diketahui, apakah turunan dapat meloncat, dan kapan perbandingan dua turunan memberi perbandingan dua fungsi.

## 7.1 B.1 — Ekstensi turunan melalui limit turunan

### Pernyataan dan alasan hipotesis

Misalkan $f$ kontinu di $a$ serta terdiferensiasi pada suatu lingkungan berlubang di sekitar $a$. Jika

```math
\lim_{x\to a}f'(x)=L\in\mathbb R,
```

maka $f$ juga terdiferensiasi di $a$ dan $f'(a)=L$.

Ini adalah teorema ekstensi turunan: *ekstensi* berasal dari Latin *extendere*, merentangkan. Kita tidak mendefinisikan turunan secara sembarang di titik yang hilang, melainkan membuktikan bahwa turunan yang sebenarnya ada dan memiliki nilai tertentu.

Kontinuitas $f$ di pusat penting. Diferensiabilitas di semua titik lain tidak mengatakan apa-apa tentang nilai $f(a)$.

### Bukti epsilon–delta melalui MVT

Pilih sembarang $h$ tak nol yang cukup kecil. Fungsi $f$ kontinu pada selang tertutup di antara $a$ dan $a+h$, dan terdiferensiasi pada bagian dalamnya: titik selain $a$ kontinu karena diferensiabel, dan $a$ kontinu menurut hipotesis.

Teorema nilai rata-rata (*mean value theorem*, disingkat MVT) memberi $c_h$ di antara kedua ujung, secara ketat, sehingga

```math
\frac{f(a+h)-f(a)}h=f'(c_h).
```

Untuk setiap toleransi $\varepsilon\gt 0$, dari limit $f'$ ambil $\delta\gt 0$ sehingga

```math
0\lt |x-a|\lt \delta\Longrightarrow |f'(x)-L|\lt \varepsilon.
```

Perkecil radius bila perlu agar semua titik yang digunakan termasuk lingkungan diferensiabilitas. Jika $0\lt |h|\lt \delta$ maka $0\lt |c_h-a|\lt |h|\lt \delta$, sehingga

```math
\left|\frac{f(a+h)-f(a)}h-L\right|
=|f'(c_h)-L|\lt \varepsilon.
```

Ini persis definisi turunan di $a$. Tidak perlu bahwa titik $c_h$ tunggal, dapat dipilih secara kontinu, atau mempunyai formula eksplisit.

### Contoh dan noncontoh

1. Definisikan $f(x)=x^3\sin(2/x)$ untuk $x\ne0$ dan $f(0)=0$. Kontinuitas di nol mengikuti $|f(x)|\le|x|^3$. Pada $x\ne0$,

```math
f'(x)=3x^2\sin(2/x)-2x\cos(2/x).
```

Nilainya menuju nol. Jadi teorema memastikan $f'(0)=0$ serta $f'$ kontinu di nol.

2. Definisikan $g(x)=4x+2$ untuk $x\ne0$ dan $g(0)=0$. Turunan pada semua titik selain nol adalah 4. Tetapi $g$ tidak kontinu di nol dan tidak terdiferensiasi di sana. Hipotesis pusat gagal.

3. Definisikan $u(x)=x^2\cos(1/x)$ jika $x\ne0$ dan $u(0)=0$. Turunan di nol ada dan nol, sebab $|u(h)/h|\le|h|$. Turunan di luar nol adalah $2x\cos(1/x)+\sin(1/x)$, yang tidak mempunyai limit saat $x\to0$. Jadi diferensiabilitas tidak memaksa kontinuitas turunan; kebalikan teorema tidak berlaku.

Ada versi satu sisi: jika $f$ kontinu di $a$ relatif terhadap sisi kanan dan terdiferensiasi di $(a,a+r)$, serta $f'(x)\to L$ saat $x\to a^+$, maka hasil bagi turunan dari kanan menuju $L$. Buktinya sama dengan MVT untuk $h\gt 0$. Versi kiri memakai $h\lt 0$. Jika limit turunan satu sisi adalah $+\infty$ atau $-\infty$, argumen MVT yang sama menunjukkan hasil bagi selisih satu sisi menuju tak hingga dengan tanda yang sama, bukan turunan hingga.

### Satu akibat yang penting

Jika $f$ terdiferensiasi di seluruh lingkungan termasuk $a$, dan $f'$ memiliki dua limit satu sisi yang hingga, maka keduanya sama dengan $f'(a)$. Jadi $f'$ tidak mungkin mengalami diskontinuitas loncat dari satu nilai hingga ke nilai hingga yang lain, ataupun diskontinuitas yang hanya disebabkan nilai pusat salah.

Bahkan jika kita mengizinkan limit satu sisi tak hingga, satu sisi yang menuju tak hingga akan memaksa hasil bagi selisih satu sisi ikut menuju tak hingga, bertentangan dengan diferensiabilitas hingga $f'(a)$. Karena itu jika $f'$ diskontinu di titik tetapi $f'(a)$ ada, dua limit satu sisi dalam arti luas tidak dapat keduanya ada.

**Rujukan:** R4, Bab 11 hlm. 203 (Teorema 7), soal 61 hlm. 214; contoh osilasi juga mengembangkan Bab 9–10.

## 7.1 B.2 — Teorema Darboux

Teorema Darboux dinamai dari matematikawan Gaston Darboux. Ia menyatakan sifat nilai antara bagi turunan, bahkan ketika fungsi turunan itu sendiri tidak kontinu.

### Tanda pada ujung minimum

Jika $f$ kontinu pada $[a,b]$, memiliki turunan kanan hingga di $a$ dan minimum global di $a$, maka $f'_+(a)\ge0$. Untuk $h\gt 0$ kecil, $f(a+h)-f(a)\ge0$, sehingga pembagian dengan $h$ mempertahankan tanda; ambil limit.

Jika minimum di $b$, dengan turunan kiri hingga, maka $f'_-(b)\le0$ karena hasil bagi dengan $h\lt 0$ membalik tanda.

Sekarang jika $f'_+(a)\lt 0\lt f'_-(b)$, minimum global tidak mungkin di salah satu ujung. Teorema nilai ekstrem menjamin minimum dicapai di suatu titik interior, dan Fermat menyatakan turunannya nol. Kita memperoleh titik $c\in(a,b)$ dengan $f'(c)=0$.

Jika tanda ujung berlawanan arah, gunakan maksimum atau terapkan hasil tadi pada $-f$.

### Pernyataan dan pembuktian

Misalkan $f$ terdiferensiasi pada interval terbuka yang memuat $[a,b]$, dan $\lambda$ terletak secara ketat di antara $f'(a)$ dan $f'(b)$. Maka terdapat $c\in(a,b)$ dengan $f'(c)=\lambda$.

Jika $f'(a)\lt \lambda\lt f'(b)$, definisikan $F(x)=f(x)-\lambda x$. Fungsi $F$ kontinu pada $[a,b]$ dan diferensiabel pada interior, dengan $F'(a)\lt 0\lt F'(b)$. Hasil sebelumnya menjamin $F'(c)=0$. Artinya $f'(c)-\lambda=0$.

Jika $f'(a)\gt \lambda\gt f'(b)$, gunakan $-F$. Selesai.

Tidak ada asumsi kontinuitas $f'$. Kita hanya memakai kontinuitas fungsi asal $f$ (sebagai akibat diferensiabilitas), teorema nilai ekstrem, dan syarat Fermat. Ini menunjukkan mengapa grafik fungsi turunan lebih terikat daripada grafik fungsi sembarang.

### Apa yang dibuktikan dan tidak dibuktikan

Ambil fungsi bertangga $v(x)=-2$ untuk $x\lt 0$ dan $v(x)=3$ untuk $x\ge0$. Jika $v$ merupakan turunan suatu fungsi yang diferensiabel pada seluruh interval melintasi nol, maka Darboux mewajibkan $v$ mengambil nilai 0 di antara dua titik dengan nilai −2 dan 3. Tidak ada nilai demikian. Karena itu $v$ tidak mungkin menjadi turunan pada interval tersebut.

Namun fungsi turunan bisa berosilasi. Contoh $u'$ pada bagian sebelumnya mendekati berbagai nilai di sekitar nol; Darboux menyatakan setiap nilai antara dua nilai aktual tetap harus tercapai di antara titik terkait.

Darboux tidak menjamin monotonisitas, kontinuitas, ataupun bahwa solusi $f'(c)=\lambda$ tunggal. Fungsi $f(x)=x^4-x^2$ mempunyai turunan $4x^3-2x$ dengan beberapa akar; nilai nol muncul di tiga titik berbeda.

### Tanda turunan dan titik

Jika $f'(a)\gt 0$ dan $f'$ kontinu di $a$, maka pada suatu interval terbuka sekitar $a$ semua turunan positif, sehingga MVT memberi fungsi meningkat ketat di interval itu.

Akan tetapi $f'(a)\gt 0$ sendiri hanya menjamin kenaikan relatif terhadap pusat: hasil bagi selisih dekat $a$ positif. Jadi $f(a+h)\gt f(a)$ untuk $h\gt 0$ kecil dan $f(a+h)\lt f(a)$ untuk $h\lt 0$ kecil. Ini tidak menjamin setiap dua titik di lingkungan terurut sesuai fungsi.

Contoh $F(x)=x/2+x^2\sin(1/x)$ untuk $x\ne0$ dan $F(0)=0$. Turunan di nol $1/2\gt 0$, tetapi untuk $x=1/(2\pi n)$, $F'(x)=-1/2$, dan untuk $x=1/((2n+1)\pi)$, $F'(x)=3/2$. Titik-titik kedua jenis mendekati nol. Tidak ada interval terbuka yang memuat nol pada mana fungsi meningkat ketat, sebab keberadaan turunan negatif pada suatu titik menentang kenaikan di interval itu.

Kasus batas dengan suku linear $ax$ dapat diperiksa lebih tajam. Bila $a\gt 1$, 

```math
F_a'(x)=a+2x\sin(1/x)-\cos(1/x)
\ge a-1-2|x|\gt 0
```

untuk $0\lt |x|\lt (a-1)/2$. Bersama $F_a'(0)=a\gt 0$, MVT memberi kenaikan pada lingkungan tersebut.

Bila $a=1$, nilai tepat pada $x=1/(2\pi n)$ hanya nol, bukan penyangkal. Gunakan $y_n=2\pi n-1/(\pi n)$ sehingga $y_n=Y-2/Y$ dengan $Y=2\pi n\to\infty$. Pada $x_n=1/y_n$,

```math
\begin{aligned}
F_1'(x_n)
&=1-\cos(2/Y)-\frac{2\sin(2/Y)}{Y-2/Y}.
\end{aligned}
```

Kalikan dengan $Y^2$. Dari limit trig $[1-\cos z]/z^2\to1/2$ dan $\sin z/z\to1$, suku pertama menuju 2 dan suku kedua menuju 4. Maka $Y^2F_1'(x_n)\to-2$, sehingga $F_1'(x_n)\lt 0$ untuk $n$ cukup besar. Jadi kasus $a=1$ masih gagal monoton di lingkungan nol. Metode ini merupakan penyangkalan eksplisit, bukan mengandalkan gambar.

### Nilai mutlak dan diferensiabilitas

Satu akibat menarik: jika $f$ kontinu di $a$ dan $|f|$ terdiferensiasi di $a$, maka $f$ juga terdiferensiasi di $a$.

Jika $f(a)\ne0$, kontinuitas menjaga tanda, jadi dekat $a$, fungsi $f$ sama dengan $|f|$ atau $-|f|$. Jika $f(a)=0$, fungsi $|f|$ mempunyai minimum di $a$, sehingga turunannya nol (Fermat). Ini berarti $|f(a+h)|/h\to0$. Maka

```math
\left|\frac{f(a+h)-f(a)}h\right|
=\frac{|f(a+h)|}{|h|}\longrightarrow0.
```

Jadi $f'(a)=0$. Kontinuitas asal tidak boleh dibuang: fungsi bernilai 1 untuk rasional dan −1 untuk irasional mempunyai nilai mutlak konstan namun tidak kontinu maupun terdiferensiasi di titik mana pun.

**Rujukan:** R4, Bab 11 soal 60–61 hlm. 214; soal 62, 67–69 hlm. 215–217 (nilai mutlak, perilaku lokal, osilasi).

## 7.1 B.3 — Teorema nilai rata-rata Cauchy

Cauchy MVT dinamai dari Augustin-Louis Cauchy. Berbeda dari MVT biasa yang memakai selisih masukan sebagai pembagi, hasil ini memperbandingkan dua perubahan fungsi.

### Bentuk produk

Jika $f,g$ kontinu pada $[a,b]$, terdiferensiasi pada $(a,b)$, dan $a\lt b$, maka ada $c\in(a,b)$ sehingga

```math
(f(b)-f(a))g'(c)=(g(b)-g(a))f'(c).
```

Bukti: definisikan

```math
H(x)=(g(b)-g(a))(f(x)-f(a))
-(f(b)-f(a))(g(x)-g(a)).
```

Fungsi $H$ kontinu pada selang tertutup, terdiferensiasi di interior, dan $H(a)=H(b)=0$. Teorema Rolle memberi $H'(c)=0$ untuk suatu $c\in(a,b)$. Diferensiasi $H$ memberi persamaan yang diinginkan.

Dengan $g(x)=x$, bentuk ini kembali menjadi MVT biasa.

### Bentuk rasio dan syarat pembagi

Jika $g(b)-g(a)\ne0$ dan $g'(c)\ne0$ pada titik saksi, kita boleh membagi untuk memperoleh

```math
\frac{f(b)-f(a)}{g(b)-g(a)}
=\frac{f'(c)}{g'(c)}.
```

Syarat yang mudah diperiksa adalah $g'(x)\ne0$ untuk semua $x\in(a,b)$. Ini menjamin $g(b)\ne g(a)$ lewat Rolle. Syarat yang lebih lemah juga cukup: $g(b)\ne g(a)$ dan $f',g'$ tidak pernah sama-sama nol pada titik yang sama. Jika pada saksi $c$ kita mempunyai $g'(c)=0$, bentuk produk memaksa $f'(c)=0$, bertentangan dengan syarat tambahan.

Tanpa syarat, bentuk produk tetap berlaku tetapi bentuk rasio bisa tidak didefinisikan. Ambil $f(x)=x^3$ dan $g(x)=x^2$ pada $[-1,1]$. Selisih $g$ nol. Bentuk produk menuntut $2g'(c)=0$, sehingga $c=0$. Di titik itu $g'=0$, jadi tidak ada hak memakai bentuk rasio.

Contoh sah: $f(x)=x^3$, $g(x)=x^2$ pada $[1,2]$. Selisih kedua fungsi 7 dan 3. Rasio turunan $3c^2/(2c)=3c/2$. Maka $c=14/9\in(1,2)$.

### Ketaksamaan dari rasio turunan

Jika $g'(x)\gt 0$ dan $m\le f'(x)/g'(x)\le M$ pada seluruh interior, bentuk rasio menunjukkan

```math
m(g(b)-g(a))\le f(b)-f(a)\le M(g(b)-g(a)).
```

Karena $g'(x)\gt 0$, MVT memberi $g(b)-g(a)\gt 0$; pengalian tidak membalik tanda. Jika $g'\lt 0$, rasio tetap terikat tetapi saat dikalikan selisih $g$ negatif, arah pertidaksamaan berbalik.

Contoh: untuk $f(x)=\sqrt{x}$, $g(x)=x$, pada $[9,10]$, turunan $f$ antara $1/(2\sqrt{10})$ dan $1/6$. Maka

```math
\frac{1}{2\sqrt{10}}\le\sqrt{10}-3\le\frac16.
```

Batas sederhana itu diperoleh tanpa menghitung desimal $\sqrt{10}$.

Variasi lain: dengan $g'$ tidak nol di seluruh interior, terapkan Rolle pada $K(x)=(f(x)-f(a))(g(b)-g(x))$. Nilai $K$ di dua ujung nol. Di suatu $c$ interior,

```math
0=f'(c)(g(b)-g(c))-(f(c)-f(a))g'(c).
```

Karena $g'$ tidak nol, $g$ tidak dapat memiliki dua nilai yang sama pada dua titik berbeda (Rolle). Jadi $g(b)-g(c)\ne0$ dan $g'(c)\ne0$. Maka $f'(c)/g'(c)=(f(c)-f(a))/(g(b)-g(c))$. Ini bukan teorema yang sama dengan membagi MVT biasa untuk $f$ dan $g$ secara terpisah; titik saksi bersama diperoleh dari fungsi auxiliary.

### Wronskian dan rasio konstan

Nama *Wronskian* berasal dari Józef Maria Hoene-Wroński. Untuk dua fungsi terdiferensiasi, gunakan konvensi

```math
W(f,g)=f g'-f'g.
```

Jika Wronskian identik nol pada suatu interval dan $g$ tidak nol di interval itu, aturan hasil bagi memberi

```math
(f/g)'=\frac{f'g-fg'}{g^2}=-W(f,g)/g^2=0.
```

Dari MVT, $f/g$ konstan pada interval. Jika $f(a)=0$ dan $g(a)\ne0$, kontinuitas $g$ memberi lingkungan di mana $g$ tidak nol; rasio tersebut nol di $a$ sehingga $f$ identik nol di lingkungan itu.

Jika $g$ memiliki akar, kita tidak boleh membagi pada akarnya dan tidak dapat menyimpulkan satu konstanta global dari konstanta pada masing-masing komponen tanpa syarat tambahan. Sebagai contoh, $g(x)=x^2$ dan $f(x)=x^2$ untuk $x\ge0$, $f(x)=2x^2$ untuk $x\lt 0$ sama-sama diferensiabel dengan Wronskian nol, tetapi tidak ada konstanta tunggal $C$ yang memenuhi $f=Cg$ pada seluruh garis.

**Rujukan:** R4, Bab 11 hlm. 204–205 (Teorema 8), soal 35 hlm. 210, 47–50 hlm. 212. MVT biasa dapat diterapkan pula setelah mengisi ujung menggunakan limit satu sisi hingga jika fungsi awal hanya didefinisikan di interior.

## 7.1 B.4 — Aturan L'Hôpital dan bentuk tak tentu

Nama L'Hôpital merujuk pada Guillaume de l'Hôpital; aturan ini merupakan konsekuensi Cauchy MVT, bukan aturan diferensiasi hasil bagi.

### Bentuk nol dibagi nol

Misalkan $f,g$ terdiferensiasi pada suatu lingkungan berlubang di sekitar $a$, dengan $g'(x)\ne0$ di sana. Jika

```math
\lim_{x\to a}f(x)=\lim_{x\to a}g(x)=0,\qquad
\lim_{x\to a}\frac{f'(x)}{g'(x)}=L,
```

maka

```math
\lim_{x\to a}\frac{f(x)}{g(x)}=L.
```

Di sini $L$ boleh real hingga, $+\infty$, atau $-\infty$ (dengan definisi limit tak hingga yang sudah dipelajari). Jika $L$ tak hingga, kesimpulan adalah divergensi terarah, bukan keberadaan limit real hingga.

**Bukti.** Isi atau sementara ganti nilai pusat menjadi $f(a)=g(a)=0$. Ini tidak mengubah limit berlubang dan menjamin kontinuitas kedua fungsi di pusat.

Untuk $x\ne a$ cukup dekat, $g(x)\ne0$: jika $g(x)=g(a)=0$, Rolle akan memberi titik antara dengan $g'=0$, bertentangan dengan hipotesis.

Cauchy MVT pada selang dengan ujung $a,x$ sekarang memberi $c_x$ di antara keduanya sehingga

```math
\frac{f(x)}{g(x)}
=\frac{f'(c_x)}{g'(c_x)},\qquad
0\lt |c_x-a|\lt |x-a|.
```

Jika limit rasio turunan adalah real $L$, bagi setiap epsilon ambil delta dari definisi limit rasio turunan. Setiap $x$ berjarak kurang dari delta menghasilkan $c_x$ juga berjarak kurang dari delta, sehingga galat rasio asal dari $L$ kurang dari epsilon.

Jika limit rasio turunan adalah $+\infty$, untuk setiap batas $N\gt 0$ ambil delta yang membuat rasio turunan lebih besar dari $N$ di jendela berlubang. Rasio asal identik dengan salah satu nilai itu, jadi lebih besar dari $N$. Versi $-\infty$ menggunakan batas negatif. Argumen seluruh sisi atau hanya satu sisi identik dengan memilih selang yang sesuai.

### Contoh yang sah

```math
\lim_{x\to1}\frac{x^3-1}{x^2-1}
=\lim_{x\to1}\frac{3x^2}{2x}=\frac32.
```

Kedua fungsi asal menuju nol, turunannya ada di jendela, $2x\ne0$ dekat 1, dan rasio turunannya mempunyai limit $3/2$.

Formula dapat pula diperoleh lewat faktorisasi; aturan L'Hôpital bukan cara wajib.

Untuk contoh trig, setelah turunan sinus dan kosinus telah dibuktikan di CI06,

```math
\lim_{x\to0}\frac{1-\cos(3x)}{x^2}
=\lim_{x\to0}\frac{3\sin(3x)}{2x}
=\lim_{x\to0}\frac{9\cos(3x)}2=\frac92.
```

Penerapan kedua sah karena rasio pertama kembali berbentuk $0/0$, penyebut turunannya 2 tidak nol, dan rasio kedua menuju nilai hingga. Jangan memakai aturan ini untuk *membuktikan* limit $\sin h/h$ yang sebelumnya dibutuhkan untuk memperoleh turunan sinus; itu penalaran sirkular.

### Kapan harus berhenti mendiferensiasi?

Pertimbangkan

```math
\lim_{x\to2}\frac{x^3+x-10}{x^2-3x+2}.
```

Pembilang dan penyebut menuju nol. Setelah satu langkah,

```math
\frac{3x^2+1}{2x-3}\longrightarrow13.
```

Penyebut baru mendekati 1, maka hukum limit biasa sudah cukup. Jika seseorang mendiferensiasi lagi menjadi $6x/2$ dan menyatakan hasil 6, itu salah: bentuk $13/1$ bukan bentuk tak tentu.

Selalu periksa kondisi setelah setiap langkah. Aturan L'Hôpital memperbandingkan **limit** dari dua rasio, bukan menyatakan dua rasio tersebut sama untuk semua $x$.

Rumus ini berbeda dari aturan turunan hasil bagi. $(f/g)'=(f'g-fg')/g^2$ berlaku di kondisi diferensiabilitas; L'Hôpital tidak mencari $(f/g)'$.

### Limit di tak hingga untuk bentuk nol dibagi nol

Untuk $x\to+\infty$, ganti $x=1/t$, dengan $t\to0^+$. Fungsi baru $F(t)=f(1/t)$ dan $G(t)=g(1/t)$ menuju nol. Aturan rantai memberi

```math
\frac{F'(t)}{G'(t)}
=\frac{f'(1/t)(-1/t^2)}{g'(1/t)(-1/t^2)}
=\frac{f'(1/t)}{g'(1/t)}.
```

Faktor pemantara tidak nol untuk $t\ne0$. Hipotesis ekor $g'\ne0$ menjamin $G'\ne0$ dekat nol. Jadi teori satu sisi menghasilkan aturan yang sama di $+\infty$. Untuk $x\to-\infty$, gunakan $t\to0^-$. Limit rasio turunan boleh hingga atau tak hingga sesuai bukti tadi.

Contoh:

```math
\lim_{x\to+\infty}
\frac{\sin(1/x)}{1/x}
=\lim_{x\to+\infty}\frac{(-1/x^2)\cos(1/x)}{-1/x^2}=1.
```

Teorema memberi hasil setelah turunan sinus tersedia; limit yang sama lebih dahulu telah dibuktikan dengan geometri.

### Bentuk tak hingga dibagi tak hingga

Asumsikan pada suatu ekor $x\to+\infty$ fungsi-fungsi terdiferensiasi, $g'$ tak nol, $g(x)\to+\infty$ atau $-\infty$, dan rasio turunan menuju $L$ (hingga atau tak hingga). Khususnya ini mencakup kasus ketika $f$ juga menuju tak hingga dengan tanda apa pun. Bahkan limit $f$ sendiri tidak dibutuhkan untuk bukti berikut.

Pilih titik tetap $r$ cukup jauh di ekor agar rasio turunan mendekati $L$ untuk seluruh $x\gt r$. Untuk $x\gt r$, Cauchy MVT memberi

```math
A(x)=\frac{f(x)-f(r)}{g(x)-g(r)}
=\frac{f'(c_x)}{g'(c_x)}
```

dengan $r\lt c_x\lt x$. Penyebut tidak nol oleh Rolle. Karena seluruh ekor melewati titik $r$, $A(x)$ memenuhi toleransi yang sama untuk setiap $x\gt r$.

Tuliskan

```math
\frac{f(x)}{g(x)}
=A(x)\left(1-\frac{g(r)}{g(x)}\right)+\frac{f(r)}{g(x)}.
```

Faktor dalam tanda kurung menuju 1, suku terakhir menuju nol. Jika $L$ hingga, untuk toleransi $\varepsilon$ pilih $r$ sehingga $|A(x)-L|\lt \varepsilon/4$ untuk $x\gt r$. Kemudian pilih $x$ cukup besar agar faktor pertama mendekati 1 (dengan nilai mutlak di bawah 2), galat faktor dari 1 kurang dari $\varepsilon/[4(|L|+1)]$, dan suku terakhir bernilai mutlak kurang dari $\varepsilon/4$. Ketaksamaan segitiga menjamin galat rasio asal dari $L$ kurang dari epsilon.

Jika $L=+\infty$, untuk sembarang batas $N\gt 0$ pilih $r$ sehingga $A(x)\gt 2(N+1)$. Untuk $x$ cukup besar, faktor pertama lebih besar dari $1/2$ dan suku terakhir bernilai mutlak kurang dari 1. Maka rasio asal lebih besar dari $N$. Untuk $-\infty$, pakai rasio turunan lebih kecil dari $-2(N+1)$ dan faktor positif yang sama.

Untuk $x\to-\infty$ lakukan refleksi $x=-t$. Untuk titik hingga dari kanan atau kiri dengan $g\to\pm\infty$, pilih $r$ tetap di sisi yang sama cukup dekat dengan pusat, lalu ambil $x$ di antara $r$ dan pusat. Titik saksi Cauchy terletak di lingkungan yang sama, dan persamaan aljabar tetap berlaku. Untuk limit dua sisi terapkan masing-masing sisi lalu cocokkan hasil. Dengan demikian seluruh kombinasi tanda tak hingga pada pembilang maupun penyebut ditangani oleh argumen yang sama.

Contoh:

```math
\lim_{x\to+\infty}\frac{x^2+2x}{3x^2-7}
=\lim_{x\to+\infty}\frac{2x+2}{6x}=\frac13.
```

Kondisi ekor terpenuhi; setelah pembagian turunan, hukum limit biasa memberikan hasil.

### Bentuk lain harus diubah terlebih dahulu

Bentuk $0\cdot\infty$ dan $\infty-\infty$ tidak langsung masuk hipotesis.

Misalnya untuk $x\gt 0$, $x\to0^+$, fungsi logaritma yang telah dipelajari memberi $x\ln x=\ln x/(1/x)$. Penyebut menuju $+\infty$, pembilang menuju $-\infty$, turunan rasio adalah $(1/x)/(-1/x^2)=-x\to0$. Jadi limitnya nol.

Untuk $\sqrt{x^2+5x}-x$ saat $x\to+\infty$, kedua suku menuju tak hingga. Pasangan sekawan lebih sederhana:

```math
\sqrt{x^2+5x}-x
=\frac{5x}{\sqrt{x^2+5x}+x}
=\frac{5}{\sqrt{1+5/x}+1}\longrightarrow\frac52
```

pada ekor $x\gt 0$. Tidak perlu L'Hôpital.

Untuk bentuk pangkat tak tentu $u(x)^{v(x)}$ dengan $u(x)\gt 0$, ubah menjadi $\exp(v(x)\ln u(x))$. Jika eksponen memiliki limit hingga, kontinuitas eksponensial memberikan hasil; variannya di tak hingga memakai limit eksponensial yang sudah diketahui. Contohnya $(1+2/x)^x$ menuju $e^2$ saat $x\to+\infty$: pangkat log sama dengan $\ln(1+2/x)/(1/x)$ dan rasio turunan memberi $2/(1+2/x)\to2$.

### Hasil rasio bisa ada walau rasio turunan tidak

Ambil $f(x)=x^2\sin(1/x)$ untuk $x\ne0$ dan $f(0)=0$, $g(x)=x$. Rasio asal $x\sin(1/x)$ menuju nol. Rasio turunannya $2x\sin(1/x)-\cos(1/x)$ tidak mempunyai limit.

Jadi L'Hôpital adalah teorema dengan syarat cukup, bukan cara untuk membuktikan bahwa limit tidak ada jika rasio turunan tidak berlimit. Bila cara ini gagal, kembali ke aljabar, teorema apit, atau definisi limit.

### Menghitung turunan lewat limit rasio

Misalkan $g(0)=g'(0)=0$ dan $g''(0)$ ada. Definisikan $F(x)=g(x)/x$ untuk $x\ne0$ dan $F(0)=0$. Kita ingin $F'(0)$:

```math
F'(0)=\lim_{h\to0}\frac{g(h)}{h^2}.
```

Karena $g$ kontinu di 0 dan $2h\ne0$ untuk $h\ne0$, L'Hôpital pada bentuk $0/0$ memberi

```math
\lim_{h\to0}\frac{g(h)}{h^2}
=\lim_{h\to0}\frac{g'(h)}{2h}
=\frac{g''(0)}2.
```

Limit kanan ada menurut definisi turunan $g'$ di nol. Jadi $F'(0)$ ada dengan nilai setengah dari $g''(0)$. Tidak harus mengandaikan $g''$ kontinu di sekitar nol.

### Panduan pemilihan metode

1. Tentukan domain dan arah limit.
2. Cek apakah limit tiap fungsi dan bentuk aljabarnya diketahui.
3. Bila penyebut mendekati bukan nol, langsung pakai hukum hasil bagi.
4. Bila bentuk $0/0$ atau $\infty/\infty$, cek faktorisasi atau sekawan; bila memilih L'Hôpital, pastikan diferensiabilitas lokal dan penyebut turunan tidak nol.
5. Setelah setiap langkah, periksa bentuk tak tentu lagi sebelum mengulang.
6. Jika rasio turunan gagal, jangan menyimpulkan limit asal gagal.
7. Hindari penggunaan turunan yang sebelumnya diturunkan dari limit yang sedang Anda coba buktikan.

**Rujukan:** R4, Bab 11 hlm. 204–205, 212–214 (soal 51–57); Bab 11 Teorema 7 juga merupakan kasus khusus dengan penyebut $x-a$. Kasus tak hingga dan satu sisi di atas dibuktikan melalui substitusi serta perbandingan diferensial yang sah.


## Latihan bertingkat


### A — Ekstensi dan Darboux

1. Fungsi $f(x)=x^4\cos(3/x)$ untuk $x\ne0$ dan $f(0)=0$. Gunakan teorema ekstensi untuk menemukan $f'(0)$.
2. Jika $f$ kontinu di 4, terdiferensiasi dekat 4 selain pusat, dan $f'(x)\to -7$, apa kesimpulan? Jelaskan syarat.
3. Berikan kontra-contoh untuk membuktikan kontinuitas di pusat tidak boleh dibuang.
4. Jika turunan kiri dan kanan pada lingkungan berlubang mendekati 1 dan 3, serta $f$ kontinu di pusat, apakah $f$ terdiferensiasi di pusat?
5. Jika $f$ terdiferensiasi di semua titik interval dan $f'$ memiliki limit satu sisi hingga di $a$, berapa nilai limit tersebut?
6. Fungsi terdiferensiasi pada interval yang memuat $[-2,4]$, $f'(-2)=-5$ dan $f'(4)=9$. Apa yang dijamin untuk nilai 7?
7. Bisakah fungsi bernilai 4 untuk $x\le1$, dan −1 untuk $x\gt 1$, menjadi turunan suatu fungsi terdiferensiasi pada $\mathbb R$?
8. Jika $f$ terdiferensiasi di $a$ dan $f'(a)=2$, tetapi tidak diketahui kontinuitas $f'$, jaminan tanda apa yang tetap berlaku?
9. Jika $f$ kontinu di 1, $f(1)=0$ dan turunan $|f|$ ada di 1, tentukan $f'(1)$.

### B — Cauchy MVT dan Wronskian

10. Gunakan Cauchy MVT untuk $f(x)=x^4$, $g(x)=x^2$ pada $[1,3]$. Temukan satu saksi.
11. Jelaskan mengapa bentuk rasio Cauchy MVT tidak tersedia untuk $f=x$, $g=x^2$ pada $[-2,2]$.
12. Jika $g'(x)\lt 0$ dan $2\le f'/g'\le6$ pada interior, berikan bentuk ketaksamaan untuk $f(b)-f(a)$.
13. Gunakan MVT untuk membatasi $\sqrt{17}-4$ antara dua bilangan sederhana.
14. Jika $W(f,g)=0$ pada $(1,4)$ dan $g$ tidak nol di sana, $f(2)=6$, $g(2)=3$, tentukan $f$ dalam $g$.

### C — L'Hôpital dan bentuk tak tentu

15. Hitung $\lim_{x\to3}(x^2-9)/(x^3-27)$ dengan aturan yang sah.
16. Hitung $\lim_{x\to0}(1-\cos(4x))/x^2$.
17. Hitung $\lim_{x\to1}(x^4-1)/(x^2-3x+2)$ dan jelaskan kenapa tidak boleh mendiferensiasi dua kali.
18. Hitung $\lim_{x\to0^+}x^2\ln x$ dengan mengubah bentuk.
19. Hitung $\lim_{x\to+\infty}(5x^3-x)/(2x^3+4)$.
20. Hitung $\lim_{x\to-\infty}(x^2-7)/(3x^2+x)$.
21. Hitung $\lim_{x\to0^+}(x/x^3)$ dan jelaskan versi L'Hôpital yang berlaku.
22. Hitung $\lim_{x\to0^-}(\sin x/x^2)$.
23. Hitung $\lim_{x\to+\infty}(1+5/x)^x$.
24. Diketahui $g(0)=g'(0)=0$ dan $g''(0)=12$. Isi $F(0)=0$, $F(x)=g(x)/x$ untuk $x\ne0$. Cari $F'(0)$.
25. Beri contoh limit rasio asal ada walau rasio turunan tidak berlimit.

## Kunci dan pembahasan

1. Kontinuitas karena galat $\le |x|^4$. Turunan luar $4x^3\cos(3/x)+3x^2\sin(3/x)\to0$. Jadi $f'(0)=0$.

2. MVT pada selang antara 4 dan $4+h$ memberi hasil bagi selisih sama dengan $f'(c_h)$, dengan $c_h\to4$. Maka $f'(4)=-7$.

3. $f(x)=2x+7$ saat $x\ne0$, $f(0)=1$. Turunan luar 2 tetapi fungsi tidak kontinu, sehingga tidak terdiferensiasi di pusat.

4. Tidak. Versi satu sisi ekstensi menjamin turunan kiri 1 dan kanan 3; keduanya tidak sama.

5. Harus $f'(a)$, dari versi satu sisi MVT dan kesamaan turunan kiri/kanan dengan turunan biasa.

6. Ada $c\in(-2,4)$ dengan $f'(c)=7$ oleh Darboux; bukan jaminan ketunggalan.

7. Tidak; Darboux pada interval yang melintasi 1 menuntut nilai antara, misalnya 0, padahal tidak ada.

8. Hasil bagi selisih dekat pusat positif. Maka untuk $h\gt 0$ kecil, $f(a+h)\gt f(a)$, dan untuk $h\lt 0$ kecil, $f(a+h)\lt f(a)$. Tidak otomatis monoton di seluruh lingkungan.

9. Minimum $|f|$ di 1 memberi turunannya nol. Galat hasil bagi $f$ sama mutlak dengan galat hasil bagi $|f|$, jadi $f'(1)=0$.

10. Selisih 80 dan 8, rasio 10. Rasio turunan $4c^3/(2c)=2c^2$, sehingga $c=\sqrt5$ di (1,3).

11. Selisih $g=0$, bentuk produk menghasilkan $4g'(c)=0$ sehingga $c=0$; rasio turunan di sana juga tidak terdefinisi.

12. Karena $\Delta g\lt 0$, pengalian membalik tanda: $6\Delta g\le\Delta f\le2\Delta g$.

13. Pada $[16,17]$ turunan akar antara $1/(2\sqrt{17})$ dan $1/8$, jadi $1/(2\sqrt{17})\le\sqrt{17}-4\le1/8$. Bahkan $1/(2\sqrt{17})\gt 1/10$ karena $\sqrt{17}\lt 5$.

14. Rasio $f/g$ punya turunan nol dan konstan. Di 2 bernilai 2; jadi $f=2g$.

15. Bentuk $0/0$, penyebut turunan $3x^2\ne0$ dekat 3. Rasio turunan $2x/(3x^2)$ menuju $2/9$.

16. Bentuk awal dan setelah satu langkah keduanya $0/0$. Rasio kedua $16\cos(4x)/2$ menuju 8.

17. Rasio pertama $4x^3/(2x-3)\to-4$. Bentuk tidak lagi tak tentu.

18. Tulis $\ln x/(1/x^2)$, pembilang menuju −∞, penyebut +∞. Rasio turunan $(1/x)/(-2/x^3)=-x^2/2\to0$.

19. Bentuk ∞/∞. Rasio turunan $(15x^2-1)/(6x^2)\to5/2$.

20. Bentuk ∞/∞ walau variabel menuju −∞. Rasio $2x/(6x+1)\to1/3$.

21. Bentuk $0/0$, rasio turunan $1/(3x^2)\to+\infty$. Jadi limit asal $+\infty$, bukan limit real hingga.

22. Bentuk $0/0$, penyebut turunan $2x\ne0$ di sisi kiri. Rasio $\cos x/(2x)\to-\infty$, sehingga limit $-\infty$.

23. Logarithm pangkat $\ln(1+5/x)/(1/x)$ berbentuk $0/0$; rasio turunan $5/(1+5/x)\to5$. Kontinuitas exp memberi $e^5$.

24. Hasil bagi selisih $g(h)/h^2$. L'Hôpital memberi limit $g'(h)/(2h)=g''(0)/2=6$.

25. $f(x)=x^2\cos(1/x)$ dan $g(x)=x$ dekat nol; rasio asal $x\cos(1/x)\to0$, rasio turunan $2x\cos(1/x)+\sin(1/x)$ tidak berlimit.


## Catatan sumber

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 11 hlm. 188–218; bagian ini terutama Teorema 7–9, hlm. 203–205, soal 35, 47–61, hlm. 210, 212–214, serta soal 62 dan 67–69 hlm. 215–217. Formulasi locator mengacu pada halaman cetak, bukan nomor PDF.
- Semua pembuktian, contoh angka dan latihan ditulis ulang secara orisinal. Pokok teorema ekstrem dan sketsa sudah berada pada bagian awal Bab 7; konveksitas dan evaluasi integratif disusul bagian D.
