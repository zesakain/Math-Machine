# Bab 4.1 C — Evaluasi integral trigonometri dan substitusi trigonometri serta hiperbolik

Tujuan bab ini ialah memilih identitas dengan sadar. Ketika pangkat ganjil muncul, kita sering dapat menyisakan faktor turunan; ketika akar kuadrat mengandung bentuk Pythagoras, pilihan parameter dan cabang menjadi penting. Evaluasi ini meminta Anda memeriksa keduanya.

## 1. Petunjuk

Empat kelompok, enam soal masing-masing. Semua antiturunan harus diberi domain yang relevan dan diuji dengan diferensiasi. Apabila dua antiturunan berbeda bentuk, tidak langsung berarti salah: bandingkan turunannya pada interval yang sama.

## 2. Soal utama

### A — Primitif dan pangkat sinus/kosinus

**A1.** Hitung $\int \tan x\,dx$ dan $\int\cot x\,dx$. Jelaskan mengapa log absolut diperlukan.

**A2.** Hitung $\int\sin^3 x\cos^2 x\,dx$.

**A3.** Hitung $\int\cos^3 x\sin^4 x\,dx$.

**A4.** Hitung $\int_0^{\pi/2}\sin^2 x\cos^2 x\,dx$ melalui identitas setengah sudut.

**A5.** Hitung $\int\sin 3x\cos 5x\,dx$.

**A6.** Hitung $\int\sin 4x\sin 4x\,dx$. Mengapa formula product-to-sum untuk frekuensi berbeda tidak boleh langsung digunakan jika menghasilkan pembagi nol?

### B — Tangent, secant, cotangent dan cosecant

**B1.** Hitung $\int\tan^3 x\,dx$.

**B2.** Hitung $\int\tan^2 x\sec^4 x\,dx$.

**B3.** Hitung $\int\sec^3 x\,dx$ dari parts.

**B4.** Hitung $\int\cot^3 x\,dx$ pada interval tempat $\sin x\ne0$.

**B5.** Hitung $\int\csc^3 x\,dx$ melalui recurrence atau parts dengan tanda yang benar.

**B6.** Hitung $\int \tan^3x\sec^3x\,dx$ dengan menyisakan $\sec x\tan x$.

### C — Akar dan cabang

**C1.** Hitung $\int \frac{dx}{\sqrt{25-4x^2}}$ pada $|x|\lt 5/2$.

**C2.** Hitung $\int\sqrt{9-x^2}\,dx$ pada $-3\lt x\lt 3$.

**C3.** Hitung $\int\frac{dx}{(x^2+16)^{3/2}}$ melalui trig substitution, lalu verifikasi.

**C4.** Hitung $\int\frac{dx}{\sqrt{x^2-9}}$ pada kedua komponen $|x|\gt 3$. Beri formula yang sesuai tanda atau log absolut.

**C5.** Mengapa mengganti $\sqrt{x^2-9}$ dengan $3\tan\theta$ setelah memilih $x=3\sec\theta$ tidak berlaku sembarang cabang? Berikan satu cabang positif dan satu negatif yang membuat tanda jelas.

**C6.** Hitung $\int_0^{\sqrt3}\frac{dx}{1+x^2}$ dengan $x=\tan\theta$.

### D — Rasionalisasi dan hiperbolik

**D1.** Hitung $\int\frac{dx}{\sqrt{(x-2)^2+4}}$ menggunakan substitusi hiperbolik.

**D2.** Hitung $\int\sqrt{x^2+1}\,dx$ menggunakan $x=\sinh t$.

**D3.** Hitung $\int\frac{dx}{2+\cos x}$ menggunakan $t=\tan(x/2)$ pada cabang $-\pi\lt x\lt \pi$.

**D4.** Hitung $\int\frac{\sin x}{3+\cos x}dx$. Apakah perlu substitusi rasional $t=\tan(x/2)$?

**D5.** Derivasikan $\operatorname{arsinh}x=\ln(x+\sqrt{x^2+1})$ dari definisi $\sinh t=(e^t-e^{-t})/2$.

**D6.** Turunkan formula $\int\frac{dx}{\sqrt{x^2+a^2}}=\operatorname{arsinh}(x/a)+C$ untuk $a\gt 0$, lalu tulis bentuk log dan jelaskan konstanta.

