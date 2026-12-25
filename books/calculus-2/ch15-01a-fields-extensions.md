# Bab 15.1 A — Lapangan bilangan, perluasan dan batas aturan aljabar

Selama mempelajari kalkulus kita memakai bilangan rasional, real dan kompleks. Masing-masing memiliki penjumlahan, perkalian, pengurangan, serta pembagian oleh unsur bukan nol.

Tetapi sifat-sifat tersebut dapat dinyatakan tanpa terlebih dahulu menentukan apakah unsur-unsurnya berupa bilangan real.

Pada bab ini kita mengabstraksi aturan tersebut agar dapat membedakan sifat yang berlaku untuk semua sistem aritmetika dari sifat yang khusus bagi bilangan real.

## 1. Lapangan, karakteristik dan urutan

### Definisi lapangan

Lapangan (bahasa Inggris *field*) adalah himpunan $F$ yang diberi dua operasi biner, penjumlahan dan perkalian, dengan beberapa aturan.

Operasi biner adalah fungsi dari $F\times F$ ke $F$: menggabungkan dua unsur selalu menghasilkan unsur di dalam himpunan itu. Ini disebut ketertutupan operasi.

Aksioma lapangan adalah:

- Penjumlahan asosiatif: $(a+b)+c=a+(b+c)$.
- Ada identitas penjumlahan $0$, dengan $a+0=a$.
- Setiap $a$ mempunyai invers penjumlahan $-a$, dengan $a+(-a)=0$.
- Penjumlahan komutatif: $a+b=b+a$.
- Perkalian asosiatif: $(ab)c=a(bc)$.
- Ada identitas perkalian $1\ne0$, dengan $a\cdot1=a$.
- Setiap $a\ne0$ mempunyai invers perkalian $a^{-1}$, dengan $aa^{-1}=1$.
- Perkalian komutatif: $ab=ba$.
- Perkalian distributif terhadap penjumlahan: $a(b+c)=ab+ac$.

Kata *asosiatif* berasal dari gagasan pengelompokan, *komutatif* dari gagasan pertukaran, dan *distributif* dari gagasan pembagian. Aturan ini menyatakan secara terpisah apakah pengelompokan, pertukaran, dan penyebaran perkalian sah.

Kata *aksioma* berasal dari Yunani *axiōma*, hal yang dianggap layak diterima sebagai dasar. Aksioma lapangan bukan teorema tentang setiap himpunan; ia adalah syarat untuk suatu struktur agar disebut lapangan.

Bilangan rasional $\mathbb Q$, real $\mathbb R$, dan kompleks $\mathbb C$ adalah contoh lapangan dengan operasi biasa.

Bilangan bulat $\mathbb Z$ bukan lapangan karena unsur 2 tidak memiliki invers perkalian di dalam $\mathbb Z$.

### Akibat aksioma, bukan aksioma tambahan

Contoh penting: $a\cdot0=0$.

Dari distributivitas,

```math
a\cdot0=a(0+0)=a\cdot0+a\cdot0.
```

Tambahkan invers penjumlahan dari $a\cdot0$ pada kedua ruas. Diperoleh $a\cdot0=0$.

Selanjutnya, jika $ab=0$ dan $a\ne0$, kalikan kedua ruas dengan $a^{-1}$:

```math
b=(a^{-1}a)b=a^{-1}(ab)=a^{-1}0=0.
```

Jadi lapangan tidak mempunyai pembagi nol: dua unsur tidak nol tidak dapat menghasilkan nol saat dikalikan.

Kita juga memperoleh aturan pembatalan. Jika $ax=ay$ dan $a\ne0$, maka $a(x-y)=0$, sehingga $x=y$.

Identitas dan invers unik. Misalnya jika $b,c$ keduanya invers perkalian dari $a\ne0$, maka $b=b(ac)=(ba)c=c$. Keunikan identitas penjumlahan dan invers penjumlahan dibuktikan serupa.

### Struktur yang berbeda representasi

Pertimbangkan himpunan pasangan diagonal $D=\{(x,x):x\in\mathbb R\}$. Gunakan operasi koordinat demi koordinat:

```math
(x,x)+(y,y)=(x+y,x+y),\qquad
(x,x)(y,y)=(xy,xy).
```

Identitasnya $(0,0)$ dan $(1,1)$. Invers unsur bukan nol $(x,x)$ ialah $(1/x,1/x)$.

Semua aksioma diwarisi dari struktur real. Pemetaan $x\mapsto(x,x)$ merupakan bijeksi yang mempertahankan kedua operasi. Ini menunjukkan bahwa lapangan adalah struktur aljabar; representasi objek tidak harus sama dengan bilangan real untuk memiliki perilaku lapangan yang sama.

### Karakteristik

Pada lapangan $F$, tulis

```math
n\cdot1=\underbrace{1+\cdots+1}_{n\text{ kali}}.
```

Bilangan $n$ pada ruas kiri adalah bilangan asli biasa yang menghitung pengulangan. Ia belum tentu sama dengan objek bilangan bulat biasa di dalam $F$.

Distributivitas memberi

```math
(m\cdot1)(n\cdot1)=(mn)\cdot1.
```

Jika tidak ada $n\gt 0$ dengan $n\cdot1=0$, karakteristik lapangan didefinisikan sebagai nol.

Jika ada, ambil bilangan positif terkecil $p$ dengan $p\cdot1=0$. Bilangan ini tidak mungkin satu karena $1\ne0$.

Andaikan $p$ komposit, sehingga $p=mn$ dengan $1\lt m,n\lt p$. Maka $(m\cdot1)(n\cdot1)=0$. Karena lapangan tidak memiliki pembagi nol, salah satu faktor harus nol. Ini bertentangan dengan minimalitas $p$.

Jadi karakteristik lapangan adalah nol atau bilangan prima.

Kata *karakteristik* berarti sifat pembeda suatu struktur. Di sini ia mengukur kapan pengulangan penjumlahan identitas perkalian pertama kali kembali menjadi nol.

Pada karakteristik nol, pemetaan bilangan bulat $n\mapsto n\cdot1$ (dengan invers penjumlahan untuk $n\lt 0$) injektif. Ia mempertahankan penjumlahan dan perkalian. Karena $q\cdot1\ne0$ untuk bilangan bulat $q\ne0$, pemetaan diperluas ke salinan bilangan rasional melalui $p/q\mapsto(p\cdot1)(q\cdot1)^{-1}$. Persamaan dua pecahan diverifikasi dengan perkalian silang.

