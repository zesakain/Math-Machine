# Bab 9.2 B — Garis parametrik, persamaan normal dan bidang 3D

**Sumber:** R8 Bab 10 §§5–7 hlm. 312–320 sampai Bab 11; R1 Bab 10 §§3–4 hlm. 236–247, halaman 248 kosong. Semua keluarga perpotongan garis, lingkaran, proyeksi 3D dan persamaan bidang dipelajari eksplisit. Contoh lintasan dalam sumber dipakai sebagai model partikel abstrak; garis berpotongan tidak otomatis menyatakan dua benda bertemu pada waktu yang sama.

## 1. Satu garis, dua representasi

| Istilah | Asal | Definisi dan status |
|---|---|---|
| Sejajar (*parallel*) | Yunani *para* (di samping), *allēlōn* (satu sama lain). | Dua arah tak nol saling sejajar jika salah satunya adalah kelipatan tak nol dari arah lainnya. Dalam konvensi R1/R8, garis yang berimpit juga dapat disebut sejajar. |
| Parametrik | *Parameter*, Yunani *para*, *metron*. | Bentuk yang memberi setiap titik dengan nilai t dari domain. |
| Intersep | Latin *intercipere*, memotong. | Perpotongan dengan sumbu koordinat yang ditentukan. |
| Determinan | Latin *determinare*, membatasi/menentukan. | Untuk dua vektor 2D, ad−bc mengukur apakah keduanya saling kelipatan. |
| Normal | Latin *norma*, siku tukang. | Vektor tak nol tegak lurus arah garis atau seluruh arah suatu bidang. |
| Persamaan implisit | Latin *implicare*, melipat bersama. | Persamaan yang menggambarkan himpunan solusi tanpa parameter eksplisit. |
| Bidang (*plane*) | Latin *planus*, datar. | Di ruang tiga dimensi, himpunan titik yang memenuhi satu persamaan linear tidak degenerat. |
| Hyperplane | Yunani *hyper*, di atas/melebihi. | Generalisasi bidang dari satu syarat linear dalam n-dimensi. |

Dua vektor perpindahan tak nol $A,B$ sejajar jika dan hanya jika $A=cB$ untuk suatu skalar $c\ne0$. Jika $c>0$, keduanya searah; jika $c<0$, berlawanan arah.

Sifat ini simetris, karena $A=cB$ memberi $B=A/c$. Sifatnya juga transitif: jika $B=dC$, maka $A=cdC$.

Untuk panah terletak $PQ$ dan $MN$, bandingkan perpindahannya, yaitu $Q-P$ dan $N-M$. Membalik urutan ujung hanya mengganti tanda faktor. Vektor nol tidak mempunyai arah geometris; jangan mendefinisikan kesejajaran geometris berdasarkan anggapan bahwa nol adalah kelipatan setiap vektor.

Untuk $A=(a,b)$ dan $B=(c,d)$ yang keduanya tak nol, berlaku

```math
A\parallel B\quad\Longleftrightarrow\quad ad-bc=0.
```

Bukti maju: jika $A=\lambda B$, berarti $a=\lambda c,b=\lambda d$. Jadi $ad-bc=\lambda cd-\lambda dc=0$.

Bukti balik: anggap $ad-bc=0$.

- Jika $c\ne0$, pilih $\lambda=a/c$. Dari $ad=bc$ diperoleh $b=\lambda d$.
- Jika $c=0$, maka $d\ne0$ karena $B$ tak nol. Persamaan $ad=0$ memberi $a=0$. Pilih $\lambda=b/d$.

Pada kedua kasus, $\lambda\ne0$ karena $A\ne0$. Jadi $A=\lambda B$. Jangan membagi dengan $c$ tanpa memeriksa kasus $c=0$.

Dalam tiga dimensi, periksa seluruh pasangan minor atau kesebandingan semua komponen; satu persamaan $ad-bc=0$ saja tidak cukup.

![Parameter garis dan normal](assets/parametric-normal.svg)

Garis analitik melalui P dengan arah A≠0:

```math
L(P,A)=\{P+tA:t\in\mathbb R\}.
```

Jika $P=(p,q)$ dan $A=(a,b)$, koordinat titik pada garis adalah

```math
x(t)=p+ta,\qquad y(t)=q+tb.
```

Garis yang melalui titik asal adalah kasus khusus $P=O$. Garis melalui titik lain dapat diperoleh melalui translasi.

Parameter $t$ pada garis lengkap mengambil semua nilai real: negatif, nol, dan positif. Untuk sinar, gunakan $t\ge0$. Untuk ruas menuju $P+A$, gunakan $0\le t\le1$. Jika diberikan dua titik berbeda $P,Q$, pilih arah $A=Q-P$.
     
Mengganti arah $A$ dengan $cA$, untuk $c\ne0$, menghasilkan garis yang sama. Alasannya, $s=ct$ bergerak melalui semua bilangan real saat $t$ bergerak melalui semua bilangan real. Yang berubah hanyalah parameterisasinya.

Jika titik pangkal baru $P'$ sudah berada pada garis, terdapat $t_0$ sehingga $P'=P+t_0A$. Maka

```math
P'+sA=P+(s+t_0)A.
```

Karena $s+t_0$ mengambil semua nilai real, himpunan titiknya tetap sama.

Dalam bidang, dua garis dengan arah sejajar berimpit atau tidak berpotongan. Untuk membedakan keduanya, periksa apakah pangkal garis kedua berada pada garis pertama. Dua garis bidang yang tidak sejajar pasti berpotongan. Dalam ruang tiga dimensi, dua garis tak sejajar masih mungkin tidak berpotongan, yaitu garis bersilangan.
     
Contoh: $P=(-3,4)$ dan $A=(1,-5)$. Persamaan parameternya $x=-3+t,\ y=4-5t$. Untuk $t=1$, hasilnya $(-2,-1)$.

Catatan sumber: R1 hlm. 238 menggunakan arah $(1,-5)$ lalu $(1,-1)$ secara tidak konsisten. Jika arah kedua dipilih, garisnya berbeda. Kita memakai arah pertama sesuai definisi.

**Model partikel.** Jika suatu partikel berangkat dari $P$ pada waktu nol dengan kecepatan tetap $A$ (satuan panjang per waktu), posisinya pada waktu $t$ adalah $P+tA$. Kelajuannya $\|A\|$.

Mengalikan kecepatan dengan skalar $c>0$ memperbesar atau memperkecil kelajuan dengan faktor $c$, tanpa mengubah garis lintasan lengkap. Untuk $c<0$, arahnya terbalik. Jika hanya waktu masa depan yang diizinkan, $t\ge0$, lintasan fisik hanya merupakan sinar, dan faktor negatif menghasilkan sinar berlawanan.

Jika $c=0$, partikel diam. Jika kecepatan berubah terhadap waktu, model linear $P+tA$ tidak berlaku secara umum.

## 2. Intersep dan perpotongan

**Intersep sumbu x.** Pada garis $P+tA$, tetapkan $y=q+tb=0$.

- Jika $b\ne0$, maka $t=-q/b$ dan intersepnya mempunyai koordinat $x=p-aq/b$.
- Jika $b=0$ dan $q=0$, seluruh garis berimpit dengan sumbu $x$.
- Jika $b=0$ dan $q\ne0$, tidak ada intersep sumbu $x$.

**Intersep sumbu y.** Tetapkan $x=p+ta=0$.

