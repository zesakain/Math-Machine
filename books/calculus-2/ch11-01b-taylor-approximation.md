# Bab 11.1 B — Menggunakan polinom Taylor dengan kendali galat

Polinom Taylor bukan hanya daftar koefisien turunan. Kita dapat membangun polinom yang mendekati fungsi tertentu, melakukan operasi aljabar pada pendekatan tersebut, memperkirakan angka dan akar persamaan, serta menentukan kapan seluruh deret Taylor benar-benar mewakili fungsi.

Bab ini sengaja memisahkan **polinom berhingga** dari **deret tak hingga**. Menghapus suku sisa tanpa alasan adalah salah satu kesalahan paling berbahaya dalam penggunaan Taylor.

**Prasyarat:** polinom Taylor, formulasi sisa Peano/Lagrange dan integral dari bagian sebelumnya, deret geometrik berhingga, substitusi, kontinuitas, Teorema Nilai Rata-Rata, serta aturan turunan.

**Rujukan:** R4, Michael Spivak, *Calculus*, Bab 20 hlm. 420–441, khususnya hlm. 420–430, soal 5–16,22–23,27–28; Bab 24 hlm. 499–525, khususnya hlm. 510–516 (batas antara polinom dengan representasi deret). R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 13 hlm. 291–304 (aproksimasi dan sisa Taylor). R7, Courant–Robbins, VIII Supplement §3 hlm. 472–482 (audit sumber tim, deret geometrik dan pendekatan deret). Contoh dan latihan disusun sendiri. Teori konvergensi seragam deret pangkat dan operasi suku demi suku berkembang tersendiri pada bab berikutnya.

## CII11.06 — Deret geometri berhingga, arctan dan logaritma

### Identitas, bukan dugaan atas deret

Untuk setiap bilangan bulat $N\ge0$ dan $z\ne1$, identitas penjumlahan berhingga memberi

```math
\frac1{1-z}=\sum_{k=0}^{N}z^k+\frac{z^{N+1}}{1-z}.
```

Tidak ada syarat $|z|\lt 1$ untuk identitas berhingga. Syarat tersebut baru diperlukan jika suku sisa hendak dibuat nol ketika $N\to\infty$.

Gunakan $z=-t^2$:

```math
\frac1{1+t^2}
=\sum_{k=0}^{N}(-1)^k t^{2k}
+\frac{(-1)^{N+1}t^{2N+2}}{1+t^2}.
```

Karena ruas kanan jumlah berhingga ditambah satu fungsi sisa, seluruhnya dapat diintegralkan tanpa mempertukarkan limit dengan integral.

### Polinom arctan dan sisa eksak

Turunan arctan principal adalah $1/(1+t^2)$ dan $\arctan0=0$. Integralkan identitas dari 0 ke $x$:

```math
\arctan x=
\sum_{k=0}^{N}\frac{(-1)^k x^{2k+1}}{2k+1}
+R_N(x),
\qquad
R_N(x)=(-1)^{N+1}\int_0^x\frac{t^{2N+2}}{1+t^2}\,dt.
```

Karena $1+t^2\ge1$, untuk $x$ positif maupun negatif berlaku

```math
|R_N(x)|\le\frac{|x|^{2N+3}}{2N+3}.
```

Untuk $x\ge0$, tanda sisa sama dengan $(-1)^{N+1}$; pada $x\lt 0$, orientasi integral membalik tanda. Ketaksamaan ini cukup untuk membuktikan polinom tersebut adalah polinom Taylor hingga derajat $2N+1$ pada nol: sisanya $O(x^{2N+3})=o(x^{2N+1})$ dan koefisien unik dari bagian sebelumnya.

Untuk $|x|\le1$, batas sisa menuju nol ketika $N\to\infty$. Dengan demikian representasi deret arctan sah pada seluruh $[-1,1]$.

Jika $|x|\gt 1$, suku deret tidak menuju nol, karena $|x|^{2k+1}/(2k+1)$ membesar. Meski arctan didefinisikan pada seluruh real, deret Taylor pusat nol ini tidak mewakilinya di sana.

### Logaritma melalui identitas serupa

Gunakan $z=-t$ sehingga

```math
\frac1{1+t}
=\sum_{k=0}^{N}(-1)^k t^k+
\frac{(-1)^{N+1}t^{N+1}}{1+t},
\qquad t\gt -1.
```

Integralkan dari 0 ke $x\gt -1$:

```math
\ln(1+x)=
\sum_{k=0}^{N}\frac{(-1)^k x^{k+1}}{k+1}
+(-1)^{N+1}\int_0^x\frac{t^{N+1}}{1+t}\,dt.
```

Untuk $x\ge0$, penyebut pada selang integrasi paling sedikit satu. Maka

```math
|R_N(x)|\le\frac{x^{N+2}}{N+2}.
```

Untuk $-1\lt x\lt 0$, penyebut paling sedikit $1+x\gt 0$:

```math
|R_N(x)|\le\frac{|x|^{N+2}}{(N+2)(1+x)}.
```

Jika $|x|\lt 1$, batas masing-masing menuju nol. Pada $x=1$, batas $1/(N+2)$ juga menuju nol. Pada $x=-1$, fungsi log tidak terdefinisi dan deret menjadi negatif harmonik. Jika $x\gt 1$, suku deret gagal menuju nol.

Jadi representasi pusat nol untuk $\ln(1+x)$ berlaku pada $(-1,1]$.

### Rumus perkiraan manual

Misalkan kita menginginkan $\ln(3/2)$ dengan galat paling banyak $10^{-3}$. Ambil $x=1/2$ dan $N=5$, sehingga polinom memiliki enam suku. Batas sisa

```math
\frac{(1/2)^7}{7}=\frac1{896}\lt 0.00112.
```

Ini belum menjamin target $0.001$. Naikkan ke $N=6$. Batas menjadi $1/(8\cdot2^8)=1/2048\lt 0.001$. Dengan demikian tujuh suku cukup.

Jika memakai angka desimal, hitung galat pembulatan aritmetika secara terpisah. Batas analitis di atas hanya mengendalikan pemotongan polinom.

### Deret Leibniz untuk pi

Gottfried Wilhelm Leibniz adalah salah satu tokoh sejarah kalkulus. Dengan $x=1$ pada formula arctan, $\arctan1=\pi/4$, maka

```math
\frac\pi4
=1-\frac13+\frac15-\frac17+\cdots.
```

Jika berhenti pada indeks $N$ (jumlah $N+1$ suku), galat untuk $\pi$ tidak melebihi $4/(2N+3)$. Agar galat kurang dari $0.001$, batas sederhana ini memerlukan $2N+3\gt 4000$, sehingga $N\ge1999$ cukup untuk jaminan tersebut. Secara matematis sah, tetapi sangat tidak efisien untuk perhitungan manual.

### Mempercepat dengan identitas sudut

Formula Machin menggunakan argumen kecil:

```math
\frac\pi4=4\arctan\frac15-\arctan\frac1{239}.
```

Buktikan: jika $\alpha=\arctan(1/5)$, maka $\tan(2\alpha)=5/12$ dan $\tan(4\alpha)=120/119$. Formula tangen selisih memberi

```math
\tan(4\alpha-\arctan(1/239))
=\frac{120/119-1/239}{1+(120/119)(1/239)}=1.
```

Sudut tersebut berada di $(0,\pi/2)$: $\alpha\lt 1/5$ dari integral arctan, jadi $4\alpha\lt 4/5\lt \pi/2$; dan $\alpha\ge (1/5)/(1+1/25)=5/26\gt 1/239\gt \arctan(1/239)$, sehingga selisih positif. Pada cabang ini satu-satunya sudut dengan tangen satu adalah $\pi/4$.

