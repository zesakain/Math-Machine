# Bab 7.1 D — Konveksitas, kekonkavan, infleksi dan evaluasi

Kenaikan atau penurunan memberitahu arah perubahan nilai fungsi. Namun dua fungsi yang sama-sama naik dapat memiliki bentuk sangat berbeda: satu semakin curam, satu semakin landai. Konveksitas menyediakan bahasa dan teorema untuk membedakan perilaku tersebut.

## 7.1 D.1 — Sekan, penyangga tangen dan konveksitas

### Definisi dan konvensi

Kata *convex* berasal dari Latin *convexus*, melengkung ke luar. Kata *concave* berasal dari *concavus*, cekung atau berongga. Arah kelengkungan grafik bisa membingungkan bila hanya melihat kata sehari-hari. Karena itu kita memakai definisi pertidaksamaan.

Misalkan $I$ interval real dan $f:I\to\mathbb R$. Fungsi $f$ **konveks (lemah)** jika untuk setiap $x,y\in I$ serta $0\le t\le1$,

```math
f((1-t)x+ty)\le(1-t)f(x)+tf(y).
```

Ruas kanan adalah ketinggian sekan yang menghubungkan dua titik grafik pada absis $(1-t)x+ty$. Grafik fungsi tidak berada di atas sekan itu.

Fungsi **konveks ketat** (*strictly convex*) bila pertidaksamaan tersebut ketat untuk $x\ne y$ dan $0\lt t\lt 1$. Syarat nilai berbeda diperlukan karena bila $x=y$, kedua ruas selalu sama.

Spivak memakai istilah *convex* untuk konveks ketat dan menyebut konveks lemah terpisah dalam soal 11 Lampiran. Di Math-Machine kita menggunakan konvensi yang banyak dipakai saat ini: kata konveks tanpa tambahan berarti lemah; kata ketat berarti versi pertidaksamaan ketat. Ini merupakan pilihan terminologi, bukan perbedaan hasil matematis.

Untuk $f(x)=x^2$,

```math
(1-t)x^2+ty^2-((1-t)x+ty)^2
=t(1-t)(x-y)^2.
```

Selisih positif jika $x\ne y$ dan $0\lt t\lt 1$, sehingga $x^2$ konveks ketat. Fungsi affine $f(x)=mx+c$ selalu memiliki kesamaan, jadi konveks lemah tetapi bukan konveks ketat jika interval memuat dua titik berbeda.

### Kemiringan tiga sekan

Untuk $a\lt b\lt c$ dalam interval, definisikan $s(a,b)=(f(b)-f(a))/(b-a)$.

Pernyataan konveks ekuivalen dengan

```math
s(a,b)\le s(a,c)\le s(b,c).
```

Buktinya: gunakan $b=(1-t)a+tc$ dengan $t=(b-a)/(c-a)$. Definisi memberi

```math
f(b)\le\frac{c-b}{c-a}f(a)+\frac{b-a}{c-a}f(c).
```

Kurangi $f(a)$ dan bagi dengan $b-a\gt 0$ untuk memperoleh $s(a,b)\le s(a,c)$. Pada sisi lain, pindahkan $f(b)$ dan bagi dengan $c-b\gt 0$ untuk memperoleh $s(a,c)\le s(b,c)$.

Sebaliknya, jika kemiringan tiga sekan memenuhi urutan tersebut, ketaksamaan pertama dapat diubah kembali menjadi sekan berada di atas atau pada grafik, yaitu definisi untuk $a,b,c$. Kasus ujung atau titik sama langsung.

Konveks ketat setara dengan versi ketat kedua pertidaksamaan untuk setiap tiga titik berbeda.

Konsekuensinya: jika $f(a)\lt f(b)$ untuk $a\lt b$, maka fungsi naik ketat di kanan $b$. Sebab $s(a,b)\gt 0$ membatasi kemiringan bagi sekan-sekan selanjutnya dari bawah. Jika $f(a)\gt f(b)$, fungsi turun ketat di kiri $a$. Tidak mungkin fungsi konveks memiliki puncak interior yang terisolasi dan turun di kedua sisi.

Pada kasus konveks ketat, fungsi dapat meningkat pada seluruh interval, menurun pada seluruh interval, atau mempunyai lembah dengan bagian menurun lalu meningkat (bila titik peralihan ada di domain). Untuk konveks lemah, bagian minimum dapat berupa interval datar. Urutan kemiringan sekan memberi ini tanpa harus mengandaikan turunan. Jika ada tiga titik yang membentuk pola nilai naik lalu turun, sekan kedua negatif padahal sekan pertama positif, bertentangan dengan urutan. Lebih umum, jika ada sebuah plateau setelah kenaikan, sekan bernilai nol juga bertentangan dengan kemiringan sebelumnya positif. Argumen serupa untuk bagian kiri.

### Hubungan dengan turunan pertama

Jika $f$ terdiferensiasi pada interval terbuka, konveksitas mengakibatkan $f'$ tidak menurun.

Ambil $a\lt b$. Untuk $h\gt 0$ cukup kecil dengan $a+h\lt b$, urutan sekan memberi $s(a,a+h)\le s(a,b)$. Ambil limit $h\to0^+$, sehingga $f'(a)\le s(a,b)$.

Untuk $k\gt 0$ kecil, urutan sekan memberi $s(a,b)\le s(b-k,b)$. Ambil limit $k\to0^+$; maka $s(a,b)\le f'(b)$.

```math
f'(a)\le s(a,b)\le f'(b).
```

Jadi $f'$ tidak menurun.

Sebaliknya, jika $f'$ tidak menurun, untuk $a\lt b\lt c$ gunakan MVT pada $[a,b]$ dan $[b,c]$. Ada $u\in(a,b),v\in(b,c)$ dengan $s(a,b)=f'(u)$, $s(b,c)=f'(v)$. Karena $u\lt v$, $s(a,b)\le s(b,c)$. Mengingat $s(a,c)$ adalah rata-rata berbobot positif dari dua kemiringan tersebut, diperoleh urutan sekan yang diperlukan. Jadi $f$ konveks.

Untuk versi ketat:

- Jika $f'$ meningkat ketat, langkah MVT memberi kemiringan berurutan secara ketat sehingga $f$ konveks ketat.
- Jika $f$ konveks ketat, $f'$ tidak menurun. Jika $f'(a)=f'(b)$ untuk $a\lt b$, turunan harus konstan pada $[a,b]$. MVT membuat $f$ affine pada interval itu, bertentangan dengan pertidaksamaan ketat. Jadi $f'$ meningkat ketat.

Kita tidak memerlukan kontinuitas $f'$ sebagai asumsi. Bahkan ketika $f'$ tidak ditetapkan kontinu di awal, turunan monoton yang benar-benar merupakan turunan mempunyai sifat Darboux, sehingga tidak dapat meloncat. Pada interval terbuka, $f'$ dari fungsi konveks diferensiabel ternyata kontinu: fungsi monoton memiliki limit satu sisi hingga di setiap titik interior (dibatasi oleh nilai titik tetangga), dan Darboux memaksa keduanya sama dengan nilai pusat.

### Tangen sebagai garis penyangga

*Supporting line* atau garis penyangga adalah garis yang menyentuh grafik dan seluruh grafik berada pada satu sisi yang sesuai.

Untuk fungsi konveks terdiferensiasi pada interval, berlaku

```math
f(x)\ge f(a)+f'(a)(x-a).
```

Jika $x\gt a$, ini berasal dari $s(a,x)\ge f'(a)$ setelah mengalikan dengan $x-a\gt 0$. Jika $x\lt a$, gunakan $s(x,a)\le f'(a)$ dan susun ulang. Grafik berada di atas atau pada tangennya.

