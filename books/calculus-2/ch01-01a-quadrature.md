# Bab 1.1 A — Kuadratur numerik: dari taksiran menuju jaminan galat

Integral tertentu sudah dipelajari dalam Kalkulus I. Sekarang kita menghadapi masalah yang berbeda: bagaimana menghitung nilainya apabila antiturunannya tidak diketahui, atau apabila kita hanya memiliki tabel pengukuran?

Kita tidak mengganti definisi integral. Kita membangun suatu bilangan yang mendekati integral, kemudian menyelidiki seberapa jauh bilangan tersebut boleh meleset.

**Prasyarat.** Jumlah Riemann, kontinuitas pada selang tertutup, Teorema Dasar Kalkulus, Teorema Rolle dan teorema nilai rata-rata, turunan sampai orde empat, serta polinom dan interpolasi dasar dari Precalculus.

**Rujukan bab.** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 3, hlm. 73–102; khususnya hlm. 74–83 untuk lima metode, 83–89 untuk jumlah hingga, 89–102 untuk perbandingan integral bertanda dan antiturunan. R4, Michael Spivak, *Calculus*, Bab 19, hlm. 399–401, soal 47–49, untuk galat trapesium, interpolasi, dan Simpson. Semua contoh, latihan, dan derivasi di bawah disusun sendiri.

## CII01.01 — Taksiran kiri, kanan dan titik tengah

### Dari kata ke konsep

*Quadrature* berasal dari kata Latin yang berhubungan dengan persegi. Dahulu, mengukur luas berarti mencari persegi yang luasnya sama dengan suatu bangun. Dalam analisis numerik, kuadratur adalah pendekatan untuk menghitung integral tertentu menggunakan sejumlah nilai fungsi.

*Galat* adalah selisih nilai sebenarnya dengan nilai pendekatan. Di bab ini kita menetapkan konvensi berikut.

```math
I=\int_a^b f(x)\,dx,\qquad E_Q=I-Q.
```

Galat bertanda $E_Q$ memberi arah kesalahan. Galat absolut $|E_Q|$ mengukur besarnya kesalahan tanpa memedulikan arahnya.

Ambil $a\lt b$, bilangan bulat positif $n$, lebar $h=(b-a)/n$, dan titik $x_i=a+ih$. Definisikan:

```math
L_n=h\sum_{i=0}^{n-1}f(x_i),
\qquad
R_n=h\sum_{i=1}^{n}f(x_i).
```

Kiri memakai titik awal setiap potongan, kanan memakai titik akhir. Huruf $L$ dan $R$ berasal dari *left* dan *right*.

Untuk titik tengah, gunakan $m_i=(x_{i-1}+x_i)/2$.

```math
M_n=h\sum_{i=1}^{n}f(m_i).
```

Ketiga formula menjumlahkan lebar kali tinggi. Tinggi negatif tetap memberikan kontribusi negatif. Ini integral bertanda, bukan luas geometris absolut.

### Contoh dari tabel

Untuk $f(x)=x^2+2x$ pada $[0,2]$, gunakan dua potongan. Lebar $h=1$. Nilai di titik $0,1,2$ adalah $0,3,8$. Di titik tengah $1/2,3/2$, nilainya $5/4,21/4$.

```math
L_2=3,\qquad R_2=11,\qquad M_2=\frac{13}{2}.
```

Nilai sebenarnya, yang dapat digunakan untuk memeriksa metode, ialah

```math
I=\left[\frac{x^3}{3}+x^2\right]_0^2=\frac{20}{3}.
```

Galat absolut titik tengah adalah $1/6$. Kiri dan kanan meleset lebih jauh. Namun contoh ini tidak membuktikan titik tengah selalu lebih baik.

### Mengapa ketiganya tetap menuju integral?

Jika $f$ kontinu pada $[a,b]$, ia kontinu seragam. Artinya, ketika dua titik cukup berdekatan, nilai fungsinya berbeda paling banyak sejumlah kecil yang berlaku seragam untuk seluruh selang.

Definisikan modulus kontinuitas

```math
\omega(h)=\sup\{|f(u)-f(v)|:u,v\in[a,b],\ |u-v|\le h\}.
```

Untuk pilihan titik sampel $\xi_i$ dalam setiap potongan, selisih integral dan taksiran pada potongan tersebut memenuhi

```math
\left|\int_{x_{i-1}}^{x_i}\big(f(x)-f(\xi_i)\big)\,dx\right|
\le h\omega(h).
```

Jumlahkan semua potongan. Kita memperoleh

```math
|I-Q_n|\le(b-a)\omega(h).
```

Karena $\omega(h)\to0$ ketika $h\to0$, metode kiri, kanan, dan tengah konvergen. Konvergensi tidak berarti galat harus turun pada setiap kenaikan $n$; pembagian yang tidak saling bersarang dapat memberikan hasil yang berosilasi.

Teorema ini juga berlaku bagi jumlah sampel dari fungsi terbatas yang Riemann-integrabel, dengan argumen celah jumlah atas-bawah yang telah dipelajari. Kontinuitas adalah hipotesis nyaman untuk batas seragam di atas, bukan syarat yang perlu.

### Jika laju perubahan terbatas

Andaikan $f$ dapat diturunkan dan $|f'(x)|\le K$. Teorema nilai rata-rata memberi $|f(x)-f(\xi)|\le K|x-\xi|$.

