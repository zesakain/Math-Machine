# Bab 11.1 C — Audit validitas: kapan sebuah teorema boleh digunakan?

## 11.1 C.1 Cara belajar dari syarat, bukan menghafal rumus

Kita telah menempuh sebelas bab Calculus I, dari perubahan berhingga hingga akumulasi. Sebelum evaluasi akhir, mari kita melakukan audit terhadap gagasan yang sering tertukar.

Dalam matematika, teorema berbentuk “jika P, maka Q”. P adalah hipotesis, sedangkan Q adalah kesimpulan. Kata *hipotesis* berasal dari Yunani *hypothesis*, sesuatu yang ditempatkan sebagai dasar. Kata *contraexample* (contoh lawan) menggabungkan gagasan melawan suatu pernyataan dengan contoh konkret yang menolaknya.

Untuk membuktikan bahwa sebuah implikasi salah, pilih contoh yang memenuhi seluruh hipotesis tetapi melanggar kesimpulannya. Untuk membuktikan bahwa suatu hipotesis tidak boleh dibuang, pertahankan hipotesis-hipotesis lain dan bangun contoh yang gagal tepat ketika hipotesis itu hilang.

Ada tiga kesalahan yang akan terus kita bedakan:

- Menerapkan teorema di luar syaratnya. Misalnya memakai aturan hasil bagi pada penyebut nol.
- Membalik implikasi yang tidak dapat dibalik. Misalnya menyimpulkan suatu fungsi terdiferensialkan hanya karena kontinu.
- Mengubah kuantitas yang sedang dihitung. Misalnya menganggap perpindahan sama dengan jarak tempuh.

Bab ini bukan ujian akhir dan bukan klaim bahwa seluruh analisis real telah selesai. Ia adalah panduan perbaikan. Jika menemukan kesalahan, kembali ke bab yang dirujuk, tulis ulang hipotesis teoremanya, dan kerjakan contoh yang sesuai dengan definisi.

## 11.1 C.2 CI01 — Perubahan, satuan, dan parameter

**Prinsip yang sah:** laju rata-rata pada dua masukan berbeda a,b adalah $(f(b)-f(a))/(b-a)$. Satuannya satuan keluaran dibagi masukan. Untuk posisi terhadap waktu, perpindahan bertanda ialah selisih posisi, sedangkan jarak tempuh menghitung panjang lintasan.

**Batas penggunaan:** laju rata-rata bukan otomatis laju sesaat; dua pengukuran tidak menentukan seluruh gerak di antaranya. Satuan pada model harus cocok, tetapi kecocokan satuan tidak membuktikan model benar.

Misalkan posisi $s_1(t)=2t$ dan $s_2(t)=t^2$ pada [0,2], dalam satuan yang sesuai. Keduanya mempunyai posisi 0 dan 4 pada kedua ujung serta rata-rata 2. Akan tetapi kecepatan sesaat di $t=1/2$ masing-masing 2 dan 1. Data ujung tidak menentukan perilaku lokal.

Jika suatu persegi sisi a berubah sebesar h, perubahan luas tepat $2ah+h^2$. Bagian linear $2ah$ bukan selalu nilai perubahan sebenarnya. Pada a=0, h≠0, bagian linear nol dan seluruh perubahan berasal dari kuadrat; galat relatif terhadap perubahan tepat 100%, walaupun galat absolut $h^2$ kecil. Jadi “orde lebih tinggi” bukan izin menghapus suku berhingga tanpa kontrol galat.

**Perbaikan:** ulangi CI01 (perubahan, sekan, unit) dan CI04 (limit kuosien). Latihan: pisahkan perubahan tepat, pendekatan, dan sisa; kemudian identifikasi variabel bebas dan parameter tetap.

## 11.1 C.3 CI02 — Limit dan domain pendekatan

### Definisi dan kuantor

Untuk limit real $L$ dari f ketika x mendekati a, pada domain D tempat a adalah titik akumulasi, syaratnya: setiap $\varepsilon\gt 0$ memiliki $\delta\gt 0$ sehingga semua x∈D dengan $0\lt |x-a|\lt \delta$ memenuhi $|f(x)-L|\lt \varepsilon$.

Kata “semua” tidak dapat diganti “ada satu x yang dekat”. Pemilihan delta harus berlaku untuk seluruh masukan yang cukup dekat, bukan dipilih setelah melihat masing-masing x. Jika a bukan titik akumulasi, lingkungan berlubang bisa kosong; jangan menyatakan limit unik dari ketaksamaan yang benar secara kosong itu.

Nilai f(a) tidak masuk kuosien limit biasa; tetapi dibutuhkan untuk kontinuitas maupun turunan.

**Contoh lawan:** $f(x)=(x^2-9)/(x-3)$ pada x≠3. Limit di 3 adalah 6 karena sama dengan x+3 pada lingkungan berlubang, tetapi f(3) tidak terdefinisi. Tidak ada kontinuitas atau turunan di titik itu sampai fungsi diperluas.

### Aturan limit dan pembagian

Untuk limit berhingga f→L dan g→M, hukum jumlah dan produk berlaku pada domain bersama. Hukum kuosien standar memerlukan M≠0. Bila keduanya menuju nol, nilai limit dari f/g belum ditentukan; $x/x=1$, $x^2/x=x\to0$, dan $x/x^2=1/x$ gagal berlimit dua sisi di 0.

Limit tak hingga bukan bilangan real. Ekspresi $\infty-\infty$ atau $0/0$ bukan hasil hitung; keduanya menandakan bentuk yang membutuhkan analisis lebih lanjut. Periksa bentuk asli dan domain.

Untuk limit dua sisi pada titik akumulasi kedua sisi, limit kiri dan kanan harus ada berhingga dan sama. Pada fungsi tanda di nol, masing-masing −1 dan 1, sehingga dua sisi gagal. Jika domain hanya positif, limit relatif domain di nol dapat tetap ada.

**Trigonometri:** $\sin h/h\to1$ ketika sudut h dalam radian. Jika h mewakili derajat, fungsi yang dimaksud adalah $\sin(\pi h/180)$, dan kuosiennya menuju $\pi/180$. Ini bukan dua teorema yang bertentangan, melainkan dua skala argumen.

**Perbaikan:** kembali ke CI02 tentang definisi epsilon–delta, hukum limit, apit, sisi, tak hingga, dan fungsi diskontinu. Buktikan keberadaan limit dengan ketaksamaan; buktikan kegagalan dengan pilihan masukan yang menghasilkan keluaran tidak konsisten.

## 11.1 C.4 CI03 — Kontinuitas dan kelengkapan

