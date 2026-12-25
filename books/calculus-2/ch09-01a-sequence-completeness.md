# Bab 9.1 A — Barisan, subbarisan, dan kelengkapan bilangan real

Kita akan mempelajari suatu proses yang dapat diteruskan tanpa batas. Bukan berarti ada suku bernomor tak hingga; setiap suku selalu mempunyai indeks bilangan asli. Pertanyaannya ialah apakah suku-suku pada indeks yang makin besar akhirnya semakin dekat dengan suatu bilangan tertentu.

Gagasan ini menjadi landasan deret tak hingga, metode pendekatan, dan analisis matematis. Dalam bagian ini kita hanya mempelajari barisan terlebih dahulu, bukan menjumlahkan suku-sukunya.

**Prasyarat:** bilangan real, pertidaksamaan, nilai absolut, sifat supremum dan infimum dari Precalculus, limit fungsi dengan $\varepsilon$–$\delta$, dan kontinuitas.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 11 hlm. 243–260 (barisan hlm. 244–246 dan jembatan deret pada hlm. 247–260). R4, Michael Spivak, *Calculus*, Bab 22 hlm. 452–470, terutama definisi dan teorema hlm. 452–460, soal 1–4,11,19,28,30–31. Semua contoh dan latihan di bawah disusun sendiri. Keluarga limit khusus, iterasi, limsup/liminf, dan deret akan dibahas lebih lanjut; materi sumber tersebut tidak disamakan dengan penguasaan bagian ini.

## CII09.01 — Apa yang dimaksud dengan limit barisan?

### Barisan sebagai fungsi

*Sequence* berkaitan dengan Latin *sequi*, mengikuti. Barisan adalah urutan nilai dengan aturan penempatan indeks. Definisi matematis:

```math
a:\mathbb N\longrightarrow\mathbb R,\qquad
n\longmapsto a_n.
```

Di sini $\mathbb N=\{1,2,3,\ldots\}$; kita dapat memilih indeks mulai nol jika dinyatakan. Simbol $(a_n)$ merujuk pada seluruh barisan, sedangkan $a_n$ adalah suku berindeks $n$.

Barisan bukan sekadar himpunan. Barisan $1,2,1,2,\ldots$ menyimpan urutan dan pengulangan. Himpunan nilai $\{1,2\}$ tidak menyimpan informasi tersebut.

Barisan dapat didefinisikan langsung, misalnya $a_n=2+(-1)^n/n$, atau secara rekursif dengan suku awal dan aturan $a_{n+1}=F(a_n)$. Memberi beberapa suku awal saja tidak menentukan seluruh barisan secara unik; diperlukan aturan tambahan.

### Definisi epsilon–N

Huruf Yunani $\varepsilon$ (epsilon) dipakai untuk menyatakan toleransi positif. $N$ adalah indeks ambang. Kita menulis $a_n\to L$ jika

```math
\forall\varepsilon\gt 0\ \exists N\in\mathbb N\
\forall n\ge N:\quad |a_n-L|\lt \varepsilon.
```

Terjemahkan urutan kuantor satu per satu:

1. Orang lain memilih toleransi positif sekecil apa pun.
2. Kita harus dapat memilih satu indeks $N$, boleh bergantung pada toleransi.
3. Semua suku mulai indeks tersebut harus berada dalam jarak kurang dari toleransi terhadap $L$.
4. Tidak cukup menemukan satu suku yang dekat, atau sangat banyak suku yang dekat.

Inilah epistemologi definisi: kata "mendekat" menjadi klaim yang dapat diuji dengan pertidaksamaan, bukan sekadar gambar yang tampak menuju suatu nilai.

Dengan notasi $\lim_{n\to\infty}a_n=L$, simbol $\infty$ tidak menjadi indeks baru. Ia menyatakan proses yang melewati setiap ambang berhingga.

### Pembuktian pertama

Buktikan $a_n=3+2/n$ menuju 3.

```math
|a_n-3|=\frac2n.
```

Untuk $\varepsilon\gt 0$, cukup memilih $N\gt 2/\varepsilon$, misalnya $N=\lfloor2/\varepsilon\rfloor+1$. Bagi $n\ge N$, berlaku $2/n\le2/N\lt \varepsilon$.

Penting bahwa $N$ tidak harus satu pilihan optimal. Ambang yang lebih besar tetap sah.

Contoh lain:

```math
b_n=\frac{5n+1}{2n+3}
\quad\Longrightarrow\quad
\left|b_n-\frac52\right|=\frac{13}{4n+6}\le\frac{13}{4n}.
```

Pilih $N\gt 13/(4\varepsilon)$. Dengan demikian limitnya $5/2$.

### Negasi definisi

Barisan gagal menuju nilai yang diusulkan $L$ apabila

```math
\exists\varepsilon_0\gt 0\ \forall N\in\mathbb N\
\exists n\ge N:\quad |a_n-L|\ge\varepsilon_0.
```

Perhatikan perubahan kuantor. Untuk membuktikan tidak ada limit real sama sekali, negasi ini harus berlaku bagi setiap calon $L$ atau gunakan kriteria lain seperti dua subbarisan dengan limit berbeda.

Misalnya $(-1)^n$ tidak memiliki limit: setidaknya salah satu dari jarak $|1-L|,|-1-L|$ paling sedikit 1, dan nilai yang bersangkutan muncul tak berhingga kali.

### Limit unik

Andaikan $a_n$ menuju $L$ dan $M$, dengan $L\ne M$. Pilih $\varepsilon=|L-M|/3$. Untuk $n$ cukup besar, berlaku kedua pertidaksamaan

```math
|a_n-L|\lt \varepsilon,\qquad |a_n-M|\lt \varepsilon.
```

Tetapi ketaksamaan segitiga memberi

```math
|L-M|\le|L-a_n|+|a_n-M|\lt 2|L-M|/3,
```

kontradiksi. Jadi limit real berhingga, jika ada, unik.

### Boundedness: konvergen pasti terbatas

*Bounded* berarti dibatasi. Barisan terbatas jika ada $K$ sehingga $|a_n|\le K$ untuk semua $n$. Barisan terbatas di atas atau di bawah adalah dua kondisi satu sisi yang berbeda.

Jika $a_n\to L$, ambil toleransi satu. Mulai suatu $N$, $|a_n|\le|L|+1$. Suku-suku sebelumnya berjumlah berhingga; ambil maksimum nilai absolutnya bersama $|L|+1$. Maka semua suku terbatas.

Kebalikannya salah: $(-1)^n$ terbatas tetapi tidak konvergen.

Mengubah, menghapus atau menambahkan suku dalam jumlah berhingga hanya pada bagian awal tidak mengubah konvergensi dan limit. Definisi mengendalikan ekor, sehingga ambang boleh dinaikkan melewati bagian yang berubah.

