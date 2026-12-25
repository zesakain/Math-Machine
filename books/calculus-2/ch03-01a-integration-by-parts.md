# Bab 3.1 A — Integrasi parsial — membalik aturan hasil kali

Pernahkah kita mencoba mencari antiturunan dari $x e^x$? Kita mengenal antiturunan $x$ dan $e^x$ secara terpisah. Tetapi mengalikan kedua antiturunan tidak mengembalikan fungsi semula.

Metode dalam bab ini mengubah integral suatu hasil kali menjadi integral hasil kali lain. Kita akan belajar kapan perubahan itu menguntungkan, bagaimana menjaga domain, serta bagaimana mengulangi proses secara sistematis.

**Prasyarat:** aturan hasil kali, aturan rantai, FTC, integral dasar, substitusi, turunan logaritma dan fungsi trigonometri invers.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 6, hlm. 135–150 (aturan hasil kali, pilihan faktor, metode tabel DI). R4, Michael Spivak, *Calculus*, Bab 19, hlm. 363–388, khususnya hlm. 366–368 dan soal 3, 8–10, 14–16, 18–19 pada hlm. 382–388. R3, Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, Bab XX hlm. 227–234, khususnya 227–230 dan latihan XIX. Contoh, pembuktian tambahan, dan soal di bawah adalah susunan asli. Kasus integral berulang secara siklis serta rumus reduksi umum diteruskan pada bagian berikutnya; substitusi trigonometris, pecahan parsial, dan integral tak wajar mempunyai bab masing-masing.

## CII03.01 — Identitas parsial dan pembuktiannya

### Arti istilah

Integrasi parsial, bahasa Inggris *integration by parts*, berarti melakukan integrasi dengan memisahkan peran dua faktor. Kata *part* berakar dari bahasa Latin *pars*, bagian. Dalam konteks ini "parsial" tidak berarti turunan parsial suatu fungsi multivariabel. Kita masih bekerja dengan satu variabel.

Epistemologinya sederhana: metode ini bukan rumus yang ditemukan dari pola angka, melainkan akibat pasti dari aturan turunan yang sudah kita buktikan.

Ambil $u,v$ yang dapat diturunkan pada suatu selang. Aturan hasil kali menyatakan

```math
(uv)'=u'v+uv'.
```

Pindahkan satu suku ke ruas kiri:

```math
uv'=(uv)'-u'v.
```

Jika $u',v'$ kontinu, kedua hasil kali dapat diintegralkan pada subselang tertutup $[a,b]$. FTC menghasilkan

```math
\int_a^b u(x)v'(x)\,dx
=[u(x)v(x)]_a^b-\int_a^b u'(x)v(x)\,dx.
```

Notasi kurung siku berarti selisih nilai ujung, $[uv]_a^b=u(b)v(b)-u(a)v(a)$.

Bentuk antiturunan:

```math
\int u\,dv=uv-\int v\,du.
```

Di sini $du=u'(x)dx$ dan $dv=v'(x)dx$. Notasi diferensial meringkas fungsi yang diturunkan dan diintegralkan, bukan membenarkan pembatalan simbol secara bebas.

### Makna konstanta

Pilih satu antiturunan dari $u'v$ pada selang terhubung, sebut $H$. Maka $uv-H$ merupakan antiturunan dari $uv'$, sehingga seluruh jawabannya $uv-H+C$.

Jika kita mengganti antiturunan $v$ oleh $v+c$ dengan konstanta $c$, tambahan ruas kanan ialah $cu-\int c\,du$, yaitu hanya suatu konstanta. Karena itu kita bebas memilih $v$ yang sederhana. Untuk integral tentu, tambahan tersebut tepat saling meniadakan.

Tidak benar bahwa kita dapat mengambil konstanta baru pada setiap titik dari selang terhubung. Tetapi pada domain tak terhubung, konstanta boleh berbeda pada setiap komponen. Misalnya $1/x$ mempunyai antiturunan $\ln|x|+C_+$ pada $x\gt 0$ dan $\ln|x|+C_-$ pada $x\lt 0$. Kedua konstanta tidak wajib sama.

### Contoh pertama

Carilah $\int (2x+1)e^x\,dx$. Pilih

```math
u=2x+1,\quad dv=e^x\,dx,\quad
du=2\,dx,\quad v=e^x.
```

Turunan faktor pertama telah menjadi konstanta; faktor eksponensial mudah diintegralkan.

```math
\int (2x+1)e^x\,dx
=(2x+1)e^x-2e^x+C
=(2x-1)e^x+C.
```

Pemeriksaan: turunkan $(2x-1)e^x$ dengan aturan hasil kali. Hasil $2e^x+(2x-1)e^x=(2x+1)e^x$.

### Contoh integral tentu

Carilah $\int_0^{\pi/2}(x+1)\cos x\,dx$.

```math
u=x+1,\quad dv=\cos x\,dx,\quad
du=dx,\quad v=\sin x.
```

```math
\int_0^{\pi/2}(x+1)\cos x\,dx
=[(x+1)\sin x]_0^{\pi/2}
-\int_0^{\pi/2}\sin x\,dx.
```

Suku batas ialah $\pi/2+1$; integral sisa satu. Jadi hasil $\pi/2$. Kedua suku batas harus dievaluasi pada **dua** ujung. Kita tidak menulis $+C$ pada integral tentu.

### Batas keberlakuan