Pada titik akumulasi domain a, kontinuitas memerlukan nilai f(a), limit relatif domain, dan kesamaan keduanya. Pada titik domain yang terisolasi, definisi epsilon–delta terpenuhi secara otomatis (radius kecil tidak memuat titik domain lain); kita tidak menuntut limit berlubang yang tidak terdefinisi dalam kerangka ini. Bila fungsi tidak kontinu di satu titik, hukum global yang memerlukan kontinuitas seluruh interval tidak dapat digunakan tanpa argumen lain.

**IVT (teorema nilai antara):** jika f kontinu pada [a,b], setiap nilai di antara f(a),f(b) dicapai. Contoh gagal tanpa kontinuitas: fungsi 0 untuk $x\lt 0$, 2 untuk $x\ge0$ pada [-1,1]. Nilai ujung mengapit 1, tetapi f tidak pernah bernilai 1.

**EVT (teorema nilai ekstrem):** jika f kontinu pada interval tertutup terbatas [a,b], maksimum dan minimum global tercapai. Fungsi x pada (0,1) memiliki supremum 1 dan infimum 0 tetapi tidak mencapai keduanya. Interval yang terbuka tidak otomatis gagal, tetapi teorema tidak menjaminnya.

**Kontinuitas seragam:** kontinuitas pada setiap titik memungkinkan radius yang berbeda-beda. Kontinuitas seragam meminta satu radius untuk semua titik domain bagi setiap toleransi. Pada interval tertutup terbatas, kontinuitas biasa menjamin kontinuitas seragam. Fungsi x² kontinu pada seluruh real tetapi tidak seragam: pilih x=n, y=n+1/n; jarak menuju nol, selisih kuadrat $2+1/n^2$ tidak menuju nol.

**Kelengkapan:** dalam R, setiap himpunan tak kosong yang dibatasi atas memiliki supremum. Supremum tidak harus anggota himpunan; maksimum justru harus ada di himpunan. Real yang lengkap memungkinkan pembuktian IVT, EVT, interval bersarang, dan limit monoton terbatas. Jangan membuktikan kelengkapan hanya melalui gambar garis bilangan.

**Perbaikan:** ulangi CI03 (kontinuitas dan tiga teorema) serta Precalculus fondasi real. Untuk tiap penggunaan, tanyakan apakah domainnya tertutup, terbatas, interval, dan apakah fungsi kontinu di setiap titik yang diperlukan.

## 11.1 C.5 CI04 — Definisi turunan dan keteraturan

Turunan di a adalah limit **berhingga** dari $(f(a+h)-f(a))/h$ saat h menuju nol. Jika turunan ada, f kontinu di a; konversnya salah.

Misal $f(x)=|x-2|$. Kontinu di 2, tetapi kuosien kiri −1 dan kanan 1. Garis singgung dengan kemiringan berhingga tunggal tidak ada. Pada $f(x)=\sqrt[3]{x}$ di 0, kemiringan kuosien menuju tak hingga positif; garis singgung vertikal tidak sama dengan turunan real berhingga.

Kuosien simetris

```math
\frac{f(a+h)-f(a-h)}{2h}
```

memiliki limit f'(a) jika turunan biasa ada. Konversnya salah. Untuk |x| di nol kuosien simetris selalu nol, tetapi turunan gagal. Kuosien dua langkah $(f(a+h)-f(a-k))/(h+k)$ pun tidak memakai nilai f(a), sehingga dapat menyembunyikan satu diskontinuitas; ketahui syarat tambahan berupa kontinuitas pada titik tersebut sebelum menjadikannya uji cukup (lihat CI04.1 B).

Regularitas berulang juga tidak otomatis. Fungsi $x|x|$ dapat diturunkan satu kali pada seluruh real dan turunannya $2|x|$ kontinu, tetapi turunan keduanya tidak ada di nol. Lebih umum keluarga $x_+^n$ adalah $C^{n-1}$ tetapi gagal memiliki turunan ke-n di nol.

**Perbaikan:** kembali ke kuosien per titik, gunakan batas apit untuk fungsi kecil berosilasi, dan periksa domain setiap turunan berikutnya. Jangan hanya membandingkan gambar yang tampak halus.

## 11.1 C.6 CI05 — Aturan turunan dan rantai

Jika f,g terdiferensialkan di a, aturan jumlah/selisih/skalar tetap dan produk berlaku. Bila juga g(a)≠0, hasil bagi berlaku. Keterdiferensialan g memberi kontinuitas, yang memastikan pembagi tetap bukan nol pada lingkungan cukup kecil; ini bagian pembuktian, bukan formalitas.

Contoh karakterisasi yang tidak dapat dibalik: f=|x| dan g=−|x|, masing-masing gagal diturunkan di nol tetapi f+g=0 dapat diturunkan. Begitu juga produk $x|x|$ dapat diturunkan di nol walaupun salah satu faktor gagal. Aturan memberikan syarat cukup, bukan syarat perlu.

Rumus rantai memerlukan g terdiferensialkan di a dan f terdiferensialkan pada g(a), serta domain komposisi yang sah. Pembuktian menggunakan kuosien luar yang diperluas di perubahan dalam nol; jangan membagi oleh $g(a+h)-g(a)$ sebelum memastikan tidak nol.

Untuk $g(x)=x^2\sin(1/x)$ saat x≠0 dan g(0)=0, terdapat tak hingga h→0 dengan g(h)=g(0). Pembagi perubahan dalam memang nol pada banyak masukan, meski g dapat diturunkan di nol. Fungsi pembantu yang didefinisikan dengan nilai f'(g(a)) saat perubahan dalam nol menyelesaikan persoalan.

Hipotesis rantai gagal tidak membuktikan komposisi tidak dapat diturunkan: $\sqrt{x^4}=x^2$ dapat diturunkan di nol walau akar sebagai fungsi luar gagal diturunkan pada nol.

Pembatalan juga dapat mengubah ekspresi tanpa mengubah domain asal. Turunan $(x^2-1)/(x-1)$ sama 1 untuk x≠1, tetapi x=1 tetap terlarang. Fungsi perluasan berbeda.

**Perbaikan:** baca operasi dari luar ke dalam, tulis fungsi dengan domain dan kodomain yang sesuai (domain/codomain yang cocok), uji faktor penyebut, lalu bedakan $f'(g(x))$ dari $(f\circ g)'(x)$.

## 11.1 C.7 CI06 — Invers, logaritma, trigonometri, dan fungsi halus

**Invers:** fungsi harus injektif pada domain yang dipilih dan citra menjadi domain invers. Fungsi kontinu injektif pada interval monoton ketat, dan inversnya kontinu. Teorema turunan invers memerlukan turunan f bukan nol di titik pasangan; baru kemudian

```math
(f^{-1})'(f(a))=\frac1{f'(a)}.
```

Fungsi x³ monoton dan mempunyai invers akar kubik, tetapi f'(0)=0 dan invers gagal memiliki turunan berhingga di nol. Injektivitas tidak menggantikan syarat turunan bukan nol.

