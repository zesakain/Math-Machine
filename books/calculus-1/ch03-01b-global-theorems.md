# Bab CI 3.1 B — Teorema global kontinuitas dan keberadaan solusi

Pada bab sebelumnya kita membuktikan bahwa fungsi kontinu menjaga toleransi keluaran di sekitar satu titik. Tetapi banyak pertanyaan tidak bisa dijawab hanya dengan memeriksa satu lingkungan.

Misalnya, apakah suatu persamaan mempunyai solusi real? Apakah suatu nilai terbesar benar-benar dicapai? Dapatkah kita memperkirakan posisi akar dengan jaminan galat?

Kita akan membuktikan tiga teorema fundamental kontinuitas. Ketiganya bergantung pada kelengkapan bilangan real, bukan sekadar gambar grafik.

## 1. Teorema nilai antara: dari kelengkapan menuju akar

### 1.1 Pernyataan dan hipotesis

**Teorema nilai antara** (*Intermediate Value Theorem*, IVT). Jika $a<b$, $f:[a,b]\to\mathbb R$ kontinu pada $[a,b]$, dan $c$ terletak di antara $f(a)$ dan $f(b)$, maka ada $r\in[a,b]$ dengan $f(r)=c$.

Bila $f(a)<c<f(b)$ atau $f(b)<c<f(a)$, titik $r$ berada di $(a,b)$. Jika $c=f(a)$ atau $c=f(b)$, endpoint yang bersangkutan sudah merupakan solusi.

Dalam kasus khusus $c=0$ dengan $f(a)<0<f(b)$, hasil ini disebut teorema Bolzano. Nama itu menghormati Bernard Bolzano yang memformalkan keberadaan akar menggunakan sifat bilangan real.

- **Intermediate** berasal dari Latin *intermedius*, berada di tengah.
- **Teorema keberadaan** memberitahukan bahwa objek yang memenuhi syarat pasti ada. Ia tidak otomatis memberikan rumus objek atau membuktikan keunikannya.

Akan kita buktikan terlebih dahulu kasus tanda berlawanan.

### 1.2 Bukti menggunakan supremum: akar pertama

Kita gunakan aksioma batas atas terkecil: setiap himpunan bilangan real tidak kosong yang terbatas di atas mempunyai supremum real.

Definisikan

```math
A=\{t\in[a,b]:f(x)<0\text{ untuk setiap }x\in[a,t]\}.
```

Perhatikan baik-baik arti himpunan ini. Kita tidak sekadar memilih semua titik yang menghasilkan nilai negatif. Kita memilih panjang bagian awal interval yang **seluruhnya** bernilai negatif.

Karena $f(a)<0$, maka $a\in A$. Karena kontinuitas dari kanan dan pelestarian tanda, ada lingkungan awal dengan $f<0$, sehingga $A$ memuat suatu titik lebih besar dari $a$.

Karena $f(b)>0$, kontinuitas dari kiri menjamin lingkungan akhir dengan $f>0$. Tidak ada anggota $A$ dalam lingkungan akhir tersebut.

Himpunan $A$ tidak kosong dan terbatas di atas. Definisikan

```math
r=\sup A.
```

Dari kedua lingkungan tadi, $a<r<b$.

Kita perlu membuktikan dua hal: pertama, $f$ negatif pada setiap $x<r$ di interval; kedua, $f(r)=0$.

Untuk $x\in[a,r)$, karena $x<\sup A$, ada $t\in A$ dengan $x<t$. Definisi $A$ mengatakan $f(x)<0$. Maka seluruh $[a,r)$ negatif.

Sekarang ada tiga kemungkinan:

- Jika $f(r)>0$, pelestarian tanda lokal memberikan $f(x)>0$ untuk beberapa titik $x<r$ yang cukup dekat dengan $r$. Ini bertentangan dengan negatifnya seluruh $[a,r)$.
- Jika $f(r)<0$, pelestarian tanda lokal memberikan lingkungan $r$ dengan $f<0$. Karena seluruh $[a,r)$ juga negatif, kita bisa memperoleh $t>r$ dengan $f<0$ pada $[a,t]$. Ini berarti $t\in A$, bertentangan dengan $r$ sebagai batas atas.
- Karena kedua tanda bukan nol mustahil, harus berlaku $f(r)=0$.

Bukti selesai. Karena tidak ada akar sebelumnya pada $[a,r)$, bukti sekaligus menunjukkan bahwa $r$ merupakan akar terkecil dalam $[a,b]$.

Kelengkapan dipakai pada langkah menemukan supremum. Jika kita hanya tahu $A$ mempunyai batas atas, belum selesai: tidak setiap himpunan dalam sistem bilangan yang tidak lengkap mempunyai batas atas terkecil dalam sistem tersebut.

Untuk mengubah hasil ini menjadi IVT bagi nilai $c$, gunakan

```math
g(x)=f(x)-c.
```

Fungsi $g$ kontinu. Jika $f(a)<c<f(b)$, kedua tanda $g$ berlawanan. Jika urutan terbalik, gunakan $c-f(x)$.

### 1.3 Versi lain: akar paling kanan yang mengakhiri daerah negatif

Definisikan himpunan berbeda

```math
B=\{x\in[a,b]: f(x)<0\}.
```

Himpunan ini memuat semua titik negatif, bukan hanya bagian awal. Ambil $s=\sup B$. Kontinuitas dan dua tanda pada endpoint menjamin $a<s<b$.

Jika $f(s)<0$, titik yang sedikit lebih besar dari $s$ juga negatif, kontradiksi dengan batas atas.

Jika $f(s)>0$, ada lingkungan positif di sekitar $s$. Namun sifat supremum menjamin anggota $B$ di lingkungan tersebut dari kiri, kontradiksi.

Maka $f(s)=0$.

Kedua konstruksi dapat memberikan akar berbeda. Ambil polinomial

```math
f(x)=(x-1)(x-2)(x-4)
```

pada $[0,5]$. Akar pertama adalah $1$. Fungsi negatif kembali pada $(2,4)$, sehingga $\sup B=4$.

Jangan menyatakan $\sup B$ selalu akar terbesar. Akar tangensial yang terjadi setelah daerah negatif terakhir bisa lebih besar. Untuk memperoleh akar terbesar secara umum, gunakan himpunan semua akar dan argumen limit berikut: himpunan itu tidak kosong, terbatas, dan titik supremumnya merupakan limit anggota himpunan akar. Kontinuitas memaksa nilai fungsi di supremum tetap nol.

Akar terkecil dan terbesar tidak menjamin adanya akar urutan kedua yang terkecil. Kita akan mengkaji contoh itu pada latihan.

Sebagai penerapan, misalkan $f(a)=f(b)=0$ dan $f(x_0)>0$ untuk suatu $a<x_0<b$. Himpunan akar pada $[a,x_0]$ mempunyai anggota terbesar $u$, dan himpunan akar pada $[x_0,b]$ mempunyai anggota terkecil $v$. Keberadaan ekstrem akar mengikuti argumen supremum di atas dan argumen infimum yang sepadan. Karena $f(x_0)>0$, kita mempunyai $u<x_0<v$. Tidak ada titik nol dalam $(u,v)$, sehingga IVT dan nilai positif di $x_0$ memastikan seluruh $f$ positif pada $(u,v)$.

Demikian pula, jika $f(a)<f(b)$, ambil $v$ sebagai titik pertama tempat $f(v)=f(b)$, lalu $u$ sebagai titik terakhir dalam $[a,v]$ tempat $f(u)=f(a)$. Pada $(u,v)$, fungsi tidak dapat mengambil salah satu nilai batas. Jika suatu nilai lebih kecil dari $f(a)$, IVT pada segmen menuju $v$ memaksa nilai $f(a)$ setelah $u$. Jika suatu nilai lebih besar dari $f(b)$, IVT pada segmen dari $u$ memaksa nilai $f(b)$ sebelum $v$. Kedua hal mustahil. Maka $f(a)<f(x)<f(b)$ pada $(u,v)$.

Kedua konstruksi menunjukkan bahwa "akar pertama" dan "akar terakhir" dapat digunakan untuk menemukan wilayah yang seluruh tandanya atau seluruh rentang nilainya terkontrol.

### 1.4 Bukti dengan interval tersarang

Ada bukti kedua yang juga memberi algoritme.

Mulai dengan $I_0=[a,b]$ dengan $f(a)<0<f(b)$. Ambil titik tengah

```math
m_0=\frac{a+b}{2}.
```

Jika $f(m_0)=0$, selesai. Jika $f(m_0)<0$, simpan $I_1=[m_0,b]$. Jika $f(m_0)>0$, simpan $I_1=[a,m_0]$.

Setiap interval yang disimpan memiliki dua endpoint dengan tanda berlawanan. Ulangi prosedur.

Jika tidak pernah menemukan akar tepat pada titik tengah, kita memperoleh

```math
I_0\supset I_1\supset I_2\supset\cdots,\qquad
|I_n|=\frac{b-a}{2^n}.
```

Menurut teorema interval tersarang yang telah dipelajari, ada satu titik bersama $r$ di seluruh interval tersebut.

Andaikan $f(r)>0$. Kontinuitas memberikan lingkungan $r$ di mana $f>0$. Karena panjang $I_n\to0$ dan semua $I_n$ memuat $r$, untuk $n$ cukup besar seluruh $I_n$ berada dalam lingkungan positif. Ini mustahil karena endpoint kiri harus negatif.

Jika $f(r)<0$, gunakan argumen sama pada endpoint kanan yang positif.

Dengan demikian $f(r)=0$.

Bukti supremum mengungkapkan sifat kelengkapan; bukti interval tersarang memperlihatkan cara memperkecil wilayah pencarian. Kedua bukti menjelaskan keberadaan melalui sifat real, bukan karena kita melihat gambar memotong sumbu.

### 1.5 IVT pada interval yang bukan tertutup seluruhnya

Suatu fungsi kontinu pada interval $J$ mengambil semua nilai antara dua nilai yang telah diambil di $J$, bahkan jika $J$ terbuka atau tak terbatas.

