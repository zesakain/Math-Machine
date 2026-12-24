# CII 3.1 C — Evaluasi integrasi parsial dan pembatalan osilasi

Integrasi parsial memindahkan turunan dari satu faktor ke faktor lain. Ia berguna jika pemindahan itu membuat masalah lebih sederhana atau menghasilkan identitas yang dapat diselesaikan. Tidak berarti pilihan pertama selalu berhasil.

## 1. Petunjuk

Empat kelompok, enam soal masing-masing. Untuk antiturunan, beri domain dan konstanta per interval. Untuk integral tentu, pertahankan suku batas sampai terbukti lenyap. Pada integral osilasi, bedakan batas galat dari teorema konvergensi.

## 2. Soal utama

### A — Dasar produk dan pilihan faktor

**A1.** Turunkan $\int_a^b u v'\,dx=[uv]_a^b-\int_a^b u'v\,dx$ dari FTC. Nyatakan hipotesis sederhana yang cukup.

**A2.** Hitung $\int x e^{2x}dx$.

**A3.** Hitung $\int x^2\ln x\,dx$ pada $x\gt 0$.

**A4.** Hitung $\int\arctan(2x)\,dx$.

**A5.** Hitung $\int_1^e\ln x\,dx$ menggunakan bagian batas.

**A6.** Untuk $\int x\cos(x^2)dx$, apakah parts pilihan pertama yang baik? Selesaikan dengan metode lebih pendek.

### B — Pengulangan dan reduksi

**B1.** Hitung $\int x^3e^x dx$ menggunakan parts iteratif.

**B2.** Hitung $\int x^2\sin x\,dx$.

**B3.** Turunkan recurrence $I_n=\int x^n e^{ax}dx$ untuk integer nonnegatif $n$ dan $a\ne0$. Jelaskan apa yang terjadi jika $a=0$.

**B4.** Turunkan recurrence $J_n=\int(\ln x)^n dx$ pada $x\gt 0$, integer $n\ge1$, lalu hitung $J_3$.

**B5.** Temukan fungsi $F$ yang memenuhi $F''(x)=x^2$, $F(0)=F'(0)=0$, melalui integral berulang dan bentuk convolution.

**B6.** Gunakan parts untuk $\int_0^1 x e^{-x}dx$; jangan memakai simbol $C$ pada evaluasi definite.

### C — Siklik, fungsi invers dan cabang

**C1.** Hitung $\int e^{2x}\cos 3x\,dx$ melalui siklus atau verifikasi formula yang diturunkan.

**C2.** Hitung $\int e^{-x}\sin 2x\,dx$.

**C3.** Hitung $I=\int_0^{\pi/2} e^x\sin x\,dx$ melalui dua integral definite yang saling berhubungan.

**C4.** Mengapa menulis dua antiturunan masing-masing dengan konstanta berbeda, lalu memperlakukan konstanta itu seolah-olah sama dalam persamaan siklik, bisa membingungkan? Jelaskan cara yang sah.

**C5.** Buktikan formula $\int f^{-1}(y)dy=yf^{-1}(y)-F(f^{-1}(y))+C$ pada cabang yang sesuai, dengan $F'=f$.

**C6.** Gunakan formula itu untuk mencari $\int\ln y\,dy$ dengan $f(x)=e^x$, $y\gt 0$.

### D — Pembatalan osilasi dan batas

**D1.** Untuk $f\in C^1[a,b]$, buktikan $\int_a^b f(x)\sin(kx)\,dx=O(1/|k|)$ saat $|k|\to\infty$.

**D2.** Hitung $\int_0^\pi x\sin(nx)dx$ untuk integer $n\ge1$ dan periksa limit.

**D3.** Hitung $\int_0^1 x\cos(kx)dx$ untuk $k\ne0$, lalu nyatakan bound sederhana untuk $|k|\ge1$.

**D4.** Jelaskan bagaimana mengaproksimasi fungsi kontinu pada interval kompak dengan fungsi tangga untuk memperluas hasil Riemann–Lebesgue.

**D5.** Apakah dari $\int_a^b f(x)\sin(kx)dx\to0$ dapat disimpulkan bahwa $f(x)\sin(kx)\to0$ di semua titik? Berikan contoh.

**D6.** Mengapa menggunakan parts pada integral improper membutuhkan limit suku batas? Gunakan $\int_1^\infty x e^{-x}dx$ sebagai ilustrasi.

## 3. Tantangan opsional

**T1.** Buktikan formula parts berulang $m$ kali dengan sisa, lalu jelaskan kapan tabel benar-benar berhenti untuk polinomial.

