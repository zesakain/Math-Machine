# Bab 14.1 C — Evaluasi irasionalitas, transendensi dan validitas heuristik

Kalkulus tidak hanya menghasilkan nilai integral atau pendekatan numerik. Dengan integrasi, estimasi, dan struktur bilangan, kita dapat membuktikan beberapa sifat aritmetika. Evaluasi ini juga membedakan sebuah argumentasi yang sah dari heuristik yang sangat meyakinkan tetapi belum menjadi bukti.

## 1. Petunjuk

Empat kelompok utama dengan lima soal masing-masing. Banyak soal meminta Anda menjelaskan bagian dari suatu proof, bukan mengulang seluruh proof panjang dari ingatan. Nyatakan alasan bahwa bilangan tertentu integer, nonnol, atau dibatasi ketat. Jangan menyimpulkan sebuah bilangan transendental hanya karena ia memiliki expansion desimal tak berulang.

## 2. Soal utama

### A — Irasionalitas dan polinomial bantu

**A1.** Bedakan bilangan rasional, algebraic irrational, dan transcendental. Berikan satu contoh yang diketahui untuk tiap kelas.

**A2.** Buktikan $\lim_{n\to\infty}c^n/n!=0$ untuk setiap $c\gt 0$ melalui rasio dan geometric comparison.

**A3.** Untuk integer $n\ge1$, definisikan $f_n(x)=x^n(1-x)^n/n!$. Buktikan semua derivative $f_n^{(k)}(0)$ adalah integer.

**A4.** Buktikan $f_n^{(k)}(1)$ integer dengan memakai simetri $f_n(x)=f_n(1-x)$.

**A5.** Dalam proof irasionalitas $\pi^2$ yang telah dipelajari, mengapa asumsi $\pi^2=a/b$ dan definisi polinomial $G$ menghasilkan nilai integer pada kedua batas? Mengapa memperoleh integer yang terletak strict antara nol dan satu merupakan kontradiksi?

### B — Bilangan e dan transendensi

**B1.** Gunakan expansion $e=\sum_{k=0}^\infty1/k!$ untuk membuktikan irasionalitas $e$.

**B2.** Jika $e$ algebraic, jelaskan mengapa boleh memilih persamaan $\sum_{k=0}^n a_ke^k=0$ dengan koefisien integer dan $a_0\ne0$.

**B3.** Dalam proof Hermite–Hilbert, definisikan $P_p(x)=x^{p-1}\prod_{j=1}^n(x-j)^p/(p-1)!$ untuk prime $p\gt n$. Gunakan Gamma factorial untuk menunjukkan $M=\int_0^\infty P_p(x)e^{-x}dx$ integer dan tidak divisible oleh $p$.

**B4.** Untuk $1\le k\le n$, definisikan $M_k=e^k\int_k^\infty P_p(x)e^{-x}dx$. Tunjukkan $M_k$ integer divisible oleh $p$.

**B5.** Jelaskan mengapa memilih prime $p$ juga lebih besar dari $|a_0|$ dan cukup besar membuat $a_0M+\sum a_kM_k$ integer nonnol, sementara error term menuju nol.

### C — Countability, Liouville, discontinuity

**C1.** Buktikan himpunan polinomial nonnol berkoefisien integer countable, dan deduksi bahwa bilangan algebraic real countable.

**C2.** Berikan proof diagonal bahwa bilangan real dalam $(0,1)$ tidak countable, dengan pilihan digit yang menghindari ambiguity desimal.

**C3.** Jelaskan mengapa dari C1 dan C2 terdapat uncountably many transcendental numbers, tanpa memerlukan contoh eksplisit.

**C4.** Jika $\alpha$ akar irrational dari polinomial integer $P$ berdegree $d$ dan $P(p/q)\ne0$, buktikan lower bound local $|\alpha-p/q|\ge c/q^d$ untuk $\alpha$ real dan $p/q$ dekat $\alpha$.

**C5.** Gunakan lower bound C4 untuk membuktikan bahwa $L=\sum_{n=1}^\infty10^{-n!}$ transcendental. Jelaskan mengapa truncated rationals berbeda dari $L$.

### D — Asymptotic dan epistemologi

**D1.** Buktikan fungsi monoton real pada interval mempunyai paling banyak countably many discontinuities (dengan memperlakukan endpoints terpisah).