Mengapa? Pilih dua titik $u,v\in J$. Karena $J$ interval, segmen tertutup antara keduanya tetap berada di dalam $J$. Terapkan IVT pada segmen itu.

Contoh: $1/x$ pada $(0,\infty)$ mempunyai IVT antara setiap dua nilai yang diambil. Namun $1/x$ pada domain $\mathbb R\setminus\{0\}$ mengambil tanda positif dan negatif tanpa mengambil nol. Domain kedua bukan satu interval.

Kontinuitas adalah syarat cukup untuk sifat nilai antara. Syarat itu tidak perlu: terdapat fungsi terputus yang masih memiliki sifat nilai antara. Kita akan melihat kasus tersebut pada bagian 6.

## 2. Teorema keterbatasan pada interval tertutup

### 2.1 Dari lokal ke global

**Teorema keterbatasan.** Jika $f$ kontinu pada $[a,b]$, maka ada $M\ge0$ sehingga

```math
|f(x)|\le M
\qquad\text{untuk setiap }x\in[a,b].
```

Dari bab sebelumnya, kita tahu $f$ terbatas secara lokal di setiap titik. Tetapi setiap titik dapat membutuhkan radius yang berbeda. Tidak sah langsung mengatakan bahwa satu lingkungan tertentu sudah menutupi seluruh interval.

Kita akan menghubungkan batas-batas lokal tersebut memakai supremum.

Definisikan

```math
A=\{t\in[a,b]: f\text{ terbatas pada }[a,t]\}.
```

Himpunan $A$ tidak kosong: $a\in A$ karena satu nilai real selalu terbatas. Bahkan lokalitas di $a$ menunjukkan ada anggota $A$ yang lebih besar dari $a$ bila $a<b$.

Juga $b$ merupakan batas atas $A$. Definisikan $s=\sup A$.

Andaikan $s<b$. Kontinuitas di $s$ memberikan $\delta>0$ dan batas $M_1$ sehingga

```math
|f(x)|\le M_1
\quad\text{jika }x\in[a,b],\ |x-s|<\delta.
```

Pilih $t\in A$ dengan $s-\delta<t\le s$. Jika perlu, kurangi $\delta$. Karena $t\in A$, ada $M_2$ dengan $|f(x)|\le M_2$ pada $[a,t]$.

Sekarang pilih $u$ dengan

```math
s<u<b,\qquad u-s<\delta.
```

Pada $[t,u]$, semua titik termasuk lingkungan lokal $s$, maka $|f(x)|\le M_1$. Pada $[a,t]$, batasnya $M_2$. Karena itu pada seluruh $[a,u]$ berlaku

```math
|f(x)|\le\max(M_1,M_2).
```

Jadi $u\in A$, bertentangan dengan $u>s=\sup A$.

Maka $s=b$. Tetapi hati-hati: $\sup A=b$ tidak dengan sendirinya berarti $b\in A$.

Gunakan kontinuitas dari kiri di $b$ untuk memperoleh batas pada $[b-\eta,b]$ setelah memilih $\eta>0$ yang cukup kecil. Sifat supremum memberi anggota $A$ di dalam lingkungan itu, katakan $t>b-\eta$. Batas pada $[a,t]$ dan $[t,b]$ dapat digabung, sehingga $f$ terbatas pada seluruh $[a,b]$.

Teorema terbukti. Jika $a=b$, ia langsung benar karena domain hanya satu titik.

### 2.2 Apa yang gagal jika hipotesis dibuang?

- Pada $(0,1]$, fungsi $f(x)=1/x$ kontinu tetapi tidak terbatas di atas. Titik ujung nol tidak termuat.
- Pada $[0,1]$, definisikan $f(0)=0$ dan $f(x)=1/x$ bagi $x>0$. Domain tertutup, tetapi fungsi tidak kontinu di nol dan tidak terbatas.
- Pada $\mathbb R$, fungsi $f(x)=x$ kontinu namun tidak terbatas. Domain tertutup saja tidak cukup jika panjangnya tak terbatas.

Sifat yang penting dalam teorema ini adalah bahwa domain merupakan interval tertutup dan terbatas. Kita akan mempelajari istilah **kompak** secara lebih luas pada bab berikutnya.

## 3. Teorema nilai ekstrem: supremum harus dicapai

### 3.1 Bukti melalui fungsi resiprokal

**Teorema nilai ekstrem** (*Extreme Value Theorem*, EVT). Jika $f:[a,b]\to\mathbb R$ kontinu, maka terdapat $x_{\min},x_{\max}\in[a,b]$ dengan

```math
f(x_{\min})\le f(x)\le f(x_{\max})
\qquad (x\in[a,b]).
```

Keterbatasan menunjukkan himpunan nilai $V=\{f(x): x\in[a,b]\}$ tidak kosong dan terbatas. Oleh kelengkapan, $M=\sup V$ ada.

Kita perlu membuktikan bahwa $M$ benar-benar anggota $V$.

Andaikan tidak. Maka $M-f(x)>0$ bagi setiap $x$ pada interval. Definisikan

```math
g(x)=\frac1{M-f(x)}.
```

Karena penyebut kontinu dan tidak nol di setiap titik, $g$ kontinu pada $[a,b]$.

Tetapi dari sifat supremum, untuk setiap $\varepsilon>0$ terdapat $x$ dengan

```math
M-\varepsilon<f(x)<M.
```

Akibatnya,

```math
0<M-f(x)<\varepsilon
\quad\Longrightarrow\quad
g(x)>\frac1\varepsilon.
```

Maka $g$ tidak terbatas. Ini bertentangan dengan teorema keterbatasan pada interval tertutup.

Jadi $M=f(x_{\max})$ bagi suatu $x_{\max}\in[a,b]$. Untuk minimum, terapkan hasil yang sama pada fungsi $-f$. Maksimum $-f$ berkorespondensi dengan minimum $f$.

**Ekstrem** dari Latin *extremus*, yang paling luar atau akhir. Dalam teorema ini yang ekstrem adalah **nilai keluaran**, bukan posisi endpoint interval. Titik yang mengejar nilai maksimum atau minimum dapat berada di endpoint ataupun di bagian dalam.

Secara epistemologis, bukti tidak menunjukkan cara menghitung titik ekstrem. Ia menjamin bahwa pencarian nilai terbaik pada interval tersebut tidak sia-sia.

### 3.2 Batas atas tidak sama dengan maksimum

Untuk $f(x)=x$ pada $(0,2)$, supremum $2$, tetapi tidak ada masukan yang menghasilkan $2$. Infimum $0$, juga tidak tercapai.

Untuk fungsi tak kontinu

```math
g(x)=
\begin{cases}
x,&0\le x<2,\\
-1,&x=2,
\end{cases}
```

pada $[0,2]$, supremum $2$ tidak tercapai, tetapi minimum $-1$ tercapai.

Contoh lain: fungsi $x^2$ pada $\mathbb R$ mencapai minimum nol, meskipun domainnya tidak sesuai hipotesis EVT.

Jadi tidak memenuhi hipotesis berarti kita kehilangan jaminan, bukan bahwa kesimpulan pasti salah.

### 3.3 Norma maksimum, jarak, dan kesamaan fungsi

Jika $f$ kontinu pada interval tertutup $I$, maka $|f|$ kontinu. Oleh EVT, maksimum nilai mutlak tercapai. Kita definisikan

```math
\|f\|_{\infty}=\max_{x\in I}|f(x)|.
```

Istilah **norma** dari Latin *norma*, alat ukur atau aturan. Norma ini mengukur besar maksimum sebuah fungsi. Untuk dua fungsi kontinu pada interval sama,

```math
\|f+g\|_{\infty}\le\|f\|_{\infty}+\|g\|_{\infty}.
```

Buktinya: untuk setiap $x$,

```math
|f(x)+g(x)|\le |f(x)|+|g(x)|
\le \|f\|_{\infty}+\|g\|_{\infty}.
```

Ambil maksimum ruas kiri. Demikian pula $\|cf\|_\infty=|c|\|f\|_\infty$ dan $\|f\|_\infty=0$ jika dan hanya jika $f(x)=0$ pada seluruh interval.

Jarak maksimum antara dua fungsi adalah $\|f-g\|_\infty$. Ketaksamaan segitiga memberi

```math
\|f-h\|_\infty\le\|f-g\|_\infty+\|g-h\|_\infty.
```

Kita akan memakai ukuran ini ketika membandingkan pendekatan fungsi.

### 3.4 Titik terdekat pada grafik

Misalkan $f$ kontinu pada $[a,b]$ dan $P=(p,q)$ adalah titik sembarang pada bidang.

Kuadrat jarak dari $P$ ke grafik di masukan $x$ ialah

```math
d^2(x)=(x-p)^2+(f(x)-q)^2.
```

Fungsi ini kontinu. Oleh EVT, ia mempunyai minimum di $[a,b]$. Karena akar kuadrat meningkat pada bilangan nonnegatif, minimizer kuadrat jarak juga minimizer jarak.

Jika grafik didefinisikan pada seluruh $\mathbb R$, hasil ini masih berlaku. Alasannya, $d^2(x)\ge(x-p)^2$, yang tumbuh tanpa batas ketika $|x|\to\infty$. Pilih interval tertutup cukup besar sehingga titik di luar interval lebih jauh daripada satu titik acuan dalam interval. EVT di dalam interval menyelesaikan pencarian global.

Namun untuk grafik $f(x)=0$ di $(0,1)$, tidak ada titik grafik paling dekat dengan $P=(0,0)$. Jaraknya mendekati nol tetapi nol tidak pernah dicapai.

Bila $d(P)$ menyatakan jarak minimum dari $P$ ke grafik yang demikian, maka

```math
|d(P)-d(Q)|\le |P-Q|.
```

Pilih titik grafik $R_Q$ yang paling dekat dengan $Q$. Karena $d(P)$ minimum,

```math
d(P)\le|P-R_Q|\le|P-Q|+|Q-R_Q|
=|P-Q|+d(Q).
```