**T2.** Turunkan formula umum

```math
\int e^{ax}\sin(bx)dx=
\frac{e^{ax}}{a^2+b^2}(a\sin bx-b\cos bx)+C
```

untuk $(a,b)\ne(0,0)$, termasuk perlakuan $a=0$ atau $b=0$.

**T3.** Buktikan untuk kontinu $f$ pada $[0,b]$, bahwa $F_m(x)=\int_0^x\frac{(x-t)^{m-1}}{(m-1)!}f(t)dt$ merupakan antiturunan berulang orde $m$ dengan nilai awal nol sampai orde $m-1$.

**T4.** Buktikan Riemann–Lebesgue untuk fungsi Riemann-integrabel $f$ pada interval berhingga dengan aproksimasi fungsi tangga dalam integral absolut (bukan hanya uniform approximation).

## 4. Pembahasan A

**A1.** Jika $u,v$ terdiferensialkan kontinu pada interval tertutup, aturan produk memberi $(uv)'=u'v+uv'$. Integralkan dan gunakan FTC:

```math
[uv]_a^b=\int_a^b u'v\,dx+\int_a^b uv'\,dx.
```

Pindahkan integral pertama. Hipotesis $C^1$ sederhana dan cukup, meski bukan syarat terlemah yang mungkin.

**A2.** Ambil $u=x$, $dv=e^{2x}dx$, $v=e^{2x}/2$, $du=dx$. Maka

```math
\int xe^{2x}dx=\frac{xe^{2x}}2-\frac{e^{2x}}4+C.
```

**A3.** Pilih $u=\ln x$, $dv=x^2dx$. Maka $v=x^3/3$, $du=dx/x$. Hasil

```math
\frac{x^3}{3}\ln x-\frac{x^3}{9}+C.
```

**A4.** Pilih $u=\arctan(2x)$, $dv=dx$. Lalu

```math
\int\arctan(2x)dx=x\arctan(2x)-\int\frac{2x}{1+4x^2}dx
=x\arctan(2x)-\frac14\ln(1+4x^2)+C.
```

Argumen log selalu positif.

**A5.** $[x\ln x]_1^e-\int_1^e1dx=e-(e-1)=1$.

**A6.** Aturan rantai terbalik lebih langsung: $u=x^2$, $du=2xdx$, hasil $\frac12\sin(x^2)+C$. Parts dengan $dv=\cos(x^2)dx$ memerlukan primitif yang tidak tersedia elementer; jadi pilihan itu tidak menyederhanakan.

## 5. Pembahasan B

**B1.** Turunkan polinomial berturut-turut dan integralkan $e^x$ berulang. Karena turunan keempat polinomial nol,

```math
\int x^3e^xdx=e^x(x^3-3x^2+6x-6)+C.
```

Turunan ekspresi dalam kurung plus dirinya menghasilkan $x^3$.

**B2.** Satu langkah memberi $-x^2\cos x+2\int x\cos x\,dx$. Integral kecil $x\sin x+\cos x$. Maka $-x^2\cos x+2x\sin x+2\cos x+C$.

**B3.** Pilih $u=x^n$, $dv=e^{ax}dx$, sehingga

```math
I_n=\frac{x^ne^{ax}}a-\frac{n}{a}I_{n-1},\qquad I_0=\frac{e^{ax}}a.
```

Identitas dipahami up to constant, atau tetapkan semua primitif pada titik dasar dengan suku batas yang konsisten. Jika $a=0$, integrand $x^n$ dan antiturunan $x^{n+1}/(n+1)+C$; formula pembagian oleh $a$ tidak sah.

**B4.** $u=(\ln x)^n$, $dv=dx$ memberi $x(\ln x)^n-nJ_{n-1}$, $J_0=x$. Oleh sebab itu

```math
J_3=x\big((\ln x)^3-3(\ln x)^2+6\ln x-6\big)+C.
```

**B5.** Pertama $F'(x)=\int_0^x t^2dt=x^3/3$. Kemudian $F=x^4/12$. Bentuk convolution

```math
F(x)=\int_0^x(x-t)t^2dt
=x\frac{x^3}{3}-\frac{x^4}{4}=\frac{x^4}{12}.
```

Keduanya memenuhi initial conditions, dan selisih dua solusi mempunyai turunan kedua nol serta nilai awal nol, sehingga identik.

**B6.** Pilih $u=x$, $dv=e^{-x}dx$, $v=-e^{-x}$. Maka

