# Bab 12.2 — Pemetaan umum, komposisi, invers dan permutasi

**Sumber:** R1 Bab 14 §§1–3 hlm. 345–374, hingga Bab 15. Bab ini memperluas konsep fungsi ke pemetaan himpunan umum, parametrisasi, komposisi dan invers, serta permutasi dan pembuktian paritasnya. Seluruh keluarga latihan, termasuk permutasi \(J_4,J_5,J_6\), orbit dan penghitungan faktorial, dipertahankan.

## 1. Pemetaan umum dan citra: jenis input berbeda bukan masalah

| Istilah | Etimologi | Definisi |
|---|---|---|
| Pemetaan | Kiasan peta. | Aturan yang memberikan tepat satu unsur tujuan bagi tiap unsur asal. |
| Parametrisasi | Yunani *para*, di samping, dan *metron*, ukuran. | Pemetaan parameter ke titik atau objek; citranya dapat berupa kurva atau daerah. |
| Prapeta (*preimage*) | Inggris *pre-*, sebelum, dan *image*, citra. | Himpunan semua masukan yang dipetakan ke suatu himpunan tujuan. |
| Bijeksi | Latin *bi*, dua, dan *jacere*, melempar. | Pemetaan injektif sekaligus surjektif. |
| Orbit | Latin *orbita*, lintasan. | Himpunan unsur yang diperoleh dengan iterasi pemetaan yang dapat dibalik. |
| Siklus | Yunani *kyklos*, lingkaran. | Urutan unsur yang dipetakan ke unsur berikutnya dan akhirnya kembali ke awal. |
| Transposisi | Latin *transponere*, memindah posisi. | Permutasi yang hanya menukar dua label, sementara sisanya tetap. |
| Paritas | Latin *paritas*, kesamaan. | Sifat genap atau ganjil suatu jumlah. |
| Faktorial | Dari faktor. | Hasil kali bilangan bulat positif sampai \(n\): \(n!=1\cdot2\cdots n\), dengan \(0!=1\). |

Jika \(S\) dan \(T\) himpunan apa pun, pemetaan

$$
f:S\to T
$$

memberikan tepat satu nilai \(f(x)\in T\) untuk setiap \(x\in S\). Himpunan \(S\) adalah domain dan \(T\) kodomain.

R1 memakai istilah fungsi jika keluaran berupa bilangan real. Contoh

$$
f:\mathbb R^2\to\mathbb R,\qquad f(x,y)=x^2+\cos(xy)
$$

adalah fungsi dua peubah. Pemetaan \(t\mapsto(t,t^2)\) dari \(\mathbb R\) ke \(\mathbb R^2\) bukan fungsi bernilai real menurut konvensi sumber. Dalam pengertian modern keduanya tetap fungsi.

**Citra dan prapeta.** Jika \(A\subseteq S\), citra \(A\) ialah

$$
f(A)=\{f(x):x\in A\}.
$$

Ini himpunan keluaran, berbeda dari \(f(x)\) yang merupakan satu keluaran. Citra seluruh domain \(f(S)\subseteq T\) adalah jangkauan pemetaan.

Jika \(B\subseteq T\), prapetanya

$$
f^{-1}(B)=\{x\in S:f(x)\in B\}.
$$

Notasi ini tidak menuntut fungsi invers. Sebagai contoh, untuk \(f(x)=x^2\) pada real, prapeta \(\{4\}\) adalah \(\{-2,2\}\), meskipun \(f\) tidak mempunyai invers pada seluruh real. Jika invers memang ada, prapeta sebuah himpunan satu unsur sesuai dengan nilai inversnya.

Citra himpunan kosong kosong. Untuk gabungan,

$$
f(A\cup B)=f(A)\cup f(B).
$$

Untuk irisan, yang dijamin adalah

$$
f(A\cap B)\subseteq f(A)\cap f(B).
$$

Kesamaan berlaku jika pemetaan injektif. Contoh perbedaan: pada \(f(x)=x^2\), ambil \(A=\{-1\},B=\{1\}\). Citra irisan kosong, tetapi irisan citra memuat 1.

**Pemetaan parameter ke garis dan lingkaran.** Jika vektor arah \(A\ne0\),

$$
t\mapsto P+tA
$$

dengan \(t\in\mathbb R\) mempunyai citra seluruh garis melalui \(P\) dengan arah \(A\). Jika \(t\in[0,1]\), citranya hanya ruas garis; jika \(t\ge0\), berupa sinar.

Pemetaan \(\theta\mapsto(\cos\theta,\sin\theta)\) mempunyai citra lingkaran satuan. Karena periodik, ia tidak injektif pada seluruh real. Membatasi \(\theta\in[0,2\pi)\) membuatnya bijektif ke lingkaran tersebut. Pemetaan \(\theta\mapsto(\cos2\theta,\sin2\theta)\) mempunyai citra sama, tetapi berputar dua kali saat \(\theta\) menelusuri interval itu.

Untuk radius \(r>0\), pemetaan \((r\cos\theta,r\sin\theta)\) memberi lingkaran berjari-jari \(r\). Jika radius juga berubah, citra dapat berupa daerah. Peregangan berbeda pada kedua sumbu, \((a\cos\theta,b\sin\theta)\) untuk \(a,b>0\), memberi elips; membagi koordinat dengan \(a,b\) mengembalikannya ke lingkaran satuan.

**Kurva dengan parameter lain.** Ambil \(t\mapsto(t^2,t^3)\).

$$
x=t^2\ge0,\qquad y=t^3\quad\Longrightarrow\quad y^2=x^3.
$$

Sebaliknya, untuk \(x>0,y^2=x^3\), pilih \(t=y/x\). Substitusikan untuk memperoleh \(t^2=x,t^3=y\). Titik asal diperoleh dari \(t=0\). Dengan demikian persamaan dan syarat \(x\ge0\) benar-benar mencakup seluruh citra.

Kurva ini mempunyai ujung runcing dan bukan parabola. Saat \(t<0\) bergerak menuju nol, \(x=t^2\) mengecil. R1 hlm. 346 menyatakan \(x\) meningkat bersama \(t\); yang tepat adalah meningkat bersama \(\lvert t\rvert\), tidak pada seluruh real.

Keluarga lain:

- \(t\mapsto(1-t^2,t)\) memberi seluruh parabola menyamping \(x=1-y^2\), karena \(t=y\) dapat bernilai sembarang real.
- \(t\mapsto(t^2,t^4)\) memberi \(y=x^2\) dengan \(x\ge0\), hanya separuh kanan parabola. Sebaliknya pilih \(t=\sqrt{x}\).
- \(t\mapsto(t^4,t^8)\) juga memberi separuh kanan parabola tersebut.
- \(t\mapsto(t^2,-t^4)\) memberi separuh kanan parabola \(y=-x^2\).

Persamaan yang diperoleh dengan menghapus parameter harus disertai syarat domain. Periksa juga arah balik: apakah setiap titik yang memenuhi persamaan dan syarat memiliki parameter yang sah?

![Kurva berparameter dan daerah polar](assets/mapping-parameters.svg)

**Contoh lintasan koordinat hipotetis.** Misalkan suatu titik animasi memiliki

$$
x(t)=ct,\qquad y(t)=h-at^2,
$$

dengan \(h,a,c>0\) dan \(0\le t\le\sqrt{h/a}\). Jika tinggi tertentu \(q\) diketahui, dengan \(0\le q\le h\), selesaikan

$$
q=h-at^2,\qquad t=\sqrt{\frac{h-q}{a}}.
$$

Saat mencapai \(y=0\), waktu \(t_0=\sqrt{h/a}\). Titiknya \((c\sqrt{h/a},0)\). Jarak terhadap titik asal pada saat itu \(c\sqrt{h/a}\) karena koordinat vertikal nol dan koordinat horizontal positif.

Untuk menghapus parameter, gunakan \(t=x/c\):

$$
y=h-\frac a{c^2}x^2,\qquad 0\le x\le c\sqrt{h/a}.
$$

Ini bagian parabola, bukan seluruh parabola. Contoh \(c=4,h=18,a=2\) memberi \(t_0=3\) dan \(x_0=12\). Saat tinggi 10, \(t=2\).

Sumber hlm. 347 memakai setengah percepatan gravitasi dan satuan kaki/detik. Dalam model ideal dengan percepatan gravitasi konstan, tanpa hambatan dan kecepatan awal vertikal nol, \(a=g/2\). Kita mempelajari parametrisasi titik hipotetis, bukan penargetan objek.

Untuk keluarga kurva lain, misalkan \(x=ct,\ y=h-at^3\) dengan \(t\ge0\). Pada contoh \(c=2,h=16,a=2\), penghapusan parameter memberi

$$
y=16-\frac{x^3}{4},\qquad x\ge0.
$$

Titik saat \(y=0\) ialah \((4,0)\), karena \(t=\sqrt[3]8=2\). Jika titik berada \(d\) satuan di bawah sumbu, berarti \(y=-d\), bukan \(d\). Maka

$$
t=\sqrt[3]{\frac{h+d}{a}}.
$$

Untuk \(d=2,5,7\), waktu masing-masing \(\sqrt[3]9,\sqrt[3]{21/2},\sqrt[3]{23/2}\). Jarak Euclidean dari titik asal kemudian \(\sqrt{x^2+d^2}\), bukan sekadar koordinat horizontal. R1 hlm. 349 memberikan hukum lintasan tertentu; rumus di sini dianggap model, bukan diturunkan dari hukum magnet.

**Pemetaan polar.** Definisikan

$$
F(r,\theta)=(r\cos\theta,r\sin\theta).
$$

Untuk \(r\ge0,\ 0\le\theta<2\pi\), setiap titik bukan nol memiliki pasangan polar unik. Titik asal dapat diwakili setiap sudut dengan radius nol. Jika radius negatif diizinkan, pasangan \((r,\theta)\) dengan \(r<0\) setara dengan \((-r,\theta+\pi)\).

