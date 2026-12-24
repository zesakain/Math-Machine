# Bab 6.1 B — Bobot monoton, kernel pemusat, dan fungsi Gamma

Pada bagian A, kita telah melihat bahwa integral tak wajar harus didefinisikan melalui limit yang benar. Sekarang kita menggunakan prinsip tersebut pada beberapa teorema dan integral yang memiliki peran lebih luas.

Kita tidak akan hanya belajar menghitung. Kita akan mempelajari alasan mengapa suatu limit boleh diambil, bagaimana sebuah bobot membuat kontribusi tertentu dominan, dan bagaimana integral dapat mendefinisikan fungsi baru.

## Teorema nilai rata-rata kedua dan penjumlahan Abel (CII06.05)

Kata **bobot** berarti faktor yang mengubah kontribusi masing-masing bagian integral. Jika kita mengintegralkan $f(x)\phi(x)$, maka $\phi(x)$ memberi bobot kepada $f(x)$.

Kita sudah mempelajari Teorema Nilai Rata-rata untuk Integral. Bentuk pertama umumnya menggunakan fungsi kontinu yang dikalikan bobot nonnegatif. Bentuk kedua memakai hipotesis yang berbeda: bobotnya monoton.

Misalkan $f$ Riemann-integrabel pada $[a,b]$ dan $\phi$ monoton pada $[a,b]$. Artinya $\phi$ tidak menurun atau tidak meningkat; tidak harus monoton ketat, dan tidak harus kontinu.

Maka terdapat $\xi\in[a,b]$ sehingga

```math
\boxed{
\int_a^b f(x)\phi(x)\,dx
=\phi(a)\int_a^\xi f(x)\,dx
+\phi(b)\int_\xi^b f(x)\,dx.
}
```

Titik $\xi$ bergantung pada kedua fungsi; ia tidak harus unik.

Hipotesis monotonitas melekat pada $\phi$. Fungsi $f$ bahkan boleh berubah tanda. Karena $\phi$ monoton pada interval tertutup berhingga, ia terbatas dan Riemann-integrabel; hasil kalinya dengan $f$ juga Riemann-integrabel.

### Kasus yang mudah dibuktikan melalui integrasi parsial

Pertama asumsikan $f$ kontinu, $\phi$ memiliki turunan kontinu, $\phi$ tidak meningkat, dan $\phi(b)=0$.

Definisikan

```math
F(x)=\int_a^x f(t)\,dt.
```

Dengan integrasi parsial,

```math
\begin{aligned}
\int_a^b f(x)\phi(x)\,dx
&=[F(x)\phi(x)]_a^b
-\int_a^b F(x)\phi'(x)\,dx\\
&=\int_a^b F(x)(-\phi'(x))\,dx.
\end{aligned}
```

Suku batas nol karena $F(a)=0$ dan $\phi(b)=0$.

Bobot $-\phi'(x)$ nonnegatif. Karena $F$ kontinu, terdapat minimum $m$ dan maksimum $M$ dari $F$ pada interval.

```math
m\int_a^b(-\phi')\le
\int_a^b F(-\phi')\le
M\int_a^b(-\phi').
```

Integral bobot adalah $\phi(a)-\phi(b)=\phi(a)$.

Jika $\phi(a)=0$, monotonitas dan $\phi(b)=0$ memaksa $\phi$ identik nol. Teorema jelas benar.

Jika $\phi(a)\gt 0$, bagi ketaksamaan dengan $\phi(a)$. Nilai rata-rata yang diperoleh ada di antara $m$ dan $M$. Teorema Nilai Antara untuk $F$ menjamin terdapat $\xi$ dengan

```math
\int_a^b f(x)\phi(x)\,dx=\phi(a)F(\xi).
```

Namun pembuktian di atas membutuhkan turunan $\phi$. Kita sekarang akan menghapus asumsi tersebut menggunakan aljabar jumlah berhingga.

### Penjumlahan parsial Abel

Kata *parsial* berarti sebagian. Diberikan bilangan $a_1,\dots,a_n$ dan $b_1,\dots,b_n$, definisikan jumlah parsial $s_k=a_1+\cdots+a_k$ dan $s_0=0$.

Karena $a_k=s_k-s_{k-1}$,

```math
\begin{aligned}
\sum_{k=1}^n a_kb_k
&=\sum_{k=1}^n(s_k-s_{k-1})b_k\\
&=\sum_{k=1}^{n-1}s_k(b_k-b_{k+1})+s_nb_n.
\end{aligned}
```

Persamaan kedua diperoleh dengan menggeser indeks pada jumlah yang mengandung $s_{k-1}$. Semua jumlah berhingga, sehingga tidak ada persoalan pertukaran limit.

Inilah **rumus penjumlahan Abel**, atau *summation by parts*. Ia merupakan analog diskret dari integrasi parsial.

Jika $b_1\ge b_2\ge\cdots\ge b_n\ge0$ dan $m\le s_k\le M$, maka semua koefisien $b_k-b_{k+1}$ dan $b_n$ nonnegatif. Jumlah seluruh koefisien adalah $b_1$ (penjumlahan teleskopik).

Akibatnya,

```math
m b_1\le\sum_{k=1}^n a_kb_k\le M b_1.
```

Ini disebut **Lemma Abel**.

Sebagai contoh, pilih $a_1=3,a_2=-4,a_3=2$ dan $b_1=5,b_2=3,b_3=1$. Jumlah parsialnya $3,-1,1$. Nilai bobot adalah $15-12+2=5$.

Rumus Abel memberi $3(5-3)+(-1)(3-1)+1(1)=5$, sesuai perhitungan langsung.

Karena $m=-1$ dan $M=3$, kita juga langsung mengetahui bahwa jumlah tersebut berada dalam interval $[-5,15]$.

### Bukti umum Teorema Nilai Rata-rata kedua

Kita pertahankan sementara asumsi $\phi$ tidak meningkat dan $\phi(b)=0$, tetapi $f$ hanya Riemann-integrabel dan $\phi$ boleh melompat.

Ambil partisi $a=x_0\lt x_1\lt \cdots\lt x_n=b$. Definisikan

```math
a_k=\int_{x_{k-1}}^{x_k}f(t)\,dt,\qquad
b_k=\phi(x_{k-1}).
```

Jumlah parsial $s_k=\int_a^{x_k}f=F(x_k)$. Karena $F$ kontinu (bahkan Lipschitz, sebab $f$ terbatas), terdapat minimum $m$ dan maksimum $M$ dari $F$.

Lemma Abel memberi

```math
m\phi(a)\le
\sum_{k=1}^{n}\phi(x_{k-1})
\int_{x_{k-1}}^{x_k} f(t)dt
\le M\phi(a).
```

Kita perlu membuktikan bahwa jumlah tengah mendekati $\int_a^b f(t)\phi(t)dt$ saat lebar partisi maksimum, yaitu *mesh*, menuju nol.

Misalkan $|f(t)|\le K$ dan lebar terbesar tiap potongan adalah $\delta$.

Karena bobot tidak meningkat,

