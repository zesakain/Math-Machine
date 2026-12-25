# Bab 14.1 B — Tak terhitung, transendensi dan batas penalaran asimtotik

Kalkulus membantu kita bukan hanya menghitung fungsi, tetapi juga membuktikan pernyataan tentang banyaknya bilangan dan titik khusus suatu fungsi. Dalam bagian ini kita menggunakan pengurutan, limit, Teorema Nilai Rata-Rata, dan integral untuk mempelajari beberapa hasil yang menghubungkan analisis dan teori bilangan.

Bagian terakhir sengaja memisahkan **pembuktian** dari **heuristik**. Suatu argumen asimtotik dapat memberi tebakan yang tepat, tetapi tidak otomatis menjadi bukti.

**Prasyarat:** himpunan dan fungsi, bilangan bulat dan faktorisasi prima, polinom, desimal, supremum/infimum, limit, kontinuitas, konveksitas, turunan satu sisi, integral dan deret.

**Rujukan:** R4, Michael Spivak, *Calculus*, Bab 21 hlm. 442–451, khususnya latihan 1–8 hlm. 448–451. R7, Richard Courant dan Herbert Robbins, VIII Supplement §4 hlm. 482–486 (audit visual tim terhadap sumber lengkap), mengenai heuristik distribusi bilangan prima. Contoh, pembuktian tambahan dan latihan disusun sendiri. Pembuktian transendensi $e$ pada bagian sebelumnya berbeda dari pembuktian eksistensi umum bilangan transendental di sini. Teorema bilangan prima dinyatakan tanpa berpura-pura memberikan pembuktian lengkapnya.

## CII14.05 — Keterhitungan, bilangan aljabar dan diagonal Cantor

### Memahami arti "terhitung"

*Countable* berarti dapat dihitung atau didaftar. Dalam matematika, dua himpunan memiliki kardinalitas sama jika ada bijeksi di antaranya, yakni pasangan satu-satu yang mencakup seluruh kedua himpunan.

Himpunan $A$ disebut **terhitung** dalam arti luas jika berhingga atau dapat didaftar dengan bilangan asli. Dalam kasus tak berhingga terhitung, ada bijeksi dari $\mathbb N=\{1,2,\ldots\}$ ke $A$.

Beberapa buku menggunakan "countable" hanya untuk himpunan tak berhingga terhitung. Di sini konvensinya mencakup himpunan berhingga. Jika daftar memiliki pengulangan, kita dapat menghapus kemunculan setelah kemunculan pertama; selama himpunan yang didaftar tak berhingga, proses menghasilkan daftar tanpa pengulangan.

Himpunan bilangan genap positif $\{2,4,6,\ldots\}$ sama kardinalitasnya dengan $\mathbb N$, sebab $n\mapsto2n$ bijektif. Ini contoh bahwa pada himpunan tak berhingga, subset sejati dapat mempunyai kardinalitas sama dengan himpunan awal.

### Daftar dua dimensi dan gabungan

Bilangan bulat dapat didaftar $0,1,-1,2,-2,\ldots$. Pasangan bilangan asli dapat didaftar melalui diagonal $i+j$:

- diagonal 2: $(1,1)$;
- diagonal 3: $(1,2),(2,1)$;
- diagonal 4: $(1,3),(2,2),(3,1)$;
- dan seterusnya.

Setiap diagonal berhingga dan setiap pasangan muncul di diagonal tertentu. Maka $\mathbb N^2$ terhitung.

Karena bilangan bulat dapat dipasangkan dengan indeks alami, $\mathbb Z^2$ juga terhitung. Dengan induksi, semua tupel berhingga dari himpunan terhitung adalah terhitung: anggap tupel panjang $k$ telah dapat didaftar, lalu pasangkan indeks tupel itu dengan satu indeks tambahan.

Teorema lain: gabungan terhitung dari himpunan terhitung juga terhitung. Jika $A_1,A_2,\ldots$ masing-masing memiliki daftar (himpunan kosong dapat dilewati, himpunan berhingga dapat diulang atau dihentikan), tuliskan elemen ke-$j$ dari $A_i$ pada posisi $(i,j)$. Baca tabel melalui diagonal dan hapus pengulangan. Setiap elemen gabungan muncul di suatu posisi berhingga.

Bilangan rasional dapat didaftar dengan pasangan $(p,q)\in\mathbb Z\times\mathbb N$ melalui $p/q$. Pengulangan seperti $1/2=2/4$ tidak menjadi masalah. Karena $\mathbb Q$ tak berhingga, ini menunjukkan $\mathbb Q$ terhitung.

Himpunan rasional rapat di real: setiap interval terbuka memuat bilangan rasional. Namun kerapatan bukan ukuran kardinalitas. Himpunan yang rapat dapat tetap terhitung.

### Bilangan aljabar

Bilangan real $\alpha$ disebut aljabar jika terdapat polinom tidak nol dengan koefisien bilangan bulat sehingga $P(\alpha)=0$. Kita dapat memakai koefisien rasional secara ekuivalen: kalikan dengan kelipatan bersama penyebut untuk membuat koefisien bulat.

Bilangan rasional semuanya aljabar, sebab $p/q$ adalah akar $qx-p$. Bilangan irasional $\sqrt2$ juga aljabar karena memenuhi $x^2-2=0$. Tidak semua irasional transendental.

Jika $\alpha$ aljabar dan $\beta^2=\alpha$, maka $P(\beta^2)=0$; polinom $P(x^2)$ tidak nol. Jadi akar kuadrat real dari bilangan aljabar nonnegatif adalah aljabar.

Jika $r$ rasional, maka $\alpha+r$ adalah akar $P(x-r)$. Bersihkan penyebut koefisien. Jika $r\ne0$, $r\alpha$ akar $P(x/r)$. Jika $r=0$, hasil nol aljabar. Ini menyelesaikan kasus operasi khusus dalam R4 latihan 1.

Contoh gabungan akar: $u=\sqrt5+\sqrt2$. Kuadratnya $u^2=7+2\sqrt{10}$, sehingga $(u^2-7)^2=40$. Maka

```math
u^4-14u^2+9=0.
```

Jadi $u$ aljabar. Polinom tersebut juga mempunyai akar lain; untuk menunjukkan suatu bilangan aljabar kita hanya membutuhkan satu polinom tak nol yang mengandungnya sebagai akar, bukan polinom yang mengisolasinya secara unik.

### Bilangan aljabar terhitung

Untuk derajat tetap $d\ge1$, polinom bulat

```math
P(x)=a_dx^d+a_{d-1}x^{d-1}+\cdots+a_0,\quad a_d\ne0
```

ditentukan oleh satu tupel $(a_0,\ldots,a_d)\in\mathbb Z^{d+1}$. Semua tupel itu terhitung. Setiap polinom tidak nol derajat $d$ mempunyai paling banyak $d$ akar real berbeda, dari teorema faktor.

Jadi gabungan akar-akar semua polinom derajat $d$ terhitung (gabungan terhitung dari himpunan berhingga). Gabungkan atas seluruh $d=1,2,\ldots$. Himpunan bilangan aljabar real terhitung.

### Diagonal Cantor dan ambiguitas desimal

Georg Cantor menunjukkan bahwa semua bilangan real di $(0,1)$ tidak dapat didaftar sebagai satu barisan. Kita gunakan representasi desimal kanonis: pilih ekspansi yang tidak berakhir dengan deretan angka 9 tak berhingga. Sebagai contoh, $0.5000\ldots$ dipakai, bukan $0.4999\ldots$.

Mengapa peringatan ini penting? Karena dua string desimal berbeda dapat mewakili bilangan sama jika terjadi tepat kasus 0 berulang versus 9 berulang. Secara singkat, jika dua ekspansi pertama berbeda pada posisi $k$, selisih kontribusi digit awal minimal $10^{-k}$, sedangkan seluruh ekor setelahnya maksimal

```math
\sum_{j=k+1}^\infty9\cdot10^{-j}=10^{-k}.
```

Kesamaan hanya mungkin bila selisih digit awal tepat satu dan ekor berlawanan adalah seluruh nol versus seluruh sembilan. Dengan konvensi kanonis ini, ekspansi desimal unik.

Andaikan seluruh real di $(0,1)$ dapat didaftar:

```math
r_1=0.d_{11}d_{12}d_{13}\ldots,\qquad
r_2=0.d_{21}d_{22}d_{23}\ldots,\qquad\ldots
```