Jika $a_n\to0$ dan setidaknya satu suku $a_k\gt 0$, ada maksimum nyata dari himpunan seluruh nilai $a_n$. Pilih $N$ setelah $k$ sehingga $|a_n|\lt a_k/2$ bagi $n\ge N$. Maksimum dari sejumlah suku pertama sampai $N-1$ tidak dapat dilebihi oleh ekor. Ini contoh penerapan batas ekor dari R4 soal 11.

## CII09.01 (lanjutan) — Hukum limit dan hubungan barisan–fungsi

### Penjumlahan, perkalian, pembagian

Andaikan $a_n\to A$ dan $b_n\to B$.

Untuk jumlah, gunakan

```math
|(a_n+b_n)-(A+B)|\le |a_n-A|+|b_n-B|.
```

Pilih ambang yang membuat masing-masing jarak kurang dari $\varepsilon/2$.

Untuk perkalian, kita memerlukan boundedness, bukan mengalikan dua limit seperti simbol bebas.

```math
|a_nb_n-AB|
=|a_n(b_n-B)+B(a_n-A)|
\le K|b_n-B|+|B||a_n-A|,
```

dengan $K$ batas untuk $|a_n|$. Pilih, misalnya, kedua jarak kurang dari $\varepsilon/[2(K+|B|+1)]$. Batas ruas kanan lebih kecil dari $\varepsilon$.

Untuk rasio, perlukan $B\ne0$. Karena $b_n\to B$, ekor $|b_n-B|\lt |B|/2$, sehingga $|b_n|\gt |B|/2$ dan penyebut tidak nol untuk indeks cukup besar.

```math
\left|\frac1{b_n}-\frac1B\right|
=\frac{|b_n-B|}{|b_n||B|}
\le\frac{2|b_n-B|}{|B|^2}.
```

Maka $1/b_n\to1/B$, dan hukum perkalian memberi $a_n/b_n\to A/B$. Jika penyebut nol pada beberapa indeks awal, definisikan rasio hanya pada ekor yang sah atau tentukan nilai awal terpisah. Jangan menganggap suatu ekspresi yang belum terdefinisi otomatis barisan lengkap.

Dari hukum jumlah dan perkalian, perkalian konstanta, selisih, dan polinom juga mengikuti.

Jika kedua limit penyebut dan pembilang nol, formula rasio tidak memberi keputusan. Contoh $(1/n)/(1/n)=1$, tetapi $(1/n^2)/(1/n)=1/n\to0$. Bentuk $0/0$ adalah ketidakpastian, bukan hasil nol.

### Urutan dan squeeze

Jika $a_n\le b_n$ untuk semua $n$ cukup besar dan kedua barisan konvergen, maka $A\le B$. Andaikan $A\gt B$. Dengan toleransi $(A-B)/3$, ekor $a_n$ berada di atas ekor $b_n$, kontradiksi.

Jika $u_n\le a_n\le v_n$ pada ekor, dan $u_n,v_n$ keduanya menuju $L$, maka $a_n\to L$. Ini teorema apit, karena kedua pembanding berada di dalam interval $(L-\varepsilon,L+\varepsilon)$ pada ekor.

Contohnya $a_n=\sin(n^2)/\sqrt n$. Karena $|\sin(n^2)|\le1$,

```math
-\frac1{\sqrt n}\le a_n\le\frac1{\sqrt n},
```

kedua pembanding menuju nol. Maka $a_n\to0$ walaupun pembilang berosilasi.

### Kontinuitas sebagai pemindah limit

Jika $a_n\to A$, semua $a_n$ pada domain $f$, dan $f$ kontinu di $A$, maka $f(a_n)\to f(A)$. Definisi kontinuitas memberi $\delta$ untuk setiap $\varepsilon$; definisi limit barisan memastikan ekor memenuhi $|a_n-A|\lt \delta$.

Contoh:

```math
\lim_{n\to\infty}\cos\frac{2n-1}{3n+2}=\cos\frac23.
```

Rasio di dalam kosinus menuju $2/3$, kosinus kontinu. Demikian pula akar positif kontinu pada domainnya. Tidak perlu membuktikan ulang setiap limit fungsi dengan epsilon–N.

Namun jika $f$ tidak kontinu di $A$, klaim tersebut belum tentu benar. Contoh $f(0)=1$ dan $f(x)=0$ untuk $x\ne0$, dengan $a_n=1/n\to0$. Nilai $f(a_n)$ semuanya nol, bukan $f(0)=1$.

### Kriteria barisan untuk limit fungsi

Di Kalkulus I kita membuktikan definisi $\varepsilon$–$\delta$. Kini kita memperoleh karakterisasi setara. Misalkan $c$ titik akumulasi domain $D$ fungsi $f$, yaitu terdapat titik domain berbeda dari $c$ yang mendekati $c$. Maka

```math
\lim_{x\to c,\ x\in D}f(x)=L
```

jika dan hanya jika untuk **setiap** barisan $(x_n)$ dengan $x_n\in D\setminus\{c\}$ dan $x_n\to c$, berlaku $f(x_n)\to L$.

Bukti arah maju: dari definisi limit fungsi, pilih $\delta$ untuk $\varepsilon$. Ekor barisan memenuhi $0\lt |x_n-c|\lt \delta$, sehingga nilai fungsi memenuhi toleransi.

Bukti arah balik: andaikan limit fungsi bukan $L$. Negasi memberi $\varepsilon_0\gt 0$ sehingga untuk setiap $\delta\gt 0$ ada titik domain $x$ dengan $0\lt |x-c|\lt \delta$ namun $|f(x)-L|\ge\varepsilon_0$. Pilih $\delta=1/n$ dan satu titik demikian untuk tiap $n$. Barisan yang terbentuk menuju $c$, tetapi $f(x_n)$ tidak menuju $L$. Kontradiksi.

Dua lintasan dengan hasil berbeda cukup untuk membantah limit fungsi. Sebagai contoh, untuk $f(x)=\sin(1/x)$ di $x\ne0$, ambil

```math
x_n=\frac1{\pi/2+2\pi n},\qquad
y_n=\frac1{3\pi/2+2\pi n}.
```

Kedua barisan menuju nol, tetapi nilai fungsi masing-masing tetap 1 dan $-1$. Jadi limit tidak ada.

Sebaliknya, memeriksa satu atau beberapa barisan saja tidak membuktikan keberadaan limit. Kuantor "setiap" adalah syarat penting. Misalnya $f(x)=1$ jika $x$ rasional dan nol jika irasional, nilai pada barisan rasional saja tidak menggambarkan perilaku seluruh domain.

Versi limit $x\to+\infty$ memakai barisan $x_n\to+\infty$: bukti negasi memilih $x_n\gt n$ bila limit fungsi gagal. Versi satu sisi membatasi barisan ke sisi yang sesuai.

### Catatan tentang divergensi

Kita membedakan tiga kasus:

- Limit real berhingga ada: konvergen.
- $a_n\to+\infty$ berarti untuk setiap $M\in\mathbb R$ semua suku ekor lebih dari $M$; ini divergensi ke positif tak hingga, bukan konvergensi real.
- $a_n\to-\infty$ berarti pada ekor semua suku lebih kecil dari setiap batas real yang dipilih; osilasi tanpa limit tunggal adalah jenis divergensi lainnya.

Barisan $(-1)^n n$ tidak menuju salah satu tak hingga tersebut: ia tidak terbatas dua sisi, tetapi terus berganti tanda.

## CII09.02 — Barisan monoton, subbarisan dan teorema puncak

### Monoton dan kelengkapan real

*Monoton* berasal dari akar Yunani yang berkaitan dengan satu nada. Di matematika, barisan monoton bergerak satu arah dalam urutan, termasuk kemungkinan mendatar.

Tak menurun berarti $a_n\le a_{n+1}$; tak meningkat berarti $a_n\ge a_{n+1}$. Naik atau turun ketat memakai pertidaksamaan ketat.

Teorema konvergensi monoton: barisan tak menurun yang terbatas di atas konvergen. Buktinya menggunakan supremum, sifat kelengkapan bilangan real yang telah dipelajari.

Misalkan $S=\{a_n:n\in\mathbb N\}$ tak kosong dan terbatas atas, maka $L=\sup S$ ada sebagai bilangan real. Untuk $\varepsilon\gt 0$, $L-\varepsilon$ bukan batas atas, sehingga terdapat $N$ dengan $a_N\gt L-\varepsilon$. Karena barisan tak menurun, bagi semua $n\ge N$,

```math
L-\varepsilon\lt a_N\le a_n\le L.
```

Jadi $a_n\to L$. Untuk barisan tak meningkat dan terbatas bawah, gunakan infimum dengan bukti searah, atau terapkan hasil tadi kepada $-a_n$.

Perhatikan arah keterbatasan yang diperlukan. Barisan $n$ tak menurun dan terbatas bawah, tetapi tidak konvergen. Jika barisan tak menurun tidak terbatas atas, definisi langsung memberi $a_n\to+\infty$.

### Contoh tanpa rumus limit di awal

Ambil $a_1=1$ dan $a_{n+1}=\sqrt{3+a_n}$. Buktikan konvergensi sebelum menyelesaikan persamaan limit.

Dari $1\le2\lt 3$, semua suku dapat dibatasi oleh 3: jika $a_n\le3$, maka $a_{n+1}\le\sqrt6\lt 3$. Suku kedua $a_2=2\ge a_1$. Karena fungsi $F(t)=\sqrt{3+t}$ meningkat pada domain relevan, induksi menunjukkan $a_{n+1}\ge a_n$.

Maka teorema monoton memberi limit $L$. Kontinuitas akar menghasilkan

```math
L=\sqrt{3+L}
\quad\Longrightarrow\quad
L^2-L-3=0.
```

Karena $L\ge1$, pilih akar positif $L=(1+\sqrt{13})/2$. Menyelesaikan persamaan titik tetap tanpa pembuktian konvergensi tidak akan cukup. Misalnya iterasi $a_{n+1}=1-a_n$ mempunyai titik tetap $1/2$, tetapi dari $a_1=0$ barisan berosilasi.

### Definisi subbarisan

Subbarisan diperoleh dengan memilih indeks secara meningkat ketat:

```math
n_1\lt n_2\lt \cdots,\qquad b_k=a_{n_k}.
```

Kita tidak mengurutkan ulang indeks. Sebagai contoh, indeks genap $n_k=2k$ membentuk subbarisan. Karena $n_k\ge k$, indeks subbarisan akhirnya melewati setiap ambang.

Jika $a_n\to L$, setiap subbarisan menuju $L$: untuk toleransi apa pun dan ambang $N$ bagi barisan asal, ambil $k\ge N$ sehingga $n_k\ge N$.

Akibat: jika dua subbarisan mempunyai limit real berbeda, barisan asal tidak konvergen. Satu subbarisan konvergen belum cukup. Pada $(-1)^n$, subbarisan indeks genap menuju 1 dan indeks ganjil menuju $-1$.

Ada pula barisan dengan himpunan limit subbarisan yang lebih kaya. Pertimbangkan blok

```math
\frac12;\quad \frac13,\frac23;\quad
\frac14,\frac24,\frac34;\quad \ldots
```

Semua nilai berada di $(0,1)$. Bagi setiap $c\in[0,1]$, dalam blok penyebut $m$ kita dapat memilih pembilang yang membuat jarak ke $c$ paling banyak $1/m$, termasuk pembilang 1 bagi $c=0$ dan $m-1$ bagi $c=1$. Memilih satu suku dari tiap blok menghasilkan subbarisan menuju $c$. Tidak ada limit subbarisan di luar $[0,1]$ karena seluruh suku berada di dalamnya dan urutan limit mempertahankan batas.

### Teorema subbarisan monoton: metode puncak

Setiap barisan real, terbatas ataupun tidak, memiliki subbarisan monoton. Berikut bukti yang menghindari anggapan bahwa seluruh barisan harus akhirnya monoton.

Sebut indeks $n$ sebagai puncak apabila $a_m\lt a_n$ untuk setiap $m\gt n$. Ada dua kemungkinan.

**Kasus 1: puncak tak berhingga banyak.** Daftarkan indeks puncak secara meningkat ketat $n_1\lt n_2\lt \cdots$. Karena masing-masing lebih besar dari semua suku sesudahnya, $a_{n_k}\gt a_{n_{k+1}}$. Subbarisan turun ketat.

**Kasus 2: puncak berhingga banyak.** Pilih $n_1$ setelah puncak terakhir (atau 1 jika tidak ada puncak). Karena $n_1$ bukan puncak, terdapat $n_2\gt n_1$ dengan $a_{n_2}\ge a_{n_1}$. Pilih indeks demikian. Indeks $n_2$ juga bukan puncak, sehingga proses dapat diteruskan. Hasilnya subbarisan tak menurun.

Tanda ketat dalam definisi puncak dipilih agar keduanya saling melengkapi; nilai berulang tidak menimbulkan masalah.

Dari teorema ini, jika barisan asal terbatas, subbarisan monoton juga terbatas, sehingga memiliki limit menurut teorema konvergensi monoton. Ini adalah salah satu bentuk teorema Bolzano–Weierstrass. Berikutnya kita buktikan lagi melalui cara lain untuk memperjelas peran kelengkapan.

## CII09.03–04 — Bolzano–Weierstrass, Cauchy dan batas kelengkapan

### Bolzano–Weierstrass dengan pembagian interval

Bernard Bolzano dan Karl Weierstrass adalah dua matematikawan yang namanya melekat pada hasil penting ini:

**Teorema.** Setiap barisan real terbatas mempunyai subbarisan konvergen.

