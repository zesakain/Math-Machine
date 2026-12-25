# Bab 12.1 D — Evaluasi Jordan, sistem diskret dan batas model kontinu

Di bab ini kita bergerak dari matriks yang mempunyai basis eigen menuju matriks yang tidak memilikinya. Fokusnya adalah struktur aljabar; pangkat matriks, recurrence dan solusi eksplisit terbatas dapat dipahami tanpa implementasi komputer.

## 1. Petunjuk

Empat kelompok utama, enam soal masing-masing. Tentukan field, syarat matriks, dan apakah indeks waktu diskret atau kontinu. Nilai empat poin per soal: identifikasi struktur, hipotesis, langkah dan verifikasi. Untuk persoalan yang meminta bukti, jawaban numerik saja tidak cukup.

## 2. Soal utama

### A — Generalized eigenspace dan Jordan

**A1.** Untuk $N=\begin{pmatrix}0&2&0\\0&0&1\\0&0&0\end{pmatrix}$, hitung dimensi $\ker N^k$ untuk $k=1,2,3$. Temukan satu rantai Jordan panjang tiga.

**A2.** Sebuah matriks kompleks $5\times5$ mempunyai satu nilai eigen $\lambda$. Nullity $(A-\lambda I)^k$ untuk $k=1,2,3,4$ berturut-turut $2,4,5,5$. Tentukan ukuran semua blok Jordan.

**A3.** Misalkan $J=\begin{pmatrix}3&1\\0&3\end{pmatrix}$. Hitung $J^n$ untuk $n\ge0$, termasuk $n=0$ dan $n=1$.

**A4.** Buktikan rantai $v_1,\ldots,v_k$ dengan $Nv_1=0$, $Nv_i=v_{i-1}$ dan $v_1\ne0$ bebas linear.

**A5.** Pada $N=J_2(0)\oplus[0]$, periksa bahwa tidak setiap eigenvector nol dapat menjadi bagian bawah rantai panjang dua. Berikan contoh khusus.

**A6.** Untuk $A=\begin{pmatrix}1&-2\\2&1\end{pmatrix}$, tentukan eigenvalue kompleks dan jelaskan bentuk Jordan real versus kompleks.

### B — Recurrence dan stabilitas

**B1.** Sistem $x_{k+1}=Ax_k$ dengan $A=\begin{pmatrix}1/2&1\\0&1/2\end{pmatrix}$ dan $x_0=(0,1)^T$. Hitung $x_k$ untuk $k\ge1$ dan limitnya.

**B2.** Apakah $A=\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$ menghasilkan orbit bounded untuk setiap $x_0$? Buktikan.

**B3.** Recurrence $a_{k+2}=3a_{k+1}-2a_k$, $a_0=2$, $a_1=5$. Tulis companion matrix dan rumus eksplisit $a_k$.

**B4.** Turunkan rumus Binet bagi $F_{k+2}=F_{k+1}+F_k$, $F_0=0,F_1=1$ menggunakan eigenvalue akar persamaan karakteristik.

**B5.** Untuk $x_{k+1}=\frac12x_k+3$, dengan $x_0\in\mathbb R$, tentukan titik tetap dan solusi umum. Apakah kondisi $x_0$ memengaruhi limit?

**B6.** Apakah $x_{k+1}=x_k+b$ dapat mempunyai titik tetap jika $b\ne0$? Jelaskan kaitannya dengan $I-A$.

### C — Markov, Gershgorin dan Jacobi

**C1.** Untuk matriks kolom-stokastik $P=\begin{pmatrix}3/4&1/2\\1/4&1/2\end{pmatrix}$, temukan distribusi stasioner dengan sum satu dan nilai eigen.

**C2.** Buktikan bahwa matriks kolom-stokastik nonnegatif mempunyai $\|Px\|_1\le\|x\|_1$ dan oleh sebab itu setiap nilai eigen kompleks bermodulus paling tinggi satu.

