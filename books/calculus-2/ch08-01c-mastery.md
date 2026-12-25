# Bab 8.1 C — Evaluasi panjang kurva, kelengkungan dan orbit

Kurva bukan sekadar gambar grafik fungsi. Parameter dapat menggambarkan lintasan yang melewati titik lebih dari sekali; panjang adalah akumulasi speed, sedangkan kelengkungan mengukur perubahan arah tangent terhadap panjang lintasan. Dalam orbit, luas sapuan dan momentum sudut menautkan kalkulus dengan geometri.

## 1. Petunjuk

Empat kelompok utama, enam soal masing-masing. Nyatakan domain parameter dan apakah kurva regular. Pada kurva polar, perhatikan arah dan interval. Pada orbit, gunakan model ideal central force dengan posisi tidak di pusat, bukan klaim tentang seluruh gerak planet nyata.

## 2. Soal utama

### A — Parameter dan panjang

**A1.** Untuk $c(t)=(3\cos t,3\sin t)$, $0\le t\le\pi$, hitung velocity, speed dan length.

**A2.** Untuk $c(t)=(t^2,t^3)$, identifikasi parameter yang membuat kurva tidak regular. Hitung panjang pada $0\le t\le1$.

**A3.** Hitung panjang grafik $y=\frac23x^{3/2}$ pada $0\le x\le3$.

**A4.** Jika $c(t)$ regular pada $[a,b]$, dan $\phi$ adalah reparameterisasi $C^1$ menaik dengan $\phi(\alpha)=a,\phi(\beta)=b$, buktikan panjang invariant.

**A5.** Kurva sama dengan $c(t)=(2\cos t,2\sin t)$, pertama pada $[0,2\pi]$ dan kedua pada $[0,4\pi]$. Apakah panjang parametrik kedua sama dengan panjang gambar geometris yang pertama?

**A6.** Untuk $c(t)=(t,\ln\cosh t)$, temukan ekspresi integral panjang pada $[0,1]$. Tidak wajib mengevaluasi elementer.

### B — Polar, arclength dan unit speed

