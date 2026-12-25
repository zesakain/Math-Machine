# Bab 13.1 A — Deret pangkat real — radius, operasi, dan analitik

Deret pangkat menghubungkan dua objek yang telah kita pelajari: polinom dan deret bilangan. Sebuah deret pangkat dapat menghasilkan fungsi yang memiliki turunan dari semua orde pada suatu interval. Tetapi sebelum melakukan operasi terhadap deret itu, kita harus mengetahui di mana deret konvergen dan mengapa operasi tersebut sah.

**Prasyarat:** limit barisan, limsup, deret numerik (uji akar dan rasio), konvergensi seragam, uji M Weierstrass, Taylor dengan sisa, FTC, dan ODE linear skalar sederhana.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 13 hlm. 283–304. R4, Michael Spivak, *Calculus*, Bab 20 hlm. 420–441 (kontak Taylor dan sisa), Bab 24 hlm. 499–525, khususnya 510–516 (deret pangkat), Bab 27 hlm. 555–563 (radius dan perbandingan dengan situasi kompleks). R7, Courant–Robbins, VIII Supplement §3 hlm. 472–482 (audit visual tim, deret geometri dan ekspansi melalui integrasi berulang). Contoh dan latihan baru. Produk umum, invers deret, binomial, serta konvergensi batas Abel diteruskan setelah fondasi ini.

## CII13.01 — Apa itu deret pangkat dan radius konvergensi?

### Pangkat, pusat dan koefisien

Deret pangkat berpusat di $a\in\mathbb R$ adalah

```math
\sum_{n=0}^\infty c_n(x-a)^n,
```

dengan koefisien real $c_n$. Variabel $x$ mengambil nilai real. Untuk setiap $x$ tetap, ekspresi itu adalah deret numerik biasa. Jika deret konvergen, kita dapat menyebut nilainya $F(x)$.

Pusat deret adalah titik $a$ tempat pangkat-pangkat dihitung. Pada titik pusat, hanya suku konstan $c_0$ yang tersisa. Suku pangkat nol di sini didefinisikan sebagai fungsi konstan satu, termasuk ketika $x=a$. Kita tidak perlu memperlakukan $0^0$ sebagai operasi numerik tak tentu.

Deret pangkat berbeda dari polinom biasa: polinom hanya memiliki berhingga banyak koefisien tak nol, sedangkan deret pangkat mungkin memiliki tak berhingga banyak. Semua polinom merupakan kasus khusus deret pangkat dengan koefisien ekor nol.

### Bentuk himpunan konvergensi

Lihat $t=x-a$. Andaikan deret konvergen pada $t_0\ne0$. Kondisi suku menuju nol menyiratkan barisan $(c_nt_0^n)$ terbatas, sehingga ada $M$ dengan $|c_nt_0^n|\le M$.

Untuk setiap $|t|\lt |t_0|$,

```math
|c_nt^n|\le M\left(\frac{|t|}{|t_0|}\right)^n.
```

Deret pembanding adalah geometrik konvergen. Dengan demikian deret asal konvergen absolut pada setiap titik yang lebih dekat ke pusat daripada $t_0$.

Sebaliknya, jika deret divergen pada $t_1$, ia tidak dapat konvergen pada titik yang lebih jauh dari pusat daripada $t_1$; jika konvergen pada titik lebih jauh, hasil pertama memaksa konvergensi di $t_1$, kontradiksi.

Tetapkan $R$ sebagai supremum jarak dari pusat yang memberikan konvergensi, dengan $R=+\infty$ jika jarak/jangkauannya tak terbatas. Maka

- Jika $|x-a|\lt R$, deret konvergen absolut: ada titik konvergen berjarak lebih besar dari jarak itu, dari definisi supremum.
- Jika $|x-a|\gt R$, deret divergen.
- Jika $|x-a|=R$ dengan $0\lt R\lt \infty$, belum ada keputusan. Periksa kedua ujung secara terpisah.

$R$ disebut **radius konvergensi**, yaitu jarak dari pusat yang membatasi konvergensi interior. Kata radius berasal dari istilah Latin untuk sinar atau jari-jari. Walaupun dalam bab ini kita bekerja pada garis, gagasan jarak dari pusat akan menjadi lingkaran jika variabelnya kompleks.

Interval konvergensi adalah seluruh himpunan $x$ yang memberikan konvergensi. Radius saja tidak menentukan apakah ujung interval disertakan.

### Contoh berbagai radius

Deret $\sum_{n=0}^\infty n!(x-2)^n$: untuk $x\ne2$, rasio besar suku berikut terhadap sebelumnya adalah $(n+1)|x-2|\to\infty$, sehingga suku gagal menuju nol dan deret divergen. Pusat $x=2$ konvergen. Radius nol.

Deret $\sum_{n=0}^\infty (x+1)^n/n!$: untuk $x\ne-1$, rasio besar suku adalah $|x+1|/(n+1)\to0$. Semua real konvergen absolut; radius tak hingga. Untuk pusat, konvergensi otomatis.

Deret $\sum_{n=1}^\infty (x-3)^n/n$: pada $|x-3|\lt 1$ konvergen absolut, di luar radius satu divergen. Pada $x=4$, deret menjadi harmonik, divergen. Pada $x=2$, menjadi $\sum(-1)^n/n$, konvergen kondisional. Maka interval konvergensi $[2,4)$ dan radius satu.

### Keempat kemungkinan ujung

Semua deret berikut berpusat nol dengan radius satu, namun perilaku ujung berbeda.

- $\sum_{n=0}^\infty x^n$: kedua ujung divergen.
- $\sum_{n=1}^\infty x^n/n^2$: kedua ujung konvergen absolut.
- $\sum_{n=1}^\infty x^n/n$: ujung $-1$ konvergen kondisional, ujung $1$ divergen.
- $\sum_{n=1}^\infty (-1)^n x^n/n$: ujung $-1$ divergen, ujung $1$ konvergen kondisional.

Pada $R=0$, himpunan konvergen adalah satu titik $a$. Pada $R=\infty$, intervalnya seluruh garis real. Jadi interval konvergensi tidak pernah kosong.

Jangan menguji ujung dengan uji rasio atau akar yang menghasilkan nilai satu lalu menyimpulkan divergen. Nilai satu berarti uji tersebut tidak memberi keputusan.

## CII13.02 — Menentukan radius: rumus Cauchy–Hadamard

### Dari uji akar ke radius

Nama Cauchy–Hadamard merujuk pada Augustin-Louis Cauchy dan Jacques Hadamard. Rumus ini mengubah laju pertumbuhan koefisien menjadi jarak maksimal konvergensi interior.

Definisikan

```math
L=\limsup_{n\to\infty}|c_n|^{1/n},
```

dengan $n\ge1$, dan gunakan nilai extended nonnegatif $L\in[0,\infty]$. Limsup menangkap batas atas ekor yang mungkin dicapai beberapa subbarisan, bahkan bila limit biasa tidak ada.

Untuk $t\ne0$, limsup akar besar suku deret adalah

```math
\limsup_{n\to\infty}|c_nt^n|^{1/n}
=|t|L.
```

Jika $0\lt L\lt \infty$, uji akar menyatakan konvergen absolut bila $|t|L\lt 1$ dan divergen bila $|t|L\gt 1$. Karena itu

```math
\boxed{R=\frac1L}.
```

Jika $L=0$, untuk setiap $|t|$ berhingga produk limsup nol, maka $R=\infty$. Jika $L=\infty$, untuk setiap $t\ne0$ limsup akar tak hingga, sehingga deret divergen; $R=0$. Konvensi extended $1/0=\infty$ dan $1/\infty=0$ adalah singkatan dua kasus ini. Titik $t=0$ selalu konvergen, sehingga tidak perlu menghitung produk $0\cdot\infty$.

