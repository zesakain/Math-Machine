# Bab 6.1 E — Evaluasi trigonometri, invers, eksponensial dan logaritma

Bab ini menguji metode diferensiasi yang telah kita buktikan. Rumus bukan kumpulan simbol yang berdiri sendiri: setiap rumus punya domain, hipotesis, serta makna perubahan.

Kita akan menggabungkan empat rumpun materi. Untuk fungsi trig, gunakan radian kecuali sudut dinyatakan dalam derajat.

## 1. Petunjuk dan penilaian

Ada 32 soal utama, empat poin setiap soal, total 128. Empat tantangan tambahan bersifat opsional. Beri alasan dari definisi atau teorema ketika dituntut. Jangan memakai L'Hôpital atau deret Taylor pada evaluasi ini; keduanya belum dibangun.

## 2. Soal utama

### Kelompok A — trigonometrik, invers trig dan harmonik

1. Dari identitas jumlah sudut dan limit $\sin h/h\to1$, $(\cos h-1)/h\to0$, buktikan turunan $\sin x$.
2. Jika sudut $u$ diukur dalam derajat, turunkan $\sin(\pi u/180)$ terhadap $u$. Jelaskan mengapa faktor $\pi/180$ penting.
3. Hitung turunan $f(x)=\tan(3x^2)$ dan nyatakan domain.
4. Hitung turunan $f(x)=\csc(2x)\cot(2x)$, dengan domain asli.
5. Hitung turunan keenam $f(t)=4\cos(3t-\pi/6)$.
6. Verifikasi $y(t)=A\sin(\omega t)+B\cos(\omega t)$ memenuhi $y''+\omega^2y=0$ untuk konstanta $A,B,\omega$. Jelaskan bagaimana menentukan $A$ dan $B$ jika $\omega\ne0$ dari $y(0)=u$, $y'(0)=v$.
7. Turunkan $\arcsin x$ dengan invers sinus pada cabang utama. Apa yang terjadi di titik ujung $\pm1$?
8. Hitung turunan $\arctan(x^2)+\arcsin(x/3)$ dan domain titik yang memiliki turunan dua sisi hingga.

### Kelompok B — invers dan relasi implisit

9. Buktikan fungsi kontinu dan injektif pada interval harus monoton ketat menggunakan teorema nilai antara.
10. Andaikan $f$ kontinu injektif pada interval terbuka, diferensiabel di $a$, $f'(a)\ne0$. Buktikan inversnya diferensiabel pada $b=f(a)$; jangan berasumsi invers sudah diferensiabel.
11. Untuk $f(t)=t^5+t$, buktikan invers $g$ terdapat pada seluruh real dan hitung $g'(2)$ serta $g''(2)$.
12. Hitung turunan $f(x)=x^{-2/3}$ pada domain realnya. Jelaskan makna pangkat rasional untuk masukan negatif.
13. Jelaskan mengapa relasi $x^2+4y^2=20$ bukan fungsi keseluruhan. Tulis dua cabang dan cari gradien pada $(2,2)$.
14. Untuk relasi soal 13, hitung $y''$ pada $(2,2)$ dan $(2,-2)$.
15. Tentukan gradien tangen relasi $x^2y+xy^2=6$ pada $(1,2)$, bila cabang reguler melalui titik tersebut.
16. Beri contoh titik singular relasi polinomial yang mempunyai dua cabang dengan turunan berbeda. Jelaskan mengapa rasio formal dari koefisien parsial tidak dapat digunakan.

### Kelompok C — eksponensial dan logaritma

