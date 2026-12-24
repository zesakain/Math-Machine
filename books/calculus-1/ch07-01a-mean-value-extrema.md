# Bab 7.1 A — Makna turunan: ekstremum, teorema nilai rata-rata, dan bentuk fungsi

Kita sudah bisa menghitung turunan. Sekarang kita ingin menggunakan turunan untuk menjawab pertanyaan tentang fungsi asal.

Dari informasi bahwa suatu gradien positif, nol, atau negatif, kapan kita dapat menyimpulkan bahwa grafik naik, turun, atau mencapai nilai ekstrem? Mengapa kecepatan sesaat nol pada seluruh interval berarti benda tidak bergerak? Mengapa menghitung beberapa titik saja belum cukup untuk memastikan bentuk grafik?

Bab ini menjawab pertanyaan tersebut melalui teorema dan bukti, bukan sekadar heuristik gambar. Kita telah melihat pembuktian ringkas teorema nilai rata-rata pada bab trigonometri sebagai alat yang diperlukan di sana. Sekarang kita mengembangkan seluruh syarat dan konsekuensinya secara sistematis.

## 1. Ekstremum lokal dan global, serta teorema Fermat

### 1.1 Titik ekstrem tidak sama dengan nilai ekstrem

Misalkan $f:D\to\mathbb R$ dan $A\subseteq D$.

Titik $c\in A$ disebut titik maksimum global $f$ pada $A$ jika

```math
f(x)\le f(c)\quad\text{untuk setiap }x\in A.
```

Titik $c$ disebut titik minimum global jika

```math
f(x)\ge f(c)\quad\text{untuk setiap }x\in A.
```

Nilai maksimum atau minimum adalah **keluaran** $f(c)$; titik tempat nilai itu dicapai adalah **masukan** $c$.

Sebuah fungsi bisa mempunyai beberapa titik maksimum dengan nilai maksimum yang sama. Sebagai contoh, $f(x)=-(x^2-4)^2$ mempunyai maksimum nol di $x=-2$ dan $x=2$.

Ekstremum lokal hanya membandingkan titik di sebuah lingkungan. Titik $c$ disebut maksimum lokal relatif terhadap $D$ jika ada $\delta\gt 0$ sehingga

```math
f(x)\le f(c)\qquad
(x\in D,\ |x-c|\lt \delta).
```

Untuk minimum lokal, tanda pertidaksamaan dibalik. Jika pertidaksamaan ketat bagi semua $x\ne c$ dalam lingkungan itu, ekstremumnya disebut **ketat** (*strict*).

- **Ekstremum** berasal dari Latin *extremus*, paling luar atau paling ujung.
- **Lokal** berasal dari *locus*, tempat; suatu lingkungan dekat titik.
- **Global** merujuk pada keseluruhan himpunan yang sedang dipertimbangkan.

Kita membolehkan ekstremum lokal di endpoint relatif terhadap domain. Karena itu, fungsi $f(x)=x$ pada $[0,1]$ mempunyai minimum global sekaligus lokal di $0$, dan maksimum global sekaligus lokal di $1$.

Fungsi konstan mempunyai maksimum dan minimum tidak ketat di setiap titik. Ia tidak memiliki ekstremum ketat pada interval yang memuat lebih dari satu titik di tiap lingkungan.

### 1.2 Teorema Fermat: ekstremum interior yang diferensiabel

**Teorema.** Jika $c$ adalah titik dalam domain interval, $f$ mempunyai ekstremum lokal di $c$, dan $f$ diferensiabel di $c$, maka

```math
f'(c)=0.
```

Pierre de Fermat adalah salah satu tokoh yang mengembangkan cara mencari ekstremum melalui garis singgung. Teorema ini memberikan versi tepat dari intuisi bahwa puncak atau dasar yang mulus mempunyai garis singgung mendatar.

**Bukti maksimum lokal.** Dalam suatu lingkungan $c$, berlaku $f(c+h)\le f(c)$.

Untuk $h\gt 0$,

```math
\frac{f(c+h)-f(c)}h\le0.
```

Untuk $h\lt 0$, pembagian oleh bilangan negatif membalik ketaksamaan:

```math
\frac{f(c+h)-f(c)}h\ge0.
```

Karena $f'(c)$ ada, limit dari kedua sisi harus sama. Limit kanan tidak lebih dari nol; limit kiri tidak kurang dari nol. Jadi nilai bersama hanya bisa nol.

Untuk minimum lokal, gunakan hasil yang sama pada $-f$.

Bukti hanya memerlukan diferensiabilitas di titik ekstrem serta definisi ekstrem lokal. Tidak diperlukan kontinuitas turunan di sekitarnya.

### 1.3 Hipotesis tidak boleh dihilangkan

Teorema Fermat tidak mengatakan bahwa setiap ekstremum mempunyai turunan nol dalam semua keadaan.

**Endpoint.** Fungsi $x$ pada $[0,1]$ memiliki ekstremum di kedua endpoint dan turunan satu sisi satu.

Memang, di endpoint kiri yang merupakan minimum, turunan kanan (jika ada) harus nonnegatif; di endpoint kanan yang merupakan minimum, turunan kiri harus nonpositif. Hanya satu bagian bukti Fermat tersedia. Untuk maksimum, tanda dibalik.

**Titik tak diferensiabel.** Fungsi $|x|$ mempunyai minimum global di nol, tetapi tidak mempunyai turunan di nol.

**Titik stasioner tanpa ekstremum.** Fungsi $x^3$ mempunyai turunan nol di $0$, namun mengambil nilai negatif di kiri dan positif di kanan. Tidak ada maksimum maupun minimum lokal di sana.

Dengan demikian, $f'(c)=0$ adalah syarat perlu bagi ekstremum interior yang diferensiabel, **bukan** syarat cukup.

Istilah **stasioner** digunakan untuk titik diferensiabel yang turunannya nol. Dalam sebagian buku, termasuk penggunaan istilah *critical point* tertentu, kata "kritis" hanya merujuk pada titik stasioner. Buku lain memasukkan titik yang turunannya tidak ada.

Kita akan menggunakan istilah **titik kritis interior** untuk masukan domain bagian dalam tempat $f'=0$ atau tempat turunan biasa tidak ada. Jika hanya salah satu jenis dimaksud, kita menyebutkannya secara eksplisit.

Lubang domain bukan titik kritis karena titik tersebut bukan anggota domain.

### 1.4 Pencarian ekstremum global pada interval tertutup

Jika $f$ kontinu pada interval tertutup $[a,b]$, teorema nilai ekstrem menjamin maksimum dan minimum global tercapai.

Semua titik tempat nilai tersebut dicapai termasuk salah satu kategori:

1. endpoint $a,b$;
2. titik dalam yang turunannya nol;
3. titik dalam yang turunannya tidak ada.

Bila daftar kategori tersebut berhingga, evaluasi fungsi pada setiap kandidat. Nilai terbesar dan terkecil dari daftar itu adalah ekstremum global.

Contoh:

```math
f(x)=x^3-3x,\qquad x\in[-2,3].
```

Turunannya

```math
f'(x)=3x^2-3=3(x-1)(x+1).
```

Titik stasioner $\pm1$ termasuk dalam interval. Tidak ada titik dalam yang gagal diferensiabel. Maka kandidat adalah $-2,-1,1,3$.

| Masukan | Keluaran |
|---:|---:|
| $-2$ | $-2$ |
| $-1$ | $2$ |
| $1$ | $-2$ |
| $3$ | $18$ |

Minimum global adalah $-2$, dicapai pada $x=-2$ dan $x=1$. Maksimum global $18$, dicapai di endpoint kanan.

Perhatikan bahwa nilai pada titik stasioner tidak otomatis menang. Endpoint dapat memberi nilai terbaik, bahkan beberapa titik dapat sama-sama optimal.

Jika domain terbuka atau tak terbatas, kita harus membuktikan keberadaan ekstremum sebelum memakai strategi perbandingan kandidat. Penurunan rumus saja tidak menjamin pencarian selesai.

Contoh: $f(x)=1/(4-x^2)$ pada $(-2,2)$ mempunyai satu titik stasioner $x=0$. Ketika $x\to\pm2$ dari dalam domain, nilai menuju $+\infty$. Jadi tidak ada maksimum. Minimum global ada karena $4-x^2\le4$ dan penyebut positif, sehingga $f(x)\ge1/4=f(0)$.

### 1.5 Extremum pada fungsi potongan dan fungsi terputus

Perhatikan

```math
g(x)=|x-1|,\qquad x\in[-1,4].
```

Turunan tidak ada di $x=1$. Tidak ada titik stasioner lain. Namun nilai minimum nol jelas tercapai tepat di titik nondiferensiabel tersebut. Dua endpoint memberi $g(-1)=2$ dan $g(4)=3$, sehingga maksimum tiga.

Bahkan fungsi terputus bisa mempunyai ekstremum lokal. Misalkan $h(x)=x$ untuk $x\ne0$ dan $h(0)=10$. Dalam lingkungan $(-1,1)$, semua nilai di luar nol lebih kecil dari sepuluh. Jadi nol maksimum lokal ketat, meskipun fungsi tidak kontinu di nol.

Ini memperjelas kedudukan teorema Fermat: ia adalah pernyataan tentang ekstremum yang dapat diturunkan, tidak mencakup setiap bentuk fungsi.

## 2. Teorema Rolle: keberadaan garis singgung horizontal

### 2.1 Pernyataan dan pembuktian

**Teorema Rolle.** Misalkan $a\lt b$, $f$ kontinu pada $[a,b]$, diferensiabel pada $(a,b)$, dan $f(a)=f(b)$. Maka ada $c\in(a,b)$ dengan $f'(c)=0$.

Nama teorema ini menghormati Michel Rolle. Intuisinya: bila grafik yang cukup teratur mulai dan berakhir pada ketinggian sama, ada titik di antaranya dengan garis singgung horizontal.

Buktinya menggunakan dua hasil terdahulu:

- kontinu pada $[a,b]$ menjamin kedua ekstremum global tercapai;
- ekstremum yang terjadi di bagian dalam dan diferensiabel mempunyai turunan nol.

Jika $f$ konstan pada $[a,b]$, semua titik dalam memiliki turunan nol.

Jika tidak konstan, ada titik $x$ dengan $f(x)\ne f(a)=f(b)$.

- Bila $f(x)\gt f(a)$, maksimum global tidak mungkin hanya dicapai di endpoint. Ada titik maksimum di bagian dalam, sehingga turunannya nol.
- Bila $f(x)\lt f(a)$, gunakan titik minimum global yang berada di bagian dalam.

Maka selalu ada $c\in(a,b)$ dengan turunan nol.

Tidak diperlukan turunan di endpoint. Kedua endpoint hanya perlu memenuhi kontinuitas satu sisi sebagai bagian dari kontinuitas relatif pada interval tertutup.

### 2.2 Contoh dan kontra­contoh

Contoh $f(x)=(x-2)(x-6)$ pada $[2,6]$ mempunyai nilai endpoint nol. Turunannya

```math
f'(x)=2x-8.
```

Titik yang dijamin Rolle adalah $x=4$.

Namun teorema tidak menjamin hanya ada satu titik semacam itu. Jika $f(x)=\sin(3x)$ pada $[0,2\pi]$, endpoint sama-sama nol, dan ada beberapa titik dengan gradien nol.

Jika fungsi tidak diferensiabel di bagian dalam, hasil dapat gagal. Fungsi $f(x)=|x|$ pada $[-1,1]$ kontinu dan mempunyai nilai endpoint sama, tetapi tidak memiliki turunan nol di bagian dalam. Turunan tidak ada di nol.