Hipotesis kontinu bagi turunan cukup untuk pembuktian FTC yang sederhana. Ada versi lebih umum dengan keteraturan lain, tetapi bab ini tidak memerlukannya.

Jika salah satu faktor tidak terdefinisi di ujung, jangan langsung menggunakan rumus tentu. Kerjakan dahulu pada selang yang aman, lalu gunakan limit jika integral tak wajar benar-benar konvergen. Begitu juga jika fungsi memiliki diskontinuitas internal; pecah selang atau periksa apakah integral yang dimaksud benar-benar ada.

## CII03.02 — Memilih faktor: strategi, bukan hukum

Kita hendak mencari $u$ yang turunannya menyederhanakan masalah, dan $dv$ yang antiturunannya dapat ditemukan. Dua syarat ini berjalan bersamaan.

Strategi yang sering disebut LIATE mengurutkan logaritma, trigonometrik invers, aljabar, trigonometrik, eksponensial. R6 memakai variasi LIAT. Ini mnemonic, yaitu alat bantu ingatan, bukan teorema yang menjamin pilihan terbaik.

Langkah keputusan:

1. Cek domain fungsi terlebih dahulu.
2. Coba sederhanakan secara aljabar.
3. Cek pola aturan rantai: adakah substitusi langsung yang lebih singkat?
4. Pilih faktor untuk diturunkan, dan pastikan faktor lain memiliki antiturunan yang diketahui.
5. Periksa integral sisa. Jika lebih sulit, ganti pilihan atau ubah metode.
6. Turunkan hasil akhir sebagai verifikasi.

### Dua pilihan, satu berhasil lebih langsung

Pada $\int x e^{2x}\,dx$, pilih $u=x$ dan $dv=e^{2x}dx$. Sisa menjadi setengah integral eksponensial.

```math
\int x e^{2x}\,dx
=\frac{x e^{2x}}2-\frac{e^{2x}}4+C.
```

Memilih $u=e^{2x}$ dan $dv=x\,dx$ juga sah, tetapi menghasilkan

```math
\int x e^{2x}\,dx
=\frac{x^2e^{2x}}2-\int x^2e^{2x}\,dx.
```

Pangkat polinom malah meningkat. Identitas benar; strategi tidak efisien.

Pada $\int (\ln x)/x\,dx$, untuk $x\gt 0$, substitusi $t=\ln x$ memberi $t^2/2+C$ langsung. Parsial juga berhasil karena $u=\ln x$ dan $v=\ln x$, tetapi integral semula muncul lagi. Metode yang menghasilkan satu langkah lebih masuk akal bila tidak ada tujuan khusus.

### Pilih substitusi lebih dulu bila tepat

Untuk $\int 2x\sin(x^2+3)\,dx$, faktor $2x$ adalah turunan argumen sinus. Substitusi $t=x^2+3$ memberi $-\cos(x^2+3)+C$. Tidak diperlukan parsial.

Untuk $\int \ln x/\sqrt{x}\,dx$, $x\gt 0$, parsial bekerja baik: $u=\ln x$ dan $dv=x^{-1/2}dx$. Maka $v=2\sqrt{x}$ dan sisa sebanding dengan $1/\sqrt{x}$.

```math
\int \frac{\ln x}{\sqrt{x}}\,dx
=2\sqrt{x}\ln x-4\sqrt{x}+C.
```

### Tidak semua hasil kali menjadi sederhana

Pertimbangkan $\int e^{-x^2}\,dx$. Memisahkan $u=e^{-x^2}$ dan $dv=dx$ membuat sisa $\int 2x^2e^{-x^2}\,dx$. Ini identitas sah, tetapi bukan solusi elementer.

Ada pula kasus ketika kita dapat memilih $u=x$ dan $dv=x e^{-x^2}\,dx$ untuk $\int x^2e^{-x^2}\,dx$, sehingga menurunkan pangkat dan menyisakan integral Gaussian.

```math
\int x^2e^{-x^2}\,dx
=-\frac{x e^{-x^2}}2+\frac12\int e^{-x^2}\,dx.
```

Kita telah membuat kemajuan: integral sulit direduksi menjadi integral dasar lain. Namun jangan mengklaim mempunyai antiturunan elementer ketika hanya mempunyai bentuk hubungan. Kajian yang membuktikan ketidak-elementeran memerlukan teori di luar metode ini.

## CII03.03 — Logaritma, invers trigonometri, dan domain

### Faktor tersembunyi satu

Fungsi tunggal dapat ditulis sebagai hasil kali dengan satu. Misalnya $\ln x=(\ln x)\cdot1$ untuk $x\gt 0$.

Dengan $u=\ln x$ dan $dv=dx$, kita memperoleh

```math
\int\ln x\,dx=x\ln x-x+C.
```

Pada $x\ne0$, bentuk yang relevan ialah

```math
\int\ln|x|\,dx=x\ln|x|-x+C.
```

Fungsi $\ln(x^2)$ didefinisikan untuk $x\ne0$, berbeda dari $2\ln x$ yang hanya terdefinisi untuk $x\gt 0$. Identitas global pada domainnya ialah $\ln(x^2)=2\ln|x|$.

### Pangkat dan logaritma

Untuk $x\gt 0$ dan real $p\ne-1$, pilih $u=\ln x$ serta $dv=x^pdx$:

```math
\int x^p\ln x\,dx
=\frac{x^{p+1}}{p+1}\ln x
-\frac{x^{p+1}}{(p+1)^2}+C.
```

