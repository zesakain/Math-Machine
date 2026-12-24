# Bab 11.1 B — Tangen, identitas penjumlahan dan matriks rotasi

**Sumber:** R1 Bab 11 §§4–6 hlm. 266–280 (hingga Bab 12). Tangen, cot/sec/csc, aplikasi pengukuran dan pantulan biliar, identitas penjumlahan/selisih, double/half/kelipatan sudut, hasil kali menjadi jumlah, model optimisasi dan seluruh matriks rotasi/dilatasi tak seragam.

## 1. Tangen dan fungsi reciprocal: definisi dengan domain

| Istilah | Etimologi | Arti |
|---|---|---|
| Tangen | Latin *tangere*, menyentuh. | Secara trigonometri sin x/cos x, berkaitan kemiringan garis yang memotong garis singgung lingkaran satuan. |
| Kotangen | *Complementary singgung*, tangen komplemen. | cos x/sin x; kebalikan tan ketika tan terdefinisi dan tak nol. |
| Sekan | Latin *secare*, memotong. | 1/cos x, hanya ketika cos x≠0. |
| Kosekan | *Complementary secant*. | 1/sin x, hanya ketika sin x≠0. |
| Asimtot | Yunani *asymptōtos*, tidak berimpit. | Garis yang didekati grafik dalam suatu limit; asimtot vertikal terjadi saat nilai fungsi tidak terbatas dekat absis tertentu. |
| Identitas | Latin *identitas*, kesamaan. | Persamaan yang benar untuk setiap masukan pada domain bersama. |
| Matriks | Latin *matriks*, induk/wadah. | Susunan bilangan menurut baris dan kolom; tindakan pada vektor kolom melalui hasil kali titik baris. |

Dari koordinat lingkaran satuan, definisikan tangen ketika $\cos x\ne0$:


```math
\tan x=\frac{\sin x}{\cos x}.
```


Jika sinar melewati $(a,b)\ne O$, sinusnya $b/r$ dan kosinusnya $a/r$. Jadi $\tan x=b/a$ jika $a\ne0$. Untuk sudut lancip dalam segitiga siku-siku, ini adalah rasio kaki depan terhadap kaki samping, bukan sisi miring.

Contoh: sinar melalui $(-3,4)$ mempunyai tangen $-4/3$. Sinar melalui $(6,-8)$ memberikan nilai yang sama karena kedua sinar berlawanan arah dan terletak pada garis yang sama. Sinar vertikal tidak mempunyai tangen yang terdefinisi, dan vektor nol bukan sinar.

Domain tangen adalah semua x real kecuali $x=\pi/2+k\pi$ (k bilangan bulat). Pada titik tersebut kosinus nol tetapi sinus bernilai $\pm1$. Tidak ada faktor yang dapat dibatalkan untuk menghindari pembagian dengan nol.

Tanda tangen positif di kuadran I dan III, negatif di II dan IV. Pada arah horizontal, $\tan0=\tan\pi=0$. Dari sifat sinus dan kosinus terhadap sudut negatif dan rotasi $\pi$, diperoleh


```math
\tan(-x)=-\tan x,\qquad \tan(x+\pi)=\tan x.
```


Periode positif terkecil adalah $\pi$, karena $\tan T=\tan0=0$ mengharuskan T kelipatan $\pi$.

**Hubungan dengan kemiringan garis.** Pada garis $y=mx$ yang melalui titik asal, $m=b/a$ adalah tangen sudut arah. Untuk garis $y=mx+c$, gunakan vektor arah $(1,m)$, bukan rasio dari sembarang titik ke titik asal.

Misalnya $y=-2x+5$ memiliki kemiringan -2. Titik $(1,3)$ memang berada di garis, tetapi rasio 3/1 bukan kemiringannya. Garis vertikal tidak memiliki kemiringan berhingga. Jika dua garis tidak vertikal saling tegak lurus, hasil kali kemiringannya -1, sebab $(1,m_1)\cdot(1,m_2)=1+m_1m_2=0$. Garis horizontal dan vertikal merupakan kasus terpisah.

Nilai istimewa:

- $\tan(\pi/6)=\sqrt3/3$.
- $\tan(\pi/4)=1$.
- $\tan(\pi/3)=\sqrt3$.
- $\tan0=0$; $\tan(\pi/2)$ tidak terdefinisi, bukan bilangan tak hingga.

Jika $\tan x=t$, maka $\sin x=t\cos x$. Substitusikan ke identitas Pythagoras:


```math
(1+t^2)\cos^2x=1.
```


Jadi semua pasangan yang mungkin adalah


```math
(\cos x,\sin x)=\left(\frac{\varepsilon}{\sqrt{1+t^2}},\frac{\varepsilon t}{\sqrt{1+t^2}}\right),\qquad \varepsilon\in\{-1,1\}.
```


Tanda kedua komponen bergantung satu sama lain. Contohnya jika $t=-3/2$, maka kosinus $\pm2/\sqrt{13}$ dan sinus $\mp3/\sqrt{13}$. Jika $t=0$, sinus nol dan kosinus $\pm1$. Jika sudutnya lancip, pilih kosinus positif.

Di interval $(-\pi/2,\pi/2)$, setiap nilai t real memiliki satu sudut unik; sifat ini mempersiapkan definisi fungsi invers tangen.

**Fungsi kebalikan.**


```math
\cot x=\frac{\cos x}{\sin x},\qquad \sec x=\frac1{\cos x},\qquad \csc x=\frac1{\sin x}.
```


Kotangen dan kosekan tidak terdefinisi pada $x=k\pi$. Sekan tidak terdefinisi pada $x=\pi/2+k\pi$.

Perlu membedakan definisi standar kotangen dari $1/\tan x$ pada R1 hlm. 270. Bentuk $1/\tan x$ hanya sah ketika sinus dan kosinus sama-sama tak nol. Definisi standar $\cos x/\sin x$ juga sah ketika kosinus nol; misalnya $\cot(\pi/2)=0$.

Tangen dan kotangen mempunyai periode $\pi$ dan daerah hasil seluruh real. Sekan dan kosekan mempunyai periode $2\pi$, dengan daerah hasil $(-\infty,-1]\cup[1,\infty)$. Sekan genap, kosekan ganjil, dan keduanya tidak pernah bernilai nol.

Dari identitas $\sin^2x+\cos^2x=1$, bagi dengan $\cos^2x$ jika kosinus tak nol:


```math
1+\tan^2x=\sec^2x.
```


Jika sinus tak nol, bagi dengan $\sin^2x$:


```math
1+\cot^2x=\csc^2x.
```


Kedua identitas hanya berlaku pada domain bersama fungsi-fungsi terkait.

### Tabel reciprocal multiples π/6, signed

| n | sudut rad | derajat bertanda | tan | kotangen standar | sec | csc |
|---:|---|---:|---|---|---|---|
| $-12$ | $-2\cdot \pi$ | $-360^{\circ}$ | $0$ | — | $1$ | — |
| $-11$ | $-11\cdot \pi /6$ | $-330^{\circ}$ | $\sqrt{3}/3$ | $\sqrt{3}$ | $2\sqrt{3}/3$ | $2$ |
| $-10$ | $-5\cdot \pi /3$ | $-300^{\circ}$ | $\sqrt{3}$ | $\sqrt{3}/3$ | $2$ | $2\sqrt{3}/3$ |
| $-9$ | $-3\cdot \pi /2$ | $-270^{\circ}$ | — | $0$ | — | $1$ |
| $-8$ | $-4\cdot \pi /3$ | $-240^{\circ}$ | $-\sqrt{3}$ | $-\sqrt{3}/3$ | $-2$ | $2\sqrt{3}/3$ |
| $-7$ | $-7\cdot \pi /6$ | $-210^{\circ}$ | $-\sqrt{3}/3$ | $-\sqrt{3}$ | $-2\sqrt{3}/3$ | $2$ |
| $-6$ | $-\pi$ | $-180^{\circ}$ | $0$ | — | $-1$ | — |
| $-5$ | $-5\cdot \pi /6$ | $-150^{\circ}$ | $\sqrt{3}/3$ | $\sqrt{3}$ | $-2\sqrt{3}/3$ | $-2$ |
| $-4$ | $-2\cdot \pi /3$ | $-120^{\circ}$ | $\sqrt{3}$ | $\sqrt{3}/3$ | $-2$ | $-2\sqrt{3}/3$ |
| $-3$ | $-\pi /2$ | $-90^{\circ}$ | — | $0$ | — | $-1$ |
| $-2$ | $-\pi /3$ | $-60^{\circ}$ | $-\sqrt{3}$ | $-\sqrt{3}/3$ | $2$ | $-2\sqrt{3}/3$ |
| $-1$ | $-\pi /6$ | $-30^{\circ}$ | $-\sqrt{3}/3$ | $-\sqrt{3}$ | $2\sqrt{3}/3$ | $-2$ |
| $0$ | $0$ | $0^{\circ}$ | $0$ | — | $1$ | — |
| $1$ | $\pi /6$ | $30^{\circ}$ | $\sqrt{3}/3$ | $\sqrt{3}$ | $2\sqrt{3}/3$ | $2$ |
| $2$ | $\pi /3$ | $60^{\circ}$ | $\sqrt{3}$ | $\sqrt{3}/3$ | $2$ | $2\sqrt{3}/3$ |
| $3$ | $\pi /2$ | $90^{\circ}$ | — | $0$ | — | $1$ |
| $4$ | $2\cdot \pi /3$ | $120^{\circ}$ | $-\sqrt{3}$ | $-\sqrt{3}/3$ | $-2$ | $2\sqrt{3}/3$ |
| $5$ | $5\cdot \pi /6$ | $150^{\circ}$ | $-\sqrt{3}/3$ | $-\sqrt{3}$ | $-2\sqrt{3}/3$ | $2$ |
| $6$ | $\pi$ | $180^{\circ}$ | $0$ | — | $-1$ | — |
| $7$ | $7\cdot \pi /6$ | $210^{\circ}$ | $\sqrt{3}/3$ | $\sqrt{3}$ | $-2\sqrt{3}/3$ | $-2$ |
| $8$ | $4\cdot \pi /3$ | $240^{\circ}$ | $\sqrt{3}$ | $\sqrt{3}/3$ | $-2$ | $-2\sqrt{3}/3$ |
| $9$ | $3\cdot \pi /2$ | $270^{\circ}$ | — | $0$ | — | $-1$ |
| $10$ | $5\cdot \pi /3$ | $300^{\circ}$ | $-\sqrt{3}$ | $-\sqrt{3}/3$ | $2$ | $-2\sqrt{3}/3$ |
| $11$ | $11\cdot \pi /6$ | $330^{\circ}$ | $-\sqrt{3}/3$ | $-\sqrt{3}$ | $2\sqrt{3}/3$ | $-2$ |
| $12$ | $2\cdot \pi$ | $360^{\circ}$ | $0$ | — | $1$ | — |

