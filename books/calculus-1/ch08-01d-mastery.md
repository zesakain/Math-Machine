# Bab 8.1 D — Evaluasi optimisasi, laju terkait, kontrol galat dan model

Pada evaluasi ini, tujuan kita adalah membuat keputusan matematis yang dapat dibenarkan. Nilai turunan nol tidak cukup untuk menyatakan optimum, angka Newton tidak cukup untuk menyatakan akar, dan model yang cocok pada data belum tentu dapat dipercaya di luar rentang pengamatan.

## 1. Petunjuk

Ada 24 soal utama dengan empat poin per soal, total 96, dan empat tantangan tambahan. Tulis asumsi, domain serta satuan. Untuk soal optimisasi, buktikan bahwa kandidat memang optimum global pada domain yang dipilih.

## 2. Soal utama

### A — Optimisasi dan kendala

1. Sebuah persegi panjang memiliki keliling 28 cm. Temukan luas maksimum dan ukurannya. Buktikan global.
2. Sebuah wadah berbentuk silinder tertutup akan memiliki volume $16\pi$ cm kubik. Tentukan radius dan tinggi yang meminimumkan luas permukaan. Gunakan turunan dan batas perilaku pada domain.
3. Tentukan jarak minimum dari titik $(1,4)$ ke garis $y=2x$. Buktikan menggunakan kuadrat jarak.
4. Apakah $f(x)=1/x+x$ pada $(0,\infty)$ mencapai minimum atau maksimum global? Buktikan.
5. Sebidang persegi panjang dibuat dengan sisi sejajar sumbu, berpusat di asal dan sudutnya menyentuh elips $x^2/9+y^2/4=1$. Tentukan luas maksimum.
6. Diketahui tiga ukuran $2,5,12$. Temukan bilangan $m$ yang meminimalkan jumlah kuadrat selisih dari ketiga ukuran. Apakah pilihan sama bila jumlahnya nilai mutlak, bukan kuadrat?

### B — Laju terkait, gerak dan model

7. Radius lingkaran meningkat 0,3 cm/detik. Hitung laju luas saat radius 6 cm.
8. Volume bola meningkat $36\pi$ cm kubik/detik. Pada radius 3 cm, cari laju radius.
9. Tangga 10 m bersandar pada dinding tegak. Kaki bergerak menjauh pada 0,2 m/detik. Saat kaki berjarak 6 m, berapa laju tinggi ujung atas? Apa tanda dan satuannya?
10. Posisi benda pada garis $s(t)=t^3-6t^2+9t$ meter, untuk $0\le t\le4$ detik. Tentukan kecepatan dan percepatan, waktu kecepatan nol, serta jarak total selama interval.
11. Model populasi $P(t)=100e^{kt}$ memenuhi $P(4)=200$. Temukan $k$ dan waktu saat $P=800$. Sebut satu alasan model ini mungkin gagal untuk waktu besar.
12. Dua titik pengamatan suhu atau jumlah adalah $(0,50)$ dan $(5,100)$. Buat model linear dan eksponensial yang melewati kedua titik. Bandingkan prediksi pada $t=10$.

### C — Batas galat dan Newton

13. Taksir $\sqrt{82}$ dengan linearisasi di 81, lalu beri batas galat kuadratik.
14. Jika pada interval $|f'|\le6$ dan $|f''|\le8$, beri batas perubahan untuk kenaikan masukan 0,1 dan batas sisa linear.
15. Buktikan $f(x)=x^2$ Lipschitz pada $[-4,4]$ tetapi tidak pada seluruh real.
16. Buktikan fungsi Hölder dengan eksponen 2 pada suatu interval harus konstan; jelaskan mengapa domain interval penting.
17. Derivasi Newton bagi $f(x)=x^2-17$ dari tangen dan hitung dua langkah dari $x_0=4$.
18. Untuk $f(x)=x^3-2x+2$, tunjukkan kegagalan Newton dari $x_0=0$. Apakah ini membuktikan fungsi itu tak punya akar real?

### D — ODE, interpretasi galat dan model

