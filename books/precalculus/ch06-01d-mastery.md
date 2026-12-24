# Bab PC 6.1 D — Evaluasi penguasaan eksponensial, logaritma, dan model perubahan

Eksponensial dan logaritma merupakan dua operasi yang saling berhubungan. Kita menggunakan eksponensial ketika ingin mengetahui hasil pertumbuhan atau peluruhan setelah suatu waktu. Kita sering menggunakan logaritma ketika ingin mencari kembali waktu, faktor, atau parameter yang menghasilkan suatu pengamatan.

Paket evaluasi ini menguji keseluruhan PC06.01–08. Kita akan mengerjakan aljabar, membaca grafik dan invers, menilai model perubahan, serta membandingkan laju pertumbuhan tanpa menggunakan turunan.

## 1. Petunjuk pengerjaan

Terdapat 24 soal utama, masing-masing bernilai empat poin, sehingga skor maksimal 96. Empat tantangan tambahan boleh dikerjakan setelah soal utama. Tantangan itu tidak masuk skor utama.

Gunakan ketentuan berikut.

- Basis eksponensial real yang berlaku pada seluruh eksponen real dipilih positif. Untuk mempunyai invers logaritma real, basis juga tidak boleh satu.
- Semua argumen logaritma harus positif. Simpan kondisi domain sebelum menggabungkan atau memecah logaritma.
- Notasi $\ln u$ berarti $\log_e u$; logaritma desimal ditulis $\log_{10}u$.
- Eksponen harus tak berdimensi. Untuk pengukuran besaran seperti massa atau tekanan, logaritma harus diterapkan pada rasio terhadap satuan atau nilai rujukan yang sesuai.
- Gunakan jawaban eksak jika memungkinkan. Jika diminta perkiraan numerik, tuliskan juga rumus yang dibulatkan.
- Kesamaan dalam model matematika bukan jaminan bahwa data fisik selalu mengikuti model; periksa asumsi, domain, dan pengukuran tambahan.
- Jangan memperlakukan tabel pendekatan bilangan $e$ sebagai pembuktian formal limit. Gerbang limit yang lengkap tetap berada di PC10.

Kerjakan dahulu sebelum membaca pembahasan.

## 2. Soal utama (24 soal)

### Bagian A — pangkat, domain, dan bentuk grafik

**1. Basis dan eksponen.**

Tentukan apakah setiap ekspresi berikut mempunyai nilai real dalam konvensi pangkat real yang dipelajari:

```math
(-8)^{1/3},\qquad (-8)^{1/2},\qquad 0^{-2},\qquad 4^{\sqrt2}.
```

Kemudian jelaskan mengapa basis negatif tidak digunakan untuk mendefinisikan fungsi eksponensial pada seluruh real.

**2. Hukum eksponen.**

Untuk $a>0$, sederhanakan:

```math
\frac{(a^{3/2}a^{-1/3})^2}{a^{1/3}}.
```

Nyatakan alasan mengapa pembagian diperbolehkan.

**3. Monotonisitas dan perbandingan.**

Urutkan $2^{-3},2^{1/2},2^{-1},2^2$ dari terkecil sampai terbesar.

Kemudian tanpa menggunakan kalkulator, tentukan hubungan antara $(1/2)^{-1}$ dan $(1/2)^2$. Jelaskan mengapa arah perbandingan terbalik jika basis antara nol dan satu.

**4. Transformasi grafik.**

Untuk $F(x)=5-2\cdot3^{x-1}$, deskripsikan perubahan grafik dari $3^x$, lalu tentukan domain, citra, arah perubahan, asimtot mendatar, dan kedua intersep sumbunya.

### Bagian B — logaritma, invers, dan persamaan

**5. Perubahan basis dan identitas logaritma.**

Sederhanakan:

```math
\log_3 81-\log_3(1/9)+\log_4 16.
```

Kemudian tuliskan $\log_5 12$ menggunakan logaritma natural dan logaritma desimal. Sebutkan mengapa penyebut rumus perubahan basis tidak nol.

**6. Domain sebelum memecah logaritma.**

Tentukan domain dari $\ln(x^2)$ dan $2\ln x$. Apakah keduanya merupakan fungsi yang sama pada domain alami masing-masing? Berikan bentuk yang benar bagi $\ln(x^2)$ untuk semua masukan yang sah.

**7. Ketaksamaan logaritmik dengan basis kecil.**

Selesaikan:

```math
\log_{1/4}(x-2)>-1.
```

Jelaskan kapan arah ketaksamaan harus dibalik.

**8. Persamaan eksponensial melalui substitusi.**

Selesaikan seluruh solusi real:

```math
2^{2x}-5\cdot2^x+4=0.
```

Gunakan substitusi yang domainnya tepat.

**9. Persamaan logaritma dan akar terlarang.**

Selesaikan:

```math
\log_3(x-1)+\log_3(x+2)=\log_3 18.
```

Tunjukkan mengapa salah satu akar dari persamaan polinomial yang muncul bukan solusi persamaan awal.

**10. Logaritma selisih.**

Selesaikan:

```math
\log_3(x+1)-\log_3(x-2)=1.
```

Periksa jawaban pada domain awal.

**11. Invers fungsi eksponensial yang digeser.**

Untuk $F(x)=4+2e^{3x}$, tentukan domain, citra, invers beserta domain dan citranya. Periksa kedua komposisi.

### Bagian C — pertumbuhan, peluruhan, dan model yang terkalibrasi

**12. Model diskret dan perluasan kontinu.**

Suatu kultur laboratorium secara ideal mempunyai 120 unit biomassa pada awal pengamatan. Setiap dua jam, jumlahnya dikalikan faktor $1.5$. Buat model pada waktu pengamatan diskret dan tentukan biomassa setelah enam jam.

