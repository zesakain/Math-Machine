# Bab 11.2 — Geometri analitik: garis, parabola, elips dan hiperbola

**Sumber:** R1 Bab 12 §§1–5 hlm.281–310 hingga Part Four. Bab ini mempertemukan teknik koordinat, persamaan kuadrat, transformasi dan trig dengan kurva sederhana. Semua latihan sumber 31 kelompok garis, 25 parabola/lingkaran, 13 elips, 27 hiperbola dan delapan kelompok rotasi dikembangkan menjadi variasi orisinal. Fokus sumber adalah grafik persamaan, bukan teori conic lengkap; kita tambahkan lokus fokus/direktriks secara eksplisit untuk mempersiapkan Precalculus.

## 1. Grafik adalah himpunan solusi, bukan goresan

| Istilah | Etimologi | Arti |
|---|---|---|
| Geometri analitik | Yunani *geōmetria* (pengukuran bumi), *analysis* (mengurai). | Mempelajari himpunan titik melalui persamaan dan koordinat. |
| Grafik | Yunani *graphein*, menggambar/menulis. | Himpunan titik yang memenuhi suatu aturan atau persamaan. |
| Lokus | Latin *locus*, tempat. | Himpunan semua titik yang memenuhi kondisi tertentu. |
| Konik (*conic*) | Yunani *kōnos*, kerucut. | Kurva standar yang dapat muncul sebagai irisan bidang dengan kerucut. Di sini mula-mula didefinisikan via persamaan. |
| Parabola | Yunani *parabolē*, perbandingan/aplikasi. | Kurva kuadrat searah sumbu atau rotasinya; juga lokus ekuadistan fokus–direktriks. |
| Elips | Yunani *elleipsis*, kekurangan. | Dilatasi tak seragam lingkaran, ekuivalen jumlah jarak dua fokus tetap untuk parameter tertentu. |
| Hiperbola | Yunani *hyperbolē*, melampaui. | Kurva dua cabang dari xy=c≠0 dalam bentuk siku-siku, atau bentuk kanonik selisih kuadrat. |
| Fokus | Latin *fokus*, perapian/titik pusat. | Titik khusus dari karakterisasi jarak/optika. |
| Direktriks | Latin *dirigere*, mengarahkan. | Garis referensi dalam definisi lokus parabola. |
| Sumbu mayor/minor | Latin *mayor* (lebih besar), *minor* (lebih kecil). | Dua diameter tegak lurus elips sepanjang sumbu utama; setengah sumbu panjang setengah diameternya. |
| Asimtot | Yunani *asymptōtos*, tidak berimpit. | Garis yang selisih jaraknya menuju nol pada bagian ekstrem kurva tertentu. |

Grafik persamaan $F(x,y)=c$ adalah himpunan seluruh titik $(x,y)$ yang memenuhi persamaan tersebut dan domainnya. Misalnya jika F berpenyebut $x-2$, nilai $x=2$ dilarang. Mengalikan persamaan dengan $x-2$ tidak mengizinkan kita menambahkan titik terlarang.

Grafik persamaan tidak harus berbentuk fungsi $y=f(x)$. Garis vertikal $x=2$ dan lingkaran $x^2+y^2=r^2$ dapat mempunyai beberapa ordinat y untuk satu x. Parabola mendatar $x=y^2$ juga demikian. Tidak ada kegagalan definisi: grafik persamaan dan grafik fungsi memang berbeda kategori.

Untuk membuktikan suatu bentuk grafik, tunjukkan dua arah: setiap titik dari bentuk parametrik memenuhi persamaan, dan setiap titik yang memenuhi persamaan dapat diperoleh dari bentuk parametrik itu. Gambar beberapa titik berguna sebagai ilustrasi, tetapi bukan pembuktian lengkap.

## 2. Garis: sintesis aljabar dan koordinat

Persamaan $y=ax$ dapat ditulis sebagai titik parametrik $(x,ax)=x(1,a)$ untuk setiap x real. Karena vektor $(1,a)$ tak nol, grafiknya adalah garis melalui titik asal.

Jika $a>0$, garis naik ke kanan. Jika $a<0$, garis menurun. Jika a nol, garis horizontal. Bentuk $y=ax+b$ diperoleh dengan translasi vertikal sebesar b; garis baru sejajar dengan garis awal, dan berimpit jika b nol.

Dalam $y=-x$, proyeksi horizontal dan vertikal sebuah titik mempunyai panjang sama $|x|$, tetapi koordinat bertandanya saling berlawanan.

**Kemiringan.** Untuk dua titik berbeda $(x_1,y_1)$ dan $(x_2,y_2)$ dengan $x_2\ne x_1$, kemiringannya adalah


```math
m=\frac{y_2-y_1}{x_2-x_1}.
```


Rumus diperoleh dengan mengurangkan dua persamaan $y_i=mx_i+b$. Jika urutan titik dibalik, pembilang dan penyebut sama-sama berubah tanda, sehingga hasil bagi tetap. Ini rasio bertanda, bukan sekadar rasio dua panjang.

Vektor arah $(1,m)$ menunjukkan hubungan dengan trigonometri: tangen sudut arah sama dengan m. Bentuk persamaan melalui titik acuan adalah


```math
y-y_1=m(x-x_1).
```


Bentuk ini mencakup titik acuan $x=x_1$. Sebaliknya bentuk hasil bagi $(y-y_1)/(x-x_1)=m$ tidak terdefinisi di titik tersebut. Gunakan bentuk tanpa penyebut agar titik acuan tidak hilang.

Jika kedua titik berbeda mempunyai x yang sama, garisnya vertikal $x=x_1$ dan kemiringannya tidak terdefinisi. Jika kedua titik identik, informasi itu tidak cukup menentukan satu garis.

**Contoh.** Garis melalui $(-2,5)$ dan $(4,-1)$ mempunyai $m=-6/6=-1$. Substitusi titik pertama memberi $y-5=-(x+2)$, sehingga $y=-x+3$. Titik kedua memenuhi persamaan, dan titik potong kedua sumbu masing-masing $(0,3)$ dan $(3,0)$.

Pada $y=mx+b$, titik potong sumbu y selalu $(0,b)$. Jika m nol, titik potong x tidak ada ketika b tak nol; jika keduanya nol, garis berimpit dengan sumbu x. Garis vertikal $x=c$ memotong sumbu x di $(c,0)$; ia tidak memotong sumbu y jika c tak nol, dan berimpit dengan sumbu y jika c nol.

Koordinat irasional tidak perlu dibulatkan. Garis melalui $(\sqrt2,3)$ dan $(\pi,-1)$ mempunyai


```math
m=\frac{-4}{\pi-\sqrt2},\qquad b=3+\frac{4\sqrt2}{\pi-\sqrt2}.
```


Penyebut tak nol karena $\pi>3>\sqrt2$. Bentuk $y-3=m(x-\sqrt2)$ sama eksaknya. Garis melalui $(-\sqrt3,1)$ dan $(\sqrt3,7)$ mempunyai $m=6/(2\sqrt3)=\sqrt3$.

Pada bentuk parametrik $P+tD$ dengan $D=(a,b)\ne0$, kemiringan $b/a$ jika $a\ne0$; jika a nol garis vertikal. Untuk persamaan umum $Ax+By=C$ dengan $B\ne0$, kemiringannya $-A/B$. Jika $B=0,A\ne0$, garis vertikal $x=C/A$. Jika A dan B nol, grafik adalah seluruh bidang atau kosong, bukan sebuah garis.

**Perpotongan dua garis.** Jika kemiringan sama, kedua garis sejajar berbeda atau berimpit sesuai titik potong sumbu y. Jika berbeda, persamaan $(m_1-m_2)x=b_2-b_1$ menentukan tepat satu x, lalu y.

Contoh $y=3x-2$ dan $y=-x+6$ berpotongan di $(2,4)$. Contoh lain, $2x-3y=1$ dan $x+y=4$: substitusi $x=4-y$ memberi $8-5y=1$, sehingga $(x,y)=(13/5,7/5)$. Periksa kedua persamaan asli.

Persamaan $2x+4y=6$ dan $x+2y=3$ menyatakan garis yang sama. Jika persamaan kedua diganti dengan $x+2y=4$, garisnya sejajar berbeda.

**Garis dan lingkaran.** Untuk lingkaran berpusat $(h,k)$ dengan $r>0$ dan garis $y=mx+b$, substitusi menghasilkan


```math
(x-h)^2+(mx+b-k)^2=r^2.
```


Setelah diuraikan:


```math
(1+m^2)x^2+[-2h+2m(b-k)]x+h^2+(b-k)^2-r^2=0.
```


Koefisien utama positif. Diskriminan negatif berarti tidak ada titik real; nol berarti satu titik singgung; positif berarti dua x berbeda, masing-masing dengan y yang ditentukan garis. Untuk garis vertikal $x=c$ cukup selesaikan $(y-k)^2=r^2-(c-h)^2$.

Contoh $x^2+y^2=9$ dan $y=x+1$ menghasilkan $2x^2+2x-8=0$, sehingga $x=(-1\pm\sqrt{17})/2$ dan $y=(1\pm\sqrt{17})/2$ dengan tanda terkait. Lingkaran berjari-jari 2 berpusat di asal menyinggung $y=2$ di $(0,2)$; garis $y=3$ tidak memotongnya.

Untuk pusat $(1,-2)$ dan jari-jari 3, dengan garis $y=-2x+1$, tetapkan $X=x-1$ dan $Y=y+2$. Maka $Y=-2X+1$ dan $5X^2-4X-8=0$. Diskriminannya 176, sehingga $X=(2\pm2\sqrt{11})/5$. Kembali ke $x=1+X$, lalu hitung y dari garis asli.

![Kemiringan dan perpotongan lingkaran](assets/analytic-lines-circle.svg)

## 3. Parabola: kuadrat, translasinya dan orientasi

Grafik dasar $y=x^2$ mempunyai domain seluruh real, daerah hasil $y\ge0$, dan minimum $(0,0)$. Simetrinya terhadap sumbu y mengikuti $(-x)^2=x^2$.

Perhatikan bahwa $y>0$ tidak berlaku pada x nol; itulah pembatas yang diperlukan pada pernyataan R1 hlm. 292. Jika x bertambah dari -4 ke -1, kuadratnya menurun. Pada x tidak negatif, kuadratnya meningkat. Untuk x=-3,-2,-1,0,1,2,3, nilai y adalah 9,4,1,0,1,4,9.

Geser titik asal ke $(h,k)$ dengan $X=x-h$ dan $Y=y-k$. Bentuk kanonik $Y=aX^2$ dengan $a\ne0$ menjadi


```math
y=k+a(x-h)^2.
```


Titik puncaknya $(h,k)$ dan sumbu simetrinya $x=h$. Jika a positif, parabola membuka ke atas dan $y\ge k$; jika negatif, membuka ke bawah dan $y\le k$. Semakin besar $|a|$, semakin besar simpangan vertikal untuk simpangan horizontal yang tetap. Jika a nol, objeknya garis, bukan parabola.

Tukar peran x dan y untuk memperoleh parabola mendatar $x=h+a(y-k)^2$. Ia membuka ke kanan atau kiri mengikuti tanda a, dengan sumbu $y=k$. Ini tidak selalu grafik fungsi y dari x karena satu x dapat memiliki dua y.