Pada sebuah potongan, jarak dari ujung kiri atau kanan memiliki integral $h^2/2$. Jarak dari titik tengah memiliki integral $h^2/4$. Maka

```math
|I-L_n|,\ |I-R_n|
\le \frac{K(b-a)^2}{2n},
\qquad
|I-M_n|\le\frac{K(b-a)^2}{4n}.
```

Ini batas orde $1/n$. Nanti kita memperoleh batas lebih baik bagi titik tengah jika turunan keduanya tersedia.

### Monoton dan tanda galat

Bila $f$ naik, $f(x_{i-1})\le f(x)\le f(x_i)$ pada setiap potongan. Setelah integrasi diperoleh $L_n\le I\le R_n$. Untuk fungsi turun, ketaksamaan berbalik.

Bahkan tanpa monotonicitas, selisih dua jumlah teleskopik:

```math
R_n-L_n=h\big(f(b)-f(a)\big).
```

Keduanya bisa sama walaupun keduanya salah. Contohnya $f(x)=x(1-x)$ pada $[0,1]$, $n=1$. Kiri dan kanan sama-sama nol, tetapi integralnya $1/6$.

### Dari jumlah hingga ke galat tepat

Perhatikan fungsi $x^2$ pada $[0,B]$, $B\gt 0$. Dengan $x_i=iB/n$,

```math
R_n=\frac{B^3}{n^3}\sum_{i=1}^n i^2.
```

Gunakan rumus jumlah kuadrat dari Basic Math, bukan sekadar mengganti jumlah dengan integral.

```math
R_n=\frac{B^3}{3}+\frac{B^3}{2n}+\frac{B^3}{6n^2}.
```

Ini memberikan integral dalam limit, sekaligus galat untuk setiap $n$. Untuk $B=4$, koefisiennya $64/3$, $32/n$, dan $32/(3n^2)$. Ekspansi di R6 hlm. 88–89 tidak konsisten dengan rumus jumlah kuadrat; hasil limit kebetulan tetap benar.

## CII01.02 — Trapesium komposit dan interpolasi linear

Trapesium berasal melalui bahasa Yunani dari kata yang berkaitan dengan meja; dalam geometri yang kita perlukan hanyalah dua sisi paralel. *Interpolasi* berasal dari istilah Latin yang berkaitan dengan memperbarui atau menyisipkan: kita membangun nilai di antara titik-titik yang diketahui.

Pada selang $[u,v]$, pilih garis $P$ melalui dua titik $(u,f(u))$ dan $(v,f(v))$.

```math
P(x)=\frac{v-x}{v-u}f(u)+\frac{x-u}{v-u}f(v).
```

Integralkan dua bobot linear tersebut. Keduanya mempunyai integral $(v-u)/2$.

```math
T_{[u,v]}=\frac{v-u}{2}[f(u)+f(v)].
```

Dengan demikian, trapesium adalah integral eksak garis interpolasi, bukan tebakan geometris semata. Untuk fungsi yang berubah tanda, rumus itu tetap berlaku secara aljabar.

### Gabungkan potongan

Untuk partisi seragam, titik interior dipakai dua kali. Titik pertama dan terakhir dipakai satu kali.

```math
T_n=h\left[\frac{f(a)+f(b)}2+
\sum_{i=1}^{n-1}f(x_i)\right]=\frac{L_n+R_n}{2}.
```

Untuk partisi tak seragam $a=x_0\lt x_1\lt \cdots\lt x_n=b$, lebar $h_i=x_i-x_{i-1}$ tidak boleh dipindah ke luar jumlah.

```math
T=\sum_{i=1}^n\frac{h_i}{2}
[f(x_{i-1})+f(x_i)].
```

Misalnya, pengukuran laju pada waktu $0,1,3$ detik menghasilkan $2,5,4$ meter per detik. Dengan interpolasi linear, perpindahan taksiran:

```math
T=\frac12(2+5)+\frac22(5+4)=\frac{25}{2}\ \mathrm m.
```

Ini eksak untuk laju linear pada masing-masing potongan. Tanpa informasi perubahan di antaranya, galat terhadap laju sebenarnya belum diketahui.

### Kurva cembung dan cek arah

Jika $f''\ge0$, grafik cembung berada di bawah tali busur. Maka trapesium memberi taksiran atas. Titik tengah memberi taksiran bawah karena

```math
f(m)\le \frac{f(m-s)+f(m+s)}2.
```

Integralkan terhadap $s$ dari nol sampai $h/2$. Hasilnya $M_n\le I\le T_n$. Fungsi cekung memenuhi arah terbalik. Ini bukan klaim bahwa $M_n$ pasti lebih dekat: besar galat masih perlu diperiksa.

### Memakai kembali sampel

Ketika setiap selang dibagi dua, nilai fungsi pada titik lama tidak perlu dihitung lagi. Titik baru persis titik tengah partisi lama:

```math
T_{2n}=\frac{T_n+M_n}{2}.
```

Rumus ini membedakan pengurangan jumlah evaluasi fungsi dari pengurangan galat. Pembuktian galat tetap dibutuhkan.

## CII01.03 — Aturan Simpson: integralkan parabola, bukan gambar

Aturan Simpson dinamai dari Thomas Simpson. Epistemologinya berasal dari interpolasi polinom: jika kita dapat mengganti bagian kecil kurva dengan polinom sederhana, kita dapat menghitung integral polinom itu dengan tepat.