Jika kontinuitas pada endpoint dibuang, hasil juga dapat gagal. Definisikan pada $[0,1]$:

```math
f(0)=1,\qquad f(x)=x\quad\text{bagi }0\lt x\le1.
```

Nilai endpoint satu, turunan pada bagian dalam selalu satu. Tidak ada turunan nol.

Jika endpoint tidak sama, fungsi $f(x)=x$ pada $[0,1]$ menyediakan kontra­contoh.

Ketiga syarat tersebut tidak boleh diganti begitu saja dengan "grafiknya tampak mulus".

## 3. Teorema nilai rata-rata: menghubungkan perubahan lokal dan global

### 3.1 Pernyataan

**Teorema nilai rata-rata** (*Mean Value Theorem*, MVT, atau teorema Lagrange).

Jika $a\lt b$, $f$ kontinu pada $[a,b]$ dan diferensiabel pada $(a,b)$, maka ada $c\in(a,b)$ dengan

```math
\boxed{f'(c)=\frac{f(b)-f(a)}{b-a}.}
```

Ruas kanan adalah gradien sekan antara dua endpoint. Ruas kiri adalah suatu gradien singgung di bagian dalam.

Kita tidak mengatakan bahwa turunan sama dengan gradien sekan pada setiap titik, atau bahwa titik $c$ selalu berada tepat di tengah. Teorema hanya menjamin setidaknya satu titik.

### 3.2 Pembuktian dengan mengurangi garis sekan

Buat konstanta

```math
m=\frac{f(b)-f(a)}{b-a}.
```

Persamaan garis sekan melalui $(a,f(a))$ dan $(b,f(b))$ adalah

```math
L(x)=f(a)+m(x-a).
```

Definisikan selisih grafik dengan garis sekan:

```math
H(x)=f(x)-L(x).
```

Fungsi $H$ kontinu pada $[a,b]$ dan diferensiabel pada $(a,b)$, sebab $L$ merupakan fungsi affine. Pada kedua endpoint,

```math
H(a)=f(a)-f(a)=0,
```

```math
H(b)=f(b)-[f(a)+m(b-a)]=0.
```

Jadi teorema Rolle berlaku pada $H$. Ada $c\in(a,b)$ dengan $H'(c)=0$.

Karena

```math
H'(c)=f'(c)-m,
```

maka $f'(c)=m$. Ini menyelesaikan bukti.

Secara epistemologis, MVT adalah jembatan dari data yang diketahui pada seluruh interval (perbedaan dua nilai) ke laju perubahan sesaat pada sebuah titik yang keberadaannya dijamin.

### 3.3 Contoh mencari titik yang dijamin

Untuk $f(x)=x^2$ pada $[1,5]$, gradien sekan

```math
\frac{25-1}{5-1}=6.
```

Turunan $2x$. Maka salah satu, dan dalam contoh ini satu-satunya, titik MVT adalah $c=3$.

Untuk $f(x)=x^3$ pada $[-2,1]$,

```math
m=\frac{1-(-8)}{1-(-2)}=3.
```

Persamaan $3c^2=3$ memberi $c=\pm1$. Namun hanya $c=-1$ berada dalam interval **terbuka** $(-2,1)$. Titik $c=1$ adalah endpoint, bukan titik yang dijamin.

Bagi $f(x)=x^3$ pada $[-1,1]$, gradien sekan satu, sehingga terdapat dua titik MVT, yaitu $\pm1/\sqrt3$.

### 3.4 Makna laju sesaat

Jika $s:[t_0,t_1]\to\mathbb R$ adalah posisi dalam satu dimensi, kontinu pada interval waktu dan diferensiabel di bagian dalam, maka ada waktu $c$ dengan

```math
s'(c)=\frac{s(t_1)-s(t_0)}{t_1-t_0}.
```

Ini berarti kecepatan sesaat sama dengan kecepatan rata-rata perpindahan pada suatu saat.

Contoh: posisi sebuah troli tercatat berpindah 24 meter ke arah positif selama 6 detik, dan model posisi memenuhi hipotesis MVT. Maka pada suatu waktu bagian dalam interval, kecepatan sesaat tepat $4$ m/s.

Perhatikan bahwa kecepatan rata-rata menggunakan perpindahan bertanda, bukan selalu jarak total yang ditempuh. Jika troli bergerak maju dan mundur, jarak total dapat lebih besar daripada perpindahan. Tidak sah menggantikan salah satunya tanpa memeriksa model gerak.

### 3.5 MVT dengan nilai batas berupa limit

Bila $f$ diferensiabel pada $(a,b)$ dan mempunyai limit satu sisi berhingga di kedua endpoint, kita dapat mendefinisikan fungsi baru pada $[a,b]$ dengan mengisi kedua endpoint menggunakan limitnya.

Fungsi perluasan kontinu pada $[a,b]$, dan tetap diferensiabel pada bagian dalam. MVT memberi

```math
f'(c)=
\frac{\lim_{x\to b^-} f(x)-\lim_{x\to a^+}f(x)}{b-a}.
```

Rumus ini menggunakan nilai endpoint hasil perluasan, bukan nilai yang mungkin salah ditetapkan sebelumnya.

## 4. Turunan nol, turunan yang sama, dan batas perubahan

### 4.1 Turunan nol di setiap titik pada interval

Jika fungsi $f$ kontinu pada sebuah interval (termasuk endpoint yang termuat) dan $f'(x)=0$ pada semua titik dalamnya, maka $f$ konstan pada interval tersebut.

Ambil sembarang $u\lt v$ yang berada dalam interval. MVT pada $[u,v]$ menghasilkan

```math
f(v)-f(u)=f'(c)(v-u)=0.
```

Jadi semua nilai fungsi sama.

Hasil ini membutuhkan seluruh interval sebagai tempat perbandingan. Contoh pada domain $\mathbb R\setminus\{0\}$:

```math
f(x)=
\begin{cases}
1,&x\lt 0,\\
3,&x\gt 0.
\end{cases}
```

Turunan nol di setiap titik domain, tetapi fungsi bukan konstan pada keseluruhan domain. Ia konstan pada setiap komponen intervalnya.

Jadi "turunan nol" berarti konstan **pada interval yang terhubung**, bukan pasti satu konstanta untuk domain terpecah.

Ada juga konsekuensi limit di ekor: andaikan $f$ diferensiabel pada suatu interval kanan tak terbatas, $f(x)$ mempunyai limit real berhingga ketika $x\to+\infty$, dan limit $f'(x)$ ada berhingga. Maka limit turunan itu harus nol.

Bila limit turunan adalah $L\gt 0$, terdapat $A$ sedemikian hingga $f'(x)\gt L/2$ bagi $x\gt A$. Untuk $x\gt A+1$, MVT memberi $f(x)-f(A+1)\gt (L/2)(x-A-1)$, bertentangan dengan limit berhingga $f$. Untuk $L\lt 0$, gunakan $-f$.

Keberadaan limit $f$ saja tidak menjamin limit $f'$ ada. Contoh $f(x)=\sin(x^2)/x$ bagi $x\gt 0$; fungsi menuju nol ketika $x\to\infty$, tetapi

```math
f'(x)=2\cos(x^2)-\frac{\sin(x^2)}{x^2}.
```

Pada barisan $x_n=\sqrt{2n\pi}$ turunannya dua, sedangkan pada $y_n=\sqrt{(2n+1)\pi}$ turunannya negatif dua. Jadi limit turunan tidak ada.

### 4.2 Dua fungsi dengan turunan sama

Misalkan $f$ dan $g$ kontinu pada interval yang sama dan diferensiabel pada bagian dalam dengan $f'(x)=g'(x)$.

Maka

```math
(f-g)'(x)=f'(x)-g'(x)=0.
```

Dari hasil sebelumnya, ada konstanta $C$ sehingga $f(x)=g(x)+C$ pada interval tersebut.

Sebagai contoh, jika $f'(x)=6x^2$ pada seluruh real, fungsi $P(x)=2x^3$ juga memiliki turunan yang sama. Akibatnya

```math
f(x)=2x^3+C.
```

Jika tambahan $f(1)=7$, maka $2+C=7$, jadi $C=5$.

Kita belum membutuhkan definisi integral untuk memperoleh keluarga fungsi dengan turunan yang diketahui. MVT sudah menjelaskan mengapa jawaban suatu masalah pemulihan turunan hanya berbeda sebesar konstanta pada interval.

Untuk turunan tingkat lebih tinggi, langkah tersebut dapat diulang. Jika $f''(x)=4$, maka $f'(x)-4x$ konstan, sehingga $f'(x)=4x+C_1$. Selanjutnya $f(x)=2x^2+C_1x+C_2$.

Contoh gerak dalam satu dimensi dengan percepatan konstan $a$ menghasilkan

```math
v(t)=at+v_0,\qquad
s(t)=\frac12at^2+v_0t+s_0.
```

Kedua konstanta awal mempunyai makna fisik berbeda: posisi dan kecepatan awal. Pernyataan ini berlaku selama model percepatan konstan sesuai keadaan yang dibicarakan.

### 4.3 Membatasi perubahan fungsi dari batas turunan

Jika $m\le f'(x)\le M$ pada bagian dalam interval, maka untuk $u\lt v$ di interval tersebut, MVT memberikan

```math
m(v-u)\le f(v)-f(u)\le M(v-u).
```

Jika hanya diketahui $|f'(x)|\le K$, maka

```math
|f(v)-f(u)|\le K|v-u|.
```

Ketaksamaan ini berlaku untuk kedua urutan masukan. Sifat tersebut dikenal sebagai **Lipschitz** dengan konstanta $K$, dinamai dari Rudolf Lipschitz.

Misalnya $f(x)=\sqrt x$ pada $[4,9]$. Karena $f'(x)=1/(2\sqrt x)$, berlaku

```math
\frac16\le f'(x)\le\frac14.
```

Untuk perubahan $x$ dari $5$ ke $5{,}4$, kita memperoleh

```math
\frac{0{,}4}{6}
\le \sqrt{5{,}4}-\sqrt5
\le\frac{0{,}4}{4}.
```

Tidak perlu mengetahui dua akar itu hingga banyak angka desimal. Batas turunan menghasilkan batas perubahan secara langsung.

### 4.4 Lipschitz lokal bukan Lipschitz global

Jika $f$ diferensiabel di $a$, hasil bagi selisih mendekati suatu nilai berhingga. Karena itu hasil bagi tersebut terbatas dalam suatu lingkungan:

```math
|f(a+h)-f(a)|\le K|h|.
```

Ini adalah batas Lipschitz **relatif terhadap titik acuan $a$**, bukan otomatis batas untuk setiap pasangan masukan dalam seluruh lingkungan.

Sebaliknya, fungsi $|x|$ memenuhi $||x|-|y||\le |x-y|$ pada seluruh real, tetapi tidak diferensiabel di nol.

Ada pula fungsi yang diferensiabel pada interval tertutup dan tidak Lipschitz pada seluruh interval. Misalkan

```math
g(x)=
\begin{cases}
x^2\sin(1/x^2),&x\ne0,\\
0,&x=0.
\end{cases}
```

Di nol, rasio selisih $x\sin(1/x^2)$ menuju nol, sehingga $g'(0)=0$. Untuk $x\ne0$,

```math
g'(x)=2x\sin(1/x^2)-\frac2x\cos(1/x^2).
```

