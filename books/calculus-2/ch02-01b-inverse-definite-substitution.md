# Bab 2.1 B — Substitusi balik, batas integral, dan pilihan variabel

Pada bagian A kita mempelajari substitusi yang langsung muncul dari aturan rantai. Sekarang kita menghadapi situasi yang berbeda: integran tidak mengandung seluruh turunan yang kita butuhkan, dan kita harus menyatakan variabel lama melalui variabel baru.

Tujuan bab ini bukan menghafal lebih banyak rumus. Tujuannya adalah mengetahui kapan perubahan variabel sah dan kapan perubahan itu menghilangkan informasi.

## Substitusi melalui fungsi invers (CII02.06)

### Dari persamaan menuju cabang invers

Kata *invers* berasal dari gagasan Latin *invertere*, membalik. Invers fungsi bukan sekadar bilangan kebalikan. Invers membalik hubungan input dan output.

Ambil fungsi $g(x)=x^2$. Jika kita memilih $u=g(x)$, maka $u$ tidak menentukan satu $x$ pada seluruh garis bilangan.

Untuk $u=9$ terdapat dua kemungkinan: $x=3$ dan $x=-3$.

Agar invers merupakan fungsi, kita membatasi domain:

- Pada $x\gt 0$, inversnya $x=\sqrt u$.
- Pada $x\lt 0$, inversnya $x=-\sqrt u$.

Masing-masing disebut **cabang**. Cabang berarti bagian dari hubungan yang telah dipilih sehingga setiap input baru menghasilkan tepat satu output lama.

Sekarang ambil $g:I\to J$, dengan $I$ suatu interval. Asumsikan $g$ terdiferensialkan kontinu, satu-ke-satu, dan $g'(x)\ne0$ pada $I$. Tuliskan $h=g^{-1}$.

Turunan invers diperoleh dengan menurunkan identitas berikut.

```math
g(h(u))=u.
```

Aturan rantai memberi

```math
g'(h(u))h'(u)=1.
```

Karena faktor pertama tidak nol,

```math
h'(u)=\frac1{g'(h(u))}.
```

Syarat turunan tidak nol memastikan langkah pembagian sah. Satu-ke-satu saja tidak menjamin bahwa invers memiliki turunan hingga di setiap titik. Contohnya $g(x)=x^3$ di nol; invers akar pangkat tiga memiliki kemiringan yang tidak hingga di nol.

### Teorema substitusi balik

Misalkan $F$ kontinu pada $I$. Dengan hipotesis di atas, bentuk integral pada variabel baru adalah

```math
\int F(x)\,dx=\left.\int F(h(u))h'(u)\,du\right|_{u=g(x)}.
```

Notasi di kanan berarti: cari satu antiturunan $K$ dari $F(h(u))h'(u)$, kemudian tulis $K(g(x))+C$.

**Bukti.** Karena $h(g(x))=x$,

```math
\begin{aligned}
\frac{d}{dx}K(g(x))
&=K'(g(x))g'(x)\\
&=F(h(g(x)))h'(g(x))g'(x)\\
&=F(x).
\end{aligned}
```

Teorema ini menjelaskan mengapa penulisan $dx=h'(u)\,du$ bekerja. Kita tidak menganggap $dx$ sebagai bilangan bebas yang dapat dibagi sembarang.

### Contoh 1: akar yang tidak membawa seluruh turunannya

Cari antiturunan $1/(2+\sqrt x)$ pada $x\gt 0$.

Pilih $u=\sqrt x$. Kita tidak melihat faktor $1/(2\sqrt x)$ di integran semula. Tetapi kita dapat membalik substitusi: $x=u^2$, $dx=2u\,du$, dengan $u\gt 0$.

```math
\begin{aligned}
\int\frac{dx}{2+\sqrt x}
&=\int\frac{2u}{2+u}\,du\\
&=\int\left(2-\frac4{u+2}\right)du\\
&=2u-4\ln(u+2)+C.
\end{aligned}
```

Masukkan kembali $u=\sqrt x$.

```math
2\sqrt x-4\ln(2+\sqrt x)+C.
```

Periksa dengan menurunkannya pada $x\gt 0$.

```math
\frac1{\sqrt x}-\frac2{\sqrt x(2+\sqrt x)}
=\frac1{2+\sqrt x}.
```

Perhatikan bahwa dua suku turunan tampak singular di nol jika dilihat terpisah. Integran semula justru kontinu di nol. Untuk integral tentu yang menyertakan ujung nol, gunakan substitusi parametrik $x=u^2$ langsung (dibahas di bawah), atau ambil limit dari interval yang menjauhi nol. Jangan menyimpulkan integran semula singular hanya karena ekspresi turunan antara terlihat demikian.

### Contoh 2: eksponensial, kebalikan, dan domain

Hitung

```math
\int\frac{dx}{3+e^x}.
```

Pilih $u=e^x$, sehingga $u\gt 0$, $x=\ln u$ dan $dx=du/u$.

```math
\begin{aligned}
\int\frac{dx}{3+e^x}
&=\int\frac{du}{u(3+u)}\\
&=\frac13\int\left(\frac1u-\frac1{u+3}\right)du\\
&=\frac13(\ln u-\ln(u+3))+C\\
&=\frac{x-\ln(3+e^x)}3+C.
\end{aligned}
```

Identitas pecahan pada baris kedua dapat diperiksa dengan menyamakan penyebut. Kita akan menyelidiki pemecahan pecahan secara sistematis pada bab khusus nanti.

### Contoh 3: dua cabang menghasilkan dua tanda

Hitung $\int 1/(1+x^2)\,dx$ melalui $u=x^2$. Ini bukan pilihan paling efisien; kita sengaja memilihnya untuk mengamati tanda.

