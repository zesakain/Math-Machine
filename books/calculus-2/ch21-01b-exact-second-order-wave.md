# Bab 21.1 B — Persamaan eksak, osilator, dan persamaan gelombang

**Cakupan:** CII21.06–10. Prasyarat: aturan rantai dan diferensial total, integral, persamaan diferensial biasa orde satu, aljabar bilangan kompleks, dan turunan parsial.

**Sumber:** R3, Silvanus P. Thompson, edisi revisi Martin Gardner, *Calculus Made Easy* (1998), Bab XVI hlm. 184–190 (terutama contoh 4 hlm. 187), Bab XXI hlm. 242–248 (contoh 4–8); R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 15 hlm. 328–338, terutama klasifikasi hlm. 328–330. Solusi umum orde dua dan pembuktian gelombang dengan data awal diperluas secara mandiri. R6 memberikan pengantar klasifikasi orde dua, bukan pembuktian lengkap metode akar karakteristik. Semua contoh dan soal berikut merupakan pengembangan baru.

## CII21.06 — Persamaan diferensial eksak dan potensial

### Mulai dari fungsi dua variabel

Misalkan $U(x,y)=x^2+xy+2y^2$. Diferensial totalnya adalah

```math
dU=(2x+y)\,dx+(x+4y)\,dy.
```

Jika $U(x,y)$ dijaga tetap, perubahan sepanjang kurva harus memenuhi $dU=0$. Dengan kata lain, bila kurva diberikan oleh $y=y(x)$,

```math
(2x+y)+(x+4y)y'=0.
```

Di sini persamaan diferensial bukan sekadar resep menghitung turunan. Ia memberitahu bahwa titik pada kurva bergerak tanpa mengubah nilai $U$.

**Istilah.** Kata *eksak* berakar pada Latin *exactus*, sesuatu yang ditentukan secara tepat. Dalam konteks ini, suatu bentuk diferensial disebut eksak ketika benar-benar merupakan diferensial dari satu fungsi.

Fungsi tersebut disebut fungsi potensial. Kata *potensial* berasal dari Latin *potentia*, kemampuan atau daya. Nama ini tidak berarti setiap potensial adalah energi fisik; secara matematis ia hanyalah fungsi skalar yang turunannya menghasilkan komponen bentuk diferensial.

### Definisi

Pada domain terbuka $D\subseteq\mathbb R^2$, misalkan $M,N$ fungsi kelas $C^1$ (turunan pertama kontinu). Persamaan berbentuk

```math
M(x,y)\,dx+N(x,y)\,dy=0.
```

Bentuk di ruas kiri eksak jika terdapat $U:D\to\mathbb R$ dengan $U_x=M$ dan $U_y=N$.

Jika $U$ demikian ada, setiap kurva terdiferensialkan $\gamma(t)=(x(t),y(t))$ memenuhi

```math
\frac{d}{dt}U(x(t),y(t))=M(x(t),y(t))x'(t)+N(x(t),y(t))y'(t).
```

Maka kurva adalah solusi parametrik persamaan eksak tepat ketika $U$ konstan sepanjang kurva. Untuk solusi berbentuk grafik $y(x)$, gantikan $x'(t)=1$. Kurva level $U=C$ mungkin mempunyai cabang ganda atau titik yang tidak merupakan grafik lokal. Di titik dengan $U_y=N\ne0$, teorema fungsi implisit memberi grafik lokal $y(x)$; jika $N=0$ dan $M\ne0$, kita mungkin lebih baik memakai grafik $x(y)$.

### Syarat turunan silang

Karena $M,N$ kelas $C^1$, fungsi potensial yang ada otomatis $C^2$. Kesamaan turunan campuran memberi syarat perlu

```math
M_y=N_x.
```

Apakah syarat ini juga cukup? Di persegi panjang terbuka, jawabannya ya. Pilih $(x_0,y_0)\in D$ dan definisikan

```math
U(x,y)=\int_{x_0}^x M(s,y_0)\,ds+\int_{y_0}^y N(x,t)\,dt.
```

Kedua lintasan lurus tetap dalam persegi panjang. Turunan terhadap $y$ langsung memberi $U_y=N(x,y)$.

Turunan terhadap $x$ memberi

```math
U_x=M(x,y_0)+\int_{y_0}^y N_x(x,t)\,dt.
```

Gunakan syarat $N_x=M_y$ dan teorema dasar kalkulus:

```math
U_x=M(x,y_0)+M(x,y)-M(x,y_0)=M(x,y).
```

Jadi bentuk eksak. Pada domain terhubung, potensial unik hingga konstanta: jika $U$ dan $V$ memiliki gradien sama, maka turunan $U-V$ sepanjang setiap lintasan mulus sepotong-sepotong adalah nol. Hubungkan dua titik dalam domain, maka nilainya sama. Untuk domain tidak terhubung, konstanta dapat berbeda pada setiap komponen.

### Metode praktis mencari potensial

Selesaikan

```math
(3x^2+2xy)\,dx+(x^2+4y)\,dy=0.
```

Langkah 1. Periksa turunan silang: $M_y=2x=N_x$. Domain seluruh bidang.

Langkah 2. Integrasikan $M$ terhadap $x$ dengan $y$ diperlakukan tetap:

```math
U=x^3+x^2y+g(y).
```

Konstanta integrasi boleh merupakan fungsi $y$, sebab turunan parsial terhadap $x$ menganggap $y$ tetap.

Langkah 3. Cocokkan $U_y=x^2+g'(y)=x^2+4y$, sehingga $g'(y)=4y$. Ambil $g(y)=2y^2$.

Langkah 4. Solusi implisit:

```math
x^3+x^2y+2y^2=C.
```

Jika $y(1)=0$, maka $C=1$. Pada titik itu, $N=1\ne0$, sehingga terdapat grafik lokal yang sah.

Jangan mengintegrasikan $M$ dan $N$ masing-masing lalu menjumlahkan secara buta. Suku yang sama dapat dihitung dua kali, seperti $xy$ pada $M=y$, $N=x$. Potensial yang benar adalah $xy+C$, bukan $2xy+C$.

### Domain berlubang: syarat lokal belum tentu global

Pada $D=\mathbb R^2\setminus\{(0,0)\}$, pertimbangkan

```math
M=-\frac{y}{x^2+y^2},\qquad
N=\frac{x}{x^2+y^2}.
```

Hitung turunan silang: keduanya $(y^2-x^2)/(x^2+y^2)^2$. Tetapi tidak ada potensial real global pada $D$.

Ambil kurva lingkaran $\gamma(t)=(\cos t,\sin t)$ untuk $0\le t\le2\pi$. Integral bentuk sepanjang kurva adalah

```math
\int_0^{2\pi}
\left[(-\sin t)(-\sin t)+(\cos t)(\cos t)\right]dt=2\pi.
```

Jika bentuk itu eksak, integral tertutup harus $U(\gamma(2\pi))-U(\gamma(0))=0$. Kontradiksi.