Jika $p=-1$, penyebut menjadi nol. Jangan memakai rumus itu. Gunakan substitusi $t=\ln x$:

```math
\int\frac{\ln x}{x}\,dx=\frac12(\ln x)^2+C.
```

Pada komponen domain yang sesuai, versi dengan $\ln|x|/x$ juga memiliki antiturunan $\tfrac12(\ln|x|)^2$.

Untuk pangkat logaritma, pilih $u=(\ln x)^2$ dan $dv=dx$. Karena $du=2\ln x\,dx/x$, sisa menjadi $2\int\ln x\,dx$.

```math
\int (\ln x)^2\,dx
=x\big[(\ln x)^2-2\ln x+2\big]+C.
```

Jika $\ln\ln x$ muncul, ingat domain $x\gt 1$. Sebagai contoh, $u=\ln\ln x$ dan $dv=dx/x$ dapat dipilih, tetapi substitusi $t=\ln x$ lebih mudah. Hasilnya $(\ln x)\ln(\ln x)-\ln x+C$.

Sebaliknya, untuk $u=\ln\ln x$ dan $dv=dx$, kita memperoleh hubungan

```math
\int\ln\ln x\,dx
=x\ln\ln x-\int\frac{dx}{\ln x}.
```

Tidak ada alasan membuang integral sisa. R4 hlm. 388 soal 18 secara khusus menyoroti bahwa bentuk hubungan seperti ini bukan perhitungan antiturunan elementer.

### Komposisi logaritma

Hitung $\int\ln(1+4x^2)\,dx$ untuk seluruh real. Parsial memberi

```math
x\ln(1+4x^2)-\int\frac{8x^2}{1+4x^2}\,dx.
```

Sederhanakan pecahan sebelum integrasi:

```math
\frac{8x^2}{1+4x^2}=2-\frac2{1+4x^2}.
```

Karena antiturunan $2/(1+4x^2)$ adalah $\arctan(2x)$,

```math
\int\ln(1+4x^2)\,dx
=x\ln(1+4x^2)-2x+\arctan(2x)+C.
```

Domain seluruh real, sebab $1+4x^2\gt 0$.

### Invers trigonometri

"Invers" berakar dari Latin *invertere*, membalik. Fungsi invers berasal dari pembatasan domain fungsi asal agar bijektif. Notasi $\sin^{-1}x$ dalam konteks ini berarti $\arcsin x$, bukan $1/\sin x$.

Untuk $-1\lt x\lt 1$,

```math
(\arcsin x)'=\frac1{\sqrt{1-x^2}},
\qquad
(\arccos x)'=-\frac1{\sqrt{1-x^2}}.
```

Keduanya memakai akar positif. Dengan $dv=dx$, satu langkah parsial memberi

```math
\int\arcsin x\,dx=x\arcsin x+\sqrt{1-x^2}+C,
```

```math
\int\arccos x\,dx=x\arccos x-\sqrt{1-x^2}+C.
```

Fungsi asal kontinu di ujung $\pm1$, walau turunannya tidak terbatas di sana. Identitas antiturunan dibuktikan di interior. Untuk integral tentu yang mencakup ujung, nilai antiturunan dapat diperoleh melalui FTC pada selang interior diikuti kontinuitas; tidak diperlukan pembagian oleh nol.

Untuk principal arctan pada seluruh real, turunan $1/(1+x^2)$. Maka

```math
\int\arctan x\,dx=x\arctan x-\frac12\ln(1+x^2)+C.
```

Untuk arccot dengan pilihan rentang $(0,\pi)$, berlaku $\operatorname{arccot}x=\pi/2-\arctan x$. Jadi

```math
\int\operatorname{arccot}x\,dx
=x\operatorname{arccot}x+\frac12\ln(1+x^2)+C.
```

Konvensi cabang penting; jangan menyamakan semua definisi arccot lintas buku tanpa memeriksa rentangnya.

Arcsec, dengan konvensi rentang $[0,\pi]\setminus\{\pi/2\}$, memiliki turunan $1/(|x|\sqrt{x^2-1})$ untuk $|x|\gt 1$. Parsial memberi

```math
\int\operatorname{arcsec}x\,dx
=x\operatorname{arcsec}x-\int\frac{\operatorname{sgn}x}{\sqrt{x^2-1}}\,dx.
```

Pada setiap komponen $|x|\gt 1$, integral sisa ialah $\ln(|x|+\sqrt{x^2-1})$. Dengan demikian antiturunan lengkap adalah $x\operatorname{arcsec}x-\ln(|x|+\sqrt{x^2-1})+C$, dengan konstanta bebas per komponen. R6 hanya menonjolkan empat invers dasar pada tabel DI; arcsec tidak dilarang oleh identitas parsial.

### Pangkat aljabar kali invers

Untuk $\int x\arctan(x/2)\,dx$, pilih $u=\arctan(x/2)$ dan $dv=x\,dx$. Karena $du=2dx/(4+x^2)$,

```math
\int x\arctan(x/2)\,dx
=\frac{x^2}2\arctan(x/2)-\int\frac{x^2}{4+x^2}\,dx.
```

Pisahkan $x^2/(4+x^2)=1-4/(4+x^2)$.

```math
\int x\arctan(x/2)\,dx
=\left(\frac{x^2}2+2\right)\arctan(x/2)-x+C.
```

