# Bab 5.1 C — Turunan Schwarzian dan evaluasi aturan diferensiasi

Bagian ini memiliki dua tujuan. Pertama, kita menggunakan aturan turunan tingkat tinggi untuk membangun suatu operator yang tidak berperilaku persis seperti turunan biasa. Kedua, kita menguji penguasaan seluruh Bab 5.

Turunan Schwarzian adalah pengayaan. Memahaminya membantu melihat bagaimana aturan rantai dapat menghasilkan struktur yang baru. Anda tidak perlu menghafal rumus ini untuk sekadar menghitung turunan fungsi sehari-hari.

## 5.1 C.1 — Operator Schwarzian dan komposisi

### Definisi, domain dan motivasi

Nama *Schwarzian* berasal dari matematikawan Hermann Amandus Schwarz. Operator adalah aturan yang menerima objek matematika dan menghasilkan objek lain; kata ini berasal dari Latin *operari*, melakukan pekerjaan. Turunan biasa adalah operator yang menerima fungsi dan, pada domain yang relevan, menghasilkan fungsi turunannya.

Jika $f$ terdiferensiasi tiga kali pada interval terbuka $I$ dan $f'$ tidak nol di interval itu, turunan Schwarzian didefinisikan sebagai

```math
\mathcal S f(x)=\frac{f^{(3)}(x)}{f'(x)}
-\frac32\left(\frac{f''(x)}{f'(x)}\right)^2.
```

Syarat $f'(x)\ne0$ penting: ada dua pembagian oleh turunan pertama. Meskipun ketiga turunan ada di suatu titik, operator ini tidak didefinisikan oleh formula tersebut jika $f'$ nol di titik itu.

Untuk fungsi affine $f(x)=ax+b$, $a\ne0$, turunan kedua dan ketiga nol, sehingga $\mathcal S f=0$. Untuk fungsi bukan linear $f(x)=x^2$ pada $x\ne0$, kita memperoleh

```math
\mathcal S f=0-\frac32\left(\frac2{2x}\right)^2
=-\frac{3}{2x^2}.
```

Jangan menambahkan nilai di nol tanpa definisi baru. Yang sudah kita ketahui hanya bahwa rumus asal tidak terdefinisi di sana.

Schwarzian mengukur kombinasi terpilih dari perubahan turunan fungsi, bukan sekadar turunan ketiga. Kita akan melihat bahwa beberapa transformasi yang mengubah turunan pertama dan kedua tetap tidak mengubah Schwarzian tertentu.

### Representasi yang memudahkan perhitungan

Tentukan fungsi pemantara $P_f=f''/f'$. Dengan aturan hasil bagi,

```math
P_f'=\frac{f^{(3)}}{f'}-\left(\frac{f''}{f'}\right)^2.
```

Maka

```math
\mathcal S f=P_f'-\frac12 P_f^2.
```

Ini bukan definisi tambahan yang bersaing; kedua bentuk sama secara aljabar selama $f'$ tidak nol. Bentuk kedua mengurangi pengembangan rumus komposisi.

### Aturan rantai Schwarzian

Ambil $g:J\to I$ dan $f:I\to\mathbb R$, masing-masing terdiferensiasi tiga kali, dengan $g'(x)\ne0$ dan $f'(g(x))\ne0$ pada interval yang digunakan. Maka turunan komposisi $h=f\circ g$ tidak nol karena $h'=(f'\circ g)g'$.

Aturan rantai untuk operator ini menyatakan:

```math
\mathcal S(f\circ g)
=((\mathcal S f)\circ g)(g')^2+\mathcal S g.
```

Mari turunkan, bukan sekadar menerima rumus tersebut.

Dari turunan pertama dan kedua komposisi,

```math
\begin{aligned}
P_h=\frac{h''}{h'}
&=\frac{(f''\circ g)(g')^2+(f'\circ g)g''}
{(f'\circ g)g'}\\
&=(P_f\circ g)g'+P_g.
\end{aligned}
```

Pembagian faktor $f'\circ g$ dan $g'$ di sini sah berdasarkan hipotesis.

Turunkan hasil itu:

```math
P_h'=(P_f'\circ g)(g')^2+(P_f\circ g)g''+P_g'.
```

Sementara kuadratnya adalah

```math
P_h^2=(P_f\circ g)^2(g')^2
+2(P_f\circ g)g'P_g+P_g^2.
```

