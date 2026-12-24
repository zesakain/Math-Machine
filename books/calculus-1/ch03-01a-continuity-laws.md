# Bab CI 3.1 A — Kontinuitas sebagai hukum lokal

Pada Precalculus kita telah mengenal limit fungsi dan kontinuitas. Sekarang kita memakai keduanya sebagai alat pembuktian. Tujuan bab ini bukan mengulang cara membaca grafik. Tujuan kita ialah mengetahui **mengapa** suatu fungsi tetap kontinu setelah dibangun dari fungsi lain, bagaimana menemukan lingkungan yang aman, dan kapan lubang pada domain dapat diisi.

Kita akan menggunakan hasil bab limit sebelumnya: hukum jumlah dan produk, estimasi resiprokal ketika penyebut tidak mendekati nol, limit satu sisi, dan definisi limit relatif terhadap domain.

## 1. Definisi lokal dan bukti kontinuitas yang dapat diperiksa

### 1.1 Tiga pertanyaan yang berbeda

Misalkan $f:D\to\mathbb R$ dan $a$ adalah titik yang sedang diperiksa.

1. Apakah $a\in D$? Jika tidak, fungsi tidak mempunyai nilai $f(a)$.
2. Bila $a$ adalah titik akumulasi dari $D$, apakah nilai $f(x)$ mendekati suatu bilangan ketika $x$ mendekati $a$ di dalam $D$, tetapi tidak sama dengan $a$?
3. Apakah bilangan tersebut sama dengan $f(a)$?

Ketiga pertanyaan harus dibedakan. Sebagai contoh, fungsi yang hanya diberikan oleh

```math
f(x)=\frac{x^2-9}{x-3},\qquad x\ne3
```

mempunyai limit $6$ di $3$. Namun ia tidak mempunyai nilai di $3$. Fungsi itu kontinu pada domain aslinya $\mathbb R\setminus\{3\}$; ia tidak disebut kontinu **di** $3$ karena $3$ bukan anggota domain.

Untuk menghindari kesulitan dengan titik terisolasi, kita memakai definisi berikut.

**Definisi.** Fungsi $f:D\to\mathbb R$ disebut kontinu di $a\in D$ relatif terhadap $D$ jika

```math
\forall\varepsilon>0\quad\exists\delta>0\quad
\forall x\in D:\quad
|x-a|<\delta\Longrightarrow |f(x)-f(a)|<\varepsilon.
```

Kita tidak mengharuskan $0<|x-a|$. Jika $x=a$, selisih keluaran adalah nol dan syarat otomatis dipenuhi.

- **Kontinuitas** berakar pada Latin *continuus*, bersambung atau tidak terputus.
- **Lokal** berasal dari Latin *locus*, tempat. Sifat lokal adalah sifat yang ditentukan oleh keadaan dalam lingkungan suatu titik.
- **Relatif terhadap domain** berarti hanya masukan yang memang diizinkan oleh definisi fungsi yang diperiksa.

Secara epistemologis, ukuran toleransi keluaran diberikan terlebih dahulu. Setelah itu baru kita mencari toleransi masukan. Satu nilai $\delta$ tidak wajib bekerja untuk seluruh $\varepsilon$ sekaligus.

Jika $a$ merupakan titik akumulasi dari $D$, definisi itu setara dengan

```math
\lim_{\substack{x\to a\\x\in D}}f(x)=f(a).
```

**Mengapa?** Definisi limit mengharuskan pertidaksamaan bagi $x\ne a$. Kontinuitas juga memasukkan $x=a$, tetapi pada titik tersebut pertidaksamaan tambahan selalu benar. Sebaliknya, jika pertidaksamaan kontinuitas berlaku, ia tentu tetap berlaku saat $x\ne a$.

### 1.2 Titik ujung dan titik terisolasi

Pada $D=[2,7]$, kontinuitas di $2$ hanya memeriksa masukan dari kanan. Di $7$ hanya dari kiri.

Pada $D=\{-2\}\cup[0,1]$, titik $-2$ terisolasi. Ambil sembarang nilai $f(-2)$ yang berhingga. Jika kita memilih $\delta=1$, hanya $x=-2$ yang dapat memenuhi syarat $x\in D$ dan $|x+2|<1$.

Akibatnya:

```math
|f(x)-f(-2)|=0<\varepsilon.
```

Fungsi itu kontinu di $-2$, apa pun perilakunya di $[0,1]$.

Tidak sah menetapkan suatu limit berlubang yang unik di $-2$ hanya berdasarkan definisi limit dengan syarat $0<|x+2|<\delta$. Tidak ada masukan yang diperiksa dalam lingkungan cukup kecil. Inilah alasan kita menambahkan syarat titik akumulasi ketika membicarakan keunikan limit.

### 1.3 Cara membaca bukti dengan toleransi

Buktikan bahwa $f(x)=3x-7$ kontinu di $a=4$.

Mula-mula cari besar selisih keluarannya:

```math
|f(x)-f(4)|=|3x-12|=3|x-4|.
```

Untuk menjadikan ruas kanan lebih kecil dari $\varepsilon$, cukup meminta

```math
|x-4|<\frac{\varepsilon}{3}.
```

Pilih $\delta=\varepsilon/3$. Untuk setiap $x$ dalam lingkungan tersebut,

```math
|f(x)-f(4)|<3\frac{\varepsilon}{3}=\varepsilon.
```

Bukti selesai. Perhatikan bahwa argumen berlaku untuk sembarang $\varepsilon>0$, bukan hanya contoh $\varepsilon=0{,}01$.

Untuk $f(x)=x^2$ di $a=-2$, selisihnya adalah

```math
|x^2-4|=|x+2||x-2|.
```

Kita mengendalikan faktor kedua terlebih dahulu. Jika $|x+2|<1$, maka $|x-2|<5$. Sekarang cukup memilih

```math
\delta=\min\left\{1,\frac{\varepsilon}{5}\right\}.
```

Bila $|x+2|<\delta$, hasil kali tadi kurang dari $5\delta\le\varepsilon$.

Tidak setiap fungsi membutuhkan dua pembatas seperti ini. Faktor tambahan muncul karena koefisien perubahan keluaran tidak konstan. Metode tersebut adalah cara menemukan lingkungan tempat koefisien itu terkendali.

### 1.4 Uji dengan barisan

Untuk fungsi real pada suatu domain $D$, terdapat kriteria yang setara:

```math
f\text{ kontinu di }a
\iff
\left[
x_n\in D,\ x_n\to a
\ \Longrightarrow\
f(x_n)\to f(a)
\right].
```

**Arah pertama.** Untuk suatu $\varepsilon>0$, gunakan kontinuitas guna memperoleh $\delta>0$. Karena $x_n\to a$, semua $x_n$ yang indeksnya cukup besar berada dalam lingkungan tersebut. Maka $|f(x_n)-f(a)|<\varepsilon$.

**Arah balik.** Andaikan $f$ tidak kontinu di $a$. Penyangkalan definisinya adalah

```math
\exists\varepsilon_0>0\quad\forall\delta>0
\quad\exists x\in D:
|x-a|<\delta,\quad |f(x)-f(a)|\ge\varepsilon_0.
```

Untuk setiap bilangan asli $n$, pilih $x_n$ yang memenuhi penyangkalan dengan $\delta=1/n$. Kita mendapatkan $x_n\to a$, tetapi $f(x_n)$ tidak menuju $f(a)$. Ini bertentangan dengan kriteria barisan.

