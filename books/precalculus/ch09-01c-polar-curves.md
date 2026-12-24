# Bab PC 9.1 C — Koordinat polar, konik, dan kurva berbentuk kelopak

Dalam koordinat Kartesius, kita menentukan titik dengan dua perpindahan: mendatar dan vertikal. Kini kita akan menggunakan arah serta jarak dari pusat. Cara ini sering membuat persamaan lingkaran, spiral, atau konik fokus jauh lebih sederhana.

Namun satu titik dapat mempunyai beberapa pasangan koordinat polar. Pada bab ini kita memakai jari-jari bertanda, sehingga kita harus memperhatikan arah sebenarnya, domain sudut, dan pemeriksaan balik ketika mengubah persamaan.

**Prasyarat:** trigonometri lingkaran satuan, radian, persamaan lingkaran, jarak dua titik, fokus dan direktriks konik, serta konsep citra pemetaan. Semua titik dan bilangan real.

## 1. Pemetaan dari koordinat polar ke bidang

Ambil pusat $O=(0,0)$ dan arah horizontal positif sebagai acuan sudut. Untuk suatu pasangan bilangan real $(r,\theta)$, definisikan titik

```math
F(r,\theta)=(r\cos\theta,r\sin\theta).
```

Besar sudut $\theta$ diukur berlawanan arah jarum jam dari arah horizontal positif jika bernilai positif. Sudut negatif menunjuk arah sebaliknya.

Koordinat $(r,\theta)$ dinamakan **koordinat polar**. Kata polar berkaitan dengan kutub atau titik pusat. Berbeda dari koordinat Kartesius $(x,y)$ yang menentukan perpindahan sepanjang dua sumbu, koordinat polar menentukan arah dan perpindahan bertanda sepanjang arah itu.

Jika $r>0$, titik berada sejauh $r$ dalam arah $\theta$. Jika $r<0$, titik berada sejauh $|r|$ dalam arah yang berlawanan, yaitu $\theta+\pi$. Jika $r=0$, titiknya selalu pusat, berapa pun $\theta$.

Contoh:

```math
F(2,\pi/3)=(1,\sqrt3).
```

Sedangkan

```math
F(-2,\pi/3)=(-1,-\sqrt3).
```

Jangan menafsirkan jarak fisik yang negatif. Jarak ke pusat selalu

```math
\rho=\sqrt{x^2+y^2}=|r|.
```

Kita akan memakai $\rho$ sebagai jarak nonnegatif dan $r$ sebagai koordinat radial bertanda, supaya keduanya tidak tercampur.

### Banyak pasangan, satu titik

Dari periode sinus dan kosinus,

```math
F(r,\theta+2k\pi)=F(r,\theta),\qquad k\in\mathbb Z.
```

Selain itu,

```math
F(-r,\theta+\pi)=F(r,\theta).
```

Alasannya, penambahan $\pi$ membalik tanda kedua komponen vektor arah, lalu tanda negatif pada jari-jari membaliknya kembali.

Untuk $r\ne0$, dua pasangan $(r,\theta)$ dan $(s,\phi)$ mewakili titik yang sama tepat ketika salah satu kondisi berikut berlaku:

- $s=r$ dan $\phi=\theta+2k\pi$;
- $s=-r$ dan $\phi=\theta+(2k+1)\pi$.

Buktinya, kesamaan titik memberi $r^2=s^2$ dari kuadrat jaraknya, sehingga $s=r$ atau $s=-r$. Pada kasus pertama, bagi vektor dengan $r$; kedua sudut mempunyai pasangan sinus-kosinus sama. Pada kasus kedua, pindahkan tanda negatif menjadi tambahan $\pi$ dan gunakan alasan yang sama.

Jika titik adalah pusat, semua pasangan $(0,\theta)$ mewakilinya. Tidak ada arah unik di pusat. Pemetaan $F$ memberi satu titik untuk setiap pasangan, tetapi bukan pemetaan injektif pada seluruh ruang pasangan real.

### Pilihan koordinat unik

Untuk titik selain pusat, kita dapat menetapkan $\rho>0$ dan $0\le\theta<2\pi$. Ini memilih tepat satu wakil untuk setiap titik nonpusat. Kita tidak memasukkan $2\pi$ bersamaan dengan 0 karena keduanya menuju sinar yang sama.

Jika menghendaki cabang sudut lain, misalnya $-\pi<\theta\le\pi$, pilihan unik juga mungkin. Namun sudut harus berpindah dari ujung satu cabang ke ujung lain ketika titik melintasi sinar pemisah. Pemilihan tersebut tidak membuat pusat memiliki arah unik.

**Kredit:** R4 Michael Spivak, *Calculus*, edisi keempat 2008, Bab 4 Appendix 3, hlm. 84–85, polar, ambiguitas pusat, jari-jari negatif dan konversi; R1 Serge Lang, *Basic Mathematics* (1971), §14.1 hlm. 345–351, pemetaan dan citra, khususnya pemetaan koordinat polar pada latihan 6–7.

## 2. Konversi Kartesius, kuadran dan jarak

Untuk mengubah polar ke Kartesius kita memakai $x=r\cos\theta$ dan $y=r\sin\theta$. Arah sebaliknya memerlukan pemilihan tanda radius dan cabang sudut.

Untuk $P\ne O$, mulailah dari

```math
\rho=\sqrt{x^2+y^2}>0,\qquad
\cos\theta=x/\rho,\qquad \sin\theta=y/\rho.
```

Kedua rasio menentukan titik lingkaran satuan. Jika $x\ne0$, kita dapat menghitung $\tan\theta=y/x$. Akan tetapi tangen mengulang setiap $\pi$ dan tidak menentukan kuadran. Periksa tanda $x,y$ secara eksplisit.

Contoh $P=(-3,3)$. Jaraknya $\rho=3\sqrt2$. Tangen $-1$, tetapi titik berada di kuadran kedua, jadi sudut dalam $[0,2\pi)$ ialah $3\pi/4$, bukan $-\pi/4$.

Wakil dengan radius negatif diperoleh dengan mengubah sudut $\pi$:

```math
(-3,3)=F(3\sqrt2,3\pi/4)
=F(-3\sqrt2,7\pi/4).
```

Jika $x=0,y>0$, sudut baku $\pi/2$. Jika $x=0,y<0$, sudut baku $3\pi/2$. Jangan membagi dengan $x=0$.

### Jarak antara dua titik dalam koordinat polar

Misalkan $P=F(r_1,\theta_1)$ dan $Q=F(r_2,\theta_2)$, dengan radius bertanda. Dari rumus jarak Kartesius,

```math
d^2=(r_1\cos\theta_1-r_2\cos\theta_2)^2
+(r_1\sin\theta_1-r_2\sin\theta_2)^2.
```

Buka kuadrat, gunakan $\sin^2\theta+\cos^2\theta=1$ dan identitas kosinus selisih. Hasilnya:

```math
d^2=r_1^2+r_2^2-2r_1r_2\cos(\theta_1-\theta_2).
```

Untuk radius nonnegatif, ini persis hukum kosinus pada segitiga $OPQ$. Untuk radius negatif, rumus tetap sah sebagai identitas aljabar; arah geometris sinar yang sesungguhnya telah bergeser $\pi$ dan tanda silang menyesuaikan secara otomatis.

Contoh $P=F(-2,0)=(-2,0)$ dan $Q=F(3,\pi/2)=(0,3)$. Suku kosinus silang nol, sehingga $d^2=4+9=13$ dan $d=\sqrt{13}$.

### Citra himpunan koordinat

Pemetaan polar dapat digunakan untuk sekumpulan pasangan, bukan hanya satu titik.

- Radius tetap $\rho=R>0$, sudut lengkap $[0,2\pi)$, menghasilkan lingkaran pusat $O$ dan radius $R$.
- Sudut tetap $\theta_0$, $r\in[0,\infty)$, menghasilkan sinar dari pusat.
- Sudut tetap $\theta_0$, $r\in\mathbb R$, menghasilkan garis melalui pusat.
- Untuk $0<r_1<r_2$ dan $\alpha\le\theta\le\beta$ dengan $0<\beta-\alpha<2\pi$, gambar dari persegi panjang koordinat $[r_1,r_2]\times[\alpha,\beta]$ menjadi sektor gelang: area antara dua busur dan dua ruas radial.

Jika $r_1=0$, seluruh titik batas radius 0 dipetakan ke pusat. Jika sudut mencakup satu putaran penuh, hasilnya gelang lengkap (annulus), atau cakram jika radius bawah 0. Bentuk tersebut adalah citra di bidang, bukan bentuk persegi panjang awal dalam ruang koordinat polar.

**Kredit:** R4 Appendix 3 hlm. 84–85, problem 1 hlm. 88, rumus jarak dan konversi; R1 §14.1 hlm. 345–351, latihan 6–7 tentang citra garis, persegi panjang koordinat, cakram dan sektor gelang.

