# Bab 13.1 B — Deret binomial, hukum aljabar, batas Abel, dan hasil kali tak hingga

**Unit:** CII13.06–10. **Prasyarat:** Bab 13.1 A (radius konvergensi, diferensiasi dan integrasi lokal), Bab 10 (deret numerik), Bab 12 (konvergensi seragam).

Kita telah memperoleh izin untuk menurunkan dan mengintegralkan deret pangkat di bagian dalam interval konvergensinya. Kini kita memanfaatkan izin itu untuk menemukan identitas baru, bukan hanya menghitung turunan.

Setiap identitas akan memiliki tiga bagian: bentuk deret, wilayah tempat kesamaan sah, dan alasan yang menjembatani keduanya. Pada titik ujung, alasan tambahan sering diperlukan.

## Deret geometri, logaritma dan arctangen (CII13.06)

### Satu identitas, banyak keluarga

Untuk bilangan real dengan $\lvert u\rvert\lt 1$, rumus jumlah geometri berasal dari perkalian terbatas:

```math
(1-u)(1+u+\cdots+u^N)=1-u^{N+1}.
```

Sisa $u^{N+1}/(1-u)$ menuju nol. Maka

```math
\frac1{1-u}=\sum_{n=0}^{\infty}u^n.
```

Tidak ada kesamaan ini pada $u=\pm1$. Bahkan di $u=-1$ ruas kiri memiliki nilai, tetapi ruas kanan berosilasi.

Substitusi $u=-x$ menghasilkan deret untuk $1/(1+x)$. Integralkan dari nol ke $x$ di suatu interval tertutup yang seluruhnya berada di $(-1,1)$.

```math
\ln(1+x)=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}x^n}{n},\qquad -1\lt x\lt 1.
```

Integral dari nol menetapkan konstanta dengan tepat. Integrasi suku demi suku sah oleh konvergensi seragam lokal.

Untuk $1/(1+x^2)$ gunakan $u=-x^2$. Integrasinya memberikan

```math
\arctan x=\sum_{n=0}^{\infty}\frac{(-1)^nx^{2n+1}}{2n+1},\qquad -1\lt x\lt 1.
```

**Contoh 1.** Bayangkan ingin menghasilkan deret yang memuat penyebut kuadrat. Mulailah dari logaritma. Karena $-\ln(1-x)/x=\sum_{n=0}^{\infty}x^n/(n+1)$, integrasi satu kali memberi

```math
\sum_{n=1}^{\infty}\frac{x^n}{n^2}=\int_0^x\frac{-\ln(1-t)}t\,dt.
```

Ini juga memperlihatkan bahwa manipulasi deret dapat mendefinisikan fungsi baru. Jangan mengandaikan semua fungsi yang dikonstruksi dengan integral memiliki bentuk elementer.

Untuk keluarga koefisien $1/[n(n+1)]$, pecahan parsial memberikan metode lain:

```math
\begin{aligned}
\sum_{n=1}^{\infty}\frac{x^n}{n(n+1)}
&=\sum_{n=1}^{\infty}\left(\frac1n-\frac1{n+1}\right)x^n\\
&=1+\left(\frac1x-1\right)\ln(1-x)
\end{aligned}
```

untuk $0\lt \lvert x\rvert\lt 1$. Di nol, limit ruas kanan adalah nol; bentuk yang mengandung pembagian oleh $x$ memerlukan pengisian nilai kontinu.

### Titik ujung dan galat

Pada $x=1$, deret logaritma menjadi harmonik berselang tanda, konvergen bersyarat. Pada $x=-1$ semua suku sesudah konstanta negatif dengan besar $1/n$, sehingga divergen. Deret arctangen konvergen bersyarat di kedua titik ujungnya.

Namun mengetahui konvergensi di ujung tidak otomatis menetapkan jumlahnya. Kita akan membuktikan teorema Abel pada unit .09, yang memberikan identitas $\ln 2$ dan $\arctan(\pm1)=\pm\pi/4$. Untuk sekarang, baca evaluasi berikut sebagai akibat teorema tersebut.

Jika suku berselang tanda memiliki besar menurun menuju nol, galat sesudah suku terakhir tidak melebihi besar suku berikutnya.

```math
\left\lvert \arctan x-\sum_{n=0}^{N}\frac{(-1)^nx^{2n+1}}{2n+1}\right\rvert
\leq\frac{\lvert x\rvert^{2N+3}}{2N+3},\quad |x|\leq1.
```

Untuk $\ln 2$ galat sesudah $N$ suku paling besar $1/(N+1)$. Ini lambat. Kita dapat mengubah argumen sebelum menghitung.

### Percepatan logaritma simetris

Kurangkan deret $\ln(1-t)$ dari $\ln(1+t)$; suku berderajat genap lenyap.

```math
\ln\frac{1+t}{1-t}
=2\sum_{k=0}^\infty\frac{t^{2k+1}}{2k+1},\quad \lvert t\rvert\lt 1.
```

Jika $y\gt 0$, pilih $t=(y-1)/(y+1)$, sehingga $\lvert t\rvert\lt 1$ berapa pun $y$. Identitas tersebut menghasilkan $\ln y$ dengan deret yang selalu berada di bagian dalam radiusnya.

```math
\left\lvert \ln y-2\sum_{k=0}^{N}\frac{t^{2k+1}}{2k+1}\right\rvert
\leq\frac{2\lvert t\rvert^{2N+3}}{(2N+3)(1-t^2)}.
```

Batas ini diperoleh dengan mengganti setiap penyebut ekor dengan penyebut terkecilnya, lalu menjumlahkan geometri.

**Contoh 2.** Untuk $y=2$, $t=1/3$. Dua suku memberikan $2(1/3+1/81)=56/81$, dengan galat tidak lebih dari $1/540$. Bandingkan dua suku harmonik berselang tanda, yang galatnya masih dibatasi oleh $1/3$.

Kata *logaritma* berasal dari bahasa Yunani *logos* (rasio) dan *arithmos* (bilangan). Secara epistemologis, percepatan bukan perubahan nilai fungsi, melainkan perubahan representasi yang telah dibuktikan.

### Keluarga trigonometri balik lainnya

Untuk $|x|\lt 1$ kita kelak memperoleh

```math
\frac1{\sqrt{1-x^2}}
=\sum_{n=0}^{\infty}\frac{\binom{2n}{n}}{4^n}x^{2n}
```

dari binomial dengan eksponen $-1/2$. Integrasikan dari nol:

```math
\arcsin x=\sum_{n=0}^{\infty}\frac{\binom{2n}{n}}{4^n(2n+1)}x^{2n+1}.
```