Jika konveks ketat, ketaksamaan ketat untuk $x\ne a$: MVT menghasilkan titik perantara dan turunan yang meningkat ketat. Sebaliknya, jika untuk setiap $a$ tangennya merupakan penyangga di bawah, ambil $a\lt b$ dan gunakan tangen pada kedua ujung. Diperoleh $f'(a)\le s(a,b)\le f'(b)$. Jadi turunan tidak menurun dan fungsi konveks. Jika kedua penyangga ketat pada titik lain, $f'(a)\lt f'(b)$, sehingga konveks ketat.

Pada $f(x)=x^2$ di $a=2$, tangen $y=4+4(x-2)$. Selisih $x^2-(4x-4)=(x-2)^2\ge0$. Ini verifikasi langsung sifat penyangga.

Tangen tunggal tidak harus mendukung fungsi yang tidak konveks. Untuk $f(x)=x^3$ di nol, tangen $y=0$ melewati grafik dan tidak berada di satu sisi.

### Relasi dengan turunan kedua

Jika $f$ mempunyai turunan kedua pada interval dan $f''\ge0$, MVT pada $f'$ memastikan bahwa $f'$ tidak menurun, maka $f$ konveks. Jika $f''\gt 0$ di seluruh interval, $f'$ meningkat ketat sehingga fungsi konveks ketat.

Konveks ketat **tidak memerlukan** $f''\gt 0$ di setiap titik. Contoh $x^4$ konveks ketat karena $f'(x)=4x^3$ meningkat ketat, tetapi $f''(0)=0$.

Untuk fungsi dua kali terdiferensiasi yang konveks, $f'$ tidak menurun sehingga hasil bagi selisihnya tidak negatif (dari kedua sisi). Jika limitnya ada, $f''\ge0$. Jadi pada tingkat lemah kedua kondisi ekivalen apabila turunan kedua ada pada seluruh interval.

### Fungsi konveks lemah tanpa segmen lurus

Jika fungsi konveks lemah tidak konveks ketat, ada $a\lt b\lt c$ dengan tepat kesamaan pada sekan dari $a$ ke $c$ di titik $b$. Maka $s(a,b)=s(b,c)=m$.

Untuk $d\in(a,b)$, urutan sekan memberi $s(a,d)\le s(d,b)\le s(b,c)=m$. Karena rata-rata berbobot dari $s(a,d)$ dan $s(d,b)$ sama dengan $s(a,b)=m$, kedua kemiringan harus sama dengan $m$. Jadi $f$ affine pada $[a,b]$. Argumen bagi $d\in(b,c)$ sama, dengan kemiringan minimal $m$. Fungsi affine pada seluruh $[a,c]$.

Sebaliknya, jika grafik memuat segmen lurus pada interval nontrivial, pertidaksamaan ketat gagal di sana. Jadi konveks lemah adalah konveks ketat tepat ketika tidak ada segmen affine nontrivial di grafik.

**Rujukan:** R4, Bab 11 Lampiran hlm. 219–224, soal 3 dan 5 hlm. 227, soal 11 hlm. 228. R3 Bab X–XI hlm. 103–131 menyediakan intuisi kemiringan grafis dan extrema tetapi bukan pengganti definisi dan bukti Lampiran.

## 7.1 D.2 — Kekonkavan, infleksi dan sifat global tangen

### Kekonkavan

Fungsi $f$ **konkaf** (*concave*) jika $-f$ konveks. Definisi sekan dibalik:

```math
f((1-t)x+ty)\ge(1-t)f(x)+tf(y).
```

Pada fungsi konkaf terdiferensiasi, turunan tidak meningkat; tangen berada di atas atau pada grafik. Semua pembuktian konveks dapat ditransfer melalui penggantian $f$ dengan $-f$. Jika $f''\le0$ pada seluruh interval, fungsi konkaf; jika $f''\lt 0$, kekonkavan ketat.

Fungsi affine sekaligus konveks dan konkaf lemah. Tidak perlu memaksa satu label eksklusif pada bagian garis lurus.

### Infleksi dan dua konvensi

Kata *infleksi* berasal dari Latin *inflectere*, membengkokkan atau melengkungkan. Dalam pengertian grafik modern, titik infleksi pada titik interior kontinu adalah tempat konveksitas berubah menjadi kekonkavan atau sebaliknya di kedua sisi.

Dalam Lampiran Spivak, definisi memakai perilaku garis tangen yang menyeberangi grafik pada titik kontak. Untuk fungsi dengan tangen pada titik itu dan konveksitas ketat di satu sisi serta kekonkavan ketat di sisi lain, kedua ciri tersebut konsisten.

Pada wilayah fungsi yang berosilasi tanpa pola kelengkungan yang tetap, garis tangen dapat menyeberangi grafik tanpa memastikan ada satu interval konveks dan satu interval konkaf di dua sisinya. Karena itu kita akan menyebut konvensi yang dipakai saat diperlukan.

Contoh jelas: $f(x)=x^3$, $f''(x)=6x$ negatif untuk $x\lt 0$ dan positif untuk $x\gt 0$. Fungsi konkaf di kiri dan konveks di kanan, tangen di nol adalah sumbu horizontal yang menyeberangi grafik.

Contoh pembeda: $f(x)=x^4$. Turunan kedua di nol nol, tetapi positif di kedua sisi. Grafik tetap konveks dan tangen tidak menyeberang. Jadi persamaan $f''(a)=0$ saja bukan bukti infleksi.

Turunan kedua tidak harus ada di titik infleksi. Ambil $f(x)=x|x|$. Untuk $x\gt 0$, $f=x^2$ sehingga $f''=2$; untuk $x\lt 0$, $f=-x^2$ sehingga $f''=-2$. Turunan di nol ada dan nol, namun turunan kedua tidak ada. Grafik berubah dari konkaf ke konveks.

### Sketsa dengan dua orde turunan

Analisis $f(x)=1/(1+2x^2)$.

Domain seluruh garis, fungsi genap, selalu positif, dan menuju nol saat $|x|\to\infty$. Turunan

```math
f'(x)=-\frac{4x}{(1+2x^2)^2}
```

positif pada $x\lt 0$, nol di 0, dan negatif pada $x\gt 0$. Jadi fungsi meningkat sampai maksimum global 1 di nol, lalu menurun menuju nol.

Turunan kedua

```math
f''(x)=\frac{4(6x^2-1)}{(1+2x^2)^3}.
```

Penyebut positif. Pembilang nol di $x=\pm1/\sqrt6$. Ia positif di luar interval antara kedua akar, dan negatif di dalam.

Maka grafik konveks pada $(-\infty,-1/\sqrt6)$ dan $(1/\sqrt6,\infty)$, konkaf pada $(-1/\sqrt6,1/\sqrt6)$, dan mempunyai dua titik infleksi pada $(\pm1/\sqrt6,3/4)$. Tangen menyeberang di titik-titik tersebut.

Fakta bahwa fungsi menuju nol tidak berarti nol dicapai. Dengan $f(x)\gt 0$ untuk semua $x$, infimum global adalah nol tetapi tidak ada minimum global. Perhatikan perbedaan antara arah grafik, kelengkungan, nilai batas dan pencapaian ekstrem.

### Teorema tangen berpotongan tunggal

Jika $f$ terdiferensiasi pada interval terbuka $I$, dan setiap garis tangen hanya berpotongan dengan grafik di titik kontaknya, maka fungsi itu konveks ketat atau konkaf ketat pada seluruh interval.

Buktinya terdiri dari dua langkah.

**Pertama:** tidak ada garis lurus yang memuat tiga titik berbeda pada grafik. Andaikan $a\lt b\lt c$ demikian, sehingga $s(a,b)=s(a,c)$. Definisikan $u(x)=(f(x)-f(a))/(x-a)$ pada $[b,c]$. Fungsi $u$ kontinu dan terdiferensiasi di interior karena penyebut tidak nol.

Rolle dengan $u(b)=u(c)$ memberi $u'(r)=0$ untuk suatu $r\in(b,c)$. Aturan hasil bagi memberi $f'(r)=(f(r)-f(a))/(r-a)$, artinya tangen di $r$ melewati titik $(a,f(a))$. Ini adalah kontak kedua yang dilarang. Kontradiksi.

