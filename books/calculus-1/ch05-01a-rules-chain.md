# Bab 5.1 A — Aturan dasar diferensiasi dan rantai

## 5.1 A.1 Dari definisi menuju metode yang dapat dipakai ulang

Sebelumnya kita menghitung turunan langsung melalui kuosien perubahan. Cara itu melatih ketelitian dan tetap menjadi cara untuk menguji titik yang tidak biasa. Namun jika sebuah fungsi disusun dari banyak operasi, mengembangkan seluruh kuosien dapat sangat panjang.

Tujuan bab ini adalah menurunkan aturan yang sah dari definisi. Kita dapat menggunakannya lagi nanti tanpa mengulang pembuktian setiap saat. Aturan bukan mantra simbol. Ia adalah teorema yang memuat hipotesis, langkah pembuktian, dan kesimpulan.

Untuk sebuah fungsi $f$ dan titik $a$, singkatlah kuosien perubahan menjadi

```math
Q_f(a,h)=\frac{f(a+h)-f(a)}h,\qquad h\ne0.
```

Jika $f'(a)$ ada, kuosien tersebut menuju $f'(a)$. Kita juga sudah membuktikan bahwa keterdiferensialan mengakibatkan kontinuitas, sehingga $f(a+h)\to f(a)$. Kedua fakta ini akan sering dipakai.

Pada seluruh pembuktian lokal anggap fungsi terdefinisi pada lingkungan titik yang disebutkan. Apabila suatu fungsi hanya terdefinisi pada satu sisi, versi satu sisi perlu dinyatakan dan diperiksa tersendiri.

## 5.1 A.2 Jumlah, selisih, dan kelipatan konstan

Ambil dua fungsi $f,g$ yang terdiferensialkan di $a$. Untuk $h\ne0$,

```math
\begin{aligned}
Q_{f+g}(a,h)
&=\frac{f(a+h)+g(a+h)-f(a)-g(a)}h\\
&=Q_f(a,h)+Q_g(a,h).
\end{aligned}
```

Kedua kuosien di kanan memiliki limit berhingga, sehingga aturan jumlah limit memberi

```math
(f+g)'(a)=f'(a)+g'(a).
```

Untuk konstanta real $c$, kuosien perubahan $cf$ adalah $cQ_f(a,h)$. Maka

```math
(cf)'(a)=cf'(a).
```

Dari sini $(f-g)'=(f+(-g))'=f'-g'$. Aturan dapat diperluas kepada sembarang jumlah berhingga dengan induksi.

Istilah *linearitas* merujuk pada sifat operasi yang mempertahankan kombinasi linear: penjumlahan dan perkalian dengan skalar tetap. Kata *linear* berakar pada Latin *linea*, garis. Operasi turunan disebut linear, bukan karena setiap fungsi hasil turunannya pasti garis, melainkan karena hubungan berikut.

```math
(\alpha f+\beta g)'(a)=\alpha f'(a)+\beta g'(a).
```

Syaratnya $\alpha,\beta$ konstan terhadap variabel diferensiasi. Jika $\alpha$ sendiri fungsi dari $x$, aturan ini tidak berlaku untuk $\alpha(x)f(x)$; itu kasus hasil kali.

Konstanta memiliki turunan nol dan fungsi identitas $I(x)=x$ memiliki turunan 1: kuosiennya masing-masing selalu nol dan 1. Maka $f(x)=7x-3$ memiliki turunan 7.

Contoh: untuk $P(x)=4x^4-3x^2+5x-9$, dengan aturan pangkat bulat positif dari bagian sebelumnya,

```math
P'(x)=16x^3-6x+5.
```

Perhatikan mengapa $-9$ hilang: bukan karena kecil, melainkan karena perubahan konstanta pada dua masukan selalu nol.

### Domain dan arah implikasi

Domain dari $f+g$ adalah irisan domain kedua fungsi asli, kecuali kita secara eksplisit mendefinisikan perluasannya. Pada titik tempat kedua turunan ada, aturan menjamin turunan jumlah. Tidak berarti hanya pada titik-titik itu turunan jumlah bisa ada.

Contoh: $f(x)=|x|$ dan $g(x)=-|x|$. Keduanya tidak terdiferensialkan di nol, tetapi $f+g=0$ terdiferensialkan di mana-mana. Yang dapat disimpulkan secara tepat: jika $f$ terdiferensialkan dan $f+g$ terdiferensialkan di titik yang sama, maka $g=(f+g)-f$ juga terdiferensialkan.

Jika $c=0$, $cf$ menjadi fungsi nol pada domain $f$. Pada titik interiornya fungsi itu memiliki turunan nol walaupun $f$ gagal diturunkan di titik tersebut. Jangan membiarkan notasi $0\cdot f'$ yang tidak terdefinisi menghapus fakta ini.

## 5.1 A.3 Aturan hasil kali: mengapa dua suku?

Hasil kali (*product*) berakar pada Latin *producere*, membawa keluar atau menghasilkan. Turunan hasil kali bukan hasil kali turunan.

Ambil $f,g$ terdiferensialkan di $a$. Perubahan hasil kali adalah $f(a+h)g(a+h)-f(a)g(a)$. Kita menambahkan dan mengurangi $f(a)g(a+h)$ di pembilang.

```math
\begin{aligned}
&f(a+h)g(a+h)-f(a)g(a)\\
&=\big[f(a+h)-f(a)\big]g(a+h)\\
&\quad+f(a)\big[g(a+h)-g(a)\big].
\end{aligned}
```

Setelah membagi dengan $h$,

```math
Q_{fg}(a,h)=Q_f(a,h)g(a+h)+f(a)Q_g(a,h).
```

Karena $g$ terdiferensialkan, ia kontinu di $a$, sehingga $g(a+h)\to g(a)$. Aturan limit berhingga memberi

```math
(fg)'(a)=f'(a)g(a)+f(a)g'(a).
```

