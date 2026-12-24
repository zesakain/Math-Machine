# Bab PC 4.1 C — Pertumbuhan polinomial, interpolasi, dan beda berhingga

Sebuah polinomial dapat digunakan untuk dua tujuan yang tampak bertentangan. Kita dapat mempelajari bagaimana nilainya tumbuh sangat jauh dari titik asal. Kita juga dapat membuat polinomial yang tepat melewati beberapa titik yang berdekatan.

Dalam bab ini, kita membuktikan kedua kemampuan tersebut, lalu memeriksa keterbatasannya. Kecocokan dengan data tertentu tidak memberikan hak untuk mengabaikan perilaku di luar data itu.

## 1. Mengapa suku utama mendominasi?

**Kredit sumber:** R4, Michael Spivak, *Calculus* edisi keempat (2008), Bab 4 hlm. 60–65; R7, Courant–Robbins, revisi Ian Stewart, *What Is Mathematics?* edisi kedua (1996), Bab VI §§2–3 hlm. 289–310; R1, Serge Lang, *Basic Mathematics* (1971), §§13.2–13.3 hlm. 318–333.

Misalkan $P$ polinomial real bukan nol dengan derajat $n\ge1$:

```math
P(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0,\qquad a_n\ne0.
```

Suku $a_nx^n$ disebut **suku utama** atau suku berderajat tertinggi (*leading term*). Bilangan $a_n$ adalah koefisien utama.

Kata *dominasi* di sini tidak menyatakan bahwa suku lain dapat langsung dihapus. Maksudnya adalah bahwa relatif terhadap suku utama, pengaruh gabungan suku lain dapat dibuat sekecil yang diinginkan dengan memilih $\lvert x\rvert$ cukup besar.

### 1.1 Menulis bagian utama dan sisanya

Ambil contoh:

```math
P(x)=3x^4-5x^3+7x-2.
```

Bagian utama adalah $3x^4$, dan sisanya $R(x)=-5x^3+7x-2$. Pada $x=1$, bagian utama tiga, tetapi sisanya nol. Pada $x=2$, bagian utama 48 dan sisanya $-28$; sisanya belum dapat diabaikan.

Untuk $x=100$, bagian utama $300\,000\,000$ dan besar sisa sekitar lima juta. Bagian utama jauh lebih besar, walaupun selisih absolut tetap besar. Ini menunjukkan mengapa kita perlu membedakan galat absolut dari galat relatif.

### 1.2 Batas untuk semua masukan yang cukup besar

Secara umum tulis:

```math
R(x)=a_{n-1}x^{n-1}+\cdots+a_0.
```

Definisikan konstanta tak negatif:

```math
C=\sum_{k=0}^{n-1}\lvert a_k\rvert.
```

Jika $\lvert x\rvert\ge1$, maka untuk setiap $0\le k\le n-1$:

```math
\lvert x\rvert^k\le\lvert x\rvert^{n-1}.
```

Dengan ketaksamaan segitiga:

```math
\begin{aligned}
\lvert R(x)\rvert
&\le\sum_{k=0}^{n-1}\lvert a_k\rvert\lvert x\rvert^k\\
&\le C\lvert x\rvert^{n-1}.
\end{aligned}
```

Karena suku utama bukan nol pada $\lvert x\rvert\ge1$, kita bisa membaginya:

```math
\left\lvert\frac{R(x)}{a_nx^n}\right\rvert
\le\frac{C}{\lvert a_n\rvert\lvert x\rvert}.
```

Ini batas matematis yang berlaku untuk semua masukan dengan besar mutlak sedikitnya satu. Tidak bergantung pada sketsa atau pengamatan beberapa titik.

### 1.3 Membuat rasio mendekati satu

Dari $P(x)=a_nx^n+R(x)$, diperoleh:

```math
\left\lvert\frac{P(x)}{a_nx^n}-1\right\rvert
\le \frac{C}{\lvert a_n\rvert\lvert x\rvert}.
```

Jika toleransi yang kita inginkan adalah $\varepsilon>0$, pilih $\lvert x\rvert>\max\{1,C/(\lvert a_n\rvert\varepsilon)\}$. Batas kanan menjadi lebih kecil dari $\varepsilon$; jika $C=0$, perbedaannya sudah nol.

Dengan bahasa limit yang akan diformalkan pada bab berikutnya, rasio $P(x)/(a_nx^n)$ mendekati satu ketika $\lvert x\rvert$ membesar tanpa batas. Kita telah membuktikan versi toleransi secara aljabar, bukan hanya mengucapkan bahwa suku utama lebih besar.

Untuk contoh $P(x)=3x^4-5x^3+7x-2$, jumlah nilai mutlak koefisien sisa adalah $C=14$. Agar galat relatif terhadap suku utama kurang dari satu persen, cukup ambil $\lvert x\rvert>14/(3\cdot0.01)$, yakni lebih dari $466\frac23$.

Ambang itu tidak harus merupakan ambang terkecil. Kita mencari jaminan yang dapat dibuktikan tanpa mengetahui nilai persis semua masukan.

### 1.4 Dominasi relatif bukan selisih absolut kecil

Pertimbangkan $Q(x)=x^3+100x^2$. Untuk masukan besar, rasionya terhadap $x^3$ adalah $1+100/x$, yang mendekati satu.

Namun selisih absolutnya dari suku utama adalah $100x^2$, yang membesar. Jadi polinomial dan suku utama mungkin mempunyai skala pertumbuhan sama secara relatif tetapi tetap berbeda sangat jauh dalam nilai absolut.

Perbedaan ini penting ketika nanti kita membahas asimtot. Selisih relatif kecil tidak membuktikan bahwa jarak vertikal grafik dari suatu garis atau kurva mendekati nol.

## 2. Tanda dan perilaku ujung grafik

Perilaku ujung (*end behavior*) menjelaskan arah nilai fungsi ketika masukan bergerak sangat jauh ke kanan atau ke kiri.

### 2.1 Tanda pada kedua ujung

Ambil $\lvert x\rvert>\max\{1,2C/\lvert a_n\rvert\}$. Dari batas bagian sebelumnya:

```math
\left\lvert\frac{P(x)}{a_nx^n}-1\right\rvert<\frac12.
```

Maka rasio $P(x)/(a_nx^n)$ berada di antara $1/2$ dan $3/2$, sehingga positif. Dengan demikian $P(x)$ dan suku utamanya mempunyai tanda yang sama untuk semua masukan di luar ambang tersebut.

Bahkan kita memperoleh batas besar:

```math
\lvert P(x)\rvert>\frac{\lvert a_n\rvert}{2}\lvert x\rvert^n.
```

Bagi setiap batas besar $M>0$, pilih $\lvert x\rvert$ lebih besar pula dari $(2M/\lvert a_n\rvert)^{1/n}$. Maka $\lvert P(x)\rvert>M$.

Inilah arti pertumbuhan tanpa batas dalam hal ini: sebesar apa pun batas yang ditentukan terlebih dahulu, kita dapat melampauinya secara terjamin dengan masukan yang cukup jauh.

### 2.2 Empat pola umum

Untuk $x$ jauh ke kanan, $x^n>0$, sehingga tanda polinomial mengikuti tanda $a_n$.

Untuk $x$ jauh ke kiri, tanda $x^n$ positif bila $n$ genap dan negatif bila $n$ ganjil.