17. Dari definisi $e=\lim_{n\to\infty}(1+1/n)^n$, jelaskan bagaimana memperoleh $\lim_{h\to0}(1+h)^{1/h}=e$. Beri alasan untuk sisi negatif.
18. Buktikan turunan $e^x$ melalui limit tersebut atau melalui apitan ekspresi kecil, tanpa menggunakan deret pangkat maupun turunan logaritma sebagai premis.
19. Dari invers eksponensial, buktikan bahwa $(\ln x)'=1/x$ untuk $x\gt 0$. Jelaskan mengapa basis log harus positif dan bukan satu untuk mempunyai invers.
20. Hitung turunan $f(x)=5^{2x-1}$ dan $g(x)=\log_3(1+x^2)$.
21. Hitung turunan $f(x)=\ln|x^2-9|$ dan tuliskan domain.
22. Pada $x\gt 0$, hitung turunan $f(x)=x^{\sin x}$. Jelaskan mengapa aturan pangkat dengan eksponen tetap tidak cukup.
23. Jika $f(x)=(x^2+1)^4/(x^2-4)^3$ pada domainnya, gunakan diferensiasi logaritmik untuk menghitung $f'(x)/f(x)$.
24. Buktikan bila $x\gt 0$ maka $x=\exp(\ln x)$, gunakan persamaan itu untuk menjelaskan $(x^\alpha)'=\alpha x^{\alpha-1}$ bagi $\alpha$ real tetap.

### Kelompok D — hiperbolik, model dan keteraturan

25. Dari definisi eksponensial, buktikan $\cosh^2 x-\sinh^2 x=1$ dan turunan kedua fungsi hiperbolik dasar.
26. Hitung turunan $\operatorname{artanh}(x)$ dan nyatakan domain realnya.
27. Cari semua solusi diferensiabel $y'=ky$ dengan $y(0)=y_0$. Buktikan keunikan, juga pada $y_0=0$.
28. Benda memiliki suhu $80^\circ$C pada waktu nol dalam ruangan $20^\circ$C; model pendinginan $T'=-(T-20)/10$. Hitung $T(t)$; tentukan suhu setelah 10 menit. Nyatakan asumsi model.
29. Jumlah populasi menurut model $P(t)=P_0e^{kt}$, $k\gt 0$. Tentukan waktu penggandaan. Apakah hasil ini memastikan model berlaku selamanya?
30. Buktikan $\lim_{t\to+\infty}t^m e^{-t}=0$ untuk bilangan bulat $m\ge0$ dengan batas bawah eksponensial dari binomial (atau hasil dominasi yang dibuktikan dalam bagian D).
31. Definisikan $F(x)=e^{-1/x^2}$ jika $x\ne0$, dan $F(0)=0$. Buktikan $F$ terdiferensialkan di nol, dan $F'(0)=0$.
32. Jelaskan bagaimana induksi membuktikan $F^{(k)}(0)=0$ untuk setiap $k$, walaupun $F(x)\gt 0$ jika $x\ne0$. Apa yang dapat disimpulkan mengenai penentuan fungsi oleh semua nilai turunan di satu titik?

## 3. Tantangan opsional

**T1.** Misalkan $f:\mathbb R\to\mathbb R$ kontinu dan $f(x+y)=f(x)f(y)$ untuk semua real. Buktikan $f=0$ atau terdapat bilangan $a\gt 0$ dengan $f(x)=a^x$.

**T2.** Buktikan keunikan solusi dua kali diferensiabel persamaan $y''+\omega^2y=0$ dengan syarat awal $y(0)=u,y'(0)=v$, untuk $\omega\ne0$. Gunakan energi selisih dua solusi, bukan menyebut teorema umum persamaan diferensial.

**T3.** Buktikan setiap solusi dua kali diferensiabel dari $y''-y=0$ pada seluruh real mempunyai bentuk $Ae^x+Be^{-x}$. Gunakan fungsi pembantu $u=y'+y$ dan $v=y'-y$.

**T4.** Definisikan $H(x)=e^{-1/x^2}\sin(1/x)$ untuk $x\ne0$ dan $H(0)=0$. Buktikan semua turunan di nol ada dan bernilai nol. Jelaskan mengapa osilasi tidak mengubah hasil.

## 4. Pembahasan A

**1.** Identitas jumlah memberi

```math
\begin{aligned}
\frac{\sin(x+h)-\sin x}{h}
&=\sin x\frac{\cos h-1}{h}
+\cos x\frac{\sin h}{h}.
\end{aligned}
```

