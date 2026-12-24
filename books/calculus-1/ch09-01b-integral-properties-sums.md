# Bab 9.1 B — Sifat integral tertentu dan jumlah Riemann

Bagian sebelumnya mendefinisikan integral tertentu melalui jumlah bawah dan jumlah atas Darboux. Sekarang kita akan membuktikan aturan yang membuat definisi itu berguna, menghubungkannya dengan jumlah Riemann, dan menghitung beberapa integral langsung **tanpa** memakai antiturunan atau Teorema Fundamental Kalkulus.

Kita selalu bekerja pada selang tertutup terbatas $[a,b]$ dengan $a\lt b$ kecuali disebut lain. Notasi $\int_a^b f$ berarti integral tertentu, bukan keluarga antiturunan.

## 9.1 B.1 — Urutan, batas dan operasi fungsi

### Mengingat kriteria Darboux

Untuk partisi $P=\{a=t_0\lt t_1\lt \cdots\lt t_n=b\}$, tulis $I_i=[t_{i-1},t_i]$, $\Delta_i=t_i-t_{i-1}$, $m_i=\inf_{I_i} f$ dan $M_i=\sup_{I_i} f$.

Fungsi terbatas $f$ integrabel Darboux jika dan hanya jika untuk setiap $\varepsilon\gt 0$ ada sebuah partisi $P$ sehingga

```math
U(f,P)-L(f,P)=\sum_{i=1}^n(M_i-m_i)\Delta_i\lt \varepsilon.
```

Selisih $M_i-m_i$ disebut osilasi fungsi pada $I_i$. Istilah osilasi berasal dari Latin *oscillare*, berayun. Di sini osilasi adalah ukuran variasi nilai maksimum yang mungkin, bukan pernyataan bahwa fungsi berayun sebagai gelombang.

Jika sebuah partisi disempurnakan dengan titik tambahan, jumlah bawah tidak menurun dan jumlah atas tidak meningkat. Dua partisi dapat disempurnakan bersama dengan mengambil gabungan titik keduanya, sehingga beberapa kriteria dapat dipenuhi sekaligus.

Kita memakai linearitas integral tertentu, aditivitas pada interval bersebelahan, dan kriteria integrabilitas yang telah dibuktikan di bagian sebelumnya.

### Urutan integral

Jika $f,g$ integrabel dan $f(x)\le g(x)$ pada semua $x\in[a,b]$, maka

```math
\int_a^b f(x)\,dx\le\int_a^b g(x)\,dx.
```

Untuk setiap subinterval, $\inf f\le\inf g$ karena ketaksamaan nilai fungsi berlaku di semua titik. Maka $L(f,P)\le L(g,P)$ untuk setiap $P$. Supremum jumlah bawah fungsi pertama tidak lebih besar daripada supremum jumlah bawah fungsi kedua. Selesai.

Secara khusus jika $f(x)\ge0$ di seluruh selang, maka $\int_a^b f\ge0$.

Namun tanda ketat pada satu titik belum cukup untuk integral positif. Fungsi $f$ yang bernilai 8 pada $x=1/2$ dan nol di titik lain pada $[0,1]$ integrabel dengan integral nol. Partisi dapat mengisolasi titik khusus dalam dua subinterval yang jumlah lebarnya sangat kecil; jumlah atas menjadi sekecil yang diinginkan, jumlah bawah selalu nol.

Jika $f$ integrabel, tidak negatif, dan kontinu pada suatu titik dengan $f(c)\gt 0$, integral pasti positif. Kontinuitas memberi suatu selang berpanjang positif yang berada di domain dan memiliki $f(x)\ge f(c)/2\gt 0$. Integral pada selang kecil itu paling sedikit setengah nilai $f(c)$ kali panjang selang; integral pada sisa domain tidak negatif.

Fungsi yang positif pada **setiap** titik dan integrabel juga harus memiliki integral positif. Salah satu alasan adalah bahwa fungsi integrabel memiliki setidaknya satu titik kontinuitas di interior; fakta tersebut dipelajari melalui osilasi dan selang bersarang di bagian sebelumnya. Jika diperlukan, gunakan konstruksi selang dengan osilasi menuju nol: pada setiap selang interior pembatas, pilih partisi dengan jumlah celah Darboux kurang dari panjang selang dikali toleransi. Setidaknya satu subinterval memiliki osilasi kurang dari toleransi. Pilih selang tertutup positif panjang di dalam subinterval itu, berjarak dari ujung-ujung selang sebelumnya, dan teruskan dengan toleransi menuju nol. Titik bersama dari teorema selang bersarang berada di interior setiap selang; seluruh nilai fungsi di selang kecil itu berbeda sangat sedikit, membuktikan kontinuitas di titik bersama. Terapkan argumen sebelumnya.

Jadi jika dua fungsi integrabel memenuhi $f(x)\lt g(x)$ di semua titik, maka integralkan selisih $g-f\gt 0$ untuk memperoleh pertidaksamaan ketat pada integral. Ini berbeda dari limit fungsi, di mana pertidaksamaan ketat bisa menjadi kesamaan.

### Batas integral menggunakan nilai terkecil dan terbesar

Jika $m\le f(x)\le M$, urutan integral dan integral konstanta memberi

```math
m(b-a)\le\int_a^b f(x)\,dx\le M(b-a).
```

Karena fungsi hanya diasumsikan terbatas dan integrabel, $m,M$ boleh merupakan infimum/supremum yang tidak tercapai. Kita juga boleh memilih batas yang lebih longgar dan tetap memperoleh pertidaksamaan yang sah.

Contoh: pada $[1,3]$, $1/(1+x)$ berada di antara $1/4$ dan $1/2$. Maka integralnya antara $1/2$ dan 1. Kita memperoleh batas sebelum mengetahui formula untuk nilai integral itu.

### Nilai mutlak integrabel

