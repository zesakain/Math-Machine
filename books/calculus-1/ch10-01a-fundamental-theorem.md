# Bab 10.1 A — Akumulasi dan dua teorema fundamental kalkulus

## 10.1 A.1 Integral yang sudah didefinisikan dan pertanyaan baru

Di CI09 kita mendefinisikan integral Riemann melalui jumlah bawah dan atas Darboux. Untuk fungsi terbatas f pada interval tertutup [a,b], partisi

```math
P=\{a=t_0\lt t_1\lt \cdots\lt t_n=b\}
```

memiliki selang-selang dengan panjang $\Delta t_i=t_i-t_{i-1}$. Misal $m_i$ infimum dan $M_i$ supremum nilai f pada selang ke-i. Jumlah bawah dan atas adalah

```math
L(f,P)=\sum_i m_i\Delta t_i,\qquad
U(f,P)=\sum_i M_i\Delta t_i.
```

Integral ada ketika supremum seluruh jumlah bawah sama dengan infimum seluruh jumlah atas. Nilai bersama itu disebut integral tentu. Kata *integral* berakar pada Latin *integer* (utuh). Dalam matematika modern istilah tersebut mempunyai definisi tepat yang sudah dibangun.

Sekarang ada dua arah pertanyaan:

- Jika kita membentuk fungsi baru dari integral dengan batas atas bergerak, dapatkah kita menghitung turunannya?
- Jika kita sudah mengetahui fungsi yang turunannya sama dengan integran, dapatkah kita menghitung integral tanpa mengulang partisi?

Kedua jawabannya adalah inti teorema fundamental kalkulus, sering disebut FTC (*Fundamental Theorem of Calculus*). Mereka tidak merupakan definisi integral. Mereka membuktikan hubungan integral yang sudah didefinisikan dengan turunan.

## 10.1 A.2 Fungsi akumulasi dan batas Lipschitz

Misalkan f terintegralkan Riemann pada [a,b]. Karena fungsi Riemann terintegralkan juga terintegralkan pada setiap subinterval tertutupnya, kita dapat mendefinisikan fungsi akumulasi

```math
F(x)=\int_a^x f(t)\,dt,\qquad a\le x\le b.
```

Huruf t adalah variabel integrasi (variabel dummy). Ia tidak muncul sebagai argumen F. Huruf x merupakan batas atas dan argumen F. Kita dapat mengganti t dengan u tanpa mengubah nilai integral, selama setiap kemunculannya dalam integran juga diganti.

Istilah *akumulasi* berasal dari Latin *accumulare*, menumpuk bersama. Ia menyatakan jumlah bertanda dari kontribusi f. Jika f negatif pada sebagian selang, akumulasi dapat berkurang. Tidak selalu sama dengan luas geometris tak bertanda.

Sifat aditivitas dan orientasi integral memberi, untuk semua x,y di [a,b],

```math
F(y)-F(x)=\int_x^y f(t)\,dt.
```

Jika $|f(t)|\le M$ di seluruh interval, dengan M≥0 konstan, ketaksamaan integral yang telah dibuktikan memberikan

```math
|F(y)-F(x)|
\le M|y-x|.
```

Untuk $x\le y$, ini langsung dari $-M\le f\le M$ dan perbandingan integral. Jika $y\lt x$, tukar ujung lalu ambil nilai mutlak, sehingga ketaksamaan tetap sama.

Ini adalah ketaksamaan Lipschitz (dinamai Rudolf Lipschitz). Artinya perubahan keluaran dibatasi oleh konstanta dikalikan perubahan masukan. Akibatnya F kontinu, bahkan kontinu seragam: jika M&gt;0, pilih radius $\delta=\varepsilon/(M+1)$, lalu $M|y-x|\lt \varepsilon$ bila $|y-x|\lt \delta$; kasus M=0 langsung.

Perhatikan pentingnya hasil ini: f sendiri tidak harus kontinu. Integral menghaluskan sebagian perilaku lokal, tetapi tidak menjamin F memiliki turunan di semua titik.

Contoh: $f(t)=2$ jika $t\lt 1$, dan $f(t)=-1$ jika $t\ge1$, pada [0,3]. Fungsi f terintegralkan (hanya satu diskontinuitas). Menggunakan integral konstan pada tiap ruas,

```math
F(x)=
\begin{cases}
2x,&0\le x\le1,\\
3-x,&1\le x\le3.
\end{cases}
```

Walaupun f melompat di 1, F tetap kontinu di sana; nilai kedua ruas sama dengan 2. Tetapi gradien F dari kiri adalah 2 dan kanan −1. Jadi pernyataan “F selalu dapat diturunkan” salah.

### Mengganti titik awal dan orientasi

