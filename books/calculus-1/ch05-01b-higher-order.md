# Bab 5.1 B — Turunan berulang, domain dan pembuktian struktur

Kita telah mempelajari aturan diferensiasi dan aturan rantai. Pada bagian ini, kita akan menerapkan aturan tersebut berkali-kali, membuktikan rumus turunan orde tinggi, menguji batas berlakunya pada fungsi yang tidak mulus, dan menggunakan turunan untuk memahami akar polinomial.

## 5.1 B.1 — Turunan tingkat tinggi

### Turunan sebagai fungsi dan sebagai nilai

Untuk $f(x)=2x^3-5x$, kita memperoleh $f'(x)=6x^2-5$. Turunan ini merupakan fungsi tersendiri, dengan domain tempat turunan $f$ ada.

Nilai $f'(3)=49$ adalah sebuah bilangan. Sebaliknya, $f'(x^2)=6x^4-5$ adalah sebuah komposisi. Jangan mencampurnya dengan $(f(x^2))'=12x^5-10x$, yang memerlukan aturan rantai.

Jika turunan $f'$ sendiri dapat diturunkan di $a$, kita menyebut hasilnya $f''(a)$, turunan kedua. Secara rekursif, $f^{(0)}=f$ dan $f^{(n+1)}=(f^{(n)})'$ pada titik yang memenuhi syarat. Kata *orde* berasal dari Latin *ordo*, urutan.

Notasi Leibniz:

```math
\frac{d^2f}{dx^2}=\frac{d}{dx}\left(\frac{df}{dx}\right).
```

Ini bukan kuadrat turunan pertama. Sebagai contoh, untuk $f(x)=x^3$, turunan kedua $6x$, sedangkan kuadrat turunan pertama $9x^4$.

Tanda kurung pada superskrip $f^{(n)}$ juga penting. $f^n$ biasanya berarti pangkat nilai fungsi, sementara $f^{(n)}$ adalah hasil diferensiasi berulang.

### Pangkat bulat dan faktorial

Untuk $P(x)=x^m$ dengan $m$ bilangan bulat tidak negatif, aturan pangkat berulang memberi, untuk $0\le n\le m$,

```math
P^{(n)}(x)=\frac{m!}{(m-n)!}x^{m-n}.
```

Faktorial $m!=1\cdot2\cdots m$ untuk $m\ge1$, dan $0!=1$. Setelah $m$ kali diferensiasi kita memperoleh konstanta $m!$, kemudian semua turunan berorde lebih besar nol.

Bukti induksi: rumus benar untuk $n=0$. Jika benar untuk $n\lt m$, turunkan satu kali. Faktor baru $m-n$ mengubah koefisien menjadi $m!/(m-n-1)!$ dan menurunkan pangkat satu tingkat. Jika $n=m$, turunan berikutnya adalah nol karena konstanta.

Bagi $P(x)=4x^5-2x^3+9$, misalnya,

```math
\begin{aligned}
P'(x)&=20x^4-6x^2,\\
P''(x)&=80x^3-12x,\\
P^{(3)}(x)&=240x^2-12,\\
P^{(4)}(x)&=480x,\\
P^{(5)}(x)&=480,\\
P^{(6)}(x)&=0.
\end{aligned}
```

Untuk pangkat negatif, domain tetap mengecualikan nol. Jika $m\ge1$ dan $x\ne a$,

```math
\frac{d^n}{dx^n}(x-a)^{-m}
=(-1)^n\frac{(m+n-1)!}{(m-1)!}(x-a)^{-m-n}.
```

Buktikan dengan induksi memakai faktor baru $-m-n$. Tidak ada orde setelahnya yang identik nol.

Contoh pecahan yang menarik ialah

```math
\frac1{x^2-4}=\frac14\left(\frac1{x-2}-\frac1{x+2}\right),\qquad x\ne\pm2.
```

Dari aturan pangkat negatif dan linearitas,

```math
\frac{d^n}{dx^n}\frac1{x^2-4}
=\frac{(-1)^nn!}{4}
\left((x-2)^{-n-1}-(x+2)^{-n-1}\right).
```

Kita tidak perlu mengulang aturan hasil bagi $n$ kali. Pemilihan representasi aljabar yang lebih sederhana sering menyingkat perhitungan tanpa mengubah fungsi pada domain asal.

### Koefisien binomial dari diferensiasi

R7 menggunakan diferensiasi berulang untuk mendapatkan kembali koefisien binomial, bukan dengan menebak pola. Andaikan hasil ekspansi polinomial ditulis $(1+x)^m=\sum_{k=0}^m a_kx^k$ tanpa mengetahui koefisien. Ambil turunan orde $k$ lalu nilai di $x=0$. Ruas kiri memberi $m!/(m-k)!$, ruas kanan hanya menyisakan $k!a_k$ (semua suku dengan pangkat lebih kecil telah lenyap dan pangkat lebih tinggi bernilai nol). Jadi $a_k=m!/[k!(m-k)!]$.

Ini pembuktian ulang formula koefisien yang sudah dikenal, menggunakan fakta bahwa polinomial hasil perkalian memiliki representasi unik dan aturan pangkat yang sudah dibuktikan dengan aturan produk. Jangan memakainya untuk membuktikan aturan pangkat apabila aturan pangkat itu sendiri sebelumnya kita buktikan dengan formula binomial yang belum dibuktikan.

### Simetri dan periodisitas

Jika fungsi genap memenuhi $f(-x)=f(x)$ pada domain simetris, aturan rantai memberi $-f'(-x)=f'(x)$ pada tempat yang dapat diturunkan. Jadi turunannya ganjil. Jika $f$ ganjil, $f(-x)=-f(x)$, hasilnya $f'(-x)=f'(x)$: turunannya genap.

Turunan tingkat tinggi berganti paritas setiap satu diferensiasi selama turunannya ada pada domain simetris. Fungsi yang identik nol sekaligus genap dan ganjil.

Jika $f(x+T)=f(x)$ untuk semua $x$ yang relevan pada domain periodik, diferensiasi menghasilkan $f'(x+T)=f'(x)$. Dengan demikian periode $T$ tetap merupakan periode turunan yang ada, meski periode positif terkecil mungkin berubah atau tidak ada (misalnya turunan konstan).

### Rumus Leibniz untuk hasil kali

Nama Leibniz diberikan untuk Gottfried Wilhelm Leibniz. Rumus berikut menggeneralisasi $(fg)'=f'g+fg'$.

Jika $f,g$ mempunyai turunan sampai orde $n$ pada interval terbuka, maka

```math
(fg)^{(n)}(x)=
\sum_{k=0}^{n}\binom nk f^{(k)}(x)g^{(n-k)}(x).
```

Koefisien binomial $\binom nk=n!/[k!(n-k)!]$ menghitung berapa kali pembagian diferensiasi yang sama muncul ketika kita membedakan dua faktor berulang kali.

