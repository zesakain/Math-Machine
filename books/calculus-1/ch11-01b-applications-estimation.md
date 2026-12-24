# Bab 11.1 B — Luas, model pertumbuhan, estimasi, dan jalur parametrik

Kita menggabungkan integral dengan beberapa konsep yang telah dibangun sejak Basic Math. Tujuannya bukan menambah daftar rumus, melainkan mengenali model yang tepat, membuktikan persamaan, dan memahami batas penerapannya.

## 6. Luas geometri melalui irisan dan annulus

### Mengganti daerah dengan strip

Misalkan daerah $D$ pada bidang dibatasi oleh dua grafik kontinu $y=f(x)$ dan $y=g(x)$ pada $a\le x\le b$, dengan $f(x)\ge g(x)$.

Pada posisi horizontal $x$, tinggi irisan vertikal adalah $h(x)=f(x)-g(x)\ge0$. Lebar subinterval pada partisi adalah $\Delta_i$. Jika $\xi_i$ berada di subinterval tersebut, pendekatan luas strip adalah

```math
h(\xi_i)\Delta_i.
```

Batas yang benar berasal dari infimum serta supremum tinggi irisan. Namun strip sebenarnya bisa bergeser secara vertikal ketika kedua batas berubah. Kita dapat membuat argumen geometris yang lebih teliti: pada subinterval, persegi panjang luar memiliki tinggi $\sup f-\inf g$. Persegi panjang dalam memiliki tinggi $\max(0,\inf f-\sup g)$. Selisih kedua tinggi paling banyak jumlah osilasi $f$ dan $g$ pada subinterval itu.

Karena $f,g$ kontinu seragam pada interval tertutup, selisih total perkiraan luas luar dan dalam menuju nol ketika mesh menuju nol. Tinggi $f(\xi_i)-g(\xi_i)$ berada di antara tinggi-tinggi tersebut. Oleh karena itu luas unik hasil apitan adalah

```math
A=\int_a^b[f(x)-g(x)]\,dx.
```

Luas memiliki satuan panjang kuadrat.

Jika urutan grafik berubah, tinggi potongan selalu nonnegatif:

```math
A=\int_a^b |f(x)-g(x)|\,dx.
```

Untuk menghitung secara elementer, cari perpotongan yang berada pada domain, pisahkan interval di sana, lalu tentukan grafik atas pada masing-masing bagian.

### Contoh dua daerah terpisah oleh perpotongan

Tentukan luas antara $y=x^2-1$ dan $y=2x-1$ pada $[0,3]$.

Samakan kedua grafik:

```math
x^2-1=2x-1
\iff x(x-2)=0.
```

Grafik garis berada di atas parabola pada $[0,2]$, karena $2x-x^2\ge0$. Parabola di atas garis pada $[2,3]$.

```math
A=\int_0^2(2x-x^2)\,dx+\int_2^3(x^2-2x)\,dx.
```

Integral pertama:

```math
\left[x^2-\frac{x^3}{3}\right]_0^2
=\frac43.
```

Integral kedua:

```math
\left[\frac{x^3}{3}-x^2\right]_2^3
=\frac43.
```

Luas total $8/3$ satuan luas. Integral bertanda dari selisih grafik pertama dan kedua justru nol. Inilah perbedaan ukuran daerah dan orientasi aljabar.

### Irisan horizontal

Kita tidak harus memotong secara vertikal. Jika batas adalah $x=p(y)$ dan $x=q(y)$ dengan $q(y)\ge p(y)$ pada $c\le y\le d$, lebar irisan adalah $q(y)-p(y)$, sehingga

```math
A=\int_c^d[q(y)-p(y)]\,dy.
```

Ambil daerah yang dibatasi oleh $x=y^2$ dan $x=4$. Titik potong memenuhi $y=\pm2$. Irisan horizontal langsung memberi

```math
A=\int_{-2}^{2}(4-y^2)\,dy=\frac{32}{3}.
```

Irisan vertikal memerlukan dua cabang $y=\pm\sqrt{x}$. Periksa:

```math
A=\int_0^4 2\sqrt{x}\,dx
=\left[\frac43 x^{3/2}\right]_0^4
=\frac{32}{3}.
```

Kedua cara memberi hasil sama karena keduanya mengukur daerah yang sama. Sebuah akar harus dipilih menurut posisi geometris; pembatasan domain diperlukan.

### Annulus: cincin pada bidang

*Annulus* berasal dari Latin *anulus*, cincin kecil. Ia merupakan daerah di antara dua lingkaran konsentris, yaitu memiliki pusat sama.

Untuk jari-jari dalam $r$ dan luar $R$ dengan $0\le r\lt R$, dari luas lingkaran yang telah dibuktikan dalam geometri,

```math
A=\pi(R^2-r^2)=2\pi\frac{R+r}{2}(R-r).
```

Jadi luas cincin sama dengan keliling lingkaran berjari-jari rata-rata dikali tebal cincin. Perhatikan ini kesamaan tepat, bukan sekadar aproksimasi.

Bagi interval radius $[r,R]$ dengan partisi $\rho_0,\ldots,\rho_n$. Luas cincin ke-$i$ tepat:

```math
A_i=\pi(\rho_i^2-\rho_{i-1}^2)
=2\pi\frac{\rho_i+\rho_{i-1}}2\Delta\rho_i.
```

Jumlahnya adalah jumlah Riemann titik tengah untuk fungsi $2\pi\rho$. Maka

```math
A=\int_r^R 2\pi\rho\,d\rho.
```

Metode ini memperlihatkan mengapa keliling dikali tebal merupakan kontribusi yang tepat dalam limit. Kita tidak memperlakukan $d\rho$ sebagai bilangan ajaib berukuran tak berhingga kecil.

Jika luas lingkaran belum diasumsikan, bentuk lain dapat dimulai dari keliling $2\pi\rho$ dan luas cincin yang diapit melalui poligon reguler konsentris. Namun di sini rumus luas lingkaran sudah tersedia dari geometri; kita tidak mengklaim pembuktian independen baru atas fakta yang digunakan sebagai premis.

Contoh, cincin dengan jari-jari dalam 3 sentimeter dan luar 5 sentimeter mempunyai luas $\pi(25-9)=16\pi$ sentimeter kuadrat.

### Akumulasi pada cincin dengan kerapatan radial

Jika kerapatan areal material merupakan fungsi kontinu $d(\rho)$ dalam gram per sentimeter kuadrat yang hanya bergantung pada radius, massa pada cincin diperoleh dengan mengalikan luas masing-masing annulus dengan kerapatan sampel.

Ambil limit Riemann:

```math
M=\int_r^R d(\rho)2\pi\rho\,d\rho.
```

Pembuktiannya menggunakan apitan kerapatan: pada setiap cincin, massa terletak antara infimum kerapatan dikali luas cincin dan supremum kerapatan dikali luas cincin. Karena kerapatan kontinu seragam, selisih dua jumlah massa menuju nol. Luas setiap cincin adalah $2\pi$ kali radius tengah kali lebar, sehingga limitnya formula di atas.

Untuk pelat bundar dengan radius 2 sentimeter dan $d(\rho)=3+\rho$ gram per sentimeter kuadrat (koefisien memiliki satuan yang sesuai),

```math
M=\int_0^2 (3+\rho)2\pi\rho\,d\rho
=2\pi\left[\frac32\rho^2+\frac13\rho^3\right]_0^2
=\frac{52\pi}{3}\ \mathrm g.
```

Ini integral luas bidang dengan kerapatan, bukan integral volume benda putar.

### Batas penggunaan irisan

Jika satu garis irisan memotong daerah menjadi beberapa interval yang terpisah, jumlahkan panjang setiap bagian terisi; jangan mengambil titik terluar lalu menganggap celah ikut terisi.

