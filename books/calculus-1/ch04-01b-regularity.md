# Bab 4.1 B — Keterdiferensialan, turunan berulang, dan gerak

## 4.1 B.1 Turunan bukan sekadar ada rumus

Pada bagian A kita telah menetapkan turunan di titik $a$ sebagai limit berhingga kuosien perubahan. Sekarang kita bertanya kapan limit itu gagal dan apa yang dapat dipelajari dari fungsi turunannya.

Sebuah fungsi **terdiferensialkan** (*differentiable*) di $a$ bila kuosien

```math
Q_a(h)=\frac{f(a+h)-f(a)}h,\qquad h\ne0
```

mempunyai limit real berhingga saat $h\to0$. Kata *differentiate* berasal dari keluarga Latin *differentia*, perbedaan. Pengertian formal tetap ditentukan oleh limit tersebut, bukan oleh asal kata.

Kita mengasumsikan lingkungan di sekitar $a$ berada dalam domain kecuali ketika secara eksplisit membahas turunan relatif domain atau turunan satu sisi. Jika hanya satu sisi mempunyai titik-titik domain yang dapat mendekat, jangan mengklaim turunan dua sisi dari sisi yang kosong.

## 4.1 B.2 Turunan satu sisi, penyambungan, dan domain

Turunan kanan didefinisikan dari $h\to0^+$; turunan kiri dari $h\to0^-$. Keduanya selalu memakai nilai yang sama, $f(a)$, pada titik yang sedang diperiksa.

```math
D_+f(a)=\lim_{h\to0^+}Q_a(h),\qquad
D_-f(a)=\lim_{h\to0^-}Q_a(h).
```

Jika kedua limit berhingga itu ada dan sama, turunan dua sisi ada. Ini merupakan penerapan langsung teorema limit satu sisi. Untuk setiap $\varepsilon\gt 0$, ambil radius minimum dari radius yang memenuhi masing-masing sisi; semua $h$ cukup kecil dan tak nol masuk salah satu sisi.

Di ujung domain $[a,b]$, kita dapat menggunakan turunan kanan di $a$ dan turunan kiri di $b$. Dalam buku ini, konvensi **turunan biasa** berarti dua sisi pada titik interior; jika turunan ujung yang relatif domain dipakai, kita sebutkan.

Contoh: $f(x)=x^2$ pada $[0,2]$. Turunan kanan di 0 adalah $\lim_{h\to0^+}h=0$. Turunan kiri di 2 adalah $\lim_{h\to0^-}(4+h)=4$. Turunan dalam interval terbuka $(0,2)$ adalah $2x$.

### Menyambung dua model

Misalkan

```math
F(x)=
\begin{cases}
2x+1,&x\le1,\\
x^2+c,&x\gt 1.
\end{cases}
```

Di $x=1$, nilai kiri (dan nilai fungsi) ialah 3. Agar bagian kanan mendekati nilai yang sama, kita memerlukan $1+c=3$, sehingga $c=2$.

Setelah memilih $c=2$, kuosien perubahan dari kiri bernilai 2, sedangkan dari kanan bernilai $2+h$. Kedua limit sama dengan 2. Jadi fungsi tidak hanya kontinu, tetapi juga terdiferensialkan di titik sambung.

Jika $c\ne2$, kontinuitas gagal sehingga turunan gagal. Bahkan bila kedua bagian mempunyai kemiringan sama jika diperpanjang sendiri, perbedaan nilai pada titik sambung akan menimbulkan suku konstanta dibagi $h$.

Secara umum, bila $u(a)=v(a)$, lalu turunan kiri $u$ dan turunan kanan $v$ di $a$ ada dan sama, fungsi yang dirakit dari $u$ di kiri serta $v$ di kanan terdiferensialkan di $a$. Sebaliknya, bila kemiringan sisi tidak sama, turunan dirakit gagal walaupun nilai sambung sama.

## 4.1 B.3 Kontinuitas memang perlu, tetapi tidak cukup

Jika $f'(a)$ ada, $Q_a(h)$ menuju bilangan berhingga. Maka untuk $h\ne0$,

```math
f(a+h)-f(a)=hQ_a(h).
```

Aturan limit yang telah dibuktikan memberi hasil nol ketika $h\to0$. Ini membuktikan $f(a+h)\to f(a)$, yaitu kontinuitas.

Implikasi terbalik tidak berlaku. Berikut empat cara fungsi kontinu dapat gagal terdiferensialkan.

**Sudut.** Fungsi $f(x)=|x-3|$ kontinu di 3. Kuosien di 3 adalah $|h|/h$, yaitu 1 dari kanan dan $-1$ dari kiri. Garis grafik bertemu dengan dua kemiringan berhingga berbeda. Titik seperti ini disebut sudut (*corner*).

**Cusp.** Kata *cusp* berasal dari Latin *cuspis*, ujung runcing. Fungsi $f(x)=|x|^{2/3}$ kontinu di nol. Kuosien $|h|^{2/3}/h$ membesar positif dari kanan dan negatif dari kiri. Kedua sisi grafis memiliki arah singgung vertikal, tetapi cabangnya membentuk ujung runcing dan tidak ada turunan real berhingga.

**Garis singgung vertikal tanpa cusp.** Untuk $g(x)=\sqrt[3]{x}$, kuosien di nol adalah $1/|h|^{2/3}$, yang menuju $+\infty$ dari kedua sisi. Grafik melewati titik asal dengan kecenderungan vertikal, tetapi tidak memiliki turunan real berhingga di sana. Kita boleh membahas garis vertikal secara geometris, bukan menyatakan bahwa turunan biasa adalah suatu bilangan bernama tak hingga.

**Osilasi.** Definisikan $H(x)=x\sin(2/x)$ untuk $x\ne0$, dan $H(0)=0$. Magnitudonya paling besar $|x|$, sehingga kontinu di nol. Akan tetapi kuosien di nol adalah $\sin(2/h)$, yang tidak memiliki limit. Misalnya, pada masukan $h_n=2/(\pi/2+2\pi n)$ nilainya 1; pada $k_n=2/(3\pi/2+2\pi n)$ nilainya $-1$. Kedua masukan menuju nol dari kanan. Jadi bahkan turunan kanan gagal.

Tidak semua garis yang tampak halus pada layar sungguh terdiferensialkan. Ketelitian visual terbatas; pembuktiannya menggunakan limit.

### Osilasi yang berhasil diredam

Ubah fungsi menjadi

```math
G(x)=
\begin{cases}
x^2\sin(2/x),&x\ne0,\\
0,&x=0.
\end{cases}
```

Kuosien di nol sekarang $h\sin(2/h)$, dengan magnitudo paling besar $|h|$. Teorema apit memberi $G'(0)=0$.