Buat bilangan baru $b=0.b_1b_2b_3\ldots$ dengan

```math
b_n=
\begin{cases}
2,&d_{nn}\ne2,\\
7,&d_{nn}=2.
\end{cases}
```

Semua digit baru 2 atau 7, sehingga desimalnya kanonis, nilainya di dalam $(0,1)$, dan pada digit ke-$n$ ia berbeda dari $r_n$. Dengan keunikan desimal kanonis, $b\ne r_n$ untuk setiap $n$. Daftar yang diasumsikan lengkap ternyata kehilangan satu anggota. Kontradiksi.

Maka $(0,1)$, dan akibatnya $\mathbb R$, tidak terhitung.

### Kesimpulan transendensi umum

Bilangan real yang bukan aljabar disebut transendental, dari Latin *transcendere*, melampaui. Jika himpunan transendental terhitung, gabungannya dengan himpunan aljabar juga terhitung; gabungan itu adalah seluruh real, kontradiksi.

Maka himpunan transendental tidak terhitung. Pernyataan ini lebih kuat daripada menunjukkan sekadar ada satu bilangan transendental.

Ini belum memberi contoh desimal tertentu yang pasti transendental. Di bagian berikut, kita konstruksikan salah satunya melalui aproksimasi rasional yang terlalu baik untuk bilangan aljabar.

## CII14.06 — Ketaksamaan Liouville dan bilangan transendental eksplisit

Joseph Liouville menemukan cara membuktikan bahwa bilangan tertentu bukan aljabar dengan membandingkan seberapa dekat bilangan itu terhadap rasional.

### Memilih polinom berderajat minimal

Andaikan $\alpha$ aljabar irasional. Di antara semua polinom bulat tidak nol yang memiliki akar $\alpha$, pilih satu dengan derajat terkecil $d$. Karena akar polinom linear bulat pasti rasional, $d\ge2$.

Polinom $P$ minimal tersebut tidak bisa memiliki akar rasional $p/q$ dengan $q\gt 0$.

Bukti: jika $P(p/q)=0$, teorema faktor dalam $\mathbb Q[x]$ memberi $P(x)=(x-p/q)Q(x)$ dengan $Q$ polinom rasional derajat $d-1$. Karena $\alpha\ne p/q$, maka $Q(\alpha)=0$. Kalikan $Q$ dengan penyebut bersama koefisiennya; muncul polinom bulat tak nol derajat lebih kecil yang mengandung $\alpha$ sebagai akar. Ini bertentangan dengan pemilihan minimal.

Dengan demikian, $P(p/q)\ne0$ untuk setiap rasional.

### Batas penyebut dan Teorema Nilai Rata-Rata

Tulis

```math
P(x)=\sum_{j=0}^d a_jx^j,\qquad a_j\in\mathbb Z.
```

Untuk $p/q$ rasional, $q\gt 0$,

```math
q^dP(p/q)=\sum_{j=0}^d a_jp^j q^{d-j}.
```

Ruas kanan adalah bilangan bulat **tak nol**, sehingga nilai absolutnya paling sedikit satu. Jadi

```math
|P(p/q)|\ge\frac1{q^d}.
```

Pada interval tertutup $[\alpha-1,\alpha+1]$, turunan polinom kontinu dan terbatas. Pilih

```math
M=\max\left(1,\sup_{|x-\alpha|\le1}|P'(x)|\right).
```

Jika $|\alpha-p/q|\lt 1$, Teorema Nilai Rata-Rata memberi

```math
|P(p/q)-P(\alpha)|\le M|\alpha-p/q|.
```

Karena $P(\alpha)=0$, gabungkan kedua ketaksamaan:

```math
|\alpha-p/q|\ge\frac{1}{M q^d}.
```

Jika $|\alpha-p/q|\ge1$, ketaksamaan yang sama pun benar karena $M,q\ge1$. Maka untuk konstanta $C=1/M\gt 0$ yang hanya bergantung pada $\alpha$ dan pilihan polinom minimal,

```math
\boxed{|\alpha-p/q|\ge\frac C{q^d}
\quad\text{bagi semua }p\in\mathbb Z,\ q\in\mathbb N.}
```

Ini versi ketaksamaan Liouville. Tanda tak ketat cukup bagi semua argumentasi. Jika ingin bentuk ketat seperti pada beberapa sumber, kecilkan konstanta menjadi $C/2$.

Sifat "minimal" dipakai untuk memastikan pembilang bulat tadi tidak nol. Tanpanya, suatu polinom berakar $\alpha$ juga dapat memiliki akar rasional dan batas tersebut gagal pada akar rasional itu.

### Bilangan desimal dengan jeda faktorial

Definisikan

```math
\lambda=\sum_{k=1}^\infty10^{-k!}.
```

Digit 1 muncul pada posisi $1!,2!,3!,4!,\ldots$ sesudah koma, yang berbeda satu sama lain karena kita mulai $k=1$. Digit lain nol. Deret positif ini konvergen, dibatasi oleh $\sum_{j=1}^\infty10^{-j}$.

Ambil pemotongan

```math
\lambda_N=\sum_{k=1}^N10^{-k!}
=\frac{p_N}{q_N},\qquad q_N=10^{N!}.
```

Pembilang bulat, karena setiap $k!\le N!$. Tidak perlu menyederhanakan pecahan agar batas Liouville berlaku; bukti tadi berlaku untuk penyebut positif apa pun, termasuk jika pecahan belum tereduksi.

Ekor positif dan jarak eksponen meningkat. Karena $\{k!:k\gt N\}$ adalah subset bilangan bulat $\ge(N+1)!$,

```math
0\lt \lambda-\lambda_N
\le\sum_{j=(N+1)!}^\infty10^{-j}
=\frac{10}{9}10^{-(N+1)!}
\lt 2q_N^{-(N+1)}.
```

Jarak menuju pemotongan mengecil jauh lebih cepat daripada satu pangkat tetap dari penyebut.

### Buktikan irasional terlebih dahulu

Jika $\lambda=p/q$ rasional dengan $q\gt 0$, maka $\lambda\ne p_N/q_N$ karena ekor positif. Selisih kedua pecahan adalah bilangan bulat tidak nol dibagi $qq_N$, sehingga

```math
|\lambda-\lambda_N|\ge\frac1{qq_N}.
```

Di sisi lain batas ekor memberi $|\lambda-\lambda_N|\lt 2/q_N^{N+1}$. Gabungkan:

```math
q_N^N\lt 2q.
```

Ini mustahil bagi $N$ cukup besar karena $q_N=10^{N!}$ tumbuh tanpa batas. Maka $\lambda$ irasional.

### Buktikan transendensi

Andaikan $\lambda$ aljabar. Karena irasional, terdapat $d$ dan $C\gt 0$ dari ketaksamaan Liouville. Untuk semua $N$,

```math
\frac C{q_N^d}\le|\lambda-\lambda_N|
\lt \frac2{q_N^{N+1}}.
```

Maka $C\lt 2/q_N^{N+1-d}$. Jika $N\ge d$, pangkat di penyebut positif. Ruas kanan menuju nol ketika $N\to\infty$, bertentangan dengan $C\gt 0$. Jadi $\lambda$ transendental.

Konstruksi ini dapat diulang menggunakan basis bilangan bulat $b\ge2$ dan eksponen yang tumbuh lebih cepat dari perkalian dengan konstanta tetap. Namun setiap konstruksi memerlukan pemeriksaan ekor dan irasionalitas.

### Batas cakupan

Ketaksamaan Liouville membuktikan transendensi bilangan dengan aproksimasi rasional luar biasa kuat. Ia tidak membuktikan transendensi setiap bilangan irasional, tidak otomatis membuktikan transendensi $\pi$ atau $e$, dan bukan metode universal. Pembuktian transendensi $\pi$ atau hasil lain memerlukan teori tambahan.

## CII14.07 — Keterhitungan titik diskontinu, konveks dan ekstrem lokal

### Fungsi monoton dan lompatan

Misalkan $f$ tak menurun pada interval tertutup $[a,b]$. Bagi titik interior $x$, definisikan

```math
f(x^-)=\sup_{a\le t\lt x}f(t),\qquad
f(x^+)=\inf_{x\lt t\le b}f(t).
```