Persegi panjang parameter \(r_1\le r\le r_2,\ \theta_1\le\theta\le\theta_2\), dengan \(0\le r_1<r_2\), dan \(0\le\theta_1<\theta_2\le2\pi\), dipetakan ke juring cincin yang dibatasi dua lingkaran dan dua sinar. Jika \(r_1=0\), daerahnya juring penuh dari pusat. Jika sudut mencakup \([0,2\pi]\) dan \(r_1>0\), daerahnya seluruh cincin; kedua ujung sudut memberi sinar yang sama. Sudut \([0,\pi/2]\) memberi juring di kuadran pertama.

Luas juring cincin:

$$
A=\tfrac12(r_2^2-r_1^2)(\theta_2-\theta_1),
$$

dengan sudut dalam radian. Contoh \(r_1=2,r_2=4,\theta_1=\pi/6,\theta_2=2\pi/3\) memberi luas \(3\pi\); daerahnya melintasi sumbu \(y\).

R1 hlm. 350 memberikan pemetaan

$$
H(x,y)=(2^y\cos x,2^y\sin x).
$$

Jika \(y=c\) tetap dan \(x\) bebas, citranya lingkaran radius \(2^c\). Contoh \(c=3\) memberi radius 8; \(c=-4\) memberi \(1/16\).

Jika \(x=\theta\) tetap dan \(y\) bebas, radius dapat bernilai setiap bilangan positif. Citranya sinar berarah \(\theta\), tetapi **tidak termasuk titik asal**. Contoh \(x=\pi/4\) memberi diagonal kuadran pertama, \(x=\pi/3\) memberi sinar dengan rasio \(v/u=\sqrt3\), \(x=-3\pi/2\) searah sumbu \(y\) positif, dan \(x=4\pi/3\) di kuadran ketiga. Huruf \(x,y\) adalah parameter sudut dan eksponen, bukan koordinat tujuan.

Seluruh citranya bidang tanpa titik asal: setiap titik bukan nol mempunyai radius \(r>0\) dan sudut \(\theta\); pilih \(y=\log_2 r,x=\theta\).

Pemetaan jarak terhadap titik tetap \(P\) ialah \(d_P(X)=d(X,P)\), dari bidang ke bilangan nonnegatif. Prapeta \(\{r\}\) adalah lingkaran radius \(r\) untuk \(r>0\) (titik \(P\) untuk \(r=0\)); prapeta \([0,r]\) adalah cakram tertutup. Contoh \(d_{(2,-1)}((5,3))=5\).

Contoh fungsi lain \(f(x,y)=x^2+\cos(xy)\) memberi \(f(2,\pi/2)=4+\cos\pi=3\). Hubungan suhu \(T(t)\) bergantung pada waktu. Semua contoh menunjukkan bahwa jenis atau dimensi tujuan tidak harus sama dengan jenis atau dimensi asal.

## 2. Komposisi dan invers dengan domain/kodomain

Misalkan \(f:S\to T\) dan \(g:U\to V\). Jika \(T\subseteq U\) (atau cukup \(f(S)\subseteq U\)), keluaran \(f\) selalu merupakan masukan yang sah bagi \(g\). Komposisinya

$$
(g\circ f)(x)=g(f(x)).
$$

Jika syarat gagal, domain komposisi dibatasi menjadi

$$
S'=\{x\in S:f(x)\in U\}.
$$

Jangan menetapkan domain semula secara otomatis.

Contoh \(f(x)=3x-2\) dan \(g(u)=1/\cos u\). Karena \(g\) tidak terdefinisi pada \(u=\pi/2+k\pi,\ k\in\mathbb Z\),

$$
(g\circ f)(x)=\frac1{\cos(3x-2)}
$$

dengan pengecualian

$$
x\ne\frac{2+\pi/2+k\pi}{3}.
$$

Jika \(f(x)=x^2\) dan \(g(x)=\sin x\), komposisi \(g\circ f=\sin(x^2)\), sedangkan \(f\circ g=\sin^2 x\). Urutan penting.

Pemetaan identitas \(I_S\) membiarkan setiap unsur \(S\) tetap. Untuk \(f:S\to T\), berlaku \(f\circ I_S=f=I_T\circ f\). Hati-hati bahwa identitas melekat pada himpunan yang sesuai.

Komposisi bersifat asosiatif:

$$
h\circ(g\circ f)=(h\circ g)\circ f.
$$

Kedua ruas memberi \(h(g(f(x)))\) pada setiap masukan jika domain dan kodomainnya cocok.

**Pemetaan invers.** Invers \(g:T\to S\) dari \(f:S\to T\) harus memenuhi kedua identitas:

$$
g\circ f=I_S,\qquad f\circ g=I_T.
$$

Jika invers ada, maka pemetaan injektif: dari \(f(x)=f(y)\), terapkan \(g\) untuk memperoleh \(x=y\). Ia juga surjektif: untuk setiap \(z\in T\), \(f(g(z))=z\) membuktikan \(z\) tercapai.

Sebaliknya, jika \(f\) injektif dan surjektif, setiap \(z\in T\) mempunyai tepat satu prapeta \(x\in S\). Definisikan \(g(z)=x\); kedua identitas terpenuhi. Invers unik: jika \(g\) dan \(h\) keduanya invers,

$$
g=g\circ I_T=g\circ(f\circ h)=(g\circ f)\circ h=h.
$$

Contoh fungsi kuadrat pada seluruh real tidak injektif. Jika domain dan kodomainnya \([0,\infty)\), ia bijektif, dengan invers akar kuadrat utama. Hal yang sama untuk domain/kodomain \((0,\infty)\). Eksponensial \(a^x\), \(a>0,a\ne1\), bijektif dari real ke \((0,\infty)\), dengan invers logaritma. Jika kodomainnya seluruh real, ia tidak surjektif.

**Contoh invers pemetaan koordinat.** Dilatasi campuran

$$
F_{a,b}(x,y)=(ax,by)
$$

mempunyai invers \((u,v)\mapsto(u/a,v/b)\) ketika \(a,b\ne0\). Jika salah satu koefisien nol, koordinat asal yang berbeda akan mempunyai citra sama, sehingga tidak injektif.

Untuk \(f(x,y)=(2x+y,x-3y)\), tulis keluaran \(u=2x+y,\ v=x-3y\). Eliminasi:

$$
u-2v=7y,\qquad y=\frac{u-2v}7.
$$

Substitusikan untuk memperoleh \(x=(3u+v)/7\). Jadi

$$
f^{-1}(u,v)=\left(\frac{3u+v}7,\frac{u-2v}7\right).
$$

Kedua komposisi dengan \(f\) mengembalikan koordinat semula.

Secara umum, jika \(u=ax+by,\ v=cx+dy\), tulis \(D=ad-bc\). Bila \(D\ne0\), eliminasi memberi

$$
x=\frac{du-bv}{D},\qquad y=\frac{-cu+av}{D}.
$$

Jika \(D=0\) dan baris pertama bukan nol, vektor bukan nol \((b,-a)\) dipetakan ke \((0,0)\), sebab \(ab-ba=0\) dan \(cb-da=-D=0\). Jika baris pertama nol, gunakan vektor tegak lurus baris kedua yang bukan nol. Jika kedua baris nol, setiap vektor dipetakan ke nol. Dalam semua kasus \(D=0\) pemetaan tidak injektif, sehingga tidak mempunyai invers.

**Pencoretan dalam komposisi.** Jika \(h\circ f=h\circ g\) dan \(h\) injektif, hasilnya \(f=g\); bila invers tersedia, terapkan invers kiri. Jika \(f\circ h=g\circ h\), pencoretan kanan memerlukan \(h\) surjektif agar setiap masukan \(f,g\) tercapai.

Invers komposisi membalik urutan:

$$
(f\circ g)^{-1}=g^{-1}\circ f^{-1}.
$$

Buktikan dengan mengomposisikan kedua arah dan menghapus pasangan invers yang berdekatan. Untuk banyak pemetaan urutannya dibalik seluruhnya. Jika \(f_i^2=I\) (involusi) dan \(f_1\circ\cdots\circ f_m\circ f=I\), maka \(f=f_m\circ\cdots\circ f_1\). Jangan menukar pemetaan yang tidak komutatif.

## 3. Iteration of self-mappings, powers and identities

Pangkat pemetaan adalah komposisi berulang. Untuk \(f:S\to S\), \(f^k\) berarti \(f\) dikomposisikan \(k\) kali, sedangkan \(f^0=I_S\).

$$
f^2(x)=f(f(x)).
$$

Ini **bukan** kuadrat nilai \((f(x))^2\). Contoh \(f(x)=x+3\): setelah \(k\) langkah, \(f^k(x)=x+3k\); inversnya \(f^{-1}(x)=x-3\). Karena itu \(f^{-k}(x)=x-3k\). Untuk translasi vektor \(F(X)=X+A\), berlaku \(F^k(X)=X+kA\) untuk bilangan bulat \(k\).

Contoh \(f(x)=x^3\):

$$
f^2(x)=x^9,\qquad f^3(x)=x^{27},\qquad f^k(x)=x^{3^k}\ (k\ge0).
$$

Untuk \(k>0\), \(f^{-k}(x)\) adalah akar berindeks \(3^k\), sah pada semua real karena indeks ganjil. Gunakan notasi akar; pangkat rasional negatif untuk basis negatif membutuhkan konvensi domain yang cermat.

Jika \(m,n\ge0\), sifat asosiatif memberi

$$
f^{m+n}=f^m\circ f^n.
$$

Jika \(f\) dapat dibalik, definisikan \(f^{-k}=(f^{-1})^k\). Dari \(f\circ f^{-1}=I\), dan jika \(f^k\circ f^{-k}=I\), maka

$$
f^{k+1}\circ f^{-(k+1)}=f\circ I\circ f^{-1}=I.
$$

Pembuktian arah sebaliknya sama. Ini membenarkan pencoretan pangkat berlawanan dan hukum pangkat bulat untuk pemetaan dapat dibalik.

