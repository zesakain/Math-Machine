# Bab 6.1 B — Diferensiasi implisit, turunan kedua dan cabang reguler

Pada bagian A kita mempelajari fungsi invers, kontinuitasnya dan syarat memperoleh turunan. Sekarang kita memanfaatkan gagasan itu untuk membaca persamaan seperti lingkaran, yang tidak langsung memberikan satu rumus keluaran untuk setiap masukan.

Ada dua masalah yang harus dipisahkan.

1. **Keberadaan:** apakah relasi menentukan sebuah fungsi pada interval tertentu? Apakah fungsi itu diferensiabel?
2. **Perhitungan:** bila fungsi diferensiabel yang memenuhi relasi sudah ada, berapakah turunannya?

Kita tidak boleh memakai hasil perhitungan untuk diam-diam menganggap keberadaan telah dibuktikan.

## 6.1 B.1 — Relasi, cabang dan makna implisit

Kata *implisit* berasal dari Latin *implicitus*, yang berarti terlipat atau terjalin di dalam. Kebalikan istilahnya ialah *eksplisit* (Latin *explicitus*, dibentangkan). Persamaan eksplisit $y=x^2-1$ langsung memberikan $y$ dari $x$. Persamaan implisit 

```math
x^2+y^2=25
```

hanya menyatakan hubungan yang harus dipenuhi koordinat.

Untuk $|x|\lt 5$, ada dua nilai $y$ yang mungkin. Jadi, persamaan itu **bukan** grafik sebuah fungsi tunggal bila kita mempertahankan seluruh lingkaran.

Namun kita dapat membuat dua fungsi:

```math
f_+(x)=\sqrt{25-x^2},\qquad
f_-(x)=-\sqrt{25-x^2}.
```

Keduanya memiliki domain tertutup $[-5,5]$, tetapi diferensiabel dengan turunan real hingga pada interval terbuka $(-5,5)$.

Kata *cabang* (*branch*) ialah gambaran sebuah bagian kurva yang dapat dipilih tanpa harus memilih seluruh relasi. Bagi matematika, cabang fungsi harus mempunyai tepat satu keluaran bagi setiap masukan dalam domain yang ditentukan.

Di dalam interval $(-5,5)$, fungsi kontinu yang memenuhi $y^2=25-x^2$ tidak dapat berganti tanda. Alasannya nilai kanan positif, sehingga $y$ tidak nol. Jika tanda berubah, teorema nilai antara memaksa $y=0$ di suatu titik. Itu kontradiksi.

Dengan demikian, bila kita menuntut sebuah fungsi kontinu pada interval penuh, tepat ada dua cabang tersebut. Ini lebih kuat daripada sekadar menyebut rumus dengan tanda $\pm$.

## 6.1 B.2 — Menurunkan relasi sesudah memilih cabang

Ambil salah satu cabang diferensiabel $y=f(x)$ yang memenuhi lingkaran tadi. Maka identitas

```math
x^2+[f(x)]^2=25
```

berlaku untuk semua $x$ pada interval. Diferensiasikan kedua sisi.

1. Turunan $x^2$ adalah $2x$.
2. Turunan $[f(x)]^2$ adalah $2f(x)f'(x)$, berdasarkan aturan rantai.
3. Turunan konstanta $25$ adalah nol.

Maka

```math
2x+2f(x)f'(x)=0.
```

Pada titik yang memiliki $f(x)\ne0$, pembagian sah:

```math
f'(x)=-\frac{x}{f(x)}.
```

Dalam penulisan Leibniz, rumus itu sering ditulis sebagai $dy/dx=-x/y$. Ingat bahwa $y$ di sini singkatan dari $f(x)$, bukan variabel bebas saat diferensiasi terhadap $x$.

**Periksa dengan rumus eksplisit.** Untuk cabang atas,

```math
f_+'(x)=-\frac{x}{\sqrt{25-x^2}}=-\frac{x}{f_+(x)}.
```

Untuk cabang bawah,

```math
f_-'(x)=\frac{x}{\sqrt{25-x^2}}=-\frac{x}{f_-(x)}.
```

Rumus implisit sama tetapi nilainya berbeda antara cabang. Pada $x=3$, dua titik lingkaran adalah $(3,4)$ dan $(3,-4)$. Kemiringan di titik atas $-3/4$, titik bawah $3/4$.

Di titik $(5,0)$, pembagian tidak sah. Bahkan, andaikan terdapat fungsi diferensiabel $f$ pada sebuah lingkungan $5$, dengan $f(5)=0$ yang memenuhi lingkaran. Diferensiasi identitas akan memberi $10+0\cdot f'(5)=0$, kontradiksi. Pada lingkaran, titik ini mempunyai arah tangen vertikal. Cabang dapat dipandang sebagai $x$ fungsi dari $y$ di sana, bukan sebagai $y$ fungsi diferensiabel terhadap $x$ pada lingkungan titik itu.

## 6.1 B.3 — Keberadaan fungsi melalui invers

Perhatikan relasi