Dari monotonicitas, kedua besaran berhingga dan merupakan limit kiri serta kanan yang sesungguhnya. Ketaksamaan

```math
f(x^-)\le f(x)\le f(x^+)
```

menyatakan bahwa jika kedua limit sisi sama, nilai fungsi juga sama dan fungsi kontinu di $x$.

Definisikan ukuran lompatan $J(x)=f(x^+)-f(x^-)\ge0$. Fungsi tidak kontinu pada titik interior tepat bila $J(x)\gt 0$.

Untuk $\varepsilon\gt 0$, pertimbangkan titik dengan $J(x)\gt \varepsilon$. Jika ada $m$ titik berbeda $x_1\lt \cdots\lt x_m$, monotonicitas memberi $f(x_i^+)\le f(x_{i+1}^-)$ bagi setiap pasangan berturutan. Jumlah lompatan tidak melampaui perubahan seluruh fungsi:

```math
\sum_{i=1}^m J(x_i)\le f(b)-f(a).
```

Namun ruas kiri $\gt m\varepsilon$, sehingga $m\lt (f(b)-f(a))/\varepsilon$. Jadi hanya berhingga banyak titik yang melompat lebih dari toleransi tersebut.

Setiap lompatan positif melebihi $1/n$ untuk suatu bilangan asli $n$. Himpunan titik diskontinu interior adalah gabungan terhitung dari himpunan berhingga

```math
\bigcup_{n=1}^\infty\{x:J(x)\gt 1/n\}.
```

Maka terhitung. Dua titik ujung dapat dimasukkan terpisah tanpa mengubah keterhitungan. Pada interval terbuka atau tak berbatas, selimuti dengan gabungan terhitung selang tertutup terbatas di interior dan terapkan hasil yang sama. Untuk fungsi tak meningkat, terapkan pada $-f$.

Hasil ini tidak menyatakan bahwa fungsi monoton harus terdiferensialkan kecuali pada himpunan terhitung. Teorema umum diferensiabilitas hampir di mana-mana bagi fungsi monoton memakai konsep ukuran, yang berbeda dari keterhitungan. Himpunan tak terhitung dapat memiliki ukuran nol. Jangan mencampur kedua gagasan.

### Fungsi konveks: kapan turunan sisi sama?

Fungsi konveks pada interval $I$ memenuhi

```math
f((1-t)x+ty)\le(1-t)f(x)+tf(y),
\qquad x,y\in I,\quad 0\le t\le1.
```

Kata konveks berkaitan dengan bentuk yang melengkung ke luar. Dalam analisis fungsi, definisi di atas adalah ketaksamaan tali busur yang tepat.

Bagi $u\lt v\lt w$, dari konveksitas diperoleh ketaksamaan kemiringan sekant

```math
\frac{f(v)-f(u)}{v-u}
\le\frac{f(w)-f(u)}{w-u}
\le\frac{f(w)-f(v)}{w-v}.
```

Pada titik interior $x$, kemiringan satu sisi mempunyai limit berhingga karena monoton terhadap posisi ujung dan terjepit oleh kemiringan yang menuju titik-titik tetap di kedua sisi. Tulis

```math
D_- f(x)=\lim_{h\downarrow0}\frac{f(x)-f(x-h)}h,
\qquad
D_+ f(x)=\lim_{h\downarrow0}\frac{f(x+h)-f(x)}h.
```

Ketaksamaan kemiringan memberi $D_-f(x)\le D_+f(x)$. Untuk $x\lt y$,

```math
D_+f(x)\le\frac{f(y)-f(x)}{y-x}\le D_-f(y).
```

Jadi $D_+f$ tak menurun di interior. Fungsi biasa dapat diturunkan pada titik $x$ tepat bila kedua turunan sisi sama.

Jika tidak sama, interval terbuka $(D_-f(x),D_+f(x))$ mempunyai panjang positif. Untuk dua titik berbeda, kedua interval kemiringan saling terpisah dari ketaksamaan di atas. Pilih bilangan rasional di setiap interval tersebut (misalnya rasional pertama dari suatu daftar tetap). Karena interval terpisah, rasional yang dipilih berbeda. Ini memberi injeksi dari himpunan titik nondiferensiabel ke $\mathbb Q$. Maka himpunan tersebut terhitung.

Kita tidak bergantung pada ukuran Lebesgue untuk bukti ini. Justru sifat konveks memberi kontrol urutan kemiringan yang tidak tersedia bagi semua fungsi monoton.

Sebagai contoh, $f(x)=|x|$ konveks tetapi tidak terdiferensialkan di nol. Turunan kiri $-1$, kanan $1$; satu celah kemiringan. Jika $f(x)=|x|+|x-2|$, nondiferensiabilitas terjadi di 0 dan 2; celah kemiringan masing-masing terpisah.

Contoh dengan tak berhingga banyak titik nondiferensiabel: pilih daftar rasional $(r_n)$ dalam $[0,1]$ tanpa pengulangan. Definisikan $f(x)=\sum_{n=1}^\infty2^{-n}|x-r_n|$ pada $[0,1]$. Deret konvergen seragam karena setiap suku paling banyak $2^{-n}$, dan penjumlahan ketaksamaan konveks pada limit memberi fungsi konveks. Pada setiap $r_n$ interior, suku ke-$n$ menghasilkan celah turunan dua kali koefisien $2^{-n}$. Suku-suku lain membentuk fungsi konveks, sehingga celah tidak dapat dibatalkan menjadi nol. Titik rasional banyak, rapat, tetapi tetap terhitung.

### Nilai ekstrem lokal dapat didaftar

Misalkan $f:I\to\mathbb R$ fungsi apa pun pada suatu interval (belum diasumsikan kontinu). Titik $x$ disebut maksimum lokal jika ada lingkungan relatif di $I$ sekitar $x$ dengan $f(y)\le f(x)$ bagi semua $y$ dalam lingkungan itu. Maksimum lokal ketat memakai tanda $\lt$ bagi semua $y\ne x$ di lingkungan tersebut.

Untuk setiap titik maksimum lokal interior, pilih bilangan rasional $p\lt x\lt q$ sehingga interval $(p,q)$ berada di dalam lingkungan yang membuat $x$ maksimum. Karena pasangan rasional terhitung, terdapat hanya terhitung banyak interval rasional demikian. Pada masing-masing interval, **nilai maksimum**, jika tercapai, hanya satu bilangan. Setiap nilai yang diambil fungsi pada titik maksimum lokal interior adalah salah satu nilai tersebut. Maka himpunan nilai maksimum lokal terhitung. Jika ada ujung domain yang termasuk maksimum lokal relatif, tambahkan paling banyak dua nilai.

Pernyataan ini mengenai **nilai** $f(x)$, bukan banyaknya titik maksimum lokal. Fungsi konstan mempunyai tak terhitung banyak titik maksimum lokal, tetapi hanya satu nilai.

Untuk maksimum lokal **ketat**, bahkan himpunan titiknya terhitung. Setiap titik tersebut dapat dikaitkan dengan pasangan rasional yang membuatnya satu-satunya maksimum pada interval yang dipilih. Ambil pasangan pertama dari daftar tetap. Dua titik maksimum ketat berbeda tidak dapat memakai pasangan sama, karena keduanya akan menuntut nilai lebih besar daripada yang lain. Maka terdapat injeksi ke himpunan pasangan rasional yang terhitung.

Bukti identik berlaku bagi minimum lokal dengan mengganti $f$ oleh $-f$.

### Jika setiap titik merupakan ekstrem lokal

Andaikan $f$ kontinu pada interval terhubung dan setiap titik merupakan maksimum lokal. Dari hasil sebelumnya, himpunan seluruh nilai fungsi terhitung.

Tetapi jika $f$ tidak konstan, terdapat $u,v$ dengan $f(u)\ne f(v)$. Teorema Nilai Antara memaksa semua bilangan di antara kedua nilai tersebut berada dalam range $f$. Sebuah interval real yang panjangnya positif tidak terhitung (dari bijeksi afin dengan $(0,1)$), kontradiksi.

Jadi $f$ konstan. Jika setiap titik minimum lokal, terapkan pada $-f$.

Bahkan jika pada setiap titik $f$ merupakan maksimum lokal **atau** minimum lokal (boleh berbeda untuk tiap titik), range adalah gabungan dua himpunan nilai terhitung. Kontinuitas pada interval terhubung kembali memaksa fungsi konstan.