19. Suhu lingkungan 25 C, suhu awal 85 C. Dalam model pendinginan, selisih berkurang separuh dalam 10 menit. Hitung suhu pada 20 menit dan laju perubahan suhu ketika itu.
20. Cari solusi $y'=-(y-5)/3$ dengan nilai awal $y(0)=14$. Verifikasi dan uraikan perilaku saat $t\to+\infty$.
21. Temukan solusi harmonik $q''+25q=0$ dengan $q(0)=2,q'(0)=-5$, serta periodenya.
22. Buktikan solusi soal 21 unik dengan argumen energi.
23. Jika ketiga data $(0,2),(1,4),(2,6)$ dilalui oleh model linear, bangun sekurangnya satu polinomial non-linear yang juga melalui ketiganya. Mengapa kecocokan data tidak cukup sebagai bukti model?
24. Jika $|f(x)|=10^{-5}$ pada suatu perkiraan akar, apakah galat akar pasti paling banyak $10^{-5}$? Berikan penyangkal dan kondisi tambahan yang akan membantu memberi batas galat.

## 3. Tantangan tambahan

**T1.** Persegi panjang dengan sisi positif $x,y$ harus memiliki luas $A\gt 0$. Buktikan minimum keliling terjadi pada persegi. Gunakan kalkulus dan batas domain.

**T2.** Andaikan $f$ mempunyai akar sederhana $r$, $f'(r)\ne0$, dan $f'$ kontinu pada lingkungan akar. Buktikan konvergensi lokal Newton dengan estimasi galat relatif terhadap $r$. Tambahkan batas kuadratik jika $|f''|\le K$ dan $|f'|\ge m\gt 0$ dalam interval.

**T3.** Sebuah benda berpindah dua meter dalam empat detik, dimulai dan diakhiri dalam keadaan diam. Jika posisinya dua kali diferensiabel (turunan kecepatan kontinu tidak perlu, tetapi kecepatan harus kontinu sampai ujung), buktikan ada waktu ketika nilai mutlak percepatannya sekurang-kurangnya $0{,}5$ m/detik kuadrat. Normalisasikan waktu dan posisi, lalu gunakan MVT pada dua paruh interval.

**T4.** Untuk sistem ideal $q''+\omega^2q=0$, $\omega\gt 0$, buktikan energi tetap. Kemudian jelaskan mengapa model $q''+cq'+\omega^2q=0$, $c\gt 0$, memiliki turunan energi tidak positif, tanpa mencoba menyelesaikan bentuk umum persamaan kedua.

## 4. Pembahasan A

**1.** Jika sisi $x,y\gt 0$, keliling memberi $x+y=14$, jadi luas $A(x)=x(14-x)$ pada $(0,14)$. Turunan $14-2x$ nol tepat di 7, positif sebelumnya dan negatif sesudah. Nilai tersebut maksimum global; luas $49$ cm persegi dan sisi keduanya 7 cm.

**2.** Volume $\pi r^2 h=16\pi$ memberi $h=16/r^2$ dengan $r\gt 0$. Luas permukaan termasuk kedua penutup:

```math
S(r)=2\pi r^2+2\pi rh=2\pi r^2+32\pi/r.
```

Turunan $4\pi r-32\pi/r^2$ nol ketika $r^3=8$, radius 2 cm. Turunan negatif untuk $r\lt 2$, positif untuk $r\gt 2$. Luas menuju tak hingga ketika $r\to0^+$ atau $r\to+\infty$, sehingga minimum global di radius 2. Tinggi $16/4=4$ cm.

**3.** Titik pada garis $(x,2x)$. Kuadrat jarak ke $(1,4)$:

```math
D(x)=(x-1)^2+(2x-4)^2.
```

$D'=2(x-1)+4(2x-4)=10x-18$. Maka minimum di $x=9/5$, dan $D''=10\gt 0$ pada seluruh real (kuadrat konveks). Titiknya $(9/5,18/5)$. Kuadrat jarak $16/25+4/25=4/5$; jarak $2/\sqrt5$.

