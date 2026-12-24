# Bab CI 3.1 D — Evaluasi kontinuitas, kelengkapan dan teorema global

Dalam bab sebelumnya, kita membangun kontinuitas lokal, lalu membuktikan teorema nilai antara, keterbatasan dan pencapaian ekstrem pada interval tertutup. Kontinuitas seragam melengkapi gambaran ini: bagaimana satu delta dapat dipilih untuk semua pasangan titik pada domain.

Evaluasi berikut menguji bukan hanya penggunaan teorema tetapi juga hipotesis, urutan kuantifier, peran kelengkapan dan pembuktian penyangkal. Jangan menyimpulkan dari bentuk grafik saja.

## 1. Petunjuk dan penilaian

Ada 24 soal utama, masing-masing empat poin, total 96. Empat tantangan opsional menyusul. Beri alasan saat menggunakan teorema; khususnya, bedakan antara:

- kontinu pada satu titik dan pada seluruh interval;
- interval terbuka dan tertutup terbatas;
- batas atas dan maksimum yang dicapai;
- keberadaan solusi dan keunikannya;
- kontinuitas biasa dan kontinuitas seragam.

## 2. Soal utama (24 soal)

### Bagian A — kontinuitas lokal dan operasi

1. Buktikan $f(x)=4x^2-3x$ kontinu pada setiap real a dengan memilih delta eksplisit yang bergantung pada a dan epsilon.
2. Fungsi $g(x)=\sqrt{5-x}$ dengan domain $(-\infty,5]$. Buktikan kontinuitas relatif di x=5. Apakah dibutuhkan nilai fungsi di sisi kanan 5?
3. Definisikan $h(x)=1/(x-2)$ pada domain real tanpa 2, dan $f(x)=x^2$. Tentukan domain $h\circ f$ dan buktikan komposisi kontinu pada domain tersebut.
4. Jika fungsi kontinu f memenuhi f(a)&lt;0, buktikan ada lingkungan a yang nilai f-nya tetap negatif. Jelaskan mengapa syarat f(a)&lt;0 tidak bisa diganti f(a)≤0.
5. Definisikan

```math
p(x)=\begin{cases}
x^2-1,&x\le2,\\
ax+b,&x\gt 2.
\end{cases}
```

Cari semua pasangan (a,b) agar p kontinu pada seluruh real.
6. Berikan contoh fungsi diskontinu pada semua real tetapi nilai mutlaknya kontinu pada semua real. Buktikan kedua klaim.

### Bagian B — teorema global dan pembuktian

7. Buktikan teorema nilai antara untuk f kontinu pada [a,b] dan f(a)&lt;c&lt;f(b) dengan supremum sebuah himpunan. Jelaskan mengapa titik yang ditemukan berada di dalam interval.
8. Buktikan persamaan $x^3+x-5=0$ memiliki akar pada (1,2). Buktikan keunikannya tanpa turunan menggunakan faktorisasi selisih kubik.
9. Dengan teorema nilai antara, jelaskan keberadaan akar real untuk polinomial berderajat ganjil yang koefisien utama taknol. Apakah hasil itu menjamin semua akarnya real?
10. Fungsi f kontinu pada [a,b]. Buktikan keterbatasan dengan argumen supremum dari ujung interval yang telah diketahui terbatas. Jangan menggunakan teorema nilai ekstrem sebagai premis.
11. Setelah keterbatasan terbukti, gunakan argumen kontradiksi melalui fungsi kebalikan untuk membuktikan f mencapai maksimum. Jelaskan bagaimana memperoleh hasil minimum.
12. Beri tiga contoh: fungsi kontinu pada interval terbuka yang tak terbatas; fungsi kontinu pada interval terbuka yang terbatas tetapi tidak mencapai maksimum; fungsi tidak kontinu pada interval tertutup yang gagal mencapai supremum.

### Bagian C — aplikasi, kekompakan dan akar

