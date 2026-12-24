# Bab 12.1 B — Eksponensial, logaritma dan pemodelan perubahan

**Sumber:** R1 Bab 13 §§4–5 hlm. 333–343; hlm. 344 kosong, hingga Bab 14. Tujuan bab ini ialah memahami pangkat real dengan basis positif, logaritma sebagai fungsi invers, perubahan basis, grafik, dan model pertumbuhan atau peluruhan. Kita selalu menjaga syarat domain, satuan, dan asumsi model.

## 1. Dari pangkat rasional ke eksponen real

| Istilah | Etimologi | Arti |
|---|---|---|
| Eksponen | Latin *exponere*, menaruh ke luar atau menyatakan. | Bilangan \(x\) pada \(a^x\) yang menentukan pangkat. |
| Basis | Yunani *basis*, alas atau tumpuan. | Bilangan yang dipangkatkan; untuk eksponensial real pada seluruh real, pilih \(a>0\). |
| Eksponensial | Dari eksponen. | Fungsi \(x\mapsto a^x\) dengan basis tetap dan masukan berada pada eksponen. |
| Logaritma | Yunani *logos*, rasio atau perhitungan, dan *arithmos*, bilangan. | Eksponen yang diperlukan agar suatu basis menghasilkan bilangan tertentu. |
| Monoton | Yunani *monos*, satu, dan *tonos*, nada atau tegangan. | Fungsi yang selalu bergerak ke satu arah (menaik atau menurun) pada suatu interval. |
| Waktu paruh | Inggris *half-life*. | Lama interval yang membuat jumlah tinggal separuh dalam model peluruhan berasio tetap. |
| Parameter | Yunani *para* dan *metron*, ukuran. | Konstanta yang memilih satu anggota keluarga fungsi, bukan selalu masukan bebas. |

Untuk \(a>0\) dan bilangan rasional \(x=m/n\) dengan \(n>0\), Bab 2.3 D mendefinisikan

$$
a^{m/n}=(\sqrt[n]{a})^m.
$$

Akar yang dipakai positif. Jika \(m<0\), gunakan kebalikan pangkat positif. Definisi ini belum menjelaskan pangkat irasional, sebab bilangan seperti \(\pi\) tidak bisa ditulis tepat sebagai \(m/n\).

R1 **mengasumsikan keberadaan** perluasan \(a^x\) ke semua eksponen real, dengan sifat EXP1–4. Buku itu belum membuktikan perluasan melalui kelengkapan bilangan real. Kita mengikuti status tersebut. Pembuktian lebih lanjut memerlukan limit, deret atau integral dan akan berkembang di Precalculus serta Calculus.

Jangan menganggap pemotongan desimal \(\pi\) sebagai definisi yang sudah lengkap tanpa membuktikan bahwa limitnya ada dan tidak bergantung pada cara pendekatan.

Sifat yang diasumsikan untuk \(a,b>0\), dan \(x,y\in\mathbb R\):

$$
a^{x+y}=a^xa^y
$$

$$
(a^x)^y=a^{xy}
$$

$$
(ab)^x=a^xb^x
$$

$$
a>1,\ x<y\ \Longrightarrow\ a^x<a^y.
$$

Nilai \(a^x\) positif dalam perluasan ini. Dari \(a^0=(a^0)^2\) dan \(a^0\ne0\), diperoleh \(a^0=1\). Kemudian

$$
a^xa^{-x}=a^0=1
$$

$$
a^{-x}=\frac1{a^x},\qquad
\frac{a^x}{a^y}=a^{x-y}.
$$

**Arah perubahan fungsi.** Jika \(a>1\), semakin besar \(x\), semakin besar \(a^x\). Untuk \(x>0\), nilainya lebih dari 1; untuk \(x<0\), nilainya berada di antara 0 dan 1.

Jika \(0<a<1\), tetapkan \(b=1/a>1\). Sifat pangkat memberi \(a^x=b^{-x}\). Karena \(x<y\) berarti \(-x> -y\), maka \(a^x>a^y\). Fungsi sekarang menurun ketat. Jika \(a=1\), sifat perkalian dan kepositifan menunjukkan \(1^x=1\); fungsi konstan.

Basis nol tidak dapat digunakan untuk semua eksponen real karena pangkat negatifnya tidak terdefinisi. Basis negatif juga tidak menghasilkan bilangan real untuk sembarang pangkat rasional dan irasional.

**Grafik.** Domain fungsi eksponensial adalah seluruh real. Untuk \(a\ne1\), jangkauan \((0,\infty)\) diasumsikan seperti R1 §5. Grafik memotong sumbu \(y\) di 1 dan tidak memotong sumbu \(x\).

Jika \(a>1\), tulis \(a=1+\delta\) dengan \(\delta>0\). Untuk bilangan bulat \(n\ge0\), pengembangan binomial atau induksi memberi

$$
a^n=(1+\delta)^n\ge1+n\delta.
$$

Jadi \(a^n\) tumbuh tanpa batas. Kebalikannya \(a^{-n}\) mendekati nol. Karena monoton, batas ini berlaku juga untuk eksponen real di antara bilangan bulat. Asimtot horizontalnya \(y=0\) pada \(x\to-\infty\). Untuk \(0<a<1\), arah sebaliknya: grafik mendekati nol pada \(x\to+\infty\). Kontinuitas merupakan bagian perluasan yang belum dibuktikan, bukan kesimpulan dari tabel sampel.

Contoh nilai fungsi basis 3:

| \(x\) | \(3^x\) | \((1/3)^x\) |
|---:|---:|---:|
| −2 | \(1/9\) | \(9\) |
| −1 | \(1/3\) | \(3\) |
| −1/2 | \(1/\sqrt3\) | \(\sqrt3\) |
| 0 | 1 | 1 |
| 1/2 | \(\sqrt3\) | \(1/\sqrt3\) |
| 1 | 3 | \(1/3\) |
| 2 | 9 | \(1/9\) |

Karena \((1/3)^x=3^{-x}\), kedua grafik saling merupakan refleksi terhadap sumbu \(y\).

Jika \(1<a<b\), untuk \(x>0\) berlaku \(b^x>a^x\), sebab \((b/a)^x>1\). Untuk \(x<0\) urutannya berbalik; pada \(x=0\) keduanya sama. Ini perbandingan ketinggian grafik, bukan klaim kemiringan turunannya pada setiap titik. Turunan dibahas di kalkulus.

Bentuk \(C a^{kx}\) dengan \(C>0\) memiliki titik potong sumbu \(y\) sebesar \(C\). Jika \(a>1\), \(k>0\) memberi pertumbuhan, \(k<0\) peluruhan, dan \(k=0\) konstanta. Jika \(a<1\), arah berubah. Untuk konsistensi, banyak model memakai basis lebih dari satu dan memilih tanda \(k\) sesuai arah perubahan.

![Grafik eksponensial dan logaritma invers](assets/exp-log-graphs.svg)

## 2. Model exponential: unit waktu dan konstanta

Misalkan jumlah \(P(t)\) dikali rasio tetap \(r>0\) setiap interval \(\tau>0\).

$$
P(t+\tau)=rP(t).
$$

Untuk waktu yang merupakan kelipatan bulat interval, perkalian berulang memberi \(P(n\tau)=P(0)r^n\). Kita dapat **memilih** model waktu kontinu:

$$
P(t)=Cr^{t/\tau},\qquad C=P(0).
$$

Perluasan ke waktu real adalah asumsi tambahan, bukan kesimpulan otomatis dari pengamatan diskret. Jumlah benda yang sebenarnya bulat dapat didekati sebagai tren atau nilai harapan, bukan berarti ada bagian pecahan dari satu organisme.

**Contoh jumlah berlipat ganda.** Jumlah awal 75 dan berlipat dua setiap 4 hari.

$$
P(t)=75\cdot2^{t/4}.
$$

| \(t\) (hari) | Nilai model |
|---:|---:|
| 0 | 75 |
| 4 | 150 |
| 8 | 300 |
| 12 | 600 |