Tukar $P,Q$ dan gabungkan. Jadi jarak ke grafik bersifat kontinu. Untuk $P$ yang bergerak di segmen tertutup, jarak minimum terhadap grafik juga mencapai nilai terbaik berdasarkan EVT.

## 4. Keberadaan solusi aljabar dan ekstrem global

### 4.1 Akar pangkat positif

Untuk $A>0$ dan $n\in\mathbb N$ dengan $n\ge1$, fungsi $f(x)=x^n$ kontinu pada $[0,B]$.

Pilih $B=1+A$, sehingga $B>1$ dan $B>A$. Maka

```math
f(0)=0<A<B^n=f(B).
```

IVT memberikan $r>0$ dengan $r^n=A$.

Keunikannya pada $(0,\infty)$ berasal dari identitas

```math
v^n-u^n
=(v-u)(v^{n-1}+v^{n-2}u+\cdots+u^{n-1})>0
```

untuk $0<u<v$. Jadi $x^n$ naik ketat pada bilangan positif.

Jika $n$ ganjil, setiap bilangan negatif $-A$ memiliki akar $-r$; fungsi pangkat ganjil juga naik ketat pada seluruh $\mathbb R$. Untuk pangkat genap, tidak ada akar real bagi bilangan negatif, dan jika $A>0$ ada dua akar real $\pm r$.

Di sistem bilangan rasional, pembuktian keberadaan ini gagal sebab supremum belum tentu rasional. Contoh $r^2=2$ menunjukkan bahwa aljabar rasional saja tidak cukup.

### 4.2 Polinomial berderajat ganjil

Misalkan

```math
p(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0,\qquad a_n\ne0.
```

Untuk $|x|\ge1$, tulis

```math
p(x)=a_nx^n+
\sum_{k=0}^{n-1}a_kx^k.
```

Definisikan $C=\sum_{k=0}^{n-1}|a_k|$. Maka

```math
\left|\sum_{k=0}^{n-1}a_kx^k\right|
\le C|x|^{n-1}.
```

Jika $|x|>2C/|a_n|$ dan $|x|\ge1$, nilai mutlak bagian yang lebih rendah kurang dari setengah nilai mutlak suku utama.

Jadi tanda $p(x)$ untuk $|x|$ cukup besar sama dengan tanda $a_nx^n$.

Jika $n$ ganjil, tanda suku utama di dua ujung berlawanan. Polinomial kontinu, maka IVT menjamin paling sedikit satu akar real.

Misalnya $p(x)=x^5-8x^2+9$. Tidak perlu mencari rumus akar. Pilih $R>34$, karena $C=17$. Pada $-R$ nilai negatif, pada $R$ positif. Akar ada di $(-R,R)$.

Pembuktian ini tidak mengatakan batas tersebut paling sempit. Ia hanya memberi pilihan yang aman.

### 4.3 Polinomial berderajat genap

Untuk $n\ge2$ genap dan koefisien utama $a_n>0$, estimasi sebelumnya menjamin

```math
p(x)\ge\frac{a_n}{2}|x|^n
```

bagi $|x|$ cukup besar. Dengan kata lain, $p(x)\to+\infty$ ketika $|x|\to\infty$.

Pilih $R>0$ yang cukup besar sehingga $p(x)>p(0)$ jika $|x|\ge R$. Karena $p$ kontinu pada $[-R,R]$, EVT memberi $y\in[-R,R]$ dengan $p(y)\le p(x)$ bagi seluruh $x$ dalam interval.

Juga $p(y)\le p(0)$, maka setiap $x$ di luar interval memenuhi $p(x)>p(0)\ge p(y)$. Jadi $y$ merupakan minimizer global.

Tuliskan $m=p(y)$. Untuk persamaan

```math
p(x)=c,
```

berlaku:

- Jika $c<m$, tidak ada solusi.
- Jika $c=m$, sedikitnya ada satu solusi.
- Jika $c>m$, ada sedikitnya dua solusi berbeda: pilih titik jauh di kiri dan di kanan $y$ dengan nilai lebih besar dari $c$, kemudian terapkan IVT pada kedua sisi.

Jika $a_n<0$, gunakan $-p$ untuk mendapatkan maksimum global; jangkauan nilai berbentuk $(-\infty,M]$.

Tidak semua polinomial genap memiliki akar. Contoh $x^4+2$ minimum globalnya $2$, sehingga persamaan $x^4+2=0$ tidak mempunyai solusi real.

### 4.4 Banyak akar dan multiplisitas

**Multiplisitas** adalah banyaknya faktor $(x-r)$ dalam pemfaktoran polinomial di akar $r$. Misalnya $(x-2)^3(x+1)^2$ memiliki dua akar berbeda, tetapi jumlah multiplisitas realnya lima.

Misalkan polinomial real berderajat $n$ memiliki akar real dengan jumlah multiplisitas $k$. Setelah semua faktor real diambil, masih tersisa polinomial $q$ berderajat $n-k$ tanpa akar real.

Jika $n-k$ ganjil, teorema sebelumnya menjamin $q$ memiliki akar real, kontradiksi. Karena itu $n-k$ genap.

Kita tidak menyimpulkan bahwa jumlah akar **berbeda** selalu memiliki paritas yang sama dengan derajat. Polinomial $(x-1)^2$ berderajat dua tetapi mempunyai satu akar berbeda.

Untuk membuat polinomial berderajat $n$ dengan persis $k$ akar real sederhana berbeda ketika $n-k$ genap, gunakan

```math
p(x)=\prod_{j=1}^{k}(x-j)\,(x^2+1)^{(n-k)/2}.
```

Untuk $k=0$, hasil kali kosong ditetapkan satu.

### 4.5 Lebih umum daripada polinomial

Misalkan $\phi$ kontinu pada $\mathbb R$ dan $\phi(x)/x^n\to0$ ketika $x\to\pm\infty$. Maka $x^n+\phi(x)$ memiliki tanda dan pertumbuhan akhir seperti $x^n$. Untuk $n$ ganjil ada akar; untuk $n$ genap positif ada minimum global dengan cara memilih interval cukup besar.

Contoh lain: jika fungsi kontinu pada interval terbuka $(a,b)$ dan menuju $+\infty$ pada kedua endpoint (bisa juga endpoint tak berhingga), pilih titik acuan $c$. Di luar subinterval tertutup yang memuat $c$, nilai fungsi bisa dipastikan lebih besar dari $f(c)$. Terapkan EVT pada subinterval itu. Fungsi mempunyai minimum global meskipun domain asli tidak tertutup.

Jika $f>0$ pada $\mathbb R$ dan $f(x)\to0$ ketika $x\to\pm\infty$, ia mempunyai maksimum global: di luar interval besar, $f(x)<f(0)/2$, sehingga maksimum dalam interval juga maksimum seluruh domain.

Jika $p$ polinomial tak konstan, $|p(x)|\to\infty$ ketika $|x|\to\infty$. Maka $|p|$ mempunyai minimum global. Polinomial konstan jelas juga demikian.

Prinsip bersama di sini adalah menjebak wilayah pencarian pada interval yang cukup besar berdasarkan bukti perilaku di luar wilayah tersebut.

## 5. Metode bagi dua dan jaminan galat

### 5.1 Dari keberadaan ke algoritme

Bisection atau **metode bagi dua** adalah penerapan bukti interval tersarang. Istilah ini berasal dari Latin *bis* (dua kali) dan *secare* (memotong).

Misalkan $f$ kontinu pada $[a,b]$ dan $f(a)f(b)<0$. Setiap langkah:

1. Hitung titik tengah.
2. Jika nilainya nol, kembalikan titik itu.
3. Jika tidak, pilih separuh interval yang endpoint-nya berbeda tanda.
4. Lanjutkan sampai lebar interval memenuhi target.

Jika interval setelah $n$ pembagian adalah $[a_n,b_n]$, lebarnya

```math
b_n-a_n=\frac{b-a}{2^n}.
```

Ada akar $r$ di interval itu. Estimasi titik tengah $m_n=(a_n+b_n)/2$ memenuhi

```math
|m_n-r|\le\frac{b-a}{2^{n+1}}.
```

Ini adalah jaminan galat terhadap suatu akar dalam interval, tanpa memerlukan turunan. Untuk target galat posisi $\tau>0$, cukup pilih $n$ sehingga

```math
\frac{b-a}{2^{n+1}}\le\tau.
```

Karena pangkat dua tidak terbatas, $n$ seperti itu pasti dapat ditemukan. Jika panjang interval awal sudah memenuhi kriteria, tidak perlu melakukan pembagian terlebih dahulu.

### 5.2 Contoh dengan aritmetika

Cari akar $f(x)=x^3-3$ pada $[1,2]$. Nilai endpoint $-2$ dan $5$.

| Langkah | Titik tengah | Nilai fungsi | Interval tersisa |
|---:|---:|---:|---|
| 1 | 1,5 | 0,375 | [1; 1,5] |
| 2 | 1,25 | −1,046875 | [1,25; 1,5] |
| 3 | 1,375 | −0,400390625 | [1,375; 1,5] |
| 4 | 1,4375 | −0,029541015625 | [1,4375; 1,5] |

Setelah empat pembagian panjangnya $1/16$. Estimasi titik tengah $1{,}46875$ mempunyai galat paling besar $1/32$ terhadap akar yang terkurung.

Untuk galat posisi paling besar $0{,}001$, perlu $2^{n+1}\ge1000$. Karena $2^{10}=1024$, sembilan pembagian cukup.

Perhatikan perbedaan antara residual $|f(m_n)|$ dan galat posisi $|m_n-r|$. Residual kecil sendiri belum menjamin posisi dekat akar. Misalnya $f(x)=10^{-9}(x-1000)$ menghasilkan residual $10^{-6}$ di $x=0$, padahal jarak ke akar adalah $1000$.

### 5.3 Keunikan dan kondisi yang mesti dipertahankan

Jika $f$ juga naik ketat atau turun ketat pada interval, ada paling banyak satu akar. Digabungkan dengan IVT, akar menjadi unik.

