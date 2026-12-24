# Bab PC 5.1 C — Pemetaan fraksional-linear dan geometri proyektif satu dimensi

Dalam bab sebelumnya, kita telah melihat bahwa bentuk hasil bagi dua polinomial dapat memiliki titik terlarang. Kini kita menyelidiki kelas yang lebih khusus: pembilang dan penyebut masing-masing paling tinggi berderajat satu.

Kelas ini cukup kaya untuk memperlihatkan persoalan penting pada komposisi, invers, dan perubahan koordinat. Kita akan memisahkan pemetaan real biasa, yang dapat kehilangan satu titik, dari perluasannya pada garis proyektif.

**Prasyarat:** fungsi, domain dan citra, invers, komposisi, persamaan linear/kuadrat, serta determinan matriks $2\times2$ dari Basic Math. Semua koefisien dan masukan mula-mula real.

## 1. Definisi, determinan, dan domain

Pemetaan fraksional-linear (*fractional-linear transformation*) memiliki bentuk

```math
f(x)=\frac{ax+b}{cx+d}.
```

Istilah fraksional mengacu pada bentuk pecahan; linear mengacu pada ekspresi di pembilang dan penyebut (berderajat paling tinggi satu). Pada kasus nondegenerat, pemetaan ini disebut juga transformasi Möbius, menurut nama August Ferdinand Möbius.

Kita menyusun koefisien dalam matriks

```math
M=\begin{pmatrix}a&b\\ c&d\end{pmatrix},
\qquad \Delta=ad-bc.
```

$\Delta$ ialah determinan. Dalam bahasa asal, *determinant* berhubungan dengan menentukan; di sini satu bilangan tersebut menentukan apakah kelas pemetaan memiliki invers yang sesuai.

Tidak setiap pilihan empat koefisien menghasilkan pemetaan yang dapat diinvers. Kita mulai dengan asumsi bahwa $\Delta\ne0$. Ini menjamin $c,d$ tidak sekaligus nol.

### Kasus pertama: penyebut konstan

Jika $c=0$, syarat $\Delta=ad\ne0$ menjamin $a\ne0$ dan $d\ne0$. Maka

```math
f(x)=\frac adx+\frac bd.
```

Ini fungsi afin dengan kemiringan nonnol, terdefinisi pada seluruh $\mathbb R$, dan citranya seluruh $\mathbb R$. Jadi ia merupakan bijeksi $\mathbb R\to\mathbb R$.

Kata afin (*affine*) berkaitan dengan afinitas, suatu hubungan; secara matematis di sini artinya pemetaan skala dengan kemiringan tetap, diikuti translasi. Fungsi $mx+b$ tidak disebut linear dalam pengertian ruang vektor jika $b\ne0$.

### Kasus kedua: penyebut berderajat satu

Jika $c\ne0$, penyebut nol ketika $x=-d/c$. Titik ini tidak termasuk domain real yang maksimal.

```math
S_f=\mathbb R\setminus\{-d/c\}.
```

Tidak ada pencoretan yang bisa mengembalikan titik tersebut secara langsung pada kasus nondegenerat. Untuk melihatnya, masukkan $x=-d/c$ ke pembilang:

```math
a(-d/c)+b=\frac{bc-ad}{c}=-\frac{\Delta}{c}\ne0.
```

Artinya titik terlarang bukan hasil dari faktor sama di atas dan bawah.

Sekarang ubah bentuk fungsi dengan pembagian polinomial:

```math
f(x)=\frac ac-\frac{\Delta}{c(cx+d)}.
```

Suku kedua tak pernah nol pada domain, karena $\Delta\ne0$. Maka nilai $a/c$ tidak pernah dicapai.

Apakah semua real selain $a/c$ dicapai? Kita akan menjawabnya dengan menyelesaikan persamaan invers di bagian berikutnya.

Contoh:

```math
f(x)=\frac{3x-2}{x+4},\qquad \Delta=14.
```

Domainnya mengecualikan -4. Nilai 3 tidak pernah dicapai karena $f(x)=3-14/(x+4)$. Diagram domain dan citra harus memiliki titik yang dikeluarkan berbeda: -4 dari masukan, 3 dari keluaran.

**Kredit:** R4, Spivak, *Calculus*, edisi keempat (2008), Bab 3 problem 8 hlm. 50; R7, Courant–Robbins, revisi Stewart, *What Is Mathematics?*, edisi kedua (1996), Bab VI §1, hlm. 273–289 (pemetaan fraksional-linear dan proyektif). R1 Lang, *Basic Mathematics* (1971), §14.2, hlm. 351–359, komposisi dan invers sebagai pemetaan dengan tipe domain/kodomain.

## 2. Membuktikan bijektivitas dan menemukan invers

Untuk menemukan semua masukan yang menghasilkan keluaran $y$, mulai dengan persamaan

```math
y=\frac{ax+b}{cx+d},\qquad cx+d\ne0.
```

Kalikan dengan penyebut yang tidak nol:

```math
y(cx+d)=ax+b.
```

Kumpulkan suku yang mengandung $x$:

```math
(a-cy)x=dy-b.
```

Jika $a-cy\ne0$, satu-satunya kandidat adalah

```math
x=\frac{dy-b}{a-cy}.
```

Kandidat harus diperiksa terhadap domain asal. Substitusi menghasilkan

```math
cx+d=\frac{c(dy-b)+d(a-cy)}{a-cy}
=\frac{\Delta}{a-cy}\ne0.
```

Maka kandidat sah. Persamaan yang telah diturunkan dapat dibalik langkah demi langkah, karena penyebut diketahui nonnol. Jadi kandidat sungguh menghasilkan keluaran $y$.

Jika $c\ne0$, nilai $y=a/c$ tidak memenuhi syarat. Semua nilai lain mempunyai tepat satu prapeta. Jika $c=0$, syarat $a-cy=a\ne0$ terpenuhi untuk seluruh real.

Akibatnya, untuk $c\ne0$ kita dapat menyatakan tipe bijeksi berikut:

```math
f:S_f=\mathbb R\setminus\{-d/c\}
\longrightarrow
T_f=\mathbb R\setminus\{a/c\}.
```

Kodomain $\mathbb R$ boleh dipilih jika kita hanya ingin menyatakan sebuah fungsi, tetapi dengan pilihan itu $f$ tidak surjektif. Agar invers berupa fungsi pada seluruh kodomain, kita harus memilih kodomain sama dengan citra $T_f$.

Inversnya:

```math
f^{-1}:T_f\to S_f,\qquad f^{-1}(y)=\frac{dy-b}{-cy+a}.
```

Rumus tersebut berkoefisien dalam matriks

```math
M^\sharp=\begin{pmatrix}d&-b\\ -c&a\end{pmatrix}.
```

Matriks $M^\sharp$ berbeda dari invers matriks $M^{-1}=M^\sharp/\Delta$ jika $\Delta\ne1$. Namun keduanya memberikan fungsi fraksional-linear yang sama: mengalikan semua koefisien dengan konstanta nonnol tidak mengubah hasil bagi ataupun domainnya.