### Tabel reciprocal multiples π/4, signed

| n | sudut rad | derajat bertanda | tan | kotangen standar | sec | csc |
|---:|---|---:|---|---|---|---|
| $-8$ | $-2\cdot \pi$ | $-360^{\circ}$ | $0$ | — | $1$ | — |
| $-7$ | $-7\cdot \pi /4$ | $-315^{\circ}$ | $1$ | $1$ | $\sqrt{2}$ | $\sqrt{2}$ |
| $-6$ | $-3\cdot \pi /2$ | $-270^{\circ}$ | — | $0$ | — | $1$ |
| $-5$ | $-5\cdot \pi /4$ | $-225^{\circ}$ | $-1$ | $-1$ | $-\sqrt{2}$ | $\sqrt{2}$ |
| $-4$ | $-\pi$ | $-180^{\circ}$ | $0$ | — | $-1$ | — |
| $-3$ | $-3\cdot \pi /4$ | $-135^{\circ}$ | $1$ | $1$ | $-\sqrt{2}$ | $-\sqrt{2}$ |
| $-2$ | $-\pi /2$ | $-90^{\circ}$ | — | $0$ | — | $-1$ |
| $-1$ | $-\pi /4$ | $-45^{\circ}$ | $-1$ | $-1$ | $\sqrt{2}$ | $-\sqrt{2}$ |
| $0$ | $0$ | $0^{\circ}$ | $0$ | — | $1$ | — |
| $1$ | $\pi /4$ | $45^{\circ}$ | $1$ | $1$ | $\sqrt{2}$ | $\sqrt{2}$ |
| $2$ | $\pi /2$ | $90^{\circ}$ | — | $0$ | — | $1$ |
| $3$ | $3\cdot \pi /4$ | $135^{\circ}$ | $-1$ | $-1$ | $-\sqrt{2}$ | $\sqrt{2}$ |
| $4$ | $\pi$ | $180^{\circ}$ | $0$ | — | $-1$ | — |
| $5$ | $5\cdot \pi /4$ | $225^{\circ}$ | $1$ | $1$ | $-\sqrt{2}$ | $-\sqrt{2}$ |
| $6$ | $3\cdot \pi /2$ | $270^{\circ}$ | — | $0$ | — | $-1$ |
| $7$ | $7\cdot \pi /4$ | $315^{\circ}$ | $-1$ | $-1$ | $\sqrt{2}$ | $-\sqrt{2}$ |
| $8$ | $2\cdot \pi$ | $360^{\circ}$ | $0$ | — | $1$ | — |


## 2. Grafik dan limit intuitif

Pada $0\le x<\pi/2$, sinus naik dari 0 menuju 1, sedangkan kosinus turun dari 1 menuju 0. Karena itu kebalikan kosinus naik, dan hasil kali $\sin x(1/\cos x)$ juga naik.

Ketika x mendekati $\pi/2$ dari kiri, sinus mendekati 1 sementara kosinus positif mendekati nol. Tangen menuju $+\infty$. Sifat ganjil menunjukkan bahwa pada $(-\pi/2,0]$ tangen naik dari $-\infty$ menuju 0.

Pada interval lain, gunakan periode $\pi$. Di antara dua asimtot vertikal $\pi/2+k\pi$, fungsi tangen kontinu dan naik ketat. Pada asimtotnya tidak ada titik grafik. Dari kanan $\pi/2$, tangen menuju $-\infty$, bukan melompat antara dua bilangan berhingga.

Penjelasan ini memakai kekontinuan lingkaran satuan secara geometri. Bukti limit formal dikembangkan dalam kalkulus; dengan rumus penjumlahan nanti, kenaikan juga dapat dibuktikan dari tanda sinus selisih dua sudut.

Kotangen standar memenuhi $\cot x=\tan(\pi/2-x)$. Setiap cabang $(k\pi,(k+1)\pi)$ turun dari $+\infty$ menuju $-\infty$ dan bernilai nol pada $\pi/2+k\pi$. Asimtot vertikalnya berada pada $k\pi$.

Jika memakai bentuk literal $1/\tan x$, nilai nol kotangen menjadi lubang tambahan, sebab tangen tidak terdefinisi di sana. Definisi standar mengisi lubang itu dengan nilai nol.

Sekan dan kosekan adalah kebalikan kosinus dan sinus. Sekan mempunyai cabang positif dengan minimum 1 pada $2k\pi$, serta cabang negatif dengan maksimum -1 pada $\pi+2k\pi$. Kosekan serupa, bergeser seperempat putaran.

Untuk sketsa, gunakan sudut contoh $0,\pi/6,\pi/4,\pi/3,\pi/2,\pi,3\pi/2$. Beri tanda bahwa titik tertentu tidak terdefinisi, gambar asimtot sebagai garis putus-putus, dan jangan menghubungkan segmen melintasi asimtot.

![Tangen dan kotangen](assets/tan-cot-graphs.svg)

![Sekan dan kosekan](assets/sec-csc-graphs.svg)

## 3. Pengukuran, geometri lintasan dan pantulan ideal

**Contoh menara.** Misalkan d adalah jarak horizontal pengamat ke dasar menara dan sudut elevasi ke puncak adalah $\theta$. Jika tinggi mata pengamat dari dasar menara $h_0$, maka tinggi menara


```math
h=h_0+d\tan\theta.
```


Misalnya $d=70$ m, $h_0=1{,}6$ m, dan $\theta=\pi/4$, sehingga $h=71{,}6$ m.

Sudut elevasi harus diukur terhadap arah horizontal setinggi mata. Jika sudut yang diukur adalah sudut antara sinar menuju dasar dan puncak, kita juga memerlukan sudut depresi atau tinggi mata. Jangan langsung memakai $h=d\tan\theta$ kecuali asumsi tinggi mata nol tepat. R1 mengambil asumsi yang disederhanakan ini.

**Contoh lintasan.** Pada model benda vertikal, $d=240$ m dan $\theta=\pi/3$ memberikan tinggi $240\sqrt3$ m. Untuk lintasan dengan jarak tegak lurus d dan jarak tempuh s, sisi miring $c=\sqrt{d^2+s^2}$. Rasio trigonometri masing-masing $s/c$, $d/c$, dan $s/d$. Jika $d=3$ km dan $s=4$ km, hasilnya $4/5$, $3/5$, dan $4/3$.

Ini model geometri ideal, bukan informasi lokasi benda tertentu.

**Pantulan biliar ideal.** Ambil persegi panjang dengan lebar W dan tinggi H. Beri nama titik $O=(0,0)$, $B=(W,0)$, $C=(W,H)$, dan titik berangkat $P=(0,p)$. Sudut lancip $\theta$ diukur dari arah vertikal ke bawah. Tetapkan $t=\tan\theta>0$.

Dalam pembahasan ideal ini, komponen gerak yang normal terhadap dinding berbalik tanda, sedangkan komponen sejajar dinding tetap. Abaikan gesekan, putaran dan ukuran bola. Kita mempelajari urutan biliar memantul di bawah (Q), kanan (M), lalu atas (N).

Langkah pertama: penurunan vertikal p menghasilkan perubahan horizontal pt. Maka $Q=(pt,0)$ dan diperlukan $0<pt<W$. Panjang segmen terkait:


```math
OQ=pt,\qquad PQ=p\sqrt{1+t^2},\qquad QB=W-pt.
```


Setelah memantul di bawah, gerak naik; perubahan horizontal hingga sisi kanan ialah $W-pt$. Ketinggian tumbukan M adalah


```math
M=(W,m),\qquad m=\frac{W-pt}{t}=\frac Wt-p.
```


Diperlukan $0<m<H$. Panjang BM adalah m, QM adalah $m\sqrt{1+t^2}$, dan MC adalah $H-m$.

Setelah memantul di sisi kanan, komponen horizontal berubah menjadi negatif. Titik pertemuan dengan sisi atas ialah


```math
N=(W-t(H-m),H)=(2W-t(H+p),H).
```


Panjang MN adalah $(H-m)\sqrt{1+t^2}$. Agar N berada di tengah sisi atas, bukan sudut atau sisi lain, gabungkan syarat sebelumnya:


```math
\frac{W}{H+p}<t<\min\left(\frac Wp,\frac{2W}{H+p}\right).
```


Batas bawah berasal dari $m<H$ dan $x_N<W$; batas atas berasal dari $m>0$ serta $x_N>0$. Pada kesamaan, salah satu tumbukan terjadi di sudut meja, dan model pantulan biasa tidak lagi cukup.

Contoh dengan $W=8,H=12,p=7$: rentangnya $8/19<t<16/19$. Jika $t=1/2$, diperoleh $Q=(7/2,0)$, $M=(8,9)$ dan $N=(13/2,12)$.

Ketujuh panjang secara berurutan adalah


```math
OQ=\frac72,\quad PQ=\frac{7\sqrt5}2,\quad QB=\frac92,\quad BM=9,
```


```math
QM=\frac{9\sqrt5}2,\quad MC=3,\quad MN=\frac{3\sqrt5}2.
```


Bila $\theta=\pi/6$, $t=1/\sqrt3$ berada di dalam rentang yang sama. Diperoleh $x_Q=7/\sqrt3$, $m=8\sqrt3-7$, serta $x_N=16-19/\sqrt3$.

Jika masukan yang diketahui adalah $s=\sin\theta$, gunakan $\cos\theta=\sqrt{1-s^2}$ karena sudutnya lancip. Maka $t=s/\sqrt{1-s^2}$. Substitusi menghasilkan lima hubungan:


```math
OQ=\frac{ps}{\sqrt{1-s^2}},\qquad PQ=\frac p{\sqrt{1-s^2}},\qquad QB=W-\frac{ps}{\sqrt{1-s^2}},
```


```math
BM=\frac{W\sqrt{1-s^2}}s-p,\qquad QM=\frac Ws-\frac p{\sqrt{1-s^2}}.
```


Rumus hanya berlaku ketika $0<s<1$ dan syarat urutan tumbukan terpenuhi. Ini mencakup kelompok latihan R1 hlm. 271 yang menggunakan parameter tangen maupun sinus.

![Pantulan pada tiga sisi](assets/billiard-trig.svg)

## 4. Rumus penjumlahan sinus dan kosinus

Tujuannya memperoleh koordinat arah $A+B$ dari koordinat arah A dan B. Pembuktian R1 menggunakan dua sistem koordinat serta jarak antar titik. Kita tidak boleh menggunakan matriks rotasi trigonometri yang baru akan diturunkan dari rumus ini.

Ambil titik $P=(1,0)$ dan $Q=(\cos(A+B),\sin(A+B))$ pada lingkaran satuan. Kuadrat jaraknya:


```math
d(P,Q)^2=(\cos(A+B)-1)^2+\sin^2(A+B)=2-2\cos(A+B).
```


Ganti sumbu koordinat: sumbu x baru mengarah pada sudut A, dan sumbu y baru pada $A+\pi/2$. Relatif terhadap sumbu baru, P berada pada sudut $-A$, Q pada sudut B. Pergantian ini mempertahankan jarak, karena sumbu saling tegak lurus dan bersatuan sama.

Koordinatnya kini $P'=(\cos A,-\sin A)$ dan $Q'=(\cos B,\sin B)$. Oleh karena itu


```math
d(P',Q')^2=(\cos B-\cos A)^2+(\sin B+\sin A)^2.
```


Uraikan kuadrat dan gunakan identitas Pythagoras. Hasilnya


```math
d(P',Q')^2=2-2\cos A\cos B+2\sin A\sin B.
```


Kedua kuadrat jarak sama. Setelah menyederhanakan, diperoleh


```math
\boxed{\cos(A+B)=\cos A\cos B-\sin A\sin B}.
```


Untuk sinus, gunakan $\sin(A+B)=\cos(A+B-\pi/2)$. Terapkan rumus kosinus terhadap A dan $B-\pi/2$. Identitas rotasi seperempat putaran memberi $\cos(B-\pi/2)=\sin B$ dan $\sin(B-\pi/2)=-\cos B$. Maka


```math
\boxed{\sin(A+B)=\sin A\cos B+\cos A\sin B}.
```


Rumus berlaku bagi semua sudut real, tidak hanya sudut lancip.

Contoh $A=\pi/3,B=\pi/4$ mempunyai jumlah $7\pi/12$. Substitusi memberi sinus $(\sqrt6+\sqrt2)/4$ dan kosinus $(\sqrt2-\sqrt6)/4$. Kosinus negatif sesuai posisi di kuadran II.

Ganti B dengan $-B$ dan gunakan sifat genap/ganjil, maka


```math
\sin(A-B)=\sin A\cos B-\cos A\sin B,
```


```math
\cos(A-B)=\cos A\cos B+\sin A\sin B.
```


Contoh $\pi/12=\pi/3-\pi/4$ menghasilkan sinus $(\sqrt6-\sqrt2)/4$ dan kosinus $(\sqrt6+\sqrt2)/4$. Keduanya positif karena sudut 15 derajat berada di kuadran I.

Rumus tangen penjumlahan diperoleh dengan membagi rumus sinus oleh rumus kosinus, lalu membagi pembilang dan penyebut dengan $\cos A\cos B$:


```math
\tan(A+B)=\frac{\tan A+\tan B}{1-\tan A\tan B}.
```


Syaratnya $\cos A\ne0$, $\cos B\ne0$, dan $1-\tan A\tan B\ne0$. Jika salah satu kosinus nol, bentuk hasil bagi ini tidak sah meskipun tangen jumlah mungkin terdefinisi. Untuk $\pi/4+\pi/4$, penyebut nol karena hasil akhirnya $\pi/2$.

## 5. Identitas double-angle, half-angle dan multiple angles

Tetapkan $A=B=x$ dalam rumus penjumlahan. Kita memperoleh identitas sudut ganda:


```math
\sin(2x)=2\sin x\cos x,\qquad \cos(2x)=\cos^2x-\sin^2x.
```


Identitas Pythagoras memberi $\cos(2x)=2\cos^2x-1=1-2\sin^2x$. Susun ulang untuk memperoleh


```math
\cos^2x=\frac{1+\cos(2x)}{2},\qquad \sin^2x=\frac{1-\cos(2x)}{2}.
```


Keempat bentuk SC6–SC9 dalam R1 berlaku bagi semua real x. Untuk sudut setengah, ganti x dengan $x/2$:


```math
\cos(x/2)=\pm\sqrt{\frac{1+\cos x}{2}},\qquad \sin(x/2)=\pm\sqrt{\frac{1-\cos x}{2}}.
```


Pilih tanda berdasarkan kuadran sudut setengah. Jika $0\le x\le\pi/2$, kedua fungsi tidak negatif. Jika $-\pi/2\le x\le0$, kosinus positif dan sinus tidak positif. Tanpa batas sudut, $\cos x$ saja tidak menentukan tanda, karena mengganti x dengan $x+2\pi$ menambahkan $\pi$ ke sudut setengah.

Contoh $\cos(\pi/8)=\sqrt{2+\sqrt2}/2$ dan $\sin(\pi/8)=\sqrt{2-\sqrt2}/2$. Kedua nilai positif. Jika $x=-3\pi/4$, sudut setengah berada di kuadran IV, sehingga sinusnya $-\sqrt{2+\sqrt2}/2$ dan kosinusnya $\sqrt{2-\sqrt2}/2$.

Jika $\sin x=3/5$ dan x lancip, $\cos x=4/5$. Maka $\sin(2x)=24/25$ dan $\cos(2x)=7/25$. Tanpa informasi kuadran, $\sin(2x)$ memiliki dua kemungkinan $\pm24/25$, tetapi $\cos(2x)=7/25$ tetap unik. Ini memperjelas latihan 5–6 R1 hlm. 276 yang tidak selalu mencantumkan interval.

**Kelipatan sudut.** Untuk mempersingkat penulisan, tetapkan $s=\sin x$ dan $c=\cos x$. Dari rumus penjumlahan dan sudut ganda:


```math
\sin(3x)=\sin(2x+x)=2sc\cdot c+(c^2-s^2)s.
```


Sederhanakan menggunakan $c^2=1-s^2$, sehingga $\sin(3x)=3s-4s^3$. Dengan cara serupa $\cos(3x)=c^3-3cs^2=4c^3-3c$.


```math
\sin(4x)=2\sin(2x)\cos(2x)=4sc(c^2-s^2).
```


Karena $\cos(4x)=(c^2-s^2)^2-(2sc)^2=c^4-6s^2c^2+s^4$, rumus $\sin(5x)=\sin(4x)c+\cos(4x)s$ memberi


```math
\sin(5x)=5sc^4-10s^3c^2+s^5=16s^5-20s^3+5s.
```


Langkah berulang untuk n berikutnya adalah


```math
\sin((n+1)x)=\sin(nx)c+\cos(nx)s,
```


```math
\cos((n+1)x)=\cos(nx)c-\sin(nx)s.
```


Mulailah dari n=1; tidak perlu menghafal polinom panjang.

**Hasil kali menjadi jumlah.** Kurangi dua rumus kosinus penjumlahan dan selisih untuk memperoleh hasil kali dua sinus. Jumlahkan untuk memperoleh hasil kali dua kosinus. Jumlahkan rumus sinus penjumlahan dan selisih untuk memperoleh hasil kali sinus dan kosinus:


```math
\sin(mx)\sin(nx)=\frac{\cos((m-n)x)-\cos((m+n)x)}2,
```


```math
\sin(mx)\cos(nx)=\frac{\sin((m+n)x)+\sin((m-n)x)}2,
```


```math
\cos(mx)\cos(nx)=\frac{\cos((m+n)x)+\cos((m-n)x)}2.
```


Rumus berlaku juga untuk m dan n real. Sebaliknya, dengan mengganti $A=(u+v)/2$ dan $B=(u-v)/2$, diperoleh misalnya $\sin u+\sin v=2\sin((u+v)/2)\cos((u-v)/2)$. Bentuk ini berguna untuk integrasi di kalkulus.

**Optimisasi model matematis.** Misalkan panjang horizontal suatu aliran air ideal diberikan oleh $d(\theta)=2K\sin\theta\cos\theta$ untuk $K>0$ tetap dan $0\le\theta\le\pi/2$. Maka $d=K\sin(2\theta)\le K$.

Kesamaan tercapai saat $2\theta=\pi/2$, yaitu $\theta=\pi/4$ (45 derajat). Kedua ujung interval memberi d=0. Latihan R1 menggunakan bentuk serupa dengan $K=v^2/g$ atau $K=c$, sehingga maksimum masing-masing adalah konstanta tersebut. Ini analisis ekspresi matematika berdasarkan asumsi model, bukan klaim akurasi fisika di semua kondisi.

## 6. Dari polar rotation ke matriks

Sekarang kita dapat membuktikan rumus koordinat rotasi yang telah diperkenalkan pada geometri. Tulis $P=(x,y)=(r\cos\theta,r\sin\theta)$. Rotasi sebesar $\phi$ terhadap titik asal memberi arah $\theta+\phi$ dan mempertahankan r.


```math
\begin{aligned}
x'&=r\cos(\theta+\phi)\\
&=r\cos\theta\cos\phi-r\sin\theta\sin\phi\\
&=x\cos\phi-y\sin\phi,\\
y'&=r\sin(\theta+\phi)\\
&=r\sin\theta\cos\phi+r\cos\theta\sin\phi\\
&=x\sin\phi+y\cos\phi.
\end{aligned}
```


