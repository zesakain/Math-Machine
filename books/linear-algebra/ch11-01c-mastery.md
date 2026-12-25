# Bab 11.1 C — Evaluasi ruang abstrak dan polinomial ortogonal

Matriks hanyalah salah satu jenis objek yang bisa berada dalam ruang vektor. Polinomial juga dapat memiliki basis, koordinat, proyeksi dan jarak. Evaluasi ini menguji kemampuan menggunakan struktur abstrak tanpa keliru memperlakukan semua objek sebagai kolom real standar.

## 1. Petunjuk

Empat kelompok utama berisi lima soal. Tunjukkan operasi yang digunakan, ruang asal dan tujuan, lalu dasar kesimpulan. Untuk integral, gunakan fungsi kontinu pada interval yang disebutkan dan hasil FTC yang sudah dipelajari. Pada soal Legendre, normalisasi yang dipakai adalah $P_n(1)=1$, bukan $P_n(0)=1$.

## 2. Soal utama

### A — Ruang vektor dan basis

**A1.** Buktikan bahwa himpunan matriks simetris real $2\times2$ merupakan subruang dari seluruh matriks real $2\times2$. Temukan basis dan dimensi.

**A2.** Apakah himpunan semua polinomial berderajat tepat tiga bersama polinomial nol merupakan ruang vektor? Berikan alasan.

**A3.** Dalam aksioma ruang vektor, buktikan $0v=0_V$ dan $(-1)v=-v$. Bedakan nol skalar dengan nol vektor.

**A4.** Tentukan koordinat $p(x)=7+5x+2x^2$ dalam basis $B=(1,1+x,1+x+x^2)$. Periksa rekonstruksi.

**A5.** Dalam $\mathcal P_3$, cari basis dan dimensi subruang $W=\{p:p(1)=p(-1)=0\}$. Buktikan bahwa basis Anda benar.

### B — Pemetaan linear

**B1.** Definisikan $T:\mathcal P_3\to\mathcal P_2$ oleh $T(p)=p'$. Buktikan linearitas, temukan matriks standar, kernel, citra dan rank.

**B2.** Definisikan $J:\mathcal P_2\to\mathcal P_3$ oleh $(Jp)(x)=\int_1^x p(t)dt$. Buktikan linearitas dan injectivity. Apakah surjective? Jelaskan.

**B3.** Jika $T:\mathcal P_1\to\mathcal P_1$ diberikan oleh $(Tp)(x)=p(2x+1)$, tentukan matriks terhadap basis $B=(1,1+x)$ pada domain dan codomain.

**B4.** Pemetaan $S(p)=p+1$ pada $\mathcal P_2$ bukan linear. Buktikan melalui dua uji berbeda.

**B5.** Definisikan $\Phi:\mathcal P_2\to\mathbb R^3$ dengan $\Phi(p)=(p(-1),p(0),p(1))^T$. Buktikan bijective, dan tentukan polinomial yang dipetakan ke $(2,1,4)^T$.

### C — Produk dalam dan proyeksi

**C1.** Pada $\mathcal P_2$, definisikan $\langle f,g\rangle=\int_0^1f(x)g(x)dx$. Buktikan definit positif, dan hitung matriks Gram basis $(1,x,x^2)$.

**C2.** Tentukan proyeksi ortogonal $x^2$ ke $\operatorname{span}\{1,x\}$ pada interval $[-1,1]$ dengan produk dalam integral. Hitung kuadrat norma residual.

**C3.** Pada fungsi kontinu di $[0,1]$, apakah $\langle f,g\rangle=f(1)g(1)$ produk dalam? Jelaskan dengan counterexample.

**C4.** Terapkan Gram–Schmidt pada $(1,x)$ untuk produk dalam $\langle f,g\rangle=\int_0^1fg$. Temukan dua polinomial ortonormal.

**C5.** Definisikan $\langle f,g\rangle_w=\int_0^1 w(x)f(x)g(x)dx$ pada fungsi kontinu, dengan $w$ kontinu, $w(x)\gt 0$ untuk semua $x$. Jelaskan mengapa merupakan produk dalam. Apa yang berubah jika bobot identik nol di seluruh interval?