Contoh fungsi sebelumnya $f(x)=(3x-2)/(x+4)$. Kita temukan

```math
f^{-1}(y)=\frac{4y+2}{3-y},
\qquad y\ne3.
```

Jika $x=0$, maka $f(0)=-1/2$. Nilai invers pada $-1/2$ adalah 0. Ini pemeriksaan contoh; formula umum di atas telah membuktikan kedua identitas invers pada tipe yang benar.

### Bukti langsung injektivitas melalui selisih

Untuk $u,v$ di domain, kurangkan keluaran:

```math
f(u)-f(v)=
\frac{(au+b)(cv+d)-(av+b)(cu+d)}
{(cu+d)(cv+d)}.
```

Suku $acuv$ dan $bd$ saling menghapus. Suku yang tersisa ialah $(ad-bc)(u-v)$. Karena itu,

```math
f(u)-f(v)=\frac{\Delta(u-v)}{(cu+d)(cv+d)}.
```

Penyebut nonnol dan $\Delta\ne0$. Bila $f(u)=f(v)$, maka $u-v=0$. Jadi $u=v$.

Identitas selisih akan penting lagi saat kita membuktikan invariansi rasio silang.

**Kredit:** R4 problem 8 hlm. 50 sebagai motivasi kelas pemetaan; R1 §14.2 hlm. 351–353, 357–358, tipe komposisi/invers serta injektivitas dan surjektivitas.

## 3. Komposisi dan matriks: rumus bukan keseluruhan pemetaan

Ambil dua pemetaan nondegenerat,

```math
f(x)=\frac{ax+b}{cx+d},
\qquad
g(y)=\frac{ey+h}{iy+j}.
```

Untuk menghitung $(g\circ f)(x)$, kita harus terlebih dahulu mempunyai $x\in S_f$ dan $f(x)\in S_g$. Ini syarat definisi komposisi.

Pada masukan yang memenuhi syarat tersebut,

```math
(g\circ f)(x)=
\frac{e(ax+b)+h(cx+d)}{i(ax+b)+j(cx+d)}.
```

Susun koefisien:

```math
(g\circ f)(x)=
\frac{(ea+hc)x+(eb+hd)}
{(ia+jc)x+(ib+jd)}.
```

Jika $N=\begin{pmatrix}e&h\\ i&j\end{pmatrix}$, matriks koefisien baru adalah hasil kali $NM$. Urutan penting: $f$ dilakukan dahulu, sehingga $M$ berada di kanan.

Ekspansi determinan hasil kali matriks dua kali dua memberi

```math
\det(NM)=(ej-hi)(ad-bc)=\det N\,\det M.
```

Karena kedua determinan nonnol, hasil kali juga nonnol. Rumus gabungan adalah fraksional-linear nondegenerat.

Namun domain hasil komposisi **real biasa** belum tentu sama dengan domain maksimal rumus gabungan.

### Contoh ketika penyederhanaan menyembunyikan titik terlarang

Ambil $f(x)=1/(x-3)$ dan $g(y)=1/y$. Kedua fungsi punya determinan nonnol. Untuk menyusun $g\circ f$, mula-mula perlu $x\ne3$. Nilai $f(x)$ tidak pernah nol, sehingga kondisi $g$ terpenuhi untuk semua masukan itu.

Dari rumus,

```math
(g\circ f)(x)=\frac1{1/(x-3)}=x-3,\qquad x\ne3.
```

Rumus $x-3$ sendiri terdefinisi pada seluruh real. Tetapi hasil komposisi tidak terdefinisi di $x=3$ karena langkah pertama tidak sah di sana. Menambahkan titik tersebut membentuk perluasan, bukan identitas pemetaan yang sama.

Contoh dengan dua titik terlarang: gunakan $f(x)=1/x$ dan $g(y)=1/(y-2)$. Domain langkah pertama mengecualikan 0. Langkah kedua mengecualikan $y=2$, yaitu masukan $x=1/2$.

```math
(g\circ f)(x)=\frac{x}{1-2x},
\qquad x\ne0,\tfrac12.
```

Rumus akhir mempunyai penyebut nol pada $1/2$ saja. Titik 0 masih terlarang karena langkah pertama. Nilai gabungan tidak boleh dihitung di sana.

Citra komposisi pun dapat kehilangan nilai tambahan. Dalam contoh kedua, rumus maksimal mempunyai citra $\mathbb R\setminus\{-1/2\}$. Karena masukan 0 dikeluarkan dan rumus maksimal injektif, keluaran 0 ikut hilang. Maka citra komposisi tepat $\mathbb R\setminus\{-1/2,0\}$.

### Resep domain yang benar

1. Tulis domain asli $f$.
2. Bila $g$ memiliki titik terlarang, cari semua prapetanya melalui $f$, hanya pada domain langkah pertama.
3. Keluarkan prapeta tersebut.
4. Sederhanakan rumus pada domain yang baru saja ditemukan.
5. Jika menyatakan citra atau invers, perhatikan semua masukan yang dikeluarkan, bukan hanya titik nol penyebut akhir.

Jika $g$ afin nondegenerat, tidak ada titik terlarang pada langkah kedua. Jika $g$ nonafin dan titik terlarangnya kebetulan merupakan nilai yang tidak pernah dicapai $f$, tidak ada pengecualian tambahan.

**Kredit:** R1 §14.2 hlm. 351–352, 358, komposisi dengan syarat domain dan invers; R7 VI §1 hlm. 273–289, struktur pemetaan fraksional-linear/proyektif. Bukti matriks, urutan dan contoh pengecualian disusun orisinal.

## 4. Determinan nol: fungsi degenerat dan jebakan pencoretan

Kita kembali ke bentuk awal tanpa asumsi $\Delta\ne0$. Syarat minimal untuk mempunyai masukan real adalah $c,d$ tidak sekaligus nol.

Jika $\Delta=0$ serta $c\ne0$, maka $ad=bc$. Ambil $k=a/c$; dari kesamaan ini diperoleh $b=kd$. Maka

```math
ax+b=k(cx+d).
```

Untuk $x\ne-d/c$, hasil baginya adalah $k$. Jadi fungsi konstan dengan satu titik terlarang. Mencoret faktor hanya sah pada domain awal.

Sebagai contoh,

```math
f(x)=\frac{6x-12}{2x-4}=3,\qquad x\ne2.
```

Nilai 3 tidak menentukan masukan yang unik. Tidak ada invers sebagai fungsi pada citra yang mengembalikan semua masukan, karena dua masukan berbeda mempunyai keluaran sama.

Jika $c=0$ dan $d\ne0$, determinan $\Delta=ad=0$ berarti $a=0$. Pemetaan konstan $b/d$ terdefinisi pada seluruh real, dan tetap tidak injektif.

Jika $c=d=0$, tidak ada masukan real yang membuat penyebut nonnol. Rumus ini tidak menentukan pemetaan pada domain real tak kosong. Bahkan jika pembilang juga nol, hasil bagi nol dengan nol tidak didefinisikan.