Deret ini konvergen absolut bahkan di $x=\pm1$. Buktinya akan tersedia dari taksiran koefisien binomial berikut.

## Teorema binomial dengan eksponen real (CII13.07)

Istilah *binomial* tersusun dari *bi-* (dua) dan *nomen* (nama): bentuk dengan dua suku. Rumus binomial untuk bilangan bulat tak negatif sudah kita buktikan dalam Precalculus. Sekarang eksponen $\alpha$ boleh pecahan ataupun negatif.

Definisikan koefisien secara aljabar:

```math
\binom{\alpha}{0}=1,\qquad
\binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}.
```

Jika $\alpha=m$ bilangan bulat tak negatif, koefisien berakhir sesudah $n=m$, sehingga deret adalah polinomial dan berlaku untuk semua real.

Jika tidak, seluruh koefisien tak nol. Dengan $c_n=\binom\alpha n$,

```math
c_{n+1}=\frac{\alpha-n}{n+1}c_n.
```

Uji rasio menunjukkan radius tepat satu. Tetapi itu baru menjamin bahwa $S(x)=\sum c_nx^n$ ada untuk $|x|\lt 1$.

### Membuktikan fungsi yang diwakili

Diferensiasikan lokal, lalu gunakan rekurensi.

```math
\begin{aligned}
(1+x)S'(x)
&=\sum_{n=0}^{\infty}\big[(n+1)c_{n+1}+nc_n\big]x^n\\
&=\alpha S(x).
\end{aligned}
```

Untuk $-1\lt x\lt 1$, faktor $(1+x)^\alpha$ bermakna real dan positif. Hasil bagi $S(x)/(1+x)^\alpha$ memiliki turunan nol. Nilai di nol adalah satu. Jadi,

```math
(1+x)^\alpha=\sum_{n=0}^{\infty}\binom{\alpha}{n}x^n,\qquad \lvert x\rvert\lt 1.
```

Pembuktian ini menghindari anggapan bahwa setiap deret Taylor yang konvergen harus sama dengan fungsi asal. Kita telah membuktikan persamaan diferensial dan nilai awal, yang secara unik menentukan fungsi pada interval itu. R4 Ch23 juga menawarkan pendekatan melalui sisa Taylor (bentuk Lagrange untuk $x\geq0$, Cauchy untuk $x\lt 0$); pendekatan persamaan diferensial di R4 Ch24 lebih ringkas setelah teorema diferensiasi lokal tersedia.

### Klasifikasi konvergensi ujung yang lengkap

Supaya tidak sekadar menghafal tabel, lihat besar koefisien. Untuk $\alpha$ bukan bilangan bulat tak negatif dan $n$ cukup besar,

```math
\frac{|c_{n+1}|}{|c_n|}=1-\frac{\alpha+1}{n+1}.
```

Tuliskan $\beta=\alpha+1$. Ambil logaritma dari perkalian rasio. Untuk $n$ besar, $\log(1-\beta/(n+1))=-\beta/(n+1)+O(n^{-2})$; galat ini dapat dibatasi memakai deret logaritma atau integral dari turunannya. Karena jumlah $n^{-2}$ konvergen dan jumlah harmonik dikurangi $\log n$ memiliki limit hingga (bandingkan integral dan selisihnya yang berorde $n^{-2}$), diperoleh suatu konstanta $K\gt 0$:

```math
\lim_{n\to\infty} n^{\alpha+1}|c_n|=K.
```

Jadi besar koefisien sebanding dengan $n^{-\alpha-1}$. Bila $\alpha\gt -1$, besarnya menuju nol dan akhirnya menurun; bila $\alpha=-1$ besarnya satu, dan bila $\alpha\lt -1$ tidak menuju nol.

Di $x=1$, tanda $c_n$ akhirnya berselang karena rasio bertanda negatif. Di $x=-1$, tanda $c_n(-1)^n$ akhirnya tetap.

**Hasil:**

- $\alpha$ bilangan bulat tak negatif: deret berhenti, konvergen di seluruh real.
- $\alpha\gt 0$ bukan bilangan bulat: kedua ujung konvergen absolut. Nilainya $2^\alpha$ di $1$ dan nol di $-1$.
- $-1\lt \alpha\lt 0$: di $1$ konvergen bersyarat ke $2^\alpha$; di $-1$ divergen.
- $\alpha\leq-1$: kedua ujung divergen karena suku tidak menuju nol.

Nilai ujung dalam dua kasus konvergen ditentukan dengan teorema Abel, bukan dengan substitusi tanpa pembuktian. Untuk $\alpha=0$, polinomial konstan satu; nilai di titik $-1$ mengikuti polinomial, bukan konvensi tak tentu $0^0$.

### Contoh dan estimasi

Untuk $\alpha=1/2$,

```math
\sqrt{1+x}
=1+\frac{x}{2}-\frac{x^2}{8}+\frac{x^3}{16}
-\frac{5x^4}{128}+\cdots.
```

Pada $0\leq x\leq1$, setelah suku linear, tanda berselang dan besar menurun. Galat sesudah suku kubik paling besar $5x^4/128$.

Untuk $\alpha=-1/2$ kita mendapat

```math
(1-x)^{-1/2}=\sum_{n=0}^{\infty}
\frac{\binom{2n}{n}}{4^n}x^n.
```

Koefisien positif berorde $n^{-1/2}$. Dengan substitusi $x\mapsto x^2$, integrasi pada bagian dalam radius memberikan deret arcsin pada unit sebelumnya. Karena koefisien setelah pembagian oleh $2n+1$ berorde $n^{-3/2}$, deret arcsin berlaku di kedua ujung dengan konvergensi absolut dan nilai kontinu.

**Penting:** pangkat real negatif menggunakan basis positif dalam pembuktian. Kita tidak memperluas $(1+x)^\alpha$ ke $x\lt -1$ hanya karena simbol pangkat terlihat serupa; untuk beberapa eksponen rasional mungkin ada definisi lain, tetapi deret nonterminasi tetap divergen di sana.

## Aljabar lokal deret pangkat (CII13.08)

### Penjumlahan, perkalian dan keunikan

Misalkan $A(x)=\sum a_nx^n$ dan $B(x)=\sum b_nx^n$ dengan radius positif $R_A,R_B$. Di $|x|\lt \min(R_A,R_B)$ kedua deret konvergen absolut.

Jumlah dan selisih mengambil koefisien sejajar. Perkalian mengelompokkan semua pasangan indeks dengan jumlah yang sama:

```math
A(x)B(x)=\sum_{n=0}^\infty c_nx^n,\qquad
c_n=\sum_{k=0}^na_kb_{n-k}.
```

Alasan pengelompokan sah adalah konvergensi absolut deret ganda: jumlah seluruh besar pasangan persis produk dua jumlah absolut yang hingga. Inilah hasil kali Cauchy.

Keunikan koefisien mengikuti diferensiasi lokal, $a_n=A^{(n)}(0)/n!$. Bahkan jika dua deret sama hanya pada urutan titik tak nol yang mendekati pusat, koefisien harus sama.

Untuk membuktikan klaim yang lebih kuat, ambil indeks terkecil $m$ yang membuat koefisien selisih $d_m$ tak nol. Maka $A(x)-B(x)=x^m(d_m+xH(x))$ dekat nol, dengan $H$ kontinu lokal. Faktor di dalam kurung tak nol pada lingkungan cukup kecil. Ini bertentangan dengan adanya titik nol tak nol yang mendekati pusat.

Syarat titik tak nol (atau titik-titik berbeda) penting: urutan yang selalu sama dengan nol tidak mengandung informasi tentang koefisien lain.

Jika $A$ genap, deret $A(-x)$ sama dengan $A(x)$ sehingga koefisien berderajat ganjil nol. Jika ganjil, koefisien genap nol.

### Kebalikan yang benar-benar konvergen

Jika $a_0\ne0$, kita ingin deret untuk $1/A$. Secara formal perbandingan koefisien menghasilkan

```math
b_0=\frac1{a_0},\qquad
b_n=-\frac1{a_0}\sum_{k=1}^n a_kb_{n-k}.
```

Apakah rekurensi menjamin konvergensi? Tidak dengan sendirinya. Buktikan sebagai berikut.

Tuliskan $A(x)=a_0(1+U(x))$, dengan $U$ tidak mempunyai suku konstan. Pilih $r\gt 0$ begitu kecil sehingga $\sum_{n\geq1}|a_n/a_0|r^n=q\lt 1$. Pilihan ini mungkin karena deret absolut pada suatu radius kecil dan jumlah tanpa konstanta menuju nol ketika $r\downarrow0$.

Ekspansi $1/(1+U)=\sum_{k\geq0}(-U)^k$ sekarang sah pada $|x|\leq r$. Jumlah absolut seluruh koefisien perkalian terukur oleh $\sum q^k\lt \infty$. Karena itu kita boleh mengumpulkan pangkat $x$; hasilnya adalah deret konvergen dengan rekurensi di atas.

**Contoh 3.** Cari kebalikan $1/(1+2x-x^2)$ sampai orde tiga. Diperoleh berturut-turut $b_0=1$, $b_1=-2$, $b_2=5$, $b_3=-12$.

```math
\frac1{1+2x-x^2}=1-2x+5x^2-12x^3+\cdots.
```

Pembuktian lokal tidak mengklaim radius tepat keseluruhan; faktor penyebut dapat dianalisis terpisah.

### Komposisi

Untuk mengganti variabel dengan deret, misalkan $B(0)=0$. Pilih $r$ sehingga jumlah absolut $\sum_{n\geq1}|b_n|r^n$ lebih kecil dari $R_A$. Maka $\sum |a_k|(\sum|b_n|r^n)^k$ hingga.

Ini mengizinkan ekspansi $A(B(x))$, termasuk pengelompokan koefisien. Untuk koefisien orde $m$, hanya pangkat $B^k$ dengan $k\leq m$ dapat menyumbang.

Jika $B(0)\ne0$, gunakan deret luar yang berpusat di $B(0)$ atau buktikan tersendiri bahwa susunan penjumlahan mutlak; tidak tepat menganggap jumlah kontribusi koefisien selalu terbatas.

### Menggeser pusat

Misalkan $A$ berpusat di $a$, dan $b$ memenuhi $|b-a|\lt R$. Untuk $|h|\lt R-|b-a|$,

```math
A(b+h)=\sum_{n=0}^{\infty}a_n(b-a+h)^n.
```

Ekspansi setiap pangkat dengan binomial bulat. Jumlah absolut seluruh suku dibatasi oleh

```math
\sum_{n=0}^{\infty}|a_n|(|b-a|+|h|)^n.
```

Ini hingga. Sesudah pengelompokan, koefisien $h^k$ adalah

```math
\widetilde a_k=\sum_{n=k}^{\infty}a_n\binom nk(b-a)^{n-k}.
```

Radius baru minimal $R-|b-a|$, tetapi dapat lebih besar. Contohnya $1/(1-x)$ berpusat semula di nol. Pindahkan pusat ke $-1/2$: radius baru tepat $3/2$, sementara batas minimal dari teorema hanya $1/2$.

### Deret pembangkit (*generating function*)

Rekurensi diskret bisa ditransformasikan menjadi persamaan aljabar lokal. Misalkan $v_0=1$, $v_1=3$, dan $v_n=3v_{n-1}-2v_{n-2}$ untuk $n\geq2$. Perkiraan $|v_n|\leq 5^n$ melalui induksi memastikan radius positif. Dengan $V(x)=\sum v_nx^n$,

```math
(1-3x+2x^2)V(x)=1.
```

Pecahan parsial memberikan $V(x)=2/(1-2x)-1/(1-x)$. Keunikan koefisien menghasilkan $v_n=2^{n+1}-1$.

Dengan cara sama, untuk Fibonacci dengan $F_0=0,F_1=1$, deret pembangkit adalah $x/(1-x-x^2)$. Faktorisasi menggunakan akar karakteristik menghasilkan rumus Binet. Rumus tersebut telah kita kenal di Aljabar Linear; kini kita tahu mengapa metode koefisien konvergen ini juga sah.

### Batas metode

Deret $1/(1+x^2)=\sum(-1)^nx^{2n}$ tidak konvergen untuk $|x|\geq1$ meskipun fungsi asal halus di seluruh garis real. Kelak penghalang kompleks menjelaskan radiusnya. Jangan memaksakan interpretasi kompleks sekarang.

Kata *analitik* berasal dari bahasa Yunani *analytikos* (mengurai). Dalam konteks ini fungsi analitik real adalah fungsi yang pada setiap titik memiliki representasi deret pangkat di suatu lingkungan. Fungsi halus tak otomatis analitik; contoh datar $e^{-1/x^2}$ yang diperluas nol di pusat telah dibahas sebelumnya.
## Teorema Abel untuk titik ujung (CII13.09)

Abel adalah nama matematikawan Niels Henrik Abel. Teorema yang dibahas di sini bukan uji Abel untuk deret numerik; keduanya berkaitan melalui penjumlahan parsial, tetapi pertanyaannya berbeda.

