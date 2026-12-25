# Bab 23.1 C — Sistem Hamiltonian dan struktur simplektik

Sistem diferensial dapat memiliki struktur yang lebih kuat daripada sekadar linearitas. Dalam sistem Hamiltonian, gradien sebuah fungsi energi digabung dengan matriks skew-symmetric tertentu. Pada kasus otonom, energi dipertahankan. Untuk sistem linear, struktur lain dapat dibuktikan secara langsung: aliran mempertahankan bentuk bilinear simplektik.

## CII23.09 — Dari energi mekanik ke persamaan Hamilton

### 1. Koordinat posisi dan momentum

Pada satu derajat kebebasan, gunakan posisi $q$ dan momentum $p=mq'$. Jika massa $m\gt 0$ konstan dan gaya berasal dari potensial $V(q)$, hukum Newton menjadi $mq''=-V'(q)$. Dengan demikian

```math
q'=p/m,\qquad p'=-V'(q).
```

Definisikan Hamiltonian

```math
H(q,p)=\frac{p^2}{2m}+V(q).
```

Turunan parsial terhadap momentum dan posisi memberikan

```math
q'=\frac{\partial H}{\partial p},\qquad
p'=-\frac{\partial H}{\partial q}.
```

Persamaan ini dinamai William Rowan Hamilton. Dalam model mekanik sederhana, fungsi $H$ adalah jumlah energi kinetik dan potensial. Untuk sistem Hamilton yang lebih umum, $H$ adalah fungsi penghasil dinamika pada koordinat kanonis; ia tidak selalu identik dengan energi mekanik sederhana.

### 2. Banyak derajat kebebasan dan konvensi tanda

Untuk $n$ posisi, ambil vektor $x=(q_1,\ldots,q_n,p_1,\ldots,p_n)^T$. Definisikan

```math
J=\begin{pmatrix}0&I_n\\-I_n&0\end{pmatrix}.
```

Matriks ini memenuhi $J^T=-J$, $J^2=-I_{2n}$ dan $J^{-1}=-J$. Permutasi koordinat ke urutan pasangan $(q_1,p_1,\ldots,q_n,p_n)$ mengubah $J$ menjadi $n$ blok $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ diagonal. Setiap blok berdeterminan satu; perubahan urutan merupakan keserupaan, sehingga $\det J=1$. Persamaan Hamilton dapat ditulis

```math
x'=J\nabla H(x).
```

Untuk $n$ partikel atau koordinat dengan massa masing-masing $m_i\gt 0$ dan potensial yang dapat saling bergantung, tulis

```math
H(t,q,p)=\sum_{i=1}^n\frac{p_i^2}{2m_i}+U(t,q_1,\ldots,q_n).
```

Persamaan kanonis memberi $q_i'=p_i/m_i$ dan $p_i'=-\partial U/\partial q_i$. Karena $U$ dapat memuat semua koordinat, gaya dapat saling terkopel; tidak semua sistem dapat dipisah menjadi osilator independen.

Gradien memiliki komponen turunan terhadap semua koordinat. Konvensi urutan posisi kemudian momentum penting: jika urutan atau tanda $J$ diubah, rumus yang bersesuaian harus diubah konsisten.

Jika $H$ terdiferensialkan kontinu secara eksplisit terhadap waktu dan keadaan, sementara $x(t)$ menyelesaikan sistem, aturan rantai memberi

```math
\frac{d}{dt}H(t,x(t))
=H_t+(\nabla H)^T J\nabla H.
```

Untuk sembarang vektor real $v$, skalar $v^TJv$ sama dengan transposenya $v^TJ^Tv=-v^TJv$, sehingga nol. Akibatnya

```math
\frac{dH}{dt}=H_t.
```

Jika Hamiltonian tidak tergantung waktu, $H_t=0$ dan energi dipertahankan sepanjang lintasan. Kata **otonom** berasal dari Yunani *autos* (sendiri) dan *nomos* (aturan); sistem otonom tidak secara eksplisit bergantung pada waktu. Jika Hamiltonian bergantung waktu, energi belum tentu konstan, bahkan bila persamaan tetap kanonis.

