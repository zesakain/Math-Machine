# Bab 21.1 A — Persamaan diferensial orde pertama

Dalam kalkulus sebelumnya, kita sering diberi fungsi lalu mencari turunannya. Persamaan diferensial membalik persoalan itu: hubungan antara fungsi dan turunannya diketahui, tetapi fungsi yang memenuhinya perlu ditentukan.

Banyak besaran yang berubah terhadap waktu dapat dijelaskan dengan cara ini. Kita mulai dari persamaan skalar orde pertama, bukan sistem banyak variabel.

## 1. Definisi, klasifikasi dan verifikasi solusi

### Apa yang disebut persamaan diferensial?

Persamaan diferensial adalah persamaan yang melibatkan fungsi tak diketahui beserta satu atau lebih turunannya.

Contoh:

```math
y'(t)=3y(t).
```

Kita mencari fungsi real $y$ pada suatu interval, bukan sekadar satu nilai bilangan. Misalnya $y(t)=e^{3t}$ memenuhi persamaan karena turunannya $3e^{3t}=3y(t)$.

Istilah *diferensial* merujuk pada perbedaan atau perubahan. Persamaan diferensial menyatakan hukum perubahan dari besaran tak diketahui.

### Persamaan biasa dan parsial

Dalam persamaan diferensial biasa (*ordinary differential equation*, ODE), fungsi tak diketahui bergantung pada satu variabel bebas dan turunannya adalah turunan biasa.

Contoh $y''(t)+2y'(t)-y(t)=0$.

Dalam persamaan diferensial parsial (*partial differential equation*, PDE), fungsi tak diketahui bergantung pada beberapa variabel bebas; persamaan melibatkan turunan parsial. Contoh $u_t=u_{xx}$ untuk $u(x,t)$.

Persamaan skalar berarti hanya satu fungsi keluaran yang sedang dicari. Sistem persamaan diferensial melibatkan beberapa fungsi keluaran sekaligus dan dibahas kemudian.

### Orde dan derajat

Orde adalah tingkat turunan tertinggi yang benar-benar muncul dalam persamaan.

- $y'+y^2=0$ berorde satu.
- $y''+y'=t$ berorde dua.
- $(y^{(3)})^2+y=0$ berorde tiga.

Derajat, bila persamaan berbentuk polinomial dalam turunan-turunannya, adalah pangkat tertinggi dari turunan orde tertinggi dalam bentuk polinomial tersebut.

Persamaan $(y'')^3+y'=0$ berorde dua dan berderajat tiga.

