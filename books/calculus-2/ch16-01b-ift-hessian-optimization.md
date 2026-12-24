# Bab 16.1 B — Peta lokal, bentuk kuadratik, dan optimasi

**Unit:** CII16.07–11. **Prasyarat:** diferensiabilitas total, Jacobian, gradien, aturan rantai, norma vektor/operator, teorema nilai rata-rata, bentuk kuadratik dan definiteness dari Aljabar Linear.

Turunan satu variabel mengukur bagaimana sebuah fungsi berubah ketika satu koordinat bergeser. Turunan beberapa variabel adalah peta linear yang mengaproksimasi perubahan akibat seluruh arah sekaligus.

Bab ini membangun tiga pemakaian dari fakta itu: kapan suatu sistem persamaan dapat dibalik secara lokal, kapan persamaan mendefinisikan permukaan yang halus, dan kapan suatu titik benar-benar memberikan nilai minimum atau maksimum.

## Teorema fungsi invers dan fungsi implisit (CII16.07)

### Invers lokal bukan invers global

Peta $F:\mathbb R^n\to\mathbb R^n$ mungkin memiliki invers di sekitar suatu titik tanpa memiliki invers di seluruh domain.

Ambil $F(x,y)=(x^2,y)$. Di sekitar $(1,2)$, kita dapat menentukan kembali $x=\sqrt u$, $y=v$ dari $(u,v)=F(x,y)$. Tetapi di sekitar $(-1,2)$ cabang invers berbeda. Peta global tidak injektif karena $(x,y)$ dan $(-x,y)$ memiliki citra sama.

Jacobian peta itu adalah

```math
DF(x,y)=\begin{pmatrix}2x&0\\0&1\end{pmatrix}.
```

Determinan tidak nol jika $x\ne0$. Teorema fungsi invers (inverse function theorem, IFT) menjelaskan mengapa kondisi ini cukup.

**Teorema.** Jika $F$ adalah peta $C^1$ dari himpunan terbuka $U\subseteq\mathbb R^n$ menuju $\mathbb R^n$ dan $DF(a)$ invertibel, maka ada lingkungan terbuka $V$ dari $a$ dan $W$ dari $F(a)$ sehingga $F:V\to W$ bijektif, dengan invers $G$ kelas $C^1$ dan

```math
DG(y)=[DF(G(y))]^{-1}.
```

Istilah $C^1$ berarti turunan total ada dan kontinu; di domain terbuka berdimensi hingga, kontinuitas semua turunan parsial orde pertama menjaminnya. Hipotesis ini tidak boleh diganti sembarang dengan adanya turunan parsial di titik saja.

Kata *invers* berarti dibalik: dari nilai keluaran kita memulihkan masukan. Secara epistemologis, determinan bukan jawaban eksplisit bagi persamaan nonlinear. Ia merupakan sertifikat cukup bagi keberadaan penyelesaian unik secara lokal.

### Bukti melalui kontraksi

Kita akan membuktikan teorema tersebut, bukan hanya menggunakan gambar.

Tuliskan $A=DF(a)$. Ubah pusat dan satuan keluaran dengan membentuk

```math
H(h)=A^{-1}(F(a+h)-F(a)).
```

Maka $H(0)=0$ dan $DH(0)=I$. Definisikan $R(h)=H(h)-h$. Karena $DR(0)=0$ dan $DR$ kontinu, terdapat bola tertutup $\overline B_r(0)$ yang seluruhnya berada pada domain lokal dan

```math
\|DR(h)\|\leq q\lt 1\qquad(h\in\overline B_r(0)).
```

Norma operator di sini adalah $\|M\|=\sup_{\|v\|=1}\|Mv\|$. Teorema dasar kalkulus pada ruas garis di bola yang konveks memberikan

```math
\|R(h)-R(k)\|\leq q\|h-k\|.
```

Untuk menyelesaikan $H(h)=z$, susun ulang menjadi persamaan titik tetap

```math
h=T_z(h):=z-R(h).
```

Jika $\|z\|\leq(1-q)r$, maka untuk $\|h\|\leq r$,

```math
\|T_z(h)\|\leq\|z\|+q\|h\|\leq r.
```

Jadi $T_z$ memetakan bola tertutup ke dirinya sendiri dan merupakan kontraksi dengan faktor $q$.

**Lemma titik tetap.** Iterasi $h_{k+1}=T_z(h_k)$ memenuhi $\|h_{k+1}-h_k\|\leq q^k\|h_1-h_0\|$. Untuk $m\gt n$, jumlah beda berturut-turut dibatasi oleh $q^n\|h_1-h_0\|/(1-q)$. Jadi urutan Cauchy. Bola tertutup lengkap (karena $\mathbb R^n$ lengkap dan bola tertutup), sehingga ada limit $h_*$ dalam bola. Kontinuitas $T_z$ memberi $T_z(h_*)=h_*$.

Jika ada dua titik tetap, jaraknya paling besar $q$ kali jarak itu sendiri; karena $q\lt 1$, jarak harus nol. Jadi titik tetap unik.

### Dari titik tetap ke invers kontinu dan terdiferensiasi

Untuk $h,k$ dalam bola,

```math
\|H(h)-H(k)\|\geq(1-q)\|h-k\|.
```

Ini menunjukkan injektivitas dan memberi batas Lipschitz invers. Untuk $\|z\|\lt (1-q)r$, solusi titik tetap berada di bagian dalam bola karena $\|h\|\leq\|z\|/(1-q)\lt r$. Ambil sebagai $W_0$ bola keluaran terbuka dengan radius $(1-q)r$, dan $V_0=H^{-1}(W_0)\cap B_r(0)$. Kedua lingkungan terbuka, dan $H:V_0\to W_0$ bijektif menurut argumen tadi.

Pada setiap $h\in V_0$, $DH(h)=I+DR(h)$ invertibel: jika $DH(h)v=0$, maka $\|v\|\leq q\|v\|$, sehingga $v=0$. Matriks persegi injektif berarti invertibel.

Misalkan $z=H(h)$ dan $z+\Delta z=H(h+\Delta h)$. Diferensiabilitas memberi

```math
\Delta z=DH(h)\Delta h+o(\|\Delta h\|).
```

Batas Lipschitz invers memastikan $\|\Delta h\|\leq(1-q)^{-1}\|\Delta z\|$. Jadi setelah mengalikan invers matriks,

```math
\Delta h=DH(h)^{-1}\Delta z+o(\|\Delta z\|).
```

Inilah definisi diferensiabilitas invers. Kontinuitas invers matriks pada matriks invertibel (misalnya rumus adjugate/determinan) bersama kontinuitas $DH$ menunjukkan turunan invers kontinu. Kembalikan pusat dan transformasi $A$ untuk memperoleh teorema penuh.

### Contoh sistem tanpa rumus invers sederhana

Ambil $F(x,y)=(x+y^2,e^x+y)$. Di $(0,0)$, citra $(0,1)$, dan

```math
DF(0,0)=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
```

Maka di dekat $(u,v)=(0,1)$ ada invers lokal kelas $C^1$; turunannya di pusat adalah

```math
DG(0,1)=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
```

Kita mendapatkan pendekatan $x\approx u,\ y\approx(v-1)-u$ tanpa menyelesaikan sistem nonlinear secara eksplisit. Klaim hanya lokal.