Jika tidak ada monotoni ketat, bisection mungkin mengurung salah satu dari beberapa akar. Ia tidak selalu menemukan akar paling kiri.

Tanda endpoint sama bukan bukti bahwa tidak ada akar. Fungsi $f(x)=(x-2)^2$ pada $[1,3]$ memiliki tanda endpoint sama-sama positif, tetapi memiliki akar $2$.

Tanda berlawanan juga tidak cukup jika fungsi terputus. Fungsi tangga yang berubah dari $-1$ ke $1$ tanpa mengambil nol dapat dikecilkan dengan prosedur tanda menuju titik lompatan, bukan akar.

Jika menghitung dengan bilangan floating-point, pembulatan dan evaluasi fungsi yang tidak akurat dapat merusak jaminan tanda. Pernyataan teori berlaku pada evaluasi matematis yang benar; implementasi numerik perlu memastikan invariant tanda dan memastikan titik tengah berbeda dari endpoint sebelum melanjutkan.

## 6. Titik tetap, tanda, dan akibat struktural IVT

### 6.1 Memotong grafik lain dan titik tetap

Jika $f$ dan $g$ kontinu pada $[a,b]$ dan

```math
f(a)<g(a),\qquad f(b)>g(b),
```

maka $f-g$ kontinu dengan dua tanda berlawanan. IVT memberikan $x$ dengan $f(x)=g(x)$.

Jika $F:[a,b]\to[a,b]$ kontinu, definisikan $H(x)=F(x)-x$. Karena keluaran selalu dalam interval,

```math
H(a)=F(a)-a\ge0,\qquad
H(b)=F(b)-b\le0.
```

Jika ada kesamaan nol, endpoint adalah titik tetap. Jika keduanya ketat, IVT menjamin suatu titik tetap $r$ dengan $F(r)=r$.

Istilah **titik tetap** (*fixed point*) berarti masukan yang tidak berubah oleh fungsi. Teorema keberadaan ini tidak menjamin bahwa iterasi $x_{n+1}=F(x_n)$ akan menuju titik tetap. Misalnya $F(x)=1-x$ pada $[0,1]$ memiliki titik tetap $1/2$, tetapi iterasi dari $0$ berayun antara $0$ dan $1$.

Pada interval yang sama, setiap grafik $F$ juga memotong diagonal turun $G(x)=a+b-x$, sebab $F(a)\le G(a)=b$ dan $F(b)\ge G(b)=a$. Hasil lebih umum berlaku bila grafik kedua kontinu dengan nilai endpoint $a,b$ dalam urutan salah satu arah.

### 6.2 Fungsi rasional-valued yang kontinu harus konstan

Misalkan $f$ kontinu pada sebuah interval dan $f(x)\in\mathbb Q$ di seluruh interval. Andaikan fungsi tidak konstan. Maka ada dua titik dengan keluaran berbeda. Di antara dua bilangan rasional berbeda, terdapat bilangan irasional. IVT memaksa fungsi mengambil bilangan irasional itu, kontradiksi.

Jadi $f$ konstan.

Sifat interval penting. Fungsi kontinu yang mengambil satu nilai rasional pada $(-\infty,0)$ dan nilai rasional berbeda pada $(0,\infty)$ dapat kontinu relatif terhadap domain terpecah tersebut.

### 6.3 Tanda pada bagian yang bebas akar

Jika $f$ kontinu pada suatu interval dan tidak mempunyai nol di sana, maka tandanya konstan pada interval. Jika ia positif di satu titik dan negatif di titik lain, IVT memaksa adanya nol di antara keduanya.

Sebagai contoh, untuk $x,y$ real,

```math
x^3+x^2y+xy^2+y^3=(x+y)(x^2+y^2).
```

Jika $(x,y)\ne(0,0)$, faktor kedua positif. Jadi tanda seluruh ekspresi sama dengan tanda $x+y$. Kita tidak memerlukan plot permukaan.

Jika fungsi kontinu memiliki tepat satu akar $r$, maka masing-masing bagian $(-\infty,r)$ dan $(r,\infty)$ memiliki tanda konstan. Tanda kedua bagian boleh sama atau berbeda. Contoh $x^2$ dan $x$ di nol.

### 6.4 Pilihan cabang akar dan kesamaan kuadrat

Jika $f$ kontinu pada $[-2,2]$ dan

```math
x^2+f(x)^2=4,
```

maka $f(x)^2=4-x^2>0$ pada $(-2,2)$. Tanda $f$ konstan di bagian dalam. Dengan demikian, fungsi adalah $+\sqrt{4-x^2}$ di seluruh interval atau $-\sqrt{4-x^2}$ di seluruh interval. Nilai kedua endpoint sama dengan nol.

Berbeda halnya dengan $f(x)^2=x^2$ pada $\mathbb R$. Di masing-masing sisi nol, fungsi $f$ dapat memilih $|x|$ atau $-|x|$. Kedua pilihan di kiri dan kanan bebas, sebab keduanya mengarah ke nol dan $f(0)=0$.

Jadi terdapat tepat empat fungsi kontinu:

```math
f(x)=x,\quad f(x)=-x,\quad f(x)=|x|,\quad f(x)=-|x|.
```

Bila $f,g$ kontinu pada suatu interval dan $f^2=g^2$, dengan $f$ tidak pernah nol, maka $g/f$ kontinu dan mengambil nilai hanya dari $\{-1,1\}$. IVT memaksa hasil bagi konstan. Jadi $g=f$ di seluruh interval atau $g=-f$ di seluruh interval.

Tanpa syarat tidak pernah nol, tanda bisa beralih di titik nol. Ambil $f(x)=x$ dan $g(x)=|x|$.

### 6.5 Sifat nilai antara tanpa kontinuitas

Fungsi yang mengambil seluruh nilai antara dua keluarannya pada setiap subinterval disebut mempunyai sifat Darboux. Nama itu merujuk pada Gaston Darboux. Fungsi kontinu memiliki sifat tersebut, tetapi kebalikannya salah.

Contoh:

```math
h(x)=
\begin{cases}
\sin(2/x),&x\ne0,\\
0,&x=0.
\end{cases}
```

Fungsi ini tidak kontinu di nol. Namun setiap interval yang mengandung nol dan memiliki panjang positif di salah satu sisi memuat masukan-masukan yang membuat sinus mengambil semua nilai antara $-1$ dan $1$. Pada subinterval yang menghindari nol, fungsi kontinu. Jadi sifat nilai antara tetap berlaku.

**Pernyataan tambahan.** Jika suatu fungsi pada interval memiliki sifat nilai antara dan setiap nilai mempunyai paling banyak berhingga banyak prapeta, maka ia kontinu.

Bukti: andaikan tidak kontinu di $a$. Ada $\varepsilon_0>0$ dan barisan $x_n\to a$ dengan $|f(x_n)-f(a)|\ge\varepsilon_0$. Ambil subbarisan dengan semua penyimpangan searah, misalnya $f(x_n)\ge f(a)+\varepsilon_0$.

Pilih $c=f(a)+\varepsilon_0/2$. Sifat nilai antara pada segmen dengan endpoint $a,x_n$ memberi $y_n$ di bagian dalam segmen dengan $f(y_n)=c$.

Karena $|y_n-a|<|x_n-a|$, berlaku $y_n\to a$. Namun $c\ne f(a)$, sehingga semua $y_n\ne a$. Barisan itu harus memiliki tak berhingga banyak anggota berbeda (himpunan berhingga yang tidak memuat $a$ tidak bisa mempunyai anggota yang semakin mendekati $a$).

Berarti $c$ memiliki tak berhingga banyak prapeta, kontradiksi. Jadi fungsi kontinu. Fungsi injektif adalah kasus khusus.

### 6.6 Banyak prapeta dan membangun contoh

**Prapeta** (*preimage*) suatu nilai $c$ adalah himpunan semua $x$ yang memenuhi $f(x)=c$. Ini menghitung masukan berbeda, bukan multiplisitas akar polinomial.

Dapatkah suatu fungsi kontinu $\mathbb R\to\mathbb R$ mengambil **setiap** nilai real tepat tiga kali? Bisa. Untuk bilangan bulat $j$, buat fungsi linear secara potongan pada $[j,j+1]$ yang melalui titik berikut:

```math
(j,j),\qquad
(j+\tfrac13,j+1),\qquad
(j+\tfrac23,j),\qquad
(j+1,j+1).
```

Sambungan antarinterval cocok. Untuk keluaran noninteger dalam $(j,j+1)$, terdapat tepat satu prapeta di setiap dari tiga ruas tersebut, sehingga tepat tiga.

Keluaran integer $j$ muncul dua kali di interval sebelumnya dan dua kali pada interval sekarang, dengan satu titik sambungan dihitung dua kali. Jumlah masukan berbeda tetap $2+2-1=3$.

Untuk setiap bilangan ganjil $n=2m+1$, gunakan $n$ ruas pada setiap interval $[j,j+1]$ yang bergantian naik dan turun antara $j$ dan $j+1$, mulai di $j$ dan berakhir di $j+1$. Argumen yang sama memberi tepat $n$ prapeta bagi setiap keluaran.

Untuk bilangan genap $n=2m$, hal tersebut tidak mungkin.

Andaikan fungsi kontinu mengambil setiap nilai tepat $n$ kali. Pilih suatu nilai $c$ dan urutkan prapetanya $x_1<\cdots<x_n$. Di antara dua prapeta bertetangga, $f-c$ tidak bernilai nol, sehingga tandanya tetap.

Terdapat $n-1=2m-1$ interval antara prapeta. Sedikitnya $m$ interval mempunyai tanda yang sama. Misalkan tandanya positif.

Dalam setiap dari $m$ interval tersebut, pilih satu titik dengan nilai lebih besar dari $c$. Untuk $\eta>0$ cukup kecil, semua titik pilihan mempunyai nilai lebih besar dari $c+\eta$. Karena endpoint interval bernilai $c$, IVT memberi dua prapeta bagi $c+\eta$ dalam tiap interval. Totalnya sedikitnya $2m=n$.