Contoh $y=-3(x+2)^2+5$ mempunyai titik puncak $(-2,5)$ dan nilai maksimum 5, bukan minimum. Titik pada x=-3 dan x=-1 sama-sama mempunyai y=2. Contoh $x=1+2(y+3)^2$ mempunyai titik puncak $(1,-3)$, membuka ke kanan, dan untuk y=-4 atau y=-2 memberi x=3.

**Melengkapi kuadrat.** Jika $y=Ax^2+Bx+C$ dengan $A\ne0$, maka


```math
y=A\left(x+\frac{B}{2A}\right)^2+C-\frac{B^2}{4A}.
```


Titik puncak adalah $(-B/(2A),C-B^2/(4A))$. Misalnya $3y-2x^2+8x-5=0$ dapat disusun menjadi $y+1=(2/3)(x-2)^2$, sehingga titik puncaknya $(2,-1)$.

Untuk bentuk mendatar $x-2y^2+6y-4=0$, diperoleh $x=2(y-3/2)^2-1/2$ dan puncak $(-1/2,3/2)$.

Lingkaran pun dapat dikenali dengan melengkapi dua kuadrat:


```math
x^2+y^2+Dx+Ey+F=0
\iff (x+D/2)^2+(y+E/2)^2=(D^2+E^2)/4-F.
```


Jika ruas kanan positif, grafiknya lingkaran. Jika nol, satu titik; jika negatif, kosong. Contohnya $x^2+y^2+6x-4y-3=0$ memberi $(x+3)^2+(y-2)^2=16$, pusat $(-3,2)$ dan jari-jari 4. Sementara $x^2+y^2-2y+2=0$ memberi $x^2+(y-1)^2=-1$, yang mustahil secara real.

**Perpotongan parabola dan garis.** Substitusi persamaan garis ke persamaan parabola, lalu selesaikan persamaan kuadrat yang dihasilkan.

Contoh $y=(x-1)^2+1$ dan $y=2x$ memberi $x^2-4x+2=0$, sehingga $x=2\pm\sqrt2$ dan $y=4\pm2\sqrt2$. Garis $y=2x-1$ menyinggung $y=x^2$ di $(1,1)$ karena $(x-1)^2=0$. Garis $y=-1$ tidak memotong parabola dasar.

Untuk parabola mendatar, substitusi $y=mx+b$ menghasilkan persamaan kuadrat jika $m\ne0$. Jika m nol, y tetap dan x tunggal. Garis vertikal dapat memberi nol, satu, atau dua ordinat.

### Lokus fokus dan directrix (pendalaman)

Ambil $y=k+(x-h)^2/(4p)$ dengan $p\ne0$. Fokusnya $(h,k+p)$, direktriksnya garis $y=k-p$. Dengan $X=x-h$ dan $Y=y-k$, persamaan kuadrat jarak titik ke fokus dan garis adalah


```math
X^2+(Y-p)^2=(Y+p)^2\iff X^2=4pY.
```


Kedua jarak tidak negatif, sehingga persamaan kuadrat jarak ekuivalen dengan kesamaan jarak asli. Jadi parabola persis lokus tersebut, dengan $a=1/(4p)$. Jika p negatif, parabola membuka ke bawah. Untuk bentuk mendatar $X=Y^2/(4p)$, fokusnya $(h+p,k)$ dan direktriksnya $x=h-p$.

Contoh $y=2x^2$ memiliki $p=1/8$, fokus $(0,1/8)$ dan direktriks $y=-1/8$.

**Pantulan ideal.** Untuk parabola mendatar $Y^2=4pX$, $p>0$, parameter titik dapat ditulis $P=(pt^2,2pt)$. Fokus F adalah $(p,0)$.

Garis singgung di P adalah $X=pt^2+t(Y-2pt)$. Substitusi ke persamaan parabola menghasilkan $(Y-2pt)^2=0$, sehingga perpotongannya tunggal. Arah garis singgung $D=(t,1)$ dan normal $N=(1,-t)$.

Untuk sinar datang sejajar sumbu dari arah x positif, vektor arahnya $I=(-1,0)$. Rumus pemantulan terhadap garis singgung memberi


```math
I'=I-\frac{2(I\cdot N)}{N\cdot N}N
=\left(\frac{1-t^2}{1+t^2},-\frac{2t}{1+t^2}\right).
```


Vektor dari P ke fokus adalah $F-P=p(1-t^2,-2t)=p(1+t^2)I'$. Faktor ini positif; maka sinar pantul menuju fokus. Pembahasan R1 hlm. 296 menyebut fenomena fokus optis; di sini kita memperoleh pembuktian berdasarkan hukum pemantulan ideal. Asumsi arah sinar datang penting, dan model ini tidak membahas sifat gelombang atau bahan cermin.

![Parabola dan lokasi fokus](assets/analytic-parabola.svg)

## 4. Elips: mixed dilation dan persamaan kanonik

Mulailah dari lingkaran satuan $x^2+y^2=1$. Peregangan tak seragam $F_{a,b}(x,y)=(ax,by)$ dengan $a,b>0$ menghasilkan titik $(u,v)$ yang memenuhi


```math
\frac{u^2}{a^2}+\frac{v^2}{b^2}=1.
```


Sebaliknya, jika $(u,v)$ memenuhi persamaan ini, pilih $x=u/a$ dan $y=v/b$. Maka titik awal berada di lingkaran satuan dan $F_{a,b}(x,y)=(u,v)$.

Kedua arah menunjukkan kesamaan himpunan. Pada R1 hlm. 298 tercetak $y=u/b$ dalam arah balik; rumus yang benar $y=v/b$, karena $v=by$. Jika menggunakan u, titik keluarannya menjadi $(u,u)$, yang umumnya salah.

Jika a atau b nol, hasil pemetaan menjadi ruas atau titik, bukan elips nondegenerat. Jika faktor bertanda tak nol digunakan, bentuknya bergantung nilai mutlak faktor.

Translasi pusat ke $(h,k)$ memberi bentuk kanonik:


```math
\frac{(x-h)^2}{a^2}+\frac{(y-k)^2}{b^2}=1.
```


Titik ekstremnya $(h\pm a,k)$ dan $(h,k\pm b)$. Hal ini mengikuti dari persamaan dengan salah satu koordinat relatif nol serta batas $|x-h|\le a$ dan $|y-k|\le b$. Pusat elips tidak berada pada batas elips.

Jika $a=b$, bentuknya lingkaran. Bila $a>b$, sumbu mayor horizontal; jika $b>a$, vertikal. Panjang kedua sumbu penuh adalah 2a dan 2b. Penyebut adalah kuadrat panjang setengah sumbu; misalnya penyebut 25 berarti panjang setengah sumbu 5.

Bentuk parametrik yang mencakup semua titik elips adalah


```math
x=h+a\cos\theta,\qquad y=k+b\sin\theta.
```


Untuk arah balik, bagi koordinat relatif dengan a dan b, lalu gunakan fakta setiap titik lingkaran satuan mempunyai arah sudut.

Contoh $9(x+2)^2+4(y-1)^2=36$ menjadi $(x+2)^2/4+(y-1)^2/9=1$. Pusatnya $(-2,1)$, setengah sumbunya 2 dan 3, serta titik ekstremnya $(-4,1),(0,1),(-2,-2),(-2,4)$. Sumbu mayor vertikal.

Contoh $16x^2+25(y+1)^2=1$ mempunyai $a=1/4$ dan $b=1/5$, pusat $(0,-1)$, dengan panjang sumbu penuh $1/2$ dan $2/5$.

Untuk persamaan umum $Ax^2+By^2+Dx+Ey+F=0$ dengan A,B positif, lengkapi dua kuadrat. Jika ruas kanan K positif, penyebutnya $K/A$ dan $K/B$. Jika K nol, satu titik; jika negatif, kosong. Koefisien kuadrat berlawanan tanda menuju hiperbola atau pasangan garis.

**Perpotongan dengan garis.** Untuk $y=mx+d$, gunakan $X=x-h$, $Y=mX+e$ dengan $e=mh+d-k$. Substitusi menghasilkan


```math
\left(\frac1{a^2}+\frac{m^2}{b^2}\right)X^2+\frac{2me}{b^2}X+\frac{e^2}{b^2}-1=0.
```


Gunakan diskriminan, kembalikan x melalui $x=h+X$, lalu hitung y. Untuk garis vertikal $x=c$, selesaikan kuadrat ordinat relatif dari persamaan elips.

Contoh $x^2/9+y^2/4=1$ dan $y=x$ memberi $x^2=36/13$, sehingga $x=y=\pm6/\sqrt{13}$ dengan tanda yang sama. Garis $x=3$ menyinggung, garis $x=4$ tidak berpotongan.

**Sifat fokus (pengembangan).** Jika $a>b$, definisikan $c=\sqrt{a^2-b^2}$ dan $F_\pm=(\pm c,0)$. Untuk $P=(a\cos\theta,b\sin\theta)$:


```math
\begin{aligned}
d(P,F_+)^2&=(a\cos\theta-c)^2+b^2\sin^2\theta\\
&=a^2-2ac\cos\theta+c^2\cos^2\theta\\
&=(a-c\cos\theta)^2.
\end{aligned}
```


Karena $a>c$, jaraknya $a-c\cos\theta$. Jarak ke fokus lain adalah $a+c\cos\theta$, sehingga jumlah kedua jarak 2a.

Sebaliknya, jika $d_++d_-=2a$, selisih kuadrat kedua jarak adalah $4cx$. Jadi $d_--d_+=2cx/a$ dan $d_+=a-cx/a$. Kuadratkan bentuk yang terakhir dan samakan dengan $(x-c)^2+y^2$:


```math
(x-c)^2+y^2=(a-cx/a)^2.
```


Batalkan suku $-2cx$ pada kedua ruas. Diperoleh $y^2=(a^2-c^2)(1-x^2/a^2)=b^2(1-x^2/a^2)$. Ini tepat persamaan elips. Tidak ada masalah tanda karena kedua jarak telah diketahui tidak negatif. Jika c nol, kedua fokus berimpit dan grafik lingkaran.

Untuk pusat atau orientasi sumbu berbeda, terapkan translasi atau rotasi yang sesuai.

![Elips dari dilatasi tak seragam](assets/analytic-ellipse.svg)

## 5. Hiperbola rectangular: reciprocal, domain dan asimtot

Jika $xy=c$ dengan $c\ne0$, maka x dan y tidak nol. Persamaan ekuivalen dengan $y=c/x$ pada domain $x\ne0$.

Bila c positif, x dan y bertanda sama; cabangnya berada di kuadran I dan III. Bila c negatif, tandanya berlawanan; cabang di II dan IV. Karena $f(-x)=-f(x)$, grafik simetris terhadap titik asal. Menukar x dengan y mempertahankan persamaan, sehingga juga simetris terhadap $y=x$ dan $y=-x$.

Jika c nol, persamaan $xy=0$ menyatakan gabungan kedua sumbu, bukan hiperbola nondegenerat. Menulis $y=0/x$ saja akan menghilangkan sumbu vertikal.

Untuk c positif, grafik menurun pada masing-masing cabang. Pada sisi negatif juga demikian: $-4<-2$ tetapi $-1/4>-1/2$. Untuk c negatif, masing-masing cabang meningkat.

Ketika x mendekati nol dari kanan atau kiri, besar nilai $c/x$ tumbuh tak terbatas. Ketika $|x|$ menuju tak hingga, $|c|/|x|$ mendekati nol. Jadi asimtot vertikal adalah $x=0$, dan asimtot horizontal $y=0$. Kedua sumbu tidak pernah dicapai untuk c tak nol.