Sebagai latihan strategi gabungan, $\int\arcsin\sqrt{x}\,dx$ pada $0\lt x\lt 1$ dapat dikerjakan dengan $t=\sqrt{x}$ terlebih dahulu. Parsial pada $\int2t\arcsin t\,dt$ menyisakan integral aljabar yang lebih sederhana. Trigonometri substitusi juga dapat membantu, tetapi lakukan dengan domain yang benar.

### Antiturunan fungsi invers secara umum

R4 hlm. 388 soal 16 meminta generalisasi trik ini. Misalkan $f$ bijektif dari selang $J$ ke $K$, $f,f^{-1}$ terdiferensialkan dengan turunan kontinu pada interior, dan $F'=f$.

Terapkan parsial dengan $u=f^{-1}(y)$ dan $dv=dy$. Suku sisa dievaluasi dengan substitusi $x=f^{-1}(y)$:

```math
\int f^{-1}(y)\,dy
=y f^{-1}(y)-F(f^{-1}(y))+C.
```

Cara memeriksa langsung: turunan ruas kanan adalah $f^{-1}(y)+y(f^{-1})'(y)-f(f^{-1}(y))(f^{-1})'(y)$, sehingga dua suku terakhir saling meniadakan. Ini menunjukkan asal formula dari geometri luas invers dan aturan rantai, bukan hafalan. Hipotesis yang lebih lemah mungkin cukup, tetapi tidak perlu diasumsikan di sini.

## CII03.04 — Parsial berulang: tabel dengan sisa yang jelas

### Dari polinom menuju nol

Untuk polinom $P$ berderajat $m$, setiap turunan menurunkan derajat sampai mencapai nol: $P^{(m+1)}=0$. Ini memberi proses hingga.

Misalkan $G_0=g$ dan $G_1'=g$, $G_{j+1}'=G_j$. Semua antiturunan dipilih dengan konstanta sederhana nol jika tersedia. Terapkan parsial pertama:

```math
\int P G_0\,dx=P G_1-\int P'G_1\,dx.
```

Terapkan lagi pada integral terakhir. Setelah dua langkah:

```math
\int P G_0\,dx=P G_1-P'G_2+\int P''G_2\,dx.
```

Dengan induksi, setelah $k$ langkah, untuk fungsi yang cukup mulus,

```math
\int P g\,dx
=\sum_{j=0}^{k-1}(-1)^jP^{(j)}G_{j+1}
+(-1)^k\int P^{(k)}G_k\,dx.
```

Jika $k=m+1$, integral sisa antiturunan nol, sehingga seluruh kebebasan konstanta menjadi $+C$.

DI adalah singkatan dari diferensiasi dan integrasi. Tabel hanya membantu melacak formula ini. D berisi $P,P',P'',\ldots$, I berisi $g,G_1,G_2,\ldots$. Kalikan D baris $j$ dengan I baris berikutnya, tanda bergantian $+,-,+,\ldots$. Jika tabel dihentikan sebelum turunan nol, jangan buang integral sisa.

### Contoh eksponensial

Hitung $\int(2x^2-x)e^{-2x}\,dx$.

| Tanda | D | I (antiturunan dari baris sebelumnya) |
|---|---|---|
| awal | — | $e^{-2x}$ |
| $+$ | $2x^2-x$ | $-e^{-2x}/2$ |
| $-$ | $4x-1$ | $e^{-2x}/4$ |
| $+$ | $4$ | $-e^{-2x}/8$ |

Turunan berikutnya nol. Kalikan tiap baris dengan tanda.

```math
\int(2x^2-x)e^{-2x}\,dx
=-e^{-2x}\left(x^2+\frac x2+\frac14\right)+C.
```

Cek dengan aturan hasil kali: turunan ruas kanan adalah $e^{-2x}[2(x^2+x/2+1/4)-(2x+1/2)]$, sama dengan integran.

Untuk $\int P(x)e^{ax}dx$ dengan $a\ne0$, antiturunan ke-$j+1$ adalah $e^{ax}/a^{j+1}$ (jika konstanta nol). Maka

```math
\int P(x)e^{ax}\,dx
=e^{ax}\sum_{j=0}^{m}\frac{(-1)^jP^{(j)}(x)}{a^{j+1}}+C.
```

Jika $a=0$, integran menjadi $P(x)$; formula yang membagi $a$ tidak sah dan tidak diperlukan.

### Contoh trigonometri

Hitung $\int x^2\cos(3x)\,dx$. Gunakan tiga antiturunan berturut-turut dari cosinus:

```math
G_1=\frac{\sin(3x)}3,\qquad
G_2=-\frac{\cos(3x)}9,\qquad
G_3=-\frac{\sin(3x)}{27}.
```

Maka

```math
\int x^2\cos(3x)\,dx
=\frac{x^2\sin(3x)}3+\frac{2x\cos(3x)}9
-\frac{2\sin(3x)}{27}+C.
```

Jika $b=0$ pada faktor $\sin(bx)$ atau $\cos(bx)$, integran masing-masing nol atau $P(x)$, dan pembagian dengan $b$ tidak sah.

### Batas tentu pada proses berulang

Jika $P=x^2$ dan $g=e^x$, hasil antiturunan adalah $e^x(x^2-2x+2)$. Untuk selang $[0,1]$,

```math
\int_0^1 x^2e^x\,dx=e-2.
```

Bisa juga mengevaluasi suku batas pada setiap langkah, tetapi menggunakan satu antiturunan final mengurangi peluang kehilangan tanda.