Untuk orde dua, terapkan aturan hasil kali pada kedua suku:

```math
(fg)''=f''g+2f'g'+fg''.
```

Untuk orde tiga:

```math
(fg)^{(3)}=f^{(3)}g+3f''g'+3f'g''+fg^{(3)}.
```

Bukti induksi umum: ketika $n=0$, identitas jelas. Andaikan rumus benar pada orde $n$. Turunkan setiap suku. Aturan hasil kali memberi dua jumlah:

```math
\begin{aligned}
(fg)^{(n+1)}
&=\sum_{k=0}^{n}\binom nk f^{(k+1)}g^{(n-k)}\\
&\quad+\sum_{k=0}^{n}\binom nk f^{(k)}g^{(n+1-k)}.
\end{aligned}
```

Pada jumlah pertama, ganti indeks $j=k+1$. Pada jumlah kedua, gunakan $j=k$. Pada indeks antara 1 dan $n$, koefisien yang terkumpul adalah $\binom n{j-1}+\binom nj=\binom{n+1}j$ (identitas Pascal). Dua suku ujung memiliki koefisien 1. Maka formula orde $n+1$ terbukti.

Contoh: cari turunan kelima $u(x)=x^2/(x+1)$ untuk $x\ne-1$. Turunan $x^2$ setelah orde dua nol. Rumus Leibniz menyisakan hanya tiga suku:

```math
\begin{aligned}
u^{(5)}(x)
&=-\frac{120x^2}{(x+1)^6}
+\frac{240x}{(x+1)^5}
-\frac{120}{(x+1)^4}\\
&=-\frac{120}{(x+1)^6}.
\end{aligned}
```

Penyederhanaan terakhir juga dapat diuji melalui $x^2/(x+1)=x-1+1/(x+1)$ di domain asal.

Aturan untuk hasil kali $m$ faktor pada **orde pertama** juga dapat dibuktikan secara induksi: jumlahkan $m$ suku, tiap suku menurunkan satu faktor dan membiarkan yang lain. Untuk orde lebih tinggi dapat terjadi lebih banyak pilihan, sehingga rumus dua faktor adalah cara efisien mengelola pengelompokan.

### Aturan rantai berulang

Andaikan $f,g$ mempunyai turunan yang dibutuhkan dan $g$ memetakan domain ke domain $f$. Kita tahu $(f\circ g)'=f'(g)g'$. Diferensiasi sekali lagi memberi

```math
(f\circ g)''=(f''\circ g)(g')^2+(f'\circ g)g''.
```

Diferensiasi ketiga:

```math
(f\circ g)^{(3)}
=(f^{(3)}\circ g)(g')^3
+3(f''\circ g)g'g''
+(f'\circ g)g^{(3)}.
```

Jangan menerapkan $(f\circ g)^{(n)}=(f^{(n)}\circ g)g^{(n)}$, yang salah pada umumnya.

Kita tidak harus mencari formula koefisien umum untuk membuktikan keberadaan semua turunan hingga orde $n$. Induksi yang berguna adalah: setiap turunan orde $k$ merupakan jumlah hingga dari hasil kali faktor-faktor seperti $f^{(j)}\circ g$ dan $g^{(i)}$, dengan $i,j\le k$. Ini benar pada orde satu. Jika belum mencapai orde $n$, turunkan setiap hasil kali; aturan rantai mengubah $f^{(j)}\circ g$ menjadi $(f^{(j+1)}\circ g)g'$, dan faktor $g^{(i)}$ menjadi $g^{(i+1)}$. Struktur tetap sama dan orde maksimal naik satu. Kesimpulan: komposisi fungsi yang terdiferensiasi $n$ kali pada domain yang sesuai juga terdiferensiasi $n$ kali.

Contoh bersarang: $F(x)=\sqrt{1+(x^2-2x)^4}$. Letakkan $u=x^2-2x$, $v=1+u^4$. Karena $v\ge1$, akar mulus di seluruh garis. Maka

```math
F'(x)=\frac{1}{2\sqrt v}\,4u^3(2x-2)
=\frac{2(x^2-2x)^3(2x-2)}{\sqrt{1+(x^2-2x)^4}}.
```

Rantai nilai pemantara berbeda dengan pembatalan pecahan. Dalam notasi $\frac{dz}{dx}=\frac{dz}{du}\frac{du}{dx}$, faktor pertama harus dinilai pada $u=g(x)$. Bentuk Leibniz memudahkan pencatatan warisan variabel, tetapi kebenarannya tetap berasal dari teorema rantai.

### Pratinjau laju terkait

Jika radius lingkaran $r(t)$ berubah, luas $A(t)=\pi r(t)^2$. Pada saat $r=5$ cm dan $r'=2$ cm/s, aturan rantai memberi $A'=2\pi rr'=20\pi$ cm²/s.

Jika itu irisan tengah sebuah bola, volumenya $V=\frac43\pi r^3$. Laju volume pada keadaan yang sama adalah $V'=4\pi r^2r'=200\pi$ cm³/s. Hubungan alternatif $V(A)=\frac43\pi(A/\pi)^{3/2}$ memberi $dV/dA=2r$ saat $r\gt 0$, sehingga $V'=2rA'$.

Jika $R,r$ dua radius lingkaran konsentris dan luas cincin tetap, $\pi(R^2-r^2)=K$. Diferensiasi terhadap waktu menghasilkan $2\pi RR'=2\pi rr'$. Jadi laju kenaikan luas kedua lingkaran sama. Jika luas tumbuh sebesar $12\pi$ cm²/s dan radius kecil 3 cm, maka $r'=2$ cm/s dan laju keliling kecil $2\pi r'=4\pi$ cm/s.

Kelak CI08 mengembangkan model laju terkait secara sistematis; di sini contoh ini dipakai untuk menguji aturan rantai, satuan, dan variabel tetap.

**Rujukan:** R3, Bab V–IX hlm. 59–102, khususnya VII hlm. 79–82 dan IX hlm. 94–102; R4, Bab 9 hlm. 162–167, Bab 10 hlm. 168–187, soal 7–10, 18–21, 30, 32, 35. R7, VIII §3 hlm. 427–433, terutama hlm. 428–429 (aturan pangkat, koefisien binomial), 431–432 (komposisi dan turunan berulang); argumen rantai yang mengabaikan kenaikan dalam nol secara berselang-seling diperkuat oleh bukti R4 Ch10 hlm. 178–179 yang sudah digunakan di bagian sebelumnya. Latihan fungsi trig lengkap di CI06; aturan rantai dari bagian sebelumnya diterapkan di sini.

## 5.1 B.2 — Domain, nilai mutlak dan sambungan

### Formula turunan bukan perluasan domain otomatis