Buktinya dapat menggunakan interval bersarang. Karena barisan terbatas, semua suku berada dalam $I_0=[-K,K]$ untuk suatu $K\gt 0$. Bagi interval menjadi dua bagian tertutup sama panjang. Sekurang-kurangnya satu bagian memuat tak berhingga banyak indeks $n$ dengan $a_n$ di dalamnya; jika kedua bagian hanya memuat berhingga banyak indeks, gabungannya demikian pula, kontradiksi.

Pilih bagian yang memuat tak berhingga banyak indeks sebagai $I_1$, lalu bagi lagi. Terbentuk interval tertutup bersarang

```math
I_j=[\ell_j,u_j],\qquad I_{j+1}\subset I_j,\qquad
u_j-\ell_j=\frac{2K}{2^j}.
```

Karena ujung kiri tak menurun dan terbatas, $c=\sup_j\ell_j$ ada. Untuk setiap $j$, seluruh ujung kiri berada di bawah atau sama dengan $u_j$ (dari sifat bersarang), sehingga $\ell_j\le c\le u_j$. Panjang interval menuju nol, maka titik bersama ini unik.

Sekarang pilih indeks meningkat $n_j\gt n_{j-1}$ dengan $a_{n_j}\in I_j$. Selalu mungkin karena $I_j$ memuat tak berhingga banyak indeks. Jarak $a_{n_j}$ ke $c$ paling banyak panjang $I_j$, menuju nol. Maka subbarisan konvergen.

Kita menemukan limit tanpa harus tahu nilai $c$ di muka. Titik kelengkapan masuk saat mengambil supremum ujung kiri.

### Bentuk himpunan titik akumulasi

Sebuah titik $c$ adalah titik akumulasi, atau *limit point*, dari himpunan $S$ bila setiap interval terbuka sekitar $c$ memuat anggota $S$ yang berbeda dari $c$.

Setara: setiap lingkungan $c$ memuat tak berhingga banyak titik berbeda dari $S$. Jika suatu lingkungan hanya mempunyai berhingga banyak titik berbeda dari $c$, pilih radius lebih kecil daripada semua jarak positif tersebut. Lingkungan baru tidak memuat anggota lain, bertentangan dengan definisi.

Setiap himpunan real tak berhingga yang terbatas memiliki titik akumulasi. Pilih barisan titik-titik berbeda dari himpunan, gunakan Bolzano–Weierstrass. Limit subbarisan adalah titik akumulasi karena setiap lingkungan memuat tak berhingga banyak nilai berbeda.

Jangan menyamakan titik akumulasi himpunan nilai dengan semua limit subbarisan. Barisan konstan $a_n=7$ mempunyai subbarisan yang semuanya menuju 7; tetapi himpunan $\{7\}$ tidak mempunyai titik akumulasi. Pengulangan indeks dan nilai berbeda adalah dua objek berlainan.

### Aplikasi pada kontinuitas

Dari Kalkulus I, kita tahu fungsi kontinu pada selang tertutup dan terbatas memiliki keterbatasan serta kontinuitas seragam. Bolzano–Weierstrass memberi pembuktian alternatif singkat.

Andaikan $f$ kontinu pada $[a,b]$ tetapi tidak terbatas di atas. Pilih $x_n\in[a,b]$ dengan $f(x_n)\gt n$. Ambil subbarisan $x_{n_k}\to c\in[a,b]$. Kontinuitas memberi $f(x_{n_k})\to f(c)$, bertentangan dengan nilai yang membesar. Untuk batas bawah, terapkan kepada $-f$.

Andaikan $f$ tidak kontinu seragam. Maka ada $\varepsilon_0\gt 0$ dan pasangan $x_n,y_n$ dalam selang dengan $|x_n-y_n|\lt 1/n$ tetapi $|f(x_n)-f(y_n)|\ge\varepsilon_0$. Pilih $x_{n_k}\to c$ dengan BW. Dari batas jarak, $y_{n_k}\to c$. Kontinuitas memaksa kedua nilai fungsi menuju $f(c)$, jadi selisih menuju nol, kontradiksi.

Untuk keberadaan nilai maksimum, ambil $M=\sup f([a,b])$. Pilih $x_n$ dengan $M-1/n\lt f(x_n)\le M$, lalu subbarisan menuju $c$. Kontinuitas memberi $f(c)=M$. Minimum serupa. Perhatikan bahwa penutupan dan keterbatasan domain berperan agar titik subbarisan tetap dalam domain.

### Barisan Cauchy

Augustin-Louis Cauchy memberi nama pada gagasan bahwa suku-suku ekor dekat satu sama lain, tanpa perlu menebak limit.

Definisi:

```math
\forall\varepsilon\gt 0\ \exists N\in\mathbb N\
\forall m,n\ge N:\quad |a_n-a_m|\lt \varepsilon.
```

Perbedaan dengan epsilon–N biasa terletak pada apa yang dibandingkan: dua suku barisan, bukan suku dengan limit yang sudah diketahui.

**Arah pertama:** jika $a_n\to L$, untuk $m,n$ cukup besar berlaku $|a_n-L|,|a_m-L|\lt \varepsilon/2$. Maka $|a_n-a_m|\lt \varepsilon$.

**Arah kedua:** andaikan barisan Cauchy. Ambil toleransi satu; ada $N$ sehingga $|a_n-a_N|\lt 1$ untuk semua $n\ge N$. Ekor terbatas; gabungkan dengan jumlah berhingga suku awal sehingga seluruh barisan terbatas.

Oleh BW, ada subbarisan $a_{n_k}\to L$. Untuk toleransi $\varepsilon\gt 0$, pilih ambang Cauchy $N$ dengan toleransi $\varepsilon/2$. Pilih $k$ cukup besar sehingga $n_k\ge N$ dan $|a_{n_k}-L|\lt \varepsilon/2$.

Untuk semua $n\ge N$,

```math
|a_n-L|\le|a_n-a_{n_k}|+|a_{n_k}-L|\lt \varepsilon.
```

Maka seluruh barisan menuju $L$. Terbukti bahwa barisan real konvergen jika dan hanya jika Cauchy.

### Mengapa kelengkapan diperlukan?

Definisi Cauchy hanya memakai jarak. Pada bilangan rasional $\mathbb Q$, ada barisan Cauchy rasional yang tidak memiliki limit rasional. Misalnya

```math
q_n=\frac{\lfloor10^n\sqrt2\rfloor}{10^n}.
```

Setiap $q_n$ rasional dan $0\le\sqrt2-q_n\lt 10^{-n}$. Dalam real ia menuju $\sqrt2$, jadi Cauchy. Jika ia punya limit dalam $\mathbb Q$, keunikan limit real memaksa limit tersebut $\sqrt2$, yang bukan rasional.

Karena itu, sifat "setiap barisan Cauchy konvergen" merupakan karakteristik kelengkapan ruang real. Kita tidak dapat memindahkan pembuktian ke setiap medan bilangan hanya dengan menyalin simbol.