13. Diberi f kontinu dari [0,1] ke [0,1]. Buktikan ada x dengan f(x)=x. Apakah selalu unik? Beri penyangkal.
14. Fungsi f dan g kontinu pada [1,4], f(1)&gt;g(1) dan f(4)&lt;g(4). Buktikan grafik berpotongan, lalu berikan contoh dengan lebih dari satu titik potong.
15. Buktikan setiap fungsi kontinu $f:[0,1]\to\mathbb Q$ konstan (menggunakan fakta di antara dua rasional berbeda terdapat bilangan irasional).
16. Dengan biseksi, mulailah mencari akar $x^2-3$ pada [1,2]. Tulis empat interval berturutan dengan perubahan tanda/akar tepat. Berapa lebar interval setelah n langkah dan berapa langkah cukup untuk menjamin lebar &lt;0,001?
17. Misalkan f kontinu dan $f(x)^2=x^2$ pada seluruh real. Tentukan semua fungsi f yang mungkin. Jelaskan peran tanda kontinu pada interval tanpa nol.
18. Diberikan f kontinu pada interval terbuka (0,1) dengan $f(x)\to+\infty$ saat x→0⁺ dan x→1⁻. Buktikan f mencapai minimum di (0,1).

### Bagian D — kontinuitas seragam dan peran kelengkapan

19. Buktikan $f(x)=2x+7$ kontinu seragam pada seluruh real dengan delta eksplisit. 
20. Tunjukkan $f(x)=x^2$ kontinu tetapi tidak kontinu seragam pada [0,∞) menggunakan penyangkal kuantifier.
21. Buktikan $f(x)=1/x$ kontinu seragam pada [2,∞). Apakah juga kontinu seragam pada (0,2]? Jelaskan.
22. Jika f dan g kontinu seragam serta terbatas pada himpunan A, buktikan fg kontinu seragam pada A. Berikan penyangkal ketika keterbatasan dihapus.
23. Buktikan teorema kontinuitas seragam untuk fungsi kontinu pada [a,b] menggunakan biseksi: andaikan tidak seragam dan tunjukkan adanya pasangan titik yang berjarak semakin kecil tetapi galat keluaran tetap besar pada interval bersarang.
24. Dalam medan rasional, fungsi $f(x)=x^2-2$ pada $[1,2]\cap\mathbb Q$ kontinu relatif dan memiliki nilai negatif di 1 serta positif di 2. Apakah ia mempunyai nol dalam domain? Jelaskan hubungan contoh ini dengan peran kelengkapan real dalam teorema nilai antara.

## 3. Tantangan opsional

**T1.** Jika f kontinu pada seluruh real dan memenuhi f(x+y)=f(x)+f(y), buktikan f(x)=cx untuk suatu c real. Jelaskan bagian bukti yang membutuhkan kontinuitas, setelah memperoleh kesamaan pada bilangan rasional.

**T2.** Jika f kontinu pada [0,1], dan setiap x di interval mempunyai f(x)&gt;0, buktikan ada c&gt;0 sehingga f(x)≥c untuk semua x. Berikan penyangkal pada (0,1).

**T3.** Buktikan bentuk Rising Sun Lemma berikut. Sebut x titik bayangan ketika ada y&gt;x dengan f(y)&gt;f(x). Misalkan f kontinu pada real, a&lt;b bukan titik bayangan, tetapi semua titik di (a,b) adalah titik bayangan. Buktikan f(a)=f(b). Gunakan IVT dan pencapaian maksimum/minimum pada interval untuk menemukan kontradiksi jika f(a)&gt;f(b).

**T4.** Misalkan f_n kontinu pada [a,b], dan terdapat f sehingga untuk setiap ε&gt;0 ada N dengan $|f_n(x)-f(x)|\lt \varepsilon$ bagi semua x di interval dan n≥N. Buktikan f kontinu pada [a,b] tanpa menukar limit secara langsung; pilih n tetap lalu gunakan ketaksamaan segitiga.

## 4. Pembahasan Bagian A

**1.** Galat terhadap nilai di a ialah

```math
|f(x)-f(a)|=|x-a||4(x+a)-3|.
```

Jika $|x-a|\lt 1$, maka $|x|\le|a|+1$ sehingga $|4(x+a)-3|\le8|a|+7$. Pilih

```math
\delta=\min\left(1,\frac{\varepsilon}{8|a|+7}\right).
```

Untuk semua x dengan jarak &lt;δ, galat &lt;ε. Karena a sembarang, f kontinu pada seluruh real.

**2.** Nilai g(5)=0. Untuk x≤5, $|g(x)-g(5)|=\sqrt{5-x}=\sqrt{|x-5|}$. Pilih δ=ε². Jika x berada dalam domain dan |x−5|&lt;δ, galat &lt;ε. Kontinuitas relatif tidak memerlukan nilai g di x&gt;5 karena titik-titik tersebut di luar domain.

