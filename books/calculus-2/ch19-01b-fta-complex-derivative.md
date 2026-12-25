# Bab 19.1 B — Teorema fundamental aljabar dan turunan kompleks

Bilangan kompleks memberi cara menyelesaikan persamaan yang tidak selalu mempunyai solusi real. Tetapi mengapa semua polinomial kompleks berderajat positif memiliki akar?

Kita akan membuktikannya melalui kekompakan, modulus, dan pendekatan lokal polinomial. Setelah itu kita melihat bahwa turunan fungsi kompleks lebih ketat daripada turunan fungsi dua variabel real.

## 5. Teorema fundamental aljabar

### Modulus dan kekompakan

Bidang kompleks dapat diidentifikasi dengan $\mathbb R^2$ melalui $z=x+iy$. Modulus $|z|=\sqrt{x^2+y^2}$ adalah panjang Euclidean, sehingga $|z-w|$ mengukur jarak.

Bilangan kompleks tidak memiliki urutan lapangan seperti real, tetapi modulusnya real nonnegatif dan dapat dibandingkan.

Pada cakram tertutup terbatas atau persegi panjang tertutup terbatas, fungsi kontinu kompleks memiliki modulus yang mencapai nilai minimum dan maksimum.

Alasannya ialah kekompakan dalam $\mathbb R^2$. Setiap barisan titik dalam persegi panjang tertutup terbatas memiliki subbarisan yang konvergen di dalam persegi panjang: pilih subbarisan koordinat pertama yang konvergen, kemudian subbarisan lebih lanjut dengan koordinat kedua konvergen. Jika fungsi tidak terbatas, barisan titik dengan modulus keluaran membesar tanpa batas akan bertentangan dengan kontinuitas pada titik limit subbarisan.

Untuk fungsi real kontinu pada himpunan kompak, ambil barisan nilai yang mendekati supremumnya. Subbarisan titik konvergen, dan kontinuitas menunjukkan nilai supremum tercapai. Terapkan pada $|f|$ dan $-|f|$ untuk memperoleh kedua ekstrem modulus.

Pada persegi panjang, fungsi real kontinu juga memiliki sifat nilai antara sepanjang garis lurus yang menghubungkan dua titik. Tetapi fungsi kompleks kontinu tidak harus memuat segmen lurus antara dua nilai kompleks yang dicapainya. Sebagai contoh, $f(x+iy)=e^{i\pi x}$ pada $[0,1]\times[0,1]$ mengambil nilai 1 dan -1, tetapi tidak mengambil nilai nol.

### Pernyataan teorema

Teorema fundamental aljabar menyatakan bahwa setiap polinomial kompleks bukan konstan mempunyai sekurang-kurangnya satu akar kompleks.

Misalkan

```math
p(z)=a_n z^n+a_{n-1}z^{n-1}+\cdots+a_0,\qquad
a_n\ne0,\quad n\ge1.
```

Kita akan membuktikan ada $z_0$ dengan $p(z_0)=0$ tanpa mengandaikan bahwa polinomial sudah terfaktorisasi menjadi faktor linear.

Kata *fundamental* berarti mendasar. Teorema ini menyediakan landasan untuk memfaktorkan polinomial pada lapangan kompleks.

### Langkah pertama: modulus polinomial menuju tak hingga

Untuk $|z|\ge1$, ketaksamaan segitiga terbalik memberi

```math
\begin{aligned}
|p(z)|&\ge |a_n||z|^n-\sum_{j=0}^{n-1}|a_j||z|^j\\
&\ge |a_n||z|^n-C|z|^{n-1},
\end{aligned}
```

dengan $C=\sum_{j=0}^{n-1}|a_j|$ tetap.

Pilih $R\ge1$ cukup besar sehingga $C/R\le |a_n|/2$. Maka untuk $|z|\ge R$,

```math
|p(z)|\ge\frac{|a_n|}{2}|z|^n.
```

Batas ini menuju tak hingga bersama $|z|$. Sifat fungsi modulus yang menuju tak hingga saat masukan menjauh disebut koersivitas.

### Langkah kedua: minimum global tercapai

Pilih $R$ lebih besar lagi sehingga $|p(z)|\gt |p(0)|$ untuk setiap $|z|\ge R$.

Karena $p$ kontinu, fungsi real $|p|$ kontinu pada cakram tertutup $|z|\le R$. Kekompakan menjamin minimum tercapai di suatu $z_0$.

Nilai minimum ini tidak lebih dari $|p(0)|$, sebab nol berada di dalam cakram. Di luar cakram, modulus lebih besar dari $|p(0)|$. Jadi $z_0$ merupakan minimum global modulus di seluruh bidang kompleks.

Jika $p(z_0)=0$, kita selesai. Kita harus membuktikan kemungkinan lain mustahil.

### Langkah ketiga: jika nilai minimum bukan nol, modifikasi arah kecil

Andaikan $p(z_0)=a\ne0$. Tulis polinomial yang dipusatkan di $z_0$:

```math
p(z_0+w)=a+b_m w^m+b_{m+1}w^{m+1}+\cdots+b_nw^n.
```

Ambil $m\ge1$ terkecil dengan $b_m\ne0$. Indeks seperti itu ada karena translasi tidak mengubah derajat polinomial bukan konstan.

Kita ingin suku pertama setelah konstanta menunjuk tepat ke arah berlawanan dengan $a$ di bidang kompleks. Dari bentuk polar dan akar kompleks, ada $\gamma\ne0$ yang memenuhi

```math
b_m\gamma^m=-a.
```

Ambil $w=t\gamma$ dengan $t\gt 0$ kecil. Maka

```math
\frac{p(z_0+t\gamma)}a
=1-t^m+\sum_{j=m+1}^n d_j t^j,
\qquad d_j=\frac{b_j\gamma^j}{a}.
```

Suku sisa paling tinggi dalam besar $D t^{m+1}$ untuk $0\lt t\le1$, dengan $D=\sum_{j=m+1}^n|d_j|$. Jika $m=n$, jumlah kosong dianggap nol.

Pilih $0\lt t\lt 1$ cukup kecil sehingga $Dt\lt 1/2$. Maka

```math
\left|\frac{p(z_0+t\gamma)}a\right|
\le1-t^m+Dt^{m+1}
\lt 1-\frac{t^m}{2}\lt 1.
```

Dengan demikian $|p(z_0+t\gamma)|\lt |a|=|p(z_0)|$, bertentangan dengan minimalitas $z_0$.

Andaian bahwa nilai minimum bukan nol salah. Jadi terdapat akar.

### Alternatif untuk keberadaan akar kompleks tanpa trigonometri

