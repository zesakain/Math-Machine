# Bab 4.1 A — Turunan dari definisi: perubahan, garis singgung, dan pendekatan lokal

Setelah mempelajari limit dan kontinuitas, kita siap mendefinisikan turunan. Turunan bukan sekadar perintah untuk mengurangi pangkat sebuah variabel. Ia adalah bilangan yang mengukur bagaimana keluaran berubah akibat perubahan masukan yang semakin kecil.

Kita akan memperoleh turunan beberapa fungsi dari definisi limit sebelum memperkenalkan aturan diferensiasi umum. Dengan demikian, saat menggunakan aturan nanti, kita tahu hasil apa yang sedang dihitung dan mengapa aturan itu diperlukan.

## 1. Rasio perubahan dan turunan pada satu titik

### 1.1 Perubahan dua besaran

Misalkan $y=f(x)$ menyatakan suatu hubungan, dengan $x$ sebagai variabel bebas dan $y$ sebagai nilai yang bergantung pada $x$.

Jika masukan berubah dari $a$ ke $a+h$, pertambahan masukan dan keluaran adalah

```math
\Delta x=h,\qquad
\Delta y=f(a+h)-f(a).
```

Simbol $\Delta$ adalah huruf Yunani kapital delta. Ia menunjukkan perbedaan antara dua nilai, bukan bilangan yang harus sangat kecil.

Selama $h\ne0$, rasio

```math
Q_a(h)=\frac{f(a+h)-f(a)}{h}
```

disebut **hasil bagi selisih** (*difference quotient*). Dalam konteks grafik ia merupakan gradien garis yang menghubungkan dua titik.

Misalnya, jika $f(x)=3x+2$, maka

```math
Q_a(h)=\frac{3(a+h)+2-(3a+2)}h=3.
```

Rasio berubah-tidaknya keluaran selalu konstan, tidak peduli nilai $a$ atau $h\ne0$.

Namun jika $f(x)=x^2$, maka

```math
Q_a(h)=\frac{(a+h)^2-a^2}{h}=2a+h.
```

Rasio bergantung pada posisi awal $a$ maupun besar perubahan $h$. Jadi belum tepat menyebutnya laju perubahan **sesaat** di $a$.

### 1.2 Secant dan tangent

Pada grafik $y=f(x)$, dua titik

```math
P=(a,f(a)),\qquad Q=(a+h,f(a+h))
```

menentukan sebuah garis yang disebut garis **sekan** (*secant*). Kata *secant* berakar dari Latin *secare*, memotong.

Jika kita membuat $h$ mendekati nol, titik $Q$ mendekati $P$ apabila fungsi kontinu di $a$. Gradien sekan mungkin mendekati suatu bilangan tertentu.

Berdasarkan hal itu kita mendefinisikan **turunan**.

Misalkan fungsi $f$ didefinisikan pada interval terbuka yang memuat $a$. Fungsi $f$ dikatakan dapat diturunkan atau **diferensiabel** (*differentiable*) di $a$ jika limit berikut ada dan berhingga:

```math
f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}.
```

Bilangannya $f'(a)$ disebut turunan $f$ di $a$. Kita juga dapat menulis, secara ekuivalen,

```math
f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}.
```

Kedua bentuk sama melalui substitusi $x=a+h$. Pilih bentuk yang mempermudah aljabar.

Istilah **derivative** berasal dari Latin *derivare*, mengalirkan atau menurunkan dari sumber. Istilah **diferensiasi** menggambarkan operasi memperoleh turunan melalui perbedaan. Secara epistemologis, turunan ditentukan melalui limit semua hasil bagi selisih yang relevan, bukan melalui beberapa pengamatan atau nilai ketika perubahan masukan persis nol.

Kita tidak memasukkan $h=0$ ke hasil bagi semula. Untuk $h=0$, penyebut nol dan hasil bagi tidak terdefinisi.

### 1.3 Definisi epsilon–delta turunan

Bilangan $L$ adalah turunan $f$ di $a$ jika

```math
\forall\varepsilon\gt 0\quad\exists\delta\gt 0\quad
\forall h:
0\lt |h|\lt \delta
\Longrightarrow
\left|\frac{f(a+h)-f(a)}h-L\right|\lt \varepsilon,
```

dengan masukan $a+h$ berada pada domain.

Perhatikan bahwa toleransi awal dikenakan terhadap **rasio perubahan**, bukan langsung terhadap keluaran. Kontinuitas hanya mengatakan keluaran mendekati nilai fungsi. Diferensiabilitas mengharuskan laju perubahan tersebut mempunyai limit berhingga.

Untuk $f(x)=x^2$ di $a=4$, hasil bagi selisih adalah $8+h$. Bukti terhadap calon turunan $8$:

```math
|Q_4(h)-8|=|h|.
```

Untuk sembarang $\varepsilon\gt 0$, pilih $\delta=\varepsilon$. Syarat limit langsung terpenuhi.

Kita dapat melihatnya dalam beberapa contoh numerik:

| $h$ | Hasil bagi selisih $Q_4(h)$ |
|---:|---:|
| 0,5 | 8,5 |
| 0,1 | 8,1 |
| 0,01 | 8,01 |
| −0,1 | 7,9 |
| −0,01 | 7,99 |

Tabel memberi ilustrasi, tetapi bukti adalah identitas $Q_4(h)=8+h$ dan estimasi untuk setiap $h$ yang cukup kecil.

### 1.4 Turunan merupakan sifat lokal

Jika dua fungsi $f$ dan $g$ sama pada lingkungan terbuka dari $a$, termasuk di $a$, maka hasil bagi selisih keduanya sama untuk semua $h$ yang cukup kecil dan tidak nol. Jadi keduanya mempunyai turunan yang sama di $a$ jika turunan itu ada; jika salah satunya tidak mempunyai turunan, yang lain juga tidak.

Sebagai contoh, definisikan $f$ sama dengan $x^2$ pada $[-1,1]$, dan sama dengan $1000$ di luar interval itu. Di nol, turunan tetap nol. Perilaku fungsi di luar lingkungan nol tidak berpengaruh terhadap limit tersebut.

Tetapi mengganti nilai fungsi tepat di $a$ dapat mengubah turunan. Bila kita mengubah nilai $f(a)$ menjadi nilai yang berbeda, fungsi bahkan dapat kehilangan kontinuitas di sana.

### 1.5 Rata-rata dan laju sesaat dalam pengukuran

Jika $s(t)$ menyatakan posisi sepanjang garis yang telah diberi arah, maka

```math
\frac{s(t+h)-s(t)}{h}
```

adalah kecepatan rata-rata pada perpindahan dari waktu $t$ ke $t+h$. Jika limitnya ada, $s'(t)$ disebut kecepatan sesaat. Kelajuan sesaat adalah $|s'(t)|$.

Jika $s$ diukur dalam meter dan $t$ dalam detik, satuan turunan adalah meter per detik. Tanda negatif menunjukkan perpindahan dalam arah negatif sumbu; kelajuan tidak negatif.

Misalnya $s(t)=2t^2$ meter. Untuk suatu waktu $t$,

```math
\frac{s(t+h)-s(t)}{h}=4t+2h
```

bagi $h\ne0$. Jadi $s'(t)=4t$ meter per detik. Pada $t=3$, kecepatan sesaat $12$ m/s; pada interval dari detik $3$ ke $3{,}1$, kecepatan rata-ratanya $12{,}2$ m/s.

Nilai yang diukur selama interval waktu berhingga adalah nilai rata-rata, bukan turunan eksak. Turunan adalah idealisasi matematika ketika interval menyusut. Model matematis yang cukup akurat dapat membuat kedua nilai dekat, tetapi ketelitian alat ukur tetap menjadi batas tersendiri.

## 2. Turunan satu sisi, domain, dan notasi

### 2.1 Turunan kiri dan kanan

Pada titik yang memiliki masukan di kedua sisi, kita dapat memeriksa dua limit:

```math
f'_-(a)=\lim_{h\to0^-}\frac{f(a+h)-f(a)}h,
\qquad
f'_+(a)=\lim_{h\to0^+}\frac{f(a+h)-f(a)}h.
```

Keduanya disebut turunan kiri dan kanan jika limit masing-masing ada dan berhingga.

Turunan biasa dua sisi ada tepat ketika keduanya ada dan sama.

Contoh untuk fungsi $f(x)=|x|$ di nol:

```math
Q_0(h)=\frac{|h|}{h}=
\begin{cases}
-1,&h\lt 0,\\
1,&h\gt 0.
\end{cases}
```

Maka $f'_-(0)=-1$, $f'_+(0)=1$. Karena berbeda, fungsi tidak diferensiabel di nol.