Arcsin dan arccos hanya invers sesudah restriksi cabang utama; $\arcsin(\sin x)$ tidak selalu x. Di x=3π/4 nilainya π/4. Turunan arcsin berhingga hanya pada (−1,1), meskipun fungsi punya nilai di ujung ±1.

Pada relasi implisit, persamaan saja belum menjamin setiap titik membentuk fungsi y terhadap x. Contoh $y^2=x^2$ di (0,0): terdapat dua cabang y=x dan y=−x, serta kemungkinan pilihan cabang yang lebih rumit. Diferensiasi formal memberi $2yy'=2x$, tetapi pembagian y di nol tidak sah. Pilih cabang dan periksa keterdiferensialan secara terpisah.

**Log dan eksponensial:** $\ln x$ memerlukan x&gt;0; $\ln|x|$ memerlukan x≠0. Rumus $(u^v)'=u^v(v'\ln u+vu'/u)$ pada konstruksi real memerlukan u&gt;0. Pada $x^x$ untuk $x\lt 0$, beberapa nilai rasional mungkin dapat didefinisikan secara terpisah, tetapi rumus positif di atas tidak menjadi solusi umum pada domain negatif. Log basis 1 tidak ada.

Rumus turunan eksponensial harus berasal dari konstruksi limit majemuk/invers atau konstruksi integral yang sah, bukan dari asumsi $\exp'=\exp$ yang digunakan untuk membuktikan dirinya sendiri. Kedua jalur yang sah telah dihubungkan dalam CI06 dan CI10.

**Regularitas:** fungsi datar $F(x)=e^{-1/x^2}$ untuk x≠0, F(0)=0, adalah $C^\infty$ dan seluruh turunannya di nol bernilai nol, tetapi F positif di setiap titik nonnol. Ini menunjukkan bahwa semua nilai turunan di satu titik belum cukup untuk merekonstruksi fungsi tanpa syarat analitik. Teori deret pangkat/koefisien akan diperdalam pada Calculus II.

**Perbaikan:** ulangi CI06 mengenai cabang invers, domain pangkat, implisit yang reguler, bukti exp/log dan keteraturan halus; cocokkan setiap fungsi luar dengan argumen yang sah.

## 11.1 C.8 CI07 — Teorema nilai rata-rata, ekstrem, dan L'Hôpital

**Rolle:** fungsi kontinu pada [a,b], terdiferensialkan pada (a,b), dan f(a)=f(b) memiliki titik interior c dengan f'(c)=0. Fungsi |x| pada [-1,1] mempunyai ujung sama dan kontinu, tetapi di nol tidak dapat diturunkan, dan di tempat lain turunan ±1. Syarat diferensial interior tidak dapat dibuang begitu saja.

**MVT:** dengan kontinuitas pada interval tertutup dan diferensial pada interior, terdapat c antara a,b yang memenuhi

```math
f'(c)=\frac{f(b)-f(a)}{b-a}.
```

Ini pernyataan keberadaan, bukan rumus yang menunjuk c ke titik tengah selalu. Untuk f=x³ di [0,2], kemiringan sekan 4, sehingga c=2/√3 (positif); titik tengah 1 memiliki turunan 3.

Tanda turunan di seluruh interval mengendalikan monotonitas. Satu titik dengan f'(a)&gt;0 hanya menjamin perbandingan lokal nilai terhadap f(a), tidak menjamin fungsi meningkat di seluruh lingkungan atau domain. Jika f'≥0 pada interval, fungsi tidak menurun; f'&gt;0 cukup untuk meningkat ketat. Konvers dari monoton ketat ke f'&gt;0 salah: x³ meningkat ketat, f'(0)=0.

**Fermat:** maksimum/minimum lokal di titik interior yang terdiferensialkan memaksa f'=0. Titik ujung atau sudut tidak harus demikian. Sebaliknya f'=0 dapat merupakan titik belok atau titik datar tanpa ekstremum (x³ di nol). Uji f''(c)&gt;0 pada titik stasioner memberi minimum lokal dalam kondisi uji yang sah, tetapi f''=0 tidak memutuskan: x⁴ punya minimum, −x⁴ maksimum, x³ tidak keduanya.

**L'Hôpital:** aturan rasio turunan memerlukan bentuk tak tentu yang sah (misalnya 0/0 atau kasus ∞/∞ yang ditangani dalam CI07), diferensial di lingkungan berlubang atau satu sisi relevan, penyebut turunan tidak nol di lingkungan yang diperlukan, dan limit rasio turunan sesuai hipotesis. Pada aturan untuk tak hingga, syarat tambahan dari versi yang digunakan harus tetap diperiksa.

Tidak boleh menerapkan aturan pada setiap pecahan. Misal di x=0, $(2+x)/(1+x)\to2$, tetapi turunan pembilang dan penyebut menghasilkan rasio 1. Bentuk asal bukan 0/0 atau ∞/∞. Sebaliknya keberadaan limit fungsi tidak menjamin limit rasio turunannya ada: $(x+x^2\sin(1/x))/x\to1$ saat x→0, tetapi rasio turunan pembilang terhadap penyebut $1+2x\sin(1/x)-\cos(1/x)$ tidak berlimit. Tidak berhasil menggunakan aturan bukan berarti limit asal tidak ada.

**Darboux:** turunan tidak harus kontinu, tetapi ia tidak dapat melompati suatu nilai di antara dua nilai turunannya. Contoh $f(x)=x^2\sin(1/x)$ di luar nol dan $f(0)=0$ memiliki turunan di nol; turunannya osilatif dekat nol, tetapi tidak mempunyai lompatan yang mengosongkan suatu rentang nilai.

**Cauchy MVT:** bentuk hasil kali

```math
[f(b)-f(a)]g'(c)=[g(b)-g(a)]f'(c)
```

berlaku di bawah hipotesis kontinuitas/diferensiabilitas. Mengubahnya menjadi kesamaan rasio memerlukan penyebut nonnol. Bila $g$ konstan, bentuk hasil kali masih benar, tetapi pembagian oleh $g(b)-g(a)$ atau $g'(c)$ mustahil.

**Konveksitas:** fungsi konveks ketat tidak wajib memiliki $f''(x)\gt 0$ pada setiap titik. Contoh $x^4$ konveks ketat karena $4x^3$ naik ketat, meskipun $f''(0)=0$. Nolnya turunan kedua tidak sendiri menyatakan infleksi; periksa perubahan bentuk sekan atau tanda konveksitas.

**Perbaikan:** tulis pernyataan Rolle/MVT/L'Hôpital lengkap sebelum menggunakannya, terutama interval dan titik interior; periksa bentuk asal sebelum menurunkan pecahan.