### Tanda bahwa metode harus berhenti atau berubah

Untuk $P=\ln x$, turunan tidak pernah menjadi polinom nol. Tabel mungkin tetap menguntungkan jika integral sisa cukup mudah (contoh $\int x^p\ln x\,dx$). Namun tidak ada jaminan proses berhenti hanya karena kita terus mengisi tabel.

Untuk $\int e^{ax}\cos bx\,dx$, dua kali parsial menghasilkan kembali integral yang sama. Ini bukan kegagalan: kita dapat menyelesaikan persamaan linear terhadap integral tersebut. Bagian berikutnya membuktikan metode siklis dengan pengelolaan konstanta yang tepat, kemudian memperkenalkan lebih banyak rumus reduksi.

**Catatan koreksi R6 hlm. 141–150:** tabel DI mengorganisasi identitas, bukan menggantinya. Instruksi "selalu pilih faktor log/invers trig" perlu dibaca sebagai heuristik; turunan $\cos x$ harus $-\sin x$, dan antiturunan $\cos x$ adalah $\sin x$ (contoh tabel hlm. 139 perlu diperiksa). Seluruh hasil harus lolos pemeriksaan turunan.

## Latihan bertahap

Gunakan konstanta integrasi pada antiturunan, bukan integral tentu. Untuk semua soal, nyatakan domain yang tidak otomatis terlihat dari integran.

### A. Identitas dan batas (1–12)

1. Dari aturan hasil kali, turunkan identitas parsial untuk integral tentu.
2. Jelaskan arti $[uv]_a^b$.
3. Hitung $\int (3x-2)e^x\,dx$ dengan parsial.
4. Hitung $\int(x+2)\sin x\,dx$.
5. Hitung $\int_0^1(2x+3)e^x\,dx$.
6. Hitung $\int_0^{\pi/2}(2x+1)\sin x\,dx$.
7. Ambil $u=v=x^2$ dan hitung $\int_1^2u\,dv$ dengan identitas. Mengapa integral yang sama muncul?
8. Jika $U'=u'$ dan $U=u+c$, jelaskan bagaimana pergantian $u$ dengan $U$ mengubah integran $\int u\,dv$ (bukan pergantian antiturunan $v$).
9. Buktikan bahwa mengganti $v$ dengan $v+c$ tidak mengubah hasil integral tentu.
10. Diberi $f\in C^1[0,2]$, $f(0)=1,f(2)=5$, $\int_0^2f(x)dx=4$. Hitung $\int_0^2xf'(x)dx$.
11. Diberi $f\in C^2[0,\pi]$, $f(0)=3,f(\pi)=2$. Hitung $\int_0^\pi(f''(x)+f(x))\sin x\,dx$ dengan dua kali parsial.
12. Mengapa tidak boleh langsung menerapkan formula tentu untuk $\int_{-1}^1\ln|x|\,dx$ tanpa pemeriksaan di nol?

### B. Memilih cara (13–24)

13. Hitung $\int x e^{4x}\,dx$ dengan memilih faktor yang derajatnya turun.
14. Lakukan pilihan terbalik untuk soal 13. Tunjukkan integral sisa.
15. Hitung $\int 6x\cos(3x^2+1)\,dx$ dengan metode paling singkat.
16. Hitung $\int x^3\sin(x^4)\,dx$.
17. Hitung $\int\ln x/x\,dx$ dengan substitusi.
18. Hitung $\int\ln x/x\,dx$ dengan parsial; jelaskan konstanta secara benar.
19. Hitung $\int x^{1/3}\ln x\,dx$ untuk $x\gt 0$.
20. Hitung $\int\sin x\cos x\,dx$ dan sebutkan mengapa parsial tidak diperlukan.
21. Ubah $\int (x^2+1)\ln x\,dx$ menjadi dua integral yang mudah; hitung.
22. Tuliskan hubungan antara $\int x^2e^{-3x^2}dx$ dan $\int e^{-3x^2}dx$.
23. Untuk $\int x^2 e^{x^3}dx$, mengapa pilihan D polinom dalam tabel bukan langkah paling baik?
24. Apakah selalu memilih logaritma sebagai $u$ membuat integral sisa elementer? Beri contoh hubungan yang belum menyelesaikan integral.

### C. Logaritma dan fungsi invers (25–38)

25. Hitung $\int\ln(3x)\,dx$.
26. Hitung $\int \ln(x^2)\,dx$ pada domain realnya.
27. Hitung $\int x^{-2}\ln x\,dx$ pada $x\gt 0$.
28. Hitung $\int (\ln x)^3 dx$ pada $x\gt 0$ dengan parsial beberapa kali.
29. Hitung $\int \ln(\ln x)/x\,dx$ dan tentukan domain.
30. Hitung $\int \ln(9+x^2)\,dx$.
31. Hitung $\int\arcsin(2x)\,dx$ di interior domain.
32. Hitung $\int\arccos(x/3)\,dx$ di interior domain.
33. Hitung $\int\arctan(4x)\,dx$.
34. Dengan arccot berentang $(0,\pi)$, hitung $\int\operatorname{arccot}(2x)\,dx$.
35. Hitung $\int x\arcsin x\,dx$ untuk $-1\lt x\lt 1$.
36. Hitung $\int x^2\arctan x\,dx$.
37. Gunakan formula fungsi invers pada $f(t)=t^3$ untuk menemukan $\int\sqrt[3]y\,dy$ di $y\gt 0$ dan $y\lt 0$.
38. Hitung $\int\arcsin\sqrt{x}\,dx$ untuk $0\lt x\lt 1$ dengan substitusi atau parsial; jelaskan akar positif.