Ambil empat suku arctan $1/5$ dan satu suku arctan $1/239$. Perkiraan rasional

```math
P=16\left(\frac15-\frac1{3\cdot5^3}
+\frac1{5\cdot5^5}-\frac1{7\cdot5^7}\right)-\frac4{239}.
```

Galat absolut paling banyak

```math
\frac{16}{9\cdot5^9}+\frac4{3\cdot239^3}
\lt 0.00000101.
```

Dengan pembagian panjang biasa, $3.14159167\lt P\lt 3.14159168$. Maka $\pi$ berada antara $3.14159066$ dan $3.14159269$, seluruh rentang membulat ke $3.14159$ pada lima angka di belakang koma. Perhatikan bahwa kita mengunci pembulatan melalui selang galat, bukan membandingkan dengan nilai $\pi$ yang dianggap sudah diketahui.

## CII11.07 — Operasi polinom Taylor dan sisa

### Truncation atau pemotongan

*Truncation* berkaitan dengan Latin *truncare*, memotong. Di sini $[P]_n$ berarti membuang semua suku polinom $P(a+h)$ berpangkat lebih besar dari $n$ dalam variabel $h=x-a$.

Polinom dipahami dalam variabel yang berpusat di titik aproksimasi. Jangan memotong pangkat $x$ mentah jika pusatnya bukan nol.

Misalkan $f(a+h)=P(h)+O(h^{n+1})$ dan $g(a+h)=Q(h)+O(h^{n+1})$. Notasi $O(h^{n+1})$ berarti nilai absolut sisa dibatasi $C|h|^{n+1}$ dekat nol. Kita dapat juga memakai $o(h^n)$, yang berarti rasio sisa terhadap $h^n$ menuju nol. Polinom Taylor unik di antara polinom derajat paling tinggi $n$ yang mempunyai sisa $o(h^n)$.

### Jumlah dan produk

Jika $P,Q$ keduanya derajat paling tinggi $n$, maka penjumlahan memberi

```math
T_n(f+g)=P+Q.
```

Untuk produk, kembangkan:

```math
fg=(P+R_f)(Q+R_g)
=PQ+PR_g+QR_f+R_fR_g.
```

Polinom $P,Q$ terbatas dekat $h=0$. Sisa terakhir semuanya $O(h^{n+1})$ karena faktor polinom terbatas dan kedua sisa kecil. Bagian $PQ-[PQ]_n$ hanya memuat pangkat $\ge n+1$, juga $O(h^{n+1})$.

Jadi

```math
T_n(fg)=[PQ]_n.
```

Dalam notasi koefisien, bila $P=\sum_{k=0}^n a_kh^k$, $Q=\sum_{k=0}^n b_kh^k$, koefisien produk orde $j$ ialah $\sum_{k=0}^j a_kb_{j-k}$. Ini perkalian **hingga** dari polinom, bukan izin menukar urutan dua penjumlahan tak hingga.

Contoh:

```math
e^x=1+x+\frac{x^2}{2}+\frac{x^3}{6}+O(x^4),
\qquad
\cos x=1-\frac{x^2}{2}+O(x^4).
```

Perkalian dan pemotongan orde tiga memberi

```math
e^x\cos x
=1+x+0x^2-\frac{x^3}{3}+O(x^4).
```

Suku $x^2$ lenyap karena pembatalan koefisien. Karena itu mengetahui orde masing-masing sisa penting agar tidak salah mengambil limit saat pembilang utama saling membatalkan.

### Pusat yang dipilih

Polinom $x^3-2x+1$ dinyatakan dalam $h=x-2$ menjadi

```math
(2+h)^3-2(2+h)+1=5+10h+6h^2+h^3.
```

Ini identitas eksak, karena polinom asli derajat tiga. Jika kita memiliki polinom pendekatan dengan sisa di sekitar $a$, menulis ulang polinom itu dalam $x-b$ **tidak otomatis** menjadi polinom Taylor fungsi di $b$. Kontrol sisanya mungkin hanya berlaku dekat $a$. Untuk mendapatkan jaminan di pusat baru, bangun sisa dari turunan sekitar $b$ atau buktikan ulang batas yang sesuai.

Contoh, memperkirakan $\sqrt{4.2}$ lebih nyaman memakai pusat 4, karena akar dan turunannya sederhana di sana. Taylor orde dua:

```math
\sqrt{4+h}=2+\frac h4-\frac{h^2}{64}+R_2(h).
```

Untuk $h=0.2$, perkiraan $2.049375$. Turunan ketiga fungsi akar ialah $3/(8x^{5/2})$. Pada $[4,4.2]$, batasnya $3/(8\cdot4^{5/2})=3/256$. Lagrange memberi $|R_2|\le(3/256)(0.2)^3/6=1/64000$, sekitar $0.000015625$. Ini menjamin selang yang memuat nilai akar sesungguhnya.

### Komposisi dan pusat dalam

Jika $g(a)=b$, tulis $g(a+h)=b+Q(h)+R_g(h)$ dengan $Q(0)=0$. Polinom Taylor luar harus berpusat di $b$, yaitu

```math
f(b+t)=P(t)+R_f(t).
```

Jika kedua sisa $O(h^{n+1})$ atau $O(t^{n+1})$ dalam variabel yang sesuai dan $g(a+h)-b=O(h)$, maka $R_f(g(a+h)-b)=O(h^{n+1})$.

Selain itu $P(Q+R_g)-P(Q)=O(h^{n+1})$, dari identitas selisih pangkat $u^j-v^j=(u-v)\sum_{k=0}^{j-1}u^{j-1-k}v^k$ dan keterbatasan faktor-faktor dekat nol.

Akibatnya,

```math
T_n(f\circ g)=[P(Q(h))]_n.
```

Dengan versi sisa $o(h^n)$, argumen sama; sisa tetap kecil pada orde yang diminta.

Contoh $f(x)=\sin(x^3)$. Dari $\sin t=t-t^3/6+O(t^5)$,

```math
\sin(x^3)=x^3-\frac{x^9}{6}+O(x^{15}).
```

Jadi turunan di nol pada orde 3 bernilai $3!$, pada orde 9 bernilai $-9!/6$, dan koefisien seluruh pangkat lainnya yang tampak hingga orde 14 nol.

Secara umum, untuk $g(x^m)$ dengan $m$ bilangan bulat positif, koefisien pangkat $mj$ sama dengan koefisien pangkat $j$ dari Taylor $g$ pada nol. Pernyataan ini hanya meliputi turunan yang benar-benar ada, dan dibuktikan dengan substitusi ke polinom Taylor hingga derajat yang diperlukan.

### Kebalikan fungsi nonnol

Jika $f(a)=c\ne0$, tulis $f(a+h)=c(1-w(h))$ dengan $w(0)=0$. Karena $w(h)=O(h)$ untuk fungsi terdiferensialkan di pusat, identitas geometrik berhingga memberi

```math
\frac1{f(a+h)}
=\frac1c\sum_{k=0}^{n}w(h)^k
+\frac{w(h)^{n+1}}{c(1-w(h))}.
```

Suku sisa $O(h^{n+1})$, sebab penyebut tetap dibatasi menjauhi nol dekat pusat. Ganti $w$ dengan polinom Taylornya dan potong hingga orde $n$ menggunakan aturan komposisi.

Contoh:

```math
\cos x=1-\frac{x^2}{2}+\frac{x^4}{24}+O(x^6).
```

Pakai $w=x^2/2-x^4/24+O(x^6)$. Dari $1+w+w^2+\cdots$, suku hingga pangkat empat:

```math
\frac1{\cos x}
=1+\frac{x^2}{2}+\frac{5x^4}{24}+O(x^6).
```

