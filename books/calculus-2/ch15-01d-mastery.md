# Bab 15.1 D — Evaluasi lapangan dan konstruksi bilangan real

Kita telah menggunakan bilangan real sejak Basic Math. Pada domain akhir ini, kita melihat mengapa beberapa sifat real merupakan struktur, bukan sekadar daftar bilangan. Fokus evaluasi adalah membuktikan bahwa operasi terdefinisi dengan baik, menguji kelengkapan, dan memahami arti keunikan up to ordered isomorphism.

## 1. Petunjuk

Empat kelompok dengan masing-masing lima soal. Tentukan apakah Anda bekerja dalam sebuah field, ordered field, konstruksi cut, atau kelas ekuivalensi Cauchy. Hati-hati membedakan kesamaan objek dari suatu encoding dengan kesamaan struktur setelah isomorfisme.

## 2. Soal utama

### A — Field, characteristic dan ekstensi

**A1.** Mengapa $\mathbb Z$ dengan operasi biasa bukan field? Apakah $\mathbb Q$ field?

**A2.** Tunjukkan $\mathbb Z/5\mathbb Z$ field dengan mencari inverse semua anggota nonnol. Berikan counterexample untuk $\mathbb Z/6\mathbb Z$.

**A3.** Buktikan characteristic dari field adalah nol atau bilangan prima.

**A4.** Definisikan $\mathbb Q(\sqrt3)=\{a+b\sqrt3:a,b\in\mathbb Q\}$. Buktikan tertutup terhadap perkalian dan setiap anggota nonnol memiliki inverse dalam himpunan.

**A5.** Mengapa $\mathbb C$ tidak bisa menjadi ordered field dengan operasi kompleks biasa?

### B — Dedekind cut

Gunakan konvensi cut sebagai subset $\mathbb Q$ nonkosong, proper, downward closed, tanpa greatest element.

**B1.** Untuk $r\in\mathbb Q$, buktikan $\widehat r=\{q\in\mathbb Q:q\lt r\}$ memenuhi definisi cut.

**B2.** Buktikan dua cut selalu comparable melalui inclusion.

**B3.** Definisikan cut yang merepresentasikan $\sqrt2$ tanpa mengasumsikan bilangan real tersebut sudah tersedia. Buktikan ia nonempty, proper dan downward closed, dan tidak memiliki greatest element.

**B4.** Jika keluarga cut $\mathcal A$ nonkosong dan memiliki upper bound sebuah cut $B$, buktikan union semua cut anggota keluarga merupakan supremum.

**B5.** Buktikan operasi addition cut $A+B=\{a+b:a\in A,b\in B\}$ menghasilkan cut (dengan konvensi ini). Tunjukkan $\widehat r+\widehat s=\widehat{r+s}$.

### C — Cauchy completion dan decimal

**C1.** Definisikan relation pada Cauchy sequence rasional: $(a_n)\sim(b_n)$ jika $a_n-b_n\to0$ dalam arti rasional. Buktikan relation ekuivalen.

**C2.** Buktikan kelas multiplication terdefinisi dengan baik: jika $(a_n)\sim(a'_n)$ dan $(b_n)\sim(b'_n)$, semua Cauchy, maka $(a_nb_n)\sim(a'_nb'_n)$.

**C3.** Jelaskan mengapa Cauchy sequence rasional yang bukan kelas nol akhirnya memiliki magnitude bounded away from zero. Deduksikan inverse sequence sah setelah prefiks berhingga disesuaikan.

**C4.** Jelaskan dua expansion desimal $0.5000\ldots$ dan $0.4999\ldots$ yang merepresentasikan real sama. Bagaimana konvensi tidak eventually sembilan menghindari ambiguity?

**C5.** Buktikan jika dua expansion desimal dengan integer part sama dan keduanya tidak eventually sembilan berbeda pertama kali pada digit ke-$k$, maka digit ke-$k$ yang lebih kecil menunjukkan bilangan yang lebih kecil.

### D — Kelengkapan dan uniqueness

**D1.** Buktikan ordered field lengkap adalah Archimedean melalui supremum.

**D2.** Buktikan rasional yang di-embed dalam ordered field Archimedean dense: untuk $a\lt b$, ada $q$ rasional yang memenuhi $a\lt q\lt b$.