Pada hari kedua, model memberi \(75\sqrt2\), bukan hitungan benda bulat yang pasti.

Jika jumlah awal 20.000 berlipat tiga setiap 30 tahun, model \(20.000\cdot3^{t/30}\) memberi 180.000 setelah 60 tahun dan 540.000 setelah 90 tahun.

Jika jumlah awal 2.000 berlipat dua setiap 5 menit, model \(2000\cdot2^{t/5}\) memberi 32.000 setelah 20 menit. Eksponen \(t/\tau\) tidak bersatuan. Bila \(t\) dalam menit dan \(\tau\) dalam jam, samakan satuannya dulu.

**Contoh peluruhan.** Jika \(A(t)=48\cdot2^{-t/6}\) dengan \(t\) tahun, maka

$$
A(6)=24,\qquad A(12)=12.
$$

Secara aljabar \(A(-6)=96\), tetapi waktu negatif dapat berada di luar domain model fisik \(t\ge0\).

R1 §13.4 membahas model peluruhan. Kita mempelajarinya sebagai perhitungan abstrak, bukan petunjuk mengenai penanganan suatu bahan. Pada hlm. 337 latihan 4, data awal tertulis 4 g tetapi koefisien rumus 5. Keduanya tidak dapat sekaligus benar: \(f(t)=5a^{-3t}\) memberi \(f(0)=5\). Jika yang dimaksud jumlah awal 4, koefisien harus 4. Nyatakan data mana yang diasumsikan saat menjawab.

Jika \(f(t)=3\cdot16^t\), dengan waktu dalam jam, maka

$$
f(1/4)=6,\qquad f(1/2)=12,\qquad f(1)=48.
$$

Seperempat jam berbeda dari lima jam. Selalu baca satuannya.

Pada model \(A(t)=80\cdot2^{-0.01t}\), dengan \(t\) tahun, \(A(100)=40\), \(A(500)=80/32=2.5\) dan \(A(1000)=80/1024\). Nilai sangat kecil bukan nol. Untuk \(C>0\), tidak ada waktu berhingga yang membuat \(Ce^{-kt}=0\).

Jika \(C>0,a>1\), data menurun memerlukan \(k<0\) dalam \(Ca^{kt}\). Jika seseorang memakai \(k>0\) untuk peluruhan, periksa tanda dan bentuk eksponennya.

Sumber membahas perubahan yang lajunya sebanding dengan jumlah saat ini. Penyelesaian persamaan diferensialnya dibahas nanti. Di sini kita mengasumsikan model eksponensial dan menentukan parameter melalui aljabar.

## 3. Logaritma sebagai inverse dengan domain tegas

Logaritma adalah **fungsi invers** dari eksponensial dengan basis yang sama. Pilih \(a>0\) dan \(a\ne1\). Jika \(y>0\), definisikan:

$$
x=\log_a y\quad\Longleftrightarrow\quad a^x=y.
$$

Keberadaan invers untuk semua \(y>0\) mengikuti asumsi jangkauan eksponensial dalam R1. Keunikan eksponen mengikuti sifat monoton ketat.

Logaritma real tidak didefinisikan pada \(y\le0\), atau jika basis nol, negatif, atau satu. Basis satu selalu menghasilkan satu, sehingga tidak bisa dibalik secara tunggal.

Contoh:

$$
\log_2 32=5,\qquad \log_3(1/27)=-3
$$

$$
\log_5\sqrt5=\frac12,\quad
\log_{1/2}8=-3,\quad
\log_{1/2}(1/8)=3.
$$

Selalu baca hasil logaritma sebagai pangkat yang membuat basis menghasilkan argumen. Karena \(a^0=1,a^1=a\),

$$
\log_a1=0,\qquad \log_a a=1.
$$

Identitas invers:

$$
a^{\log_a y}=y\quad(y>0)
$$

$$
\log_a(a^x)=x\quad(x\in\mathbb R).
$$

Fungsi \(\log_a(ax)\) tidak sama dengan \(x\); \(ax\) adalah hasil kali dan bukan pangkat \(a^x\).

**Grafik logaritma.** Tukarkan koordinat \(x,y\) pada grafik eksponensial; hasilnya refleksi terhadap garis \(y=x\). Domain logaritma \((0,\infty)\), jangkauan seluruh real, dan grafik melalui \((1,0),(a,1),(1/a,-1)\). Asimtot vertikalnya \(x=0\). Grafik tidak pernah memotong sumbu \(y\).

Jika \(a>1\), grafik meningkat; jika \(0<a<1\), grafik menurun. Basis 3 memberi masukan \(1/9,1/3,1,3,9\) dengan nilai berturut-turut −2,−1,0,1,2. Saat masukan mendekati nol dari kanan, nilai turun tanpa batas untuk \(a>1\), dan naik tanpa batas untuk \(a<1\).

**Hukum perkalian logaritma.** Misalkan \(x,y>0\). Ambil \(u=\log_a x\) dan \(v=\log_a y\); berarti \(x=a^u\) dan \(y=a^v\).

$$
xy=a^ua^v=a^{u+v}.
$$

Karena eksponen logaritma unik,

$$
\log_a(xy)=\log_a x+\log_a y.
$$

**Hukum urutan.** Jika \(a>1\) dan \(0<x<y\), maka \(\log_a x<\log_a y\). Jika sebaliknya, fungsi eksponensial yang meningkat akan menyiratkan \(x\ge y\), kontradiksi. Untuk basis di antara nol dan satu, ketidaksamaan terbalik.

Dari hukum pangkat diperoleh pula, jika \(x,y>0\) dan \(r\in\mathbb R\),

$$
\log_a(x/y)=\log_a x-\log_a y
$$

$$
\log_a(x^r)=r\log_a x.
$$

Pembuktian terakhir: tulis \(x=a^u\) dan pangkatkan dengan \(r\), sehingga \(x^r=a^{ur}\). Syarat \(x>0\) penting. Jika \(x<0\), \(\log_a(x^2)\) mungkin terdefinisi tetapi \(\log_a x\) tidak. Rumus yang memang sah untuk \(x\ne0\) ialah \(\log_a(x^2)=2\log_a\lvert x\rvert\).

Tidak ada hukum \(\log(x+y)=\log x+\log y\). Untuk basis 2 dan \(x=y=1\), ruas kiri \(\log_2\,2=1\), sedangkan ruas kanan \(0+0=0\). Dua bilangan negatif juga dapat menghasilkan produk positif, tetapi logaritma setiap faktornya tidak terdefinisi secara real.

**Perubahan basis.** Pilih basis lain \(b>0,b\ne1\). Misalkan \(z=\log_a y\), sehingga \(y=a^z\). Terapkan logaritma basis \(b\).

$$
\log_b y=z\log_b a.
$$

Karena \(a\ne1\), penyebutnya bukan nol:

$$
\log_a y=\frac{\log_b y}{\log_b a}.
$$

Dalam pembahasan umum, R1 memakai simbol \(e\) sebagai suatu basis tetap lebih dari satu dan menyebut satu basis khusus yang berguna di kalkulus. Dalam notasi modern, \(e\approx2.71828\) adalah bilangan Euler dan \(\ln=\log_e\) logaritma natural.

Pada R1 hlm. 341, basis hipotetis dipilih sehingga \(\log 2=0.6\). Basis itu bukan bilangan Euler, karena

$$
b^{0.6}=2\quad\Longrightarrow\quad b=2^{5/3}.
$$

Gunakan lambang \(\log_b\) untuk menghindari kebingungan. Jika \(\log_b 2=0.6\), hukum pangkat memberi \(\log_b(2^{3/5})=0.36\), \(\log_b(2^{5/2})=1.5\), dan \(\log_b(2^{1/6})=0.1\). Selain itu \(\log_b8=1.8\), \(\log_b(1/2)=-0.6\), dan \(\log_b(1/16)=-2.4\).

Untuk \(a>0\), \(\log_b(a^x)=x\log_b a\) juga sah ketika \(0<a<1\). Definisi bilangan Euler dan alasan perannya di kalkulus akan dibahas kelak.

## 4. Solving equations and calibrating models