Jika $f$ integrabel, maka $|f|$ juga integrabel. Untuk membuktikannya tanpa mengasumsikan teorema komposisi, gunakan ketaksamaan segitiga terbalik:

```math
\bigl||f(x)|-|f(y)|\bigr|\le|f(x)-f(y)|.
```

Pada setiap subinterval, osilasi $|f|$ tidak melebihi osilasi $f$. Memang untuk sembarang $x,y$ di interval tersebut, selisih nilai mutlak dibatasi oleh $M_i-m_i$. Ambil supremum selisih nilai pada ruas kiri untuk memperoleh batas osilasi, meskipun tidak ada titik yang mencapai supremum.

Dengan demikian

```math
U(|f|,P)-L(|f|,P)\le U(f,P)-L(f,P).
```

Kriteria Darboux menjamin integrabilitas $|f|$. Karena $-|f|\le f\le|f|$, urutan integral memberi

```math
-\int_a^b|f|\le\int_a^b f\le\int_a^b|f|,
\qquad
\left|\int_a^b f\right|\le\int_a^b|f|.
```

Pertidaksamaan ini penting: integral mengizinkan pembatalan antara bagian positif dan negatif, sedangkan integral nilai mutlak tidak.

Nilai mutlak yang integrabel tidak memastikan fungsi asal integrabel. Misalnya $f(x)=1$ untuk rasional dan $-1$ untuk irasional pada $[0,1]$ tidak integrabel karena semua subinterval nontrivial memiliki osilasi 2. Tetapi $|f|=1$ integrabel.

### Maksimum, minimum dan bagian positif/negatif

Identitas titik demi titik:

```math
\max(f,g)=\frac{f+g+|f-g|}{2},\qquad
\min(f,g)=\frac{f+g-|f-g|}{2}.
```

Dari linearitas integrabilitas dan hasil nilai mutlak, kedua fungsi ini integrabel jika $f,g$ integrabel.

Definisikan bagian positif $f_+=\max(f,0)$ dan bagian negatif **tak negatif** $f_-=\max(-f,0)$. Konvensi ini memberi

```math
f=f_+-f_-,\qquad |f|=f_++f_-.
```

Sebagian buku, termasuk soal 36 Spivak, memakai bagian negatif bertanda $\min(f,0)=-f_-$. Jika memakai konvensi negatif bertanda, dekomposisi $f$ adalah jumlah bagian positif dan bagian negatif; jangan mencampur kedua rumus.

Fungsi $f$ integrabel tepat ketika kedua bagian positif dan negatifnya integrabel: arah maju hasil maksimum, arah balik hasil selisih.

### Integrabilitas hasil kali

Misalkan $f$ dan $g$ integrabel pada selang yang sama. Karena keduanya terbatas, ambil konstanta $A,B\ge0$ dengan $|f|\le A$, $|g|\le B$. Untuk $x,y$ pada satu subinterval,

```math
\begin{aligned}
|f(x)g(x)-f(y)g(y)|
&\le |f(x)|\,|g(x)-g(y)|\\
&\quad+|g(y)|\,|f(x)-f(y)|\\
&\le A\,\omega_i(g)+B\,\omega_i(f),
\end{aligned}
```

dengan $\omega_i(f)$ dan $\omega_i(g)$ osilasi pada subinterval ke-$i$. Jadi osilasi hasil kali tidak melebihi ruas kanan. Kalikan panjang subinterval lalu jumlahkan:

```math
U(fg,P)-L(fg,P)
\le A[U(g,P)-L(g,P)]+B[U(f,P)-L(f,P)].
```

Untuk epsilon positif, pilih partisi yang membuat celah $g$ kurang dari $\varepsilon/[2(A+1)]$, dan partisi lain agar celah $f$ kurang dari $\varepsilon/[2(B+1)]$. Gunakan penyempurnaan bersama. Ruas kanan kurang dari epsilon, maka $fg$ integrabel.

Tidak perlu $f,g$ nonnegatif. Bukti osilasi juga menunjukkan bagaimana menentukan toleransi yang memadai. Tetapi integrabilitas hasil kali **bukan** pernyataan bahwa integral hasil kali sama dengan hasil kali integral. Contoh pada $[0,1]$, $\int x\cdot x=1/3$ sedangkan $(\int x)^2=1/4$ (nilai pangkat dasar dibuktikan pada bagian C.3).

Untuk tambahan, jika $g$ integrabel dan $|g|\ge m\gt 0$ pada selang, osilasi $1/g$ paling besar $\omega_i(g)/m^2$, karena selisih kebalikannya dibatasi $|g(x)-g(y)|/m^2$. Maka $1/g$ integrabel dan $f/g$ integrabel jika $f$ juga integrabel. Jangan memakai argumen ini ketika penyebut mendekati nol tanpa batas bawah positif.

### Komposisi: syarat cukup dan kegagalan

Jika $f$ integrabel dan $\varphi$ kontinu pada suatu selang tertutup yang memuat semua nilai $f$, maka $\varphi\circ f$ integrabel.

Bukti: fungsi luar $\varphi$ kontinu seragam dan terbatas pada selang nilai; pilih $B$ dengan $|\varphi|\le B$. Untuk target $\varepsilon\gt 0$ dan panjang selang $d=b-a$, kontinuitas seragam memberi $\eta\gt 0$ sehingga jarak masukan kurang dari $\eta$ menjamin galat keluaran kurang dari $\varepsilon/(2d)$.

Pilih partisi $P$ dengan celah Darboux $f$ kurang dari $\varepsilon\eta/[4(B+1)]$. Pisahkan subinterval dengan osilasi $f$ kurang dari $\eta$ (baik) dan yang osilasinya sedikitnya $\eta$ (buruk). Jumlah panjang subinterval buruk paling besar celah Darboux $f$ dibagi $\eta$; pada subinterval buruk osilasi komposisi paling besar $2B$. Pada subinterval baik osilasi komposisi paling besar $\varepsilon/(2d)$ (supremum boleh sama dengan batas). Maka celah Darboux komposisi kurang dari epsilon. Ini membuktikan integrabilitas.