Ambil limit melalui hukum jumlah dan kelipatan: suku pertama menuju nol dan kedua menuju $\cos x$. Jadi turunan sinus ialah kosinus.

**2.** Hubungan derajat-radian adalah $\theta=\pi u/180$. Aturan rantai memberi

```math
\frac d{du}\sin(\pi u/180)
=\frac\pi{180}\cos(\pi u/180).
```

Turunan terhadap derajat tidak sama dengan turunan terhadap radian karena satuan masukannya berbeda.

**3.** Domain menuntut $\cos(3x^2)\ne0$. Turunan:

```math
f'(x)=6x\sec^2(3x^2).
```

Titik yang membuat $3x^2=\pi/2+n\pi$ dengan $n$ bulat dan ruas kanan nonnegatif harus dikecualikan.

**4.** Domain $\sin(2x)\ne0$, yakni $x\ne n\pi/2$ untuk $n$ bulat. Aturan rantai dan produk memberi

```math
f'(x)=-2\csc(2x)\cot^2(2x)-2\csc^3(2x).
```

**5.** Setiap diferensiasi mengalikan amplitudo dengan $3$ dan menggeser kosinus sebesar $\pi/2$ (karena $\cos(\theta+\pi/2)=-\sin\theta$). Maka

```math
f^{(6)}(t)=4\cdot3^6\cos(3t-\pi/6+3\pi)
=-2916\cos(3t-\pi/6).
```

**6.** $y'=\omega A\cos(\omega t)-\omega B\sin(\omega t)$, sehingga $y''=-\omega^2[A\sin(\omega t)+B\cos(\omega t)]$. Jadi persamaan dipenuhi. Pada nol, $B=u$ dan $\omega A=v$, sehingga $A=v/\omega$. Keunikan untuk seluruh solusi memerlukan pembuktian tersendiri (T2).

**7.** Sinus pada $[-\pi/2,\pi/2]$ kontinu dan naik ketat, dengan citra $[-1,1]$. Untuk $-1\lt x\lt 1$, turunan sinus di $a=\arcsin x$ adalah $\cos a\gt 0$. Teorema invers memberi

```math
(\arcsin x)'=\frac1{\cos a}=\frac1{\sqrt{1-x^2}}.
```

Pada ujung, turunan fungsi sinus asal nol; tidak ada turunan real hingga dari invers pada sisi yang tersedia. Selain itu domain invers tidak memuat lingkungan dua sisi di ujung.

**8.**

```math
f'(x)=\frac{2x}{1+x^4}+\frac1{\sqrt{9-x^2}}.
```

Domain fungsi adalah $[-3,3]$, titik turunan dua sisi $(-3,3)$. Suku arctan memiliki turunan hingga di kedua ujung, sehingga tidak dapat menghilangkan divergensi hasil bagi beda suku arcsin.

## 5. Pembahasan B

**9.** Untuk setiap tiga titik $a\lt b\lt c$ pada interval, $f(b)$ harus terletak ketat di antara $f(a)$ dan $f(c)$. Jika $f(b)$ lebih besar daripada keduanya, pilih nilai di antara maksimum kedua nilai luar dan $f(b)$. IVT memaksa nilai itu dicapai di $(a,b)$ dan $(b,c)$, bertentangan injektivitas. Argumen serupa jika $f(b)$ lebih kecil.

Pilih dua titik acuan $a\lt b$. Bila $f(a)\lt f(b)$, sifat tiga titik memaksa nilai-nilai di kiri $a$ lebih kecil dari $f(a)$, nilai di kanan $b$ lebih besar dari $f(b)$, dan nilai di antaranya terletak di antara. Untuk dua titik yang sama-sama berada di salah satu wilayah, terapkan sifat tiga titik lagi bersama salah satu titik acuan sehingga urutannya naik. Maka fungsi naik ketat pada seluruh interval. Bila $f(a)\gt f(b)$, terapkan argumen pada $-f$ sehingga $f$ turun ketat.