*Degenerasi* berkaitan dengan perubahan dari keadaan umum menjadi keadaan khusus yang kehilangan struktur. Di sini determinan nol menyebabkan baris koefisien menjadi bergantung; peta tidak lagi bijektif pada domain real maksimal.

Kita mengecualikan kemungkinan membatasi fungsi konstan hanya pada satu titik dan menyatakan ia bijektif atas satu titik: itu pemetaan lain dengan domain yang sengaja diperkecil, bukan sifat fungsi dengan domain maksimal yang sedang kita klasifikasikan.

**Kredit:** R4 problem 8 hlm. 50 (motivasi mencari syarat pada koefisien); R7 VI §1 hlm. 273–289. Klasifikasi degenerasi di sini melengkapi analisis domain secara eksplisit.

## 5. Involusi: kapan dua penerapan mengembalikan masukan?

Involusi (*involution*) adalah pemetaan $f:S\to S$ yang memenuhi $f\circ f=I_S$, dengan $I_S(x)=x$. Ia boleh merupakan identitas; jika dikehendaki orde tepat dua, identitas dikecualikan.

Pada fungsi real fraksional-linear nondegenerat, kita harus memperhatikan apakah $S_f=T_f$. Untuk $c\ne0$, kondisi ini setara dengan $-d/c=a/c$, yaitu $a+d=0$. Jika $c=0$, keduanya seluruh real.

Kita akan memperoleh karakterisasi yang seragam memakai matriks. Definisikan jejak matriks (*trace*) sebagai jumlah elemen diagonal:

```math
\tau=a+d.
```

### Dua matriks kapan menyatakan fungsi yang sama?

Pertama, matriks yang berbeda hanya dengan faktor skalar nonnol menyatakan fungsi yang sama. Kita perlu juga fakta kebalikannya khusus untuk identitas: jika suatu matriks nondegenerat $K=\begin{pmatrix}A&B\\ C&D\end{pmatrix}$ menghasilkan fungsi identitas pada tak terhingga banyak masukan yang sah, maka

```math
\frac{Ax+B}{Cx+D}=x.
```

Kalikan dengan penyebut sah. Kita memperoleh

```math
Cx^2+(D-A)x-B=0.
```

Polinomial berderajat paling tinggi dua yang bernilai nol pada tak terhingga banyak masukan harus polinomial nol (teorema batas akar). Jadi $C=0$, $B=0$, dan $D=A$. Determinan tak nol menjamin $A\ne0$. Maka $K$ adalah matriks skalar nonnol $AI$.

Jika dua matriks nondegenerat $K,L$ menghasilkan fungsi yang sama pada tak terhingga banyak masukan bersama, komposisi dengan peta dari $L^{-1}$ menghasilkan identitas pada masukan tersebut. Maka $L^{-1}K$ berupa skalar taknol, sehingga $K$ dan $L$ berbeda hanya dengan faktor skalar. Semua operasi dilakukan pada domain komposisi yang sah; peta invers pasti terdefinisi pada keluaran $L$ untuk masukan bersama.

### Klasifikasi dari kuadrat matriks

Apabila $f(f(x))=x$ pada semua masukan yang komposisinya sah, matriks komposisi ialah $M^2$. Karena $f$ nondegenerat, domain komposisi kehilangan paling banyak dua titik; ia tak terhingga dan bukan kosong. Hasil di atas mengharuskan

```math
M^2=\lambda I,\qquad \lambda\ne0.
```

Perkalian langsung memberi identitas dua kali dua:

```math
M^2-\tau M+\Delta I=0.
```

Untuk memeriksa, hitung entri $M^2$: diagonal kiri atas $a^2+bc$, diagonal kanan bawah $d^2+bc$, dan entri luar diagonal $b(a+d)$ serta $c(a+d)$. Ini menghasilkan identitas persis.

Substitusikan $M^2=\lambda I$:

```math
\tau M=(\lambda+\Delta)I.
```

Jika $\tau=0$, tidak ada syarat baru pada $M$ di luar determinan taknol. Jika $\tau\ne0$, bagi dengan $\tau$: $M$ harus matriks skalar nonnol.

Sebaliknya, jika $M$ skalar nonnol, $f$ adalah identitas. Jika $\tau=0$, identitas matriks memberi $M^2=-\Delta I$, yang menyatakan identitas proyektif.

Perlu memastikan bahwa komposisi real biasa memang terdefinisi di seluruh $S_f$. Bila $c=0$, domain dan citra sama-sama seluruh real. Bila $c\ne0$, $\tau=0$ membuat $a/c=-d/c$, sehingga domain sama dengan citra. Jadi penerapan kedua selalu sah.

**Kesimpulan:** dengan $\Delta\ne0$, fungsi real maksimal merupakan involusi tepat ketika

```math
a+d=0\quad\text{atau}\quad
b=c=0,\ a=d\ne0.
```

Kondisi kedua adalah identitas. Tidak ada kasus tambahan nondegenerat yang hanya memenuhi persamaan pada domain komposisi tetapi bukan involusi pada seluruh domain asal.

### Contoh dan noncontoh

1. $f(x)=4-x$ adalah involusi afin: matriks $\begin{pmatrix}-1&4\\ 0&1\end{pmatrix}$ berjejak nol. Penerapan dua kali memberi $4-(4-x)=x$.
2. $f(x)=(2x+5)/(x-2)$ memiliki jejak nol dan determinan -9. Domain/citra mengecualikan 2. Penerapan dua kali mengembalikan setiap masukan dalam domain.
3. $f(x)=x+1$ tidak involutif. Dua penerapan menghasilkan $x+2$.
4. $f(x)=(x+1)/(x+3)$ tidak involutif. Determinan 2, jejak 4, dan matriks bukan skalar.

### Mengapa syarat domain tak kosong harus disebut?

Misalkan $f$ degenerat konstan dengan keluaran $k$.

Jika $k$ berada di domain, komposisi $f(f(x))=k$ pada seluruh domain. Karena domain maksimal tak terhingga, komposisi tidak mungkin sama dengan $x$ untuk semua $x$.

Jika $k$ tidak berada di domain, maka domain komposisi kosong. Contoh $f(x)=(2x-4)/(x-2)=2$ untuk $x\ne2$. Pernyataan “untuk semua masukan yang komposisinya sah, $f(f(x))=x$” benar secara logika karena tidak ada masukan seperti itu. Kebenaran kosong (*vacuous truth*) bukan bukti invertibilitas atau involusi.

Dengan kata lain, soal klasifikasi memakai syarat determinan nonnol dan domain nyata yang sesuai. Kasus degenerat atau domain kosong dianalisis terpisah, bukan diselundupkan sebagai solusi involusi.

**Kredit:** R4 Bab 3 problem 8, hlm. 50 (persamaan dua penerapan pada masukan yang sah; OCR simbol penyebut tidak sempurna tetapi struktur soal jelas); R1 §14.2 hlm. 353–359, iterasi dan invers. Klasifikasi matriks serta analisis kebenaran kosong merupakan pembuktian tambahan.

## 6. Titik tetap dan perbedaan dengan involusi