Ambil $x_n=1/\sqrt{2n\pi}$. Di sana suku pertama nol dan suku kedua $-2/x_n$, yang besar nilai mutlaknya tak terbatas.

Jika $g$ Lipschitz pada $[0,1]$ dengan konstanta $K$, setiap hasil bagi selisih pada titik dalam mempunyai nilai mutlak paling besar $K$, dan limitnya pun harus demikian. Tetapi turunan tak terbatas pada barisan titik dalam. Kontradiksi.

Jadi diferensiabilitas di setiap titik saja tidak cukup untuk Lipschitz pada seluruh interval. Keterbatasan turunan adalah syarat cukup yang kita gunakan sebelumnya.

Lebih umum, jika

```math
|f(x)-f(y)|\le C|x-y|^\alpha,
```

untuk semua pasangan masukan pada interval dan $\alpha\gt 0$, fungsi kontinu seragam. Bila $\alpha\gt 1$, hasil bagi selisih di titik dalam dibatasi oleh $C|h|^{\alpha-1}\to0$. Jadi turunannya nol pada semua titik dalam, dan MVT menunjukkan fungsi konstan.

### 4.5 Membandingkan fungsi melalui turunannya

Jika $f'(x)\gt g'(x)$ di setiap titik dalam interval, maka $H=f-g$ memiliki turunan positif. Untuk $a\lt x$,

```math
f(x)-g(x)\gt f(a)-g(a).
```

Jika $f(a)=g(a)$, diperoleh $f(x)\gt g(x)$ untuk $x\gt a$ dan $f(x)\lt g(x)$ untuk $x\lt a$.

Tanpa nilai awal, kesimpulan bahwa $f(x)\gt g(x)$ pada seluruh sisi kanan tidak sah. Contoh $f(x)=x-100$, $g(x)=0$, turunan $f'=1\gt 0=g'$, tetapi $f(1)\lt g(1)$.

Jika $f'\ge g'$ di seluruh interval, perbedaan tidak menurun. Jika selain itu $f'(x_0)\gt g'(x_0)$ di satu titik interior, $H'(x_0)\gt 0$ menjamin $H$ naik relatif terhadap titik acuannya. Dengan monotoni lemah pada seluruh interval, perbedaan menjadi ketat melampaui kenaikan tersebut.

Contoh penerapan: setiap fungsi $f$ dengan $f'(x)=1/x$ pada $(0,\infty)$ dan $f(1)=0$ memenuhi

```math
f(xy)=f(x)+f(y),\qquad x,y\gt 0.
```

Untuk $y$ tetap positif, fungsi $H(x)=f(xy)-f(x)$ mempunyai turunan $y/(xy)-1/x=0$. Jadi $H$ konstan dalam $x$. Pada $x=1$, nilainya $f(y)$. Identitas diperoleh tanpa mengasumsikan rumus eksplisit bagi $f$.

## 5. Monotoni: tanda turunan dan syarat interval

### 5.1 Empat jenis monotoni

Kita gunakan istilah dengan arti berikut, untuk semua $u\lt v$ dalam himpunan yang dibicarakan.

| Istilah | Hubungan nilai |
|---|---|
| Naik ketat | $f(u)\lt f(v)$ |
| Tidak menurun | $f(u)\le f(v)$ |
| Turun ketat | $f(u)\gt f(v)$ |
| Tidak meningkat | $f(u)\ge f(v)$ |

Sebagian buku memakai "increasing" untuk naik ketat, sebagian lain memakai arti tidak menurun. Kita selalu menyatakan jenisnya untuk menghindari kebingungan.

### 5.2 Tanda turunan sepanjang interval

Jika $f'(x)\gt 0$ di setiap titik dalam interval dan $f$ kontinu pada endpoint yang termuat, maka $f$ naik ketat pada interval itu.

Untuk $u\lt v$, MVT memberi

```math
f(v)-f(u)=f'(c)(v-u)\gt 0.
```

Jika $f'(x)\ge0$, hasil sama dengan tanda tidak ketat, sehingga $f$ tidak menurun.

Bila $f'\lt 0$, fungsi turun ketat; bila $f'\le0$, fungsi tidak meningkat. Gunakan fungsi $-f$ untuk pembuktian simetris.

Sebaliknya, jika fungsi diferensiabel dan tidak menurun, maka $f'(x)\ge0$ pada bagian dalam. Untuk $h\gt 0$, pembilang hasil bagi selisih nonnegatif; untuk $h\lt 0$, pembilang nonpositif dan penyebut negatif sehingga hasil bagi juga nonnegatif. Limitnya nonnegatif.

Jika naik ketat, turunannya masih mungkin nol di beberapa titik. Misalnya $x^3$ naik ketat di seluruh real, tetapi turunannya nol di $0$. Jadi $f'\gt 0$ cukup, bukan perlu, untuk monotoni ketat.

Kriteria yang juga berguna: jika $f'\ge0$ pada interval dan setiap subinterval nontrivial memuat sebuah titik dengan $f'(x)\gt 0$, maka $f$ naik ketat. Sebab jika ada $u\lt v$ dengan $f(u)=f(v)$, sifat tidak menurun memaksa fungsi konstan pada $[u,v]$, bertentangan dengan keberadaan turunan positif di bagian dalamnya.

### 5.3 Endpoint dan pemisahan domain

Bila fungsi naik ketat pada $(a,b)$ dan kontinu pada $a,b$, ia naik ketat pada $[a,b]$. Untuk menunjukkan $f(a)\lt f(v)$ bagi $a\lt v$, pilih $t$ sedikit di kiri $v$ dan di kanan $a$. Monotoni serta kontinuitas di $a$ memberi $f(a)\le f(t)\lt f(v)$. Endpoint kanan serupa.

Namun domain harus diperiksa. Fungsi $1/x$ memiliki turunan negatif di seluruh domainnya, tetapi tidak turun ketat pada domain terpecah $\mathbb R\setminus\{0\}$. Ia turun ketat pada masing-masing interval $(-\infty,0)$ dan $(0,\infty)$.

Kita tidak dapat menerapkan MVT antara masukan $-1$ dan $1$ karena segmen penghubung memuat nol di luar domain.

### 5.4 Turunan positif di satu titik

Bila $f'(a)\gt 0$, definisi turunan memberikan hasil bagi selisih positif untuk semua $h\ne0$ yang cukup kecil. Maka

```math
f(a+h)\gt f(a)\quad(h\gt 0),
\qquad f(a+h)\lt f(a)\quad(h\lt 0).
```

Ini berarti nilai di sekitar titik acuan berada pada sisi ketinggian yang tepat. Tetapi belum berarti setiap pasangan titik dalam lingkungan itu terurut secara naik.

Jika turunan juga kontinu di $a$, maka $f'$ tetap positif dalam lingkungan cukup kecil; sekarang teorema monotoni memberi naik ketat pada seluruh lingkungan.

Tanpa kontinuitas turunan, hal itu bisa gagal. Ambil

```math
f(x)=
\begin{cases}
\frac12x+x^2\sin(1/x),&x\ne0,\\
0,&x=0.
\end{cases}
```

Di nol, hasil bagi menuju $1/2$, sehingga $f'(0)\gt 0$. Tetapi untuk $x\ne0$,

```math
f'(x)=\frac12+2x\sin(1/x)-\cos(1/x).
```

Pada $x_n=1/(2n\pi)$, turunan $-1/2$. Pada $y_n=1/((2n+1)\pi)$, turunannya $3/2$. Kedua barisan menuju nol.

Maka tidak ada lingkungan nol tempat fungsi naik ketat, karena setiap lingkungan memuat titik dengan turunan negatif.

Kasus yang lebih halus memakai koefisien $1$ menggantikan $1/2$:

```math
g(x)=x+x^2\sin(1/x),\qquad g(0)=0.
```

Turunan di nol satu. Apakah fungsi naik di sekitar nol? Tidak.

Untuk $N=2n\pi$, pilih $\varepsilon=1/N$, dan $v=N-\varepsilon$. Ambil $x=1/v$. Maka

```math
g'(x)=1-\cos\varepsilon-\frac{2\sin\varepsilon}{v}.
```

Untuk $\varepsilon$ cukup kecil, $1-\cos\varepsilon\le\varepsilon^2/2$ dan $\sin\varepsilon\gt \varepsilon/2$, melalui ketaksamaan dan limit trig yang sudah diperoleh. Karena $v\lt N=1/\varepsilon$, berlaku $\varepsilon/v\gt \varepsilon^2$.

Jadi

```math
g'(1/v)\lt \frac{\varepsilon^2}{2}-\varepsilon^2\lt 0.
```

Titik-titik ini menuju nol. Maka fungsi tetap tidak naik dalam setiap lingkungan nol.

Jika koefisien awal diganti $A\gt 1$, maka

```math
A+2x\sin(1/x)-\cos(1/x)\ge A-1-2|x|,
```

yang positif bila $x$ cukup dekat nol. Jadi pada $A\gt 1$ fungsi benar-benar naik dalam suatu lingkungan.

Contoh ini memperlihatkan mengapa tanda turunan harus diketahui pada suatu interval, bukan hanya di titik acuan.

## 6. Uji turunan pertama dan sketsa grafik

### 6.1 Dari tanda ke klasifikasi ekstremum lokal

Misalkan $c$ titik dalam domain dan $f$ kontinu di $c$. Anggap $f$ diferensiabel di suatu lingkungan kiri dan kanan (turunan boleh tidak ada tepat di $c$).

- Jika $f'\gt 0$ segera di kiri dan $f'\lt 0$ segera di kanan, maka $c$ maksimum lokal ketat.
- Jika $f'\lt 0$ segera di kiri dan $f'\gt 0$ segera di kanan, maka $c$ minimum lokal ketat.
- Jika tanda ketat sama pada kedua sisi, titik $c$ bukan maksimum atau minimum lokal.

Bukti: teorema monotoni pada kedua sisi, diperpanjang melalui kontinuitas di $c$, membandingkan semua titik dekat dengan $f(c)$. Misalnya, pada kasus maksimum, nilai naik hingga $c$ dan turun setelah $c$. Jadi setiap nilai dekat selain $c$ lebih rendah.

Kontinuitas pada $c$ sangat penting. Tanpa itu, nilai di titik sambungan bisa ditetapkan sembarangan dan pola turunan di kedua sisi tidak menentukan ekstremum pada titik.

Jika tanda hanya lemah, dapat muncul ekstremum tidak ketat atau bagian datar. Jika tanda tidak konsisten pada setiap lingkungan, uji ini tidak memberi kesimpulan; kita perlu memeriksa definisi ekstremum langsung atau metode lain.

### 6.2 Sketsa sebuah polinomial

Pertimbangkan

```math
P(x)=x^3-12x.
```

**Domain dan simetri.** Domain $\mathbb R$. Fungsi ganjil karena $P(-x)=-P(x)$.

**Akar.** $P(x)=x(x^2-12)$ memberi $x=0,\pm2\sqrt3$.

**Turunan.**

```math
P'(x)=3x^2-12=3(x-2)(x+2).
```

Titik stasioner $-2,2$. Tabel tanda:

| Interval | $(-\infty,-2)$ | $(-2,2)$ | $(2,\infty)$ |
|---|---|---|---|
| Tanda $P'$ | $+$ | $-$ | $+$ |
| Gerak grafik | naik | turun | naik |

Maka $-2$ maksimum lokal, dengan $P(-2)=16$; $2$ minimum lokal, dengan $P(2)=-16$.