Jadi keduanya setara. Kriteria barisan sangat berguna untuk menunjukkan kegagalan; satu barisan saksi yang benar sudah cukup. Sebaliknya, memeriksa beberapa barisan yang berhasil tidak membuktikan kontinuitas.

Penyangkalan kontinuitas juga memberi informasi tentang arah penyimpangan. Dari $|f(x_n)-f(a)|\ge\varepsilon_0$, setiap indeks memenuhi salah satu dari dua kondisi: $f(x_n)\le f(a)-\varepsilon_0$ atau $f(x_n)\ge f(a)+\varepsilon_0$. Paling sedikit satu keadaan terjadi pada tak berhingga banyak indeks, sehingga kita bisa mengambil subbarisan yang seluruh penyimpangannya menuju sisi yang sama. Ini tidak berarti kedua arah harus terjadi. Lompatan satu sisi sudah dapat menggagalkan kontinuitas.

## 2. Hukum aljabar dan komposisi kontinu

### 2.1 Fungsi lokal terbatas sebelum membentuk produk

Misalkan $f$ kontinu di $a$. Ambil $\varepsilon=1$. Ada suatu $\delta_0>0$ sehingga

```math
|f(x)-f(a)|<1
\qquad (x\in D,\ |x-a|<\delta_0).
```

Pertidaksamaan segitiga memberikan

```math
|f(x)|\le|f(x)-f(a)|+|f(a)|<1+|f(a)|.
```

Dengan demikian $f$ terbatas dalam lingkungan cukup kecil. Ia tidak wajib terbatas pada seluruh domain. Sebagai contoh, $x^2$ kontinu pada $\mathbb R$ tetapi tidak terbatas di sana.

Bila suatu fungsi $f$ kontinu di $a$, untuk setiap $\varepsilon>0$ terdapat juga lingkungan tempat **dua** nilai fungsi mana pun saling berdekatan:

```math
|x-a|<\delta,\quad |y-a|<\delta
\ \Longrightarrow\
|f(x)-f(y)|<\varepsilon.
```

Pilih lingkungan bagi toleransi $\varepsilon/2$, lalu gunakan

```math
|f(x)-f(y)|
\le |f(x)-f(a)|+|f(y)-f(a)|<\varepsilon.
```

Ini bukan kontinuitas seragam pada domain. Lingkungan masih berpusat di satu titik $a$.

### 2.2 Jumlah, selisih, dan kelipatan

Jika $f$ dan $g$ kontinu di $a$ pada suatu domain bersama $D$, maka $f+g$, $f-g$, dan $cf$ untuk konstanta real $c$ kontinu di $a$.

Sebagai bukti jumlah, pilih $\delta_f$ dan $\delta_g$ masing-masing bagi toleransi $\varepsilon/2$. Ambil $\delta$ terkecil di antara keduanya. Untuk $|x-a|<\delta$,

```math
\begin{aligned}
|(f+g)(x)-(f+g)(a)|
&=|f(x)-f(a)+g(x)-g(a)|\\
&\le |f(x)-f(a)|+|g(x)-g(a)|\\
&<\varepsilon.
\end{aligned}
```

Untuk selisih, gunakan bentuk yang sama. Untuk kelipatan $c\ne0$, pilih toleransi $\varepsilon/|c|$ bagi $f$. Jika $c=0$, fungsinya konstan nol.

### 2.3 Produk

Kita tidak boleh menganggap $f(x)$ dan $g(x)$ sebagai konstanta. Gunakan identitas aljabar berikut:

```math
f(x)g(x)-f(a)g(a)
=f(x)[g(x)-g(a)]+g(a)[f(x)-f(a)].
```

Dari kontinuitas $f$, ada $\delta_0$ sehingga $|f(x)|<M=1+|f(a)|$ pada lingkungan tersebut.

Untuk sembarang $\varepsilon>0$, pilih $\delta_g$ bagi toleransi $\varepsilon/(2M)$, dan $\delta_f$ bagi toleransi

```math
\frac{\varepsilon}{2(1+|g(a)|)}.
```

Ambil $\delta=\min\{\delta_0,\delta_f,\delta_g\}$. Lalu

```math
\begin{aligned}
|f(x)g(x)-f(a)g(a)|
&\le M|g(x)-g(a)|+|g(a)||f(x)-f(a)|\\
&<\frac{\varepsilon}{2}
 +\frac{|g(a)|\varepsilon}{2(1+|g(a)|)}
\le\varepsilon.
\end{aligned}
```

Jadi produk kontinu. Hasil ini juga dapat diperoleh langsung dari hukum limit, jika titik yang diperiksa adalah titik akumulasi.

Dengan pengulangan perkalian dan penjumlahan, setiap polinomial real kontinu pada seluruh $\mathbb R$.

### 2.4 Penyebut tidak boleh mendekati nol

Jika $g$ kontinu di $a$ dan $g(a)\ne0$, gunakan toleransi $|g(a)|/2$. Dalam lingkungan yang dihasilkan,

```math
|g(x)|\ge |g(a)|-|g(x)-g(a)|>\frac{|g(a)|}{2}.
```

Maka $g(x)$ bukan nol dan

```math
\left|\frac1{g(x)}-\frac1{g(a)}\right|
=\frac{|g(x)-g(a)|}{|g(x)||g(a)|}
<\frac{2|g(x)-g(a)|}{|g(a)|^2}.
```

Dengan memilih lebih lanjut toleransi

```math
\frac{\varepsilon|g(a)|^2}{2}
```

bagi $g$, kita dapat memastikan bahwa selisih resiprokal kurang dari $\varepsilon$.

Kesimpulan: $1/g$ kontinu di $a$, dan $f/g$ kontinu di $a$ jika $f$ juga kontinu di sana.

Istilah **resiprokal**, dari Latin *reciprocus*, di sini merujuk pada pemetaan $u\mapsto1/u$. Sifat lokal penyebut jauh dari nol merupakan alasan pembagian aman. Hasil ini tidak mengizinkan membagi dengan fungsi yang bernilai nol di titik tersebut.

Sebagai contoh,

```math
r(x)=\frac{x^2+\sin x}{x^2-4}
```

kontinu pada $\mathbb R\setminus\{-2,2\}$. Dua titik yang dikeluarkan tidak boleh diselundupkan melalui hukum hasil bagi.

### 2.5 Komposisi dan pemilihan toleransi dari luar ke dalam

Jika $g:D\to E$ kontinu di $a\in D$ dan $f:E\to\mathbb R$ kontinu di $g(a)$, maka $f\circ g$ kontinu di $a$.

Bukti:

1. Kita ingin membuat $|f(g(x))-f(g(a))|<\varepsilon$.
2. Kontinuitas fungsi luar $f$ di $g(a)$ memberi $\eta>0$ sehingga untuk setiap $y\in E$, $|y-g(a)|<\eta$ mengakibatkan $|f(y)-f(g(a))|<\varepsilon$.
3. Gunakan $\eta$ sebagai toleransi keluaran fungsi dalam $g$. Kontinuitas $g$ di $a$ memberi $\delta>0$ sehingga $|x-a|<\delta$ mengakibatkan $|g(x)-g(a)|<\eta$.
4. Rangkaian kedua implikasi itu menyelesaikan bukti.

Kita bisa menggambar rantainya sebagai

```math
|x-a|<\delta
\Longrightarrow
|g(x)-g(a)|<\eta
\Longrightarrow
|f(g(x))-f(g(a))|<\varepsilon.
```

**Komposisi** berasal dari Latin *componere*, menyusun bersama. Prinsip pentingnya bukan sekadar mengganti huruf. Kita menyambungkan domain keluaran fungsi dalam ke domain masukan fungsi luar.