```math
y^5+2y+x=0.
```

Kita tidak mencoba menuliskan $y$ dengan radikal. Definisikan

```math
G(t)=-t^5-2t.
```

Relasi setara dengan $x=G(y)$. Fungsi $G$ kontinu di seluruh real.

Untuk $u\lt v$, selisih $v^5-u^5$ positif karena pangkat ganjil naik ketat. Juga $2(v-u)\gt 0$. Maka $G(v)\lt G(u)$. Jadi $G$ turun ketat dan injektif.

Saat $t\to+\infty$, $G(t)\to-\infty$; saat $t\to-\infty$, $G(t)\to+\infty$. Teorema nilai antara menunjukkan citra $G$ seluruh real. Karena itu invers $f=G^{-1}$ tersedia pada seluruh real.

Turunan $G'(t)=-5t^4-2$ tidak pernah nol. Teorema turunan invers memberi

```math
f'(x)=\frac{1}{G'(f(x))}
=-\frac1{5[f(x)]^4+2}.
```

Sekarang kita boleh melakukan diferensiasi implisit secara aman: diferensiabilitas telah dibuktikan.

```math
5[f(x)]^4 f'(x)+2f'(x)+1=0.
```

Menyelesaikan untuk $f'(x)$ memberi rumus yang sama.

Di $x=-3$, relasi menghasilkan $f(-3)=1$. Maka $f'(-3)=-1/7$. Kita menghitungnya tanpa menemukan bentuk eksplisit invers.

### Relasi tidak selalu mempunyai satu cabang global

Misalkan

```math
y^3-4y=x.
```

Definisikan $H(t)=t^3-4t$, dengan $H'(t)=3t^2-4$. Titik stasioner adalah $\pm 2/\sqrt3$.

Untuk menganalisis cabang secara ketat di bab ini, kita dapat membuktikan monoton pada masing-masing interval secara aljabar. Metode tanda turunan sebagai teorema datang pada CI07. Untuk $u\lt v$,

```math
H(v)-H(u)=(v-u)(u^2+uv+v^2-4).
```

Jika $u,v\ge2/\sqrt3$ dan berbeda, maka $u^2+uv+v^2\gt 4$, sehingga $H$ naik ketat. Hal yang sama berlaku untuk $u,v\le-2/\sqrt3$, karena kuadrat dan hasil kali keduanya mempunyai batas bawah yang sesuai. Jika $u,v\in[-2/\sqrt3,2/\sqrt3]$ dan berbeda, maka jumlah itu kurang dari $4$; jadi $H$ turun ketat di interval tengah.

Tetapkan $r=2/\sqrt3$ dan $M=16/(3\sqrt3)$. Dengan substitusi, $H(-r)=M$ dan $H(r)=-M$.

- Cabang kiri: $t\in(-\infty,-r)$, citra $(-\infty,M)$.
- Cabang tengah: $t\in(-r,r)$, citra $(-M,M)$.
- Cabang kanan: $t\in(r,\infty)$, citra $(-M,\infty)$.

Di setiap interval terbuka itu $H'$ tidak nol. Semua invers cabang diferensiabel. Pada $x\in(-M,M)$, ada tiga nilai $y$ yang berbeda. Di $x=0$, misalnya, tiga solusi adalah $-2,0,2$.

Untuk setiap cabang, rumus turunannya sama dalam notasi implisit:

```math
y'=\frac1{3y^2-4}.
```

Pada nilai $y=\pm r$, penyebut nol, sehingga rumus tidak memberikan turunan hingga. Identitas diferensial $(3y^2-4)y'=1$ justru menolak keberadaan turunan hingga pada titik kritis tersebut untuk masing-masing cabang yang mencapainya.

Tidak semua persamaan mempunyai solusi real. Contohnya $x^2+y^2=-9$. Kedua kuadrat tidak negatif, sehingga tidak ada pasangan real, apalagi fungsi untuk didiferensiasikan.

## 6.1 B.4 — Relasi polinomial dua variabel

Misalkan relasi

```math
P(x,y)=0
```

dengan $P$ polinomial dua variabel. Andaikan sudah diketahui cabang $y=f(x)$ yang diferensiabel dan memenuhi identitas ini pada interval.

Untuk menghitung turunannya, kita dapat membedakan secara formal dua arah perubahan:

- $P_x(x,y)$: turunkan polinomial terhadap $x$ sementara $y$ dianggap tetap.
- $P_y(x,y)$: turunkan polinomial terhadap $y$ sementara $x$ dianggap tetap.

Kedua simbol ini disebut koefisien turunan parsial. *Parsial* dari Latin *pars*, bagian; artinya kita melihat kontribusi satu variabel saja. Teori multi-variabel yang lengkap belum diperlukan. Pada monomial $x^m y^n$, aturan hasil kali dan rantai biasa membuktikan

```math
\frac d{dx}\left(x^m[f(x)]^n\right)
=mx^{m-1}[f(x)]^n+x^mn[f(x)]^{n-1}f'(x),
```