**C3.** Matriks $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ stochastik dan irreducible. Apakah setiap distribusi konvergen ke distribusi stasioner unik? Jelaskan.

**C4.** Gunakan teorema Gershgorin untuk $A=\begin{pmatrix}5&1&-1\\2&6&1\\0&1&4\end{pmatrix}$. Tulis tiga disk dan simpulkan invertibilitas.

**C5.** Untuk $A=\begin{pmatrix}4&1\\2&5\end{pmatrix}$ dan $b=(3,4)^T$, tulis iterasi Jacobi dan hitung dua iterasi dari nol. Gunakan strict row diagonal dominance untuk menyatakan konvergensi.

**C6.** Matriks real simetris $A=\begin{pmatrix}1&3/4&3/4\\3/4&1&3/4\\3/4&3/4&1\end{pmatrix}$. Tunjukkan definit positif tetapi Jacobi homogen tidak selalu konvergen. Periksa eigenvalue iteration matrix.

### D — Norma dan jembatan kontinu

**D1.** Untuk $A=\begin{pmatrix}1&2\\0&-2\end{pmatrix}$, hitung norma Frobenius dan kuadratnya. Mengapa norma Frobenius identitas ukuran $n$ tidak selalu satu?

**D2.** Buktikan $\|AB\|_F\le\|A\|_F\|B\|_F$ bagi matriks yang dapat dikalikan.

**D3.** Untuk $J=\begin{pmatrix}2&1\\0&2\end{pmatrix}$, bentuk $E(t)=e^{2t}(I+tN)$, dengan $N=J-2I$. Verifikasi $E(0)=I$ dan $E'(t)=JE(t)$.

**D4.** Untuk $J_3(0)$ standar dengan satu pada superdiagonal, tentukan $E(t)$ melalui polinomial nilpoten hingga. Tunjukkan $E(s)E(t)=E(s+t)$.

**D5.** Uji klaim $\|e^{At}\|_F\le e^{\|A\|_Ft}$ untuk $t\ge0$ menggunakan $A=0_{3\times3}$. Berikan versi batas melalui norma induksi atau koreksi Frobenius, dan jelaskan syarat pemakaian.

**D6.** Jelaskan perbedaan antara stabilitas diskret $x_{k+1}=Ax_k$ dan stabilitas kontinu $x'=Ax$ untuk matriks diagonal real. Gunakan skalar $-2$ sebagai contoh.

## 3. Tantangan opsional

**T1.** Buktikan bahwa jika $A$ mempunyai spektrum seluruhnya di dalam disk satuan terbuka, $A^k\to0$ termasuk jika terdapat Jordan block nontrivial. Buktikan pula bahwa jika $A^k\to0$, maka seluruh nilai eigen bermodulus kurang dari satu.

**T2.** Jika $P\in\mathbb R^{n\times n}$ kolom-stokastik dan semua entri paling sedikit $\epsilon\gt 0$, buktikan kontraksi pada selisih distribusi dalam norma $1$ dan eksistensi serta keunikan distribusi stasioner. Jangan menggunakan Perron–Frobenius sebagai kotak hitam.

**T3.** Buktikan strict row diagonal dominance memberi invertibilitas melalui argumen komponen maksimum, lalu terapkan pada Jacobi untuk memperoleh konvergensi.

**T4.** Misalkan $N^m=0$ dan $J=\lambda I+N$. Buktikan solusi eksplisit $E(t)=e^{\lambda t}\sum_{j=0}^{m-1}t^jN^j/j!$ mempunyai sifat grup dan menyelesaikan IVP matriks. Jelaskan batasnya terhadap teori eksponensial matriks umum.

## 4. Pembahasan A

**A1.** Untuk vektor $(x,y,z)^T$, $Nv=(2y,z,0)^T$, sehingga kernel adalah $\operatorname{span}\{e_1\}$ berdimensi satu. $N^2v=(2z,0,0)^T$, kernel berdimensi dua, dan $N^3=0$ berdimensi kernel tiga. Pilih $v_3=e_3$, $v_2=Ne_3=e_2$, $v_1=N^2e_3=2e_1$. Ketiganya bebas dan memenuhi definisi rantai.