Bukti tadi memakai fakta bahwa setiap bilangan kompleks bukan nol memiliki akar pangkat $m$, yang sebelumnya diperoleh dari bentuk polar. Agar tidak mengandalkan trigonometri, fakta khusus tersebut juga dapat dibuktikan dengan strategi minimum modulus.

Pertama, untuk akar kuadrat $c=x+iy$, letakkan $r=|c|$. Jika $y\ne0$, pilih

```math
a=\sqrt{\frac{r+x}{2}},\qquad
b=\operatorname{sgn}(y)\sqrt{\frac{r-x}{2}}.
```

Karena $a^2-b^2=x$ dan $2ab=y$, diperoleh $(a+ib)^2=c$. Jika $y=0$ dan $x\ge0$, gunakan $\sqrt x$; jika $x\lt 0$, gunakan $i\sqrt{-x}$.

Untuk pangkat ganjil $m$, pertimbangkan $q(z)=z^m-c$. Minimum modulus $q$ tercapai dengan argumen koersivitas yang sama. Bila $c=0$, akar nol jelas.

Jika titik minimum $z_0$ tidak nol, suku pertama tak konstan pada ekspansi lokal adalah $m z_0^{m-1}w$, yang linear dan koefisiennya bukan nol. Langkah arah kecil di atas berlaku dengan $m$ pada ekspansi lokal sama dengan 1; kita tidak perlu menemukan akar pangkat baru.

Jika titik minimum adalah nol sementara $c\ne0$, pertimbangkan $z=\pm\delta,\pm i\delta$ untuk $\delta\gt 0$ kecil. Karena pangkat $m$ ganjil, nilai $z^m$ dari keempat pilihan tersebut adalah $\pm\delta^m,\pm i\delta^m$. Dari keempat arah, pilih $v\in\{1,-1,i,-i\}$ dengan $\operatorname{Re}(\overline c v)\gt 0$: sekurang-kurangnya satu dari komponen real atau imajiner $c$ tidak nol.

Untuk pilihan $z$ dengan $z^m=\delta^m v$,

```math
|q(z)|^2=|-c+\delta^m v|^2
=|c|^2-2\delta^m\operatorname{Re}(\overline c v)+\delta^{2m}\lt |c|^2
```

jika $\delta$ cukup kecil. Ini bertentangan dengan minimum di nol.

Jadi akar pangkat ganjil selalu ada. Untuk pangkat umum $m=2^kq$ dengan $q$ ganjil, ambil akar pangkat $q$ lalu ulangi akar kuadrat sebanyak $k$ kali. Dengan demikian fakta akar yang diperlukan pada bukti fundamental juga dapat dibangun tanpa menggunakan fungsi trigonometri.

## 6. Faktorisasi kompleks, polinomial real dan jumlah kuadrat

### Tepat n akar jika multiplikitas dihitung

Dari teorema pembagian polinomial, bila $p(z_0)=0$, maka $p(z)=(z-z_0)q(z)$ dengan $q$ polinomial berderajat $n-1$.

Ulangi teorema fundamental pada $q$ sampai derajat nol. Diperoleh

```math
p(z)=a_n\prod_{k=1}^n(z-z_k).
```

Akar $z_k$ boleh berulang. Banyaknya pengulangan suatu akar disebut multiplikitas.

Faktorisasi ini sekaligus menunjukkan bahwa tidak ada lebih dari $n$ akar berbeda, karena jika produk berhingga bernilai nol, sekurang-kurangnya satu faktornya nol.

### Polinomial dengan koefisien real

Jika seluruh koefisien $p$ real, maka $p(\bar z)=\overline{p(z)}$. Jadi jika $p(z)=0$, konjugatnya $\bar z$ juga akar.

Multiplikitasnya sama. Jika $(z-\alpha)^m$ membagi $p$, konjugasi koefisien identitas pembagian menunjukkan $(z-\bar\alpha)^m$ juga membagi $p$. Terapkan konjugasi kembali untuk melihat bahwa multiplikitas salah satu tidak mungkin lebih besar dari yang lain.

Untuk akar nonreal $\alpha=a+ib$ dengan $b\ne0$, pasangan konjugat menghasilkan faktor kuadrat real

```math
(x-\alpha)(x-\bar\alpha)=(x-a)^2+b^2.
```

Faktor ini positif untuk seluruh $x$ real. Maka polinomial real dapat difaktorkan sebagai produk faktor linear real dan faktor kuadrat real yang tidak mempunyai akar real.

Contoh $p(x)=x^4+4$. Identitas selisih kuadrat memberi

```math
x^4+4=(x^2+2)^2-(2x)^2
=(x^2-2x+2)(x^2+2x+2).
```

Akar kompleksnya $1\pm i$ dan $-1\pm i$.

### Polinomial nonnegatif sebagai jumlah kuadrat

Polinomial real $p$ disebut nonnegatif pada garis real jika $p(x)\ge0$ untuk setiap $x\in\mathbb R$.

Jika $p=\sum_{j=1}^m q_j^2$ untuk polinomial real $q_j$, maka jelas nonnegatif.

Sebaliknya, setiap polinomial real satu variabel yang nonnegatif dapat ditulis sebagai jumlah kuadrat polinomial real; bahkan dua kuadrat sudah cukup.

Buktinya: jika $p$ identik nol, ambil $p=0^2+0^2$. Jika $p$ bukan nol, koefisien utama positif dan derajat genap (kecuali konstanta positif).

Setiap akar real harus memiliki multiplikitas genap. Jika akar $r$ memiliki multiplikitas ganjil, tulis $p(x)=(x-r)^m q(x)$ dengan $q(r)\ne0$. Pada lingkungan kecil, $q$ mempertahankan tanda, sedangkan $(x-r)^m$ berganti tanda. Maka $p$ mengambil nilai negatif di salah satu sisi, kontradiksi.

Dari faktorisasi real,

```math
p(x)=C\prod_j(x-r_j)^{2m_j}
\prod_k[(x-a_k)^2+b_k^2]^{n_k},\qquad C\gt 0,\ b_k\ne0.
```

Konstanta dan faktor linear berpangkat genap adalah kuadrat. Setiap faktor kuadrat nonreal berbentuk jumlah dua kuadrat.

Identitas

```math
(A^2+B^2)(C^2+D^2)=(AC-BD)^2+(AD+BC)^2
```

menunjukkan produk dua bentuk jumlah dua kuadrat kembali berupa jumlah dua kuadrat. Terapkan berulang pada seluruh faktor. Selesai.

Contoh:

```math
(x^2+1)(x^2+4)=(x^2-2)^2+(3x)^2.
```

Pernyataan ini khusus untuk polinomial real satu variabel dalam bukti kita. Tidak boleh langsung digeneralisasikan ke polinomial beberapa variabel.