```math
0\le\phi(x_{k-1})-\phi(t)
\le\phi(x_{k-1})-\phi(x_k)
```

pada potongan ke-$k$.

Jadi nilai mutlak selisih kedua integral dibatasi oleh

```math
\begin{aligned}
&K\sum_{k=1}^{n}(x_k-x_{k-1})
\bigl(\phi(x_{k-1})-\phi(x_k)\bigr)\\
&\qquad\le K\delta(\phi(a)-\phi(b)).
\end{aligned}
```

Ketika $\delta\to0$, batas tersebut menuju nol. Kita memperoleh

```math
m\phi(a)\le\int_a^b f(t)\phi(t)dt\le M\phi(a).
```

Dengan argumen nilai antara yang sama seperti sebelumnya, terdapat $\xi$ sehingga integral sama dengan $\phi(a)F(\xi)$.

Untuk bobot tidak meningkat yang tidak memenuhi $\phi(b)=0$, definisikan $\psi(x)=\phi(x)-\phi(b)$. Bobot baru tidak meningkat, nonnegatif, dan nol di $b$.

Hasil sebelumnya memberi

```math
\begin{aligned}
\int_a^b f\phi
&=\phi(b)\int_a^b f+\int_a^b f\psi\\
&=\phi(b)F(b)+(\phi(a)-\phi(b))F(\xi)\\
&=\phi(a)\int_a^\xi f+\phi(b)\int_\xi^b f.
\end{aligned}
```

Jika $\phi$ tidak menurun, gunakan hasil tersebut untuk $-\phi$, yang tidak meningkat, lalu kalikan kesamaan dengan $-1$.

Dengan demikian teorema berlaku tanpa turunan bobot.

### Mengapa monotonitas tidak boleh dihapus?

Ambil $f(x)=1$ dan $\phi(x)=x(1-x)$ pada $[0,1]$.

Kedua nilai ujung bobot nol. Jika teorema diterapkan tanpa syarat monoton, sisi kanan selalu nol untuk setiap $\xi$.

Namun

```math
\int_0^1x(1-x)\,dx=\frac16.
```

Bobot naik lalu turun; ia tidak monoton. Contoh ini menyangkal klaim yang lebih luas.

### Jembatan menuju uji Dirichlet

Jika $F(x)=\int_A^x f$ terbatas pada $[A,\infty)$, dan $g$ tidak meningkat, nonnegatif serta menuju nol, maka pada setiap interval $[u,v]\subset[A,\infty)$ berlaku

```math
\left|\int_u^v f(t)g(t)\,dt\right|
\le 2K g(u),\qquad |F(x)|\le K.
```

Sebab primitif bertolak dari $u$, yaitu $F(x)-F(u)$, bernilai mutlak paling besar $2K$. Terapkan teorema kedua kepada $g-g(v)$, atau langsung pecah menjadi dua suku dengan bobot $g(u)$ dan $g(v)$ pada rumus. Cara langsung yang tepat menggunakan

```math
\int_u^v f g
=(g(u)-g(v))(F(\xi)-F(u))
+g(v)(F(v)-F(u)).
```

Karena dua koefisien nonnegatif dan jumlahnya $g(u)$, batasnya benar. Saat $u$ membesar, batas menuju nol. Kriteria Cauchy untuk integral tak wajar menjamin konvergensi.

Contoh: $f(t)=\cos t$, $g(t)=1/t$ pada $[1,\infty)$. Primitif kosinus terbatas; integral $\int_1^\infty (\cos t)/t\,dt$ konvergen. Pembatalan tanda berperan. Bukti ini belum menunjukkan konvergensi mutlak (bahkan integral mutlaknya divergen).

Analogi diskretnya mengikuti Lemma Abel: jika jumlah parsial $a_n$ terbatas, dan $b_n$ tidak meningkat menuju nol, maka $\sum a_nb_n$ konvergen. Kita akan mempelajari uji Dirichlet, uji Abel dan konvergensi seragam suatu deret secara sistematis pada bab deret.

## Kernel pemusat dan limit integral berbobot (CII06.06)

Kita mempelajari **identitas pendekatan** (*approximate identity*). Kata *aproksimasi* berasal dari Latin *approximare*, mendekatkan.

Masalahnya begini: kita ingin memperoleh nilai fungsi $f$ di titik tertentu, tetapi operasi yang kita ketahui adalah integral. Dapatkah kita memilih bobot yang semakin terkonsentrasi di dekat titik tersebut sehingga integral mendekati nilai $f$?

### Kernel dengan penyangga kompak

Misalkan $\phi$ Riemann-integrabel, nonnegatif, dan bernilai nol di luar $[-1,1]$, dengan

```math
\int_{-1}^{1}\phi(t)\,dt=1.
```

Himpunan tertutup yang memuat tempat fungsi mungkin tidak nol disebut **penyangga** (*support*). Di sini penyangga berada dalam interval tertutup dan terbatas, sehingga kompak.

Untuk $h\gt 0$ definisikan

```math
\phi_h(x)=\frac1h\phi(x/h).
```

Substitusi $x=ht$ menunjukkan bahwa

```math
\int_{-h}^{h}\phi_h(x)\,dx=1.
```

Bobot menyempit, tetapi massanya tetap satu. Faktor $1/h$ sangat penting. Tanpanya, massa justru menuju nol.

Jika $f$ Riemann-integrabel pada $[-1,1]$ dan kontinu di nol, maka

```math
\lim_{h\to0^+}\int_{-1}^{1}\phi_h(x)f(x)\,dx=f(0).
```

**Bukti.** Untuk $0\lt h\le1$, integran nol di luar $[-h,h]$. Karena massa kernel satu,

```math
\begin{aligned}
\int_{-1}^{1}\phi_h(x)f(x)\,dx-f(0)
&=\int_{-h}^{h}\phi_h(x)(f(x)-f(0))dx.
\end{aligned}
```

Untuk setiap $\varepsilon\gt 0$, kontinuitas $f$ di nol memberikan $\delta\gt 0$ sehingga $|f(x)-f(0)|\lt \varepsilon$ jika $|x|\lt \delta$.

Pilih $h\lt \delta$. Karena bobot nonnegatif,

```math
\left|\int_{-1}^{1}\phi_h(x)f(x)\,dx-f(0)\right|
\le\varepsilon\int_{-h}^{h}\phi_h(x)\,dx=\varepsilon.
```

Tidak diperlukan kontinuitas $f$ di semua titik. Hanya kontinuitas di pusat dan keterintegralan pada interval kerja.

### Contoh 1: rata-rata lokal

Ambil $\phi(t)=1/2$ untuk $|t|\le1$, dan nol di luar interval.

Maka

```math
\phi_h(x)=\begin{cases}
1/(2h),&|x|\le h,\\
0,&|x|\gt h.
\end{cases}
```

Integral berikut merupakan rata-rata nilai $f$ pada interval kecil.

```math
\frac1{2h}\int_{-h}^{h} f(x)\,dx.
```

Untuk $f(x)=3+x^2$, rata-ratanya

```math
3+\frac{h^2}{3},
```

dan limitnya 3.