Kemudian

```math
\tan x=\sin x\,\frac1{\cos x}
=x+\frac{x^3}{3}+\frac{2x^5}{15}+O(x^7).
```

Syarat $\cos0\ne0$ diperlukan. Jika penyebut nol di pusat, kita harus memisahkan faktor pangkat yang menyebabkan nol dan memeriksa apakah hasil bagi masih mempunyai perluasan.

### Turunan dan integral koefisien

Dari definisi koefisien Taylor, jika $a_k=f^{(k)}(a)/k!$, maka koefisien orde $k$ pada $f'$ adalah $(k+1)a_{k+1}$, asalkan turunan yang diperlukan ada.

Kita tidak membuktikan ini dengan menurunkan suku sisa $O(h^{n+1})$ secara bebas. Sebuah fungsi kecil dapat mempunyai turunan yang besar atau berosilasi. Rumus koefisien berasal dari turunan sesungguhnya di pusat.

Untuk integral, jika $f(a+h)=P(h)+O(h^{n+1})$, integrasikan dari 0 ke $h$. Sisa integral dibatasi $C|h|^{n+2}/(n+2)$, sehingga

```math
\int_a^{a+h}f(t)dt
=\sum_{k=0}^n\frac{a_k h^{k+1}}{k+1}+O(h^{n+2}).
```

Ini operasi pada jumlah **berhingga** dan satu sisa. Integrasi deret tak hingga suku demi suku dengan radius dan konvergensi seragam dibahas terpisah.

### Evaluasi limit

Hitung

```math
L=\lim_{x\to0}\frac{e^x-1-x}{1-\cos x}.
```

Kedua ekspresi memiliki suku utama orde dua:

```math
e^x-1-x=\frac{x^2}{2}+O(x^3),
\qquad
1-\cos x=\frac{x^2}{2}+O(x^4).
```

Untuk $x\ne0$ cukup dekat nol, bagi pembilang dan penyebut dengan $x^2$. Penyebut menuju $1/2\ne0$, sehingga $L=1$. Tidak ada "mencoret nol" pada titik nol.

Contoh pembatalan lebih halus:

```math
\sin x-x\cos x
=\left(x-\frac{x^3}{6}\right)
-\left(x-\frac{x^3}{2}\right)+O(x^5)
=\frac{x^3}{3}+O(x^5).
```

Maka limit $(\sin x-x\cos x)/x^3$ ialah $1/3$. Jika kita hanya memakai polinom orde satu untuk sinus dan cosinus, hasil utama menghilang dan kita tidak cukup informasi.

### Integral fungsi yang diperluas kontinu

Definisikan $f(x)=(e^x-1)/x$ bagi $x\ne0$, $f(0)=1$. Taylor eksponensial orde $n+1$ dan pembagian dengan $x$ memberi

```math
f(x)=\sum_{k=0}^n\frac{x^k}{(k+1)!}+R_n(x),
\quad
|R_n(x)|\le\frac{M|x|^{n+1}}{(n+2)!},
```

jika $e^t\le M$ pada selang antara nol dan $x$.

Contoh pada $0\le x\le1/2$, pilih $n=3$ dan $M=2$ yang sah karena $e^{1/2}\lt 2$. Integral polinom memberi

```math
\int_0^{1/2} f(x)dx
\approx\frac12+\frac1{16}+\frac1{144}+\frac1{1536}.
```

Galat absolut paling banyak

```math
\frac2{5!}\int_0^{1/2}x^4dx=\frac1{9600}.
```

Ini prosedur pendekatan integral dengan jaminan, bukan kemahiran menemukan antiturunan elementer.

Demikian pula, untuk $s(x)=\sin x/x$ dengan nilai satu di nol, bagi Taylor sinus oleh $x$ pada $x\ne0$ dan periksa sisa. Kita dapat mengintegralkan polinom yang dihasilkan dengan kendali galat. Pembagian oleh nol tidak pernah dilakukan.

## CII11.08 — Memperkirakan akar dan turunan simetris

### Akar dari polinom pendekatan

Misalkan kita ingin menyelesaikan $F(x)=0$. Mengganti $F$ dengan polinom Taylor $P$ dapat memberikan calon akar, tetapi akar $P$ tidak otomatis akar $F$.

Jika ada akar sejati $\alpha$ pada interval yang memuat calon $r$, dan $|F'(x)|\ge m\gt 0$ di antara $\alpha$ dan $r$, Teorema Nilai Rata-Rata memberi

```math
|F(r)|=|F(r)-F(\alpha)|\ge m|r-\alpha|.
```

Maka $|r-\alpha|\le |F(r)|/m$. Jika $P(r)=0$ dan $|F(r)-P(r)|\le\eta$, dapat disimpulkan $|r-\alpha|\le\eta/m$.

Hipotesis keberadaan akar harus diperiksa (misalnya IVT) dan tanda turunan harus sesuai dengan interval. Tanpa batas bawah turunan, residu kecil belum menjamin galat akar kecil; ambil $F(x)=x^{10}$ dekat nol sebagai contoh.

### Contoh akar kosinus

Cari solusi $\cos x=x$ pada $[0,1]$. Fungsi $F(x)=\cos x-x$ kontinu, $F(0)=1\gt 0$, $F(1)\lt 0$. Turunan $F'=-\sin x-1\le-1$ pada selang ini, sehingga akar unik.

Gunakan Taylor cosinus orde dua $1-x^2/2$. Polinom pendekatan memecahkan $1-r^2/2=r$, jadi $r=\sqrt3-1$ dalam $(0,1)$.

Taylor orde tiga sama dengan orde dua (koefisien kubik nol), dan turunan keempat cosinus dibatasi satu. Maka $|F(r)|\le r^4/24$. Karena $|F'|\ge1$, diperoleh

```math
|\alpha-(\sqrt3-1)|\le\frac{(\sqrt3-1)^4}{24}.
```

Untuk bound numerik tanpa akar desimal rinci, gunakan $r\lt 3/4$. Galat $\lt (3/4)^4/24\lt 0.014$. Kita dapat melanjutkan dengan polinom orde empat atau isolasi akar menggunakan interval yang lebih kecil jika memerlukan ketelitian lebih.

### Turunan simetris orde dua

R4 hlm. 438 soal 23 memperkenalkan limit Schwarz orde dua:

```math
D_s^2 f(a)=
\lim_{h\to0}\frac{f(a+h)+f(a-h)-2f(a)}{h^2},
```

bila limit ada. Ini bukan definisi biasa dari $f''(a)$.

Andaikan $f''(a)$ ada dalam pengertian biasa (dan $f$ terdiferensialkan pada lingkungan $a$). Dari sisa Peano orde dua,

```math
f(a\pm h)=f(a)\pm f'(a)h+\frac{f''(a)}2h^2+o(h^2).
```

Jumlahkan, kurangi $2f(a)$, lalu bagi $h^2$. Suku linear saling hapus; sisa menuju nol. Maka $D_s^2f(a)=f''(a)$.

Kebalikannya tidak benar. Ambil $f(x)=x|x|$. Untuk $h\ne0$, $f(h)+f(-h)=0$, sehingga $D_s^2f(0)=0$. Fungsi $f'(x)=2|x|$ untuk semua real, tetapi turunan $f'$ di nol tidak ada karena kemiringan kiri dan kanan berbeda. Jadi $f''(0)$ tidak ada walaupun turunan kedua simetris ada.

Lebih jauh, keberadaan pendekatan kuadrat dengan sisa $o(x^2)$ di satu titik tidak memaksa turunan kedua biasa tersedia. Ambil $g(x)=x^4\sin(1/x^2)$ bagi $x\ne0$, $g(0)=0$. Maka $g(x)=o(x^2)$ dan $g'(0)=0$. Untuk $x\ne0$,