**D3.** Jika $\phi:F\to G$ field isomorphism, buktikan $\phi(0)=0,\phi(1)=1,\phi(-x)=-\phi(x)$ serta $\phi(x^{-1})=\phi(x)^{-1}$ jika $x\ne0$.

**D4.** Mengapa setiap ordered field isomorphism real ke real harus identity? Gunakan bahwa rasional dipertahankan dan dense.

**D5.** Jelaskan mengapa “real numbers unique up to ordered field isomorphism” tidak berarti bahwa semua konstruksi real literal berupa set yang sama.

## 3. Tantangan opsional

**T1.** Buktikan $\operatorname{GF}(4)=\mathbb F_2[t]/(t^2+t+1)$ merupakan field melalui daftar elemen dan inverse nonnol. Berapakah characteristic?

**T2.** Buktikan bahwa cut $A$ mempunyai additive inverse $-A=\{q\in\mathbb Q:\exists r\notin A,\ q\lt -r\}$. Tunjukkan $A+(-A)=\widehat0$ dengan crossing-grid lemma.

**T3.** Jelaskan construction completeness Cauchy real dari Cauchy sequences of rationals via diagonal approximation. Buat argumentasi mengapa setiap Cauchy sequence kelas real memiliki limit real dari sebuah sequence rasional Cauchy.

**T4.** Untuk complete ordered fields $F,G$, dengan embedded rationals yang sama secara struktur, definisikan $\phi(x)=\sup_G\{\iota_G(q):q\in\mathbb Q,\ \iota_F(q)\lt x\}$. Buktikan bahwa $\phi$ adalah ordered field isomorphism dan unik dengan rational bounds.

## 4. Pembahasan A

**A1.** Field memiliki inverse multiplicative untuk setiap anggota nonnol. Dalam $\mathbb Z$, dua tidak memiliki integer inverse; jadi bukan field. Dalam $\mathbb Q$, jika $p/q\ne0$, inverse $q/p$ rasional, dan semua axioms field lainnya diwarisi dari aritmetika biasa.

**A2.** Modulo lima, inverse satu ialah satu, dua inverse tiga ($2\cdot3=6\equiv1$), empat inverse empat ($16\equiv1$). Semua nonnol punya inverse; operasi modulo memenuhi axioms. Modulo enam, dua dan tiga nonnol tetapi $2\cdot3\equiv0$. Field tidak mengizinkan dua zero divisors nonnol, karena inverse satu faktor akan memaksa faktor lain nol.

**A3.** Characteristic ialah integer positif terkecil $n$ dengan $n\cdot1_F=0$, jika ada, atau nol jika tidak. Jika $n=ab$ dengan $1\lt a,b\lt n$, maka $(a\cdot1_F)(b\cdot1_F)=0$ tetapi kedua faktor nonnol oleh minimalitas $n$. Ini bertentangan dengan field. Maka $n$ prima bila positif.

**A4.** Perkalian:

```math
(a+b\sqrt3)(c+d\sqrt3)
=(ac+3bd)+(ad+bc)\sqrt3.
```

Kedua koefisien rasional. Untuk anggota nonnol,

```math
\frac1{a+b\sqrt3}=\frac{a-b\sqrt3}{a^2-3b^2}.
```

Denominator tidak nol: jika $b\ne0$ dan $a^2=3b^2$, berarti $a/b=\pm\sqrt3$ rasional, kontradiksi; jika $b=0$, anggota nonnol memberi $a\ne0$. Formula inverse di himpunan.

**A5.** Dalam ordered field, kuadrat setiap nonnol positif. Jika $i^2=-1$, maka $-1\gt 0$, tetapi $1=1^2\gt 0$, sehingga $-1\lt 0$. Kontradiksi trichotomy/translation order. Tidak ada order yang kompatibel dengan semua field operations kompleks.

## 5. Pembahasan B

**B1.** $\widehat r$ nonkosong karena $r-1$ termasuk, dan proper karena $r$ tidak. Jika $p\lt q\lt r$, maka $p$ termasuk. Tidak memiliki greatest element: untuk $q\lt r$, titik tengah $(q+r)/2$ lebih besar dari $q$ dan masih kurang dari $r$.