Misalkan $\sum_{n=0}^\infty a_n$ konvergen ke $S$. Maka deret $\sum a_nt^n$ konvergen seragam pada $[0,1]$, dan

```math
\lim_{t\uparrow1}\sum_{n=0}^\infty a_nt^n=S.
```

Kata "seragam" penting. Ia menjamin kontinuitas sampai ujung tempat uji rasio biasanya gagal.

### Bukti dengan penjumlahan parsial

Ambil $\varepsilon\gt 0$. Dari kriteria Cauchy, pilih $N$ sehingga setiap jumlah blok $A_k=\sum_{j=m}^ka_j$ memiliki besar kurang dari $\varepsilon$ untuk $k\geq m\geq N$.

Untuk $0\leq t\leq1$, penjumlahan dengan perbedaan berturut-turut memberi

```math
\sum_{k=m}^n a_kt^k=A_nt^n+\sum_{k=m}^{n-1}A_k(t^k-t^{k+1}).
```

Identitas terbatas ini bisa diperiksa dengan membuka kurung: koefisien $a_j$ menjadi $t^n+\sum_{k=j}^{n-1}(t^k-t^{k+1})=t^j$.

Semua bobot $t^k-t^{k+1}$ tak negatif. Maka besar ruas kanan paling besar

```math
\varepsilon\left(t^n+\sum_{k=m}^{n-1}(t^k-t^{k+1})\right)
=\varepsilon t^m\leq\varepsilon.
```

Batas ini tidak bergantung pada $t$. Jadi berlaku kriteria Cauchy seragam. Karena jumlah parsial kontinu dan limit seragam kontinu, evaluasi di $t=1$ sama dengan limit dari kiri. QED.

Untuk deret berpusat $a$ dengan radius $R\gt 0$, di ujung kanan gunakan $x=a+Rt$, dan koefisien $a_nR^n$. Di ujung kiri gunakan $x=a-Rt$ dan koefisien $a_n(-R)^n$. Jika kedua deret numerik di ujung konvergen, kedua setengah interval mempunyai konvergensi seragam dan dapat digabungkan.

### Penerapan dan peringatan

Kini substitusi $x=1$ pada deret log dan arctangen sah, karena keduanya konvergen di sana dan fungsi interior memiliki limit kontinu.

```math
\ln 2=1-\frac12+\frac13-\cdots,\qquad
\frac{\pi}{4}=1-\frac13+\frac15-\cdots.
```

Demikian juga nilai binomial yang diklasifikasikan pada .07: jika deret ujung konvergen, limit fungsi yang diwakilinya memberi jumlah.

Kebalikan teorema Abel **tidak berlaku** pada umumnya. Misalnya,

```math
\sum_{n=0}^{\infty}(-1)^nt^n=\frac1{1+t},\quad 0\leq t\lt 1.
```

Ruas kanan menuju $1/2$, tetapi deret numerik $1-1+1-\cdots$ tidak konvergen. Nilai $1/2$ adalah *jumlah Abel*, metode penjumlahan yang diperluas, bukan jumlah biasa.

### Hasil kali Cauchy di ujung

Misalkan $\sum a_n=A,\ \sum b_n=B$ masing-masing konvergen biasa, belum tentu absolut. Definisikan $c_n=\sum_{k=0}^na_kb_{n-k}$.

Bila $\sum c_n$ juga konvergen, jumlahnya harus $AB$. Sebab untuk $0\lt t\lt 1$ tiga deret pangkat terkait konvergen absolut dan persamaan Cauchy berlaku. Ambil $t\uparrow1$, lalu gunakan teorema Abel pada ketiganya.

Ini bukan jaminan bahwa deret $\sum c_n$ pasti konvergen. Contoh $a_n=b_n=(-1)^n/\sqrt{n+1}$: deret masing-masing konvergen bersyarat. Tetapi

```math
|c_n|=\sum_{k=0}^n\frac1{\sqrt{(k+1)(n-k+1)}}\geq\frac{n+1}{n+2}.
```

Maka suku hasil kali tidak mendekati nol dan tidak ada jumlah biasa.

### Mengapa tidak semua deret yang kontinu di dalam dapat diteruskan

Ambil $F(t)=-\ln(1-t)$ untuk $0\leq t\lt 1$. Ekspansinya $\sum_{n\geq1}t^n/n$ memiliki limit tak hingga saat $t\uparrow1$. Deret numerik di satu memang divergen.

Contoh yang lebih halus ialah jumlah parsial dengan frekuensi yang mengelompok. Pertimbangkan deret fungsi $\sum_{n\geq1}(x^{2n-1}-x^{2n})/n$. Untuk $|x|\lt 1$, jumlahnya adalah $-(1-x)\ln(1-x^2)/x$ (isi nol secara kontinu). Di $x=1$ setiap suku nol, dan fungsi interior menuju nol. Tetapi bila kita mengubah pengelompokan atau menilai deret fungsi yang tidak berupa satu deret pangkat, tidak cukup hanya memakai nama Abel: koefisien dan hipotesis harus diidentifikasi secara benar.

Sebagai pembanding yang lebih tajam terhadap perpindahan limit, ambil $\sum_{n=1}^\infty(1-t)t^{n-1}$ di $[0,1]$. Jumlahnya satu bila $t\lt 1$ dan nol di $t=1$. Tidak bertentangan dengan Abel, sebab setiap suku bukan koefisien tetap kali pangkat tunggal dan ekspansi sebagai satu deret pangkat melibatkan pembatalan berbeda di titik ujung. Jangan menganggap pengelompokan yang sah di interior tetap sah di batas.

## Hasil kali tak hingga, sinus Euler dan Wallis (CII13.10)

Istilah *hasil kali tak hingga* berarti limit hasil kali parsial, bukan tindakan mengalikan semua faktor sekaligus. Untuk faktor $b_n\gt 0$, kita sebut hasil kali konvergen dalam arti nonnol bila

```math
P_N=\prod_{n=1}^{N}b_n\longrightarrow P,\qquad 0\lt P\lt \infty.
```

Limit nol dicatat terpisah. Jika $P_N\to P\gt 0$, maka $b_N=P_N/P_{N-1}\to1$. Syarat ini perlu tetapi belum cukup; $b_n=1+1/n$ mempunyai hasil kali parsial $N+1$.

### Logaritma mengubah perkalian menjadi deret

Karena faktor positif,

```math
\ln P_N=\sum_{n=1}^{N}\ln b_n.
```

