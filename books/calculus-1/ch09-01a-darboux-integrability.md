# Bab 9.1 A — Integral Darboux: membangun akumulasi dari batas

Sebelumnya kita mempelajari turunan sebagai perubahan lokal. Kini kita membalik pertanyaan: jika laju perubahan diberikan, berapa perubahan total yang terjadi? Kita belum akan menggunakan antiturunan. Justru kita ingin mendefinisikan integral tanpa mengasumsikan teorema yang menghubungkan integral dengan turunan.

Prasyarat: supremum dan infimum, kelengkapan bilangan real, jumlah berhingga, nilai mutlak, kekontinuan seragam pada interval tertutup, serta teorema nilai ekstrem.

## 1. Akumulasi berhingga dan luas bertanda

Bayangkan wadah yang dihubungkan dengan pompa. Selama dua menit, air masuk dengan laju 3 liter per menit. Selama satu menit berikutnya, air keluar dengan laju 5 liter per menit. Selama tiga menit terakhir, air masuk dengan laju 2 liter per menit.

Perubahan volume total adalah

```math
3\cdot2+(-5)\cdot1+2\cdot3=7\ \mathrm{liter}.
```

Jumlah volume yang berpindah tanpa memperhatikan arahnya adalah 17 liter. Dua bilangan tersebut menjawab dua pertanyaan berbeda.

Integral berasal dari bahasa Latin *integer*, yang berarti utuh. Tanda $\int$ yang digunakan Leibniz berasal dari bentuk panjang huruf S, singkatan dari jumlah. Integral menggabungkan kontribusi-kontribusi kecil menjadi suatu hasil keseluruhan.

### Dari laju konstan ke laju berubah

Misalkan laju $f$ tidak konstan. Bagi waktu pengamatan menjadi bagian-bagian pendek. Pada bagian ke-$i$, gunakan tinggi perkiraan $h_i$ dan lebar $\Delta t_i$. Perubahan total diperkirakan dengan

```math
\sum_{i=1}^{n} h_i\Delta t_i.
```

Huruf sigma kapital $\sum$ adalah singkatan operator penjumlahan. Indeks $i$ berjalan dari 1 sampai $n$.

Kita membutuhkan dua hal yang berbeda:

- definisi yang menentukan nilai integral secara unik;
- alasan yang menjamin nilai itu ada untuk fungsi yang sedang dipelajari.

Gambar persegi panjang membantu membuat dugaan. Namun gambar tidak membuktikan bahwa semua pendekatan menghasilkan bilangan yang sama.

### Luas dan tanda

Jika $f(x)\ge0$ pada $[a,b]$, integral akan memberikan luas daerah di antara grafik dan sumbu horizontal, dibatasi pada interval tersebut. Jika $f(x)\le0$, integral memberikan negatif luas daerah itu.

Untuk fungsi positif pada sebagian interval dan negatif pada bagian lain, integral memberi selisih luas positif dan luas negatif. Luas geometris biasa tidak pernah negatif.

Misalnya grafik laju $v(t)$ dalam meter per detik dikalikan dengan lebar waktu dalam detik menghasilkan perpindahan dalam meter. Jika perpindahan bersih nol, belum tentu benda tidak bergerak.

Kelak, jika $f$ dan $|f|$ terintegral, total luas geometris dapat dinyatakan dengan integral $|f|$. Kita belum memakai teorema integrabilitas nilai mutlak sebelum membuktikannya pada bagian selanjutnya.

## 2. Partisi, mesh, infimum dan supremum; jumlah Darboux

Misalkan $a\lt b$ dan $f:[a,b]\to\mathbb R$ terbatas. Terbatas berarti tersedia bilangan real $B\ge0$ sehingga $|f(x)|\le B$ bagi semua $x$ pada domain.

Partisi $P$ dari $[a,b]$ adalah himpunan berhingga titik yang setelah diurutkan memenuhi

```math
a=t_0\lt t_1\lt \cdots\lt t_n=b.
```

Kita memiliki $n+1$ titik dan $n$ subinterval tertutup $I_i=[t_{i-1},t_i]$. Panjang subinterval dan ukuran mesh adalah

```math
\Delta_i=t_i-t_{i-1}\gt 0,\qquad
\|P\|=\max_{1\le i\le n}\Delta_i.
```

Kata *partisi* berasal dari Latin *partitio*, pembagian. *Mesh* adalah istilah Inggris untuk ukuran lubang jaring; di sini besarnya sel terlebar. Ini bukan jumlah titik ataupun rata-rata lebar.

Sebagai contoh $P=\{1,1.5,3,4\}$ memiliki tiga lebar $0.5,1.5,1$, sehingga $\|P\|=1.5$.

### Tinggi yang dijamin berada di bawah dan di atas

Untuk setiap subinterval, definisikan

```math
m_i=\inf_{x\in I_i}f(x),\qquad
M_i=\sup_{x\in I_i}f(x).
```

Infimum ialah batas bawah terbesar; supremum ialah batas atas terkecil. Kata tersebut berasal dari Latin *infimus* (terendah) dan *supremus* (tertinggi). Keduanya ada sebagai bilangan real karena himpunan nilai $f(I_i)$ tidak kosong dan terbatas.

Batas-batas itu tidak harus dicapai. Misalnya $f(x)=x$ jika $0\le x\lt 1$ dan $f(1)=0$. Pada $[0,1]$, supremumnya 1 tetapi tidak ada $x$ yang memberikan nilai 1. Maksimum tidak ada.

Jumlah bawah dan atas Darboux, dinamai dari matematikawan Gaston Darboux, didefinisikan sebagai

```math
L(f,P)=\sum_{i=1}^{n}m_i\Delta_i,
\qquad
U(f,P)=\sum_{i=1}^{n}M_i\Delta_i.
```

Selalu $m_i\le M_i$ dan $\Delta_i\gt 0$. Karena itu

```math
L(f,P)\le U(f,P).
```

Selisihnya disebut gap atau celah pendekatan:

```math
G(f,P)=U(f,P)-L(f,P)
=\sum_{i=1}^{n}(M_i-m_i)\Delta_i.
```

Selisih lokal $M_i-m_i$ dinamai osilasi pada subinterval itu. Istilah osilasi berasal dari Latin *oscillare*, berayun. Dalam definisi ini, fungsi tidak harus benar-benar berayun secara berkala; kita hanya mengukur rentang nilainya.

### Contoh utuh: fungsi yang tidak monoton

Ambil $f(x)=x^2-1$ pada $[-2,2]$ dan $P=\{-2,-1,1,2\}$.

| Subinterval | Lebar | Infimum | Supremum | Kontribusi bawah | Kontribusi atas |
| --- | ---: | ---: | ---: | ---: | ---: |
| $[-2,-1]$ | 1 | 0 | 3 | 0 | 3 |
| $[-1,1]$ | 2 | -1 | 0 | -2 | 0 |
| $[1,2]$ | 1 | 0 | 3 | 0 | 3 |

Dengan menjumlahkan kolom terakhir,

```math
L=-2,\qquad U=6,\qquad G=8.
```

Jangan memilih tinggi ekstrem hanya dari dua ujung. Pada subinterval tengah, nilai terkecil dicapai di 0. Menggunakan dua ujung sebagai minimum dan maksimum akan menghasilkan jumlah bawah yang keliru.

## 3. Penghalusan partisi dan perbandingan silang

Partisi $Q$ disebut penghalusan (*refinement*) dari $P$ jika $P\subseteq Q$. Semua titik sebelumnya dipertahankan; mungkin ada titik tambahan.

Misalkan hanya satu subinterval $[u,v]$ dari $P$ yang dibagi oleh titik $w$ di antaranya. Tulis $m,M$ untuk infimum dan supremum lama, dan $m_1,M_1,m_2,M_2$ untuk kedua bagian baru.

Karena kedua himpunan nilai baru merupakan bagian dari himpunan nilai awal,

```math
m\le m_1,\quad m\le m_2,\qquad
M_1\le M,\quad M_2\le M.
```

Kalikan kedua ketaksamaan batas bawah dengan lebar yang positif, lalu jumlahkan:

```math
m(v-u)=m(w-u)+m(v-w)
\le m_1(w-u)+m_2(v-w).
```

Demikian pula,

```math
M_1(w-u)+M_2(v-w)\le M(v-u).
```

