# Bab 5.1 A — Integrasi fungsi rasional — faktor linear

Sebuah pecahan polinom dapat terlihat jauh lebih rumit daripada integralnya. Misalnya, penyebut derajat tinggi dapat mempunyai sejumlah faktor linear. Dengan memecah penyebut tersebut menjadi bagian-bagian sederhana, integral yang semula sulit berubah menjadi integral logaritma dan pangkat.

Bab ini kembali memakai pembagian polinom dan pecahan parsial dari Precalculus. Tujuan barunya adalah membuktikan mengapa pemecahan tersebut lengkap dan unik, serta menggunakannya untuk mencari antiturunan tanpa melupakan titik singular.

**Prasyarat:** algoritma pembagian polinom, akar/multiplikitas, teorema faktor, gcd dan Bezout polinom, bilangan kompleks dan konjugasi akar, substitusi, logaritma, serta aturan pangkat integrasi.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 8, hlm. 173–194; khususnya 174–182, 184, 187–193. R4, Michael Spivak, *Calculus*, Bab 19, hlm. 363–388; khususnya 377–381 dan keluarga soal rasional 6, 8–10 pada hlm. 384–386. R3, Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, Bab XIII hlm. 139–149 (pemecahan, faktor berulang, dan latihan XI), dan XX hlm. 227–234 (integrasi pecahan parsial). Seluruh contoh dan latihan di bawah disusun baru. Integral faktor kuadrat tak teruraikan dan campuran faktor dilanjutkan pada bagian berikutnya.

## CII05.01 — Fungsi rasional, pembagian dan domain

### Dari kata ke objek

Kata *rasional* terkait dengan Latin *ratio*, yang dapat berarti perbandingan. Fungsi rasional adalah fungsi berbentuk hasil bagi dua polinom.

```math
f(x)=\frac{P(x)}{Q(x)},\qquad Q\not\equiv0.
```

Di seluruh bab, kita memakai koefisien real. Domain alami ekspresi ini ialah himpunan $x$ real dengan $Q(x)\ne0$.

Kata *proper* dalam pecahan rasional berarti derajat pembilang lebih kecil daripada derajat penyebut, bukan berarti nilai pembilang lebih kecil pada suatu titik. Kita menyebutnya pecahan sejati. Pembilang nol juga diperlakukan sebagai pecahan sejati dengan konvensi derajat polinom nol $-\infty$.

Jika derajat pembilang mencapai atau melebihi derajat penyebut, pecahan disebut tidak sejati. Sebelum pecahan parsial, kita pisahkan bagian polinomnya.

### Algoritma pembagian

Untuk polinom $P$ dan $Q\ne0$, terdapat polinom unik $S,R$ sehingga

```math
P=QS+R,\qquad R=0\ \text{atau}\ \deg R\lt \deg Q.
```

Pembuktian algoritma telah diberikan di Precalculus. Di sini ingat mekanismenya: bagi suku pangkat tertinggi, kurangi kelipatan $Q$ yang membatalkan suku tersebut, ulangi sampai sisa berderajat lebih kecil.

Membagi persamaan ini dengan $Q$ (hanya di domainnya) memberi

```math
\frac P Q=S+\frac RQ.
```

Integralkan polinom $S$ secara biasa. Fokus pecahan parsial tinggal $R/Q$. Bila $Q$ konstanta tak nol, semua bagian sudah polinom.

### Contoh pembagian panjang

Hitung

```math
\int\frac{2x^3-3x^2+4}{x^2-2x+1}\,dx.
```

Pembagian pertama memilih $2x$, sebab $2x^3/x^2=2x$. Kurangi $2x(x^2-2x+1)=2x^3-4x^2+2x$. Sisa sementara $x^2-2x+4$. Pilih lagi $1$ dan kurangi $x^2-2x+1$. Sisa $3$.

```math
\frac{2x^3-3x^2+4}{(x-1)^2}=2x+1+\frac3{(x-1)^2}.
```

Integrasi suku terakhir memakai aturan pangkat dengan substitusi $t=x-1$.

```math
I=x^2+x-\frac3{x-1}+C,\qquad x\ne1.
```

Turunkan hasil: $2x+1+3/(x-1)^2$. Pembagian telah memperkecil masalah, tidak mengubah daerah di mana fungsi asal terdefinisi.

### Pembatalan faktor tidak menghapus lubang secara otomatis

Pertimbangkan

```math
f(x)=\frac{(x-4)(x+2)}{x-4},\qquad x\ne4.
```

Untuk $x\ne4$, nilai fungsi adalah $x+2$. Antiturunan pada setiap komponen domain ialah $x^2/2+2x+C$.

Jika kita ingin mendefinisikan fungsi baru di $x=4$ dengan nilai enam, itulah perluasan kontinu yang berbeda dari fungsi asal. Integral Riemann biasa pada selang yang memuat $4$ membutuhkan fungsi didefinisikan pada selang; boleh memilih perluasan karena satu titik tidak memengaruhi integral, tetapi nyatakan pilihan itu. Jika ekspresi asli tidak didefinisikan pada titik tersebut, jangan diam-diam mengubah domain.

Sementara itu, $1/(x-4)$ tidak memiliki perluasan kontinu berhingga di $4$. Titik tersebut adalah pole, bukan lubang yang dapat dihapus. Perbedaan ini sangat penting ketika kita mempelajari integral tak wajar.

## CII05.02 — Mengapa pecahan parsial selalu cukup dan unik?

### Arti pecahan parsial

*Parsial* berakar dari kata Latin *pars*, bagian. Pecahan parsial membalik proses menjumlahkan pecahan: dari satu pecahan rumit, kita mencari jumlah pecahan yang penyebutnya pangkat dari faktor-faktor dasar.

