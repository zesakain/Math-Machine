# Bab 4.1 A — Integral trigonometri dan strategi paritas

**Prasyarat:** identitas sudut, inverse trig, aturan rantai, substitusi dan integrasi parsial.

**Tujuan:** memilih identitas atau substitusi berdasarkan bentuk integran, menghitung hasil, lalu memeriksa domain dan turunan.

## 1. Enam primitif trigonometri dan domainnya

*Trigonometri* berasal dari Yunani *trigōnon* (segitiga) dan *metron* (ukuran). Dalam integral, hubungan geometris tersebut berguna karena memberi identitas yang memungkinkan satu bentuk fungsi diganti dengan bentuk lain.

Kita mulai dengan enam fungsi. Sudut dalam satuan radian.

| Integran | Salah satu primitif | Domain interval |
|---|---|---|
| $\sin x$ | $-\cos x$ | seluruh real |
| $\cos x$ | $\sin x$ | seluruh real |
| $\tan x$ | $-\ln\lvert\cos x\rvert$ | $\cos x\ne0$ |
| $\cot x$ | $\ln\lvert\sin x\rvert$ | $\sin x\ne0$ |
| $\sec x$ | $\ln\lvert\sec x+\tan x\rvert$ | $\cos x\ne0$ |
| $\csc x$ | $\ln\lvert\csc x-\cot x\rvert$ | $\sin x\ne0$ |

Setiap hasil harus ditambah konstanta $C$ pada sebuah interval terhubung. Fungsi-fungsi yang memiliki kutub perlu dipisahkan per interval. *Kutub* (*pole*) dalam konteks ini berarti titik singular tempat fungsi tak terbatas seperti tangent di $x=\pi/2$. Ini tidak sama dengan titik yang hilang tetapi limitnya hingga.

Dua baris pertama mengikuti langsung dari turunan sinus dan kosinus. Kita buktikan empat baris berikut agar tidak sekadar menghafal.

### Tangent dan cotangent

Pada interval $\cos x\ne0$, tulis $\tan x=\sin x/\cos x$. Pilih $u=\cos x$ dan $du=-\sin x\,dx$.

```math
\int\tan x\,dx=-\int\frac{du}{u}=-\ln|\cos x|+C.
```

Pada interval $\sin x\ne0$, tulis $\cot x=\cos x/\sin x$. Pilih $u=\sin x$.

```math
\int\cot x\,dx=\ln|\sin x|+C.
```

Bentuk alternatif $\ln|\sec x|$ ekuivalen dengan $-\ln|\cos x|$. Nilai mutlak bukan dekorasi: kosinus atau sinus mungkin negatif pada interval yang sah.

### Secant

Kita ingin membentuk turunan logaritma. Perhatikan turunan berikut.

```math
(\sec x+\tan x)'=\sec x\tan x+\sec^2x
=\sec x(\sec x+\tan x).
```

Apabila $\cos x\ne0$, identitas $(\sec x+\tan x)(\sec x-\tan x)=1$ membuktikan kedua faktor tidak nol. Maka kita boleh membagi.

```math
\sec x=\frac{(\sec x+\tan x)'}{\sec x+\tan x}.
```

```math
\int\sec x\,dx=\ln|\sec x+\tan x|+C.
```

Bentuk lain dapat dibuktikan lewat pecahan parsial sederhana. Karena $\sec x=\cos x/(1-\sin^2 x)$,

```math
\sec x=\frac12\left(\frac{\cos x}{1+\sin x}
+\frac{\cos x}{1-\sin x}\right).
```

Setelah integrasi, diperoleh $\tfrac12\ln|(1+\sin x)/(1-\sin x)|+C$. Pada domain secant, kedua penyebut tak nol. Kedua bentuk primitif itu ekuivalen; periksa turunan atau identitas $\sec x+\tan x=(1+\sin x)/\cos x$.

### Cosecant

```math
(\csc x-\cot x)'=-\csc x\cot x+\csc^2x
=\csc x(\csc x-\cot x).
```

Identitas $(\csc x-\cot x)(\csc x+\cot x)=1$ menjamin faktor tidak nol ketika $\sin x\ne0$.

```math
\int\csc x\,dx=\ln|\csc x-\cot x|+C
=-\ln|\csc x+\cot x|+C.
```

Jangan mengganti $\ln|\csc x-\cot x|$ dengan $\ln(\csc x-\cot x)$ tanpa memeriksa tanda.

### Hubungan dengan primitif kuadrat dan produk

Kita juga akan memakai

```math
\int\sec^2x\,dx=\tan x+C,\qquad
\int\csc^2x\,dx=-\cot x+C,
```

```math
\int\sec x\tan x\,dx=\sec x+C,\qquad
\int\csc x\cot x\,dx=-\csc x+C.
```

Semua mengikuti turunan yang sudah dipelajari. Kita bukan mengalikan dua antiturunan untuk mendapatkan antiturunan produk.

Apabila suatu identitas menyederhanakan $\tan x\cos x$ menjadi $\sin x$, primitif $-\cos x+C$ berlaku di interval tempat integran asal terdefinisi. Titik $\cos x=0$ tetap dikecualikan oleh ekspresi asal, meskipun hasil penyederhanaan mempunyai perpanjangan kontinu.

## 2. Pangkat sinus dan kosinus: paritas dan batas cabang