Inilah aturan hasil kali. Kontinuitas bukan hiasan dalam bukti; dibutuhkan agar nilai $g(a+h)$ boleh diganti dengan limit $g(a)$.

### Melihatnya melalui perubahan persegi panjang

Untuk dua besaran $u,v$ yang berubah sebesar $\Delta u,\Delta v$, identitas aljabar tepat ialah

```math
\Delta(uv)=v\Delta u+u\Delta v+\Delta u\Delta v.
```

Di sini $u,v$ adalah nilai awal. Suku terakhir bukan nol untuk perubahan berhingga. Jika $u,v$ terdiferensialkan terhadap $x$, bagi dengan $h=\Delta x\ne0$:

```math
\frac{\Delta u\Delta v}{h}
=\frac{\Delta u}{h}\Delta v\longrightarrow u'(a)\cdot0=0.
```

Jadi kita mendapatkan rumus yang sama dengan mengambil limit, bukan dengan menghilangkan bagian persegi kecil sebelum perhitungan selesai.

### Contoh dua metode

Ambil $F(x)=(x^2+2)(3x-1)$. Aturan hasil kali memberi

```math
F'(x)=2x(3x-1)+3(x^2+2)=9x^2-2x+6.
```

Cek independen: kembangkan $F(x)=3x^3-x^2+6x-2$, lalu turunkan tiap suku. Hasilnya sama. Kedua metode sah pada seluruh real.

Untuk melawan dugaan salah $(fg)'=f'g'$, ambil $f(x)=x$, $g(x)=4$. Fungsi hasil kali $4x$ memiliki turunan 4, sedangkan $f'g'=1\cdot0=0$.

Dalam kondisi tertentu, hasil kali dapat terdiferensialkan walaupun salah satu faktor gagal. Contoh: $x|x|$ memiliki turunan nol di nol dari kuosien $|h|$. Tetapi $|x|$ tidak terdiferensialkan di nol. Aturan hasil kali tidak boleh langsung diterapkan di titik tersebut.

Sebaliknya jika $fg$ dan $f$ terdiferensialkan serta $f(a)\ne0$, nanti aturan hasil bagi akan membuktikan $g=(fg)/f$ juga terdiferensialkan. Tanpa syarat bukan nol contoh di atas membantah kesimpulan ini.

### Hasil kali dari banyak faktor

Untuk $n$ faktor $f_1,\ldots,f_n$ yang semua terdiferensialkan di $a$, rumusnya

```math
\left(\prod_{i=1}^n f_i\right)'(a)
=\sum_{i=1}^n f_i'(a)\prod_{\substack{1\le j\le n\\ j\ne i}} f_j(a).
```

Setiap suku menurunkan tepat satu faktor; faktor lain tetap.

Bukti induksi. Untuk $n=1$, benar karena hasil kali kosong disepakati bernilai 1. Andaikan rumus berlaku untuk $n$ faktor. Tulis $P_n=f_1\cdots f_n$, lalu gunakan aturan dua faktor.

```math
(P_nf_{n+1})'=P_n'f_{n+1}+P_nf_{n+1}'.
```

Substitusikan bentuk $P_n'$ dari hipotesis induksi. Suku pertama memberi seluruh pilihan faktor yang diturunkan antara 1 hingga $n$, dan suku kedua menambahkan pilihan $n+1$. Maka rumus benar untuk $n+1$.

Contoh tiga faktor:

```math
\big[(x+2)(x-1)(x^2+1)\big]'
=(x-1)(x^2+1)+(x+2)(x^2+1)+2x(x+2)(x-1).
```

Untuk $x=1$, suku pertama dan ketiga nol, tetapi suku kedua bernilai 6. Faktor bernilai nol tidak membuat seluruh turunan hasil kali nol.

## 5.1 A.4 Resiprokal dan hasil bagi

Kata *reciprocal* berakar pada Latin *reciprocus*, saling kembali atau bertimbal balik. Resiprokal fungsi $g$ di sini berarti $x\mapsto1/g(x)$, bukan fungsi invers $g^{-1}$ yang membalik argumen dan nilai.

Misal $g$ terdiferensialkan di $a$ dan $g(a)\ne0$. Sebelum menulis kuosien perubahan resiprokal, kita harus memastikan penyebut tidak nol pada lingkungan kecil.

Karena $g$ kontinu di $a$, ambil $\delta\gt 0$ sehingga $|g(a+h)-g(a)|\lt |g(a)|/2$ jika $|h|\lt \delta$. Ketaksamaan segitiga terbalik memberi

```math
|g(a+h)|\gt |g(a)|/2\gt 0.
```

Jadi resiprokal memang terdefinisi di sekitar $a$. Kini hitung

```math
\begin{aligned}
\frac{1/g(a+h)-1/g(a)}h
&=\frac{g(a)-g(a+h)}{h\,g(a+h)g(a)}\\
&=-\frac{Q_g(a,h)}{g(a+h)g(a)}.
\end{aligned}
```

Pembilang menuju $-g'(a)$, penyebut menuju $g(a)^2\ne0$. Maka

```math
\left(\frac1g\right)'(a)=-\frac{g'(a)}{g(a)^2}.
```

Kita tidak memanggil aturan hasil bagi untuk membuktikan resiprokal. Bukti ini justru menjadi bahan untuk aturan hasil bagi.

Jika $f,g$ terdiferensialkan di $a$ serta $g(a)\ne0$, tulis $f/g=f\cdot(1/g)$. Aturan hasil kali dan resiprokal memberi

```math
\left(\frac fg\right)'(a)
=\frac{f'(a)g(a)-f(a)g'(a)}{g(a)^2}.
```

Urutan pengurangan penting: turunan pembilang dikali penyebut **dikurangi** pembilang dikali turunan penyebut.

Kata *quotient* berkaitan dengan Latin *quotiens*, berapa kali. Dalam diferensiasi, hasil bagi tetap tunduk pada domain pembagian asli.

### Contoh dan audit domain

Misalkan $F(x)=(2x^2+1)/(x-3)$. Domain asal adalah $x\ne3$. Untuk semua titik dalam domain,