## 11.1 C.9 CI08 — Optimisasi, laju terkait, dan pendekatan

Optimisasi membutuhkan fungsi tujuan dan himpunan pilihan. Bila domain tertutup kompak dan tujuan kontinu, EVT memberi pencapaian global; selain itu, periksa perilaku batas terbuka, tak terbatas, dan titik nondiferensial. Sebuah titik stasioner dapat maksimum lokal, minimum lokal, atau bukan ekstremum.

Contoh f=x pada [0,1], maksimum terjadi di endpoint 1 meskipun turunan tidak nol. Pada (0,1), supremum sama tetapi maksimum tidak ada. Dalam bentuk geometri, memasukkan ukuran nol dapat mengizinkan bentuk degenerasi yang sebelumnya tidak diterima.

Pada laju terkait, kondisi yang benar-benar berlaku sepanjang selang waktu dapat didiferensialkan. Jika h(t_0)=2r(t_0) hanya pada satu waktu, kita **tidak** dapat menyimpulkan h'(t_0)=2r'(t_0). Contoh h(t)=2+t, r(t)=1 pada t_0=0: nilai bersesuaian tetapi h'=1, r'=0.

Linearisasi $f(a+h)\approx f(a)+f'(a)h$ memiliki dasar diferensialitas. Untuk kontrol galat kuantitatif, gunakan hipotesis tambahan yang sah (misal batas variasi turunan melalui MVT). Jika hanya f terdiferensialkan di a, sisa dibagi h menuju nol tetapi belum otomatis mempunyai batas $Ch^2$.

Contoh $f(x)=|x|^{3/2}$ di nol memiliki f'(0)=0. Galat linear $|h|^{3/2}$, dan galat dibagi h² membesar tanpa batas. Jadi diferensialitas saja bukan galat orde kuadrat.

Metode Newton mencari akar dengan iterasi $x_{n+1}=x_n-f(x_n)/f'(x_n)$. Ia memerlukan turunan tak nol pada langkah yang dilakukan. Keberhasilan lokal bergantung hipotesis dan titik awal; tidak setiap akar dapat dicapai dari sembarang tebakan. Contoh f=x²+1 tidak mempunyai akar real, dan tebakan awal 0 membuat pembagi turunan nol. Bahkan bila akar ada, pilihan titik awal yang buruk dapat menghentikan iterasi.

Fit eksponensial dengan mengubah data ke log memerlukan data positif. Garis terbaik di ruang log meminimalkan galat log, bukan otomatis galat kuadrat pada skala asli. Laju konstan proporsional adalah asumsi model yang harus diuji terhadap data, bukan teorema tentang semua populasi atau sistem fisik.

**Perbaikan:** kembali CI08, susun tabel tujuan/kendala/domain/kandidat/nilai dan batas; untuk pendekatan atau fit, laporkan galat dan asumsi sebelum memberi interpretasi.

## 11.1 C.10 CI09 — Integral: Riemann, Darboux, dan tanda

Integral Riemann biasa pada interval tertutup terbatas memerlukan fungsi terbatas dan kesamaan supremum jumlah bawah dengan infimum jumlah atas. Terbatas saja tidak cukup. Fungsi indikator bilangan rasional (nilai 1 pada rasional, 0 pada irasional) pada [0,1] memiliki infimum 0 dan supremum 1 pada setiap selang panjang positif, sehingga seluruh jumlah bawah 0 dan atas 1. Ia tidak terintegralkan Riemann.

Kontinuitas pada interval kompak cukup menjamin integrabilitas, tetapi tidak perlu. Fungsi tangga dan fungsi Thomae merupakan contoh terintegralkan dengan diskontinuitas. Fungsi Thomae pada interval kompak bahkan diskontinu di setiap titik rasional, namun integralnya nol; hanya berhingga titik penyebut rendah yang berpotensi menaikkan jumlah atas secara besar.

**Jumlah Riemann:** untuk integran terintegralkan, setiap partisi bertanda dengan mesh (panjang subinterval terbesar) menuju nol memberi integral yang sama. Banyak titik partisi meningkat tidak selalu berarti mesh menyusut. Menambah banyak titik hanya pada setengah interval sambil membiarkan setengah lain tidak terpecah belum menjamin aproksimasi konvergen.

**Orientasi:** $\int_b^a f=-\int_a^b f$. Jika $a\lt b$ dan $f\ge0$, integral tidak negatif. Luas geometri di antara grafik f dan sumbu x adalah $\int_a^b|f|$ bila syarat integrabilitas terpenuhi. Luas antara dua kurva menggunakan selisih atas−bawah, dengan pemisahan titik potong jika urutannya berubah.

Integral nol tidak memaksa integran identik nol. Fungsi x pada [−1,1] berintegral nol karena tanda berlawanan saling hapus. Bahkan integran nonnegatif dengan nilai positif hanya pada satu titik memiliki integral nol. Namun bila integran nonnegatif dan kontinu, serta positif di suatu titik dari interval panjang positif, terdapat lingkungan berpanjang positif dengan nilai dibatasi bawah oleh konstanta positif; integral harus positif.

**Riemann biasa vs tak wajar:** $1/x^2$ dekat nol tak terbatas, sehingga tidak punya integral Riemann biasa pada interval yang memuat nol. Integral tak wajar dan pengujian konvergensinya akan menjadi bahasan Calculus II. Nilai limit simetris dari ruas yang dikecilkan atau diperlebar tidak otomatis merupakan integral tak wajar, terlebih bila dua sisi masing-masing divergen.

**Operasi dan komposisi:** hasil kali dua fungsi Riemann-integrabel terbatas pada interval sama integrabel. Komposisi dengan fungsi luar yang kontinu pada interval memuat citra juga integrabel. Tetapi dua fungsi integrabel tidak menjamin komposisinya integrabel. Ambil $f$ fungsi Thomae pada [0,1] dan $g(u)=1$ bila $u\gt 0$, $g(0)=0$ pada [0,1]. Keduanya integrabel, tetapi $g(f(x))$ adalah indikator rasional, tidak integrabel.

**Rata-rata berbobot:** syarat bobot nonnegatif dan integral bobot positif menjaga rata-rata tetap berada di antara minimum dan maksimum integran. Untuk $f(x)=x,w(x)=x+1/4$ di [-1,1], integral bobot adalah $1/2$ dan integral $fw$ ialah $2/3$. Rasio $4/3$ berada di luar rentang f; bobot berubah tanda.

**Cauchy–Schwarz integral:** ketaksamaan berlaku untuk fungsi integrabel pada interval yang sama dengan produk/kuadrat integrabel. Kesamaan berarti fungsi berbanding dalam arti integral kuadrat, tidak selalu persamaan titik demi titik bila integran tidak kontinu. Contohnya $f=1$ dan $g=1$ kecuali nilai 2 pada satu titik; ketiga integral yang menentukan ketaksamaan sama dengan integral pada pasangan fungsi konstan 1, tetapi f dan g tidak selalu sama di setiap titik.