Jika $x\gt 0$, maka $x=\sqrt u$ dan

```math
dx=\frac{1}{2\sqrt u}\,du.
```

Jika $x\lt 0$, maka $x=-\sqrt u$ dan

```math
dx=-\frac{1}{2\sqrt u}\,du.
```

Pada cabang positif, integral menjadi

```math
\int\frac{du}{2\sqrt u(1+u)}.
```

Substitusi berikutnya $v=\sqrt u$ memberikan $\arctan v+C$. Kembali ke $x\gt 0$, hasilnya $\arctan x+C$.

Pada cabang negatif, tanda minus menghasilkan $-\arctan\sqrt u+C$. Karena $\sqrt{x^2}=-x$ pada $x\lt 0$, hasilnya kembali $\arctan x+C$.

Menghapus tanda minus pada cabang negatif akan menghasilkan fungsi dengan turunan berlawanan. Satu rumus antiturunan global $\arctan x$ dapat diperiksa langsung; konstruksi per cabang tidak otomatis membuktikan sambungan di nol.

### Contoh 4: memilih parameter baru

Kita juga boleh memulai dari $x=h(u)$, bukan selalu $u=g(x)$.

Contohnya, untuk akar $\sqrt{16-x^2}$, pilih $x=4\sin t$ pada $-\pi/2\lt t\lt \pi/2$. Cabang tersebut menjamin $\cos t\gt 0$.

```math
\sqrt{16-x^2}=4\sqrt{\cos^2t}=4\cos t.
```

Karena $dx=4\cos t\,dt$,

```math
\begin{aligned}
\int\sqrt{16-x^2}\,dx
&=16\int\cos^2t\,dt\\
&=8t+4\sin(2t)+C\\
&=8\arcsin(x/4)+\frac{x}{2}\sqrt{16-x^2}+C.
\end{aligned}
```

Jika kita memilih cabang dengan $\cos t\lt 0$, akar di atas bernilai $-4\cos t$, bukan $4\cos t$. Pada bab trigonometri kita akan mengembangkan teknik ini untuk ketiga bentuk akar kuadrat.

### Jebakan: menyederhanakan tanpa memperhatikan interval

Pada $\int dx/(x-2)$, antiturunan yang benar adalah $\ln|x-2|+C$ di setiap interval yang tidak melintasi 2.

Mengganti dengan $\ln(x-2)$ hanya sah di $x\gt 2$. Pada $x\lt 2$, gunakan $\ln(2-x)$.

Primitif pada dua interval terpisah boleh memiliki dua konstanta yang berbeda. Satu simbol $C$ biasanya dipahami sebagai konstanta pada interval kerja, bukan syarat kesamaan di seluruh domain terputus.

## Mengubah batas integral tentu (CII02.07)

Kata *definit* berkaitan dengan Latin *definire*, memberi batas. Integral tentu memiliki dua batas dan menghasilkan bilangan, bukan keluarga antiturunan.

Misalkan $g$ terdiferensialkan kontinu pada $[a,b]$ dan $f$ kontinu pada suatu interval yang memuat seluruh gambar $g([a,b])$.

```math
\int_a^b f(g(x))g'(x)\,dx
=\int_{g(a)}^{g(b)} f(u)\,du.
```

**Bukti.** Ambil satu antiturunan $H$ dari $f$. Dengan Teorema Dasar Kalkulus dan aturan rantai,

```math
\begin{aligned}
\int_a^b f(g(x))g'(x)\,dx
&=[H(g(x))]_a^b\\
&=H(g(b))-H(g(a))\\
&=\int_{g(a)}^{g(b)}f(u)\,du.
\end{aligned}
```

Inilah bentuk **tarik balik** (pullback) integral pada satu dimensi. Yang ditarik balik adalah bentuk $f(u)\,du$ melalui $u=g(x)$ sehingga muncul faktor $g'(x)$.

Syarat satu-ke-satu tidak dipakai dalam bukti ini. Yang dibutuhkan adalah kontinuitas pada seluruh jalur gambar dan aturan rantai. Namun jika kita perlu memakai invers untuk menyatakan $x$ melalui $u$, barulah kita memerlukan cabang yang cocok.

### Contoh 5: dua cara yang sama sahnya

Hitung

```math
\int_1^3\frac{x}{1+x^2}\,dx.
```

Ambil $u=1+x^2$, sehingga $x\,dx=du/2$.

Cara pertama: cari antiturunan dalam $x$, kemudian evaluasi.

```math
\left[\frac12\ln(1+x^2)\right]_1^3
=\frac12\ln 5.
```

Cara kedua: ubah kedua batas sebelum mengintegralkan. Pada $x=1$, $u=2$; pada $x=3$, $u=10$.

```math
\frac12\int_2^{10}\frac{du}{u}
=\frac12\ln5.
```

Jangan mengevaluasi $\ln u$ memakai batas 1 dan 3 karena keduanya merupakan nilai $x$, bukan $u$.

### Contoh 6: orientasi terbalik

Hitung

```math
\int_0^2\frac{dx}{5-x}.
```

Ambil $u=5-x$, sehingga $du=-dx$. Batas berubah dari 5 menjadi 3.

```math
-\int_5^3\frac{du}{u}
=\int_3^5\frac{du}{u}
=\ln(5/3).
```

**Orientasi** adalah arah perjalanan dari batas awal menuju batas akhir. Integral berarah memenuhi $\int_b^a f=-\int_a^b f$.

Perhatikan dua tanda: satu dari turunan substitusi dan satu dari pembalikan batas. Jangan membalik batas sambil melupakan minus yang sebelumnya sudah dipakai.

### Contoh 7: substitusi tidak harus monoton