Karena fungsi surjektif ke $\mathbb R$, ia harus mengambil nilai arbitrer besar. Nilai pada $[x_1,x_n]$ terbatas oleh EVT, jadi suatu nilai yang lebih besar dari $c+\eta$ dan batas dalam interval mesti diambil di salah satu ekor. Pada endpoint ekor nilai $c$. IVT menghasilkan satu prapeta tambahan bagi $c+\eta$ di luar interval tadi.

Jumlahnya setidaknya $n+1$, kontradiksi. Bila tanda mayoritas negatif, gunakan nilai arbitrer kecil dan $c-\eta$.

Untuk kasus tepat dua prapeta setiap kali suatu nilai diambil, bahkan tanpa surjektivitas tidak mungkin. Jika $f(a)=f(b)=c$ dengan $a<b$, bagian dalam $(a,b)$ bertanda tetap relatif terhadap $c$. Misalkan nilainya lebih besar dari $c$. Nilai $c+\eta$ yang cukup dekat sudah mempunyai dua prapeta dalam interval. Karena itu semua titik di kedua ekor harus bernilai lebih kecil dari $c$; jika ada nilai lebih besar, akan muncul prapeta tambahan untuk suatu $\eta$ kecil.

Maka maksimum global $M>c$ dicapai dalam $[a,b]$. Jika ia memiliki tepat dua prapeta, di antara keduanya terdapat titik dengan nilai lebih kecil. Pada kedua ekor juga terdapat titik lebih kecil dari $M$. IVT untuk nilai sedikit di bawah $M$ kini memberi sekurangnya empat prapeta: dua di antara kedua maksimum dan masing-masing satu di kiri serta kanan. Kontradiksi. Kasus bagian dalam di bawah $c$ simetris.

### 6.7 Kesamaan nilai pada jarak tertentu

Misalkan $f$ kontinu pada $[0,1]$ dan $f(0)=f(1)$. Untuk $n\in\mathbb N$, ada $x\in[0,1-1/n]$ dengan

```math
f(x+1/n)=f(x).
```

Bukti: definisikan $H(x)=f(x+1/n)-f(x)$. Jika tidak pernah nol, tandanya tetap. Tetapi

```math
\sum_{k=0}^{n-1}H(k/n)=f(1)-f(0)=0.
```

Semua suku bertanda sama ketat tidak dapat menjumlah nol. Kontradiksi.

Untuk jarak sembarang $h\in(0,1)$ yang bukan $1/n$, jaminan ini gagal. Ambil

```math
F(x)=\sin^2(\pi x/h)-x\sin^2(\pi/h).
```

Diperoleh $F(0)=F(1)=0$, tetapi untuk $0\le x\le1-h$,

```math
F(x+h)-F(x)=-h\sin^2(\pi/h)\ne0.
```

Klaim tentang jarak $1/n$ sebenarnya bergantung pada pembagian interval menjadi langkah sama yang tepat mencapai endpoint.

Jika fungsi kontinu periodik pada seluruh $\mathbb R$ dengan periode $T>0$, ia memiliki maksimum dan minimum global karena cukup memeriksa satu periode tertutup $[0,T]$ lalu menggunakan translasi kelipatan $T$ untuk semua masukan.

## 7. Aplikasi kualitatif: pembagian luas dan mekanika

### 7.1 Garis yang membagi luas sama besar

Ambil daerah bidang terbatas dengan luas berhingga positif. Untuk arah horizontal tertentu, garis vertikal $x=t$ membagi daerah menjadi bagian kiri dan kanan. Definisikan $A(t)$ sebagai luas bagian kiri.

Karena daerah terbatas, ada $L<U$ dengan seluruh daerah terletak di antara garis $x=L$ dan $x=U$. Maka

```math
A(L)=0,\qquad A(U)=A_{\mathrm{total}}.
```

Dalam kerangka luas bidang biasa, perubahan $A(t)$ ketika $t$ berubah kecil dibatasi oleh luas strip tipis. Jika tinggi seluruh daerah paling besar $H$,

```math
|A(t)-A(s)|\le H|t-s|.
```

Jadi $A$ kontinu, dan IVT menjamin suatu $t$ dengan $A(t)=A_{\mathrm{total}}/2$.

Hasil bergantung pada sifat ukuran luas yang aditif dan pada batas strip. Teori integral berikutnya memberikan alat formal untuk menghitung luas tersebut.

### 7.2 Dua daerah dan empat bagian

Ada prinsip yang lebih kuat: satu garis dapat membagi luas dua daerah bidang menjadi dua sama besar secara bersamaan. Untuk satu daerah, dua garis tegak lurus dapat membaginya menjadi empat bagian sama luas.

Kita jelaskan argumen dengan hipotesis yang cukup: untuk daerah pertama, setiap arah memiliki garis pembagi dua yang unik. Kondisi ini berlaku, misalnya, pada daerah cembung kompak yang mempunyai interior tak kosong.

Putar arah normal garis dari $\theta=0$ sampai $\pi$. Untuk setiap arah, pilih garis pembagi dua daerah pertama. Letakkan tanda pada salah satu sisi menurut arah normal. Definisikan $H(\theta)$ sebagai selisih luas kedua bagian daerah kedua.

Perubahan arah dan posisi yang kecil hanya mengubah bagian luas dalam daerah tipis sekitar garis. Dalam daerah terbatas, batas luas tersebut menuju nol. Karena garis pembagi pertama unik, posisinya berubah kontinu dengan arah: setiap barisan arah mendekati $\theta$ memiliki barisan posisi pembagi yang terbatas; setiap limit subsekuens posisi membagi daerah pertama pada arah $\theta$, sehingga oleh keunikan limit itu merupakan posisi yang sama. Maka $H$ kontinu.

Setelah putaran $\pi$, garis geometris pembagi sama, tetapi sisi bertanda bertukar, sehingga $H(\pi)=-H(0)$. IVT memberikan arah dengan $H=0$.

Untuk empat bagian sama luas, ambil dua garis pembagi masing-masing dengan normal $\theta$ dan $\theta+\pi/2$. Beri nama luas kuadran berurutan $A_1,A_2,A_3,A_4$. Karena tiap garis membagi dua,

```math
A_1+A_2=A_3+A_4,\qquad
A_2+A_3=A_4+A_1.
```

Kedua persamaan menghasilkan $A_1=A_3$ dan $A_2=A_4$. Saat orientasi diputar $\pi/2$, kedudukan dua pasang kuadran bertukar. Selisih $A_1-A_2$ berubah tanda secara kontinu, maka ada orientasi yang menyamakan keempatnya.

Jika daerah terputus, garis pembagi pada suatu arah mungkin tidak unik. Kita tidak boleh sekadar menganggap pilihan sembarangnya kontinu. Untuk daerah terbatas yang dapat diukur secara luas, argumen dapat diperluas dengan menambahkan massa luas kecil yang seragam pada cakram besar yang memuat daerah tersebut. Pembagi menjadi unik (setiap strip nonkosong di bagian dalam cakram memiliki massa tambahan positif). Terapkan konstruksi di atas, kemudian ambil subsekuens arah dan posisi saat massa tambahan menuju nol. Kekompakan himpunan parameter yang terbatas dan tertutup, bersama kontinuitas luas terhadap garis, mempertahankan persamaan pembagian pada limit.

Dengan demikian hipotesis keunikan dipakai untuk bukti perantara, bukan untuk mengabaikan kasus pembagi tidak unik. Pembuktian penuh sifat kekompakan dan ukuran luas ditopang oleh hasil yang diperdalam kemudian. Generalisasi ke pembagian volume dan dimensi lebih tinggi memerlukan perangkat tambahan.

### 7.3 Penerapan pada sistem mekanika ideal

Misalkan sebuah batang ideal dapat berputar pada engsel lantai kendaraan dari sudut $0$ sampai $\pi$. Setelah jatuh menyentuh lantai, batang tetap menempel dan tidak memantul. Jadwal gerak kendaraan ditentukan.

Andaikan sudut akhir $G(\alpha)$ pada waktu akhir perjalanan merupakan fungsi kontinu dari sudut awal $\alpha$. Juga $G(0)=0$ dan $G(\pi)=\pi$ karena kedua posisi tersebut merupakan keadaan sudah menyentuh lantai.

IVT menjamin suatu sudut awal $\alpha_*$ yang membuat $G(\alpha_*)=\pi/2$. Karena keadaan jatuh tidak dapat pulih, batang dengan sudut akhir tegak tersebut tidak jatuh sampai waktu akhir.

Ini hasil bersyarat. Kita tidak membuktikan di sini bahwa setiap model mekanika nyata memiliki ketergantungan kontinu dan keadaan menyentuh lantai yang menyerap. Efek gesekan, pantulan, gangguan, atau aturan mekanika yang berbeda dapat menggugurkan asumsi.

Untuk perjalanan tanpa batas waktu, dengan asumsi evolusi kontinu terhadap keadaan awal untuk setiap waktu, definisikan $K_n$ sebagai himpunan sudut awal yang belum jatuh hingga waktu $n$. Menggunakan keadaan sudut dalam interval terbuka, himpunan itu belum tentu tertutup. Sebagai gantinya, ambil penutupnya $\overline K_n$ di $[0,\pi]$. Himpunan tersebut tidak kosong dan tersarang; kekompakan memberi suatu sudut awal pada semua penutupnya. Jika suatu keadaan telah jatuh, sudutnya sesudah jatuh tepat endpoint; langkah ini sendiri belum menyingkirkan kemungkinan bahwa keadaan itu merupakan limit yang belum jatuh pada waktu tertentu.

Agar kesimpulan bertahan untuk perjalanan tak berhingga, diperlukan kondisi tambahan bahwa keadaan yang benar-benar jatuh pada waktu berhingga mempunyai lingkungan sudut awal yang juga telah jatuh pada suatu waktu berhingga yang sedikit lebih kemudian. Kondisi stabilitas jatuh tersebut menjamin titik pada semua penutup tidak jatuh. Tanpa membuktikan kondisi tambahan dalam model tertentu, kita tidak mengklaim kesimpulan tak berhingga.