**3.** Komposisi $(h\circ f)(x)=1/(x^2-2)$, domain $\mathbb R\setminus\{-\sqrt2,\sqrt2\}$. f polinomial kontinu pada seluruh real. Pada setiap titik domain komposisi, f(x)≠2, dan h kontinu tepat pada domain real tanpa 2. Maka hukum komposisi menjamin kontinuitas. Titik yang dilarang tidak menjadi kontinu hanya karena di luar domain.

**4.** Ambil ε=−f(a)/2&gt;0. Terdapat δ sehingga $|f(x)-f(a)|\lt \varepsilon$ pada x dekat a dalam domain. Maka $f(x)\lt f(a)+(-f(a)/2)=f(a)/2\lt 0$. Jika f(a)=0, tidak ada jarak positif dari nol yang dapat digunakan. Contoh f(x)=x, a=0, kontinu dengan f(0)=0 tetapi berubah tanda pada setiap lingkungan dua sisi.

**5.** Fungsi polinomial kontinu pada masing-masing bagian. Di x=2, nilai dan limit kiri $2^2-1=3$. Limit kanan 2a+b. Jadi syarat dan juga cukup adalah 2a+b=3, yaitu b=3−2a dengan a real sembarang.

**6.** Definisikan f(x)=1 untuk rasional dan -1 untuk irasional. Pada setiap a, setiap lingkungan memuat kedua jenis angka. Nilai fungsi mengambil dua nilai terpisah 2, sehingga fungsi gagal kontinu (bahkan gagal memiliki limit). Namun |f(x)|=1 untuk seluruh x, fungsi konstan kontinu.

## 5. Pembahasan Bagian B

**7.** Tetapkan $A=\{x\in[a,b]:f(x)\lt c\}$. Himpunan tidak kosong karena a∈A, dibatasi atas b. Oleh kelengkapan real, s=sup A ada. Dari kontinuitas di a dan b, tanda f(a)−c negatif bertahan sedikit ke kanan, dan tanda f(b)−c positif bertahan sedikit ke kiri, sehingga a&lt;s&lt;b.

Andaikan f(s)&lt;c. Kontinuitas memberi interval sedikit di kanan s dengan f&lt;c. Titik di kanan s itu termasuk A, bertentangan s batas atas.

Andaikan f(s)&gt;c. Kontinuitas memberi interval di sekitar s dengan f&gt;c, sehingga tidak ada anggota A yang cukup dekat s dari kiri. Tetapi definisi supremum menjamin ada anggota A dalam setiap interval $(s-\eta,s]$. Kontradiksi.

Jadi f(s)=c. Kita memakai kelengkapan untuk memperoleh s, dan kontinuitas untuk menolak kedua alternatif.

**8.** Polinomial p(x)=x³+x−5 kontinu. p(1)=−3 dan p(2)=5, sehingga IVT memberi akar di (1,2). Untuk u&lt;v,

```math
p(v)-p(u)=(v-u)(v^2+uv+u^2+1)\gt 0,
```

karena $v^2+uv+u^2=(u+v/2)^2+3v^2/4\ge0$. Maka p naik ketat dan tidak dapat mempunyai dua akar berbeda. Keunikan membutuhkan argumen tambahan ini.

**9.** Jika derajat n ganjil dan koefisien utama positif, polinomial P(x) positif untuk x positif cukup besar dan negatif untuk x negatif cukup besar; suku utama menguasai yang lain. Dengan koefisien utama negatif, arahnya bertukar. Pilih dua masukan berhingga dengan tanda berlawanan dan gunakan IVT karena polinomial kontinu. Ada setidaknya satu akar real, bukan jaminan seluruh akar real (contoh $x(x^2+1)$).

**10.** Definisikan

```math
B=\{t\in[a,b]:f\text{ terbatas pada }[a,t]\}.
```

Himpunan tidak kosong (a termasuk). B dibatasi atas b, sehingga s=sup B. Andaikan s&lt;b. Kontinuitas pada s memberi δ sehingga f terbatas pada sekitar s, misalnya $|f(x)-f(s)|\lt 1$ untuk x cukup dekat. Dari supremum, pilih t∈B dekat s dari kiri. Dengan menggabungkan [a,t] yang terbatas dan lingkungan s yang terbatas, kita mendapat interval [a,s+η] terbatas untuk η&gt;0 kecil dengan s+η≤b. Bertentangan dengan s supremum. Jadi s=b.