Pada setengah bidang $x\gt 0$, potensialnya $\arctan(y/x)$. Periksa langsung kedua turunannya. Pada seluruh domain berlubang, sudut terus berubah satu putaran meskipun titik awal dan akhir sama. Ini menjelaskan hambatan global.

**Domain terhubung sederhana.** Istilah *simply connected* berarti, secara intuitif, setiap loop dapat dikontraksikan ke titik tanpa keluar dari domain. Pada domain terbuka terhubung sederhana di bidang, bentuk $C^1$ dengan $M_y=N_x$ memiliki potensial global.

Alasan: integral pada loop invarian terhadap deformasi kurva. Untuk deformasi halus $H(s,t)=(X(s,t),Y(s,t))$ dari loop, diferensiasi integral lintasan terhadap $s$ menghasilkan suku batas $[MX_s+NY_s]_{t=0}^{t=1}$ (nol karena loop tertutup) dan integral yang mengandung faktor $N_x-M_y$ (nol). Deformasi sepotong halus memenuhi hasil sama dengan membagi interval. Untuk kontraksi kontinu, aproksimasi kisi dapat dibuat dalam domain terbuka, karena citra kontraksi kompak mempunyai lingkungan kecil masih di dalam domain; gunakan segitiga kecil/persegi panjang yang potensial lokalnya sudah dibuktikan. Jadi integral loop sama dengan integral loop konstan, yakni nol. Definisikan $U(p)$ sebagai integral dari titik dasar ke $p$; setiap dua lintasan berbeda membentuk loop, sehingga nilainya tidak bergantung lintasan. Segmen kecil horizontal atau vertikal memberi $U_x=M$, $U_y=N$.

Dalam penerapan pemula, persegi panjang atau domain konveks biasanya sudah cukup. Jangan hanya melihat kesamaan turunan silang lalu mengabaikan domain.

## CII21.07 — Faktor integrasi dan interval yang sah

### Mengubah bentuk non-eksak

Faktor integrasi adalah fungsi $\mu(x,y)$ yang bila dikalikan ke seluruh bentuk membuatnya eksak:

```math
(\mu M)_y=(\mu N)_x.
```

Agar persamaan awal dan persamaan baru ekuivalen di domain yang dipakai, $\mu$ harus terdefinisi dan tidak nol di sana. Bila faktor nol, persamaan baru dapat kehilangan informasi. Bila faktor tak terdefinisi, persamaan baru hanya berlaku pada domain terbatas.

Tidak ada jaminan bahwa semua persamaan mempunyai faktor sederhana yang hanya bergantung pada satu variabel. Tetapi ada dua tes praktis.

### Faktor yang hanya bergantung pada $x$

Andaikan $\mu=\mu(x)$ dan $N\ne0$ pada domain. Aturan produk menghasilkan

```math
\mu M_y=\mu' N+\mu N_x.
```

Setelah membagi dengan $\mu N$,

```math
\frac{\mu'}\mu=\frac{M_y-N_x}{N}.
```

Jika ruas kanan memang hanya fungsi $x$, sebut $p(x)$, maka

```math
\mu(x)=\exp\left(\int p(x)\,dx\right).
```

Konstanta skalar tak nol tidak memengaruhi eksakitas.

**Contoh.** Pada $x\gt 0$, selesaikan

```math
(2x+4xy)\,dx+x^2\,dy=0.
```

Kita punya $M_y=4x$, $N_x=2x$, sehingga $(M_y-N_x)/N=2/x$. Faktor $\mu=x^2$.

Bentuk baru:

```math
(2x^3+4x^3y)\,dx+x^4\,dy=0.
```

Potensialnya $U=x^4/2+x^4y$, sehingga

```math
y=\frac{C}{x^4}-\frac12.
```

Rumus berlaku juga pada $x\lt 0$ sebagai interval terpisah. Pada $x=0$, persamaan awal mempunyai kedua koefisien nol. Kita tidak dapat mengklaim keluarga di atas mencakup setiap perpanjangan melalui titik itu. Jika grafik $y$ kontinu melintasi nol, $C$ pada kedua sisi harus nol karena $C/x^4$ tak berbatas bila $C\ne0$; solusi konstan $-1/2$ memang memenuhi persamaan awal.

### Faktor yang hanya bergantung pada $y$

Andaikan $\mu=\mu(y)$ dan $M\ne0$. Aturan produk memberi

```math
\mu' M+\mu M_y=\mu N_x,
\qquad
\frac{\mu'}\mu=\frac{N_x-M_y}{M}.
```

Jika ruas kanan hanya fungsi $y$, ambil

```math
\mu(y)=\exp\left(\int\frac{N_x-M_y}{M}\,dy\right).
```

**Contoh.** Di daerah $y\gt 0$, selesaikan

```math
y^2\,dx+(5xy+y)\,dy=0.
```

Di sini $M_y=2y$, $N_x=5y$, sehingga $(N_x-M_y)/M=3/y$. Faktor $\mu=y^3$. Potensial bentuk baru:

```math
U=xy^5+\frac{y^5}{5}.
```

Solusi implisitnya $y^5(x+1/5)=C$. Periksa kedua turunan $U_x=y^5$ dan $U_y=5xy^4+y^4$. Di luar $y=0$, faktor tak nol.

Mengapa tidak membagi persamaan awal langsung dengan $y$ dan lupa nol? Karena kurva $y(x)=0$ juga solusi persamaan awal: kedua koefisien nol sepanjang kurva. Faktor baru $\mu=y^3$ nol di sana dan tidak memberi ekuivalensi yang cukup untuk analisis perpanjangan. Catat cabang nol secara terpisah.

### Hubungan dengan faktor integrasi linear orde satu

Persamaan $y'+p(x)y=q(x)$ dapat ditulis $(p(x)y-q(x))dx+dy=0$. Di sini $N=1$, sehingga rasio untuk faktor $x$ langsung $p(x)$. Rumus yang diperoleh sama dengan metode orde satu sebelumnya.

Bila $N$ kadang nol, syarat rasio hanyalah metode pencarian pada daerah $N\ne0$. Faktor yang didapat mungkin tetap membuat bentuk eksak di domain lebih besar. Verifikasi ulang melalui aturan produk, bukan dengan membagi di titik nol.

**Contoh degenerasi.** Bentuk $y\,dx+2x\,dy$ tidak eksak, sebab $M_y=1$ dan $N_x=2$. Faktor $\mu(y)=y$ membuat $y^2\,dx+2xy\,dy=d(xy^2)$. Pada $y\ne0$ ekuivalen. Pada $y=0$ bentuk baru nol sebagai kovektor, sedangkan bentuk awal $2x\,dy$ tidak nol jika $x\ne0$. Persamaan baru tidak boleh digunakan sendirian untuk memutuskan semua arah tangensi di titik itu.

