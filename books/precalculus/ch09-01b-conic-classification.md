# Bab PC 9.1 B — Menyatukan irisan kerucut: klasifikasi, degenerasi dan bola Dandelin

> **Pertanyaan utama:** bila sebuah persamaan kuadrat dalam dua variabel tidak ditulis dalam bentuk standar, bagaimana kita mengetahui kurva yang ditentukannya? Mengapa mengiris sebuah kerucut dengan bidang menghasilkan elips, parabola, atau hiperbola?

Kita telah mengenal definisi geometris konik melalui fokus dan jarak, beserta persamaan koordinat lingkaran, elips, parabola dan hiperbola. Sekarang kita akan menghubungkan tiga sudut pandang: persamaan kuadrat umum, orientasi bidang yang memotong kerucut di ruang tiga dimensi, dan pembuktian sifat fokus melalui bola yang menyinggung bidang tersebut.

Tidak setiap persamaan kuadrat dua variabel menghasilkan kurva konik nondegenerat. Ada persamaan yang hanya menghasilkan dua garis, satu garis, satu titik, atau himpunan kosong. Kita akan menuliskan syarat yang membedakan kasus-kasus itu.

## 1. Persamaan kuadrat umum dalam dua variabel

### 1.1 Persamaan dan himpunan titik

Bentuk umum yang kita telaah adalah

```math
Ax^2+Bxy+Cy^2+Dx+Ey+F=0,
```

dengan $A,B,C,D,E,F$ real. Bagian kuadrat adalah $Ax^2+Bxy+Cy^2$. Suku $Bxy$ disebut suku silang (*cross term*) karena memuat kedua variabel sekaligus.

Jika sekurang-kurangnya salah satu dari $A,B,C$ bukan nol, persamaan berderajat dua. Jika semuanya nol, persamaan turun menjadi persamaan linear atau konstanta; kasus tersebut tetap akan kita tangani.

Himpunan penyelesaian persamaan dua variabel tidak selalu merupakan grafik dari satu fungsi $y=f(x)$. Sebagai contoh, pada lingkaran tertentu satu absis memungkinkan dua ordinat. Yang kita klasifikasikan adalah himpunan semua pasangan $(x,y)$ yang memenuhi persamaan, bukan hanya grafik yang lolos uji garis vertikal.

Konik berasal dari istilah Yunani yang berkaitan dengan *kōnos*, kerucut. Kata degenerat berkaitan dengan Latin *degenerare*, menyimpang dari bentuk asal. Dalam klasifikasi ini degenerasi berarti bentuk kuadrat khusus yang kehilangan bentuk kurva konik nondegenerat; istilah tersebut bukan penilaian kualitas kurva.

### 1.2 Persamaan tanpa suku silang: dua pusat kuadrat

Sebelum menangani $Bxy$, perhatikan

```math
Ax^2+Cy^2+Dx+Ey+F=0
```

dengan $A\ne0$ dan $C\ne0$. Lengkapi kuadrat untuk masing-masing variabel:

```math
A\left(x+\frac{D}{2A}\right)^2
+C\left(y+\frac{E}{2C}\right)^2
=\frac{D^2}{4A}+\frac{E^2}{4C}-F.
```

Kita dapat mengganti koordinat dengan

```math
u=x+\frac{D}{2A},\qquad
v=y+\frac{E}{2C}.
```

Ini translasi, yaitu perpindahan titik asal tanpa mengubah panjang atau sudut. Dengan menamai ruas kanan $K$, persamaan menjadi

```math
Au^2+Cv^2=K.
```

Jika $A,C$ bertanda sama, kita dapat mengalikan seluruh persamaan dengan $-1$ bila keduanya negatif. Setelah langkah ini, kedua koefisien positif. Saat $K>0$, pembagian dengan $K$ memberi persamaan elips; jika $A=C$, elips tersebut lingkaran.

Jika $K=0$, kedua suku taknegatif harus nol. Himpunan solusi satu titik, yakni pusat. Jika $K<0$, kedua suku taknegatif tidak mungkin menghasilkan bilangan negatif; tidak ada titik real.

Jika $A,C$ berlainan tanda, bentuknya hiperbola bila $K\ne0$. Jika $K=0$ persamaan dapat difaktorkan menjadi dua faktor linear, sehingga menghasilkan dua garis berpotongan.

Jadi tanda koefisien kuadrat saja belum cukup. Kita juga harus mengetahui nilai $K$ setelah melengkapi kuadrat.

### 1.3 Jika hanya satu variabel dikuadratkan

Misalkan $A\ne0,C=0,B=0$. Persamaan berbentuk

```math
Ax^2+Dx+Ey+F=0.
```

Lengkapi kuadrat untuk $x$:

```math
A\left(x+\frac D{2A}\right)^2+Ey+
\left(F-\frac{D^2}{4A}\right)=0.
```

Jika $E\ne0$, kita dapat mengisolasi $y$ sehingga diperoleh grafik parabola. Nilai koefisien dan lokasi puncak dibaca dari bentuk kuadrat sempurna.

Jika $E=0$, persamaan hanya membatasi $x$. Dengan $h=-D/(2A)$:

```math
(x-h)^2=\frac{D^2/(4A)-F}{A}.
```

Ruas kanan positif menghasilkan dua nilai $x$, dan untuk setiap nilai itu $y$ bebas. Himpunan solusi dua garis vertikal sejajar. Ruas kanan nol menghasilkan satu garis. Ruas kanan negatif menghasilkan himpunan kosong.

Kasus ketika hanya $y$ dikuadratkan sama setelah peran variabel ditukar.

## 2. Rotasi untuk menghapus suku silang

### 2.1 Rotasi koordinat, bukan meregangkan kurva

Suku $Bxy$ dapat menunjukkan bahwa sumbu alami kurva tidak sejajar dengan sumbu koordinat awal. Kita mencari sistem koordinat yang diputar sedemikian rupa agar tidak ada suku silang.

Gunakan substitusi rotasi

```math
x=u\cos\theta-v\sin\theta,\qquad
y=u\sin\theta+v\cos\theta.
```

Ini menyatakan bahwa arah sumbu baru $u$ adalah $(\cos\theta,\sin\theta)$ dan arah sumbu baru $v$ adalah $(-\sin\theta,\cos\theta)$.

Koordinat dapat dipulihkan:

```math
u=x\cos\theta+y\sin\theta,\qquad
v=-x\sin\theta+y\cos\theta.
```

Kedua transformasi saling invers karena $\cos^2\theta+\sin^2\theta=1$. Selain itu

```math
x^2+y^2=u^2+v^2.
```

Dengan mengganti $x,y,u,v$ oleh selisih koordinat dua titik, kita juga mendapatkan bahwa jarak antartitik tetap. Jadi rotasi mengubah cara kita menamai titik, bukan panjang dan sudut kurva.

### 2.2 Menghitung koefisien baru

Untuk memperpendek penulisan pada derivasi, pakai $c=\cos\theta$ dan $s=\sin\theta$.

```math
x^2=c^2u^2-2csuv+s^2v^2,
```

```math
xy=csu^2+(c^2-s^2)uv-csv^2,
```

```math
y^2=s^2u^2+2csuv+c^2v^2.
```

Substitusi ke bagian kuadrat dan kumpulkan koefisien:

```math
\begin{aligned}
A'&=Ac^2+Bcs+Cs^2,\\
B'&=-2Acs+B(c^2-s^2)+2Ccs,\\
C'&=As^2-Bcs+Cc^2.
\end{aligned}
```

Suku silang baru hilang jika $B'=0$. Karena $\sin2\theta=2cs$ dan $\cos2\theta=c^2-s^2$,

```math
B'=(C-A)\sin2\theta+B\cos2\theta.
```

Kita ingin menyelesaikan

```math
(A-C)\sin2\theta=B\cos2\theta.
```

Jika $A=C,B=0$, bagian kuadrat sudah berbentuk $A(x^2+y^2)$. Setiap rotasi mempertahankan bentuk tanpa suku silang.

Jika pasangan $(A-C,B)$ tidak nol, letakkan

```math
r=\sqrt{(A-C)^2+B^2}>0.
```

Pilih sudut $2\theta$ sehingga

```math
\cos2\theta=\frac{A-C}{r},\qquad
\sin2\theta=\frac B r.
```

Pasangan ruas kanan berada pada lingkaran satuan, sehingga sudut tersebut ada. Kedua nilai memenuhi persamaan yang diinginkan. Maka $B'=0$.

Kita dapat menulis $\tan2\theta=B/(A-C)$ bila pembagian dan tangen terdefinisi, tetapi memilih sudut hanya dari nilai tangen dapat menimbulkan ambiguitas kuadran. Pasangan sinus dan kosinus jelas mengatasi kasus $A=C$ tetapi $B\ne0$.

Koefisien linear juga berubah menurut substitusi:

```math
D'=D\cos\theta+E\sin\theta,\qquad
E'=-D\sin\theta+E\cos\theta.
```

Konstanta $F$ tidak berubah pada rotasi yang berpusat di titik asal.