Masih perlu menunjukkan b∈B, bukan hanya s=b. Kontinuitas relatif di b memberi lingkungan kiri b tempat f terbatas. Pilih t∈B dekat b dan gabung dua interval; maka f terbatas di seluruh [a,b].

**11.** Karena f terbatas, himpunan nilai mempunyai supremum M. Andaikan tidak ada titik y dengan f(y)=M, sehingga M−f(x)&gt;0 untuk semua x. Fungsi

```math
g(x)=\frac1{M-f(x)}
```

kontinu pada [a,b]. Dari teorema keterbatasan, g dibatasi atas K&gt;0. Maka $M-f(x)\ge1/K$ untuk semua x, sehingga $M-1/K$ adalah batas atas nilai f yang lebih kecil dari M, kontradiksi. Jadi M tercapai. Untuk minimum, gunakan hasil maksimum pada fungsi kontinu -f.

**12.**
- $f(x)=1/x$ pada (0,1) kontinu dan tak terbatas.
- $g(x)=x$ pada (0,1) kontinu, supremum 1 tetapi tidak pernah mencapainya.
- $h(x)=x$ untuk 0≤x&lt;1 dan h(1)=0 pada [0,1]. Diskontinu di 1; supremum tetap 1 tetapi tidak tercapai.

Hipotesis interval tertutup terbatas dan kontinuitas seluruh interval masing-masing memiliki peran.

## 6. Pembahasan Bagian C

**13.** Definisikan g(x)=f(x)−x, kontinu pada [0,1]. Karena f(0)≥0, g(0)≥0; karena f(1)≤1, g(1)≤0. Jika salah satu nilai nol, titik tetap sudah ditemukan. Jika tanda ketat berlawanan, IVT memberi akar g, yaitu f(x)=x. Keunikan tidak dijamin: f(x)=x pada [0,1] membuat setiap titik tetap.

**14.** h=f−g kontinu, positif di 1 dan negatif di 4, maka IVT memberi x∈(1,4) dengan h(x)=0. Untuk contoh tiga titik potong, ambil g=0 dan $f(x)=-(x-3/2)(x-5/2)(x-7/2)$. Pada x=1, ketiga faktor negatif sehingga f positif; pada 4, ketiganya positif sehingga f negatif. Akar di 3/2,5/2,7/2, semuanya titik potong.

**15.** Andaikan f tidak konstan. Ada a,b di interval dengan nilai f(a)≠f(b). Di antara dua nilai rasional tersebut terdapat bilangan irasional c. Kontinuitas pada subinterval antara a,b dan IVT menuntut f mengambil nilai c, bertentangan dengan citra yang seluruhnya rasional. Jadi f konstan.

**16.** Interval awal [1,2], tanda (-,+). Titik tengah 3/2 memberi $9/4-3\lt 0$, interval [3/2,2]. Tengah 7/4=1,75 memberi $49/16-3=1/16\gt 0$, interval [3/2,7/4]. Tengah 13/8=1,625 memberi $169/64-3\lt 0$, interval [13/8,7/4]. Tengah 27/16=1,6875 memberi $729/256-3\lt 0$, interval [27/16,7/4]. Setelah n pemotongan, lebar awal 1 menjadi $2^{-n}$. Karena $2^{-10}=1/1024\lt 0.001$, sepuluh langkah cukup.

**17.** Pada x≠0, definisikan $g(x)=f(x)/x$, kontinu pada masing-masing interval (-∞,0) dan (0,∞), dan $g(x)^2=1$. Karena g hanya dapat bernilai ±1, g konstan pada setiap interval (jika berubah tanda, IVT memaksa nilai 0 yang mustahil). Dua pilihan tanda bebas, menghasilkan f=x, f=-x, f=|x|, f=-|x|. Di x=0, f(0)²=0 sehingga f(0)=0; semuanya kontinu.

**18.** Pilih t₀=1/2 dan M=f(t₀). Karena f→+∞ pada kedua ujung, ada δ∈(0,1/2) sehingga f(x)&gt;M di luar [δ,1−δ] dalam domain. Pada interval tertutup [δ,1−δ], f mencapai minimum di y menurut EVT. Nilainya ≤M karena t₀ termasuk interval. Semua titik di luar interval memiliki nilai &gt;M≥f(y). Maka y merupakan minimum global di (0,1).