**Kedua:** definisikan ukuran tanda tiga titik $D(a,b,c)=s(a,b)-s(a,c)$. Karena tidak ada tiga titik segaris, $D$ tidak pernah nol untuk $a\lt b\lt c$ di dalam $I$.

Ambil dua tripel terurut $(a_0,b_0,c_0)$ dan $(a_1,b_1,c_1)$. Hubungkan dengan koordinat interpolasi:

```math
a_t=(1-t)a_0+ta_1,\quad
b_t=(1-t)b_0+tb_1,\quad
c_t=(1-t)c_0+tc_1
\quad(0\le t\le1).
```

Karena semua titik berada dalam interval dan selisihnya merupakan rata-rata berbobot dari selisih positif, $a_t\lt b_t\lt c_t$ untuk seluruh $t$. Kontinuitas $f$ membuat fungsi $t\mapsto D(a_t,b_t,c_t)$ kontinu (penyebutnya tidak nol). Jika tanda $D$ berbeda pada dua tripel, teorema nilai antara memaksa nol di tengah, mustahil.

Maka semua tripel memiliki tanda yang sama. Jika $D\lt 0$, kita memperoleh urutan sekan konveks ketat. Jika $D\gt 0$, urutan konkaf ketat. Jadi fungsi harus termasuk salah satu jenis itu di seluruh interval.

Ini hasil yang lebih kuat daripada klaim bahwa tangen fungsi konveks ketat hanya menyentuh sekali. Hipotesis harus berlaku untuk **setiap** tangen, bukan hanya pada satu titik.

### Aplikasi lain: perubahan kurvatur pada fungsi positif menurun

Misalkan $f$ dua kali terdiferensiasi pada $[0,\infty)$ (turunan sisi kanan pada ujung), $f(x)\gt 0$, $f$ menurun ketat, dan $f'(0)=0$. Kita buktikan ada $c\gt 0$ dengan $f''(c)=0$.

Karena $f$ menurun ketat, MVT memberi suatu $u\gt 0$ dengan $f'(u)\lt 0$. Andaikan $f'(x)\le f'(u)\lt 0$ untuk seluruh $x\gt u$. MVT pada $[u,x]$ kemudian memberi $f(x)\le f(u)+f'(u)(x-u)$, yang menjadi negatif untuk $x$ besar. Ini bertentangan dengan $f\gt 0$.

Jadi ada $v\gt u$ dengan $f'(v)\gt f'(u)$. Fungsi $f'$ kontinu pada $[0,v]$ karena terdiferensiasi (dan turunan sisi kanan kedua di 0 memastikan kontinuitas relatif di ujung). Nilai $f'(u)$ lebih rendah dari nilai kedua ujung: $f'(0)=0$ dan $f'(v)\gt f'(u)$. Minimum global $f'$ dicapai di interior; Fermat memberi $f''(c)=0$.

Teorema ini menjamin nol turunan kedua, bukan otomatis perubahan tanda di titik tersebut. Contoh yang memenuhi syarat dan memang memiliki infleksi adalah $f(x)=1/(1+x^2)$ pada $[0,\infty)$.

Ketiga asumsi penting. Untuk $1-x^2$, positif gagal dan turunan kedua selalu −2. Untuk $x^2+1$, penurunan gagal dan turunan kedua selalu 2. Untuk $1/(x+1)$ pada domain tersebut, syarat $f'(0)=0$ gagal dan turunan kedua selalu positif.

**Rujukan:** R4, Bab 11 Lampiran hlm. 224–226, Teorema 4, soal 1–2 dan 6 hlm. 227.

## 7.1 D.3 — Komposisi, Jensen dan titik tengah

### Komposisi konveks

Misalkan $g:I\to J$ konveks dan $f:J\to\mathbb R$ konveks serta tidak menurun, dengan $I,J$ interval. Maka $f\circ g$ konveks.

Untuk $0\le t\le1$, konveksitas $g$ memberi $g((1-t)x+ty)\le(1-t)g(x)+tg(y)$. Titik ruas kanan berada di $J$ karena $J$ interval. Monotonisitas $f$ lalu memberi

```math
\begin{aligned}
f(g((1-t)x+ty))
&\le f((1-t)g(x)+tg(y))\\
&\le (1-t)f(g(x))+tf(g(y)).
\end{aligned}
```

Ketaksamaan terakhir dari konveksitas $f$. Urutan hipotesis tidak boleh diabaikan. Bila fungsi luar menurun, langkah pertama dapat berbalik arah.

Untuk fungsi dua kali terdiferensiasi, $(f\circ g)''=(f''\circ g)(g')^2+(f'\circ g)g''$. Jika $f'',g''\ge0$ serta $f'\ge0$, kedua suku tidak negatif. Ini pembuktian alternatif, tetapi memerlukan regularitas tambahan.

Contoh: $f(u)=u^2$ pada $[0,\infty)$, $g(x)=(x-1)^2+3$ pada $\mathbb R$. Fungsi luar meningkat dan konveks pada domain nilai $g$, sehingga komposisi konveks. Turunan kedua langsung juga positif.

Kebalikan urutan belum tentu berhasil: pada $I=[0,1]$, ambil $f(x)=x^2$ yang meningkat dan konveks, serta $g(u)=(u-1)^2$ konveks pada $[0,1]$ tetapi menurun. Komposisi $g\circ f=(x^2-1)^2$ memiliki turunan kedua $12x^2-4$, negatif dekat nol. Jadi tidak konveks pada interval penuh.

### Dari titik tengah ke bobot semua real

Konveksitas menjamin

```math
f((x+y)/2)\le[f(x)+f(y)]/2.
```

Apakah satu pengujian titik tengah cukup? Jika fungsi kontinu dan ketaksamaan titik tengah berlaku bagi semua $x,y$ dalam interval, jawabannya ya.

Buktikan terlebih dahulu untuk bobot dyadik, yaitu $k/2^n$. Kata *dyadik* berasal dari Yunani *dyas*, pasangan atau dua.

Untuk $n=0$, bobot hanya 0 dan 1, kesamaan. Andaikan ketaksamaan berlaku bagi semua bobot dengan penyebut $2^n$. Bobot dengan penyebut $2^{n+1}$ yang pembilangnya genap adalah kasus lama. Bobot pembilang ganjil adalah titik tengah dua bobot tetangga yang berasal dari tahap lama.

Misalnya bila bobot itu $t=(2k+1)/2^{n+1}$, dua tetangganya $s=k/2^n$ dan $r=(k+1)/2^n$. Titik interpolasi dengan bobot $t$ adalah titik tengah dari dua titik interpolasi berbobot $s,r$. Terapkan ketaksamaan titik tengah, lalu gunakan dua ketaksamaan induksi; koefisien hasil merupakan rata-rata dan kembali tepat $t$.

Maka ketaksamaan konveks berlaku pada semua bobot dyadik. Untuk bobot real $t\in[0,1]$, pilih bobot dyadik $t_n\to t$. Kontinuitas memberi limit ruas kiri dan kanan, sehingga ketaksamaan tetap benar. Jadi $f$ konveks.

Jika fungsi kontinu memenuhi ketaksamaan titik tengah ketat untuk titik berbeda, argumen ini memberi konveksitas lemah (limit ketaksamaan ketat dapat menjadi kesamaan). Namun segmen affine tidak mungkin ada karena akan menghasilkan kesamaan pada titik tengahnya. Dari teorema sebelumnya, fungsi konveks ketat.

Tanpa asumsi regularitas seperti kontinuitas, bukti menuju bobot real ini tidak tersedia. Jangan mengklaim semua fungsi yang memenuhi ketaksamaan titik tengah pasti konveks pada bobot real hanya dengan pembulatan desimal.

### Ketaksamaan Jensen

Ketaksamaan Jensen dinamai dari Johan Jensen. Ia menggeneralisasi dua bobot menjadi sembarang jumlah hingga bobot yang tidak negatif dengan jumlah 1.