### 2.3 Koefisien utama dan diskriminan

Dari rumus koefisien baru serta pilihan sudut di atas, kita dapat menulis

```math
\lambda_1=\frac{A+C+r}{2},
\qquad
\lambda_2=\frac{A+C-r}{2}.
```

Untuk membuktikan bentuk pertama, tuliskan $c^2=(1+\cos2\theta)/2$, $s^2=(1-\cos2\theta)/2$, $cs=\sin2\theta/2$. Maka

```math
A'=\frac{A+C}{2}
+\frac{(A-C)\cos2\theta+B\sin2\theta}{2}
=\frac{A+C+r}{2}.
```

Koefisien kedua diperoleh secara serupa. Jika $r=0$ kedua koefisien sama dengan $A=C$; kita boleh memilih $\theta=0$.

Bilangan $\lambda_1,\lambda_2$ adalah koefisien pada kedua arah sumbu utama setelah rotasi. Dalam Linear Algebra keduanya dikenal sebagai nilai eigen dari bentuk kuadrat simetris; istilah eigen berasal dari bahasa Jerman *eigen*, milik sendiri. Namun kita baru saja menurunkan nilainya dengan identitas trig dasar, tanpa memerlukan teorema diagonal matriks tingkat lanjut.

Jumlah dan produk koefisien tersebut adalah

```math
\lambda_1+\lambda_2=A+C,
```

```math
\lambda_1\lambda_2=AC-\frac{B^2}{4}.
```

Sekarang definisikan diskriminan konik

```math
\Delta_c=B^2-4AC.
```

Dengan demikian $\lambda_1\lambda_2=-\Delta_c/4$. Jika $\Delta_c<0$, produk positif, sehingga kedua koefisien utama bertanda sama. Jika $\Delta_c>0$, produk negatif, kedua koefisien berlainan tanda. Jika $\Delta_c=0$, sedikitnya satu koefisien nol.

Diskriminan membedakan **bentuk bagian kuadrat**, bukan secara otomatis bentuk himpunan solusi lengkap. Koefisien linear dan konstanta bisa menimbulkan degenerasi.

### 2.4 Contoh rotasi dengan koefisien eksak

Klasifikasikan

```math
5x^2+6xy+5y^2=8.
```

Karena $A=C=5,B=6$, maka $r=6$, dan pilih $2\theta=\pi/2$, yaitu $\theta=\pi/4$. Koefisien utama $\lambda_1=8,\lambda_2=2$.

Secara eksplisit, $x=(u-v)/\sqrt2$, $y=(u+v)/\sqrt2$. Persamaan menjadi

```math
8u^2+2v^2=8
\quad\Longleftrightarrow\quad
u^2+\frac{v^2}{4}=1.
```

Ini elips berpusat di titik asal, dengan setengah sumbu sepanjang 1 pada arah $u$ dan 2 pada arah $v$. Sumber suku silang ialah orientasi relatif terhadap sumbu lama.

Sebagai pembanding,

```math
5x^2+6xy+5y^2=-8
```

mempunyai diskriminan sama, tetapi setelah rotasi menjadi $8u^2+2v^2=-8$, sehingga tak memiliki titik real.

## 3. Klasifikasi lengkap setelah rotasi dan translasi

### 3.1 Bentuk yang perlu diperiksa

Setelah menghapus suku silang, persamaan selalu memiliki bentuk

```math
\lambda_1u^2+\lambda_2v^2+pu+qv+F=0.
```

Di sini $p=D'$ dan $q=E'$. Rotasi bersifat bijektif pada bidang, jadi persamaan baru mempunyai himpunan solusi yang bersesuaian satu-satu dengan himpunan lama. Tidak ada titik yang hilang karena pembagian dengan variabel atau penguadratan sepihak.

Kita memisahkan tiga kasus berdasarkan banyaknya koefisien $\lambda_i$ yang tidak nol. Dalam Linear Algebra banyaknya arah kuadrat nonnol disebut rank (peringkat), tetapi di sini cukup mengamati dua bilangan hasil rotasi.

### 3.2 Rank dua: pusat dan bentuk standar

Jika $\lambda_1,\lambda_2\ne0$, lengkapi kuadrat untuk masing-masing:

```math
\lambda_1\left(u+\frac p{2\lambda_1}\right)^2+
\lambda_2\left(v+\frac q{2\lambda_2}\right)^2=K,
```

dengan

```math
K=\frac{p^2}{4\lambda_1}+\frac{q^2}{4\lambda_2}-F.
```

Koordinat pusat dalam sistem baru ialah $(-p/(2\lambda_1),-q/(2\lambda_2))$. Setelah translasi, tulis koordinat baru $U=u+p/(2\lambda_1)$ dan $V=v+q/(2\lambda_2)$.

Jika koefisien utama bertanda sama, balik tanda persamaan bila perlu hingga keduanya positif. Kemudian:

- $K>0$: elips, dan lingkaran tepat bila kedua koefisien positif sama.
- $K=0$: satu titik di pusat.
- $K<0$: himpunan kosong.

Saat $K>0$, bentuk normalisasi ialah

```math
\frac{U^2}{K/\lambda_1}+\frac{V^2}{K/\lambda_2}=1.
```

Kedua penyebut positif dan memberi kuadrat setengah sumbu. Istilah normalisasi berkaitan dengan *norma*, standar atau aturan; di sini artinya menata persamaan dalam bentuk baku melalui operasi yang menjaga himpunan solusi.

Jika koefisien berlainan tanda, tukar variabel bila perlu hingga bentuknya $aU^2-bV^2=K$, dengan $a,b>0$.

- $K>0$: hiperbola membuka sepanjang arah $U$.
- $K<0$: hiperbola membuka sepanjang arah $V$.
- $K=0$: dua garis berpotongan, sebab $(\sqrt a U-\sqrt b V)(\sqrt a U+\sqrt b V)=0$.

Ketika $K\ne0$, asimtot dalam koordinat terpusat adalah kedua garis

```math
\sqrt a\,U=\pm\sqrt b\,V.
```

Pada kasus $K=0$, garis-garis tersebut sendiri menjadi himpunan solusi, bukan sekadar arah pendekatan.

### 3.3 Pusat langsung dalam koordinat lama

Untuk bentuk umum dengan $\Delta_c\ne0$, pusat juga dapat ditemukan tanpa rotasi dahulu. Geser $x=h+X,y=k+Y$. Koefisien linear baru adalah

```math
2Ah+Bk+D,\qquad Bh+2Ck+E.
```

Tetapkan keduanya nol. Sistemnya

```math
\begin{aligned}
2Ah+Bk&=-D,\\
Bh+2Ck&=-E.
\end{aligned}
```

Determinannya $4AC-B^2\ne0$, sehingga pusat unik. Kita dapat menyelesaikan sistem ini melalui eliminasi.

Pada pusat, misalkan nilai ruas kiri persamaan awal adalah $Q(h,k)$. Bagian setelah translasi menjadi

```math
AX^2+BXY+CY^2=-Q(h,k).
```

Sekarang rotasi menghapus suku silang tanpa menimbulkan suku linear baru.

Contoh:

```math
5x^2+6xy+5y^2-16x-16y=0.
```

Sistem pusat $10h+6k=16,6h+10k=16$. Kurangi kedua persamaan: $4h-4k=0$, sehingga $h=k=1$.

Substitusi $(1,1)$ menghasilkan $5+6+5-16-16=-16$. Setelah translasi dan rotasi $\pi/4$, diperoleh

```math
8U^2+2V^2=16
\quad\Longleftrightarrow\quad
\frac{U^2}{2}+\frac{V^2}{8}=1.
```

Elips berpusat di $(1,1)$ dalam koordinat awal. Setengah sumbu $\sqrt2$ dan $2\sqrt2$ sepanjang arah rotasi.

### 3.4 Rank satu: parabola atau garis sejajar

Misalkan setelah rotasi dan bila perlu menukar variabel, bentuknya

```math
\lambda u^2+pu+qv+F=0,\qquad\lambda\ne0.
```

Lengkapi kuadrat:

```math
\lambda\left(u+\frac p{2\lambda}\right)^2+
qv+F-\frac{p^2}{4\lambda}=0.
```

Jika $q\ne0$, geser $v$ untuk menghapus konstanta:

```math
U=u+\frac p{2\lambda},\qquad
V=v+\frac{F-p^2/(4\lambda)}{q}.
```

Diperoleh

```math
U^2=-\frac q\lambda V.
```

Karena $q,\lambda$ bukan nol, koefisiennya bukan nol. Ini parabola dengan puncak di $(U,V)=(0,0)$ dan arah membuka ditentukan oleh tanda $-q/\lambda$.

Pada bentuk $U^2=4p_f V$, fokusnya $(0,p_f)$ dan direktriksnya $V=-p_f$, dengan $p_f=-q/(4\lambda)$. Ini mengikuti definisi fokus–direktriks yang telah diperdalam pada PC 9.1 A. Simbol $p_f$ dibedakan dari koefisien linear $p$.

Jika $q=0$, persamaan tidak membatasi $v$. Kita mendapatkan