Kita memerlukan teorema, bukan sekadar tabel empat kasus.

Faktor tak teruraikan (*irreducible*) di atas suatu medan koefisien adalah polinom nonkonstan yang tidak dapat ditulis sebagai hasil kali dua polinom berderajat positif di medan itu.

Pada bilangan real, setiap polinom nonkonstan dapat difaktorkan menjadi faktor linear dan kuadrat yang tidak memiliki akar real. Alasannya adalah Teorema Dasar Aljabar (sudah dikenalkan di Precalculus): setiap polinom derajat positif mempunyai akar kompleks, dan polinom real mempunyai akar nonreal berpasangan konjugat. Dari pasangan $a\pm bi$ dengan $b\ne0$ muncul

```math
(x-a-bi)(x-a+bi)=(x-a)^2+b^2.
```

Kuadrat positif ini tidak memiliki akar real. Faktor kuadrat umum $ax^2+bx+c$, $a\ne0$, tak teruraikan di real apabila diskriminan $b^2-4ac\lt 0$. Jika diskriminan nol, ada satu faktor linear dengan multiplikitas dua. Jika positif, dua faktor linear berbeda.

**Koreksi penting R6 hlm. 180–181:** polinom $7x^4+1$ tidak memiliki akar real, tetapi bukan tak teruraikan di atas real. Ambil $z=7^{1/4}x$. Maka

```math
7x^4+1=(z^2+\sqrt2\,z+1)(z^2-\sqrt2\,z+1).
```

Kedua kuadrat memiliki diskriminan negatif. Jadi tidak perlu pembilang kubik dalam dekomposisi sampai tak teruraikan yang real. Dekomposisi blok dengan penyebut derajat empat tetap mungkin secara aljabar, tetapi belum memecah hingga faktor yang sesuai bagi rumus integral elementer. Tidak berakar real tidak sama dengan tak teruraikan untuk derajat lebih dari dua.

### Teorema dekomposisi

Untuk mempermudah, normalkan penyebut dengan memindahkan konstanta tak nolnya ke pembilang. Tulis

```math
Q=\prod_{i=1}^r q_i^{m_i},
```

dengan $q_i$ tak teruraikan monik dan berbeda satu sama lain, $m_i$ bilangan bulat positif. Andaikan $\deg P\lt \deg Q$.

Terdapat polinom-polinom $A_{ij}$ unik dengan $\deg A_{ij}\lt \deg q_i$, sehingga

```math
\frac{P}{Q}
=\sum_{i=1}^r\sum_{j=1}^{m_i}\frac{A_{ij}}{q_i^j}.
```

Pembilang dari setiap pecahan berpangkat $j$ tetap dibatasi oleh derajat **faktor dasar** $q_i$, bukan derajat $q_i^j$.

Akibat praktis:

- Untuk $(x-a)^m$, harus disediakan $m$ pembilang konstanta, dari penyebut pangkat satu sampai pangkat $m$.
- Untuk kuadrat tak teruraikan $q^m$, harus disediakan $m$ pembilang berbentuk $Bx+C$.
- Semua bagian ditambah. Jika suatu pembilang ternyata negatif atau nol, sistem akan menemukannya.

### Langkah 1: pisahkan blok yang koprima

Dua polinom *koprima* memiliki gcd satu (sampai konstanta tak nol); istilah ini menyatakan tidak ada faktor nonkonstan bersama. Identitas Bezout memberi polinom $U,V$ dengan $US+VT=1$ bila $S,T$ koprima.

Andaikan $Q=ST$ dengan $S,T$ koprima. Maka

```math
\frac{P}{ST}=\frac{PV}{S}+\frac{PU}{T}.
```

Bagi $PV$ oleh $S$ dan $PU$ oleh $T$, sisakan pembilang $B,C$ dengan derajat masing-masing lebih kecil dari penyebut.

```math
\frac{P}{ST}=K+\frac B S+\frac C T,
```

dengan $K$ polinom. Tetapi seluruh pecahan sejati menuju nol saat $x\to+\infty$ (setelah melewati akar real terbesar jika ada). Jadi $K$ pun menuju nol dan harus identik nol.

Keunikan dua blok dapat diperiksa dengan mengalikan $ST$. Jika dua pasangan pembilang memberi fungsi sama, selisih memenuhi

```math
\Delta B\,T+\Delta C\,S=0.
```

Karena $S,T$ koprima, $S$ membagi $\Delta B$. Buktinya: kalikan identitas Bezout $US+VT=1$ dengan $\Delta B$; kedua suku hasil di ruas kiri habis dibagi $S$. Namun derajat $\Delta B\lt \deg S$, jadi $\Delta B=0$. Demikian pula $\Delta C=0$.

Dengan mengulang proses untuk blok koprima lain, kita memperoleh pemecahan unik

```math
\frac{P}{Q}=\sum_i\frac{B_i}{q_i^{m_i}},
\qquad \deg B_i\lt m_i\deg q_i.
```

### Langkah 2: uraikan setiap blok pangkat

Bagi $B_i$ dengan $q_i$ berulang kali. Sisa pertama, sebut $A_{i,m_i}$, berderajat kurang dari $\deg q_i$. Kemudian bagi hasil bagi lagi dan sebut sisa berikutnya $A_{i,m_i-1}$.

Derajat awal lebih kecil daripada $m_i\deg q_i$. Setelah paling banyak $m_i$ pembagian, hasil bagi nol. Jadi

```math
B_i=A_{i,m_i}+q_i A_{i,m_i-1}+\cdots+
q_i^{m_i-1}A_{i,1}.
```