Ambil

```math
\int_{-2}^2 2x(1+x^2)^3\,dx.
```

Substitusi $u=1+x^2$ memberi batas 5 dan 5, maka hasilnya nol.

Fungsi $g(x)=1+x^2$ menurun pada separuh kiri dan meningkat pada separuh kanan. Integral pertama membatalkan integral kedua secara berarah. Tidak ada kontradiksi.

Bandingkan dengan

```math
\int_{-2}^2 2|x|(1+x^2)^3\,dx.
```

Sekarang faktor $2|x|$ tidak sama dengan $g'(x)=2x$ pada separuh kiri. Kita harus memecah interval di nol.

Pada bagian kiri, $2|x|=-2x$. Pada bagian kanan, $2|x|=2x$. Maka

```math
\begin{aligned}
\int_{-2}^2 2|x|(1+x^2)^3\,dx
&=-\int_5^1 u^3\,du+\int_1^5 u^3\,du\\
&=2\frac{5^4-1}{4}\\
&=312.
\end{aligned}
```

Kedua integral tersebut memakai $u$ yang sama, tetapi koefisien tanda berbeda. Ini menjelaskan mengapa tidak sah memakai batas sama untuk setiap integran yang sekadar mengandung $x^2$.

### Contoh 8: ujung interval dan invers yang tidak mulus

Hitung

```math
\int_0^4\frac{dx}{2+\sqrt x}.
```

Daripada membagi dengan turunan $\sqrt x$ di nol, parametrisasikan $x=t^2$ dengan $0\le t\le2$.

Fungsi $h(t)=t^2$ mulus dan integran semula kontinu. Teorema tarik balik memberi langsung

```math
\begin{aligned}
\int_0^4\frac{dx}{2+\sqrt x}
&=\int_0^2\frac{2t}{2+t}\,dt\\
&=[2t-4\ln(t+2)]_0^2\\
&=4-4\ln2.
\end{aligned}
```

Di sini $h'(0)=0$ tidak mengganggu teorema tarik balik. Kita tidak membagi dengannya.

### Integral tak wajar: ubah batas, lalu ambil limit

Kata *tak wajar* (**improper**) berarti definisi integral memakai limit karena interval tidak terbatas atau integran tidak terbatas dekat titik tertentu. Bab integral tak wajar akan membahas seluruh teorinya. Untuk sekarang, pakai satu prinsip: jangan langsung melakukan aljabar pada simbol tak hingga seolah-olah ia bilangan real.

Hitung

```math
\int_0^1\frac{dx}{\sqrt x}.
```

Pada $0\lt \varepsilon\lt 1$ lakukan $x=t^2$. Batas baru $\sqrt\varepsilon$ dan 1.

```math
\begin{aligned}
\int_0^1 x^{-1/2}\,dx
&=\lim_{\varepsilon\to0^+}\int_\varepsilon^1 x^{-1/2}\,dx\\
&=\lim_{\varepsilon\to0^+}2\int_{\sqrt\varepsilon}^1 dt\\
&=2.
\end{aligned}
```

Untuk titik singular di dalam interval, pisahkan kiri dan kanan serta ambil limit masing-masing.

Misalnya $\int_{-1}^1 dx/x$ tidak konvergen. Bagian kiri cenderung $-\infty$, sedangkan bagian kanan cenderung $+\infty$. Menjumlahkan keduanya menjadi nol hanya akan menghitung suatu limit simetris khusus (**nilai utama Cauchy**), bukan integral tak wajar biasa.

**Aturan kerja:** sebelum mengganti variabel, catat titik singular. Setelah mengganti variabel, jangan menghapus limit yang mendefinisikan integral.

## Substitusi berantai dan rasionalisasi (CII02.08)

Kata *rasionalisasi* dalam konteks ini berarti mengubah akar atau bentuk nonrasional menjadi pecahan polinomial melalui identitas atau parameter baru. Ini berbeda dari pernyataan bahwa nilai sebuah bilangan adalah rasional.

### Dua substitusi atau satu substitusi gabungan

Hitung

```math
\int\frac{e^x}{\sqrt{5+e^x}+1}\,dx.
```

Pertama, ambil $v=e^x$. Maka $dv=e^x\,dx$ dan

```math
\int\frac{dv}{\sqrt{5+v}+1}.
```

Lalu pilih $u=\sqrt{5+v}$, sehingga $v=u^2-5$ dan $dv=2u\,du$.

```math
\int\frac{2u}{u+1}du=2u-2\ln(u+1)+C.
```

Akhirnya,

```math
2\sqrt{5+e^x}-2\ln(1+\sqrt{5+e^x})+C.
```

Kita juga dapat langsung memilih $u=\sqrt{5+e^x}$. Karena $2u\,du=e^x\,dx$, metode gabungan memberikan ekspresi yang sama.

Rantai substitusi bukan aturan baru. Setiap langkah menerapkan teorema yang sama. Tuliskan keadaan awal, variabel perantara, dan hubungan akhir apabila belum yakin.

### Akar bertingkat

Hitung $\int dx/\sqrt{1+\sqrt x}$ pada $x\gt 0$.

Pilih $u=\sqrt{1+\sqrt x}$. Maka $u\gt 1$ dan

```math
\sqrt x=u^2-1,\qquad x=(u^2-1)^2.
```

Turunkan persamaan terakhir.

```math
dx=4u(u^2-1)\,du.
```

Jadi

```math
\begin{aligned}
\int\frac{dx}{\sqrt{1+\sqrt x}}
&=4\int(u^2-1)\,du\\
&=\frac43u^3-4u+C.
\end{aligned}
```

Kembali ke $x$:

```math
\frac43(1+\sqrt x)^{3/2}-4\sqrt{1+\sqrt x}+C.
```

Pemeriksaan: turunan terhadap $u$ adalah $4(u^2-1)$. Turunan $u$ terhadap $x$ adalah $1/(4u\sqrt x)$. Hasil kali keduanya $1/u$ karena $u^2-1=\sqrt x$.

### Dua akar dari variabel yang sama

Pada $x\gt 0$, ekspresi $\sqrt x$ dan $\sqrt[3]x$ memiliki penyebut pangkat 2 dan 3. KPK keduanya adalah 6. Pilih $t=x^{1/6}$.

Kita tidak perlu memanipulasi akar satu demi satu:

```math
x=t^6,\quad \sqrt x=t^3,\quad \sqrt[3]x=t^2,\quad dx=6t^5dt.
```

Contoh:

```math
\begin{aligned}
\int\frac{dx}{\sqrt x+\sqrt[3]x}
&=6\int\frac{t^5}{t^3+t^2}dt\\
&=6\int\frac{t^3}{t+1}dt\\
&=6\int\left(t^2-t+1-\frac1{t+1}\right)dt\\
&=2t^3-3t^2+6t-6\ln(t+1)+C.
\end{aligned}
```

Masukkan kembali $t=x^{1/6}$. Cabang positif wajib karena pangkat bahkan memasuki substitusi; jangan memperluas rumus ini ke negatif tanpa audit domain.

### Mengalikan dengan sekawan

Terkadang perubahan bentuk aljabar lebih murah daripada perubahan variabel.

```math
\frac1{\sqrt{x+1}-\sqrt x}
=\sqrt{x+1}+\sqrt x,\qquad x\ge0.
```

Pembuktiannya cukup mengalikan dua ekspresi sekawan: hasilnya $(x+1)-x=1$.

Jadi antiturunan pada $x\gt 0$ adalah

```math
\frac23(x+1)^{3/2}+\frac23x^{3/2}+C.
```

Metode ini tidak membutuhkan integrasi pecahan rasional maupun substitusi trigonometri.

Namun inversi sekawan hanya sah saat faktor yang kita gunakan tidak nol. Untuk ekspresi $\sqrt{x^2}+x$, faktor $\sqrt{x^2}-x$ justru nol pada $x\ge0$. Menulis identitas dalam bentuk pecahan dengan penyebut nol akan menciptakan langkah tak sah.

### Penyebut kuadrat: melengkapkan kuadrat dahulu

Hitung $\int dx/(x^2-6x+13)$.

```math
x^2-6x+13=(x-3)^2+4.
```

Substitusi $u=(x-3)/2$ memberi $dx=2\,du$.

```math
\int\frac{dx}{(x-3)^2+4}
=\frac12\int\frac{du}{1+u^2}
=\frac12\arctan((x-3)/2)+C.
```

Tidak ada akar yang perlu dipecahkan. Yang diperlukan adalah mengenali bentuk antiturunan arctan.

### Parameter hiperbolik sebagai alternatif

Kita sudah mengenal definisi $\sinh t=(e^t-e^{-t})/2$ dan $\cosh t=(e^t+e^{-t})/2$ dari Kalkulus I.

Dari definisi tersebut,

```math
\cosh^2t-\sinh^2t=1,\qquad \cosh t\gt 0.
```

Untuk $\sqrt{x^2+9}$, pilihan $x=3\sinh t$ membuat akar menjadi $3\cosh t$.

```math
\int\frac{dx}{\sqrt{x^2+9}}
=\int\frac{3\cosh t}{3\cosh t}dt
=t+C.
```

Untuk mendapatkan $t$ dalam $x$, selesaikan $e^t-e^{-t}=2x/3$.

Jika $v=e^t\gt 0$, maka $v^2-(2x/3)v-1=0$. Hanya akar positif yang mungkin.

```math
t=\ln\left(\frac{x+\sqrt{x^2+9}}{3}\right).
```

Argumen log selalu positif karena $\sqrt{x^2+9}\gt |x|$.

Pada bentuk $\sqrt{x^2-a^2}$ dengan $a\gt 0$, $x=a\cosh t$ hanya meliputi $x\ge a$. Cabang $x\le-a$ memerlukan tanda berbeda. Teknik hiperbolik bukan selalu lebih singkat, tetapi menunjukkan bahwa pemilihan parameter didasarkan pada identitas dan domain.

### Strategi memilih metode

Sebelum mengintegralkan, tanyakan secara berurutan:

1. Bisakah bentuk diuraikan atau difaktorkan tanpa mengubah variabel?
2. Adakah komposisi dengan turunan bagian dalam sudah hadir?
3. Jika tidak, adakah invers sederhana yang menyatakan semua bagian melalui satu parameter?
4. Jika beberapa akar pangkat hadir, adakah KPK penyebut pangkat atau sekawan yang menyederhanakan semuanya?
5. Apakah penyebut kuadrat lebih mudah dilengkapkan kuadrat?
6. Setelah transformasi, apakah integran baru benar-benar lebih sederhana? Jika tidak, coba metode lain.

Substitusi bukan algoritme universal untuk menghasilkan bentuk elementer. Sebagai contoh, $e^{-x^2}$ kontinu untuk semua $x$, sehingga $A(x)=\int_0^x e^{-t^2}\,dt$ merupakan antiturunan yang sah.

Tetapi tidak ada antiturunan elementer untuk fungsi tersebut. Ini hasil teori yang lebih lanjut (lihat R4, hlm. 363), bukan kesimpulan dari satu atau dua substitusi yang gagal.

Sebaliknya, apabila kita berhasil mereduksi integran menjadi fungsi rasional, keberadaan antiturunan elementer mengikuti teori pecahan parsial yang akan dipelajari nanti. Jangan mengacaukan keberadaan antiturunan dengan tersedianya bentuk tertutup yang mudah dihitung.