Contoh: $F(x)=\sqrt{2+\sin(x^2)}$ kontinu pada seluruh $\mathbb R$. Polinomial kontinu, sinus kontinu, dan $2+\sin(x^2)\ge1$, sehingga fungsi akar menerima seluruh keluaran tersebut.

Contoh lain:

```math
G(x)=\sqrt{x^2-9}.
```

Domain realnya $(-\infty,-3]\cup[3,\infty)$. Fungsi ini kontinu relatif terhadap domain itu. Titik ujung $-3$ dan $3$ diterima justru karena akar kontinu dari kanan di nol.

**Jangan menukar titik acuan.** Kontinuitas $f$ di $a$ tidak cukup jika $g(a)\ne a$. Misalkan $g(x)=x+4$ dan fungsi $f(y)$ mempunyai lompatan di $4$, tetapi kontinu di $0$. Meskipun $f$ kontinu di $0$, komposisi $f(g(x))$ dapat terputus di $x=0$.

### 2.6 Limit fungsi dalam, tidak harus kontinu pada titik

Bila $\lim_{x\to a}g(x)=\ell$ dan $f$ kontinu di $\ell$ relatif terhadap domain yang mencakup semua keluaran relevan $g(x)$, maka

```math
\lim_{x\to a}f(g(x))=f(\ell).
```

Urutan toleransinya sama dengan bukti komposisi. Tidak diperlukan nilai $g(a)$.

Jika $f$ tidak kontinu di $\ell$, kesimpulan dapat gagal. Ambil $g(x)=x^2$ dan

```math
f(y)=
\begin{cases}
8,&y=0,\\
0,&y\ne0.
\end{cases}
```

Untuk $x\ne0$, $f(g(x))=0$, maka limitnya nol. Tetapi $f(\lim_{x\to0}g(x))=f(0)=8$.

Perbedaan antara nilai khusus dan limit tidak dapat dihilangkan dengan notasi komposisi.

## 3. Tanda, nilai mutlak, dan dekomposisi

### 3.1 Teorema pelestarian tanda lokal

Jika $f$ kontinu di $a$ dan $f(a)>0$, maka $f$ positif pada lingkungan cukup kecil dari $a$ di dalam domain.

Buktinya: tetapkan $\varepsilon=f(a)/2$. Kontinuitas memberikan

```math
|f(x)-f(a)|<\frac{f(a)}2.
```

Dari sini,

```math
f(x)>f(a)-\frac{f(a)}2=\frac{f(a)}2>0.
```

Bila $f(a)<0$, terapkan hasil tersebut pada $-f$.

Syarat $f(a)\ne0$ penting. Fungsi $f(x)=x$ kontinu di nol, tetapi berubah tanda dalam setiap lingkungan dua sisi nol.

Sebagai penerapan, jika $h$ kontinu dan $h(a)>0$, akar $\sqrt{h(x)}$ benar-benar mempunyai domain yang mencakup lingkungan relatif cukup kecil. Jika $h(a)\ne0$, penyebut $h(x)$ juga aman di lingkungan tersebut.

Tetapi jika $h(a)=0$, kita tidak boleh menyimpulkan tanda di sekitar $a$. Contoh $h(x)=x^2$ dan $h(x)=-x^2$ memiliki nilai sama di nol, tetapi tanda di titik selain nol berlawanan.

### 3.2 Kontinuitas nilai mutlak

Pertidaksamaan segitiga terbalik menyatakan

```math
\bigl||u|-|v|\bigr|\le|u-v|.
```

Jika $f$ kontinu di $a$, maka

```math
\bigl||f(x)|-|f(a)|\bigr|\le|f(x)-f(a)|.
```

Satu pilihan $\delta$ bagi $f$ langsung bekerja bagi $|f|$.

Namun implikasi balik salah. Ambil $f(x)=1$ pada bilangan rasional dan $f(x)=-1$ pada bilangan irasional. Fungsi $|f|=1$ kontinu di mana-mana. Fungsi $f$ tidak kontinu di mana pun.

Nilai mutlak membuang informasi tanda. Oleh karena itu transformasi kontinu tidak harus mempertahankan semua diskontinuitas masukannya.

### 3.3 Bagian positif, negatif, maksimum, dan minimum

Untuk bilangan real $u,v$, identitas berikut dapat dibuktikan dengan membedakan kasus $u\ge v$ dan $u<v$:

```math
\max(u,v)=\frac{u+v+|u-v|}{2},
\qquad
\min(u,v)=\frac{u+v-|u-v|}{2}.
```

Jika $f$ dan $g$ kontinu, kedua fungsi maksimum dan minimum titik demi titik juga kontinu.

Kita dapat memecah fungsi real menjadi dua fungsi nonnegatif:

```math
f^+(x)=\max(f(x),0),\qquad
f^-(x)=\max(-f(x),0).
```

Dengan demikian,

```math
f=f^+-f^-,
\qquad
|f|=f^++f^-.
```

Keduanya kontinu jika $f$ kontinu. Kita menggunakan konvensi $f^-\ge0$; sebagian buku memakai istilah bagian negatif bagi $\min(f,0)$ yang bernilai nonpositif.

Contoh: $f(x)=x-2$. Maka $f^+(x)=0$ bila $x\le2$, dan $f^+(x)=x-2$ bila $x>2$. Nilai patahan di $2$ adalah nol dari kedua bagian.

Operasi pembatasan nilai, atau *clamp*, adalah penerapan maksimum dan minimum:

```math
C(x)=\min(5,\max(-1,x)).
```

Fungsi ini kontinu. Ia membatasi semua masukan agar keluarannya berada di antara $-1$ dan $5$. Kontinuitas tidak menentukan apakah grafiknya mempunyai sudut tajam; konsep turunan nanti membedakan hal tersebut.

### 3.4 Bagian genap dan ganjil

Misalkan $D$ simetris terhadap nol, artinya $x\in D$ mengakibatkan $-x\in D$. Jika $f:D\to\mathbb R$ kontinu, definisikan

```math
E(x)=\frac{f(x)+f(-x)}2,\qquad
O(x)=\frac{f(x)-f(-x)}2.
```

Jelas $E+O=f$. Dengan mengganti $x$ oleh $-x$, kita mendapatkan

```math
E(-x)=E(x),\qquad O(-x)=-O(x).
```

Jadi $E$ genap dan $O$ ganjil. Karena $x\mapsto -x$ kontinu, komposisi $f(-x)$ kontinu; hukum jumlah dan kelipatan memastikan $E,O$ kontinu.

Dekomposisi ini unik: bila $f=U+V$ dengan $U$ genap dan $V$ ganjil, maka $f(-x)=U(x)-V(x)$. Menjumlahkan dan mengurangkan kedua persamaan memaksa $U=E$ dan $V=O$.

### 3.5 Kontinuitas aditif di satu titik

Misalkan $A:\mathbb R\to\mathbb R$ memenuhi $A(x+y)=A(x)+A(y)$. Jika $A$ kontinu di nol, maka ia kontinu di setiap $a$ karena

```math
A(x)-A(a)=A(x-a).
```

Dari sifat aditif, $A(0)=0$. Ketika $x\to a$, $x-a\to0$, sehingga $A(x-a)\to0$.

Ini contoh keadaan khusus saat sifat lokal benar-benar berpindah ke seluruh domain. Bukan kontinuitas saja yang melakukannya, melainkan identitas aditif tambahan.

## 4. Memperluas domain dan menyambungkan bagian fungsi

### 4.1 Diskontinuitas terhapus