Namun dua fungsi integrabel saja belum cukup. Definisikan fungsi Thomae $t(x)=1/q$ jika $x=p/q$ dalam bentuk paling sederhana dengan $q\gt 0$, dan nol jika $x$ irasional, pada $[0,1]$. Fungsi ini integrabel dengan integral nol karena hanya sejumlah hingga bilangan rasional pada $[0,1]$ dengan penyebut $\le Q$; mereka dapat diisolasi pada selang dengan jumlah panjang sekecil yang diinginkan, sementara semua nilai lain $\le1/Q$. Jumlah bawah selalu nol karena irasional rapat.

Ambil $g(u)=0$ untuk $u=0$ dan $g(u)=1$ untuk $u\gt 0$ pada $[0,1]$. Fungsi $g$ integrabel (hanya diskontinu di ujung). Komposisi $g(t(x))$ adalah 1 pada rasional dan nol pada irasional, sehingga tidak integrabel Darboux. Syarat kontinuitas fungsi luar tidak boleh diganti sekadar integrabilitas.

**Rujukan:** R4, Bab 13 hlm. 265–271, soal 13 hlm. 274, soal 30–38 hlm. 279–281. Contoh komposisi dan bukti osilasi merupakan pengembangan orisinal dari kriteria Darboux.

## 9.1 B.2 — Jumlah Riemann dan ukuran jaring

### Partisi bertanda

Nama *Riemann* merujuk kepada Bernhard Riemann. Sebuah partisi bertanda (*tagged partition*) terdiri dari partisi $P$ bersama satu titik $\xi_i\in[t_{i-1},t_i]$ untuk setiap subinterval. Titik ini disebut tanda atau titik sampel; tidak wajib menjadi titik tengah.

Jumlah Riemann adalah

```math
R(f,P,\xi)=\sum_{i=1}^n f(\xi_i)\Delta_i.
```

Secara langsung $m_i\le f(\xi_i)\le M_i$, sehingga

```math
L(f,P)\le R(f,P,\xi)\le U(f,P).
```

Ukuran jaring (*mesh*, jalinan) adalah $\|P\|=\max_i\Delta_i$. Yang dikendalikan adalah lebar subinterval terbesar, bukan hanya jumlah subinterval. Menambahkan 1.000 titik dekat ujung kiri tidak otomatis membuat bagian kanan menjadi sempit.

Jika $f$ integrabel Darboux dengan nilai $I$, kita akan membuktikan:

```math
\forall\varepsilon\gt 0\ \exists\delta\gt 0:
\quad \|P\|\lt \delta
\Longrightarrow
|R(f,P,\xi)-I|\lt \varepsilon
```

untuk **setiap** partisi bertanda tersebut. Delta tidak boleh tergantung pada pilihan titik sampel. Inilah arti rigor dari limit jumlah Riemann ketika jaring menuju nol.

### Dari Darboux ke Riemann

Ambil $|f(x)|\le B$ dengan $B\gt 0$; bila fungsi nol identik, bukti langsung. Pilih partisi tetap $P_*$ dengan $K$ subinterval dan celah Darboux kurang dari $\varepsilon/2$.

Sekarang pertimbangkan partisi sembarang $P$ dengan $\|P\|\lt \delta$. Subintervalnya terbagi menjadi:

- Subinterval baik: seluruhnya berada di dalam satu subinterval $P_*$.
- Subinterval buruk: memuat secara ketat di interior setidaknya satu titik batas internal dari $P_*$.

Subinterval baik menyumbang celah Darboux paling besar $U(f,P_*)-L(f,P_*)$. Alasannya, osilasi pada subinterval kecil tidak melebihi osilasi pada subinterval induk, dan penjumlahan panjang subinterval baik di dalam satu induk tidak melebihi panjang induk.

Subinterval buruk paling banyak $K-1$. Untuk setiap subinterval buruk, pilih salah satu titik batas internal yang berada ketat di dalamnya. Dua subinterval berbeda tidak dapat menerima titik batas internal yang sama karena interior mereka lepas. Pada setiap subinterval buruk, osilasi fungsi paling besar $2B$ dan panjang kurang dari delta.

Dengan demikian

```math
U(f,P)-L(f,P)
\lt \frac{\varepsilon}{2}+2B(K-1)\delta.
```

Pilih $\delta=\varepsilon/(4BK)$. Celah tersebut kurang dari epsilon. Integral $I$ dan jumlah Riemann sama-sama berada di antara jumlah bawah dan atas; selisih keduanya kurang dari epsilon. Selesai.

Partisi $P$ tidak harus menyempurnakan partisi $P_*$. Di sinilah estimasi subinterval buruk penting; tanpa itu, bukti tidak menangani partisi arbitrer.

### Arah balik: dari Riemann ke Darboux

Misalkan $f$ terbatas pada $[a,b]$ dan untuk suatu bilangan real $I$ setiap jumlah Riemann memenuhi sifat batas epsilon–delta di atas.

Pilih epsilon positif. Dari sifat itu, ambil delta agar setiap jumlah pada jaring kurang dari delta menyimpang dari $I$ kurang dari $\varepsilon/4$. Pilih satu partisi $P$ dengan jaring tersebut (misalnya partisi seragam yang cukup halus).

Supremum $M_i$ dan infimum $m_i$ belum tentu tercapai. Namun untuk $\eta=\varepsilon/[4(b-a)]\gt 0$, definisi supremum/infimum menjamin titik sampel $\xi_i^+$ dan $\xi_i^-$ pada subinterval sehingga

```math
M_i-\eta\lt f(\xi_i^+)\le M_i,\qquad
m_i\le f(\xi_i^-)\lt m_i+\eta.
```

Maka $U(f,P)-R(f,P,\xi^+)\lt \eta(b-a)=\varepsilon/4$ dan $R(f,P,\xi^-)-L(f,P)\lt \varepsilon/4$.