## 3. Tantangan opsional

**T1.** Turunkan recurrence $I_n=\int\sin^n x\,dx$ bagi integer $n\ge2$. Nyatakan base case.

**T2.** Turunkan recurrence $S_n=\int\sec^n x\,dx$ bagi integer $n\ge2$ pada interval $\cos x\ne0$, lalu hitung $S_5$ dengan base case yang tepat.

**T3.** Hitung $\int\sqrt{x^2-a^2}\,dx$ pada $x\gt a$, $a\gt 0$, menggunakan hiperbolik. Tuliskan juga bagaimana memperluas formula ke cabang $x\lt -a$ tanpa kesalahan tanda.

**T4.** Buktikan identitas rasional $\sin x=2t/(1+t^2)$, $\cos x=(1-t^2)/(1+t^2)$, $dx=2dt/(1+t^2)$ dengan $t=\tan(x/2)$. Jelaskan mengapa cabang dan titik $x=(2k+1)\pi$ perlu diperhatikan.

## 4. Pembahasan A

**A1.** Karena $\tan x=\sin x/\cos x$, pilih $u=\cos x$ dengan $du=-\sin xdx$. Hasil $-\ln|\cos x|+C$. Untuk cotangent, $\ln|\sin x|+C$. Pada interval yang tidak melintasi akar penyebut, fungsi dalam log bisa positif atau negatif, sehingga gunakan abs kecuali tanda telah diketahui.

**A2.** Sisakan satu $\sin x$ dan gunakan $\sin^2x=1-\cos^2x$. Pilih $u=\cos x$, $du=-\sin xdx$.

```math
-\int(1-u^2)u^2du=-\frac{u^3}{3}+\frac{u^5}{5}+C.
```

Kembalikan $u=\cos x$.

**A3.** Sisakan satu $\cos x$, gunakan $\cos^2x=1-\sin^2x$, pilih $u=\sin x$. Hasil $u^5/5-u^7/7+C$.

**A4.** $\sin^2x\cos^2x=\frac14\sin^2 2x=\frac18(1-\cos4x)$. Integral dari nol ke $\pi/2$ ialah $\pi/16$, karena sinus di kedua ujung nol.

**A5.** Product-to-sum memberi $\sin3x\cos5x=(\sin8x-\sin2x)/2$. Antiturunan $-\cos8x/16+\cos2x/4+C$.

**A6.** Gunakan $\sin^2 4x=(1-\cos8x)/2$, sehingga $x/2-\sin8x/16+C$. Dalam product-to-sum, frekuensi beda nol memberi $\cos0=1$, yang harus diintegralkan sebagai konstanta, bukan dibagi nol.

## 5. Pembahasan B

**B1.** $\tan^3x=\tan x(\sec^2x-1)$. Suku pertama memberi $\tan^2x/2$, suku kedua $-\int\tan xdx=+\ln|\cos x|$. Hasil $\tan^2x/2+\ln|\cos x|+C$.

**B2.** Sisakan $\sec^2x$ sebagai turunan tangent. Gunakan $u=\tan x$, $\sec^2x=1+u^2$. Maka $\int u^2(1+u^2)du=u^3/3+u^5/5+C$.

**B3.** Pilih $u=\sec x$, $dv=\sec^2x dx$. Maka

```math
I=\sec x\tan x-\int\sec x\tan^2x\,dx
=\sec x\tan x-I+\int\sec x\,dx.
```

Jadi $I=\frac12\sec x\tan x+\frac12\ln|\sec x+\tan x|+C$.

**B4.** $\cot^3x=\cot x(\csc^2x-1)$. Karena turunan $\cot x$ adalah $-\csc^2x$, hasil $-\cot^2x/2-\ln|\sin x|+C$.

**B5.** Pilih $u=\csc x$, $dv=\csc^2x dx$, sehingga $v=-\cot x$, $du=-\csc x\cot x\,dx$. Maka $I=-\csc x\cot x-\int\csc x\cot^2x\,dx=-\csc x\cot x-I+\int\csc x dx$. Hasil

```math
I=-\frac12\csc x\cot x+\frac12\ln|\csc x-\cot x|+C.
```