Bagi dengan $q_i^{m_i}$. Inilah tepat bentuk yang kita kehendaki. Keunikan berasal dari keunikan sisa pada setiap tahap pembagian. Teorema terbukti.

Perhatikan: bukti menggunakan gcd, derajat polinom, dan pembagian. Empat kasus dalam tabel sumber bukan aturan terpisah yang kebetulan cocok, melainkan satu teorema.

### Kenapa pembilang harus dibatasi?

Misalkan kita mengizinkan pembilang linear untuk penyebut $(x-2)^2$. Maka

```math
\frac{Ax+B}{(x-2)^2}
=\frac A{x-2}+\frac{2A+B}{(x-2)^2}.
```

Jika kita juga menyediakan suku konstanta di bawah $(x-2)$, koefisien dapat saling dipindah sehingga representasi tidak unik. Pembatasan derajat menghilangkan kebebasan tersebut.

## CII05.03 — Faktor linear berbeda, logaritma dan koefisien

Pada bagian ini, semua faktor penyebut berbeda. Misalkan penyebut monik $Q(x)=\prod_{i=1}^n(x-r_i)$ dan pembilang sejati.

```math
\frac{P(x)}{Q(x)}=\sum_{i=1}^n\frac{A_i}{x-r_i}.
```

Kalikan kedua ruas dengan $Q$. Mula-mula identitas benar di luar akar penyebut. Karena kedua ruas kini polinom dan sama pada tak hingga banyak titik, keduanya identik sebagai polinom. Oleh karena itu kita **boleh** memasukkan $x=r_i$ ke identitas polinom tersebut, walaupun tidak boleh ke pecahan asal.

Saat $x=r_i$, semua suku selain yang ke-$i$ lenyap.

```math
A_i=\frac{P(r_i)}{\prod_{j\ne i}(r_i-r_j)}
=\frac{P(r_i)}{Q'(r_i)}.
```

Bentuk kedua memakai fakta bahwa $Q'(r_i)$ adalah turunan produk pada akar sederhana. Metode memasukkan akar ini sering disebut metode tutup atau *cover-up*. Bukti di atas menerangkan mengapa ia sah, bukan pembatalan nol dengan nol.

Jika penyebut tidak monik, rumus $P(r_i)/Q'(r_i)$ tetap memberi koefisien untuk penyebut $(x-r_i)$, asalkan memakai $Q$ asli. Jika memilih penyebut $a_ix+b_i$, skala koefisien dan antiturunannya perlu diperhitungkan.

### Contoh dengan tiga faktor

Hitung

```math
\int\frac{2x+3}{(x-2)(x+1)(x-4)}\,dx.
```

Akar penyebut adalah $2,-1,4$. Masukkan masing-masing ke identitas polinom.

```math
A=\frac{7}{3(-2)}=-\frac76,\qquad
B=\frac{1}{(-3)(-5)}=\frac1{15},
\qquad C=\frac{11}{2\cdot5}=\frac{11}{10}.
```

Pengecekan cepat: $A+B+C=0$, sesuai pembilang di bawah penyebut kubik yang derajatnya satu. Ini cek perlu, bukan bukti seluruh koefisien benar. Pengecekan penuh diperoleh dengan menjumlahkan pecahan dan membandingkan pembilang.

Integrasi menghasilkan

```math
-\frac76\ln|x-2|+\frac1{15}\ln|x+1|
+\frac{11}{10}\ln|x-4|+K.
```

Domain terpisah di $-1,2,4$. Konstanta $K$ boleh berbeda pada empat selang.

### Metode koefisien

Kadang lebih nyaman membandingkan koefisien daripada memasukkan akar. Misalkan

```math
\frac{5x-1}{(x+2)(x-3)}
=\frac A{x+2}+\frac B{x-3}.
```

Setelah dikalikan penyebut,

```math
5x-1=A(x-3)+B(x+2).
```

Koefisien $x$ memberi $A+B=5$; konstanta memberi $-3A+2B=-1$. Solusinya $A=11/5$, $B=14/5$. Kita memperoleh

```math
\int\frac{5x-1}{(x+2)(x-3)}\,dx
=\frac{11}5\ln|x+2|+\frac{14}5\ln|x-3|+K.
```

Mengapa koefisien harus sama? Selisih polinom identik nol, sehingga semua koefisiennya nol. Ini merupakan sistem persamaan linear dari Linear Algebra.

### Faktor bukan monik

Hitung $\int dx/[(2x+1)(x-3)]$. Tulis $A/(2x+1)+B/(x-3)$.

```math
1=A(x-3)+B(2x+1).
```

Dari $x=-1/2$ diperoleh $A=-2/7$; dari $x=3$ diperoleh $B=1/7$. Maka

```math
\int\frac{dx}{(2x+1)(x-3)}
=-\frac17\ln|2x+1|+\frac17\ln|x-3|+K.
```

Koefisien awal $-2/7$ berubah menjadi $-1/7$ karena $\int dx/(2x+1)=\ln|2x+1|/2$.

### Logaritma dan tanda

Turunan $\ln|x-r|$ adalah $1/(x-r)$ pada kedua sisi $r$. Jangan menulis hanya $\ln(x-r)$ jika hendak mencakup $x\lt r$.

Jika beberapa log digabung, identitas seperti $\ln|u|-\ln|v|=\ln|u/v|$ berlaku ketika $u,v$ tidak nol. Untuk koefisien pecahan real, hindari mengangkat bilangan negatif ke pangkat real tanpa nilai absolut. Lebih aman mempertahankan bentuk jumlah log.

Contoh integral tentu pada selang bebas singular:

```math
\int_0^1\frac{dx}{(x+1)(x+2)}
=[\ln(x+1)-\ln(x+2)]_0^1
=\ln\frac43.
```