```math
F'(x)=\frac{4x(x-3)-(2x^2+1)}{(x-3)^2}
=\frac{2x^2-12x-1}{(x-3)^2}.
```

Cek melalui pembagian polinom: $F(x)=2x+6+19/(x-3)$ pada domain asli. Turunannya $2-19/(x-3)^2$, sama dengan hasil di atas.

Sekarang $G(x)=(x^2-1)/(x-1)$ memiliki domain $x\ne1$ dan bernilai $x+1$ pada domain itu. Turunannya 1 pada $x\ne1$, tetapi tidak ada $G'(1)$ karena $G(1)$ belum terdefinisi. Jika kita mendefinisikan fungsi baru $\widetilde G(x)=x+1$ pada seluruh real, barulah $\widetilde G'(1)=1$.

Penyederhanaan yang menghasilkan ekspresi terdefinisi di lebih banyak titik tidak otomatis memperluas fungsi asal. Sebuah rumus turunan yang dapat dievaluasi secara aljabar di titik terlarang pun tidak membuktikan turunan fungsi semula di titik itu.

## 5.1 A.5 Pangkat bulat, polinomial, dan metode alternatif

Di Bab 4 kita menggunakan binomial untuk membuktikan turunan $x^n$ ketika $n$ bilangan asli. Dengan aturan hasil kali sekarang ada pembuktian kedua yang lebih pendek.

Kasus $n=1$ adalah fungsi identitas. Andaikan $(x^n)'=nx^{n-1}$. Karena $x^{n+1}=x^n x$,

```math
(x^{n+1})'=nx^{n-1}x+x^n=(n+1)x^n.
```

Induksi membuktikan aturan pangkat positif untuk semua real $x$.

Untuk $n=-m$ dengan $m\gt 0$ bilangan asli, pada $x\ne0$ tulis $x^{-m}=1/x^m$. Aturan resiprokal memberi

```math
(x^{-m})'=-\frac{mx^{m-1}}{x^{2m}}
=-mx^{-m-1}.
```

Jadi $(x^n)'=nx^{n-1}$ juga berlaku untuk eksponen bulat negatif, pada $x\ne0$.

Untuk $n=0$, kita menggunakan fungsi konstan $P_0(x)=1$ pada seluruh real sebagai monomial nol derajat. Turunannya nol termasuk di $x=0$. Rumus $0x^{-1}$ bukan ekspresi sah di nol; tulis turunan sebagai fungsi nol, bukan perkalian oleh ekspresi yang tidak didefinisikan. Ini adalah konvensi fungsi polinom, bukan pernyataan bahwa setiap kemunculan $0^0$ memiliki nilai universal.

### Memilih metode yang lebih efisien

1. **Perluasan:** $F(x)=(x-1)^2(x+2)=x^3-3x+2$, sehingga $F'=3x^2-3$.
2. **Penyederhanaan pangkat:** pada $x\ne0$, $H(x)=(x^4+3x^2-2)/x^2=x^2+3-2x^{-2}$, sehingga $H'=2x+4x^{-3}$.
3. **Hasil bagi:** fungsi $J(x)=(x^2+1)/(x^2+4)$ tidak memiliki pembagi nol pada real. Aturan memberi $J'=6x/(x^2+4)^2$.
4. **Bentuk akar yang sudah terbukti:** $U(x)=x^2+\sqrt{x}$ memiliki turunan $2x+1/(2\sqrt{x})$ pada $x\gt 0$. Di $x=0$, kuosien kanan membesar tidak berhingga, sehingga tidak ada turunan kanan berhingga.

Metode yang paling singkat bergantung pada bentuk fungsi dan tujuan. Bentuk hasil kali memudahkan evaluasi saat faktor nol, ekspansi dapat memudahkan koefisien, dan bentuk pangkat negatif mengurangi kebutuhan aturan hasil bagi.

Rumus $(x^r)'=rx^{r-1}$ untuk eksponen rasional umum akan dibuktikan pada bab invers. Untuk saat ini akar persegi sudah memiliki bukti melalui rasionalisasi; kita boleh menggunakan produk atau rantai dengan fungsi tersebut pada domain yang sah. Tidak perlu memperlakukan deret binomial real sebagai fakta tanpa bukti.

### Cek satuan dan laju terhadap parameter

Misalkan luas permukaan persegi panjang ditulis $A(t)=(10+t)(3+2t)$ dengan panjang dalam meter dan waktu detik. Koefisien waktu pertama ialah 1 m/s dan kedua 2 m/s. Turunan luas

```math
A'(t)=1(3+2t)+2(10+t)=23+4t
```

memiliki satuan m²/s. Pada $t=2$ s, nilainya 31 m²/s. Jika kita mengganti satu sisi oleh parameter tetap, suku yang mendiferensialkan sisi tersebut menjadi nol. Menentukan variabel bebas adalah bagian dari perhitungan. Mengubah variabel bebas menjadi besaran lain yang juga berubah merupakan persoalan berbeda. Contohnya jika $u=y^2$ dan $z=y^6$, pada cabang yang relevan kita dapat menyusun $z=u^3$ sehingga $dz/du=3u^2=3y^4$. Ini dapat diperiksa dari $dz/dy=6y^5$ dan $du/dy=2y$ saat $y\ne0$, tetapi membagi kedua laju saat $y=0$ tidak sah. Teorema turunan fungsi invers nanti menjelaskan kondisi umum untuk metode tersebut.

## 5.1 A.6 Komposisi dan aturan rantai: pembuktian yang tidak membagi nol

Untuk fungsi $g:D\to E$ dan $f:E\to\mathbb R$, komposisi $f\circ g$ mengirim $x\mapsto f(g(x))$. *Composition* berasal dari Latin *componere*, menyusun bersama. Dalam praktik, domain efektifnya adalah titik $x$ pada domain $g$ yang hasil $g(x)$ berada pada domain $f$.

Dua operasi yang namanya mirip berbeda:

- Hasil kali: $(fg)(x)=f(x)g(x)$.
- Komposisi: $(f\circ g)(x)=f(g(x))$.

Aturan rantai menyatakan: jika $g$ terdiferensialkan di $a$, dan $f$ terdiferensialkan di $b=g(a)$, dengan komposisi terdefinisi di lingkungan yang diperlukan, maka

```math
(f\circ g)'(a)=f'(g(a))g'(a).
```

Perhatikan titik yang dipakai. Turunan luar dievaluasi di hasil dalam $b$, bukan selalu di $a$. Kondisi ini cukup menjamin hasil, bukan syarat perlu untuk setiap komposisi yang kebetulan terdiferensialkan.

### Usaha bukti yang tampak benar tetapi belum sah

Kita mungkin ingin menulis

```math
\frac{f(g(a+h))-f(g(a))}h
=\frac{f(g(a+h))-f(g(a))}{g(a+h)-g(a)}
\frac{g(a+h)-g(a)}h.
```

Identitas tersebut hanya sah jika $h\ne0$ dan $g(a+h)\ne g(a)$. Masalahnya, $g$ dapat konstan di sekitar $a$, atau dapat mengambil nilai $g(a)$ berkali-kali sedekat mungkin dengan $a$.

Contoh: $g(0)=0$ dan $g(x)=x^2\sin(1/x)$ untuk $x\ne0$. Kita sudah membuktikan $g'(0)=0$ melalui apit. Untuk $h_n=1/(n\pi)$, $g(h_n)=0=g(0)$. Jadi pembagi perubahan dalam nol pada masukan arbitrer dekat nol. Pembuktian yang memakai pembagian tanpa menangani keadaan ini tidak lengkap.

### Bukti lengkap dengan bantuan fungsi

Misal $b=g(a)$. Definisikan fungsi pembantu pada perubahan argumen luar $u$:

```math
\Phi(u)=
\begin{cases}
\dfrac{f(b+u)-f(b)}u,&u\ne0,\\
f'(b),&u=0.
\end{cases}
```

Karena $f$ terdiferensialkan di $b$, $\Phi(u)\to f'(b)$ saat $u\to0$. Dengan definisi $\Phi(0)=f'(b)$, fungsi pembantu kontinu di nol.

Di titik $u=0$, identitas berikut benar karena kedua sisi nol. Di $u\ne0$, identitas benar melalui perkalian biasa.

```math
f(b+u)-f(b)=u\Phi(u).
```

Sekarang pilih $u(h)=g(a+h)-g(a)$. Karena $g$ terdiferensialkan, ia kontinu; oleh sebab itu $u(h)\to0$. Secara eksplisit: untuk setiap $\varepsilon\gt 0$, kontinuitas $\Phi$ memberi $\eta\gt 0$ sehingga $|u|\lt \eta$ mengakibatkan $|\Phi(u)-f'(b)|\lt \varepsilon$, termasuk saat $u=0$. Kontinuitas $g$ lalu memberi $\delta\gt 0$ sehingga $|h|\lt \delta$ mengakibatkan $|u(h)|\lt \eta$.

Jadi $\Phi(u(h))\to f'(b)$. Untuk $h\ne0$ kita hanya perlu membagi dengan $h$:

```math
\frac{f(g(a+h))-f(g(a))}h
=\Phi(u(h))\,\frac{g(a+h)-g(a)}h.
```

Identitas ini sah juga ketika perubahan dalam nol! Mengambil limit kedua faktor memberikan

```math
(f\circ g)'(a)=f'(b)g'(a).
```

Itulah aturan rantai. Bukti menggunakan definisi turunan, kontinuitas akibat keterdiferensialan, serta teorema produk limit. Ia tidak memerlukan $\Delta g$ tak nol di setiap langkah.

## 5.1 A.7 Membaca komposisi secara bertingkat

Untuk $F(x)=(2x^2+1)^5$, pilih $u(x)=2x^2+1$ dan $p(u)=u^5$. Maka $F=p\circ u$. Dari aturan rantai,

```math
F'(x)=5(2x^2+1)^4\cdot4x=20x(2x^2+1)^4.
```

Satu faktor berasal dari operasi luar, satu faktor dari perubahan dalam.

Untuk $G(x)=1/(3x^2-2)^4$, pilih $u=3x^2-2$, fungsi luar $p(u)=u^{-4}$ dengan domain $u\ne0$. Domain asli $x\ne\pm\sqrt{2/3}$. Hasil

```math
G'(x)=-4(3x^2-2)^{-5}(6x)
=-\frac{24x}{(3x^2-2)^5}.
```

Tanpa domain, rumus ini belum menjadi deskripsi fungsi turunan yang lengkap.

### Akar bertingkat dan titik yang harus diuji

Untuk $H(x)=\sqrt{1+2x^2}$, bagian dalam selalu positif, sehingga

```math
H'(x)=\frac{1}{2\sqrt{1+2x^2}}4x
=\frac{2x}{\sqrt{1+2x^2}}
```

pada seluruh real.

Namun untuk $J(x)=\sqrt{x^4}$, fungsi sama dengan $x^2$ pada seluruh real (karena $x^2\ge0$). Aturan rantai memakai rumus turunan akar hanya ketika $x^4\gt 0$, jadi membuktikan $J'=2x$ untuk $x\ne0$. Di nol, hipotesis turunan luar gagal. Tetapi fungsi komposit tetap terdiferensialkan di sana melalui penyederhanaan $J=x^2$, dengan turunan nol. Tidak diterapkannya teorema bukan bukti bahwa kesimpulannya salah.

Sebaliknya, untuk $\sqrt{x^2}=|x|$, titik nol benar-benar tidak terdiferensialkan. Rumus yang dipakai di titik nonnol tidak boleh diberi nilai sembarang di nol untuk mengklaim turunan.

### Tiga lapisan atau lebih

Misalkan

```math
R(x)=\sqrt{1+(x^2-3)^4}.
```

