# Bab 2.3 B — Pangkat majemuk, eksponen negatif dan penyederhanaan dengan domain

## 1. Pangkat atas suatu pangkat

Di [Bab 2.3 A](ch02-03-exponents.md), $a^n$ dengan $n$ integer positif merupakan perkalian $n$ faktor $a$. Kita telah membuktikan hukum produk $a^m a^n=a^{m+n}$, pembagian $a^m/a^n=a^{m-n}$ ketika $m>n$ dan basis nonnol, serta memperluas pangkat ke eksponen nol dengan syarat $a\ne0$.

Bayangkan $x^4$ sebagai satu kelompok empat faktor $x$. Jika kelompok itu diulang tiga kali dalam perkalian, jumlah faktor sebenarnya 12, bukan 7. Sebaliknya, ketika kita mengalikan $x^4$ dengan $x^3$, memang ada tujuh faktor. Ini adalah dua struktur yang kelihatan serupa, tetapi hukum yang berbeda.

Bagaimana dengan $x^{-4}$? Tidak mungkin secara harfiah mengalikan suatu bilangan sebanyak "minus empat faktor". Kita harus memberikan definisi baru yang menjaga hukum yang sudah ada. Definisi itu akan memakai **invers perkalian**, bukan bilangan lawan.

Tujuan bab:

- membuktikan hukum pangkat dari pangkat, pangkat dari produk, dan pangkat dari hasil bagi, kemudian memperluasnya ke seluruh eksponen integer;
- memberi makna pangkat negatif melalui kebalikan unik, dengan memeriksa basis nol, tanda basis, pecahan, dan tanda luar;
- menyederhanakan ekspresi dengan banyak basis dan koefisien, termasuk kelompok polinomial, indeks simbolis, serta operasi campuran;
- mengubah bentuk ke eksponen positif saja atau bentuk tanpa garis penyebut sesuai perintah, bukan mengubah nilainya;
- mempertahankan domain asli pada setiap pembatalan.

**Dasar epistemologis.** Teorema yang kita bahas diturunkan dari definisi pangkat dan hukum field real. Pilihan makna pangkat negatif merupakan definisi perluasan yang dipaksa oleh syarat konsistensi. Kita akan membuktikan konsistensi itu, bukan mengasumsikan hukumnya sudah berlaku. Sebuah contoh numerik dapat mendeteksi kesalahan tetapi belum membuktikan hukum umum.