**Perbaikan:** kembali CI09 tentang partisi, supremum/infimum, definisi integrabilitas, dan mesh. Untuk rata-rata berbobot atau kesamaan Cauchy–Schwarz periksa syarat tanda dan regularitas.  Untuk fungsi bagian, periksa domain dan sign sebelum memasukkan teorema integral.

## 11.1 C.11 CI10 — FTC, antiturunan, substitusi

**FTC I:** f harus terintegralkan Riemann pada interval akumulasi, dan kontinu di titik c agar $F'(c)=f(c)$ dijamin. Kontinuitas di c cukup dan tidak perlu. Mengubah nilai integran pada satu titik tidak mengubah integral. Jika f nol di semua t kecuali f(c)=1, akumulasi konstan nol; $F'(c)=0\ne f(c)$. Ini bukan kegagalan FTC I, karena f diskontinu di c.

**FTC II:** jika f Riemann terintegralkan pada [a,b], G kontinu pada [a,b] dan G'=f pada interior, maka $\int_a^b f=G(b)-G(a)$. Teorema kuat tidak memerlukan f kontinu, sebab MVT diterapkan pada G. Akan tetapi, adanya formula G'=f pada bagian-bagian domain tidak otomatis memenuhi hipotesis pada interval yang melintasi singularitas.

Misal $\int_{-1}^1 1/x^2\,dx$ tidak Riemann terintegralkan biasa. Menyisipkan G(x)=−1/x pada dua sisi nol menghasilkan nilai negatif bila dihitung dengan sekadar ujung, padahal integran positif. G tidak kontinu pada interval dan f tidak terbatas, jadi penggunaan FTC tidak sah.

**Antiturunan:** pada interval bersambung, jika dua antiturunan mempunyai turunan sama, beda keduanya konstan. Pada domain terpisah, konstanta masing-masing komponen dapat berbeda. Rumus ln|x|+C untuk 1/x perlu dipahami per komponen.

**Substitusi:** untuk f kontinu pada interval J yang memuat citra g, dan g cukup terdiferensialkan sehingga integrannya terintegralkan, formula

```math
\int_a^b f(g(x))g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du
```

berasal dari aturan rantai dan FTC II. Tidak membutuhkan g monoton bila integral berorientasi. Batas yang sama memberi nol hanya jika hipotesis terpenuhi. Pada $2/x$ melintasi nol dengan substitusi u=x², batas baru bisa sama, tetapi integran asal singular; teorema tidak berlaku. Mengganti g' dengan |g'| mengubah masalah menjadi akumulasi tanpa tanda, bukan operasi yang selalu boleh.

**Batas bergerak:** bila f kontinu di dua batas yang berubah dan integral terdefinisi, aturan rangkap memberi

```math
\frac d{dx}\int_{u(x)}^{v(x)}f(t)dt=f(v(x))v'(x)-f(u(x))u'(x).
```

Jika integran sendiri juga melibatkan x (misal $xf(t)$), parameter itu bisa berubah walau t variabel integrasi. Untuk $\int_0^x xt\,dt=x^3/2$, turunan $3x^2/2$, bukan hanya $x^2$ dari nilai di batas. Pemisahan faktor atau teorema khusus dibutuhkan; aturan batas bergerak saja bukan aturan umum menurunkan semua integran bergantung parameter.

**Perbaikan:** ulang CI10 mengenai kedua FTC, domain antiturunan, substitusi, dan komposisi akumulasi. Tulis dulu apakah meminta integral tentu (nilai) atau keluarga antiturunan (fungsi).

## 11.1 C.12 CI11 — Akumulasi model, rata-rata, kerja, dan parameter waktu

Jika posisi s mempunyai kecepatan v yang Riemann terintegralkan dan syarat FTC II terpenuhi, perpindahan dari a ke b ialah $\int_a^b v(t)dt$. Jarak tempuh dalam model satu dimensi dengan lintasan reguler yang sesuai dihitung dari integral kelajuan $|v|$. Jika arah berbalik, kedua hasil berbeda.

Contoh v=t−2 pada [0,4]. Perubahan neto integral v adalah 0; integral |v| adalah 4. Benda tidak diam; perpindahan positif dan negatif saling hapus.

Rata-rata integral dari fungsi f pada $[a,b]$, $a\lt b$, adalah $\bar f=(b-a)^{-1}\int_a^b f$. RMS (root mean square, akar rata-rata kuadrat) adalah $\sqrt{(b-a)^{-1}\int_a^b f^2}$. Keduanya memiliki satuan sama dengan f, tetapi RMS tidak negatif dan berbeda dari rata-rata. Sinus pada satu periode penuh memiliki rata-rata nol dan RMS $1/\sqrt2$.

Kerja dalam gerak satu dimensi dengan gaya searah sumbu terpilih merupakan akumulasi $\int F(s)ds$, dengan asumsi gaya sebagai fungsi posisi yang terintegralkan dan lintasan/hubungan kerja yang sesuai. Jika gaya konstan, baru dapat disederhanakan menjadi $F\Delta s$. Untuk gaya $F(s)=2s$ N dari s=0 ke 3 m, kerja 9 J, bukan 18 J dari mengalikan gaya akhir dengan seluruh perpindahan. Untuk vektor ruang, kerja memakai komponen gaya sepanjang lintasan; jangan mengganti besar magnitudo gaya tanpa memeriksa arah.

Pada metode cincin untuk luas, cincin beradius dalam r dan lebar h memiliki luas tepat $\pi[(r+h)^2-r^2]=2\pi rh+\pi h^2$. Menjumlahkan ruas $2\pi rh$ adalah aproksimasi jumlah yang menuju integral sesuai syarat mesh; bagian tambahan tidak sama dengan nol pada lebar berhingga. Untuk volume, luas penampang dan ketebalan memiliki satuan kubik setelah dikalikan. Teori volume, polar, parameter, dan panjang busur lebih jauh dibahas dalam Calculus II.

Kurva parametrik $c(t)=(u(t),v(t))$ mempunyai kecepatan komponen $c'(t)=(u',v')$ pada titik yang terdiferensialkan. Gradien lokal $dy/dx=v'/u'$ memerlukan u'≠0 dan cabang yang sesuai. Contoh $c(t)=(t^3,t^2)$ di t=0 memiliki kedua turunan nol, sehingga rasio tidak dapat dipakai; kurva mungkin mempunyai arah singgung geometris yang memerlukan analisis tersendiri. Menyadari parameter waktu tidak membuktikan rumus panjang busur atau perubahan parameter dalam kasus tidak reguler.