### Bukan sekadar jarak suku bertetangga

Syarat $|a_{n+1}-a_n|\to0$ perlu bagi barisan Cauchy, tetapi tidak cukup. Ambil $a_n=\sqrt n$. Selisih berurutan

```math
\sqrt{n+1}-\sqrt n=\frac1{\sqrt{n+1}+\sqrt n}\to0.
```

Namun $a_n$ tidak terbatas, sehingga tidak Cauchy.

Syarat yang cukup adalah adanya $0\lt r\lt 1,C\gt 0$ dengan $|a_{n+1}-a_n|\le Cr^n$ pada seluruh ekor. Untuk $m\gt n$, teleskop ketaksamaan segitiga memberi

```math
|a_m-a_n|
\le\sum_{j=n}^{m-1}Cr^j
\le\frac{Cr^n}{1-r}.
```

Batas menuju nol, sehingga Cauchy dan konvergen. Di sini yang penting adalah kontrol akumulasi seluruh perubahan, bukan hanya satu langkah.

### Perluasan kontinu dari data rasional (pengayaan)

R4 Bab 22 soal 28 menghubungkan Cauchy dengan kontinuitas seragam. Misalkan $f$ diberikan hanya pada $\mathbb Q\cap[a,b]$, $a\lt b$, dan kontinu seragam pada domain tersebut. Untuk $x\in[a,b]$, pilih barisan rasional $q_n\to x$ dari selang.

Karena $q_n$ Cauchy dan $f$ kontinu seragam, untuk setiap $\varepsilon$ ada $\delta$ yang memastikan $|q_n-q_m|\lt \delta$ menyiratkan $|f(q_n)-f(q_m)|\lt \varepsilon$. Maka barisan nilai $f(q_n)$ Cauchy di real dan mempunyai limit.

Jika $p_n$ adalah pilihan rasional lain menuju $x$, jarak $|q_n-p_n|\to0$, sehingga selisih nilai fungsi menuju nol. Limit tidak bergantung pada pilihan barisan. Kita dapat mendefinisikan $F(x)=\lim f(q_n)$ dan memperoleh perluasan yang sama dengan $f$ pada titik rasional melalui barisan konstan.

Perluasan ini bahkan kontinu seragam. Pilih $\delta$ dari kekontinuan seragam asli untuk toleransi $\varepsilon/2$. Jika $|x-y|\lt \delta/3$, ambil barisan rasional $q_n\to x$, $p_n\to y$. Untuk $n$ cukup besar, $|q_n-p_n|\lt \delta$. Maka $|f(q_n)-f(p_n)|\lt \varepsilon/2$ dan dengan mengambil limit diperoleh $|F(x)-F(y)|\le\varepsilon/2\lt \varepsilon$.

Ini menunjukkan manfaat kelengkapan real: data yang hanya diberikan pada subset rapat dapat dipertahankan melalui limit Cauchy. Tanpa kontinuitas seragam pada domain asal, prosedur ini tidak otomatis bekerja.

## Latihan bertahap

Jika diminta bukti epsilon–N, tulis pilihan ambang untuk setiap toleransi, bukan sekadar menggunakan simbol limit. Jika menggunakan suatu teorema, nyatakan hipotesisnya.

### A. Definisi, batas, dan divergensi (1–13)

1. Tuliskan empat suku pertama untuk $a_n=2+(-1)^n/n$.
2. Buktikan $4/n\to0$ memakai epsilon–N.
3. Buktikan $7-5/n^2\to7$ memakai epsilon–N.
4. Untuk $a_n=1/(2n+1)$, beri satu $N$ yang membuat $|a_n|\lt 0.005$ bagi semua $n\ge N$.
5. Buktikan $(3n-2)/(n+4)\to3$ dari definisi.
6. Untuk $a_n=1/\sqrt n$, pilih satu ambang $N$ dalam fungsi $\varepsilon$.
7. Buktikan limit barisan unik dengan pertidaksamaan segitiga.
8. Negasikan pernyataan $a_n\to L$ secara lengkap.
9. Buktikan bahwa $\{2,2,2,\ldots\}$ konvergen ke dua.
10. Beri contoh barisan terbatas tetapi divergen; buktikan.
11. Jika $a_n\to-3$, buktikan bahwa $a_n\lt 0$ setelah suatu indeks.
12. Jika $a_n$ bilangan bulat untuk tiap indeks dan konvergen, buktikan barisan akhirnya konstan.
13. Jika $a_n\to0$ dan salah satu suku bernilai 2, buktikan terdapat suku maksimum.

### B. Hukum limit dan fungsi (14–26)

14. Hitung $\lim(2n^2-1)/(5n^2+3n)$.
15. Hitung $\lim[(n+3)/(2n)-1/2]$.
16. Hitung $\lim[\sqrt{n^2+4n}-n]$ dengan merasionalkan.
17. Hitung $\lim[\sqrt{n+5}-\sqrt{n+2}]$.
18. Hitung $\lim(-1)^n/(n+1)$ dengan squeeze.
19. Hitung $\lim \ln[(2n+3)/(n+5)]$.
20. Hitung $\lim \arctan[\cos(1/n)]$.
21. Jika $a_n\to A$ dan $b_n\to B\ne0$, mengapa $1/b_n$ sah pada ekor? Buktikan limitnya.
22. Jika $\lim a_n=A$ dan $\lim b_n=B$, $a_n\ge b_n$ pada semua indeks cukup besar, buktikan $A\ge B$.
23. Tentukan jenis divergensi $a_n=2n+(-1)^n$ dan $b_n=(-1)^n n$.
24. Gunakan barisan untuk membuktikan limit $f(x)=|x|/x$ saat $x\to0$ tidak ada.
25. Jika $f(x)=1$ untuk $x$ rasional dan 0 untuk irasional, apakah memeriksa hanya $x_n=1/n$ membuktikan limit di nol? Berikan barisan kedua.
26. Dari asumsi $\lim_{x\to c}f(x)$ gagal sama dengan $L$, konstruksikan barisan $x_n\to c$ dengan $f(x_n)\not\to L$.

### C. Monoton dan subbarisan (27–38)

27. Tentukan sifat monoton barisan $a_n=n/(n+2)$, batasnya, dan limit.
28. Tentukan sifat monoton $a_n=4-1/n^2$, batasnya, dan limit.
29. Buktikan bahwa barisan tak menurun tak terbatas atas menuju $+\infty$.
30. Tentukan apakah $(-1)^n/n$ monoton. Apakah ia konvergen?
31. Jika $a_1=1$ dan $a_{n+1}=(a_n+4)/2$, buktikan monoton terbatas dan tentukan limit.
32. Jika $a_1=5$, $a_{n+1}=\sqrt{4+a_n}$, buktikan barisan tak meningkat, terbatas bawah, dan cari limit.
33. Temukan limit subbarisan genap dan ganjil dari $a_n=(-1)^n(2+1/n)$.
34. Buktikan setiap subbarisan dari barisan konvergen menuju limit yang sama.
35. Untuk barisan berulang blok $1;\ 1,2;\ 1,2,3;\ldots$, tentukan semua limit real yang mungkin dari subbarisan konvergennya.
36. Untuk blok $1/2;\ 1/3,2/3;\ldots$, konstruksikan subbarisan menuju $2/5$.
37. Gunakan metode puncak pada barisan $a_n=1/n$: apakah indeks-indeksnya puncak?
38. Beri contoh barisan yang tidak memiliki satu pun indeks puncak namun juga tidak monoton secara keseluruhan. Tunjukkan subbarisan tak menurun.