**4.** $f'(x)=1-1/x^2$, negatif pada $(0,1)$ dan positif pada $(1,\infty)$. Jadi minimum global $f(1)=2$. Tidak ada maksimum karena $f(x)\to+\infty$ saat $x\to0^+$ atau tak hingga.

**5.** Ambil sudut persegi panjang pada kuadran pertama $(x,y)$, $0\lt x\lt 3$, $y=2\sqrt{1-x^2/9}$. Luas $4xy=8x\sqrt{1-x^2/9}$. Karena nonnegatif, memaksimumkannya setara memaksimumkan kuadrat $64x^2(1-x^2/9)$. Turunan kuadrat $128x(1-2x^2/9)$, positif sebelum $x=3/\sqrt2$, negatif sesudah. Luas mendekati nol pada kedua batas. Maka $x=3/\sqrt2$, $y=\sqrt2$, luas $4xy=12$ satuan persegi.

**6.** Jumlah kuadrat $S(m)=(m-2)^2+(m-5)^2+(m-12)^2$. Turunan $6m-38$ nol ketika $m=19/3$. Turunan kedua 6 positif, dan kuadrat membuktikan minimum global di rata-rata. Untuk jumlah nilai mutlak, median 5 meminimumkan: jumlah turun sampai 5, naik sesudahnya, dilihat dari tanda tiap selisih. Jadi pilihan berbeda.

## 5. Pembahasan B

**7.** $A=\pi r^2$ memberi $A'=2\pi r r'$. Saat $r=6,r'=0{,}3$, laju $3{,}6\pi$ cm persegi/detik.

**8.** $V=4\pi r^3/3$, sehingga $V'=4\pi r^2r'$. Maka $r'=36\pi/(4\pi\cdot9)=1$ cm/detik.

**9.** $x^2+y^2=100$, sehingga pada $x=6$ diperoleh $y=8$ (tinggi positif). Diferensiasi terhadap waktu $2xx'+2yy'=0$. Jadi $y'=-(6/8)(0{,}2)=-0{,}15$ m/detik; tanda negatif berarti ujung atas turun.

**10.** 

```math
v(t)=3t^2-12t+9=3(t-1)(t-3),
\qquad a(t)=6t-12.
```

Kecepatan nol pada $t=1,3$. Ia positif sebelum 1, negatif antara 1 dan 3, positif sesudah 3. Posisi $s(0)=0,s(1)=4,s(3)=0,s(4)=4$. Jarak total $4+4+4=12$ m, perpindahan $4$ m.

**11.** Dari $200=100e^{4k}$, $k=\ln2/4$. Untuk 800, $e^{kt}=8$, sehingga $t=\ln8/k=12$. Model berasumsi laju pertumbuhan relatif konstan; fasilitas atau sumber daya terbatas dapat mengubahnya.

**12.** $L(t)=50+10t$, $E(t)=50e^{(\ln2)t/5}$. Pada $t=10$, $L=150$, $E=200$. Kedua model memenuhi dua titik, tetapi prediksi di luar titik berbeda.

## 6. Pembahasan C

**13.** $L=9+1/18$. Pada $[81,82]$, $|f''(x)|=1/(4x^{3/2})\le1/(4\cdot729)=1/2916$. Batas sisa $1/5832$. Jadi $\sqrt{82}$ berada dalam interval berpusat $9+1/18$ dengan radius $1/5832$.

**14.** MVT memberi batas perubahan $6(0{,}1)=0{,}6$. Sisa linear dibatasi $8(0{,}1)^2/2=0{,}04$. Kedua batas adalah besaran berbeda.

**15.** Untuk $x,y\in[-4,4]$, $|x^2-y^2|\le8|x-y|$. Di seluruh real, ambil $x=y+1$, rasio selisih $|2y+1|$ dapat dibuat sebesar mungkin. Jadi konstanta Lipschitz global tidak tersedia.

**16.** Bagi $[x,y]$ menjadi $n$ bagian sama panjang; jumlahkan ketaksamaan Hölder dan gunakan segitiga: $|f(y)-f(x)|\le nC(|y-x|/n)^2=C|y-x|^2/n$. Limit nol memaksa sama. Jika domain hanya $\{0,1\}$, tidak tersedia titik pembagi; fungsi identitas di dua titik itu memenuhi ketaksamaan eksponen 2 dengan konstanta 1 tanpa konstan.