Jika $a$ adalah titik akumulasi dari domain dan limit berlubang $L$ berhingga ada, kita dapat menetapkan nilai baru $F(a)=L$, serta $F(x)=f(x)$ di titik lain.

Maka $F$ kontinu di $a$ karena limit berlubang tetap $L$, dan nilai yang baru juga $L$. Jika $f(a)$ sebelumnya ada tetapi berbeda dari $L$, keadaan tersebut disebut **diskontinuitas terhapus** (*removable discontinuity*).

Contoh:

```math
f(x)=
\begin{cases}
\dfrac{x^2-16}{x-4},&x\ne4,\\
10,&x=4.
\end{cases}
```

Untuk $x\ne4$, fungsi sama dengan $x+4$. Limitnya $8$ di $4$, tetapi $f(4)=10$. Ganti nilai khusus menjadi $8$. Fungsi hasilnya persis $x+4$ pada seluruh $\mathbb R$.

Perhatikan bahwa kita membangun fungsi baru. Fungsi asli tetap mempunyai nilai $10$ di $4$.

### 4.2 Osilasi dapat mereda atau tidak

Pertimbangkan dua fungsi yang semula hanya didefinisikan untuk $x\ne0$:

```math
u(x)=\cos(1/x),\qquad
v(x)=x^2\cos(1/x).
```

Untuk $u$, pilih dua barisan:

```math
x_n=\frac1{2n\pi},\qquad
y_n=\frac1{(2n+1)\pi}.
```

Keduanya menuju nol. Tetapi $u(x_n)=1$ dan $u(y_n)=-1$, sehingga limit tidak ada. Tidak ada nilai khusus yang bisa membuatnya kontinu di nol.

Untuk $v$,

```math
|v(x)|\le x^2.
```

Limitnya nol melalui teorema apit. Jika kita definisikan $v(0)=0$, fungsi hasilnya kontinu di nol.

Istilah **osilasi** dari Latin *oscillare* berkaitan dengan gerak berayun. Osilasi cepat sendiri tidak memastikan kegagalan limit: amplitudonya menentukan apakah nilai fungsi masih berada dalam pita toleransi yang semakin kecil.

### 4.3 Lemma penyambungan dua fungsi

Misalkan $g$ kontinu di $[a,b]$, $h$ kontinu di $[b,c]$, dengan $a<b<c$ dan $g(b)=h(b)$. Definisikan

```math
F(x)=
\begin{cases}
g(x),&a\le x\le b,\\
h(x),&b\le x\le c.
\end{cases}
```

Definisi konsisten di $b$ karena kedua nilai sama. Jauh dari $b$, kontinuitas berasal dari salah satu bagian. Di $b$, pilih $\delta_g$ untuk kontinuitas dari kiri dan $\delta_h$ untuk kontinuitas dari kanan. Dengan $\delta=\min\{\delta_g,\delta_h\}$, kedua bagian memenuhi toleransi keluaran yang sama.

Jadi $F$ kontinu pada $[a,c]$.

Contoh desain: suatu fungsi kenaikan bernilai $x^2+1$ pada $[0,2]$, lalu berubah menjadi $mx+3$ pada $[2,5]$. Cari nilai $m$ agar kedua bagian tersambung kontinu.

Nilai bagian pertama di $2$ adalah $5$. Bagian kedua di $2$ adalah $2m+3$. Karena harus sama,

```math
2m+3=5\quad\Longrightarrow\quad m=1.
```

Kita tidak menyamakan turunan. Yang diperlukan saat ini hanyalah kecocokan nilai batas.

### 4.4 Interval tertutup dapat diperluas secara konstan

Bila $f$ kontinu pada $[a,b]$, kita dapat memperluasnya ke seluruh $\mathbb R$:

```math
F(x)=
\begin{cases}
f(a),&x<a,\\
f(x),&a\le x\le b,\\
f(b),&x>b.
\end{cases}
```

Kedua sambungan cocok, maka $F$ kontinu.

Pernyataan serupa tidak otomatis berlaku untuk interval terbuka. Fungsi $f(x)=1/x$ kontinu di $(0,1)$, tetapi tidak ada fungsi kontinu real pada seluruh $\mathbb R$ yang menyamai $f$ pada interval tersebut. Alasannya: keluaran tidak mempunyai limit berhingga di nol.

Ada pula fungsi yang terbatas pada interval terbuka namun tidak dapat diperluas secara kontinu ke penutupnya, misalnya $\sin(1/x)$ pada $(0,1)$. Jadi keterbatasan saja tidak cukup.

Jika $a,b$ tidak berada pada domain, perlu dibuktikan limit satu sisi berhingga di kedua ujung sebelum memilih nilainya.

## 5. Diskontinuitas yang tidak terlihat dari grafik biasa

### 5.1 Diskontinuitas padat dan kontinuitas pada satu titik

Rasional dan irasional keduanya rapat di $\mathbb R$. Artinya, setiap interval terbuka yang tidak kosong memuat anggota kedua himpunan.

Definisikan fungsi berikut untuk suatu $c\in\mathbb R$:

```math
F_c(x)=
\begin{cases}
|x-c|,&x\in\mathbb Q,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Di $c$, nilai fungsi selalu nol, dan $|F_c(x)|\le |x-c|$, sehingga kontinu di $c$.

Di $a\ne c$, barisan rasional menuju $a$ memiliki keluaran yang menuju $|a-c|>0$, sementara barisan irasional menuju $a$ memiliki keluaran nol. Limit tidak ada.

Fungsi ini kontinu tepat pada satu titik yang kita pilih.

Inilah masalah jika memakai panduan gambar saja. Tidak ada garis kurva biasa yang bisa menggambarkan dua perilaku rapat secara akurat dalam resolusi berhingga.

### 5.2 Fungsi Thomae

Definisikan

```math
T(x)=
\begin{cases}
1/q,&x=p/q\text{ dalam bentuk paling sederhana},\ q>0,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Pada setiap interval terbatas, hanya ada berhingga banyak bilangan rasional dengan penyebut paling besar $N$. Alasannya, untuk setiap $q\le N$ hanya berhingga banyak pembilang bulat yang membuat $p/q$ berada dalam interval itu.

Periksa limit di sembarang $a$. Pilih $N$ sehingga $1/N<\varepsilon$. Dalam interval $[a-1,a+1]$, singkirkan daftar berhingga rasional yang berpenyebut paling besar $N$, kecuali $a$ jika ia termasuk daftar. Ada suatu lingkungan berlubang cukup kecil dari $a$ yang tidak memuat satu pun anggota tersisa itu.

Maka untuk setiap $x\ne a$ dalam lingkungan tersebut, $T(x)=0$ jika irasional, atau $T(x)<1/N<\varepsilon$ jika rasional.

Jadi

```math
\lim_{x\to a}T(x)=0
\qquad\text{untuk setiap }a\in\mathbb R.
```

Jika $a$ irasional, $T(a)=0$ dan fungsi kontinu. Jika $a=p/q$ rasional, $T(a)=1/q>0$, sehingga diskontinuitasnya terhapus pada titik itu.

Berbeda dari fungsi indikator rasional, tinggi tonjolan Thomae tidak seragam. Hanya tonjolan yang cukup tinggi perlu disingkirkan untuk suatu toleransi tertentu.

### 5.3 Diskontinuitas pada barisan titik yang terakumulasi

Misalkan $S=\{1/3^n:n\in\mathbb N,\ n\ge1\}$. Definisikan

```math
g(x)=
\begin{cases}
x,&x\in S,\\
0,&x\notin S.
\end{cases}
```

