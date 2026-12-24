# Substitusi trigonometri dan hiperbolik

Kita sudah mengintegralkan pangkat fungsi trigonometri. Sekarang kita akan memanfaatkan identitas fungsi tersebut untuk mengubah bentuk akar yang sulit.

Tujuan kita bukan menghafal tiga substitusi secara buta. Kita akan memilih variabel baru, menetapkan intervalnya, mengubah semua faktor, lalu mengembalikan hasilnya ke variabel semula.

## 5. Akar selisih kuadrat: substitusi sinus

### Mengapa sinus?

Misalkan $a,b\gt 0$. Kita menjumpai akar

```math
\sqrt{a^2-bx^2}.
```

Akar bernilai real ketika $\lvert x\rvert\le a/\sqrt b$. Kita mulai pada interval terbuka agar perubahan variabel dapat dilakukan secara mulus.

Dari lingkaran satuan kita mengetahui bahwa $1-\sin^2\theta=\cos^2\theta$. Karena itu kita pilih

```math
x=\frac{a}{\sqrt b}\sin\theta,\qquad
-\frac\pi2\lt \theta\lt \frac\pi2.
```

Pada interval ini kosinus positif. Kita memperoleh

```math
\begin{aligned}
dx&=\frac a{\sqrt b}\cos\theta\,d\theta,\\
\sqrt{a^2-bx^2}
&=a\sqrt{1-\sin^2\theta}\\
&=a\lvert\cos\theta\rvert\\
&=a\cos\theta.
\end{aligned}
```

Langkah nilai mutlak tidak boleh dilompati. Identitas $\sqrt{u^2}=\lvert u\rvert$ berlaku untuk semua real $u$, bukan hanya ketika $u$ positif.

Kata *substitusi* berasal dari Latin *substituere*, yakni menempatkan sesuatu sebagai pengganti. Dalam matematika, penggantian ini harus mempertahankan hubungan matematis antara variabel lama dan baru.

### Contoh: luas irisan elips

Hitung

```math
I=\int\sqrt{25-4x^2}\,dx.
```

Pada interval $-5/2\lt x\lt 5/2$, pilih $x=(5/2)\sin\theta$. Maka

```math
I=\frac{25}{2}\int\cos^2\theta\,d\theta
=\frac{25}{4}(\theta+\sin\theta\cos\theta)+C.
```

Bagaimana kembali ke $x$? Dari definisi substitusi,

```math
\sin\theta=\frac{2x}{5},\qquad
\cos\theta=\frac{\sqrt{25-4x^2}}5.
```

Karena interval sudut telah ditentukan, $\theta=\arcsin(2x/5)$. Jadi

```math
I=\frac{25}{4}\arcsin\frac{2x}{5}
+\frac x2\sqrt{25-4x^2}+C.
```

Diferensiasi kedua suku menunjukkan bahwa faktor tambahan saling menghapus. Hasil turunannya adalah integran semula.

Diagram segitiga dapat membantu untuk $x\ge0$: hipotenusa $5$, panjang sisi tegak $2x$, dan panjang sisi mendatar $\sqrt{25-4x^2}$.

Untuk $x\lt 0$, panjang sisi tegak menjadi $2\lvert x\rvert$, tetapi koordinat tegak dan sinus tetap negatif. Jangan mengganti sinus bertanda dengan panjang sisi tanpa mengembalikan tandanya.

### Integral tentu dan titik ujung

Untuk luas seluruh setengah elips,

```math
\int_{-5/2}^{5/2}\sqrt{25-4x^2}\,dx
=\frac{25}{2}\int_{-\pi/2}^{\pi/2}\cos^2\theta\,d\theta
=\frac{25\pi}{4}.
```

Integran kontinu pada kedua ujung. Jika kita memakai perubahan variabel pada interval terbuka, hasil ini diperoleh dengan mengambil limit ke kedua ujung.

Namun integral $1/\sqrt{25-4x^2}$ pada interval yang sama memiliki singularitas di ujung. Integral tersebut membutuhkan definisi integral tak wajar; nilai kandidat dari primitif tidak dengan sendirinya membuktikan konvergensi.

## 6. Akar jumlah kuadrat: substitusi tangent

Untuk akar $\sqrt{a^2+bx^2}$, gunakan identitas $1+\tan^2\theta=\sec^2\theta$.

```math
\begin{gathered}
x=\frac a{\sqrt b}\tan\theta,\qquad
-\frac\pi2\lt \theta\lt \frac\pi2,\\
dx=\frac a{\sqrt b}\sec^2\theta\,d\theta,\qquad
\sqrt{a^2+bx^2}=a\sec\theta.
\end{gathered}
```