**A2.** Selisih nullity berturut-turut ialah $2,2,1,0$. Jumlah blok panjang paling sedikit satu = dua; paling sedikit dua = dua; paling sedikit tiga = satu; paling sedikit empat = nol. Jadi ukuran blok adalah tiga dan dua, total lima.

**A3.** $J=3I+N$ dengan $N^2=0$. Untuk $n\ge1$, binomial matriks memberi

```math
J^n=\begin{pmatrix}3^n&n3^{n-1}\\0&3^n\end{pmatrix}.
```

Pada $n=0$ definisi $J^0=I$; rumus juga memberi entri luar diagonal nol karena faktor $n$. Pada $n=1$, kembali $J$.

**A4.** Andaikan terdapat kombinasi nol $\sum_{i=1}^k c_i v_i=0$ dengan setidaknya satu koefisien nonnol. Ambil indeks terbesar $j$ dengan $c_j\ne0$. Terapkan $N^{j-1}$. Semua suku berindeks kurang dari $j$ lenyap; tersisa $c_jv_1=0$, kontradiksi. Maka rantai bebas.

**A5.** Dalam basis standar, $Ne_2=e_1$, $Ne_1=Ne_3=0$. Maka $\operatorname{im}N=\operatorname{span}\{e_1\}$. Vektor $e_3$ adalah eigenvector untuk eigenvalue nol, tetapi tidak berada dalam citra. Tidak ada $v$ dengan $Nv=e_3$, sehingga ia tidak dapat menjadi bagian bawah rantai panjang dua. Ini alasan pemilihan rantai harus kompatibel dengan filtration kernel/citra.

**A6.** Polinomial karakteristik $(1-\lambda)^2+4$, maka nilai eigen $1\pm2i$. Keduanya berlainan, sehingga $A$ diagonalizable di $\mathbb C$. Di $\mathbb R$, tidak ada eigenvector real nonnol; matriks tersebut merupakan blok real yang mewakili pasangan kompleks, bukan matriks diagonal eigen real.

## 5. Pembahasan B

**B1.** Binomial pada Jordan memberi

```math
A^k=\begin{pmatrix}
2^{-k}&k2^{1-k}\\0&2^{-k}
\end{pmatrix},
\qquad x_k=(k2^{1-k},2^{-k})^T.
```

Kedua komponen menuju nol karena eksponensial menyusut lebih cepat daripada faktor polinomial $k$ tumbuh.

**B2.** Untuk $k\ge1$,

```math
A^k=(-1)^kI+k(-1)^{k-1}N,\qquad N=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
```

Ambil $x_0=e_2$. Komponen pertama bermodulus $k$, sehingga orbit tidak bounded. Nilai eigen berada pada lingkaran satuan tetapi blok nontrivial menyebabkan pertumbuhan.

**B3.** Ambil state $x_k=(a_k,a_{k+1})^T$. Matriksnya

```math
C=\begin{pmatrix}0&1\\-2&3\end{pmatrix}.
```

Akar karakteristik adalah satu dan dua. Bentuk $a_k=c+d2^k$. Dari $c+d=2$ dan $c+2d=5$, diperoleh $d=3,c=-1$. Jadi $a_k=3\cdot2^k-1$. Memenuhi recurrence dan kedua nilai awal.

**B4.** Akar $r^2-r-1=0$ adalah $\phi=(1+\sqrt5)/2$ serta $\psi=(1-\sqrt5)/2$. Karena keduanya berbeda, solusi berbentuk $F_k=c\phi^k+d\psi^k$. Nilai awal $c+d=0$ dan $c(\phi-\psi)=1$. Maka

```math
F_k=\frac{\phi^k-\psi^k}{\sqrt5}.
```

Setiap suku eksponensial memenuhi recurrence, sehingga solusi ini tepat melalui keunikan recurrence dua langkah.