*Paritas* berasal dari Latin *paritas*, kesetaraan. Dalam bilangan bulat, paritas menyatakan perbedaan genap dan ganjil. Kita mempergunakan paritas pangkat untuk menyimpan faktor yang bisa menjadi diferensial.

Pertimbangkan integral

```math
\int\sin^m x\cos^n x\,dx.
```

Untuk pangkat bulat tak negatif, ada tiga strategi utama:

- Jika $m$ ganjil, simpan satu $\sin x$ dan ubah sisanya menjadi kosinus.
- Jika $n$ ganjil, simpan satu $\cos x$ dan ubah sisanya menjadi sinus.
- Jika keduanya genap, gunakan identitas sudut ganda pada kuadrat; akan dibahas di §3.

Pangkat nol adalah genap tetapi tidak perlu direduksi jika sudah hilang. Jika kedua pangkat ganjil, kedua strategi sah. Pilih yang menghasilkan aljabar lebih pendek.

### Pangkat sinus ganjil

Misalnya $\int\sin^3x\cos^4x\,dx$. Pisahkan satu sinus.

```math
\int(\sin^2x)\cos^4x\sin x\,dx
=\int(1-\cos^2x)\cos^4x\sin x\,dx.
```

Substitusi $u=\cos x$, $du=-\sin xdx$.

```math
-\int(1-u^2)u^4\,du
=-\frac{u^5}{5}+\frac{u^7}{7}+C.
```

Kembali ke variabel asal:

```math
-\frac{\cos^5x}{5}+\frac{\cos^7x}{7}+C.
```

Turunkan: $\cos^4x\sin x-\cos^6x\sin x=(1-\cos^2x)\cos^4x\sin x$, tepat integran.

### Pangkat kosinus ganjil

```math
\int\sin^2x\cos^5x\,dx.
```

Pisahkan satu kosinus. Gunakan $\cos^4x=(1-\sin^2x)^2$, lalu $u=\sin x$.

```math
\int u^2(1-u^2)^2\,du
=\frac{u^3}{3}-\frac{2u^5}{5}+\frac{u^7}{7}+C.
```

Hasilnya diperoleh dengan mengganti $u$ oleh $\sin x$.

### Jika kedua pangkat ganjil

```math
\int\sin^3x\cos x\,dx
=\frac{\sin^4x}{4}+C.
```

Jika kita memilih $u=\cos x$ dengan menyimpan sinus, diperoleh

```math
-\int(1-u^2)u\,du=-\frac{\cos^2x}{2}
+\frac{\cos^4x}{4}+C.
```

Kedua hasil berbeda konstanta. Memang $\sin^4x/4=(1-2\cos^2x+\cos^4x)/4$.

### Pangkat pecahan atau negatif

Metode ganjil masih dapat dipakai jika pangkat ganjil yang dipisahkan adalah bilangan bulat positif, sedangkan pangkat lainnya merupakan real yang terdefinisi pada interval.

Contoh dengan pecahan:

```math
\int\sin^5x\sqrt{\cos x}\,dx,\qquad \cos x\gt 0.
```

Dengan $u=\cos x$,

```math
-\int(1-u^2)^2u^{1/2}\,du
=-\frac23u^{3/2}+\frac47u^{7/2}-\frac2{11}u^{11/2}+C.
```

Kembalikan $u=\cos x$. Ini integral pangkat real pada $u\gt 0$. Kita tidak mengklaim akar $\cos x$ real ketika kosinus negatif.

Contoh pangkat negatif:

```math
\int\sin^3x\cos^{-2}x\,dx,\qquad \cos x\ne0.
```

Gunakan $u=\cos x$.

```math
-\int(1-u^2)u^{-2}\,du
=u^{-1}+u+C.
```

Hasil $\sec x+\cos x+C$.

Jika eksponen lain negatif satu, perlu log. Misalnya

```math
\int\sin^3x\cos^{-1}x\,dx
=-\int(u^{-1}-u)\,du
=-\ln|\cos x|+\frac12\cos^2x+C.
```

Jangan otomatis memakai kata "polinomial": hasil substitusi bisa mengandung pangkat negatif atau pecahan. Jika pangkat ganjil yang dipisahkan sendiri negatif, bagian kuadrat sisa juga mungkin negatif sehingga menghasilkan fungsi rasional, bukan polinomial hingga.

Untuk eksponen pecahan dengan basis negatif, tentukan apakah definisi realnya sah (misalnya akar pangkat ganjil) dan pertahankan cabang yang konsisten sepanjang transformasi. Cara aman untuk pangkat real umum ialah bekerja pada interval basis positif. Pada contoh akar, titik basis nol dapat diperiksa sebagai batas jika perlu, tidak diasumsikan sebagai interior diferensiabilitas.

## 3. Reduksi sudut, pangkat genap dan produk frekuensi berbeda

Identitas setengah sudut berasal dari rumus sudut ganda $\cos2x=\cos^2x-\sin^2x$ dan identitas $\sin^2x+\cos^2x=1$.

```math
\sin^2x=\frac{1-\cos2x}{2},\qquad
\cos^2x=\frac{1+\cos2x}{2}.
```

*Reduksi* berasal dari Latin *reducere*, membawa kembali. Di sini kita membawa integral berpangkat tinggi kembali ke integral yang lebih sederhana.

Contoh:

```math
\int\sin^2x\,dx=\frac x2-\frac{\sin2x}{4}+C,
```