Jika c berada pada suatu interval tempat f terintegralkan pada setiap subinterval tertutup, definisikan $F_c(x)=\int_c^x f$. Untuk $x\lt c$, konvensinya $-\int_x^c f$. Dari aditivitas berorientasi,

```math
F_c(x)=F_a(x)-F_a(c).
```

Mengubah titik awal hanya menambah konstanta pada fungsi akumulasi. Misalnya jika f=3, $F_c(x)=3(x-c)$, termasuk bila $x\lt c$. Mengganti batas atas lebih kecil dari batas bawah bukan alasan membuang tanda negatif.

## 10.1 A.3 FTC I: turunan fungsi akumulasi pada titik kontinuitas

**Teorema fundamental kalkulus pertama.** Andaikan f terintegralkan Riemann pada [a,b]. Definisikan $F(x)=\int_a^x f(t)\,dt$. Jika f kontinu di titik c dalam interval, maka turunan F di c ada (dua sisi bila c interior; sisi yang tersedia pada endpoint), dan

```math
F'(c)=f(c).
```

Hanya kontinuitas integran di titik c yang diperlukan untuk hasil lokal, tetapi integrabilitas pada interval tempat F didefinisikan tetap diperlukan.

### Bukti dengan apit, kedua arah

Untuk h≠0 dengan c+h masih dalam [a,b], kuosien perubahan F adalah

```math
\frac{F(c+h)-F(c)}h=\frac1h\int_c^{c+h} f(t)\,dt.
```

Ketika h&gt;0, misalkan $m_h,M_h$ infimum dan supremum f pada [c,c+h]. Maka integrasi perbandingan memberi $m_hh\le\int_c^{c+h}f\le M_hh$. Bagi dengan h positif:

```math
m_h\le\frac{F(c+h)-F(c)}h\le M_h.
```

Ketika $h\lt 0$, ambil infimum dan supremum pada [c+h,c] yang panjangnya −h&gt;0. Kita punya

```math
m_h(-h)\le\int_{c+h}^c f(t)\,dt\le M_h(-h).
```

Karena $\int_c^{c+h}f=-\int_{c+h}^c f$, kuosien dengan penyebut h sama dengan integral di atas dibagi −h positif. Akibatnya ketaksamaan apit yang sama berlaku, tanpa keliru membalik tanda.

Kini gunakan kontinuitas f di c. Untuk setiap $\varepsilon\gt 0$, terdapat $\delta\gt 0$ sehingga $|t-c|\lt \delta$ pada domain mengakibatkan $|f(t)-f(c)|\lt \varepsilon/2$. Jika $|h|\lt \delta$, semua t antara c dan c+h memenuhi syarat. Infimum serta supremum nilainya berada di antara $f(c)-\varepsilon/2$ dan $f(c)+\varepsilon/2$ (ketaksamaan lemah cukup karena infimum/supremum mungkin tidak tercapai). Jadi

```math
\left|\frac{F(c+h)-F(c)}h-f(c)\right|\le\frac{\varepsilon}{2}\lt \varepsilon.
```

Ini tepat definisi turunan F di c. Pada endpoint c=a gunakan hanya h&gt;0, dan $c=b$ hanya $h\lt 0$; bukti yang sama memberi turunan satu sisi dengan asumsi kontinuitas relatif domain.

Interpretasi: kuosien perubahan akumulasi adalah rata-rata integran pada interval kecil yang memuat c sebagai salah satu ujung. Jika integran kontinu di c, rata-rata nilai pada interval yang mengecil harus mendekati nilai di c. Gagasan geometris ini bukan pengganti bukti; ketaksamaan apit menjadikannya sah.

### Batas bawah yang bergerak

Untuk $G(x)=\int_x^b f(t)\,dt$, tulis

```math
G(x)=\int_a^b f-\int_a^x f.
```

Jika f kontinu di c, turunan $G'(c)=-f(c)$. Tanda minus berasal dari berkurangnya interval integrasi ketika batas bawah meningkat, bukan dari rumus yang berbeda untuk f.

Contoh: $G(x)=\int_x^5(3+t^2)\,dt$ pada [0,5]. Karena integran kontinu, $G'(x)=-(3+x^2)$ pada interior, dan turunan endpoint yang sesuai.

## 10.1 A.4 Kontinuitas cukup, tetapi tidak perlu

FTC I adalah implikasi satu arah. Jika f kontinu di c maka $F'(c)=f(c)$; kebalikannya tidak dapat disimpulkan.

**Lonjakan tangga:** contoh pada A.2 menunjukkan F tidak terdiferensialkan di titik loncatan, apa pun nilai f tepat di loncatan. Untuk f yang memiliki limit kiri $L_-$ dan limit kanan $L_+$, masing-masing turunan satu sisi F di c adalah nilai limit tersebut. Untuk membuktikannya, gunakan fakta bahwa mengubah nilai integran pada satu titik tidak mengubah integral, kemudian apit nilai pada ruas berlubang. Bila $L_-\ne L_+$, turunan dua sisi gagal.