- Jika $a\ne0$, maka $t=-p/a$ dan $y=q-bp/a$.
- Jika $a=0$ dan $p=0$, garis berimpit dengan sumbu $y$.
- Jika $a=0$ dan $p\ne0$, tidak ada intersep sumbu $y$.
     
Contoh: $P=(2,1)$, $Q=(-1,5)$, sehingga $A=Q-P=(-3,4)$.

Untuk intersep sumbu $x$, ambil $y=0$. Diperoleh $t=-1/4$ dan titik $(11/4,0)$. Untuk intersep sumbu $y$, ambil $x=0$. Diperoleh $t=2/3$ dan titik $(0,11/3)$.

Dua intersep berbeda cukup untuk menggambar garis. Bila kedua intersep berada di titik asal dan garis bukan sumbu koordinat, pilih parameter lain untuk mendapatkan titik kedua.
     
Dua garis $P+tA$ dan $Q+sB$ berpotongan jika dan hanya jika ada t,s real memenuhi

```math
ta-sc=q_x-p_x,\quad tb-sd=q_y-p_y
```

Di sini $A=(a,b)$, $B=(c,d)$, dan determinan matriks koefisiennya adalah $bc-ad$.

Jika kedua arah tidak sejajar, $ad-bc\ne0$. Sistem mempunyai satu solusi unik, sebagaimana dibahas dalam eliminasi pada Bab 4.5. Jadi kedua garis pada bidang memiliki tepat satu titik perpotongan.

Jika determinan nol, arah kedua garis sejajar. Periksa apakah $Q-P$ merupakan kelipatan $A$: jika ya, kedua garis berimpit; jika tidak, keduanya tidak berpotongan.

Kesetaraan dengan masalah parameter berlaku dua arah. Setiap pasangan parameter yang memenuhi sistem menghasilkan satu titik bersama. Sebaliknya, setiap titik bersama mempunyai suatu parameter di masing-masing garis.
     
**Contoh.** Misalkan dua garis

```math
L_1=(0,2)+t(2,1),\qquad L_2=(5,0)+s(-1,2).
```

Samakan kedua koordinat:

```math
2t+s=5,\qquad t-2s=-2.
```

Dari persamaan pertama, $s=5-2t$. Substitusi ke persamaan kedua menghasilkan $5t=8$, sehingga $t=8/5$ dan $s=9/5$. Titik perpotongannya $(16/5,18/5)$.

Jika kedua garis menampilkan model lintasan partikel yang dimulai pada waktu nol, perpotongan lintasan tersebut tidak menjamin keduanya bertemu secara fisik. Untuk pertemuan, diperlukan waktu yang sama, yaitu $t=s\ge0$, dengan satuan waktu yang sesuai. Pada contoh ini $t\ne s$.

Parameter negatif menunjukkan bahwa titik perpotongan berada pada perpanjangan lintasan sebelum waktu awal. Latihan R1 nomor 7–10 diadaptasi sebagai geometri partikel abstrak, bukan prediksi tabrakan fisik.

## 3. Garis dan circle

![Sekan, tangent dan external line](assets/line-circle-intersections.svg)

Misalkan lingkaran berpusat $C$ dengan jari-jari $r>0$, serta garis parametrik $P+tA$ dengan $A\ne0$. Titik pada garis juga berada pada lingkaran tepat ketika

```math
d(P+tA,C)^2=r^2.
```

Definisikan $U=P-C$. Dengan ekspansi hasil kali titik, persamaan itu menjadi

```math
\|A\|^{2}t^{2}+2(U\cdot A)t+\|U\|^{2}-r^{2}=0.
```

Karena $A\ne0$, koefisien utama persamaan kuadrat positif. Diskriminannya adalah

```math
\Delta=4[(U\cdot A)^2-\|A\|^{2}(\|U\|^{2}-r^{2})].
```

Jika $\Delta>0$, terdapat dua nilai parameter real yang berbeda; garis memotong lingkaran di dua titik. Jika $\Delta=0$, ada satu nilai parameter ganda dan garis menyinggung lingkaran. Jika $\Delta<0$, tidak ada perpotongan real.

Rumus untuk parameter adalah

```math
t=\frac{-U\cdot A\pm\sqrt{(U\cdot A)^2+\|A\|^{2}(r^{2}-\|U\|^{2})}}{\|A\|^{2}}.
```

Setelah memperoleh parameter $t$, substitusikan kembali ke $P+tA$ untuk menemukan titik potong. Parameter tidak selalu sama dengan nilai koordinat $x$. Sebagai contoh, $x=t$ hanya jika komponen $x$ dari $P$ adalah nol dan komponen $x$ dari $A$ adalah 1.

Jika $P$ berada dalam cakram, $\|U\|\le r$, radikan tidak negatif sehingga sekurang-kurangnya ada satu titik potong. Jika $P$ berada tepat di interior, $\|U\|<r$, radikan positif dan ada dua titik potong. Jika $P$ pada batas, $t=0$ adalah salah satu akar. Bila $U\cdot A=0$, akar itu ganda dan garis menyinggung; bila tidak nol, ada titik potong lain.

Ini menjelaskan semua kasus batas pada latihan R1 nomor 18, termasuk pusat lingkaran yang bukan titik asal.
     
Cara geometris: hitung jarak minimum dari pusat $C$ ke garis. Dengan proyeksi pada arah $A$, kuadrat jarak tersebut adalah

```math
d_\perp^2=\|U\|^{2}-(U\cdot A)^2/\|A\|^{2},
```

Parameter yang menghasilkan titik terdekat dari $C$ ialah

```math
t_*=-\frac{U\cdot A}{\|A\|^2}.
```

Radikan dalam rumus kuadrat dapat ditulis $\|A\|^2(r^2-d_\perp^2)$. Akibatnya:

- Jika $d_\perp>r$, garis tidak berpotongan dengan lingkaran.
- Jika $d_\perp=r$, garis menyinggung lingkaran.
- Jika $d_\perp<r$, ada dua titik potong.

Persamaan kuadrat dan bukti geometris memberikan klasifikasi yang sama.

**Contoh 1.** Lingkaran titik asal r=5, garis (−4,3)+t(2,0). Substitusikan (−4+2t)²+9=25 ⇒ (−4+2t)²=16 ⇒ t=0,4; titik-titik (−4,3),(4,3). 
     
**Contoh 2.** Lingkaran pusat (2,−1), r=1, garis (0,0)+t(1,0). Substitusikan (t−2)²+1=1⇒t=2, garis singgung (2,0).
     
**Contoh 3.** Lingkaran berpusat di titik asal dengan $r=2$, dan garis $(-5,0)+t(1,1)$.

Setelah ekspansi, persamaan parameter adalah $2t^2-10t+21=0$. Diskriminannya $100-168=-68$. Karena negatif, tidak ada parameter real dan garis tidak berpotongan dengan lingkaran.
     
**Koreksi R1 hlm. 242.** Untuk garis $(-1,2)+t(3,-4)$ dan lingkaran berpusat $O$ berjari-jari 2, hasil ekspansi $25t^2-22t+1=0$ memang benar.

Akar-akarnya

```math
t=\frac{22\pm\sqrt{384}}{50}=\frac{11\pm4\sqrt6}{25}.
```

Sumber kemudian mengganti 22 menjadi 14 dan 11 menjadi 7 secara tidak konsisten. Pemeriksaan melalui rumus kuadrat atau identitas jumlah dan hasil kali akar memberikan jumlah $22/25$ dan hasil kali $1/25$.

Titik potong dihitung melalui $(-1+3t,2-4t)$ dengan nilai $t$ yang benar.
     
## 4. Ordinary equation untuk garis