```math
\int\cos^2x\,dx=\frac x2+\frac{\sin2x}{4}+C.
```

Faktor $1/4$ muncul karena $\int\cos2x\,dx=\tfrac12\sin2x$.

### Dua pangkat genap sekaligus

```math
\sin^2x\cos^2x=\frac14\sin^22x
=\frac18(1-\cos4x).
```

Maka

```math
\int\sin^2x\cos^2x\,dx=\frac x8-\frac{\sin4x}{32}+C.
```

Untuk $\cos^4x$:

```math
\cos^4x=\frac14(1+2\cos2x+\cos^22x)
=\frac38+\frac12\cos2x+\frac18\cos4x.
```

Karena itu

```math
\int\cos^4x\,dx
=\frac38x+\frac14\sin2x+\frac1{32}\sin4x+C.
```

Identitas dapat dipakai berulang untuk pangkat genap lebih tinggi. Jika bentuk hasil mengandung pangkat ganjil kosinus, strategi pada §2 dapat digunakan dengan faktor skala sudut yang tepat. Tidak perlu mengembangkan seluruh ekspresi jika ada identitas lebih pendek.

### Produk dua frekuensi

Dari rumus penjumlahan dan pengurangan sudut, kita memperoleh

```math
2\sin A\cos B=\sin(A+B)+\sin(A-B),
```

```math
2\cos A\cos B=\cos(A-B)+\cos(A+B),
```

```math
2\sin A\sin B=\cos(A-B)-\cos(A+B).
```

Misalkan $m,n$ konstanta real. Jika $m\ne n$ dan $m\ne-n$, maka

```math
\int\sin(mx)\cos(nx)\,dx
=-\frac{\cos((m+n)x)}{2(m+n)}
-\frac{\cos((m-n)x)}{2(m-n)}+C.
```

```math
\int\cos(mx)\cos(nx)\,dx
=\frac{\sin((m-n)x)}{2(m-n)}
+\frac{\sin((m+n)x)}{2(m+n)}+C.
```

```math
\int\sin(mx)\sin(nx)\,dx
=\frac{\sin((m-n)x)}{2(m-n)}
-\frac{\sin((m+n)x)}{2(m+n)}+C.
```

Jangan menggunakan formula pembagi frekuensi apabila $m\pm n=0$. Tangani suku frekuensi nol sebelum integrasi. Kosinus nol adalah satu, sedangkan sinus nol adalah nol.

Contoh:

```math
\int\cos(5x)\cos(2x)\,dx
=\frac{\sin3x}{6}+\frac{\sin7x}{14}+C.
```

Untuk frekuensi sama yang tidak nol:

```math
\int\cos^2(mx)\,dx=\frac x2+\frac{\sin(2mx)}{4m}+C.
```

Bila $m=0$, integran langsung satu, hasil $x+C$. Bila $m=-n\ne0$, kosinus genap sehingga produk kosinus tetap kuadrat, tetapi produk sinus berubah tanda karena sinus ganjil. Untuk $\sin(mx)\cos(mx)$ dengan $m\ne0$ kita mendapat $\sin^2(mx)/(2m)+C$, sedangkan bila $m=0$ integrannya nol.

### Rumus reduksi dengan integrasi parsial

Sebagai alternatif identitas sudut, tuliskan $S_n=\int\sin^n x\,dx$ untuk $n\ge2$ bilangan bulat. Uraikan $\sin^{n-1}x\sin x$, pilih $u=\sin^{n-1}x$, $dv=\sin xdx$.

```math
S_n=-\sin^{n-1}x\cos x
+(n-1)\int\sin^{n-2}x\cos^2x\,dx.
```

Ganti $\cos^2x=1-\sin^2x$.

```math
nS_n=-\sin^{n-1}x\cos x+(n-1)S_{n-2}.
```

Jadi

```math
S_n=-\frac{\sin^{n-1}x\cos x}{n}
+\frac{n-1}{n}S_{n-2}.
```

Suku basis $S_0=x$ dan $S_1=-\cos x$ dengan konstanta akhir. Demikian pula jika $C_n=\int\cos^n x\,dx$, pilih $u=\cos^{n-1}x,dv=\cos xdx$:

```math
C_n=\frac{\cos^{n-1}x\sin x}{n}
+\frac{n-1}{n}C_{n-2}.
```

Setiap penggunaan menurunkan pangkat dua. Persamaan primitif di atas dibaca modulo konstanta; setelah selesai tambahkan konstanta bebas. Untuk integral tentu, gunakan batas pada setiap suku ujung. Rumus ini juga akan membantu pembahasan integral Wallis di bagian mendatang.

## 4. Pangkat tangent, secant, cotangent dan cosecant

Keluarga tangent/secant bertumpu pada

```math
1+\tan^2x=\sec^2x,\quad
(\tan x)'=\sec^2x,\quad
(\sec x)'=\sec x\tan x.
```

Untuk $\tan^m x\sec^n x$ dengan pangkat bulat tak negatif, pisahkan menurut faktor yang tersedia. Semua manipulasi berlaku pada interval $\cos x\ne0$.

### Secant berpangkat genap positif

Jika $n\ge2$ genap, simpan $\sec^2x$. Ganti sisa secant dengan pangkat $(1+\tan^2x)$ dan pilih $u=\tan x$.

```math
\int\tan^3x\sec^4x\,dx
=\int\tan^3x(1+\tan^2x)\sec^2x\,dx.
```