**Perubahan satu titik:** misalnya $f(t)=0$ kecuali $f(2)=6$ pada [0,4]. Integral setiap subinterval nol, karena partisi dapat membatasi panjang ruas yang memuat titik tunggal sesuka hati. Maka F identik nol, $F'(2)=0$ walaupun f(2)=6. Ini memperlihatkan integral tidak selalu menyimpan nilai integran pada titik tunggal.

**Fungsi Thomae:** $T(t)=1/q$ ketika t=p/q dalam bentuk sederhana, dan nol pada irasional. Pada setiap interval tertutup terbatas ia Riemann terintegralkan dengan integral nol: untuk toleransi tertentu, hanya berhingga rasional penyebut rendah yang harus ditempatkan dalam total panjang ruas kecil; seluruh nilai lain berada di bawah toleransi, dan irasional menjamin jumlah bawah nol. Jadi fungsi akumulasi konstan nol. Turunannya sama dengan T di semua irasional tetapi berbeda pada rasional.

**Diskontinu tetapi FTC tetap cocok:** pada interval [-1,1], definisikan $f(t)=1$ jika $t=1/n$ untuk n≥1, dan nol di tempat lain. Fungsi f terintegralkan dengan integral nol: titik-titik dengan indeks besar berada dalam interval kecil di sekitar 0; titik sisanya berhingga dan dapat ditutup oleh ruas-ruas pendek. Jadi $F(x)=\int_0^x f=0$ pada semua x, dan $F'(0)=0=f(0)$ meskipun f diskontinu di 0 (sepanjang 1/n nilainya 1). Di tiap titik 1/n, $F'=0\ne f$.

**Osilasi dekat nol:** definisikan $g(t)=\cos(1/t)$ untuk t≠0 dan $g(0)=0$. Karena terbatas dan kontinu di luar 0, g Riemann terintegralkan pada interval tertutup yang memuat 0. Kita nanti mendapatkan contoh akumulasi yang terdiferensialkan di 0 walaupun g tidak memiliki limit di 0. Bukti akan menggunakan FTC II yang segera dibangun.

### Hati-hati dengan derajat regularitas

Jika f terdiferensialkan di c, ia kontinu di c, maka FTC I memberi $F'(c)=f(c)$. Tidak berarti F' otomatis merupakan fungsi terdefinisi pada lingkungan penuh di sekitar c. Misal $f(t)=t^2 s(t)$ dengan s(t) fungsi tangga bernilai 0 atau 1 secara berselang-seling pada interval $(1/(n+1),1/n)$, dan f(t)=0 untuk t≤0. Tetapkan nilai pada titik loncatan dengan salah satu sisi. Fungsi ini terintegralkan pada [-1,1] (kontinu kecuali loncatan yang dapat mengakumulasi nol; pecah ekor kecil dan bagian dengan berhingga loncatan). Di 0, $|f(t)/t|\le |t|$, sehingga f'(0)=0. Namun di setiap loncatan 1/n, n≥2, limit kiri dan kanan f berbeda; akumulasinya tidak terdiferensialkan di sana. Tidak boleh menebak F' terdefinisi di semua titik dekat 0.

Jika F' memang ada di seluruh sekitar c, dan f kontinu di c, maka F' kontinu di c. Buktinya: pilih toleransi, ambil lingkungan tempat semua nilai f dekat f(c). Untuk setiap titik y pada lingkungan lebih kecil dengan F'(y) ada, kuosien akumulasi lokal di y diapit oleh nilai f dalam lingkungan besar itu. Limit F'(y) juga terapit dalam toleransi, sehingga F'(y)→f(c)=F'(c). Jika f kontinu pada seluruh interval, tentu $F'=f$ sekaligus F' kontinu.

## 10.1 A.5 Pembuktian alternatif integrabilitas fungsi kontinu

Kita sudah membuktikan dari kontinuitas seragam bahwa fungsi kontinu pada interval kompak terintegralkan Riemann. Spivak menampilkan pembuktian alternatif yang mengungkap hubungan mendalam FTC dengan jumlah atas/bawah, tanpa mengasumsikan hasil integrabilitas kontinu pada awalnya.

Ambil sembarang fungsi terbatas f pada [a,b]. Definisikan untuk subinterval [u,v] dengan u≤v:

```math
\underline I_u^v=\sup_P L(f,P),\qquad
\overline I_u^v=\inf_P U(f,P).
```

