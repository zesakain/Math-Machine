# Bab CI 2.1 C — Evaluasi penguasaan limit fungsi

Pada bagian A dan B, kita membangun teori limit fungsi satu variabel melalui definisi epsilon–delta, lalu menurunkan hukum limit, teorema apit, dan beberapa bentuk pendekatan. Sekarang kita menguji apakah Anda dapat memilih pembuktian yang sesuai tanpa selalu diberi metode.

Bedakan perhitungan, pembuktian keberadaan, dan pembuktian kegagalan limit. Fungsi dapat mempunyai limit di titik yang tidak berada dalam domain, dan dua fungsi yang sama di sekitar titik dapat memiliki nilai berbeda tepat di pusatnya.

## 1. Petunjuk

Terdapat 24 soal utama dengan empat poin per soal, total 96. Empat tantangan opsional menambah latihan pembuktian.

Untuk soal epsilon–delta, nyatakan secara eksplisit urutan kuantifier: untuk setiap toleransi epsilon positif, pilih delta positif bergantung pada epsilon (serta konstanta dan titik yang tetap), bukan pada titik x yang sedang diuji. Untuk membuktikan kegagalan suatu limit, pilih toleransi yang memang mematahkan calon nilai untuk setiap delta.

Pada soal hukum limit, jangan mengutip aturan hasil bagi bila penyebut mendekati nol. Tunjukkan domain, penyederhanaan yang sah pada sekitar titik, atau gunakan estimasi.

## 2. Soal utama (24 soal)

### Bagian A — definisi, delta dan prinsip lokal

1. Diberikan $D=\{2\}\cup[5,8]$ dan fungsi f pada D. Apakah pernyataan $\lim_{x\to2}f(x)=L$ untuk setiap L dapat muncul jika kita memakai definisi tanpa syarat akumulasi? Jelaskan mengapa definisi bermakna mensyaratkan titik akumulasi.
2. Buktikan $\lim_{x\to-1}(4x-5)=-9$ dengan delta eksplisit.
3. Buktikan $\lim_{x\to3}(2x^2-x)=15$ dengan delta eksplisit dan kontrol faktor tambahan.
4. Buktikan $\lim_{x\to2}5/(x+2)=5/4$ tanpa mengutip hukum hasil bagi. Nyatakan syarat penyebut aman.
5. Hitung $\lim_{x\to4}(\sqrt{x}-2)/(x-4)$ dengan pasangan sekawan. Buktikan nilai limit melalui hukum yang sah.
6. Jika f dan g pada domain berbeda tetapi berimpit pada lingkungan tertusuk yang sama di sekitar a dan keduanya memiliki titik akumulasi a dari domain yang sama di lingkungan itu, buktikan keberadaan limit f ekuivalen dengan keberadaan limit g dan nilainya sama.

### Bagian B — aljabar limit, ketaksamaan dan penyangkal

7. Diketahui $\lim f=3$ dan $\lim g=-2$ pada x menuju a. Berikan syarat galat konkret yang menjamin $|fg+6|<\varepsilon$ bagi semua masukan cukup dekat.
8. Diketahui $g(x)\to-4$. Buktikan $1/g(x)\to-1/4$ dengan kontrol tanda, nilai mutlak dan penyebut.
9. Untuk $F(x)=|x|\cos(3/x)$ pada x taknol, buktikan limit 0 dengan apit dalam bentuk epsilon–delta.
10. Buktikan jika $f(x)\to L$ dan $g(x)\to M$ pada domain bersama, maka $\max(f,g)\to\max(L,M)$.
11. Berikan contoh fungsi f dan g yang masing-masing tidak mempunyai limit dekat 0, tetapi f+g dan fg keduanya memiliki limit. Apakah ini bertentangan dengan hukum limit?
12. Andaikan f→0 dan g tidak mempunyai limit. Berikan contoh fg→0 dan contoh fg tidak mempunyai limit real hingga. Jelaskan mengapa syarat keterbatasan lokal g mengubah kesimpulan.

### Bagian C — sudut, pendekatan sisi, tak hingga dan singularitas

13. Gunakan ketaksamaan geometri $\cos h\le\sin h/h\le1$ untuk h taknol dekat 0, serta estimasi cos, untuk membuktikan limit $\sin h/h=1$. Jelaskan syarat radian.
14. Hitung

```math
\lim_{x\to0}\frac{\sin(5x)}{\sin(3x)}.
```

Tulis ulang hasil bagi dan pastikan penyebut tidak nol pada lingkungan tertusuk yang dipilih.