## 3. Kurva polar sebagai himpunan titik, bukan relasi pada radius dan sudut saja

Untuk fungsi radial $r=f(\theta)$, grafik polar adalah himpunan

```math
\{(f(\theta)\cos\theta,f(\theta)\sin\theta):
\theta\in S\},
```

dengan $S$ domain sudut yang dipilih. Ini berbeda dari grafik biasa dengan sumbu mendatar $\theta$ dan sumbu tegak $r$.

Kita menelusuri kurva dengan memilih nilai sudut dan menghitung titik bidang. Dua sudut berbeda dapat menggambar titik yang sama. Selain itu, jika persamaan melibatkan $r$ secara implisit, seperti $r^2=g(\theta)$, kita mengambil semua pasangan real yang memenuhi persamaan dan syarat domain, bukan memilih satu akar tanpa alasan.

### Uji simetri yang cukup

Misalkan $S=\mathbb R$ dan $r=f(\theta)$.

Jika $f(-\theta)=f(\theta)$, maka penggantian $\theta$ dengan $-\theta$ mencerminkan komponen $y$ dan menjaga $x$. Grafik simetris terhadap sumbu $x$.

Jika $f(-\theta)=-f(\theta)$, titik baru adalah $(-x,y)$; grafik simetris terhadap sumbu $y$. Perhatikan bahwa ini memakai radius bertanda.

Jika $f(\theta+\pi)=f(\theta)$, perubahan $\theta$ sebesar $\pi$ membuat titik menjadi $(-x,-y)$; grafik simetris terhadap pusat.

Syarat-syarat ini cukup untuk simetri masing-masing, bukan satu-satunya cara kurva geometris dapat simetris. Jika domain sudut terbatas, kita juga perlu memastikan bahwa sudut pengganti berada dalam domain atau mempunyai wakil yang sah.

### Kapan satu penelusuran berulang?

Jika $f(\theta+T)=f(\theta)$, belum tentu titik bidang pada dua sudut tersebut sama. Kita perlu memperhitungkan rotasi arah antara $\theta$ dan $\theta+T$.

Secara khusus, jika $f(\theta+\pi)=-f(\theta)$, maka

```math
F(f(\theta+\pi),\theta+\pi)
=F(f(\theta),\theta).
```

Ini memberikan periode penelusuran $\pi$ walaupun fungsi radial sendiri mungkin berperiode $2\pi$.

Perbedaan antara periode fungsi radial dan periode pemetaan titik sangat penting ketika menghitung kelopak kurva mawar.

**Kredit:** R4 Appendix 3 hlm. 85–86 dan problem 2 hlm. 88, grafik dan syarat simetri; R1 §14.1 hlm. 345–346, grafik sebagai citra pemetaan.

## 4. Konik dengan fokus di pusat dan direktriks

Ambil fokus $O=(0,0)$ dan direktriks garis $x=d$, dengan $d>0$. Direktriks (*directrix*) adalah garis tetap yang menentukan kondisi jarak suatu konik.

Kita ingin himpunan titik $P=(x,y)$ yang memenuhi

```math
\rho=e\,|d-x|,\qquad
\rho=\sqrt{x^2+y^2}.
```

Parameter $e>0$ adalah eksentrisitas. Ia merupakan rasio jarak ke fokus terhadap jarak ke direktriks.

- $0<e<1$: elips.
- $e=1$: parabola.
- $e>1$: hiperbola.

Kita akan menurunkan persamaan polar untuk ketiga jenis dan memeriksa kembali klasifikasi ini dari persamaan Kartesius.

### Memilih tanda radius yang sesuai

Karena $d>0$ dan $e>0$, titik asal tidak memenuhi kondisi: ruas kiri nol, ruas kanan $ed>0$. Jadi setiap titik konik mempunyai $\rho>0$.

Jika kita bertahan dengan radius nonnegatif $\rho$, persamaan fokus-direktriks ialah

```math
\rho=e\,|d-\rho\cos\theta|.
```

Untuk titik di sisi $x<d$, nilai mutlak dapat dibuka sebagai $d-x$. Untuk titik pada sisi $x>d$, tandanya berubah. Kita tidak boleh menghapus nilai mutlak begitu saja.

Gunakan koordinat radial bertanda $r$ yang dipilih menurut kondisi

```math
r=e(d-x).
```

Karena $\rho=e|d-x|$, pilihan ini memberikan $|r|=\rho$. Kita selalu dapat memilih sudut $\theta$ sehingga $x=r\cos\theta$ dan $y=r\sin\theta$ sesuai tanda $r$.

Substitusi memberi

```math
r=e(d-r\cos\theta),
\qquad
r(1+e\cos\theta)=ed.
```

Definisikan $p=ed>0$. Maka persamaan polar

```math
r=\frac{p}{1+e\cos\theta},
\qquad 1+e\cos\theta\ne0.
```

Penyebut tidak boleh nol. Jika nol, identitas sebelumnya akan menuntut $0=p$, bertentangan dengan $p>0$.

### Pemeriksaan balik: tidak kehilangan cabang konik

Ambil sembarang pasangan yang memenuhi persamaan polar tersebut. Dari persamaan, $r=p-e r\cos\theta=e(d-x)$. Jarak titik ke pusat adalah $|r|$, maka

```math
\rho=|r|=e|d-x|.
```

Jadi setiap titik grafik memenuhi definisi fokus-direktriks.

Sebaliknya, dari setiap titik yang memenuhi definisi fokus-direktriks kita sudah bisa memilih radius bertanda $r=e(d-x)$ dan sudut yang sesuai. Karena persamaan kemudian memberi $r(1+e\cos\theta)=p$, penyebut tidak mungkin nol. Jadi titik termasuk grafik polar. Kedua arah terbukti.

Jika direktriks berada pada $y=d$, ganti $x$ dengan $y=r\sin\theta$. Persamaan menjadi $r=p/(1+e\sin\theta)$. Jika direktriks berada pada $x=-d$, kita dapat memiringkan arah acuan sebesar $\pi$, sehingga bentuknya $r=p/(1-e\cos\theta)$. Untuk direktriks dengan arah normal sudut $\phi$, bentuk umumnya $r=p/(1+e\cos(\theta-\phi))$ bila direktriks memenuhi $x\cos\phi+y\sin\phi=d$.

**Kredit:** R4 Appendix 3 hlm. 86–88, bentuk polar fokus, eksentrisitas, hiperbola/parabola dan eliminasi Kartesius. Pada problem 6 hlm. 88, hasil OCR mengenai orientasi garis dan komponen kosinus/sinus tampak tidak selaras. Kita memberikan derivasi eksplisit untuk masing-masing orientasi, bukan menebak diagram.

## 5. Klasifikasi, parameter konik, dan radius negatif

Dari $r=p-ex$ dan $r^2=x^2+y^2$, kuadratkan:

```math
x^2+y^2=(p-ex)^2.
```

Setelah membuka kuadrat,

```math
(1-e^2)x^2+y^2=p^2-2epx.
```

Dalam kasus ini penguadratan tidak memperkenalkan titik palsu, karena kedua besaran jarak sejak awal nonnegatif: persamaan kuadrat setara dengan $\sqrt{x^2+y^2}=|p-ex|$. Itu adalah kondisi fokus-direktriks yang kita definisikan.

### Elips: 0<e<1

Tetapkan $h=1-e^2>0$. Lengkapi kuadrat:

```math
h\left(x+\frac{ep}{h}\right)^2+y^2=\frac{p^2}{h}.
```

Bagi kedua ruas dengan $p^2/h$:

```math
\frac{(x+ep/h)^2}{(p/h)^2}
+\frac{y^2}{p^2/h}=1.
```

Ini elips berpusat di $(-ep/h,0)$ dengan semisumbu panjang $a=p/(1-e^2)$, semisumbu pendek $b=p/\sqrt{1-e^2}$, dan jarak fokus dari pusat $c=ea$.

Panjang sumbu sebenarnya ialah $2a$ dan $2b$. Parameter $p$ mengendalikan ukuran, sedangkan $e$ mengendalikan perbandingan $b/a=\sqrt{1-e^2}$.

Pada elips, penyebut $1+e\cos\theta$ selalu positif karena $1-e>0$. Radius polar selalu positif untuk semua sudut.

Bila elips didefinisikan dengan jumlah jarak ke dua fokus $2a$, letakkan satu fokus di $(0,0)$ dan fokus lain $(-2c,0)$. Maka

```math
\rho+\sqrt{(x+2c)^2+y^2}=2a.
```

Pindahkan $\rho$ ke kanan; kedua ruas nonnegatif. Setelah dikuadratkan, gunakan $\rho^2=x^2+y^2$:

```math
4a^2-4a\rho=4cx+4c^2.
```

Dengan $e=c/a$, diperoleh