### 3. Contoh osilator dan energi

Ambil $H(q,p)=p^2/(2m)+kq^2/2$, dengan $m,k\gt 0$. Persamaan Hamilton

```math
q'=p/m,\qquad p'=-kq
```

memberi $q''+(k/m)q=0$. Definisikan $\omega=\sqrt{k/m}$. Untuk data awal $q(0)=q_0,p(0)=p_0$,

```math
q(t)=q_0\cos\omega t+\frac{p_0}{m\omega}\sin\omega t,
```

```math
p(t)=-m\omega q_0\sin\omega t+p_0\cos\omega t.
```

Lintasan dalam bidang $(q,p)$ memenuhi elips energi $p^2/(2m)+kq^2/2=E$. Untuk energi positif, elips tersebut kompak; posisi dan momentum tetap terbatas. Ini merupakan kesimpulan dari positif definitnya energi, bukan dari istilah Hamiltonian saja.

Jika potensial $V(q)=-kq^2/2$, persamaan menjadi $q''-(k/m)q=0$ dengan solusi eksponensial tumbuh dan meluruh. Energi masih konstan, tetapi level energi tidak memberi bound Euclidean. Jadi konservasi energi tidak otomatis berarti semua lintasan stabil.

### 4. Sistem dipengaruhi waktu

Ambil $H(t,q,p)=p^2/2+\frac12(1+t^2)q^2$. Persamaan

```math
q'=p,\qquad p'=-(1+t^2)q
```

masih dalam bentuk Hamilton. Namun

```math
\frac{dH}{dt}=tq^2,
```

sehingga untuk $t\gt 0$ dan solusi dengan $q\ne0$, Hamiltonian meningkat. Tidak ada kontradiksi dengan teorema konservasi energi otonom, karena hipotesisnya berbeda.

## CII23.10 — Sistem linear Hamilton dan invariansi simplektik

### 5. Hessian simetris dan matriks Hamiltonian

Ambil Hamiltonian kuadratik

```math
H(t,x)=\frac12 x^T S(t)x,
```

dengan $S(t)=S(t)^T$ kontinu. Karena gradien terhadap $x$ adalah $S(t)x$, sistemnya linear:

```math
x'=A(t)x,\qquad A(t)=J S(t).
```

Matriks tersebut memenuhi

```math
A(t)^T J+JA(t)=0.
```

Buktinya:

```math
(JS)^TJ+J(JS)=S^TJ^TJ+J^2S=S-S=0.
```

Sebaliknya, jika $A$ memenuhi relasi itu, definisikan $S=-JA$. Transposenya $S^T=A^TJ$; dari relasi, $A^TJ=-JA=S$. Dengan demikian $S$ simetris dan $JS=A$. Kesetaraan ini membuat definisi matriks Hamiltonian dapat diberikan baik melalui $JS$ maupun relasi $A^TJ+JA=0$.

Perhatikan perbedaan dari matriks skew-symmetric: $A^T+A=0$ menjaga dot product Euclidean; $A^TJ+JA=0$ menjaga bentuk alternating tertentu. Keduanya tidak sama secara umum.

### 6. Bentuk simplektik

Istilah **simplektik** berasal dari Yunani *symplektikos*, yang bermakna berjalin. Dalam aljabar linear, bentuk bilinear

```math
\omega(u,v)=u^TJv
```

bersifat alternating dan tak degenerat. Alternating berarti $\omega(u,u)=0$. Tak degenerat berarti jika $\omega(u,v)=0$ untuk setiap $v$, maka $u=0$, karena $J$ invertibel.

Matriks real $P$ disebut simplektik jika

```math
P^TJP=J.
```

Definisi tersebut menyatakan $\omega(Pu,Pv)=\omega(u,v)$. Dari determinan, $P$ invertibel, sebab $\det J\ne0$ dan $(\det P)^2=1$.

Pada dua dimensi, setiap matriks $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ memenuhi

```math
P^TJP=(ad-bc)J.
```