Subinterval lain tidak berubah. Menyisipkan sejumlah berhingga titik satu demi satu membuktikan

```math
L(f,P)\le L(f,Q)\le U(f,Q)\le U(f,P).
```

Dengan demikian $G(f,Q)\le G(f,P)$.

Tidak berarti kedua ketaksamaan selalu ketat. Pada fungsi konstan, penghalusan tidak mengubah jumlah mana pun.

### Penghalusan bersama

Dua partisi berbeda tidak selalu dapat dibandingkan melalui inklusi. Ambil $P=\{0,1,3\}$ dan $Q=\{0,2,3\}$. Titik 1 hanya ada pada $P$; titik 2 hanya ada pada $Q$.

Definisikan $R=P\cup Q$ dan urutkan titik-titiknya. Ini merupakan penghalusan bersama (*common refinement*). Maka

```math
L(f,P)\le L(f,R)\le U(f,R)\le U(f,Q).
```

Inilah teorema penting: untuk setiap dua partisi $P,Q$,

```math
L(f,P)\le U(f,Q).
```

Kita tidak memakai konsep luas untuk membuktikannya. Sebaliknya, hasil ini yang memungkinkan konsep luas dibangun tanpa berputar-putar secara logis.

### Menguji secara numerik

Untuk $f(x)=x$ pada $[0,3]$, partisi $P=\{0,1,3\}$ memberi

```math
L(f,P)=0\cdot1+1\cdot2=2,
\qquad U(f,P)=1\cdot1+3\cdot2=7.
```

Partisi $Q=\{0,2,3\}$ memberi

```math
L(f,Q)=2,\qquad U(f,Q)=7.
```

Penghalusan bersama $R=\{0,1,2,3\}$ memberi $L=3$ dan $U=6$. Kedua batas membaik walaupun kedua partisi lama tidak saling mengandung.

## 4. Definisi integrabilitas Darboux dan kriteria epsilon

Himpunan semua jumlah bawah terbatas di atas oleh $U(f,Q)$ untuk partisi sembarang $Q$. Himpunan semua jumlah atas terbatas di bawah oleh $L(f,P)$ untuk partisi sembarang $P$.

Kelengkapan $\mathbb R$ memungkinkan kita mendefinisikan dua bilangan:

```math
\underline{I}(f)=\sup_P L(f,P),\qquad
\overline{I}(f)=\inf_P U(f,P).
```

Keduanya berhingga. Untuk semua $P$, hasil bagian sebelumnya memberi

```math
L(f,P)\le\underline{I}(f)\le
\overline{I}(f)\le U(f,P).
```

Jika keduanya sama, fungsi disebut terintegral Darboux pada $[a,b]$ dan kita mendefinisikan

```math
\int_a^b f(x)\,dx=\underline{I}(f)=\overline{I}(f).
```

Huruf $x$ merupakan variabel terikat. Mengganti namanya dengan $t$ tidak mengubah nilai integral, asalkan tidak terjadi penangkapan variabel yang telah digunakan untuk parameter lain. Tanda $dx$ menentukan variabel integrasi, bukan suatu bilangan positif terkecil.

Jika kedua batas tidak sama, tidak ada satu nilai integral Darboux. Kita tidak boleh memilih titik tengah kedua batas sebagai definisi pengganti.

### Kriteria epsilon

**Teorema.** Fungsi terbatas $f$ pada $[a,b]$ terintegral jika dan hanya jika

```math
\forall\varepsilon\gt 0\ \exists P:
\quad U(f,P)-L(f,P)\lt \varepsilon.
```

Huruf Yunani epsilon $\varepsilon$ menandakan toleransi positif yang dapat dipilih sekecil apa pun.

**Arah pertama.** Andaikan kriteria tersebut terpenuhi. Untuk sembarang epsilon positif, pilih $P$ yang memenuhi kriteria. Karena

```math
0\le\overline{I}(f)-\underline{I}(f)
\le U(f,P)-L(f,P)\lt \varepsilon,
```

selisih kedua batas adalah nol. Jika selisih merupakan bilangan positif $d$, memilih $\varepsilon=d/2$ akan menyangkal ketaksamaan.

**Arah kedua.** Andaikan kedua batas sama dengan $I$. Sifat supremum dan infimum menyediakan partisi $P_1,P_2$ dengan

```math
L(f,P_1)\gt I-\varepsilon/2,\qquad
U(f,P_2)\lt I+\varepsilon/2.
```

Ambil penghalusan bersama $R=P_1\cup P_2$. Maka

```math
U(f,R)-L(f,R)
\le U(f,P_2)-L(f,P_1)\lt \varepsilon.
```

Teorema terbukti.

### Menentukan nilai tanpa antiturunan

Untuk $f(x)=x$ pada $[0,b]$, dengan $b\gt 0$, ambil partisi seragam $t_i=ib/n$. Karena fungsi naik,

```math
L=\frac{b^2}{n^2}\sum_{i=1}^{n}(i-1)
=\frac{b^2(n-1)}{2n},
```

```math
U=\frac{b^2}{n^2}\sum_{i=1}^{n}i
=\frac{b^2(n+1)}{2n}.
```

Gap adalah $b^2/n$. Untuk suatu epsilon positif, pilih bilangan bulat $n\gt b^2/\varepsilon$. Fungsi terintegral dan nilai tunggal yang diapit untuk semua $n$ adalah

```math
\int_0^b x\,dx=\frac{b^2}{2}.
```

Ini hasil dari definisi, bukan hasil mengingat suatu rumus antiturunan. Perhitungan pangkat lebih tinggi secara sistematis dan partisi geometri akan dipelajari dalam unit CI09.11.

### Hati-hati dengan klaim umum

Jika $L(f,P)=U(f,Q)$ untuk dua partisi yang mungkin berbeda, penghalusan bersama memaksa gap nol pada $R=P\cup Q$. Setiap osilasi di subinterval $R$ nol, karena semua lebar positif.

Artinya $f$ konstan pada setiap subinterval tertutup. Subinterval bersebelahan memiliki titik ujung bersama, sehingga semua konstanta sama. Jadi hanya fungsi konstan yang mempunyai satu jumlah bawah sama dengan satu jumlah atas pada interval positif panjang.

## 5. Fungsi langkah, titik tunggal, dan kegagalan integrabilitas

Fungsi langkah (*step function*) adalah fungsi yang konstan pada setiap subinterval terbuka dari suatu partisi berhingga. Nilainya di titik-titik pemisah boleh berbeda dari konstanta di kedua sisinya.

Untuk pembuktian formal, misalkan $f=c_i$ pada $(t_{i-1},t_i)$ dan $|f|\le B$. Kita akan melihat bahwa

```math
\int_a^b f(x)\,dx=
\sum_{i=1}^{n}c_i(t_i-t_{i-1}).
```

Tutup titik-titik pemisah dan kedua ujung interval dengan selang kecil yang total lebar kurang dari $\varepsilon/(2B+1)$. Jadikan seluruh ujung selang bagian dari partisi, beserta titik pemisah.

Subinterval yang tidak terkena titik pemisah memiliki osilasi nol. Subinterval kecil yang menampung titik pemisah memiliki osilasi paling banyak $2B$. Karena itu gap lebih kecil dari epsilon.

Nilai integral sama dengan jumlah lebar dikali tinggi $c_i$: di luar selang kecil, semua kontribusi cocok dengan nilai tersebut; di dalam selang kecil selisih total paling banyak $2B$ kali lebar total. Dengan membuat lebar total mendekati nol, kedua bilangan harus sama.

### Contoh dengan nilai ujung aneh

Definisikan pada $[0,5]$ fungsi yang bernilai 4 pada $(0,2)$, bernilai -1 pada $(2,5)$, serta memiliki nilai $f(0)=-10$, $f(2)=80$, dan $f(5)=12$.

Nilai terintegralnya

```math
4\cdot2+(-1)\cdot3=5.
```

Tiga nilai di titik pemisah memengaruhi beberapa jumlah Darboux, tetapi tidak nilai integral. Masing-masing dapat ditampung dalam selang yang panjangnya sebarang kecil.

### Mengubah nilai pada finit banyak titik

Jika $f$ terintegral dan $g=f$ kecuali di finit banyak titik, $g$ terbatas karena hanya finit banyak nilai real baru ditambahkan.