**B2.** Jika tidak comparable, ada $a\in A\setminus B$ dan $b\in B\setminus A$. Jika $a\lt b$, downward closure $B$ memaksa $a\in B$, kontradiksi. Jika $b\lt a$, downward closure $A$ memaksa $b\in A$. Kesamaan mustahil karena masing-masing eksklusi. Jadi salah satu termasuk yang lain.

**B3.** Definisikan

```math
A=\{q\in\mathbb Q:q\lt 0\ \text{atau}\ (q\ge0\text{ dan }q^2\lt 2)\}.
```

Nonempty mencakup nol; proper mengecualikan dua. Downward closure: jika $q\lt r\in A$, bila $q\lt 0$ langsung; jika keduanya nonnegative, $q^2\lt r^2\lt 2$. Tidak ada greatest element. Jika $q\lt 0$, nol lebih besar di A. Jika $q\ge0$ dan $q^2\lt 2$, pilih rasional $\delta\gt 0$ cukup kecil sehingga $2q\delta+\delta^2\lt 2-q^2$, misalnya $\delta\lt 1$ dan $\delta\lt (2-q^2)/(2q+1)$. Maka $(q+\delta)^2\lt 2$ sehingga ada anggota lebih besar.

**B4.** $S=\bigcup_{A\in\mathcal A}A$ nonempty karena keluarga nonempty dan tiap cut nonempty. Proper karena $S\subseteq B$ dan $B$ proper. Downward closure dan ketiadaan greatest element mengikuti sifat setiap cut anggota: setiap titik dalam $S$ berada dalam suatu anggota, yang bisa memberikan titik lebih besar. Jadi $S$ cut. Ia upper bound semua anggota dan subset dari setiap upper bound, sehingga supremum.

**B5.** Nonempty karena pilih anggota $A,B$. Proper: ambil $u\notin A,v\notin B$, maka seluruh $a\in A$ memenuhi $a\lt u$ dan $b\lt v$, sehingga $a+b\lt u+v$. Downward closure: jika $q\lt a+b$, tulis $q=(q-b)+b$ dengan $q-b\lt a$ dan milik $A$. Tidak ada greatest karena $a$ dapat dinaikkan dalam $A$. Untuk rational cuts, jika $a\lt r,b\lt s$, maka $a+b\lt r+s$. Sebaliknya, untuk $q\lt r+s$, ambil $a=r-(r+s-q)/2$ dan $b=s-(r+s-q)/2$. Maka $a\lt r,b\lt s$ dan $a+b=q$. Kedua inclusion membuktikan identitas.

## 6. Pembahasan C

**C1.** Reflexive: $a_n-a_n=0$ menuju nol. Symmetric: jika selisih menuju nol, negatifnya juga. Transitive: jika $a_n-b_n\to0$ dan $b_n-c_n\to0$, maka $a_n-c_n=(a_n-b_n)+(b_n-c_n)\to0$. Semua limit di sini hanya membutuhkan estimasi rasional menuju nol.

**C2.** Sequences Cauchy rasional bounded. Misalkan $|a_n|\le M$, $|b'_n|\le N$. Maka

```math
|a_nb_n-a'_nb'_n|
\le |a_n||b_n-b'_n|+|b'_n||a_n-a'_n|
\le M|b_n-b'_n|+N|a_n-a'_n|\to0.
```

Jadi multiplication independent representative.

**C3.** Bukan kelas nol berarti tidak benar bahwa $a_n\to0$. Ada $\epsilon\gt 0$ dan takhingga banyak indeks dengan $|a_n|\ge\epsilon$. Karena Cauchy, pilih ambang sehingga $|a_n-a_m|\lt \epsilon/2$ untuk kedua indeks besar. Pilih satu $m$ besar dengan $|a_m|\ge\epsilon$. Lalu setiap $n$ besar memenuhi $|a_n|\ge|a_m|-|a_n-a_m|\gt \epsilon/2$. Maka boleh membentuk reciprocal pada ekor. Selain itu

```math
|1/a_n-1/a_m|=\frac{|a_n-a_m|}{|a_na_m|}
\le\frac4{\epsilon^2}|a_n-a_m|,
```

jadi reciprocal Cauchy. Prefiks berhingga boleh diganti nilai nonnol karena tidak mengubah kelas equivalence.