15. Hitung

```math
\lim_{x\to0}\frac{1-\cos(4x)}{x^2}
```

dari identitas sudut setengah dan limit sinus.

16. Definisikan $F(x)=\lfloor 2x\rfloor$ untuk x real. Tentukan limit kiri, limit kanan dan nilai F pada x=3/2. Apakah limit dua sisi ada?
17. Untuk $R(x)=(3x^2-2)/(5x^2+x+1)$, tentukan limit saat x→+∞ dan x→−∞ dengan metode pembagian pangkat dominan.
18. Untuk $H(x)=(x+1)/(x-2)^2$, tentukan arah limit saat x→2 dari kiri dan kanan. Buktikan dengan ambang M>0, bukan mengganti penyebut dengan nol.

### Bagian D — definisi lanjutan, variabel pengganti dan generalisasi

19. Berikan penyangkal untuk klaim jika galat |f(x)−L|<ε berlaku untuk $0<|x-a|<\delta$, maka galat <ε/2 pasti berlaku pada $\delta/2$.
20. Misalkan $F(x)=1$ bila x rasional dan -1 bila irasional. Dengan kerapatan kedua himpunan, buktikan tak ada limit real pada titik a mana pun.
21. Untuk $F(x)=x$ jika x rasional dan $F(x)=-x$ jika x irasional, buktikan bahwa limit ada pada 0 tetapi tidak pada a≠0.
22. Buktikan jika $\lim_{x\to0^+}f(x)=L$, maka $\lim_{h\to0}f(h^2)=L$ asalkan domain memuat lingkungan kanan tertusuk. Jelaskan mengapa ini tidak selalu memberi limit dua sisi f.
23. Andaikan f merupakan fungsi real pada sekitar titik a dengan limit L≠0. Buktikan jika fg memiliki limit hingga, maka g memiliki limit hingga. Apa yang terjadi jika L=0?
24. Buktikan untuk $f(x)=\sin(1/x)$ dan $g(x)=x$ pada x≠0 bahwa g→0 tetapi f tidak mempunyai limit; produk fg tetap menuju 0. Jelaskan perbedaan peran keterbatasan f dan keberadaan limit f.

## 3. Tantangan opsional

**T1.** Buktikan jika f merupakan fungsi pada sekitar 0 dan |f(x)|→+∞, maka untuk setiap g yang tidak memiliki limit real hingga, produk fg juga tidak memiliki limit real hingga. Jelaskan penggunaan resiprokal f.

**T2.** Andaikan f tidak memiliki limit real hingga dan juga tidak memenuhi |f|→∞, tetapi ada c>0 dan radius δ sehingga |f(x)|>c pada lingkungan tertusuk tersebut. Buktikan ada fungsi g yang tidak memiliki limit hingga, namun fg memiliki limit. Petunjuk: analisis g=1/f dan konsekuensi jika g mempunyai limit real.

**T3.** Untuk fungsi f real pada sekitar 0, andaikan terdapat titik-titik berbeda $x_n\ne0$ menuju 0 dengan $|f(x_n)|<1/n$. Bangun g yang tidak memiliki limit tetapi fg menuju nol. Jelaskan mengapa harus memilih titik-titik berbeda dan tidak mengisi seluruh lingkungan dengan nilai satu.

**T4.** Buktikan jika dua limit sisi berhingga ada dan memenuhi $\lim_{x\to a^-}f(x)<\lim_{x\to a^+}f(x)$, maka ada radius δ>0 sehingga f(x)<f(y) bagi semua x<a<y dalam radius δ (domain kedua sisi). Apakah converse benar? Berikan contoh.

## 4. Pembahasan Bagian A

**1.** Ya, tanpa syarat akumulasi, pilih δ kurang dari 3. Tidak ada x di D dengan $0<|x-2|<\delta$. Implikasi definisi menjadi benar secara kosong (premis tidak pernah terpenuhi) untuk semua L. Agar ketunggalan limit bermakna, a harus merupakan titik akumulasi domain: setiap radius positif mengandung paling sedikit satu titik domain lain dari a.

**2.** Untuk ε>0,

```math
|(4x-5)-(-9)|=4|x+1|.
```

Pilih δ=ε/4. Maka $0<|x+1|<\delta$ memberi galat <ε.

**3.** Faktorkan

```math
|2x^2-x-15|=|(x-3)(2x+5)|.
```

Jika $|x-3|<1$, maka |x|<4, sehingga $|2x+5|<13$. Pilih $\delta=\min(1,\varepsilon/13)$. Galat <13δ≤ε.

