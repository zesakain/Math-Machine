# CII 2.1 C — Evaluasi strategi substitusi

Substitusi bukan aturan yang mengizinkan kita mengganti huruf dengan bebas. Ia adalah cara membaca aturan rantai secara terbalik, atau mengubah koordinat integral pada cabang yang sah. Evaluasi ini menguji metode dan batasnya.

## 1. Petunjuk

Kerjakan empat kelompok utama, masing-masing enam soal. Tulis domain relevan dan pilihan substitusi sebelum menghitung. Untuk integral tentu, jangan meninggalkan variabel lama setelah mengganti batas. Untuk antiturunan, verifikasi hasil dengan turunan.

Penilaian empat poin per soal: pilihan metode, hipotesis/domain, hasil dan pemeriksaan. Target di bagian akhir.

## 2. Soal utama

### A — Pemilihan bentuk dan domain

**A1.** Hitung $\int(5x^4-3/x+2/\sqrt{x})dx$ pada domain real yang sesuai.

**A2.** Hitung $\int \frac{7}{3x+2}dx$. Tentukan interval domain dan peran konstanta integrasi.

**A3.** Hitung $\int\frac{dx}{\sqrt{16-(x-1)^2}}$ pada $(-3,5)$.

**A4.** Hitung $\int\frac{x^3+2x}{x^2+2}\,dx$; apakah perlu pecahan parsial?

**A5.** Apakah pembatalan $x/x^2=1/x$ berarti fungsi asli terdefinisi di nol? Jelaskan.

**A6.** Bedakan $\int e^{x^2}dx$ dengan $\int xe^{x^2}dx$; selesaikan yang mempunyai matching factor, jelaskan batas kesimpulan untuk yang lain.

### B — Substitusi nonlinear

**B1.** Hitung $\int \frac{3x^2}{(1+x^3)^4}dx$ pada setiap interval domain.

**B2.** Hitung $\int x^3\sqrt{1+x^2}\,dx$. Petunjuk: sisakan satu faktor $x$.

**B3.** Hitung $\int \frac{\cos x}{2+\sin x}dx$. Apakah diperlukan log absolut dalam bentuk akhir?

**B4.** Hitung $\int \frac{e^x}{1+e^{2x}}dx$.

**B5.** Hitung $\int\frac{(\ln x)^3}{x}dx$ pada $x\gt 0$.

**B6.** Hitung $\int\frac{dx}{x\sqrt{\ln x}}$ dan tentukan domain real.

### C — Integral tentu, cabang dan orientasi

**C1.** Gunakan substitusi untuk $\int_0^2(1+x^2)^3(2x)\,dx$.

**C2.** Gunakan substitusi untuk $\int_{-2}^1 2x e^{x^2}\,dx$. Jelaskan mengapa $u=x^2$ tidak monoton di seluruh interval tetapi pullback tetap sah.

**C3.** Hitung $\int_0^1\frac{dx}{\sqrt{1-x^2}}$ sebagai integral improper melalui limit dan substitusi $x=\sin t$.

**C4.** Hitung $\int_2^5 \frac{3}{8-x}dx$ dengan batas baru menurun.

**C5.** Mengapa membalik $u=x^2$ menjadi $x=\sqrt u$ pada integral di $[-1,1]$ tidak sah tanpa pemisahan interval?

**C6.** Periksa keberadaan $\int_{-1}^1\frac{2x}{x^2}dx$. Apakah substitusi atau simetri membuktikan nilainya nol?

### D — Rangkaian substitusi dan rasionalisasi

**D1.** Hitung $\int \frac{dx}{1+\sqrt x}$ pada $x\gt 0$.

**D2.** Hitung $\int \frac{dx}{\sqrt x+\sqrt[3]x}$ pada $x\gt 0$ dengan substitusi yang menghilangkan kedua akar.

**D3.** Hitung $\int \frac{e^x}{e^x+e^{-x}}dx$.

**D4.** Hitung $\int\frac{dx}{x^2+4x+8}$ dengan complete square dan substitusi afin.

**D5.** Hitung $\int\frac{dx}{\sqrt{x^2+9}+x}$ pada seluruh real; boleh menggunakan bentuk antiturunan hiperbolik yang telah diberikan sebagai alternatif atau derivasi melalui rasionalisasi dan log.