Interval ini memetakan seluruh garis real. Fungsi secant positif di sini, sehingga penghapusan nilai mutlak sah.

### Contoh: penyebut berpangkat tiga

Hitung

```math
\int\frac{dx}{(16+9x^2)^{3/2}}.
```

Dengan $x=(4/3)\tan\theta$, kita mempunyai $dx=(4/3)\sec^2\theta\,d\theta$ dan penyebut $64\sec^3\theta$.

```math
\begin{aligned}
I&=\frac1{48}\int\cos\theta\,d\theta\\
&=\frac1{48}\sin\theta+C.
\end{aligned}
```

Untuk kembali ke $x$, gunakan hubungan

```math
\sin\theta=\frac{3x}{\sqrt{16+9x^2}}.
```

Maka

```math
I=\frac{x}{16\sqrt{16+9x^2}}+C.
```

Periksa dengan aturan hasil bagi. Pembilang turunan bersih bernilai $16$, tepat membatalkan faktor $16$.

### Mengubah pangkat penyebut

Untuk $\int dx/(a^2+bx^2)^2$, substitusi tangent memberikan

```math
\frac1{a^3\sqrt b}\int\cos^2\theta\,d\theta.
```

Pangkat empat dari akar menghasilkan $a^4\sec^4\theta$, bukan $2a^2\sec^4\theta$. Kesalahan dalam faktor tetap dapat mengubah seluruh jawaban.

Hasil umum pada garis real:

```math
\int\frac{dx}{(a^2+bx^2)^2}
=\frac{x}{2a^2(a^2+bx^2)}
+\frac{1}{2a^3\sqrt b}\arctan\frac{\sqrt b\,x}{a}+C.
```

## 7. Akar selisih terbalik: substitusi secant

Untuk $\sqrt{bx^2-a^2}$, domain real terdiri dari dua bagian terpisah: $x\ge a/\sqrt b$ atau $x\le-a/\sqrt b$.

Identitas $\sec^2\theta-1=\tan^2\theta$ memberi ide

```math
x=\frac a{\sqrt b}\sec\theta.
```

Akan tetapi, pilihan sudut menentukan cabang serta tanda akar.

Untuk cabang positif kita gunakan $0\lt \theta\lt \pi/2$.

Untuk cabang negatif kita gunakan $\pi/2\lt \theta\lt \pi$. Di sana secant dan tangent keduanya negatif.

```math
\begin{gathered}
dx=\frac a{\sqrt b}\sec\theta\tan\theta\,d\theta,\\
\sqrt{bx^2-a^2}=a\lvert\tan\theta\rvert.
\end{gathered}
```

Jadi pada cabang positif akar adalah $a\tan\theta$, sedangkan pada cabang negatif akar adalah $-a\tan\theta$.

### Contoh: logaritma pada dua cabang

Hitung $\int dx/\sqrt{9x^2-4}$.

Untuk $x\gt 2/3$, kita pilih $x=(2/3)\sec\theta$. Penggantian menghasilkan

```math
I=\frac13\int\sec\theta\,d\theta
=\frac13\ln\lvert\sec\theta+\tan\theta\rvert+C.
```

Kembali ke $x$:

```math
I=\frac13\ln\left\lvert3x+\sqrt{9x^2-4}\right\rvert+C.
```

Faktor tetap $1/2$ di dalam logaritma dapat diserap ke konstanta.

Apakah rumus yang sama berlaku untuk $x\lt -2/3$? Pada cabang itu, integral baru menjadi $-\frac13\int\sec\theta\,d\theta$. Karena $\tan\theta=-\sqrt{9x^2-4}/2$, hasil awalnya adalah

```math
-\frac13\ln\left\lvert3x-\sqrt{9x^2-4}\right\rvert+C.
```

Kedua bentuk berbeda hanya sebesar konstanta karena

```math
(3x+\sqrt{9x^2-4})(3x-\sqrt{9x^2-4})=4.
```

Maka rumus logaritma pertama berlaku pada kedua cabang, dengan konstanta integral yang boleh berbeda.

### Contoh dengan faktor x

Hitung $\int dx/(x\sqrt{x^2-9})$.

Dengan $x=3\sec\theta$, integral menjadi $\frac13\,d\theta$ pada cabang positif dan $-\frac13\,d\theta$ pada cabang negatif.

Bentuk yang bekerja pada kedua cabang adalah

```math
\frac13\arccos\frac3{\lvert x\rvert}+C.
```