Jadi simplektik ekuivalen determinan satu dalam dimensi dua. Tetapi pada dimensi lebih dari dua, determinan satu tidak cukup: banyak matriks dengan volume tetap tidak mempertahankan pairing $\omega$.

### 7. Aliran fundamental

Ambil $X(t)$ matriks fundamental sistem Hamilton linear $X'=A(t)X$, ternormalisasi $X(t_0)=I$. Turunan

```math
\frac{d}{dt}(X^TJX)=X^T(A^TJ+JA)X=0.
```

Karena nilai awal $J$, maka

```math
X(t)^TJX(t)=J.
```

Jadi aliran dari waktu awal simplektik, bahkan untuk matriks $S(t)$ bergantung waktu. Tidak ada penggunaan rumus eksponensial matriks konstan dalam bukti ini; yang dipakai adalah eksistensi matriks fundamental pada interval koefisien kontinu.

Dari determinan diperoleh $(\det X(t))^2=1$. Karena $X(t_0)=I$ dan determinant kontinu, $\det X(t)=1$ di seluruh interval terhubung. Dengan demikian aliran linear mempertahankan volume fase. Bentuk Liouville juga memberi hasil ini, karena

```math
\operatorname{tr}(JS)=\operatorname{tr}((JS)^T)
=\operatorname{tr}(-SJ)=-\operatorname{tr}(JS)=0.
```

Untuk menunjukkan trace melalui blok, simetri $S$ berarti $S=\begin{pmatrix}S_{11}&S_{12}\\S_{12}^T&S_{22}\end{pmatrix}$, bukan menulis $S_{12}$ pada kedua blok apabila blok tersebut tidak simetris. Maka $\operatorname{tr}(JS)=\operatorname{tr}(S_{12}^T)-\operatorname{tr}(S_{12})=0$. Ini memperbaiki penulisan transpos pada latihan hlm.243 sumber.

Pairing simplektik untuk dua solusi $u,v$ juga konstan. Lebih umum, jika $U(t)$ dan $V(t)$ adalah dua matriks dengan kolom-kolom yang masing-masing menyelesaikan sistem Hamilton (tidak harus fundamental atau persegi), matriks $U(t)^TJV(t)$ konstan entrywise, karena setiap entri merupakan pairing dua kolom solusi. Hal ini merupakan analog geometris identitas adjoint yang telah dipelajari, tetapi kedua solusi di sini berasal dari sistem Hamilton yang sama.

### 8. Contoh dan perbedaan dengan ortogonalitas

Matriks satu derajat kebebasan

```math
A=\begin{pmatrix}0&1\\1&0\end{pmatrix}
```

dapat ditulis $JS$ untuk $S=\operatorname{diag}(-1,1)$. Eksponensialnya

```math
X(t)=\begin{pmatrix}\cosh t&\sinh t\\\sinh t&\cosh t\end{pmatrix}.
```

Determinannya satu, dan karena dimensi dua, alirannya simplektik. Namun $X(t)^TX(t)$ bukan identitas untuk $t\ne0$. Vektor $(1,1)^T$ berkembang seperti $e^t$, sedangkan $(1,-1)^T$ menyusut seperti $e^{-t}$. Volume dipertahankan dengan satu arah membesar dan arah lain mengecil; norma dan stabilitas tidak otomatis terjaga.

Dalam koordinat $(q_1,q_2,p_1,p_2)$, pilih matriks diagonal $P=\operatorname{diag}(2,1,1,1/2)$. Determinan satu. Tetapi $\omega(e_1,e_3)=1$ berubah menjadi $\omega(Pe_1,Pe_3)=2$, sehingga matriks ini bukan simplektik.

## CII23.11 — Simetri spektrum, mode, dan kestabilan

### 9. Spektrum resiprok matriks simplektik

Dari $P^TJP=J$, kalikan dengan invers:

```math
P^{-1}=J^{-1}P^TJ.
```

Jadi $P^{-1}$ serupa dengan $P^T$. Matriks dan transposenya memiliki polinomial karakteristik sama, karena determinant tidak berubah oleh transpose. Keserupaan pun menjaga polinomial karakteristik.