| Derajat | Tanda koefisien utama | Ujung kiri | Ujung kanan |
| --- | --- | --- | --- |
| Genap (derajat positif) | Positif | menuju $+\infty$ | menuju $+\infty$ |
| Genap (derajat positif) | Negatif | menuju $-\infty$ | menuju $-\infty$ |
| Ganjil | Positif | menuju $-\infty$ | menuju $+\infty$ |
| Ganjil | Negatif | menuju $+\infty$ | menuju $-\infty$ |

Istilah “menuju $+\infty$” berarti nilai akhirnya melebihi setiap batas real yang telah ditetapkan, bukan bahwa fungsi bernilai suatu bilangan real bernama tak hingga. “Menuju $-\infty$” adalah pasangan arah negatifnya.

Tabel berlaku untuk derajat positif. Polinomial konstan, termasuk polinomial nol, tetap pada satu ketinggian di seluruh real.

### 2.3 Terbatas dan tidak terbatas

Suatu fungsi $f$ disebut terbatas jika terdapat $B\ge0$ sehingga $\lvert f(x)\rvert\le B$ bagi setiap masukan dalam domain. Terbatas dari atas berarti ada $B$ dengan $f(x)\le B$; terbatas dari bawah berarti ada $A$ dengan $f(x)\ge A$.

Setiap polinomial berderajat positif **tidak terbatas** pada seluruh real, karena besar nilainya akhirnya melebihi setiap batas.

Tetapi sebuah polinomial berderajat genap dan koefisien utama positif terbatas dari bawah. Buktinya, pilih ambang $T\ge1$ yang menjamin $P(x)>0$ untuk $\lvert x\rvert>T$. Untuk bagian tengah $\lvert x\rvert\le T$, gunakan batas berikut:

```math
\lvert P(x)\rvert
\le\sum_{k=0}^n\lvert a_k\rvert T^k=B.
```

Maka $P(x)\ge-B$ pada bagian tengah, dan juga di luar bagian tengah karena nilainya positif. Jadi $-B$ merupakan batas bawah global. Dengan mengganti tanda $P$, terbukti bahwa polinomial berderajat genap dengan koefisien utama negatif terbatas dari atas.

Untuk derajat ganjil, kedua arah nilai tak hingga berlainan tanda, sehingga fungsi tidak terbatas dari atas maupun dari bawah.

Kita belum membuktikan bahwa suatu batas terbaik benar-benar dicapai oleh fungsi, misalnya bahwa polinomial berderajat genap dengan koefisien utama positif memiliki suatu titik minimum. Itu memerlukan sifat kontinu dan teorema nilai ekstrem, yang akan dipelajari secara formal. Jangan menyamakan keberadaan batas dengan keberadaan titik yang mencapai batas tersebut.

### 2.4 Membandingkan dua polinomial

Jika $P,Q$ bukan nol, dengan derajat $m,n$ dan koefisien utama $a,b$, maka untuk $\lvert x\rvert$ cukup besar keduanya mempunyai tanda yang sama dengan suku utama masing-masing.

Kita dapat menulis:

```math
\frac{P(x)}{Q(x)}
=\frac{a}{b}x^{m-n}
 \frac{P(x)/(ax^m)}{Q(x)/(bx^n)}.
```

Kedua rasio kecil di ruas kanan mendekati satu, dan penyebutnya akhirnya tidak nol. Karena itu:

- Jika $m<n$, rasio $P/Q$ mendekati nol.
- Jika $m=n$, rasio $P/Q$ mendekati $a/b$.
- Jika $m>n$, besar mutlak rasio akhirnya membesar tanpa batas, dengan tanda mengikuti $(a/b)x^{m-n}$.

Alasan intuitif dan aljabarnya sama: rasio terakhir dapat dibatasi dekat satu, misalnya antara $1/3$ dan $3$, dengan memilih kedua rasio individual berada antara $1/2$ dan $3/2$. Pada kasus derajat sama, jika bagian normalisasi ditulis $1+r$ dan $1+s$, selisih dari satu adalah $(r-s)/(1+s)$, yang besar mutlaknya dibatasi $2(\lvert r\rvert+\lvert s\rvert)$ saat $\lvert s\rvert<1/2$. Karena $r,s$ dapat dibuat sekecil yang diperlukan, hasil itu sah.

Ini merupakan pengantar rasio pertumbuhan. Analisis domain rasional, lubang dan asimtot akan diperdalam di bab selanjutnya.

### 2.5 Perilaku ujung tidak menentukan seluruh grafik

Polinomial berikut memiliki derajat dan suku utama sama:

```math
F(x)=x^4,\qquad G(x)=x^4-10x^2+9.
```

Keduanya menuju nilai positif tanpa batas pada kedua ujung. Tetapi $F$ memiliki satu akar real berbeda, yaitu nol. Sedangkan $G=(x^2-1)(x^2-9)$ memiliki empat akar real berbeda, yaitu $-3,-1,1,3$.

Contoh itu menunjukkan bahwa perilaku ujung tidak menentukan jumlah akar, titik balik, atau bentuk interior. R4 memberi gambaran umum mengenai kemungkinan puncak dan lembah polinomial pada hlm. 61, tetapi pembuktian yang berkaitan dengan turunan sengaja ditunda di sana. Kita pun tidak mengklaim suatu jumlah maksimum titik balik berdasarkan perkiraan gambar.

Untuk sketsa awal, gunakan perilaku ujung bersama akar yang diketahui, tanda antarakar, dan beberapa nilai terpilih. Sifat yang belum dibuktikan harus tetap dibedakan dari hasil aljabar.

## 3. Interpolasi Lagrange: menyusun polinomial dari titik data

**Kredit sumber:** R4 Bab 3 soal 6 hlm. 49 (PDF 68), serta soal 7 hlm. 49–50 (PDF 68–69) untuk teorema faktor dan batas akar. R1 §13.2 hlm. 318–322 memberikan prasyarat keunikan dan batas akar.

Kita telah mempelajari interpolasi linear dari dua titik. Bagaimana jika terdapat tiga, empat, atau lebih titik data?

Diberikan $n$ masukan real yang berbeda:

```math
x_1,x_2,\ldots,x_n.
```

Untuk masing-masing masukan diketahui hasil:

```math
y_1,y_2,\ldots,y_n.
```

Kita mencari polinomial $P$ yang memenuhi $P(x_i)=y_i$ bagi setiap $i$.

**Interpolasi** menyusun fungsi yang cocok dengan data pada titik yang diberikan; istilah ini telah kita kenal dari interpolasi linear. **Lagrange** adalah nama Joseph-Louis Lagrange, yang digunakan sebagai eponim untuk formula di bawah ini. Nama formula bukan pengganti pembuktiannya.

### 3.1 Fungsi basis: satu titik aktif, lainnya nol

Untuk setiap indeks $i$, kita ingin membuat polinomial $L_i$ yang bernilai satu pada $x_i$ dan nol pada semua $x_j$ lain.

Mulailah dengan hasil kali:

```math
\prod_{\substack{1\le j\le n\\j\ne i}}(x-x_j).
```

Simbol $\prod$ (huruf Yunani pi besar) berarti hasil kali, sebagaimana $\sum$ berarti jumlah. Batas indeks menentukan faktor yang harus dikalikan; indeks $j=i$ dikeluarkan.