## 7. Pembahasan Bagian D

**19.** $|f(x)-f(y)|=2|x-y|$. Untuk setiap ε&gt;0, pilih δ=ε/2, yang tidak bergantung pada x atau y. Maka semua pasangan x,y real dengan |x-y|&lt;δ memiliki galat &lt;ε. Jadi kontinu seragam.

**20.** Kontinuitas biasa mengikuti status polinomial. Untuk ε=1, ambil sembarang δ&gt;0. Pilih x&gt;1/δ dan y=x+δ/2. Jarak input δ/2&lt;δ. Galat

```math
y^2-x^2=x\delta+\frac{\delta^2}{4}\gt 1.
```

Karena setiap δ gagal untuk ε tetap ini, kontinuitas seragam tidak berlaku.

**21.** Pada x,y≥2, $|1/x-1/y|=|x-y|/(xy)\le|x-y|/4$. Pilih δ=4ε, seragam.

Pada (0,2], untuk ε=1, pilih n besar dengan $1/n\lt 2,\ 1/(n+1)\lt 2$ serta jarak $1/n-1/(n+1)\lt \delta$. Nilai fungsi berbeda tepat 1, sehingga radius δ tidak memenuhi ketaksamaan ketat &lt;1. Maka tidak kontinu seragam.

**22.** Ada batas M≥1 dengan |f|,|g|≤M pada A. Untuk setiap ε, kontinuitas seragam memberi δ_f,δ_g agar $|f(x)-f(y)|,|g(x)-g(y)|\lt \varepsilon/(2M)$ jika input berjarak kurang dari radius masing-masing. Pilih δ minimum, lalu

```math
|f(x)g(x)-f(y)g(y)|
\le |f(x)||g(x)-g(y)|+|g(y)||f(x)-f(y)|
\lt \varepsilon.
```

Tanpa keterbatasan, ambil f(x)=x dan g(x)=x pada seluruh real; keduanya kontinu seragam tetapi produk x² tidak demikian, seperti dibuktikan pada soal 20.

**23.** Andaikan tidak seragam: ada ε₀&gt;0 sehingga untuk sembarang δ terdapat pasangan titik dengan jarak &lt;δ namun galat keluaran ≥ε₀. Untuk menghindari persoalan pasangan yang menyeberangi titik tengah, kita akan memilih subsekuens salah satu titik dan mempertahankan pasangannya.

Pilih untuk tiap n pasangan x_n,y_n dalam [a,b] dengan $|x_n-y_n|\lt 1/n$ tetapi $|f(x_n)-f(y_n)|\ge\varepsilon_0$. Susun interval bersarang dengan membelah [a,b] dan memilih separuh yang berisi takhingga banyak anggota (dengan indeks) barisan x_n. Setiap langkah mungkin karena gabungan dua separuh mencakup interval sebelumnya. Lebar menuju nol; kelengkapan memberi titik s yang unik di semua interval.

Dari tiap interval ke-k, pilih indeks n_k lebih besar dari indeks sebelumnya dan x_{n_k} di interval itu. Maka $x_{n_k}\to s$. Karena $|y_{n_k}-x_{n_k}|\lt 1/n_k$, juga $y_{n_k}\to s$. Kontinuitas relatif di s memberi $f(x_{n_k})\to f(s)$ dan $f(y_{n_k})\to f(s)$, sehingga selisih menuju nol. Ini bertentangan dengan batas bawah ε₀. Maka f harus kontinu seragam.

**24.** Tidak ada rasional x dengan x²=2, karena √2 irasional (bukti Basic Math/PC11). Rumus f polinomial kontinu relatif pada domain rasional, dengan f(1)=-1 dan f(2)=2. Kegagalan memperoleh nol menunjukkan bahwa kontinu relatif pada domain Q bukan hipotesis yang sama dengan kontinu pada interval real lengkap. Bukti IVT menggunakan supremum real yang tidak selalu ada dalam Q; di sinilah kelengkapan diperlukan.

## 8. Pembahasan tantangan