**4.** Jika |x−2|<1, maka x>1, sehingga $|x+2|>3$. Dengan demikian,

```math
\left|\frac5{x+2}-\frac54\right|
=\frac{5|x-2|}{4|x+2|}
<\frac5{12}|x-2|.
```

Pilih $\delta=\min(1,12\varepsilon/5)$. Penyebut tidak nol pada lingkungan tersebut, dan galat <ε.

**5.** Untuk x≥0, x≠4,

```math
\frac{\sqrt x-2}{x-4}
=\frac1{\sqrt x+2}.
```

Karena limit $\sqrt x\to2$ pada x→4 dan penyebut $\sqrt x+2\to4\ne0$, hukum hasil bagi memberi 1/4. Sifat lokal membuat hasil ini berlaku untuk fungsi awal yang tetap tidak terdefinisi di 4.

**6.** Andaikan radius r>0 menjamin domain dan nilai kedua fungsi sama ketika 0<|x−a|<r. Jika f→L, untuk setiap ε ada δ_f yang menjamin galat pada domain f. Pilih δ=min(r,δ_f). Pada domain g dalam radius itu, nilai g sama dengan f sehingga galat sama. Jadi g→L. Arah sebaliknya mengikuti pertukaran peran f dan g. Titik akumulasi bersama memastikan limit unik dan tidak kosong.

## 5. Pembahasan Bagian B

**7.** Minta $|f-3|<\min(1,\varepsilon/4)$, sehingga |f|<4. Minta pula $|g+2|<\varepsilon/8$. Dengan radius minimum,

```math
|fg+6|
=|f(g+2)-2(f-3)|
\le|f||g+2|+2|f-3|
<\varepsilon/2+\varepsilon/2=\varepsilon.
```

Di sinilah batas lokal diperlukan; tanpa batas terhadap f, galat g yang kecil belum langsung mengendalikan produk.

**8.** Minta $|g+4|<\min(2,8\varepsilon)$, sehingga g berada pada (-6,-2) dan |g|>2. Maka

```math
\left|\frac1g+\frac14\right|
=\frac{|g+4|}{4|g|}
<\frac{|g+4|}8<\varepsilon.
```

Penyebut sah dan tandanya negatif pada lingkungan yang dipilih.

**9.** Pada x≠0, $- |x|\le |x|\cos(3/x)\le|x|$. Untuk ε>0 pilih δ=ε. Jika $0<|x|<\delta$, nilai berada di antara -ε dan ε, sehingga limit 0. Argumen cos terus berubah, tetapi faktor |x| mengikat keluarannya.

**10.** Identitas

```math
\max(f,g)=\frac{f+g+|f-g|}{2}.
```

Hukum jumlah/selisih dan kesinambungan nilai mutlak terhadap limit (dari $||u|-|v||\le|u-v|$) memberi limit $(L+M+|L-M|)/2=\max(L,M)$.

**11.** Pada x≠0, gunakan fungsi tanda $f(x)=1$ untuk x>0 dan -1 untuk x<0. Tetapkan $g=-f$. Keduanya tidak memiliki limit dua sisi, tetapi f+g=0 dan fg=−1. Hukum jumlah/produk membutuhkan limit setiap faktor sebagai hipotesis bagi kesimpulan; ia tidak mengatakan bahwa keberadaan limit hasil memaksa setiap faktor mempunyai limit.

**12.** Ambil f=x dan g=sin(1/x). Maka fg dibatasi magnitudonya oleh |x| sehingga menuju nol, sementara g berosilasi. Sebaliknya, ambil f=x dan $g=1/x^2$. Produknya 1/x, tidak memiliki limit real hingga dua sisi. Jika g terbatas lokal, misalnya |g|≤M, maka $|fg|\le M|f|\to0$. Itulah syarat tambahan yang membuat klaim sah.

## 6. Pembahasan Bagian C

**13.** Untuk $0<|h|<\pi/2$, ketaksamaan sektor–segitiga memberi $\cos h\le\sin h/h\le1$. Identitas setengah sudut memberi $0\le1-\cos h\le h^2/2$. Maka

```math
0\le 1-\frac{\sin h}{h}\le\frac{h^2}{2}.
```

Pilih $\delta=\min(\pi/2,\sqrt{2\varepsilon})$. Jika $0<|h|<\delta$, galat hasil bagi dari 1 kurang dari ε. Karena pembuktian membandingkan panjang busur dengan radian, ukuran derajat harus dikonversikan.