Ini hanya membuktikan turunan di nol. Belum memberi formula $G'(x)$ untuk $x\ne0$, atau membuktikan kontinuitas $G'$ di nol. Kita akan kembali setelah aturan komposisi dan turunan sinus tersedia.

## 4.1 B.4 Apit turunan dan fungsi yang tampak aneh

Kita dapat memperkirakan kuosien perubahan secara langsung. Misal $F(0)=0$ dan untuk suatu $p\gt 1$ serta $C\gt 0$,

```math
|F(x)|\le C|x|^p
```

pada lingkungan nol. Maka untuk $h\ne0$,

```math
\left|\frac{F(h)-F(0)}h\right|\le C|h|^{p-1}\longrightarrow0.
```

Jadi $F'(0)=0$. Lebih umum, jika $F(a)=0$, $|F(a+h)|\le|U(h)|$ dan $U(0)=0$, $U'(0)=0$, maka $F'(a)=0$. Bukti sama karena $|U(h)/h|\to0$.

Sebaliknya jika $F(0)=0$ dan $|F(h)|\ge c|h|^q$ pada lingkungan berlubang untuk $c\gt 0$, $0\lt q\lt 1$, magnitudo kuosien setidaknya $c/|h|^{1-q}\to+\infty$. Turunan berhingga mustahil. Tidak ada klaim bahwa kuosien pasti mempunyai limit bertanda; tandanya mungkin berayun.

Contoh: fungsi $R(x)$ yang bernilai $x^4$ bila $x$ rasional dan 0 bila irasional mempunyai turunan nol di nol, meskipun tidak kontinu di titik lain. Di $a\ne0$, nilai sepanjang bilangan rasional mendekati $a^4$, dan sepanjang irasional mendekati 0. Maka ia tidak bisa terdiferensialkan di titik tersebut.

### Teorema apit untuk turunan

Misal $u(x)\le v(x)\le w(x)$ di sekitar $a$, dengan $u(a)=v(a)=w(a)$ dan $u'(a)=w'(a)=L$.

Untuk $h\gt 0$, pengurangan nilai bersama lalu pembagian dengan $h$ mempertahankan urutan. Untuk $h\lt 0$, pembagian membalik urutan. Meskipun pembatas kiri dan kanan bertukar, kedua kuosien pembatas menuju $L$ dari masing-masing sisi. Jadi $v'(a)=L$.

Noncontoh tanpa kesamaan nilai awal: ambil $u(x)=0$, $w(x)=2$ konstan, dan $v(x)=0$ untuk $x\ne0$, $v(0)=1$. Selalu $u\le v\le w$ dan kedua turunan pembatas nol, tetapi $v$ tidak kontinu di nol. Jadi syarat nilai awal sama tidak boleh dihilangkan.

### Thomae: mempunyai limit di mana-mana, tidak terdiferensialkan di mana pun

Fungsi Thomae $T$ bernilai 0 pada irasional, dan bernilai $1/q$ pada $x=p/q$ sederhana, $q\gt 0$. Dari bab limit, $T(x)\to0$ ketika $x\to a$ untuk setiap real $a$.

Di $a$ rasional, $T(a)\gt 0$, sehingga kontras dengan limit nol dan kontinuitas gagal. Turunan juga gagal.

Di $a$ irasional, setiap $h$ rasional tak nol memberi $a+h$ irasional. Jadi kuosien perubahan sepanjang masukan itu nol. Bila turunan ada, kandidatnya harus nol.

Sekarang ambil pemotongan desimal

```math
r_n=\frac{\lfloor10^na\rfloor}{10^n}.
```

Karena $a$ irasional, $r_n\ne a$ dan $0\lt a-r_n\lt 10^{-n}$. Setelah pecahan $r_n$ disederhanakan, penyebutnya $q_n\le10^n$, sehingga $T(r_n)\ge10^{-n}$.

```math
\left|\frac{T(r_n)-T(a)}{r_n-a}\right|
=\frac{T(r_n)}{|r_n-a|}\gt 1.
```

Masukan $r_n-a$ menuju nol, namun kuosien tidak menuju nol. Ini bertentangan dengan kandidat dari masukan rasional. Oleh sebab itu $T$ tidak terdiferensialkan di setiap real, termasuk titik irasional tempat ia kontinu.

## 4.1 B.5 Kuosien simetris dan kuosien dua langkah

Jika turunan biasa ada, kuosien simetris

```math
S_a(h)=\frac{f(a+h)-f(a-h)}{2h}
```

juga mendekati turunan itu. Bukti: tambahkan lalu kurangi $f(a)$ pada pembilang.

```math
S_a(h)=\tfrac12\left(
\frac{f(a+h)-f(a)}h+
\frac{f(a-h)-f(a)}{-h}
\right).
```

Dua kuosien di kanan adalah $Q_a(h)$ dan $Q_a(-h)$; masing-masing menuju $f'(a)$. Aturan jumlah limit menyelesaikan bukti.

Arah balik salah. Untuk $f(x)=|x|$ di nol, kuosien simetris selalu nol, tetapi turunan biasa gagal. Simetri membatalkan kedua sisi yang sebenarnya memiliki arah perubahan berbeda.

Kita dapat mendekatkan dua langkah yang tidak sama. Misal $h,k\gt 0$ dan

```math
A_a(h,k)=\frac{f(a+h)-f(a-k)}{h+k}.
```

Jika $f'(a)=L$, pecah pembilang seperti tadi lalu tulis

```math
A_a(h,k)=\frac h{h+k}Q_a(h)+\frac k{h+k}Q_a(-k).
```

Kedua bobot nonnegatif dan jumlahnya 1. Pilih $\delta$ sedemikian hingga $|Q_a(t)-L|\lt \varepsilon$ untuk $0\lt |t|\lt \delta$. Jika $0\lt h,k\lt \delta$, maka

```math
|A_a(h,k)-L|
\le\frac h{h+k}|Q_a(h)-L|+
\frac k{h+k}|Q_a(-k)-L|\lt \varepsilon.
```

Inilah bukti limit dua langkah bersama, tanpa memerlukan perbandingan tetap antara $h$ dan $k$. Untuk $|x|$ di nol, $A_0(h,k)=(h-k)/(h+k)$. Pilihan $k=h$ memberi nol, sedangkan $k=2h$ memberi $-1/3$, sehingga limit bersama tidak ada.

Apakah keberadaan limit dua langkah saja menjamin turunan biasa? Tidak selalu. Ambil fungsi yang bernilai $x$ untuk $x\ne0$ dan 7 di nol. Semua kuosien $A_0(h,k)$ bernilai 1 tetapi fungsi tidak kontinu di nol. Kuosien tersebut tidak pernah memakai $f(0)$.