### D. BW, Cauchy, dan kelengkapan (39–50)

39. Barisan terbatas dalam $[-3,5]$ dibagi menggunakan metode interval bersarang. Berapa panjang interval setelah empat pembagian?
40. Buktikan barisan yang hanya mengambil nilai pada himpunan berhingga memiliki subbarisan konstan.
41. Tentukan titik akumulasi himpunan $\{1/n:n\ge1\}$.
42. Tentukan titik akumulasi himpunan $\mathbb Z$ dan $\mathbb Q$ di real.
43. Berikan barisan dengan subbarisan menuju suatu bilangan yang bukan titik akumulasi himpunan nilai barisan; jelaskan.
44. Buktikan konvergen menyiratkan Cauchy.
45. Buktikan Cauchy menyiratkan boundedness.
46. Jika suatu barisan Cauchy mempunyai subbarisan menuju 2, buktikan seluruh barisan menuju 2.
47. Buktikan bahwa $(1/n)$ adalah Cauchy dengan menaksir $|1/n-1/m|$ langsung.
48. Jika $|a_{n+1}-a_n|\le 3/2^n$, beri batas $|a_m-a_n|$ untuk $m\gt n$ dan jelaskan konvergensinya.
49. Buktikan secara eksplisit bahwa $\sqrt n$ bukan Cauchy, meskipun selisih bertetangga menuju nol.
50. Mengapa barisan rasional $q_n=\lfloor10^n\sqrt3\rfloor/10^n$ Cauchy tetapi tidak memiliki limit dalam medan rasional?

## Solusi latihan