Bagian ini membahas penyelesaian persamaan dan penentuan parameter model.

Misalkan \(Ca^{kt}=Y\), dengan \(C>0,Y>0,a>0,a\ne1\). Bagi dengan \(C\), kemudian gunakan logaritma.

$$
a^{kt}=\frac YC
$$

$$
kt=\log_a(Y/C).
$$

Jika \(k\ne0\), waktu yang dicari adalah

$$
t=\frac{\log_a(Y/C)}k.
$$

Jika \(t\ne0\) diketahui, parameter \(k=\log_a(Y/C)/t\). Jika \(k=0\), model konstan \(C\); setiap waktu memenuhi persamaan apabila \(Y=C\), dan tidak ada solusi apabila \(Y\ne C\). Pengamatan pada \(t=0\) hanya menentukan \(C\), bukan \(k\). Jika \(Y\le0\), tidak ada solusi model positif. Periksa juga apakah waktu yang diperoleh berada dalam interval model fisiknya.

**Contoh menentukan parameter.** Jumlah awal 120; setelah 2 jam jumlahnya 45. Pada model \(P(t)=120\cdot2^{kt}\), substitusikan pengamatan:

$$
2^{2k}=\frac{45}{120}=\frac38
$$

$$
k=\frac12\log_2(3/8)<0.
$$

Bila basis diganti ke Euler dan model ditulis \(120e^{kt}\), parameter barunya \(\ln(3/8)/2\), dengan satuan per jam. Nilai numeriknya berbeda; fungsi yang dihasilkan sama karena perubahan basis, \(k_e=k_2\ln2\).

**Waktu untuk mencapai suatu pecahan.** Misalkan \(A(t)=Ce^{-kt}\), \(k>0,C>0\), dan target \(fC\) dengan \(0<f<1\).

$$
e^{-kt}=f,\qquad -kt=\ln f
$$

$$
t=-\frac{\ln f}k.
$$

Waktu paruh diperoleh dengan \(f=1/2\), yaitu \(T=\ln2/k\). Waktu hingga tinggal sepertiga adalah \(\ln3/k\). Pada model \(C3^{-4t}\), untuk target \(C/3\) berlaku \(3^{-4t}=3^{-1}\), jadi \(t=1/4\).

Tidak bergantung pada \(C\) selama \(C>0\). Jika \(C=0\), semua nilai model nol; waktu untuk mencapai suatu proporsi bukan lagi konsep yang bermakna, karena persamaan \(0=0\) terpenuhi setiap waktu.

**Rumus langsung dari rasio pengamatan.** Jika setelah waktu \(\tau>0\) rasio jumlahnya \(R=P(\tau)/C>0\),

$$
P(t)=C R^{t/\tau}=Ce^{(\ln R/\tau)t}.
$$

Jika \(R\ne1\), waktu untuk mencapai \(Y>0\) adalah

$$
t=\frac{\tau\ln(Y/C)}{\ln R}.
$$

Rumus ini menghindari keharusan menentukan \(k\) secara terpisah.

**Keluarga contoh orisinal:**

**Contoh 1.** Jumlah bertambah dari 2.000 menjadi 4.000 dalam 15 menit. Untuk mencapai 20.000, rasio pengamatan 2 dan target sepuluh kali jumlah awal.

$$
t=\frac{15\ln10}{\ln2}\approx49.83\ \text{menit}.
$$

**Contoh 2.** Jumlah berkurang 20% setelah 5 menit. Pecahan yang tersisa adalah 0,8, bukan 0,2. Waktu hingga tinggal separuh:

$$
t=\frac{5\ln0.5}{\ln0.8}\approx15.53\ \text{menit}.
$$

**Contoh 3.** Populasi hipotetis 80.000 pada tahun 2000 dan 120.000 pada tahun 2020. Pada tahun 2035, \(t=35\) dan jumlah yang dimodelkan \(80000\cdot1.5^{35/20}\). Waktu mencapai 160.000:

$$
t=\frac{20\ln2}{\ln1.5}\approx34.19\ \text{tahun}.
$$

Waktu ini sekitar tahun 2034. Jika pertanyaan meminta tahun bulat pertama yang mencapai atau melampaui target, bulatkan ke atas: 2035.

**Contoh 4.** Model tekanan atmosfer \(p(h)=Ce^{-kh}\). Pada \(h=0\), \(C=100\) satuan. Pada \(h=4\) km, nilai 62. Maka

$$
p(7)=100(0.62)^{7/4}.
$$

Samakan terlebih dahulu satuan ketinggian. Model ini bukan jaminan ketepatan untuk seluruh atmosfer.

**Contoh 5.** Jumlah berkurang dari 45 menjadi 15 dalam 3 jam. Jika 95% telah terurai, tersisa \(0.05(45)=2.25\). Dengan rasio pengamatan \(1/3\):

$$
t=\frac{3\ln0.05}{\ln(1/3)}\approx8.18\ \text{jam}.
$$

**Contoh 6.** Model laju \(s(t)=18e^{-kt}\), dalam satuan jarak per menit, dengan waktu paruh 3 menit. Jadi \(k=\ln2/3\). Waktu ketika laju turun menjadi 10:

$$
t=\frac{3\ln(18/10)}{\ln2}\approx2.54\ \text{menit}.
$$

Laju adalah skalar positif, bukan posisi atau perpindahan. Tidak perlu mengintegrasikannya di sini.

**Contoh 7.** Selisih suhu terhadap lingkungan \(d(t)=Ce^{-kt}\). Jika \(d(0)=80\) dan \(d(30)=20\), rasionya \(1/4\). Pada \(t=15\), \(d(15)=80(1/4)^{1/2}=40\). Untuk target 50, waktu \(30\ln(5/8)/\ln(1/4)\); target 5 dicapai pada \(t=60\). Suhu sebenarnya \(T=T_0+d\), dengan \(T_0\) suhu lingkungan. Rumus eksponensial dipakai untuk **selisih** suhu, bukan langsung rasio suhu mutlak.

**Contoh 8.** Jika \(f(t)=Ce^{3t}\) dan \(f(2)=12\), maka \(Ce^6=12\), sehingga \(C=12e^{-6}\). Nilainya positif.

**Contoh 9.** Untuk \(C3^{-2t}\), waktu paruh \(\log_3(2)/2\) dan waktu hingga tersisa sepertiga \(1/2\). Bentuk logaritma eksak sah; tidak harus segera mengubahnya menjadi desimal.

**Representasi log-linear.** Jika \(P(t)=Ce^{kt}\), ambil logaritma:

$$
\ln P(t)=\ln C+kt.
$$

Grafik \(\ln P\) terhadap \(t\) berbentuk garis, dengan kemiringan \(k\) dan titik potong \(\ln C\). Jangan menggambar \(P\) terhadap \(\ln t\); itu hubungan lain.

Dua pengamatan positif menentukan parameter model ini, tetapi tidak membuktikan model akan tetap tepat untuk waktu mendatang. Kecocokan model memerlukan alasan dan pengujian empiris.

![Model pertumbuhan dan peluruhan dengan rasio tetap](assets/exponential-models.svg)

## 5. Latihan bertingkat