Pilih sebuah partisi yang membuat gap $f$ lebih kecil dari $\varepsilon/2$. Haluskan dengan batas selang kecil di sekitar semua titik perubahan. Di luar selang kecil, osilasi $g$ sama dengan osilasi $f$; di dalam selang, osilasinya dibatasi oleh $2C$, dengan $C$ batas bersama $|f|$ dan $|g|$.

Buat total lebar bagian kecil kurang dari $\varepsilon/[2(2C+1)]$. Dengan demikian gap $g$ kurang dari epsilon. Keduanya terintegral, dan pada partisi yang sama selisih masing-masing jumlah bawah hanya mungkin muncul pada selang kecil. Selisih ini dapat dibuat kurang dari sembarang toleransi. Nilai integral keduanya sama.

Perhatikan: bila titik perubahan tepat di titik partisi, kedua subinterval yang berbatasan dapat terpengaruh. Karena itu kita menempatkan titik interior dalam lingkungan kecil yang mencakup sisi kiri dan kanan, bukan menganggap satu titik pemisah langsung menghilangkan masalah.

### Contoh tidak terintegral: dua himpunan rapat

Sebuah himpunan disebut rapat dalam suatu interval jika setiap subinterval terbuka tak kosong memuat anggotanya.

Bilangan rasional dan irasional masing-masing rapat di $\mathbb R$. Definisikan fungsi $d$ pada $[2,5]$:

```math
d(x)=
\begin{cases}
4,&x\in\mathbb Q,\\
-2,&x\notin\mathbb Q.
\end{cases}
```

Setiap subinterval positif panjang memiliki infimum -2 dan supremum 4. Jadi untuk setiap partisi,

```math
L(d,P)=-6,\qquad U(d,P)=12,\qquad G=18.
```

Celakanya bukan kurang banyaknya titik partisi. Tidak ada partisi yang dapat mengurangi gap.

Fungsi tak terbatas seperti $1/x$ untuk $0\lt x\le1$ dengan nilai berhingga di 0 juga tidak terintegral Darboux pada $[0,1]$. Namun alasannya berbeda: syarat awal keterbatasan gagal. Integral tak wajar pada domain terbuka merupakan definisi lain yang akan dipelajari pada Calculus II.

### Tak berhingga diskontinuitas tidak otomatis gagal

Definisikan fungsi $T$ pada $[0,1]$:

```math
T(x)=
\begin{cases}
1/q,&x=p/q\text{ dalam bentuk tereduksi},\ q\gt 0,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Ini fungsi Thomae, yang digunakan sebelumnya untuk menyelidiki kekontinuan. Setiap subinterval memuat bilangan irasional, sehingga setiap jumlah bawah nol.

Untuk $\varepsilon\gt 0$, pilih bilangan bulat $N\gt 2/\varepsilon$. Hanya finit banyak pecahan di $[0,1]$ dengan penyebut $q\le N$. Tutup semua titik tersebut dengan selang kecil yang total lebar kurang dari $\varepsilon/2$. Pada bagian lain, $T(x)\lt 1/N$ untuk titik rasional dan $T(x)=0$ untuk titik irasional.

Bentuk partisi dari ujung selang tersebut. Karena $T\le1$,

```math
U(T,P)\le \frac{\varepsilon}{2}
+\frac{1}{N}\cdot1\lt \varepsilon.
```

Maka $T$ terintegral dan integralnya nol, meskipun $T$ positif di setiap bilangan rasional.

Integrabilitas tidak dipertahankan tanpa syarat di bawah komposisi. Definisikan $g(y)=1$ jika $y\gt 0$ dan $g(y)=0$ jika $y=0$ pada $[0,1]$. Fungsi $g$ adalah fungsi langkah terintegral, tetapi $g\circ T$ adalah indikator rasional, tidak terintegral.

## 6. Mengapa fungsi kontinu pada interval tertutup terintegral

**Teorema.** Setiap fungsi kontinu $f:[a,b]\to\mathbb R$ dengan $a\lt b$ terintegral.

Pertama, teorema nilai ekstrem menjamin $f$ terbatas. Kedua, teorema kekontinuan seragam pada interval tertutup dan terbatas menjamin bahwa satu ukuran delta dapat digunakan bagi semua pasangan titik dalam domain.

Tetapkan $\varepsilon\gt 0$. Pilih $\delta\gt 0$ sehingga

```math
|x-y|\lt \delta
\implies |f(x)-f(y)|\lt 
\frac{\varepsilon}{2(b-a)}
```

untuk semua $x,y\in[a,b]$.

Ambil partisi dengan $\|P\|\lt \delta$. Pada setiap $I_i$, semua pasangan titik berjarak kurang dari delta. Karena fungsi kontinu pada $I_i$, terdapat titik yang mencapai maksimum dan titik yang mencapai minimum.

Akibatnya,

```math
M_i-m_i\lt \frac{\varepsilon}{2(b-a)}.
```

Jika tidak memakai pencapaian ekstrem, batas tak ketat juga cukup karena faktor 2 masih menyediakan ruang. Kalikan dengan lebar dan jumlahkan:

```math
G(f,P)\le
\frac{\varepsilon}{2(b-a)}
\sum_{i=1}^{n}\Delta_i
=\frac{\varepsilon}{2}\lt \varepsilon.
```

Maka $f$ terintegral.

### Ukuran error yang dapat dihitung

Jika $f$ memenuhi ketaksamaan Lipschitz dengan konstanta $K\ge0$,

```math
|f(x)-f(y)|\le K|x-y|,
```

maka pada setiap subinterval $M_i-m_i\le K\Delta_i$. Karena $\Delta_i\le\|P\|$,

```math
G(f,P)\le K\sum_{i=1}^{n}\Delta_i^2
\le K(b-a)\|P\|.
```

Ini batas yang cukup: gap aktual dapat lebih kecil.

Contohnya $f(x)=x^2$ pada $[-1,3]$ memenuhi Lipschitz dengan $K=6$, sebab

```math
|x^2-y^2|=|x-y||x+y|\le6|x-y|.
```

Partisi seragam dengan $n$ bagian memiliki mesh $4/n$, sehingga gap paling banyak $96/n$. Untuk menjamin gap kurang dari $0.1$, pilih $n=961$ atau lebih.

### Mengapa interval tertutup penting

Fungsi $1/x$ kontinu pada $(0,1]$ tetapi tidak terbatas. Kekontinuan saja tanpa domain yang memenuhi hipotesis tidak membuktikan teorema ini.

Sebaliknya, fungsi terbatas yang tidak kontinu di sebuah titik dapat terintegral. Teorema ini merupakan kondisi cukup, bukan kondisi perlu.

## 7. Monotoni, diskontinuitas berhingga, dan apitan fungsi langkah

### Bukti untuk fungsi monoton

Misalkan $f$ tidak menurun pada $[a,b]$. Nilai terkecil dan terbesar pada setiap $I_i$ adalah $f(t_{i-1})$ dan $f(t_i)$. Oleh karena itu

```math
G(f,P)=\sum_{i=1}^{n}
[f(t_i)-f(t_{i-1})]\Delta_i.
```

Semua selisih tinggi tidak negatif. Dengan memakai mesh,

```math
G(f,P)\le \|P\|
\sum_{i=1}^{n}[f(t_i)-f(t_{i-1})]
=\|P\|[f(b)-f(a)].
```

Jumlah dalam kurung saling menghapus secara berteleskop. Dengan memperkecil mesh, gap dapat dibuat sekecil apa pun. Jika $f$ tidak naik, gunakan selisih $f(t_{i-1})-f(t_i)$; hasilnya $G\le\|P\||f(b)-f(a)|$.

Untuk partisi seragam, batas tersebut adalah kesamaan. Kita tidak membutuhkan turunan atau kekontinuan.

Sebagai contoh nondecreasing dengan tak berhingga titik loncat, definisikan

```math
h(x)=\sum_{\substack{k\ge1\\ 1/k\le x}}2^{-k},
\quad x\in[0,1].
```

Himpunan indeks bertambah ketika $x$ bertambah; semua suku tidak negatif dan jumlah total paling banyak 1. Fungsi ini memiliki loncatan sebesar $2^{-k}$ di setiap $1/k$. Teorema monoton menunjukkan bahwa ia terintegral walaupun memiliki tak berhingga diskontinuitas.

### Fungsi terbatas dengan finit banyak diskontinuitas

Misalkan $f$ terbatas, $|f|\le B$, dan kontinu pada $[a,b]$ kecuali di finit banyak titik $d_1,\ldots,d_k$.

Untuk $\varepsilon\gt 0$:

1. Tutup semua titik diskontinuitas dengan lingkungan relatif yang jumlah lebarnya kurang dari $\varepsilon/(4B+1)$.
2. Gabungkan selang yang bertumpang tindih menjadi finit banyak selang. Pilih batas sehingga setiap diskontinuitas interior ada di bagian dalam selang, bukan di ujungnya.
3. Komplemen bagian dalam selang adalah gabungan finit banyak interval tertutup yang bebas diskontinuitas, kecuali ujung domain yang sudah berada dalam selang buruk bila merupakan diskontinuitas.
4. Pada setiap interval baik, $f$ kontinu seragam. Karena jumlah interval berhingga, pilih satu ukuran mesh yang cukup kecil untuk semua interval baik sehingga osilasinya paling banyak $\varepsilon/[2(b-a)]$.
5. Bentuk partisi dengan semua batas lingkungan dan subdivisi interval baik.

Kontribusi selang buruk terhadap gap kurang dari $2B\varepsilon/(4B+1)\lt \varepsilon/2$. Kontribusi selang baik paling banyak $\varepsilon/2$. Maka gap kurang dari epsilon.

Ini membuktikan integrabilitas. Syarat terbatas tidak dapat diabaikan: singularitas tak terbatas di satu titik tetap melanggar definisi Darboux.

### Karakterisasi dengan apitan fungsi langkah

**Teorema.** Fungsi terbatas $f$ terintegral jika dan hanya jika untuk setiap $\varepsilon\gt 0$ terdapat fungsi langkah $s,t$ dengan

```math
s(x)\le f(x)\le t(x)\quad(x\in[a,b]),
\qquad
\int_a^b t-\int_a^b s\lt \varepsilon.
```

Bukti arah pertama: ambil partisi $P$ dengan gap kurang dari epsilon. Pada bagian dalam setiap $I_i$, tetapkan $s=m_i$, $t=M_i$. Di titik-titik partisi, tetapkan $s=t=f$ agar ketaksamaan titik demi titik tetap berlaku. Karena nilai finit banyak titik tidak mengubah integral fungsi langkah,

```math
\int_a^b s=L(f,P),\qquad
\int_a^b t=U(f,P).
```

Bukti arah sebaliknya: jika $s\le f\le t$, maka untuk setiap partisi $P$,

```math
L(s,P)\le L(f,P),\qquad U(f,P)\le U(t,P).
```

Akibatnya $\underline I(s)\le\underline I(f)$ dan $\overline I(f)\le\overline I(t)$. Gunakan integrabilitas kedua fungsi langkah:

```math
0\le\overline I(f)-\underline I(f)
\le\int_a^b t-\int_a^b s\lt \varepsilon.
```

Karena epsilon sebarang positif, $f$ terintegral.

Kita menggunakan ketaksamaan langsung pada jumlah bawah dan atas; belum mengandaikan integral $f$ ada.

### Apitan kontinu sebagai penguatan

Apabila $f$ terintegral dan $|f|\le B$, sebenarnya $f$ dapat diapit oleh fungsi kontinu $g\le f\le h$ dengan selisih integral sekecil apa pun.

Mulai dari fungsi langkah bawah dan atas seperti di atas. Di sekitar tiap titik partisi, gunakan lingkungan kecil. Pertahankan tinggi konstanta lama di luar lingkungan. Untuk fungsi bawah, ganti nilai dekat setiap titik pemisah dengan transisi linear dari tinggi konstanta kiri menuju $-B$ tepat di titik pemisah, kemudian menuju konstanta kanan. Pada setiap sisi, transisi tidak melampaui konstanta bawah lama. Untuk fungsi atas, lakukan hal serupa menuju $B$.

Kedua fungsi baru kontinu dan tetap mengapit $f$, termasuk pada titik pemisah. Perubahan pada jumlah luas masing-masing paling banyak $2B$ kali lebar total lingkungan; kesimpulan ini juga dapat diperoleh langsung dengan jumlah Darboux, sebab selisih terbatas dan nol di luar lingkungan. Pilih gap langkah kurang dari $\varepsilon/2$, lalu lebar lingkungan cukup kecil sehingga total perubahan kurang dari $\varepsilon/2$.

Hasil ini menjelaskan perbedaan antara aproksimasi integral dan aproksimasi seragam terhadap $f$. Fungsi kontinu yang mengapit dapat berjauhan secara vertikal pada lingkungan kecil, tetapi kontribusi luas selisihnya tetap kecil.

### Tambahan: titik kekontinuan harus ada dalam setiap subinterval terbuka

Klaim ini tidak berarti semua fungsi terintegral kontinu.

Untuk subinterval positif panjang $J\subseteq[a,b]$, pilih partisi induk yang memiliki ujung $J$ sebagai titiknya dan gap kurang dari $\eta$ kali panjang $J$. Jika semua subinterval di dalam $J$ memiliki osilasi sekurangnya $\eta$, kontribusi total dari $J$ saja sekurangnya $\eta|J|$. Kontradiksi.

Jadi ada subinterval tertutup positif panjang di dalam $J$ dengan osilasi kurang dari $\eta$. Di dalam interior subinterval tersebut, pilih interval tertutup yang lebih pendek. Ulangi dengan $\eta=1/n$ dan panjang paling besar $1/n$, selalu memilih interval berikutnya di dalam interior interval sebelumnya.

Teorema interval bersarang memberi titik bersama $x_*$. Untuk setiap toleransi positif, pilih $n$ besar sehingga osilasi interval ke-$n$ lebih kecil dari toleransi; $x_*$ berada dalam interior interval tersebut, karena interval berikutnya berada di sana. Jadi semua titik cukup dekat dengan $x_*$ memiliki nilai fungsi dekat dengan $f(x_*)$.

Ini membuktikan kekontinuan di $x_*$. Menerapkan argumen pada setiap interval terbuka membuktikan himpunan titik kontinu rapat. Di sini kita tidak membuktikan karakterisasi lengkap menggunakan ukuran himpunan diskontinuitas.

### Kapan semua jumlah bawah sama?

Misalkan $f$ terintegral dan $m=\inf_{[a,b]}f$. Semua jumlah bawah sama tepat ketika himpunan nilai mendekati $m$ rapat dalam arti setiap subinterval positif panjang memiliki infimum $m$.

Jika syarat tersebut berlaku, semua jumlah bawah sama dengan $m(b-a)$. Sebaliknya, partisi kasar $\{a,b\}$ memiliki jumlah bawah $m(b-a)$. Bila suatu interval positif panjang memiliki infimum lebih besar dari $m$, masukkan ujungnya ke partisi. Kontribusi interval itu melampaui $m$ kali lebarnya, kontribusi lain minimal $m$ kali lebar. Jumlah bawah meningkat, kontradiksi.

Untuk fungsi kontinu, keadaan ini memaksa $f\equiv m$. Jika $f(x)\gt m$ pada satu titik, kekontinuan akan memberikan interval dengan infimum lebih besar dari $m$. Fungsi Thomae menunjukkan mengapa hipotesis kontinu penting.

## 8. Linearitas, skalar, pemisahan dan orientasi

Kata *linearitas* berkaitan dengan struktur yang mempertahankan penjumlahan dan perkalian skalar. Di sini bukan pernyataan bahwa semua grafik berupa garis lurus.

### Penjumlahan

Misalkan $f,g$ terintegral pada interval yang sama. Pada suatu subinterval,

```math
\inf f+\inf g\le\inf(f+g),\qquad
\sup(f+g)\le\sup f+\sup g.
```

Contoh $f(x)=x$, $g(x)=-x$ pada $[0,1]$ menunjukkan ketaksamaan pertama dapat ketat: jumlah infimum -1, tetapi infimum jumlah 0.

Dengan mengalikan lebar dan menjumlahkan, diperoleh

```math
L(f,P)+L(g,P)\le L(f+g,P)
\le U(f+g,P)\le U(f,P)+U(g,P).
```

Untuk setiap epsilon positif pilih masing-masing partisi dengan gap kurang dari $\varepsilon/2$, lalu gunakan penghalusan bersama. Keseluruhan rantai mempunyai lebar kurang dari epsilon, jadi $f+g$ terintegral.

Dua bilangan berikut berada dalam rantai luar tersebut:

```math
\int_a^b(f+g),\qquad
\int_a^b f+\int_a^b g.
```

Karena celah rantai luar dapat dibuat sebarang kecil, keduanya sama.

### Perkalian skalar

Untuk $c\gt 0$, perkalian mempertahankan urutan; maka $L(cf,P)=cL(f,P)$ dan $U(cf,P)=cU(f,P)$.

Untuk $c\lt 0$, urutan terbalik:

```math
L(cf,P)=cU(f,P),\qquad
U(cf,P)=cL(f,P).
```

Untuk kedua kasus, $G(cf,P)=|c|G(f,P)$. Jika $c=0$, fungsi konstan nol terintegral langsung.

Karena itu untuk setiap $c\in\mathbb R$,

```math
\int_a^b cf(x)\,dx=c\int_a^b f(x)\,dx.
```

Dengan penjumlahan dan skalar, diperoleh linearitas penuh untuk kombinasi linear berhingga.

### Pemisahan interval dan kebalikannya

Jika $a\lt c\lt b$ dan $f$ terintegral pada $[a,b]$, pilih partisi dengan gap kurang dari epsilon. Haluskan dengan memasukkan titik $c$. Pecah menjadi partisi $P_1$ dan $P_2$ untuk kedua interval.

Jumlah bawah, jumlah atas, dan gap pada partisi gabungan merupakan jumlah dari kedua bagian. Karena masing-masing gap tidak negatif, masing-masing harus kurang dari epsilon. Jadi $f$ terintegral pada kedua bagian.

Sebaliknya, jika $f$ terintegral pada $[a,c]$ dan $[c,b]$, pilih pada masing-masing partisi dengan gap kurang dari $\varepsilon/2$. Gabungkan partisi. Gap total kurang dari epsilon, sehingga fungsi terintegral pada keseluruhan.

Jumlah kedua integral bagian dan integral keseluruhan terletak di antara jumlah bawah dan atas gabungan. Maka

```math
\int_a^b f=\int_a^c f+\int_c^b f.
```

Pembatasan pada subinterval tertutup juga terintegral, dengan memisahkan dua kali.

### Konvensi orientasi

Definisi awal memakai $a\lt b$. Kita perlu memperluas notasi untuk interval berorientasi. Definisikan

```math
\int_a^a f=0,\qquad
\int_b^a f=-\int_a^b f\quad(a\lt b).
```

Jika semua titik berada dalam interval tempat $f$ terintegral, aturan pemisahan tetap berlaku untuk segala urutan $a,b,c$.

Misalnya jika $a\lt b\lt c$, dari aturan awal

```math
\int_a^c f=\int_a^b f+\int_b^c f.
```

Pindahkan suku terakhir ke ruas kiri dan gunakan konvensi orientasi:

```math
\int_a^c f+\int_c^b f=\int_a^b f.
```

Kasus urutan lain diperoleh dengan mengurutkan tiga titik dan membalik orientasi pada integral yang diperlukan.

Jika $f(x)=3$, integral dari 6 ke 2 adalah $3(2-6)=-12$. Tanda minus muncul karena arah batas, bukan karena tinggi grafik menjadi negatif.

### Perubahan variabel translasi dan skala: akibat langsung partisi

Untuk $h(x)=f(x-c)$ pada $[a+c,b+c]$, translasi setiap titik partisi dengan $c$. Lebar tidak berubah dan himpunan nilai fungsi pada subinterval yang bersesuaian sama. Jadi jumlah Darboux sama, integrabilitas ekuivalen, dan

```math
\int_{a+c}^{b+c}f(x-c)\,dx
=\int_a^b f(t)\,dt.
```

Untuk $k\gt 0$, pemetaan titik $t_i\mapsto kt_i$ mengalikan semua lebar dengan $k$. Jika $f$ terintegral pada $[ka,kb]$, fungsi $x\mapsto f(kx)$ terintegral pada $[a,b]$ dan

```math
\int_{ka}^{kb}f(t)\,dt
=k\int_a^b f(kx)\,dx.
```

Kebalikannya juga sah dari korespondensi satu-satu partisi. Untuk $k\lt 0$, urutan titik dibalik, lebar geometris dikali $|k|$, lalu konvensi integral berorientasi memberi faktor $k$ pada persamaan yang sama. Ini belum aturan substitusi umum dengan komposisi nonlinear.

Sebagai aplikasi notasi, anggap $g$ terintegral pada $[c,d]$, $f$ pada $[a,b]$. Parameter $x$ konstan dalam integral terhadap $y$. Oleh karena itu

```math
\int_a^b\left(\int_c^d f(x)g(y)\,dy\right)dx
=\left(\int_a^b f(x)\,dx\right)
\left(\int_c^d g(y)\,dy\right).
```

Ini dua integral biasa satu variabel. Belum ada penggunaan teorema pertukaran urutan integral multivariabel.

## Ringkasan dan kesalahan yang perlu dihindari

- Integral Darboux membutuhkan fungsi terbatas pada interval tertutup berhingga.
- Gap kecil diperoleh melalui pembuktian, bukan asumsi bahwa banyak titik pasti cukup.
- Infimum dan supremum tidak selalu dicapai.
- Keterbatasan, kekontinuan, dan integrabilitas adalah konsep berbeda.
- Fungsi monoton dan fungsi terbatas dengan finit banyak diskontinuitas terintegral; diskontinuitas tak berhingga tidak otomatis menghalangi.
- Mengubah finit banyak nilai tidak mengubah integral. Mengubah nilai pada himpunan rapat tak berhingga dapat mengubah integrabilitas.
- Skalar negatif menukar jumlah bawah dan jumlah atas; orientasi terbalik menukar tanda integral.
- Rumus nilai integral bukan antiturunan yang belum kita buktikan.

## Latihan bertahap

Jangan membaca pembahasan sebelum mencoba. Untuk pembuktian, tuliskan hipotesis dan alasan di setiap langkah.

### A. Partisi dan jumlah

1. Suatu pompa bekerja dengan laju 6 liter per menit selama 4 menit dan -3 liter per menit selama 5 menit. Hitung perubahan bersih serta volume yang berpindah tanpa tanda.
2. Tentukan subinterval, lebar, dan mesh dari $P=\{-2,-1.5,0,3\}$.
3. Pada $[0,1]$, $f(x)=1-x$ untuk $x\gt 0$, dan $f(0)=0$. Temukan infimum, supremum, minimum, dan maksimum atau jelaskan ketiadaannya.
4. Untuk $f(x)=2x+1$ pada $[0,4]$ dan $P=\{0,1,4\}$, hitung $L,U,G$.
5. Untuk $f(x)=4-x$ pada $[1,3]$ dan $P=\{1,2,3\}$, hitung $L,U,G$.
6. Untuk $f(x)=|x-1|$ pada $[-1,3]$ dan $P=\{-1,0,2,3\}$, hitung $L,U,G$.
7. Untuk $f(x)=x^2$ pada $[-2,1]$ dan $P=\{-2,-1,1\}$, hitung $L,U,G$.
8. Fungsi memenuhi $-3\le f\le5$ pada interval panjang 4. Berikan batas bawah semua $L$, batas atas semua $U$, dan batas atas setiap gap.
9. Tunjukkan bahwa membagi sebuah interval dengan lebar 5 menjadi lebar 2 dan 3, dengan minimum lama 1 dan minimum baru 2 serta 1, menambah jumlah bawah sebesar 2.
10. Beri contoh penghalusan yang menurunkan mesh tanpa mengubah kedua jumlah.

### B. Penghalusan, definisi, dan kriteria epsilon

11. Untuk $P=\{0,1,4\}$ dan $Q=\{0,2,3,4\}$, tulis penghalusan bersama. Apakah $P$ atau $Q$ menghaluskan yang lain?
12. Untuk $f(x)=x$ pada $[0,4]$, hitung $L,U$ bagi kedua partisi pada latihan 11 serta penghalusan bersamanya.
13. Buktikan penghalusan tidak dapat menambah mesh.
14. Suatu fungsi terbatas memiliki partisi dengan $L=2.1,U=2.2$. Partisi lain mempunyai $L=2.15,U=2.4$. Apakah integral sudah pasti ada? Jika ada, dalam interval apa letaknya?
15. Jika setiap $n\ge1$ memiliki $P_n$ dengan $G(f,P_n)\le5/n$, buktikan integrabilitas.
16. Jika $G(f,P)\ge1/100$ untuk setiap partisi, buktikan fungsi tidak terintegral.
17. Fungsi $f(x)=-4$ pada $[-1,2]$. Hitung integral dari definisi.
18. Untuk $f(x)=x$ pada $[0,6]$, gunakan partisi seragam untuk menentukan gap dan integralnya.
19. Untuk $f(x)=3x+2$ pada $[0,2]$, turunkan rumus $L,U$ untuk partisi seragam langsung dari sigma, kemudian tentukan integral.
20. Tunjukkan bahwa apabila satu partisi mempunyai gap nol, fungsi konstan.

### C. Fungsi langkah dan contoh batas

21. Pada $[0,7]$, $s=2$ pada $(0,3)$ dan $s=-4$ pada $(3,7)$; nilai di titik pemisah adalah 100. Hitung integral.
22. Pada $[-1,1]$, fungsi nol kecuali bernilai -9 di $x=0$. Untuk partisi $\{-1,-\eta,\eta,1\}$ dengan $0\lt \eta\lt 1$, hitung $L,U,G$ dan integral.
23. Fungsi konstan 5 pada $[0,2]$, kecuali $g(0)=-20$ dan $g(1)=40$. Tentukan integral dengan teorema perubahan berhingga.
24. Pada $[-2,2]$, $g(x)=3$ ketika rasional dan $g(x)=7$ ketika irasional. Hitung semua jumlah bawah dan atas. Apakah terintegral?
25. Jika $f(x)=x$ pada bilangan rasional dalam $[0,2]$ dan nol pada bilangan irasional, tentukan semua $L$ dan integral atas. Apakah $f$ terintegral?
26. Jelaskan mengapa $f(x)=1/x$ untuk $0\lt x\le1$ dan $f(0)=7$ tidak memenuhi definisi Darboux.
27. Untuk fungsi Thomae, sebutkan mengapa hanya finit banyak pecahan tereduksi dengan penyebut paling banyak 5 dalam $[0,1]$.
28. Jelaskan kenapa indikator himpunan rasional dapat diperoleh dari komposisi dua fungsi terintegral.
29. Beri contoh fungsi yang tak konstan, terintegral, dan semua jumlah bawahnya nol.
30. Buktikan jika fungsi kontinu memiliki semua jumlah bawah sama, maka ia konstan.

### D. Bukti integrabilitas dan apitan

31. Buktikan $f(x)=x^2+2$ terintegral pada $[-2,4]$. Beri batas Lipschitz dan batas gap berbasis mesh.
32. Untuk fungsi pada latihan 31, berapa $n$ minimal menurut batas tersebut untuk menjamin gap kurang dari 0.02 dengan partisi seragam?
33. Untuk $f(x)=\sqrt{x}$ pada $[0,9]$, gunakan ketaksamaan $|\sqrt{x}-\sqrt{y}|\le\sqrt{|x-y|}$ untuk menentukan syarat mesh yang menjamin gap kurang dari epsilon.
34. Misalkan $f$ tidak naik dari nilai 12 ke -3 sepanjang interval panjang 5. Buktikan gap partisi seragam ialah $75/n$.
35. Fungsi $q(x)=\lfloor x\rfloor$ pada $[0,4]$. Buktikan integrabilitas dengan dua metode dan hitung integral.
36. Fungsi $f$ kontinu pada $[0,6]$ kecuali di $1,2,5$ dan $|f|\le8$. Untuk membatasi kontribusi gap di lingkungan buruk kurang dari 0.03, beri syarat total lebar lingkungan.
37. Apakah fungsi monoton pada $(0,1]$ otomatis terintegral pada $[0,1]$ setelah nilai mana pun ditambahkan di 0? Jelaskan dengan contoh.
38. Untuk $f(x)=x$ pada $[0,2]$, gunakan partisi seragam dengan empat subinterval untuk membangun fungsi langkah bawah dan atas. Tetapkan nilai pada titik partisi secara eksplisit. Hitung integral masing-masing.
39. Misalkan setiap epsilon positif ada fungsi langkah $s\le f\le t$ dengan selisih integral kurang dari epsilon. Tunjukkan $f$ terintegral, tanpa menggunakan integral $f$ sebagai objek yang sudah ada.
40. Jelaskan mengapa fungsi Thomae memenuhi teorema titik kontinu rapat, tetapi indikator rasional tidak mungkin memenuhi hipotesis teorema tersebut.

### E. Operasi dan orientasi

41. Jika $L(f,P)=-3,U(f,P)=8$, hitung $L(-2f,P),U(-2f,P)$ dan gap baru.
42. Misalkan $f,g$ terintegral pada $[0,5]$ dengan integral 7 dan -2. Hitung integral $-3f+4g$.
43. Pada $[0,1]$, ambil $f(x)=x$, $g(x)=1-x$. Hitung infimum kedua fungsi dan infimum jumlah. Apakah penjumlahan infimum selalu tepat?
44. Buktikan jika $f$ terintegral pada $[-3,7]$, maka terintegral pada $[-1,4]$.
45. Jika $f$ terintegral pada $[1,4]$ dengan integral -6 dan pada $[4,9]$ dengan integral 8, hitung integral pada $[1,9]$ dan integral dari 9 ke 1.
46. Jika $\int_0^5 f=10$ serta $\int_2^5 f=7$, tentukan $\int_2^0 f$.
47. Tunjukkan bahwa $\int_1^1 f=0$ tidak mengatakan $f(1)=0$.
48. Jika $\int_0^2 f(t)\,dt=9$, hitung $\int_5^7 f(x-5)\,dx$.
49. Jika $\int_2^8 f(t)\,dt=18$, hitung $\int_1^4 f(2x)\,dx$.
50. Jika $\int_1^3 f=4$ dan $\int_0^2 g=-5$, hitung $\int_1^3(\int_0^2 f(x)g(y)\,dy)\,dx$.

## Pembahasan latihan

### A. Partisi dan jumlah

1. Perubahan bersih $6\cdot4-3\cdot5=9$ liter. Volume tanpa tanda $24+15=39$ liter.

2. Subinterval $[-2,-1.5],[-1.5,0],[0,3]$. Lebar $0.5,1.5,3$ dan mesh 3.

3. Infimum 0, dicapai di 0 maupun 1. Supremum 1, didekati saat $x\to0^+$ tetapi tidak dicapai; maksimum tidak ada.

4. Fungsi naik. Pada $[0,1]$ tinggi ekstrem 1 dan 3; pada $[1,4]$ 3 dan 9. Jadi $L=1+9=10$, $U=3+27=30$, $G=20$.

5. Fungsi turun. Tinggi ekstrem pada dua subinterval masing-masing 2 sampai 3 dan 1 sampai 2. Jadi $L=3,U=5,G=2$.

6. Subinterval pertama memberi rentang 1 sampai 2; kedua 0 sampai 1; ketiga 1 sampai 2. Lebar berturut-turut 1,2,1. Maka $L=2,U=6,G=4$.

7. Rentang pertama 1 sampai 4; kedua 0 sampai 1. Maka $L=1,U=6,G=5$.

8. Karena semua lebar berjumlah 4, $L\ge-12$ dan $U\le20$. Selisih rentang paling banyak 8 sehingga $G\le32$.

9. Kontribusi lama $1\cdot5=5$. Baru $2\cdot2+1\cdot3=7$. Bertambah 2.

10. Fungsi konstan 4 pada $[0,2]$ dengan $P=\{0,2\}$ dan $Q=\{0,1,2\}$. Mesh berkurang dari 2 ke 1, tetapi kedua jumlah selalu 8.

### B. Penghalusan, definisi, dan kriteria epsilon

11. $R=\{0,1,2,3,4\}$. Tidak satu pun partisi lama mengandung semua titik partisi lain.

12. Untuk $P$, $L=3,U=13$; untuk $Q$, $L=5,U=11$; untuk $R$, $L=6,U=10$. Masing-masing tinggi ekstrem adalah nilai ujung karena fungsi naik.

13. Setiap subinterval baru merupakan bagian suatu subinterval lama karena semua titik lama dipertahankan. Lebar baru tidak melampaui lebar lama, sehingga maksimum lebar baru tidak melampaui maksimum lama.

14. Belum pasti ada. Jika ada, integral harus berada di irisan $[2.1,2.2]\cap[2.15,2.4]=[2.15,2.2]$.

15. Untuk $\varepsilon\gt 0$ pilih $n\gt 5/\varepsilon$. Gap kurang dari epsilon, sehingga kriteria integrabilitas terpenuhi.

16. Pilih $\varepsilon=1/200$. Tidak ada partisi dengan gap sekecil itu, bertentangan dengan kriteria.

17. Semua jumlah bawah dan atas sama dengan $-4(2-(-1))=-12$. Maka integral -12.

18. Lebar $6/n$, sehingga gap $36/n$. Jumlah bawah $18(n-1)/n$ dan atas $18(n+1)/n$. Keduanya menuju 18, yang menjadi integral berdasarkan kriteria epsilon.

19. Tinggi bawah $2+6(i-1)/n$; tinggi atas $2+6i/n$. Keduanya dikali lebar $2/n$.

```math
L=4+6\frac{n-1}{n}=10-\frac6n,\qquad
U=4+6\frac{n+1}{n}=10+\frac6n.
```

Gap $12/n$; integral 10.

20. Gap merupakan jumlah suku tidak negatif $(M_i-m_i)\Delta_i$. Jika nol, seluruh osilasi nol. Fungsi konstan pada setiap subinterval tertutup dan semua konstanta sama karena ujung bersama.

### C. Fungsi langkah dan contoh batas

21. $2\cdot3-4\cdot4=-10$. Nilai titik pemisah tidak berkontribusi terhadap integral.

22. Pada subinterval tengah infimum -9 dan supremum 0. Kedua interval lain nilainya nol. Maka $L=-18\eta,U=0,G=18\eta$. Dengan $\eta$ sebarang kecil integral nol.

23. Integral konstan semula $5\cdot2=10$. Dua perubahan nilai tidak mengubah hasil.

24. Tiap interval mengandung rasional dan irasional. Maka $L=3\cdot4=12$, $U=7\cdot4=28$, gap 16 untuk setiap partisi. Tidak terintegral.

25. Semua $L=0$. Supremum pada setiap subinterval $[u,v]$ adalah $v$, karena nilai rasional mendekati $v$ dari kiri dan $f(x)\le v$ di sana. Jadi semua jumlah atas identik dengan jumlah atas fungsi $x$ pada $[0,2]$. Infimumnya 2. Integral bawah 0 dan atas 2 tidak sama.

26. Untuk setiap $B\gt 0$, ada $x$ positif kurang dari $\min(1,1/(B+1))$, sehingga $1/x\gt B$. Fungsi tak terbatas walau nilai di 0 sudah tersedia.

27. Untuk penyebut $q\le5$ dan $0\le p/q\le1$, hanya mungkin $p\in\{0,\ldots,q\}$. Gabungan lima himpunan bilangan bulat berhingga adalah berhingga. Syarat tereduksi hanya mengurangi jumlahnya.

28. Gunakan $T$ dari bagian 5 dan fungsi langkah $g(0)=0$, $g(y)=1$ untuk $0\lt y\le1$. Nilai $T$ positif tepat pada bilangan rasional. Maka komposisinya indikator rasional, tidak terintegral.

29. Fungsi nol kecuali bernilai 7 di titik $1/3$ pada $[0,1]$. Setiap subinterval memiliki infimum nol, dan titik khusus ditutupi dengan selang sebarang kecil.

30. Misalkan infimum seluruh interval $m$. Semua jumlah bawah sama dengan $m(b-a)$. Jika fungsi tidak konstan, terdapat $x$ dengan $f(x)\gt m$. Kekontinuan memberi subinterval positif panjang tempat $f$ dibatasi di bawah oleh bilangan lebih besar dari $m$. Partisi yang memuat ujung subinterval itu mempunyai jumlah bawah lebih besar, kontradiksi.

### D. Bukti integrabilitas dan apitan

31. Polinomial kontinu pada interval tertutup, sehingga terintegral. Karena $|x+y|\le8$, berlaku $|f(x)-f(y)|\le8|x-y|$. Gap paling banyak $8\cdot6\|P\|=48\|P\|$.

32. Mesh $6/n$ memberi gap paling banyak $288/n$. Untuk kurang dari 0.02 perlu $n\gt 14400$. Bilangan bulat terkecil menurut batas ini adalah 14401, bukan klaim jumlah partisi optimal aktual.

33. Untuk $x\ge y\ge0$, $(\sqrt{x}-\sqrt y)^2=x+y-2\sqrt{xy}\le x-y$, sebab $\sqrt{xy}\ge y$. Maka osilasi setiap subinterval paling banyak $\sqrt{\|P\|}$. Gap paling banyak $9\sqrt{\|P\|}$. Pilih $\|P\|\lt (\varepsilon/9)^2$.

34. Lebar $5/n$. Karena tidak naik, jumlah osilasi seluruh subinterval berteleskop menjadi $12-(-3)=15$. Maka gap $75/n$.

35. Fungsi lantai tidak menurun; ini sudah cukup. Alternatifnya, fungsi terbatas dan hanya diskontinu di finit banyak bilangan bulat pada domain. Nilai pada bagian terbuka $(0,1),(1,2),(2,3),(3,4)$ adalah 0,1,2,3. Integral $0+1+2+3=6$.

36. Osilasi maksimum 16. Jika lebar total lingkungan kurang dari $0.03/16=0.001875$, kontribusi gap pasti kurang dari 0.03.

37. Tidak. Fungsi $1/x$ menurun pada $(0,1]$ dan tak terbatas. Nilai yang ditambahkan pada 0 tidak mengubah kegagalan keterbatasan.

38. Partisi $0,0.5,1,1.5,2$. Pada setiap bagian terbuka, pilih tinggi ujung kiri untuk $s$ dan ujung kanan untuk $t$. Di semua titik partisi tetapkan keduanya sama dengan $f(x)=x$. Integral $s=0.5(0+0.5+1+1.5)=1.5$, integral $t=0.5(0.5+1+1.5+2)=2.5$.

39. Ketaksamaan titik demi titik mengakibatkan $L(s,P)\le L(f,P)$ dan $U(f,P)\le U(t,P)$. Ambil supremum dan infimum untuk memperoleh $0\le\overline I(f)-\underline I(f)\le\int t-\int s\lt \varepsilon$. Maka batas sama.

40. Thomae kontinu di setiap bilangan irasional: untuk setiap toleransi, nilai yang melampaui toleransi hanya terjadi pada finit banyak pecahan, sehingga suatu lingkungan titik irasional dapat menghindarinya. Bilangan irasional rapat. Indikator rasional diskontinu di setiap titik karena ada kedua jenis bilangan pada setiap lingkungan. Karena itu ia tidak terintegral, sesuai gap tetap.

### E. Operasi dan orientasi

41. Skalar negatif membalik. $L(-2f,P)=-2(8)=-16$, $U(-2f,P)=-2(-3)=6$, gap 22.

42. Linearitas memberi $-3(7)+4(-2)=-29$.

43. Kedua infimum nol. Jumlah fungsi konstan 1, sehingga infimum jumlah 1. Ketaksamaan infimum jumlah dapat ketat.

44. Pisahkan $[-3,7]$ di -1. Fungsi terintegral pada $[-1,7]$. Pisah lagi di 4 untuk mendapatkan integrabilitas pada $[-1,4]$.

45. Integral maju $-6+8=2$. Integral dari 9 ke 1 adalah -2.

46. $\int_0^2 f=10-7=3$. Pembalikan orientasi memberi -3.

47. Integral dengan batas sama didefinisikan nol karena panjang interval nol. Misalnya $f(1)=100$ tetap memungkinkan $\int_1^1f=0$.

48. Translasi $x=t+5$ mempertahankan semua lebar dan tinggi Darboux. Hasil 9.

49. Rumus skala positif dengan $k=2$ memberi $18=2\int_1^4 f(2x)\,dx$, sehingga hasil 9.

50. Integral dalam sama dengan $-5f(x)$, karena $x$ adalah parameter. Integrasi terhadap $x$ memberi $-5\cdot4=-20$.

## Evaluasi mandiri

Nilai maksimum 40; setiap soal bernilai 4. Untuk soal pembuktian, alokasikan satu poin untuk hipotesis yang tepat, dua poin untuk argumentasi, dan satu poin untuk kesimpulan. Target penguasaan 32/40.

1. Hitung $L,U,G$ bagi $f(x)=|x|$ pada $[-2,3]$ menggunakan $P=\{-2,-1,2,3\}$.
2. Jika $P=\{0,2,5\}$ dan $Q=\{0,1,3,5\}$, buktikan secara simbolik $L(f,P)\le U(f,Q)$ untuk sembarang fungsi terbatas, dengan menggunakan partisi yang tepat.
3. Suatu fungsi terbatas memiliki partisi $P_n$ dengan $L(f,P_n)=7-1/n$ dan $U(f,P_n)=7+2/n$. Buktikan integrabilitas dan tentukan integral.
4. Fungsi langkah bernilai -2 pada $(0,4)$ dan 3 pada $(4,6)$, dengan nilai 90 di setiap titik pemisah. Hitung integral pada $[0,6]$ dan dari 6 ke 0.
5. Pada $[0,3]$, definisikan $f(x)=2x$ jika $x$ rasional dan $f(x)=0$ jika irasional. Temukan integral bawah dan atas.
6. Fungsi memenuhi $|f(x)-f(y)|\le 5|x-y|$ pada $[-2,2]$. Berikan syarat mesh yang menjamin gap kurang dari 0.025.
7. Fungsi tidak menurun pada $[1,4]$ dari nilai -3 ke 9. Turunkan gap partisi seragam dan jumlah bagian yang menjamin gap kurang dari 0.01.
8. Buktikan fungsi yang terbatas, kontinu kecuali di dua titik interior, terintegral. Gunakan toleransi eksplisit untuk lebar lingkungan buruk dan osilasi bagian baik.
9. Buktikan linearitas untuk $-2f+3g$ dari kriteria gap dan batas ekstrem pada subinterval, dengan memperhatikan skalar negatif.
10. Jika $f$ terintegral pada $[0,8]$ dan $\int_0^2 f=5$, $\int_2^8 f=-9$, hitung $\int_4^0 f(2x)\,dx$ serta beri alasan integrabilitas fungsi yang diubah skala.

## Pembahasan evaluasi

1. Pada tiga subinterval, rentang tinggi masing-masing $[1,2]$, $[0,2]$, $[2,3]$. Lebar 1,3,1. Jadi $L=1+0+2=3$, $U=2+6+3=11$, gap 8.

2. Ambil $R=P\cup Q=\{0,1,2,3,5\}$. Penghalusan menaikkan jumlah bawah dan menurunkan jumlah atas. Maka

```math
L(f,P)\le L(f,R)\le U(f,R)\le U(f,Q).
```

3. Gap $3/n$. Untuk epsilon positif pilih $n\gt 3/\varepsilon$. Maka integral ada dan berada dalam setiap interval $[7-1/n,7+2/n]$. Satu-satunya bilangan dalam semuanya ialah 7.

4. Integral maju $-2\cdot4+3\cdot2=-2$. Integral terbalik 2. Nilai finit banyak titik pemisah tidak mengubah hasil.

5. Setiap infimum nol. Supremum pada $[u,v]$ adalah $2v$, karena bilangan rasional rapat dan fungsi tak pernah melampaui $2v$. Maka integral atas sama dengan integral $2x$ pada $[0,3]$, yaitu 9, dari perhitungan jumlah seragam untuk fungsi linear dan perkalian skalar. Integral bawah 0. Tidak terintegral.

6. Gap paling banyak $5\cdot4\|P\|=20\|P\|$. Pilih $\|P\|\lt 0.025/20=0.00125$.

7. Jumlah selisih tinggi berteleskop menjadi 12 dan lebar seragam $3/n$. Gap $36/n$. Agar kurang dari 0.01, pilih $n\gt 3600$, misalnya 3601.

8. Tulis $|f|\le B$. Pilih dua lingkungan dengan total lebar kurang dari $\varepsilon/(4B+1)$, setiap titik diskontinu berada di interior selang buruk, lalu ambil semua ujung sebagai bagian partisi. Sisa domain merupakan gabungan finit banyak interval tertutup tempat $f$ kontinu seragam. Pilih mesh pada interval baik sehingga osilasi paling banyak $\varepsilon/[2(b-a)]$. Kontribusi buruk kurang dari epsilon per dua, dan kontribusi baik paling banyak epsilon per dua. Gap kurang dari epsilon, jadi terintegral.

9. Karena $f,g$ terintegral, pilih penghalusan bersama sehingga $G(f,P)\lt \varepsilon/4$ dan $G(g,P)\lt \varepsilon/6$. Untuk $h=-2f+3g$, ketaksamaan ekstrem penjumlahan dan pembalikan skalar memberi

```math
G(h,P)\le 2G(f,P)+3G(g,P)\lt \varepsilon.
```

Jadi $h$ terintegral. Pada partisi yang sama, baik integral $h$ maupun $-2\int f+3\int g$ terletak dalam interval

```math
[-2U(f,P)+3L(g,P),\ -2L(f,P)+3U(g,P)].
```

Lebar interval tersebut kurang dari epsilon. Karena epsilon sebarang, keduanya sama.

10. Pemisahan memberi $\int_0^8 f=5-9=-4$. Skala $k=2$ memberi $\int_0^4 f(2x)\,dx=-2$. Korespondensi partisi melalui pengalian 2 mengalikan gap dengan faktor yang tetap, sehingga fungsi hasil skala terintegral. Balik orientasi untuk memperoleh $\int_4^0 f(2x)\,dx=2$.

### Remediasi

- Soal 1–3 salah: ulangi definisi infimum dan supremum, mesh, penghalusan bersama, dan kriteria epsilon.
- Soal 4–5 salah: bedakan nilai titik tunggal dengan variasi pada himpunan rapat.
- Soal 6–8 salah: latihan mengubah estimasi lokal menjadi batas global melalui penjumlahan lebar.
- Soal 9–10 salah: tinjau pembalikan skalar negatif, operasi integral dan perubahan orientasi.

## Kredit sumber dan batas cakupan

- R4 Michael Spivak, *Calculus*, edisi keempat, Bab 13, hlm. cetak 253–271 (definisi Darboux, penghalusan, batas atas/bawah, gap, integrabilitas kontinu, sifat penjumlahan dan interval), hlm. 273–281 (rumpun soal fungsi langkah, monoton, perubahan nilai titik, contoh diskontinuitas, apitan langkah/kontinu, titik kontinu rapat, translasi dan skala). Seluruh Bab 13 dan lampiran hlm. 282–284 ditinjau; bukti ekuivalensi jumlah Riemann bertanda tempat, perhitungan pangkat umum, ketaksamaan integral, luas polar dan panjang lengkung tidak diklaim selesai di naskah ini.
- R7 Richard Courant dan Herbert Robbins, *What Is Mathematics?*, edisi kedua (1996), Bab VIII §1, hlm. cetak 399–413: motivasi luas, pendekatan persegi panjang, tanda dan orientasi, konvensi notasi, jumlah dan contoh fungsi sederhana. Pembuktian Darboux di sini dibangun tanpa mengasumsikan luas sebagai fakta awal.
- R3 Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi diperluas 1998, Bab XVII–XIX, hlm. cetak 191–226: motivasi penjumlahan perubahan kecil dan interpretasi luas/akumulasi. Konvensi infinitesimal historis tidak digunakan sebagai definisi formal. Hubungan dengan antiturunan, kasus luas lebih lanjut, dan nilai rata-rata dibahas di unit berikutnya.

Naskah, contoh numerik, pembuktian pedagogis, latihan, dan evaluasi disusun ulang secara orisinal. Cakupan unit ini adalah CI09.01–CI09.08. CI09.09–CI09.16 tetap menjadi materi lanjutan, termasuk order integral, nilai mutlak, produk, ekuivalensi Darboux dan Riemann, pangkat umum, nilai rata-rata, Cauchy–Schwarz, luas bersilang, estimasi, serta evaluasi menyeluruh. Hubungan formal integral dengan turunan baru masuk CI10.