Jika $f$ konveks pada interval $I$, $x_1,\ldots,x_n\in I$, dan $p_i\ge0$ dengan $\sum_i p_i=1$, maka

```math
f\left(\sum_{i=1}^np_ix_i\right)
\le\sum_{i=1}^np_if(x_i).
```

Rata-rata berbobot terletak di antara titik terkecil dan terbesar: kalikan $\min_i x_i\le x_i\le\max_i x_i$ dengan $p_i\ge0$ lalu jumlahkan. Jadi seluruh argumen berada dalam domain interval.

Bukti induksi: untuk dua bobot, definisi. Abaikan bobot nol, dan anggap $n\ge3$. Tulis $t=p_1+\cdots+p_{n-1}\in(0,1)$ dan

```math
z=\frac1t\sum_{i=1}^{n-1}p_ix_i\in I.
```

Karena $p_n=1-t$, pertidaksamaan dua titik memberi

```math
f(tz+(1-t)x_n)\le tf(z)+(1-t)f(x_n).
```

Hipotesis induksi pada bobot $p_i/t$ memberi $tf(z)\le\sum_{i=1}^{n-1}p_if(x_i)$. Gabungkan untuk memperoleh Jensen.

Jika $f$ konveks ketat dan semua bobot positif, kesamaan terjadi tepat bila semua $x_i$ sama. Buktinya dengan induksi: jika nilai dalam kelompok pertama tidak semuanya sama maka langkah induksi ketat; jika semua sama namun berbeda dari $x_n$, pertidaksamaan dua titik ketat. Bila semua sama, kesamaan langsung.

Untuk fungsi konkaf, terapkan Jensen pada $-f$ untuk mendapatkan arah kebalikan. Untuk fungsi konveks lemah, kesamaan dapat terjadi juga pada titik-titik berbeda jika fungsi affine pada selang yang memuatnya.

Contoh $f(x)=x^2$ dan bobot $1/4,1/2,1/4$ pada titik $-2,1,4$. Rata-rata berbobot $1$, kuadratnya 1; rata-rata kuadrat adalah $4/4+1/2+16/4=11/2$. Maka $1\le11/2$. Ketaksamaan ketat karena titik berbeda dan bobot semuanya positif.

Contoh dengan fungsi konkaf $\ln x$ pada $x\gt 0$ (karena turunan kedua $-1/x^2\lt 0$). Jensen memberi $\ln((x+y)/2)\ge(\ln x+\ln y)/2$. Karena eksponensial meningkat, $(x+y)/2\ge\sqrt{xy}$, ketaksamaan AM–GM. Persamaan terjadi tepat saat $x=y$. Ini merupakan pembuktian kalkulus dari hasil yang juga telah kita pelajari pada Precalculus.

### Satu aplikasi sekan dan Bernoulli

Jika $f$ konveks dan $f(0)=0$, untuk $0\lt x\lt y$ dalam domain, urutan kemiringan memberi $f(x)/x=s(0,x)\le s(0,y)=f(y)/y$. Pada konveks ketat, pertidaksamaan ketat. Tanpa nilai pusat nol, sifat ini tidak otomatis: $f(x)=1+x^2$ konveks ketat tetapi $f(x)/x=x+1/x$ turun pada $(0,1)$.

Untuk $f(x)=(1+x)^n$ di $x\gt -1$, $n$ bilangan bulat $n\ge2$, turunan kedua $n(n-1)(1+x)^{n-2}\gt 0$. Tangen di 0 bernilai $1+nx$, sehingga $(1+x)^n\gt 1+nx$ bila $x\ne0$ dan $x\gt -1$. Untuk $n=1$, fungsi affine sehingga selalu kesamaan; syarat ini harus disebut. Ini adalah ketaksamaan Bernoulli dalam versi yang diperoleh dari garis penyangga.

**Rujukan:** R4, Bab 11 soal 64–65 hlm. 215 dan Lampiran, soal 3–5, 7–8 hlm. 227–228. Bentuk Jensen lemah dan syarat kesamaan disesuaikan dengan konvensi Math-Machine.

## 7.1 D.4 — Interior, ujung, turunan satu sisi dan epigraf

### Turunan satu sisi pada fungsi konveks

Andaikan $f$ konveks, bernilai real hingga pada interval terbuka $I$. Pada setiap titik interior $a$, turunan kiri dan kanan hingga selalu ada, meskipun tidak harus sama.

Untuk $h\gt 0$ kecil, $s(a,a+h)$ tidak menurun bila $h$ bertambah, menurut urutan tiga sekan. Tetapkan titik $l\lt a\lt r$ di interval. Untuk $a+h\lt r$,

```math
s(l,a)\le s(a,a+h)\le s(a,r).
```

Jadi ketika $h\downarrow0$, kemiringan sekan kanan monoton dan terbatas atas/bawah oleh bilangan hingga. Dari kelengkapan, limitnya ada dan hingga; inilah $f'_+(a)$.

Demikian pula kemiringan $s(a-h,a)$ meningkat menuju supremum ketika $h\downarrow0$, dengan batas yang sama. Limitnya $f'_-(a)$ hingga. Karena $s(a-h,a)\le s(a,a+k)$ untuk $h,k\gt 0$, di limit diperoleh

```math
f'_-(a)\le f'_+(a).
```

Untuk $a\lt b$ interior, urutan sekan dan limit lokal juga memberi

```math
f'_+(a)\le s(a,b)\le f'_-(b).
```

Akibatnya fungsi turunan kanan dan turunan kiri masing-masing tidak menurun. Bila kedua turunan satu sisi di $a$ sama, turunan biasa ada; bila berbeda, grafik mempunyai sudut.

Contoh $f(x)=|x|$ konveks: dari kiri nol, kemiringannya −1; dari kanan +1, sehingga turunan biasa tidak ada di nol. Konveksitas tidak menjamin kemulusan semua titik.

### Kontinuitas interior

Dari pembatasan sekan oleh bilangan hingga, untuk $h\gt 0$ cukup kecil,

```math
|f(a+h)-f(a)|=h|s(a,a+h)|
\le h\max(|s(l,a)|,|s(a,r)|).
```

Untuk $h\lt 0$, gunakan kemiringan sekan kiri dan batas yang sama. Maka galat menuju nol. Jadi fungsi konveks lemah yang bernilai real hingga **selalu kontinu di setiap titik interior**.

Tidak perlu mengasumsikan kontinuitas secara terpisah di interior setelah kita mengetahui konveksitas. Ini berbeda dari bukti konveks dari titik tengah saja, yang pada tahap lebih awal membutuhkan kondisi regularitas tambahan.

### Turunan satu sisi dan kontinuitas turunannya

Pada interior, tulis $R(a)=f'_+(a)$ dan $L(a)=f'_-(a)$.

Untuk $x\gt a$ dekat $a$, kita mempunyai $R(x)\ge R(a)$. Tetapkan $b\gt a$ yang lebih kanan dari $x$. Urutan sekan memberi $R(x)\le s(x,b)$. Ketika $x\to a^+$, kontinuitas interior memberi $s(x,b)\to s(a,b)$. Jadi limit kanan $R$ berada di antara $R(a)$ dan $s(a,b)$ untuk setiap $b\gt a$. Ketika $b\downarrow a$, $s(a,b)\to R(a)$. Maka

```math
\lim_{x\to a^+}R(x)=R(a).
```

Untuk $x\lt a$, $R(x)\le s(x,a)$, dan ketika $x\to a^-$, batas kanan menuju $L(a)$. Untuk batas sebaliknya, tetap pilih $b\lt a$ dengan $b\lt x$. Kemiringan $s(b,x)\le L(x)\le R(x)$. Ketika $x\to a^-$, lalu $b\uparrow a$, diperoleh limit kiri $R$ sekurang-kurangnya $L(a)$. Jadi

```math
\lim_{x\to a^-}R(x)=L(a).
```