1. $1,\ 5/2,\ 5/3,\ 9/4$. Indeks dimulai dari satu, sehingga tanda pertama negatif.
2. Untuk $\varepsilon\gt 0$, ambil $N=\lfloor4/\varepsilon\rfloor+1$. Bagi $n\ge N$, $4/n\le4/N\lt \varepsilon$.
3. Jarak $5/n^2$. Pilih $N\gt \sqrt{5/\varepsilon}$, misalnya lantai plus satu.
4. $1/(2n+1)\lt 1/200$ bila $2n+1\gt 200$, jadi $n\ge100$ cukup.
5. Jarak $|(3n-2)/(n+4)-3|=14/(n+4)\le14/n$. Ambil $N\gt 14/\varepsilon$.
6. $1/\sqrt n\lt \varepsilon$ jika $n\gt 1/\varepsilon^2$. Pilih lantai dari ekspresi itu plus satu.
7. Jika dua limit berbeda $L,M$, gunakan $\varepsilon=|L-M|/3$. Pada ekor jarak antara keduanya paling banyak jumlah dua jarak kecil, kurang dari $2|L-M|/3$, kontradiksi.
8. Terdapat $\varepsilon_0\gt 0$ sehingga untuk setiap $N$ ada $n\ge N$ dengan $|a_n-L|\ge\varepsilon_0$.
9. $|2-2|=0\lt \varepsilon$ bagi indeks mana pun; $N=1$ cukup.
10. $a_n=(-1)^n$ mempunyai $|a_n|=1$, tetapi subbarisan genap menuju 1 dan ganjil menuju $-1$. Keunikan limit dan teorema subbarisan memberi kontradiksi jika diasumsikan konvergen.
11. Pilih toleransi satu. Pada ekor, $|a_n+3|\lt 1$ berarti $-4\lt a_n\lt -2$, jadi suku negatif.
12. Untuk toleransi $1/2$, seluruh suku ekor masuk interval terbuka panjang satu di sekitar suatu limit. Dua bilangan bulat berbeda berjarak minimal satu, sehingga ekor hanya memuat satu bilangan bulat. Limit adalah bilangan itu.
13. Pada ekor, pilih $|a_n|\lt 1$. Suku bernilai dua harus di bagian awal. Maksimum dari bagian awal yang berhingga minimal dua, lebih besar daripada seluruh ekor; itulah maksimum seluruh barisan.
14. Bagi pembilang dan penyebut dengan $n^2$: limit $(2-1/n^2)/(5+3/n)=2/5$.
15. Ekspresi sama dengan $3/(2n)$, menuju nol.
16. Rasionalisasi memberi $4n/(\sqrt{n^2+4n}+n)=4/(\sqrt{1+4/n}+1)\to2$.
17. $3/(\sqrt{n+5}+\sqrt{n+2})\to0$; misalnya penyebut $\ge2\sqrt n$.
18. Diapit oleh $-1/(n+1)$ dan $1/(n+1)$, keduanya menuju nol.
19. Rasio dalam log menuju dua dan terus positif. Kontinuitas log memberi $\ln 2$.
20. $1/n\to0$; cosinus menuju satu, arctan kontinu. Hasil $\arctan1=\pi/4$.
21. Karena $|b_n-B|\lt |B|/2$ pada ekor, $|b_n|\gt |B|/2$. Maka $|1/b_n-1/B|\le2|b_n-B|/|B|^2\to0$.
22. Andaikan $A\lt B$. Toleransi $(B-A)/3$ membuat semua suku ekor $a_n$ lebih kecil dari $b_n$, kontradiksi.
23. $a_n\ge2n-1\to+\infty$, jadi divergen ke positif tak hingga. Barisan $b_n$ memiliki suku genap menuju $+\infty$ dan ganjil menuju $-\infty$, sehingga tidak memiliki limit extended tunggal.
24. Ambil $x_n=1/n$ dan $y_n=-1/n$. Nilai fungsi selalu 1 dan $-1$. Kriteria barisan menolak limit.
25. Tidak. Barisan rasional $1/n$ memberi nilai 1. Barisan irasional $\sqrt2/n$ menuju nol dan nilai fungsi selalu nol, sehingga limit tidak ada.
26. Dari negasi epsilon–delta, ada $\varepsilon_0\gt 0$ dan untuk setiap $n$ titik $x_n$ dengan $0\lt |x_n-c|\lt 1/n$ dan $|f(x_n)-L|\ge\varepsilon_0$. Ini barisan yang diminta.
27. $a_n=1-2/(n+2)$, tak menurun (bahkan naik ketat), $0\lt a_n\lt 1$. Limit satu.
28. $1/n^2$ turun menuju nol, sehingga barisan naik ketat dan berada dari tiga sampai kurang dari empat. Limit empat.
29. Untuk setiap $M$ ada $N$ dengan $a_N\gt M$ karena tak terbatas atas. Monotonitas menjamin $a_n\ge a_N\gt M$ untuk seluruh $n\ge N$.
30. Tidak monoton karena tanda berganti. Diapit oleh $-1/n,1/n$, maka konvergen ke nol.
31. Jika $a_n\le4$, maka $a_{n+1}=(a_n+4)/2\le4$ dan $a_{n+1}-a_n=(4-a_n)/2\ge0$. Karena $a_1=1\lt 4$, induksi memberi barisan tak menurun terbatas atas 4. Limit $L=(L+4)/2$, yaitu 4.
32. $a_2=3\lt 5$. Fungsi $\sqrt{4+t}$ meningkat untuk $t\ge0$, sehingga induksi memberi $a_{n+1}\le a_n$. Semua suku positif, jadi limit ada dan nonnegatif. $L^2-L-4=0$, sehingga $L=(1+\sqrt{17})/2$.
33. Genap menuju 2, ganjil menuju $-2$. Barisan asal divergen.
34. Dari $n_k\ge k$, untuk $k$ melewati ambang $N$ berlaku $n_k\ge N$; gunakan pertidaksamaan epsilon–N barisan asal.
35. Semua suku bilangan bulat positif. Subbarisan konvergen harus akhirnya konstan menurut soal 12; setiap bilangan bulat positif muncul dalam semua blok yang cukup panjang, sehingga masing-masing dapat menjadi limit. Tidak ada limit lain.
36. Pada blok penyebut $5m$, pilih suku $2m/(5m)=2/5$; satu suku per blok berurutan memberi subbarisan konstan.
37. Semua indeks adalah puncak, sebab untuk $m\gt n$, $1/m\lt 1/n$. Seluruh barisan turun ketat.
38. Contoh $a_{2k-1}=k+1,a_{2k}=0$. Setelah setiap suku selalu ada suku kelak yang lebih besar, jadi tidak ada puncak. Barisan tidak monoton karena turun ke nol berulang kali. Subbarisan indeks ganjil $k+1$ naik ketat; subbarisan genap konstan.
39. Panjang awal $8$, setelah empat pembagian $8/2^4=1/2$.
40. Jika setiap nilai berhingga hanya muncul berhingga kali, seluruh barisan mempunyai berhingga banyak indeks, bertentangan. Jadi satu nilai muncul tak berhingga kali; pilih indeks kemunculannya secara meningkat.
41. Nol saja: $1/n\to0$, setiap lingkungan nol memuat tak berhingga banyak titik berbeda. Bagi $c\gt 0$, hanya berhingga banyak titik $1/n$ yang mungkin berada dalam lingkungan radius $c/2$; radius lebih kecil dapat mengisolasi atau menghindarinya. Bagi $c\lt 0$ ada lingkungan tanpa titik positif.
42. $\mathbb Z$ tidak mempunyai titik akumulasi karena tiap bilangan bulat terisolasi dan setiap nonbilangan bulat mempunyai jarak positif dari bilangan bulat terdekat. Setiap real adalah titik akumulasi $\mathbb Q$ karena kepadatan bilangan rasional, dan ada tak berhingga banyak rasional dalam setiap interval terbuka.
43. $a_n=5$ untuk semua $n$. Semua subbarisan menuju lima, tetapi himpunan nilai hanya satu titik dan lima bukan titik akumulasi menurut definisi titik berbeda.
44. Pilih ambang $\varepsilon/2$ untuk limit $L$; $|a_n-a_m|\le|a_n-L|+|a_m-L|\lt \varepsilon$.
45. Ambil toleransi satu; bagi $n\ge N$, $|a_n-a_N|\lt 1$ memberi $|a_n|\le|a_N|+1$. Gabungkan dengan maksimum nilai absolut suku sebelumnya.
46. Ambang Cauchy bagi toleransi $\varepsilon/2$ adalah $N$. Pilih satu indeks subbarisan $n_k\ge N$ dengan $|a_{n_k}-2|\lt \varepsilon/2$. Bagi semua $n\ge N$, pertidaksamaan segitiga memberi $|a_n-2|\lt \varepsilon$.
47. Jika $m,n\ge N$, kedua $1/m,1/n$ berada di $(0,1/N]$. Jaraknya paling banyak $1/N$. Pilih $N\gt 1/\varepsilon$.
48. Teleskop $|a_m-a_n|\le\sum_{j=n}^{m-1}3/2^j\le6/2^n$. Batas menuju nol, jadi Cauchy dan konvergen di real.
49. Untuk setiap $N$, ambil $n\ge N$ dan $m=(\lceil\sqrt n\rceil+2)^2\ge n$. Maka $\sqrt m-\sqrt n\ge2$, melanggar kondisi Cauchy dengan toleransi satu. Selisih bertetangga $1/(\sqrt{n+1}+\sqrt n)\to0$ tetap tidak cukup.
50. Dari $0\le\sqrt3-q_n\lt 10^{-n}$, barisan konvergen ke $\sqrt3$ di real, maka Cauchy. Andaikan ada limit rasional, keunikan limit real memberi bilangan itu sama dengan $\sqrt3$, mustahil karena $\sqrt3$ irasional (misal gunakan pembagian prime 3 pada pembilang dan penyebut dalam bentuk paling sederhana).

## Evaluasi mandiri

1. Buktikan dengan epsilon–N bahwa $(2n+1)/(3n-2)\to2/3$; pilih satu rumus ambang yang aman untuk semua $\varepsilon\gt 0$.
2. Buktikan hukum perkalian dua barisan konvergen. Jelaskan mengapa boundedness diperlukan dalam estimasi.
3. Buktikan kriteria barisan untuk limit fungsi satu sisi $x\downarrow c$, termasuk arah negasi.
4. Untuk $a_1=1,a_{n+1}=(2a_n+5)/3$, buktikan konvergensi sebelum mencari limit.
5. Buktikan teorema subbarisan monoton dengan definisi puncak dan dua kasus. Tunjukkan peran pertidaksamaan ketat dan tak ketat.
6. Buktikan BW dengan pembagian interval secara independen dari teorema subbarisan monoton.
7. Untuk $a_{2k}=1/(k+1)$ dan $a_{2k-1}=2+1/k$, tentukan seluruh limit real subbarisan. Jelaskan mengapa subbarisan yang memuat kedua paritas tak berhingga banyak tidak konvergen.
8. Buktikan bahwa jika $f$ kontinu di $[a,b]$, maka $f$ kontinu seragam melalui BW.
9. Buktikan Cauchy iff konvergen di real, dan berikan alasan mengapa ekuivalensi tersebut gagal dalam $\mathbb Q$.
10. Misalkan $f:\mathbb Q\cap[0,1]\to\mathbb R$ memenuhi $|f(p)-f(q)|\le 3|p-q|$. Buktikan bahwa perluasan $F(x)=\lim f(q_n)$ dengan $q_n\to x$ ada, tidak bergantung pilihan, dan memenuhi ketaksamaan yang sama pada seluruh $[0,1]$.

