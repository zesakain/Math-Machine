# Bab 11.1 A — Radian, sinus, kosinus dan grafik periodik

**Sumber:** R1 Serge Lang, *Basic Mathematics*, Bab 11 §§1–3 hlm. 249–266 sampai judul §4. Semua tipe konversi, tanda/sudut istimewa, aplikasi segitiga siku, polar koordinat, solusi terbatas sudut dan sketsa sinus dan kosinus multipel termuat. Fungsi tangen dan rumus penjumlahan/rotasi umum berikutnya.

## 1. Mengapa radian?

| Istilah | Etimologi | Arti |
|---|---|---|
| Trigonometri | Yunani *trigōnon* (segitiga) + *metron* (ukuran). | Studi hubungan sudut dan panjang; diperluas menjadi fungsi bilangan real. |
| Radian | Latin *jari-jari*, jari-jari/ruji. | Ukuran sudut yang dinormalisasi terhadap jari-jari lingkaran. |
| Busur | Latin *arcus*, lengkung. | Bagian keliling lingkaran. |
| Sektor | Latin *secare*, memotong. | Bagian cakram dibatasi dua jari-jari dan busur pilihan. |
| Sinus | Latin *sinus*, lipatan/teluk; istilah trigonometri melewati sejarah penerjemahan Sanskrit dan Arab. | Ordinat titik lingkaran satuan pada sudut yang diberikan. |
| Kosinus | *Complementary sine*, sinus komplemen. | Absis titik lingkaran satuan. |
| Kuadran | Latin *quadrans*, seperempat. | Salah satu empat bagian bidang oleh dua sumbu, tidak termasuk sumbu. |
| Polar | Latin *polus*, poros/kutub (dari Yunani *polos*). | Koordinat jarak radial dan arah sudut dari titik asal. |
| Periodik | Yunani *periodos*, perjalanan mengelilingi. | Fungsi f dengan f(x+T)=f(x) semua x, untuk T>0. |
| Amplitudo | Latin *amplitudo*, keluasan. | Untuk gelombang sinus dan kosinus berskala, setengah selisih nilai maksimum-minimum. |

Derajat membagi satu putaran menjadi 360 bagian. Namun, radian menggunakan besaran alami yang sudah kita pelajari: panjang busur dan jari-jari.

Misalkan sebuah sektor S berada pada cakram satuan D. Definisikan sudut $\theta\in[0,2\pi]$ melalui perbandingan luas:


```math
\frac{\operatorname{area}(S)}{\operatorname{area}(D)}=\frac{\theta}{2\pi}.
```


Karena luas D adalah $\pi$, luas S menjadi $\theta/2$. Dari hubungan luas sektor dan panjang busur yang dibuktikan pada Bab 8.3, untuk jari-jari satu berlaku:


```math
\frac{s}{2\pi}=\frac{\theta}{2\pi},\qquad s=\theta.
```


Untuk jari-jari $r>0$, panjang busur dan luas sektor masing-masing adalah:


```math
s=r\theta,\qquad A=\frac{r^2\theta}{2}.
```


Dengan demikian $\theta=s/r$. Satuan panjang pada pembilang dan penyebut saling habis, sehingga sudut dalam radian tidak berdimensi. Satu radian adalah sudut yang menghadap busur sepanjang jari-jari (sekitar 57,2958 derajat).

Ingat batas makna rumus luas. Jika sudut negatif, panjang lintasan fisik adalah $|r\theta|$ untuk gerak tanpa berbalik. Jika $|\theta|>2\pi$, perjalanan melewati lebih dari satu putaran; rumus sapuan memperhitungkan bagian yang dilewati berulang, bukan luas himpunan sektor sederhana.

![Sektor unit dan panjang busur](assets/radian-sector.svg)

**Konversi satuan.** Karena $360^\circ=2\pi$ radian, maka $180^\circ=\pi$ radian. Jika $\alpha$ dalam derajat dan $\theta$ dalam radian, rumusnya adalah:


```math
\theta=\frac{\alpha\pi}{180},\qquad \alpha=\frac{180\theta}{\pi}.
```


Contoh:

- $110^\circ=11\pi/18$ radian.
- $-210^\circ=-7\pi/6$ radian.
- $3\pi/8$ radian = $67{,}5^\circ$.
- $19\pi/6$ radian = $570^\circ$, dengan arah akhir $210^\circ$.
- $7/4$ radian = $315/\pi$ derajat.

Arah akhir berbeda dari banyaknya putaran. Untuk setiap bilangan real x terdapat bilangan bulat n yang unik dan $w\in[0,2\pi)$ sehingga


```math
x=2\pi n+w.
```


Ambil $n=\lfloor x/(2\pi)\rfloor$, lalu $w=x-2\pi n$. Keunikannya mengikuti fakta bahwa selisih dua kandidat w kurang dari $2\pi$, sehingga tidak mungkin merupakan kelipatan tak nol dari $2\pi$.

Contohnya, $x=-9\pi/4$ memberikan $n=-2$ dan $w=7\pi/4$. Arah akhir berada di kuadran IV. Sudut $2\pi$ memang berakhir pada arah awal, tetapi tetap menggambarkan perjalanan satu putaran penuh, bukan perjalanan nol.

R1 juga membahas bahwa penulisan $2\pi$ sering muncul untuk satu putaran penuh. Sebagian orang menamainya $\tau=2\pi$. Ini hanya konvensi notasi; geometri dan rumus tidak berubah.

## 2. Dari arah ray ke sinus dan kosinus

Ambil sebuah sinar dari titik asal O dengan arah sudut $\theta$ terhadap sumbu x positif. Pilih titik $P=(a,b)\ne O$ pada sinar tersebut. Panjang OP adalah


```math
r=\sqrt{a^2+b^2}>0.
```


Definisi sinus dan kosinus ialah


```math
\sin\theta=\frac{b}{r},\qquad \cos\theta=\frac{a}{r}.
```


Mengapa hasilnya tidak bergantung pada titik yang dipilih? Jika $Q=cP$ berada pada sinar yang sama, maka $c>0$. Panjang OQ adalah $\sqrt{c^2(a^2+b^2)}=cr$. Karena itu perbandingan koordinat terhadap panjang tetap sama.

Syarat $c>0$ penting. Jika c negatif, sinar berlawanan arah, dan $\sqrt{c^2}=|c|$, bukan c. Jika $c=0$, titiknya O sehingga pembagian tidak sah.

Dengan memilih $c=1/r$, kita memperoleh titik satuan unik pada sinar:


```math
U_\theta=(\cos\theta,\sin\theta).
```


Urutannya penting: koordinat x adalah kosinus, koordinat y adalah sinus. Misalnya $P=(-3,4)$ berada pada kuadran II dan $r=5$, sehingga $\cos\theta=-3/5$ serta $\sin\theta=4/5$. Untuk $P=(6,-8)$, hasilnya $3/5$ dan $-4/5$.

![Lingkaran satuan dan tanda kuadran](assets/trig-unit-circle.svg)

| Arah | cos (x) | sin (y) |
|---|---:|---:|
| QI 0<θ<π/2 | + | + |
| QII π/2<θ<π | − | + |
| QIII π<θ<3π/2 | − | − |
| QIV 3π/2<θ<2π | + | − |
| θ=0 | 1 | 0 |
| θ=π/2 | 0 | 1 |
| θ=π | −1 | 0 |
| θ=3π/2 | 0 | −1 |
| θ=2π | 1 | 0 |

Dalam segitiga siku-siku, r adalah sisi miring. Untuk sudut lancip, a adalah kaki yang berdekatan dengan sudut dan b kaki yang berhadapan. Maka $\cos\theta=a/r$ dan $\sin\theta=b/r$. Sisi miring juga menyentuh sudut, tetapi bukan kaki samping.

Di luar kuadran I, gunakan koordinat bertanda, bukan panjang sisi positif. Catatan sumber: latihan 9 pada R1 hlm. 263 menyebut sudut antara dua kaki, sedangkan Gambar 11-20 menunjukkan sudut antara kaki a dan sisi miring c. Kita mengikuti gambar: $\cos\theta=a/c$. Jika sudutnya antara kedua kaki, sudut itu siku-siku dan kosinusnya nol.

