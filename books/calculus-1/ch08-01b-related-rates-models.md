# Bab 8.1 B — Laju terkait, kinematika, dan model eksponensial

## 8.1 B.1 Laju yang saling terhubung

Laju terkait (*related rates*) adalah perubahan beberapa besaran terhadap waktu yang dihubungkan oleh suatu persamaan model. Kita mengetahui laju satu besaran dan ingin menentukan laju besaran lain pada saat tertentu.

Pertama tentukan variabel yang berubah. Misalnya $r(t)$ adalah radius dalam sentimeter dan $A(t)$ luas daerah dalam sentimeter persegi. Jika $A=\pi r^2$ selalu benar, kita boleh menurunkan identitas terhadap waktu.

```math
\frac{dA}{dt}=2\pi r(t)\,\frac{dr}{dt}.
```

Ketergantungan pada t ditulis eksplisit untuk menunjukkan alasan aturan rantai. Mengganti nilai r dengan angka tetap sebelum menurunkan dapat membuat laju hilang secara salah.

Prosedur:

1. Gambar atau deskripsikan hubungan geometris dan arah positif.
2. Nyatakan nilai sesaat dan laju yang diketahui, masing-masing dengan satuan.
3. Tulis persamaan yang berlaku pada seluruh lingkungan waktu, bukan hanya satu nilai sesaat.
4. Turunkan terhadap waktu, mempertahankan variabel yang belum konstan.
5. Masukkan data sesaat, selesaikan laju yang ditanya, dan periksa bahwa pembagi tak nol serta domain masih sah.
6. Tafsirkan tanda. Negatif berarti perubahan menuju arah berlawanan dengan konvensi, bukan selalu kesalahan.

## 8.1 B.2 Lingkaran, bola, dan batas kesebangunan

Misalkan sebuah bola mengembang selalu berbentuk bola, dengan volume $V=\frac43\pi r^3$ serta luas permukaan $S=4\pi r^2$. Dari aturan rantai,

```math
V'=4\pi r^2r',\qquad S'=8\pi rr'.
```

Pada r&gt;0, jika diketahui $V'$, kita dapat mengeliminasi $r'$:

```math
S'=\frac2r V'.
```

Contoh: pada saat r=5 cm dan volume meningkat $50\ \mathrm{cm}^3/\mathrm s$, laju permukaan $20\ \mathrm{cm}^2/\mathrm s$. Laju radius $50/(100\pi)=1/(2\pi)$ cm/s. Tidak boleh memperkirakan volume meningkat dengan r' saja tanpa faktor area.

Jika $A=\pi r^2$ adalah luas penampang besar melalui pusat bola, $A'=2\pi rr'$. Maka $V'/A'=2r$ saat $A'\ne0$; identitas $V'=2rA'$ juga berlaku jika laju keduanya nol. Misal luas penampang turun 7 cm²/s saat r=4 cm, volume turun 56 cm³/s. Perhitungan ini mengasumsikan penampang pusat, bukan sembarang potongan bidang.

### Dua lingkaran konsentris

Misalkan radius luar R(t), radius dalam r(t), dan luas gelang selalu tetap K:

```math
\pi(R^2-r^2)=K.
```

Turunkan terhadap waktu: $2\pi RR'-2\pi rr'=0$. Jadi $rr'=RR'$ pada r,R&gt;0. Dalam model ini jika luas lingkaran luar bertambah $18\pi$ cm²/s, luas lingkaran dalam juga bertambah sebesar itu. Saat r=3 cm, $r'=18\pi/(6\pi)=3$ cm/s, keliling dalam berubah dengan laju $2\pi r'=6\pi$ cm/s.

Jika K hanya diketahui bernilai tertentu **pada saat itu** tetapi mungkin berubah, turunannya bukan otomatis nol. Hubungan laju di atas bergantung pada luas gelang benar-benar konstan dalam selang waktu.

### Silinder dan bentuk yang tidak selalu sebangun

Silinder tegak memiliki radius r(t), tinggi h(t), volume $V=\pi r^2h$. Kedua ukuran dapat berubah independen. Dengan aturan hasil kali,

```math
V'=2\pi rh\,r'+\pi r^2h'.
```

Jika pada satu saat h=3r, tidak berarti h'=3r'. Hubungan laju itu hanya berlaku jika h=3r secara identik di sekitar waktu tersebut.