Normal vector N=(a,b)≠0, titik alas P=(p,q). Himpunan X=(x,y) yang memenuhi $(X-P)\cdot N=0$

```math
ax+by=ap+bq=c.
```

Jika $X=P$, perpindahan nol memenuhi persamaan. Jika $X\ne P$, perpindahan $X-P$ tegak lurus terhadap $N$. Vektor arah garis adalah $D=(-b,a)$ atau negatifnya.

**Bukti dua arah.** Setiap titik $P+tD$ memenuhi persamaan karena $D\cdot N=0$. Sebaliknya, jika $(X-P)\cdot N=0$, hasil di Bab 9.2 A menunjukkan bahwa setiap vektor yang ortogonal terhadap $N$ merupakan kelipatan $D$. Jadi $X-P=tD$ untuk suatu $t$, sehingga $X$ berada pada garis tersebut.

Kita telah menunjukkan bahwa kedua bentuk persamaan menentukan himpunan titik yang sama.
     
Dari bentuk parametrik $P=(p,q),D=(u,v)\ne0$, pilih normal $N=(v,-u)$. Persamaan garis berbentuk

```math
v x-u y=vp-uq.
```

Hasil ini sama dengan menghilangkan parameter dari $x=p+tu,y=q+tv$ dengan mengalikan persamaan pertama dengan $v$ dan persamaan kedua dengan $-u$, lalu menjumlahkannya. Metode itu tetap sah jika salah satu komponen arah nol.

Sebaliknya, untuk persamaan $ax+by=c$ dengan $(a,b)\ne(0,0)$:

- Jika $b\ne0$, pilih $P=(0,c/b)$.
- Jika $b=0$, maka $a\ne0$ dan pilih $P=(c/a,0)$.
- Pada kedua kasus, vektor arah $D=(-b,a)$.

Jika $a=b=0$, persamaan $0=c$ memberikan seluruh bidang bila $c=0$ atau himpunan kosong bila $c\ne0$, bukan garis. R1 hlm. 247 menuliskan bentuk umum; syarat bahwa normal tak nol harus dinyatakan.
     
Contoh: $P=(1,-2)$, $D=(3,4)$. Pilih normal $N=(4,-3)$ dan hitung $N\cdot P=4+6=10$. Persamaan garisnya $4x-3y=10$.

Bentuk dengan gradien adalah $y=(4/3)x-10/3$, sehingga gradiennya $4/3$, sesuai perbandingan komponen arah. Vektor arah sejajar dengan garis, sedangkan normal tegak lurus terhadap garis; keduanya tidak dapat dipertukarkan.
     
Contoh lain: $P=(2,5)$, $N=(-3,7)$. Persamaannya $-3x+7y=29$, sesuai pemeriksaan $-6+35=29$. Pemeriksaan visual R8 hlm. 313 dan substitusi titik awal memastikan koefisien 7.

Pada persamaan $5x-7y=9$, jika $x=2$ diperoleh $-7y=-1$, sehingga $y=1/7$. Periksa $10-1=9$. Tanda pada contoh R8 hlm. 314 perlu ditentukan dengan langkah aljabar ini.

### 4.1 Line–line perpendicular

Ambil dua garis $N\cdot X=c$ dan $M\cdot X=d$ dengan normal tak nol. Vektor arah masing-masing dapat dipilih sebagai $(-n_y,n_x)$ dan $(-m_y,m_x)$. Hasil kali titik kedua arah sama dengan $N\cdot M$ karena

```math
(-n_y)(-m_y)+n_xm_x=n_xm_x+n_ym_y.
```

Jadi kedua garis tegak lurus jika dan hanya jika $N\cdot M=0$. Kedua garis sejajar jika dan hanya jika normalnya sejajar. Jika semua koefisien, termasuk ruas kanan, berbanding dengan faktor yang sama, garisnya berimpit.

Contoh: normal $(2,3)$ dan $(-3,2)$ menghasilkan hasil kali titik nol, sehingga garis-garisnya tegak lurus. Normal $(2,3)$ dan $(4,6)$ sejajar.
     
Untuk dua garis yang dapat ditulis $y=m_1x+b_1$ dan $y=m_2x+b_2$, normalnya $(m_1,-1)$ serta $(m_2,-1)$. Hasil kali titik normalnya $m_1m_2+1$. Maka garis-garis tersebut tegak lurus tepat ketika $m_1m_2=-1$.

Garis vertikal tidak mempunyai gradien berhingga. Jangan mencoba mengalikan “tak hingga” dengan nol. Gunakan normal: garis $x=a$ mempunyai normal $(1,0)$, dan garis $y=b$ mempunyai normal $(0,1)$; keduanya tegak lurus. Dua garis vertikal sejajar atau berimpit, demikian pula dua garis horizontal.
     
Untuk mencari garis melalui $P$ yang tegak lurus ruas $QR$ dengan $Q\ne R$, pilih normal $N=R-Q$ dan persamaan $N\cdot X=N\cdot P$.

Untuk garis melalui $P$ yang sejajar ruas $QR$, pilih arah $D=R-Q$ dan normal yang tegak lurus arah tersebut.

Contoh $Q=(-1,2),R=(4,0),P=(3,2)$. Garis tegak lurus memakai normal $(5,-2)$ dan persamaan $5x-2y=11$. Garis sejajar memakai normal $(-2,-5)$ atau $(2,5)$ dan persamaan $2x+5y=16$.
     
## 5. 3D dan nD: dot, norm, proyeksi

R8 §10.6 meminta kita memperluas SP1–SP4 dan identitas sebelumnya ke dimensi lebih tinggi. Untuk $A=(a_1,a_2,a_3)$ dan $B=(b_1,b_2,b_3)$,

```math
A\cdot B=\sum_{i=1}^3a_i b_i.
```

Penjumlahan dan perkalian skalar dilakukan per komponen. Norma adalah $\sqrt{A\cdot A}$ dan jarak antara $A,B$ adalah $\|A-B\|$. Faktor skalar dapat dikeluarkan: $(tA)\cdot B=t(A\cdot B)$, karena setiap suku dikalikan dengan $t$.

Contoh $A=(3,-1,4),B=(-2,5,3)$ memberikan $A\cdot B=1$, $\|A\|=\sqrt{26}$, serta

```math
\|A-B\|^2=25+36+1=62.
```

Koefisien proyeksi $A$ pada $B$ adalah $(A\cdot B)/(B\cdot B)=1/38$, dan vektor proyeksinya $(-2/38,5/38,3/38)$.
     
Secara aljabar, dua vektor ortogonal jika $A\cdot B=0$. Untuk dua vektor tak nol yang berpangkal sama, ini berarti sudut siku-siku pada bidang yang direntang keduanya, termasuk ketika ruang sekitarnya berdimensi tiga.

Teorema tentang norma jumlah dan selisih, Pythagoras, jajargenjang, bilinearitas, ketertutupan pada himpunan vektor tegak lurus, dan batas hukum pembatalan mengikuti sifat hasil kali titik yang tidak bergantung pada dimensi.

Contoh kegagalan pembatalan di ruang tiga dimensi: $A=(1,0,0)$, $B=(3,2,1)$, dan $C=(3,7,4)$. Walaupun $B\ne C$, berlaku $A\cdot B=A\cdot C=3$.

Tiga vektor tak nol yang saling ortogonal $A,B,C$ bebas linear. Jika $xA+yB+zC=0$, ambil hasil kali titik dengan masing-masing vektor:

```math
x\|A\|^2=0,\quad y\|B\|^2=0,\quad z\|C\|^2=0.
```