**B6.** Sisakan $\sec x\tan x\,dx$. Dengan $u=\sec x$, $\tan^2x=u^2-1$, faktor sisanya $\tan^2x\sec^2x=u^4-u^2$. Hasil $u^5/5-u^3/3+C$.

## 6. Pembahasan C

**C1.** Pilih $x=(5/2)\sin\theta$ pada $-\pi/2\lt \theta\lt \pi/2$. Maka penyebut $5\cos\theta$ dan $dx=(5/2)\cos\theta\,d\theta$. Hasil $\frac12\arcsin(2x/5)+C$.

**C2.** Dengan $x=3\sin\theta$ pada cabang yang sama, integrand menjadi $9\cos^2\theta\,d\theta$. Hasil $9\theta/2+(9/4)\sin2\theta+C$. Karena $\sin2\theta=2(x/3)(\sqrt{9-x^2}/3)$,

```math
\int\sqrt{9-x^2}\,dx
=\frac{x\sqrt{9-x^2}}2+\frac92\arcsin(x/3)+C.
```

**C3.** $x=4\tan\theta$ dengan $-\pi/2\lt \theta\lt \pi/2$. Penyebut $64\sec^3\theta$, $dx=4\sec^2\theta d\theta$. Integral $\frac1{16}\int\cos\theta d\theta$, sehingga $\sin\theta/16=x/(16\sqrt{x^2+16})+C$. Turunan langsung memberi $(x^2+16)^{-3/2}$.

**C4.** Formula

```math
\ln|x+\sqrt{x^2-9}|+C
```

memiliki turunan $1/\sqrt{x^2-9}$ pada kedua komponen, karena argumen tidak nol. Periksa: jika $r=\sqrt{x^2-9}$, turunan $\ln|x+r|$ ialah $(1+x/r)/(x+r)=1/r$. Konstanta berbeda di setiap komponen.

**C5.** Dari $x=3\sec\theta$, akar $3\sqrt{\tan^2\theta}=3|\tan\theta|$. Pada $0\lt \theta\lt \pi/2$, $\sec,\tan$ positif, $x\gt 3$, akar $3\tan\theta$. Pada $\pi/2\lt \theta\lt \pi$, $\sec,\tan$ negatif, $x\lt -3$, akar $-3\tan\theta$. Nilai absolut memastikan akar utama nonnegatif.

**C6.** Batas $0\to0$, $\sqrt3\to\pi/3$; $dx=\sec^2\theta d\theta$ dan $1+\tan^2\theta=\sec^2\theta$. Integral $\int_0^{\pi/3}1d\theta=\pi/3$.

## 7. Pembahasan D

**D1.** Ambil $x-2=2\sinh t$, maka $dx=2\cosh t\,dt$ dan akar $2\cosh t$ karena $\cosh t\gt 0$. Hasil $\operatorname{arsinh}((x-2)/2)+C$.

**D2.** $x=\sinh t$, akar $\cosh t$, $dx=\cosh tdt$. Integral $\int\cosh^2t dt=\frac12(t+\sinh t\cosh t)+C$. Maka

```math
\frac12\left(x\sqrt{x^2+1}+\operatorname{arsinh}x\right)+C.
```

**D3.** $2+\cos x=(3+t^2)/(1+t^2)$, $dx=2dt/(1+t^2)$. Integral $2\int dt/(t^2+3)$, sehingga

```math
\frac2{\sqrt3}\arctan\left(\frac{\tan(x/2)}{\sqrt3}\right)+C.
```

Ini sah pada cabang $(-\pi,\pi)$. Karena integrand sebenarnya kontinu seluruh real, bila memperpanjang formula melewati cabang, konstanta perlu disesuaikan untuk menghindari lompatan artifisial.

**D4.** Substitusi lebih sederhana $u=3+\cos x$, $du=-\sin xdx$. Hasil $-\ln(3+\cos x)+C$; argumen positif. Tidak perlu rasionalisasi trig.

**D5.** Dari $x=(e^t-e^{-t})/2$, kalikan $2e^t$ menghasilkan $e^{2t}-2xe^t-1=0$. Persamaan kuadrat untuk $z=e^t\gt 0$ memberi $z=x\pm\sqrt{x^2+1}$. Hanya tanda plus menghasilkan positif. Maka $t=\ln(x+\sqrt{x^2+1})$.