Grafik tetap kontinu di nol, tetapi arah pendekatan sekan berbeda. Keberadaan turunan lebih menuntut daripada kontinuitas.

### 2.2 Endpoint

Pada domain $[a,b]$, di $a$ tidak ada masukan yang lebih kecil dari $a$. Kita bisa mendefinisikan turunan dari kanan di sana jika limitnya berhingga. Di $b$ kita memakai turunan dari kiri.

Sebagai contoh, $f(x)=x^2$ pada $[0,2]$ mempunyai turunan kanan nol di $0$ dan turunan kiri empat di $2$. Jika dibicarakan sebagai fungsi pada interval tertutup, kedua nilai ujung sering dituliskan sebagai $f'(0)$ dan $f'(2)$ setelah konvensi turunan ujung dijelaskan.

Kita akan menyebut sisi yang digunakan secara eksplisit jika diperlukan.

Pada domain yang lebih umum, kita bisa mempertimbangkan limit relatif terhadap domain asalkan $a$ adalah titik akumulasi dari domain itu. Jika domain berupa titik-titik terpisah dan $a$ terisolasi, tidak ada hasil bagi selisih bagi masukan yang cukup dekat. Definisi tidak menentukan sebuah turunan unik.

Berbeda dengan kontinuitas di titik terisolasi, kita tidak menganggap turunan unik ada hanya karena syarat toleransi yang tidak memiliki masukan untuk diperiksa.

### 2.3 Turunan berhingga dan arah vertikal

Untuk $f(x)=\sqrt[3]{x}$ di nol,

```math
Q_0(h)=\frac{\sqrt[3]{h}}h=\frac1{(\sqrt[3]{h})^2}
\qquad(h\ne0).
```

Kedua sisi menuju $+\infty$. Grafiknya memiliki arah garis vertikal di nol dalam pengertian geometris. Tetapi fungsi **tidak memiliki turunan real berhingga** di sana, sesuai definisi bab ini.

Untuk $g(x)=\sqrt{|x|}$, hasil bagi selisih di nol menuju $+\infty$ dari kanan dan $-\infty$ dari kiri. Kedua sekan mendekati garis vertikal sebagai garis tanpa orientasi, tetapi arah gradien berbeda. Titik tersebut merupakan cusp vertikal.

Istilah **cusp** berkaitan dengan Latin *cuspis*, ujung runcing. Kita membedakan sudut biasa dengan dua gradien berhingga berbeda (misalnya $|x|$) dari cusp dengan gradien yang membesar tanpa batas.

Tidak sah memakai operasi aritmetika biasa pada $+\infty$ sebagai bilangan real. Dalam konteks ini $+\infty$ hanya menjelaskan perilaku limit.

### 2.4 Turunan sebagai fungsi, bukan hanya satu nilai

Untuk setiap masukan $a$ tempat turunan ada, kita memperoleh sebuah nilai $f'(a)$. Kumpulan nilai ini membentuk fungsi baru $f'$ yang disebut **fungsi turunan**.

Domain $f'$ adalah kumpulan titik tempat turunan berhingga dapat ditetapkan sesuai konvensi domain kita. Domain tersebut bisa lebih kecil daripada domain $f$.

Untuk $f(x)=|x|$,

```math
f'(x)=
\begin{cases}
-1,&x\lt 0,\\
1,&x\gt 0.
\end{cases}
```

Domain $f$ adalah $\mathbb R$, tetapi domain $f'$ biasa adalah $\mathbb R\setminus\{0\}$.

Jika $f(x)=x^3$, nanti kita membuktikan $f'(x)=3x^2$. Maka $f'(4)=48$. Pernyataan $f'(x^2)=3x^4$ berarti mengevaluasi fungsi turunan pada masukan $x^2$.

Ini berbeda dari turunan fungsi $g(x)=f(x^2)=x^6$. Turunannya adalah $6x^5$, sebagaimana dapat diturunkan langsung dari definisi pangkat. Jangan sekadar memasukkan tanda prime ke persamaan tanpa memeriksa fungsi mana yang sedang diturunkan.

### 2.5 Notasi Lagrange, Leibniz, dan Newton

Selain notasi prime $f'(x)$ yang berkaitan dengan Lagrange, kita sering menggunakan notasi Leibniz:

```math
\frac{dy}{dx}
\quad\text{atau}\quad
\frac{d}{dx}f(x),
\qquad y=f(x).
```

Keduanya menunjukkan turunan terhadap $x$. Tanda $d/dx$ adalah notasi operator. Ia bukan bilangan $d$ dibagi $x$, dan $dx$ bukan perkalian $d\cdot x$.

Untuk menunjukkan evaluasi turunan pada titik tertentu, tulis

```math
\left.\frac{dy}{dx}\right|_{x=a}=f'(a).
```

Dalam definisi limit bilangan real yang kita gunakan, $dy/dx$ bukan hasil bagi dua bilangan real tak nol yang "lebih kecil dari semua bilangan positif". Aturan tertentu nanti memungkinkan notasinya dimanipulasi seperti hasil bagi, tetapi kebenaran aturan itu berasal dari teorema, bukan dari pencoretan simbol.

Newton menggunakan notasi titik untuk laju terhadap waktu, misalnya $\dot s(t)$. Ketika variabel yang dimaksud adalah waktu, $\dot s(t)=s'(t)$.

Ada pula istilah **diferensial** yang sah untuk bagian linear perubahan. Kita akan memperkenalkannya melalui pendekatan linear lokal pada bagian 5, bukan sebagai bilangan infinitesimal real.

## 3. Dari definisi: fungsi konstan, affine, dan pangkat positif

### 3.1 Fungsi konstan dan affine

Jika $f(x)=c$, maka untuk setiap $a$ dan $h\ne0$,

```math
\frac{f(a+h)-f(a)}h=\frac{c-c}h=0.
```

Jadi $f'(a)=0$ untuk setiap $a$.

Jika $g(x)=mx+b$, maka

```math
\frac{g(a+h)-g(a)}h
=\frac{m(a+h)+b-(ma+b)}h=m.
```

Jadi $g'(a)=m$ di semua titik.

Fungsi affine berbentuk linear ditambah translasi konstanta. Gradiennya sama dengan gradien garis grafiknya. Bahkan bila konstanta $b$ sangat besar, perubahan keluaran akibat perubahan masukan tetap $mh$.

### 3.2 Kuadrat

Untuk $f(x)=x^2$,

```math
\begin{aligned}
\frac{f(a+h)-f(a)}h
&=\frac{(a+h)^2-a^2}h\\
&=\frac{2ah+h^2}h\\
&=2a+h.
\end{aligned}
```

Jadi $f'(a)=2a$.

Istilah $h^2$ tidak dibuang saat menghitung pertambahan eksak. Kita membagi dengan $h\ne0$ terlebih dahulu, setelah itu istilah $h$ tersisa memang menuju nol. Dengan demikian turunan tepat $2a$.

Sebagai contoh $a=10,h=0{,}1$:

```math
(10{,}1)^2-10^2=102{,}01-100=2{,}01.
```

Perkiraan linear menggunakan turunan $20$ kali $0{,}1$, menghasilkan $2$. Galatnya $0{,}01=h^2$. Jika ingin pertambahan eksak, kita harus mempertahankan suku tersebut.

### 3.3 Kubik

Untuk $f(x)=x^3$, ekspansi binomial memberikan

```math
(a+h)^3=a^3+3a^2h+3ah^2+h^3.
```

Karena itu,

```math
\frac{(a+h)^3-a^3}h=3a^2+3ah+h^2.
```

Ketika $h\to0$, kedua suku terakhir menuju nol. Maka $f'(a)=3a^2$.

Di titik $a=0$, turunan adalah nol. Namun fungsi $x^3$ tidak mempunyai maksimum atau minimum lokal di nol: nilai di kiri negatif dan nilai di kanan positif. Gradien nol saja belum cukup untuk menentukan ekstrem.

### 3.4 Pangkat bulat positif

Untuk bilangan bulat positif $n$, teorema binomial menghasilkan

```math
(a+h)^n
=a^n+na^{n-1}h+
\sum_{k=2}^{n}\binom nk a^{n-k}h^k.
```

Jika $n=1$, hasil bagi selisih langsung satu. Untuk $n\ge2$, setelah dikurangi $a^n$ dan dibagi $h\ne0$,

```math
\frac{(a+h)^n-a^n}{h}
=na^{n-1}+
\sum_{k=2}^{n}\binom nk a^{n-k}h^{k-1}.
```

Setiap suku dalam jumlah terakhir mengandung pangkat positif $h$. Karena jumlahnya berhingga, semuanya menuju nol. Maka