Jika pusat diganti menjadi $c$, cukup pakai $\phi_h(x-c)$ dan syarat kontinuitas di $c$; hasilnya $f(c)$.

### Kernel dengan ekor tak kompak

Tidak semua kernel bernilai nol di luar interval berhingga. Ambil

```math
K_h(x)=\frac{h}{\pi(h^2+x^2)},\qquad h\gt 0.
```

Ini disebut kernel Cauchy. Ia nonnegatif dan memiliki massa satu pada seluruh garis real:

```math
\int_{-\infty}^{\infty}K_h(x)dx
=\frac1\pi[\arctan(x/h)]_{-\infty}^{\infty}=1.
```

Setiap kernel $K_h$ memiliki ekor di luar interval mana pun. Karena itu, bukti kompak tidak dapat dipakai begitu saja.

Untuk $\delta\gt 0$, pada $|x|\ge\delta$ berlaku

```math
K_h(x)\le\frac{h}{\pi x^2}.
```

Maka massa ekor memenuhi

```math
\int_{|x|\ge\delta}K_h(x)dx
\le\frac{2h}{\pi\delta}\to0.
```

Ini fakta yang kita perlukan: bukan penyangga mengecil secara harfiah, melainkan massa di luar setiap lingkungan pusat menghilang.

Jika $f$ terbatas pada seluruh garis real, locally Riemann-integrabel, dan kontinu di nol, integral $K_h f$ konvergen mutlak. Misalkan $|f|\le B$.

Tetapkan $\varepsilon\gt 0$ dan pilih $\delta$ dari kontinuitas $f$ di nol.

Pisahkan galat:

```math
\int_{\mathbb R}K_h(x)(f(x)-f(0))dx
=\int_{|x|\lt \delta}\cdots+\int_{|x|\ge\delta}\cdots.
```

Integral pertama bernilai mutlak paling besar $\varepsilon$, karena massa kernel tidak melebihi satu.

Integral kedua dibatasi $2B$ kali massa ekor, sehingga menuju nol. Maka

```math
\lim_{h\to0^+}\int_{\mathbb R}K_h(x)f(x)dx=f(0).
```

Notasi $\int_{\mathbb R}$ pada konteks ini berarti integral tak wajar dari kedua sisi, yang telah dibuktikan konvergen mutlak.

### Kasus interval terbatas

Dalam masalah sumber, kernel tidak dinormalisasi dengan $\pi$. Jika $f$ Riemann-integrabel pada $[-1,1]$ dan kontinu di nol, maka

```math
\lim_{h\to0^+}\int_{-1}^1\frac{h f(x)}{h^2+x^2}dx
=\pi f(0).
```

Salah satu bukti adalah memperluas $f$ menjadi nol di luar $[-1,1]$. Perluasan itu masih terbatas, Riemann-integrabel pada tiap interval tertutup berhingga, dan kontinu di pusat. Gunakan hasil sebelumnya, kemudian kalikan dengan $\pi$.

Cara lain: massa pada $[-1,1]$ adalah $2\arctan(1/h)\to\pi$. Kita pisahkan galat bagian dekat pusat dan bagian luar dengan estimasi ekor tadi.

### Kontinuitas pusat benar-benar diperlukan

Misalkan $f(x)=1$ untuk $x\gt 0$, $f(x)=0$ untuk $x\lt 0$, dan $f(0)=0$.

Kernel kotak yang simetris menghasilkan

```math
\frac1{2h}\int_{-h}^h f(x)dx=\frac12.
```

Nilai rata-rata tidak mendekati $f(0)=0$. Nilai khusus di satu titik tidak memengaruhi integral, sehingga tidak mungkin semua fungsi terintegralkan selalu dipulihkan pada setiap titik tanpa syarat tambahan.

### Jangan menukar limit dan integral tanpa hipotesis

Kernel $K_h(x)$ menuju nol untuk setiap $x\ne0$. Tetapi massanya selalu satu.

Jika seseorang menulis $\lim_{h\to0}\int K_h=\int\lim_{h\to0}K_h=0$, ia telah melakukan pertukaran limit yang tidak dibenarkan. Di nol kernel justru tidak memiliki limit hingga; mengubah nilai di satu titik tidak mengembalikan konvergensi seragam.

Pada interval berhingga, konvergensi seragam $f_n\to f$ untuk fungsi Riemann-integrabel memang memungkinkan pertukaran integral karena

```math
\left|\int_a^b(f_n-f)\right|
\le (b-a)\sup_{x\in[a,b]}|f_n(x)-f(x)|.
```

Pada interval tak terbatas, perkiraan ini tidak cukup. Kita memerlukan kontrol ekor atau teorema konvergensi yang sesuai.

Kita akan mempelajari bentuk-bentuk konvergensi seragam lebih jauh pada bab deret. Untuk sekarang, bukti kernel dilakukan secara eksplisit dengan massa dan ekor, bukan dengan menebak pertukaran limit.

## Integral tak wajar logaritma sinus (CII06.07)

Pertimbangkan

```math
I=\int_0^\pi\ln(\sin x)\,dx.
```

Pada $0\lt x\lt \pi$, $\sin x\gt 0$, sehingga logaritma terdefinisi. Namun di kedua ujung, $\sin x$ menuju nol dan logaritma menuju $-\infty$.

Sebelum menghitung nilai integral, kita harus memastikan integral tak wajar itu konvergen.

### Konvergensi di ujung nol dan π

Pada $0\lt x\le\pi/2$, kita memiliki

```math
\frac{2x}{\pi}\le\sin x\le x.
```

Ketaksamaan kiri berasal dari kekonkafan sinus pada $[0,\pi/2]$: grafiknya berada di atas tali busur kedua ujung. Ketaksamaan kanan berasal dari $\sin x\le x$ pada $x\ge0$.

Logaritma monoton naik, sehingga

```math
\ln(2x/\pi)\le\ln(\sin x)\le\ln x.
```

Untuk menjamin integrabilitas mutlak, cukup gunakan $0\lt \sin x\le1$, sehingga

```math
0\le-\ln(\sin x)\le-\ln(2x/\pi).
```

Integral $-\ln x$ dari 0 ke 1 konvergen. Memang antiturunannya adalah $-x\ln x+x$, dan $x\ln x\to0$ saat $x\to0^+$.

Untuk membuktikan limit terakhir, tulis $x=e^{-s}$ sehingga $x|\ln x|=se^{-s}\to0$ ketika $s\to\infty$. Eksponensial mendominasi pangkat pertama.

Maka $\ln(\sin x)$ terintegralkan mutlak pada separuh kiri. Pada separuh kanan, gunakan $\sin(\pi-x)=\sin x$. Kedua limit ujung berhingga secara terpisah.

### Menghitung melalui simetri

Definisikan

```math
A=\int_0^{\pi/2}\ln(\sin x)\,dx.
```

Substitusi $u=\pi/2-x$, dilakukan terlebih dahulu pada interval terpotong, memberi

```math
A=\int_0^{\pi/2}\ln(\cos x)\,dx.
```