Setiap titik anggota $S$ memiliki lingkungan yang tidak mengandung anggota $S$ lain. Di titik itu, nilai khususnya positif tetapi limitnya nol. Diskontinuitas terhapus.

Di nol, $|g(x)|\le|x|$, maka kontinu.

Di setiap titik lain, ada lingkungan bebas anggota $S$, sehingga fungsi identik nol di sana. Jadi himpunan diskontinuitas tepat $S$.

Sekarang ubah tinggi tonjolan menjadi satu:

```math
h(x)=
\begin{cases}
1,&x\in S,\\
0,&x\notin S.
\end{cases}
```

Di nol, barisan anggota $S$ memberi keluaran satu, sementara barisan negatif menuju nol memberi keluaran nol. Jadi $h$ terputus pula di nol. Himpunan diskontinuitasnya $S\cup\{0\}$.

### 5.4 Membersihkan seluruh diskontinuitas terhapus sekaligus

Jika fungsi $f:\mathbb R\to\mathbb R$ memiliki limit berlubang berhingga di setiap $x$, definisikan

```math
G(x)=\lim_{y\to x}f(y).
```

Kita akan menunjukkan bahwa $G$ kontinu, meskipun $f$ dapat memiliki tak berhingga banyak diskontinuitas.

Ambil $a\in\mathbb R$ dan $\varepsilon>0$. Dari definisi $G(a)$, ada $r>0$ sehingga

```math
0<|t-a|<r
\Longrightarrow |f(t)-G(a)|<\frac{\varepsilon}{2}.
```

Jika $|x-a|<r/2$ dan $x\ne a$, kita dapat memilih $t$ cukup dekat dengan $x$ sehingga $t\ne a$ dan $|t-a|<r$. Ketika $t\to x$, limit dari $f(t)$ adalah $G(x)$. Hukum pertidaksamaan limit memberikan

```math
|G(x)-G(a)|\le\frac{\varepsilon}{2}<\varepsilon.
```

Untuk $x=a$, selisih langsung nol. Dengan demikian $G$ kontinu di $a$. Karena $a$ sembarang, $G$ kontinu di seluruh $\mathbb R$.

Contoh Thomae menghasilkan $G(x)=0$ di seluruh garis real.

Bahkan fungsi yang memiliki limit berlubang berhingga di setiap titik tidak dapat terputus **di setiap** titik. Berikut argumen tambahan menggunakan kelengkapan bilangan real yang telah dipelajari pada bab sebelumnya.

Pilih interval tertutup $I_0$ yang panjangnya positif. Pada bagian dalamnya, pilih satu titik $a$. Karena limit berlubang $f$ di $a$ ada, terdapat interval terbuka kecil yang berada dekat $a$, tidak memuat $a$, dan semua keluarannya berbeda kurang dari $1$ satu sama lain. Pilih interval tertutup $I_1$ berpanjang positif di dalam interval terbuka itu.

Ulangi di bagian dalam $I_1$, kali ini dengan batas selisih $1/2$; pilih $I_2$ yang terletak ketat di dalamnya dan panjang paling besar $1/2$. Teruskan menggunakan $1/n$.

Teorema interval tersarang menjamin titik $z$ bersama. Karena setiap interval berikutnya berada ketat di dalam interval sebelumnya, $z$ adalah titik dalam setiap $I_n$. Untuk sembarang $\varepsilon>0$, pilih $n$ sehingga $1/n<\varepsilon$. Seluruh nilai fungsi pada $I_n$ berbeda kurang dari $\varepsilon$ satu sama lain, dan suatu lingkungan $z$ berada dalam $I_n$.

Maka $f$ kontinu di $z$. Bukti juga menunjukkan bahwa setiap interval terbuka mempunyai suatu titik kontinuitas. Kita tidak membuktikan hasil klasifikasi lengkap himpunan diskontinuitas di sini.

## 6. Kontinuitas pada interval dan batas penerapannya

Suatu fungsi disebut kontinu pada domain $D$ jika ia kontinu relatif terhadap $D$ di semua titik domain.

Jika $D=[a,b]$, kondisi itu terdiri atas:

- kontinuitas dua sisi pada setiap titik dalam $(a,b)$;
- kontinuitas dari kanan di $a$;
- kontinuitas dari kiri di $b$.

Jika domain terbuka atau terpecah, perilaku di luar domain bukan bagian dari pernyataan tersebut. Sebagai contoh, $1/x$ kontinu pada domainnya meskipun tidak dapat disambungkan secara kontinu melalui nol.

Teorema interval tertutup yang akan kita pelajari berikutnya mempunyai hipotesis tambahan: **seluruh** interval tertutup harus menjadi domain kontinuitas yang relevan. Kita tidak boleh mengisi celah dalam domain secara diam-diam.

Bandingkan tiga contoh:

- $f(x)=x$ kontinu di $(0,1)$ tetapi tidak mencapai nilai minimum ataupun maksimum di domain itu.
- $g(x)=1/x$ kontinu pada $(0,1]$, tetapi tidak terbatas di atas.
- $h(x)=1/x$ kontinu pada $[-1,1]\setminus\{0\}$, tetapi tidak mempunyai akar walaupun mengambil tanda positif serta negatif.

Contoh tersebut tidak membuktikan teorema global. Ia memperingatkan mengapa asumsi interval dan kontinuitas pada seluruh domain penting.

Sebagai alat kerja sebelum memulai pembuktian teorema global, kita memiliki alur berikut:

1. Tentukan titik dan domain.
2. Jika fungsi merupakan hasil operasi, periksa domain setiap bagian.
3. Gunakan hukum kontinuitas hanya ketika asumsi terpenuhi.
4. Di titik sambungan, periksa nilai dari setiap sisi yang relevan.
5. Jika hendak menunjukkan kegagalan, cari toleransi yang tak dapat dipenuhi atau barisan saksi.
6. Bedakan pernyataan lokal, pernyataan pada interval, dan pernyataan tentang seluruh domain.

## 7. Latihan bertahap

Kerjakan tanpa melihat kunci. Untuk soal bukti, tuliskan definisi yang digunakan serta alasan pemilihan toleransi.

### A. Definisi, toleransi, dan domain

1. Buktikan kontinuitas $f(x)=7-5x$ di $a=3$ dengan memberikan $\delta(\varepsilon)$.
2. Buktikan kontinuitas $f(x)=x^2$ di $a=5$ tanpa hanya mengutip hukum polinomial.
3. Buktikan kontinuitas $f(x)=1/(x+2)$ di $a=1$ dengan estimasi penyebut.
4. Buktikan kontinuitas $\sqrt{2x}$ di $0$ relatif terhadap domain realnya.
5. Suatu fungsi $f$ didefinisikan pada $D=\{-3\}\cup[1,4]$ dengan $f(-3)=1000$ dan $f(x)=x^2$ pada $[1,4]$. Buktikan kontinuitas di $-3$ dan jelaskan perbedaan dari limit berlubang.
6. Berikan $\varepsilon_0$ yang menyaksikan kegagalan kontinuitas $f(x)=2$ jika $x<0$, $f(x)=-1$ jika $x\ge0$, di nol.
7. Jika $f$ kontinu di $a$ dan $f(a)=9$, buktikan bahwa ada lingkungan dengan $|f(x)|<10$.
8. Buktikan bahwa jika $f$ kontinu di $a$, untuk setiap $\eta>0$ terdapat lingkungan tempat $|f(x)-f(y)|<\eta$ untuk setiap dua masukan $x,y$.
9. Apakah memeriksa $f(a+1/n)\to f(a)$ cukup untuk membuktikan kontinuitas? Berikan contoh penyangkal.