Beri nama $u=x^2-3$, $v=1+u^4$, $w=\sqrt v$. Maka $v\ge1$, sehingga turunan luar selalu sah.

```math
\frac{du}{dx}=2x,\qquad
\frac{dv}{du}=4u^3,\qquad
\frac{dw}{dv}=\frac1{2\sqrt v}.
```

Gunakan aturan rantai dua kali:

```math
R'(x)=\frac{4x(x^2-3)^3}{\sqrt{1+(x^2-3)^4}}.
```

Cek di $x=0$: hasil 0 sesuai fakta fungsi genap yang terdiferensialkan. Cek semacam ini menemukan beberapa kesalahan, tetapi bukan pengganti bukti.

Gabungkan rantai dengan hasil kali. Jika

```math
Q(x)=x^2(1+x^3)^4,
```

maka

```math
Q'(x)=2x(1+x^3)^4+12x^4(1+x^3)^3.
```

Pada contoh hasil bagi $S(x)=\sqrt{1+x^2}/(2-x)$, domain $x\ne2$. Turunkan pembilang dengan rantai dan gunakan hasil bagi:

```math
S'(x)=\frac{\dfrac{x(2-x)}{\sqrt{1+x^2}}+\sqrt{1+x^2}}{(2-x)^2}
=\frac{2x+1}{\sqrt{1+x^2}(2-x)^2}.
```

Urutan penyederhanaan tidak boleh menghapus pengecualian $x=2$.

### Komposisi dan trigonometri

Spivak menggunakan turunan sinus dan kosinus sebagai asumsi sementara pada bab aturan diferensiasi, lalu membuktikannya di bab trigonometri. Kita mengikuti pemisahan yang jujur: karena limit $\sin h/h$ dan $(\cos h-1)/h$ telah dipelajari, identitas penjumlahan sudut memberi langsung turunan sinus $\cos a$ dan kosinus $-\sin a$ melalui kuosien di titik $a$.

Untuk kosinus, misalnya

```math
\frac{\cos(a+h)-\cos a}{h}
=\cos a\frac{\cos h-1}{h}-\sin a\frac{\sin h}{h}
\longrightarrow-\sin a.
```

Dengan dua hasil dasar yang sah, kita dapat berlatih rantai berikut:

```math
\begin{aligned}
[\sin(x^2)]'&=2x\cos(x^2),\\
[(\sin x)^2]'&=2\sin x\cos x,\\
[\sin(\cos(x^3))]'&=-3x^2\sin(x^3)\cos(\cos(x^3)).
\end{aligned}
```

Turunan fungsi trigonometri lainnya, invers trigonometri, eksponensial dan logaritma mendapatkan pembahasan sistematis tersendiri dalam CI06. Contoh ini memakai radian, dan hanya aturan yang telah dibuktikan.

## 5.1 A.8 Notasi Leibniz, evaluasi titik, dan parameter

Jika $z=f(y)$ dan $y=g(x)$, penulisan Leibniz yang lazim adalah

```math
\frac{dz}{dx}=\frac{dz}{dy}\frac{dy}{dx}.
```

Notasi itu ringkas, tetapi maknanya harus dibaca tepat: $dz/dx$ di kiri adalah turunan fungsi komposit terhadap $x$; $dz/dy$ di kanan adalah turunan fungsi luar terhadap argumen $y$, dinilai pada $y=g(x)$.

Penulisan lengkapnya adalah

```math
\frac{d}{dx}f(g(x))=
\left.\frac{df(y)}{dy}\right|_{y=g(x)}\,g'(x).
```

Tidak ada pencoretan bebas simbol $dy$ yang berfungsi sebagai pembuktian. Bukti aturan rantai telah menunjukkan penanganan perubahan dalam nol. Secara historis Thompson memakai perubahan sangat kecil untuk menuntun intuisi; pendekatan modern kita mengganti pengabaian suku kecil dengan argumen limit yang lengkap.

**Evaluasi versus diferensiasi.** Untuk $f(u)=u^4$ dan $g(x)=x^2+1$,

```math
f'(g(x))=4(x^2+1)^3,
\qquad (f\circ g)'(x)=8x(x^2+1)^3.
```

Di $x=2$, keduanya masing-masing $500$ dan $2000$. Jangan menganggap $f'(g(x))$ sudah memuat perubahan $g$.

Jika $f'(3)=4$, $g(2)=3$, $g'(2)=-5$, dan kedua fungsi memenuhi syarat keterdiferensialan pada titik terkait, maka $(f\circ g)'(2)=-20$. Kita tidak memerlukan formula global fungsi. Sebaliknya $f'(2)$ tidak membantu jika argumen fungsi luar adalah 3.