Kedua limit ada hingga karena $R$ monoton lokal dan dibatasi oleh sekan di lingkungan. Dengan demikian $R$ kontinu di $a$ jika dan hanya jika $R(a)=L(a)$, yaitu tepat ketika $f$ terdiferensiasi di $a$. Pernyataan analog untuk $L$ dengan arah kiri dan kanan bertukar.

### Menyatukan dua bagian konveks

Misalkan $f$ konveks pada $[a,b]$, $g$ konveks pada $[b,c]$, $f(b)=g(b)$ dan kedua turunan satu sisi ujung yang relevan hingga dengan $f'_-(b)\le g'_+(b)$.

Untuk titik $x\lt b\lt y$,

```math
s_f(x,b)\le f'_-(b)\le g'_+(b)\le s_g(b,y).
```

Sekan lintas sambungan $s_h(x,y)$ dari fungsi gabungan adalah rata-rata berbobot dari dua sekan tersebut, sehingga terletak di antara keduanya.

Untuk sebarang tiga titik $r\lt s\lt t$, jika seluruhnya di satu bagian, urutan sekan sudah diketahui. Jika $r\lt s\le b\lt t$, kemiringan $s_h(r,s)\le s_f(s,b)$ bila $s\lt b$; sekan lintas dari $s$ ke $t$ adalah rata-rata antara $s_f(s,b)$ dan $s_g(b,t)$, yang tidak kurang dari $s_f(s,b)$. Jika $s=b$, langsung dari ketaksamaan lintas. Kasus $r\lt b\le s\lt t$ simetris. Maka $s_h(r,s)\le s_h(s,t)$ pada semua kasus, dan fungsi gabungan konveks.

Contoh $h(x)=x^2$ pada $x\le1$ dan $h(x)=4x-3$ pada $x\ge1$. Nilai sambung 1; kemiringan kiri 2, kanan 4. Fungsi gabungan konveks lemah, bukan konveks ketat di bagian garis lurus. Jika bagian kanan diganti $x$ (nilai sambung masih 1), kemiringan kanan 1 kurang dari kiri 2; konveksitas gagal.

### Kontinuitas pada ujung domain

Pada interval tertutup $[a,b]$, fungsi konveks bernilai real hingga mungkin tidak kontinu di ujung. Contoh

```math
f(x)=
\begin{cases}
3,&x=0,\\
0,&0\lt x\le1.
\end{cases}
```

Setiap pasangan yang tidak menyertakan nol menghasilkan kesamaan; pasangan yang menyertakan nol mempunyai sekan dengan ketinggian tak negatif, sedangkan grafik interior nol. Fungsi konveks, tetapi $\lim_{x\to0^+}f(x)=0\ne f(0)=3$.

Secara umum dekat ujung kiri $a$, nilai interior mempunyai limit satu sisi hingga. Untuk melihatnya, tetap ambil $a\lt u\lt v\lt b$. Batas atas $f(x)$ untuk $a\lt x\lt u$ diperoleh dari sekan $[a,u]$, dan batas bawah dari urutan $s(x,u)\le s(u,v)$, yaitu $f(x)\ge f(u)-(u-x)s(u,v)$. Kedua batas hingga pada lingkungan tersebut.

Selain itu, $s(x,u)$ tidak menurun ketika $x$ meningkat menuju $u$. Ketika $x\downarrow a$, slope tersebut monoton dan terbatas hingga (karena $f(x)$ terbatas dan $u-x$ menjauh dari nol), sehingga memiliki limit hingga. Dari $f(x)=f(u)-(u-x)s(x,u)$, limit $f(x)$ juga ada hingga.

Dari sekan antara $a$ dan $u$, ketika $x\downarrow a$, batas atas sekan menuju $f(a)$. Maka

```math
\lim_{x\to a^+}f(x)\le f(a).
```

Jadi ketidaklanjutan di ujung kiri hanya boleh berupa nilai ujung yang lebih tinggi dari limit interior. Argumen cermin untuk kanan memberi $\lim_{x\to b^-}f(x)\le f(b)$. Menurunkan nilai ujung ke bawah limit dapat melanggar konveksitas. Untuk fungsi konkaf, semua arah ketaksamaan dibalik.

Turunan satu sisi di ujung tidak harus hingga, bahkan jika fungsi kontinu. Contoh $-\sqrt{x}$ konveks pada $[0,1]$, tetapi turunan kanan di 0 menuju $-\infty$. Oleh sebab itu teorema turunan satu sisi hingga di atas hanya untuk titik interior.

### Dua fungsi konveks ketat dengan titik temu teratur

Ambil $f(x)=x^2$ dan $g(x)=x^2+\epsilon\sin^2(\pi x)$ pada $\mathbb R$, dengan $0\lt \epsilon\lt 1/\pi^2$. Kedua fungsi konveks ketat: $f''=2\gt 0$ dan

```math
g''(x)=2+2\epsilon\pi^2\cos(2\pi x)\gt 0
```

karena $1-\epsilon\pi^2\gt 0$. Mereka sama tepat ketika $\sin(\pi x)=0$, yakni $x$ bilangan bulat. Jadi dua fungsi konveks ketat dapat memiliki tak hingga banyak titik potong; jangan mengacaukan ini dengan teorema tentang setiap garis tangen menyentuh satu grafik.

### Epigraf

*Epigraph* berasal dari Yunani *epi*, di atas, dan *graphein*, menulis. Epigraf fungsi $f:I\to\mathbb R$ adalah himpunan titik bidang di atas atau pada grafik:

```math
E_f=\{(x,y):x\in I,\ y\ge f(x)\}.
```

Himpunan bagian bidang disebut konveks jika ia mengandung seluruh segmen yang menghubungkan setiap dua anggotanya.

Klaim: $E_f$ konveks jika dan hanya jika $f$ konveks lemah.

Jika $f$ konveks, ambil dua titik $(x_1,y_1),(x_2,y_2)\in E_f$. Untuk $0\le t\le1$,

```math
\begin{aligned}
(1-t)y_1+ty_2
&\ge(1-t)f(x_1)+tf(x_2)\\
&\ge f((1-t)x_1+tx_2).
\end{aligned}
```

Absis ruas gabungan berada di $I$, sehingga setiap titik segmen termasuk epigraf. Sebaliknya, jika epigraf konveks, pilih dua titik pada grafik sendiri, yaitu $(x_i,f(x_i))$. Setiap titik pada segmennya termasuk epigraf, sehingga definisi konveks fungsi terpenuhi.

Bukti hanya memberikan konveksitas **lemah**, tidak ketat. Bahkan epigraf sebuah fungsi konveks ketat tetap memuat garis vertikal yang seluruh titiknya berada di epigraf.

Misalnya $f(x)=x^2$ mempunyai epigraf konveks. Untuk $g(x)=-x^2$, ambil titik grafik $(-1,-1)$ dan $(1,-1)$. Titik tengah $(0,-1)$ berada di bawah $g(0)=0$, sehingga epigraf tidak konveks. Sebaliknya hipograf (himpunan di bawah grafik) dari fungsi konkaf merupakan himpunan konveks, melalui tanda berlawanan.

**Rujukan:** R4, Bab 11 Lampiran soal 9–13 hlm. 228–229 (turunan satu sisi, kekompakan domain interior/ujung, konveksitas lemah, titik potong teratur dan epigraf). Pembuktian dan contoh disusun ulang dengan konvensi ketaksamaan yang telah dinyatakan.


## Latihan konveksitas


### A — Konveksitas dan kekonkavan