### B. Aljabar dan komposisi

10. Tentukan domain kontinuitas $r(x)=(x^2+4)/(x^2+x-6)$.
11. Tentukan domain dan kontinuitas $F(x)=\sqrt{7-2x}$.
12. Tentukan domain dan kontinuitas $G(x)=1/\sqrt{x^2-16}$.
13. Buktikan bahwa $\cos(\sin(x^2)+3x)$ kontinu pada seluruh domain real.
14. Misalkan $f,g$ kontinu di $a$, tetapi $g(a)=0$. Berikan contoh ketika $f/g$ dapat diperluas kontinu di $a$, dan contoh ketika tidak dapat.
15. Buktikan kontinuitas $H(x)=\sqrt{1+x^2}$ dengan merasionalisasi selisih terhadap $H(a)$; temukan pilihan $\delta$.
16. Berikan fungsi kontinu luar $f$, fungsi dalam $g$ yang tidak didefinisikan di nol, dan limit $\lim_{x\to0}f(g(x))$ yang dapat dihitung tanpa mengisi $g(0)$.
17. Buat contoh ketika $g$ dan $f$ sama-sama kontinu di nol, tetapi $f\circ g$ tidak kontinu di nol karena $g(0)\ne0$.
18. Buktikan dari definisi bahwa $f(x)=x^3$ kontinu di setiap $a$ dengan pilihan $\delta$ eksplisit.

### C. Tanda, dekomposisi, dan penyambungan

19. Jika $f$ kontinu di $a$ dan $f(a)=-12$, buktikan adanya lingkungan dengan $f(x)<-6$.
20. Berikan contoh yang menunjukkan bahwa tanda fungsi tidak harus tetap di sekitar titik nolnya.
21. Jelaskan mengapa $1/(3+f(x))$ kontinu di $a$ apabila $f(a)\ne-3$ dan $f$ kontinu di sana.
22. Buktikan identitas $\bigl||u|-|v|\bigr|\le|u-v|$.
23. Untuk $f(x)=x^2-4$, tulis $f^+$ dan $f^-$ secara potongan dan buktikan kontinuitasnya.
24. Untuk $f(x)=x^3-2x^2+x+5$, temukan bagian genap dan ganjil, serta periksa hasil penjumlahannya.
25. Buktikan bahwa jika fungsi aditif $A$ kontinu di suatu titik $b$, ia kontinu di nol dan kemudian pada seluruh $\mathbb R$.
26. Tentukan parameter $k$ agar fungsi $f(x)=x^2-1$ untuk $x\le2$ dan $f(x)=kx+1$ untuk $x>2$ kontinu di $2$.
27. Tentukan $m,b$ agar fungsi yang sama dengan $m x+b$ pada $[1,4]$, dengan $x^2$ pada $(-\infty,1]$, dan dengan $2x+1$ pada $[4,\infty)$ kontinu di kedua sambungan.
28. Perluas secara konstan fungsi $f(x)=2x-x^2$ dari $[1,3]$ ke seluruh $\mathbb R$.
29. Berikan contoh fungsi kontinu dan terbatas pada $(0,1)$ yang tidak mempunyai perluasan kontinu ke $[0,1]$.

### D. Lubang, osilasi, dan bukti konseptual

30. Tentukan nilai khusus $c$ agar $f(x)=(x^2-25)/(x-5)$ jika $x\ne5$ dan $f(5)=c$ kontinu.
31. Apakah $f(x)=|x-3|/(x-3)$ dapat diperluas secara kontinu di $3$?
32. Untuk $f(x)=(x-2)^3\sin(1/(x-2))$ jika $x\ne2$, cari nilai di $2$ agar kontinu dan buktikan.
33. Buat dua barisan yang membuktikan bahwa $\cos(2/x)$ tidak mempunyai limit di nol.
34. Buat fungsi yang hanya kontinu di $a=7$ dengan memakai kepadatan rasional dan irasional.
35. Untuk fungsi Thomae $T$, tentukan kontinuitas di $2/7$ dan di $\sqrt5$. Apa nilai limitnya pada kedua titik?
36. Definisikan $S=\{2^{-n}:n=1,2,\ldots\}$. Buat fungsi yang terputus tepat pada $S$, tetapi kontinu di nol.
37. Ubah contoh sebelumnya agar ia juga terputus di nol. Buktikan tidak ada titik diskontinuitas lain.
38. Misalkan $|f(x)|\le|g(x)|$ untuk semua $x\in D$, $g$ kontinu di $a\in D$, dan $g(a)=0$. Buktikan kontinuitas $f$ di $a$.
39. Jika semua limit berlubang $\lim_{t\to x}f(t)$ ada dan berhingga, jelaskan mengapa fungsi hasil pengisian ulang semua nilai bersifat kontinu.
40. Berikan contoh fungsi kontinu pada domainnya yang mengambil nilai negatif dan positif, tetapi tidak mempunyai akar. Jelaskan asumsi yang tidak terpenuhi jika hendak menerapkan teorema nilai antara pada interval.

## 8. Pembahasan latihan

1. Selisihnya $5|x-3|$. Pilih $\delta=\varepsilon/5$.

2. Jika $|x-5|<1$, maka $|x+5|<11$. Jadi $|x^2-25|<11|x-5|$. Pilih $\delta=\min\{1,\varepsilon/11\}$.

3. Jika $|x-1|<1$, maka $|x+2|>2$. Karena

```math
\left|\frac1{x+2}-\frac13\right|
=\frac{|x-1|}{3|x+2|}<\frac{|x-1|}{6},
```

cukup pilih $\delta=\min\{1,6\varepsilon\}$.

4. Domain $[0,\infty)$. Untuk $0\le x<\varepsilon^2/2$, $\sqrt{2x}<\varepsilon$. Pilih $\delta=\varepsilon^2/2$.

5. Untuk $\delta=1$, hanya masukan $-3$ memenuhi syarat lingkungan. Selisih fungsi nol. Limit berlubang tidak dicari sebagai limit unik karena $-3$ bukan titik akumulasi.

6. Pilih $\varepsilon_0=1$. Untuk setiap $\delta>0$, pilih $x=-\delta/2$. Selisih keluaran $|2-(-1)|=3\ge1$. Jadi definisi gagal.

7. Kontinuitas memberikan lingkungan dengan $|f(x)-9|<1$. Maka $|f(x)|\le9+|f(x)-9|<10$.

8. Pilih lingkungan bagi toleransi $\eta/2$. Pertidaksamaan segitiga menerapkan toleransi pada $f(x)-f(a)$ dan $f(y)-f(a)$ secara terpisah, sehingga jumlahnya kurang dari $\eta$.

9. Tidak cukup. Gunakan $a=0$ dan $f(x)=1$ jika $x<0$, $f(x)=0$ jika $x\ge0$. Semua $f(1/n)=f(0)=0$, tetapi $f(-1/n)=1\not\to0$.

10. Penyebut $(x+3)(x-2)$. Domain $\mathbb R\setminus\{-3,2\}$. Kontinu di seluruh domain oleh hukum hasil bagi polinomial.

11. Syarat $7-2x\ge0$, sehingga $x\le7/2$. Kontinu pada $(-\infty,7/2]$, termasuk ujung $7/2$, karena masukan bagi fungsi akar mendekati nol dari sisi nonnegatif.

12. Karena akar berada pada penyebut, $x^2-16>0$, bukan sekadar $\ge0$. Domain $(-\infty,-4)\cup(4,\infty)$. Kontinu pada domain.