Untuk batas berupa fungsi dengan singularitas di ujung, integral biasa mungkin tidak ada. Misalnya $-\ln x$ pada $(0,1]$ tidak terbatas. Keberadaan luas limit ketika batas kiri mendekati nol adalah pertanyaan integral tak wajar, yang dibahas dalam Calculus II.

## 7. Pertumbuhan dan peluruhan dari persamaan integral

### Dari perubahan proporsional ke model

Jika suatu kuantitas $Q(t)$ berubah dengan laju sebanding dengan nilainya sekarang, tulis

```math
Q'(t)=kQ(t).
```

Kata proporsional berarti rasio kuantitas terkait konstan pada titik yang memungkinkan rasio tersebut. Untuk model ini, $k$ adalah konstanta dengan dimensi kebalikan waktu, sehingga $k(t-t_0)$ tidak berdimensi.

Persamaan ini adalah persamaan diferensial: persamaan yang melibatkan sebuah fungsi belum diketahui dan turunannya. Bentuk integral dengan kondisi awal adalah

```math
Q(t)=Q_0+\int_{t_0}^t kQ(s)\,ds.
```

Kedua bentuk ekuivalen jika $Q$ kontinu dan persamaan integral berlaku pada interval. Persamaan diferensial dengan kondisi awal memberi persamaan integral melalui Teorema Fundamental; sebaliknya integran kontinu memastikan turunan fungsi akumulasi adalah $kQ(t)$.

### Solusi dan keunikan tanpa membagi dengan fungsi nol

Kita telah membuktikan turunan eksponensial. Definisikan

```math
G(t)=e^{-k(t-t_0)}Q(t).
```

Dengan aturan hasil kali,

```math
G'(t)=e^{-k(t-t_0)}[Q'(t)-kQ(t)]=0.
```

Teorema nilai rata-rata menjamin $G$ konstan pada interval. Kondisi awal memberi $G(t_0)=Q_0$. Maka

```math
\boxed{Q(t)=Q_0e^{k(t-t_0)}}.
```

Verifikasi langsung: nilai awal $Q_0$, turunan $kQ_0e^{k(t-t_0)}=kQ(t)$.

Pendekatan ini bekerja untuk $Q_0\gt 0$, $Q_0\lt 0$, dan $Q_0=0$. Membagi persamaan dengan $Q$ tanpa memeriksa nol dapat menghilangkan solusi nol. Untuk besaran fisik nonnegatif seperti jumlah bahan, biasanya hanya solusi dengan $Q_0\ge0$ bermakna.

Jika $k\gt 0$ dan $Q_0\gt 0$, kuantitas tumbuh. Jika $k\lt 0$ ia meluruh. Jika $k=0$, kuantitas tetap.

### Bunga sederhana, majemuk diskret dan limit kontinu

Ambil modal hipotetis $P_0$, laju nominal tahunan $r$, serta $t$ dalam tahun. Tanpa kapitalisasi, bunga sederhana adalah $P_0(1+rt)$.

Jika kapitalisasi dilakukan $n$ kali setahun dengan bunga tiap periode $r/n$, setelah $N$ periode (dengan $t=N/n$) modal adalah

```math
P_n(t)=P_0\left(1+\frac rn\right)^{nt}.
```

Faktor harus positif jika kita menggunakan logaritma. Untuk $n$ cukup besar, syarat ini dipenuhi oleh $r$ real tetap.

Untuk $t$ tetap dengan $nt$ bilangan bulat, atau melalui model interpolasi eksponensial, limit ketika $n\to\infty$ berasal dari

```math
nt\ln(1+r/n)\longrightarrow rt,
```

karena $\lim_{z\to0}\ln(1+z)/z=1$, konsekuensi turunan $\ln$ di 1. Kekontinuan eksponensial kemudian memberi $P_0e^{rt}$.

Untuk waktu sembarang pada jadwal diskret, gunakan jumlah periode lengkap $\lfloor nt\rfloor$; selisih eksponen dari $nt$ kurang dari 1, sehingga limit sama.

Rumus kontinu menjelaskan model ideal, bukan ketentuan produk keuangan tertentu. Biaya, perubahan suku bunga, atau penarikan dana memerlukan model tambahan.

### Waktu penggandaan, waktu paruh dan konstanta waktu

Untuk pertumbuhan $k\gt 0$, waktu penggandaan $\tau_d$ memenuhi

```math
e^{k\tau_d}=2,\qquad \tau_d=\frac{\ln2}{k}.
```

Untuk peluruhan $Q(t)=Q_0e^{-ct}$ dengan $c\gt 0$, waktu paruh

```math
\tau_{1/2}=\frac{\ln2}{c}.
```

Konstanta waktu $\tau=1/c$ adalah lamanya hingga kuantitas tinggal $1/e$ dari nilai awal. Jadi $\tau_{1/2}=\tau\ln2$, bukan sama dengan $\tau$.

Misalkan bahan pewarna di suatu wadah berkurang menurut model peluruhan dengan $c=0.2$ per jam, dan jumlah awal 80 gram.

```math
Q(t)=80e^{-0.2t},
\qquad Q(5)=80/e\approx29.43\ \mathrm g.
```

Waktu paruh $5\ln2$ jam dan konstanta waktu 5 jam. Jumlah yang hilang dalam lima jam adalah $80(1-e^{-1})$, sama dengan integral laju kehilangan $cQ(t)$.

### Dua sampel dan pemeriksaan model

Jika $Q(t_0),Q(t_1)\gt 0$, model pertumbuhan proporsional dengan $k$ konstan memperkirakan

```math
k=\frac{\ln[Q(t_1)/Q(t_0)]}{t_1-t_0}.
```

Rasio dalam logaritma tidak berdimensi. Logaritma dari besaran yang masih memiliki satuan bukan penulisan fisika yang konsisten.

Contoh, sebuah kuantitas 50 unit pada waktu 0 dan 75 unit pada waktu 2 jam memberi $k=\ln(3/2)/2$ per jam. Model memprediksi 112.5 unit pada waktu 4 jam. Jika pengukuran aktual pada waktu 4 adalah 100, model konstan tidak cocok tepat pada ketiga sampel.

Laju pertumbuhan relatif $Q'/Q$ perlu tetap konstan jika $Q\gt 0$ dan model eksponensial konstan benar.

### Peluruhan menuju nilai latar

Untuk benda dengan suhu $T(t)$ dan lingkungan bersuhu tetap $M$, model pendinginan Newton adalah

```math
T'(t)=-c(T(t)-M),\quad c\gt 0.
```

Kuantitas yang meluruh adalah selisih suhu $Y=T-M$, bukan suhu mutlak.

```math
T(t)=M+(T_0-M)e^{-ct}.
```

Jika $T_0\gt M$, benda mendingin menuju $M$; jika $T_0\lt M$, benda menghangat menuju $M$. Jika $T_0=M$, suhu tetap sejak awal.

Contoh, minuman pada suhu 80 derajat Celsius diletakkan di ruangan bersuhu 20 derajat Celsius. Setelah 10 menit, suhunya 50 derajat Celsius. Selisih turun dari 60 ke 30 derajat, sehingga $c=\ln2/10$. Prediksi waktu 20 menit adalah

```math
T(20)=20+60\cdot2^{-2}=35.
```

Waktu paruh selisih suhu adalah 10 menit, bukan waktu hingga suhu mutlak menjadi 40 derajat. Model mengandaikan lingkungan tetap dan parameter laju efektif konstan.

Model yang mendekati target $M$ dari bawah memiliki bentuk sama, misalnya $Q'=c(M-Q)$. Jika $Q_0=0$, hasilnya $M(1-e^{-ct})$. Kurva lain dapat tampak mirip, tetapi kemiripan grafik tidak membuktikan persamaan laju yang sama.

### Laju proporsional yang berubah