1. Menurut konvensi Math-Machine, apakah fungsi $f(x)=4x-2$ konveks ketat?
2. Buktikan $f(x)=3x^2-2x+7$ konveks ketat langsung dengan definisi.
3. Untuk $f(x)=x^2$ dan $a=-2,b=1,c=4$, hitung tiga sekan dan periksa urutannya.
4. Buktikan fungsi $f(x)=x^4+2$ konveks ketat meskipun turunan kedua nol di 0.
5. Tentukan konveksitas $f(x)=-x^2+4x$ pada $\mathbb R$.
6. Cari garis penyangga tangen $f(x)=2x^2+1$ pada $a=3$ dan buktikan langsung.
7. Jika $f$ terdiferensiasi dan $f'(a)=f'(b)$ pada $a\lt b$, serta $f$ konveks, apa bentuk $f$ di $[a,b]$?
8. Bisa tidak fungsi mempunyai $f''(a)=0$ tetapi tidak ada infleksi?
9. Bisa tidak fungsi mempunyai infleksi tetapi turunan kedua tidak ada di titik infleksi?
10. Analisis kekonkavan $f(x)=x^4-6x^2$.
11. Analisis konveksitas $f(x)=1/(1+x^2)$ serta titik infleksi.
12. Tentukan konveksitas dan nilai infleksi $f(x)=x^3+3x^2+2$.
13. Jika garis lurus memotong grafik fungsi terdiferensiasi pada tiga absis berbeda, buktikan terdapat tangen yang berpotongan lagi dengan grafik.
14. Beri contoh fungsi konveks ketat positif menurun pada $[0,\infty)$ yang tidak memenuhi $f'(0)=0$ dan tidak punya nol turunan kedua.

### B — Komposisi dan Jensen

15. Buktikan $f(x)=(x^2+2)^2$ konveks dengan komposisi dan periksa turunan kedua.
16. Beri contoh komposisi dua fungsi konveks yang tidak konveks karena fungsi luar menurun pada daerah relevan.
17. Buktikan ketaksamaan bobot $3/4$ dari ketaksamaan titik tengah saja.
18. Mengapa perturbasi bobot dari dyadik ke real dengan kontinuitas tidak otomatis mempertahankan tanda ketat?
19. Gunakan Jensen untuk kuadrat pada titik $-1,2,5$ dengan bobot $1/2,1/4,1/4$.
20. Dengan fungsi $\sqrt{x}$ pada $x\gt 0$, gunakan Jensen pada bobot $1/3$ untuk titik 1,4,16.
21. Untuk $f(x)=x^3$ pada $x\ge0$, buktikan $f(x)/x$ meningkat pada $(0,\infty)$ tanpa mendiferensiasi rasio.
22. Dari tangen $f(x)=(1+x)^5$ di 0, buktikan ketaksamaan Bernoulli pada $x\gt -1$.

### C — Interior, ujung dan epigraf

23. Tentukan turunan satu sisi $f(x)=|x-3|+2x$ di $a=3$.
24. Jika $f$ konveks pada interval terbuka yang memuat 1, 2, 4, dengan $f(1)=0$, $f(2)=3$, $f(4)=11$, batasi turunan kiri/kanan di 2.
25. Mengapa fungsi konveks real hingga kontinu di interior?
26. Fungsi $f(x)=x^2$ pada $[0,2]$ dan $g(x)=mx+4-2m$ pada $[2,4]$. Nilai sambung cocok. Untuk $m$ mana gabungan konveks?
27. Berikan contoh fungsi konveks pada $[0,2]$ yang tidak kontinu di ujung kanan.
28. Dapatkah fungsi konveks real hingga di $[0,1]$ memiliki $f(0)\lt \lim_{x\to0^+}f(x)$?
29. Buktikan $f(x)=x^2$ memiliki epigraf konveks dengan menghitung selisih bobot dua titik.
30. Apakah hipograf $f(x)=x^2$ konveks?
31. Cari batas epsilon positif agar $g(x)=x^2+\epsilon\sin^2(2\pi x)$ konveks ketat, dan titik temu dengan $f=x^2$.
32. Jika $R=f'_+$ dari fungsi konveks interior, apa hubungan limit kiri $R$ di $a$ dengan $f'_-(a)$?
33. Misalkan $f$ konveks pada interval terbuka dan $f'_+$ kontinu di $a$. Apakah $f$ terdiferensiasi di $a$?

## Kunci latihan konveksitas

1. Tidak, setiap bobot memberi kesamaan. Fungsi affine konveks dan konkaf lemah.

2. Selisih ruas kanan dan kiri adalah $3t(1-t)(x-y)^2\gt 0$ untuk $x\ne y$, $0\lt t\lt 1$, karena suku affine saling membatalkan.

3. $s(a,b)=(-3)/3=-1$, $s(a,c)=12/6=2$, $s(b,c)=15/3=5$. Urutan ketat benar.

4. $f'=4x^3$ meningkat ketat pada seluruh garis, sehingga teorema konveks ketat berlaku.

5. $f''=-2\lt 0$; konkaf ketat.

6. $f(3)=19$, $f'(3)=12$, tangen $T=19+12(x-3)=12x-17$. Selisih $2x^2+1-T=2(x-3)^2\ge0$.

7. $f'$ tidak menurun dan memiliki nilai ujung sama, sehingga konstan di seluruh interval. MVT membuat $f$ affine di sana.

8. Bisa, $f(x)=(x-a)^6$ memiliki turunan kedua nol di $a$ namun konveks ketat di seluruh garis.

9. Bisa, $f(x)=x|x|$ konkaf di kiri dan konveks di kanan; turunan ada di nol tetapi turunan kedua tidak.

10. $f''=12x^2-12$, negatif pada $(-1,1)$ dan positif di luar. Infleksi pada $x=\pm1$ dengan nilai $-5$.

11. $f''=2(3x^2-1)/(1+x^2)^3$. Fungsi konkaf di $(-1/\sqrt3,1/\sqrt3)$ dan konveks di luar. Titik infleksi $(\pm1/\sqrt3,3/4)$.

12. $f''=6x+6$, negatif pada $x\lt -1$, positif pada $x\gt -1$. Infleksi $(-1,4)$.

13. Untuk $a\lt b\lt c$ segaris, gunakan $u(x)=(f(x)-f(a))/(x-a)$ pada $[b,c]$. Rolle memberi $u'(r)=0$ sehingga $f'(r)=s(a,r)$; tangen di $r$ melewati titik $(a,f(a))$.

14. $f(x)=1/(x+2)$, $f'(0)=-1/4$, $f''=2/(x+2)^3\gt 0$.

15. $g=x^2+2$ konveks bernilai positif; $u^2$ konveks meningkat pada domain positif. Maka komposisi konveks. $f''=12x^2+8\gt 0$.

16. Ambil $g(x)=x^2$ untuk $x\in[-1,1]$, fungsi luar $f(u)=(u-2)^2$ pada $[0,1]$. Komposisi $(x^2-2)^2$ punya $f''$ komposisi $12x^2-8\lt 0$ dekat 0.

17. Tulis titik $x/4+3y/4$ sebagai titik tengah $y$ dan $(x+y)/2$. Terapkan ketaksamaan dua kali: $f(x/4+3y/4)\le[f(y)+f((x+y)/2)]/2\le f(x)/4+3f(y)/4$.

18. Limit suku positif dapat menjadi nol. Contoh $1/n\gt 0$ tetapi limit 0. Jadi mula-mula simpulkan versi lemah, lalu gunakan larangan segmen affine bila ketaksamaan titik tengah ketat.

19. Rata-rata $-1/2+2/4+5/4=5/4$, kuadrat $25/16$. Rata-rata kuadrat $1/2+4/4+25/4=31/4$. Maka $25/16\lt 31/4$.

20. Fungsi akar konkaf; rata-rata titik 7, rata-rata akar $(1+2+4)/3=7/3$. Maka $\sqrt7\ge7/3$, ketat karena ketiga titik berbeda.

21. $f(0)=0$ dan $f'$ meningkat ketat di $[0,\infty)$, sehingga konveks ketat. Urutan kemiringan sekan dari 0 memberi hasil.

22. $f''=20(1+x)^3\gt 0$, jadi tangen $1+5x$ berada di bawah grafik, ketat untuk $x\ne0$.

23. Kiri $-1+2=1$, kanan $1+2=3$. Keduanya hingga dan berurutan, namun tidak sama.