Uji akar sendiri menyediakan pembuktian: ketika limsup akar kurang dari satu, pilih $q\lt 1$ yang lebih besar dari limsup; suku ekor dibatasi $q^n$. Jika limsup lebih besar dari satu, ada subsekuens akar yang lebih besar dari $1+\varepsilon$ sehingga suku tidak menuju nol.

### Contoh koefisien yang memiliki limit akar

Untuk $c_n=3^n/n^2$, $|c_n|^{1/n}=3/n^{2/n}\to3$. Maka radius $1/3$.

Pada $t=1/3$, suku $1/n^2$; pada $t=-1/3$, suku $(-1)^n/n^2$. Keduanya konvergen absolut. Perhatikan bahwa rumus radius belum menyelesaikan kasus ujung; kita memerlukan pemeriksaan deret numerik tersebut.

### Mengapa memakai limsup?

Misalkan $c_{2k}=4^{2k}$ dan $c_{2k+1}=2^{2k+1}$. Akar ke-$n$ koefisien berganti antara 4 dan 2. Limit biasa tidak ada, tetapi limsup adalah 4, sehingga $R=1/4$.

Pada $t=1/4$, suku genap bernilai satu; pada $t=-1/4$, suku genap juga satu. Keduanya gagal uji suku ke-$n$.

Contoh koefisien nol: $c_{2k}=9^k$, $c_{2k+1}=0$. Akar koefisien genap bernilai tiga dan akar koefisien ganjil nol; $R=1/3$. Membagi koefisien berturut tidak sah karena banyak penyebut nol, tetapi metode akar menangani semuanya.

Deret polinom (hanya berhingga banyak koefisien tak nol) mempunyai $L=0$, sehingga $R=\infty$.

### Uji rasio khusus

Jika koefisien tak nol pada seluruh ekor dan limit ada,

```math
q=\lim_{n\to\infty}\left|\frac{c_{n+1}}{c_n}\right|,
```

maka rasio besar suku deret pada $t\ne0$ menuju $q|t|$. Uji rasio memberi $R=1/q$ dengan kasus $q=0,\infty$ sebagaimana tadi.

Cara yang juga lazim ialah menghitung $\lim|c_n/c_{n+1}|$ jika limit tersebut ada (termasuk extended), yang langsung menghasilkan radius. Tetapi jangan gunakan rumus rasio ketika penyebut berulang kali nol atau limit rasio tidak ada.

Misal $c_n=2^n/(n+1)$, maka $q=2$ dan $R=1/2$. Pusat $a=5$ menghasilkan ujung $x=5\pm1/2$, bukan $x=\pm1/2$.

Jika rasio tidak memiliki limit, deret masih bisa memiliki radius yang jelas dari limsup akar. Rasio adalah metode khusus, bukan definisi radius.

### Pengaruh perkalian indeks

Faktor polinom dalam $n$ tidak mengubah laju akar eksponensial karena $n^{p/n}\to1$ untuk setiap real tetap $p$. Jadi radius dari $\sum n^p c_n t^n$ sama dengan radius dari $\sum c_n t^n$ jika indeks dimulai dari satu. Ini berlaku juga jika sebagian koefisien nol; perkalian faktor tersebut tidak menghilangkan atau menciptakan suku tak nol.

Fakta ini akan dipakai untuk membuktikan bahwa derivasi dan integrasi mempertahankan radius, tetapi belum menyatakan perilaku ujung keduanya sama.

## CII13.03 — Konvergensi seragam interior, integral dan turunan

### Mengapa konvergensi titik saja belum cukup?

Untuk setiap $x$ dalam radius, jumlah parsial konvergen ke $F(x)$. Itu adalah konvergensi titik demi titik. Namun untuk menukar limit dengan integral atau turunan, kita memerlukan kontrol tambahan.

Pada setiap selang tertutup yang seluruhnya berada di dalam radius, kita akan memperoleh konvergensi seragam dari uji M Weierstrass. Artinya ambang jumlah suku untuk toleransi tertentu dapat dipilih sekaligus untuk seluruh titik dalam selang, bukan bergantung pada $x$.

Ambil $0\lt b\lt r\lt R$ (jika $R=\infty$, pilih dua bilangan positif berhingga). Deret konvergen pada $t=r$, sehingga $|c_n|r^n\le M$ untuk semua $n$. Untuk $|t|\le b$,

```math
|c_nt^n|\le M(b/r)^n.
```

Deret geometrik kanan konvergen. Maka deret pangkat konvergen seragam dan absolut pada selang $[-b,b]$. Bahkan ekor setelah $N$ dibatasi secara seragam oleh

```math
\frac{M(b/r)^{N+1}}{1-b/r}.
```

Pusat $a$ diperoleh kembali dengan mengganti $t=x-a$. Ini berlaku di setiap selang kompak interior, bukan hanya selang simetris yang dipakai dalam bukti.

Karena jumlah parsial adalah polinom kontinu dan limit seragamnya kontinu, $F$ kontinu di seluruh interior interval konvergensi.

### Integrasi suku demi suku

Untuk $x$ dalam $|x-a|\lt R$, pilih selang kompak yang memuat $a$ dan $x$ serta tetap dalam radius. Karena konvergensi seragam, integral jumlah parsial menuju integral fungsi jumlah. Hukum ini dapat diperiksa langsung:

```math
\left|\int_a^x(F(t)-S_N(t))dt\right|
\le |x-a|\sup_t|F(t)-S_N(t)|\to0.
```

Setiap $S_N$ polinom, sehingga

```math
\int_a^xF(t)dt
=\sum_{n=0}^\infty \frac{c_n}{n+1}(x-a)^{n+1}.
```

Untuk antiturunan tak tentu pada interior, tambahkan konstanta $C$. Untuk integral dari $u$ ke $x$, kurangi nilai antiturunan pada $u$ (keduanya harus berada dalam interior). Tidak boleh membuang konstanta tanpa menyatakan batas awal.

### Diferensiasi: memerlukan bukti lebih kuat

Konvergensi seragam fungsi **saja** tidak menjamin kita dapat mendiferensialkan limit. Sebagai ilustrasi, fungsi $\sqrt{x^2+1/n}$ konvergen seragam menuju $|x|$ pada $[-1,1]$, sebab selisih nonnegatifnya paling banyak $1/\sqrt n$. Setiap fungsi pendekatan terdiferensialkan, tetapi limit tidak terdiferensialkan di nol.

Kita perlu kontrol deret turunan:

```math
G(t)=\sum_{n=1}^\infty n c_n t^{n-1}.
```

Ambil $0\lt b\lt r\lt R$ dan konstanta $M$ seperti sebelumnya. Pada $|t|\le b$, termasuk $t=0$ dengan interpretasi pangkat nol satu,

```math
|n c_n t^{n-1}|
\le\frac{M}{r} n(b/r)^{n-1}.
```

Deret $\sum n q^{n-1}$ konvergen untuk $0\lt q\lt 1$ (uji rasio: $q(n+1)/n\to q$). Maka $G$ konvergen seragam pada selang interior dan limitnya kontinu.

Untuk jumlah parsial $S_N$, FTC memberi $S_N(t)=c_0+\int_0^t S_N'(u)du$. Ambil limit dan gunakan konvergensi seragam turunan:

```math
F(t)=c_0+\int_0^t G(u)du.
```

Dari FTC, $F'=G$. Dengan mengembalikan pusat,