Jika lapangan berhingga, barisan $1,2\cdot1,3\cdot1,\ldots$ hanya dapat mengambil sejumlah berhingga nilai. Dua nilai dengan indeks berbeda $m\gt n$ harus sama, sehingga $(m-n)\cdot1=0$. Maka lapangan berhingga memiliki karakteristik prima.

Untuk karakteristik dua, $1+1=0$. Dari distributivitas, $x+x=(1+1)x=0$ untuk semua $x$. Sebaliknya, jika ada $x\ne0$ dengan $x+x=0$, kalikan persamaan dengan $x^{-1}$ untuk memperoleh $1+1=0$.

### Lapangan berhingga dengan dua atau tiga unsur

Dalam aritmetika modulo bilangan prima $p$, dua bilangan bulat dianggap ekuivalen jika selisihnya habis dibagi $p$. Kelas ekuivalensi ditulis $[a]$. Penjumlahan dan perkalian didefinisikan

```math
[a]+[b]=[a+b],\qquad [a][b]=[ab].
```

Definisi ini tidak tergantung pemilihan wakil: jika $a-a'$ dan $b-b'$ kelipatan $p$, maka selisih jumlah dan selisih hasil kali juga kelipatan $p$.

Aksioma asosiatif, komutatif dan distributif diwarisi dari bilangan bulat. Setiap unsur bukan nol mempunyai invers jika $p$ prima: untuk $a$ tidak habis dibagi $p$, identitas Bézout memberi bilangan bulat $u,v$ dengan $ua+vp=1$. Akibatnya $[u][a]=[1]$.

Jadi $\mathbb F_p=\mathbb Z/p\mathbb Z$ adalah lapangan karakteristik $p$.

Untuk $\mathbb F_2=\{0,1\}$, penjumlahan memenuhi $1+1=0$, dan $1\cdot1=1$.

Untuk $\mathbb F_3=\{0,1,2\}$, $2+2=1$ dan $2\cdot2=1$. Invers perkalian 2 adalah 2.

Berbeda dengan itu, modulo 4 bukan lapangan. Unsur $[2]\ne[0]$ tetapi $[2]^2=[4]=[0]$. Ia mempunyai pembagi nol dan tidak mungkin mempunyai invers perkalian.

### Empat unsur tidak sama dengan modulo empat

Kita dapat membuat lapangan empat unsur, tetapi bukan melalui aritmetika modulo 4.

Ambil simbol $u$ yang memenuhi $u^2+u+1=0$ di atas $\mathbb F_2$. Karena tanda minus sama dengan plus dalam karakteristik dua, hubungan ini adalah $u^2=u+1$.

Polinomial $t^2+t+1$ tidak memiliki akar dalam $\mathbb F_2$: substitusi 0 dan 1 masing-masing memberi 1. Jadi polinomial itu irreducible, yakni tidak dapat difaktorkan menjadi dua polinomial nonkonstan berkoefisien dalam lapangan tersebut.

Ambil semua bentuk $a+bu$ dengan $a,b\in\mathbb F_2$. Penjumlahan koefisien dilakukan modulo 2. Perkalian dikembangkan, lalu $u^2$ diganti $u+1$.

Secara formal, ini adalah hasil bagi polinomial $\mathbb F_2[t]/(t^2+t+1)$. Setiap polinomial dapat dibagi dengan polinomial monik derajat dua tersebut sehingga sisa unik berbentuk $a+bt$. Mengganti suatu wakil dengan polinomial yang berbeda sebesar kelipatan $t^2+t+1$ tidak mengubah sisa penjumlahan atau perkalian. Maka asosiativitas dan distributivitas diwarisi dari operasi polinomial.

Unsur-unsurnya tepat $0,1,u,1+u$. Selain $1^{-1}=1$, perhatikan

```math
u(1+u)=u+u^2=u+(u+1)=1.
```

Maka $u^{-1}=1+u$ dan $(1+u)^{-1}=u$. Semua unsur bukan nol memiliki invers.

Lapangan ini ditulis $\mathbb F_4$ atau $\operatorname{GF}(4)$. Karakteristiknya dua, bukan empat. Jumlah unsur dan karakteristik merupakan dua besaran berbeda.

### Lapangan terurut

Suatu lapangan terurut dilengkapi himpunan unsur positif $P$, dengan sifat berikut:

- Untuk setiap $a$, tepat satu dari $a=0$, $a\in P$, atau $-a\in P$ berlaku.
- Bila $a,b\in P$, maka $a+b\in P$.
- Bila $a,b\in P$, maka $ab\in P$.

Himpunan $P$ disebut kerucut positif. Kata *kerucut* mengacu pada sifat ketertutupan yang mengatur arah positif; kita tidak perlu membayangkan benda tiga dimensi.

Definisikan $a\gt b$ jika $a-b\in P$. Dengan aksioma, relasi ini terurut total dan kompatibel dengan penjumlahan serta perkalian unsur positif.

Sebagai contoh, bila $a\gt  b$, maka $(a+c)-(b+c)=a-b\in P$, sehingga $a+c\gt b+c$. Jika juga $c\gt 0$, maka $(a-b)c\in P$, sehingga $ac\gt bc$.

Untuk setiap $a\ne0$, tepat satu dari $a,-a$ positif. Kuadratnya adalah $a^2=(-a)^2$, sehingga $a^2\gt 0$. Khususnya $1=1^2\gt 0$.

Penjumlahan berulang dari 1 selalu positif, tidak pernah nol. Maka lapangan terurut memiliki karakteristik nol.

Konsekuensinya, tidak ada lapangan berhingga yang dapat dijadikan lapangan terurut.

Bilangan kompleks juga tidak dapat dijadikan lapangan terurut. Jika ada kerucut positif kompatibel, maka $i^2=-1\gt 0$. Tetapi $1\gt 0$ memaksa $-1\lt 0$. Kontradiksi.

Lapangan pasangan diagonal di atas dapat diurutkan dengan $P_D=\{(x,x):x\gt 0\}$.

### Urutan, sifat Archimedean dan kelengkapan

Lapangan terurut disebut Archimedean jika untuk setiap $x\gt 0$ dan setiap $y$ dalam lapangan, terdapat bilangan asli $n$ sehingga $(n\cdot1)x\gt y$.