Kurangkan separuh kuadrat dari turunan. Dua suku campuran
$(P_f\circ g)g''$ dan $(P_f\circ g)g'P_g$ persis sama, karena $g'P_g=g''$. Mereka saling membatalkan.

```math
\begin{aligned}
P_h'-\tfrac12P_h^2
&=\left((P_f'-\tfrac12P_f^2)\circ g\right)(g')^2
+(P_g'-\tfrac12P_g^2)\\
&=((\mathcal S f)\circ g)(g')^2+\mathcal S g.
\end{aligned}
```

Bukti ini hanya memakai aturan hasil bagi, produk, rantai, dan aljabar. Bentuk koefisien $3/2$ pada definisi menjadi masuk akal karena ia menghasilkan pembatalan suku campuran yang tepat.

### Contoh: pangkat dan komposisi

Untuk $f(x)=x^m$, $m$ bilangan bulat tak nol, pada domain $x\ne0$, $P_f=(m-1)/x$. Maka

```math
\mathcal S f=-\frac{m-1}{x^2}-\frac{(m-1)^2}{2x^2}
=\frac{1-m^2}{2x^2}.
```

Fungsi $x$ dan $1/x$ memiliki Schwarzian nol pada domain masing-masing; pangkat lain pada umumnya tidak.

Coba komposisi $f(x)=x^2$, $g(x)=x^3$ untuk $x\gt 0$. Aturan Schwarzian memberi

```math
\begin{aligned}
\mathcal S(f\circ g)
&=-\frac{3}{2x^6}(3x^2)^2-\frac4{x^2}\\
&=-\frac{35}{2x^2}.
\end{aligned}
```

Komposisinya $x^6$. Rumus pangkat memberi $(1-36)/(2x^2)$, sesuai hasil.

## 5.1 C.2 — Transformasi pecahan linear dan invers

### Transformasi Möbius

Nama Möbius berasal dari August Ferdinand Möbius. Dalam pembahasan satu variabel real ini, transformasi pecahan linear berbentuk

```math
M(x)=\frac{ax+b}{cx+d},\qquad ad-bc\ne0,\quad cx+d\ne0.
```

Syarat $ad-bc\ne0$ disebut kondisi nondegenerat: koefisien tidak menghasilkan fungsi konstan setelah penyederhanaan. Besaran $ad-bc$ disebut determinan matriks koefisien $2\times2$, istilah yang nantinya diperdalam pada Aljabar Linear.

Aturan hasil bagi memberi

```math
M'(x)=\frac{ad-bc}{(cx+d)^2}.
```

Karena pembilang tidak nol, $M'$ tidak nol pada domain. Dua turunan berikutnya:

```math
M''(x)=-\frac{2c(ad-bc)}{(cx+d)^3},
\qquad
M^{(3)}(x)=\frac{6c^2(ad-bc)}{(cx+d)^4}.
```

Tetapi Schwarzian-nya nol:

```math
\mathcal SM
=\frac{6c^2}{(cx+d)^2}-\frac32\frac{4c^2}{(cx+d)^2}
=0.
```

Kasus $c=0$ termasuk dalam perhitungan ini, dengan $d\ne0$ dari syarat determinan. Bila determinan nol, formula menjadi fungsi konstan pada domain tak kosong dan turunannya nol; Schwarzian dengan definisi di atas tidak tersedia, sehingga kita tidak boleh menyimpulkan nol lewat pembagian yang tidak sah.

### Invariansi komposisi dari luar

*Invarian* berarti sesuatu yang tetap dalam perubahan tertentu; dari Latin *in* (tidak) dan *variare* (berubah). Jika $g(x)$ berada dalam domain $M$ dan $g'(x)\ne0$ serta semua turunan dibutuhkan ada, aturan rantai memberi

```math
\mathcal S(M\circ g)=((\mathcal S M)\circ g)(g')^2+\mathcal Sg=\mathcal Sg.
```

Jadi mengganti keluaran $g$ lewat transformasi pecahan linear nondegenerat tidak mengubah Schwarzian, pada domain komposisi yang memenuhi syarat.

Sebaliknya, menempatkan transformasi sebagai fungsi dalam memberi

```math
\mathcal S(g\circ M)=((\mathcal Sg)\circ M)(M')^2.
```