**B5.** Titik tetap $x_*=\frac12x_*+3$, sehingga $x_*=6$. Selisih $y_k=x_k-6$ memenuhi $y_{k+1}=\frac12y_k$. Jadi

```math
x_k=6+2^{-k}(x_0-6).
```

Limitnya enam bagi setiap $x_0$.

**B6.** Titik tetap menuntut $x=x+b$, yakni $b=0$; tidak ada jika $b\ne0$. Di sini $A=I$, $I-A=0$, sehingga persamaan $(I-A)x=b$ tidak konsisten untuk $b\ne0$. Jika $b=0$, semua titik tetap.

## 6. Pembahasan C

**C1.** Persamaan $Pp=p$ memberi $p_1/4=p_2/2$, sehingga $p_1=2p_2$. Dengan jumlah satu, $p=(2/3,1/3)^T$. Salah satu nilai eigen adalah satu dari sifat stokastik; trace $5/4$, maka nilai eigen kedua $1/4$. Keduanya berbeda dan matriks positif, sehingga iterasi untuk distribusi menuju $p$.

**C2.** Untuk $x$ real atau kompleks,

```math
\|Px\|_1=\sum_i\left|\sum_jp_{ij}x_j\right|
\le\sum_j|x_j|\sum_i p_{ij}
=\|x\|_1.
```

Jika $Px=\lambda x$, $x\ne0$, ini memberi $|\lambda|\|x\|_1\le\|x\|_1$. Karena norma positif, $|\lambda|\le1$.

**C3.** Distribusi stasioner unik adalah $(1/2,1/2)^T$. Namun dari $(1,0)^T$ distribusi bergantian dengan $(0,1)^T$, sehingga tidak konvergen. Eigenvalue $-1$ mencerminkan periodisitas. Positivitas ketat tidak berlaku bagi matriks ini; irreducibility saja tidak cukup.

**C4.** Disk baris berpusat $5$ dengan radius $2$, $6$ dengan radius $3$, dan $4$ dengan radius $1$. Tidak ada disk yang memuat nol. Semua nilai eigen berada dalam gabungannya; oleh sebab itu tidak ada eigenvalue nol dan $A$ invertibel. Tidak berarti eigenvalue harus real, karena $A$ tidak simetris.

**C5.** Iterasi Jacobi adalah

```math
x_1^{(k+1)}=\frac{3-x_2^{(k)}}4,\qquad
x_2^{(k+1)}=\frac{4-2x_1^{(k)}}5.
```

Dari nol, $x^{(1)}=(3/4,4/5)^T$, lalu $x^{(2)}=(11/20,1/2)^T$. Karena rasio jumlah absolut off-diagonal terhadap diagonal masing-masing $1/4,2/5$, norma infinity iteration matrix paling tinggi $2/5\lt 1$. Iterasi konvergen dari setiap nilai awal.

**C6.** Tulis $A=\frac14I+\frac34\mathbf1\mathbf1^T$. Vektor $\mathbf1=(1,1,1)^T$ bernilai eigen $1/4+9/4=5/2$; setiap vektor ortogonal terhadap $\mathbf1$ bernilai $1/4$. Jadi SPD. Iteration matrix Jacobi homogen adalah $B=I-A$, karena diagonal $A=I$. Nilai eigen $B$ adalah $-3/2$ pada $\mathbf1$ dan $3/4$ pada komplemen. Maka dari $\mathbf1$ iterasi tumbuh, dan SPD saja tidak menjamin konvergensi Jacobi.

## 7. Pembahasan D

**D1.** Norma Frobenius ialah akar jumlah kuadrat entri.

```math
\|A\|_F^2=1+4+0+4=9,\qquad \|A\|_F=3.
```

Identitas $I_n$ memiliki $n$ entri satu, sehingga norma Frobenius $\sqrt n$, tidak sama satu untuk $n\gt 1$. Norma operator Euclidean dari identitas berbeda dan selalu satu.