1. Sketsakan \(f=2^{t}\) dengan sampel \(t=-2,-1,0,1,2\).
2. Sketsakan \(f=2^{-t}\) dengan sampel \(t=-2,-1,0,1,2\).
3. Sketsakan \(f=3^{t}\) dengan sampel \(t=-2,-1,0,1,2\).
4. Sketsakan \(f=3^{-t}\) dengan sampel \(t=-2,-1,0,1,2\).
5. Sketsakan \(f=4^{t}\) dengan sampel \(t=-2,-1,0,1,2\).
6. Sketsakan \(f=4^{-t}\) dengan sampel \(t=-2,-1,0,1,2\).
7. Sketsakan \(f=5^{t}\) dengan sampel \(t=-2,-1,0,1,2\).
8. Sketsakan \(f=5^{-t}\) dengan sampel \(t=-2,-1,0,1,2\).
9. Sketsakan \(f=7^{t}\) dengan sampel \(t=-2,-1,0,1,2\).
10. Sketsakan \(f=7^{-t}\) dengan sampel \(t=-2,-1,0,1,2\).
11. Sketsakan \(f=9^{t}\) dengan sampel \(t=-2,-1,0,1,2\).
12. Sketsakan \(f=9^{-t}\) dengan sampel \(t=-2,-1,0,1,2\).
13. Hitung \(\log_{2}(1/8)\).
14. Hitung \(\log_{2}(1/4)\).
15. Hitung \(\log_{2}(1/2)\).
16. Hitung \(\log_{2}(1)\).
17. Hitung \(\log_{2}(2)\).
18. Hitung \(\log_{2}(4)\).
19. Hitung \(\log_{2}(8)\).
20. Hitung \(\log_{3}(1/27)\).
21. Hitung \(\log_{3}(1/9)\).
22. Hitung \(\log_{3}(1/3)\).
23. Hitung \(\log_{3}(1)\).
24. Hitung \(\log_{3}(3)\).
25. Hitung \(\log_{3}(9)\).
26. Hitung \(\log_{3}(27)\).
27. Hitung \(\log_{4}(1/64)\).
28. Hitung \(\log_{4}(1/16)\).
29. Hitung \(\log_{4}(1/4)\).
30. Hitung \(\log_{4}(1)\).
31. Hitung \(\log_{4}(4)\).
32. Hitung \(\log_{4}(16)\).
33. Hitung \(\log_{4}(64)\).
34. Hitung \(\log_{5}(1/125)\).
35. Hitung \(\log_{5}(1/25)\).
36. Hitung \(\log_{5}(1/5)\).
37. Hitung \(\log_{5}(1)\).
38. Hitung \(\log_{5}(5)\).
39. Hitung \(\log_{5}(25)\).
40. Hitung \(\log_{5}(125)\).
41. Hitung \(\log_{7}(1/343)\).
42. Hitung \(\log_{7}(1/49)\).
43. Hitung \(\log_{7}(1/7)\).
44. Hitung \(\log_{7}(1)\).
45. Hitung \(\log_{7}(7)\).
46. Hitung \(\log_{7}(49)\).
47. Hitung \(\log_{7}(343)\).
48. Hitung \(\log_{10}(1/1000)\).
49. Hitung \(\log_{10}(1/100)\).
50. Hitung \(\log_{10}(1/10)\).
51. Hitung \(\log_{10}(1)\).
52. Hitung \(\log_{10}(10)\).
53. Hitung \(\log_{10}(100)\).
54. Hitung \(\log_{10}(1000)\).
55. Hitung \(\log_{2}(2^{1})\) dan \(\log_{1/2}(2^{1})\).
56. Hitung \(\log_{2}(2^{1/2})\) dan \(\log_{1/2}(2^{1/2})\).
57. Hitung \(\log_{2}(2^{1/3})\) dan \(\log_{1/2}(2^{1/3})\).
58. Hitung \(\log_{2}(2^{1/4})\) dan \(\log_{1/2}(2^{1/4})\).
59. Hitung \(\log_{3}(3^{1})\) dan \(\log_{1/3}(3^{1})\).
60. Hitung \(\log_{3}(3^{1/2})\) dan \(\log_{1/3}(3^{1/2})\).
61. Hitung \(\log_{3}(3^{1/3})\) dan \(\log_{1/3}(3^{1/3})\).
62. Hitung \(\log_{3}(3^{1/4})\) dan \(\log_{1/3}(3^{1/4})\).
63. Hitung \(\log_{5}(5^{1})\) dan \(\log_{1/5}(5^{1})\).
64. Hitung \(\log_{5}(5^{1/2})\) dan \(\log_{1/5}(5^{1/2})\).
65. Hitung \(\log_{5}(5^{1/3})\) dan \(\log_{1/5}(5^{1/3})\).
66. Hitung \(\log_{5}(5^{1/4})\) dan \(\log_{1/5}(5^{1/4})\).
67. Hitung \(\log_{8}(8^{1})\) dan \(\log_{1/8}(8^{1})\).
68. Hitung \(\log_{8}(8^{1/2})\) dan \(\log_{1/8}(8^{1/2})\).
69. Hitung \(\log_{8}(8^{1/3})\) dan \(\log_{1/8}(8^{1/3})\).
70. Hitung \(\log_{8}(8^{1/4})\) dan \(\log_{1/8}(8^{1/4})\).
71. Hitung \(\log_{11}(11^{1})\) dan \(\log_{1/11}(11^{1})\).
72. Hitung \(\log_{11}(11^{1/2})\) dan \(\log_{1/11}(11^{1/2})\).
73. Hitung \(\log_{11}(11^{1/3})\) dan \(\log_{1/11}(11^{1/3})\).
74. Hitung \(\log_{11}(11^{1/4})\) dan \(\log_{1/11}(11^{1/4})\).
75. Jumlah awal 1000, dikali 2 setiap 2 menit. Tuliskan rumus model dan hitung nilai setelah 6 menit dan 10 menit.
76. Jumlah awal 2000, dikali 3 setiap 3 menit. Tuliskan rumus model dan hitung nilai setelah 9 menit dan 15 menit.
77. Jumlah awal 3000, dikali 2 setiap 4 menit. Tuliskan rumus model dan hitung nilai setelah 12 menit dan 20 menit.
78. Jumlah awal 4000, dikali 3 setiap 5 menit. Tuliskan rumus model dan hitung nilai setelah 15 menit dan 25 menit.
79. Jumlah awal 5000, dikali 2 setiap 2 menit. Tuliskan rumus model dan hitung nilai setelah 6 menit dan 10 menit.
80. Jumlah awal 6000, dikali 3 setiap 3 menit. Tuliskan rumus model dan hitung nilai setelah 9 menit dan 15 menit.
81. Jumlah awal 7000, dikali 2 setiap 4 menit. Tuliskan rumus model dan hitung nilai setelah 12 menit dan 20 menit.
82. Jumlah awal 8000, dikali 3 setiap 5 menit. Tuliskan rumus model dan hitung nilai setelah 15 menit dan 25 menit.
83. Jumlah awal 9000, dikali 2 setiap 2 menit. Tuliskan rumus model dan hitung nilai setelah 6 menit dan 10 menit.
84. Jumlah awal 10000, dikali 3 setiap 3 menit. Tuliskan rumus model dan hitung nilai setelah 9 menit dan 15 menit.
85. Model peluruhan \(A(t)=80\cdot 2^{-t/2}\). Tentukan jumlah awal, jumlah pada \(t=6\), dan waktu sampai jumlah tinggal \(1/2\) dari awal.
86. Model peluruhan \(A(t)=160\cdot 3^{-t/3}\). Tentukan jumlah awal, jumlah pada \(t=9\), dan waktu sampai jumlah tinggal \(1/3\) dari awal.
87. Model peluruhan \(A(t)=240\cdot 4^{-t/4}\). Tentukan jumlah awal, jumlah pada \(t=12\), dan waktu sampai jumlah tinggal \(1/4\) dari awal.
88. Model peluruhan \(A(t)=320\cdot 2^{-t/5}\). Tentukan jumlah awal, jumlah pada \(t=15\), dan waktu sampai jumlah tinggal \(1/2\) dari awal.
89. Model peluruhan \(A(t)=400\cdot 3^{-t/2}\). Tentukan jumlah awal, jumlah pada \(t=6\), dan waktu sampai jumlah tinggal \(1/3\) dari awal.
90. Model peluruhan \(A(t)=480\cdot 4^{-t/3}\). Tentukan jumlah awal, jumlah pada \(t=9\), dan waktu sampai jumlah tinggal \(1/4\) dari awal.
91. Model peluruhan \(A(t)=560\cdot 2^{-t/4}\). Tentukan jumlah awal, jumlah pada \(t=12\), dan waktu sampai jumlah tinggal \(1/2\) dari awal.
92. Model peluruhan \(A(t)=640\cdot 3^{-t/5}\). Tentukan jumlah awal, jumlah pada \(t=15\), dan waktu sampai jumlah tinggal \(1/3\) dari awal.
93. Model peluruhan \(A(t)=720\cdot 4^{-t/2}\). Tentukan jumlah awal, jumlah pada \(t=6\), dan waktu sampai jumlah tinggal \(1/4\) dari awal.
94. Model peluruhan \(A(t)=800\cdot 2^{-t/3}\). Tentukan jumlah awal, jumlah pada \(t=9\), dan waktu sampai jumlah tinggal \(1/2\) dari awal.
95. Diberikan \(f(t)=8\cdot 16^t\), hitung pada \(t=0,1/4,1/2,1\).
96. Diberikan \(f(t)=12\cdot 81^t\), hitung pada \(t=0,1/4,1/2,1\).
97. Diberikan \(f(t)=16\cdot 625^t\), hitung pada \(t=0,1/4,1/2,1\).
98. Diberikan \(f(t)=20\cdot 1296^t\), hitung pada \(t=0,1/4,1/2,1\).
99. Diberikan \(f(t)=24\cdot 16^t\), hitung pada \(t=0,1/4,1/2,1\).
100. Diberikan \(f(t)=28\cdot 81^t\), hitung pada \(t=0,1/4,1/2,1\).
101. Diberikan \(f(t)=32\cdot 625^t\), hitung pada \(t=0,1/4,1/2,1\).
102. Diberikan \(f(t)=36\cdot 1296^t\), hitung pada \(t=0,1/4,1/2,1\).
103. Diketahui \(f(t)=C\cdot 2^{kt}, C=100, f(2)=50\). Tentukan k.
104. Diketahui \(f(t)=C\cdot 3^{kt}, C=200, f(3)=55\). Tentukan k.
105. Diketahui \(f(t)=C\cdot 4^{kt}, C=300, f(4)=60\). Tentukan k.
106. Diketahui \(f(t)=C\cdot 2^{kt}, C=400, f(5)=65\). Tentukan k.
107. Diketahui \(f(t)=C\cdot 3^{kt}, C=500, f(6)=70\). Tentukan k.
108. Diketahui \(f(t)=C\cdot 4^{kt}, C=600, f(7)=75\). Tentukan k.
109. Diketahui \(f(t)=C\cdot 2^{kt}, C=700, f(8)=80\). Tentukan k.
110. Diketahui \(f(t)=C\cdot 3^{kt}, C=800, f(9)=85\). Tentukan k.
111. Pecahan 0.4 dari jumlah awal masih tersisa setelah 2 jam. Berapa waktu hingga tersisa pecahan 0.1 dari awal?
112. Pecahan 0.6 dari jumlah awal masih tersisa setelah 3 jam. Berapa waktu hingga tersisa pecahan 0.2 dari awal?
113. Pecahan 0.8 dari jumlah awal masih tersisa setelah 4 jam. Berapa waktu hingga tersisa pecahan 0.3 dari awal?
114. Pecahan 1 dari jumlah awal masih tersisa setelah 5 jam. Berapa waktu hingga tersisa pecahan 0.1 dari awal?
115. Pecahan 0.4 dari jumlah awal masih tersisa setelah 6 jam. Berapa waktu hingga tersisa pecahan 0.2 dari awal?
116. Pecahan 0.6 dari jumlah awal masih tersisa setelah 7 jam. Berapa waktu hingga tersisa pecahan 0.3 dari awal?
117. Pecahan 0.8 dari jumlah awal masih tersisa setelah 8 jam. Berapa waktu hingga tersisa pecahan 0.1 dari awal?
118. Pecahan 1 dari jumlah awal masih tersisa setelah 9 jam. Berapa waktu hingga tersisa pecahan 0.2 dari awal?
119. Pecahan 0.4 dari jumlah awal masih tersisa setelah 10 jam. Berapa waktu hingga tersisa pecahan 0.3 dari awal?
120. Pecahan 0.6 dari jumlah awal masih tersisa setelah 11 jam. Berapa waktu hingga tersisa pecahan 0.1 dari awal?
121. Pecahan 0.8 dari jumlah awal masih tersisa setelah 12 jam. Berapa waktu hingga tersisa pecahan 0.2 dari awal?
122. Pecahan 1 dari jumlah awal masih tersisa setelah 13 jam. Berapa waktu hingga tersisa pecahan 0.3 dari awal?
123. Model penduduk hipotetis dengan jumlah awal 10000, dikali 2 setiap 20 tahun. Hitung jumlah setelah 40 tahun dan waktu mencapai 80000.
124. Model penduduk hipotetis dengan jumlah awal 20000, dikali 3 setiap 25 tahun. Hitung jumlah setelah 50 tahun dan waktu mencapai 540000.
125. Model penduduk hipotetis dengan jumlah awal 30000, dikali 4 setiap 30 tahun. Hitung jumlah setelah 60 tahun dan waktu mencapai 1920000.
126. Model penduduk hipotetis dengan jumlah awal 40000, dikali 2 setiap 35 tahun. Hitung jumlah setelah 70 tahun dan waktu mencapai 320000.
127. Model penduduk hipotetis dengan jumlah awal 50000, dikali 3 setiap 40 tahun. Hitung jumlah setelah 80 tahun dan waktu mencapai 1350000.
128. Model penduduk hipotetis dengan jumlah awal 60000, dikali 4 setiap 45 tahun. Hitung jumlah setelah 90 tahun dan waktu mencapai 3840000.
129. Model penduduk hipotetis dengan jumlah awal 70000, dikali 2 setiap 50 tahun. Hitung jumlah setelah 100 tahun dan waktu mencapai 560000.
130. Model penduduk hipotetis dengan jumlah awal 80000, dikali 3 setiap 55 tahun. Hitung jumlah setelah 110 tahun dan waktu mencapai 2160000.
131. Model penduduk hipotetis dengan jumlah awal 90000, dikali 4 setiap 60 tahun. Hitung jumlah setelah 120 tahun dan waktu mencapai 5760000.
132. Model penduduk hipotetis dengan jumlah awal 100000, dikali 2 setiap 65 tahun. Hitung jumlah setelah 130 tahun dan waktu mencapai 800000.
133. Model eksponensial tekanan: \(p(0)=50, p(2)=15\). Tentukan \(p(4)\).
134. Model eksponensial tekanan: \(p(0)=60, p(3)=21\). Tentukan \(p(6)\).
135. Model eksponensial tekanan: \(p(0)=70, p(4)=28\). Tentukan \(p(8)\).
136. Model eksponensial tekanan: \(p(0)=80, p(5)=36\). Tentukan \(p(10)\).
137. Model eksponensial tekanan: \(p(0)=90, p(6)=45\). Tentukan \(p(12)\).
138. Model eksponensial tekanan: \(p(0)=100, p(7)=55\). Tentukan \(p(14)\).
139. Model eksponensial tekanan: \(p(0)=110, p(8)=66\). Tentukan \(p(16)\).
140. Model eksponensial tekanan: \(p(0)=120, p(9)=78\). Tentukan \(p(18)\).
141. Diketahui \(f(t)=C\cdot 2^t, f(1)=6\). Tentukan C.
142. Diketahui \(f(t)=C\cdot 3^{2t}, f(1)=54\). Tentukan C.
143. Diketahui \(f(t)=C\cdot 4^{3t}, f(1)=576\). Tentukan C.
144. Diketahui \(f(t)=C\cdot 5^{4t}, f(1)=7500\). Tentukan C.
145. Diketahui \(f(t)=C\cdot 6^{5t}, f(1)=116640\). Tentukan C.
146. Diketahui \(f(t)=C\cdot 7^t, f(1)=126\). Tentukan C.
147. Diketahui \(f(t)=C\cdot 8^{2t}, f(1)=1344\). Tentukan C.
148. Diketahui \(f(t)=C\cdot 9^{3t}, f(1)=17496\). Tentukan C.
149. Diketahui \(f(t)=C\cdot 10^{4t}, f(1)=270000\). Tentukan C.
150. Diketahui \(f(t)=C\cdot 11^{5t}, f(1)=4831530\). Tentukan C.
151. Diberikan \(\log_{b}(2)=u, \log_{b}(3)=v\). Nyatakan \(\log_{b}(2^5/3^2)\) dalam u dan v.
152. Diberikan \(\log_{b}(3)=u, \log_{b}(4)=v\). Nyatakan \(\log_{b}(3^6/4^2)\) dalam u dan v.
153. Diberikan \(\log_{b}(4)=u, \log_{b}(5)=v\). Nyatakan \(\log_{b}(4^7/5^2)\) dalam u dan v.
154. Diberikan \(\log_{b}(5)=u, \log_{b}(6)=v\). Nyatakan \(\log_{b}(5^8/6^2)\) dalam u dan v.
155. Diberikan \(\log_{b}(2)=u, \log_{b}(7)=v\). Nyatakan \(\log_{b}(2^9/7^2)\) dalam u dan v.
156. Diberikan \(\log_{b}(3)=u, \log_{b}(8)=v\). Nyatakan \(\log_{b}(3^{10}/8^2)\) dalam u dan v.
157. Diberikan \(\log_{b}(4)=u, \log_{b}(9)=v\). Nyatakan \(\log_{b}(4^{11}/9^2)\) dalam u dan v.
158. Diberikan \(\log_{b}(5)=u, \log_{b}(10)=v\). Nyatakan \(\log_{b}(5^{12}/10^2)\) dalam u dan v.
159. Diberikan \(\log_{b}(2)=u, \log_{b}(11)=v\). Nyatakan \(\log_{b}(2^{13}/11^2)\) dalam u dan v.
160. Diberikan \(\log_{b}(3)=u, \log_{b}(12)=v\). Nyatakan \(\log_{b}(3^{14}/12^2)\) dalam u dan v.
161. Buktikan \(a^{-x}=1/a^x\) dan hukum hasil bagi pangkat.
162. Jika \(0<a<1\), bandingkan \(a^x,a^y\) untuk \(x<y\).
163. Mengapa \(a>0\) diperlukan bagi definisi eksponensial pada seluruh real?
164. Apakah basis \(a=1\) mempunyai invers logaritma?
165. Diberikan \(1<a<b\); bandingkan \(a^x,b^x\) untuk \(x>0\) dan \(x<0\).
166. Gambar grafik \(\log_{2} x\) dan \(\log_{3} x\) dengan sampel nilai inversnya.
167. Gambar grafik \(\log_{1/3}x\).
168. Buktikan \(\log_{a}(xy)=\log_{a} x+\log_{a} y\).
169. Buktikan \(\log_{a}(x^r)=r \log_{a} x\).
170. Buktikan rumus perubahan basis logaritma.
171. Apakah \(\log (-2)\) real? Bolehkah \(\log ((-2)^2)\) ditulis sebagai \(2\log (-2)\)?
172. Apakah \(\log (x+y)=\log  x+\log  y\)?
173. Diberikan \(\log_{b} 2=0.6\). Hitung \(\log_{b}(2^{3/5}),\log_{b}(2^{5/2}),\log_{b}(2^{1/6}),\log_{b} 8,\log_{b}(1/2),\log_{b}(1/16)\).
174. Teks menyebut jumlah awal C=4, tetapi koefisien rumus 5. Apa yang perlu dilakukan?
175. Jika C=0, apakah waktu peluruhan hingga sepertiga jumlah awal unik?
176. Untuk \(A(t)=Ce^{-5t}\), tentukan waktu paruh.
177. Untuk \(A(t)=Ce^{-7t}\), tentukan waktu hingga tersisa sepertiga.
178. Untuk \(C3^{-5t}\), tentukan waktu hingga tersisa sepertiga.
179. Model jumlah bakteri hipotetis dengan C positif berlipat dua setiap 12 menit. Kapan mencapai 10C?
180. Setelah 3 menit, 10% hilang. Kapan separuh telah terurai?
181. Populasi hipotetis P=40.000 pada t=0 (tahun 2000), dan P=80.000 pada t=50. Tahun berapa mencapai 160.000?
182. Tekanan hipotetis 30 di permukaan laut dan 24 pada 6000 kaki. Hitung nilai pada 10.000 kaki.
183. Jumlah berkurang dari 36 menjadi 12 dalam 4 jam. Berapa waktu hingga 95% telah terurai?
184. Laju awal 20 dan turun separuh setelah 4 menit. Berapa waktu untuk mencapai 12?
185. Selisih suhu awal 100, \(d(40)=40\). Tentukan \(d(20)\) dan waktu ketika d=16.
186. Populasi awal 80.000, dikali 5 setiap 100 tahun. Hitung setelah 200 tahun dan waktu mencapai 800.000.
187. Apa satuan k dalam \(e^{kt}\)?
188. Jelaskan perbedaan pertumbuhan diskret dan asumsi model kontinu.
189. Jika k=0 dalam \(Ce^{kt}\), selesaikan persamaan untuk target Y.
190. Jika Y<0 dan C>0, selesaikan \(Ce^{kt}=Y\).