Ini tidak selalu identik dengan $\mathcal Sg$ sebagai fungsi $x$. Ada substitusi dan faktor kuadrat turunan. Perbedaan urutan komposisi tetap penting.

Contoh: $g(x)=x^3$ pada $x\gt 0$ dan $M(u)=(2u+1)/(u+3)$. Determinan $6-1=5$, dan penyebut positif bila $u\gt 0$. Maka $\mathcal S(M\circ g)=-4/x^2$ tanpa mendiferensiasi pecahan bersarang tiga kali.

Jika $M(x)=2x+1$ dan ditempatkan di dalam $g$, pada $x\gt -1/2$ berlaku $\mathcal S(g\circ M)=-16/(2x+1)^2$. Ini bukan $-4/x^2$ pada domain bersama.

Invariansi ini tidak menyatakan bahwa posisi, kemiringan, atau semua kurva hasil transformasi tidak berubah. Hanya operator Schwarzian dalam komposisi luar yang dijamin identik.

### Schwarzian invers

Misalkan $f$ bijektif dari sebuah interval terbuka $I$ ke interval terbuka $J$, terdiferensiasi tiga kali, $f'$ tidak nol, dan invers $g=f^{-1}:J\to I$ kontinu. Dalam CI06 kita akan membuktikan teorema turunan invers secara umum. Di sini kita hanya memerlukan bentuknya pada kondisi eksplisit di atas.

Dari $f(g(y))=y$, jika $y\ne y_0$, bijektivitas memastikan $g(y)\ne g(y_0)$. Maka hasil bagi selisih invers dapat dibalik:

```math
\frac{g(y)-g(y_0)}{y-y_0}
=\frac{1}{
\dfrac{f(g(y))-f(g(y_0))}{g(y)-g(y_0)}}.
```

Kontinuitas $g$ membuat $g(y)\to g(y_0)$. Penyebut menuju $f'(g(y_0))\ne0$, jadi

```math
g'(y)=\frac1{f'(g(y))}.
```

Turunan ini tidak nol. Dengan aturan rantai dan hasil bagi di interval tersebut, jika $f$ mempunyai turunan sampai orde tiga, diferensiasi formula ini dua kali menjamin keberadaan $g''$ dan $g^{(3)}$. Sebagai contoh,

```math
g''(y)=-\frac{f''(g(y))}{[f'(g(y))]^3}.
```

Jadi penerapan aturan Schwarzian pada identitas sah. Karena $\mathcal S(\operatorname{id})=0$,

```math
0=\mathcal S(f\circ g)=((\mathcal Sf)\circ g)(g')^2+\mathcal Sg.
```

Maka

```math
\mathcal S(f^{-1})(y)
=-\frac{(\mathcal S f)(f^{-1}(y))}
{[f'(f^{-1}(y))]^2}.
```

Rumus tersebut bukan hanya perubahan tanda. Evaluasi pada titik invers serta skala penyebut wajib diperhatikan.

Contoh: $f(x)=x^2$ pada $(0,\infty)$, invers $g(y)=\sqrt y$. Dengan $\mathcal Sf(x)=-3/(2x^2)$, $f'(x)=2x$,

```math
\mathcal Sg(y)=
-\frac{-3/(2y)}{4y}=\frac{3}{8y^2}.
```

Verifikasi langsung: $g'=(1/2)y^{-1/2}$, $g''=-(1/4)y^{-3/2}$, dan $g^{(3)}=(3/8)y^{-5/2}$. Maka rasio turunan ketiga terhadap pertama $3/(4y^2)$; kuadrat rasio turunan kedua terhadap pertama $1/(4y^2)$. Hasil $3/(8y^2)$.

Jika $f(x)=x^3$ pada seluruh garis, ia bijektif dan invers kontinu, tetapi $f'(0)=0$. Invers akar kubik tidak mempunyai turunan hingga di nol. Oleh sebab itu rumus Schwarzian invers tidak berlaku di nol.

### Batas klaim

Rumus di atas membuktikan bahwa transformasi pecahan linear nondegenerat mempunyai Schwarzian nol, bukan otomatis bahwa setiap fungsi berschwarzian nol adalah transformasi semacam itu. Arah sebaliknya memerlukan argumen tambahan; kita tidak mengklaimnya di sini. Begitu pula tidak ada kesimpulan langsung mengenai dinamika suatu sistem hanya dari tanda Schwarzian tanpa hipotesis dan teorema lain.