## 7. Teorema Gauss–Lucas: lokasi akar turunan

### Lambung konveks

Himpunan bidang disebut konveks jika bersama setiap dua titik, ia juga memuat seluruh segmen lurus yang menghubungkan keduanya.

Lambung konveks (*convex hull*) dari himpunan titik adalah himpunan konveks terkecil yang memuat semua titik. Untuk himpunan hingga $\{z_1,\ldots,z_k\}$, lambung konveks adalah

```math
H=\left\{\sum_{j=1}^k t_jz_j:t_j\ge0,\ \sum_{j=1}^k t_j=1\right\}.
```

Ia kompak karena merupakan citra kontinu dari himpunan koefisien tertutup terbatas. Ia konveks karena kombinasi konveks dari dua kombinasi konveks tetap kombinasi konveks.

### Pemisahan dari titik luar

Misalkan $w\notin H$. Karena $H$ kompak, ada $q\in H$ yang paling dekat dengan $w$. Jarak $|q-w|\gt 0$.

Untuk sebarang $z\in H$, segmen $q+t(z-q)$, $0\le t\le1$, berada dalam $H$. Fungsi kuadrat jarak ke $w$ memiliki minimum terhadap $t$ di $t=0$, sehingga turunan kanan tidak negatif:

```math
2\operatorname{Re}(\overline{q-w}(z-q))\ge0.
```

Maka

```math
\operatorname{Re}(\overline{q-w}(z-w))
\ge |q-w|^2\gt 0.
```

Ini berarti seluruh $H$ berada secara ketat pada satu sisi garis yang melalui $w$, dengan arah normal $q-w$. Kita telah membuktikan pemisahan yang diperlukan tanpa mengandaikannya dari gambar.

### Turunan logaritmik polinomial

Misalkan akar berbeda $z_1,\ldots,z_k$ dari polinomial $p$ memiliki multiplikitas $m_1,\ldots,m_k$.

Untuk $w$ yang bukan akar,

```math
\frac{p'(w)}{p(w)}=\sum_{j=1}^k\frac{m_j}{w-z_j}.
```

Ini hasil aturan perkalian pada faktorisasi polinomial; tidak perlu mendefinisikan logaritma kompleks.

Andaikan $w$ berada di luar lambung konveks akar. Ambil titik terdekat $q$ seperti di atas dan $v=q-w\ne0$. Maka

```math
\operatorname{Re}(\bar v(z_j-w))\gt 0
\qquad\text{untuk semua }j.
```

Untuk setiap $j$,

```math
\operatorname{Re}\left(\frac{v}{w-z_j}\right)
=\frac{\operatorname{Re}(v\,\overline{w-z_j})}{|w-z_j|^2}
=-\frac{\operatorname{Re}(\bar v(z_j-w))}{|w-z_j|^2}\lt 0.
```

Karena setiap $m_j\gt 0$, bagian real dari $v\sum_jm_j/(w-z_j)$ juga negatif. Jumlah tersebut tidak nol, sehingga $p'(w)/p(w)\ne0$ dan $p'(w)\ne0$.

Akar turunan yang berimpit dengan akar polinomial sendiri tentu berada dalam lambung konveks. Maka kita menyimpulkan:

**Teorema Gauss–Lucas:** setiap akar $p'$ dari polinomial kompleks bukan konstan berada dalam lambung konveks akar $p$.

Nama teorema merujuk pada Carl Friedrich Gauss dan Félix Lucas.

Contoh $p(z)=(z-2)^2(z+1)$. Akar berbeda adalah $2,-1$, lambung konveksnya segmen real $[-1,2]$.

Turunan $p'(z)=3z(z-2)$ memiliki akar 0 dan 2, keduanya berada dalam segmen itu.

Teorema tidak mengatakan bahwa setiap titik di dalam lambung konveks adalah akar turunan, juga tidak menyatakan posisi tepat akar turunan tanpa perhitungan tambahan.

## 8. Turunan kompleks dan persamaan Cauchy–Riemann

### Definisi turunan kompleks

Misalkan $f$ terdefinisi pada himpunan terbuka dalam $\mathbb C$ dan $z_0$ berada di dalam domain. Fungsi terdiferensialkan kompleks di $z_0$ jika limit

```math
f'(z_0)=\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}h
```

ada sebagai bilangan kompleks.

Berbeda dari fungsi satu variabel real, $h$ dapat mendekat ke nol dari semua arah pada bidang kompleks. Pembagian dengan $h$ adalah pembagian kompleks, bukan pembagian dengan modulusnya.

Jika limit tersebut ada, maka

```math
f(z_0+h)-f(z_0)=f'(z_0)h+o(|h|).
```

Karena $|f'(z_0)h|\le |f'(z_0)||h|$, diferensiabilitas kompleks mengakibatkan kontinuitas di titik tersebut.

### Aturan diferensiasi polinomial dan fungsi rasional

Aturan jumlah, hasil kali, pembagian dan rantai mengikuti aljabar limit kompleks sama seperti kalkulus real.

Sebagai contoh,

```math
\frac{(z+h)^2-z^2}{h}=2z+h\to2z.
```

Dengan induksi, $(z^n)'=nz^{n-1}$. Polinomial terdiferensialkan kompleks di semua titik. Fungsi rasional terdiferensialkan pada domain tempat penyebut bukan nol, menggunakan aturan hasil bagi.

Bila penyebut nol, suatu faktor yang dapat dibatalkan mungkin memberikan perluasan kontinu atau terdiferensialkan; tetapi ekspresi awal tetap tidak terdefinisi di titik tersebut sebelum perluasan dinyatakan.

Untuk konstanta kompleks $a$, $z\ne a$, berlaku juga

```math
\frac{d^k}{dz^k}\frac1{z-a}
=\frac{(-1)^k k!}{(z-a)^{k+1}}.
```

Contoh aplikasi pada fungsi real: pecahan parsial kompleks

```math
\frac1{1+x^2}=\frac1{2i}\left(\frac1{x-i}-\frac1{x+i}\right)
```

dapat digunakan untuk menghitung turunan berulang di $x=0$. Karena $(\arctan x)'=1/(1+x^2)$, diperoleh

```math
(\arctan)^{(2m+1)}(0)=(-1)^m(2m)!,\qquad
(\arctan)^{(2m)}(0)=0\quad(m\ge1).
```

Untuk turunan ganjil, $m\ge0$. Nilai fungsi di nol juga nol. Ini sesuai dengan polinomial Taylor arctangent yang telah kita bangun dari integrasi geometri berhingga.

### Fungsi kontinu yang tidak terdiferensialkan kompleks