Sekarang perluas sinus dan kosinus untuk setiap bilangan real x: gunakan arah akhir $w\in[0,2\pi)$ yang telah didefinisikan. Akibatnya, untuk setiap bilangan bulat k berlaku


```math
\sin(x+2k\pi)=\sin x,\qquad \cos(x+2k\pi)=\cos x.
```


Masukan fungsi ini berupa radian kecuali ditandai derajat. Jadi $\sin(30)$ dan $\sin(30^\circ)$ berbeda.

**Identitas dasar.** Titik U berada pada lingkaran satuan, sehingga


```math
\sin^2x+\cos^2x=1.
```


Notasi $\sin^2x$ berarti $(\sin x)^2$, bukan $\sin(x^2)$. Demikian pula $\sin(2x)$ bukan $2\sin x$; pada $x=\pi/2$ nilainya masing-masing 0 dan 2.

Dari identitas itu, $|\sin x|\le1$ dan $|\cos x|\le1$. Jika $\sin x=3/5$ dan x di kuadran II, maka $\cos x=-4/5$. Tanpa informasi kuadran, kedua tanda $\pm4/5$ mungkin. Nilai sinus 1,2 tidak mungkin untuk x real.

## 3. Nilai istimewa dari segitiga, refleksi dan rotasi

Segitiga siku-siku dengan kedua kaki sepanjang 1 memiliki sisi miring $\sqrt2$. Maka


```math
\sin(\pi/4)=\cos(\pi/4)=\frac{\sqrt2}{2}.
```


Segitiga sama sisi dengan sisi 2 dapat dibelah oleh garis tingginya menjadi dua segitiga siku-siku. Separuh alas panjangnya 1, dan tingginya $\sqrt3$. Maka untuk sudut 30 derajat:


```math
\sin(\pi/6)=\frac12,\qquad \cos(\pi/6)=\frac{\sqrt3}{2}.
```


Untuk 60 derajat, tukarkan panjang kedua kaki. Nilai ini berasal dari Pythagoras dan geometri (Bab 8.2), bukan dari dugaan atau hafalan tanpa alasan.

Untuk sudut lain, cari dahulu sudut acuan terhadap sumbu horizontal terdekat. Gunakan nilai mutlak sinus dan kosinus dari sudut acuan, kemudian beri tanda sesuai kuadran. Contoh $7\pi/6$ memiliki sudut acuan $\pi/6$ di kuadran III, sehingga sinusnya $-1/2$ dan kosinusnya $-\sqrt3/2$.

Sudut $-3\pi/4$ berakhir pada $5\pi/4$; kedua nilai adalah $-\sqrt2/2$. Untuk sudut tepat pada sumbu, baca koordinat titik satuannya.

**Kelipatan π/6: positif, nol, negatif**

| n | x=nπ/6 | Derajat bertanda | sin x | cos x |
|---:|---|---:|---|---|
| $-12$ | $-2\cdot \pi$ | $-360^{\circ}$ | $0$ | $1$ |
| $-11$ | $-11\cdot \pi /6$ | $-330^{\circ}$ | $1/2$ | $\sqrt{3}/2$ |
| $-10$ | $-5\cdot \pi /3$ | $-300^{\circ}$ | $\sqrt{3}/2$ | $1/2$ |
| $-9$ | $-3\cdot \pi /2$ | $-270^{\circ}$ | $1$ | $0$ |
| $-8$ | $-4\cdot \pi /3$ | $-240^{\circ}$ | $\sqrt{3}/2$ | $-1/2$ |
| $-7$ | $-7\cdot \pi /6$ | $-210^{\circ}$ | $1/2$ | $-\sqrt{3}/2$ |
| $-6$ | $-\pi$ | $-180^{\circ}$ | $0$ | $-1$ |
| $-5$ | $-5\cdot \pi /6$ | $-150^{\circ}$ | $-1/2$ | $-\sqrt{3}/2$ |
| $-4$ | $-2\cdot \pi /3$ | $-120^{\circ}$ | $-\sqrt{3}/2$ | $-1/2$ |
| $-3$ | $-\pi /2$ | $-90^{\circ}$ | $-1$ | $0$ |
| $-2$ | $-\pi /3$ | $-60^{\circ}$ | $-\sqrt{3}/2$ | $1/2$ |
| $-1$ | $-\pi /6$ | $-30^{\circ}$ | $-1/2$ | $\sqrt{3}/2$ |
| $0$ | $0$ | $0^{\circ}$ | $0$ | $1$ |
| $1$ | $\pi /6$ | $30^{\circ}$ | $1/2$ | $\sqrt{3}/2$ |
| $2$ | $\pi /3$ | $60^{\circ}$ | $\sqrt{3}/2$ | $1/2$ |
| $3$ | $\pi /2$ | $90^{\circ}$ | $1$ | $0$ |
| $4$ | $2\cdot \pi /3$ | $120^{\circ}$ | $\sqrt{3}/2$ | $-1/2$ |
| $5$ | $5\cdot \pi /6$ | $150^{\circ}$ | $1/2$ | $-\sqrt{3}/2$ |
| $6$ | $\pi$ | $180^{\circ}$ | $0$ | $-1$ |
| $7$ | $7\cdot \pi /6$ | $210^{\circ}$ | $-1/2$ | $-\sqrt{3}/2$ |
| $8$ | $4\cdot \pi /3$ | $240^{\circ}$ | $-\sqrt{3}/2$ | $-1/2$ |
| $9$ | $3\cdot \pi /2$ | $270^{\circ}$ | $-1$ | $0$ |
| $10$ | $5\cdot \pi /3$ | $300^{\circ}$ | $-\sqrt{3}/2$ | $1/2$ |
| $11$ | $11\cdot \pi /6$ | $330^{\circ}$ | $-1/2$ | $\sqrt{3}/2$ |
| $12$ | $2\cdot \pi$ | $360^{\circ}$ | $0$ | $1$ |

**Kelipatan π/4: positif, nol, negatif**

| n | x=nπ/4 | Derajat bertanda | sin x | cos x |
|---:|---|---:|---|---|
| $-8$ | $-2\cdot \pi$ | $-360^{\circ}$ | $0$ | $1$ |
| $-7$ | $-7\cdot \pi /4$ | $-315^{\circ}$ | $\sqrt{2}/2$ | $\sqrt{2}/2$ |
| $-6$ | $-3\cdot \pi /2$ | $-270^{\circ}$ | $1$ | $0$ |
| $-5$ | $-5\cdot \pi /4$ | $-225^{\circ}$ | $\sqrt{2}/2$ | $-\sqrt{2}/2$ |
| $-4$ | $-\pi$ | $-180^{\circ}$ | $0$ | $-1$ |
| $-3$ | $-3\cdot \pi /4$ | $-135^{\circ}$ | $-\sqrt{2}/2$ | $-\sqrt{2}/2$ |
| $-2$ | $-\pi /2$ | $-90^{\circ}$ | $-1$ | $0$ |
| $-1$ | $-\pi /4$ | $-45^{\circ}$ | $-\sqrt{2}/2$ | $\sqrt{2}/2$ |
| $0$ | $0$ | $0^{\circ}$ | $0$ | $1$ |
| $1$ | $\pi /4$ | $45^{\circ}$ | $\sqrt{2}/2$ | $\sqrt{2}/2$ |
| $2$ | $\pi /2$ | $90^{\circ}$ | $1$ | $0$ |
| $3$ | $3\cdot \pi /4$ | $135^{\circ}$ | $\sqrt{2}/2$ | $-\sqrt{2}/2$ |
| $4$ | $\pi$ | $180^{\circ}$ | $0$ | $-1$ |
| $5$ | $5\cdot \pi /4$ | $225^{\circ}$ | $-\sqrt{2}/2$ | $-\sqrt{2}/2$ |
| $6$ | $3\cdot \pi /2$ | $270^{\circ}$ | $-1$ | $0$ |
| $7$ | $7\cdot \pi /4$ | $315^{\circ}$ | $-\sqrt{2}/2$ | $\sqrt{2}/2$ |
| $8$ | $2\cdot \pi$ | $360^{\circ}$ | $0$ | $1$ |