```math
U^2=\frac{p^2/(4\lambda)-F}{\lambda}.
```

Sesuai tanda ruas kanan, hasilnya dua garis sejajar, satu garis, atau himpunan kosong. Pada kasus satu garis, aljabar sering menyebutnya garis ganda karena ekspresi merupakan kuadrat faktor linear; himpunan titiknya tetap satu garis, tidak mempunyai dua salinan geometris.

Contoh $\left(x+y\right)^2=4(x-y)$. Koefisien $A=C=1,B=2$, diskriminan nol. Pilih rotasi $\pi/4$, sehingga $x+y=\sqrt2 u$, $x-y=-\sqrt2 v$. Persamaan menjadi

```math
2u^2=-4\sqrt2 v
\quad\Longleftrightarrow\quad
u^2=-2\sqrt2 v.
```

Ini parabola nondegenerat dengan fokus di arah $v$ negatif. Sebaliknya $(x+y)^2=4$ mempunyai bagian kuadrat sama, tetapi kurvanya dua garis sejajar $x+y=\pm2$.

### 3.5 Rank nol dan persamaan identik

Jika $A=B=C=0$, bentuk asal adalah

```math
Dx+Ey+F=0.
```

Jika $D$ atau $E$ bukan nol, hasilnya satu garis lurus. Jika keduanya nol dan $F\ne0$, persamaan mustahil, sehingga tidak ada titik. Jika semua koefisien nol, persamaan $0=0$ benar untuk setiap titik, sehingga himpunan solusi seluruh bidang $\mathbb R^2$.

Ini bukan konik berderajat dua; kita mencatatnya agar algoritma dapat menangani semua koefisien termasuk kasus nol.

Mengalikan seluruh persamaan dengan konstanta bukan nol menjaga himpunan solusi dan tanda diskriminan (karena diskriminan dikalikan kuadrat konstanta). Mengalikannya dengan nol akan mengubahnya menjadi $0=0$ dan umumnya mengubah himpunan solusi menjadi seluruh bidang. Transformasi demikian tidak ekuivalen.

### 3.6 Panduan klasifikasi dan noncontoh

| Bagian kuadrat | Kondisi sesudah rotasi dan translasi | Himpunan solusi |
| --- | --- | --- |
| Rank dua, tanda sama | $K>0$ setelah koefisien dibuat positif | elips/lingkaran |
| Rank dua, tanda sama | $K=0$ | satu titik |
| Rank dua, tanda sama | $K<0$ | kosong |
| Rank dua, tanda berbeda | $K\ne0$ | hiperbola |
| Rank dua, tanda berbeda | $K=0$ | dua garis berpotongan |
| Rank satu | koefisien linear arah bebas bukan nol | parabola |
| Rank satu | koefisien linear bebas nol, ruas kanan kuadrat positif | dua garis sejajar |
| Rank satu | koefisien linear bebas nol, ruas kanan kuadrat nol | satu garis |
| Rank satu | koefisien linear bebas nol, ruas kanan kuadrat negatif | kosong |
| Rank nol | setidaknya satu koefisien linear bukan nol | satu garis |
| Rank nol | linear nol, konstanta bukan nol | kosong |
| Rank nol | mutlak semua koefisien nol | seluruh bidang |

Sebagai diagnosis cepat, tiga persamaan $x^2+y^2=1$, $x^2+y^2=0$, $x^2+y^2=-1$ memiliki $\Delta_c=-4$ yang sama. Tetapi hasilnya berturut-turut lingkaran, titik, dan kosong.

Demikian pula $x^2-y^2=1$ hiperbola, sedangkan $x^2-y^2=0$ dua garis, walaupun keduanya mempunyai $\Delta_c=4$. Jadi memakai tanda diskriminan saja untuk menamai kurva merupakan kesalahan.

## 4. Irisan kerucut dalam ruang tiga dimensi

### 4.1 Kerucut ganda dan garis pembentuk

Dalam ruang $\mathbb R^3$, pilih sumbu $z$ sebagai sumbu vertikal. Suatu garis yang melalui titik asal dan mempunyai kemiringan positif $c$ terhadap bidang horizontal diputar mengelilingi sumbu $z$. Agar tidak tercampur dengan simbol $C$ koefisien kuadrat, kita memakai $\kappa>0$ untuk kemiringan tersebut.

Permukaan kerucut ganda yang dihasilkan mempunyai persamaan

```math
z=\pm\kappa\sqrt{x^2+y^2},
```

atau ekuivalen

```math
z^2=\kappa^2(x^2+y^2).
```

Kedua tanda diperlukan karena kerucut mempunyai bagian atas dan bawah. Bagian masing-masing disebut nappe. Kata *nappe* dari bahasa Prancis untuk lapisan atau kain; dalam geometri dipakai untuk salah satu bagian kerucut ganda.

Garis lurus pada permukaan yang melalui puncak disebut garis pembentuk atau generator. Setiap generator membentuk sudut yang sama terhadap sumbu kerucut.

Untuk membayangkan orientasinya, definisikan setengah sudut puncak $\alpha$ sebagai sudut antara generator bagian atas dan sumbu $z$ positif. Maka

```math
\tan\alpha=1/\kappa,\quad
\sin\alpha=\frac1{\sqrt{1+\kappa^2}},
\quad
\cos\alpha=\frac{\kappa}{\sqrt{1+\kappa^2}}.
```

Sebuah kerucut yang lebih sempit mempunyai $\alpha$ lebih kecil, atau $\kappa$ lebih besar.

Kita membahas permukaan kerucut tak berhingga. Jika bahan fisik berupa kerucut terpotong atau terbatas, sebagian irisan matematis mungkin terpotong oleh batas bahan tersebut.

### 4.2 Bentuk bidang pemotong setelah rotasi horizontal

Karena kerucut simetris terhadap rotasi di sekitar sumbu $z$, kita dapat menyelaraskan arah kemiringan bidang pemotong dengan sumbu $x$.

Setelah rotasi demikian, bidang tidak vertikal dapat ditulis

```math
z=Mx+b.
```

Di dalam bidang, satu arah sejajar sumbu $y$. Arah kedua adalah $(1,0,M)$ yang mempunyai panjang $\sqrt{1+M^2}$. Gunakan koordinat bidang yang sungguh ortonormal:

```math
(u,v)\longmapsto
\left(\frac{u}{\sqrt{1+M^2}},\ v,\
b+\frac{Mu}{\sqrt{1+M^2}}\right).
```

Titik asal koordinat bidang ialah $(0,0,b)$. Vektor perubahan per satuan $u$ dan $v$ masing-masing memiliki panjang 1 dan saling tegak lurus. Karena itulah jarak dalam koordinat $(u,v)$ sama dengan jarak Euclidean pada bidang.

Substitusi persamaan kerucut:

```math
\left(b+\frac{Mu}{\sqrt{1+M^2}}\right)^2
=\kappa^2\left(\frac{u^2}{1+M^2}+v^2\right).
```

Setelah mengumpulkan semua suku,

```math
\frac{\kappa^2-M^2}{1+M^2}\,u^2+\kappa^2v^2
-\frac{2Mb}{\sqrt{1+M^2}}\,u-b^2=0.
```

Ini persamaan kuadrat dalam dua koordinat bidang yang baru. Karena tidak ada suku silang, kita dapat langsung memakai klasifikasi §3.

Penting: penguadratan aman di sini karena persamaan permukaan kerucut **ganda** sejak awal memuat tanda plus dan minus. Jika kita hanya mengambil nappe atas, syarat $z\ge0$ masih harus diperiksa setelah penguadratan.

### 4.3 Bidang yang tidak melewati puncak: $b\ne0$

Misalkan

```math
a=\frac{\kappa^2-M^2}{1+M^2}.
```

Jika $a\ne0$, lengkapi kuadrat terhadap $u$. Pusat dalam koordinat bidang berada pada

```math
u_0=\frac{Mb\sqrt{1+M^2}}{\kappa^2-M^2},
\qquad v_0=0.
```

Bentuk terpusat:

```math
a(u-u_0)^2+\kappa^2v^2
=\frac{b^2\kappa^2}{\kappa^2-M^2}.
```

Jika $\lvert M\rvert<\kappa$, maka $a>0$ dan ruas kanan positif. Jadi irisan elips. Kasus horizontal $M=0$ menghasilkan lingkaran berjari-jari $|b|/\kappa$. Jika $M\ne0$, kedua koefisien berbeda dan irisan berupa elips nonlingkaran.

Secara geometris, bidang miring lebih sedikit daripada generator. Dari $z=Mx+b$ dan $z=\pm\kappa\sqrt{x^2+y^2}$, jika $b>0$ irisan hanya berada pada nappe atas: jika $z<0$, maka $b=z-Mx<0$ karena $|Mx|\le |M|\sqrt{x^2+y^2}<\kappa\sqrt{x^2+y^2}=|z|$, kontradiksi. Untuk $b<0$ situasinya dipantulkan.