### D — Legendre dan pendekatan

**D1.** Dengan produk dalam integral di $[-1,1]$, gunakan ortogonalitas terhadap $1,x$ serta normalisasi pada $x=1$ untuk membangun $P_2$.

**D2.** Gunakan rumus Rodrigues untuk memperoleh $P_3$, lalu periksa $\langle P_3,x\rangle=0$ secara langsung.

**D3.** Temukan koefisien ekspansi $x^3$ pada basis $(P_0,P_1,P_2,P_3)$.

**D4.** Tentukan proyeksi $x^4$ pada $\operatorname{span}\{P_0,P_2\}$ dan kuadrat norma residualnya.

**D5.** Mengapa rumus Rodrigues menghasilkan polinomial berderajat $n$ yang ortogonal terhadap polinomial berderajat kurang dari $n$? Jelaskan faktor batas pada setiap langkah integrasi parsial khusus.

## 3. Tantangan opsional

**T1.** Buktikan $\dim\mathcal P_n=n+1$ dan bahwa evaluasi pada $n+1$ titik real berbeda merupakan isomorfisme ke $\mathbb R^{n+1}$.

**T2.** Buktikan $\|P_n\|^2=2/(2n+1)$ untuk produk dalam integral di $[-1,1]$ menggunakan rumus Rodrigues dan integrasi parsial khusus. Anda boleh menurunkan dahulu recurrence untuk $I_n=\int_{-1}^1(1-x^2)^n dx$.

**T3.** Dengan produk dalam integral di $[0,1]$, cari proyeksi fungsi $f(x)=x^3$ ke $\mathcal P_1$ dan buktikan bahwa proyektor linear.

**T4.** Misalkan $\mathcal P_n$ dilengkapi produk dalam integral pada $[-1,1]$. Untuk $T(p)=p'$ sebagai pemetaan $\mathcal P_n\to\mathcal P_n$, apakah $T$ self-adjoint? Berikan argumen untuk $n\ge1$, dan perlakukan $n=0$.

## 4. Pembahasan A

**A1.** Matriks nol simetris. Jika $A^T=A$, $B^T=B$, dan $\alpha,\beta$ real, maka

```math
(\alpha A+\beta B)^T=\alpha A+\beta B.
```

Jadi tertutup terhadap kombinasi linear. Setiap matriks simetris berbentuk $\begin{pmatrix}a&b\\b&c\end{pmatrix}$ dan dapat ditulis unik sebagai

```math
a\begin{pmatrix}1&0\\0&0\end{pmatrix}
+b\begin{pmatrix}0&1\\1&0\end{pmatrix}
+c\begin{pmatrix}0&0\\0&1\end{pmatrix}.
```

Ketiga matriks basis bebas linear berdasarkan entri berbeda; dimensi tiga.

**A2.** Tidak. Polinomial $x^3$ dan $-x^3+x$ keduanya berderajat tiga, tetapi jumlahnya $x$ berderajat satu dan bukan nol. Jadi tidak tertutup terhadap penjumlahan. Sebaliknya, polinomial berderajat **paling tinggi** tiga, bersama nol, membentuk ruang vektor.

**A3.** Dengan distributivitas skalar,

```math
0v=(0+0)v=0v+0v.
```

Tambahkan invers aditif dari $0v$ di kedua sisi; hasilnya $0v=0_V$. Selanjutnya

```math
v+(-1)v=(1-1)v=0v=0_V,
```

jadi $(-1)v$ adalah invers aditif dari $v$. Dua nol hidup dalam struktur berbeda, walaupun notasi sehari-hari sering sama.

**A4.** Misalkan $p=a+b(1+x)+c(1+x+x^2)$. Cocokkan koefisien $x^2$, $x$, konstanta:

```math
c=2,\qquad b+c=5,\qquad a+b+c=7.
```