Determinan nol tidak selalu berarti peta tidak mempunyai invers. $t\mapsto t^3$ memiliki invers kontinu $t^{1/3}$ di nol, tetapi inversnya tidak terdiferensiasi di nol. Jadi IFT adalah syarat cukup bagi invers terdiferensiasi, bukan tes lengkap semua jenis invers. Sebaliknya jika peta dan invers keduanya terdiferensiasi, aturan rantai memaksa turunan invertibel.

### Teorema fungsi implisit

Misalkan $F:U\subseteq\mathbb R^{m+k}\to\mathbb R^k$, ditulis $F(x,y)$ dengan $x\in\mathbb R^m$, $y\in\mathbb R^k$. Anggap $F$ kelas $C^1$, $F(a,b)=0$, dan blok $D_yF(a,b)$ invertibel.

Bentuk peta persegi

```math
\Phi(x,y)=(x,F(x,y)).
```

Turunannya adalah matriks blok segitiga

```math
D\Phi(a,b)=
\begin{pmatrix}I_m&0\\D_xF(a,b)&D_yF(a,b)\end{pmatrix}.
```

Determinan tidak nol, sehingga IFT berlaku. Invers lokal pada keluaran $(x,0)$ menghasilkan pasangan $(x,g(x))$, dengan $g$ kelas $C^1$, $g(a)=b$ dan $F(x,g(x))=0$. Solusi dekat $(a,b)$ unik untuk setiap $x$ dekat $a$.

Aturan rantai pada identitas nol memberi

```math
D_xF(x,g(x))+D_yF(x,g(x))Dg(x)=0.
```

Maka

```math
Dg(x)=-[D_yF(x,g(x))]^{-1}D_xF(x,g(x)).
```

Istilah *implisit* (Latin *implicitus*, terlipat) berarti hubungan tersirat dalam persamaan, bukan fungsi keluaran yang sudah diisolasi.

**Contoh.** Pada $x^2+xy+2y^2=4$, di $(2,0)$ turunan terhadap $y$ adalah dua, tak nol. Jadi ada fungsi lokal $y=g(x)$ dengan $g(2)=0$. Turunan $g'(2)=-4/2=-2$.

## Himpunan level reguler dan bidang singgung (CII16.08)

### Gradien sebagai normal

Misalkan $f:\mathbb R^n\supset U\to\mathbb R$ kelas $C^1$ dan $f(a)=c$. Himpunan level adalah kumpulan titik dengan $f(x)=c$.

Jika $\nabla f(a)\ne0$, sedikitnya satu turunan parsial tak nol. Teorema fungsi implisit menunjukkan bahwa dekat $a$, himpunan level merupakan grafik satu fungsi dari $n-1$ variabel bebas. Titik tersebut disebut reguler.

Jika $\gamma(t)$ kurva terdiferensiasi pada level, $\gamma(0)=a$, maka

```math
f(\gamma(t))=c,\qquad \nabla f(a)\cdot\gamma'(0)=0.
```

Semua vektor kecepatan singgung tegak lurus gradien. Sebaliknya setiap $v$ dengan $\nabla f(a)\cdot v=0$ benar-benar dapat diperoleh sebagai kecepatan kurva pada level, dengan memilih koordinat bebas bergerak linear dan mengisi koordinat terikat melalui fungsi implisit.

Maka ruang singgung adalah kernel $Df(a)$, dan bidang affine singgung di $a$ adalah

```math
\nabla f(a)\cdot(x-a)=0.
```

**Contoh.** Level $x^2+2y^2+z^2=7$ pada $(2,1,1)$ memiliki gradien $(4,4,2)$, sehingga bidang singgung $4(x-2)+4(y-1)+2(z-1)=0$.

Untuk grafik $z=h(x,y)$, definisikan $F(x,y,z)=h(x,y)-z$. Gradien $(h_x,h_y,-1)$ selalu nonnol pada grafik terdiferensiasi. Persamaan singgung menjadi

```math
z-h(a,b)=h_x(a,b)(x-a)+h_y(a,b)(y-b).
```

### Permukaan parametrik dan rank

Misalkan $r(u,v)=(x(u,v),y(u,v),z(u,v))$ kelas $C^1$. Turunan $Dr$ adalah matriks $3\times2$. Jika rank dua, dua barisnya bebas linear. Ambil misalnya minor untuk koordinat $x,z$ yang tak nol. IFT pada peta $(u,v)\mapsto(x,z)$ mengizinkan kita mendapatkan $u,v$ dari $x,z$ secara lokal; komponen $y$ lalu menjadi fungsi $y=h(x,z)$.

Vektor singgung $r_u,r_v$ bebas linear dan merentang ruang singgung. Normalnya adalah $r_u\times r_v$ (di $\mathbb R^3$), yang tak nol berkat rank dua.

**Contoh.** Ambil $r(u,v)=(u+v,u^2+2v,3u-v^2)$. Di $(0,1)$, $r=(1,2,-1)$.

```math
r_u=(1,0,3),\qquad r_v=(1,2,-2).
```

Normal hasil kali silang adalah $(-6,5,2)$, sehingga bidang singgung $-6(x-1)+5(y-2)+2(z+1)=0$. Minor koordinat pertama dan kedua adalah dua, maka $z$ merupakan fungsi lokal dari $x,y$.

Pada titik rank kurang, parameterisasi mungkin gagal menjadi koordinat yang baik; tidak selalu berarti citra tidak halus. Misalnya $(u,v)\mapsto(u^3,v,0)$ memiliki rank satu di $u=0$, tetapi citranya seluruh bidang $z=0$. Sebaliknya level $xy=0$ di nol terdiri dari dua garis bersilang, sehingga memang tidak memiliki satu grafik reguler di nol.

### Lebih dari satu persamaan level

Jika $F:\mathbb R^n\to\mathbb R^k$ kelas $C^1$, $F(a)=c$, dan rank $DF(a)=k$, ada minor $k\times k$ yang invertibel. Pilih $k$ koordinat sebagai variabel terikat dan lainnya bebas. Teorema implisit menghasilkan grafik lokal berdimensi $n-k$.

Ruang singgung adalah $\ker DF(a)$; dimensi $n-k$ dari teorema rank-nullity. Ruang normal adalah rentang gradien fungsi komponen (row space). Ini jembatan langsung dari Aljabar Linear.

## Hessian dan rumus Taylor multivariabel (CII16.09)

### Dari gradien ke perubahan gradien

Untuk $f$ kelas $C^2$ pada domain terbuka, Hessian adalah matriks turunan kedua

```math
H_f(a)=\left[\frac{\partial^2 f}{\partial x_i\partial x_j}(a)\right]_{i,j=1}^n.
```

Dinamai menurut Ludwig Otto Hesse. Kita menggunakan konvensi vektor kolom. Dengan turunan kedua kontinu, turunan campuran sama, sehingga Hessian simetris.

Mengapa matriks ini penting? Gradien baru memberi suku perubahan linear. Bila gradien nol, kita perlu mengukur perubahan orde dua, yang melibatkan juga interaksi dua koordinat berbeda.

### Taylor melalui fungsi satu variabel

Pilih $h$ cukup kecil sehingga seluruh ruas $a+th$, $0\leq t\leq1$, berada di domain. Definisikan $g(t)=f(a+th)$. Aturan rantai memberi

```math
g'(t)=\nabla f(a+th)^Th,\qquad g''(t)=h^TH_f(a+th)h.
```

Taylor satu variabel dengan sisa integral pada interval $[0,1]$ memberi

```math
f(a+h)=f(a)+\nabla f(a)^Th+\int_0^1(1-t)h^TH_f(a+th)h\,dt.
```

Pisahkan $H_f(a)$ dari integral.