Kedua integral telah terbukti konvergen mutlak melalui simetri. Karena itu, penjumlahan dan penggabungan log sah.

```math
2A=\int_0^{\pi/2}\ln(\sin x\cos x)\,dx.
```

Identitas $\sin(2x)=2\sin x\cos x$ memberi

```math
2A=\int_0^{\pi/2}\ln(\sin(2x))dx
-\frac{\pi}{2}\ln2.
```

Substitusi $u=2x$ mengubah integral pertama menjadi $I/2$. Simetri terhadap $\pi/2$ memberi $I=2A$. Maka

```math
2A=A-\frac{\pi}{2}\ln2.
```

Selesaikan persamaan untuk $A$:

```math
A=-\frac{\pi}{2}\ln2.
```

Dengan demikian,

```math
\boxed{\int_0^\pi\ln(\sin x)\,dx=-\pi\ln2}.
```

Kita memperoleh nilai eksak tanpa mencari antiturunan elementer logaritma sinus.

### Bentuk lain yang mengikuti hasil tersebut

Karena $\ln(\sin^2x)=2\ln(\sin x)$ di interior interval,

```math
\int_0^\pi\ln(\sin^2x)\,dx=-2\pi\ln2.
```

Untuk $\ln(2\sin x)$,

```math
\int_0^\pi\ln(2\sin x)\,dx
=\pi\ln2+I=0.
```

Pada interval dengan sinus negatif, kita harus menggunakan $\ln|\sin x|$ jika ingin mempertahankan nilai real. Jika titik nol berada di dalam interval, pisahkan integral di setiap titik tersebut. Hasil untuk satu periode dapat dihitung melalui simetri dan periodisitas nilai mutlak, setelah semua integral bagian terbukti konvergen.

## Fungsi Gamma: interpolasi faktorial melalui integral (CII06.08)

Huruf kapital Yunani $\Gamma$ dibaca gamma.

Untuk setiap bilangan real $s\gt 0$, fungsi Gamma didefinisikan oleh

```math
\Gamma(s)=\int_0^\infty t^{s-1}e^{-t}\,dt.
```

**Interpolasi** berarti membangun fungsi yang menghubungkan nilai-nilai pada titik diskret dengan nilai-nilai di antara titik tersebut. Gamma akan menghubungkan faktorial bilangan bulat dengan parameter real positif.

Akan tetapi definisi integral saja tidak cukup. Kita harus membuktikan bahwa nilai tersebut ada.

### Konvergensi dekat nol

Untuk $0\lt t\le1$, berlaku $0\lt e^{-t}\le1$, sehingga

```math
0\le t^{s-1}e^{-t}\le t^{s-1}.
```

Jika $s\gt 0$, integral pembanding

```math
\int_0^1t^{s-1}dt=\frac1s
```

berhingga.

Jika $s\le0$, justru $e^{-t}\ge e^{-1}$ pada interval tersebut, sehingga integran lebih besar atau sama dengan $e^{-1}t^{s-1}$. Integral pangkat ini divergen di nol. Jadi definisi integral Gamma hanya berlaku untuk $s\gt 0$ dalam pembahasan kita.

### Konvergensi di tak hingga

Untuk $t\ge1$, pilih bilangan bulat $m\ge\max(s-1,0)$.

Maka $t^{s-1}\le t^m$. Karena eksponensial tumbuh lebih cepat daripada setiap pangkat tetap, terdapat konstanta $C$ sehingga $t^m\le C e^{t/2}$ pada $[1,\infty)$.

Kita dapat membuktikan pernyataan tersebut melalui seri eksponensial (persamaan $e^{t/2}\ge(t/2)^m/m!$ untuk $t\ge0$), atau melalui teorema pertumbuhan yang telah dibuktikan pada domain sebelumnya. Dengan cara pertama, pilih $C=2^m m!$.

Akibatnya,

```math
0\le t^{s-1}e^{-t}\le Ce^{-t/2}.
```

Integral pembanding di tak hingga konvergen. Dengan demikian, $\Gamma(s)$ terdefinisi untuk semua $s\gt 0$.

### Relasi rekursi

Kita ingin menghubungkan $\Gamma(s+1)$ dengan $\Gamma(s)$. Lakukan integrasi parsial terlebih dahulu pada interval terpotong $[\varepsilon,R]$.

```math
\int_\varepsilon^R t^s e^{-t}dt
=[-t^s e^{-t}]_\varepsilon^R
+s\int_\varepsilon^R t^{s-1}e^{-t}dt.
```

Karena $s\gt 0$, suku ujung bawah $\varepsilon^s e^{-\varepsilon}\to0$ saat $\varepsilon\to0^+$.

Suku ujung atas $R^s e^{-R}\to0$ karena eksponensial mendominasi pangkat.

Dua integral telah dibuktikan konvergen, sehingga kita boleh mengambil kedua limit. Hasilnya

```math
\boxed{\Gamma(s+1)=s\Gamma(s)}.
```

Perhatikan: kita tidak menulis suku batas di tak hingga seolah-olah $\infty$ adalah angka, tetapi menghitung limitnya.

### Faktorial sebagai kasus khusus

Nilai dasar adalah

```math
\Gamma(1)=\int_0^\infty e^{-t}dt=1.
```

Maka

```math
\Gamma(2)=1,\qquad
\Gamma(3)=2,\qquad
\Gamma(4)=6.
```

Dengan induksi,

```math
\Gamma(n)=(n-1)!,
\qquad n=1,2,3,\ldots.
```

Jadi $n!=\Gamma(n+1)$, bukan $\Gamma(n)$. Pergeseran satu indeks ini sering menjadi sumber kesalahan.

### Parameter skala positif

Untuk $\lambda\gt 0$, hitung

```math
\int_0^\infty t^{s-1}e^{-\lambda t}dt.
```

Substitusi $u=\lambda t$ pada integral terpotong menghasilkan faktor $\lambda^{-s}$. Setelah mengambil limit,

```math
\int_0^\infty t^{s-1}e^{-\lambda t}dt
=\frac{\Gamma(s)}{\lambda^s}.
```

Contoh:

```math
\int_0^\infty t^3 e^{-2t}dt=\frac{\Gamma(4)}{2^4}=\frac38.
```

Syarat $\lambda\gt 0$ penting. Untuk $\lambda=0$ dan $s\gt 0$, integral pangkat saja divergen di tak hingga; untuk $\lambda\lt 0$, eksponensial meningkat.

### Bentuk dengan eksponen pangkat

Jika $q,r\gt 0$, substitusi $u=t^q$ memberikan

```math
\int_0^\infty t^{r-1}e^{-t^q}dt
=\frac1q\Gamma(r/q).
```

Contoh:

```math
\int_0^\infty t^5e^{-t^2}dt
=\frac12\Gamma(3)=1.
```

Untuk nilai $s=1/2$,

```math
\Gamma(1/2)=2\int_0^\infty e^{-u^2}du.
```

Integral di kanan disebut integral Gaussian. Nilai eksaknya $\sqrt\pi/2$ akan dibuktikan pada bagian integral Gaussian. Jadi $\Gamma(1/2)=\sqrt\pi$ mengikuti hasil itu, tetapi kita belum menggunakannya sebagai fakta yang sudah dibuktikan pada bab ini.