dengan suku dari pangkat nol dipahami sebagai nol. Menjumlahkan identitas monomial membuktikan

```math
P_x(x,f(x))+P_y(x,f(x))f'(x)=0.
```

Jika $P_y$ tidak nol di titik yang hendak dianalisis, kita boleh menulis

```math
f'(x)=-\frac{P_x(x,f(x))}{P_y(x,f(x))}.
```

**Batas epistemologis.** Rumus ini adalah konsekuensi dari asumsi cabang diferensiabel. Ia bukan bukti lengkap teorema fungsi implisit. Untuk relasi polinomial, syarat $P_y\ne0$ memang bagian dari teorema yang lebih umum tentang keberadaan cabang lokal, tetapi pembuktiannya menuntut materi analisis tambahan. Di sini kita buktikan keberadaan melalui invers atau formula eksplisit ketika memungkinkan; dalam latihan relasi umum, kita menyatakan asumsi cabang secara terang.

### Contoh tangen pada kurva

Andaikan cabang diferensiabel melalui $(1,2)$ memenuhi

```math
x^2+xy+y^3=11.
```

Periksa titik: $1+2+8=11$.

Diferensiasikan identitas:

```math
2x+y+xy'+3y^2y'=0.
```

Kumpulkan suku yang memuat $y'$.

```math
(x+3y^2)y'=-(2x+y).
```

Di titik $(1,2)$, koefisien $x+3y^2=13$ tidak nol. Maka $y'=-4/13$. Persamaan tangen pada cabang yang diasumsikan ialah

```math
y-2=-\frac4{13}(x-1).
```

Contoh ini menghitung kemiringan dengan aturan rantai dan hasil kali. Ia tidak menyatakan seluruh kurva adalah satu fungsi.

### Titik singular dan kekurangan rumus

Kata *singular* berasal dari Latin *singularis*, bersifat sendiri atau khusus. Dalam konteks ini, kita menyebut titik relasi polinomial singular bila kedua koefisien $P_x$ dan $P_y$ nol.

Relasi $y^2-x^2=0$ mempunyai titik singular $(0,0)$. Tetapi ia memuat dua cabang halus $y=x$ dan $y=-x$, yang mempunyai turunan berbeda di nol.

Sebaliknya, relasi $y^2=x^3$ juga singular di nol, dengan dua cabang $y=\pm x^{3/2}$ pada $x\ge0$; keduanya memiliki turunan kanan nol di nol, tidak memiliki lingkungan domain dua sisi di sana. Pada $y^2+x^2=0$, satu-satunya solusi real adalah titik asal, tanpa interval cabang.

Dari persamaan diferensial $0+0\cdot y'=0$ kita tidak dapat menemukan nilai turunan atau menyimpulkan ada atau tidaknya cabang. Kita harus memeriksa relasi aslinya.

Jika $P_y=0$ dan $P_x\ne0$, identitas diferensial langsung menolak turunan hingga $y'$ pada cabang diferensiabel. Jika keduanya nol, identitas tidak menentukan apa-apa. Kedua situasi berbeda.

## 6.1 B.5 — Turunan kedua fungsi invers

Andaikan $f$ dua kali diferensiabel pada interval terbuka, injektif, dan $f'(u)\ne0$ di setiap titik pada interval. Misalkan $g=f^{-1}$ pada citra interval.

Dari teorema invers,

```math
g'(x)=\frac1{f'(g(x))}.
```

Gunakan aturan rantai dan resiprokal. Karena penyebut tidak nol, berlaku

```math
g''(x)=-\frac{f''(g(x))g'(x)}{[f'(g(x))]^2}.
```

Substitusi kembali rumus $g'$:

```math
\boxed{g''(x)=-\frac{f''(g(x))}{[f'(g(x))]^3}}.
```

Letak evaluasi penting. Turunan kedua fungsi asal dinilai pada $g(x)$, bukan pada masukan $x$ fungsi invers.

**Contoh.** Ambil $f(t)=t^3+t$, injektif dan surjektif seperti pembuktian monoton sebelumnya. $f'(t)=3t^2+1$ selalu positif dan $f''(t)=6t$. Karena $f(1)=2$, maka $g(2)=1$.

```math
g'(2)=\frac1{4},\qquad
g''(2)=-\frac6{4^3}=-\frac3{32}.
```

Kita tidak perlu mengetahui formula eksplisit $g$ untuk memperoleh kedua nilai ini.

### Turunan ketiga dan induksi keteraturan

Andaikan $f$ tiga kali diferensiabel dengan kondisi nonnol yang sama. Diferensiasikan rumus turunan kedua:

```math
g'''(x)=
\frac{3[f''(g(x))]^2-f'''(g(x))f'(g(x))}
{[f'(g(x))]^5}.
```