Sebuah titik tetap (*fixed point*) adalah masukan $x$ yang berada di domain dan memenuhi $f(x)=x$. Tidak sama dengan involusi: involusi mensyaratkan dua penerapan memulihkan masukan, sedangkan titik tetap hanya membutuhkan satu penerapan untuk titik tertentu.

Untuk fungsi fraksional-linear nondegenerat, persamaan titik tetap adalah

```math
\frac{ax+b}{cx+d}=x,\qquad cx+d\ne0.
```

Setelah dikalikan dengan penyebut sah, diperoleh

```math
cx^2+(d-a)x-b=0.
```

Jika $c\ne0$, titik terlarang $-d/c$ tidak dapat menjadi solusi persamaan ini: substitusinya menghasilkan $\Delta/c\ne0$. Jadi semua akar real persamaan kuadrat tersebut sah.

Diskriminan persamaan titik tetap ialah

```math
(d-a)^2+4bc=\tau^2-4\Delta.
```

Jika $c\ne0$, tanda diskriminan menunjukkan dua, satu, atau nol titik tetap real. Untuk involusi nonafin $\tau=0$, diskriminan menjadi $-4\Delta$. Karena $\Delta\ne0$, ada dua titik tetap real jika $\Delta<0$, atau tidak ada jika $\Delta>0$.

Contoh $f(x)=(2x+5)/(x-2)$: selesaikan $x^2-4x-5=0$. Akar -1 dan 5, keduanya sah. Contoh $f(x)=-1/x$: matriksnya berjejak nol dan determinan 1, namun titik tetap real memerlukan $x^2=-1$, yang tidak memiliki solusi. Keduanya tetap involusi.

Jika $c=0$ dan $d\ne0$, persamaan titik tetap menjadi $(d-a)x=b$.

- Jika $d-a\ne0$, ada satu titik tetap $x=b/(d-a)$.
- Jika $d=a$ dan $b=0$, semua titik tetap: fungsi identitas.
- Jika $d=a$ dan $b\ne0$, tidak ada titik tetap.

Contoh $f(x)=4-x$ memiliki satu titik tetap 2; contoh $f(x)=x+1$ tidak memiliki titik tetap. Titik-titik lain pada involusi nonidentitas berpasangan: jika $f(x)=y\ne x$, maka $f(y)=x$.

## 7. Garis proyektif: menambahkan titik tak hingga sebagai objek baru

Kita melihat bahwa komposisi rumus dapat mengisi kembali titik yang sebelumnya hilang. Cara yang lebih sistematis untuk menyusun pemetaan fraksional-linear ialah memperluas ruang masukan.

Namun kita harus jujur: simbol $\infty$ dalam konstruksi ini **bukan bilangan real**. Kita tidak membaginya, menjumlahkannya, atau menggunakannya sebagai nilai real biasa.

Garis proyektif real diperoleh dari pasangan $(u,v)\ne(0,0)$ dengan aturan kesetaraan

```math
(u,v)\sim(ku,kv),\qquad k\in\mathbb R\setminus\{0\}.
```

Kelasnya ditulis $[u:v]$. Notasi ini merupakan koordinat homogen: *homogeneous* mengacu pada keseragaman penskalaan. Semua pasangan sebanding taknol menyatakan satu titik.

Jika $v\ne0$, kita dapat membagi kedua komponen dengan $v$ dan menulis titik sebagai $[u/v:1]$. Kita identifikasi titik ini dengan bilangan real $u/v$.

Jika $v=0$, karena $u\ne0$, kelas tersebut dapat ditulis $[1:0]$. Kita beri nama satu titik tambahan $\infty$. Jadi garis ini terdiri dari $\mathbb R$ ditambah satu titik. Ia tidak memberi dua titik terpisah untuk arah positif dan negatif.

### Matriks bertindak pada pasangan

Matriks nondegenerat $M$ mendefinisikan transformasi

```math
[u:v]\ \longmapsto\ [au+bv:cu+dv].
```

Aturan ini sah karena matriks invertibel tidak membawa pasangan nonnol menjadi pasangan nol. Bila wakil $(u,v)$ dikalikan dengan skalar, keluaran pun dikalikan skalar yang sama, sehingga kelas keluaran tidak berubah.

Untuk $x=[x:1]$ dengan $cx+d\ne0$, aturan memberi $[(ax+b)/(cx+d):1]$. Jadi ia berimpit dengan fungsi real biasa pada domain realnya.

Jika $c\ne0$, titik real $-d/c$ dikirim ke $\infty$ karena komponen kedua nol dan komponen pertama taknol. Titik $\infty=[1:0]$ dikirim ke $[a:c]$, yaitu bilangan real $a/c$.

Jika $c=0$, titik tambahan $\infty$ dikirim ke dirinya sendiri; semua titik real tetap masuk garis real. Ini tepat kasus afin.

Dengan perluasan ini, semua matriks nondegenerat menentukan bijeksi dari garis proyektif ke dirinya sendiri. Komposisi selalu sah, dan hasil kali matriks mewakilinya tanpa pengecualian perantara.

Ulangi contoh $f(x)=1/(x-3)$ dan $g(y)=1/y$ pada garis proyektif. Titik $x=3$ dipetakan oleh $f$ menjadi $\infty$, lalu oleh $g$ menjadi 0. Ini sesuai dengan rumus $x-3$. Pada fungsi real biasa, urutan itu tidak sah. Dua ruang berbeda menghasilkan tipe pemetaan yang berbeda.

Istilah *proyektif* berkaitan dengan proyeksi, yaitu pemindahan menurut suatu arah. Konstruksi di atas memberikan model aljabar yang tepat. Hubungan garis pandang, pertemuan garis, dan kurva konik akan dibahas lebih lanjut pada PC09; bab ini tidak membuktikan seluruh geometri proyektif bidang.

**Kredit:** R7 VI §1 hlm. 273–289, gagasan proyeksi dan transformasi fraksional-linear. Deskripsi koordinat homogen satu dimensi dan pemeriksaan domain diperluas secara orisinal dari gagasan tersebut.

## 8. Rasio silang: besaran yang bertahan selama transformasi

Ambil empat titik real berbeda $p,q,r,s$. Kita definisikan rasio silang (*cross-ratio*) dengan urutan berikut:

```math
[p,q;r,s]=\frac{(p-r)(q-s)}{(p-s)(q-r)}.
```

Istilah rasio berarti perbandingan. Kata silang merujuk pada pasangan selisih yang dipertukarkan pada pembilang dan penyebut.

Empat titik berbeda memastikan semua selisih dalam formula taknol. Rasio silang bergantung pada urutan; menukar titik dapat mengubah nilainya. Beberapa sumber memilih urutan atau kebalikan dari konvensi ini. Dalam bab ini, formula di atas adalah aturan yang tetap.

Contoh $p=0,q=2,r=3,s=6$:

```math
[0,2;3,6]=
\frac{(-3)(-4)}{(-6)(-1)}=2.
```

Menukar $r$ dan $s$ memberikan kebalikannya, $1/2$.