Untuk $\sin(y')=y$, orde satu, tetapi derajat polinomial dalam turunan tidak terdefinisi secara langsung. Menghilangkan fungsi nonlinear melalui transformasi yang mengubah himpunan solusi tidak boleh dianggap sekadar perubahan bentuk yang selalu ekuivalen. Misalnya menguadratkan persamaan akar dapat menambah solusi yang tidak memenuhi tanda awal.

### Persamaan linear

ODE skalar linear orde $n$ berbentuk

```math
a_n(t)y^{(n)}+\cdots+a_1(t)y'+a_0(t)y=b(t).
```

Koefisien dan ruas kanan hanya bergantung pada variabel bebas. Fungsi tak diketahui dan turunannya muncul berpangkat satu tanpa dikalikan satu sama lain.

Pada interval kerja, koefisien turunan tertinggi $a_n(t)$ harus tidak nol jika kita ingin memakai bentuk standar yang telah dibagi olehnya.

Contoh $t^2y''+(1+t)y'+y=\cos t$ linear orde dua pada interval tidak memuat nol.

Persamaan $(y')^2+y=0$, $y'+\sin y=t$ dan $yy'=1$ nonlinear, walaupun masing-masing berorde satu.

Kata *linear* berasal dari Latin *linea*, garis. Dalam konteks persamaan, ia merujuk pada linearitas operator terhadap fungsi $y$, bukan bahwa grafik solusi pasti garis lurus.

Persamaan linear disebut homogen bila ruas kanan nol. Persamaan linear tak homogen memiliki ruas kanan bukan identik nol.

### Verifikasi, keluarga solusi dan masalah nilai awal

Solusi pada interval $I$ adalah fungsi dengan regularitas yang dibutuhkan dan memenuhi persamaan pada setiap titik interval.

Untuk $y'+2y=0$, keluarga $y=Ce^{-2t}$ memenuhi persamaan untuk setiap konstanta real $C$. Diferensiasi memberi $y'=-2Ce^{-2t}$.

Jika ditambahkan syarat $y(0)=5$, kita mempunyai masalah nilai awal (*initial value problem*, IVP). Substitusi $t=0$ menunjukkan $C=5$.

Ingat bahwa penyelesaian persamaan diferensial dan pembuktian bahwa **semua** solusi telah ditemukan adalah dua hal berbeda.

Sebagai contoh, $y(t)=\sin t$ memenuhi $(y')^2+y^2=1$ karena $\cos^2 t+\sin^2t=1$. Tetapi $y(t)=1$ dan $y(t)=\cos t$ juga memenuhi. Persamaan ini nonlinear; satu solusi terverifikasi tidak memberi dasar untuk mengklaim solusi unik.

### Domain dan pembagian

Pertimbangkan $t y'+y=2$.

Untuk $t\ne0$, kita dapat membaginya dengan $t$. Tetapi di $t=0$, persamaan asli masih mempunyai makna: ia mengharuskan $y(0)=2$ jika solusi melintasi nol dan terdiferensialkan di sana.

Setelah pembagian, titik nol hilang dari domain. Karena itu solusi pada interval $(0,\infty)$ dan $(-\infty,0)$ perlu dipertimbangkan terpisah, dan kelanjutan ke nol memerlukan pemeriksaan persamaan asal.

## 2. Persamaan terpisahkan, otonom dan solusi kesetimbangan

### Definisi dan pembuktian metode

Persamaan orde pertama terpisahkan memiliki bentuk

```math
y'=p(t)q(y).
```

Jika $q(y(t))\ne0$ pada interval kerja, definisikan primitif $Q(y)$ dengan $Q'(y)=1/q(y)$ pada cabang terkait, dan primitif $P(t)$ dengan $P'=p$.

Aturan rantai memberi

```math
\frac{d}{dt}Q(y(t))=\frac{y'(t)}{q(y(t))}=p(t).
```

Integrasi menghasilkan

```math
Q(y(t))=P(t)+C.
```

Notasi $dy/q(y)=p(t)\,dt$ adalah cara ringkas untuk menunjukkan identitas yang dibenarkan oleh aturan rantai ini. Kita tidak memperlakukan simbol diferensial sebagai pecahan bebas tanpa alasan.

Bila relasi implisit dapat dibalik pada cabang yang dipilih, kita memperoleh solusi eksplisit. Jika tidak, relasi implisit masih dapat mendefinisikan solusi pada bagian yang sesuai.

### Contoh: pertumbuhan atau peluruhan

Misalkan $y'=\alpha y$ dengan $\alpha$ real konstan.

Untuk solusi bukan nol pada interval kerja, bagi dengan $y$ dan gunakan primitif $1/y$:

```math
\ln|y(t)|=\alpha t+K.
```

Eksponensiasi memberi $|y(t)|=e^K e^{\alpha t}$. Karena solusi kontinu dan tidak melalui nol pada interval ini, tandanya tetap. Serap tanda ke konstanta $C\ne0$:

```math
y(t)=Ce^{\alpha t}.
```

Solusi $y=0$ hilang saat kita membagi oleh $y$, sehingga harus diperiksa terpisah. Ia memang memenuhi persamaan. Akibatnya keluarga lengkap adalah $Ce^{\alpha t}$ untuk seluruh $C\in\mathbb R$.

Bukti kelengkapan bisa diberikan tanpa membagi: $(e^{-\alpha t}y)'=0$, sehingga hasil kali ini konstan pada interval. Ini juga menunjukkan solusi nilai awal unik, termasuk ketika nilai awal nol.

Jika $\alpha\lt 0$, solusi bukan nol mengecil besar mutlaknya menuju nol untuk $t\to+\infty$. Jika $\alpha\gt 0$, besar mutlaknya meningkat. Jika $\alpha=0$, solusi konstan.

Untuk syarat $y(t_0)=y_0$, gunakan bentuk

```math
y(t)=y_0 e^{\alpha(t-t_0)}.
```

### Persamaan otonom dan kesetimbangan

Persamaan otonom orde pertama berbentuk $y'=q(y)$: ruas kanan tidak bergantung secara eksplisit pada waktu.

Kata *otonom* berasal dari Yunani *autos* (sendiri) dan *nomos* (aturan). Hukum laju perubahan bergantung pada keadaan, bukan langsung pada jam.

Jika $q(y_*)=0$, fungsi konstan $y(t)=y_*$ adalah solusi kesetimbangan. Ia harus dicatat sebelum membagi dengan $q(y)$.

Contoh

```math
y'=y(1-y).
```

Ada dua fungsi kesetimbangan, $y=0$ dan $y=1$.

Pada cabang selain keduanya, pecahan parsial memberi

```math
\frac1{y(1-y)}=\frac1y+\frac1{1-y}.
```

Maka

```math
\ln\left|\frac{y}{1-y}\right|=t+C.
```

Serap tanda ke konstanta rasio, lalu selesaikan untuk $y$. Untuk cabang nonkesetimbangan,

```math
y(t)=\frac1{1+K e^{-t}},
```

dengan konstanta real $K\ne0$ dan interval tidak memuat nol penyebut. Nilai $K=0$ memberikan kesetimbangan $y=1$, sedangkan kesetimbangan nol perlu ditambahkan secara terpisah.

Jika $y(t_0)=y_0$ dan $y_0\ne0$, kita dapat menulis

```math
y(t)=\frac1{1+(1/y_0-1)e^{-(t-t_0)}}.
```

Bila $0\lt y_0\lt 1$, solusi meningkat menuju 1. Bila $y_0\gt 1$, ia menurun menuju 1 saat $t$ meningkat. Penyebut harus diperiksa jika kita memperpanjang solusi ke waktu lampau. Untuk $y_0\lt 0$, penyebut dapat mencapai nol pada waktu hingga.

### Kelestarian cabang dan ketunggalan

Bila $q$ kontinu terdiferensialkan dekat $y_*$, dan $q(y_*)=0$, solusi yang melalui $y_*$ tidak dapat meninggalkan kesetimbangan pada lingkungan waktu kecil.

Buktinya: untuk solusi $y(t_0)=y_*$, teorema nilai rata-rata memberi $|q(y)-q(y_*)|\le L|y-y_*|$ dalam lingkungan nilai dengan turunan $q'$ terbatas oleh $L$.

Pada interval kecil $|t-t_0|\le\delta$ yang solusinya tetap di lingkungan nilai tersebut, definisikan $M=\max |y(t)-y_*|$. Integrasi ODE memberi $|y(t)-y_*|\le L\delta M$, sehingga $M\le L\delta M$. Pilih $\delta$ dengan $L\delta\lt 1$, maka $M=0$.

Jika dua solusi otonom $y_1,y_2$ memiliki nilai awal yang sama dan $q'$ terbatas di sekitar nilai bersama, argumen identik untuk $|y_1-y_2|$ membuktikan ketunggalan lokal. Dengan pengulangan pada interval pertemuan, solusi tidak dapat berpindah bebas dari satu cabang ke cabang lain selama kondisi tersebut berlaku.

Tetapi untuk $y'=2\sqrt{|y|}$, ruas kanan tidak mempunyai turunan terbatas dekat nol. Dua solusi IVP $y(0)=0$ pada $t\ge0$ adalah

```math
y(t)=0,\qquad y(t)=t^2.
```

Lebih umum, untuk setiap $T\ge0$, solusi dapat tetap nol sampai $T$, kemudian menjadi $(t-T)^2$. Kedua bagian menyambung dengan turunan nol pada $T$.

Maka pemisahan harus memperhatikan akar $q$, kontinuitas, dan kemungkinan penggabungan cabang. Ketunggalan tidak boleh diasumsikan dari bentuk simbol saja.

### Contoh interval maksimal

Selesaikan $y'=y^2$, $y(0)=1$.

Di cabang bukan nol,

```math
-\frac1y=t+C.
```

Syarat awal memberi $C=-1$, sehingga $y=1/(1-t)$. Interval maksimal yang memuat nol adalah $(-\infty,1)$. Di $t=1$, fungsi divergen dan tidak dapat dilanjutkan sebagai solusi real berhingga.

Walaupun ekspresi juga terdefinisi pada $(1,\infty)$, potongan itu bukan kelanjutan melalui singularitas.

## 3. Persamaan linear orde pertama dan faktor integral

### Bentuk standar

Pada interval $I$ dengan $a(t)\ne0$, persamaan $a(t)y'+b(t)y=c(t)$ dapat dibagi oleh $a(t)$ menjadi

```math
y'+p(t)y=q(t).
```

Andaikan $p$ dan $q$ kontinu pada interval $I$.

Bentuk linear ini belum tentu terpisahkan. Kita akan mengubah ruas kiri menjadi turunan satu hasil kali.

### Menurunkan faktor integral

Carilah fungsi $\mu(t)\ne0$ sehingga

```math
(\mu y)'=\mu(y'+py).
```

Dari aturan hasil kali, ruas kiri $\mu y'+\mu' y$. Jadi kita membutuhkan $\mu'=p\mu$.

Definisikan, untuk titik tetap $t_0\in I$,

```math
\mu(t)=\exp\left(\int_{t_0}^t p(s)\,ds\right).
```

Fungsi ini positif dan $\mu'=p\mu$. Ia disebut faktor integral (*integrating factor*) karena perkaliannya membuat persamaan dapat diintegralkan langsung.

Kalikan bentuk standar dengan $\mu$:

```math
(\mu y)'=\mu q.
```

Integralkan dari $t_0$ ke $t$. Karena $\mu(t_0)=1$, untuk nilai awal $y(t_0)=y_0$ kita memperoleh

```math
\boxed{
y(t)=\frac{y_0+\int_{t_0}^t\mu(s)q(s)\,ds}{\mu(t)}.
}
```

Ini berlaku pada seluruh interval $I$ yang terhubung dan memenuhi kontinuitas koefisien. Penyebut $\mu(t)$ tidak pernah nol.

Untuk memverifikasi, tulis $\mu(t)y(t)=y_0+\int_{t_0}^t \mu(s)q(s)ds$, lalu diferensiasi dan bagi dengan $\mu$.

### Eksistensi dan ketunggalan

Rumus tersebut benar-benar mendefinisikan solusi untuk setiap nilai awal dan semua titik dalam interval, karena integral fungsi kontinu ada. Ini membuktikan eksistensi.

Untuk ketunggalan, misalkan $y_1,y_2$ keduanya memenuhi ODE dengan nilai awal sama. Selisih $w=y_1-y_2$ memenuhi $w'+pw=0$ dan $w(t_0)=0$. Maka $(\mu w)'=0$, sehingga $\mu w$ konstan nol. Karena $\mu\gt 0$, diperoleh $w=0$ pada seluruh interval.

Jadi solusi linear unik pada interval kontinuitas koefisien. Kita tidak memerlukan argumen pembagian dengan fungsi tak diketahui atau mengabaikan solusi kesetimbangan.

### Contoh faktor integral berubah

Selesaikan

```math
y'+\frac3t y=t,\qquad t\gt 0.
```

Ambil faktor $\mu=t^3$, karena $\mu'=3t^2=(3/t)\mu$.

```math
(t^3y)'=t^4.
```

Integrasi memberi

```math
t^3y=\frac{t^5}{5}+C,\qquad
y(t)=\frac{t^2}{5}+\frac C{t^3}.
```

Jika $y(1)=2$, maka $C=2-1/5=9/5$.

Pada interval negatif, faktor positif dari definisi dapat berupa $|t|^3$, tetapi kelipatan bukan nol $t^3$ juga memenuhi aturan faktor integral di sana. Konstanta solusi pada dua interval tidak perlu sama.

### Contoh dengan integral tak elementer

Untuk

```math
y'+2ty=1,\qquad y(0)=0,
```

faktor integral $e^{t^2}$ memberi

```math
y(t)=e^{-t^2}\int_0^t e^{s^2}\,ds.
```

Ini sudah merupakan solusi lengkap yang terdefinisi. Tidak diperlukan primitif elementer dari $e^{s^2}$.

Diferensiasi langsung memberi $y'=-2ty+1$, dan nilai awal nol. Bentuk integral bukan tanda bahwa penyelesaian gagal.

### Koefisien yang lenyap

Kembali ke $ty'+y=2$. Pada interval tidak memuat nol, solusi adalah $y=2+C/t$.

Agar solusi dapat kontinu di $t=0$, konstanta pada kedua sisi harus nol, sehingga satu-satunya solusi yang kontinu melintasi nol adalah $y=2$. Persamaan asal terverifikasi di nol maupun titik lain.

Teorema umum untuk bentuk standar hanya berlaku pada interval dengan koefisien kontinu; perilaku di titik singular perlu pemeriksaan tambahan.

## 4. Koefisien konstan, respons tetap dan transien

### Persamaan konstanta yang dipaksa secara tetap

Pertimbangkan

```math
y'+\alpha y=\beta
```

dengan $\alpha,\beta$ konstanta real.

Jika $\alpha\ne0$, terdapat solusi konstan $y_*=\beta/\alpha$. Ini kesetimbangan sistem. Letakkan $w=y-y_*$, maka $w'=-\alpha w$.

Untuk nilai awal $y(t_0)=y_0$,

```math
\boxed{
y(t)=\frac{\beta}{\alpha}
+\left(y_0-\frac{\beta}{\alpha}\right)e^{-\alpha(t-t_0)}.
}
```

Bagian pertama adalah respons tetap, bagian kedua disebut transien karena menangkap pengaruh keadaan awal yang dapat berubah terhadap waktu.

Kata *transien* berasal dari Latin *transire*, berlalu. Tetapi apakah bagian itu benar-benar berlalu bergantung pada parameter.

- Jika $\alpha\gt 0$, transien menuju nol ketika $t\to+\infty$.
- Jika $\alpha\lt 0$, transien bertumbuh kecuali koefisiennya nol.
- Jika $\alpha=0$, rumus $\beta/\alpha$ tidak sah. Persamaan menjadi $y'=\beta$, sehingga $y=y_0+\beta(t-t_0)$.

Kesetimbangan stabil asimtotik untuk $\alpha\gt 0$ dalam model ini: setiap perturbasi awal menyusut ke nol. Untuk $\alpha\lt 0$, kesetimbangan tidak stabil karena perturbasi bertambah.

### Contoh suhu ruang

Misalkan suhu benda kecil $T(t)$ mengikuti model pendinginan/pemanasan

```math
T'=-k(T-T_a),\qquad k\gt 0,
```

dengan suhu lingkungan $T_a$ konstan.

Jika $T_a=20$°C, $T(0)=80$°C, maka

```math
T(t)=20+60e^{-kt}.
```

Jika suhu pada $t=5$ menit adalah $50$°C, maka $50-20=60e^{-5k}$, sehingga $k=(\ln2)/5$ per menit.

Konstanta waktu $\tau=1/k$ adalah waktu agar besar selisih suhu turun menjadi $1/e$ kali nilai awal. Waktu paruh untuk selisih suhu adalah $\ln2/k$, bukan $\tau$.

Model ini mengasumsikan suhu lingkungan tetap dan koefisien perpindahan efektif konstan.

### Persamaan dengan koefisien depan selain satu

Untuk persamaan

```math
b y'+a y=g,
```

dengan konstanta $a,b,g$, jika $b\ne0$ kita bagi untuk mendapat $\alpha=a/b,\ \beta=g/b$.

Jika $a\ne0$, kesetimbangan $g/a$ dan solusi memuat $e^{-(a/b)(t-t_0)}$. Apabila $a/b\gt 0$, transien meluruh. Tanpa syarat tanda ini, kita tidak dapat menyatakan solusi mendekati kesetimbangan.

Jika $a=0,b\ne0$, solusi linear $y=y_0+(g/b)(t-t_0)$.

Jika $b=0$, persamaan tidak lagi memuat turunan: $ay=g$. Jika $a\ne0$, ia menentukan fungsi konstan $g/a$; jika $a=0,g\ne0$, tidak ada solusi; jika $a=g=0$, semua fungsi memenuhi identitas nol. Kasus ini bukan ODE orde pertama yang reguler.

## 5. Paksaan sinusoidal, metode siklik dan fase

### Dua integral berpasangan

Pertimbangkan konstanta real $p,\omega$. Pada integral berhingga dengan batas awal tetap $t_0$, definisikan

```math
S(t)=\int_{t_0}^t e^{ps}\sin(\omega s)\,ds,\qquad
C(t)=\int_{t_0}^t e^{ps}\cos(\omega s)\,ds.
```

Untuk $\omega\ne0$, integrasi parsial memberi

```math
S(t)=\left[-\frac{e^{ps}\cos(\omega s)}{\omega}\right]_{t_0}^t
+\frac p\omega C(t),
```

```math
C(t)=\left[\frac{e^{ps}\sin(\omega s)}{\omega}\right]_{t_0}^t
-\frac p\omega S(t).
```

Kedua persamaan linear dalam $S,C$. Menyelesaikannya memberi rumus primitif, dengan konstanta integrasi yang sesuai:

```math
\int e^{pt}\sin(\omega t)\,dt=
\frac{e^{pt}}{p^2+\omega^2}[p\sin(\omega t)-\omega\cos(\omega t)]+K,
```

```math
\int e^{pt}\cos(\omega t)\,dt=
\frac{e^{pt}}{p^2+\omega^2}[p\cos(\omega t)+\omega\sin(\omega t)]+K.
```

Verifikasi kedua rumus melalui diferensiasi: suku silang saling menghapus, menyisakan $e^{pt}\sin(\omega t)$ atau $e^{pt}\cos(\omega t)$.

Jika $\omega=0$ dan $p\ne0$, integral sinus nol dan integral kosinus $e^{pt}/p+K$. Bila $p=\omega=0$, integral sinus konstanta dan integral kosinus $t+K$. Jadi penyebut $p^2+\omega^2$ nol hanya pada kasus degenerat yang ditangani langsung.

Menggunakan integral berhingga pada proses siklik membantu menghindari pencampuran konstanta integrasi dari kedua persamaan. Konstanta ditambahkan pada rumus primitif akhir, bukan diabaikan saat menyatakan kesamaan umum.

### Persamaan sinusoidal dengan koefisien konstan

Ambil

```math
y'+\alpha y=F\sin(\omega t),\qquad \omega\gt 0.
```

Faktor integral $e^{\alpha t}$ memberi

```math
(e^{\alpha t}y)'=F e^{\alpha t}\sin(\omega t).
```

Dari rumus integral siklik,

```math
\boxed{
y(t)=\frac{F}{\alpha^2+\omega^2}
\bigl(\alpha\sin(\omega t)-\omega\cos(\omega t)\bigr)+Ce^{-\alpha t}.
}
```

Suku sinusoidal adalah satu solusi khusus; suku eksponensial adalah seluruh keluarga solusi homogen.

Nilai awal menentukan $C$. Misalnya jika $t_0=0$, berarti $y(0)=-F\omega/(\alpha^2+\omega^2)+C$, sehingga $C=y_0+F\omega/(\alpha^2+\omega^2)$.

Konstanta transien tidak boleh dibuang ketika syarat awal belum diperhitungkan. Ia hanya dapat diabaikan sebagai pendekatan waktu panjang jika $\alpha\gt 0$ dan toleransi galat membolehkannya.

### Amplitudo dan fase dalam model

Untuk $F\gt 0$, definisikan $R=F/\sqrt{\alpha^2+\omega^2}$, dan sudut $\phi\in(0,\pi)$ yang memenuhi

```math
\cos\phi=\frac{\alpha}{\sqrt{\alpha^2+\omega^2}},\qquad
\sin\phi=\frac{\omega}{\sqrt{\alpha^2+\omega^2}}.
```

Maka solusi khusus

```math
y_{\rm tetap}(t)=R\sin(\omega t-\phi).
```

Kata *amplitudo* berasal dari Latin *amplitudo*, keluasan atau besar; di sini menunjukkan simpangan maksimum dari nilai tengah. *Fase* dari Yunani *phasis*, penampakan, menunjukkan posisi dalam siklus.

Untuk $\alpha\gt 0$, fase $\phi$ berada antara nol dan $\pi/2$, sehingga respons tetap tertunda secara fase terhadap paksaan. Rumus dengan $\tan\phi=\omega/\alpha$ saja tidak menentukan kuadran bila $\alpha\le0$; kedua koordinat sinus dan kosinus di atas menentukan sudut dengan benar.

Jika $F\lt 0$, konstanta depan dapat tetap bertanda, atau amplitudo positif $|F|/\sqrt{\alpha^2+\omega^2}$ dengan tambahan fase $\pi$. Jika $F=0$, solusi khusus nol dan fase tidak bermakna.

### Contoh respons model

Selesaikan

```math
y'+2y=5\sin t,\qquad y(0)=0.
```

Karena $\alpha=2,\omega=1$, solusi khusus $2\sin t-\cos t$. Solusi lengkap

```math
y(t)=2\sin t-\cos t+e^{-2t}.
```

Nilai awal benar: $0-1+1=0$. Diferensiasi dan penjumlahan $y'+2y$ memberikan $5\sin t$.

Bagian khusus mempunyai amplitudo $\sqrt5$ dan fase dengan $\tan\phi=1/2$ pada kuadran pertama. Bagian transien memiliki besar $e^{-2t}$.

Jika kita ingin galat dari pengabaian transien kurang dari $0.01$ untuk $t\ge0$, pilih $t\gt (\ln100)/2$.

### Degenerasi frekuensi dan koefisien

Jika $\omega=0$, paksaan $F\sin(\omega t)$ identik nol; persamaan menjadi homogen. Jika $\alpha=0$ tetapi $\omega\ne0$, solusi adalah $y=-F\cos(\omega t)/\omega+C$. Transien konstan, tidak meluruh.

Untuk paksaan kosinus $F\cos(\omega t)$ dan $\alpha^2+\omega^2\gt 0$, analog:

```math
y(t)=\frac{F}{\alpha^2+\omega^2}
(\alpha\cos(\omega t)+\omega\sin(\omega t))+Ce^{-\alpha t}.
```

Jika $\omega=0$, paksaan kosinus menjadi konstanta $F$; gunakan bagian sebelumnya, termasuk kasus $\alpha=0$ ketika rumus penyebut nol.

Pada bentuk $b y'+a y=g\sin(\omega t)$ dengan $b\ne0$, parameter yang benar adalah $\alpha=a/b$, $F=g/b$. Maka solusi lengkap, untuk $a^2+b^2\omega^2\gt 0$, dapat ditulis

```math
y(t)=\frac{g(a\sin(\omega t)-b\omega\cos(\omega t))}
{a^2+b^2\omega^2}+Ce^{-at/b}.
```

Untuk contoh arus pada model rangkaian listrik ideal resistif-induktif, $a$ dapat mewakili hambatan, $b$ induktansi, dan paksaan sinusoidal tegangan. Bila $a,b\gt 0$, bagian transien meluruh. Ini hanya model linear ideal dengan parameter konstan.

Secara epistemologis, kajian dasar pengetahuan matematis, memecahkan persamaan diferensial bukan sekadar memperoleh sebuah ekspresi. Kita harus mengetahui interval tempat ekspresi sah, solusi yang mungkin terhapus oleh pembagian, nilai awal, ketunggalan bila dijamin, dan apakah aproksimasi waktu panjang sesuai tanda parameter.

## Latihan bertahap

Nyatakan interval solusi yang relevan, terutama ketika koefisien atau penyebut menjadi nol. Sertakan solusi kesetimbangan jika ada.


1. Klasifikasikan $y'+t^2y=1$ menurut orde, derajat dan linearitas.
2. Klasifikasikan $(y'')^2+y=t$.
3. Klasifikasikan $y'+e^y=t$.
4. Klasifikasikan $\cos(y')=t$ dan jelaskan derajatnya.
5. Apakah $u_t=3u_{xx}$ adalah ODE atau PDE? Tentukan orde tertinggi.
6. Tentukan interval tempat bentuk standar dari $t^2y'+y=3$ dapat diperoleh melalui pembagian.
7. Verifikasi $y(t)=4e^{-3t}$ sebagai solusi $y'+3y=0$.
8. Apakah $y(t)=t^2$ memenuhi $y'=2y$ pada seluruh real?
9. Verifikasi $y=\sin t$ dan $y=1$ sebagai solusi $(y')^2+y^2=1$.
10. Selesaikan IVP $y'=4y,\ y(0)=-2$.
11. Selesaikan $y'=-5y$ dengan semua nilai konstanta yang sah.
12. Selesaikan $y'=2y,\ y(1)=0$ tanpa membagi oleh $y$.
13. Selesaikan $y'=ty$ dengan $y(0)=3$.
14. Selesaikan $y'=-2ty$, $y(1)=4$.
15. Selesaikan $y'=y^2,\ y(0)=-2$ dan tentukan interval maksimal yang memuat nol.
16. Selesaikan $y'=y^2,\ y(0)=0$.
17. Selesaikan $y'=2ty^2,\ y(0)=1$ dan tentukan interval maksimal.
18. Tentukan kesetimbangan $y'=y(4-y)$.
19. Tentukan solusi $y'=y(1-y)$ dengan $y(0)=1/3$ dan limit waktu panjang.
20. Tentukan solusi $y'=y(1-y)$ dengan $y(0)=2$ dan interval maksimal.
21. Untuk $y'=2\sqrt{|y|}$, verifikasi solusi yang nol sampai waktu 3 lalu $(t-3)^2$.
22. Mengapa pemisahan dengan membagi oleh $q(y)$ dapat menghilangkan solusi pada $q(y)=0$?
23. Selesaikan $y'=(1+t^2)y$ untuk $y(0)=2$ dan nyatakan domain.
24. Selesaikan $y'=y/(1-t)$ dengan $y(0)=1$ dan interval maksimal.
25. Selesaikan $y'=2(1-y)$ melalui pemisahan pada cabang $y\ne1$.
26. Turunkan faktor integral untuk $y'+(2/t)y=t^2$ pada $t\gt 0$.
27. Selesaikan persamaan soal 26 dengan $y(1)=0$.
28. Selesaikan $y'+4y=e^t$.
29. Selesaikan $y'+4y=e^t$ dengan $y(0)=2$.
30. Selesaikan $y'+(1/t)y=1$ pada $t\gt 0$.
31. Selesaikan $y'+2ty=t$ dengan $y(0)=0$.
32. Selesaikan $y'+ty=1$ dengan $y(0)=0$ dalam bentuk integral.
33. Untuk $y'+p(t)y=q(t)$ dengan koefisien kontinu pada interval $I$, jelaskan mengapa faktor integral positif.
34. Buktikan ketunggalan solusi IVP linear melalui selisih dua solusi.
35. Selesaikan $ty'+y=3$ pada interval positif dan jelaskan kapan dapat dilanjutkan melalui nol.
36. Selesaikan $y'+3y=12$ dengan $y(0)=1$.
37. Tentukan kesetimbangan dan kestabilan asimtotik untuk $y'-2y=4$.
38. Selesaikan $y'=7$ dengan $y(2)=-1$.
39. Selesaikan $2y'+6y=9$ dengan $y(0)=0$.
40. Jelaskan kasus degenerat persamaan $0\cdot y'+3y=6$.
41. Suhu mengikuti $T'=-0.2(T-25)$, dengan $T(0)=65$. Hitung $T(t)$ dan limit waktu panjang.
42. Berapakah waktu paruh selisih suhu pada soal 41?
43. Hitung $\int e^{2t}\sin(3t)\,dt$.
44. Hitung $\int e^{-t}\cos(2t)\,dt$.
45. Hitung $\int e^{3t}\sin(0t)\,dt$ dan $\int e^{3t}\cos(0t)\,dt$.
46. Selesaikan $y'+y=2\sin t$.
47. Tentukan solusi pada soal 46 dengan $y(0)=0$.
48. Selesaikan $y'+3y=10\cos t$.
49. Selesaikan $y'=4\sin(2t)$ dengan $y(0)=0$.
50. Untuk $y'+2y=5\sin t$ dengan $y(0)=0$, hitung solusi khusus dan transien.
51. Tentukan amplitudo dan fase solusi khusus pada soal 50.
52. Untuk $y'-y=2\sin t$, hitung solusi lengkap dan jelaskan perilaku transien.
53. Selesaikan $3y'+6y=15\sin(2t)$ dengan $y(0)=0$.
54. Jika transien berbentuk $3e^{-4t}$, tentukan batas waktu agar besarnya kurang dari $0.01$.
55. Selesaikan $y'+2y=4\cos(0t)$ dengan $y(0)=5$.
56. Beri alasan mengapa konstanta transien tidak boleh dihapus sebelum menerapkan nilai awal.

## Pembahasan latihan

1. Orde satu, derajat satu, linear tak homogen karena ruas kanan satu.
2. Orde dua, derajat dua, nonlinear karena turunan kedua berpangkat dua.
3. Orde satu, derajat satu terhadap turunan yang muncul, nonlinear karena $e^y$ bukan bagian linear dalam fungsi tak diketahui.
4. Orde satu. Derajat polinomial dalam turunan tidak terdefinisi karena $\cos(y')$ bukan polinomial dalam turunan.
5. PDE karena memakai turunan parsial fungsi dua variabel. Orde tertinggi dua dari $u_{xx}$.
6. Koefisien $t^2$ bukan nol bila $t\ne0$. Interval maksimal bentuk standar adalah $(-\infty,0)$ atau $(0,\infty)$.
7. Turunan $-12e^{-3t}$, dan $3y=12e^{-3t}$. Jumlah nol.
8. $y'=2t$, sementara $2y=2t^2$. Keduanya tidak identik pada real, jadi bukan solusi pada interval real umum.
9. Untuk sinus, $\cos^2t+\sin^2t=1$; untuk konstanta 1, turunannya nol dan kuadrat fungsi satu. Keduanya memenuhi.
10. $y(t)=-2e^{4t}$ pada seluruh real.
11. $y=Ce^{-5t}$ untuk seluruh $C\in\mathbb R$, termasuk nol.
12. $(e^{-2t}y)'=0$. Nilai pada $t=1$ nol, maka konstanta nol dan seluruh solusi $y=0$.
13. Faktor $e^{-t^2/2}$ membuat hasil kali konstan. Solusi $y=3e^{t^2/2}$ pada seluruh real.
14. Solusi $y=Ce^{-t^2}$. Dari $y(1)=4$, $C=4e$, sehingga $y=4e^{1-t^2}$.
15. Pisahkan $-1/y=t+C$. Pada nol dengan $y=-2$, $C=1/2$, sehingga $y=-1/(t+1/2)=-2/(1+2t)$. Interval maksimal $(-1/2,\infty)$.
16. $y=0$ merupakan kesetimbangan. Karena $q(y)=y^2$ kontinu terdiferensialkan di sekitar nol, ketunggalan lokal lalu pengulangan memastikan solusi ini unik; intervalnya seluruh real.
17. $-1/y=t^2+C$, dan nilai awal memberi $C=-1$. Hasil $1/(1-t^2)$. Interval maksimal $(-1,1)$.
18. Kesetimbangan $y=0$ atau $y=4$.
19. Rumus $y=1/(1+2e^{-t})$, terdefinisi di seluruh real dan menuju 1 saat $t\to+\infty$.
20. $y=1/(1-\tfrac12e^{-t})$. Penyebut nol saat $e^{-t}=2$, yaitu $t=-\ln2$. Interval maksimal memuat nol adalah $(-\ln2,\infty)$.
21. Sebelum waktu 3, $y=0$ dan turunannya nol. Sesudahnya $y=(t-3)^2$, turunannya $2(t-3)=2\sqrt{|y|}$. Kedua sisi menyambung kontinu dengan turunan nol tepat di 3.
22. Bila $q(y_*)=0$, pembagian dengan $q(y_*)$ tidak terdefinisi. Padahal fungsi konstan $y_*$ memenuhi ODE. Solusi tersebut harus diperiksa terpisah.
23. $y=2\exp(t+t^3/3)$ pada seluruh real, dari primitif $1+t^2$.
24. $\ln|y|=-\ln|1-t|+C$. Pada interval yang memuat nol, solusi $y=1/(1-t)$, dengan singularitas pada 1. Interval maksimal $(-\infty,1)$.
25. $dy/(1-y)=2\,dt$. Integrasi memberi $\ln|1-y|=-2t+C$. Maka $y=1+Ke^{-2t}$ untuk real $K\ne0$ pada cabang itu; $K=0$ adalah kesetimbangan yang perlu ditambahkan.
26. $\mu=\exp(\int 2/t\,dt)=t^2$ pada $t\gt 0$.
27. $(t^2y)'=t^4$, sehingga $y=t^3/5+C/t^2$. Nilai pada 1 nol memberi $C=-1/5$. Hasil $(t^3-t^{-2})/5$.
28. $(e^{4t}y)'=e^{5t}$. Hasil $y=e^t/5+Ce^{-4t}$.
29. $C=2-1/5=9/5$, sehingga $y=e^t/5+(9/5)e^{-4t}$.
30. Faktor $t$, maka $(ty)'=t$. Integrasi memberi $ty=t^2/2+C$, solusi $y=t/2+C/t$.
31. Faktor $e^{t^2}$. $(e^{t^2}y)'=te^{t^2}$, sehingga $y=1/2+Ce^{-t^2}$. Nilai awal nol memberi $C=-1/2$. Hasil $(1-e^{-t^2})/2$.
32. $\mu=e^{t^2/2}$, solusi $y=e^{-t^2/2}\int_0^t e^{s^2/2}ds$.
33. Eksponensial dari setiap bilangan real positif. Karena integral $p$ berhingga pada setiap segmen dalam $I$, faktor $\mu=\exp(\int_{t_0}^t p)$ tidak nol.
34. Selisih $w=y_1-y_2$ memenuhi $w'+pw=0$ dengan $w(t_0)=0$. Kalikan faktor integral; $(\mu w)'=0$. Maka konstanta $\mu w$ nol, dan $w=0$.
35. $(ty)'=3$ memberi $y=3+C/t$. Untuk kontinu melalui nol, konstanta harus nol; solusi $y=3$ memeriksa persamaan asal di nol.
36. Kesetimbangan 4, solusi $y=4+(1-4)e^{-3t}=4-3e^{-3t}$.
37. Bentuk standar $y'-2y=4$, kesetimbangan $-2$. Selisih dari kesetimbangan berkembang sebagai $Ce^{2t}$, sehingga tidak stabil.
38. $y=-1+7(t-2)=7t-15$.
39. Bagi dengan 2, $y'+3y=9/2$. Kesetimbangan $3/2$; solusi $y=(3/2)(1-e^{-3t})$.
40. Persamaan tinggal $3y=6$, sehingga $y=2$. Tidak ada lagi turunan dan tidak tergolong ODE reguler orde pertama.
41. Solusi $T(t)=25+40e^{-0.2t}$; limit $25$ °C.
42. Waktu paruh selisih suhu adalah $\ln2/0.2=5\ln2$ satuan waktu.
43. Rumus siklik dengan $p=2,\omega=3$ memberi $e^{2t}(2\sin3t-3\cos3t)/13+C$.
44. $p=-1,\omega=2$. Hasil $e^{-t}(-\cos2t+2\sin2t)/5+C$.
45. Sinus nol, integral konstanta. Kosinus satu, integral $e^{3t}/3+C$.
46. Dengan $\alpha=\omega=1,F=2$, solusi $y=\sin t-\cos t+Ce^{-t}$.
47. Dari nilai awal $0=-1+C$, dapat $y=\sin t-\cos t+e^{-t}$.
48. Paksaan kosinus dengan $\alpha=3,\omega=1,F=10$, hasil $y=3\cos t+\sin t+Ce^{-3t}$.
49. Integrasi langsung $y=-2\cos2t+C$. Nilai awal nol memberi $C=2$. Hasil $2-2\cos2t$.
50. Solusi khusus $2\sin t-\cos t$, transien $e^{-2t}$.
51. Amplitudo $\sqrt{2^2+(-1)^2}=\sqrt5$. Pilih $\cos\phi=2/\sqrt5,\sin\phi=1/\sqrt5$, sehingga $\phi=\arctan(1/2)$.
52. $\alpha=-1,\omega=1,F=2$. Hasil $y=-\sin t-\cos t+Ce^t$. Jika $C\ne0$, transien membesar untuk waktu maju; tidak boleh dibuang sebagai pendekatan waktu panjang.
53. Setelah pembagian, $y'+2y=5\sin2t$. Solusi khusus $(5/4)(\sin2t-\cos2t)$. Nilai awal nol memberi $C=5/4$, sehingga $y=(5/4)(\sin2t-\cos2t+e^{-2t})$.
54. $3e^{-4t}\lt 0.01$ ekuivalen dengan $e^{4t}\gt 300$ dan $t\gt \ln300/4$.
55. Paksaan $4\cos0=4$ konstan. Kesetimbangan 2 dan nilai awal 5 memberi $y=2+3e^{-2t}$.
56. Solusi homogen memuat satu konstanta bebas yang menyimpan informasi nilai awal. Menghapusnya sebelum menerapkan syarat dapat menghasilkan suatu solusi khusus yang melanggar syarat awal.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Sebutkan orde dan linearitas bila diminta; selalu catat syarat domain, dan verifikasi solusi nilai awal.

1. Klasifikasikan persamaan $(y'')^3+t y'+\sin y=t^2$ dan jelaskan perbedaan orde dengan derajat.
2. Selesaikan $y'=-3ty$ dengan $y(2)=-5$, termasuk pembuktian bahwa semua solusi bentuk ini diperoleh.
3. Selesaikan $y'=3y^2$ dengan $y(0)=2$, dan tentukan interval maksimal. Sebutkan solusi kesetimbangan yang hilang saat pemisahan.
4. Tunjukkan persamaan $y'=2\sqrt{|y|}$ dengan $y(0)=0$ dapat memiliki setidaknya dua solusi berbeda. Mengapa ini tidak bertentangan dengan bukti ketunggalan lokal otonom?
5. Turunkan faktor integral untuk $y'+p(t)y=q(t)$, dengan $p,q$ kontinu pada interval, dan buktikan rumus IVP serta ketunggalannya.
6. Selesaikan $y'+(2/t)y=t^3$ untuk $t\gt 0$, dengan $y(1)=1$.
7. Selesaikan $4y'+8y=12$ dengan $y(0)=-1$. Tentukan kesetimbangan dan apakah transien meluruh.
8. Turunkan integral $\int e^{pt}\sin(\omega t)\,dt$ melalui integrasi parsial siklik untuk $\omega\ne0$, dan jelaskan kasus $\omega=0$.
9. Selesaikan $y'+4y=5\sin(3t)$ dengan $y(0)=1$. Tentukan amplitudo dan sudut fase solusi khusus.
10. Untuk solusi soal 9, tentukan kapan besar transien kurang dari $0.001$, dan jelaskan mengapa solusi khusus saja tidak memenuhi kondisi awal tersebut.

## Pembahasan evaluasi

**1.** Turunan tertinggi adalah $y''$, sehingga orde dua. Persamaan polinomial dalam turunan dengan pangkat tertinggi turunan orde dua yaitu tiga, sehingga derajat tiga dalam pengertian tersebut. Nonlinear, baik karena $(y'')^3$ maupun $\sin y$. Orde mengukur tingkat diferensiasi, sedangkan derajat mengukur pangkat turunan tingkat tertinggi dalam bentuk polinomial turunan.

**2.** Gunakan faktor $e^{3t^2/2}$, karena $(e^{3t^2/2}y)'=e^{3t^2/2}(y'+3ty)$. Maka hasil kali itu konstan untuk setiap solusi. Dari nilai pada $t=2$ diperoleh konstanta $-5e^6$, sehingga

```math
y(t)=-5e^{6-3t^2/2}.
```

Fungsi terdefinisi pada seluruh real. Turunannya $-3ty$ dan nilai awal tepat. Argumen konstanta hasil kali memastikan tidak ada solusi lain.

**3.** Di luar $y=0$, pisahkan $dy/y^2=3\,dt$. Hasil $-1/y=3t+C$. Nilai awal 2 memberi $C=-1/2$. Maka

```math
y(t)=\frac2{1-6t}.
```

Turunannya $12/(1-6t)^2=3y^2$. Penyebut nol pada $t=1/6$, sehingga interval maksimal yang memuat nol ialah $(-\infty,1/6)$. Solusi kesetimbangan $y=0$ harus ditambahkan dalam keluarga umum, karena pembagian dengan $y^2$ menghilangkannya.

**4.** Fungsi nol dan $y=t^2$ pada $t\ge0$ memenuhi persamaan dan nilai awal. Untuk solusi kedua, $y'=2t=2\sqrt{t^2}$ karena $t\ge0$. Kedua fungsi berbeda pada $t\gt 0$. Bukti ketunggalan sebelumnya membutuhkan batas turunan $q'(y)$ di lingkungan nilai awal; ruas kanan $2\sqrt{|y|}$ gagal memenuhi kondisi itu dekat nol. Maka tidak ada kontradiksi.

**5.** Pilih $\mu(t)=\exp(\int_{t_0}^t p(s)\,ds)$, sehingga $\mu'=p\mu$ dan $\mu(t_0)=1$. Aturan hasil kali memberi

```math
(\mu y)'=\mu(y'+py)=\mu q.
```

Integrasi dari $t_0$ ke $t$ memberi

```math
y(t)=\frac{y_0+\int_{t_0}^t\mu(s)q(s)\,ds}{\mu(t)}.
```

Kontinuitas koefisien menjamin definisi integral, dan $\mu$ positif memastikan pembagian sah. Diferensiasi kembali memeriksa ODE serta nilai awal. Jika dua solusi mempunyai nilai awal sama, selisih $w$ memenuhi $(\mu w)'=0$ dan $\mu(t_0)w(t_0)=0$, sehingga $w=0$ pada interval.

**6.** Faktor integral $t^2$ pada interval positif. Persamaan menjadi $(t^2y)'=t^5$. Integrasi menghasilkan $t^2y=t^6/6+C$, sehingga $y=t^4/6+C/t^2$. Syarat $y(1)=1$ memberi $C=5/6$.

```math
y(t)=\frac{t^4}{6}+\frac5{6t^2},\qquad t\gt 0.
```

Turunan $y'=(2/3)t^3-5/(3t^3)$, dan $2y/t=t^3/3+5/(3t^3)$; jumlah $t^3$. Nilai pada 1 adalah satu.

**7.** Setelah dibagi empat, $y'+2y=3$. Kesetimbangan $3/2$. Nilai awal -1 memberi konstanta transien $-5/2$, sehingga

```math
y(t)=\frac32-\frac52e^{-2t}.
```

Karena $\alpha=2\gt 0$, transien meluruh menuju nol dan solusi mendekati $3/2$. Nilai pada nol $3/2-5/2=-1$.

**8.** Tetapkan primitif berpasangan $S,C$ melalui integral dengan titik awal tetap, lalu integrasi parsial memberi $S=[-e^{pt}\cos(\omega t)/\omega]+(p/\omega)C$ dan $C=[e^{pt}\sin(\omega t)/\omega]-(p/\omega)S$, dengan tanda kurung mewakili evaluasi pada batas.

Eliminasi $C$ menghasilkan rumus primitif

```math
\int e^{pt}\sin(\omega t)\,dt=
\frac{e^{pt}(p\sin(\omega t)-\omega\cos(\omega t))}{p^2+\omega^2}+K.
```

Diferensiasi memverifikasi hasil. Jika $\omega=0$, integran sinus identik nol dan primitif adalah konstanta untuk semua $p$. Pada pasangan kosinus, bila $p\ne0$ primitif $e^{pt}/p+K$, dan bila $p=0$ primitif $t+K$.

**9.** $\alpha=4,\omega=3,F=5$ memberi

```math
y(t)=\frac45\sin(3t)-\frac35\cos(3t)+Ce^{-4t}.
```

Syarat nilai awal $1=-3/5+C$ menghasilkan $C=8/5$.

Amplitudo solusi khusus adalah $\sqrt{(4/5)^2+(3/5)^2}=1$. Sudut fase memenuhi $\cos\phi=4/5,\sin\phi=3/5$, kuadran pertama. Maka $\phi=\arctan(3/4)$.

**10.** Besar transien $(8/5)e^{-4t}$. Syarat kurang dari $0.001=1/1000$ memberi $e^{4t}\gt 1600$ atau $t\gt (\ln1600)/4$. Solusi khusus pada nol bernilai $-3/5$, bukan nilai awal 1. Konstanta transien menyediakan selisih $8/5$ yang diperlukan.

### Kriteria penguasaan

Target minimal $32/40$. Ulangi soal 2–4 jika pembagian oleh fungsi tak diketahui atau interval singular masih diabaikan. Ulangi faktor integral pada soal 5–6 bila ketunggalan belum dipahami. Pada soal 7–10, pisahkan respons tetap, transien, dan solusi lengkap beserta kondisi parameter.

## Referensi dan audit cakupan

R6 Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 15 hlm. 327–340 untuk klasifikasi ODE/PDE, orde, linearitas, verifikasi solusi, pemisahan variabel, IVP, dan faktor integral. R3 Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy* (1998), Bab XXI hlm. 235–242, untuk peluruhan, paksaan konstan, integral siklik eksponensial-sinus/kosinus, dan respons sinusoidal.

Definisi orde dan derajat dipisahkan secara eksplisit. Pembagian oleh fungsi tak diketahui, logaritma nilai mutlak, solusi nol, interval koefisien, dan syarat tanda transien diperjelas; faktor integral diturunkan melalui aturan hasil kali dan ketunggalan dibuktikan. Semua contoh dan latihan baru. Persamaan diferensial eksak dan faktor integral untuk bentuk diferensial dua variabel dari R3 hlm. 242 dan berikutnya akan dipelajari pada bagian selanjutnya.