```math
\frac{d}{dx}\sum_{n=0}^\infty c_n(x-a)^n
=\sum_{n=1}^\infty n c_n(x-a)^{n-1},
\qquad |x-a|\lt R.
```

Ini adalah pembuktian, bukan manipulasi persamaan tak hingga tanpa hipotesis.

### Radius tetap sama

Turunan dengan variabel $t$ mempunyai koefisien $(k+1)c_{k+1}$ di depan $t^k$. Dari $n^{1/n}\to1$, limsup akar koefisien yang dikalikan $n$ tetap $L$. Pergeseran dari eksponen $n$ ke $n-1$ tidak mengubah batas akar: jika $L$ berhingga positif, subbarisan yang mendekati supremum dan batas atas ekor memberikan hasil limit yang sama; jika $L=0$, untuk setiap $\varepsilon$ kecil semua akar ekor $\lt \varepsilon$ dan menaikkan pangkat $n/(n-1)\ge1$ mempertahankan batas kecil; jika $L=\infty$, akar-akar yang membesar tetap membesar setelah dinaikkan ke pangkat itu.

Dengan demikian rumus Cauchy–Hadamard memberi radius sama bagi deret turunan. Untuk deret integral, koefisien $c_n/(n+1)$ dipasangkan dengan pangkat $n+1$. Faktor $(n+1)^{-1/n}\to1$ dan perubahan eksponen dari $1/n$ ke $1/(n+1)$ tidak mengubah limsup akar, termasuk kasus nol/tak hingga (subbarisan akar yang besar tetap tak terbatas karena pangkat akhirnya $\ge1/2$). Konstanta tambahan memengaruhi hanya koefisien pangkat nol. Jadi radius integral juga sama.

Ada cara lain melihat kesamaan radius tanpa membahas pangkat limsup nol/tak hingga. Pada $0\lt |t|\lt R$, kedua deret operasi telah terbukti konvergen. Jika deret turunan konvergen di suatu titik $t_1$ di luar radius asal, sukunya terbatas. Bagi setiap $0\lt |t|\lt |t_1|$,

```math
|c_nt^n|=\frac{|t_1|}{n}|n c_nt_1^{n-1}|
\left|\frac{t}{t_1}\right|^n,
```

sehingga deret asal konvergen absolut pada titik yang lebih jauh dari $R$, kontradiksi. Untuk deret integral, gunakan boundedness $|c_n t_1^{n+1}/(n+1)|$ dan faktor tambahan $n+1$; deret pembanding $\sum(n+1)q^n$ konvergen. Jadi radius kedua operasi tidak bisa lebih besar. Argumen juga berlaku jika $R=0$ melalui kontradiksi langsung, dan jika $R=\infty$ tidak mungkin lebih luas lagi.

### Ujung tidak ikut terjamin

Deret $\sum_{n=1}^\infty t^n/n^2$ konvergen absolut pada $t=\pm1$. Deret turunannya $\sum_{n=1}^\infty t^{n-1}/n$ beradius sama, namun divergen di $t=1$ dan konvergen kondisional di $t=-1$.

Deret geometri $\sum t^n$ beradius satu, divergen pada kedua ujung. Antiturunan dengan konstanta nol adalah $\sum t^{n+1}/(n+1)$, beradius satu, konvergen di $t=-1$ dan divergen di $t=1$.

Jadi "radius sama" tidak berarti "interval konvergensi sama". Ketepatan nilai fungsi/deret operasi tepat di ujung juga memerlukan pembuktian tambahan, bukan hanya konvergensi deret numerik di sana.

### Contoh kerja

Untuk $|x|\lt 1$, deret geometri $\sum_{n=0}^\infty x^n=1/(1-x)$ dapat didiferensialkan:

```math
\sum_{n=1}^\infty n x^{n-1}=\frac1{(1-x)^2}.
```

Kalikan kedua ruas dengan $x$:

```math
\sum_{n=1}^\infty n x^n=\frac{x}{(1-x)^2}.
```

Pada $x=1/2$, jumlah $\sum n/2^n$ adalah dua.

Integrasikan deret geometri dari nol ke $x$:

```math
-\ln(1-x)=\sum_{n=1}^\infty\frac{x^n}{n},
\qquad |x|\lt 1.
```

Batas $|x|=1$ memerlukan pemeriksaan terpisah. Di bab Taylor kita sudah membuktikan dengan identitas geometri berhingga bahwa pada $x=-1$ representasi tetap berlaku, tetapi di $x=1$ kedua sisi tidak memberikan nilai real berhingga.

## CII13.04 — Keunikan Taylor, analitik, dan identitas lokal

### Taylor sebagai konsekuensi derivasi suku demi suku

Jika fungsi $F$ diberikan oleh deret pangkat radius $R\gt 0$ di sekitar $a$, kita dapat mendiferensialkan berulang kali pada interior karena radius setiap deret turunan sama dengan $R$.

Untuk setiap $k\ge0$,

```math
F^{(k)}(a)=k!\,c_k.
```

Alasannya: ketika mendiferensialkan $k$ kali, setiap suku dengan $n\lt k$ lenyap, suku $n=k$ menjadi konstanta $k!c_k$, dan suku dengan $n\gt k$ masih memuat pangkat positif $x-a$ sehingga nol pada pusat. Maka

```math
c_k=\frac{F^{(k)}(a)}{k!}.
```

Jadi deret pangkat yang merepresentasikan fungsi pada lingkungan pusat mesti merupakan deret Taylornya. Dua deret pangkat berpusat sama yang merepresentasikan fungsi sama pada suatu lingkungan pusat mempunyai semua koefisien sama.

Istilah Taylor berasal dari nama Brook Taylor; deret Taylor berpusat nol sering disebut deret Maclaurin, dari Colin Maclaurin. Perbedaan hanya pada pilihan pusat.

Kebalikannya tidak otomatis sah: fungsi bisa memiliki semua turunan, lalu deret Taylor konvergen, tetapi tidak sama dengan fungsi. Contoh datar $e^{-1/x^2}$ dengan nilai nol di nol sudah dibuktikan di bab Taylor. R6 hlm. 301 perlu dibaca dengan koreksi ini.

### Real analitik

Fungsi disebut real analitik di titik $b$ apabila terdapat radius positif dan deret pangkat berpusat $b$ yang merepresentasikan fungsi pada lingkungan titik tersebut. Kata analitik berkaitan dengan analisis (penguraian). Ini lebih kuat daripada sifat $C^\infty$.

Jika suatu fungsi direpresentasikan oleh deret pangkat pada $|x-a|\lt R$, ia sebenarnya analitik di setiap titik interior. Untuk membuktikan, pilih $b$ dengan $|b-a|\lt R$. Ambil $\delta\gt 0$ sehingga $|b-a|+\delta\lt R$. Untuk $|h|\lt \delta$, gunakan binomial pada setiap suku:

```math
F(b+h)=\sum_{n=0}^\infty c_n
\sum_{k=0}^{n}\binom nk(b-a)^{n-k}h^k.
```

Jumlah nilai absolut dari seluruh suku dua indeks dibatasi oleh

```math
\sum_{n=0}^\infty |c_n|(|b-a|+|h|)^n,
```

yang konvergen absolut karena argumennya di bawah radius. Karena itu pengelompokan ulang suku sah (dengan teorema deret absolut dari bab deret numerik). Kita dapat mengumpulkan koefisien $h^k$:

```math
F(b+h)=\sum_{k=0}^\infty d_kh^k,
\qquad
d_k=\sum_{n=k}^\infty c_n\binom nk(b-a)^{n-k}.
```