Kontinuitas log dan eksponensial membuktikan bahwa hasil kali menuju bilangan positif hingga jika dan hanya jika deret logaritma konvergen. Untuk $b_n=1+a_n$ dengan $a_n\geq0$, ini setara dengan konvergensi $\sum a_n$: jika $a_n\to0$, maka untuk $0\leq a_n\leq1$,

```math
\frac{a_n}{2}\leq\ln(1+a_n)\leq a_n.
```

Ketaksamaan berasal dari integral $1/(1+t)$ pada $[0,a_n]$. Jika $a_n$ tidak menuju nol, kedua syarat gagal.

Untuk $a_n\gt -1$ dengan tanda campuran, $\ln(1+a_n)$ tidak sekadar dapat diganti oleh $a_n$. Bila $\lvert a\rvert\leq1/2$, gunakan integral

```math
a-\ln(1+a)=\int_0^a\frac{t}{1+t}\,dt.
```

Untuk tanda positif ataupun negatif, hasil integral tak negatif dan berada di antara $a^2/3$ dan $a^2$. (Ganti $t=au$, lalu integralkan $a^2u/(1+au)$ untuk $0\leq u\leq1$.)

Konsekuensinya:

- Jika $\sum a_n$ konvergen, produk $\prod(1+a_n)$ konvergen nonnol tepat bila $\sum a_n^2$ konvergen.
- Jika $\sum a_n^2$ konvergen, produk nonnol setara dengan konvergensi $\sum a_n$.
- Jika hanya $\sum a_n$ konvergen bersyarat, produk bisa menuju nol. Ambil $a_n=(-1)^n/\sqrt n$ untuk $n\geq2$: jumlah biasa konvergen, tetapi jumlah kuadrat tak hingga, sehingga log produk menuju $-\infty$.

Tidak ada kontradiksi jika hasil kali tertentu konvergen nonnol walaupun $\sum a_n$ tidak konvergen; pilih misalnya $a_{2k-1}=1/\sqrt{k}$, $a_{2k}=-a_{2k-1}/(1+a_{2k-1})$. Pasangan faktor berproduk satu, hasil kali parsial menuju satu, tetapi jumlah pasangan $a_{2k-1}^2/(1+a_{2k-1})$ divergen.

### Hasil kali yang runtuh

Perhitungan pertama harus dilakukan secara terbatas.

```math
\prod_{n=2}^{N}\left(1-\frac1{n^2}\right)
=\prod_{n=2}^{N}\frac{n-1}{n}\frac{n+1}{n}
=\frac{N+1}{2N}.
```

Limitnya $1/2$. Contoh lain berasal dari identitas $(1-u)(1+u)=1-u^2$ yang diulangi:

```math
\prod_{j=0}^{N}(1+u^{2^j})=\frac{1-u^{2^{N+1}}}{1-u},\qquad |u|\lt 1.
```

Maka hasil kali tak hingga adalah $1/(1-u)$.

### Produk Euler lain: deret zeta dan bilangan prima

R7 hlm. 480–481 juga menghubungkan deret berpangkat dengan faktor prima. Untuk $s\gt 1$, deret positif $\zeta(s)=\sum_{n\geq1}n^{-s}$ konvergen melalui uji integral. Untuk himpunan terbatas bilangan prima, kalikan deret geometri $\sum_{k\geq0}p^{-ks}$. Produk terbatas itu, setelah dikembangkan, sama dengan jumlah $n^{-s}$ untuk semua bilangan bulat positif yang faktor primanya berada dalam himpunan tersebut, oleh faktorisasi prima unik dan konvergensi absolut.

Ketika himpunan prima bertambah mencakup prima hingga batas $M$, setiap bilangan bulat $1\leq n\leq M$ sudah ikut, dan jumlah produk tidak melebihi $\zeta(s)$. Teorema apit memberi identitas yang sah:

```math
\zeta(s)=\prod_{p\ \text{prima}}(1-p^{-s})^{-1},\qquad s\gt 1.
```

Jika hanya ada berhingga banyak prima, ekspansi geometri terbatas yang sama akan mencakup semua bilangan bulat bahkan untuk $s=1$. Setiap faktor masih memiliki jumlah hingga, bertentangan dengan divergensi harmonik. Ini merupakan pembuktian alternatif bahwa bilangan prima tak hingga banyaknya, bukan pernyataan tentang kelanjutan kompleks dari fungsi zeta.

### Produk sinus Euler

R7 Supplement VIII §3 menampilkan identitas klasik Euler

```math
\frac{\sin(\pi x)}{\pi x}
=\prod_{n=1}^{\infty}\left(1-\frac{x^2}{n^2}\right).
```

Di $x=0$, ruas kiri dipahami bernilai satu melalui limit. Kita bedakan dua pertanyaan.

Pertanyaan pertama: apakah produk kanan benar-benar ada? Untuk $|x|\leq M$ dan $n\gt \sqrt2M$, semua faktor positif dan $x^2/n^2\lt 1/2$. Karena

```math
\left\lvert\ln\left(1-\frac{x^2}{n^2}\right)\right\rvert
\leq\frac{2M^2}{n^2},
```

uji-M menjamin konvergensi seragam deret log ekor pada setiap interval terbatas. Eksponensialnya mendefinisikan produk ekor positif, kontinu, dengan konvergensi seragam; faktor awal hanyalah polinomial terbatas. Maka produk utuh kontinu dan konvergen seragam lokal, dengan nol persis pada bilangan bulat tak nol.

Pertanyaan kedua: apakah produk itu sama persis dengan fungsi sinus? Kesamaan himpunan nol saja tidak membuktikan kesamaan fungsi. Sebagai contoh, mengalikan fungsi sinus dengan $e^x$ tidak mengubah nolnya. Bahkan normalisasi di nol tidak cukup.

Identitas Euler digunakan di sini sebagai **teorema tambahan** dari rujukan, bukan disimpulkan hanya dari uji-M atau dari kesamaan nol. Pembuktian lengkap identitas dapat dilakukan melalui faktorisasi trigonometri terbatas beserta kontrol limit atau analisis kompleks yang lebih lanjut; pembuktian lengkap tersebut tidak diklaim di unit ini.

### Wallis sebagai konsekuensi

Substitusikan $x=1/2$ ke identitas Euler yang telah dinyatakan; $\sin(\pi/2)=1$. Maka

```math
\frac2\pi
=\prod_{n=1}^{\infty}\left(1-\frac1{4n^2}\right).
```

Ambil kebalikan karena limit positif:

```math
\frac{\pi}{2}
=\prod_{n=1}^{\infty}\frac{4n^2}{4n^2-1}
=\prod_{n=1}^{\infty}\frac{2n}{2n-1}\frac{2n}{2n+1}.
```