Jika kita memasukkan $x=x_k$ untuk $k\ne i$, salah satu faktor ialah $x_k-x_k=0$. Seluruh hasil kali nol.

Jika $x=x_i$, semua faktor tidak nol karena masukan berbeda. Jadi kita dapat membagi dengan nilai hasil kali di $x_i$ untuk mendapatkan nilai satu.

```math
\boxed{
L_i(x)=\prod_{\substack{1\le j\le n\\j\ne i}}
\frac{x-x_j}{x_i-x_j}.
}
```

Tepat $n-1$ faktor linear ada pada produk itu. Penyebut merupakan konstanta bukan nol. Maka $L_i$ berderajat tepat $n-1$.

Ketika $n=1$, hasil kali kosong didefinisikan satu, sehingga $L_1=1$ dan rumus tetap berlaku.

### 3.2 Menggabungkan fungsi basis

Kita telah memperoleh:

```math
L_i(x_k)=
\begin{cases}
1,&i=k,\\
0,&i\ne k.
\end{cases}
```

Kalikan setiap fungsi basis dengan hasil yang ingin ditempatkan pada titiknya. Kemudian jumlahkan.

```math
\boxed{P(x)=\sum_{i=1}^n y_i L_i(x).}
```

Masukkan $x=x_k$. Semua suku dengan indeks selain $k$ hilang, dan suku yang tersisa adalah $y_kL_k(x_k)=y_k$.

Jadi formula tersebut membuktikan keberadaan polinomial interpolasi.

Karena setiap basis berderajat $n-1$, jumlahnya berderajat **paling tinggi** $n-1$. Derajatnya bisa lebih rendah jika koefisien pangkat tertinggi saling menghapus, atau jika semua hasil nol. Inilah batas yang perlu disebut ketika membaca instruksi sumber tentang derajat $n-1$.

### 3.3 Contoh tiga masukan berbeda

Diberikan data $(-1,4),(1,2),(3,8)$. Karena ada tiga masukan berbeda, kita mencari polinomial berderajat paling tinggi dua.

Untuk masukan $-1$, fungsi basis:

```math
L_1(x)=\frac{(x-1)(x-3)}{(-1-1)(-1-3)}
      =\frac{(x-1)(x-3)}8.
```

Untuk masukan $1$:

```math
L_2(x)=\frac{(x+1)(x-3)}{(1+1)(1-3)}
      =-\frac{(x+1)(x-3)}4.
```

Untuk masukan $3$:

```math
L_3(x)=\frac{(x+1)(x-1)}{(3+1)(3-1)}
      =\frac{(x+1)(x-1)}8.
```

Gabungkan hasil yang bersesuaian:

```math
\begin{aligned}
P(x)&=4L_1(x)+2L_2(x)+8L_3(x)\\
 &=\frac{(x-1)(x-3)}2
   -\frac{(x+1)(x-3)}2
   +(x+1)(x-1)\\
 &=-(x-3)+x^2-1\\
 &=x^2-x+2.
\end{aligned}
```

Periksa ketiga titik:

```math
P(-1)=4,\qquad P(1)=2,\qquad P(3)=8.
```

Proses ini tidak menebak koefisien. Setiap bagian memiliki tugas untuk satu titik, dan gabungan akhirnya menyelesaikan semua tugas sekaligus.

### 3.4 Kasus derajat lebih rendah

Untuk data $(0,2),(2,8),(5,17)$, tiga titik berada pada garis $y=3x+2$.

Formula Lagrange dari tiga titik akan menghasilkan polinomial derajat paling tinggi dua, tetapi hasilnya harus sama dengan $3x+2$. Koefisien kuadrat akan hilang, karena polinomial derajat satu sudah memenuhi seluruh data.

Jika semua hasil sama, fungsi konstan dapat menjadi interpolator. Jika semua hasil nol, jawabannya polinomial nol dalam kelas derajat paling tinggi $n-1$.

Dengan demikian jumlah titik menentukan batas derajat yang menjamin keberadaan dan keunikan, bukan derajat persis solusi pada semua kumpulan data.

### 3.5 Keunikan dengan batas derajat

Andaikan $P$ dan $Q$ keduanya polinomial berderajat paling tinggi $n-1$ yang cocok dengan data $n$ titik berbeda.

Definisikan $S=P-Q$. Ia juga berderajat paling tinggi $n-1$, jika bukan nol. Tetapi bagi setiap $x_i$:

```math
S(x_i)=P(x_i)-Q(x_i)=y_i-y_i=0.
```

Jadi $S$ memiliki sedikitnya $n$ akar berbeda.

Dari teorema akar yang telah kita buktikan di Basic Math, polinomial bukan nol berderajat $d$ mempunyai paling banyak $d$ akar berbeda. Ringkasnya, setiap akar yang berbeda memungkinkan kita mengeluarkan satu faktor linear melalui teorema faktor; setiap pengeluaran faktor mengurangi derajat satu, dan faktor dari akar lain bukan nol pada akar yang sedang dipertimbangkan.

Maka suatu polinomial bukan nol berderajat paling tinggi $n-1$ tidak mungkin memiliki $n$ akar berbeda. Jadi $S$ harus identik nol, dan $P=Q$ sebagai fungsi.

Hasilnya:

```math
\boxed{\text{Pada }n\text{ masukan berbeda, ada tepat satu interpolator berderajat }\le n-1.}
```

Jika batas derajat dihapus, bukan hanya satu polinomial yang cocok. Keunikan tadi tidak dapat dipindahkan ke kelas yang lebih besar tanpa pembuktian tambahan.

### 3.6 Mengapa masukan harus berbeda?

Jika $x_i=x_j$ tetapi $y_i\ne y_j$, data itu meminta satu fungsi mempunyai dua hasil berbeda pada satu masukan. Tidak ada fungsi yang dapat memenuhi semua data tersebut.

Jika $x_i=x_j$ dan $y_i=y_j$, data kedua hanyalah pengulangan syarat yang sama. Hilangkan pengulangan sebelum menerapkan formula Lagrange.

Pada kedua kasus, memasukkannya begitu saja ke formula menghasilkan penyebut nol. Ini bukan masalah pembulatan; asumsi matematis formula telah dilanggar.

## 4. Beda berhingga dan pola barisan polinomial

**Kredit sumber:** R7 Appendix, Arithmetic and Algebra, soal 5–6 hlm. 525–526 (PDF 550–551), dibaca melalui OCR dan audit. R4 Bab 3 soal 6–7 hlm. 49–50 untuk kaitan interpolasi dan batas akar.

Misalkan kita mengamati polinomial pada masukan yang jaraknya tetap, misalnya bilangan asli berturut-turut. Alih-alih langsung membandingkan seluruh rumus, kita dapat mempelajari selisih hasil bertetangga.

**Beda berhingga** (*finite difference*) berarti selisih yang dihitung dengan langkah tertentu, bukan langkah yang telah mencapai nol. Istilah ini adalah operasi diskret; ia berbeda dari turunan.

### 4.1 Menghitung tabel beda

Ambil $P(x)=2x^2+x+3$. Evaluasi untuk masukan nol sampai empat.

| $x$ | $P(x)$ | Beda pertama | Beda kedua |
| --- | --- | --- | --- |
| $0$ | $3$ | $3$ | $4$ |
| $1$ | $6$ | $7$ | $4$ |
| $2$ | $13$ | $11$ | $4$ |
| $3$ | $24$ | $15$ | |
| $4$ | $39$ | | |