## 4. Identitas perubahan sudut dari geometri

Refleksi terhadap sumbu x mengubah titik $(\cos x,\sin x)$ menjadi $(\cos x,-\sin x)$, yaitu titik dengan arah $-x$.


```math
\cos(-x)=\cos x,\qquad \sin(-x)=-\sin x.
```


Kosinus adalah fungsi genap, yang memenuhi $f(-x)=f(x)$. Sinus adalah fungsi ganjil, yang memenuhi $f(-x)=-f(x)$. Hubungan berlaku untuk seluruh bilangan real x.

Rotasi $\pi/2$ berlawanan arah jarum jam mengubah $(a,b)$ menjadi $(-b,a)$. Maka


```math
\sin(x+\pi/2)=\cos x,\qquad \cos(x+\pi/2)=-\sin x.
```


Rotasi $-\pi/2$ mengubah $(a,b)$ menjadi $(b,-a)$, sehingga $\cos(x-\pi/2)=\sin x$ dan $\sin(x-\pi/2)=-\cos x$. Dari sifat genap dan ganjil diperoleh juga $\sin(\pi/2-x)=\cos x$, asal istilah kosinus (sinus komplemen).

Rotasi $\pi$ menghasilkan titik yang berlawanan: $\sin(x+\pi)=-\sin x$ dan $\cos(x+\pi)=-\cos x$. Refleksi terhadap sumbu y menghasilkan $\sin(\pi-x)=\sin x$ serta $\cos(\pi-x)=-\cos x$.

Semua identitas tersebut berasal dari geometri transformasi. Rumus penjumlahan umum baru akan dibuktikan pada Bab 11.1 B.

**Menentukan sudut dari nilai fungsi.** Nyatakan interval yang diizinkan sebelum mencari solusi. Pada $[0,\pi/2]$, sinus naik dari 0 ke 1 dan kosinus turun dari 1 ke 0. Setiap nilai di antara 0 dan 1 mempunyai satu sudut unik pada interval ini.

Pada $[-\pi/2,\pi/2]$, sinus naik dari -1 ke 1. Misalnya $\sin x=-\sqrt3/2$ memberikan $x=-\pi/3$ pada interval tersebut. Kosinus pada $[0,\pi]$ turun dari 1 ke -1. Di $[0,\pi/2]$, nilai kosinus negatif tidak mempunyai solusi.

Untuk $\cos x=\sqrt2/2$ pada $[0,\pi/2]$, satu solusi adalah $\pi/4$. Jika interval diperluas menjadi $[0,2\pi)$, solusi kedua ialah $7\pi/4$. Sementara $\sin x=1/2$ di $[0,2\pi)$ menghasilkan $\pi/6$ dan $5\pi/6$.

Untuk solusi seluruh bilangan real, tambahkan $2k\pi$ pada setiap solusi dalam satu putaran, dengan k bilangan bulat. Ini mempersiapkan konsep fungsi trigonometri invers; kita belum mendefinisikan invers tanpa menentukan domain dan daerah hasil.

## 5. Aplikasi segitiga siku dan koordinat polar

Misalkan benda bergerak lurus dari P, sementara pengamat O berjarak d secara tegak lurus dari lintasan di P. Sudut antara OP dan arah pengamatan OB adalah $\theta$. Pada segitiga siku-siku OPB, c adalah jarak pengamat ke benda dan b adalah jarak yang telah ditempuh benda.


```math
\cos\theta=\frac dc,\qquad \sin\theta=\frac bc.
```


Jika $d=900$ m dan $\cos\theta=3/5$, jarak pengamat ke benda adalah $c=900/(3/5)=1500$ m. Jarak tempuh benda:


```math
b=\sqrt{1500^2-900^2}=1200\ \text{m}.
```


Bila waktu tempuh 5 menit, kecepatan rata-rata sepanjang lintasan adalah 240 m/menit, bukan c dibagi waktu. Jika benda bergerak ke arah berlawanan, jaraknya tetap tidak negatif; orientasi ditentukan terpisah.

Untuk benda yang naik vertikal, misalkan pengamat sejauh 0,8 km secara horizontal dari titik awal dan sudut elevasi $\pi/3$. Karena kosinusnya $1/2$, sisi miring adalah 1,6 km dan tinggi benda $0{,}8\sqrt3$ km.

Contoh lain:

- Jika $\sin\theta=0{,}6$ dan $c=500$ m, kaki depan 300 m dan kaki samping 400 m.
- Jika kaki samping 3 dan $\cos\theta=0{,}2$, sisi miring 15 dan kaki depan $6\sqrt6$.
- Jika kaki depan 4 dan $\sin\theta=0{,}8$, sisi miring 5 dan kaki samping 3.

Asumsikan $\theta$ lancip dan segitiga tidak degenerat. Jangan membagi dengan nol atau membulatkan hasil sebelum rumus eksak diperoleh. Pengukuran tetap bergantung pada ketepatan alat dan asumsi geometri ideal.

**Koordinat polar.** Bagi titik Kartesius $(x,y)$, tentukan $r=\sqrt{x^2+y^2}\ge0$. Jika $r>0$, arah satuannya adalah $(x/r,y/r)$. Maka


```math
x=r\cos\theta,\qquad y=r\sin\theta.
```


Untuk kembali dari koordinat Kartesius ke polar, tentukan r dan cari arah menggunakan tanda kedua koordinat. Jika $r=0$, semua sudut menggambarkan titik asal; jangan membagi dengan r.

Konvensi standar $r\ge0$ serta $0\le\theta<2\pi$ membuat representasi unik untuk $r>0$. Sistem lain kadang mengizinkan radius bertanda; dalam konvensi itu $(-r,\theta)$ berarti titik yang sama dengan $(r,\theta+\pi)$.

Istilah Kartesius berasal dari nama René Descartes (Latin Cartesius), merujuk sistem koordinat dengan dua sumbu tegak lurus.

Contoh:

- Polar $(4,-\pi/6)$ menjadi $(2\sqrt3,-2)$.
- Polar $(3,5\pi/4)$ menjadi $(-3\sqrt2/2,-3\sqrt2/2)$.
- Kartesius $(-3,3\sqrt3)$ memiliki $r=6$ dan $\theta=2\pi/3$.
- Kartesius $(-5,0)$ memiliki $r=5$ dan $\theta=\pi$.
- Kartesius $(\sqrt5,-\sqrt5)$ memiliki $r=\sqrt{10}$ dan $\theta=7\pi/4$ (atau $-\pi/4$).

Jika $a^2+b^2=1$, titik $(a,b)$ berada pada lingkaran satuan dan menentukan arah yang unik modulo $2\pi$. Bila $a>0$, representasi sudut bertanda dapat dipilih dalam $(-\pi/2,\pi/2)$ berdasarkan tanda b. Jika $a<0$, arah berada di kuadran II atau III, atau tepat pada sumbu x negatif bila $b=0$. Jika $a=0$, maka $b=\pm1$ dan arahnya vertikal.

Untuk titik umum seperti $(2,3)$, kita dapat menentukan kuadran dan arah satuan tanpa menghitung sudut desimal. Fungsi komputasional atan2(y,x) akan dipahami setelah tangen invers; itu bukan prasyarat untuk memahami koordinat polar.

## 6. Grafik sin dan cos

Pada grafik fungsi sinus, koordinat horizontal adalah sudut x dalam radian. Koordinat vertikal adalah tinggi titik pada lingkaran satuan, bukan gambar lingkaran itu sendiri.

Dalam satu putaran $[0,2\pi]$:

- Sinus mulai dari 0, naik ke 1 pada $\pi/2$, turun ke 0 pada $\pi$, turun ke -1 pada $3\pi/2$, lalu naik ke 0.
- Kosinus mulai dari 1, turun ke 0 pada $\pi/2$, turun ke -1 pada $\pi$, naik ke 0 pada $3\pi/2$, lalu naik ke 1.

Sifat naik dan turun berasal dari gerak titik pada setiap seperempat lingkaran. Pada bagian tersebut, ordinat juga dapat dipahami dari $y=\pm\sqrt{1-x^2}$ dengan absis titik lingkaran sebagai variabel. Ini bukan pembuktian menggunakan turunan; kalkulus kelak memformalkan laju perubahan.