Nama Archimedean merujuk pada Archimedes dan gagasan bahwa kelipatan suatu besaran positif dapat melebihi besaran tetap mana pun.

$\mathbb Q$ memiliki sifat ini. Misalnya jika $x\gt 0$ dan $y/x$ rasional, kita dapat memilih bilangan asli yang lebih besar dari hasil bagi tersebut. Tetapi aksioma terurut sendiri tidak memaksa sifat Archimedean.

Sebagai contoh, pertimbangkan lapangan fungsi rasional $\mathbb Q(t)$, yaitu hasil bagi polinomial rasional dalam simbol formal $t$ dengan penyebut polinomial bukan nol. Kesetaraan hasil bagi didefinisikan melalui perkalian silang; semua invers unsur bukan nol tetap fungsi rasional.

Urutkan dengan aturan: fungsi rasional bukan nol disebut positif jika nilainya sebagai fungsi real positif untuk semua nilai real $t$ yang cukup besar.

Setiap fungsi rasional bukan nol memiliki tanda tetap pada akhirnya; ini ditentukan oleh koefisien utama pembilang dan penyebut. Jumlah dua fungsi positif pada akhirnya positif, demikian pula hasil kali. Kerucut positif memenuhi ketiga aksioma.

Namun unsur $t$ lebih besar dari setiap bilangan asli $n$ dalam urutan ini, karena $t-n\gt 0$ untuk semua nilai real $t$ cukup besar. Dengan memilih $x=1,y=t$, tidak ada kelipatan asli dari 1 yang melebihi $t$. Jadi lapangan terurut ini tidak Archimedean.

Sebuah lapangan terurut disebut lengkap jika setiap subset tak kosong yang terbatas di atas memiliki batas atas terkecil (supremum) di dalam lapangan.

Lapangan lengkap terurut harus Archimedean. Jika kelipatan asli dari 1 terbatas di atas, supremumnya $s$ ada. Karena $s-1$ bukan batas atas, ada bilangan asli $n\gt s-1$, sehingga $n+1\gt s$. Ini bertentangan dengan $s$ sebagai batas atas.

$\mathbb Q$ Archimedean tetapi tidak lengkap. Pertimbangkan rasional positif dengan kuadrat kurang dari dua; himpunan itu tidak kosong dan dibatasi di atas oleh 2. Jika supremum rasional $s$ ada, maka $1\le s\le2$.

Jika $s^2\lt 2$, pilih rasional kecil $\delta\gt 0$ dengan $\delta\lt 1$ dan $(2s+1)\delta\lt 2-s^2$. Maka $(s+\delta)^2=s^2+2s\delta+\delta^2\lt 2$, sehingga $s+\delta$ melampaui batas atas. Jika $s^2\gt 2$, pilih $\delta\gt 0$ rasional dengan $\delta\lt s$ dan $2s\delta\lt s^2-2$. Maka $(s-\delta)^2\gt 2$, sehingga $s-\delta$ masih batas atas, bertentangan dengan minimalitas $s$. Jadi $s^2=2$, namun $\sqrt2$ irasional. Kontradiksi.

Maka terurut, Archimedean, dan lengkap adalah sifat yang perlu dibedakan.

## 2. Perluasan kuadrat, akar dan kuaternion

### Lapangan yang memuat akar dua

Ingat bukti irasionalitas $\sqrt2$. Andaikan $\sqrt2=m/n$ dengan $m,n$ bilangan bulat positif tanpa faktor bersama. Maka $m^2=2n^2$, sehingga $m$ genap (kuadrat bilangan ganjil tetap ganjil). Tulis $m=2k$; diperoleh $n^2=2k^2$ dan $n$ juga genap. Itu bertentangan dengan tidak adanya faktor bersama. Jadi $\sqrt2\notin\mathbb Q$.

Pertanyaan alami: bisakah bilangan rasional dan $\sqrt2$ digabungkan menjadi suatu lapangan tanpa harus memasukkan semua bilangan real?

Ambil himpunan

```math
\mathbb Q(\sqrt2)=\{a+b\sqrt2:a,b\in\mathbb Q\}.
```

Penjumlahan dan perkaliannya:

```math
\begin{aligned}
(a+b\sqrt2)+(c+d\sqrt2)&=(a+c)+(b+d)\sqrt2,\\
(a+b\sqrt2)(c+d\sqrt2)&=(ac+2bd)+(ad+bc)\sqrt2.
\end{aligned}
```

Keduanya tetap berada dalam himpunan. Identitas 0 dan 1 serta invers penjumlahan juga ada. Karena himpunan merupakan subset bilangan real, aturan asosiatif, komutatif dan distributif diwarisi.

Jika $a+b\sqrt2\ne0$, inversnya

```math
\frac1{a+b\sqrt2}=\frac{a-b\sqrt2}{a^2-2b^2}.
```

Penyebut tidak nol. Jika $b=0$, unsur bukan nol memaksa $a\ne0$. Jika $b\ne0$ dan $a^2=2b^2$, maka $(a/b)^2=2$, bertentangan dengan irasionalitas $\sqrt2$.

Inilah lapangan; bilangan rasional sudah termuat sebagai unsur dengan $b=0$.

Perluasan lapangan berarti membuat lapangan baru yang memuat salinan lapangan lama, sambil mempertahankan operasinya.

### Konstruksi umum dengan simbol akar

Misalkan $F$ lapangan dan $c\in F$ tidak mempunyai akar kuadrat di $F$, yaitu tidak ada $r\in F$ dengan $r^2=c$.

Ambil pasangan $F'=F\times F$ dengan operasi

```math
\begin{aligned}
(a,b)+(s,t)&=(a+s,b+t),\\
(a,b)(s,t)&=(as+cbt,at+bs).
\end{aligned}
```

Tuliskan pasangan $(a,b)$ sebagai $a+bu$, dengan $u=(0,1)$. Hubungan $u^2=c$ diperoleh langsung dari operasi.

Untuk memeriksa asosiativitas secara sistematis, bayangkan bentuk $a+bt$ sebagai polinomial formal modulo $t^2-c$. Pembagian polinomial monik menghasilkan sisa unik berderajat paling tinggi satu. Operasi pasangan tepat operasi sisa penjumlahan dan perkalian. Karena mengganti polinomial dengan wakil yang berbeda sebesar kelipatan $t^2-c$ tidak mengubah kelas hasil, asosiativitas, komutativitas dan distributivitas diwarisi.