```math
\rho=a(1-e^2)-ex.
```

Ini sama dengan persamaan sebelumnya dengan $p=a(1-e^2)$. Untuk pemeriksaan balik pada elips, dari persamaan polar kita tahu radius maksimum $p/(1-e)=a(1+e)<2a$. Jadi $2a-\rho>0$, dan penguadratan dapat dibalik untuk memperoleh jumlah jarak $2a$.

### Parabola: e=1

Koefisien kuadrat $x$ menghilang:

```math
y^2=p^2-2px.
```

Tulis

```math
x=\frac p2-\frac{y^2}{2p}.
```

Puncak berada di $(p/2,0)$; parabola membuka ke kiri. Fokus di $O$ dan direktriks $x=p$.

Penyebut $1+\cos\theta$ nonnegatif dan nol saat $\theta=\pi+2k\pi$. Untuk sudut lain radius positif. Tidak ada titik real berhingga pada arah terlarang; tidak boleh meletakkan nilai radius sembarang di sana.

### Hiperbola: e>1

Tetapkan $h=e^2-1>0$. Lengkapi kuadrat:

```math
h\left(x-\frac{ep}{h}\right)^2-y^2=\frac{p^2}{h}.
```

Maka

```math
\frac{(x-ep/h)^2}{(p/h)^2}
-\frac{y^2}{p^2/h}=1.
```

Ini hiperbola berpusat di $(ep/h,0)$, semisumbu transversal $a=p/(e^2-1)$ dan semisumbu konjugat $b=p/\sqrt{e^2-1}$. Jarak fokus $c=ea$, sehingga salah satu fokus berada di titik asal.

Dalam definisi dua fokus, hiperbola ini mempunyai fokus kedua $(2c,0)$ dan perbedaan mutlak jarak $2a$. Pada cabang kiri, pusat fokus kedua lebih jauh: jarak kedua $d_2=\rho+2a$; penguadratan memberi $\rho=p-ex$. Pada cabang kanan, $\rho=d_2+2a$; hasil penguadratan memberi $\rho=ex-p$. Kedua hubungan digabung dengan radius bertanda $r=p-ex$. Kesetaraan juga mengikuti bentuk Kartesius hiperbola dan definisi fokus yang telah dibuktikan pada bab konik sebelumnya.

Perhatikan penyebut: $1+e\cos\theta$ bisa positif, nol, atau negatif. Sudut dengan penyebut negatif menghasilkan radius negatif, bukan jarak negatif. Radius positif menelusuri cabang dengan $x<d$; radius negatif menelusuri cabang dengan $x>d$. Membatasi radius positif saja akan membuang satu cabang.

Contoh $p=3,e=2$ dan $\theta=\pi$: penyebut $1-2=-1$, jadi $r=-3$. Titiknya $(3,0)$. Direktriksnya $x=d=3/2$, dan jarak ke fokus 3 sama dengan $e|3-3/2|=3$, sehingga sah.

Jika $\theta=0$, radius $r=1$, titik $(1,0)$ juga memenuhi definisi. Kedua titik berada di cabang berbeda. Sudut terlarang adalah $\cos\theta=-1/2$, yaitu $2\pi/3$ dan $4\pi/3$ modulo $2\pi$.

### Kasus e=0

Dalam keluarga persamaan $r=p/(1+e\cos\theta)$, jika $p>0$ dipertahankan sebagai parameter bebas dan $e=0$, kurva menjadi lingkaran $r=p$.

Namun bila kita mempertahankan definisi $p=ed$ dengan direktriks berhingga tetap, $e=0$ memaksa $p=0$. Kondisi $\rho=0|d-x|$ hanya memberi pusat. Jadi lingkaran $e=0$ adalah perluasan keluarga polar dengan parameter $p$ bebas, bukan konik nondegenerat dengan direktriks finite dan rasio jarak nol.

**Kredit:** R4 Appendix 3 hlm. 86–88, parameter elips dari fokus, formula $a,b$, klasifikasi konik dan problem 5–7. Bukti dua arah, pilihan radius bertanda, serta kasus batas $e=0$ dijelaskan secara eksplisit.

## 6. Lingkaran, garis dan spiral

### Lingkaran pusat asal

Jika $r=R$ dengan $R>0$, kita memperoleh seluruh lingkaran berpusat di asal dengan radius $R$ ketika $\theta$ mencakup satu putaran. Persamaan Kartesiusnya $x^2+y^2=R^2$.

Jika $r=-R$, himpunannya tetap lingkaran yang sama, tetapi titik mulai dan arah radial bergeser $\pi$. Jika $r=0$, kurva hanya pusat.

### Lingkaran yang melalui pusat

Pertimbangkan $r=a\cos\theta$ dengan $a>0$. Kalikan dengan $r$:

```math
r^2=ar\cos\theta=ax.
```

Maka

```math
(x-a/2)^2+y^2=(a/2)^2.
```

Lingkaran berpusat di $(a/2,0)$ dan radius $a/2$, melalui pusat.

Untuk pemeriksaan balik, ambil titik pada lingkaran yang bukan pusat. Pilih $r=\rho>0$ dan sudut titik tersebut. Karena $\rho^2=ax=a\rho\cos\theta$, kita dapat bagi dengan $\rho>0$ sehingga $\rho=a\cos\theta$. Titik pusat sendiri diperoleh pada $\theta=\pi/2$ karena $r=0$. Jadi persamaan setara sebagai himpunan titik.

Demikian pula $r=a\sin\theta$ menghasilkan $x^2+(y-a/2)^2=(a/2)^2$. Untuk koefisien $a<0$, pusat berpindah ke sisi negatif, radius $|a|/2$.

Perhatikan penelusuran: pada $r=a\cos\theta$, perubahan sudut sebesar $\pi$ membalik tanda radius dan arah sekaligus, sehingga titik yang digambar tetap. Kurva lengkap dapat digambar pada interval sepanjang $\pi$; meneruskan sampai $2\pi$ mengulang lingkaran tersebut.

### Garis dari sekan

Misalkan $r=a\sec\theta$ dengan $a\ne0$, pada sudut $\cos\theta\ne0$. Maka $r\cos\theta=a$, sehingga $x=a$.

Sebaliknya, semua titik pada garis $x=a$ mempunyai $x\ne0$, sehingga $\cos\theta\ne0$ untuk koordinat radius nonnol yang sah. Pilih radius nonnegatif dan sudut titik, lalu bagi persamaan $r\cos\theta=a$ dengan kosinus.

Jadi grafik polar ini tepat garis vertikal $x=a$. Jika $r=a\csc\theta$, dengan $a\ne0$ dan $\sin\theta\ne0$, hasilnya garis horizontal $y=a$.

### Spiral Archimedes

Persamaan

```math
r=k\theta,\qquad k>0
```

disebut spiral Archimedes. Pada $\theta\ge0$, radius meningkat linear dengan sudut. Setiap kenaikan satu putaran $2\pi$ menambah radius $2k\pi$. Karena itu jarak radial antara dua lilitan berturut-turut tetap.

Untuk $k=1$, beberapa titik:

| $\theta$ | $r$ | $(x,y)$ |
| --- | --- | --- |
| 0 | 0 | $(0,0)$ |
| $\pi/2$ | $\pi/2$ | $(0,\pi/2)$ |
| $\pi$ | $\pi$ | $(-\pi,0)$ |
| $3\pi/2$ | $3\pi/2$ | $(0,-3\pi/2)$ |
| $2\pi$ | $2\pi$ | $(2\pi,0)$ |

Jika sudut negatif juga dimasukkan, radiusnya negatif; arah sebenarnya bergeser $\pi$. Fungsi radial ganjil ($f(-\theta)=-f(\theta)$), maka kurva penuh simetris terhadap sumbu $y$.

Kurva ini tidak berupa satu lingkaran yang berulang, karena jarak $|r|=k|\theta|$ berubah tanpa batas. Kurva spiral lain dapat memakai hubungan radius yang berbeda. Misalnya $r=R e^{k\theta}$ dengan $R,k>0$ mengalikan radius dengan $e^{2k\pi}$ pada setiap putaran, bukan menambah jarak tetap. Ini spiral logaritmik, disebut demikian karena $\ln(r/R)=k\theta$.

**Kredit:** R4 Appendix 3 hlm. 85–86, lingkaran dan spiral Archimedes; problem 3(i)–(ii), 4 hlm. 88, sin dan sekan. Spiral logaritmik merupakan contoh tambahan dari fungsi eksponensial.

## 7. Kurva mawar: berapa kelopak yang benar-benar berbeda?

Kurva mawar (*rose curve*) mempunyai bentuk

```math
r=a\cos(n\theta),\qquad a>0,\quad n\in\mathbb Z_{>0}.
```

Kita ingin mengenali jumlah kelopak geometris, bukan hanya berapa kali fungsi radial berganti tanda.