```math
g'(x)=4x^3\sin(1/x^2)-2x\cos(1/x^2).
```

Selisih bagi untuk $g''(0)$ adalah $g'(h)/h=4h^2\sin(1/h^2)-2\cos(1/h^2)$, tidak memiliki limit. Ini menjelaskan mengapa keunikan polinom kontak tidak berarti setiap fungsi yang memiliki kontak kuadrat pasti dua kali terdiferensialkan.

### Ekstrem dan identitas Schwarz

Jika $a$ adalah maksimum lokal $f$, maka $f(a+h)+f(a-h)-2f(a)\le0$ untuk $h$ kecil. Jika limit Schwarz ada, ia $\le0$. Untuk minimum lokal, limitnya $\ge0$.

Hasil ini dapat digunakan untuk membuktikan karakterisasi fungsi linear tanpa mengasumsikan $f''$ biasa. Andaikan $f$ kontinu pada $[a,b]$, dan $D_s^2 f(x)=0$ untuk setiap titik interior. Kurangi garis yang menghubungkan $(a,f(a))$ dan $(b,f(b))$, sebut hasil $g$, sehingga $g(a)=g(b)=0$ dan $D_s^2g=0$.

Jika ada $g(c)\gt 0$ di interior, pilih $\eta\gt 0$ cukup kecil agar $q(c)=g(c)-\eta(c-a)(b-c)\gt 0$. Karena $q$ kontinu dan kedua ujung nol, ia mencapai maksimum positif di interior. Namun $D_s^2q=2\eta\gt 0$ di sana, kontradiksi dengan tanda maksimum. Jika ada $g(c)\lt 0$, terapkan argumen kepada $-g$. Jadi $g=0$, sehingga $f$ adalah fungsi afin.

Jika fungsi mempunyai perluasan lokal kuadrat di setiap titik dengan koefisien $m(a)/2$ dan $m$ kontinu, maka $D_s^2f(a)=m(a)$. Bentuk fungsi

```math
H(x)=\int_{x_0}^x\left(\int_{x_0}^{t}m(s)\,ds\right)dt
```

memiliki $H''=m$ melalui FTC. Maka $f-H$ mempunyai turunan kedua Schwarz nol dan kontinu; oleh teorema tadi ia afin pada tiap selang tertutup interior. Akibatnya $f''$ biasa ada dan sama dengan $m$. Hipotesis kontinuitas $m$ sangat penting, sebagaimana contoh $g$ yang berosilasi di atas.

### Kendali turunan melalui nilai fungsi

Jika $f$ dua kali terdiferensialkan pada $(0,\infty)$, $|f|\le M_0$ dan $|f''|\le M_2$, Taylor orde satu dengan sisa memberi untuk $h\gt 0$

```math
f(x+h)=f(x)+hf'(x)+R,\qquad |R|\le\frac{M_2h^2}{2}.
```

Dengan demikian,

```math
|f'(x)|\le \frac{2M_0}{h}+\frac{M_2h}{2}.
```

Jika $M_0,M_2\gt 0$, pilih $h=2\sqrt{M_0/M_2}$, sehingga $|f'(x)|\le2\sqrt{M_0M_2}$. Bila salah satu batas nol, kasusnya dapat ditangani langsung atau mengambil limit pilihan $h$.

Jika $f(x)\to0$ dan $f''$ terbatas, perkecil $M_0$ pada ekor hingga batas turunan juga kecil; maka $f'(x)\to0$. Lebih umum, jika $f(x)$ mendekati bilangan berhingga dan $f''(x)$ memiliki limit berhingga, gunakan argumen ini pada $f-\lim f$. Kita memperoleh $f'\to0$. Bila limit $f''$ bukan nol, $f''$ pada ekor mempunyai tanda tetap dan besar minimal positif, sehingga teorema nilai rata-rata memaksa $f'$ bertumbuh atau turun tanpa batas, kontradiksi. Maka limit $f''$ juga nol. Ini memberi alasan bagi keluarga soal R4 hlm. 438 nomor 22.

## CII11.09 — Fungsi mulus dan representasi deret Taylor

### Sisa yang harus menuju nol

Suatu fungsi dapat memiliki turunan seluruh orde di pusat. Kita dapat **membentuk** deret Taylor formal

```math
\sum_{k=0}^\infty \frac{f^{(k)}(a)}{k!}(x-a)^k.
```

Tapi tiga pernyataan berikut berbeda:

1. Semua koefisien Taylor ada.
2. Deret dengan koefisien tersebut konvergen pada suatu $x$.
3. Nilai deret sama dengan $f(x)$.

Persamaan $f(x)=T_n(x)+R_n(x)$ menunjukkan bahwa agar deret Taylor mewakili fungsi pada $x$, kita harus memiliki $R_n(x)\to0$ ketika $n\to\infty$.

R6 hlm. 301 mengatakan secara umum bahwa deret Taylor memberikan nilai fungsi pada interval konvergensinya. Pernyataan itu perlu dibatasi. Konvergensi deret sendiri tidak menjamin representasi fungsi semula.

### Eksponensial, sinus dan kosinus

Untuk setiap $x$ real yang tetap, Lagrange untuk $e^x$ memakai batas $M=e^{\max(0,x)}$, tidak bergantung pada orde $n$, karena semua turunan eksponensial sama.

```math
|R_n(x)|\le e^{\max(0,x)}\frac{|x|^{n+1}}{(n+1)!}.
```

Barisan $|x|^{n+1}/(n+1)!$ menuju nol: rasio suku berturut adalah $|x|/(n+2)$, akhirnya kurang dari $1/2$. Jadi setelah indeks tertentu barisan turun setidaknya secara geometrik. Akibatnya

```math
e^x=\sum_{k=0}^\infty\frac{x^k}{k!}\qquad(x\in\mathbb R).
```

Untuk sinus dan kosinus, semua turunan dibatasi satu. Sisa $\le|x|^{n+1}/(n+1)!$ juga menuju nol. Maka

```math
\sin x=\sum_{k=0}^\infty(-1)^k\frac{x^{2k+1}}{(2k+1)!},
\qquad
\cos x=\sum_{k=0}^\infty(-1)^k\frac{x^{2k}}{(2k)!}.
```

Fakta bahwa deret ini mewakili fungsi tidak berasal dari koefisien turunan saja. Sisa yang menuju nol adalah pembuktian tambahan.

Jika ingin jaminan pada $|x|\le B$ sekaligus, ganti $|x|$ dengan $B$ dan batas eksponensial dengan $e^B$. Ini memberi batas yang menuju nol seragam pada selang terbatas tersebut. Teori lengkap konvergensi seragam dibahas setelahnya.

### Fungsi mulus tetapi datar

*Mulus* ($C^\infty$) berarti turunan setiap orde ada dan kontinu. Istilah *flat* (datar pada suatu titik) berarti semua turunan, termasuk nilai fungsi, nol pada titik itu. Ini tidak mengatakan fungsi nol di sekitarnya.

Pertimbangkan

```math
f(x)=
\begin{cases}
e^{-1/x^2},&x\ne0,\\
0,&x=0.
\end{cases}
```

Kita buktikan secara eksplisit bahwa $f^{(k)}(0)=0$ untuk semua $k$, dan bahwa seluruh turunan kontinu.

Pertama, untuk setiap bilangan bulat $m\ge0$, berlaku

```math
\lim_{x\to0}|x|^{-m}e^{-1/x^2}=0.
```