**17.** Tangen pada tebakan $x_n$: $0=(x_n^2-17)+2x_n(x_{n+1}-x_n)$. Maka $x_{n+1}=(x_n+17/x_n)/2$. Dari 4, $x_1=(4+17/4)/2=33/8$. Kemudian

```math
x_2=\tfrac12(33/8+136/33)=2177/528.
```

**18.** $N(0)=0-2/(-2)=1$, $N(1)=1-1/1=0$. Iterasi berulang, bukan konvergen. Namun $f(-2)=-2$, $f(-1)=3$, maka IVT menjamin akar di $(-2,-1)$. Kegagalan metode bukan bukti ketiadaan akar.

## 7. Pembahasan D

**19.** Konstanta $k=\ln2/10$ per menit. Model $T(t)=25+60e^{-kt}$. Pada 20 menit, selisih tinggal $60/4=15$, sehingga $T(20)=40$ C. Laju $T'(20)=-k(40-25)=-3\ln2/2$ derajat Celsius per menit.

**20.** Ambil $u=y-5$, $u'=-u/3$, $u(0)=9$. Maka $y(t)=5+9e^{-t/3}$. Differensiasi memberi $y'=-3e^{-t/3}=-(y-5)/3$. Fungsi menurun menuju 5, tanpa melewatinya untuk waktu nonnegatif.

**21.** $\omega=5$. Solusi $q=A\cos(5t)+B\sin(5t)$. Nilai awal memberi $A=2$, $5B=-5$, sehingga $q(t)=2\cos(5t)-\sin(5t)$. Periode $2\pi/5$.