**D6.** Buktikan bahwa $\int_a^b f(g(x))g'(x)dx=F(g(b))-F(g(a))$ dapat bernilai nol walaupun integrand tidak identik nol.

## 3. Tantangan opsional

**T1.** Hitung $\int x^5/(1+x^2)^2 dx$ dengan substitusi tunggal dan aljabar pada variabel baru.

**T2.** Hitung $\int_0^1 \frac{dx}{(1+\sqrt x)^2}$ sebagai integral tentu, menggunakan substitusi akar dan batas baru.

**T3.** Untuk $g(x)=x^2$, jelaskan perbedaan antara pullback $\int_{-a}^a f(g(x))g'(x)dx$ dan integral $\int_{-a}^a f(g(x))dx$, dengan $a\gt 0$. Berikan kedua formula dengan kondisi yang tepat.

**T4.** Jika $g$ kontinu terdiferensialkan pada interval dan $f$ kontinu di interval yang memuat citranya, buktikan teorema substitusi tentu tanpa mengasumsikan $g'(x)\ne0$. Lalu jelaskan hipotesis tambahan yang dibutuhkan untuk menggunakan invers terdiferensialkan.

## 4. Pembahasan A

**A1.** Domain bersama memerlukan $x\gt 0$ dari akar dan penyebut. Integrasi per suku:

```math
x^5-3\ln x+4\sqrt x+C.
```

Verifikasi dengan turunan $5x^4-3/x+2/\sqrt x$.

**A2.** Pilih $u=3x+2$, $du=3dx$. Maka

```math
\frac73\ln|3x+2|+C.
```

Domain $x\ne-2/3$, dua komponen. Konstanta boleh berbeda pada masing-masing interval.

**A3.** Pilih $u=(x-1)/4$, maka $dx=4du$ dan penyebut $4\sqrt{1-u^2}$. Hasil $\arcsin((x-1)/4)+C$ pada interval yang diberi. Turunan positif cocok dengan integrand.

**A4.** Pembilang $x(x^2+2)$, penyebut selalu positif real. Integrand menyederhana menjadi $x$, sehingga hasil $x^2/2+C$. Pecahan parsial berlebihan.

**A5.** Tidak. Operasi pembatalan sah ketika $x\ne0$. Domain asli dan ekspresi sederhana tetap mengecualikan nol. Menulis ulang bentuk aljabar tidak menciptakan nilai di titik yang sebelumnya tidak terdefinisi.

**A6.** Untuk $xe^{x^2}$, pilih $u=x^2$, sehingga hasil $\frac12 e^{x^2}+C$. Untuk $e^{x^2}$ tidak ada faktor $x$ yang cocok; substitusi sederhana itu tidak menghasilkan $\int e^u du$. Fungsi kontinu ini mempunyai antiturunan melalui integral bertitik dasar, tetapi antiturunannya bukan fungsi elementer. Tidak membuktikan non-elementer hanya dari kegagalan satu substitusi; itu hasil teori yang lebih dalam.

## 5. Pembahasan B

**B1.** $u=1+x^3$, $du=3x^2 dx$. Integral $u^{-4}$ menghasilkan

```math
-\frac{1}{3(1+x^3)^3}+C.
```

Domain mengecualikan $x=-1$, dengan konstanta independen pada setiap komponen.

**B2.** Tulis $x^3dx=x^2(xdx)$. Dengan $u=1+x^2$, $x^2=u-1$ dan $xdx=du/2$. Maka

```math
\frac12\int(u^{3/2}-u^{1/2})du
=\frac15u^{5/2}-\frac13u^{3/2}+C.
```

Kembalikan $u=1+x^2$. Ini berlaku pada seluruh real karena pullback tidak membutuhkan $x$ nonnol.

**B3.** $u=2+\sin x$ selalu paling sedikit satu, dan $du=\cos xdx$. Hasil $\ln(2+\sin x)+C$. Nilai absolut dapat dihilangkan karena argumen positif untuk semua real, bukan karena log selalu mengabaikan tanda.

**B4.** Dengan $u=e^x$, $du=e^xdx$, integral menjadi $\int du/(1+u^2)$. Hasil $\arctan(e^x)+C$.

**B5.** $u=\ln x$, $du=dx/x$, sehingga $(\ln x)^4/4+C$ pada $x\gt 0$.