Jika koefisien laju $k(t)$ kontinu, dengan $Q'=k(t)Q$, gunakan

```math
K(t)=\int_{t_0}^t k(u)\,du.
```

Teorema Fundamental memberi $K'=k$. Maka

```math
(e^{-K}Q)'=e^{-K}(Q'-kQ)=0.
```

Solusi unik:

```math
Q(t)=Q_0e^{\int_{t_0}^tk(u)\,du}.
```

Bentuk Gaussian merupakan contoh: jika $Q'=-2ctQ$ dan $Q(0)=Q_0$, maka $Q(t)=Q_0e^{-ct^2}$. Koefisien $c\gt 0$ memiliki satuan kebalikan waktu kuadrat. Model ini berbeda dari peluruhan dengan konstanta laju relatif tetap.

Jika ada sumber tetap atau berubah, persamaan sederhana $Q'=k(t)Q+s(t)$ masih dapat diselesaikan memakai faktor integrasi (*integrating factor*) $e^{-K(t)}$:

```math
(e^{-K}Q)'=e^{-K}s.
```

Integrasikan dan gunakan $K(t_0)=0$:

```math
Q(t)=e^{K(t)}
\left[Q_0+\int_{t_0}^te^{-K(u)}s(u)\,du\right].
```

Ini penguatan terarah dari model proporsional, bukan kurikulum penuh persamaan diferensial.

### Apitan pertumbuhan dan ketaksamaan Grönwall

Misalkan $f,g$ kontinu pada $[a,b]$, $g\ge0$ dan

```math
f(x)\le C+\int_a^x f(t)g(t)\,dt.
```

Definisikan $H(x)=C+\int_a^x fg$ dan $G(x)=\int_a^x g$. Maka $H'=fg\le Hg$ karena $g\ge0$. Jadi

```math
(e^{-G}H)'=e^{-G}(H'-gH)\le0.
```

Dengan teorema monotoni turunan, $e^{-G(x)}H(x)\le H(a)=C$. Karenanya

```math
f(x)\le H(x)\le Ce^{G(x)}.
```

Hasil ini disebut ketaksamaan Grönwall, nama matematikawan Thomas Hakon Grönwall. Ia membatasi pertumbuhan dari sebuah ketaksamaan integral, bukan menyatakan $f$ sendiri tepat eksponensial.

Jika $C=0$ dan $f\ge0$, langsung diperoleh $f=0$. Ini membantu membuktikan keunikan, misalnya untuk selisih absolut dua solusi yang memenuhi kondisi awal sama.

### Pembacaan model yang disiplin

Peluruhan eksponensial tidak mencapai nol persis pada waktu berhingga jika nilai awal positif. Pertumbuhan eksponensial tanpa batas juga tidak realistis untuk banyak sistem dengan sumber daya terbatas.

Jangan menganggap setiap bentuk peluruhan adalah eksponensial atau setiap grafik yang tampak mendatar membuktikan nilai target yang sama. Model menghubungkan asumsi tertentu dengan konsekuensi yang dapat diuji.

## 8. Perbandingan integral, estimasi jumlah, dan batas kesalahan

### Perkiraan yang dijepit

Untuk $f$ terintegral pada $[a,b]$ dan partisi $P$, integral berada dalam interval $[L(f,P),U(f,P)]$. Jumlah bertanda tempat Riemann $S(P,\xi)$ berada di interval yang sama. Maka

```math
\left|S(P,\xi)-\int_a^bf\right|
\le U(f,P)-L(f,P).
```

Jika model memakai titik tengah antara jumlah bawah dan jumlah atas, yaitu $A_P=(L+U)/2$, galatnya paling banyak $(U-L)/2$. Tetapi ini memerlukan pengetahuan kedua sum tersebut; jangan menyamakan $A_P$ dengan aturan titik tengah Riemann pada setiap subinterval.

Kata galat berarti selisih antara nilai pendekatan dan nilai target. Galat absolut adalah magnitudo selisih. Galat relatif terhadap target $I\ne0$ adalah $|A-I|/|I|$, yang dapat dinyatakan persen. Jika $I=0$, galat relatif ini tidak terdefinisi.

### Batas Lipschitz dan ukuran mesh

Jika $|f(x)-f(y)|\le K|x-y|$, kita telah membuktikan

```math
U-L\le K(b-a)\|P\|.
```

Batas lebih tajam untuk jumlah titik tengah dapat diperoleh langsung. Untuk $I_i=[u,v]$ dan titik tengah $m=(u+v)/2$,

```math
\left|\int_u^v f-f(m)(v-u)\right|
\le K\int_u^v |x-m|\,dx
=\frac K4(v-u)^2.
```

Jumlahkan semua bagian:

```math
|I-S_{\rm mid}|
\le\frac K4\sum_i\Delta_i^2
\le\frac K4(b-a)\|P\|.
```

Ini batas umum untuk fungsi Lipschitz; tidak membutuhkan turunan kedua. Galat aktual dapat lebih kecil.

Contoh, untuk $f(x)=x^2$ pada $[0,2]$, $K=4$. Partisi seragam $n$ bagian memberi $\|P\|=2/n$ dan batas galat titik tengah $4/n$. Untuk menjamin galat kurang dari 0.01, $n=401$ cukup. Batas ini konservatif.

### Aturan trapesium sebagai model interpolasi

Untuk fungsi kontinu $f$, buat fungsi linear bagian $\ell$ yang melewati semua titik sampel ujung partisi. Integral $\ell$ adalah

```math
T(P)=\sum_{i=1}^{n}\frac{f(t_{i-1})+f(t_i)}2\Delta_i.
```

Jika $f$ konveks, grafik berada di bawah ruas garis yang menghubungkan ujung-ujungnya, sehingga $T(P)\ge I$. Jika cekung, arah sebaliknya. Bila fungsi tidak konveks maupun cekung di seluruh interval, tidak ada arah galat universal.

Sebagai contoh, $f(x)=x^2$ pada $[0,2]$ dengan dua subinterval. Jumlah trapesium $T=1/2+5/2=3$. Nilai integral $8/3$. Galat $1/3$ dan tanda positif, sesuai konveksitas.

Untuk model dengan galat interpolasi seragam $|f-\ell|\le E$, batas integral $|I-T|\le E(b-a)$. Batas ini membahas kesalahan model, berbeda dengan kesalahan pembulatan angka.

### Dari dua sampel yang berbeda menjadi perkalian

Ambil dua fungsi kontinu $f,g$ pada $[a,b]$. Kita kadang mengalikan nilai kedua fungsi dari waktu sampel yang sedikit berbeda:

```math
S=\sum_i f(\xi_i)g(\eta_i)\Delta_i,
\qquad \xi_i,\eta_i\in I_i.
```

Ini bukan langsung jumlah Riemann hasil kali. Misalkan $|f|\le M$. Kontinuitas seragam $g$ menunjukkan bahwa untuk mesh cukup kecil,

```math
|g(\eta_i)-g(\xi_i)|\lt 
\frac{\varepsilon}{2(M+1)(b-a)}.
```

Selisih $S$ dari jumlah Riemann hasil kali dengan sampel $\xi_i$ kurang dari $\varepsilon/2$, karena perkalian dengan $f(\xi_i)$ dibatasi oleh $M$ dan total lebar $b-a$. Jumlah Riemann hasil kali sendiri dapat dibuat dalam $\varepsilon/2$ dari integral $fg$. Ketaksamaan segitiga menyelesaikan bukti.

Argumen serupa berlaku untuk $\sum_i\sqrt{f(\xi_i)+g(\eta_i)}\Delta_i$ bila $f,g\ge0$ kontinu. Gunakan kekontinuan seragam fungsi akar pada rentang terbatas, atau ketaksamaan $|\sqrt A-\sqrt B|\le\sqrt{|A-B|}$.