Radius nol terjadi ketika

```math
n\theta=\pi/2+k\pi.
```

Jadi jarak antara dua sudut nol berturut-turut adalah $\pi/n$. Di antara nol-nol tersebut, radius tidak berubah tanda dan kurva berangkat dari asal lalu kembali ke asal.

Puncak besar radius $|r|=a$ terjadi pada $\theta=k\pi/n$. Ini merupakan tengah setiap interval yang terletak di antara dua nol berturut-turut.

### Kelopak positif dan negatif

Pada interval di mana $r>0$, arah titik adalah arah $\theta$.

Pada interval di mana $r<0$, arah sebenarnya $\theta+\pi$. Dengan demikian bentuk kelopak negatif tidak dibaca dari sudut $\theta$ saja. Kita harus memeriksa apakah arah setelah digeser $\pi$ sama dengan arah kelopak yang sudah digambar.

Untuk $\theta+\pi$,

```math
f(\theta+\pi)=a\cos(n\theta+n\pi)=(-1)^n f(\theta).
```

Jika $n$ ganjil, radius berbalik tanda. Arah juga berbalik, maka kedua titik sama. Seluruh kurva dapat ditelusuri pada interval sudut sepanjang $\pi$.

Jika $n$ genap, radius tidak berbalik. Titik menjadi kebalikan geometrisnya, sehingga kelopak pada setengah putaran berikutnya baru (kecuali titik asal).

### Mengapa jumlah kelopak tepat n atau 2n?

Dalam satu putaran penuh $2\pi$, ada $2n$ interval antara nol berturut-turut. Masing-masing memberi satu kelopak yang berangkat dan kembali ke pusat. Pada bagian dalam setiap interval, radius nonnol; sudut sebenarnya berbeda dari $\theta$ hanya sebesar 0 atau $\pi$ yang tetap sepanjang interval. Karena panjang interval $\pi/n\le\pi$, arah tidak berulang di dalamnya. Maka satu interval tidak menggandakan kelopak di dalam dirinya.

Dua sudut dengan titik nonpusat sama mesti berbeda kelipatan $2\pi$, atau berbeda $\pi$ dengan radius berlawanan tanda. Dalam satu putaran penuh, kemungkinan kedua terjadi tepat ketika $n$ ganjil, menurut identitas di atas.

Oleh karena itu:

- $n$ ganjil: $2n$ interval parameter menggambar setiap kelopak dua kali; ada tepat $n$ kelopak.
- $n$ genap: tidak ada pasangan interval berbeda yang menggandakan titik nonpusat; ada tepat $2n$ kelopak.

Contoh $r=2\cos(3\theta)$: tiga kelopak. Puncak kelopak positif mengarah pada $0,2\pi/3,4\pi/3$; kelopak negatif menelusuri puncak yang sama setelah perpindahan $\pi$.

Contoh $r=2\cos(2\theta)$: empat kelopak, puncaknya pada arah $0,\pi/2,\pi,3\pi/2$. Dua puncak terakhir tidak otomatis terlihat jika kita hanya memeriksa radius positif.

Untuk $r=a\sin(n\theta)$, gunakan $\sin(n\theta)=\cos(n\theta-\pi/2)$. Kurva diputar sebesar $\pi/(2n)$ dibanding mawar kosinus. Jumlah kelopak tetap sama.

### Mengganti r dengan nilai mutlak

Jika $r=|a\cos(n\theta)|$, semua radius nonnegatif. Pada satu putaran penuh, terdapat $2n$ interval nol yang masing-masing menggambar kelopak dalam arah interval tersebut.

Untuk $n$ genap, grafiknya sama dengan mawar bertanda: setiap kelopak negatif sudah dapat dipetakan ke kelopak positif yang searah melalui wakil sudut berbeda. Lebih tepat, jika $\cos(n\theta)<0$, titik pada grafik mutlak dapat diperoleh pada grafik bertanda dengan mengganti sudut $\theta$ menjadi $\theta+\pi$, karena radius bertanda tetap negatif dan arah berbalik. Sebaliknya setiap titik bertanda dapat direpresentasikan pada grafik mutlak.

Untuk $n$ ganjil, grafik mutlak mempunyai $2n$ kelopak, sedangkan grafik bertanda hanya $n$. Ia menambahkan kelopak yang sebelumnya dilipat ke arah berlawanan.

### Konversi Kartesius untuk mawar berkelopak empat

Untuk $r=a\cos(2\theta)$ dan $r\ne0$,

```math
\cos(2\theta)=\cos^2\theta-\sin^2\theta
=\frac{x^2-y^2}{r^2}.
```

Maka $r^3=a(x^2-y^2)$. Kuadratkan dan gunakan $r^2=x^2+y^2$:

```math
(x^2+y^2)^3=a^2(x^2-y^2)^2.
```

Pemeriksaan balik: untuk titik nonpusat yang memenuhi persamaan, $\rho^3=|a(x^2-y^2)|$. Pilih $r$ dengan magnitudo $\rho$ dan tanda yang sama dengan $a(x^2-y^2)$, sehingga $r^3=a(x^2-y^2)$. Pilih sudut yang sesuai dengan radius bertanda itu. Membagi dengan $r^2$ mengembalikan persamaan mawar.

Untuk pusat, $r=0$ dapat terjadi pada $\theta=\pi/4+k\pi/2$, sehingga pusat juga termasuk grafik. Tidak ada titik ekstra.

**Kredit:** R4 Appendix 3 problem 3(iii)–(vi), problem 4 hlm. 88, mawar kosinus dan bentuk nilai mutlak. Pembuktian jumlah kelopak umum, periode penelusuran, dan pemeriksaan Cartesius disusun orisinal.

## 8. Cardioid dan limaçon

Ambil keluarga

```math
r=a+b\cos\theta,\qquad a>0,\ b>0.
```

Keluarga ini disebut limaçon (*limaçon*, dari kata Prancis untuk siput). Garis simetrinya sumbu $x$ karena fungsi radial genap. Bentuk dengan sinus dapat diperoleh dengan rotasi seperempat putaran.

Bentuk kurva berubah tergantung perbandingan $a/b$. Kita mulai dari nilai radius minimum dan maksimum: masing-masing $a-b$ dan $a+b$.

### Cardioid: a=b

Jika $a=b$, persamaan menjadi $r=a(1+\cos\theta)$. Radius tidak negatif, mencapai nol tepat pada $\theta=\pi+2k\pi$. Kurva menyempit ke pusat pada arah tersebut. Bentuk bernama cardioid (*cardioid*, berbentuk hati).

Misalnya $r=2(1+\cos\theta)$: pada 0 nilai 4, pada $\pi/2$ nilai 2, pada $\pi$ nol, pada $3\pi/2$ nilai 2. Keempat posisi dan simetri memberi kerangka sketsa.

Grafik cardioid ini juga diberikan oleh $r=-a+a\cos\theta$. Sebab jika $(r,\theta)$ memenuhi $r=a(1+\cos\theta)$, wakil $(r',\theta')=(-r,\theta+\pi)$ memenuhi $r'=-a+a\cos\theta'$. Sebaliknya transformasi wakil tersebut dapat dibalik.

Kita belum menggunakan diferensial untuk menyatakan sifat garis singgung di pusat; yang dibuktikan adalah radius mencapai nol pada satu arah per putaran dan kurva kembali ke pusat.

### Limaçon tanpa putaran dalam: a>b

Ketika $a>b$, radius selalu positif. Grafik tidak pernah melalui pusat dan setiap sudut pada satu putaran memberikan arah titik yang unik. Tidak ada simpul yang terjadi karena radius menjadi negatif.

Untuk membedakan apakah ada lekukan di sisi kiri, perhatikan koordinat mendatar

```math
x(\theta)=(a+b\cos\theta)\cos\theta.
```

Letakkan $u=\cos\theta$ sehingga $-1\le u\le1$ dan $x=a u+b u^2$. Di sudut $\pi$, $u=-1$, titik di sisi kiri sumbu $x$ mempunyai koordinat $-a+b$.

Selisih koordinat mendatar titik lain terhadap titik ini adalah

```math
(a u+b u^2)-(-a+b)
=(u+1)\bigl(a+b(u-1)\bigr).
```

Jika $b<a<2b$, untuk $u$ yang cukup dekat dengan -1 dari kanan, faktor kedua negatif; faktor pertama positif. Maka terdapat titik berdekatan di atas dan di bawah sumbu $x$ yang lebih jauh ke kiri daripada titik pada sumbu. Ini membuktikan adanya lekukan pada sisi kiri (*dimple*).

Jika $a\ge2b$, faktor kedua nonnegatif untuk semua $u\in[-1,1]$. Tidak ada titik lebih jauh ke kiri daripada titik sumbu tersebut. Pada $a=2b$, selisih menjadi $b(u+1)^2$, tetap nonnegatif. Jadi ambang $a=2b$ benar-benar membedakan ada atau tidaknya lekukan tipe ini. Istilah “cembung” untuk seluruh kurva memerlukan pemeriksaan geometri lebih lanjut; kita belum membuktikan kriteria kelengkungan global.