Karena f terbatas, jumlah bawah dan atas terbatas, himpunan partisi tidak kosong, dan semua jumlah bawah ≤ semua jumlah atas (gunakan refinement bersama), sehingga dua bilangan ini ada dan $\underline I\le\overline I$. Kita belum menamainya satu integral tentu. Integrabilitas setara dengan kesamaan keduanya.

**Aditivitas satu per satu.** Jika $u\lt w\lt v$, setiap partisi dapat diperhalus dengan memasukkan w tanpa menurunkan jumlah bawah dan tanpa menaikkan jumlah atas. Maka supremum jumlah bawah sama dengan supremum pada partisi yang memuat w, yang dapat dipecah menjadi dua partisi bebas. Supremum jumlah dari dua himpunan terbatas real ialah jumlah kedua supremumnya: pilih pendekatan terhadap masing-masing supremum hingga setengah toleransi. Jadi $\underline I_u^v=\underline I_u^w+\underline I_w^v$. Dengan infimum dan pembuktian serupa, berlaku untuk $\overline I$.

Jika m≤f(t)≤M pada [u,v], dari setiap jumlah partisi kita memperoleh

```math
m(v-u)\le\underline I_u^v\le\overline I_u^v\le M(v-u).
```

Definisikan $L(x)=\underline I_a^x$ dan $U(x)=\overline I_a^x$ pada [a,b]. Aditivitas dan batas magnitudo f membuktikan kedua fungsi Lipschitz dengan konstanta M bila $|f|\le M$. Jadi keduanya kontinu pada [a,b], tanpa mengasumsikan integrabilitas.

Jika f kontinu di x interior, pakai bukti apit seperti FTC I secara terpisah bagi masing-masing L dan U. Untuk h&gt;0, kuosien $[L(x+h)-L(x)]/h=\underline I_x^{x+h}/h$, yang diapit $m_h,M_h$. U sama. Untuk $h\lt 0$, aditivitas memberi selisih negatif dari integral bawah/atas pada ruas yang dibalik; membagi dengan h mengembalikan kuosien atas panjang positif. Apit tetap berlaku. Maka

```math
L'(x)=f(x)=U'(x).
```

Sekarang jika f kontinu **pada seluruh [a,b]**, teorema turunan nol memberi $U-L$ konstan di interior. Kontinuitas kedua fungsi di endpoint memperluas konstanta itu ke seluruh interval. Karena $U(a)=L(a)=0$, konstanta nol. Maka $U(b)=L(b)$ dan f memang terintegralkan Riemann. Lebih jauh, kesamaan berlaku pada semua x.

Yang menarik: bukti ini meniru mekanisme FTC pada integral bawah/atas sebelum menyamakannya. Tidak ada penalaran melingkar, karena aditivitas masing-masing dibuktikan dari partisi, bukan dari integrabilitas yang akan dibuktikan.

## 10.1 A.6 FTC II: evaluasi integral dengan antiturunan

**Antiturunan** (*antiderivative*, juga *primitive*) suatu fungsi f pada suatu interval adalah fungsi G yang terdiferensialkan di interior dengan $G'=f$ di sana. Istilah *anti-* berarti berlawanan atau pembalik, dan *primitive* berakar pada Latin *primus*, pertama. Ini adalah pembalikan diferensiasi dalam arti mencari fungsi yang menghasilkan turunan tertentu, bukan fungsi invers terhadap nilai. Kondisi endpoint akan dinyatakan ketika diperlukan.

Jika f kontinu pada [a,b], FTC I memberikan antiturunan $F(x)=\int_a^x f$. Misalkan G antiturunan lain yang kontinu pada [a,b]. Maka $(G-F)'=f-f=0$ pada (a,b). Teorema turunan nol memberi $G-F$ konstan; kontinuitas memungkinkan evaluasi pada a. Karena F(a)=0, $F(x)=G(x)-G(a)$. Ambil x=b:

```math
\int_a^b f(t)\,dt=G(b)-G(a).
```

Bukti ini berguna, tetapi Spivak menamai FTC II untuk hasil yang lebih kuat: f tidak harus kontinu, selama ia terintegralkan Riemann dan memang merupakan turunan G pada interior.

### Teorema kuat dan pembuktian melalui MVT

**FTC II.** Misalkan f Riemann terintegralkan pada [a,b], G kontinu pada [a,b], terdiferensialkan pada (a,b), dan $G'(x)=f(x)$ untuk setiap x interior. Maka

```math
\boxed{\int_a^b f(t)\,dt=G(b)-G(a).}
```

Nilai f pada endpoint boleh arbitrer asalkan fungsi tetap Riemann terintegralkan; teorema tidak membutuhkan G' dua sisi di sana.

Bukti: pilih partisi sembarang P={t_0,…,t_n} seperti A.1. Pada tiap subinterval, hipotesis teorema nilai rata-rata terpenuhi untuk G. Maka ada $\xi_i\in(t_{i-1},t_i)$ sehingga