## Latihan bertingkat

Kerjakan tanpa melihat jawaban. Untuk setiap antiturunan, sebutkan interval yang digunakan. Untuk setiap integral tentu, tuliskan pasangan batas lama dan batas baru. Huruf $C$ adalah konstanta pada interval yang sedang digunakan.

### A. Invers dan cabang (1–15)

1. Cari invers $u=3x-2$ dan hubungan diferensialnya.
2. Cari invers $u=x^2+2$ secara terpisah untuk $x\gt 0$ dan $x\lt 0$.
3. Tunjukkan bahwa $g(x)=x^3$ satu-ke-satu, tetapi inversnya tidak terdiferensialkan hingga di nol.
4. Hitung $\int dx/(3+\sqrt x)$ pada $x\gt 0$.
5. Hitung $\int dx/(4+\sqrt[3]x)$ pada $x\gt 0$.
6. Hitung $\int dx/(2+e^x)$.
7. Hitung $\int(e^x+2)/(e^x+1)\,dx$ melalui $u=e^x$.
8. Hitung $\int dx/(1+\sqrt{x+4})$ pada $x\gt -4$.
9. Hitung $\int dx/(\sqrt x(1+\sqrt x))$ pada $x\gt 0$.
10. Seorang pelajar mengubah $u=x^2$ menjadi $dx=du/(2\sqrt u)$ pada $x\lt 0$. Koreksi dan beri alasan.
11. Hitung $\int dx/(x+4)$ pada $x\lt -4$ serta pada $x\gt -4$.
12. Hitung $\int dx/\sqrt{25-x^2}$ dengan $x=5\sin t$ pada cabang utama.
13. Hitung $\int dx/\sqrt{x^2+4}$ melalui $x=2\sinh t$.
14. Hitung $\int dx/\sqrt{x^2-4}$ pada $x\gt 2$ menggunakan $x=2\cosh t$, $t\gt 0$.
15. Tunjukkan bahwa $\ln(x^2+1)$ dan $2\ln\sqrt{x^2+1}$ identik. Mengapa tidak boleh menyimpulkan identitas sejenis untuk $\ln x^2=2\ln x$ pada semua $x\ne0$?

### B. Integral tentu dan batas (16–30)

16. Hitung $\int_0^2 x(2+x^2)\,dx$.
17. Hitung $\int_1^2 2x/(1+x^2)\,dx$.
18. Hitung $\int_0^2 e^{-2x}\,dx$ melalui $u=-2x$.
19. Hitung $\int_1^3 dx/(7-x)$.
20. Hitung $\int_{-1}^1 x(4+x^2)^7\,dx$ tanpa ekspansi.
21. Hitung $\int_{-1}^1 |x|(4+x^2)^2\,dx$.
22. Hitung $\int_0^{2\pi}\sin x\cos x\,dx$ melalui $u=\sin x$.
23. Hitung $\int_0^\pi|\cos x|\,dx$ dengan memecah interval.
24. Hitung $\int_0^9 dx/(3+\sqrt x)$ melalui $x=t^2$.
25. Hitung $\int_0^1 1/\sqrt[3]x\,dx$ sebagai integral tak wajar.
26. Hitung $\int_1^\infty x^{-3}\,dx$ melalui $u=1/x$.
27. Tentukan apakah $\int_0^1 dx/(1-x)$ konvergen.
28. Tentukan apakah $\int_{-2}^2 dx/x^2$ konvergen. Jelaskan mengapa tidak boleh memakai satu antiturunan pada seluruh interval.
29. Dengan $u=x^2$, seseorang mendapat $\int_{-1}^1 x^2\,dx=0$. Temukan kesalahannya dan hasil yang benar.
30. Jelaskan mengapa rumus perubahan batas tetap berlaku untuk $g(x)=\cos x$ pada $[0,2\pi]$ jika $f$ kontinu pada $[-1,1]$; berikan nilai integral umum $\int_0^{2\pi}f(\cos x)(-\sin x)\,dx$.

### C. Substitusi berantai dan keputusan metode (31–45)

31. Hitung $\int e^{2x}/(1+e^{2x})\,dx$.
32. Hitung $\int e^x/\sqrt{7+e^x}\,dx$.
33. Hitung $\int e^x/(2+\sqrt{3+e^x})\,dx$.
34. Hitung $\int dx/\sqrt{2+\sqrt x}$ pada $x\gt 0$.
35. Hitung $\int \sqrt x/(1+\sqrt x)\,dx$ pada $x\gt 0$.
36. Hitung $\int dx/(\sqrt x+\sqrt[3]x)$ dengan parameter $t=x^{1/6}$, tetapi jelaskan mengapa $t=x^{1/2}$ saja tidak langsung mengubah seluruh integran menjadi fungsi rasional.
37. Hitung $\int dx/(\sqrt{x+4}-\sqrt x)$ pada $x\gt 0$.
38. Hitung $\int dx/(x^2+4x+8)$.
39. Hitung $\int(2x-4)/(x^2-4x+10)\,dx$.
40. Hitung $\int dx/(x^2+6x+18)$.
41. Hitung $\int dx/(\sqrt{1+e^x})$ dengan memilih $u=\sqrt{1+e^x}$, pada seluruh garis real.
42. Hitung $\int dx/(x^{1/2}+x)$ pada $x\gt 0$.
43. Hitung $\int dx/(x^{1/3}+x^{2/3})$ pada $x\gt 0$.
44. Apakah $\int e^{-x^2}\,dx$ memiliki antiturunan? Apakah antiturunannya harus elementer? Bedakan kedua klaim.
45. Buktikan bahwa $\int e^x/(1+e^x+e^{4x})\,dx$ memiliki antiturunan elementer tanpa mencarinya secara eksplisit, menggunakan fakta yang akan dibuktikan dalam bab pecahan parsial.