Jika $f(x)=(x^2-9)/(x-3)$, domain asal mengecualikan $3$. Formula $f'(x)=1$ berlaku pada domain asal karena $f(x)=x+3$ ketika $x\ne3$. Formula tersebut tidak membuktikan bahwa $f'(3)$ ada.

Untuk membuat turunan di 3, kita harus **mendefinisikan fungsi baru** dengan mengisi lubang: $F(3)=6$. Fungsi baru $F(x)=x+3$ pada seluruh garis memang mempunyai $F'(3)=1$. Perubahan domain/nilai adalah bagian dari definisi, bukan konsekuensi mekanis dari pembatalan.

Aturan operasi turunan adalah aturan cukup: jika fungsi-fungsi faktor bisa diturunkan di titik, aturan menjamin turunannya. Ruas kiri suatu identitas turunan dapat mempunyai domain lebih luas daripada ruas kanan yang menggunakan turunan-turunan faktor secara terpisah.

### Akar bersarang dan titik batas

Ambil $f(x)=\sqrt{9-x^2}$. Domain $[-3,3]$. Pada $(-3,3)$, aturan rantai memberi

```math
f'(x)=-\frac{x}{\sqrt{9-x^2}}.
```

Di $x=3$, formula penyebut nol. Periksa dari kiri dengan $h\lt 0$:

```math
\frac{f(3+h)-f(3)}{h}
=\frac{\sqrt{-h(6+h)}}h
=-\sqrt{\frac{6+h}{-h}}\longrightarrow-\infty.
```

Jadi tidak ada turunan sisi kiri hingga. Dengan konvensi biasa turunan dua sisi juga tidak tersedia di ujung. Ruas domain aslinya tetap sah sebagai fungsi.

Sebaliknya, $\sqrt{x^4}=x^2$ pada seluruh garis. Formula rantai yang memuat $1/\sqrt{x^4}$ tidak sah di nol karena akar luar tidak terdiferensiasi di nol; tetapi fungsi komposit yang telah disederhanakan memiliki turunan nol di sana. Bandingkan $\sqrt{x^2}=\lvert x\rvert$, yang justru tidak terdiferensiasi di nol.

Tanda akar selalu mengikuti definisi. Untuk $x\lt 0$, $\sqrt{x^2}=-x$, bukan $x$. Penyederhanaan yang menghilangkan tanda dapat menghasilkan turunan yang salah.

### Fungsi nilai mutlak dan maksimum

Jika $f$ terdiferensiasi di $a$ dan $f(a)\ne0$, kontinuitas menjaga tanda $f$ dekat $a$. Secara lokal $|f|=f$ bila $f(a)\gt 0$, atau $|f|=-f$ bila $f(a)\lt 0$. Turunan ada, masing-masing $f'(a)$ atau $-f'(a)$.

Jika $f(a)=0$, kita perlu memeriksa definisi:

```math
\frac{|f(a+h)|}{h}
=\operatorname{sgn}(h)\left|\frac{f(a+h)-f(a)}h\right|\quad(h\ne0).
```

Limit dari kanan adalah $|f'(a)|$ dan dari kiri adalah $-|f'(a)|$. Kedua sisi setara jika dan hanya jika $f'(a)=0$. Dengan asumsi $f$ terdiferensiasi dan $f(a)=0$, kondisi untuk diferensiabilitas $|f|$ di titik adalah tepat $f'(a)=0$, dengan turunan nol.

Untuk $m(x)=\max(f(x),g(x))$, jika $f,g$ terdiferensiasi di $a$ dan $f(a)\ne g(a)$, urutan terjaga oleh kontinuitas sehingga fungsi maksimum/minimum sama dengan salah satu fungsi lokal.

Jika $f(a)=g(a)$, gunakan identitas

```math
\max(f,g)=\frac{f+g+|f-g|}{2},\qquad
\min(f,g)=\frac{f+g-|f-g|}{2}.
```

Dari hasil nilai mutlak, maksimum dan minimum terdiferensiasi di titik ikat jika dan hanya jika $f'(a)=g'(a)$. Contoh $f=x$ dan $g=-x$ berpotongan dengan kemiringan berbeda; maksimum adalah $|x|$, tidak terdiferensiasi di nol.

### Sambungan potongan

Fungsi potongan pada titik sambung $a$ memiliki turunan jika kedua cabang mempunyai nilai sambung konsisten serta hasil bagi selisih satu sisi menuju bilangan hingga yang sama. Untuk kontinuitas saja, nilai kedua sisi sudah cukup; untuk diferensiabilitas, kemiringan sisi juga harus berimpit.

Ambil

```math
F(x)=
\begin{cases}
x^2+1,&x\le2,\\
m(x-2)+n,&x\gt 2.
\end{cases}
```

Kontinuitas di 2 menuntut $n=5$. Turunan kiri bernilai 4. Dengan nilai sambung 5, hasil bagi kanan adalah $m$. Jadi $F$ terdiferensiasi di 2 tepat jika $m=4,n=5$.

Walaupun demikian, turunan kedua sisi kiri 2 dan sisi kanan nol; $F''(2)$ tidak ada. Kemiringan yang bertemu bukan berarti seluruh turunan orde lebih tinggi bertemu.

Pembuktian serupa bekerja dengan fungsi bagian yang mempunyai limit satu sisi, bukan hanya polinomial. Kita tidak boleh hanya mencocokkan formula turunan di luar titik tanpa memeriksa nilai di pusat.

### Pembagian, pembatalan dan kontra-contoh

Jika $f+g$ terdiferensiasi, belum tentu setiap faktor terdiferensiasi. Ambil $f=|x|$ dan $g=-|x|$: jumlahnya konstan nol, kedua suku tidak terdiferensiasi di nol.

Jika $fg$ dan $f$ terdiferensiasi di $a$ serta $f(a)\ne0$, maka $g=(fg)/f$ terdiferensiasi di $a$ (kontinuitas memastikan penyebut tidak nol secara lokal). Bila $f(a)=0$, kesimpulan bisa gagal: $f=x$, $g=|x|$ menghasilkan produk $x|x|$ yang terdiferensiasi di nol.

Sebaliknya, tidak mungkin menulis fungsi $x$ sebagai $f(x)g(x)$, dengan kedua faktor terdiferensiasi di nol dan $f(0)=g(0)=0$. Turunan produk di nol akan menjadi $f'(0)g(0)+f(0)g'(0)=0$, berbeda dari turunan fungsi $x$, yaitu 1.

Jika $f\gt 0$ dan terdiferensiasi dua kali serta $(f')^2=f+4/f^2$, diferensiasi memberi

```math
2f'f''=\left(1-\frac{8}{f^3}\right)f'.
```

Pembatalan $f'$ **sah** karena persamaan asal menunjukkan $(f')^2=f+4/f^2\gt 0$. Maka $f''=\frac12-4/f^3$. Bila persamaan tidak menjamin $f'\ne0$, pembatalan harus dibatasi pada titik nonnol atau ditangani terpisah.