### Bukti invariansi pada domain real

Misalkan $f(x)=(ax+b)/(cx+d)$ nondegenerat, dan empat titik $p,q,r,s$ berada dalam domain real. Karena $f$ injektif, empat keluaran juga berbeda.

Kita telah membuktikan rumus selisih

```math
f(u)-f(v)=\frac{\Delta(u-v)}{(cu+d)(cv+d)}.
```

Masukkan rumus itu ke pembilang rasio silang keluaran:

```math
(f(p)-f(r))(f(q)-f(s))
=\frac{\Delta^2(p-r)(q-s)}
{(cp+d)(cr+d)(cq+d)(cs+d)}.
```

Penyebut rasio silang memiliki bentuk analog:

```math
(f(p)-f(s))(f(q)-f(r))
=\frac{\Delta^2(p-s)(q-r)}
{(cp+d)(cs+d)(cq+d)(cr+d)}.
```

Seluruh faktor koefisien dan penyebut pada dua hasil kali sama, tidak nol, dan dapat dicoret. Maka

```math
[f(p),f(q);f(r),f(s)]=[p,q;r,s].
```

Ini invariansi: suatu besaran tetap sama meskipun posisi titik-titik bisa berubah. Istilah invarian memuat gagasan tidak berubah.

Contoh: pakai fungsi $f(x)=1/(x+1)$ pada titik $0,2,3,6$. Keluaran masing-masing $1,1/3,1/4,1/7$. Menghitung rasio silang keluaran menghasilkan

```math
\frac{(3/4)(4/21)}{(6/7)(1/12)}=2.
```

Jarak antartitik berubah, tetapi rasio silang tidak berubah. Jika fungsi diganti dengan $h(x)=x^2$ pada titik yang sama, keluarannya $0,4,9,36$ dan rasio silang menjadi $(9\cdot32)/(36\cdot5)=8/5$, berbeda dari 2. Jadi tidak semua fungsi injektif pada empat titik menjaga rasio silang.

### Perluasan rasio silang ke titik tambahan

Pada garis proyektif, wakil titik $P=[u:v]$ dan $Q=[w:z]$ mempunyai determinan pasangan

```math
\delta(P,Q)=uz-vw.
```

Secara teknis, nilai ini bergantung pada pilihan wakil, sehingga bukan bilangan yang ditentukan hanya oleh kelas. Tetapi kita dapat membuat rasio yang tidak berubah jika wakil diubah.

Empat titik proyektif berbeda $P,Q,R,S$ memiliki rasio silang

```math
[P,Q;R,S]=
\frac{\delta(P,R)\delta(Q,S)}
{\delta(P,S)\delta(Q,R)}.
```

Bila setiap wakil dikalikan dengan skalar nonnolnya sendiri, setiap faktor skalar muncul sekali di pembilang dan sekali di penyebut. Jadi hasil bagi tidak bergantung pada wakil. Determinan dua wakil tidak nol jika titiknya berbeda, sehingga penyebut sah.

Untuk titik real, pilih wakil $[p:1]$ dan seterusnya. Determinan $\delta([p:1],[r:1])=p-r$. Formula proyektif dengan demikian sama dengan formula real sebelumnya.

Untuk $S=\infty=[1:0]$ dan tiga titik real berbeda, determinan $\delta([q:1],S)=-1$ serta $\delta([p:1],S)=-1$. Hasilnya

```math
[p,q;r,\infty]=\frac{p-r}{q-r}.
```

Kita tidak melakukan pengurangan dengan bilangan tak hingga. Formula diperoleh dari determinan pasangan real.

Karena $\delta(MP,MQ)=\det M\,\delta(P,Q)$, setiap determinan pasangan di bawah transformasi dikalikan dengan $\Delta$. Dalam rasio silang, faktor $\Delta^2$ di pembilang dan penyebut saling menghapus. Ini membuktikan invariansi juga ketika salah satu titik merupakan $\infty$.

## 9. Tiga titik, satu koordinat baru, dan hubungan dengan proyeksi

Salah satu manfaat rasio silang adalah kita dapat memilih tiga titik berbeda sebagai acuan koordinat. Misalkan $p,q,r$ real dan berbeda. Definisikan transformasi

```math
L(x)=\frac{(x-p)(q-r)}{(x-r)(q-p)}.
```

Koefisien pembilang dan penyebut memberi determinan nonnol: faktor skalar $\frac{q-r}{q-p}$ nonnol, dan determinan bentuk $(x-p)/(x-r)$ adalah $p-r$ yang juga nonnol.

Dari substitusi, $L(p)=0$ dan $L(q)=1$. Pada garis proyektif, $L(r)=\infty$.

Mengapa pemetaan ini unik sampai penskalaan matriks? Jika ada pemetaan lain $G$ yang membawa $p,q,r$ ke $0,1,\infty$, komposisi $G\circ L^{-1}$ menetapkan tiga titik tersebut. Transformasi proyektif yang menetapkan $\infty$ memiliki $c=0$; jika juga menetapkan 0, $b=0$; dan jika menetapkan 1, $a=d$. Jadi ia identitas. Maka $G=L$.

Untuk titik keempat $s$, koordinat barunya $L(s)$ dapat dihitung dari perbedaan jarak bertanda pada garis. Dengan konvensi kita, $L(s)=[s,q;p,r]$. Ini menghubungkan rasio silang dan pilihan tiga titik acuan.

### Contoh proyeksi pusat yang benar-benar menghasilkan pecahan linear

Ambil garis sumber $y=2x+1$, garis tujuan $y=1$, dan pusat proyeksi $(0,0)$. Pusat ini tidak berada pada kedua garis. Titik sumber $(x,2x+1)$ menentukan garis yang melalui pusat, dengan pasangan koordinat berbentuk $(tx,t(2x+1))$.

Untuk mencari pertemuan dengan garis tujuan, kita memerlukan $t(2x+1)=1$. Jika $2x+1\ne0$, maka $t=1/(2x+1)$. Koordinat mendatar titik tujuan ialah

```math
X=\frac{x}{2x+1}.
```

Pemetaan ini nondegenerat karena determinan koefisiennya $1\cdot1-0\cdot2=1$. Untuk $x=-1/2$, titik sumber berada pada $y=0$; garis dari pusat ke titik itu paralel dengan garis tujuan. Tidak ada pertemuan real biasa. Dalam model proyektif, koordinat tujuan pada kasus tersebut adalah titik tambahan.

Titik-titik lain pada garis tujuan mengikuti aturan fraksional-linear, sehingga rasio silang mereka sama dengan rasio silang koordinat mendatar titik sumber. Ini contoh konkret bagaimana perubahan koordinat melalui proyeksi mempertahankan rasio silang tanpa harus mempertahankan jarak.

Dalam geometri bidang, perubahan dari suatu garis gambar ke garis lain melalui pusat proyeksi sering tidak mempertahankan panjang. Namun koordinat proyektif satu dimensi menyimpan rasio silang. Hubungan ini memotivasi pembahasan konik dan proyeksi di PC09; bukan berarti semua pemetaan nonlinear bidang mempertahankan besaran ini.