Jika $r=0$, kedua koordinat tetap nol. Rumus berlaku bagi semua titik.

Dengan vektor kolom, tulis


```math
R_\phi=
\begin{pmatrix}
\cos\phi&-\sin\phi\\
\sin\phi&\cos\phi
\end{pmatrix},\qquad
R_\phi\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x'\\y'\end{pmatrix}.
```


Perkalian matriks berukuran 2 × 2 dengan vektor kolom $(x,y)$ mengalikan setiap baris dengan kolom, lalu menjumlahkan hasilnya. Misalnya


```math
\begin{pmatrix}4&-2\\3&1\end{pmatrix}
\begin{pmatrix}2\\5\end{pmatrix}
=\begin{pmatrix}8-10\\6+5\end{pmatrix}
=\begin{pmatrix}-2\\11\end{pmatrix}.
```


Kolom pertama matriks rotasi adalah citra $(1,0)$, kolom kedua adalah citra $(0,1)$. Norma keduanya 1 dan hasil kali titiknya nol: kedua kolom ortonormal.

Jika $c=\cos\phi$ dan $s=\sin\phi$, maka $(cx-sy)^2+(sx+cy)^2=x^2+y^2$. Jadi rotasi mempertahankan norma. Determinannya $c^2+s^2=1$, sehingga orientasi tetap. Bukti ini menggunakan rumus penjumlahan yang telah terbukti, tidak menjadi premis yang melingkar.

![Rotasi matriks dan basis](assets/trig-rotation-matrix.svg)

Contoh matriks khusus:


```math
R_{\pi/2}=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad R_\pi=\begin{pmatrix}-1&0\\0&-1\end{pmatrix},
\qquad R_{-\pi/2}=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
```


Ketiganya menghasilkan $(-y,x)$, $(-x,-y)$, dan $(y,-x)$ secara berurutan. Untuk $\pi/4$, matriksnya


```math
R_{\pi/4}=\frac{\sqrt2}{2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}.
```


Untuk $\pi/3$, baris pertama $(1/2,-\sqrt3/2)$ dan baris kedua $(\sqrt3/2,1/2)$. Untuk $-\pi/3$, tanda sinus dibalik.

Contoh rotasi $P=(2,-4)$ sebesar $\pi/6$:


```math
x'=\sqrt3+2,\qquad y'=1-2\sqrt3.
```


Jumlah kuadrat koordinat sebelum dan sesudahnya sama, yakni 20.

Untuk rotasi berpusat di $C=(a,b)$, kurangkan dahulu C, rotasikan terhadap titik asal, lalu tambahkan kembali C:


```math
P'=C+R_\phi(P-C).
```


Contoh $C=(1,2)$, $P=(4,3)$, $\phi=\pi/2$. Vektor yang digeser adalah $(3,1)$, setelah rotasi menjadi $(-1,3)$, sehingga $P'=(0,5)$.

Dilatasi seragam relatif terhadap titik asal dengan faktor r memiliki matriks diagonal $\operatorname{diag}(r,r)$. Dilatasi tak seragam memiliki matriks $\operatorname{diag}(a,b)$ dan memetakan $(x,y)$ ke $(ax,by)$. Jika a dan b tak nol, inversnya $\operatorname{diag}(1/a,1/b)$; jika salah satu nol, pemetaan tidak injektif.

Norma berubah dengan faktor yang sama ke segala arah jika $|a|=|b|$. Pemetaan tersebut adalah isometri hanya jika keduanya 1 dalam nilai mutlak. Refleksi terhadap sumbu x menggunakan $\operatorname{diag}(1,-1)$.

Tidak semua matriks adalah rotasi. Contohnya, $\operatorname{diag}(2,1)$ meregangkan arah horizontal, sedangkan matriks dengan baris $(1,1)$ dan $(0,1)$ mengubah $(1,1)$ menjadi $(2,1)$, sehingga panjang berubah.

**Komposisi rotasi.** Terapkan rotasi $\psi$ terlebih dahulu, kemudian $\phi$. Dilihat dari penjumlahan arah atau dari perkalian entri matriks, kita memperoleh


```math
R_\phi R_\psi=R_{\phi+\psi}=R_\psi R_\phi.
```


Contoh entri kiri atas adalah $\cos\phi\cos\psi-\sin\phi\sin\psi=\cos(\phi+\psi)$. Entri kiri bawah berasal dari rumus sinus penjumlahan. Kesamaan ini khusus untuk rotasi dengan pusat yang sama (di sini titik asal), bukan izin menukar matriks sembarang.

Invers rotasi ialah $R_{-\phi}$, yang juga sama dengan transpos $R_\phi^T$. Teori umum perkalian matriks, basis, determinan, pangkat matriks dan transformasi linear akan dibahas di domain Aljabar Linear.

## 7. Latihan bertingkat

1. Sinar $(2,3)$, hitung $\tan$ dan kotangen standar.

2. Sinar $(-4,3)$, hitung $\tan$ dan kotangen standar.

3. Sinar $(-3,-7)$, hitung $\tan$ dan kotangen standar.

4. Sinar $(8,-2)$, hitung $\tan$ dan kotangen standar.

5. Sinar $(0,5)$, hitung $\tan$ dan kotangen standar.

6. Sinar $(-5,0)$, hitung $\tan$ dan kotangen standar.

7. Sinar $(9,12)$, hitung $\tan$ dan kotangen standar.

8. Sinar $(11,-5)$, hitung $\tan$ dan kotangen standar.

9. Sinar $(-7,0)$, hitung $\tan$ dan kotangen standar.

10. Sinar $(0,-3)$, hitung $\tan$ dan kotangen standar.

11. Jika $\tan  \theta =1$, semua semua kemungkinan kosinus dan sinus?

12. Jika $\tan  \theta =-1$, semua semua kemungkinan kosinus dan sinus?

13. Jika $\tan  \theta =2/3$, semua semua kemungkinan kosinus dan sinus?

14. Jika $\tan  \theta =-3/2$, semua semua kemungkinan kosinus dan sinus?

15. Jika $\tan  \theta =0$, semua semua kemungkinan kosinus dan sinus?

16. Jika $\tan  \theta =3/4$, semua semua kemungkinan kosinus dan sinus?

17. Jika $\tan  \theta =5/12$, semua semua kemungkinan kosinus dan sinus?

18. Jika $\tan  \theta =-5/12$, semua semua kemungkinan kosinus dan sinus?

19. Jika $\tan  \theta =7/24$, semua semua kemungkinan kosinus dan sinus?

20. Jika $\tan  \theta =-2/5$, semua semua kemungkinan kosinus dan sinus?

21. Pengamat horizontal 25m dari dasar, tinggi mata 1.5m, elevasi $\pi /6$; tinggi total?

22. Pengamat horizontal 35m dari dasar, tinggi mata 1.5m, elevasi $\pi /3$; tinggi total?

23. Pengamat horizontal 45m dari dasar, tinggi mata 1.5m, elevasi $\pi /4$; tinggi total?

24. Pengamat horizontal 55m dari dasar, tinggi mata 1.5m, elevasi $\pi /6$; tinggi total?

25. Pengamat horizontal 65m dari dasar, tinggi mata 1.5m, elevasi $\pi /3$; tinggi total?

26. Pengamat horizontal 75m dari dasar, tinggi mata 1.5m, elevasi $\pi /4$; tinggi total?

27. Pengamat horizontal 85m dari dasar, tinggi mata 1.5m, elevasi $\pi /6$; tinggi total?

28. Pengamat horizontal 95m dari dasar, tinggi mata 1.5m, elevasi $\pi /3$; tinggi total?

29. Pengamat horizontal 105m dari dasar, tinggi mata 1.5m, elevasi $\pi /4$; tinggi total?

30. Pengamat horizontal 115m dari dasar, tinggi mata 1.5m, elevasi $\pi /6$; tinggi total?

31. Pada model lintasan ideal, jarak tegak lurus pengamat $d=2$, jarak tempuh 5. Cari sinus, kosinus, dan tangen sudut pengamat.

32. Pada model lintasan ideal, jarak tegak lurus pengamat $d=3$, jarak tempuh 6. Cari sinus, kosinus, dan tangen sudut pengamat.

33. Pada model lintasan ideal, jarak tegak lurus pengamat $d=4$, jarak tempuh 7. Cari sinus, kosinus, dan tangen sudut pengamat.

34. Pada model lintasan ideal, jarak tegak lurus pengamat $d=5$, jarak tempuh 8. Cari sinus, kosinus, dan tangen sudut pengamat.

35. Pada model lintasan ideal, jarak tegak lurus pengamat $d=6$, jarak tempuh 9. Cari sinus, kosinus, dan tangen sudut pengamat.

36. Pada model lintasan ideal, jarak tegak lurus pengamat $d=7$, jarak tempuh 10. Cari sinus, kosinus, dan tangen sudut pengamat.

37. Pada model lintasan ideal, jarak tegak lurus pengamat $d=8$, jarak tempuh 11. Cari sinus, kosinus, dan tangen sudut pengamat.

38. Pada model lintasan ideal, jarak tegak lurus pengamat $d=9$, jarak tempuh 12. Cari sinus, kosinus, dan tangen sudut pengamat.

39. Biliar ideal $W=8,H=12,p=7, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

40. Biliar ideal $W=9,H=13,p=8, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

41. Biliar ideal $W=10,H=14,p=9, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

42. Biliar ideal $W=11,H=15,p=10, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

43. Biliar ideal $W=12,H=16,p=11, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

44. Biliar ideal $W=13,H=17,p=12, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

45. Biliar ideal $W=14,H=18,p=13, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

46. Biliar ideal $W=15,H=19,p=14, \tan \theta =1/2$. Cari titik tumbuk Q,M,N dan ketujuh jarak dalam model.

47. $\sin  x=1/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

48. $\sin  x=2/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

49. $\sin  x=3/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

50. $\sin  x=4/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

51. $\sin  x=5/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

52. $\sin  x=6/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

53. $\sin  x=7/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

54. $\sin  x=8/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

55. $\sin  x=9/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

56. $\sin  x=10/11$ tanpa informasi kuadran. Tentukan sin2x,cos2x.

57. $\cos  x=1/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

58. $\cos  x=2/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

