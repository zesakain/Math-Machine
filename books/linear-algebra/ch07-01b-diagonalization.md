# Bab 7.1 B — Basis eigen, diagonalisasi, dan pangkat matriks

Setelah menemukan nilai eigen dan ruang eigen, kita ingin menggunakan arah-arah itu untuk menyederhanakan transformasi. Apakah semua vektor dapat dituliskan sebagai kombinasi dari vektor eigen? Jika ya, matriks mempunyai representasi yang jauh lebih sederhana.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §§4.2–4.3 halaman cetak 113–128 (PDF 119–134), termasuk seluruh latihan. Penjelasan, contoh, dan latihan berikut disusun mandiri. Bukti simultan dan Cayley–Hamilton lengkap ditambahkan agar tidak ada asumsi tersembunyi.

## LA07.07 — Independensi antar-ruang eigen

### Mengapa nilai berbeda memberi arah berbeda?

Misalkan $A\in F^{n\times n}$, dengan medan $F=\mathbb R$ atau $\mathbb C$. Ambil vektor eigen tak nol $u_1,u_2$, dengan nilai eigen berbeda $\lambda_1,\lambda_2$.

Andaikan keduanya dependen. Karena keduanya tak nol, kita dapat menulis $u_2=cu_1$ dengan $c\ne0$.

Terapkan $A$ ke kedua ruas.

```math
\lambda_2u_2=A(cu_1)=c\lambda_1u_1=\lambda_1u_2.
```

Maka $(\lambda_2-\lambda_1)u_2=0$. Karena $\lambda_2-\lambda_1\ne0$, harus $u_2=0$, bertentangan dengan definisi.

Jadi dua vektor eigen dengan nilai berbeda pasti independen.

### Bukti umum untuk banyak nilai eigen berbeda

Teorema: jika $\lambda_1,\ldots,\lambda_k$ berbeda satu sama lain, dan $u_j$ vektor eigen tak nol dengan nilai $\lambda_j$, maka $u_1,\ldots,u_k$ independen.

Buktikan melalui induksi. Untuk satu vektor tak nol, pernyataan benar. Andaikan pernyataan sudah benar untuk $k-1$ nilai berbeda.

Ambil hubungan

```math
c_1u_1+\cdots+c_ku_k=0.
```

Terapkan $A-\lambda_k I$ ke kedua ruas. Suku terakhir hilang.

```math
\sum_{j=1}^{k-1}c_j(\lambda_j-\lambda_k)u_j=0.
```

Menurut hipotesis induksi, $u_1,\ldots,u_{k-1}$ independen. Maka untuk setiap $j\lt k$, $c_j(\lambda_j-\lambda_k)=0$.

Semua selisih nilai eigen tersebut bukan nol, sehingga $c_j=0$. Hubungan awal kemudian menjadi $c_ku_k=0$ dan karena $u_k\ne0$, $c_k=0$.

Seluruh koefisien nol. Jadi keluarga independen untuk sembarang banyak nilai eigen berbeda.

### Jumlah langsung ruang eigen

Versi lebih kuat diperlukan jika beberapa ruang eigen memiliki lebih dari satu dimensi.

Misalkan $\lambda_1,\ldots,\lambda_k$ berbeda. Ambil vektor $v_j\in E_{\lambda_j}(A)$, yang boleh nol. Jika

```math
v_1+\cdots+v_k=0,
```

maka semua $v_j=0$.

Jika ada vektor tak nol dalam hubungan itu, buang yang nol. Vektor yang tersisa merupakan vektor eigen dari nilai berbeda dan memenuhi hubungan nontrivial dengan semua koefisien satu, bertentangan dengan teorema tadi.

Kita menyebut jumlah ruang eigen tersebut **jumlah langsung** (*direct sum*), dengan notasi

```math
E_{\lambda_1}\oplus\cdots\oplus E_{\lambda_k}.
```

Istilah langsung merujuk pada keunikan dekomposisi: jika dua jumlah dari ruang-ruang itu menghasilkan vektor yang sama, kurangkan kedua jumlah, lalu gunakan hasil di atas untuk mendapatkan bahwa setiap komponen bersesuaian sama.

Jika kita memilih basis dari setiap ruang eigen, gabungan basis tersebut independen. Untuk membuktikannya, kelompokkan suatu hubungan linear menurut nilai eigen. Setiap kelompok berada dalam ruang eigen yang sesuai; jumlah langsung memaksa kelompok nol; independensi basis di tiap kelompok memaksa semua koefisien nol.

### Basis eigen lengkap

Suatu matriks memiliki **basis eigen lengkap** apabila terdapat $n$ vektor eigen independen dalam $F^n$.

Jika $A$ mempunyai $n$ nilai eigen berbeda di medan yang digunakan, cukup pilih satu vektor eigen tak nol dari setiap ruang eigen. Teorema independensi memberi $n$ vektor independen, sehingga mereka membentuk basis.

Jika terdapat nilai eigen berulang, kita tidak dapat langsung menyimpulkan gagal atau berhasil. Kita harus memeriksa dimensi ruang eigennya.

Misalkan semua akar polinomial karakteristik berada dalam $F$, dengan multiplicity aljabar $m_j$ dan geometri $g_j$. Dari LA07.03, $1\le g_j\le m_j$ dan $\sum_jm_j=n$.

Gabungan basis ruang eigen mempunyai tepat $\sum_jg_j$ anggota independen. Jadi basis eigen lengkap ada tepat jika

```math
\sum_jg_j=n,
```

atau, ekuivalen, $g_j=m_j$ untuk setiap nilai eigen.

Jika polinomial karakteristik tidak terurai menjadi faktor linear di $F$, basis eigen lengkap di $F$ tidak mungkin ada. Sebab matriks dengan basis eigen lengkap direpresentasikan oleh diagonal berentri di $F$, sehingga seluruh akar karakteristiknya berada di $F$.

### Contoh nilai berulang tetapi basis lengkap

Ambil matriks

```math
A=\begin{bmatrix}3&2&2\\2&3&2\\2&2&3\end{bmatrix}.
```

Ia dapat ditulis $I_3+2J$, dengan $J$ matriks semua satu. Untuk vektor $x$, hasil $Jx$ adalah $(s,s,s)^T$ dengan $s=x_1+x_2+x_3$.

Jika $s=0$, $Ax=x$. Ruang eigen nilai satu adalah bidang $x_1+x_2+x_3=0$, berdimensi dua, dengan basis $(1,-1,0)^T$ dan $(1,0,-1)^T$.

Untuk $w=(1,1,1)^T$, $Aw=7w$. Gabungan ketiga vektor independen karena dua pertama independen dalam ruang eigen satu dan vektor terakhir memiliki nilai berbeda.

Maka basis lengkap ada. Polinomial karakteristik harus $(t-1)^2(t-7)$, karena matriks direpresentasikan oleh diagonal dengan nilai tersebut dalam basis eigen.

### Contoh nilai berulang yang gagal

```math
B=\begin{bmatrix}4&2&0\\0&4&0\\0&0&-1\end{bmatrix}.
```

Polinomialnya $(t-4)^2(t+1)$. Untuk nilai empat, persamaan $(B-4I)x=0$ memberi $x_2=0,x_3=0$. Jadi ruang eigen empat berdimensi satu.

Untuk minus satu, persamaan $(B+I)x=0$ memberi $x_1=x_2=0$, sehingga ruang eigen minus satu berdimensi satu.

Total dimensi dua, bukan tiga. Basis eigen lengkap tidak ada.