```math
=\int u^3(1+u^2)\,du
=\frac{\tan^4x}4+\frac{\tan^6x}6+C.
```

Ini juga berlaku jika $m=0$. Contoh $\int\sec^4x\,dx=\int(1+u^2)\,du=\tan x+\tan^3x/3+C$.

### Tangent berpangkat ganjil dengan secant

Jika $m\ge1$ ganjil dan $n\ge1$, simpan $\sec x\tan x$. Ubah sisa tangent menjadi $(\sec^2x-1)$, lalu pilih $u=\sec x$.

```math
\int\tan^3x\sec^3x\,dx
=\int(\sec^2x-1)\sec^2x(\sec x\tan x)\,dx.
```

```math
=\int(u^2-1)u^2\,du
=\frac{\sec^5x}5-\frac{\sec^3x}3+C.
```

Bila kedua strategi berlaku, pilih yang mengurangi jumlah suku setelah ekspansi. Jangan menyimpan faktor $\sec x$ jika $n=0$ tanpa memunculkannya dengan identitas yang sah.

### Tangent murni

Tuliskan $T_n=\int\tan^n x\,dx$. Untuk bilangan bulat $n\ge2$:

```math
T_n=\int\tan^{n-2}x(\sec^2x-1)\,dx
=\frac{\tan^{n-1}x}{n-1}-T_{n-2}.
```

Basis $T_0=x$, $T_1=-\ln|\cos x|$.

Contoh:

```math
T_3=\frac{\tan^2x}2+\ln|\cos x|+C.
```

Untuk pangkat genap,

```math
T_4=\frac{\tan^3x}3-\tan x+x+C.
```

Turunan suku kuadrat atau kubik menimbulkan $\sec^2x$; identitas $\sec^2x-1=\tan^2x$ memastikan hasilnya.

### Secant ganjil dan rumus reduksi secant

Tuliskan $U_n=\int\sec^n x\,dx$ untuk $n\ge2$. Pilih $u=\sec^{n-2}x$, $dv=\sec^2x dx$, sehingga $v=\tan x$ dan $du=(n-2)\sec^{n-2}x\tan x\,dx$.

```math
U_n=\sec^{n-2}x\tan x
-(n-2)\int\sec^{n-2}x\tan^2x\,dx.
```

Gunakan $\tan^2x=\sec^2x-1$.

```math
(n-1)U_n=\sec^{n-2}x\tan x+(n-2)U_{n-2}.
```

Jadi

```math
U_n=\frac{\sec^{n-2}x\tan x}{n-1}
+\frac{n-2}{n-1}U_{n-2}.
```

Untuk basis $U_0=x$ dan $U_1=\ln|\sec x+\tan x|$.

Kasus penting:

```math
U_3=\frac12\sec x\tan x+
\frac12\ln|\sec x+\tan x|+C.
```

Verifikasi turunan suku produk pertama:

```math
(\sec x\tan x)'=\sec x\tan^2x+\sec^3x=2\sec^3x-\sec x.
```

Setelah dibagi dua dan ditambah turunan log yang dibagi dua, tersisa $\sec^3x$.

Untuk $U_5$, satu langkah lagi memberi

```math
U_5=\frac14\sec^3x\tan x+\frac38\sec x\tan x+
\frac38\ln|\sec x+\tan x|+C.
```

### Tangent genap dan secant ganjil

Jika $m\gt 0$ genap dan $n$ ganjil, ubah semua tangent melalui $\tan^2x=\sec^2x-1$.

```math
\int\tan^2x\sec^3x\,dx=U_5-U_3.
```

Masukkan rumus di atas:

```math
\frac14\sec^3x\tan x-\frac18\sec x\tan x
-\frac18\ln|\sec x+\tan x|+C.
```

Tidak ada keharusan menghafal formula setiap pangkat; rumus reduksi menurunkannya dari pangkat dasar.

### Keluarga cotangent dan cosecant

Di interval $\sin x\ne0$:

```math
1+\cot^2x=\csc^2x,\quad
(\cot x)'=-\csc^2x,\quad
(\csc x)'=-\csc x\cot x.
```

Jika cosecant berpangkat genap positif, simpan $\csc^2x$ dan pilih $u=\cot x$. Jika cotangent ganjil dan cosecant tersedia, simpan $\cot x\csc x$ dan pilih $u=\csc x$. Kedua substitusi membawa tanda negatif.

Contoh:

```math
\int\cot^2x\csc^4x\,dx
=-\int u^2(1+u^2)\,du
=-\frac{\cot^3x}{3}-\frac{\cot^5x}{5}+C.
```

```math
\int\cot^3x\csc^2x\,dx=-\frac{\cot^4x}{4}+C.
```

Jika kita mendefinisikan $K_n=\int\cot^n x\,dx$, dengan $n\ge2$, identitas kuadrat memberi

```math
K_n=-\frac{\cot^{n-1}x}{n-1}-K_{n-2},
```

dengan $K_0=x,\ K_1=\ln|\sin x|$.

Untuk $V_n=\int\csc^n x\,dx$, pilih $u=\csc^{n-2}x$, $dv=\csc^2x dx$. Karena $v=-\cot x$ dan $du=-(n-2)\csc^{n-2}x\cot xdx$, diperoleh

```math
V_n=-\csc^{n-2}x\cot x-(n-2)
\int\csc^{n-2}x\cot^2x\,dx.
```