Kedua grafik berulang setiap $2\pi$. Untuk sinus, periode T harus memenuhi $\sin T=0$, sehingga T adalah kelipatan $\pi$. Namun nilai sinus di $\pi/2$ harus tetap 1 ketika digeser T, sehingga T harus kelipatan $2\pi$. Untuk kosinus, syarat $\cos T=1$ langsung memaksa T kelipatan $2\pi$.

Periode positif terkecil keduanya adalah $2\pi$, amplitudonya 1, domain seluruh real, dan daerah hasil $[-1,1]$.

- Nol sinus: $k\pi$; nol kosinus: $\pi/2+k\pi$.
- Maksimum sinus: $\pi/2+2k\pi$; minimum: $3\pi/2+2k\pi$.
- Maksimum kosinus: $2k\pi$; minimum: $\pi+2k\pi$.

![Grafik sinus dan kosinus](assets/trig-periodic-graphs.svg)

Untuk $y=\sin(nx)$ atau $y=\cos(nx)$ dengan n bilangan bulat positif, periode menjadi $T=2\pi/n$, sedangkan amplitudo tetap 1. Lima titik contoh satu siklus berada pada absis


```math
0,\quad \frac{\pi}{2n},\quad \frac{\pi}{n},\quad \frac{3\pi}{2n},\quad \frac{2\pi}{n}.
```


Ordinat mengikuti urutan dasar yang sama; dalam interval $[0,2\pi]$ terdapat n siklus.

Untuk n negatif, gunakan $|n|$ dalam rumus periode dan sifat genap/ganjil. Bila n nol, fungsi konstan (0 atau 1); semua bilangan positif menjadi periode, sehingga tidak ada periode positif terkecil.

Perluasan bagi $y=A\sin(Bx)+D$ atau kosinus dengan $A,B\ne0$: amplitudo $|A|$, garis tengah D, daerah hasil $[D-|A|,D+|A|]$ serta periode $2\pi/|B|$. Contoh $2\sin(3x)-1$ mempunyai daerah hasil $[-3,1]$, periode $2\pi/3$, dan bernilai nol saat $\sin(3x)=1/2$.

Jika x merepresentasikan waktu, B harus mempunyai satuan radian per satuan waktu. Kita belum membahas teori gelombang.

Grafik $\sin(-x)$ merupakan pencerminan grafik sinus terhadap sumbu x (atau y). Grafik $\cos(-x)$ tetap sama. Mengubah $\sin x$ menjadi $\sin(2x)$ mempersempit siklus secara horizontal, bukan memperbesar amplitudonya.

Buat lima titik contoh terlebih dahulu, kemudian sketsakan kurvanya. Fungsi yang sebenarnya didefinisikan melalui lingkaran satuan; segmen garis yang menghubungkan titik contoh hanyalah ilustrasi.

## 7. Latihan bertingkat

1. Ubah $25^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

2. Ubah $35^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

3. Ubah $50^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

4. Ubah $65^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

5. Ubah $80^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

6. Ubah $95^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

7. Ubah $115^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

8. Ubah $125^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

9. Ubah $155^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

10. Ubah $170^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

11. Ubah $200^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

12. Ubah $255^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

13. Ubah $305^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

14. Ubah $335^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

15. Ubah $-35^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

16. Ubah $-725^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

17. Ubah $750^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

18. Ubah $1020^{\circ}$ ke radian eksak dan arah akhir pada interval $[0,360)$.

19. Ubah $\pi /12$ rad ke derajat bertanda dan tentukan arah akhir.

20. Ubah $7\cdot \pi /18$ rad ke derajat bertanda dan tentukan arah akhir.

21. Ubah $19\cdot \pi /8$ rad ke derajat bertanda dan tentukan arah akhir.

22. Ubah $-\pi /3$ rad ke derajat bertanda dan tentukan arah akhir.

23. Ubah $17\cdot \pi /6$ rad ke derajat bertanda dan tentukan arah akhir.

24. Ubah $-11\cdot \pi /4$ rad ke derajat bertanda dan tentukan arah akhir.

25. Ubah $31\cdot \pi /9$ rad ke derajat bertanda dan tentukan arah akhir.

26. Ubah $25\cdot \pi /12$ rad ke derajat bertanda dan tentukan arah akhir.

27. Ubah $-31\cdot \pi /6$ rad ke derajat bertanda dan tentukan arah akhir.

28. Ubah $13\cdot \pi /3$ rad ke derajat bertanda dan tentukan arah akhir.

29. Ubah $7\cdot \pi /5$ rad ke derajat bertanda dan tentukan arah akhir.

30. Ubah $-9\cdot \pi /8$ rad ke derajat bertanda dan tentukan arah akhir.

31. Ubah $49\cdot \pi /12$ rad ke derajat bertanda dan tentukan arah akhir.

32. Ubah $11\cdot \pi /10$ rad ke derajat bertanda dan tentukan arah akhir.

33. Ubah $15\cdot \pi /7$ rad ke derajat bertanda dan tentukan arah akhir.

34. Ubah $3\cdot \pi /2$ rad ke derajat bertanda dan tentukan arah akhir.

35. Radius 2, sudut $\pi /6$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

36. Radius 3, sudut $\pi /2$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

37. Radius 4, sudut $\pi /2$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

38. Radius 5, sudut $\pi$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

39. Radius 6, sudut $5\cdot \pi /6$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

40. Radius 7, sudut $3\cdot \pi /2$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

41. Radius 8, sudut $7\cdot \pi /6$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

42. Radius 9, sudut $\pi /4$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

43. Radius 10, sudut $\pi /3$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

44. Radius 11, sudut $3\cdot \pi /4$. Cari panjang busur dan luas sektor $(\theta \le 2\pi )$.

45. Tentukan sinus dan kosinus $-\pi$ dan sketsa arah.

46. Tentukan sinus dan kosinus $-5\cdot \pi /4$ dan sketsa arah.

47. Tentukan sinus dan kosinus $-2\cdot \pi /3$ dan sketsa arah.

48. Tentukan sinus dan kosinus $-3\cdot \pi /4$ dan sketsa arah.

49. Tentukan sinus dan kosinus $-\pi /3$ dan sketsa arah.

50. Tentukan sinus dan kosinus $-\pi /4$ dan sketsa arah.

51. Tentukan sinus dan kosinus 0 dan sketsa arah.

52. Tentukan sinus dan kosinus $\pi /4$ dan sketsa arah.

53. Tentukan sinus dan kosinus $\pi /3$ dan sketsa arah.

54. Tentukan sinus dan kosinus $3\cdot \pi /4$ dan sketsa arah.

55. Tentukan sinus dan kosinus $2\cdot \pi /3$ dan sketsa arah.

56. Tentukan sinus dan kosinus $5\cdot \pi /4$ dan sketsa arah.

57. Sinar melalui $(3,4)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

58. Sinar melalui $(-3,4)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

59. Sinar melalui $(-5,-12)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

60. Sinar melalui $(5,-12)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

61. Sinar melalui $(0,7)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

62. Sinar melalui $(-8,0)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

63. Sinar melalui $(9,12)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

64. Sinar melalui $(8,-15)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

65. Sinar melalui $(-20,21)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

66. Sinar melalui $(7,24)$. Hitung r, $\sin  \theta$ dan $\cos  \theta$.

67. Sudut kuadran I, $|\sin  \theta |=3/5$. Cari $\sin$ dan $\cos$.

68. Sudut kuadran II, $|\sin  \theta |=3/5$. Cari $\sin$ dan $\cos$.

69. Sudut kuadran III, $|\sin  \theta |=3/5$. Cari $\sin$ dan $\cos$.

70. Sudut kuadran IV, $|\sin  \theta |=3/5$. Cari $\sin$ dan $\cos$.

71. Sudut kuadran I, $|\sin  \theta |=5/13$. Cari $\sin$ dan $\cos$.

72. Sudut kuadran II, $|\sin  \theta |=5/13$. Cari $\sin$ dan $\cos$.

73. Sudut kuadran III, $|\sin  \theta |=5/13$. Cari $\sin$ dan $\cos$.