Jika \(f^m=f^n\), komposisikan dengan \(f^{-n}\) sehingga \(f^{m-n}=I\). Contoh \(f^4=f\) memberi \(f^3=I\), belum tentu \(f=I\); siklus tiga akan menjadi contoh.

Jika \(f^3=f^5=I\), diperoleh \(f^2=I\) dari selisih eksponen. Menghapus \(f^2\) dari \(f^3\) memberi \(f=I\). Jika \(f^4=f^{11}=I\), ulangi pengurangan eksponen seperti algoritme Euclid hingga FPB 1, sehingga \(f=I\). Jika \(f^n=I\) untuk \(n\ge1\), inversnya \(f^{n-1}\).

Untuk dua pemetaan invertibel yang saling komutatif (\(fg=gf\)), pangkat bulat keduanya juga komutatif. Kita boleh mengumpulkan faktor dan menambah eksponennya. Contoh:

$$
f^3g^2f^{-2}f^5g^{-5}=f^6g^{-3}
$$

$$
f^4g^5f^{-5}g^{-7}g^2f^2=f.
$$

Pengelompokan ini tidak berlaku jika pemetaan tidak komutatif.

**Involusi dan contoh sangkalan.** Jika \(f^2=g^2=I\) dan \(fg=gf\),

$$
(fg)^2=fgfg=f^2g^2=I.
$$

Jadi \((fg)^n=I\) jika \(n\) genap dan \(fg\) jika \(n\) ganjil, termasuk pangkat bulat negatif. R1 hlm. 359 latihan 10 meminta pembuktian \((fg)^3=I\), tetapi ini tidak benar secara umum. Ambil himpunan \(\{1,2\}\); \(f\) menukar kedua unsur dan \(g=I\). Keduanya komutatif dan kuadratnya identitas, namun \(fg=f\ne I\). Kubiknya tetap \(f\ne I\). Yang benar secara umum adalah \((fg)^3=fg\), dan baru menjadi \(I\) bila \(fg=I\).

## 4. Permutations: representation, product and inverse

**Permutasi** adalah bijeksi pada himpunan hingga. Ambil \(J_n=\{1,2,\ldots,n\}\). Pemetaan injektif \(J_n\to J_n\) otomatis surjektif, karena \(n\) keluaran berbeda harus mengisi seluruh \(n\) label.

Tuliskan permutasi dengan daftar keluaran

$$
\sigma=[\sigma(1),\sigma(2),\ldots,\sigma(n)].
$$

Misalnya pada \(J_4\), \(\sigma=[2,4,1,3]\) berarti \(1\mapsto2,\ 2\mapsto4,\ 3\mapsto1,\ 4\mapsto3\). Daftar \([2,2,1,3]\) bukan permutasi karena keluaran 2 berulang. Identitas adalah \([1,2,3,4]\).

**Perkalian berarti komposisi.** Dengan konvensi \(\sigma\tau=\sigma\circ\tau\), kerjakan \(\tau\) dahulu, baru \(\sigma\). Contoh

$$
\sigma=[2,3,1,4],\qquad \tau=[1,4,3,2].
$$

| Masukan \(i\) | \(\tau(i)\) | \(\sigma(\tau(i))\) | \(\tau(\sigma(i))\) |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 4 |
| 2 | 4 | 4 | 3 |
| 3 | 3 | 1 | 1 |
| 4 | 2 | 3 | 2 |

Hasil \(\sigma\tau=[2,4,1,3]\), sedangkan \(\tau\sigma=[4,3,1,2]\). Urutan perkalian berpengaruh. Jangan menggabung daftar atau mengalikan angka pada posisi yang sama.

Untuk invers, \(\sigma^{-1}(j)=i\) jika \(\sigma(i)=j\). Letakkan indeks asal \(i\) pada posisi keluaran \(\sigma(i)\). Contoh \([2,4,1,3]^{-1}=[3,1,4,2]\), yang bila dikomposisikan kedua arah memberi identitas.

**Transposisi.** Lambang \((a\ b)\) menukar tepat dua label berbeda \(a,b\), sisanya tetap. Kuadratnya identitas dan inversnya dirinya sendiri. R1 menggunakan kurung siku untuk siklus; di sini gunakan kurung biasa agar tidak rancu dengan daftar keluaran seluruh permutasi.

Setiap permutasi dapat dinyatakan sebagai hasil kali transposisi. Berikut cara membuktikannya.

- **Langkah 1.** Jika \(\sigma(n)=k\ne n\), kalikan di kiri dengan \(\tau_n=(n\ k)\). Hasil sekarang menetapkan label \(n\).
- **Langkah 2.** Karena pemetaan injektif, label sisanya dipetakan dalam \(J_{n-1}\).
- **Langkah 3.** Lakukan hal yang sama untuk \(n-1,n-2,\ldots,1\), tanpa mengganggu label yang sudah tetap.
- **Langkah 4.** Jika label sudah tetap, langkah itu cukup menggunakan identitas.

Hasil akhir \(\tau_1\cdots\tau_n\sigma=I\). Balikkan urutan dan gunakan fakta bahwa setiap transposisi adalah invers dirinya:

$$
\sigma=\tau_n\cdots\tau_1.
$$

Contoh \(\sigma=[4,1,3,2]\). Label 4 dipetakan ke 2, sehingga \(\tau_4=(4\ 2)\). Setelah perkalian kiri, daftar menjadi \([2,1,3,4]\). Label 3 sudah tetap. Gunakan \(\tau_2=(2\ 1)\) untuk mendapatkan identitas. Maka

$$
\sigma=(4\ 2)(2\ 1).
$$

Faktorisasi ini tidak unik. Kita dapat menyisipkan \(\tau\tau=I\) dan menambah dua faktor tanpa mengubah permutasi. Apakah genap/ganjil banyak faktor tetap unik? Itu akan dibuktikan pada §6.

## 5. Orbit/cycle decomposition, periods

**Orbit dan periode.** Pilih suatu label \(i\) dan ikuti urutan \(i,\sigma(i),\sigma^2(i),\ldots\). Karena hanya ada \(n\) label, suatu unsur akhirnya berulang.

Jika \(\sigma^r(i)=\sigma^s(i)\) untuk \(r<s\), terapkan \(\sigma^{-r}\), sehingga \(\sigma^{s-r}(i)=i\). Ambil bilangan positif terkecil \(k\) yang memenuhi \(\sigma^k(i)=i\). Bilangan \(k\) adalah periode label itu. Unsur sebelum kembali ke \(i\) semuanya berbeda; jika ada pengulangan lebih awal, terdapat periode positif yang lebih kecil.

Orbitnya adalah \(\{i,\sigma(i),\ldots,\sigma^{k-1}(i)\}\). Siklus

$$
(i\ \sigma(i)\ \cdots\ \sigma^{k-1}(i))
$$

menunjukkan bahwa setiap label dikirim ke label sesudahnya dan label terakhir kembali ke awal. Mengganti titik awal siklus tidak mengubah pemetaan, tetapi membalik arah biasanya menghasilkan invers yang berbeda. Label tetap mempunyai periode satu.

**Orbit sama atau saling lepas.** Jika \(\sigma^r(a)=\sigma^s(b)\), maka \(a=\sigma^{s-r}(b)\). Karena pemetaan invertibel, seluruh iterasi \(a\) merupakan unsur orbit \(b\) dan sebaliknya. Jadi kedua orbit sama. Jika tidak memiliki unsur bersama, keduanya saling lepas.

Setiap permutasi karenanya merupakan hasil kali siklus-siklus saling lepas. Siklus dengan orbit berbeda komutatif karena bertindak pada himpunan label yang berbeda. Urutan di dalam satu siklus tetap penting.

Contoh

$$
[3,5,1,6,2,4,7]=(1\ 3)(2\ 5)(4\ 6)(7).
$$

Tiga siklus panjang dua dan label 7 tetap. Contoh lain:

$$
[2,3,1,5,6,4,7]=(1\ 2\ 3)(4\ 5\ 6)(7).
$$

Orde permutasi ialah bilangan positif terkecil \(m\) yang membuat \(\sigma^m=I\). Karena setiap label dalam siklus panjang \(k\) kembali setelah kelipatan \(k\), orde merupakan KPK semua panjang siklus, termasuk panjang satu. Siklus panjang 2 dan 3 memberi orde 6; identitas hanya mempunyai siklus panjang satu, sehingga orde 1.

**Memecah satu siklus menjadi transposisi.** Siklus panjang \(k\) dapat ditulis sebagai

$$
(a_1\ a_2\ \cdots\ a_k)=(a_1\ a_k)(a_1\ a_{k-1})\cdots(a_1\ a_2).
$$

Kerjakan dari kanan dan periksa: \(a_1\to a_2,\ a_j\to a_{j+1}\), dan \(a_k\to a_1\). Ada \(k-1\) faktor. Contoh \((1\ 4\ 2\ 6)=(1\ 6)(1\ 2)(1\ 4)\).

Jika permutasi pada \(n\) label memiliki \(c\) siklus saling lepas, termasuk titik tetap, metode ini memberikan \(\sum_i(k_i-1)=n-c\) transposisi.

![Pemecahan dan penggabungan siklus](assets/permutation-cycles.svg)

## 6. Sign theorem and split/merge proof

Tujuan kita adalah membuktikan bahwa seluruh faktorisasi transposisi dari permutasi yang sama memiliki paritas sama. Jangan mengasumsikan hal ini hanya dari contoh.

Ambil transposisi \(\tau=(a\ b)\) dan kalikan \(\sigma\) di kiri: \(\tau\sigma\). Pemetaan ini hanya mengubah dua anak panah: yang tadinya menuju \(a\) kini menuju \(b\), dan yang tadinya menuju \(b\) kini menuju \(a\). Ada dua kasus.

**Kasus satu: \(a,b\) berada dalam siklus sama.** Tulis siklus itu sebagai