Jika kita memilih memperluas model itu ke waktu kontinu, tulis rumusnya dengan eksponen tak berdimensi. Jelaskan mengapa model kontinu merupakan asumsi tambahan.

**13. Perbandingan bunga sederhana dan bunga majemuk.**

Modal awal 1.000 satuan uang, dengan tingkat nominal 8 persen per tahun. Hitung jumlah setelah tiga tahun menurut model sederhana dan majemuk tahunan. Lanjutkan dengan majemuk enam bulanan dan bandingkan hasilnya.

Anggap tingkat tetap dan tidak ada setoran, penarikan, biaya, maupun pajak. Ini latihan model matematika, bukan rekomendasi keuangan.

**14. Frekuensi pemajemukan dan model kontinu.**

Modal awal 500 satuan uang tumbuh dengan tingkat nominal 6 persen per tahun selama empat tahun. Tulis rumus akhir untuk pemajemukan bulanan dan model pemajemukan kontinu. Hitung perkiraan sampai dua angka desimal dan sebutkan arti satuan pada eksponen.

**15. Waktu paruh dan konstanta peluruhan.**

Suatu kuantitas mengikuti model:

```math
Q(t)=80\cdot2^{-t/(6\,\mathrm{jam})}.
```

Tentukan kuantitas setelah 18 jam, waktu sampai kuantitas lima, dan konstanta peluruhan $k$ jika model ditulis dalam bentuk $Q_0e^{-kt}$.

**16. Konstanta waktu bukan waktu paruh.**

Suatu model peluruhan adalah $A(t)=A_0e^{-t/\tau}$, dengan $A_0>0$ dan $\tau=5$ menit. Tentukan fraksi yang masih tersisa saat $t=\tau$, waktu paruh, dan waktu ketika hanya satu persen dari awal yang tersisa.

**17. Peluruhan terhadap garis dasar suhu.**

Suhu lingkungan 25 derajat Celsius dan suhu awal sebuah benda 85 derajat Celsius. Setelah sepuluh menit, suhu benda 55 derajat Celsius. Gunakan model eksponensial untuk **kelebihan suhu** terhadap lingkungan.

Tentukan model, suhu setelah 20 menit, dan apakah model mencapai suhu lingkungan tepat pada waktu berhingga.

**18. Model saturasi.**

Suatu besaran mengikuti model:

```math
S(t)=12\left(1-e^{-t/(4\,\mathrm{s})}\right),\qquad t\ge0.
```

Tentukan nilai awal, nilai saat $t=4$ detik, waktu untuk mencapai nilai sembilan, dan citra pada domain yang diberikan. Jelaskan apa arti angka dua belas.

**19. Kalibrasi dua data, garis logaritmik, dan residu.**

Suatu kuantitas positif $Y$, dalam satuan tertentu, mengikuti hipotesis $Y(t)=C b^t$ dengan $t$ merupakan angka waktu dalam jam. Dua data eksak sementara adalah $(2,18)$ dan $(5,144)$.

a. Tentukan $C,b$.  
b. Tulis bentuk garis dengan ordinat $\ln(Y/Y_{\mathrm{ref}})$, dengan $Y_{\mathrm{ref}}$ satu satuan kuantitas.  
c. Prediksi hasil pada jam ketujuh.  
d. Jika pengukuran nyata pada saat itu 600, hitung residu hasil ukur dikurangi prediksi serta besar residu relatif terhadap hasil ukur.

**20. Memeriksa kestabilan parameter dari data tambahan.**

Tekanan dalam satuan tertentu diukur pada ketinggian 0, 2, dan 4 kilometer. Hasilnya berturut-turut 80, 40, dan 18.

Andaikan modelnya $P(h)=P_0e^{-kh}$. Temukan $k$ berdasarkan dua data pertama, prediksi pada empat kilometer, dan residu. Kemudian hitung nilai $k$ terpisah dari dua data terakhir. Apakah ketiga data secara eksak memenuhi satu model dengan konstanta $k$ yang sama?

### Bagian D — bilangan e, batas estimasi, dan laju pertumbuhan

**21. Estimasi bilangan e dari jumlah berhingga.**

Gunakan representasi yang telah diperkenalkan:

```math
e=\sum_{j=0}^{\infty}\frac1{j!}.
```

Hitung $S_5=\sum_{j=0}^5 1/j!$ dengan pecahan eksak. Batasi sisa seri dengan deret geometri: suku pertama yang belum dijumlahkan adalah $1/6!$ dan rasio suku selanjutnya tidak melebihi $1/7$.

Berikan interval numerik yang dijamin memuat $e$ berdasarkan batas tersebut. Jangan membulatkan batas atas ke arah bawah atau batas bawah ke arah atas jika masih mengklaim batas yang dijamin.

**22. Pemajemukan unit dan limit yang belum dibuktikan lengkap.**

Definisikan $E_n=(1+1/n)^n$ untuk $n$ bulat positif. Hitung $E_3$ dan $E_6$ secara eksak, lalu pendekatan desimalnya.

Apakah kenaikan pada dua nilai itu membuktikan bahwa seluruh barisan naik dan berlimit $e$? Jelaskan perbedaan antara pengamatan numerik ini dan bukti limit umum.

**23. Eksponensial melampaui pangkat pada masukan bulat.**

Dengan teorema binomial, buktikan bahwa $(1.1)^n/n^3$ akhirnya melampaui setiap bilangan positif yang ditentukan. Gunakan suku pangkat empat dari pengembangan $(1+0.1)^n$, lalu batasi koefisien binomial untuk $n\ge8$.

**24. Memperluas perbandingan ke masukan real.**