Suku utama $x^3$ memberi $P(x)\to-\infty$ ketika $x\to-\infty$, dan $P(x)\to+\infty$ ketika $x\to+\infty$. Jadi kedua ekstremum lokal bukan maksimum/minimum global.

Kita kini memiliki cukup informasi untuk sketsa yang mempertahankan titik potong, bentuk naik/turun, simetri, dan perilaku jauh. Sketsa bukan pengganti bukti: tabel tanda dan limit memastikan ciri-ciri itu.

### 6.3 Sketsa polinomial dengan titik stasioner tambahan

Misalkan

```math
Q(x)=x^4-8x^2.
```

Ia genap, akar pada $x=0,\pm2\sqrt2$, dan

```math
Q'(x)=4x(x-2)(x+2).
```

| Interval | $(-\infty,-2)$ | $(-2,0)$ | $(0,2)$ | $(2,\infty)$ |
|---|---|---|---|---|
| Tanda | $-$ | $+$ | $-$ | $+$ |

Titik $\pm2$ merupakan minimum lokal dengan nilai $16-32=-16$, sedangkan nol maksimum lokal dengan nilai nol.

Karena

```math
Q(x)=(x^2-4)^2-16,
```

minimum global juga $-16$ pada $\pm2$. Tidak ada maksimum global sebab $Q(x)\to+\infty$ pada kedua ekor.

Untuk polinomial $R(x)=x^5$, turunan $5x^4\ge0$ dan nol hanya di nol. Grafik naik ketat pada seluruh real, tidak mempunyai ekstremum di nol. Ini contoh titik stasioner tanpa pergantian tanda.

### 6.4 Sketsa fungsi rasional dengan kutub dan asimtot

Ambil

```math
F(x)=x-2+\frac4{x-2},
\qquad x\ne2.
```

**Domain.** Keluarkan $x=2$. Fungsi mempunyai dua cabang interval.

**Asimtot.** Selisih dari garis $y=x-2$ adalah $4/(x-2)$, menuju nol ketika $x\to\pm\infty$. Jadi garis tersebut asimtot miring. Ketika $x\to2^-$, $F(x)\to-\infty$; ketika $x\to2^+$, $F(x)\to+\infty$. Garis $x=2$ asimtot vertikal.

**Akar.** Jika $F(x)=0$, maka $(x-2)^2+4=0$, tidak ada akar real.

**Turunan.**

```math
F'(x)=1-\frac4{(x-2)^2}
=\frac{x(x-4)}{(x-2)^2}.
```

| Interval | $(-\infty,0)$ | $(0,2)$ | $(2,4)$ | $(4,\infty)$ |
|---|---|---|---|---|
| Tanda $F'$ | $+$ | $-$ | $-$ | $+$ |

Titik $0$ maksimum lokal dengan nilai $-4$; titik $4$ minimum lokal dengan nilai $4$. Titik $2$ bukan kandidat ekstremum, karena berada di luar domain.

Cabang kiri mempunyai jangkauan $(-\infty,-4]$, dan cabang kanan $[4,\infty)$; ini mengikuti monotoni dan limit pada ujung cabang. Grafik juga mempunyai simetri pusat di $(2,0)$ karena $F(2+t)=t+4/t$ bersifat ganjil terhadap $t$.

### 6.5 Lubang domain dan kandidat yang tidak termasuk

Misalkan

```math
G(x)=\frac{x^2-4}{x-2},\qquad x\ne2.
```

Secara aljabar $G(x)=x+2$ bagi $x\ne2$. Turunan pada seluruh domain satu. Grafik adalah garis $y=x+2$ dengan lubang di $(2,4)$.

Tidak boleh memasukkan $x=2$ ke daftar titik kritis atau ekstremum, sebab fungsi asal tidak memiliki nilai di sana.

Pembatalan faktor mengubah ekspresi tetapi tidak otomatis memperluas domain. Kita pernah membahas hal ini pada Precalculus, dan sekarang konsekuensinya muncul lagi ketika menghitung turunan serta ekstremum.

### 6.6 Ekstremum lokal tanpa pola tanda sederhana

Definisikan

```math
F(x)=
\begin{cases}
x^4\sin^2(1/x),&x\ne0,\\
0,&x=0.
\end{cases}
```

Semua nilai nonnegatif, sehingga nol merupakan minimum global (tidak ketat).

Namun setiap lingkungan kanan nol memuat titik dengan nilai nol dan titik positif di antaranya. Fungsi tidak dapat tidak menurun pada suatu lingkungan kanan nol; bila demikian, sesudah suatu nilai positif ia tidak boleh kembali ke nol. Demikian pula ia tidak mempunyai pola turun sederhana pada sisi kiri.

Turunan di nol adalah limit $h^3\sin^2(1/h)=0$. Untuk $x\ne0$,

```math
F'(x)=4x^3\sin^2(1/x)-2x^2\sin(1/x)\cos(1/x).
```

Besar $F'(x)/x$ dibatasi oleh $4|x|^2+2|x|$, sehingga $F''(0)=0$. Kita akan melihat bahwa keadaan ini sama sekali tidak bertentangan dengan uji turunan kedua.

### 6.7 Ekstremum ketat pada fungsi yang tidak biasa

Fungsi Thomae mempunyai maksimum lokal ketat pada setiap titik rasional $a=p/q$. Untuk membuktikannya, pada suatu interval terbatas di sekitar $a$ hanya ada berhingga banyak rasional dengan penyebut paling besar $q$. Pilih lingkungan yang menghindari semua titik tersebut selain $a$. Semua nilai fungsi lain di lingkungan itu kurang dari $1/q$.

Pada setiap titik irasional nilai nol dan fungsi tidak pernah negatif, sehingga ia menjadi minimum global serta lokal tidak ketat. Ia bukan minimum ketat karena setiap lingkungan juga mengandung irasional lain dengan nilai nol.

Menariknya, bahkan fungsi kontinu yang tidak konstan tidak mungkin mempunyai ekstremum lokal (maksimum atau minimum) pada setiap titik suatu interval.

Argumen berikut menggunakan kelengkapan real dan himpunan rasional yang terhitung. Untuk setiap maksimum lokal di titik dalam, pilih dua bilangan rasional yang mengapitnya di dalam lingkungan maksimum. Nilai maksimum lokal itu adalah maksimum fungsi pada interval tertutup dengan endpoint rasional tersebut. Hanya ada terhitung banyak pasangan rasional; karena tiap pasangan menentukan satu nilai maksimum, himpunan **nilai** maksimum lokal paling banyak terhitung. Demikian juga himpunan nilai minimum lokal. Endpoint yang termuat menambah paling banyak dua nilai.

Jika fungsi kontinu tidak konstan pada interval, IVT memaksa citranya memuat suatu interval nontrivial yang tidak terhitung. Jadi tidak semua titik dapat menjadi ekstremum lokal. Jika semua titik adalah maksimum atau minimum lokal, fungsi harus konstan.

Tanpa asumsi kontinuitas, masih ada batas terhadap **ekstremum ketat**. Untuk setiap maksimum lokal ketat pada interior suatu interval, pilih pasangan rasional $p\lt q$ yang mengapitnya dan berada di dalam lingkungan maksimum ketat. Pada $[p,q]$, titik tersebut adalah maksimum ketat satu-satunya. Karena itu dua titik berbeda tidak bisa menggunakan pasangan rasional yang sama. Hanya ada terhitung banyak pasangan rasional. Maka setiap fungsi pada interval nontrivial memiliki paling banyak terhitung banyak titik maksimum lokal ketat, dan serupa untuk minimum lokal ketat. Jadi tidak mungkin setiap titik pada sebuah interval real nontrivial merupakan maksimum lokal ketat, bahkan tanpa kontinuitas.

## 7. Rolle berulang, jumlah akar, dan keunikan solusi

### 7.1 Akar fungsi dan akar turunan

Jika $f$ kontinu pada $[a,b]$ dan diferensiabel pada $(a,b)$, dan ia mempunyai $k$ akar berbeda

```math
a\le x_1\lt x_2\lt \cdots\lt x_k\le b,
```

maka untuk setiap pasangan bertetangga $x_i,x_{i+1}$, teorema Rolle memberi suatu akar turunan di antara keduanya. Interval-interval terbuka tersebut tidak saling tumpang tindih, sehingga akar turunan yang didapat berbeda.

Kesimpulan: $f'$ mempunyai setidaknya $k-1$ akar berbeda pada interval bagian dalam.

Dengan pengulangan, bila $f$ $n$ kali diferensiabel pada bagian dalam dan kontinu pada interval tertutup, serta memiliki $n+1$ akar berbeda di interval tersebut, maka $f^{(n)}$ mempunyai setidaknya satu akar bagian dalam.

Kita menggunakan Rolle pertama pada segmen antara akar fungsi; setelah itu akar turunan berada di bagian dalam domain, tempat diferensiabilitas yang lebih tinggi menjamin kontinuitas yang diperlukan bagi pengulangan.

### 7.2 Batas jumlah akar polinomial

Sebelumnya kita telah membuktikan secara aljabar bahwa polinomial real tak nol berderajat $n$ memiliki paling banyak $n$ akar berbeda. Sekarang Rolle memberi pembuktian lain.

Basis derajat nol: konstanta tak nol tidak memiliki akar.

Andaikan klaim benar untuk derajat $n-1$. Jika polinomial derajat $n$ mempunyai lebih dari $n$ akar berbeda, teorema Rolle memaksa turunannya memiliki lebih dari $n-1$ akar berbeda. Tetapi turunan adalah polinomial berderajat $n-1$, bertentangan dengan hipotesis induksi.

Jadi paling banyak $n$ akar berbeda.

Akibatnya, polinomial tidak konstan berderajat $n$ memiliki paling banyak $n-1$ titik stasioner, sehingga tabel tanda memerlukan paling banyak $n$ interval terbuka di antara dan di luar titik-titik tersebut. Sebagian titik stasioner tidak memisahkan dua arah monotoni yang berbeda, jadi jumlah bagian monoton maksimal yang nyata bisa lebih kecil.

### 7.3 Banyak perpotongan dan titik ekstrem

Jika dua polinomial berbeda $P,Q$ memiliki derajat masing-masing $m,n$, perpotongan grafiknya memenuhi $P(x)-Q(x)=0$. Selisihnya polinomial tak nol dengan derajat paling besar $\max(m,n)$, sehingga paling banyak sebanyak itu perpotongan berbeda.

Syarat **berbeda** penting. Bila $P=Q$, grafiknya berimpit dan mempunyai tak berhingga titik perpotongan. Jika koefisien tertinggi sama dan saling membatalkan, batas sebenarnya dapat lebih kecil.

Untuk dua polinomial berbeda yang derajatnya sama dengan $n$, kita dapat membangun tepat $n$ perpotongan: pilih

```math
Q(x)=x^n,\qquad
P(x)=x^n+\prod_{j=1}^n(x-j).
```

Keduanya berderajat $n$ dan persamaan perpotongan memiliki tepat $n$ akar berbeda $1,\ldots,n$.

Untuk $m\gt n$, pilih $Q(x)=x^n$ dan $P(x)=Q(x)+\prod_{j=1}^m(x-j)$. Perpotongannya tepat $m$. Bila $m=n=0$, dua konstanta berbeda tidak berpotongan.

### 7.4 Paritas maksimum/minimum polinomial

Misalkan polinomial $P$ berderajat $n\ge1$, dengan koefisien utama positif.

Jika $n$ ganjil, turunannya berderajat genap dengan koefisien utama positif. Jadi tanda $P'$ positif pada kedua ekor.