Identitas $(0,0)$ dan $(1,0)$. Invers penjumlahan $(-a,-b)$. Untuk pasangan bukan nol $(a,b)$, definisikan normanya

```math
N(a,b)=a^2-cb^2.
```

Norma dalam konteks ini adalah besaran aljabar, bukan norma panjang yang memerlukan nilai nonnegatif.

Jika $b=0$, maka $a\ne0$ sehingga $a^2\ne0$. Jika $b\ne0$ dan $N=0$, maka $c=(a/b)^2$ memberi akar kuadrat $c$ di dalam $F$, bertentangan dengan hipotesis. Maka $N\ne0$ pada setiap pasangan bukan nol.

Perkalian pasangan menunjukkan

```math
(a,b)(a,-b)=(N(a,b),0).
```

Karena $N$ dapat diinverskan di dalam $F$, invers pasangan ialah

```math
(a,b)^{-1}=\left(\frac aN,-\frac bN\right).
```

Ini melengkapi aksioma lapangan untuk $F'$.

Pemetaan $a\mapsto(a,0)$ mempertahankan penjumlahan, perkalian, 0 dan 1, serta injektif, sehingga kita dapat mengidentifikasi $F$ dengan salinannya di $F'$. Unsur $u=(0,1)$ adalah akar kuadrat $c=(c,0)$.

Konstruksi ini juga berlaku dalam karakteristik dua asalkan $c$ benar-benar tidak mempunyai akar kuadrat. Dalam karakteristik tersebut, $-b=b$ dan konjugat tidak membedakan kedua tanda. Pada $\mathbb F_2$ setiap unsur sudah mempunyai akar kuadrat, sehingga metode $u^2=c$ tidak memberikan perluasan kuadrat yang dibutuhkan untuk membuat $\mathbb F_4$; kita memakai polinomial $u^2+u+1$ seperti sebelumnya.

### Berapa banyak akar kuadrat?

Dalam setiap lapangan, akar kuadrat nol hanya nol: $x^2=0$ mengakibatkan $x=0$ karena tidak ada pembagi nol.

Jika $r^2=c\ne0$, setiap akar lain $s$ memenuhi

```math
0=s^2-r^2=(s-r)(s+r).
```

Karena tidak ada pembagi nol, $s=r$ atau $s=-r$.

Jika karakteristik bukan dua, kedua akar berbeda: $r=-r$ akan mengakibatkan $(1+1)r=0$ meski $r\ne0$ dan $1+1\ne0$.

Jika karakteristik dua, $r=-r$ untuk semua unsur, sehingga suatu unsur memiliki paling banyak satu akar kuadrat.

### Rumus kuadrat dan syarat pembagian

Untuk persamaan $x^2+bx+c=0$ pada lapangan karakteristik bukan dua, lengkapi kuadrat:

```math
(2x+b)^2=b^2-4c.
```

Bilangan 2 di sini berarti $1+1$ dan 4 berarti $2\cdot2$. Jika diskriminan $b^2-4c$ memiliki akar kuadrat $r$, maka

```math
x=\frac{-b\pm r}{2}
```

memberi seluruh solusi.

Tetapi dalam karakteristik dua, 2 adalah nol dan tidak dapat digunakan sebagai penyebut.

Contoh di $\mathbb F_2$: diskriminan $b^2-4c$ untuk persamaan $x^2+x+1=0$ adalah satu, yang memiliki akar kuadrat satu. Meski demikian, baik 0 maupun 1 bukan solusi. Rumus biasa gagal karena pembagian dengan dua tidak terdefinisi.

### Sistem linear tetap dapat diselesaikan

Untuk $a,b,c,d\in F$ dengan $\Delta=ad-bc\ne0$, sistem

```math
ax+by=r,\qquad cx+dy=s
```

memiliki solusi unik. Eliminasi seperti biasa memberi

```math
x=\frac{dr-bs}{\Delta},\qquad
y=\frac{as-cr}{\Delta}.
```

Kita tidak menggunakan urutan atau sifat Archimedean, hanya operasi lapangan dan invers $\Delta$.

Sebaliknya, jika bekerja pada himpunan yang bukan lapangan (misalnya modulo 4), determinan yang bukan nol belum cukup menjamin invers karena ia mungkin pembagi nol.

### Kuaternion: pembagian tanpa komutativitas

Kuaternion adalah sistem yang terdiri atas empat komponen real. Nama *quaternion* berasal dari Latin *quaternio*, kumpulan empat.

Tuliskan

```math
q=a+b\mathbf i+c\mathbf j+d\mathbf k,\quad a,b,c,d\in\mathbb R.
```

Aturan basis perkalian:

```math
\mathbf i^2=\mathbf j^2=\mathbf k^2=-1,
```

```math
\mathbf i\mathbf j=\mathbf k,\quad
\mathbf j\mathbf k=\mathbf i,\quad
\mathbf k\mathbf i=\mathbf j,
```

dan ketiga perkalian terbalik memiliki tanda negatif. Perkalian didistribusikan atas penjumlahan.

Aturan ini berbeda dari bilangan kompleks: $\mathbf i\mathbf j=\mathbf k$ tetapi $\mathbf j\mathbf i=-\mathbf k$.

Bagaimana memastikan asosiativitas meski aturan perkalian tampak rumit? Kita dapat merepresentasikan kuaternion melalui matriks kompleks

```math
\Phi(q)=
\begin{pmatrix}
a+bi & c+di\\
-c+di & a-bi
\end{pmatrix},
```

dengan $i$ di matriks adalah unit imajiner kompleks.

Matriks basis adalah

```math
I_2,\quad
\Phi(\mathbf i)=\begin{pmatrix}i&0\\0&-i\end{pmatrix},\quad
\Phi(\mathbf j)=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
\Phi(\mathbf k)=\begin{pmatrix}0&i\\i&0\end{pmatrix}.
```

Perkalian matriks menunjukkan kesembilan produk basis mengikuti aturan di atas. Misalnya $\Phi(\mathbf i)\Phi(\mathbf j)=\Phi(\mathbf k)$, sedangkan urutan terbalik menghasilkan $-\Phi(\mathbf k)$.