Maka $[p]_B=(2,3,2)^T$. Rekonstruksi $2+3(1+x)+2(1+x+x^2)=7+5x+2x^2$.

**A5.** Teorema faktor memberi bahwa $p(1)=0$ berarti $x-1$ membagi $p$. Karena $p(-1)=0$ dan $-1$ berbeda dari $1$, faktor $x+1$ juga membagi hasil bagi. Jadi $p=(x^2-1)(a+bx)$, karena derajat paling tinggi tiga. Maka basisnya $(x^2-1,x^3-x)$, keduanya bebas karena koefisien pangkat tertinggi berbeda. Dimensi dua.

## 5. Pembahasan B

**B1.** Turunan memenuhi $(\alpha p+\beta q)'=\alpha p'+\beta q'$. Terhadap basis domain $(1,x,x^2,x^3)$ dan tujuan $(1,x,x^2)$,

```math
[T]=\begin{pmatrix}0&1&0&0\\0&0&2&0\\0&0&0&3\end{pmatrix}.
```

Kernel adalah polinomial konstan. Citra seluruh $\mathcal P_2$, karena setiap polinomial berderajat paling tinggi dua memiliki antiturunan di $\mathcal P_3$. Jadi rank tiga dan nullity satu.

**B2.** Linearitas integral memberi linearitas $J$. Jika $Jp=0$ sebagai fungsi, FTC memberi $(Jp)'=p=0$. Jadi injective. Namun semua polinomial citra memenuhi $(Jp)(1)=0$, sedangkan polinomial konstan satu tidak. Karena itu tidak surjective ke $\mathcal P_3$. Citra persis subruang polinomial yang lenyap di $1$: jika $q(1)=0$, pilih $p=q'$.

**B3.** $T(1)=1$ memberi kolom $(1,0)^T$. Selanjutnya

```math
T(1+x)=2+2x=2(1+x).
```

Jadi kolom kedua $(0,2)^T$ dan matriks terhadap basis itu $\operatorname{diag}(1,2)$. Menggunakan koefisien terhadap $(1,x)$ untuk kolom kedua akan memberi representasi yang berbeda basis dan keliru untuk pertanyaan ini.

**B4.** Pertama, $S(0)=1\ne0$, sedangkan semua pemetaan linear mengawetkan nol. Kedua, untuk $p=q=x$, $S(p+q)=2x+1$ tetapi $S(p)+S(q)=2x+2$. Jadi penjumlahan tidak diawetkan.

**B5.** Evaluasi pada titik tetap linear. Jika $p$ dalam kernel, polinomial berderajat paling tinggi dua mempunyai tiga akar berbeda, sehingga $p=0$. Karena kedua ruang berdimensi tiga, injectivity memberikan surjectivity. Untuk data yang diberikan, tulis $p=a+bx+cx^2$. Dari $p(0)=1$, $a=1$. Persamaan lain $-b+c=1$, $b+c=3$ memberi $b=1,c=2$. Hasil $p(x)=1+x+2x^2$.

## 6. Pembahasan C

**C1.** Bilinearitas dan simetri mengikuti integral. Untuk $p\ne0$ sebagai polinomial, ada titik interior tempat $p(x)\ne0$, sebab polinomial tidak dapat mempunyai takhingga akar kecuali identik nol. Kekontinuan memberi interval di mana $p(x)^2\gt 0$, sehingga $\langle p,p\rangle\gt 0$. Gram adalah

```math
G=\begin{pmatrix}
1&1/2&1/3\\
1/2&1/3&1/4\\
1/3&1/4&1/5
\end{pmatrix}.
```

Ini matriks Hilbert ukuran tiga, dan definit positif dari sifat Gram basis.

**C2.** Pada interval simetris, $1$ dan $x$ ortogonal. Koefisien terhadap $1$ adalah $(2/3)/2=1/3$, sedangkan koefisien terhadap $x$ nol karena fungsi $x^3$ ganjil. Proyeksi $p=1/3$. Residual memenuhi