**B6.** Agar $\sqrt{\ln x}$ menjadi penyebut real nonnol, $\ln x\gt 0$, yaitu $x\gt 1$. Dengan $u=\ln x$, integral $\int u^{-1/2}du=2\sqrt{\ln x}+C$.

## 6. Pembahasan C

**C1.** $u=1+x^2$, batas dari satu ke lima.

```math
\int_1^5u^3du=\frac{5^4-1}{4}=156.
```

**C2.** $u=x^2$, batas $u(-2)=4$, $u(1)=1$. Karena integrand adalah $(e^{x^2})'$, FTC berlaku langsung dan nilai $e-e^4$. Tidak ada pembagian dengan $g'$ atau kebutuhan $g$ injective. Jika dipisah di nol, batas baru $4\to0$ dan $0\to1$ juga menghasilkan nilai yang sama.

**C3.** Tulis limit $\lim_{b\to1^-}\int_0^b dx/\sqrt{1-x^2}$. Dengan $x=\sin t$ pada cabang $t\in[0,\arcsin b]$, $\cos t\gt 0$. Integral berubah menjadi $\arcsin b$, karena penyebut $\cos t$ dan $dx=\cos t\,dt$. Limit $\pi/2$ ada. Jangan menerapkan pembagian $\cos t$ pada titik ujung yang nol tanpa terlebih dahulu memakai limit.

**C4.** Pilih $u=8-x$, $du=-dx$. Batas enam ke tiga.

```math
-3\int_6^3\frac{du}{u}=3\ln2.
```

Nilainya positif, sesuai integrand positif pada interval asal.

**C5.** Fungsi $x^2$ mengambil nilai yang sama pada $x$ positif dan negatif; invers tunggal $\sqrt u$ hanya mengembalikan cabang nonnegatif. Pada cabang negatif inversnya $-\sqrt u$. Syarat injectivity diperlukan untuk substitution melalui invers; jika tidak, pecah dan gunakan cabang yang benar.

**C6.** Integrand $2/x$ singular di nol. Definisi improper mengharuskan dua limit terpisah. Integral pada $[-1,0)$ menuju $-\infty$, dan pada $(0,1]$ menuju $+\infty$. Karena kedua nilai bukan real terbatas, integral improper tidak ada sebagai jumlah real. Pembatalan dengan batas simetris memberi principal value nol, tetapi itu konsep berbeda.

## 7. Pembahasan D

**D1.** Pilih $u=\sqrt x$ sehingga $x=u^2$ dan $dx=2u\,du$ pada cabang positif. Maka

```math
\int\frac{2u}{1+u}du=2u-2\ln(1+u)+C.
```

Hasil $2\sqrt x-2\ln(1+\sqrt x)+C$.

**D2.** Pilih $x=u^6$ untuk menghilangkan akar kuadrat dan kubik sekaligus, dengan $u\gt 0$. Penyebut $u^3+u^2=u^2(u+1)$, $dx=6u^5du$. Integral menjadi $6\int u^3/(u+1)du$. Bagi polinomial:

```math
\frac{u^3}{u+1}=u^2-u+1-\frac1{u+1}.
```

Jadi hasil $2u^3-3u^2+6u-6\ln(u+1)+C$ dengan $u=x^{1/6}$.

**D3.** Kalikan pembilang dan penyebut dengan $e^x$, menghasilkan $e^{2x}/(e^{2x}+1)$. Pilih $u=1+e^{2x}$, $du=2e^{2x}dx$. Hasil $\frac12\ln(1+e^{2x})+C$.

**D4.** Penyebut $(x+2)^2+4$. Pilih $u=(x+2)/2$. Maka hasil

```math
\frac12\arctan\left(\frac{x+2}{2}\right)+C.
```

Verifikasi dengan turunan chain rule.

**D5.** Karena $\sqrt{x^2+9}\gt |x|$, penyebut selalu positif. Rasionalisasi:

```math
\frac{1}{\sqrt{x^2+9}+x}=\frac{\sqrt{x^2+9}-x}{9}.
```

Untuk akar, pilih $x=3\sinh t$, sehingga $\sqrt{x^2+9}=3\cosh t$ dan $dx=3\cosh t\,dt$. Integral akar menjadi $9\int\cosh^2t\,dt$, yang menghasilkan