Ini bukan izin mengalikan dua tabel sampel sembarang; kesimpulan menggunakan kedekatan titik sampel dalam setiap subinterval dan kontinuitas seragam.

### Perbandingan integral berujung bergerak

Jika $m\le f\le M$ pada $[a,b]$, maka

```math
m(b-a)\le\int_a^b f\le M(b-a).
```

Untuk fungsi terintegral pada setiap interval $[0,x]$ dan $f(x)\to L$ saat $x\to\infty$, rata-rata akumulasi juga menuju $L$:

```math
\lim_{x\to\infty}\frac1x\int_0^x f(t)\,dt=L.
```

Buktinya, pilih $N$ sehingga $|f(t)-L|\lt \varepsilon/2$ untuk $t\ge N$. Untuk $x\gt N$, pisahkan integral pada $N$:

```math
\left|\frac1x\int_0^x(f(t)-L)\,dt\right|
\le\frac{\left|\int_0^N(f-L)\right|}{x}
+\frac{\varepsilon}{2}\frac{x-N}{x}.
```

Suku pertama menjadi kurang dari $\varepsilon/2$ untuk $x$ cukup besar; suku kedua kurang dari batas tersebut. Hasil terbukti.

Kebalikannya tidak selalu benar. Fungsi $\sin t$ tidak mempunyai limit saat $t\to\infty$, tetapi rata-rata integralnya $(1-\cos x)/x$ menuju nol.

### Perhatikan arti angka

Misalkan sebuah model menghasilkan estimasi 1.201 meter dengan batas galat 0.03 meter. Tidak tepat melaporkan angka tersebut seolah tiga desimal semuanya diketahui. Interval yang dapat dibenarkan adalah $[1.171,1.231]$ meter.

Perhitungan dengan lebih banyak partisi memperbaiki galat integrasi untuk model yang memenuhi syarat. Ia tidak memperbaiki sendiri kesalahan alat ukur atau model yang menggunakan hukum fisika salah.

## 9. Jalur parametrik waktu dan laju komponen

### Mengapa satu grafik tidak cukup

Sebuah lintasan pada bidang tidak selalu dapat ditulis $y=f(x)$. Lingkaran memiliki dua titik dengan koordinat $x$ sama untuk banyak nilai $x$ tertentu. Sebuah benda juga dapat melalui tempat sama beberapa kali pada waktu berbeda.

Representasi parametrik, dari Yunani *para* (di samping) dan *metron* (ukuran), menggunakan variabel tambahan $t$:

```math
\mathbf c(t)=(u(t),v(t)).
```

Simbol tebal menyatakan vektor posisi. Di sini $u$ dan $v$ adalah komponen posisi, bukan simbol untuk kecepatan.

Jika $t$ waktu, maka kecepatan dan percepatan vektor didefinisikan komponen demi komponen:

```math
\mathbf c'(t)=(u'(t),v'(t)),\qquad
\mathbf c''(t)=(u''(t),v''(t)).
```

Batas vektor diukur melalui norma Euclidean $\|(x,y)\|=\sqrt{x^2+y^2}$.

Jika vektor selisih menuju nol dalam norma, setiap komponen menuju nol karena setiap magnitudo komponen tidak lebih besar dari norma. Sebaliknya jika kedua komponen menuju nol, maka norma tidak melebihi jumlah magnitudo komponen, yang juga menuju nol. Karena itu turunan komponen demi komponen ekuivalen dengan definisi limit langsung

```math
\mathbf c'(t)=\lim_{h\to0}
\frac{\mathbf c(t+h)-\mathbf c(t)}h.
```

### Kecepatan, kelajuan sesaat dan perpindahan

Besar kecepatan sesaat adalah norma

```math
\|\mathbf c'(t)\|=\sqrt{u'(t)^2+v'(t)^2}.
```

Jika komponen kecepatan kontinu, posisinya dapat direkonstruksi melalui integral masing-masing komponen:

```math
\mathbf c(t)=\mathbf c(t_0)+
\left(\int_{t_0}^tu'(s)\,ds,\int_{t_0}^tv'(s)\,ds\right).
```

Ini integral dua fungsi biasa secara terpisah, bukan integral garis umum.

Besar perpindahan total adalah norma selisih posisi ujung, bukan jumlah magnitudo perubahan koordinat. Mengintegralkan norma kecepatan untuk memperoleh panjang lintasan umum membutuhkan pembuktian tambahan yang akan dipelajari pada bagian panjang lengkung Calculus II.

### Garis singgung dari vektor turunan

Jika $\mathbf c'(t_0)\ne(0,0)$, garis singgung yang ditentukan oleh parameterisasi adalah

```math
\mathbf c(t_0)+s\mathbf c'(t_0),
\qquad s\in\mathbb R.
```

Bukti arah: vektor sekan dibagi selisih parameter mendekati $\mathbf c'(t_0)$; karena limit ini tidak nol, arah garis sekannya mempunyai limit arah yang ditentukan oleh vektor turunan.

Jika $u'(t_0)\ne0$ dan $u,v$ diferensiabel kontinu lokal, maka $u$ monoton ketat pada lingkungan kecil $t_0$ dan dapat dibalik secara lokal. Dengan menulis $y=f(x)=v(u^{-1}(x))$,

```math
\frac{dy}{dx}=\frac{v'(t)}{u'(t)}.
```

Jika $u'=0$ tetapi $v'\ne0$, garis singgung vertikal. Jika $v'=0$ tetapi $u'\ne0$, horizontal. Jika kedua turunan nol, formula pembagian tidak dapat digunakan; garis singgung geometris mungkin ada ataupun tidak.

Untuk fungsi dua kali diferensiabel pada lingkungan dengan $u'\ne0$, aturan rantai memberi

```math
\frac{d^2y}{dx^2}
=\frac{u'v''-v'u''}{(u')^3}.
```

Ini berbeda dari $v''/u''$.

Pada ujung interval, gunakan turunan satu sisi dan limit sekan relatif domain. Tidak ada jaminan bahwa lintasan melanjut di luar ujung tersebut.

### Contoh lingkaran dan orientasi

Ambil $\mathbf c(t)=(3\cos t,3\sin t)$ pada $[0,2\pi]$.

```math
\mathbf c'(t)=(-3\sin t,3\cos t),\qquad
\|\mathbf c'(t)\|=3.
```

Pada $t=0$, titik $(3,0)$ dengan turunan $(0,3)$; garis singgung vertikal. Pada $t=\pi/2$, titik $(0,3)$ dengan turunan $(-3,0)$; garis singgung horizontal.

Jika $t$ waktu dalam detik, kelajuan 3 meter per detik ketika koordinat dinyatakan meter. Jika $t$ hanya parameter sudut, norma turunan tersebut merupakan panjang perubahan per radian, bukan otomatis kelajuan fisik.

### Reparameterisasi

Reparameterisasi (*reparameterization*) berarti mengganti cara jalur ditelusuri: $\mathbf d(s)=\mathbf c(p(s))$.

Aturan rantai komponen:

```math
\mathbf d'(s)=p'(s)\mathbf c'(p(s)).
```

Jika $p$ meliputi seluruh domain $\mathbf c$, kedua lintasan memiliki himpunan titik yang sama. Jika tidak, $\mathbf d$ mungkin hanya menelusuri sebagian.

Bila $p'(s)\gt 0$, arah gerak dipertahankan secara lokal. Bila $p'(s)\lt 0$, arah dibalik. Bila $p'=0$, vektor turunan baru nol walaupun jalur asli memiliki vektor singgung tidak nol.

Contoh, $\mathbf c(t)=(t,2t)$ dan $p(s)=s^3$. Maka $\mathbf d(s)=(s^3,2s^3)$. Pada 0, $\mathbf d'(0)=(0,0)$, tetapi jalurnya tetap garis $y=2x$.