**Rujukan:** R4, Bab 10 hlm. 181–184, soal 13–18 dan 31 hlm. 186; Bab 9 hlm. 163–167, soal 13, 28–29. R3, Bab VI dan IX hlm. 66–78, 94–102 (produk, hasil bagi, akar bersarang).

## 5.1 B.3 — Akar berulang, sisa garis tangen dan interpolasi Hermite

### Multiplicity

*Multiplicity* atau multiplisitas berasal dari Latin *multiplex*, berlipat ganda. Untuk polinomial bukan nol $P$, suatu akar $a$ mempunyai multiplisitas $m\ge1$ tepat ketika

```math
P(x)=(x-a)^m Q(x),\qquad Q(a)\ne0.
```

Turunan produk memberi

```math
P'(x)=(x-a)^{m-1}\bigl(mQ(x)+(x-a)Q'(x)\bigr).
```

Faktor dalam tanda kurung bernilai $mQ(a)\ne0$ di $a$. Jadi untuk $m\ge2$, $a$ menjadi akar $P'$ bermultiplisitas tepat $m-1$. Untuk $m=1$, $P'(a)=Q(a)\ne0$.

Maka $P(a)=P'(a)=0$ setara dengan keberadaan faktor $(x-a)^2$, yakni akar berulang dengan multiplisitas **setidaknya dua**, bukan harus tepat dua. Polinomial nol merupakan kasus khusus: semua nilai adalah nol, tetapi kita tidak memberikan multiplisitas hingga padanya.

Dengan mengulang argumen ini, $P^{(k)}(a)=0$ untuk $0\le k\lt m$, sedangkan $P^{(m)}(a)=m!Q(a)\ne0$.

Contoh: $P(x)=(x-2)^4(x+3)$. Akar 2 mempunyai multiplisitas 4, dan $P^{(4)}(2)=4!\cdot5=120$. Akar −3 sederhana, dengan $P'(-3)=(-5)^4=625$.

Untuk $P(x)=Ax^2+Bx+C$ dengan $A\ne0$, akar berulang terjadi tepat ketika $B^2-4AC=0$. Memang $P'(a)=0$ memaksa $a=-B/(2A)$; substitusi memberi $P(a)=(4AC-B^2)/(4A)$. Grafik memiliki tangen horizontal pada akar ganda itu.

### Sisa garis tangen

Garis tangen polinomial $P$ di $a$ ialah $T(x)=P(a)+P'(a)(x-a)$. Definisikan sisa

```math
R(x)=P(x)-T(x).
```

Karena $R(a)=R'(a)=0$, faktor $(x-a)^2$ membagi $R$. Ini merupakan klaim aljabar tentang polinomial, bukan tentang setiap fungsi terdiferensiasi.

Untuk $P(x)=x^4$ di $a$, pengembangan sekitar $a$ atau pembagian polinomial menghasilkan

```math
R(x)=(x-a)^2(x^2+2ax+3a^2).
```

Namun tangen tidak harus memotong grafik hanya di satu titik. Ambil $P(x)=x^3-x^2$ di nol: $T(x)=0$ dan $R(x)=x^2(x-1)$; ada perpotongan lain di 1. Bahkan tangen dapat menyeberangi grafik pada titik singgung, seperti $P(x)=x^3$ di nol.

Untuk fungsi terdiferensiasi umum, klaim selalu sah adalah $R(x)/(x-a)\to0$ saat $x\to a$, dari definisi turunan. Ini tidak menjamin faktor kuadrat dengan sisa terbatas: $f(x)=|x|^{3/2}$ di nol memiliki garis tangen nol, tetapi $|x|^{3/2}/x^2=1/\sqrt{|x|}$ tak terbatas.

### Tangen pada contoh nonpolinomial

Untuk $f(x)=1/x$, $a\ne0$, garis tangen ialah $T(x)=2/a-x/a^2$. Menyamakan $1/x=T(x)$ lalu mengalikan dengan $xa^2$ (tidak nol pada domain) memberi $(x-a)^2=0$. Jadi hanya titik $a$ yang berpotongan.

Untuk $f(x)=1/x^2$, garis tangen $T(x)=3/a^2-2x/a^3$. Persamaan titik potong menghasilkan

```math
2x^3-3ax^2+a^3=(x-a)^2(2x+a)=0.
```

Selain $a$, ada titik $x=-a/2$ di sisi lain sumbu vertikal.

Untuk elips $x^2/A^2+y^2/B^2=1$, dengan $A,B\gt 0$, tangen di $(x_0,y_0)$ memiliki persamaan $xx_0/A^2+yy_0/B^2=1$. Bila $y_0\ne0$, ini didapat dari diferensiasi cabang akar; jika $y_0=0$, tangen vertikal dari pertukaran koordinat. Substitusikan persamaan itu dan kurangkan dua kali hubungan linear dari jumlah persamaan elips untuk titik $(x,y)$ dan $(x_0,y_0)$:

```math
\frac{(x-x_0)^2}{A^2}+\frac{(y-y_0)^2}{B^2}=0.
```

Hanya $(x,y)=(x_0,y_0)$ yang memenuhi. Kasus lingkaran termasuk di dalamnya.

Untuk hiperbola $x^2/A^2-y^2/B^2=1$, tanda minus mengganti tanda plus. Hubungan tangen dan kurva memberi $(x-x_0)^2/A^2-(y-y_0)^2/B^2=0$. Artinya perpindahan memenuhi $(x-x_0)/A=\pm(y-y_0)/B$. Tetapi hubungan linear tangen juga menuntut $x_0(x-x_0)/A^2-y_0(y-y_0)/B^2=0$. Karena $|x_0/A|\gt |y_0/B|$, kedua hubungan hanya dapat berlaku pada perpindahan nol. Maka tangen hiperbola juga hanya bertemu kurva di titik tangen. Hasil ini berlaku pada conic tertentu, tidak pada semua grafik.

### Interpolasi Hermite: nilai dan kemiringan sekaligus

Interpolasi berarti memasukkan nilai di antara data, dari Latin *interpolare*, mengubah atau menyisipkan. Interpolasi Hermite (nama matematikawan Charles Hermite) mencari polinomial yang memenuhi nilai dan turunan yang ditentukan pada titik-titik tertentu.

Diberikan $n$ titik real berbeda $a_1,\ldots,a_n$ serta target nilai $v_i$ dan kemiringan $s_i$. Kita membuktikan adanya **tepat satu polinomial berderajat paling tinggi $2n-1$** yang memenuhi

```math
P(a_i)=v_i,\qquad P'(a_i)=s_i\quad(1\le i\le n).
```