Maka

```math
V_n=-\frac{\csc^{n-2}x\cot x}{n-1}
+\frac{n-2}{n-1}V_{n-2}.
```

Basis $V_0=x$, $V_1=\ln|\csc x-\cot x|$. Kasus kubik:

```math
V_3=-\frac12\csc x\cot x+
\frac12\ln|\csc x-\cot x|+C.
```

Jika cotangent genap positif dan cosecant ganjil, ubah semua cotangent ke cosecant lalu gunakan reduksi.

### Menata ulang kombinasi yang tidak familiar

Ada tiga pasangan identitas yang dapat membantu.

| Fungsi | Dalam sin dan cos | Dalam tan dan sec | Dalam cot dan csc |
|---|---|---|---|
| $\sin x$ | $\sin x$ | $\tan x/\sec x$ | $1/\csc x$ |
| $\cos x$ | $\cos x$ | $1/\sec x$ | $\cot x/\csc x$ |
| $\tan x$ | $\sin x/\cos x$ | $\tan x$ | $1/\cot x$ |
| $\cot x$ | $\cos x/\sin x$ | $1/\tan x$ | $\cot x$ |
| $\sec x$ | $1/\cos x$ | $\sec x$ | $\csc x/\cot x$ |
| $\csc x$ | $1/\sin x$ | $\sec x/\tan x$ | $\csc x$ |

Gunakan identitas hanya pada domain bersama. Jika salah satu ekspresi perantara menambah titik terlarang, lakukan analisis lokal dan jangan menghapus batasan tanpa pembuktian.

Contoh:

```math
\frac{\cos^3x}{\sin^5x}=\cot^3x\csc^2x.
```

Pilih $u=\cot x$ sehingga $du=-\csc^2x dx$. Primitifnya $-\cot^4x/4+C$.

Bentuk lain:

```math
\frac{\tan x}{\cos^2x}=\tan x\sec^2x,
```

langsung cocok dengan $u=\tan x$, hasil $\tan^2x/2+C$.

Untuk pangkat negatif, bentuk ulang ke pasangan yang memberi pola terbaik bila mungkin. Metode paritas di atas dijamin menghasilkan reduksi mudah pada pangkat bulat tak negatif dan faktor yang disyaratkan. Jangan mengasumsikan hal yang sama untuk pangkat real sebarang. Contohnya $\sqrt{\sec^2x}=|\sec x|$, bukan $\sec x$ pada setiap interval.

### Peta keputusan

Mulai dengan menentukan interval sah. Sederhanakan identitas, lalu lihat apakah salah satu turunan sudah cocok sebagai faktor. Jika tidak, pilih paritas atau sudut ganda. Gunakan reduksi ketika pangkat tinggi atau muncul secant/cosecant ganjil. Selalu periksa hasil dengan turunan.

Substitusi dalam bab ini mengganti nilai trig yang merupakan fungsi dari $x$. Bab lanjutan akan menggunakan fungsi trig untuk mengganti $x$ sendiri dan mengintegralkan bentuk radikal kuadrat.

## Latihan bertahap

Tentukan interval yang tidak mengandung singularitas setiap kali integran melibatkan pembagian oleh sinus atau kosinus. Tambahkan konstanta untuk integral tak tentu.

### A. Primitif dasar dan domain

1. Integralkan $4\sin x-2\cos x$.
2. Integralkan $\tan(3x)$.
3. Integralkan $\cot(2x+1)$.
4. Integralkan $\sec(2x)$.
5. Integralkan $\csc(5x)$.
6. Integralkan $3\sec^2x-2\csc^2x$.
7. Integralkan $\csc x\cot x-4\sec x\tan x$.
8. Buktikan bahwa $\ln|\sec x+\tan x|$ terdefinisi di $(\pi/2,3\pi/2)$.
9. Buktikan dua bentuk primitif cosecant pada §1 ekuivalen.
10. Mengapa $\int_{0}^{\pi}\sec^2x\,dx$ tidak dapat dievaluasi sebagai $\tan\pi-\tan0$?

### B. Pangkat sinus dan kosinus

11. Integralkan $\sin^3x$.
12. Integralkan $\cos^3x$.
13. Integralkan $\sin^3x\cos^2x$.
14. Integralkan $\cos^5x\sin x$ dengan pilihan pengganti yang singkat.
15. Integralkan $\sin^5x\cos^3x$ dengan $u=\sin x$.
16. Integralkan $\sin^3x\cos^3x$ dengan $u=\cos x$.
17. Integralkan $\cos^3x/\sin^2x$.
18. Integralkan $\sin^5x/\cos x$.
19. Integralkan $\cos^3x\sqrt{\sin x}$ pada interval $\sin x\gt 0$.
20. Integralkan $\sin x(\cos x)^{-3/2}$ pada interval $\cos x\gt 0$.
21. Mengapa $\sqrt{\cos^2x}=\cos x$ tidak berlaku pada seluruh real? Tuliskan identitas yang benar.
22. Integralkan $\sin^3(2x)\cos(2x)$.

### C. Sudut ganda, frekuensi dan reduksi