Matriks yang tidak memiliki basis eigen lengkap di medan tertentu kadang disebut **defektif** (*defective*, mengalami kekurangan). Dalam penggunaan yang lebih sempit, istilah tersebut menandai kekurangan dimensi ruang eigen relatif terhadap multiplicity aljabar ketika polinomial telah terurai. Untuk menghindari ambiguitas, kita akan selalu menyebut medan dan alasan kegagalan diagonal.

## LA07.08 — Nilai eigen kompleks dan rotasi

### Konjugat dan modulus

Bilangan kompleks berbentuk $z=a+bi$ dengan $a,b\in\mathbb R$ dan $i^2=-1$. Konjugatnya $\overline z=a-bi$ dan modulusnya $|z|=\sqrt{a^2+b^2}$.

Kata **konjugat** berasal dari Latin *coniugare*, menghubungkan atau memasangkan. **Modulus** berasal dari *modulus*, ukuran kecil. Dalam konteks ini konjugasi mengganti tanda bagian imajiner, sementara modulus mengukur magnitudo.

Kita memiliki

```math
\overline{z+w}=\overline z+\overline w,\qquad
\overline{zw}=\overline z\,\overline w,\qquad
z\overline z=|z|^2.
```

Untuk vektor kompleks, konjugasi dilakukan per komponen. Vektor tak nol tetap tak nol setelah dikonjugasi.

### Pasangan konjugat untuk matriks real

Misalkan $A$ memiliki entri real, $Az=\lambda z$ dengan $z\in\mathbb C^n$, $z\ne0$.

Terapkan konjugasi. Karena setiap entri $A$ real, $\overline{Az}=A\overline z$. Maka

```math
A\overline z=\overline\lambda\,\overline z.
```

Jadi konjugat nilai eigen juga nilai eigen, dengan vektor eigen yang sesuai.

Jika $\lambda$ bukan real, $\lambda$ dan $\overline\lambda$ berbeda. Kedua vektor eigen yang bersesuaian independen atas $\mathbb C$.

Karena polinomial karakteristik matriks real mempunyai koefisien real, faktor akar nonreal hadir berpasangan dengan multiplicity sama. Untuk melihat kesamaan multiplicity, jika $p(t)=(t-\lambda)^m q(t)$ dan $q(\lambda)\ne0$, konjugasikan semua koefisien; karena $p$ tetap sama, diperoleh faktor $(t-\overline\lambda)^m$ dengan faktor sisa tak nol pada $\overline\lambda$.

Jika ukuran matriks real ganjil, pasangan akar nonreal selalu menyumbang jumlah genap terhadap derajat. Karena derajat total ganjil, sedikitnya satu akar real harus ada. Ini juga mengikuti teorema nilai antara yang dibahas sebelumnya.

Jangan menerapkan pasangan konjugat tersebut pada matriks dengan koefisien kompleks sembarang. Contoh $[i]$ memiliki nilai eigen $i$ tetapi bukan $-i$.

### Contoh nilai eigen kompleks

Ambil

```math
A=\begin{bmatrix}2&-3\\3&2\end{bmatrix}.
```

Polinomial $p_A(t)=(t-2)^2+9$, sehingga nilai eigen kompleks $2+3i$ dan $2-3i$.

Untuk $\lambda=2+3i$, sistem $(A-\lambda I)z=0$ memberi $-3iz_1-3z_2=0$, atau $z_2=-iz_1$. Pilih $z_1=1$, maka $z=(1,-i)^T$.

Konjugasi memberi ruang eigen $2-3i$ dengan basis $(1,i)^T$.

Kedua nilai berbeda, jadi basis eigen lengkap ada di $\mathbb C^2$. Di $\mathbb R^2$ tidak ada vektor eigen real dan diagonal real tidak mungkin.

### Rotasi bidang

Untuk sudut real $\theta$ (radian), matriks rotasi dari geometri adalah

```math
R_\theta=\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}.
```

Polinomial karakteristik

```math
p(t)=(t-\cos\theta)^2+\sin^2\theta.
```

Nilai eigen kompleksnya $\cos\theta\pm i\sin\theta$. Secara eksponensial, keduanya $e^{\pm i\theta}$ dan modulusnya satu.

Jika $\sin\theta\ne0$, nilai berbeda dan vektor eigen yang bersesuaian adalah $(1,\mp i)^T$. Untuk nilai $\cos\theta+i\sin\theta$ misalnya,

```math
R_\theta(1,-i)^T=(\cos\theta+i\sin\theta,\ \sin\theta-i\cos\theta)^T
=(\cos\theta+i\sin\theta)(1,-i)^T.
```

Jika $\sin\theta=0$, matriks adalah $I_2$ atau $-I_2$. Setiap vektor tak nol merupakan vektor eigen dengan nilai masing-masing $1$ atau $-1$. Basis eigen real lengkap ada.

Jika $\sin\theta\ne0$, rotasi nontrivial tersebut tidak memiliki garis arah real yang tetap, sehingga tidak memiliki basis eigen real. Interpretasi kompleks adalah cara aljabar menangani rotasi, bukan menyatakan bahwa arah fisik real menjadi kompleks.

### Dimensi minimum untuk dua nilai negatif dari kuadrat

Jika matriks real $A$ memenuhi bahwa $A^2$ memiliki nilai eigen $-1$ dan $-4$, berapa ukuran minimum $A$?

Karena $-1$ nilai eigen $A^2$, matriks $A^2+I$ singular. Di $\mathbb C$,

```math
A^2+I=(A-iI)(A+iI).
```

Dengan sifat produk determinan, setidaknya satu faktor singular. Jadi $i$ atau $-i$ merupakan nilai eigen $A$. Karena $A$ real, keduanya merupakan nilai eigen.

Dengan cara yang sama,

```math
A^2+4I=(A-2iI)(A+2iI)
```

singular, sehingga $2i,-2i$ juga nilai eigen $A$. Ada empat nilai eigen berbeda, maka ukuran minimum paling sedikit empat.

Ukuran empat memang cukup: gunakan matriks blok diagonal $\operatorname{diag}(J,2J)$ dengan $J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$. Karena $J^2=-I_2$, kuadrat matriks tersebut adalah $\operatorname{diag}(-I_2,-4I_2)$.

Di medan kompleks, ukuran dua sudah cukup, misalnya $A=\operatorname{diag}(i,2i)$. Syarat real bukan detail yang boleh dihilangkan.

## LA07.09 — Diagonalisasi dan perubahan koordinat

### Perkalian kanan dengan diagonal

Jika $P=[u_1\ \cdots\ u_n]$ dan $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, maka

```math
PD=[\,\lambda_1u_1\ \cdots\ \lambda_nu_n\,].
```

Perkalian kanan oleh matriks diagonal mengalikan setiap kolom dengan entri diagonal yang bersesuaian. Perkalian kiri oleh diagonal mengalikan baris.

Jika kedua matriks diagonal, keduanya komutatif karena cukup mengalikan pasangan entri diagonal.

### Teorema diagonalisasi

Matriks $A$ disebut **dapat didiagonalisasi** (*diagonalizable*) di $F$ apabila terdapat matriks invertibel $P$ dan diagonal $D$ berentri di $F$ dengan

```math
P^{-1}AP=D.
```

Kata diagonal berasal dari Yunani *diagōnios*, melintang dari sudut ke sudut. Dalam aljabar linear, diagonalisasi adalah perubahan basis sehingga transformasi hanya mengalikan masing-masing koordinat dengan skalar.

Teorema: $A$ dapat didiagonalisasi di $F$ jika dan hanya jika $F^n$ memiliki basis vektor eigen dari $A$.

**Arah pertama.** Misalkan $u_1,\ldots,u_n$ basis eigen, dengan $Au_j=\lambda_ju_j$. Susun kolom-kolom $P=[u_1\ \cdots\ u_n]$. Independensi membuat $P$ invertibel.