**22.** Selisih $w$ dari dua solusi dengan kondisi awal sama memenuhi persamaan homogen, dengan $w(0)=w'(0)=0$. 
Definisikan $E=(w')^2+25w^2$. Turunannya $E'=2w'(w''+25w)=0$. Maka $E$ konstan nol oleh MVT. Karena kedua suku tidak negatif, $w=0$.

**23.** Model asal $L(t)=2+2t$. Model $R(t)=2+2t+t(t-1)(t-2)$ juga melalui ketiga titik. Nilai prediksi pada waktu lain berbeda; data terbatas tidak membuktikan fungsi unik.

**24.** Tidak. Ambil $f(x)=10^{-7}(x-100)$ dan perkiraan $x=0$. Residu $|f(0)|=10^{-5}$, tetapi galat akar 100. Jika akar $r$ dan $|f'(t)|\ge m\gt 0$ pada interval antara $x,r$, MVT memberi $|f(x)|=|f'(c)||x-r|\ge m|x-r|$, sehingga $|x-r|\le |f(x)|/m$. Batas bawah turunan yang valid dan letak akar perlu diketahui.

## 8. Pembahasan tantangan

**T1.** Kendala $xy=A$ dengan $x\gt 0$, $y=A/x$. Keliling $P(x)=2(x+A/x)$. $P'=2(1-A/x^2)$ negatif sebelum $\sqrt A$, positif sesudah. Keliling menuju tak hingga pada ujung nol dan tak hingga, sehingga minimum global pada $x=y=\sqrt A$.

**T2.** Karena $f(r)=0$, MVT memberi $f(x)=f'(c)(x-r)$ untuk suatu $c$ di antara $x,r$. Maka galat Newton

```math
N(x)-r=(x-r)\frac{f'(x)-f'(c)}{f'(x)}.
```

Dari kontinuitas $f'$ dan $f'(r)\ne0$, pilih radius sehingga $|f'(t)-f'(r)|\le|f'(r)|/8$ untuk semua $t$ dalam radius. Maka pembilang rasio paling banyak $|f'(r)|/4$, penyebut setidaknya $7|f'(r)|/8$, sehingga galat baru dibatasi $(2/7)|x-r|$. Iterasi tetap dalam radius dan galat menuju nol.

Jika tambahan batas $|f''|\le K$ berlaku, sisa linearisasi sekitar $x$ menuju $r$ dibatasi $K|x-r|^2/2$. Karena $|f'(x)|\ge m$, galat baru dibatasi $K|x-r|^2/(2m)$.

**T3.** Misalkan posisi $s(t)$ meter pada $[0,4]$ detik dengan $s(4)-s(0)=2$ dan $s'(0)=s'(4)=0$. Normalisasikan

```math
u(\tau)=\frac{s(4\tau)-s(0)}2,\qquad 0\le\tau\le1.
```

Maka $u(0)=0,u(1)=1,u'(0)=u'(1)=0$ dan $u''(\tau)=8s''(4\tau)$.

Andaikan $|u''(\tau)|\lt 4$ pada setiap titik interior. MVT pada $u'$ antara 0 dan $\tau$ memberi $|u'(\tau)|\lt 4\tau$. MVT antara $\tau$ dan 1 memberi $|u'(\tau)|\lt 4(1-\tau)$.

Pada $[0,1/2]$, fungsi $F(\tau)=u(\tau)-2\tau^2$ memiliki turunan negatif di interior. Maka MVT memberi $F(1/2)\lt F(0)$, yakni $u(1/2)\lt 1/2$. Pada $[1/2,1]$, fungsi $G(\tau)=u(\tau)+2(1-\tau)^2$ juga memiliki turunan negatif di interior. Maka $G(1)\lt G(1/2)$, yakni $u(1/2)\gt 1/2$. Kontradiksi.

Jadi ada setidaknya satu titik interior dengan $|u''(\tau)|\ge4$. Kembalikan satuan ke posisi asli: $|s''(4\tau)|\ge4/8=0{,}5$ m/detik kuadrat.

Sumber R4 juga meminta bentuk ketat. Bila kita mengandaikan $|u''|\le4$, ketaksamaan yang sama memberi $u(1/2)\le1/2$ dan $u(1/2)\ge1/2$. Persamaan memaksa kedua fungsi pembantu monoton tadi konstan pada masing-masing paruh. Maka $u'(\tau)=4\tau$ sebelum tengah dan $u'(\tau)=4(1-\tau)$ sesudah tengah. Turunan kiri dan kanan $u'$ berbeda di tengah, bertentangan dengan dua kali diferensiabilitas. Dengan demikian ada titik dengan percepatan mutlak bahkan lebih besar dari $0{,}5$ dalam hipotesis ini.

**T4.** Energi $E=(q')^2+\omega^2q^2$. Turunan

```math
E'=2q'(q''+\omega^2q).
```

Pada model tanpa redaman, $E'=0$ sehingga energi konstan. Untuk model redaman, relasi memberi $q''+\omega^2q=-cq'$, maka

```math
E'=-2c(q')^2\le0.
```

Dengan MVT, energi tidak meningkat pada interval. Jika $q'$ tidak nol pada suatu titik, laju energi pada titik itu negatif. Ini menunjukkan sifat model tanpa menyelesaikan ODE secara umum.

## 9. Gerbang penguasaan dan sumber

Minimal 77/96 dan minimal 17/24 pada tiap kelompok. Tantangan opsional tidak menutupi kekurangan kelompok. Bila beberapa soal optimisasi gagal, ulangi kandidat dan bukti global terlebih dahulu. Bila soal Newton atau galat gagal, ulangi perbedaan residu dan galat serta hipotesis MVT.

Kredit sumber aktual: R4 Michael Spivak, *Calculus*, Ch7 pp122–132; Ch9–11 pp149–229, khususnya problems36–37 p210 (Lipschitz), problem42 p211 (percepatan), problems45–46 pp211–212 (Rolle berulang), Ch15 pp303–323 (harmonik), Ch18 pp339–362 (pertumbuhan, ODE). R3 Thompson–Gardner VII–XV hlm.79–183 dan pendahuluan terkait model. R7 VIII §3 hlm.427–433 OCR aktual tentang aturan dan optimisasi geometris. Seluruh soal dibuat orisinal dari konsep, dengan pembuktian dan data baru; metode Newton diturunkan dari definisi tangen dan MVT.

[Kembali ke peta Calculus I](README.md).