Sebaliknya $\mathbf c(t)=(t|t|,t^2)$ pada sekitar nol menelusuri $y=|x|$. Turunan vektor pada nol adalah nol; garis singgung geometris tunggal tidak ada karena dua sisi memiliki arah berbeda. Vektor nol tidak membuktikan kelicinan geometri jalur.

### Koordinat polar sebagai parameterisasi

Untuk $r=r(\theta)$ yang diferensiabel, tetapkan

```math
\mathbf c(\theta)=(r(\theta)\cos\theta,r(\theta)\sin\theta).
```

Tuliskan $\mathbf e=(\cos\theta,\sin\theta)$ dan $\mathbf e'=(-\sin\theta,\cos\theta)$. Maka

```math
\mathbf c'=r'\mathbf e+r\mathbf e'.
```

Kedua vektor unit tersebut saling tegak lurus, sehingga $\|\mathbf c'\|^2=(r')^2+r^2$.

Jika penyebut tidak nol, kemiringan garis singgung ialah

```math
\frac{dy}{dx}=
\frac{r'\sin\theta+r\cos\theta}
{r'\cos\theta-r\sin\theta}.
```

Jika $r(\theta_0)=0$ dan $r'(\theta_0)\ne0$, vektor turunan searah $\mathbf e(\theta_0)$. Garis singgung melalui asal dengan arah sudut $\theta_0$.

Syarat $r'\ne0$ penting. Bila kedua $r,r'$ nol, formula vektor memberikan nol dan kita harus menyelidiki limit sekan.

### Sikloid dan titik istimewa

Sikloid (*cycloid*, Yunani *kyklos*, lingkaran) ialah jalur suatu titik pada tepi roda yang menggelinding tanpa slip di atas garis datar. Jika radius $R\gt 0$ dan sudut putar $\theta$, pusat bergerak horizontal sejauh $R\theta$.

Jika titik semula berada tepat di bawah pusat, posisinya

```math
x=R(\theta-\sin\theta),\qquad
y=R(1-\cos\theta).
```

Turunannya

```math
(x',y')=(R(1-\cos\theta),R\sin\theta).
```

Komponen horizontal positif di interior satu lengkungan $0\lt \theta\lt 2\pi$, sehingga grafik memiliki kemiringan $\sin\theta/(1-\cos\theta)$. Di puncak $\theta=\pi$, kemiringan nol. Di ujung $\theta=0$, kedua turunan nol, tetapi limit kemiringan dari kanan divergen karena

```math
\frac{\sin\theta}{1-\cos\theta}
=\frac{\cos(\theta/2)}{\sin(\theta/2)}.
```

Arah garis singgung geometris pada ujung tersebut vertikal. Untuk memeriksa langsung garis sekan, gunakan $x/y=(\theta-\sin\theta)/(1-\cos\theta)\to0$ saat $\theta\to0$ dari kanan, misalnya dengan aturan l'Hôpital: rasio turunan pertama $(1-\cos\theta)/\sin\theta=\tan(\theta/2)\to0$. Di ujung $2\pi$, simetri memberikan arah vertikal juga.

Kita tidak menghitung panjang sikloid di sini. Bentuk turunan mempersiapkan pembahasan panjang lengkung pada tingkat lanjut.

### Dot product, ekstrem jarak dan hubungan dengan teorema Rolle

Jika $\mathbf c,\mathbf d$ diferensiabel, hasil kali titik memiliki aturan turunan

```math
(\mathbf c\cdot\mathbf d)'=
\mathbf c'\cdot\mathbf d+\mathbf c\cdot\mathbf d'.
```

Buktinya dengan mengekspansi komponen dan memakai aturan hasil kali skalar.

Misalkan titik tetap $P$ dan jarak dari $P$ ke $\mathbf c(t)$ mencapai ekstrem di parameter interior $t_0$. Kuadrat jarak $D(t)=\|\mathbf c(t)-P\|^2$ juga mencapai ekstrem. Teorema Fermat dan aturan hasil kali memberi

```math
0=D'(t_0)=2(\mathbf c(t_0)-P)\cdot\mathbf c'(t_0).
```

Jika kedua vektor tidak nol, ruas dari $P$ ke titik ekstrem tegak lurus garis singgung. Klaim ini tidak otomatis berlaku pada ujung parameter atau bila $P$ tepat berada pada jalur.

Untuk dua posisi ujung yang berbeda, tulis $\mathbf d=\mathbf c(b)-\mathbf c(a)\ne0$. Definisikan $h(t)=\det(\mathbf d,\mathbf c(t)-\mathbf c(a))$. Pada kedua ujung $h$ nol. Jika $\mathbf c$ kontinu pada interval tertutup dan diferensiabel pada interior, Rolle memberikan $h'(t_*)=0$ pada suatu titik interior. Jadi $\det(\mathbf d,\mathbf c'(t_*))=0$. Jika kecepatan tidak nol pada setiap titik interior, garis singgung di $t_*$ sejajar garis yang menghubungkan dua posisi ujung.

Kita tidak menganggap hasil ini berlaku untuk lintasan tertutup dengan posisi ujung sama; vektor penghubungnya nol dan arah garis tersebut tidak terdefinisi.

## Latihan bertahap

### A. Luas dan cincin

1. Hitung luas antara $y=3x+1$ dan $y=x+1$ pada $[0,3]$.
2. Hitung luas antara $y=4-x^2$ dan sumbu horizontal dari $x=-3$ hingga $x=3$.
3. Tentukan luas daerah yang dibatasi oleh $y=x^2$ dan $y=2x+3$.
4. Hitung luas daerah yang dibatasi oleh $x=y^2+1$ dan $x=10$, menggunakan irisan horizontal.
5. Ulangi soal 4 dengan irisan vertikal.
6. Hitung luas antara $y=\sqrt{x}$ dan $y=x$ pada $[0,1]$.
7. Lingkaran luar radius 8 sentimeter, lubang konsentris radius 3 sentimeter. Hitung luas cincin melalui integral radius.
8. Tunjukkan dari rumus luas annulus bahwa luas cincin beradius dalam 5 dan luar 5.2 sama dengan keliling radius rata-rata dikali ketebalan.
9. Pelat bundar radius 3 sentimeter mempunyai kerapatan areal $d(\rho)=2\rho$ gram per sentimeter kuadrat. Hitung massa.
10. Sebuah daerah merupakan cincin dengan jari-jari dalam 1 dan luar 2. Jelaskan mengapa irisan vertikal pada $x=0$ tidak merupakan satu interval utuh. Berapa panjang total bagian terisinya?

### B. Model pertumbuhan dan peluruhan

11. Selesaikan $Q'=0.4Q$, $Q(0)=20$. Tentukan waktu penggandaan.
12. Selesaikan $Q'=-0.3Q$, $Q(0)=90$. Tentukan waktu paruh dan konstanta waktu.
13. Selesaikan $Q'=-2Q$, $Q(1)=0$, dan jelaskan mengapa pembuktian tidak boleh membagi dengan $Q$.
14. Selesaikan $Q'=3Q$, $Q(2)=-4$. Verifikasi tanda solusi.
15. Modal hipotetis 100 unit dengan laju nominal 8 persen per tahun. Hitung hasil setelah 2 tahun dengan bunga sederhana, majemuk tahunan, dan model kontinu; tuliskan bentuk tepat.
16. Kuantitas positif 40 unit pada waktu 0 dan 120 unit pada waktu 6 jam. Temukan laju eksponensial konstan dan prediksi pada waktu 12 jam.
17. Jika kuantitas pada soal 16 terukur 300 unit pada jam ke-12, hitung galat absolut prediksi dan jelaskan konsekuensinya.
18. Suhu awal benda 70 derajat Celsius, lingkungan 22 derajat, dan selisih suhu memiliki waktu paruh 8 menit. Prediksi suhu pada menit ke-24.
19. Model pendekatan target memenuhi $Q'=0.5(10-Q)$ dengan $Q(0)=2$. Tentukan fungsi dan waktu saat $Q=8$.
20. Selesaikan $Q'=-4tQ$, $Q(0)=3$. Apakah laju relatif tetap?
21. Selesaikan $Q'=(2+t)Q$, $Q(0)=5$.
22. Selesaikan $Q'=2Q+6$, $Q(0)=1$ dengan faktor integrasi atau pergeseran konstanta; verifikasi.
23. Buktikan bahwa satu-satunya fungsi kontinu yang memenuhi $f(x)=\int_0^xf(t)\,dt$ pada $[0,2]$ adalah nol.
24. Misalkan $f$ kontinu nonnegatif dan $f(x)\le3+\int_0^x2f(t)\,dt$ pada $[0,1]$. Beri batas dari Grönwall.
25. Sebuah model intensitas cahaya memiliki $I(d)=I_0e^{-kd}$, $d$ dalam sentimeter. Setelah 4 sentimeter, intensitas tinggal $1/4$. Cari $k$ dan jarak untuk intensitas tinggal setengah.

