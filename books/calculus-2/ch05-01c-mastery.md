# Bab 5.1 C — Evaluasi fungsi rasional dan pecahan parsial

Aljabar pecahan parsial menentukan bentuk yang harus diuraikan; analisis menentukan bagaimana setiap bagian diintegralkan dan di interval mana hasilnya berlaku. Evaluasi ini menggabungkan keduanya.

## 1. Petunjuk

Empat kelompok utama, masing-masing enam soal. Lakukan pembagian polinomial bila perlu. Pertahankan domain asli, tentukan faktor berulang, dan jangan menyamakan pole dengan hole yang sudah dibatalkan.

## 2. Soal utama

### A — Dekomposisi dan verifikasi

**A1.** Tentukan apakah $(x^3+2)/(x^2-1)$ proper. Lakukan pembagian polinomial.

**A2.** Uraikan $\frac{3x+5}{(x-1)(x+2)}$ sebagai pecahan parsial.

**A3.** Uraikan $\frac{2x+7}{(2x+1)(x-3)}$ dengan faktor asal tidak monic.

**A4.** Tentukan bentuk umum dekomposisi untuk $\frac{P(x)}{(x-2)^3(x^2+1)^2}$ jika $\deg P\lt 7$. Tidak perlu menentukan koefisien.

**A5.** Apakah $x^4+4$ irreducible atas $\mathbb R$? Buktikan dengan faktorisasi.

**A6.** Jelaskan bagaimana Bezout dengan faktor koprima membantu membuktikan keberadaan dekomposisi pecahan parsial, bukan hanya menebak bentuk.

### B — Faktor linear

**B1.** Hitung $\int\frac{3x+5}{(x-1)(x+2)}dx$ dan domain.

**B2.** Hitung $\int\frac{dx}{x(x-1)^2}$.

**B3.** Hitung $\int\frac{2x+1}{(x+2)^3}dx$.

**B4.** Hitung $\int\frac{x^3+2}{x^2-1}dx$.

**B5.** Periksa keberadaan $\int_0^2 \frac{dx}{x-1}$ sebagai improper integral. Jangan menggunakan log absolut untuk membatalkan singularitas.

**B6.** Hitung $\int\frac{x-3}{(x-3)(x+1)}dx$ pada domain asli, dan jelaskan beda domain terhadap hasil sederhana.

### C — Faktor kuadratik

**C1.** Hitung $\int\frac{3x+4}{x^2+2x+5}dx$ dengan derivative splitting.

**C2.** Hitung $\int\frac{dx}{x^2-6x+13}$.

**C3.** Hitung $\int\frac{dx}{(1+x^2)^2}$ melalui reduksi atau trig substitution.

**C4.** Hitung $\int\frac{x}{(x^2+4)^3}dx$.

**C5.** Uraikan dan integralkan $\frac{1}{x(x^2+1)}$.

**C6.** Tentukan kapan $ax^2+bx+c$ merupakan irreducible quadratic real. Jelaskan mengapa formula arctan first power tidak cukup untuk denominator berulang.

### D — Metode gabungan dan batas

**D1.** Hitung $\int\frac{x^4}{x^2+1}dx$.

**D2.** Hitung $\int\frac{dx}{1+e^x}$ menggunakan $u=e^x$ dan pecahan parsial.

**D3.** Hitung $\int\frac{dx}{\sqrt x(1+\sqrt x)}$ pada $x\gt 0$.

**D4.** Hitung $\int\frac{dx}{(x-1)^2(x+1)}$.

**D5.** Tentukan apakah $\int e^{-x^2}dx$ dapat diselesaikan hanya dengan algoritme integrasi fungsi rasional. Jelaskan perbedaan bentuk masalah.

**D6.** Jelaskan mengapa dekomposisi identitas rasional yang sah di semua titik domain harus diverifikasi setelah mengalikan penyebut, dan mengapa memasukkan akar ke identitas cleared denominator sah meskipun ekspresi asli tidak terdefinisi di sana.

## 3. Tantangan opsional

**T1.** Buktikan keunikan dekomposisi untuk faktor linear berbeda dengan mengevaluasi identitas cleared denominator di setiap akar, dan perluas ide ke faktor repeated dengan turunan atau multiplicity.