**Kredit:** R7 VI §1 hlm. 273–289, rasio silang dan transformasi proyektif. Definisi determinan homogen, bukti invariansi, dan pemetaan tiga acuan dipaparkan sebagai perluasan aljabar; contoh asli dibuat untuk latihan bertahap.

## 10. Catatan istilah dan cara mengetahui hasil

- **Fraksional** berkaitan dengan *fraction*, pecahan atau sesuatu yang dipecah; linear merujuk pada ekspresi derajat satu di sini.
- **Afin** berasal dari akar *affinis*, berhubungan atau berbatasan. Fungsi afin memiliki bentuk $mx+b$.
- **Möbius** adalah eponim matematis. Nama orang tidak merupakan pembuktian sifat transformasi.
- **Determinan** berkaitan dengan *determine*, menetapkan. Sifat nonnolnya menjamin invers matriks dalam konteks ini.
- **Jejak** (*trace*) berarti bekas atau jejak; definisinya di matriks persegi ialah jumlah diagonal utama.
- **Involusi** berasal dari akar Latin yang berarti menggulung atau membalik; definisinya adalah dua penerapan menghasilkan identitas pada tipe pemetaan yang tepat.
- **Homogen** berkaitan dengan asal Yunani untuk jenis yang sama. Penskalaan seragam pada pasangan koordinat tidak mengubah titik proyektif.
- **Proyeksi** berkaitan dengan makna melempar atau mengarahkan ke depan. Kita memberikan definisi aljabar untuk garis proyektif pada bagian 7.
- **Invarian** mengandung makna tidak berubah. Besaran rasio silang terbukti tetap melalui identitas selisih.