```math
f(a+h)=f(a)+\nabla f(a)^Th+\frac12h^TH_f(a)h+R(h).
```

Batas galat:

```math
|R(h)|\leq\frac12\sup_{0\leq t\leq1}\|H_f(a+th)-H_f(a)\|\cdot\|h\|^2.
```

Kontinuitas Hessian menyebabkan supremum tersebut menuju nol saat $h\to0$, jadi $R(h)=o(\|h\|^2)$. Notasi little-$o$ berarti $R(h)/\|h\|^2\to0$, seragam dalam arah pendekatan dalam pengertian limit multivariabel.

Inilah bagian yang membuat aproksimasi mampu membuktikan ketaksamaan secara rigor, bukan sekadar kesamaan dengan tanda $\approx$.

Untuk dua koordinat, suku kuadratik adalah

```math
\frac12\left(f_{xx}h_1^2+2f_{xy}h_1h_2+f_{yy}h_2^2\right).
```

Faktor dua berasal dari dua entri simetris di luar diagonal, bukan dari tebakan.

**Contoh.** Untuk $f(x,y)=e^{x+y}+xy$, di nol gradien $(1,1)$ dan Hessian

```math
H=\begin{pmatrix}1&2\\2&1\end{pmatrix}.
```

Maka $f(h,k)=1+h+k+(h^2+4hk+k^2)/2+o(h^2+k^2)$.

### Bentuk kuadratik dan Sylvester

Untuk matriks simetris $H$, bentuk kuadratik $Q(h)=h^THh$ menerima bilangan real.

- Definit positif (SPD): $Q(h)\gt 0$ untuk seluruh $h\ne0$.
- Definit negatif: $Q(h)\lt 0$ untuk seluruh $h\ne0$.
- Indefinit: ada arah dengan nilai positif dan ada arah dengan nilai negatif.
- Semidefinit positif/negatif: tanda lemah berlaku, tetapi arah nol nonnol boleh ada.

Dari teorema spektral, SPD tepat ketika semua nilai eigen positif. Jika $\lambda_{\min}\gt 0$ adalah yang terkecil, maka $Q(h)\geq\lambda_{\min}\|h\|^2$.

Alternatif praktis adalah kriteria Sylvester: matriks simetris definit positif tepat bila semua **minor utama terdepan** (*leading principal minors*) $\Delta_k=\det H_{1:k,1:k}$ positif. Jangan mencampurkan istilah dengan seluruh principal minors pada indeks sembarang; semua principal minors positif juga benar untuk SPD, tetapi cukup memeriksa yang terdepan.

Bukti ringkas: SPD membatasi positif ke setiap subruang koordinat pertama, sehingga setiap blok terdepan SPD dan determinannya positif. Sebaliknya bila semua $\Delta_k\gt 0$, eliminasi tanpa pertukaran baris mempunyai pivot $d_k=\Delta_k/\Delta_{k-1}\gt 0$ (ambil $\Delta_0=1$). Faktorisasi simetris $H=LDL^T$ dari Aljabar Linear memberi

```math
h^THh=(L^Th)^TD(L^Th)=\sum_{k=1}^nd_k((L^Th)_k)^2\gt 0
```

untuk $h\ne0$, sebab $L^T$ invertibel.

Untuk definit negatif gunakan $-H$, sehingga $(-1)^k\Delta_k\gt 0$ untuk setiap $k$. Kriteria ketat ini tidak otomatis berlaku dengan mengganti semua tanda menjadi lemah: matriks $\operatorname{diag}(0,-1)$ memiliki minor terdepan nol tetapi bukan semidefinit positif.

Untuk dua variabel $H=\begin{pmatrix}a&b\\b&c\end{pmatrix}$, determinan $D=ac-b^2$.

- SPD bila $a\gt 0,D\gt 0$.
- Definit negatif bila $a\lt 0,D\gt 0$.
- Indefinit bila $D\lt 0$.
- Jika $D=0$, diperlukan pemeriksaan lain untuk fungsi, bahkan jika jenis bentuk kuadratik diketahui.

## Titik kritis, uji orde dua dan ekstrem global (CII16.10)

### Syarat perlu orde pertama

Jika $f$ terdiferensiasi pada titik interior $a$ dan memiliki ekstrem lokal di sana, fungsi satu variabel sepanjang setiap arah $g(t)=f(a+tv)$ memiliki ekstrem pada nol. Maka $\nabla f(a)^Tv=0$ untuk semua $v$, sehingga $\nabla f(a)=0$.

Titik seperti itu disebut titik stasioner atau kritis terdiferensiasi. Titik domain tempat fungsi tidak terdiferensiasi juga menjadi kandidat ekstrem; pada batas domain, argumen interior tidak berlaku.

### Uji Hessian yang rigor

Misalkan $a$ titik kritis, $f$ kelas $C^2$.

Jika Hessian SPD dengan nilai eigen minimum $\lambda\gt 0$, dari Taylor

```math
f(a+h)-f(a)\geq\frac{\lambda}{2}\|h\|^2+R(h).
```

Pilih lingkungan cukup kecil sehingga $|R(h)|\leq\lambda\|h\|^2/4$. Maka selisih positif untuk semua $h\ne0$ di lingkungan. Ini minimum lokal ketat.

Jika Hessian definit negatif, terapkan pada $-f$ dan peroleh maksimum lokal ketat.

Jika Hessian indefinit, pilih dua vektor $v,w$ dengan $v^THv\gt 0$ dan $w^THw\lt 0$. Untuk langkah $h=tv$ serta $h=tw$ cukup kecil dan $t\ne0$, tanda suku kuadratik mengalahkan galat. Maka ada nilai di atas dan di bawah $f(a)$ pada setiap lingkungan; titik itu pelana (*saddle point*).

Semidefinit tidak menentukan hasil. Ketiganya mempunyai Hessian $\operatorname{diag}(2,0)$ di nol:

```math
f_1(x,y)=x^2+y^4,\quad
f_2(x,y)=x^2-y^4,\quad
f_3(x,y)=x^2.
```

Yang pertama minimum ketat, kedua pelana, ketiga minimum tak ketat. Hessian nol juga dapat menghasilkan maksimum, minimum, pelana atau fungsi konstan.

Bila $a$ minimum lokal interior kelas $C^2$, Hessian harus semidefinit positif (restriksi setiap garis memiliki turunan kedua tak negatif); syarat ini perlu, belum cukup.

### Contoh dua titik kritis

Ambil $f(x,y)=x^3-3x+2y^2+2xy$. Gradien

```math
\nabla f=(3x^2-3+2y,\ 4y+2x).
```

Dari komponen kedua $y=-x/2$. Maka $3x^2-x-3=0$ dengan akar $x_\pm=(1\pm\sqrt{37})/6$. Hessian

```math
H=\begin{pmatrix}6x&2\\2&4\end{pmatrix},\qquad D=24x-4.
```

Pada $x_+$, $D=4\sqrt{37}\gt 0$ dan $6x_+\gt 0$: minimum lokal. Pada $x_-$, $D=-4\sqrt{37}\lt 0$: pelana. Fungsi tidak memiliki minimum global pada seluruh bidang, karena sepanjang $y=0$, $f(x,0)\to-\infty$ saat $x\to-\infty$.

### Lokal dan global