74. Sudut kuadran IV, $|\sin  \theta |=5/13$. Cari $\sin$ dan $\cos$.

75. Sudut kuadran I, $|\sin  \theta |=8/17$. Cari $\sin$ dan $\cos$.

76. Sudut kuadran II, $|\sin  \theta |=8/17$. Cari $\sin$ dan $\cos$.

77. Sudut kuadran III, $|\sin  \theta |=8/17$. Cari $\sin$ dan $\cos$.

78. Sudut kuadran IV, $|\sin  \theta |=8/17$. Cari $\sin$ dan $\cos$.

79. Sudut kuadran I, $|\sin  \theta |=7/25$. Cari $\sin$ dan $\cos$.

80. Sudut kuadran II, $|\sin  \theta |=7/25$. Cari $\sin$ dan $\cos$.

81. Sudut kuadran III, $|\sin  \theta |=7/25$. Cari $\sin$ dan $\cos$.

82. Sudut kuadran IV, $|\sin  \theta |=7/25$. Cari $\sin$ dan $\cos$.

83. Pengamat berada pada jarak tegak lurus 300 m dari awal lintasan, sudut ke objek $\pi /6$. Cari jarak pengamat ke objek.

84. Pengamat berada pada jarak tegak lurus 400 m dari awal lintasan, sudut ke objek $\pi /4$. Cari jarak pengamat ke objek.

85. Pengamat berada pada jarak tegak lurus 500 m dari awal lintasan, sudut ke objek $\pi /3$. Cari jarak pengamat ke objek.

86. Pengamat berada pada jarak tegak lurus 600 m dari awal lintasan, sudut ke objek $\pi /6$. Cari jarak pengamat ke objek.

87. Pengamat berada pada jarak tegak lurus 700 m dari awal lintasan, sudut ke objek $\pi /4$. Cari jarak pengamat ke objek.

88. Pengamat berada pada jarak tegak lurus 800 m dari awal lintasan, sudut ke objek $\pi /3$. Cari jarak pengamat ke objek.

89. Pengamat berada pada jarak tegak lurus 900 m dari awal lintasan, sudut ke objek $\pi /6$. Cari jarak pengamat ke objek.

90. Pengamat berada pada jarak tegak lurus 1000 m dari awal lintasan, sudut ke objek $\pi /4$. Cari jarak pengamat ke objek.

91. Pengamat berada pada jarak tegak lurus 1100 m dari awal lintasan, sudut ke objek $\pi /3$. Cari jarak pengamat ke objek.

92. Pengamat berada pada jarak tegak lurus 1200 m dari awal lintasan, sudut ke objek $\pi /6$. Cari jarak pengamat ke objek.

93. Pengamat 5 km dari dasar benda naik vertikal. Jika $\cos  \theta =1/5$, berapa jarak pengamat ke objek?

94. Pengamat 6 km dari dasar benda naik vertikal. Jika $\cos  \theta =3/10$, berapa jarak pengamat ke objek?

95. Pengamat 7 km dari dasar benda naik vertikal. Jika $\cos  \theta =2/5$, berapa jarak pengamat ke objek?

96. Pengamat 8 km dari dasar benda naik vertikal. Jika $\cos  \theta =1/2$, berapa jarak pengamat ke objek?

97. Pengamat 9 km dari dasar benda naik vertikal. Jika $\cos  \theta =3/5$, berapa jarak pengamat ke objek?

98. Pengamat 10 km dari dasar benda naik vertikal. Jika $\cos  \theta =7/10$, berapa jarak pengamat ke objek?

99. Pengamat 11 km dari dasar benda naik vertikal. Jika $\cos  \theta =4/5$, berapa jarak pengamat ke objek?

100. Pengamat 12 km dari dasar benda naik vertikal. Jika $\cos  \theta =1/5$, berapa jarak pengamat ke objek?

101. Pengamat 13 km dari dasar benda naik vertikal. Jika $\cos  \theta =3/10$, berapa jarak pengamat ke objek?

102. Pengamat 14 km dari dasar benda naik vertikal. Jika $\cos  \theta =2/5$, berapa jarak pengamat ke objek?

103. Kaki samping $a=5, \cos  \theta =1/10$; sisi miring?

104. Kaki depan $b=6, \sin  \theta =1/5$; sisi miring?

105. Sisi miring $c=7, \cos  \theta =3/10$; kaki samping?

106. Sisi miring $c=8, \sin  \theta =2/5$; kaki depan?

107. Kaki samping $a=9, \cos  \theta =1/2$; sisi miring?

108. Kaki depan $b=10, \sin  \theta =3/5$; sisi miring?

109. Sisi miring $c=11, \cos  \theta =7/10$; kaki samping?

110. Sisi miring $c=12, \sin  \theta =1/10$; kaki depan?

111. Kaki samping $a=13, \cos  \theta =1/5$; sisi miring?

112. Kaki depan $b=14, \sin  \theta =3/10$; sisi miring?

113. Sisi miring $c=15, \cos  \theta =2/5$; kaki samping?

114. Sisi miring $c=16, \sin  \theta =1/2$; kaki depan?

115. Gambarkan polar $(1,-\pi )$ dan ubah Kartesius.

116. Gambarkan polar $(2,-5\cdot \pi /4)$ dan ubah Kartesius.

117. Gambarkan polar $(3,-2\cdot \pi /3)$ dan ubah Kartesius.

118. Gambarkan polar $(4,-3\cdot \pi /4)$ dan ubah Kartesius.

119. Gambarkan polar $(5,-\pi /3)$ dan ubah Kartesius.

120. Gambarkan polar $(1,-\pi /4)$ dan ubah Kartesius.

121. Gambarkan polar $(2,0)$ dan ubah Kartesius.

122. Gambarkan polar $(3,\pi /4)$ dan ubah Kartesius.

123. Gambarkan polar $(4,\pi /3)$ dan ubah Kartesius.

124. Gambarkan polar $(5,3\cdot \pi /4)$ dan ubah Kartesius.

125. Gambarkan polar $(1,2\cdot \pi /3)$ dan ubah Kartesius.

126. Gambarkan polar $(2,5\cdot \pi /4)$ dan ubah Kartesius.

127. Kartesius $(2,2)$, cari polar utama.

128. Kartesius $(-4,-4)$, cari polar utama.

129. Kartesius $(3,3\sqrt{3})$, cari polar utama.

130. Kartesius $(-2,2\sqrt{3})$, cari polar utama.

131. Kartesius $(0,-7)$, cari polar utama.

132. Kartesius $(8,0)$, cari polar utama.

133. Kartesius $(-9,0)$, cari polar utama.

134. Kartesius $(\sqrt{5},-\sqrt{5})$, cari polar utama.

135. Kartesius $(0,0)$, cari polar utama.

136. Kartesius $(-4,-4\sqrt{3})$, cari polar utama.

137. Temukan semua $\theta$ dengan $\sin  \theta =\sqrt{2}/2, [0,\pi /2]$.

138. Temukan semua $\theta$ dengan $\sin  \theta =1/2, [0,\pi /2]$.

139. Temukan semua $\theta$ dengan $\sin  \theta =\sqrt{3}/2, [0,\pi /2]$.

140. Temukan semua $\theta$ dengan $\cos  \theta =1/2, [0,\pi /2]$.

141. Temukan semua $\theta$ dengan $\cos  \theta =\sqrt{2}/2, [0,\pi /2]$.

142. Temukan semua $\theta$ dengan $\cos  \theta =\sqrt{3}/2, [0,\pi /2]$.

143. Temukan semua $\theta$ dengan $\sin  \theta =-1/2, [-\pi /2,\pi /2]$.

144. Temukan semua $\theta$ dengan $\sin  \theta =-\sqrt{2}/2, [-\pi /2,\pi /2]$.

145. Temukan semua $\theta$ dengan $\sin  \theta =-\sqrt{3}/2, [-\pi /2,\pi /2]$.

146. Temukan semua $\theta$ dengan $\sin  \theta =0, [-\pi /2,\pi /2]$.

147. Temukan semua $\theta$ dengan $\cos  \theta =0, [0,\pi /2]$.