## Pembahasan latihan

### A. Invers dan cabang

1. $u=3x-2$ memberi $x=(u+2)/3$, maka $dx=du/3$. Invers berlaku untuk seluruh real.
2. Karena $u-2=x^2$, pada cabang positif $x=\sqrt{u-2}$ dan $dx=du/(2\sqrt{u-2})$. Untuk cabang negatif, masing-masing memperoleh tanda minus. Keduanya memakai $u\gt 2$.
3. Untuk $b\gt a$, $b^3-a^3=(b-a)(b^2+ab+a^2)\gt 0$. Faktor kedua positif kecuali keduanya nol, yang tidak mungkin jika $b\gt a$. Tetapi $\lim_{h\to0}\sqrt[3]h/h=\lim_{h\to0}|h|^{-2/3}$ tidak hingga.
4. $t=\sqrt x$ memberi $\int2t/(t+3)\,dt$. Uraikan $2t/(t+3)=2-6/(t+3)$. Hasil $2\sqrt x-6\ln(3+\sqrt x)+C$.
5. $t=\sqrt[3]x\gt 0$ memberi $dx=3t^2dt$. Pembagian $t^2/(t+4)=t-4+16/(t+4)$ memberi $3t^2/2-12t+48\ln(t+4)+C$, dengan $t=\sqrt[3]x$.
6. $u=e^x$ mengubah integral menjadi $\int du/[u(u+2)]$. Pecah menjadi $(1/2)(1/u-1/(u+2))$. Hasil $(x-\ln(2+e^x))/2+C$.
7. Dengan $u=e^x$, integran baru $(u+2)/[u(u+1)]=2/u-1/(u+1)$. Hasil $2x-\ln(1+e^x)+C$.
8. $t=\sqrt{x+4}$ memberi $dx=2t\,dt$. Setelah membagi $2t/(1+t)$, hasil $2\sqrt{x+4}-2\ln(1+\sqrt{x+4})+C$.
9. $t=\sqrt x\gt 0$ memberi $\int2/(1+t)\,dt$. Jadi $2\ln(1+\sqrt x)+C$. Faktor $\sqrt x$ tidak boleh dicoret ketika $x=0$, titik itu memang di luar domain.
10. $u=x^2$ dan $x\lt 0$ mengharuskan $x=-\sqrt u$. Turunan invers memberi $dx=-du/(2\sqrt u)$. Periksa $du=2x\,dx$ dengan $x=-\sqrt u$.
11. Untuk $x\lt -4$, jawabannya $\ln(-x-4)+C_1$; turunan $(-1)/(-x-4)=1/(x+4)$. Untuk $x\gt -4$, $\ln(x+4)+C_2$. Konstanta independen.
12. Cabang $-\pi/2\lt t\lt \pi/2$ menjadikan $\sqrt{25-x^2}=5\cos t$. Karena $dx=5\cos t\,dt$, integral menjadi $t+C=\arcsin(x/5)+C$.
13. Gunakan $\sqrt{x^2+4}=2\cosh t$ dan $dx=2\cosh t\,dt$. Integral $t+C=\ln((x+\sqrt{x^2+4})/2)+C$.
14. Pada $t\gt 0$, $\sqrt{x^2-4}=2\sinh t$. Faktor $2\sinh t$ saling membatalkan, sehingga integral $t+C$. Menyelesaikan $x=2\cosh t$ pada cabang positif memberi $t=\ln((x+\sqrt{x^2-4})/2)$.
15. $\sqrt{x^2+1}\gt 0$ sehingga hukum $\ln a^2=2\ln a$ sah untuk $a=\sqrt{x^2+1}$. Tetapi untuk $x\lt 0$, $\ln x$ tidak terdefinisi pada real. Identitas yang berlaku ialah $\ln(x^2)=2\ln|x|$.

### B. Integral tentu

16. $u=2+x^2$, batas 2 dan 6. Hasil $(1/2)\int_2^6u\,du=(36-4)/4=8$.
17. $u=1+x^2$, batas 2 dan 5; hasil $\ln(5/2)$.
18. Batas $u=0,-4$, serta $dx=-du/2$. Hasil $-(1/2)[e^u]_0^{-4}=(1-e^{-4})/2$.
19. $u=7-x$, batas 6 dan 4. Hasil $-\int_6^4du/u=\ln(3/2)$.
20. $u=4+x^2$, kedua batas 5 dan $x\,dx=du/2$. Hasil 0; teorema tetap berlaku walaupun $u(x)$ bukan satu-ke-satu.
21. Fungsi genap. Hasil $2\int_0^1 x(4+x^2)^2dx=\int_4^5u^2du=(125-64)/3=61/3$.
22. Batas $u=0,0$, hasil 0. Faktor $\cos x$ merupakan turunan tepat dari $\sin x$.
23. $\cos x$ nonnegatif pada $[0,\pi/2]$ dan nonpositif pada $[\pi/2,\pi]$. Karena itu hasil $[\sin x]_0^{\pi/2}-[\sin x]_{\pi/2}^{\pi}=2$.
24. $t$ dari 0 hingga 3. Hasil $[2t-6\ln(t+3)]_0^3=6-6\ln2$.
25. Untuk $\varepsilon\gt 0$, antiturunan $3x^{2/3}/2$. Limit $\frac32(1-\varepsilon^{2/3})$ saat $\varepsilon\to0^+$ adalah $3/2$.
26. Pada $[1,R]$, $u=1/x$ memberi batas 1 dan $1/R$ serta $x^{-3}dx=-u\,du$. Hasil $\frac12(1-R^{-2})$; limit $1/2$.
27. Integral terpotong $[0,1-\varepsilon]$ bernilai $-\ln\varepsilon$. Limitnya $+\infty$. Jadi divergen.
28. Masing-masing sisi divergen ke $+\infty$, misalnya $\int_\varepsilon^2 dx/x^2=1/\varepsilon-1/2$. Antiturunan $-1/x$ tidak terdefinisi di nol.
29. $x^2dx$ bukan $u$ kali diferensial $du=2x\,dx$. Pada cabang positif $x^2dx=(\sqrt u/2)\,du$; negatif memberi tanda minus. Dengan kesimetrian hasil $2\int_0^1x^2dx=2/3$.
30. Fungsi $g$ terdiferensialkan kontinu, $f$ kontinu pada seluruh gambar. Aturan rantai berlaku tanpa invers, sehingga integral $[H(\cos x)]_0^{2\pi}=H(1)-H(1)=0$.