Jika kontinuitas dihilangkan, hasil konstan tidak terjamin. Contoh $f(x)=0$ pada $x\lt 0$, dan $f(x)=1$ pada $x\ge0$, setiap titik maksimum lokal relatif terhadap suatu lingkungan yang cukup kecil (termasuk nol), tetapi fungsi tidak konstan. Range-nya hanya $\{0,1\}$, sejalan dengan teorema keterhitungan nilai maksimum.

## CII14.08 — Faktorial, distribusi prima, dan heuristik yang belum merupakan bukti

### Valuasi prima

Istilah *valuasi* di sini menyatakan pangkat suatu prima dalam faktorisasi bilangan bulat. Untuk prima $p$ dan bilangan bulat positif $m$, tulis $v_p(m)$ sebagai bilangan bulat terbesar $k\ge0$ sehingga $p^k\mid m$.

Contoh $v_2(12)=2$ karena $12=2^2\cdot3$, dan $v_5(12)=0$.

Dari keunikan faktorisasi prima, berlaku $v_p(ab)=v_p(a)+v_p(b)$. Maka

```math
v_p(n!)=\sum_{m=1}^n v_p(m).
```

Anggap setiap bilangan $m$ menyumbang satu untuk tiap pangkat $p^j$ yang membaginya. Ada $\lfloor n/p^j\rfloor$ kelipatan $p^j$ di antara 1 dan $n$. Menjumlahkan sumbangan dengan mengubah urutan jumlah berhingga memberi rumus Legendre

```math
\boxed{v_p(n!)=\sum_{j=1}^\infty\left\lfloor\frac{n}{p^j}\right\rfloor.}
```

Meskipun notasi jumlah tak hingga dipakai, semua suku menjadi nol ketika $p^j\gt n$.

Misalnya,

```math
v_3(20!)=\lfloor20/3\rfloor+\lfloor20/9\rfloor=6+2=8.
```

Jumlahkan atas seluruh prima $p\le n$ dan ambil logaritma dari faktorisasi $n!$:

```math
\ln(n!)=\sum_{p\le n}v_p(n!)\ln p
=\sum_{p\le n}\sum_{j\ge1}
\left\lfloor\frac{n}{p^j}\right\rfloor\ln p.
```

Ini identitas eksak, bukan pendekatan.

### Asimtotik log faktorial

Dari monotonicitas logaritma, perbandingan dengan integral memberi

```math
\int_1^n\ln t\,dt
\le\ln(n!)\le\int_1^n\ln t\,dt+\ln n.
```

Batas kiri berasal dari $\ln k$ sebagai batas atas pada setiap potongan $[k-1,k]$ untuk $k\ge2$. Batas kanan berasal dari $\ln k$ sebagai batas bawah pada setiap potongan $[k,k+1]$, lalu tambahkan suku terakhir $\ln n$.

Karena antiturunan $t\ln t-t$,

```math
\ln(n!)=n\ln n-n+O(\ln n),
\qquad
\frac{\ln(n!)}{n\ln n}\to1.
```

Ini lebih lemah daripada rumus Stirling lengkap $n!\sim\sqrt{2\pi n}(n/e)^n$, tetapi cukup untuk memulai pembahasan heuristik prima. Rumus Stirling lengkap memerlukan bukti tambahan yang diberikan tersendiri; dari batas log di atas kita tidak otomatis memperoleh konstanta $\sqrt{2\pi}$ dan faktor $\sqrt n$.

Notasi $A(x)\sim B(x)$ berarti $A(x)/B(x)\to1$, dengan penyebut tidak nol pada ekor. Ia menyatakan ketepatan relatif, bukan persamaan eksak.

### Dari rumus eksak ke dugaan kerapatan prima

Definisikan $\pi(x)$ sebagai banyaknya bilangan prima $\le x$. Simbol ini berbeda dari konstanta lingkaran $\pi$ (konteks menentukan).

Teorema Bilangan Prima (*Prime Number Theorem*, PNT) menyatakan:

```math
\boxed{\pi(x)\sim\frac{x}{\ln x}
\qquad (x\to+\infty).}
```

Teorema ini benar dan telah dibuktikan dalam teori bilangan analitik. Kita tidak akan berpura-pura membuktikannya hanya melalui aritmetika faktorial berikut. R7 VIII Supplement §4 hlm. 482–486 menyajikan **heuristik** yang menjelaskan mengapa bentuk $1/\ln x$ masuk akal sebagai kerapatan rata-rata prima.

Mulai dari rumus Legendre. Jika fungsi lantai diabaikan, kita mendapat

```math
v_p(n!)\approx\sum_{j\ge1}\frac n{p^j}
=\frac n{p-1}.
```

Untuk setiap prima tetap $p$, tentu $v_p(n!)/n\to1/(p-1)$. Buktinya: jika $J$ adalah bilangan terbesar dengan $p^J\le n$, total galat lantai pada $j\le J$ kurang dari $J$, dan ekor geometrik setelah $J$ adalah $n p^{-J-1}/(1-1/p)\lt p/(p-1)$ (batas yang cukup). Jadi

```math
0\le \frac n{p-1}-v_p(n!)\lt J+\frac p{p-1}.
```

Bagi dengan $n$ untuk $p$ tetap; $J=O(\ln n)$, sehingga galat relatif terhadap $n$ menuju nol.

**Namun:** pada identitas $\ln(n!)$, jumlah prima yang digunakan juga bertambah ketika $n$ membesar. Aproksimasi yang benar untuk tiap prima tetap belum memberikan kendali seragam atas jumlah kesalahan seluruh prima. Jika kita menjumlahkan batas di atas setelah mengalikan $\ln p$, batas kasar bisa sebanding dengan $\pi(n)\ln n$ dan belum tentu cukup untuk deduksi yang diperlukan tanpa estimasi tambahan.

R7 menggunakan pendekatan tersebut sebagai langkah motivasi:

```math
\ln n\ \approx\ \frac{\ln(n!)}{n}
\ \approx\ \sum_{p\le n}\frac{\ln p}{p-1}.
```

Langkah selanjutnya mengasumsikan adanya fungsi kepadatan halus $W(t)$ yang menggambarkan banyaknya prima dalam jendela mesoskala (panjang jendela cukup besar untuk menangkap banyak bilangan, tetapi kecil dibanding skala keseluruhan). Secara heuristik,

```math
\sum_{p\le x}\frac{\ln p}{p-1}
\ \approx\ \int_2^x W(t)\frac{\ln t}{t-1}\,dt.
```

Fungsi $W$ ini bukan $\pi'(x)$ dalam arti kalkulus biasa; $\pi(x)$ adalah fungsi tangga yang konstan di antara prima dan melompat di prima.

Dengan mengambil persamaan *seolah-olah* eksak,

```math
\ln x = \int_2^x W(t)\frac{\ln t}{t-1}\,dt,
```

lalu mendiferensialkan, kita **menduga**

```math
\frac1x=W(x)\frac{\ln x}{x-1},
\qquad
W(x)\approx\frac{x-1}{x\ln x}\sim\frac1{\ln x}.
```

Dugaan ini selaras dengan teorema bilangan prima. Tetapi langkah mengganti pendekatan asimtotik dengan kesamaan dan mendiferensialkan belum sah secara matematis.

### Mengapa diferensiasi asimtotik tidak sah?

Contoh dua fungsi positif terdiferensialkan pada $x\gt 2$:

```math
G(x)=\ln x,\qquad F(x)=\ln x+\frac{\sin x}{2x}.
```

Keduanya memenuhi $F(x)/G(x)\to1$ karena selisih kecil. Namun

```math
\frac{F'(x)}{G'(x)}
=1+\frac12\cos x-\frac{\sin x}{2x}.
```

Rasio turunan tidak menuju satu; pada $x=2k\pi$ bernilai $3/2$, pada $x=(2k+1)\pi$ bernilai $1/2$. Bahkan keduanya meningkat untuk $x\gt 2$: $F'(x)/G'(x)\ge1/2-1/(2x)\gt 0$.

Jadi implikasi $F\sim G\Longrightarrow F'\sim G'$ salah, bahkan untuk fungsi halus positif yang meningkat. Ini adalah celah logis utama saat mencoba mengubah heuristik prima di atas menjadi bukti.

### Integrasi asimtotik: kapan sah?