Konjugasi $f(z)=\bar z$ kontinu. Namun hasil bagi beda di setiap titik adalah $\bar h/h$.

Jika $h$ real bukan nol, hasilnya $1$. Jika $h$ imajiner murni bukan nol, hasilnya $-1$. Dua arah menghasilkan limit berbeda, sehingga konjugasi tidak terdiferensialkan kompleks di titik mana pun.

Fungsi $g(z)=|z|$ juga tidak terdiferensialkan kompleks di titik mana pun. Pada nol, sepanjang $h=t$ dengan $t\gt 0$ hasil bagi $|t|/t=1$, sedangkan $t\lt 0$ menghasilkan $-1$.

Pada $z_0\ne0$, sebagai fungsi real dua variabel, gradien modulus memiliki panjang satu. Jika suatu fungsi bernilai real memiliki turunan kompleks, hasil kali oleh turunannya sebagai bilangan kompleks harus menghasilkan keluaran linear real untuk semua arah. Untuk arah real $1$, turunan harus real; untuk arah $i$, perkalian dengan $i$ harus tetap real, yang hanya mungkin jika turunannya nol. Namun modulus memiliki perubahan radial bukan nol di $z_0$. Jadi tidak terdiferensialkan kompleks di sana.

Sebaliknya, $g(z)=|z|^2$ terdiferensialkan kompleks di nol dengan turunan nol, karena $|h|^2/h=\bar h\to0$. Di luar nol, gradien real $(2x,2y)$ bukan nol, sehingga tidak terdiferensialkan kompleks.

### Menurunkan persamaan Cauchy–Riemann

Tulis $f(x+iy)=u(x,y)+iv(x,y)$.

Andaikan turunan kompleks ada di $z_0=x_0+iy_0$, dengan nilai $a+ib$. Ambil perubahan real $h=t$. Limit definisi menjadi

```math
u_x+i v_x=a+ib.
```

Ambil perubahan imajiner $h=it$. Maka

```math
\frac{u(x_0,y_0+t)-u(x_0,y_0)+i[v(x_0,y_0+t)-v(x_0,y_0)]}{it}
\longrightarrow v_y-i u_y=a+ib.
```

Samakan bagian real dan imajiner:

```math
\boxed{u_x=v_y,\qquad u_y=-v_x.}
```

Ini persamaan Cauchy–Riemann, dinamai dari Augustin-Louis Cauchy dan Bernhard Riemann.

Kita memperoleh $f'=u_x+iv_x=v_y-iu_y$. Persamaan ini adalah kondisi **perlu** ketika turunan kompleks ada.

### Kapan persamaan itu cukup?

Identifikasi $f$ sebagai pemetaan real $F:\mathbb R^2\to\mathbb R^2$, $(x,y)\mapsto(u,v)$.

Jika $F$ terdiferensialkan total secara real di titik dan memenuhi Cauchy–Riemann di titik tersebut, maka Jacobian real berbentuk

```math
J_F=\begin{pmatrix}a&-b\\b&a\end{pmatrix}.
```

Matriks ini tepat representasi perkalian oleh bilangan kompleks $a+ib$ pada vektor $(h_x,h_y)$. Dari diferensiabilitas real,

```math
f(z_0+h)-f(z_0)=(a+ib)h+o(|h|).
```

Setelah dibagi $h\ne0$, besar galat menuju nol, sehingga turunan kompleks ada dan sama dengan $a+ib$.

Sebaliknya, bila turunan kompleks ada, ekspansi linear yang sama langsung menunjukkan diferensiabilitas total real. Jadi ekuivalensi yang tepat ialah:

**Diferensiabilitas kompleks sama dengan diferensiabilitas total real dan pemenuhan Cauchy–Riemann pada titik.**

Kondisi yang sering dipakai: jika semua turunan parsial pertama $u,v$ tersedia pada lingkungan dan kontinu di titik, maka diferensiabilitas real terjamin. Dalam keadaan ini, Cauchy–Riemann cukup.

### Parsial dan persamaan Cauchy–Riemann saja tidak cukup

Definisikan

```math
f(x+iy)=
\begin{cases}
\displaystyle\frac{x^3y}{x^4+y^2},&(x,y)\ne(0,0),\\
0,&(x,y)=(0,0).
\end{cases}
```

Ini fungsi bernilai real, jadi $v=0$. Pada kedua sumbu, nilainya nol, sehingga $u_x(0,0)=u_y(0,0)=0$, dan semua turunan parsial pertama memenuhi Cauchy–Riemann di asal.

Fungsi juga kontinu di asal karena $|f|\le|x|/2$. Namun sepanjang $y=x^2$ dengan $x\gt 0$,

```math
\frac{f(x+ix^2)}{x+ix^2}=\frac{x/2}{x(1+ix)}\longrightarrow\frac12.
```

Sepanjang sumbu real hasil baginya nol. Jadi turunan kompleks di asal tidak ada meskipun persamaan Cauchy–Riemann terpenuhi di sana.

Ini menunjukkan secara langsung mengapa asumsi diferensiabilitas total real atau kontinuitas parsial tidak boleh dihilangkan.

### Turunan nol pada domain terhubung

Jika $f$ terdiferensialkan kompleks pada himpunan terbuka terhubung $D$ dan $f'(z)=0$ di setiap titik, maka $f$ konstan pada $D$.

Pertama, pada setiap ruas garis yang seluruhnya berada dalam $D$, parameterisasikan $z(t)=a+t(b-a)$. Dari aturan rantai real dan turunan kompleks, turunan $f(z(t))$ terhadap $t$ adalah $f'(z(t))(b-a)=0$. Bagian real dan imajiner dari fungsi satu variabel ini masing-masing memiliki turunan nol, sehingga konstan.

Selanjutnya, setiap himpunan terbuka terhubung di bidang terhubung secara lintasan poligonal. Buktinya: dari satu titik tetap $a$, pertimbangkan himpunan titik yang dapat dijangkau melalui sejumlah ruas garis di dalam $D$. Himpunan ini relatif terbuka karena setiap titiknya mempunyai cakram kecil di dalam $D$. Komplemennya juga relatif terbuka: jika cakram di sekitar titik yang tidak dapat dijangkau memuat titik yang bisa dijangkau, satu ruas tambahan akan mencapainya, kontradiksi.

Karena $D$ terhubung, himpunan yang dapat dijangkau harus seluruh $D$. Maka $f$ konstan.

Jika domain tidak terhubung, $f'$ dapat nol di tiap komponen tetapi nilai konstanta berbeda antar komponen.

### Catatan holomorfisitas

Fungsi disebut holomorfik pada domain terbuka jika terdiferensialkan kompleks pada setiap titik domain. Istilah *holomorfik* berasal dari Yunani *holos* (seluruh) dan *morphē* (bentuk).