### C. Substitusi berantai

31. $u=1+e^{2x}$, $du=2e^{2x}dx$. Hasil $\frac12\ln(1+e^{2x})+C$.
32. $u=7+e^x$, $du=e^x dx$. Hasil $2\sqrt{7+e^x}+C$.
33. $u=\sqrt{3+e^x}$, maka $e^x dx=2u\,du$. Integral $\int(2-4/(u+2))du$; hasil $2u-4\ln(u+2)+C$ dengan substitusi kembali.
34. $u=\sqrt{2+\sqrt x}$ sehingga $x=(u^2-2)^2$, $dx=4u(u^2-2)du$. Hasil $4u^3/3-8u+C$.
35. $t=\sqrt x$ memberi $\int2t^2/(1+t)dt$. Bagi polinomial menjadi $2(t-1+1/(t+1))$. Hasil $t^2-2t+2\ln(1+t)+C$.
36. $t=x^{1/6}$ membuat sesama akar menjadi $t^3,t^2$. Integral $6\int t^3/(t+1)dt$, hasil $2t^3-3t^2+6t-6\ln(1+t)+C$. Jika memakai $s=x^{1/2}$, maka $x^{1/3}=s^{2/3}$ bukan polinomial dalam $s$.
37. Kalikan sekawan; selisih kuadrat 4. Integran $(\sqrt{x+4}+\sqrt x)/4$. Hasil $[(x+4)^{3/2}+x^{3/2}]/6+C$.
38. Penyebut $(x+2)^2+4$. Dengan $u=(x+2)/2$, hasil $\frac12\arctan((x+2)/2)+C$.
39. Pembilang persis turunan penyebut, yang selalu positif karena $(x-2)^2+6\gt 0$. Hasil $\ln(x^2-4x+10)+C$.
40. Penyebut $(x+3)^2+9$. Hasil $\frac13\arctan((x+3)/3)+C$.
41. $u=\sqrt{1+e^x}\gt 1$, $x=\ln(u^2-1)$ sehingga $dx=2u/(u^2-1)\,du$. Integran menjadi $2/(u^2-1)=1/(u-1)-1/(u+1)$. Jawaban $\ln((u-1)/(u+1))+C$; rasio positif.
42. $t=\sqrt x\gt 0$. Penyebut $t+t^2$ dan $dx=2t\,dt$. Hasil $2\int dt/(1+t)=2\ln(1+\sqrt x)+C$.
43. $t=\sqrt[3]x\gt 0$, $dx=3t^2dt$. Integran baru $3t/(1+t)=3-3/(1+t)$. Hasil $3t-3\ln(1+t)+C$.
44. Ada antiturunan $A(x)=\int_0^x e^{-t^2}dt$ berdasarkan Teorema Dasar Kalkulus. Tidak ada yang elementer; ini teorema lanjutan, tidak dibuktikan dengan kegagalan menebak substitusi.
45. Dengan $u=e^x$, integral menjadi $\int du/(1+u+u^4)$. Ini fungsi rasional, penyebut positif pada $u\gt 0$. Teori integrasi fungsi rasional menjamin adanya antiturunan elementer; substitusi kembali $u=e^x$ mempertahankan sifat elementer pada interval domainnya.

## Evaluasi penguasaan

Kerjakan sepuluh soal berikut sendiri sebelum membaca pembahasannya.

1. Jelaskan perbedaan antara substitusi tarik balik dan substitusi melalui invers. Berikan contoh ketika satu-ke-satu tidak diperlukan.
2. Hitung $\int dx/(5+\sqrt{2x+1})$ pada $x\gt -1/2$.
3. Hitung $\int dx/(4+e^{-x})$ dengan menyatakan $x$ melalui variabel baru.
4. Hitung $\int_0^3 2x\sqrt{16-x^2}\,dx$ melalui batas baru.
5. Hitung $\int_{-2}^2 |x|e^{x^2}\,dx$. Bandingkan dengan $\int_{-2}^2 xe^{x^2}\,dx$.
6. Hitung $\int_0^8 dx/(2+\sqrt[3]x)$.
7. Hitung $\int_0^1 x^{-2/3}dx$ dengan definisi tak wajar dan substitusi $x=t^3$.
8. Hitung $\int e^x/(3+\sqrt{2+e^x})dx$ dengan satu substitusi.
9. Hitung $\int dx/(\sqrt{x+9}-\sqrt x)$ pada $x\gt 0$ tanpa memakai substitusi trigonometrik.
10. Seorang pelajar mengklaim bahwa $\int_{-1}^1 dx/x=0$ karena $\ln|-1|=\ln|1|=0$. Tunjukkan cacat argumentasinya. Berikan contoh persamaan antiturunan yang sah pada kedua komponen domain namun tidak menjadikan integral melintasi singularitas konvergen.