```math
AP=[\,Au_1\ \cdots\ Au_n\,]
=[\,\lambda_1u_1\ \cdots\ \lambda_nu_n\,]=PD.
```

Kalikan kiri dengan $P^{-1}$ sehingga $P^{-1}AP=D$, atau kanan dengan $P^{-1}$ sehingga $A=PDP^{-1}$.

**Arah balik.** Andaikan $P^{-1}AP=D$ dengan $P$ invertibel dan $D$ diagonal. Kalikan kiri dengan $P$, memperoleh $AP=PD$. Dengan membandingkan kolom ke-$j$, kita mendapat $Au_j=\lambda_ju_j$. Kolom $P$ independen dan tak nol, sehingga merupakan basis vektor eigen.

Jadi ketiga bentuk $P^{-1}AP=D$, $A=PDP^{-1}$, dan $AP=PD$ ekuivalen jika $P$ invertibel.

### Contoh konkret

Ambil

```math
A=\begin{bmatrix}4&2\\1&3\end{bmatrix}.
```

Polinomial karakteristik $(t-4)(t-3)-2=(t-2)(t-5)$.

Untuk $\lambda=2$, $(A-2I)x=0$ memberi $x_1+x_2=0$, basis $(-1,1)^T$.

Untuk $\lambda=5$, $(A-5I)x=0$ memberi $-x_1+2x_2=0$, basis $(2,1)^T$.

Susun

```math
P=\begin{bmatrix}-1&2\\1&1\end{bmatrix},
\quad D=\begin{bmatrix}2&0\\0&5\end{bmatrix},
\quad P^{-1}=\frac13\begin{bmatrix}-1&2\\1&1\end{bmatrix}.
```

Verifikasi langsung $AP=PD$:

```math
AP=\begin{bmatrix}-2&10\\2&5\end{bmatrix}=PD.
```

Kita telah menunjukkan diagonalisasi tanpa perlu mengalikan tiga matriks besar.

### Urutan dan penskalaan

Urutan kolom eigen dalam $P$ harus sesuai urutan nilai pada diagonal $D$. Jika kolom pertama dan kedua ditukar, diagonal pertama dan kedua harus ikut ditukar.

Setiap kolom boleh dikalikan skalar **tak nol**, yang tidak merusak independensi. Jika dikali nol, kolom menjadi nol dan $P$ singular. Jika nilai eigen berulang dengan ruang eigen berdimensi lebih dari satu, kita juga boleh mengganti basis dalam ruang eigen tersebut dengan basis lain.

Maka pasangan $(P,D)$ umumnya tidak unik.

### Makna perubahan basis

Jika $x$ adalah vektor dalam koordinat standar, dan $[x]_U=c$ adalah koordinatnya pada basis eigen $U=(u_1,\ldots,u_n)$, maka $x=Pc$ atau $c=P^{-1}x$.

Karena $AP=PD$,

```math
Ax=APc=PDc.
```

Jadi koordinat $Ax$ dalam basis eigen adalah $Dc$. Setiap koordinat dapat diproses sendiri dengan faktor nilai eigen.

Contoh menggunakan $A,P$ di atas. Untuk $x=(3,0)^T$, koordinat eigen adalah $c=(-1,1)^T$. Diperoleh $Dc=(-2,5)^T$ sehingga $Ax=-2(-1,1)^T+5(2,1)^T=(12,3)^T$, sesuai perkalian langsung.

### Pemeriksaan kegagalan

Matriks $T=\begin{bmatrix}3&1\\0&3\end{bmatrix}$ hanya mempunyai satu arah eigen independen. Ia tidak dapat didiagonalisasi di $\mathbb R$ maupun $\mathbb C$, sebab kekurangan dimensi ruang eigen tetap ada pada keduanya.

Sebaliknya, matriks rotasi nontrivial dapat didiagonalisasi di $\mathbb C$ tetapi tidak di $\mathbb R$. Kedua contoh menggambarkan dua alasan kegagalan berbeda: kurangnya vektor eigen atau akar yang tidak tersedia dalam medan.

## LA07.10 — Diagonalisasi simultan dan komutativitas

### Basis bersama

Dua matriks $A,B$ disebut dapat didiagonalisasi secara simultan di $F$ apabila ada satu $P$ invertibel sehingga $P^{-1}AP$ dan $P^{-1}BP$ keduanya diagonal.

Kata **simultan** berasal dari Latin *simul*, bersama pada waktu yang sama. Di sini yang dipakai bersama bukan satu nilai eigen, melainkan satu basis yang semua anggotanya merupakan vektor eigen bagi kedua matriks.

Teorema: jika $A,B$ dapat didiagonalisasi secara individual di medan yang sama, maka

```math
AB=BA
\quad\Longleftrightarrow\quad
A,B\text{ mempunyai basis eigen bersama}.
```

### Arah basis bersama ke komutativitas

Jika $A=PD_AP^{-1}$ dan $B=PD_BP^{-1}$ dengan kedua $D$ diagonal, maka

```math
AB=PD_AD_BP^{-1}=PD_BD_AP^{-1}=BA.
```

Ini segera mengikuti komutativitas matriks diagonal.

### Arah komutativitas ke basis bersama

Sekarang asumsikan $AB=BA$, dan keduanya dapat didiagonalisasi di medan $F$.

Pertama, setiap ruang eigen $E_\lambda(A)$ dipertahankan oleh $B$. Jika $v\in E_\lambda(A)$,

```math
A(Bv)=B(Av)=B(\lambda v)=\lambda Bv.
```

Jadi $Bv\in E_\lambda(A)$, termasuk jika $Bv=0$. Ruang seperti ini disebut **invarian** terhadap $B$: operasi tidak membawa anggota keluar ruang.

Karena $B$ dapat didiagonalisasi, tulis nilai eigen berbeda $\mu_1,\ldots,\mu_s$. Definisikan polinomial proyektor untuk tiap $\mu_j$,

```math
q_j(t)=\prod_{\ell\ne j}\frac{t-\mu_\ell}{\mu_j-\mu_\ell}.
```

Penyebut nonnol karena nilai berbeda. Polinomial ini bernilai satu pada $\mu_j$ dan nol pada nilai eigen $B$ lainnya.

Evaluasi pada $B$, menghasilkan $q_j(B)$. Jika suatu vektor ditulis sebagai jumlah komponen dalam ruang-ruang eigen $B$, maka $q_j(B)$ memilih komponen nilai $\mu_j$ dan menghapus sisanya, karena polinomial matriks bekerja dengan mengevaluasi pada nilai eigen.

Untuk setiap $v$,

```math
v=\sum_{j=1}^s q_j(B)v,\qquad q_j(B)v\in E_{\mu_j}(B).
```

Karena $E_\lambda(A)$ invarian terhadap $B$, ia juga invarian terhadap semua pangkat $B$ dan kombinasi linear pangkat-pangkat itu. Jadi jika $v\in E_\lambda(A)$, setiap $q_j(B)v$ tetap dalam $E_\lambda(A)$.

Maka $E_\lambda(A)$ merupakan jumlah langsung dari ruang perpotongan $E_\lambda(A)\cap E_{\mu_j}(B)$. Pilih basis masing-masing perpotongan yang bukan ruang nol; gabungkan. Hasilnya basis $E_\lambda(A)$ yang seluruh anggotanya vektor eigen bagi $A$ dan $B$.

Karena ruang-ruang eigen $A$ membentuk jumlah langsung seluruh $F^n$, gabungan basis bersama dari semua $\lambda$ adalah basis seluruh ruang. Teorema terbukti.

Bukti ini juga menjelaskan mengapa kita tidak cukup hanya mengatakan bahwa $B$ mempertahankan ruang eigen $A$. Kita perlu menjamin bahwa di dalam ruang yang dipertahankan, kita masih dapat membangun basis eigen $B$. Polinomial proyektor menyediakan jaminan tersebut.