**Pemeriksaan sumber.** R3 hlm. 242–243 menunjukkan tes silang dan pengali yang dipilih lewat pengalaman. Penyajian di sini menambahkan rumus untuk dua kelas pengali, pembuktian kecukupan pada domain yang tepat, serta pembatasan akibat nol dari faktor.

## CII21.08 — Persamaan linear homogen orde dua dengan koefisien konstan

### Bentuk dan istilah

Pertimbangkan

```math
ay''+by'+cy=0,\qquad a\ne0,
```

dengan $a,b,c$ konstanta real.

*Homogen* berarti ruas kanan nol; *linear* berarti operator $L[y]=ay''+by'+cy$ memenuhi $L[\alpha u+\beta v]=\alpha L[u]+\beta L[v]$. Orde adalah tingkat turunan tertinggi, yaitu dua. Bukan berarti pangkat $y$ adalah dua.

Setelah membagi dengan $a$, tulis

```math
y''+py'+qy=0,\qquad p=b/a,\ q=c/a.
```

Karena koefisien konstan, kita uji $y=e^{rt}$. Turunannya $re^{rt}$ dan $r^2e^{rt}$, sehingga

```math
L[e^{rt}]=(r^2+pr+q)e^{rt}.
```

Eksponensial tidak nol, jadi solusi eksponensial muncul dari akar polinom karakteristik $r^2+pr+q=0$. Istilah *karakteristik* menunjuk pada ciri yang menentukan perilaku bentuk solusi.

### Akar real berbeda

Jika akar $r_1\ne r_2$ real, kedua eksponensial adalah solusi. Mengapa semua solusi memiliki bentuk gabungan keduanya?

Faktorkan operator menggunakan $D=d/dt$:

```math
(D-r_1)(D-r_2)y=0.
```

Definisikan $v=(D-r_2)y$. Maka $v'=r_1v$, sehingga $v=Ke^{r_1t}$.

Persamaan $y'-r_2y=Ke^{r_1t}$ dapat dikalikan $e^{-r_2t}$ dan diintegrasikan:

```math
(e^{-r_2t}y)'=Ke^{(r_1-r_2)t}.
```

Karena akar berbeda, integrasinya memberi

```math
y(t)=A e^{r_1t}+B e^{r_2t}.
```

Ini bukan sekadar tebakan: setiap solusi harus memenuhi faktorisasi dan langkah integral tadi, sehingga keluarga tersebut lengkap.

**Contoh.** $y''-y'-6y=0$ memiliki akar $3,-2$. Untuk $y(0)=1$, $y'(0)=8$, tulis $A+B=1$ dan $3A-2B=8$. Diperoleh $A=2$, $B=-1$.

Jadi $y=2e^{3t}-e^{-2t}$.

### Akar real berulang

Jika $r_1=r_2=r$, maka $(D-r)^2y=0$. Dengan $v=y'-ry$, diperoleh $v=Ke^{rt}$. Faktor integrasi memberi

```math
(e^{-rt}y)'=K,\qquad y(t)=(A+Bt)e^{rt}.
```

Suku $te^{rt}$ dibutuhkan karena dua salinan $e^{rt}$ tidak independen.

Contoh: $y''+6y'+9y=0$ memiliki akar $-3$ berulang. Data $y(0)=2$, $y'(0)=1$ memberi $A=2$, $B-3A=1$, maka $B=7$. Solusi $(2+7t)e^{-3t}$.

### Akar kompleks konjugat

Jika diskriminan $p^2-4q\lt 0$, akar $\alpha\pm i\beta$ dengan $\beta\gt 0$. Faktorisasi operator atas $\mathbb C$ memberikan semua solusi kompleks sebagai gabungan dua eksponensial berbeda (pembuktian sama karena integral eksponensial kompleks sepanjang $t$ real sah dengan diferensiasi langsung).

Untuk memperoleh solusi real, gunakan Euler:

```math
y(t)=e^{\alpha t}(A\cos\beta t+B\sin\beta t),
\qquad A,B\in\mathbb R.
```

Bentuk ini lengkap: dua eksponensial konjugat membentang ruang solusi kompleks, dan realitas memaksa koefisien berpasangan konjugat; ekuivalen dengan $A,B$ real.

**Contoh.** $y''+4y'+13y=0$ mempunyai akar $-2\pm3i$. Data $y(0)=1$ dan $y'(0)=4$ memberi $A=1$ serta $-2A+3B=4$, sehingga $B=2$.

Solusi $e^{-2t}(\cos3t+2\sin3t)$.

### Bukti keunikan data awal dan kasus degenerasi

Untuk data $y(t_0)=y_0$, $y'(t_0)=v_0$, kita dapat menggeser waktu sehingga $t_0=0$.

- Akar real berbeda: matriks dua data awal adalah $\begin{pmatrix}1&1\\r_1&r_2\end{pmatrix}$, determinannya $r_2-r_1\ne0$.
- Akar berulang: matriks $\begin{pmatrix}1&0\\r&1\end{pmatrix}$, determinan satu.
- Akar kompleks: matriks $\begin{pmatrix}1&0\\\alpha&\beta\end{pmatrix}$, determinan $\beta\ne0$.

Jadi tepat satu pilihan konstanta memenuhi setiap pasangan data awal real.

Bila $a=0$ pada persamaan semula, persamaannya bukan orde dua. Bila $q=0$, salah satu akar nol, dan eksponensialnya adalah fungsi konstan satu. Bila $p=q=0$, akar nol berulang menghasilkan $A+Bt$, tepat seperti integrasi $y''=0$ dua kali.

**Catatan sumber.** R3 hlm. 243 menyebut contoh orde dua dengan kata *degree*. Istilah tepat di sini adalah orde. Hlm. 245 memilih substitusi hiperbolik setelah integrasi energi $y''=n^2y$; bila konstanta energi tertentu negatif atau nol, substitusi tunggal itu tidak mencakup semua kasus. Faktorisasi operator di atas tetap berlaku untuk semua data awal. Hlm. 246, bentuk akar pada kondisi $a=0$ dalam contoh osilator masih bergantung tanda koefisien kekakuan; bila positif ia sinusoidal, bukan pertumbuhan eksponensial real. Diskriminan memilih bentuk yang benar.

## CII21.09 — Osilator, redaman, dan energi

### Model massa–pegas

Bayangkan massa $m\gt 0$ bergerak pada satu garis dari posisi setimbang. Misalkan $y(t)$ adalah simpangan, $k\gt 0$ kekakuan pegas, dan $c\ge0$ koefisien redaman linear.

Hukum Newton dengan gaya pegas $-ky$ dan gaya redaman $-cy'$ memberi

```math
my''+cy'+ky=0.
```

Di sini $m$ berkaitan dengan inersia, $k$ dengan gaya per panjang, dan $c$ dengan gaya per kecepatan. Jika satuan SI dipakai, $m$ kilogram, $k$ newton per meter dan $c$ newton detik per meter. Semua suku mempunyai satuan gaya.