Karena hasil kali basis tetap berada dalam rentang linear real empat matriks itu, himpunan representasi matriks tertutup terhadap perkalian. Pemetaan $\Phi$ injektif: matriks nol memaksa semua koefisien nol. Maka asosiativitas dan distributivitas perkalian kuaternion mengikuti dari perkalian matriks.

Jika ingin bentuk eksplisit, hasil kali $q=(a,b,c,d)$ dan $r=(e,f,g,h)$ adalah

```math
qr=(ae-bf-cg-dh,\ af+be+ch-dg,\ ag+ce+df-bh,\ ah+de+bg-cf).
```

Rumus koordinat ini dapat diperoleh dari aturan basis dengan distribusi, bukan asumsi perkalian koordinat demi koordinat.

### Konjugat, norma kuadrat dan invers

Definisikan konjugat

```math
\overline q=a-b\mathbf i-c\mathbf j-d\mathbf k.
```

Suku silang antara $\mathbf i,\mathbf j,\mathbf k$ saling menghapus karena urutan berlawanan memiliki tanda berlawanan.

```math
q\overline q=\overline q q=a^2+b^2+c^2+d^2.
```

Untuk $q\ne0$, ruas kanan positif. Karena bilangan real berada di pusat perkalian (komutatif dengan setiap kuaternion),

```math
q^{-1}=\frac{\overline q}{a^2+b^2+c^2+d^2}.
```

Ini invers dua sisi. Jadi setiap kuaternion bukan nol dapat dibalik.

Kuaternion memenuhi semua aksioma lapangan kecuali komutativitas perkalian. Struktur seperti ini disebut gelanggang pembagian (*division ring*), kadang disebut lapangan miring. Ia bukan lapangan dalam definisi komutatif kita.

Dalam perkalian nonkomutatif, urutan invers penting:

```math
(qr)^{-1}=r^{-1}q^{-1},
```

bukan secara umum $q^{-1}r^{-1}$. Periksa kedua sisi invers dengan asosiativitas dan aturan pembatalan.

### Makna abstraksi bagi kalkulus

Pada lapangan terurut lengkap, konsep ketaksamaan, supremum dan limit memperoleh dasar aritmetis yang sesuai untuk kalkulus real. Lapangan lain mungkin memiliki operasi penjumlahan dan perkalian yang sah tetapi tanpa urutan. Gelanggang pembagian bahkan dapat kehilangan komutativitas.

Dari sudut epistemologi, yaitu kajian dasar pengetahuan dan pembuktiannya, kita harus menyebut aksioma yang digunakan saat menarik suatu kesimpulan. Aturan pembagian dengan dua menggunakan syarat karakteristik bukan dua; perbandingan memakai struktur terurut; dan komutativitas menentukan apakah kita boleh menukar faktor. Notasi serupa tidak menjamin perilaku matematis identik.

## Latihan bertahap

Hitung operasi modulo secara eksak. Pada pertanyaan tentang lapangan, tunjukkan kondisi yang berlaku atau gagal, bukan hanya mengandalkan nama struktur.


1. Jelaskan mengapa $\mathbb Z$ bukan lapangan.
2. Buktikan aksioma lapangan mengakibatkan $a(-b)=-(ab)$.
3. Buktikan bahwa dalam lapangan $ab=0$ mengakibatkan $a=0$ atau $b=0$.
4. Buktikan invers penjumlahan unik.
5. Buktikan bahwa invers perkalian unsur bukan nol unik.
6. Tentukan nol, satu, dan invers perkalian $(3,3)$ dalam lapangan pasangan diagonal.
7. Buktikan pemetaan $a\mapsto(a,a)$ mempertahankan operasi dan merupakan bijeksi dari $\mathbb R$ ke pasangan diagonal.
8. Hitung $(3\cdot1)(4\cdot1)$ dalam lapangan apa pun.
9. Buktikan karakteristik positif tidak dapat bernilai 6.
10. Hitung semua jumlah dan hasil kali yang melibatkan $1,2$ di $\mathbb F_3$.
11. Tentukan invers 2 dalam $\mathbb F_5$.
12. Tentukan invers 3 dalam $\mathbb F_7$.
13. Hitung $[8]+[11]$ dan $[8][11]$ di $\mathbb F_5$.
14. Berikan pembagi nol di $\mathbb Z/6\mathbb Z$.
15. Jelaskan mengapa semua lapangan berhingga memiliki karakteristik positif.
16. Jika $a+a=0$ untuk suatu $a\ne0$, tentukan karakteristik lapangan.
17. Hitung $2\cdot1$ dan $4\cdot1$ di $\mathbb F_3$.
18. Di $\mathbb F_4$ dengan $u^2=u+1$, hitung $u^3$.
19. Hitung $(1+u)^2$ di $\mathbb F_4$.
20. Hitung $(u+1)+u$ di $\mathbb F_4$.
21. Tentukan karakteristik $\mathbb F_4$ dan jelaskan mengapa bukan empat.
22. Buktikan $t^2+t+1$ irreducible pada $\mathbb F_2$.
23. Tentukan invers setiap unsur bukan nol pada $\mathbb F_4$.
24. Tunjukkan $1\gt 0$ dalam sembarang lapangan terurut.
25. Buktikan bahwa lapangan karakteristik tiga tidak dapat terurut.
26. Buktikan secara langsung bahwa $\mathbb C$ tidak dapat menjadi lapangan terurut.
27. Beri contoh kerucut positif untuk lapangan pasangan diagonal.
28. Pada $\mathbb Q(t)$ dengan urutan akhirnya positif, tentukan tanda $t-10$ dan $1-t$.
29. Jelaskan mengapa $\mathbb Q(t)$ pada soal 28 tidak Archimedean.
30. Buktikan lapangan lengkap terurut memiliki sifat Archimedean.
31. Hitung $(2+\sqrt2)+(3-4\sqrt2)$.
32. Hitung $(3+2\sqrt2)(1-\sqrt2)$.
33. Hitung invers $3+\sqrt2$ dalam bentuk $a+b\sqrt2$.
34. Hitung invers $1-\sqrt2$ dalam bentuk $a+b\sqrt2$.
35. Jelaskan mengapa $a^2-2b^2$ tidak mungkin nol ketika $a+b\sqrt2\ne0$ dan $a,b$ rasional.
36. Pada $\mathbb Q(\sqrt3)$, hitung $(2+\sqrt3)(1+2\sqrt3)$.
37. Tentukan invers $2+\sqrt3$.
38. Dalam perluasan $u^2=c$, buktikan $(a,b)(a,-b)=(a^2-cb^2,0)$.
39. Mengapa asumsi $c$ tidak memiliki akar di $F$ menjamin norma setiap pasangan bukan nol tidak nol?
40. Tentukan semua akar kuadrat nol dalam suatu lapangan.
41. Tentukan semua akar kuadrat $1$ di $\mathbb F_5$.
42. Tentukan semua akar kuadrat $1$ di $\mathbb F_2$.
43. Selesaikan $x^2+2x+2=0$ di $\mathbb F_5$.
44. Tunjukkan persamaan $x^2+x+1=0$ tidak memiliki solusi di $\mathbb F_2$ meski diskriminannya memiliki akar.
45. Selesaikan sistem $x+y=1,\ x+2y=0$ di $\mathbb F_3$.
46. Selesaikan sistem $2x+y=0,\ x+y=1$ di $\mathbb F_5$.
47. Hitung determinan matriks $\begin{pmatrix}2&0\\0&1\end{pmatrix}$ di $\mathbb Z/4\mathbb Z$ dan jelaskan mengapa matriksnya tidak memiliki invers.
48. Hitung seluruh sembilan hasil kali berurutan dari $\mathbf i,\mathbf j,\mathbf k$.
49. Hitung $(1+\mathbf i)(1+\mathbf j)$ dan hasil kali dengan urutan terbalik.
50. Hitung invers $1+\mathbf i+\mathbf j+\mathbf k$.
51. Hitung invers dari $\mathbf i\mathbf j$ melalui aturan invers urutan terbalik.
52. Verifikasi langsung $(2+\mathbf i)(2-\mathbf i)=5$.
53. Hitung perkalian kuaternion $(1,1,0,0)$ dan $(1,0,1,0)$ dalam notasi empat komponen.
54. Mengapa kuaternion bukan lapangan, meskipun semua unsur bukan nol memiliki invers?
55. Hitung determinan matriks kompleks $\Phi(q)$ untuk $q=a+b\mathbf i+c\mathbf j+d\mathbf k$.