**D6.** Substitusi $x=a\sinh t$ memberi integral $dt$, sehingga hasil $\operatorname{arsinh}(x/a)+C$. Dengan D5,

```math
\operatorname{arsinh}(x/a)=
\ln(x+\sqrt{x^2+a^2})-\ln a.
```

Konstanta $-\ln a$ diserap ke $C$, karena $a$ parameter positif tetap.

## 8. Pembahasan tantangan

**T1.** Tulis $\sin^n x=\sin^{n-1}x\sin x$. Dengan parts, $u=\sin^{n-1}x$, $dv=\sin xdx$, $v=-\cos x$. Maka

```math
I_n=-\sin^{n-1}x\cos x+(n-1)\int\sin^{n-2}x\cos^2x\,dx.
```

Ganti $\cos^2x=1-\sin^2x$ dan pindahkan suku $I_n$:

```math
I_n=-\frac{\sin^{n-1}x\cos x}{n}
+\frac{n-1}{n}I_{n-2}.
```

Base case $I_0=x$, $I_1=-\cos x$, masing-masing modulo konstanta.

**T2.** Tulis $S_n=\int\sec^{n-2}x\sec^2x\,dx$. Parts memberi

```math
S_n=\sec^{n-2}x\tan x-(n-2)\int\sec^{n-2}x\tan^2x\,dx.
```

Identitas $\tan^2x=\sec^2x-1$ memberi

```math
S_n=\frac{\sec^{n-2}x\tan x}{n-1}+\frac{n-2}{n-1}S_{n-2}.
```

Untuk $n=2$, formula memberi $\tan x$; untuk parity ganjil base $S_1=\ln|\sec x+\tan x|$. Maka

```math
S_5=\frac{\sec^3x\tan x}{4}
+\frac{3\sec x\tan x}{8}
+\frac38\ln|\sec x+\tan x|+C.
```

**T3.** Pada $x\gt a$, pilih $x=a\cosh t$, $t\gt 0$. Akar $a\sinh t$, sehingga integral $a^2\int\sinh^2t\,dt$, sama dengan $a^2(\sinh t\cosh t-t)/2+C$. Hasil

```math
\frac{x\sqrt{x^2-a^2}}2-\frac{a^2}{2}\ln|x+\sqrt{x^2-a^2}|+C.
```

Bentuk log berbeda konstanta dari $\operatorname{arcosh}(x/a)$. Pada cabang negatif, gunakan $x=-a\cosh t$ dan $dx=-a\sinh tdt$, sehingga tanda berubah sesuai orientasi. Formula log absolut yang ditampilkan tetap sah pada kedua komponen setelah cek turunan; argumen $x+\sqrt{x^2-a^2}$ negatif pada $x\lt -a$ namun tidak nol.

**T4.** Dari half-angle,

```math
\sin x=\frac{2\sin(x/2)\cos(x/2)}{\cos^2(x/2)+\sin^2(x/2)}
=\frac{2t}{1+t^2}.
```

Untuk cosine, ganti pembilang dengan $\cos^2(x/2)-\sin^2(x/2)$ dan bagi $\cos^2(x/2)$. Turunan $dt/dx=\frac12\sec^2(x/2)=(1+t^2)/2$, sehingga $dx=2dt/(1+t^2)$ pada interval tempat substitusi ini sah. Pada $x=(2k+1)\pi$, tangent half-angle tidak terdefinisi. Pisahkan cabang bila integral melewati titik tersebut, menggunakan limit/konstanta yang sesuai. Jangan menganggap titik singular substitusi selalu singular bagi integrand asli.

## 9. Gerbang penguasaan dan sumber

Target 77/96 poin dan minimal 17/24 tiap kelompok. Jika salah tanda, cek domain dan definisi akar utama. Jika pilihan metode terlalu rumit, ulangi analisis algebra, matching factor dan identitas sebelum substitusi.

Sumber utama R6 Mark Zegarelli, Bab 7 hlm.151–172; R4 Spivak Ch19 hlm.363–388; R3 Thompson–Gardner XX,XXIII dan tabel hlm.227–234,263–278. Seluruh latihan dan solusi orisinal, dengan koreksi tanda/cabang, faktor skala dan recurrence. Teori improper secara lengkap dibangun di bab tersendiri.