**Rujukan:** R4, Bab 10 soal 19 hlm. 184 dan Bab 12 soal 6, 11–13 hlm. 240. Pembuktian dengan fungsi pemantara $P_f$ serta contoh numerik dibuat orisinal. Syarat invers, domain dan koefisien $3/2$ mengikuti definisi Schwarzian sumber.

## Latihan pengayaan Schwarzian

1. Tentukan domain Schwarzian dan nilainya untuk $f(x)=5x-4$.
2. Hitung $\mathcal Sf$ untuk $f(x)=x^4$ pada $x\ne0$.
3. Hitung $\mathcal Sf$ untuk $f(x)=x^{-2}$ pada $x\ne0$.
4. Hitung langsung $P_f$ dan $\mathcal Sf$ untuk $f(x)=(3x+7)/(x-2)$.
5. Apakah transformasi $M(x)=(2x+6)/(x+3)$ mempunyai Schwarzian nol pada domainnya? Jelaskan.
6. Jika $g(x)=x^4$ pada $x\gt 0$ dan $M(u)=1/(u+1)$, tentukan $\mathcal S(M\circ g)$.
7. Jika $g(x)=x^4$ pada $x\gt 0$ dan $M(x)=3x+2$, tentukan $\mathcal S(g\circ M)$ pada $x\gt -2/3$.
8. Gunakan komposisi untuk menghitung $\mathcal S(x^8)$ melalui $x^2$ dan $x^4$ pada $x\gt 0$.
9. Gunakan invers untuk mencari Schwarzian akar pangkat tiga pada $y\gt 0$.
10. Mengapa rumus invers untuk $f(x)=x^4$ di seluruh garis tidak dapat langsung diterapkan?

## Kunci latihan Schwarzian

1. $f'=5\ne0$ di seluruh garis, $f''=f^{(3)}=0$, sehingga $\mathcal Sf=0$.
2. Rumus pangkat memberi $(1-16)/(2x^2)=-15/(2x^2)$.
3. Rumus pangkat dengan $m=-2$ memberi $(1-4)/(2x^2)=-3/(2x^2)$.
4. Determinan $3(-2)-7=-13\ne0$. $M'=-13/(x-2)^2$, $M''=26/(x-2)^3$. Maka $P_f=-2/(x-2)$, $P_f'=2/(x-2)^2$, dan $P_f'-P_f^2/2=0$ pada $x\ne2$.
5. Tidak terdefinisi: penyebut mengecualikan −3, tetapi fungsi sama dengan 2 pada domain, sehingga $M'=0$.
6. Determinan transformasi $\begin{pmatrix}0&1\\1&1\end{pmatrix}$ adalah −1. Dengan invariansi luar, $-15/(2x^2)$.
7. Karena $M'=3$, hasil $9[-15/(2(3x+2)^2)]=-135/(2(3x+2)^2)$.
8. Ambil $f(u)=u^2$, $g(x)=x^4$. Hasil $[-3/(2x^8)](4x^3)^2-15/(2x^2)=-63/(2x^2)$, cocok dengan rumus pangkat.
9. Untuk $f=x^3$ pada $x\gt 0$, $\mathcal Sf=-4/x^2$, $f'=3x^2$. Maka $\mathcal S f^{-1}(y)=4/(9y^2)$.
10. Fungsi $x^4$ tidak injektif di seluruh garis dan $f'(0)=0$. Perlu pembatasan cabang (misalnya $x\gt 0$) dan syarat turunan tidak nol sebelum memakai formula.

## 5.1 C.3 — Evaluasi integratif Bab 5

Evaluasi ini menyatukan aturan jumlah, produk, hasil bagi, pangkat, rantai, domain, turunan berulang, aplikasi laju dan kritik terhadap pembuktian. Kerjakan tanpa melihat kunci. Jangan menganggap rumus formal cukup bila titik yang diminta berada di luar domain pelaksanaannya.

Pada soal trig, Anda boleh memakai aturan dasar yang telah diturunkan dari limit trig dan aturan jumlah/rantai, atau jika belum dikuasai, gunakan sebagai data yang diberikan: $(\sin x)'=\cos x$ dan $(\cos x)'=-\sin x$ pada radian. Bab 6 akan mengembangkan fungsi transenden lebih mendalam.