Jika $\lvert M\rvert>\kappa$, koefisien $a$ negatif dan $\kappa^2$ positif. Ruas kanan negatif, jadi persamaan hiperbola nondegenerat. Dalam bentuk hiperbola terpusat tadi, koordinat $u$ dapat membesar ke kedua arah. Karena $M\ne0$, ketinggian $z=b+Mu/\sqrt{1+M^2}$ dapat menjadi positif atau negatif. Jadi bidang ini sungguh berpotongan dengan kedua nappe.

Jika $\lvert M\rvert=\kappa$, suku $u^2$ hilang. Karena $\kappa>0$ dan $b\ne0$, koefisien linear $u$ tidak nol. Kita memperoleh

```math
\kappa^2v^2-\frac{2Mb}{\sqrt{1+M^2}}u-b^2=0.
```

Ini parabola. Secara geometris bidang sejajar dengan salah satu generator kerucut. Untuk $b>0$ nappe bawah tetap tidak mungkin dipotong: jika $z\le0$, maka $z-Mx\le0$. Parabola memotong hanya satu nappe.

### 4.4 Bidang melalui puncak: $b=0$

Jika $b=0$, persamaan reduksi menjadi

```math
a u^2+\kappa^2 v^2=0.
```

Kini hasil berbeda:

- $\lvert M\rvert<\kappa$: kedua koefisien positif, sehingga hanya puncak $(0,0,0)$.
- $\lvert M\rvert=\kappa$: koefisien $u^2$ nol, sehingga $v=0$. Hasilnya satu garis pembentuk kerucut.
- $\lvert M\rvert>\kappa$: koefisien berbeda tanda, sehingga dua garis pembentuk berpotongan di puncak.

Inilah kasus degenerat yang harus dibedakan dari irisan tidak melalui puncak. Orientasi bidang saja tidak menentukan apakah kurva nondegenerat.

### 4.5 Bidang vertikal

Setelah rotasi horizontal, bidang vertikal dapat ditulis $x=d$. Koordinat $(y,z)$ ortonormal pada bidang ini. Persamaan irisan

```math
z^2-\kappa^2y^2=\kappa^2d^2.
```

Jika $d\ne0$, hiperbola nondegenerat yang memotong kedua nappe. Jika $d=0$, dua garis $z=\pm\kappa y$ berpotongan di puncak.

Kita tidak mencoba menulis bidang vertikal sebagai $z=Mx+b$ dengan $M$ tak hingga. Koefisien dalam persamaan adalah bilangan real. Bidang vertikal dianalisis sebagai kasus tersendiri.

### 4.6 Hubungan dengan sudut bidang dan nama konik

Sudut kemiringan bidang terhadap horizontal adalah $\beta=\arctan|M|$ untuk bidang tidak vertikal. Generator membuat sudut $\arctan\kappa=\pi/2-\alpha$ terhadap horizontal.

| Orientasi | Bidang tidak melalui puncak | Bidang melalui puncak |
| --- | --- | --- |
| horizontal / $\lvert M\rvert<\kappa$ | lingkaran jika horizontal, selain itu elips | titik |
| $\lvert M\rvert=\kappa$ | parabola | satu generator |
| $\lvert M\rvert>\kappa$ atau bidang vertikal | hiperbola | dua generator |

Nama-nama ini berakar pada bahasa Yunani: *elleipsis* (kekurangan atau penghilangan), *parabolē* (perbandingan atau peletakan berdampingan), dan *hyperbolē* (kelebihan atau melampaui). Sejarahnya berkaitan dengan bentuk persamaan konik kuno, bukan hanya kemiringan bidang. R4 Appendix 2 hlm. 82 secara khusus mengingatkan agar hubungan intuitif nama dan orientasi tidak diperlakukan sebagai sejarah lengkap.

### 4.7 Sebuah pembanding: irisan silinder

Sesuai dengan latihan R4 Appendix 2 hlm. 82–83, perhatikan silinder tegak berjari-jari $\rho>0$ dengan persamaan $x^2+y^2=\rho^2$.

Jika bidang $z=Mx+b$, koordinat ortonormal yang sama memberi

```math
\frac{u^2}{1+M^2}+v^2=\rho^2.
```

Ini elips, atau lingkaran jika $M=0$. Sumbu semimayor adalah $\rho\sqrt{1+M^2}$, semiminor $\rho$.

Jika bidang vertikal $x=d$, maka $y^2=\rho^2-d^2$ dan $z$ bebas. Hasilnya dua garis sejajar jika $|d|<\rho$, satu garis jika $|d|=\rho$, dan kosong jika $|d|>\rho$.

Silinder berbeda dari kerucut ganda: bidang vertikal pada kerucut umumnya menghasilkan hiperbola, sedangkan bidang vertikal pada silinder dapat menghasilkan garis-garis sejajar. Kita akan memakai silinder sebagai pengenalan konstruksi bola fokus.

## 5. Bola Dandelin: pembuktian sifat fokus

### 5.1 Prinsip dasar panjang ruas menyinggung

Bola Dandelin adalah bola yang menyinggung permukaan kerucut dan bidang pemotong. Nama ini merujuk pada matematikawan yang mengembangkan konstruksi geometris tersebut. Ide utamanya ialah menggunakan dua ruas garis singgung dari satu titik luar bola.

Ambil bola berpusat $O$ dengan jari-jari $r>0$, serta titik luar $P$. Jika garis dari $P$ menyinggung bola di $T$, jari-jari $OT$ tegak lurus garis singgung. Maka segitiga $OPT$ siku-siku di $T$:

```math
PT^2=PO^2-OT^2=PO^2-r^2.
```

Ruas kanan hanya bergantung pada $P$, $O$, dan $r$, bukan pada titik singgung tertentu. Jadi dua ruas garis singgung dari $P$ ke bola yang sama memiliki panjang sama.

Ini adalah lemma geometri yang akan kita pakai berulang kali. Kesetaraan panjang berlaku untuk **bola yang sama**, bukan otomatis antara ruas menyinggung dua bola berbeda.

### 5.2 Pengenalan melalui silinder

Untuk silinder berjari-jari $\rho$ dan bidang $z=Mx+b$ tidak vertikal, dua bola berjari-jari $\rho$ dapat dipasang dengan pusat pada sumbu $z$, masing-masing di satu sisi bidang, sehingga kedua bola menyinggung silinder dan bidang.

Secara eksak, jarak pusat $(0,0,z_i)$ ke bidang adalah $|z_i-b|/\sqrt{1+M^2}$. Jadi pilihan

```math
z_1=b-\rho\sqrt{1+M^2},
\qquad
z_2=b+\rho\sqrt{1+M^2}
```

membuat kedua bola menyinggung bidang.

Setiap bola juga menyinggung silinder sepanjang lingkaran ekuator pada ketinggian $z_i$. Namai titik singgung bidang $F_1,F_2$. Titik sembarang $P$ pada irisan bidang dan silinder berada pada suatu generator vertikal silinder. Garis generator ini menyinggung kedua bola pada titik $T_1,T_2$ di ekuator.

Dua bola terletak pada sisi berbeda bidang. Maka $P$ berada di antara $T_1,T_2$ sepanjang generator vertikal. Dengan lemma panjang singgung,

```math
PF_1=PT_1,\qquad PF_2=PT_2.
```

Sehingga

```math
PF_1+PF_2=PT_1+PT_2=T_1T_2
=2\rho\sqrt{1+M^2}.
```

Jumlah jarak dari setiap titik irisan ke $F_1,F_2$ tetap. Jadi irisan mempunyai sifat fokus elips; bahkan konstanta jumlahnya sama dengan dua kali semimayor yang diperoleh secara aljabar pada §4.7.

Bila bidang horizontal, dua titik singgung berimpit di pusat lingkaran. Jumlah jarak tetap dua kali jari-jari, sesuai lingkaran sebagai kasus elips.

### 5.3 Keberadaan bola Dandelin pada kerucut

Untuk kerucut dengan setengah sudut $\alpha$ seperti §4.1, pilih bola yang pusatnya pada sumbu $z$, yakni $(0,0,z_i)$ dengan $z_i\ne0$.

Dalam penampang yang melalui sumbu, jarak pusat ke garis generator terdekat adalah $|z_i|\sin\alpha$. Jadi bola berjari-jari

```math
r_i=|z_i|\sin\alpha
```

menyinggung permukaan kerucut sepanjang sebuah lingkaran. Titik singgung pada setiap generator merupakan proyeksi tegak lurus pusat ke generator. Karena geometri rotasi, ketinggian lingkaran singgung ialah $z_i\cos^2\alpha$.

Untuk bidang $z=Mx+b$, vektor normal satuan adalah $(-M,0,1)/\sqrt{1+M^2}$. Vektor normal berarti arah tegak lurus bidang. Proyeksi selisih antara pusat bola dan titik $(0,0,b)$ pada arah ini mempunyai besar $|z_i-b|/\sqrt{1+M^2}$, tepat jarak tegak lurus pusat ke bidang. Agar bola juga menyinggung bidang, diperlukan

```math
|z_i-b|=k|z_i|,
\quad k=\sin\alpha\sqrt{1+M^2}.
```