Klaim "satu-satunya titik kritis adalah minimum lokal, maka minimum global" tidak benar secara umum tanpa syarat tambahan. Contoh domain terbuka tak terhubung $U=(-2,2)\times\mathbb R\ \cup\ (3,\infty)\times\mathbb R$; tetapkan $f=x^2+y^2$ pada bagian pertama dan $f=-x$ pada bagian kedua. Hanya titik kritis nol, minimum lokal, tetapi fungsi turun tak terbatas di komponen kedua. Contoh terhubung juga tersedia: ambil $f=x^3-3x+y^2$ pada bidang dengan titik $(-1,0)$ dihapus. Domain ini terbuka dan terhubung. Satu-satunya titik kritis yang tersisa $(1,0)$ adalah minimum lokal (Hessian diagonal $(6,2)$), tetapi fungsi menuju $-\infty$ sepanjang $x\to-\infty$, $y=0$.

Untuk kuadratik $f(x)=\tfrac12 x^THx+b^Tx+c$ dengan $H$ SPD konstan, titik kritis unik $a=-H^{-1}b$. Ekspansi eksak memberi

```math
f(x)-f(a)=\tfrac12(x-a)^TH(x-a)\geq0.
```

Maka minimum global ketat. Inilah alasan benar bagi contoh kuadratik R5b hlm. 260, bukan semata-mata jumlah titik kritis.

Untuk $f$ kelas $C^2$ pada domain konveks, jika Hessian semidefinit positif di seluruh domain, restriksi setiap ruas garis memiliki turunan kedua tak negatif; ini membuktikan kekonveksan. Suatu titik kritis merupakan minimum global karena turunan sepanjang garis berawal nol dan kemudian tidak menurun. Jika Hessian SPD di setiap titik, minimum tersebut unik (jika ada). Kekonveksan tidak sendiri menjamin keberadaan minimum: $e^x$ konveks ketat tetapi tidak mencapai infimumnya di $\mathbb R$.

Pada domain kompak, kontinuitas menjamin nilai maksimum dan minimum global melalui teorema nilai ekstrem. Periksa kandidat interior serta batas, termasuk sudut dan titik tempat diferensiabilitas atau syarat reguler gagal.

## Optimasi berkendala dan Lagrange (CII16.11)

### Mengapa gradien tidak harus nol pada batas

Misalkan ingin meminimalkan $f(x,y)=x+2y$ pada lingkaran satuan. Gradien fungsi selalu $(1,2)$, tidak pernah nol. Namun pada lingkaran kompak nilai ekstrem ada. Yang harus nol adalah turunan sepanjang arah singgung yang diizinkan oleh kendala.

Jika kendala $g(x)=c$ reguler di titik kandidat $a$, maka ruang singgung adalah $\ker Dg(a)$. Bila $a$ ekstrem lokal pada kendala, $\nabla f(a)$ tegak lurus semua vektor singgung. Karena normal adalah rentang $\nabla g(a)$, ada bilangan $\lambda$ sehingga

```math
\nabla f(a)=\lambda\nabla g(a),\qquad g(a)=c.
```

Ini aturan pengali Lagrange, dinamai dari Joseph-Louis Lagrange. Pengali bukan koordinat baru dari bentuk awal; ia mengukur proporsionalitas normal.

Untuk beberapa kendala $g_i(x)=c_i$, dengan gradien bebas linear (rank penuh baris), teorema implisit memberikan ruang singgung $\ker DG(a)$. Ortogonalitas terhadap kernel berarti gradien tujuan berada di ruang baris Jacobian. Jadi

```math
\nabla f(a)=\sum_{i=1}^k\lambda_i\nabla g_i(a).
```

Syarat ini perlu untuk titik reguler, bukan otomatis cukup.

Jika kendala tidak reguler, metode bisa gagal. Contoh $g(x,y)=y^2=0$ mendefinisikan garis $y=0$. Fungsi $f(x,y)=x^2+y$ mempunyai minimum kendala pada $(0,0)$ tetapi $\nabla f=(0,1)$ dan $\nabla g=0$. Tidak ada $\lambda$ yang memenuhi persamaan. Menggunakan kembali kendala ekuivalen $y=0$ memperbaiki regularitas; tetap perlu menangani kasus singular bila tidak bisa diperbaiki.

### Contoh: elips

Maksimalkan dan minimalkan $f=x+2y$ pada $x^2+4y^2=4$. Persamaan Lagrange:

```math
1=2\lambda x,\qquad 2=8\lambda y.
```

$\lambda\ne0$, sehingga $x=2y$. Substitusi ke kendala memberi $8y^2=4$, jadi $y=\pm1/\sqrt2$, $x=\pm\sqrt2$. Nilai $f=\pm2\sqrt2$. Semua kandidat diperiksa dan elips kompak serta reguler di seluruhnya, maka ini ekstrem global.

### Kandidat batas dan sudut

Untuk $f(x,y)=x^2+y^2-2x-4y$ pada persegi $[0,3]^2$, interior memberi $(1,2)$ dengan nilai $-5$. Lengkapi kuadrat: $f=(x-1)^2+(y-2)^2-5$, jadi jelas minimum global itu.

Maksimum harus diperiksa juga di sisi: pada $x=0$ atau $3$ fungsi kuadratik konveks terhadap $y$, sehingga maksimum sisi di ujungnya. Begitu juga sisi horizontal. Nilai di $(0,0),(3,0),(0,3),(3,3)$ berturut-turut $0,3,-3,0$. Maka maksimum tiga di $(3,0)$.

### Model dengan domain fisik

**Contoh kotak terbuka.** Volume $V\gt 0$ tetap, panjang $x\gt 0$, lebar $y\gt 0$, tinggi $z=V/(xy)$. Luas bahan tanpa tutup:

```math
S(x,y)=xy+\frac{2V}{x}+\frac{2V}{y}.
```

Gradien memberi $y=2V/x^2$, $x=2V/y^2$. Kalikan masing-masing dengan $x,y$ untuk memperoleh $xy=2V/x=2V/y$, sehingga $x=y=(2V)^{1/3}$ dan $z=x/2$.

Bukti global dengan AM–GM (semua suku positif):

```math
S\geq3\sqrt[3]{xy\cdot\frac{2V}{x}\cdot\frac{2V}{y}}
=3(4V^2)^{1/3}.
```

Kesamaan tepat saat tiga suku sama, yaitu kandidat di atas. Tidak cukup hanya menyelesaikan gradien nol.

**Contoh luas segitiga dengan keliling tetap $2s$.** Untuk sisi $x,y,z$ memenuhi $x+y+z=2s$ dan ketaksamaan segitiga, formula Heron memberi luas kuadrat $s(s-x)(s-y)(s-z)$. Ketiga faktor positif dan jumlahnya $s$. AM–GM menunjukkan produk terbesar $(s/3)^3$, ketika $x=y=z=2s/3$. Pada batas degenerat luas nol. Ini menetapkan maksimum global, lebih kuat daripada sekadar memeriksa turunan di garis $x=y$.

**Contoh volume paket.** Untuk penampang persegi panjang dengan sisi $a,b\gt 0$ dan panjang $l\gt 0$, kendala panjang ditambah keliling penampang tetap $l+2a+2b=L$. Volume $lab=\tfrac14 l(2a)(2b)\leq L^3/108$ oleh AM–GM; kesamaan $l=2a=2b=L/3$. Untuk penampang lingkaran radius $r$, kendala $l+2\pi r=L$. Substitusi memberi $V=\pi r^2(L-2\pi r)$ pada $0\leq r\leq L/(2\pi)$. Turunan $2\pi r(L-3\pi r)$; nilai nol di kedua ujung dan positif di interior. Maka maksimum di $r=L/(3\pi)$, $l=L/3$, nilai $L^3/(27\pi)$. Ini contoh geometri matematis, bukan aturan pengiriman terkini.