Eigenvalue $P^{-1}$ merupakan resiprok dari eigenvalue $P$ dengan multiplicity aljabar yang sama. Maka jika $\lambda$ ada dalam spektrum $P$, demikian pula $1/\lambda$. Bila $P$ real, polinomial karakteristik berkoefisien real, sehingga $\bar\lambda$ juga ada.

Untuk eigenvalue nonreal yang tidak terletak pada lingkaran satuan, umumnya terbentuk kelompok

```math
\lambda,\quad \bar\lambda,\quad \lambda^{-1},\quad
\bar\lambda^{-1}.
```

Pada eigenvalue real atau lingkaran satuan, beberapa anggota kelompok dapat berimpit. Pernyataan resiprok tetap sah dengan multiplicity, bukan empat eigenvalue berbeda dalam semua kasus.

Untuk aliran simplektik ternormalisasi berdeterminan satu, polinomial karakteristik monik $f(\rho)=\det(\rho I-P)$ berderajat $2n$ memiliki suku konstanta satu. Karena akar dengan multiplicity tertutup terhadap invers, $\rho^{2n}f(1/\rho)$ juga monik, dengan akar yang sama. Maka identitas polinomial

```math
f(\rho)=\rho^{2n}f(1/\rho)
```

berlaku (pada nol dibaca melalui ekspansi menjadi polinomial). Koefisien dari pangkat $k$ sama dengan koefisien pangkat $2n-k$. Ini simetri palindromik yang disebut dalam pembahasan Lyapunov–Poincaré sumber. Karena $P$ invertibel, eigenvalue nol tidak mungkin.

### 10. Spektrum matriks Hamiltonian

Relasi $A^TJ+JA=0$ memberi

```math
-A=J^{-1}A^TJ.
```

Jadi $A$ serupa dengan $-A^T$. Spektrum invariant terhadap perubahan tanda dan, untuk matriks real, terhadap konjugasi. Secara umum muncul $\lambda,-\lambda,\bar\lambda,-\bar\lambda$, dengan kemungkinan berimpit.

Untuk koefisien konstan, $P=e^{tA}$ simplektik dan eigenvalue-nya $e^{t\lambda}$. Perubahan tanda $\lambda\leftrightarrow-\lambda$ pada generator bersesuaian dengan kebalikan $e^{t\lambda}\leftrightarrow e^{-t\lambda}$ pada aliran.

Jika ada eigenvalue dengan bagian real positif, ada mode bertumbuh dengan waktu positif; anggota pasangan bagian real negatif memiliki mode meluruh. Jika semua eigenvalue berada pada sumbu imajiner tetapi terdapat blok Jordan berukuran lebih dari satu, dapat muncul pertumbuhan polinomial. Jadi untuk seluruh solusi sistem linear konstan terbatas pada garis waktu, dibutuhkan eigenvalue imajiner murni (nol termasuk) dan semisimple.

### 11. Kaitan periodik dan Floquet

Untuk $A(t)$ periodik sekaligus Hamiltonian di setiap waktu, matriks monodromy $M=X(T)$ simplektik. Multiplier Floquet berpasangan resiprok/konjugat. Jika ada multiplier di luar lingkaran satuan, iterasi $M^n$ memiliki mode tak terbatas. Pasangan resiproknya ada di dalam lingkaran satuan.

Bila semua multiplier berada pada lingkaran satuan, kestabilan setiap mode masih menuntut semisimplicity. Pada waktu antara kelipatan periode, faktor fundamental di interval kompak dibatasi karena kontinu dan invertibel. Maka kondisi spektrum pada monodromy mengontrol pertumbuhan waktu penuh. Bentuk simplektik sendiri tidak memaksa semua multiplier berada pada lingkaran satuan. Jika **suatu solusi nonnol** menuju nol sepanjang waktu positif, komponen awalnya pada bentuk Jordan monodromy hanya dapat memiliki kontribusi dari multiplier dengan modulus kurang dari satu (pada modulus satu, komponen nonnol tidak meluruh). Maka minimal satu multiplier ber-modulus kurang dari satu ada. Pasangan resiprok di luar lingkaran satuan menghasilkan solusi tak terbatas lain. Untuk multiplier nonreal, ambil bagian real dan imajiner dari mode kompleks; minimal salah satunya tak terbatas. Solusi nol sendiri tidak memberikan kesimpulan spektral.