**D2.** Nyatakan perbedaan $\lim f(x)/g(x)=1$ dan $\lim(f(x)-g(x))=0$. Beri contoh yang memenuhi pertama tetapi tidak kedua.

**D3.** Buktikan dengan counterexample bahwa $f(x)\sim g(x)$ saat $x\to\infty$ tidak menjamin $f'(x)\sim g'(x)$.

**D4.** Buktikan formula Legendre $v_p(n!)=\sum_{j\ge1}\lfloor n/p^j\rfloor$. Mengapa jumlahnya sebenarnya finite?

**D5.** R7 menyajikan motivasi heuristik prime number theorem $\pi(x)\sim x/\ln x$. Sebutkan dua langkah yang memerlukan pembuktian tambahan sebelum dapat dianggap theorem: asumsi density halus dan operasi diferensiasi asymptotic. Apa peran heuristic dalam matematika?

## 3. Tantangan opsional

**T1.** Lengkapi proof irasionalitas $\pi^2$ dengan $f_n$ dari A3. Jika $\pi^2=a/b$, definisikan $G=b^n\sum_{k=0}^n(-1)^k\pi^{2n-2k}f_n^{(2k)}$. Tunjukkan identitas diferensial dan integral yang memberi kontradiksi.

**T2.** Buktikan error estimate untuk proof transcendence $e$ dengan $E_k=e^k\int_0^k P_p(x)e^{-x}dx$; tunjukkan $E_k\to0$ saat prime $p\to\infty$ untuk fixed $n,k$. Satukan dengan B3–B5.

**T3.** Buktikan jika suatu bilangan irrational real $\alpha$ memenuhi polynomial integer nonnol, maka ia memiliki batas Liouville yang berlaku bagi semua rasional $p/q$ yang cukup dekat, termasuk penjelasan bagaimana memilih polynomial minimal agar $P(p/q)\ne0$.

**T4.** Misalkan $f,g$ nonnegatif eventual dan $f(x)\sim g(x)$, serta $\int_a^\infty g(x)\,dx$ diverge ke $+\infty$. Buktikan bahwa $\int_a^x f/\int_a^x g\to1$. Nyatakan hipotesis local integrability dan bedakan dari klaim tentang derivatives.

## 4. Pembahasan A

**A1.** Rasional adalah $p/q$ dengan $p,q$ integer, $q\ne0$; contoh $3/7$. Algebraic berarti akar dari polynomial integer nonnol; $\sqrt2$ irrational tetapi memenuhi $x^2-2=0$. Transcendental berarti tidak algebraic; $e$ merupakan contoh yang dibuktikan pada bab ini. Semua rasional algebraic degree satu, tetapi tidak semua algebraic rasional.

**A2.** Rasio suku berurutan $c/(n+1)\to0$. Pilih $N$ sehingga rasio $\le1/2$ untuk $n\ge N$. Maka $0\le c^n/n!\le C(1/2)^{n-N}\to0$.

**A3.** Ekspansi binomial memberi $f_n(x)=\sum_{j=0}^n(-1)^j\binom nj x^{n+j}/n!$. Derivative orde $k$ pada nol nilainya nol kecuali jika $k=n+j$. Dalam kasus itu nilainya $(-1)^j\binom nj (n+j)!/n!$, integer karena ratio factorial integer.

**A4.** Dari simetri, diferensiasi $k$ kali memberi $f_n^{(k)}(x)=(-1)^k f_n^{(k)}(1-x)$. Pada $x=1$, nilai adalah tanda kali nilai pada nol, sehingga integer.

**A5.** Karena $b^n\pi^{2(n-k)}=a^{n-k}b^k$ integer, dan derivatives $f_n^{(2k)}$ pada kedua endpoint integer, penjumlahan $G$ di kedua batas integer. Identitas integral memberikan integer yang strict positif tetapi kurang dari satu untuk $n$ besar oleh A2. Tidak ada integer dalam interval $(0,1)$; jadi asumsi semula salah.

## 5. Pembahasan B

**B1.** Andaikan $e=p/q$ dengan $p,q$ integer dan $q\gt 0$. Pilih $n\ge q$ sehingga $n!e$ integer. Sum $\sum_{k=0}^n n!/k!$ juga integer. Jadi tail $n!\sum_{k=n+1}^\infty1/k!$ harus integer. Tetapi tail positif dan