Translasi pusat ke $(h,k)$ menghasilkan


```math
(x-h)(y-k)=c,\qquad y=k+\frac{c}{x-h},\qquad x\ne h.
```


Asimtotnya $x=h$ dan $y=k$. Pusat adalah perpotongan kedua asimtot, bukan titik kurva.

Contoh $c=-6,h=2,k=-1$. Untuk koordinat relatif $X=-3,-2,-1,1,2,3$, nilai $Y=c/X$ berturut-turut 2,3,6,-6,-3,-2. Tambahkan pusat untuk memperoleh titik asli. Cabangnya berada di kuadran relatif II dan IV.

**Bentuk persamaan bilinear.** Jika $axy+bx+dy+e=0$ dengan $a\ne0$, bagi dengan a dan lengkapi hasil kali:


```math
(x+d/a)(y+b/a)=\frac{bd}{a^2}-\frac ea.
```


Maka $h=-d/a,k=-b/a$ dan $c=bd/a^2-e/a$. Misalnya $2xy-6x+4y-10=0$ menjadi $(x+2)(y-3)=-1$. Pusat $(-2,3)$, asimtot $x=-2,y=3$, dan c negatif. Jika c nol, bentuk ini menjadi pasangan garis.

**Bentuk rasional.** Untuk $y=(ax+b)/(cx+d)$ dengan $c\ne0$, lakukan pembagian aljabar:


```math
y=\frac ac+\frac{bc-ad}{c^2}\frac1{x+d/c}.
```


Jika digabungkan kembali ke penyebut bersama, pembilangnya tepat $ax+b$. Pusatnya $h=-d/c,k=a/c$ dan konstanta hasil kali $C=(bc-ad)/c^2$.

Bila C nol, grafik garis konstan dengan lubang di $x=h$, sebab domain asli tetap melarang nilai itu. Bila C tak nol, bentuknya hiperbola siku-siku. Contoh $(3x+7)/(x-2)=3+13/(x-2)$ dan $(-2x+1)/(x+4)=-2+9/(x+4)$.

Jika c nol tetapi d tak nol, bentuk rasional menjadi garis. Jika c dan d nol, tidak terdefinisi untuk semua masukan.

**Perpotongan dengan garis.** Untuk $y=mx+b$, tetapkan $X=x-h$, $e=mh+b-k$. Substitusi ke hiperbola memberi $mX^2+eX-c=0$. Jika m tak nol, diskriminannya $e^2+4mc$. Karena c tak nol, X=0 bukan akar.

Jika m nol dan e tak nol, terdapat tepat satu X. Jika keduanya nol, garis adalah asimtot horizontal dan tidak memotong. Garis vertikal $x=r$ memotong di satu titik jika $r\ne h$, tidak memotong jika $r=h$.

Contoh $(x-1)(y+2)=3$ dengan $y=x+1$ menghasilkan $X^2+4X-3=0$. Maka $X=-2\pm\sqrt7$, $x=-1\pm\sqrt7$, dan $y=\pm\sqrt7$ dengan tanda terkait. Untuk $y=1/x$, garis $y=-x$ tidak berpotongan karena $x^2=-1$. Garis $y=-x+2$ menyinggung di $(1,1)$.

**Contoh besaran fisika hipotetis.** Pada model R1 hlm. 303, besar suatu besaran dianggap berbanding terbalik dengan jarak. Untuk koordinat x di kedua sisi titik asal, jarak adalah $|x|$, sehingga besar besaran adalah $k/|x|$ untuk k positif, bukan bilangan negatif. Komponen bertanda yang menyatakan arah dapat dimodelkan $k/x$ untuk arah radial menjauhi titik asal. Ini pembeda penting antara besar besaran dan komponen bertanda, bukan klaim bahwa semua besaran fisika mengikuti hukum invers jarak.

![Hiperbola hasil kali tetap dan asimtot](assets/analytic-reciprocal.svg)

## 6. Rotasi hiperbola, selisih kuadrat, dan dilatasi

Ambil hiperbola $xy=c$ dengan $c\ne0$. Rotasi sebesar $\pi/4$ berlawanan arah jarum jam terhadap titik asal memberi


```math
u=\frac{x-y}{\sqrt2},\qquad v=\frac{x+y}{\sqrt2}.
```


Kurangkan kuadrat kedua koordinat:


```math
v^2-u^2=\frac{(x+y)^2-(x-y)^2}{2}=2xy=2c.
```


Ini membuktikan setiap titik hasil rotasi memenuhi $v^2-u^2=2c$. Untuk membuktikan arah balik, gunakan invers rotasi:


```math
x=\frac{u+v}{\sqrt2},\qquad y=\frac{v-u}{\sqrt2}.
```


Jika $v^2-u^2=2c$, maka $xy=(v^2-u^2)/2=c$. Substitusi balik dalam rotasi awal memberi $(u,v)$. Jadi himpunan hasil rotasi tepat sama dengan kurva persamaan selisih kuadrat tersebut.

Untuk rotasi $-\pi/4$, diperoleh $u=(x+y)/\sqrt2$ dan $v=(-x+y)/\sqrt2$, sehingga $u^2-v^2=2c$. Rotasi $3\pi/4$ memberi bentuk yang sama karena berbeda $\pi$ dari $-\pi/4$ dan hiperbola simetris terhadap titik asal. Rotasi $-3\pi/4$ memberi $v^2-u^2=2c$, sama dengan $\pi/4$.

Bila c positif, rotasi $\pi/4$ memberi cabang vertikal $v=\pm\sqrt{u^2+2c}$ dengan titik puncak $(0,\pm\sqrt{2c})$. Tidak ada perpotongan sumbu u. Bila c negatif, tulis $u^2-v^2=-2c>0$; cabang horizontal dengan titik puncak $(\pm\sqrt{-2c},0)$.

Asimtot yang telah dirotasikan adalah $u=v$ dan $u=-v$. Ini karena sumbu koordinat awal berubah menjadi kedua garis tersebut. Jarak pendekatan juga dapat dihitung, untuk $K>0$:


```math
\left|\sqrt{u^2+K}-|u|\right|=\frac{K}{\sqrt{u^2+K}+|u|}\longrightarrow0
```


ketika $|u|$ menuju tak hingga.

Contoh $xy=7$ berotasi $\pi/4$ menjadi $v^2-u^2=14$ dengan puncak vertikal. Untuk $xy=-5$ hasilnya $u^2-v^2=10$ dengan puncak horizontal. Jika yang terakhir diputar $-\pi/4$, hasilnya $v^2-u^2=10$ dengan puncak vertikal. Untuk c nol, rotasi menghasilkan pasangan garis $u=\pm v$, bukan hiperbola.

**Dilatasi seragam.** Dari $xy=1$, kalikan kedua koordinat dengan r positif. Hasil kali koordinat baru adalah $r^2$; sebaliknya bagi dahulu dengan r. Jadi $xy=c>0$ merupakan dilatasi dengan faktor $\sqrt c$. Untuk c negatif, mulai dari $xy=-1$ lalu gunakan $\sqrt{|c|}$, atau refleksikan salah satu sumbu terlebih dahulu.

Rotasi dan dilatasi terhadap titik asal yang sama saling komutatif:


```math
R_\theta(rP)=rR_\theta(P).
```


Hal ini dapat dibuktikan dengan memfaktorkan r pada setiap komponen matriks. Secara geometris dilatasi mengubah panjang radial, rotasi mengubah arah; apabila pusatnya berbeda, keduanya tidak selalu komutatif.

Oleh sebab itu dilatasi faktor r dari $xy=1$ lalu rotasi $\pi/4$ memberi $v^2-u^2=2r^2$. Untuk memperoleh $v^2-u^2=18$, pilih r=3 dan persamaan awal setelah dilatasi $xy=9$. Faktor dua tidak boleh hilang.

**Bentuk umum searah sumbu.** Hiperbola horizontal dengan pusat $(h,k)$ mempunyai persamaan


```math
\frac{(u-h)^2}{a^2}-\frac{(v-k)^2}{b^2}=1,\qquad a,b>0.
```


Untuk bentuk vertikal, tukar peran dua koordinat. Bentuk ini dapat diperoleh dari dilatasi tak seragam kurva selisih kuadrat. Asimtot bentuk horizontal adalah $v-k=\pm(b/a)(u-h)$. Puncaknya $(h\pm a,k)$ dan tidak memotong sumbu vertikal relatif melalui pusat.

**Sifat fokus (pengembangan).** Tetapkan $c=\sqrt{a^2+b^2}$ dan fokus relatif $(\pm c,0)$. Pada cabang kanan dengan $X\ge a$, gunakan


```math
Y^2=b^2(X^2/a^2-1).
```


Substitusi ke kuadrat jarak memberi


```math
d((X,Y),(c,0))^2=(cX/a-a)^2,\qquad
d((X,Y),(-c,0))^2=(cX/a+a)^2.
```


Karena $cX/a\ge c>a$, kedua bentuk di dalam kuadrat positif. Selisih jarak adalah 2a. Cabang kiri menukar fokus, sehingga nilai mutlak selisih jarak selalu 2a.

Sebaliknya, jika $d_--d_+=2a$, selisih kuadrat kedua jarak adalah $4cX$. Maka $(d_-+d_+)\cdot2a=4cX$ dan $d_+=cX/a-a$.

Samakan $(X-c)^2+Y^2=(cX/a-a)^2$, lalu batalkan suku $-2cX$. Hasilnya $Y^2=b^2(X^2/a^2-1)$, tepat persamaan hiperbola. Syarat jarak tidak negatif dan persamaan memastikan $X\ge a$. Cabang lain diperoleh dengan menukar fokus dan tanda X. Jangan menyamakan c sebagai jarak fokus dengan konstanta hasil kali xy; keduanya parameter berbeda.

![Hiperbola setelah rotasi](assets/analytic-rotated-hyperbola.svg)

## 7. Unified classification and proof strategy

Setelah melengkapi kuadrat dalam persamaan tanpa suku silang xy, kita dapat mengenali beberapa bentuk dasar:

- Satu variabel berpangkat dua dan variabel lain linear, keduanya dengan koefisien tak nol: parabola.
- Dua koefisien kuadrat bertanda sama, sama besar setelah normalisasi, dan ruas kanan positif: lingkaran.
- Dua koefisien kuadrat bertanda sama yang berbeda ukuran, dengan ruas kanan positif: elips.
- Koefisien kuadrat berlawanan tanda dan konstanta tidak nol: hiperbola.
- Ruas kanan nol dengan kedua tanda sama menghasilkan satu titik; tanda berlawanan menghasilkan dua garis berpotongan.
- Jika hanya ada suku linear, grafik garis, atau seluruh bidang/kosong bila semua koefisien variabel nol.

Untuk suku silang xy disertai suku linear, lengkapi bentuk hasil kali agar terlihat hiperbola siku-siku atau pasangan garis. Persamaan yang mengandung xy sekaligus kuadrat x dan y dapat memerlukan rotasi untuk menghilangkan suku silang; teknik vektor eigen akan dijelaskan pada Aljabar Linear. Jadi tidak semua bentuk umum dapat diselesaikan dengan melengkapi kuadrat secara terpisah.

Langkah kerja untuk sketsa grafik:

1) Periksa domain dan larangan pembagian nol.
2) Susun ke bentuk kanonik menggunakan transformasi yang ekuivalen dan dapat dibalik.
3) Catat pusat, titik puncak, asimtot, atau titik ekstrem sesuai jenis kurva.
4) Tentukan simetri dan bentuk cabangnya.
5) Cari beberapa titik contoh.
6) Jika diminta perpotongan, selesaikan persamaan aljabar dan periksa solusi pada persamaan asli.
7) Kenali kasus degenerat dan jumlah solusi real.

Pembahasan koordinat ini tidak memerlukan seluruh teori optika, mekanika orbit, atau irisan kerucut. R1 memperkenalkan bentuk grafik sebelum kalkulus. Hubungan formal dengan irisan kerucut dan klasifikasi umum merupakan pengembangan berikutnya.

## 8. Latihan bertingkat

1. Sketsakan $y=-3x+(-8)$; kemiringan, intersep.

2. Sketsakan $y=-2x+(-7)$; kemiringan, intersep.

3. Sketsakan $y=-1x+(-6)$; kemiringan, intersep.

4. Sketsakan $y=0x+(-5)$; kemiringan, intersep.

5. Sketsakan $y=1x+(-4)$; kemiringan, intersep.

6. Sketsakan $y=2x+(-3)$; kemiringan, intersep.

7. Sketsakan $y=3x+(-2)$; kemiringan, intersep.

8. Sketsakan $y=-3x+(-1)$; kemiringan, intersep.

9. Sketsakan $y=-2x+(0)$; kemiringan, intersep.

10. Sketsakan $y=-1x+(1)$; kemiringan, intersep.

11. Sketsakan $y=0x+(2)$; kemiringan, intersep.

12. Sketsakan $y=1x+(3)$; kemiringan, intersep.

13. Sketsakan $y=2x+(4)$; kemiringan, intersep.

14. Sketsakan $y=3x+(5)$; kemiringan, intersep.

15. Sketsakan $y=-3x+(6)$; kemiringan, intersep.

16. Sketsakan $y=-2x+(7)$; kemiringan, intersep.

17. Garis melalui $(-8, -3)$ dan $(-10, -2)$, cari kemiringan dan persamaan.

18. Garis melalui $(-7, -2)$ dan $(-8, 0)$, cari kemiringan dan persamaan.

19. Garis melalui $(-6, -1)$ dan $(-6, 2)$, cari kemiringan dan persamaan.

20. Garis melalui $(-5, 0)$ dan $(-4, 1)$, cari kemiringan dan persamaan.

21. Garis melalui $(-4, 1)$ dan $(-2, 3)$, cari kemiringan dan persamaan.

22. Garis melalui $(-3, 2)$ dan $(-5, 5)$, cari kemiringan dan persamaan.

23. Garis melalui $(-2, -3)$ dan $(-3, -2)$, cari kemiringan dan persamaan.

24. Garis melalui $(-1, -2)$ dan $(-1, 0)$, cari kemiringan dan persamaan.

25. Garis melalui $(0, -1)$ dan $(1, 2)$, cari kemiringan dan persamaan.

26. Garis melalui $(1, 0)$ dan $(3, 1)$, cari kemiringan dan persamaan.

27. Garis melalui $(2, 1)$ dan $(0, 3)$, cari kemiringan dan persamaan.

28. Garis melalui $(3, 2)$ dan $(2, 5)$, cari kemiringan dan persamaan.

29. Garis melalui $(4, -3)$ dan $(4, -2)$, cari kemiringan dan persamaan.

30. Garis melalui $(5, -2)$ dan $(6, 0)$, cari kemiringan dan persamaan.

31. Garis melalui $(6, -1)$ dan $(8, 2)$, cari kemiringan dan persamaan.

32. Garis melalui $(7, 0)$ dan $(5, 1)$, cari kemiringan dan persamaan.

33. Interseksi $y=-2x+(-4), y=0x+(3)$.

34. Interseksi $y=-1x+(-3), y=1x+(2)$.

35. Interseksi $y=0x+(-2), y=2x+(1)$.

36. Interseksi $y=1x+(-1), y=3x+(0)$.

37. Interseksi $y=2x+(0), y=-3x+(-1)$.

38. Interseksi $y=-2x+(1), y=-2x+(-2)$.

39. Interseksi $y=-1x+(2), y=-1x+(-3)$.

40. Interseksi $y=0x+(3), y=0x+(3)$.

41. Interseksi $y=1x+(4), y=1x+(2)$.

42. Interseksi $y=2x+(5), y=2x+(1)$.

43. Interseksi $y=-2x+(6), y=3x+(0)$.

44. Interseksi $y=-1x+(7), y=-3x+(-1)$.

45. Potong $1x+(2)y=-3$ dan $3x+(-1)y=4$.

46. Potong $2x+(1)y=-2$ dan $4x+(0)y=3$.

47. Potong $3x+(0)y=-1$ dan $1x+(1)y=2$.

48. Potong $4x+(-1)y=0$ dan $2x+(2)y=1$.

49. Potong $1x+(-2)y=1$ dan $3x+(-1)y=0$.

50. Potong $2x+(2)y=2$ dan $4x+(0)y=-1$.

51. Potong $3x+(1)y=3$ dan $1x+(1)y=-2$.

52. Potong $4x+(0)y=-3$ dan $2x+(2)y=-3$.

53. Potong $1x+(-1)y=-2$ dan $3x+(-1)y=4$.

54. Potong $2x+(-2)y=-1$ dan $4x+(0)y=3$.

55. Potong $3x+(2)y=0$ dan $1x+(1)y=2$.

56. Potong $4x+(1)y=1$ dan $2x+(2)y=1$.

57. Garis kemiringan $-2$ melalui $(-3, -2)$.

58. Garis kemiringan $-1$ melalui $(-2, -1)$.

59. Garis kemiringan 0 melalui $(-1, 0)$.

60. Garis kemiringan 1 melalui $(0, 1)$.

61. Garis kemiringan 2 melalui $(1, -2)$.

62. Garis kemiringan $-2$ melalui $(2, -1)$.

63. Garis kemiringan $-1$ melalui $(3, 0)$.

64. Garis kemiringan 0 melalui $(4, 1)$.

65. Sketsakan $x=-3$ dan $y=-3$; kemiringan dan intersep.

66. Sketsakan $x=-2$ dan $y=-2$; kemiringan dan intersep.

67. Sketsakan $x=-1$ dan $y=-1$; kemiringan dan intersep.

68. Sketsakan $x=0$ dan $y=0$; kemiringan dan intersep.

69. Sketsakan $x=1$ dan $y=1$; kemiringan dan intersep.

70. Sketsakan $x=2$ dan $y=2$; kemiringan dan intersep.

71. Kemiringan melalui $(\sqrt{2},1),(\sqrt{2},-3)$.

72. Kemiringan melalui $(-\sqrt{3},-2),(\sqrt{3},4)$.

73. Garis melalui $(\pi ,3),(\sqrt{2},-2)$.

74. Garis melalui $(-1,\sqrt{2}),(2,-\sqrt{2})$.

75. Kemiringan $-1/3$ melalui $(\sqrt{5},-2)$.

76. Kemiringan melalui $(2,-5),(\sqrt{7},-5)$.

77. Sketsakan kelompok $y=(3/2)x+b$ untuk $b\in {-4,-1,0,2,5}$.

78. Kemiringan dari $(\pi ,-2)+t(\sqrt{3},1)$?

79. Kemiringan dari $(\sqrt{2},3)+t(0,-5)$?

80. Buktikan kemiringan memang bukan depend order titik.

81. Mengapa bentuk persamaan titik-kemiringan bukan hasil bagi pada titik acuan?

82. Garis $y=-2x+(-3)$ dengan pusat lingkaran $(-2, -2),r=1$, titik perpotongan.

83. Garis $y=-1x+(-2)$ dengan pusat lingkaran $(-1, -1),r=2$, titik perpotongan.

84. Garis $y=0x+(-1)$ dengan pusat lingkaran $(0, 0),r=3$, titik perpotongan.

85. Garis $y=1x+(0)$ dengan pusat lingkaran $(1, 1),r=4$, titik perpotongan.

86. Garis $y=2x+(1)$ dengan pusat lingkaran $(-2, 2),r=1$, titik perpotongan.

87. Garis $y=-2x+(2)$ dengan pusat lingkaran $(-1, -2),r=2$, titik perpotongan.

88. Garis $y=-1x+(3)$ dengan pusat lingkaran $(0, -1),r=3$, titik perpotongan.

89. Garis $y=0x+(-3)$ dengan pusat lingkaran $(1, 0),r=4$, titik perpotongan.

90. Garis $y=1x+(-2)$ dengan pusat lingkaran $(-2, 1),r=1$, titik perpotongan.

91. Garis $y=2x+(-1)$ dengan pusat lingkaran $(-1, 2),r=2$, titik perpotongan.

92. Garis $y=-2x+(0)$ dengan pusat lingkaran $(0, -2),r=3$, titik perpotongan.

93. Garis $y=-1x+(1)$ dengan pusat lingkaran $(1, -1),r=4$, titik perpotongan.

94. Vertical $x=-4$ memotong pusat lingkaran $(-2, -4),r=1$.

95. Vertical $x=-2$ memotong pusat lingkaran $(-1, -3),r=2$.

96. Vertical $x=0$ memotong pusat lingkaran $(0, -2),r=3$.

97. Vertical $x=2$ memotong pusat lingkaran $(1, -1),r=4$.

98. Vertical $x=4$ memotong pusat lingkaran $(2, 0),r=1$.

99. Vertical $x=-4$ memotong pusat lingkaran $(-2, 1),r=2$.

100. Vertical $x=-2$ memotong pusat lingkaran $(-1, 2),r=3$.

101. Vertical $x=0$ memotong pusat lingkaran $(0, 3),r=4$.

102. Lengkapi kuadrat $y=1x^2+(12)x+(34)$.

103. Lengkapi kuadrat $y=-2x^2+(-20)x+(-51)$.

104. Lengkapi kuadrat $y=3x^2+(24)x+(48)$.

105. Lengkapi kuadrat $y=-4x^2+(-24)x+(-35)$.

106. Lengkapi kuadrat $y=1x^2+(4)x+(6)$.

107. Lengkapi kuadrat $y=-2x^2+(-4)x+(-4)$.

108. Lengkapi kuadrat $y=3x^2+(0)x+(-1)$.

109. Lengkapi kuadrat $y=-4x^2+(8)x+(-4)$.

110. Lengkapi kuadrat $y=1x^2+(-4)x+(5)$.

111. Lengkapi kuadrat $y=-2x^2+(12)x+(-16)$.

112. Lengkapi kuadrat $y=3x^2+(-24)x+(46)$.

113. Lengkapi kuadrat $y=-4x^2+(40)x+(-101)$.

114. Lengkapi kuadrat $y=1x^2+(-12)x+(36)$.

115. Lengkapi kuadrat $y=-2x^2+(28)x+(-97)$.

116. Lengkapi kuadrat $x=1y^2+(4)y+(-1)$.

117. Lengkapi kuadrat $x=-2y^2+(-4)y+(-6)$.

118. Lengkapi kuadrat $x=3y^2+(0)y+(-3)$.

119. Lengkapi kuadrat $x=-1y^2+(2)y+(-3)$.

120. Lengkapi kuadrat $x=2y^2+(8)y+(7)$.

121. Lengkapi kuadrat $x=-3y^2+(-6)y+(-3)$.

122. Lengkapi kuadrat $x=1y^2+(0)y+(1)$.

123. Lengkapi kuadrat $x=-2y^2+(4)y+(0)$.

124. Lengkapi kuadrat $x=3y^2+(12)y+(15)$.