Perhatikan $k<1$ jika $\lvert M\rvert<\kappa$, $k=1$ jika $\lvert M\rvert=\kappa$, dan $k>1$ jika $\lvert M\rvert>\kappa$.

Anggap $b>0$ (jika $b<0$ kita dapat memantulkan ruang secara vertikal). Untuk $k\ne1$, terdapat dua solusi

```math
z_1=\frac b{1+k},
\qquad z_2=\frac b{1-k}.
```

Karena $z_1,z_2$ bukan nol, kedua bola tidak merosot menjadi titik. Untuk $k=1$, hanya solusi terhingga $z_1=b/2$ yang tersisa.

Konstruksi ini membuktikan keberadaan bola, tidak hanya mengandalkan gambar. Bila bidang vertikal $x=d$ dengan $d\ne0$, jarak pusat sepanjang sumbu ke bidang adalah $|d|$. Maka dua bola dapat dipasang dengan pusat $z_i=\pm|d|/\sin\alpha$ dan jari-jari $|d|$.

### 5.4 Irisan elips: jumlah jarak fokus konstan

Untuk $k<1$, kedua pusat bola berada pada nappe atas. Lebih tepatnya $0<z_1<b<z_2$. Pusat-pusat terletak pada sisi berbeda bidang pemotong $P$; kedua bola juga terletak pada sisi berbeda bidang karena masing-masing menyinggung bidang.

Namai fokus $F_1,F_2$ sebagai titik singgung kedua bola dengan bidang. Ambil titik sembarang $X$ pada irisan kerucut dan bidang. Garis pembentuk yang melalui $X$ menyinggung bola pertama di $T_1$ dan bola kedua di $T_2$.

Titik $T_1$ dan $T_2$ berada pada sisi berbeda bidang atau pada batasnya. Garis pembentuk berpotongan dengan bidang di $X$, sehingga $X$ terletak di antara kedua titik singgung. Dari lemma:

```math
XF_1=XT_1,\qquad XF_2=XT_2.
```

Maka

```math
XF_1+XF_2=XT_1+XT_2=T_1T_2.
```

Mengapa panjang $T_1T_2$ konstan untuk seluruh generator? Kedua lingkaran singgung berada pada ketinggian tetap $z_1\cos^2\alpha$ dan $z_2\cos^2\alpha$. Setiap generator membuat sudut $\alpha$ dengan sumbu vertikal, sehingga

```math
T_1T_2=|z_2-z_1|\cos\alpha.
```

Nilai ini tidak bergantung pada pilihan titik $X$. Maka jumlah jarak dari setiap $X$ ke kedua fokus konstan.

Pembuktian ini memberi sifat definisi fokus elips secara geometris. Klasifikasi aljabar sebelumnya telah menunjukkan bahwa irisan itu seluruh elips, bukan hanya bagian terpilih dari suatu lokus. Kedua sudut pandang saling melengkapi.

### 5.5 Irisan hiperbola: selisih mutlak jarak konstan

Jika $k>1$, pusat $z_1>0$ dan $z_2<0$. Kedua bola menyinggung kerucut pada nappe yang berbeda. Pusat keduanya berada pada sisi yang sama dari bidang pemotong, karena $z_1-b<0$ dan $z_2-b<0$.

Kasus bidang vertikal juga memiliki sifat ini: kedua pusat berada pada sumbu $z$ yang sama dan satu sisi bidang $x=d$.

Ambil $X$ pada irisan, kemudian perpanjang generator sebagai garis lurus penuh melalui kedua nappe. Garis ini menyinggung kedua bola pada $T_1,T_2$. Kedua titik singgung berada pada sisi yang sama bidang (atau batasnya). Karena $X$ adalah titik perpotongan garis dengan bidang, $X$ berada di luar bagian dalam ruas $T_1T_2$.

Maka selisih mutlak panjang ruas pada garis yang sama adalah

```math
\big|XT_1-XT_2\big|=T_1T_2.
```

Gunakan lemma panjang singgung ke masing-masing bola dan ketinggian lingkaran singgung yang tetap:

```math
|XF_1-XF_2|=T_1T_2
=|z_2-z_1|\cos\alpha.
```

Inilah sifat fokus hiperbola: selisih **mutlak** jarak ke kedua fokus konstan.

Tanda selisih bergantung pada cabang mana yang memuat $X$. Tidak boleh mengganti nilai mutlak dengan $XF_1-XF_2$ yang diklaim positif pada kedua cabang.

Perbedaan terhadap kasus elips bukan karena panjang ruas garis singgung berubah aturannya. Lemma sama; yang berubah adalah posisi titik $X$ relatif terhadap $T_1,T_2$. Untuk elips, $X$ di antara, maka jumlah; untuk hiperbola, $X$ di luar, maka selisih mutlak.

### 5.6 Irisan parabola: fokus dan direktriks

Untuk $k=1$, bidang sejajar satu arah generator dan terdapat satu bola dengan pusat $z_1=b/2$. Namai titik singgung bola dengan bidang sebagai $F_1$. Lingkaran singgung bola dengan kerucut berada pada bidang horizontal dengan ketinggian tertentu $z_t=z_1\cos^2\alpha$.

Perpotongan bidang horizontal $z=z_t$ dengan bidang pemotong adalah suatu garis $\ell$ di bidang pemotong. Karena $|M|=\kappa>0$, kedua bidang tidak sejajar, sehingga garis ini memang ada. Garis $\ell$ akan menjadi direktriks.

Ambil $X$ pada irisan. Generator melalui $X$ menyinggung bola di $T$ dengan ketinggian $z_t$. Dari segitiga sepanjang generator,

```math
XT=\frac{|z_X-z_t|}{\cos\alpha}.
```

Menurut lemma panjang singgung, $XF_1=XT$.

Sekarang hitung jarak tegak lurus dalam bidang pemotong dari $X$ ke garis $\ell$. Arah paling curam dalam bidang membuat sudut $\beta$ terhadap horizontal. Garis $\ell$ horizontal, sehingga arah paling curam tegak lurus $\ell$ dalam bidang tersebut. Maka

```math
d(X,\ell)=\frac{|z_X-z_t|}{\sin\beta}.
```

Karena bidang sejajar generator, $\beta=\pi/2-\alpha$, sehingga $\sin\beta=\cos\alpha$. Dari dua formula ini,

```math
XF_1=d(X,\ell).
```

Ini tepat sifat fokus–direktriks yang mendefinisikan parabola. Kita memperoleh fokus dan direktriks bukan dengan menebak bentuk persamaan, tetapi melalui satu bola yang menyinggung kerucut dan bidang.

### 5.7 Catatan tentang pembuktian dan sumber

Identitas panjang ruas singgung adalah akibat Pythagoras, bukan asumsi bahwa semua kurva irisan harus mempunyai fokus. Klasifikasi analitik menunjukkan bagaimana persamaan tergantung orientasi dan letak bidang. Konstruksi Dandelin menunjukkan mengapa titik singgung bola menghasilkan fokus.

Dua pendekatan dapat dibandingkan pada kasus sederhana. Untuk irisan horizontal lingkaran, pusat kedua bola berada pada sumbu kerucut dan titik singgung bidang berimpit di pusat lingkaran. Untuk hiperbola, dua fokus berbeda dan kedua nappe dipotong. Untuk parabola, hanya satu bola terhingga dan garis direktriks diperoleh dari bidang lingkaran singgung.