### Apa arti "basis bersama" dan bukan "semua vektor sama"

Sumber R5a p125 menggunakan ungkapan bahwa dua matriks yang dapat didiagonalisasi dan komutatif berbagi kumpulan vektor eigen yang sama. Rumusan presisi adalah **memiliki suatu basis eigen bersama**, bukan bahwa seluruh himpunan vektor eigen mereka identik.

Misalnya $A=I_2$ dan $B=\operatorname{diag}(2,3)$ komutatif. Keduanya memiliki basis bersama $e_1,e_2$. Tetapi $(1,1)^T$ adalah vektor eigen $A$, bukan $B$. Maka himpunan vektor eigen tidak identik.

Asumsi kedua matriks dapat didiagonalisasi juga penting. $I_2$ komutatif dengan $T=\begin{bmatrix}2&1\\0&2\end{bmatrix}$, tetapi $T$ tidak mempunyai basis eigen lengkap, sehingga tidak ada basis bersama lengkap.

Jika suatu matriks $A$ memiliki $n$ nilai eigen berbeda di $F$, masing-masing ruang eigennya berdimensi satu. Setiap matriks $B$ yang komutatif dengan $A$ mempertahankan tiap garis eigen tersebut. Transformasi suatu garis menjadi dirinya sendiri adalah perkalian skalar, sehingga otomatis semua basis eigen $A$ merupakan basis eigen bersama $B$. Dalam kasus khusus ini, tidak perlu mengasumsikan terlebih dahulu bahwa $B$ dapat didiagonalisasi.

## LA07.11 — Pangkat besar, polinomial, dan limit

### Pangkat melalui diagonal

Jika $A=PDP^{-1}$, maka

```math
A^2=PDP^{-1}PDP^{-1}=PD^2P^{-1}.
```

Induksi memberi untuk $k$ bilangan bulat tidak negatif,

```math
A^k=PD^kP^{-1}
=P\operatorname{diag}(\lambda_1^k,\ldots,\lambda_n^k)P^{-1}.
```

Pada $k=0$, $D^0=I$ sesuai definisi pangkat matriks, termasuk bila nilai eigen nol. Jika $A$ invertibel, rumus berlaku juga untuk pangkat negatif.

Untuk polinomial $f(t)=\sum_{k=0}^m a_kt^k$, distributivitas memberi

```math
f(A)=P\operatorname{diag}(f(\lambda_1),\ldots,f(\lambda_n))P^{-1}.
```

Berbeda dari pemetaan nilai eigen pada LA07.05, rumus ini menghitung seluruh matriks $f(A)$ karena kita memiliki basis lengkap.

### Contoh pangkat besar

Ambil $A=\begin{bmatrix}1&6\\0&-1\end{bmatrix}$. Nilai eigen $\pm1$ berbeda, jadi dapat didiagonalisasi.

Untuk setiap $k$ genap, kedua entri diagonal $D^k$ bernilai satu. Untuk $k$ ganjil, $D^k=D$.

Maka $A^{100}=I_2$, $A^{101}=A$. Tidak perlu melakukan seratus kali perkalian matriks.

Contoh lain: jika $A$ berukuran tiga dan memiliki nilai eigen berbeda $0,-1,1$, maka $A^7=A$ sebab $0^7=0$, $(-1)^7=-1$, $1^7=1$.

Jika $A$ berukuran empat memiliki nilai eigen kompleks berbeda $i,-i,1,-1$, maka ia dapat didiagonalisasi di $\mathbb C$. Setiap nilai berpangkat empat sama dengan satu, sehingga $A^4=I$. Lebih umum, $A^{4k}=I$ dan $A^{4k+1}=A$.

Kesimpulan matriks real tersebut dapat dibuktikan melalui diagonalisasi kompleks karena persamaan matriks yang diperoleh tetap sah untuk entri real.

### Matriks idempoten

Kata **idempoten** berasal dari Latin *idem*, sama, dan *potens*, berdaya. Dalam aljabar, matriks idempoten memenuhi $A^2=A$.

Jika $A^2=A$, induksi langsung memberi $A^k=A$ untuk $k\ge1$.

Contoh

```math
A=\begin{bmatrix}3&2\\-3&-2\end{bmatrix}
```

mempunyai $A^2=A$ bila diperiksa langsung.

Nilai eigennya hanya dapat nol atau satu, karena $Ax=\lambda x$ memberi $\lambda^2x=\lambda x$.

Lebih kuat, setiap matriks idempoten dapat didiagonalisasi. Untuk setiap $x$,

```math
x=Ax+(x-Ax).
```

Vektor $Ax$ berada dalam $E_1(A)$ karena $A(Ax)=Ax$. Vektor $x-Ax$ berada dalam $E_0(A)$ karena $A(x-Ax)=Ax-A^2x=0$. Maka ruang total adalah jumlah langsung kedua ruang eigen, termasuk kemungkinan salah satunya ruang nol.

Sebaliknya, bila matriks dapat didiagonalisasi dengan semua nilai dalam $\{0,1\}$, maka $D^2=D$ sehingga $A^2=A$. Jika tidak memiliki basis lengkap, memiliki nilai eigen hanya nol atau satu **saja** tidak menjamin idempotensi; misalnya $\begin{bmatrix}1&1\\0&1\end{bmatrix}$.

### Contoh keluarga segitiga atas khusus

Ambil

```math
T=\begin{bmatrix}a&b-a\\0&b\end{bmatrix}.
```

Jika $a\ne b$, eigenvector $e_1$ memiliki nilai $a$, sedangkan $(1,1)^T$ memiliki nilai $b$. Maka

```math
P=\begin{bmatrix}1&1\\0&1\end{bmatrix},\qquad
D=\operatorname{diag}(a,b),\qquad
P^{-1}=\begin{bmatrix}1&-1\\0&1\end{bmatrix}.
```

Pangkatnya

```math
T^k=\begin{bmatrix}a^k&b^k-a^k\\0&b^k\end{bmatrix},
\qquad k\ge1.
```

Jika $a=b$, maka $T=aI_2$, rumus yang sama masih benar. Untuk $k=0$ hasil adalah identitas langsung. Pangkat negatif membutuhkan $a,b\ne0$.

Untuk bentuk umum $\begin{bmatrix}a&c\\0&b\end{bmatrix}$ dengan $a\ne b$, entri luar diagonal pangkat $k$ adalah $c(b^k-a^k)/(b-a)$. Sebaliknya ketika $a=b$, jika $N=\begin{bmatrix}0&c\\0&0\end{bmatrix}$ maka $N^2=O$, sehingga $(aI+N)^k=a^kI+ka^{k-1}N$ untuk $k\ge1$. Pada $a=0,k=1$, faktor $a^0$ berarti satu dalam rumus binomial tersebut.

### Limit pangkat

Kita mendefinisikan konvergensi urutan matriks secara komponen: $A^k\to O$ jika setiap entri $(A^k)_{ij}\to0$.

Untuk matriks diagonalizable $A=PDP^{-1}$ dengan setiap $|\lambda_i|\lt 1$, maka $\lambda_i^k\to0$ karena barisan geometri real atau kompleks (pada kompleks, $|\lambda_i^k|=|\lambda_i|^k$).

Setiap entri $A^k$ adalah jumlah berhingga

```math
(A^k)_{ij}=\sum_{\ell=1}^n p_{i\ell}\lambda_\ell^k(P^{-1})_{\ell j}.
```

Matriks $P,P^{-1}$ tidak berubah dengan $k$. Setiap suku menuju nol dan jumlah berhingga juga menuju nol. Jadi $A^k\to O$.