**Contoh wadah prisma segitiga terbuka.** Penampang adalah segitiga sama kaki dengan setengah lebar mulut $a\gt 0$ dan kedalaman $b\gt 0$, panjang prisma $l\gt 0$. Luas penampang $ab$, volume $V=abl$. Wadah tidak mempunyai tutup pada sisi persegi panjang di mulut, tetapi memiliki dua ujung segitiga dan dua sisi miring.

Luas bahan adalah

```math
S=2ab+2l\sqrt{a^2+b^2}.
```

Untuk $P=ab$ tetap, $a^2+b^2\geq2P$ dengan kesamaan tepat bila $a=b$. Jadi

```math
S\geq2P+\frac{2\sqrt2V}{\sqrt P}.
```

Turunan ruas kanan terhadap $P$ adalah $2-\sqrt2 V/P^{3/2}$, negatif sebelum $P=(V/\sqrt2)^{2/3}$ dan positif sesudahnya. Pada titik itu kesamaan tercapai: $a=b=(V/\sqrt2)^{1/3}$ dan $l=\sqrt2a$. Jadi ini minimum global. Tidak diperlukan pencarian semua titik kritis multivariabel jika ketaksamaan telah menyelesaikan satu arah variasi.

**Contoh produk sinus.** Pada tiga sudut positif $x,y,z$ dengan $x+y+z=\pi$, kita ingin memaksimalkan $\sin x\sin y\sin z$. Fungsi $\log(\sin t)$ mempunyai turunan kedua $-\csc^2t\lt 0$ pada $(0,\pi)$, sehingga konkaf ketat. Ketaksamaan Jensen (atau garis singgung fungsi konkaf pada $\pi/3$) memberi

```math
\log(\sin x)+\log(\sin y)+\log(\sin z)\leq3\log(\sin(\pi/3)).
```

Eksponensiasikan: maksimum $(\sqrt3/2)^3$ hanya pada $x=y=z=\pi/3$. Batas segitiga sudut tertutup mempunyai produk nol; bila domain hanya sudut positif, nol adalah infimum yang tidak tercapai.

### Orde dua pada kendala

Bila $f,g$ kelas $C^2$ dan kandidat reguler memenuhi $\nabla f=\lambda\nabla g$, bentuk Lagrangian $\mathcal L=f-\lambda(g-c)$. Untuk kurva $\gamma$ pada kendala, dua kali turunkan $g(\gamma(t))=c$ untuk mengeliminasi suku $\gamma''$ pada turunan kedua $f(\gamma(t))$. Maka di kandidat,

```math
(f\circ\gamma)''(0)=v^T(H_f-\lambda H_g)v,\quad v=\gamma'(0).
```

Jadi bentuk Hessian Lagrangian diperiksa **hanya pada ruang singgung**. Definit positif pada semua vektor singgung nonnol menjamin minimum lokal ketat, karena parameterisasi implisit memindahkan masalah ke koordinat bebas, dan Hessian fungsi tereduksi tepat merupakan pembatasan tersebut. Definit negatif analog; bentuk indefinit pada ruang singgung menunjukkan pelana kendala. Jika semidefinit, uji tak menentukan.

Pada dimensi ruang singgung nol, titik feasible reguler terisolasi secara lokal; tidak perlu membicarakan arah nonnol yang tak ada.

### Rangkuman strategi

1. Tetapkan domain dan apakah tujuan kontinuitas/diferensiabilitas terpenuhi.
2. Jika domain kompak, gunakan keberadaan ekstrem; jika tidak kompak, analisis batas dan tak hingga.
3. Cari titik kritis interior dan periksa Hessian.
4. Cari titik reguler pada setiap kendala aktif yang relevan, menggunakan eliminasi atau Lagrange.
5. Periksa titik singular, sudut, dan ujung.
6. Bandingkan nilai atau buktikan batas global yang tercapai.

Tidak semua persamaan gradien menghasilkan maksimum atau minimum. Yang menentukan adalah perpaduan syarat perlu, uji cukup, serta wilayah yang sedang dipertimbangkan.

## Latihan bertingkat

### Invers dan implisit

1. Tentukan titik regular untuk peta $F(x,y)=(x^2+y,x-y)$.
2. Hitung turunan invers lokal dari peta nomor 1 pada citra $(1,2)$ (titik masukan).
3. Untuk $F(x,y)=(e^x+y,x+y^2)$, periksa IFT di $(0,1)$.
4. Temukan Jacobian invers peta nomor 3 di citra tersebut.
5. Jelaskan mengapa $F(x,y)=(e^x\cos y,e^x\sin y)$ dapat memiliki invers lokal di setiap titik tetapi tidak global.
6. Apakah peta $F(x,y)=(x^3,y)$ mempunyai invers kontinu di nol? Apakah invers terdiferensiasi di nol?
7. Jika $DR(h)$ bernorma $\leq1/3$ pada bola berjari-jari tiga, berapa batas radius keluaran untuk argumen kontraksi?
8. Pada kontraksi dengan $q=1/4$, $\|h_1-h_0\|=2$, tentukan batas $\|h_*-h_4\|$.
9. Buktikan bahwa jika $F$ dan $G$ saling invers lokal serta terdiferensiasi, $DG(F(a))DF(a)=I$.
10. Pada $x^2+2xy+3y^2=6$, tentukan turunan implisit di $(1,1)$.
11. Pada $e^{xy}+z^2=3$, titik $(0,2,\sqrt2)$, nyatakan $(z_x,z_y)$ melalui fungsi implisit.
12. Sistem $y_1^2+y_2=x,\ y_1-y_2^2=0$ di $(x,y_1,y_2)=(2,1,1)$. Periksa IFT implisit dan hitung $(dy_1/dx,dy_2/dx)$.

### Himpunan level dan singgung

13. Tentukan bidang singgung $x^2+3y^2+2z^2=6$ di $(1,1,1)$.
14. Tentukan garis singgung $x^2-xy+y^2=7$ di $(3,1)$.
15. Untuk $z=x^2e^y$, cari bidang singgung pada $(2,0,4)$.
16. Tentukan titik singular level $x^2-y^2=0$.
17. Apakah level $x^2+y^2=0$ di nol merupakan kurva reguler berdimensi satu?
18. Untuk $r(u,v)=(u^2+v,u-v,u+2v)$, cari normal pada $(1,0)$.
19. Pada peta nomor 18, minor mana yang memungkinkan $x$ dijadikan fungsi lokal dari $y,z$?
20. Untuk $F(x,y,z)=(x+y+z,x-y)$, cari dimensi dan basis ruang singgung level nol.
21. Pada level $x^2+y^2+z^2=9$, $x+y=1$, tentukan ruang singgung pada $(1,0,\sqrt8)$.
22. Buktikan bahwa kurva di level reguler memiliki kecepatan tegak lurus gradien, dan jelaskan bukti kebalikan lokal.

### Hessian dan Taylor