```math
\|x^2-1/3\|^2
=\int_{-1}^1(x^2-1/3)^2dx
=\frac25-\frac49+\frac29=\frac8{45}.
```

**C3.** Tidak definit positif. Fungsi $f(x)=1-x$ bukan fungsi nol, tetapi $f(1)=0$ dan $\langle f,f\rangle=0$. Ini bentuk bilinear semidefinit; tidak cukup untuk produk dalam pada seluruh ruang.

**C4.** Norma $1$ pada interval ini adalah satu. Kurangkan proyeksi $x$ pada konstanta, yakni $1/2$. Lalu

```math
\|x-1/2\|^2=\int_0^1(x-1/2)^2dx=\frac1{12}.
```

Maka basis ortonormal $(1,\sqrt{12}(x-1/2))$. Verifikasi integral fungsi kedua nol dan integral kuadratnya satu.

**C5.** Simetri dan bilinearitas diwarisi dari integral. Untuk $f$ nonnol, kekontinuan dan $w\gt 0$ memberi subinterval tempat $w(x)f(x)^2\gt 0$. Jadi $\langle f,f\rangle_w\gt 0$. Jika $w$ identik nol, setiap inner product bernilai nol, termasuk pada fungsi nonnol, sehingga gagal definit positif.

## 7. Pembahasan D

**D1.** Tulis $P_2=ax^2+bx+c$. Ortogonal terhadap $x$ memberi $b=0$ karena bagian lain ganjil setelah dikalikan $x$. Ortogonal terhadap $1$ memberi $2a/3+2c=0$, atau $c=-a/3$. Syarat $P_2(1)=1$ memberi $2a/3=1$. Maka

```math
P_2(x)=\frac{3x^2-1}{2}.
```

**D2.** Rumus Rodrigues adalah

```math
P_3(x)=\frac{1}{2^3 3!}\frac{d^3}{dx^3}(x^2-1)^3=\frac{5x^3-3x}{2}.
```

Setelah dikalikan $x$,

```math
\langle P_3,x\rangle=\frac12\left(5\frac25-3\frac23\right)=0.
```

**D3.** Dari D2, $5x^3-3x=2P_3$. Karena $P_1=x$, kita punya

```math
x^3=\frac35P_1+\frac25P_3.
```

Koefisien terhadap $P_0,P_2$ adalah nol. Periksa dengan substitusi.

**D4.** Rodrigues memberi $P_4=(35x^4-30x^2+3)/8$. Dari D1, $x^2=(2P_2+1)/3$. Maka

```math
x^4=\frac15 P_0+\frac47P_2+\frac8{35}P_4.
```

Karena keluarga Legendre ortogonal, proyeksi pada ruang yang diminta adalah $(1/5)P_0+(4/7)P_2$. Residual $(8/35)P_4$. Norma kuadrat $P_4$ adalah $2/9$ (T2 atau integrasi kuadrat langsung). Jadi $\|r\|^2=128/11025$.

**D5.** Polinomial $(x^2-1)^n$ memiliki faktor $(x-1)^n(x+1)^n$. Oleh sebab itu, setiap turunan berorde kurang dari $n$ masih lenyap pada dua titik ujung. Rumus Rodrigues berdiferensiasi $n$ kali menghasilkan derajat $2n-n=n$ dengan koefisien terdepan nonnol. Untuk $q$ berderajat kurang dari $n$, gunakan aturan produk dan FTC untuk memindahkan turunan satu per satu pada integral

```math
\int_{-1}^1 q(x)\frac{d^n}{dx^n}(x^2-1)^n dx.
```

Setiap suku batas lenyap oleh sifat faktor tadi. Setelah $n$ langkah, integral berisi $q^{(n)}=0$, sehingga ortogonalitas terbukti. Ini derivasi khusus dari kalkulus dasar; teknik integrasi parsial umum dipelajari pada Calculus II.

## 8. Pembahasan tantangan