**10.** Invers $g$ dari fungsi kontinu injektif pada interval adalah kontinu: nilai $f(a-\delta)$ dan $f(a+\delta)$ mengapit $b$ secara ketat (dengan urutan sesuai arah monoton). Pilih radius citra kurang dari kedua jarak positif itu; jika nilai citra dekat $b$, preimajnya harus berada dalam $(a-\delta,a+\delta)$.

Karena itu, untuk $h\to0$ kecil dan $b+h$ dalam citra, $k=g(b+h)-a\to0$. Bila $h\ne0$, injektivitas mengakibatkan $k\ne0$. Dari identitas invers $h=f(a+k)-f(a)$:

```math
\frac{g(b+h)-g(b)}h=\frac{k}{f(a+k)-f(a)}
=\frac1{[f(a+k)-f(a)]/k}.
```

Penyebut di limit menuju $f'(a)\ne0$. Maka $g'(b)=1/f'(a)$. Kita tidak pernah menggunakan turunan invers sebagai premis.

**11.** $f$ kontinu dan naik ketat karena jumlah dua fungsi naik ketat; limit kedua ujung adalah tak hingga dengan tanda berlawanan. IVT memberi surjektivitas. $f'(t)=5t^4+1\gt 0$. Karena $f(1)=2$, $g(2)=1$. Maka

```math
g'(2)=\frac16,\qquad g''(2)=-\frac{20}{6^3}=-\frac5{54}.
```

**12.** Domain $x\ne0$. Definisikan $t=\sqrt[3]x$ (akar kubik real), $f=t^{-2}$. Untuk $x\ne0$, $t'=1/(3t^2)$. Aturan rantai memberi

```math
f'=-2t^{-3}\frac1{3t^2}
=-\frac2{3t^5}=-\frac23 x^{-5/3}.
```

Pangkat dengan penyebut ganjil dapat diartikan pada masukan negatif melalui akar real ganjil. Tidak demikian untuk setiap pangkat real.

**13.** Untuk $|x|\lt \sqrt{20}$ ada dua nilai $y=\pm\sqrt{20-x^2}/2$; kedua cabang diferensiabel di interior. Diferensiasi $2x+8yy'=0$ memberi $y'=-x/(4y)$. Pada $(2,2)$, hasil $-1/4$.