$$
(a\ u_1\ \cdots\ u_r\ b\ v_1\ \cdots\ v_s).
$$

Salah satu daftar \(u\) atau \(v\) boleh kosong. Pendahulu \(b\) sekarang menunjuk \(a\), sedangkan pendahulu \(a\) sekarang menunjuk \(b\). Siklus semula terpisah menjadi

$$
(a\ u_1\ \cdots\ u_r)(b\ v_1\ \cdots\ v_s).
$$

Siklus lain tidak berubah, dan jumlah siklus bertambah satu.

Contoh \(\sigma=(1\ 2\ 3\ 4\ 5)\), \(\tau=(2\ 5)\). Panah \(1\to2\) berubah menjadi \(1\to5\); panah \(4\to5\) berubah menjadi \(4\to2\). Hasil \((1\ 5)(2\ 3\ 4)\), dari satu menjadi dua siklus.

**Kasus dua: \(a,b\) berada dalam siklus berbeda.** Tulis keduanya

$$
(a\ u_1\ \cdots\ u_r)(b\ v_1\ \cdots\ v_s).
$$

Setelah panah penutup ditukar, siklus pertama masuk ke yang kedua, lalu kembali ke awal. Hasil:

$$
(a\ u_1\ \cdots\ u_r\ b\ v_1\ \cdots\ v_s).
$$

Jumlah siklus berkurang satu. Kasus daftar kosong, yaitu label tetap, juga sah.

Contoh \(\sigma=(1\ 2)(3\ 4\ 5)\), \(\tau=(1\ 3)\) memberi \(\tau\sigma=(1\ 2\ 3\ 4\ 5)\), dari dua menjadi satu siklus.

**Kesimpulan paritas.** Setiap perkalian kiri dengan transposisi mengubah jumlah siklus tepat \(+1\) atau \(-1\). Identitas pada \(n\) label mempunyai \(n\) siklus satu unsur.

Jika \(\sigma=\tau_1\cdots\tau_m\), mulai dari identitas, kalikan \(\tau_m\) dahulu, kemudian faktor-faktor berikutnya dari kanan ke kiri. Setelah \(m\) langkah, jumlah siklus \(c\) memenuhi

$$
c-n\equiv m\pmod2,
$$

karena \(+1\) dan \(-1\) sama-sama kongruen dengan 1 modulo 2. Maka

$$
m\equiv n-c\pmod2.
$$

Nilai \(m\) dapat berbeda menurut faktorisasi, tetapi paritasnya hanya ditentukan oleh \(n,c\), bukan pilihan faktorisasi. Definisikan tanda permutasi:

$$
\operatorname{sgn}\sigma=(-1)^m=(-1)^{n-c}.
$$

Tanda +1 berarti genap dan −1 berarti ganjil. Identitas genap; transposisi ganjil. Perkalian menggabungkan daftar faktor, sehingga tanda hasil kali merupakan perkalian tanda. Invers membalik urutan transposisi tetapi tidak mengubah jumlahnya, sehingga tandanya tetap.

Contoh \(\sigma=(1\ 5\ 2)(3\ 4)(6)\) pada \(J_6\). Ada tiga siklus, maka \(n-c=3\) ganjil dan tanda −1. Faktorisasi transposisinya \((1\ 2)(1\ 5)(3\ 4)\), juga tiga faktor.

**Pemeriksaan alternatif melalui inversi.** Pada daftar keluaran, inversi adalah pasangan posisi \(i<j\) dengan \(\sigma(i)>\sigma(j)\). Pertukaran dua keluaran berdampingan mengubah tepat satu paritas inversi. Transposisi nilai dengan jarak posisi \(d\) dapat dibentuk dari \(2d-1\) pertukaran berdampingan, bilangan ganjil. Dari identitas yang tidak memiliki inversi, diperoleh