Dalam model $P'=kP$ dengan k konstan dan kondisi awal, solusi unik pada interval bersambung; jika konstanta berubah terhadap waktu, atau domain terpisah, syarat teorema perlu disesuaikan. Tidak setiap persamaan diferensial mempunyai keunikan hanya dari satu kondisi awal. Contoh $y'=\sqrt{|y|}$ dan y(0)=0 pada [0,∞) memiliki solusi nol, dan solusi y(t)=0 untuk t≤c, $y(t)=(t-c)^2/4$ untuk t&gt;c dengan c≥0. Di waktu sambung kedua turunan nol; setiap fungsi tersebut memenuhi persamaan. Ini menunjukkan bahwa keunikan model proporsional tidak dapat digeneralisasi sembarang.

**Perbaikan:** kembali CI11 dan CI08 untuk pemisahan tanda, satuan, kondisi awal, asumsi model dan domain. Tulis batas t yang sesuai fenomena, bedakan koordinat/geometri dengan panjang lintasan, dan tanyakan apakah teori lanjutan telah dibuktikan.

## 11.1 C.13 Bank contoh lawan dan diagnosis

Setiap butir berikut adalah sebuah klaim atau keputusan yang harus diuji. Tugasnya bukan memberikan jawaban “salah” saja: sebutkan hipotesis yang hilang, dan beri contoh lawan yang sah atau perbaiki klaim agar menjadi benar. Soal ini adalah pemulihan per konsep, bukan gerbang evaluasi akhir seluruh domain.

### CI01

1. Dua mobil memiliki posisi sama pada t=0 dan t=2. Apakah kecepatan sesaat sama di setiap t?
2. Benda maju 5 m dalam 2 s, lalu mundur 5 m dalam 3 s. Apakah kelajuan rata-rata nol?
3. Untuk f(x)=x² di x=0, apakah perubahan h² dapat dianggap nol untuk semua h kecil yang tetap?

### CI02

4. Jika $f(x)=4$ hanya untuk x=1 (domain {1}), apakah definisi kuosien limit berlubang memberi limit unik 4 di 1?
5. Buat fungsi yang memiliki limit 7 di nol tetapi diskontinu di sana.
6. Apakah dari f→0 dan g→0 di nol selalu f/g→1?
7. Apakah limit kanan dan kiri masing-masing ada berhingga menjamin limit dua sisi?

### CI03

8. Apakah perubahan tanda nilai ujung fungsi pada [-2,2] selalu menjamin akar?
9. Pada interval tertutup [0,2], fungsi $f=x$ untuk $x\lt 2$ dan $f(2)=-1$. Apakah maksimum ada?
10. Buktikan bahwa f(x)=1/x kontinu tetapi tidak seragam pada (0,1).

### CI04

11. Kontinuitas dan kuosien simetris berlimit nol di a=3. Apakah turunan biasa nol?
12. Apakah fungsi f(x)=x untuk x≠0, f(0)=9 mempunyai turunan nol jika kuosien dua langkah tidak bergantung nilai di 0?
13. Berikan fungsi yang terdiferensialkan dua kali dengan turunan kedua kontinu tetapi turunan ketiga gagal di satu titik.

### CI05

14. Jika $f(x)=x^2$ dan g(x)=3, apakah (fg)'=f'g'?
15. Bila g konstan pada lingkungan a, mengapa pembuktian rantai tidak boleh membagi perubahan g?
16. Apakah f'(g(x)) dan (f∘g)' sama untuk f=u³, g=x²+1?

### CI06

17. Untuk f=x² di semua real, bolehkah mendefinisikan $f^{-1}(x)=\sqrt{x}$ tanpa restriksi?
18. Apakah invers fungsi x³ dapat diturunkan berhingga di nol?
19. Untuk x=−2, apakah ln x bernilai ln 2 dengan tanda minus?
20. Apakah fungsi datar C∞ di titik a harus identik nol dekat a?

### CI07

21. Apakah fungsi $f(x)=|x|$ di [−2,2] memenuhi kesimpulan Rolle?
22. Jika $f'(2)=0$, apakah 2 maksimum lokal?
23. Apakah MVT menentukan titik c persis titik tengah interval?
24. Gunakan aturan L'Hôpital pada $(3+x)/(2+x)$ ketika x→0. Apakah 1 hasil benar?

### CI08

25. Jika satu panjang dan tinggi memenuhi h=3r pada satu waktu, apakah h'=3r'?
26. Pada domain $0\lt x\lt 4$, fungsi tujuan $A=x(4-x)$ mencapai maksimum di $x=2$. Apakah minimum 0 ada?
27. Apakah diferensialitas f di a menjamin sisa linearisasi dibatasi konstanta kali h²?
28. Untuk f(x)=x²−4, apakah Newton dengan tebakan awal 0 pasti menuju akar?

### CI09

29. Apakah fungsi terbatas yang bernilai 5 pada rasional dan 2 pada irasional di [0,1] Riemann terintegralkan?
30. Apakah jika sebuah fungsi kontinu dan nonnegatif pada [0,2] serta integralnya nol, fungsi bernilai nol di seluruh interval?
31. Beri fungsi nonnegatif yang Riemann terintegralkan bernilai integral nol tetapi tidak identik nol.

### CI10

32. Apakah FTC I menjamin turunan fungsi akumulasi sama integran setiap kali integran terintegralkan?
33. Dari antiturunan −1/x, dapatkah kita evaluasi integral biasa 1/x² pada [−2,2] melalui ujung?
34. Substitusi u=x² pada ∫₋₂² 2x sin(x²) dx memberi batas sama. Apakah ini sah?
35. Hitung turunan $J(x)=\int_{x}^{2x}xt\,dt$. Mengapa formula batas saja tidak cukup?

### CI11

36. Jika kecepatan v(t)=2−t pada [0,4], apakah jarak dan perpindahan keduanya nol?
37. Apakah sinyal $f(t)=3\sin t$ selama satu periode memiliki RMS nol karena rata-rata nol?
38. Apakah kerja gaya F(s)=4s dari s=0 ke 2 m adalah gaya akhir dikali perpindahan 16 J?
39. Apakah gradien dy/dx pada t=0 untuk $c(t)=(t^3,t^2)$ dapat dihitung sebagai 0/0=0?
40. Buktikan bahwa kondisi awal y(0)=0 pada y'=√|y| tidak menentukan solusi tunggal di t≥0.

## 11.1 C.14 Solusi dan peta pemulihan


### CI01