### 12. Contoh kestabilan dan batas energi

Untuk Hamiltonian otonom kuadratik dengan $S$ positif definit, energi $x^TSx/2$ positif di $x\ne0$. Dari teorema spektral, terdapat $m\gt 0$ dan $M$ dengan $m\|x\|^2\le x^TSx\le M\|x\|^2$. Konservasi energi memberi

```math
\|x(t)\|^2\le (M/m)\|x(t_0)\|^2.
```

Jadi semua solusi terbatas dan origin stabil dalam arti Lyapunov. Tetapi bagi $x_0\ne0$, energi awal positif tetap, sehingga solusi tidak dapat menuju nol. Stabil asimtotik global seluruh mode tidak mungkin untuk sistem Hamiltonian linear invertibel berkonservasi energi positif tanpa mekanisme dissipatif.

Jika $S$ indefinite, tidak ada bound positif tersebut. Contoh hiperbolik dari bagian 8 memperlihatkan pertumbuhan walaupun energi konstan. Jika Hamiltonian berubah waktu, bahkan positif definit setiap $S(t)$ pada setiap saat tidak otomatis menghasilkan bound energi tetap, karena $H_t$ mungkin bukan nol.

## Latihan bertahap

**1.** Untuk $H=p^2/4+3q^2$, tulis persamaan Hamilton.

**2.** Hubungkan soal 1 dengan persamaan orde dua untuk $q$.

**3.** Tentukan konstanta energi untuk soal 1 dengan data $(q,p)=(1,2)$.

**4.** Untuk $H(t,q,p)=p^2/2+tq$, hitung $dH/dt$ sepanjang solusi.

**5.** Untuk $H=p^2/2-q^2/2$, temukan matriks $A$ dan eigenvalue-nya.

**6.** Apakah energi soal 5 membatasi posisi? Jelaskan.

**7.** Hitung $J^2$ untuk $n=1$.

**8.** Buktikan $v^TJv=0$ untuk semua vektor real $v$.

**9.** Untuk $S=\begin{pmatrix}2&1\\1&3\end{pmatrix}$, hitung $JS$.

**10.** Verifikasi relasi Hamiltonian untuk matriks pada soal 9.

**11.** Jika $A=\begin{pmatrix}1&2\\3&-1\end{pmatrix}$, hitung $S=-JA$ dan periksa simetri.

**12.** Apakah $A=I_2$ matriks Hamiltonian? Jelaskan.

**13.** Periksa apakah $P=\operatorname{diag}(3,1/3)$ simplektik.

**14.** Apakah matriks rotasi bidang simplektik?

**15.** Periksa apakah $P=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ simplektik.

**16.** Untuk P soal 15, apakah matriks ortogonal?

**17.** Pada urutan $(q_1,q_2,p_1,p_2)$, periksa simplektik $P=\operatorname{diag}(2,3,1/2,1/3)$.

**18.** Buat contoh diagonal determinant satu dimensi empat yang bukan simplektik.

**19.** Jika $X(t_0)=I$ dan $X'=A(t)X$ dengan $A(t)$ Hamiltonian, apa nilai $X(t)^TJX(t)$?

**20.** Dalam soal 19, buktikan determinant $X(t)$ positif.

**21.** Buktikan trace setiap $JS$ dengan $S$ simetris sama dengan nol.

**22.** Jika $S(t)$ berubah waktu, apakah invariansi simplektik aliran tetap sah?

**23.** Apakah normalisasi matriks fundamental diperlukan agar $X(t)$ sendiri simplektik? Jelaskan.

**24.** Buktikan bahwa hasil kali dua matriks simplektik adalah simplektik.

**25.** Buktikan invers matriks simplektik simplektik.

**26.** Jika $P$ simplektik dan mempunyai eigenvalue 5, sebutkan pasangan resiproknya.