**14.** Untuk x dekat nol dan taknol, kita dapat memilih $|3x|<\pi/2$ sehingga $\sin3x$ tidak nol. Tulis

```math
\frac{\sin5x}{\sin3x}
=\frac53\frac{\sin5x/(5x)}{\sin3x/(3x)}.
```

Kedua hasil bagi di kanan mendekati 1, dan limit penyebut tidak nol. Hukum hasil bagi memberi 5/3.

**15.** Karena $1-\cos4x=2\sin^2(2x)$,

```math
\frac{1-\cos4x}{x^2}
=8\left(\frac{\sin2x}{2x}\right)^2.
```

Limit hasil bagi terakhir 1, sehingga hasil 8. Rumus awal tetap tidak terdefinisi di 0.

**16.** Untuk x dekat 3/2 dari kiri, $2\le2x<3$ sehingga F=2. Maka limit kiri 2. Dari kanan yang cukup dekat, $3<2x<4$ sehingga F=3, limit kanan 3. Nilai F(3/2)=3. Karena kedua limit sisi tidak sama, limit dua sisi tidak ada.

**17.** Tulis untuk x taknol,

```math
R(x)=\frac{3-2/x^2}{5+1/x+1/x^2}.
```

Pada kedua arah tak hingga, 1/x dan 1/x² mendekati nol. Penyebut limit 5 taknol sehingga kedua limit sama dengan 3/5.

**18.** Ambil M>0. Jika $|x-2|<1$, x>1, sehingga x+1>2. Pilih

```math
\delta=\min(1,\sqrt{2/M}).
```

Untuk $0<|x-2|<\delta$, penyebut positif dan kurang dari 2/M. Maka $H(x)>M$. Berlaku pada kedua sisi, sehingga limit diperluas $x\to2$ adalah +∞. Ini bukan limit bernilai real hingga.

## 7. Pembahasan Bagian D

**19.** Pilih a=0, L=0, ε=1, δ=1. Definisikan f(x)=0,75 untuk seluruh real. Galat 0,75<1 pada interval tertusuk, tetapi bahkan pada radius δ/2 galat masih 0,75>0,5. Mengurangi toleransi separuh tidak selalu berarti radius separuh cukup; relasi delta bergantung fungsi.

**20.** Ambil calon L real. Dua nilai 1 dan -1 terpisah jarak 2, sehingga setidaknya salah satu dari $|1-L|,|-1-L|$ tidak kurang dari 1. Untuk sembarang δ>0, kepadatan rasional dan irasional menjamin masukan sesuai dengan nilai tersebut dalam interval tertusuk (bukan a). Jadi untuk ε₀=1, tidak pernah ada radius yang memenuhi definisi. Tidak ada limit real.

**21.** Pada setiap x, |F(x)|=|x|. Pilih δ=ε untuk membuktikan limit 0 pada a=0.

Jika a≠0, pilih δ awal yang cukup kecil agar $|x-a|<|a|/4$ mengisyaratkan x dekat a. Pada masukan rasional nilai f=x dekat a; pada masukan irasional nilai f=-x dekat -a. Kedua calon pusat terpisah $2|a|$. Andaikan L adalah limit, pilih ε=$|a|/4$, lalu gunakan rasional dan irasional yang cukup dekat dengan a. Nilainya harus masing-masing berada kurang dari ε dari L, tetapi jarak keduanya melebihi $2|a|-2(|a|/4)=3|a|/2$, bertentangan dengan batas 2ε. Maka limit pada a≠0 tidak ada.

**22.** Untuk setiap ε>0, limit sisi kanan memberi δ>0 sehingga $0<x<\delta$ menjamin $|f(x)-L|<\varepsilon$. Ambil $0<|h|<\sqrt\delta$. Maka $0<h^2<\delta$, dan hasil berikut sah. Jadi f(h²)→L. Karena h² selalu positif, informasi tentang sisi kiri f hilang. Contoh f tanda pada x≠0: f(h²)=1 selalu, tetapi f(x) tidak memiliki limit dua sisi.

**23.** Andaikan fg→K. Karena f→L≠0, f taknol dalam lingkungan yang cukup dekat. Maka $g=(fg)/f$ di sana, sehingga hukum hasil bagi memberi $g\to K/L$. Jika L=0, pembagian limit tersebut tidak sah. Contoh f=x, g=1/x memberi produk 1 walaupun g gagal memiliki limit real hingga.