Karena kedua jumlah Riemann menyimpang dari $I$ kurang dari $\varepsilon/4$, selisih mereka kurang dari $\varepsilon/2$. Jumlahkan tiga batas:

```math
U(f,P)-L(f,P)\lt \varepsilon.
```

Kriteria Darboux memberi integrabilitas. Nilai integral Darboux sama dengan $I$: untuk partisi yang cukup halus, teorema arah pertama memastikan jumlah Riemann mendekati nilai Darboux, sedangkan asumsi memastikan mendekati $I$; ketunggalan limit memaksa keduanya sama.

Dengan demikian kedua definisi ekuivalen untuk fungsi terbatas. Asumsi keterbatasan adalah bagian dari pembahasan integral Riemann biasa; integral tak wajar tidak dibuktikan di sini.

### Mengapa satu pilihan tanda tidak cukup?

Untuk fungsi $d(x)=1$ jika rasional dan nol jika irasional pada $[0,1]$, setiap subinterval memuat titik rasional dan irasional. Pilih semua tanda rasional: setiap jumlah Riemann bernilai 1. Jika pilih semua irasional: setiap jumlah bernilai nol. Ini berlaku meskipun jaring sekecil apa pun.

Karena dua keluarga jumlah menuju nilai berbeda, fungsi tidak integrabel. Satu urutan pilihan tanda yang tampak konvergen tidak membuktikan integrabilitas.

### Perkiraan dengan beberapa tanda berbeda

Jika $f,g$ kontinu pada $[a,b]$, dan $\xi_i,\eta_i$ dua pilihan tanda pada subinterval yang sama, maka

```math
\sum_i f(\xi_i)g(\eta_i)\Delta_i
```

mendekati $\int_a^b fg$ ketika jaring menuju nol, meskipun itu bukan jumlah Riemann biasa dari $fg$. Buktinya: bandingkan dengan $\sum_i f(\xi_i)g(\xi_i)\Delta_i$. Jika $|f|\le A$, selisih mutlak paling besar $A\sum_i|g(\eta_i)-g(\xi_i)|\Delta_i$. Kontinuitas seragam $g$ menjadikan tiap galat sekecil yang diinginkan apabila jaring kecil. Total panjang $b-a$ tetap. Jumlah Riemann $fg$ menuju integral karena produk kontinu (atau integrabel melalui teorema produk). Maka jumlah bertanda berbeda mempunyai limit sama.

Jika $f,g$ nonnegatif kontinu, jumlah $\sum_i\sqrt{f(\xi_i)+g(\eta_i)}\Delta_i$ juga menuju $\int_a^b\sqrt{f+g}$: bandingkan dengan tanda bersama dan gunakan ketaksamaan $\left|\sqrt u-\sqrt v\right|\le\sqrt{|u-v|}$ untuk $u,v\ge0$. Kontinuitas seragam $g$ kembali mengendalikan selisih.

Keluarga argumen ini kelak digunakan untuk panjang kurva parametrik. Panjang kurva dan luas polar lengkap merupakan materi Kalkulus II; kita belum mengklaim rumus tersebut di sini.

**Rujukan:** R4, Bab 13 Lampiran hlm. 282–284 (teorema jaring, soal 1–2 dan 5); R7, VIII §1 hlm. 399–413 (aproksimasi akumulasi dan partisi sebagai fondasi integral).

## 9.1 B.3 — Menghitung integral tanpa antiturunan

### Integral konstanta dan fungsi linear

Untuk $f(x)=c$ konstan, setiap jumlah bawah dan atas sama dengan $c(b-a)$. Jadi integralnya $c(b-a)$.

Untuk $f(x)=x$ pada $[0,b]$, $b\gt 0$, bagi interval menjadi $n$ bagian sama panjang $\Delta=b/n$. Fungsi meningkat, sehingga tinggi bawah adalah $(i-1)b/n$ dan tinggi atas $ib/n$. Maka

```math
\begin{aligned}
L_n&=\frac{b^2}{n^2}\sum_{i=0}^{n-1}i
=\frac{b^2(n-1)}{2n},\\
U_n&=\frac{b^2}{n^2}\sum_{i=1}^{n}i
=\frac{b^2(n+1)}{2n}.
\end{aligned}
```

Keduanya menuju $b^2/2$, sehingga teorema apit untuk jumlah Darboux memberi $\int_0^b x\,dx=b^2/2$. Karena fungsi kontinu, kita sudah tahu integral ada; atau limit celah kedua jumlah sendiri membuktikan integrabilitas.

Contoh pada $[0,4]$, $\int_0^4(3x+2)\,dx=3\cdot8+2\cdot4=32$ dari linearitas dan hasil integral konstanta. Ini belum menggunakan Teorema Fundamental Kalkulus.

### Pangkat dua, tiga, empat

Untuk $x^2$ pada $[0,b]$, gunakan formula jumlah kuadrat dari Precalculus:

```math
\sum_{i=1}^n i^2=\frac{n(n+1)(2n+1)}6.
```

Jumlah atas:

```math
U_n=\frac{b^3}{n^3}\frac{n(n+1)(2n+1)}6
\longrightarrow\frac{b^3}{3}.
```

Pada fungsi meningkat, selisih jumlah atas/bawah untuk partisi seragam selalu $(b/n)(f(b)-f(0))$. Di sini nilainya $b^3/n$ yang menuju nol. Jadi jumlah bawah memiliki limit sama dan integral $b^3/3$.

Untuk $x^3$, jumlah pangkat tiga ialah $[n(n+1)/2]^2$. Maka jumlah atas $b^4/n^4$ dikali formula tersebut, menuju $b^4/4$. Selisih Darboux $b^4/n$.