1. Turunkan $p(x)=7x^5-4x^3+9x-2$.
2. Gunakan aturan produk untuk $f(x)=(x^3+2)(4x^2-1)$.
3. Turunkan $f(x)=(3x^2+1)/(x^2-4)$ dan tentukan domain turunannya.
4. Cari turunan $\frac{1}{(2x-3)^4}$ pada domainnya.
5. Turunkan $y=\sqrt{3+(x^2+1)^3}$ serta periksa domain.
6. Turunkan $F(x)=\sin((x^2+2)^3)$ dalam radian.
7. Turunkan $F(x)=\cos(2\sin(x^2))$.
8. Turunkan $F(x)=(\sin(3x))^2/(1+x^2)$.
9. Jika $f(x+2)=x^4+3x$, tentukan $f'(5)$ dan $f'(x+2)$.
10. Jika $f(x)=x^3+1$, tentukan $f'(f(x))$ dan $(f\circ f)'(x)$.
11. Bukti rantai tidak boleh membagi $g(a+h)-g(a)$ jika nol. Mengapa teorema tetap benar?
12. Diketahui $f'(2)=5$, $f''(2)=6$, $g(1)=2$, $g'(1)=-2$, $g''(1)=3$. Tentukan turunan pertama dan kedua komposisi di 1.
13. Luas persegi panjang berubah karena panjang $l=8$ cm, lebar $w=3$ cm, dengan $l'=2$ cm/s dan $w'=-1$ cm/s. Hitung laju luas.
14. Dua benda bergerak pada garis horizontal dan vertikal dengan koordinat $A=(u(t),0)$ dan $B=(0,v(t))$. Jika pada suatu saat $u=6$, $v=8$, $u'=1$, $v'=-2$ (cm,s), hitung laju jaraknya.
15. Bola bertambah volume $36\pi$ cm³/s saat radius 3 cm. Hitung laju radius dan luas irisan tengah.
16. Tentukan nilai $m,n$ agar fungsi $f(x)=2x^2-1$ untuk $x\le2$, dan $m(x-2)+n$ untuk $x\gt 2$ terdiferensiasi di 2.
17. Buktikan $f(x)=(x^3-8)/(x-2)$ tidak mempunyai turunan di 2 dalam definisi asal, kemudian tentukan turunan perluasan kontinu di sana.
18. Untuk $f(x)=x^2/(x+4)$, tentukan turunan orde empat.
19. Hitung turunan ketiga $(x^3\cos x)$ memakai Leibniz.
20. Tentukan turunan ketiga $P=(x-1)^3(x+5)^4$ di 1 tanpa mengembangkan semuanya.
21. Cari polinomial derajat paling tinggi tiga dengan $P(0)=-1$, $P'(0)=2$, $P(1)=3$, $P'(1)=0$.
22. Beri kontra-contoh aturan balik: jika $fg$ terdiferensiasi, maka $f$ dan $g$ terdiferensiasi.
23. Tentukan regularitas $x^8\sin(1/x)$ dengan nilai nol di pusat.
24. Buktikan jika suatu polinomial $P$ dan garis tangen memiliki perpotongan di titik $a$, selisih mereka mempunyai faktor $(x-a)^2$.
25. Hitung $\mathcal S(M\circ g)$ untuk $M(u)=(4u-2)/(u+1)$, $g=x^5$ pada $x\gt 0$.

## Pembahasan evaluasi integratif

1. Linearitas dan pangkat memberi $p'(x)=35x^4-12x^2+9$.

2. $f'=3x^2(4x^2-1)+8x(x^3+2)=20x^4-3x^2+16x$.

3. Penyebut tidak nol untuk $x\ne\pm2$. Aturan bagi memberi $(6x(x^2-4)-2x(3x^2+1))/(x^2-4)^2=-26x/(x^2-4)^2$.

4. Rantai pangkat negatif: $-8(2x-3)^{-5}$, domain $x\ne3/2$.

5. Isi akar minimal 4 sehingga domain seluruh garis dan rantai sah. Turunan $3x(x^2+1)^2/\sqrt{3+(x^2+1)^3}$.

6. $F'=6x(x^2+2)^2\cos((x^2+2)^3)$.

7. $F'=-4x\cos(x^2)\sin(2\sin(x^2))$.

8. $F'=[6\sin(3x)\cos(3x)(1+x^2)-2x\sin^2(3x)]/(1+x^2)^2$; domain seluruh garis.