```math
n!\sum_{k=n+1}^\infty \frac1{k!}
\le\sum_{j=1}^\infty\frac1{(n+1)^j}
=\frac1n.
```

Pilih $n\ge2$; nilai kurang dari satu. Kontradiksi.

**B2.** Karena algebraic, ada polynomial integer nonnol $P$ dengan $P(e)=0$. Jika constant coefficient nol, bagi polynomial dengan $x^r$ sebanyak faktor $x$ yang muncul. Karena $e\ne0$, polynomial hasil masih memiliki $e$ sebagai akar dan constant coefficient nonnol.

**B3.** Tulis $\prod_{j=1}^n(x-j)^p=\sum_{\ell=0}^{np}c_\ell x^\ell$, $c_\ell$ integer, $c_0=(-1)^{np}(n!)^p$. Dari Gamma factorial,

```math
M=\sum_{\ell=0}^{np}c_\ell\frac{(p-1+\ell)!}{(p-1)!}.
```

Semua suku integer. Untuk $\ell\ge1$, ratio factorial mengandung faktor $p$, sehingga divisible oleh $p$. Suku $\ell=0$ sama dengan $c_0$, yang bukan divisible oleh $p$ karena prime $p\gt n$. Maka $M$ integer dan $M\not\equiv0\pmod p$.

**B4.** Substitusi $u=x-k$:

```math
M_k=\int_0^\infty P_p(u+k)e^{-u}du.
```

Polynomial pembilang $P_p(u+k)$ mengandung faktor $u^p$ dari $j=k$; semua koefisien pembilang integer. Oleh sebab itu semua kontribusi setelah integrasi memiliki factor $\ell!/(p-1)!$ dengan $\ell\ge p$, yang integer divisible oleh $p$. Jadi $M_k\equiv0\pmod p$.

**B5.** Jika $p\gt |a_0|$ dan $a_0\ne0$, maka $a_0$ tidak divisible oleh $p$. Dari B3 dan B4, $a_0M+\sum_{k=1}^n a_kM_k\equiv a_0M\not\equiv0\pmod p$. Jadi integer nonnol. Di sisi lain, $e^kM=M_k+E_k$ dengan $E_k=e^k\int_0^kP_pe^{-x}dx$. Pada fixed compact interval, polynomial numerator dibatasi oleh suatu konstanta pangkat $p$ dan dibagi $(p-1)!$. A2 memberi $E_k\to0$. Maka total error $\sum a_kE_k$ menuju nol. Persamaan asumsi mengatakan integer nonnol ditambah error kecil sama nol, mustahil.

## 6. Pembahasan C

**C1.** Untuk setiap degree $d$, daftar koefisien adalah subset dari $\mathbb Z^{d+1}$ yang countable melalui pengurutan jumlah absolute values atau produk penghitung. Union atas $d\ge0$ countable. Setiap polynomial nonnol degree $d$ mempunyai paling banyak $d$ akar real, sehingga himpunan semua akar adalah countable union of finite sets, countable.

**C2.** Andaikan semua real pada $(0,1)$ dapat didaftar $r_1,r_2,\ldots$ dengan expansion desimal yang dipilih bukan tail sembilan. Bangun angka baru $r$ dengan digit ke-$n$ lima jika digit ke-$n$ dari $r_n$ bukan lima, dan enam jika digit itu lima. Angka baru tidak memiliki ambiguity tail nol/sembilan dan berbeda dari setiap $r_n$ pada digit diagonal. Bertentangan dengan daftar lengkap. Maka interval uncountable.

**C3.** Jika bilangan transcendental real countable, union dengan bilangan algebraic yang countable akan memberi real countable, bertentangan C2. Jadi transcendental set uncountable. Argumen existence ini tidak memberi nilai spesifik salah satu bilangannya.

**C4.** Karena $P(p/q)\ne0$ dan koefisien integer, $q^d P(p/q)$ merupakan integer nonnol. Maka $|P(p/q)|\ge1/q^d$. Pada interval kompak di sekitar $\alpha$, magnitude derivative $P'$ dibatasi $M\gt 0$. MVT dan $P(\alpha)=0$ memberi

```math
|P(p/q)|=|P(p/q)-P(\alpha)|\le M|\alpha-p/q|.
```