**14.** Diferensiasi sekali lagi: $2+8(y')^2+8yy''=0$. Karena $x^2+4y^2=20$,

```math
y''=-\frac{1+4(y')^2}{4y}
=-\frac{20}{16y^3}=-\frac5{4y^3}.
```

Pada titik atas $-5/32$, titik bawah $5/32$.

**15.** Cek titik: $1^2\cdot2+1\cdot2^2=6$. Diferensiasi menghasilkan

```math
2xy+y^2+(x^2+2xy)y'=0.
```

Pada $(1,2)$, koefisien pembilang $8$, penyebut $5$. Gradien $-8/5$, dengan asumsi cabang diferensiabel melalui titik itu.

**16.** Relasi $P(x,y)=y^2-x^2=0$ mempunyai $P_x=P_y=0$ di nol. Dua cabang $y=x$ dan $y=-x$ halus, dengan turunan $1,-1$. Rasio $-P_x/P_y$ di titik itu membagi nol; identitas diferensial hanya $0=0$.

## 6. Pembahasan C

**17.** Untuk $h\gt 0$ kecil, letakkan $t=1/h$. Pilih bilangan bulat $n$ sehingga $n\le t\lt n+1$. Karena basis lebih besar dari satu dan perpangkatan monoton,

```math
(1+1/(n+1))^n
\le (1+1/t)^t
\le(1+1/n)^{n+1}.
```

Batas kiri dapat ditulis $(1+1/(n+1))^{n+1}/(1+1/(n+1))$; batas kanan menjadi $(1+1/n)^n(1+1/n)$. Kedua batas menuju $e$ menurut definisi, sehingga limit dari kanan $e$.

Untuk $-1\lt h\lt 0$, ambil $k=-h/(1+h)\gt 0$. Maka $1+h=1/(1+k)$ dan $1/h=-(1+k)/k$. Karena itu

```math
(1+h)^{1/h}=(1+k)^{1/k}(1+k).
```

Saat $h\to0^-$, $k\to0^+$, sehingga limit dari kiri juga $e$.

**18.** Gunakan apitan elementer dari limit majemuk. Untuk $0\lt h\lt 1$,

```math
1+h\le e^h\le\frac1{1-h}.
```

Batas bawah mengikuti Bernoulli pada $(1+h/n)^n\ge1+h$. Untuk batas atas, ekspansi binomial memberikan

```math
(1+h/n)^n\le\sum_{j=0}^n h^j
\le\frac1{1-h},
```

karena $\binom nj/n^j\le1$. Limit $(1+h/n)^n\to e^h$ diperoleh dari nomor 17: $(1+h/n)^{n/h}\to e$, lalu perpangkatan tetap $h$ kontinu. Maka

```math
1\le\frac{e^h-1}h\le\frac1{1-h}.
```

Apitan memberi limit kanan $1$. Untuk $h=-t\lt 0$, $t\gt 0$:

```math
\frac{e^{-t}-1}{-t}
=\frac{e^t-1}{te^t}\longrightarrow1.
```

Akhirnya hasil bagi beda di $x$ adalah $e^x(e^h-1)/h$, limit $e^x$. Tidak ada deret tak hingga yang dipakai sebagai definisi turunan.

**19.** Eksponensial $E(t)=e^t$ bijektif dari real ke real positif. Pada $t=\ln x$, $E'(t)=e^t=x\gt 0$. Rumus invers memberi turunan $\ln x$ sama dengan $1/x$. Basis umum $a\gt 0,a\ne1$ memastikan $a^t$ terdefinisi kontinu pada real dan bijektif ke real positif (naik bila $a\gt 1$, turun bila $0\lt a\lt 1$). Basis satu memberi fungsi konstan; basis nol atau negatif tidak mendefinisikan fungsi eksponensial real kontinu pada seluruh real.

**20.** $5^{2x-1}=\exp((2x-1)\ln5)$ sehingga $f'=2\ln5\cdot5^{2x-1}$. $g=\ln(1+x^2)/\ln3$ sehingga $g'=2x/((1+x^2)\ln3)$. Kedua domain real seluruhnya.

**21.** Domain $x\ne\pm3$. Pada setiap interval tanpa nol pembilang, $\ln|u|$ memiliki turunan $u'/u$. Jadi

```math
f'(x)=\frac{2x}{x^2-9}.
```

Rumus tidak menambahkan kembali titik dilarang.

**22.** Fungsinya positif. Tuliskan $x^{\sin x}=\exp(\sin x\ln x)$. Maka

```math
f'(x)=x^{\sin x}\left(\cos x\ln x+\frac{\sin x}{x}\right).
```

Eksponennya berubah bersama $x$, sehingga aturan untuk pangkat tetap kehilangan suku pertama.

**23.** Domain real kecuali $\pm2$, dan $f\ne0$ untuk seluruh domain. Ambil $\ln|f|=4\ln(x^2+1)-3\ln|x^2-4|$. Diferensiasikan:

```math
\frac{f'}f=\frac{8x}{x^2+1}-\frac{6x}{x^2-4}.
```

**24.** Kesamaan $\exp(\ln x)=x$ ialah definisi fungsi invers pada citranya. Untuk $\alpha$ tetap, $x^\alpha=\exp(\alpha\ln x)$ bagi $x\gt 0$. Aturan rantai memberi

```math
(x^\alpha)'=e^{\alpha\ln x}\frac{\alpha}{x}
=\alpha x^{\alpha-1}.
```

## 7. Pembahasan D

**25.** Dari definisi $\cosh x=(e^x+e^{-x})/2$ dan $\sinh x=(e^x-e^{-x})/2$, selisih kuadrat adalah $4e^xe^{-x}/4=1$. Diferensiasi memberi $(\sinh x)'=\cosh x$, $(\cosh x)'=\sinh x$. Turunan kedua masing-masing kembali ke fungsi asal: $(\sinh x)''=\sinh x$ dan $(\cosh x)''=\cosh x$. Kedua fungsi berbeda dari fungsi trig: identitas dasar adalah selisih, bukan jumlah kuadrat.

**26.** $\tanh x=\sinh x/\cosh x$ naik ketat, dengan citra $(-1,1)$, dan turunan $1/\cosh^2 x=1-\tanh^2 x\gt 0$. Inversnya memberi

```math
(\operatorname{artanh}x)'=\frac1{1-x^2}
\qquad(-1\lt x\lt 1).
```

**27.** Fungsi $y(t)=y_0e^{kt}$ memenuhi persamaan dan nilai awal. Untuk solusi sembarang, diferensiasikan $z(t)=e^{-kt}y(t)$; hasil $z'=e^{-kt}(y'-ky)=0$. Maka $z$ konstan pada interval (teorema turunan nol; pembuktiannya mengikuti CI07, atau pembuktian MVT singkat pada bagian A). Dari nilai awal, $z=y_0$. Tidak ada pembagian oleh $y$, sehingga argumentasi juga berlaku saat $y_0=0$.