Jika $n$ genap, turunannya berderajat ganjil positif. Tanda $P'$ negatif pada ekor kiri dan positif pada ekor kanan.

Tiap maksimum lokal polinomial tak konstan membutuhkan perubahan tanda $P'$ dari positif ke negatif. Tiap minimum lokal membutuhkan perubahan negatif ke positif. Alasannya: akar turunan terisolasi dan tanda turunan konstan di setiap interval di antara akar. Uji turunan pertama dapat diterapkan.

Jika $n$ ganjil, jumlah maksimum lokal sama dengan jumlah minimum lokal. Jika $n$ genap, jumlah minimum lokal satu lebih banyak daripada maksimum lokal.

Jika semua titik stasioner nondegenerat, artinya $P''(c)\ne0$ di tiap titik stasioner, semua akar $P'$ adalah sederhana dan tanda berubah pada semuanya. Bila jumlahnya $k$, maka $n-1-k$ genap, yakni $n-k$ ganjil.

Kita juga dapat membangun polinomial dengan jumlah pergantian tanda yang diinginkan. Jika $0\le k\lt n$ dan $n-1-k$ genap, pilih

```math
Q(x)=\prod_{j=1}^k(x-j)(1+x^2)^{(n-1-k)/2}.
```

Polinomial $Q$ berderajat $n-1$ dengan tepat $k$ akar real sederhana. Ambil polinomial $P$ yang turunannya $Q$, misalnya dengan menaikkan pangkat masing-masing suku satu dan membagi dengan pangkat baru. Polinomial $P$ berderajat $n$ dan mempunyai tepat $k$ ekstremum lokal dengan tipe bergantian menurut tanda ekor.

### 7.5 Keunikan akar menggunakan tanda turunan

Persamaan

```math
x^3+x=4
```

mempunyai solusi di $(1,2)$ karena nilai fungsi selisih negatif pada $1$ dan positif pada $2$.

Untuk keunikan, fungsi $f(x)=x^3+x-4$ memiliki turunan $3x^2+1\gt 0$ pada seluruh real. Jika ia mempunyai dua akar berbeda, Rolle memberi titik dengan turunan nol di antaranya, mustahil. Maka ada tepat satu akar real.

Keberadaan dan keunikan merupakan dua langkah berbeda. IVT memberi yang pertama, Rolle atau monotoni ketat memberi yang kedua.

Contoh fungsi $g(x)=x^2-\cos x$. Jika $|x|\gt 1$, $x^2\gt 1\ge\cos x$, sehingga tidak ada akar. Pada $(0,1]$,

```math
g'(x)=2x+\sin x\gt 0.
```

Karena $g(0)=-1$ dan $g(1)=1-\cos1\gt 0$, ada tepat satu akar positif. Fungsi genap, sehingga ada pula tepat satu akar negatif. Tidak ada akar di nol. Jadi tepat dua akar real.

### 7.6 Titik tetap yang unik

Ingat teorema dari Bab 3.1 B: fungsi kontinu $F:[a,b]\to[a,b]$ mempunyai titik tetap.

Jika tambahan $F$ diferensiabel pada bagian dalam dan $F'(x)\ne1$ di semua titik dalam, maka titik tetapnya unik.

Andaikan ada dua titik tetap $u\lt v$. Fungsi $H(x)=F(x)-x$ mempunyai nol di $u,v$. Rolle memberi $H'(c)=0$ di antara keduanya, yaitu $F'(c)=1$, kontradiksi.

Hipotesis tersebut cukup tetapi tidak perlu. Misalnya $F(x)=x-x^3/2$ pada $[-1,1]$ memetakan interval ke dirinya, mempunyai tepat satu titik tetap nol, tetapi $F'(0)=1$.

### 7.7 Satu akibat Rolle berulang bagi interpolasi

Misalkan $x_0,\ldots,x_n$ titik berbeda pada $[a,b]$, $P$ polinomial derajat paling besar $n$ yang menyamai $f$ pada semua titik itu, dan $f$ cukup mulus (kontinu di interval tertutup dan $n+1$ kali diferensiabel di interior).

Definisikan

```math
W(t)=\prod_{j=0}^n(t-x_j).
```

Untuk titik $x\in[a,b]$ yang bukan salah satu $x_j$, $W(x)\ne0$. Buat fungsi

```math
H(t)=f(t)-P(t)
-\frac{f(x)-P(x)}{W(x)}W(t).
```

Ia bernilai nol di semua titik interpolasi dan juga di $t=x$. Jadi $H$ mempunyai $n+2$ akar berbeda.

Rolle berulang memberi $c\in(a,b)$ dengan $H^{(n+1)}(c)=0$. Karena $P^{(n+1)}=0$ dan $W^{(n+1)}=(n+1)!$,

```math
0=f^{(n+1)}(c)
-\frac{f(x)-P(x)}{W(x)}(n+1)!.
```

Maka

```math
f(x)-P(x)=
\frac{f^{(n+1)}(c)}{(n+1)!}
\prod_{j=0}^n(x-x_j).
```

Jika $x$ merupakan titik interpolasi, ruas kiri dan produk nol sehingga kesamaan langsung benar tanpa membagi dengan $W(x)$.

Ini memberikan informasi tentang galat interpolasi yang sebelumnya tidak tersedia hanya dari keunikan polinomial interpolasi. Kita harus mempunyai batas turunan tingkat $n+1$ untuk menghasilkan batas galat numerik.

## 8. Uji turunan kedua

### 8.1 Pernyataan dan bukti

Misalkan $f$ diferensiabel pada suatu lingkungan $a$, $f'(a)=0$, dan $f''(a)$ ada.

Jika $f''(a)\gt 0$, maka $a$ adalah minimum lokal ketat. Jika $f''(a)\lt 0$, maka $a$ maksimum lokal ketat.

Bukti memakai definisi turunan kedua:

```math
f''(a)=\lim_{h\to0}
\frac{f'(a+h)-f'(a)}h
=\lim_{h\to0}\frac{f'(a+h)}h.
```

Andaikan $f''(a)\gt 0$. Karena limit positif, bagi $h$ tidak nol yang cukup kecil, berlaku

```math
\frac{f'(a+h)}h\gt 0.
```

Jika $h\gt 0$, maka $f'(a+h)\gt 0$. Jika $h\lt 0$, maka $f'(a+h)\lt 0$. Jadi tanda turunan pertama berpindah dari negatif ke positif ketika melewati $a$. Uji turunan pertama menunjukkan minimum lokal ketat.

Kasus $f''(a)\lt 0$ dilakukan dengan membalik tanda, sehingga maksimum lokal ketat.

Bukti ini hanya membutuhkan keberadaan turunan kedua di $a$ dan diferensiabilitas pada lingkungan, bukan kontinuitas $f''$ di semua titik sekitar.

### 8.2 Contoh penerapan

Untuk

```math
f(x)=x^3-9x^2+24x,
```

turunan pertama

```math
f'(x)=3x^2-18x+24=3(x-2)(x-4).
```

Titik stasioner $2,4$. Turunan kedua $f''(x)=6x-18$.

```math
f''(2)=-6\lt 0,\qquad f''(4)=6\gt 0.
```

Maka $x=2$ maksimum lokal dengan nilai

```math
f(2)=8-36+48=20,
```

dan $x=4$ minimum lokal dengan nilai

```math
f(4)=64-144+96=16.
```

Sebagai polinomial derajat ganjil, fungsi tidak mempunyai maksimum atau minimum global pada seluruh garis real. Jadi hasil uji turunan kedua harus diberi label **lokal**.

### 8.3 Syarat perlu pada ekstremum yang dapat diturunkan dua kali

Jika $f$ mempunyai minimum lokal di titik dalam $a$ dan $f''(a)$ ada, maka

```math
f''(a)\ge0.
```

Sebab Fermat memberi $f'(a)=0$. Jika $f''(a)\lt 0$, uji turunan kedua memberi maksimum lokal ketat, bertentangan dengan keberadaan minimum lokal. Jadi nilai negatif mustahil.

Demikian pula maksimum lokal memberikan $f''(a)\le0$.

Tanda tidak ketat penting. Kita tidak boleh menyimpulkan seluruh minimum mempunyai $f''(a)\gt 0$.

### 8.4 Jika turunan kedua nol

Bandingkan:

```math
f(x)=x^4,\qquad
g(x)=-x^4,\qquad
h(x)=x^5.
```

Ketiganya mempunyai $f'(0)=0$ (dengan notasi masing-masing) dan turunan kedua di nol sama dengan nol.

Namun:

- $x^4$ mempunyai minimum global ketat di nol.
- $-x^4$ mempunyai maksimum global ketat di nol.
- $x^5$ tidak mempunyai ekstremum lokal di nol.

Jadi $f''(a)=0$ membuat uji turunan kedua **tidak menentukan hasil**. Kesimpulan tidak otomatis "titik infleksi". Konsep titik infleksi dan perubahan kekonveksan akan dibahas pada bab tersendiri.

Pada keadaan ini, gunakan uji tanda turunan pertama apabila memungkinkan, atau bandingkan nilai fungsi langsung.

### 8.5 Sebuah contoh ekstremum yang tidak dapat sekadar diklasifikasi

Jika $f(x)=x^4\sin^2(1/x)$ untuk $x\ne0$ dan $f(0)=0$, kita telah membuktikan bahwa $f'(0)=f''(0)=0$. Meskipun demikian, nol adalah minimum karena semua nilai nonnegatif.

Tidak ada keharusan fungsi naik monoton setelah titik minimum. Syarat pertama atau kedua yang menjadi tes **cukup** tidak harus menjadi syarat **perlu**.

Ini penting dalam pekerjaan optimasi: sebuah metode bisa gagal menentukan tipe titik, tetapi fungsi tersebut masih mungkin mempunyai solusi optimum. Kegagalan metode dan ketiadaan solusi adalah dua hal berbeda.

### 8.6 Menggabungkan teorema untuk batas percepatan matematis

Pertimbangkan fungsi posisi $s$ yang kontinu pada $[0,1]$, dua kali diferensiabel di interior, dengan $s'(t)$ kontinu pada $[0,1]$ melalui nilai ujung yang ditentukan. Syarat awal dan akhir:

```math
s(0)=0,\quad s(1)=1,\qquad s'(0)=s'(1)=0.
```

Buktikan bahwa ada $t\in(0,1)$ dengan $|s''(t)|\gt 4$.

Andaikan $|s''(t)|\le4$ bagi semua $t$. Terapkan MVT pada $v=s'$ antara nol dan $t$, serta antara $t$ dan satu:

```math
v(t)\le4t,\qquad v(t)\le4(1-t).
```

Maka $v(t)\le4\min(t,1-t)$.

Definisikan fungsi pembanding

```math
B(t)=
\begin{cases}
2t^2,&0\le t\le1/2,\\
1-2(1-t)^2,&1/2\le t\le1.
\end{cases}
```

Kedua nilai di $1/2$ sama, dan turunan kiri-kanan juga sama dengan dua. Jadi $B$ diferensiabel, dengan $B'=4\min(t,1-t)$.

Karena $B'\ge s'$, fungsi $B-s$ tidak menurun. Namun $B(0)-s(0)=0$ dan $B(1)-s(1)=0$. Fungsi yang tidak menurun dan memiliki kedua nilai ujung sama harus konstan; jadi $s=B$.

Tetapi $B$ tidak memiliki turunan kedua di $1/2$: turunan kedua dari kiri empat, dari kanan negatif empat. Ini bertentangan dengan asumsi bahwa $s$ dua kali diferensiabel di seluruh bagian dalam interval.