Aplikasi ini memperlihatkan bagaimana asumsi kontinu dapat menghasilkan pernyataan keberadaan yang berguna tanpa menghitung lintasan satu per satu.

## 8. Latihan bertahap

### A. Hipotesis dan bukti

1. Buktikan bahwa persamaan $x^3+x=5$ memiliki solusi di $(1,2)$.
2. Buktikan bahwa $\cos x=x/2$ mempunyai solusi di $(0,2)$.
3. Jika $f$ kontinu pada $[-2,4]$ dengan $f(-2)=7$ dan $f(4)=-3$, buktikan keberadaan titik dengan $f(x)=2$.
4. Berikan fungsi pada $[-1,1]$ yang tidak kontinu hanya pada nol, memiliki tanda endpoint berbeda, tetapi tidak mempunyai akar.
5. Jelaskan mengapa fungsi $1/x$ pada $\mathbb R\setminus\{0\}$ tidak menyangkal IVT.
6. Untuk $p(x)=(x-1)(x-3)(x-5)$ pada $[0,6]$, tentukan supremum himpunan bagian awal negatif $A$ dan supremum himpunan semua titik negatif $B$.
7. Berikan contoh fungsi kontinu dengan $f(a)<0<f(b)$, akar terkecil ada, tetapi tidak ada akar terkecil kedua.
8. Buktikan bahwa setiap himpunan akar nonkosong dari fungsi kontinu pada $[a,b]$ memiliki akar terbesar.
9. Dalam bukti interval tersarang untuk IVT, jelaskan mengapa titik bersama interval tidak bisa mempunyai nilai positif atau negatif.
10. Buat contoh fungsi tak terbatas yang kontinu pada interval terbuka dan contoh fungsi tak terbatas pada interval tertutup tetapi tidak kontinu.

### B. Keterbatasan dan ekstrem

11. Jelaskan mengapa setelah membuktikan $\sup A=b$ dalam teorema keterbatasan, kita masih perlu memeriksa lingkungan kiri di $b$.
12. Jika $f$ kontinu pada $[0,2]$, $M=\sup\{f(x):0\le x\le2\}$, dan $f(x)<M$ untuk semua $x$, jelaskan kontradiksi memakai fungsi resiprokal.
13. Tentukan infimum, supremum, minimum dan maksimum (jika ada) dari $x^2$ pada $(-2,3)$.
14. Tentukan keempat besaran tersebut untuk fungsi $f(x)=2x+1$ pada $[1,3)$ dan $f(3)=0$.
15. Tentukan minimum dan maksimum dari $\max(x,1-x)$ pada $[0,1]$.
16. Pada $[0,1]$, pertimbangkan fungsi $f(x)=x$ bila $x$ rasional dan nol bila irasional. Tentukan infimum, supremum, dan ketercapaian.
17. Fungsi $g(x)=-1/q$ untuk rasional $p/q$ dalam bentuk sederhana dan $g(x)=2$ untuk irasional pada $[0,1]$. Tentukan ekstremnya.
18. Tentukan $\|f\|_\infty$ untuk $f(x)=x-3$ pada $[1,4]$. Tentukan $\|g\|_\infty$ untuk $g(x)=4-x$ dan $\|f+g\|_\infty$.
19. Buktikan bahwa $\|f+g\|_\infty$ tidak selalu sama dengan $\|f\|_\infty+\|g\|_\infty$.
20. Carilah titik grafik $y=2x$ pada $x\in[0,3]$ yang paling dekat ke $P=(3,0)$ tanpa turunan (gunakan kuadrat sempurna).
21. Buktikan bahwa fungsi kontinu $f:\mathbb R\to\mathbb R$ selalu memiliki titik grafik terdekat terhadap suatu titik bidang tertentu.
22. Berikan contoh untuk domain terbuka ketika jarak terdekat tidak dicapai.

### C. Polinomial dan bisection

23. Buktikan keberadaan akar pangkat ketujuh positif dari bilangan $19$, kemudian buktikan keunikannya.
24. Gunakan koefisien untuk menemukan $R$ aman sehingga $p(x)=-2x^5+3x^3-7$ berbeda tanda di $-R$ dan $R$.
25. Buktikan bahwa $p(x)=x^6-10x+1$ mempunyai minimum global, tanpa menghitung lokasi minimumnya.
26. Untuk $p(x)=(x^2-3)^2+4$, tentukan semua nilai $c$ sehingga $p(x)=c$ mempunyai solusi real.
27. Buat polinomial derajat enam dengan tepat dua akar real berbeda yang sederhana dan tanpa akar real lain.
28. Buktikan bahwa polinomial real berderajat lima tidak mungkin memiliki jumlah multiplisitas akar real empat.
29. Buktikan bahwa $f(x)=x^4+5\sin x$ memiliki minimum global.
30. Buktikan bahwa $f(x)=x+1/x$ pada $(0,\infty)$ mempunyai minimum global melalui perilaku endpoint.
31. Buktikan bahwa $f(x)=1/(1+x^2)$ mempunyai maksimum global menggunakan teorema ekor.
32. Lakukan tiga pembagian bisection untuk $f(x)=x^2-7$ pada $[2,3]$. Tentukan interval akhir dan batas galat titik tengah.
33. Dari interval awal panjang $5$, berapa banyak pembagian yang cukup untuk menjamin galat titik tengah paling besar $0{,}01$?
34. Berikan fungsi kontinu dengan akar pada interval, tetapi pemeriksaan tanda endpoint tidak dapat menjaminnya.
35. Berikan fungsi terputus yang dapat menyebabkan bisection mengecil menuju titik yang bukan akar.

### D. Akibat struktural dan penerapan

36. Buktikan setiap fungsi kontinu $F:[-2,4]\to[-2,4]$ memiliki titik tetap.
37. Jika $F$ seperti soal sebelumnya, buktikan grafiknya memotong $G(x)=2-x$ pada interval tersebut.
38. Buktikan bahwa fungsi kontinu bernilai integer pada interval harus konstan.
39. Tentukan semua fungsi kontinu $f$ pada $[-3,3]$ yang memenuhi $x^2+f(x)^2=9$.
40. Tentukan semua fungsi kontinu $f$ pada $\mathbb R$ yang memenuhi $f(x)^2=(x-2)^2$.
41. Jika $f,g$ kontinu pada interval, $f$ tak pernah nol dan $f^2=g^2$, buktikan bahwa $f/g$ juga konstan; jelaskan mengapa syarat nonnol penting.
42. Buktikan bahwa $f(x)=\cos(3/x)$ bagi $x\ne0$, dan $f(0)=0$, memiliki sifat nilai antara meskipun tidak kontinu di nol.
43. Jelaskan mengapa fungsi dengan sifat nilai antara yang hanya mengambil setiap nilai paling banyak lima kali mesti kontinu.
44. Buat fungsi kontinu $\mathbb R\to\mathbb R$ yang mengambil setiap nilai tepat lima kali. Jelaskan hitungan untuk nilai integer.
45. Buktikan bahwa fungsi kontinu surjektif $\mathbb R\to\mathbb R$ tidak bisa mengambil setiap nilai tepat empat kali.
46. Jika $f$ kontinu pada $[0,2]$ dan $f(0)=f(2)$, buktikan ada dua masukan berjarak $2/7$ dengan nilai sama.
47. Buat fungsi kontinu pada $[0,1]$ dengan endpoint sama, tetapi tanpa dua masukan berjarak $2/3$ yang nilainya sama.
48. Jika $f$ kontinu periodik dengan periode $T>0$, buktikan maksimum normanya pada seluruh garis real adalah maksimum pada $[0,T]$.
49. Suatu daerah bidang terbatas berada dalam strip tinggi $8$ satuan. Tunjukkan bahwa fungsi luas bagian kiri garis vertikal kontinu. Jelaskan jaminan keberadaan garis pembagi dua.
50. Pada aplikasi mekanika ideal, jelaskan asumsi yang membuat keberadaan sudut awal dengan sudut akhir tegak dapat dibuktikan. Mengapa sifat kontinu saja tidak membuktikan ketahanan terhadap gangguan besar?

## 9. Pembahasan latihan