Bab 6 memperoleh produk Wallis secara independen dari integral pangkat sinus. Di sini kita melihat hubungan strukturalnya dengan identitas Euler; kita tidak menggunakan kesimpulan Wallis untuk mengklaim telah membuktikan seluruh identitas produk sinus.

### Epistemologi hasil kali

Sebuah identitas formal memberi petunjuk yang berguna, tetapi belum menjadi teorema. Keberadaan limit, nilai limit, serta domain tempat hasil itu berlaku adalah tiga pertanyaan berbeda. Khususnya, turunan logaritmik produk, penyamaan koefisien, dan penukaran limit masing-masing memerlukan legitimasi tambahan.

## Latihan bertingkat

Kerjakan tanpa melihat penyelesaian. Pada setiap deret pangkat, tuliskan interval validitas; pada soal hasil kali, sebutkan apakah limitnya nonnol.

### Geometri, logaritma, arctangen

1. Ekspansi $1/(3-2x)$ di nol.
2. Ekspansi $1/(2+x^2)$ di nol.
3. Ekspansi $\ln(4+x)$ di nol dan klasifikasikan ujung.
4. Ekspansi $\arctan(2x)$ dan klasifikasikan ujung.
5. Hitung $\sum_{n=1}^\infty (1/4)^n/n$.
6. Hitung $\sum_{n=0}^\infty (-1)^n/[3^{2n+1}(2n+1)]$.
7. Dua suku percepatan untuk $\ln(3/2)$ beserta batas galatnya.
8. Nyatakan jumlah $\sum_{n=1}^\infty x^n/[n(n+1)]$ pada $x=-1$.
9. Ekspansi $\arcsin(x/2)$ hingga orde lima.
10. Hitung $\int_0^{1/2}(1+t^3)^{-1}\,dt$ sampai dua suku beserta batas galat.

### Binomial

11. Hitung empat koefisien pertama $(1+x)^{3/2}$.
12. Hitung empat koefisien pertama $(1+x)^{-3}$.
13. Ekspansi $\sqrt{4+x}$ sampai orde tiga, radius dan ujung.
14. Ekspansi $(1-2x)^{-1/2}$ sampai orde tiga, radius dan ujung.
15. Klasifikasikan ujung untuk $\alpha=-3/4$.
16. Klasifikasikan ujung untuk $\alpha=1/4$.
17. Klasifikasikan ujung untuk $\alpha=-2$.
18. Jelaskan radius untuk $\alpha=4$ dan nilai di $x=-1$.
19. Perkirakan $\sqrt{1.2}$ sampai suku kubik dan beri batas galat berselang.
20. Buktikan bahwa $(1+x)^\alpha$ adalah solusi unik dari $(1+x)y'=\alpha y$, $y(0)=1$, pada $(-1,1)$.

### Aljabar lokal

21. Tulis sampai koefisien orde tiga $(1-x)^{-2}$ dengan hasil kali Cauchy.
22. Tulis sampai orde tiga kebalikan $2-x-x^2$.
23. Tulis sampai orde empat $\ln(1+x^2)$.
24. Tulis sampai orde tiga $e^{x+x^2}$.
25. Tulis deret $1/(2-x)$ berpusat di $1$ dan radius tepat.
26. Tulis deret $1/(1+x)$ berpusat di $1/2$ dan radius tepat.
27. Temukan koefisien $x^6$ dalam $\sin(x^2)$.
28. Apakah $1/(x+x^2)$ mempunyai deret pangkat biasa berpusat nol yang mewakilinya di sekitar nol?
29. Dengan deret pembangkit, pecahkan $w_0=0,w_1=1,w_n=5w_{n-1}-6w_{n-2}$.
30. Dua deret konvergen mempunyai nilai sama di $x=1/k$ untuk semua $k$ cukup besar. Buktikan koefisiennya sama.

### Abel

31. Hitung $\sum_{n=1}^{\infty}(-1)^{n-1}/n$ dengan teorema Abel.
32. Hitung $\sum_{n=0}^\infty(-1)^n/(2n+1)$.
33. Hitung $\sum_{n=1}^\infty 1/[n(n+1)]$ dengan limit deret pangkat.
34. Apakah $\sum_{n=0}^\infty(-2)^n$ mempunyai jumlah Abel dalam pengertian $t\uparrow1$?
35. Tentukan jumlah Abel dari $1-1+1-\cdots$; apakah konvergen biasa?
36. Tunjukkan deret $\sum x^n/n$ seragam pada $[-1,0]$, tetapi tidak pada $[0,1]$.
37. Jelaskan mengapa deret $\arctan x$ dapat seragam pada $[-1,1]$ tetapi deret turunannya gagal di ujung.
38. Misalkan $\sum a_n$ dan $\sum b_n$ konvergen bersyarat, hasil kali Cauchy juga konvergen. Tentukan jumlah Cauchy.
39. Buktikan identitas penjumlahan parsial untuk $\sum_{k=m}^na_kt^k$.
40. Mengapa Abel tidak dapat digunakan untuk menyatakan jumlah $\sum_{n=1}^\infty(-1)^n n$?

### Hasil kali

41. Hitung $\prod_{n=3}^\infty(1-1/n^2)$.
42. Hitung $\prod_{n=1}^\infty(1+1/[n(n+2)])$.
43. Hitung $\prod_{n=0}^\infty(1+(1/3)^{2^n})$.
44. Klasifikasikan $\prod_{n=2}^\infty(1-1/n)$.
45. Klasifikasikan $\prod_{n=1}^\infty(1+1/n^2)$ tanpa menghitung nilai.
46. Klasifikasikan $\prod_{n=2}^\infty(1+(-1)^n/n)$.
47. Klasifikasikan $\prod_{n=2}^\infty(1+(-1)^n/n^{1/3})$.
48. Buktikan bahwa faktor $1+a_n$ dengan $\sum |a_n|\lt \infty$ dan $a_n\gt -1$ memiliki produk nonnol.
49. Dengan identitas Euler yang dinyatakan, tentukan $\prod_{n=1}^\infty(1-1/[9n^2])$.
50. Jelaskan mengapa himpunan nol dan nilai di pusat tidak menentukan produk sinus.

## Penyelesaian latihan