Kita telah membuktikan polinomial dan fungsi rasional pada domain regulernya holomorfik. Teori yang lebih luas tentang deret pangkat kompleks, fungsi eksponensial kompleks, logaritma cabang dan integral kompleks memerlukan pembuktian tambahan yang tidak boleh digantikan dengan analogi real.

Dari sudut epistemologi, yakni kajian dasar pengetahuan dan cara pembuktian, bentuk notasi yang sama tidak menjamin definisi mempunyai daya yang sama. Turunan kompleks mengontrol hasil bagi dari semua arah dan mengharuskan pemetaan linear real khusus, bukan sekadar keberadaan empat turunan parsial.

## Latihan bertahap

Gunakan modulus untuk ketaksamaan kompleks dan bedakan titik pada domain dengan titik singular. Untuk polinomial, sebutkan multiplikitas jika relevan.


1. Hitung modulus $3-4i$ dan jarak antara $1+i$ dan $4+5i$.
2. Jelaskan mengapa fungsi $|p(z)|$ bernilai real meskipun koefisien polinomial kompleks.
3. Buktikan fungsi $f(x+iy)=e^{i\pi x}$ kontinu pada persegi satuan dan mengambil nilai 1 serta -1 tetapi tidak nol.
4. Buktikan bahwa fungsi real kontinu pada segmen antara titik kompleks $z,w$ memiliki sifat nilai antara.
5. Jika barisan titik kompleks berada pada persegi panjang tertutup terbatas, jelaskan bagaimana memperoleh subbarisan konvergen.
6. Untuk $p(z)=z^3+(1+i)z+2$, berikan konstanta $C$ dalam batas koersivitas.
7. Tentukan nilai $R$ yang cukup menjamin $|p(z)|\ge |z|^3/2$ pada soal 6.
8. Buktikan $|z^2-3z+i|\ge |z|^2/2$ jika $|z|\ge8$.
9. Jelaskan mengapa minimum modulus polinomial dapat dicapai pada cakram berhingga.
10. Untuk ekspansi lokal $p(z_0+w)=2i+w^2+w^3$, pilih $\gamma$ sehingga suku kuadrat $b_2\gamma^2$ berlawanan tepat dengan konstanta.
11. Tentukan batas $t$ yang cukup kecil pada ekspansi $1-t^2+4it^3$ agar modulus kurang dari satu.
12. Jelaskan mengapa bukti FTA menggunakan akar dari bilangan kompleks, bukan mengandaikan faktorisasi polinomial umum.
13. Cari akar kuadrat $3+4i$ menggunakan rumus real–imajiner.
14. Cari akar kuadrat $-5$ dan $-i$.
15. Mengapa keberadaan akar pangkat 12 dapat direduksi menjadi akar pangkat tiga dan akar kuadrat berulang?
16. Untuk $z^m-c$ dengan $m$ ganjil dan titik minimum $z_0\ne0$, tunjukkan suku linear lokal mempunyai koefisien bukan nol.
17. Jika $c=2+3i$ dan $m$ ganjil, pilih arah $v$ dari $\{1,-1,i,-i\}$ dengan $\operatorname{Re}(\overline c v)\gt 0$ untuk membuktikan minimum modulus bukan nol di asal.
18. Faktorkan $z^3-1$ menjadi faktor linear kompleks.
19. Tentukan akar dan multiplikitas $p(z)=(z^2+1)^2(z-2)$.
20. Jelaskan mengapa akar $\alpha$ polinomial real memaksa $\bar\alpha$ juga akar.
21. Bentuk faktor kuadrat real yang memiliki akar $2\pm3i$.
22. Faktorkan $x^4+5x^2+4$ di atas real menjadi kuadrat tak berakar real.
23. Buktikan jika polinomial real nonnegatif memiliki akar real, multiplikitas akar itu genap.
24. Tunjukkan $(x^2+4)(x^2+9)$ dapat ditulis sebagai jumlah dua kuadrat.
25. Tulis $x^4+1$ sebagai jumlah dua kuadrat polinomial.
26. Tunjukkan $x^2-1$ bukan jumlah kuadrat polinomial real, tanpa mencari koefisien faktorisasi.
27. Buktikan identitas perkalian dua jumlah dua kuadrat.
28. Tentukan lambung konveks dari titik $-1,2,4$ pada garis real.
29. Tentukan lambung konveks dari $0,1,i$.
30. Jelaskan mengapa lambung konveks dari himpunan titik hingga kompak.
31. Untuk $p(z)=(z-1)^3(z+2)$, hitung $p'(z)/p(z)$ pada semua titik bukan akar.
32. Faktorkan turunan polinomial soal 31 dan periksa lokasi akarnya.
33. Untuk $p(z)=z^2-(2+2i)z+4i$, temukan dua akar dan akar turunannya.
34. Buktikan bahwa akar turunan polinomial dengan semua akar real juga real dan terletak di antara akar terkecil dan terbesar.
35. Dalam bukti pemisahan konveks, mengapa fungsi jarak kuadrat memiliki turunan kanan tak negatif di titik terdekat?
36. Buktikan tanda bagian real $v/(w-z_j)$ negatif ketika $w$ di luar lambung konveks dan $v=q-w$.
37. Hitung turunan kompleks $f(z)=z^4+2iz$.
38. Hitung turunan kompleks $f(z)=(z^2+1)/(z-2)$ dan domain.
39. Buktikan langsung turunan dari $f(z)=z^2$ adalah $2z$.
40. Buktikan konjugasi tidak terdiferensialkan kompleks di setiap titik.
41. Tunjukkan $|z|^2$ terdiferensialkan kompleks di asal dan tentukan turunannya.
42. Tunjukkan $|z|$ tidak terdiferensialkan kompleks di asal.
43. Untuk $f(z)=z^2$, tentukan $u,v$ dalam koordinat real dan verifikasi Cauchy–Riemann.
44. Untuk $f(z)=\bar z$, tentukan $u,v$ dan periksa kedua persamaan Cauchy–Riemann.
45. Untuk $f(x+iy)=x^2-y^2+i(2xy+x)$, temukan titik yang memenuhi persamaan Cauchy–Riemann.
46. Untuk $f(x+iy)=3x+2y+i(3y-2x)$, buktikan terdiferensialkan kompleks dan hitung turunannya.
47. Jika Jacobian real fungsi kompleks adalah $\begin{pmatrix}4&-3\\3&4\end{pmatrix}$ di suatu titik, tentukan turunan kompleks.
48. Jika Jacobian real fungsi kompleks adalah $\begin{pmatrix}1&2\\2&1\end{pmatrix}$, jelaskan apakah turunan kompleks ada.
49. Untuk fungsi bagian 8 yang memenuhi Cauchy–Riemann di asal tetapi bukan terdiferensialkan kompleks, hitung limit hasil bagi beda pada parabola $y=x^2$.
50. Buktikan diferensiabilitas kompleks mengakibatkan kontinuitas.
51. Buktikan bahwa jika turunan kompleks suatu fungsi real-valued ada di titik, turunannya harus nol.
52. Jika $f$ terdiferensialkan kompleks pada cakram terbuka dan $f'=0$ di setiap titik, apa kesimpulannya?
53. Berikan contoh fungsi dengan turunan nol di domain terbuka tak terhubung, tetapi fungsi tidak konstan secara global.
54. Cari turunan keempat dari $f(z)=1/(z-1)$ pada domain yang sesuai.
55. Hitung turunan kelima $\arctan x$ di nol melalui rumus yang berasal dari pecahan parsial kompleks.
56. Jelaskan mengapa membatalkan faktor $(z-1)$ pada $(z^2-1)/(z-1)$ belum dengan sendirinya mendefinisikan fungsi di $z=1$.