Pada baris $x=0$, beda pertama $P(1)-P(0)=6-3=3$. Pada baris berikutnya, beda pertama $P(2)-P(1)=13-6=7$.

Beda kedua adalah selisih antara beda pertama bertetangga: $7-3=4$, $11-7=4$, dan $15-11=4$. Semuanya konstan.

Polanya tidak kebetulan. Mari kita buktikan dengan rumus umum.

### 4.2 Operator beda dan penurunan derajat

Operator beda maju dengan langkah $h\ne0$ didefinisikan sebagai:

```math
(\Delta_hP)(x)=P(x+h)-P(x).
```

Kata operator berarti aturan yang mengubah sebuah fungsi menjadi fungsi lain. Kita dapat menerapkannya berulang kali:

```math
\Delta_h^2P=\Delta_h(\Delta_hP),\qquad
\Delta_h^3P=\Delta_h(\Delta_h^2P).
```

Pangkat pada simbol $\Delta_h$ dalam konteks ini berarti pengulangan operasi, bukan menguadratkan nilai beda.

Ambil polinomial dengan derajat $n\ge1$ dan koefisien utama $a_n$.

Gunakan teorema binomial untuk suku tertinggi:

```math
(x+h)^n-x^n
=nhx^{n-1}+\binom n2h^2x^{n-2}+\cdots+h^n.
```

Untuk $n=1$, hasilnya hanya $h$. Secara umum, suku dari bagian $x^n$ saling menghapus, sementara koefisien utama yang tersisa adalah $nh$ pada pangkat $n-1$.

Selisih dari semua suku asli yang berderajat lebih rendah mempunyai derajat paling tinggi $n-2$ (atau merupakan polinomial nol). Mereka tidak dapat menghapus suku baru $na_nhx^{n-1}$, karena $n,a_n,h$ tidak nol.

Jadi:

```math
\deg(\Delta_hP)=n-1,
\qquad
\text{koefisien utamanya }na_nh.
```

Untuk polinomial konstan, beda pertamanya identik nol. Ini kasus terpisah, sebab derajat polinomial nol tidak kita tetapkan sebagai bilangan asli.

### 4.3 Beda berulang dan konstanta

Terapkan hasil penurunan derajat secara berulang. Jika derajat awal $n$, setelah $k\le n$ operasi beda, koefisien utama menjadi:

```math
n(n-1)\cdots(n-k+1)a_nh^k.
```

Derajatnya $n-k$. Khususnya setelah $n$ operasi, kita memperoleh polinomial konstan bukan nol:

```math
\boxed{\Delta_h^nP=n!a_nh^n.}
```

Setelah satu operasi tambahan, hasilnya identik nol:

```math
\Delta_h^{n+1}P=0.
```

Untuk langkah satu dan polinomial $x^2$, beda kedua adalah $2!=2$. Untuk $x^3$, beda ketiga $3!=6$. Untuk $x^k$, beda ke-$k$ adalah $k!$, bukan nol, dan beda ke-$(k+1)$ nol.

Itulah arti barisan aritmetika tingkat lebih tinggi dalam R7: beda pertama tetap pada tingkat satu, beda kedua tetap pada tingkat dua, dan seterusnya. Agar menyebut tingkat **tepat** $k$, beda ke-$k$ harus konstan tidak nol. Jika ia nol, tingkat aktual lebih rendah.

Untuk polinomial $c_0+c_1x+\cdots+c_kx^k$, barisan nilainya pada masukan bulat berturut-turut mempunyai tingkat paling tinggi $k$. Tingkatnya tepat $k$ jika $c_k\ne0$.

### 4.4 Kebalikan: jika beda ke-$k$ tetap, apakah ada polinomial?

Sekarang anggap kita diberikan barisan tak hingga $u_0,u_1,u_2,\ldots$, dan beda ke-$k$ konstan untuk semua posisi. Kita ingin membuktikan ada polinomial derajat paling tinggi $k$ yang menghasilkan seluruh barisan.

Pertama, dengan beda maju langkah satu, konstanta pada beda ke-$k$ berarti beda ke-$(k+1)$ nol pada semua posisi.

Kedua, gunakan interpolasi Lagrange untuk membuat polinomial $P$ berderajat paling tinggi $k$ yang memenuhi $P(j)=u_j$ untuk $j=0,\ldots,k$.

Ketiga, definisikan barisan selisih $v_j=u_j-P(j)$. Nilai awal $v_0,\ldots,v_k$ semuanya nol. Beda ke-$(k+1)$ barisan $v$ nol karena kedua barisan pembentuk memiliki beda yang sama-sama nol pada tingkat itu.

Kita perlu menunjukkan bahwa ini memaksa seluruh $v_j$ nol. Untuk melihat mekanismenya, periksa satu kasus:

```math
\begin{aligned}
\Delta v_j&=v_{j+1}-v_j,\\
\Delta^2v_j&=v_{j+2}-2v_{j+1}+v_j.
\end{aligned}
```

Jika $\Delta^2v_j=0$, mengetahui dua nilai berturut-turut menentukan nilai berikutnya. Untuk tingkat umum, melalui induksi binomial:

```math
\Delta^m v_j=\sum_{r=0}^m(-1)^{m-r}\binom mr v_{j+r}.
```

Bukti ringkasnya: untuk $m=1$ formula sama dengan definisi beda. Terapkan operasi beda sekali lagi; kelompokkan suku berindeks sama dari dua jumlah, kemudian gunakan identitas Pascal pada koefisien binomial. Formula tingkat $m+1$ diperoleh.

Koefisien $v_{j+m}$ dalam formula ini satu. Untuk $m=k+1$, jika $v_j,\ldots,v_{j+k}$ nol, persamaan beda ke-$(k+1)$ nol memaksa $v_{j+k+1}=0$ juga.

Dengan induksi mulai dari $v_0,\ldots,v_k$, seluruh barisan selisih nol. Jadi $u_j=P(j)$ bagi setiap bilangan asli tak negatif $j$.

Jika beda ke-$k$ konstan bukan nol, derajat $P$ tepat $k$, sebab derajat lebih rendah akan memberi beda ke-$k$ nol.

Argumen ini membuktikan kebalikan untuk $k=2$, $k=3$, dan setiap bilangan asli positif $k$. Yang penting adalah asumsi bahwa beda tetap pada **seluruh** barisan, bukan hanya pada tabel berhingga yang kita lihat.

### 4.5 Menjumlahkan barisan aritmetika tingkat tinggi

R7 Appendix soal 6 juga menanyakan apa yang terjadi ketika kita membentuk jumlah bertahap dari barisan dengan beda tingkat $k$.

Definisikan:

```math
s_0=0,\qquad s_n=u_0+u_1+\cdots+u_{n-1}\quad(n\ge1).
```

Dari definisi, $s_{n+1}-s_n=u_n$. Jadi $\Delta s=u$.

Jika $\Delta^ku$ konstan, maka:

```math
\Delta^{k+1}s=\Delta^ku
```

juga konstan. Dengan demikian barisan jumlah parsial mempunyai tingkat paling tinggi $k+1$. Jika tingkat $u$ tepat $k$, konstanta tersebut tidak nol, sehingga tingkat jumlah tepat $k+1$.