Batas derajat adalah "paling tinggi", bukan "tepat". Semua target nol, misalnya, menghasilkan polinomial nol; ketentuan tepat derajat $2n-1$ tidak selalu mungkin.

Bangun terlebih dahulu basis Lagrange:

```math
L_i(x)=\prod_{j\ne i}\frac{x-a_j}{a_i-a_j}.
```

Karena titik berbeda, penyebut tidak nol. Maka $L_i(a_i)=1$ dan $L_i(a_j)=0$ bagi $j\ne i$. Kuadrat $L_i^2$ memiliki akar setidaknya ganda pada semua titik selain $a_i$, jadi nilai dan turunannya nol di sana.

Definisikan dua polinomial basis Hermite:

```math
\begin{aligned}
H_i(x)&=(1-2L_i'(a_i)(x-a_i))L_i(x)^2,\\
K_i(x)&=(x-a_i)L_i(x)^2.
\end{aligned}
```

Keduanya berderajat paling tinggi $2n-1$. Pada $a_i$, $H_i(a_i)=1$ dan $K_i(a_i)=0$. Dengan aturan hasil kali, $H_i'(a_i)=-2L_i'(a_i)+2L_i'(a_i)=0$, sedangkan $K_i'(a_i)=1$. Pada titik lain, faktor kuadrat memastikan nilai dan turunan keduanya nol.

Maka

```math
P(x)=\sum_{i=1}^n(v_iH_i(x)+s_iK_i(x))
```

memenuhi semua data. Untuk ketunggalan, andaikan $P$ dan $Q$ dua polinomial dengan data yang sama dan derajat maksimal $2n-1$. Selisihnya $P-Q$ mempunyai faktor $\prod_i(x-a_i)^2$ berderajat $2n$ bila bukan nol. Ini bertentangan dengan batas derajat, sehingga $P-Q=0$.

Contoh dua titik: $P(0)=1$, $P'(0)=2$, $P(1)=4$, $P'(1)=-1$. Bentuk kubik $P(x)=1+2x+bx^2+cx^3$. Data di 1 mengharuskan $b+c=1$ dan $2b+3c=-3$. Eliminasi menghasilkan $c=-5,b=6$.

Jadi $P(x)=1+2x+6x^2-5x^3$. Substitusi langsung ke empat data memverifikasinya. Suatu kurva polinomial dapat memenuhi posisi dan kemiringan target di ujung tanpa harus mengetahui bentuk di antara ujung terlebih dahulu.

### Akar di antara akar polinomial

Misalkan $a\lt b$ adalah dua akar berturutan polinomial $P$ (tidak ada akar lain di $(a,b)$). Tulis $P=(x-a)^m(x-b)^nQ(x)$ dengan $m,n\ge1$ dan $Q$ tidak nol pada $[a,b]$. Karena kontinu dan tanpa akar, $Q(a),Q(b)$ bertanda sama.

Turunkan dan faktorkan:

```math
P'(x)=(x-a)^{m-1}(x-b)^{n-1}H(x),
```

dengan

```math
H(x)=[m(x-b)+n(x-a)]Q(x)+(x-a)(x-b)Q'(x).
```

Di $a$, $H(a)=m(a-b)Q(a)$; di $b$, $H(b)=n(b-a)Q(b)$. Karena $a-b\lt 0\lt b-a$, nilainya bertanda berlawanan. Teorema nilai antara memberi $c\in(a,b)$ dengan $H(c)=0$. Maka $P'(c)=0$.

Bukti ini berlaku untuk akar sederhana maupun berulang. Dengan demikian antara setiap dua akar berbeda yang berurutan terdapat akar turunan. Ini pratinjau teorema Rolle yang lebih umum; kita belum memakai Rolle untuk membuktikannya.

Konstruksi jumlah akar turunan: untuk polinomial $P$ derajat $n\ge1$, kita dapat memilih terlebih dahulu polinomial $Q$ berderajat $n-1$ dengan jumlah akar real yang diinginkan, lalu mencari polinomial $P$ dengan $P'=Q$ dengan menaikkan pangkat masing-masing suku dan membagi oleh pangkat baru. Misalnya $Q$ punya $k$ akar sederhana yang ditentukan bila $n-1-k$ genap, melalui

```math
Q(x)=\left(\prod_{i=1}^k(x-i)\right)(x^2+1)^{(n-1-k)/2}.
```

Syarat $0\le k\le n-1$ dan $n-k$ ganjil membuat pangkat bulat tidak negatif. Faktor $x^2+1$ tidak mempunyai akar real. Untuk kasus $k=n-1$, pangkat terakhir nol; untuk $k=0$ dan $n$ ganjil, tidak ada akar. Untuk $n$ genap, contoh dengan $k=1$ selalu tersedia. Itu membuktikan keluarga konstruksi, bukan seluruh klasifikasi kemungkinan dengan akar berulang.

Prinsip menaikkan pangkat memberi pula antiturunan polinomial (fungsi yang turunannya diketahui), sedangkan $x^{-m}$ untuk bulat $m\ge2$ mempunyai antiturunan $x^{1-m}/(1-m)$ pada domain $x\ne0$. Tidak ada jumlah hingga pangkat bulat yang turunannya $1/x$, karena turunan suku berpangkat nol adalah nol, dan pangkat yang lain tidak menghasilkan $x^{-1}$. Kesetaraan jumlah hingga berbeda pangkat dapat diperiksa dengan mengalikan suatu pangkat $x$ dan memakai ketunggalan koefisien polinomial. Antiturunan umum dan fungsi logaritma akan dibahas sesudahnya.

**Rujukan:** R4, Bab 9 soal 1–2, 20 hlm. 163–166; Bab 10 soal 13–14, 22–27 hlm. 183–186. Hermite menggunakan konstruksi berderajat **paling tinggi** agar pernyataan tepat untuk semua data.

## 5.1 B.4 — Kegagalan konvers aturan dan orde regularitas

### Komposisi mulus dengan faktor tidak mulus

Aturan rantai menyatakan kondisi cukup, bukan kebalikan. Ambil $F(u)=\sqrt[3]{u}$ dan $G(x)=x^3$. Fungsi $G$ terdiferensiasi di semua titik dan memetakan $\mathbb R$ pada $\mathbb R$. Komposisi $(F\circ G)(x)=x$ mulus di semua titik.

Tetapi $F$ tidak mempunyai turunan hingga di nol, karena hasil bagi $h^{1/3}/h=|h|^{-2/3}$ menuju tak hingga. Pada $x=0$, turunan $G$ nol, sehingga teorema rantai dengan faktor $F'$ tidak memberikan sebuah formula; komposisi justru terdiferensiasi secara langsung.

Contoh lain: $G(x)=|x|$, $F(u)=u^2$, menghasilkan $F\circ G=x^2$. Kali ini faktor dalam yang tidak terdiferensiasi di nol. Jadi keberadaan turunan komposisi tidak memaksa kedua faktor terdiferensiasi.