Misalkan $a>1$ dan $m$ bilangan bulat positif. Anggap telah dibuktikan bahwa $a^n/n^m$ akhirnya melebihi setiap batas positif ketika $n$ bilangan bulat positif.

Gunakan $n=\lfloor x\rfloor$ untuk membuktikan pernyataan yang sama bagi masukan real $x$ yang membesar. Kemudian jelaskan bagaimana kesimpulan itu menunjukkan bahwa $a^x$ akhirnya mengatasi besar mutlak setiap polinomial tetap.

## 3. Soal tantangan opsional

**T1. Pangkat dengan basis berubah.**

Untuk $x>0$, sederhanakan logaritma natural dari:

```math
F(x)=\frac{x^{2x}}{(x^x)^{1/2}}.
```

Selesaikan persamaan $F(x)=1$ tanpa menggunakan turunan. Jelaskan mengapa pembatasan $x>0$ penting.

**T2. Perbandingan model bunga secara aljabar.**

Untuk modal positif $P_0$, tingkat per periode $r>0$, dan jumlah periode bulat $n\ge2$, buktikan model majemuk $P_0(1+r)^n$ selalu lebih besar daripada model sederhana $P_0(1+nr)$. Gunakan binomial, bukan tabel desimal.

**T3. Mengestimasi garis dasar yang belum diketahui.**

Suatu besaran mengikuti hipotesis:

```math
Y(t)=B+Aq^t,\qquad 0<q<1,\qquad A\ne0,
```

dengan waktu $t$ diukur sebagai angka satuan jam. Tiga data pada $t=0,1,2$ adalah 20, 14, dan 11.

Tentukan $B,A,q$ tanpa menebak garis dasar. Hitung waktu paruh dari **selisih terhadap garis dasar**, dan prediksi pada jam ketiga. Jelaskan bagaimana satu data tambahan mampu menguji model tetapi tidak membuktikan seluruh perilakunya.

**T4. Penyerapan dan ketidakpastian bentuk saturasi.**

Suatu intensitas relatif $I(d)/I_0$ berkurang secara eksponensial dengan ketebalan $d$ dalam sentimeter. Pengukuran pada ketebalan lima sentimeter memberikan rasio $0.64$.

a. Jika $I(d)=I_0e^{-kd}$, tentukan $k$ dan ketebalan untuk mengurangi intensitas menjadi setengah.  
b. Bandingkan dua kandidat model besaran yang menuju batas $L>0$, yaitu $U(x)=L(1-e^{-x/b})$ dengan $V(x)=Lx/(x+b)$, untuk $x\ge0,b>0$. Keduanya bermula dari nol dan melewati proses saturasi. Bandingkan nilai pada $x=b$ dan jelaskan mengapa kesamaan nilai awal dan batas atas tidak menentukan bentuk model.

## 4. Kunci Bagian A

### 1. Basis dan eksponen

Pangkat rasional dengan akar ganjil dapat didefinisikan pada masukan negatif tertentu. Karena $(-2)^3=-8$, nilai $(-8)^{1/3}=-2$ real.

Akar kuadrat dari bilangan negatif tidak real, maka $(-8)^{1/2}$ bukan nilai real. Sementara $0^{-2}$ akan meminta kebalikan dari $0^2=0$, sehingga tidak terdefinisi.

Basis empat positif, sehingga $4^{\sqrt2}$ mempunyai nilai real positif berdasarkan definisi pangkat real yang telah dikenalkan.

Basis negatif memiliki nilai pada sejumlah eksponen, tetapi gagal pada sejumlah eksponen lain. Karena itu tidak menghasilkan fungsi real pada **seluruh** real dengan hukum eksponensial yang kita gunakan. Basis nol juga gagal pada eksponen negatif dan memerlukan perlakuan khusus pada eksponen nol; ia bukan basis eksponensial umum dalam kontrak bab ini.

### 2. Hukum pangkat

Gunakan hukum penjumlahan eksponen:

```math
a^{3/2}a^{-1/3}=a^{7/6}.
```

Kuadratnya $a^{7/3}$. Kemudian:

```math
\frac{a^{7/3}}{a^{1/3}}=a^{7/3-1/3}=a^2.
```

Pembagian sah karena $a>0$ sehingga $a^{1/3}>0$.

### 3. Monotonisitas

Basis dua lebih besar daripada satu, sehingga fungsi $2^x$ naik tegas. Urutkan eksponen:

```math
-3<-1<1/2<2.
```

Maka urutan hasil adalah $2^{-3}<2^{-1}<2^{1/2}<2^2$.

Untuk basis $1/2$, kita dapat menulis $(1/2)^x=2^{-x}$. Perkalian eksponen dengan $-1$ membalik urutan. Jadi fungsi turun tegas, dan karena $-1<2$,

```math
(1/2)^{-1}>(1/2)^2.
```

Secara numerik kedua nilai itu dua dan seperempat.

### 4. Transformasi grafik

Mulai dari fungsi $3^x$, geser satu ke kanan melalui $3^{x-1}$. Kalikan dengan $-2$ untuk pencerminan terhadap sumbu mendatar dan peregangan vertikal faktor dua. Kemudian geser ke atas lima.

Domain tetap $\mathbb R$. Karena $3^{x-1}$ mempunyai citra $(0,\infty)$, citra hasil adalah $(-\infty,5)$. Perkalian dengan koefisien negatif membalik arah urutan, sehingga $F$ turun tegas.

Ketika $x$ membesar ke kiri tanpa batas, $3^{x-1}$ mendekati nol. Oleh sebab itu asimtot mendatarnya $y=5$ pada ujung kiri. Nilai lima tidak dicapai pada masukan berhingga.

Intersep vertikal:

```math
F(0)=5-\frac23=\frac{13}{3}.
```

Untuk intersep mendatar, selesaikan $5=2\cdot3^{x-1}$. Maka:

```math
x=1+\log_3(5/2).
```

Kedua intersep berada pada domain.

## 5. Kunci Bagian B

### 5. Nilai logaritma dan perubahan basis

Karena $81=3^4$, $(1/9)=3^{-2}$, dan $16=4^2$, ekspresi bernilai:

```math
4-(-2)+2=8.
```

Rumus perubahan basis memberi:

```math
\log_5 12=\frac{\ln12}{\ln5}
=\frac{\log_{10}12}{\log_{10}5}.
```

Kedua penyebut tidak nol, sebab argumen lima positif dan berbeda dari satu. Logaritma dari satu adalah nol, sehingga basis lima yang sah memastikan pembagian logaritmiknya tidak membagi nol.

### 6. Domain logaritma kuadrat

Untuk $\ln(x^2)$, argumen positif apabila $x\ne0$. Domain fungsi pertama adalah $\mathbb R\setminus\{0\}$.

Untuk $2\ln x$, argumen logaritma harus positif, sehingga domainnya $(0,\infty)$. Kedua ekspresi memberikan hasil sama pada domain positif, tetapi tidak sama sebagai fungsi dengan domain alami masing-masing.

Karena $x^2=|x|^2$ dan $|x|>0$ saat $x\ne0$, bentuk yang benar pada domain pertama adalah:

```math
\ln(x^2)=2\ln|x|,\qquad x\ne0.
```

### 7. Ketaksamaan dengan basis kurang dari satu

Domain awal adalah $x-2>0$, yakni $x>2$.

Fungsi $u\mapsto(1/4)^u$ turun tegas, sehingga ketika kedua ruas ketaksamaan dipangkatkan dengan basis itu, urutannya terbalik:

```math
x-2<(1/4)^{-1}=4.
```

Gabungkan dengan domain: $0<x-2<4$. Himpunan solusi $(2,6)$.

Jangan hanya membalik tanda tanpa alasan. Perubahan arah berasal dari monotonisitas fungsi yang diterapkan, bukan karena simbol logaritma itu sendiri.

### 8. Substitusi eksponensial

Letakkan $z=2^x$ sehingga $z>0$ dan $2^{2x}=z^2$. Persamaan menjadi:

```math
z^2-5z+4=(z-1)(z-4)=0.
```

Kedua calon $z=1$ dan $z=4$ positif. Maka:

```math
2^x=1\ \Longrightarrow\ x=0,
\qquad
2^x=4\ \Longrightarrow\ x=2.
```

Keduanya memenuhi persamaan semula, karena nilai $z$ masing-masing merupakan akar dan setiap eksponen sah.

### 9. Domain dan akar terlarang

Domain menuntut $x-1>0$ dan $x+2>0$. Jadi $x>1$.

Dalam domain itu, hukum penjumlahan logaritma memberi:

```math
\log_3\bigl((x-1)(x+2)\bigr)=\log_3 18.
```

Karena logaritma basis tiga injektif, argumennya sama:

```math
\begin{aligned}
(x-1)(x+2)&=18,\\
x^2+x-20&=0,\\
(x-4)(x+5)&=0.
\end{aligned}
```

Calon empat memenuhi domain; calon negatif lima gagal karena kedua argumen logaritma awal tidak positif.

Untuk $x=4$, hasil kali argumen adalah $3\cdot6=18$, sehingga solusi sah. Jadi himpunan solusi adalah $\{4\}$.

### 10. Logaritma selisih

Domain awal $x+1>0$ dan $x-2>0$, yaitu $x>2$. Gabungkan:

```math
\log_3\frac{x+1}{x-2}=1.
```

Ubah ke bentuk eksponensial:

```math
\begin{aligned}
\frac{x+1}{x-2}&=3,\\
x+1&=3x-6,\\
x&=7/2.
\end{aligned}
```

Masukan $7/2>2$ sah. Argumen pembilang $9/2$, penyebut $3/2$, dan rasionya tiga, sehingga persamaan awal terpenuhi.

### 11. Fungsi invers

Domain $F$ seluruh real. Karena $e^{3x}>0$ dan ambil seluruh nilai positif, citra $F$ adalah $(4,\infty)$. Fungsi naik tegas.

Dengan $y=4+2e^{3x}$, selesaikan:

```math
\begin{aligned}
(y-4)/2&=e^{3x},\\
x&=\frac13\ln\frac{y-4}2.
\end{aligned}
```

Jadi:

```math
F^{-1}(y)=\frac13\ln\frac{y-4}2,\qquad y>4.
```

Domain invers $(4,\infty)$ dan citranya seluruh real.

Untuk $x\in\mathbb R$:

```math
F^{-1}(F(x))=\frac13\ln(e^{3x})=x.
```

Untuk $y>4$:

```math
F(F^{-1}(y))
=4+2e^{\ln((y-4)/2)}
=4+(y-4)=y.
```

Kedua komposisi sah justru karena domain dan citra telah ditentukan.

## 6. Kunci Bagian C

### 12. Pertumbuhan diskret

Jika indeks $n$ menghitung jumlah selang dua jam, model diskretnya:

```math
B_n=120(1.5)^n,\qquad n=0,1,2,\ldots.
```

Enam jam berarti tiga selang. Maka $B_3=120(1.5)^3=405$ unit biomassa.

Jika dipilih model kontinu, bentuknya:

```math
B(t)=120(1.5)^{t/(2\,\mathrm{jam})},\qquad t\ge0.
```