### Limaçon dengan putaran dalam: 0<a<b

Sekarang radius minimum $a-b<0$. Ada dua sudut dalam satu putaran yang membuat radius nol, karena $\cos\theta=-a/b$ mempunyai dua solusi berbeda.

Pada interval di antara kedua akar itu sekitar $\pi$, radius negatif. Titik-titiknya dipetakan ke arah berlawanan, membentuk putaran yang lebih kecil. Pada interval sisanya, radius positif membentuk putaran luar. Keduanya bertemu di pusat.

Untuk menunjukkan putaran negatif bukan hanya pengulangan lintasan positif, andaikan titik nonpusat yang sama muncul di dua sudut berbeda dalam satu putaran. Berdasarkan ekuivalensi polar, kedua sudut harus berbeda $\pi$ dan radiusnya berlawanan tanda.

Tetapi

```math
r(\theta+\pi)=a-b\cos\theta,\qquad
-r(\theta)=-a-b\cos\theta.
```

Kedua bilangan itu sama hanya jika $a=0$, padahal $a>0$. Jadi tidak terjadi duplikasi titik nonpusat; dua putaran mempunyai lintasan berbeda.

Contoh $r=1+2\cos\theta$. Radius nol ketika $\cos\theta=-1/2$, sudut $2\pi/3,4\pi/3$. Pada $\theta=0$, radius 3, titik $(3,0)$. Pada $\theta=\pi$, radius -1, titik $(1,0)$ di sisi positif, berada pada putaran dalam.

**Kredit:** R4 Appendix 3 problems 8–9 hlm. 89, cardioid dan contoh limaçon dengan dan tanpa radius negatif. Bukti ambang lekukan dan ketidakduplikasian putaran dirancang dari persamaan koordinat.

## 9. Mengubah limaçon dan cardioid ke persamaan Kartesius

Mulai dari $r=a+b\cos\theta$. Kalikan dengan $r$:

```math
r^2=ar+br\cos\theta=ar+bx.
```

Tuliskan $s=x^2+y^2=r^2$. Maka $s-bx=ar$. Jika kita kuadratkan, diperoleh

```math
(x^2+y^2-bx)^2=a^2(x^2+y^2).
```

Persamaan ini benar untuk semua titik pada grafik polar. Tetapi kita harus memeriksa arah sebaliknya.

Untuk sebuah titik nonpusat yang memenuhi persamaan kuadrat, $\rho=\sqrt{s}>0$. Persamaan memberi

```math
|s-bx|=a\rho.
```

Pilih radius bertanda $r=(s-bx)/a$. Karena $|r|=\rho$, ada sudut yang mewakili titik dengan radius tersebut. Persamaan $s-bx=ar$ dapat dibagi dengan $r\ne0$ untuk memperoleh

```math
r=a+b\frac xr=a+b\cos\theta.
```

Jadi semua titik nonpusat pada persamaan Kartesius tersebut benar-benar ada pada grafik bertanda.

Bagaimana dengan pusat? Persamaan Kartesius selalu menerima $(0,0)$, sebab seluruh sukunya nol. Namun pada persamaan polar $r=a+b\cos\theta$, radius nol hanya mungkin bila $a\le b$. Jika $a>b$, pusat merupakan titik tambahan palsu karena pengalian dengan radius dan langkah pembagian balik tidak sah di nol.

Untuk cardioid $a=b$, asal memang sah; tidak ada titik tambahan. Jika memakai radius nonnegatif saja untuk limaçon $a<b$, persamaan kuadrat dapat menyertakan titik putaran yang hanya terwakili oleh radius negatif. Jadi konvensi radius harus disebut.

Contoh untuk $r=3(1-\sin\theta)$, persamaan sebelum kuadrat dengan radius nonnegatif adalah

```math
x^2+y^2+3y=3\sqrt{x^2+y^2}.
```

Persamaan kuadratnya

```math
(x^2+y^2+3y)^2=9(x^2+y^2).
```

Jika titik nonpusat memenuhi bentuk kuadrat, tanda negatif di ruas kanan persamaan sebelum kuadrat akan memberi $\rho^2=-3\rho-3y\le0$ karena $y\ge-\rho$. Kontradiksi dengan $\rho>0$. Jadi tanda positif benar, dan pusat juga sah. Ini adalah pemeriksaan balik yang lengkap, bukan hanya eliminasi maju.

**Kredit:** R4 Appendix 3 problem 8 hlm. 89, konversi cardioid dan persamaan Kartesius. Analisis titik tambahan di pusat untuk limaçon umum merupakan pengembangan eksplisit.

## 10. Lemniscate dan keluarga kurva Cassini

Ambil dua titik tetap $F_1=(-c,0)$ dan $F_2=(c,0)$ dengan $c>0$. Kita mencari himpunan titik $P$ yang hasil kali jaraknya ke kedua fokus merupakan konstanta $q>0$.

```math
d_1d_2=q.
```

Inilah keluarga kurva Cassini. Nama Cassini merujuk pada astronom Giovanni Domenico Cassini, yang membahas kurva tersebut dalam sejarah astronomi. Parameter $q$ memiliki satuan panjang kuadrat, karena merupakan hasil kali dua jarak.

Tuliskan $d_1^2=(x+c)^2+y^2$ dan $d_2^2=(x-c)^2+y^2$. Karena jarak nonnegatif, kondisi $d_1d_2=q>0$ setara dengan $d_1^2d_2^2=q^2$.

Dengan $s=x^2+y^2$,

```math
(s+c^2+2cx)(s+c^2-2cx)=q^2.
```

Gunakan selisih kuadrat:

```math
s^2-2c^2(x^2-y^2)+c^4=q^2.
```

Dalam koordinat polar, $s=r^2$ dan $x^2-y^2=r^2\cos2\theta$, sehingga

```math
r^4-2c^2 r^2\cos2\theta+c^4=q^2.
```

Setiap langkah setara karena penguadratan berlaku pada hasil kali jarak nonnegatif dengan target positif. Tidak ada tanda negatif hasil kali jarak yang mungkin terlewat.

### Kasus khusus: lemniscate

Bila $q=c^2$, persamaan Kartesius menjadi

```math
(x^2+y^2)^2=2c^2(x^2-y^2).
```

Pada titik nonpusat, persamaan polar dapat dibagi $r^2$ dan memberi

```math
r^2=2c^2\cos2\theta.
```

Ini lemniscate Bernoulli, kurva dengan bentuk menyerupai pita atau angka delapan. Radius real hanya ada bila $\cos2\theta\ge0$.

Jika $\theta$ dekat 0, kosinus 2 sudut positif; lintasan berada di sisi kanan. Jika $\theta$ dekat $\pi$, kondisi sama dan lintasan berada di sisi kiri. Pada arah $\theta=\pi/4,3\pi/4,5\pi/4,7\pi/4$, radius nol dan titiknya pusat.

Perlu memeriksa pusat setelah membagi dengan $r^2$: pada titik pusat, kedua jarak $d_1=d_2=c$, sehingga hasil kalinya $c^2$. Jadi asal memang termasuk kurva dan juga diperoleh dari persamaan $r^2=2c^2\cos2\theta$ pada empat sudut batas.

Puncak horizontal berada pada $x=\pm\sqrt2 c,y=0$. Ini mengikuti $r^2=2c^2$ ketika $\theta=0$ atau $\pi$. Tidak ada titik nonpusat pada sumbu vertikal karena $\cos\pi=-1$.

### Dua keluarga bentuk lainnya

Untuk mengamati bentuk saat $q\ne c^2$, ambil $z=r^2\ge0$. Persamaan kuadrat dalam $z$ memberi

```math
z=c^2\cos2\theta
\ \pm\sqrt{q^2-c^4\sin^2 2\theta}.
```

Kita hanya menerima akar $z$ real dan nonnegatif.

Jika $q>c^2$, maka $q^2-c^4\sin^2 2\theta$ selalu positif, dan

```math
q^2-c^4\sin^2 2\theta
>c^4\cos^2 2\theta.
```

Akibatnya akar dengan tanda plus selalu positif, dan tanda minus selalu negatif. Untuk setiap arah ada tepat satu jarak positif dari pusat, sehingga penelusuran membentuk satu kurva tertutup yang mengelilingi pusat. Bentuk ini tidak harus elips.

Jika $0<q<c^2$, hasil kali dua akar dari persamaan kuadrat $z$ ialah $c^4-q^2>0$. Agar keduanya positif, jumlah akar $2c^2\cos2\theta$ harus positif. Syarat akar real juga memerlukan $|\sin2\theta|\le q/c^2$.