### C. Perkiraan dan batas kesalahan

26. Jumlah bawah dan atas suatu fungsi pada partisi adalah 12.1 dan 12.7. Berapa galat maksimum jika memakai titik tengah kedua jumlah sebagai estimasi?
27. Fungsi memenuhi $|f(x)-f(y)|\le6|x-y|$ pada $[0,3]$. Beri batas galat aturan titik tengah untuk partisi seragam $n$.
28. Tentukan $n$ bulat minimal yang memenuhi jaminan batas pada soal 27 agar galat kurang dari 0.01.
29. Untuk $f(x)=x^2+1$ pada $[0,2]$, hitung estimasi titik tengah dengan 2 subinterval dan bandingkan dengan integral tepat.
30. Hitung estimasi trapesium dengan partisi sama pada soal 29, lalu bandingkan dengan hasil tepat. Jelaskan tanda galat.
31. Tabel tinggi pada $x=0,2,3$ adalah 1,3,5. Hitung integral interpolasi linear.
32. Model pada soal 31 menyimpang dari fungsi aktual paling banyak 0.2 di seluruh domain. Berikan rentang integral aktual yang dijamin.
33. Fungsi dibatasi oleh $1+x\le f(x)\le3+x$ pada $[0,2]$. Berikan batas integral.
34. Integral tepat 0, estimasi 0.01. Hitung galat absolut dan jelaskan mengapa galat relatif terhadap target tidak terdefinisi.
35. Buktikan jika $f(t)\to2$ ketika $t\to\infty$ dengan $f$ terintegral pada setiap $[0,x]$, maka rata-rata integralnya menuju 2.
36. Berikan contoh fungsi tidak memiliki limit di tak hingga namun rata-rata integralnya memiliki limit. Buktikan.
37. Jika $f,g$ kontinu pada $[0,1]$ dan $|f|\le5$, bagaimanakah cara membatasi selisih dua jumlah sampel $f(\xi_i)g(\eta_i)$ dan $f(\xi_i)g(\xi_i)$ ketika $\xi_i,\eta_i$ berada dalam subinterval sama?
38. Jelaskan perbedaan galat integrasi numerik dan galat pemodelan menggunakan satu contoh konkret.

### D. Jalur parametrik

39. Untuk $\mathbf c(t)=(t^2,3t)$, tentukan vektor kecepatan, percepatan, dan norma kecepatan pada $t=2$.
40. Tentukan garis singgung jalur soal 39 pada $t=2$.
41. Untuk $\mathbf c(t)=(t^2,t)$, tentukan arah garis singgung pada $t=0$.
42. Untuk $\mathbf c(t)=(t,t^3)$, hitung $dy/dx$ dan $d^2y/dx^2$ pada $t=2$.
43. Untuk $\mathbf c(t)=(2\cos t,2\sin t)$, cari kecepatan pada $t=\pi$ dan garis singgung saat itu.
44. Jalur $\mathbf c(t)=(t,1-t)$ direparametrisasi dengan $p(s)=2-s$. Hitung turunan baru dan jelaskan arah gerak.
45. Jalur garis $\mathbf c(t)=(t,3t)$ direparametrisasi dengan $p(s)=s^5$. Apa yang terjadi pada turunan saat $s=0$? Apakah garis geometris berubah?
46. Jika $\mathbf c(0)=(1,3)$ dan $\mathbf c'(t)=(2t,1-t)$, tentukan $\mathbf c(t)$ dan besar perpindahan dari 0 hingga 2.
47. Untuk kurva polar $r(\theta)=2+\theta$ di sekitar $\theta=0$, tentukan titik, vektor singgung, serta kemiringan pada 0.
48. Sikloid beradius 2 mempunyai parameterisasi yang dipelajari pada teks. Tentukan titik dan vektor singgung pada $\theta=\pi$.
49. Untuk jalur $\mathbf c(t)=(t,t^2)$ dan titik $P=(0,1)$, temukan titik-titik interior yang memenuhi kondisi perlu ekstrem jarak (anggap parameter seluruh real).
50. Untuk $\mathbf c(t)=(t,t^2)$ pada $[0,2]$, cari titik interior tempat garis singgung sejajar sekan antara ujung-ujungnya.

## Pembahasan latihan

### A. Luas dan cincin

1. Grafik pertama berada di atas. Integral $\int_0^3 2x\,dx=9$ satuan luas.

2. Akar di -2 dan 2. Karena fungsi genap, luas

```math
2\left[\int_0^2(4-x^2)\,dx+
\int_2^3(x^2-4)\,dx\right]
=2(16/3+7/3)=46/3.
```

3. Perpotongan $x^2=2x+3$ memberi -1 dan 3. Garis lebih tinggi di antara keduanya. Integrasikan:

```math
\int_{-1}^3(2x+3-x^2)\,dx
=\left[x^2+3x-\frac{x^3}3\right]_{-1}^3
=32/3.
```

4. Perpotongan $y=\pm3$. Luas $\int_{-3}^3(9-y^2)\,dy=36$.

5. Batas vertikal $y=\pm\sqrt{x-1}$ untuk $1\le x\le10$. Luas $\int_1^{10}2\sqrt{x-1}\,dx=\frac43(9)^{3/2}=36$.

6. Pada $[0,1]$, $\sqrt{x}\ge x$. Luas $2/3-1/2=1/6$.

7. $\int_3^8 2\pi\rho\,d\rho=\pi(64-9)=55\pi$ sentimeter kuadrat.

8. Luas $\pi(5.2^2-5^2)=2.04\pi$. Keliling rata-rata $2\pi(5.1)=10.2\pi$, dikali tebal 0.2 menghasilkan $2.04\pi$.

9. $M=\int_0^3 2\rho\cdot2\pi\rho\,d\rho=4\pi(27/3)=36\pi$ gram.

10. Pada $x=0$, bagian terisi adalah $[-2,-1]$ dan $[1,2]$ pada sumbu $y$. Panjang total 1+1=2. Interval dari -2 ke 2 akan memasukkan lubang secara keliru.

### B. Model pertumbuhan dan peluruhan

11. $Q=20e^{0.4t}$. Waktu penggandaan $\ln2/0.4=2.5\ln2$.

12. $Q=90e^{-0.3t}$. Waktu paruh $\ln2/0.3$, konstanta waktu $1/0.3=10/3$.

13. Faktor integrasi $e^{2(t-1)}$ memberi fungsi konstan yang nilai awalnya nol. Jadi $Q=0$ di seluruh interval. Pembagian dengan $Q$ akan tidak sah pada solusi ini.

14. $Q(t)=-4e^{3(t-2)}$. Eksponensial positif, sehingga solusi selalu negatif dan memenuhi nilai awal.