Jadi harus ada titik dengan $|s''(t)|\gt 4$.

Kita memperoleh batas yang ketat dari kondisi posisi dan kecepatan awal-akhir, tanpa menebak bentuk fungsi atau menggunakan integral yang belum diajarkan.

## 9. Latihan bertahap

### A. Ekstremum, Fermat, dan Rolle

1. Tentukan ekstremum global dan lokal $f(x)=-(x^2-1)^2$ pada $\mathbb R$; bedakan titik dan nilai.
2. Buktikan bahwa jika $f$ mempunyai minimum lokal di titik dalam $a$ dan diferensiabel di sana, maka $f'(a)=0$.
3. Berikan contoh minimum lokal di endpoint yang mempunyai turunan kanan berhingga dan tidak nol.
4. Berikan contoh titik stasioner yang bukan ekstremum lokal.
5. Untuk $f(x)=x^3-3x$ pada $[-3,1]$, tentukan maksimum dan minimum global dengan membandingkan semua kandidat.
6. Untuk $f(x)=|x+2|$ pada $[-4,1]$, tentukan ekstremum global.
7. Fungsi $f(x)=1/(9-x^2)$ didefinisikan pada $(-3,3)$. Tentukan keberadaan ekstremum globalnya.
8. Buat fungsi diskontinu yang mempunyai maksimum lokal ketat di $x=2$.
9. Terapkan Rolle pada $f(x)=(x+2)(x-4)$ di $[-2,4]$. Temukan titik yang dijamin.
10. Berikan fungsi yang kontinu pada interval tertutup dan memiliki endpoint sama tetapi tidak memiliki turunan nol di bagian dalam.
11. Berikan fungsi yang diferensiabel di interior dan memiliki nilai endpoint sama tetapi melanggar kesimpulan Rolle karena gagal kontinuitas di endpoint.

### B. MVT, turunan nol, batas perubahan

12. Buktikan MVT dari Rolle melalui pengurangan garis sekan.
13. Temukan semua titik MVT untuk $f(x)=x^3$ pada $[-2,2]$.
14. Temukan titik MVT untuk $f(x)=x^2+2x$ pada $[1,4]$.
15. Posisi troli $s(t)$ kontinu pada $[1,5]$ dan diferensiabel pada bagian dalam, dengan $s(1)=3$, $s(5)=19$ meter. Apa yang dapat disimpulkan?
16. Jelaskan contoh mengapa teorema "turunan nol berarti fungsi konstan" memerlukan interval.
17. Jika $f'(x)=4x^3-2$ dan $f(1)=8$, tentukan $f(x)$ pada seluruh real.
18. Jika $f''(x)=6$ dan $f'(0)=-2$, $f(0)=5$, tentukan fungsi.
19. Jika $2\le f'(x)\le5$ pada $(1,3)$ dan $f$ kontinu pada $[1,3]$, berikan batas $f(3)-f(1)$.
20. Gunakan MVT untuk memberi batas $\sqrt{26}-5$ tanpa menghitung akar dengan kalkulator.
21. Buktikan $|f(x)-f(y)|\le K|x-y|$ jika $|f'|\le K$ pada interior sebuah interval dan $f$ kontinu pada interval.
22. Berikan contoh fungsi Lipschitz yang tidak dapat diturunkan di nol.
23. Jelaskan mengapa $f(x)=x^2\sin(1/x^2)$ untuk $x\ne0$, $f(0)=0$, diferensiabel pada $[0,1]$ tetapi tidak Lipschitz pada seluruh interval tersebut.
24. Jika $|f(x)-f(y)|\le 3|x-y|^{3/2}$ untuk semua pasangan dalam interval, buktikan $f$ konstan.
25. Misalkan $f(a)=g(a)$ dan $f'(x)\gt g'(x)$ pada interval. Buktikan ketaksamaan nilai pada kedua sisi $a$.

### C. Monotoni dan uji tanda

26. Buktikan bahwa fungsi diferensiabel yang tidak menurun mempunyai turunan nonnegatif.
27. Berikan contoh fungsi naik ketat tetapi memiliki turunan nol pada suatu titik.
28. Jelaskan mengapa tanda turunan $1/x$ tidak membuat fungsi turun ketat pada keseluruhan domain terpecah.
29. Buktikan bahwa bila $f'\gt 0$ pada $(a,b)$ dan $f$ kontinu pada $[a,b]$, fungsi naik ketat pada seluruh interval tertutup.
30. Untuk $f(x)=\frac12x+x^2\sin(1/x)$ bagi $x\ne0$, $f(0)=0$, buktikan $f'(0)=1/2$ tetapi tidak naik pada lingkungan nol mana pun.
31. Tentukan akar, titik stasioner, tanda turunan, dan ekstremum lokal $P(x)=x^3-27x$.
32. Tentukan informasi sketsa grafik $Q(x)=x^4-18x^2$ termasuk simetri, akar, ekstremum, dan perilaku jauh.
33. Analisis cabang, asimtot dan ekstremum $F(x)=x+1+9/(x+1)$ pada $x\ne-1$.
34. Analisis $G(x)=(x^2-9)/(x-3)$ pada domain aslinya. Apakah $x=3$ titik kritis?
35. Untuk $h(x)=x^5$, gunakan uji tanda turunan pertama untuk menjelaskan status stasioner di nol.
36. Misalkan fungsi $h$ kontinu di $c$, turun ketat segera di kiri, dan naik ketat segera di kanan. Buktikan bahwa $c$ merupakan minimum lokal ketat.
37. Buat fungsi yang turun di kiri dan naik di kanan nol tetapi tidak minimum di nol karena nilai khusus terputus.
38. Jelaskan mengapa fungsi $x^4\sin^2(1/x)$, diisi nol pada nol, mempunyai minimum di nol meskipun tidak naik pada setiap lingkungan kanan nol.

### D. Rolle berulang, hitungan dan keunikan