Bukti: ambil $t=1/x^2\to+\infty$. Ekspresi menjadi $t^{m/2}e^{-t}$. Pilih bilangan bulat $j\gt m/2$. Karena deret eksponensial untuk $t\gt 0$ memiliki suku nonnegatif dan $e^t\ge t^j/j!$, diperoleh $0\le t^{m/2}e^{-t}\le j!\,t^{m/2-j}\to0$.

Kedua, untuk $x\ne0$, induksi menunjukkan

```math
f^{(k)}(x)=P_k(1/x)e^{-1/x^2},
```

dengan $P_k$ polinom. Awal $P_0=1$. Jika $z=1/x$, maka $dz/dx=-z^2$, turunan eksponen $-1/x^2$ ialah $2z^3$, sehingga

```math
P_{k+1}(z)=-z^2P_k'(z)+2z^3P_k(z).
```

Seluruh turunan di luar nol berbentuk polinom pada $1/x$ kali eksponensial yang mengecil.

Ketiga, lakukan induksi di nol. Fungsi dasar kontinu di nol karena hasil limit pertama. Andaikan turunan orde $k$ telah ada pada nol dan bernilai nol. Selisih bagi di nol adalah

```math
\frac{f^{(k)}(h)-f^{(k)}(0)}h
=\frac{P_k(1/h)e^{-1/h^2}}h.
```

Setiap suku pada pembilang dibagi $h$ masih berbentuk konstanta kali pangkat $1/h$ dan eksponensial. Dari limit pertama, semuanya menuju nol. Jadi turunan berikutnya ada di nol dan bernilai nol. Kontinuitas turunan berikutnya di nol juga mengikuti bentuk $P_{k+1}$ dan limit pertama.

Maka $f\in C^\infty(\mathbb R)$ dan seluruh koefisien Taylor di nol sama dengan nol. Deret Taylor konvergen di setiap real (semua sukunya nol), tetapi nilainya berbeda dari $f(x)\gt 0$ untuk setiap $x\ne0$.

### Analitik bukan sekadar mulus

Kata *analitik* berkaitan dengan analisis, menguraikan. Dalam konteks ini suatu fungsi disebut analitik real di suatu titik apabila pada lingkungan titik tersebut ia direpresentasikan oleh deret pangkat konvergen. Setiap fungsi analitik mulus (pembuktian turunan suku demi suku dilanjutkan nanti), tetapi fungsi mulus tidak harus analitik.

Contoh datar di atas menunjukkan bahwa seluruh data turunan di satu titik dapat sama antara nol identik dan fungsi yang positif pada setiap titik tetangga.

Tidak ada kontradiksi dengan teorema Taylor: untuk setiap derajat berhingga, sisa fungsi datar adalah fungsi itu sendiri, dan $f(x)=o(x^n)$ ketika $x\to0$. Akan tetapi, bila $x$ tetap dan bukan nol, sisa selalu sama dengan $f(x)\gt 0$ ketika $n$ bertambah. Dua proses limit berbeda.

**Pelajaran utama:** pendekatan lokal orde berhingga mengendalikan $x\to a$ dengan derajat tetap; representasi deret pangkat mengendalikan $n\to\infty$ pada suatu $x$ tetap. Jangan menukar kedua klaim tanpa bukti.

## Latihan bertahap

Gunakan polinom berhingga dengan sisa yang dinyatakan. Untuk perhitungan limit, simpan suku sampai orde pertama yang tidak lenyap. Untuk target galat, pilih orde yang terbukti cukup; tidak perlu mencari orde minimum kecuali diminta.

### A. Identitas geometri, arctan, log (1–13)

1. Buktikan identitas $1/(1-z)=1+z+\cdots+z^N+z^{N+1}/(1-z)$ secara aljabar.
2. Ganti $z$ dengan $-t^2$ dan integralkan dari nol ke $x$. Turunkan rumus sisa arctan.
3. Perkirakan $\arctan(1/2)$ dengan tiga suku dan beri batas galat.
4. Berapa batas galat untuk $\arctan(-1/2)$ jika memakai polinom yang sama dengan soal 3?
5. Untuk $x=1/4$, pilih $N$ sehingga batas galat arctan $\lt 10^{-4}$.
6. Berapa batas galat untuk $\pi$ jika deret Leibniz dipotong pada $N=99$ (100 suku)?
7. Beri satu $N$ yang menjamin galat Leibniz bagi $\pi$ kurang dari $10^{-5}$.
8. Buktikan $\arctan(1/2)+\arctan(1/3)=\pi/4$ dengan tangen dan cabang yang benar.
9. Pada identitas log, berikan polinom tiga suku pertama untuk $\ln(1+x)$ beserta batas sisa bila $x\ge0$.
10. Untuk $\ln(5/4)$, pakai tiga suku dan tulis selang satu sisi yang pasti memuat nilai sebenarnya.
11. Untuk $\ln(1/2)$, ambil $x=-1/2$ dan empat suku; beri batas galat dengan rumus khusus argumen negatif.
12. Di manakah representasi deret $\ln(1+x)$ berlaku? Jelaskan kedua ujung.
13. Apakah polinom Taylor arctan pusat nol memberikan deret representasi untuk $x=2$? Buktikan.

### B. Aljabar dan limit Taylor (14–29)

14. Tulis $x^3+x^2-2$ sebagai polinom dalam $h=x-1$.
15. Tulis $2x^2-3x+4$ sebagai polinom dalam $h=x+2$.
16. Gunakan Taylor orde dua $\sqrt{9+h}$ untuk memperkirakan $\sqrt{9.3}$ dan berikan batas galat sisa.
17. Temukan polinom Taylor $e^x+\sin x$ orde tiga di nol.
18. Temukan polinom Taylor $e^x\sin x$ orde tiga.
19. Temukan polinom Taylor $e^x\cos(2x)$ orde tiga.
20. Temukan polinom Taylor $\cos(x^2)$ orde delapan, beserta orde sisa.
21. Temukan polinom Taylor $\ln(1+x^2)$ orde enam.
22. Temukan koefisien suku $x^9$ pada $\sin(x^3)$ serta turunan orde sembilannya di nol.
23. Temukan polinom Taylor $1/(1+x+x^2)$ orde tiga dekat nol dari identitas geometri.
24. Temukan polinom Taylor $1/\cos x$ orde empat, cek dengan perkalian hingga orde empat.
25. Temukan polinom Taylor $\sin x/(1+x)$ orde tiga.
26. Jika koefisien Taylor fungsi $f$ pada $a$ adalah $a_0,a_1,a_2,a_3$, tulis koefisien $f'$ sampai orde dua dan integral $\int_a^x f$ sampai orde empat.
27. Hitung $\lim_{x\to0}(e^x-1-x-x^2/2)/(x-\sin x)$.
28. Hitung $\lim_{x\to0}(1-\cos(x^2))/(x^2\sin^2x)$.
29. Hitung $\lim_{x\to0}[(\sin x)(\tan x)-x^2]/x^4$.

### C. Aproksimasi integral, akar, dan simetri (30–42)