Jika $G$ mempunyai invers lokal yang terdiferensiasi di $G(a)$, kita dapat menulis $F=(F\circ G)\circ G^{-1}$ dekat $G(a)$. Kini aturan rantai memang menjamin diferensiabilitas $F$ jika komposisi terdiferensiasi di $a$. Syarat tambahan lazim yang menjamin situasi itu ialah $G$ kontinu bijektif secara lokal pada interval dan $G'(a)\ne0$, bersama teorema turunan invers (CI06). Jangan memakai syarat nonnol saja tanpa memastikan cabang invers lokal tersedia pada ruang yang sedang digunakan.

### Faktor penghilang

Jika $f(x)=xg(x)$ dan $g$ kontinu di nol, maka $f(0)=0$ dan hasil bagi selisih $f(h)/h=g(h)\to g(0)$. Jadi $f'(0)=g(0)$, meskipun $g'$ tidak diketahui.

Sebaliknya, jika $f(0)=0$ dan $f'(0)$ ada, definisikan $g(x)=f(x)/x$ untuk $x\ne0$ serta $g(0)=f'(0)$. Maka $g$ kontinu di nol dan $f=xg$. Ini adalah bentuk ulang definisi turunan.

Untuk fungsi pengali yang berosilasi, misalkan $g(0)=g'(0)=0$ dan $f(x)=g(x)\sin(3/x)$ untuk $x\ne0$, $f(0)=0$. Karena $|f(h)/h|\le|g(h)/h|\to0$, diperoleh $f'(0)=0$. Tidak diperlukan limit sinus yang berosilasi.

### Orde regularitas

*Regularitas* berasal dari Latin *regularis*, menurut aturan. Dalam analisis, regularitas fungsi menunjukkan tingkat keberadaan dan kontinuitas turunannya. Notasi $C^k$ berarti fungsi mempunyai turunan sampai orde $k$ yang kontinu pada domain yang diperiksa. $C^0$ berarti kontinu; $C^\infty$ berarti semua orde turunan ada dan kontinu.

Fungsi yang terdiferensiasi $k$ kali belum tentu termasuk $C^k$. Turunan berorde $k$ dapat ada tetapi diskontinu.

Contoh pertama:

```math
f(x)=
\begin{cases}
x^2\sin(1/x),&x\ne0,\\
0,&x=0.
\end{cases}
```

Karena $|f(h)/h|\le|h|$, $f'(0)=0$. Pada $x\ne0$,

```math
f'(x)=2x\sin(1/x)-\cos(1/x).
```

Suku pertama menuju nol, suku kedua tidak berlimit. Jadi $f$ terdiferensiasi di seluruh garis, tetapi tidak $C^1$ di nol.

Jika kita mengganti $x^2$ dengan $x^3$, turunan di luar nol menjadi $3x^2\sin(1/x)-x\cos(1/x)$ dan menuju nol. Turunan di nol tetap nol, sehingga $C^1$. Namun hasil bagi selisih bagi turunan adalah $3h\sin(1/h)-\cos(1/h)$, tidak berlimit. Jadi turunan kedua di nol tidak ada.

Jika kita mengganti $x^2$ dengan $x^4$, turunan pertama di luar nol ialah $4x^3\sin(1/x)-x^2\cos(1/x)$. Turunan kedua di nol ada dan nol karena hasil bagi pertama tersebut dengan $h$ menuju nol. Di luar nol,

```math
f''(x)=12x^2\sin(1/x)-6x\cos(1/x)-\sin(1/x).
```

Suku terakhir berosilasi. Fungsi terdiferensiasi dua kali namun tidak $C^2$ di nol.

### Bukti pola osilasi umum

Untuk bilangan bulat $p\gt 0$, definisikan $F_p(x)=x^p\sin(1/x)$ saat $x\ne0$, dan $F_p(0)=0$.

Di luar nol, setelah $k$ kali diferensiasi, setiap suku memiliki bentuk $c x^{p-k-j}T(1/x)$, dengan $0\le j\le k$ dan $T$ salah satu sinus atau kosinus. Turunan dari faktor pangkat menurunkan pangkat satu; turunan faktor trig menurunkan pangkat dua serta mengganti sinus/kosinus dengan tanda tertentu. Ini membuktikan bentuk suku melalui induksi. Koefisien beberapa suku dapat nol; tetapi suku dengan pangkat terkecil $p-2k$ hanya terjadi jika pada setiap langkah kita menurunkan faktor trig. Koefisiennya selalu $\pm1$.

Untuk $|x|\le1$ semua suku lain dapat dibatasi oleh konstanta dikali $|x|^{p-2k+1}$.

Sekarang ambil $p=2n$, $n\ge1$. Pada orde $k=1,\ldots,n$, jika turunan orde $k-1$ di nol telah ada dan nol, hasil bagi selisih untuk turunan berikutnya dibatasi oleh konstanta kali $|h|^{p-2(k-1)-1}=|h|^{p-2k+1}$. Pangkat ini positif untuk $k\le n$, jadi limitnya nol. Dengan induksi semua turunan hingga orde $n$ ada di nol dan bernilai nol.

Pada orde $n$ di luar nol, suku utama adalah $\pm T(1/x)$ berpangkat nol, dan suku lain menuju nol. Pilih dua barisan $x$ menuju nol yang membuat $T(1/x)$ masing-masing 1 dan −1; limit turunan orde $n$ tidak ada. Jadi $F_{2n}$ bukan $C^n$ di nol.

Jika $p=2n+1$, argumentasi yang sama memberi semua turunan hingga orde $n$ di nol bernilai nol. Pada orde $n$ di luar nol, suku utama $\pm xT(1/x)$ dan semua suku lain mempunyai pangkat sedikitnya dua. Karena itu turunan orde $n$ kontinu di nol. Tetapi hasil bagi selisih turunan orde $n$ dengan $h$ berisi $\pm T(1/h)$ ditambah suku yang menuju nol. Ini tidak mempunyai limit. Jadi $F_{2n+1}$ adalah $C^n$ tetapi tidak mempunyai turunan orde $n+1$ di nol.

### Sambungan dengan daya berbeda

Definisikan $P_n(x)=0$ untuk $x\lt 0$ dan $P_n(x)=x^n$ untuk $x\ge0$, $n\ge1$. Untuk orde $k\lt n$, turunan bagian kanan berupa $n!x^{n-k}/(n-k)!$ dan menuju nol di titik sambung; bagian kiri nol.

Kita buktikan keberadaan turunan di nol secara induksi: bila turunan orde $k-1$ di nol adalah nol, hasil bagi kanan merupakan koefisien kali $h^{n-k}$ yang menuju nol untuk $k\lt n$; kiri nol. Jadi semua turunan orde $\lt n$ ada dan kontinu. Pada orde $n$, hasil bagi kanan adalah $n!$, kiri nol. Turunan itu tidak ada. Maka $P_n\in C^{n-1}$ tetapi tidak terdiferensiasi $n$ kali di nol.