```math
\frac{d}{dx}x^n=nx^{n-1}.
```

Untuk $n=0$, gunakan kasus fungsi konstan $f(x)=1$; turunannya nol. Menulis $0\cdot x^{-1}$ pada $x=0$ justru memasukkan ekspresi yang tidak terdefinisi.

Kita dapat membuktikan rumus yang sama menggunakan identitas beda pangkat:

```math
u^n-v^n=(u-v)(u^{n-1}+u^{n-2}v+\cdots+v^{n-1}).
```

Ambil $u=a+h$, $v=a$. Setelah faktor $h=u-v$ dicoret untuk $h\ne0$, tersisa $n$ suku yang masing-masing menuju $a^{n-1}$. Hasilnya $na^{n-1}$.

Kedua cara memperlihatkan mengapa koefisien $n$ muncul. Ini bukan rumus hafalan yang kebetulan cocok dengan beberapa pangkat pertama.

### 3.5 Contoh fungsi gabungan tanpa aturan umum

Sebelum memakai aturan jumlah atau produk, kita masih bisa menurunkan polinomial tertentu melalui hasil bagi selisih.

Ambil $P(x)=2x^3-5x+1$. Maka

```math
\begin{aligned}
P(a+h)-P(a)
&=2[(a+h)^3-a^3]-5h\\
&=2(3a^2h+3ah^2+h^3)-5h.
\end{aligned}
```

Bagi dengan $h\ne0$:

```math
\frac{P(a+h)-P(a)}h
=6a^2+6ah+2h^2-5.
```

Limitnya $6a^2-5$. Ini perhitungan langsung dari ekspansi, bukan penerapan aturan diferensiasi umum yang belum dibuktikan.

## 4. Dari definisi: resiprokal, pangkat negatif, dan akar

### 4.1 Resiprokal

Untuk $f(x)=1/x$, domainnya $\mathbb R\setminus\{0\}$. Ambil $a\ne0$. Bila $h$ cukup kecil sehingga $a+h\ne0$,

```math
\begin{aligned}
\frac{f(a+h)-f(a)}h
&=\frac{\frac1{a+h}-\frac1a}{h}\\
&=\frac{a-(a+h)}{h\,a(a+h)}\\
&=-\frac1{a(a+h)}.
\end{aligned}
```

Karena $a+h\to a$ dan $a\ne0$, limitnya

```math
f'(a)=-\frac1{a^2}.
```

Gradien selalu negatif di domainnya. Ini selaras dengan penurunan fungsi $1/x$ pada masing-masing interval tanda. Namun ia bukan fungsi turun ketat pada seluruh domain terpecah bila dibandingkan melintasi nol (misalnya $-1\lt 1$, tetapi $f(-1)\lt f(1)$). Teorema monotoni pada interval akan dibahas kelak.

### 4.2 Pangkat negatif

Ambil $m$ bilangan bulat positif dan $f(x)=x^{-m}=1/x^m$ untuk $x\ne0$.

Hasil bagi selisihnya

```math
\frac{(a+h)^{-m}-a^{-m}}h
=-\frac{(a+h)^m-a^m}{h\,a^m(a+h)^m}.
```

Hasil bagi pada pembilang menuju $ma^{m-1}$ melalui pembuktian pangkat positif. Penyebut tambahan menuju $a^{2m}\ne0$. Maka

```math
f'(a)=-\frac{ma^{m-1}}{a^{2m}}
=-m a^{-m-1}.
```

Rumus pangkat berlaku bagi eksponen negatif pada domain yang menghindari nol.

Contoh $x^{-2}$ menghasilkan $-2x^{-3}$. Ini didapat tanpa membutuhkan ekspansi binomial tak berhingga untuk eksponen negatif.

### 4.3 Akar kuadrat

Untuk $f(x)=\sqrt{x}$ pada $a\gt 0$, kita memperoleh

```math
\frac{\sqrt{a+h}-\sqrt a}{h}.
```

Kalikan pembilang dan penyebut dengan $\sqrt{a+h}+\sqrt a$.

```math
\frac{\sqrt{a+h}-\sqrt a}{h}
=\frac{(a+h)-a}{h(\sqrt{a+h}+\sqrt a)}
=\frac1{\sqrt{a+h}+\sqrt a}.
```

Limitnya

```math
f'(a)=\frac1{2\sqrt a}.
```

Tidak berlaku di nol: turunan kanan di nol memiliki hasil bagi

```math
\frac{\sqrt h-0}{h}=\frac1{\sqrt h}\to+\infty.
```

Jadi tidak ada turunan real berhingga di nol.

### 4.4 Akar pangkat $q$ dan pangkat rasional

Misalkan $q\ge2$ bilangan bulat positif. Untuk $a\gt 0$, tetapkan $u=(a+h)^{1/q}$ dan $v=a^{1/q}$. Karena

```math
h=u^q-v^q=(u-v)\sum_{j=0}^{q-1}u^{q-1-j}v^j,
```

maka

```math
\frac{(a+h)^{1/q}-a^{1/q}}h
=\frac1{\sum_{j=0}^{q-1}u^{q-1-j}v^j}.
```

Ketika $h\to0$, kontinuitas akar memberi $u\to v$. Setiap suku penyebut menuju $v^{q-1}$. Ada $q$ suku, sehingga

```math
\frac{d}{dx}x^{1/q}=\frac1q x^{1/q-1}
\qquad(x\gt 0).
```

Jika $q$ ganjil, derivasi juga berlaku pada $a\lt 0$ sebab $v\ne0$ dan penyebut limit $qv^{q-1}\gt 0$. Di nol, hasil bagi akar pangkat $q$ membesar tanpa batas dari sisi yang relevan.

Untuk eksponen rasional $p/q$ dengan $p$ bilangan bulat positif dan $q$ bilangan bulat positif, gunakan

```math
\frac{(a+h)^{p/q}-a^{p/q}}h
=\frac{u^p-v^p}{u^q-v^q}.
```

Bagi pembilang dan penyebut dengan $u-v\ne0$ (karena $h\ne0$), gunakan beda pangkat pada keduanya, lalu ambil limit:

```math
\frac{p v^{p-1}}{q v^{q-1}}
=\frac pq a^{p/q-1}.
```

Untuk $p\lt 0$, lakukan seperti pangkat negatif: selisih resiprokal menghasilkan faktor tambahan $-(u^{-p}v^{-p})^{-1}$, sehingga rumus yang sama berlaku pada $a\gt 0$.

Jika $q$ ganjil dan pecahan telah disederhanakan, rumus juga berlaku pada $a\lt 0$ di mana pangkat real tersebut didefinisikan; bentuk dengan penyebut genap tidak didefinisikan real pada masukan negatif.

Di nol, jangan memakai rumus pangkat secara otomatis. Jika eksponen rasional $r\gt 1$, hasil bagi $h^r/h$ dapat menuju nol pada domain satu sisi atau dua sisi yang relevan. Jika $0\lt r\lt 1$, besar hasil bagi justru menuju tak berhingga. Eksponen $r=1$ memberi turunan satu. Eksponen negatif tidak terdefinisi di nol.

Pangkat real umum akan diperdalam setelah hubungan logaritma dan eksponensial memperoleh pembuktian yang diperlukan.

### 4.5 Contoh perubahan relatif dua besaran

Suatu tangga ideal panjang $5$ meter bersandar pada dinding. Jika kaki tangga berjarak horizontal $x$ meter dari dinding, ketinggian ujung atasnya

```math
y(x)=\sqrt{25-x^2},\qquad0\le x\le5.
```

Untuk titik dalam $0\lt a\lt 5$, hitung langsung rasio:

```math
\frac{y(a+h)-y(a)}h
=\frac{-(2ah+h^2)}
 {h[\sqrt{25-(a+h)^2}+\sqrt{25-a^2}]}.
```

Limitnya

```math
y'(a)=-\frac{a}{\sqrt{25-a^2}}.
```

Pada $a=3$, tinggi $4$ dan laju perubahan tinggi terhadap jarak horizontal adalah $-3/4$ meter per meter. Bila kaki digeser sedikit menjauhi dinding, tinggi menurun.

Jika $h=0{,}02$ meter, estimasi linear perubahan tinggi adalah $(-3/4)(0{,}02)=-0{,}015$ meter. Ini estimasi lokal, bukan perubahan eksak.

Hubungan $x^2+y^2=25$ menyatakan relasi yang implisit, artinya kedua variabel terhubung lewat persamaan. Kita memilih cabang $y\ge0$ untuk memperoleh fungsi eksplisit $y(x)$. Metode diferensiasi implisit umum akan dibahas terpisah; contoh ini memakai aljabar dan hasil bagi selisih saja.