23. Integralkan $\sin^2(3x)$.
24. Integralkan $\cos^2(4x)$.
25. Integralkan $\sin^2x\cos^2x$.
26. Integralkan $\sin^4x$ menggunakan identitas sudut ganda.
27. Gunakan reduksi §3 untuk mendapatkan primitif $\cos^3x$ dan bandingkan dengan nomor 12.
28. Integralkan $\sin(4x)\cos(2x)$.
29. Integralkan $\cos(4x)\cos(x)$.
30. Integralkan $\sin(3x)\sin(5x)$.
31. Integralkan $\sin(-3x)\sin(3x)$.
32. Integralkan $\cos(0x)\cos(2x)$.
33. Hitung $\int_0^\pi\sin^2x\,dx$.
34. Gunakan reduksi tentu untuk menghitung $\int_0^{\pi/2}\cos^4x\,dx$.

### D. Tangent dan secant

35. Integralkan $\tan^2x$.
36. Integralkan $\tan^5x$ dengan reduksi.
37. Integralkan $\sec^4x$ memakai $u=\tan x$.
38. Integralkan $\tan^2x\sec^4x$.
39. Integralkan $\tan^5x\sec^2x$.
40. Integralkan $\tan x\sec^5x$.
41. Integralkan $\tan^3x\sec^2x$ dengan dua pilihan substitusi dan bandingkan.
42. Integralkan $\sec^3x$.
43. Integralkan $\sec^5x$ menggunakan rumus reduksi.
44. Integralkan $\tan^2x\sec x$ dengan menuliskannya sebagai selisih pangkat secant.
45. Integralkan $\tan^2(3x)\sec^2(3x)$.
46. Integralkan $\sec^{-2}x$ pada domain asal dengan identitas.

### E. Cotangent, cosecant dan kombinasi

47. Integralkan $\cot^2x$.
48. Integralkan $\cot^3x$.
49. Integralkan $\csc^4x$.
50. Integralkan $\cot^4x\csc^2x$.
51. Integralkan $\cot^3x\csc^3x$.
52. Integralkan $\csc^3x$.
53. Integralkan $\cot^2x\csc x$.
54. Integralkan $\cos^2x/\sin^4x$.
55. Integralkan $\sin x/\cos^5x$.
56. Integralkan $(\csc x\cot x)/\sin^2x$.
57. Integralkan $\sin x\,\cot x$ dan pertahankan domain asal.
58. Jika $\cos x\lt 0$, tentukan $\sqrt{\sec^2x}$. Mengapa memilih cabang salah dapat mengubah tanda hasil integral?

## Pembahasan latihan

1. $-4\cos x-2\sin x+C$.
2. $-\frac13\ln|\cos3x|+C$ pada interval $\cos3x\ne0$.
3. $\frac12\ln|\sin(2x+1)|+C$ pada interval $\sin(2x+1)\ne0$.
4. $\frac12\ln|\sec2x+\tan2x|+C$.
5. $\frac15\ln|\csc5x-\cot5x|+C$.
6. $3\tan x+2\cot x+C$ pada domain bersama.
7. $-\csc x-4\sec x+C$ pada domain bersama.
8. Kosinus tidak nol pada interval itu. Identitas $(\sec x+\tan x)(\sec x-\tan x)=1$ membuktikan argumen modulus tidak nol, sehingga log terdefinisi.
9. $(\csc x-\cot x)(\csc x+\cot x)=1$ sehingga modulus faktor pertama adalah kebalikan modulus faktor kedua. Ambil log.
10. $\sec^2x$ singular di $\pi/2$, sehingga FTC proper langsung tidak berlaku melintasi titik tersebut. Masing-masing integral satu sisi divergen ke $+\infty$.

11. $u=\cos x$. Integral $-\int(1-u^2)\,du=-u+u^3/3+C$; hasil $-\cos x+\cos^3x/3+C$.
12. $u=\sin x$. Integral $\int(1-u^2)\,du=\sin x-\sin^3x/3+C$.
13. $u=\cos x$. Integral $-\int(1-u^2)u^2du=-u^3/3+u^5/5+C$. Kembalikan kosinus.
14. $u=\cos x$, $du=-\sin xdx$, sehingga $-\cos^6x/6+C$.
15. $u=\sin x$. Simpan $\cos x$ dan ubah $\cos^2x=1-u^2$. Hasil $\sin^6x/6-\sin^8x/8+C$.
16. $u=\cos x$. Integral $-\int u^3(1-u^2)\,du$, hasil $-\cos^4x/4+\cos^6x/6+C$.
17. $u=\sin x$. Integral $\int(1-u^2)u^{-2}du=-u^{-1}-u+C$. Hasil $-\csc x-\sin x+C$.
18. $u=\cos x$. Hasil
```math
-\int(1-u^2)^2u^{-1}\,du
=-\ln|\cos x|+\cos^2x-\frac{\cos^4x}4+C.
```
19. $u=\sin x\gt 0$, integral $\int(1-u^2)u^{1/2}\,du=\frac23u^{3/2}-\frac27u^{7/2}+C$. Kembalikan $u$.
20. $u=\cos x\gt 0$. $-\int u^{-3/2}du=2/\sqrt{\cos x}+C$.
21. Akar kuadrat utama nonnegatif, sehingga $\sqrt{\cos^2x}=|\cos x|$. Jika $\cos x\lt 0$, hasil $-\cos x$.
22. $u=\sin2x$, $du=2\cos2x dx$. Hasil $\sin^4(2x)/8+C$.