Sebaliknya, jika $A^k\to O$, ambil sembarang vektor eigen kompleks $x\ne0$. Perkalian matriks memberi $A^kx\to0$ dari limit komponen. Tetapi $A^kx=\lambda^kx$. Pilih komponen $x_j\ne0$; maka $\lambda^kx_j\to0$ memerlukan $|\lambda|\lt 1$. Jadi syarat modulus diperlukan, bahkan tanpa asumsi diagonalizable.

Bukti kecukupan di atas memakai diagonalisasi; kita tidak mengklaim bukti umum untuk matriks defektif dalam bagian ini.

Contoh

```math
B=\begin{bmatrix}1&1\\-5/6&-1/2\end{bmatrix}
```

memiliki trace $1/2$ dan determinan $1/3$. Polinomial karakteristik $t^2-t/2+1/3$ mempunyai dua akar kompleks konjugat berbeda (diskriminan negatif). Produk akar $|\lambda|^2=1/3$, sehingga masing-masing modulus $1/\sqrt3\lt 1$. Matriks dapat didiagonalisasi di $\mathbb C$, dan pangkatnya menuju nol secara komponen.

Jika ada $\lambda=1$, pangkat tidak menuju nol karena vektor eigennya tetap. Jika ada $\lambda=-1$ dengan vektor eigen, pangkat berganti tanda pada vektor itu. Jika $|\lambda|\gt 1$, besarnya bertambah pada vektor eigen.

## LA07.12 — Akar kuadrat matriks dan teorema Cayley–Hamilton

### Akar kuadrat melalui basis eigen

Akar kuadrat suatu matriks $A$ adalah matriks $C$ berukuran sama yang memenuhi $C^2=A$. Operasi ini bukan mengambil akar kuadrat setiap entri.

Misalkan $A=PDP^{-1}$ di medan real dan semua nilai eigen positif. Definisikan

```math
C=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^{-1}.
```

Perkalian menunjukkan

```math
C^2=P\operatorname{diag}(\lambda_1,\ldots,\lambda_n)P^{-1}=A.
```

Kita dapat pula memilih tanda negatif pada sebagian akar diagonal. Setiap pilihan tetap menghasilkan akar kuadrat.

Contoh

```math
P=\begin{bmatrix}1&1\\0&1\end{bmatrix},\qquad
A=P\operatorname{diag}(4,9)P^{-1}
=\begin{bmatrix}4&5\\0&9\end{bmatrix}.
```

Ambil akar positif diagonal $2,3$. Maka

```math
C=P\operatorname{diag}(2,3)P^{-1}
=\begin{bmatrix}2&1\\0&3\end{bmatrix}.
```

Kuadratnya $\begin{bmatrix}4&5\\0&9\end{bmatrix}$.

Untuk matriks real $2\times2$ dengan dua nilai positif berbeda, ada tepat empat akar kuadrat real. Bukti: jika $C^2=A$, maka $CA=C^3=AC$. Karena setiap ruang eigen $A$ satu dimensi, $C$ mempertahankan kedua garis eigen dan karenanya diagonal pada basis eigen yang sama. Masing-masing entri diagonal $c_i$ memenuhi $c_i^2=\lambda_i$, memberi dua tanda yang bisa dipilih independen.

Untuk nilai yang berulang, kemungkinan akar dapat lebih banyak daripada sekadar pilihan tanda pada basis tetap. Untuk matriks dengan nilai negatif, akar real mungkin ada atau tidak, tergantung struktur. Contoh $-I_2=J^2$, tetapi bilangan real $[-1]$ tidak memiliki akar kuadrat real. Rumus positif di atas bukan klasifikasi umum semua akar matriks.

### Cayley–Hamilton untuk matriks diagonalizable

Teorema **Cayley–Hamilton**, dinamai menurut Arthur Cayley dan William Rowan Hamilton, menyatakan bahwa setiap matriks persegi memenuhi polinomial karakteristiknya sendiri.

Jika

```math
p_A(t)=t^n+c_{n-1}t^{n-1}+\cdots+c_1t+c_0,
```

maka

```math
p_A(A)=A^n+c_{n-1}A^{n-1}+\cdots+c_1A+c_0I=O.
```

Jika $A$ dapat didiagonalisasi, bukti langsung dari rumus polinomial:

```math
p_A(A)=P\operatorname{diag}(p_A(\lambda_1),\ldots,p_A(\lambda_n))P^{-1}=O,
```

karena tiap $\lambda_i$ merupakan akar polinomial karakteristik.

Ini adalah cakupan pembuktian yang diminta pada latihan terakhir R5a §4.3. Tetapi teorema berlaku lebih umum, termasuk matriks yang tidak dapat didiagonalisasi.

### Bukti umum melalui koefisien adjugat

Kita dapat membuktikan teorema penuh menggunakan identitas adjugat yang telah dipelajari.

Untuk matriks $M$, $M\operatorname{adj}M=(\det M)I$. Identitas tersebut berasal dari ekspansi kofaktor dan ortogonalitas kofaktor silang, sehingga berlaku juga jika entri merupakan polinomial.

Ambil variabel skalar formal $t$:

```math
(tI-A)\operatorname{adj}(tI-A)=p_A(t)I.
```

Entri adjugat adalah determinan minor ukuran $n-1$, jadi berderajat paling tinggi $n-1$. Tulis

```math
\operatorname{adj}(tI-A)=C_0+C_1t+\cdots+C_{n-1}t^{n-1}.
```

Di sini $C_j$ adalah matriks koefisien konstan; tidak perlu menganggapnya komutatif dengan $A$.

Tulis $p_A(t)=\sum_{j=0}^n c_jt^j$, dengan $c_n=1$. Bandingkan koefisien dalam identitas di atas.

```math
-AC_0=c_0I,
\qquad C_{j-1}-AC_j=c_jI\ (1\le j\le n-1),
\qquad C_{n-1}=c_nI.
```

Sekarang kalikan persamaan ke-$j$ dengan $A^j$ **dari kiri** untuk setiap $j$, termasuk persamaan pertama dengan $A^0$ dan terakhir dengan $A^n$.

```math
\begin{aligned}
c_0I&=-AC_0,\\
c_1A&=AC_0-A^2C_1,\\
c_2A^2&=A^2C_1-A^3C_2,\\
&\ \vdots\\
c_nA^n&=A^nC_{n-1}.
\end{aligned}
```

Jumlahkan semua persamaan. Ruas kanan saling membatalkan secara berurutan (teleskop), menyisakan nol. Ruas kiri persis $p_A(A)$. Jadi teorema terbukti untuk setiap matriks persegi, tanpa asumsi diagonalisasi.

Untuk ukuran satu, adjugat matriks $1\times1$ didefinisikan sebagai $[1]$ oleh konvensi minor kosong, sehingga argumen tetap berlaku.

Perhatikan mengapa kita tidak sekadar menulis "ganti $t$ dengan $A$" di awal identitas. Koefisien adjugat adalah matriks dan urutan perkalian penting. Perbandingan koefisien dan perkalian kiri secara eksplisit menghindari kesalahan tersebut.

### Contoh matriks defektif

Ambil $A=\begin{bmatrix}2&3\\0&2\end{bmatrix}$. Ia tidak memiliki basis eigen lengkap, tetapi polinomialnya $p_A(t)=(t-2)^2=t^2-4t+4$.

Dengan menghitung $A-2I=\begin{bmatrix}0&3\\0&0\end{bmatrix}$, kuadratnya nol. Maka

```math
p_A(A)=A^2-4A+4I=O.
```

Teorema benar meskipun diagonalisasi gagal.