## 6. Pembahasan latihan

1. Nilai \([1/4, 1/2, 1, 2, 4]\). Grafik meningkat, mendekati nol ke arah kiri, jangkauan \((0,\infty )\).
2. Nilai \([4, 2, 1, 1/2, 1/4]\). Grafik menurun, mendekati nol ke arah kanan, jangkauan \((0,\infty )\).
3. Nilai \([1/9, 1/3, 1, 3, 9]\). Grafik meningkat, mendekati nol ke arah kiri, jangkauan \((0,\infty )\).
4. Nilai \([9, 3, 1, 1/3, 1/9]\). Grafik menurun, mendekati nol ke arah kanan, jangkauan \((0,\infty )\).
5. Nilai \([1/16, 1/4, 1, 4, 16]\). Grafik meningkat, mendekati nol ke arah kiri, jangkauan \((0,\infty )\).
6. Nilai \([16, 4, 1, 1/4, 1/16]\). Grafik menurun, mendekati nol ke arah kanan, jangkauan \((0,\infty )\).
7. Nilai \([1/25, 1/5, 1, 5, 25]\). Grafik meningkat, mendekati nol ke arah kiri, jangkauan \((0,\infty )\).
8. Nilai \([25, 5, 1, 1/5, 1/25]\). Grafik menurun, mendekati nol ke arah kanan, jangkauan \((0,\infty )\).
9. Nilai \([1/49, 1/7, 1, 7, 49]\). Grafik meningkat, mendekati nol ke arah kiri, jangkauan \((0,\infty )\).
10. Nilai \([49, 7, 1, 1/7, 1/49]\). Grafik menurun, mendekati nol ke arah kanan, jangkauan \((0,\infty )\).
11. Nilai \([1/81, 1/9, 1, 9, 81]\). Grafik meningkat, mendekati nol ke arah kiri, jangkauan \((0,\infty )\).
12. Nilai \([81, 9, 1, 1/9, 1/81]\). Grafik menurun, mendekati nol ke arah kanan, jangkauan \((0,\infty )\).
13. \(-3\) karena \(2^{-3}=1/8\).
14. \(-2\) karena \(2^{-2}=1/4\).
15. \(-1\) karena \(2^{-1}=1/2\).
16. \(0\) karena \(2^0=1\).
17. \(1\) karena \(2^1=2\).
18. \(2\) karena \(2^2=4\).
19. \(3\) karena \(2^3=8\).
20. \(-3\) karena \(3^{-3}=1/27\).
21. \(-2\) karena \(3^{-2}=1/9\).
22. \(-1\) karena \(3^{-1}=1/3\).
23. \(0\) karena \(3^0=1\).
24. \(1\) karena \(3^1=3\).
25. \(2\) karena \(3^2=9\).
26. \(3\) karena \(3^3=27\).
27. \(-3\) karena \(4^{-3}=1/64\).
28. \(-2\) karena \(4^{-2}=1/16\).
29. \(-1\) karena \(4^{-1}=1/4\).
30. \(0\) karena \(4^0=1\).
31. \(1\) karena \(4^1=4\).
32. \(2\) karena \(4^2=16\).
33. \(3\) karena \(4^3=64\).
34. \(-3\) karena \(5^{-3}=1/125\).
35. \(-2\) karena \(5^{-2}=1/25\).
36. \(-1\) karena \(5^{-1}=1/5\).
37. \(0\) karena \(5^0=1\).
38. \(1\) karena \(5^1=5\).
39. \(2\) karena \(5^2=25\).
40. \(3\) karena \(5^3=125\).
41. \(-3\) karena \(7^{-3}=1/343\).
42. \(-2\) karena \(7^{-2}=1/49\).
43. \(-1\) karena \(7^{-1}=1/7\).
44. \(0\) karena \(7^0=1\).
45. \(1\) karena \(7^1=7\).
46. \(2\) karena \(7^2=49\).
47. \(3\) karena \(7^3=343\).
48. \(-3\) karena \(10^{-3}=1/1000\).
49. \(-2\) karena \(10^{-2}=1/100\).
50. \(-1\) karena \(10^{-1}=1/10\).
51. \(0\) karena \(10^0=1\).
52. \(1\) karena \(10^1=10\).
53. \(2\) karena \(10^2=100\).
54. \(3\) karena \(10^3=1000\).
55. \(1, -1\).
56. \(1/2, -1/2\).
57. \(1/3, -1/3\).
58. \(1/4, -1/4\).
59. \(1, -1\).
60. \(1/2, -1/2\).
61. \(1/3, -1/3\).
62. \(1/4, -1/4\).
63. \(1, -1\).
64. \(1/2, -1/2\).
65. \(1/3, -1/3\).
66. \(1/4, -1/4\).
67. \(1, -1\).
68. \(1/2, -1/2\).
69. \(1/3, -1/3\).
70. \(1/4, -1/4\).
71. \(1, -1\).
72. \(1/2, -1/2\).
73. \(1/3, -1/3\).
74. \(1/4, -1/4\).
75. Model \(P(t)=1000\cdot 2^{t/2}\). Dua nilai yang ditanya: \(8000, 32000\).
76. Model \(P(t)=2000\cdot 3^{t/3}\). Dua nilai yang ditanya: \(54000, 486000\).
77. Model \(P(t)=3000\cdot 2^{t/4}\). Dua nilai yang ditanya: \(24000, 96000\).
78. Model \(P(t)=4000\cdot 3^{t/5}\). Dua nilai yang ditanya: \(108000, 972000\).
79. Model \(P(t)=5000\cdot 2^{t/2}\). Dua nilai yang ditanya: \(40000, 160000\).
80. Model \(P(t)=6000\cdot 3^{t/3}\). Dua nilai yang ditanya: \(162000, 1458000\).
81. Model \(P(t)=7000\cdot 2^{t/4}\). Dua nilai yang ditanya: \(56000, 224000\).
82. Model \(P(t)=8000\cdot 3^{t/5}\). Dua nilai yang ditanya: \(216000, 1944000\).
83. Model \(P(t)=9000\cdot 2^{t/2}\). Dua nilai yang ditanya: \(72000, 288000\).
84. Model \(P(t)=10000\cdot 3^{t/3}\). Dua nilai yang ditanya: \(270000, 2430000\).
85. \(C=80, A(6)=10\). Waktu mencapai pecahan target: 2 satuan waktu.
86. \(C=160, A(9)=160/27\). Waktu mencapai pecahan target: 3 satuan waktu.
87. \(C=240, A(12)=15/4\). Waktu mencapai pecahan target: 4 satuan waktu.
88. \(C=320, A(15)=40\). Waktu mencapai pecahan target: 5 satuan waktu.
89. \(C=400, A(6)=400/27\). Waktu mencapai pecahan target: 2 satuan waktu.
90. \(C=480, A(9)=15/2\). Waktu mencapai pecahan target: 3 satuan waktu.
91. \(C=560, A(12)=70\). Waktu mencapai pecahan target: 4 satuan waktu.
92. \(C=640, A(15)=640/27\). Waktu mencapai pecahan target: 5 satuan waktu.
93. \(C=720, A(6)=45/4\). Waktu mencapai pecahan target: 2 satuan waktu.
94. \(C=800, A(9)=100\). Waktu mencapai pecahan target: 3 satuan waktu.
95. \(8,16,32,128\).
96. \(12,36,108,972\).
97. \(16,80,400,10000\).
98. \(20,120,720,25920\).
99. \(24,48,96,384\).
100. \(28,84,252,2268\).
101. \(32,160,800,20000\).
102. \(36,216,1296,46656\).
103. \(k=\log_{2}(1/2)/2\), bernilai negatif.
104. \(k=\log_{3}(11/40)/3\), bernilai negatif.
105. \(k=\log_{4}(1/5)/4\), bernilai negatif.
106. \(k=\log_{2}(13/80)/5\), bernilai negatif.
107. \(k=\log_{3}(7/50)/6\), bernilai negatif.
108. \(k=\log_{4}(1/8)/7\), bernilai negatif.
109. \(k=\log_{2}(4/35)/8\), bernilai negatif.
110. \(k=\log_{3}(17/160)/9\), bernilai negatif.
111. \(t=2 \ln (0.1)/\ln (0.4)\approx 5.0259\) jam.
112. \(t=3 \ln (0.2)/\ln (0.6)\approx 9.4520\) jam.
113. \(t=4 \ln (0.3)/\ln (0.8)\approx 21.5820\) jam.
114. Rasio satu, model konstan. Tidak ada waktu berhingga untuk mencapai pecahan di bawah satu.
115. \(t=6 \ln (0.2)/\ln (0.4)\approx 10.5388\) jam.
116. \(t=7 \ln (0.3)/\ln (0.6)\approx 16.4984\) jam.
117. \(t=8 \ln (0.1)/\ln (0.8)\approx 82.5508\) jam.
118. Rasio satu, model konstan. Tidak ada waktu berhingga untuk mencapai pecahan di bawah satu.
119. \(t=10 \ln (0.3)/\ln (0.4)\approx 13.1396\) jam.
120. \(t=11 \ln (0.1)/\ln (0.6)\approx 49.5833\) jam.
121. \(t=12 \ln (0.2)/\ln (0.8)\approx 86.5508\) jam.
122. Rasio satu, model konstan. Tidak ada waktu berhingga untuk mencapai pecahan di bawah satu.
123. \(P(40)=40000; t=3\cdot 20=60\) tahun untuk mencapai target.
124. \(P(50)=180000; t=3\cdot 25=75\) tahun untuk mencapai target.
125. \(P(60)=480000; t=3\cdot 30=90\) tahun untuk mencapai target.
126. \(P(70)=160000; t=3\cdot 35=105\) tahun untuk mencapai target.
127. \(P(80)=450000; t=3\cdot 40=120\) tahun untuk mencapai target.
128. \(P(90)=960000; t=3\cdot 45=135\) tahun untuk mencapai target.
129. \(P(100)=280000; t=3\cdot 50=150\) tahun untuk mencapai target.
130. \(P(110)=720000; t=3\cdot 55=165\) tahun untuk mencapai target.
131. \(P(120)=1440000; t=3\cdot 60=180\) tahun untuk mencapai target.
132. \(P(130)=400000; t=3\cdot 65=195\) tahun untuk mencapai target.
133. Model \(p(h)=50\cdot 0.3^{h/2}\); nilai \(p(4)=4.5\).
134. Model \(p(h)=60\cdot 0.35^{h/3}\); nilai \(p(6)=7.35\).
135. Model \(p(h)=70\cdot 0.4^{h/4}\); nilai \(p(8)=11.2\).
136. Model \(p(h)=80\cdot 0.45^{h/5}\); nilai \(p(10)=16.2\).
137. Model \(p(h)=90\cdot 0.5^{h/6}\); nilai \(p(12)=22.5\).
138. Model \(p(h)=100\cdot 0.55^{h/7}\); nilai \(p(14)=30.25\).
139. Model \(p(h)=110\cdot 0.6^{h/8}\); nilai \(p(16)=39.6\).
140. Model \(p(h)=120\cdot 0.65^{h/9}\); nilai \(p(18)=50.7\).
141. \(C=3\).
142. \(C=6\).
143. \(C=9\).
144. \(C=12\).
145. \(C=15\).
146. \(C=18\).
147. \(C=21\).
148. \(C=24\).
149. \(C=27\).
150. \(C=30\).
151. \(5u-2v\).
152. \(6u-2v\).
153. \(7u-2v\).
154. \(8u-2v\).
155. \(9u-2v\).
156. \(10u-2v\).
157. \(11u-2v\).
158. \(12u-2v\).
159. \(13u-2v\).
160. \(14u-2v\).
161. \(a^xa^{-x}=a^0=1\); \(a^x/a^y=a^xa^{-y}\).
162. Tuliskan \(a=b^{-1},b>1\); karena \(-x>-y\), diperoleh \(a^x>a^y\).
163. Basis negatif tidak mempunyai akar genap real untuk eksponen 1/2; basis nol tidak mempunyai pangkat negatif yang sah.
164. Tidak, eksponensialnya konstan 1.
165. \(b^x>a^x\) untuk x positif; kebalikannya jika x negatif dan sama pada x=0.
166. Masukan \(1/a^2,1/a,1,a,a^2\) memberi nilai -2,-1,0,1,2; grafik meningkat dan asimtot vertikal x=0.
167. Menurun, melalui \((1,0),(1/3,1),(3,-1)\), dengan x>0.
168. Ambil \(x=a^u,y=a^v\), maka \(xy=a^{u+v}\); gunakan keunikan logaritma.
169. Tulis \(x=a^u\), sehingga \(x^r=(a^u)^r=a^{ur}\).
170. Ambil \(z=\log_{a} x\) sehingga \(x=a^z\); maka \(\log_{b} x=z \log_{b} a\). Bagi dengan koefisien bukan nol.
171. Pertama tidak terdefinisi dalam real; kedua ada tetapi pemisahan logaritma tidak sah. Gunakan \(2log\lvert -2\rvert \).
172. Tidak, ambil x=y=1: \(\log_{2} 2=1\), bukan 0.
173. Nilai 0.36,1.5,0.1,1.8,-0.6,-2.4; b basis hipotetis, bukan Euler e.
174. Data tidak konsisten: f(0)=5. Jika jumlah awal dimaksud 4, ubah koefisien menjadi 4; nyatakan asumsi.
175. Tidak; semua t memenuhi 0=0, rasio tidak bermakna. Harus C>0.
176. \(\ln 2/5\).
177. \(\ln 3/7\).
178. \(t=1/5\).
179. \(12 \ln 10/\ln 2\) menit.
180. \(3 \ln (1/2)/\ln (0.9)\) menit.
181. t=100; tahun 2100 menurut model.
182. \(30(24/30)^{10000/6000}=30(4/5)^{5/3}\).
183. \(4 \ln 0.05/\ln (1/3)\) jam.
184. \(4 \ln (12/20)/\ln 0.5\) menit.
185. \(100\sqrt{0.4}\); t=80 menit karena \(0.4^2=0.16\).
186. 2.000.000; \(100 \ln 10/\ln 5\) tahun.
187. Satuan kebalikan waktu; eksponen harus tidak bersatuan.
188. Pengamatan perkalian hanya menentukan waktu nτ; interpolasi waktu real memerlukan asumsi model.
189. Semua t jika Y=C, tidak ada solusi jika berbeda.
190. Tidak ada solusi real sebab eksponensial positif.