Untuk mengecek cabang negatif, ingat bahwa $d\lvert x\rvert/dx=-1$ ketika $x\lt 0$. Tanda turunan sesuai dengan tanda penyebut $x\sqrt{x^2-9}$.

### Peta pilihan

| Akar | Variabel baru | Cabang |
| --- | --- | --- |
| $\sqrt{a^2-bx^2}$ | $x=(a/\sqrt b)\sin\theta$ | $-\pi/2\lt \theta\lt \pi/2$ |
| $\sqrt{a^2+bx^2}$ | $x=(a/\sqrt b)\tan\theta$ | $-\pi/2\lt \theta\lt \pi/2$ |
| $\sqrt{bx^2-a^2}$ | $x=(a/\sqrt b)\sec\theta$ | $0\lt \theta\lt \pi/2$ atau $\pi/2\lt \theta\lt \pi$ |

Semua baris memerlukan $a,b\gt 0$. Jika salah satu nol, analisis bentuk akar langsung; jangan memakai penggantian yang membagi dengan nol.

## 8. Kuadrat sempurna dan substitusi rasional trigonometri

### Lengkapi kuadrat sebelum memilih metode

Pertimbangkan

```math
x^2+6x+13=(x+3)^2+4.
```

Dengan demikian, $u=x+3$ mengubah bentuk akar menjadi $\sqrt{u^2+4}$. Setelah itu tangent atau hiperbolik dapat menghilangkan akar.

Tidak semua akar memerlukan trigonometri. Contohnya,

```math
\int\frac{x+3}{\sqrt{x^2+6x+13}}\,dx
=\sqrt{x^2+6x+13}+C.
```

Substitusi langsung $u=x^2+6x+13$ lebih singkat karena turunan kuadrat sudah muncul.

Sebaliknya, untuk

```math
\int\frac{dx}{x^2+6x+13},
```

lengkapi kuadrat, lalu gunakan primitif arctangent:

```math
\frac12\arctan\frac{x+3}{2}+C.
```

Strategi yang baik dimulai dari pemeriksaan struktur, bukan dari metode yang paling rumit.

### Substitusi setengah sudut rasional

Misalkan integran merupakan fungsi rasional dari $\sin x$ dan $\cos x$. Kita pilih

```math
t=\tan\frac x2.
```

Dengan identitas sudut ganda,

```math
\sin x=\frac{2t}{1+t^2},\qquad
\cos x=\frac{1-t^2}{1+t^2}.
```

Dari diferensiasi $t$,

```math
dt=\frac12(1+t^2)\,dx,\qquad
dx=\frac{2\,dt}{1+t^2}.
```

Karena itu, integran rasional tersebut berubah menjadi fungsi rasional dari $t$.

Pada interval $((2k-1)\pi,(2k+1)\pi)$ untuk bilangan bulat $k$, fungsi $t$ terdefinisi dan dapat dibalik. Ujung interval adalah titik ketika $\tan(x/2)$ tidak terdefinisi.

Apabila integran awal tetap terdefinisi di titik tersebut, singularitas ini milik representasi baru, bukan fungsi semula.

### Contoh

```math
\int\frac{dx}{3+2\cos x}
=\int\frac{2\,dt}{5+t^2}
=\frac2{\sqrt5}\arctan\frac{t}{\sqrt5}+C.
```

Setelah mengembalikan $t=\tan(x/2)$, kita mendapat primitif pada satu interval penggantian.

Untuk integral dari $0$ ke $2\pi$, terdapat titik pemisah $\pi$. Kita harus membagi integral dan memakai limit yang sesuai. Kedua potongan memberikan total $2\pi/\sqrt5$.

Jangan mengurangi nilai primitif cabang utama di $0$ dan $2\pi$ tanpa penyesuaian: kedua nilai tangent setengah sudut nol, tetapi luas integral positif.

Bentuk rasional baru dapat membutuhkan pembagian polinomial atau pecahan parsial. Metode pecahan parsial akan dipelajari berikutnya.

## 9. Fungsi hiperbolik dan substitusi alternatif

Fungsi sinus dan kosinus terkait dengan lingkaran. Fungsi hiperbolik terkait dengan hiperbola $X^2-Y^2=1$.

Kata *hiperbola* berasal dari bahasa Yunani *hyperbolē*, yang secara harfiah berarti melampaui. Di sini kata tersebut menunjuk pada kurva tertentu, bukan pada kiasan berlebihan.

Definisikan

```math
\cosh t=\frac{e^t+e^{-t}}2,\qquad
\sinh t=\frac{e^t-e^{-t}}2.
```

Dari definisi,

```math
\cosh^2t-\sinh^2t=1,\qquad
(\sinh t)'=\cosh t,\qquad
(\cosh t)'=\sinh t.
```