59. $\cos  x=3/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

60. $\cos  x=4/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

61. $\cos  x=5/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

62. $\cos  x=6/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

63. $\cos  x=7/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

64. $\cos  x=8/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

65. $\cos  x=9/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

66. $\cos  x=10/11, x\in [0,\pi /2]$. Cari $\sin (x/2),\cos (x/2)$; ulangi $x\in [-\pi /2,0]$.

67. Rotasi $\pi /2$: tulis matriks dan x',y'.

68. Rotasi $\pi /2$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

69. Rotasi $\pi /2$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

70. Rotasi $\pi /2$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

71. Rotasi $\pi /2$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

72. Rotasi $\pi /2$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

73. Rotasi $\pi /2$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

74. Rotasi $\pi /2$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

75. Rotasi $\pi /2$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

76. Rotasi $\pi /2$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

77. Rotasi $\pi /2$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

78. Rotasi $\pi /4$: tulis matriks dan x',y'.

79. Rotasi $\pi /4$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

80. Rotasi $\pi /4$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

81. Rotasi $\pi /4$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

82. Rotasi $\pi /4$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

83. Rotasi $\pi /4$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

84. Rotasi $\pi /4$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

85. Rotasi $\pi /4$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

86. Rotasi $\pi /4$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

87. Rotasi $\pi /4$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

88. Rotasi $\pi /4$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

89. Rotasi $\pi /3$: tulis matriks dan x',y'.

90. Rotasi $\pi /3$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

91. Rotasi $\pi /3$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

92. Rotasi $\pi /3$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

93. Rotasi $\pi /3$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

94. Rotasi $\pi /3$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

95. Rotasi $\pi /3$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

96. Rotasi $\pi /3$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

97. Rotasi $\pi /3$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

98. Rotasi $\pi /3$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

99. Rotasi $\pi /3$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

100. Rotasi $\pi /6$: tulis matriks dan x',y'.

101. Rotasi $\pi /6$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

102. Rotasi $\pi /6$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

103. Rotasi $\pi /6$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

104. Rotasi $\pi /6$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

105. Rotasi $\pi /6$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

106. Rotasi $\pi /6$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

107. Rotasi $\pi /6$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

108. Rotasi $\pi /6$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

109. Rotasi $\pi /6$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

110. Rotasi $\pi /6$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

111. Rotasi $3\cdot \pi /4$: tulis matriks dan x',y'.

112. Rotasi $3\cdot \pi /4$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

113. Rotasi $3\cdot \pi /4$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

114. Rotasi $3\cdot \pi /4$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

115. Rotasi $3\cdot \pi /4$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

116. Rotasi $3\cdot \pi /4$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

117. Rotasi $3\cdot \pi /4$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

118. Rotasi $3\cdot \pi /4$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

119. Rotasi $3\cdot \pi /4$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

120. Rotasi $3\cdot \pi /4$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

121. Rotasi $3\cdot \pi /4$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

122. Rotasi $3\cdot \pi /2$: tulis matriks dan x',y'.

123. Rotasi $3\cdot \pi /2$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

124. Rotasi $3\cdot \pi /2$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

125. Rotasi $3\cdot \pi /2$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

126. Rotasi $3\cdot \pi /2$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

127. Rotasi $3\cdot \pi /2$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

128. Rotasi $3\cdot \pi /2$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

129. Rotasi $3\cdot \pi /2$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

130. Rotasi $3\cdot \pi /2$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

131. Rotasi $3\cdot \pi /2$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

132. Rotasi $3\cdot \pi /2$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

133. Rotasi $-\pi /2$: tulis matriks dan x',y'.

134. Rotasi $-\pi /2$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

135. Rotasi $-\pi /2$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

136. Rotasi $-\pi /2$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

137. Rotasi $-\pi /2$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

138. Rotasi $-\pi /2$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

139. Rotasi $-\pi /2$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

140. Rotasi $-\pi /2$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

141. Rotasi $-\pi /2$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

142. Rotasi $-\pi /2$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

143. Rotasi $-\pi /2$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

144. Rotasi $-\pi /3$: tulis matriks dan x',y'.

145. Rotasi $-\pi /3$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

146. Rotasi $-\pi /3$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

147. Rotasi $-\pi /3$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

148. Rotasi $-\pi /3$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

149. Rotasi $-\pi /3$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

150. Rotasi $-\pi /3$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

151. Rotasi $-\pi /3$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

152. Rotasi $-\pi /3$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

153. Rotasi $-\pi /3$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

154. Rotasi $-\pi /3$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

155. Rotasi $-\pi /4$: tulis matriks dan x',y'.

156. Rotasi $-\pi /4$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

157. Rotasi $-\pi /4$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

158. Rotasi $-\pi /4$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

159. Rotasi $-\pi /4$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

160. Rotasi $-\pi /4$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

161. Rotasi $-\pi /4$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

162. Rotasi $-\pi /4$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

163. Rotasi $-\pi /4$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

164. Rotasi $-\pi /4$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

165. Rotasi $-\pi /4$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

166. Rotasi $5\cdot \pi /4$: tulis matriks dan x',y'.

167. Rotasi $5\cdot \pi /4$ pada $(4,2)$, berikan koordinat eksak dan gambarkan titiknya.

168. Rotasi $5\cdot \pi /4$ pada $(5,-3)$, berikan koordinat eksak dan gambarkan titiknya.

169. Rotasi $5\cdot \pi /4$ pada $(-3,4)$, berikan koordinat eksak dan gambarkan titiknya.

170. Rotasi $5\cdot \pi /4$ pada $(1,-2)$, berikan koordinat eksak dan gambarkan titiknya.

171. Rotasi $5\cdot \pi /4$ pada $(0,4)$, berikan koordinat eksak dan gambarkan titiknya.

172. Rotasi $5\cdot \pi /4$ pada $(2,0)$, berikan koordinat eksak dan gambarkan titiknya.

173. Rotasi $5\cdot \pi /4$ pada $(-2,2)$, berikan koordinat eksak dan gambarkan titiknya.

174. Rotasi $5\cdot \pi /4$ pada $(-3,-1)$, berikan koordinat eksak dan gambarkan titiknya.

175. Rotasi $5\cdot \pi /4$ pada $(3,1)$, berikan koordinat eksak dan gambarkan titiknya.

176. Rotasi $5\cdot \pi /4$ pada $(-4,-2)$, berikan koordinat eksak dan gambarkan titiknya.

177. Hitung sinus dan kosinus(π/12) dari $\pi /3-\pi /4$.

178. Hitung sinus dan kosinus(5π/12) dari $\pi /4+\pi /6$.

179. Hitung sinus dan kosinus(7π/12) dari $\pi /3+\pi /4$.

180. Hitung sinus dan kosinus(11π/12).

181. Hitung sinus dan kosinus(−π/12).

182. Hitung sinus dan kosinus(17π/12).

183. Hitung sinus dan kosinus(23π/12).

184. Buktikan $\cos (A+B)$ dengan dua sistem koordinat.

185. Turunkan $\sin (A+B)$ dari rumus $\cos$.

186. Turunkan $\sin (A-B), \cos (A-B)$.

187. Bukti sin2x rumus, cos2x rumus.

188. Buktikan $\cos ^2x=(1+\cos 2x)/2$ dan $\sin ^2x=(1-\cos 2x)/2$.

189. Jika $\sin x=0.7$ dan x tidak diketahui kuadran, sin2x unik?

190. Mengapa tanda sudut setengah tidak boleh selalu plus?

191. Buktikan $\sin 3x=3\sin x-4\sin ^3x$.

192. Buktikan $\sin 4x=4sc(c^2-s^2)$.

193. Buktikan $\sin 5x=16s^5-20s^3+5s$.

194. Hasil kali menjadi jumlah $\sin (3x)\sin (5x)$.

195. Hasil kali menjadi jumlah $\sin (4x)\cos (7x)$.

196. Hasil kali menjadi jumlah $\cos (3x)\cos (8x)$.

197. Buktikan tiga hasil kali menjadi jumlah identities untuk m,n bilangan bulat.

198. Maksimalkan Ksin2θ, $K>0, \theta \in [0,\pi /2]$.

199. Model $d=2c \sin \theta  \cos \theta$ dengan $c=8$, maksimum $\theta$ dan d?

200. domain tangen dan periode positif terkecil.

201. Kotangen kebalikan literal domain dan domain standar?

202. Buktikan $1+\tan ^2=\sec ^2$ dan $1+\cot ^2=\csc ^2$.

203. Sketsa $\tan$ pada $-\pi /2<x\le 0, \pi /2<x<3\pi /2, -3\pi /2<x<-\pi /2$.

204. Sketsa kotangen standar dan sebut lubang literal kebalikan.

205. Sketsa $\sec$ dan $\csc$, beri domain/daerah hasil.

206. Hubungan kemiringan garis nonvertical $y=mx+c$ dan $\tan$ arah.

207. Biliar W,H,p dan $t=\tan \theta$; beri rumus semua 7 jarak dan syarat urutan.

208. Biliar dengan masukan $\sin \theta =s$, turunkan 5 rumus.

209. Biliar $W=8,H=12,p=7, \theta =\pi /6$. Hitung Q,M,N dan jarak.

210. Matriks $\begin{pmatrix}2&-1\\3&4\end{pmatrix}$ dikalikan vektor $(-2,3)$.

211. Dilatasi $r=-2$ dan tak seragam $a=3,b=-4$, matriks?

212. Matriks rotasi $\phi ,\psi ,\phi +\psi$, buktikan hasil kali.

213. Buktikan rotasi matriks pelestarian norma.

214. Mengapa rumus matriks rotasi diturunkan dari polar, bukan dipakai langsung untuk bukti penjumlahan?

215. Rotasi pusat $(2,-1), P=(3,2), -90^{\circ}$.

216. Jika $\tan  A$ dan $\tan  B$ berhingga, kapan $\tan (A+B)$ rumus hasil bagi tidak berlaku?

217. Menara elevated sudut terhadap horizontal $30^{\circ}, d=40$, tinggi mata1.6; tinggi?

218. Jika $A=\pi /2, B=\pi /4, \tan  A$ tak terdefinisi tetapi $\tan (A+B)$?