Ada prinsip yang berbeda untuk integral. Misalkan $f,g$ positif dan integrabel pada setiap selang terbatas di ekor, $f(x)/g(x)\to1$, dan $\int_A^x g(t)dt\to+\infty$.

Untuk setiap $0\lt \varepsilon\lt 1$ pilih ambang $T$ sehingga $(1-\varepsilon)g\le f\le(1+\varepsilon)g$ bagi $t\ge T$. Integralkan dari $T$ ke $x$. Bagilah dengan $\int_A^x g$, tambahkan kembali bagian awal masing-masing yang berhingga. Kontribusi bagian awal setelah pembagian menuju nol, sehingga

```math
\liminf_{x\to\infty}\frac{\int_A^x f}{\int_A^x g}\ge1-\varepsilon,
\qquad
\limsup_{x\to\infty}\frac{\int_A^x f}{\int_A^x g}\le1+\varepsilon.
```

Karena $\varepsilon$ sembarang, rasio menuju satu.

Kondisi integral pembanding divergen ke positif tak hingga diperlukan untuk menghilangkan kontribusi awal; jika total integral berhingga, mengubah fungsi pada bagian awal saja dapat mengubah rasio limit.

Sekarang

```math
\left(\frac{x}{\ln x}\right)'
=\frac{\ln x-1}{(\ln x)^2}\sim\frac1{\ln x},
\qquad x\to\infty,
```

dan $x/\ln x\to+\infty$. Prinsip perbandingan integral di atas memberi

```math
\int_A^x\frac{dt}{\ln t}\sim\frac{x}{\ln x}
\qquad(A\gt 1\ \text{tetap}).
```

Jika kita sudah mempunyai pembuktian sah bahwa jumlah prima mengikuti integral kepadatan $W(t)$ dan $W(t)\sim1/\ln t$, maka prinsip integrasi ini akan membawa kita ke bentuk PNT. Tetapi dua premis itu tidak diperoleh secara sah dari langkah heuristik yang sebelumnya. R7 sendiri menyajikan penalaran ini sebagai petunjuk/saran, bukan bukti PNT lengkap.

### Audit logika

Tiga tingkat pengetahuan harus dibedakan:

1. **Eksak:** rumus Legendre dan faktorisasi log faktorial.
2. **Terbukti asimtotik:** $\ln(n!)\sim n\ln n$ dan perbandingan integral positif yang baru saja dibuktikan.
3. **Heuristik:** mengubah jumlah prima menjadi integral dengan asumsi kepadatan halus, mengabaikan galat total, serta mendiferensialkan pendekatan.

Teorema Bilangan Prima benar, tetapi kita tidak mengklaim telah membuktikannya melalui ketiga langkah terakhir. Kemampuan membedakan dugaan yang menggugah intuisi dari pembuktian yang menutup semua celah merupakan bagian inti belajar matematika.

## Latihan bertahap

Jika diminta membuktikan keterhitungan, berikan cara mendata atau injeksi ke himpunan terhitung. Jika diminta menunjukkan suatu bilangan aljabar, temukan polinom tak nol dengan koefisien bulat yang mengandung bilangan tersebut sebagai akar.

### A. Keterhitungan dan diagonal (1–13)

1. Berikan bijeksi $\mathbb N\to$ himpunan bilangan kelipatan lima positif.
2. Berikan daftar bilangan bulat yang mencakup setiap anggota.
3. Tulis tiga diagonal pertama daftar pasangan bilangan asli.
4. Buktikan bahwa $\mathbb Z\times\mathbb Z$ terhitung.
5. Buktikan bahwa himpunan pecahan positif $p/q$, $p,q\in\mathbb N$, terhitung meski representasi berulang.
6. Buktikan gabungan terhitung dari himpunan terhitung adalah terhitung.
7. Mengapa himpunan semua polinom bulat derajat tiga terhitung?
8. Mengapa himpunan seluruh akar real dari polinom bulat tak nol terhitung?
9. Tunjukkan $\sqrt7$ dan $\sqrt[3]{2}$ aljabar, meski tidak rasional.
10. Jika $\alpha$ aljabar, buktikan $\alpha+2/3$ aljabar.
11. Temukan satu polinom bulat yang dipenuhi oleh $\sqrt3+\sqrt2$.
12. Mengapa $0.24999\ldots=0.25000\ldots$? Jelaskan aturan desimal kanonis untuk menghindari ambiguitas.
13. Jika seluruh bilangan pada $(0,1)$ diklaim dapat didaftar, konstruksikan bilangan di luar daftar melalui diagonal berbeda dengan memakai digit 3 dan 8.

### B. Liouville dan bilangan eksplisit (14–25)

14. Buktikan jika $\alpha$ irasional aljabar dan $P$ minimal berderajat $d$, maka $d\ge2$.
15. Buktikan $P$ tidak mungkin mempunyai akar rasional.
16. Jika $P(x)=2x^3+x-5$, hitung $q^3P(p/q)$ dan jelaskan kapan nilai absolutnya minimal satu.
17. Untuk $\alpha=\sqrt2$ dan $P(x)=x^2-2$, berikan satu konstanta $M$ yang membatasi $|P'|$ pada $[\alpha-1,\alpha+1]$.
18. Gunakan soal 17 untuk memperoleh ketaksamaan Liouville eksplisit bagi $\sqrt2$.
19. Tulis tiga pemotongan pertama bilangan $\lambda=\sum_{k\ge1}10^{-k!}$ sebagai pecahan berpenyebut $10^{N!}$.
20. Buktikan $\lambda-\lambda_N\gt 0$ dan beri batas dari deret geometri.
21. Buktikan irasionalitas $\lambda$ tanpa menggunakan ketaksamaan Liouville.
22. Buktikan transendensi $\lambda$ dengan kontradiksi Liouville.
23. Definisikan $\mu=\sum_{k=1}^\infty2^{-k!}$. Tunjukkan analog batas ekor dan penyebut pemotongan.
24. Gunakan soal 23 untuk membuktikan $\mu$ irasional dan transendental.
25. Apakah semua bilangan irasional harus transendental? Berikan contoh penolaknya dan jelaskan mengapa Liouville tidak memberikan kesimpulan tersebut.

### C. Monoton, konveks, ekstrem (26–38)

26. Jika $f$ tak menurun di $[0,1]$, buktikan $f(x^-)\le f(x)\le f(x^+)$ pada interior.
27. Andaikan $f$ tak menurun dengan $f(0)=0$, $f(1)=5$. Berapa batas jumlah titik interior dengan lompatan $\gt 1/2$?
28. Buktikan himpunan titik diskontinu fungsi monoton pada selang terbatas tertutup terhitung.
29. Perluas soal 28 pada seluruh real dengan menggunakan selang tertutup.
30. Berikan fungsi monoton yang tidak terdiferensialkan di suatu titik, tetapi kontinu di sana.
31. Buktikan ketaksamaan kemiringan sekant dari definisi konveksitas untuk $u\lt v\lt w$.
32. Jelaskan mengapa interval kemiringan $(D_-f(x),D_+f(x))$ pada dua titik nondiferensiabel konveks tidak saling beririsan.
33. Buktikan himpunan titik nondiferensiabel fungsi konveks terhitung melalui pemilihan rasional.
34. Tentukan celah kemiringan turunan sisi untuk $f(x)=2|x-1|+|x+2|$ di titik-titik yang tidak terdiferensialkan.
35. Mengapa fungsi konstan mempunyai tak terhitung banyak titik maksimum lokal, tetapi himpunan nilai maksimum lokalnya terhitung?
36. Buktikan bahwa titik maksimum lokal **ketat** dari fungsi sembarang pada interval terhitung.
37. Buktikan bahwa jika fungsi kontinu pada interval dan setiap titik merupakan maksimum lokal atau minimum lokal, fungsi konstan.
38. Berikan contoh fungsi tidak kontinu yang mempunyai setiap titik maksimum lokal, tetapi tidak konstan.

### D. Faktorial dan penalaran asimtotik (39–50)