Bentuk pertama diperoleh dengan mengurangkan dua ekspansi kuadrat. Suku eksponensial kuadrat saling menghapus dan sisanya bernilai satu.

Fungsi $\sinh$ meningkat pada seluruh garis real karena $\cosh t\gt 0$. Fungsi $\cosh$ genap, mencapai minimum $1$ pada nol, dan meningkat pada $t\gt 0$.

### Fungsi invers

Jika $z=\sinh t$, misalkan $w=e^t\gt 0$. Persamaan menjadi $2z=w-1/w$.

```math
w^2-2zw-1=0.
```

Satu-satunya akar positif ialah $w=z+\sqrt{z^2+1}$. Maka

```math
\operatorname{arsinh}z=\ln(z+\sqrt{z^2+1}),\qquad z\in\mathbb R.
```

Untuk $z=\cosh t$, kita pilih $t\ge0$, sehingga $w\ge1$.

```math
\operatorname{arcosh}z=\ln(z+\sqrt{z^2-1}),\qquad z\ge1.
```

Rumus arcosh tidak memberi invers tunggal jika kita membiarkan seluruh garis real menjadi domain cosh.

### Akar jumlah kuadrat dengan sinh

```math
x=\frac a{\sqrt b}\sinh t,\qquad
dx=\frac a{\sqrt b}\cosh t\,dt,\qquad
\sqrt{a^2+bx^2}=a\cosh t.
```

Karena cosh positif, tidak ada pergantian tanda akar. Misalnya,

```math
\int\frac{dx}{\sqrt{25+4x^2}}
=\frac12\int dt
=\frac12\operatorname{arsinh}\frac{2x}{5}+C.
```

Bentuk ekuivalen:

```math
\frac12\ln(2x+\sqrt{25+4x^2})+C.
```

Argumen logaritma selalu positif karena akar lebih besar dari $2\lvert x\rvert$.

### Akar selisih terbalik dengan cosh

Untuk $x\gt a/\sqrt b$, pilih $x=(a/\sqrt b)\cosh t$ dengan $t\gt 0$. Akar adalah $a\sinh t$.

Untuk $x\lt -a/\sqrt b$, pilih $x=-(a/\sqrt b)\cosh t$ dengan $t\gt 0$. Akar tetap $a\sinh t$, tetapi diferensial berubah tanda.

Misalnya

```math
\int\frac{dx}{\sqrt{4x^2-9}}
=\begin{cases}
\frac12\operatorname{arcosh}(2x/3)+C_+, & x\gt 3/2,\\
-\frac12\operatorname{arcosh}(-2x/3)+C_-, & x\lt -3/2.
\end{cases}
```

Kedua cabang mempunyai konstanta yang independen.

Dari epistemologi matematika, yaitu kajian mengenai dasar dan cara memperoleh pengetahuan yang sah (Yunani *epistēmē*, pengetahuan, dan *logos*, pembahasan), kita pelajari satu hal penting: hasil yang terlihat serupa belum tentu berlaku pada domain yang sama. Pembuktian identitas, pemilihan cabang, serta verifikasi turunan bersama-sama menentukan apakah sebuah primitif benar.

## Latihan bertahap

Kerjakan pada setiap interval terbuka real tempat integran terdefinisi. Sertakan konstanta pada integral tak tentu dan jelaskan pilihan cabang bila memakai secant atau cosh negatif.