Kredit: [R2 Ellis–Burzynski §2.7 hlm. 88–96 (hingga sebelum §2.8) dan §3.7 hlm. 153–162 (judul §3.8 mulai hlm. 163)](../../REFERENCES.md#r2), definisi, metode, seluruh keluarga latihan dan review. [R1 Serge Lang Bab 3 §3 hlm. 70–74](../../REFERENCES.md#r1), terutama hlm. 71–72 mengenai hukum pangkat, dasar indeks nol dan negatif; akar/pangkat rasional masih diteruskan. Contoh dan latihan ditulis ulang secara orisinal.

### 1.1 Bahasa teknis

| Istilah | Asal leksikal | Makna di sini |
|---|---|---|
| *Negative exponent*, eksponen negatif | Latin *negativus*, dari *negare* (menyangkal), dan *exponere* (H6, H14). | Indeks integer kurang dari nol. Tidak menyatakan bahwa nilai pangkatnya negatif. |
| *Reciprocal*, kebalikan perkalian | Latin *reciprocus*, kembali bergantian (H15). | $1/a$ jika $a\ne0$; invers aditif $-a$ berbeda. |
| *Power of a power*, pangkat dari pangkat | Unsur power telah dijelaskan di H6. | Pangkat menjadi basis pangkat berikutnya, $(a^m)^n$, bukan $a^{m^n}$. |
| *Power of a product/quotient* | Product dan quotient berasal dari istilah Latin yang dibahas H6. | Basis berupa hasil kali atau hasil bagi seluruh faktor, tidak berlaku untuk jumlah hanya karena memakai kurung. |
| *Simplify*, menyederhanakan | Prancis *simplifier*, Latin Abad Pertengahan *simplificare*, dari *simplus*, sederhana. | Menulis bentuk ekuivalen dengan faktor terorganisasi atau representasi yang diminta, sambil mempertahankan nilai dan domain. Bukan menghapus simbol. |

Kredit leksikal: [H6](../../REFERENCES.md#h6), [H14](../../REFERENCES.md#h14), [H15](../../REFERENCES.md#h15), [H20](../../REFERENCES.md#h20). Bukti matematis tidak bersumber dari arti kata saja.

## 2. Tiga hukum pangkat majemuk

### 2.1 Pangkat dari pangkat

Ambil $a\in\mathbb R$ dan $m,n$ integer positif. Berdasarkan definisi:

```math
(a^m)^n=\underbrace{a^m\cdot a^m\cdots a^m}_{n\text{ kelompok}}
=\underbrace{a\cdots a}_{mn\text{ faktor}}=a^{mn}.
```

Setiap kelompok memiliki $m$ faktor dan kita mengulangnya sebanyak $n$ kali. Asosiativitas perkalian membenarkan melebur seluruh kelompok. Bukti juga berlaku jika $a=0$ karena semua indeks positif, kedua ruas nol.

Contoh $(x^5)^4=x^{20}$. Tetapi $x^5x^4=x^9$ karena kita menggabungkan dua kelompok tanpa pengulangan pangkat luar. Pada $x^{5^4}$, yang dipangkatkan di dalam indeks adalah 5, sehingga $x^{625}$, bukan $x^{20}$. Jangan menyamakan ketiga struktur.

Untuk indeks simbolis, $(t^{p+2})^{q+3}=t^{(p+2)(q+3)}=t^{pq+3p+2q+6}$ jika $p,q$ integer positif. Indeks merupakan ekspresi aljabar yang juga mempunyai pengelompokan; pangkat tidak sekadar "mengalikan semua angka yang terlihat". Misalnya jika $\triangle,\square$ menyebut integer positif, $(z^\triangle)^\square=z^{\triangle\cdot\square}$. Bentuk simbol tidak berpengaruh terhadap kebenaran hukum selama domain indeks terpenuhi.

### 2.2 Pangkat dari hasil kali

Untuk $a,b$ real dan $n>0$ integer,

```math
(ab)^n=(ab)(ab)\cdots(ab)
=\underbrace{a\cdots a}_{n}
\underbrace{b\cdots b}_{n}
=a^n b^n.
```

Asosiativitas saja belum cukup untuk menukar posisi faktor $a,b$; komutativitas juga diperlukan. Kedua sifat berlaku pada perkalian real. Untuk tiga faktor atau lebih, kelompokkan setiap jenis faktor dengan argumen yang sama. Jika faktor 0, kedua ruas nol. Pada eksponen positif kita tidak perlu menyingkirkan nol.

Contoh:

```math
(3u^2v^5)^4=3^4(u^2)^4(v^5)^4=81u^8v^{20}.
```

Perhatikan koefisien 3 ikut dipangkatkan. Gunakan dua hukum secara bertahap: pecah pangkat dari produk, lalu kalikan indeks pada pangkat dari pangkat.

Untuk kelompok ekspresi:

```math
[2t^3(s-7)^2]^3=2^3 t^9(s-7)^6=8t^9(s-7)^6.
```

Bentuk $s-7$ masih satu basis; ia tidak dipisah menjadi $s^6-7^6$. Jika pemangkatan terluar menaungi sebuah jumlah, kita tidak dapat menerapkan hukum produk. Penyangkal: $(2+3)^3=125$, sedangkan $2^3+3^3=35$. Mengapa bukan identitas? Karena dalam ekspansi $(2+3)(2+3)(2+3)$ terdapat produk silang 2 dan 3 yang tidak muncul di ruas kanan.

Untuk basis yang memuat banyak faktor seperti $(7d^2e^3f^4g^5h^6)^2$, atur setiap faktor secara terpisah: $49d^4e^6f^8g^{10}h^{12}$. Kita tidak perlu menulis seluruh pengulangan; representasi ini sudah membuktikan berapa faktor setiap basis melalui hukum umum.

### 2.3 Pangkat dari hasil bagi

Ambil real $a,b$ dengan $b\ne0$ dan $n$ integer positif. Definisi menghasilkan $n$ salinan hasil bagi:

```math
\left(\frac ab\right)^n
=\frac ab\cdot\frac ab\cdots\frac ab
=\frac{a^n}{b^n}.
```

Pembilang setiap salinan menjadi faktor pembilang total, dan penyebut setiap salinan faktor penyebut total. Karena $b\ne0$, $b^n\ne0$. Tidak ada syarat $a\ne0$ untuk eksponen positif: pembilang boleh nol, penyebut tidak.

Contoh

```math
\left(\frac{-3x^2}{2(y-4)^3}\right)^4
=\frac{81x^8}{16(y-4)^{12}},\qquad y\ne4.
```

Koefisien $-3$ menjadi $(-3)^4=81$, bukan -81. Eksponen dalam $2,3$ masing-masing dikali 4. Periksa domain terlebih dahulu; $x=0$ diperbolehkan karena hanya faktor pembilang berpangkat positif.

Jika $r,s,t,w$ indeks positif, $\left(a^rb^s/c^t\right)^w=a^{rw}b^{sw}/c^{tw}$ dengan $c\ne0$. Tidak perlu menebak nilai indeks agar dapat menyederhanakan. Jika penyebut $c^t$ merupakan hasil pangkat 0 dalam situasi lain, definisinya tetap harus diperiksa.

Kredit: R2 §2.7.2–2.7.9 hlm. 88–92; hukum pangkat dari pangkat, produk, hasil bagi, indeks simbolis, dan basis kelompok. Ketiga bukti merupakan konsekuensi dari definisi dan operasi real, bukan pola empiris.

## 3. Memilih rute penyederhanaan yang sah

Ambil

```math
\left(\frac{18a^5b^7}{6a^3b^2}\right)^3,\quad a,b\ne0.
```

**Rute A:** sederhanakan bagian dalam terlebih dahulu:

```math
(3a^{5-3}b^{7-2})^3=(3a^2b^5)^3=27a^6b^{15}.
```

**Rute B:** pangkatkan seluruh pembilang dan penyebut terlebih dahulu:

```math
\frac{18^3a^{15}b^{21}}{6^3a^9b^6}
=27a^{15-9}b^{21-6}=27a^6b^{15}.
```

Kedua rute ekuivalen pada domain asal. Rute A umumnya lebih mudah secara aritmetika, sebab koefisien dikecilkan sebelum dipangkatkan. Namun rute B dapat membantu memeriksa bahwa setiap faktor telah dipangkatkan. Keduanya tidak membenarkan mengubah tanda atau membatalkan faktor yang tidak identik.

Untuk campuran beberapa pangkat, misal

```math
\frac{(2p^3q^2)^4(3p^2q^5)^2}{(6p^5q^3)^2},\quad p,q\ne0,
```

koefisien $2^4\cdot3^2/6^2=16\cdot9/36=4$. Indeks $p$: $12+4-10=6$. Indeks $q$: $8+10-6=12$. Maka $4p^6q^{12}$. Kurangi eksponen per basis, bukan mengurangi semua angka sebagai satu kelompok.

Jika basis merupakan ekspresi panjang, beri nama sementara. Untuk $A=x^2-2x+3$ dan $B=y-1$, ekspresi $\frac{9A^7B^2}{3A^3B}\cdot(2AB^2)^2$ menyederhana menjadi $3A^4 B\cdot4A^2B^4=12A^6B^5$. Domain $A,B\ne0$. Karena $A=(x-1)^2+2>0$ untuk setiap real $x$, larangan nyata ialah $y\ne1$. Tidak perlu mendistribusikan polinomial sampai derajat besar. Mempertahankan kelompok basis adalah keputusan penyederhanaan yang sah.

### 3.1 Pangkat luar nol

$(3a^2b^5)^0=1$ jika dan hanya jika basis pangkatnya terdefinisi dan nonnol, yakni $a,b\ne0$. Ini bukan hasil "tiga pangkat nol dan dua variabel pangkat nol" yang bebas syarat.

Perhatikan $\left((x^2-4)/(y-2)\right)^0$. Pertama penyebut dalam mensyaratkan $y\ne2$. Kedua, basis seluruh pecahan harus nonnol, sehingga pembilang $x^2-4\ne0$; dengan memfaktorkan menjadi $(x-2)(x+2)$, kita mendapat $x\ne2,-2$. Maka hasil 1 dengan tiga batas domain tersebut. Bila $x=2$, pecahan asal bernilai nol dan pangkat luar $0^0$ tidak didefinisikan dalam konvensi buku ini.

Untuk $\left((x^2+1)/(y-2)\right)^0$, pembilang selalu positif sehingga tidak menambah larangan. Hanya $y\ne2$. Perbedaan kedua contoh menunjukkan mengapa memeriksa basis secara eksplisit lebih baik daripada aturan generik "semua peubah tidak sama nol", yang kadang terlalu ketat dan kadang kurang ketat.

Kredit: R2 hlm. 92–96, contoh penyederhanaan bagian dalam versus pangkat terlebih dahulu, ragam bentuk produk/hasil bagi dan eksponen nol. Kasus domain lebih rinci dikembangkan dari definisi.

## 4. Eksponen negatif: kebalikan yang unik

### 4.1 Invers aditif dan invers perkalian

Bilangan $b$ adalah kebalikan perkalian dari $a$ apabila $ab=1$. Jika $a\ne0$, kebalikan $1/a$ ada dalam bilangan real. Ia unik: dari $ab=ac=1$ dan $a\ne0$, membagi dengan $a$ memberi $b=c$. Untuk $a=0$, tidak ada $b$ yang membuat $0b=1$.

| Bilangan | Kebalikan perkalian | Lawan penjumlahan |
|---|---|---|
| $6$ | $1/6$ | $-6$ |
| $-8$ | $-1/8$ | $8$ |
| $3/11$ | $11/3$ | $-3/11$ |
| $-2/5$ | $-5/2$ | $2/5$ |
| $u^4$, $u\ne0$ | $1/u^4$ | $-u^4$ |

Tanda minus pada sebuah indeks pangkat akan berarti mengambil invers perkalian dari pangkat positif, bukan invers aditif dari nilainya. Ini akan menjadi definisi baru.

### 4.2 Nilai apa yang harus diberikan kepada $a^{-n}$?

Jika kita ingin mempertahankan hukum produk pada indeks negatif, maka untuk $a\ne0,n>0$ integer,

```math
a^n a^{-n}=a^{n+(-n)}=a^0=1.
```

Ini adalah syarat konsistensi yang kita inginkan, belum pembuktian hukum dengan indeks negatif. Karena $a^n\ne0$ dan invers unik, satu-satunya pilihan yang sesuai adalah

```math
a^{-n}:=\frac1{a^n},\qquad a\ne0.
```

Simbol $:=$ berarti mendefinisikan. Sesudah ini kita dapat membuktikan hukum produk untuk semua indeks. Jika mendefinisikan $a^{-n}=-a^n$, hasil kali $a^n\cdot(-a^n)=-a^{2n}$ bukan 1, sehingga pilihan itu tidak konsisten dengan aturan yang kita inginkan.

Contoh $5^{-3}=1/125$. Apabila basis negatif, $(-5)^{-3}=1/(-125)=-1/125$, tetapi $(-5)^{-2}=1/25$. Pangkat negatif tidak otomatis menghasilkan angka negatif. Tanda hasil bergantung pada basis dan paritas indeks integer.

Pangkat negatif dari pecahan nonnol memberi

```math
\left(\frac{2}{7}\right)^{-3}
=\frac1{(2/7)^3}=\frac1{8/343}
=\frac{343}{8}.
```

Perhatikan dua perbedaan lainnya:

```math
-3^{-2}=-1/9,\qquad (-3)^{-2}=1/9,\qquad 3^{-(-2)}=3^2=9.
```

Yang pertama tanda luar mengalikan nilai dengan -1, yang kedua tanda bagian dari basis; yang ketiga indeksnya sebenarnya positif dua. Jangan mengandalkan slogan dua negatif menjadi positif tanpa mengenali operasi yang terjadi.

Kredit: R2 §3.7.2–3.7.5 hlm. 153–154; R1 Bab 3 §3 hlm. 71–72 (makna pangkat nol dan negatif). Makna invers bukan perkiraan, melainkan definisi yang konsisten dengan field real.

## 5. Mengapa semua hukum integer tetap benar?

Kini kita mendefinisikan $a^k$, $a\ne0$, bagi setiap integer $k$: jika $k>0$, perkalian berulang; jika $k=0$, 1; jika $k<0$, invers pangkat positif. Semua nilai $a^k$ nonnol. Mari membuktikan hukum yang sebelumnya hanya diketahui pada indeks positif.

### 5.1 Hukum produk tanpa pembatasan tanda eksponen

Teorema: $a^pa^q=a^{p+q}$ untuk semua integer $p,q$ dan $a\ne0$.

Jika $p,q>0$, bukti di Bagian A telah berlaku. Jika satu atau keduanya nol, identitas perkalian membuktikan. Jika keduanya negatif, tulis $p=-m,q=-n$ dengan $m,n>0$:

```math
a^{-m}a^{-n}
=\frac1{a^m}\frac1{a^n}
=\frac1{a^{m+n}}=a^{-(m+n)}=a^{p+q}.
```

Jika tanda berbeda, gunakan komutativitas untuk meletakkan eksponen positif pertama. Misal $p=m,q=-n$, sehingga

```math
a^m a^{-n}=\frac{a^m}{a^n}.
```

Ada tiga kasus:

- $m>n$: hukum hasil bagi positif memberi $a^{m-n}$.
- $m=n$: hasil 1, yaitu $a^0$.
- $m<n$: karena $a^n=a^m a^{n-m}$, hasil pembatalan $1/a^{n-m}=a^{m-n}$.

Pada ketiga kasus hasil tepat $a^{m+(-n)}$. Kita sudah mencakup seluruh kemungkinan tanda dan nol. Jadi teorema terbukti tanpa membenarkan dirinya sendiri.

### 5.2 Hukum hasil bagi

Teorema produk memberi $a^qa^{-q}=1$ untuk setiap $q\in\mathbb Z$. Karena invers unik, $a^{-q}=1/a^q$. Maka

```math
\frac{a^p}{a^q}=a^p a^{-q}=a^{p-q},\qquad a\ne0.
```

Contoh $\frac{x^{-7}}{x^{-3}}=x^{-7-(-3)}=x^{-4}=1/x^4$ pada $x\ne0$. Jangan menulis $x^{-10}$; operasi yang dilakukan adalah mengurangi eksponen penyebut, termasuk tanda negatifnya.

Jika $p=5,q=-2$, hasil $a^7$. Jika $p=-5,q=2$, hasil $a^{-7}$. Jika sama, $a^0=1$. Semua kasus adalah manifestasi satu aturan setelah syarat terpenuhi.

### 5.3 Pangkat dari pangkat

Untuk $a\ne0$ dan integer $p,q$, kita buktikan $(a^p)^q=a^{pq}$. Jika $q>0$, gunakan $q$ salinan $a^p$ dan hukum produk integer. Jika $q=0$, basis $a^p$ nonnol, jadi kiri 1 dan kanan $a^{p\cdot0}=1$. Jika $q=-r$ dengan $r>0$,

```math
(a^p)^{-r}=\frac1{(a^p)^r}=\frac1{a^{pr}}=a^{-pr}=a^{pq}.
```

Bukti berlaku meski $p=0$ atau $p<0$. Contoh $(u^{-3})^{-4}=u^{12}$ pada $u\ne0$. Jangan karena hasil akhirnya mempunyai indeks positif lalu mengizinkan $u=0$; pangkat dalam yang negatif didefinisikan lebih dahulu dan menolaknya.

### 5.4 Pangkat dari produk dan hasil bagi

Ambil $a,b\ne0$. Untuk $q>0$, bukti telah ada; $q=0$ memberi 1 pada kedua ruas. Untuk $q=-r<0$:

```math
(ab)^{-r}=\frac1{(ab)^r}=\frac1{a^rb^r}=a^{-r}b^{-r}.
```

Maka $(ab)^q=a^qb^q$ untuk seluruh integer $q$ pada kedua basis nonnol. Hukum hasil bagi dapat diturunkan dari $a/b=ab^{-1}$:

```math
(a/b)^q=(ab^{-1})^q=a^q(b^{-1})^q=a^qb^{-q}=a^q/b^q.
```

Bila $q>0$, pembilang boleh nol selama penyebut nonnol (bukti positif §2). Syarat basis nonnol pada versi integer penuh sengaja dibuat kuat agar definisi aman untuk semua tanda. Tidak berarti bahwa semua ekspresi pangkat positif wajib berbasis nonnol.

| Operasi | Hukum pada basis nonnol, indeks integer |
|---|---|
| Produk | $a^pa^q=a^{p+q}$ |
| Hasil bagi | $a^p/a^q=a^{p-q}$ |
| Pangkat pangkat | $(a^p)^q=a^{pq}$ |
| Pangkat produk | $(ab)^q=a^qb^q$ |
| Pangkat hasil bagi | $(a/b)^q=a^q/b^q$ |

Eksponen rasional dan real akan memerlukan syarat lain; kita belum menyatakan aturan berbasis negatif berlaku untuk pangkat pecahan sembarang.

Kredit: R2 §2.7, §3.7 dan R1 Bab 3 §3 hlm. 71–72 untuk generalisasi hukum pangkat; seluruh bukti kasus integer disajikan eksplisit.

## 6. Memindahkan faktor tanpa mengubah nilai

Dalam percakapan kita sering mengatakan "pindahkan pangkat negatif ke penyebut". Hal itu sebenarnya identitas dari definisi invers. Misal $x^{-3}y^5=y^5/x^3$ dengan $x\ne0$. Sebaliknya $a^2/b^{-4}=a^2 b^4$ dengan $b\ne0$ karena membagi dengan $1/b^4$ sama dengan mengalikan $b^4$. Yang diubah ialah **faktor utuh**, bukan tanda minus saja atau satu suku dari jumlah.

### 6.1 Produk dengan lebih dari satu sifat basis

Sederhanakan $-12a^3b^{-5}(u^2-3u+5)^{-2}(u-4)^7$ dengan hanya eksponen positif. Faktor negatif $b^{-5}$, $(u^2-3u+5)^{-2}$ menjadi penyebut.

```math
-\frac{12a^3(u-4)^7}{b^5(u^2-3u+5)^2}.
```

Domain $b\ne0$, $u^2-3u+5\ne0$. Karena $u^2-3u+5=(u-3/2)^2+11/4>0$ untuk setiap real u, larangan efektif hanya $b\ne0$. Tidak perlu mengembangkan pangkat polinomial. Nilai $u=4$ atau $a=0$ sah, karena hanya menyebabkan pembilang nol.

Misal $6g^{-3}(g-2)^4(g-2)^{-9}$. Basis $g-2$ identik, jumlah indeks $4+(-9)=-5$, hasil $6/[g^3(g-2)^5]$ dengan $g\ne0,2$. Bila $g=2$, faktor positif $(g-2)^4$ memang nol, namun faktor negatif $(g-2)^{-9}$ tak terdefinisi. Produk nol kali ekspresi tak terdefinisi tidak bisa dinyatakan nol.

### 6.2 Campuran produk dan hasil bagi

Sederhanakan

```math
\frac{24a^{-3}b^8c^{-2}}{9a^2b^{-4}d^5}.
```

Domain: $a,b,c,d\ne0$. $a,c$ dipangkatkan negatif di pembilang, $a,d$ berada dalam penyebut berpangkat positif, $b$ memiliki pangkat negatif di penyebut. Koefisien $24/9=8/3$; indeks $a$: $-3-2=-5$; $b$: $8-(-4)=12$; $c$: -2; $d$: -5. Jadi bentuk tanpa eksponen negatif ialah

```math
\frac{8b^{12}}{3a^5c^2d^5}.
```

Jika instruksi meminta **tanpa penyebut**, bentuk yang sesuai ialah $8\cdot3^{-1}a^{-5}b^{12}c^{-2}d^{-5}$. Dua representasi berbeda, nilai dan domain sama.

Contoh lainnya:

```math
\frac{(x-2)^5(y+3)^{-7}}{(x-2)^8(y+3)^{-9}}
=(x-2)^{-3}(y+3)^2=\frac{(y+3)^2}{(x-2)^3}.
```

Batas asli $x\ne2,y\ne-3$. Pada hasil akhir $y+3$ berpangkat positif di pembilang, tetapi batas $y\ne-3$ jangan dibuang. Bentuk sederhana mempunyai nilai di titik itu, sementara bentuk asal tidak.

### 6.3 Pangkat negatif dari basis pecahan

Sederhanakan $\left(\frac{6m^{-2}n^5}{3m^4n^{-1}}\right)^{-3}$ dengan $m,n\ne0$. Cara pertama: bagian dalam $2m^{-6}n^6$. Pangkat luar -3 membuat

```math
2^{-3}m^{18}n^{-18}=\frac{m^{18}}{8n^{18}}.
```

Cara kedua: balik seluruh basis dahulu, lalu pangkatkan positif 3. Maka $\left(\frac{3m^4n^{-1}}{6m^{-2}n^5}\right)^3=(\frac12m^6n^{-6})^3$. Hasil identik. Perhatikan koefisien 2 juga menjadi kebalikan pangkat tiga. Jangan ingat bagian variabel saja.

Pangkat luar negatif membuat pembilang basis asli wajib nonnol. Untuk $\left(\frac{2x^2}{3y}\right)^{-2}$ syarat $x,y\ne0$, hasil $9y^2/(4x^4)$, dengan domain sama.

### 6.4 Tidak memindahkan suku penjumlahan

Contoh $1/(1+x^{-2})$. Batas $x\ne0$, dan penyebut $1+1/x^2>0$. Kalikan pembilang dan penyebut dengan $x^2$:

```math
\frac1{1+x^{-2}}=\frac{x^2}{x^2+1},\qquad x\ne0.
```

Bukan $1+x^2$ dan bukan $x^2$. Pengali bekerja pada **seluruh** penyebut, termasuk suku konstanta 1. Hukum memindahkan faktor tidak dapat dipakai pada satu suku tanpa melakukan aljabar penjumlahan.

Untuk $\frac{7u^3}{11v^2}$ tanpa garis penyebut, tulis $7\cdot11^{-1}u^3v^{-2}$ dengan $v\ne0$. Jika instruksi meminta eksponen positif, bentuk asal justru sudah dalam format itu. "Sederhana" memiliki tujuan representasi, bukan satu bentuk wajib untuk segala kebutuhan.

Kredit: R2 §3.7.6–3.7.10 hlm. 154–156 dan latihan hlm. 157–162, pemindahan faktor di kedua arah, kelompok polinomial, pecahan bertingkat, format tanpa penyebut, pangkat majemuk dan nilai eksponen negatif.

## 7. Evaluasi numerik berpangkat negatif

Hitung $2^{-3}+3^{-2}$. Kedua suku adalah bilangan rasional, bukan faktor identik. Ubah ke pecahan: $1/8+1/9=17/72$. Menjumlahkan indeks -3 dan -2 tidak sah karena operasi utamanya penjumlahan dan basis berbeda.

Hitung $\frac3{4^{-3}}+\frac2{5^{-2}}$. Pembagian oleh kebalikan memberi $3\cdot4^3+2\cdot5^2=192+50=242$. Kesalahan membaca $3/64+2/25$ mengabaikan bahwa penyebut sudah merupakan kebalikan.

Hitung

```math
\frac{2^{-1}+3^{-1}}{2^{-2}+3^{-2}}.
```

Pembilang $1/2+1/3=5/6$, penyebut $1/4+1/9=13/36$. Hasil $(5/6)/(13/36)=(5/6)(36/13)=30/13$. Tidak ada pembatalan suku antar pembilang dan penyebut tanpa terlebih dahulu menjadikannya produk.

Untuk $(-4)^3(-4)^{-1}$, basis identik $-4$, hasil $(-4)^2=16$. Tetapi $(-4)^{-3}(4)^3=-1$ karena basis berbeda tanda; masing-masing faktor ialah $-1/64$ dan 64. Pada $(-1)^{-1}(-1)^{-3}$, kedua faktor -1 sehingga produk 1. Syarat paritas tetap relevan ketika basis negatif dan indeks negatif.

Untuk $\frac{2^8-2^5}{3\cdot5-7}$, pembilang $256-32=224$, penyebut $15-7=8$, hasil 28. Kita juga boleh memfaktorkan pembilang $2^5(2^3-1)=224$. Ini berbeda dari mencoret pangkat melalui tanda pengurangan. Perhitungan tetap harus menghormati struktur.

Kredit: R2 hlm. 156, 160–162, latihan numerik dengan eksponen negatif, pembagian di penyebut, basis negatif, pecahan berisi jumlah, serta review.

## 8. Checklist metode

1. Tulis batas domain ekspresi asli. Pangkat nol/negatif membutuhkan basis nonnol; setiap penyebut harus terdefinisi dan tidak nol.
2. Cari operasi utama dan semua kelompok. Jika ada pangkat luar, sederhanakan bagian dalam atau pangkatkan seluruh faktor secara konsisten.
3. Pisahkan koefisien dan faktor simbolis, kumpulkan indeks per basis identik dengan tanda yang benar.
4. Ketika membagi, kurangi seluruh indeks penyebut dalam kurung. Ketika mempangkatkan pangkat, kalikan indeks.
5. Pilih bentuk akhir yang diminta (eksponen positif saja atau tanpa penyebut), lalu periksa kembali batas yang hilang dari bentuk sederhana.
6. Bila menguji numerik, pilih nilai sah termasuk negatif bila diperbolehkan; tetapi identitas harus dibuktikan melalui hukum umum.

Review R2 §2.7 dan §3.7 mengingatkan kita pada distributivitas, klasifikasi integer, prioritas operasi, hukum sebelumnya dan substitusi bertanda. Kerjakan latihan berikut dalam rangkaian; latihan dibuat baru untuk menguji setiap keterampilan itu.

## 9. Latihan bertingkat

Semua indeks simbolis yang disebut bilangan asli berarti integer positif untuk latihan ini, kecuali dinyatakan lain. Semua variabel real, pertahankan domain asli. Jika instruksi "eksponen positif saja", bilangan berpangkat nol yang terdefinisi harus dihitung menjadi 1.

### A. Makna dan bukti

1. Buktikan $(a^m)^n=a^{mn}$ untuk $m,n>0$ integer.
2. Buktikan $(ab)^n=a^nb^n$ untuk $n>0$, termasuk basis nol, dan identifikasi sifat real yang diperlukan.
3. Buktikan $(a/b)^n=a^n/b^n$ untuk $n>0$, dengan syarat penyebut.
4. Berikan penyangkal bahwa $(u+v)^3=u^3+v^3$ selalu.
5. Tentukan kebalikan perkalian $-9,2/11,-5/8,u^6$ ($u\ne0$).
6. Buktikan keunikan invers dan alasan nol tidak memilikinya.
7. Turunkan definisi $a^{-n}$ sebagai perluasan hukum produk yang konsisten.
8. Buktikan hukum produk ketika kedua eksponen negatif.
9. Buktikan hukum produk jika tanda eksponen berbeda, termasuk ketiga kasus selisih.
10. Buktikan pangkat dari pangkat untuk eksponen luar negatif.
11. Buktikan hukum pangkat hasil bagi untuk indeks negatif.
12. Jelaskan mengapa $(0^3)^0$ tak terdefinisi sedangkan $(a^3)^0=1$ ketika $a\ne0$.

### B. Pangkat majemuk

13. Sederhanakan $(a^6)^4$.
14. Sederhanakan $(x^{12})^5$.
15. Sederhanakan $(r^{\triangle})^{\square}$.
16. Sederhanakan $(uv)^{\star}$.
17. Sederhanakan $(-3st)^4$.
18. Sederhanakan $(5a^3b^4c)^3$.
19. Sederhanakan $(2p^4q^2r^3s^5t^2)^5$.
20. Sederhanakan $[6z^3(t-1)^2]^2$.
21. Sederhanakan $[(a-3)(a+4)^2]^4$.
22. Sederhanakan $(a^{p+1}b^{2q})^3$.
23. Sederhanakan $(8x^3y^5)^0$.
24. Sederhanakan $\left(\frac{3}{4}a^2b^5\right)^3$.
25. Sederhanakan $(3x^2y)^3(2xy^4)^2$.
26. Sederhanakan $(u^2v^3)^4(u^3v^2)^2$.
27. Sederhanakan $\frac{(8a^4b^3)^2}{(4a^2b)^2}$.
28. Sederhanakan $\frac{(t^8v^5)^3}{(t^2v)^5}$.
29. Sederhanakan $\frac{(5a^4b^2)^4(3a^2b)^2}{(15a^3b^3)^2}$.
30. Sederhanakan $\left(\frac{3x^2}{7y^3}\right)^2$.
31. Sederhanakan $\left(\frac{4^2p^3q^7}{3^2q^2r^4}\right)^3$.
32. Sederhanakan $\left[\frac{3x^2(y+4)^3}{2(x-1)}\right]^4$.
33. Sederhanakan $\left(\frac{12x^5y^3}{4x^2y}\right)^3$.
34. Sederhanakan $\frac{(x^{n+4})^3}{x^{2n}}$.
35. Sederhanakan $\frac{(3a^\triangle b^\square)^\circ}{(5x^\star y)^\triangle}$.
36. Sederhanakan $\left(\frac{2a^\triangle b^\square}{5a^\star b^\circ}\right)^0$.

### C. Pangkat negatif dan bentuk campuran

37. Tulis hanya dengan eksponen positif $t^{-6}$.
38. Tulis hanya dengan eksponen positif $(4a)^{-3}$.
39. Tulis hanya dengan eksponen positif $(x-8)^{-12}$.
40. Tulis hanya dengan eksponen positif $(r+5)^{-(-3)}$.
41. Tulis hanya dengan eksponen positif $3x^4y^{-5}z^{-2}$.
42. Tulis hanya dengan eksponen positif $5a^{-3}b^4c^{-5}d^7e^{-1}$.
43. Tulis hanya dengan eksponen positif $7p^3(p+2)^{-4}(q-3)^2$.
44. Tulis hanya dengan eksponen positif $(x^2+1)^{-3}(x^3-2)^{-2}$.
45. Tulis hanya dengan eksponen positif $4b^{-5}(b^2-2)^{-3}(a+6)^4$.
46. Tulis hanya dengan eksponen positif $(3x^{-3})(-5x^7y^{-4})$.
47. Tulis hanya dengan eksponen positif $(2p^{-3}q^{-4}r)(6p^6q^{-2}r^{-3})$.
48. Tulis hanya dengan eksponen positif $(a-2)^3(a-2)^{-11}$.
49. Tulis hanya dengan eksponen positif $(c+9)^{-5}(c+9)^{-2}(c+9)^8$.
50. Tulis hanya dengan eksponen positif $7a^4b^{-5}(a^2+2)^{-3}\cdot 3a^{-2}b(a^2+2)^5$.
51. Tulis hanya dengan eksponen positif $2^4x^2 2^{-4}x^{-2}$.
52. Tulis hanya dengan eksponen positif $\frac{1}{z^{-9}}$.
53. Tulis hanya dengan eksponen positif $\frac{8}{m^3n^{-5}}$.
54. Tulis hanya dengan eksponen positif $\frac{35u^{-7}v^6w^{-4}}{14u^{-3}v^{-2}t^{-5}}$.
55. Tulis hanya dengan eksponen positif $\frac{12a^4b^3c^8}{18a^7b^3c^2}$.
56. Tulis hanya dengan eksponen positif $\frac{3^7x^{-4}y^5}{3^{-2}x^3y^2}$.
57. Tulis hanya dengan eksponen positif $\frac{(x+7)^4(y-1)^{-3}}{(x+7)^6(y-1)^{-9}}$.
58. Tulis hanya dengan eksponen positif $\frac{20(a^2+7)^{-4}b^3c^{-6}}{2^{-3}(a^2+7)^{-5}b^{-1}d^2}$.
59. Tulis hanya dengan eksponen positif $(y^8)^{-4}$.
60. Tulis hanya dengan eksponen positif $(z^{-5})^3$.
61. Tulis hanya dengan eksponen positif $(h^{-4})^{-5}$.
62. Tulis hanya dengan eksponen positif $(a^0)^{-3}$.
63. Tulis hanya dengan eksponen positif $(2u^{-3}v^4)^{-2}$.
64. Tulis hanya dengan eksponen positif $(a^{-2}b^3c^0)^4$.
65. Tulis hanya dengan eksponen positif $\left(\frac{y^4}{x^{-5}}\right)^3$.
66. Tulis hanya dengan eksponen positif $\left(\frac{a^{-4}}{b^{-3}}\right)^{-2}$.
67. Tulis hanya dengan eksponen positif $\left(\frac{4b}{a^3}\right)^{-4}$.
68. Tulis hanya dengan eksponen positif $\left(\frac{7^{-1}a^4 b^{-5}}{x^{-3}y^2}\right)^2$.
69. Tulis hanya dengan eksponen positif $\left(\frac{8m^{-3}n^6}{4m^{-5}n^2}\right)^3$.
70. Tulis hanya dengan eksponen positif $\left(\frac{r^7s^{-2}}{m^{-4}n^3}\right)^{-2}$.
71. Tulis tanpa garis penyebut $\frac{6p^3q^7}{5r^4}$.
72. Tulis tanpa garis penyebut $\frac{28m^{-4}n^5}{7^{-1}x^6}$.

### D. Evaluasi numerik dan review

73. Hitung atau sederhanakan $8^{-2}$.
74. Hitung atau sederhanakan $(-3)^{-3}$.
75. Hitung atau sederhanakan $-5^{-2}$.
76. Hitung atau sederhanakan $(-7)^{-1}$.
77. Hitung atau sederhanakan $12\cdot2^{-3}$.
78. Hitung atau sederhanakan $3^{-2}2^{-4}$.
79. Hitung atau sederhanakan $2^{-1}5^{-1}7^{-1}$.
80. Hitung atau sederhanakan $10^{-3}+7\cdot10^{-3}$.
81. Hitung atau sederhanakan $(-6)^4(-6)^{-2}$.
82. Hitung atau sederhanakan $(-3)^{-3}3^3$.
83. Hitung atau sederhanakan $(2^2)(2^{-5})$.
84. Hitung atau sederhanakan $\frac{5}{3^{-3}}$.
85. Hitung atau sederhanakan $\frac{4^{-1}}{7^{-2}}$.
86. Hitung atau sederhanakan $\frac{3^4-9}{3^{-2}}$.
87. Hitung atau sederhanakan $\frac{2^{-1}+5^{-1}}{2^{-2}+5^{-2}}$.
88. Hitung atau sederhanakan $\frac{2^9-2^4}{3\cdot12-5}$.
89. Hitung atau sederhanakan $(2/3)^{-4}$.
90. Hitung atau sederhanakan $(6a^2b^0)^3$.
91. Hitung atau sederhanakan $-19+8$.
92. Hitung atau sederhanakan $14-(-9)$.
93. Hitung atau sederhanakan $(-4)(-7)+3(-6)$.
94. Buktikan tidak ada integer terkecil.
95. Distribusikan $6t(4a-9)$ dan sederhanakan $(3t^2u)(7tu^5)$.
96. Sederhanakan $\frac{42x^9y^6z^0}{14x^4y^2}$.
97. Hitung $\frac{(7-4)^2+(2+3)^3+2}{5^2-2\cdot4-1}$.
98. Hitung $M=(-2k-7t)/(kt+8)$ bila $k=5,t=-2$.

## 10. Pembahasan

### A. Makna dan bukti

1. Hasil kali $n$ salinan $a^m$ berisi $mn$ faktor a. Asosiativitas memberi $a^{mn}$, juga saat $a=0$.
2. $n$ salinan produk $ab$ dapat dikelompokkan menjadi $n$ faktor a dan $n$ faktor b oleh komutativitas/asosiativitas. Jika salah satu nol, kedua ruas nol.
3. Mengalikan $n$ pecahan memberi hasil kali seluruh pembilang dibagi hasil kali seluruh penyebut, $a^n/b^n$. $b\ne0$ menjamin semua penyebut terdefinisi dan nonnol.
4. $u=2,v=1$: hasil pangkat jumlah 27, jumlah pangkat 9.
5. $-1/9,11/2,-8/5,1/u^6$; masing-masing hasil kali dengan asalnya 1.
6. Jika $ab=ac=1$, bagi $a\ne0$ sehingga $b=c$. $0b=0$ untuk setiap b, tidak pernah 1.
7. Konsistensi hukum produk menuntut $a^na^{-n}=a^0=1$. Karena $a^n$ nonnol, invers unik $1/a^n$ memaksa pilihan definisi itu.
8. Tulis $p=-m,q=-n$. Produk $1/(a^ma^n)=1/a^{m+n}=a^{p+q}$ untuk $a\ne0$.
9. Komutativitas mengizinkan indeks positif $m$ pertama. $a^ma^{-n}=a^m/a^n$; jika $m>n$ hasil $a^{m-n}$, jika sama 1, jika $m<n$ hasil $1/a^{n-m}=a^{m-n}$.
10. $q=-r$, $r>0$. $(a^p)^q=1/(a^p)^r=1/a^{pr}=a^{-pr}$ untuk $a\ne0$. Jika $p=0$, kedua ruas 1.
11. $(a/b)^{-r}=1/(a/b)^r=1/(a^r/b^r)=b^r/a^r=a^{-r}/b^{-r}$, syarat $a,b\ne0$.
12. $0^3=0$, jadi pangkat luar $0^0$ tak didefinisikan. Jika $a\ne0$, produk tiga faktor nonnol pun nonnol dan pangkat luar bernilai 1.

### B. Pangkat majemuk

13. $a^{6\cdot4}=a^{24}$. Basis a boleh nol.
14. $x^{60}$. Kalikan indeks 12 dan 5.
15. $r^{\triangle\square}$. Kedua indeks integer positif sesuai asumsi.
16. $u^\star v^\star$. Pangkat dikenakan pada kedua faktor.
17. $81s^4t^4$. Koefisien (−3)^4=81.
18. $125a^9b^{12}c^3$. 5³=125 dan indeks 3,4,1 masing-masing dikali 3.
19. $32p^{20}q^{10}r^{15}s^{25}t^{10}$. Pangkat kelima diberikan ke setiap faktor.
20. $36z^6(t-1)^4$. Kelompok t−1 tetap satu basis.
21. $(a-3)^4(a+4)^8$. Kedua kelompok basis berbeda.
22. $a^{3p+3}b^{6q}$. Kalikan keseluruhan indeks dengan 3.
23. $1,\ x,y\ne0$. Basis keseluruhan harus nonnol.
24. $\frac{27}{64}a^6b^{15}$. Pangkat koefisien adalah (3/4)³.
25. $108x^8y^{11}$. Koefisien 27·4=108; x:6+2, y:3+8.
26. $u^{14}v^{16}$. Indeks u:8+6; v:12+4.
27. $4a^4b^4,\ a,b\ne0$. Pisahkan koefisien (8/4)^2 dan pangkat dari selisih indeks.
28. $t^{14}v^{10},\ t,v\ne0$. t:24−10; v:15−5.
29. $25a^{14}b^4,\ a,b\ne0$. Koefisien 5⁴·3²/15²=25; a:16+4−6=14; b:8+2−6=4.
30. $\frac{9x^4}{49y^6},\ y\ne0$. x boleh nol karena pembilang berpangkat positif.
31. $\frac{4^6p^9q^{15}}{3^6r^{12}},\ q,r\ne0$. Kelompok q disederhanakan menjadi q⁵ sebelum pangkat luar.
32. $\frac{81x^8(y+4)^{12}}{16(x-1)^4},\ x\ne1$. Pangkatkan setiap faktor, y boleh −4.
33. $27x^9y^6,\ x,y\ne0$. Di dalam diperoleh 3x³y²; pangkat tiga memberi hasil.
34. $x^{n+12},\ x\ne0$. Selisih 3(n+4)−2n=n+12.
35. $\frac{3^\circ a^{\triangle\circ} b^{\square\circ}}{5^\triangle x^{\star\triangle}y^\triangle},\ x,y\ne0$. Indeks simbol arbitrer; masing-masing pangkat luar dikenakan pada semua faktor.
36. $1,\ a,b\ne0$. Penyebut dan seluruh basis luar harus nonnol.

### C. Pangkat negatif dan bentuk campuran

37. $1/t^6,\ t\ne0$. Definisi.
38. $1/(64a^3),\ a\ne0$. Ambil invers basis berpangkat tiga.
39. $1/(x-8)^{12},\ x\ne8$. Kelompok basis utuh.
40. $(r+5)^3$. Indeks sebenarnya +3, jadi r=−5 sah.
41. $3x^4/(y^5z^2),\ y,z\ne0$. Pindahkan faktor negatif utuh.
42. $5b^4d^7/(a^3c^5e),\ a,c,e\ne0$. Setiap basis negatif pindah penyebut.
43. $7p^3(q-3)^2/(p+2)^4,\ p\ne-2$. Basis q−3 boleh nol.
44. $1/[(x^2+1)^3(x^3-2)^2],\ x^3\ne2$. x²+1 selalu positif.
45. $4(a+6)^4/[b^5(b^2-2)^3],\ b\ne0,\ b^2\ne2$. Domain berasal dari kedua kelompok negatif.
46. $-15x^4/y^4,\ x,y\ne0$. x:−3+7=4.
47. $12p^3/(q^6r^2),\ p,q,r\ne0$. Indeks p:3, q:−6, r:−2.
48. $1/(a-2)^8,\ a\ne2$. Jumlah indeks −8.
49. $c+9,\ c\ne-9$. Jumlah indeks 1, batas tetap.
50. $21a^2(a^2+2)^2/b^4,\ a,b\ne0$. Kelompok kuadrat positif, kelompok lain mengikuti syarat asal.
51. $1,\ x\ne0$. Kedua indeks menjadi nol.
52. $z^9,\ z\ne0$. Pembagian oleh invers.
53. $8n^5/m^3,\ m,n\ne0$. Pindah n⁻⁵ dari penyebut.
54. $\frac{5v^8 t^5}{2u^4w^4},\ u,v,w,t\ne0$. Koefisien 35/14; u:−4, v:8, w:−4, t:5.
55. $2c^6/(3a^3),\ a,b,c\ne0$. Indeks b nol; domain b tetap.
56. $\frac{3^9 y^3}{x^7},\ x,y\ne0$. 3:7−(−2)=9, x:−7, y:3.
57. $\frac{(y-1)^6}{(x+7)^2},\ x\ne-7,\ y\ne1$. Indeks −2 dan +6.
58. $\frac{160(a^2+7)b^4}{c^6d^2},\ b,c,d\ne0$. 20÷2⁻³=160; kelompok a²+7 selalu positif.
59. $1/y^{32},\ y\ne0$. Kalikan 8 dengan −4.
60. $1/z^{15},\ z\ne0$. Kalikan −5 dengan 3.
61. $h^{20},\ h\ne0$. Dua tanda negatif pada indeks dikali.
62. $1,\ a\ne0$. Basis dalam pangkat nol harus terdefinisi.
63. $u^6/(4v^8),\ u,v\ne0$. Basis keseluruhan nonnol, indeks tiap faktor dikali −2.
64. $b^{12}/a^8,\ a,c\ne0$. b boleh nol karena pangkat luar positif.
65. $x^{15}y^{12},\ x\ne0$. Dalam kurung x⁵y⁴; y boleh nol.
66. $a^8/b^6,\ a,b\ne0$. Pangkat negatif membalik seluruh pecahan.
67. $a^{12}/(256b^4),\ a,b\ne0$. Baik a sebagai penyebut maupun b sebagai pembilang nonnol.
68. $\frac{a^8x^6}{49b^{10}y^4},\ b,x,y\ne0$. a boleh nol; seluruh pangkat luar positif.
69. $8m^6n^{12},\ m,n\ne0$. Basis dalam 2m²n⁴.
70. $s^4 n^6/(r^{14}m^8),\ r,s,m,n\ne0$. Basis dalam r⁷m⁴/(s²n³), balik dan kuadratkan.
71. $6\cdot5^{-1}p^3q^7r^{-4},\ r\ne0$. Khusus soal ini, tulis tanpa garis penyebut.
72. $196m^{-4}n^5x^{-6},\ m,x\ne0$. Khusus soal ini, tulis tanpa garis penyebut; 28·7=196.

### D. Evaluasi numerik dan review

73. $1/64$.
74. $-1/27$.
75. $-1/25$.
76. $-1/7$.
77. $12/8=3/2$.
78. $1/(9\cdot16)=1/144$.
79. $1/70$.
80. $8/1000=1/125$.
81. $(-6)^2=36$.
82. $-1$.
83. $2^{-3}=1/8$.
84. $5\cdot27=135$.
85. $(1/4)\cdot49=49/4$.
86. $(81-9)\cdot9=648$.
87. $(7/10)/(29/100)=70/29$.
88. $(512-16)/31=16$.
89. $(3/2)^4=81/16$.
90. $216a^6,\ b\ne0$.
91. $-11$.
92. $23$.
93. $28-18=10$.
94. Jika k integer, k−1 integer dan lebih kecil. Jadi setiap calon terkecil memiliki penyangkal.
95. $24at-54t$; produk $21t^3u^6$.
96. $3x^5y^4$ pada $x,y,z\ne0$.
97. Pembilang $9+125+2=136$, penyebut $25-8-1=16$, hasil $17/2$.
98. Pembilang $-10+14=4$, penyebut $-10+8=-2\ne0$, hasil $-2$.

## 11. Evaluasi penguasaan tanpa kunci

1. Buktikan hukum pangkat dari produk dengan menyebutkan komutativitas dan asosiativitas.
2. Buktikan hukum hasil bagi pangkat positif dan negatif serta syarat setiap basis.
3. Buktikan $(a^p)^q=a^{pq}$ untuk seluruh integer pada basis nonnol.
4. Jelaskan alasan keunikan pilihan makna eksponen negatif dan beri penyangkal bahwa eksponen negatif selalu menghasilkan angka negatif.
5. Sederhanakan $[5r^4(s+2)^3]^3$.
6. Sederhanakan $\left(\frac{12u^5v^3}{8u^2v}\right)^4$ dengan dua metode serta domain.
7. Sederhanakan $\frac{(2a^5b^3)^2(3a^2b^4)^3}{(6a^4b^3)^2}$.
8. Sederhanakan $(p^{m+1}q^{n+2})^r$ untuk indeks positif.
9. Selesaikan nilai $\left(\frac{6x^3(y-1)^2}{3(y-1)(x+2)}\right)^0$ dan larangan asal.
10. Ubah $-4^{-3},(-4)^{-3},(-4)^{-2},4^{-(-3)}$ menjadi nilai eksak.
11. Sederhanakan $(x^{-7})^{-3}$ dengan domain.
12. Sederhanakan $5a^{-2}(b^2+1)^{-3}(a-5)^4$ dengan eksponen positif saja.
13. Sederhanakan $\frac{18m^{-5}n^8}{24m^2n^{-3}}$ dalam format positif dan tanpa penyebut.
14. Sederhanakan $\left(\frac{3p^{-4}q^6}{2p^3q^{-5}}\right)^{-2}$.
15. Sederhanakan $\frac{3^4 a^{-3} b^0}{3^{-2}a^4}$ dan domain.
16. Berikan penyangkal bahwa $1/(x^{-1}+y^{-1})=x+y$; tulis bentuk ekuivalen beserta domain.
17. Hitung $\frac{3^{-1}+6^{-1}}{3^{-2}+6^{-2}}$.
18. Hitung $\frac5{2^{-4}}-4(3^{-2})$.
19. Tentukan semua solusi $(x-3)^0=1$ dan alasan pembatasan.
20. Tentukan $M=(-4k-3t)/(kt+5)$ untuk $k=3,t=-2$, cek penyebut.
21. Buktikan tidak ada integer terkecil.
22. Sederhanakan $(4x^0y^2)^3$ dan domain; hitung $-8+12-(5-(-3))+(-4)(-2)$.

Target 19/22, dengan 1–4, 9, 13–16 dan 19 benar secara alasan. Bila masih memindahkan suku di bawah penjumlahan, ulangi §6. Bila nilai hasil benar namun domain salah, coba tiap faktor yang menjadi nol dan telusuri ekspresi asli.

**Audit:** R2 §2.7 dan §3.7 dituntaskan bersama prasyarat Bagian A. R1 Bab 3 §3 tetap terbuka untuk akar orde $n$, pangkat rasional, hukum POW pada domain terkait, rasionalitas dan seluruh tipe persamaan berpangkat. Berikutnya: 2.3 C notasi ilmiah, lalu 2.3 D akar dan pangkat rasional.