Di selang ini kedua argumen positif sehingga nilai absolut tidak diperlukan dalam evaluasi.

## CII05.04 — Faktor linear berulang dan interval singular

### Multiplikitas

*Multiplikitas* (dari kata yang berkaitan dengan pengulangan) adalah banyaknya kemunculan suatu faktor. Jika $(x-r)^m$ membagi $Q$ tetapi $(x-r)^{m+1}$ tidak, $r$ merupakan akar bermultiplikitas $m$.

Pada akar berulang, rumus $P(r)/Q'(r)$ tidak berlaku, karena $Q'(r)=0$. Namun metode memasukkan akar masih dapat menentukan koefisien pangkat tertinggi.

Misalkan

```math
Q=(x-r)^m H(x),\qquad H(r)\ne0.
```

Tuliskan dekomposisi di sekitar faktor $x-r$ sebagai

```math
\frac P Q=\frac{A_m}{(x-r)^m}+\cdots+
\frac{A_1}{x-r}+\text{bagian lain}.
```

Kalikan $(x-r)^m$, lalu ambil limit $x\to r$. Bagian lain reguler di $r$ (dapat dievaluasi), semua suku pangkat lebih rendah lenyap, dan diperoleh $A_m=P(r)/H(r)$. Tidak perlu membagi nol.

### Satu faktor berulang

Hitung

```math
\int\frac{3x^2-2x+4}{(x+2)^3}\,dx.
```

Pilih $t=x+2$ (bukan akar nol pada domain). Karena $x=t-2$, pembilang menjadi $3t^2-14t+20$.

```math
\frac{3x^2-2x+4}{(x+2)^3}
=\frac3t-\frac{14}{t^2}+\frac{20}{t^3}.
```

Integralkan tiap pangkat:

```math
I=3\ln|x+2|+\frac{14}{x+2}
-\frac{10}{(x+2)^2}+C.
```

Ini metode penggeseran yang dibahas R3 hlm. 146: jika penyebut hanya satu faktor linear berpangkat, mengganti variabel menjadi faktor tersebut mengubah pembilang menjadi polinom biasa. Lebih singkat daripada membangun sistem besar.

### Campuran faktor berbeda dan berulang

Hitung

```math
\int\frac{x^2+5}{(x-1)^2(x+3)}\,dx.
```

Siapkan seluruh pangkat faktor berulang:

```math
\frac{x^2+5}{(x-1)^2(x+3)}
=\frac A{x-1}+\frac B{(x-1)^2}+\frac C{x+3}.
```

Kalikan penyebut:

```math
x^2+5=A(x-1)(x+3)+B(x+3)+C(x-1)^2.
```

Masukkan $x=1$: $6=4B$, sehingga $B=3/2$. Masukkan $x=-3$: $14=16C$, sehingga $C=7/8$. Koefisien $x^2$ memberi $A+C=1$, jadi $A=1/8$.

Integrasikan masing-masing:

```math
I=\frac18\ln|x-1|-\frac{3}{2(x-1)}
+\frac78\ln|x+3|+K.
```

Cek pembilang: koefisien $x^2$ ialah satu, koefisien $x$ ialah $2A+B-2C=0$, konstanta $-3A+3B+C=5$.

### Menentukan semua koefisien berulang dengan turunan

Metode ini berguna jika pangkat faktor besar. Dalam lingkungan $r$ tempat $H$ tidak nol, fungsi $F(x)=P(x)/H(x)$ cukup mulus. Kalikan dekomposisi oleh $(x-r)^m$:

```math
F(x)=A_m+A_{m-1}(x-r)+\cdots+A_1(x-r)^{m-1}
+(x-r)^m G(x),
```

dengan $G$ bagian lain yang reguler di $r$. Turunan hingga orde $m-1$ dari suku terakhir semuanya nol pada $r$, melalui aturan hasil kali.

Karena itu

```math
A_{m-k}=\frac{F^{(k)}(r)}{k!},
\qquad k=0,1,\ldots,m-1.
```

Ini adalah cara memperoleh koefisien lokal tanpa mengasumsikan deret Taylor tak hingga. Kita hanya memakai turunan hingga suatu orde tertentu dari identitas yang sudah terbukti.

Pada contoh sebelumnya $F(x)=(x^2+5)/(x+3)$ dan $m=2$. Selain $F(1)=3/2$, kita dapati

```math
F'(1)=\frac{2(1)(4)-(1+5)}{16}=\frac18.
```

Jadi dua koefisien dari blok berulang langsung diketahui.

### Integral pangkat linear

Untuk $a\ne0$ dan daerah dengan $ax+b\ne0$,

```math
\int\frac{dx}{ax+b}=\frac1a\ln|ax+b|+C.
```

Untuk bilangan bulat $j\ge2$,

```math
\int\frac{dx}{(ax+b)^j}
=\frac{(ax+b)^{1-j}}{a(1-j)}+C.
```

Buktikan dengan substitusi $t=ax+b$ atau dengan menurunkan ruas kanan. Perhatikan bahwa rumus kedua tidak digunakan pada $j=1$, sebab penyebut $1-j$ menjadi nol. Itulah batas yang melahirkan logaritma.

### Interval dan integral tak wajar

Jika faktor linear betul-betul merupakan pole pada fungsi asal, kita tidak boleh menyeberanginya memakai FTC biasa.

Contoh $\int_{-1}^1 dx/x^2$ bukan $[-1/x]_{-1}^1=-2$. Integran nonnegatif, jadi hasil negatif sudah menjadi tanda bahaya. Selang memuat nol dan antiturunan tidak didefinisikan di sana. Dengan batas aman, $\int_\varepsilon^1 dx/x^2=1/\varepsilon-1$ tumbuh tanpa batas. Pembahasan formal integral tak wajar disediakan pada bab berikutnya.