Langkahnya: turunan pembilang $-f''(g(x))$ adalah $-f'''(g(x))g'(x)$; turunan faktor $[f'(g(x))]^{-3}$ adalah $-3[f'(g(x))]^{-4}f''(g(x))g'(x)$. Setelah menjumlahkan dua kontribusi dan mengganti $g'=1/f'(g)$, rumus di atas diperoleh.

Jika $f$ memiliki turunan hingga tingkat $k$ pada interval dan $f'$ tidak nol, maka $g$ juga memiliki turunan hingga tingkat $k$. Bukti induksi: kasus $k=1$ adalah teorema turunan invers. Pada tahap berikutnya, setiap rumus tingkat sebelumnya merupakan jumlah dan hasil kali komposisi turunan-turunan $f$ dengan $g$, serta pangkat negatif dari $f'\circ g$. Semua faktor dapat diturunkan satu kali lagi menurut aturan rantai dan hasil kali selama turunan $f$ berikutnya tersedia dan penyebut tidak nol.

Jika turunan $f$ sampai tingkat $k$ juga kontinu, maka hasil yang sama untuk kontinuitas turunan $g$ mengikuti hukum kontinuitas, komposisi dan resiprokal. Ini adalah pernyataan yang lebih kuat: adanya turunan tidak otomatis memberi kontinuitas turunan.

Sebagai pemeriksaan, $f(t)=t^2$ pada $(0,\infty)$ punya invers $g(x)=\sqrt x$. Rumus kedua menghasilkan

```math
g''(x)=-\frac2{(2\sqrt x)^3}=-\frac1{4x^{3/2}}.
```

Rumus ketiga memberi $3/(8x^{5/2})$. Kedua hasil cocok dengan perhitungan pangkat rasional.

## 6.1 B.6 — Diferensiasi implisit tingkat kedua

Kembali ke lingkaran $x^2+y^2=25$ pada cabang diferensiabel di $(-5,5)$. Dari bagian awal,

```math
2x+2yy'=0.
```

Cabang sebenarnya dua kali diferensiabel karena rumus akar pada interval interior. Maka kita boleh menurunkan sekali lagi. Aturan hasil kali pada $yy'$ menghasilkan dua suku:

```math
2+2(y')^2+2yy''=0.
```

Susun ulang, untuk $y\ne0$:

```math
y''=-\frac{1+(y')^2}{y}.
```

Karena $y'=-x/y$, maka

```math
\begin{aligned}
y''&=-\frac{1+x^2/y^2}{y}\\
&=-\frac{y^2+x^2}{y^3}\\
&=-\frac{25}{y^3}.
\end{aligned}
```

Pada $(3,4)$, $y''=-25/64$; pada $(3,-4)$, $y''=25/64$. Ini memberi perbedaan bentuk kelengkungan atas dan bawah; pembacaan teorema konveksitas akan datang pada CI07.

### Contoh kubik

Relasi $x^3+y^3=16$ menentukan satu fungsi $y=\sqrt[3]{16-x^3}$ pada seluruh real. Fungsi dapat didiferensiasikan dua kali di tempat $y\ne0$.

Turunan pertama:

```math
3x^2+3y^2y'=0
\quad\Longrightarrow\quad y'=-\frac{x^2}{y^2}.
```

Turunan kedua dari identitas pertama:

```math
6x+6y(y')^2+3y^2y''=0.
```

Maka

```math
y''=-\frac{2x+2y(y')^2}{y^2}
=-\frac{2x(x^3+y^3)}{y^5}
=-\frac{32x}{y^5}.
```

Di $(2,2)$, yang memenuhi relasi, $y'=-1$, $y''=-2$.

Di titik $y=0$ dengan $x=\sqrt[3]{16}$, rumus tidak berlaku. Asumsi turunan hingga akan bertentangan dengan $3x^2+3y^2y'=0$; memang cabang tidak diferensiabel secara hingga di situ.

### Rumus umum untuk polinomial

Andaikan cabang $y=f(x)$ dua kali diferensiabel, dan $P_y\ne0$ di titik. Diferensiasikan $P_x+P_y y'=0$ sepanjang cabang. Untuk polinomial, diferensiasi formal monomial memastikan $P_{xy}=P_{yx}$.

```math
P_{xx}+2P_{xy}y'+P_{yy}(y')^2+P_y y''=0.
```

Jadi

```math
y''=-\frac{P_{xx}+2P_{xy}y'+P_{yy}(y')^2}{P_y}.
```

Semua koefisien dievaluasi pada pasangan $(x,y)$ di cabang tersebut. Jangan menganggap $y$ tetap ketika menurunkan seluruh identitas; ia hanya dianggap tetap dalam definisi koefisien parsial.

### Peta kasus

| Situasi | Langkah sah |
|---|---|
| Persamaan eksplisit atau invers cabang yang diketahui reguler | Buktikan domain, diferensiabilitas, lalu gunakan relasi |
| Relasi umum dengan cabang diferensiabel sebagai asumsi | Hitung $y'$ bila $P_y\ne0$ |
| $P_y=0$ dan $P_x\ne0$ | Turunan hingga dalam arah $y=f(x)$ tidak mungkin |
| $P_y=P_x=0$ | Periksa sendiri kemungkinan cabang; rumus tidak memutuskan |
| Turunan kedua diperlukan | Pastikan dua kali diferensiabel dan gunakan hasil kali/rantai |

## Latihan bertingkat

### A — Memilih cabang dan relasi

1. Jelaskan mengapa $x^2+y^2=49$ bukan grafik fungsi tunggal; nyatakan dua cabang kontinu pada $(-7,7)$.
2. Pada relasi $y^2=9-x^2$, mungkinkah cabang kontinu berganti dari positif ke negatif di dalam $(-3,3)$?
3. Apakah relasi $x^2+2y^2=-1$ mempunyai fungsi implisit real?
4. Buktikan relasi $y^3+4y+x=0$ menentukan satu fungsi diferensiabel pada seluruh real melalui invers.
5. Untuk relasi soal 4, hitung $f'(5)$, karena $f(5)=-1$.
6. Relasi $y^3-3y=x$. Buktikan pembatasan $y$ ke masing-masing interval $(-\infty,-1)$, $(-1,1)$, $(1,\infty)$ menghasilkan tiga invers cabang dan tuliskan citra intervalnya.
7. Untuk relasi soal 6, temukan semua $y$ saat $x=0$ dan turunan tiap cabang.
8. Pada relasi $y^2=x^2$, buat dua cabang diferensiabel di nol dan tentukan turunannya.
9. Pada relasi $x^2+y^2=0$, jelaskan mengapa identitas diferensial di nol tidak menjamin cabang.
10. Beri contoh relasi yang cabangnya dapat dipandang sebagai $x$ fungsi $y$, tetapi bukan sebagai $y$ fungsi dua sisi diferensiabel di titik itu.

### B — Perhitungan turunan pertama

Di relasi umum yang tidak secara eksplisit menentukan cabang, **andaikan** ada cabang diferensiabel melalui titik yang dimaksud. Jangan mengklaim keberadaan hanya dari perhitungan.

11. Untuk $x^2+y^2=100$, hitung gradien pada $(6,8)$.
12. Untuk $x^2+y^2=100$, hitung gradien pada $(6,-8)$.
13. Tentukan tangen dan normal pada $(3,2)$ untuk relasi $x^2+2y^2=17$.
14. Untuk $y^3+2y=3x$, turunkan $y'$ dan hitung pada $(1,1)$.
15. Untuk $x^3+y^3=9$, tentukan gradien pada $(1,2)$.
16. Untuk $xy+y^2=6$, hitung gradien pada $(1,2)$.
17. Untuk $x^2y+y^3=10$, tentukan gradien pada $(1,2)$.
18. Hitung tangen relasi $2x^3+x^2y+xy^2+y^3=7$ di $(1,1)$.
19. Untuk $y^4+xy=18$, temukan gradien pada $(1,2)$.
20. Pada relasi $x^2+y^2=16$, tunjukkan bahwa turunan hingga $y'$ di $(4,0)$ bertentangan dengan identitas diferensial.

### C — Invers tingkat tinggi

21. Misalkan $g$ invers $f(t)=t^3+2t$. Hitung $g'(3)$ dan $g''(3)$.
22. Untuk invers pada soal 21, hitung $g'''(3)$.
23. Gunakan rumus turunan kedua invers untuk membuktikan $(\sqrt[3]x)''=-2/(9x^{5/3})$ ketika $x\ne0$.
24. Untuk $f(t)=(t+1)^2$ pada $t\gt -1$, hitung kedua turunan invers pada $x=4$.
25. Andaikan $f$ tiga kali diferensiabel, $f(2)=7$, $f'(2)=3$, $f''(2)=4$, $f'''(2)=5$ dan mempunyai invers reguler. Hitung $g'(7),g''(7),g'''(7)$.
26. Jelaskan mengapa $f(t)=t^3$ tidak memenuhi asumsi turunan invers di nol.
27. Fungsi $f$ dua kali diferensiabel, naik ketat, dan $f'(t)\gt 0$. Jika $f''(t)\gt 0$ di setiap titik, tentukan tanda $g''$.
28. Buktikan bila invers injektif memiliki turunan taknol pada suatu lingkungan citra dan kontinu, fungsi asal memiliki turunan di titik terkait. Gunakan teorema invers terhadap fungsi invers.