**T1.** Dari aditivitas, f(0)=0 dan f(-x)=-f(x). Ambil c=f(1). Induksi menunjukkan f(n)=nc untuk setiap bulat n. Untuk rasional m/n dengan n&gt;0, aditivitas memberi $nf(m/n)=f(m)=mc$, sehingga f(m/n)=c(m/n).

Untuk x real sembarang, pilih barisan rasional r_n→x (kerapatan). Kontinuitas di x memberi f(r_n)→f(x), sedangkan c r_n→cx. Dengan ketunggalan limit, f(x)=cx. Langkah terakhir memakai kontinuitas; nilai pada rasional saja tidak menentukan seluruh fungsi tanpa kondisi tambahan.

**T2.** Teorema nilai ekstrem memberi y di [0,1] dengan nilai minimum f(y). Karena setiap nilai f positif, c=f(y)&gt;0. Maka f(x)≥c. Penyangkal pada interval terbuka: f(x)=x pada (0,1), positif untuk setiap x tetapi tidak mempunyai batas bawah positif.

**T3.** Karena a bukan titik bayangan, semua y&gt;a memenuhi f(y)≤f(a), sehingga f(b)≤f(a). Andaikan ketaksamaan ketat. Pilih nilai c di antara f(b) dan f(a). IVT memberi setidaknya satu x∈(a,b) dengan f(x)=c.

Himpunan level c pada [a,b] tertutup dan terbatas, tidak kosong; supremumnya s merupakan anggota, karena ada titik-titik level yang mendekati s dan f kontinu. Karena f(a) dan f(b) bukan c, s∈(a,b). Untuk y∈(s,b], f(y) tidak dapat melebihi c: jika ada f(y)&gt;c dan f(b)&lt;c, IVT akan memberi titik level c di kanan s, kontradiksi pemilihan s. Untuk y&gt;b, karena b bukan titik bayangan, f(y)≤f(b)&lt;c. Maka tidak ada y&gt;s dengan f(y)&gt;f(s)=c. Artinya s bukan titik bayangan, bertentangan dengan semua titik di (a,b) adalah titik bayangan. Jadi f(a)=f(b).

**T4.** Ambil titik a₀ dalam interval dan ε&gt;0. Dari hipotesis konvergensi seragam, pilih satu n tetap sehingga $|f_n(x)-f(x)|\lt \varepsilon/3$ untuk semua x. Karena f_n kontinu di a₀, ada δ&gt;0 sehingga pada domain dengan $|x-a_0|\lt \delta$ berlaku $|f_n(x)-f_n(a_0)|\lt \varepsilon/3$. Gunakan ketaksamaan segitiga:

```math
|f(x)-f(a_0)|
\le|f(x)-f_n(x)|+
|f_n(x)-f_n(a_0)|+
|f_n(a_0)-f(a_0)|
\lt \varepsilon.
```

Ini membuktikan kontinuitas di a₀. Karena a₀ sembarang, f kontinu pada [a,b]. Peran penting seragam ialah satu n bekerja untuk seluruh x, bukan n berbeda sesuai x.

## 9. Gerbang penguasaan dan sumber

Ambang 77 dari 96, plus sekurang-kurangnya 17 dari 24 pada masing-masing kelompok. Tantangan opsional tidak masuk nilai utama. Bila belum menguasai definisi dan operasi, ulangi CI3.1 A; bila teorema keberadaan atau ketercapaian belum dikuasai, ulangi CI3.1 B; bila kuantifier gagal akibat pergantian titik pusat, ulangi CI3.1 C.

R4 Michael Spivak, *Calculus*, edisi keempat, Ch6–8 hlm.115–146 (PDF134–165), dibaca aktual dan mencakup kontinuitas lokal dan aljabar, tiga teorema penting serta aplikasi, supremum dan inti pembuktian, Rising Sun Lemma (Ch8 problem 20 hlm.143) dan Appendix uniform continuity hlm.144–146. R7 Courant–Robbins, *What Is Mathematics?*, VI §§4–6 hlm.310–321 (PDF335–346) dan Supplement VI hlm.322–328, telah diaudit OCR aktual. Seluruh soal dan penjelasan dibuat baru.

Gerbang berikutnya adalah turunan. Di sana kontinuitas akan dipakai sebagai konsekuensi diferensiabilitas dan hipotesis teorema tertentu; jangan menganggap setiap fungsi kontinu memiliki turunan.

[Kembali ke peta Calculus I](README.md).