Demikian pula $\int_{-1}^1 dx/x$ tidak boleh dinyatakan nol sebagai integral tak wajar biasa hanya karena integran ganjil. Pembatasan simetris memberikan suatu *principal value* nol, tetapi dua integral satu sisi tidak konvergen sendiri. Konsep tersebut berbeda.

Pada setiap selang yang tidak memuat pole, FTC sah. Sebagai contoh:

```math
\int_0^1\frac{dx}{(x-2)^2}
=\left[-\frac1{x-2}\right]_0^1
=\frac12.
```

### Pemeriksaan yang seharusnya menjadi kebiasaan

1. Catat domain asli sebelum menyederhanakan.
2. Bagi jika pecahan tidak sejati.
3. Faktorkan penyebut di medan real. Cek multiplikitas.
4. Sediakan pembilang dengan derajat sesuai faktor dasar, termasuk seluruh pangkat.
5. Tentukan koefisien dari identitas polinom, bukan memasukkan akar ke pecahan tak terdefinisi.
6. Periksa dengan menyatukan pecahan lagi.
7. Integralkan pada selang aman dan verifikasi turunan. Untuk integral tentu, cek semua titik singular.

Faktor kuadrat tak teruraikan juga telah muncul dalam teorema dekomposisi. Antiturunannya memerlukan logaritma, arctan, serta rumus untuk pangkat kuadrat; metode itu dibahas setelah bagian ini.

## Latihan bertahap

Untuk setiap antiturunan, nyatakan domain alami ekspresi asal. Gunakan konstanta yang boleh berbeda pada komponen domain.

### A. Pembagian dan domain (1–12)

1. Tentukan apakah $(x^2+1)/(x^3-1)$ sejati.
2. Tentukan apakah $(2x^3-1)/(x^3+4)$ sejati; lakukan pembagian.
3. Bagi $x^3+2x+1$ dengan $x-2$.
4. Hitung $\int (x^3+2x+1)/(x-2)\,dx$.
5. Bagi $3x^4-x^2+1$ dengan $x^2+1$.
6. Tulis bentuk pembagian untuk $P/Q$ jika $Q$ konstanta tak nol.
7. Hitung $\int (x^2-9)/(x-3)\,dx$ dengan domain asal.
8. Fungsi pada soal 7 dapat diperluas kontinu di $3$. Nilai baru yang diperlukan?
9. Bedakan lubang yang dapat dihapus dan pole dengan $\frac{x(x-1)}{x}$ versus $\frac{x-1}{x}$.
10. Tulis dekomposisi hasil pembagian $(x^3+1)/(x+1)^2$. Hitung integralnya.
11. Hitung $\int(4x^2+2x-3)/(2x-1)\,dx$ dengan pembagian panjang.
12. Jelaskan mengapa besar nilai fungsi di suatu titik tidak menentukan apakah pecahan sejati.

### B. Teorema dan faktorisasi (13–24)

13. Faktorkan $x^2-4x+4$ menjadi faktor dasar real. Tentukan multiplikitasnya.
14. Apakah $x^2+2x+5$ tak teruraikan di real? Buktikan melalui diskriminan.
15. Faktorkan $x^4+4$ menjadi dua kuadrat real tanpa akar real.
16. Dari akar kompleks $2\pm3i$, tulis faktor kuadrat monik real.
17. Apakah polinom $x^4+4$ berakar real? Apakah tak teruraikan di real? Bedakan.
18. Siapkan bentuk pecahan parsial sejati dengan penyebut $(x-1)^3(x+2)$.
19. Siapkan bentuk pecahan parsial sejati dengan penyebut $(x+1)^2(x^2+1)^2$; hitung jumlah koefisien skalar yang belum diketahui.
20. Jelaskan mengapa penyebut $(x-2)^3$ tidak memerlukan pembilang kuadrat di suku berpenyebut pangkat tiga.
21. Gunakan identitas Bezout $(-1)(x-2)+(x-1)=1$ untuk memecah $1/[(x-2)(x-1)]$.
22. Jika $\Delta B T+\Delta C S=0$ dengan $S,T$ koprima dan $\deg\Delta B\lt \deg S$, buktikan $\Delta B=0$.
23. Jelaskan mengapa bagian polinom $K$ dalam bukti pisah blok harus nol jika semua pecahan yang terlibat sejati.
24. Untuk faktor kuadrat $q$ berpangkat tiga, berapa banyak pembilang linear? Mengapa mereka tidak boleh digabung sebagai satu pembilang linear saja?

### C. Faktor linear berbeda (25–37)

25. Uraikan dan integralkan $1/[(x-2)(x+4)]$.
26. Uraikan dan integralkan $(3x+2)/[(x-1)(x+2)]$.
27. Gunakan perbandingan koefisien untuk $(4x+1)/[(x-3)(x+1)]$.
28. Untuk $P=1$ dan $Q=x(x-1)(x+2)$, gunakan $A_i=P(r_i)/Q'(r_i)$.
29. Integralkan fungsi hasil soal 28.
30. Hitung $\int (x+4)/[(2x-3)(x+1)]\,dx$.
31. Hitung $\int dx/[(3x-1)(2x+1)]$.
32. Uraikan $x^2/[(x-1)(x-2)(x-3)]$.
33. Mengapa koefisien $A+B+C$ pada soal 32 harus bernilai satu?
34. Hitung $\int_0^1 dx/[(x+2)(x+3)]$.
35. Hitung $\int_2^3 dx/[(x-1)x]$.
36. Gabungkan $\ln|x-2|-\ln|x+1|$ menjadi satu log dan sebutkan domainnya.
37. Pada pecahan $(x-1)/[(x-1)(x+2)]$, berapa koefisien di bawah $(x-1)$? Apa yang terjadi pada domain?