```math
\int_0^1xe^{-x}dx=[-xe^{-x}]_0^1+\int_0^1e^{-x}dx
=1-\frac2e.
```

## 6. Pembahasan C

**C1.** Formula untuk cosine dengan $a=2,b=3$ adalah

```math
\int e^{2x}\cos3x\,dx
=\frac{e^{2x}}{13}(2\cos3x+3\sin3x)+C.
```

Verifikasi: saat diferensiasi, suku sinus saling batal, koefisien cosine menjadi $4+9=13$.

**C2.** Gunakan $a=-1,b=2$. Hasil

```math
\frac{e^{-x}}5(-\sin2x-2\cos2x)+C.
```

Turunannya $e^{-x}\sin2x$.

**C3.** Tetapkan $I=\int_0^{\pi/2}e^x\sin x dx$, $J=\int_0^{\pi/2}e^x\cos x dx$. Parts dengan faktor $e^x$ diintegralkan memberi

```math
I=[e^x\sin x]_0^{\pi/2}-J=e^{\pi/2}-J,
\quad J=[e^x\cos x]_0^{\pi/2}+I=-1+I.
```

Substitusi menghasilkan $2I=e^{\pi/2}+1$, jadi $I=(e^{\pi/2}+1)/2$.

**C4.** Antiturunan merupakan kelas fungsi yang berbeda konstanta. Jika menulis dua identitas dengan konstanta yang berbeda tanpa memperhatikan relasinya, mengeliminasi simbol integral dapat tampak memberi identitas tidak konsisten. Gunakan integral definite dengan titik dasar sama, atau kerjakan identitas modulo konstanta dan tambahkan satu konstanta akhir yang bebas. Selalu periksa dengan turunan.

**C5.** Definisikan $h=f^{-1}$ pada cabang dengan inverse differentiable. Turunkan ekspresi kandidat:

```math
\frac{d}{dy}\big(yh(y)-F(h(y))\big)
=h(y)+yh'(y)-f(h(y))h'(y)=h(y).
```

Syarat $f(h(y))=y$, sehingga suku terakhir membatalkan yang tengah. Ini berlaku ketika rantai sah pada interval yang dipilih.

**C6.** $f(x)=e^x$, $F(x)=e^x$, $h(y)=\ln y$ untuk $y\gt 0$. Formula memberi $y\ln y-e^{\ln y}+C=y\ln y-y+C$.

## 7. Pembahasan D

**D1.** Untuk $k\ne0$, parts dengan $v=-\cos(kx)/k$ memberikan

```math
\int_a^b f(x)\sin(kx)dx
=\left[-\frac{f(x)\cos(kx)}k\right]_a^b+
\frac1k\int_a^b f'(x)\cos(kx)dx.
```