Gabungan kondisi tersebut membatasi sudut ke dua rentang sekitar arah 0 dan $\pi$. Dalam interior rentang masing-masing tersedia dua jarak positif; pada batas ketika diskriminan nol dua jarak berimpit. Citra pada setiap rentang membentuk satu putaran terpisah. Pusat tidak ikut karena di pusat hasil kali jarak $c^2>q$. Jadi dua putaran terpisah, masing-masing di sekitar satu fokus.

Contoh dengan $c=2$:

- $q=3$ lebih kecil dari $c^2=4$: dua kelompok tertutup terpisah.
- $q=4$: lemniscate dengan dua putaran yang bertemu di pusat.
- $q=5$ lebih besar dari 4: satu kelompok tertutup yang mengelilingi pusat.

Dengan demikian, perubahan hasil kali jarak menghasilkan perubahan bentuk kurva. Ini berbeda dari elips yang menggunakan **jumlah** jarak, serta hiperbola yang menggunakan **selisih mutlak** jarak.

**Kredit:** R4 Appendix 3 problem 10 hlm. 89, lemniscate, persamaan Kartesius, hasil kali jarak fokus, dan kasus di sekitar nilai kritis. Klasifikasi dua akar radius kuadrat digunakan untuk memberi alasan lebih eksplisit daripada sketsa.

## 11. Catatan istilah dan cara mengetahui hasil

- **Polar** berkaitan dengan *pole*, kutub atau pusat.
- **Radius** berasal dari Latin yang berarti batang atau jari-jari; radius bertanda pada koordinat bukan jarak negatif.
- **Kartesius** adalah eponim terkait René Descartes; persamaan Kartesius memakai koordinat mendatar dan vertikal.
- **Direktriks** berkaitan dengan garis yang mengarahkan. Di bab ini sifatnya ditetapkan oleh kondisi rasio jarak.
- **Eksentrisitas** berasal dari istilah yang terkait penyimpangan dari pusat; definisinya di konik adalah rasio fokus terhadap direktriks.
- **Spiral** berkaitan dengan bentuk lilitan. Spiral Archimedes dan logaritmik berbeda dalam aturan pertambahan radius.
- **Cardioid** berasal dari unsur Yunani yang merujuk pada jantung dan bentuk menyerupai. 
- **Limaçon** berasal dari bahasa Prancis untuk siput.
- **Lemniscate** berkaitan dengan pita atau simpul berbentuk pita. 
- **Cassini** adalah nama eponim. Identitas hasil kali jarak menentukan kurvanya, bukan nama tersebut.