```math
G(t_i)-G(t_{i-1})=G'(\xi_i)(t_i-t_{i-1})
=f(\xi_i)\Delta t_i.
```

Karena $m_i\le f(\xi_i)\le M_i$ dan $\Delta t_i\gt 0$,

```math
m_i\Delta t_i\le G(t_i)-G(t_{i-1})\le M_i\Delta t_i.
```

Jumlahkan. Di ruas tengah, nilai di semua titik interior partisi saling hapus; ini penjumlahan *telescoping* (teleskopis).

```math
L(f,P)\le G(b)-G(a)\le U(f,P).
```

Karena berlaku pada **setiap** partisi, ambil supremum ruas bawah dan infimum ruas atas. Integrabilitas f membuat keduanya sama. Maka nilai di tengah tepat integral f.

Bukti ini tidak memperlakukan diskontinuitas seperti kontinuitas; MVT diterapkan pada G, yang terdiferensialkan, bukan pada f. Hipotesis f Riemann terintegralkan tetap penting. Fungsi turunan G bisa tidak terbatas sehingga tidak memiliki integral Riemann biasa pada interval kompak. Jangan menyimpulkan FTC II selalu dapat dipakai dari adanya sebuah antiturunan saja.

### Contoh turunan yang diskontinu tetapi terintegralkan

Definisikan $H(x)=x^2\sin(1/x)$ untuk x≠0 dan H(0)=0. Kita telah membuktikan $H'(0)=0$, sedangkan pada x≠0 aturan hasil kali/rantai memberi $H'(x)=2x\sin(1/x)-\cos(1/x)$. Turunannya diskontinu di 0 tetapi terbatas pada [-1,1] dan kontinu di luar 0, maka Riemann terintegralkan. FTC II sah:

```math
\int_0^x H'(t)\,dt=H(x)-H(0)=H(x).
```

Ini juga menyelesaikan pertanyaan osilasi pada A.4. Untuk g(t)=cos(1/t) pada t≠0 dan g(0)=0, kita punya $g=2t\sin(1/t)-H'$ (beri nilai nol pada suku pertama saat t=0). Integrasikan:

```math
\int_0^h g(t)\,dt
=\int_0^h 2t\sin(1/t)\,dt-h^2\sin(1/h).
```

Magnitudo integral pertama ≤$h^2$ (integrasi $2|t|$ pada selang antara 0 dan h dengan orientasi), dan suku kedua ≤$h^2$. Membagi dengan $|h|$ memperoleh batas $2|h|\to0$. Jadi fungsi akumulasi cos(1/t) mempunyai turunan nol di 0, yang sama dengan nilai g(0)=0 meskipun g diskontinu.

Jika g(0) kita ubah menjadi 1, akumulasi dan turunannya tidak berubah. Pada contoh yang diubah, turunan akumulasi masih ada tetapi tidak sama dengan integran pada titik itu.

## 10.1 A.7 Batas pemakaian kedua teorema

FTC I membuktikan bahwa setiap fungsi **kontinu** pada interval mempunyai antiturunan (fungsi akumulasi). Tetapi fungsi terintegralkan Riemann belum tentu mempunyai antiturunan yang memenuhi persamaan di setiap titik interior.

Contoh fungsi tangga 0 di $x\lt 0$ dan 1 di $x\ge0$ pada [-1,1] terintegralkan. Andaikan G' sama dengan fungsi itu di seluruh (-1,1). Teorema Darboux untuk turunan mengharuskan G' mengambil setiap nilai antara 0 dan 1 di antara titik-titik tersebut. Integran hanya mengambil 0 atau 1; kontradiksi. Demikian pula loncatan satu titik yang hanya bernilai 1 di satu titik dan 0 lainnya tidak dapat menjadi fungsi turunan di seluruh interval.

Lebih umum, jika G terdiferensialkan, G' boleh diskontinu tetapi tidak boleh memiliki loncatan yang melanggar sifat nilai antara Darboux. Fungsi akumulasi dari integran diskontinu dapat gagal terdiferensialkan, atau memiliki turunan yang berbeda dari integran di titik diskontinuitas.

**Jangan menyamakan integral dengan aturan substitusi simbolik ke antiturunan.** Integral Riemann didefinisikan melalui partisi, FTC II adalah teorema evaluasi ketika memenuhi hipotesis. Misalnya

```math
\int_{-1}^1 \frac1{x^2}\,dx
```

bukan integral Riemann biasa karena integran tak terbatas dekat 0; antiturunan $-1/x$ pada dua komponen domain tidak membenarkan hasil $-1-1=-2$. Bahkan integran positif, sehingga tanda negatif seharusnya menjadi alarm. Integral tak wajar pada singularitas atau interval tak terbatas menjadi domain pembahasan berikutnya; jangan mengklaim ada integral tentu biasa pada contoh ini.