## 8. Pembahasan latihan

1. $\tan =3/2; \cot =2/3$.

2. $\tan =-3/4; \cot =-4/3$.

3. $\tan =7/3; \cot =3/7$.

4. $\tan =-1/4; \cot =-4$.

5. tan=tidak terdefinisi; $\cot =0$.

6. $\tan =0$; cot=tidak terdefinisi.

7. $\tan =4/3; \cot =3/4$.

8. $\tan =-5/11; \cot =-11/5$.

9. $\tan =0$; cot=tidak terdefinisi.

10. tan=tidak terdefinisi; $\cot =0$.

11. $\cos =\varepsilon \cdot 1/\sqrt{2}, \sin =\varepsilon \cdot (1)/\sqrt{2}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

12. $\cos =\varepsilon \cdot 1/\sqrt{2}, \sin =\varepsilon \cdot (-1)/\sqrt{2}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

13. $\cos =\varepsilon \cdot 3/\sqrt{13}, \sin =\varepsilon \cdot (2)/\sqrt{13}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

14. $\cos =\varepsilon \cdot 2/\sqrt{13}, \sin =\varepsilon \cdot (-3)/\sqrt{13}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

15. $\cos =\varepsilon \cdot 1/\sqrt{1}, \sin =\varepsilon \cdot (0)/\sqrt{1}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

16. $\cos =\varepsilon \cdot 4/\sqrt{25}, \sin =\varepsilon \cdot (3)/\sqrt{25}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

17. $\cos =\varepsilon \cdot 12/\sqrt{169}, \sin =\varepsilon \cdot (5)/\sqrt{169}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

18. $\cos =\varepsilon \cdot 12/\sqrt{169}, \sin =\varepsilon \cdot (-5)/\sqrt{169}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

19. $\cos =\varepsilon \cdot 24/\sqrt{625}, \sin =\varepsilon \cdot (7)/\sqrt{625}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

20. $\cos =\varepsilon \cdot 5/\sqrt{29}, \sin =\varepsilon \cdot (-2)/\sqrt{29}$, tanda $\varepsilon$ yang sama pada kedua rasio, $\varepsilon =\pm 1$.

21. $25\sqrt{3}/3+1.5$ m.

22. $35\sqrt{3}+1.5$ m.

23. $45+1.5$ m.

24. $55\sqrt{3}/3+1.5$ m.

25. $65\sqrt{3}+1.5$ m.

26. $75+1.5$ m.

27. $85\sqrt{3}/3+1.5$ m.

28. $95\sqrt{3}+1.5$ m.

29. $105+1.5$ m.

30. $115\sqrt{3}/3+1.5$ m.

31. $c=\sqrt{29}, \sin =5/c, \cos =2/c, \tan =5/2$.

32. $c=\sqrt{45}, \sin =6/c, \cos =3/c, \tan =2$.

33. $c=\sqrt{65}, \sin =7/c, \cos =4/c, \tan =7/4$.

34. $c=\sqrt{89}, \sin =8/c, \cos =5/c, \tan =8/5$.

35. $c=\sqrt{117}, \sin =9/c, \cos =6/c, \tan =3/2$.

36. $c=\sqrt{149}, \sin =10/c, \cos =7/c, \tan =10/7$.

37. $c=\sqrt{185}, \sin =11/c, \cos =8/c, \tan =11/8$.

38. $c=\sqrt{225}, \sin =12/c, \cos =9/c, \tan =4/3$.

39. $Q=(3.5,0), M=(8,9), N=(6.5,12); OQ=3.5, PQ=7\sqrt{5}/2, QB=4.5, BM=9, QM=9\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

40. $Q=(4,0), M=(9,10), N=(7.5,13); OQ=4, PQ=8\sqrt{5}/2, QB=5, BM=10, QM=10\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

41. $Q=(4.5,0), M=(10,11), N=(8.5,14); OQ=4.5, PQ=9\sqrt{5}/2, QB=5.5, BM=11, QM=11\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

42. $Q=(5,0), M=(11,12), N=(9.5,15); OQ=5, PQ=10\sqrt{5}/2, QB=6, BM=12, QM=12\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

43. $Q=(5.5,0), M=(12,13), N=(10.5,16); OQ=5.5, PQ=11\sqrt{5}/2, QB=6.5, BM=13, QM=13\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

44. $Q=(6,0), M=(13,14), N=(11.5,17); OQ=6, PQ=12\sqrt{5}/2, QB=7, BM=14, QM=14\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

45. $Q=(6.5,0), M=(14,15), N=(12.5,18); OQ=6.5, PQ=13\sqrt{5}/2, QB=7.5, BM=15, QM=15\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

46. $Q=(7,0), M=(15,16), N=(13.5,19); OQ=7, PQ=14\sqrt{5}/2, QB=8, BM=16, QM=16\sqrt{5}/2, MC=3, MN=3\sqrt{5}/2$.

47. $\sin 2x=\pm 2\sqrt{120}/121; \cos 2x=119/121$.

48. $\sin 2x=\pm 4\sqrt{117}/121; \cos 2x=113/121$.

49. $\sin 2x=\pm 6\sqrt{112}/121; \cos 2x=103/121$.

50. $\sin 2x=\pm 8\sqrt{105}/121; \cos 2x=89/121$.

51. $\sin 2x=\pm 10\sqrt{96}/121; \cos 2x=71/121$.

52. $\sin 2x=\pm 12\sqrt{85}/121; \cos 2x=49/121$.

53. $\sin 2x=\pm 14\sqrt{72}/121; \cos 2x=23/121$.

54. $\sin 2x=\pm 16\sqrt{57}/121; \cos 2x=-7/121$.

55. $\sin 2x=\pm 18\sqrt{40}/121; \cos 2x=-41/121$.

56. $\sin 2x=\pm 20\sqrt{21}/121; \cos 2x=-79/121$.

57. sinus sudut setengah=√(5/11), kosinus sudut setengah=√(6/11); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

58. sinus sudut setengah=√(9/22), kosinus sudut setengah=√(13/22); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

59. sinus sudut setengah=√(4/11), kosinus sudut setengah=√(7/11); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

60. sinus sudut setengah=√(7/22), kosinus sudut setengah=√(15/22); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

61. sinus sudut setengah=√(3/11), kosinus sudut setengah=√(8/11); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

62. sinus sudut setengah=√(5/22), kosinus sudut setengah=√(17/22); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

63. sinus sudut setengah=√(2/11), kosinus sudut setengah=√(9/11); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

64. sinus sudut setengah=√(3/22), kosinus sudut setengah=√(19/22); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

65. sinus sudut setengah=√(1/11), kosinus sudut setengah=√(10/11); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

66. sinus sudut setengah=√(1/22), kosinus sudut setengah=√(21/22); pada interval negatif hanya sinus sudut setengah berubah tanda (atau nol jika titik ujung).

67. matriks $[[0,-1],[1,0]]; x'=0\cdot x+(-1)\cdot y, y'=1\cdot x+(0)\cdot y$.

68. $(-2, 4)$; kuadrat norma=20.

69. $(3, 5)$; kuadrat norma=34.

70. $(-4, -3)$; kuadrat norma=25.

71. $(2, 1)$; kuadrat norma=5.

72. $(-4, 0)$; kuadrat norma=16.

73. $(0, 2)$; kuadrat norma=4.

74. $(-2, -2)$; kuadrat norma=8.

75. $(1, -3)$; kuadrat norma=10.

76. $(-1, 3)$; kuadrat norma=10.

77. $(2, -4)$; kuadrat norma=20.

78. matriks $[[(\sqrt{2})/2,(-\sqrt{2})/2],[(\sqrt{2})/2,(\sqrt{2})/2]]; x'=(\sqrt{2})/2\cdot x+((-\sqrt{2})/2)\cdot y, y'=(\sqrt{2})/2\cdot x+((\sqrt{2})/2)\cdot y$.

79. $(\sqrt{2}, 3\sqrt{2})$; kuadrat norma=20.

80. $(4\sqrt{2}, \sqrt{2})$; kuadrat norma=34.

81. $((-7\sqrt{2})/2, (\sqrt{2})/2)$; kuadrat norma=25.

82. $((3\sqrt{2})/2, (-\sqrt{2})/2)$; kuadrat norma=5.

83. $(-2\sqrt{2}, 2\sqrt{2})$; kuadrat norma=16.

84. $(\sqrt{2}, \sqrt{2})$; kuadrat norma=4.

85. $(-2\sqrt{2}, 0)$; kuadrat norma=8.

86. $(-\sqrt{2}, -2\sqrt{2})$; kuadrat norma=10.

87. $(\sqrt{2}, 2\sqrt{2})$; kuadrat norma=10.

88. $(-\sqrt{2}, -3\sqrt{2})$; kuadrat norma=20.

89. matriks $[[(1)/2,(-\sqrt{3})/2],[(\sqrt{3})/2,(1)/2]]; x'=(1)/2\cdot x+((-\sqrt{3})/2)\cdot y, y'=(\sqrt{3})/2\cdot x+((1)/2)\cdot y$.

90. $(2-\sqrt{3}, 1+2\sqrt{3})$; kuadrat norma=20.

91. $((5+3\sqrt{3})/2, (-3+5\sqrt{3})/2)$; kuadrat norma=34.

92. $((-3-4\sqrt{3})/2, (4-3\sqrt{3})/2)$; kuadrat norma=25.

93. $((1+2\sqrt{3})/2, (-2+\sqrt{3})/2)$; kuadrat norma=5.

94. $(-2\sqrt{3}, 2)$; kuadrat norma=16.

95. $(1, \sqrt{3})$; kuadrat norma=4.

96. $(-1-\sqrt{3}, 1-\sqrt{3})$; kuadrat norma=8.

97. $((-3+\sqrt{3})/2, (-1-3\sqrt{3})/2)$; kuadrat norma=10.

98. $((3-\sqrt{3})/2, (1+3\sqrt{3})/2)$; kuadrat norma=10.

99. $(-2+\sqrt{3}, -1-2\sqrt{3})$; kuadrat norma=20.