24. $s(1,2)=3$, $s(2,4)=4$. Maka $3\le f'_-(2)\le f'_+(2)\le4$.

25. Kemiringan sekan lokal di sekitar $a$ dibatasi oleh sekan menuju dua titik tetap $l\lt a\lt r$. Galat fungsi $\le C|h|$, menuju nol.

26. Turunan kiri di 2 adalah 4, kanan $m$. Syarat sambung $m\ge4$ cukup. Jika $m\lt 4$, urutan kemiringan dekat titik sambung gagal, maka syarat perlu juga.

27. $f(x)=0$ untuk $x\lt 2$, $f(2)=5$. Sekan antara titik interior memenuhi kesamaan; bila memakai ujung, sekan tidak negatif dan interior nol, sehingga konveks. Limit kiri di 2 nol.

28. Tidak. Dari pertidaksamaan sekan antara 0 dan sebuah titik tetap interior, ketika $x\downarrow0$ didapat limit interior $\le f(0)$.

29. Untuk $y_i\ge x_i^2$, tinggi gabungan minimal $(1-t)x_1^2+tx_2^2$. Selisih dari $((1-t)x_1+tx_2)^2$ adalah $t(1-t)(x_1-x_2)^2\ge0$.

30. Tidak. Titik $(-2,4)$ dan $(2,4)$ berada di grafik, tetapi titik tengah $(0,4)$ di atas $f(0)=0$ sehingga bukan hipograf.

31. $g''=2+8\epsilon\pi^2\cos(4\pi x)$, jadi cukup $0\lt \epsilon\lt 1/(4\pi^2)$. Kesamaan dengan $f$ ketika $2\pi x=k\pi$, yakni $x=k/2$ untuk bilangan bulat $k$.

32. Limit kiri $R$ adalah $f'_-(a)$, melalui batas $s(b,x)\le R(x)\le s(x,a)$ saat $b\lt x\lt a$, diikuti $x\to a^-$ dan $b\uparrow a$.

33. Ya. Limit kiri fungsi turunan kanan sama dengan $f'_-(a)$, dan kontinuitas membuatnya sama dengan $f'_+(a)$. Maka dua turunan satu sisi sama.

## 7.1 D.5 — Evaluasi integratif Bab 7

Selesaikan tanpa membuka kunci. Pada soal bukti nyatakan hipotesis setiap teorema yang digunakan, bukan hanya namanya; pada soal sketsa nyatakan domain, interval monoton, titik ekstrem dan konveksitas bila diminta.

1. Cari semua kandidat ekstrem $f(x)=x^3-3x$ pada $[-3,2]$, lalu nilai ekstrem global.
2. Cari titik minimum global dan jelaskan apakah Fermat berlaku untuk $f(x)=|x-2|$ pada $[-1,5]$.
3. Buktikan tidak boleh membuang kontinuitas di ujung dari Rolle: buat contoh pada $[0,1]$.
4. Gunakan Rolle untuk menunjukkan bahwa persamaan $x^5+2x=7$ memiliki tepat satu solusi real.
5. Untuk $f(x)=3x^2-x$ pada $[1,3]$, cari titik MVT.
6. Jika $f'(x)=g'(x)$ pada interval dan $f(2)=4,g(2)=9$, simpulkan hubungan fungsi.
7. Jika $|f(x)-f(y)|\le3|x-y|^2$ untuk semua $x,y$ di suatu interval, buktikan $f$ konstan.
8. Jika $f$ terdiferensiasi pada $(0,\infty)$, $|f'|\le4$, dan $f(1)=7$, beri batas untuk $f(3.5)$.
9. Cari interval monoton dan ekstrem lokal $f(x)=x^3-12x$.
10. Apakah $f''(0)=0$ cukup mengidentifikasi ekstrem? Beri tiga contoh pembeda dengan $f'(0)=0$.
11. Polinomial bukan nol derajat 5 memiliki berapa akar real berbeda paling banyak? Jelaskan via Rolle.
12. Jika $f:[0,1]\to[0,1]$ kontinu dan terdiferensiasi di interior, $f'(x)\ne1$, buktikan ada tepat satu titik tetap.
13. Jika $f$ kontinu di 0 dan terdiferensiasi pada lingkungan berlubang, serta $f'(x)\to6$, carilah $f'(0)$.
14. Bisa tidak $f'$ mempunyai nilai −1 untuk semua $x\lt 0$ dan 1 untuk semua $x\gt 0$ pada lingkungan fungsi yang terdiferensiasi di nol?
15. Jika $f'(1)=8$ dan $f'(4)=-2$ untuk fungsi diferensiabel pada interval yang memuat keduanya, jamin nilai turunan 5.
16. Gunakan Cauchy MVT untuk $f=x^3$, $g=x$ pada $[0,3]$ dan cari saksi.
17. Hitung $\lim_{x\to2}(x^4-16)/(x^2-4)$ dengan L'Hôpital dan faktorisasi.
18. Hitung $\lim_{x\to+\infty}\ln x/x$ dengan pemeriksaan hipotesis.
19. Hitung $\lim_{x\to0^+} x\ln(2x)$.
20. Untuk $f(x)=2/(1+x^2)$, tentukan lokasi maksimum global, interval konveks/konkaf dan infleksi.
21. Cari tangen penyangga $f(x)=x^2-4x$ di 3, dan sisa fungsi dari tangen.
22. Gunakan Jensen untuk fungsi kuadrat pada $x=1,y=7$ dengan bobot $3/4$ dan $1/4$.
23. Sambungkan $f(x)=x^2-1$ pada $[-1,1]$ dengan $g(x)=m(x-1)$ pada $[1,3]$. Kapan konveks dan kapan terdiferensiasi di sambungan?
24. Berikan contoh fungsi kontinu dan terbatas pada interval tertutup yang tidak terbatas tetapi tidak seragam kontinu. Mengapa hal seperti ini tidak mungkin terjadi pada interval tertutup **dan** terbatas?
25. Optimisasi: keliling persegi panjang $36$ m. Tentukan panjang dan lebar yang memaksimalkan luas.
26. Frasa 'f naik di a' tidak sama dengan 'f naik pada suatu lingkungan a'. Buktikan dengan contoh $F(x)=x/3+x^2\sin(1/x)$, $F(0)=0$.
27. Jika $f$ kontinu pada interval tertutup dan setiap titik adalah maksimum lokal, tunjukkan $f$ konstan.
28. Jika $f$ kontinu pada $[a,b]$ dan terdiferensiasi $n$ kali di interior, dengan nol pada $n+1$ titik berbeda, buktikan ada titik yang memenuhi $f^{(n)}=0$.
29. Jika $f$ mempunyai limit real hingga pada $x\to+\infty$ dan $f'(x)\to L$ hingga, buktikan $L=0$.
30. Jika $f$ kontinu dan memiliki lokal minimum atau maksimum pada setiap titik interval, tetapi tidak konstan, jelaskan cara memperoleh kontradiksi dengan interval bersarang.

## Pembahasan evaluasi integratif

1. Kandidat ujung −3,2 dan stasioner −1,1. Nilai masing-masing −18,2,2,−2. Maksimum 2 dicapai pada −1 dan 2; minimum −18 pada −3.

2. Minimum 0 di 2; fungsi tidak terdiferensiasi di titik sudut itu, maka hipotesis Fermat tidak tersedia. Maksimum 3 di kedua ujung.

3. $f(x)=x$ pada $0\le x\lt 1$, $f(1)=0$. Nilai ujung sama dan turunannya 1 di interior, namun fungsi tidak kontinu di 1.

4. Fungsi $F(x)=x^5+2x-7$ kontinu, $F(1)=-4$ dan $F(2)=29$, jadi akar ada. Jika dua akar berbeda, Rolle memberi $F'=0$ di antaranya, tetapi $5x^4+2\gt 0$. Kontradiksi.