148. Temukan semua $\theta$ dengan $\cos  \theta =1, [0,\pi /2]$.

149. Temukan semua $\theta$ dengan $\cos  \theta =-1/2, [0,\pi /2]$.

150. Temukan semua $\theta$ dengan $\sin  \theta =1, [0,2\pi )$.

151. Temukan semua $\theta$ dengan $\sin  \theta =-1/2, [0,2\pi )$.

152. Temukan semua $\theta$ dengan $\cos  \theta =1/2, [0,2\pi )$.

153. Sketsa $y=\sin (1x)$. Beri periode dan lima titik contoh satu siklus.

154. Sketsa $y=\cos (1x)$. Beri periode dan lima titik contoh satu siklus.

155. Sketsa $y=\sin (2x)$. Beri periode dan lima titik contoh satu siklus.

156. Sketsa $y=\cos (2x)$. Beri periode dan lima titik contoh satu siklus.

157. Sketsa $y=\sin (3x)$. Beri periode dan lima titik contoh satu siklus.

158. Sketsa $y=\cos (3x)$. Beri periode dan lima titik contoh satu siklus.

159. Sketsa $y=\sin (4x)$. Beri periode dan lima titik contoh satu siklus.

160. Sketsa $y=\cos (4x)$. Beri periode dan lima titik contoh satu siklus.

161. Sketsa $y=\sin (5x)$. Beri periode dan lima titik contoh satu siklus.

162. Sketsa $y=\cos (5x)$. Beri periode dan lima titik contoh satu siklus.

163. Sketsa $y=\sin (-1x)$. Beri periode dan lima titik contoh satu siklus.

164. Sketsa $y=\cos (-1x)$. Beri periode dan lima titik contoh satu siklus.

165. Sketsa $y=\sin (-2x)$. Beri periode dan lima titik contoh satu siklus.

166. Sketsa $y=\cos (-2x)$. Beri periode dan lima titik contoh satu siklus.

167. Sketsa $y=\sin (-3x)$. Beri periode dan lima titik contoh satu siklus.

168. Sketsa $y=\cos (-3x)$. Beri periode dan lima titik contoh satu siklus.

169. Sketsa $y=\sin (-4x)$. Beri periode dan lima titik contoh satu siklus.

170. Sketsa $y=\cos (-4x)$. Beri periode dan lima titik contoh satu siklus.

171. Sketsa $y=\sin (-5x)$. Beri periode dan lima titik contoh satu siklus.

172. Sketsa $y=\cos (-5x)$. Beri periode dan lima titik contoh satu siklus.

173. Mengapa radian rasio $s/r$ tak berdimensi?

174. Area sektor jari-jari r dengan sudut $3\pi$?

175. Mengapa $\sqrt{c^2}=|c|$ penting dalam bukti ketidakbergantungan sinar?

176. Sinar $(0,0)$ dapat mendefinisikan sinus dan kosinus?

177. Buktikan $\sin ^2+\cos ^2=1$.

178. $\sin ^2x$ sama dengan $\sin (x^2)$?

179. Buktikan sifat genap atau ganjil sinus ganjil dan kosinus genap.

180. Buktikan $\sin (x+\pi /2)=\cos  x$.

181. Buktikan $\cos (x-\pi /2)=\sin  x$.

182. Apa daerah hasil sinus dan kosinus?

183. Cos masukan $-1.2$ mungkin real?

184. Polar titik $r=0$ mempunyai berapa arah?

185. Jika $a^2+b^2=1$ apakah ada $\theta$ dengan $\cos  \theta =a, \sin  \theta =b$?

186. Bedakan $y=\sin 2x$ dengan $y=2\sin x$.

187. Buktikan periode terkecil $\cos =2\pi$.

188. Mengapa $\sin (k\pi )=0$ belum membuat $\pi$ periode?

189. Sebut interval monoton $\sin$ dan $\cos$ selama $[0,2\pi ]$.

190. Grafik $\sin (-x), \cos (-x)$ dibanding asli?

191. Apa mode kalkulator jika masukan $\pi /3$?

192. Jika $\theta$ sudut di antara dua kaki segitiga siku-siku, $\cos \theta =0.3$ mungkin?


## 8. Pembahasan latihan

1. $5\cdot \pi /36$ rad; arah akhir $25^{\circ}$.

2. $7\cdot \pi /36$ rad; arah akhir $35^{\circ}$.

3. $5\cdot \pi /18$ rad; arah akhir $50^{\circ}$.

4. $13\cdot \pi /36$ rad; arah akhir $65^{\circ}$.

5. $4\cdot \pi /9$ rad; arah akhir $80^{\circ}$.

6. $19\cdot \pi /36$ rad; arah akhir $95^{\circ}$.

7. $23\cdot \pi /36$ rad; arah akhir $115^{\circ}$.

8. $25\cdot \pi /36$ rad; arah akhir $125^{\circ}$.

9. $31\cdot \pi /36$ rad; arah akhir $155^{\circ}$.

10. $17\cdot \pi /18$ rad; arah akhir $170^{\circ}$.

11. $10\cdot \pi /9$ rad; arah akhir $200^{\circ}$.

12. $17\cdot \pi /12$ rad; arah akhir $255^{\circ}$.

13. $61\cdot \pi /36$ rad; arah akhir $305^{\circ}$.

14. $67\cdot \pi /36$ rad; arah akhir $335^{\circ}$.

15. $-7\cdot \pi /36$ rad; arah akhir $325^{\circ}$.

16. $-145\cdot \pi /36$ rad; arah akhir $355^{\circ}$.

17. $25\cdot \pi /6$ rad; arah akhir $30^{\circ}$.

18. $17\cdot \pi /3$ rad; arah akhir $300^{\circ}$.

19. $15^{\circ}$; utama $15^{\circ}$.

20. $70^{\circ}$; utama $70^{\circ}$.

21. $855/2^{\circ}$; utama $135/2^{\circ}$.

22. $-60^{\circ}$; utama $300^{\circ}$.

23. $510^{\circ}$; utama $150^{\circ}$.

24. $-495^{\circ}$; utama $225^{\circ}$.

25. $620^{\circ}$; utama $260^{\circ}$.

26. $375^{\circ}$; utama $15^{\circ}$.

27. $-930^{\circ}$; utama $150^{\circ}$.

28. $780^{\circ}$; utama $60^{\circ}$.

29. $252^{\circ}$; utama $252^{\circ}$.

30. $-405/2^{\circ}$; utama $315/2^{\circ}$.

31. $735^{\circ}$; utama $15^{\circ}$.

32. $198^{\circ}$; utama $198^{\circ}$.

33. $2700/7^{\circ}$; utama $180/7^{\circ}$.

34. $270^{\circ}$; utama $270^{\circ}$.

35. $s=\pi /3; A=\pi /3$.

36. $s=3\cdot \pi /2; A=9\cdot \pi /4$.

37. $s=2\cdot \pi ; A=4\cdot \pi$.

38. $s=5\cdot \pi ; A=25\cdot \pi /2$.

39. $s=5\cdot \pi ; A=15\cdot \pi$.

40. $s=21\cdot \pi /2; A=147\cdot \pi /4$.

41. $s=28\cdot \pi /3; A=112\cdot \pi /3$.

42. $s=9\cdot \pi /4; A=81\cdot \pi /8$.

43. $s=10\cdot \pi /3; A=50\cdot \pi /3$.

44. $s=33\cdot \pi /4; A=363\cdot \pi /8$.

45. $\sin =0, \cos =-1$, sudut utama $\pi$.

46. $\sin =\sqrt{2}/2, \cos =-\sqrt{2}/2$, sudut utama $3\cdot \pi /4$.

47. $\sin =-\sqrt{3}/2, \cos =-1/2$, sudut utama $4\cdot \pi /3$.

48. $\sin =-\sqrt{2}/2, \cos =-\sqrt{2}/2$, sudut utama $5\cdot \pi /4$.

49. $\sin =-\sqrt{3}/2, \cos =1/2$, sudut utama $5\cdot \pi /3$.

50. $\sin =-\sqrt{2}/2, \cos =\sqrt{2}/2$, sudut utama $7\cdot \pi /4$.