23. Hitung Hessian $f=x^2y+e^{2y}$ pada $(1,0)$.
24. Cari Taylor orde dua $f=\sin(x+2y)$ di $(0,0)$.
25. Cari Taylor orde dua $f=(1+x)e^y$ di nol.
26. Untuk $f=3x^2+2xy+5y^2$, hitung gradien dan Hessian serta tulis Taylor eksak berpusat di $(1,1)$.
27. Buktikan simetri Hessian di bawah syarat $C^2$ dengan merujuk teorema turunan parsial campuran yang sudah dipelajari; jelaskan mengapa syarat tersebut disebut.
28. Klasifikasikan matriks simetris $\begin{pmatrix}5&2\\2&1\end{pmatrix}$.
29. Klasifikasikan $\begin{pmatrix}-3&2\\2&-2\end{pmatrix}$.
30. Klasifikasikan $\begin{pmatrix}3&4\\4&3\end{pmatrix}$.
31. Klasifikasikan $\begin{pmatrix}1&-2\\-2&4\end{pmatrix}$.
32. Gunakan Sylvester untuk $H=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix}$ dan hitung pivot $D$ pada $LDL^T$.
33. Gunakan lingkaran Gershgorin untuk menunjukkan $\begin{pmatrix}6&1&-1\\1&5&2\\-1&2&7\end{pmatrix}$ SPD.
34. Berikan contoh matriks simetris yang semua minor terdepan tak negatif tetapi bukan semidefinit positif.
35. Buktikan setiap submatriks principal dari matriks SPD juga SPD.

### Ekstrem tak berkendala

36. Cari dan klasifikasi titik kritis $x^2+3y^2-4x+6y$.
37. Cari dan klasifikasi titik kritis $-2x^2-y^2+2xy+4x$.
38. Cari dan klasifikasi titik kritis $x^3-3x+y^2$.
39. Cari dan klasifikasi titik kritis $x^2-4xy+y^2$.
40. Klasifikasikan nol untuk $x^4+y^6$ dan $x^4-y^6$.
41. Klasifikasikan nol untuk $x^2+(y^2-x)^2$ ketika Hessian singular.
42. Cari minimum global $f(x,y)=e^x/x+e^y/y$ pada $x,y\gt 0$.
43. Tentukan maksimum global $f(x,y)=\sin x+\sin y$ pada $0\leq x,y\leq\pi$.
44. Buktikan minimum global $x+y/x+3/y$ untuk $x,y\gt 0$ dan titik pencapaiannya.
45. Tunjukkan bahwa Hessian SPD di setiap titik domain konveks membatasi jumlah minimum global ketat, tetapi tidak menjamin keberadaan.
46. Cari maksimum dan minimum $f=x^2+2y^2$ pada $[-1,2]\times[-2,1]$.

### Kendala

47. Ekstremkan $2x-y$ pada $x^2+y^2=5$.
48. Ekstremkan $x^2+2y^2$ pada elips $4x^2+y^2=4$.
49. Minimalkan $x^2+y^2+z^2$ dengan $x+y+z=6$ dan $x-y=2$.
50. Maksimalkan produk $xyz$ dengan $x+y+z=9$, semua nonnegatif.
51. Minimalkan luas kotak tertutup bervolume $27$ dengan sisi positif.
52. Cari area segitiga terbesar dengan keliling $18$.
53. Tunjukkan mengapa Lagrange langsung gagal untuk meminimalkan $x^2+y$ dengan kendala $y^4=0$, lalu selesaikan dengan metode lain.
54. Temukan ekstrem volume kotak dari selembar persegi panjang dengan jumlah panjang plus keliling penampang $L=12$ (penampang persegi panjang, panjang adalah dimensi bebas).
55. Untuk $f=x^2+3y^2$ dengan $x^2+y^2=1$, gunakan Hessian Lagrangian pada ruang singgung untuk klasifikasi kandidat.

## Penyelesaian latihan