**C4.** Nilai $0.4999\ldots=4/10+\sum_{n=2}^\infty9/10^n=4/10+1/10=1/2$. Nilai $0.5000\ldots=1/2$. Larangan expansion eventually sembilan memilih bentuk dengan nol berulang dalam kasus ambiguity ini.

**C5.** Misal digit $a_k\lt b_k$. Selisih contribution utama paling sedikit $10^{-k}$. Tail yang paling buruk dapat mengurangi paling banyak $\sum_{j\gt k}9\cdot10^{-j}=10^{-k}$. Equality total hanya jika digit-ke-$k$ beda tepat satu, dan seluruh tail dari angka kecil berisi sembilan sementara angka besar berisi nol. Larangan eventually sembilan menolak kasus equality. Jadi strict inequality.

## 7. Pembahasan D

**D1.** Andaikan natural numbers yang di-embed mempunyai upper bound di field lengkap $F$. Ambil supremum $s$. Karena $s-1$ bukan upper bound, ada natural $n\gt s-1$. Maka $n+1\gt s$, bertentangan bahwa $s$ upper bound. Jadi natural numbers unbounded (Archimedean).

**D2.** Untuk $a\lt b$, pilih natural $n$ dengan $n(b-a)\gt 1$. Pilih integer $m$ sehingga $na\lt m\le na+1$; keberadaan integer crossing mengikuti Archimedean dan well-ordering setelah translasi ke natural. Maka $na\lt m\lt nb$, sehingga $a\lt m/n\lt b$. Ini membuktikan density.

**D3.** Karena $\phi$ mempertahankan addition, $\phi(0)=\phi(0+0)=\phi(0)+\phi(0)$, sehingga hukum pembatalan memberi nol. $\phi(1)$ berperan identitas perkalian pada seluruh $G$ melalui surjectivity, sehingga satu. Dari $\phi(x)+\phi(-x)=0$ diperoleh preservation inverse aditif. Jika $x\ne0$, $\phi(x)\ne0$ melalui injectivity, dan $\phi(x)\phi(x^{-1})=1$, sehingga inverse multiplicative dipertahankan.

**D4.** Ordered field isomorphism $\phi:\mathbb R\to\mathbb R$ menjaga $0,1$, sehingga integers dan rationals semuanya fixed. Jika $\phi(x)\gt x$, density Q memberi $r$ rasional dengan $x\lt r\lt \phi(x)$. Karena $\phi$ increasing, $x\lt r$ implies $\phi(x)\lt \phi(r)=r$, kontradiksi. Kasus $\phi(x)\lt x$ analog. Maka identity.

**D5.** Dedekind cuts adalah himpunan rasional tertentu, Cauchy completion berupa kelas ekuivalensi barisan, dan decimal construction berupa urutan digit dengan convention. Objek set-theoretic berbeda. Suatu bijeksi yang menjaga addition, multiplication dan order menunjukkan semuanya merealisasikan struktur real yang sama. Keunikan up to isomorphism tidak menyatakan set encodings literal equal.

## 8. Pembahasan tantangan

**T1.** Modulo $t^2+t+1$ atas $\mathbb F_2$, setiap kelas memiliki representative degree kurang dari dua: $0,1,t,t+1$. Karena $t^2=t+1$, kita mendapat $t(t+1)=t^2+t=1$ dalam characteristic dua. Maka inverse nonnol: satu inverse satu, $t$ inverse $t+1$, dan sebaliknya. Axioms operasi diwarisi dari quotient polynomial dan setiap nonnol invertible; field. Characteristic dua, sebab $1+1=0$.

**T2.** Definisi $-A=\{q:\exists r\notin A,q\lt -r\}$ adalah cut: nonempty (ambil $r$ di luar A dan $q$ kecil), proper (jika $a\in A$, seluruh $r\notin A$ lebih besar dari $a$, maka $q\lt -r\lt -a$), downward closed dan tidak greatest dengan memilih titik di antara $q,-r$.

Jika $a\in A$ dan $b\in -A$, ambil $r\notin A$ dengan $b\lt -r$. Maka $a\lt r$ sehingga $a+b\lt 0$. Jadi $A+(-A)\subseteq\widehat0$.