Eksponen adalah rasio waktu dengan waktu, sehingga tak berdimensi. Rumus kontinu konsisten dengan data diskret, tetapi informasi bahwa biomassa meningkat dengan faktor tetap setiap dua jam tidak menentukan secara otomatis perilaku di antara waktu pengamatan tersebut. Perluasan eksponensial kontinu merupakan pilihan model tambahan.

### 13. Sederhana dan majemuk

Model sederhana menambahkan 80 satuan uang setiap tahun pada modal awal:

```math
S=1000(1+3\cdot0.08)=1240.
```

Dalam model majemuk tahunan, tingkat 8 persen dikenakan pada saldo terbaru. Maka:

```math
M_1=1000(1.08)^3=1259.712.
```

Untuk majemuk enam bulanan pada tingkat nominal yang sama, tingkat per periode $0.08/2=0.04$, dan jumlah periode enam.

```math
M_2=1000(1.04)^6\approx1265.32.
```

Urutan nilai dalam ketiga model ini adalah $1240<1259.712<1265.32$. Kesimpulan berlaku di bawah asumsi tingkat nominal dan aturan pemajemukan yang telah ditetapkan; bentuk lain dari kontrak atau biaya dapat mengubah hasil.

### 14. Model bulanan dan kontinu

Tingkat nominal enam persen per tahun, sehingga tingkat per bulan $0.06/12=0.005$ dan jumlah periode empat kali dua belas sama dengan 48.

```math
M=500(1.005)^{48}\approx635.24.
```

Pada model kontinu, laju $r=0.06\,\mathrm{tahun}^{-1}$ dan waktu empat tahun:

```math
M_{\mathrm{kontinu}}=500e^{rt}
=500e^{0.24}\approx635.62.
```

Hasil kali $rt$ tidak berdimensi. Kedua model berbeda: pada majemuk bulanan pembaruan nilai terjadi pada periode berhingga; bentuk kontinu adalah model yang berkaitan dengan limit pemajemukan semakin sering.

### 15. Waktu paruh dan konstanta peluruhan

Setelah 18 jam, telah berlalu tiga waktu paruh:

```math
Q(18\,\mathrm{jam})=80\cdot2^{-3}=10.
```

Untuk memperoleh lima dari 80, rasio hasil terhadap awal adalah $1/16=2^{-4}$. Maka perlu empat waktu paruh, yaitu 24 jam.

Dari identitas $2^{-t/(6\,\mathrm{jam})}=\exp(-(\ln2)t/(6\,\mathrm{jam}))$ diperoleh:

```math
k=\frac{\ln2}{6\,\mathrm{jam}}
\approx0.1155\,\mathrm{jam}^{-1}.
```

Konstanta $k$ bukan jumlah yang hilang setiap jam, melainkan parameter laju relatif pada model eksponensial.

### 16. Konstanta waktu

Saat $t=\tau$, fraksi tersisa:

```math
\frac{A(\tau)}{A_0}=e^{-1}\approx0.3679.
```

Untuk waktu paruh, pecahan yang tersisa $1/2$:

```math
e^{-t/\tau}=\frac12
\quad\Longrightarrow\quad
t=\tau\ln2=5\ln2\,\mathrm{menit}
\approx3.47\,\mathrm{menit}.
```

Untuk satu persen, rasio tersisa $0.01=1/100$, sehingga:

```math
t=\tau\ln100=5\ln100\,\mathrm{menit}
\approx23.03\,\mathrm{menit}.
```

Konstanta waktu dan waktu paruh bukan besaran yang sama. Waktu paruh lebih pendek karena $\ln2<1$.

### 17. Suhu terhadap garis dasar

Kelebihan suhu awal adalah $85-25=60$ derajat Celsius. Setelah sepuluh menit kelebihannya $55-25=30$, berarti setengah nilai awal.

Model yang sesuai dengan asumsi peluruhan eksponensial itu:

```math
T(t)=25+60\cdot2^{-t/(10\,\mathrm{menit})}.
```

Pada 20 menit, kelebihan suhu menjadi $60/4=15$, sehingga suhu $25+15=40$ derajat Celsius.

Untuk setiap waktu berhingga, faktor eksponensial tetap positif. Karena itu $T(t)>25$ untuk semua $t$ berhingga dalam model. Suhu lingkungan merupakan nilai yang didekati, tidak dicapai tepat oleh model pada waktu berhingga.

Model mengharuskan lingkungan dan parameter peluruhan tetap sesuai asumsi. Ini bukan klaim bahwa benda nyata tidak pernah mengalami kondisi setimbang dalam pengukuran dengan resolusi terbatas.

### 18. Saturasi

Pada nol detik:

```math
S(0)=12(1-1)=0.
```

Pada empat detik:

```math
S(4\,\mathrm{s})=12(1-e^{-1})
\approx7.585.
```

Untuk mencapai sembilan, selesaikan:

```math
9=12(1-e^{-t/(4\,\mathrm{s})}).
```

Maka $e^{-t/(4\,\mathrm{s})}=1/4$. Ambil logaritma natural dan peroleh:

```math
t=4\ln4\,\mathrm{s}\approx5.55\,\mathrm{s}.
```

Pada $t\ge0$, nilai $e^{-t/(4\,\mathrm{s})}$ berada di $(0,1]$. Akibatnya citra model adalah $[0,12)$. Untuk menunjukkan semua nilai antara itu benar-benar dicapai, setiap $S$ pada rentang tersebut menghasilkan satu waktu nonnegatif dari $t=-4\,\mathrm{s}\ln(1-S/12)$.

Dua belas merupakan nilai batas saat waktu membesar tanpa batas, bukan nilai yang model capai tepat pada waktu berhingga.

### 19. Kalibrasi dua data