**D2.** Gunakan Cauchy–Schwarz pada tiap entri hasil kali:

```math
|(AB)_{ij}|^2
\le\left(\sum_k|a_{ik}|^2\right)
\left(\sum_k|b_{kj}|^2\right).
```

Jumlahkan atas $i,j$. Kedua faktor dapat dipisah, sehingga $\|AB\|_F^2\le\|A\|_F^2\|B\|_F^2$. Ambil akar nonnegatif.

**D3.** $N^2=0$. Jelas $E(0)=I$. Turunan

```math
E'(t)=e^{2t}\big(2I+2tN+N\big).
```

Di sisi lain $JE(t)=e^{2t}(2I+N)(I+tN)$, yang memberi ekspresi sama karena $N^2=0$.

**D4.** Untuk $N=J_3(0)$, $N^3=0$, maka

```math
E(t)=I+tN+\frac{t^2}{2}N^2
=\begin{pmatrix}1&t&t^2/2\\0&1&t\\0&0&1\end{pmatrix}.
```

Kalikan $E(s)E(t)$. Koefisien $N$ adalah $s+t$. Koefisien $N^2$ adalah $s^2/2+st+t^2/2=(s+t)^2/2$. Pangkat lebih tinggi nol. Maka hasil $E(s+t)$.

**D5.** Untuk $A=0$, $e^{At}=I_3$. Norma kiri $\sqrt3$ dan kanan $e^0=1$. Klaim salah. Untuk norma induksi, $\|I\|=1$ dan submultiplikatif; ekspansi seri matriks yang telah dibuktikan konvergen akan memberi $\|e^{At}\|\le e^{|t|\|A\|}$. Untuk norma Frobenius, suku konstan berukuran $\sqrt n$, sehingga versi yang benar dari pembatasan seri ialah

```math
\|e^{At}\|_F\le\sqrt n+e^{|t|\|A\|_F}-1.
```

Kita menggunakan teori seri umum kelak dalam Calc II; pada blok nilpoten bentuk hingga dapat diverifikasi langsung. Jangan menganggap ketaksamaan salah sebagai dasar bukti.

**D6.** Untuk diagonal real, diskret mempunyai komponen $x_k=\lambda^kx_0$, menyusut jika $|\lambda|\lt 1$. Kontinu mempunyai komponen $x(t)=e^{\lambda t}x_0$ untuk $t\to+\infty$, menyusut jika $\lambda\lt 0$. Pada $\lambda=-2$, diskret berganti tanda dan tumbuh bermodulus $2^k$; kontinu menyusut seperti $e^{-2t}$. Kriteria stabilitas bergantung pada model waktu.

## 8. Pembahasan tantangan

**T1.** Gunakan Jordan di $\mathbb C$. Pada blok $J=\lambda I+N$ dengan $N^m=0$ dan $\lambda\ne0$, setiap entri $J^k$ adalah kombinasi hingga suku $\binom{k}{j}\lambda^{k-j}$ dengan $0\le j\lt m$. Untuk $|\lambda|\lt 1$, suku tersebut menuju nol: faktor polinomial dalam $k$ dikalahkan oleh penyusutan eksponensial. Jika $\lambda=0$, pangkat blok nol setelah $k\ge m$. Jadi semua blok menuju nol, dan konjugasi tetap oleh matriks basis juga menuju nol. Sebaliknya, jika $A^k\to0$ dan $Av=\lambda v$ dengan $v\ne0$, $A^kv=\lambda^kv\to0$. Ini hanya terjadi jika $|\lambda|\lt 1$.

**T2.** Tulis $P=\epsilon\mathbf1\mathbf1^T+R$, di mana $R$ nonnegatif dan jumlah setiap kolom $1-n\epsilon$. Untuk selisih distribusi $z$ berlaku $\mathbf1^Tz=0$, sehingga $Pz=Rz$. Akibatnya

```math
\|Pz\|_1\le(1-n\epsilon)\|z\|_1.
```