Rujukan leksikal dan sejarah: [fraction](https://www.merriam-webster.com/dictionary/fraction), [affine](https://www.merriam-webster.com/dictionary/affine), [determinant](https://www.merriam-webster.com/dictionary/determinant), [trace](https://www.merriam-webster.com/dictionary/trace), [involution](https://www.merriam-webster.com/dictionary/involution), [homogeneous](https://www.merriam-webster.com/dictionary/homogeneous), [projection](https://www.merriam-webster.com/dictionary/projection), [invariant](https://www.merriam-webster.com/dictionary/invariant), [MacTutor, Möbius](https://mathshistory.st-andrews.ac.uk/Biographies/Mobius/).

Perbedaan epistemologis:

- Domain ditetapkan oleh ketentuan definisi; penyederhanaan tidak menghapus larangan operasi pada langkah asli.
- Bijektivitas dibuktikan dengan keberadaan dan keunikan prapeta; invers diverifikasi pada tipe yang sesuai.
- Karakterisasi involusi diturunkan dari identitas matriks, bukan dari beberapa contoh penghitungan.
- Titik $\infty$ adalah objek baru dalam ruang proyektif, bukan real yang sangat besar.
- Invariansi rasio silang merupakan teorema aljabar dengan syarat titik berbeda dan transformasi nondegenerat. Jika syarat gagal, hasil bagi dan klaim invarian mungkin tidak sah.

## 11. Latihan bertingkat

**Tingkat A — determinan, domain, dan invers.**

1. Tentukan determinan, domain, dan citra $f(x)=(2x-5)/(3x+1)$.

2. Lakukan hal sama untuk $f(x)=(-4x+7)/2$.

3. Tentukan domain dan citra $(3x+6)/(x+2)$; jelaskan hasil determinannya.

4. Jika semua koefisien $f$ dikalikan -3, apakah domain atau nilainya berubah?

5. Tentukan nilai $k$ yang membuat $f(x)=(kx+2)/(3x-1)$ nondegenerat.

6. Tuliskan $f(x)=(5x+1)/(2x-3)$ sebagai konstanta ditambah pecahan dengan pembilang konstan.

7. Cari invers bertipe benar untuk $f$ latihan 6.

8. Dengan fungsi latihan 6, cari prapeta $y=1$, lalu verifikasi.

9. Apakah fungsi latihan 6 mempunyai prapeta dari $5/2$?

10. Temukan invers $f(x)=3x-8$ dan tentukan tipe kedua pemetaan.

11. Untuk $f(x)=(x-4)/(2x+1)$, hitung $f(0)-f(1)$ melalui identitas selisih.

12. Jelaskan mengapa $f(x)=(2x+3)/(x-1)$ bukan surjeksi ke seluruh real, walaupun injektif.

**Tingkat B — komposisi dan pengecualian domain.**

13. Untuk $f(x)=1/(x+2)$ dan $g(y)=y+4$, cari rumus dan domain $g\circ f$.

14. Untuk $f(x)=1/(x+2)$ dan $g(y)=1/y$, cari rumus dan domain komposisi.

15. Untuk $f(x)=1/(x+2)$, $g(y)=1/(y-3)$, cari rumus dan domain komposisi.

16. Tentukan citra komposisi latihan 15.

17. Jika $f(x)=(2x+1)/(x+3)$ dan $g(y)=(y-1)/(2y+5)$, hitung matriks $NM$ dan kedua determinannya.

18. Cari domain nyata $g\circ f$ pada latihan 17 dan rumus akhirnya.

19. Ambil $f(x)=x+1$ dan $g(x)=2x$. Tunjukkan komposisi tidak komutatif.

**Tingkat C — degenerasi, involusi, dan titik tetap.**

20. Apa yang terjadi pada $(4x-8)/(2x-4)$ saat $x=2$?

21. Periksa apakah fungsi latihan 20 memenuhi persamaan dua penerapan pada domain tak kosong.

22. Periksa $f(x)=(4x-8)/(2x-6)$: degenerat atau tidak, dan apakah involusi?

23. Periksa $f(x)=(3x+7)/(x-3)$: involusi atau tidak?

24. Hitung $f(f(0))$ untuk fungsi latihan 23. Periksa langkah perantara.

25. Klasifikasikan $f(x)=kx+5$ sebagai involusi real untuk $k\ne0$.

26. Tentukan $b$ dan $c$ pada $f(x)=(4x+b)/(cx+4)$ agar identitas pada domain real maksimal.

27. Sebuah matriks nondegenerat memiliki jejak nol dan determinan -5. Berapa $M^2$?

28. Tentukan titik tetap $f(x)=(3x+7)/(x-3)$.

29. Tentukan titik tetap $f(x)=-2/x$ pada garis real.

30. Tentukan titik tetap $f(x)=5-2x$.

**Tingkat D — garis proyektif dan rasio silang.**

31. Untuk $f(x)=(4x-1)/(2x+3)$, temukan citra proyektif titik $-3/2$ dan $\infty$.

32. Ubah $[12:-8]$ menjadi bentuk dengan komponen kedua 1. Apakah $[0:0]$ titik sah?

33. Untuk $f(x)=7x+2$, tentukan citra $\infty$ pada garis proyektif.

34. Hitung rasio silang $[-2,1;3,7]$ dengan konvensi bab.

35. Hitung rasio silang latihan 34 jika $r$ dan $s$ ditukar.

36. Apakah rasio silang pada $[1,2;1,4]$ termasuk keluarga empat titik berbeda yang kita bahas?

37. Untuk $f(x)=1/(x+4)$, verifikasi invariansi rasio silang pada titik -2,1,3,7.

38. Hitung $[2,5;8,\infty]$ melalui determinan homogen.

39. Buat transformasi proyektif yang membawa $p=1,q=4,r=-2$ ke $0,1,\infty$.

40. Pada latihan 39, tentukan koordinat baru titik $s=7$ dan rasio silang $[s,q;p,r]$.

41. Berikan satu pemetaan nondegenerat yang mempertahankan tiga titik proyektif $0,1,\infty$ dan buktikan tidak ada selain identitas.

42. Tunjukkan fungsi $h(x)=x^2$ tidak menjaga rasio silang empat titik $1,2,3,4$ meskipun keempat nilai berbeda.

## 12. Pembahasan latihan

1. $\Delta=2+15=17$. Domain $x\ne-1/3$, citra $y\ne2/3$. Kedua himpunan berbeda.

2. $\Delta=(-4)(2)=-8$, $c=0$. Fungsi afin dengan kemiringan -2, domain dan citra seluruh real.

3. $\Delta=6-6=0$. Pada $x\ne-2$ hasil selalu 3. Domain $\mathbb R\setminus\{-2\}$, citra $\{3\}$; tidak bijektif.

4. Tidak. Kedua penyebut nol di titik yang sama; faktor -3 dapat dicoret ketika penyebut nonnol. Determinan dikalikan 9, jadi status taknolnya tetap.

5. $\Delta=-k-6$. Syarat $k\ne-6$.

6. Bagi suku utama: $5/2$. Selisih pembilang $5x+1-(5/2)(2x-3)=17/2$. Jadi $f=5/2+17/[2(2x-3)]$.

7. $f^{-1}(y)=(-3y-1)/(5-2y)$, domain $y\ne5/2$ dan citra $x\ne3/2$.

8. $x=(-3-1)/(5-2)=-4/3$. Substitusi memberi pembilang $-17/3$, penyebut $-17/3$, sehingga keluaran 1.

9. Tidak. Nilai $5/2$ tidak termasuk citra; bentuk konstanta ditambah pecahan nonnol membuktikannya.

10. $f^{-1}(y)=(y+8)/3$. Domain dan citra keduanya seluruh real.

11. $\Delta=1+8=9$. Selisih $9(0-1)/[(1)(3)]=-3$. Secara langsung nilai -4 dan -1 juga memberi -3.

12. Determinan -5 nonnol, tetapi keluaran 2 tidak pernah tercapai. Jika kodomain dipilih $\mathbb R\setminus\{2\}$, pemetaan menjadi bijektif.

13. $g(f(x))=4+1/(x+2)=(4x+9)/(x+2)$, domain $x\ne-2$. Fungsi afin kedua tidak menambah larangan.

14. $g(f(x))=x+2$ untuk $x\ne-2$. Langkah pertama gagal pada -2; bentuk akhir tidak menghapusnya.

15. Larangan pertama $x=-2$. Larangan kedua $1/(x+2)=3$, sehingga $x=-5/3$. Rumus $(x+2)/(-3x-5)$ pada domain selain dua titik itu.

16. Rumus maksimal memiliki keluaran terlarang $-1/3$. Masukan -2 yang ikut hilang seharusnya memberi keluaran 0 jika rumus maksimal digunakan. Karena injektif, citra komposisi $\mathbb R\setminus\{-1/3,0\}$.

17. $M=\begin{pmatrix}2&1\\ 1&3\end{pmatrix}$, $N=\begin{pmatrix}1&-1\\ 2&5\end{pmatrix}$. Hasil $NM=\begin{pmatrix}1&-2\\ 9&17\end{pmatrix}$. Determinan 5,7,35 sesuai hasil kali.

18. Keluarkan $x=-3$ dan prapeta $y=-5/2$. Persamaan $2(2x+1)=-5(x+3)$ memberi $x=-17/9$. Rumus $(x-2)/(9x+17)$ pada domain selain dua titik.

19. $g(f(x))=2x+2$, tetapi $f(g(x))=2x+1$. Keduanya berbeda di seluruh real.

20. Penyebut nol sehingga tidak ada nilai. Untuk $x\ne2$ fungsi bernilai 2. Penambahan nilai 2 pada titik terlarang adalah fungsi baru.

21. Tidak ada masukan sah untuk dua penerapan karena keluaran selalu 2 dan 2 bukan domain. Persamaan universal pada domain kosong benar secara kosong; bukan involusi.

22. $\Delta=-24+16=-8$, jejak $4-6=-2$. Nonnol tetapi bukan skalar, sehingga bukan involusi.

23. $\Delta=-9-7=-16$ dan jejak 0. Ya. Domain/citra sama-sama mengecualikan 3.

24. $f(0)=-7/3$ yang tidak sama dengan 3. $f(-7/3)=0/(-16/3)=0$. Ini satu contoh yang sesuai teorema.

25. Dua penerapan memberi $k^2x+5(k+1)$. Agar identitas, $k^2=1$ dan $5(k+1)=0$; hanya $k=-1$.

26. Matriks harus skalar: $b=c=0$. Determinan 16 nonnol.

27. Identitas matriks $M^2-\tau M+\Delta I=0$ memberi $M^2=5I$. Pemetaan yang diwakilinya involutif.

28. Persamaan $x^2-6x-7=0$ menjadi $(x-7)(x+1)=0$. Titik tetap 7 dan -1, keduanya bukan 3.

29. Persamaan $x^2=-2$ tidak mempunyai akar real. Fungsi tetap merupakan involusi karena jejak nol dan determinan 2.

30. $x=5-2x$ memberi $3x=5$, jadi $x=5/3$. Satu titik tetap tidak menjadikannya involusi.

31. Titik $-3/2$ membuat komponen penyebut nol dan pembilang -7 taknol, sehingga menuju $\infty$. Titik $\infty=[1:0]$ menuju $[4:2]=[2:1]=2$.

32. Bagi oleh -8: $[-3/2:1]$. Pasangan nol dikecualikan, sehingga bukan titik proyektif.

33. Matriks $\begin{pmatrix}7&2\\ 0&1\end{pmatrix}$ mengirim $[1:0]$ ke $[7:0]=[1:0]$, yakni $\infty$.

34. Pembilang $(-5)(-6)=30$. Penyebut $(-9)(-2)=18$. Hasil $5/3$.

35. Pembilang dan penyebut saling bertukar, sehingga hasil $3/5$.

36. Tidak, karena titik 1 berulang. Walaupun rumus ini kebetulan bernilai nol dengan penyebut nonnol, asumsi empat titik berbeda tidak terpenuhi, sehingga klasifikasi tersebut tidak langsung berlaku.

37. Keluaran $1/2,1/5,1/7,1/11$. Pembilang $(5/14)(6/55)$; penyebut $(9/22)(2/35)$. Hasil $5/3$, sama dengan latihan 34.

38. Faktor yang melibatkan $\infty$ saling menghapus. Hasil $(2-8)/(5-8)=2$.

39. $L(x)=(x-1)(4+2)/[(x+2)(4-1)]=2(x-1)/(x+2)$. Substitusi 1 memberi 0; 4 memberi 1; -2 menuju titik tambahan.

40. $L(7)=12/9=4/3$. Rasio $(7-1)(4+2)/[(7+2)(4-1)]=4/3$.

41. Identitas memenuhi semuanya. Menetapkan $\infty$ mengharuskan $c=0$, menetapkan 0 mengharuskan $b=0$, menetapkan 1 mengharuskan $a=d$. Maka transformasi identitas.

42. Awal: $((-2)(-2))/((-3)(-1))=4/3$. Keluaran $1,4,9,16$: $( (-8)(-12))/((-15)(-5))=32/25$. Hasil berbeda.

## 13. Evaluasi mandiri

Kerjakan secara tertulis, khususnya syarat domain, tipe invers, pembuktian involusi, dan konvensi rasio silang. Jangan menganggap penyederhanaan rumus memperluas pemetaan semula.

1. Tentukan determinan, domain, citra, dan invers dari $f(x)=(5x-7)/(2x+3)$.

2. Untuk fungsi latihan evaluasi 1, tentukan prapeta 4 dan verifikasi.

3. Jika $f(x)=(2x+1)/(x-4)$ dan $g(y)=1/(y-2)$, hitung $g\circ f$ serta domainnya.

4. Tentukan citra komposisi evaluasi 3, dan jelaskan mengapa bukan seluruh real.

5. Tentukan $d$ agar fungsi $f(x)=(3x-2)/(x+d)$ menjadi involusi nondegenerat. Periksa determinan, domain dan citra.

6. Klasifikasikan fungsi $(3x-9)/(x-3)$ terhadap persamaan $f(f(x))=x$ dan konsep involusi.

7. Tentukan titik tetap real fungsi yang diperoleh pada evaluasi 5, dan jelaskan apakah keduanya berada pada domain.

8. Pada garis proyektif, hitung citra berturut-turut $x=2$ melalui $f(x)=1/(x-2)$ dan $g(y)=2/y$. Bandingkan dengan komposisi real biasa.

9. Hitung rasio silang $[0,1;2,5]$. Tunjukkan dengan hitungan bahwa $f(x)=1/(x+2)$ mempertahankannya.

10. Tentukan transformasi proyektif yang membawa $p=-1,q=2,r=5$ ke $0,1,\infty$. Cari koordinat baru $s=8$, lalu jelaskan mengapa pemetaan tersebut unik.

## 14. Pembahasan evaluasi dan audit sumber

1. $\Delta=15+14=29$. Domain $x\ne-3/2$, citra $y\ne5/2$. Invers $f^{-1}(y)=(3y+7)/(5-2y)$ memiliki domain citra sebelumnya dan citra domain sebelumnya.

2. $x=(12+7)/(5-8)=-19/3$. Pembilang $-95/3-7=-116/3$, penyebut $-38/3+3=-29/3$; hasil 4.

3. $f$ mengecualikan 4 sekaligus tidak pernah bernilai 2. Tidak ada larangan tambahan dari $g$. Rumus $g(f(x))=(x-4)/9$ dengan $x\ne4$.

4. Rumus afin maksimal mempunyai citra seluruh real, tetapi masukan 4 dikeluarkan. Masukan itu satu-satunya yang akan menghasilkan 0, sehingga citra $\mathbb R\setminus\{0\}$.

5. Karena $c=1\ne0$, matriks bukan skalar, sehingga jejak $3+d=0$, yaitu $d=-3$. Determinan $-9+2=-7\ne0$. Domain dan citra sama-sama mengecualikan 3.

6. Fungsi degenerat, bernilai 3 ketika $x\ne3$. Karena 3 tidak termasuk domain, tidak ada masukan komposisi sah. Persamaan universal atas domain kosong benar secara kosong, tetapi fungsi itu bukan involusi.

7. Persamaan $x^2-6x+2=0$ memberi $x=3\pm\sqrt7$. Keduanya bukan 3, jadi sah. Jejak nol dan determinan negatif memberi dua titik tetap.

8. $f(2)=\infty$ secara proyektif; $g(\infty)=0$ secara proyektif. Rumus gabungan $2(x-2)$ bernilai 0 pada 2 jika diperluas. Komposisi real asli tidak terdefinisi di 2.

9. Rasio awal $(-2)(-4)/[(-5)(-1)]=8/5$. Keluaran $1/2,1/3,1/4,1/7$. Rasio baru $(1/4)(4/21)/[(5/14)(1/12)]=8/5$.

10. $L(x)=(x+1)(2-5)/[(x-5)(2+1)]=-(x+1)/(x-5)$. Jadi $L(8)=-3$. Pemetaan lain dengan tiga citra yang sama, setelah dikomposisi dengan invers $L$, harus menetapkan $0,1,\infty$. Matriksnya skalar sehingga identitas. Maka pemetaan unik, meskipun wakil matriks dapat diskalakan.

### Audit cakupan dan sumber

- **PC05.06:** Bagian 1–3 mengembangkan determinan tak nol, kasus afin, tipe domain/citra yang sebenarnya, invers dan bukti injektivitas, matriks komposisi dan pengecualian masukan maupun keluaran yang hilang.
- **PC05.07:** Bagian 4–6 memisahkan degenerasi, fungsi konstan dan domain kosong; membuktikan karakterisasi lengkap involusi real dengan matriks skalar atau jejak nol, termasuk kebenaran kosong, dan membahas titik tetap dengan diskriminan.
- **PC05.08:** Bagian 7–9 memperluas ke garis proyektif real, titik tambahan bukan bilangan real, koordinat homogen, rasio silang real dan homogen beserta dua bukti invariansi, contoh kegagalan fungsi nonlinear umum, dan penetapan tiga titik acuan. Hubungan ke proyeksi dan konik pada PC09 tetap menjadi materi lanjutan.
- **Bukti sumber:** R4, Ch3 problem 8 hlm. 50 (PDF Library 69), dibaca ulang. Hasil OCR penyebut sedikit ambigu, tetapi soal berbentuk fungsi fraksional-linear dan persamaan dua penerapan; naskah menggunakan variabel dan contoh tersendiri. R1 §14.2 hlm. 351–359 (PDF 367–375), dibaca ulang untuk formalitas pemetaan. R7 VI §1 hlm. 273–289 telah dibaca melalui OCR lengkap oleh tim pada audit pemetaan sebelumnya; pembacaan lokal ini memakai audit tersebut sebagai rujukan. Pembuktian klasifikasi matriks, koordinat homogen, pengecualian domain, serta contoh baru adalah pengembangan orisinal, bukan reproduksi teks sumber.
- Bab ini mempunyai 42 latihan dan 10 evaluasi dengan pembahasan terpisah. Tidak diklaim telah membahas seluruh geometri proyektif bidang atau konik.