1. Tidak. $s_1=3t$, $s_2=3t^2/2$ mempunyai ujung 0 dan 6, tetapi $v_1=3$, $v_2=3t$ (pada t=1/2 nilainya 3 dan 1,5). Data dua titik hanya menentukan laju rata-rata.
2. Tidak. Perpindahan 0 dan kecepatan rata-rata 0; jarak 10 m dan kelajuan rata-rata 2 m/s.
3. Tidak. Untuk h=0,01, perubahan tepat $10^{-4}$, bagian linear 0. Galat relatif 100%. Limit bukan menyetel perubahan berhingga menjadi nol.

### CI02

4. Tidak. Tidak ada titik akumulasi selain titik itu sendiri; syarat pada lingkungan berlubang kosong, sehingga limit tidak didefinisikan unik dalam kerangka kita.
5. $f(x)=7+x$ untuk x≠0, f(0)=2. Limit 7 tetapi nilai pusat 2.
6. Tidak. Ambil f=x² dan g=3x; f/g=x/3→0 pada domain x≠0. Syarat penyebut limit bukan nol gagal.
7. Tidak. Fungsi $f(x)=-2$ pada $x\lt 0$, 3 pada $x\gt 0$ memiliki dua limit berbeda. Perlu kesamaan keduanya.

### CI03

8. Tidak. Misalkan $f=-4$ bila $x\lt 0$ dan $f=5$ bila $x\ge0$. Nilai ujung berbeda tanda, tetapi tidak pernah nol. Kontinuitas seluruh interval hilang.
9. Tidak. Supremum 2 tanpa dicapai; fungsi tidak kontinu di endpoint 2. EVT gagal hipotesis.
10. Pilih x_n=1/n, y_n=1/(2n), n≥2. Jarak $1/(2n)\to0$, selisih keluaran n→∞. Radius yang seragam mustahil.

### CI04

11. Belum tentu. f=|x−3| kontinu, kuosien simetris nol, tetapi turunan kiri −1, kanan 1.
12. Tidak. Kuosien dua langkah $(f(h)-f(-k))/(h+k)=1$ untuk h,k&gt;0, tetapi fungsi diskontinu di nol dan turunan biasa tidak ada.
13. $f(x)=|x|^3$: f'=3x|x|, f''=6|x| termasuk nol, f''' gagal di nol karena kuosien kiri −6, kanan 6.

### CI05

14. Tidak. f'g'=0 sedangkan (fg)'=6x. Aturan yang benar $f'g+fg'$.
15. $g(a+h)-g(a)=0$ untuk semua h kecil, sehingga pembagian tidak sah. Gunakan kuosien pembantu bernilai f'(g(a)) saat perubahan dalam nol; komposit konstan punya turunan nol.
16. Tidak; pertama $3(x^2+1)^2$, kedua $6x(x^2+1)^2$. Faktor g' wajib dalam turunan komposit.

### CI06

17. Tidak, f tidak injektif karena f(1)=f(−1). Restriksi [0,∞) memberi invers √x pada [0,∞); restriksi (−∞,0] memberi invers −√x.
18. Tidak. f'(0)=0; kuosien inverse $\sqrt[3]h/h=1/|h|^{2/3}$ divergen.
19. Tidak pada bilangan real. ln x tidak terdefinisi jika x negatif. ln|x|=ln2 adalah fungsi berbeda.
20. Tidak. $F(x)=e^{-1/(x-a)^2}$ untuk x≠a, F(a)=0. Dominasi eksponensial terhadap setiap pangkat memberi seluruh turunan di a nol, tetapi F positif di titik lain.

### CI07

21. Ujung sama dan kontinu, tetapi interior x=0 tidak terdiferensialkan. Di titik lain f'=±1, tak ada c dengan f'=0; bukan kontra terhadap teorema karena syarat interior gagal.
22. Tidak. Ambil f=(x−2)³, turunan nol di 2 tetapi naik melewati titik itu.
23. Tidak. f=x² pada [0,2] memang c=1, tetapi f=x³ memberi c=2/√3, berbeda dari 1.
24. Tidak; aturan tidak berlaku pada bentuk 3/2 yang biasa. Dengan kontinuitas limit 3/2, sedangkan rasio turunan 1.

### CI08

25. Tidak kecuali hubungan berlaku pada selang terkait. Misal h(t)=3+t dan r(t)=1 pada t=0, nilai cocok, laju 1 dan 0.
26. Tidak; A&gt;0 pada domain, hanya mendekati nol di batas. Maksimum 4 tercapai pada 2, infimum 0 tidak.
27. Tidak, f(x)=|x-a|^(4/3) terdiferensialkan di a dengan turunan nol, namun $|h|^{4/3}/h^2\to+\infty$.
28. Langkah pertama tidak terdefinisi, karena f'(0)=0. Keberadaan akar ±2 tidak menjamin algoritme berlaku untuk setiap tebakan.

### CI09

29. Tidak. Semua jumlah bawah 2 dan semua jumlah atas 5 karena kedua jenis masukan padat; tidak ada kesamaan.
30. Ya. Andaikan positif di suatu titik; kontinuitas memberi lingkungan relatif dengan panjang positif dan batas bawah positif, sehingga ada jumlah bawah positif, kontradiksi.
31. f(x)=9 jika x=1 dan 0 selainnya pada [0,2]. Singkirkan titik tunggal dengan subinterval arbitrer pendek; integral nol.

### CI10

32. Tidak. Ambil f(t)=0 kecuali f(1)=3, akumulasi F=0. F'(1)=0≠f(1); kontinuitas lokal hilang.
33. Tidak. Integran tak terbatas di nol dan antiturunan tidak terdefinisi pada seluruh selang; FTC II hipotesis gagal.
34. Ya. Integran kontinu dan g=x² terdiferensialkan kontinu, formula berorientasi sah meski g tidak monoton. Integral nol.
35. Pisah parameter: J=x( [(t²/2)]ₓ²ˣ )=3x³/2, turunan 9x²/2. Suku perubahan x dalam integran memberi tambahan integral t, sehingga evaluasi batas saja 3x² salah.

### CI11

36. Perpindahan ∫(2−t)=0, jarak ∫|2−t|=4 (dua segitiga, masing-masing luas 2).
37. Tidak. Rata-rata f=0, rata-rata f²=9/2, sehingga RMS=$3/\sqrt2$.
38. Tidak. Kerja model gaya posisi $\int_0^2 4s\,ds=8$ J. Rumus hasil kali gaya dan perpindahan berlaku langsung hanya untuk gaya konstan pada interval.
39. Tidak. u'(0)=v'(0)=0, rasio tidak terdefinisi. Arah singgung geometris harus diperiksa melalui limit lain; untuk t≠0 gradien $2/(3t)$ membesar dengan tanda berlawanan.
40. Solusi y=0 dan $y=t^2/4$ keduanya memenuhi karena y'=t/2=√y pada t≥0, termasuk t=0. Keduanya berbeda. Keunikan persamaan proporsional tidak otomatis meluas ke persamaan ini.