100. matriks $[[(\sqrt{3})/2,(-1)/2],[(1)/2,(\sqrt{3})/2]]; x'=(\sqrt{3})/2\cdot x+((-1)/2)\cdot y, y'=(1)/2\cdot x+((\sqrt{3})/2)\cdot y$.

101. $(-1+2\sqrt{3}, 2+\sqrt{3})$; kuadrat norma=20.

102. $((3+5\sqrt{3})/2, (5-3\sqrt{3})/2)$; kuadrat norma=34.

103. $((-4-3\sqrt{3})/2, (-3+4\sqrt{3})/2)$; kuadrat norma=25.

104. $((2+\sqrt{3})/2, (1-2\sqrt{3})/2)$; kuadrat norma=5.

105. $(-2, 2\sqrt{3})$; kuadrat norma=16.

106. $(\sqrt{3}, 1)$; kuadrat norma=4.

107. $(-1-\sqrt{3}, -1+\sqrt{3})$; kuadrat norma=8.

108. $((1-3\sqrt{3})/2, (-3-\sqrt{3})/2)$; kuadrat norma=10.

109. $((-1+3\sqrt{3})/2, (3+\sqrt{3})/2)$; kuadrat norma=10.

110. $(1-2\sqrt{3}, -2-\sqrt{3})$; kuadrat norma=20.

111. matriks $[[(-\sqrt{2})/2,(-\sqrt{2})/2],[(\sqrt{2})/2,(-\sqrt{2})/2]]; x'=(-\sqrt{2})/2\cdot x+((-\sqrt{2})/2)\cdot y, y'=(\sqrt{2})/2\cdot x+((-\sqrt{2})/2)\cdot y$.

112. $(-3\sqrt{2}, \sqrt{2})$; kuadrat norma=20.

113. $(-\sqrt{2}, 4\sqrt{2})$; kuadrat norma=34.

114. $((-\sqrt{2})/2, (-7\sqrt{2})/2)$; kuadrat norma=25.

115. $((\sqrt{2})/2, (3\sqrt{2})/2)$; kuadrat norma=5.

116. $(-2\sqrt{2}, -2\sqrt{2})$; kuadrat norma=16.

117. $(-\sqrt{2}, \sqrt{2})$; kuadrat norma=4.

118. $(0, -2\sqrt{2})$; kuadrat norma=8.

119. $(2\sqrt{2}, -\sqrt{2})$; kuadrat norma=10.

120. $(-2\sqrt{2}, \sqrt{2})$; kuadrat norma=10.

121. $(3\sqrt{2}, -\sqrt{2})$; kuadrat norma=20.

122. matriks $[[0,1],[-1,0]]; x'=0\cdot x+(1)\cdot y, y'=-1\cdot x+(0)\cdot y$.

123. $(2, -4)$; kuadrat norma=20.

124. $(-3, -5)$; kuadrat norma=34.

125. $(4, 3)$; kuadrat norma=25.

126. $(-2, -1)$; kuadrat norma=5.

127. $(4, 0)$; kuadrat norma=16.

128. $(0, -2)$; kuadrat norma=4.

129. $(2, 2)$; kuadrat norma=8.

130. $(-1, 3)$; kuadrat norma=10.

131. $(1, -3)$; kuadrat norma=10.

132. $(-2, 4)$; kuadrat norma=20.

133. matriks $[[0,1],[-1,0]]; x'=0\cdot x+(1)\cdot y, y'=-1\cdot x+(0)\cdot y$.

134. $(2, -4)$; kuadrat norma=20.

135. $(-3, -5)$; kuadrat norma=34.

136. $(4, 3)$; kuadrat norma=25.

137. $(-2, -1)$; kuadrat norma=5.

138. $(4, 0)$; kuadrat norma=16.

139. $(0, -2)$; kuadrat norma=4.

140. $(2, 2)$; kuadrat norma=8.

141. $(-1, 3)$; kuadrat norma=10.

142. $(1, -3)$; kuadrat norma=10.

143. $(-2, 4)$; kuadrat norma=20.

144. matriks $[[(1)/2,(\sqrt{3})/2],[(-\sqrt{3})/2,(1)/2]]; x'=(1)/2\cdot x+((\sqrt{3})/2)\cdot y, y'=(-\sqrt{3})/2\cdot x+((1)/2)\cdot y$.

145. $(2+\sqrt{3}, 1-2\sqrt{3})$; kuadrat norma=20.

146. $((5-3\sqrt{3})/2, (-3-5\sqrt{3})/2)$; kuadrat norma=34.

147. $((-3+4\sqrt{3})/2, (4+3\sqrt{3})/2)$; kuadrat norma=25.

148. $((1-2\sqrt{3})/2, (-2-\sqrt{3})/2)$; kuadrat norma=5.

149. $(2\sqrt{3}, 2)$; kuadrat norma=16.

150. $(1, -\sqrt{3})$; kuadrat norma=4.

151. $(-1+\sqrt{3}, 1+\sqrt{3})$; kuadrat norma=8.

152. $((-3-\sqrt{3})/2, (-1+3\sqrt{3})/2)$; kuadrat norma=10.

153. $((3+\sqrt{3})/2, (1-3\sqrt{3})/2)$; kuadrat norma=10.

154. $(-2-\sqrt{3}, -1+2\sqrt{3})$; kuadrat norma=20.

155. matriks $[[(\sqrt{2})/2,(\sqrt{2})/2],[(-\sqrt{2})/2,(\sqrt{2})/2]]; x'=(\sqrt{2})/2\cdot x+((\sqrt{2})/2)\cdot y, y'=(-\sqrt{2})/2\cdot x+((\sqrt{2})/2)\cdot y$.

156. $(3\sqrt{2}, -\sqrt{2})$; kuadrat norma=20.

157. $(\sqrt{2}, -4\sqrt{2})$; kuadrat norma=34.

158. $((\sqrt{2})/2, (7\sqrt{2})/2)$; kuadrat norma=25.

159. $((-\sqrt{2})/2, (-3\sqrt{2})/2)$; kuadrat norma=5.

160. $(2\sqrt{2}, 2\sqrt{2})$; kuadrat norma=16.

161. $(\sqrt{2}, -\sqrt{2})$; kuadrat norma=4.

162. $(0, 2\sqrt{2})$; kuadrat norma=8.

163. $(-2\sqrt{2}, \sqrt{2})$; kuadrat norma=10.

164. $(2\sqrt{2}, -\sqrt{2})$; kuadrat norma=10.

165. $(-3\sqrt{2}, \sqrt{2})$; kuadrat norma=20.

166. matriks $[[(-\sqrt{2})/2,(\sqrt{2})/2],[(-\sqrt{2})/2,(-\sqrt{2})/2]]; x'=(-\sqrt{2})/2\cdot x+((\sqrt{2})/2)\cdot y, y'=(-\sqrt{2})/2\cdot x+((-\sqrt{2})/2)\cdot y$.

167. $(-\sqrt{2}, -3\sqrt{2})$; kuadrat norma=20.

168. $(-4\sqrt{2}, -\sqrt{2})$; kuadrat norma=34.

169. $((7\sqrt{2})/2, (-\sqrt{2})/2)$; kuadrat norma=25.

170. $((-3\sqrt{2})/2, (\sqrt{2})/2)$; kuadrat norma=5.

171. $(2\sqrt{2}, -2\sqrt{2})$; kuadrat norma=16.

172. $(-\sqrt{2}, -\sqrt{2})$; kuadrat norma=4.

173. $(2\sqrt{2}, 0)$; kuadrat norma=8.

174. $(\sqrt{2}, 2\sqrt{2})$; kuadrat norma=10.

175. $(-\sqrt{2}, -2\sqrt{2})$; kuadrat norma=10.

176. $(\sqrt{2}, 3\sqrt{2})$; kuadrat norma=20.

177. $\sin =(\sqrt{6}-\sqrt{2})/4, \cos =(\sqrt{6}+\sqrt{2})/4$.

178. $\sin =(\sqrt{6}+\sqrt{2})/4, \cos =(\sqrt{6}-\sqrt{2})/4$.

179. $\sin =(\sqrt{6}+\sqrt{2})/4, \cos =(\sqrt{2}-\sqrt{6})/4$.

180. Reference $\pi /12$ QII: $\sin =(\sqrt{6}-\sqrt{2})/4, \cos =-(\sqrt{6}+\sqrt{2})/4$.

181. $\sin =-(\sqrt{6}-\sqrt{2})/4, \cos =(\sqrt{6}+\sqrt{2})/4$.

182. Reference $5\pi /12$ QIII: $\sin =-(\sqrt{6}+\sqrt{2})/4, \cos =-(\sqrt{6}-\sqrt{2})/4$.

183. Reference $\pi /12$ QIV: $\sin =-(\sqrt{6}-\sqrt{2})/4, \cos =(\sqrt{6}+\sqrt{2})/4$.

184. $d^2(U_0,U_{A+B})=2-2\cos(A+B)$. Rotasikan sumbu dengan A. Koordinat baru $(\cos A,-\sin A)$ dan $(\cos B,\sin B)$ menghasilkan $d^2=2-2\cos A\cos B+2\sin A\sin B$. Samakan kedua hasil.

185. $\sin (A+B)=\cos (A+B-\pi /2); \cos (B-\pi /2)=\sin B, \sin (B-\pi /2)=-\cos B$; uraikan.

186. Ganti $B\to -B$, kosinus genap/sinus ganjil; sinAcosB−cosAsinB, cosAcosB+sinAsinB.

187. Tetapkan $A=B=x$ dalam identitas penjumlahan.

188. Tambah/kurang $\cos 2x=\cos ^2-\sin ^2$ dan identitas $\cos ^2+\sin ^2=1$; bagi2.

189. Tidak, $\cos x=\pm \sqrt{0.51}; \sin 2x=\pm 1.4\sqrt{0.51}, \cos 2x=0.02$ unik.

190. sinus sudut setengah negatif untuk x negatif dalam interval $-\pi /2..0$; kosinus dan sinus tanda sembarang domain ditentukan oleh $x/2, x$ dan $x+2\pi$ punya $\cos$ sama tapi half sudut djika dan hanya jikaer $\pi$.

191. $\sin (2x+x)=(2sc)c+(c^2-s^2)s=3s(1-s^2)-s^3$.