Jika besaran $z$ tetap walaupun $x$ berubah, turunan $dz/dx=0$ asalkan $z$ memang didefinisikan sebagai fungsi konstan dari $x$. Jika hubungan fungsi belum ditetapkan sama sekali, turunan belum dapat ditanyakan. Dua situasi tersebut tidak sama.

## 5. Garis singgung, normal, dan linearitas lokal

### 5.1 Persamaan garis singgung

Jika $f$ diferensiabel di $a$, **garis singgung** grafik di $(a,f(a))$ adalah garis melalui titik itu dengan gradien $f'(a)$:

```math
T_a(x)=f(a)+f'(a)(x-a).
```

Istilah *tangent* berasal dari Latin *tangere*, menyentuh. Namun kontak yang dimaksud bukan selalu hanya satu titik perpotongan. Garis singgung didefinisikan melalui turunan dan titik acuan.

Contoh $f(x)=x^2$ di $a=3$:

```math
T_3(x)=9+6(x-3)=6x-9.
```

Jika kita mencari perpotongan garis tersebut dengan grafik,

```math
x^2-(6x-9)=(x-3)^2=0,
```

satu-satunya perpotongan adalah $x=3$.

Pada fungsi $f(x)=x^3$ di $a=2$,

```math
T_2(x)=8+12(x-2)=12x-16.
```

Namun persamaan perpotongannya

```math
x^3-12x+16=(x-2)^2(x+4)=0.
```

Perpotongan terjadi pada $x=2$ dan $x=-4$. Garis itu tetap garis singgung di $x=2$.

Sebaliknya, garis vertikal $x=a$ memotong grafik fungsi $y=f(x)$ pada satu titik, tetapi itu saja tidak membuktikan garis tersebut merupakan arah singgung. Untuk fungsi yang mempunyai turunan berhingga, arah singgung justru ditentukan oleh gradien real tersebut.

### 5.2 Garis normal dan sudut antara arah

**Garis normal** di titik singgung adalah garis tegak lurus terhadap garis singgung. Jika gradien singgung $m\ne0$, gradien normal $-1/m$.

Pada contoh $f(x)=x^2$, $a=3$, gradien singgung $6$, sehingga

```math
N(x)=9-\frac16(x-3).
```

Jika gradien singgung nol, garis normal adalah vertikal $x=a$. Jangan mencoba menghitung $-1/0$.

Bila grafik memiliki arah singgung vertikal dalam arti geometris, garis normal geometrisnya horizontal melalui titik tersebut. Ini tidak mengubah definisi turunan berhingga.

Untuk dua garis berarah dengan gradien $m_1,m_2$, vektor arahnya bisa dipilih $(1,m_1)$ dan $(1,m_2)$. Sudut terkecil $\theta\in[0,\pi/2]$ antara kedua garis memenuhi

```math
\cos\theta=
\frac{|1+m_1m_2|}{\sqrt{1+m_1^2}\sqrt{1+m_2^2}}.
```

Jika $1+m_1m_2=0$, kedua garis tegak lurus. Jika $m_1=m_2$, keduanya sejajar.

Bila kedua sumbu grafik memakai satuan atau skala yang berbeda, gradien numerik masih bermakna sebagai rasio satuan. Akan tetapi sudut visual pada layar atau kertas bergantung pada skala gambar. Jangan mengukur sudut gambar tanpa memastikan skala horizontal dan vertikal yang digunakan.

### 5.3 Menemukan titik singgung dari titik luar

Cari garis singgung grafik $y=x^2$ yang melalui $P=(2,1)$.

Jika titik singgung mempunyai absis $a$, garis singgungnya

```math
T_a(x)=a^2+2a(x-a)=2ax-a^2.
```

Karena melewati $P$, harus berlaku

```math
1=2a(2)-a^2.
```

Dengan menyusun ulang,

```math
a^2-4a+1=0.
```

Dua solusi $a=2\pm\sqrt3$ memberikan dua garis singgung berbeda.

Perhatikan bahwa $P$ bukan titik pada parabola karena $2^2=4\ne1$. Kita mencari **titik kontak**, bukan sekadar mengevaluasi turunan pada absis titik luar.

### 5.4 Turunan sebagai pendekatan affine terbaik

Definisi turunan setara dengan pernyataan berikut: terdapat bilangan $L$ dan fungsi galat $r(h)$ sehingga

```math
f(a+h)=f(a)+Lh+r(h),
\qquad
\lim_{h\to0}\frac{r(h)}h=0.
```

Bukti arah pertama: jika $f'(a)=L$, definisikan

```math
r(h)=f(a+h)-f(a)-Lh.
```

Untuk $h\ne0$,

```math
\frac{r(h)}h
=\frac{f(a+h)-f(a)}h-L\to0.
```

Arah balik: jika bentuk di atas berlaku dan $r(h)/h\to0$, maka

```math
\frac{f(a+h)-f(a)}h=L+\frac{r(h)}h\to L.
```

Jadi $f'(a)=L$.

Dalam bahasa toleransi, untuk setiap $\varepsilon\gt 0$ ada $\delta\gt 0$ sehingga

```math
0\lt |h|\lt \delta
\quad\Longrightarrow\quad
|r(h)|\lt \varepsilon|h|.
```

Galat pendekatan harus kecil dibandingkan perubahan masukan, bukan hanya kecil secara absolut.

Notasi **little-o** menulis $r(h)=o(h)$ ketika $h\to0$. Ini berarti rasio $r(h)/h$ menuju nol. Huruf $o$ kecil bukan nol dan bukan faktor numerik.

Bilangan $L$ unik. Jika dua bilangan $L,M$ memberi galat masing-masing $o(h)$, maka

```math
(L-M)h=r_M(h)-r_L(h).
```

Bagi dengan $h\ne0$ dan ambil limit, sehingga $L-M=0$.

Jadi turunan adalah gradien satu-satunya dari pendekatan affine yang galatnya lebih kecil dalam orde daripada perubahan masukan.

### 5.5 Diferensial sebagai bagian linear

Untuk perubahan masukan $h$, diferensial fungsi pada titik $a$ adalah pemetaan linear

```math
df_a(h)=f'(a)h.
```

Ini bagian linear dari pertambahan, sedangkan perubahan eksak $\Delta f=f(a+h)-f(a)$ mencakup pula galat.

Pada fungsi $x^3$ di $a=2$:

```math
\Delta f=12h+6h^2+h^3,\qquad df_2(h)=12h.
```

Untuk $h=0{,}1$, pertambahan eksak $1{,}261$, sedangkan diferensial $1{,}2$. Galat $0{,}061$.

Untuk $h=-0{,}1$, pertambahan eksak $-1{,}141$, sedangkan diferensial $-1{,}2$. Galat $0{,}059$.

Dengan mengecilkan $h$, rasio galat terhadap $|h|$ menuju nol. Inilah landasan ilmiah memperkirakan perubahan menggunakan turunan.

### 5.6 Kontak polinomial dan faktor kuadrat

Untuk sebuah polinomial $P$, gunakan ekspansi binomial tiap suku. Kita dapat menulis

```math
P(a+h)-P(a)=Lh+h^2R(h),
```

dengan $L=P'(a)$ dan $R$ polinomial terhadap $h$.

Karena $h=x-a$, selisih antara grafik dan garis singgung adalah

```math
P(x)-[P(a)+P'(a)(x-a)]
=(x-a)^2R(x-a).
```

Jadi selisih polinomial tersebut habis dibagi $(x-a)^2$. Jika selisih tidak identik nol, perpotongan di titik singgung mempunyai multiplisitas paling sedikit dua.

Sebagai contoh $P(x)=x^4$,

```math
P(x)-T_a(x)
=(x-a)^2(x^2+2ax+3a^2).
```

Pernyataan ini bukan berarti kurva harus selalu berada di satu sisi garis singgung. Pada $P(x)=x^3$ dan $a=0$, selisihnya $x^3$, yang berubah tanda di nol meskipun faktor $x^2$ ada.

## 6. Diferensiabilitas lebih kuat daripada kontinuitas

### 6.1 Bukti implikasi

**Teorema.** Jika $f$ diferensiabel di $a$ (dengan turunan berhingga), maka $f$ kontinu di $a$.

Bukti: untuk $h\ne0$,

```math
f(a+h)-f(a)
=h\frac{f(a+h)-f(a)}h.
```

Ketika $h\to0$, faktor pertama menuju nol dan faktor kedua menuju $f'(a)$ yang berhingga. Hukum produk limit memberikan