**Kredit sumber.** R4 Michael Spivak, *Calculus*, edisi 4 (2008), Bab 4 hlm. 65–74, khususnya Problem 16 hlm. 72, memberi klasifikasi bentuk kuadrat tanpa suku silang dan kasus degenerat; Appendix 2 hlm. 80–83 menghubungkan kerucut, orientasi bidang, persamaan pada bidang irisan, silinder, dan konstruksi bola untuk sifat fokus elips/hiperbola. Pembuktian eksplisit kasus puncak, rotasi suku silang, keberadaan bola, serta direktriks parabola di sini melengkapi uraian sumber, bukan disalin dari sumber. R7 Courant, Robbins dan Stewart, *What Is Mathematics?* edisi 2, IV §8 hlm. 198–201 (sumber telah diaudit tim): irisan kerucut dan geometri fokus. Sumber PC 9.1 A dan Basic Math tentang persamaan fokus/direktriks dipakai sebagai prasyarat. Etimologi dapat ditelusuri melalui [cone](https://www.etymonline.com/word/cone), [degenerate](https://www.etymonline.com/word/degenerate), [ellipse](https://www.etymonline.com/word/ellipse), [parabola](https://www.etymonline.com/word/parabola), [hyperbola](https://www.etymonline.com/word/hyperbola), serta catatan historis R4 hlm. 82. Uraian, contoh dan latihan berikut disusun ulang secara orisinal.

## 6. Latihan bertingkat

Untuk setiap klasifikasi, tunjukkan perubahan koordinat dan bentuk akhir. Jangan menjawab hanya dari tanda diskriminan. Bila menghitung masalah kerucut atau bola, tuliskan apakah bidang melewati puncak dan apakah pemotong mempunyai orientasi vertikal.

### A. Persamaan tanpa suku silang

1. Klasifikasikan $4x^2+9y^2-8x+36y+4=0$ dan cari pusat serta panjang setengah sumbunya.
2. Klasifikasikan $-4x^2-y^2+8x-6y-13=0$.
3. Klasifikasikan $2x^2+2y^2+4x-8y+14=0$.
4. Klasifikasikan $3x^2-12y^2-6x-48y-15=0$; cari pusat, arah membuka, dan asimtot.
5. Klasifikasikan $x^2-4y^2+2x+16y-15=0$; nyatakan garis-garis jika degenerat.
6. Klasifikasikan $x^2-8x-6y+10=0$ dan tentukan puncak serta arah buka.
7. Klasifikasikan $9y^2+18y-27=0$.
8. Klasifikasikan $2x^2-12x+18=0$.
9. Klasifikasikan $4y^2+8y+7=0$.
10. Klasifikasikan $5x-3y+2=0$, $0=6$, dan $0=0$.

### B. Rotasi, diskriminan, dan pusat

11. Untuk $A=9,B=4,C=6$, hitung $r,\lambda_1,\lambda_2,\Delta_c$.
12. Untuk $A=1,B=4,C=1$, cari sudut rotasi yang menghilangkan suku silang dan koefisien utama.
13. Klasifikasikan $5x^2-6xy+5y^2=16$ melalui rotasi. Nyatakan panjang kedua setengah sumbu.
14. Klasifikasikan $2x^2+8xy+2y^2+12=0$ melalui rotasi. Nyatakan arah pembukaan dalam koordinat baru.
15. Klasifikasikan $3x^2+6xy+3y^2=0$.
16. Klasifikasikan $3x^2+6xy+3y^2-6x+6y=0$.
17. Klasifikasikan $3x^2+6xy+3y^2-12=0$.
18. Klasifikasikan $3x^2+6xy+3y^2+12=0$.
19. Tentukan pusat dalam koordinat lama dan klasifikasikan $4x^2+2xy+4y^2-6x-6y+4=0$.
20. Tentukan pusat dan bentuk standar berotasi dari $4x^2+2xy+4y^2-6x-6y+9/5=0$.
21. Untuk $Q(x,y)=2x^2-2xy+2y^2$, hitung diskriminan dan tunjukkan dua persamaan dengan bagian kuadrat $Q$ yang tidak mempunyai jenis solusi sama.
22. Tunjukkan bahwa mengalikan seluruh persamaan dengan konstanta tak nol tidak mengubah klasifikasi, meskipun nilai diskriminan berubah.
23. Cari semua nilai $k$ sehingga $x^2+2kxy+y^2=1$ merupakan elips, parabola/degenerat tipe rank satu, atau hiperbola. Klasifikasikan kasus $k=\pm1$ secara lengkap.
24. Buktikan bahwa rotasi $x=cu-sv,y=su+cv$ menjaga jarak dua titik.

### C. Kerucut dan orientasi bidang

25. Kerucut $z^2=9(x^2+y^2)$ dipotong bidang $z=12$. Tentukan irisan.
26. Untuk kerucut yang sama, klasifikasikan irisan dengan $z=x+2$ dan tuliskan persamaan dalam koordinat bidang ortonormal.
27. Klasifikasikan $z=3x+2$ pada kerucut yang sama. Tulis persamaan parabola dalam koordinat ortonormal.
28. Klasifikasikan $z=4x+2$ pada kerucut yang sama. Tentukan jenis dan arah utama irisan pada koordinat bidang.
29. Klasifikasikan irisan kerucut $z^2=4(x^2+y^2)$ dengan masing-masing bidang $z=x$, $z=2x$, $z=5x$.
30. Klasifikasikan irisan kerucut yang sama dengan bidang vertikal $x=3$ dan $x=0$.
31. Untuk sebuah kerucut dengan $\kappa=2$, apakah bidang $z=-x-4$ memotong nappe atas, bawah, keduanya atau hanya puncak? Jelaskan.
32. Beri contoh bidang yang tidak melalui puncak dan sejajar salah satu generator dari kerucut $\kappa=4$; sebutkan jenis irisannya.
33. Silinder $x^2+y^2=16$ dipotong bidang $z=2x+3$. Tentukan kedua setengah sumbu irisan.
34. Klasifikasikan irisan silinder yang sama dengan bidang $x=1$, $x=4$, dan $x=5$.

### D. Bola Dandelin dan sifat fokus

35. Sebuah bola berjari-jari 5 memiliki pusat $O$. Titik luar $P$ berjarak 13 dari pusat. Dua garis melalui $P$ menyinggung bola. Tentukan kedua panjang ruas singgung dan jelaskan mengapa sama.
36. Untuk silinder berjari-jari 3 dan bidang $z=2x+1$, tentukan ketinggian kedua pusat bola singgung serta konstanta jumlah jarak fokus.
37. Kerucut $\kappa=\sqrt3$ dipotong bidang $z=6$. Tentukan $k$, ketinggian dua pusat bola dan konstanta jumlah jarak fokus.
38. Kerucut $\kappa=\sqrt3$ dipotong bidang $z=\sqrt3 x+4$. Tentukan $k$, pusat bola Dandelin yang terhingga, jari-jari bola, dan ketinggian lingkaran singgung.
39. Kerucut yang sama dipotong bidang $z=\sqrt{15}x+6$. Tentukan $k$, ketinggian kedua pusat bola, serta konstanta selisih mutlak jarak fokus.
40. Untuk kerucut $\kappa=1$ dipotong bidang vertikal $x=2$, tentukan pusat dan jari-jari kedua bola Dandelin serta konstanta selisih fokus.
41. Jelaskan secara geometris mengapa pada elips titik irisan $X$ berada di antara dua titik singgung generator, sedangkan pada hiperbola $X$ berada di luar ruas antara keduanya.
42. Pada parabola hasil irisan kerucut, jelaskan mengapa jarak titik $X$ ke fokus sama dengan jaraknya ke direktriks. Tulis dua segitiga/jarak yang dipakai.
43. Kerucut $z^2=4(x^2+y^2)$ dipotong bidang horizontal $z=8$. Tentukan irisan secara aljabar, kemudian hitung jumlah jarak fokus menggunakan dua bola Dandelin untuk memeriksa kesesuaiannya.
44. Apakah dua bola Dandelin untuk irisan yang melewati puncak dengan bidang horizontal $z=0$ dapat memiliki jari-jari positif? Jelaskan dengan persamaan singgung.

## 7. Pembahasan latihan

### A. Persamaan tanpa suku silang

**1.** Lengkapi kuadrat:

```math
4(x-1)^2+9(y+2)^2=36.
```

Hasil elips $ (x-1)^2/9+(y+2)^2/4=1$. Pusat $(1,-2)$ dan setengah sumbu 3, 2.

**2.** Lengkapi kedua kuadrat:

```math
-4(x-1)^2-(y+3)^2=0.
```

Hanya titik $(1,-3)$ yang memenuhi, sebab kedua suku takpositif harus nol.

**3.**

```math
2(x+1)^2+2(y-2)^2=-4.
```

Tidak ada solusi real karena ruas kiri taknegatif.

**4.**

```math
3(x-1)^2-12(y+2)^2=-30.
```

Atur bentuk standar:

```math
\frac{(y+2)^2}{5/2}-\frac{(x-1)^2}{10}=1.
```

Hiperbola membuka arah vertikal, pusat $(1,-2)$. Asimtot $y+2=\pm(x-1)/2$.

**5.**

```math
(x+1)^2-4(y-2)^2=0.
```

Hasil dua garis berpotongan $x+1=\pm2(y-2)$.

**6.**

```math
(x-4)^2=6(y+1).
```

Parabola membuka ke atas, puncak $(4,-1)$.

**7.** $9(y+1)^2=36$ atau $(y+1)^2=4$. Hasil dua garis horizontal $y=1$ dan $y=-3$.

**8.** $2(x-3)^2=0$. Hasil satu garis vertikal $x=3$ (faktor kuadrat, kadang disebut garis ganda).

**9.** $4(y+1)^2=-3$, tidak ada solusi real.

**10.** Persamaan pertama garis $y=(5x+2)/3$. Persamaan kedua kosong. Persamaan ketiga seluruh $\mathbb R^2$.

### B. Rotasi, diskriminan dan pusat

**11.** $r=\sqrt{(9-6)^2+4^2}=5$. Koefisien utama $(15+5)/2=10$ dan $(15-5)/2=5$. Diskriminan $16-216=-200$, sesuai $-4(10)(5)$.

**12.** $A-C=0,B=4$. Pilih $2\theta=\pi/2$, sehingga $\theta=\pi/4$. Koefisien utama $(2+4)/2=3$, dan $(2-4)/2=-1$.

**13.** Karena $A=C=5,B=-6$, pilih $\theta=-\pi/4$. Koefisien utama 8 dan 2. Bentuk $8u^2+2v^2=16$, atau $u^2/2+v^2/8=1$. Elips dengan setengah sumbu $\sqrt2$ dan $2\sqrt2$.

**14.** Pilih $\theta=\pi/4$. Koefisien utama $(4+8)/2=6$, $(4-8)/2=-2$. Maka $6u^2-2v^2=-12$, atau

```math
\frac{v^2}{6}-\frac{u^2}{2}=1.
```

Hiperbola membuka sepanjang arah $v$.

**15.** Persamaan $3(x+y)^2=0$, sehingga $x+y=0$. Ini satu garis. Rotasi $\pi/4$ memberi $6u^2=0$.

**16.** Gunakan $x+y=\sqrt2 u$, $x-y=-\sqrt2 v$ pada rotasi $\pi/4$. Maka $6u^2+6\sqrt2 v=0$, atau

```math
u^2=-\sqrt2 v.
```

Parabola membuka arah $v$ negatif.

**17.** $3(x+y)^2=12$, sehingga $x+y=\pm2$. Hasil dua garis sejajar.

**18.** $3(x+y)^2=-12$ mustahil; tidak ada solusi real.

**19.** Pusat menyelesaikan $8h+2k=6,2h+8k=6$. Kurangkan sehingga $h=k$, lalu $h=k=3/5$. Evaluasi bagian lengkap di pusat memberi $Q(h,k)=2/5$.

Setelah translasi, bagian kuadrat harus sama dengan $-2/5$. Karena rotasi memberi koefisien $5,3$ yang positif, tidak ada solusi real. Pusat aljabar yang unik tidak menjamin adanya kurva real.

**20.** Sistem pusat sama, $(3/5,3/5)$. Nilai persamaan pada pusat menjadi $-9/5$. Untuk $A=C=4,B=2$, rotasi $\pi/4$ menghasilkan koefisien utama $5,3$. Maka

```math
5U^2+3V^2=\frac95
\quad\Longleftrightarrow\quad
\frac{U^2}{9/25}+\frac{V^2}{3/5}=1.
```

Elips berpusat di $(3/5,3/5)$.

**21.** $A=C=2,B=-2$, diskriminan $4-16=-12$. Rotasi $-\pi/4$ memberi koefisien $3,1$, keduanya positif. Jadi $Q=1$ merupakan elips tetapi $Q=-1$ kosong. $Q=0$ merupakan contoh tambahan, satu titik.

**22.** Perkalian dengan konstanta $c\ne0$ ekuivalen dengan pembagian kembali oleh $c$, sehingga himpunan solusi tetap. Bagian kuadrat berubah menjadi $cA,cB,cC$, dan diskriminan baru $c^2(B^2-4AC)$. Tanda tidak berubah karena $c^2>0$.

**23.** Diskriminan $4k^2-4$. Jika $|k|<1$, koefisien utama $1+|k|$ dan $1-|k|$ keduanya positif dan ruas kanan 1 positif, sehingga elips (lingkaran bila $k=0$). Jika $|k|>1$, tanda berbeda dan ruas kanan bukan nol, sehingga hiperbola.

Untuk $k=1$, persamaan $(x+y)^2=1$, dua garis $x+y=\pm1$. Untuk $k=-1$, persamaan $(x-y)^2=1$, dua garis $x-y=\pm1$. Meskipun rank satu, kedua kasus bukan parabola karena tidak ada suku linear pada arah bebas.

**24.** Ambil dua titik dengan selisih $(\Delta u,\Delta v)$. Selisih baru ialah $(c\Delta u-s\Delta v,s\Delta u+c\Delta v)$. Jumlah kuadratnya

```math
(c^2+s^2)(\Delta u)^2+
(c^2+s^2)(\Delta v)^2,
```

karena suku silang saling menghapus. Dengan $c^2+s^2=1$, ini tepat kuadrat jarak asal.

### C. Kerucut dan orientasi bidang

**25.** Substitusi $z=12$ memberi $144=9(x^2+y^2)$, sehingga lingkaran $x^2+y^2=16$ berjari-jari 4 pada bidang $z=12$.

**26.** $\kappa=3,M=1,b=2$. Karena $\lvert M\rvert<\kappa$ dan $b\ne0$, irisan elips. Dalam koordinat ortonormal bidang:

```math
4u^2+9v^2-2\sqrt2 u-4=0.
```

Lengkapi kuadrat untuk melihat bentuknya:

```math
4\left(u-\frac{\sqrt2}{4}\right)^2+9v^2=\frac92.
```

**27.** $M=\kappa=3,b=2$. Suku kuadrat $u$ hilang. Persamaan

```math
9v^2-\frac{12}{\sqrt{10}}u-4=0.
```

Ini parabola dengan arah buka $u$ positif.

**28.** $M=4,b=2,|M|>\kappa$. Persamaan

```math
-\frac7{17}u^2+9v^2-\frac{16}{\sqrt{17}}u-4=0.
```

Pusat dalam koordinat bidang $(u_0,0)$ dengan $u_0=-8\sqrt{17}/7$. Bentuk terpusat

```math
-\frac7{17}(u-u_0)^2+9v^2=-\frac{36}{7}.
```

Setelah membalik tanda, arah pembukaannya sepanjang $u$. Irisan hiperbola nondegenerat.

**29.** Semua bidang melewati puncak. Dengan $\kappa=2$, bidang $z=x$ menghasilkan satu titik karena $|M|<2$. Bidang $z=2x$ menghasilkan satu generator karena $|M|=2$. Bidang $z=5x$ menghasilkan dua generator karena $|M|>2$.

**30.** Untuk $x=3$, persamaan irisan $z^2-4y^2=36$, hiperbola. Untuk $x=0$, $z^2-4y^2=0$, sehingga dua garis $z=\pm2y$ pada bidang $x=0$.

**31.** $|M|=1<2$, maka irisan elips. Karena $b=-4<0$, irisan hanya nappe bawah. Jika $z\ge0$ pada kerucut, $z-Mx$ taknegatif, bahkan positif kecuali puncak; tidak mungkin sama dengan $-4$.

**32.** Misalnya $z=4x+1$. Karena $|M|=\kappa=4$ dan $b=1\ne0$, irisan parabola dan tidak melalui puncak.

**33.** Jari-jari silinder 4, kemiringan $M=2$. Setengah sumbu $\rho\sqrt{1+M^2}=4\sqrt5$ dan $\rho=4$.

**34.** Untuk $x=1$, $y^2=15$, menghasilkan garis $y=\pm\sqrt{15}$ dengan $z$ bebas pada bidang $x=1$. Untuk $x=4$, $y=0$ dan $z$ bebas, satu garis. Untuk $x=5$, $y^2=-9$, tidak ada titik.

### D. Bola Dandelin dan fokus

**35.** Dari Pythagoras panjang ruas singgung $\sqrt{13^2-5^2}=\sqrt{144}=12$. Kedua ruas sama karena hanya bergantung pada jarak ke pusat dan jari-jari.

**36.** $z_1=1-3\sqrt5,z_2=1+3\sqrt5$. Lingkaran ekuator kedua bola memiliki selisih ketinggian $6\sqrt5$, yang menjadi konstanta jumlah jarak fokus.

**37.** $\sin\alpha=1/2$, $\cos\alpha=\sqrt3/2$. Karena $M=0$, $k=1/2$. Pusat $z_1=6/(1+1/2)=4$, $z_2=6/(1-1/2)=12$.

Panjang antara titik singgung pada generator $|12-4|\sqrt3/2=4\sqrt3$. Lingkaran horizontal mempunyai jari-jari $6/\sqrt3=2\sqrt3$, sehingga jumlah dua jarak pusat tepat $4\sqrt3$.

**38.** $k=\sin\alpha\sqrt{1+M^2}=(1/2)\sqrt4=1$. Pusat terhingga $z_1=b/2=2$. Jari-jari $1$. Ketinggian lingkaran singgung $z_t=2\cos^2\alpha=3/2$.

**39.** $k=(1/2)\sqrt{1+15}=2$. Pusat $z_1=6/3=2$, $z_2=6/(-1)=-6$. Konstanta selisih mutlak jarak fokus $|2-(-6)|\sqrt3/2=4\sqrt3$.

**40.** Untuk $\kappa=1$, $\sin\alpha=\cos\alpha=1/\sqrt2$. Bidang vertikal berjarak 2 dari sumbu. Maka pusat berada pada $z_i=\pm2\sqrt2$ dan masing-masing jari-jari 2. Konstanta selisih

```math
|2\sqrt2-(-2\sqrt2)|\frac1{\sqrt2}=4.
```

Ini sesuai persamaan hiperbola $z^2-y^2=4$ dalam bidang $x=2$, yang konstanta selisih fokusnya $2a=4$.

**41.** Pada elips, dua pusat bola berada pada sisi berlawanan bidang. Masing-masing bola seluruhnya berada pada setengah ruang sisinya karena menyinggung bidang. Maka kedua titik singgung pada generator juga berada pada sisi berlawanan atau batas, dan perpotongan generator dengan bidang berada di antara keduanya.

Pada hiperbola, dua bola berada pada sisi bidang yang sama, sehingga dua titik singgungnya juga di sisi yang sama atau batas. Titik perpotongan generator terletak di luar ruas itu. Oleh lemma kesamaan ruas singgung, jumlah berlaku pada elips, selisih mutlak pada hiperbola.

**42.** Ruas generator dari $X$ ke titik singgung bola $T$ sama dengan ruas $XF$ pada bidang, karena keduanya menyinggung bola yang sama. Jarak $XT$ ialah $|z_X-z_t|/\cos\alpha$. Jarak tegak lurus dalam bidang dari $X$ ke garis direktriks (perpotongan bidang irisan dengan bidang horizontal lingkaran singgung) adalah $|z_X-z_t|/\sin\beta$. Pada parabola $\beta=\pi/2-\alpha$, sehingga kedua hasil sama.

**43.** Substitusi $z=8$: $x^2+y^2=16$, lingkaran berjari-jari 4. Untuk $\kappa=2$, $\sin\alpha=1/\sqrt5$, $\cos\alpha=2/\sqrt5$. Karena $M=0,b=8$, pusat bola $z_1=8/(1+1/\sqrt5)$, $z_2=8/(1-1/\sqrt5)$. Selisih pusatnya

```math
z_2-z_1
=8\frac{2/\sqrt5}{1-1/5}
=4\sqrt5.
```

Kalikan dengan $\cos\alpha=2/\sqrt5$ untuk memperoleh 8, sama dengan dua kali jari-jari lingkaran.

**44.** Pada $b=0,M=0$, persamaan singgung $|z_i|=k|z_i|$ dengan $k=\sin\alpha<1$. Maka $z_i=0$, sehingga jari-jari $|z_i|\sin\alpha=0$. Tidak ada dua bola Dandelin positif yang sesuai dengan irisan degenerat titik.

## 8. Evaluasi penguasaan

1. Klasifikasikan $9x^2+4y^2-36x+8y+31=0$, lalu tentukan pusat dan panjang setengah sumbu jika konik nondegenerat.
2. Klasifikasikan $x^2-y^2+4x+6y+13=0$ dan tentukan garis jika degenerat.
3. Tentukan sudut rotasi yang menghilangkan suku silang pada $7x^2+4xy+4y^2=14$, beserta bentuk standar dan setengah sumbunya.
4. Klasifikasikan $(x-y)^2+6(x+y)-9=0$ melalui rotasi $\theta=-\pi/4$. Tentukan bentuk setelah melengkapi kuadrat.
5. Buat tiga contoh persamaan dengan $\Delta_c=0$ dan rank satu yang masing-masing menghasilkan parabola, dua garis sejajar, dan kosong. Jelaskan perbedaannya.
6. Untuk kerucut $z^2=16(x^2+y^2)$, analisis jenis irisan dengan $z=3x+1$, $z=4x+1$, $z=5x+1$, lalu dengan bidang yang sama setelah konstanta 1 diganti 0.
7. Kerucut $z^2=9(x^2+y^2)$ dipotong bidang vertikal $x=-2$. Tentukan persamaan hiperbola pada bidang itu serta konstanta selisih fokus.
8. Silinder $x^2+y^2=25$ dipotong bidang $z=(3/4)x+2$. Tentukan dua setengah sumbu elips serta pusat-pusat bola yang menyinggung bidang dan silinder.
9. Kerucut $\kappa=\sqrt3$ dipotong bidang $z=\sqrt3 x+8$. Hitung pusat dan jari-jari bola Dandelin, serta jelaskan geometri garis direktriksnya.
10. Buktikan menggunakan lemma garis singgung bahwa dua bola pada sisi berbeda bidang menghasilkan jumlah jarak fokus, tetapi dua bola pada sisi yang sama menghasilkan selisih mutlak. Terangkan mengapa nilai mutlak tidak boleh diabaikan.

## 9. Solusi evaluasi

**1.** Lengkapi kuadrat:

```math
9(x-2)^2+4(y+1)^2=9.
```

Elips berpusat $(2,-1)$, setengah sumbu horizontal 1 dan vertikal $3/2$.

**2.** Setelah melengkapi kuadrat,

```math
(x+2)^2-(y-3)^2=-18.
```

Hasilnya hiperbola, bukan degenerat. Bentuk normalisasinya

```math
\frac{(y-3)^2}{18}-\frac{(x+2)^2}{18}=1.
```

Pusat $(-2,3)$, membuka arah vertikal. Asimtot $y-3=\pm(x+2)$. Garis-garis asimtot bukan himpunan solusi hiperbola.

**3.** $A-C=3,B=4,r=5$. Pilih sudut $2\theta$ dengan $\cos2\theta=3/5$, $\sin2\theta=4/5$. Jika $\theta$ pada kuadran pertama, identitas setengah sudut memberi $\cos\theta=2/\sqrt5$ dan $\sin\theta=1/\sqrt5$.

Koefisien utama $\lambda_1=(11+5)/2=8,\lambda_2=(11-5)/2=3$. Persamaan $8u^2+3v^2=14$, atau

```math
\frac{u^2}{7/4}+\frac{v^2}{14/3}=1.
```

Elips, setengah sumbu $\sqrt7/2$ dan $\sqrt{14/3}$.

**4.** Untuk $\theta=-\pi/4$, substitusi $x=(u+v)/\sqrt2$, $y=(-u+v)/\sqrt2$. Maka $x-y=\sqrt2u$, $x+y=\sqrt2v$. Persamaan tereduksi $2u^2+6\sqrt2v-9=0$. Tidak ada suku linear $u$. Bentuk puncak:

```math
u^2=-3\sqrt2\left(v-\frac{3}{2\sqrt2}\right).
```

Parabola membuka arah $v$ negatif.

**5.** Contoh $x^2-y=0$ (parabola), $x^2-1=0$ (dua garis $x=\pm1$), dan $x^2+1=0$ (kosong). Ketiganya mempunyai $A=1,B=C=0$, sehingga diskriminan nol dan rank satu.

Persamaan pertama mempunyai koefisien linear bukan nol pada arah bebas $y$; dua persamaan lain tidak. Pada dua yang tidak memuat $y$, ruas kanan kuadrat masing-masing positif dan negatif.

**6.** $\kappa=4$. Untuk $b=1$, bidang $M=3$ memotong elips, $M=4$ parabola, $M=5$ hiperbola. Untuk $b=0$, orientasi sama tetapi semua bidang melalui puncak. Hasil berturut-turut satu titik, satu generator, dan dua generator berpotongan.

**7.** Dengan $x=-2$, persamaan $z^2-9y^2=36$, atau $z^2/36-y^2/4=1$. Hiperbola berparameter semisumbu transversal $a=6$, sehingga konstanta selisih mutlak fokus $2a=12$.

**8.** $\rho=5,M=3/4$, $\sqrt{1+M^2}=5/4$. Semisumbu $25/4$ dan 5. Pusat bola berada pada sumbu $z$ di ketinggian

```math
z_1=2-\frac{25}{4}=-\frac{17}{4},
\qquad
z_2=2+\frac{25}{4}=\frac{33}{4}.
```

Kedua bola berjari-jari 5.

**9.** $\sin\alpha=1/2,\cos\alpha=\sqrt3/2$. Dengan $M=\sqrt3$, $k=1$; pusat terhingga pada $z_1=b/2=4$, jari-jari 2. Bidang lingkaran singgung $z_t=z_1\cos^2\alpha=3$. Direktriks adalah irisan bidang $z=3$ dan bidang pemotong $z=\sqrt3 x+8$. Maka direktriks terdiri dari titik dengan $z=3,x=-5/\sqrt3,y$ bebas. Garis tersebut berada dalam bidang parabola dan horizontal.

**10.** Untuk titik irisan $X$, generator menyinggung masing-masing bola di $T_1,T_2$. Lemma memberikan $XF_1=XT_1,XF_2=XT_2$.

Jika bola pada sisi berlawanan bidang, $X$ di antara $T_1,T_2$, sehingga $XF_1+XF_2=T_1T_2$ konstan. Jika bola pada sisi sama, $X$ di luar ruas $T_1T_2$, sehingga $|XF_1-XF_2|=T_1T_2$ konstan. Nilai mutlak diperlukan sebab bergerak ke cabang yang lain dapat menukar fokus mana yang lebih dekat; selisih bertanda akan berubah tanda.

### Gerbang kesiapan

Anda siap melanjutkan apabila mampu menghapus suku silang dengan rotasi yang menjaga panjang, melengkapi kuadrat dan menangani rank satu tanpa membagi koefisien nol. Diskriminan memberi arah awal klasifikasi, tetapi selalu periksa konstanta hasil translasi dan suku linear pada arah bebas.

Anda juga harus dapat menjelaskan perbedaan irisan bidang yang melalui puncak dengan yang tidak melalui puncak, serta membuktikan sifat fokus melalui ruas-ruas singgung yang sama panjang. Jangan menggunakan keberadaan fokus sebagai asumsi sebelum menjelaskan konstruksinya.