### Pembahasan evaluasi

1. Tarik balik membentuk $f(g(x))g'(x)$ dari $f(u)$. Tidak perlu membalik $g$, sehingga $g(x)=x^2$ di $[-1,1]$ dapat digunakan secara langsung. Substitusi melalui invers menyatakan kembali $x=h(u)$; untuk satu nilai $u$, kita membutuhkan tepat satu nilai $x$ pada cabang kerja; gunakan hipotesis turunan tak nol jika membagi dengan turunan $g$.
2. $u=\sqrt{2x+1}\gt 0$. Karena $x=(u^2-1)/2$, $dx=u\,du$. Integran baru $u/(u+5)=1-5/(u+5)$. Jawaban $u-5\ln(u+5)+C$.
3. $u=e^{-x}\gt 0$, $x=-\ln u$, $dx=-du/u$. Integral $-\frac14\int(1/u-1/(4+u))du$. Hasil $(x+\ln(4+e^{-x}))/4+C$.
4. Pilih $u=16-x^2$; batas 16 dan 7, $du=-2x\,dx$. Hasil $-\int_{16}^7\sqrt u\,du=\frac23(64-7\sqrt7)$.
5. Fungsi pertama genap, sehingga $2\int_0^2 xe^{x^2}dx=\int_0^4e^u du=e^4-1$. Fungsi kedua ganjil dan integral nol. Menyamakan keduanya mengabaikan nilai mutlak.
6. $t=\sqrt[3]x$, $x=t^3$, batas 0 dan 2. Integran menjadi $3t^2/(t+2)=3(t-2+4/(t+2))$. Evaluasi $[3t^2/2-6t+12\ln(t+2)]_0^2=-6+12\ln2$.
7. Pada $[\varepsilon,1]$, $t\in[\sqrt[3]\varepsilon,1]$ dan $x^{-2/3}dx=3dt$. Limit $3(1-\sqrt[3]\varepsilon)\to3$.
8. $u=\sqrt{2+e^x}$, $e^x dx=2u\,du$. Maka hasil $\int(2-6/(u+3))du=2u-6\ln(u+3)+C$.
9. Sekawan memberikan penyebut selisih kuadrat 9. Integran $(\sqrt{x+9}+\sqrt x)/9$ dan hasil $2[(x+9)^{3/2}+x^{3/2}]/27+C$.
10. Teorema Dasar Kalkulus memerlukan integran kontinu pada interval tertutup dalam bentuk yang digunakan pelajar. $1/x$ tidak kontinu pada nol. Antiturunan $\ln|x|+C$ valid pada setiap interval yang tidak memuat nol (konstanta dapat berbeda). Integral kiri $\int_{-1}^{-\varepsilon} dx/x=\ln\varepsilon\to-\infty$, integral kanan $\int_{\delta}^1dx/x=-\ln\delta\to+\infty$. Masing-masing gagal; tidak boleh membatalkan ketakhinggaan. Nilai utama simetris merupakan objek lain.

## Ringkasan dan pemeriksaan diri

- Dapatkah saya menuliskan invers beserta intervalnya?
- Dapatkah saya menjelaskan mengapa $\sqrt{x^2}=|x|$, bukan $x$ secara global?
- Kapan turunan nol boleh muncul dalam teorema tarik balik dan kapan membuat pembagian tidak sah?
- Ketika mengubah batas, apakah semua batas dan simbol diferensial sesuai variabel yang sama?
- Bisakah saya memilih antara substitusi langsung, invers, gabungan, sekawan, dan melengkapkan kuadrat?
- Sudahkah saya memisahkan limit pada titik singular dan membedakan antiturunan elementer dari antiturunan yang dijamin teorema?

Jika dua pertanyaan terakhir masih sulit, ulangi latihan 27–30 dan 33–45. Jangan mempercepat pemilihan metode dengan mengorbankan domain.

## Kredit sumber dan batas cakupan

- **R6, Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 5, hlm. 117–134 (khususnya 132–133):** urutan substitusi, penggantian batas dan keluarga latihan komposisi/produk. Langkah perubahan batas pada buku diperluas di sini dengan bukti, orientasi, kasus tidak monoton dan penanganan titik singular.
- **R4, Michael Spivak, *Calculus*, edisi keempat, Bab 19, hlm. 363–388 (khususnya 369–375 dan latihan 5, 7, 10–11 hlm. 383–386):** definisi antiturunan elementer, teorema substitusi, penggunaan invers, akar dan eksponen, substitusi berturut-turut serta parameter hiperbolik. Bukti di hlm. 374 mensyaratkan turunan invers yang ada dan pembagian yang sah; satu-ke-satu sendiri tidak cukup di titik turunan nol. Beberapa bentuk log pada contoh sumber ditulis dengan domain positif tersirat; materi di sini memakai nilai mutlak atau menyatakan interval secara eksplisit.
- **R3, Silvanus P. Thompson, *Calculus Made Easy*, Bab XX, hlm. 227–234 (khususnya 230–232 dan latihan XIX hlm. 233–234):** substitusi, rasionalisasi, melengkapkan kuadrat, pemfaktoran, beberapa parameter alternatif, kesetaraan antiturunan dan perhatian pada bentuk tak tentu. Metode pecahan parsial penuh dan substitusi trigonometri sistematis disediakan di bab lanjutan; pembuktian teorema nonelementer berada di luar lingkup kalkulus ini.

Semua contoh, pertanyaan dan pembahasan pada bagian ini disusun ulang secara mandiri. Cakupan bagian ini adalah CII02.06–08.