```math
\int\sqrt{x^2+9}\,dx
=\frac{x\sqrt{x^2+9}}2+\frac92\ln\left(x+\sqrt{x^2+9}\right)+C.
```

Konstanta $\ln3$ terserap. Jadi antiturunan awal adalah

```math
\frac{x\sqrt{x^2+9}-x^2}{18}
+\frac12\ln\left(x+\sqrt{x^2+9}\right)+C.
```

Argumen log positif untuk semua real. Turunannya memberi bentuk rasionalisasi tadi. Substitusi hiperbolik akan ditata sistematis pada bab integral trig berikutnya; di sini dipakai sebagai contoh alternatif yang diverifikasi.

**D6.** Jika $g(a)=g(b)$, ruas kanan nol, walaupun $g$ bervariasi di interior. Pilih $g(x)=x^2$, $f(u)=1$, interval $[-1,1]$. Integrand $2x$ bukan fungsi nol, tetapi integral nol karena antiturunan $x^2$ bernilai sama di kedua batas. Ini menunjukkan signed accumulation, bukan luas absolut.

## 8. Pembahasan tantangan

**T1.** Pilih $u=1+x^2$, sehingga $x^5dx=(x^2)^2(xdx)=(u-1)^2du/2$. Maka

```math
\frac12\int\frac{(u-1)^2}{u^2}du
=\frac12\int(1-2/u+1/u^2)du
=\frac u2-\ln u-\frac1{2u}+C.
```

Karena $u\gt 0$, tidak perlu absolut. Kembalikan variabel.

**T2.** Pilih $u=\sqrt x$, sehingga $dx=2u\,du$. Batas nol ke satu. Integrand $2u/(1+u)^2$. Pada titik awal, invers $x=u^2$ justru terdiferensialkan dengan baik; substitusi formula pullback dapat diverifikasi langsung. Pilih $v=1+u$, batas satu ke dua:

```math
2\int_1^2(1/v-1/v^2)\,dv
=2[\ln v+1/v]_1^2
=2\ln2-1.
```

**T3.** Jika $f$ kontinu pada $[0,a^2]$, dengan $F'=f$,

```math
\int_{-a}^a f(x^2)2x\,dx=F(a^2)-F(a^2)=0.
```

Sebaliknya, $f(x^2)$ adalah fungsi genap. Untuk integral tanpa faktor $2x$, tulis

```math
\int_{-a}^a f(x^2)\,dx
=2\int_0^a f(x^2)\,dx
=\int_0^{a^2}\frac{f(u)}{\sqrt u}\,du.
```

Ruas terakhir improper pada nol, tetapi konvergen karena $f$ kontinu dan karenanya bounded pada interval kompak. Pembuktian melalui substitusi pada $[\varepsilon,a]$ lalu limit $\varepsilon\to0^+$. Dua integral berbeda karena jacobian/scaling yang berbeda.

**T4.** Ambil antiturunan $F$ dari $f$ pada interval yang memuat citra $g$. Aturan rantai memberi $(F\circ g)'=f(g(x))g'(x)$. FTC menghasilkan identitas batas tanpa kebutuhan $g'$ nonnol atau monoton. Untuk mengubah integral dengan invers, kita perlu cabang $g$ satu-satu dan kondisi differentiability invers yang sesuai, biasanya $g'$ kontinu nonnol pada bagian interval. Jika ada titik singular atau ekstremum, pisahkan cabang atau gunakan limit. Teorema pullback tidak boleh disamakan dengan pembagian $dx=du/g'(x)$ di semua titik.

## 9. Gerbang penguasaan dan kredit

Target minimal 77 dari 96 poin serta 17 dari 24 pada tiap kelompok. Sebelum lulus, Anda harus dapat menjelaskan mengapa $g$ boleh tidak monoton dalam pullback tetapi cabang invers harus jelas, serta membedakan improper integral dari principal value.

Kredit R6 Zegarelli, *Calculus II For Dummies*, 2008, Bab 4–5 hlm.105–134; R4 Spivak, *Calculus*, edisi keempat Ch19 hlm.363–388; R3 Thompson–Gardner, *Calculus Made Easy*, XX hlm.227–234. Semua soal dan pembahasan adalah orisinal, termasuk domain absolut dan cabang inverse trig, substitusi bertingkat, missing factors dan contoh integral improper. Pendalaman integral tak wajar dan hiperbolik sistematis tetap pada bab yang sesuai.