39. Hitung $v_2(10!)$.
40. Hitung $v_5(100!)$.
41. Hitung $v_3(50!)$ dan $v_7(50!)$.
42. Buktikan rumus Legendre dengan menghitung banyak kelipatan tiap pangkat prima.
43. Berapa banyak digit nol di belakang representasi desimal $30!$? Gunakan valuasi.
44. Tulis identitas $\ln(10!)$ sebagai jumlah $v_p(10!)\ln p$ untuk semua prima yang relevan.
45. Buktikan $\int_1^n\ln t\,dt\le\ln(n!)\le\int_1^n\ln t\,dt+\ln n$.
46. Dari soal 45, buktikan $\ln(n!)/(n\ln n)\to1$.
47. Untuk prima tetap $p=2$, jelaskan mengapa $v_2(n!)/n\to1$.
48. Berikan dua fungsi positif meningkat yang asimtotik sama tetapi rasio turunannya tidak menuju satu.
49. Jika $f/g\to1$, $g\gt 0$ pada ekor dan $\int_A^\infty g=+\infty$, buktikan $\int_A^x f/\int_A^x g\to1$, dengan pembilang dan penyebut berupa integral (bukan integral dari rasio).
50. Nyatakan Teorema Bilangan Prima. Jelaskan dua celah paling penting dalam heuristik dari log faktorial ke kerapatan prima.

## Solusi latihan

1. $n\mapsto5n$ satu-satu dan mencakup semua kelipatan lima positif.
2. $0,1,-1,2,-2,\ldots$ mencakup semua bilangan bulat dengan masing-masing sekali.
3. Diagonal $i+j=2$: $(1,1)$. Diagonal tiga: $(1,2),(2,1)$. Diagonal empat: $(1,3),(2,2),(3,1)$.
4. Daftarkan $\mathbb Z$ dengan indeks alami seperti soal 2. Pasangan dua bilangan bulat menjadi pasangan dua indeks alami; daftar diagonal mencakupnya.
5. Daftarkan $(p,q)$ melalui diagonal. Gantikan masing-masing oleh $p/q$, lalu lewati kemunculan berikutnya dari pecahan yang sudah ada. Semua pecahan positif akhirnya muncul, dan himpunan ini tak berhingga.
6. Tuliskan elemen ke-$j$ dari himpunan ke-$i$ pada posisi $(i,j)$. Daftar diagonal mengunjungi setiap posisi. Lewati entri kosong dan pengulangan. Gabungan dicakup oleh daftar tersebut.
7. Ditentukan oleh tupel empat bilangan bulat $(a_0,a_1,a_2,a_3)$ dengan $a_3\ne0$. Semua tupel empat terhitung melalui iterasi daftar pasangan; subset-nya juga terhitung.
8. Pada tiap derajat $d$ ada terhitung banyak polinom bulat tak nol, masing-masing punya paling banyak $d$ akar real. Gabungan akar pada derajat tetap terhitung. Gabungkan atas semua derajat asli.
9. $\sqrt7$ memenuhi $x^2-7=0$, $\sqrt[3]2$ memenuhi $x^3-2=0$. Keduanya irasional dari keunikan faktorisasi prima: jika masing-masing ditulis pecahan tereduksi, pangkat prima pada kedua sisi persamaan kuadrat atau kubik tidak cocok modulo dua/tiga.
10. Jika $P(\alpha)=0$ dengan polinom bulat derajat $d$, tetapkan $Q(x)=3^d P(x-2/3)$. Koefisien $Q$ bulat, $Q$ tak nol, dan $Q(\alpha+2/3)=0$.
11. $u=\sqrt3+\sqrt2$, $u^2=5+2\sqrt6$, sehingga $(u^2-5)^2=24$. Polinom $u^4-10u^2+1=0$.
12. $0.24999\ldots=0.24+\sum_{j=3}^\infty9\cdot10^{-j}=0.24+0.01=0.25$. Gunakan ekspansi yang tidak berakhir dengan sembilan berulang; desimal yang berakhir dipilih dengan ekor nol.
13. Jika digit diagonal daftar adalah $d_{nn}$, pilih $b_n=3$ bila $d_{nn}\ne3$ dan $b_n=8$ bila sama. Bilangan baru kanonis, berada antara nol dan satu, berbeda dari entri ke-$n$ pada digit ke-$n$ untuk semua $n$. Kontradiksi terhadap daftar lengkap.
14. Polinom minimal berderajat paling sedikit satu karena tidak nol. Jika berderajat satu $ax+b$ dengan $a\ne0$, akar $-b/a$ rasional; bertentangan dengan irasionalitas.
15. Jika $P(r)=0$ dengan $r$ rasional, faktorkan $P(x)=(x-r)Q(x)$ di $\mathbb Q[x]$. Karena $\alpha\ne r$, $Q(\alpha)=0$. Bersihkan penyebut $Q$ menjadi polinom bulat derajat lebih rendah; kontradiksi minimalitas.
16. $q^3P(p/q)=2p^3+pq^2-5q^3$ bilangan bulat. Jika $p/q$ bukan akar $P$, bilangan ini tak nol, sehingga nilai absolut minimal satu.
17. $P'(x)=2x$. Untuk $|x-\sqrt2|\le1$, $|x|\le\sqrt2+1\lt 5/2$. Maka $|P'(x)|\lt 5$. Ambil $M=5$.
18. $\sqrt2$ irasional, polinom kuadrat minimal. Jika $|\sqrt2-p/q|\lt 1$, $1/q^2\le|P(p/q)|\le5|\sqrt2-p/q|$, jadi $|\sqrt2-p/q|\ge1/(5q^2)$. Jika jarak minimal satu, batas sama tetap benar.
19. $N=1$ adalah $1/10$, $N=2$ adalah $11/100$, $N=3$ adalah $110001/1000000$.
20. Semua suku ekor positif. Setiap posisi $k!$ setelah $N$ adalah bilangan bulat $\ge(N+1)!$. Maka ekor $\le\sum_{j=(N+1)!}^\infty 10^{-j}=(10/9)10^{-(N+1)!}\lt 2q_N^{-(N+1)}$.
21. Andaikan $\lambda=p/q$, berbeda dari setiap pemotongan $\lambda_N$. Maka $|\lambda-\lambda_N|\ge1/(qq_N)$. Batas ekor memberi $q_N^N\lt 2q$, yang gagal untuk $N$ besar, kontradiksi.
22. Jika aljabar irasional, ketaksamaan Liouville memberi $C/q_N^d\le|\lambda-\lambda_N|\lt 2/q_N^{N+1}$. Sehingga $C\lt 2/q_N^{N+1-d}\to0$ bagi $N\ge d$, mustahil.
23. Pemotongan $\mu_N=p_N/2^{N!}$, sehingga $q_N=2^{N!}$. Ekor positif dan $\le\sum_{j=(N+1)!}^\infty2^{-j}=2\cdot2^{-(N+1)!}=2q_N^{-(N+1)}$. Batas tak ketat cukup.
24. Jika $\mu=p/q$ rasional, selisih dari pemotongan positif dan $\ge1/(qq_N)$, maka $q_N^N\le2q$, mustahil. Setelah irasionalitas terbukti, andaikan aljabar, gunakan $C/q_N^d\le2/q_N^{N+1}$; ruas kanan setelah dikalikan $q_N^d$ menuju nol, kontradiksi.
25. Tidak. $\sqrt2$ irasional dan aljabar karena akar polinom $x^2-2$. Ketaksamaan Liouville justru terpenuhi oleh bilangan aljabar irasional; konstruksi transendental menggunakan pelanggaran terhadap semua batas derajat/konstanta tetap.
26. Untuk $t\lt x$, $f(t)\le f(x)$ sehingga supremum di kiri $\le f(x)$. Untuk $t\gt x$, $f(t)\ge f(x)$ sehingga infimum di kanan $\ge f(x)$.
27. Jika ada $m$ titik lompatan $\gt 1/2$, jumlah lompatannya $\gt m/2$ tetapi $\le5$. Jadi $m\lt 10$, paling banyak sembilan.
28. Pada tiap ukuran ambang $1/n$, hanya berhingga banyak lompatan melebihinya karena jumlah lompatan terbatas oleh perubahan seluruh fungsi. Setiap diskontinuitas interior adalah lompatan positif dan masuk salah satu himpunan tersebut. Gabungan terhitung dari himpunan berhingga terhitung; paling banyak dua ujung dapat ditambahkan.
29. Tutupi real oleh $[-m,m]$ untuk semua $m\in\mathbb N$. Pada tiap selang, diskontinuitas interior terhitung. Setiap titik real termasuk interior salah satu selang, jadi himpunan diskontinuitas merupakan subset gabungan terhitung tersebut.
30. $f(x)=\max(0,x)$ tak menurun dan kontinu, tetapi turunan sisi nol dan satu di nol. Jadi tidak terdiferensialkan di nol.
31. Tulis $v=(1-t)u+tw$ dengan $t=(v-u)/(w-u)$. Konveksitas memberi $f(v)\le(1-t)f(u)+tf(w)$. Kurangi $f(u)$ dan bagi $v-u$ untuk ketaksamaan kiri. Kurangi dari $f(w)$ dan bagi $w-v$ untuk ketaksamaan kanan.
32. Untuk $x\lt y$, kemiringan sekant berada antara $D_+f(x)$ dan $D_-f(y)$. Jadi ujung atas interval pertama tidak lebih besar dari ujung bawah interval kedua.
33. Di setiap titik nondiferensiabel, interval terbuka kemiringan punya panjang positif dan memuat rasional. Pilih rasional pertama menurut daftar tetap. Interval dari titik berbeda saling terpisah, sehingga pilihan rasional berbeda. Injeksi ke $\mathbb Q$ membuktikan keterhitungan.
34. Jika $x\lt -2$, turunan $-2-1=-3$. Pada $-2\lt x\lt 1$, turunan $-2+1=-1$. Jika $x\gt 1$, turunan $2+1=3$. Di $x=-2$, celah dari $-3$ ke $-1$ berukuran dua; di $x=1$, celah dari $-1$ ke tiga berukuran empat.
35. Jika fungsi konstan di suatu interval berpanjang positif, seluruh titik memenuhi maksimum lokal tak ketat. Himpunan titik tak terhitung, namun himpunan nilai hanya satu anggota.
36. Untuk tiap maksimum lokal ketat interior, pilih pasangan rasional $(p,q)$ dengan titik di dalamnya, dan seluruh interval berada pada lingkungan bahwa titik itu maksimum unik. Pilih pasangan pertama dari daftar tetap. Dua titik berbeda tidak dapat menjadi maksimum unik pada interval sama. Maka injeksi ke pasangan rasional; tambah paling banyak dua titik ujung.
37. Himpunan nilai maksimum lokal terhitung, demikian pula minimum lokal. Karena setiap titik memenuhi salah satunya, seluruh range terhitung. Jika fungsi kontinu tidak konstan, IVT memaksa range memuat interval berpanjang positif yang tak terhitung, kontradiksi.
38. Fungsi langkah $f(x)=0$ bagi $x\lt 0$, $f(x)=1$ bagi $x\ge0$. Pada titik selain nol ia konstan di lingkungan kecil; di nol nilai satu adalah maksimum relatif. Maka semua titik maksimum lokal, tapi fungsi tidak konstan.
39. $\lfloor10/2\rfloor+\lfloor10/4\rfloor+\lfloor10/8\rfloor=5+2+1=8$.
40. $\lfloor100/5\rfloor+\lfloor100/25\rfloor=20+4=24$.
41. $v_3=\lfloor50/3\rfloor+\lfloor50/9\rfloor+\lfloor50/27\rfloor=16+5+1=22$. $v_7=7+1=8$.
42. Setiap bilangan $m$ menyumbang satu pada valuasi untuk tiap $j$ dengan $p^j\mid m$. Untuk setiap $j$, ada $\lfloor n/p^j\rfloor$ bilangan demikian. Jumlahkan seluruh $j$, hanya berhingga yang nonnol.
43. Banyak faktor sepuluh adalah $\min(v_2,v_5)$. $v_5(30!)=6+1=7$, $v_2(30!)=15+7+3+1=26$. Jadi tujuh nol di belakang.
44. $v_2=8$, $v_3=3+1=4$, $v_5=2$, $v_7=1$. Maka $\ln(10!)=8\ln2+4\ln3+2\ln5+\ln7$.
45. Karena $\ln$ naik, pada $[k-1,k]$ untuk $k\ge2$, $\ln t\le\ln k$, dan pada $[k,k+1]$ untuk $k\ge1$, $\ln t\ge\ln k$. Jumlah per potongan menghasilkan kedua ketaksamaan.
46. Integral $n\ln n-n+1$. Jadi $n\ln n-n+1\le\ln(n!)\le n\ln n-n+1+\ln n$. Setelah membagi $n\ln n$, kedua batas menuju satu, maka rasio tengah menuju satu.
47. Rumus Legendre dan geometri memberi $0\le n-v_2(n!)\lt J+2$, dengan $J=\lfloor\log_2n\rfloor$. Bagi $n$; karena $(J+2)/n\to0$, rasio $v_2/n\to1$.
48. $G(x)=\ln x$ dan $F(x)=\ln x+\sin x/(2x)$ untuk $x\gt 2$. Rasio fungsi menuju satu dan kedua turunannya positif pada ekor. Rasio turunan $1+\cos x/2-\sin x/(2x)$ berosilasi, bukan menuju satu.
49. Untuk $\varepsilon\gt 0$ cukup kecil, pilih $T$ agar $(1-\varepsilon)g\le f\le(1+\varepsilon)g$ setelah $T$. Integrasikan sampai $x$, tambahkan bagian awal yang berhingga dan bagi oleh $\int_A^x g$. Karena penyebut menuju tak hingga, bagian awal tidak berpengaruh. Liminf minimal $1-\varepsilon$ dan limsup maksimal $1+\varepsilon$. Karena $\varepsilon$ sembarang, limit satu.
50. PNT: $\pi(x)\sim x/\ln x$. Mengganti valuasi prima dengan $n/(p-1)$ pada jumlah dengan jumlah prima bertambah memerlukan kendali galat total; limit tiap prima tetap tidak cukup. Mengubah jumlah prima menjadi integral kepadatan halus dan mendiferensialkan relasi asimtotik membutuhkan hipotesis yang belum diperoleh; diferensiasi asimtotik bahkan salah secara umum. Argumen R7 memotivasi bentuk teorema, bukan membuktikannya.