Dari dua persamaan $Cb^2=18$ dan $Cb^5=144$, bagi yang kedua dengan yang pertama. Karena kedua hasil positif, pembagian sah.

```math
b^3=\frac{144}{18}=8.
```

Basis positif, sehingga $b=2$. Dari $Cb^2=18$, diperoleh $C=18/4=4.5$ satuan hasil.

Model $Y(t)=4.5\cdot2^t$ dalam satuan kuantitas yang dinyatakan. Dengan nilai rujukan $Y_{\mathrm{ref}}$ sebesar satu satuan, bentuk garis logaritmik:

```math
\ln(Y/Y_{\mathrm{ref}})=\ln4.5+t\ln2.
```

Kemiringan log adalah $\ln2$ per kenaikan satu angka waktu (satu jam). Argumen logaritma adalah rasio tak berdimensi. Jika ordinat menggunakan logaritma desimal, bentuk garisnya $\log_{10}(Y/Y_{\mathrm{ref}})=\log_{10}4.5+t\log_{10}2$; kemiringan numerik berubah sesuai basis, tetapi prediksi asli tetap sama.

Pada jam ketujuh, prediksi $4.5\cdot128=576$ satuan hasil. Residu hasil ukur dikurangi prediksi ialah $600-576=24$ satuan hasil.

Besar residu relatif terhadap hasil ukur adalah $24/600=0.04$ atau empat persen. Ini menunjukkan satu data pengujian tidak persis sesuai dengan model; bukan bukti tunggal mengenai penyebabnya.

### 20. Memeriksa konstanta k

Data pada ketinggian nol memberi $P_0=80$. Dari data kedua, kita memperoleh:

```math
\begin{aligned}
40/80&=e^{-k(2\,\mathrm{km})},\\
k&=\frac{\ln2}{2\,\mathrm{km}}.
\end{aligned}
```

Model memprediksi tekanan pada empat kilometer sebesar $80(1/2)^2=20$ satuan tekanan. Hasil ukur adalah 18. Residunya $18-20=-2$.

Dari pasangan data terakhir, rasio penurunan dalam dua kilometer adalah $18/40=0.45$. Maka:

```math
k_{23}=-\frac{\ln0.45}{2\,\mathrm{km}}
\approx0.3993\,\mathrm{km}^{-1}.
```

Nilai berdasarkan dua data pertama sekitar $0.3466\,\mathrm{km}^{-1}$. Keduanya berbeda. Jadi ketiga data tidak tepat berada pada satu model eksponensial berparameter konstan. Mereka masih mungkin mendukung suatu model pendekatan dalam batas galat yang perlu dinilai terpisah.

## 7. Kunci Bagian D

### 21. Estimasi e melalui batas sisa

Hitung jumlah berhingga:

```math
S_5=1+1+\frac12+\frac16+\frac1{24}+\frac1{120}
=\frac{163}{60}.
```

Sisa positif. Suku pertama yang belum dihitung adalah $1/720$, dan rasio setiap suku berikutnya terhadap suku sebelumnya paling tinggi $1/7$.

Deret sisa dibatasi oleh deret geometri:

```math
0<e-S_5\le\frac{1/720}{1-1/7}
=\frac7{4320}.
```

Maka:

```math
\frac{163}{60}<e\le\frac{163}{60}+\frac7{4320}
=\frac{11743}{4320}.
```

Batas bawah sekitar $2.716666\ldots$ dan batas atas sekitar $2.718287\ldots$. Dengan pembulatan ke luar, misalnya:

```math
2.71666<e<2.71829.
```

Batas tersebut diperoleh dari deret geometri, bukan dari anggapan bahwa desimal pada kalkulator pasti tepat. Representasi seri $e$ sudah digunakan sebagai hasil yang diperkenalkan; pembuktian kesamaan dengan limit pemajemukan tetap merupakan tugas bab limit.

### 22. Dua nilai pemajemukan

Untuk $n=3$:

```math
E_3=(4/3)^3=64/27\approx2.37037.
```

Untuk $n=6$:

```math
E_6=(7/6)^6=\frac{117649}{46656}
\approx2.52163.
```

Kedua nilai menunjukkan $E_6>E_3$, tetapi ini hanya perbandingan dua anggota barisan. Monotonisitas berarti setiap pasangan anggota bertetangga sesuai arah yang ditentukan; satu perbandingan tidak membuktikan syarat universal tersebut.

Keberadaan dan nilai limit juga membutuhkan argumen yang menjamin seluruh anggota pada indeks cukup besar mendekati satu nilai. Pembuktian formal itu akan dipelajari pada checkpoint limit.

### 23. Dominasi pada bilangan bulat

Dengan teorema binomial, semua suku pengembangan $(1+0.1)^n$ positif. Maka untuk $n\ge8$:

```math
(1.1)^n\ge\binom n4(0.1)^4.
```

Koefisien binomial adalah:

```math
\binom n4=\frac{n(n-1)(n-2)(n-3)}{24}.
```

Jika $n\ge8$, setiap faktor pembilang sedikitnya $n/2$. Maka:

```math
\binom n4\ge\frac{n^4}{16\cdot24}.
```

Bagi dengan $n^3>0$:

```math
\frac{(1.1)^n}{n^3}\ge
\frac{(0.1)^4}{384}n=\frac{n}{3840000}.
```

Bagi setiap $M>0$, pilih bilangan bulat $n>\max\{8,3840000M\}$. Rasio lalu lebih besar dari $M$. Jadi rasio akhirnya melampaui setiap batas positif.

Ambang tersebut konservatif; kita tidak mengklaim eksponensial baru mulai melampaui kubik persis pada indeks itu.

### 24. Dari bilangan bulat ke real