Bila fungsi kontinu di $a$, keberadaan limit dua langkah berhingga $L$ memang cukup. Untuk membuktikan turunan kanan, dari definisi limit bersama pilih $\delta$ bagi toleransi $\varepsilon/2$. Tahan sebuah $h\in(0,\delta)$; biarkan $k\to0^+$ dalam ketaksamaan $|A_a(h,k)-L|\lt \varepsilon/2$. Karena $f(a-k)\to f(a)$, hasilnya $|Q_a(h)-L|\le\varepsilon/2\lt \varepsilon$. Ulang dengan menahan $k$ dan membiarkan $h\to0^+$ untuk turunan kiri. Keduanya sama, sehingga turunan ada.

Kesimpulan: metode numerik berbasis titik simetris dapat memberi estimasi yang bagus pada fungsi reguler, tetapi bisa menyembunyikan sudut atau perubahan nilai di titik pusat. Periksa prasyarat sebelum menggunakannya.

## 4.1 B.6 Fungsi turunan: domain dan transformasi

Untuk fungsi $f$, kita mendefinisikan fungsi baru $f'$ pada himpunan titik di mana turunan biasa ada. Jadi domain $f'$ bukan selalu domain $f$.

Contoh fungsi lantai: pada setiap interval terbuka $(n,n+1)$, fungsinya lokal konstan sehingga turunan 0. Di semua bilangan bulat, fungsi tidak kontinu. Domain turunan ialah $\mathbb R\setminus\mathbb Z$.

Untuk $f(x)=\sqrt{x}$, turunan pada $a\gt 0$ dapat diperoleh langsung dengan rasionalisasi.

```math
Q_a(h)=\frac1{\sqrt{a+h}+\sqrt a}
\longrightarrow \frac1{2\sqrt a}.
```

Domain turunan biasa $(0,\infty)$; bahkan turunan kanan di nol tidak berhingga. Fungsi asal memiliki domain yang lebih besar $[0,\infty)$.

Turunan adalah sifat lokal: jika $f$ dan $g$ sama pada suatu interval terbuka yang memuat $a$, nilai di $a$ dan kuosiennya sama untuk semua $h$ cukup kecil. Maka keberadaan dan nilai turunan di $a$ sama. Perhatikan perbedaan dengan limit biasa: kesamaan hanya di lingkungan berlubang tanpa kesamaan pada $a$ tidak cukup.

### Translasi dan skala

Untuk $G(x)=f(x+c)$, kuosien di $a$ adalah

```math
\frac{f((a+c)+h)-f(a+c)}h.
```

Jika $f$ terdiferensialkan pada $a+c$, ini memberi $G'(a)=f'(a+c)$. Translasi horizontal memindahkan lokasi dan tidak mengubah kemiringan pada titik asal yang bersesuaian.

Untuk $H(x)=f(cx)$ dengan $c\ne0$,

```math
\frac{f(ca+ch)-f(ca)}h
=c\frac{f(ca+ch)-f(ca)}{ch}.
```

Substitusi $u=ch$ memberi $H'(a)=cf'(ca)$ bila turunan itu ada. Untuk $c=0$, $H$ konstan $f(0)$ jika terdefinisi; turunannya nol tanpa mensyaratkan $f'(0)$ ada.

Translasi vertikal $J(x)=f(x)+d$ menghapus $d$ dalam selisih, sehingga $J'=f'$. Skala vertikal $K(x)=df(x)$ memberi $K'=df'$ pada titik yang sah. Bila $d=0$, fungsi hasil konstan pada domain asal, sehingga dapat terdiferensialkan di titik yang sebelumnya gagal.

Jangan tertukar antara **mengevaluasi fungsi turunan** dan **menurunkan fungsi komposisi**. Untuk $f(x)=x^3$,

```math
f'(x^2)=3x^4,\qquad
\frac{d}{dx}f(x^2)=\frac{d}{dx}x^6=6x^5.
```

Rumus kedua di sini diperoleh dengan menyederhanakan polinom; aturan rantai umum baru menyusul.

Contoh notasi parameter: jika $f(x)=g(t+x)$ dengan $t$ tetap, hasil $f'(x)=g'(t+x)$. Jika $f(t)=g(t+x)$ dengan $x$ tetap, variabel yang diturunkan ialah $t$ sehingga $f'(t)=g'(t+x)$. Dalam kedua kasus pergeseran memiliki kemiringan 1, tetapi nilai parameter, argumen dan fungsi yang sedang diturunkan harus jelas. Misalnya definisikan $F_c(u)=g(u+c)$ untuk parameter tetap $c$. Setelah memperoleh $F_c'(u)=g'(u+c)$, kita boleh mengevaluasi pada $u=x,c=x$ dan memperoleh $F_x'(x)=g'(2x)$. Ini berbeda dari menurunkan fungsi satu variabel $x\mapsto g(2x)$, yang dari aturan skala menghasilkan $2g'(2x)$. Kontras: untuk $f(t)=g(tx)$ saat $x$ tetap, hasil $f'(t)=xg'(tx)$ jika $x\ne0$, bukan $tg'(tx)$.

### Paritas dan periodisitas

Jika $f$ genap, artinya $f(-x)=f(x)$ pada domain simetris. Misal $f'$ ada pada $a$. Kuosien di $-a$ ialah

```math
\frac{f(-a+h)-f(-a)}h
=-\frac{f(a-h)-f(a)}{-h}.
```

Limitnya $-f'(a)$; jadi $f'$ ganjil pada domain turunannya yang simetris. Jika $f$ ganjil, tanda dari identitas $f(-x)=-f(x)$ membatalkan tanda pembagi, memberi $f'(-a)=f'(a)$; turunan genap.

Untuk turunan berulang, paritas berganti pada setiap langkah yang sah. Jika $f$ genap dan terdiferensialkan di nol, $f'(0)=-f'(0)$, sehingga nol. Tidak berarti setiap fungsi genap terdiferensialkan: $|x|$ adalah contoh lawan.

Jika $f(x+P)=f(x)$ untuk $P\gt 0$ di domain periodik, maka kuosien di $a+P$ sama dengan kuosien di $a$. Keberadaan dan nilai turunan berulang menurut periode $P$ pula. Tidak mesti $P$ merupakan periode terkecil fungsi turunan; fungsi konstan misalnya memiliki setiap bilangan positif sebagai periode.

## 4.1 B.7 Turunan berulang dan keteraturan

Turunan kedua didefinisikan sebagai turunan fungsi turunan pertama. Notasinya $f''$, atau $d^2y/dx^2$. Secara rekursif $f^{(k+1)}=(f^{(k)})'$ dan $f^{(0)}=f$. Jangan mengartikan $f^{(2)}$ sebagai kuadrat nilai fungsi, ataupun $d^2y/dx^2$ sebagai kuadrat $dy/dx$.