**27.** Jika $P$ real simplektik memiliki eigenvalue $2i$, sebutkan seluruh anggota kelompok resiprok-konjugat.

**28.** Jika $\lambda=e^{i\theta}$, apa hubungan konjugat dan resiproknya?

**29.** Apakah eigenvalue nol mungkin bagi matriks simplektik?

**30.** Jika $A$ Hamiltonian real memiliki eigenvalue $2+3i$, sebutkan pasangan tanda dan konjugat.

**31.** Jika $A$ Hamiltonian memiliki nilai eigen 4, apa eigenvalue pasangan eksponensial $e^{tA}$?

**32.** Jelaskan mengapa trace nol saja tidak memastikan matriks berukuran empat Hamiltonian.

**33.** Untuk $A=\begin{pmatrix}0&0\\1&0\end{pmatrix}$, hitung $e^{tA}$ dan tentukan stabilitas all-solutions pada waktu positif.

**34.** Periksa apakah $A$ soal 33 merupakan Hamiltonian.

**35.** Untuk $H=(q^2+p^2)/2$, hitung solusi data $(1,0)$.

**36.** Jika $H=q^2+4p^2$, berikan bound norma solusi dari nilai energi awal.

**37.** Jika Hamiltonian otonom kuadratik $S$ positif definit, mengapa solusi dengan data bukan nol tidak menuju nol?

**38.** Jika $S$ indefinite, apakah energi konstan memastikan norma bounded?

**39.** Jika monodromy simplektik memuat multiplier $3$, jelaskan kestabilan sistem.

**40.** Jika monodromy memiliki multiplier semua modulus satu tetapi ada blok Jordan berukuran dua, apakah semua solusi bounded?

**41.** Jelaskan hubungan determinant $1$ dengan pelestarian volume dan perbedaan dari pelestarian panjang.

**42.** Untuk $\omega(u,v)=u^TJv$, tunjukkan $\omega(v,u)=-\omega(u,v)$.

**43.** Buktikan nondegeneracy bentuk $\omega$.

**44.** Jika $x'=A(t)x$ dan $y'=A(t)y$ dengan $A(t)$ Hamiltonian, tunjukkan $x^TJy$ tetap.

**45.** Untuk $H(t,q,p)=p^2/2+(2+\cos t)q^2/2$, hitung perubahan energi.

**46.** Jika $S$ diagonal dengan entri positif $s_1,s_2$ pada satu derajat kebebasan, hitung frekuensi osilator.

**47.** Untuk $A=\begin{pmatrix}0&2\\-8&0\end{pmatrix}$, temukan $S$ dan eigenvalue.

**48.** Jika $P$ simplektik real memiliki eigenvalue $-3$, sebutkan eigenvalue pasangan dan apakah pasangan itu kompleks.

**49.** Jika $A$ Hamiltonian dan $t=0$, apakah $e^{tA}$ selalu simplektik dan apakah informasi spektrum $A$ hilang dari matriks pada waktu nol?

**50.** Jelaskan dengan kalimat lengkap perbedaan Hamiltonian otonom, aliran simplektik, dan kestabilan.

## Pembahasan latihan

**1.** $q'=p/2,p'=-6q$.

**2.** $q''=p'/2=-3q$.

**3.** $H=4/4+3=4$.

**4.** $H_t=q$, sehingga $dH/dt=q$.

**5.** $q'=p,p'=q$. Matriks $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ dengan eigenvalue $\pm1$.

**6.** Tidak. Level $p^2-q^2=2E$ tidak membatasi kedua koordinat; mode $p=q=e^t$ memiliki energi nol tetapi tumbuh.

**7.** $J^2=-I_2$ dari perkalian langsung.

**8.** Skalar sama dengan transpose; $v^TJv=v^TJ^Tv=-v^TJv$, sehingga nol.

**9.** $JS=\begin{pmatrix}1&3\\-2&-1\end{pmatrix}$.

**10.** Karena $S$ simetris, formula umum memberi $A^TJ+JA=0$. Dapat juga dicek dengan mengalikan.