Gabungkan mendapatkan $|\alpha-p/q|\ge1/(Mq^d)$. Konstanta $c=1/M$ bergantung polynomial dan interval, bukan rasional yang cukup dekat.

**C5.** Truncated sum $L_N=\sum_{n=1}^N10^{-n!}$ rasional dengan denominator $q_N=10^{N!}$ (tidak harus reduced). Sisa positif dan untuk $N\ge2$,

```math
0\lt L-L_N\le2\cdot10^{-(N+1)!}
=\frac2{q_N^{N+1}}.
```

Jika $L$ rasional $p/q$, selisih dengan $L_N$ yang berbeda sekurang-kurangnya $1/(q q_N)$, bertentangan dengan bound untuk $N$ besar. Maka irrational. Jika lebih lanjut algebraic degree $d$, C4 memberi bound $c/q_N^d$ dari minimal polynomial. Pilih $N+1\gt d$ dan cukup besar sehingga $2/q_N^{N+1}\lt c/q_N^d$, kontradiksi. Jadi transcendental.

## 7. Pembahasan D

**D1.** Fungsi monoton meningkat memiliki left/right limits di setiap titik interior, melalui supremum/infimum. Ketidak-kontinuan jump terjadi bila left dan right limits berbeda. Untuk setiap titik discontinuity pilih satu bilangan rasional di antara kedua limits. Interval jump berbeda tidak tumpang tindih karena monotonicity, sehingga pilihan rasional berbeda; injeksi ke countable set Q. Maka discontinuities interior countable. Endpoints menambah paling banyak dua titik. Untuk fungsi menurun, gunakan negatifnya. Bila interval tak terbatas, lokal melalui union countable interval kompak, dengan endpoint issues terpisah.

**D2.** $f\sim g$ berarti ratio menuju satu, bukan selisih absolut menuju nol. Contoh $f(x)=x+\sqrt x$, $g(x)=x$ untuk $x\to\infty$: $f/g=1+1/\sqrt x\to1$, tetapi $f-g=\sqrt x\to\infty$.

**D3.** Ambil $g(x)=x$, $f(x)=x+\sin(x^2)$ untuk $x\ge1$. Rasionya menuju satu karena sinus bounded. Namun $g'=1$ dan $f'=1+2x\cos(x^2)$, yang berosilasi dengan magnitude takbounded pada subsequence. Jadi derivatif tidak asymptotically equivalent. Diferensiasi sebuah hubungan asymptotic memerlukan syarat tambahan.

**D4.** Setiap faktor integer $m$ dari satu sampai $n$ menyumbangkan satu faktor $p$ untuk setiap pangkat $p^j$ yang membaginya. Banyak kelipatan $p^j$ tidak melebihi $n$ adalah $\lfloor n/p^j\rfloor$. Jumlahkan kontribusinya atas $j$ untuk memperoleh valuation total. Untuk $p^j\gt n$, floor nol; karena itu hanya finitely many nonzero terms.

**D5.** Prime density halus bukan data eksak: prima adalah himpunan diskret dan asumsi distribusi lokal memerlukan proof. Mengganti jumlah berbobot dengan integral memerlukan estimasi galat yang benar. Bahkan jika hubungan asymptotic sudah diperoleh, mendiferensiasikannya tidak sah secara umum, seperti D3. Heuristic memberi arah, tebakan formula dan cara menyusun proof; ia tidak membuktikan PNT. Teorema bilangan prima dinyatakan sebagai theorem yang memang diketahui, tetapi argumen heuristik sumber tidak diperlakukan sebagai pembuktian.

## 8. Pembahasan tantangan

**T1.** Karena $f_n$ berdegree $2n$, $f_n^{(2n+2)}=0$. Saat menghitung $G''+\pi^2G$, semua suku turunan genap tingkat positif saling membatalkan, menyisakan

```math
G''+\pi^2G=b^n\pi^{2n+2}f_n=\pi^2a^nf_n.
```

Definisikan $H=G'\sin(\pi x)-\pi G\cos(\pi x)$. Aturan product memberi

```math
H'=(G''+\pi^2G)\sin(\pi x)=\pi^2a^nf_n(x)\sin(\pi x).
```