### D — Turunan kedua implisit dan batas

29. Turunkan $y''$ untuk $x^2+y^2=36$ pada cabang reguler.
30. Hitung $y'$ dan $y''$ pada $(\sqrt{27},3)$ dalam soal 29.
31. Untuk relasi $x^3+y^3=35$, hitung $y'$ dan $y''$ pada $(3,2)$.
32. Untuk $y^3+2y+x=0$, temukan $y''$ dalam bentuk $y$.
33. Pada soal 32, hitung kedua turunan saat $(x,y)=(-3,1)$.
34. Jika $xy=12$ dan $x\ne0$, hitung $y'$ dan $y''$ secara implisit. Periksa dengan rumus eksplisit.
35. Untuk $x^2+3y^2=13$, hitung $y''$ pada $(1,2)$.
36. Beri contoh dua cabang pada titik singular yang memiliki turunan berbeda; jelaskan mengapa rumus rasio tidak boleh dipakai.
37. Relasi $y^2=x^3$. Cari turunan kanan cabang atas di nol dari definisi; apakah cabang mempunyai turunan biasa dua sisi?
38. Untuk $x^2+y^2=1$ pada titik $(0,1)$, verifikasi rumus umum $P_{xx},P_{xy},P_{yy}$ untuk $y''$.
39. Andaikan $f$ dua kali diferensiabel dan $f(f(x))=x$ pada suatu interval yang dipetakan ke dirinya sendiri. Turunkan dua persamaan yang mengikat $f',f''$.
40. Dari soal 39, buktikan apabila $f(a)=a$, maka $[f'(a)]^2=1$. Apa yang dapat disimpulkan tentang $f''(a)$ jika $f'(a)=1$ atau $-1$?

## Solusi latihan

### A

**1.** Per masukan interior terdapat dua nilai $\pm\sqrt{49-x^2}$. Keduanya kontinu dan diferensiabel di interior, tetapi seluruh relasi memiliki lebih dari satu keluaran.

**2.** Tidak. $9-x^2\gt 0$ di interior, sehingga $y$ tidak pernah nol. IVT melarang perubahan tanda tanpa nol.

**3.** Tidak. Kedua suku kiri tidak negatif.

**4.** Definisikan $G(t)=-t^3-4t$. Ia kontinu, turun ketat berdasarkan selisih kubik dan suku linear, dan tak terbatas di kedua arah yang berlawanan. Jadi bijektif dari real ke real. $G'(t)=-3t^2-4$ selalu tidak nol; inversnya diferensiabel dan memenuhi relasi.

**5.** Rumus invers atau diferensiasi implisit memberi $f'(x)=-1/(3f(x)^2+4)$. Pada $x=5,f=-1$, hasil $-1/7$.

**6.** Selisih $(v-u)(u^2+uv+v^2-3)$ untuk $u\lt v$. Di dua interval luar, faktor kedua positif; interval tengah negatif. Maka fungsi $H(t)=t^3-3t$ naik, turun, naik pada masing-masing interval. Karena $H(-1)=2,H(1)=-2$ dan limit di tak hingga diketahui, citra berturut-turut $(-\infty,2)$, $(-2,2)$, $(-2,\infty)$.

**7.** Faktorisasi $y(y^2-3)=0$ memberi $y=-\sqrt3,0,\sqrt3$. Rumus $y'=1/(3y^2-3)$ memberi $1/6,-1/3,1/6$.

**8.** $y=x$ dan $y=-x$ masing-masing memenuhi relasi; turunan di nol adalah $1$ dan $-1$.

**9.** Hanya $(0,0)$ yang memenuhi relasi. Jadi tidak ada fungsi pada interval taktrivial yang seluruh titik grafiknya memenuhi relasi tersebut. Persamaan $0=0$ hasil diferensiasi formal tidak menjadi alasan adanya cabang.

**10.** Lingkaran satuan di $(1,0)$. Cabang $x=\sqrt{1-y^2}$ diferensiabel untuk $|y|\lt 1$, tetapi tidak ada fungsi $y=f(x)$ berdiferensiabel pada lingkungan $x=1$ yang memenuhi relasi tersebut. Di kanan $1$ tidak ada solusi; di titik sendiri identitas diferensial akan menuntut $2=0$ untuk turunan hingga.

### B

**11.** $y'=-x/y=-6/8=-3/4$.

**12.** $y'=-6/(-8)=3/4$.

**13.** Diferensiasi $2x+4yy'=0$ memberi $y'=-x/(2y)=-3/4$. Tangen $y-2=-(3/4)(x-3)$, normal $y-2=(4/3)(x-3)$.

**14.** $(3y^2+2)y'=3$, sehingga $y'=3/(3y^2+2)$; di $(1,1)$ nilainya $3/5$.

**15.** $y'=-x^2/y^2=-1/4$.

**16.** $y+(x+2y)y'=0$; di $(1,2)$ hasil $-2/5$.

**17.** $2xy+(x^2+3y^2)y'=0$. Di $(1,2)$, hasil $-4/13$.

**18.** Koefisien formal $P_x=6x^2+2xy+y^2$, $P_y=x^2+2xy+3y^2$. Di $(1,1)$, $P_x=9$ dan $P_y=6$. Maka $y'=-3/2$, tangen $y-1=-(3/2)(x-1)$. Namun cek syarat terlebih dahulu: pada $(1,1)$, kiri sama dengan $2+1+1+1=5$, bukan $7$. Jadi titik bukan bagian kurva dan **tidak ada tangen relasi yang diminta di titik itu**. Nilai formal $-3/2$ hanya berlaku bila ruas kanan adalah 5. Ini jebakan pengecekan titik.

**19.** $y+(4y^3+x)y'=0$. Pada $(1,2)$, $16+2=18$ benar. Gradien $-2/33$.

**20.** $2x+2yy'=0$ akan menjadi $8+0\cdot y'=0$, kontradiksi.

### C

**21.** $f(1)=3$, $f'(1)=5$, $f''(1)=6$. Maka $g'(3)=1/5$, $g''(3)=-6/125$.

**22.** $f'''=6$. Pembilang rumus ketiga $3\cdot6^2-6\cdot5=78$, penyebut $5^5=3125$. Jadi $g'''(3)=78/3125$.

**23.** $f(t)=t^3$ sehingga $f'(t)=3t^2$ dan $f''(t)=6t$. Pada $t=\sqrt[3]x\ne0$,

```math
g''(x)=-\frac{6t}{27t^6}=-\frac2{9t^5}
=-\frac2{9x^{5/3}}.
```

Dalam rumus terakhir, untuk $x\lt 0$ pangkat rasional bermakna melalui akar kubik real. Titik nol dikecualikan.

**24.** $f(1)=4$, $f'(1)=4$, $f''(1)=2$. Jadi $g'(4)=1/4$, $g''(4)=-1/32$.

**25.** $g(7)=2$. Rumus-rumus memberi $1/3,-4/27$ dan $(48-15)/243=11/81$.

**26.** $f'(0)=0$, sehingga rumus invers akan membagi nol; invers akar kubik memang memiliki hasil bagi beda $|h|^{-2/3}$ menuju tak hingga, bukan turunan real hingga.

**27.** Rumus $g''=-f''(g)/[f'(g)]^3$ memiliki pembilang negatif, penyebut positif. Maka $g''\lt 0$.

**28.** Letakkan $g=f^{-1}$. Karena $g$ mempunyai turunan taknol dan asumsi lokal teorema invers dipenuhi (khususnya cabang kontinu dan injektif pada interval), invers $g^{-1}=f$ diferensiabel di titik citra, dengan $f'(a)=1/g'(f(a))$. Ini bukan penggunaan kebalikan aturan tanpa syarat.

### D

**29.** $y'=-x/y$ dan $y''=-(1+(y')^2)/y=-36/y^3$.