Untuk memastikan tiap $d_k$ terdefinisi, pilih satu $h_0\ne0$ dengan $|h_0|\lt \delta$; jumlah absolut dua indeks pada $h_0$ membatasi setiap baris tetap $k$, setelah pembagian oleh $|h_0|^k$ yang tak nol. Maka setiap deret koefisien konvergen absolut.

Representasi baru adalah Taylor pada $b$ oleh hasil keunikan. Ia tidak dibuat dengan sekadar mengganti simbol pusat lama. Kita telah membuktikan pengelompokan melalui konvergensi absolut.

### Prinsip identitas lokal

Misalkan $F$ real analitik pada lingkungan $a$. Jika $F(a)=0$ namun $F$ tidak identik nol pada lingkungan tersebut, ada indeks terkecil $m$ dengan koefisien Taylor $c_m\ne0$. Faktor pangkat $h^m$:

```math
F(a+h)=h^m(c_m+c_{m+1}h+c_{m+2}h^2+\cdots).
```

Fungsi pada kurung kontinu dekat nol dan bernilai $c_m\ne0$ di nol. Maka ia tidak nol pada lingkungan yang cukup kecil. Jadi satu-satunya akar $F$ dekat $a$ ialah $a$ sendiri. Akar demikian disebut terisolasi.

Akibatnya, jika akar-akar berbeda dari $F$ mempunyai titik akumulasi pada suatu titik interior $a$, kontinuitas memberi $F(a)=0$. Bila ada koefisien Taylor tak nol, akar di $a$ akan terisolasi, kontradiksi. Jadi seluruh koefisien nol dan $F$ identik nol pada suatu lingkungan $a$.

Pada interval terbuka terhubung $I$, jika $F,G$ analitik dan sama pada suatu lingkungan, maka mereka sama pada seluruh $I$. Buktikan untuk $H=F-G$. Himpunan titik di $I$ tempat $H$ identik nol pada suatu lingkungan tidak kosong dan terbuka. Himpunan itu juga tertutup relatif dalam $I$: titik limit darinya memiliki akar yang berakumulasi (atau sudah merupakan anggota) dan pembuktian sebelumnya memberi lingkungan nol. Karena interval terhubung, himpunan tersebut sama dengan seluruh $I$.

Bila domain terputus, kesimpulan tidak melintasi celah. Tanpa analitik, identitas lokal gagal: fungsi mulus yang datar dapat sama dengan nol pada satu interval terbuka, tetapi berbeda dari nol di bagian lain. Sebagai contoh $F(x)=0$ untuk $x\le0$ dan $e^{-1/x^2}$ untuk $x\gt 0$ mulus pada real, namun tidak analitik di nol; fungsi nol dan $F$ berimpit pada $(-\infty,0)$ tetapi berbeda di sisi kanan.

## CII13.05 — Deret eksponensial, sinus dan kosinus secara rigor

### Radius tak hingga

Definisikan melalui deret pangkat

```math
E(x)=\sum_{n=0}^\infty \frac{x^n}{n!},
\qquad
S(x)=\sum_{n=0}^\infty(-1)^n\frac{x^{2n+1}}{(2n+1)!},
\qquad
C(x)=\sum_{n=0}^\infty(-1)^n\frac{x^{2n}}{(2n)!}.
```

Deret eksponensial beradius tak hingga dari uji rasio. Kedua deret trigonometrik mempunyai koefisien nol bergantian, sehingga rasio **koefisien berturut** tidak cocok. Akan tetapi pada setiap $x$ tetap, besar suku tak nol sinus memiliki rasio $x^2/[(2n+2)(2n+3)]\to0$, dan cosinus rasio $x^2/[(2n+1)(2n+2)]\to0$. Maka keduanya konvergen absolut pada seluruh real. Sebagai deret pangkat, radius masing-masing tak hingga.

Apakah ketiga fungsi yang baru didefinisikan benar-benar sama dengan fungsi dasar yang dikenal? Mari buktikan dengan dua pendekatan.

### Pendekatan Taylor dengan sisa

Eksponensial $e^x$ mempunyai turunan semua orde sama dengan dirinya. Koefisien Taylor pada nol ialah $1/n!$. Untuk $x$ tetap,

```math
|R_n(x)|\le e^{\max(0,x)}\frac{|x|^{n+1}}{(n+1)!}\to0.
```

Jadi $e^x=E(x)$. Untuk $\sin x,\cos x$, siklus turunan menghasilkan koefisien yang ditulis di atas. Semua turunan dibatasi satu dan sisa Lagrange $\le|x|^{n+1}/(n+1)!\to0$, sehingga fungsi dasar sama dengan deretnya.

Batas-batas ini juga seragam pada $[-B,B]$ jika mengganti $|x|$ dengan $B$ dan faktor eksponensial dengan $e^B$. Rasio batas berturut akhirnya $\le1/2$, memberi konvergensi.

### Pendekatan melalui ODE

Kini diferensiasi suku demi suku telah dibuktikan. Dari deret,

```math
E'=E,\qquad E(0)=1.
```