1. $p(x)=x^3+x-5$ kontinu; $p(1)=-3$, $p(2)=5$. IVT memberi akar di $(1,2)$.
2. $p(x)=\cos x-x/2$ kontinu; $p(0)=1$, $p(2)=\cos2-1<0$ karena $2$ bukan kelipatan $2\pi$. IVT.
3. $f(x)-2$ kontinu, bernilai $5$ di kiri dan $-5$ di kanan. IVT memberi akar fungsi selisih.
4. Tetapkan $f(x)=-2$ untuk $x<0$ dan $f(x)=3$ untuk $x\ge0$. Tidak pernah nol; putus hanya di nol.
5. $[-1,1]$ tidak seluruhnya berada dalam domain fungsi. Segmen yang menghubungkan dua tanda melewati nol, sehingga hipotesis IVT tidak terpenuhi.
6. Polinomial negatif pada $[0,1)$ dan $(3,5)$. Himpunan $A=[0,1)$, sehingga $\sup A=1$. Himpunan $B=[0,1)\cup(3,5)$, sehingga $\sup B=5$.
7. Pada $[0,3]$, gunakan $f(x)=x-1$ bagi $x<1$, $f(x)=0$ bagi $1\le x\le2$, dan $f(x)=x-2$ bagi $x>2$. Kontinu, akar terkecil $1$, tetapi setiap akar lebih besar dari $1$ dapat didahului akar lain yang lebih besar dari $1$.
8. Himpunan akar $Z$ tak kosong dan terbatas. Ambil $s=\sup Z$. Pilih $z_n\in Z$ dengan $s-1/n<z_n\le s$. Maka $z_n\to s$ dan $s\in[a,b]$. Kontinuitas memberi $f(s)=\lim f(z_n)=0$. Jadi $s$ akar terbesar.
9. Jika nilai titik bersama positif, oleh kontinuitas ada lingkungan dengan semua nilai positif. Interval cukup akhir seluruhnya berada di sana, tetapi endpoint kiri negatif. Kontradiksi. Kasus negatif serupa memakai endpoint kanan.
10. $1/x$ pada $(0,1)$ kontinu dan tak terbatas. Pada $[0,1]$, tetapkan $f(0)=0$ dan $f(x)=1/x$ bagi $x>0$, tak terbatas dan terputus di endpoint.
11. Supremum tidak harus anggota himpunan. Contoh $[0,1)$ dengan supremum $1$. Pembatas lokal di $b$ dan batas dari anggota $A$ yang cukup dekat memungkinkan dua bagian disambung sehingga $b\in A$.
12. $g(x)=1/(M-f(x))$ kontinu pada seluruh interval karena penyebut positif. Karena $M$ supremum, untuk setiap $\varepsilon>0$ ada $x$ dengan $0<M-f(x)<\varepsilon$. Maka $g(x)>1/\varepsilon$, bertentangan dengan keterbatasan.
13. Infimum nol, minimum nol tercapai di $x=0$. Supremum $9$ tidak tercapai karena $3$ bukan bagian domain dan $|x|<3$. Tidak ada maksimum.
14. Untuk $x<3$ nilai berada di $[3,7)$; tambahan nilai nol di $3$. Infimum dan minimum nol. Supremum $7$, tidak tercapai.
15. $\max(x,1-x)=1-x$ bagi $x\le1/2$, dan $x$ bagi $x\ge1/2$. Minimum $1/2$ di $1/2$. Maksimum $1$ pada endpoint.
16. Karena $0\le f(x)\le1$, nilai nol di $0$ dan semua irasional, nilai satu di $1$. Min/inf nol; max/sup satu, keduanya tercapai.
17. Nilai rasional paling rendah $-1$ (misalnya $0$ atau $1$). Nilai irasional $2$ adalah yang paling tinggi. Inf/min $-1$, sup/max $2$.
18. Pada $[1,4]$, $|x-3|$ maksimum $2$ di $1$. $4-x$ maksimum $3$ di $1$. Jumlah $f+g=1$, sehingga normanya $1$.
19. Ambil $f=1,g=-1$ pada interval apa pun. Jumlah bernorma nol, masing-masing norma satu.
20. Kuadrat jarak

```math
(x-3)^2+4x^2
=5x^2-6x+9
=5(x-3/5)^2+36/5.
```

Minimum di $x=3/5$, yang berada di interval. Titik grafik $(3/5,6/5)$.

21. Kuadrat jarak $D(x)=(x-p)^2+(f(x)-q)^2$ kontinu, dan $D(x)\ge(x-p)^2\to\infty$ pada kedua ekor. Pilih interval tertutup yang memuat titik acuan sehingga $D$ di luar lebih besar dari nilai acuan. EVT menjamin minimum di interval; perbandingan menjadikannya global.
22. Grafik $y=0$ untuk $0<x<2$ dan $P=(0,0)$. Infimum jarak nol tetapi tidak tercapai.
23. Pada $[0,20]$, $0^7<19<20^7$, maka IVT memberi akar positif. Untuk dua bilangan positif $u<v$, identitas beda pangkat menunjukkan $v^7-u^7>0$. Keunikan.
24. $C=3+7=10$, $|a_5|=2$. Syarat $R>\max(1,2C/|a_5|)=10$ cukup; pilih $R=11$. Suku utama positif di $-11$, negatif di $11$, dan dominan.
25. $x^6-10x+1\to+\infty$ di kedua ekor. Pilih $R$ cukup besar sehingga $p(x)>p(0)=1$ di luar $[-R,R]$. Terapkan EVT di dalam interval, sehingga minimum juga global.
26. Minimum $4$ tercapai saat $x=\pm\sqrt3$. Untuk setiap $c>4$, ambil $x$ dengan $x^2=3+\sqrt{c-4}>0$. Jadi solusi ada tepat untuk $c\ge4$.
27. Contoh $(x-2)(x+3)(x^2+1)^2$ berderajat enam; faktor kuadrat selalu positif, dan kedua akar real sederhana.
28. Setelah empat faktor linear real dihitung dengan multiplisitas, tersisa polinomial berderajat satu tanpa akar real. Ini mustahil karena derajat ganjil menjamin akar real.
29. $x^4+5\sin x\ge x^4-5\to\infty$ pada kedua ekor. Gunakan interval tertutup yang memuat nol sehingga nilai di luar melebihi $f(0)$; EVT.
30. Kontinu pada $(0,\infty)$. Ketika $x\to0^+$, $1/x\to\infty$; ketika $x\to\infty$, $x\to\infty$. Pilih $0<a<1<b$ sehingga di luar $[a,b]$ nilai lebih besar daripada $f(1)=2$. EVT memberi minimum global.
31. Fungsi positif, kontinu, dan limitnya nol pada kedua ekor. Pilih interval tertutup dengan nilai luar kurang dari $f(0)/2=1/2$. Maksimum dalam interval juga maksimum global (tentu dapat langsung dikenali bahwa nilainya satu).
32. $f(2)<0<f(3)$; titik tengah $2{,}5$ memberi $-0{,}75$, simpan $[2{,}5,3]$. Titik tengah $2{,}75$ memberi $0{,}5625$, simpan $[2{,}5,2{,}75]$. Titik tengah $2{,}625$ memberi $-0{,}109375$, simpan $[2{,}625,2{,}75]$. Estimasi akhir $2{,}6875$, galat paling besar $0{,}0625$.
33. Perlu $5/2^{n+1}\le0{,}01$, atau $2^{n+1}\ge500$. $2^9=512$, maka $n=8$ cukup.
34. $(x-1)^2$ pada $[0,2]$. Endpoint sama-sama positif, tetapi akar $1$.
35. Fungsi tangga $f(x)=-1$ untuk $x<1/3$ dan $f(x)=1$ untuk $x\ge1/3$ pada $[0,1]$. Prosedur tanda mengecil menuju $1/3$ meskipun nilai fungsi di sana satu dan tidak ada akar.
36. $H(x)=F(x)-x$ kontinu dengan $H(-2)\ge0$ dan $H(4)\le0$. Jika endpoint bukan nol, IVT.
37. $F(-2)-G(-2)=F(-2)-4\le0$ dan $F(4)-G(4)=F(4)+2\ge0$. Selisih kontinu, sehingga ada nol.
38. Jika dua keluaran berbeda, misalnya $m<n$, ada bilangan noninteger $m+1/2$ di antaranya. IVT memaksa fungsi mengambilnya, kontradiksi.
39. Pada $(-3,3)$, $f(x)^2=9-x^2>0$, maka tanda konstan. Solusinya $\sqrt{9-x^2}$ atau $-\sqrt{9-x^2}$ pada seluruh interval, dengan endpoint nol.
40. Empat fungsi: $x-2$, $2-x$, $|x-2|$, $-|x-2|$. Pada setiap sisi titik $2$, tanda tetap, dan pilihan kedua sisi bebas; di $2$ nilai nol menjamin sambungan.
41. Karena $g^2=f^2$ dan $f\ne0$, maka $g\ne0$. Hasil bagi $f/g$ kontinu dan hanya bernilai $\pm1$. IVT memaksa konstan. Jika $f(x)=x$ dan $g(x)=|x|$, tanda dapat berubah melalui nol.
42. Pada interval yang tidak memuat nol, fungsi kontinu. Setiap interval nontrivial yang memuat nol memuat satu sisi kecil dekat nol. Pada sisi ini, fase $3/x$ membentang tanpa batas positif atau negatif, sehingga kosinus mengambil seluruh $[-1,1]$. Dua barisan dengan fase $2n\pi$ dan $(2n+1)\pi$ membuktikan limit di nol gagal. Sifat nilai antara tetap berlaku.
43. Terapkan bukti prapeta berhingga: jika terputus di $a$, pilih barisan penyimpangan seragam searah. Nilai antara $c\ne f(a)$ mempunyai prapeta dalam setiap segmen yang mengecil menuju $a$, memberi tak berhingga banyak masukan berbeda. Kontradiksi dengan batas lima.
44. Pada tiap $[j,j+1]$, interpolasi linear melalui enam titik berjarak $1/5$ pada sumbu masukan dengan nilai bergantian $j,j+1,j,j+1,j,j+1$. Noninteger dalam $(j,j+1)$ muncul tepat lima kali. Integer $j$ muncul tiga kali dalam interval sebelumnya dan tiga kali dalam interval berikutnya, dikurangi endpoint bersama: lima.
45. Pilih nilai $c$, dan urutkan empat prapetanya. Ada tiga interval antara prapeta, sedikitnya dua mempunyai tanda sama relatif terhadap $c$. Pilih nilai dekat $c$ pada sisi tersebut; ia memiliki setidaknya empat prapeta dalam dua interval. Surjektivitas serta keterbatasan pada interval tengah memberikan satu prapeta tambahan dari ekor, melalui IVT. Kontradiksi.
46. Definisikan $H(x)=f(x+2/7)-f(x)$ pada $[0,12/7]$. Jika tidak nol, tandanya konstan. Namun jumlah $H(2k/7)$ untuk $k=0,\ldots,6$ sama dengan $f(2)-f(0)=0$, mustahil jika semua suku bertanda ketat sama.
47. Ambil $F(x)=\sin^2(3\pi x/2)-x$. Karena $\sin^2(3\pi/2)=1$, endpoint keduanya nol. Selisih $F(x+2/3)-F(x)=-2/3$ untuk $x\in[0,1/3]$, tidak pernah nol.
48. Karena $T>0$, setiap $x$ dapat dipindahkan oleh kelipatan integer $T$ ke $[0,T)$. Periodisitas mempertahankan $|f(x)|$. EVT memberi maksimum pada $[0,T]$, sehingga maksimum tersebut sama dengan maksimum global.
49. Jika garis digeser dari $s$ ke $t$, perbedaan luas tidak melebihi luas strip tinggi $8$ dan lebar $|t-s|$. Jadi $|A(t)-A(s)|\le8|t-s|$, sehingga kontinu. Posisi garis jauh di kiri memberi nol, jauh di kanan memberi luas total, maka IVT memberi posisi dengan setengah total.
50. Memerlukan perjalanan yang ditetapkan, sudut akhir sebagai fungsi kontinu sudut awal, kedua endpoint tetap, dan kondisi menyentuh lantai tidak dapat pulih. IVT menjamin keluaran $\pi/2$, sehingga keadaan awal itu belum jatuh. Tidak menjamin lingkungan besar dari sudut awal akan berhasil, apalagi bila dinamika atau gangguan berubah.