**Catatan sumber dan batas:** R5a p125 memerlukan rumusan basis eigen bersama, bukan kesamaan seluruh vektor eigen; arah balik telah dibuktikan eksplisit. Soal ukuran minimum pada p121 memerlukan matriks real; jawaban kompleks berbeda. Pada p123, skalar pengali kolom diagonalizing matrix harus bukan nol. Latihan Cayley–Hamilton p128 hanya meminta kasus diagonalizable, sedangkan bukti umum adjugat telah diberikan dengan urutan perkalian yang sah. Pembahasan limit di sini membuktikan kecukupan untuk matriks diagonalizable; teori umum matriks defektif tidak diasumsikan selesai.

## Latihan bertingkat

### A — Basis lengkap dan multiplicity

1. Dalam medan real: jika matriks $3\times3$ memiliki tiga nilai eigen berbeda, apakah basis eigen lengkap dijamin?
2. Buktikan bahwa dua vektor eigen tak nol dengan nilai berbeda tidak dapat saling kelipatan.
3. Untuk $\begin{bmatrix}2&3\\0&5\end{bmatrix}$, tentukan basis eigen lengkap.
4. Untuk $\begin{bmatrix}2&3\\0&2\end{bmatrix}$, apakah basis lengkap ada?
5. Apakah $I_4$ mempunyai basis eigen lengkap walaupun hanya satu nilai eigen berbeda?
6. Untuk $\begin{bmatrix}1&2&0\\0&1&0\\0&0&3\end{bmatrix}$, cari dimensi setiap ruang eigen dan tentukan kelengkapan.
7. Untuk matriks semua satu ukuran tiga, tentukan basis eigen lengkap.
8. Matriks berukuran tiga mempunyai satu nilai eigen dengan multiplicity aljabar tiga. Apakah ia otomatis diagonalizable?
9. Buktikan bahwa gabungan basis dua ruang eigen berbeda independen.
10. Jika matriks $5\times5$ mempunyai nilai eigen dengan multiplicity aljabar tiga dan dua, sedangkan multiplicity geometri dua dan dua, apakah dapat didiagonalisasi?

### B — Kompleks dan rotasi

11. Tentukan konjugat dan modulus $2-5i$.
12. Tentukan konjugat dan modulus $-6i$.
13. Tentukan konjugat dan modulus $-4$.
14. Tentukan konjugat dan modulus $\cos(\pi/3)+i\sin(\pi/3)$.
15. Tentukan konjugat dan modulus $e^{i\theta}$ untuk $\theta$ real.
16. Cari nilai dan ruang eigen kompleks $\begin{bmatrix}1&-2\\2&1\end{bmatrix}$.
17. Cari nilai dan ruang eigen kompleks $\begin{bmatrix}3&2&0\\-2&3&0\\0&0&-1\end{bmatrix}$.
18. Tentukan nilai eigen real dan kompleks rotasi sudut $\pi/2$.
19. Tentukan nilai eigen dan basis eigen real rotasi sudut $\pi$.
20. Matriks $2\times2$ real mempunyai trace empat dan determinan lima. Tentukan nilai eigen kompleks.
21. Mengapa matriks real ukuran lima harus memiliki sedikitnya satu nilai eigen real?
22. Cari ukuran minimum matriks real $A$ agar $A^2$ memiliki nilai eigen $-4$ dan $-9$. Bagaimana jika entri kompleks?

### C — Diagonalisasi

23. Diagonalisasikan $\begin{bmatrix}3&1\\1&3\end{bmatrix}$, verifikasi $AP=PD$.
24. Apakah $\begin{bmatrix}1&4\\0&1\end{bmatrix}$ dapat didiagonalisasi?
25. Diagonalisasikan $\operatorname{diag}(2,-3,0)$.
26. Diagonalisasikan $\begin{bmatrix}1&0&0\\0&2&1\\0&1&2\end{bmatrix}$.
27. Apakah $\begin{bmatrix}3&1&0\\0&3&1\\0&0&3\end{bmatrix}$ dapat didiagonalisasi?
28. Dalam latihan 23, tukar kolom $P$. Bagaimana $D$ harus berubah?
29. Mengapa mengalikan kolom eigen dengan nol tidak sah?
30. Jika $P^{-1}AP=D$, buktikan setiap kolom $P$ adalah vektor eigen $A$.
31. Apakah rotasi $\pi/3$ diagonalizable di real? Di kompleks?

### D — Simultan

32. Buktikan jika $A=PD_AP^{-1}$ dan $B=PD_BP^{-1}$ dengan kedua $D$ diagonal, maka $AB=BA$.
33. Jika $AB=BA$, buktikan ruang eigen $A$ invarian terhadap $B$.
34. Berikan dua matriks komutatif diagonalizable yang tidak mempunyai seluruh himpunan vektor eigen identik.
35. Berikan dua matriks komutatif yang tidak dapat didiagonalisasi simultan karena salah satunya defektif.
36. Misalkan $A=\operatorname{diag}(1,2)$ dan $AB=BA$ untuk $B=\begin{bmatrix}a&b\\c&d\end{bmatrix}$. Buktikan $b=c=0$.
37. Jelaskan mengapa proyektor polinomial $q_j(B)$ mempertahankan ruang eigen $A$ jika $A,B$ komutatif.

### E — Pangkat, limit, akar, dan Cayley–Hamilton

38. Hitung $A^{51}$ dan $A^{52}$ untuk $A=\begin{bmatrix}1&4\\0&-1\end{bmatrix}$.
39. Buktikan $\begin{bmatrix}4&3\\-4&-3\end{bmatrix}$ idempoten, lalu tentukan pangkat positif sembarang.
40. Bila $A$ berukuran tiga memiliki nilai eigen $0,-1,1$, tentukan $A^9$.
41. Bila $A$ memiliki empat nilai berbeda $i,-i,1,-1$ dan berukuran empat, tentukan $A^{400}$ dan $A^{403}$.
42. Untuk $T=\begin{bmatrix}2&3\\0&5\end{bmatrix}$, hitung $T^3$ melalui rumus keluarga khusus.
43. Untuk $T=\begin{bmatrix}4&0\\0&4\end{bmatrix}$, hitung $T^5$ dengan rumus saat kedua nilai sama.
44. Jika $A$ diagonalizable dan mempunyai nilai eigen $1/2,-1/3,0$, tentukan limit $A^k$.
45. Jika matriks mempunyai nilai eigen $-1$, apakah $A^k$ dapat menuju matriks nol?
46. Untuk $A=P\operatorname{diag}(2,4)P^{-1}$ dan $q(t)=3t^2-2t+1$, nyatakan $q(A)$.
47. Cari akar kuadrat positif pada basis eigen untuk $\begin{bmatrix}9&7\\0&16\end{bmatrix}$.
48. Berapa banyak akar kuadrat real untuk matriks $2\times2$ dengan nilai eigen positif berbeda?
49. Gunakan Cayley–Hamilton untuk menunjukkan $A^2-4A+3I=O$ jika matriks diagonalizable $A$ berukuran dua memiliki nilai eigen satu dan tiga.
50. Verifikasi Cayley–Hamilton untuk $\begin{bmatrix}3&2\\0&3\end{bmatrix}$ yang defektif.
51. Buktikan bahwa setiap matriks idempoten memiliki basis eigen lengkap.
52. Jika $A^k\to O$ dan $Ax=\lambda x$ dengan $x\ne0$, buktikan $|\lambda|\lt 1$.

## Evaluasi mandiri

E1. Buktikan independensi untuk $k$ vektor eigen dengan nilai berbeda melalui induksi menggunakan $A-\lambda_kI$.

E2. Cari basis eigen dan diagonalisasi $\begin{bmatrix}4&2\\1&3\end{bmatrix}$, lalu verifikasi $AP=PD$.