## Pembahasan latihan

1. $|3-4i|=5$. Selisih titik $3+4i$ bermodulus 5, jadi jaraknya 5.
2. Modulus setiap bilangan kompleks adalah panjang Euclidean nonnegatif, sehingga hasil $|p|$ real.
3. Eksponensial kompleks pada garis imajiner bersifat kontinu. Untuk $x=0$, nilai 1; untuk $x=1$, nilai -1. Modulus selalu satu, jadi tidak pernah nol.
4. Parameterisasikan segmen sebagai $\gamma(t)=(1-t)z+tw$ untuk $0\le t\le1$. Komposisi fungsi real kontinu dengan $\gamma$ merupakan fungsi real kontinu pada interval, sehingga teorema nilai antara berlaku.
5. Pilih subbarisan koordinat real yang konvergen melalui Bolzano–Weierstrass, lalu subbarisan lebih lanjut dengan koordinat imajiner konvergen. Kedua limit berada pada batas interval tertutup.
6. Derajat tiga, koefisien utama 1 dan $C=|1+i|+|2|=\sqrt2+2$.
7. Pilih $R=8$, karena $(\sqrt2+2)/8\lt 1/2$. Untuk $|z|\ge8$, batas bawah $|z|^3[1-C/|z|]$ minimal $|z|^3/2$.
8. Untuk $|z|\ge1$, batas bawah $|z|^2-3|z|-1\ge|z|^2-4|z|$. Jika $|z|\ge8$, maka $4/|z|\le1/2$, sehingga paling sedikit $|z|^2/2$.
9. Koersivitas memastikan di luar cakram besar nilainya lebih besar dari $|p(0)|$. Modulus kontinu mencapai minimum di cakram tertutup, dan itu menjadi minimum global karena nilai di luar lebih besar.
10. Kita ingin $\gamma^2=-2i$. Pilih $\gamma=1-i$, karena $(1-i)^2=-2i$.
11. Jika $0\lt t\lt 1/8$, maka $4t^3\lt t^2/2$. Ketaksamaan segitiga memberi $|1-t^2+4it^3|\le1-t^2+4t^3\lt 1$.
12. Kita hanya memakai keberadaan akar dari persamaan khusus $z^m=c$ untuk memilih arah lokal. Ini telah dibuktikan secara independen melalui representasi polar; tidak mengandaikan FTA.
13. $r=5$, sehingga akar $a=2,b=1$. Kedua akar $\pm(2+i)$.
14. Akar $-5$ adalah $\pm i\sqrt5$. Untuk $-i$, $r=1$, akar $\pm(1-i)/\sqrt2$.
15. Karena $12=3\cdot2^2$, ambil akar pangkat tiga, lalu akar kuadrat dua kali; pangkat ke-12 hasil terakhir sama dengan bilangan awal.
16. Ekspansi $(z_0+w)^m-c=z_0^m-c+m z_0^{m-1}w+\cdots$. Karena $m\gt 0$ dan $z_0\ne0$, koefisien linear bukan nol.
17. Pilih $v=1$ karena $\operatorname{Re}(\overline c)=2\gt 0$ (pilihan $v=i$ juga sah karena bagian realnya 3). Maka arah dengan $z^m=\delta^m$ memberi $|-c+\delta^m|^2=|c|^2-4\delta^m+\delta^{2m}\lt |c|^2$ ketika $\delta$ kecil.
18. Akar pangkat tiga dari 1 adalah $1,e^{2\pi i/3},e^{4\pi i/3}$. Faktorisasi $\prod_{k=0}^2(z-e^{2k\pi i/3})$.
19. Akar $i,-i$ masing-masing multiplikitas dua, dan 2 multiplikitas satu.
20. $p(\bar\alpha)=\overline{p(\alpha)}=0$ karena koefisien real.
21. $(x-2)^2+9=x^2-4x+13$.
22. $(x^2+1)(x^2+4)$.
23. Andaikan multiplikitas ganjil $m$. Faktor sisa tidak nol pada akar, sehingga tanda tetap dekat akar. Faktor $(x-r)^m$ berganti tanda, memaksa fungsi menjadi negatif di satu sisi. Kontradiksi.
24. Identitas produk kuadrat dengan $(A,B)=(x,2)$ dan $(C,D)=(x,3)$ memberi $(x^2-6)^2+(5x)^2$.
25. $x^4+1=(x^2)^2+1^2$.
26. Nilai di nol $-1$, negatif; jumlah kuadrat bilangan real tidak pernah negatif.
27. Ekspansi ruas kanan memberi $A^2C^2-2ABCD+B^2D^2+A^2D^2+2ABCD+B^2C^2$, yang sama dengan $(A^2+B^2)(C^2+D^2)$.
28. Segmen $[-1,4]$ pada garis real.
29. Segitiga tertutup dengan ketiga titik sudut tersebut; dalam koordinat real, $x\ge0,y\ge0,x+y\le1$.
30. Himpunan koefisien $t_j\ge0,\sum t_j=1$ tertutup terbatas dalam ruang real berdimensi hingga, sehingga kompak. Pemetaan $\sum t_j z_j$ kontinu, maka citranya kompak.
31. Dari diferensiasi faktor, $p'/p=3/(z-1)+1/(z+2)$ untuk $z\ne1,-2$.
32. $p'=(z-1)^2[3(z+2)+(z-1)]=(z-1)^2(4z+5)$. Akar 1 multiplikitas dua dan $-5/4$ multiplikitas satu, keduanya berada dalam $[-2,1]$.
33. Faktorisasi $(z-2)(z-2i)$ memberi akar 2 dan $2i$. Turunan $2z-(2+2i)$ mempunyai akar $1+i$, titik tengah segmen kedua akar.
34. Lambung konveks semua akar real adalah segmen real dari akar minimum ke maksimum. Teorema Gauss–Lucas menempatkan setiap akar turunan dalam segmen tersebut, sehingga real.
35. Segmen dari titik terdekat $q$ ke titik $z$ di dalam himpunan konveks tetap berada dalam himpunan. Fungsi jarak kuadrat sepanjang segmen mencapai minimum pada ujung parameter $t=0$. Turunan kanan di sana tidak dapat negatif.
36. $\operatorname{Re}[v/(w-z_j)]=-\operatorname{Re}[\bar v(z_j-w)]/|w-z_j|^2$. Pembilang setelah tanda minus negatif karena pemisahan ketat; penyebut positif.
37. $4z^3+2i$.
38. Turunan $[2z(z-2)-(z^2+1)]/(z-2)^2=(z^2-4z-1)/(z-2)^2$ pada $z\ne2$.
39. Hasil bagi beda $(2zh+h^2)/h=2z+h\to2z$.
40. Hasil bagi beda $\bar h/h$ tidak bergantung pada titik dasar. Sepanjang arah real nilainya 1, sepanjang imajiner murni nilainya -1. Limit tidak ada.
41. Pada nol, hasil bagi beda $|h|^2/h=\bar h\to0$. Turunan nol.
42. Sepanjang arah real positif hasil bagi $|h|/h=1$, dan sepanjang real negatif hasilnya -1. Limit tidak ada.
43. $u=x^2-y^2$, $v=2xy$. $u_x=2x=v_y$ dan $u_y=-2y=-v_x$. Parsial kontinu, sehingga turunan kompleks ada dan nilai $2x+i2y=2z$.
44. $u=x,v=-y$. $u_x=1$ sedangkan $v_y=-1$; persamaan pertama gagal. Persamaan kedua $u_y=0=-v_x$ berlaku, tetapi tidak cukup.
45. $u_x=2x=v_y$, tetapi $u_y=-2y$ dan $-v_x=-2y-1$ tidak sama pada titik mana pun. Persamaan tidak terpenuhi.
46. $u_x=v_y=3$, $u_y=2=-v_x$. Pemetaan real linear, jadi terdiferensialkan total; turunan kompleks $3-2i$.
47. Matriks berbentuk perkalian kompleks oleh $4+3i$, sehingga turunan itu ada dan bernilai $4+3i$ (asalkan Jacobian dimaksud adalah turunan total real, bukan sekadar matriks parsial yang belum terbukti menjadi turunan).
48. $u_x=v_y=1$, tetapi $u_y=2\ne-v_x=-2$. Turunan kompleks tidak ada.
49. Pada $z=x+ix^2$, nilai fungsi $x/2$. Rasio $(x/2)/(x+ix^2)=1/[2(1+ix)]\to1/2$, berbeda dari hasil nol pada sumbu real.
50. Ekspansi $f(z+h)-f(z)=f'(z)h+o(|h|)$. Kedua suku menuju nol, sehingga fungsi kontinu.
51. Karena keluaran real, hasil bagi beda sepanjang arah real menuju bilangan real $a$. Tetapi sepanjang arah imajiner, hasil bagi beda selalu imajiner murni. Jika limit bersama ada, ia harus real sekaligus imajiner murni, sehingga nol.
52. Cakram terbuka konveks dan terhubung. Hubungkan sebarang dua titik oleh ruas garis; turunan komposisi dengan parameter garis nol, maka nilai sama. Fungsi konstan.
53. Ambil domain gabungan dua cakram terbuka terpisah. Definisikan fungsi nol pada satu cakram dan satu pada cakram lain. Di tiap titik, fungsi lokal konstan dan turunan nol, namun fungsi global tidak konstan.
54. Rumus memberi $4!/(z-1)^5=24/(z-1)^5$ untuk $z\ne1$.
55. Orde lima berarti $2m+1=5$, sehingga $m=2$. Nilai $(-1)^2(4)!=24$.
56. Di $z=1$, penyebut ekspresi awal nol. Setelah membatalkan, fungsi sama dengan $z+1$ hanya di domain $z\ne1$. Untuk memperluas ke titik tersebut, kita perlu secara eksplisit menetapkan nilai 2.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Pembuktian FTA, Gauss–Lucas, atau diferensiabilitas harus menyebutkan syarat yang diperlukan.