## 7. Evaluasi mandiri

Target 20/25. Nyatakan satuan, domain, perbedaan rasio sisa dengan rasio kehilangan, kepositifan dan parameter. Tuliskan bentuk logaritma eksak dulu, baru pendekatan desimal.

1. Mengapa basis positif diperlukan untuk eksponensial pada seluruh real?
2. Untuk a=3, hitung \(3^{-2},3^{1/2},3^0\).
3. Apakah grafik \(f=(1/4)^x\) meningkat atau menurun?
4. Jika \(1<a<b\), bandingkan nilainya pada x=-1.
5. Hitung \(\log_{2} 128,\log_{5}(1/125)\).
6. Hitung \(\log_{9} 3\).
7. Hitung \(\log_{1/3}27\).
8. Tentukan domain \(\log_{a} x\) serta syarat basis.
9. Mengapa \(\log_{a} 1=0\)?
10. Buktikan hukum logaritma hasil kali dari hukum eksponensial.
11. Nyatakan \(\log_{2} 5\) melalui logaritma natural.
12. Bolehkah logaritma dari (-1)(-1) dipisahkan menjadi dua logaritma dari -1?
13. Diberikan \(\log_{b} 2=0.6\) untuk basis hipotetis. Hitung \(\log_{b} 32\) dan \(\log_{b} \sqrt{2}\).
14. Populasi hipotetis awal 2000 berlipat dua setiap 5 hari. Berapa setelah 15 hari?
15. Model peluruhan \(A=64\cdot 2^{-t/4}\). Hitung pada t=12.
16. Untuk \(A(t)=Ce^{-3t}\), tentukan waktu paruh.
17. Diketahui \(f(t)=Ce^{2t},f(1)=5\). Tentukan C.
18. Diketahui \(f(t)=40\cdot 2^{kt},f(3)=5\). Tentukan k.
19. Jumlah tersisa 75% setelah 10 menit; kapan tersisa separuh?
20. Jumlah berlipat dua setelah 8 menit; kapan mencapai 8 kali jumlah awal?
21. Model eksponensial \(p(0)=30,p(4000)=20\). Tentukan \(p(8000)\).
22. Selisih suhu turun dari 80 menjadi 20 dalam 30 menit. Tentukan \(d(15)\).
23. Jumlah berkurang dari 30 menjadi 10 dalam 4 jam. Kapan 90% telah hilang?
24. Laju turun separuh dalam 2 menit. Berapa waktu hingga seperempat awal?
25. Jika C>0 dan Y≤0, selesaikan \(Ce^{kt}=Y\).