Sebagai pengingat alasan untuk klaim bilangan bulat, tulis $a=1+r$ dengan $r>0$. Pada $n\ge2(m+1)$, suku berindeks $m+1$ dalam teorema binomial memberi $a^n\ge r^{m+1}(n/2)^{m+1}/(m+1)!$. Setelah membagi dengan $n^m$, batas bawahnya konstanta positif kali $n$. Jadi klaim awal memang dapat dibuktikan tanpa turunan.

Untuk $x\ge2$, letakkan $n=\lfloor x\rfloor$. Maka $n\le x<n+1\le2n$ dan $n\ge1$.

Karena $a>1$:

```math
a^x\ge a^n,\qquad x^m\le(2n)^m.
```

Dengan demikian:

```math
\frac{a^x}{x^m}\ge\frac1{2^m}\frac{a^n}{n^m}.
```

Bagi setiap batas positif $M$, pilih $n$ cukup besar sehingga rasio bulat melebihi $2^mM$. Untuk semua $x$ dengan bagian bulatnya cukup besar, rasio real melebihi $M$. Ini membuktikan klaim pada masukan real.

Jika $P$ polinomial derajat $m\ge1$ dan $C$ jumlah nilai mutlak semua koefisiennya, maka untuk $x\ge1$ berlaku $|P(x)|\le Cx^m$. Jika $C=0$, polinomial nol dan kesimpulannya langsung. Jika $C>0$, batas yang telah dibuktikan membuat $a^x>Cx^m\ge|P(x)|$ untuk semua $x$ cukup besar.

Untuk polinomial konstan, hasil juga berlaku karena $a^x$ membesar tanpa batas. Dengan demikian basis eksponensial lebih dari satu akhirnya melampaui besar mutlak setiap polinomial tetap. Ini klaim pertumbuhan ujung positif, bukan klaim bahwa eksponensial lebih besar pada setiap masukan.

## 8. Pembahasan tantangan opsional

### T1. Basis berubah

Karena $x>0$, semua pangkat yang digunakan bernilai positif dan hukum eksponen berlaku. Sederhanakan:

```math
F(x)=x^{2x-x/2}=x^{3x/2}.
```

Maka:

```math
\ln F(x)=\frac{3x}{2}\ln x.
```

Jika $F(x)=1$, logaritma natural kedua ruas memberi $(3x/2)\ln x=0$. Pada domain, $3x/2>0$, sehingga $\ln x=0$ dan $x=1$.

Substitusi memberi $F(1)=1$, sehingga solusi sah. Pembatasan $x>0$ penting karena kita memakai pangkat real dengan basis positif, pembatalan faktor positif, dan logaritma natural yang hanya terdefinisi pada argumen positif.

### T2. Perbandingan majemuk dan sederhana

Dengan teorema binomial:

```math
(1+r)^n=1+nr+\binom n2r^2+\cdots+r^n.
```

Untuk $r>0$ dan $n\ge2$, semua suku tambahan setelah $1+nr$ positif, dan sekurang-kurangnya suku $\binom n2r^2$ ada. Maka:

```math
(1+r)^n>1+nr.
```

Kalikan dengan $P_0>0$ sehingga arah ketaksamaan tetap:

```math
P_0(1+r)^n>P_0(1+nr).
```

Bukti berlaku untuk model dengan tingkat dan periode yang sama. Jika $n=1$, kedua model justru sama; jika $r=0$, keduanya sama untuk semua periode. Kondisi tegas pada soal memastikan ada suku tambahan yang positif.

### T3. Garis dasar yang belum diketahui

Pada waktu nol, satu, dua:

```math
B+A=20,\qquad B+Aq=14,\qquad B+Aq^2=11.
```

Selisih dua persamaan berturut-turut memberi:

```math
A(q-1)=-6,\qquad Aq(q-1)=-3.
```

Karena selisih pertama bukan nol, bagi kedua selisih tersebut. Kita memperoleh $q=(-3)/(-6)=1/2$.

Lalu $A(1/2-1)=-6$, sehingga $A=12$. Dari $B+A=20$ diperoleh $B=8$.

Modelnya $Y(t)=8+12(1/2)^t$; waktu paruh selisih $Y(t)-8$ adalah satu jam. Prediksi pada jam ketiga adalah $8+12/8=9.5$ satuan hasil.

Perhatikan bahwa angka delapan adalah garis dasar yang didekati. Membagi langsung hasil 20 menjadi separuh tidak sesuai dengan makna paruh dalam model yang memiliki garis dasar bukan nol.

Jika pengukuran jam ketiga bukan 9.5 secara eksak, setidaknya salah satu dari asumsi model atau ketepatan ukur perlu ditinjau. Jika hasilnya cocok, kecocokan empat data memperkuat dukungan untuk model tetapi tidak menjamin seluruh waktu mengikuti rumus.

### T4. Penyerapan dan saturasi

a. Pada ketebalan lima sentimeter, model memberikan:

```math
e^{-k(5\,\mathrm{cm})}=0.64.
```

Maka konstanta penyerapan:

```math
k=-\frac{\ln0.64}{5\,\mathrm{cm}}
\approx0.08926\,\mathrm{cm}^{-1}.
```

Untuk intensitas setengah, $e^{-kd}=1/2$, sehingga:

```math
d=\frac{\ln2}{k}\approx7.77\,\mathrm{cm}.
```

Rasio intensitas merupakan besaran tanpa satuan, dan hasil kali $kd$ juga tanpa satuan.

b. Kedua model mempunyai hasil nol ketika $x=0$. Ketika $x$ membesar, $e^{-x/b}$ mendekati nol dan $x/(x+b)=1-b/(x+b)$ mendekati satu. Keduanya menuju $L$.

Pada $x=b$:

```math
U(b)=L(1-e^{-1})\approx0.6321L,\qquad
V(b)=\frac L2=0.5L.
```

Nilainya berbeda. Karena $L>0$, perbedaan itu tidak hilang. Kedua model memiliki titik awal dan batas yang sama, tetapi perilaku sebelum saturasi berbeda. Kita memerlukan data tambahan atau teori yang menjelaskan hubungan fisiknya untuk memilih model. Parameter $b$ harus memiliki satuan yang sama dengan $x$ agar $x/b$ tak berdimensi dan agar $x+b$ merupakan penjumlahan besaran sejenis.

## 9. Penilaian dan rencana pemulihan

Setiap soal utama diberi nilai 0–4. Berikan satu poin untuk masing-masing unsur yang terpenuhi:

- Menyebut syarat domain, satuan, atau asumsi yang tepat.
- Memilih metode yang sesuai (hukum pangkat, logaritma, kalibrasi, batas binomial, atau metode lain yang sah).
- Menghasilkan perhitungan atau kesimpulan yang benar.
- Memeriksa solusi, menjelaskan arti hasil, atau menunjukkan argumen umum ketika diminta.

Untuk soal pembuktian, bagian metode dan perhitungan dapat berupa pemilihan identitas yang tepat dan rangkaian ketaksamaan yang sah. Kesimpulan tanpa argumen belum mendapat nilai penuh.

Target penguasaan adalah $77/96$ (sekitar 80 persen). Gunakan juga pemeriksaan kelompok berikut agar skor tinggi pada satu keterampilan tidak menyembunyikan kesulitan di keterampilan lain.

| Soal | Fokus keterampilan | Target kelompok |
| --- | --- | --- |
| 1–4 | Basis, hukum pangkat, perubahan grafik | 12/16 |
| 5–11 | Logaritma, domain, persamaan, invers | 21/28 |
| 12–20 | Pertumbuhan/peluruhan, kalibrasi dan diagnosis model | 27/36 |
| 21–24 | Estimasi e dan pembuktian pertumbuhan | 12/16 |

Jika kelompok pertama atau kedua belum mencapai target, ulangi definisi pangkat real dan logaritma, khususnya pemilihan basis dan pembatasan argumen. Jika kelompok model masih lemah, periksa kembali perbedaan faktor per periode, konstanta waktu, waktu paruh, garis dasar, serta residu.

Jika kelompok terakhir belum mencapai target, ulangi jumlah parsial seri, pembuktian batas sisa, serta teorema binomial. Jangan mengganti bukti yang menyebut semua indeks dengan beberapa contoh numerik.

Meskipun skor total memenuhi target, perbaiki kesalahan berikut sebelum melanjutkan:

- Mengambil logaritma dari bilangan negatif atau nol tanpa definisi yang sah.
- Memperlakukan nilai $e$ hasil pembulatan sebagai nilai eksak.
- Menyamakan penurunan suhu terhadap garis dasar dengan separuh suhu absolut.
- Membagi satuan waktu secara salah, atau meletakkan besaran berdimensi di dalam eksponen.
- Mengklaim model benar untuk seluruh data hanya karena cocok pada dua titik.
- Menganggap eksponensial mengalahkan polinomial pada setiap masukan, tanpa membatasi klaim pada masukan yang cukup besar.

Empat tantangan dapat dikerjakan untuk melatih transfer konsep. Kesulitan pada tantangan bukan alasan untuk menahan langkah berikutnya jika seluruh standar utama telah dipenuhi.

## 10. Atribusi dan batas evaluasi

Paket evaluasi ini disusun secara orisinal untuk Math-Machine. Pemilihan nilai numerik, bentuk soal, pembuktian, dan kunci dibuat untuk melatih konsep PC06.01–08 tanpa menyalin soal sumber secara lengkap.

- **R1:** Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971. §§13.4–13.5 hlm. cetak 333–343 (PDF 349–359) dibaca langsung. Dasar hukum pangkat real, basis, eksponensial, pertumbuhan/peluruhan, logaritma dan estimasi parameter menjadi sumber konsep untuk soal 1–20.
- **R3:** Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi perluasan 1998. Bab XIV hlm. cetak 150–174 (PDF 157–181) dibaca langsung. Sumber membahas bunga sederhana dan majemuk, pendekatan bilangan $e$, hubungan logaritma, model pertumbuhan dan peluruhan, konstanta waktu, penyerapan, saturasi dan data eksperimen. Bagian terkait diferensiasi dan optimasi yang membutuhkan turunan tidak dijadikan syarat evaluasi sekarang. Penggunaan satuan relatif dan residu pada soal merupakan sintesis pedagogis.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. VI §2–3 hlm. cetak 289–310 (PDF 314–335), sebelumnya telah dibaca melalui OCR dan inspeksi visual. Gagasan deret serta perkiraan $e$, perbedaan data berhingga dari limit, dan perbandingan pertumbuhan menjadi dasar soal 21–24.
- **R4:** Michael Spivak, *Calculus*, edisi keempat, 2008. Bab 3 hlm. 42–45, Bab 4 hlm. 60–65, dan fondasi fungsi/invers yang telah dibahas pada Precalculus menjadi rujukan tambahan bagi domain, komposisi, ketaksamaan dan pembacaan grafik. Hasil perbandingan pertumbuhan pada evaluasi ini diturunkan melalui teorema binomial tanpa turunan.

Paket ini tidak membuktikan konstruksi penuh pangkat real, kesetaraan definisi limit dan deret $e$, atau teorema turunan eksponensial dan logaritma. Bagian tersebut tetap ada pada checkpoint limit dan kalkulus yang relevan. Evaluasi ini menguji pemakaian hasil yang tersedia saat ini beserta syarat serta batasnya.