**30.** Titiknya memenuhi $27+9=36$. $y'=-\sqrt{27}/3=-\sqrt3$; $y''=-36/27=-4/3$.

**31.** $27+8=35$. $y'=-9/4$, $y''=-2x(35)/y^5=-210/32=-105/16$.

**32.** $(3y^2+2)y'=-1$. Turunkan lagi: $(3y^2+2)y''+6y(y')^2=0$. Dengan mengganti $y'$, diperoleh

```math
y''=-\frac{6y}{(3y^2+2)^3}.
```

**33.** Pada $y=1$, hasil $y'=-1/5$, $y''=-6/125$.

**34.** $y+xy'=0$, sehingga $y'=-y/x$. Turunkan: $2y'+xy''=0$, sehingga $y''=2y/x^2=24/x^3$. Cocok dengan $y=12/x$ yang turunannya $-12/x^2$ dan $24/x^3$ pada domain taknol.

**35.** $2x+6yy'=0$, jadi $y'=-x/(3y)$. Turunan kedua dari identitas memberikan $2+6(y')^2+6yy''=0$. Pada $(1,2)$, $y'=-1/6$ sehingga

```math
y''=-\frac{2+6/36}{12}=-\frac{13}{72}.
```

**36.** Relasi $P=y^2-x^2=0$ di nol memiliki dua cabang $y=\pm x$ dengan turunan $1$ dan $-1$. $P_y=0$, sehingga rasio formal tidak boleh digunakan. Persamaan diferensial di titik ini hanyalah $0=0$.

**37.** Cabang atas $f(x)=x^{3/2}$ pada $x\ge0$. Hasil bagi beda kanan $h^{3/2}/h=\sqrt h$ menuju nol. Tidak ada turunan biasa pada lingkungan dua sisi karena domain berakhir di nol.

**38.** $P=x^2+y^2-1$, sehingga $P_{xx}=2,P_{xy}=0,P_{yy}=2,P_y=2y$. Pada $(0,1)$, $y'=0$, maka $y''=-2/2=-1$.

**39.** Aturan rantai atas identitas $f(f(x))=x$ memberi

```math
f'(f(x))f'(x)=1.
```

Turunkan lagi, menggunakan aturan hasil kali:

```math
f''(f(x))[f'(x)]^2+f'(f(x))f''(x)=0.
```

**40.** Substitusi $x=a$ dan $f(a)=a$ memberi $[f'(a)]^2=1$. Dalam persamaan kedua, kita memperoleh $f''(a)(1+f'(a))=0$. Jika $f'(a)=1$, maka $f''(a)=0$. Jika $f'(a)=-1$, persamaan kedua tidak menentukan nilai $f''(a)$.

## Evaluasi bagian B

1. Relasi $y^3+6y=x$ menentukan satu fungsi pada seluruh real. Buktikan melalui invers dan cari turunan pertama.
2. Untuk relasi soal 1, hitung turunan pertama dan kedua pada $(x,y)=(7,1)$.
3. Temukan gradien tangen $x^2+xy+y^2=7$ di $(1,2)$, bila ada cabang reguler.
4. Tentukan dua titik di $x=2$ yang memenuhi $x^2+y^2=13$. Hitung turunan dan turunan kedua setiap cabang.
5. Bedakan $P_y=0,P_x\ne0$ dari $P_x=P_y=0$ dalam masalah turunan implisit.
6. Misalkan $g$ invers $t^3+3t$. Cari $g'(4)$ dan $g''(4)$.
7. Misal $f(0)=2,f'(0)=-2,f''(0)=3,f'''(0)=4$ dan $f$ memiliki invers reguler. Hitung $g'''(2)$.
8. Relasi $y^2=x^2$ mempunyai dua cabang yang tidak halus di nol bila tanda dapat berganti. Berikan satu dan buktikan.
9. Untuk $x^3+y^3=28$, hitung $y''$ di $(1,3)$; jelaskan syarat.
10. Benar atau salah: “Jika $P_x=P_y=0$ pada sebuah titik dalam relasi, maka tidak terdapat cabang diferensiabel yang melalui titik itu.” Buktikan jawaban.

## Kunci evaluasi

**1.** $G(t)=t^3+6t$ kontinu, naik ketat (selisih kubik dan linear), citra real dari limit kedua ujung dan IVT. $G'\gt 0$. Inversnya $y=f(x)$ diferensiabel dengan $y'=1/(3y^2+6)$.

**2.** Pada $(7,1)$, $y'=1/9$. Diferensiasi $(3y^2+6)y'=1$ memberi $(3y^2+6)y''+6y(y')^2=0$. Hasil $y''=-6/9^3=-2/243$.

**3.** $1+2+4=7$. $(x+2y)y'=-(2x+y)$, sehingga $y'=-4/5$. Tangen $y-2=-(4/5)(x-1)$.

**4.** $y=\pm3$. Turunan pertama $-x/y$ ialah $-2/3$ dan $2/3$. Turunan kedua $-13/y^3$ ialah $-13/27$ dan $13/27$.

**5.** Jika $P_y=0,P_x\ne0$, asumsi turunan hingga akan menuntut $P_x=0$, kontradiksi. Jika keduanya nol, identitas diferensial hanya memberi $0=0$, sehingga turunan bisa ada dengan berbagai nilai atau tidak ada, tergantung relasi.

**6.** $f(1)=4$, $f'(1)=6$, $f''(1)=6$. Hasil $g'(4)=1/6$, $g''(4)=-6/216=-1/36$.

**7.** $g(2)=0$. Rumus ketiga memberi $(3\cdot3^2-4(-2))/(-2)^5=35/(-32)=-35/32$.

**8.** Salah satu cabang ialah $y=|x|$ dan yang lain $y=-|x|$. Masing-masing memenuhi relasi; pada nol hasil bagi beda memiliki limit sisi berlawanan sehingga gagal diferensiabel.

**9.** $1+27=28$ benar. Karena $y=3$ taknol, cabang akar kubik dua kali diferensiabel secara lokal. Rumus $y''=-2x(28)/y^5$ memberi $-56/243$.

**10.** Salah. Relasi $P=y^2-x^2$ pada titik $(0,0)$ memenuhi $P_x=P_y=0$, tetapi dua cabang $y=x$ dan $y=-x$ diferensiabel. Jadi koefisien nol tidak menentukan status cabang.

**Gerbang penguasaan:** minimal 32/40, dan jangan melanjutkan sebelum memahami perbedaan antara membuktikan cabang dan menghitung turunannya. Bila salah pada nomor 1 atau 5, ulangi B.3–B.4. Bila salah pada 2, 6, 7 atau 9, ulangi B.5–B.6 beserta aturan rantai dan hasil kali.

## Sumber dan batas

- R4 Michael Spivak, *Calculus*, edisi keempat (2008), Ch12 hlm.239–243 (PDF258–262), problems 8–21 tentang turunan kedua invers, tingkat tinggi, keberadaan fungsi implisit melalui invers, lingkaran, kubik, tangen pada relasi umum, notasi Leibniz. Bagian aktual dibaca. Seluruh contoh dan latihan di sini dirancang baru; hasil antiturunan fungsi invers problem21 akan dibahas CI10, dan Schwarzian telah ditempatkan di CI05.
- R3 Silvanus P. Thompson dengan Martin Gardner, *Calculus Made Easy* (1998), Bab X hlm.103–115 (PDF110–122), kemiringan tangen dan interpretasi geometri. Konsep diferensial historis dipahami dengan turunan berhingga, tidak dengan pembagian oleh nol.

Teorema fungsi implisit umum dalam analisis multivariabel, turunan parsial lengkap dan kelengkungan parametrik tidak diklaim tercakup dalam bagian ini.

[Kembali ke peta Calculus I](README.md).