Contoh: jumlah bilangan bulat tak negatif berturut-turut mempunyai tingkat dua, karena barisan $u_n=n$ mempunyai beda pertama satu dan beda kedua nol. Ini sejalan dengan formula $s_n=n(n-1)/2$.

Kita membuktikan struktur derajat barisan jumlah tanpa perlu menebak formula untuk setiap jumlah terpisah.

## 5. Interpolasi dari tabel beda: bentuk maju Newton

Bagian ini memperdalam hubungan antara beda berhingga dan interpolasi. Formula Lagrange bekerja pada masukan berbeda dengan jarak sembarang. Untuk masukan berjarak sama, tabel beda memberi konstruksi lain yang praktis.

Nama Newton pada formula ini merupakan eponim untuk Isaac Newton. Kita gunakan istilah **basis binomial** karena bentuk polinomial yang dipakai mirip koefisien binomial.

### 5.1 Membuat basis yang sesuai dengan beda

Tetapkan langkah masukan satu terlebih dahulu. Definisikan polinomial:

```math
B_0(t)=1,\qquad
B_j(t)=\frac{t(t-1)\cdots(t-j+1)}{j!}\quad(j\ge1).
```

Untuk $j$ bulat positif, $B_j$ berderajat $j$. Pada masukan bulat tak negatif, ia adalah bentuk koefisien binomial $\binom tj$ ketika $t\ge j$, dan nol ketika $0\le t<j$.

Kita memakai bentuk produk karena $t$ dapat berupa bilangan real, bukan hanya bilangan asli.

Sekarang periksa bedanya:

```math
B_j(t+1)-B_j(t)=B_{j-1}(t)\qquad(j\ge1).
```

Untuk $j=1$, ini hanya $(t+1)-t=1$. Untuk $j\ge2$, kedua produk mempunyai faktor bersama $t(t-1)\cdots(t-j+2)/j!$. Setelah memfaktorkan, selisih faktor terakhir ialah $(t+1)-(t-j+1)=j$. Hasilnya tepat $B_{j-1}(t)$.

Selain itu, beda dari $B_0=1$ adalah nol. Maka penerapan beda berulang pada basis sederhana: indeks berkurang satu setiap kali sampai mencapai konstanta, lalu nol.

### 5.2 Formula interpolasi maju

Jika kita mempunyai data $u_0,\ldots,u_k$ pada masukan berurutan $0,\ldots,k$, buat beda maju dalam tabel.

Definisikan:

```math
N(t)=\sum_{j=0}^k(\Delta^j u_0)B_j(t).
```

Di sini $\Delta^0u_0=u_0$. Koefisien setiap basis diambil dari nilai pertama pada kolom beda tingkat yang sesuai.

Mengapa ini cocok dengan data?

Karena $\Delta B_j=B_{j-1}$ dan $B_j(0)=0$ untuk $j>0$, menerapkan beda sebanyak $r$ kali lalu mengevaluasi di nol memberi tepat koefisien dari $B_r$:

```math
(\Delta^rN)(0)=\Delta^ru_0,\qquad 0\le r\le k.
```

Nilai awal beda menentukan data awal secara berturut-turut. Misalnya $N(0)=u_0$, lalu $N(1)-N(0)=u_1-u_0$ memaksa $N(1)=u_1$. Beda kedua menentukan $N(2)$ karena koefisien nilai terakhir satu. Formula beda umum di bagian 4.4 memberi alasan yang sama pada tiap tingkat.

Jadi $N(j)=u_j$ untuk $j=0,\ldots,k$. Derajat $N$ paling tinggi $k$. Berdasarkan keunikan interpolasi pada $k+1$ titik berbeda, formula Newton ini menghasilkan polinomial yang sama dengan formula Lagrange.

Untuk masukan berjarak $h\ne0$ mulai dari $x_0$, gunakan $t=(x-x_0)/h$ dan data $u_j$ yang sesuai dengan masukan $x_0+jh$. Langkah satu dalam parameter $t$ berarti langkah $h$ pada masukan asli.

### 5.3 Contoh lengkap dari tabel

Diberikan data pada masukan $0,1,2,3$:

| $x$ | $u_x$ | Beda pertama | Beda kedua | Beda ketiga |
| --- | --- | --- | --- | --- |
| $0$ | $1$ | $2$ | $4$ | $6$ |
| $1$ | $3$ | $6$ | $10$ | |
| $2$ | $9$ | $16$ | | |
| $3$ | $25$ | | | |

Ambil nilai pertama dari setiap kolom: satu, dua, empat, enam. Maka:

```math
\begin{aligned}
N(t)&=1+2t+4\frac{t(t-1)}2
      +6\frac{t(t-1)(t-2)}6\\
 &=1+2t+2t(t-1)+t(t-1)(t-2)\\
 &=t^3-t^2+2t+1.
\end{aligned}
```

Cek pada masukan tiga: $27-9+6+1=25$. Pada masukan dua: $8-4+4+1=9$. Masukan nol dan satu juga sesuai.

Jika kita **berasumsi** polinomial itu berlaku di luar data, prediksi nilai pada masukan empat adalah $64-16+8+1=57$. Tetapi kita belum mengetahui bahwa data baru yang benar pasti 57.

## 6. Kecocokan data dan keterbatasan prediksi

Ekstrapolasi (*extrapolation*) berarti menggunakan model di luar rentang masukan data yang mendasarinya. Awalan *extra-* menandai gagasan “di luar”. Interpolasi sebaliknya memakai masukan di dalam rentang data.

Keduanya dapat dilakukan secara komputasional. Keduanya tetap memerlukan alasan kuantitatif apabila ingin menilai galat terhadap fungsi yang sesungguhnya.

### 6.1 Tak hingga banyak polinomial melalui data yang sama

Misalkan $P$ adalah interpolator Lagrange untuk $n$ titik. Definisikan:

```math
W(x)=\prod_{i=1}^n(x-x_i).
```

Polinomial $W$ nol tepat di semua titik data. Untuk setiap polinomial $H$:

```math
Q(x)=P(x)+W(x)H(x)
```

juga cocok dengan data yang sama.

Bahkan bentuk ini mencakup seluruh polinomial lain yang cocok. Jika $Q(x_i)=P(x_i)$, maka $Q-P$ memiliki semua akar berbeda $x_i$. Dengan teorema faktor berulang, produk $W$ membagi $Q-P$. Jika selisihnya nol, ambil $H=0$. Jadi setiap solusi dapat dinyatakan dalam keluarga tersebut.

Contoh: data $(0,1),(1,4),(2,7)$ cocok dengan $P(x)=3x+1$. Semua fungsi:

```math
Q_K(x)=3x+1+Kx(x-1)(x-2)
```

untuk $K$ real juga cocok dengan ketiga data.

Pada $x=10$, model garis memprediksi 31. Tambahan dari polinomial kedua adalah $720K$. Karena $K$ dapat dipilih sebesar apa pun, hasil prediksi di luar dapat berbeda sangat jauh.

Pada titik di dalam rentang yang tidak dijadikan data, misalnya $x=1/2$, tambahan juga tidak nol jika $K\ne0$. Jadi kecocokan tepat di titik data tidak menjamin kecocokan di seluruh interval.

### 6.2 Data berhingga dan pola beda

Tabel beda tiga atau empat baris membantu kita menemukan interpolator, tetapi tidak membuktikan fungsi asli memiliki tingkat polinomial tertentu.