### Konsekuensi untuk kontinuitas dan periodisitas

Jika f Riemann terintegralkan pada setiap interval kompak dan periodik dengan periode p&gt;0, maka integral satu periode tidak bergantung pada titik awal. Untuk $0\le s\lt p$,

```math
\int_s^{s+p}f
=\int_s^pf+\int_p^{s+p}f
=\int_s^pf+\int_0^sf
=\int_0^pf.
```

Kesamaan kedua mengikuti translasi partisi dengan p, yang mempertahankan panjang selang dan nilai supremum/infimum karena periodisitas. Titik awal real lain ditulis kp+s dengan k bulat dan kembali ditranslasi.

Jika F akumulasi f dari 0, maka $F(x+p)-F(x)=C=\int_0^p f$. Maka F periodik dengan periode p tepat ketika C=0. Jika C≠0, F(x+np)=F(x)+nC tidak terbatas sepanjang n, sehingga F tidak dapat periodik kontinu dengan periode lain pun (fungsi periodik kontinu terbatas pada satu periode kompak).

Contoh: f(t)=2+cos t memiliki periode $2\pi$. Antiturunan akumulasinya $F(x)=2x+\sin x$, yang tidak periodik karena ada drift linear; f=cos t memiliki integral satu periode nol dan akumulasinya sin x periodik.

Jika G terdiferensialkan dan G' periodik dengan periode p tanpa mengasumsikan G' terintegralkan, argumen turunan juga memberi $D(x)=G(x+p)-G(x)$ dengan $D'=0$, jadi D konstan. Bila G(p)=G(0), konstanta itu nol sehingga G sendiri periodik dengan periode p. Sebaliknya bila G periodik kontinu dengan periode lain, keterbatasan nilai memaksa konstanta drift nol dengan argumen n tadi.

## 10.1 A.8 Latihan bertingkat

Tentukan hipotesis sebelum menggunakan teorema. Pada soal yang meminta turunan F, tidak perlu menemukan antiturunan eksplisit bila FTC I berlaku.
1. Jika f(t)=4 pada [0,5], tentukan F(x)=∫₀ˣf(t)dt.
2. Jika F(x)=∫₀ˣf dan |f|≤7 pada [0,4], berikan batas |F(3)−F(1,5)|.
3. Dengan data sebelumnya, pilih δ yang menjamin $|F(y)-F(x)|\lt 0{,}1$.
4. Jika F(x)=∫₂ˣ3dt, cari F(0) dan F(3).
5. Misalkan $F(x)=\int_1^x f$ dan $G(x)=\int_4^x f$. Hubungan keduanya?
6. Jika f(t)=t²−4 kontinu, cari F'(2) bagi $F(x)=\int_0^x f$.
7. Cari turunan $G(x)=\int_x^3 (1+t^2)^{-1}dt$.
8. Jika $F(x)=\int_0^x\sqrt t\,dt$ pada [0,5], cari turunan kanan di 0.
9. Jika $F(x)=\int_0^x\cos t\,dt$ pada [0,π], cari turunan kiri di π.
10. Jelaskan mengapa $h\lt 0$ pada kuosien F tidak menghasilkan kebalikan dari f(c).
11. $f(t)=1$ untuk $t\lt 2$ dan 4 ketika $t\ge2$ pada [0,3]. Cari F(x)=∫₀ˣf, lalu F'(2).
12. f(t)=0 kecuali f(1)=9 di [0,3]. Cari F'(1) untuk akumulasi dari 0, dan bandingkan dengan f(1).
13. F akumulasi fungsi Thomae pada [0,1]. Di titik interior apa F'=T?
14. f(t)=1 saat t=1/(n+1), n≥1, dan nol selainnya pada [0,1]. Apakah f kontinu di 0? Apakah turunan kanan F(0) sama f(0)?
15. Buktikan setiap penetapan nilai baru f(a) pada satu titik tidak mengubah integral jika f Riemann terintegralkan.
16. Jelaskan mengapa $f=1$ untuk $x\ge0$ dan 0 jika $x\lt 0$ pada [-1,1] tidak memiliki antiturunan pada (−1,1).
17. Jika f terdiferensialkan di c, F=akumulasi f Riemann terintegralkan, apakah F'(c) ada?
18. Jika f kontinu di c, apakah harus F' terbentuk di seluruh interval sekitar c?
19. Jika f kontinu pada [a,b], apa hasil yang menghubungkan fungsi integral bawah L dan atas U?
20. Untuk f dibatasi 2≤f≤5 pada [1,4], beri batas integral bawah dan atas walaupun integrabilitas belum diketahui.
21. Evaluasi $\int_0^2 4x^3dx$.
22. Evaluasi $\int_{-1}^2 (3x^2+2)dx$.
23. Buktikan FTC II melalui satu partisi, lalu jelaskan mengapa perlu semua partisi.
24. Jika G kontinu pada [a,b], G'=f di interior, dan f Riemann terintegralkan tetapi tidak kontinu di c, apakah evaluasi FTC II sah?
25. Untuk $H(x)=x^2\sin(1/x)$ di x≠0, H(0)=0, hitung ∫₀¹H'(t)dt tanpa formula elementer tambahan.
26. Apakah $\int_{-2}^2 x^{-2}dx$ Riemann biasa?
27. Jika f periodik periode 3, dan ∫₀³ f=5, berapa ∫₄⁷ f?
28. Jika F adalah akumulasi f periodik dengan integral satu periode C=2, apakah F periodik?
29. Jika G' periodik p=2, G(0)=G(2)=7, buktikan G periodik.
30. Jika f=3 dan F(x)=∫ₐˣf, berapa kemiringan dan pengaruh perubahan a?
31. Jika f kontinu dan nonnegatif pada [0,2], apa yang dapat dikatakan tentang F(x)=∫₀ˣf?
32. Untuk g(t)=cos(1/t) di t≠0 dan g(0)=0, jelaskan mengapa akumulasi dari 0 memiliki turunan nol di 0.