Karena fungsi dasar $e^x$ memenuhi persamaan yang sama, ambil $u=e^{-x}E(x)$. Turunannya $e^{-x}(E'-E)=0$, maka $u$ konstan satu. Jadi $E(x)=e^x$ tanpa harus memakai formula sisa Taylor sekali lagi.

Demikian pula,

```math
S'=C,\qquad C'=-S,\qquad
S(0)=0,\quad C(0)=1.
```

Bandingkan dengan sinus dan cosinus. Definisikan $p=S-\sin x$, $q=C-\cos x$. Maka $p'=q$, $q'=-p$, $p(0)=q(0)=0$.

```math
\frac{d}{dx}(p^2+q^2)=2pq-2qp=0.
```

Maka $p^2+q^2$ konstan nol. Kedua fungsi selisih nol untuk semua real. Ini pembuktian keunikan solusi sistem tersebut, bukan asumsi bahwa solusi yang tampak mirip pasti identik.

### Integrasi berulang dan kendali sisa

R7 memperlihatkan gagasan mendekati fungsi dengan integrasi berulang. Misalnya, jika $y'=y$ dan $y(0)=1$, FTC memberi

```math
y(x)=1+\int_0^x y(t)\,dt.
```

Substitusi kembali identitas yang sama ke integran:

```math
y(x)=1+x+\int_0^x\int_0^t y(s)\,ds\,dt.
```

Ulangi. Setelah mendapatkan polinom sampai orde $N$, sisa adalah integral berulang $N+1$ kali dari $y$.

Untuk $x$ di selang $[-B,B]$, andaikan $|y(t)|\le M$ pada selang tersebut (kontinuitas menjamin batas). Setelah satu integrasi dari nol ke $x$, besar integral dibatasi $M|x|$. Jika setelah $k$ integrasi batasnya $M|x|^k/k!$, integrasi berikutnya memberi $M|x|^{k+1}/(k+1)!$ dengan memperhitungkan orientasi $x\lt 0$ melalui nilai absolut.

Maka sisa setelah $N$ adalah $\le M|x|^{N+1}/(N+1)!$, menuju nol seragam di selang terbatas. Karena integral dari monom $x^k/k!$ adalah $x^{k+1}/(k+1)!$, polinom yang dihasilkan tepat $1+x+x^2/2!+\cdots+x^N/N!$.

Kita dapat memakai cara serupa untuk sistem sinus dan cosinus: integralkan $s'=c$, $c'=-s$, dan substitusi silih berganti. Setiap langkah menambah satu suku/pangkat sesuai kondisi awal, sementara sisa berupa integrasi berulang salah satu fungsi $s,c$ dengan tanda tertentu. Jika fungsi-fungsi ini terbatas oleh $M$ pada $[-B,B]$, batas sisa tetap $M|x|^{N+1}/(N+1)!$. Untuk fungsi dasar, $M=1$ cukup. Bukti ini memperlihatkan bahwa koefisien faktorial bukan hasil tebakan pola, melainkan akibat integrasi berulang.

### Menghitung dengan jaminan

Sebagai contoh, berapa jumlah suku deret eksponensial pada $x=1/2$ yang menjamin galat paling banyak $1/1000$?

Batas dari Taylor adalah $e^{1/2}(1/2)^{N+1}/(N+1)!$. Kita dapat mengambil $e^{1/2}\lt 2$ (misalnya $E(1/2)$ dibatasi geometri $\sum(1/2)^n=2$ dengan ketaksamaan ketat pada beberapa suku). Jika $N=3$ batas $2(1/2)^4/4!=1/192\gt 0.001$. Jika $N=4$ batas $2(1/2)^5/5!=1/1920\lt 0.001$, jadi lima suku cukup. Ini jaminan, bukan klaim orde minimum berdasarkan galat aktual.

Kita telah membuktikan representasi fungsi dasar dengan sisa yang menuju nol dan secara terpisah melalui diferensiasi deret pangkat. Kedua jalur konsisten dan memberi cara memeriksa hipotesis ketika memperkenalkan fungsi baru.

## Latihan bertahap

Bedakan radius dengan interval; untuk setiap radius hingga positif, periksa kedua ujung. Jika mengintegralkan atau mendiferensialkan deret, tulis domain interior yang dijamin, dan periksa ujung baru bila diminta.

### A. Radius dan interval (1–12)

1. Tentukan radius dan interval bagi $\sum_{n=0}^\infty (x-2)^n$.
2. Tentukan radius dan interval bagi $\sum_{n=1}^\infty(x+3)^n/n$.
3. Tentukan radius dan interval bagi $\sum_{n=1}^\infty(x-1)^n/n^2$.
4. Tentukan radius dan interval bagi $\sum_{n=1}^\infty(-1)^n(x-4)^n/n$.
5. Tentukan radius dan interval bagi $\sum_{n=0}^\infty n!x^n$.
6. Tentukan radius dan interval bagi $\sum_{n=0}^\infty (2x-1)^n/n!$.
7. Tentukan radius dan interval bagi polinom $1+3(x+2)-5(x+2)^2$ yang dipandang sebagai deret pangkat.
8. Buktikan bahwa setiap deret pangkat konvergen di pusatnya.
9. Jika deret berpusat 1 konvergen di $x=4$, apakah pasti konvergen di $x=-1$? Buktikan.
10. Jika deret berpusat 1 divergen di $x=3$, apakah pasti divergen di $x=-2$? Buktikan.
11. Jika deret berpusat nol konvergen di $x=2$, apakah pasti konvergen di $x=-2$? Berikan alasan.
12. Buat empat deret dengan pusat nol dan radius dua yang menunjukkan semua kemungkinan penyertaan ujung.

### B. Cauchy–Hadamard dan rasio (13–24)

13. Cari radius dan interval $\sum_{n=1}^\infty 5^n x^n/n^3$.
14. Cari radius dan interval $\sum_{n=1}^\infty n^2(x-2)^n/3^n$.
15. Untuk $c_n=2^{n^2}$, temukan radius $\sum c_n x^n$.
16. Untuk $c_n=2^{-n^2}$, temukan radius $\sum c_n x^n$.
17. Untuk $c_{2k}=4^k$, $c_{2k+1}=0$, cari radius dan interval $\sum c_n x^n$.
18. Untuk $c_n=3^n$ jika $n$ genap, $5^n$ jika ganjil, cari radius.
19. Jelaskan mengapa uji rasio koefisien gagal pada soal 17 tetapi uji akar berhasil.
20. Temukan radius dan interval $\sum_{n=0}^\infty (n+2)!(x+1)^n$.
21. Temukan radius dan interval $\sum_{n=0}^\infty (x-4)^n/(2^n n!)$.
22. Jika $|c_n|^{1/n}$ mempunyai limsup nol, buktikan radius tak hingga.
23. Jika $\limsup |c_n|^{1/n}=+\infty$, buktikan radius nol.
24. Jika radius $\sum_{n=1}^\infty c_nx^n$ adalah dua, apa radius $\sum n^4c_nx^n$? Jelaskan.

### C. Konvergensi seragam dan operasi (25–36)

25. Jika $|c_n|2^n\le3$, beri pembanding suku seragam bagi $|x|\le1$ dan batas galat ekor setelah indeks $N$.
26. Di mana $\sum_{n=0}^\infty x^n$ konvergen seragam: pada $[-1/2,1/2]$ atau $[0,1)$? Buktikan kegagalan pada salah satunya.
27. Buktikan konvergensi seragam $\sum_{n=1}^\infty x^n/n$ pada $[-b,b]$ untuk $0\lt b\lt 1$.
28. Integralkan $\sum_{n=0}^\infty(x-2)^n$ dari 2 ke $x$ untuk $|x-2|\lt 1$.
29. Diferensialkan $\sum_{n=1}^\infty x^n/n$ pada interior dan sederhanakan.
30. Jika $F(x)=\sum_{n=1}^\infty x^n/n^2$, tulis deret $F'$ dan tentukan interval konvergensi deret turunannya.
31. Untuk $F=\sum_{n=1}^\infty x^n/n$, tulis deret $\int_0^xF(t)dt$ dan tentukan interval konvergensi deret integralnya.
32. Hitung $\sum_{n=1}^\infty n/3^n$ melalui derivasi geometri.
33. Hitung $\sum_{n=1}^\infty n(n-1)/2^n$ melalui dua turunan geometri.
34. Hitung $\sum_{n=1}^\infty (n+1)/4^n$ melalui formula deret geometri dan turunannya.
35. Mengapa $\sqrt{x^2+1/n}$ menjadi contoh yang menolak diferensiasi limit seragam secara otomatis?
36. Jika $F=\sum c_nx^n$ beradius $R\gt 0$, jelaskan cara membuktikan deret turunan tidak dapat beradius lebih besar dari $R$.

### D. Taylor, analitik dan fungsi dasar (37–50)

37. Jika $F(x)=\sum_{n=0}^\infty c_n(x-3)^n$ beradius positif dengan $c_1=2,c_2=-4,c_5=3$, tentukan $F'(3),F''(3),F^{(5)}(3)$.
38. Buktikan keunikan koefisien deret pangkat yang mewakili fungsi pada lingkungan pusat.
39. Apakah dua fungsi mulus dengan seluruh turunan sama di nol pasti sama pada lingkungan nol? Berikan kontra contoh.
40. Uraikan $1/(1-x)$ menjadi deret berpusat $a=1/2$. Tentukan radiusnya.
41. Jika $F(a)=0$ dan Taylor lokal memiliki koefisien pertama tak nol pada orde tiga, buktikan akar $a$ terisolasi.
42. Jika fungsi analitik $F$ pada $(-1,1)$ bernilai nol di setiap titik $1/(n+2)$, apakah ia identik nol? Buktikan melalui prinsip identitas.
43. Beri contoh dua fungsi analitik pada domain tak terhubung yang berimpit di satu komponen tetapi berbeda pada komponen lain.
44. Buktikan radius tak hingga dari $\sum x^n/n!$ dengan rasio.
45. Buktikan radius tak hingga deret $\sum(-1)^n x^{2n+1}/(2n+1)!$ tanpa mengambil rasio koefisien yang banyak nol.
46. Jika $E=\sum x^n/n!$, buktikan $E'=E$ dan $E=e^x$ melalui ODE.
47. Jika $S,C$ ditentukan dari deret sinus dan cosinus, buktikan sistem $S'=C,C'=-S$ dan identitas $S^2+C^2=1$.
48. Untuk fungsi $y'=y$ dan $y(0)=1$, lakukan dua substitusi integral berulang sehingga tampak polinom $1+x+x^2/2$ dan sisa integral tiga kali.
49. Untuk fungsi yang dibatasi $M$ di $[-B,B]$, buktikan bahwa integral berulang $k$ kali dari nol mempunyai besar paling banyak $M|x|^k/k!$.
50. Pilih satu orde Taylor cosinus pada $x=1$ yang menjamin galat absolut $\lt 10^{-4}$ menggunakan batas sisa faktorial. Nyatakan polinomnya.

## Solusi latihan

1. Geometrik rasio $x-2$, konvergen bila $|x-2|\lt 1$. Ujung 1 dan 3 menghasilkan rasio $-1,1$, keduanya divergen. $R=1$, interval $(1,3)$.
2. Radius satu dari uji akar/rasio. Ujung $x=-4$ memberi $(-1)^n/n$ konvergen kondisional, $x=-2$ memberi harmonik divergen. Interval $[-4,-2)$.
3. Radius satu, ujung nol dan dua memberi $\sum(-1)^n/n^2$ dan $\sum1/n^2$, keduanya konvergen absolut. Interval $[0,2]$.
4. Radius satu. Ujung $x=3$ memberi harmonik (dua faktor tanda saling hapus); ujung $x=5$ memberi alternating harmonic. Interval $(3,5]$.
5. Untuk $x\ne0$, rasio suku absolut $(n+1)|x|\to\infty$. Pusat nol konvergen dengan nilai satu. $R=0$, interval $\{0\}$.
6. Pusat $a=1/2$, suku $(2(x-1/2))^n/n!$. Rasio absolut $2|x-1/2|/(n+1)\to0$ bagi setiap $x$. Radius tak hingga, seluruh real.
7. Koefisien setelah derajat dua semua nol. Radius tak hingga, seluruh real.
8. Suku $n\ge1$ lenyap pada $x=a$; suku $n=0$ adalah konstanta $c_0$. Deret konvergen ke $c_0$.
9. Ya. Jarak titik pertama ke pusat tiga, titik kedua dua. Konvergensi pada jarak tiga memaksa konvergensi absolut pada seluruh jarak lebih kecil.
10. Ya. Jarak titik divergen ke pusat dua, jarak titik $-2$ tiga. Jika titik $-2$ konvergen, titik berjarak dua harus konvergen absolut, kontradiksi.
11. Tidak pasti: keduanya sama-sama berjarak dua dari pusat. Ambil $\sum_{n=1}^\infty(-1)^n(x/2)^n/n$; di $2$ alternating harmonic konvergen, di $-2$ harmonik divergen.
12. Gunakan $(x/2)^n$ (keduanya divergen), $(x/2)^n/n^2$ (keduanya absolut), $(x/2)^n/n$ (hanya ujung $-2$), $(-1)^n(x/2)^n/n$ (hanya ujung $2$). Masing-masing mempunyai radius dua.
13. Akar koefisien $5/n^{3/n}\to5$, $R=1/5$. Pada kedua ujung suku absolut $1/n^3$, konvergen. Interval $[-1/5,1/5]$.
14. Akar koefisien $n^{2/n}/3\to1/3$, $R=3$. Ujung $x=-1,5$ menghasilkan suku dengan besar $n^2$, divergen. Interval $(-1,5)$.
15. Akar ke-$n$ koefisien $2^n\to\infty$, sehingga radius nol.
16. Akar $2^{-n}\to0$, sehingga radius tak hingga.
17. Akar ke-$2k$ koefisien $4^{k/(2k)}=2$, akar indeks ganjil nol. Limsup dua, radius $1/2$. Pada ujung $\pm1/2$ suku genap satu, divergen. Interval $(-1/2,1/2)$.
18. Akar koefisien genap tiga, ganjil lima. Limsup lima, radius $1/5$.
19. Setiap koefisien ganjil nol, sehingga pembagi dalam rasio berturut menjadi nol pada tak berhingga indeks. Akar ke-$n$ tetap didefinisikan pada koefisien nol dengan nilai nol; limsup tetap dapat ditemukan.
20. Rasio besar suku ekor untuk $x\ne-1$ ialah $(n+3)|x+1|\to\infty$, sehingga radius nol, interval $\{-1\}$.
21. Rasio absolut $|x-4|/[2(n+1)]\to0$ bagi setiap $x$. Radius tak hingga, interval seluruh real.
22. Pada $x\ne a$, limsup akar suku $|x-a|\cdot0=0\lt 1$, maka uji akar konvergen absolut. Pusat otomatis konvergen. Jadi radius tak hingga.
23. Pada $x\ne a$, limsup akar suku $+\infty$, ada subbarisan akar lebih besar dari dua, sehingga suku tidak menuju nol. Hanya pusat konvergen, radius nol.
24. $|n^4c_n|^{1/n}=n^{4/n}|c_n|^{1/n}$. Faktor pertama menuju satu, sehingga limsup akar sama, radius tetap dua.
25. $|c_nx^n|\le3(|x|/2)^n\le3(1/2)^n$. Ekor setelah $N$ paling banyak $3(1/2)^{N+1}/(1-1/2)=3/2^N$ secara seragam.
26. Pada selang tertutup, suku mutlak $\le2^{-n}$, uji M memberi seragam. Pada $[0,1)$, calon jumlah $1/(1-x)$ tidak terbatas, sedangkan setiap jumlah parsial polinom terbatas oleh $N+1$ pada interval itu. Limit seragam dari fungsi-fungsi terbatas pada interval akan terbatas (pilih satu aproksimasi dengan galat &lt;1), kontradiksi.
27. $|x^n/n|\le b^n/n\le b^n$ untuk $|x|\le b$. Pembanding geometrik konvergen.
28. $\sum_{n=0}^\infty (x-2)^{n+1}/(n+1)=-\ln(1-(x-2))=-\ln(3-x)$ pada $|x-2|\lt 1$.
29. $F'(x)=\sum_{n=1}^\infty x^{n-1}=1/(1-x)$ pada $|x|\lt 1$.
30. $F'=\sum_{n=1}^\infty x^{n-1}/n$ untuk $|x|\lt 1$. Radius satu. Di $x=1$ harmonik divergen; di $x=-1$ alternating harmonic konvergen kondisional. Interval deret turunan $[-1,1)$.
31. Antiturunan dengan nilai nol di pusat ialah $\sum_{n=1}^\infty x^{n+1}/[n(n+1)]$ pada $|x|\lt 1$. Radius sama. Kedua ujung konvergen absolut, pembanding $1/n^2$. Interval deret integral $[-1,1]$; identitas antiturunan tepat di ujung memerlukan argumen tambahan, bukan diberikan otomatis oleh operasi interior.
32. $x/(1-x)^2$ pada $x=1/3$ memberi $(1/3)/(4/9)=3/4$.
33. Turunan kedua geometri $\sum_{n=2}^\infty n(n-1)x^{n-2}=2/(1-x)^3$. Kalikan $x^2$, lalu $x=1/2$. Hasil $(1/4)\cdot2/(1/8)=4$.
34. $\sum_{n=1}^\infty n x^n=x/(1-x)^2$ dan $\sum_{n=1}^\infty x^n=x/(1-x)$. Pada $x=1/4$, jumlah $4/9+1/3=7/9$.
35. Semua fungsi pendekatan terdiferensialkan dan selisih terhadap $|x|$ dibatasi $1/\sqrt n$ pada seluruh selang, sehingga konvergen seragam. Tetapi limit $|x|$ tidak memiliki turunan di nol (kemiringan kiri dan kanan berbeda). Konvergensi seragam fungsi tidak cukup untuk diferensiasi suku demi suku.
36. Andaikan deret turunan konvergen di $t_1$ dengan $|t_1|\gt R$. Maka $|nc_nt_1^{n-1}|\le M$. Bagi $|t|\lt |t_1|$, $|c_nt^n|\le M|t_1|(|t|/|t_1|)^n/n$. Pembanding konvergen. Pilih $R\lt |t|\lt |t_1|$, kontradiksi.
37. $F'(3)=1!c_1=2$, $F''(3)=2!c_2=-8$, $F^{(5)}(3)=5!c_5=360$.
38. Diferensiasi suku demi suku sah dalam radius positif. Turunan orde $k$ pada pusat tepat $k!c_k$, sehingga semua koefisien dipaksa oleh turunan fungsi. Deret lain yang mewakili fungsi sama mempunyai turunan sama, maka koefisien sama.
39. Tidak. Fungsi nol dan fungsi $f(x)=e^{-1/x^2}$ bagi $x\ne0$, $f(0)=0$, mempunyai seluruh turunan nol di nol, tetapi berbeda pada setiap $x\ne0$.
40. Tulis $x=1/2+h$. $1/(1-x)=2/(1-2h)=\sum_{n=0}^\infty 2^{n+1}(x-1/2)^n$ untuk $|x-1/2|\lt 1/2$. Radius $1/2$.
41. Taylor lokal $F(a+h)=h^3[c_3+c_4 h+\cdots]$, dengan $c_3\ne0$. Bagian kurung kontinu di nol dan bernilai nonnol, sehingga tidak lenyap di sekitar nol. Untuk $h\ne0$ cukup kecil, seluruh produk nonnol; akar $a$ terisolasi.
42. Titik berbeda $1/(n+2)$ menuju nol yang berada di dalam domain. Prinsip identitas menunjukkan seluruh koefisien Taylor di nol lenyap (jika ada koefisien nonnol, akar nol terisolasi). Jadi $F=0$ pada suatu lingkungan nol, lalu pada seluruh interval terhubung $(-1,1)$.
43. Pada $I=(-2,-1)\cup(1,2)$, tetapkan $F=0$ pada seluruh domain dan $G=0$ pada $(-2,-1)$ serta $G=1$ pada $(1,2)$. Keduanya lokal polinom konstan dan analitik. Berimpit pada satu komponen tetapi berbeda pada komponen kedua.
44. Rasio besar suku $|x|/(n+1)\to0$ untuk semua $x$ tetap. Uji rasio memberi konvergensi absolut, jadi radius tak hingga.
45. Rasio besar suku tak nol berurutan (hitung indeks $n$ pada jumlah sinus) ialah $x^2/[(2n+2)(2n+3)]\to0$ bagi $x\ne0$. Pusat nol konvergen. Maka radius tak hingga tanpa membagi koefisien nol.
46. Deret beradius tak hingga, sehingga $E'(x)=\sum_{n=1}^\infty nx^{n-1}/n!=\sum_{k=0}^\infty x^k/k!=E(x)$. $E(0)=1$. Turunkan $e^{-x}E(x)$, hasil nol. Nilai pada nol satu, jadi $E=e^x$.
47. Turunkan deret sinus dan cosinus suku demi suku: $S'=C$, $C'=-S$. Maka $(S^2+C^2)'=2SC-2CS=0$. Nilai di nol $0^2+1^2=1$, jadi identitas berlaku.
48. Tulis $y(x)=1+\int_0^x y(t)dt$. Ganti $y(t)=1+\int_0^t y(s)ds$, menghasilkan $1+x+\int_0^x\int_0^t y(s)dsdt$. Ganti lagi $y(s)$ dengan $1+\int_0^s y(u)du$. Suku konstanta yang terintegrasi dua kali menjadi $x^2/2$; sisa tiga integral berulang dari $y$.
49. Untuk satu integral, $|\int_0^x f(t)dt|\le M|x|$. Andaikan batas pada langkah $k$ adalah $M|x|^k/k!$. Integrasikan fungsi hasil langkah tersebut dari 0 ke $x$ dan perhitungkan orientasi jika $x\lt 0$. Batas $M\int_0^{|x|}s^k/k!\,ds=M|x|^{k+1}/(k+1)!$. Induksi selesai.
50. Taylor cosinus orde tujuh sama dengan orde enam, karena koefisien ganjil nol. Sisa dibatasi $1/8!\lt 10^{-4}$. Polinom $1-x^2/2!+x^4/4!-x^6/6!$; pada $x=1$ nilai $1-1/2+1/24-1/720$. 

## Evaluasi mandiri

1. Buktikan teorema bentuk radius: jika deret konvergen pada jarak $t_0\gt 0$ dari pusat, maka konvergen absolut pada seluruh jarak lebih kecil. Jelaskan konsekuensi radius nol, hingga, dan tak hingga.
2. Untuk koefisien $c_n=2^n/n$ jika $n$ genap dan $4^n/n$ jika $n$ ganjil ($n\ge1$), cari radius dan interval konvergensi.
3. Buktikan rumus Cauchy–Hadamard melalui uji akar, termasuk $L=0,\infty$ dan alasan ujung tidak ditentukan.
4. Misalkan $F(x)=\sum c_nx^n$ memiliki radius $R\gt 0$. Buktikan konvergensi seragam pada $[-b,b]$ untuk setiap $0\lt b\lt R$, lengkap dengan batas ekor.
5. Buktikan termwise differentiation pada interior: jangan hanya mengambil limit turunan, tetapi gunakan keuniforman deret turunan dan FTC. 
6. Buktikan deret integral dan deret asal memiliki radius sama dengan metode kontradiksi boundedness suku. Berikan contoh interval ujung berubah.
7. Buktikan bahwa fungsi yang direpresentasikan oleh deret pangkat berjari-jari positif adalah Taylor pada pusat, dan analitik pada setiap titik interior (recenter dengan konvergensi absolut).
8. Buktikan prinsip identitas lokal untuk fungsi real analitik: jika akar berbeda berakumulasi pada titik interior, fungsi identik nol dekat titik itu. Jelaskan mengapa argumen gagal pada fungsi mulus datar.
9. Buktikan deret eksponensial dan deret sinus/kosinus merepresentasikan fungsi dasar melalui ODE dan keunikan yang dibuktikan langsung.
10. Untuk $x=1$, ambil Taylor eksponensial hingga orde $N=6$. Tentukan batas sisa yang dijamin menggunakan $e\lt 3$ dan putuskan apakah galat $\lt 10^{-3}$ terjamin. Buktikan bound $e\lt 3$ dari deret, tanpa memakai nilai desimal $e$.

## Solusi evaluasi

1. Misalkan koefisien deret $c_n$, pusat $a$, dan konvergen ketika $x-a=t_*$ dengan $|t_*|=t_0$. Besar suku $|c_nt_*^n|$ terbatas oleh $M$. Untuk $|t|\lt t_0$, $|c_nt^n|\le M(|t|/t_0)^n$, pembanding geometrik konvergen. Jika suatu titik divergen, titik yang lebih jauh tidak mungkin konvergen. Supremum jarak konvergensi $R$ menentukan interior absolut dan eksterior divergen. $R=0$ berarti hanya pusat; $R=\infty$ berarti seluruh real; $0\lt R\lt \infty$ berarti kedua ujung $a\pm R$ masih harus diuji.
2. Akar koefisien genap $2/n^{1/n}\to2$, ganjil $4/n^{1/n}\to4$. Limsup empat, radius $1/4$. Di $x=1/4$, suku genap $(1/2)^n/n$ dan suku ganjil $1/n$; subjumlah ganjil divergen. Di $x=-1/4$, suku genap sama positif dan membentuk deret konvergen absolut, suku ganjil $-1/n$ yang divergen ke negatif tak hingga. Maka kedua ujung divergen, interval $(-1/4,1/4)$.
3. Untuk $t=x-a\ne0$, limsup akar suku $|t|L$. Jika $0\lt L\lt \infty$, uji akar memberi konvergensi absolut ketika $|t|L\lt 1$ dan divergensi ketika $|t|L\gt 1$, sehingga $R=1/L$. Jika $L=0$, hasil kali nol untuk semua jarak berhingga; radius tak hingga. Jika $L=\infty$, setiap jarak positif memberi limsup akar tak hingga dan suku gagal menuju nol; radius nol. Jika $|t|=R$ pada radius hingga positif, limsup akar tepat satu, sehingga uji tidak menentukan. Deret $x^n$ dan $x^n/n^2$ menunjukkan hasil ujung berbeda.
4. Pilih $r$ dengan $b\lt r\lt R$. Karena konvergensi pada $r$, $|c_n|r^n$ terbatas $M$. Maka $\sup_{|x|\le b}|c_nx^n|\le M(b/r)^n$. Uji M dengan pembanding geometri memberi konvergensi seragam. Batas ekor setelah $N$ adalah $M(b/r)^{N+1}/(1-b/r)$ yang tidak bergantung pada $x$. Semua selang kompak interior termuat dalam suatu selang simetris demikian.
5. Di $[-b,b]$, pilih $r$ lebih besar dan batas $|c_n|r^n\le M$. Suku turunan dibatasi $(M/r)n(b/r)^{n-1}$; deret pembanding konvergen (rasio menuju $b/r\lt 1$). Maka turunan jumlah parsial $S_N'$ konvergen seragam ke suatu fungsi kontinu $G$. Karena $S_N(x)=c_0+\int_0^xS_N'(t)dt$, limit seragam membolehkan limit melewati integral. Jadi $F(x)=c_0+\int_0^x G(t)dt$ dan FTC memberi $F'=G$.
6. Integral termwise telah konvergen pada interior radius asal. Andaikan ia konvergen pada $x_1$ di luar radius, sehingga $|c_nx_1^{n+1}/(n+1)|\le M$. Bagi $|x|\lt |x_1|$,

```math
|c_nx^n|\le \frac{M}{|x_1|}(n+1)(|x|/|x_1|)^n.
```

   Deret pembanding konvergen karena faktor polinomial tidak mengalahkan geometri. Pilih titik dengan $R\lt |x|\lt |x_1|$, kontradiksi. Maka radius sama. Contoh $\sum_{n=0}^\infty x^n$ divergen di kedua ujung $\pm1$; deret integral $\sum_{n=1}^\infty x^n/n$ konvergen di $-1$ dan divergen di 1.

7. Diferensiasi berulang sah dan radius tetap positif. Di pusat $a$, turunan orde $k$ tepat $k!c_k$, sehingga koefisien Taylor unik. Untuk titik interior $b$, pilih $\delta\gt 0$ dengan $|b-a|+\delta\lt R$ dan gunakan ekspansi binomial $(b-a+h)^n$. Jumlah nilai absolut semua suku dua indeks dibatasi $\sum |c_n|(|b-a|+|h|)^n$ konvergen pada $|h|\lt \delta$. Maka pengelompokan menurut pangkat $h$ sah, membentuk deret pangkat berpusat $b$ yang mewakili fungsi. Jadi analitik pada interior.
8. Jika akar berdatangan menuju $a$, kontinuitas memberi $F(a)=0$. Andaikan ada koefisien pertama nonnol pada orde $m$. Deret lokal dapat ditulis $F(a+h)=h^m H(h)$, dengan $H$ kontinu dan $H(0)=c_m\ne0$. Maka $H(h)\ne0$ dekat nol, sehingga akar $a$ terisolasi, kontradiksi. Jadi seluruh koefisien nol dan fungsi identik nol dekat $a$. Fungsi mulus datar memiliki semua koefisien Taylor nol tetapi tidak direpresentasikan oleh deretnya, sehingga langkah terakhir gagal jika analitik tidak diasumsikan.
9. Deret yang diberikan beradius tak hingga, dan turunan suku demi suku memberi $E'=E$, $E(0)=1$, serta $S'=C,C'=-S,S(0)=0,C(0)=1$. Untuk eksponensial, $(e^{-x}E(x))'=0$, konstanta awal satu, sehingga $E=e^x$. Untuk sinus/cosinus, definisikan $p=S-\sin x$, $q=C-\cos x$. Maka $p'=q,q'=-p,p(0)=q(0)=0$. Turunan $p^2+q^2$ nol dan nilai awal nol, sehingga $p=q=0$ pada seluruh real. Deret mewakili fungsi-fungsi dasar.
10. Dari deret yang sudah dibuktikan mewakili $e$, $e=1+1+\sum_{n=2}^\infty1/n!$. Untuk $n\ge2$, $n!\ge2^{n-1}$, dengan ketaksamaan ketat pada $n\ge3$, sehingga $\sum_{n=2}^\infty1/n!\lt \sum_{n=2}^\infty1/2^{n-1}=1$. Jadi $e\lt 3$. Lagrange orde enam pada $x=1$ memberi $|R_6|\le e/7!\lt 3/5040=1/1680\lt 10^{-3}$. Galat terjamin kurang dari target.

## Ringkasan dan audit belajar

Deret pangkat adalah deret numerik pada setiap titik variabel. Radiusnya memisahkan wilayah absolut interior dan divergensi eksterior. Cauchy–Hadamard menggunakan limsup akar koefisien; rumus rasio hanya berlaku dengan hipotesis tertentu, terutama koefisien nonnol pada ekor. Kedua ujung harus diuji secara independen.

Pada setiap selang kompak interior, uji M geometri memberi konvergensi seragam. Integrasi suku demi suku mengikuti limit seragam, sedangkan diferensiasi memerlukan kontrol deret turunan dan FTC. Radius operasi tetap sama tetapi interval ujung dapat berubah.

Fungsi yang direpresentasikan oleh deret pangkat memiliki koefisien Taylor unik dan real analitik di setiap titik interior. Prinsip identitas membutuhkan representasi lokal deret pangkat, bukan hanya keberadaan turunan. Eksponensial, sinus dan cosinus dibuktikan melalui sisa Taylor, ODE unik, serta kendali integral berulang.

**Batas cakupan sumber:** R4 Bab 24 hlm. 513–525 dan Bab 27 hlm. 560–563 juga membahas operasi produk, invers, batas konvergensi, fungsi kompleks, serta teorema analitik lanjut. Bagian ini menyelesaikan fondasi deret pangkat real, bukan semua teori kompleks atau seluruh operasi aljabar deret. R6 hlm. 287–301 menekankan kemiripan deret pangkat dengan polinom; perbedaan pentingnya ialah operasi tak hingga baru sah dengan hipotesis konvergensi yang tepat, dan konvergensi Taylor sendiri belum menjamin representasi fungsi.