## Pembahasan latihan

1. Unsur 2 tidak memiliki invers perkalian bilangan bulat: $2b=1$ mustahil untuk $b\in\mathbb Z$.
2. $ab+a(-b)=a(b-b)=a0=0$. Karena invers penjumlahan unik, $a(-b)=-(ab)$.
3. Jika $a\ne0$, kalikan dengan $a^{-1}$ untuk memperoleh $b=0$. Jika $a=0$, kesimpulan sudah berlaku.
4. Jika $a+b=0$ dan $a+c=0$, maka $b=b+0=b+(a+c)=(b+a)+c=0+c=c$.
5. Jika $ab=ac=1$, maka $b=b(ac)=(ba)c=c$.
6. Nol $(0,0)$, satu $(1,1)$, invers $(1/3,1/3)$.
7. Setiap pasangan diagonal berasal dari tepat satu $a$. Jumlah dan produk pasangan secara koordinat sama dengan pasangan dari jumlah dan produk $a$ dan $b$.
8. Dari distributivitas, $(3\cdot1)(4\cdot1)=12\cdot1$. Hasil dapat nol atau unsur lain tergantung karakteristik.
9. Jika 6 adalah indeks positif terkecil yang menghasilkan nol, maka $(2\cdot1)(3\cdot1)=0$. Kedua faktor bukan nol karena minimalitas, bertentangan dengan tidak adanya pembagi nol.
10. Jumlah: $1+1=2$, $1+2=2+1=0$, $2+2=1$. Hasil kali: $1\cdot1=1$, $1\cdot2=2\cdot1=2$, $2\cdot2=1$.
11. $2\cdot3=6\equiv1\pmod5$. Invers 3.
12. $3\cdot5=15\equiv1\pmod7$. Invers 5.
13. $8+11=19\equiv4\pmod5$ dan $88\equiv3\pmod5$.
14. $[2]$ dan $[3]$ bukan nol, tetapi $[2][3]=[6]=[0]$.
15. Nilai dari barisan $n\cdot1$ harus berulang karena jumlah unsur berhingga. Selisih dua indeks berbeda menghasilkan pengulangan positif yang bernilai nol.
16. $a+a=(1+1)a=0$. Kalikan dengan $a^{-1}$ memberi $1+1=0$. Karena $1\ne0$, karakteristik dua.
17. $2\cdot1=2$, $4\cdot1=1$.
18. $u^3=u(u+1)=u^2+u=1$.
19. $(1+u)^2=1+2u+u^2=1+0+(u+1)=u$.
20. $1+u+u=1$.
21. $1+1=0$ dan $1\ne0$. Karakteristik dua; jumlah unsur empat tidak menentukan bahwa karakteristiknya empat.
22. Pada lapangan dengan dua unsur, substitusi 0 dan 1 sama-sama menghasilkan 1. Polinomial derajat dua tanpa akar tidak dapat difaktorkan menjadi dua faktor linear, sehingga irreducible.
23. Invers 1 adalah 1; invers $u$ adalah $1+u$; invers $1+u$ adalah $u$.
24. Kuadrat unsur bukan nol selalu positif, karena salah satu dari $a,-a$ positif. Ambil $a=1$.
25. Jika terurut maka $1\gt 0$, sehingga $1+1+1\gt 0$. Dalam karakteristik tiga, jumlah tersebut nol, kontradiksi.
26. $1\gt 0$ dan $i^2=-1\gt 0$ karena kuadrat unsur bukan nol positif. Tetapi kerucut positif tidak dapat memuat 1 dan -1 bersamaan. Kontradiksi.
27. $P=\{(x,x):x\gt 0\}$ dengan operasi pasangan. Sifat trikotomi dan penutupan mengikuti struktur real.
28. $t-10$ akhirnya positif; $1-t$ akhirnya negatif ketika $t$ cukup besar.
29. $t-n\gt 0$ untuk tiap bilangan asli $n$. Jadi tidak ada $n\cdot1\gt t$, bertentangan dengan sifat Archimedean.
30. Jika himpunan kelipatan asli 1 terbatas, supremumnya $s$ ada. $s-1$ bukan batas atas sehingga ada $n\gt s-1$, lalu $n+1\gt s$, kontradiksi. Maka kelipatan asli 1 tak terbatas; untuk $x\gt 0$ dan $y$, pilih $n\gt y/x$.
31. $5-3\sqrt2$.
32. $(3-4)+(2-3)\sqrt2=-1-\sqrt2$.
33. Normanya $9-2=7$. Invers $(3-\sqrt2)/7$.
34. Normanya $1-2=-1$. Invers $(1+\sqrt2)/(-1)=-1-\sqrt2$.
35. Jika $b=0$, maka $a\ne0$, sehingga norma $a^2\ne0$. Jika $b\ne0$, norma nol mengakibatkan $(a/b)^2=2$, bertentangan dengan irasionalitas akar dua.
36. $2+6+(4+1)\sqrt3=8+5\sqrt3$.
37. Normanya $4-3=1$. Invers $2-\sqrt3$.
38. Terapkan rumus perkalian pasangan: komponen pertama $a^2+c b(-b)=a^2-cb^2$; komponen kedua $a(-b)+ba=0$.
39. Jika $b=0$, norma $a^2$ bukan nol karena pasangan bukan nol. Jika $b\ne0$, norma nol menimbulkan $c=(a/b)^2$, kontradiksi.
40. Hanya nol, karena $x^2=0$ dan tidak adanya pembagi nol.
41. $1$ dan $4=-1$, karena $1^2=4^2=1$ modulo 5, dan tidak ada akar ketiga dari faktorisasi.
42. Hanya 1, karena $-1=1$ di karakteristik dua.
43. Tulis diskriminan $2^2-4(2)=4-8=-4\equiv1$. Akar diskriminan $\pm1$. Invers 2 adalah 3, sehingga solusi $(-2+1)3=-3\equiv2$ dan $(-2-1)3=-9\equiv1$.
44. Untuk $x=0$, nilai polinomial 1. Untuk $x=1$, nilai $1+1+1=1$. Diskriminan satu, tetapi rumus kuadrat membutuhkan pembagian dengan dua yang tidak ada.
45. Kurangkan persamaan kedua dengan pertama: $y=-1=2$, lalu $x=1-2=-1=2$. Periksa $2+2=1$ dan $2+2(2)=0$ modulo 3.
46. Kurangkan persamaan pertama dengan kedua: $x=-1=4$. Dari $x+y=1$, $y=-3=2$. Periksa $2(4)+2\equiv0$ dan $4+2\equiv1$.
47. Determinan 2 modulo 4 bukan nol tetapi pembagi nol. Matriks tersebut mengirim vektor bukan nol $(2,0)$ ke nol, sehingga tidak dapat invertibel.
48. Kuadrat masing-masing $-1$. $\mathbf i\mathbf j=\mathbf k$, $\mathbf j\mathbf k=\mathbf i$, $\mathbf k\mathbf i=\mathbf j$. Hasil terbalik masing-masing $-\mathbf k,-\mathbf i,-\mathbf j$.
49. Urutan pertama $1+\mathbf i+\mathbf j+\mathbf k$. Urutan kedua $1+\mathbf i+\mathbf j-\mathbf k$. Berbeda.
50. Norma kuadrat $4$. Invers $(1-\mathbf i-\mathbf j-\mathbf k)/4$.
51. $\mathbf j^{-1}\mathbf i^{-1}=(-\mathbf j)(-\mathbf i)=\mathbf j\mathbf i=-\mathbf k$, sama dengan invers $\mathbf k$.
52. Hasil $4-2\mathbf i+2\mathbf i-\mathbf i^2=5$.
53. Dari soal 49, empat komponen $(1,1,1,1)$.
54. Perkalian tidak komutatif, karena $\mathbf i\mathbf j\ne\mathbf j\mathbf i$. Satu aksioma lapangan komutatif gagal.
55. Determinan $(a+bi)(a-bi)-(c+di)(-c+di)=a^2+b^2+c^2+d^2$. Positif untuk kuaternion bukan nol.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Berikan alasan aljabar yang sah dalam struktur terkait, terutama bila karakteristik bukan nol.