## Evaluasi mandiri

1. Buktikan bahwa himpunan semua bilangan aljabar real terhitung, lengkap dari tupel koefisien sampai gabungan derajat.
2. Buktikan bahwa bilangan real di interval terbuka $(2,5)$ tidak terhitung dengan menggunakan diagonal Cantor pada $(0,1)$ dan suatu bijeksi afin. Apa konsekuensinya bagi himpunan transendental di real?
3. Temukan polinom bulat yang dipenuhi oleh $u=\sqrt2(2+\sqrt3)$; pastikan polinomnya tak nol.
4. Buktikan ketaksamaan Liouville untuk aljabar irasional, termasuk alasan polinom minimal tidak bisa berakar rasional dan penanganan rasional di luar lingkungan radius satu.
5. Definisikan $\theta=\sum_{k=1}^\infty3^{-k!}$. Buktikan irasionalitas dan transendensi dengan batas ekor yang eksplisit.
6. Buktikan keterhitungan diskontinuitas fungsi tak menurun pada interval terbuka $(a,b)$, yang mungkin tidak terbatas dekat ujung.
7. Buktikan bahwa fungsi konveks tak terdiferensialkan hanya pada himpunan terhitung; jangan hanya menyebut teorema, gunakan kemiringan sekant dan injeksi rasional.
8. Jika fungsi sembarang pada interval mempunyai maksimum lokal di setiap titik, buktikan range terhitung. Jika ia juga kontinu, buktikan konstan. Jelaskan mengapa yang pertama tidak menyatakan jumlah titik maksimum terhitung.
9. Buktikan rumus Legendre dan gunakan untuk menghitung $v_2(100!)$, $v_5(100!)$, lalu banyak nol di belakang $100!$.
10. Jelaskan heuristik PNT dari log faktorial dengan menandai langkah yang eksak, terbukti asimtotik, dan belum dibuktikan. Buktikan $\int_A^x dt/\ln t\sim x/\ln x$ untuk $A\gt 1$, dan tunjukkan melalui contoh bahwa mendiferensialkan $F\sim G$ tidak dibenarkan secara umum.

## Solusi evaluasi