30. Temukan polinom sampai orde empat untuk $s(x)=\sin x/x$ yang diperluas dengan nilai satu di nol dan beri batas sisa dari Taylor orde lima sinus.
31. Gunakan polinom $1-x^2/6$ untuk mengaproksimasi $\int_0^{1/2}\sin x/x\,dx$. Beri batas galat dari sisa Taylor orde empat sinus.
32. Gunakan tiga suku pertama $(e^x-1)/x$ untuk mengaproksimasi integral dari 0 sampai $1/4$. Dengan $M=2$ bagi eksponensial di sana, beri batas galat.
33. Jika $F(\alpha)=0$, $|F'|\ge2$ antara $\alpha$ dan $r$, dan $|F(r)|\le0.004$, apa batas $|\alpha-r|$?
34. Cari akar pendekatan $\sin x=1/2$ pada $[0,1]$ dengan $P_1(x)=x$; buktikan akar sejati unik dan beri batas galat dari residu. 
35. Pada persamaan $\cos x=x$ di $[0,1]$, verifikasi bahwa $r=\sqrt3-1\lt 3/4$ dan batas galat $r^4/24\lt 0.014$.
36. Diberi $f$ dua kali terdiferensialkan dan $f''(a)$ ada, buktikan formula turunan kedua simetris dengan Peano.
37. Hitung turunan biasa dan turunan Schwarz orde dua dari $f(x)=x|x|$ di nol. Bedakan.
38. Jika $f$ memiliki maksimum lokal di titik $a$ dan turunan Schwarz orde dua ada, buktikan tandanya.
39. Jika $f$ kontinu pada selang tertutup, kedua nilai ujung sama, dan turunan Schwarz kedua nol pada interior, buktikan $f$ konstan melalui perturbasi kuadrat.
40. Buktikan bahwa jika $f$ kontinu dengan turunan Schwarz kedua nol di seluruh interior, maka $f$ afin.
41. Andaikan $|f|\le9$ dan $|f''|\le4$ pada $(0,\infty)$ dengan $f$ dua kali terdiferensialkan. Gunakan Taylor orde satu untuk mendapatkan batas $|f'|$.
42. Buktikan bahwa $g(x)=x^4\sin(1/x^2)$, $g(0)=0$, mempunyai pendekatan kuadrat nol pada nol, tetapi turunan kedua biasa tidak ada.

### D. Sisa dan representasi (43–50)

43. Untuk $e^x$ dengan $x\in[-1,1]$, berikan batas seragam sisa Taylor orde $n$ dan buktikan menuju nol.
44. Untuk $\cos 2$, gunakan polinom orde enam dan beri batas galat dari Lagrange orde tujuh.
45. Mengapa untuk aproksimasi $\sin x$ pada suatu $x$ tetap, rasio $|x|/(n+2)$ cukup untuk membuktikan sisa Lagrange menuju nol?
46. Buktikan $\lim_{x\to0}x^{-6} e^{-1/x^2}=0$ menggunakan dominasi eksponensial.
47. Untuk fungsi datar $f(x)=e^{-1/x^2}$, $f(0)=0$, tentukan $P_1(z)$ dan $P_2(z)$ dengan rekursi dalam bab.
48. Buktikan langsung $f'(0)=0$ dan $f''(0)=0$ pada fungsi datar.
49. Buktikan melalui rekursi bahwa $f^{(k)}(0)=0$ bagi semua $k$ dan bahwa turunan kontinu di nol.
50. Jelaskan mengapa deret Taylor fungsi datar konvergen pada seluruh real tetapi tidak mewakili fungsi semula di $x=1$. Apakah teorema Taylor berhingga dibantah?

## Solusi latihan