```math
\lim_{h\to0}[f(a+h)-f(a)]
=0\cdot f'(a)=0.
```

Maka $\lim_{h\to0}f(a+h)=f(a)$. Kontinuitas terbukti.

Dari teorema ini juga dapat disimpulkan bahwa jika fungsi tidak kontinu di $a$, ia tidak diferensiabel di $a$.

Perhatikan urutan implikasi:

```math
\text{diferensiabel}\Longrightarrow\text{kontinu}.
```

Sebaliknya salah, seperti ditunjukkan oleh $|x|$ di nol. Jangan membalik arah implikasi.

### 6.2 Empat pola kegagalan turunan

**Sudut atau corner.** Fungsi $|x|$ kontinu, tetapi turunan kiri dan kanan berbeda.

**Sambungan dua bagian.** Fungsi

```math
f(x)=
\begin{cases}
x^2,&x\le0,\\
2x,&x\gt 0
\end{cases}
```

kontinu di nol. Hasil bagi dari kiri $h$ menuju nol, sedangkan dari kanan $2$. Jadi tidak diferensiabel di nol.

**Gradien tak berhingga.** Fungsi $\sqrt[3]{x}$ kontinu di nol tetapi hasil bagi menuju tak berhingga. Ia tidak diferensiabel dalam arti berhingga.

**Osilasi gradien.** Fungsi

```math
f(x)=
\begin{cases}
x\cos(2/x),&x\ne0,\\
0,&x=0
\end{cases}
```

kontinu di nol sebab $|f(x)|\le|x|$. Namun hasil bagi selisih di nol bagi $h\ne0$ adalah $\cos(2/h)$. Limitnya tidak ada.

Sekarang bandingkan dengan

```math
g(x)=
\begin{cases}
x^2\cos(2/x),&x\ne0,\\
0,&x=0.
\end{cases}
```

Hasil bagi selisih $h\cos(2/h)$ mempunyai nilai mutlak paling besar $|h|$, sehingga menuju nol. Maka $g'(0)=0$.

Kedua grafik dapat berosilasi sangat cepat dekat nol. Perbedaannya ialah seberapa cepat amplitudo mereda dibandingkan dengan ukuran perubahan masukan.

Kita juga dapat membangun fungsi kontinu yang tidak diferensiabel pada tak berhingga banyak titik. Bahkan ada fungsi kontinu di seluruh garis real yang tidak diferensiabel di mana pun (contoh klasik Weierstrass). Pembuktian kasus yang terakhir memerlukan alat barisan dan deret fungsi lanjutan.

### 6.3 Teorema apit untuk turunan

Jika $F(a)=G(a)=H(a)$, dan

```math
F(x)\le G(x)\le H(x)
```

di sekitar $a$, serta $F'(a)=H'(a)=L$, maka $G'(a)=L$.

Untuk $h\gt 0$, pembagian mempertahankan arah ketaksamaan:

```math
\frac{F(a+h)-F(a)}h
\le\frac{G(a+h)-G(a)}h
\le\frac{H(a+h)-H(a)}h.
```

Jika $h\lt 0$, arah ketaksamaan bertukar. Dalam kedua kasus, batas luar menuju $L$, sehingga hasil bagi tengah juga menuju $L$.

Syarat kesamaan nilai pada titik sangat penting: ia memungkinkan kita mengurangkan konstanta yang sama sebelum membagi.

Sebagai kasus khusus, jika $|f(h)|\le |h|^\alpha$ bagi $\alpha\gt 1$, maka $f(0)=0$ dan

```math
\left|\frac{f(h)-f(0)}h\right|
\le |h|^{\alpha-1}\to0.
```

Jadi $f'(0)=0$.

Sebaliknya, jika $f(0)=0$ dan $|f(h)|\ge|h|^\beta$ bagi $0\lt \beta\lt 1$, maka besar hasil bagi selisih paling sedikit $|h|^{\beta-1}\to+\infty$. Tidak ada turunan berhingga.

### 6.4 Fungsi yang hanya dapat diturunkan pada satu titik

Definisikan

```math
f(x)=
\begin{cases}
x^2,&x\in\mathbb Q,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Di nol, $|f(h)|\le h^2$, sehingga $f'(0)=0$. Di setiap $a\ne0$, kepadatan rasional dan irasional menghasilkan dua limit keluaran berbeda, yaitu $a^2$ dan nol. Maka fungsi tidak kontinu di titik itu, dan pasti tidak diferensiabel.

Fungsi yang sangat tidak teratur di lingkungan mana pun dapat tetap mempunyai turunan pada titik khusus. Diferensiabilitas di suatu titik tidak dengan sendirinya menjamin keteraturan pada seluruh lingkungannya.

### 6.5 Fungsi Thomae kontinu di irasional tetapi tidak diferensiabel

Ingat fungsi Thomae dari Bab 3.1 A:

```math
T(x)=
\begin{cases}
1/q,&x=p/q\text{ dalam bentuk sederhana},\ q\gt 0,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Pada rasional, fungsi tidak kontinu, sehingga tidak mempunyai turunan.

Pada irasional $a$, $T(a)=0$. Ambil barisan $a+1/n$ yang seluruhnya irasional dan menuju $a$. Hasil bagi selisihnya nol.

Di sisi lain, ambil pemotongan desimal

```math
r_n=\frac{\lfloor10^n a\rfloor}{10^n}.
```

Karena $a$ irasional,

```math
0\lt a-r_n\lt 10^{-n}.
```

Bentuk sederhana $r_n=p_n/q_n$ mempunyai $q_n\le10^n$. Maka

```math
\left|\frac{T(r_n)-T(a)}{r_n-a}\right|
=\frac{1/q_n}{a-r_n}
\gt \frac{10^{-n}}{10^{-n}}=1.
```

Satu barisan hasil bagi selalu nol, sementara barisan lain mempunyai nilai mutlak lebih besar dari satu. Turunan tidak ada di $a$.

Dengan demikian Thomae tidak dapat diturunkan di mana pun, meskipun ia kontinu di setiap titik irasional. Contoh ini dibuktikan dengan fondasi yang sudah kita miliki.

### 6.6 Menyambung turunan dan membatasi arti hasil bagi simetris

Apabila dua bagian fungsi kontinu menyambung dengan nilai sama di $a$, kita masih harus memeriksa turunan satu sisinya.

Misalkan $f$ digunakan di kiri $a$, $g$ di kanan, $f(a)=g(a)$, dan $f'_-(a)=g'_+(a)=L$ berhingga. Maka fungsi hasil sambungan mempunyai turunan $L$ di $a$. Alasannya, hasil bagi kiri dan kanan adalah hasil bagi dari masing-masing bagian, dengan titik acuan yang sama.

Contoh:

```math
F(x)=
\begin{cases}
x^2,&x\le1,\\
2x-1,&x\gt 1.
\end{cases}
```

Pada $x=1$, kedua nilai sama dengan satu. Hasil bagi kiri $(2+h)$ menuju dua; hasil bagi kanan selalu dua. Maka $F'(1)=2$.

Sebuah cara menghitung perkiraan turunan adalah hasil bagi simetris

```math
S_a(h)=\frac{f(a+h)-f(a-h)}{2h}.
```

Jika $f'(a)$ ada, maka

```math
S_a(h)=\frac12
\left[
\frac{f(a+h)-f(a)}h+
\frac{f(a-h)-f(a)}{-h}
\right]\to f'(a).
```

Namun kebalikannya tidak berlaku. Untuk $f(x)=|x|$ di nol, hasil bagi simetris selalu nol, tetapi turunan biasa tidak ada.

Kita dapat pula membuktikan bahwa jika $f'(a)=L$ ada dan $h,k\gt 0$ menuju nol,

```math
\frac{f(a+h)-f(a-k)}{h+k}\to L.
```

Tuliskan pembilang sebagai dua selisih melalui $f(a)$, lalu gunakan bobot $h/(h+k)$ dan $k/(h+k)$. Kedua bobot nonnegatif dan jumlahnya satu. Karena dua hasil bagi satu sisi mendekati $L$, selisih rata-rata berbobot terhadap $L$ dibatasi oleh maksimum dua galat yang keduanya menuju nol.

Ini menjelaskan mengapa kemiringan sekan dari dua titik berbeda yang mengapit $a$ tetap mendekati turunan ketika keduanya mendekat, **jika** turunan ada.

## 7. Latihan bertahap

### A. Definisi dan notasi