Untuk polinom $S_n(x)=x^n$ dengan $n$ bilangan asli, aturan pangkat telah dibuktikan melalui binomial. Untuk $0\le k\le n$, induksi memberi

```math
S_n^{(k)}(x)=\frac{n!}{(n-k)!}x^{n-k}.
```

Langkah induksi: kalikan koefisien dengan $n-k$ dan turunkan pangkat satu tingkat; koefisien menjadi $n!/(n-k-1)!$. Pada $k=n$, hasil $n!$ konstan, lalu semua turunan selanjutnya nol. Rumus faktorial hanya dipakai untuk $k\le n$.

Untuk $f(x)=2x^4-3x^2+x$, misalnya

```math
\begin{aligned}
f'(x)&=8x^3-6x+1,\\
f''(x)&=24x^2-6,\\
f^{(3)}(x)&=48x,\\
f^{(4)}(x)&=48,\\
f^{(5)}(x)&=0.
\end{aligned}
```

Aturan jumlah dan konstanta untuk polinom dapat diperoleh dengan mengambil limit jumlah hingga kuosien; tidak membutuhkan aturan produk umum. Pada CI05 kita membuktikan aturan lebih umum.

### Turunan pertama tidak menjamin turunan kedua

Ambil

```math
F(x)=
\begin{cases}
x^2,&x\ge0,\\
-x^2,&x\lt 0.
\end{cases}
```

Pada nol, kuosien ialah $|h|$, menuju nol. Di titik nonnol, cabangnya polinom; oleh sebab itu $F'(x)=2|x|$ untuk semua $x$. Fungsi turunan ini bahkan kontinu.

Namun di nol, kuosien turunan pertama adalah $2|h|/h$. Limit kanan 2, kiri $-2$, jadi $F''(0)$ gagal ada. Domain $F''$ ialah $\mathbb R\setminus\{0\}$.

Jika $G(x)=|x|^3$, hitung dari cabang $x^3$ untuk $x\ge0$ dan $-x^3$ untuk $x\lt 0$. Pada nol kuosien $|h|^3/h$ menuju nol. Hasil

```math
G'(x)=3x|x|,\qquad G''(x)=6|x|.
```

Untuk memverifikasi $G''(0)$, kuosien $3h|h|/h=3|h|$ menuju nol. Turunan ketiganya gagal di nol. Dua kali terdiferensialkan bukan jaminan tiga kali terdiferensialkan.

### Keluarga berpangkat terpotong

Tuliskan $x_+=\max(x,0)$. Untuk bilangan asli $n\ge1$, definisikan

```math
F_n(x)=(x_+)^n=
\begin{cases}
x^n,&x\gt 0,\\
0,&x\le0.
\end{cases}
```

Kita akan membuktikan keteraturan tepat $n-1$ di nol, bukan hanya menebaknya dari bentuk grafik.

Untuk $0\le k\le n-1$, klaim bahwa

```math
F_n^{(k)}(x)=
\begin{cases}
\dfrac{n!}{(n-k)!}x^{n-k},&x\gt 0,\\
0,&x\le0.
\end{cases}
```

Kasus $k=0$ ialah definisi. Andaikan rumus sudah benar untuk $k\lt n-1$. Pada $x\ne0$, turunkan cabang yang sesuai. Pada nol, kuosien turunan ke-$k$ adalah nol ketika $h\lt 0$, dan $\frac{n!}{(n-k)!}h^{n-k-1}$ ketika $h\gt 0$. Karena $n-k-1\ge1$, kedua limit nol. Ini membuktikan langkah induksi, termasuk nilai pada titik sambung.

Tetapi ketika $k=n-1$, cabang kanan menjadi $n!x$ dan kiri nol. Kuosien di nol sekarang bernilai $n!$ dari kanan dan 0 dari kiri. Jadi $F_n^{(n)}(0)$ tidak ada.

Untuk $n=1$, pernyataan berarti fungsi kontinu tetapi turunan pertama gagal. Sejauh $k\le n-1$, turunan ke-$k$ kontinu di nol karena pangkat positif menuju nol. Notasi $C^k$ lazim berarti turunan sampai orde $k$ ada dan kontinu; keluarga ini $C^{n-1}$ pada $\mathbb R$, bukan $C^n$.

## 4.1 B.8 Kemiringan, pembacaan grafik, dan garis singgung

Jika $f'(a)=L$, untuk $h$ cukup kecil,

```math
f(a+h)=f(a)+Lh+h\epsilon(h),\qquad
\epsilon(h)\longrightarrow0.
```

Ini hanya penulisan ulang definisi, dengan $\epsilon(h)=Q_a(h)-L$. Bagian linear menjelaskan kemiringan lokal. Jika $L\gt 0$, dekat $a$ nilai di kanan lebih besar dari $f(a)$ dan di kiri lebih kecil. Bukti: ambil toleransi $L/2$ sehingga kuosien positif. Jika $L\lt 0$, arahnya terbalik. Pernyataan ini membandingkan nilai terhadap titik $a$, bukan menyimpulkan monoton pada seluruh interval dari turunan di satu titik.

Jika $f'(a)=0$, garis singgung horizontal. Titik maksimum/minimum interior terdiferensialkan harus memiliki turunan nol: di minimum, kuosien kanan nonnegatif dan kiri nonpositif, sehingga limit bersama harus nol (di maksimum sebaliknya). Tetapi turunan nol tidak cukup untuk membuktikan ekstremum; $f(x)=x^3$ di nol memberikan noncontoh.

Hubungan turunan yang bertanda tetap pada seluruh interval dengan monotonitas, uji turunan kedua, Rolle dan teorema nilai rata-rata dibuktikan pada bab berikutnya. Kita tidak akan memakainya tanpa syarat.

### Garis bersinggungan dan sudut potong

Persamaan garis singgung pada grafik fungsi yang terdiferensialkan di $a$ adalah

```math
Y=f(a)+f'(a)(X-a).
```

Untuk $P(x)$ polinom, galat terhadap garis singgung

```math
R(x)=P(x)-P(a)-P'(a)(x-a)
```

selalu habis dibagi $(x-a)^2$. Sebab $R(a)=0$, teorema faktor memberi polinom $H$ dengan $R(x)=(x-a)H(x)$. Untuk $x\ne a$, $H(x)=[P(x)-P(a)]/(x-a)-P'(a)\to0$. Kontinuitas polinom $H$ memberi $H(a)=0$, sehingga $H(x)$ juga habis dibagi $x-a$. Ini membuktikan klaim. Tidak menyatakan bahwa garis singgung tidak pernah memotong kurva lagi di titik lain.