$$
\operatorname{sgn}\sigma=(-1)^{\#\text{inversi}}.
$$

Ini cara pemeriksaan tambahan, bukan pengganti bukti pemecahan/penggabungan siklus di atas.

**Menghitung permutasi.** Ada \(n!\) permutasi pada \(J_n\): pilih keluaran label 1 dari \(n\) pilihan, keluaran label 2 dari \(n-1\) pilihan tersisa, dan seterusnya hingga pilihan terakhir.

R1 meminta juga bukti induksi dengan transposisi. Asumsikan \(J_n\) memiliki \(n!\) permutasi. Perluas masing-masing dengan menetapkan label \(n+1\). Setiap permutasi \(\pi\) pada \(J_{n+1}\) mempunyai \(\pi(n+1)=k\). Jika \(k\ne n+1\), perkalian kiri \((k\ n+1)\) membuat label \(n+1\) tetap, sehingga hasilnya salah satu perluasan \(\sigma\). Jika \(k=n+1\), gunakan identitas.

Maka setiap \(\pi\) unik berbentuk \(\tau_k\sigma\), dengan \(n+1\) pilihan \(\tau_k\) dan \(n!\) pilihan \(\sigma\). Jika \(k\) berbeda, citra \(n+1\) berbeda; jika \(k\) sama, pencoretan memberi bahwa dua \(\sigma\) berbeda menghasilkan permutasi berbeda. Jadi

$$
\lvert S_{n+1}\rvert=(n+1)\lvert S_n\rvert=(n+1)!.
$$

Basis \(n=1\) memiliki satu permutasi. Untuk \(n=0\), satu bijeksi kosong menurut konvensi \(0!=1\).

Untuk \(n\ge2\), pilih satu transposisi tetap \(\tau\). Pemetaan \(\sigma\mapsto\tau\sigma\) membalik tanda dan memiliki invers yang sama. Maka permutasi genap dan ganjil sama banyak, masing-masing \(n!/2\). Untuk \(n=1\), satu-satunya permutasi adalah identitas genap.

## 7. Latihan bertingkat

1. Permutasi \(\sigma =[2,4,1,3] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
2. Permutasi \(\sigma =[1,2,3,4] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
3. Permutasi \(\sigma =[3,4,2,1] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
4. Permutasi \(\sigma =[3,4,1,2] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
5. Permutasi \(\sigma =[2,1,4,3] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
6. Permutasi \(\sigma =[2,3,4,1] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
7. Permutasi \(\sigma =[1,3,2,4] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
8. Permutasi \(\sigma =[2,4,3,1] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
9. Permutasi \(\sigma =[1,4,3,2] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
10. Permutasi \(\sigma =[4,1,2,3] J_{4}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
11. Permutasi \(\sigma =[4,1,2,5,3] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
12. Permutasi \(\sigma =[2,4,5,3,1] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
13. Permutasi \(\sigma =[5,4,1,3,2] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
14. Permutasi \(\sigma =[4,1,5,3,2] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
15. Permutasi \(\sigma =[2,1,5,3,4] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
16. Permutasi \(\sigma =[5,1,4,3,2] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
17. Permutasi \(\sigma =[4,1,2,3,5] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
18. Permutasi \(\sigma =[2,4,1,3,5] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
19. Permutasi \(\sigma =[2,4,1,5,3] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
20. Permutasi \(\sigma =[2,5,4,3,1] J_{5}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
21. Permutasi \(\sigma =[1,5,3,2,4,6] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
22. Permutasi \(\sigma =[3,6,2,1,4,5] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
23. Permutasi \(\sigma =[3,6,5,4,1,2] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
24. Permutasi \(\sigma =[2,5,4,3,6,1] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
25. Permutasi \(\sigma =[1,6,3,2,5,4] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
26. Permutasi \(\sigma =[6,4,3,1,2,5] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
27. Permutasi \(\sigma =[3,2,1,4,5,6] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
28. Permutasi \(\sigma =[6,4,1,3,2,5] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
29. Permutasi \(\sigma =[1,6,5,2,3,4] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
30. Permutasi \(\sigma =[2,4,5,6,3,1] J_{6}\): tuliskan faktorisasi transposisi, invers, siklus saling lepas, tanda dan orde.
31. Diberikan \(\sigma =[2,3,1],\tau =[2,1,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
32. Diberikan \(\sigma =[2,3,1],\tau =[2,1,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
33. Diberikan \(\sigma =[3,1,2],\tau =[2,3,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
34. Diberikan \(\sigma =[2,3,1],\tau =[2,3,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
35. Diberikan \(\sigma =[2,3,1],\tau =[2,3,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
36. Diberikan \(\sigma =[1,4,3,2],\tau =[2,1,4,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
37. Diberikan \(\sigma =[3,2,1,4],\tau =[2,3,4,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
38. Diberikan \(\sigma =[3,4,1,2],\tau =[4,1,2,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
39. Diberikan \(\sigma =[1,3,2,4],\tau =[2,4,3,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
40. Diberikan \(\sigma =[1,4,3,2],\tau =[2,4,1,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
41. Diberikan \(\sigma =[5,1,4,3,2],\tau =[4,1,5,3,2]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
42. Diberikan \(\sigma =[2,4,1,3,5],\tau =[5,1,4,3,2]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
43. Diberikan \(\sigma =[5,1,4,3,2],\tau =[2,5,1,3,4]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
44. Diberikan \(\sigma =[4,5,2,3,1],\tau =[4,5,2,3,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
45. Diberikan \(\sigma =[5,4,1,3,2],\tau =[2,1,4,5,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
46. Diberikan \(\sigma =[5,4,1,2,3,6],\tau =[6,5,2,1,4,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
47. Diberikan \(\sigma =[3,2,1,6,5,4],\tau =[2,5,4,3,6,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
48. Diberikan \(\sigma =[1,3,4,5,6,2],\tau =[3,5,2,6,4,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
49. Diberikan \(\sigma =[3,2,1,4,5,6],\tau =[2,4,5,3,6,1]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
50. Diberikan \(\sigma =[3,5,1,2,6,4],\tau =[2,6,5,1,4,3]\). Hitung \(\sigma \tau ,\tau \sigma \). Apakah komutatif? Tentukan tanda hasil kali.
51. Diberikan \(\sigma =[3,4,1,2]\). Kalikan di kiri dengan \(\tau =(1\,3)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
52. Diberikan \(\sigma =[2,1,4,3]\). Kalikan di kiri dengan \(\tau =(2\,4)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
53. Diberikan \(\sigma =[1,3,2,4]\). Kalikan di kiri dengan \(\tau =(3\,1)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
54. Diberikan \(\sigma =[2,4,3,1]\). Kalikan di kiri dengan \(\tau =(4\,2)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
55. Diberikan \(\sigma =[1,4,3,2]\). Kalikan di kiri dengan \(\tau =(1\,3)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
56. Diberikan \(\sigma =[3,4,5,2,1]\). Kalikan di kiri dengan \(\tau =(1\,3)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
57. Diberikan \(\sigma =[1,5,3,2,4]\). Kalikan di kiri dengan \(\tau =(2\,4)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
58. Diberikan \(\sigma =[3,4,1,5,2]\). Kalikan di kiri dengan \(\tau =(3\,5)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
59. Diberikan \(\sigma =[1,3,5,2,4]\). Kalikan di kiri dengan \(\tau =(4\,1)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
60. Diberikan \(\sigma =[1,5,3,2,4]\). Kalikan di kiri dengan \(\tau =(5\,2)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
61. Diberikan \(\sigma =[2,4,3,5,6,1]\). Kalikan di kiri dengan \(\tau =(1\,3)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
62. Diberikan \(\sigma =[3,6,5,4,1,2]\). Kalikan di kiri dengan \(\tau =(2\,4)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
63. Diberikan \(\sigma =[2,4,6,3,5,1]\). Kalikan di kiri dengan \(\tau =(3\,5)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
64. Diberikan \(\sigma =[1,5,4,6,3,2]\). Kalikan di kiri dengan \(\tau =(4\,6)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
65. Diberikan \(\sigma =[2,4,5,1,6,3]\). Kalikan di kiri dengan \(\tau =(5\,1)\). Tuliskan orbit sebelum dan sesudah serta perubahan jumlah siklus.
66. Lintasan berparameter \(x=2t,y=6-1t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
67. Lintasan berparameter \(x=3t,y=8-2t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
68. Lintasan berparameter \(x=4t,y=10-3t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
69. Lintasan berparameter \(x=2t,y=12-4t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
70. Lintasan berparameter \(x=3t,y=14-1t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
71. Lintasan berparameter \(x=4t,y=16-2t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
72. Lintasan berparameter \(x=2t,y=18-3t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
73. Lintasan berparameter \(x=3t,y=20-4t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
74. Lintasan berparameter \(x=4t,y=22-1t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
75. Lintasan berparameter \(x=2t,y=24-2t^2\), hingga \(y=0\). Tentukan waktu, koordinat pertemuan dengan sumbu x, dan persamaan citra.
76. Lintasan \(x=1t,y=9-1t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
77. Lintasan \(x=2t,y=10-2t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
78. Lintasan \(x=3t,y=11-3t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
79. Lintasan \(x=1t,y=12-4t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
80. Lintasan \(x=2t,y=13-1t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
81. Lintasan \(x=3t,y=14-2t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
82. Lintasan \(x=1t,y=15-3t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
83. Lintasan \(x=2t,y=16-4t^3, t\ge 0\). Tentukan waktu saat \(y=0\) dan \(y=-5\), lalu persamaan lintasannya.
84. Parametrisasi \(\theta \mapsto (1\cos \theta ,1\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
85. Parametrisasi \(\theta \mapsto (2\cos \theta ,2\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
86. Parametrisasi \(\theta \mapsto (3\cos \theta ,3\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
87. Parametrisasi \(\theta \mapsto (4\cos \theta ,4\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
88. Parametrisasi \(\theta \mapsto (1\cos \theta ,5\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
89. Parametrisasi \(\theta \mapsto (2\cos \theta ,1\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
90. Parametrisasi \(\theta \mapsto (3\cos \theta ,2\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
91. Parametrisasi \(\theta \mapsto (4\cos \theta ,3\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
92. Parametrisasi \(\theta \mapsto (1\cos \theta ,4\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
93. Parametrisasi \(\theta \mapsto (2\cos \theta ,5\sin \theta )\), sudut seluruh real. Deskripsikan dan buktikan citranya.
94. Persegi panjang parameter polar \(r\in [1,3],\theta \in [0\pi /6,2\pi /6]\). Tentukan daerah citra dan luasnya.
95. Persegi panjang parameter polar \(r\in [2,4],\theta \in [1\pi /6,3\pi /6]\). Tentukan daerah citra dan luasnya.
96. Persegi panjang parameter polar \(r\in [3,5],\theta \in [2\pi /6,4\pi /6]\). Tentukan daerah citra dan luasnya.
97. Persegi panjang parameter polar \(r\in [1,3],\theta \in [0\pi /6,2\pi /6]\). Tentukan daerah citra dan luasnya.
98. Persegi panjang parameter polar \(r\in [2,4],\theta \in [1\pi /6,3\pi /6]\). Tentukan daerah citra dan luasnya.
99. Persegi panjang parameter polar \(r\in [3,5],\theta \in [2\pi /6,4\pi /6]\). Tentukan daerah citra dan luasnya.
100. Persegi panjang parameter polar \(r\in [1,3],\theta \in [0\pi /6,2\pi /6]\). Tentukan daerah citra dan luasnya.
101. Persegi panjang parameter polar \(r\in [2,4],\theta \in [1\pi /6,3\pi /6]\). Tentukan daerah citra dan luasnya.
102. Diberikan \(f(x)=x+(-5)\). Tentukan \(f^1,f^{-1}\) dan nilai pangkat positif pada \(x=-2\).
103. Diberikan \(f(x)=x+(-4)\). Tentukan \(f^2,f^{-2}\) dan nilai pangkat positif pada \(x=-1\).
104. Diberikan \(f(x)=x+(-3)\). Tentukan \(f^3,f^{-3}\) dan nilai pangkat positif pada \(x=0\).
105. Diberikan \(f(x)=x+(-2)\). Tentukan \(f^4,f^{-4}\) dan nilai pangkat positif pada \(x=1\).
106. Diberikan \(f(x)=x+(-1)\). Tentukan \(f^1,f^{-1}\) dan nilai pangkat positif pada \(x=2\).
107. Diberikan \(f(x)=x+(0)\). Tentukan \(f^2,f^{-2}\) dan nilai pangkat positif pada \(x=-2\).
108. Diberikan \(f(x)=x+(1)\). Tentukan \(f^3,f^{-3}\) dan nilai pangkat positif pada \(x=-1\).
109. Diberikan \(f(x)=x+(2)\). Tentukan \(f^4,f^{-4}\) dan nilai pangkat positif pada \(x=0\).
110. Diberikan \(f(x)=x+(3)\). Tentukan \(f^1,f^{-1}\) dan nilai pangkat positif pada \(x=1\).
111. Diberikan \(f(x)=x+(4)\). Tentukan \(f^2,f^{-2}\) dan nilai pangkat positif pada \(x=2\).
112. Tentukan invers dari \(F(x,y)=(2x+(0)y,-1x+(3)y)\).
113. Tentukan invers dari \(F(x,y)=(3x+(1)y,0x+(4)y)\).
114. Tentukan invers dari \(F(x,y)=(4x+(-1)y,1x+(5)y)\).
115. Tentukan invers dari \(F(x,y)=(1x+(0)y,2x+(2)y)\).
116. Tentukan invers dari \(F(x,y)=(2x+(1)y,-2x+(3)y)\).
117. Tentukan invers dari \(F(x,y)=(3x+(-1)y,-1x+(4)y)\).
118. Tentukan invers dari \(F(x,y)=(4x+(0)y,0x+(5)y)\).
119. Tentukan invers dari \(F(x,y)=(1x+(1)y,1x+(2)y)\).
120. Tentukan invers dari \(F(x,y)=(2x+(-1)y,2x+(3)y)\).
121. Definisikan pemetaan \(f:S\to T\) dan citra himpunan bagian A.
122. Tentukan prapeta {4} pada fungsi kuadrat. Apakah ada invers pada seluruh real?
123. Untuk parametrisasi \((\cos 2\theta ,\sin 2\theta )\), tentukan citra seluruh real θ.
124. Tentukan citra \(t\mapsto (1-t^2,t)\).
125. Tentukan citra \(t\mapsto (t^2,t^4)\).
126. Tentukan citra \(t\mapsto (t^4,t^8)\).
127. Tentukan citra \(t\mapsto (t^2,-t^4)\).
128. Tentukan citra tepat \(t\mapsto (t^2,t^3)\).
129. Pada \(H(x,y)=(2^y \cos  x,2^y \sin  x)\), tentukan citra garis y=3 dan y=-4.
130. Tentukan citra garis x=π/4 dan x=-3π/2 oleh H.
131. Apakah citra H seluruh bidang real?
132. Tentukan daerah polar \(r\in [0,3],\theta \in [0,\pi /2]\).
133. Tentukan daerah polar \(r\in [2,3],\theta \in [0,2\pi ]\).
134. Hitung fungsi jarak dari \(P=(2,-1)\) pada \(X=(5,3)\).
135. Hitung \(f(x,y)=x^2+\cos (xy)\) pada \((2,\pi /2)\).
136. Bentuk komposisi \(f(x)=3x-2,g(u)=\sec  u\) dan tentukan domain.
137. Bandingkan \(f\circ g,g\circ f\) untuk \(f=x^2,g=\sin  x\).
138. Buktikan sifat asosiatif komposisi pemetaan.
139. Buktikan keunikan invers.
140. Buktikan pemetaan yang dapat dibalik injektif dan surjektif.
141. Tentukan invers dilatasi campuran \((ax,by)\).
142. Tentukan invers komposisi \(f_1\ldots f_m\).
143. Jika \(f^4=f\) dan f dapat dibalik, apa kesimpulannya?
144. Jika \(f^3=f^5=I\), buktikan f=I.
145. Jika \(f^4=f^{11}=I\), buktikan f=I.
146. Jika \(f^n=I\), tentukan invers f.
147. Jika f,g komutatif, sederhanakan \(f^3g^2f^{-2}f^5g^{-5}\).
148. Jika f,g komutatif, sederhanakan \(f^4g^5f^{-5}g^{-7}g^2f^2\).
149. Jika f,g komutatif, sederhanakan \(f^4 f^{-8} g^2 f^3 g^3 f^{-2}\).
150. Jika seluruh \(f_i\) involusi dan \(f_1\ldots f_m f=I\), tentukan f.
151. Jika \(f^2=g^2=I\) dan keduanya komutatif, apakah \((fg)^3=I\)?
152. Untuk \(f=x^3\), tentukan \(f^k\) dan \(f^{-k}\) pada real.
153. Mengapa permutasi injektif pada J_n juga surjektif?
154. Buktikan bahwa transposisi membentuk setiap permutasi.
155. Mengapa dua orbit siklus sama atau saling lepas?
156. Buktikan siklus panjang k membuat periode tiap unsurnya k.
157. Tuliskan siklus \((1\,4\,2\,6)\) sebagai transposisi.
158. Mengapa tanda permutasi tidak bergantung pada pilihan faktorisasi?
159. Buktikan pemecahan siklus yang sama dan penggabungan siklus berbeda.
160. Bagaimana tanda invers dan hasil kali permutasi?
161. Buktikan banyak permutasi genap dan ganjil sama untuk n≥2.
162. Hitung banyak permutasi melalui induksi dengan perluasan transposisi.
163. Mana yang biasanya lebih cepat: menghitung tanda melalui orbit atau transposisi?
164. Tentukan jumlah orbit dan tanda identitas pada J6.
165. Hitung banyak permutasi genap dan ganjil pada J5.

## 8. Pembahasan latihan

1. Transposisi \((4\,3)(3\,1)(2\,1)\), invers \([3,1,4,2]\), siklus \((1\,2\,4\,3)\), jumlah siklus 1, tanda -1, orde 4.
2. Transposisi \(I\), invers \([1,2,3,4]\), siklus \((1)(2)(3)(4)\), jumlah siklus 4, tanda 1, orde 1.
3. Transposisi \((4\,1)(3\,2)(2\,1)\), invers \([4,3,1,2]\), siklus \((1\,3\,2\,4)\), jumlah siklus 1, tanda -1, orde 4.
4. Transposisi \((4\,2)(3\,1)\), invers \([3,4,1,2]\), siklus \((1\,3)(2\,4)\), jumlah siklus 2, tanda 1, orde 2.
5. Transposisi \((4\,3)(2\,1)\), invers \([2,1,4,3]\), siklus \((1\,2)(3\,4)\), jumlah siklus 2, tanda 1, orde 2.
6. Transposisi \((4\,1)(3\,1)(2\,1)\), invers \([4,1,2,3]\), siklus \((1\,2\,3\,4)\), jumlah siklus 1, tanda -1, orde 4.
7. Transposisi \((3\,2)\), invers \([1,3,2,4]\), siklus \((1)(2\,3)(4)\), jumlah siklus 3, tanda -1, orde 2.
8. Transposisi \((4\,1)(2\,1)\), invers \([4,1,3,2]\), siklus \((1\,2\,4)(3)\), jumlah siklus 2, tanda 1, orde 3.
9. Transposisi \((4\,2)\), invers \([1,4,3,2]\), siklus \((1)(2\,4)(3)\), jumlah siklus 3, tanda -1, orde 2.
10. Transposisi \((4\,3)(3\,2)(2\,1)\), invers \([2,3,4,1]\), siklus \((1\,4\,3\,2)\), jumlah siklus 1, tanda -1, orde 4.
11. Transposisi \((5\,3)(4\,3)(3\,2)(2\,1)\), invers \([2,3,5,1,4]\), siklus \((1\,4\,5\,3\,2)\), jumlah siklus 1, tanda 1, orde 5.
12. Transposisi \((5\,1)(4\,3)(3\,1)(2\,1)\), invers \([5,1,4,2,3]\), siklus \((1\,2\,4\,3\,5)\), jumlah siklus 1, tanda 1, orde 5.
13. Transposisi \((5\,2)(4\,3)(3\,1)(2\,1)\), invers \([3,5,4,2,1]\), siklus \((1\,5\,2\,4\,3)\), jumlah siklus 1, tanda 1, orde 5.
14. Transposisi \((5\,2)(4\,3)(3\,2)(2\,1)\), invers \([2,5,4,1,3]\), siklus \((1\,4\,3\,5\,2)\), jumlah siklus 1, tanda 1, orde 5.
15. Transposisi \((5\,4)(4\,3)(2\,1)\), invers \([2,1,4,5,3]\), siklus \((1\,2)(3\,5\,4)\), jumlah siklus 2, tanda -1, orde 6.
16. Transposisi \((5\,2)(4\,3)(2\,1)\), invers \([2,5,4,3,1]\), siklus \((1\,5\,2)(3\,4)\), jumlah siklus 2, tanda -1, orde 6.
17. Transposisi \((4\,3)(3\,2)(2\,1)\), invers \([2,3,4,1,5]\), siklus \((1\,4\,3\,2)(5)\), jumlah siklus 2, tanda -1, orde 4.
18. Transposisi \((4\,3)(3\,1)(2\,1)\), invers \([3,1,4,2,5]\), siklus \((1\,2\,4\,3)(5)\), jumlah siklus 2, tanda -1, orde 4.
19. Transposisi \((5\,3)(4\,3)(3\,1)(2\,1)\), invers \([3,1,5,2,4]\), siklus \((1\,2\,4\,5\,3)\), jumlah siklus 1, tanda 1, orde 5.
20. Transposisi \((5\,1)(4\,3)(2\,1)\), invers \([5,1,4,3,2]\), siklus \((1\,2\,5)(3\,4)\), jumlah siklus 2, tanda -1, orde 6.
21. Transposisi \((5\,4)(4\,2)\), invers \([1,4,3,5,2,6]\), siklus \((1)(2\,5\,4)(3)(6)\), jumlah siklus 4, tanda 1, orde 3.
22. Transposisi \((6\,5)(5\,4)(4\,1)(3\,2)(2\,1)\), invers \([4,3,1,5,6,2]\), siklus \((1\,3\,2\,6\,5\,4)\), jumlah siklus 1, tanda -1, orde 6.
23. Transposisi \((6\,2)(5\,1)(3\,1)\), invers \([5,6,1,4,3,2]\), siklus \((1\,3\,5)(2\,6)(4)\), jumlah siklus 3, tanda -1, orde 6.
24. Transposisi \((6\,1)(5\,1)(4\,3)(2\,1)\), invers \([6,1,4,3,2,5]\), siklus \((1\,2\,5\,6)(3\,4)\), jumlah siklus 2, tanda 1, orde 4.
25. Transposisi \((6\,4)(4\,2)\), invers \([1,4,3,6,5,2]\), siklus \((1)(2\,6\,4)(3)(5)\), jumlah siklus 4, tanda 1, orde 3.
26. Transposisi \((6\,5)(5\,2)(4\,1)(2\,1)\), invers \([4,5,3,2,6,1]\), siklus \((1\,6\,5\,2\,4)(3)\), jumlah siklus 2, tanda 1, orde 5.
27. Transposisi \((3\,1)\), invers \([3,2,1,4,5,6]\), siklus \((1\,3)(2)(4)(5)(6)\), jumlah siklus 5, tanda -1, orde 2.
28. Transposisi \((6\,5)(5\,2)(4\,3)(3\,1)(2\,1)\), invers \([3,5,4,2,6,1]\), siklus \((1\,6\,5\,2\,4\,3)\), jumlah siklus 1, tanda -1, orde 6.
29. Transposisi \((6\,4)(5\,3)(4\,2)\), invers \([1,4,5,6,3,2]\), siklus \((1)(2\,6\,4)(3\,5)\), jumlah siklus 3, tanda -1, orde 6.
30. Transposisi \((6\,1)(5\,3)(4\,1)(2\,1)\), invers \([6,1,5,2,3,4]\), siklus \((1\,2\,4\,6)(3\,5)\), jumlah siklus 2, tanda 1, orde 4.
31. \(\sigma \tau =[3,2,1], \tau \sigma =[1,3,2]\). Tidak komutatif. Tanda hasil kali -1.
32. \(\sigma \tau =[3,2,1], \tau \sigma =[1,3,2]\). Tidak komutatif. Tanda hasil kali -1.
33. \(\sigma \tau =[1,2,3], \tau \sigma =[1,2,3]\). Komutatif. Tanda hasil kali 1.
34. \(\sigma \tau =[3,1,2], \tau \sigma =[3,1,2]\). Komutatif. Tanda hasil kali 1.
35. \(\sigma \tau =[3,1,2], \tau \sigma =[3,1,2]\). Komutatif. Tanda hasil kali 1.
36. \(\sigma \tau =[4,1,2,3], \tau \sigma =[2,3,4,1]\). Tidak komutatif. Tanda hasil kali -1.
37. \(\sigma \tau =[2,1,4,3], \tau \sigma =[4,3,2,1]\). Tidak komutatif. Tanda hasil kali 1.
38. \(\sigma \tau =[2,3,4,1], \tau \sigma =[2,3,4,1]\). Komutatif. Tanda hasil kali -1.
39. \(\sigma \tau =[3,4,2,1], \tau \sigma =[2,3,4,1]\). Tidak komutatif. Tanda hasil kali -1.
40. \(\sigma \tau =[4,2,1,3], \tau \sigma =[2,3,1,4]\). Tidak komutatif. Tanda hasil kali 1.
41. \(\sigma \tau =[3,5,2,4,1], \tau \sigma =[2,4,3,5,1]\). Tidak komutatif. Tanda hasil kali -1.
42. \(\sigma \tau =[5,2,3,1,4], \tau \sigma =[1,3,5,4,2]\). Tidak komutatif. Tanda hasil kali 1.
43. \(\sigma \tau =[1,2,5,4,3], \tau \sigma =[4,2,3,1,5]\). Tidak komutatif. Tanda hasil kali -1.
44. \(\sigma \tau =[3,1,5,2,4], \tau \sigma =[3,1,5,2,4]\). Komutatif. Tanda hasil kali 1.
45. \(\sigma \tau =[4,5,3,2,1], \tau \sigma =[3,5,2,4,1]\). Tidak komutatif. Tanda hasil kali -1.
46. \(\sigma \tau =[6,3,4,5,2,1], \tau \sigma =[4,1,6,5,2,3]\). Tidak komutatif. Tanda hasil kali 1.
47. \(\sigma \tau =[2,5,6,1,4,3], \tau \sigma =[4,5,2,1,6,3]\). Tidak komutatif. Tanda hasil kali 1.
48. \(\sigma \tau =[4,6,3,2,5,1], \tau \sigma =[3,2,6,4,1,5]\). Tidak komutatif. Tanda hasil kali -1.
49. \(\sigma \tau =[2,4,5,1,6,3], \tau \sigma =[5,4,2,3,6,1]\). Tidak komutatif. Tanda hasil kali 1.
50. \(\sigma \tau =[5,4,6,3,2,1], \tau \sigma =[5,4,2,6,3,1]\). Tidak komutatif. Tanda hasil kali -1.
51. Sebelum \((1\,3)(2\,4)\), sesudah \((1)(2\,4)(3)\). Perubahan jumlah siklus \(2\to 3\): terpisah menjadi dua, tanda berubah.
52. Sebelum \((1\,2)(3\,4)\), sesudah \((1\,4\,3\,2)\). Perubahan jumlah siklus \(2\to 1\): bergabung menjadi satu, tanda berubah.
53. Sebelum \((1)(2\,3)(4)\), sesudah \((1\,3\,2)(4)\). Perubahan jumlah siklus \(3\to 2\): bergabung menjadi satu, tanda berubah.
54. Sebelum \((1\,2\,4)(3)\), sesudah \((1\,4)(2)(3)\). Perubahan jumlah siklus \(2\to 3\): terpisah menjadi dua, tanda berubah.
55. Sebelum \((1)(2\,4)(3)\), sesudah \((1\,3)(2\,4)\). Perubahan jumlah siklus \(3\to 2\): bergabung menjadi satu, tanda berubah.
56. Sebelum \((1\,3\,5)(2\,4)\), sesudah \((1)(2\,4)(3\,5)\). Perubahan jumlah siklus \(2\to 3\): terpisah menjadi dua, tanda berubah.
57. Sebelum \((1)(2\,5\,4)(3)\), sesudah \((1)(2\,5)(3)(4)\). Perubahan jumlah siklus \(3\to 4\): terpisah menjadi dua, tanda berubah.
58. Sebelum \((1\,3)(2\,4\,5)\), sesudah \((1\,5\,2\,4\,3)\). Perubahan jumlah siklus \(2\to 1\): bergabung menjadi satu, tanda berubah.
59. Sebelum \((1)(2\,3\,5\,4)\), sesudah \((1\,4\,2\,3\,5)\). Perubahan jumlah siklus \(2\to 1\): bergabung menjadi satu, tanda berubah.
60. Sebelum \((1)(2\,5\,4)(3)\), sesudah \((1)(2)(3)(4\,5)\). Perubahan jumlah siklus \(3\to 4\): terpisah menjadi dua, tanda berubah.
61. Sebelum \((1\,2\,4\,5\,6)(3)\), sesudah \((1\,2\,4\,5\,6\,3)\). Perubahan jumlah siklus \(2\to 1\): bergabung menjadi satu, tanda berubah.
62. Sebelum \((1\,3\,5)(2\,6)(4)\), sesudah \((1\,3\,5)(2\,6\,4)\). Perubahan jumlah siklus \(3\to 2\): bergabung menjadi satu, tanda berubah.
63. Sebelum \((1\,2\,4\,3\,6)(5)\), sesudah \((1\,2\,4\,5\,3\,6)\). Perubahan jumlah siklus \(2\to 1\): bergabung menjadi satu, tanda berubah.
64. Sebelum \((1)(2\,5\,3\,4\,6)\), sesudah \((1)(2\,5\,3\,6)(4)\). Perubahan jumlah siklus \(2\to 3\): terpisah menjadi dua, tanda berubah.
65. Sebelum \((1\,2\,4)(3\,5\,6)\), sesudah \((1\,2\,4\,5\,6\,3)\). Perubahan jumlah siklus \(2\to 1\): bergabung menjadi satu, tanda berubah.
66. \(t_0=\sqrt{6/1}; x_0=2\sqrt{6/1}; y=6-(1/4)x^2, 0\le x\le x_0\).
67. \(t_0=\sqrt{8/2}; x_0=3\sqrt{8/2}; y=8-(2/9)x^2, 0\le x\le x_0\).
68. \(t_0=\sqrt{10/3}; x_0=4\sqrt{10/3}; y=10-(3/16)x^2, 0\le x\le x_0\).
69. \(t_0=\sqrt{12/4}; x_0=2\sqrt{12/4}; y=12-(4/4)x^2, 0\le x\le x_0\).
70. \(t_0=\sqrt{14/1}; x_0=3\sqrt{14/1}; y=14-(1/9)x^2, 0\le x\le x_0\).
71. \(t_0=\sqrt{16/2}; x_0=4\sqrt{16/2}; y=16-(2/16)x^2, 0\le x\le x_0\).
72. \(t_0=\sqrt{18/3}; x_0=2\sqrt{18/3}; y=18-(3/4)x^2, 0\le x\le x_0\).
73. \(t_0=\sqrt{20/4}; x_0=3\sqrt{20/4}; y=20-(4/9)x^2, 0\le x\le x_0\).
74. \(t_0=\sqrt{22/1}; x_0=4\sqrt{22/1}; y=22-(1/16)x^2, 0\le x\le x_0\).
75. \(t_0=\sqrt{24/2}; x_0=2\sqrt{24/2}; y=24-(2/4)x^2, 0\le x\le x_0\).
76. \(t_0=\sqrt[3]{9/1}, x_0=1t_0; t_{-5}=\sqrt[3]{14/1}; y=9-(1/1)x^3, x\ge 0\).
77. \(t_0=\sqrt[3]{10/2}, x_0=2t_0; t_{-5}=\sqrt[3]{15/2}; y=10-(2/8)x^3, x\ge 0\).
78. \(t_0=\sqrt[3]{11/3}, x_0=3t_0; t_{-5}=\sqrt[3]{16/3}; y=11-(3/27)x^3, x\ge 0\).
79. \(t_0=\sqrt[3]{12/4}, x_0=1t_0; t_{-5}=\sqrt[3]{17/4}; y=12-(4/1)x^3, x\ge 0\).
80. \(t_0=\sqrt[3]{13/1}, x_0=2t_0; t_{-5}=\sqrt[3]{18/1}; y=13-(1/8)x^3, x\ge 0\).
81. \(t_0=\sqrt[3]{14/2}, x_0=3t_0; t_{-5}=\sqrt[3]{19/2}; y=14-(2/27)x^3, x\ge 0\).
82. \(t_0=\sqrt[3]{15/3}, x_0=1t_0; t_{-5}=\sqrt[3]{20/3}; y=15-(3/1)x^3, x\ge 0\).
83. \(t_0=\sqrt[3]{16/4}, x_0=2t_0; t_{-5}=\sqrt[3]{21/4}; y=16-(4/8)x^3, x\ge 0\).
84. Elips \(x^2/1+y^2/1=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
85. Elips \(x^2/4+y^2/4=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
86. Elips \(x^2/9+y^2/9=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
87. Elips \(x^2/16+y^2/16=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
88. Elips \(x^2/1+y^2/25=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
89. Elips \(x^2/4+y^2/1=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
90. Elips \(x^2/9+y^2/4=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
91. Elips \(x^2/16+y^2/9=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
92. Elips \(x^2/1+y^2/16=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
93. Elips \(x^2/4+y^2/25=1\) (lingkaran jika a=b). Untuk arah balik, bagi koordinat dengan masing-masing semisumbu dan cari sudutnya pada lingkaran satuan.
94. Juring cincin dengan kedua batas radial; luas \((8)\pi /6 = 8\pi /6\).
95. Juring cincin dengan kedua batas radial; luas \((12)\pi /6 = 12\pi /6\).
96. Juring cincin dengan kedua batas radial; luas \((16)\pi /6 = 16\pi /6\).
97. Juring cincin dengan kedua batas radial; luas \((8)\pi /6 = 8\pi /6\).
98. Juring cincin dengan kedua batas radial; luas \((12)\pi /6 = 12\pi /6\).
99. Juring cincin dengan kedua batas radial; luas \((16)\pi /6 = 16\pi /6\).
100. Juring cincin dengan kedua batas radial; luas \((8)\pi /6 = 8\pi /6\).
101. Juring cincin dengan kedua batas radial; luas \((12)\pi /6 = 12\pi /6\).
102. \(x+(-5),x-(-5), f^1(-2)=-7\).
103. \(x+(-8),x-(-8), f^2(-1)=-9\).
104. \(x+(-9),x-(-9), f^3(0)=-9\).
105. \(x+(-8),x-(-8), f^4(1)=-7\).
106. \(x+(-1),x-(-1), f^1(2)=1\).
107. \(x+(0),x-(0), f^2(-2)=-2\).
108. \(x+(3),x-(3), f^3(-1)=2\).
109. \(x+(8),x-(8), f^4(0)=8\).
110. \(x+(3),x-(3), f^1(1)=4\).
111. \(x+(8),x-(8), f^2(2)=10\).
112. \(D=6; (u,v)\mapsto ((3u-(0)v)/6,(-(-1)u+2v)/6)\).
113. \(D=12; (u,v)\mapsto ((4u-(1)v)/12,(-(0)u+3v)/12)\).
114. \(D=21; (u,v)\mapsto ((5u-(-1)v)/21,(-(1)u+4v)/21)\).
115. \(D=2; (u,v)\mapsto ((2u-(0)v)/2,(-(2)u+1v)/2)\).
116. \(D=8; (u,v)\mapsto ((3u-(1)v)/8,(-(-2)u+2v)/8)\).
117. \(D=11; (u,v)\mapsto ((4u-(-1)v)/11,(-(-1)u+3v)/11)\).
118. \(D=20; (u,v)\mapsto ((5u-(0)v)/20,(-(0)u+4v)/20)\).
119. \(D=1; (u,v)\mapsto ((2u-(1)v)/1,(-(1)u+1v)/1)\).
120. \(D=8; (u,v)\mapsto ((3u-(-1)v)/8,(-(2)u+2v)/8)\).
121. Setiap \(x\in S\) mempunyai tepat satu keluaran dalam T; \(f(A)\) adalah himpunan seluruh \(f(x)\) untuk \(x\in A\).
122. \(\{-2,2\}\); tidak ada invers pada seluruh real.
123. Lingkaran satuan; sudut berulang sehingga tidak injektif.
124. Seluruh parabola menyamping \(x=1-y^2\).
125. Separuh kanan \(y=x^2,x\ge 0\).
126. Separuh kanan \(y=x^2,x\ge 0\).
127. Separuh kanan \(y=-x^2,x\ge 0\).
128. \(y^2=x^3,x\ge 0\); jika x>0, t=y/x; titik asal t=0.
129. Lingkaran berjari-jari 8 dan 1/16.
130. Sinar berarah 45° dan 90°, titik asal tidak termasuk.
131. Tidak; bidang real tanpa titik asal, karena radius selalu positif dan setiap r positif dapat ditulis \(r=2^y\).
132. Seperempat cakram berjari-jari 3, luas \(9\pi /4\).
133. Cincin penuh, luas \(5\pi \).
134. 5; prapeta {5} ialah lingkaran berpusat P dengan radius 5.
135. 3.
136. \(g\circ f=\sec (3x-2)\), domain \(x\ne (2+\pi /2+k\pi )/3\).
137. \(\sin ^2 x\) dan \(\sin (x^2)\); pada umumnya berbeda.
138. Pada setiap masukan, kedua ruas memberikan \(h(g(f(x)))\).
139. \(g=g\circ (f\circ h)=(g\circ f)\circ h=h\), karena identitas pada domain dan kodomain yang sesuai.
140. Jika \(f(x)=f(y)\), terapkan invers; setiap z tercapai karena \(z=f(f^{-1}(z))\).
141. \((u/a,v/b)\) jika a dan b bukan nol.
142. Daftar invers dengan urutan terbalik.
143. \(f^3=I\), belum tentu f sendiri identitas.
144. Selisih pangkat memberi \(f^2=I\); maka \(f=f^3f^{-2}=I\).
145. FPB(4,11)=1 melalui pengurangan eksponen.
146. \(f^{n-1}\); untuk n=1, f adalah identitas.
147. \(f^6g^{-3}\).
148. f.
149. \(f^{-3}g^5\).
150. \(f=f_m\ldots f_1\).
151. Salah secara umum: \((fg)^2=I\) dan kubiknya fg. Ambil f transposisi dan g identitas.
152. \(f^k=x^{3^k}\); invers pangkat positif berupa akar ganjil berindeks 3^k.
153. n keluaran berbeda di dalam himpunan n unsur mencakup semuanya.
154. Tetapkan label dari terbesar ke terkecil lewat transposisi kiri, lalu balik urutan hasil kali.
155. Jika ada satu iterasi bersama, terapkan pangkat invers sehingga setiap orbit memuat orbit lainnya.
156. Karena himpunan hingga, orbit berulang; invers menunjukkan kembalinya ke titik awal. Periode positif terkecil membuat k unsur pertama berbeda.
157. \((1\,6)(1\,2)(1\,4)\).
158. Tiap transposisi kiri mengubah jumlah siklus ±1, sehingga \(m\equiv n-c\) modulo 2.
159. Tukar dua panah yang menuju a dan b. Siklus yang sama menjadi dua siklus; siklus berbeda menyambung menjadi satu.
160. Tanda invers sama, tanda hasil kali adalah perkalian tanda karena daftar faktor digabung.
161. Kalikan di kiri dengan satu transposisi tetap; ini memberi bijeksi yang membalik tanda.
162. Citra label n+1 menentukan transposisi unik untuk membuatnya tetap. Sisanya permutasi J_n; total \((n+1)n!\).
163. Jumlah orbit biasanya lebih cepat: hitung n-c langsung tanpa membentuk transposisi, paritasnya sama.
164. Enam siklus satu unsur, n-c=0, tanda +1.
165. 5!=120, masing-masing 60.

## 9. Evaluasi mandiri

Target 20/25. Tuliskan domain dan himpunan tujuan. Kerjakan komposisi dari kanan, jaga jenis domain/kodomain invers, dan periksa bahwa setiap label muncul tepat sekali dalam daftar dan siklus. Bukti paritas menggunakan pemecahan dan penggabungan atau bukti ekuivalen.

1. Definisikan pemetaan \(f:S\to T\).
2. Tentukan prapeta {9} pada \(f(x)=x^2\) dengan domain real.
3. Tentukan persamaan dan syarat citra kurva berparameter \((t^2,t^3)\).
4. Apakah parametrisasi \((t^2,t^4)\) menghasilkan parabola penuh?
5. Tentukan luas daerah polar \(r\in [1,3],\theta \in [0,\pi /2]\).
6. Pada \(H(x,y)=(2^y \cos  x,2^y \sin  x)\), tentukan citra garis y=-2.
7. Lintasan \(x=3t,y=8-2t^2\): kapan dan di koordinat mana mencapai sumbu x?
8. Untuk \(f=x+1,g=x^2\), tentukan \(g\circ f\) dan \(f\circ g\).
9. Untuk \(g=\sec  u,f=2x\), tentukan domain komposisi.
10. Tentukan invers \(f:\mathbb R\to \mathbb R,x\mapsto x+5\).
11. Apakah kuadrat \(f:\mathbb R\to \mathbb R\) mempunyai invers?
12. Tentukan invers \(F(x,y)=(2x,y/3)\).
13. Jika \(f(x)=x+4\), tentukan \(f^{-3}(x)\).
14. Jika \(f(x)=x^3\), tentukan \(f^2(x)\).
15. Apa hasil jika \(f^3=f^4=I\)?
16. Jika f,g involusi komutatif, tentukan \((fg)^5\).
17. Tentukan invers \(\sigma =[2,3,1,4]\).
18. Untuk \(\sigma =[2,3,1,4],\tau =[2,1,3,4]\), hitung \(\sigma \tau \).
19. Tentukan penguraian siklus dan tanda \(\sigma =[2,3,1,4]\).
20. Untuk \(\sigma =(1\,2\,3)(4\,5)\) pada J5, tentukan orde dan tanda.
21. Jika \(\sigma =(1\,2\,3\,4),\tau =(1\,3)\), tentukan siklus \(\tau \sigma \).
22. Jika \(\sigma =(1\,2)(3\,4),\tau =(1\,3)\), tentukan siklus \(\tau \sigma \).
23. Buktikan paritas faktorisasi independen dari pilihan faktorisasi.
24. Hitung permutasi J6 serta jumlah yang genap.
25. Mengapa seluruh permutasi J_n dapat dinyatakan melalui pertukaran dua label?

## 10. Pembahasan evaluasi dan audit

1. Setiap \(x\in S\) dipetakan ke tepat satu \(f(x)\in T\).
2. \(\{-3,3\}\).
3. \(y^2=x^3,x\ge 0\).
4. Tidak; hanya bagian \(y=x^2,x\ge 0\).
5. \((9-1)\pi /4=2\pi \).
6. Lingkaran dengan r=1/4.
7. t=2, x=6.
8. \((x+1)^2,x^2+1\).
9. \(x\ne \pi /4+k\pi /2\).
10. \(f^{-1}(y)=y-5\).
11. Tidak. Tidak injektif dan tidak surjektif ke keluaran negatif.
12. \((u/2,3v)\).
13. \(x-12\).
14. \(x^9\).
15. \(f=I\) dengan mengomposisikan \(f^{-3}\).
16. fg.
17. \([3,1,2,4]\).
18. \([3,2,1,4]\).
19. \((1\,2\,3)(4)\), tanda genap +1.
20. Orde 6, tanda -1 karena 5-2=3.
21. \((1\,2)(3\,4)\), terpisah.
22. \((1\,2\,3\,4)\), bergabung.
23. Setiap transposisi mengubah jumlah siklus ±1; \(m\equiv n-c\) modulo 2.
24. 6!=720, jumlah genap 360.
25. Tetapkan label berturut-turut dari terbesar; balik susunan pertukaran yang telah digunakan karena masing-masing pertukaran merupakan invers dirinya sendiri.

**Audit:** R1 Bab 14 §§1–3 hlm. 345–374 dibaca lengkap. Cakupan: pemetaan umum, citra dan prapeta, seluruh keluarga parametrisasi dan daerah/lintasan, pemetaan polar eksponensial, batas domain komposisi, invers dan pencoretan, iterasi pangkat bulat serta contoh sangkalan involusi hlm. 359, daftar dan produk permutasi, invers, pembentukan transposisi, pembuktian orbit/siklus dan paritas dengan pemecahan dan penggabungan, penghitungan n! serta kesamaan jumlah genap/ganjil; seluruh latihan J4/J5/J6 divalidasi terhadap faktorisasi, invers, siklus, orde dan paritas inversi secara independen. Soal orisinal, bukan salinan sumber. Bab berikut bilangan kompleks.