1. Untuk $f(x)=5x-4$, hitung $Q_2(h)$ dan turunan di $2$ dari definisi.
2. Untuk $f(x)=x^2$, hitung $Q_{-3}(h)$, kemudian temukan pilihan $\delta(\varepsilon)$ bagi limitnya.
3. Untuk $f(x)=x^3$, hitung rasio perubahan dari $x=1$ ke $x=1{,}2$, kemudian hitung turunan di $1$.
4. Jika kecepatan rata-rata diperoleh dari $s(t)=3t^2$ meter pada interval $[2,2+h]$, temukan nilai itu dan kecepatan sesaat pada $t=2$.
5. Nyatakan dengan notasi Leibniz arti $f'(3)$ untuk $f(x)=x^4$.
6. Untuk $f(x)=x^3$, bandingkan $f'(x^2)$ dan turunan dari $g(x)=f(x^2)$ tanpa menggunakan aturan rantai.
7. Berikan fungsi pada domain $\mathbb R$ yang fungsi turunannya memiliki domain berbeda.
8. Jelaskan mengapa tidak boleh menetapkan turunan unik bagi fungsi yang hanya didefinisikan pada $\{1,2,3\}$.
9. Jelaskan perbedaan $\Delta y/\Delta x$ ketika $\Delta x=0{,}01$ dengan turunan di titik asal.
10. Misalkan $f$ dan $g$ sama pada interval $(1,3)$. Jika $f'(2)=8$, buktikan $g'(2)=8$.

### B. Turunan dari prinsip pertama

11. Buktikan turunan $f(x)=9$ dari definisi.
12. Buktikan turunan $f(x)=-7x+2$ dari definisi.
13. Hitung turunan $f(x)=x^4$ dari ekspansi binomial.
14. Gunakan identitas beda pangkat, bukan aturan pangkat yang dikutip, untuk membuktikan turunan $x^5$.
15. Hitung turunan $f(x)=3x^2-2x+8$ menggunakan hasil bagi selisih eksplisit.
16. Hitung turunan $f(x)=(x-1)^2$ dari definisi.
17. Hitung turunan $f(x)=1/(x+3)$ di $a=1$ dengan menyatukan pecahan.
18. Hitung turunan $f(x)=1/x^2$ pada $a\ne0$ dari prinsip pertama.
19. Hitung turunan $f(x)=1/x^3$ di $a=-2$.
20. Hitung turunan $\sqrt x$ di $a=9$ dengan pasangan sekawan.
21. Buktikan turunan $\sqrt[3]{x}$ di $a=-8$ dengan identitas beda kubik.
22. Hitung turunan $x^{3/2}$ pada $a=4$ memakai perbandingan beda pangkat.
23. Hitung turunan $x^{-1/2}$ pada $a=16$ dari selisih dua resiprokal akar.
24. Dari definisi, hitung turunan kanan $x^{5/3}$ di nol dan diskusikan turunan dua sisi.
25. Jelaskan mengapa akar kuadrat tidak mempunyai turunan kanan berhingga di nol.
26. Tangga panjang $13$ meter memiliki jarak kaki $x$ dari dinding. Temukan laju perubahan tinggi terhadap $x$ pada $x=5$ tanpa aturan rantai.

### C. Garis singgung dan pendekatan lokal

27. Temukan persamaan garis singgung $y=x^2$ di $x=-2$ serta garis normalnya.
28. Temukan semua perpotongan garis singgung $y=x^3$ di $x=1$ dengan grafik tersebut.
29. Tentukan persamaan garis singgung $y=1/x$ di $x=2$ dan periksa apakah memotong grafik di titik lain.
30. Tentukan titik tambahan tempat garis singgung $y=1/x^2$ di $x=1$ berpotongan dengan grafik.
31. Tentukan kedua garis singgung $y=x^2$ yang melalui $(0,-4)$.
32. Cari sudut antara garis singgung grafik $y=x^2$ dan $y=-x^2+2$ pada titik perpotongan dengan absis positif.
33. Pada lingkaran berjari-jari lima, gunakan cabang atas $y=\sqrt{25-x^2}$. Tentukan titik dengan gradien singgung $-3/4$.
34. Jika $f(x)=x^2$ dan $a=7$, hitung pertambahan eksak, pendekatan linear, dan galat untuk $h=-0{,}2$.
35. Untuk $f(x)=x^3$ di $a=-1$, tunjukkan bahwa selisih pendekatan affine dibagi $h$ menuju nol.
36. Buktikan bahwa jika dua pendekatan affine di $a$ masing-masing memiliki galat $o(h)$, gradien keduanya harus sama.
37. Untuk $P(x)=x^5$, buktikan bahwa selisih $P(x)-T_2(x)$ mempunyai faktor $(x-2)^2$.
38. Temukan turunan kanan dan kiri fungsi sambungan $f(x)=x^2$ bagi $x\le2$ dan $f(x)=4x-4$ bagi $x\gt 2$ di $x=2$.

### D. Kontinuitas dan batas diferensiabilitas

39. Buktikan langsung bahwa diferensiabilitas di $a$ mengakibatkan kontinuitas di $a$.
40. Jelaskan apakah fungsi $f(x)=\sqrt{|x|}$ mempunyai turunan di nol, dan bagaimana arah sekannya.
41. Definisikan $f(x)=x\sin(3/x)$ untuk $x\ne0$ dan $f(0)=0$. Buktikan kontinuitas, lalu tunjukkan tidak diferensiabel di nol.
42. Ubah contoh soal sebelumnya dengan faktor $x^3$ menggantikan $x$. Buktikan bahwa turunan di nol ada.
43. Jika $|f(x)|\le |x|^{5/4}$ untuk semua $x$ dekat nol, buktikan $f'(0)=0$.
44. Jika $f(0)=0$ dan $|f(x)|\ge |x|^{2/3}$ untuk semua $x$ dekat nol, buktikan turunan berhingga tidak ada.
45. Definisikan $g(x)=|x|^3$ bila rasional, nol bila irasional. Tentukan semua titik diferensiabilitas.
46. Untuk fungsi Thomae di sebuah titik irasional $a$, jelaskan dua jenis barisan yang membuktikan tidak adanya turunan.
47. Jika $f(x)=|x-2|$, hitung hasil bagi simetris di $2$ dan bandingkan dengan turunan biasa.
48. Buktikan bahwa jika $f'(a)$ ada, maka untuk $h,k\gt 0$ yang keduanya menuju nol, hasil bagi $(f(a+h)-f(a-k))/(h+k)$ menuju $f'(a)$.
49. Tentukan domain turunan fungsi lantai $f(x)=\lfloor x\rfloor$ pada seluruh garis real.
50. Dalam teorema apit turunan, berikan contoh yang menunjukkan bahwa kesamaan nilai $F(a)=G(a)=H(a)$ tidak dapat dihapus.

## 8. Pembahasan latihan

1. $Q_2(h)=[5(2+h)-4-(10-4)]/h=5$. Maka $f'(2)=5$.
2. $Q_{-3}(h)=(-3+h)^2/h-9/h=-6+h$. Limit $-6$ terbukti dengan $\delta=\varepsilon$.
3. Rasio selama kenaikan $0{,}2$ adalah $(1{,}2^3-1)/0{,}2=(1{,}728-1)/0{,}2=3{,}64$. Turunan di $1$ ialah $3$ melalui ekspansi kubik.
4. Rasio $[3(2+h)^2-12]/h=12+3h$ m/s. Kecepatan sesaat $12$ m/s.
5. Tulis $\left.\frac{d(x^4)}{dx}\right|_{x=3}=f'(3)=4\cdot3^3=108$.
6. $f'(x^2)=3x^4$. Fungsi $g(x)=x^6$, sehingga turunan dari ekspansi binomial adalah $6x^5$. Kedua ekspresi berbeda.
7. $f(x)=|x|$ didefinisikan di seluruh real, tetapi turunannya hanya ada pada $\mathbb R\setminus\{0\}$.
8. Semua titik terisolasi. Tidak ada masukan berbeda yang arbitrer dekat salah satu titik. Hasil bagi selisih tidak mempunyai limit unik yang ditentukan oleh definisi biasa.
9. Rasio dengan $0{,}01$ mengukur perubahan antara dua masukan yang berbeda. Turunan adalah limit hasil bagi selisih ketika perubahan mendekati nol dari semua arah relevan; satu rasio berhingga bukan bukti nilai limit.
10. Untuk $|h|\lt 1$, titik $2+h$ berada dalam $(1,3)$, dan nilai $f,g$ sama di sana serta di $2$. Maka hasil bagi selisih keduanya sama. Turunan $g$ juga delapan.
11. $[9-9]/h=0$ bagi semua $h\ne0$, sehingga limit nol.
12. Rasio $[-7(a+h)+2-(-7a+2)]/h=-7$.
13. Ekspansi $(a+h)^4-a^4=4a^3h+6a^2h^2+4ah^3+h^4$. Setelah dibagi $h$, limitnya $4a^3$.
14. $(a+h)^5-a^5=h[(a+h)^4+(a+h)^3a+(a+h)^2a^2+(a+h)a^3+a^4]$. Bagi dengan $h\ne0$. Kelima suku menuju $a^4$, hasilnya $5a^4$.
15. Selisihnya $3(2ah+h^2)-2h$, maka rasio $6a+3h-2$, dan limit $6a-2$.
16. Selisih $(a-1+h)^2-(a-1)^2=2(a-1)h+h^2$. Rasio menuju $2(a-1)$.
17. Di $a=1$, rasio