13. Polinomial, fungsi sinus, jumlah, dan kosinus semuanya kontinu di domain yang relevan. Semua keluaran dapat menjadi masukan kosinus. Terapkan hukum komposisi.

14. Di $a=0$, $f(x)=x^2$, $g(x)=x$ memberi hasil bagi $x$ untuk $x\ne0$ dan dapat diisi dengan nol. Sebaliknya $f(x)=1$, $g(x)=x$ menghasilkan $1/x$ yang tidak memiliki limit real berhingga pada nol.

15. Rasionalisasi:

```math
|H(x)-H(a)|=
\frac{|x-a||x+a|}{\sqrt{1+x^2}+\sqrt{1+a^2}}.
```

Penyebut paling kecil $2$. Bila $|x-a|<1$, berlaku $|x+a|<1+2|a|$. Pilih

```math
\delta=\min\left\{1,\frac{2\varepsilon}{1+2|a|}\right\}.
```

16. Ambil $g(x)=(x^2-4x)/x=x-4$ untuk $x\ne0$, dengan $f(y)=y^2$. Limit fungsi dalam adalah $-4$, sehingga limit komposisi $16$ tanpa menentukan $g(0)$.

17. Ambil $g(x)=x+1$. Definisikan $f(y)=0$ bila $y<1$ dan $f(y)=2$ bila $y\ge1$. Fungsi $f$ kontinu di nol, dan $g$ kontinu di nol. Komposisi memiliki lompatan di nol karena $g(0)=1$.

18. Selisih $x^3-a^3=(x-a)(x^2+ax+a^2)$. Bila $|x-a|<1$, berlaku $|x|<|a|+1$. Pilih konstanta positif

```math
M=(|a|+1)^2+|a|(|a|+1)+a^2.
```

Maka $|x^3-a^3|\le M|x-a|$. Pilih $\delta=\min\{1,\varepsilon/M\}$.

19. Pilih toleransi $6$, sehingga $|f(x)+12|<6$. Ini mengakibatkan $f(x)<-6$.

20. $f(x)=x$ di nol. Setiap lingkungan dua sisi memuat nilai positif dan negatif.

21. Fungsi $g(x)=3+f(x)$ kontinu dan $g(a)\ne0$. Teorema resiprokal memastikan $1/g$ kontinu di $a$ relatif terhadap domain bersama tempat $g$ tidak nol.

22. Pertidaksamaan segitiga memberi $|u|\le|u-v|+|v|$ sehingga $|u|-|v|\le|u-v|$. Tukar $u,v$ untuk memperoleh $|v|-|u|\le|u-v|$. Gabungkan keduanya.

23. Bentuk potongan:

```math
f^+(x)=
\begin{cases}
x^2-4,&|x|\ge2,\\
0,&|x|<2,
\end{cases}
\qquad
f^-(x)=
\begin{cases}
0,&|x|\ge2,\\
4-x^2,&|x|<2.
\end{cases}
```

Pada $x=\pm2$ semua nilai sambungan nol. Kontinuitas juga langsung berasal dari $\max(f,0)$ dan $\max(-f,0)$.

24. Bagian genap $E(x)=-2x^2+5$; bagian ganjil $O(x)=x^3+x$. Jumlahnya persis fungsi semula.

25. Dari aditivitas, $A(b+t)-A(b)=A(t)$ dan $A(0)=0$. Kontinuitas di $b$ memberi $A(t)\to0$ ketika $t\to0$. Jadi kontinu di nol; dengan $A(x)-A(a)=A(x-a)$, kontinu di setiap $a$.

26. Nilai kiri di $2$ adalah $3$. Limit kanan $2k+1$. Samakan: $2k+1=3$, jadi $k=1$.

27. Di $1$, $m+b=1$. Di $4$, $4m+b=9$. Selisih memberi $3m=8$, sehingga $m=8/3$ dan $b=-5/3$. Kedua sambungan cocok.

28. Nilainya $f(1)=1$, $f(3)=-3$. Tetapkan fungsi sama dengan $1$ bagi $x<1$, sama dengan $2x-x^2$ pada $[1,3]$, dan sama dengan $-3$ bagi $x>3$. Lemma penyambungan berlaku.

29. $\cos(1/x)$ pada $(0,1)$ terbatas dan kontinu. Dua barisan menuju nol memberi keluaran $1$ dan $-1$, sehingga tidak memiliki perluasan kontinu di nol.

30. Di luar $5$, fungsi sama dengan $x+5$, sehingga nilai yang diperlukan $c=10$.

31. Tidak. Untuk $x<3$, hasil bagi $-1$; untuk $x>3$, hasil bagi $1$. Dua limit sisi tidak sama.

32. Pilih $f(2)=0$. Karena $|f(x)|\le |x-2|^3$, untuk $|x-2|<\varepsilon^{1/3}$ selisih keluaran kurang dari $\varepsilon$.

33. Ambil $x_n=2/(2n\pi)$ dan $y_n=2/((2n+1)\pi)$. Keduanya menuju nol, tetapi keluaran masing-masing $1$ dan $-1$.

34. Pilih $f(x)=|x-7|$ pada rasional dan nol pada irasional. Di $7$, gunakan batas $|f(x)|\le|x-7|$. Di titik $a\ne7$, dua barisan dari himpunan rapat memberi limit berbeda $|a-7|$ dan nol.

35. Limit di kedua titik adalah nol. Pada $2/7$ nilai fungsi $1/7$, jadi terputus. Pada $\sqrt5$ nilai nol, jadi kontinu.

36. Tetapkan $g(x)=x$ jika $x\in S$, dan nol di luar $S$. Pada setiap anggota $S$, nilai positif tetapi limit nol. Di nol berlaku $|g(x)|\le|x|$. Di titik lain terdapat lingkungan bebas $S$, sehingga kontinu.

37. Tetapkan $h(x)=1$ jika $x\in S$, dan nol di luar $S$. Di nol, barisan $2^{-n}$ memberi keluaran satu sedangkan $-2^{-n}$ memberi nol. Di setiap titik bukan anggota $S$ dan bukan nol, lingkungan yang bebas $S$ masih ada. Maka tidak ada diskontinuitas tambahan.

38. Syarat pada $a$ memberi $|f(a)|\le0$, jadi $f(a)=0$. Kontinuitas $g$ memberi $|g(x)|=|g(x)-g(a)|<\varepsilon$ dalam suatu lingkungan. Maka $|f(x)-f(a)|\le|g(x)|<\varepsilon$.

39. Definisikan $G(a)=\lim_{t\to a}f(t)$. Ambil lingkungan berlubang dari $a$ yang semua $f(t)$-nya berjarak kurang dari $\varepsilon/2$ terhadap $G(a)$. Jika $x$ berada di lingkungan setengah lebar tersebut dan $x\ne a$, masukan yang cukup dekat $x$ tetap berada pada lingkungan berlubang semula. Setelah diambil limit ke $x$, $|G(x)-G(a)|\le\varepsilon/2<\varepsilon$. Jika $x=a$, selisih nol. Ini berlaku di semua $a$.

40. $f(x)=1/x$ pada $\mathbb R\setminus\{0\}$. Ia mengambil $-1$ di $-1$ dan $1$ di $1$, tanpa akar. Interval $[-1,1]$ tidak seluruhnya termuat dalam domain kontinu fungsi, sehingga hipotesis teorema nilai antara tidak terpenuhi.

## 9. Evaluasi mandiri Bab 3.1 A