### D. Faktor linear berulang (38–50)

38. Hitung $\int (x+5)/(x+1)^2 dx$ dengan variabel $t=x+1$.
39. Hitung $\int(2x^2+1)/(x-2)^3 dx$ dengan penggeseran.
40. Hitung $\int dx/(3x+2)^4$.
41. Tentukan dekomposisi $1/[x^2(x+1)]$ dan integralkan.
42. Tentukan dekomposisi $(2x+3)/[(x-1)^2(x+1)]$.
43. Integralkan fungsi pada soal 42.
44. Untuk $P=1,Q=(x-2)^3(x+1)$, tentukan koefisien blok $A_3,A_2,A_1$ dengan turunan $F=1/(x+1)$.
45. Tentukan koefisien di bawah $(x+1)$ pada soal 44.
46. Integralkan fungsi soal 44.
47. Hitung $\int_0^1 dx/(x+1)^3$.
48. Apakah hasil $[-1/x]_{-2}^2=-1$ sah untuk $\int_{-2}^2 dx/x^2$? Jelaskan.
49. Hitung $\int (x-1)^2/(x-1)^4dx$, perhatikan domain awal.
50. Untuk $(x+1)/[(x-2)^2(x+3)^2]$, tulis struktur pecahan parsial dan temukan koefisien kedua pangkat tertinggi hanya dengan substitusi akar.

## Solusi latihan