E3. Untuk $\begin{bmatrix}3&0&0\\0&3&2\\0&0&3\end{bmatrix}$, apakah basis eigen lengkap ada? Jelaskan dengan multiplicity.

E4. Tentukan nilai eigen dan basis eigen kompleks dari rotasi $\pi/4$, serta jelaskan kegagalan diagonalisasi real.

E5. Tentukan ukuran minimum matriks real $A$ jika $A^2$ memiliki nilai $-1,-16$, dan berikan contoh matriks yang mencapai minimum.

E6. Buktikan arah komutativitas menuju basis bersama bagi dua matriks diagonalizable di medan yang sama.

E7. Untuk $T=\begin{bmatrix}1/2&1/4\\0&-1/2\end{bmatrix}$, tentukan $T^{20}$ dan limit pangkatnya.

E8. Untuk $A=P\operatorname{diag}(4,25)P^{-1}$, tuliskan seluruh akar kuadrat real jika $A$ real dan $P$ real invertibel; buktikan tidak ada akar lain.

E9. Buktikan Cayley–Hamilton pada matriks diagonalizable, lalu jelaskan mengapa bukti itu belum cukup untuk matriks defektif.

E10. Gunakan identitas $(tI-A)\operatorname{adj}(tI-A)=p_A(t)I$ dan koefisien formal untuk membuktikan Cayley–Hamilton umum.

## Pembahasan latihan

### A

1. Ya. Tiga vektor eigen dengan nilai real berbeda independen dan membentuk basis $\mathbb R^3$.
2. Jika $u_2=cu_1$ dengan $c\ne0$, $Au_2=c\lambda_1u_1=\lambda_1u_2$ sekaligus $\lambda_2u_2$. Selisih nilai bukan nol, sehingga memaksa $u_2=0$, kontradiksi.
3. Nilai dua dan lima. Untuk dua, $x_2=0$ sehingga basis $e_1$. Untuk lima, $-3x_1+3x_2=0$ sehingga $(1,1)^T$. Kedua vektor membentuk basis.
4. Tidak. Hanya nilai dua dengan multiplicity aljabar dua. Kernel $A-2I$ memaksa $x_2=0$, dimensi satu.
5. Ya, setiap vektor tak nol adalah vektor eigen nilai satu. Basis standar cukup.
6. Nilai satu memiliki dimensi satu karena $x_2=x_3=0$. Nilai tiga memiliki dimensi satu karena $x_2=x_1=0$. Total dua, tidak lengkap.
7. Matriks semua satu $J$ mengirim $x$ menjadi $(s,s,s)^T$, $s=x_1+x_2+x_3$. Basis ruang eigen nol: $(1,-1,0)^T,(1,0,-1)^T$. Basis ruang eigen tiga: $(1,1,1)^T$. Gabungan independen dan lengkap.
8. Tidak. Diagonalizabilitas memerlukan ruang eigen berdimensi tiga; matriks segitiga dengan entri atas diagonal bukan nol dapat gagal.
9. Kelompokkan hubungan linear menjadi $v+w=0$, dengan $v,w$ berada pada ruang eigen berbeda. Jumlah langsung memaksa keduanya nol, dan independensi masing-masing basis meniadakan semua koefisien.
10. Tidak, total dimensi ruang eigen empat, kurang dari lima.

### B

11. Konjugat $2+5i$, modulus $\sqrt{29}$.
12. Konjugat $6i$, modulus enam.
13. Konjugat $-4$, modulus empat.
14. Konjugat $\cos(\pi/3)-i\sin(\pi/3)$, modulus satu.
15. Konjugat $e^{-i\theta}$, modulus satu.
16. Polinomial $(t-1)^2+4$, nilai $1\pm2i$. Untuk plus, basis $(1,-i)^T$; untuk minus, $(1,i)^T$.
17. Blok rotasi-skala memiliki nilai $3\pm2i$, dan blok terakhir minus satu. Untuk $3+2i$, basis $(1,i,0)^T$; konjugatnya $(1,-i,0)^T$ untuk $3-2i$. Untuk minus satu, basis $e_3$.
18. Tidak ada nilai real; nilai kompleks $i,-i$.
19. $R_\pi=-I_2$, nilai minus satu dengan ruang eigen seluruh $\mathbb R^2$; basis standar.
20. $t^2-4t+5=(t-2)^2+1$, akar $2\pm i$.
21. Polinomial karakteristik real derajat lima; akar nonreal berpasangan, menyumbang jumlah genap. Maka sedikitnya satu akar real.
22. Real: perlu nilai $2i,-2i,3i,-3i$, sehingga minimum empat. Contoh blok $\operatorname{diag}(2J,3J)$ untuk $J^2=-I_2$. Kompleks: dua cukup dengan $\operatorname{diag}(2i,3i)$.

### C

23. Nilai dua dengan $(1,-1)^T$, nilai empat dengan $(1,1)^T$. Ambil $P=\begin{bmatrix}1&1\\-1&1\end{bmatrix}$, $D=\operatorname{diag}(2,4)$. Perkalian $AP=\begin{bmatrix}2&4\\-2&4\end{bmatrix}=PD$.
24. Tidak; nilai satu berulang dan ruang eigen hanya span $e_1$.
25. Ambil $P=I_3$, $D=A$, sehingga $AP=PD$.
26. Nilai satu berulang: $e_1,(0,1,-1)^T$ adalah basis ruang eigen satu. Nilai tiga: $(0,1,1)^T$. Ambil ketiganya berurutan sebagai kolom $P$, $D=\operatorname{diag}(1,1,3)$. Masing-masing kolom memenuhi persamaan, sehingga $AP=PD$.
27. Tidak; satu nilai tiga multiplicity aljabar tiga. Kernel $A-3I$ memberi $x_2=x_3=0$, dimensi satu.
28. Ubah diagonal dari $(2,4)$ menjadi $(4,2)$ agar pasangan kolom-nilai tetap sesuai.
29. Kolom menjadi vektor nol, bukan vektor eigen, dan $P$ menjadi singular.
30. Kalikan kiri dengan $P$ untuk mendapat $AP=PD$. Kolom ke-$j$ memenuhi $Au_j=\lambda_ju_j$. Karena $P$ invertibel, semua kolom tak nol dan independen.
31. Tidak di real karena tidak ada nilai real; ya di kompleks karena dua nilai berbeda $e^{\pm i\pi/3}$.

### D

32. $AB=PD_AD_BP^{-1}$ dan $BA=PD_BD_AP^{-1}$; matriks diagonal komutatif.
33. Jika $Av=\lambda v$, maka $A(Bv)=BAv=\lambda Bv$. Jadi $Bv$ tetap berada di ruang eigen, termasuk bila nol.
34. $I_2$ dan $\operatorname{diag}(1,2)$. Semua vektor tak nol menjadi vektor eigen identitas, tetapi tidak semua menjadi vektor eigen diagonal tersebut.
35. $I_2$ dan $\begin{bmatrix}1&1\\0&1\end{bmatrix}$. Matriks kedua tidak dapat didiagonalisasi.
36. $AB=\begin{bmatrix}a&b\\2c&2d\end{bmatrix}$, $BA=\begin{bmatrix}a&2b\\c&2d\end{bmatrix}$. Kesamaan memberi $b=2b$ dan $2c=c$, sehingga $b=c=0$.
37. Ruang eigen $A$ dipertahankan oleh $B$, sehingga oleh semua pangkatnya. Kombinasi linear dari pangkat juga mempertahankannya. $q_j(B)$ adalah polinomial, sehingga berlaku.

### E