1. Buktikan bahwa karakteristik lapangan adalah nol atau prima.
2. Verifikasi sifat pembagian untuk $\mathbb F_3$ dan tunjukkan mengapa $\mathbb Z/4\mathbb Z$ bukan lapangan.
3. Bangun $\mathbb F_4$ dari $\mathbb F_2$ menggunakan relasi $u^2+u+1=0$; hitung invers unsur bukan nol dan karakteristiknya.
4. Buktikan lapangan terurut memiliki karakteristik nol dan jelaskan mengapa bilangan kompleks tidak dapat diberi urutan yang kompatibel.
5. Beri contoh eksplisit lapangan terurut yang tidak Archimedean serta buktikan kegagalan sifat tersebut.
6. Bangun perluasan kuadrat dari lapangan $F$ untuk unsur $c$ yang tidak memiliki akar di $F$. Buktikan keberadaan invers pasangan bukan nol.
7. Tentukan invers $4+2\sqrt3$ dalam $\mathbb Q(\sqrt3)$ dan periksa dengan perkalian.
8. Selesaikan $x^2+x+1=0$ di $\mathbb F_3$, lalu tunjukkan mengapa pendekatan rumus kuadrat biasa tidak berlaku di $\mathbb F_2$.
9. Selesaikan sistem $2x+y=3,\ x+3y=2$ di $\mathbb F_7$, dan verifikasi hasilnya.
10. Tunjukkan bahwa kuaternion memiliki invers dua sisi dan berikan contoh konkret tidak komutatif; nyatakan urutan invers dari hasil kali dua unsur bukan nol.

## Pembahasan evaluasi

**1.** Jika tidak ada bilangan asli positif $n$ dengan $n\cdot1=0$, karakteristik nol. Jika ada, pilih yang terkecil $p$; $p\ne1$ sebab $1\ne0$. Andaikan komposit $p=mn$, $1\lt m,n\lt p$. Distributivitas memberi

```math
(m\cdot1)(n\cdot1)=p\cdot1=0.
```

Minimalitas membuat kedua faktor bukan nol. Ini bertentangan dengan tidak adanya pembagi nol dalam lapangan. Jadi $p$ prima.