Untuk fungsi nonpolinom pun perpotongan dapat dihitung melalui aljabar. Sebagai contoh $f(x)=1/x^2$ pada $a\ne0$ mempunyai garis singgung $Y=3/a^2-2X/a^3$. Persamaan perpotongannya, setelah menulis $z=X/a\ne0$, menjadi $1/z^2=3-2z$, atau $(z-1)^2(2z+1)=0$. Selain $X=a$, terdapat titik pada $X=-a/2$, yakni sisi lain sumbu vertikal. Untuk $1/x$, garis singgung pada $a\ne0$ adalah $Y=2/a-X/a^2$ dan persamaan perpotongan menyederhana ke $(X-a)^2=0$; tidak ada perpotongan tambahan. Perbedaan ini murni konsekuensi persamaan, bukan syarat universal garis singgung.

Sebagai contoh, garis singgung parabola $y=x^2$ di $a$ adalah $Y=2aX-a^2$. Untuk mencari semua garis singgung melalui titik $(1,-3)$, syaratnya $-3=2a-a^2$. Maka $(a-1)^2=4$, sehingga $a=3$ atau $a=-1$. Kedua garis yaitu $Y=6X-9$ dan $Y=-2X-1$. Titik luar grafik dapat memiliki lebih dari satu garis singgung.

Untuk menghitung sudut antara dua kurva pada titik perpotongan, hitung terlebih dahulu titik perpotongan, lalu kemiringan dua garis singgung. Bila kemiringan berhingga $m_1,m_2$, gunakan vektor arah $(1,m_1)$ dan $(1,m_2)$. Sudut terkecil $\alpha$ antara kedua garis memenuhi

```math
\cos\alpha=\frac{|1+m_1m_2|}{\sqrt{1+m_1^2}\sqrt{1+m_2^2}}.
```

Bila $1+m_1m_2=0$, garis tegak lurus. Rumus ini berlaku untuk skala koordinat geometris yang sama; gambar terdistorsi karena skala sumbu berbeda tidak memberikan sudut asli.

Misalnya $y=x^2$ dan $y=2-x$ berpotongan jika $x^2+x-2=0$, yakni $x=1,-2$. Di $x=1$ kemiringan 2 dan $-1$; kosinus sudut terkecil $1/\sqrt{10}$. Di $x=-2$ kemiringan $-4$ dan $-1$; kosinus $5/\sqrt{34}$. Kedua sudut berbeda.

Untuk lingkaran berjari-jari $r$, pada cabang atas $y=\sqrt{r^2-x^2}$ dan $|x|\lt r$, rasionalisasi kuosien langsung memberikan

```math
\frac{\sqrt{r^2-(x+h)^2}-\sqrt{r^2-x^2}}h
=\frac{-2x-h}{\sqrt{r^2-(x+h)^2}+\sqrt{r^2-x^2}}
\longrightarrow-\frac{x}{y}.
```

Cabang bawah memberikan formula sama $-x/y$ di titik dengan $y\ne0$. Di ujung $y=0$ cabang memiliki garis singgung vertikal, bukan kemiringan real berhingga. Untuk elips $x^2/A^2+y^2/B^2=1$, cara yang sama pada tiap cabang menghasilkan kemiringan $-B^2x/(A^2y)$ jika $y\ne0$. Diferensiasi implisit umum ditunda ke bab tersendiri.

## 4.1 B.9 Gerak sebagai model turunan terhadap waktu

Jika $s(t)$ posisi sepanjang garis berarah dalam meter, kecepatan sesaat adalah $v(t)=s'(t)$, satuannya meter per detik. Kelajuan sesaat ialah $|v(t)|$. Percepatan $a(t)=v'(t)=s''(t)$, satuannya meter per detik kuadrat. *Acceleration* berkaitan dengan Latin *accelerare*, mempercepat; secara matematis percepatan bertanda mengukur perubahan kecepatan, bukan selalu peningkatan kelajuan.

Notasi titik Newton $\dot s$, $\ddot s$ lazim dipakai ketika argumennya waktu. Notasi Leibniz $ds/dt$, $d^2s/dt^2$ memperlihatkan secara eksplisit variabel bebas. Keduanya bermakna sama dalam konteks ini.

Misalkan $s(t)=4-6t+t^2$, $t\ge0$. Maka $v(t)=-6+2t$ dan $a(t)=2$.

- Pada $t=1$ detik, kecepatan $-4\ \mathrm{m/s}$, kelajuan 4 m/s; percepatan positif.
- Pada $t=3$ detik, kecepatan nol, posisi $-5$ meter.
- Pada $t=4$ detik, kecepatan 2 m/s, kelajuan 2 m/s.

Percepatan selalu positif, tetapi kelajuan awal justru menurun karena gerak mula-mula mengarah negatif. Model ini menyatakan titik balik pada $t=3$; bukan berarti benda berhenti selamanya.

Pada selang $[1,5]$, posisi awal $-1$ meter dan akhir $-1$ meter, sehingga kecepatan rata-rata nol. Benda bergerak menuju $-5$ meter, kemudian kembali; jarak tempuh 8 meter dan kelajuan rata-rata 2 m/s. Kesimpulan arah pada model polinom ini juga dapat diperiksa dari selisih $s(t_2)-s(t_1)=(t_2-t_1)(t_2+t_1-6)$ pada sisi masing-masing.

### Jatuh dengan percepatan tetap

Untuk model ideal posisi ke bawah dari awal $s(t)=\tfrac12 gt^2$, $t\ge0$, $g\gt 0$ konstan, kita memperoleh

```math
v(t)=gt,\quad a(t)=g,\quad
v(t)^2=2g\,s(t).
```

Model mengabaikan hambatan udara. Koefisien $g$ adalah percepatan gravitasi lokal, bukan konstanta gravitasi universal $G$.

Jika $g$ diasumsikan $10\ \mathrm{m/s}^2$ dan ketinggian 45 meter, waktu mencapai tanah pada model adalah $t=\sqrt{90/10}=3$ detik dan besar kecepatan 30 m/s. Ketika besar kecepatan separuhnya, jarak yang telah dilalui adalah seperempat jarak akhir (11,25 m) sebab $v^2=2gs$.

Klaim bahwa kecepatan senantiasa sebanding dengan jarak jatuh berbeda dari sebanding dengan waktu. Untuk $s(t)=ct^2$ dengan $c\gt 0$, $v(t)/s(t)=2/t$ untuk $t\gt 0$, bukan konstanta. Perbedaan itu dapat diuji aljabar.

### Laju lokasi, laju waktu, dan parameter lain