```math
\frac{\frac1{4+h}-\frac14}{h}=-\frac1{4(4+h)}\to-\frac1{16}.
```

18. Hasil bagi

```math
-\frac{(a+h)^2-a^2}{h a^2(a+h)^2}
=-\frac{2a+h}{a^2(a+h)^2}\to-\frac2{a^3}.
```

19. Gunakan hasil pangkat negatif yang diturunkan dari definisi, $-3a^{-4}$. Pada $a=-2$, nilai $-3/16$.
20. $\frac{\sqrt{9+h}-3}{h}=\frac1{\sqrt{9+h}+3}\to1/6$.
21. Tetapkan $u=\sqrt[3]{-8+h}$ dan $v=-2$. Maka $h=u^3-v^3$ dan rasio $1/(u^2+uv+v^2)\to1/(4+4+4)=1/12$.
22. Dengan $u=\sqrt{4+h}$ dan $v=2$, rasio $(u^3-v^3)/(u^2-v^2)$ setelah pencoretan menjadi $(u^2+uv+v^2)/(u+v)\to12/4=3$.
23. Untuk $u=\sqrt{16+h}$, $v=4$, hasil bagi selisih

```math
\frac{1/u-1/v}{u^2-v^2}
=-\frac1{uv(u+v)}\to-\frac1{128}.
```

24. $x^{5/3}$ didefinisikan real di kedua sisi nol melalui akar kubik. Untuk $h\ne0$, rasio $h^{5/3}/h=(\sqrt[3]h)^2\to0$. Jadi turunan dua sisi nol, termasuk kanan.
25. Rasio kanan $\sqrt h/h=1/\sqrt h\to+\infty$. Tidak ada limit real berhingga.
26. $y(x)=\sqrt{169-x^2}$. Dari rasionalisasi seperti pada pembahasan tangga, $y'(a)=-a/\sqrt{169-a^2}$. Pada $a=5$, nilai $-5/12$ meter per meter.
27. Titik $(-2,4)$ dan gradien $-4$. Garis singgung $y=4-4(x+2)=-4x-4$. Normal $y=4+(x+2)/4$.
28. Gradien $3$ dan garis singgung $y=3x-2$. Perpotongan memecahkan $x^3-3x+2=(x-1)^2(x+2)=0$. Titik $(1,1)$ dan $(-2,-8)$.
29. Gradien $-1/4$ di $(2,1/2)$, garis singgung $y=1-x/4$. Perpotongan $1/x=1-x/4$ setara dengan $(x-2)^2=0$ bagi $x\ne0$. Tidak ada titik tambahan.
30. Pada $a=1$, gradien $-2$ dan garis singgung $y=3-2x$. Perpotongan $1/x^2=3-2x$ setara dengan $2x^3-3x^2+1=(x-1)^2(2x+1)=0$. Titik tambahan $(-1/2,4)$.
31. Garis singgung di $a$ adalah $y=2ax-a^2$. Melewati $(0,-4)$ jika $a^2=4$. Jadi $a=\pm2$ dan garisnya $y=4x-4$ serta $y=-4x-4$.
32. Perpotongan positif dari $x^2=-x^2+2$ ialah $x=1$. Gradien masing-masing $2$ dan $-2$. Gunakan sudut garis:

```math
\cos\theta=\frac{|1-4|}{\sqrt5\sqrt5}=\frac35.
```

Jadi sudut terkecil $\theta=\arccos(3/5)$, sekitar $53{,}13^\circ$.
33. Dari rasionalisasi, gradien $-x/\sqrt{25-x^2}$. Syarat $x/\sqrt{25-x^2}=3/4$ mengharuskan $x\gt 0$. Kuadratkan: $16x^2=9(25-x^2)$, sehingga $x^2=9$. Pilih $x=3$ dan $y=4$.
34. Eksak $(6{,}8)^2-49=46{,}24-49=-2{,}76$. Linear $14(-0{,}2)=-2{,}8$, galat $0{,}04$.
35. $f(-1+h)=-1+3h-3h^2+h^3$. Pendekatan affine $-1+3h$. Galat $-3h^2+h^3$; setelah dibagi $h$ menjadi $-3h+h^2\to0$.
36. Jika gradien $L,M$ memberi dua galat $o(h)$, kurangkan persamaan representasinya untuk memperoleh $(L-M)h=r_M(h)-r_L(h)$. Setelah dibagi $h$ dan diambil limit, $L-M=0$.
37. Ekspansi $P(2+h)=32+80h+80h^2+40h^3+10h^4+h^5$. Pendekatan affine $32+80h$. Selisih $h^2(80+40h+10h^2+h^3)$, sehingga faktor $(x-2)^2$ ada.
38. Kedua nilai di $2$ sama dengan empat. Hasil bagi kiri $4+h$, kanan $4$. Kedua limit empat, sehingga turunan ada.
39. $f(a+h)-f(a)=hQ_a(h)$. Karena $Q_a(h)\to f'(a)$ berhingga, hukum produk limit memberi nol, yakni kontinuitas.
40. Hasil bagi di nol sama dengan $1/\sqrt h$ untuk $h\gt 0$ dan $-1/\sqrt{-h}$ untuk $h\lt 0$. Gradien kanan menuju $+\infty$, kiri menuju $-\infty$. Arah garis sekan secara geometris mendekati vertikal, tetapi turunan berhingga tidak ada.
41. $|f(x)|\le |x|$ memberi kontinuitas di nol. Hasil bagi $\sin(3/h)$ tidak punya limit: pilih $h_n=3/(\pi/2+2n\pi)$ dan $k_n=3/(3\pi/2+2n\pi)$ yang menuju nol, memberi $1$ dan $-1$.
42. Hasil bagi sekarang $h^2\sin(3/h)$, dengan nilai mutlak paling besar $h^2\to0$. Jadi turunan nol.
43. Syarat memberi $f(0)=0$. Nilai mutlak hasil bagi tidak melebihi $|h|^{1/4}\to0$. Turunan nol.
44. Nilai mutlak hasil bagi paling sedikit $|h|^{-1/3}\to+\infty$. Limit berhingga tidak mungkin ada.
45. Di nol, $|g(h)|\le|h|^3$ memberi turunan nol. Di setiap titik $a\ne0$, barisan rasional dan irasional memberi limit berbeda $|a|^3$ dan nol, sehingga tidak kontinu dan tidak diferensiabel.
46. Ambil $a+1/n$, semuanya irasional, sehingga hasil bagi nol. Ambil pemotongan desimal $r_n=\lfloor10^na\rfloor/10^n$ dengan $q_n\le10^n$, $0\lt a-r_n\lt 10^{-n}$. Nilai mutlak hasil bagi $T(r_n)/(r_n-a)\gt 1$. Maka limit gagal.
47. Pada $a=2$, $f(2+h)=|h|=f(2-h)$, sehingga hasil bagi simetris nol. Turunan kanan satu dan kiri negatif satu; turunan biasa tidak ada.
48. Tuliskan

```math
\frac{f(a+h)-f(a-k)}{h+k}
=\frac{h}{h+k}\frac{f(a+h)-f(a)}h
+\frac{k}{h+k}\frac{f(a-k)-f(a)}{-k}.
```

Jika $L=f'(a)$, kurangi $L$ dari kedua ruas. Besar galat ruas kanan paling besar maksimum dua galat hasil bagi, karena bobot nonnegatif dan jumlah satu. Kedua galat menuju nol ketika $h,k\to0^+$, sehingga hasil bagi gabungan menuju $L$.


49. Untuk $x$ noninteger, ada lingkungan yang tidak melewati integer mana pun. Fungsi lantai konstan di sana, sehingga turunannya nol. Di setiap integer, limit keluaran dari kiri berbeda satu dari nilai di titik tersebut. Fungsi tidak kontinu, sehingga tidak diferensiabel di sana. Domain turunan $\mathbb R\setminus\mathbb Z$.