Model ini menganggap pegas linear, redaman proporsional dengan kecepatan, dan tidak ada gaya luar. Ia bukan deskripsi universal untuk benda besar, gesekan kering, atau deformasi nonlinear.

**Istilah.** Osilasi berasal dari Latin *oscillare*, berayun atau bergetar. Redaman mengurangi amplitudo gerak karena energi mekanik dilepaskan. Frekuensi sudut adalah laju fase dalam radian per satuan waktu.

### Sistem tanpa redaman

Untuk $c=0$, tetapkan $\omega_0=\sqrt{k/m}\gt 0$. Solusi:

```math
y(t)=A\cos(\omega_0t)+B\sin(\omega_0t).
```

Dengan $y(0)=y_0$ dan $y'(0)=v_0$,

```math
A=y_0,\qquad B=\frac{v_0}{\omega_0}.
```

Amplitudo $\sqrt{A^2+B^2}$ dan periode $2\pi/\omega_0$ untuk solusi nonkonstan. Solusi nol memiliki setiap periode positif, sehingga tidak mempunyai periode positif terkecil.

**Contoh.** $m=2$, $k=18$, $y_0=2$, $v_0=-3$. Maka $\omega_0=3$ dan $y=2\cos3t-\sin3t$. Amplitudo $\sqrt5$ meter jika simpangan dalam meter.

### Energi

Energi mekanik model adalah

```math
E(t)=\frac12m(y')^2+\frac12ky^2.
```

Diferensiasi dan gunakan persamaan gerak:

```math
E'=y'(my''+ky)=-c(y')^2\le0.
```

Untuk $c=0$, energi konstan. Untuk $c\gt 0$, energi tidak bertambah, tetapi $E'$ dapat nol pada titik balik tempat kecepatan nol.

Pada interval waktu,

```math
E(t_2)-E(t_1)=-c\int_{t_1}^{t_2}(y')^2\,dt.
```

Jika solusi bukan nol dan $c\gt 0$, integral positif untuk setiap interval panjang positif: jika integral nol, kontinuitas membuat $y'=0$ sepanjang interval; persamaan lalu memaksa $y=0$ dan keunikan membuat seluruh solusi nol. Maka energi benar-benar menurun antara waktu berbeda untuk solusi nontrivial.

### Tiga klasifikasi redaman

Definisikan $\gamma=c/(2m)$ dan $\omega_0=\sqrt{k/m}$. Akar karakteristik adalah

```math
r=-\gamma\pm\sqrt{\gamma^2-\omega_0^2}.
```

1. **Redaman kurang (underdamped)** jika $0\lt c\lt 2\sqrt{mk}$. Akar $-\gamma\pm i\omega_d$, dengan $\omega_d=\sqrt{\omega_0^2-\gamma^2}$. Solusi berosilasi dengan selubung amplitudo yang turun eksponensial.

```math
y=e^{-\gamma t}(A\cos\omega_dt+B\sin\omega_dt).
```

2. **Redaman kritis** jika $c=2\sqrt{mk}$. Akar berulang $-\gamma$, solusi $(A+Bt)e^{-\gamma t}$.
3. **Redaman berlebih (overdamped)** jika $c\gt 2\sqrt{mk}$. Dua akar negatif berbeda, solusi gabungan dua eksponensial yang meluruh.

Perhatikan bahwa pada redaman kurang, gerak tidak periodik sungguhan sebab amplitudonya berubah. Besaran $2\pi/\omega_d$ adalah selang antara dua fase osilasi yang setara, bukan periode fungsi $y(t)$.

Pada redaman kritis dan berlebih, solusi nonnol memiliki paling banyak satu nol: untuk akar berulang, nol berasal dari faktor linear $A+Bt$; untuk akar berbeda, bagi dengan salah satu eksponensial positif dan selesaikan $Ae^{(r_1-r_2)t}+B=0$, dengan eksponensial monoton. Tidak ada osilasi berulang mengelilingi titik setimbang.

Ketiga kasus dengan $c\gt 0$ menuju nol bersama kecepatannya ketika $t\to\infty$, terlihat langsung dari bentuk solusi. Klaim ini lebih kuat daripada sekadar $E'\le0$, yang sendiri tidak cukup untuk membuktikan $E\to0$.

**Contoh numerik.** Ambil $m=1,k=25$.

- $c=6$: $\gamma=3$, $\omega_d=4$, akar $-3\pm4i$.
- $c=10$: $\gamma=5$, akar berulang $-5$.
- $c=26$: $\gamma=13$, akar $-13\pm12$, yakni $-1,-25$.

Ketiga sistem menggunakan pegas sama tetapi respons transien berbeda.

### Mengapa integrasi energi saja tidak cukup?