Begitu juga $|x|^3$ mempunyai turunan pertama $3x|x|$ dan kedua $6|x|$. Turunan ketiga di nol tidak ada. Fungsi ini $C^2$.

**Rujukan:** R4, Bab 9 hlm. 157–167 (khususnya soal 13, 15–16, 28–29), Bab 10 hlm. 178–186 (eksperimen osilasi; soal 10–11, 17, 21, 28–29, 33–34), Bab 12 soal 10 hlm. 240 (syarat invers tambahan).


## Latihan bertingkat


### A — Orde tinggi, rantai dan laju terkait

1. Jika $f(x)=x^4-3x$, bedakan $f'(x^2)$ dengan turunan $f(x^2)$.
2. Hitung tiga turunan pertama $5x^4-2x^2+7$.
3. Hitung turunan orde 6 dari $3x^8-7x^5$.
4. Turunkan orde 4 dari $(x-2)^{-3}$ dan sebutkan domain.
5. Cari turunan orde $n$ dari $1/(x^2-9)$.
6. Untuk $(1+2x)^7$, hitung koefisien $x^4$ dengan turunan di nol.
7. Jika $f$ genap dan mempunyai turunan sampai orde tiga, bagaimana paritas $f^{(3)}$?
8. Jika $f$ periodik dengan periode $T$ dan terdiferensiasi dua kali, buktikan $T$ merupakan periode $f''$.
9. Gunakan rumus Leibniz untuk menghitung $(x^2\sin x)^{(3)}$.
10. Hitung turunan orde empat $x^2/(x+2)$ dengan pembagian dahulu dan periksa Leibniz.
11. Jika $f'(2)=3$, $f''(2)=7$, $g(0)=2$, $g'(0)=4$, $g''(0)=-5$, hitung $(f\circ g)''(0)$.
12. Jika $f^{(3)}(2)=2$ dan data sebelumnya tetap, serta $g^{(3)}(0)=1$, hitung $(f\circ g)^{(3)}(0)$.
13. Turunkan $\sqrt{1+(x^2+3x)^6}$ pada seluruh garis.
14. Cari turunan $(3x+\sqrt{1+x^2})^4$.
15. Radius bola 2 cm dengan laju 3 cm/s. Hitung laju volumenya.
16. Luas cincin konsentris tetap. Luas luar bertambah $20\pi$ cm²/s, radius kecil 5 cm. Hitung $r'$ dan laju keliling kecil.

### B — Domain dan sambungan