1. Kalikan dengan $1-z$. Suku interior meniadakan, sehingga $(1-z)\sum_{k=0}^Nz^k=1-z^{N+1}$. Tambahkan $z^{N+1}$ dan bagi $1-z$.
2. Diperoleh $1/(1+t^2)=\sum_{k=0}^N(-1)^kt^{2k}+(-1)^{N+1}t^{2N+2}/(1+t^2)$. Integrasi berhingga menghasilkan polinom arctan dengan sisa integral eksplisit.
3. Tiga suku ($N=2$) adalah $1/2-1/24+1/160=223/480$. Batas $\frac{(1/2)^7}{7}=1/896$. Sisa negatif bagi $x\gt 0$, jadi nilai sejati tidak melebihi polinom.
4. Batas sama $1/896$. Karena arctan ganjil, nilai pendekatan berlawanan tanda, sisa juga berlawanan tanda.
5. Untuk $N=1$, batas $4^{-5}/5=1/5120\gt 10^{-4}$. $N=2$ memberi $4^{-7}/7=1/114688\lt 10^{-4}$, jadi cukup.
6. $4/(2\cdot99+3)=4/201\approx0.0199$.
7. Syarat $2N+3\gt 400000$, sehingga $N=199999$ cukup.
8. Tangen jumlah ialah $(1/2+1/3)/(1-1/6)=1$. Kedua sudut positif dan jumlahnya kurang dari $1/2+1/3\lt \pi/2$, sehingga jumlah $\pi/4$ pada cabang principal.
9. $P=x-x^2/2+x^3/3$ untuk $N=2$. Sisa dibatasi $x^4/4$ bila $x\ge0$; tanda sisa negatif.
10. $P=1/4-1/32+1/192=43/192$. Sisa negatif dan besarnya paling banyak $(1/4)^4/4=1/1024$. Selang $[43/192-1/1024,43/192]$.
11. Empat suku $-1/2-1/8-1/24-1/64$; seluruhnya negatif. $N=3$, batas $|x|^5/[5(1+x)]=(1/32)/(5/2)=1/80$.
12. Untuk $-1\lt x\lt 1$, sisa menuju nol; di $x=1$ batas $1/(N+2)\to0$ juga. Di $x=-1$ log tidak didefinisikan dan deret menjadi negatif harmonik divergen; di $|x|\gt 1$ suku tidak menuju nol. Jadi interval $(-1,1]$.
13. Tidak. Besar suku ke-$k$ adalah $2^{2k+1}/(2k+1)$, tidak menuju nol (rasio berturut menuju empat). Deret divergen di $x=2$.
14. $x=1+h$, kembangkan $(1+h)^3+(1+h)^2-2=5h+4h^2+h^3$.
15. $x=h-2$, maka $2(h-2)^2-3(h-2)+4=18-11h+2h^2$.
16. Taylor $\sqrt{9+h}=3+h/6-h^2/216+R$. Dengan $h=0.3$, polinom $3.05-0.09/216=3.04958333\ldots$. Turunan ketiga $\le3/(8\cdot9^{5/2})=1/648$. Galat $\le(0.3)^3/(3888)\lt 0.000007$.
17. $e^x+\sin x=1+2x+x^2/2+0x^3+O(x^4)$.
18. Perkalian $(1+x+x^2/2+x^3/6)(x-x^3/6)$ hingga orde tiga memberi $x+x^2+x^3/3+O(x^4)$.
19. $\cos2x=1-2x^2+O(x^4)$. Perkalian memberi $1+x-3x^2/2-11x^3/6+O(x^4)$.
20. $\cos(x^2)=1-x^4/2+x^8/24+O(x^{12})$. Gunakan Taylor cosinus orde lima (koefisien ganjil nol dan sisa orde enam dalam argumen).
21. $x^2-x^4/2+x^6/3+O(x^8)$.
22. Koefisien $-1/6$ dari substitusi argumen $x^3$ pada sinus; turunan orde sembilan di nol $-9!/6$.
23. $w=-x-x^2$, $1/(1-w)=1+w+w^2+w^3+O(x^4)$. Potong: $1-x+0x^2+x^3+O(x^4)$.
24. Kebalikan $1+x^2/2+5x^4/24+O(x^6)$. Produk dengan $1-x^2/2+x^4/24$ memberi koefisien orde dua nol dan orde empat $5/24-1/4+1/24=0$.
25. $(x-x^3/6)(1-x+x^2)+O(x^4)=x-x^2+5x^3/6+O(x^4)$.
26. Untuk turunan $a_1+2a_2h+3a_3h^2$. Untuk integral $a_0h+a_1h^2/2+a_2h^3/3+a_3h^4/4$ dengan $h=x-a$, asalkan turunan yang diperlukan ada.
27. Pembilang $x^3/6+O(x^4)$; penyebut $x^3/6+O(x^5)$. Bagi $x^3$, limit satu.
28. Pembilang $x^4/2+O(x^8)$; penyebut $x^2(x+O(x^3))^2=x^4+O(x^6)$. Limit $1/2$.
29. $\sin x=x-x^3/6+O(x^5)$ dan $\tan x=x+x^3/3+O(x^5)$. Produk $x^2+x^4/6+O(x^6)$. Setelah kurangi $x^2$ dan bagi $x^4$, limit $1/6$.
30. Sinus Taylor orde lima $x-x^3/6+x^5/120+R_5$ dengan $|R_5|\le|x|^6/6!$. Bagi $x\ne0$: $1-x^2/6+x^4/120$ dengan sisa $\le|x|^5/720$; identitas di nol dari kontinuitas.
31. Integral polinom $1/2-(1/2)^3/18=71/144$. Gunakan Taylor sinus orde empat (suku pangkat empat nol) dengan sisa $\le|x|^5/120$. Setelah membagi $x$, galat integral $\le\int_0^{1/2}x^4/120\,dx=1/19200$.
32. Taylor quotient tiga suku $1+x/2+x^2/6$. Integral $1/4+1/64+1/1152$. Sisa quotient orde dua $\le2x^3/4!$, galat integral $\le\frac2{24}\frac{(1/4)^4}{4}=1/12288$.
33. Teorema nilai rata-rata memberi $|\alpha-r|\le0.004/2=0.002$.
34. $\sin0\lt 1/2$ dan $\sin1\ge1-1/6=5/6\gt 1/2$ dari Taylor/batas sederhana. Pada $[0,1]$, $\cos x\ge1-x^2/2\ge1/2$, sehingga akar unik. Calon $r=1/2$; Taylor orde dua sinus memberi $|\sin r-r|\le r^3/6=1/48$. Maka galat akar $\le1/24$.
35. $\sqrt3\lt 7/4$ karena $3\lt 49/16$; $r\lt 3/4$. Maka $r^4/24\lt (81/256)/24=81/6144\lt 0.014$. 
36. Tulis kedua ekspansi $f(a\pm h)=f(a)\pm f'(a)h+f''(a)h^2/2+o(h^2)$. Jumlahkan, kurangi $2f(a)$, bagi kuadrat; hasil limit $f''(a)$.
37. $f'(x)=2|x|$ termasuk di nol. Turunan $f'$ di nol memerlukan limit $2|h|/h$, yang berbeda kiri dan kanan. Jadi $f''(0)$ tidak ada. Namun $f(h)+f(-h)=0$, sehingga turunan Schwarz kedua nol.
38. Pada maksimum lokal, kedua selisih $f(a+h)-f(a)$ dan $f(a-h)-f(a)$ nonpositif. Penyebut $h^2\gt 0$, maka semua rasio nonpositif dekat nol. Limit pun nonpositif.
39. Kurangi nilai ujung bersama agar $f(a)=f(b)=0$. Jika $f(c)\gt 0$, pilih $\eta\gt 0$ kecil agar $q(c)=f(c)-\eta(c-a)(b-c)\gt 0$. $q$ mencapai maksimum interior, namun turunan Schwarz keduanya $2\eta\gt 0$, kontradiksi. Jika $f(c)\lt 0$, terapkan pada $-f$. Jadi konstan.
40. Kurangi fungsi garis afin yang melalui kedua nilai ujung. Turunan Schwarz garis nol. Fungsi sisa memenuhi kondisi soal 39 dengan ujung sama nol, sehingga identik nol.
41. Batas $2M_0/h+M_2h/2=18/h+2h$. Pilih $h=2\sqrt{9/4}=3$. Batas $6+6=12$, yakni $2\sqrt{9\cdot4}$.
42. $|g(x)|/x^2\le x^2\to0$, dan $g'(0)=0$ dari definisi. Untuk $h\ne0$, $g'(h)/h=4h^2\sin(1/h^2)-2\cos(1/h^2)$; suku pertama menuju nol, suku kedua memiliki dua limit subbarisan berbeda. Jadi $g''(0)$ tidak ada.
43. Semua turunan eksponensial $\le e$ pada $[-1,1]$. Sisa $\le e/(n+1)!\to0$ (misalnya setiap tambahan faktor mulai dua minimal dua).
44. Polinom $1-2^2/2!+2^4/4!-2^6/6!$. Karena koefisien orde tujuh nol, polinom orde tujuh sama dengan orde enam. Lagrange dengan turunan orde delapan memberi galat $\le 2^8/8!=2/315$.
45. Dengan batas turunan satu, sisa $\le |x|^{n+1}/(n+1)!$. Rasio suku batas berturut $|x|/(n+2)$ akhirnya kurang dari $1/2$, sehingga suku batas menuju nol secara geometrik pada ekor.
46. Ambil $t=x^{-2}\to+\infty$. Ekspresi menjadi $t^3 e^{-t}\le4!/t$ karena $e^t\ge t^4/4!$. Jadi menuju nol.
47. $P_0=1$, $P_1=2z^3$. $P_2=-z^2(6z^2)+2z^3(2z^3)=4z^6-6z^4$.
48. $f'(0)=\lim e^{-1/h^2}/h=0$. Bagi $h\ne0$, $f'(h)=2h^{-3}e^{-1/h^2}$, sehingga $[f'(h)-f'(0)]/h=2h^{-4}e^{-1/h^2}\to0$. Maka $f''(0)=0$.
49. Jika $f^{(k)}(0)=0$ dan bentuk luar nol $P_k(1/x)e^{-1/x^2}$ benar, turunkan di luar nol untuk mendapatkan $P_{k+1}=-z^2P_k'+2z^3P_k$. Selisih bagi di nol adalah $h^{-1}P_k(1/h)e^{-1/h^2}\to0$ dari dominasi atas setiap pangkat. Ini memberi turunan berikutnya nol. Bentuk $P_{k+1}$ juga menuju nol saat $x\to0$, jadi turunan kontinu. Induksi selesai.
50. Semua koefisien nol, deret konvergen ke nol pada seluruh real, tetapi $f(1)=e^{-1}\gt 0$. Teorema Taylor berhingga tidak dibantah: sisanya $f(x)$ dan memang $o(x^n)$ dekat nol untuk setiap derajat tetap. Yang gagal adalah limit sisa ketika derajat menuju tak hingga pada $x=1$ tetap.

## Evaluasi mandiri

1. Turunkan polinom log sampai suku $x^{N+1}$ dari identitas geometrik berhingga dan buktikan batas sisa untuk $-1\lt x\lt 0$.
2. Gunakan formula Machin untuk memperkirakan $\pi$ dengan empat suku arctan $1/5$ dan satu suku arctan $1/239$. Beri batas galat dan pembenaran penguncian lima desimal.
3. Buktikan aturan pemotongan produk dua polinom Taylor dengan sisa $O(h^{n+1})$. Gunakan untuk menentukan Taylor $e^{2x}\sin x$ hingga orde empat.
4. Gunakan komposisi untuk $\cos(\sin x)$ hingga orde empat dan buktikan orde sisa.
5. Tentukan Taylor $1/(1-2x+x^2)$ hingga orde tiga dengan identitas geometri, lalu cek hasilnya dengan perkalian.
6. Hitung $\lim_{x\to0}[1/\cos x-1-x^2/2]/x^4$ dengan sisa Taylor, bukan aturan limit tak sah.
7. Perkirakan solusi positif persamaan $x^2+\cos x-2=0$ pada $[1,2]$ dengan polinom cosinus orde dua. Buktikan keberadaan dan keunikan pada selang itu (jika calon masuk selang), dan beri batas galat dari sisa. 
8. Buktikan bahwa fungsi kontinu dengan turunan kedua Schwarz nol di seluruh interior harus afin. Berikan contoh yang menunjukkan keberadaan turunan Schwarz pada satu titik tidak menjamin turunan kedua biasa.
9. Untuk fungsi datar $f(x)=e^{-1/x^2}$ dan $f(0)=0$, buktikan semua turunan bernilai nol di nol dan jelaskan mengapa deret konvergen sendiri tidak membuktikan representasi.
10. Buktikan deret Taylor $e^x,\sin x,\cos x$ mewakili fungsi pada seluruh real melalui batas sisa, serta berikan batas seragam pada setiap selang $[-B,B]$.