**T1.** Basis monomial $(1,x,\ldots,x^n)$ membentang $\mathcal P_n$ menurut definisi koefisien; independensi mengikuti keunikan koefisien polinomial. Dimensi $n+1$. Pemetaan evaluasi linear; kernel berisi polinomial yang lenyap di semua $n+1$ titik. Polinomial nonnol berderajat paling tinggi $n$ memiliki paling banyak $n$ akar berbeda. Jadi kernel nol, dan melalui rank-nullity pemetaan dengan dimensi domain sama dengan tujuan ialah bijective.

**T2.** Tulis $a_n=(2n)!/(2^n(n!)^2)$, koefisien terdepan $P_n$ dari Rodrigues. Karena $P_n-a_nx^n$ berderajat kurang dari $n$ dan ortogonal pada $P_n$,

```math
\|P_n\|^2=a_n\int_{-1}^1 x^n P_n(x)dx.
```

Gunakan Rodrigues serta $n$ langkah integrasi parsial, dengan seluruh suku batas lenyap. Turunan $x^n$ ke-$n$ ialah $n!$; tanda $(-1)^n$ dibatalkan oleh $(x^2-1)^n=(-1)^n(1-x^2)^n$. Maka

```math
\int_{-1}^1 x^n P_n(x)dx=\frac{I_n}{2^n},
\qquad I_n=\int_{-1}^1(1-x^2)^n dx.
```

Untuk $n\ge1$, integralkan turunan $x(1-x^2)^n$ yang nol di kedua ujung:

```math
0=I_n-2n\int_{-1}^1 x^2(1-x^2)^{n-1}dx
=I_n-2n(I_{n-1}-I_n).
```

Jadi $I_n=2n I_{n-1}/(2n+1)$ dan $I_0=2$. Produk dapat ditulis $I_n=2^{2n+1}(n!)^2/(2n+1)!$. Kalikan dengan $a_n/2^n$:

```math
\|P_n\|^2
=\frac{(2n)!}{2^{2n}(n!)^2}
  \frac{2^{2n+1}(n!)^2}{(2n+1)!}
=\frac2{2n+1}.
```

**T3.** Gunakan basis $1,x-1/2$ yang ortogonal dari C4. Koefisien pertama $\int_0^1x^3dx=1/4$. Untuk basis kedua, pembilang $\int_0^1x^3(x-1/2)dx=1/5-1/8=3/40$, penyebut $1/12$. Jadi koefisien $9/10$. Proyeksi

```math
p(x)=\frac14+\frac9{10}(x-1/2)=\frac9{10}x-\frac15.
```

Secara umum, proyektor ortogonal pada ruang dengan basis ortogonal tetap $q_i$ diberikan oleh

```math
\Pi f=\sum_i\frac{\langle f,q_i\rangle}{\langle q_i,q_i\rangle}q_i.
```

Karena inner product real linear pada argumen pertama dan penyebut tetap nonnol, $\Pi(\alpha f+\beta g)=\alpha\Pi f+\beta\Pi g$.

**T4.** Untuk $n\ge1$, ambil $p=1,q=x$. Kita punya $Tp=0$ dan $Tq=1$. Maka $\langle Tp,q\rangle=0$, tetapi $\langle p,Tq\rangle=\int_{-1}^11dx=2$. Jadi bukan self-adjoint. Untuk $n=0$ turunan adalah pemetaan nol, yang self-adjoint.

## 9. Gerbang penguasaan dan sumber

Target: minimum 64 dari 80 poin keseluruhan dan 14 dari 20 pada tiap kelompok. Jika salah mengidentifikasi ruang atau basis, ulangi kelompok A–B sebelum mencoba Legendre.

Kredit: R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, versi pengguna 15 Agustus 2023, §5.7 hlm. 184–191, dengan §5.6 hlm. 173–184 untuk Hilbert Gram. R5c koreksi resmi penulis memisahkan normalisasi di titik $1$ dari salah ketik sumber. Evaluasi menggunakan latihan dan pembahasan orisinal; pembuktian integral khusus diturunkan dari Calculus I. Tidak mengklaim teknik integral umum Calculus II selesai.