Untuk $x^4$, jumlah pangkat empat ialah $n(n+1)(2n+1)(3n^2+3n-1)/30$. Kalikan $b^5/n^5$; suku utama $6n^5/30$ memberikan limit $b^5/5$. Selisih Darboux $b^5/n$.

Kita dapat membuktikan formula pangkat umum tanpa harus menghafal semua rumus jumlah. Untuk bilangan bulat $p\ge1$, gunakan pengembangan binomial dan teleskop:

```math
(i+1)^{p+1}-i^{p+1}
=(p+1)i^p+\sum_{k=0}^{p-1}\binom{p+1}{k}i^k.
```

Jumlahkan untuk $i=0,\ldots,n-1$, lalu bagi dengan $n^{p+1}$. Ruas kiri 1. Suku orde rendah masing-masing $\sum_{i=0}^{n-1}i^k/n^{p+1}\le n^{k+1}/n^{p+1}\to0$. Untuk $k=0$ jumlahnya $n$, sesuai batas.

Jadi

```math
\lim_{n\to\infty}\frac1{n^{p+1}}\sum_{i=0}^{n-1}i^p
=\frac1{p+1}.
```

Jumlah dengan indeks $1,\ldots,n$ berbeda hanya $n^p$, yang setelah dibagi $n^{p+1}$ memberi $1/n\to0$. Maka jumlah bawah dan atas untuk pangkat bulat positif menuju nilai yang sama, menghasilkan

```math
\int_0^b x^p\,dx=\frac{b^{p+1}}{p+1}\qquad(p\ge0\text{ bulat}).
```

Kasus $p=0$ adalah konstanta 1, dikerjakan tersendiri sehingga tidak perlu mengartikan $0^0$.

### Geser, skala, dan refleksi partisi

Untuk fungsi integrabel $f$ pada $[a,b]$ dan konstanta $c$, geser partisi ke titik $t_i+c$. Lebar subinterval tidak berubah dan himpunan nilai $f(u-c)$ pada subinterval yang digeser sama dengan himpunan nilai fungsi awal. Maka

```math
\int_{a+c}^{b+c} f(u-c)\,du=\int_a^b f(x)\,dx.
```

Untuk $\lambda\gt 0$, skala partisi menjadi $\lambda t_i$. Lebar berubah faktor $\lambda$ dan supremum/infimum $f$ pada interval skala sama dengan fungsi $f(\lambda x)$ pada interval semula. Maka

```math
\int_{\lambda a}^{\lambda b} f(u)\,du
=\lambda\int_a^b f(\lambda x)\,dx
```

apabila $f$ integrabel pada interval skala (integrabilitas fungsi yang diubah mengikuti transformasi partisi dan kriteria Darboux, dan arah balik sama).

Untuk refleksi, balik urutan titik $t_i$ setelah menggantinya dengan $-t_i$. Lebar tetap. Maka $\int_{-b}^{-a} f(-x)\,dx=\int_a^b f(u)\,du$. Ini memungkinkan rumus pangkat bulat pada interval negatif atau interval yang melintasi nol melalui refleksi dan aditivitas: untuk pangkat bulat $p$, $(-x)^p=(-1)^px^p$, dan integral berorientasi memenuhi rumus

```math
\int_a^b x^p\,dx=\frac{b^{p+1}-a^{p+1}}{p+1}
```

untuk setiap $a\lt b$ real dan $p\ge0$ bulat.

Transformasi ini adalah bentuk khusus substitusi yang dibuktikan melalui partisi, bukan penerapan rumus substitusi dari Teorema Fundamental yang belum kita buktikan.

### Partisi geometri untuk pangkat rasional

Sekarang ambil $0\lt a\lt b$, $p$ rasional, dan $c=b/a\gt 1$. Pilih partisi geometri dengan rasio tetap $r=c^{1/n}\gt 1$:

```math
t_i=a r^i,\quad i=0,\ldots,n,\qquad
\Delta_i=a r^{i-1}(r-1).
```

Karena $r^n=c$, titik awal dan akhirnya benar. Jaring partisi paling besar $b(1-1/r)$ dan menuju nol karena $r\to1$. Jadi kedua pilihan ujung akan mendekati integral untuk fungsi kontinu $x^p$ di selang positif.

Jumlah ujung kiri:

```math
R_L=a^{p+1}(r-1)\sum_{i=0}^{n-1}r^{(p+1)i}.
```

Untuk $p\ne -1$, jumlah geometri memberi

```math
\begin{aligned}
R_L
&=a^{p+1}(r-1)\frac{r^{n(p+1)}-1}{r^{p+1}-1}\\
&=(b^{p+1}-a^{p+1})\frac{r-1}{r^{p+1}-1}.
\end{aligned}
```

Ketika $r\downarrow1$, hasil bagi $(r^{p+1}-1)/(r-1)$ menuju $p+1$ (aturan turunan pangkat di 1 yang telah kita buktikan sebelumnya, tanpa integral). Karena $p+1\ne0$, maka

```math
R_L\longrightarrow\frac{b^{p+1}-a^{p+1}}{p+1}.
```

Jumlah ujung kanan adalah $R_R=r^p R_L$ dan mempunyai limit yang sama. Untuk $p\gt 0$, fungsi meningkat sehingga kiri bawah, kanan atas; untuk $p\lt 0$, urutannya dibalik; untuk $p=0$ keduanya sama. Dengan demikian rumus integral pangkat berlaku pada selang positif untuk setiap pangkat rasional selain −1.

Rumus dasar akar pada $[0,b]$: jika $p\gt 0$, $x^p$ kontinu sampai nol. Dari aditivitas integral, selisih integral $[0,b]$ dan $[a,b]$ adalah integral kecil $[0,a]$ yang dibatasi $a^{p+1}\to0$. Maka $\int_0^b x^p\,dx=b^{p+1}/(p+1)$. Untuk $p\lt 0$, fungsi tidak terbatas di nol; kita tidak boleh menggunakan integral Riemann biasa pada $[0,b]$. Integral tak wajar menyusul Kalkulus II, walaupun rumus numerik memiliki limit hingga untuk beberapa nilai $p$.