**T2.** Turunkan rumus reduksi $I_n(a)=\int dx/(x^2+a^2)^n$ untuk integer $n\ge2$ dan $a\gt 0$.

**T3.** Hitung $\int\frac{x^2+1}{(x^2+4)^2}dx$ memakai $I_1$ dan $I_2$.

**T4.** Uraikan dan integralkan $\frac{1}{(x-1)(x^2+1)^2}$, lalu periksa secara aljabar identitas dekomposisinya.

## 4. Pembahasan A

**A1.** Tidak proper karena derajat pembilang tiga dan penyebut dua. Pembagian:

```math
x^3+2=x(x^2-1)+(x+2).
```

Jadi bentuknya $x+(x+2)/(x^2-1)$ pada $x\ne\pm1$.

**A2.** Tulis $A/(x-1)+B/(x+2)$. Kalikan penyebut, $3x+5=A(x+2)+B(x-1)$. Pada $x=1$ diperoleh $A=8/3$; pada $x=-2$ diperoleh $B=1/3$.

**A3.** Tulis $A/(2x+1)+B/(x-3)$. Identitas $2x+7=A(x-3)+B(2x+1)$. Pada $x=-1/2$, $6=A(-7/2)$, jadi $A=-12/7$. Pada $x=3$, $13=7B$, jadi $B=13/7$. Verifikasi koefisien: $A+2B=2$, $-3A+B=7$.

**A4.** Bentuk umum adalah

```math
\frac{A_1}{x-2}+\frac{A_2}{(x-2)^2}+\frac{A_3}{(x-2)^3}
+\frac{B_1x+C_1}{x^2+1}
+\frac{B_2x+C_2}{(x^2+1)^2}.
```

Tujuh parameter, cocok dengan ruang pembilang berderajat kurang dari tujuh.

**A5.** Tidak. Kita punya

```math
x^4+4=(x^2+2)^2-(2x)^2
=(x^2+2x+2)(x^2-2x+2).
```

Kedua faktor kuadratik memiliki discriminant $-4$, tetapi produk kuartiknya reducible atas real.

**A6.** Jika $U,V$ koprima, ada polinomial $r,s$ dengan $rU+sV=1$. Maka

```math
\frac{P}{UV}=\frac{Ps}{U}+\frac{Pr}{V}.
```

Melakukan pembagian polinomial terhadap masing-masing pembilang memberi bagian proper dan bagian polynomial. Ulangi pada faktor-faktor koprima. Untuk pangkat faktor, lakukan pembagian oleh base factor berulang sehingga pembilang setiap suku berderajat kurang dari base factor. Ini membuktikan bentuk dapat dibangun, bukan hanya dugaan.

## 5. Pembahasan B

**B1.** Dari A2,

```math
\int\frac{3x+5}{(x-1)(x+2)}dx
=\frac83\ln|x-1|+\frac13\ln|x+2|+C.
```

Domain $x\ne-2,1$; konstanta independen per komponen.

**B2.** Pilih bentuk $A/x+B/(x-1)+C/(x-1)^2$. Identitas

```math
1=A(x-1)^2+Bx(x-1)+Cx.
```

$x=0$ memberi $A=1$, $x=1$ memberi $C=1$, koefisien kuadrat memberi $B=-1$. Maka hasil $\ln|x|-\ln|x-1|-1/(x-1)+C_0$.

**B3.** Dengan $u=x+2$, pembilang $2u-3$. Integral $2u^{-2}-3u^{-3}$ menghasilkan $-2/u+3/(2u^2)+C$. Kembalikan $u$.

**B4.** Pembagian A1 menghasilkan $x+(x+2)/(x^2-1)$. Untuk proper part, $A/(x-1)+B/(x+1)$ dengan $A=3/2$, $B=-1/2$. Hasil

```math
\frac{x^2}{2}+\frac32\ln|x-1|-\frac12\ln|x+1|+C.
```

**B5.** Integral perlu dipecah di satu. Cabang kiri memiliki limit $-\infty$, cabang kanan $+\infty$. Tidak ada nilai improper real. Principal value dapat nol, tetapi bukan integral yang ditanyakan.