Pada silinder tertutup yang tetap sebangun dengan h=3r, kita punya $S=2\pi r^2+2\pi rh=8\pi r^2$ dan $V=3\pi r^3$. Turunannya $S'=16\pi rr'$, $V'=9\pi r^2r'$. Jika $S'=32\pi$ cm²/s saat r=4 cm, $r'=1/2$ cm/s dan $V'=72\pi$ cm³/s.

Untuk bentuk berbeda, misal reservoir berbentuk frustum dengan dasar persegi sisi p dan dinding melebar 1 satuan horizontal ke setiap sisi per kenaikan tinggi 1, sisi permukaan air pada kedalaman h adalah p+2h. Volume air dari rumus frustum

```math
V(h)=\frac h3\left[p^2+p(p+2h)+(p+2h)^2\right]
=p^2h+2ph^2+\frac43h^3.
```

Turunannya $(p+2h)^2h'$. Jika p=6 m, kedalaman 2 m dan air masuk dengan laju neto 3 m³/menit tanpa perubahan bentuk tangki, maka $h'=3/100=0,03$ m/menit. Laju naik berbanding terbalik dengan luas permukaan air sesaat; model tidak mengasumsikan laju tinggi tetap.

## 8.1 B.3 Jarak bergerak, tangga, bayangan, dan sudut

Misal dua titik bergerak $P(t)=(p_x(t),p_y(t))$ dan $Q(t)=(q_x(t),q_y(t))$. Tentukan $\Delta x=p_x-q_x$ dan $\Delta y=p_y-q_y$. Jarak $d=\sqrt{(\Delta x)^2+(\Delta y)^2}$.

Jika d(t)&gt;0, mendiferensialkan $d^2$ memberi

```math
d'=\frac{\Delta x\,\Delta x'+\Delta y\,\Delta y'}d.
```

Pembagi d tidak boleh nol. Ketika kedua titik berimpit, jarak dapat membentuk cusp dan turunan mungkin gagal, meskipun koordinat-koordinat masing-masing halus.

Contoh: pada satu saat $P=(4,0)$ m bergerak ke kanan 2 m/s dan $Q=(0,3)$ m bergerak ke atas 1 m/s. Maka $\Delta x=4,\Delta y=-3,\Delta x'=2,\Delta y'=-1,d=5$. Laju jarak $(8+3)/5=11/5$ m/s, positif (menjauh).