### Cara aljabar lain menangani rasio pangkat

Untuk $p+1=m/k$ dengan $m\ne0$ bilangan bulat dan $k\gt 0$ bulat, ambil $u=r^{1/k}$ sehingga $u\to1$. Maka

```math
\frac{r^{p+1}-1}{r-1}
=\frac{(u^m-1)/(u-1)}{(u^k-1)/(u-1)}.
```

Untuk pangkat bulat positif, hasil bagi selisih di atas adalah jumlah geometri hingga menuju pangkatnya. Untuk $m\lt 0$, tulis $(u^m-1)/(u-1)=-(u^{-m}-1)/[(u-1)u^{-m}]$, yang menuju $m$. Maka limit rasio adalah $m/k=p+1$. Jadi perhitungan partisi geometri juga bisa dilakukan tanpa aturan turunan pangkat, mengikuti strategi aljabar Courant–Robbins.

### Alternatif simetri untuk pangkat bulat

Tuliskan $c_n=\int_0^1 x^n\,dx$ untuk $n\ge0$ bulat. Skala partisi memastikan $\int_0^q x^n\,dx=c_nq^{n+1}$ bila $q\gt 0$.

Untuk $q\gt 0$, geser integral $\int_0^{2q}x^n\,dx$ menjadi $\int_{-q}^q(x+q)^n\,dx$. Ekspansi binomial, linearitas, dan simetri memastikan integral setiap pangkat ganjil pada selang simetris nol, sedangkan integral pangkat genap $k$ adalah $2c_kq^{k+1}$. Maka

```math
2^n c_n=\sum_{\substack{0\le k\le n\\k\ \mathrm{genap}}}\binom nk c_k.
```

Untuk $n\ge1$, jika $n$ genap, pindahkan suku $c_n$ di ruas kanan; koefisien kiri sekarang $2^n-1\ne0$. Jika $n$ ganjil, semua $k\lt n$ sehingga $c_n$ juga ditentukan oleh nilai sebelumnya. Karena $c_0=1$, rumus ini menentukan seluruh urutan secara unik.

Nilai $c_k=1/(k+1)$ memenuhi relasi: $\binom nk/(k+1)=\binom{n+1}{k+1}/(n+1)$, dan jumlah koefisien binomial dengan indeks ganjil pada baris $n+1$ adalah $2^n$ (dari ekspansi $(1+1)^{n+1}$ dan $(1-1)^{n+1}$). Jadi ruas kanan adalah $2^n/(n+1)$. Ketunggalan rekursi memberi $c_n=1/(n+1)$. Rute ini merupakan variasi historis Cavalieri yang disarankan pada soal 18 Spivak.

### Sinus dan kosinus melalui jumlah teleskop

Kita dapat secara langsung memperoleh dua integral trig dasar tanpa FTC. Misalkan $\Delta=b/n$ untuk $b\gt 0$, dan gunakan ujung kanan $j\Delta$. Identitas selisih sudut dari Precalculus memberi

```math
2\sin(j\Delta)\sin(\Delta/2)
=\cos((j-\tfrac12)\Delta)-\cos((j+\tfrac12)\Delta).
```

Jumlahkan untuk $j=1,\ldots,n$. Semua suku tengah saling membatalkan. Untuk $n$ cukup besar, $\sin(\Delta/2)\ne0$. Maka

```math
\Delta\sum_{j=1}^n\sin(j\Delta)=
\frac{\Delta}{2\sin(\Delta/2)}
\left[\cos(\Delta/2)-\cos(b+\Delta/2)\right].
```

Faktor depan menuju 1 karena $\sin z/z\to1$ (radian), sedangkan dalam kurung menuju $1-\cos b$. Karena jaring menuju nol dan sinus kontinu, integralnya $\int_0^b\sin x\,dx=1-\cos b$.

Untuk kosinus, gunakan $2\cos(j\Delta)\sin(\Delta/2)=\sin((j+\tfrac12)\Delta)-\sin((j-\tfrac12)\Delta)$. Penjumlahan teleskop menghasilkan $\Delta/[2\sin(\Delta/2)]$ dikali $\sin(b+\Delta/2)-\sin(\Delta/2)$, limitnya $\sin b$. Maka $\int_0^b\cos x\,dx=\sin b$.

Contoh dari jumlah khusus: di Precalculus kita mempelajari limit barisan. Dengan integral yang baru dibuktikan, kita dapat menghitung

```math
\lim_{n\to\infty}\frac1{n^3}\sum_{k=1}^n k^2
=\lim_{n\to\infty}\frac1n\sum_{k=1}^n (k/n)^2
=\int_0^1 x^2\,dx=\frac13.
```

Serupa, $\sum_{k=1}^n 1/(2n+k)$ merupakan jumlah Riemann dari $1/(2+x)$ pada $[0,1]$, sehingga limitnya $\ln(3/2)$. Bentuk ini memakai hasil partisi geometri dan transformasi geser, bukan antiturunan umum.

### Kasus khusus pangkat −1 dan relasi logaritma

Untuk $p=-1$, rumus jumlah geometri di atas akan membagi nol. Hitung langsung:

```math
R_L=n(r-1),\qquad
R_R=n(1-r^{-1}).
```

Tuliskan $r=\exp(\ln(c)/n)$. Karena $\lim_{z\to0}(\exp z-1)/z=1$ dari turunan eksponensial yang sudah diperoleh pada Bab 6, $n(r-1)\to\ln c$. Jumlah kanan memiliki limit sama karena $R_R=R_L/r$ dan $r\to1$. Jadi

```math
\int_a^b\frac1x\,dx=\ln(b/a),\qquad 0\lt a\lt b.
```