## 8. Pembahasan evaluasi dan audit

1. Basis negatif tidak mempunyai akar genap real; nol tidak mempunyai invers perkalian.
2. \(1/9,\sqrt{3},1\).
3. Menurun, positif, melalui \((0,1)\) dan mendekati nol ke kanan.
4. \(1/a>1/b\), sehingga \(a^x>b^x\) pada x=-1.
5. 7 dan -3.
6. 1/2.
7. -3.
8. \(x>0,a>0,a\ne 1\).
9. \(a^0=1\).
10. Gunakan \(x=a^u,y=a^v\) sehingga \(xy=a^{u+v}\).
11. \(\ln 5/\ln 2\).
12. Tidak, logaritma produk positif ada (log 1 = 0), tetapi logaritma setiap faktor tidak terdefinisi.
13. 3 dan 0.3.
14. 16.000.
15. 8.
16. \(\ln 2/3\).
17. \(5e^{-2}\).
18. \(k=-1\), sebab rasio \(1/8=2^{-3}\) selama tiga satuan waktu.
19. \(10 \ln 0.5/\ln 0.75\approx 24.09\) menit.
20. 24 menit.
21. \(30(2/3)^2=40/3\).
22. 40.
23. \(4 \ln 0.1/\ln (1/3)\) jam.
24. 4 menit.
25. Tidak ada solusi t real.

**Audit:** R1 §§13.4–13.5 dibaca lengkap hlm. 333–343; hlm. 344 kosong. Cakupan: asumsi EXP 1–4 dan perluasan ke pangkat real, kepositifan, invers, monoton dan perbandingan basis, semua model waktu bulat/pecahan beserta kekeliruan data awal hlm. 337, keberadaan logaritma sebagai asumsi jangkauan, hukum logaritma, bukti perubahan basis, perbedaan basis hipotetis log2=0.6 dari bilangan Euler, seluruh keluarga kalibrasi model dan waktu (penduduk, pertumbuhan, peluruhan, tekanan, gula, laju, pendinginan). Contoh dan latihan orisinal. Bab 13 R1 selesai.