## Solusi evaluasi

1. Jarak limit:
   
```math
\left|\frac{2n+1}{3n-2}-\frac23\right|
=\frac7{3(3n-2)}.
```

   Untuk $n\ge1$, $3n-2\ge n$, sehingga jarak $\le7/(3n)$. Pilih $N=\lfloor7/(3\varepsilon)\rfloor+1$, maka jarak kurang dari $\varepsilon$.

2. Boundedness memberi $|a_n|\le K$. Pisahkan $a_nb_n-AB=a_n(b_n-B)+B(a_n-A)$. Nilai absolut $\le K|b_n-B|+|B||a_n-A|$. Pilih keduanya kurang dari $\varepsilon/[2(K+|B|+1)]$. Ambil maksimum ambang. Batas $K$ penting karena pengali $a_n$ juga berubah; tanpa batas, kesalahan kecil $b_n-B$ dapat diperbesar.
3. Jika limit kanan $L$ ada, definisi memberi $\delta$ sehingga $c\lt x\lt c+\delta$ pada domain menyiratkan $|f(x)-L|\lt \varepsilon$. Setiap barisan domain $x_n\gt c$ yang menuju $c$ akhirnya memenuhi syarat. Sebaliknya, bila limit kanan gagal sama dengan $L$, ada $\varepsilon_0\gt 0$ sehingga untuk setiap $n$ dapat dipilih $c\lt x_n\lt c+1/n$ pada domain dengan $|f(x_n)-L|\ge\varepsilon_0$. Barisan ini menuju $c$ dari kanan tetapi nilai fungsi tidak menuju $L$.
4. Jika $a_n\le5$, maka $a_{n+1}\le5$ dan $a_{n+1}-a_n=(5-a_n)/3\ge0$. Dari $a_1=1$, induksi memberi tak menurun terbatas di atas lima; limit ada. $L=(2L+5)/3$ memberi lima.
5. Puncak $n$ bila $a_m\lt a_n$ bagi setiap $m\gt n$. Jika puncak tak berhingga, urutkan indeksnya; suku-sukunya turun ketat. Jika puncak berhingga, mulai setelah puncak terakhir; pada tiap langkah terdapat indeks lebih besar dengan nilai $\ge$ nilai sebelumnya karena indeks bukan puncak. Hasilnya subbarisan tak menurun. Definisi dengan tanda ketat membuat negasinya tepat $\ge$, sehingga nilai berulang tetap tertangani.
6. Tempatkan barisan dalam interval tertutup $[-K,K]$. Bagi dua, pilih bagian yang memuat tak berhingga banyak indeks. Ulangi. Interval bersarang berpanjang $2K/2^j$; supremum ujung kiri berada di semua interval, dan titik bersama unik karena panjang menuju nol. Pilih indeks yang meningkat di setiap interval; jarak ke titik bersama tidak melebihi panjang interval. Maka subbarisan konvergen.
7. Genap menuju nol, ganjil menuju dua. Jika suatu subbarisan memuat kedua paritas tak berhingga banyak, masing-masing memberikan subbarisan lanjutan menuju nol dan dua, sehingga subbarisan asal tidak konvergen. Setiap subbarisan konvergen akhirnya hanya memuat satu paritas; limitnya nol atau dua, dan keduanya tercapai.
8. Andaikan tidak seragam. Ada $\varepsilon_0\gt 0$ serta $x_n,y_n\in[a,b]$ dengan $|x_n-y_n|\lt 1/n$ tetapi $|f(x_n)-f(y_n)|\ge\varepsilon_0$. BW memberi $x_{n_k}\to c$ dalam selang. Ketaksamaan segitiga memberi $y_{n_k}\to c$. Kontinuitas memberi kedua nilai menuju $f(c)$, selisih menuju nol, kontradiksi.
9. Konvergen memberi Cauchy via toleransi separuh dan segitiga. Sebaliknya Cauchy memberi boundedness (ambil toleransi satu), lalu BW memberi subbarisan konvergen. Gunakan satu anggota subbarisan yang sekaligus cukup jauh di ekor Cauchy dan dekat limit; semua suku ekor dekat limit oleh segitiga. Dalam $\mathbb Q$, barisan truncasi desimal menuju $\sqrt2$ adalah Cauchy, tetapi limit sasarannya irasional, sehingga tidak mempunyai limit di medan tersebut.
10. Karena $q_n\to x$ dalam real, ia Cauchy. Ketaksamaan Lipschitz memberi $|f(q_n)-f(q_m)|\le3|q_n-q_m|\to0$ seragam bagi indeks ekor; nilai-nilai Cauchy, limit real ada. Jika $p_n\to x$ juga, $|q_n-p_n|\to0$ sehingga selisih nilai menuju nol, memberi limit sama. Untuk $x,y$ pilih $q_n\to x,p_n\to y$. Ambil limit dari $|f(q_n)-f(p_n)|\le3|q_n-p_n|$; diperoleh $|F(x)-F(y)|\le3|x-y|$.

## Ringkasan dan audit belajar

Limit barisan adalah kendali semua suku ekor, bukan sekadar kecenderungan visual. Boundedness berasal dari konvergensi, tetapi tidak cukup untuknya. Hukum limit memiliki hipotesis penting, terutama penyebut harus menuju nilai bukan nol. Limit fungsi dapat diuji dengan seluruh barisan yang mendekati titik, dan dua barisan berbeda cukup untuk membantahnya.

Barisan monoton dengan batas yang tepat konvergen melalui supremum atau infimum. Subbarisan menyimpan urutan indeks. Metode puncak dan interval bisection memberi dua pembuktian bahwa barisan terbatas mempunyai subbarisan konvergen. Kondisi Cauchy mengganti kebutuhan tahu limit dengan kendali jarak semua suku ekor; kelengkapan bilangan real memastikan limit benar-benar ada.

**Batas cakupan sumber.** R4 Bab 22 hlm. 460–470 juga berisi teknik limit pangkat dan akar, barisan rekursif Newton/titik tetap, continued fraction, konstanta Euler, Stirling, limsup/liminf, distribusi seragam, perluasan eksponensial dan analisis titik diskontinuitas. Keluarga yang berhubungan langsung dengan definisi, subbarisan, boundedness, kelengkapan, titik akumulasi dan perluasan kontinu telah dibahas di bagian ini; keluarga limit dan iterasi yang tersisa berada pada bagian selanjutnya. R6 Bab 11 hlm. 247–260 beralih ke deret, jumlah parsial, geometrik dan p-series; bagian ini belum mengklaim semua materi deret selesai.