Norma kuadrat masing-masing positif, sehingga $x=y=z=0$.

Untuk basis satuan $E_1,E_2,E_3$, hasil kali titik $A\cdot E_i$ adalah komponen $a_i$. Dalam $\mathbb R^4$, misalnya $A=(1,-2,3,4)$ dan $B=(2,1,-4,5)$ memberi hasil kali titik $2-2-12+20=8$. Dalam dimensi $n$, definisinya tetap jumlah $n$ hasil kali komponen, dan bukti sifat dasarnya sama.
     
Proyeksi $A$ pada arah $B\ne0$ mempunyai koefisien $c=(A\cdot B)/(B\cdot B)$, vektor proyeksi $cB$, dan sisa yang ortogonal terhadap $B$. Dalam tiga dimensi, semua vektor yang tegak lurus terhadap $B$ membentuk bidang melalui titik asal, bukan garis seperti pada dua dimensi.

Contoh $A=(4,-2,1),B=(2,1,-1)$:

```math
A\cdot B=5,\quad B\cdot B=6,\quad c=5/6.
```

```math
P=(5/3,5/6,-5/6),\quad E=(7/3,-17/6,11/6).
```

Periksa hasil kali titik $E\cdot B=14/3-17/6-11/6=0$. Norma $A$ adalah $\sqrt{21}$ dan $A-B=(2,-3,2)$ bernorma $\sqrt{17}$. Vektor satuan searah dengan $A$ ialah $A/\sqrt{21}$.

## 6. Plane as one normal equation in R³

![Line direction and 3D plane normal](assets/plane-normal.svg)

Bidang yang melalui $P=(p,q,r)$ dengan vektor normal tak nol $N=(a,b,c)$ didefinisikan oleh

```math
\Pi=\{X:(X-P)\cdot N=0\},\quad ax+by+cz=ap+bq+cr.
```

Secara geometris, setiap perpindahan dari $P$ ke titik $X$ pada bidang tegak lurus terhadap $N$. Secara aljabar, satu persamaan linear memberi satu kendala dan dua koordinat bebas.

Tuliskan $K=N\cdot P$. Jika $c\ne0$, selesaikan $z$:

```math
z=\frac{K-ax-by}{c}.
```

Bentuk parametriknya adalah

```math
X=(0,0,K/c)+u(1,0,-a/c)+v(0,1,-b/c).
```

Kedua vektor arah pada bentuk di atas tegak lurus terhadap $N$. Keduanya bebas linear, karena komponen pertama dan kedua menentukan parameter $u$ dan $v$ secara langsung. Setiap solusi persamaan bidang dapat dituliskan dalam bentuk itu.

Jika $c=0$, pilih salah satu dari $a,b$ yang tak nol dan selesaikan koordinat yang bersesuaian. Tidak diperlukan pembagian dengan nol.

Jika $N=0$, persamaan $0=K$ menghasilkan seluruh ruang bila $K=0$, atau himpunan kosong bila $K\ne0$. Itu bukan sebuah bidang.
     
Contoh P=(−2,1,4), N=(3,−1,2), K=−6−1+8=1, persamaan 3x−y+2z=1. Test P:1. Another solution (0,−1,0), and (1,2,0). 
     
Dua bidang dengan normal tak nol $N,M$ tegak lurus jika dan hanya jika $N\cdot M=0$. Sudut antara bidang (sudut dihedral) bersesuaian dengan sudut antara normal, atau sudut suplementernya.

Contoh: $N=(2,3,1)$ dan $M=(1,-2,4)$ memberi

```math
N\cdot M=2-6+4=0.
```

Jadi kedua bidang tegak lurus, terlepas dari nilai ruas kanan persamaan bidangnya.

Mengapa sudut normal dapat digunakan? Untuk dua normal yang tidak sejajar, pilih arah perpotongan $D\ne0$ yang tegak lurus terhadap keduanya. Pada bidang yang normalnya $D$, kedua normal $N,M$ terletak di dalam bidang tersebut. Penampang kedua bidang awal adalah dua garis yang masing-masing tegak lurus dengan normalnya. Sudut antara garis penampang sama dengan sudut antara normal atau pelengkapnya. Pada kasus siku-siku, kedua sudut itu sama-sama $90^\circ$.

Arah $D$ dapat diperoleh dari dua persamaan homogen dalam tiga komponen dengan baris bebas, atau melalui hasil kali silang yang akan dipelajari nanti. Jika kedua normal sejajar, bidang-bidangnya sejajar atau berimpit; periksa ruas kanan persamaannya.
     
Satu persamaan linear dengan normal tak nol di $\mathbb R^3$ menentukan sebuah bidang, bukan garis. Garis ruang dapat ditentukan secara parametrik sebagai $P+tD$ dengan arah $D\ne0$.

Dua bidang dengan normal bebas linear berpotongan sepanjang garis. Misalnya

```math
x+y+z=3,\qquad x-y=1.
```

Ambil $y=t$. Maka $x=t+1$ dan $z=2-2t$. Garis perpotongannya

```math
X=(1,0,2)+t(1,1,-2).
```

     
**Perpotongan garis dan bidang.** Substitusikan garis $P+tD$ ke persamaan bidang $N\cdot X=K$:

```math
t(N\cdot D)=K-N\cdot P.
```

Ada tiga kemungkinan:

- $N\cdot D\ne0$: terdapat satu nilai $t$, sehingga ada satu titik potong.
- $N\cdot D=0$ dan $K=N\cdot P$: seluruh garis terletak pada bidang.
- $N\cdot D=0$ tetapi $K\ne N\cdot P$: garis tidak berpotongan dengan bidang.

Contoh: $P=(0,1,2),D=(1,2,-1)$ dan bidang $x+y+z=7$. Penyebutnya $1+2-1=2$, sedangkan jumlah koordinat awal adalah 3. Maka $t=(7-3)/2=2$ dan titik potong $(2,5,0)$.
     
**Jarak titik ke bidang.** Proyeksikan perpindahan $X-P$ pada normal tak nol $N$. Magnitudo proyeksi adalah

```math
d(X,\Pi)=\frac{|(X-P)\cdot N|}{\|N\|}=\frac{|N\cdot X-K|}{\|N\|}.
```

Sisa perpindahan tegak lurus terhadap $N$, sehingga terletak pada arah bidang. Teorema Pythagoras menunjukkan bahwa jarak yang diperoleh adalah jarak minimum, sama seperti pada proyeksi ke garis.

Untuk garis $ax+by=c$ dalam bidang dua dimensi, rumus yang bersesuaian adalah

```math
\frac{|ax+by-c|}{\sqrt{a^2+b^2}}.
```

Kedua rumus hanya sah jika vektor normal tak nol.

## 7. Latihan

Gunakan beragam tanda, kasus degenerat, dan parameter yang benar. Jangan menganggap perpotongan dua lintasan sama dengan pertemuan pada waktu yang sama.