1. Tentukan domain $\sqrt{36-9x^2}$ dan substitusi sinus yang sesuai.
2. Turunkan $dx$ dan bentuk akar pada soal 1.
3. Hitung $\int dx/\sqrt{36-9x^2}$.
4. Hitung $\int\sqrt{9-x^2}\,dx$.
5. Hitung $\int dx/\sqrt{1-16x^2}$.
6. Hitung $\int x/\sqrt{49-x^2}\,dx$ dengan metode singkat.
7. Hitung $\int x^2/\sqrt{16-x^2}\,dx$.
8. Hitung $\int dx/(25-x^2)^{3/2}$.
9. Hitung $\int dx/(4-9x^2)^{3/2}$.
10. Hitung $\int_{-3}^3\sqrt{9-x^2}\,dx$.
11. Jelaskan tanda sinus dan kosinus dalam substitusi sinus untuk $x=-1$, $a=2$, $b=1$.
12. Tentukan penggantian tangent untuk $\sqrt{9+25x^2}$ beserta diferensial.
13. Hitung $\int dx/(9+25x^2)$.
14. Hitung $\int dx/(9+25x^2)^{3/2}$.
15. Hitung $\int dx/(1+x^2)^2$.
16. Hitung $\int dx/(4+x^2)^2$.
17. Hitung $\int x/\sqrt{1+7x^2}\,dx$.
18. Hitung $\int \sqrt{1+x^2}\,dx$.
19. Hitung $\int x^2/(1+x^2)^{3/2}\,dx$.
20. Hitung $\int_0^2 dx/(4+x^2)^{3/2}$.
21. Tentukan tanda $\sec\theta,\tan\theta$ dalam cabang positif dan negatif untuk $\sqrt{x^2-16}$.
22. Hitung $\int dx/\sqrt{x^2-16}$.
23. Hitung $\int dx/\sqrt{25x^2-4}$.
24. Hitung $\int dx/(x\sqrt{x^2-4})$ pada kedua cabang.
25. Hitung $\int dx/(x^2\sqrt{x^2-1})$.
26. Hitung $\int dx/(x^2-9)^{3/2}$.
27. Hitung $\int x/\sqrt{4x^2-9}\,dx$.
28. Hitung $\int\sqrt{x^2-1}\,dx$.
29. Hitung $\int_2^3 dx/\sqrt{x^2-1}$.
30. Jelaskan mengapa $\sqrt{\tan^2\theta}=\tan\theta$ salah untuk $\theta=3\pi/4$.
31. Lengkapi kuadrat $x^2-8x+20$.
32. Hitung $\int dx/(x^2-8x+20)$.
33. Hitung $\int(x-4)\,dx/\sqrt{x^2-8x+20}$.
34. Hitung $\int dx/\sqrt{x^2-8x+20}$.
35. Hitung $\int dx/\sqrt{12-2x-x^2}$.
36. Lengkapi kuadrat $x^2+2x-8$ dan tentukan dua cabang akar real.
37. Hitung $\int dx/\sqrt{x^2+2x-8}$.
38. Turunkan rumus $\sin x=2t/(1+t^2)$ untuk $t=\tan(x/2)$.
39. Turunkan rumus $\cos x=(1-t^2)/(1+t^2)$.
40. Hitung $\int dx/(2+\cos x)$ menggunakan $t$.
41. Hitung $\int dx/(2-\cos x)$ menggunakan $t$.
42. Hitung $\int dx/(1+\cos x)$ pada satu interval reguler.
43. Hitung $\int_0^\pi dx/(2+\cos x)$ melalui limit.
44. Jelaskan alasan pemisahan pada $x=\pi$ untuk integral penuh fungsi soal 40.
45. Buktikan $\cosh^2t-\sinh^2t=1$ lewat ekspansi definisi.
46. Buktikan bahwa $\sinh$ memiliki invers pada seluruh garis real.
47. Hitung $\int dx/\sqrt{4+9x^2}$ dengan sinh.
48. Hitung $\int dx/\sqrt{4x^2-1}$ menggunakan cosh pada cabang positif dan negatif.
49. Hitung $\int\sqrt{4+x^2}\,dx$ dengan sinh dan identitas $\cosh(2t)=2\cosh^2t-1$.
50. Hitung $\int dx/(9+x^2)^{3/2}$ dengan sinh.
51. Turunkan $\operatorname{arsinh}x$ dari bentuk logaritmanya.
52. Turunkan $\operatorname{arcosh}x$ untuk $x\gt 1$.
53. Hitung $\int dx/\sqrt{x^2+2x+2}$ lewat translasi dan sinh.
54. Berikan contoh akar yang lebih mudah ditangani oleh substitusi langsung daripada trigonometrik.

## Pembahasan latihan