## 10.1 A.9 Solusi latihan

1. F(x)=4x. Integral konstan adalah panjang selang dikali konstanta.
2. $7|3-1{,}5|=10{,}5$ dari ketaksamaan Lipschitz.
3. $\delta=0{,}1/8$ cukup karena $7\delta\lt 0{,}1$.
4. F(0)=−6, F(3)=3 melalui orientasi.
5. $G(x)=F(x)-F(4)$; beda konstanta.
6. f(2)=0, tanpa menghitung F eksplisit.
7. $-1/(1+x^2)$ pada domain interior.
8. 0, karena integran kontinu relatif domain dan bernilai 0 di 0.
9. cos π=−1.
10. Integral c ke c+h negatif orientasi dan h negatif; kuosien sama dengan integral c+h ke c dibagi panjang −h&gt;0. Apit yang sama berlaku.
11. F=x untuk x≤2, F=2+4(x−2)=4x−6 untuk x≥2. Turunan kiri 1 dan kanan 4; tidak ada di 2.
12. Integral tiap selang nol karena satu titik; F'=0 termasuk di 1, berbeda dari f(1)=9.
13. Hanya titik irasional, karena F identik nol dan hanya T pada irasional bernilai nol.
14. Tidak kontinu di 0; sepanjang titik daftar nilainya 1. Integral nol, F'=0 relatif kanan sama f(0)=0.
15. Selisih fungsi nol selain satu titik, terbatas, dan dapat ditempatkan pada interval dengan total panjang arbitrer kecil; integral selisih nol, linearitas memberi kesamaan.
16. Andaikan G'=f di interior, sifat Darboux turunan mewajibkan nilai 1/2 antara titik sisi kiri/kanan; f tidak pernah mengambil 1/2.
17. Ya: keterdiferensialan f menjamin kontinu di c, FTC I memberi F'(c)=f(c).
18. Tidak. Bisa ada loncatan f menumpuk di c walau f kontinu di c, misalnya fungsi t² kali tangga berganti 0/1.
19. Keduanya Lipschitz, di interior L'=U'=f melalui apit; U−L konstan, di a sama nol, maka U=L. Ini pembuktian alternatif integrabilitas.
20. $6\le\underline I_1^4\le\overline I_1^4\le15$.
21. Antiturunan x⁴; [x⁴]₀²=16.
22. G=x³+2x; G(2)−G(−1)=12−(−3)=15.
23. MVT memberi G(t_i)−G(t_{i−1})=f(ξ_i)Δt_i; diapit jumlah bawah/atas. Setelah teleskopik, L≤G(b)−G(a)≤U untuk tiap partisi; sup L=inf U mengunci nilai tepat.
24. Ya. MVT pada G, bukan kontinuitas f, menjadi dasar. Diskontinuitas f tidak menghalangi jika integrabilitas dan syarat G terpenuhi.
25. H' terbatas dan hanya diskontinu di 0, Riemann terintegralkan. FTC II memberi H(1)−H(0)=sin1.
26. Tidak karena tidak terbatas dekat 0. Antiturunan −1/x tidak membenarkan evaluasi lintas 0.
27. 5 (integral sepanjang periode sama oleh translasi dan pemisahan interval).
28. Tidak, F(x+np)=F(x)+2n tidak terbatas, sedangkan fungsi periodik kontinu terbatas.
29. D(x)=G(x+2)−G(x) terdiferensialkan dengan D'=0, konstan. D(0)=0, jadi G(x+2)=G(x).
30. F=3(x−a), kemiringan 3; perubahan a menambah konstanta, tidak mengubah turunan.
31. F tidak menurun dari perbandingan integral; turunan F'=f≥0. Bisa konstan pada selang f=0.
32. Ambil H=t²sin(1/t), H(0)=0. FTC II memberi ∫₀ʰg=∫₀ʰ2t sin(1/t)−H(h). Batas magnitudo ≤2h²; kuosien menuju nol.