**11.** $S=\begin{pmatrix}-3&1\\1&2\end{pmatrix}$, simetris.

**12.** Tidak, sebab $I^TJ+JI=2J\ne0$.

**13.** Determinan satu, maka simplektik pada dimensi dua.

**14.** Ya, rotasi bidang memiliki determinant satu.

**15.** Ya, determinannya satu.

**16.** Tidak. Kolom kedua memiliki panjang $\sqrt5$.

**17.** Ya. Faktor setiap pasangan kanonis $q_i,p_i$ saling invers, sehingga setiap pairing utama tetap.

**18.** $P=\operatorname{diag}(2,1,1,1/2)$ merupakan contoh; pairing pasangan pertama menjadi dua kali.

**19.** Tepat $J$, karena turunan matriks pairing nol dan nilai awal $J$.

**20.** Determinan kuadrat satu, dan nilainya kontinu dari $+1$ saat $t_0$. Maka tetap satu.

**21.** $\operatorname{tr}(JS)=\operatorname{tr}(-SJ)=-\operatorname{tr}(JS)$, sehingga nol.

**22.** Ya, karena proof pairing hanya memerlukan $A(t)^TJ+JA(t)=0$ pada semua waktu.

**23.** Jika matriks fundamental tidak ternormalisasi, $X(t)^TJX(t)=X(t_0)^TJX(t_0)$. Ia simplektik untuk semua waktu tepat jika matriks awal simplektik. Propagator ternormalisasi tetap simplektik.

**24.** $(PQ)^TJ(PQ)=Q^T(P^TJP)Q=Q^TJQ=J$.

**25.** Dari $P^TJP=J$, kalikan $P^{-T}$ dari kiri dan $P^{-1}$ dari kanan untuk memperoleh $(P^{-1})^TJ(P^{-1})=J$.

**26.** $1/5$.

**27.** $2i,-2i,i/2,-i/2$.

**28.** $\bar\lambda=e^{-i\theta}=1/\lambda$.

**29.** Tidak, karena matriks simplektik invertibel.

**30.** $2+3i,2-3i,-2-3i,-2+3i$.

**31.** $e^{4t}$ dan $e^{-4t}$.

**32.** Trace nol hanya satu kendala skalar, sedangkan $A^TJ+JA=0$ adalah relasi matriks. Contoh dalam urutan $(q_1,q_2,p_1,p_2)$, $A=\operatorname{diag}(1,-1,0,0)$ trace nol tetapi $a_{q_1}+a_{p_1}=1\ne0$, jadi bukan Hamiltonian.

**33.** $A^2=0$, sehingga $e^{tA}=I+tA$. Data $(1,0)$ menjadi $(1,t)$, sehingga tidak semua solusi terbatas.

**34.** Ya. $S=-JA=\operatorname{diag}(-1,0)$ simetris.

**35.** $q'=p,p'=-q$. Data memberi $q=\cos t,p=-\sin t$.

**36.** $H\ge q^2+p^2=\|x\|^2$. Jadi $\|x(t)\|\le\sqrt{H(x_0)}$.

**37.** Jika solusi menuju nol, energi kontinu menuju nol. Konservasi memberi nilai awal tetap positif, kontradiksi.

**38.** Tidak, karena bentuk kuadrat indefinite dapat bernilai tetap sepanjang lintasan tak terbatas.

**39.** Pada kelipatan periode, mode eigen terkait multiplier 3 tumbuh seperti $3^n$; sistem tidak stabil dalam semua-solusi bounded.

**40.** Tidak, faktor Jordan $n$ dapat menimbulkan pertumbuhan polinomial.

**41.** Determinant satu mempertahankan volume orientasi positif. Panjang bergantung norma setiap vektor; peregangan di satu arah dapat ditukar penyusutan di arah lain.

**42.** $\omega(v,u)=v^TJu=(u^TJ^Tv)=-u^TJv$.

**43.** Jika $\omega(u,v)=0$ untuk semua $v$, maka $u^TJ=0$. Karena $J$ invertibel, $u=0$.