Jika $f(x)=x^2$, $f'(f(x))=2x^2$, $(f\circ f)'(x)=4x^3$, dan $f(f'(x))=4x^2$. Ketiga ekspresi ini berbeda.

### Parameter tetap dan argumen yang berubah

Untuk keluarga $F_c(x)=f(cx)$, $c$ dianggap tetap. Aturan rantai memberi $F_c'(x)=cf'(cx)$. Akan tetapi jika parameter dipilih sebagai fungsi $c=x$ **sebelum** menurunkan, fungsi baru adalah $H(x)=f(x^2)$, sehingga $H'(x)=2xf'(x^2)$.

Menyetel $c=x$ setelah menghitung $F_c'$ memberikan $xf'(x^2)$, bukan turunan $H$. Operasi menetapkan parameter berubah tidak selalu bertukar dengan diferensiasi.

### Perubahan laju berlapis

Misalkan indeks produksi $P(u)=u^3$ dan input $u(t)=2t+1$. Di $t=2$, $u=5$, laju $P'(5)=75$ satuan keluaran per satuan input, dan $u'(2)=2$ satuan input per detik. Aturan rantai memberi laju keluaran $150$ satuan keluaran per detik.

Contoh berbeda: jika radius suatu cakram $r(t)=1+t^2$ cm, luasnya $A(t)=\pi r(t)^2$. Maka $A'(t)=2\pi r(t)r'(t)=4\pi t(1+t^2)$ cm²/s. Pada $t=2$, laju luas $40\pi$ cm²/s. Teorema menyatakan hubungan antarlaju; kita tidak mengasumsikan radius meningkat konstan.

## 5.1 A.9 Kesimpulan epistemologis

Definisi turunan adalah landasan. Aturan jumlah, skalar, produk, resiprokal, hasil bagi, dan rantai adalah teorema yang telah dibuktikan dari definisi serta aturan limit. Rumus eksponen umum, aturan yang lebih lanjut dan aplikasi fisik memerlukan pembuktian atau asumsi masing-masing.

Untuk menggunakan aturan dengan selamat, tanyakan:

1. Apa domain fungsi asal, dan di mana titik yang diperiksa?
2. Operasi terluar apa: jumlah, produk, bagi, atau komposisi?
3. Apakah hipotesis aturan terpenuhi pada titik tersebut?
4. Apakah konstanta benar-benar tetap terhadap variabel?
5. Jika rumus tidak berlaku di suatu titik, dapatkah definisi atau penyederhanaan asli memberikan jawaban?

## 5.1 A.10 Latihan bertingkat

Gunakan metode yang telah dibuktikan; untuk titik khusus dengan hipotesis gagal, uji kuosien perubahan atau jelaskan bahwa domain melarangnya. Semua sudut dalam radian.

### A — linearitas

1. Cari turunan $5x^6-2x^3+4x-8$.
2. Bila f'(2)=7 dan g'(2)=−3, cari $(4f-2g)'(2)$.
3. Buktikan bahwa turunan $f(x)+C$ sama dengan turunan f pada titik yang sah.
4. Apakah f dan g perlu terdiferensialkan bila jumlahnya terdiferensialkan?
5. Jika f dan f+g terdiferensialkan di 4, dengan f'(4)=2 dan (f+g)'(4)=8, temukan g'(4).
6. Jika $f$ tidak terdiferensialkan di 0 tetapi didefinisikan pada seluruh real, dapatkah $0f$ terdiferensialkan di 0?

### B — hasil kali

7. Turunkan $(x^2+4)(2x-3)$ dengan dua metode.
8. Turunkan $(x^3-1)(x^2+5)$.
9. Untuk $F(x)=(x-3)(x^2+2)(x+1)$, cari F'(3) tanpa ekspansi.
10. Turunkan $(x+1)^2(x-4)$ menggunakan tiga faktor.
11. Jika f(1)=2, g(1)=−5, f'(1)=3, g'(1)=4, cari (fg)'(1).
12. Buktikan aturan hasil kali dari tiga fungsi menggunakan aturan dua faktor.
13. Untuk $f(x)=x|x|$, hitung f'(0). Mengapa aturan hasil kali bukan alasan langsung di titik ini?
14. Persegi panjang memiliki sisi $2+3t$ dan $5-t$ meter. Dalam $0\le t\lt 5$, hitung laju luas pada t=1.

### C — resiprokal, hasil bagi, dan pangkat

15. Turunkan $1/(4x+3)$ dan tentukan domain turunan.
16. Jika g(0)=−2 dan g'(0)=6, hitung turunan resiprokal di 0.
17. Turunkan $(3x+2)/(5x-1)$.
18. Turunkan $(x^2+2)/(x^2-5)$.
19. Untuk $H(x)=(x^2-4)/(x-2)$ apakah H'(2)=1?
20. Jika $(fg)'(1)=9$, f(1)=3, g(1)=4, f'(1)=−1, dan fg serta f terdiferensialkan, temukan g'(1).
21. Mengapa asumsi g(a)≠0 ditambah keterdiferensialan g menjamin resiprokal terdefinisi di sekitar a?
22. Turunkan $x^{-5}$ dan $x^0$ sebagai fungsi polinom konstan.
23. Turunkan $(x^5+2x^3-1)/x^3$ tanpa aturan hasil bagi.
24. Turunkan $(x+3)/(x+1)$ dengan pembagian dan cek hasil bagi.

### D — komposisi bertingkat

25. Turunkan $(3x-2)^7$.
26. Turunkan $(x^2-4)^{-3}$ beserta domainnya.
27. Turunkan $\sqrt{4x^2+9}$.
28. Turunkan $\sqrt{x-4}$ dan tinjau x=4.
29. Hitung turunan $\sqrt{x^8}$ pada semua titik yang sah.
30. Turunkan $\sqrt{1+(2x-1)^6}$.
31. Turunkan $(1+(x^2+1)^3)^4$ dengan tiga lapisan.
32. Jika $F(x)=(2x+3)^4(x^2-1)$, cari F'(1).
33. Turunkan $\sqrt{4+x^2}/(x+1)$ dan catat domain.
34. Turunkan $1/\sqrt{9-x^2}$ pada domainnya.
35. Jika $P(u)=u^3-2u$ dan $u(t)=t^2+4$, cari turunan komposit pada t=1.
36. $y=(3+t)^{-2}$, $t=1/x$. Temukan dy/dx dan domain asli.
37. $z=\sqrt{1+y^2}$, $y=u^2$, $u=2x-1$. Hitung dz/dx.

### E — evaluasi rantai dan aplikasi awal

38. Turunkan $\sin(4x+x^2)$.
39. Turunkan $(\cos x)^3$.
40. Turunkan $\sin(\sin(3x))$.
41. Turunkan $\cos(1/x)$ beserta domain.
42. Turunkan $\sin x/(x^2+2)$.
43. Turunkan $\sin^2(2x+1)$.
44. Jika f'(−1)=2, g(4)=−1 dan g'(4)=−3, cari $(f\circ g)'(4)$.
45. Untuk $f(x)=x^3$, bandingkan $f'(f(x))$ dan $(f\circ f)'(x)$.
46. Untuk $F_c(x)=f(cx)$, jelaskan perbedaan turunan F_c dengan c konstan kemudian c=x, dan turunan $H(x)=f(x^2)$.
47. Buktikan kasus aturan rantai ketika g konstan di sekitar a.
48. Berikan fungsi dalam nonkonstan, terdiferensialkan di nol, tetapi $g(h)=g(0)$ untuk tak hingga masukan h dekat nol.
49. Mengapa fungsi pembantu aturan rantai harus didefinisikan saat perubahan dalam nol?
50. Luas lingkaran $A(t)=\pi r(t)^2$, $r(t)=2+3t$ cm. Cari laju luas saat t=1 s.
51. Pada $t=2$ s, sisi kubus 4 cm dan berubah sebesar 0,5 cm/s. Berapa laju volume pada saat itu?
52. Jika $y=f(u)$, $u=g(t)$, jelaskan mengapa $dy/du$ pada $u=g(t)$ bukan fungsi komposisi itu sendiri.

## 5.1 A.11 Solusi latihan

1. $30x^5-6x^2+4$, seluruh real.
2. $4(7)-2(-3)=34$.
3. Selisih kuosien membatalkan C; hasil identik dengan kuosien f.
4. Tidak. Ambil $f=|x|,g=-|x|$ di 0; jumlah nol, keduanya gagal.
5. $g=(f+g)-f$ terdiferensialkan; hasil 6.
6. Ya, $0f$ fungsi nol; turunannya nol dari definisi, bukan hasil operasi nol dengan turunan yang tidak ada.
7. Produk: $2x(2x-3)+2(x^2+4)=6x^2-6x+8$. Ekspansi $2x^3-3x^2+8x-12$ memberi hasil sama.
8. $3x^2(x^2+5)+2x(x^3-1)=5x^4+15x^2-2x$.
9. Hanya suku yang menurunkan faktor pertama tersisa: $(9+2)(4)=44$.
10. $2(x+1)(x-4)+(x+1)^2=(x+1)(3x-7)$.
11. $3(-5)+2(4)=-7$.
12. $(fgk)'=(fg)'k+fgk'=f'gk+fg'k+fgk'$.
13. Kuosien $h|h|/h=|h|\to0$. Faktor $|x|$ tidak terdiferensialkan di nol.
14. $3(5-t)-(2+3t)=13-6t$, sehingga 7 m²/s di 1 s.
15. $-4/(4x+3)^2$ untuk $x\ne-3/4$.
16. $-6/(-2)^2=-3/2$.
17. $[3(5x-1)-5(3x+2)]/(5x-1)^2=-13/(5x-1)^2$, x≠1/5.
18. $-14x/(x^2-5)^2$ pada $x\ne\pm\sqrt5$.
19. Tidak, H belum terdefinisi di 2. Turunan pada domain x≠2 adalah 1.
20. f(1) tidak nol, jadi g=(fg)/f terdiferensialkan. $9=-4+3g'(1)$ memberi $13/3$.
21. Kontinuitas memberi $|g(a+h)-g(a)|\lt |g(a)|/2$, sehingga $|g(a+h)|\gt |g(a)|/2$.
22. $-5x^{-6}$ untuk x≠0; fungsi konstan $x^0=1$ menurut konvensi polinom memiliki turunan nol pada seluruh real.
23. Pada x≠0 bentuknya $x^2+2-x^{-3}$, sehingga $2x+3x^{-4}$.
24. $1+2/(x+1)$ turunannya $-2/(x+1)^2$. Aturan hasil bagi memberi hasil sama; x≠−1.
25. $21(3x-2)^6$.
26. $-6x/(x^2-4)^4$, x≠±2.
27. $4x/\sqrt{4x^2+9}$, seluruh real.
28. $1/(2\sqrt{x-4})$ pada x&gt;4. Di 4, kuosien kanan $1/\sqrt h$ tidak berhingga.
29. Fungsi sama $x^4$, turunannya $4x^3$ di seluruh real, termasuk 0; aturan rantai akar hanya langsung untuk x≠0.
30. $6(2x-1)^5/\sqrt{1+(2x-1)^6}$, seluruh real.
31. $24x(x^2+1)^2[1+(x^2+1)^3]^3$.
32. Suku yang menurunkan faktor pertama mengandung faktor kedua nol; hasil $5^4\cdot2=1250$.
33. $[x(x+1)-(4+x^2)]/[\sqrt{4+x^2}(x+1)^2]=(x-4)/[\sqrt{4+x^2}(x+1)^2]$, x≠−1.
34. $x/(9-x^2)^{3/2}$ untuk −3&lt;x&lt;3. Akar positif karena penyebut tak nol.
35. u=5, P'(5)=73, u'=2; hasil 146.
36. $(-2)(3+1/x)^{-3}(-1/x^2)=2/[x^2(3+1/x)^3]$, x≠0,−1/3.
37. $[y/\sqrt{1+y^2}](2u)(2)=4(2x-1)^3/\sqrt{1+(2x-1)^4}$.
38. $(4+2x)\cos(4x+x^2)$.
39. $-3\cos^2x\sin x$.
40. $3\cos(\sin(3x))\cos(3x)$.
41. $\sin(1/x)/x^2$ pada x≠0.
42. $[(x^2+2)\cos x-2x\sin x]/(x^2+2)^2$.
43. $4\sin(2x+1)\cos(2x+1)$.
44. $2(-3)=-6$.
45. $f'(f(x))=3x^6$; komposisi $x^9$ turunannya $9x^8$.
46. Yang pertama $xf'(x^2)$, yang kedua $2xf'(x^2)$. Menyetel parameter sebelum diferensiasi membuatnya ikut berubah.
47. Komposisi f(g(x)) konstan, sehingga turunannya nol. Jika f terdiferensialkan pada nilai konstan, produk sisi kanan juga nol karena g'(a)=0.
48. $g(x)=x^2\sin(3/x)$ bila nonnol, $g(0)=0$. Apit memberi g'(0)=0; $h=3/(n\pi)$ memberi g(h)=0.
49. Agar identitas $f(b+u)-f(b)=u\Phi(u)$ dan limit $\Phi(u(h))$ berlaku juga pada masukan dengan u(h)=0; tanpa itu kuosien pembantu tidak terdefinisi pada masukan tersebut.
50. r=5 cm, r'=3 cm/s, $A'=2\pi(5)(3)=30\pi$ cm²/s.
51. $V'=3s^2s'=3\cdot16\cdot0{,}5=24$ cm³/s.
52. $dy/du$ menurunkan f terhadap argumen u dan mengevaluasi di g(t). $dy/dt$ mengukur perubahan komposit per t dan juga mengandung faktor g'(t).

## 5.1 A.12 Evaluasi penguasaan

1. Buktikan aturan hasil kali langsung dari kuosien, dan tunjukkan letak penggunaan kontinuitas.
2. Hitung turunan $(2x^2-1)(x^3+2)$ dengan hasil kali dan ekspansi.
3. Hitung turunan $(5x^2+3)/(x^2-1)$ beserta domain asal.
4. Turunkan $(x^4-x^2)/(x^2)$ dan jawab apakah turunan ada di 0.
5. Turunkan $\sqrt{1+(3x^2-1)^4}$.
6. Turunkan $x^3(2-x)^{-2}$, dan tentukan domain.
7. Buktikan aturan rantai dengan membantu mengatasi perubahan dalam nol.
8. Untuk $f(u)=u^5$ dan $g(x)=x^2+2$, hitung $f'(g(1))$ dan $(f\circ g)'(1)$.
9. Hitung turunan $\cos(\sin(2x^2))$ dengan langkah bertingkat.
10. Jika $g(x)=\sqrt{x^2}$ dan $h(x)=\sqrt{x^4}$, bandingkan keterdiferensialan di 0. Apakah kegagalan hipotesis rantai menyelesaikan pertanyaan?

## 5.1 A.13 Kunci evaluasi

1. Pisahkan pembilang menjadi $[f(a+h)-f(a)]g(a+h)+f(a)[g(a+h)-g(a)]$. Bagi dengan h. Kontinuitas g dari keterdiferensialan memastikan $g(a+h)\to g(a)$. Produk kuosien memberi $f'g+fg'$.
2. Produk $4x(x^3+2)+3x^2(2x^2-1)=10x^4-3x^2+8x$. Ekspansi $2x^5-x^3+4x^2-2$ memberi hasil sama.
3. $[10x(x^2-1)-2x(5x^2+3)]/(x^2-1)^2=-16x/(x^2-1)^2$ untuk x≠±1.
4. Sederhanakan menjadi x²−1 pada x≠0, turunan 2x pada domain itu. Tidak ada turunan di 0 karena fungsi asal belum didefinisikan.
5. $12x(3x^2-1)^3/\sqrt{1+(3x^2-1)^4}$; domain seluruh real.
6. $3x^2/(2-x)^2+2x^3/(2-x)^3=x^2(6-x)/(2-x)^3$, x≠2.
7. Definisikan $\Phi(u)=[f(b+u)-f(b)]/u$ jika u≠0, $\Phi(0)=f'(b)$. Dari definisi turunan $\Phi$ kontinu di 0. $u(h)=g(a+h)-g(a)\to0$. Identitas kuosien komposit $\Phi(u(h))u(h)/h$ berlaku juga saat u(h)=0 karena kedua sisi nol. Limitnya $f'(g(a))g'(a)$.
8. g(1)=3, f'(3)=5·81=405; g'(1)=2, jadi turunan komposit 810.
9. u=2x², v=sin u, w=cos v; u'=4x, dv/du=cos u, dw/dv=−sin v. Hasil $-4x\cos(2x^2)\sin(\sin(2x^2))$.
10. g=|x|, kuosien sisi ±1, gagal. h=x², kuosien h kecil menuju nol, turunannya 0. Pada keduanya turunan luar akar di 0 gagal, tetapi hanya g yang gagal diturunkan; periksa fungsi asli.

Targetkan 8/10 termasuk bukti hasil kali, aturan rantai ketika perubahan dalam nol, dan audit domain. Jika belum dapat menjelaskan tiga hal itu, ulangi A.3, A.4 dan A.6. Penulisan naskah lengkap tidak menjamin penguasaan pembaca.

## 5.1 A.14 Kredit dan batas materi

- R4: Michael Spivak, *Calculus*, edisi keempat (2008), Chapter 10, pp. 168–187, dibaca: dasar aturan diferensiasi, produk, kuosien, induksi pangkat, produk banyak faktor, bukti rantai melalui fungsi pembantu, latihan bertingkat, domain, dan notasi Leibniz. Bagian ini mengambil ruang lingkup CI05.01–07. Turunan tingkat tinggi, keteraturan osilatif, pembatalan lanjutan, akar berulang, pengayaan Schwarzian, konstruksi antiturunan dan asesmen seluruh bab dilanjutkan pada unit tersendiri, bukan diklaim tertutup oleh bagian ini.
- R3: Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Chapters V–VI, pp. 59–78, dan Chapter IX, pp. 94–102, dibaca langsung: konstanta, hasil kali/bagi, strategi penggantian variabel, komposisi beberapa tingkat dan praktik. Penurunan melalui suku sangat kecil ditafsirkan dengan limit sah, bukan pembuangan suku berhingga; metode eksponen rasional umum dan latihan log/trig lanjut diperdalam setelah dasar terkait tersedia.
- R7: Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), VIII §3 pp. 427–433, audit halaman lengkap tim penulis (OCR): hasil kali/bagi, komposisi, aturan turunan. §4 pp. 433–436 dipakai sebagai jembatan konseptual notasi diferensial dan bagian linear perubahan, dengan audit halaman tim. Bukti rantai menangani secara eksplisit perubahan dalam nol, agar pembagian oleh nol tidak terselubung. Materi rumus berulang, invers trig, eksponen rasional, refleksi/refraksi ditempatkan pada unit berikutnya yang sesuai. Seluruh rumus, narasi, contoh, dan latihan di bagian ini disusun ulang secara orisinal.