1. Faktorkan $3$: $\frac13\sum_{n=0}^\infty(2x/3)^n$, $|x|\lt 3/2$; kedua ujung divergen.
2. Faktorkan $2$: $\frac12\sum_{n=0}^\infty(-x^2/2)^n$, $|x|\lt \sqrt2$; ujung berosilasi.
3. $\ln4+\sum_{n\geq1}(-1)^{n-1}(x/4)^n/n$, $-4\lt x\leq4$. Ujung kanan bersyarat, kiri divergen.
4. $\sum_{n\geq0}(-1)^n(2x)^{2n+1}/(2n+1)$, $|x|\leq1/2$. Kedua ujung bersyarat.
5. $-\ln(1-1/4)=\ln(4/3)$.
6. $\arctan(1/3)$.
7. $t=1/5$. Dua suku $2/5+2/(3\cdot125)=152/375$. Batas galat $2/(5^6(1-1/25))=1/7500$.
8. Dari bentuk tertutup dan Abel, $1-2\ln2$.
9. $\arcsin(x/2)=x/2+x^3/48+3x^5/1280+\cdots$; berlaku termasuk $|x|=2$ absolut.
10. Integrasikan geometri: $1/2-(1/2)^4/4=31/64$, galat paling besar $(1/2)^7/7=1/896$.
11. $1+3x/2+3x^2/8-x^3/16+\cdots$.
12. $1-3x+6x^2-10x^3+\cdots$.
13. $2+x/4-x^2/64+x^3/512+\cdots$, radius $4$, kedua ujung absolut.
14. $1+x+3x^2/2+5x^3/2+\cdots$, radius $1/2$; ujung $-1/2$ bersyarat, $1/2$ divergen.
15. Di $+1$ bersyarat, di $-1$ divergen.
16. Di kedua ujung absolut, dengan nilai $2^{1/4}$ dan nol.
17. Kedua ujung divergen; besar koefisien $n+1$.
18. Polinomial derajat empat, radius tak hingga dan nilainya nol di $-1$.
19. $1+1/10-1/200+1/2000=2191/2000$. Galat $\leq5(1/5)^4/128=1/16000$.
20. Turunkan $y(x)/(1+x)^\alpha$; turunan nol oleh persamaan diferensial. Nilai awal menetapkan konstanta satu.
21. Koefisien $n+1$ (jumlah $n+1$ pasangan yang masing-masing satu): $1+2x+3x^2+4x^3+\cdots$. Radius satu.
22. Rekurensi $2b_0=1$ dan $2b_n=b_{n-1}+b_{n-2}$, dengan indeks negatif nol. Maka $1/2+x/4+3x^2/8+5x^3/16+\cdots$.
23. Substitusi log: $x^2-x^4/2+\cdots$, $|x|\leq1$ (kedua ujung log 2 bersyarat).
24. Kalikan $e^x e^{x^2}$: $1+x+3x^2/2+7x^3/6+\cdots$; radius tak hingga.
25. Ambil $h=x-1$. Deret $\sum h^n$, $|h|\lt 1$.
26. Ambil $h=x-1/2$. Deret $(2/3)\sum(-2h/3)^n$, $|h|\lt 3/2$.
27. $\sin(x^2)=x^2-x^6/6+\cdots$, koefisien $-1/6$.
28. Tidak. Deret pangkat beradius positif mendefinisikan fungsi kontinu dan terbatas dekat pusat, sedangkan fungsi ini tak terbatas saat $x\to0$.
29. $W(x)=x/(1-5x+6x^2)=1/(1-3x)-1/(1-2x)$. Jadi $w_n=3^n-2^n$. Pengumpulan koefisien sah lokal, atau hasil diverifikasi dengan rekurensi.
30. Selisih deret, jika tak nol, memiliki koefisien pertama tak nol $d_m$. Bagi dengan $x^m$ untuk $x\ne0$, lalu limit mendekati nol memberi $d_m\ne0$. Karena selisih bernilai nol pada $1/k$, kontradiksi.
31. Deret log konvergen di satu oleh uji berselang. Abel dan kontinuitas log memberi $\ln2$.
32. Abel pada arctangen memberikan $\pi/4$.
33. Bentuk $1+(1/x-1)\ln(1-x)$ menuju satu dari kiri; deret ujung konvergen absolut. Jadi jumlah satu.
34. Tidak dalam pengertian ini. $\sum(-2t)^n$ hanya konvergen untuk $0\leq t\lt 1/2$; fungsi rasional dapat dilanjutkan ke satu, tetapi tidak mendefinisikan jumlah Abel.
35. $1/2$, bukan jumlah biasa karena jumlah parsial berganti antara satu dan nol.
36. Di kiri, pakai Abel pada koefisien $(-1)^n/n$ dengan $t=-x$. Di kanan fungsi deret tidak terdefinisi di satu sebagai jumlah hingga; bahkan di $[0,1)$ tidak seragam karena jumlah limit tak terbatas dan semua jumlah parsial terbatas.
37. Gunakan Abel pada dua ujung dan gabungkan kedua separuh. Deret turunannya $\sum(-1)^nx^{2n}$ di $\pm1$ memiliki suku besar satu, gagal syarat perlu. Teorema turunan lokal hanya berlaku di bagian dalam.
38. Jika jumlah masing-masing $A,B$, maka jumlah Cauchy $AB$; gunakan perkalian absolut untuk $t\lt 1$ dan tiga teorema Abel.
39. Definisikan $A_j$ sebagai jumlah dari $m$ sampai $j$. Ganti $a_j=A_j-A_{j-1}$ (dengan $A_{m-1}=0$), lalu geser indeks dan kelompokkan; hasilnya $A_nt^n+\sum_{j=m}^{n-1}A_j(t^j-t^{j+1})$.
40. Deret biasa divergen karena suku tidak menuju nol, sehingga hipotesis Abel gagal. Bahkan bila jumlah Abel melalui fungsi rasional ada, itu tidak menjadikannya jumlah biasa.
41. Produk mulai $n=2$ adalah $1/2$; bagi dengan $3/4$, hasil $2/3$.
42. Faktor $(n+1)^2/[n(n+2)]$. Produk parsial $2(N+1)/(N+2)$ menuju dua.
43. Gunakan faktorisasi berulang: hasil $1/(1-1/3)=3/2$.
44. Produk parsial $\prod_{n=2}^{N}(n-1)/n=1/N$ menuju nol, bukan konvergensi nonnol.
45. $\sum 1/n^2$ konvergen, sehingga produk nonnol hingga.
46. $\sum (-1)^n/n$ konvergen dan jumlah kuadrat konvergen, maka produk nonnol.
47. Jumlah berselang konvergen tetapi jumlah $n^{-2/3}$ divergen. Log produk menuju $-\infty$, sehingga produk menuju nol.
48. Akhirnya $|a_n|\leq1/2$ dan $|\ln(1+a_n)|\leq2|a_n|$, maka deret log absolut konvergen. Faktor awal positif sehingga limit produk nonnol.
49. Substitusi $x=1/3$ ke identitas Euler: $\sin(\pi/3)/(\pi/3)=3\sqrt3/(2\pi)$.
50. Contoh $F(x)$ dan $e^xF(x)$ memiliki nol dan nilai di nol sama, tetapi bukan fungsi sama. Konvergensi produk dan kecocokan nol belum cukup untuk identitas.