1. Domain $[-2,2]$. Pilih $x=2\sin\theta$ pada $(-\pi/2,\pi/2)$.
2. $dx=2\cos\theta\,d\theta$; akar $6\cos\theta$ sebab kosinus positif.
3. Faktor baru $1/3$, sehingga hasil $\frac13\arcsin(x/2)+C$.
4. Pilih $x=3\sin\theta$. Integral menjadi $9\int\cos^2\theta\,d\theta$. Hasil $\frac x2\sqrt{9-x^2}+\frac92\arcsin(x/3)+C$.
5. $u=4x$, hasil $\frac14\arcsin(4x)+C$.
6. Dengan $u=49-x^2$, diperoleh $-\sqrt{49-x^2}+C$.
7. $x=4\sin\theta$ memberi $16\int\sin^2\theta\,d\theta$. Hasil $8\arcsin(x/4)-\frac x2\sqrt{16-x^2}+C$.
8. Diferensiasi $x/\sqrt{25-x^2}$ memberi $25/(25-x^2)^{3/2}$. Hasil $\frac{x}{25\sqrt{25-x^2}}+C$.
9. Dengan pemeriksaan yang sama, hasil $\frac{x}{4\sqrt{4-9x^2}}+C$.
10. Ini luas setengah lingkaran berjari-jari $3$, yakni $9\pi/2$; substitusi sinus juga memberi $9\int_{-\pi/2}^{\pi/2}\cos^2\theta\,d\theta$.
11. $\sin\theta=-1/2$ dan $\cos\theta=\sqrt3/2$. Segitiga memakai panjang positif, tetapi koordinat tegak negatif.
12. $x=(3/5)\tan\theta$, $dx=(3/5)\sec^2\theta\,d\theta$, akar $3\sec\theta$.
13. $u=5x/3$ memberi $\frac1{15}\arctan(5x/3)+C$.
14. Penggantian memberi $\frac1{45}\int\cos\theta\,d\theta$; hasil $\frac{x}{9\sqrt{9+25x^2}}+C$.
15. $x=\tan\theta$ memberi $\int\cos^2\theta\,d\theta$; hasil $\frac{x}{2(1+x^2)}+\frac12\arctan x+C$.
16. Rumus pangkat dua dengan $a=2,b=1$ memberi $\frac{x}{8(4+x^2)}+\frac1{16}\arctan(x/2)+C$.
17. $u=1+7x^2$ memberi $\sqrt{1+7x^2}/7+C$.
18. $x=\tan\theta$ memberi $\int\sec^3\theta\,d\theta$. Gunakan reduksi secant. Hasil $\frac12[x\sqrt{1+x^2}+\ln(x+\sqrt{1+x^2})]+C$.
19. Tulis $x^2=(1+x^2)-1$. Integran menjadi $1/\sqrt{1+x^2}-1/(1+x^2)^{3/2}$. Hasil $\operatorname{arsinh}x-x/\sqrt{1+x^2}+C$.
20. Primitif $x/(4\sqrt{4+x^2})$ memberi $\sqrt2/8$.
21. Pada $0\lt \theta\lt \pi/2$ keduanya positif; pada $\pi/2\lt \theta\lt \pi$ keduanya negatif dan $\lvert\tan\theta\rvert=-\tan\theta$.
22. Karena akar lebih kecil dari $\lvert x\rvert$, argumen $x+\sqrt{x^2-16}$ tidak nol. Hasil $\ln\lvert x+\sqrt{x^2-16}\rvert+C$.
23. $u=5x$ memberi $\frac15\ln\lvert5x+\sqrt{25x^2-4}\rvert+C$.
24. Hasil $\frac12\arccos(2/\lvert x\rvert)+C$. Turunannya bertanda negatif pada cabang negatif.
25. Hasil $\sqrt{x^2-1}/x+C$. Diferensiasi memberi $[x^2-(x^2-1)]/[x^2\sqrt{x^2-1}]$.
26. Hasil $-x/(9\sqrt{x^2-9})+C$. Tanda minus muncul karena turunan $x/\sqrt{x^2-9}$ mempunyai pembilang $-9$.
27. $u=4x^2-9$ memberi $\sqrt{4x^2-9}/4+C$.
28. Gunakan integrasi parsial atau secant. Hasil $\frac12[x\sqrt{x^2-1}-\ln\lvert x+\sqrt{x^2-1}\rvert]+C$.
29. Nilai $\ln((3+\sqrt8)/(2+\sqrt3))$.
30. $\tan(3\pi/4)=-1$ sedangkan akar kuadrat dari $1$ bernilai $1$.
31. $(x-4)^2+4$.
32. Translasi $u=x-4$ memberi $\frac12\arctan((x-4)/2)+C$.
33. Hasil $\sqrt{x^2-8x+20}+C$.
34. Hasil $\operatorname{arsinh}((x-4)/2)+C$.
35. $12-2x-x^2=13-(x+1)^2$. Hasil $\arcsin((x+1)/\sqrt{13})+C$.
36. $(x+1)^2-9$. Domain akar $x\le-4$ atau $x\ge2$.
37. Hasil $\ln\lvert x+1+\sqrt{x^2+2x-8}\rvert+C$, pada masing-masing cabang terbuka.
38. $\sin x=2\sin(x/2)\cos(x/2)$. Bagi pembilang dan penyebut bentuk ini dengan $\cos^2(x/2)$ menggunakan $1=\sin^2(x/2)+\cos^2(x/2)$.
39. $\cos x=\cos^2(x/2)-\sin^2(x/2)$. Operasi yang sama memberi $(1-t^2)/(1+t^2)$.
40. Integral baru $2\int dt/(3+t^2)$. Hasil $\frac2{\sqrt3}\arctan(t/\sqrt3)+C$.
41. Integral baru $2\int dt/(1+3t^2)$. Hasil $\frac2{\sqrt3}\arctan(\sqrt3t)+C$.
42. Integral baru $\int dt$ sehingga hasil $\tan(x/2)+C$.
43. Pada $0\le x\lt \pi$, $t$ bergerak dari nol menuju tak hingga. Nilai integral $\frac2{\sqrt3}(\pi/2)=\pi/\sqrt3$.
44. Fungsi $t=\tan(x/2)$ tidak terdefinisi di $\pi$. Integran asal kontinu, tetapi representasi $t$ membutuhkan dua interval dan konstanta primitif yang diselaraskan.
45. Ekspansi memberi $(e^{2t}+2+e^{-2t})/4-(e^{2t}-2+e^{-2t})/4=1$.
46. Turunannya $\cosh t\gt 0$, sehingga meningkat ketat. Limitnya $-\infty$ dan $+\infty$ pada kedua ujung garis real; teorema nilai antara memberi surjektivitas.
47. $x=(2/3)\sinh t$ mengubah integral menjadi $(1/3)\int dt$. Hasil $\frac13\operatorname{arsinh}(3x/2)+C$.
48. Untuk $x\gt 1/2$, hasil $\frac12\operatorname{arcosh}(2x)+C_+$. Untuk $x\lt -1/2$, hasil $-\frac12\operatorname{arcosh}(-2x)+C_-$.
49. $x=2\sinh t$ memberi $4\int\cosh^2t\,dt=2t+\sinh(2t)+C$. Kembalikan $t$ dan dapatkan $\frac x2\sqrt{4+x^2}+2\operatorname{arsinh}(x/2)+C$.
50. $x=3\sinh t$ memberi $\frac19\int dt/\cosh^2t$. Turunan $\tanh t=\sinh t/\cosh t$ adalah $1/\cosh^2t$. Hasil $x/(9\sqrt{9+x^2})+C$.
51. Turunan logaritma ialah $(1+x/\sqrt{x^2+1})/(x+\sqrt{x^2+1})=1/\sqrt{x^2+1}$.
52. Dengan operasi serupa, hasil $1/\sqrt{x^2-1}$ pada $x\gt 1$.
53. Bentuk kuadrat $(x+1)^2+1$, hasil $\operatorname{arsinh}(x+1)+C$.
54. Misalnya $\int x\sqrt{x^2+5}\,dx$. Dengan $u=x^2+5$ langsung diperoleh $(x^2+5)^{3/2}/3+C$.