Nilai absolut paling tinggi $(|f(a)|+|f(b)|+\int_a^b|f'|dx)/|k|$. Pembilang konstan terhadap $k$, sehingga bound yang diminta.

**D2.** Dengan formula D1 dan integral $\cos(nx)$ pada $[0,\pi]$ yang nol,

```math
\int_0^\pi x\sin(nx)dx=-\frac{\pi(-1)^n}{n}.
```

Limit nol.

**D3.** Parts memberi

```math
\int_0^1x\cos(kx)dx
=\frac{\sin k}{k}+\frac{\cos k-1}{k^2}.
```

Untuk $|k|\ge1$, nilai absolut paling tinggi $1/|k|+2/k^2\le3/|k|$.

**D4.** Kontinuitas pada kompak memberi uniform continuity. Buat partisi cukup halus sehingga ada fungsi tangga $s$ dengan $\sup|f-s|\lt \epsilon/(2(b-a))$. Integral dari $s\sin(kx)$ adalah penjumlahan berhingga integral sinus pada subinterval, masing-masing menuju nol dengan bound $O(1/|k|)$. Sementara selisih dari $f$ dibatasi oleh $\int|f-s|dx\lt \epsilon/2$. Untuk $|k|$ cukup besar, kontribusi $s$ juga kurang dari $\epsilon/2$, jadi hasil $f$ menuju nol. Tidak menyatakan laju universal $1/k$ untuk semua fungsi kontinu.

**D5.** Tidak. Ambil $f=1$ pada $[0,\pi]$. Integral $\sin(kx)$ menuju nol, tetapi di $x=\pi/2$ untuk integer $k=1,2,3,\ldots$, nilainya bergantian $1,0,-1,0$ dan tidak memiliki limit nol. Pembatalan integral tidak sama dengan pointwise convergence.

**D6.** Definisikan integral sebagai limit $R\to\infty$. Pada interval hingga,

```math
\int_1^Rxe^{-x}dx=[-xe^{-x}]_1^R+\int_1^R e^{-x}dx.
```

Karena $Re^{-R}\to0$, suku batas sah dihapus pada limit, bukan sebelum diperiksa. Hasil $e^{-1}+e^{-1}=2/e$.

## 8. Pembahasan tantangan

**T1.** Ambil $v_j$ sebagai antiturunan ke-$j$ dari $v_0$, dan $u^{(j)}$ turunan ke-$j$ dari $u$. Formula berulang untuk $\int uv_0$:

```math
\int uv_0=
\sum_{j=0}^{m-1}(-1)^ju^{(j)}v_{j+1}
+(-1)^m\int u^{(m)}v_m.
```

Bukti induksi: kasus $m=1$ ialah parts biasa. Terapkan parts pada integral sisa menggunakan derivative dari $u^{(m)}$ dan antiturunan $v_{m+1}$. Tanda suku baru dan sisa bergantian. Jika $u$ polinomial degree $d$, pilih $m\gt d$; lalu $u^{(m)}=0$ dan sisa hilang. Fungsi algebraic nonpolinomial seperti $\sqrt x$ tidak selalu berhenti.

**T2.** Untuk $a,b$ nonzero, dua parts memberi persamaan linear antara $\int e^{ax}\sin bx$ dan $\int e^{ax}\cos bx$ modulo konstanta. Eliminasi memberi formula soal. Cara verifikasi yang mencakup semua kasus nonzero pair sekaligus ialah diferensiasi langsung:

```math
\frac{d}{dx}\left[e^{ax}(a\sin bx-b\cos bx)\right]
=(a^2+b^2)e^{ax}\sin bx.
```

Jika $a=0,b\ne0$, hasil $-\cos bx/b+C$. Jika $b=0,a\ne0$, integrand nol dan formula memberi konstanta. Jika keduanya nol, integrand nol; jangan pakai pembagi $a^2+b^2=0$.

**T3.** Untuk $m=1$, $F_1=\int_0^x f(t)dt$ dan FTC memberi $F_1'=f$, $F_1(0)=0$. Untuk $m\gt 1$, diferensiasikan kernel terhadap $x$. Batas atas memberikan suku nol karena $(x-x)^{m-1}=0$. Maka $F_m'=F_{m-1}$. Dengan induksi, turunan ke-$m$ ialah $f$; turunan sebelumnya bernilai nol di nol karena seluruh integral batas sama. Diferensiasi dalam kasus polinomial kernel ini dapat diperoleh dari ekspansi binomial hingga dan aturan produk/FTC, sehingga tidak membutuhkan asumsi umum pertukaran integral dan derivative.

**T4.** Karena $f$ Riemann-integrabel, pilih partisi dengan jumlah Darboux atas dan bawah berbeda kurang dari $\epsilon/2$. Ambil fungsi tangga $s$ dari nilai infimum pada setiap subinterval (nilai endpoint dapat diatur tanpa memengaruhi integral). Maka $\int_a^b|f-s|dx\lt \epsilon/2$. Untuk setiap subinterval $[p,q]$, integral $\sin(kx)$ paling tinggi $2/|k|$ dalam nilai absolut. Karena $s$ memiliki jumlah langkah berhingga, $\int s(x)\sin(kx)dx\to0$. Gabungkan dengan bound selisih $\int|f-s|\cdot|\sin(kx)|dx\le\int|f-s|dx$. Hasilnya integral $f$ menuju nol. Bukti cosine analog. Ini tidak menyatakan bahwa setiap fungsi pointwise integrable yang takbounded memenuhi theorem tanpa kerangka integral tambahan.

## 9. Gerbang penguasaan dan kredit

Target 77/96 poin dan 17/24 pada tiap kelompok. Jika belum mampu menjelaskan pemindahan derivative dan suku batas, ulangi teorema awal. Jika gagal siklik atau recurrence, tetapkan titik dasar agar konstanta tidak membingungkan.

Kredit R6 Zegarelli Bab 6 hlm.135–150, R4 Spivak Ch19 hlm.363–398 (khususnya bagian parts, recurrence, convolution dan osilasi), R3 Thompson–Gardner XX–XXI hlm.227–242. Semua soal dan solusi orisinal; sumber memakai heuristic/tabel dan beberapa batas perlu hipotesis eksplisit. Lemma Riemann–Lebesgue dibuktikan tanpa mengklaim seluruh teori Fourier.