## 10. Evaluasi mandiri Bab 3.1 B

Setiap soal bernilai empat poin, dengan penilaian pada hipotesis, metode, ketelitian pembuktian dan kesimpulan.

1. Nyatakan dan buktikan IVT menggunakan konstruksi bagian awal interval yang bertanda negatif serta supremum. Jelaskan mengapa supremum benar-benar berada di bagian dalam.
2. Buktikan keterbatasan fungsi kontinu pada interval tertutup menggunakan himpunan endpoint yang segmen awalnya terbatas; jelaskan langkah terakhir setelah supremum mencapai endpoint kanan.
3. Buktikan EVT melalui kontradiksi menggunakan resiprokal dari selisih supremum dan fungsi.
4. Berikan fungsi kontinu pada interval terbuka dengan supremum berhingga tidak tercapai, fungsi kontinu pada interval tak terbatas yang memiliki minimum global, dan fungsi diskontinu pada interval tertutup yang tidak terbatas.
5. Buktikan bahwa setiap polinomial real berderajat ganjil memiliki akar dan setiap polinomial berderajat genap positif dengan koefisien utama positif mempunyai minimum global. Gunakan estimasi eksplisit suku utama.
6. Untuk $f(x)=x^3-10$ pada $[2,3]$, lakukan dua pembagian bisection dan tentukan estimasi titik tengah akhir serta batas galat. Berapa pembagian total cukup bagi galat $\le0{,}005$?
7. Buktikan keberadaan titik tetap fungsi kontinu $F:[0,5]\to[0,5]$. Berikan contoh yang menunjukkan iterasi sederhana dapat gagal mencapai titik tetap.
8. Misalkan $f$ kontinu pada $[-1,1]$ dan $f(x)^2=1-x^2$. Tentukan semua kemungkinan. Jelaskan bagaimana kondisi akar di bagian dalam memaksa pilihan tanda.
9. Buat fungsi kontinu surjektif yang mengambil setiap nilai tepat tujuh kali. Buktikan hitungannya pada keluaran integer dan noninteger.
10. Misalkan $f$ kontinu pada $[a,b]$ dengan $a<b$, $f(a)=f(b)$ dan $n$ bilangan bulat positif. Buktikan bahwa ada dua masukan yang berjarak $(b-a)/n$ dengan keluaran sama. Jelaskan apa yang terjadi untuk $n=1$.

## 11. Kunci evaluasi

1. Kurangi nilai target $c$ dari fungsi agar tanda endpoint berlawanan. Jika perlu, ubah tanda fungsi. Definisikan $A=\{t\in[a,b]: f(x)<0\ \forall x\in[a,t]\}$. Kontinuitas endpoint menjamin $A$ memuat titik di kanan $a$ dan tidak memuat titik yang cukup dekat dengan $b$. Jadi $r=\sup A$ ada dan $a<r<b$. Semua $x<r$ di interval negatif karena ada anggota $A$ yang lebih besar dari $x$. Jika $f(r)>0$, kontinuitas membuat sebagian titik sebelum $r$ positif, kontradiksi. Jika $f(r)<0$, lingkungan negatif memperpanjang bagian awal melewati $r$, kontradiksi. Maka $f(r)=0$; sebelum pergeseran nilai target, keluaran sama dengan $c$.

2. Ambil $A=\{t\in[a,b]: f\text{ terbatas pada }[a,t]\}$, tidak kosong dan terbatas di atas. Misalkan $s=\sup A<b$. Batas lokal di $s$ dapat digabung dengan batas pada $[a,t]$ untuk $t\in A$ yang cukup dekat dengan $s$, sehingga fungsi terbatas hingga titik sedikit di kanan $s$. Ini bertentangan dengan supremum. Jadi $s=b$. Kontinuitas dari kiri di $b$ memberi batas pada lingkungan kiri yang mengandung suatu anggota $A$ dekat $b$. Gabungkan dua batas, sehingga $f$ terbatas hingga $b$.

3. Teorema keterbatasan dan kelengkapan menjamin $M=\sup\{f(x):x\in[a,b]\}$ berhingga. Jika tidak tercapai, $1/(M-f(x))$ kontinu karena penyebut positif. Tetapi untuk setiap $\varepsilon>0$ ada $x$ dengan $0<M-f(x)<\varepsilon$, sehingga resiprokalnya lebih besar dari $1/\varepsilon$. Ini bertentangan dengan keterbatasan. Jadi maksimum tercapai. Minimum dengan menerapkan hasil pada $-f$.

4. $f(x)=x$ pada $(0,1)$ mempunyai supremum $1$ tidak tercapai. $g(x)=x^2$ pada $\mathbb R$ memiliki minimum nol. $h(0)=0$ dan $h(x)=1/x$ bagi $x>0$ pada $[0,1]$ adalah contoh diskontinu yang tidak terbatas.

5. Untuk $p(x)=a_nx^n+\sum_{k<n}a_kx^k$, $C=\sum_{k<n}|a_k|$, bagi $|x|\ge1$, sisa nilai mutlak paling besar $C|x|^{n-1}$. Jika $|x|>2C/|a_n|$, sisa kurang dari setengah suku utama (jika $C=0$, sisa nol dan klaim langsung benar). Untuk $n$ ganjil, pilih endpoint jauh kiri dan kanan yang tandanya berbeda; IVT. Untuk $n$ genap dan $a_n>0$, $p(x)\ge (a_n/2)|x|^n$ di ekor, sehingga pilih interval tertutup di luar mana semua nilai melebihi $p(0)$. EVT pada interval itu memberi minimum global.

6. $f(2)=-2$, $f(3)=17$. Titik tengah $2{,}5$ memberi $5{,}625>0$, simpan $[2,2{,}5]$. Titik tengah $2{,}25$ memberi $1{,}390625>0$, simpan $[2,2{,}25]$. Estimasi akhir $2{,}125$ dengan galat paling besar $0{,}125$. Agar galat $\le0{,}005$, perlu $2^{n+1}\ge200$; $2^8=256$, sehingga tujuh pembagian total cukup.

7. $H(x)=F(x)-x$ kontinu, $H(0)\ge0$, $H(5)\le0$. Jika endpoint bukan nol, IVT memberi akar. Contoh $F(x)=5-x$: titik tetap $2{,}5$, iterasi dari nol berayun antara nol dan lima.

8. $f(x)\ne0$ pada bagian dalam $(-1,1)$ sebab $1-x^2>0$. IVT memastikan tanda tetap pada bagian dalam. Maka $f(x)=+\sqrt{1-x^2}$ untuk seluruh interval atau $f(x)=-\sqrt{1-x^2}$ untuk seluruh interval. Endpoint kedua pilihan nol.

9. Untuk setiap integer $j$, buat tujuh ruas linear pada $[j,j+1]$ dengan delapan titik yang jarak horizontalnya $1/7$, dengan nilai bergantian $j$ dan $j+1$. Mulai dari $j$, berakhir $j+1$, sehingga sambungan cocok. Noninteger antara $j$ dan $j+1$ memiliki satu prapeta di tiap ruas (tujuh). Integer $j$ memiliki empat prapeta dari masing-masing interval berdekatan, satu endpoint bersama; total $4+4-1=7$.

10. Ambil $h=(b-a)/n$, dan $H(x)=f(x+h)-f(x)$ pada $[a,b-h]$. Jika tidak ada nol, tanda $H$ konstan. Tetapi

```math
\sum_{k=0}^{n-1} H(a+kh)=f(b)-f(a)=0,
```

mustahil jika semua suku bertanda ketat sama. Jadi ada $x$ dengan $f(x+h)=f(x)$. Untuk $n=1$, domain $H$ hanya satu titik $a$, dan $H(a)=f(b)-f(a)=0$ langsung benar.

**Gerbang penguasaan:** paling sedikit 32 dari 40 poin. Jika bukti 1–3 belum lengkap, ulangi alasan penggunaan supremum, batas lokal, dan kontradiksi. Jika soal 5–6 gagal, ulangi estimasi suku utama dan invariant bisection. Jika soal 7–10 gagal, ulangi penerapan IVT pada fungsi selisih dan pemisahan antara keberadaan, keunikan, serta jumlah prapeta.

## 12. Atribusi dan batas pembahasan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008, Bab 7 hlm. cetak 122–132 (PDF 141–151) dan Bab 8 hlm. cetak 133–140 (PDF 152–159) telah dibaca langsung. Sumber utama bukti IVT, keterbatasan dan EVT menggunakan supremum, akibat akar/polinomial, sifat nilai antara dan prapeta, tanda, fungsi periodik, norma maksimum, jarak ke grafik, dan keluarga soal global. Kelengkapan, Archimedes, densitas dan sifat interval tersarang dari bab sebelumnya digunakan sebagai fondasi; pembuktian sistematik kelengkapan lanjut dan kontinuitas seragam akan dibahas terpisah.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996, Bab VI §§4–6 hlm. cetak 310–321 (PDF 335–346), dibaca dari scan dengan OCR. Bukti Bolzano melalui interval tersarang, Weierstrass dan aplikasi pembagian bidang serta model mekanika memberi landasan. Syarat keunikan garis pembagi, limit massa tambahan untuk daerah yang tidak terhubung, dan syarat tambahan pada model perjalanan tak berhingga diterangkan agar asumsi tidak tersembunyi.
- Semua contoh numerik, latihan, argumen sintesis dan evaluasi ditulis secara orisinal. Bukti tidak mengklaim mencakup topologi berdimensi lebih tinggi ataupun pembuktian fisik lengkap dinamika.