Besaran $\gamma=1-n\epsilon$ berada dalam $[0,1)$. Jika $p_{k+1}=Pp_k$ dan $p_0$ distribusi, semua $p_k$ tetap distribusi. Selisih berurutan mengecil paling tinggi $\gamma^k\|p_1-p_0\|_1$. Jumlah geometri menjamin urutan Cauchy, sehingga konvergen pada $\mathbb R^n$ ke distribusi $p_*$. Kontinuitas perkalian matriks memberi $Pp_*=p_*$. Jika ada dua titik tetap, selisihnya harus memenuhi $\|z\|_1\le\gamma\|z\|_1$, yang memaksa nol. Ini bukti konvergensi khusus positif ketat, bukan seluruh teorema Perron–Frobenius umum.

**T3.** Andaikan $Ax=0$, $x\ne0$. Pilih $i$ dengan $|x_i|=\max_j|x_j|\gt 0$. Dari baris $i$,

```math
|a_{ii}||x_i|
=\left|\sum_{j\ne i}a_{ij}x_j\right|
\le \left(\sum_{j\ne i}|a_{ij}|\right)|x_i|.
```

Ini bertentangan dengan strict row diagonal dominance. Jadi kernel nol dan matriks persegi invertibel. Untuk Jacobi, tulis $A=D+(L+U)$, dengan $D$ diagonal dan $L+U$ bagian luar diagonal tanpa konvensi tanda tambahan. Iterasi matrix $B=-D^{-1}(L+U)$. Jumlah absolut tiap baris $B$ kurang dari satu, maka $\|B\|_\infty\lt 1$. Jika $x_*$ solusi unik, error $e^{(k)}=B^ke^{(0)}$ menuju nol. Ini memberi konvergensi tiap tebakan awal.

**T4.** Karena $N^m=0$, definisikan polinomial $F(t)=\sum_{j=0}^{m-1}t^jN^j/j!$. Perkalian $F(s)F(t)$ menghasilkan koefisien $N^r$ untuk $0\le r\lt m$ sebesar

```math
\sum_{j=0}^r\frac{s^jt^{r-j}}{j!(r-j)!}=\frac{(s+t)^r}{r!}.
```

Pangkat lebih tinggi lenyap. Maka $F(s)F(t)=F(s+t)$ dan, dengan eksponensial skalar, $E(s)E(t)=E(s+t)$. Turunan $F'(t)=NF(t)$; suku terakhir pada kanan mengandung $N^m=0$. Jadi $E'(t)=(\lambda I+N)E(t)$, $E(0)=I$. Untuk IVP $x'=Jx$ dan $x(0)=x_0$, $x(t)=E(t)x_0$ memenuhi persamaan. Keunikannya juga dapat dibuktikan tanpa teori umum: jika $y$ solusi lain, turunan $E(-t)y(t)$ nol karena $J$ commute dengan $E$, sehingga konstan $x_0$. Teori eksponensial sebagai seri takhingga umum, solusi nonhomogen, dan sistem koefisien berubah perlu persiapan lebih lanjut pada Calc II.

## 9. Gerbang penguasaan dan sumber

Target minimal 77 dari 96 poin dan 17 dari 24 per kelompok. Sebelum melanjutkan, Anda harus memahami perbedaan generalized eigenspace dan generalized symmetric eigenproblem, batas semisimple pada lingkaran satuan, dan perbedaan waktu diskret/kontinu.

Kredit sumber: R5b Philip Korman, manuskrip lengkap resmi 20 Agustus 2023, Ch6 hlm.192–253, khususnya §6.3 hlm.207–213, §6.4 hlm.214–228, §6.6 hlm.244–253; CI06 untuk eksponensial skalar dan aturan turunan. Semua latihan dan pembahasan orisinal. Koreksi bukti pemilihan rantai, hipotesis Jacobi/Perron–Frobenius dan batas norma Frobenius dicatat eksplisit. Cakupan kontinu umum tetap dipetakan ke Calculus II.