Pada sistem tanpa redaman, $E$ konstan memberi $(y')^2=\omega_0^2(A^2-y^2)$. Jika mengambil akar kuadrat dengan tanda positif saja, kita kehilangan separuh lintasan saat kecepatan negatif serta kesulitan pada titik balik. Solusi trigonometrik lengkap dan data awal menyelesaikan masalah tanda tersebut.

Jika $c\lt 0$, model justru memasukkan energi ($E'\ge0$). Itu bukan redaman pasif. Jika $k\lt 0$, energi potensial tidak lagi positif dan klasifikasi stabilitas di atas tidak berlaku. Jelaskan asumsi sebelum memberi interpretasi fisik.

## CII21.10 — Persamaan gelombang dan karakteristik d'Alembert

### Dari gerak satu koordinat ke medan

Untuk tali ideal atau medan skalar satu dimensi, besaran $u(x,t)$ bergantung pada posisi $x$ dan waktu $t$. Persamaan gelombang homogen:

```math
u_{tt}=v^2u_{xx},\qquad v\gt 0.
```

Konstanta $v$ adalah kecepatan rambat (panjang per waktu). Satuan kedua ruas sama karena $v^2$ mengubah satuan turunan ruang kedua menjadi turunan waktu kedua.

Persamaan ini adalah persamaan diferensial parsial (PDP), bukan persamaan diferensial biasa: terdapat dua variabel bebas. Kita membahas solusi klasik $C^2$ pada seluruh garis ruang dan waktu, tanpa kondisi batas dinding.

**Istilah.** *Karakteristik* adalah kurva khas yang mengorganisasi propagasi suatu PDP. Nama rumus d'Alembert menghormati Jean le Rond d'Alembert (1717–1783).

### Gelombang berjalan

Jika $F,G$ kelas $C^2$ pada $\mathbb R$, maka

```math
u(x,t)=F(x-vt)+G(x+vt)
```

adalah solusi.

Bukti:

```math
u_{xx}=F''(x-vt)+G''(x+vt),
```

```math
u_{tt}=v^2F''(x-vt)+v^2G''(x+vt).
```

Faktor $v^2$ persis yang dibutuhkan.

Untuk $F(x-vt)$, jika $x-vt$ konstan, grafik bentuk bergerak ke kanan dengan laju $v$. Untuk $G(x+vt)$, posisi bergerak ke kiri dengan laju yang sama.

Jika $F(s)=e^{-s^2}$, puncak $F(x-vt)$ berada pada $x=vt$. Jika $G(s)=\cos s$, setiap pola fase $x+vt$ bergerak ke kiri. Setelah dua gelombang dijumlah, pergeseran bentuk tunggal tidak otomatis berlaku karena ada dua arah.

### Pembuktian semua solusi klasik

Tidak cukup memeriksa satu keluarga solusi. Kita perlu menunjukkan bahwa di seluruh bidang $(x,t)$ tidak ada solusi klasik selain keluarga tersebut.

Ganti koordinat:

```math
\xi=x-vt,\qquad \eta=x+vt.
```

Pemetaan invertibel karena $v\gt 0$,

```math
x=\frac{\xi+\eta}{2},\qquad
t=\frac{\eta-\xi}{2v}.
```

Tulis $u(x,t)=U(\xi,\eta)$. Aturan rantai memberi

```math
\partial_x=\partial_\xi+\partial_\eta,\qquad
\partial_t=-v\partial_\xi+v\partial_\eta.
```

Maka, menggunakan kesamaan turunan campuran,

```math
u_{xx}=U_{\xi\xi}+2U_{\xi\eta}+U_{\eta\eta},
```

```math
u_{tt}=v^2(U_{\xi\xi}-2U_{\xi\eta}+U_{\eta\eta}).
```

Substitusi ke PDP menyisakan $-4v^2U_{\xi\eta}=0$, sehingga $U_{\xi\eta}=0$.

Pada seluruh bidang, $U_\xi$ tidak bergantung pada $\eta$. Integrasikan terhadap $\xi$:

```math
U(\xi,\eta)=F(\xi)+G(\eta).
```

Sebagai bukti eksplisit, pilih nilai dasar $\eta=0$. Dari $U_{\xi\eta}=0$, $U_\xi(\xi,\eta)=U_\xi(\xi,0)$. Jadi $U(\xi,\eta)-U(\xi,0)$ konstan terhadap $\xi$, sama dengan $U(0,\eta)-U(0,0)$. Ambil $F(\xi)=U(\xi,0)$, $G(\eta)=U(0,\eta)-U(0,0)$.

Pada domain terbuka yang lebih rumit, kesimpulan ini berlaku lokal pada persegi panjang dalam koordinat baru. Kesimpulan global memerlukan geometri domain yang mendukung pengintegrasian tersebut.

### Data awal dan rumus d'Alembert

Diberikan simpangan awal $f(x)$ dan kecepatan awal $g(x)$,

```math
u(x,0)=f(x),\qquad u_t(x,0)=g(x).
```

Andaikan $f\in C^2(\mathbb R)$ dan $g\in C^1(\mathbb R)$. Dari bentuk umum,

```math
F(x)+G(x)=f(x),\qquad
-vF'(x)+vG'(x)=g(x).
```

Turunkan persamaan pertama:

```math
F'+G'=f'.
```

Selesaikan sistem dua persamaan untuk turunan:

```math
F'=\frac12f'-\frac{g}{2v},\qquad
G'=\frac12f'+\frac{g}{2v}.
```

Dengan antiturunan $H'=g$, didapat $F=f/2-H/(2v)+C_1$, $G=f/2+H/(2v)+C_2$ dengan $C_1+C_2=0$ dari simpangan awal. Maka konstanta saling hilang, menghasilkan

```math
u(x,t)=\frac{f(x-vt)+f(x+vt)}2+
\frac1{2v}\int_{x-vt}^{x+vt}g(s)\,ds.
```

Ini rumus d'Alembert. Karena setiap solusi klasik mempunyai bentuk dua gelombang berjalan dan data menentukan gabungannya, solusi klasik seluruh garis unik.

**Verifikasi data.** Pada $t=0$, bagian rata-rata menjadi $f(x)$, integral nol. Turunan terhadap $t$ bagian rata-rata adalah $v(-f'(x-vt)+f'(x+vt))/2$; pada nol kedua turunan saling menghapus. Turunan integral menggunakan dua batas yang bergerak, memberi $(g(x+vt)+g(x-vt))/2$ dan pada nol sama dengan $g(x)$.

**Contoh.** Jika $v=2$, $f(x)=x^2$, $g(x)=3$, maka

```math
u(x,t)=x^2+4t^2+3t.
```

Periksa $u_{tt}=8=4u_{xx}$; data $u(x,0)=x^2$, $u_t(x,0)=3$.

Jika $g=0$, solusi adalah rata-rata dua profil awal yang bergerak ke kiri dan kanan. Jika $f=0$, solusi adalah integral kecepatan awal pada interval yang panjangnya bertambah $2vt$.

### Domain pengaruh dan pembatasan model

Untuk $t\ge0$, nilai $u(x,t)$ hanya bergantung pada $f$ di kedua ujung $x\pm vt$ dan $g$ di interval antara keduanya. Jika perubahan data berada di luar interval itu, perubahan tersebut belum memengaruhi titik $(x,t)$.

Ini adalah kecepatan rambat hingga. Tidak sama dengan kecepatan vertikal $u_t(x,t)$ dari simpangan tali.

Pada tali terbatas $0\le x\le L$, kondisi batas misalnya $u(0,t)=u(L,t)=0$ diperlukan. Formula seluruh garis tidak otomatis memenuhi syarat ini. Refleksi ganjil dan periodisasi bisa digunakan untuk kondisi batas tertentu dengan syarat kompatibilitas data, tetapi pembahasan lengkap berada di kajian PDP lanjutan.

Untuk data yang tidak terdiferensialkan (misalnya profil berbentuk sudut), formula masih dapat memberi fungsi kontinu, namun tidak otomatis menghasilkan solusi klasik $C^2$. Solusi lemah memerlukan definisi dan teori lain.

**Kaitan sumber.** R3 Bab XVI hlm. 187 memberikan verifikasi dua profil berjalan melalui aturan rantai; Bab XXI hlm. 246–247 memberi perubahan koordinat dan interpretasi gerak. Pembuktian klasifikasi solusi, data awal, keunikan, dan domain pengaruh di sini mengisi rincian yang belum disediakan oleh teks sumber. R6 Bab 15 menyebut PDP sebagai kelas berbeda, bukan sumber metode d'Alembert lengkap.

## Latihan bertahap

### A — Potensial dan domain (1–10)

1. Tentukan apakah $(4x+3y)\,dx+(3x+2y)\,dy=0$ eksak, dan cari potensial.
2. Cari potensial $(e^x\cos y)\,dx-(e^x\sin y)\,dy$.
3. Selesaikan $(2xy+y^2)\,dx+(x^2+2xy)\,dy=0$.
4. Apakah $(x^2+2y)\,dx+(x+y^2)\,dy$ eksak?
5. Temukan potensial $(1/x+y)\,dx+x\,dy$ pada komponen $x\gt 0$ dan $x\lt 0$.
6. Untuk persamaan $(2x+2y)\,dx+(2x+6y)\,dy=0$, pilih konstanta yang sesuai dengan $y(1)=1$.
7. Berikan syarat titik pada $U(x,y)=x^2+y^2$ agar kurva level dapat ditulis lokal sebagai $y(x)$.
8. Hitung integral bentuk $(-y\,dx+x\,dy)/(x^2+y^2)$ pada lingkaran radius $3$ berorientasi berlawanan arah jarum jam.
9. Buktikan bahwa potensial pada domain terhubung unik hingga konstanta.
10. Cari potensial bentuk $y\,dx+x\,dy$ pada seluruh bidang melalui rumus integral persegi panjang berpusat dasar $(1,2)$, dengan normalisasi $U(1,2)=0$.

### B — Faktor integrasi (11–20)

11. Cari faktor $\mu(x)$ dan solusi $(3xy+x)\,dx+x^2\,dy=0$ pada $x\gt 0$.
12. Cari faktor $\mu(y)$ dan solusi $y\,dx+3x\,dy=0$ pada $y\gt 0$.
13. Cari faktor $\mu(x)$ untuk $(y+xy)\,dx+x\,dy=0$ pada $x\gt 0$ dan selesaikan.
14. Cari faktor $\mu(y)$ untuk $y^2\,dx+(4xy+2y)\,dy=0$ pada $y\gt 0$.
15. Tulis $y'+3y/x=x$ dalam bentuk diferensial, dan selesaikan pada $x\gt 0$.
16. Pada $x\gt 0$, selesaikan $(2y-x)\,dx+x\,dy=0$.
17. Pada $y\gt 0$, selesaikan $y\,dx+(2x+y^2)\,dy=0$.
18. Tunjukkan cabang solusi yang hilang bila $y\,dx+2x\,dy=0$ dibagi dengan $y$.
19. Apakah pengali konstan tak nol dapat membuat bentuk tidak eksak menjadi eksak? Buktikan.
20. Periksa apakah $(y^2+x)\,dx+(x^2+y)\,dy$ memenuhi tes faktor hanya $x$ atau hanya $y$ pada $x,y\gt 0$.

### C — Akar karakteristik dan data awal (21–30)

21. Selesaikan $y''-5y'+6y=0$.
22. Selesaikan $y''+7y'+12y=0$ dengan $y(0)=2$, $y'(0)=-7$.
23. Selesaikan $y''-8y'+16y=0$ dengan $y(0)=0$, $y'(0)=1$.
24. Selesaikan $y''+2y'+10y=0$.
25. Selesaikan $4y''+4y'+5y=0$.
26. Selesaikan $y''+3y'=0$ dengan $y(0)=2$, $y'(0)=6$.
27. Selesaikan $y''=0$ dengan $y(2)=1$, $y'(2)=-4$.
28. Verifikasi langsung $y=(1+3t)e^{-2t}$ memenuhi $y''+4y'+4y=0$.
29. Jika $r$ akar berulang polinom $P(s)=s^2+ps+q$, buktikan $te^{rt}$ memenuhi PDB dengan substitusi derivatif.
30. Mengapa $y=e^{t}$ sebagai satu-satunya tebakan tidak lengkap untuk $y''-2y'+y=0$?

### D — Osilator dan energi (31–40)

31. Massa $m=3$, pegas $k=75$ tanpa redaman. Tentukan $\omega_0$ dan periode solusi nonnol.
32. Dengan $m=1,k=16,c=0$, $y_0=3,v_0=8$, tentukan solusi dan amplitudo.
33. Untuk $m=2,k=8,c=0$, $y_0=1,v_0=3$, hitung energi.
34. Untuk $m=1,k=9,c=4$, klasifikasikan redaman dan frekuensi sudut osilasi.
35. Tentukan redaman kritis $c$ jika $m=2,k=50$.
36. Untuk $m=1,k=4,c=5$, tentukan akar dan klasifikasi.
37. Untuk $m=2,k=18,c=12$, $y_0=1,v_0=0$, tentukan solusi.
38. Untuk osilator teredam dengan $c=3$ dan $y'(t_*)=-2$, tentukan $E'(t_*)$.
39. Apakah energi osilator tanpa redaman dapat nol bila posisi awal tidak nol? Jelaskan.
40. Untuk $m=1,k=1,c=-2$, hitung akar dan jelaskan mengapa bukan redaman pasif.

### E — Gelombang (41–50)

41. Verifikasi $u(x,t)=\sin(x-5t)$ memenuhi persamaan gelombang dengan laju lima.
42. Tentukan arah rambat $u(x,t)=e^{-(x+3t)^2}$ dan posisi puncak saat $t=2$.
43. Cari solusi $v=1$, $f(x)=\cos x$, $g=0$.
44. Cari solusi $v=3$, $f=0$, $g(x)=2x$.
45. Cari solusi $v=2$, $f(x)=x$, $g(x)=4$.
46. Jika $u=F(x-vt)$ dan $f(x)=x^2$, kecepatan awal apa yang diperlukan?
47. Tentukan interval data awal yang dapat memengaruhi $u(7,2)$ jika $v=3$.
48. Apakah $u(x,t)=\cos x\cos(2t)$ memenuhi persamaan gelombang dengan $v=1$? Jika tidak, tentukan $v\gt 0$ yang sesuai.
49. Cari solusi untuk $v=1$, $f(x)=0$, $g(x)=\cos x$.
50. Jika $f(x)=1$, $g(x)=0$, apakah rumus d'Alembert seluruh garis otomatis memenuhi kondisi batas tali $u(0,t)=0$? Jelaskan.

## Pembahasan latihan

### A

1. $M_y=3=N_x$. Integrasi $M$ memberi $2x^2+3xy+h(y)$, lalu $h'=2y$. Potensial $U=2x^2+3xy+y^2$.
2. Turunan silang $-e^x\sin y$ sama. $U=e^x\cos y$ memberi kedua komponen.
3. $M_y=2x+2y=N_x$. $U=x^2y+xy^2$; solusi $x^2y+xy^2=C$.
4. Tidak. $M_y=2$, sedangkan $N_x=1$.
5. $M_y=1=N_x$. $U=\ln|x|+xy$, dengan konstanta bebas terpisah pada kedua komponen.
6. $U=x^2+2xy+3y^2$. Pada $(1,1)$ nilainya enam, jadi $C=6$.
7. $U_y=2y$. Bila $y\ne0$, teorema fungsi implisit memberi grafik lokal. Pada $(\pm r,0)$ dengan $r\gt 0$, lingkaran memiliki singgung vertikal dan tidak merupakan satu grafik $y(x)$ lokal di sekitar titik itu. Level nol hanya satu titik, bukan kurva reguler.
8. Parametrisasi $(x,y)=(3\cos t,3\sin t)$. Bentuk menjadi $dt$ sepanjang lintasan, sehingga integral $2\pi$.
9. Selisih dua potensial memiliki gradien nol. Sepanjang lintasan antara dua titik, aturan rantai memberi perubahan nol; domain terbuka terhubung dapat dihubungkan dengan lintasan poligonal. Maka selisih konstan.
10. $\int_1^x2\,ds+\int_2^y x\,dt=2(x-1)+x(y-2)=xy-2$. Nilainya nol pada $(1,2)$.

### B

11. Rasio $(3x-2x)/x^2=1/x$, maka $\mu=x$. Potensial $x^3y+x^3/3$, jadi $y=C/x^3-1/3$.
12. Rasio $(3-1)/y=2/y$, maka $\mu=y^2$. Potensial $xy^3$, sehingga $xy^3=C$.
13. Rasio $(1+x-1)/x=1$, sehingga $\mu=e^x$. Potensial $xe^xy$, jadi $y=C/(xe^x)$.
14. Rasio $(4y-2y)/y^2=2/y$, jadi $\mu=y^2$. Potensial $xy^4+y^4/2$.
15. $(3y/x-x)\,dx+dy=0$. Faktor $x^3$. Integrasi $(x^3y)'=x^4$ memberi $x^3y=x^5/5+C$, atau $y=x^2/5+C/x^3$.
16. Rasio $(2-1)/x=1/x$. Faktor $x$. Potensial $x^2y-x^3/3$, sehingga $y=x/3+C/x^2$.
17. Rasio $(2-1)/y=1/y$. Faktor $y$. Potensial $xy^2+y^4/4$, jadi $xy^2+y^4/4=C$.
18. $y=0$ adalah grafik solusi persamaan awal karena $dy/dx=0$ dan $y=0$. Pembagian dengan $y$ tidak terdefinisi sepanjang grafik ini.
19. Tidak. Untuk konstanta $k\ne0$, $(kM)_y-(kN)_x=k(M_y-N_x)$. Jika selisih semula tidak identik nol, selisih baru juga tidak identik nol.
20. Rasio faktor $x$ adalah $2(y-x)/(x^2+y)$. Turunannya terhadap $y$ adalah $2(x^2+x)/(x^2+y)^2\gt 0$, jadi bergantung pada $y$. Rasio faktor $y$ adalah $2(x-y)/(y^2+x)$ dan turunannya terhadap $x$ adalah $2(y^2+y)/(y^2+x)^2\gt 0$, jadi bergantung pada $x$. Kedua tes gagal.

### C

21. Akar $2,3$; $y=Ae^{2t}+Be^{3t}$.
22. Akar $-3,-4$. $A+B=2$, $-3A-4B=-7$, maka $A=B=1$. Solusi $e^{-3t}+e^{-4t}$.
23. Akar empat berulang. $y=(A+Bt)e^{4t}$, $A=0$, $B=1$, jadi $te^{4t}$.
24. Akar $-1\pm3i$. Solusi $e^{-t}(A\cos3t+B\sin3t)$.
25. Bagi dengan empat: $r^2+r+5/4=0$. Akar $-1/2\pm i$. Solusi $e^{-t/2}(A\cos t+B\sin t)$.
26. Akar nol dan $-3$. $y=A+Be^{-3t}$. Kecepatan awal $-3B=6$ memberi $B=-2$, maka $A=4$.
27. $y=A+B(t-2)$; dari data $A=1$, $B=-4$.
28. $y'=(1-6t)e^{-2t}$ dan $y''=(-8+12t)e^{-2t}$. Jumlah $y''+4y'+4y=e^{-2t}[(-8+12t)+(4-24t)+(4+12t)]=0$.
29. Untuk $y=te^{rt}$, $y'=(1+rt)e^{rt}$, $y''=(2r+r^2t)e^{rt}$. Maka $L[y]=e^{rt}[(2r+p)+tP(r)]$. Akar berulang memenuhi $P(r)=P'(r)=0$, sehingga hasil nol.
30. Akar satu berulang; $te^t$ juga solusi dan bukan kelipatan konstan $e^t$. Untuk data awal $y(0)=0,y'(0)=1$, tidak ada kelipatan $e^t$ yang sesuai, tetapi $te^t$ sesuai.

### D

31. $\omega_0=\sqrt{75/3}=5$. Periode $2\pi/5$.
32. $\omega_0=4$, $A=3$, $B=8/4=2$. Solusi $3\cos4t+2\sin4t$, amplitudo $\sqrt{13}$.
33. $E(0)=(2/2)3^2+(8/2)1^2=13$. Karena tanpa redaman, nilai tetap 13.
34. $\gamma=2$, $\omega_0=3$, sehingga $\gamma\lt \omega_0$; redaman kurang. $\omega_d=\sqrt{9-4}=\sqrt5$.
35. $c=2\sqrt{2\cdot50}=20$.
36. $r^2+5r+4=0$, akar $-1,-4$; redaman berlebih.
37. Bagi persamaan dengan dua: $r^2+6r+9=0$, akar berulang $-3$. $A=1$ dan $B-3=0$, maka $y=(1+3t)e^{-3t}$.
38. $E'=-3(-2)^2=-12$ dalam satuan energi per waktu.
39. Tidak jika $m,k\gt 0$. Suku potensial awal $ky_0^2/2\gt 0$, sehingga energi konstan positif.
40. $r^2-2r+1=(r-1)^2=0$. Solusi $(A+Bt)e^t$ bertumbuh untuk setiap solusi nonnol saat $t\to\infty$. $E'=2(y')^2\ge0$, bukan kehilangan energi pasif.

### E

41. $u_{xx}=-\sin(x-5t)$ dan $u_{tt}=-25\sin(x-5t)=25u_{xx}$.
42. Profil bergantung pada $x+3t$ dan berjalan ke kiri. Puncak terjadi saat $x+3t=0$, jadi $x=-6$ pada $t=2$.
43. $u=(\cos(x-t)+\cos(x+t))/2=\cos x\cos t$.
44. $u=(1/6)\int_{x-3t}^{x+3t}2s\,ds=((x+3t)^2-(x-3t)^2)/6=2xt$.
45. Rata-rata $f$ adalah $x$. Integral $4$ sepanjang interval berpanjang $4t$, dibagi empat, memberi $4t$. Solusi $x+4t$.
46. $F(x)=x^2$; $u_t(x,0)=-vF'(x)=-2vx$.
47. $[7-3\cdot2,7+3\cdot2]=[1,13]$; simpangan awal pada kedua ujung dan kecepatan awal sepanjang interval.
48. $u_{tt}=-4u$ dan $u_{xx}=-u$. Jadi diperlukan $v^2=4$, $v=2$, bukan satu.
49. $u=(1/2)[\sin(x+t)-\sin(x-t)]=\cos x\sin t$.
50. Solusi seluruh garis $u=1$, sehingga $u(0,t)=1\ne0$. Bahkan data awal tidak kompatibel dengan batas nol pada $x=0$.

## Evaluasi penguasaan

Masing-masing soal bernilai 4 poin. Total 40; sasaran 32.

1. Buktikan syarat cukup $M_y=N_x$ untuk bentuk $C^1$ pada persegi panjang dan tulis potensial eksplisit melalui integral.
2. Berikan contoh bentuk dengan turunan silang sama tetapi tanpa potensial global, serta pembuktian.
3. Turunkan dua tes faktor integrasi hanya $x$ dan hanya $y$. Nyatakan syarat nonnol.
4. Selesaikan $(6xy+3x^2)\,dx+x^2\,dy=0$ pada $x\gt 0$ dengan $y(1)=0$.
5. Buktikan bahwa faktor operator $(D-r_1)(D-r_2)$ menghasilkan keluarga solusi lengkap bila akar berbeda atau berulang.
6. Selesaikan $y''+6y'+25y=0$ dengan $y(0)=2$, $y'(0)=-2$.
7. Untuk massa–pegas $m=4,k=36,c=24$, klasifikasikan sistem, tentukan solusi jika $y_0=2,v_0=-1$, dan tunjukkan energi meluruh.
8. Buktikan secara aljabar jumlah nol solusi nontrivial redaman berlebih tidak lebih dari satu.
9. Turunkan persamaan $U_{\xi\eta}=0$ dari $u_{tt}=v^2u_{xx}$ menggunakan koordinat karakteristik. Buktikan semua solusi klasik pada seluruh bidang berwujud dua profil.
10. Tentukan solusi gelombang untuk $v=2$, $u(x,0)=x^2$, $u_t(x,0)=\sin x$, dan verifikasi PDP serta kedua data.

### Kunci evaluasi

1. Ambil titik dasar $(x_0,y_0)$ dan
```math
U=\int_{x_0}^xM(s,y_0)\,ds+\int_{y_0}^yN(x,t)\,dt.
```
   Turunan terhadap $y$ memberi $N$. Turunan terhadap $x$ memberi $M(x,y_0)+\int_{y_0}^yN_x(x,t)\,dt=M(x,y_0)+M(x,y)-M(x,y_0)=M(x,y)$. Kontinuitas turunan pertama dan domain persegi panjang memungkinkan langkah integral dan diferensiasi.
2. Gunakan $M=-y/(x^2+y^2)$ dan $N=x/(x^2+y^2)$ pada bidang berlubang. Turunan silang sama. Integral pada lingkaran satu putaran positif $2\pi$, padahal setiap bentuk eksak memiliki integral tertutup nol. Maka potensial global tidak ada.
3. Jika $\mu=\mu(x)$, syarat $(\mu M)_y=(\mu N)_x$ memberi $\mu'/\mu=(M_y-N_x)/N$ pada $N\ne0$. Jika $\mu=\mu(y)$, diperoleh $\mu'/\mu=(N_x-M_y)/M$ pada $M\ne0$. Bila masing-masing rasio bergantung pada variabel yang tepat, eksponensial antiturunannya merupakan pengali nonnol. Faktor harus terdefinisi dan nonnol agar ekuivalensi sah.
4. $(M_y-N_x)/N=(6x-2x)/x^2=4/x$, maka $\mu=x^4$. Potensial $U=x^6y+3x^7/7$. Data $y(1)=0$ memberi $C=3/7$. Jadi $y=3/(7x^6)-3x/7$.
5. Dengan $v=y'-r_2y$, persamaan memberi $v'=r_1v$ sehingga $v=Ke^{r_1t}$. Integrasi $(e^{-r_2t}y)'=Ke^{(r_1-r_2)t}$ memberi $Ae^{r_1t}+Be^{r_2t}$ bila berbeda, atau $(A+Bt)e^{rt}$ bila berulang. Setiap solusi mengikuti rangkaian langkah ekuivalen ini, dan semua fungsi hasil memenuhi persamaan. Ini membuktikan kelengkapan.
6. Akar $-3\pm4i$. $y=e^{-3t}(A\cos4t+B\sin4t)$. $A=2$, $-3A+4B=-2$, jadi $B=1$. Solusi $e^{-3t}(2\cos4t+\sin4t)$.
7. $c=2\sqrt{4\cdot36}=24$, redaman kritis. Akar $-c/(2m)=-3$. $A=2$, $B-3A=-1$ memberi $B=5$. Jadi $y=(2+5t)e^{-3t}$. $E'=-24(y')^2\le0$ dan $y,y'\to0$ sehingga energi menuju nol.
8. Untuk akar $r_1\ne r_2$ real negatif, bagi $y=Ae^{r_1t}+Be^{r_2t}$ dengan $e^{r_2t}\gt 0$. Nol sama dengan nol $Ae^{(r_1-r_2)t}+B$. Bila $A=0$, solusi nontrivial tidak punya nol. Bila $A\ne0$, fungsi ini monoton ketat dan memiliki paling banyak satu nol.
9. Definisikan $\xi=x-vt,\eta=x+vt$. Karena $v\gt 0$, transformasi invertibel. Dengan $\partial_x=\partial_\xi+\partial_\eta$ dan $\partial_t=v(-\partial_\xi+\partial_\eta)$, selisih $u_{tt}-v^2u_{xx}=-4v^2U_{\xi\eta}$. Maka $U_{\xi\eta}=0$, sehingga $U_\xi(\xi,\eta)=U_\xi(\xi,0)$. Integrasikan terhadap $\xi$ untuk memperoleh $U(\xi,\eta)=U(\xi,0)+U(0,\eta)-U(0,0)=F(\xi)+G(\eta)$. Transformasikan kembali.
10. Gunakan d'Alembert. Bagian simpangan awal $x^2+4t^2$. Bagian kecepatan awal:
```math
\frac14[-\cos s]_{x-2t}^{x+2t}
=\frac12\sin x\sin2t.
```
   Maka
```math
u=x^2+4t^2+\frac12\sin x\sin2t.
```
   $u_{tt}=8-2\sin x\sin2t$ dan $4u_{xx}=8-2\sin x\sin2t$. Pada nol, $u=x^2$ dan $u_t=8t+\sin x\cos2t$ memberi $\sin x$.

## Daftar periksa

- Saya membuktikan potensial melalui turunan silang, bukan hanya mengingat rumus.
- Saya memahami syarat domain dan mengapa loop di domain berlubang bisa menghambat potensial global.
- Saya memeriksa nol atau singularitas faktor integrasi sebelum menyatakan ekuivalensi.
- Saya dapat membuktikan keluarga solusi orde dua melalui faktorisasi, lalu memilih konstanta dari dua data awal.
- Saya menafsirkan redaman dengan satuan, asumsi fisik, diskriminan, serta hukum energi.
- Saya dapat memperoleh dua profil gelombang, menerapkan data awal, dan menjelaskan domain pengaruh.
- Saya tidak menganggap solusi seluruh garis otomatis memenuhi kondisi batas suatu tali terbatas.