## Evaluasi mandiri

Jangan lihat pembahasan sebelum mengerjakan. Setiap soal bernilai empat poin: satu pemilihan strategi dan domain, dua manipulasi yang benar, satu verifikasi atau interpretasi.

1. Hitung $\int\sqrt{16-9x^2}\,dx$ dan nyatakan interval kerja.
2. Hitung $\int dx/(36+4x^2)^{3/2}$ dengan tangent.
3. Hitung $\int dx/(x\sqrt{x^2-25})$ dan buktikan berlaku pada cabang negatif.
4. Hitung $\int\sqrt{9x^2-4}\,dx$ pada kedua cabang.
5. Hitung $\int_{-2}^2\sqrt{4-x^2}\,dx$ dengan penggantian sinus.
6. Hitung $\int dx/\sqrt{7+6x-x^2}$ melalui kuadrat sempurna.
7. Hitung $\int_0^{2\pi}dx/(4+\cos x)$ dengan penggantian setengah sudut dan titik pemisah.
8. Turunkan invers sinh dengan menyelesaikan persamaan kuadrat dalam $e^t$.
9. Hitung $\int\sqrt{9+x^2}\,dx$ menggunakan fungsi hiperbolik.
10. Bandingkan metode langsung dan substitusi trigonometri untuk $\int x\,dx/\sqrt{13+4x^2}$. Jelaskan mana yang lebih sederhana.

## Pembahasan evaluasi

1. Interval $-4/3\lt x\lt 4/3$. Pilih $x=(4/3)\sin\theta$. Integral baru ialah $(16/3)\int\cos^2\theta\,d\theta$. Kembalikan variabel:

   ```math
   \frac x2\sqrt{16-9x^2}+\frac83\arcsin(3x/4)+C.
   ```

   Diferensiasi kedua suku memberi akar semula.

2. Ambil $x=3\tan\theta$. Integral menjadi $\frac1{72}\int\cos\theta\,d\theta$, lalu hasilnya

   ```math
   \frac{x}{36\sqrt{36+4x^2}}+C.
   ```

   Domain seluruh real. Turunan hasil memberi penyebut berpangkat tiga.