**2.** Dalam $\mathbb F_3$, unsur bukan nol 1 dan 2. Invers 1 adalah 1, sedangkan $2^2=4\equiv1\pmod3$. Operasi modulo mewarisi aturan penjumlahan, perkalian dan distributivitas bilangan bulat, sehingga semua aksioma lapangan dipenuhi. Dalam modulo 4, $2\ne0$ tetapi $2^2=0$. Jika 2 dapat diinverskan, perkalian dengan inversnya akan menghasilkan $2=0$, kontradiksi. Maka bukan lapangan.

**3.** Polinomial $t^2+t+1$ tidak memiliki akar di $\mathbb F_2$, sehingga irreducible derajat dua. Ambil kelas sisa polinomial berbentuk $a+bu$. Operasi diturunkan dari polinomial dan reduksi $u^2=u+1$; ia terdefinisi baik karena wakil yang berbeda oleh kelipatan polinomial pembagi menghasilkan kelas sama. Unsur $0,1,u,1+u$. Invers 1 adalah 1, dan

```math
u(1+u)=u+u^2=u+(u+1)=1.
```

Jadi semua unsur bukan nol berinvers. Karena $1+1=0$, karakteristik dua.

**4.** Dalam lapangan terurut, setiap kuadrat bukan nol positif. Maka $1=1^2\gt 0$. Penjumlahan berulang 1 tetap positif, tidak pernah nol. Karakteristik nol. Jika $\mathbb C$ terurut, $i^2=-1\gt 0$, sementara $1\gt 0$ memaksa $-1$ negatif. Aksioma kerucut positif dilanggar, sehingga tidak ada urutan lapangan demikian.

**5.** Ambil $\mathbb Q(t)$, lapangan fungsi rasional, dengan unsur positif jika bernilai positif pada semua real $t$ yang cukup besar. Tanda setiap unsur bukan nol akhirnya tetap karena suku utama polinomial pembilang dan penyebut mendominasi. Jumlah serta perkalian dua fungsi akhirnya positif juga akhirnya positif. Jadi kerucut positif sah.

Untuk setiap bilangan asli $n$, unsur $t-n$ akhirnya positif, sehingga $t\gt n$. Ambil $x=1$ dan $y=t$; tidak ada $n$ dengan $nx\gt y$. Lapangan terurut itu tidak Archimedean.

**6.** Ambil pasangan $(a,b)$ dengan penjumlahan koordinat dan perkalian $(a,b)(s,t)=(as+cbt,at+bs)$. Asosiativitas dan aturan distributif berasal dari representasi polinomial modulo $t^2-c$, yang memiliki sisa unik berderajat paling tinggi satu. Jika $(a,b)\ne(0,0)$, norma $N=a^2-cb^2$ bukan nol: jika $b=0$, $a\ne0$; jika $b\ne0$, norma nol memberi $c=(a/b)^2$, dilarang hipotesis.

```math
(a,b)(a,-b)=(N,0).
```

Maka invers $(a/N,-b/N)$. Lapangan lama diinjeksi sebagai $(a,0)$, dan $(0,1)^2=(c,0)$.

**7.** Norma $4^2-3\cdot2^2=16-12=4$. Invers $(4-2\sqrt3)/4=1-\sqrt3/2$. Perkalian memberi

```math
(4+2\sqrt3)(1-\sqrt3/2)=4-2\sqrt3+2\sqrt3-3=1.
```

**8.** Dalam $\mathbb F_3$, diskriminan $1-4=-3=0$. Invers dua adalah dua. Solusi $x=-1/2=-2=1$. Periksa $1^2+1+1=3=0$. Akar tunggal karena diskriminan nol. Di $\mathbb F_2$, 2 nol sehingga tidak berinvers; pembagian dengan dua dalam rumus tidak sah. Evaluasi $0$ dan $1$ masing-masing memberi 1, sehingga persamaan tidak memiliki akar di sana.

**9.** Determinan $2\cdot3-1\cdot1=5$ bukan nol di $\mathbb F_7$, invers 5 adalah 3. Dengan eliminasi,

```math
x=(3\cdot3-1\cdot2)\cdot3=21=0,\qquad
y=(2\cdot2-3\cdot1)\cdot3=3.
```

Periksa $2(0)+3=3$, dan $0+3(3)=9\equiv2\pmod7$.

**10.** Untuk $q=a+b\mathbf i+c\mathbf j+d\mathbf k$, konjugat $\overline q=a-b\mathbf i-c\mathbf j-d\mathbf k$. Aturan basis menghasilkan $q\overline q=\overline q q=a^2+b^2+c^2+d^2=N\gt 0$ jika $q\ne0$. Skalar real komutatif, sehingga $q^{-1}=\overline q/N$ merupakan invers kiri dan kanan. Namun $\mathbf i\mathbf j=\mathbf k\ne-\mathbf k=\mathbf j\mathbf i$. Maka perkalian tidak komutatif, sehingga bukan lapangan. Urutan invers hasil kali $(qr)^{-1}=r^{-1}q^{-1}$ diperiksa melalui $(qr)(r^{-1}q^{-1})=1$ dan perkalian sebaliknya juga satu.

### Kriteria penguasaan

Target minimal $32/40$. Jika soal 1–4 belum dikuasai, ulangi aksioma dan pisahkan sifat semua lapangan dari sifat lapangan terurut. Jika soal 6–10 belum benar, periksa syarat invers, pembagian dengan unsur bukan nol, dan urutan perkalian.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 28 hlm. 581–587: aksioma lapangan, contoh $\mathbb Q(\sqrt2)$, lapangan pasangan diagonal, lapangan terurut, kelengkapan dan Archimedean; masalah tentang modulo 3 dan 4, lapangan empat unsur, karakteristik, sistem linear, akar kuadrat dan karakteristik dua, perluasan akar formal, serta kuaternion.

Konstruksi $\mathbb F_4$ melalui hasil bagi polinomial ditambahkan sebagai penjelasan struktural terhadap tabel operasi sumber. Contoh lapangan fungsi rasional terurut menjelaskan peringatan sumber bahwa Archimedean tidak mengikuti hanya dari urutan. Representasi matriks kuaternion dipakai untuk membuktikan asosiativitas secara sistematis. Semua latihan dan penjelasan disusun baru. Konstruksi lengkap bilangan real dan keunikannya akan dibahas kemudian.