15. Bunga sederhana $100(1+0.08\cdot2)=116$. Majemuk tahunan $100(1.08)^2=116.64$. Kontinu $100e^{0.16}$ unit.

16. $k=\ln(120/40)/6=\ln3/6$ per jam. Prediksi $Q(12)=40e^{2\ln3}=360$ unit.

17. Galat absolut $|360-300|=60$ unit. Dengan pengukuran dianggap tepat, satu laju relatif konstan tidak dapat mencocokkan ketiga sampel secara eksak; perlu memeriksa model atau data.

18. Selisih awal 48. Setelah tiga waktu paruh tersisa 6. Suhu $22+6=28$ derajat Celsius.

19. $Q=10-8e^{-0.5t}$. Untuk $Q=8$, $e^{-0.5t}=1/4$, sehingga $t=2\ln4$.

20. $\int_0^t-4u\,du=-2t^2$. Maka $Q=3e^{-2t^2}$. Laju relatif $-4t$ berubah terhadap waktu.

21. $K(t)=2t+t^2/2$, jadi $Q=5e^{2t+t^2/2}$.

22. Definisikan $Y=Q+3$, maka $Y'=2Y$ dan $Y(0)=4$. Solusi $Q=4e^{2t}-3$. Turunannya $8e^{2t}=2Q+6$ dan $Q(0)=1$.

23. FTC menjamin $f'=f$ dan nilai awal nol. Faktor integrasi $e^{-x}$ menghasilkan turunan nol dan kondisi awal nol, sehingga $f$ identik nol.

24. Gunakan $g(t)=2$, $C=3$. Grönwall memberi $f(x)\le3e^{2x}$.

25. $e^{-4k}=1/4$, sehingga $k=\ln4/4$ per sentimeter. Jarak paruh $\ln2/k=2$ sentimeter.

### C. Perkiraan dan batas kesalahan

26. Titik tengah interval adalah 12.4. Galat maksimum $(12.7-12.1)/2=0.3$.

27. Batas $K(b-a)\|P\|/4=6\cdot3\cdot(3/n)/4=13.5/n$.

28. Syarat $13.5/n\lt 0.01$ berarti $n\gt 1350$. Pilihan bulat minimal menurut batas adalah 1351.

29. Titik tengah 0.5 dan 1.5. Estimasi $(1.25+3.25)\cdot1=4.5$. Integral tepat $\left[x^3/3+x\right]_0^2=14/3$. Galat bertanda $9/2-14/3=-1/6$.

30. Trapesium memberi $(1+2)/2+(2+5)/2=5$. Galat $5-14/3=1/3$. Grafik konveks berada di bawah tali busur linear.

31. Trapesium pertama $(1+3)2/2=4$, kedua $(3+5)1/2=4$. Total 8.

32. Galat paling banyak $0.2\cdot3=0.6$. Integral aktual berada dalam $[7.4,8.6]$.

33. Integral batas bawah $2+2=4$, atas $6+2=8$. Jadi $4\le\int_0^2 f\le8$, jika $f$ terintegral.

34. Galat absolut 0.01. Galat relatif terhadap nol memerlukan pembagian dengan nol dan tidak terdefinisi.

35. Untuk epsilon positif pilih $N$ sehingga $|f(t)-2|\lt \varepsilon/2$ untuk $t\ge N$. Pisahkan pada $N$. Bagian awal setelah dibagi $x$ menuju nol; bagian akhir tidak melampaui $\varepsilon/2$. Maka rata-rata menuju 2.

36. Ambil $f(t)=\cos t$. Fungsi tidak memiliki limit di tak hingga, karena nilai berbeda pada kelipatan genap dan ganjil $\pi$. Rata-rata $\sin x/x\to0$ karena pembilang terbatas.

37. Gunakan kontinuitas seragam $g$ untuk memastikan $|g(\eta_i)-g(\xi_i)|\lt \varepsilon/5$ jika mesh cukup kecil. Selisih jumlah tidak melebihi $\sum_i5(\varepsilon/5)\Delta_i=\varepsilon$ karena panjang domain 1. Batas yang lebih kecil dapat diperoleh dengan memilih toleransi lebih kecil.

38. Misalnya sensor memberi perkiraan laju linear dari dua titik. Galat integrasi adalah selisih antara integrasi numerik model linear dengan integral tepat model itu. Trapesium memberi integral tepat untuk model linear, jadi galat integrasinya nol. Namun laju sesungguhnya mungkin melengkung antara sampel; selisih integral aktual dari integral model merupakan galat pemodelan dan tidak otomatis nol.

### D. Jalur parametrik

39. $\mathbf c'=(2t,3)$ dan $\mathbf c''=(2,0)$. Pada $t=2$ kecepatan $(4,3)$, normanya 5.

40. Titik $(4,6)$. Garis singgung $\mathbf l(s)=(4,6)+s(4,3)$; setara $y-6=\frac34(x-4)$.

41. Vektor turunan $(2t,1)$ menjadi $(0,1)$ pada 0, sehingga garis singgung vertikal $x=0$.

42. Karena $x=t$, $dy/dx=3t^2=12$ pada 2. Turunan kedua $6t=12$ pada 2.

43. Turunan $(-2\sin t,2\cos t)$. Pada $\pi$ titik $(-2,0)$, turunan $(0,-2)$, garis singgung $x=-2$.

44. $\mathbf d(s)=(2-s,s-1)$, turunan $(-1,1)=-\mathbf c'$. Arah gerak dibalik; jika domain reparameterisasi mencakup seluruh domain semula, jejaknya sama.

45. $\mathbf d'=(5s^4,15s^4)$, nol pada 0. Grafik geometris tetap garis $y=3x$. Garis singgung tidak ditentukan oleh vektor nol, tetapi jelas dari jejak garis.

46. Komponen diperoleh dengan FTC:

```math
\mathbf c(t)=(1+t^2,3+t-t^2/2).
```

Posisi akhir $(5,3)$, selisih $(4,0)$, besar perpindahan 4.

47. Pada 0, $r=2,r'=1$. Titik $(2,0)$, vektor singgung $(1,2)$ dan kemiringan 2.

48. Pada $\pi$, titik $(2\pi,4)$, turunan $(4,0)$. Singgung horizontal.

49. Kuadrat jarak $D=t^2+(t^2-1)^2$. Turunan

```math
D'=2t+4t(t^2-1)=2t(2t^2-1).
```

Titik kandidat $t=0,\ \pm1/\sqrt2$, dengan posisi $(0,0)$ dan $(\pm1/\sqrt2,1/2)$. Kondisi perlu tidak otomatis menjamin minimum; sebenarnya titik 0 maksimum lokal dan dua titik lain minimum global dari bentuk kuadrat $D=(t^2-1/2)^2+3/4$.

50. Sekan ujung mempunyai vektor $(2,4)$, kemiringan 2. Vektor singgung $(1,2t)$ mempunyai kemiringan 2 ketika $t=1$, posisi $(1,1)$.

## Evaluasi mandiri

Masing-masing 4 poin; maksimum 40, target penguasaan 32. Pada soal pembuktian sertakan hipotesis, langkah, dan kesimpulan.