Misalkan batas kelajuan jalan diberikan sebagai fungsi posisi $B(s)$, satuan m/s. Jika sebuah kendaraan bergerak maju dan selalu mematuhi batas tepat, maka $s'(t)=B(s(t))$, **bukan** $B(t)$. Fungsi mengharapkan posisi, bukan detik.

Jika kendaraan kedua menempuh lintasan yang sama dengan keterlambatan $\tau\gt 0$ tetap, $u(t)=s(t-\tau)$, aturan pergeseran yang telah dibuktikan menunjukkan $u'(t)=B(u(t))$ pada domain bersama. Sebaliknya jika kendaraan kedua menjaga jarak $d\gt 0$ tetap, $w(t)=s(t)-d$, maka $w'(t)=s'(t)=B(s(t))$. Agar sama dengan batasnya sendiri diperlukan $B(s(t)-d)=B(s(t))$ sepanjang gerak. Ini tidak otomatis.

Untuk sudut rotasi $\theta(t)$ dalam radian, $\omega(t)=\theta'(t)$ adalah kecepatan sudut (rad/s) dan $\alpha(t)=\theta''(t)$ percepatan sudut (rad/s²). Misal $\theta(t)=1+3t-t^2$, maka $\omega=3-2t$, $\alpha=-2$. Pada $t=1{,}5$, roda berhenti seketika; perubahan sudut dari $t=0$ adalah $9/4$ radian, bukan sudut absolut $13/4$ radian. Jumlah revolusi netto ialah $(9/4)/(2\pi)$; bila arah berbalik selama selang, putaran netto berbeda dari jarak sudut yang ditempuh.

Pada gerak satu dimensi dengan massa tetap $m$, momentum bertanda $p=mv$ memiliki satuan kg·m/s. Hukum kedua Newton (asumsi fisika) memberi gaya resultan $F=ma=p'(t)$. Untuk gaya konstan sepanjang perpindahan, kerja $W=F\Delta s$, satuan joule. Jika gaya bergantung posisi, hubungan lokal perubahan kerja terhadap posisi dapat dimodelkan $W'(s)=F(s)$; penurunan hukum kerja untuk gaya variabel dan penjumlahan integral akan kita pelajari secara terpisah. Jangan memakai $F(s)s$ sebagai kerja total tanpa prasyarat gaya konstan.

**Epistemologi.** Identitas turunan polinom adalah teorema matematika. Hukum Newton, arah gravitasi, konstanta massa dan pemodelan tanpa hambatan adalah asumsi atau hukum fisik dalam model. Pengamatan gerak nyata mungkin menyimpang dari polinom; turunan tidak membenarkan model fisika dengan sendirinya.

## 4.1 B.10 Latihan bertingkat

Tulis kuosien perubahan untuk memeriksa titik sambung atau titik yang tidak reguler. Jangan menganggap aturan rantai, kebalikan atau produk umum sudah dibuktikan; gunakan aljabar atau rasionalisasi bila dibutuhkan.

### A — titik sambung dan domain

1. $f(x)=|x+2|$. Hitung turunan kiri dan kanan di $-2$.
2. $g(x)=\sqrt[3]{x-1}$. Periksa kuosien tepat di $x=1$.
3. $g(x)=|x|^{1/3}$. Klasifikasikan di nol.
4. $f(x)=x$ untuk $x\ne0$, $f(0)=2$. Apakah terdiferensialkan di nol?
5. $f(x)=x^2$ pada $[1,4]$. Hitung turunan ujung yang sah.
6. $f(x)=3x$ bila $x\le2$, $x^2+b$ bila $x\gt 2$. Pilih b untuk kontinu; apakah otomatis dapat diturunkan di 2?
7. Sambung $f(x)=x+1$ saat $x\le1$, $g(x)=ax^2+b$ saat $x\gt 1$ supaya terdiferensialkan di 1.
8. Untuk $f(x)=\sqrt{x+4}$, berapa domain fungsi dan domain turunan biasa?
9. $f(x)=\lfloor2x\rfloor$. Tentukan domain dan nilai turunan.
10. Fungsi $f(x)=x^3$ memiliki turunan nol di nol. Apakah nol maksimum/minimum lokal?

### B — osilasi dan apit

11. $F(x)=x\cos(4/x)$ untuk $x\ne0$ dan $F(0)=0$. Periksa turunan kanan di nol.
12. Ganti F dengan $x^3\cos(4/x)$. Hitung turunan di nol.
13. $F(x)=x^2$ pada rasional, $-x^2$ pada irasional. Tentukan semua titik terdiferensialkan.
14. Jika $|F(x)|\le7|x|^{3/2}$ dekat nol, apa $F'(0)$, dengan syarat batas juga berlaku di nol?
15. Jika $F(0)=0$ dan $|F(h)|\ge2\sqrt{|h|}$, dapatkah F terdiferensialkan?
16. Buktikan bahwa $|G(h)|\le|h|^4$ dan $G(0)=0$ mengakibatkan $G'(0)=0$ tanpa mengasumsikan kontinuitas sebelumnya.
17. $x-x^2\le F(x)\le x+x^2$ dekat nol, $F(0)=0$. Temukan turunan di nol.
18. Perlihatkan mengapa syarat nilai sambungan sama penting dalam apit turunan.
19. Buktikan Thomae tidak terdiferensialkan di $a=\sqrt2$, memakai pemotongan desimal.
20. Fungsi Thomae di $a=2/5$: apakah kontinu atau terdiferensialkan?

### C — kuosien dan transformasi

21. Hitung kuosien simetris $|x-1|$ di 1.
22. Hitung kuosien asimetris $|x|$ di 0 jika $k=3h\gt 0$.
23. Tunjukkan kuosien simetris dan asimetris gagal mendeteksi perubahan satu titik.
24. Fungsi kontinu di a dan kuosien asimetris menuju 4. Jelaskan bagaimana memperoleh turunan kiri.
25. Untuk $f(x)=x^2$, hitung $S_a(h)$ dan $A_a(h,k)$.
26. $f(x)=x^4$ dan $G(x)=f(3x-2)$. Hitung G' via translasi dan skala yang terbukti.
27. Untuk $f(x)=x^4$, bandingkan $f'(x^3)$ dan turunan $f(x^3)$.
28. Jika $f(x+4)=x^3$, apa f'(x) dan f'(x+4)?
29. Jika f genap dan terdiferensialkan dua kali, tentukan paritas f',f''.
30. Jika f memiliki periode 5, tunjukkan f'(x+5)=f'(x) di titik sah.

### D — turunan berulang dan garis singgung