Riwayat nama kurva: [MacTutor, Spiral of Archimedes](https://mathshistory.st-andrews.ac.uk/Curves/Spiral/), [Cardioid](https://mathshistory.st-andrews.ac.uk/Curves/Cardioid/), [Limacon of Pascal](https://mathshistory.st-andrews.ac.uk/Curves/Limacon/), [Lemniscate of Bernoulli](https://mathshistory.st-andrews.ac.uk/Curves/Lemniscate/), dan [Cassinian Ovals](https://mathshistory.st-andrews.ac.uk/Curves/Cassinian/).

Sumber leksikal: [polar](https://www.merriam-webster.com/dictionary/polar), [radius](https://www.merriam-webster.com/dictionary/radius), [directrix](https://www.merriam-webster.com/dictionary/directrix), [eccentricity](https://www.merriam-webster.com/dictionary/eccentricity), [spiral](https://www.merriam-webster.com/dictionary/spiral), [cardioid](https://www.merriam-webster.com/dictionary/cardioid), [limacon](https://www.merriam-webster.com/dictionary/limacon), [lemniscate](https://www.merriam-webster.com/dictionary/lemniscate).

Cara mengetahui hasil:

- Konversi berasal dari definisi pemetaan. Kesetaraan dua pasangan diperiksa melalui arah dan jarak.
- Persamaan polar menentukan citra himpunan pasangan; jumlah pasangan bukan jumlah titik geometris.
- Klasifikasi konik memakai kondisi jarak dan pelengkapan kuadrat.
- Eliminasi variabel sering memberikan implikasi maju saja. Pemeriksaan balik, khususnya tanda radius dan titik pusat, diperlukan untuk kesetaraan.
- Jumlah kelopak dibuktikan dengan interval nol dan kondisi duplikasi titik, bukan hanya pengamatan gambar.
- Bentuk Cassini dibedakan dari kondisi akar kuadrat radius, sedangkan kelengkungan dan analisis gerak pada kurva akan masuk materi berikutnya.

## 12. Latihan bertingkat

**Tingkat A — konversi dan citra koordinat.**

1. Ubah $(4,\pi/6)$ dari polar ke Kartesius.

2. Ubah $(-6,\pi/3)$ ke Kartesius.

3. Berikan tiga pasangan polar berbeda untuk titik $(2,0)$.

4. Tentukan wakil polar baku $r>0,0\le\theta<2\pi$ untuk $(-4,-4)$.

5. Tentukan wakil baku untuk $(0,-7)$.

6. Apakah $(0,\pi/6)$ dan $(0,-5\pi/9)$ berbeda titik?

7. Tentukan apakah $(3,\pi/4)$ dan $(-3,5\pi/4)$ mewakili titik yang sama.

8. Tentukan apakah $(2,\pi/3)$ dan $(2,4\pi/3)$ mewakili titik yang sama.

9. Hitung jarak titik polar $(2,0)$ dan $(3,\pi/3)$.

10. Hitung jarak titik $(-2,0)$ dan $(3,\pi/3)$.

11. Deskripsikan citra $1\le r\le3$, $0\le\theta\le\pi/2$.

12. Deskripsikan citra $0\le r\le4$, $0\le\theta<2\pi$.

13. Deskripsikan grafik $r=2$ untuk $\theta\in[0,\pi]$.

14. Fungsi $r=f(\theta)$ ganjil pada seluruh real. Simetri apa yang langsung mengikuti?

**Tingkat B — konik fokus dan direktriks.**

15. Turunkan persamaan polar konik fokus asal, direktriks $x=4$, eksentrisitas $1/2$.

16. Untuk konik latihan 15, hitung pusat dan kedua semisumbu.

17. Untuk fokus asal, direktriks $y=3$ dan $e=1$, tulis persamaan polar dan Kartesius.

18. Tentukan puncak parabola latihan 17 dan arah buka.

19. Tentukan titik yang ditelusuri $r=4/(1+3\cos\theta)$ ketika $\theta=\pi$. Periksa kondisi fokus-direktriks.

20. Cari sudut terlarang dari $r=4/(1+2\cos\theta)$ pada satu putaran $[0,2\pi)$.

21. Ubah $r=3/(1+2\cos\theta)$ ke bentuk Kartesius standar.

22. Untuk hiperbola latihan 21, jelaskan mengapa membatasi $r>0$ membuang cabang.

23. Jika $e=0,p=5$ pada rumus polar $r=p/(1+e\cos\theta)$, kurva apa? Apakah ini berasio fokus-direktriks nol dengan direktriks finite?

24. Konik $r=8/(1+\frac12\cos\theta)$ adalah elips. Cari dua fokus dan semisumbu.

**Tingkat C — lingkaran, spiral, mawar.**

25. Konversikan $r=6\cos\theta$ ke Kartesius dan sebutkan pusat/radius.

26. Konversikan $r=-8\sin\theta$ ke Kartesius.

27. Konversikan $r=5\sec\theta$ ke Kartesius, dan jelaskan arah balik.

28. Konversikan $r=-2\csc\theta$ ke Kartesius.

29. Spiral $r=3\theta$ pada $\theta\ge0$: berapa selisih radial tiap putaran?

30. Untuk spiral $r=2\theta$ dengan sudut negatif diizinkan, cari titik saat $\theta=-\pi/2$.

31. Untuk spiral $r=4e^{\theta/2}$, berapa rasio radius dari satu putaran ke berikutnya?

32. Tentukan jumlah kelopak dan radius puncak $r=3\cos(5\theta)$.

33. Tentukan jumlah kelopak $r=\sin(4\theta)$ dan rotasinya terhadap mawar kosinus dengan n sama.

34. Untuk $r=2\cos(2\theta)$, sebutkan titik puncak kelopak pada bidang.

35. Bandingkan jumlah kelopak $r=|\cos(3\theta)|$ dengan $r=\cos(3\theta)$.

36. Apakah $r=|\cos(4\theta)|$ mempunyai himpunan titik sama dengan $r=\cos(4\theta)$?

37. Konversi $r=3\cos(2\theta)$ ke persamaan Kartesius.

38. Untuk $r=2\cos(2\theta)$, apakah $(0,2)$ memenuhi persamaan bila kita memakai radius bertanda?

**Tingkat D — limaçon dan Cassini.**

39. Klasifikasikan $r=5+5\cos\theta$: nilai radius terbesar/kecil, serta apakah melalui asal.

40. Klasifikasikan $r=3+2\cos\theta$ berdasarkan lekukan yang dibuktikan.

41. Klasifikasikan $r=5+2\cos\theta$ dan jelaskan ambang sisi kiri.

42. Untuk $r=1+3\cos\theta$, jelaskan interval putaran dalam.

43. Pada latihan 42, temukan titik saat $\theta=\pi$.

44. Konversi $r=2+3\cos\theta$ ke Kartesius dan periksa asal.

45. Konversi $r=4+2\cos\theta$ ke Kartesius. Apakah persamaan kuadrat memiliki titik tambahan?

46. Konversi cardioid $r=2(1+\sin\theta)$ ke Kartesius dan periksa tanda akar.

47. Jika fokus Cassini adalah $(-3,0),(3,0)$ dan hasil kali jaraknya 9, tulis persamaan polar dan Kartesius.

48. Pada lemniscate latihan 47, cari titik puncak horizontal dan periksa pusat.

49. Untuk fokus Cassini $(-2,0),(2,0)$ dan hasil kali jarak $q=3$, tentukan persamaan kuadrat dalam $z=r^2$ dan jenis bentuk.

50. Untuk fokus yang sama dengan latihan 49 tetapi $q=6$, jelaskan mengapa ada satu radius positif pada semua arah.

51. Mengapa penguadratan kondisi Cassini $d_1d_2=q>0$ tidak menambah solusi dari $d_1d_2=-q$?

52. Sebutkan perbedaan definisi elips, hiperbola, dan Cassini dari dua fokus.

## 13. Pembahasan latihan

1. $x=4\sqrt3/2=2\sqrt3$, $y=4/2=2$.

2. $x=-3$, $y=-3\sqrt3$. Radius negatif menunjuk ke kuadran ketiga.

3. Contoh $(2,0),(2,2\pi),(-2,\pi)$. Semua memberi Kartesius $(2,0)$.

4. $r=4\sqrt2$, kuadran ketiga dengan sudut $5\pi/4$.

5. $r=7,\theta=3\pi/2$.

6. Tidak. Radius 0 menghasilkan titik asal untuk semua sudut.

7. Ya, radius berlawanan tanda dan sudut berbeda $\pi$.

8. Tidak. Radius sama dan arah berlawanan; kedua titik merupakan kebalikan terhadap pusat.

9. $d^2=4+9-12(1/2)=7$. Jarak $\sqrt7$.

10. $d^2=4+9-2(-2)(3)(1/2)=19$. Jarak $\sqrt{19}$.

11. Sektor gelang kuadran pertama, antara lingkaran berjari-jari 1 dan 3 serta ruas pada sumbu positif. Kedua batas termasuk.

12. Cakram tertutup dengan radius 4, termasuk pusat dan lingkaran batas.

13. Setengah lingkaran bagian atas, berpusat di asal, termasuk dua ujung.

14. Karena $f(-\theta)=-f(\theta)$, titik pada $-\theta$ menjadi $(-x,y)$. Grafik simetris terhadap sumbu $y$.

15. $p=ed=2$. Persamaan $r=2/(1+\frac12\cos\theta)$, penyebut selalu positif.

16. $h=1-1/4=3/4$. Pusat $(-ep/h,0)=(-4/3,0)$. Semisumbu panjang $p/h=8/3$, pendek $p/\sqrt h=4/\sqrt3$.

17. $p=3$. Polar $r=3/(1+\sin\theta)$ dengan penyebut nonnol. Kartesius $x^2+y^2=(3-y)^2$, jadi $x^2=9-6y$.

18. Dari $y=3/2-x^2/6$, puncak $(0,3/2)$ dan buka ke bawah.

19. $r=4/(1-3)=-2$, sehingga titik $(2,0)$. Direktriks $x=p/e=4/3$. Jarak fokus 2, dan $3|2-4/3|=2$.

20. Penyebut nol iff $\cos\theta=-1/2$, sehingga $2\pi/3,4\pi/3$.

21. $-3x^2+y^2=9-12x$. Susun $3(x-2)^2-y^2=3$, jadi $(x-2)^2-y^2/3=1$.

22. $r=p-ex=3-2x$. Cabang kanan mempunyai $x\ge3>3/2$, jadi $r<0$. Cabang kiri mencakup $x\le1<3/2$, dengan $r>0$.

23. Kurva lingkaran radius 5. Tidak: untuk $p=ed$ dan direktriks finite, $e=0$ memaksa $p=0$; lingkaran radius positif merupakan perluasan keluarga parameter bebas.

24. $a=8/(3/4)=32/3$, $c=ea=16/3$, $b=8/\sqrt{3/4}=16/\sqrt3$. Pusat $(-16/3,0)$, fokus $(0,0)$ dan $(-32/3,0)$.

25. $r^2=6x$. Maka $(x-3)^2+y^2=9$. Pusat $(3,0)$, radius 3.

26. $x^2+y^2=-8y$, sehingga $x^2+(y+4)^2=16$. Pusat $(0,-4)$, radius 4.

27. Persamaan $x=5$, domain $\cos\theta\ne0$. Setiap titik pada garis memiliki $x\ne0$, sehingga radius nonnol dan kosinus nonnol, maka $r=5/\cos\theta$ sah.

28. $r\sin\theta=-2$ memberi $y=-2$. Arah balik valid karena setiap titik garis memiliki $y\ne0$.

29. $r(\theta+2\pi)-r(\theta)=6\pi$.

30. $r=-\pi$, sehingga $x=0$ dan $y=(-\pi)(-1)=\pi$. Titik $(0,\pi)$.

31. $r(\theta+2\pi)/r(\theta)=e^\pi$.

32. $n=5$ ganjil memberi 5 kelopak; besar radius puncak 3.

33. $n=4$ genap memberi 8 kelopak. Karena sinus sama dengan $\cos(4(\theta-\pi/8))$, rotasi $\pi/8$.

34. Puncak pada arah horizontal/vertikal: $(2,0),(0,2),(-2,0),(0,-2)$. Radius bertanda negatif pada sudut $\pi/2$ dan $3\pi/2$ menggambar sisi vertikal berlawanan.

35. Bentuk mutlak memiliki 6 kelopak karena semuanya radial positif; bentuk bertanda hanya 3 karena penelusuran setelah tambahan $\pi$ berulang.

36. Ya. Jika radius bertanda negatif, geser sudut $\pi$ untuk memperoleh wakil dengan radius positif pada bentuk mutlak. Pada bentuk bertanda genap, fungsi radial tidak berubah ketika sudut ditambah $\pi$, sehingga arah balik pun sah.

37. Kalikan dengan $r^2$ untuk memperoleh $r^3=3(x^2-y^2)$ pada nonpusat; kuadratkan: $(x^2+y^2)^3=9(x^2-y^2)^2$. Pusat sah karena mawar melalui pusat.

38. Ya. Ambil $(r,\theta)=(-2,3\pi/2)$; $2\cos(3\pi)=-2$ dan titiknya $(0,2)$.

39. Cardioid karena $a=b=5$. Radius maksimum 10, minimum 0 pada $\theta=\pi$, jadi melalui asal.

40. $b<a<2b$ karena $2<3<4$. Radius positif selalu, tetapi terdapat lekukan pada sisi kiri.

41. $a=5\ge2b=4$. Radius positif dan tidak ada titik yang lebih jauh ke kiri dari titik pada $\theta=\pi$. Tidak mengklaim bukti kelengkungan global.

42. Radius negatif ketika $\cos\theta<-1/3$. Pada satu putaran, intervalnya antara $\alpha=\arccos(-1/3)$ dan $2\pi-\alpha$. Kedua ujung radius nol.

43. $r=1-3=-2$ sehingga titik $(2,0)$, yakni puncak radial negatif yang berada pada sisi positif.

44. $(x^2+y^2-3x)^2=4(x^2+y^2)$. Pusat sah karena $r=0$ terjadi saat $\cos\theta=-2/3$.

45. $(x^2+y^2-2x)^2=16(x^2+y^2)$. Asal memenuhi persamaan kuadrat tetapi tidak memenuhi grafik polar karena radius selalu sekurang-kurangnya 2. Asal harus dibuang.

46. Sebelum kuadrat, $s-2y=2\rho$. Sesudah kuadrat, $(x^2+y^2-2y)^2=4(x^2+y^2)$. Untuk titik nonpusat, tanda negatif memberi $\rho^2=2y-2\rho\le0$, kontradiksi. Asal juga sah.

47. $c=3,q=9=c^2$. Lemniscate $r^2=18\cos2\theta$; Kartesius $(x^2+y^2)^2=18(x^2-y^2)$.

48. Puncak $x=\pm3\sqrt2,y=0$. Kedua fokus berjarak 3 dari pusat, hasil kali 9, jadi pusat sah.

49. $z^2-8\cos2\theta\,z+16=9$, atau $z^2-8\cos2\theta\,z+7=0$. Karena $q=3<4=c^2$, dua putaran terpisah.

50. Akar $z=4\cos2\theta\pm\sqrt{36-16\sin^22\theta}$. Akar kuadrat lebih besar dari $|4\cos2\theta|$, jadi tanda plus memberi $z>0$, tanda minus $z<0$. Satu jarak positif tiap arah; kurva satu putaran mengelilingi pusat.

51. Jarak $d_1,d_2$ nonnegatif, sehingga hasil kalinya nonnegatif. Akar negatif dari persamaan kuadrat mustahil untuk hasil kali jarak. Karena $q>0$, kesetaraan tetap.

52. Elips menetapkan jumlah dua jarak, hiperbola menetapkan selisih mutlak dua jarak, Cassini menetapkan hasil kali dua jarak. Tiga syarat berbeda dapat menghasilkan bentuk geometris berbeda.

## 14. Evaluasi mandiri

Tulis konvensi radius, domain sudut, dan pemeriksaan balik setiap eliminasi. Ketika diminta mengenali kurva, tunjukkan alasan aljabar serta informasi geometris yang diperoleh.

1. Tentukan koordinat Kartesius $(-4,5\pi/6)$, lalu tulis wakil polar nonnegatif dengan sudut pada $[0,2\pi)$.

2. Tentukan jarak antara titik polar $(-3,\pi/4)$ dan $(5,3\pi/4)$, dengan menggunakan formula jarak bertanda.

3. Fokus di asal, direktriks $x=6$, eksentrisitas $2/3$. Tentukan persamaan polar, pusat dan semisumbu elips, dan jelaskan domain sudut.

4. Untuk fokus asal dan direktriks $x=3$ dengan $e=2$, tulis persamaan polar dan periksa titik pada $\theta=\pi$. Jelaskan domain radius bertanda.

5. Konversikan $r=4\sin\theta$ ke Kartesius dan buktikan arah balik termasuk pusat.

6. Bandingkan himpunan kelopak $r=\cos(6\theta)$, $r=\cos(7\theta)$ dan $r=|\cos(7\theta)|$. Jelaskan periode penelusuran dua bentuk bertanda.

7. Tentukan apakah $r=5+3\cos\theta$ mempunyai lekukan pada sisi kiri. Gunakan selisih koordinat, bukan gambar saja.

8. Ubah $r=3+2\cos\theta$ ke Kartesius, lalu tentukan apakah asal harus dikeluarkan.

9. Dua fokus Cassini berjarak 8 (berada di $(-4,0),(4,0)$) dan hasil kali jaraknya $q=16$. Turunkan persamaan lemniscate Kartesius, radius polar maksimum, dan titik pertemuan dengan sumbu vertikal.

10. Untuk fokus Cassini $(-4,0),(4,0)$ dan $q=20$, buktikan satu radius kuadrat positif untuk setiap arah dan jelaskan bentuknya; bandingkan dengan q=10.

## 15. Pembahasan evaluasi dan audit sumber

1. $x=(-4)(-\sqrt3/2)=2\sqrt3$, $y=(-4)(1/2)=-2$. Wakil radius positif 4 dan sudut $5\pi/6+\pi=11\pi/6$.

2. Selisih sudut $-\pi/2$ dengan kosinus nol. $d^2=9+25=34$, jadi $d=\sqrt{34}$.

3. $p=4$, sehingga $r=4/(1+\frac23\cos\theta)$. Karena $1-e>0$, penyebut tidak nol pada seluruh real. Pusat $(-ep/(1-e^2),0)=(-24/5,0)$; semisumbu panjang $a=36/5$, pendek $b=12/\sqrt5$.

4. $p=6$, rumus $r=6/(1+2\cos\theta)$ dengan larangan $\cos\theta=-1/2$. Saat $\theta=\pi$, $r=-6$ dan titik $(6,0)$. Jarak asal 6, jarak direktriks 3, jadi rasio benar 2. Radius negatif diperlukan untuk cabang di sisi kanan direktriks.

5. $r^2=4y$, jadi $x^2+(y-2)^2=4$. Jika titik bukan asal, pilih $r=\rho>0$; bagi $r^2=4r\sin\theta$ dengan $r$ untuk mendapatkan persamaan polar. Jika asal, pilih $\theta=0$ sehingga radius nol. Jadi seluruh lingkaran dan hanya lingkaran itu.

6. Untuk n genap 6 ada 12 kelopak dan penelusuran baru selesai setelah $2\pi$, karena penambahan $\pi$ tidak membalik radius. Untuk n ganjil 7 ada 7 kelopak dan penelusuran berulang setelah $\pi$. Bentuk mutlak 7 memiliki 14 kelopak karena radius selalu nonnegatif dan semua rentang sudut berbeda menghasilkan kelopak dalam arah tersebut.

7. $b<a<2b$ karena $3<5<6$. Tuliskan $u=\cos\theta$. Selisih terhadap titik kiri sumbu adalah $(u+1)(5+3(u-1))=(u+1)(2+3u)$. Untuk $u>-1$ cukup dekat -1, faktor kedua negatif sehingga terdapat titik lebih kiri dari titik sumbu. Ini lekukan tipe yang dibuktikan.

8. Persamaan $(x^2+y^2-2x)^2=9(x^2+y^2)$. Semua titik nonpusat memiliki wakil radius bertanda sah melalui pilihan $r=(s-2x)/3$. Asal memenuhi persamaan kuadrat tetapi radius polar paling kecil 1, jadi asal harus dikeluarkan.

9. $c=4$, $q=c^2$. Jadi $(x^2+y^2)^2=32(x^2-y^2)$, dan $r^2=32\cos2\theta$ pada sudut yang sah. Radius maksimum $\sqrt{32}=4\sqrt2$. Pada sumbu vertikal $x=0$, persamaan memberi $y^4=-32y^2$, sehingga hanya $y=0$.

10. Untuk $q=20>16$, akar $z=16\cos2\theta\pm\sqrt{400-256\sin^22\theta}$. Akar kuadrat selalu melebihi $|16\cos2\theta|$. Maka tepat satu akar positif pada setiap arah, kurva tertutup mengelilingi pusat. Untuk $q=10<16$, syarat diskriminan real serta jumlah akar positif membatasi arah ke sekitar 0 dan $\pi$, dan dua akar positif menyatu di ujung masing-masing rentang; dua putaran terpisah.

### Audit cakupan dan sumber

- **PC09.08:** Bagian 1–3 memuat pemetaan polar bertanda, ekuivalensi lengkap dan nonkeunikan pusat, wakil baku dan kuadran, jarak bertanda, citra sektor/gelang, grafik polar sebagai himpunan titik, simetri dan periode penelusuran.
- **PC09.09:** Bagian 4–5 memuat persamaan fokus-direktriks dengan eksentrisitas, nilai mutlak dan pilihan tanda untuk dua cabang, pembuktian dua arah, orientasi direktriks, penyebut terlarang, klasifikasi dari Kartesius, parameter semisumbu/fokus, koneksi definisi dua fokus, serta kasus batas lingkaran.
- **PC09.10:** Bagian 6–7 memuat lingkaran pusat asal/yang melalui asal, garis sekan/kosekan, spiral Archimedes/logaritmik, simetri, periode penelusuran, mawar sin/kos beserta jumlah kelopak ganjil/genap, nilai mutlak, dan konversi mawar berkelopak empat dengan pemeriksaan balik.
- **PC09.11:** Bagian 8–10 memuat cardioid dan ekuivalensi bentuk radius negatif, limaçon dengan dan tanpa putaran dalam, bukti ambang lekukan, pembatasan klaim cembung, konversi Kartesius dan titik ekstra pusat, lemniscate/Cassini dengan hasil kali jarak, persamaan polar/Kartesius, serta klasifikasi radius kuadrat.
- **Bukti sumber:** R4 Bab 4 Appendix 3 hlm. 84–89 (PDF Library 103–108) dan seluruh bagian aktual termasuk problems 1–10 dibaca ulang; R1 §14.1 hlm. 345–351 (PDF 361–367) dibaca ulang. Pada R4 problem 6, teks OCR mengenai orientasi direktriks dan komponen kosinus/sinus kurang selaras; derivasi mandiri memakai orientasi yang disebut secara eksplisit. Istilah semisumbu $a,b$ dibedakan dari panjang penuh sumbu. Seluruh contoh/latihan asli dan pembuktian kelopak, lekukan, radius bertanda, pemeriksaan balik, dan klasifikasi Cassini dibuat untuk bab ini.
- Terdapat 52 latihan dan 10 evaluasi dengan pembahasan terpisah. Persamaan parametrik umum, arah dan kecepatan lintasan, kelengkungan, serta kalkulus kurva akan dibahas pada unit lanjutan.