Pilih satu panel $[m-h,m+h]$. Ganti koordinat menjadi $t=(x-m)/h$, sehingga tiga simpul menjadi $-1,0,1$. Tiga basis polinom Lagrange adalah

```math
\ell_-(t)=\frac{t(t-1)}2,\qquad
\ell_0(t)=1-t^2,\qquad
\ell_+(t)=\frac{t(t+1)}2.
```

Pada simpulnya masing-masing, basis bernilai satu dan pada dua simpul lain bernilai nol. Jadi parabola interpolasi adalah

```math
P(m+ht)=f(m-h)\ell_-(t)+f(m)\ell_0(t)+f(m+h)\ell_+(t).
```

Masing-masing integral basis dari $-1$ sampai $1$ adalah $1/3,4/3,1/3$. Ingat $dx=h\,dt$. Maka

```math
S_{\rm panel}=\frac h3[f(m-h)+4f(m)+f(m+h)].
```

Bobot 1, 4, 1 muncul dari integrasi polinom basis, bukan pola yang harus dihafal tanpa alasan.

### Komposit

Bagi selang menjadi $n$ subselang sama lebar, dengan $n$ **genap**. Satu panel memerlukan dua subselang. Jumlah panel adalah $n/2$.

```math
S_n=\frac h3\left[f(x_0)+
4\sum_{j=1}^{n/2}f(x_{2j-1})+
2\sum_{j=1}^{n/2-1}f(x_{2j})+f(x_n)\right].
```

Titik batas panel interior memperoleh bobot dua, sedangkan titik tengah panel memperoleh bobot empat. Simpson masih dapat digunakan pada panel yang lebarnya berbeda-beda, asalkan setiap panel sendiri terbelah dua sama panjang dan masing-masing diberi faktor lebarnya.

Tiga titik yang tidak berjarak sama memerlukan bobot interpolasi lain. Jangan paksa formula 1–4–1.

### Ketepatan polinom kubik

Kita membangun parabola, tetapi metode juga eksak bagi polinom derajat tiga! Untuk polinom kubik $q$, selisih $q-P$ mempunyai tiga akar pada simpul. Maka

```math
q(x)-P(x)=A(x-m+h)(x-m)(x-m-h).
```

Dalam koordinat $s=x-m$, ini adalah $A(s^3-h^2s)$, fungsi ganjil. Integralnya pada $[-h,h]$ nol. Jadi integral $q$ dan $P$ sama.

Contoh: $f(x)=2x^3-x+1$ pada $[0,2]$. Nilai tiga simpul $0,1,2$ adalah $1,2,15$. Simpson memberi $(1+8+15)/3=8$.

Antiturunan memberi $[x^4/2-x^2/2+x]_0^2=8$. Pemeriksaan ini menegaskan exactness, bukan hanya kemiripan angka.

### Hubungan empat metode

Pada satu panel lebar $2h$, trapesium kasar memakai kedua ujung, sedangkan titik tengah kasar memakai simpul tengah. Maka untuk seluruh selang:

```math
S_{2n}=\frac{T_n+2M_n}{3}
=\frac{4T_{2n}-T_n}{3}.
```

Hubungan itu memungkinkan pemakaian ulang sampel untuk partisi bersarang. Ia tidak menjamin Simpson selalu lebih baik pada data arbitrer.

## CII01.04 — Pembuktian batas galat

Di sini $f\in C^k[a,b]$ berarti turunan sampai orde $k$ kontinu pada selang tersebut, dengan pemahaman turunan satu sisi di ujung.

### Trapesium: sisa interpolasi linear

Andaikan $f\in C^2[u,v]$. Untuk $x$ di interior, ambil polinom linear $P$ melalui ujung, dan definisikan

```math
g(t)=f(t)-P(t)-C(t-u)(t-v),
\qquad
C=\frac{f(x)-P(x)}{(x-u)(x-v)}.
```

Fungsi $g$ mempunyai tiga akar berbeda $u,x,v$. Rolle dua kali memberi sebuah $\xi$ dengan $g''(\xi)=0$. Oleh sebab itu

```math
f(x)-P(x)=\frac{f''(\xi)}2(x-u)(x-v).
```

Sisa ini benar juga di ujung dalam arti kedua ruas nol. Dengan $\sup|f''|\le K_2$ dan $h=v-u$,

```math
\left|\int_u^v(f-P)\,dx\right|
\le \frac{K_2}{2}\int_0^h s(h-s)\,ds
=\frac{K_2h^3}{12}.
```

Untuk partisi seragam, jumlahkan $n$ batas:

```math
|I-T_n|\le\frac{K_2(b-a)^3}{12n^2}.
```

Pada partisi tak seragam, batasnya $\frac1{12}\sum_i K_{2,i}h_i^3$.

Karena faktor $(x-u)(x-v)$ nonpositif, kita juga dapat membatasi sisa di antara minimum dan maksimum turunan kedua pada seluruh selang. Kontinuitas $f''$ dan teorema nilai antara lalu memberi suatu $c$ dengan

```math
I-T_n=-\frac{(b-a)^3}{12n^2}f''(c).
```

Titik $c$ tidak diketahui. Bentuk ini bukan cara menemukan galat persis tanpa informasi tambahan, melainkan identitas keberadaan.

### Titik tengah: suku linear saling meniadakan

Andaikan kembali $f\in C^2$. Pada satu potongan $[m-h/2,m+h/2]$, Taylor dengan sisa orde dua memberi

```math
f(m+s)=f(m)+f'(m)s+r(s),
\qquad |r(s)|\le \frac{K_2s^2}2.
```