## Evaluasi mandiri

1. Dapatkan deret $\ln[(2+x)/(2-x)]$, wilayah dan perilaku ujung.
2. Perkirakan $\arctan(1/2)$ dengan tiga suku serta batas galat eksak.
3. Deret binomial $(1+x)^{-2/3}$: buktikan radius dan klasifikasi kedua ujung.
4. Turunkan sampai orde tiga $(1-x^2)^{1/2}/(1+x)$.
5. Hitung koefisien $h^3$ dari deret $1/(2-x)$ dengan $h=x+1$ dan radius tepat.
6. Buktikan eksistensi lokal deret pangkat $1/(1-x-x^2)$ tanpa sekadar menulis rekurensi formal.
7. Buktikan teorema Abel dengan mengendalikan ekor, termasuk $t=1$.
8. Evaluasi $\sum_{n\geq1}(-1)^{n-1}/[n(n+1)]$.
9. Putuskan konvergensi nonnol $\prod_{n\geq2}(1+(-1)^n/n^{3/4})$ dan bandingkan eksponen $1/4$.
10. Dengan menggunakan teorema Euler, deduksi Wallis, sambil menjelaskan bagian manakah yang hanya membuktikan keberadaan produk dan bukan identitas dengan sinus.

## Penyelesaian evaluasi

1. Ambil $t=x/2$. Deret adalah $2\sum_{k\geq0}(x/2)^{2k+1}/(2k+1)$ untuk $|x|\lt 2$. Di kanan deret harmonik ganjil divergen positif, di kiri divergen negatif. Fungsi real log yang dituliskan juga hanya terdefinisi pada interval tersebut.
2. $1/2-1/24+1/160=223/480$. Suku berikutnya negatif; galat $\leq1/896$.
3. Rekurensi memberi limit rasio besar satu untuk koefisien, sehingga radius satu. Besar koefisien sebanding $n^{-1/3}$, tanda akhirnya berselang. Di $+1$ bersyarat dan jumlah $2^{-2/3}$ oleh Abel; di $-1$ tanda tetap dan jumlah divergen.
4. Binomial memberi $1-x^2/2+\cdots$, geometri memberi $1-x+x^2-x^3+\cdots$. Kalikan untuk mendapatkan $1-x+x^2/2-x^3/2+\cdots$ pada $|x|\lt 1$.
5. $2-x=3-h$. Deret $(1/3)\sum(h/3)^n$ memiliki koefisien $1/81$ pada $h^3$ dan radius tiga.
6. Tulis $U=x+x^2$. Pada $|x|\leq1/3$, jumlah absolut koefisien $U$ berbobot $\leq4/9\lt 1$. Maka $\sum_{k\geq0}U^k$ konvergen absolut sebagai kumpulan koefisien dan dapat disusun kembali. Ini memberi deret pangkat lokal yang mewakili kebalikan; rekurensi sesudahnya menentukan Fibonacci sesuai koefisien.
7. Untuk ekor $m$ sampai $n$, definisikan $A_k=\sum_{j=m}^ka_j$. Cauchy mengendalikan seluruh $|A_k|\lt \varepsilon$ bila $m$ cukup besar. Identitas penjumlahan parsial menghasilkan batas $\varepsilon[t^n+\sum(t^k-t^{k+1})]=\varepsilon t^m\leq\varepsilon$ secara seragam pada $[0,1]$. Limit seragam dari polinomial kontinu adalah kontinu, maka jumlah di satu sama dengan limit kiri.
8. Gunakan latihan 8 dengan tanda terbalik; hasil $2\ln2-1$.
9. Kedua jumlah $a_n$ konvergen bersyarat dengan uji berselang. Eksponen $3/4$ memberi jumlah kuadrat berpangkat $3/2$ konvergen sehingga produk nonnol. Eksponen $1/4$ memberi jumlah kuadrat berpangkat $1/2$ divergen, sehingga produk menuju nol.
10. Ekor log produk sinus pada $|x|\leq M$ dibatasi oleh $2M^2/n^2$ dan konvergen seragam. Itu hanya membuktikan keberadaan produk dan kontinuitas. Dengan identitas Euler sebagai teorema tambahan, substitusi $x=1/2$ memberi $2/\pi=\prod(1-1/(4n^2))$. Karena limit nonnol, ambil kebalikan untuk memperoleh $\pi/2=\prod (2n)^2/((2n-1)(2n+1))$.

## Referensi dan batas pembuktian

- [R4] Michael Spivak, *Calculus*, edisi 4, hlm. 488–489 (deret fungsi dasar), 493–498 (hasil kali Cauchy, binomial, penjumlahan parsial, produk), 510–516 (pembuktian lokal dan aljabar deret), 517–523 (keluarga latihan log, arctangen, arcsin, binomial, koefisien, Fibonacci, kebalikan dan Abel). Bagian ini menggunakan bukti persamaan diferensial pada hlm. 518–519 sebagai alternatif pembuktian sisa Taylor pada hlm. 495. Syarat titik tak nol dalam keunikan dari urutan nol dinyatakan secara eksplisit; tanpa syarat itu klaim umum tidak benar.
- [R6] Mark Zegarelli, *Calculus II For Dummies*, hlm. 283–304, khususnya 286–290 dan 299–304. Sumber memberi intuisi deret, geometri, interval, representasi dan aproksimasi. Pernyataan hlm. 298–301 bahwa konvergensi Taylor saja menjamin representasi fungsi diperbaiki: diperlukan pembuktian sisa menuju nol atau identitas fungsi lain yang sah.
- [R7] Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi 2, Supplement VIII §3, hlm. 472–482. Produk sinus Euler pada hlm. 482 digunakan sebagai teorema tambahan; di sini konvergensi produk dibuktikan tersendiri. Bukti lengkap kesamaan produk dengan sinus bukan bagian yang diklaim selesai pada naskah ini; kaitan dengan Wallis diberikan tanpa berpura-pura bahwa kecocokan nol cukup.

Semua contoh dan latihan di atas dikembangkan secara mandiri. Penerapan pada deret bilangan kompleks dipisahkan ke bab berikut yang secara khusus memperkenalkan analisis kompleks elementer.