1. Sejati: derajat dua lebih kecil dari tiga.
2. Tidak sejati. $2x^3-1=2(x^3+4)-9$, sehingga pecahan $2-9/(x^3+4)$, di domain penyebut tak nol.
3. $x^3+2x+1=(x-2)(x^2+2x+6)+13$. Hasil bagi $x^2+2x+6$, sisa 13.
4. Gunakan hasil 3. Antiturunan $x^3/3+x^2+6x+13\ln|x-2|+C$, domain $x\ne2$.
5. $3x^4-x^2+1=(x^2+1)(3x^2-4)+5$. Hasil bagi $3x^2-4$, sisa 5.
6. $S=P/Q$ adalah polinom dan $R=0$. Karena konstanta tak nol tidak berakar, domain seluruh real.
7. Untuk $x\ne3$, pecahan sama dengan $x+3$. Antiturunan $x^2/2+3x+C$ pada masing-masing sisi 3.
8. Nilai 6, yaitu limit $x+3$ ketika $x\to3$.
9. Pecahan pertama sama dengan $x-1$ untuk $x\ne0$, dan limit $-1$ di nol; lubang dapat dihapus. Yang kedua $1-1/x$, tidak memiliki limit berhingga di nol; pole.
10. $x^3+1=(x+1)^2(x-2)+(3x+3)$. Pecahan sama dengan $x-2+3/(x+1)$. Antiturunan $x^2/2-2x+3\ln|x+1|+C$, $x\ne-1$.
11. $4x^2+2x-3=(2x-1)(2x+2)-1$. Integral $x^2+2x-\tfrac12\ln|2x-1|+C$, $x\ne1/2$.
12. Ke-sejati-an adalah perbandingan derajat polinom, bukan evaluasi numerik. Misal $1000/(x+1)$ sejati walaupun nilainya 1000 di nol.
13. $(x-2)^2$, akar 2 bermultiplikitas dua.
14. Diskriminan $2^2-4(1)(5)=-16\lt 0$; kuadrat tanpa akar real, sehingga tak teruraikan di real.
15. $x^4+4=(x^2+2)^2-(2x)^2=(x^2-2x+2)(x^2+2x+2)$. Masing-masing diskriminan $4-8=-4$.
16. $(x-2)^2+9=x^2-4x+13$.
17. Tidak memiliki akar real karena $x^4+4\gt 0$. Namun terurai di real seperti soal 15; derajat empat dapat merupakan produk dua kuadrat tanpa akar real.
18. $A/(x-1)+B/(x-1)^2+C/(x-1)^3+D/(x+2)$.
19. $A/(x+1)+B/(x+1)^2+(Cx+D)/(x^2+1)+(Ex+F)/(x^2+1)^2$. Enam koefisien skalar, sama dengan derajat penyebut.
20. Tulis pembilang dalam variabel $t=x-2$ sebagai $a_0+a_1t+a_2t^2$. Bagi $t^3$: muncul $a_0/t^3+a_1/t^2+a_2/t$. Jadi pembilang kuadrat dapat dipisah menjadi tiga konstanta; mengizinkan keduanya membuat parameter redundan.
21. Bagi Bezout dengan $(x-2)(x-1)$: hasil $1/(x-2)-1/(x-1)$.
22. $S$ membagi $\Delta B T$ dari identitas awal. Karena $US+VT=1$, kalikan dengan $\Delta B$: tiap suku habis dibagi $S$. Maka $S\mid\Delta B$. Derajat terlalu kecil kecuali $\Delta B=0$.
23. Semua pecahan sejati menuju nol ketika $x\to+\infty$; maka $K$ menuju nol. Polinom tidak nol tidak mungkin menuju nol pada $+\infty$.
24. Tiga, masing-masing derajat paling tinggi satu. Blok penyebut $q^3$ memberi enam derajat kebebasan. Satu pembilang linear hanya membawa dua; tidak cukup untuk semua pembilang sejati derajat kurang dari enam.
25. Koefisien $1/6$ dan $-1/6$. Antiturunan $\frac16\ln|x-2|-\frac16\ln|x+4|+C$, $x\ne2,-4$.
26. Akar 1 memberi $5/3$, akar $-2$ memberi $4/3$. Antiturunan $(5/3)\ln|x-1|+(4/3)\ln|x+2|+C$, $x\ne1,-2$.
27. $4x+1=A(x+1)+B(x-3)$, sehingga $A+B=4,A-3B=1$. $A=13/4,B=3/4$.
28. Pada akar $0,1,-2$, hasil berturut-turut $-1/2,1/3,1/6$. Jumlah nol, cocok dengan pembilang konstanta.
29. $-\frac12\ln|x|+\frac13\ln|x-1|+\frac16\ln|x+2|+C$, $x\ne0,1,-2$.
30. $x+4=A(x+1)+B(2x-3)$. Akar $3/2$ memberi $A=(11/2)/(5/2)=11/5$, akar $-1$ memberi $B=3/(-5)=-3/5$. Integral $(11/10)\ln|2x-3|-(3/5)\ln|x+1|+C$, $x\ne3/2,-1$.
31. $1=A(2x+1)+B(3x-1)$. $A=3/5,B=-2/5$. Integral $(1/5)\ln|3x-1|-(1/5)\ln|2x+1|+C$, $x\ne1/3,-1/2$.
32. Pada $r=1,2,3$, koefisien $1/2,-4,9/2$. Dekomposisi $\frac1{2(x-1)}-\frac4{x-2}+\frac9{2(x-3)}$.
33. Setelah mengalikan penyebut, setiap produk dua faktor monik memiliki koefisien $x^2$ satu. Koefisien $x^2$ pembilang adalah satu, maka jumlah ketiga koefisien harus satu.
34. Dekomposisi $1/(x+2)-1/(x+3)$. Nilai batas $\ln(3/4)-\ln(2/3)=\ln(9/8)$.
35. $1/(x-1)-1/x$. Nilai batas $\ln(2/3)-\ln(1/2)=\ln(4/3)$.
36. $\ln|(x-2)/(x+1)|$, $x\ne2,-1$.
37. Pembilang di akar 1 nol, sehingga koefisien log untuk $x-1$ nol. Fungsi tetap asalnya tidak terdefinisi di 1 dan $-2$; bentuk yang disederhanakan $1/(x+2)$ memiliki perluasan di 1.
38. $t=x+1$, pembilang $t+4$. Hasil $\ln|x+1|-4/(x+1)+C$, $x\ne-1$.
39. $t=x-2$, pembilang $2t^2+8t+9$. Hasil $2\ln|x-2|-8/(x-2)-9/[2(x-2)^2]+C$, $x\ne2$.
40. Substitusi $t=3x+2$. Hasil $-1/[9(3x+2)^3]+C$, $x\ne-2/3$.
41. $1=Ax(x+1)+B(x+1)+Cx^2$. Dari akar, $B=1,C=1$; koefisien $x^2$ memberi $A=-1$. Integral $-\ln|x|-1/x+\ln|x+1|+C$, $x\ne0,-1$.
42. $2x+3=A(x-1)(x+1)+B(x+1)+C(x-1)^2$. $B=5/2$, $C=1/4$, $A=-1/4$. Koefisien $x$ ialah $B-2C=2$.
43. $-\tfrac14\ln|x-1|-\frac5{2(x-1)}+\tfrac14\ln|x+1|+C$, $x\ne1,-1$.
44. $F(2)=1/3$, $F'(2)=-1/9$, $F''(2)/2=1/27$. Maka $A_3=1/3,A_2=-1/9,A_1=1/27$.
45. Masukkan $x=-1$ ke identitas polinom: $1=C(-3)^3$, jadi $C=-1/27$.
46. $\frac1{27}\ln|x-2|+\frac1{9(x-2)}-\frac1{6(x-2)^2}-\frac1{27}\ln|x+1|+K$, $x\ne2,-1$.
47. $[-1/(2(x+1)^2)]_0^1=3/8$.
48. Tidak sah. Pole nol berada di interior, sehingga FTC tidak berlaku langsung. Selain itu integran positif dan integral pada $[\varepsilon,2]$ menuju tak hingga.
49. Setelah pembatalan masih $x\ne1$. Antiturunan $-1/(x-1)+C$.
50. Struktur $A/(x-2)+B/(x-2)^2+C/(x+3)+D/(x+3)^2$. Akar 2 memberi $B=3/25$, akar $-3$ memberi $D=-2/25$. Dua koefisien lain memerlukan turunan atau perbandingan koefisien.

## Evaluasi mandiri

1. Bagi $(2x^3+x^2-1)/(x^2-1)$, kemudian integralkan pada setiap komponen domain.
2. Buktikan teorema pecahan parsial untuk penyebut $S T$, $S,T$ koprima, dan pembilang sejati. Sertakan keunikan.
3. Faktorkan $16x^4+1$ di real menjadi dua kuadrat tak teruraikan. Jelaskan mengapa tidak adanya akar real tidak cukup untuk menyebut tak teruraikan.
4. Siapkan dekomposisi sejati untuk $(x-1)^2(2x+3)^3(x^2+4)$ dan hitung jumlah parameter.
5. Hitung $\int(4x^2-3x+2)/[(x-1)(x+2)(x-3)]dx$; verifikasi dengan koefisien.
6. Hitung $\int (x+1)/[(3x-2)(x-4)]dx$.
7. Hitung $\int(2x^2+x+4)/(x+1)^3dx$ menggunakan penggeseran.
8. Hitung $\int dx/[(x-1)^2(x+2)^2]$ dengan menentukan koefisien menggunakan turunan. Verifikasi tanda pangkat.
9. Tentukan nilai $\int_0^1 dx/[(x+1)^2(x+2)]$ melalui pecahan parsial.
10. Dua orang menyederhanakan $x/(x^2)$ dan $x^2/(x^2)$ pada $x\ne0$. Apakah masing-masing dapat diperluas kontinu di nol? Jelaskan akibat untuk FTC biasa pada $[-1,1]$.