192. sin(2·2x)=2sin2xcos2x, pakai double sudut.

193. $\sin (4x+x)=4sc(c^2-s^2)c+(c^4-6s^2c^2+s^4)s=5sc^4-10s^3c^2+s^5$; substitute $c^2=1-s^2$.

194. $(\cos (-2x)-\cos 8x)/2=(\cos 2x-\cos 8x)/2$.

195. $(\sin 11x+\sin (-3x))/2=(\sin 11x-\sin 3x)/2$.

196. $(\cos 11x+\cos (-5x))/2=(\cos 11x+\cos 5x)/2$.

197. Perluas jumlah/djika dan hanya jika $\cos$ dan $\sin$. Kurangi pasangan $\cos$ untuk sin·sin; jumlah $\cos$ untuk cos·cos; jumlah $\sin$ untuk sin·cos; bagi2.

198. Maximum K pada $\theta =\pi /4$, karena $\sin 2\theta \le 1$ dan equality pada $2\theta =\pi /2$.

199. $d=8\sin 2\theta \le 8$, pada $\theta =45^{\circ}$ dalam domain lancip.

200. $x\ne \pi /2+k\pi , T=\pi$; setiap periode harus memetakan $\tan 0=0$ ke titik nol sehingga T merupakan kelipatan $\pi$.

201. $1/\tan  x$ perlu $\sin \ne 0$ sekaligus $\cos \ne 0$; kosinus dan sinus standar hanya $\sin \ne 0$, termasuk $\cot (\pi /2)=0$.

202. Bagi $\sin ^2+\cos ^2=1$ dengan $\cos ^2$ atau $\sin ^2$ pada domain masing-masing.

203. Setiap cabang naik ketat, periode $\pi$, vertikal asimtot ujung; $\tan 0=0$, tanda di cabang mengikuti $x-k\pi$.

204. Branch menurun, asimtot $k\pi$, titik nol $\pi /2+k\pi$; kebalikan literal mempunyai lubang pada titik nol karena $\tan$ tak terdefinisi.

205. Sekan asimtot $\cos$ titik nol; $\csc$ asimtot $\sin$ titik nol; daerah hasil $(-\infty ,-1]\cup [1,\infty )$. Sekan genap,kosekan ganjil.

206. Arah $(1,m), \tan$ sudut $=m$; titik rasio terhadap titik asal $y/x$ mungkin tidak sama bila $c\ne 0$.

207. $OQ=pt; PQ=p\sqrt{1+t^2}; QB=W-pt; BM=W/t-p=m; QM=m\sqrt{1+t^2}; MC=H-m; MN=(H-m)\sqrt{1+t^2}$. W/(H+p)<t<min(W/p,2W/(H+p)).

208. $t=s/\sqrt{1-s^2}; OQ=ps/\sqrt{1-s^2}, PQ=p/\sqrt{1-s^2}, QB=W-OQ, BM=W\sqrt{1-s^2}/s-p, QM=W/s-p/\sqrt{1-s^2}$, syarat urutan sebelumnya.

209. $t=1/\sqrt{3}; Qx=7/\sqrt{3},m=8\sqrt{3}-7,Nx=16-19/\sqrt{3}. OQ=7/\sqrt{3}, PQ=14/\sqrt{3}, QB=8-7/\sqrt{3}, BM=m, QM=2m/\sqrt{3}, MC=19-8\sqrt{3}, MN=2(19-8\sqrt{3})/\sqrt{3}$.

210. $(-7,6)$.

211. $\operatorname{diag}(-2,-2), \operatorname{diag}(3,-4)$.

212. $R\phi =[[c\phi ,-s\phi ],[s\phi ,c\phi ]]$ analog $\psi$; hasil kali baris-kolom identities memberi $R\phi +\psi$.

213. Uraikan $(cx-sy)^2+(sx+cy)^2=(c^2+s^2)(x^2+y^2)=x^2+y^2$.

214. Jika penjumlahan diperlukan untuk menetapkan matriks, memakai matriks saat membuktikan penjumlahan melingkar; bukti dua sumbu independen.

215. $u=(1,3)\to (3,-1)\to (5,-2)$.

216. Denominator1−tan $A \tan  B=0 \Rightarrow  \cos (A+B)=0, \tan$ tak terdefinisi; juga jika kosinus A atau $B=0$ rumus tidak dapat dibentuk.

217. $40\sqrt{3}/3+1.6$. Jika measured sudut antara sinar dasar dan atas, perlu depression/horizontal info.

218. Tan3π/4=−1; gunakan sinus dan kosinus langsung, bukan singgung penjumlahan hasil bagi.


## 9. Evaluasi mandiri

Target 20/25. Periksa domain dan tanda; buktikan identitas, jangan sekadar tulis ekspresi akhir; gambar rotasi/grafik memakai skala dan sumbu.

1. $\tan  \pi /6, \cot  \pi /6, \sec  \pi /6, \csc  \pi /6$.

2. $\tan  \pi /2, \cot  \pi /2$ standar, $\sec  \pi /2, \csc  \pi /2$.

3. Sinar melalui $(-4,3), \tan$ dan $\cot$.

4. $\tan  \theta =-2$, give semua $\sin$ dan $\cos$ possibilities.

5. Domain $\tan$ dan min periode.

6. Domain $sec/\csc$ dan daerah hasil.

7. Buktikan $1+\tan ^2x=\sec ^2x$.

8. Sudut terhadap horizontal $\pi /3$, kaki samping 50, tinggi mata1.7. Berapa tinggi menara?

9. Biliar $W=8,H=12,p=7,t=1/2$. Hit M,N?

10. Untuk billiards t too large sehingga $pt\ge W$, diperkirakan Q bawah?

11. $\cos (A+B)$ identity dan $\sin (A+B)$ identity.

12. Hitung $\sin (\pi /12),\cos (\pi /12)$.

13. Hitung $\sin (-\pi /12)$.

14. $\sin  x=4/5$ dan x QII. sin2x,cos2x?

15. Jika $\cos  x=3/5, x\in [0,\pi /2]$, eksak $\sin (x/2),\cos (x/2)$?

16. Sama $\cos  x=3/5, x\in [-\pi /2,0]$, tanda dan bentuk akar?

17. Nyatakan $\sin(3x)$ dalam bentuk $s=\sin x$.

18. Hasil kali menjadi jumlah $\sin (2x)\cos (5x)$.

19. Maximum 2Ksinθcosθ pada $[0,\pi /2], K>0$.

20. Rotasi matriks $\pi /4$.

21. Rotasi $\pi /2$ dari $(-2,5)$.

22. Rotasi $-\pi /3$ dari $(2,0)$.

23. Matriks $\begin{pmatrix}3&-1\\2&4\end{pmatrix}$ times kolom $(2,-3)$.

24. Dilatasi tak seragam $(x,y)\to (2x,-3y)$, matriks dan isometri?

25. Buktikan $R\phi  R\psi =R\phi +\psi$ tanpa assuming entri perkalian komutatif untuk matriks sembarang.


## 10. Pembahasan evaluasi dan audit

1. $\sqrt{3}/3,\sqrt{3},2\sqrt{3}/3,2$.

2. Tak terdefinisi,0,tak terdefinisi,1.

3. $-3/4,-4/3$.

4. $\cos =\varepsilon /\sqrt{5}, \sin =-2\varepsilon /\sqrt{5}, \varepsilon =\pm 1$.

5. $x\ne \pi /2+k\pi ; \pi$.

6. $\sec$ mengecualikan $\cos 0, \csc$ mengecualikan sin0; keduanya $(-\infty ,-1]\cup [1,\infty )$.

7. Divide $\sin ^2+\cos ^2=1$ dengan $\cos ^2$ ketika $\cos$ tak nol.

8. $50\sqrt{3}+1.7$.

9. $M=(8,9), N=(13/2,12)$.

10. Tidak, sinar menumbuk dinding kanan atau sudut meja terlebih dahulu; rumus untuk urutan yang ditentukan tidak berlaku lagi.

11. $\cos(A+B)=\cos A\cos B-\sin A\sin B$; $\sin(A+B)=\sin A\cos B+\cos A\sin B$.

12. $(\sqrt{6}-\sqrt{2})/4,(\sqrt{6}+\sqrt{2})/4$.

13. $-(\sqrt{6}-\sqrt{2})/4$.

14. $-24/25,-7/25$.

15. $\sqrt{1/5},\sqrt{4/5}$, keduanya positif.

16. sinus sudut setengah $-\sqrt{1/5}$, kosinus sudut setengah $+\sqrt{4/5}$.

17. $3s-4s^3$.

18. $(\sin 7x-\sin 3x)/2$.

19. K pada $\theta =\pi /4$.

20. $\begin{pmatrix}\sqrt{2}/2&-\sqrt{2}/2\\\sqrt{2}/2&\sqrt{2}/2\end{pmatrix}$.

21. $(-5,-2)$.

22. $(1,-\sqrt{3})$.

23. $(9,-8)$.

24. $\operatorname{diag}(2,-3)$, bukan isometri karena norma umumnya berubah.

25. Terapkan identitas penjumlahan pada keempat entri, atau gunakan perubahan sudut polar $\theta\to\theta+\psi+\phi$. Rotasi dengan pusat yang sama komutatif, tetapi matriks umum belum tentu.


**Audit:** seluruh R1 §§11.4–11.6 hlm.266–280 dan keluarga akhir telah dicakup: tan/cot/sec/csc domain, table semua bertanda kelipatan, grafik cabang, kemiringan, tan-known tanda pairs, model tinggi/jarak/balloon dan billiards 7 jarak plus general t dan sin dengan feasibility; penjumlahan/selisih bukti two sumbu, double/half/kelipatan sudut tanda dan SC formulas, eksak π/12 kelipatan, semua hasil kali menjadi jumlah, bounded optimization, matriks koordinat bukti via polar, semua 10 rotations ×10 new titik plus dilatasi dan matriks composition. P270 cot kebalikan domain dan p276 missing kuadran clarified; Fig.11-28 p271 dan p280 exercised visually. All sumber families covered dengan original examples. Next Bab 11.2 analytic geometry; R1 chapter 11 coverage fully lengkapi.