**B6.** Domain asli $x\ne3,-1$. Penyederhanaan $1/(x+1)$ sah di domain itu, sehingga antiturunan $\ln|x+1|+C$ pada tiap komponen. Titik $x=3$ adalah hole yang dapat diperpanjang untuk fungsi sederhana, tetapi soal asli tidak menetapkan nilai fungsi di situ; konstanta antiturunan pada komponen terpisah tidak otomatis harus sama.

## 6. Pembahasan C

**C1.** Denominator $Q=x^2+2x+5=(x+1)^2+4$, derivative $Q'=2x+2$. Pembilang $3x+4=\frac32 Q'+1$. Maka

```math
\frac32\ln Q+\frac12\arctan((x+1)/2)+C.
```

Log tanpa abs karena $Q\gt 0$.

**C2.** Denominator $(x-3)^2+4$. Hasil $\frac12\arctan((x-3)/2)+C$.

**C3.** Dengan $x=\tan\theta$, integrand menjadi $\cos^2\theta d\theta$. Maka

```math
\int\frac{dx}{(1+x^2)^2}
=\frac12\arctan x+\frac{x}{2(1+x^2)}+C.
```

Turunan hasil menyederhana ke denominator kuadrat.

**C4.** $u=x^2+4$, $du=2xdx$. Integral $\frac12\int u^{-3}du=-1/(4u^2)+C$. Hasil $-1/(4(x^2+4)^2)+C$.

**C5.** Identitas

```math
\frac1{x(x^2+1)}=\frac1x-\frac{x}{x^2+1}.
```

Hasil $\ln|x|-\frac12\ln(x^2+1)+C$ pada $x\ne0$.

**C6.** Untuk $a\ne0$, irreducible atas real jika dan hanya jika diskriminan $b^2-4ac\lt 0$. Formula arctan berasal dari reciprocal first power setelah complete square. Jika denominator $Q^n$ dengan $n\gt 1$, substitution dapat menghasilkan $\int du/(1+u^2)^n$ dan bukan first power. Gunakan reduksi atau trig identity.

## 7. Pembahasan D

**D1.** $x^4/(x^2+1)=x^2-1+1/(x^2+1)$. Hasil $x^3/3-x+\arctan x+C$.

**D2.** $u=e^x\gt 0$, $dx=du/u$. Integral $\int du/[u(1+u)]$. Dekomposisi $1/u-1/(1+u)$ memberi $\ln u-\ln(1+u)+C=x-\ln(1+e^x)+C$.

**D3.** Dengan $u=\sqrt x\gt 0$, $dx=2u du$. Integral $2\int du/(1+u)=2\ln(1+\sqrt x)+C$.

**D4.** Bentuk $A/(x-1)+B/(x-1)^2+C/(x+1)$. Identitas

```math
1=A(x-1)(x+1)+B(x+1)+C(x-1)^2.
```

Pada $x=1$, $B=1/2$; pada $x=-1$, $C=1/4$; koefisien kuadrat memberi $A=-1/4$. Hasil

```math
-\frac14\ln|x-1|-\frac1{2(x-1)}
+\frac14\ln|x+1|+C_0.
```

**D5.** $e^{-x^2}$ bukan fungsi rasional $P(x)/Q(x)$ dari variabel $x$. Algoritme pecahan parsial hanya mengenai fungsi rasional. Beberapa integrand nonrasional dapat diubah menjadi rasional melalui substitution tertentu, tetapi fungsi ini tidak memiliki primitif elementer. Integral tetap eksis; tidak dapat menyimpulkan non-elementer hanya karena metode tertentu gagal.

**D6.** Identitas rasional berlaku pada domain bersama jika dan hanya jika identitas polinomial setelah dikalikan penyebut berlaku. Jika kedua polinomial sama pada takhingga banyak titik domain, selisih identik nol. Identitas polinomial kemudian juga berlaku pada akar penyebut, sebagai kesamaan algebra polinomial, bukan sebagai evaluasi fungsi rasional asli. Akar dapat memberikan persamaan koefisien tanpa mengklaim integrand terdefinisi pada pole.

## 8. Pembahasan tantangan