39. Buktikan polinomial derajat tujuh tidak dapat mempunyai delapan akar real berbeda.
40. Jika fungsi $f$ kontinu pada $[0,4]$, tiga kali diferensiabel pada $(0,4)$, dan memiliki empat akar berbeda dalam interval, buktikan $f'''$ bernilai nol di suatu titik dalam.
41. Buktikan dua polinomial berbeda berderajat paling besar empat bertemu di paling banyak empat titik. Mengapa syarat berbeda penting?
42. Buat dua polinomial berderajat tiga dan lima yang bertemu tepat lima kali.
43. Untuk polinomial berderajat enam dengan koefisien utama positif, jika terdapat dua maksimum lokal, berapa minimum lokalnya?
44. Buat polinomial berderajat lima yang mempunyai dua titik stasioner nondegenerat dan klasifikasikan kedua ekstremum.
45. Buktikan persamaan $x^3+2x=7$ mempunyai tepat satu akar melalui IVT dan Rolle atau monotoni.
46. Buktikan fungsi $x^2-\cos x$ mempunyai tepat dua akar real.
47. Jika $F:[0,4]\to[0,4]$ kontinu dan $F'$ ada serta tidak pernah sama dengan satu di $(0,4)$, buktikan ada tepat satu titik tetap.
48. Ambil $f(x)=x^3$ dan polinomial interpolasi affine $P(x)=x$ di titik $0,1$. Cari nilai $c$ yang memenuhi rumus galat interpolasi pada $x=1/2$.

### E. Turunan kedua, kasus batas, dan integrasi konsep

49. Gunakan uji turunan kedua untuk mengklasifikasikan titik stasioner $f(x)=x^3-6x^2+9x+1$.
50. Gunakan uji turunan kedua pada $g(x)=x^4-2x^2$.
51. Berikan tiga fungsi yang memiliki $f'(0)=f''(0)=0$, masing-masing dengan minimum, maksimum, dan tanpa ekstremum di nol.
52. Buktikan bahwa jika $f''(a)$ ada dan $a$ maksimum lokal interior, maka $f''(a)\le0$.
53. Buktikan jika $f''(a)\gt 0$ dan $f'(a)=0$, titik $a$ minimum lokal ketat, tanpa mengasumsikan $f''$ kontinu di lingkungan $a$.
54. Tentukan semua maksimum lokal ketat dan minimum global fungsi Thomae seperti didefinisikan pada bab terdahulu.
55. Jika $f'$ kontinuitas di $a$ dan $f'(a)\gt 0$, buktikan $f$ naik ketat dalam suatu lingkungan $a$.
56. Untuk $g(x)=2x+x^2\sin(1/x)$, $g(0)=0$, buktikan ia naik ketat pada lingkungan nol yang cukup kecil.
57. Buktikan bila fungsi kontinu pada interval dan setiap titiknya merupakan maksimum lokal atau minimum lokal, maka fungsi itu konstan.
58. Untuk posisi $s$ yang memenuhi kondisi pada bagian 8.6, jelaskan mengapa batas $|s''|\le4$ memaksa kontradiksi.
59. Jika $f'(x)=1/x$ pada $(0,\infty)$ dan $f(1)=0$, buktikan $f(xy)=f(x)+f(y)$.
60. Buktikan bahwa $P(x)=x^{2n}$ untuk bilangan bulat $n\ge2$ mempunyai minimum global ketat di nol meskipun uji turunan kedua tidak menentukan hasil di nol.

## 10. Pembahasan latihan

1. Karena $f(x)\le0$, maksimum global nol pada $x=\pm1$. Turunan $-4x(x^2-1)$. Tanda pada interval yang dipisahkan $-1,0,1$ adalah $+,-,+,-$, sehingga $\pm1$ maksimum lokal ketat dan nol minimum lokal ketat, dengan nilai $-1$. Pada ekor, fungsi menuju $-\infty$, sehingga tidak ada minimum global.
2. Di sekitar $a$, pembilang $f(a+h)-f(a)\ge0$. Bila $h\gt 0$ rasio nonnegatif; bila $h\lt 0$ nonpositif. Karena limit dua sisi sama, nilainya nol.
3. $f(x)=x$ pada $[0,2]$, minimum di nol dengan turunan kanan satu.
4. $f(x)=x^3$, $f'(0)=0$; di kiri nilainya negatif dan kanan positif.
5. Kandidat $-3,-1,1$ (titik stasioner $\pm1$, dengan $1$ juga endpoint). Nilai masing-masing $-18,2,-2$. Maksimum dua di $-1$; minimum $-18$ di $-3$.
6. Minimum nol di $-2$. Nilai endpoint kiri dua dan kanan tiga, sehingga maksimum tiga di $1$.
7. Penyebut positif dan paling besar sembilan, sehingga $f(x)\ge1/9=f(0)$. Nilai menuju tak berhingga pada kedua endpoint terbuka, jadi tidak ada maksimum.
8. Tetapkan $f(x)=x$ bagi $x\ne2$ dan $f(2)=10$. Pada lingkungan $(1,3)$ semua nilai lain lebih kecil dari sepuluh.
9. Nilai endpoint sama-sama nol. Turunan $2x-2$, sehingga titik Rolle $x=1$.
10. $|x|$ pada $[-1,1]$ kontinu dan endpoint sama, tetapi turunan tidak nol di titik tempat ia ada dan tidak ada di nol.
11. Tetapkan $f(0)=2$, $f(x)=2x$ bagi $0\lt x\le1$. Endpoint keduanya dua; turunan interior dua. Fungsi terputus di nol.
12. Dengan $m=(f(b)-f(a))/(b-a)$, definisikan $H(x)=f(x)-[f(a)+m(x-a)]$. Fungsi $H$ kontinu pada interval tertutup, diferensiabel di interior dan kedua endpoint nol. Rolle memberi $H'(c)=0$, yakni $f'(c)=m$.
13. Gradien sekan $(8-(-8))/4=4$. Syarat $3c^2=4$, sehingga $c=\pm2/\sqrt3$; kedua titik masuk $(-2,2)$.
14. Nilai endpoint $3$ dan $24$; gradien sekan $21/3=7$. Turunan $2x+2$, jadi $c=5/2$.
15. Gradien sekan $16/4=4$ m/s. Oleh MVT, ada waktu $c\in(1,5)$ dengan kecepatan sesaat $4$ m/s.
16. Fungsi yang bernilai satu di $(-\infty,0)$ dan dua di $(0,\infty)$ memiliki turunan nol di seluruh domainnya tetapi bukan satu konstanta. Tiap komponen interval tetap konstan.
17. $F(x)=x^4-2x+C$, karena calon tersebut memiliki turunan yang benar dan selisih terhadap $f$ konstan. Dari $F(1)=1-2+C=8$, kita peroleh $C=9$.
18. $f'(x)=6x+C_1$ dan $C_1=-2$. Maka $f(x)=3x^2-2x+C_2$ dengan $C_2=5$.
19. Dari MVT, $f(3)-f(1)=2f'(c)$ untuk $1\lt c\lt 3$. Jadi $4\le f(3)-f(1)\le10$.
20. Terapkan MVT pada akar di $[25,26]$. Turunannya $1/(2\sqrt x)$, sehingga

```math
\frac1{2\sqrt{26}}\lt \sqrt{26}-5\lt \frac1{10}.
```

Jika ingin batas yang hanya bilangan rasional, gunakan $\sqrt{26}\lt 6$ sehingga $1/12\lt \sqrt{26}-5\lt 1/10$.

21. Jika $x\lt y$, MVT memberi $f(y)-f(x)=f'(c)(y-x)$. Ambil nilai mutlak, lalu gunakan $|f'(c)|\le K$. Urutan masukan lain ditangani dengan menukarnya.
22. $f(x)=|x|$ Lipschitz dengan konstanta satu melalui ketaksamaan segitiga terbalik, tetapi turunan kiri-kanan di nol berbeda.
23. Di nol, hasil bagi $x\sin(1/x^2)\to0$. Pada $x\gt 0$, turunan $2x\sin(1/x^2)-(2/x)\cos(1/x^2)$. Untuk $x_n=1/\sqrt{2n\pi}$, turunan $-2/x_n$ tak terbatas. Jika Lipschitz global dengan konstanta $K$, semua turunan pada interior harus dibatasi oleh $K$ dari limit hasil bagi. Kontradiksi.
24. Pada titik dalam, untuk $h\ne0$ besar hasil bagi paling besar $3|h|^{1/2}\to0$. Jadi turunan nol. Ketaksamaan semula juga menjamin kontinuitas (termasuk ujung). MVT memberi fungsi konstan.
25. Selisih $H=f-g$ berturunan positif, sehingga naik ketat. $H(a)=0$, maka $H(x)\gt 0$ bagi $x\gt a$ dan $H(x)\lt 0$ bagi $x\lt a$.
26. Untuk $h\gt 0$, pembilang nonnegatif; untuk $h\lt 0$, pembilang nonpositif dan penyebut negatif. Kedua rasio nonnegatif. Limit yang ada juga nonnegatif.
27. $x^3$ naik ketat pada real, tetapi $f'(0)=0$.
28. MVT tidak bisa diterapkan antara masukan berbeda tanda karena segmennya memuat nol di luar domain. Pada masing-masing cabang fungsi turun ketat, tetapi $f(-1)=-1\lt 1=f(1)$ menunjukkan bukan turun ketat pada domain penuh.
29. Untuk sembarang $a\le u\lt v\le b$, pembatasan fungsi pada $[u,v]$ memenuhi MVT. Peroleh $f(v)-f(u)=f'(c)(v-u)\gt 0$. Jadi naik ketat termasuk endpoint.
30. Di nol, hasil bagi $1/2+x\sin(1/x)\to1/2$. Untuk $x_n=1/(2n\pi)$, turunan $1/2+2x_n\sin(2n\pi)-\cos(2n\pi)=-1/2$. Barisan masuk setiap lingkungan nol, sehingga fungsi tidak dapat naik di lingkungan itu.
31. Akar $x=0,\pm3\sqrt3$. Turunan $3(x^2-9)$, titik stasioner $\pm3$. Tanda $+,-,+$. Maksimum lokal $P(-3)=54$, minimum lokal $P(3)=-54$. Tidak ada ekstremum global karena ekor menuju $\mp\infty$.
32. Fungsi genap. Akar $0,\pm3\sqrt2$. Turunan $4x(x-3)(x+3)$, tanda $-,+,-,+$. Minimum lokal di $\pm3$ bernilai $81-162=-81$, maksimum lokal di nol bernilai nol. Kuadrat sempurna $Q=(x^2-9)^2-81$ membuktikan minimum global $-81$. Kedua ekor menuju $+\infty$.
33. Domain $x\ne-1$. Asimtot vertikal $x=-1$ dengan limit kiri $-\infty$, kanan $+\infty$. Asimtot miring $y=x+1$. Turunan $1-9/(x+1)^2$ memiliki nol ketika $x=-4,2$. Tanda positif pada $(-\infty,-4)$ dan $(2,\infty)$, negatif pada $(-4,-1)$ dan $(-1,2)$. Maksimum lokal $F(-4)=-6$, minimum lokal $F(2)=6$. Fungsi tidak memiliki akar.
34. Sama dengan $x+3$ ketika $x\ne3$. Grafik garis dengan lubang $(3,6)$; turunan satu pada domain, tidak ada titik kritis. $3$ bukan anggota domain, sehingga bukan titik kritis.
35. Turunan $5x^4$ positif untuk setiap $x\ne0$. Tanda sama di kedua sisi nol, maka nol bukan ekstremum, meskipun stasioner.
36. Pada sisi kiri, nilai sebelum $c$ lebih besar dari atau sama dengan nilai limit di $c$, karena fungsi turun ketat. Dengan memilih titik perantara antara $x\lt c$ dan $c$, diperoleh ketaksamaan ketat terhadap nilai di $c$ (kontinuitas). Pada sisi kanan, gunakan naik ketat. Jadi semua titik dekat selain $c$ lebih tinggi.
37. $f(x)=|x|$ bagi $x\ne0$, tetapi $f(0)=5$. Turunan negatif di kiri dan positif di kanan. Namun nol maksimum lokal ketat karena nilai dekatnya di bawah lima. Syarat kontinu pada uji tanda gagal.
38. Fungsi nonnegatif dan nilai nol di nol. Pada setiap lingkungan kanan nol, $x=1/(n\pi)$ memberi nilai nol dan $x=1/(\pi/2+n\pi)$ memberi nilai positif. Nilai mendatar nol berulang seusai nilai positif, sehingga tidak ada interval kanan yang tidak menurun.
39. Jika polinomial derajat tujuh mempunyai delapan akar berbeda, Rolle memberi sedikitnya tujuh akar berbeda dari turunan berderajat enam. Ini bertentangan dengan batas jumlah akar polinomial derajat enam (diperoleh melalui induksi).
40. Dari empat akar, Rolle memberi tiga akar $f'$. Dari tiga akar itu, Rolle pada $f'$ memberi dua akar $f''$. Rolle sekali lagi memberi akar $f'''$. Semua segmen setelah langkah pertama berada dalam interior, tempat syarat regularitas cukup.
41. Selisih polinomial berbeda adalah polinomial tak nol derajat paling besar empat, sehingga mempunyai paling banyak empat akar berbeda. Jika kedua polinomial identik, setiap masukan memberi perpotongan.
42. Ambil $Q(x)=x^3$ dan $P(x)=x^3+(x-1)(x-2)(x-3)(x-4)(x-5)$. Derajat $3$ dan $5$; selisih nol tepat pada lima integer tersebut.
43. Karena derajat genap dan koefisien utama positif, tanda turunan pada ekor kiri negatif dan ekor kanan positif. Pergantian tanda maksimum/minimum bergantian, dimulai dan diakhiri minimum. Maka jumlah minimum $2+1=3$.
44. Pilih $P'(x)=(x-1)(x+1)(1+x^2)=x^4-1$. Ambil $P(x)=x^5/5-x$. Titik stasioner $\pm1$. $P''(x)=4x^3$ memberi negatif di $-1$ (maksimum) dan positif di $1$ (minimum), nondegenerat.
45. Untuk $f(x)=x^3+2x-7$, nilai di $1$ adalah $-4$ dan di $2$ adalah $5$, sehingga akar ada. Turunan $3x^2+2\gt 0$, sehingga naik ketat atau, secara ekuivalen, Rolle menghalangi dua akar. Jadi tepat satu.
46. Jika $|x|\gt 1$, $x^2-\cos x\gt 0$. Pada $(0,1]$, turunan $2x+\sin x\gt 0$. Nilai di nol negatif satu, nilai di satu positif, sehingga tepat satu akar positif dalam $(0,1)$. Fungsi genap memberi tepat satu negatif. Nol bukan akar.
47. Fungsi $H(x)=F(x)-x$ kontinu, $H(0)\ge0$ dan $H(4)\le0$. IVT (atau endpoint nol) memberi titik tetap. Jika ada dua, Rolle pada $H$ memberi $F'(c)-1=0$, bertentangan dengan hipotesis.
48. $P(1/2)=1/2$, $f(1/2)=1/8$, selisih $-3/8$. Produk $(x-0)(x-1)=(1/2)(-1/2)=-1/4$. Karena $f''(c)=6c$, rumus memberi $-3/8=3c(-1/4)=-3c/4$. Jadi $c=1/2$, di dalam $(0,1)$.
49. $f'(x)=3x^2-12x+9=3(x-1)(x-3)$. Turunan kedua $6x-12$, negatif di $1$ dan positif di $3$. Maksimum lokal di $1$ bernilai $5$, minimum lokal di $3$ bernilai satu.
50. $g'(x)=4x(x-1)(x+1)$; titik stasioner $-1,0,1$. Turunan kedua $12x^2-4$: positif di $\pm1$ (minimum lokal, nilai $-1$) dan negatif di nol (maksimum lokal, nilai nol).
51. $x^4$ minimum, $-x^4$ maksimum, $x^5$ bukan ekstremum. Ketiganya memiliki turunan pertama dan kedua nol di nol.
52. Fermat memberi $f'(a)=0$. Jika $f''(a)\gt 0$, uji turunan kedua memaksa minimum lokal ketat, bertentangan dengan maksimum lokal. Jadi $f''(a)\le0$.
53. Karena $f''(a)=\lim_{h\to0}f'(a+h)/h\gt 0$, rasio positif bagi $h$ cukup kecil dan tidak nol. Jadi turunan pertama negatif di kiri dan positif di kanan. Diferensiabilitas di lingkungan memberi kontinuitas, maka uji tanda membuktikan minimum lokal ketat. Tidak diperlukan kontinuitas $f''$.
54. Pada rasional $p/q$, pilih lingkungan yang menjauhi semua rasional lain dengan penyebut $\le q$. Nilai di sana lebih kecil dari $1/q$, sehingga semua rasional maksimum lokal ketat. Semua irasional bernilai nol dan fungsi nonnegatif, sehingga minimum global. Setiap lingkungan irasional mengandung rasional bernilai positif dan irasional lain bernilai nol; bukan maksimum lokal ketat atau minimum ketat.
55. Kontinuitas $f'$ di $a$ memberi lingkungan dengan $f'(x)\gt f'(a)/2\gt 0$. MVT memberi naik ketat pada lingkungan tersebut.
56. Untuk $x\ne0$,