Integral $s$ pada selang simetris adalah nol. Maka batas galat panel titik tengah

```math
\frac{K_2}2\int_{-h/2}^{h/2}s^2\,ds
=\frac{K_2h^3}{24}.
```

Gabungkan seluruh potongan:

```math
|I-M_n|\le\frac{K_2(b-a)^3}{24n^2}.
```

Sama seperti trapesium, jika memakai minimum dan maksimum $f''$ pada argumen Taylor, terdapat $c$ dengan $I-M_n=(b-a)^3f''(c)/(24n^2)$. Tanda berlawanan dengan trapesium untuk fungsi cembung.

### Simpson: mengapa orde empat?

Gunakan satu panel $[u,v]$ dengan titik tengah $m$ dan lebar total $v-u=2h$. Parabola $P$ cocok dengan nilai di tiga simpul, tetapi belum tentu cocok dengan kemiringan di tengah.

Tambah polinom kubik yang nol pada ketiga simpul:

```math
Q(x)=P(x)+A(x-u)(x-m)(x-v).
```

Turunan suku tambahan pada $m$ ialah $-Ah^2$. Pilih $A=(P'(m)-f'(m))/h^2$ agar $Q'(m)=f'(m)$. Karena tambahan ganjil terhadap $m$, integral $Q$ tetap sama dengan Simpson.

Untuk $x$ berbeda dari ketiga simpul definisikan

```math
w(t)=(t-u)(t-m)^2(t-v),
\qquad
g(t)=f(t)-Q(t)-\frac{f(x)-Q(x)}{w(x)}w(t).
```