## 10.1 A.10 Evaluasi penguasaan

1. Buktikan fungsi akumulasi f terbatas, Riemann terintegralkan, mempunyai sifat Lipschitz dan kontinu seragam.
2. Buktikan FTC I di titik interior dengan kedua tanda h.
3. Pada [0,4], $f(t)=-2$ bila $t\lt 1$, 3 bila $t\ge1$. Temukan akumulasi dan keterdiferensialannya di 1.
4. F(x)=∫₀ˣf(t)dt dengan f(1)=8 dan f(t)=0 selain t=1. Apakah F'(1)=f(1)?
5. Jelaskan mengapa fungsi kontinu pada kompak dapat dibuktikan terintegralkan lewat integral bawah dan atas tanpa circular reasoning.
6. Buktikan FTC II versi f Riemann terintegralkan, G'=f interior, G kontinu sampai endpoint.
7. Hitung $\int_{-2}^1 (2x+3)dx$.
8. Jika f integrabel periodik dengan periode p, C=∫₀ᵖf=0, buktikan akumulasinya periodik.

## 10.1 A.11 Kunci evaluasi

1. F(y)−F(x)=∫ₓʸf. Jika |f|≤M, perbandingan integral memberi magnitudo ≤M|y−x|, orientasi tidak mengubah magnitudo. Pilih δ=ε/(M+1) untuk semua x,y.
2. Utamakan ruas antara c dan c+h, panjang |h|. Kuosien akumulasi sama dengan integral berorientasi dibagi h, yakni rata-rata pada ruas. Infimum m_h dan supremum M_h mengapitnya. Kontinuitas di c memastikan keduanya dalam ε/2 dari f(c) bagi h kecil; hasil limit f(c).
3. F=−2x untuk x≤1; F=−2+3(x−1)=3x−5 untuk x≥1. Kontinu di 1 tetapi turunan kiri −2, kanan 3, gagal.
4. Tidak. F identik nol karena perubahan satu titik tidak mengubah integral. F'(1)=0, f(1)=8.
5. Aditivitas L/U berasal dari supremum/infimum dan refinement, tanpa asumsi integrabilitas. F bawah/atas Lipschitz; apit memberi keduanya berturunan f pada interior. Selisih konstan dan nol di a, kesamaan di b membuktikan integrabilitas.
6. MVT tiap subinterval partisi memberi selisih G=f(ξ_i)Δ_i, apit m_i,M_i. Jumlah teleskopik memberi L≤G(b)−G(a)≤U untuk semua partisi; sup bawah=inf atas, hasil integral.
7. G=x²+3x. G(1)=4, G(−2)=−2, integral 6.
8. Integrasi sepanjang periode bebas titik awal melalui translasi dan pemisahan selang; F(x+p)−F(x)=C=0.

Target pribadi minimal 7 dari 8, termasuk pembuktian teorema dan syarat domain. Evaluasi lintas CI10 disusun setelah semua unit ditutup.

## 10.1 A.12 Kredit dan batas sumber

- R4 Michael Spivak, *Calculus* edisi keempat (2008), Ch14 pp.285–302, dibaca langsung, khususnya pp.285–290 (FTC I, endpoint, FTC II kuat melalui MVT), pp.295–296 (bukti alternatif integrabilitas kontinu dari integral bawah/atas), pp.297–300 (contoh integran tak kontinu, Thomae, fungsi periodik, implikasi diferensialitas dan osilasi). Latihan integral tak wajar pp.301–302 dan aplikasi integral lain tidak diklaim selesai di sini.
- R3 Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Ch XVII–XIX pp.191–226, dibaca langsung; pemisahan akumulasi, antiturunan, dan evaluasi batas. Penjumlahan perubahan kecil ditafsirkan melalui partisi dan limit yang sah, bukan bilangan infinitesimal real.
- R7 Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?* edisi kedua (1996), VIII §5 pp.436–442, audit OCR halaman aktual oleh tim penulis: antiturunan dan FTC, pembatas persegi panjang di lingkungan lokal, integral tentu vs antiturunan. Narasi, bukti, contoh dan latihan disusun ulang secara orisinal.