51. $\sin =0, \cos =1$, sudut utama 0.

52. $\sin =\sqrt{2}/2, \cos =\sqrt{2}/2$, sudut utama $\pi /4$.

53. $\sin =\sqrt{3}/2, \cos =1/2$, sudut utama $\pi /3$.

54. $\sin =\sqrt{2}/2, \cos =-\sqrt{2}/2$, sudut utama $3\cdot \pi /4$.

55. $\sin =\sqrt{3}/2, \cos =-1/2$, sudut utama $2\cdot \pi /3$.

56. $\sin =-\sqrt{2}/2, \cos =-\sqrt{2}/2$, sudut utama $5\cdot \pi /4$.

57. $r=5, \sin =4/5, \cos =3/5$.

58. $r=5, \sin =4/5, \cos =-3/5$.

59. $r=13, \sin =-12/13, \cos =-5/13$.

60. $r=13, \sin =-12/13, \cos =5/13$.

61. $r=7, \sin =1, \cos =0$.

62. $r=8, \sin =0, \cos =-1$.

63. $r=15, \sin =4/5, \cos =3/5$.

64. $r=17, \sin =-15/17, \cos =8/17$.

65. $r=29, \sin =21/29, \cos =-20/29$.

66. $r=25, \sin =24/25, \cos =7/25$.

67. $3/5, 4/5$.

68. $3/5, -4/5$.

69. $-3/5, -4/5$.

70. $-3/5, 4/5$.

71. $5/13, 12/13$.

72. $5/13, -12/13$.

73. $-5/13, -12/13$.

74. $-5/13, 12/13$.

75. $8/17, 15/17$.

76. $8/17, -15/17$.

77. $-8/17, -15/17$.

78. $-8/17, 15/17$.

79. $7/25, 24/25$.

80. $7/25, -24/25$.

81. $-7/25, -24/25$.

82. $-7/25, 24/25$.

83. $\cos =\sqrt{3}/2; c=300/\cos =600\sqrt{3}/3$ m.

84. $\cos =\sqrt{2}/2; c=400/\cos =400\sqrt{2}$ m.

85. $\cos =1/2; c=500/\cos =1000$ m.

86. $\cos =\sqrt{3}/2; c=600/\cos =1200\sqrt{3}/3$ m.

87. $\cos =\sqrt{2}/2; c=700/\cos =700\sqrt{2}$ m.

88. $\cos =1/2; c=800/\cos =1600$ m.

89. $\cos =\sqrt{3}/2; c=900/\cos =1800\sqrt{3}/3$ m.

90. $\cos =\sqrt{2}/2; c=1000/\cos =1000\sqrt{2}$ m.

91. $\cos =1/2; c=1100/\cos =2200$ m.

92. $\cos =\sqrt{3}/2; c=1200/\cos =2400\sqrt{3}/3$ m.

93. 25 km $(a/cos)$.

94. 20 km $(a/cos)$.

95. $35/2$ km $(a/cos)$.

96. 16 km $(a/cos)$.

97. 15 km $(a/cos)$.

98. $100/7$ km $(a/cos)$.

99. $55/4$ km $(a/cos)$.

100. 60 km $(a/cos)$.

101. $130/3$ km $(a/cos)$.

102. 35 km $(a/cos)$.

103. 50.

104. 30.

105. $21/10$.

106. $16/5$.

107. 18.

108. $50/3$.

109. $77/10$.

110. $6/5$.

111. 65.

112. $140/3$.

113. 6.

114. 8.

115. $(1\cdot -1, 1\cdot 0)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 1.