Misalnya kita melihat nilai $1,4,9,16$ pada masukan $1,2,3,4$. Beda pertama $3,5,7$, beda kedua $2,2$. Kita dapat membuat interpolator kuadrat $x^2$.

Namun polinomial berikut juga memberikan data itu:

```math
F(x)=x^2+10(x-1)(x-2)(x-3)(x-4).
```

Pada masukan lima, nilai prediksi kuadrat 25, sedangkan $F(5)=25+240=265$.

Beda kedua yang terlihat tetap pada tabel itu tidak memberi jaminan beda kedua akan tetap pada data yang belum dilihat. Kebalikan pada bagian 4.4 memerlukan syarat beda pada seluruh barisan.

### 6.3 Kapan keunikan bermanfaat?

Jika kita mempunyai alasan independen bahwa hubungan yang dicari adalah polinomial berderajat paling tinggi dua, tiga titik pengukuran **eksak** dengan masukan berbeda menentukan model secara tunggal.

Namun alasan independen itu harus datang dari teori atau asumsi yang dinyatakan, bukan dari fakta bahwa persis tiga titik berhasil diinterpolasi. Kita telah membuktikan bahwa tiga titik sembarang dengan masukan berbeda selalu mempunyai interpolator berderajat paling tinggi dua.

Untuk data yang mengandung galat, interpolasi tepat pada hasil pengukuran juga bisa menginterpolasi galat itu sendiri. Penentuan model yang lebih tahan terhadap gangguan membutuhkan kriteria berbeda, seperti pencocokan terhadap sejumlah data tambahan dan analisis ketidakpastian.

Kesimpulan epistemologis: keberadaan dan keunikan interpolator merupakan teorema dengan hipotesis yang jelas. Pernyataan bahwa interpolator itu merupakan hukum fisik yang benar adalah klaim pemodelan yang perlu bukti tambahan.

## 7. Latihan bertahap

Semua polinomial mempunyai koefisien real kecuali disebut lain. Jawab dengan alasan, bukan hanya pola visual.

### A — pertumbuhan dan perilaku ujung

1. Tentukan derajat dan suku utama $P(x)=-7x^5+2x^2-3$.
2. Tentukan perilaku kedua ujungnya.
3. Tentukan perilaku ujung $P(x)=4x^6-9x^2+5$.
4. Tentukan perilaku ujung $P(x)=-2x^4+100x^3+8$.
5. Untuk $P(x)=2x^3-6x^2+4x-1$, tentukan konstanta $C$ pada batas sisa.
6. Dengan jawaban 5, cari ambang yang cukup agar $\lvert P(x)/(2x^3)-1\rvert<0.05$.
7. Buktikan untuk $\lvert x\rvert\ge1$ bahwa $\lvert 3x^3-2x+5\rvert\le 10\lvert x\rvert^3$.
8. Tentukan ambang yang cukup agar $P(x)=5x^4-20x^3+3$ positif untuk semua $\lvert x\rvert$ di luar ambang.
9. Apakah polinomial berderajat genap $x^4-3x^2-10$ terbatas dari bawah pada seluruh real? Berikan batas kasar dengan metode bagian 2.3.
10. Untuk $P(x)=x^2+3x$ dan $Q(x)=x^2$, apakah rasio $P/Q$ mendekati satu? Apakah selisih absolut mendekati nol?
11. Tentukan perilaku rasio $(4x^2+2)/(x^4-1)$ ketika $\lvert x\rvert$ besar.
12. Tentukan perilaku rasio $(7x^3-x)/(2x^3+5)$ ketika $\lvert x\rvert$ besar.

### B — interpolasi Lagrange

13. Untuk titik masukan $-2$ dan $4$, tentukan kedua basis Lagrange.
14. Gunakan basis soal 13 untuk data $(-2,3),(4,15)$ dan sederhanakan.
15. Untuk masukan $0,2,5$, tuliskan basis yang bernilai satu pada $2$.
16. Cari interpolator data $(0,1),(1,3),(2,9)$.
17. Cari interpolator data $(-1,4),(0,7),(2,13)$. Jelaskan mengapa derajatnya bukan dua.
18. Hitung interpolator data $(2,8)$ yang dijamin menurut batas derajat Lagrange.
19. Mengapa empat data berbeda yang semuanya bernilai nol menghasilkan polinomial nol dalam kelas derajat paling tinggi tiga?
20. Misalkan data masukan $1,1,3$ memiliki hasil $4,6,8$. Apakah ada interpolator?
21. Jika data berulang $(2,5),(2,5),(4,9)$, tentukan interpolator setelah menghapus pengulangan.
22. Tunjukkan suatu polinomial derajat paling tinggi tiga yang sama dengan polinomial lain pada empat titik berbeda harus identik dengannya.

### C — beda berhingga

23. Hitung tabel beda hingga tingkat dua dari nilai $P(x)=x^2+2$ pada $x=0,1,2,3,4$.
24. Hitung $\Delta_1(3x^2-2x+1)$.
25. Hitung $\Delta_2(x^2+3x)$.
26. Tentukan beda ketiga dengan langkah satu dari $P(x)=4x^3+7x-9$ tanpa membuat tabel nilai lengkap.
27. Tentukan beda kedua dengan langkah tiga dari $P(x)=-2x^2+5$.
28. Buktikan beda pertama polinomial derajat nol adalah identik nol.
29. Jika $\Delta_1^4P$ adalah konstanta tidak nol dan $P$ polinomial, tentukan derajat $P$.
30. Jika suatu barisan tak hingga mempunyai beda kedua sama dengan enam pada semua posisi, dan dua nilai pertamanya $u_0=1,u_1=5$, temukan polinomial yang menghasilkan barisan.
31. Buktikan bahwa barisan jumlah parsial bilangan kubik mempunyai tingkat tepat empat menurut beda berhingga.
32. Berikan alasan mengapa data beda kedua konstan pada satu tabel berhingga tidak membuktikan seluruh barisan berbentuk kuadrat.

### D — Newton, prediksi, dan batas

33. Nyatakan $B_2(t)$ dan $B_3(t)$ dalam bentuk produk, lalu hitung nilainya pada $t=2$.
34. Buktikan langsung $B_2(t+1)-B_2(t)=B_1(t)$.
35. Data pada masukan $0,1,2$ adalah $2,6,12$. Gunakan bentuk maju Newton untuk menemukan interpolator.
36. Data pada masukan $2,4,6$ adalah $3,7,15$. Gunakan $t=(x-2)/2$ dan bentuk Newton. Cari prediksi model pada $x=8$.
37. Untuk data $(-1,0),(1,0),(3,0)$, buat polinomial bukan nol yang cocok dengan semua data.
38. Untuk data $(0,4),(1,7)$, tulis keluarga polinomial berbeda yang semuanya cocok; tunjukkan prediksi pada masukan dua tidak mempunyai batas universal.
39. Andaikan teori independen menjamin model derajat paling tinggi dua. Mengapa tiga data eksak pada masukan berbeda cukup menentukan model?
40. Andaikan suatu barisan data awal kubik memiliki beda ketiga tetap pada tabel yang diamati. Jelaskan informasi tambahan yang diperlukan agar kita dapat memakai formula kubik untuk seluruh barisan, dan apa yang terjadi jika data tambahan keluar dari prediksi.