1. Polinom bulat tak nol derajat $d\ge1$ ditentukan oleh tupel panjang $d+1$ dari $\mathbb Z$ dengan koefisien tertinggi bukan nol. $\mathbb Z$ terhitung, produk berhingga himpunan terhitung juga terhitung melalui daftar diagonal, sehingga polinom derajat itu terhitung. Setiap polinom berakar real paling banyak $d$ (teorema faktor), jadi himpunan akar semua polinom pada derajat itu gabungan terhitung dari himpunan berhingga. Gabungan atas seluruh derajat positif masih terhitung. Ini tepat himpunan aljabar real.
2. Cantor: andaikan $(0,1)$ didaftar dalam ekspansi desimal yang tidak berakhir sembilan berulang. Pilih digit ke-$n$ baru 2 jika digit ke-$n$ pada entri ke-$n$ bukan 2, dan 7 jika sama. Bilangan baru kanonis dan berbeda dari setiap entri. Jadi $(0,1)$ tidak terhitung. Fungsi $x\mapsto2+3x$ merupakan bijeksi ke $(2,5)$, sehingga interval ini tidak terhitung pula. Karena aljabar terhitung, transendental tidak terhitung: jika terhitung, seluruh real terhitung dari gabungan dua himpunan.
3. $u^2=2(4+4\sqrt3+3)=14+8\sqrt3$. Maka $(u^2-14)^2=64\cdot3=192$. Polinom $x^4-28x^2+4$ tak nol dan dipenuhi oleh $u$.
4. Pilih polinom bulat minimal $P$ berderajat $d$ yang memiliki akar $\alpha$. Jika juga punya akar rasional $p/q$, faktor linear rasional dapat dikeluarkan; karena $\alpha\ne p/q$, polinom hasil bagi juga berakar $\alpha$, dan setelah membersihkan penyebut derajatnya lebih rendah. Kontradiksi. Maka $q^dP(p/q)$ bilangan bulat tak nol, memberi $|P(p/q)|\ge q^{-d}$. Pilih $M\ge1$ membatasi $|P'|$ pada $[\alpha-1,\alpha+1]$. Untuk jarak kurang dari satu, MVT memberi $q^{-d}\le M|\alpha-p/q|$. Untuk jarak minimal satu, batas $1/(Mq^d)\le1$ membuat ketaksamaan sama benar. Ambil $C=1/M$.
5. Pemotongan $\theta_N=p_N/q_N$, $q_N=3^{N!}$. Ekor positif dan
  
```math
\theta-\theta_N\le\sum_{j=(N+1)!}^\infty3^{-j}
=\frac32\,q_N^{-(N+1)}.
```

   Jika $\theta=p/q$ rasional, selisih pecahan $\ge1/(qq_N)$ karena tidak nol; gabungkan sehingga $q_N^N\le3q/2$, mustahil untuk $N$ besar. Jadi irasional. Jika aljabar irasional, Liouville memberi $C/q_N^d\le(3/2)q_N^{-(N+1)}$, sehingga $C\le(3/2)q_N^{-(N+1-d)}\to0$ pada ekor, kontradiksi. Maka transendental.

6. Tutupi $(a,b)$ dengan selang tertutup yang berada di interior, misalnya $[a+(b-a)/(m+2),b-(b-a)/(m+2)]$ untuk $m\ge1$ bila ujung berhingga. Pada tiap selang, monoton membuat fungsi terbatas di antara nilai kedua ujung, sehingga teorema jumlah lompatan berlaku. Titik diskontinu interior selang terhitung. Setiap titik interval asal terletak dalam interior suatu selang; gabungan terhitung tetap terhitung. Bila salah satu ujung tak hingga, gunakan irisan interval $[-m,m]$ dan batas berhingga yang bergeser masuk dari ujung yang masih berhingga; prinsip cakupan sama.
7. Konveksitas memberi ketaksamaan kemiringan sekant dari tiga titik. Pada titik interior, kemiringan satu sisi monoton terhadap titik sampel dan terbatas oleh dua sekant tetap di kedua sisi, sehingga limit kiri/kanan berhingga ada. Untuk $x\lt y$, $D_+f(x)\le[f(y)-f(x)]/(y-x)\le D_-f(y)$. Pada titik yang tidak terdiferensialkan, $D_-f\lt D_+f$, sehingga interval terbuka antara kedua turunan berpanjang positif. Interval-interval untuk titik berbeda saling terpisah. Pilih satu rasional berbeda di setiap interval; injeksi ke $\mathbb Q$ membuktikan keterhitungan.
8. Pada tiap titik maksimum lokal interior, pilih interval rasional $(p,q)$ yang berada dalam lingkungan maksimum lokal. Nilai fungsi pada titik tersebut adalah nilai maksimum pada interval itu. Setiap interval rasional memberikan paling banyak satu **nilai** maksimum, sehingga semua nilai itu terhitung (pasangan ujung rasional terhitung); tambahkan paling banyak dua nilai ujung. Jika setiap titik maksimum lokal, seluruh range terhitung. Bila fungsi kontinu tetapi tidak konstan, IVT menyatakan range memuat interval tak terhitung, kontradiksi. Jumlah titik maksimum lokal dapat lebih besar karena banyak titik berbeda dapat memiliki nilai maksimum sama, sebagaimana fungsi konstan.
9. Setiap faktor $m$ dalam $n!$ menyumbang satu valuasi untuk tiap $p^j$ yang membaginya. Karena terdapat $\lfloor n/p^j\rfloor$ kelipatan, jumlahnya adalah rumus Legendre. Untuk $100!$, $v_2=50+25+12+6+3+1=97$, $v_5=20+4=24$. Setiap faktor 10 memerlukan satu 2 dan satu 5, sehingga banyak nol adalah $\min(97,24)=24$.
10. Eksak: $\ln(n!)=\sum_{p\le n}\sum_{j\ge1}\lfloor n/p^j\rfloor\ln p$. Terbukti melalui integral monoton, $\ln(n!)\sim n\ln n$. Heuristik: ganti valuasi oleh $n/(p-1)$ tanpa kendali galat seragam, lalu jumlah berbobot prima oleh $\int W(t)\ln t/(t-1)dt$ memakai kepadatan halus yang belum terbukti, dan diferensiasikan pendekatan dengan menganggapnya persamaan, menghasilkan dugaan $W(x)\sim1/\ln x$. Langkah ini bukan bukti PNT. Secara terpisah, turunan $x/\ln x$ ialah $(\ln x-1)/(\ln x)^2\sim1/\ln x$ dan $x/\ln x$ membesar tanpa batas. Keduanya positif pada ekor; perbandingan integral dari fungsi-fungsi berasio satu memberi $\int_A^x dt/\ln t\sim x/\ln x$. Itu **integrasi** asimtotik yang sah karena ada kontrol dan bagian awal tak berpengaruh. Diferensiasi asimtotik gagal: ambil $F=\ln x+\sin x/(2x)$ dan $G=\ln x$ pada $x\gt 2$. $F/G\to1$, tetapi $F'/G'=1+\cos x/2-\sin x/(2x)$ memiliki dua limit subbarisan berbeda. PNT menyatakan $\pi(x)\sim x/\ln x$, tanpa diklaim terbukti oleh heuristik ini.

## Ringkasan dan audit belajar

Keterhitungan berkaitan dengan daftar, bukan kerapatan. Semua polinom bulat dapat didaftar menurut tupel koefisien, maka seluruh bilangan aljabar real terhitung. Diagonal Cantor menghasilkan real yang tidak ada di daftar mana pun dengan memperhatikan representasi desimal kanonis. Akibatnya bilangan transendental tidak terhitung.

Ketaksamaan Liouville membatasi kedekatan bilangan aljabar irasional dengan rasional melalui polinom minimal dan teorema nilai rata-rata. Konstruksi digit faktorial memberi pendekatan rasional yang melanggar batas dari setiap derajat tetap, sehingga menghasilkan bilangan transendental eksplisit.

Fungsi monoton memiliki titik diskontinu yang terhitung karena jumlah lompatan terbatas pada selang tertutup. Fungsi konveks memiliki titik nondiferensiabel yang terhitung dari celah kemiringan yang terpisah. Keterhitungan nilai ekstrem lokal berbeda dari titik ekstrem lokal; kontinuitas dan IVT memungkinkan kesimpulan konstan dalam kondisi tertentu.

Rumus Legendre, identitas log faktorial, serta estimasi integral monoton adalah bagian yang telah dibuktikan. PNT adalah teorema yang dinyatakan; motivasi R7 hlm. 482–486 tidak menghapus kebutuhan kendali galat dan pembuktian kepadatan prima. Diferensiasi kesetaraan asimtotik bukan operasi yang selalu sah.