## Solusi evaluasi

1. Dari $1/(1+t)=\sum_{k=0}^N(-1)^kt^k+(-1)^{N+1}t^{N+1}/(1+t)$, integralkan dari nol ke $x$. Pada $x$ negatif dan $-1\lt x\lt 0$, $t\in[x,0]$ sehingga $1+t\ge1+x$. Nilai absolut sisa $\le(1+x)^{-1}\int_x^0|t|^{N+1}dt=|x|^{N+2}/[(1+x)(N+2)]$.
2. Gunakan $P=16[1/5-1/(3\cdot5^3)+1/(5\cdot5^5)-1/(7\cdot5^7)]-4/239$. Batas $\eta=16/(9\cdot5^9)+4/(3\cdot239^3)\lt 0.00000101$. Pembagian pecahan memberi $3.14159167\lt P\lt 3.14159168$. Seluruh $[P-\eta,P+\eta]$ berada dalam interval pembulatan lima desimal di sekitar $3.14159$. Maka hasil tersebut terjamin.
3. Dengan $f=P+O(h^{n+1})$, $g=Q+O(h^{n+1})$, perkalian menghasilkan $PQ+O(h^{n+1})$ karena $P,Q$ terbatas dekat nol. Suku pangkat lebih tinggi dari $n$ dalam $PQ$ dapat dipindahkan ke sisa. Untuk contoh, $e^{2x}=1+2x+2x^2+4x^3/3+2x^4/3+O(x^5)$, $\sin x=x-x^3/6+O(x^5)$. Hasil $x+2x^2+11x^3/6+x^4+O(x^5)$.
4. $\sin x=x-x^3/6+O(x^5)$. Kuadrat $x^2-x^4/3+O(x^6)$; pangkat empat $x^4+O(x^6)$. Maka $\cos(\sin x)=1-x^2/2+(1/6+1/24)x^4+O(x^6)=1-x^2/2+5x^4/24+O(x^6)$. Sisa cosinus dalam argumen adalah $O((\sin x)^6)=O(x^6)$.
5. Tulis $w=2x-x^2$. Identitas geometri memberi $1+w+w^2+w^3+O(x^4)$, yaitu $1+2x+3x^2+4x^3+O(x^4)$. Kalikan dengan $(1-2x+x^2)$; hasil $1+O(x^4)$ dan semua koefisien nonkonstan hingga orde tiga nol.
6. Dari kebalikan cosinus, $1/\cos x=1+x^2/2+5x^4/24+O(x^6)$. Setelah mengurangi dua suku pertama lalu membagi $x^4$, sisa $O(x^2)$ menuju nol. Limit $5/24$.
7. $F(x)=x^2+\cos x-2$. $F(1)=\cos1-1\lt 0$; $F(2)\ge4-1-2=1\gt 0$. $F'(x)=2x-\sin x\ge1$ pada $[1,2]$; ada tepat satu akar. Polinom $x^2+1-x^2/2-2=x^2/2-1$, calon $r=\sqrt2\in[1,2]$. Taylor cosinus orde tiga memberi $|F(r)|\le r^4/24=1/6$, sehingga $|\alpha-\sqrt2|\le1/6$. Batas ini cukup, meskipun belum optimal.
8. Kurangi interpolasi garis ujung sehingga fungsi baru $g$ mempunyai ujung nol. Jika $g(c)\gt 0$, gunakan $q(x)=g(x)-\eta(x-a)(b-x)$ dengan $\eta\gt 0$ kecil; $q$ mencapai maksimum interior positif tetapi turunan Schwarz keduanya $2\eta\gt 0$, kontradiksi. Terapkan pada $-g$ untuk tanda sebaliknya. Maka $g=0$ dan fungsi asal afin. Contoh $x|x|$ memiliki turunan Schwarz kedua nol di nol, namun $f'(x)=2|x|$ tidak dapat diturunkan di nol.
9. Untuk $x\ne0$, turunan orde $k$ berbentuk $P_k(1/x)e^{-1/x^2}$ dari rekursi polinom. Untuk setiap pangkat $m$, $|x|^{-m}e^{-1/x^2}\to0$ dengan substitusi $t=1/x^2$ dan dominasi eksponensial. Mulai dari kontinuitas $f(0)=0$, induksi selisih bagi turunan ke-$k$ di nol menuju nol karena hanya menambah faktor $1/x$. Kontinuitas seluruh turunan juga mengikuti bentuk itu. Deret Taylor semua koefisien nol, konvergen di mana saja, tetapi nilai fungsi bukan nol di luar pusat.
10. Pada $[-B,B]$ dengan $B\ge0$, semua turunan eksponensial dibatasi $e^B$, semua turunan sinus/cosinus dibatasi satu. Lagrange memberi sisa eksponensial $\le e^B B^{n+1}/(n+1)!$, dan sisa sinus/cosinus $\le B^{n+1}/(n+1)!$. Rasio batas berturutan akhirnya paling banyak $1/2$ sehingga menuju nol. Ambil limit polinom Taylor; karena setiap real $x$ termasuk dalam suatu $[-B,B]$, representasi berlaku di seluruh real. Ketaksamaan yang tidak bergantung pada $x$ juga memberi konvergensi seragam di setiap selang terbatas.

## Ringkasan dan audit belajar

Identitas geometrik berhingga menghasilkan polinom arctan dan log beserta sisa eksak tanpa menukar integral dengan jumlah tak hingga. Untuk perhitungan manual, memilih argumen atau pusat kecil dapat mempercepat konvergensi; galat harus dipakai untuk mengunci digit yang benar.

Operasi polinom Taylor dilakukan dengan pusat yang tepat, pemotongan orde, dan kontrol sisa. Produk, komposisi, kebalikan, integral, serta evaluasi limit sah jika syarat yang diperlukan diperiksa. Pendekatan akar perlu keberadaan akar dan batas bawah turunan, bukan hanya residu kecil.

Formula turunan kedua Schwarz mengikuti Taylor orde dua jika turunan kedua biasa ada, tetapi kebalikannya gagal. Fungsi datar menunjukkan seluruh koefisien Taylor dapat nol walaupun fungsi bukan nol di tetangganya. Deret Taylor yang konvergen hanya mewakili fungsi jika sisa berhingga menuju nol pada derajat yang meningkat.

**Batas cakupan sumber:** R4 Bab 20 hlm. 436–441 juga mengembangkan bentuk sisa Cauchy, binomial umum dan pembuktian keberadaan/keunikan solusi ODE linear. Bentuk sisa dasar diberikan pada bagian Taylor A; binomial dan ODE diteruskan pada bab khusus. R4 Bab 24 hlm. 499–525 membahas konvergensi seragam, integrasi/diferensiasi deret pangkat, Cauchy product, teorema Abel dan analitik; bagian ini hanya memakai operasi polinom hingga dan konvergensi sisa Taylor untuk fungsi dasar. Hal-hal yang memerlukan teori deret pangkat umum tidak diklaim selesai.