17. Cari domain dan turunan $(x^2-16)/(x-4)$.
18. Cari fungsi perluasan yang membuat contoh sebelumnya terdiferensiasi di 4.
19. Bandingkan diferensiabilitas $\sqrt{x^6}$ dan $\sqrt{x^2}$ di nol.
20. Cari turunan dan periksa ujung domain $\sqrt{16-x^2}$.
21. Jika $f(a)=0$ dan $f'(a)=-4$, apakah $|f|$ terdiferensiasi?
22. Jika $f(a)=g(a)$ dan $f'(a)=g'(a)=7$, cari turunan maksimum keduanya.
23. Tentukan $m,n$ agar $F(x)=x^3$ untuk $x\le1$ dan $m(x-1)+n$ untuk $x\gt 1$ terdiferensiasi di 1.
24. Periksa turunan kedua fungsi soal 23 di 1.
25. Jika $fg$ dan $f$ terdiferensiasi dengan $f(a)=2$, buktikan $g$ terdiferensiasi.
26. Jika $f\gt 0$, $(f')^2=f+9/f$, dan $f$ terdiferensiasi dua kali, hitung $f''$.

### C — Polinomial dan data Hermite

27. Cari multiplisitas akar $3,-2$ dari $P=(x-3)^5(x+2)^2$.
28. Untuk $P=(x+2)^3(x-4)^2$, hitung $P^{(3)}(-2)$.
29. Kapan $2x^2+bx+8$ punya akar berulang?
30. Cari sisa tangen $P=x^4$ di $a=1$ dan faktorkan.
31. Tentukan titik potong lain garis tangen $1/x^2$ pada $a=4$.
32. Cari tangen elips $x^2/9+y^2/4=1$ di $(0,2)$.
33. Cari polinomial derajat paling tinggi tiga dengan $P(0)=2$, $P'(0)=0$, $P(1)=1$, $P'(1)=3$.
34. Mengapa dua polinomial derajat paling tinggi lima yang setuju nilai dan turunan di tiga titik harus identik?
35. Bangun polinomial derajat lima dengan turunan nol tepat di dua titik real.

### D — Regularitas dan argumen balik

36. Beri faktor $xg(x)$ yang terdiferensiasi di 0 meski $g$ hanya kontinu di 0.
37. Jika $f(0)=0,f'(0)=6$, isi fungsi $f(x)/x$ di 0 agar kontinu.
38. Cari pasangan komposisi terdiferensiasi yang faktor luar tidak terdiferensiasi di titik relevan.
39. Tentukan regularitas $x^5\sin(1/x)$ dengan pengisian nol di pusat.
40. Tentukan regularitas $x^6\sin(1/x)$ dengan pengisian nol.
41. Fungsi $P(x)=0$ untuk $x\lt 0$ dan $x^5$ untuk $x\ge0$. Tentukan orde tertinggi kontinuitas turunan dan apakah turunan kelima ada di nol.
42. Jika $q(0)=q'(0)=0$, buktikan $f(x)=q(x)\cos(2/x)$, $f(0)=0$, terdiferensiasi di nol.
43. Jelaskan mengapa $f(x)=|x|^{3/2}$ terdiferensiasi di nol tetapi sisa tangen dibagi $x^2$ tidak terbatas.
44. Cari antiturunan polinomial dari $4x^3-6x+8$ dan semua contoh yang berbeda konstanta.
45. Buktikan tidak ada fungsi Laurent hingga (jumlah hingga pangkat bulat) yang berturunan $1/x$ pada $x\gt 0$.

## Kunci dan pembahasan latihan

1. $f'(x^2)=4x^6-3$. Turunan komposisi $8x^7-6x$.

2. $20x^3-4x$, $60x^2-4$, $120x$.

3. $3\cdot8!/2!\,x^2=60480x^2$; suku derajat lima lenyap.

4. $3\cdot4\cdot5\cdot6/(x-2)^7=360/(x-2)^7$, domain $x\ne2$.

5. Uraikan $1/6[(x-3)^{-1}-(x+3)^{-1}]$, maka $(-1)^nn!/6[(x-3)^{-n-1}-(x+3)^{-n-1}]$, domain $x\ne\pm3$.

6. Turunan orde empat pada nol $7\cdot6\cdot5\cdot4\cdot2^4$. Bagi $4!$ menghasilkan $560$.

7. Ganjil; paritas berganti pada setiap turunan.

8. Turunkan $f(x+T)=f(x)$ dua kali. Karena turunan variabel dalam adalah 1, diperoleh $f''(x+T)=f''(x)$.

9. $-x^2\cos x-6x\sin x+6\cos x$, dengan koefisien 1,3,3,1 dan turunan ketiga $x^2$ nol.

10. Fungsi $x-2+4/(x+2)$, jadi $96/(x+2)^5$. Leibniz memberi $24x^2/(x+2)^5-48x/(x+2)^4+24/(x+2)^3$, yang menyederhana menjadi hasil sama.

11. $7\cdot16+3(-5)=97$.

12. $2\cdot64+3\cdot7\cdot4(-5)+3=128-420+3=-289$.

13. $3(x^2+3x)^5(2x+3)/\sqrt{1+(x^2+3x)^6}$.

14. $4(3x+\sqrt{1+x^2})^3(3+x/\sqrt{1+x^2})$.

15. $4\pi\cdot2^2\cdot3=48\pi$ cm³/s.

16. Luas kecil bertambah $20\pi$, jadi $2\pi\cdot5r'=20\pi$, $r'=2$ cm/s, keliling berubah $4\pi$ cm/s.

17. Domain $x\ne4$. Fungsi identik $x+4$ lokal pada domain, turunan 1. Tidak ada turunan fungsi asal di 4.

18. Isi $F(4)=8$. Maka $F(x)=x+4$ di seluruh garis dan $F'(4)=1$.

19. Yang pertama $|x|^3$, terdiferensiasi di nol dengan turunan nol. Yang kedua $|x|$, hasil bagi kanan dan kiri ±1, tidak terdiferensiasi.

20. Domain $[-4,4]$; pada interior $-x/\sqrt{16-x^2}$. Pada ujung kanan hasil bagi dari kiri menuju $-\infty$, pada ujung kiri hasil bagi dari kanan menuju $+\infty$; tak ada turunan satu sisi hingga.

21. Tidak. Hasil bagi kanan menuju 4, kiri menuju −4.

22. $f-g$ bernilai nol dan berturunan nol, maka $|f-g|$ berturunan nol. Turunan maksimum $(7+7)/2=7$.

23. Kontinuitas $n=1$, kemiringan kiri 3 sehingga $m=3$.

24. Turunan pertama kiri $3x^2$, kanan 3. Hasil bagi turunan dari kiri menuju 6, kanan nol. Tidak ada turunan kedua.

25. Kontinuitas $f$ menjamin tidak nol lokal. Terapkan aturan hasil bagi $g=(fg)/f$.

26. Ruas kanan positif, jadi $f'\ne0$. Diferensiasi $2f'f''=(1-9/f^2)f'$ dan bagi, menghasilkan $f''=1/2-9/(2f^2)$.

27. Pada $P$, 5 dan 2. Pada $P'$, 4 dan 1.

28. $3!\cdot(-6)^2=216$.

29. $b^2-4\cdot2\cdot8=0$, sehingga $b=\pm8$; akar berturut-turut $-2$ bila $b=8$ atau 2 bila $b=-8$.

30. $T=1+4(x-1)=4x-3$; $P-T=x^4-4x+3=(x-1)^2(x^2+2x+3)$.

31. Berdasarkan persamaan faktor $(x-a)^2(2x+a)=0$, titik lain memiliki $x=-2$, $y=1/4$.

32. Persamaan tangen $y/2=1$, yaitu $y=2$. Substitusi ke elips memberi $x=0$.

33. $P=2+bx^2+cx^3$, $b+c=-1$, $2b+3c=3$; $c=5,b=-6$. Jadi $2-6x^2+5x^3$.

34. Selisih mempunyai enam faktor linear terhitung dengan multiplisitas. Jika bukan nol, derajat sedikitnya enam, kontradiksi.

35. $Q(x)=(x-1)(x-2)(x^2+1)=x^4-3x^3+3x^2-3x+2$. Pilih $P=x^5/5-3x^4/4+x^3-3x^2/2+2x$; $P'=Q$ hanya berakar 1 dan 2.

36. $g(x)=|x|$, $f=x|x|$. Dari faktor penghilang, $f'(0)=g(0)=0$.

37. Definisikan nilainya 6 di 0; limit hasil bagi selisih adalah 6.

38. $F(u)=\sqrt[3]{u}$, $G=x^3$; komposisi $x$, faktor luar tidak terdiferensiasi di 0.

39. Karena $5=2\cdot2+1$, ia $C^2$ di seluruh garis tetapi turunan ketiga di nol tidak ada.

40. Karena $6=2\cdot3$, turunan sampai orde tiga ada, tetapi yang ketiga diskontinu di nol. Fungsi $C^2$ tetapi bukan $C^3$.

41. $C^4$. Hasil bagi bagi turunan kelima di nol dari kanan 120 dan kiri nol, sehingga tidak ada.

42. $|f(h)/h|\le|q(h)/h|\to0$; turunan nol.

43. Hasil bagi $|h|^{3/2}/h$ bernilai $\pm\sqrt{|h|}\to0$; tangen nol. Sisa dibagi kuadrat bernilai $1/\sqrt{|h|}\to\infty$.

44. $P=x^4-3x^2+8x+C$ untuk setiap konstanta real $C$; turunannya selalu yang diminta.

45. Turunan suku $cx^k$ adalah $ckx^{k-1}$. Pangkat −1 hanya bisa berasal dari $k=0$ tetapi koefisiennya nol. Semua suku berbeda pangkat independen, karena mengalikan pangkat yang sesuai menghasilkan identitas polinomial. Jadi koefisien $1/x$ mustahil 1.


## Catatan sumber

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 9 hlm. 157–167 serta Bab 10 hlm. 168–187. Bagian ini khususnya mengembangkan soal 10–18, 20–34 Bab 10 dan soal tentang orde tinggi, akar, garis tangen, serta sambungan Bab 9. Soal Schwarzian 19 Bab 10 dan 13 Bab 12 dilanjutkan pada bagian D.
- R3, Silvanus P. Thompson, *Calculus Made Easy*, revisi Martin Gardner, Bab V–IX hlm. 59–102, terutama turunan berulang, diferensiasi waktu, serta aturan rantai dan fungsi bertingkat. Aplikasi dinamika lengkap dan optimisasi memiliki bab tersendiri.
- R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, VIII §3 hlm. 427–433: teknik diferensiasi, binomial melalui turunan berulang, komposisi dan contoh yang relevan. Turunan invers/trig khusus dan optimisasi dibahas lanjut pada CI06–CI08.