**44.** $(x^TJy)'=x^T(A^TJ+JA)y=0$.

**45.** $H_t=-\sin t\,q^2/2$.

**46.** Persamaan $q'=s_2p,p'=-s_1q$ memberi $q''=-s_1s_2q$. Frekuensi $\sqrt{s_1s_2}$.

**47.** $S=\operatorname{diag}(8,2)$. Eigenvalue $\pm4i$.

**48.** $-1/3$, real juga.

**49.** Ya, $e^0=I$ simplektik. Spektrum aliran pada saat nol semuanya satu, sehingga tidak dapat menentukan generator $A$ hanya dari nilai tersebut.

**50.** Hamiltonian otonom memberi energi konstan; simplektik menjaga bentuk alternating dan volume fase; kestabilan adalah sifat keterbatasan solusi yang memerlukan syarat spektral atau energi positif definit. Ketiganya saling terkait tetapi tidak ekuivalen.

## Evaluasi mandiri

**E1.** Untuk $H=q^2+2p^2$, tulis persamaan dan frekuensi.

**E2.** Jika $H$ otonom dan halus, buktikan konservasi dengan identitas skew-symmetric.

**E3.** Untuk $H(t,q,p)=t^2p^2/2+q^2/2$, hitung $dH/dt$.

**E4.** Jika $P=\operatorname{diag}(4,1/4)$, periksa apakah simplektik dan ortogonal.

**E5.** Pada dimensi empat, apakah determinant satu memastikan simplektik? Beri noncontoh.

**E6.** Buktikan matriks fundamental ternormalisasi sistem Hamiltonian kontinu mempertahankan bentuk $J$.

**E7.** Jika $P$ simplektik real memiliki eigenvalue $3+4i$, tulis kelompok spektrumnya secara eksplisit.

**E8.** Jika $A$ Hamiltonian real memiliki eigenvalue $-2+5i$, tulis pasangan spektrumnya.

**E9.** Untuk $H=(p^2-q^2)/2$, jelaskan mengapa solusi tidak stabil walaupun energi konstan.

**E10.** Bila monodromy mempunyai dua multiplier 1 dan blok Jordan berukuran dua, tentukan apakah semua solusi waktu positif terbatas.

## Pembahasan evaluasi

**E1.** $q'=4p,p'=-2q$. Maka $q''=-8q$, frekuensi $2\sqrt2$.

**E2.** $H'= \nabla H^TJ\nabla H=0$ karena $J^T=-J$.

**E3.** $\partial H/\partial t=t p^2$, maka $dH/dt=tp^2$.

**E4.** Simplektik karena determinant satu. Tidak ortogonal karena kolom pertama panjang empat.

**E5.** Tidak. $\operatorname{diag}(2,1,1,1/2)$ tidak menjaga pairing pasangan pertama.

**E6.** Turunan $X^TJX$ adalah $X^T(A^TJ+JA)X=0$. Nilai awal $J$, sehingga konstan $J$.

**E7.** $3+4i$, $3-4i$, $(3-4i)/25$, $(3+4i)/25$.

**E8.** $-2+5i,-2-5i,2-5i,2+5i$.

**E9.** Matriks generator memiliki eigenvalue $\pm1$, sehingga mode $(1,1)e^t$ tumbuh tanpa batas. Energinya nol; konservasi bentuk indefinite tidak mengontrol norma.

**E10.** Tidak, sebab pangkat blok Jordan menghasilkan suku linear dalam banyak periode.

## Referensi dan batas cakupan

Korman, *Lectures on Linear Algebra and its Applications*, manuskrip resmi penulis §6.5 hlm.237–240 dan 243 sesuai pembacaan aktual sumber. Konsep Hessian dan spektrum dibangun dari Linear Algebra terdahulu serta CII16 dan CII22. Bukti pairing, determinant, dan spektrum resiprok dikembangkan eksplisit. Hamiltonian kuadratik, contoh otonom/nonotonom, dan seluruh 50 latihan serta 10 evaluasi ditulis orisinal. Tidak diklaim bahwa bagian ini menuntaskan seluruh geometri simplektik nonlinier.