1. Tuliskan parametrik garis lewat (2, 5), (5, 3) dan intersep pada kedua sumbu.
2. Tuliskan parametrik garis lewat (-3, 1), (-1, 5) dan intersep pada kedua sumbu.
3. Tuliskan parametrik garis lewat (4, -1), (2, 2) dan intersep pada kedua sumbu.
4. Tuliskan parametrik garis lewat (0, 6), (4, 6) dan intersep pada kedua sumbu.
5. Tuliskan parametrik garis lewat (-5, 2), (-5, 5) dan intersep pada kedua sumbu.
6. Tuliskan parametrik garis lewat (0, 0), (0, -2) dan intersep pada kedua sumbu.
7. Tuliskan parametrik garis lewat (0, 0), (3, 0) dan intersep pada kedua sumbu.
8. Tuliskan parametrik garis lewat (1, -4), (3, -1) dan intersep pada kedua sumbu.
9. Tuliskan parametrik garis lewat (3, 2), (2, 0) dan intersep pada kedua sumbu.
10. Tuliskan parametrik garis lewat (4, 4), (5, 5) dan intersep pada kedua sumbu.
11. Cari perpotongan (2, 5)+t(3, -2) dan (0, 6)+u(4, 0). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
12. Cari perpotongan (-3, 1)+t(2, 4) dan (-5, 2)+u(0, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
13. Cari perpotongan (4, -1)+t(-2, 3) dan (0, 0)+u(0, -2). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
14. Cari perpotongan (0, 6)+t(4, 0) dan (0, 0)+u(3, 0). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
15. Cari perpotongan (-5, 2)+t(0, 3) dan (1, -4)+u(2, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
16. Cari perpotongan (0, 0)+t(0, -2) dan (3, 2)+u(-1, -2). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
17. Cari perpotongan (0, 0)+t(3, 0) dan (4, 4)+u(1, 1). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
18. Cari perpotongan (1, -4)+t(2, 3) dan (2, 5)+u(3, -2). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
19. Cari perpotongan (3, 2)+t(-1, -2) dan (-3, 1)+u(2, 4). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
20. Cari perpotongan (4, 4)+t(1, 1) dan (4, -1)+u(-2, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
21. Cari perpotongan (2, 5)+t(3, -2) dan (0, 6)+u(4, 0). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
22. Cari perpotongan (-3, 1)+t(2, 4) dan (-5, 2)+u(0, 3). Untuk model partikel waktu t,u≥0, periksa apakah pertemuan serentak.
23. Ubah (2, 5)+t(3, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
24. Ubah (-3, 1)+t(2, 4) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
25. Ubah (4, -1)+t(-2, 3) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
26. Ubah (0, 6)+t(4, 0) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
27. Ubah (-5, 2)+t(0, 3) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
28. Ubah (0, 0)+t(0, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
29. Ubah (0, 0)+t(3, 0) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
30. Ubah (1, -4)+t(2, 3) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
31. Ubah (3, 2)+t(-1, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
32. Ubah (4, 4)+t(1, 1) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
33. Ubah (2, 5)+t(3, -2) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
34. Ubah (-3, 1)+t(2, 4) menjadi bentuk normal dan beri alasan kesetaraan kedua arah.
35. Garis lewat P=(2, 5) dengan normal N=(3, -2): berikan persamaan dan arah.
36. Garis lewat P=(-3, 1) dengan normal N=(2, 4): berikan persamaan dan arah.
37. Garis lewat P=(4, -1) dengan normal N=(-2, 3): berikan persamaan dan arah.
38. Garis lewat P=(0, 6) dengan normal N=(4, 0): berikan persamaan dan arah.
39. Garis lewat P=(-5, 2) dengan normal N=(0, 3): berikan persamaan dan arah.
40. Garis lewat P=(0, 0) dengan normal N=(0, -2): berikan persamaan dan arah.
41. Garis lewat P=(0, 0) dengan normal N=(3, 0): berikan persamaan dan arah.
42. Garis lewat P=(1, -4) dengan normal N=(2, 3): berikan persamaan dan arah.
43. Garis lewat P=(3, 2) dengan normal N=(-1, -2): berikan persamaan dan arah.
44. Garis lewat P=(4, 4) dengan normal N=(1, 1): berikan persamaan dan arah.
45. Garis lewat P=(2, 5) dengan normal N=(3, -2): berikan persamaan dan arah.
46. Garis lewat P=(-3, 1) dengan normal N=(2, 4): berikan persamaan dan arah.
47. Apakah garis 2x+3y=-2 dan 4x-2y=1 tegak lurus?
48. Apakah garis -4x+2y=-1 dan 2x+4y=2 tegak lurus?
49. Apakah garis -3x-2y=0 dan -1x+3y=3 tegak lurus?
50. Apakah garis 4y=1 dan 4x=4 tegak lurus?
51. Apakah garis -3x=2 dan 1x+3y=5 tegak lurus?
52. Apakah garis 2x=3 dan -2y=6 tegak lurus?
53. Apakah garis 3y=4 dan 4x=7 tegak lurus?
54. Apakah garis -3x+2y=5 dan 2x+3y=8 tegak lurus?
55. Apakah garis 2x-1y=6 dan -2y=9 tegak lurus?
56. Apakah garis -1x+1y=7 dan 1x+1y=10 tegak lurus?
57. Apakah garis 2x+3y=8 dan 4x-2y=11 tegak lurus?
58. Apakah garis -4x+2y=9 dan 2x+4y=12 tegak lurus?
59. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (0, 0), r=7; sketsa.
60. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (0, 0), r=3; sketsa.
61. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (2, 1), r=2; sketsa.
62. Tentukan perpotongan (2, 5)+t(3, -2) dengan lingkaran pusat (-2, 4), r=3; sketsa.
63. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (0, 0), r=7; sketsa.
64. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (0, 0), r=3; sketsa.
65. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (2, 1), r=2; sketsa.
66. Tentukan perpotongan (4, -1)+t(-2, 3) dengan lingkaran pusat (-2, 4), r=3; sketsa.
67. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (0, 0), r=7; sketsa.
68. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (0, 0), r=3; sketsa.
69. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (2, 1), r=2; sketsa.
70. Tentukan perpotongan (0, 6)+t(4, 0) dengan lingkaran pusat (-2, 4), r=3; sketsa.
71. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (0, 0), r=7; sketsa.
72. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (0, 0), r=3; sketsa.
73. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (2, 1), r=2; sketsa.
74. Tentukan perpotongan (-5, 2)+t(0, 3) dengan lingkaran pusat (-2, 4), r=3; sketsa.
75. A=(-5, -2, 3), B=(1, 2, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
76. A=(-4, -1, 2), B=(2, 1, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
77. A=(-3, 0, 1), B=(3, 0, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
78. A=(-2, 1, 0), B=(4, -1, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
79. A=(-1, 2, -1), B=(1, -2, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
80. A=(0, -2, -2), B=(2, -3, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
81. A=(1, -1, -3), B=(3, 2, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
82. A=(2, 0, 3), B=(4, 1, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
83. A=(3, 1, 2), B=(1, 0, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
84. A=(4, 2, 1), B=(2, -1, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
85. A=(5, -2, 0), B=(3, -2, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
86. A=(6, -1, -1), B=(4, -3, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
87. A=(7, 0, -2), B=(1, 2, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
88. A=(8, 1, -3), B=(2, 1, 0). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
89. A=(9, 2, 3), B=(3, 0, 1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
90. A=(10, -2, 2), B=(4, -1, -1). Hitung A·B, koefisien proyeksi, vektor proyeksi, sisa, norma A dan jarak.
91. Bidang melalui (-3, -2, 4), normal (1, 2, -2); cari persamaan dan satu titik lain.
92. Bidang melalui (-2, -1, 3), normal (2, 1, -1); cari persamaan dan satu titik lain.
93. Bidang melalui (-1, 0, 2), normal (3, 0, 0); cari persamaan dan satu titik lain.
94. Bidang melalui (0, 1, 1), normal (1, -1, 1); cari persamaan dan satu titik lain.
95. Bidang melalui (1, 2, 0), normal (2, 2, 2); cari persamaan dan satu titik lain.
96. Bidang melalui (2, -2, -1), normal (3, 1, -2); cari persamaan dan satu titik lain.
97. Bidang melalui (3, -1, -2), normal (1, 0, -1); cari persamaan dan satu titik lain.
98. Bidang melalui (4, 0, 4), normal (2, -1, 0); cari persamaan dan satu titik lain.
99. Bidang melalui (5, 1, 3), normal (3, 2, 1); cari persamaan dan satu titik lain.
100. Bidang melalui (6, 2, 2), normal (1, 1, 2); cari persamaan dan satu titik lain.
101. Bidang melalui (7, -2, 1), normal (2, 0, -2); cari persamaan dan satu titik lain.
102. Bidang melalui (8, -1, 0), normal (3, -1, -1); cari persamaan dan satu titik lain.
103. Apakah bidang 1x-2y=0 tegak lurus bidang 1x-2y+1z=1?
104. Apakah bidang 2x-1y+1z=1 tegak lurus bidang -1x-2y=0?
105. Apakah bidang 3x+2z=2 tegak lurus bidang 3x+3z=-1?
106. Apakah bidang 1x+1y+3z=3 tegak lurus bidang 1x-1y=-2?
107. Apakah bidang 2x-2y+4z=4 tegak lurus bidang 2x-2y+5z=-3?
108. Apakah bidang 3x-1y=5 tegak lurus bidang -1x-3y=-4?
109. Apakah bidang 1x+1z=6 tegak lurus bidang 1x+2z=-5?
110. Apakah bidang 2x+1y+2z=7 tegak lurus bidang 1x-2y=-6?
111. Apakah bidang 3x-2y+3z=8 tegak lurus bidang 3x-2y+4z=-7?
112. Apakah bidang 1x-1y+4z=9 tegak lurus bidang -1x-1y=-8?
113. Potong garis (-2, 0, 3)+t(1, -1, -1) dengan bidang 1x+1y+1z=2.
114. Potong garis (-1, 1, 3)+t(1, 0, -1) dengan bidang 1x+1y+1z=3.
115. Potong garis (0, 2, 3)+t(1, 1, -1) dengan bidang 1x+1y+1z=4.
116. Potong garis (1, 0, 3)+t(1, -1, -1) dengan bidang 1x+1y+1z=5.
117. Potong garis (2, 1, 3)+t(1, 0, -1) dengan bidang 1x+1y+1z=6.
118. Potong garis (3, 2, 3)+t(1, 1, -1) dengan bidang 1x+1y+1z=7.
119. Potong garis (4, 0, 3)+t(1, -1, -1) dengan bidang 1x+1y+1z=8.
120. Potong garis (5, 1, 3)+t(1, 0, -1) dengan bidang 1x+1y+1z=9.
121. Buktikan determinan nol jika dan hanya jika kedua vektor tak nol sejajar.
122. Buktikan dua garis nonsejajar mempunyai tepat satu titik bersama.
123. Buktikan garis lewat titik dalam cakram berjari-jari r>0 memotong batasnya.
124. Apakah intersep sumbu x dapat berupa satu garis?
125. Bukti ekspansi (A+B)·(A−B).
126. Tunjukkan |A+B|² dan |A−B|² memberi hukum jajargenjang.
127. Untuk |A+B|=|A−B|, buktikan A·B=0.
128. Buktikan |A·B|≤|A||B| dari proyeksi.
129. Jika A,B,C tak nol dan saling ortogonal, xA+yB+zC=0, apa koefisiennya?
130. Jika A=(a,b,c), apa A·e1,A·e2,A·e3?
131. Definisikan hasil kali titik di R4 dan sifat SP1–4.
132. Buktikan sifat SP di R^n.
133. Apakah 0x+0y+0z=0 bidang?
134. Mengapa normal yang proporsional belum cukup untuk memastikan dua bidang sama?
135. Apakah garis berbentuk P+tD termasuk titik P−D?
136. Apakah perpindahan dua partikel yang bertemu pada satu koordinat selalu berarti pertemuan serentak?
137. Tunjukkan proyeksi tidak bergantung pada skala normal tak nol.

## 8. Kunci latihan dan pembahasan

1. (2, 5)+t(3, -2); sumbu x: t=5/2, X=(19/2, 0); sumbu y: t=-2/3, Y=(0, 19/3).
2. (-3, 1)+t(2, 4); sumbu x: t=-1/4, X=(-7/2, 0); sumbu y: t=3/2, Y=(0, 7).
3. (4, -1)+t(-2, 3); sumbu x: t=1/3, X=(10/3, 0); sumbu y: t=2, Y=(0, 5).
4. (0, 6)+t(4, 0); sumbu x: tidak ada; sumbu y: t=0, Y=(0, 6).
5. (-5, 2)+t(0, 3); sumbu x: t=-2/3, X=(-5, 0); sumbu y: tidak ada.
6. (0, 0)+t(0, -2); sumbu x: t=0, X=(0, 0); sumbu y: seluruh garis.
7. (0, 0)+t(3, 0); sumbu x: seluruh garis; sumbu y: t=0, Y=(0, 0).
8. (1, -4)+t(2, 3); sumbu x: t=4/3, X=(11/3, 0); sumbu y: t=-1/2, Y=(0, -11/2).
9. (3, 2)+t(-1, -2); sumbu x: t=1, X=(2, 0); sumbu y: t=3, Y=(0, -4).
10. (4, 4)+t(1, 1); sumbu x: t=-4, X=(0, 0); sumbu y: t=-4, Y=(0, 0).
11. t=-1/2, u=1/8, titik (1/2, 6); tidak terbukti bertemu pada waktu yang sama.
12. t=-1, u=-5/3, titik (-5, -3); tidak terbukti bertemu pada waktu yang sama.
13. t=2, u=-5/2, titik (0, 5); tidak terbukti bertemu pada waktu yang sama.
14. sejajar berbeda, kosong
15. t=-5, u=-3, titik (-5, -13); tidak terbukti bertemu pada waktu yang sama.
16. t=2, u=3, titik (0, -4); tidak terbukti bertemu pada waktu yang sama.
17. t=0, u=-4, titik (0, 0); tidak terbukti bertemu pada waktu yang sama.
18. t=29/13, u=15/13, titik (71/13, 35/13); tidak terbukti bertemu pada waktu yang sama.
19. sejajar berbeda, kosong
20. t=-2, u=1, titik (2, 2); tidak terbukti bertemu pada waktu yang sama.
21. t=-1/2, u=1/8, titik (1/2, 6); tidak terbukti bertemu pada waktu yang sama.
22. t=-1, u=-5/3, titik (-5, -3); tidak terbukti bertemu pada waktu yang sama.
23. 2x+3y=19; N=(2, 3), N·D=0, N·P=19; arah balik mengikuti solusi satu persamaan linear.
24. -4x+2y=14; N=(-4, 2), N·D=0, N·P=14; arah balik mengikuti solusi satu persamaan linear.
25. -3x-2y=-10; N=(-3, -2), N·D=0, N·P=-10; arah balik mengikuti solusi satu persamaan linear.
26. 4y=24; N=(0, 4), N·D=0, N·P=24; arah balik mengikuti solusi satu persamaan linear.
27. -3x=15; N=(-3, 0), N·D=0, N·P=15; arah balik mengikuti solusi satu persamaan linear.
28. 2x=0; N=(2, 0), N·D=0, N·P=0; arah balik mengikuti solusi satu persamaan linear.
29. 3y=0; N=(0, 3), N·D=0, N·P=0; arah balik mengikuti solusi satu persamaan linear.
30. -3x+2y=-11; N=(-3, 2), N·D=0, N·P=-11; arah balik mengikuti solusi satu persamaan linear.
31. 2x-1y=4; N=(2, -1), N·D=0, N·P=4; arah balik mengikuti solusi satu persamaan linear.
32. -1x+1y=0; N=(-1, 1), N·D=0, N·P=0; arah balik mengikuti solusi satu persamaan linear.
33. 2x+3y=19; N=(2, 3), N·D=0, N·P=19; arah balik mengikuti solusi satu persamaan linear.
34. -4x+2y=14; N=(-4, 2), N·D=0, N·P=14; arah balik mengikuti solusi satu persamaan linear.
35. 3x-2y=-4; arah (2, 3).
36. 2x+4y=-2; arah (-4, 2).
37. -2x+3y=-11; arah (-3, -2).
38. 4x=0; arah (0, 4).
39. 3y=6; arah (-3, 0).
40. -2y=0; arah (2, 0).
41. 3x=0; arah (0, 3).
42. 2x+3y=-10; arah (-3, 2).
43. -1x-2y=-7; arah (2, -1).
44. 1x+1y=8; arah (-1, 1).
45. 3x-2y=-4; arah (2, 3).
46. 2x+4y=-2; arah (-4, 2).
47. N·M=2; tidak.
48. N·M=0; ya.
49. N·M=-3; tidak.
50. N·M=0; ya.
51. N·M=-3; tidak.
52. N·M=0; ya.
53. N·M=0; ya.
54. N·M=0; ya.
55. N·M=2; tidak.
56. N·M=0; ya.
57. N·M=2; tidak.
58. N·M=0; ya.
59. Persamaan 13t² -8t -20=0; Δ=1104; t=(8±√1104)/26; titik diberikan dengan memasukkan tiap t ke (2, 5)+t(3, -2).
60. Persamaan 13t² -8t +20=0; Δ=-976; tidak ada.
61. Persamaan 13t² -16t +12=0; Δ=-368; tidak ada.
62. Persamaan 13t² +20t +8=0; Δ=-16; tidak ada.
63. Persamaan 13t² -22t -32=0; Δ=2148; t=(22±√2148)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
64. Persamaan 13t² -22t +8=0; Δ=68; t=(22±√68)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
65. Persamaan 13t² -20t +4=0; Δ=192; t=(20±√192)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
66. Persamaan 13t² -54t +52=0; Δ=212; t=(54±√212)/26; titik diberikan dengan memasukkan tiap t ke (4, -1)+t(-2, 3).
67. Persamaan 16t² +0t -13=0; Δ=832; t=(0±√832)/32; titik diberikan dengan memasukkan tiap t ke (0, 6)+t(4, 0).
68. Persamaan 16t² +0t +27=0; Δ=-1728; tidak ada.
69. Persamaan 16t² -16t +25=0; Δ=-1344; tidak ada.
70. Persamaan 16t² +16t -1=0; Δ=320; t=(-16±√320)/32; titik diberikan dengan memasukkan tiap t ke (0, 6)+t(4, 0).
71. Persamaan 9t² +12t -20=0; Δ=864; t=(-12±√864)/18; titik diberikan dengan memasukkan tiap t ke (-5, 2)+t(0, 3).
72. Persamaan 9t² +12t +20=0; Δ=-576; tidak ada.
73. Persamaan 9t² +6t +46=0; Δ=-1620; tidak ada.
74. Persamaan 9t² -12t +4=0; Δ=0; t=2/3 (tangen); titik diberikan dengan memasukkan tiap t ke (-5, 2)+t(0, 3).
75. Hasil kali titik =-12; koefisien=-2; proyeksi=(-2, -4, 2); sisa=(-3, 2, 1); norma √38, jarak √68; sisa·B=0.
76. Hasil kali titik =-9; koefisien=-9/5; proyeksi=(-18/5, -9/5, 0); sisa=(-2/5, 4/5, 2); norma √21, jarak √44; sisa·B=0.
77. Hasil kali titik =-8; koefisien=-4/5; proyeksi=(-12/5, 0, -4/5); sisa=(-3/5, 0, 9/5); norma √10, jarak √36; sisa·B=0.
78. Hasil kali titik =-9; koefisien=-1/2; proyeksi=(-2, 1/2, 1/2); sisa=(0, 1/2, -1/2); norma √5, jarak √41; sisa·B=0.
79. Hasil kali titik =-5; koefisien=-1; proyeksi=(-1, 2, 0); sisa=(0, 0, -1); norma √6, jarak √21; sisa·B=0.
80. Hasil kali titik =4; koefisien=2/7; proyeksi=(4/7, -6/7, 2/7); sisa=(-4/7, -8/7, -16/7); norma √8, jarak √14; sisa·B=0.
81. Hasil kali titik =4; koefisien=2/7; proyeksi=(6/7, 4/7, -2/7); sisa=(1/7, -11/7, -19/7); norma √11, jarak √17; sisa·B=0.
82. Hasil kali titik =8; koefisien=8/17; proyeksi=(32/17, 8/17, 0); sisa=(2/17, -8/17, 3); norma √13, jarak √14; sisa·B=0.
83. Hasil kali titik =5; koefisien=5/2; proyeksi=(5/2, 0, 5/2); sisa=(1/2, 1, -1/2); norma √14, jarak √6; sisa·B=0.
84. Hasil kali titik =5; koefisien=5/6; proyeksi=(5/3, -5/6, -5/6); sisa=(7/3, 17/6, 11/6); norma √21, jarak √17; sisa·B=0.
85. Hasil kali titik =19; koefisien=19/13; proyeksi=(57/13, -38/13, 0); sisa=(8/13, 12/13, 0); norma √29, jarak √4; sisa·B=0.
86. Hasil kali titik =26; koefisien=1; proyeksi=(4, -3, 1); sisa=(2, 2, -2); norma √38, jarak √12; sisa·B=0.
87. Hasil kali titik =9; koefisien=3/2; proyeksi=(3/2, 3, -3/2); sisa=(11/2, -3, -1/2); norma √53, jarak √41; sisa·B=0.
88. Hasil kali titik =17; koefisien=17/5; proyeksi=(34/5, 17/5, 0); sisa=(6/5, -12/5, -3); norma √74, jarak √45; sisa·B=0.
89. Hasil kali titik =30; koefisien=3; proyeksi=(9, 0, 3); sisa=(0, 2, 0); norma √94, jarak √44; sisa·B=0.
90. Hasil kali titik =40; koefisien=20/9; proyeksi=(80/9, -20/9, -20/9); sisa=(10/9, 2/9, 38/9); norma √108, jarak √46; sisa·B=0.
91. 1x+2y-2z=-15; titik lain (-1, -3, 4).
92. 2x+1y-1z=-8; titik lain (-1, -3, 3).
93. 3x=-3; titik lain (-1, -3, 2).
94. 1x-1y+1z=0; titik lain (-1, 0, 1).
95. 2x+2y+2z=6; titik lain (3, 0, 0).
96. 3x+1y-2z=6; titik lain (3, -5, -1).
97. 1x-1z=5; titik lain (3, -2, -2).
98. 2x-1y=8; titik lain (3, -2, 4).
99. 3x+2y+1z=20; titik lain (7, -2, 3).
100. 1x+1y+2z=12; titik lain (7, 1, 2).
101. 2x-2z=12; titik lain (7, -4, 1).
102. 3x-1y-1z=25; titik lain (7, -4, 0).
103. Dot normal 5; tidak.
104. Dot normal 0; ya.
105. Dot normal 15; tidak.
106. Dot normal 0; ya.
107. Dot normal 28; tidak.
108. Dot normal 0; ya.
109. Dot normal 3; tidak.
110. Dot normal 0; ya.
111. Dot normal 25; tidak.
112. Dot normal 0; ya.
113. t=-1, X=(-3, 1, 4).
114. semua titik.
115. t=-1, X=(-1, 1, 4).
116. t=-1, X=(0, 1, 4).
117. semua titik.
118. t=-1, X=(2, 1, 4).
119. t=-1, X=(3, 1, 4).
120. semua titik.
121. Jika B=kA maka determinan nol. Sebaliknya pilih koordinat A yang tak nol, pakai determinan nol untuk menunjukkan B=kA; k≠0.
122. Sistem tD-uE=Q-P memiliki determinan tak nol, sehingga solusi unik, dan satu titik tersebut ada.
123. Untuk W=P-C, |W|²≤r², diskriminan/4=(W·D)²+|D|²(r²-|W|²)≥0. Semua akar memberi titik batas.
124. Ya, garis y=0 berimpit dengan sumbu; jika paralel tak berimpit tidak ada.
125. Distribusi dan simetri membatalkan suku campuran; hasil |A|²−|B|².
126. Jumlah kedua norma kuadrat =2|A|²+2|B|², karena suku campuran berlawanan.
127. Kuadratkan, ekspansi dan kurangi: 4A·B=0. Untuk arah geometris keduanya tak nol.
128. B tak nol: |A−cB|²=|A|²−(A·B)²/|B|²≥0; B=0 langsung.
129. Dot dengan A memberi x|A|²=0, sehingga x=0; analog y=z=0.
130. a,b,c, karena basis unit hanya satu koordinat 1.
131. Hasil kali titik =jumlah a_i b_i; simetri, distributif, homogen, positif definit mengikuti masing-masing sifat bilangan real.
132. Setiap identitas SP1–3 berlaku per komponen, lalu jumlahkan. SP4: jumlah a_i²≥0, nol jika dan hanya jika setiap a_i=0.
133. Bukan, seluruh R³. Jika konstanta tidak nol, himpunan kosong.
134. Konstanta harus mengalami faktor proporsional yang sama; jika tidak bidang sejajar berbeda.
135. Ya, t=−1. Pada sinar t≥0 titik tersebut tidak masuk.
136. Tidak, parameter masing-masing dapat berbeda, dan harus diperiksa domain waktu.
137. Untuk kB, koefisien menjadi c/k; dikalikan kB kembali cB.

## 9. Evaluasi mandiri

Kerjakan tanpa melihat kunci. Bedakan representasi, operasi, dan kondisi eksistensi. Sasaran 20/25; soal bukti harus menuliskan alasan.

1. Parametrik dari (3,−1) ke (−1,7); uji apakah (1,3) ada.
2. Intersep dari (2,−4)+t(1,2).
3. Intersep garis x=4.
4. Cari perpotongan (1,1)+t(2,3) dan (5,1)+u(−2,3).
5. Kenapa (0,0)+t(1,1) dan (0,3)+u(2,2) tidak bertemu?
6. Cari t dan u bagi (0,0)+t(3,1) dan (6,2)+u(−3,−1).
7. Bandingkan dua lintasan melalui (0,0) arah (1,2), dan melalui (2,2) arah (−1,0).
8. Ubah (−2,1)+t(3,5) ke persamaan biasa.
9. Persamaan garis melalui (1,4) normal (−2,3).
10. Apakah garis 2x+y=5 dan −x+2y=8 tegak lurus?
11. Garis horizontal dan vertikal apakah tegak lurus walau slope vertikal tak terdefinisi?
12. Potong garis (0,2)+t(1,0) dengan x²+y²=4.
13. Potong garis (0,4)+t(1,0) dengan x²+y²=9.
14. Potong garis (2,1)+t(0,1) dengan lingkaran pusat (2,3), r=4.
15. Buktikan setiap garis melalui titik interior cakram menghasilkan dua titik berbeda.
16. Hitung dot, norma, jarak A=(2,−3,4), B=(−1,1,2).
17. Proyeksikan A=(2,3,4) ke B=(1,1,0).
18. Proyeksikan A=(1,−1,2) ke B=(0,0,0).
19. Buktikan |A+B|²=|A|²+|B|² jika A·B=0 di R4.
20. Apakah tiga vektor unit standar R³ bebas linear?
21. Bidang melalui (1,2,3) normal (2,−1,4).
22. Tentukan apakah bidang x+y−z=1 dan x−y=4 tegak lurus.
23. Apakah 2x−4y+6z=8 dan x−2y+3z=5 sama?
24. Potong P=(1,2,0), D=(1,1,−1) dengan x+y+z=6.
25. Jarak (2,3,−1) ke bidang x+2y+2z=0.

## 10. Kunci evaluasi dan audit sumber

1. (3,−1)+t(−4,8); t=1/2, ya.
2. sumbu x t=2, (4,0); sumbu y t=−2, (0,−8).
3. (4,0) pada x; tidak ada pada y.
4. t=u=1; (3,4).
5. Arah proporsional, perpindahan (0,3) tidak proporsional dengan arah.
6. Garis berimpit, t+u=2. Jika t=u≥0, t=u=1.
7. Perpotongan (1,2), t=1,u=1: serentak jika satuan waktu sama.
8. 5x−3y=−13; normal (5,−3).
9. −2x+3y=10.
10. 2(−1)+1(2)=0, ya.
11. Ya, arah (1,0),(0,1) hasil kali titik nol.
12. t=0, satu titik (0,2).
13. t²=−7, tidak ada.
14. (1+t−3)²=16, t=6 atau −2; (2,7),(2,−1).
15. Δ/4=(W·D)²+|D|²(r²−|W|²)>0.
16. Hasil kali titik =3; |A|=√29; A−B=(3,−4,2), jarak √29.
17. c=5/2, proyeksi (5/2,5/2,0), sisa (−1/2,1/2,4), hasil kali titik vektor sisa dengan B=0.
18. Tak terdefinisi, penyebut nol.
19. Distribusi dan simetri; suku campuran 2A·B=0.
20. Ya, hasil kali titik dengan tiap vektor memberikan masing-masing koefisien nol.
21. 2x−y+4z=12.
22. Hasil kali titik (1,1,−1)·(1,−1,0)=0, ya.
23. Tidak, konstanta pertama semestinya 10 untuk berimpit; sejajar berbeda.
24. P hasil kali titik dengan N=3,D hasil kali titik dengan N=1,t=3, titik (4,5,−3).
25. |2+6−2|/√9=2.

**Audit:** R8 §§10.5–10.7 meliputi normal, konversi koordinat, ketegaklurusan, SP1–4 di R³/Rⁿ, proyeksi, norma/jarak, kebebasan tiga vektor ortogonal, basis koordinat, persamaan bidang dan normal pasangan bidang. R1 §§10.3–10.4 mencakup sejajar jika dan hanya jika determinan nol, garis parametrik, intersep kedua sumbu, perpotongan lintasan, lingkaran berpusat sembarang dan bukti cakram, serta ekuivalensi persamaan biasa.

Sumber p238 dan p242 diuji secara aljabar; koreksi ditulis eksplisit. Semua soal latihan dan evaluasi merupakan contoh baru; tidak menyalin kumpulan soal sumber.