1. Jacobian $\begin{pmatrix}2x&1\\1&-1\end{pmatrix}$, determinan $-2x-1$. IFT berlaku jika $x\ne-1/2$.
2. Masukan $(1,2)$ bercitra $(3,-1)$. Jacobian di sana $\begin{pmatrix}2&1\\1&-1\end{pmatrix}$, invers $\tfrac13\begin{pmatrix}1&1\\1&-2\end{pmatrix}$. Ini $DG(3,-1)$.
3. Citra $(2,1)$; Jacobian $\begin{pmatrix}e^x&1\\1&2y\end{pmatrix}$, determinan di $(0,1)$ adalah $2-1=1$, maka IFT berlaku.
4. Jacobian invers $\begin{pmatrix}2&-1\\-1&1\end{pmatrix}$.
5. Determinan $e^{2x}\gt 0$ (kolom turunan saling ortogonal, norma $e^x$). Tetapi $F(x,y+2\pi)=F(x,y)$, tidak injektif global.
6. Invers $(u^{1/3},v)$ kontinu, tetapi tidak terdiferensiasi di nol karena hasil bagi $u^{1/3}/u=u^{-2/3}$ tak terbatas.
7. $(1-q)r=(2/3)3=2$; bola keluaran terbuka radius dua.
8. Ekor geometri $\|h_*-h_4\|\leq q^4\cdot2/(1-q)=1/96$.
9. Diferensiasikan $G(F(x))=x$ menggunakan aturan rantai. Hasilnya $DG(F(a))DF(a)=I$.
10. $g_x=2x+2y=4$, $g_y=2x+6y=8$, jadi $dy/dx=-1/2$.
11. Turunan terhadap $z$ adalah $2\sqrt2$ tak nol. $F_x=ye^{xy}=2$, $F_y=xe^{xy}=0$ di titik, sehingga $z_x=-1/\sqrt2,z_y=0$.
12. Untuk $F=(y_1^2+y_2-x,y_1-y_2^2)$, blok $D_yF=\begin{pmatrix}2&1\\1&-2\end{pmatrix}$, determinan $-5$. Dari $2y_1'+y_2'=1$ dan $y_1'-2y_2'=0$, diperoleh $y_1'=2/5,y_2'=1/5$.
13. Gradien $(2,6,4)$; bidang $2(x-1)+6(y-1)+4(z-1)=0$.
14. Gradien $(5,-1)$; garis $5(x-3)-(y-1)=0$.
15. $h_x=4$, $h_y=4$ di titik; $z-4=4(x-2)+4y$.
16. Gradien $(2x,-2y)$ nol hanya di $(0,0)$, yang berada pada level.
17. Tidak. Level hanya terdiri dari titik nol, bukan grafik fungsi satu variabel pada lingkungan terbuka. Gradien nol.
18. $r_u=(2,1,1)$, $r_v=(1,-1,2)$; hasil silang $(3,-3,-3)$, nonnol.
19. Baris $y,z$ memberi matriks $\begin{pmatrix}1&-1\\1&2\end{pmatrix}$ determinan tiga, sehingga IFT berlaku.
20. Dua persamaan independen, dimensi $3-2=1$. Solusi linear $v_x=v_y$, $v_z=-2v_x$; basis $(1,1,-2)$.
21. Gradien $(2,0,2\sqrt8)$ dan $(1,1,0)$ bebas. Ruang singgung diberikan $v_x+\sqrt8 v_z=0,v_x+v_y=0$; basis $(-\sqrt8,\sqrt8,1)$.
22. Diferensiasikan $f(\gamma(t))=c$. Sebaliknya representasikan level dengan satu koordinat terikat melalui teorema implisit. Beri koordinat bebas kecepatan yang ditentukan oleh vektor dalam kernel; rumus turunan implisit memastikan koordinat terakhir persis memenuhi persamaan kernel.
23. $f_{xx}=2y$, $f_{xy}=2x$, $f_{yy}=4e^{2y}$; di $(1,0)$ diperoleh $\begin{pmatrix}0&2\\2&4\end{pmatrix}$.
24. Gradien $(1,2)$; Hessian nol di pusat, sehingga $f=x+2y+o(x^2+y^2)$.
25. $1+x+y+xy+y^2/2+o(x^2+y^2)$.
26. Gradien $(6x+2y,2x+10y)$; Hessian $\begin{pmatrix}6&2\\2&10\end{pmatrix}$. Dengan $h=x-1,k=y-1$, $f=10+8h+12k+3h^2+2hk+5k^2$.
27. Teorema Clairaut-Schwarz berlaku karena semua turunan kedua kontinu pada lingkungan titik. Ia memberi $f_{ij}=f_{ji}$; maka Hessian simetris. Jika hanya turunan campuran ada di satu titik, kesamaan belum otomatis.
28. Determinan satu dan $a=5\gt 0$; SPD.
29. Determinan dua dan $a=-3\lt 0$; definit negatif.
30. Determinan $9-16=-7$; indefinit.
31. Bentuk $(h_1-2h_2)^2$ semidefinit positif, bukan definit karena nol pada $h=(2,1)$.
32. Minor terdepan $2,5,8$, semua positif; SPD. Pivot $2,5/2,8/5$.
33. Nilai eigen real dan setiap disk Gershgorin berada pada sumbu real dengan batas kiri $6-2=4$, $5-3=2$, $7-3=4$. Semuanya positif.
34. $\operatorname{diag}(0,-1)$ punya minor terdepan nol dan nol tetapi bentuk kuadratik negatif pada $(0,1)$.
35. Letakkan vektor nonnol dari submatriks pada koordinat asal yang dipilih, beri nol pada koordinat lain. Bentuk kuadratik submatriks sama dengan bentuk kuadratik penuh dan positif.
36. Gradien nol di $(2,-1)$, Hessian diagonal $(2,6)$ SPD konstan. Minimum global $-7$.
37. Gradien $(-4x+2y+4,-2y+2x)$; solusi $(2,2)$. Hessian $\begin{pmatrix}-4&2\\2&-2\end{pmatrix}$ definit negatif. Maksimum global empat karena fungsi kuadratik dan Hessian konstan.
38. Gradien nol di $(\pm1,0)$. Hessian diagonal $(6x,2)$; $(1,0)$ minimum lokal, $(-1,0)$ pelana. Tidak ada ekstrem global pada seluruh bidang karena kubik.
39. Hessian $\begin{pmatrix}2&-4\\-4&2\end{pmatrix}$, determinan $-12$, titik kritis unik nol pelana.
40. Keduanya Hessian nol di pusat. Bentuk pertama positif kecuali nol sehingga minimum ketat; bentuk kedua positif sepanjang sumbu $x$ dan negatif sepanjang sumbu $y$, pelana.
41. Fungsi jumlah dua kuadrat, nol hanya bila $x=0$ dan $y^2=x=0$. Minimum global ketat meskipun Hessian $\operatorname{diag}(4,0)$ semidefinit.
42. Untuk $t\gt 0$, $(e^t/t)'=e^t(t-1)/t^2$, negatif sebelum satu dan positif sesudahnya. Minimum unik pada $(1,1)$ dengan nilai $2e$.
43. Setiap sinus paling besar satu, tercapai bersama pada $(\pi/2,\pi/2)$; maksimum dua. Minimum nol juga terjadi di empat sudut, karena tiap sinus tak negatif pada interval.
44. Ketiga suku positif dan produk $3$, jadi jumlah minimal $3\sqrt[3]3$ saat $x=y/x=3/y=3^{1/3}$. Maka $x=3^{1/3}, y=3^{2/3}$.
45. Sepanjang segmen antara dua titik berbeda, turunan kedua $g''(t)=h^TH_fh\gt 0$. Fungsi pembatas segmen konveks ketat; jika ada dua minimizer, nilai di tengah lebih kecil, kontradiksi. Tetapi $f(x)=e^x$ tidak mencapai minimum di seluruh $\mathbb R$.
46. Minimum nol pada $(0,0)$; maksimum dari nilai mutlak terbesar tiap koordinat adalah $2^2+2(-2)^2=12$ di $(2,-2)$.
47. Gradien $(2,-1)=2\lambda(x,y)$ memberi arah $(2,-1)$ atau lawannya. Kandidat $(2,-1)$ dan $(-2,1)$; nilai $5$ dan $-5$. Lingkaran kompak, semua kandidat telah diperiksa.
48. Gunakan $(2x,4y)=\lambda(8x,2y)$. Jika keduanya nonnol, $\lambda=1/4$ dan dua sekaligus, mustahil. Di $(\pm1,0)$ nilai satu; di $(0,\pm2)$ nilai delapan. Ini minimum/maksimum global.
49. Dari $x-y=2$ ambil $x=y+2$, lalu $z=4-2y$. Fungsi menjadi $(y+2)^2+y^2+(4-2y)^2=6y^2-12y+20$. Minimum $y=1$, $x=3,z=2$, nilai $14$.
50. AM–GM: $xyz\leq(9/3)^3=27$ jika positif; jika ada nol produk nol. Maksimum $27$ di $(3,3,3)$.
51. Luas $2(xy+yz+zx)$; tiga suku dalam kurung berproduk $(xyz)^2=729$. AM–GM memberi luas $\geq6\cdot9=54$, equality sisi sama tiga.
52. $s=9$. Heron memberi maksimum saat tiga faktor $s-x,s-y,s-z$ sama tiga, sehingga segitiga sama sisi panjang enam. Luas $\sqrt{9\cdot27}=9\sqrt3$.
53. Gradien kendala $(0,4y^3)$ nol di seluruh feasible $y=0$. Gradien tujuan $(2x,1)$ tak pernah nol, jadi persamaan Lagrange tidak menemukan kandidat. Eliminasikan $y=0$, minimalkan $x^2$; nol pada $(0,0)$.
54. Kendala $l+2a+2b=12$ dan volume $lab$. AM–GM memberi $(1/4)(12/3)^3=16$, tercapai untuk $l=4,a=b=2$.
55. Kandidat $(\pm1,0)$ dengan $\lambda=1$, Hessian Lagrangian $\operatorname{diag}(0,4)$; ruang singgung arah $y$, positif, minimum. Kandidat $(0,\pm1)$ dengan $\lambda=3$, Hessian $\operatorname{diag}(-4,0)$; ruang singgung arah $x$, negatif, maksimum. Karena lingkaran kompak, minimum satu dan maksimum tiga.

## Evaluasi mandiri

1. Untuk $F(x,y)=(2x+y^2,xy+y)$, periksa invers lokal di $(1,1)$, cari $DG$ di citra titik.
2. Buktikan IFT lokal memakai normalisasi $DH(0)=I$ dan kontraksi, termasuk rumus turunan invers.
3. Untuk $\sin(x+y)+z^2=1$ di $(0,0,1)$, buktikan adanya fungsi implisit $z=g(x,y)$ dan hitung gradien serta Hessian pada nol.
4. Tentukan bidang singgung permukaan $r(u,v)=(u^2+v,uv+u,v-u)$ pada parameter $(1,1)$; tunjukkan representasi grafik lokal dari minor tak nol.
5. Buktikan rumus Taylor multivariabel orde dua beserta batas galat dari integral sepanjang ruas.
6. Klasifikasikan semua titik kritis $f=x^3-3x+3y^2+z^2+2yz$.
7. Untuk $H=\begin{pmatrix}3&1&2\\1&2&0\\2&0&4\end{pmatrix}$, buktikan SPD dari Sylvester dan tentukan pivot.
8. Maksimalkan dan minimalkan $f(x,y)=x^2+2xy+3y^2$ pada $x^2+y^2=1$ dengan argumen nilai eigen atau Lagrange, dan cari titik pencapaian.
9. Untuk $V\gt 0$, minimalkan luas permukaan tabung lingkaran tertutup bervolume $V$. Nyatakan ukuran optimal dan alasan global.
10. Jelaskan mengapa uji Hessian semidefinit, jumlah titik kritis, dan sistem pengali Lagrange reguler masing-masing tidak memberi jaminan ekstrem global tanpa informasi tambahan. Beri tiga contoh berbeda.