```math
g'(x)=2+2x\sin(1/x)-\cos(1/x)\ge1-2|x|.
```

Bila $|x|\lt 1/2$, ini positif. Di nol turunan dua. Maka turunan positif pada seluruh $(-1/2,1/2)$; fungsi naik ketat menurut MVT.
57. Untuk setiap ekstremum lokal interior, pilih endpoint rasional yang mengapit titik di dalam lingkungan ekstremumnya. Nilai ekstremum tersebut merupakan maksimum atau minimum di sebuah interval dengan endpoint rasional. Hanya terhitung banyak pasangan rasional, tiap interval memiliki satu nilai maksimum dan satu nilai minimum. Jadi himpunan keluaran ekstremum lokal terhitung (endpoint domain menambah paling banyak dua). Jika setiap titik merupakan salah satunya, citra fungsi terhitung. Tetapi jika fungsi kontinu dan tidak konstan pada interval, IVT memastikan citranya memuat interval tak terhitung. Kontradiksi.
58. Andaikan $|s''|\le4$. MVT memberi $s'(t)\le4t$ dan $s'(t)\le4(1-t)$. Fungsi pembanding $B(t)=2t^2$ di kiri $1/2$, dan $1-2(1-t)^2$ di kanan, mempunyai $B'\ge s'$ dan nilai endpoint sama dengan $s$. Maka $B-s$ tidak menurun dengan nilai ujung sama, sehingga identik nol. Tetapi $B$ tidak dapat diturunkan dua kali di $1/2$. Kontradiksi.
59. Untuk $y\gt 0$ tetap, turunkan $f(xy)-f(x)$ terhadap $x$: $y/(xy)-1/x=0$. Jadi fungsi konstan pada $(0,\infty)$. Nilainya di $x=1$ adalah $f(y)-f(1)=f(y)$. Hasil terbukti.
60. $P(x)=x^{2n}\gt 0=P(0)$ bagi $x\ne0$. Jadi minimum global ketat di nol. Turunan pertama dan kedua di nol keduanya nol karena $2n\ge4$, sehingga uji turunan kedua tidak memberikan informasi.

## 11. Evaluasi mandiri Bab 7.1 A

Setiap soal bernilai empat poin. Nyatakan hipotesis, metode, dan batas kesimpulan.

1. Nyatakan dan buktikan teorema Fermat untuk maksimum interior yang diferensiabel. Berikan contoh yang menunjukkan kebalikan teorema salah.
2. Tentukan maksimum dan minimum global $f(x)=x^3-12x$ pada $[-3,4]$. Periksa endpoint dan semua titik kritis.
3. Buktikan teorema Rolle melalui EVT dan Fermat, lalu berikan kontra­contoh saat syarat diferensiabilitas interior gagal.
4. Buktikan MVT dari Rolle dengan fungsi selisih garis sekan. Terapkan pada $f(x)=x^2-3x$ di $[1,5]$ dan cari titik MVT.
5. Buktikan fungsi dengan turunan nol di setiap titik dalam interval dan kontinu pada interval tersebut adalah konstan. Jelaskan kasus domain terpecah. Tentukan $f(x)$ jika $f''(x)=12x^2$ dan $f'(0)=3$, $f(0)=1$.
6. Jika $|f'(x)|\le4$ pada interior $[a,b]$ dan fungsi kontinu pada interval itu, buktikan batas perubahan $|f(y)-f(x)|\le4|y-x|$. Gunakan untuk memberi batas nilai $f(2{,}1)$ jika $2,2{,}1\in[a,b]$ dan $f(2)=7$.
7. Analisis domain, asimtot dan ekstremum lokal dari $g(x)=x-1+1/(x-1)$ pada domain aslinya. Gunakan uji turunan pertama dan jangan menganggap kutub sebagai titik kritis.
8. Buktikan melalui Rolle bahwa persamaan $x^5+x=2$ mempunyai tepat satu solusi real. Berikan juga alasan keberadaan solusi.
9. Buktikan uji turunan kedua untuk minimum lokal ketat. Berikan contoh bahwa turunan kedua nol tidak menentukan jenis ekstremum.
10. Untuk polinomial $P$ berderajat genap dengan koefisien utama positif, jelaskan hubungan jumlah maksimum dan minimum lokal. Buat contoh berderajat empat dengan tepat satu maksimum lokal dan dua minimum lokal.

## 12. Kunci evaluasi

1. Jika $a$ maksimum lokal interior, pembilang $f(a+h)-f(a)$ tidak positif dalam lingkungan. Hasil bagi kanan tidak positif dan hasil bagi kiri tidak negatif. Karena kedua limit sama dengan turunan berhingga, nilainya nol. Kebalikan salah untuk $f(x)=x^3$ di nol, karena turunan nol tetapi nilai di kiri dan kanan memiliki tanda berbeda.

2. Turunan $3(x^2-4)$ nol di $\pm2$. Kandidat $-3,-2,2,4$. Nilai:

```math
f(-3)=9,\qquad f(-2)=16,\qquad
f(2)=-16,\qquad f(4)=16.
```

Minimum $-16$ di $2$, maksimum $16$ di $-2$ dan $4$.

3. Jika kontinu pada $[a,b]$, EVT memberi maksimum dan minimum. Jika fungsi konstan, semua titik dalam memiliki turunan nol. Jika tidak dan endpoint bernilai sama, salah satu ekstremum memiliki nilai berbeda dari endpoint, sehingga terjadi di interior. Fermat memberi turunan nol. Kontracontoh: $|x|$ pada $[-1,1]$ memenuhi kontinuitas dan endpoint sama, tetapi tidak diferensiabel di nol dan tidak punya turunan nol.

4. Ambil $m=(f(b)-f(a))/(b-a)$ dan $H(x)=f(x)-[f(a)+m(x-a)]$. Kedua endpoint $H$ nol, sehingga Rolle memberi $H'(c)=0$, yakni $f'(c)=m$. Pada contoh, $f(1)=-2$, $f(5)=10$, sehingga $m=3$. Turunan $2x-3$, dan $2c-3=3$ memberi $c=3\in(1,5)$.

5. Untuk sembarang $u\lt v$ dalam interval, MVT memberi $f(v)-f(u)=f'(c)(v-u)=0$. Pada domain terpecah, hanya setiap komponen interval dijamin mempunyai konstanta sendiri. Dari $f''(x)=12x^2$, $f'(x)=4x^3+C_1$ dengan $C_1=3$. Maka $f(x)=x^4+3x+C_2$ dengan $C_2=1$.

6. Bila $x\lt y$, MVT memberi $f(y)-f(x)=f'(c)(y-x)$. Ambil nilai mutlak dan gunakan batas turunan; urutan sebaliknya cukup tukar titik. Untuk contoh,

```math
|f(2{,}1)-7|\le4(0{,}1)=0{,}4
```

sehingga $6{,}6\le f(2{,}1)\le7{,}4$.

7. Domain $x\ne1$. Asimtot vertikal $x=1$, limit kiri $-\infty$ dan kanan $+\infty$. Asimtot miring $y=x-1$. Turunan $1-1/(x-1)^2=x(x-2)/(x-1)^2$. Tanda positif pada $(-\infty,0)$ dan $(2,\infty)$, negatif pada $(0,1)$ dan $(1,2)$. Maksimum lokal $g(0)=-2$ dan minimum lokal $g(2)=2$. Kutub bukan anggota domain.

8. Fungsi $f(x)=x^5+x-2$ kontinu, $f(0)=-2$ dan $f(2)=32$, sehingga IVT memberi akar. Turunannya $5x^4+1\gt 0$. Jika ada dua akar berbeda, Rolle memaksa turunannya nol di antaranya, bertentangan. Maka tepat satu (dalam contoh ini $x=1$).

9. Asumsikan $f'(a)=0$ dan $f''(a)\gt 0$. Definisi turunan kedua memberi $f'(a+h)/h\gt 0$ untuk $h$ cukup kecil dan tidak nol. Maka turunan kiri negatif, kanan positif. Kontinuitas dan uji turunan pertama memberikan minimum ketat. Turunan kedua nol tidak menentukan hasil: $x^4$ minimum, $-x^4$ maksimum, $x^5$ bukan ekstremum, seluruhnya memiliki turunan pertama/kedua nol di nol.

10. Tanda turunan polinomial derajat genap positif adalah negatif pada ekor kiri dan positif pada ekor kanan. Maksimum lokal dan minimum lokal terjadi ketika tanda berubah dan mereka bergantian; pergantian pertama dari negatif ke positif menghasilkan minimum, dan pergantian terakhir juga minimum. Maka jumlah minimum satu lebih banyak dari maksimum. Contoh $P(x)=x^4-2x^2$ memiliki turunan $4x(x-1)(x+1)$, tanda $-,+,-,+$ pada empat interval. Minimum lokal di $-1,1$ dan maksimum lokal di nol.

**Gerbang penguasaan:** capai minimal 32 dari 40 poin. Jika soal 1–3 belum benar, ulangi syarat interior, titik tak diferensiabel, endpoint, EVT, serta Rolle. Jika soal 4–6 belum benar, ulangi pembuktian melalui garis sekan dan konsekuensi MVT. Jika soal 7–10 belum benar, ulangi pemisahan domain, tabel tanda, keunikan akar, dan keterbatasan uji turunan kedua.

## 13. Atribusi dan batas pembahasan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 11 hlm. cetak 188–218 (PDF 207–237) dibaca penuh. Landasan: ekstremum lokal/global dan Fermat (188–192), Rolle/MVT (192–194), turunan nol/selisih/tanda dan sketsa (195–201), uji kedua (201–203), serta keluarga soal terkait keterbatasan turunan, Lipschitz, keunikan akar, paritas ekstrem, interpolasi, monotoni lokal dan global, dan ekstremum tidak biasa (205–218). Teorema ekstensi turunan hlm. 203, Darboux, Cauchy MVT, l'Hôpital dan Appendix kekonveksan, akan dipelajari terpisah. Aplikasi optimasi geometri dan biaya disusun pada unit optimasi berikutnya; tidak diklaim selesai dalam bab ini.
- **R3:** Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy*, edisi perluasan 1998. Bab X hlm. cetak 103–115 (PDF 110–122) diperiksa langsung sebelumnya, dan Bab XI hlm. cetak 116–131 (PDF 123–138) dibaca penuh. Konsep gradien, metode mencari kandidat stasioner, membedakan minimum/maksimum, domain dan cusp merupakan landasan. Pemeriksaan beberapa sampel numerik bukan bukti ekstremum; kita membuktikan syarat melalui teorema Fermat, EVT, MVT dan tanda turunan. Keluarga optimasi ukuran bangun, serta laju terkait, diperdalam pada bab aplikasi yang sesuai.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, 1996. Bab VIII §2–3, hlm. cetak 414–433 (PDF 439–458), diperiksa melalui OCR scan. Interpretasi gradien dan turunan kedua, sketsa dan batas penentuan ekstremum merupakan referensi pendukung. Kekonveksan/geometri titik infleksi dibahas tersendiri; turunan kedua nol tidak dipakai untuk menyimpulkan infleksi.
- Penjelasan, contoh numerik, latihan, dan solusi disusun secara orisinal dan tidak menyalin urutan soal sumber.