Kerjakan sepuluh soal berikut. Untuk setiap soal, alokasikan empat poin: satu untuk definisi/domain yang benar, dua untuk argumen atau perhitungan, satu untuk kesimpulan dan batasnya.

1. Buktikan kontinuitas $f(x)=4x^2-1$ di $a=-3$ menggunakan $\delta(\varepsilon)$ eksplisit.
2. Buktikan bahwa $f(x)=1/(2x-5)$ kontinu di $x=4$. Estimasikan penyebut.
3. Jelaskan kontinuitas $f(x)=\sqrt{3-x}$ pada domainnya, termasuk $x=3$. Berikan bukti langsung di ujung tersebut.
4. Diberikan fungsi $u$ yang kontinu di $a$ dengan $u(a)=-4$. Buktikan bahwa ada lingkungan tempat $|u(x)|>2$. Jelaskan konsekuensi pada $1/u$.
5. Tentukan $c,d$ agar fungsi $F$ yang sama dengan $x^2+2$ untuk $x\le1$, $cx+d$ untuk $1<x<3$, dan $2x-1$ untuk $x\ge3$ kontinu pada seluruh $\mathbb R$.
6. Temukan bagian genap dan ganjil $f(x)=3x^5-2x^4+x^2-8$, lalu buktikan kontinuitas keduanya.
7. Tentukan perluasan kontinu di nol bagi $g(x)=x\sin(3/x)$, atau buktikan jika mustahil. Buktikan juga bahwa $\sin(3/x)$ tidak dapat diperluas kontinu di nol.
8. Buat fungsi yang terputus tepat pada bilangan rasional, tetapi memiliki limit berlubang pada setiap titik. Jelaskan mengapa nilai limit berbeda dari nilai fungsi di titik yang terputus.
9. Misalkan $\lim_{x\to a}g(x)=L$, $g(x)$ mungkin tidak mempunyai nilai di $a$, dan $f$ kontinu di $L$. Buktikan hukum limit komposisi dan tunjukkan dengan contoh bahwa kontinuitas fungsi luar tidak bisa begitu saja dihapus.
10. Jika $f:\mathbb R\to\mathbb R$ kontinu pada seluruh $\mathbb R\setminus\{0\}$, nilai $f(0)=2$, dan $\lim_{x\to0}f(x)=5$, rancang fungsi kontinu pada seluruh $\mathbb R$ yang menyamai $f$ di luar nol. Jelaskan keunikan nilai baru dan mengapa fungsi asli tidak kontinu.

## 10. Kunci evaluasi

1. Bila $|x+3|<1$, $|x-3|<7$. Selisih

```math
|4x^2-1-(4\cdot9-1)|=4|x+3||x-3|<28|x+3|.
```

Pilih $\delta=\min\{1,\varepsilon/28\}$.

2. Jika $|x-4|<1/2$, maka $|2x-5|>2$. Selisih dengan $f(4)=1/3$ adalah

```math
\frac{2|x-4|}{3|2x-5|}<\frac{|x-4|}{3}.
```

Pilih $\delta=\min\{1/2,3\varepsilon\}$.

3. Domain $(-\infty,3]$. Pada titik $x<3$, gunakan kontinuitas akar dan fungsi linear. Di $3$ relatif terhadap domain,

```math
|f(x)-f(3)|=\sqrt{3-x}=\sqrt{|x-3|}.
```

Ambil $\delta=\varepsilon^2$.

4. Kontinuitas memberi lingkungan dengan $|u(x)+4|<2$. Karena $-6<u(x)<-2$, maka $|u(x)|>2$ dan penyebut tidak nol. Pembentukan resiprokal $1/u$ sah dalam lingkungan itu dan kontinu di $a$.

5. Sambungan $x=1$ menghasilkan $c+d=3$. Sambungan $x=3$ menghasilkan $3c+d=5$. Maka $2c=2$, sehingga $c=1,d=2$. Kedua persamaan terpenuhi dan polinomial tiap bagian kontinu.

6. Bagian genap $E(x)=-2x^4+x^2-8$; bagian ganjil $O(x)=3x^5$. Keduanya polinomial, maka kontinu di seluruh $\mathbb R$. Penjumlahan mengembalikan fungsi.

7. Untuk $g(0)=0$, batas $|g(x)|\le|x|$ membuktikan kontinu. Untuk fungsi tanpa faktor $x$, pilih

```math
p_n=\frac3{\pi/2+2n\pi},\qquad
q_n=\frac3{3\pi/2+2n\pi}.
```

Keluaran $1$ dan $-1$ sementara kedua barisan menuju nol. Limit tidak ada, sehingga nilai khusus apa pun tidak akan menyambungkan fungsi.

8. Gunakan Thomae: $T(p/q)=1/q$ dalam bentuk sederhana dan $T(x)=0$ bagi irasional. Untuk toleransi tertentu, hanya berhingga banyak rasional penyebut kecil dalam lingkungan terbatas. Singkirkan semua kecuali titik acuan. Limit berlubang nol di setiap titik. Nilai pada rasional $1/q>0$, sehingga terputus tepat di rasional; pada irasional nilainya nol.

9. Ambil $\varepsilon>0$. Kontinuitas $f$ di $L$ memberi $\eta>0$ sehingga setiap keluaran relevan $y$ dengan $|y-L|<\eta$ memenuhi $|f(y)-f(L)|<\varepsilon$. Limit $g$ memberi $\delta>0$ sehingga $0<|x-a|<\delta$ mengakibatkan $|g(x)-L|<\eta$. Gabungkan. Contoh kegagalan: $g(x)=x$, $a=0$, $f(y)=7$ di nol dan nol di tempat lain. Limit komposisi nol, tetapi $f(L)=7$.

10. Definisikan $F(x)=f(x)$ bagi $x\ne0$, dan $F(0)=5$. Karena limit berlubang berhingga tetap $5$, $F$ kontinu di nol; di titik lain fungsi tidak diubah pada lingkungan yang menghindari nol. Nilai $5$ unik karena limit unik. Fungsi asli tidak kontinu sebab $f(0)=2\ne5$.

**Gerbang penguasaan:** capai setidaknya 32 dari 40 poin. Jika soal 1–3 salah, ulangi pembatasan toleransi. Jika soal 4–6 salah, ulangi tanda, hukum aljabar, dan penyambungan. Jika soal 7–10 salah, kembali ke perbedaan antara nilai, limit, domain, dan keberadaan perluasan.

## 11. Atribusi dan batas pembahasan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008, Bab 6, hlm. cetak 115–121 (PDF 134–140), dibaca penuh. Landasan: definisi kontinu, fungsi dengan osilasi dan perluasan, Thomae, hukum aljabar, bukti komposisi, pelestarian tanda lokal, dan keluarga soal tentang dominasi, dekomposisi, kontinuitas aditif, penyangkalan, penyambungan, dan pengisian ulang diskontinuitas terhapus. Definisi relatif dan contoh titik terisolasi dibuat eksplisit sebagai perluasan konseptual. Bukti interval tersarang pada bagian terakhir memakai kelengkapan real dari materi sebelumnya.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996, Bab VI §4, hlm. cetak 310–312 (PDF 335–337), diperiksa melalui OCR PDF scan. Konsep toleransi, pita grafik, dan status epistemologis definisi kontinuitas merupakan landasan. Teorema global di §5–6 belum dianggap dibahas penuh pada bab ini.
- Soal, contoh, derivasi, dan susunan penjelasan dibuat orisinal. Soal tidak menyalin rangkaian soal buku sumber. Teorema nilai antara, ekstrem, dan kekompakan dengan pembuktian global akan dibahas pada bab berikutnya.