**B1.** Buktikan formula speed polar $ds/d\theta=\sqrt{r^2+(r')^2}$ pada kurva regular yang diparametrisasi oleh $\theta$.

**B2.** Hitung panjang spiral $r=e^\theta$ pada $0\le\theta\le1$.

**B3.** Hitung panjang cardioid $r=1+\cos\theta$ pada satu putaran $0\le\theta\le2\pi$.

**B4.** Untuk astroid $c(t)=(a\cos^3t,a\sin^3t)$, $a\gt 0$, hitung panjang seperempat pertama $0\le t\le\pi/2$.

**B5.** Buat parameter unit-speed untuk garis $c(t)=(1,2)+t(3,4)$ dengan $t\in[0,2]$.

**B6.** Buktikan bahwa jika $T(s)$ unit tangent yang terdiferensialkan terhadap panjang busur, maka $T'(s)$ tegak lurus terhadap $T(s)$.

### C — Kelengkungan

**C1.** Hitung kelengkungan lingkaran radius $R\gt 0$ dengan parameter sudut.

**C2.** Hitung signed curvature grafik $y=x^2$ dengan orientasi arah $x$ meningkat. Berapa curvature magnitude pada $x=0$?

**C3.** Untuk parabola $y=x^2$, tentukan pusat lingkaran oskulasi di $x=0$.

**C4.** Pada kurva $c(t)=(t,t^3)$, hitung curvature di $t=0$. Apakah kurva merupakan garis lurus?

**C5.** Untuk ellipse $c(t)=(a\cos t,b\sin t)$ dengan $a,b\gt 0$, hitung curvature pada $t=0$ dan $t=\pi/2$.

**C6.** Untuk catenary $y=a\cosh(x/a)$, $a\gt 0$, tentukan curvature pada vertex $x=0$.

### D — Geometri orbit dan central acceleration

**D1.** Definisikan $c(t)=r(t)(\cos\theta(t),\sin\theta(t))$ dengan $r\gt 0$. Turunkan $\det(c,c')=r^2\theta'$.

**D2.** Untuk lintasan $c(t)=(2\cos t,3\sin t)$, buktikan momentum sudut per satuan massa (determinant posisi dan velocity) konstan. Berapa laju area sapuan?

**D3.** Jika $c''(t)$ selalu sejajar $c(t)\ne0$, buktikan $\det(c,c')$ konstan. Apa syarat agar ini dapat ditafsirkan sebagai laju area sapuan positif?

**D4.** Orbit polar $r(\theta)=\ell/(1+e\cos\theta)$ dengan $\ell\gt 0$, $0\le e\lt 1$. Tentukan radius minimum dan maksimum serta angular momentum bila $\theta'=M/r^2$.

**D5.** Untuk orbit lingkaran radius $R$ di bawah percepatan $\|c''\|=\mu/R^2$ menuju pusat, hitung periode $T$ dan hubungan $T^2/R^3$, $\mu\gt 0$.

**D6.** Mengapa proof inverse-square conic memakai $\theta$ sebagai parameter membutuhkan $M\ne0$? Apa yang terjadi pada gerak radial dengan $M=0$?

## 3. Tantangan opsional

**T1.** Turunkan formula planar curvature $\kappa=|\det(c',c'')|/\|c'\|^3$ dari unit tangent dan speed pada kurva regular.

**T2.** Turunkan pusat lingkaran oskulasi grafik $y=f(x)$ di titik dengan $f''(x)\ne0$:

```math
C=\left(x-\frac{f'(x)(1+f'(x)^2)}{f''(x)},
f(x)+\frac{1+f'(x)^2}{f''(x)}\right).
```

Jelaskan tanda dan arti ketika $f''=0$.

**T3.** Untuk inverse-square acceleration $c''=-\mu e_r/r^2$, $r\gt 0$ dan $M=r^2\theta'\ne0$, turunkan orbit conic $r(1+e\cos(\theta-\theta_0))=M^2/\mu$. Jelaskan asumsi perubahan parameter.

**T4.** Untuk orbit ellipse dengan fokus di pusat force, semisumbu mayor $a$ dan minor $b$, parameter semilatus rectum $\ell=b^2/a$, buktikan $T^2=4\pi^2a^3/\mu$ dari laju area dan $M^2=\mu\ell$.

## 4. Pembahasan A

**A1.** Velocity $c'=(-3\sin t,3\cos t)$, speed $3$. Panjang $\int_0^\pi3dt=3\pi$.

**A2.** Velocity $(2t,3t^2)$ nol hanya saat $t=0$, sehingga tidak regular di sana. Pada $[0,1]$, speed $t\sqrt{4+9t^2}$. Integral dengan $u=4+9t^2$, $du=18t\,dt$, memberi

```math
L=\frac{13^{3/2}-8}{27}.
```

Meskipun endpoint velocity nol, length melalui integral speed tetap terdefinisi.

**A3.** $y'=\sqrt x$, sehingga length

```math
L=\int_0^3\sqrt{1+x}\,dx
=\frac23(4^{3/2}-1)=\frac{14}{3}.
```

**A4.** $\widetilde c(u)=c(\phi(u))$, maka $\widetilde c'(u)=c'(\phi(u))\phi'(u)$. Karena $\phi$ menaik dan $C^1$, $\phi'\ge0$.

```math
\int_\alpha^\beta\|\widetilde c'(u)\|du
=\int_\alpha^\beta\|c'(\phi(u))\|\phi'(u)du
=\int_a^b\|c'(t)\|dt.
```

Untuk parameter menurun, absolute speed membuat length tetap positif dengan batas dibalik. Jika tidak one-to-one dan lintasan diulang, multiplicity dapat mengubah panjang parametrik.

**A5.** Speed dua. Length pertama $4\pi$, length kedua $8\pi$, meski gambar geometris yang ditelusuri sama. Yang kedua melintasi lingkaran dua kali.

**A6.** Turunan $\ln\cosh t$ adalah $\tanh t$, jadi

```math
L=\int_0^1\sqrt{1+\tanh^2t}\,dt.
```

Kurva regular karena komponen pertama velocity satu.

## 5. Pembahasan B

**B1.** Tulis $c(\theta)=r(\theta)e_r(\theta)$; $e_r=(\cos\theta,\sin\theta)$, $e_\theta=(-\sin\theta,\cos\theta)$. Turunan $c'=r'e_r+re_\theta$. Kedua unit vector ortogonal, sehingga $\|c'\|=\sqrt{(r')^2+r^2}$.

**B2.** $r'=e^\theta$. Speed $\sqrt2e^\theta$. Panjang $\sqrt2(e-1)$.

**B3.** $r'=-\sin\theta$. Kuadrat speed

```math
(1+\cos\theta)^2+\sin^2\theta=2+2\cos\theta=4\cos^2(\theta/2).
```

Speed $2|\cos(\theta/2)|$. Pecah di $\theta=\pi$ (cusp). Integral length $2\int_0^{2\pi}|\cos(\theta/2)|d\theta=8$.

**B4.** Pada kuadran pertama, $c'=(-3a\cos^2t\sin t,3a\sin^2t\cos t)$. Speed $3a\sin t\cos t$, nonnegatif pada interval. Length $\frac{3a}{2}[\sin^2t]_0^{\pi/2}=3a/2$. Endpoint cusp memiliki speed nol tetapi length finite. Total empat kuadran $6a$.

**B5.** Speed $\sqrt{3^2+4^2}=5$, sehingga $s=5t$ dengan $s\in[0,10]$. Reparameterisasi

```math
c(s)=(1,2)+\frac{s}{5}(3,4).
```

Turunannya $(3/5,4/5)$ bernorma satu.

**B6.** Karena $\langle T,T\rangle=1$, diferensiasi terhadap $s$ memberi $2\langle T',T\rangle=0$. Jadi $T'$ ortogonal terhadap $T$. Besar $T'$ mengukur kelengkungan.

## 6. Pembahasan C

**C1.** Untuk $c(t)=(R\cos t,R\sin t)$, $\|c'\|=R$, $|\det(c',c'')|=R^2$. Formula curvature memberi $R^2/R^3=1/R$.

**C2.** Pada orientasi $x$ meningkat, signed curvature $\kappa_s=f''/(1+f'^2)^{3/2}=2/(1+4x^2)^{3/2}$. Di nol bernilai dua, jadi magnitude dua.

**C3.** Di $(0,0)$, tangent horizontal, normal utama ke atas dan curvature positif dua. Radius oskulasi $1/2$. Pusat $(0,1/2)$.

**C4.** $c'=(1,3t^2)$ dan $c''=(0,6t)$. Curvature $6|t|/(1+9t^4)^{3/2}$; di nol sama nol. Namun $y=x^3$ bukan garis; curvature nol pada titik tertentu tidak berarti seluruh kurva lurus.

**C5.** $c'=(-a\sin t,b\cos t)$, $c''=(-a\cos t,-b\sin t)$. Determinan $ab$, speed $\sqrt{a^2\sin^2t+b^2\cos^2t}$. Maka $\kappa(0)=a/b^2$, $\kappa(\pi/2)=b/a^2$. Ketika $a=b=R$, kembali $1/R$.

**C6.** $y'=\sinh(x/a)$, $y''=\cosh(x/a)/a$. Di nol $y'=0,y''=1/a$. Curvature $1/a$, radius $a$.

## 7. Pembahasan D

**D1.** Dengan $e_r,e_\theta$ sebagaimana B1, $c'=r'e_r+r\theta'e_\theta$. Determinan

```math
\det(c,c')=rr'\det(e_r,e_r)+r^2\theta'\det(e_r,e_\theta)=r^2\theta'.
```

Karena $\det(e_r,e_\theta)=1$.

**D2.** $c'=(-2\sin t,3\cos t)$. Determinan $6(\cos^2t+\sin^2t)=6$. Area sapuan bertanda berpacu $M/2=3$ per satuan waktu. Untuk lintasan ini arah positif, sehingga area sapuan tanpa hitungan overlap per interval pendek juga tiga per satuan waktu.

**D3.** Aturan turunan determinant memberi

```math
\frac{d}{dt}\det(c,c')=\det(c',c')+\det(c,c'')=\det(c,c'')=0.
```

Karena $c''$ sejajar dengan $c$. Jika $M\gt 0$, $r\gt 0$, maka $\theta'\gt 0$: sapuan area bertanda positif. Bila $M\lt 0$, orientasi terbalik, besar laju sapuan $|M|/2$. Untuk membicarakan luas region yang tidak dihitung berulang, batasi interval sudut atau nyatakan multiplicity.

**D4.** Denominator terbesar $1+e$ pada $\theta=0$, terkecil $1-e$ pada $\theta=\pi$. Jadi $r_{\min}=\ell/(1+e)$, $r_{\max}=\ell/(1-e)$. Dari D1, $\det(c,c')=r^2\theta'=M$ tepat konstan.

**D5.** Gerak lingkaran dengan angular speed konstan $\omega$ memiliki percepatan radial magnitude $R\omega^2$. Persamaan $R\omega^2=\mu/R^2$ memberi $\omega^2=\mu/R^3$. Periodenya $T=2\pi/|\omega|$, sehingga

```math
\frac{T^2}{R^3}=\frac{4\pi^2}{\mu}.
```

**D6.** Karena $\theta'=M/r^2$, jika $M=0$ maka $\theta'=0$ pada bagian lintasan dengan $r\gt 0$. Sudut konstan dan posisi bergerak radial pada satu garis/arah. Perubahan parameter dari $t$ ke $\theta$ tidak invertible dan pembagian oleh $M$ tidak sah. Proof conic nondegenerate yang memakai sudut tidak mencakup kasus ini; bukan alasan untuk mengabaikan gerak radial dari dinamika.

## 8. Pembahasan tantangan

**T1.** Misalkan $v=\|c'\|\gt 0$, $T=c'/v$ dan $ds/dt=v$. Maka

```math
\frac{dT}{ds}=\frac1v\left(\frac{c''}{v}-\frac{c'v'}{v^2}\right).
```

Tangent $T$ satuan, sehingga $dT/ds$ ortogonal terhadapnya. Dalam bidang, magnitude vektor yang ortogonal pada $T$ sama dengan $|\det(T,dT/ds)|$. Determinan dengan suku yang searah $c'$ nol, menyisakan

```math
\kappa=\frac{|\det(c',c'')|}{v^3}.
```

Syarat regular menjamin pembagian dengan speed sah.

**T2.** Untuk orientasi $x$ meningkat, unit tangent $T=(1,f')/\sqrt{1+f'^2}$. Normal kiri $N=(-f',1)/\sqrt{1+f'^2}$. Signed curvature $\kappa_s=f''/(1+f'^2)^{3/2}$. Pusat oskulasi adalah $c+N/\kappa_s$ untuk $\kappa_s\ne0$, sehingga

```math
C=(x,f(x))+\frac{1+f'^2}{f''}(-f',1).
```

Ini formula yang diminta. Tanda $\kappa_s$ memilih sisi pusat, radius geometris $1/|\kappa_s|$. Bila $f''=0$ di titik tersebut, curvature nol; tidak ada pusat oskulasi berhingga dengan radius $1/0$.

**T3.** Karena gaya central, $M=\det(c,c')=r^2\theta'$ konstan. Dengan $M\ne0$, $\theta'$ tidak nol dan dapat dipakai sebagai parameter lokal pada interval tanpa tabrakan pusat. Tulis $D(\theta)=c'(t(\theta))$. Aturan rantai memberi

```math
D'(\theta)=\frac{c''}{\theta'}=-\frac{\mu}{M}e_r(\theta).
```

Integralkan terhadap $\theta$:

```math
D(\theta)=\frac{\mu}{M}e_\theta(\theta)+w,
```

karena $e_\theta'=-e_r$, dengan $w$ vektor konstan. Maka

```math
M=\det(re_r,D)
=r\left(\frac{\mu}{M}+\det(e_r,w)\right).
```

Besaran $\det(e_r,w)$ adalah kombinasi sinus dan cosine, dapat ditulis $(\mu/M)e\cos(\theta-\theta_0)$ dengan $e\ge0$ melalui fase tetap. Setelah dikalikan $M/\mu$,

```math
r(1+e\cos(\theta-\theta_0))=M^2/\mu.
```

Ini polar form conic pada bagian domain yang radiusnya positif. Jika $M=0$ atau terjadi $r=0$, pembuktian tersebut tidak sah. Kasus orbit tertutup $e\lt 1$ berbeda dari parabolic/hyperbolic branch; tidak semua inverse-square orbit adalah elips.

**T4.** Area ellipse $\pi ab$. Karena laju sapuan $|M|/2$, dalam satu periode nonoverlap,

```math
\pi ab=\frac{|M|T}{2}
\quad\Longrightarrow\quad
T=\frac{2\pi ab}{|M|}.
```

Dari hubungan inverse-square conic $M^2=\mu\ell=\mu b^2/a$, kuadrat periode

```math
T^2=\frac{4\pi^2a^2b^2}{\mu b^2/a}
=\frac{4\pi^2a^3}{\mu}.
```

Ini Kepler third law pada model dua-benda ideal dengan pusat tetap dan konstanta $\mu$ yang diberikan. Tidak memasukkan perturbasi, hambatan, atau fenomena lain.

## 9. Gerbang penguasaan dan kredit

Target minimal 77/96 dan 17/24 per kelompok. Jika tidak mencatat regularity dan orientation, ulangi definisi parameter sebelum menghitung curvature. Jika gagal orbit, kembali ke determinant dan polar area sebelum mengubah parameter.

Kredit R6 Zegarelli Ch9 hlm.215–217, R4 Spivak Ch12 Appendix hlm.244–252, Ch17 hlm.330–338 dan Ch19 hlm.388–398, R3 Thompson–Gardner XXII–XXIII hlm.249–275, R5b Korman §7.3 hlm.268–276. Semua soal dan solusi orisinal. Geometri differential surfaces dan principal normal curvature secara penuh tetap pada bab lanjut.