## 8. Pembahasan latihan

### A

1. Derajat lima, suku utama $-7x^5$.
2. Derajat ganjil dengan koefisien utama negatif, maka ujung kiri menuju $+\infty$ dan ujung kanan menuju $-\infty$.
3. Derajat genap dengan koefisien utama positif, kedua ujung menuju $+\infty$.
4. Derajat genap dengan koefisien utama negatif, kedua ujung menuju $-\infty$. Suku $100x^3$ tidak mengubah kesimpulan ujung.
5. Jumlah nilai mutlak koefisien sisa $6+4+1=11$.
6. Batas relatif $11/(2|x|)$. Agar lebih kecil dari $0.05$, cukup $|x|>110$.
7. Ketaksamaan segitiga: $\lvert 3x^3-2x+5\rvert\le3|x|^3+2|x|+5$. Untuk $|x|\ge1$, setiap pangkat lebih rendah tidak melebihi $|x|^3$. Maka jumlah dibatasi $10|x|^3$.
8. Koefisien utama lima, jumlah mutlak sisa 23. Gunakan ambang $|x|>2(23)/5=46/5$. Tanda sama dengan suku utama, yakni positif.
9. Ambil $C=13$ dan ambang $T=26$. Di luar ambang, tanda positif. Pada $|x|\le26$, batas mutlak kasar $26^4+3\cdot26^2+10$. Negatif dari bilangan itu menjadi batas bawah global.
10. Rasio $1+3/x$ mendekati satu, tetapi selisih $3x$ mempunyai besar mutlak tak terbatas. Jadi dominasi relatif tidak berarti selisih mutlak kecil.
11. Derajat pembilang dua lebih rendah daripada derajat penyebut empat. Rasio mendekati nol pada kedua ujung.
12. Derajat sama, rasio mendekati perbandingan koefisien utama $7/2$ pada kedua ujung.

### B

13. $L_1(x)=(x-4)/(-6)=(4-x)/6$ dan $L_2(x)=(x+2)/6$.
14. $P(x)=3(4-x)/6+15(x+2)/6=2x+7$. Cek pada $-2$ memberi tiga dan pada empat memberi 15.
15. $L_2(x)=x(x-5)/((2-0)(2-5))=x(5-x)/6$.
16. Untuk masukan $0,1,2$, basisnya $(x-1)(x-2)/2$, $-x(x-2)$, dan $x(x-1)/2$. Setelah mengalikan dengan $1,3,9$ dan menjumlahkan, diperoleh $P(x)=2x^2+1$.
17. Ketiga titik cocok dengan $P(x)=3x+7$. Karena derajat paling tinggi dua menjamin keunikan, interpolator Lagrange harus sama dengan garis itu.
18. Satu data menuntut polinomial derajat paling tinggi nol. Interpolatornya $P=8$.
19. Polinomial nol cocok dengan semua data. Setiap polinomial bukan nol berderajat paling tinggi tiga mempunyai paling banyak tiga akar berbeda, sehingga tidak dapat cocok dengan empat data nol yang masukannya berbeda.
20. Tidak, karena masukan satu diminta mempunyai hasil empat sekaligus enam. Ini bukan fungsi.
21. Dua data berbeda tersisa, sehingga gradien $(9-5)/(4-2)=2$. Interpolator $P(x)=2x+1$.
22. Selisih keduanya berderajat paling tinggi tiga atau identik nol. Karena selisih nol pada empat masukan berbeda, batas akar memaksa selisih identik nol.

### C

23. Nilainya $2,3,6,11,18$; beda pertama $1,3,5,7$; beda kedua $2,2,2$.
24. $3(x+1)^2-2(x+1)+1-(3x^2-2x+1)=6x+1$.
25. $(x+2)^2+3(x+2)-(x^2+3x)=4x+10$.
26. Beda ketiga adalah $3!\cdot4=24$.
27. Beda kedua $2!(-2)3^2=-36$.
28. Untuk $P(x)=c$, $P(x+h)-P(x)=c-c=0$ bagi setiap masukan.
29. Setiap beda menurunkan derajat satu sampai menjadi konstanta tak nol. Jika derajat kurang dari empat, beda keempat nol. Jika lebih dari empat, beda keempat bukan konstanta. Maka derajat tepat empat.
30. Karena beda kedua enam, koefisien kuadratnya tiga. Tulis $P(x)=3x^2+bx+c$. Nilai awal memberi $c=1$, dan $P(1)=5$ memberi $b=1$. Jadi $P(x)=3x^2+x+1$. Beda kedua sama dengan enam pada seluruh masukan, dan dua nilai awal sama. Rekurensi beda kedua menentukan setiap nilai berikutnya, sehingga polinomial menghasilkan seluruh barisan.
31. Barisan $u_n=n^3$ mempunyai beda ketiga $3!=6$, tidak nol. Untuk $s_n=\sum_{j=0}^{n-1}u_j$, berlaku $\Delta s=u$. Jadi $\Delta^4s=\Delta^3u=6$, dan $\Delta^5s=0$. Tingkatnya tepat empat.
32. Kita hanya mengetahui hubungan beda pada posisi yang teramati. Tambahkan ke interpolator kuadrat suatu kelipatan produk akar pada semua masukan data. Semua data awal dan semua beda teramati tidak berubah, tetapi nilai berikutnya dapat berubah.

### D

33. $B_2(t)=t(t-1)/2$, $B_3(t)=t(t-1)(t-2)/6$. Pada dua, nilainya masing-masing satu dan nol.
34. $B_2(t+1)-B_2(t)=((t+1)t-t(t-1))/2=t=B_1(t)$.
35. Beda pertama $4,6$, beda kedua $2$. Interpolator $2+4t+2t(t-1)/2=t^2+3t+2$. Cek pada dua menghasilkan 12.
36. Beda pertama $4,8$, beda kedua $4$. Model dalam parameter adalah $3+4t+4t(t-1)/2=2t^2+2t+3$. Saat $x=8$, $t=3$, prediksi $18+6+3=27$.
37. Contohnya $P(x)=(x+1)(x-1)(x-3)$. Ia bukan nol dan ketiga data adalah akar.
38. Garis interpolator $P(x)=3x+4$. Keluarga $Q_K(x)=3x+4+Kx(x-1)$ cocok pada nol dan satu. Prediksi pada dua adalah $10+2K$. Karena $K$ bebas, tidak ada batas universal.
39. Keberadaan diberikan oleh formula Lagrange. Jika ada dua polinomial berderajat paling tinggi dua yang cocok pada tiga masukan berbeda, selisihnya mempunyai tiga akar. Batas akar memaksa selisih identik nol.
40. Kita perlu informasi bahwa beda ketiga konstan pada seluruh barisan, atau bahwa fungsi asli diketahui berada pada kelas polinomial derajat paling tinggi tiga. Jika data tambahan berbeda dari prediksi eksak, hipotesis tersebut gagal untuk data itu atau pengukuran memiliki galat yang perlu dianalisis.

## 9. Evaluasi mandiri PC 4.1 C