38. Nilai $1,-1$ berbeda. Pangkat 51 ganjil, jadi $A^{51}=A$. Pangkat 52 genap, jadi $I_2$.
39. Perkalian memberi $\begin{bmatrix}16-12&12-9\\-16+12&-12+9\end{bmatrix}=\begin{bmatrix}4&3\\-4&-3\end{bmatrix}=A$. Maka $A^k=A$ untuk $k\ge1$.
40. Nilai berbeda memberi diagonal lengkap; pangkat sembilan mengembalikan ketiga nilai awal. Jadi $A^9=A$.
41. Karena masing-masing nilai berpangkat empat menjadi satu, $A^{400}=I$ dan $A^{403}=A^3$.
42. Bentuk khusus $b-a=5-2=3$. Maka $T^3=\begin{bmatrix}8&125-8\\0&125\end{bmatrix}=\begin{bmatrix}8&117\\0&125\end{bmatrix}$.
43. $T^5=4^5I_2=1024I_2$.
44. Semua modulus kurang dari satu, maka limit komponen nol.
45. Tidak. Untuk vektor eigen nilai minus satu, $A^kx=(-1)^kx$ tidak menuju nol.
46. $q(2)=12-4+1=9$ dan $q(4)=48-8+1=41$. Jadi $q(A)=P\operatorname{diag}(9,41)P^{-1}$.
47. Matriks memiliki bentuk $a=9,b=16,b-a=7$. Gunakan basis $P=\begin{bmatrix}1&1\\0&1\end{bmatrix}$. Akar positif diagonal $3,4$ memberi $\begin{bmatrix}3&1\\0&4\end{bmatrix}$, yang kuadratnya $\begin{bmatrix}9&7\\0&16\end{bmatrix}$.
48. Tepat empat. Setiap akar komutatif dengan kuadratnya dan karena dua ruang eigen satu dimensi, ia diagonal dalam basis eigen yang sama. Setiap entri diagonal memiliki dua pilihan tanda.
49. Polinomial $(t-1)(t-3)=t^2-4t+3$. Karena tiap nilai memenuhi polinomial, $p_A(A)=P O P^{-1}=O$.
50. $A-3I=\begin{bmatrix}0&2\\0&0\end{bmatrix}$, kuadratnya nol. Maka $A^2-6A+9I=O$, polinomial karakteristik dievaluasi pada matriks.
51. Jika $A^2=A$, tiap $x=Ax+(x-Ax)$. Bagian pertama memenuhi $A(Ax)=Ax$ dan kedua $A(x-Ax)=0$. Ruang total jumlah langsung $E_1\oplus E_0$, sehingga gabungan basisnya lengkap.
52. $A^kx=\lambda^kx\to0$ akibat limit komponen. Pilih satu komponen $x_j\ne0$, sehingga $|\lambda|^k|x_j|\to0$. Ini terjadi hanya bila $|\lambda|\lt 1$.

## Pembahasan evaluasi

E1. Kasus satu benar karena vektor tak nol. Untuk hubungan $\sum_{j=1}^kc_ju_j=0$, terapkan $A-\lambda_kI$. Suku terakhir hilang; independensi $k-1$ vektor sebelumnya memberi $c_j(\lambda_j-\lambda_k)=0$ untuk semua $j\lt k$. Selisih tak nol, sehingga koefisien itu nol; hubungan asal memaksa $c_k=0$. Induksi selesai.

E2. Polinomial $(t-2)(t-5)$. Basis eigen nilai dua $(-1,1)^T$, nilai lima $(2,1)^T$. Ambil $P=\begin{bmatrix}-1&2\\1&1\end{bmatrix}$, $D=\operatorname{diag}(2,5)$. $AP=\begin{bmatrix}-2&10\\2&5\end{bmatrix}=PD$. Determinan $P=-3$ bukan nol.

E3. Polinomial $(t-3)^3$, multiplicity aljabar tiga. Kernel $A-3I$ hanya memberi $x_3=0$, sehingga $x_1,x_2$ bebas dan multiplicity geometri dua. Basis lengkap tidak ada.

E4. Nilai $\sqrt2/2\pm i\sqrt2/2$. Vektor eigen untuk plus adalah $(1,-i)^T$, untuk minus $(1,i)^T$. Keduanya independen dan membentuk basis kompleks. Karena tidak ada nilai real, tidak ada basis eigen real.

E5. $A^2+I=(A-iI)(A+iI)$ singular, maka $i$ atau $-i$ adalah nilai eigen $A$, dan konjugasi memberi keduanya. Demikian juga $A^2+16I$ singular, memberi $\pm4i$. Empat nilai berbeda memaksa ukuran minimum empat. Contoh $\operatorname{diag}(J,4J)$ untuk $J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$.

E6. Komutativitas memberi invariansi $E_\lambda(A)$ terhadap $B$. Ambil nilai berbeda $\mu_j$ dari $B$, dan polinomial $q_j$ yang bernilai satu di $\mu_j$ serta nol di nilai lain. Karena $B$ diagonalizable, $q_j(B)$ memproyeksikan ke $E_{\mu_j}(B)$ dan jumlah proyektor identitas. Setiap ruang $E_\lambda(A)$ dipertahankan oleh $q_j(B)$, sehingga terurai menjadi jumlah langsung perpotongan ruang eigen. Pilih basis perpotongan, gabungkan untuk setiap $\lambda$. Karena $A$ juga diagonalizable, gabungan itu basis seluruh ruang yang menjadi basis eigen bersama.

E7. Nilai $\pm1/2$ berbeda, sehingga diagonalizable. Pangkat dua puluh kedua nilainya sama $2^{-20}$, sehingga $T^{20}=2^{-20}I_2$. Karena kedua modulus $1/2\lt 1$, limit pangkat nol.

E8. $C=P\operatorname{diag}(\pm2,\pm5)P^{-1}$ dengan tanda independen. Kuadrat setiap pilihan sama dengan $A$. Jika ada akar $C$ lain, ia harus komutatif dengan $A=C^2$. Karena dua nilai eigen berbeda, ruang eigen satu dimensi dipertahankan, maka $C$ diagonal pada basis tersebut. Kedua entri diagonal menyelesaikan $c_1^2=4,c_2^2=25$ dan hanya memiliki pilihan tadi.

E9. Jika $A=PDP^{-1}$, maka $p_A(A)=Pp_A(D)P^{-1}$; setiap entri diagonal $p_A(\lambda_i)=0$. Matriks defektif tidak memiliki representasi diagonal dengan $P$ invertibel, sehingga argumen ini tidak berlaku padanya. Diperlukan bukti umum.

E10. Tulis $\operatorname{adj}(tI-A)=\sum_{j=0}^{n-1}C_jt^j$ dan $p_A(t)=\sum_{j=0}^n c_jt^j$. Perbandingan koefisien memberi $-AC_0=c_0I$, $C_{j-1}-AC_j=c_jI$ untuk $1\le j\le n-1$, dan $C_{n-1}=c_nI$. Kalikan persamaan ke-$j$ dengan $A^j$ dari kiri, lalu jumlahkan. Suku $A^jC_{j-1}$ saling membatalkan dengan $-A^jC_{j-1}$ pada persamaan sebelumnya; hasilnya $\sum_jc_jA^j=O$.

## Cek penguasaan

Sebelum lanjut, jelaskan mengapa nilai eigen berulang tidak otomatis menghalangi diagonalisasi. Periksa syarat medan real atau kompleks sebelum mengklaim suatu basis lengkap. Pastikan kolom $P$ selalu berpasangan dengan entri diagonal $D$ yang benar.

Untuk aplikasi pangkat dan akar, bedakan rumus yang memerlukan basis eigen lengkap dari teorema Cayley–Hamilton yang tidak memerlukan asumsi tersebut. Ulangi E6 dan E10 untuk menguatkan dua bukti terpenting bagian ini.