Pembuktian melalui partisi skala juga memberi sifat aditif untuk fungsi integral $J(z)=\int_1^z(1/x)\,dx$ pada positif: jika $a,b\gt 1$, selisih $J(ab)-J(b)=\int_b^{ab}(1/x)\,dx=\int_1^a(1/u)\,du=J(a)$. Ini menjelaskan struktur logaritmik. Jangan memakai hasil integral sebagai premis apabila sebelumnya logaritma didefinisikan lewat integral yang sama dan turunan eksponensial dibuktikan dari FTC; pada jalur buku ini kita menggunakan turunan eksponen/log dari definisi Bab 6.

### Contoh perhitungan dasar

Hitung integral $\int_1^4(2\sqrt{x}-3/x^2+5)\,dx$. Dari hasil partisi geometri dan linearitas,

```math
\begin{aligned}
\int_1^4 2\sqrt{x}\,dx&=\frac43(4^{3/2}-1)=\frac{28}3,\\
\int_1^4 -3x^{-2}\,dx&=3(1/4-1)=-\frac94,\\
\int_1^4 5\,dx&=15.
\end{aligned}
```

Jumlahnya $28/3-9/4+15=265/12$.

Kita tidak menuliskan simbol antiturunan $+C$ karena setiap nilai di atas adalah bilangan dari integral tertentu berdasarkan definisi partisi. Hubungan dengan antiturunan akan dibuktikan dalam Bab 10 dan memberikan metode jauh lebih luas.

**Rujukan:** R4, Bab 13 hlm. 261–265, soal 1–4 hlm. 272, soal 14–18 hlm. 274–275; R7, VIII §1 hlm. 399–413 (jumlah pangkat, akumulasi dan perhitungan integral khusus). Kasus pangkat rasional dan −1 diturunkan dengan partisi geometri, menggunakan turunan yang telah dipelajari.


## Latihan bertingkat


### A — Urutan dan operasi fungsi

1. Jika $f,g$ integrabel dan $f\le g$ di seluruh $[a,b]$, buktikan urutan integral dari jumlah bawah.
2. Dalam $[2,7]$, fungsi $h$ integrabel dengan $-3\le h\le4$. Beri batas integral.
3. Beri kontra-contoh pernyataan fungsi integrabel yang nonnegatif dan positif pada satu titik pasti integral positif.
4. Jika $f$ integrabel nonnegatif dan kontinu di $c$ dengan $f(c)=6$, mengapa integral positif?
5. Buktikan jika $f$ integrabel, $|f|$ integrabel.
6. Jika $-2\le f\le4$ dan $\int_0^2 |f|=6$, berapa batas simetris untuk integral $f$?
7. Ekspresikan $\max(f,g)$ melalui nilai mutlak dan deduksi integrabilitas.
8. Dengan konvensi bagian negatif tak negatif, tulis $f$ dan $|f|$ melalui $f_+,f_-$.
9. Jika $|f|\le3$, $|g|\le7$, dan celah Darboux keduanya pada satu partisi berturut-turut 0.02 dan 0.04, beri batas celah hasil kali.
10. Buktikan jika $|g|\ge2$ dan $g$ integrabel, fungsi $1/g$ integrabel.
11. Beri contoh $f,g$ integrabel tetapi $g\circ f$ tidak integrabel.

### B — Jumlah Riemann dan jaring

12. Untuk partisi $\{0,0.1,0.6,1\}$, hitung mesh.
13. Beri contoh partisi 5 subinterval pada $[0,1]$ yang mesh-nya lebih dari 0.9.
14. Hitung jumlah Riemann $f(x)=2x$ pada $P=\{0,1,3\}$ dengan sampel 0.5 dan 2.
15. Hitung $L,U$ pada partisi soal sebelumnya dan batas galat jumlah Riemann.
16. Dalam bukti jaring, bila $P_*$ mempunyai 8 subinterval, berapa subinterval buruk paling banyak?
17. Jika $B=5$, $K=10$, dan celah $P_*$ kurang dari 0.02, pilih mesh agar celah total kurang dari 0.04.
18. Mengapa bukti balik Riemann ke Darboux memakai tanda yang mendekati supremum/infimum, bukan menganggap mencapai nilai itu?
19. Mengapa dua pilihan tanda untuk indikator rasional membuktikan ketidakberadaan integral?

### C — Integral langsung dan partisi geometri

20. Hitung integral konstanta −5 dari 2 ke 6 melalui jumlah Riemann.
21. Cari jumlah atas dan bawah $x$ pada $[0,6]$ dengan $n=3$ bagian seragam.
22. Hitung $\int_0^3 x^2\,dx$ dan celah partisi seragam $n$.
23. Hitung $\int_{-2}^3x^3\,dx$ dengan refleksi dan aditivitas.
24. Hitung $\int_{-1}^2(4x^2-3x+2)\,dx$ memakai linearitas dan integral pangkat.
25. Gunakan skala partisi untuk menghubungkan $\int_0^6 f(u)\,du$ dengan selang $[0,2]$.
26. Cari titik partisi geometri empat subinterval pada $[1,16]$.
27. Hitung $\int_1^9 x^{-1/2}\,dx$ dari rumus pangkat positif domain.
28. Hitung $\int_2^5 x^{-2}\,dx$.
29. Hitung $\int_1^3 dx/x$ dan jelaskan kenapa rumus pangkat tidak langsung.
30. Hitung $\lim_{n\to\infty}\frac1{n^5}\sum_{j=1}^nj^4$ dan identifikasi fungsi Riemann.
31. Hitung $\lim_{n\to\infty}\sum_{j=1}^n \frac{1}{n+j}$.
32. Hitung $\int_0^{\pi/2}\sin x\,dx$ dari rumus teleskop trig.
33. Hitung $\int_0^{\pi}\cos x\,dx$ dan interpretasi tanda.
34. Jika $c_n=\int_0^1x^n\,dx$, gunakan relasi Cavalieri untuk $n=3$ dan $c_0=1,c_2=1/3$.
35. Buktikan jika $f,g$ kontinu, jumlah $\sum f(\xi_i)g(\eta_i)\Delta_i$ mendekati integral produk ketika mesh kecil.