**28.** Letakkan $u=T-20$. Maka $u'=-u/10$, dengan $u(0)=60$. Hasilnya

```math
T(t)=20+60e^{-t/10}.
```

Pada 10 menit, $T(10)=20+60/e\approx42{,}07^\circ\text{C}$. Model mengasumsikan suhu ruang tetap dan laju perubahan sebanding dengan beda suhu, dengan konstanta laju $1/10$ per menit. Ini model ideal; kondisi lingkungan lain dapat mengubah hasil.

**29.** Untuk $P_0\gt 0$, $P(t)=2P_0$ setara $kt=\ln2$, sehingga waktu penggandaan $\ln2/k$. Model pertumbuhan proporsional tidak menjamin sumber daya tak terbatas atau laju pertumbuhan tetap selamanya.

**30.** Untuk tetap $t\ge0$, $(1+t/n)^n\to e^t$. Dengan memilih suku ke-$m+1$ dalam ekspansi binomial dan membiarkan $n\to\infty$,

```math
e^t\ge\frac{t^{m+1}}{(m+1)!}.
```

Ketika $t\gt 0$, $0\le t^me^{-t}\le(m+1)!/t\to0$. Ini tidak membutuhkan seri eksponensial, hanya satu suku binomial berhingga dan limit koefisien.

**31.** Hasil bagi beda adalah $e^{-1/h^2}/h$ untuk $h\ne0$. Letakkan $t=1/h^2\to+\infty$. Nilai mutlak hasil bagi sama dengan $\sqrt t e^{-t}$, yang untuk $t\ge1$ tidak melebihi $t e^{-t}\to0$. Maka $F'(0)=0$.

**32.** Untuk $x\ne0$, tulis $u=1/x$. Karena $u'=-u^2$,

```math
\frac d{dx}\big(e^{-u^2}P(u)\big)
=e^{-u^2}\big(2u^3P(u)-u^2P'(u)\big).
```

Jadi turunan di luar nol berbentuk $e^{-u^2}P_k(u)$ dengan $P_k$ polinomial; mulai $P_0=1$. Jika turunan tingkat $k$ di nol bernilai nol, hasil bagi beda tingkat berikutnya bernilai $e^{-u^2}uP_k(u)$ dalam variabel $u=1/h$. Dominasi pada soal 30 menunjukkan limit nol karena eksponensial Gaussian menguasai setiap pangkat $|u|$. Maka turunan berikutnya ada di nol dan bernilai nol. Limit nilai turunan sendiri juga nol, sehingga semua tingkat kontinu.

Fungsi ini dan fungsi nol memiliki semua nilai turunan sama di nol, tetapi berbeda pada setiap titik lain. Jadi sangat halus ($C^\infty$) tidak otomatis dapat direkonstruksi dari data turunan di satu titik; syarat analitik lebih kuat.

## 8. Pembahasan tantangan