116. $(2\cdot -\sqrt{2}/2, 2\cdot \sqrt{2}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 2.

117. $(3\cdot -1/2, 3\cdot -\sqrt{3}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 3.

118. $(4\cdot -\sqrt{2}/2, 4\cdot -\sqrt{2}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 4.

119. $(5\cdot 1/2, 5\cdot -\sqrt{3}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 5.

120. $(1\cdot \sqrt{2}/2, 1\cdot -\sqrt{2}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 1.

121. $(2\cdot 1, 2\cdot 0)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 2.

122. $(3\cdot \sqrt{2}/2, 3\cdot \sqrt{2}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 3.

123. $(4\cdot 1/2, 4\cdot \sqrt{3}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 4.

124. $(5\cdot -\sqrt{2}/2, 5\cdot \sqrt{2}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 5.

125. $(1\cdot -1/2, 1\cdot \sqrt{3}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 1.

126. $(2\cdot -\sqrt{2}/2, 2\cdot -\sqrt{2}/2)$; gunakan perkalian eksak yang ditunjukkan; jari-jari 2.

127. $(2\sqrt{2}, \pi /4)$.

128. $(4\sqrt{2}, 5\pi /4)$.

129. $(6, \pi /3)$.

130. $(4, 2\pi /3)$.

131. $(7, 3\pi /2)$.

132. $(8, 0)$.

133. $(9, \pi )$.

134. $(\sqrt{10}, 7\pi /4)$.

135. Radius 0; semua sudut $\theta$ menggambarkan titik asal.

136. $(8, 4\pi /3)$.

137. $\pi /4$.

138. $\pi /6$.

139. $\pi /3$.

140. $\pi /3$.

141. $\pi /4$.

142. $\pi /6$.

143. $-\pi /6$.

144. $-\pi /4$.

145. $-\pi /3$.

146. 0.

147. $\pi /2$.

148. 0.

149. tidak ada.

150. $\pi /2$.

151. $7\pi /6,11\pi /6$.

152. $\pi /3,5\pi /3$.

153. $T=2\cdot \pi ; x=[0, \pi /2, \pi , 3\cdot \pi /2, 2\cdot \pi ], y=[0, 1, 0, -1, 0]$; amplitudo 1.

154. $T=2\cdot \pi ; x=[0, \pi /2, \pi , 3\cdot \pi /2, 2\cdot \pi ], y=[1, 0, -1, 0, 1]$; amplitudo 1.

155. $T=\pi ; x=[0, \pi /4, \pi /2, 3\cdot \pi /4, \pi ], y=[0, 1, 0, -1, 0]$; amplitudo 1.

156. $T=\pi ; x=[0, \pi /4, \pi /2, 3\cdot \pi /4, \pi ], y=[1, 0, -1, 0, 1]$; amplitudo 1.

157. $T=2\cdot \pi /3; x=[0, \pi /6, \pi /3, \pi /2, 2\cdot \pi /3], y=[0, 1, 0, -1, 0]$; amplitudo 1.

158. $T=2\cdot \pi /3; x=[0, \pi /6, \pi /3, \pi /2, 2\cdot \pi /3], y=[1, 0, -1, 0, 1]$; amplitudo 1.

159. $T=\pi /2; x=[0, \pi /8, \pi /4, 3\cdot \pi /8, \pi /2], y=[0, 1, 0, -1, 0]$; amplitudo 1.

160. $T=\pi /2; x=[0, \pi /8, \pi /4, 3\cdot \pi /8, \pi /2], y=[1, 0, -1, 0, 1]$; amplitudo 1.

161. $T=2\cdot \pi /5; x=[0, \pi /10, \pi /5, 3\cdot \pi /10, 2\cdot \pi /5], y=[0, 1, 0, -1, 0]$; amplitudo 1.

162. $T=2\cdot \pi /5; x=[0, \pi /10, \pi /5, 3\cdot \pi /10, 2\cdot \pi /5], y=[1, 0, -1, 0, 1]$; amplitudo 1.

163. $T=2\cdot \pi ; x=[0, \pi /2, \pi , 3\cdot \pi /2, 2\cdot \pi ], y=[0, -1, 0, 1, 0]$; amplitudo 1.

164. $T=2\cdot \pi ; x=[0, \pi /2, \pi , 3\cdot \pi /2, 2\cdot \pi ], y=[1, 0, -1, 0, 1]$; amplitudo 1.

165. $T=\pi ; x=[0, \pi /4, \pi /2, 3\cdot \pi /4, \pi ], y=[0, -1, 0, 1, 0]$; amplitudo 1.

166. $T=\pi ; x=[0, \pi /4, \pi /2, 3\cdot \pi /4, \pi ], y=[1, 0, -1, 0, 1]$; amplitudo 1.

167. $T=2\cdot \pi /3; x=[0, \pi /6, \pi /3, \pi /2, 2\cdot \pi /3], y=[0, -1, 0, 1, 0]$; amplitudo 1.

168. $T=2\cdot \pi /3; x=[0, \pi /6, \pi /3, \pi /2, 2\cdot \pi /3], y=[1, 0, -1, 0, 1]$; amplitudo 1.

169. $T=\pi /2; x=[0, \pi /8, \pi /4, 3\cdot \pi /8, \pi /2], y=[0, -1, 0, 1, 0]$; amplitudo 1.

170. $T=\pi /2; x=[0, \pi /8, \pi /4, 3\cdot \pi /8, \pi /2], y=[1, 0, -1, 0, 1]$; amplitudo 1.

171. $T=2\cdot \pi /5; x=[0, \pi /10, \pi /5, 3\cdot \pi /10, 2\cdot \pi /5], y=[0, -1, 0, 1, 0]$; amplitudo 1.

172. $T=2\cdot \pi /5; x=[0, \pi /10, \pi /5, 3\cdot \pi /10, 2\cdot \pi /5], y=[1, 0, -1, 0, 1]$; amplitudo 1.

173. Numerator dan penyebut keduanya panjang satuan sama, sehingga rasio angka tak berdimensi.

174. Jika sapuan dihitung keberulangan, $3\pi r^2/2$; bukan daerah sektor biasa, satu putaran sudah cakram lalu half overlap.

175. c>0 untuk sinar sama, penyebut c r. c<0 menghasilkan arah kaki depan dan tanda sinus dan kosinus berbeda.

176. Tidak, titik asal tidak memberi arah dan pembagi $r=0$.

177. Unit titik memiliki koordinat cos,sin dan norma 1.

178. Tidak, yang pertama kuadrat nilai sinus.

179. Refleksi terhadap sumbu x memetakan $(\cos x,\sin x)$ ke $(\cos x,-\sin x)$, yang mempunyai arah $-x$.

180. Rotasi seperempat putaran berlawanan arah jarum jam memetakan $(a,b)$ ke $(-b,a)$. Sinus baru adalah koordinat y, yaitu a.

181. Rotasi seperempat putaran searah jarum jam memetakan $(a,b)$ ke $(b,-a)$. Kosinus baru adalah koordinat x, yaitu b.

182. $[-1,1]$. Dari norma satuan dan setiap koordinat nilai tercapai.

183. Tidak, $|cos|\le 1$.

184. Semua $\theta$ memetakan titik asal, arah tidak unik.

185. Ya, $(a,b)$ pada lingkaran satuan menentukan sinar dan sudut unik modulo $2\pi$.

186. Pertama periode $\pi$ dan amplitudo 1; kedua periode $2\pi$ dan amplitudo 2.

187. Untuk periode T, $cosT=\cos 0=1 \Rightarrow T=2\pi k$; positif terkecil $2\pi$.

188. Karena $\sin (\pi /2+\pi )=-1$ sedangkan $\sin \pi /2=1$.

189. Sin naik $[0,\pi /2]$ dan[3π/2,2π], turun $[\pi /2,3\pi /2]$. Cos turun $[0,\pi ]$, naik $[\pi ,2\pi ]$.

190. Sin dicerminkan, $\cos$ sama karena sifat genap atau ganjil.

191. RAD; derajat ekuivalen60° di DEG.

192. Tidak, $\theta =\pi /2, \cos 0$; rasio $\cos  a/c$ berlaku sudut antara kaki samping kaki dan sisi miring.


## 9. Evaluasi mandiri

Target 20/25. Nyatakan domain, interval sudut, satuan, bentuk akar eksak sebelum desimal. Grafik harus menunjukkan nol, ekstrem, periode dan skala.

1. Ubah $155^{\circ}$ ke radian.

2. Ubah $-17\pi /6$ ke derajat bertanda dan utama.

3. $R=5, \theta =2\pi /3$, panjang busur dan luas sektor?

4. Jika $x=-13\pi /4$, representasi $2\pi n+w$?

5. Sinar melalui $(-7,24)$, sinus dan kosinus?

6. Sinar di QIV, $\sin =-5/13. \cos$?

7. $\sin  5\pi /6$ dan $\cos  5\pi /6$?

8. $\sin  -\pi /4, \cos  -\pi /4$.

9. $\sin  23\pi /6, \cos  23\pi /6$.

10. Mengapa $x=r \cos \theta , y=r \sin \theta$ sah $r=0$?

11. Polar $(6,5\pi /6)$ menjadi Kartesius?

12. Kartesius $(-2,-2\sqrt{3})$ jadi polar utama?

13. Jika $(a,b)=(0,1)$, arah sudut $\theta$?

14. Selesaikan $\sin  \theta =-\sqrt{2}/2, \theta \in [-\pi /2,\pi /2]$.

15. Selesaikan $\cos  \theta =-\sqrt{3}/2, \theta \in [0,2\pi )$.

16. Buktikan $\sin (x+\pi /2)=\cos  x$.

17. Buktikan $\sin ^2x+\cos ^2x=1$.

18. Pengamat kaki samping120 m, $\cos  \theta =3/5$; sisi miring dan kaki depan?

19. Sisi miring 30 cm, $\sin  \theta =0.8$, kaki depan dan kaki samping?

20. Grafik $y=\sin 4x$, periode dan amplitudo?

21. Grafik $y=\cos (-5x)$, periode dan nilai $x=0$?

22. Grafik $y=3\sin 2x-4$, daerah hasil/periode?

23. Apakah $\cos (-x)=-\cos  x$?

24. Di $[0,2\pi ]$ kapan $\sin$ mencapai minimum?

25. Apakah $\cos  \theta =1.1$ mungkin bagi $\theta$ real?


## 10. Pembahasan evaluasi dan audit

1. $31\pi /36$.

2. $-510^{\circ}$, utama210°.

3. $10\pi /3,25\pi /3$.

4. $n=-2,w=3\pi /4$.

5. $\sin 24/25, \cos -7/25$.

6. $+12/13$.

7. $1/2,-\sqrt{3}/2$.

8. $-\sqrt{2}/2,\sqrt{2}/2$.

9. $-1/2,\sqrt{3}/2$ (utama11π/6).

10. Kedua ruas kanan 0, semua $\theta$ memetakan titik asal; rumus arah divide dengan r tidak sah.

11. $(-3\sqrt{3},3)$.

12. $(4,4\pi /3)$.

13. $\pi /2$ modulo $2\pi$.

14. $-\pi /4$.

15. $5\pi /6,7\pi /6$.

16. Rotasi $+\pi/2$ pada vektor satuan $(\cos x,\sin x)$ memberi $(-\sin x,\cos x)$.

17. Norma titik lingkaran satuan adalah 1. Kuadrat norma merupakan jumlah kuadrat kedua koordinat.

18. 200 m,160 m.

19. 24 cm,18 cm.

20. $\pi /2,1$.

21. $2\pi /5,1$.

22. $[-7,-1],\pi$.

23. Tidak, kosinus genap; $x=0$ memberi $1\ne -1$.

24. $x=3\pi /2$, nilai $-1$.

25. Tidak, lingkaran satuan memberi nilai mutlak koordinat tidak lebih besar dari 1.


**Audit:** R1 §§11.1–11.3 dibaca penuh hlm.249–266, termasuk semua keluarga latihan akhir. Pengukuran sudut melalui rasio luas dan busur, konversi rasional multiple π, arah sembarang bertanda/periodik, lingkaran satuan dan ketidakbergantungan sinar, tanda empat kuadran, segitiga istimewa, identitas π/2/sifat genap atau ganjil, seluruh tabel positif/negatif kelipatan π/6 dan π/4, model jarak/ketinggian, polar dua arah dan titik asal, solusi terbatas, grafik sinus dan kosinus, n=2…5 dan sifat genap atau ganjil. Kekeliruan tekstual p263 sudut di antara kedua kaki diperjelas sesuai gambar aslinya. Elaborasi periode positif terkecil dan skala grafik orisinal. Tangen belum ditutup dalam bagian ini.