31. Temukan empat turunan pertama $3x^3-2x^2+7$.
32. Hitung turunan ke-5 dari $x^8$.
33. Jika $f'(x)=x^6$, temukan $f'''(x)$.
34. Tentukan turunan kedua $1/x$ di domain nonnol tanpa aturan rantai/produk.
35. $F(x)=x^4$ untuk x nonnegatif dan $-x^4$ jika x negatif. Sampai orde berapa turunan ada di 0?
36. $F(x)=\max(x,0)^5$. Berapa $F^{(4)}(x)$ dan apakah $F^{(5)}(0)$ ada?
37. Untuk $|x|^5$, sampai orde berapa turunan ada di nol?
38. Tunjukkan galat terhadap tangent polinom $x^4$ di $a=1$ habis dibagi $(x-1)^2$.
39. Temukan semua garis singgung parabola $y=x^2$ yang melalui $(0,-4)$.
40. Hitung garis singgung $y=3x^2-2$ di $x=1$.
41. Dua kurva $y=x^2$ dan $y=-x+2$ bertemu di x=1. Apakah garis singgung tegak lurus?
42. Pada lingkaran $x^2+y^2=25$, hitung kemiringan cabang atas dan bawah saat x=4.
43. Pada elips $x^2/9+y^2/4=1$, hitung kemiringan cabang atas di x=0.

### E — gerak

44. $s(t)=7+2t+3t^2$ m. Temukan v(2),a(2).
45. $s(t)=5-8t+t^2$ m, t≥0. Kapan benda berhenti seketika, dan berapa posisi itu?
46. Untuk model sebelumnya, hitung perpindahan dan jarak dari t=2 ke t=6.
47. Benda jatuh ideal dari keadaan diam dan $g=8$ m/s² (model). Saat jarak 36 m, temukan t dan kelajuan.
48. Jika $v(t)=B(s(t))$ dan kendaraan kedua terlambat 2 s, buktikan ia juga memenuhi batas kelajuan yang sama pada posisi saat ini.
49. $\theta(t)=4+t^2-2t$ rad. Hitung kecepatan sudut dan percepatan di t=3.
50. Massa tetap 4 kg, posisi $s(t)=2t^2+t$ meter. Gaya resultan berapa pada model Newton?
51. Model $s(t)=t^n$, t&gt;0 dan n bilangan asli. Jika kelajuan dua kali lipat saat t dari 3 ke 6, berapa n?

## 4.1 B.11 Solusi latihan

1. $-1$ dan 1; turunan dua sisi gagal.
2. $\sqrt[3]h/h=1/|h|^{2/3}$; kedua arah $+\infty$, tidak ada turunan berhingga.
3. Kuosien kanan $h^{-2/3}\to+\infty$, kiri $-|h|^{-2/3}\to-\infty$; cusp.
4. Tidak kontinu karena limit nol tetapi nilai 2. Kuosien $1-2/h$ gagal.
5. Kanan di 1: 2; kiri di 4: 8. Domain turunan biasa $(1,4)$.
6. $b=2$ menyamakan nilai 6. Turunan kiri 3, kanan 4; gagal.
7. $a+b=2$ dan $2a=1$; $a=1/2,b=3/2$.
8. Domain $[-4,\infty)$, turunan biasa $(-4,\infty)$, formula $1/(2\sqrt{x+4})$.
9. Nol lokal pada $\mathbb R\setminus\{n/2:n\in\mathbb Z\}$. Pada setengah bulat terjadi diskontinuitas.
10. Tidak, nilai x³ negatif di kiri dan positif di kanan.
11. Kuosien $\cos(4/h)$ berayun; $h_n=4/(2\pi n)$ dan $k_n=4/((2n+1)\pi)$ memberi 1 dan $-1$.
12. Magnitudo kuosien $\le h^2\to0$; turunan nol.
13. Hanya nol, melalui apit $|Q_0(h)|\le|h|$. Di titik nonnol limit f berbeda sepanjang rasional/irasional, sehingga tidak kontinu.
14. $F(0)=0$, $|Q_0(h)|\le7\sqrt{|h|}\to0$.
15. Tidak, magnitudo kuosien $\ge2/\sqrt{|h|}$ menuju tak hingga.
16. Kuosien dibatasi $|h|^3$, apit memberi turunan nol; kontinuitas kemudian mengikuti.
17. Kuosien kedua pembatas $1-h$ dan $1+h$; urutan terbalik ketika h negatif, tetapi keduanya menuju 1.
18. $u=0,w=3,F(x)=0$ jika nonnol, $F(0)=2$. Pembatas turunannya nol tetapi F diskontinu.
19. $h$ rasional memberi kuosien 0. $r_n=\lfloor10^n\sqrt2\rfloor/10^n$ berjarak kurang dari $10^{-n}$, dan $T(r_n)\ge10^{-n}$. Magnitudo kuosien sepanjang $r_n-a$ lebih dari 1, kontradiksi.
20. Nilai $1/5$, limit fungsi nol; tidak kontinu, maka tidak terdiferensialkan.
21. Nol untuk semua $h\ne0$; turunan biasa gagal karena kiri/kanan $-1$ dan 1.
22. $(h-k)/(h+k)=-1/2$; bila $k=h$ hasil 0, jadi limit bersama gagal.
23. Ambil $f(x)=2x$ untuk x nonnol, $f(0)=-1$. Keduanya selalu 2; turunan biasa gagal karena diskontinuitas.
24. Tahan k kecil positif, biarkan h menuju nol. Kontinuitas memberi pembilang $f(a)-f(a-k)$, penyebut k; gunakan toleransi setengah untuk mempertahankan ketaksamaan ketat. Turunan kiri 4.
25. Simetris $2a$; asimetris $2a+h-k$; keduanya menuju $2a$.
26. Tulis $H(u)=f(u-2)$, lalu $G(x)=H(3x)$. Hasil $12(3x-2)^3$.
27. $4x^9$ berbeda dari turunan $x^{12}$ yakni $12x^{11}$.
28. Substitusi $u=x+4$ memberi $f(u)=(u-4)^3$; f'(x)=$3(x-4)^2$, f'(x+4)=$3x^2$.
29. f' ganjil; f'' genap, pada domain simetris yang relevan.
30. Kuosien $[f(x+5+h)-f(x+5)]/h$ identik dengan $[f(x+h)-f(x)]/h$.
31. $9x^2-4x$, $18x-4$, 18, 0.
32. $8!/3!\,x^3=6720x^3$.
33. $f''=6x^5$, $f'''=30x^4$.
34. Dari turunan pertama $-1/x^2$ yang terbukti bagian A, turunan reciprocal-square $-2/x^3$ menghasilkan $2/x^3$; domain $x\ne0$.
35. Sampai orde 3; cabang turunan ketiga kanan $24x$ dan kiri $-24x$ sehingga kuosien di nol 24 dan $-24$, orde 4 gagal.
36. $120x$ jika x positif, 0 lainnya; turunan ke-5 dari kanan 120, kiri 0, gagal.
37. Cabang kanan $x^5$, kiri $-x^5$. Hingga orde 4 ada dan bernilai nol di titik sambung; turunan orde 5 memiliki dua sisi 120 dan $-120$, gagal.
38. $x^4-1-4(x-1)=x^4-4x+3=(x-1)^2(x^2+2x+3)$.
39. $-4=-a^2$ memberi $a=\pm2$. Garis $Y=4X-4$ serta $Y=-4X-4$.
40. Titik $(1,1)$, kemiringan 6; $Y=6X-5$.
41. Kemiringan 2 dan $-1$; hasil kali $-2$, bukan $-1$. Kosinus sudut terkecil $1/\sqrt{10}$.
42. Titik y=3 dan y=-3. Kemiringan $-4/3$ dan $4/3$ melalui rasionalisasi.
43. y=2, sehingga $-4\cdot0/(9\cdot2)=0$.
44. $v=2+6t$ sehingga 14 m/s; $a=6$ m/s².
45. v=-8+2t, nol di 4 s. Posisi $5-32+16=-11$ m.
46. s(2)=s(6)=-7, s(4)=-11; perpindahan nol, jarak 8 m (gerak berbalik di t=4).
47. $s=4t^2$, t=3 s; v=24 m/s.
48. $u(t)=s(t-2)$, $u'(t)=s'(t-2)=B(s(t-2))=B(u(t))$.
49. $\omega=2t-2=4$ rad/s, $\alpha=2$ rad/s².
50. $v=4t+1$, $a=4$ m/s². Gaya 16 N, momentum $4(4t+1)$ kg·m/s.
51. $v=nt^{n-1}$, sehingga $2^{n-1}=2$ dan $n=2$ (n positif).

## 4.1 B.12 Evaluasi penguasaan

1. Sambung $F(x)=4x+2$ untuk $x\le2$ dan $ax^2+b$ untuk $x\gt 2$ agar terdiferensialkan.
2. Buktikan $F(x)=x^2\cos(7/x)$ bila nonnol dan F(0)=0 dapat diturunkan di nol, tanpa mencari turunan titik lain.
3. Periksa diferensialitas $F(x)=\sqrt{|x|}$ di nol; jelaskan dua sisi.
4. Apakah kuosien simetris bernilai 0 di seluruh lingkungan menjamin turunan nol? Bukti/noncontoh.
5. Jika $F$ terdiferensialkan di a, buktikan limit kuosien asimetris $h,k\gt 0$ sama dengan F'(a).
6. Jika f ganjil dan terdiferensialkan, buktikan f' genap.
7. Untuk $F(x)=(x_+)^4$, temukan F''' dan jelaskan kegagalan turunan orde 4 di nol.
8. Garis singgung $y=x^3$ di $a=2$: cari persamaan, faktorkan galat, dan temukan perpotongan lainnya.
9. Model posisi $s(t)=9-4t+t^2$ m, 0≤t≤4. Hitung kecepatan rata-rata, kelajuan rata-rata, kecepatan sesaat dan percepatan pada t=1.
10. Fungsi Thomae kontinu di a irasional. Mengapa kontinu tidak membuatnya terdiferensialkan?