## Solusi evaluasi

1. $2x^3+x^2-1=(x^2-1)(2x+1)+2x$. Pecahan $2x+1+2x/(x^2-1)$. Antiturunan $x^2+x+\ln|x^2-1|+C$; domain $x\ne\pm1$.
2. Bezout $US+VT=1$ memberi $P/(ST)=PV/S+PU/T$. Bagi pembilang setiap pecahan dengan penyebutnya; sisa $B,C$ memenuhi batas derajat. Bagian polinom yang muncul harus nol karena seluruh pecahan sejati menuju nol pada tak hingga. Untuk keunikan, selisih identitas polinom $\Delta B T+\Delta C S=0$ memberi $S\mid\Delta B$ karena koprima; batas derajat memberi $\Delta B=0$. Lalu $\Delta C=0$.
3. Ambil $z=2x$. Maka $16x^4+1=z^4+1=(z^2+\sqrt2 z+1)(z^2-\sqrt2 z+1)$. Diskriminan tiap kuadrat dalam $z$ ialah $-2$. Pada $x$ faktor $4x^2\pm2\sqrt2 x+1$ juga memiliki diskriminan negatif. Produk ini tanpa akar real namun terurai.
4. Struktur $A/(x-1)+B/(x-1)^2+C/(2x+3)+D/(2x+3)^2+E/(2x+3)^3+(Fx+G)/(x^2+4)$. Tujuh parameter, sesuai jumlah derajat penyebut $2+3+2=7$.
5. Pada akar $1,-2,3$, koefisien masing-masing $3/(-6)=-1/2$, $24/15=8/5$, $29/10$. Jumlah $4$, cocok koefisien $x^2$. Gabungkan pembilang: $-\tfrac12(x+2)(x-3)+\tfrac85(x-1)(x-3)+\tfrac{29}{10}(x-1)(x+2)$ memberi koefisien $4,-3,2$. Integral $-\tfrac12\ln|x-1|+\tfrac85\ln|x+2|+\tfrac{29}{10}\ln|x-3|+C$, domain $x\ne1,-2,3$.
6. $x+1=A(x-4)+B(3x-2)$. Akar $2/3$ memberi $A=(5/3)/(-10/3)=-1/2$; $x=4$ memberi $B=5/10=1/2$. Integral $-\tfrac16\ln|3x-2|+\tfrac12\ln|x-4|+C$, $x\ne2/3,4$.
7. $t=x+1$, pembilang $2(t-1)^2+(t-1)+4=2t^2-3t+5$. Integral $2\ln|x+1|+3/(x+1)-5/[2(x+1)^2]+C$, $x\ne-1$.
8. Di $r=1$, $F=(x+2)^{-2}$; $F(1)=1/9,F'(1)=-2/27$. Di $r=-2$, $F=(x-1)^{-2}$; $F(-2)=1/9,F'(-2)=2/27$. Pecahan berulang $\frac{-2}{27(x-1)}+\frac1{9(x-1)^2}+\frac2{27(x+2)}+\frac1{9(x+2)^2}$. Antiturunan $-\frac2{27}\ln|x-1|-\frac1{9(x-1)}+\frac2{27}\ln|x+2|-\frac1{9(x+2)}+C$, $x\ne1,-2$.
9. Geser $t=x+1$. Dekomposisi $1/[t^2(t+1)]=-1/t+1/t^2+1/(t+1)$. Antiturunan $-\ln t-1/t+\ln(t+1)$. Nilai batas di $t=2$ dan $1$: $\frac12+\ln(3/4)$.
10. $x/x^2=1/x$, pole dan tidak dapat diperluas kontinu. FTC biasa tidak sah pada selang melintasi nol. $x^2/x^2=1$ pada $x\ne0$, dapat diperluas dengan nilai satu. Integral fungsi yang diperluas pada $[-1,1]$ adalah dua; nyatakan perluasan terlebih dahulu.

## Ringkasan dan audit belajar

Pecahan rasional memerlukan data tentang domain, pembagian polinom, dan faktor penyebut. Teorema dekomposisi menjamin bahwa penyebut real dapat ditangani dengan faktor linear dan kuadrat tak teruraikan, termasuk setiap pangkat yang muncul. Keunikan datang dari sifat koprima dan algoritma pembagian, bukan tebakan.

Akar berbeda dapat menentukan koefisien melalui identitas polinom, sedangkan akar berulang memerlukan pangkat tambahan dan dapat memanfaatkan turunan lokal. Untuk faktor linear, hasil integral adalah kombinasi polinom, logaritma dengan nilai absolut, dan pangkat negatif. Konstanta bebas dapat berbeda di selang terpisah.

R6 hlm. 185–186, 191–193 dan R4 hlm. 377–386 juga memuat penyebut kuadrat dan campuran kuadrat. R3 Bab XIII hlm. 142–146 meliputi pembilang linear pada faktor kuadrat berulang; Bab XX hlm. 231–234 memperlihatkan integrasi logaritma dari faktor linear tetapi pada contoh domain nilai absolut perlu diperiksa. Bagian ini mengaudit teori pemecahan umum dan melengkapi integral faktor linear; **belum** mengklaim penguasaan integral kuadrat, yang akan dibahas pada kelanjutan CII05.