**T1.** Dari persamaan, $f(0)=f(0)^2$ sehingga nilainya nol atau satu. Jika nol, $f(x)=f(x)f(0)=0$. Jika satu, $f(x)f(-x)=1$ sehingga tidak pernah nol. Juga $f(x)=[f(x/2)]^2\gt 0$. Tetapkan $a=f(1)\gt 0$.

Untuk bulat $n$, identitas memberi $f(n)=a^n$. Untuk rasional $m/n,n\gt 0$, $f(m/n)^n=f(m)=a^m$; karena positif, $f(m/n)=a^{m/n}$. Ambil barisan rasional yang mendekati $x$ real. Kontinuitas $f$ dan fungsi $a^x$ memberi $f(x)=a^x$, termasuk $a=1$.

**T2.** Jika ada dua solusi dengan syarat awal sama, selisihnya $w$ memenuhi $w''+\omega^2w=0$, $w(0)=w'(0)=0$. Definisikan

```math
E(t)=[w'(t)]^2+\omega^2[w(t)]^2.
```

Turunannya $E'=2w'(w''+\omega^2w)=0$, sehingga $E$ konstan dan $E(0)=0$. Kedua suku nonnegatif; karena $\omega\ne0$, $w=0$ pada seluruh interval yang memuat nol. Kedua solusi sama. Keberadaan telah diberikan oleh fungsi trig pada soal 6.

**T3.** $u=y'+y$ memenuhi $u'=y''+y'=y+y'=u$. Demikian pula $v=y'-y$ memenuhi $v'=y''-y'=y-y'=-v$. Dari hasil soal 27, $u=C e^x$, $v=D e^{-x}$. Karena $y=(u-v)/2$, diperoleh bentuk $Ae^x+Be^{-x}$, dengan $A=C/2$, $B=-D/2$. Sebaliknya diferensiasi dua kali memeriksa setiap fungsi bentuk itu adalah solusi.

**T4.** Pada $x\ne0$, ambil $u=1/x$, $u'=-u^2$. Setiap turunan dapat ditulis

```math
e^{-u^2}\big(P_k(u)\sin u+Q_k(u)\cos u\big),
```

dengan polinomial $P_k,Q_k$. Awalnya $P_0=1,Q_0=0$. Aturan hasil kali dan rantai mempertahankan bentuk: turunan eksponensial menghasilkan faktor $2u^3$, turunan polinomial memberi $-u^2P_k'$ atau $-u^2Q_k'$, dan turunan trig hanya menukar sin/cos dengan faktor $\pm u^2$. Maka bentuk berlaku untuk semua tingkat di luar nol.

Jika turunan tingkat $k$ di nol bernilai nol, hasil bagi beda tingkat berikutnya adalah bentuk tersebut dikalikan $u$; nilai mutlak dibatasi eksponensial Gaussian kali polinomial pangkat $|u|$. Karena $|\sin u|,|\cos u|\le1$, dominasi pada soal 30 menekan seluruh hasil bagi ke nol. Induksi membuktikan hasil untuk setiap tingkat.

## 9. Gerbang penguasaan dan sumber

Ambang 103 dari 128, dengan minimal 23 dari 32 pada setiap kelompok. Tantangan opsional tidak menggantikan penguasaan grup. Ulangi bagian A untuk trig/invers, B untuk implisit, C dan D untuk eksponensial, logaritma, hiperbolik, model dan fungsi datar.

Kredit sumber aktual: R4 Ch12 hlm.230–243, Ch15 hlm.303–323, Ch18 hlm.339–362, khususnya problem32 hlm.357–358 (limit majemuk), problems38–41 hlm.359–360 (fungsional/halus), problems43–47 hlm.360–362 (ODE dan pertumbuhan). R3 Thompson–Gardner Bab XIII–XV hlm.139–183, R7 VIII §§3,6 hlm.427–433,443–452 OCR aktual. Soal dan pembahasan dibuat baru, bukan salinan soal sumber. Pembuktian melalui integral dan deret yang membutuhkan bab berikutnya tidak digunakan sebagai premis.

[Kembali ke peta Calculus I](README.md).