1. Buktikan polinomial kompleks bukan konstan memiliki modulus yang menuju tak hingga ketika $|z|\to\infty$, lalu tunjukkan minimum globalnya tercapai.
2. Lanjutkan bukti FTA: andaikan minimum tercapai dengan nilai bukan nol. Gunakan suku bukan konstanta pertama dalam ekspansi lokal untuk memperoleh kontradiksi.
3. Faktorkan $x^4+2x^2+9$ sebagai faktor kuadrat real tak berakar real, lalu sajikan sebagai jumlah dua kuadrat.
4. Buktikan setiap polinomial real satu variabel nonnegatif merupakan jumlah dua kuadrat polinomial real.
5. Untuk $p(z)=(z-i)^2(z+2i)$, hitung akar turunan dan verifikasi teorema Gauss–Lucas.
6. Beri bukti Gauss–Lucas menggunakan titik terdekat dalam lambung konveks dan tanda bagian real turunan logaritmik.
7. Turunkan persamaan Cauchy–Riemann dari definisi turunan kompleks dengan pendekatan real dan imajiner.
8. Buktikan bahwa diferensiabilitas total real ditambah Cauchy–Riemann pada titik mengakibatkan diferensiabilitas kompleks.
9. Berikan fungsi kontinu yang memenuhi Cauchy–Riemann di asal tetapi tidak terdiferensialkan kompleks di sana. Verifikasi semua klaim.
10. Buktikan fungsi dengan turunan kompleks nol pada domain terbuka terhubung pasti konstan. Sebutkan mengapa hipotesis terhubung penting.

## Pembahasan evaluasi

**1.** Jika $p(z)=a_nz^n+\cdots+a_0$, dengan $a_n\ne0,n\ge1$, tetapkan $C=\sum_{j\lt n}|a_j|$.

```math
|p(z)|\ge |a_n||z|^n-C|z|^{n-1}
\ge \frac{|a_n|}2|z|^n
```

jika $|z|\ge\max(1,2C/|a_n|)$. Batas menuju tak hingga. Pilih cakram tertutup besar agar nilai di luar lebih besar dari $|p(0)|$. Modulus kontinu mencapai minimum pada cakram kompak; karena nol di dalam cakram, nilai minimum tidak melebihi $|p(0)|$. Maka ia juga minimum global.