## 4.1 B.13 Kunci evaluasi

1. Nilai sambung $4a+b=10$, turunan kanan $4a=4$ memberi $a=1,b=6$.
2. Kuosien $h\cos(7/h)$ dibatasi $|h|$, menuju nol. F'(0)=0.
3. Kuosien kanan $1/\sqrt h$ menuju positif tak hingga; kiri negatif tak hingga. Cusp, tidak ada turunan berhingga.
4. Tidak; $|x|$ di nol memberi pembilang 0 meski kuosien biasa berbeda di kedua sisi.
5. Pisah pembilang di F(a); hasil rata-rata berbobot $h/(h+k)$ dan $k/(h+k)$ dari dua kuosien biasa, bobot berjumlah 1. Masing-masing galat dari F'(a) kurang dari epsilon untuk h,k kecil, sehingga galat gabungan juga kurang dari epsilon.
6. Kuosien di -a $[f(-a+h)-f(-a)]/h=[f(a)-f(a-h)]/h=Q_a(-h)$; limitnya f'(a).
7. $F'''=24x$ untuk x&gt;0 dan 0 jika x≤0. Kuosien di nol 24 dari kanan dan 0 dari kiri.
8. Kemiringan 12, Y=12X−16. Galat $X^3-12X+16=(X-2)^2(X+4)$; titik lain (-4,-64).
9. s(0)=s(4)=9, s(2)=5, perpindahan nol dan jarak 8 m: rata-rata 0 dan 2 m/s. v(1)=−2 m/s, a=2 m/s².
10. Untuk h rasional, a+h irasional sehingga kuosien 0. Untuk $r_n=\lfloor10^na\rfloor/10^n$, $|r_n-a|\lt 10^{-n}$ dan $T(r_n)\ge10^{-n}$; magnitudo kuosien &gt;1 sepanjang pendekatan. Dua pola bertentangan.

Targetkan minimal 8/10, termasuk bukti satu sisi, limit kuosien osilatif atau apit, dan kegagalan turunan berulang. Jika kesulitan, tulis kembali definisi kuosien sebelum mencoba rumus. Naskah selesai tidak sama dengan penguasaan pembaca.

## 4.1 B.14 Kredit dan batas materi

- R4: Michael Spivak, *Calculus*, edisi keempat (2008), Chapter 9, pp. 156–167, dibaca langsung: kontinuitas dan diferensialitas, sudut/vertikal/osilasi, turunan berulang, serta problem 5–30 (penyambungan, apit, Thomae, lokalitas, kuosien simetris dan asimetris, paritas, periode, polinom, notasi, gerak). Problem 1–4 berkaitan dengan fondasi bagian A. Bukti, contoh, dan latihan di sini disusun baru.
- R3: Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Chapters VII–VIII, pp. 79–93, dan Chapter X, pp. 103–115, dibaca langsung: turunan berulang, notasi mekanika, posisi/kecepatan/percepatan, sudut dan kerja, grafik turunan, garis singgung dan sudut potong. Penerapan pada fungsi komposit umum dari sumber baru diselesaikan setelah aturan CI05; pembuktian Rolle, nilai rata-rata, monotonitas dan klasifikasi ekstremum diperdalam pada bab berikutnya. Gaya variabel dan integral kerja juga ditunda. Istilah dan model fisika sumber ditulis dengan batas asumsi dan satuan yang eksplisit.