## Penyelesaian evaluasi

1. Citra $(3,2)$, Jacobian $\begin{pmatrix}2&2\\1&2\end{pmatrix}$ ber-determinan dua. Jadi ada invers lokal $C^1$, dengan $DG(3,2)=\tfrac12\begin{pmatrix}2&-2\\-1&2\end{pmatrix}$.
2. Tetapkan $H(h)=DF(a)^{-1}(F(a+h)-F(a))$, $R=H-I$. Kontinuitas $DR$ dan $DR(0)=0$ memberi $\|DR\|\leq q\lt 1$ pada bola tertutup kecil. Aturan rantai dan integral garis memberi $\|R(h)-R(k)\|\leq q\|h-k\|$. Untuk $z$ di bola keluaran radius $(1-q)r$, peta $h\mapsto z-R(h)$ kontraksi diri; iterasi Cauchy memberi titik tetap unik. Ketaksamaan $\|H(h)-H(k)\|\geq(1-q)\|h-k\|$ memberi invers kontinu Lipschitz. Matriks $DH$ invertibel karena $\|DHv\|\geq(1-q)\|v\|$. Ekspansi diferensiabilitas dan batas Lipschitz memberi $Dh(z)=[DH(h(z))]^{-1}$; kontinuitas turunan mengikuti kontinuitas invers matriks. Kembalikan normalisasi untuk rumus $DG=[DF(G)]^{-1}$.
3. $F_z=2$ di titik, maka teorema implisit berlaku, dengan $g_x=g_y=-1/2$. Dari $2gg_i=-\cos(x+y)$, turunkan terhadap setiap $j$; di nol $2g_ig_j+2g g_{ij}=\sin0=0$. Maka semua entri Hessian $-1/4$.
4. Titik $(2,2,0)$. $r_u=(2,2,-1)$, $r_v=(1,1,1)$; normal $(3,-3,0)$. Bidang $x-y=0$. Minor baris $x,z$ adalah $\det\begin{pmatrix}2&1\\-1&1\end{pmatrix}=3$, maka lokal $y=h(x,z)$.
5. Ambil $g(t)=f(a+th)$. Integrasi Taylor satu variabel dengan $g''(t)=h^TH_f(a+th)h$ memberi suku tingkat nol dan satu, ditambah $\int_0^1(1-t)h^TH_f(a+th)h\,dt$. Pisahkan Hessian di $a$ sehingga koefisien orde dua $1/2$. Galat dibatasi oleh $\tfrac12\|h\|^2\sup_t\|H_f(a+th)-H_f(a)\|$ yang merupakan $o(\|h\|^2)$.
6. $f_x=3x^2-3$, $f_y=6y+2z$, $f_z=2z+2y$. Dua persamaan terakhir memberi $y=z=0$, sehingga titik $(\pm1,0,0)$. Blok Hessian $y,z$ adalah $\begin{pmatrix}6&2\\2&2\end{pmatrix}$ SPD (minor enam dan delapan). Komponen $x$ adalah $6x$. Maka $(1,0,0)$ minimum lokal ketat dan $(-1,0,0)$ pelana. Tidak global karena kubik tak terbatas pada kedua arah.
7. Minor terdepan $3,5,12$ semuanya positif, jadi SPD. Pivot $3,5/3,12/5$.
8. Matriks simetris $M=\begin{pmatrix}1&1\\1&3\end{pmatrix}$ bernilai eigen $2\pm\sqrt2$. Pada unit circle, Rayleigh quotient terletak antara nilai eigen kecil dan besar, tercapai pada vektor eigen satuan. Untuk $\lambda_\pm$, persamaan $(1-\lambda)x+y=0$ memberi $y=(1\pm\sqrt2)x$. Maka titik pencapaian masing-masing $\pm(1,1\pm\sqrt2)/\sqrt{1+(1\pm\sqrt2)^2}$; tanda dalam sesuai nilai eigen, tanda luar memberi pasangan titik antipodal. Minimum $2-\sqrt2$, maksimum $2+\sqrt2$.
9. $h=V/(\pi r^2)$, luas $S=2\pi r^2+2V/r$, $r\gt 0$. Turunan $4\pi r-2V/r^2$ nol tepat bila $r^3=V/(2\pi)$, negatif sebelum titik ini dan positif sesudahnya. Maka minimum global, $h=2r$. Kedua ujung $r\downarrow0$ dan $r\uparrow\infty$ menuju luas tak hingga.
10. Hessian semidefinit di titik tidak menentukan bahkan minimum lokal: $x^2-y^4$ memiliki Hessian semidefinit positif di pelana nol. Jumlah titik kritis tidak menjamin global: $x^3-3x+y^2$ pada bidang dengan titik pelana $(-1,0)$ dihapus memiliki hanya minimum lokal $(1,0)$, tetapi turun tak terbatas ketika $x\to-\infty$, $y=0$. Persamaan Lagrange reguler hanya syarat perlu: pada lingkaran satuan, $f=x$ memiliki kandidat $(1,0)$ dan $(-1,0)$, yang masing-masing maksimum dan minimum, sehingga kandidat saja tidak menentukan jenis atau nilai global. Perlu membandingkan semua kandidat, menangani singular dan memeriksa batas/keberadaan.

## Referensi dan batas materi

- [R5b] Philip Korman, *Lectures on Linear Algebra and its Applications*, naskah revisi 20 Agustus 2023, §7.1 hlm. 254–263, §7.2 hlm. 263–268. Hlm. 254–257: LDLᵀ, Sylvester (ditegaskan minor utama **terdepan**), negatif definit. Hlm. 257–263: Hessian, Taylor, klasifikasi, latihan matriks dan ekstrem. Pembuktian Taylor diperjelas dengan sisa yang seragam terhadap arah; alasan minimum global pada contoh sumber hlm. 260 adalah bentuk kuadratik SPD konstan, bukan sekadar keunikan titik kritis. Hlm. 263–265: IFT lokal dan aplikasi grafik parametrik, di sini diberikan pembuktian melalui kontraksi. Aturan rantai dan invers Jacobian pada latihan hlm. 267 dipakai; perubahan variabel integral hlm. 265–268 ditempatkan pada bab integral multivariabel yang sesuai.
- [R3] Silvanus P. Thompson/ Martin Gardner, *Calculus Made Easy*, Ch XVI hlm. 184–190: diferensial parsial/total, optimasi dua variabel, luas segitiga, kotak tanpa tutup, keluarga geometri dan hasil kali berkendala. Pembuktian global diperkuat melalui AM–GM, analisis batas, regularitas kendala dan Hessian; turunan satu lintasan saja tidak menggantikan analisis semua arah.
- Metode kontraksi, teorema fungsi implisit, pengali Lagrange umum, serta uji orde dua terikat disusun sebagai pengembangan rigor dari fondasi sebelumnya. Perhitungan integral ganda/tripel dan perubahan koordinat dengan faktor Jacobian absolut menyusul di bab integral multivariabel. Semua contoh dan latihan disusun mandiri.