Untuk $q\lt 0$, gunakan crossing-grid: pilih rasional $h\gt 0$ dengan $h\lt -q$. Karena $A$ nonempty dan proper, aritmetika Archimedean menyediakan integer $k$ dengan $kh\in A$ dan $(k+1)h\notin A$ (setelah melangkah dari titik kecil ke titik besar, ambil transisi pertama). Tulis $a=kh$, $r=(k+1)h$. Karena $r-a=h\lt -q$, maka $q-a\lt -r$. Jadi $b=q-a\in -A$, dan $q=a+b\in A+(-A)$. Kedua inclusion memberi identity additive.

**T3.** Misalkan classes Cauchy real $X_m$ membentuk Cauchy sequence dengan struktur jarak absolute yang sudah dibangun. Untuk tiap $m$, pilih rasional $r_m$ dengan $|X_m-\widehat{r_m}|\lt 1/m$. Ini mungkin karena embedding rasional dense: representative Cauchy dari $X_m$, suku-suku rasionalnya mendekati kelas tersebut. Maka untuk $i,j$ besar,

```math
|r_i-r_j|\le1/i+|X_i-X_j|+1/j.
```

Jadi $(r_m)$ Cauchy dalam Q (metric rasional), membentuk class $R$. Secara construction $|\widehat{r_m}-R|\to0$, dan inequality

```math
|X_m-R|\le1/m+|\widehat{r_m}-R|
```

menunjukkan $X_m\to R$. Di sini kita tidak memakai completeness real sebelum membuktikannya; setiap class dibentuk dari sequence rasional yang telah terbukti Cauchy.

**T4.** Set rasional di bawah $x$ nonempty bounded atas oleh Archimedean/density, sehingga supremum dalam $G$ ada. Untuk rasional $r$, $\phi(\iota_F(r))=\iota_G(r)$, melalui density rationals di $G$. Jika $x\lt y$, pilih rationals $r,s$ di antara dengan $x\lt r\lt s\lt y$. Maka $\phi(x)\le\iota_G(r)\lt \iota_G(s)\le\phi(y)$, sehingga strict increasing.

Untuk onto, given $z\in G$, ambil supremum $x=\sup_F\{\iota_F(q):\iota_G(q)\lt z\}$. Jika $\phi(x)\lt z$, pilih rasional embedded $q$ strict di antara keduanya dalam $G$. Karena $q\lt z$, korespondensi $q$ di $F$ tidak lebih dari $x$; monotonisitas dan preservation rasional memberi $q=\phi(q)\le\phi(x)$, kontradiksi. Jika $\phi(x)\gt z$, pilih rasional $q$ strict antara $z$ dan $\phi(x)$. Maka $q$ adalah upper bound semua rasional dalam definisi $x$, sehingga $x\le q$ di $F$. Akibatnya $\phi(x)\le\phi(q)=q$, kontradiksi. Maka $\phi(x)=z$.

Untuk addition, approximate $x,y$ dari atas dan bawah menggunakan embedded rationals dengan perbedaan sekecil yang diinginkan. Tambahkan bounds. Karena $\phi$ increasing dan menjaga rasional, baik $\phi(x+y)$ maupun $\phi(x)+\phi(y)$ berada dalam rational interval yang sama dengan panjang menuju nol. Jadi sama. Untuk multiplication $x,y\gt 0$, ambil positive rational bounds dan product; lebar interval product menuju nol karena operands dibatasi. Lalu extend tanda melalui additive inverse dan zero. Maka $\phi(xy)=\phi(x)\phi(y)$ pada semua kasus. Isomorphism ini unique: setiap map yang menjaga field operations dan order harus menjaga embedded Q, dan rational bounds mengapit setiap image dengan arbitrarily narrow interval.

## 9. Gerbang penguasaan dan sumber

Target minimal 64/80 dan 14/20 per kelompok. Jika gagal konstruksi cut, ulangi perbedaan downward closed dan greatest element. Jika gagal uniqueness, periksa bahwa Archimedean property dan density telah dibuktikan sebelum menggunakan rational approximation.

Kredit R4 Spivak, *Calculus*, edisi keempat, Ch28–30 hlm.581–606 actual. Semua rumusan dan solusi orisinal. Proof field dan real construction merupakan pengayaan matematis formal yang menjelaskan fondasi kelengkapan sebelumnya, bukan pengulangan operasi bilangan sekolah. Tidak mengasumsikan bahwa bentuk encoding tertentu satu-satunya real numbers.