23. $\sin^2(3x)=(1-\cos6x)/2$, hasil $x/2-\sin6x/12+C$.
24. $\cos^2(4x)=(1+\cos8x)/2$, hasil $x/2+\sin8x/16+C$.
25. $\sin^2x\cos^2x=(1-\cos4x)/8$, hasil $x/8-\sin4x/32+C$.
26. $\sin^4x=3/8-\cos2x/2+\cos4x/8$. Hasil $3x/8-\sin2x/4+\sin4x/32+C$.
27. $C_3=\cos^2x\sin x/3+(2/3)\sin x+C$. Dengan $\cos^2x=1-\sin^2x$, hasil tepat nomor 12.
28. Produk sama dengan $(\sin6x+\sin2x)/2$. Hasil $-\cos6x/12-\cos2x/4+C$.
29. Produk sama dengan $(\cos3x+\cos5x)/2$. Hasil $\sin3x/6+\sin5x/10+C$.
30. Produk sama dengan $(\cos(-2x)-\cos8x)/2=(\cos2x-\cos8x)/2$. Hasil $\sin2x/4-\sin8x/16+C$.
31. $\sin(-3x)\sin3x=-\sin^23x$, hasil $-x/2+\sin6x/12+C$.
32. $\cos0=1$, sehingga $\sin2x/2+C$. Tidak perlu pembagi nol.
33. Primitif $x/2-\sin2x/4$; hasil $\pi/2$.
34. Tuliskan $I_n=\int_0^{\pi/2}\cos^n x\,dx$. Suku ujung dari reduksi hilang untuk $n\ge2$, maka $I_4=(3/4)I_2=(3/4)(1/2)I_0=3\pi/16$.

35. Identitas $\tan^2x=\sec^2x-1$ memberi $\tan x-x+C$.
36. $T_5=\tan^4x/4-T_3=\tan^4x/4-\tan^2x/2-\ln|\cos x|+C$.
37. $\int(1+u^2)du=\tan x+\tan^3x/3+C$.
38. $u=\tan x$, integral $\int u^2(1+u^2)du=\tan^3x/3+\tan^5x/5+C$.
39. $u=\tan x$; hasil $\tan^6x/6+C$.
40. $u=\sec x$, $du=\sec x\tan xdx$. Integral $\int u^4du=\sec^5x/5+C$.
41. Dengan $u=\tan x$, hasil $\tan^4x/4+C$. Dengan $u=\sec x$, integral $\int(u^2-1)u\,du=\sec^4x/4-\sec^2x/2+C$. Selisih kedua bentuk konstan karena $\sec^2x=1+\tan^2x$.
42. $\frac12\sec x\tan x+\frac12\ln|\sec x+\tan x|+C$.
43. $\frac14\sec^3x\tan x+\frac38\sec x\tan x+\frac38\ln|\sec x+\tan x|+C$.
44. $\tan^2x\sec x=\sec^3x-\sec x$, hasil $\frac12\sec x\tan x-\frac12\ln|\sec x+\tan x|+C$.
45. $u=\tan3x$, $du=3\sec^2(3x)dx$. Hasil $\tan^3(3x)/9+C$.
46. $\sec^{-2}x=\cos^2x$, hasil $x/2+\sin2x/4+C$ pada domain $\cos x\ne0$.

47. $\cot^2x=\csc^2x-1$, hasil $-\cot x-x+C$.
48. Reduksi $K_3=-\cot^2x/2-K_1$, hasil $-\cot^2x/2-\ln|\sin x|+C$.
49. $u=\cot x$, integral $-\int(1+u^2)du=-\cot x-\cot^3x/3+C$.
50. $u=\cot x$, hasil $-\cot^5x/5+C$.
51. $u=\csc x$, integran menjadi $-(u^2-1)u^2du$. Hasil $-\csc^5x/5+\csc^3x/3+C$.
52. $-\csc x\cot x/2+\ln|\csc x-\cot x|/2+C$.
53. $\cot^2x\csc x=\csc^3x-\csc x$. Hasil $-\csc x\cot x/2-\ln|\csc x-\cot x|/2+C$.
54. Integran $\cot^2x\csc^2x$, hasil $-\cot^3x/3+C$.
55. $u=\cos x$, integral $-\int u^{-5}du=\sec^4x/4+C$.
56. Integran $\csc^3x\cot x$. $u=\csc x$, $du=-\csc x\cot xdx$. Hasil $-\csc^3x/3+C$.
57. Integran sama dengan $\cos x$ pada $\sin x\ne0$. Primitif $\sin x+C$ pada tiap interval tersebut.
58. $\sqrt{\sec^2x}=|\sec x|=-\sec x$ sebab secant negatif ketika kosinus negatif. Mengganti dengan $\sec x$ akan membalik tanda integran dan hasil pada interval tersebut.

## Evaluasi mandiri

Masing-masing soal empat poin: satu untuk domain/metode, dua untuk pembuktian atau langkah hitung, satu untuk kesimpulan dan pemeriksaan. Target 32/40.