Relasi rekursi sudah cukup untuk menyatakan

```math
\Gamma(3/2)=\frac12\Gamma(1/2),\qquad
\Gamma(5/2)=\frac34\Gamma(1/2).
```

Setelah nilai dasar setengah dibuktikan, seluruh nilai positif setengah-bulat diperoleh.

### Kontinuitas Gamma dan kontrol ekor

Gamma bukan hanya cocok dengan faktorial pada bilangan bulat. Ia kontinu untuk parameter positif.

Ambil interval parameter tertutup $[\alpha,\beta]\subset(0,\infty)$.

Pada $0\lt t\le1$,

```math
t^{s-1}e^{-t}\le t^{\alpha-1}.
```

Pada $t\ge1$, pilih bilangan bulat $m\ge\max(\beta-1,0)$, sehingga

```math
t^{s-1}e^{-t}\le Ce^{-t/2}
```

dengan $C$ yang sama untuk semua $s\in[\alpha,\beta]$.

Kedua fungsi pembanding terintegralkan. Maka kontribusi $t\to0$ dan $t\to\infty$ dapat dibuat kecil secara seragam terhadap parameter $s$.

Pada interval terpotong $[\varepsilon,R]$, integran kontinu bersama pada persegi panjang kompak $[\alpha,\beta]\times[\varepsilon,R]$. Kontinuitas seragam menjamin integral terpotong kontinu dalam $s$.

Gabungkan: pilih batas kecil $\varepsilon$ dan besar $R$ agar kedua ekor kecil, lalu pilih $s$ dekat parameter sasaran agar beda integral terpotong kecil. Ini membuktikan kontinuitas $\Gamma$, tanpa menukar limit secara sembarang.

### Mengapa rekursi tidak mencirikan Gamma secara unik?

Jika $p(s)$ kontinu, positif, berperiode satu, dan $p(1)=1$, maka fungsi

```math
H(s)=p(s)\Gamma(s)
```

juga memenuhi $H(1)=1$ dan $H(s+1)=sH(s)$.

Sebagai contoh, pilih $p(s)=1+\frac12\sin(2\pi s)$. Faktor ini bernilai sedikitnya $1/2$ sehingga positif ketat.

Maka $H$ berbeda dari Gamma pada beberapa nilai, meskipun cocok di semua bilangan bulat positif.

Gamma mempunyai satu sifat penting tambahan: $\ln\Gamma$ konveks. Kita dapat melihat konveksitas titik tengah dengan Cauchy–Schwarz untuk integral pada interval terpotong, kemudian mengambil limit.

```math
\Gamma\left(\frac{s+t}{2}\right)^2
\le\Gamma(s)\Gamma(t),\qquad s,t\gt 0.
```

Memang integran kiri sebelum kuadrat adalah hasil kali $\sqrt{u^{s-1}e^{-u}}$ dan $\sqrt{u^{t-1}e^{-u}}$. Semua integral kuadrat yang diperlukan konvergen.

Mengambil log, membagi dua, dan menggunakan kontinuitas memberi ketaksamaan konveksitas titik tengah, lalu semua kombinasi konveks (mula-mula koefisien diadik, kemudian limit).

Teorema Bohr–Mollerup yang lebih lanjut menyatakan bahwa Gamma adalah satu-satunya fungsi positif log-konveks pada $(0,\infty)$ yang memenuhi normalisasi 1 dan rekursi tersebut. Kami menyebutkannya sebagai teorema, bukan berpura-pura telah membuktikan keunikannya di sini.

Relasi faktorial integral $\int_0^\infty t^n e^{-t}dt=n!$ juga akan menjadi alat dalam pembuktian transendensi $e$. Bukti tersebut memerlukan pertimbangan bilangan prima dan estimasi faktorial tambahan; menunggu materi analisis lanjutan.

## Latihan bertingkat

Untuk setiap integral tak wajar, jelaskan konvergensinya dahulu. Untuk persoalan limit integral, jangan memakai pertukaran limit tanpa pembenaran.

### A. Bobot monoton dan Abel (1–13)

1. Hitung jumlah parsial untuk $a=(2,-5,4)$.
2. Dengan $a$ pada soal 1 dan $b=(4,2,1)$, hitung $\sum a_k b_k$ langsung, lalu melalui rumus Abel.
3. Gunakan Lemma Abel untuk membatasi nilai pada soal 2 dari minimum dan maksimum jumlah parsial.
4. Misalkan $|s_k|\le4$ dan $b_k$ tidak meningkat, nonnegatif, dengan $b_1=1/10$. Batasi $\left|\sum_{k=1}^n a_kb_k\right|$.
5. Jika $a=(1,-1,1,-1)$ dan $b=(1,1/2,1/3,1/4)$, periksa Lemma Abel.
6. Buktikan rumus penjumlahan Abel untuk $n=3$ dengan mengembangkan kedua ruas.
7. Ambil $f(x)=2x$, $\phi(x)=1-x$ pada $[0,1]$. Temukan $\xi$ pada Teorema Nilai Rata-rata kedua.
8. Ambil $f(x)=1$, $\phi(x)=2+x$ pada $[0,2]$. Temukan $\xi$.
9. Ambil $f(x)=1$, dan $\phi(x)=3$ pada $[0,1)$, $\phi(x)=1$ pada $[1,2]$. Temukan $\xi$ dan jelaskan mengapa teorema berlaku meskipun $\phi$ tidak kontinu.
10. Ambil $f(x)=x-1$, $\phi(x)=2-x$ pada $[0,2]$. Hitung integral berbobot dan cari semua $\xi$ yang memenuhi rumus.
11. Berikan contoh bobot nonmonoton dengan kedua nilai ujung nol yang menghasilkan integral berbobot tidak nol.
12. Misalkan $f$ kontinu dan $F(x)=\int_1^x f$ memenuhi $|F(x)|\le5$. Jika $g(x)=1/\sqrt x$, beri batas untuk $|\int_u^vf g|$ pada $v\gt u\ge1$. Simpulkan konvergensi.
13. Buktikan bahwa $\int_1^\infty \sin t/(t+2)\,dt$ konvergen tanpa mencari nilai eksak.

### B. Kernel pemusat (14–26)