**Laju dari kelajuan sepanjang kurva.** Misalkan Q bergerak mengikuti kurva $y=\sqrt{3x}$ untuk x&gt;0, dengan arah x meningkat. Pada saat $Q=(3,3)$, laju komponen berhubungan $y'=\frac{3}{2\sqrt{3x}}x'=\frac12x'$. Jika kelajuannya $\sqrt5$ m/s, maka $\sqrt{(x')^2+(x'/2)^2}=\sqrt5$, sehingga $x'=2,\ y'=1$ m/s. Jika arah tidak diberikan, kedua tanda kebalikan juga mungkin; kelajuan sendiri bukan vektor kecepatan.

Pada saat tersebut titik P=(8,0) m bergerak ke kanan 1 m/s. Selisih P−Q adalah (5,−3), dan selisih kecepatan (−1,−1). Maka laju jarak $[-5+3]/\sqrt{34}=-2/\sqrt{34}$ m/s. Ini menegaskan perlunya menentukan arah gerak sebelum memasukkan besar kelajuan.

### Tangga bersandar

Sebuah tangga panjang 10 m menyandar pada dinding tegak. Jarak kaki x(t) dari dinding dan tinggi ujung y(t) di dinding memenuhi $x^2+y^2=100$, x,y&gt;0. Turunkan terhadap waktu:

```math
xx'+yy'=0\quad\Longrightarrow\quad y'=-\frac{x}{y}x'.
```

Saat x=6 m, y=8 m, kaki menjauh dengan laju 0,5 m/s, sehingga ujung atas turun dengan laju bertanda $-3/8$ m/s. Rumus ini hanya berlaku ketika y&gt;0. Di dekat y=0 idealisasi bahwa kaki bergerak dengan laju tetap dapat memerlukan laju ujung yang tak terbatas; jangan menginterpretasikan singularitas model sebagai gerak nyata.

### Bayangan dengan segitiga sebangun

Lampu titik pada tiang tinggi H&gt;h&gt;0, seseorang tinggi h berjalan menjauh dari tiang dengan jarak x(t). Misal panjang bayangan s(t) di luar kaki orang itu. Dengan bidang datar dan sinar garis lurus, $H/(x+s)=h/s$.

```math
s=\frac{h}{H-h}x,\qquad s'=\frac{h}{H-h}x'.
```

Laju ujung bayangan terhadap tiang adalah $x'+s'=Hx'/(H-h)$, berbeda dari laju panjang bayangan. Jika H=6 m, h=1,5 m, x'=1,2 m/s, maka s'=0,4 m/s dan ujung bayangan bergerak 1,6 m/s. Model menganggap ketinggian tetap dan tidak ada penumbra.

### Sudut dan jarak pandang

Pengamat berada a meter dari kaki menara, mengukur sudut elevasi $\theta$ (radian) ke sebuah benda yang naik vertikal pada ketinggian y(t). Hubungan $\tan\theta=y/a$ memberi

```math
\sec^2\theta\,\theta'=\frac{y'}a,
\qquad \theta'=\frac{ay'}{a^2+y^2}.
```

Saat a=12 m, y=5 m, benda naik 2 m/s, laju sudut $24/169$ rad/s. Mengubah radian per detik ke derajat per detik memerlukan faktor $180/\pi$.

Jika pengamat juga bergerak sehingga a=a(t), aturan hasil bagi memberi $\theta'=(ay'-ya')/(a^2+y^2)$. Persamaan pertama bukan tepat untuk pengamat bergerak; pilih model yang benar.

## 8.1 B.4 Kecepatan, percepatan, jerk, dan gerak satu dimensi

Dalam satu dimensi, posisi s(t) relatif terhadap titik nol dan arah yang dipilih. Kecepatan $v=s'$ bertanda; kelajuan $|v|$ nonnegatif. Percepatan $a=v'=s''$ menyatakan perubahan kecepatan per satuan waktu. Turunan percepatan $j=a'=s'''$ lazim dinamai *jerk* (sentakan, perubahan percepatan); satuannya m/s³ ketika posisi meter dan waktu detik.

- v&gt;0 berarti bergerak searah koordinat positif.
- $v\lt 0$ berarti sebaliknya.
- v=0 sesaat tidak membuktikan benda benar-benar diam sepanjang interval.
- a&gt;0 berarti kecepatan bertanda meningkat; kelajuan dapat menurun jika v negatif.
- j=0 berarti percepatan konstan pada interval bila semua hipotesis turunan nol berlaku.

Contoh: $s(t)=t^3-6t^2+9t$ m untuk t≥0 dalam rentang model. Maka

```math
v(t)=3(t-1)(t-3),\quad
a(t)=6t-12,\quad j(t)=6.
```

v positif pada $0\le t\lt 1$ dan $t\gt 3$, negatif pada $1\lt t\lt 3$. Jadi arah berbalik di t=1 dan t=3, masing-masing posisi 4 m dan 0 m. Pada t=2, a=0 tetapi v=−3 m/s. Ini menunjukkan percepatan nol tidak sama dengan kecepatan nol.

Antara t=0 dan t=4, s(0)=0, s(1)=4, s(3)=0, s(4)=4. Perpindahan 4 m, jarak tempuh 12 m karena arah tetap pada tiap subinterval yang telah diperiksa. Kecepatan rata-rata 1 m/s, kelajuan rata-rata 3 m/s.

Untuk gerak satu dimensi yang tidak mempunyai jumlah interval arah berhingga, definisi jarak tempuh memerlukan variasi total atau integral kelajuan; kita tidak menyimpulkan rumus umum integral sebelum FTC dan teori integral tersedia.

### Grafik posisi, kecepatan, percepatan

Untuk model polinom tadi, grafik s memiliki garis singgung horizontal di t=1,3 dan titik belok di t=2. Grafik v berbentuk parabola, minimum di t=2. Grafik a garis lurus memotong sumbu pada t=2; grafik j garis mendatar 6. Hubungan ini dapat dicek dengan menggambar kurva pada perangkat lunak atau kertas, tetapi tanda dan kesimpulan analitis berasal dari turunan.

Untuk fungsi posisi bagian yang memiliki sudut di sambungan, v dapat gagal ada. Sebaliknya posisi yang terdiferensialkan sekali tidak menjamin percepatan ada di setiap waktu: ambil s(t)=(t-t_0)|t-t_0| sebagai contoh lokal; v=2|t-t_0|, turunan v gagal di t=t_0.

## 8.1 B.5 Percepatan konstan dan waktu kejadian

Jika $s''(t)=a_0$ konstanta pada interval bersambung dan kondisi awal s(0)=s_0 serta v(0)=v_0, maka $(v-a_0t)'=0$. Teorema turunan nol yang telah dibuktikan memberi $v(t)=v_0+a_0t$. Sekali lagi turunan dari $s-v_0t-\frac12a_0t^2$ nol. Evaluasi awal memberi

```math
s(t)=s_0+v_0t+\frac12a_0t^2.
```

Ini menggunakan antiturunan polinom yang telah diketahui dan teorema konstanta, bukan teori integral yang belum diajarkan. Identitas energi kinematik

```math
v(t)^2-v_0^2=2a_0(s(t)-s_0)
```

mengikuti substitusi kedua rumus dan ekspansi kuadrat. Jika percepatan tidak konstan, rumus ini tidak berlaku secara otomatis.

Pada model jatuh ideal dengan arah atas positif, $a_0=-g$ dan g&gt;0 tetap. Anggap bola ringan dilempar ke atas pada tinggi awal 1,5 m, kecepatan awal 8 m/s, g=10 m/s² sebagai model ideal. Posisi $s(t)=1,5+8t-5t^2$, v=8−10t. Di t=0,8 s v=0; karena posisi naik sebelum dan turun sesudahnya, tinggi maksimum $1,5+6,4-3,2=4,7$ m, percepatan masih −10 m/s².

Untuk mengetahui saat menyentuh lantai s=0, selesaikan $5t^2-8t-1,5=0$. Akar positifnya $(8+\sqrt{94})/10$ s, kira-kira 1,77 s; akar negatif di luar rentang model t≥0. Kecepatan ketika mencapai lantai $-\sqrt{94}$ m/s. Setelah menyentuh lantai persamaan gerak tanpa kontak tersebut tidak berlaku; model tumbukan baru dibutuhkan.

Pada model hambatan udara diabaikan, bola yang dilempar miring dapat dianalisis dengan dua koordinat: satu komponen berkecepatan horizontal tetap dan satu komponen berpercepatan vertikal $-g$. Inilah alasan lintasan di dalam model adalah parabola. Sebagai contoh bola yang dilempar dari lantai datar dan kembali pada tinggi yang sama, jika laju awal tetap $v_0$ dan sudut terhadap horizontal $\alpha\in(0,\pi/2)$, koordinat ideal $X(t)=v_0\cos\alpha\,t$, $Y(t)=v_0\sin\alpha\,t-gt^2/2$. Eliminasi t menunjukkan $Y=X\tan\alpha-gX^2/(2v_0^2\cos^2\alpha)$. Waktu kembali ke lantai $2v_0\sin\alpha/g$; jarak horizontal ideal $v_0^2\sin(2\alpha)/g$. Pada model bola tanpa hambatan, lantai setinggi titik awal, dan laju awal tetap, jarak terbesar terjadi pada $\alpha=\pi/4$ karena sinus paling besar 1. Model olahraga nyata dapat berbeda akibat drag, putaran, ketinggian, dan ketidakpastian laju lempar.

### Kecepatan sudut dan periode rotasi

Jika $\theta(t)$ adalah sudut radian suatu roda relatif orientasi awal, kecepatan sudut $\omega(t)=\theta'(t)$, percepatan sudut $\alpha(t)=\theta''(t)$. Jerk sudut adalah $\theta'''$ (rad/s³). Untuk radius tetap R, panjang busur bertanda $s=R\theta$, dan kecepatan tangensial bertanda $s'=R\omega$.

Misalkan $\theta(t)=2+4t-t^3$ rad. $\omega=4-3t^2$, $\alpha=-6t$. Pada t=0, posisi sudut bukan nol: orientasi awal 2 rad. Roda berhenti seketika ketika $t=2/\sqrt3$ s (untuk t≥0), kemudian arah berubah. Jumlah revolusi netto dari t=0 ke t adalah $[\theta(t)-2]/(2\pi)$; untuk putaran total tanpa tanda, perlu memisahkan interval sebelum dan sesudah perubahan arah.

Untuk rotasi seragam $\omega$ konstan bukan nol, waktu satu revolusi adalah $T=2\pi/|\omega|$. Jika $\omega(t)$ berubah, rumus ini tidak memberikan periode global; hanya skala waktu yang terkait dengan laju sudut saat itu.

## 8.1 B.6 Model eksponensial: parameter, kalibrasi, dan fit

Kita telah membuktikan di CI06 bahwa persamaan $y'=ky$ pada interval bersambung bersama kondisi awal y(0)=y_0 mempunyai solusi $y=y_0e^{kt}$. Sekarang kita mengerjakan masalah **balik**: dari pengukuran kita memperkirakan parameter model lalu memeriksa apakah model layak.

Misalkan model $P(t)=Ae^{rt}$, P positif, A&gt;0. Diberikan dua pengukuran $(t_1,P_1)$ dan $(t_2,P_2)$ dengan $t_1\ne t_2$ serta $P_i\gt 0$.

```math
r=\frac{\ln(P_2/P_1)}{t_2-t_1},
\qquad A=P_1 e^{-rt_1}.
```

Rasio di dalam log tidak berdimensi jika kedua pengukuran mempunyai satuan sama. Laju r mempunyai satuan waktu$^{-1}$.

Contoh: bahan terukur 80 unit pada jam ke-2, dan 50 unit pada jam ke-5. Parameter $r=\ln(50/80)/3\approx-0,156668$ per jam. A=$80e^{-2r}\approx109,44$ unit. Model memprediksi pada jam ke-8 jumlah $50(50/80)=31,25$ unit.

Jika pengukuran ketiga pada jam ke-8 adalah 34 unit, model yang cocok tepat dengan dua data tidak cocok tepat dengan ketiga. Residu (nilai observasi dikurangi prediksi) adalah 2,75 unit. Itu bukan bukti bahwa model pasti salah atau pasti benar: perlu mempertimbangkan ketelitian alat, variabilitas, dan asumsi laju tetap.

### Waktu paruh, waktu penggandaan dan konstanta waktu

Untuk peluruhan $Q(t)=Q_0e^{-kt}$, k&gt;0,

```math
T_{1/2}=\ln2/k,\qquad \tau=1/k.
```

Setelah 3 waktu paruh, fraksi tersisa $2^{-3}=1/8$. Setelah 3 konstanta waktu, fraksi tersisa $e^{-3}\approx0,0498$. Jangan menyamakan kedua ukuran tersebut. Pada pertumbuhan positif r, waktu penggandaan $\ln2/r$. Jika r=0, jumlah konstan, tidak mengganda dari nilai awal yang positif.

Dari pengukuran muatan Q turun dari 40 ke 24 unit dalam 12 menit, k=$\ln(40/24)/12$ menit$^{-1}$, sekitar 0,04257. Jika ingin dalam detik$^{-1}$, bagi 60. Waktu paruh sekitar 16,28 menit. Ketelitian angka keluaran harus sesuai data masukan.

### Kesetimbangan pendinginan

Model $T'= -k(T-M)$, k&gt;0, lingkungan M konstan. Nilai kesetimbangan M menyebabkan turunan nol. Solusi

```math
T(t)=M+(T_0-M)e^{-kt}
```

mendekati M dari atas atau bawah, tergantung tanda selisih awal. Untuk T_0≠M, model tidak mencapai M persis pada waktu berhingga karena $e^{-kt}\gt 0$. Menanyakan “berapa lama hingga suhu sama persis dengan lingkungan?” tidak mempunyai jawaban waktu berhingga dalam model ini. Pertanyaan yang terukur adalah kapan $|T-M|\le\varepsilon$.

Misalkan M=22°C, T_0=82°C, dan setelah 5 menit suhu 52°C. Selisih dari lingkungan turun dari 60 ke 30°C, jadi k=$\ln2/5$ per menit. Waktu untuk mencapai selisih paling besar 3°C memenuhi $60e^{-kt}\le3$, sehingga $t\ge\ln20/k$ atau sekitar 21,61 menit. Jika kita menghitung rasio suhu absolut 52/82, bukannya rasio selisih, hasil k salah.

Jika M tidak diketahui tetapi terdapat tiga pengukuran berjarak waktu sama $\Delta t\gt 0$, dengan model $T_j=M+Bq^j$ dan $q=e^{-k\Delta t}$, maka

```math
q=\frac{T_2-T_1}{T_1-T_0},\qquad
M=\frac{T_1-qT_0}{1-q}.
```

Ini mensyaratkan $T_1\ne T_0$ dan q≠1. Untuk pendinginan/pemanasan stabil dengan k&gt;0, q harus antara 0 dan 1. Data yang menghasilkan q negatif atau q≥1 tidak sesuai persis dengan model kesetimbangan tetap tersebut.

Contoh: T_0=100, T_1=68, T_2=52 pada interval waktu sama. q=(-16)/(-32)=1/2, M=(68-50)/(1/2)=36°C. Maka k=ln2/$\Delta t$. Jika ada ketidakpastian kecil pada selisih data, estimasi q dan M sensitif bila penyebut hampir nol. Ini alasan tidak memakai kalibrasi tiga titik secara buta.

### Fit: memilih parameter dari banyak data

Kata *fit* di sini berarti memilih parameter agar kurva model cukup sesuai dengan pengamatan; ia tidak berarti menjamin kurva persis melalui semua titik.

Untuk pengamatan positif $P_i$, ambil $z_i=\ln(P_i/P_{\rm ref})$ dengan acuan satuan $P_{\rm ref}\gt 0$ yang tetap. Model eksponensial setara garis $z=b+rt$, dengan $b=\ln(A/P_{\rm ref})$. Jika memilih galat kuadrat di ruang log, kita meminimalkan

```math
S(b,r)=\sum_i(z_i-b-rt_i)^2.
```

Untuk r tetap, Bab A.2 memberi $b=\bar z-r\bar t$, sebab kita mencari konstanta terbaik bagi data $z_i-rt_i$. Substitusikan:

```math
S(r)=\sum_i\big[(z_i-\bar z)-r(t_i-\bar t)\big]^2.
```

Ini kuadratik terhadap r. Turunkan dan setarakan ke nol:

```math
r=\frac{\sum_i(t_i-\bar t)(z_i-\bar z)}
{\sum_i(t_i-\bar t)^2},
\qquad b=\bar z-r\bar t.
```

Penyebut positif jika ada minimal dua waktu berbeda. Turunan kedua S terhadap r adalah dua kali penyebut, sehingga solusi memberikan minimum global tunggal pada ruang log. Kemudian $A=P_{\rm ref}e^b$.

Contoh pengukuran P=10,21,39 pada t=0,1,2, dengan acuan 1 unit. Data log kira-kira 2,302585;3,044522;3,663562. $\bar t=1$, $\bar z\approx3,003556$. Rumus memberi r=$(3,663562-2,302585)/2\approx0,6804885$, b≈2,323068. A≈10,207. Model memprediksi P(1)≈20,16, bukan 21. Ini bukan kesalahan pembulatan; metode kompromi terhadap ketiga data.

Fit di ruang log meminimalkan deviasi log, bukan galat kuadrat pada skala P asli. Untuk data nol atau negatif, log transformasi tidak dapat digunakan. Model dengan keadaan akhir nonnol harus menggeser kesetimbangan terlebih dahulu dan memastikan tanda selisih; jika M tidak diketahui dan ingin menaksir semua parameter bersama, masalahnya berbeda. CI08 lanjut akan membandingkan residu, keandalan estimasi, dan interpretasi dengan lebih sistematis.

## 8.1 B.7 Latihan bertingkat

Beri tanda pada laju, tulis satuannya, dan nyatakan asumsi yang menghubungkan variabel. Jika memakai hasil fit, sebutkan ruang galat yang diminimalkan.
1. Pada r=3 cm, radius lingkaran meningkat 2 cm/s. Berapa laju luas?
2. Bola radius 4 m bertambah radius 0,2 m/s. Berapa laju volume dan luas permukaan?
3. Bola radius 6 cm mengecil dengan laju volume −36 cm³/s. Cari laju permukaan.
4. Gelang luas konstan, area luar bertambah $12\pi$ cm²/s. Radius dalam 2 cm. Cari keliling laju.
5. Silinder berbentuk sebangun h=2r. Pada r=3 m, r'=0,1 m/s, tentukan V' dan S' (tertutup).
6. Silinder radius 4 cm, tinggi 7 cm, r'=0,2 cm/s, h'=−0,1 cm/s. Cari V'.
7. Reservoir frustum dengan dasar p=4 m; sisi permukaan p+2h. Pada h=1 m, debit neto 1,8 m³/menit. Cari laju naik.
8. Tangga 13 m, pada x=5 m kaki menjauh 0,6 m/s. Cari laju y.
9. Jika kaki tangga mencapai x=L, mengapa y'=−xx'/y tidak boleh langsung dipakai?
10. P=(3,0) m ke kanan 4 m/s, Q=(0,4) m ke bawah 2 m/s. Laju jarak?
11. Tiang 8 m, tinggi orang 2 m, berjalan menjauh 1,5 m/s. Cari laju panjang bayangan dan laju ujung.
12. Pengamat a=20 m, benda tinggi y=15 m naik 3 m/s. Cari laju sudut elevasi.
13. s(t)=2t³−3t²+t. Cari v,a,j pada t=2 s (meter).
14. s(t)=t²−8t+5, t≥0. Tentukan waktu balik arah dan posisi.
15. Model sebelumnya: perpindahan, jarak dan rata-rata dari t=2 ke 6.
16. Jika v(t)=−4+2t, apakah a positif berarti kelajuan selalu naik?
17. s''=−8 m/s², s(0)=3 m, v(0)=4 m/s. Tentukan model s(t).
18. Untuk model sebelumnya, kapan tinggi maksimum dan berapa nilainya?
19. Untuk model sebelumnya, kapan mencapai s=0 pada t≥0?
20. Roda sudut θ(t)=1+2t+t² rad, radius 0,5 m. Tentukan ω dan laju tangensial t=2.
21. Roda ω=−4π rad/s konstan. Berapa waktu satu putaran?
22. P(t)=Ae^{rt}; P(0)=120, P(4)=150. Cari r dan P(8).
23. Bahan peluruhan berwaktu paruh 6 jam. Hitung fraksi tersisa pada 15 jam.
24. Q(0)=50, Q(10)=30, t menit. Cari k dalam model turun eksponensial.
25. Jika k=0,2 per jam, berapa konstanta waktu dan waktu paruh?
26. T_0=70°C, M=20°C; setelah 4 menit suhu 45°C. Cari suhu setelah 8 menit.
27. Model pendinginan dengan k=ln2/4, M=20, T0=70. Berapa waktu agar beda suhu ≤1°C?
28. Tiga pengukuran berjarak sama: T0=90,T1=62,T2=48. Cari M dan q.
29. Tiga data 100,90,60 pada interval waktu sama. Apakah model pendinginan stabil dengan M konstan cocok persis?
30. Fit log untuk data t=0,1,2 dan P=2,4,8. Tentukan r,A.
31. Data t=0,1,2, P=2,5,8. Fit log menggunakan formula Bab B.6. Apakah cocok di semua titik?
32. Mengapa fit log tidak dapat diterapkan pada P=0 atau P negatif?

## 8.1 B.8 Solusi latihan

1. $2\pi rr'=12\pi$ cm²/s.
2. V'=$4\pi(16)(0,2)=12{,}8\pi$ m³/s; S'=$8\pi(4)(0,2)=6{,}4\pi$ m²/s.
3. S'=2V'/r=−12 cm²/s.
4. r'=12π/(4π)=3 cm/s; keliling berubah $6\pi$ cm/s.
5. V=2πr³, V'=$5{,}4\pi$ m³/s; S=6πr², S'=$3{,}6\pi$ m²/s.
6. $2\pi(4)(7)(0,2)+\pi(16)(-0,1)=9{,}6\pi$ cm³/s.
7. h'=1,8/(4+2)^2=0,05 m/menit.
8. y=12 m, y'=−5·0,6/12=−0,25 m/s.
9. y=0 membuat pembagi nol, sehingga rumus tidak sah; singularitas atau laju tak berhingga model perlu diperiksa.
10. Δx=3, Δy=−4, Δx'=4, Δy'=2, d=5. d'=(12−8)/5=0,8 m/s.
11. s'=2/6·1,5=0,5 m/s, ujung 2 m/s.
12. θ'=20·3/(400+225)=60/625=0,096 rad/s.
13. v=6t²−6t+1=13 m/s; a=12t−6=18 m/s²; j=12 m/s³.
14. v=2t−8 berubah negatif ke positif di t=4, s(4)=−11 m.
15. s(2)=s(6)=−7, s(4)=−11. Perpindahan 0, jarak 8 m, rata-rata kecepatan 0 m/s, kelajuan 2 m/s.
16. Tidak. Dari t=0 ke 2, v negatif meningkat ke nol, kelajuan turun dari 4 ke 0.
17. s=3+4t−4t², v=4−8t.
18. t=0,5 s, s=3+2−1=4 m; v berganti tanda positif ke negatif.
19. 4t²−4t−3=0 memberi t=(4+8)/8=1,5 s; akar negatif ditolak.
20. ω=2+2t=6 rad/s; Rω=3 m/s.
21. T=2π/|−4π|=1/2 s.
22. r=ln(5/4)/4 per satuan waktu; P(8)=120(5/4)^2=187,5.
23. $2^{-15/6}=2^{-5/2}$, sekitar 0,1768.
24. $k=\ln(5/3)/10$ menit⁻¹.
25. τ=5 jam; T=5 ln2 jam≈3,47.
26. Selisih 50 menjadi 25 lalu 12,5; T(8)=32,5°C.
27. $50e^{-kt}\le1$, t≥ln50/k≈22,58 menit.
28. q=(−14)/(−28)=1/2. M=(62−45)/(1/2)=34°C.
29. q=(−30)/(−10)=3, tidak dalam (0,1), sehingga tidak.
30. z=ln2,2ln2,3ln2; garis tepat z=ln2+t ln2. r=ln2, A=2.
31. r=(ln8−ln2)/2=ln2; b=(ln2+ln5+ln8)/3−ln2=(ln(80))/3−ln2. A=$\sqrt[3]{80}/2\approx2,154$. Prediksi t=1 sekitar 4,309≠5, jadi bukan interpolasi tepat.
32. Log real atas nonpositif tidak terdefinisi; pilih model lain atau metode galat asli. Jangan mengganti data tanpa alasan.

## 8.1 B.9 Evaluasi penguasaan

1. Bola radius 3 cm dengan V'=18π cm³/s. Temukan r' dan S'.
2. Tangga 17 m pada x=8 m dan x'=0,3 m/s, cari y' dan tanda.
3. Dua titik P=(5,0),Q=(0,12) dengan kecepatan P=(2,0), Q=(0,−1) m/s. Temukan d'.
4. s=t³−3t² untuk 0≤t≤3. Kapan berbalik arah, berapa jarak dan perpindahan?
5. s''=−10, v(0)=6, s(0)=2, cari s dan tinggi maksimum model vertikal.
6. Muatan 100 unit turun menjadi 70 dalam 7 jam. Cari k dan prediksi setelah 14 jam.
7. Tiga pengukuran suhu berjarak sama 80,50,35. Tentukan q,M dan prediksi pengukuran keempat.
8. Diberikan waktu semua sama dan beberapa P positif, apakah fit log menentukan r unik?

## 8.1 B.10 Kunci evaluasi

1. $r'=18\pi/(36\pi)=0,5$ cm/s, S'=$2V'/r=12\pi$ cm²/s.
2. y=15 m; y'=−8·0,3/15=−0,16 m/s (turun).
3. d=13, Δ=(5,−12), Δ'=(2,1). d'=(10−12)/13=−2/13 m/s; mendekat.
4. v=3t(t−2), negatif di (0,2), positif sesudah. Balik t=2; s(0)=0,s(2)=−4,s(3)=0. Jarak 8 m, perpindahan 0.
5. s=2+6t−5t², maksimum di t=0,6 s, tinggi 3,8 m.
6. k=ln(10/7)/7 jam⁻¹, Q(14)=100(0,7)^2=49 unit.
7. q=(−15)/(−30)=1/2, M=(50−40)/(1/2)=20°C, berikutnya 20+(35−20)/2=27,5°C.
8. Tidak; penyebut Σ(t_i−t̄)²=0. Data tidak memuat perubahan terhadap waktu. Hanya kombinasi b+rt̄ dapat diestimasi.

Target pribadi 7 dari 8 benar dengan rumus, asumsi, domain dan alasan. Ulangi contoh yang terkait dengan jawaban salah; evaluasi CI08 lengkap menyusul.

## 8.1 B.11 Kredit dan batas sumber

- R4 Michael Spivak, *Calculus* edisi keempat (2008), Ch9–11 pp.149–218 (khususnya Ch10 pp.182–183 untuk laju terkait lingkaran, bola dan jarak; Ch11 pp.209–210 untuk posisi/percepatan) serta Ch18 problems pp.351–362 (model pertumbuhan, pendinginan, peluruhan, karakterisasi laju): dibaca langsung sebelumnya dan diperiksa kembali untuk materi ini.
- R3 Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Preliminary 3 pp.30–34, Bab VII–VIII pp.79–93, Bab IX–XI pp.94–131, dan Bab XIV pp.150–174, dibaca langsung: variasi waktu dan satuan, rantai dan laju terkait, sudut, tangga, silinder sebangun, penggabungan majemuk, konstanta waktu, penyerapan, peluruhan, model respons. Metode fit log dibuktikan orisinal dari minimisasi galat kuadrat, bukan mengklaim prosedur statistika umum sumber.
- R7 Courant–Robbins, revisi Stewart, *What Is Mathematics?* edisi kedua (1996), VIII §3 pp.427–433 audit halaman OCR tim penulis. Model fisik memerlukan asumsi; hasil matematis tidak otomatis menjamin prediksi nyata. Pembahasan galat linier/fit/residu lanjutan, metode Newton, ODE harmonik, dan evaluasi CI08 menyeluruh dilanjutkan pada unit CI08.07–12; integral kelajuan/variasi tak hingga ditunda sampai integral.