50. Ambil $a=0$, $F(x)=-1$, $G(x)=|x|$ pada $(-1,1)$, dan $H(x)=2$. Berlaku $F\le G\le H$ serta $F'(0)=H'(0)=0$. Tetapi nilai di nol tidak sama dan $G$ tidak diferensiabel di nol. Syarat kesamaan nilai diperlukan.

## 9. Evaluasi mandiri Bab 4.1 A

Setiap soal bernilai empat poin. Tunjukkan domain, hasil bagi selisih, penyederhanaan saat $h\ne0$, dan limit. Untuk soal konseptual, sertakan hipotesis dan batas kesimpulan.

1. Dari definisi, turunkan fungsi $f(x)=4x^3-2x^2+1$ di $a=2$.
2. Buktikan rumus turunan $x^n$ untuk $n$ bilangan bulat positif melalui teorema binomial atau identitas beda pangkat; jelaskan kasus $n=0$.
3. Hitung turunan $f(x)=1/x^4$ pada $x\ne0$ tanpa menggunakan aturan hasil bagi.
4. Hitung turunan $f(x)=\sqrt[3]x$ di $a=27$, dan jelaskan bagaimana perilaku hasil bagi selisih di nol.
5. Untuk $f(x)=\sqrt{36-x^2}$ pada $(-6,6)$, gunakan rasionalisasi untuk mendapatkan turunan, lalu hitung gradien singgung di $x=3$.
6. Tentukan persamaan garis singgung dan garis normal $y=x^3$ di $x=-2$. Apakah garis singgung memotong grafik di titik lain?
7. Untuk fungsi $f(x)=x^4$ pada $a=1$, temukan bentuk eksak $f(1+h)$ sebagai pendekatan affine ditambah galat $r(h)$. Buktikan $r(h)=o(h)$.
8. Buktikan teorema diferensiabilitas mengakibatkan kontinuitas. Berikan contoh fungsi kontinu tetapi tidak diferensiabel di suatu titik dengan kedua turunan satu sisi berbeda.
9. Definisikan $f(x)=x^2\sin(5/x)$ bagi $x\ne0$ dan $f(0)=0$. Buktikan turunan di nol ada. Bandingkan dengan fungsi yang memakai faktor $x$ saja.
10. Tentukan $m,b$ agar fungsi yang bernilai $x^2+1$ bagi $x\le3$ dan $mx+b$ bagi $x\gt 3$ kontinu dan diferensiabel di $3$. Jelaskan mengapa memenuhi syarat kontinuitas saja tidak cukup.

## 10. Kunci evaluasi

1. Selisih

```math
\begin{aligned}
f(2+h)-f(2)
&=4(12h+6h^2+h^3)-2(4h+h^2)\\
&=40h+22h^2+4h^3.
\end{aligned}
```

Setelah dibagi $h\ne0$ dan diambil limit, nilai $40$.

2. Ekspansi binomial memberi $(a+h)^n-a^n=na^{n-1}h+\sum_{k=2}^n\binom nk a^{n-k}h^k$. Bagi dengan $h\ne0$, lalu setiap suku sisa memiliki pangkat positif $h$ yang menuju nol. Maka turunan $na^{n-1}$. Untuk $n=1$ langsung satu; untuk $n=0$ merupakan konstanta satu, turunannya nol.

3. Hasil bagi

```math
\frac{(x+h)^{-4}-x^{-4}}h
=-\frac{(x+h)^4-x^4}{h\,x^4(x+h)^4}.
```

Nominator yang sudah dibagi $h$ menuju $4x^3$. Faktor penyebut lain menuju $x^8\ne0$. Hasilnya $-4/x^5$.

4. Jika $u=\sqrt[3]{27+h}$ dan $v=3$, hasil bagi $1/(u^2+uv+v^2)\to1/27$. Di nol, hasil bagi $1/(\sqrt[3]h)^2\to+\infty$, sehingga tidak ada turunan berhingga.

5. Untuk $x\in(-6,6)$,

```math
\frac{\sqrt{36-(x+h)^2}-\sqrt{36-x^2}}h
=\frac{-2x-h}{\sqrt{36-(x+h)^2}+\sqrt{36-x^2}}.
```

Limitnya $-x/\sqrt{36-x^2}$. Pada $x=3$, nilainya $-3/\sqrt{27}=-1/\sqrt3$.

6. Titik singgung $(-2,-8)$ dan gradien $3(-2)^2=12$. Garis singgung $y=-8+12(x+2)=12x+16$. Normal $y=-8-(x+2)/12$. Perpotongan tambahan diperoleh dari

```math
x^3-12x-16=(x+2)^2(x-4)=0,
```

sehingga titik tambahan $(4,64)$.

7. Ekspansi memberi $f(1+h)=1+4h+6h^2+4h^3+h^4$. Pendekatan affine $1+4h$; galat $r(h)=6h^2+4h^3+h^4$. Karena $r(h)/h=6h+4h^2+h^3\to0$, galat $o(h)$.

8. Identitas $f(a+h)-f(a)=h[f(a+h)-f(a)]/h$ berlaku bagi $h\ne0$. Karena faktor pertama menuju nol dan hasil bagi menuju turunan berhingga, selisih keluaran menuju nol. Jadi kontinu. Contoh kebalikan gagal ialah $f(x)=|x|$ di nol dengan turunan sisi kiri $-1$ dan kanan $1$.

9. Hasil bagi di nol adalah $h\sin(5/h)$, yang nilai mutlaknya $\le|h|$. Maka $f'(0)=0$. Fungsi dengan faktor $x$ menghasilkan hasil bagi $\sin(5/h)$ yang tidak memiliki limit karena barisan $h_n=5/(\pi/2+2n\pi)$ dan $k_n=5/(3\pi/2+2n\pi)$ memberi dua keluaran berbeda.

10. Nilai kiri di $3$ adalah $10$, sehingga kontinuitas memerlukan $3m+b=10$. Turunan kiri $6$, karena rasio selisih polinomial $6+h$; turunan kanan $m$. Jadi $m=6$ dan $b=10-18=-8$. Jika hanya memenuhi $3m+b=10$, misalnya $m=0,b=10$, kedua bagian menyambung kontinu tetapi turunan kiri dan kanan berbeda.

**Gerbang penguasaan:** capai minimal 32 dari 40 poin sebelum melanjutkan. Jika soal 1–5 salah, ulangi penyederhanaan hasil bagi sebelum limit dan domain akar atau penyebut. Jika soal 6–7 salah, ulangi definisi singgung serta pendekatan affine dengan galat relatif terhadap $h$. Jika soal 8–10 salah, ulangi arah implikasi kontinuitas dan uji turunan dari dua sisi.

## 11. Atribusi dan batas pembahasan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 9 hlm. cetak 149–167 (PDF 168–186) dibaca penuh. Landasan: hasil bagi selisih, definisi turunan dan garis singgung, fungsi turunan dan domain, laju sesaat, notasi, prinsip pertama pangkat dan akar, kontak polinomial, contoh tidak diferensiabel, Thomae, teorema apit dan hasil bagi simetris. Turunan tingkat lanjut, transformasi umum dan keluarga soal fisika lanjutan pada bagian akhir sumber diperdalam dalam bab terkait, bukan diklaim selesai dalam bab ini.
- **R3:** Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy*, edisi perluasan 1998, Bab III–IV hlm. cetak 45–58 (PDF 52–65), dan Bab X hlm. cetak 103–115 (PDF 110–122), dibaca penuh. Konsep perubahan dua besaran, tanda, contoh tangga, fungsi pangkat, geometri gradien, garis singgung dan sudut menjadi landasan. Manipulasi infinitesimal sumber diterjemahkan menjadi limit yang sah pada real; suku kecil tidak dihapus sebelum perhitungan eksak. Teorema Rolle dan nilai rata-rata pada postscript Bab X akan dibuktikan kemudian.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996, Bab VIII §2 hlm. cetak 414–427 (PDF 439–452), §4 hlm. cetak 433–436 (PDF 458–461), dan Supplement VIII §1 tentang diferensiabilitas hlm. cetak 462–464 (PDF 487–489), diperiksa melalui OCR. Pengertian sekan, posisi limit, perubahan, dan kritik terhadap interpretasi simbol Leibniz sebagai hasil bagi infinitesimal merupakan landasan. Turunan kedua, aturan teknik diferensiasi dan pengujian ekstrem ditangani lebih lanjut.
- Seluruh contoh, tabel, latihan, evaluasi, dan pembahasan dikembangkan secara orisinal. Aturan umum jumlah, produk, hasil bagi, rantai, dan fungsi invers tidak digunakan sebagai alat yang belum dibuktikan di sini.