1. Turunkan primitif $\csc x$ tanpa mengutip tabel.
2. Integralkan $\tan x+\sec x$ pada interval $(\pi/2,3\pi/2)$. Jelaskan domain log.
3. Integralkan $\sin^3x\cos^5x$ dengan menyimpan satu sinus.
4. Integralkan $\cos^3x/\sqrt{\sin x}$ pada interval $\sin x\gt 0$.
5. Integralkan $\cos^4(2x)$.
6. Integralkan $\sin(7x)\sin(2x)$ dan $\sin(2x)\sin(-2x)$; gunakan aturan frekuensi tanpa pembagian nol.
7. Buktikan rumus reduksi $\int\sec^n x\,dx$ untuk bilangan bulat $n\ge2$.
8. Integralkan $\tan^4x\sec^2x$ dan $\tan^4x$; jelaskan perbedaan metode.
9. Integralkan $\cot^2x\csc^3x$ dengan reduksi.
10. Sederhanakan $\frac{\cos^3x}{\sin^6x}$ ke pasangan cot/csc dan integralkan. Periksa melalui turunan.

## Pembahasan evaluasi

1. $(\csc x-\cot x)'=\csc x(\csc x-\cot x)$. Identitas dengan faktor pasangan menunjukkan argumen tidak nol. Maka
```math
\int\csc xdx=\int\frac{(\csc x-\cot x)'}{\csc x-\cot x}dx
=\ln|\csc x-\cot x|+C.
```
2. Hasil $-\ln|\cos x|+\ln|\sec x+\tan x|+C$. Kosinus negatif namun tidak nol di interval tersebut; argumen $\sec x+\tan x$ juga tidak nol. Nilai mutlak diperlukan agar log real.
3. Simpan $\sin x$, ubah $\sin^2x=1-\cos^2x$. Dengan $u=\cos x$:
```math
-\int (1-u^2)u^5du
=-\frac{\cos^6x}6+\frac{\cos^8x}8+C.
```
4. Simpan $\cos x$. $u=\sin x\gt 0$:
```math
\int(1-u^2)u^{-1/2}du
=2\sqrt{\sin x}-\frac25(\sin x)^{5/2}+C.
```
5. $\cos^4(2x)=3/8+\cos4x/2+\cos8x/8$. Hasil $3x/8+\sin4x/8+\sin8x/64+C$.
6. Produk pertama $(\cos5x-\cos9x)/2$, hasil $\sin5x/10-\sin9x/18+C$. Produk kedua $-\sin^22x=-(1-\cos4x)/2$, hasil $-x/2+\sin4x/8+C$.
7. Pisahkan $\sec^{n-2}x\sec^2x$. Gunakan bagian dengan $u=\sec^{n-2}x$ dan $dv=\sec^2x dx$. Hasil
```math
U_n=\sec^{n-2}x\tan x-(n-2)(U_n-U_{n-2}).
```
Pindahkan $U_n$ sehingga
```math
U_n=\frac{\sec^{n-2}x\tan x}{n-1}+\frac{n-2}{n-1}U_{n-2}.
```
Penyebut tak nol karena $n\ge2$.
8. Integral pertama langsung $u=\tan x$, hasil $\tan^5x/5+C$. Integral kedua tidak memiliki faktor turunan, sehingga $T_4=\tan^3x/3-T_2=\tan^3x/3-\tan x+x+C$.
9. $\cot^2x\csc^3x=\csc^5x-\csc^3x$. Dari reduksi $V_5=-\csc^3x\cot x/4+(3/4)V_3$. Maka
```math
V_5-V_3=-\frac14\csc^3x\cot x+\frac18\csc x\cot x
-\frac18\ln|\csc x-\cot x|+C.
```
10. Bentuknya $\cot^3x\csc^3x$ sebab $\cos^3x/\sin^6x=(\cos x/\sin x)^3(1/\sin x)^3$. Simpan $\csc x\cot x$, gunakan $u=\csc x$, $du=-\csc x\cot xdx$. Integral $-\int(u^2-1)u^2du=-\csc^5x/5+\csc^3x/3+C$. Turunan hasil ialah $\csc^5x\cot x-\csc^3x\cot x=\csc^3x\cot x(\csc^2x-1)=\csc^3x\cot^3x$, persis integran asal pada $\sin x\ne0$.

## Sumber dan batas cakupan

R6 Mark Zegarelli, *Calculus II for Dummies* (2008), Ch7 hlm. 151–164 (PDF +17) dibaca langsung untuk enam primitif, pasangan trig, paritas dan bentuk negatif, reduksi secant/cosecant, serta pemilihan identitas. R4 Michael Spivak, *Calculus*, ed. 4 (2008), Ch19 hlm. 363–388 (PDF +19) bagian relevan: identitas sinus/kosinus, integrasi parsial, rumus reduksi, secant dan cosecant, keluarga latihan pangkat dan derivasi. R3 Thompson dan Gardner, *Calculus Made Easy*, ed. 1998, tabel hlm. 276–278 (PDF +7): primitif trig, rumus reduksi dan produk frekuensi berbeda.

Semua contoh, turunan, penjelasan dan latihan disusun orisinal. Koreksi penting: R6 hlm. 152 memerlukan nilai mutlak pada log, hlm. 153 tanda awal integral sinus ganjil harus negatif setelah $u=\cos x$, dan transformasi pangkat pecahan/negatif membutuhkan domain real sah. Untuk produk frekuensi pada R3 hlm. 278, pembagi frekuensi harus tak nol; kasus resonansi/frekuensi nol ditangani sebelum integrasi. Pada reduksi bagian, persamaan keluarga primitif dipahami hingga konstanta.

Substitusi trig bagi radikal kuadrat, pemilihan cabang sine/tangent/secant, segitiga dan substitusi alternatif merupakan materi bagian berikut. Tidak ada cakupan yang diklaim selesai untuk teknik tersebut dalam bab ini.
