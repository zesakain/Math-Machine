# Bab 21.1 C — Evaluasi persamaan diferensial skalar dan persamaan gelombang

Setiap persamaan diferensial menghubungkan fungsi yang belum diketahui dengan satu atau lebih turunannya. Pada latihan berikut, tujuan pertama bukan mencari sebuah rumus, tetapi mengenali tipe persamaan, memilih interval, dan menentukan apakah suatu manipulasi menghilangkan solusi tertentu. Setelah memperoleh calon solusi, masukkan kembali ke persamaan dan data awal.

## 1. Petunjuk

Kerjakan kelompok A–D dengan memperlihatkan pemisahan variabel, faktor integrasi, fungsi potensial, atau persamaan karakteristik yang digunakan. Pada persamaan gelombang, jelaskan sebelum menghitung bagaimana dua fungsi satu variabel merepresentasikan gerak dua arah.

## 2. Soal utama

### A — Klasifikasi dan pemisahan variabel

**A1.** Klasifikasikan $y''+3xy'=x^2$ menurut orde, linearitas, dan apakah ODE atau PDE.

**A2.** Klasifikasikan $u_t=u_{xx}+u^2$ menurut orde dan linearitas.

**A3.** Selesaikan $y'=3y$ dengan $y(0)=-2$.

**A4.** Selesaikan $y'=y(2-y)$ untuk $y(0)=1$. Sebutkan terlebih dahulu semua solusi ekuilibrium.

**A5.** Selesaikan $y'=x/y$ untuk $y(0)=-2$ pada interval yang memuat nol.

**A6.** Apakah semua solusi $y'=\sqrt{|y|}$ dengan $y(0)=0$ identik nol? Buat dua solusi berbeda dan jelaskan mengapa tidak melanggar teorema keunikan biasa.

### B — Persamaan linear orde satu

**B1.** Selesaikan $y'+2y=6$ dengan $y(0)=1$.

**B2.** Selesaikan $y'+xy=x$ pada seluruh garis real. Nyatakan keluarga solusi.

**B3.** Selesaikan $y'+(1/x)y=x$ dengan $y(1)=0$ pada interval maksimal yang memuat titik awal.

**B4.** Selesaikan $y'-y=2$ dengan $y(0)=0$. Apakah solusi menuju ekuilibrium?

**B5.** Selesaikan $y'+2y=\cos t$ dengan $y(0)=0$. Identifikasi solusi periodik khusus dan bagian transien.

**B6.** Buktikan bahwa dua solusi berbeda dari persamaan linear $y'+p(t)y=q(t)$ pada interval terhubung tidak dapat bersilangan.

### C — Persamaan eksak dan faktor integrasi

**C1.** Periksa eksak atau tidak: $(2xy+3)\,dx+(x^2+2y)\,dy=0$.

**C2.** Temukan fungsi potensial dan keluarga kurva solusi dari C1.

**C3.** Apakah $y\,dx-x\,dy=0$ eksak pada seluruh bidang? Jika tidak, cari faktor integrasi yang hanya tergantung $x$ pada domain $x\ne0$.

**C4.** Selesaikan $(y^2+x)\,dx+2xy\,dy=0$, dengan mencari potensial jika persamaan eksak.

**C5.** Untuk bentuk diferensial $M\,dx+N\,dy$, turunkan kondisi agar faktor integrasi $\mu$ yang hanya bergantung $y$ dapat digunakan (pada daerah $M\ne0$).

**C6.** Mengapa kondisi $M_y=N_x$ saja tidak menjamin adanya potensial global pada setiap domain terbuka? Berikan contoh pada bidang berlubang.

### D — Orde dua dan gelombang

**D1.** Selesaikan $y''-5y'+6y=0$ dengan $y(0)=0,y'(0)=1$.

**D2.** Selesaikan $y''+4y'+4y=0$ dengan $y(0)=1,y'(0)=0$.

**D3.** Selesaikan $y''+9y=0$ dengan $y(0)=2,y'(0)=3$.