125. Lengkapi kuadrat $x=-1y^2+(-2)y+(3)$.

126. Lengkapi kuadrat $x^2+y^2+(4)x+(8)y+(21)=0$; klasifikasikan.

127. Lengkapi kuadrat $x^2+y^2+(2)x+(6)y+(10)=0$; klasifikasikan.

128. Lengkapi kuadrat $x^2+y^2+(0)x+(4)y+(3)=0$; klasifikasikan.

129. Lengkapi kuadrat $x^2+y^2+(-2)x+(2)y+(0)=0$; klasifikasikan.

130. Lengkapi kuadrat $x^2+y^2+(-4)x+(0)y+(1)=0$; klasifikasikan.

131. Lengkapi kuadrat $x^2+y^2+(4)x+(-2)y+(1)=0$; klasifikasikan.

132. Lengkapi kuadrat $x^2+y^2+(2)x+(-4)y+(6)=0$; klasifikasikan.

133. Lengkapi kuadrat $x^2+y^2+(0)x+(-6)y+(9)=0$; klasifikasikan.

134. Lengkapi kuadrat $x^2+y^2+(-2)x+(-8)y+(16)=0$; klasifikasikan.

135. Lengkapi kuadrat $x^2+y^2+(-4)x+(-10)y+(27)=0$; klasifikasikan.

136. Parabola $y=1(x-(-2))^2+(-2)$, garis $y=-2x+(-5)$; perpotongan.

137. Parabola $y=-2(x-(-1))^2+(-1)$, garis $y=-1x+(-4)$; perpotongan.

138. Parabola $y=3(x-(0))^2+(0)$, garis $y=0x+(-3)$; perpotongan.

139. Parabola $y=-4(x-(1))^2+(1)$, garis $y=1x+(-2)$; perpotongan.

140. Parabola $y=1(x-(-2))^2+(2)$, garis $y=2x+(-1)$; perpotongan.

141. Parabola $y=-2(x-(-1))^2+(-2)$, garis $y=-2x+(0)$; perpotongan.

142. Parabola $y=3(x-(0))^2+(-1)$, garis $y=-1x+(1)$; perpotongan.

143. Parabola $y=-4(x-(1))^2+(0)$, garis $y=0x+(2)$; perpotongan.

144. Parabola $y=1(x-(-2))^2+(1)$, garis $y=1x+(3)$; perpotongan.

145. Parabola $y=-2(x-(-1))^2+(2)$, garis $y=2x+(4)$; perpotongan.

146. Parabola $y=3(x-(0))^2+(-2)$, garis $y=-2x+(5)$; perpotongan.

147. Parabola $y=-4(x-(1))^2+(-1)$, garis $y=-1x+(6)$; perpotongan.

148. Elips $(x-(-1))^2/1+(y-(-2))^2/1=1$; pusat, titik ekstrem dan potong $y=-1x+(-3)$.

149. Elips $4(x-(0))^2+4(y-(-1))^2=16$; pusat, titik ekstrem dan potong $y=0x+(-2)$.

150. Elips $(x-(1))^2/9+(y-(0))^2/9=1$; pusat, titik ekstrem dan potong $y=1x+(-1)$.

151. Elips $16(x-(2))^2+16(y-(1))^2=256$; pusat, titik ekstrem dan potong $y=-1x+(0)$.

152. Elips $(x-(-1))^2/1+(y-(2))^2/25=1$; pusat, titik ekstrem dan potong $y=0x+(1)$.

153. Elips $1(x-(0))^2+4(y-(-2))^2=4$; pusat, titik ekstrem dan potong $y=1x+(2)$.

154. Elips $(x-(1))^2/9+(y-(-1))^2/4=1$; pusat, titik ekstrem dan potong $y=-1x+(3)$.

155. Elips $9(x-(2))^2+16(y-(0))^2=144$; pusat, titik ekstrem dan potong $y=0x+(-3)$.

156. Elips $(x-(-1))^2/1+(y-(1))^2/16=1$; pusat, titik ekstrem dan potong $y=1x+(-2)$.

157. Elips $25(x-(0))^2+4(y-(2))^2=100$; pusat, titik ekstrem dan potong $y=-1x+(-1)$.

158. Elips $(x-(1))^2/9+(y-(-2))^2/1=1$; pusat, titik ekstrem dan potong $y=0x+(0)$.

159. Elips $4(x-(2))^2+16(y-(-1))^2=64$; pusat, titik ekstrem dan potong $y=1x+(1)$.

160. Grafik $1x^2+4y^2=1$.

161. Grafik $4x^2+9y^2=1$.

162. Grafik $9x^2+16y^2=1$.

163. Grafik $16x^2+4y^2=1$.

164. Grafik $25x^2+9y^2=1$.

165. Grafik $36x^2+16y^2=1$.

166. Sketsakan $(x-(-3))(y-(-2))=1$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