**2.** Misalkan minimum pada $z_0$ dan $p(z_0)=a\ne0$. Ekspansi hingga $p(z_0+w)=a+b_mw^m+\cdots+b_nw^n$ dengan $m\ge1$ terkecil dan $b_m\ne0$. Pilih $\gamma$ dengan $\gamma^m=-a/b_m$ menggunakan keberadaan akar kompleks yang dibuktikan independen. Untuk $w=t\gamma$, $t\gt 0$ kecil,

```math
p(z_0+t\gamma)/a=1-t^m+\sum_{j\gt m}d_jt^j.
```

Ambil $D=\sum_{j\gt m}|d_j|$, pilih $0\lt t\lt 1$ dan $Dt\lt 1/2$. Modulus ruas kanan paling banyak $1-t^m+Dt^{m+1}\lt 1$. Ini bertentangan dengan minimum. Jadi $p(z_0)=0$.

**3.** Identitas $(x^2+3)^2-(2x)^2=x^4+2x^2+9$ memberi faktor $(x^2-2x+3)(x^2+2x+3)$, yang sama dengan $[(x-1)^2+2][(x+1)^2+2]$. Kedua faktor positif. Bentuk jumlah kuadrat yang juga langsung terlihat adalah

```math
x^4+2x^2+9=(x^2+1)^2+8=(x^2+1)^2+(2\sqrt2)^2.
```

**4.** Jika polinomial nol, representasi jelas. Jika bukan nol dan nonnegatif, koefisien utama positif dan setiap akar real bermultiplikitas genap karena faktor ganjil akan mengubah tanda. Dari FTA dan pasangan konjugat, polinomial merupakan produk konstanta positif, kuadrat faktor linear, serta faktor kuadrat $(x-a)^2+b^2$. Masing-masing dapat ditulis sebagai jumlah dua kuadrat. Identitas $(A^2+B^2)(C^2+D^2)=(AC-BD)^2+(AD+BC)^2$ mempertahankan bentuk tersebut dalam perkalian berhingga. Selesai.

**5.** Diferensiasi:

```math
p'(z)=(z-i)[2(z+2i)+(z-i)]=(z-i)(3z+3i).
```

Akar turunan $i,-i$. Lambung konveks akar asal adalah segmen garis imajiner dari $-2i$ hingga $i$. Kedua akar turunan berada dalam segmen itu.

**6.** Jika $w$ di luar lambung konveks $H$ akar, pilih $q\in H$ terdekat dengan $w$ dan $v=q-w$. Minimum kuadrat jarak pada segmen dari $q$ ke masing-masing akar $z_j$ memberi $\operatorname{Re}(\bar v(z_j-w))\ge|v|^2\gt 0$.

Karena $w$ bukan akar, turunan logaritmik adalah $\sum_jm_j/(w-z_j)$. Bagian real dari setiap $v/(w-z_j)$ bernilai $-\operatorname{Re}(\bar v(z_j-w))/|w-z_j|^2\lt 0$. Dengan semua $m_j\gt 0$, jumlah berbobot tidak nol. Maka $p'(w)\ne0$, sehingga tidak ada akar turunan di luar lambung konveks.

**7.** Misalkan $f'=a+ib$. Dengan perubahan real, definisi memberi $u_x+iv_x=a+ib$. Dengan perubahan imajiner $it$, pembagian dengan $it$ memberi $v_y-iu_y=a+ib$. Samakan bagian real dan imajiner: $u_x=v_y$ serta $u_y=-v_x$.

**8.** Jika $f=u+iv$ terdiferensialkan total sebagai pemetaan real dan persamaan Cauchy–Riemann berlaku, Jacobian real berbentuk

```math
\begin{pmatrix}a&-b\\b&a\end{pmatrix}.
```

Pemetaan linear ini sama dengan perkalian bilangan kompleks oleh $a+ib$. Maka $f(z_0+h)-f(z_0)=(a+ib)h+o(|h|)$. Bagi dengan $h\ne0$; galat menuju nol, sehingga $f'(z_0)=a+ib$.

**9.** Ambil $f(x+iy)=x^3y/(x^4+y^2)$ di luar asal dan nilai nol di asal. Karena $2|x^2y|\le x^4+y^2$, modulus fungsi tidak melebihi $|x|/2$, sehingga kontinu di asal. Fungsi nol pada kedua sumbu; maka $u_x=u_y=0$ di asal, dan karena bagian imajiner nol, kedua persamaan Cauchy–Riemann berlaku. Namun hasil bagi beda pada sumbu real nol, dan sepanjang $y=x^2$ untuk $x\gt 0$ menjadi $1/[2(1+ix)]\to1/2$. Turunan kompleks gagal.

**10.** Pada setiap ruas garis dalam domain, komposisi $f(a+t(b-a))$ memiliki turunan terhadap $t$ sebesar $f'(a+t(b-a))(b-a)=0$, sehingga konstan. Domain terbuka terhubung dapat dihubungkan melalui lintasan poligonal: himpunan titik yang dapat dijangkau dari satu titik dengan sejumlah ruas di dalam domain relatif terbuka, dan komplemennya juga relatif terbuka karena setiap titik punya cakram kecil di domain. Terhubungnya domain memaksa semua titik dapat dijangkau. Karena fungsi konstan pada tiap ruas, fungsi konstan pada seluruh domain. Jika domain tidak terhubung, masing-masing komponen dapat memiliki nilai konstanta berbeda.

### Kriteria penguasaan

Target minimal $32/40$. Ulangi soal 1–4 bila pembuktian FTA masih bergantung pada faktorisasi yang belum dibuktikan. Ulangi soal 5–6 bila pemisahan konveks atau tanda bagian real belum jelas. Soal 7–10 menuntut pembedaan antara parsial, turunan total real, dan turunan kompleks.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 26 hlm. 541–554, khususnya hlm. 547–550 mengenai kekompakan dan teorema fundamental aljabar melalui minimum modulus, hlm. 551–554 mengenai turunan kompleks, faktorisasi real, jumlah kuadrat, akar khusus tanpa trigonometrik, teorema Gauss–Lucas serta syarat turunan pada arah real dan imajiner. Persamaan Cauchy–Riemann yang diturunkan dari masalah sumber diperluas dengan ekuivalensi terhadap diferensiabilitas total real dan contoh penyangkal bahwa parsial saja cukup.

Semua contoh dan latihan disusun baru. Fungsi kompleks dasar, cabang akar dan argumen telah dibahas sebelumnya; deret pangkat kompleks serta fungsi eksponensial kompleks dan pembuktian lanjut akan dibahas pada bagian masing-masing.