1. Hitung luas antara $y=x^2$ dan $y=x+2$ pada $[-2,3]$. Tentukan semua titik perpotongan dalam domain.
2. Jelaskan melalui apitan partisi radius mengapa massa cincin dengan kerapatan kontinu radial $d(\rho)$ adalah integral $\int_r^R 2\pi\rho d(\rho)\,d\rho$. Hitung jika $r=1,R=3,d(\rho)=1+\rho$.
3. Kuantitas pada waktu 0 sebesar 64 dan pada waktu 6 menit sebesar 16. Temukan model eksponensial, waktu paruh, dan konstanta waktu.
4. Selesaikan $Q'=-(1+t)Q$, $Q(0)=2$, dengan faktor integrasi. Buktikan tidak ada solusi lain dengan kondisi awal yang sama.
5. Sebuah suhu awal 65 derajat Celsius, lingkungan 25, setelah 5 menit suhu 45. Model pendinginan Newton berlaku. Prediksi suhu pada menit ke-15 dan nyatakan asumsi.
6. Untuk $f(x)=x^2$ pada $[-1,2]$, tentukan sebuah konstanta Lipschitz dan jumlah partisi seragam yang menjamin galat titik tengah kurang dari 0.01 menurut batas yang dibuktikan.
7. Sensor laju mengukur 2,5,4 pada waktu berturut-turut 0,1,3 menit. Hitung integral interpolasi linear dan interval galat jika fungsi aktual menyimpang paling banyak 0.5.
8. Untuk $\mathbf c(t)=(t^2-1,t^3)$, tentukan vektor turunan, garis singgung pada $t=1$, serta jelaskan apa yang gagal pada $t=0$.
9. Reparameterisasi $\mathbf c(t)=(2t,t^2)$ dengan $p(s)=s^3$. Hitung turunan pada $s=1$ dan $s=0$. Apakah jejak berubah jika domain kedua parameter seluruh real?
10. Buktikan melalui Teorema Rolle bahwa sebuah jalur reguler dengan posisi ujung berbeda mempunyai singgung interior sejajar sekan ujung, lalu nyatakan dua hipotesis yang tidak boleh dihilangkan.

## Pembahasan evaluasi

1. Perpotongan $x^2=x+2$ mempunyai akar -1 dan 2. Parabola lebih tinggi pada bagian luar, garis lebih tinggi di antara keduanya. Dengan $H=x^3/3-x^2/2-2x$,

```math
A=[H]_{-2}^{-1}-[H]_{-1}^{2}+[H]_{2}^{3}
=\frac{11}{6}+\frac92+\frac{11}{6}
=\frac{49}{6}.
```

2. Pada setiap annulus kecil, massa diapit oleh minimum dan maksimum kerapatan dikali luas annulus tepat, yaitu $2\pi$ kali radius tengah kali ketebalan. Kontinuitas seragam membuat selisih apitan total menuju nol. Jumlah sampel radius tengah menuju integral yang diberikan.

```math
M=2\pi\int_1^3(\rho+\rho^2)\,d\rho
=2\pi\left[\frac{\rho^2}{2}+\frac{\rho^3}{3}\right]_1^3
=\frac{76\pi}{3}.
```

3. $16/64=1/4=e^{-6c}$, sehingga $c=\ln4/6=\ln2/3$ per menit. Model $64e^{-(\ln2)t/3}$. Waktu paruh 3 menit; konstanta waktu $3/\ln2$ menit.

4. $K(t)=-t-t^2/2$. Definisikan $G=e^{-K}Q$; turunan $G'=e^{-K}(Q'-K'Q)$ nol. Maka $G(t)=G(0)=2$, sehingga $Q=2e^{-t-t^2/2}$. Setiap solusi dengan kondisi awal yang diberikan harus memenuhi kesamaan tersebut, jadi unik.

5. Selisih awal 40, setelah 5 menit 20, sehingga waktu paruh selisih 5 menit. Setelah 15 menit, selisih $40/8=5$. Suhu prediksi 30 derajat Celsius. Asumsinya suhu lingkungan konstan, pendinginan proporsional pada selisih suhu, koefisien tetap, tanpa sumber kalor tambahan.

6. $|x^2-y^2|=|x-y||x+y|\le4|x-y|$, sehingga $K=4$. Panjang domain 3, mesh $3/n$. Batas titik tengah $K(b-a)\|P\|/4=9/n$. Untuk kurang dari 0.01, pilih $n\gt 900$, misalnya 901.

7. Trapesium pertama $(2+5)1/2=3.5$, kedua $(5+4)2/2=9$. Total 12.5. Batas galat $0.5\cdot3=1.5$, jadi interval terjamin $[11,14]$ dalam satuan akumulasi yang sesuai.

8. Turunan $(2t,3t^2)$. Pada 1 titik $(0,1)$, turunan $(2,3)$, garis singgung $y-1=(3/2)x$. Pada 0 turunan keduanya nol sehingga prosedur vektor tidak menentukan arah. Jejak sekan di dekat 0 memiliki arah mendatar karena $y/(x+1)=t$ ketika $t\ne0$; garis singgung geometrisnya $y=0$ meskipun parameterisasi tidak reguler di nol.

9. $\mathbf d(s)=(2s^3,s^6)$, turunan $(6s^2,6s^5)$. Pada 1 vektor $(6,6)$; pada 0 vektor nol. Karena $s^3$ meliputi seluruh bilangan real, kedua jejak sama. Kecepatan berubah dan nol pada 0.

10. Ambil $\mathbf d=\mathbf c(b)-\mathbf c(a)\ne0$ dan $h(t)=\det(\mathbf d,\mathbf c(t)-\mathbf c(a))$. Kontinuitas pada interval tertutup dan diferensiabilitas di interior menjamin Rolle berlaku, karena $h(a)=h(b)=0$. Maka $\det(\mathbf d,\mathbf c'(t_*))=0$ pada interior. Regularitas $\mathbf c'(t)\ne0$ menjamin arah singgung benar-benar ada. Hipotesis penting: posisi ujung berbeda, turunan vektor interior tidak nol, serta syarat kontinuitas dan diferensiabilitas Rolle.

### Remediasi

- Soal 1–2: ulangi batas daerah, titik perpotongan, dan kontribusi radial.
- Soal 3–5: bedakan konstanta waktu, paruh, nilai latar, dan kondisi awal.
- Soal 6–7: tuliskan syarat batas galat secara eksplisit sebelum memilih partisi.
- Soal 8–10: pisahkan parameter, koordinat, vektor turunan, dan sifat geometris jejak.

## Kredit sumber dan batas cakupan

- R3 Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi diperluas 1998, Bab XIV hlm. cetak 150–174: kapitalisasi sederhana/majemuk, laju relatif, pendinginan, konstanta waktu, peluruhan, pendekatan target, parameter dari data. Bab XIX hlm. 210–226: luas melalui irisan, annulus, perhitungan integral dan pembatasan domain. Bagian volume dan integral tak wajar dari latihan tidak diklaim selesai di sini.
- R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 13 hlm. 253–281, lampiran 282–284 dan Bab 14 hlm. 285–302: jumlah Riemann, perbandingan galat, integral berujung bergerak, FTC dan produk dari sampel berbeda. Bab 18 hlm. 351–362, khususnya soal 17–28 pada hlm. 355–356: limit kapitalisasi, persamaan proporsional, nilai awal, pendinginan, persamaan integral dan ketaksamaan Grönwall. Bab 12 lampiran hlm. 244–252: representasi parametrik, limit vektor, turunan, aturan rantai, singgung, koordinat polar, sikloid, ekstrem jarak dan Rolle geometris. Bagian ini tidak mengklaim penyelesaian panjang lengkung umum.
- R7 Richard Courant dan Herbert Robbins, *What Is Mathematics?*, edisi kedua (1996), Bab VIII §7 hlm. 453–458, 460–461 (ditelaah dalam pemetaan sumber domain): persamaan perubahan proporsional, pertumbuhan, peluruhan dan konteks mekanika diferensial; suplemen hlm. 464–466: pendekatan integral dan batas penafsiran. Teori orbit planet serta persamaan osilasi dengan redaman secara lengkap tidak diklaim dibahas.

Naskah ditulis dengan contoh dan latihan baru. Bagian ini mencakup CI11.06–CI11.09. Audit batas validitas dan penilaian lintas bab (CI11.10–CI11.11) mengikuti pada bagian selanjutnya. Teknik volume, luas permukaan dan panjang lengkung umum berada pada Calculus II.