5. Selisih nilai 24−2=22, dibagi 2 menghasilkan 11. $f'=6x-1$, maka $c=2$.

6. $(f-g)'=0$. MVT menjadikan selisih konstan pada interval; nilainya −5 di 2. Maka $f=g-5$.

7. Untuk $x$ interior, hasil bagi selisih bernilai mutlak $\le3|h|\to0$, sehingga $f'=0$. Ketaksamaan awal memastikan kontinuitas di seluruh domain termasuk ujung; MVT memberi konstan.

8. MVT memberi $|f(3.5)-7|\le 4\cdot2.5=10$. Maka $-3\le f(3.5)\le17$.

9. $f'=3(x-2)(x+2)$ positif pada $(-\infty,-2)$ dan $(2,\infty)$, negatif di antaranya. Maksimum lokal $f(-2)=16$, minimum lokal $f(2)=-16$. Tidak ada ekstrem global di seluruh garis.

10. Tidak. $x^4$ punya minimum, $-x^4$ punya maksimum, $x^3$ tidak memiliki ekstrem lokal, semua memiliki dua turunan nol di pusat.

11. Paling banyak 5; bila 6 atau lebih, Rolle berulang memaksa turunan ke-5 memiliki akar, padahal turunan tersebut konstanta tidak nol.

12. Untuk $F=f-x$, $F(0)\ge0$ dan $F(1)\le0$, jadi IVT memberi akar. Jika dua akar, Rolle memberi $F'=0$, yakni $f'=1$, kontradiksi.

13. Dari teorema ekstensi MVT, $f'(0)=6$.

14. Tidak. Versi satu sisi ekstensi akan memberi hasil bagi kiri −1 dan kanan 1, bertentangan diferensiabilitas. Darboux juga melarang lompatan demikian.

15. Darboux memberi suatu $c\in(1,4)$ dengan $f'(c)=5$ tanpa asumsi kontinuitas turunan.

16. Rasio perubahan $27/3=9$. Turunan rasio $3c^2=9$ memberi $c=\sqrt3\in(0,3)$.

17. Rasio turunan $4x^3/(2x)=2x^2\to8$. Faktorisasi memberi $x^2+4$ pada jendela berlubang, limit 8.

18. Bentuk ∞/∞, penyebut turunan 1 tidak nol; rasio $1/x\to0$. Maka limit 0.

19. Ubah menjadi $\ln(2x)/(1/x)$, bentuk −∞/+∞. Rasio turunan $(1/x)/(-1/x^2)=-x\to0$.

20. $f'=-4x/(1+x^2)^2$, maksimum 2 di 0. $f''=4(3x^2-1)/(1+x^2)^3$, konkaf di $(-1/\sqrt3,1/\sqrt3)$, konveks di luar, infleksi $(\pm1/\sqrt3,3/2)$.

21. $f(3)=-3$, $f'(3)=2$, $T=2x-9$. Sisa $x^2-6x+9=(x-3)^2\ge0$.

22. Rata-rata $5/2$, kuadrat $25/4$. Rata-rata kuadrat $3/4+49/4=13$. Ketaksamaan $25/4\lt 13$.

23. Nilai sambung nol. Konveks jika dan hanya jika $m\ge2$. Terdiferensiasi tepat jika $m=2$.

24. $f(x)=\sin(x^2)$ pada $[0,\infty)$ mempunyai pasangan $x_n=\sqrt{2\pi n+\pi/2}$, $y_n=\sqrt{2\pi n+3\pi/2}$ dengan jarak menuju nol dan galat keluaran 2. Heine–Cantor menjamin fungsi kontinu pada interval tertutup dan terbatas seragam kontinu, jadi contoh tersebut tidak bisa dipindahkan ke interval kompak.

25. Dengan $x$ panjang, sisi lain $18-x$, domain $[0,18]$ untuk kasus batas degenerat. Luas $18x-x^2$, turunan $18-2x=0$ di 9, kedua ujung bernilai 0, maksimum 81 m² saat persegi sisi 9 m.

26. $F'(0)=1/3\gt 0$ menjamin kenaikan terhadap pusat. Pada $x_n=1/(2\pi n)$, $F'(x_n)=-2/3\lt 0$, sehingga tidak monoton meningkat pada lingkungan mana pun di sekitar nol.

27. Andaikan ada $p\lt q$ dengan $f(p)\lt f(q)$. Pilih $T$ di antaranya dan ambil nol terakhir dari $f(x)-T$ di $[p,q]$, ada karena himpunan level tak kosong, tertutup dan terbatas. Di kanannya hingga q, fungsi lebih besar dari $T$ oleh IVT; jadi titik itu bukan maksimum lokal. Jika nilai menurun dari kiri ke kanan, cerminkan interval. Kontradiksi.

28. Urutkan titik nol. Rolle pada setiap selang berturutan memberi sedikitnya $n$ titik nol $f'$. Ulangi pada selang antara titik nol turunan; setiap turunan terdiferensiasi berikutnya pada interior dan karena itu kontinu pada selang-selang tertutup yang dipakai. Setelah $n$ kali tersisa sedikitnya satu nol $f^{(n)}$.

29. MVT pada $[x,x+1]$ memberi $f(x+1)-f(x)=f'(c_x)$ untuk $c_x\in(x,x+1)$. Ruas kiri menuju nol sementara $c_x\to\infty$, sehingga $L=0$.

30. Ambil $[p,q]$ dengan nilai ujung berbeda, refleksikan tanda fungsi jika perlu. Dengan IVT, ganti oleh subinterval dengan ujung $u,v$ sehingga $f(u)\lt f(x)\lt f(v)$ untuk seluruh interior: pilih pertama kalinya level atas tercapai lalu terakhir kalinya level bawah tercapai sebelumnya. Kontinuitas seragam memungkinkan membagi interval ke bagian lebih pendek dari setengah panjangnya dengan osilasi nilai kurang dari setengah beda ujung. Setelah memperhitungkan kenaikan bersih, ada salah satu bagian **yang tidak menyentuh ujung** dengan nilai kanan lebih besar dari kiri: dua bagian ujung secara bersama tidak dapat menjelaskan seluruh kenaikan karena masing-masing osilasi kurang dari separuh. Terapkan pemilihan level kembali pada bagian itu. Ulangi untuk memperoleh interval bersarang yang panjangnya menuju nol dan masing-masing terletak ketat di interior sebelumnya, dengan nilai interior di antara nilai ujung. Titik bersama berada di interior setiap interval, dan mempunyai titik di sekelilingnya dengan nilai fungsi lebih kecil serta lebih besar seberapa dekat pun. Ia bukan ekstrem lokal, kontradiksi.


## Cek penguasaan

Anda siap lanjut apabila dapat membedakan ekstrem lokal dan global, menggunakan Fermat, Rolle dan MVT hanya ketika hipotesis terpenuhi, membuktikan kenaikan dan ketunggalan akar, mengenali contoh penyangkal, menerapkan Cauchy dan L'Hôpital tanpa membagi nol, serta menentukan konveksitas melalui kemiringan sekan, turunan, Jensen dan penyangga tangen. Ingat bahwa fungsi kontinu pada interval tertutup-terbatas memberikan jaminan global; titik ujung dan domain terputus perlu penanganan khusus.

## Catatan sumber

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 11 hlm. 188–218 dan Lampiran hlm. 219–229. Definisi konveks dari Lampiran disesuaikan secara eksplisit (lemah/ketat). Semua keluarga soal Lampiran 1–13 direpresentasikan oleh contoh, latihan atau pembuktian di sini; konstruksi P12 dan epigraf P13 dibahas tersendiri.
- R3, Silvanus P. Thompson, *Calculus Made Easy*, revisi Martin Gardner, Bab X–XI hlm. 103–131 untuk penafsiran kemiringan, extrema, sketsa, dan pemodelan geometri sederhana. Optimalisasi dan model lanjut diteruskan pada Bab 8. Tidak ada salinan soal referensi; semua data dan konteks latihan disusun baru.