14. Tunjukkan bahwa $\phi(t)=1$ pada $[-1/2,1/2]$ dan nol di luar interval memiliki massa satu.
15. Tentukan $\phi_h(x)=\phi(x/h)/h$ pada soal 14 dan hitung massanya.
16. Hitung $\frac1{2h}\int_{-h}^h (5-3x+x^2)dx$ dan limitnya.
17. Hitung $\frac1{2h}\int_{1-h}^{1+h}x^2dx$ dan limitnya.
18. Untuk kernel kotak $\frac1{2h}$ pada $[-h,h]$, hitung integral berbobot $f(x)=|x|$.
19. Ambil kernel segitiga $\phi(t)=1-|t|$ untuk $|t|\le1$, nol di luar. Hitung massanya dan $\int_{-h}^h x^2\phi_h(x)dx$.
20. Buktikan bahwa $\int_{-1}^1 h/(h^2+x^2)\,dx\to\pi$.
21. Bagi kernel Cauchy ternormalisasi $K_h$, batasi massa ekor di luar $[-2,2]$.
22. Jika $f$ terbatas oleh 7 pada seluruh real, kontinu di nol, dan $|f(x)-f(0)|\le0{,}01$ untuk $|x|\le1/4$, berikan batas galat integral berbobot $K_h$.
23. Hitung rata-rata simetris dari fungsi $f(x)=2$ untuk $x\lt 0$ dan $f(x)=6$ untuk $x\gt 0$, dengan nilai $f(0)=100$.
24. Ambil $g_n(x)=n$ pada $(0,1/n)$, dan nol di luar. Tunjukkan $g_n\to0$ titik demi titik pada $[0,1]$, tetapi integralnya tetap satu.
25. Jika $f_n\to f$ seragam pada $[-2,3]$ dan $\sup|f_n-f|\le1/n$, batasi galat integrasinya.
26. Tunjukkan bahwa untuk fungsi $f$ terbatas dan kontinu di $c$, limit $\int_{\mathbb R}K_h(x-c)f(x)dx=f(c)$. Apa yang berubah dari bukti pusat nol?

### C. Integral logaritma sinus (27–37)

27. Hitung $\int_0^1\ln x\,dx$ dengan limit ujung nol.
28. Hitung $\int_0^a\ln x\,dx$ untuk $a\gt 0$.
29. Buktikan $\int_0^{\pi/2}|\ln(\sin x)|dx$ konvergen dari batas tali busur.
30. Hitung $\int_0^{\pi/2}\ln(\cos x)dx$.
31. Hitung $\int_0^\pi\ln(4\sin x)dx$.
32. Hitung $\int_0^\pi\ln(\sin^2x)dx$.
33. Hitung $\int_{\pi}^{2\pi}\ln|\sin x|dx$.
34. Hitung $\int_0^{2\pi}\ln|\sin x|dx$, dengan pemisahan titik singular yang perlu.
35. Hitung $\int_0^{\pi/4}\ln(\sin 2x)dx$.
36. Hitung $\int_0^{\pi/2}\ln(\sin x\cos x)dx$.
37. Apakah $\int_{-\pi/2}^{0}\ln(\sin x)dx$ terdefinisi sebagai integral real? Jika tidak, bagaimana bentuk modifikasinya yang dapat dihitung?

### D. Fungsi Gamma (38–50)

38. Buktikan konvergensi integral Gamma dekat nol untuk $s=1/3$.
39. Buktikan divergensi integral definisinya dekat nol pada $s=0$ dan $s=-1/2$.
40. Hitung $\Gamma(5)$ dan $\Gamma(6)$.
41. Hitung $\Gamma(4)/\Gamma(2)$.
42. Hitung $\int_0^\infty t^2e^{-4t}dt$.
43. Hitung $\int_0^\infty te^{-3t}dt$.
44. Hitung $\int_0^\infty t^7e^{-t^2}dt$.
45. Hitung $\int_0^\infty t^8e^{-t^3}dt$.
46. Nyatakan $\Gamma(7/2)$ dan $\Gamma(9/2)$ dalam kelipatan $\Gamma(1/2)$.
47. Nyatakan $\int_0^\infty e^{-4t^2}dt$ dalam $\Gamma(1/2)$, tanpa memakai nilai Gaussian yang belum dibuktikan.
48. Tunjukkan bahwa $\Gamma(s+2)=s(s+1)\Gamma(s)$ pada $s\gt 0$.
49. Tunjukkan bahwa $H(s)=(1+\frac14\sin(2\pi s))\Gamma(s)$ mempunyai nilai faktorial pada bilangan bulat tetapi bukan Gamma.
50. Gunakan Cauchy–Schwarz integral untuk membuktikan $\Gamma(2)^2\le\Gamma(1)\Gamma(3)$ dan periksa nilai kedua sisi.

## Pembahasan latihan

### A. Bobot monoton dan Abel

1. $s_1=2$, $s_2=-3$, $s_3=1$.
2. Langsung: $2(4)-5(2)+4(1)=2$. Melalui Abel: $2(4-2)-3(2-1)+1(1)=2$.
3. $m=-3,M=2,b_1=4$. Batas $-12\le\sum a_kb_k\le8$, memuat nilai 2.
4. Karena semua koefisien Abel nonnegatif dan totalnya $b_1$, batas $4b_1=2/5$.
5. Jumlah parsial $1,0,1,0$; maka $m=0,M=1$, $b_1=1$. Jumlah $1-1/2+1/3-1/4=7/12$ berada di $[0,1]$.
6. Sisi kanan $(a_1)(b_1-b_2)+(a_1+a_2)(b_2-b_3)+(a_1+a_2+a_3)b_3$. Kumpulkan koefisien tiap $a_i$; hasil $a_1b_1+a_2b_2+a_3b_3$.
7. Integral $2\int_0^1(x-x^2)dx=1/3$. Ruas teorema $\int_0^\xi2x dx=\xi^2$. Jadi $\xi=1/\sqrt3$.
8. Integral $\int_0^2(2+x)dx=6$. Bobot ujung 2 dan 4, sehingga $2\xi+4(2-\xi)=6$. Hasil $\xi=1$.
9. Integral berbobot $3+1=4$. Ruas teorema $3\xi+1(2-\xi)=2+2\xi$, hasil $\xi=1$. Bobot monoton tidak meningkat dan Riemann-integrabel, meskipun melompat.
10. Integran $(x-1)(2-x)=-x^2+3x-2$, integral $-8/3+6-4=-2/3$. Bobot di kedua ujung 2 dan 0. Persamaan $2(\xi^2/2-\xi)=-2/3$ memberi $\xi^2-2\xi+2/3=0$, maka $\xi=1\pm1/\sqrt3$, keduanya di $[0,2]$.
11. Contoh baru: pada $[0,1]$ pakai $f=1$ dan $\phi=x^2(1-x)$. Integral $1/3-1/4=1/12$, sedangkan sisi kanan teorema tanpa monotonitas nol.
12. Karena $|F(x)-F(u)|\le10$, perkiraan $|\int_u^vf g|\le10/\sqrt u$. Ini menuju nol saat $u\to\infty$ secara independen dari $v\gt u$, sehingga kriteria Cauchy terpenuhi.
13. Antiturunan berjangkar dari sinus adalah $-\cos x+\cos1$, bernilai mutlak paling besar 2. Bobot positif $1/(t+2)$ tidak meningkat ke nol. Perkiraan Cauchy dari teorema memberi $4/(u+2)$ untuk setiap $v\gt u$. Integral konvergen.

### B. Kernel pemusat