**24.** Limit g=x menuju 0 langsung dari definisi. Pada $x_n=1/(\pi/2+2n\pi)$, keluaran f=1; pada $y_n=1/(3\pi/2+2n\pi)$, keluaran f=-1. Kedua barisan menuju nol, sehingga f tidak memiliki limit. Tetapi $|fg|\le|x|$ karena |f|≤1. Ini membuktikan fg→0. Keterbatasan lokal f cukup untuk produk dengan faktor menuju nol, tanpa mengharuskan f sendiri konvergen.

## 8. Pembahasan tantangan

**T1.** Karena |f|→+∞, f taknol pada lingkungan yang cukup dekat dan $1/f\to0$. Andaikan fg memiliki limit K real hingga. Pada lingkungan itu $g=(fg)(1/f)$. Hukum produk memberi g→K·0=0, bertentangan dengan hipotesis. Maka fg tidak memiliki limit real hingga.

**T2.** Definisikan g=1/f pada lingkungan yang menjaga |f|>c; definisikan sembarang di luar jika perlu, karena limit bersifat lokal. Produk fg=1 pada lingkungan tertusuk. Andaikan g mempunyai limit hingga L. Jika L≠0, maka f=1/g→1/L, kontradiksi. Jika L=0, maka $|f|=1/|g|\to+\infty$, juga bertentangan dengan asumsi. Jadi g tidak memiliki limit hingga, tetapi produk memiliki limit 1.

**T3.** Definisikan g(x)=1 ketika x sama dengan salah satu x_n dan 0 pada masukan lain di lingkungan tertusuk. Karena setiap x_n berbeda, kita dapat memilih radius kecil yang mengecualikan semua x_1,…,x_{N-1}. Untuk x cukup dekat nol, jika g=1 maka x=x_n dengan n≥N dan $|fg|=|f(x_n)|<1/n\le1/N$; jika g=0, produk nol. Pilih N>1/ε, lalu radius minimum dari jarak titik awal. Ini memberi fg→0.

Pada setiap x_n, g=1. Untuk setiap radius $\delta>0$, pada subinterval $(\delta/4,\delta/2)$ hanya ada berhingga banyak $x_n$, karena $x_n\to0$. Pilih titik real lain di subinterval itu; di sana g=0. Jadi nilai 1 dan 0 muncul arbitrer dekat nol. Jadi g tidak memiliki limit real. Jika titik-titik tidak berbeda, argumen radius yang menyingkirkan bagian awal tidak terjamin. Mengisi seluruh lingkungan dengan g=1 akan memberi fg=f dan tidak memanfaatkan pola titik kecil yang ditemukan.

**T4.** Misalkan limit kiri L dan kanan M, dengan L<M. Pilih ε=(M−L)/3. Syarat limit kiri memberi radius δ₁ agar f(x)<L+ε bagi x di kiri cukup dekat. Limit kanan memberi δ₂ agar f(y)>M−ε bagi y di kanan cukup dekat. Pada δ=min(δ₁,δ₂), kita memperoleh

```math
f(x)<L+\varepsilon<M-\varepsilon<f(y).
```

Converse tidak benar jika kedua limit sisi sama. Ambil f(x)=x pada a=0: setiap x<0<y memenuhi f(x)<f(y), tetapi kedua limit sisi bernilai 0. Ketaksamaan ketat titik-titik yang mendekat belum tentu bertahan menjadi ketaksamaan ketat limit.

## 9. Gerbang penguasaan dan batas sumber

Ambang 77 dari 96 dan minimal 17 dari 24 pada setiap kelompok. Soal tantangan tidak dihitung dalam nilai utama. Jika pembuktian delta belum dikuasai, ulangi definisi dan estimasi di CI2.1 A. Jika domain atau pendekatan sisi keliru, ulangi CI2.1 B. Jika fungsi patologis dan negasi belum dikuasai, tulis kuantifier penyangkalan terlebih dahulu.

R4 Michael Spivak, *Calculus*, edisi keempat, Ch5 hlm.90–114 (PDF109–133), diperiksa penuh pada pemetaan CI2; keluarga masalah definisi, lemma dan hukum limit, transformasi, apit, trigonometri, patologis, karakterisasi jumlah/produk divergen, dan satu sisi/tak hingga dijadikan fondasi latihan baru. R7 Courant–Robbins, *What Is Mathematics?*, VI §3 hlm.303–310 (PDF328–335), diaudit OCR aktual sebagai sumber pendekatan kontinu, definisi, contoh dan kasus khusus.

Seluruh soal dan pembahasan di evaluasi ini disusun baru. Teorema global kontinuitas akan dibuktikan pada CI3; turunan formal akan dibangun pada CI4.

[Kembali ke peta Calculus I](README.md).