9. Dengan $u=x+2$, $f(u)=(u-2)^4+3(u-2)$, sehingga $f'(5)=4\cdot3^3+3=111$ dan $f'(x+2)=4x^3+3$.

10. Yang pertama $3(x^3+1)^2$; yang kedua $9x^2(x^3+1)^2$.

11. Bentuk fungsi galat $\Phi(u)=[f(u)-f(g(a))]/[u-g(a)]$ saat $u\ne g(a)$ dan $\Phi(g(a))=f'(g(a))$. Diferensiabilitas $f$ membuatnya kontinu di pusat. Identitas hasil bagi selisih komposisi $\Phi(g(a+h))(g(a+h)-g(a))/h$ berlaku juga saat kenaikan dalam nol; limitnya $f'(g(a))g'(a)$.

12. Pertama $5(-2)=-10$; kedua $6(-2)^2+5(3)=39$.

13. $A'=l'w+lw'=6-8=-2$ cm²/s. Luas mengecil walaupun panjang meningkat.

14. $D=\sqrt{u^2+v^2}=10$, $D'=(uu'+vv')/D=(6-16)/10=-1$ cm/s.

15. $V'=4\pi r^2r'=36\pi r'$, jadi $r'=1$ cm/s dan $A'=2\pi rr'=6\pi$ cm²/s.

16. Kontinuitas $n=7$; turunan kiri 8 sehingga $m=8$. Turunan kedua tidak ada karena turunan kedua satu sisi masing-masing 4 dan 0.

17. Fungsi asal tidak terdefinisi di 2. Pada domainnya sama dengan $x^2+2x+4$. Isi nilai 12 di 2 untuk memperoleh polinomial penuh; turunannya di 2 adalah 6.

18. Pembagian memberi $x-4+16/(x+4)$ pada $x\ne-4$. Turunan orde empat $384/(x+4)^5$.

19. $6\cos x-18x\sin x-9x^2\cos x+x^3\sin x$.

20. Akar bermultiplisitas tiga, $P^{(3)}(1)=3!6^4=7776$.

21. $P=-1+2x+bx^2+cx^3$, $b+c=2$, $2b+3c=-2$. Jadi $c=-6,b=8$, hasil $-1+2x+8x^2-6x^3$.

22. $f=g=|x|$, produk $x^2$ terdiferensiasi di 0, tetapi kedua faktor tidak.

23. Sesuai $8=2\cdot4$, turunan hingga keempat ada, tetapi keempat tidak kontinu di nol. Fungsi $C^3$ bukan $C^4$.

24. Untuk tangen $T(x)=P(a)+P'(a)(x-a)$, selisih $R=P-T$ memenuhi $R(a)=R'(a)=0$. Jika $R$ bukan nol, kriteria multiplisitas memberi faktor tersebut; polinomial nol juga habis dibagi.

25. Determinannya $4+2=6\ne0$, penyebut positif. Schwarzian transformasi nol; hasil sama dengan $\mathcal Sg=(1-25)/(2x^2)=-12/x^2$.


## Cek penguasaan

Anda siap maju apabila dapat menghitung turunan komposisi bertingkat tanpa tertukar dengan evaluasi fungsi turunan, menjaga syarat domain setiap langkah, membuktikan aturan rantai termasuk kenaikan pemantara yang nol, mengelola turunan berulang, menjelaskan contoh penyangkal, serta menyelesaikan laju terkait sederhana dengan unit yang tepat. Untuk polinomial, Anda juga harus dapat memeriksa multiplisitas akar dan syarat interpolasi. Schwarzian merupakan pengayaan; Anda boleh membaca ulang setelah menguasai turunan invers.

## Referensi

- R4, Michael Spivak, *Calculus*, edisi keempat, Bab 10 hlm. 168–187 dan Bab 12 hlm. 239–243. Fokus Schwarzian: soal 19 hlm. 184 dan soal 13 hlm. 240. Keluarga evaluasi integratif menggabungkan aturan-aturan bab, komposisi, laju terkait sederhana, nilai mutlak, domain, Leibniz dan fungsi patologis.
- R3, Silvanus P. Thompson, *Calculus Made Easy*, revisi Martin Gardner, Bab V–IX hlm. 59–102; R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, VIII §3 hlm. 427–433 (aturan diferensiasi). Soal, contoh angka, dan solusi di bagian ini dibuat orisinal, bukan salinan soal referensi.