Integralkan nol ke satu dan gunakan $\sin0=\sin\pi=0$, $\cos0=1,\cos\pi=-1$. Maka

```math
\pi\int_0^1a^nf_n(x)\sin(\pi x)dx=G(0)+G(1).
```

Ruas kanan integer dari A5. Pada interior, $f_n$ dan $\sin(\pi x)$ positif. Karena $0\lt f_n(x)\lt 1/n!$, ruas kiri strict antara nol dan $\pi a^n/n!$. Untuk $n$ cukup besar, upper bound kurang dari satu oleh A2. Kontradiksi. Ini membuktikan $\pi^2$ irrational dan oleh sebab itu $\pi$ irrational.

**T2.** Untuk fixed $n,k$, pada interval $[0,k]$ terdapat $C\gt 0$ yang membatasi $|x|$ dan semua $|x-j|$ ($1\le j\le n$), dengan $C\ge1$. Maka

```math
|P_p(x)|\le \frac{C^{(n+1)p}}{(p-1)!}.
```

Jadi $|E_k|\le e^k k C^{(n+1)p}/(p-1)!\to0$ melalui ratio factorial, bahkan hanya sepanjang prime. Asumsi polynomial equation setelah dikalikan $M$ memberi

```math
0=a_0M+\sum_{k=1}^na_kM_k+\sum_{k=1}^na_kE_k.
```

Pilih prime $p$ lebih besar dari $n,|a_0|$ dan cukup besar untuk menjamin absolute total error kurang dari satu. Ada arbitrarily large primes. Dari B3–B5, bagian integer nonnol, sehingga tidak bisa dibatalkan oleh bilangan dengan absolute value kurang dari satu. Maka $e$ tidak algebraic.

**T3.** Pilih polynomial integer nonnol degree paling kecil yang memiliki akar $\alpha$; karena $\alpha$ irrational, degree $d\ge2$. Jika sebuah rasional $r$ merupakan akar polynomial ini, faktor $x-r$ membaginya di $\mathbb Q[x]$. Quotient memiliki $\alpha$ sebagai akar karena $\alpha\ne r$; setelah melipatgandakan denominator koefisien, diperoleh polynomial integer dengan degree lebih kecil, kontradiksi. Maka $P(p/q)\ne0$ bagi setiap rasional. Terapkan MVT seperti C4 pada interval radius satu sekitar $\alpha$; maksimum derivative finite dan dapat dipilih positif. Dengan demikian satu konstanta $c\gt 0$ berlaku untuk setiap rasional dalam interval tersebut.

**T4.** Untuk $\epsilon\gt 0$, karena $f/g\to1$ dan $g$ nonnegatif serta positif eventual pada tempat ratio didefinisikan, pilih $X$ sehingga

```math
(1-\epsilon)g(t)\le f(t)\le(1+\epsilon)g(t)
\quad(t\ge X).
```

Integrasikan dari $X$ ke $x$. Integral dari $a$ ke $X$ bagi $f,g$ adalah bilangan tetap karena local integrability. Bagi seluruh ketaksamaan oleh $\int_a^xg$ yang menuju infinity; kontribusi fixed prefix menuju nol. Limit inferior ratio paling sedikit $1-\epsilon$ dan limit superior paling tinggi $1+\epsilon$. Biarkan $\epsilon\to0$, hasil satu. Ini teorema untuk **integrasi** asymptotic dengan positivity/divergence, bukan lisensi untuk mendiferensiasikan equivalence.

## 9. Gerbang penguasaan dan sumber

Target 64/80 poin dan minimal 14/20 pada tiap kelompok. Tantangan T1–T2 merupakan proof substansial; Anda dapat meluangkan beberapa sesi untuk menulis ulang setiap langkah. Tidak perlu menghafal polynomial bantu tanpa mengerti alasan integer, nonzero dan bound factorial.

Kredit R4 Spivak Ch16 hlm.324–329 dan Ch21 hlm.442–451, R7 Courant–Robbins VIII Supplement §4 hlm.482–486. Semua latihan, angka dan rumusan pembahasan orisinal berdasarkan struktur pembuktian yang telah dipelajari. Status aritmetika yang tidak dibuktikan atau masalah histori tidak diklaim selesai dari heuristik. Tujuan latihan adalah kemampuan memisahkan bukti, conjecture, dan perkiraan numerik.