167. Sketsakan $y=-1+(-2)/(x-(-2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

168. Sketsakan $xy+(0)x+(1)y+(-3)=0$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

169. Sketsakan $y=(1x+(-4))/(x-(0))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

170. Sketsakan $(x-(1))(y-(2))=5$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

171. Sketsakan $y=-2+(-6)/(x-(2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

172. Sketsakan $xy+(1)x+(3)y+(-4)=0$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

173. Sketsakan $y=(0x+(-1))/(x-(-2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

174. Sketsakan $(x-(-1))(y-(1))=2$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

175. Sketsakan $y=2+(-3)/(x-(0))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

176. Sketsakan $xy+(2)x+(-1)y+(-6)=0$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

177. Sketsakan $y=(-1x+(-3))/(x-(2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

178. Sketsakan $(x-(-3))(y-(0))=6$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

179. Sketsakan $y=1+(-7)/(x-(-2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

180. Sketsakan $xy+(-2)x+(1)y+(-3)=0$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

181. Sketsakan $y=(-2x+(-2))/(x-(0))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

182. Sketsakan $(x-(1))(y-(-1))=3$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

183. Sketsakan $y=0+(-4)/(x-(2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

184. Sketsakan $xy+(-1)x+(3)y+(-8)=0$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

185. Sketsakan $y=(2x+(-2))/(x-(-2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

186. Sketsakan $(x-(-1))(y-(-2))=7$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

187. Sketsakan $y=-1+(-1)/(x-(0))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

188. Sketsakan $xy+(0)x+(-1)y+(-2)=0$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

189. Sketsakan $y=(1x+(-5))/(x-(2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

190. Sketsakan $(x-(-3))(y-(2))=4$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

191. Sketsakan $y=-2+(-5)/(x-(-2))$; tentukan pusat, asimtot, cabang, dan domain; cari perpotongan dengan $y=x-3$.

192. Ubah $y=(-4x+(-2))/(1x+(-2))$ ke kanonik.

193. Ubah $y=(-3x+(-1))/(2x+(-1))$ ke kanonik.

194. Ubah $y=(-2x+(0))/(3x+(0))$ ke kanonik.

195. Ubah $y=(-1x+(1))/(1x+(1))$ ke kanonik.

196. Ubah $y=(0x+(2))/(2x+(-2))$ ke kanonik.

197. Ubah $y=(1x+(-2))/(3x+(-1))$ ke kanonik.

198. Ubah $y=(2x+(-1))/(1x+(0))$ ke kanonik.

199. Ubah $y=(3x+(0))/(2x+(1))$ ke kanonik.

200. Rotasikan $xy=2$ dengan $\pi /4$. Persamaan dan titik puncak.

201. Rotasikan $xy=-3$ dengan $-\pi /4$. Persamaan dan titik puncak.

202. Rotasikan $xy=4$ dengan $3\cdot \pi /4$. Persamaan dan titik puncak.

203. Rotasikan $xy=-5$ dengan $-3\cdot \pi /4$. Persamaan dan titik puncak.

204. Rotasikan $xy=6$ dengan $\pi /4$. Persamaan dan titik puncak.

205. Rotasikan $xy=-7$ dengan $-\pi /4$. Persamaan dan titik puncak.

206. Rotasikan $xy=8$ dengan $3\cdot \pi /4$. Persamaan dan titik puncak.

207. Rotasikan $xy=-9$ dengan $-3\cdot \pi /4$. Persamaan dan titik puncak.

208. Rotasikan $xy=10$ dengan $\pi /4$. Persamaan dan titik puncak.

209. Rotasikan $xy=-11$ dengan $-\pi /4$. Persamaan dan titik puncak.

210. Rotasikan $xy=12$ dengan $3\cdot \pi /4$. Persamaan dan titik puncak.

211. Rotasikan $xy=-13$ dengan $-3\cdot \pi /4$. Persamaan dan titik puncak.

212. Untuk grafik persamaan $F(x,y)=c$, bagaimana membuktikan kedua inklusi himpunan?

213. Apakah garis vertikal grafik fungsi $y(x)$?

214. $x^2$ positif untuk semua x?

215. Parabola $a=0$ dalam $y=k+a(x-h)^2$?

216. Definisi fokus/direktriks persamaan $y=x^2/(4p)$ dari jarak?

217. Parabola $x=2(y-1)^2-3$, fokus dan direktriks.

218. Buktikan parabola cermin horizontal mengarah sejajar sinar datang menuju fokus ideal.

219. Buktikan citra peregangan tak seragam lingkaran exactly elips.

220. Mengapa $y=u/b$ arah balik sumber tidak tepat?

221. Elips $a=2,b=5$; sumbu mayor?

222. Jika $a=b=4$ pusat $(3,1)$, elips type?

223. Jika dilatasi tak seragam $b=0$, apakah elips?

224. Fokus property horizontal elips $a=5,b=3$.

225. $xy=0$ grafik?

226. Rational $(2x-6)/(x-3)$ grafik dan titik yang dikeluarkan?

227. Bukti $|c/x|\to 0$ saat $|x|\to \infty$.

228. Physical besar nilai kebalikan jarak pada kedua sisi dari titik asal?

229. Turunkan rotated hiperbola dengan invers bukti.

230. Dilatasi factor ke putaran $xy=1$ into $xy=12$?

231. Apakah rotasi dan dilatasi komutatif?

232. Horizontal hiperbola $x^2/4-y^2/9=1$ titik puncak dan asimtot.

233. Horizontal hiperbola $x^2/9-y^2/16=1$ titik fokus dan jarak selisih.

234. Persamaan $x^2-y^2=0$ berarti?

235. Persamaan $2x^2+3y^2=0$ berarti?

236. Persamaan $x^2+y^2=-3$ grafik?

237. Grafik dari garis dan lingkaran metode perpotongan eksak?


## 9. Pembahasan latihan

1. Kemiringan $-3$; titik potong sumbu $y (0,-8)$; titik potong sumbu $x (-8/3,0)$.

2. Kemiringan $-2$; titik potong sumbu $y (0,-7)$; titik potong sumbu $x (-7/2,0)$.

3. Kemiringan $-1$; titik potong sumbu $y (0,-6)$; titik potong sumbu $x (-6,0)$.

4. Kemiringan 0; titik potong sumbu $y (0,-5)$; titik potong sumbu x tidak ada.

5. Kemiringan 1; titik potong sumbu $y (0,-4)$; titik potong sumbu $x (4,0)$.

6. Kemiringan 2; titik potong sumbu $y (0,-3)$; titik potong sumbu $x (3/2,0)$.

7. Kemiringan 3; titik potong sumbu $y (0,-2)$; titik potong sumbu $x (2/3,0)$.

8. Kemiringan $-3$; titik potong sumbu $y (0,-1)$; titik potong sumbu $x (-1/3,0)$.

9. Kemiringan $-2$; titik potong sumbu $y (0,0)$; titik potong sumbu $x (0,0)$.

10. Kemiringan $-1$; titik potong sumbu $y (0,1)$; titik potong sumbu $x (1,0)$.

11. Kemiringan 0; titik potong sumbu $y (0,2)$; titik potong sumbu x tidak ada.

12. Kemiringan 1; titik potong sumbu $y (0,3)$; titik potong sumbu $x (-3,0)$.

13. Kemiringan 2; titik potong sumbu $y (0,4)$; titik potong sumbu $x (-2,0)$.

14. Kemiringan 3; titik potong sumbu $y (0,5)$; titik potong sumbu $x (-5/3,0)$.

15. Kemiringan $-3$; titik potong sumbu $y (0,6)$; titik potong sumbu $x (2,0)$.

16. Kemiringan $-2$; titik potong sumbu $y (0,7)$; titik potong sumbu $x (7/2,0)$.

17. $m=-1/2, y-(-3)=(-1/2)(x-(-8))$

18. $m=-2, y-(-2)=(-2)(x-(-7))$

19. $x=-6$, kemiringan tak terdefinisi

20. $m=1, y-(0)=(1)(x-(-5))$

21. $m=1, y-(1)=(1)(x-(-4))$

22. $m=-3/2, y-(2)=(-3/2)(x-(-3))$

23. $m=-1, y-(-3)=(-1)(x-(-2))$

24. $x=-1$, kemiringan tak terdefinisi

25. $m=3, y-(-1)=(3)(x-(0))$

26. $m=1/2, y-(0)=(1/2)(x-(1))$

27. $m=-1, y-(1)=(-1)(x-(2))$

28. $m=-3, y-(2)=(-3)(x-(3))$

29. $x=4$, kemiringan tak terdefinisi

30. $m=2, y-(-2)=(2)(x-(5))$

31. $m=3/2, y-(-1)=(3/2)(x-(6))$

32. $m=-1/2, y-(0)=(-1/2)(x-(7))$

33. $(-7/2,3)$

34. $(-5/2,-1/2)$

35. $(-3/2,-2)$

36. $(-1/2,-3/2)$

37. $(-1/5,-2/5)$

38. sejajar berbeda, kosong

39. sejajar berbeda, kosong

40. berimpit

41. sejajar berbeda, kosong

42. sejajar berbeda, kosong

43. $(6/5,18/5)$

44. $(-4,11)$

45. $(5/7,-13/7)$.

46. $(3/4,-7/2)$.

47. $(-1/3,7/3)$.

48. $(1/10,2/5)$.

49. $(-1/5,-3/5)$.

50. $(-1/4,5/4)$.

51. $(5/2,-9/2)$.

52. $(-3/4,-3/4)$.

53. $(3,5)$.

54. $(3/4,5/4)$.

55. $(-4,6)$.

56. $(1/6,1/3)$.

57. $y=-2x+(-8)$.

58. $y=-1x+(-3)$.

59. $y=0x+(0)$.

60. $y=1x+(1)$.

61. $y=2x+(-4)$.

62. $y=-2x+(3)$.

63. $y=-1x+(3)$.

64. $y=0x+(1)$.

65. Vertical $x=-3$, kemiringan tak terdefinisi; horizontal $y=-3$, kemiringan0. Intersep x pada vertikal $(-3,0), y$ pada horizontal $(0,-3)$; jika 0 berimpit sumbu terkait.

66. Vertical $x=-2$, kemiringan tak terdefinisi; horizontal $y=-2$, kemiringan0. Intersep x pada vertikal $(-2,0), y$ pada horizontal $(0,-2)$; jika 0 berimpit sumbu terkait.

67. Vertical $x=-1$, kemiringan tak terdefinisi; horizontal $y=-1$, kemiringan0. Intersep x pada vertikal $(-1,0), y$ pada horizontal $(0,-1)$; jika 0 berimpit sumbu terkait.

68. Vertical $x=0$, kemiringan tak terdefinisi; horizontal $y=0$, kemiringan0. Intersep x pada vertikal $(0,0), y$ pada horizontal $(0,0)$; jika 0 berimpit sumbu terkait.

69. Vertical $x=1$, kemiringan tak terdefinisi; horizontal $y=1$, kemiringan0. Intersep x pada vertikal $(1,0), y$ pada horizontal $(0,1)$; jika 0 berimpit sumbu terkait.

70. Vertical $x=2$, kemiringan tak terdefinisi; horizontal $y=2$, kemiringan0. Intersep x pada vertikal $(2,0), y$ pada horizontal $(0,2)$; jika 0 berimpit sumbu terkait.

71. Tak terdefinisi, $x=\sqrt{2}$.

72. $m=\sqrt{3}; y+2=\sqrt{3}(x+\sqrt{3})$.

73. $m=5/(\pi -\sqrt{2}), y-3=m(x-\pi )$.

74. $m=-2\sqrt{2}/3, y-\sqrt{2}=m(x+1)$.

75. $y+2=-(x-\sqrt{5})/3$.

76. $0, y=-5$.

77. Sama kemiringan, vertikal shifts, semua distinct sejajar.

78. $1/\sqrt{3}$, tak bergantung pada P.

79. Tak terdefinisi, $x=\sqrt{2}$.

80. Reverse changes pembilang dan penyebut tanda, hasil bagi sama.

81. Hindari pembagian dengan nol ketika $x=x1$; titik acuan sah.

82. Quadratic $5x^2+(8)x+(4)=0; \Delta =-16$; tidak ada solusi real; $y=-2x+(-3)$.

83. Quadratic $2x^2+(4)x+(-2)=0; \Delta =32; x=(-4\pm \sqrt{32})/(4); y=-1x+(-2)$.

84. Quadratic $1x^2+(0)x+(-8)=0; \Delta =32; x=(0\pm \sqrt{32})/(2); y=0x+(-1)$.

85. Quadratic $2x^2+(-4)x+(-14)=0; \Delta =128; x=(4\pm \sqrt{128})/(4); y=1x+(0)$.

86. Quadratic $5x^2+(0)x+(4)=0; \Delta =-80$; tidak ada solusi real; $y=2x+(1)$.

87. Quadratic $5x^2+(-14)x+(13)=0; \Delta =-64$; tidak ada solusi real; $y=-2x+(2)$.

88. Quadratic $2x^2+(-8)x+(7)=0; \Delta =8; x=(8\pm \sqrt{8})/(4); y=-1x+(3)$.

89. Quadratic $1x^2+(-2)x+(-6)=0; \Delta =28; x=(2\pm \sqrt{28})/(2); y=0x+(-3)$.

90. Quadratic $2x^2+(-2)x+(12)=0; \Delta =-92$; tidak ada solusi real; $y=1x+(-2)$.

91. Quadratic $5x^2+(-10)x+(6)=0; \Delta =-20$; tidak ada solusi real; $y=2x+(-1)$.

92. Quadratic $5x^2+(-8)x+(-5)=0; \Delta =164; x=(8\pm \sqrt{164})/(10); y=-2x+(0)$.

93. Quadratic $2x^2+(-6)x+(-11)=0; \Delta =124; x=(6\pm \sqrt{124})/(4); y=-1x+(1)$.

94. tidak ada

95. $(-2, -3\pm \sqrt{3})$.

96. $(0, -2\pm \sqrt{9})$.

97. $(2, -1\pm \sqrt{15})$.

98. tidak ada

99. $(-4, 1)$

100. $(-2, 2\pm \sqrt{8})$.

101. $(0, 3\pm \sqrt{16})$.

102. $y=1(x-(-6))^2+(-2)$; titik puncak $(-6, -2)$, sumbu $x=-6$, membuka ke atas.

103. $y=-2(x-(-5))^2+(-1)$; titik puncak $(-5, -1)$, sumbu $x=-5$, membuka ke bawah.

104. $y=3(x-(-4))^2+(0)$; titik puncak $(-4, 0)$, sumbu $x=-4$, membuka ke atas.

105. $y=-4(x-(-3))^2+(1)$; titik puncak $(-3, 1)$, sumbu $x=-3$, membuka ke bawah.

106. $y=1(x-(-2))^2+(2)$; titik puncak $(-2, 2)$, sumbu $x=-2$, membuka ke atas.

107. $y=-2(x-(-1))^2+(-2)$; titik puncak $(-1, -2)$, sumbu $x=-1$, membuka ke bawah.

108. $y=3(x-(0))^2+(-1)$; titik puncak $(0, -1)$, sumbu $x=0$, membuka ke atas.

109. $y=-4(x-(1))^2+(0)$; titik puncak $(1, 0)$, sumbu $x=1$, membuka ke bawah.

110. $y=1(x-(2))^2+(1)$; titik puncak $(2, 1)$, sumbu $x=2$, membuka ke atas.

111. $y=-2(x-(3))^2+(2)$; titik puncak $(3, 2)$, sumbu $x=3$, membuka ke bawah.

112. $y=3(x-(4))^2+(-2)$; titik puncak $(4, -2)$, sumbu $x=4$, membuka ke atas.

113. $y=-4(x-(5))^2+(-1)$; titik puncak $(5, -1)$, sumbu $x=5$, membuka ke bawah.

114. $y=1(x-(6))^2+(0)$; titik puncak $(6, 0)$, sumbu $x=6$, membuka ke atas.

115. $y=-2(x-(7))^2+(1)$; titik puncak $(7, 1)$, sumbu $x=7$, membuka ke bawah.

116. $x=-5+(1)(y-(-2))^2$; titik puncak $(-5, -2)$, sumbu $y=-2$, membuka ke kanan.

117. $x=-4+(-2)(y-(-1))^2$; titik puncak $(-4, -1)$, sumbu $y=-1$, membuka ke kiri.

118. $x=-3+(3)(y-(0))^2$; titik puncak $(-3, 0)$, sumbu $y=0$, membuka ke kanan.

119. $x=-2+(-1)(y-(1))^2$; titik puncak $(-2, 1)$, sumbu $y=1$, membuka ke kiri.

120. $x=-1+(2)(y-(-2))^2$; titik puncak $(-1, -2)$, sumbu $y=-2$, membuka ke kanan.

121. $x=0+(-3)(y-(-1))^2$; titik puncak $(0, -1)$, sumbu $y=-1$, membuka ke kiri.

122. $x=1+(1)(y-(0))^2$; titik puncak $(1, 0)$, sumbu $y=0$, membuka ke kanan.

123. $x=2+(-2)(y-(1))^2$; titik puncak $(2, 1)$, sumbu $y=1$, membuka ke kiri.

124. $x=3+(3)(y-(-2))^2$; titik puncak $(3, -2)$, sumbu $y=-2$, membuka ke kanan.

125. $x=4+(-1)(y-(-1))^2$; titik puncak $(4, -1)$, sumbu $y=-1$, membuka ke kiri.

126. $(x-(-2))^2+(y-(-4))^2=-1$; kosong.

127. $(x-(-1))^2+(y-(-3))^2=0$; titik $(-1, -3)$.

128. $(x-(0))^2+(y-(-2))^2=1$; pusat lingkaran $(0, -2),r=\sqrt{1}$.

129. $(x-(1))^2+(y-(-1))^2=2$; pusat lingkaran $(1, -1),r=\sqrt{2}$.

130. $(x-(2))^2+(y-(0))^2=3$; pusat lingkaran $(2, 0),r=\sqrt{3}$.

131. $(x-(-2))^2+(y-(1))^2=4$; pusat lingkaran $(-2, 1),r=\sqrt{4}$.

132. $(x-(-1))^2+(y-(2))^2=-1$; kosong.

133. $(x-(0))^2+(y-(3))^2=0$; titik $(0, 3)$.

134. $(x-(1))^2+(y-(4))^2=1$; pusat lingkaran $(1, 4),r=\sqrt{1}$.

135. $(x-(2))^2+(y-(5))^2=2$; pusat lingkaran $(2, 5),r=\sqrt{2}$.

136. $1x^2+(6)x+(7)=0; \Delta =8; x=(-6\pm \sqrt{8})/(2); y=-2x+(-5)$.

137. $-2x^2+(-3)x+(1)=0; \Delta =17; x=(3\pm \sqrt{17})/(-4); y=-1x+(-4)$.

138. $3x^2+(0)x+(3)=0; \Delta =-36$; tidak ada solusi real; $y=0x+(-3)$.

139. $-4x^2+(7)x+(-1)=0; \Delta =33; x=(-7\pm \sqrt{33})/(-8); y=1x+(-2)$.

140. $1x^2+(2)x+(7)=0; \Delta =-24$; tidak ada solusi real; $y=2x+(-1)$.

141. $-2x^2+(-2)x+(-4)=0; \Delta =-28$; tidak ada solusi real; $y=-2x+(0)$.

142. $3x^2+(1)x+(-2)=0; \Delta =25; x=2/3$ atau $-1; y=-1x+(1)$.

143. $-4x^2+(8)x+(-6)=0; \Delta =-32$; tidak ada solusi real; $y=0x+(2)$.

144. $1x^2+(3)x+(2)=0; \Delta =1; x=-1$ atau $-2; y=1x+(3)$.

145. $-2x^2+(-6)x+(-4)=0; \Delta =4; x=-2$ atau $-1; y=2x+(4)$.

146. $3x^2+(2)x+(-7)=0; \Delta =88; x=(-2\pm \sqrt{88})/(6); y=-2x+(5)$.

147. $-4x^2+(9)x+(-11)=0; \Delta =-95$; tidak ada solusi real; $y=-1x+(6)$.

148. Pusat $(-1, -2)$, titik ekstrem $(-2, -2),(0, -2),(-1, -3),(-1, -1); X=x-(-1), 2X^2+(0)X+(-1)=0; \Delta =8; X=(0\pm \sqrt{8})/(4); x=X+(-1), y=-1x+(-3)$.

149. Pusat $(0, -1)$, titik ekstrem $(-2, -1),(2, -1),(0, -3),(0, 1); X=x-(0), 4X^2+(0)X+(-12)=0; \Delta =192; X=(0\pm \sqrt{192})/(8); x=X+(0), y=0x+(-2)$.

150. Pusat $(1, 0)$, titik ekstrem $(-2, 0),(4, 0),(1, -3),(1, 3); X=x-(1), 18X^2+(0)X+(-81)=0; \Delta =5832; X=(0\pm \sqrt{5832})/(36); x=X+(1), y=1x+(-1)$.

151. Pusat $(2, 1)$, titik ekstrem $(-2, 1),(6, 1),(2, -3),(2, 5); X=x-(2), 32X^2+(96)X+(-112)=0; \Delta =23552; X=(-96\pm \sqrt{23552})/(64); x=X+(2), y=-1x+(0)$.

152. Pusat $(-1, 2)$, titik ekstrem $(-2, 2),(0, 2),(-1, -3),(-1, 7); X=x-(-1), 25X^2+(0)X+(-24)=0; \Delta =2400; X=(0\pm \sqrt{2400})/(50); x=X+(-1), y=0x+(1)$.

153. Pusat $(0, -2)$, titik ekstrem $(-2, -2),(2, -2),(0, -3),(0, -1); X=x-(0), 5X^2+(32)X+(60)=0; \Delta =-176$; tidak ada solusi real; $x=X+(0), y=1x+(2)$.

154. Pusat $(1, -1)$, titik ekstrem $(-2, -1),(4, -1),(1, -3),(1, 1); X=x-(1), 13X^2+(-54)X+(45)=0; \Delta =576; X=3$ atau $15/13; x=X+(1), y=-1x+(3)$.

155. Pusat $(2, 0)$, titik ekstrem $(-2, 0),(6, 0),(2, -3),(2, 3); X=x-(2), 9X^2+(0)X+(0)=0; \Delta =0; X=0; x=X+(2), y=0x+(-3)$.

156. Pusat $(-1, 1)$, titik ekstrem $(-2, 1),(0, 1),(-1, -3),(-1, 5); X=x-(-1), 17X^2+(-8)X+(0)=0; \Delta =64; X=8/17$ atau $0; x=X+(-1), y=1x+(-2)$.

157. Pusat $(0, 2)$, titik ekstrem $(-2, 2),(2, 2),(0, -3),(0, 7); X=x-(0), 29X^2+(24)X+(-64)=0; \Delta =8000; X=(-24\pm \sqrt{8000})/(58); x=X+(0), y=-1x+(-1)$.

158. Pusat $(1, -2)$, titik ekstrem $(-2, -2),(4, -2),(1, -3),(1, -1); X=x-(1), 1X^2+(0)X+(27)=0; \Delta =-108$; tidak ada solusi real; $x=X+(1), y=0x+(0)$.

159. Pusat $(2, -1)$, titik ekstrem $(-2, -1),(6, -1),(2, -3),(2, 1); X=x-(2), 20X^2+(128)X+(192)=0; \Delta =1024; X=-12/5$ atau $-4; x=X+(2), y=1x+(1)$.

160. Pusat titik asal, setengah sumbu $1/1,1/2$, titik ekstrem $(\pm 1/1,0),(0,\pm 1/2)$.

161. Pusat titik asal, setengah sumbu $1/2,1/3$, titik ekstrem $(\pm 1/2,0),(0,\pm 1/3)$.

162. Pusat titik asal, setengah sumbu $1/3,1/4$, titik ekstrem $(\pm 1/3,0),(0,\pm 1/4)$.

163. Pusat titik asal, setengah sumbu $1/4,1/2$, titik ekstrem $(\pm 1/4,0),(0,\pm 1/2)$.

164. Pusat titik asal, setengah sumbu $1/5,1/3$, titik ekstrem $(\pm 1/5,0),(0,\pm 1/3)$.

165. Pusat titik asal, setengah sumbu $1/6,1/4$, titik ekstrem $(\pm 1/6,0),(0,\pm 1/4)$.

166. Pusat $(-3, -2), x=-3,y=-2$, cabang relatif I/III, $x\ne -3. X=x-(-3), X^2+(-4)X-(1)=0; \Delta =20; X=(4\pm \sqrt{20})/(2); x=X+(-3), y=x-3$.

167. Pusat $(-2, -1), x=-2,y=-1$, cabang relatif $II/IV, x\ne -2. X=x-(-2), X^2+(-4)X-(-2)=0; \Delta =8; X=(4\pm \sqrt{8})/(2); x=X+(-2), y=x-3$.

168. Pusat $(-1, 0), x=-1,y=0$, cabang relatif I/III, $x\ne -1. X=x-(-1), X^2+(-4)X-(3)=0; \Delta =28; X=(4\pm \sqrt{28})/(2); x=X+(-1), y=x-3$.

169. Pusat $(0, 1), x=0,y=1$, cabang relatif $II/IV, x\ne 0. X=x-(0), X^2+(-4)X-(-4)=0; \Delta =0; X=2; x=X+(0), y=x-3$.

170. Pusat $(1, 2), x=1,y=2$, cabang relatif I/III, $x\ne 1. X=x-(1), X^2+(-4)X-(5)=0; \Delta =36; X=5$ atau $-1; x=X+(1), y=x-3$.

171. Pusat $(2, -2), x=2,y=-2$, cabang relatif $II/IV, x\ne 2. X=x-(2), X^2+(1)X-(-6)=0; \Delta =-23$; tidak ada solusi real; $x=X+(2), y=x-3$.

172. Pusat $(-3, -1), x=-3,y=-1$, cabang relatif I/III, $x\ne -3. X=x-(-3), X^2+(-5)X-(7)=0; \Delta =53; X=(5\pm \sqrt{53})/(2); x=X+(-3), y=x-3$.

173. Pusat $(-2, 0), x=-2,y=0$, cabang relatif $II/IV, x\ne -2. X=x-(-2), X^2+(-5)X-(-1)=0; \Delta =21; X=(5\pm \sqrt{21})/(2); x=X+(-2), y=x-3$.

174. Pusat $(-1, 1), x=-1,y=1$, cabang relatif I/III, $x\ne -1. X=x-(-1), X^2+(-5)X-(2)=0; \Delta =33; X=(5\pm \sqrt{33})/(2); x=X+(-1), y=x-3$.

175. Pusat $(0, 2), x=0,y=2$, cabang relatif $II/IV, x\ne 0. X=x-(0), X^2+(-5)X-(-3)=0; \Delta =13; X=(5\pm \sqrt{13})/(2); x=X+(0), y=x-3$.

176. Pusat $(1, -2), x=1,y=-2$, cabang relatif I/III, $x\ne 1. X=x-(1), X^2+(0)X-(4)=0; \Delta =16; X=2$ atau $-2; x=X+(1), y=x-3$.

177. Pusat $(2, -1), x=2,y=-1$, cabang relatif $II/IV, x\ne 2. X=x-(2), X^2+(0)X-(-5)=0; \Delta =-20$; tidak ada solusi real; $x=X+(2), y=x-3$.

178. Pusat $(-3, 0), x=-3,y=0$, cabang relatif I/III, $x\ne -3. X=x-(-3), X^2+(-6)X-(6)=0; \Delta =60; X=(6\pm \sqrt{60})/(2); x=X+(-3), y=x-3$.

179. Pusat $(-2, 1), x=-2,y=1$, cabang relatif $II/IV, x\ne -2. X=x-(-2), X^2+(-6)X-(-7)=0; \Delta =8; X=(6\pm \sqrt{8})/(2); x=X+(-2), y=x-3$.

180. Pusat $(-1, 2), x=-1,y=2$, cabang relatif I/III, $x\ne -1. X=x-(-1), X^2+(-6)X-(1)=0; \Delta =40; X=(6\pm \sqrt{40})/(2); x=X+(-1), y=x-3$.

181. Pusat $(0, -2), x=0,y=-2$, cabang relatif $II/IV, x\ne 0. X=x-(0), X^2+(-1)X-(-2)=0; \Delta =-7$; tidak ada solusi real; $x=X+(0), y=x-3$.

182. Pusat $(1, -1), x=1,y=-1$, cabang relatif I/III, $x\ne 1. X=x-(1), X^2+(-1)X-(3)=0; \Delta =13; X=(1\pm \sqrt{13})/(2); x=X+(1), y=x-3$.

183. Pusat $(2, 0), x=2,y=0$, cabang relatif $II/IV, x\ne 2. X=x-(2), X^2+(-1)X-(-4)=0; \Delta =-15$; tidak ada solusi real; $x=X+(2), y=x-3$.

184. Pusat $(-3, 1), x=-3,y=1$, cabang relatif I/III, $x\ne -3. X=x-(-3), X^2+(-7)X-(5)=0; \Delta =69; X=(7\pm \sqrt{69})/(2); x=X+(-3), y=x-3$.

185. Pusat $(-2, 2), x=-2,y=2$, cabang relatif $II/IV, x\ne -2. X=x-(-2), X^2+(-7)X-(-6)=0; \Delta =25; X=6$ atau $1; x=X+(-2), y=x-3$.

186. Pusat $(-1, -2), x=-1,y=-2$, cabang relatif I/III, $x\ne -1. X=x-(-1), X^2+(-2)X-(7)=0; \Delta =32; X=(2\pm \sqrt{32})/(2); x=X+(-1), y=x-3$.

187. Pusat $(0, -1), x=0,y=-1$, cabang relatif $II/IV, x\ne 0. X=x-(0), X^2+(-2)X-(-1)=0; \Delta =0; X=1; x=X+(0), y=x-3$.

188. Pusat $(1, 0), x=1,y=0$, cabang relatif I/III, $x\ne 1. X=x-(1), X^2+(-2)X-(2)=0; \Delta =12; X=(2\pm \sqrt{12})/(2); x=X+(1), y=x-3$.

189. Pusat $(2, 1), x=2,y=1$, cabang relatif $II/IV, x\ne 2. X=x-(2), X^2+(-2)X-(-3)=0; \Delta =-8$; tidak ada solusi real; $x=X+(2), y=x-3$.

190. Pusat $(-3, 2), x=-3,y=2$, cabang relatif I/III, $x\ne -3. X=x-(-3), X^2+(-8)X-(4)=0; \Delta =80; X=(8\pm \sqrt{80})/(2); x=X+(-3), y=x-3$.

191. Pusat $(-2, -2), x=-2,y=-2$, cabang relatif $II/IV, x\ne -2. X=x-(-2), X^2+(-3)X-(-5)=0; \Delta =-11$; tidak ada solusi real; $x=X+(-2), y=x-3$.

192. $y=-4+(-10)/(x-(2)), x\ne 2$; hiperbola.

193. $y=-3/2+(-5/4)/(x-(1/2)), x\ne 1/2$; hiperbola.

194. $y=-2/3+(0)/(x-(0)), x\ne 0$; constant garis dengan lubang.

195. $y=-1+(2)/(x-(-1)), x\ne -1$; hiperbola.

196. $y=0+(1)/(x-(1)), x\ne 1$; hiperbola.

197. $y=1/3+(-5/9)/(x-(1/3)), x\ne 1/3$; hiperbola.

198. $y=2+(-1)/(x-(0)), x\ne 0$; hiperbola.

199. $y=3/2+(-3/4)/(x-(-1/2)), x\ne -1/2$; hiperbola.

200. $v^2-u^2=4$; vertikal, $(0,\pm \sqrt{4})$; asimtot $v=\pm u$.

201. $v^2-u^2=6$; vertikal, $(0,\pm \sqrt{6})$; asimtot $v=\pm u$.

202. $v^2-u^2=-8$; horizontal, $(\pm \sqrt{8},0)$; asimtot $v=\pm u$.

203. $v^2-u^2=-10$; horizontal, $(\pm \sqrt{10},0)$; asimtot $v=\pm u$.

204. $v^2-u^2=12$; vertikal, $(0,\pm \sqrt{12})$; asimtot $v=\pm u$.

205. $v^2-u^2=14$; vertikal, $(0,\pm \sqrt{14})$; asimtot $v=\pm u$.

206. $v^2-u^2=-16$; horizontal, $(\pm \sqrt{16},0)$; asimtot $v=\pm u$.

207. $v^2-u^2=-18$; horizontal, $(\pm \sqrt{18},0)$; asimtot $v=\pm u$.

208. $v^2-u^2=20$; vertikal, $(0,\pm \sqrt{20})$; asimtot $v=\pm u$.

209. $v^2-u^2=22$; vertikal, $(0,\pm \sqrt{22})$; asimtot $v=\pm u$.

210. $v^2-u^2=-24$; horizontal, $(\pm \sqrt{24},0)$; asimtot $v=\pm u$.

211. $v^2-u^2=-26$; horizontal, $(\pm \sqrt{26},0)$; asimtot $v=\pm u$.

212. Parameter titik semua satisfy, setiap solution expressible dengan parameter dengan domain; two arah.

213. Tidak; satu nilai x dapat memiliki beberapa nilai y. Walaupun bukan grafik fungsi y dari x, objek tersebut tetap grafik persamaan.

214. Nonnegative; $x=0$ memberikan0.

215. Horizontal garis, bukan nondegenerat parabola.

216. Kuadratkan d(P,F)=d(P,garis): $x^2+(y-p)^2=(y+p)^2$, jika dan hanya jika $x^2=4py$.

217. $p=1/8$, titik puncak $(-3,1)$, fokus $(-23/8,1)$, garis $x=-25/8$.

218. Parameter $P=(pt^2,2pt)$, singgung $(t,1)$, normal(1,−t); refleksi dari $(-1,0)$ sebanding ke $F-P$ dengan skalar positif $p(1+t^2)$.

219. u=ax,v=dengan $\Rightarrow u^2/a^2+v^2/b^2=1$; invers $x=u/a,y=v/b$ mengembalikan lingkaran satuan.

220. v=dengan, invers wajib $y=v/b; y=u/b$ memberikan keluaran $(u,u)$.

221. Vertical, panjang 10, sumbu minor 4.

222. Lingkaran jari-jari4.

223. Lingkaran satuan dipetakan ke ruas $[-|a|,|a|]$ pada $y=0$. Pemetaan ini tidak memiliki invers.

224. $c=4$; titik fokus $(\pm 4,0)$, jumlah jarak10.

225. Gabungan dua sumbu, bukan nondegenerat hiperbola.

226. $y=2$ untuk $x\ne 3$; titik $(3,2)$ dikeluarkan.

227. Untuk $\varepsilon >0$ pilih $|x|>|c|/\varepsilon$.

228. $k/|x|, x\ne 0$; bertanda radial outward component $k/x$ mungkin.

229. $u=(x-y)/\sqrt{2},v=(x+y)/\sqrt{2} \Rightarrow v^2-u^2=2xy$; invers $x=(u+v)/\sqrt{2},y=(v-u)/\sqrt{2}$ memberikan $xy=c$.

230. $\sqrt{12}=2\sqrt{3}$, hasil kali scales $r^2$.

231. Sama titik asal ya $R(rP)=rR(P)$; pusat yang berbeda belum tentu.

232. $(\pm 2,0), y=\pm (3/2)x$.

233. $c=5$, titik fokus $(\pm 5,0)$, nilai mutlak selisih6.

234. Pair lines $y=\pm x$.

235. Titik asal titik tunggal.

236. Empty real.

237. Substitute garis, solve quadratic, check semua akar real dalam original.


## 10. Evaluasi mandiri

Target 20/25. Tuliskan bentuk kanonik, domain, pusat/titik puncak, sumbu/asimtot, eksak perpotongan, serta sketsa. Untuk bukti gunakan dua inklusi.

1. Garis melalui $(-1,5),(2,-1)$.

2. Garis melalui $(\sqrt{2},1),(\sqrt{2},4)$.

3. Garis $y=2x+1$ dan $y=-x+7$, perpotongan?

4. Garis $x-2y=3$ dan $2x-4y=6$, perpotongan?

5. Perpotongan $y=x$ dan $x^2+y^2=8$.

6. Perpotongan $y=3$ dan $x^2+y^2=4$.

7. Titik puncak $y=3x^2-12x+7$.

8. Titik puncak $x=-2y^2-8y+3$.

9. Lingkaran $x^2+y^2+4x-6y-3=0$.

10. Parabola $y=x^2$ dan garis $y=4x-4$.

11. Parabola $y=x^2/8$, fokus/direktriks.

12. Elips $(x+1)^2/16+(y-2)^2/9=1$, pusat/titik ekstrem.

13. Elips $9x^2+16y^2=1$, setengah sumbu.

14. Elips $x^2/16+y^2/9=1$ memotong $y=0$?

15. Buktikan elips peregangan tak seragam invers.

16. Elips $a=13,b=5$ horizontal, titik fokus dan jumlah jarak?

17. Hiperbola $xy=-4$, tanda dan asimtot?

18. $y=(2x+5)/(x-1)$ kanonik?

19. $y=(3x+6)/(x+2)$ grafik?

20. Hiperbola $(x-1)(y+2)=2$ dan $y=x-2$ perpotongan.

21. Rotasikan $xy=6$ berlawanan arah jarum jam45°.

22. Rotasikan $xy=-3$ searah jarum jam sebesar $45^{\circ}$.

23. Untuk $x^2/25-y^2/9=1$, asimtot dan titik puncak?

24. $x^2-4y^2=0$, grafik?

25. Mengapa $y=1/x$ pada $x=0$ tak terdefinisi alih-alih tak hingga?


## 11. Pembahasan evaluasi dan audit

1. $m=-2, y=-2x+3$.

2. $x=\sqrt{2}$; kemiringan tak terdefinisi.

3. $(2,5)$.

4. Berimpit, seluruh garis.

5. $(2,2),(-2,-2)$.

6. Tidak ada.

7. $y=3(x-2)^2-5$, titik puncak $(2,-5)$, membuka ke atas.

8. $x=-2(y+2)^2+11$, titik puncak $(11,-2)$, membuka ke kiri.

9. Pusat $(-2,3)$, jari-jari4.

10. $(x-2)^2=0$, singgung(2,4).

11. $p=2$, fokus $(0,2)$, direktriks $y=-2$.

12. Pusat $(-1,2)$, titik ekstrem $(-5,2),(3,2),(-1,-1),(-1,5)$.

13. $a=1/3,b=1/4$.

14. $(\pm 4,0)$.

15. Pilih $x=u/a$ dan $y=v/b$. Maka $x^2+y^2=1$, sehingga titik awal berada pada lingkaran satuan.

16. $c=12$, titik fokus $(\pm 12,0)$, jumlah 26.

17. Cabang di kuadran II dan IV; asimtotnya adalah kedua sumbu koordinat.

18. $y=2+7/(x-1)$, pusat $(1,2), x\ne 1$.

19. $y=3$, lubang pada $x=-2$.

20. $X=x-1; Y=y+2=x=X+1; X^2+X-2=0\Rightarrow X=1$ atau $-2$; titik $(2,0),(-1,-3)$.

21. $v^2-u^2=12$, titik puncak $(0,\pm \sqrt{12})$.

22. $u^2-v^2=-6\Rightarrow v^2-u^2=6$, vertikal.

23. $y=\pm 3x/5$, titik puncak $(\pm 5,0)$.

24. pasangan garis $x=\pm 2y$.

25. Pembagian dengan nol tidak terdefinisi; limit satu sisi tidak berhingga, tidak ada titik grafik pada $x=0$.


**Audit:** R1 Bab 12 §§1–5 hlm.281–310 dibaca utuh hingga Part Four. R1 p298 invers elips y=u/b diperiksa visual dan diperbaiki v/b, p292 positif squared nilai dibatasi x≠0, c=0 kebalikan degenerates, p303 bertanda besar nilai dibedakan domain. Semua keluarga garis termasuk irasional/fractions/kemiringan/parametric/sejajar/titik perpotongan, parabola lingkaran kuadrat completion (keduanya arah/tanda/vertikal), elips normalization dan garis perpotongan, 26 families hiperbola rasional/shift/factor plus garis titik perpotongan, semua rotasi tanda, bukti forward/invers dan positif dilatasi commute. Lokus fokus/direktriks, optical ideal, general conic degeneracy dan focal properties are original depth extensions. All exercises original. R1 Bab12 selesai.