1. Untuk $P(x)=-4x^7+9x^5-3x+6$, buktikan batas relatif terhadap suku utama pada $\lvert x\rvert\ge1$.
2. Tentukan ambang yang menjamin galat relatif soal 1 kurang dari $0.01$, dan jelaskan perilaku kedua ujung.
3. Jelaskan dengan bukti sederhana mengapa polinomial berderajat genap dengan koefisien utama negatif terbatas dari atas, tetapi tidak terbatas dari bawah.
4. Cari interpolator Lagrange data $(-2,5),(0,1),(2,13)$ dengan derajat paling tinggi dua. Periksa semua data.
5. Buktikan bahwa data soal 4 tidak mempunyai interpolator lain dalam kelas polinomial derajat paling tinggi dua, tetapi jelaskan bagaimana membuat banyak interpolator dalam kelas seluruh polinomial.
6. Jika $P(x)=6x^4-2x^2+1$, tentukan beda keempat pada langkah dua dan beda kelimanya.
7. Sebuah barisan tak hingga mempunyai beda ketiga konstan tidak nol pada setiap posisi. Buktikan bahwa ada polinomial kubik yang menghasilkan barisan, dengan menjelaskan peran empat nilai awal.
8. Gunakan formula Newton untuk data pada masukan $1,4,7,10$ dengan hasil $1,4,15,40$. Gunakan parameter $t=(x-1)/3$, dan hitung prediksi pada masukan 13.
9. Buktikan bahwa jika $u_n$ mempunyai tingkat beda tepat dua, barisan jumlah parsial $s_n=\sum_{j=0}^{n-1}u_j$ mempunyai tingkat tepat tiga.
10. Dari data $(0,2),(2,6),(4,10)$, seorang peneliti menyimpulkan dengan pasti bahwa nilai pada $x=8$ adalah 18. Tunjukkan mengapa kesimpulan ini tidak dijamin tanpa asumsi model, dengan membangun polinomial lain yang cocok pada tiga titik tetapi berbeda pada delapan.

## 10. Kunci evaluasi dan gerbang penguasaan

1. Suku utama $-4x^7$; besar koefisien sisa berjumlah $9+3+6=18$. Pada $|x|\ge1$, sisa dibatasi $18|x|^6$. Bagi dengan $4|x|^7$, sehingga galat relatif terhadap suku utama dibatasi $18/(4|x|)$.
2. Cukup $|x|>450$. Derajat ganjil dan koefisien utama negatif memberi nilai positif yang membesar di ujung kiri dan negatif yang semakin kecil tanpa batas di ujung kanan.
3. Di luar ambang yang cukup besar, tanda sama dengan suku utama, yaitu negatif, dan besar mutlak dapat melampaui setiap batas. Maka tidak terbatas dari bawah. Pada bagian tengah $|x|\le T$, nilai mutlak dibatasi $\sum|a_k|T^k$ dengan $T\ge1$. Batas positif dari jumlah itu berlaku di seluruh real sebagai batas atas.
4. Basis pada masukan $-2,0,2$ adalah $x(x-2)/8$, $-(x+2)(x-2)/4$, dan $x(x+2)/8$. Interpolator $5x(x-2)/8-(x+2)(x-2)/4+13x(x+2)/8=2x^2+2x+1$. Cek pada $-2$ memberi lima, pada nol satu, pada dua 13.
5. Dua interpolator derajat paling tinggi dua mempunyai selisih derajat paling tinggi dua atau nol. Selisih nol pada ketiga titik berbeda, sehingga teorema akar memaksanya identik nol. Tanpa batas derajat, tambahkan $H(x)(x+2)x(x-2)$ untuk sembarang polinomial $H$. Semua tambahan nol pada data.
6. Beda keempat bernilai $4!\cdot6\cdot2^4=2304$. Beda kelima nol karena beda keempat konstan.
7. Buat polinomial berderajat paling tinggi tiga yang melewati empat nilai awal dengan Lagrange. Selisih barisan itu dengan barisan yang diinginkan memiliki empat nilai awal nol dan beda keempat nol pada semua posisi. Formula beda umum memaksa nilai kelima nol, dan induksi memaksa semua nilai berikutnya nol. Derajat polinomial tepat tiga karena beda ketiga barisan bukan nol.
8. Beda pertama $3,11,25$, beda kedua $8,14$, beda ketiga $6$. Jadi $N(t)=1+3t+4t(t-1)+t(t-1)(t-2)=t^3+t^2+t+1$. Pada $x=13$, $t=4$, prediksi $64+16+4+1=85$.
9. $\Delta s=u$. Karena $\Delta^2u$ konstan tidak nol, $\Delta^3s=\Delta^2u$ juga konstan tidak nol; $\Delta^4s=0$. Jadi tingkatnya tepat tiga.
10. Model garis yang cocok adalah $P(x)=2x+2$ dan memprediksi 18. Namun $Q(x)=2x+2+x(x-2)(x-4)$ juga cocok pada nol, dua, empat. Pada delapan, tambahan adalah $8\cdot6\cdot4=192$, sehingga hasilnya 210. Maka data saja tidak menjamin prediksi 18.

Kriteria penguasaan:

- Dapat menurunkan batas dominasi memakai nilai mutlak dan memilih ambang berdasarkan toleransi, bukan menghapus suku secara sembarang.
- Dapat menjelaskan tanda dan besar pada ujung grafik, serta membedakan keterbatasan nilai dari keberadaan ekstrem.
- Dapat membuat basis Lagrange, membuktikan interpolasi dan keunikannya dalam kelas derajat yang tepat.
- Dapat menjelaskan penurunan derajat melalui operator beda, termasuk pembuktian kebalikan bagi barisan tak hingga dan kenaikan tingkat untuk jumlah parsial.
- Dapat membangun interpolator Newton dari tabel beda dan menjelaskan alasan formula tersebut.
- Dapat membedakan kecocokan data, keunikan dalam kelas tertentu, dan klaim prediksi di luar data.

## 11. Atribusi dan batas cakupan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 3 soal 6–7 hlm. cetak 49–50 (PDF 68–69) dibaca langsung, serta Bab 4 hlm. 60–65 (PDF 79–84) dibaca pada audit grafik. Konsep basis interpolasi, batas derajat, akar dan pembacaan grafik ditulis ulang dengan contoh orisinal. Klaim puncak dan lembah yang memerlukan turunan ditunda.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab VI §§2–3 hlm. cetak 289–310 (PDF 314–335) dibaca melalui OCR/visual audit; Appendix hlm. 525–526 (PDF 550–551), khususnya soal 5–6 tentang barisan aritmetika tingkat tinggi dan jumlah parsial, diperiksa kembali. Derivasi batas, beda umum, kebalikan dan penerapan interpolasi merupakan penjelasan baru. Bagian Appendix lain tetap memiliki checkpoint tersendiri.
- **R1:** Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971, §§13.2–13.3 hlm. cetak 318–333 (PDF 334–349), dibaca langsung. Teorema faktor, batas akar, keunikan koefisien dan hubungan grafik menjadi prasyarat, tanpa mengklaim locator Basic Math baru.
- Bentuk maju Newton ditambahkan sebagai pendalaman orisinal dari identitas binomial dan operasi beda. Penurunan rumusnya terdapat pada bagian 5; bukan klaim mengambil teks formula dari halaman sumber yang tidak menyediakannya.

Limit formal, teorema nilai ekstrem, turunan dan analisis galat interpolasi dengan asumsi kehalusan akan dipelajari pada bagian yang relevan. Bab ini hanya mengklaim hasil yang telah dibuktikan dari aljabar, induksi, teorema faktor dan struktur data.