3. Pada $\lvert x\rvert\gt 5$, hasilnya

   ```math
   \frac15\arccos\frac5{\lvert x\rvert}+C.
   ```

   Untuk $x\lt  -5$, tuliskan $5/\lvert x\rvert=-5/x$. Turunannya $5/x^2$. Turunan arccos memberi $-1/(x^2\sqrt{1-25/x^2})=1/(x\sqrt{x^2-25})$. Tanda negatif dipertahankan.

4. Gunakan $u=3x$, lalu primitif akar selisih terbalik:

   ```math
   \frac x2\sqrt{9x^2-4}-\frac23\ln\lvert3x+\sqrt{9x^2-4}\rvert+C.
   ```

   Domain $x\lt -2/3$ atau $x\gt 2/3$. Konstanta boleh berbeda pada kedua cabang. Diferensiasi menggunakan turunan log $3/\sqrt{9x^2-4}$.

5. Ambil $x=2\sin\theta$ dan batas $-\pi/2$ sampai $\pi/2$.

   ```math
   4\int_{-\pi/2}^{\pi/2}\cos^2\theta\,d\theta=2\pi.
   ```

   Integran kontinu di ujung; hasil merupakan luas setengah lingkaran.

6. $7+6x-x^2=16-(x-3)^2$. Pilih $x-3=4\sin\theta$, pada $-1\lt x\lt 7$. Hasil $\arcsin((x-3)/4)+C$.

7. Integral baru $2\int dt/(5+3t^2)$. Primitifnya $\frac2{\sqrt{15}}\arctan(t\sqrt{3/5})$. Dari $0$ ke $\pi$, $t$ menuju $+\infty$; dari $\pi$ ke $2\pi$, $t$ bermula dari $-\infty$ menuju nol.

   ```math
   I=\frac\pi{\sqrt{15}}+\frac\pi{\sqrt{15}}=\frac{2\pi}{\sqrt{15}}.
   ```

   Kedua potongan positif; hasil nol dari pengurangan cabang yang salah harus ditolak.

8. $2z=e^t-e^{-t}$. Letakkan $w=e^t\gt 0$, sehingga $w^2-2zw-1=0$. Akar $z-\sqrt{z^2+1}$ negatif, dan akar positif $z+\sqrt{z^2+1}$. Maka $\operatorname{arsinh}z=\ln(z+\sqrt{z^2+1})$. Domain seluruh real.

9. $x=3\sinh t$. Integral menjadi $9\int\cosh^2t\,dt$. Gunakan identitas sudut ganda, lalu

   ```math
   \frac x2\sqrt{9+x^2}+\frac92\operatorname{arsinh}(x/3)+C.
   ```

   Keduanya real pada seluruh garis real. Verifikasi dengan mendiferensiasikan hasil dan menyederhanakannya hingga kembali ke integran.

10. Pilih $u=13+4x^2$, sehingga $du=8x\,dx$. Hasil $\sqrt{13+4x^2}/4+C$. Alternatif $x=(\sqrt{13}/2)\tan\theta$ membutuhkan faktor $\sec^2\theta$ dan manipulasi trig tambahan, tetapi hasil sama. Penggantian langsung lebih sederhana karena turunan bentuk di dalam akar tersedia.

### Kriteria penguasaan

Target minimal $32/40$. Bila tanda secant, nilai mutlak, atau pemisahan cabang pada soal 3–4 dan 7 masih salah, kembali ke penetapan interval sebelum melanjutkan. Kesalahan tersebut bukan sekadar kesalahan hitung; ia dapat mengubah validitas primitif.

## Referensi dan audit cakupan

Materi asli bab ini disusun dari keluarga konsep serta metode dalam sumber R6 Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 7, hlm. 164–172; R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 19, hlm. 363–388, khususnya substitusi akar dan rasional trigonometri; R3 Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy* (1998), Bab XX hlm. 227–234 dan Bab XXIII hlm. 263–275 untuk substitusi hiperbolik dan hubungan logaritma.

Contoh dan latihan dibuat baru. Audit terhadap sumber memperhatikan koefisien kuadrat radikal dan pangkat penyebut, nilai mutlak pada secant dan logaritma, serta cabang invers. Prasyarat identitas trigonometri telah dibahas sebelumnya. Kurva panjang busur yang memakai hiperbolik dan integral tak wajar dengan singularitas ujung dibahas lebih lanjut dalam bab aplikasi; bab ini tidak menyatakan kedua topik itu selesai.