**D4.** Untuk D3, buktikan bahwa kuantitas $(y')^2+9y^2$ konstan, lalu hitung nilainya.

**D5.** Klasifikasikan redaman persamaan $y''+2b y'+4y=0$ untuk $b\gt 0$ berdasarkan akar karakteristik. Kapan solusi berosilasi? Kapan terjadi akar ganda?

**D6.** Selesaikan $u_{tt}=4u_{xx}$ pada garis real dengan $u(x,0)=x^2$ dan $u_t(x,0)=0$.

## 3. Tantangan opsional

**T1.** Untuk $y'=y^2$, telaah semua solusi dengan data awal $y(0)=a$ dan interval maksimal. Jelaskan mengapa koefisien yang halus tidak menjamin solusi bertahan untuk seluruh waktu.

**T2.** Selesaikan $y''+4y=\cos 2t$ dengan data awal nol. Jelaskan mengapa ansatz kombinasi sinus-kosinus biasa gagal dan faktor $t$ muncul.

**T3.** Buktikan rumus d'Alembert untuk data $u(x,0)=f(x)$ dan $u_t(x,0)=g(x)$ pada garis real, dengan kecepatan $c\gt 0$. Nyatakan regularitas data yang cukup bagi solusi klasik.

**T4.** Pada domain $\mathbb R^2\setminus\{0\}$, periksa bahwa

```math
\omega=\frac{-y\,dx+x\,dy}{x^2+y^2}
```

memenuhi kondisi lokal eksak, tetapi tidak mempunyai potensial tunggal global. Gunakan integral pada lingkaran satuan.

## 4. Pembahasan A

**A1.** Ini ODE karena fungsi $y$ hanya memiliki satu variabel bebas $x$. Orde dua karena turunan tertinggi ialah $y''$. Persamaan linear karena $y$ dan turunannya hanya muncul berpangkat satu dan tidak saling dikalikan; koefisien $3x$ bergantung pada variabel bebas, bukan pada fungsi yang belum diketahui.

**A2.** Ini PDE orde dua karena ada dua variabel bebas dan turunan tertinggi $u_{xx}$. Suku $u^2$ membuatnya nonlinier.

**A3.** Jika $y\ne0$, integrasi $y'/y=3$ memberi $\log|y|=3x+C$, sehingga $y=Ae^{3x}$. Solusi nol juga termasuk ketika $A=0$. Data awal $A=-2$, maka $y=-2e^{3x}$.

**A4.** Solusi ekuilibrium $y=0,2$. Pada daerah $0\lt y\lt2$, pisahkan dan uraikan pecahan.

```math
\frac{1}{y(2-y)}=\frac12\left(\frac1y+\frac1{2-y}\right).
```

Integrasi memberi $\log(y/(2-y))=2x+C$. Data awal menghasilkan $C=0$, jadi

```math
y=\frac{2e^{2x}}{1+e^{2x}}.
```

Rumus ini berlaku untuk seluruh real, dan turunannya memenuhi persamaan. Solusi ekuilibrium tidak boleh hilang akibat pembagian.

**A5.** Domain persamaan mengecualikan $y=0$. Kalikan dengan $y$ dan integrasikan:

```math
\frac{y^2}{2}=\frac{x^2}{2}+C,\qquad y^2=x^2+4.
```

Data awal negatif memilih $y=-\sqrt{x^2+4}$, yang tidak pernah nol. Interval maksimalnya seluruh garis real.

**A6.** Solusi pertama $y(t)=0$ untuk semua $t$. Solusi kedua ialah $y(t)=0$ untuk $t\le0$ dan $y(t)=t^2/4$ untuk $t\gt 0$. Turunan di titik sambung nol, sehingga persamaan terpenuhi.

Fungsi ruas kanan $f(y)=\sqrt{|y|}$ tidak Lipschitz lokal di sekitar $y=0$, karena $\sqrt{|y|}/|y|=1/\sqrt{|y|}$ tak terbatas ketika $y\to0$. Hipotesis teorema keunikan standar tidak terpenuhi.

## 5. Pembahasan B

**B1.** Faktor integrasi $e^{2t}$ jika variabel bebas ditulis $t$. Setelah dikalikan,

```math
(e^{2t}y)'=6e^{2t}.
```

Integrasi memberi $y=3+Ce^{-2t}$. Data awal $C=-2$, jadi $y=3-2e^{-2t}$.

**B2.** Faktor integrasi $e^{x^2/2}$. Persamaan menjadi

```math
(e^{x^2/2}y)'=xe^{x^2/2}.
```

Ruas kanan adalah turunan $e^{x^2/2}$. Maka $y=1+Ce^{-x^2/2}$ untuk setiap $x\in\mathbb R$.

**B3.** Koefisien $1/x$ singular di nol. Interval maksimal yang memuat $1$ ialah $(0,\infty)$. Faktor integrasi dapat digunakan sebagai $x$.

```math
(xy)'=x^2,\qquad xy=\frac{x^3}{3}+C.
```

Data $y(1)=0$ memberi $C=-1/3$, sehingga $y=x^2/3-1/(3x)$.

**B4.** Solusi ekuilibrium ialah $-2$. Persamaan memberi $y=-2+Ce^t$. Data awal $C=2$. Maka $y(t)=-2+2e^t\to+\infty$ saat $t\to+\infty$, bukan menuju ekuilibrium. Tanda koefisien transien menentukan stabilitas.

**B5.** Coba fungsi khusus $y_p=A\cos t+B\sin t$. Koefisien memberi

```math
B+2A=1,\qquad -A+2B=0.
```

Jadi $A=2/5,B=1/5$. Solusi homogen $Ce^{-2t}$, dan data awal memberi $C=-2/5$.

```math
y=\frac25\cos t+\frac15\sin t-\frac25e^{-2t}.
```

Dua suku trigonometrik adalah solusi periodik khusus; suku eksponensial adalah transien yang menghilang.

**B6.** Bila $y_1,y_2$ adalah solusi, selisih $w=y_1-y_2$ memenuhi $w'+pw=0$. Pada interval dengan $p$ kontinu,

```math
w(t)=w(t_0)\exp\left(-\int_{t_0}^t p(s)\,ds\right).
```

Faktor eksponensial selalu positif. Jika $w(t_0)\ne0$, selisih tidak dapat nol di titik lain. Bila keduanya bertemu pada satu titik, rumus menunjukkan keduanya identik pada interval tersebut.

## 6. Pembahasan C

**C1.** Dengan $M=2xy+3$ dan $N=x^2+2y$, didapat $M_y=2x=N_x$. Kedua komponen halus pada seluruh bidang, sehingga persamaan eksak pada domain sederhana ini.

**C2.** Integrasikan $M$ terhadap $x$:

```math
\Phi(x,y)=x^2y+3x+h(y).
```

Diferensiasi terhadap $y$ dan cocokkan dengan $N$. Maka $x^2+h'(y)=x^2+2y$, sehingga $h(y)=y^2$. Keluarga solusi berupa kurva level $x^2y+3x+y^2=C$. Di titik regular kurva, hubungan ini menghasilkan solusi lokal; jika kurva gagal menjadi grafik $y(x)$, deskripsi implisit tetap perlu diperhatikan.

**C3.** $M_y=1$, sementara $N_x=-1$. Untuk faktor $\mu(x)$, syarat eksak adalah $\mu M_y=\mu' N+\mu N_x$. Dengan $N=-x$,

```math
\frac{\mu'}{\mu}=\frac{M_y-N_x}{N}=-\frac2x.
```

Pilih $\mu=1/x^2$. Bentuk baru $y\,dx/x^2-dy/x$ adalah diferensial $-y/x$. Maka solusi $y=Cx$ pada masing-masing interval yang mengecualikan nol.

**C4.** $M_y=2y=N_x$. Potensial dari integrasi $M$ terhadap $x$ adalah $xy^2+x^2/2$ dan turunannya terhadap $y$ memang $2xy$. Maka solusi level

```math
xy^2+\frac{x^2}{2}=C.
```

**C5.** Agar eksak, turunan silang $\partial_y(\mu M)=\partial_x(\mu N)$. Karena $\mu=\mu(y)$, ini berarti

```math
\mu'M+\mu M_y=\mu N_x.
```

Maka $\mu'/\mu=(N_x-M_y)/M$. Agar dapat diintegralkan sebagai fungsi $y$ saja, ruas kanan harus hanya bergantung $y$ pada daerah yang sedang diperiksa. Pilih faktor tak nol $\mu(y)=\exp\int r(y)\,dy$.

**C6.** Ketaksamaan topologis global bukan bagian dari perhitungan turunan lokal. Pada bidang tanpa origin, bentuk sudut $\omega=(-y\,dx+x\,dy)/(x^2+y^2)$ memenuhi kesamaan turunan silang, tetapi integralnya mengelilingi lingkaran satuan adalah $2\pi\ne0$. Jika potensial tunggal global ada, integral sepanjang setiap lintasan tertutup harus nol. Bukti lengkap pada T4.

## 7. Pembahasan D

**D1.** Persamaan karakteristik $(r-2)(r-3)=0$. Solusi $y=Ae^{2t}+Be^{3t}$. Data awal memberi $A+B=0$ dan $2A+3B=1$, sehingga $A=-1,B=1$. Hasil $y=e^{3t}-e^{2t}$.

**D2.** Akar ganda $r=-2$. Solusi $(A+Bt)e^{-2t}$. Data awal meminta $A=1$ dan $B-2A=0$. Maka $y=(1+2t)e^{-2t}$.

**D3.** Akar karakteristik $\pm3i$. Solusi real $y=A\cos3t+B\sin3t$. Data awal memberi $A=2$ dan $3B=3$. Jadi $y=2\cos3t+\sin3t$.

**D4.** Diferensiasi energi kuadrat menghasilkan

```math
\frac{d}{dt}\left((y')^2+9y^2\right)
=2y'(y''+9y)=0.
```

Nilainya dari data awal adalah $3^2+9(2^2)=45$. Energi ini konstan karena tidak ada redaman atau gaya paksa.

**D5.** Akar $r=-b\pm\sqrt{b^2-4}$. Untuk $0\lt b\lt2$, akar kompleks konjugat, sehingga solusi memiliki faktor osilasi yang teredam eksponensial. Pada $b=2$, akar ganda $-2$ dan solusi berbentuk $(A+Bt)e^{-2t}$. Untuk $b\gt 2$, kedua akar real negatif dan tidak ada frekuensi osilasi intrinsik. Solusi nol tidak berosilasi pada kasus mana pun.

**D6.** Kecepatan gelombang $c=2$. Data kecepatan awal nol memberi

```math
u(x,t)=\frac{(x-2t)^2+(x+2t)^2}{2}=x^2+4t^2.
```

Verifikasi: $u_{tt}=8$ dan $4u_{xx}=8$, sedangkan $u(x,0)=x^2,u_t(x,0)=0$.

## 8. Pembahasan tantangan

**T1.** Jika $a=0$, solusi unik nol. Bila $a\ne0$, integrasi $y'/y^2=1$ memberi $-1/y=t+C$, sehingga

```math
y(t)=\frac{a}{1-at}.
```

Untuk $a\gt 0$, interval maksimal memuat nol ialah $(-\infty,1/a)$. Untuk $a\lt 0$, interval maksimal $(1/a,\infty)$. Ketika penyebut menuju nol, modulus solusi menuju tak hingga. Fungsi ruas kanan $y^2$ halus di setiap titik, sehingga memberikan keberadaan dan keunikan lokal, tetapi bukan jaminan bahwa solusi tetap terbatas dalam interval waktu berhingga.

**T2.** Solusi homogen $A\cos2t+B\sin2t$. Bentuk pemaksaan $\cos2t$ sudah menjadi anggota keluarga homogen, sehingga operator $D^2+4$ terhadap ansatz sinus-kosinus biasa menghasilkan nol. Coba $Ct\sin2t$. Hitung

```math
(D^2+4)(t\sin2t)=4\cos2t.
```

Pilih $C=1/4$. Data awal nol langsung dipenuhi oleh fungsi khusus tersebut, maka $y=t\sin2t/4$. Amplitudo tidak dibatasi karena resonansi dalam sistem tanpa redaman.

**T3.** Tetapkan $\xi=x-ct,\eta=x+ct$. Untuk $u(x,t)=U(\xi,\eta)$, aturan rantai memberi

```math
u_{tt}-c^2u_{xx}=-4c^2U_{\xi\eta}.
```

Maka $U_{\xi\eta}=0$ dan pada seluruh bidang dapat ditulis $U=F(\xi)+G(\eta)$. Data awal meminta

```math
F(x)+G(x)=f(x),\qquad -cF'(x)+cG'(x)=g(x).
```

Diferensiasi persamaan pertama, gabungkan, lalu integrasikan. Hasil umum ialah

```math
u(x,t)=\frac{f(x-ct)+f(x+ct)}2+\frac1{2c}\int_{x-ct}^{x+ct}g(s)\,ds.
```

Jika $f$ dua kali terdiferensialkan kontinu dan $g$ sekali terdiferensialkan kontinu, semua turunan yang diperlukan ada dan formula merupakan solusi klasik. Pada domain berbatas, syarat batas tambahan dapat mengubah representasi.

**T4.** Tulis $M=-y/(x^2+y^2)$ dan $N=x/(x^2+y^2)$. Perhitungan memberikan

```math
M_y=\frac{y^2-x^2}{(x^2+y^2)^2}=N_x.
```

Parametrisasi lingkaran satuan $x=\cos t,y=\sin t$ dengan $0\le t\le2\pi$. Substitusi menghasilkan $\omega=dt$. Jadi integral lingkaran ialah $2\pi$. Bila $\omega=d\Phi$ secara global, integral tersebut akan sama dengan perubahan $\Phi$ dari titik awal ke titik akhir, yaitu nol karena kedua titik sama. Kontradiksi.

## 9. Gerbang penguasaan dan sumber

Lulus bila pembaca dapat memilih metode berdasarkan klasifikasi, memeriksa ekuilibrium sebelum membagi, menentukan interval maksimal, menurunkan faktor integrasi dan potensial, membedakan solusi homogen/khusus, serta membuktikan rumus gelombang melalui perubahan koordinat. Jangan menyamakan keunikan lokal dengan keberadaan global.

Rujukan akademik: Mark Zegarelli, *Calculus II For Dummies*, Ch15 hlm.327–340; Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, XVI, XXI hlm.184–190 dan 235–248. Semua soal disusun orisinal, dengan pembahasan untuk keluarga yang benar-benar dibaca dari sumber. Pembahasan bentuk eksak pada domain berlubang memperjelas syarat topologis yang penting.