## 11.1 C.15 Prosedur pemulihan sebelum evaluasi akhir

Ambil kertas dan catat untuk setiap soal yang salah: (1) pernyataan teorema yang dipakai; (2) hipotesis yang hilang; (3) sebuah contoh yang memenuhi hipotesis; (4) sebuah contoh lawan ketika satu kondisi dilepas; (5) hitungan atau bukti yang memperbaiki jawaban.

Gunakan tabel ini sebagai penunjuk bahan, bukan skor otomatis.

| Bila kesalahanmu tentang | Kembali ke | Bukti kemampuan yang perlu ditunjukkan |
| --- | --- | --- |
| Menyamakan satuan, rata-rata, dan perubahan lokal | CI01, CI04 | Tulis perubahan tepat bertanda dan kuosiennya dengan unit |
| Limit diperoleh dari beberapa sampel saja | CI02 | Gunakan $\varepsilon$–$\delta$ atau dua pendekatan yang bertentangan |
| Memakai teorema kompak pada domain terbuka | CI03 | Periksa kontinuitas, interval dan pencapaian nilai |
| Sudut atau vertikal dianggap memiliki turunan biasa | CI04 | Hitung dua kuosien satu sisi atau jelaskan domain relatif |
| Pencoretan bagian dalam atau pembagi nol | CI05 | Tulis fungsi dalam–luar, penerapan aturan, cek dengan definisi |
| Kesalahan cabang invers atau basis log | CI06 | Nyatakan domain/citra, uji titik turunan nol |
| Menggunakan Rolle, MVT atau L'Hôpital tanpa syarat | CI07 | Tulis seluruh hipotesis dan satu contoh lawan |
| Optimisasi hanya menyelesaikan turunan nol | CI08 | Periksa endpoint, nondiferensial, pencapaian dan kendala |
| Jumlah yang banyak dianggap integral pasti | CI09 | Gunakan partisi, mesh, integrabilitas dan tanda |
| Integral biasa diperlakukan sebagai antiturunan lintas singularitas | CI10 | Periksa Riemann dan hipotesis FTC, orientasi substitusi |
| Interpretasi kerja, kelajuan atau kelengkapan model | CI11 | Jelaskan unit, pemisahan tanda, data awal, dan asumsi model |

Target sebelum lanjut: pada setiap kelompok CI01–CI11, selesaikan setidaknya satu contoh pembuktian positif dan satu contoh lawan dengan syarat yang dinyatakan. Jika satu syarat tidak dapat dijelaskan, ulangi unit sumber terlebih dahulu. Jangan menilai penguasaan hanya dari jumlah latihan yang dibaca.

## 11.1 C.16 Kredit sumber dan batas lintas domain

Peta di bawah menunjuk materi sumber aktual yang menjadi dasar audit hipotesis oleh tim penulis. Sebagian besar bab telah diperiksa langsung ketika manuskrip masing-masing disusun; R7 dibaca melalui audit OCR tim. Contoh lawan, angka, petunjuk, dan solusi di bank pemulihan disusun baru, bukan salinan daftar latihan sumber.

- **CI01–02:** R3 Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Preliminary Ch3 pp.30–34, Bab I–III pp.39–50; R4 Michael Spivak, *Calculus* edisi keempat (2008), Ch5 pp.90–114; R7 Courant–Robbins, revisi Stewart, *What Is Mathematics?* edisi kedua (1996), VI §3 pp.303–310 (audit OCR tim). Ketelitian perubahan kecil, kuantor, domain, limit sisi dan tak hingga.
- **CI03:** R4 Ch6 pp.115–121, Ch7 pp.122–132, Ch8 pp.133–146 termasuk Appendix uniform continuity, berdasarkan pembacaan halaman aktual. R7 VI §§4–6 pp.310–321 audit tim. Hipotesis IVT, EVT, supremum dan kontinuitas seragam.
- **CI04–05:** R4 Ch9–10 pp.149–187, R3 Bab III–IX pp.45–102, R7 VIII §§2–4 pp.414–436 audit tim. Turunan dan domain, regularitas, chain rule, syarat resiprokal, pemisahan notasi dan bukti.
- **CI06:** R4 Ch12 pp.230–243 untuk invers/implisit, Ch15 pp.303–323 untuk trig (radian, cabang invers, lokasi endpoint), Ch18 pp.339–362 untuk exp/log, fungsi halus dan persamaan proporsional; R3 Bab XIII–XV pp.147–183; R7 VIII §§3 dan 6 pp.427–433,443–452 audit tim. Definisi dan bukti dibatasi domain alaminya.
- **CI07–08:** R4 Ch11 pp.188–229 termasuk Appendix pp.219–229 (Fermat, Rolle, MVT/Cauchy, L'Hôpital, optimisasi, kontrol galat), Ch10 pp.181–187 untuk laju terkait, Ch18 pp.351–362 untuk model; R3 Bab VII–VIII pp.79–93, IX–XI pp.94–131, XIV pp.150–174. Model refleksi/refraksi R7 VIII §3 pp.427–433 audit tim.
- **CI09:** R4 Ch13 pp.253–284, termasuk Appendix Riemann sums pp.282–284; Ch14 pp.285–302 pada perbedaan integral biasa dan tak wajar. Batas integrabilitas, pemurnian partisi, orientasi, Cauchy–Schwarz integral sesuai domain, dan mesh.
- **CI10:** R4 Ch14 pp.285–302, Ch15 pp.303–315, Ch18 pp.339–351; R3 Bab XVII–XIX pp.191–226; R7 VIII §§5–7 pp.436–461 audit tim. Kedua teorema fundamental, hubungan antiturunan/integral, domain dan orientasi substitusi, jalur konstruksi alternatif. Latihan tak wajar dari R4 Ch14 pp.301–302 bukan bagian pembuktian Riemann biasa.
- **CI11:** R4 Ch12 Appendix pp.244–252 (batas preview parameter), Ch13–14 pp.253–302, Ch18 problem pp.351–362; R3 Bab VIII pp.83–93, XIV pp.150–174, XVII–XIX pp.191–226; R7 VIII §§5,7 pp.436–442,453–461 dan Supplement §3 pp.465–466 sesuai audit tim. Posisi, kerja, RMS, akumulasi, dan model proporsional.

Bab audit ini tidak menutup materi lanjutan di dalam buku-buku sumber hanya karena judulnya telah disebut. Teori integral tak wajar, konvergensi deret/Taylor, panjang busur dan volume umum, teknik integrasi lanjut, teori integral parameter yang lebih luas, serta teori ODE umum akan dipelajari berdasarkan unit yang relevan, terutama Calculus II. Evaluasi akhir CI11.11 terpisah; audit hipotesis tidak menyatakan bahwa pembaca telah menguasai seluruhnya.