14. Panjang penyangga 1, tinggi 1. Massanya $1\cdot1=1$.
15. Kernel tinggi $1/h$ pada $[-h/2,h/2]$, nol di luar. Massanya $h/h=1$.
16. Suku linear ganjil sehingga integral pada interval simetris nol. Nilai rata-rata $5+h^2/3\to5$.
17. Ganti $u=x-1$. Rata-rata $(1+u)^2$ ialah $1+h^2/3\to1$.
18. Rata-rata $2\int_0^h xdx/(2h)=h/2\to0=f(0)$.
19. $\int_{-1}^1(1-|t|)dt=2(1-1/2)=1$. Substitusi $x=ht$ memberi $2h^2\int_0^1 t^2(1-t)dt=2h^2(1/3-1/4)=h^2/6$.
20. Evaluasi $[\arctan(x/h)]_{-1}^{1}=2\arctan(1/h)$, limit $\pi$.
21. Gunakan $\delta=2$ pada perkiraan ekor: massa paling besar $h/\pi$.
22. Galat bagian dekat $\le0{,}01$; bagian luar $\le2B$ kali massa ekor, yaitu $14\cdot 2h/(\pi/4)=112h/\pi$. Jadi galat total paling besar $0{,}01+112h/\pi$.
23. Rata-rata setiap sisi memiliki panjang $h$, sehingga $(2h+6h)/(2h)=4$. Nilai 100 di satu titik tidak memengaruhi integral. Kontinuitas pusat tidak berlaku.
24. Untuk setiap $x\gt 0$, ambil $n\gt 1/x$ sehingga $g_n(x)=0$; di nol memang nol. Namun $\int_0^1g_n(x)dx=n(1/n)=1$. Limit titik demi titik saja tidak membenarkan pertukaran integral.
25. Panjang interval 5. Galat paling besar $5/n\to0$.
26. Substitusi $u=x-c$ memberi kernel pusat nol dengan fungsi baru $g(u)=f(c+u)$. Ia terbatas dan kontinu di nol; kontrol ekor tetap identik. Limitnya $g(0)=f(c)$.

### C. Integral logaritma sinus

27. $[x\ln x-x]_\varepsilon^1=-1-\varepsilon\ln\varepsilon+\varepsilon\to-1$.
28. Dengan limit yang sama, hasil $a\ln a-a$.
29. Pada interior interval, $|\ln(\sin x)|=-\ln(\sin x)\le-\ln(2x/\pi)$. Integral pembanding hingga di nol; bagian lain kontinu. Maka konvergen mutlak.
30. Ganti $u=\pi/2-x$ pada interval terpotong, lalu ambil limit: hasil $-\pi\ln2/2$.
31. $\ln(4\sin x)=\ln4+\ln(\sin x)$, sehingga hasil $\pi\ln4-\pi\ln2=\pi\ln2$.
32. $2\int_0^\pi\ln(\sin x)dx=-2\pi\ln2$.
33. Ganti $u=x-\pi$. Pada interior, $|\sin x|=\sin u$. Hasil $-\pi\ln2$.
34. Pisah di $\pi$ dan tangani nol, $\pi$, serta $2\pi$ dengan limit masing-masing. Kedua bagian konvergen melalui hasil sebelumnya; jumlah $-2\pi\ln2$.
35. $u=2x$, batas 0 dan $\pi/2$. Hasil separuh $A$, yaitu $-\pi\ln2/4$.
36. Jumlah dua integral sama, masing-masing $-\pi\ln2/2$. Hasil $-\pi\ln2$.
37. $\sin x\lt 0$ pada interval interior, sehingga $\ln(\sin x)$ tidak terdefinisi sebagai fungsi real. Gunakan $\ln|\sin x|$; substitusi $u=-x$ memberi hasil $A=-\pi\ln2/2$.

### D. Gamma

38. Pada $0\lt t\le1$, integran dibatasi $t^{-2/3}$. Integral pembanding 3 berhingga.
39. Untuk $0\lt t\le1$, $e^{-t}\ge e^{-1}$. Pada $s=0$, pembanding bawah $e^{-1}/t$ divergen; pada $s=-1/2$, pembanding bawah $e^{-1}t^{-3/2}$ juga divergen.
40. $\Gamma(5)=4!=24$, $\Gamma(6)=5!=120$.
41. $\Gamma(4)=3!=6$, $\Gamma(2)=1!=1$; rasio 6.
42. $\Gamma(3)/4^3=2/64=1/32$.
43. $\Gamma(2)/3^2=1/9$.
44. Dengan $q=2,r=8$, hasil $\Gamma(4)/2=3$.
45. Dengan $q=3,r=9$, hasil $\Gamma(3)/3=2/3$.
46. Rekursi berulang memberi $\Gamma(7/2)=(5/2)(3/2)(1/2)\Gamma(1/2)=15\Gamma(1/2)/8$. Selanjutnya $\Gamma(9/2)=105\Gamma(1/2)/16$.
47. Ganti $u=2t$, sehingga hasil $\frac12\int_0^\infty e^{-u^2}du=\Gamma(1/2)/4$.
48. Terapkan rekursi dua kali: $\Gamma(s+2)=(s+1)\Gamma(s+1)=(s+1)s\Gamma(s)$.
49. Pada bilangan bulat $n$, $\sin(2\pi n)=0$, sehingga $H(n)=\Gamma(n)=(n-1)!$. Pada $s=1/4$, faktor menjadi $5/4\ne1$, dan Gamma positif, maka $H(1/4)\ne\Gamma(1/4)$. Faktor berperiode satu juga menjaga rekursi $H(s+1)=sH(s)$.
50. Pakai $s=1,t=3$ pada bukti Cauchy–Schwarz untuk fungsi akar integran. Sisi kiri $\Gamma(2)^2=1$, sisi kanan $\Gamma(1)\Gamma(3)=2$. Ketaksamaan benar dan ketat.

## Evaluasi penguasaan

1. Turunkan identitas Abel dan buktikan Lemma Abel dengan koefisien nonnegatif yang jumlahnya $b_1$.
2. Pakai teorema nilai rata-rata kedua untuk $f(x)=x$, $\phi(x)=3-2x$ pada $[0,1]$. Temukan $\xi$.
3. Buktikan konvergensi $\int_2^\infty (\cos x)/(x-1)\,dx$ melalui kontrol Cauchy dari bobot monoton.
4. Misalkan $f$ kontinu di nol, terbatas oleh 2 pada $\mathbb R$, dan $|f(x)-f(0)|\le|x|$ untuk $|x|\le1$. Untuk $0\lt h\lt 1$, gunakan $\delta=\sqrt h$ pada estimasi kernel Cauchy. Temukan batas galat yang menuju nol.
5. Buktikan bahwa bobot $\phi_h$ dengan penyangga kompak harus memiliki faktor $1/h$ agar massa tetap satu, dan beri contoh apa yang terjadi jika faktor itu dihilangkan.
6. Buktikan nilai $\int_0^\pi\ln(\sin x)dx$ melalui konvergensi ujung, simetri dan identitas sudut ganda.
7. Hitung $\int_0^{\pi}\ln(8\sin^2x)dx$.
8. Turunkan rekursi Gamma dengan interval terpotong. Di mana tepatnya syarat $s\gt 0$ digunakan?
9. Hitung $\int_0^\infty t^{11}e^{-t^4}dt$, lalu hitung $\int_0^\infty t^3e^{-5t}dt$.
10. Buktikan kontinuitas Gamma pada parameter $s_0\gt 0$ melalui batas ekor yang seragam pada interval parameter tertutup di sekitar $s_0$. Mengapa rekursi dan nilai $\Gamma(1)=1$ saja belum mencirikan Gamma?