**T1.** Jika dekomposisi faktor linear berbeda memiliki dua bentuk, kurangkan sehingga pembilang nol. Setelah multiply penyebut, di setiap akar hanya suku koefisien yang bersesuaian dapat bertahan, dikalikan faktor-faktor lain nonnol. Jadi koefisien beda nol. Untuk akar repeated m, kalikan bagian pole dengan $(x-r)^m$; nilai dan $m-1$ turunan pertama pada $r$ memberi koefisien Taylor terurut, karena bagian nonsingular mengandung faktor $(x-r)^m$ dan lenyap sampai orde kurang dari $m$. Semua beda koefisien nol.

**T2.** Turunkan

```math
\frac{d}{dx}\left(\frac{x}{(x^2+a^2)^{n-1}}\right)
=\frac{1}{(x^2+a^2)^{n-1}}
-\frac{2(n-1)x^2}{(x^2+a^2)^n}.
```

Ganti $x^2=(x^2+a^2)-a^2$ dan sederhanakan:

```math
\frac{d}{dx}\frac{x}{(x^2+a^2)^{n-1}}
=-(2n-3)(x^2+a^2)^{1-n}
+2(n-1)a^2(x^2+a^2)^{-n}.
```

Integralkan dan pecahkan untuk $I_n$:

```math
I_n=\frac{x}{2(n-1)a^2(x^2+a^2)^{n-1}}
+\frac{2n-3}{2(n-1)a^2}I_{n-1},
\quad I_1=\frac1a\arctan(x/a).
```

Rumus membagi dengan $a^2$ dan $n-1$, sehingga syarat penting.

**T3.** Tulis pembilang $x^2+1=(x^2+4)-3$. Maka integral $I_1(2)-3I_2(2)$. Dari T2,

```math
I_1(2)=\frac12\arctan(x/2),\quad
I_2(2)=\frac{x}{8(x^2+4)}+\frac1{16}\arctan(x/2).
```

Hasil

```math
\frac5{16}\arctan(x/2)-\frac{3x}{8(x^2+4)}+C.
```

**T4.** Ambil bentuk $A/(x-1)+(Bx+C)/(x^2+1)+(Dx+E)/(x^2+1)^2$. Setelah cleared denominator,

```math
1=A(x^2+1)^2+(Bx+C)(x-1)(x^2+1)+(Dx+E)(x-1).
```

Pada $x=1$, $A=1/4$. Pencocokan koefisien memberi $B=C=-1/4$, $D=E=-1/2$. Periksa langsung dengan perkalian: setelah mengalikan empat, identitas menjadi $(x^2+1)^2-(x+1)(x-1)(x^2+1)-2(x+1)(x-1)=4$, benar.

Integralkan masing-masing bagian. Dengan C3,

```math
\begin{aligned}
\int\frac{dx}{(x-1)(x^2+1)^2}
&=\frac14\ln|x-1|-\frac18\ln(x^2+1)
-\frac14\arctan x\\
&\quad+\frac1{4(x^2+1)}-\frac12 I_2(1)+C_0\\
&=\frac14\ln|x-1|-\frac18\ln(x^2+1)
-\frac12\arctan x+\frac{1-x}{4(1+x^2)}+C_0.
\end{aligned}
```

Domain $x\ne1$, dan konstanta bebas setiap komponen. Turunkan atau gunakan identitas dekomposisi untuk verifikasi.

## 9. Gerbang penguasaan dan kredit

Target 77/96 poin dan minimal 17/24 tiap kelompok. Jika keliru memilih degree numerator, kembali ke pembuktian dekomposisi. Jika hasil numerik tampak benar tetapi domain hilang, lengkapi domain dan verifikasi.

Kredit R6 Zegarelli Ch8 hlm.173–194, R4 Spivak Ch19 hlm.363–388, R3 Thompson–Gardner XIII dan XX hlm.139–149,227–234. Aljabar dekomposisi telah dikenalkan pada Precalculus; di sini kelengkapan pembuktian dan teknik integrasi, recurrence serta pemilihan metode adalah pendalaman. Semua contoh dan solusi orisinal. Kesalahan sumber mengenai real irreducibility, numerator base degree, tanda log, dan repeated quadratic diperbaiki dalam materi.