## Kunci dan pembahasan

1. Untuk setiap partisi dan subinterval, $\inf f\le\inf g$, sehingga $L(f,P)\le L(g,P)$. Ambil supremum semua partisi.

2. Panjang 5, sehingga $-15\le\int_2^7 h\le20$.

3. Fungsi 1 pada satu titik dan nol di semua titik lain. Jumlah bawah nol; jumlah atas dapat dibuat kecil dengan mengisolasi titik tersebut. Integral nol.

4. Kontinuitas menjamin selang berpanjang positif (relatif domain) dengan $f\ge3$; integral pada selang itu positif dan sisa nonnegatif.

5. Ketaksamaan segitiga terbalik memastikan osilasi $|f|$ pada setiap subinterval tidak melebihi osilasi $f$. Celah Darboux pertama dibatasi celah kedua, yang dapat dibuat kecil.

6. $-6\le\int_0^2 f\le6$ dari nilai mutlak integral. Batas tambahan dari urutan fungsi sebenarnya memberi $-4\le\int f\le6$ ketika keduanya digabungkan.

7. $\max(f,g)=(f+g+|f-g|)/2$. Linearitas dan integrabilitas nilai mutlak cukup.

8. $f=f_+-f_-$, $|f|=f_++f_-$. Jika menggunakan min bertanda, tanda berubah; jangan campur konvensi.

9. $3(0.04)+7(0.02)=0.26$.

10. Osilasi kebalikan paling besar osilasi $g$ dibagi 4, karena selisih mutlak kebalikan $=|g(x)-g(y)|/|g(x)g(y)|$. Terapkan kriteria Darboux.

11. $f$ fungsi Thomae pada $[0,1]$ dan $g(u)=1$ jika $u\gt 0$, $g(0)=0$. Komposisi indikator rasional, semua selang memiliki osilasi 1.

12. Lebar 0.1, 0.5, 0.4; mesh 0.5.

13. Gunakan titik $0,0.01,0.02,0.03,0.04,1$. Lebar terakhir 0.96 meskipun lima bagian.

14. Nilai sampel 1 dan 4; lebar 1 dan 2. Jumlah $1\cdot1+4\cdot2=9$.

15. Fungsi meningkat; $L=0\cdot1+2\cdot2=4$, $U=2\cdot1+6\cdot2=14$. Galat maksimum dari jaminan umum 10. Integral tepat 9, kebetulan sama dengan jumlah tadi.

16. 7, karena masing-masing memuat secara ketat sebuah titik batas internal berbeda dari $P_*$.

17. Suku buruk $\le2B(K-1)\delta=90\delta$. Ambil $\delta=0.02/90=1/4500$ dengan mesh ketat lebih kecil.

18. Fungsi terbatas belum tentu mencapai ekstrem pada setiap subinterval; definisi supremum dan infimum hanya menjamin nilai fungsi dapat didekati sedekat yang diinginkan.

19. Untuk tanda rasional jumlah selalu panjang selang, untuk irasional selalu nol. Keduanya dapat dibuat dengan mesh menuju nol, sehingga nilai limit bersama tidak mungkin.

20. Setiap jumlah sama dengan $-5(6-2)=-20$.

21. Lebar 2: $L=2(0+2+4)=12$, $U=2(2+4+6)=24$. Integral tepat 18.

22. Integral 9; celah monoton $3^3/n=27/n$.

23. Integral kiri $-2^4/4=-4$, kanan $3^4/4=81/4$. Hasil $65/4$.

24. $4(8-(-1))/3-3(4-1)/2+2(3)=12-9/2+6=27/2$.

25. Dengan $\lambda=3$, hasil $3\int_0^2 f(3x)\,dx$.

26. Rasio $16^{1/4}=2$, titik $1,2,4,8,16$.

27. $[9^{1/2}-1^{1/2}]/(1/2)=2(3-1)=4$.

28. $[5^{-1}-2^{-1}]/(-1)=1/2-1/5=3/10$.

29. $\ln 3$, dari partisi geometri kasus eksponen −1; rumus pangkat akan membagi oleh $p+1=0$.

30. Jumlah $\frac1n\sum(j/n)^4$, integral $x^4$ pada $[0,1]$; limit $1/5$.

31. Tuliskan $(1/n)\sum_{j=1}^n1/(1+j/n)$, jumlah Riemann dari $1/(1+x)$ pada $[0,1]$. Integral $\ln2$.

32. $1-\cos(\pi/2)=1$.

33. $\sin\pi=0$. Area positif pada $[0,\pi/2]$ dan negatif pada $[\pi/2,\pi]$ saling membatalkan.

34. $8c_3=c_0+3c_2=1+1=2$, maka $c_3=1/4$.

35. Bandingkan dengan jumlah Riemann produk memakai $\xi_i$ bersama. Galat dibatasi oleh batas mutlak $f$ dikali osilasi lokal $g$ dan panjang total. Kontinuitas seragam membuat galat menuju nol; jumlah produk bersama sendiri menuju integral.


## Catatan sumber

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 13 hlm. 253–284, khususnya sifat urutan dan operasi hlm. 265–281, perhitungan langsung hlm. 261–265 dan soal 1–4, 14–18 hlm. 272, 274–275; Lampiran hlm. 282–284 untuk jumlah Riemann dan mesh. Semua nomor adalah halaman cetak.
- R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, VIII §1 hlm. 399–413, terutama definisi jumlah umum hlm. 401–406, pangkat via partisi geometri hlm. 409–411, serta aturan pergeseran/linearitas hlm. 411–413.
- Contoh dan latihan ditulis baru. Perhitungan di bagian C tidak memakai FTC. Aplikasi rata-rata, ketaksamaan Cauchy–Schwarz, area dan evaluasi integratif menyusul bagian D.