Fungsi $g$ bernilai nol di $u,m,v,x$ dan $g'(m)=0$. Hitung akar dengan pengulangan: titik $m$ memberi akar ganda. Aplikasi Rolle berturut-turut menghasilkan paling sedikit empat akar pada $g'$, tiga pada $g''$, dua pada $g'''$, dan satu pada $g^{(4)}$.

Karena $Q$ kubik dan $w$ monik derajat empat,

```math
f(x)-Q(x)=\frac{f^{(4)}(\xi)}{24}w(x).
```

Andaikan $|f^{(4)}|\le K_4$. Dalam koordinat $s=x-m$, $w(x)=s^2(s^2-h^2)\le0$. Integrasi menghasilkan

```math
\int_{-h}^{h}(h^2s^2-s^4)\,ds
=\frac{4h^5}{15}.
```

Jadi batas galat satu panel $K_4h^5/90$, setara $K_4(v-u)^5/2880$. Untuk $n$ subselang seragam, ada $n/2$ panel:

```math
|I-S_n|\le\frac{K_4(b-a)^5}{180n^4}.
```

Jika $f^{(4)}$ kontinu, argumen minimum–maksimum tanda sisa juga memberi

```math
I-S_n=-\frac{(b-a)^5}{180n^4}f^{(4)}(c),
\qquad a\lt c\lt b.
```

Inilah alasan Simpson berorde empat: bukan karena grafik parabola selalu lebih mirip, melainkan karena simetri menghapus kontribusi kubik, dan sisa orde empat dapat dikendalikan.

## CII01.05 — Memilih langkah dan membaca jaminan

### Dari toleransi menuju jumlah potongan

*Toleransi* berarti kadar kesalahan yang masih dapat diterima. Bila target galat absolut adalah $\varepsilon\gt 0$, pilih $n$ yang memenuhi batas teoritis.

```math
n_T\ge\sqrt{\frac{K_2(b-a)^3}{12\varepsilon}},
\qquad
n_M\ge\sqrt{\frac{K_2(b-a)^3}{24\varepsilon}}.
```

```math
n_S\ge\sqrt[4]{\frac{K_4(b-a)^5}{180\varepsilon}}.
```

Bulatkan ke atas, minimum satu bagi trapesium/titik tengah, minimum dua dan genap bagi Simpson. Jika ingin galat **ketat** lebih kecil daripada target, pilih bilangan yang membuat ketaksamaan ketat.

Misalkan kita hendak mengintegralkan $\cos x$ pada $[0,2]$ dengan galat paling banyak $10^{-4}$. Kedua batas turunan dapat dipilih satu.

- Trapesium: $n\ge\sqrt{8/0.0012}$, jadi $n=82$ cukup.
- Titik tengah: $n\ge\sqrt{8/0.0024}$, jadi $n=58$ cukup.
- Simpson: $n\ge(32/0.018)^{1/4}$, jadi $n=8$ cukup.

Ini batas yang cukup, bukan bukti bahwa setiap jumlah lebih kecil pasti gagal.

### Exactness, galat aktual, dan galat pembulatan

Ketepatan polinom berarti hasil integral benar dalam aritmetika eksak untuk kelas fungsi tertentu. Trapesium dan titik tengah eksak hingga derajat satu, Simpson hingga derajat tiga. Beberapa fungsi nonpolinom juga dapat kebetulan diintegralkan secara tepat.

Galat aktual mungkin jauh lebih kecil daripada batas. Ketika menggunakan angka desimal, ada galat pembulatan tambahan. Jika setiap sampel salah paling banyak $\delta$, bobot kuadratur nonnegatif dan jumlahnya $b-a$; galat karena sampel paling banyak $(b-a)\delta$. Pembulatan perhitungan akhir harus dihitung terpisah.

R6 hlm. 81–83 memberi motivasi Simpson, tetapi perlu koreksi: indeks bobot komposit harus berurutan; nilai $1/3.5=2/7$ bukan $0.290$; memakai $h/3$ eksak dan semua sampel eksak pada contoh $\int_1^5 dx/x$ dengan delapan subselang menghasilkan kira-kira $1.61084656$, yang membulat ke $1.611$, bukan $1.609$. Nilai benar $\ln5\approx1.60943791$. Perbedaan masih ada tanpa pembulatan.

### Pembagian lebih halus bukan bukti jaminan

Untuk fungsi yang mulus, jika galat utama benar-benar sebanding dengan $h^p$, mengurangi $h$ menjadi separuh menghasilkan galat kira-kira $1/2^p$ semula. Namun batas orde $p$ sendiri tidak membuktikan rasio itu.

Sebagai pemeriksaan praktis, bandingkan dua hasil pembagian. Jika tersedia bukti ekspansi galat $Q_n=I+Ch^p+o(h^p)$, selisih dua taksiran memberi perkiraan galat halus:

```math
I-Q_{2n}\approx\frac{Q_{2n}-Q_n}{2^p-1}.
```

Ini estimator, bukan sertifikat untuk setiap fungsi. Sertifikat berasal dari hipotesis dan batas turunan, atau dari metode pembatas lain yang benar.

### Ketika hipotesis gagal

Fungsi $f(x)=|x|$ pada $[-1,1]$ kontinu tetapi tidak memiliki turunan pertama di nol. Simpson dengan $n=2$ menghasilkan $2/3$, padahal integralnya satu. Batas orde empat di atas tidak dapat dipakai.

Pecah selang tepat di nol. Pada setiap sisi fungsi linear, sehingga trapesium eksak. Strategi pemotongan perlu disesuaikan dengan keteraturan fungsi.

Untuk $f(x)=1/\sqrt{x}$ pada $(0,1]$, nilai ujung kiri tak terdefinisi dan fungsi tak terbatas. Integral tak wajar ini baru akan dipelajari kemudian. Jangan memakai Simpson dengan menaruh angka nol secara sewenang-wenang di ujung.

Terakhir, sejumlah sampel tidak dapat memberi jaminan bagi **semua** fungsi kontinu. Untuk simpul $t_1,\dots,t_k$, polinom

```math
p(x)=C\prod_{j=1}^k(x-t_j)^2
```

nol pada semua simpul, tetapi integralnya dapat dibuat sebesar apa pun dengan memilih $C\gt 0$. Informasi nilai sampel saja belum cukup. Hipotesis kelicinan dan batas turunan memberi pengetahuan tambahan yang membuat jaminan mungkin.

### Cek pemahaman singkat

Sebelum berlatih, jelaskan sendiri tiga perbedaan: integral bertanda vs luas geometris, nilai pendekatan vs batas galat, dan konvergensi vs exactness. Ketiganya sering tertukar dalam perhitungan numerik.

## Latihan bertahap

Kerjakan dengan pecahan eksak bila memungkinkan. Tulis simpul, lebar, dan satuan sebelum menjumlahkan. Untuk soal galat, gunakan konvensi $I-Q$.

### A. Persegi panjang (1–10)

1. Untuk $f(x)=3x-1$ pada $[0,2]$, $n=2$, hitung $L_2,R_2,M_2$.
2. Untuk $x^2$ pada $[0,2]$, $n=4$, hitung ketiga taksiran dan galat absolutnya.
3. Untuk $f(x)=4-x^2$ pada $[0,2]$, $n=2$, hitung taksiran kiri dan kanan; tentukan yang mengapit atas.
4. Jika $f(x)=7$ pada $[-2,3]$, hitung ketiga metode untuk $n=9$.
5. Buktikan rumus $R_n-L_n$ dari suku ujung.
6. Hitung $L_1,R_1$ untuk $f(x)=1-x^2$ pada $[-1,1]$. Mengapa kesamaan keduanya tidak cukup?
7. Untuk integral $x^2$ pada $[0,3]$, tulis $R_n$ sebagai fungsi $n$ menggunakan rumus jumlah kuadrat.
8. Andaikan $|f'|\le3$ pada $[0,4]$. Berapa batas galat $L_{12}$, $M_{12}$ dengan turunan pertama?
9. Fungsi kontinu memenuhi $\omega(h)\le2\sqrt h$. Beri batas umum galat sampel pada $[0,9]$ dengan $n=36$.
10. Bila kecepatan $v(t)=-2$ m/s selama tiga detik, apa integral perpindahan dan jarak tempuh?

### B. Trapesium (11–20)

11. Hitung $T_4$ bagi $x^2$ di $[0,2]$.
12. Hitung $T_2$ bagi $4-x^2$ di $[0,2]$; arah galat?
13. Data $(0,2),(2,3),(5,1)$: tentukan integral interpolasi linear.
14. Temukan garis interpolasi nilai $f(1)=3$, $f(4)=-3$, dan integralnya.
15. Jika $L_n=8$, $R_n=12$, berapa $T_n$? Apakah pasti $I=10$?
16. Jika $T_4=7$, $M_4=6$, tentukan $T_8$.
17. Buktikan $T_n=I$ bagi fungsi afin.
18. Jelaskan mengapa $M_n\le I\le T_n$ untuk $f(x)=e^x$.
19. Untuk $f(x)=-x^2$ di $[0,2]$ dengan $n=2$, urutkan $M_2,I,T_2$.
20. Dua potongan mempunyai lebar $1,2$, batas $|f''|$ berturut-turut $2,3$. Beri batas galat trapesium tak seragam.

### C. Simpson (21–30)

21. Hitung $S_4$ untuk $x^3$ di $[0,2]$.
22. Hitung $S_4$ untuk $x^4$ di $[0,2]$ dan galat bertandanya.
23. Hitung $S_2$ untuk $x^4$ pada $[-1,1]$.
24. Diberi nilai $1,3,2,4,5$ pada $x=0,1,2,3,4$. Tentukan $S_4$.
25. Tuliskan semua bobot untuk $S_6$.
26. Apakah $S_5$ dengan pola bobot standar boleh dipakai? Jelaskan.
27. Integrasikan $\ell_0(t)=1-t^2$ pada $[-1,1]$; hubungkan dengan bobot tengah Simpson.
28. Mengapa kubik dengan akar pada tiga simpul Simpson mempunyai integral nol pada panel simetris?
29. Jika $T_3=6$, $T_6=5$, tentukan $S_6$.
30. Dua panel $[0,2]$ dan $[2,6]$ mempunyai sampel berurutan $f(0)=2,f(1)=1,f(2)=4,f(4)=3,f(6)=5$. Hitung Simpson per panel dan jumlahkan.

### D. Galat dan pembuktian (31–40)

31. Hitung $\int_0^h s(h-s)\,ds$.
32. Untuk $f=x^2$ pada $[0,3]$ dan $n=3$, tentukan galat trapesium dengan identitas turunan kedua.
33. Untuk kasus sama, tentukan galat titik tengah.
34. Untuk $f=x^4$ di $[0,2]$, $n=4$, gunakan identitas galat Simpson. Cocokkan nomor 22.
35. Hitung galat Simpson untuk polinom kubik pada selang manapun. Mengapa?
36. Andaikan $-3\le f''\le-1$ di selang panjang dua. Beri interval untuk $I-T_2$.
37. Mengapa pembuktian trapesium dengan Rolle memerlukan dua turunan?
38. Untuk panel pusat $m=0$, $h=2$, hitung $\int_{-2}^2(4s^2-s^4)\,ds$.
39. Pada konstruksi Hermite Simpson, $P'(m)=3$, $f'(m)=-1$, $h=2$. Tentukan $A$ dan verifikasi turunan $Q$.
40. Jika semua subselang tak seragam memiliki lebar maksimal $d$ dan $|f''|\le K$, buktikan $|I-T|\le K(b-a)d^2/12$.

### E. Toleransi dan batas pengetahuan (41–50)

41. Pada selang panjang tiga, $K_2=2$ dan target $0.01$, pilih $n$ trapesium yang cukup.
42. Untuk data sama, pilih $n$ titik tengah yang cukup.
43. Pada selang panjang dua, $K_4=24$ dan target $0.001$, pilih $n$ Simpson genap yang cukup.
44. Jika $K_4=0$ pada selang dan $f\in C^4$, apa konsekuensi untuk Simpson?
45. Fungsi $f(x)=|x|$ di $[-2,2]$. Hitung $S_2$ dan bandingkan dengan nilai benar.
46. Pecah kasus nomor 45 di nol dan gunakan trapesium pada masing-masing sisi. Hitung.
47. Semua sampel pada $[1,6]$ dibulatkan dengan galat maksimal $0.002$. Berapa batas galat tambahan akibat sampel?
48. Estimasi orde dua menghasilkan $Q_n=3.1,Q_{2n}=3.04$; dengan asumsi ekspansi galat berorde dua, perkirakan $I$.
49. Buat fungsi kontinu taknegatif pada $[0,1]$ yang nol pada $0,1/2,1$ tetapi integral positif.
50. Apakah dua pembagian berurutan yang kebetulan memberi hasil sama membuktikan hasil eksak? Beri alasan.

## Solusi latihan

1. $h=1$; nilai simpul $-1,2,5$. Kiri $1$, kanan $7$, tengah $4$. Integral benar $4$.
2. $h=1/2$. Kiri $7/4$, kanan $15/4$, tengah $21/8$. Integral $8/3$. Galat absolut berturut-turut $11/12,13/12,1/24$.
3. Nilai simpul $4,3,0$; $L_2=7,R_2=3$. Fungsi turun, kiri batas atas, kanan batas bawah.
4. Lebar $5/9$ dan semua tinggi tujuh. Setiap metode memberi $35$.
5. Kurangi jumlah dengan indeks interior $1,\ldots,n-1$ yang sama. Tinggal $hf(b)-hf(a)$.
6. Kedua nilai nol karena kedua ujung bernilai nol. Integral $[x-x^3/3]_{-1}^1=4/3$.
7. Gunakan $B=3$ dalam rumus jumlah kuadrat. $R_n=9+27/(2n)+9/(2n^2)$.
8. $3(4)^2/(2\cdot12)=2$ bagi kiri; tengah $1$.
9. $h=1/4$, $\omega(h)\le1$, maka batas galat sembilan. Batas kasar tetap sah.
10. Perpindahan $-6$ m; jarak tempuh $\int_0^3|v|dt=6$ m.
11. $T_4=(7/4+15/4)/2=11/4$.
12. $T_2=(7+3)/2=5$; $I=16/3$, jadi galat $1/3$ dan taksiran bawah, sesuai cekung.
13. Luas bertanda potongan $2(2+3)/2=5$ dan $3(3+1)/2=6$. Jumlah $11$.
14. Kemiringan $(-3-3)/(4-1)=-2$; $P(x)=5-2x$. Integral $3(3-3)/2=0$.
15. $T_n=10$. Tidak pasti sama dengan integral; ini rata-rata dua taksiran.
16. $T_8=(7+6)/2=13/2$.
17. Garis interpolasi berimpit dengan fungsi afin pada setiap potongan. Setiap galat lokal nol.
18. Turunan kedua $e^x\gt 0$; grafik di bawah tali busur, dan rata-rata pasangan nilai simetris paling sedikit nilai tengah. Integrasi memberi urutan.
19. $M_2=-5/2$, $I=-8/3$, $T_2=-3$. Urutan $T_2\lt I\lt M_2$.
20. $(2\cdot1^3+3\cdot2^3)/12=13/6$.
21. Sampel $0,1/8,1,27/8,8$. Bobot $1,4,2,4,1$, faktor $1/6$. Hasil $4$, tepat.
22. Sampel $0,1/16,1,81/16,16$. Hasil $77/12$. Integral $32/5$, selisih $32/5-77/12=-1/60$.
23. Sampel $1,0,1$, faktor $1/3$, jadi $2/3$. Integral $2/5$.
24. $S_4=(1+12+4+16+5)/3=38/3$.
25. $1,4,2,4,2,4,1$. Empat melekat pada indeks ganjil; dua pada indeks interior genap.
26. Tidak. Lima subselang tidak bisa dipasangkan menjadi panel dua subselang tanpa sisa.
27. $[t-t^3/3]_{-1}^1=4/3$, sehingga bobot tengah pada panel adalah $4h/3$.
28. Ketiga akar $m-h,m,m+h$ membuat polinom berbentuk $A(s^3-h^2s)$, $s=x-m$. Karena ganjil, integral simetris nol.
29. $(4T_6-T_3)/3=(20-6)/3=14/3$.
30. Panel pertama $(2+4+4)/3=10/3$. Panel kedua $2(4+12+5)/3=14$. Jumlah $52/3$.
31. $[hs^2/2-s^3/3]_0^h=h^3/6$.
32. $I-T_3=-27(2)/(12\cdot9)=-1/2$. Jadi trapesium terlalu tinggi $1/2$.
33. $I-M_3=27(2)/(24\cdot9)=1/4$. Titik tengah terlalu rendah $1/4$.
34. $I-S_4=-2^5(24)/(180\cdot4^4)=-1/60$, cocok dengan hitungan langsung.
35. Nol; baik dari simetri sisa kubik maupun $f^{(4)}=0$.
36. Faktor $-(2^3)/(12\cdot2^2)=-1/6$. Karena $f''(c)$ di antara $-3$ dan $-1$, galat di antara $1/6$ dan $1/2$.
37. Tiga akar pada fungsi bantu memberi dua akar turunan pertama, lalu satu akar turunan kedua. Tanpa keteraturan ini, sisa yang memuat $f''$ tidak terjamin.
38. $4h^5/15$ dengan $h=2$, yaitu $128/15$.
39. $A=(3-(-1))/4=1$. Turunan tambahan $-Ah^2=-4$; $Q'(m)=3-4=-1$.
40. Dari batas per potongan, $\sum_i h_i^3\le d^2\sum_i h_i=d^2(b-a)$. Kalikan $K/12$.
41. $n^2\ge 54/0.12=450$; $\sqrt{450}\approx21.22$, jadi $22$.
42. $n^2\ge54/0.24=225$, jadi $15$ cukup untuk galat paling banyak $0.01$. Untuk target ketat pilih $16$.
43. $n^4\ge24\cdot32/0.18=4266.67$. Karena $8^4=4096$ kurang, pilih $10$ genap.
44. Turunan keempat nol menyebabkan $f$ polinom derajat paling tinggi tiga, menurut integrasi berulang. Simpson eksak.
45. $h=2$; $S_2=2(2+0+2)/3=8/3$. Integral dua segitiga adalah $4$.
46. Masing-masing trapesium $2(2+0)/2=2$ dan $2(0+2)/2=2$; jumlah empat.
47. $(6-1)0.002=0.01$, sebelum galat pembulatan operasi lainnya.
48. Dengan $p=2$, $I\approx Q_{2n}+(Q_{2n}-Q_n)/3=3.04-0.02=3.02$. Belum merupakan sertifikat.
49. Ambil $p(x)=x^2(x-1/2)^2(x-1)^2$. Polinom nonnegatif, positif pada sebagian interior, sehingga integral positif.
50. Tidak. Ambil produk kuadrat akar di gabungan semua simpul dua pembagian. Kedua taksiran nol, integral positif.

## Evaluasi mandiri

1. Pada $[1,3]$, $f(x)=x^2$, $n=2$. Hitung $L,R,M,T,S$, integral, dan seluruh galat bertanda.
2. Beri bukti dari teorema nilai rata-rata bahwa galat sampel ujung pada $[a,b]$ tidak melebihi $K(b-a)^2/(2n)$ ketika $|f'|\le K$.
3. Untuk data laju $f(0)=-2,f(1)=3,f(4)=5$, gunakan trapesium. Apakah hasilnya pasti jarak total?
4. Buktikan bobot Simpson 1–4–1 lewat integrasi tepat terhadap basis $1,t,t^2$ pada $[-1,1]$.
5. Buktikan $S_{2n}=(4T_{2n}-T_n)/3$.
6. Untuk $f=x^4$ pada $[-1,1]$, tentukan $n$ Simpson yang menjamin galat paling banyak $10^{-3}$. Gunakan identitas galat untuk memeriksa.
7. Jika $f''$ berada antara 2 dan 6 pada selang panjang 3, $n=3$, beri interval galat trapesium dan titik tengah.
8. Di $[0,2]$ diketahui $f(x)=|x-1|$. Bandingkan $S_2$ dengan dua trapesium dan jelaskan kegagalan hipotesis.
9. Beri contoh fungsi kontinu nonpolinom yang diintegralkan eksak dengan semua aturan seragam di selang simetris. Buktikan untuk titik tengah, trapesium, Simpson; apakah kiri dan kanan terpisah juga selalu eksak?
10. Diberi enam sampel fungsi kontinu dan tidak ada batas turunan. Buktikan tidak ada batas galat universal hingga yang ditentukan hanya dari keenam sampel tersebut.

## Solusi evaluasi

1. $h=1$; simpul $1,2,3$, tinggi $1,4,9$; titik tengah tinggi $9/4,25/4$. Maka $L=5,R=13,M=17/2,T=9,S=26/3$. Integral $26/3$. Galat berurutan $11/3,-13/3,1/6,-1/3,0$.
2. Pada interval lokal panjang $h$, $|f(x)-f(x_{i-1})|\le K(x-x_{i-1})$. Integral ruas kanan $Kh^2/2$. Jumlahkan $n$ kali; untuk ujung kanan gunakan $K(x_i-x)$.
3. $T=1(-2+3)/2+3(3+5)/2=25/2$. Ini taksiran perpindahan bertanda, bukan jarak total. Bahkan jika interpolasi linear eksak, ada kontribusi negatif pada bagian awal.
4. Anggap bobot $u,v,w$ untuk simpul $-1,0,1$. Exactness untuk $1,t,t^2$ memberi $u+v+w=2$, $-u+w=0$, $u+w=2/3$. Solusi $u=w=1/3$, $v=4/3$. Perubahan variabel memberi faktor $h$.
5. Karena $T_{2n}=(T_n+M_n)/2$ dan $S_{2n}=(T_n+2M_n)/3$, substitusi $M_n=2T_{2n}-T_n$ menghasilkan identitas.
6. $K_4=24$, panjang dua. Perlu $n^4\ge24\cdot32/(180\cdot0.001)=4266.67$. Pilih $n=10$. Galat aktual $-24\cdot32/(180\cdot10^4)=-0.000426666\ldots$, memenuhi target. $n=8$ gagal karena besar galat $1/960\approx0.00104167$.
7. Trapesium $I-T_n=-(27/(12\cdot9))f''(c)=-f''(c)/4$; interval $[-3/2,-1/2]$. Titik tengah $I-M_n=f''(d)/8$; interval $[1/4,3/4]$.
8. $S_2=(1+4(0)+1)/3=2/3$. Integral benar satu; dua trapesium masing-masing $1/2$. Fungsi tidak dapat diturunkan di $1$, sehingga teorema Simpson orde empat tidak berlaku.
9. Misalnya $\sin x$ pada $[-1,1]$, integral nol karena ganjil. Pada simpul simetris dengan bobot sama, pasangan membatalkan; simpul tengah jika ada bernilai nol. Ini berlaku bagi titik tengah, trapesium, Simpson. Kiri dan kanan terpisah tidak simetris: dengan $n=1$, kiri $-2\sin1$ dan kanan $2\sin1$.
10. Pilih suatu fungsi kontinu yang cocok dengan enam sampel (misalnya interpolasi linear melalui simpul). Tambah $C\prod_{j=1}^6(x-t_j)^2$. Nilai sampel tetap sama; integral tambahan positif dan tumbuh tanpa batas ketika $C\to\infty$ pada selang yang panjangnya positif. Pendekatan apa pun yang hanya memakai keenam nilai tetap sama, jadi galat tidak dapat dibatasi universal.

## Ringkasan dan audit belajar

- Kuadratur memakai sampel; integral adalah limit atau nilai eksak yang hendak ditaksir.
- Kontinuitas cukup untuk konvergensi. Monoton membantu menentukan arah galat kiri/kanan. Kelengkungan mengapit integral dengan titik tengah dan trapesium.
- Trapesium mengintegralkan garis, Simpson mengintegralkan parabola panel simetris dan juga eksak untuk kubik.
- Galat trapesium dan titik tengah terkendali oleh turunan kedua; Simpson oleh turunan keempat. Jumlah panel, partisi, dan hipotesis harus dicek.
- Selisih antarhasil bukan jaminan tanpa informasi tambahan. Toleransi teoritis dan pembulatan merupakan dua masalah yang berbeda.

**Catatan sumber dan batas cakupan.** R6 hlm. 83–102 juga mengulang jumlah Riemann, FTC, integral bertanda, dan antiturunan; materi tersebut sudah dibuktikan dalam Kalkulus I dan di sini dipakai, bukan dihitung lagi sebagai bab baru. R4 soal 47–49 memberi dasar galat dengan interpolasi dan Rolle, termasuk interpolasi kubik Hermite yang mempertahankan bobot Simpson. Metode titik tengah orde dua, partisi tak seragam, analisis pembulatan, dan contoh ketidakmungkinan sertifikat dari sampel terbatas merupakan pengayaan asli. Integral tak wajar belum dikerjakan dalam bab ini.