### Pembahasan evaluasi

1. Dari $a_k=s_k-s_{k-1}$, pindahkan indeks pada jumlah kedua sehingga tersisa $\sum_{k=1}^{n-1}s_k(b_k-b_{k+1})+s_nb_n$. Untuk bobot tidak meningkat dan nonnegatif, semua koefisien nonnegatif. Jika $m\le s_k\le M$, ganti setiap $s_k$ oleh batas bawah dan atas. Jumlah koefisien $b_1$ karena teleskopik; diperoleh $mb_1\le\sum a_kb_k\le Mb_1$.
2. Integral $\int_0^1(3x-2x^2)dx=3/2-2/3=5/6$. Rumus teorema memberi $3(\xi^2/2)+1((1-\xi^2)/2)=\xi^2+1/2$. Jadi $\xi^2=1/3$ dan $\xi=1/\sqrt3$.
3. Primitif berjangkar $\int_2^x\cos tdt=\sin x-\sin2$, terbatas oleh 2. Bobot $1/(x-1)$ positif, tidak meningkat menuju nol. Untuk $v\gt u\ge2$, perkiraan $4/(u-1)\to0$. Maka kriteria Cauchy menjamin integral konvergen.
4. Bagian dekat dibatasi $\sqrt h$ karena $|x|\le\sqrt h$. Bagian jauh dibatasi $2B$ kali massa ekor: $4\cdot 2h/(\pi\sqrt h)=8\sqrt h/\pi$. Total $\sqrt h(1+8/\pi)\to0$.
5. Substitusi $x=ht$ memberi $\int\phi(x/h)dx=h\int\phi(t)dt=h$. Maka faktor $1/h$ menjadikan massa satu. Jika dihilangkan, ambil $f=1$; integral yang diharapkan mendekati $f(0)=1$ justru bernilai $h\to0$.
6. Gunakan $\sin x\ge2x/\pi$ di separuh kiri untuk membandingkan $-\ln(\sin x)$ dengan integral logaritma yang konvergen. Separuh kanan melalui refleksi. Tetapkan $A=\int_0^{\pi/2}\ln\sin x\,dx$ dan dengan simetri $\int_0^{\pi/2}\ln\cos x\,dx=A$. Karena keduanya berhingga, gabungkan menjadi $2A=\int_0^{\pi/2}\ln\sin(2x)dx-(\pi/2)\ln2=A-(\pi/2)\ln2$. Maka $I=2A=-\pi\ln2$.
7. Pada interior, $\ln(8\sin^2x)=3\ln2+2\ln(\sin x)$. Integral $3\pi\ln2-2\pi\ln2=\pi\ln2$.
8. Pada $[\varepsilon,R]$, integrasi parsial memberi $\int_\varepsilon^R t^se^{-t}dt=[-t^se^{-t}]_\varepsilon^R+s\int_\varepsilon^R t^{s-1}e^{-t}dt$. Jika $s\gt 0$, ujung bawah $\varepsilon^s e^{-\varepsilon}\to0$ dan integral Gamma dekat nol berhingga. Ujung atas $R^se^{-R}\to0$ untuk parameter tetap. Maka $\Gamma(s+1)=s\Gamma(s)$.
9. Integral pertama dengan $q=4,r=12$ adalah $\Gamma(3)/4=1/2$. Integral kedua adalah $\Gamma(4)/5^4=6/625$.
10. Ambil $\alpha=s_0/2$, $\beta=2s_0$ sehingga $s_0\in[\alpha,\beta]$. Dekat nol, semua integran dibatasi $t^{\alpha-1}$; dekat tak hingga semuanya dibatasi $C e^{-t/2}$ dengan $C$ bersama. Pilih $\varepsilon$ kecil dan $R$ besar agar ekor kecil, lalu gunakan kontinuitas seragam integran pada persegi panjang parameter–variabel terpotong. Jumlah ketiga galat dapat dibuat sekecil mungkin. Untuk ketidakunikan, faktor positif kontinu berperiode satu dengan nilai 1 di bilangan bulat mempertahankan rekursi dan normalisasi namun mengubah nilai lain.

## Ringkasan dan pemeriksaan diri

- Bisakah saya menggunakan identitas jumlah Abel tanpa memperlakukan jumlah tak hingga sebagai jumlah berhingga?
- Mengapa bobot monoton memungkinkan perkiraan yang tidak membutuhkan turunannya?
- Dapatkah saya membuktikan bahwa massa kernel tetap satu dan ekornya menghilang?
- Sudahkah saya membedakan limit titik demi titik dari limit integral?
- Mengapa $\ln(\sin x)$ perlu diperiksa konvergensinya sebelum dilakukan aljabar?
- Apakah saya ingat hubungan $\Gamma(n+1)=n!$?
- Bisakah saya membuktikan relasi Gamma dengan limit di kedua ujung, bukan simbol tak hingga yang dianggap nilai biasa?

## Kredit sumber dan batas cakupan

- **R4, Michael Spivak, *Calculus*, edisi keempat, Bab 19, hlm. 389 (latihan 26):** kernel kompak, kernel $h/(h^2+x^2)$ dan perkiraan ekor; dikembangkan ke kernel terpusat dan fungsi terbatas pada seluruh real. Hlm. 391–393 (latihan 35–36): Teorema Nilai Rata-rata kedua, penjumlahan parsial dan Lemma Abel; bukti umum di sini memakai perkiraan mesh yang eksplisit. Hlm. 394 (latihan 38–40): logaritma sinus, integrasi parsial tak wajar, Gamma dan relasi faktorial. Hlm. 397–398 (latihan 42–46): integral Gaussian, Dirichlet, Gamma setengah dan integral lain disediakan pada bagian berikutnya. Nilai Gamma setengah tidak dihitung sebelum pembuktian Gaussian.
- **R4, Bab 23 hlm. 495–496, latihan 22 dan Bab 24 hlm. 520,522:** Lemma Abel digunakan untuk uji Dirichlet/Abel, konvergensi seragam deret trigonometrik pada interval yang menjauhi titik khusus, serta Teorema Abel. Materi deret tersebut akan dibahas tersendiri. Bab 24 hlm. 499–506 dan 523–525 mendukung pembahasan perbedaan konvergensi titik demi titik dan seragam, pertukaran integral dan batas penggunaan kontrol ekor.
- **R4, Bab 21 hlm. 442–451 (khususnya 444–447):** integral Gamma pada bilangan bulat dipakai dalam pembuktian transendensi $e$. Kami menyediakan identitas faktorial dasarnya sekarang dan tidak mengklaim telah membuktikan transendensi tersebut.

Semua contoh, latihan dan evaluasi disusun mandiri. Bagian ini mencakup CII06.05–08.