### D. Tabel dan iterasi (39–50)

39. Hitung $\int x^2 e^{3x}\,dx$.
40. Hitung $\int (x^3+1)e^{-x}\,dx$.
41. Hitung $\int x^3 e^{2x}\,dx$.
42. Hitung $\int x^2\sin(2x)\,dx$.
43. Hitung $\int x^3\cos x\,dx$.
44. Hitung $\int (x^2-2x)\sin x\,dx$.
45. Hitung $\int_0^1 x^3e^x\,dx$.
46. Hitung $\int_0^\pi x^2\cos x\,dx$.
47. Hitung $\int_0^{\pi/2}x\sin(2x)\,dx$.
48. Untuk $P=x^4$, $g=e^x$, tuliskan formula setelah dua langkah parsial. Jangan selesaikan integral sisa.
49. Buktikan dengan induksi formula umum parsial berulang setelah $k$ langkah.
50. Tentukan $\int x^3 e^{ax}\,dx$ untuk $a=0$ dan $a\ne0$; jangan menyamakan kedua kasus.

## Solusi latihan

1. Integralkan $uv'=(uv)'-u'v$ pada $[a,b]$; FTC memberi $[uv]_a^b-\int_a^b u'v$.
2. Nilai batas atas dikurangi bawah, $u(b)v(b)-u(a)v(a)$.
3. Pilih $u=3x-2,v=e^x$. Hasil $(3x-5)e^x+C$.
4. $u=x+2,v=-\cos x$. Hasil $-(x+2)\cos x+\sin x+C$.
5. Antiturunan $(2x+1)e^x$. Nilai batas $3e-1$.
6. Suku batas $[-(2x+1)\cos x]_0^{\pi/2}=1$; sisa $2\int_0^{\pi/2}\cos x\,dx=2$. Hasil $3$.
7. Karena $u=v$, $\int u\,dv=[u^2]_1^2-\int u\,dv$. Maka dua kali integral = $16-1=15$, hasil $15/2$. Integran $2x^3$ juga membenarkannya.
8. Integran bertambah $c\,dv$; antiturunan bertambah $cv+C_1$ dan integral tentu bertambah $c[v]_a^b$. Ini berbeda dari memilih konstanta dalam $v$ untuk $dv$ yang tetap.
9. Suku tambahan $[cu]_a^b-\int_a^b cu'\,dx=c[u]_a^b-c[u]_a^b=0$.
10. $[xf(x)]_0^2-\int_0^2f=10-4=6$.
11. Pertama $\int f''\sin=[f'\sin]-\int f'\cos$. Suku batas pertama nol. Kedua $\int f'\cos=[f\cos]+\int f\sin$. Karena itu $\int(f''+f)\sin=-[f\cos]_0^\pi=f(\pi)+f(0)=5$.
12. $\ln|x|$ tidak didefinisikan di nol, sehingga tidak memenuhi hipotesis integral biasa pada selang. Pecah menjadi dua integral tak wajar dan periksa limit. Bab selanjutnya membahas prosedur formal.
13. $v=e^{4x}/4$, sehingga hasil $e^{4x}(x/4-1/16)+C$.
14. $u=e^{4x},v=x^2/2$. Hasil hubungan $\int xe^{4x}dx=x^2e^{4x}/2-2\int x^2e^{4x}dx$. Pangkat naik.
15. Substitusi $t=3x^2+1$, $dt=6x dx$. Hasil $\sin(3x^2+1)+C$.
16. $t=x^4$, $dt=4x^3dx$. Hasil $-\cos(x^4)/4+C$.
17. $t=\ln x$, $dt=dx/x$. Hasil $(\ln x)^2/2+C$ pada $x\gt 0$.
18. Untuk satu titik pangkal $a\gt 0$, $I(x)=\int_a^x(\ln t)/t\,dt$. Parsial dengan $u=v=\ln t$ memberi $I=[(\ln t)^2]_a^x-I$. Maka $I=((\ln x)^2-(\ln a)^2)/2$. Semua antiturunan berbeda hanya konstanta.
19. Pilih $u=\ln x,v=3x^{4/3}/4$, hasil $x^{4/3}[(3/4)\ln x-9/16]+C$.
20. $t=\sin x$, $dt=\cos x\,dx$; hasil $\sin^2x/2+C$. Pola rantai sudah langsung.
21. Pisahkan $\int x^2\ln x$ dan $\int\ln x$. Hasil $(x^3/3+x)\ln x-x^3/9-x+C$ pada $x\gt 0$.
22. Pilih $u=x$, $dv=xe^{-3x^2}dx$, $v=-e^{-3x^2}/6$. Hubungan $-xe^{-3x^2}/6+(1/6)\int e^{-3x^2}dx$.
23. Substitusi $t=x^3$ menghasilkan $e^{x^3}/3+C$, sedangkan $dv=e^{x^3}dx$ tidak memiliki antiturunan elementer yang langsung diketahui.
24. Tidak. $\int\ln\ln x\,dx=x\ln\ln x-\int dx/\ln x$ pada $x\gt 1$. Integral sisa tetap belum terselesaikan.
25. $x\ln(3x)-x+C$ pada $x\gt 0$, sebab turunan log komposisi tetap $1/x$.
26. $2x\ln|x|-2x+C$ pada $x\ne0$. Konstanta terpisah pada dua komponen.
27. $v=-1/x$, sehingga $-(\ln x+1)/x+C$.
28. Parsial pertama memberi $x(\ln x)^3-3\int(\ln x)^2dx$. Pakai hasil bab: $x[(\ln x)^3-3(\ln x)^2+6\ln x-6]+C$.
29. $t=\ln x$ sehingga $t\gt 0$. Hasil $(\ln x)\ln(\ln x)-\ln x+C$ pada $x\gt 1$.
30. Parsial: $x\ln(9+x^2)-\int2x^2/(9+x^2)\,dx$. Sisa $2-18/(9+x^2)$. Hasil $x\ln(9+x^2)-2x+6\arctan(x/3)+C$.
31. $u=\arcsin(2x),v=x$. Sisa $2x/\sqrt{1-4x^2}$. Hasil $x\arcsin(2x)+\sqrt{1-4x^2}/2+C$ pada $|x|\lt 1/2$.
32. Substitusi $t=x/3$ atau parsial: $x\arccos(x/3)-\sqrt{9-x^2}+C$ pada $|x|\lt 3$.
33. Parsial memberi $x\arctan(4x)-\int 4x/(1+16x^2)\,dx$. Hasil $x\arctan(4x)-\ln(1+16x^2)/8+C$.
34. Karena turunan $\operatorname{arccot}(2x)=-2/(1+4x^2)$, hasil $x\operatorname{arccot}(2x)+\ln(1+4x^2)/4+C$.
35. Parsial menghasilkan $(x^2/2)\arcsin x-\frac12\int x^2/\sqrt{1-x^2}\,dx$. Pecah $x^2=1-(1-x^2)$. Untuk $\int\sqrt{1-x^2}\,dx$, substitusi $x=\sin\theta$ pada cabang principal memberi $\frac12(x\sqrt{1-x^2}+\arcsin x)$. Hasil akhir $(x^2/2-1/4)\arcsin x+x\sqrt{1-x^2}/4+C$.
36. Sisa parsial $-\frac13\int x^3/(1+x^2)dx$. Karena $x^3/(1+x^2)=x-x/(1+x^2)$, hasil $x^3\arctan x/3-x^2/6+\ln(1+x^2)/6+C$.
37. $F(t)=t^4/4$, $f^{-1}(y)=\sqrt[3]y$. Formula memberi $y\sqrt[3]y-(\sqrt[3]y)^4/4=3(\sqrt[3]y)^4/4+C$. Berlaku pada masing-masing komponen; bentuk bahkan memiliki turunan nol di $y=0$, jadi antiturunan dapat diteruskan dengan konstanta yang sama.
38. $t=\sqrt{x}\gt 0$, $dx=2t dt$. Integral $2\int t\arcsin t\,dt$. Gunakan solusi 35: $(t^2-1/2)\arcsin t+(t/2)\sqrt{1-t^2}$. Substitusi kembali memberi $(x-1/2)\arcsin\sqrt{x}+\sqrt{x(1-x)}/2+C$. Akar nonnegatif sesuai $0\lt x\lt 1$.
39. $e^{3x}(x^2/3-2x/9+2/27)+C$.
40. $-e^{-x}(x^3+3x^2+6x+7)+C$. Turunan polinom di dalam kurung adalah $3x^2+6x+6$; selisih polinom dan turunannya $x^3+1$.
41. $e^{2x}(x^3/2-3x^2/4+3x/4-3/8)+C$.
42. Antiturunan berturut $-\cos(2x)/2,-\sin(2x)/4,\cos(2x)/8$. Hasil $-x^2\cos(2x)/2+x\sin(2x)/2+\cos(2x)/4+C$.
43. Antiturunan cosinus berurutan $\sin x,-\cos x,-\sin x,\cos x$. Hasil $x^3\sin x+3x^2\cos x-6x\sin x-6\cos x+C$.
44. D berturut-turut $x^2-2x,2x-2,2$. I terkait $-\cos x,-\sin x,\cos x$. Hasil $(-x^2+2x+2)\cos x+(2x-2)\sin x+C$.
45. Primitif $e^x(x^3-3x^2+6x-6)$. Nilai batas $-2e-(-6)=6-2e$.
46. Primitif $x^2\sin x+2x\cos x-2\sin x$. Nilai batas $-2\pi$.
47. Primitif $-x\cos(2x)/2+\sin(2x)/4$. Nilai batas $\pi/4$.
48. $x^4e^x-4x^3e^x+12\int x^2e^x dx$. Sisa belum nol.
49. Basis $k=1$ adalah identitas parsial. Andaikan formula benar pada $k$. Terapkan parsial pada $\int P^{(k)}G_k dx$ dengan $dv=G_kdx$, $v=G_{k+1}$. Tambahkan suku batas $(-1)^kP^{(k)}G_{k+1}$ dan sisa bertanda $(-1)^{k+1}$. Maka formula benar pada $k+1$.
50. Jika $a=0$, $x^4/4+C$. Jika $a\ne0$, $e^{ax}(x^3/a-3x^2/a^2+6x/a^3-6/a^4)+C$.

## Evaluasi mandiri

1. Buktikan identitas parsial tertentu dari FTC dan jelaskan makna konstanta pada antiturunan.
2. Hitung $\int_0^2(4x-3)e^{2x}dx$. Verifikasi antiturunan sebelum memasukkan batas.
3. Pilih metode untuk $\int x^3\cos(2x^4+1)\,dx$, lalu hitung. Jelaskan mengapa tidak memakai tabel DI.
4. Hitung $\int x^2(\ln x)^2dx$ pada $x\gt 0$ dengan dua kali parsial; cek koefisien.
5. Hitung $\int\ln(x+\sqrt{x^2+1})\,dx$ pada seluruh real, dan periksa bahwa argumen log selalu positif.
6. Hitung $\int x\arccos x\,dx$ untuk $-1\lt x\lt 1$. Hubungkan dengan antiturunan $x\arcsin x$ tanpa menyalin pola tanda.
7. Gunakan aturan umum invers untuk $\int\ln y\,dy$ dengan $f(t)=e^t$, dan jelaskan domain inversnya.
8. Hitung $\int(3x^2+x+2)e^{-x}dx$ memakai tabel.
9. Hitung $\int_0^\pi x^2\sin x\,dx$ dengan batas tentu.
10. Diberikan $f\in C^2[0,1]$ dengan $f(0)=1,f(1)=3,f'(1)=5$, tentukan $\int_0^1x f''(x)\,dx$. Apakah nilai $f'(0)$ dibutuhkan?

## Solusi evaluasi

1. $(uv)'=u'v+uv'$, sehingga $\int_a^b uv'=[uv]_a^b-\int_a^b u'v$. Antiturunan dapat dipilih dari kelas fungsi yang berbeda konstanta; setelah memilih satu antiturunan sisa, tulis $+C$. Bila domain terpisah, konstanta bebas per selang terhubung.
2. $u=4x-3,v=e^{2x}/2$. Primitif $e^{2x}(2x-5/2)$; turunannya $e^{2x}(4x-5+2)=e^{2x}(4x-3)$. Nilai batas $(3/2)e^4+5/2$.
3. $t=2x^4+1$, $dt=8x^3dx$. Hasil $\sin(2x^4+1)/8+C$. Tabel memerlukan antiturunan $\cos(2x^4+1)$ yang tidak langsung diketahui, sedangkan aturan rantai sudah sesuai.
4. Pilih $u=(\ln x)^2,v=x^3/3$. Sisa $(2/3)\int x^2\ln xdx$. Rumus bab memberi antiturunan $x^3[(\ln x)^2/3-2\ln x/9+2/27]+C$. Turunkan: koefisien log linear $-2/3+2/3=0$ dan koefisien konstan $2/9-2/9=0$, tinggal $x^2(\ln x)^2$.
5. Karena $\sqrt{x^2+1}\gt |x|$, argumen log positif. Turunan $u=\ln(x+\sqrt{x^2+1})$ ialah $1/\sqrt{x^2+1}$. Pilih $v=x$; integral sisa $\int x/\sqrt{x^2+1}dx=\sqrt{x^2+1}$. Hasil $x\ln(x+\sqrt{x^2+1})-\sqrt{x^2+1}+C$.
6. $\arccos x=\pi/2-\arcsin x$. Maka integral $\pi x^2/4-[(x^2/2-1/4)\arcsin x+x\sqrt{1-x^2}/4]+C$. Ini setara dengan $(x^2/2-1/4)\arccos x-x\sqrt{1-x^2}/4+C'$ karena beda keduanya hanya konstanta.
7. Invers $f^{-1}(y)=\ln y$, $y\gt 0$, dan $F(t)=e^t$. Formula menghasilkan $y\ln y-e^{\ln y}=y\ln y-y+C$.
8. D: $3x^2+x+2,6x+1,6$. I: $-e^{-x},e^{-x},-e^{-x}$. Hasil $-e^{-x}(3x^2+7x+9)+C$. Turunan memberi $e^{-x}[(3x^2+7x+9)-(6x+7)]$.
9. Primitif $-x^2\cos x+2x\sin x+2\cos x$, sehingga nilai batas $\pi^2-2-2=\pi^2-4$.
10. $\int_0^1xf''=[xf']_0^1-\int_0^1f'=5-(3-1)=3$. Nilai $f'(0)$ tidak dibutuhkan karena dikalikan nol; $C^2$ memastikan nilainya ada dan berhingga.

## Ringkasan dan audit belajar

Integrasi parsial adalah identitas, tetapi pilihan faktor adalah strategi. Kita memakai aturan hasil kali dan FTC, lalu mencari perubahan bentuk yang menyederhanakan integral. Fungsi tunggal dapat diperlakukan sebagai hasil kali dengan satu. Untuk polinom kali eksponensial atau trigonometri, turunan polinom mencapai nol sehingga tabel menjadi jumlah hingga yang tepat.

Konstanta, batas integral, interval domain, dan cabang invers bukan detail kosmetik. Kesalahan pada salah satunya dapat mengubah makna jawaban sekalipun prosedurnya tampak benar.

R4 hlm. 382–388 memuat juga integral siklis eksponensial-trigonometri, pangkat trigonometrik, fungsi secan kubik, serta rumus reduksi; R3 hlm. 228–234 juga memuat siklus $\cos^2$, integral akar lingkaran, substitusi dan pecahan parsial. Bagian ini telah memakai metode dasar dan contoh terkait, tanpa mengklaim seluruh keluarga integral lanjut selesai. Pembahasan siklis dan reduksi menyusul pada CII03, sedangkan substitusi khusus dan pecahan parsial pada bab tersendiri.
