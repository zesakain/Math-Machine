# Bab 12.1 A — Bentuk normal Jordan dan vektor eigen tergeneralisasi

Diagonalisasi memerlukan basis yang seluruh anggotanya merupakan vektor eigen. Namun ada matriks yang tidak memenuhi syarat tersebut. Apakah kita masih bisa menemukan basis yang membuat matriksnya sederhana?

Jawabannya adalah ya, jika polinomial karakteristik terurai menjadi faktor linear pada medan yang digunakan. Kita mengganti basis eigen dengan basis yang tersusun dari rantai-rantai vektor eigen tergeneralisasi.

**Rujukan utama:** R5b, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi lengkap 20 Agustus 2023, [naskah penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), §6.4 halaman cetak 214–228 (PDF fisik 220–234), serta §6.6 halaman 244–253 untuk konteks pangkat dan iterasi. Bagian rantai, blok Jordan, pangkat, dan stabilitas telah diperiksa melalui teks PDF. Persamaan diferensial, matriks fundamental, proses Markov, dan iterasi Jacobi memiliki bagian aplikasi tersendiri. Contoh, bukti lengkap keberadaan Jordan, dan latihan berikut disusun mandiri.

## LA12.01 — Vektor eigen tergeneralisasi dan rantai Jordan

### Mengapa vektor eigen tidak cukup?

Ambil

```math
A=\begin{bmatrix}2&1\\0&2\end{bmatrix}.
```

Polinomial karakteristiknya $(t-2)^2$. Nilai eigen dua memiliki multiplicity aljabar dua.

Tetapi penyelesaian $(A-2I)x=0$ memberi $x_2=0$. Ruang eigen hanya berdimensi satu, dengan basis $e_1=(1,0)^T$. Kita membutuhkan dua vektor independen untuk membuat basis $\mathbb R^2$, sehingga diagonalisasi gagal.

Perhatikan bahwa

```math
(A-2I)e_2=e_1,\qquad (A-2I)e_1=0.
```

Vektor $e_2$ bukan vektor eigen, tetapi setelah dikenai $A-2I$ sekali, ia berubah menjadi vektor eigen. Setelah dua kali, ia menjadi nol.

Inilah ide dasar **vektor eigen tergeneralisasi** (*generalized eigenvector*).

### Definisi tingkat

Untuk nilai eigen $\lambda$ dari $A$, tetapkan $N_\lambda=A-\lambda I$.

Vektor tak nol $w$ disebut vektor eigen tergeneralisasi tingkat $s$ jika

```math
N_\lambda^s w=0,\qquad N_\lambda^{s-1}w\ne0,
\quad s\ge1.
```

R5b menyebut $s$ sebagai rank vektor tergeneralisasi. Kita memakai istilah tingkat atau orde agar tidak tercampur dengan rank matriks.

Jika $s=1$, definisi memberi $N_\lambda w=0$ dan $w\ne0$, yaitu vektor eigen biasa.

Jika $s=2$, $w$ tidak berada dalam kernel $N_\lambda$, tetapi berada dalam kernel $N_\lambda^2$.

Istilah "tergeneralisasi" berarti memperluas definisi lama: vektor eigen biasa adalah kasus tingkat satu. Ini berbeda dari **masalah nilai eigen tergeneralisasi** $Ax=\lambda Bx$ yang muncul pada dua bentuk kuadrat. Yang pertama berkaitan dengan pangkat $A-\lambda I$; yang kedua berkaitan dengan sepasang operator atau matriks.

### Rantai dari satu vektor tingkat tinggi

Jika $w_s$ adalah vektor tingkat $s$, definisikan

```math
w_j=N_\lambda^{s-j}w_s,\qquad j=1,\ldots,s.
```

Maka

```math
N_\lambda w_1=0,\qquad N_\lambda w_j=w_{j-1}\quad(j\ge2).
```

Daftar $(w_1,\ldots,w_s)$ disebut rantai Jordan. Kita selalu menulis vektor eigen biasa terlebih dahulu dan vektor tertinggi terakhir. Kata **Jordan** merujuk pada Camille Jordan, yang namanya digunakan untuk bentuk normal matriks ini.

Setiap $w_j$ memiliki tingkat tepat $j$, karena $N_\lambda^j w_j=N_\lambda^s w_s=0$ dan $N_\lambda^{j-1}w_j=N_\lambda^{s-1}w_s=w_1\ne0$.

### Bukti independensi rantai

Ambil hubungan linear

```math
c_1w_1+\cdots+c_sw_s=0.
```

Terapkan $N_\lambda^{s-1}$ pada kedua ruas. Suku $w_1,\ldots,w_{s-1}$ hilang, sedangkan suku terakhir menjadi $c_sw_1$.

Karena $w_1\ne0$, maka $c_s=0$. Terapkan $N_\lambda^{s-2}$ pada hubungan yang tersisa untuk mendapatkan $c_{s-1}=0$.

Ulangi menurun sampai $c_1=0$. Jadi setiap rantai Jordan independen.

Lebih lanjut, beberapa rantai untuk nilai eigen sama independen secara bersama jika vektor pertama dari masing-masing rantai independen. Untuk membuktikan, andaikan ada hubungan nontrivial antara semua anggota rantai. Ambil indeks tingkat terbesar $j$ yang memiliki koefisien tak nol. Terapkan $N_\lambda^{j-1}$; semua tingkat lebih rendah hilang, dan sisa merupakan kombinasi nontrivial vektor pertama dari rantai-rantai yang bersangkutan. Ini bertentangan dengan independensi vektor pertama.

Hasil ini menjamin independensi, tetapi belum menjamin bahwa semua rantai yang dipilih mencakup seluruh ruang.

### Contoh rantai dalam basis yang bukan standar

Ambil

```math
A=\begin{bmatrix}4&2&0\\0&4&3\\0&0&4\end{bmatrix},\qquad
N=A-4I=\begin{bmatrix}0&2&0\\0&0&3\\0&0&0\end{bmatrix}.
```

Hitung $N^2=\begin{bmatrix}0&0&6\\0&0&0\\0&0&0\end{bmatrix}$ dan $N^3=O$.

Pilih $w_3=e_3$. Maka $w_2=Ne_3=3e_2$ dan $w_1=Nw_2=6e_1$. Semua tak nol, memenuhi relasi rantai, dan independen.

Bentuk matriks perubahan basis $P=[\,6e_1\ \ 3e_2\ \ e_3\,]$.

```math
Aw_1=4w_1,\qquad
Aw_2=4w_2+w_1,\qquad
Aw_3=4w_3+w_2.
```

Karena itu

```math
P^{-1}AP=\begin{bmatrix}4&1&0\\0&4&1\\0&0&4\end{bmatrix}.
```

Koefisien dua dan tiga yang semula muncul pada matriks telah berubah menjadi satu melalui pilihan basis yang cocok. Ini bukan sekadar diagonalisasi yang gagal, melainkan penyederhanaan yang lain.

### Mengapa pemilihan rantai sembarang dapat gagal?

Kita dapat mencoba memulai dari vektor eigen $w_1$ lalu menyelesaikan $N_\lambda w_2=w_1$. Namun persamaan mungkin tidak konsisten; jika konsisten, solusi tidak unik. Bahkan pilihan solusi yang sah dapat mencegah perpanjangan rantai.

Misalkan $N=J_2(0)\oplus J_1(0)$, yakni $Ne_2=e_1$ dan $Ne_1=Ne_3=0$. Ruang eigen nol adalah span $\{e_1,e_3\}$.

Pilih basis ruang eigen yang juga sah: $u_1=e_1+e_3$, $u_2=e_3$. Keduanya independen, tetapi tidak satu pun berada di $\operatorname{im}N=\operatorname{Span}\{e_1\}$. Maka tidak satu pun dapat mempunyai pendahulu $w_2$ dengan $Nw_2=u_i$.

Rantai-rantai tersebut masing-masing panjang satu, total dua, padahal ruang berdimensi tiga. Pemilihan basis eigen sembarang gagal.

Pilihan preimage sembarang juga dapat gagal. Misalkan $N=J_3(0)\oplus J_1(0)$ dengan $Ne_3=e_2$, $Ne_2=e_1$, $Ne_1=Ne_4=0$.

Mulai dari $w_1=e_1$. Vektor $w_2=e_2+e_4$ memenuhi $Nw_2=e_1$, tetapi $w_2\notin\operatorname{im}N=\operatorname{Span}\{e_1,e_2\}$. Maka rantai tidak dapat diteruskan. Jika memilih $w_2=e_2$, ia dapat dilanjutkan dengan $w_3=e_3$.

R5b proposisi p220 perlu hipotesis kompatibilitas tambahan dalam pemilihan basis dan rantai. Bukti berikut memperbaikinya menggunakan filtrasi kernel sehingga kita tidak perlu menebak preimage.

## LA12.02 — Ruang eigen tergeneralisasi dan dekomposisi primer

### Filtrasi kernel

Untuk satu nilai eigen $\lambda$, definisikan

```math
K_j=\ker(A-\lambda I)^j,\qquad K_0=\{0\}.
```

Karena $N_\lambda^jx=0$ mengakibatkan $N_\lambda^{j+1}x=0$, kita memiliki rantai inklusi

```math
K_0\subseteq K_1\subseteq K_2\subseteq\cdots.
```

Urutan ruang bagian yang meningkat ini disebut **filtrasi**, dari gagasan penyaringan bertingkat. Tingkat-kernel menunjukkan berapa kali operasi $N_\lambda$ diperlukan untuk membunuh suatu vektor.

Ruang $K_1$ adalah ruang eigen biasa. Vektor yang termasuk $K_j$ tetapi tidak termasuk $K_{j-1}$ memiliki tingkat tepat $j$.

Karena dimensi tidak melebihi $n$, urutan ini harus stabil. Jika $K_j=K_{j+1}$, maka $K_{j+2}=K_{j+1}$. Buktinya: untuk $x\in K_{j+2}$, kita memiliki $N_\lambda x\in K_{j+1}=K_j$, sehingga $N_\lambda^{j+1}x=0$, jadi $x\in K_{j+1}$.

Ulangi untuk semua tingkat berikutnya. Maka $K_n=K_{n+1}=\cdots$. Ruang stabil $G_\lambda=K_n$ disebut ruang eigen tergeneralisasi.

Ia invarian terhadap $A$, karena $A$ komutatif dengan $A-\lambda I$ dan semua pangkatnya. Jika $N_\lambda^j x=0$, maka $N_\lambda^j Ax=AN_\lambda^j x=0$.

### Perlu syarat polinomial terurai

Misalkan $F$ merupakan medan yang memungkinkan semua faktor linear dari polinomial karakteristik, misalnya $\mathbb C$. Tulis

```math
p_A(t)=\prod_{i=1}^k(t-\lambda_i)^{m_i},
```

dengan nilai $\lambda_i$ berbeda dan multiplicity aljabar $m_i$.

Definisikan $f_i(t)=(t-\lambda_i)^{m_i}$ dan $g_i(t)=p_A(t)/f_i(t)$.

Polinomial $f_i,g_i$ koprima: mereka tidak mempunyai faktor nonkonstan bersama, karena kumpulan akar keduanya berbeda.

Untuk polinomial koprima, identitas Bézout (dari algoritma Euclid polinomial) memberikan polinomial $h_i,k_i$ sehingga

```math
h_i(t)g_i(t)+k_i(t)f_i(t)=1.
```

Nama Bézout merujuk pada Étienne Bézout. Identitas ini adalah analog dari identitas gcd untuk bilangan bulat: dua objek koprima mempunyai kombinasi linear yang menghasilkan satu.

Definisikan $e_i(t)=h_i(t)g_i(t)$. Maka $e_i(t)\equiv1$ modulo $f_i(t)$ dan $e_i(t)$ merupakan kelipatan dari $f_j(t)$ untuk setiap $j\ne i$.

Karena semua $f_i$ saling koprima, polinomial $\sum_i e_i(t)-1$ habis dibagi oleh produk seluruh $f_i$, yaitu $p_A(t)$. Hal ini merupakan akibat identitas Bézout: jika polinomial dibagi oleh dua faktor koprima, ia dibagi oleh produknya; lakukan secara berulang.

Teorema Cayley–Hamilton memberi $p_A(A)=O$. Evaluasi identitas polinomial pada $A$ untuk memperoleh

```math
\sum_i e_i(A)=I.
```

### Dekomposisi ruang total

Definisikan $W_i=\ker f_i(A)=\ker(A-\lambda_iI)^{m_i}$.

Untuk sembarang $x$, $f_i(A)e_i(A)x=0$ karena $f_i(t)e_i(t)=h_i(t)p_A(t)$. Jadi $e_i(A)x\in W_i$. Dari identitas jumlah,

```math
x=\sum_i e_i(A)x.
```

Ini menunjukkan seluruh ruang merupakan jumlah $W_1+\cdots+W_k$.

Jika $w\in W_i$, identitas $e_i=1-k_if_i$ memberi $e_i(A)w=w$. Jika $w\in W_j$ dengan $j\ne i$, $e_i$ kelipatan $f_j$, sehingga $e_i(A)w=0$.

Sekarang jika $\sum_i w_i=0$ dengan $w_i\in W_i$, terapkan $e_j(A)$; hasilnya $w_j=0$. Ini berlaku untuk semua $j$, sehingga jumlah tersebut langsung:

```math
F^n=W_1\oplus W_2\oplus\cdots\oplus W_k.
```

Inilah **dekomposisi primer** (*primary decomposition*), yakni menguraikan ruang berdasarkan faktor-faktor pangkat linear yang koprima. Operator $e_i(A)$ merupakan proyektor algebraik pada komponen $W_i$. Mereka tidak harus ortogonal terhadap hasil kali dalam.

Pada ruang $W_i$, restriksi $N_i=A-\lambda_iI$ nilpoten karena $N_i^{m_i}=0$ di ruang tersebut.

### Ukuran setiap ruang primer

Pada $W_i$, operator $A$ mempunyai bentuk $\lambda_i I+N_i$, dengan $N_i$ nilpoten.

Jika $\mu\ne\lambda_i$, operator $A-\mu I$ pada $W_i$ invertibel, karena ia sama dengan $(\lambda_i-\mu)I+N_i$ dan dapat dibalik melalui jumlah geometric berhingga dari pangkat nilpoten (LA02.12). Maka tidak ada nilai eigen lain pada restriksi tersebut.

Restriksi $N_i$ nilpoten dapat dibuat segitiga melalui basis rantai yang akan dibuktikan segera pada LA12.03. Alternatifnya, polinomial karakteristik restriksi, jika diperiksa di medan pemisah, hanya memiliki akar $\lambda_i$ dan berderajat $\dim W_i$, jadi sama dengan $(t-\lambda_i)^{\dim W_i}$.

Dengan basis yang menggabungkan basis setiap $W_i$, operator $A$ blok diagonal karena semua $W_i$ invarian. Polinomial karakteristik $A$ merupakan produk polinomial karakteristik restriksi.

Bandingkan multiplicity akar $\lambda_i$; kita mendapatkan

```math
\dim W_i=m_i.
```

Selain itu $N_\lambda$ pada setiap $W_j$ dengan $j\ne i$ invertibel menurut argumen jumlah geometri tadi. Maka tidak ada vektor tak nol dari komponen lain yang dapat dibunuh oleh pangkat $A-\lambda_iI$. Akibatnya $W_i=G_{\lambda_i}=K_n$.

Jadi, setelah dekomposisi primer, masalah keberadaan Jordan cukup diselesaikan untuk operator nilpoten pada masing-masing ruang primer.

### Contoh dekomposisi dengan dua akar

Ambil

```math
A=\begin{bmatrix}1&2&0\\0&1&0\\0&0&3\end{bmatrix}.
```

Polinomial $(t-1)^2(t-3)$.

Untuk nilai satu, $(A-I)^2=\operatorname{diag}(0,0,4)$, sehingga $W_1=\operatorname{Span}\{e_1,e_2\}$. Untuk nilai tiga, $\ker(A-3I)=\operatorname{Span}\{e_3\}$.

Ruang total adalah jumlah langsung kedua ruang. Operator $A$ pada $W_1$ berbentuk $\lambda I$ ditambah bagian nilpoten, sedangkan pada $W_3$ hanya perkalian skalar tiga.

Proyektor ke $W_1$ dapat diperoleh dari polinomial $e_1(t)=1-(t-1)^2/4$, karena modulo $(t-1)^2$ nilainya satu dan pada $t=3$ nilainya nol.

Proyektor ke $W_3$ adalah $e_3(t)=(t-1)^2/4$, sehingga $e_1(A)+e_3(A)=I$.

## LA12.03 — Pembuktian lengkap bentuk normal Jordan

### Masalah nilpoten

Misalkan $N$ operator nilpoten pada ruang $W$ berdimensi hingga. Ada bilangan bulat positif $\ell$ sehingga $N^\ell=0$ dan $N^{\ell-1}\ne0$, jika $W\ne\{0\}$.

Kita akan membangun basis yang terdiri dari rantai-rantai

```math
Nw_1=0,\quad Nw_2=w_1,\quad\ldots,\quad Nw_s=w_{s-1}.
```

Gunakan filtrasi $K_j=\ker N^j$, dari $K_0=0$ hingga $K_\ell=W$.

### Ruang lapisan atau hasil bagi

Untuk $j\ge1$, ruang hasil bagi $K_j/K_{j-1}$ membedakan vektor dalam $K_j$ hingga selisih yang berada pada $K_{j-1}$. Dua vektor dianggap mewakili kelas sama jika selisihnya mempunyai tingkat kurang dari $j$.

Jika $[v]_j$ adalah kelas vektor $v\in K_j$, maka $[v]_j=0$ tepat ketika $v\in K_{j-1}$.

Dimensi ruang lapisan adalah

```math
d_j=\dim K_j-\dim K_{j-1}.
```

Untuk melihatnya, perluas basis $K_{j-1}$ menjadi basis $K_j$. Kelas dari vektor tambahan membentuk basis hasil bagi, sebab vektor lama menghilang pada kelas dan hubungan di antara kelas tambahan akan melanggar independensi basis lengkap.

Definisikan pemetaan dari lapisan lebih tinggi ke lapisan yang lebih rendah,

```math
\phi_j:K_{j+1}/K_j\longrightarrow K_j/K_{j-1},
\qquad [v]_{j+1}\mapsto[Nv]_j.
```

Pemetaan ini terdefinisi dengan baik. Jika dua representasi berbeda sebesar $z\in K_j$, maka $Nz\in K_{j-1}$ karena $N^{j-1}Nz=N^jz=0$. Jadi kelas hasil sama.

Pemetaan ini injektif: jika $Nv\in K_{j-1}$, maka $N^jv=0$, sehingga $v\in K_j$ dan kelas masukan nol.

Maka setiap lapisan berikutnya dapat disisipkan ke lapisan sebelumnya. Akibat khususnya adalah

```math
d_{j+1}\le d_j.
```

### Memilih basis kompatibel dari atas ke bawah

Pada lapisan tertinggi $K_\ell/K_{\ell-1}$, pilih basis kelas dan pilih wakil nyata $w$ dari setiap kelas. Setiap wakil memiliki tingkat tepat $\ell$. Buat rantai dengan menerapkan $N$ berulang.

Sekarang lihat lapisan $K_{\ell-1}/K_{\ell-2}$. Citra kelas-kelas yang dipilih pada lapisan atas melalui $\phi_{\ell-1}$ independen, karena $\phi_{\ell-1}$ injektif. Wakil nyata dari kelas citra adalah $Nw$ yang sudah tersedia dari rantai-rantai pertama.

Perluas keluarga kelas independen itu menjadi basis lapisan. Untuk setiap kelas tambahan, pilih wakil $v$ baru pada $K_{\ell-1}$. Wakil tersebut memiliki tingkat tepat $\ell-1$; buat rantainya sendiri dengan menerapkan $N$ berulang.

Lanjutkan menurun. Pada setiap lapisan $j$, kelas dari gambar semua wakil lapisan $j+1$ independen melalui $\phi_j$. Pertahankan vektor nyata yang dihasilkan oleh rantai-rantai lama. Perluas kelas-kelas tersebut menjadi basis lapisan $j$, dan pilih wakil nyata untuk kelas tambahan. Setiap tambahan memulai satu rantai baru panjang $j$.

Sampai pada $j=1$, semua lapisan mempunyai basis kelas yang dipilih kompatibel dengan rantai sebelumnya.

### Mengapa gabungan rantai merupakan basis?

Untuk tiap $j$, kumpulan vektor dengan tingkat tepat $j$ yang kita pilih mempunyai kelas-kelas yang merupakan basis $K_j/K_{j-1}$.

Secara induktif, anggap semua vektor tingkat kurang dari $j$ membentuk basis $K_{j-1}$. Tambahkan vektor tingkat $j$. Mereka menjangkau $K_j$: setiap unsur $K_j$ dapat dipilih kombinasi kelas basis pada lapisan, lalu selisihnya berada dalam $K_{j-1}$.

Mereka independen: setiap hubungan nol dapat diproyeksikan ke hasil bagi, yang memaksa koefisien vektor baru nol; hubungan tersisa hanya pada basis lama dan juga trivial.

Mulai dari $K_0=\{0\}$, induksi menunjukkan seluruh vektor sampai tingkat $\ell$ membentuk basis $W$.

Karena sejak awal vektor-vetor tersebut dibangun dalam rantai dengan relasi $Nw_j=w_{j-1}$, kita telah memiliki basis rantai lengkap.

Bukti ini tidak memerlukan asumsi bahwa sembarang basis ruang eigen dapat diperluas, atau sembarang solusi persamaan $Nw_{j+1}=w_j$ dapat dipilih. Kompatibilitas hasil bagi memastikan tidak ada arah yang hilang.

### Banyak dan panjang blok dari nullity

Karena pada lapisan $j$ terdapat $d_j$ kelas basis, dan setiap rantai panjang setidaknya $j$ menyumbang satu anggota pada lapisan tersebut, maka

```math
\begin{aligned}
d_j&=\text{banyak blok dengan panjang paling sedikit }j,\\
d_j-d_{j+1}&=\text{banyak blok dengan panjang tepat }j.
\end{aligned}
```

Dengan $d_{\ell+1}=0$, kita dapat mengetahui semua panjang rantai hanya dari dimensi kernel pangkat.

Jika $b_j=\dim K_j$, maka $d_j=b_j-b_{j-1}$, sehingga banyak blok dengan panjang tepat $j$ adalah

```math
2b_j-b_{j-1}-b_{j+1}.
```

Banyak blok total $d_1=b_1$, sama dengan dimensi ruang eigen biasa. Jumlah ukuran blok sama dengan $\dim W$.

Ini membuktikan keunikan multiset ukuran blok untuk satu nilai eigen: dimensi kernel pangkat tidak berubah oleh keserupaan.

### Contoh ukuran blok

Andaikan akar $\lambda$ memiliki multiplicity aljabar enam dan

```math
b_0=0,\quad b_1=3,\quad b_2=5,\quad b_3=6,\quad b_4=6.
```

Kenaikan dimensi $d_1=3,d_2=2,d_3=1,d_4=0$.

Maka:

- satu blok panjang satu ($3-2=1$);
- satu blok panjang dua ($2-1=1$);
- satu blok panjang tiga ($1-0=1$).

Ukuran blok adalah $(3,2,1)$. Perhatikan bahwa kita tidak hanya menebak partisi enam dengan tiga bagian. Nullity pangkat menentukan partisi yang tepat.

Jika seseorang mengklaim profil kernel $b_1=1,b_2=4$ untuk operator nilpoten, itu mustahil karena kenaikan $1,3$ justru membesar, sementara $d_2\le d_1$.

### Dari rantai ke matriks Jordan

Untuk rantai $w_1,\ldots,w_s$ milik $N=A-\lambda I$, kita memiliki

```math
Aw_1=\lambda w_1,\qquad Aw_j=\lambda w_j+w_{j-1}.
```

Maka matriks representasi restriksi $A$ dalam urutan basis rantai tersebut adalah **blok Jordan**

```math
J_s(\lambda)=
\begin{bmatrix}
\lambda&1&0&\cdots&0\\
0&\lambda&1&\ddots&\vdots\\
\vdots&\ddots&\ddots&\ddots&0\\
0&\cdots&0&\lambda&1\\
0&\cdots&\cdots&0&\lambda
\end{bmatrix}.
```

Satu pada diagonal atas muncul karena $Aw_j$ memuat $w_{j-1}$. Jika urutan basis dibalik, satu akan berada pada diagonal bawah, tetapi konvensi standar di sini adalah diagonal atas.

Gunakan hasil dekomposisi primer LA12.02, dan basis rantai lengkap pada setiap $W_i$ dari konstruksi nilpoten di atas. Gabungkan semua basis menjadi matriks kolom invertibel $P$.

Matriks blok diagonal $J$ yang memuat semua blok tersebut memenuhi

```math
AP=PJ,\qquad P^{-1}AP=J.
```

Inilah teorema bentuk normal Jordan di medan tempat polinomial karakteristik terurai.

Jika ukuran seluruh blok suatu matriks adalah satu, $J$ diagonal dan kita memperoleh diagonalisasi biasa. Blok dengan ukuran lebih dari satu mencatat kekurangan basis eigen.

Keunikan bentuk normal: nilai eigen dan multiplicity aljabarnya invariant oleh keserupaan. Untuk setiap nilai eigen, dimensi kernel pangkat menentukan banyak blok dengan setiap ukuran. Maka $J$ unik hingga pengurutan ulang blok; basis perubahan $P$ tidak unik.

### Contoh beberapa blok yang tidak standar

Ambil matriks nilpoten

```math
N=\begin{bmatrix}
0&0&2&0\\
0&0&0&0\\
0&0&0&3\\
0&0&0&0
\end{bmatrix}.
```

Kita mempunyai $Ne_4=3e_3$, $N(3e_3)=6e_1$, $N(6e_1)=0$, serta $Ne_2=0$.

Dua rantai independen $(6e_1,3e_3,e_4)$ dan $(e_2)$ mencakup seluruh dimensi empat. Untuk $A=5I+N$, ambil $P=[6e_1\ \ 3e_3\ \ e_4\ \ e_2]$.

Maka $P^{-1}AP=J_3(5)\oplus J_1(5)$.

Cek dengan nullity: $N$ mempunyai rank dua, sehingga $b_1=2$. $N^2$ mempunyai rank satu, sehingga $b_2=3$. $N^3=0$, maka $b_3=4$. Kenaikan $(2,1,1,0)$ memberi satu blok panjang satu, tidak ada panjang dua, satu panjang tiga; sesuai rantai yang ditemukan.

## LA12.04 — Pangkat blok Jordan, pasangan kompleks, dan limit

### Rumus pangkat berhingga

Tuliskan satu blok Jordan sebagai

```math
J_s(\lambda)=\lambda I_s+N,
```

dengan $N=J_s(0)$ nilpoten: $N^s=O$ dan $N^{s-1}\ne O$.

Karena $\lambda I$ komutatif dengan $N$, teorema binomial berlaku. Untuk bilangan bulat $k\ge0$,

```math
J_s(\lambda)^k
=\sum_{j=0}^{\min(k,s-1)}
\binom{k}{j}\lambda^{k-j}N^j.
```

Batas $\min(k,s-1)$ penting. Kita tidak menulis suku dengan pangkat negatif dari $\lambda$ ketika $k\lt s-1$. Untuk $k=0$, hasilnya $I$. Bila $\lambda=0,k=0$, definisi pangkat matriks nol tetap $I$, bukan bergantung pada evaluasi ambigu $0^0$.

Jika $\lambda=0$ dan $k\ge1$, kita dapat menghindari semua ambiguitas dengan memakai $J_s(0)^k=N^k$ langsung. Untuk $k\ge s$, hasilnya nol.

Untuk $\lambda\ne0$, rumus dapat ditulis sebagai $\lambda^k\sum_j\binom{k}{j}\lambda^{-j}N^j$ bila diinginkan.

### Bentuk eksplisit ukuran tiga

Untuk $k\ge2$ dan $\lambda$ real atau kompleks nonnol,

```math
J_3(\lambda)^k=
\begin{bmatrix}
\lambda^k&k\lambda^{k-1}&\binom{k}{2}\lambda^{k-2}\\
0&\lambda^k&k\lambda^{k-1}\\
0&0&\lambda^k
\end{bmatrix}.
```

Pada $k=1$, gunakan matriks asal; pada $k=0$, identitas. Jika $\lambda=0$, gunakan pangkat nilpoten.

Contoh $J_3(2)^4$:

```math
J_3(2)^4=\begin{bmatrix}16&32&24\\0&16&32\\0&0&16\end{bmatrix}.
```

Periksa: $4\cdot2^3=32$, dan $\binom42 2^2=6\cdot4=24$.

Untuk vektor rantai $w_i$, pangkat operator bekerja sebagai

```math
A^kw_i=\sum_{j=0}^{\min(k,i-1)}
\binom{k}{j}\lambda^{k-j}w_{i-j}.
```

Jadi kontribusi nilai eigen berulang dapat memuat faktor polinomial dalam $k$, bukan sekadar kelipatan $\lambda^k$ seperti pada diagonalisasi.

### Perpangkatan matriks umum

Jika $A=PJP^{-1}$, maka $A^k=PJ^kP^{-1}$. Pangkat blok diagonal dihitung per blok dengan rumus di atas.

Untuk polinomial $f(t)$, sifat evaluasi polinomial memberi $f(J_s(\lambda))=\sum_{j=0}^{s-1}f^{(j)}(\lambda)N^j/j!$ di medan real atau kompleks. Hal ini mengikuti ekspansi Taylor polinomial, yang eksak dan berhingga.

Khususnya, apabila $f$ memiliki akar $\lambda$ multiplicity $h$, suku pertama yang mungkin tak nol pada blok adalah suku pangkat $N^h$. Jika $h\ge s$, maka $f(J_s(\lambda))=O$. Ini menjelaskan mengapa pangkat faktor pada polinomial annihilating harus cukup besar untuk membunuh blok terpanjang, bukan sekadar memuat setiap nilai eigen sekali.

### Pasangan kompleks untuk matriks real

Jika $A$ real dan $\lambda=a+ib$ dengan $b\gt 0$, konjugasi mengubah setiap rantai Jordan untuk $\lambda$ menjadi rantai untuk $\overline\lambda$ dengan ukuran sama.

Jika rantai kompleks $(w_1,\ldots,w_s)$ memenuhi $(A-\lambda I)w_j=w_{j-1}$, konjugasi memberi

```math
(A-\overline\lambda I)\overline w_j=\overline w_{j-1}.
```

Jadi pasangan blok kompleks memiliki panjang yang sama.

Kita dapat menyusun basis real dari bagian real dan imajiner rantai. Tulis $w_j=u_j+iv_j$. Karena

```math
Aw_j=\lambda w_j+w_{j-1},
```

dengan $w_0=0$, perbandingan bagian real dan imajiner memberi

```math
Au_j=au_j-bv_j+u_{j-1},\qquad
Av_j=bu_j+av_j+v_{j-1}.
```

Pilih urutan pasangan basis real $(u_j,-v_j)$. Dalam basis ini, aksi pada setiap pasangan direpresentasikan blok

```math
C=\begin{bmatrix}a&-b\\b&a\end{bmatrix},
```

serta hubungan dengan pasangan sebelumnya berupa blok identitas $I_2$.

Maka satu pasangan blok kompleks dapat diwakili secara real oleh blok ukuran $2s$ dengan $C$ pada diagonal blok dan $I_2$ pada superdiagonal blok.

Mengapa real dan imajiner ini independen? Karena $w_j,\overline w_j$ berasal dari dua ruang primer berbeda, gabungan rantainya independen di $\mathbb C$. Transformasi dari $(w_j,\overline w_j)$ ke $(u_j,v_j)$ menggunakan $u_j=(w_j+\overline w_j)/2$ dan $v_j=(w_j-\overline w_j)/(2i)$, yang invertibel secara pasangan. Maka keluarga real tersebut independen atas $\mathbb C$, dan khususnya atas $\mathbb R$.

Jika beberapa rantai untuk $\lambda$ diperlukan, pilih basis rantai untuk $\lambda$ dan konjugasi seluruhnya untuk $\overline\lambda$. Gabungan memberi basis real untuk bagian pasangan primer ini.

### Contoh blok kompleks real

Misalkan

```math
A=\begin{bmatrix}
0&-2&1&0\\
2&0&0&1\\
0&0&0&-2\\
0&0&2&0
\end{bmatrix}
=\begin{bmatrix}C&I_2\\0&C\end{bmatrix},
\quad C=\begin{bmatrix}0&-2\\2&0\end{bmatrix}.
```

Nilai eigen kompleks $2i,-2i$, masing-masing multiplicity dua. Untuk $z=(1,-i)^T$, $Cz=2iz$.

Ambil vektor empat komponen $w_1=(z,0)^T$ dan $w_2=(0,z)^T$ (masing-masing terdiri dari dua blok). Maka $(A-2iI)w_1=0$, $(A-2iI)w_2=w_1$.

Konjugasi memberi rantai untuk $-2i$. Jadi terdapat dua blok kompleks panjang dua, dan matriks real di atas adalah representasi pasangan tersebut.

Jika sistem kontinu memerlukan $e^{(a+ib)t}(u+iv)$, bagian real dan imajinernya melibatkan campuran kedua vektor:

```math
\begin{aligned}
\operatorname{Re}(e^{(a+ib)t}(u+iv))
&=e^{at}(u\cos bt-v\sin bt),\\
\operatorname{Im}(e^{(a+ib)t}(u+iv))
&=e^{at}(u\sin bt+v\cos bt).
\end{aligned}
```

Jangan memisahkan keduanya menjadi hanya $u\cos bt$ dan $v\sin bt$, karena suku silang diperlukan. R5b p223–224 menggunakan ungkapan singkat yang dapat menghilangkan campuran tersebut; formula tepat di atas akan digunakan saat membahas persamaan diferensial.

### Limit pangkat untuk matriks umum

Di LA07.11 kita membuktikan kecukupan $|\lambda|\lt 1$ untuk matriks diagonalizable. Dengan bentuk Jordan, kita dapat membuktikannya untuk setiap matriks real atau kompleks persegi.

Pada blok dengan $\lambda=0$, pangkat menjadi nol setelah $s$ langkah.

Jika $0\lt |\lambda|\lt 1$, tiap suku rumus pangkat berbentuk $\binom{k}{j}\lambda^{k-j}N^j$. Untuk $j$ tetap,

```math
\binom{k}{j}|\lambda|^{k-j}\le
\frac{k^j}{j!}|\lambda|^{k-j}.
```

Barisan $k^j|\lambda|^k$ menuju nol. Salah satu bukti adalah rasio suku berurutan: $(1+1/k)^j|\lambda|$ menuju $|\lambda|\lt 1$, sehingga mulai suatu indeks rasio dibatasi suatu bilangan $\rho\lt 1$. Maka barisan akhirnya dibatasi deret geometri yang menuju nol.

Setiap blok memiliki jumlah suku berhingga, jadi $J^k\to O$. Karena $P,P^{-1}$ tetap, $A^k=PJ^kP^{-1}\to O$ secara komponen.

Sebaliknya, jika $A^k\to O$, untuk vektor eigen tak nol $v$ kita punya $A^kv=\lambda^kv\to0$. Ini memaksa $|\lambda|\lt 1$. Untuk $A$ real, limit komponen juga berlaku saat matriks bertindak pada vektor kompleks.

Jadi

```math
A^k\to O \quad\Longleftrightarrow\quad
\text{semua nilai eigen }A\text{ memiliki modulus kurang dari satu}.
```

### Kasus batas: modus satu

Jika ada nilai eigen $|\lambda|\gt 1$, beberapa lintasan $A^kx_0$ tak terbatas. Untuk nilai kompleks dan matriks real, bila setiap lintasan real terbatas, lintasan kompleks sebagai jumlah bagian real dan imajiner juga terbatas, kontradiksi dengan vektor eigen kompleks yang tumbuh.

Jika semua $|\lambda|\le1$, pangkat matriks belum tentu terbatas. Untuk blok panjang $s\ge2$ dengan $|\lambda|=1$, entri superdiagonal $k\lambda^{k-1}$ bermodulus $k$, sehingga blok tumbuh tak terbatas. Maka $A^k$ juga tidak dapat terbatas, sebab $J^k=P^{-1}A^kP$.

Sebaliknya, jika semua blok dengan modulus satu panjang satu, pangkat blok itu mempunyai modulus satu dan terbatas, sedangkan blok lainnya menuju nol. Dengan keserupaan tetap, seluruh pangkat terbatas.

Jadi batas stabilitas daya adalah:

```math
\{A^k:k\ge0\}\text{ terbatas}
\quad\Longleftrightarrow\quad
|\lambda|\le1\text{ dan setiap blok pada }|\lambda|=1\text{ berukuran satu}.
```

Terbatas tidak selalu berarti konvergen. Misal $A=[-1]$ menghasilkan pergantian tanda. Pangkat $A^k$ mempunyai limit jika dan hanya jika semua blok dengan modulus satu berukuran satu dan nilai eigennya $1$, sementara nilai lainnya bermodulus kurang dari satu. Limitnya adalah proyektor primer ke ruang eigen satu, atau nol jika tidak ada.

Kondisi ini memperjelas pembahasan stabilitas netral dalam R5b p245: ungkapan modulus satu saja hanya cukup ketika diasumsikan basis eigen lengkap atau blok unit tidak defektif.

### Jumlah geometri matriks

Jika semua nilai eigen bermodulus kurang dari satu, maka tidak ada nilai eigen satu, sehingga $I-A$ invertibel.

Jumlah parsial memenuhi identitas teleskop

```math
(I-A)\sum_{k=0}^{M}A^k=I-A^{M+1}.
```

Kalikan kiri dengan $(I-A)^{-1}$ dan ambil limit $M\to\infty$. Karena $A^{M+1}\to O$, diperoleh

```math
\sum_{k=0}^{\infty}A^k=(I-A)^{-1}.
```

Jika deret konvergen secara komponen, suku $A^k$ harus menuju nol, sehingga syarat modulus kurang dari satu juga diperlukan.

Khusus untuk iterasi afin $x_{k+1}=Ax_k+b$, jika semua modulus kurang dari satu, induksi memberi $x_k=A^kx_0+\sum_{j=0}^{k-1}A^jb$ dan konvergensi ke $(I-A)^{-1}b$. Topik perbedaan persamaan akan mengembangkan aplikasi tersebut berikutnya.

**Catatan sumber:** R5b p220 tidak menjamin kelengkapan bila rantai dibuat dari basis eigen sembarang; kedua contoh tandingan dan konstruksi filtrasi di atas memberi syarat yang tepat serta bukti keberadaan penuh. Pada p218, semua solusi preimage berbentuk $w_2+\ker(A-\lambda I)$, bukan hanya $w_2+cw_1$ kecuali kernel satu dimensi. Pada p223, tanda nilai eigen harus cocok dengan blok (contoh blok minus dua), dan bagian real/imajiner solusi kompleks perlu suku silang. Pada p228, rumus pangkat blok harus membatasi indeks penjumlahan agar kasus $\lambda=0$ dan pangkat kecil tidak menimbulkan pangkat negatif. Perbedaan persamaan p244–253 memiliki cakupan tambahan yang tidak kita klaim selesai hanya melalui pangkat Jordan.

## Latihan bertingkat

### A — Tingkat dan rantai

1. Untuk $A=\begin{bmatrix}3&1\\0&3\end{bmatrix}$, tentukan tingkat $e_1,e_2$ sebagai vektor tergeneralisasi.
2. Apakah vektor nol dapat menjadi vektor tergeneralisasi tingkat dua?
3. Untuk $N=J_3(0)$, hitung $Ne_3,N^2e_3,N^3e_3$.
4. Untuk $A=2I+J_3(0)$, tentukan tingkat $e_2+e_3$.
5. Jika $w_s$ tingkat $s$, buktikan setiap $w_j=N^{s-j}w_s$ tingkat $j$.
6. Buktikan vektor dalam satu rantai Jordan independen.
7. Untuk $N=J_2(0)\oplus J_1(0)$, tentukan $\operatorname{im}N$ dan $\ker N$.
8. Pada soal 7, jelaskan mengapa $e_3$ tidak bisa menjadi akar rantai panjang dua.
9. Pada soal 7, pilih basis ruang eigen yang kedua anggotanya tidak dapat diperpanjang.
10. Untuk $N=J_3(0)\oplus J_1(0)$, tunjukkan $e_2+e_4$ adalah preimage $e_1$ yang tidak dapat diperpanjang lebih jauh.
11. Untuk $N=\begin{bmatrix}0&4&0\\0&0&2\\0&0&0\end{bmatrix}$, bentuk rantai panjang tiga dari $e_3$.
12. Bedakan vektor eigen tergeneralisasi dengan masalah eigen tergeneralisasi $Ax=\lambda Bx$.

### B — Filtrasi dan primer

13. Buktikan $K_j\subseteq K_{j+1}$ untuk $K_j=\ker N^j$.
14. Buktikan jika $K_j=K_{j+1}$, semua tingkat lebih tinggi sama.
15. Untuk $A=\operatorname{diag}(J_2(1),[4])$, tentukan $W_1,W_4$.
16. Untuk matriks pada soal 15, hitung proyektor ke $W_4$ sebagai polinomial $A$.
17. Jika $p(t)=(t-2)^3(t+1)^2$, tuliskan faktor primer $f_1,f_2$ dan $g_1,g_2$.
18. Jelaskan mengapa $f_i$ dan $g_i$ koprima.
19. Jika $f_i,g_i$ koprima dan $h_ig_i+k_if_i=1$, tunjukkan $e_i=h_ig_i$ kongruen satu modulo $f_i$ dan nol modulo faktor lainnya.
20. Buktikan setiap $W_i=\ker f_i(A)$ invarian terhadap $A$.
21. Jika $\sum_i e_i(A)=I$ dan $e_i(A)$ bertindak identitas pada $W_i$ serta nol pada $W_j$ lain, buktikan jumlah ruang primer langsung.
22. Jika matriks real memiliki polinomial $t^2+1$, apakah dekomposisi primer linear real seperti di atas langsung berlaku?

### C — Jordan dan nullity

23. Jika nullity pangkat $N$ adalah $0,2,4,5,5$, tentukan semua ukuran blok.
24. Jika nullity pangkat adalah $0,4,6,7,7$, tentukan semua ukuran blok.
25. Jika nullity pangkat adalah $0,1,3,4,4$, apakah profil mungkin?
26. Jika suatu nilai eigen multiplicity aljabar enam dan dimensi ruang eigen dua, tuliskan semua partisi panjang blok yang mungkin sebelum mengetahui nullity pangkat.
27. Jika ukuran blok adalah $4,2,2,1$, hitung $b_j$ sampai stabil.
28. Untuk $N=J_3(0)\oplus J_2(0)$, hitung rank $N$, $N^2$, dan $N^3$.
29. Buktikan $\phi_j:K_{j+1}/K_j\to K_j/K_{j-1}$ melalui $[v]\mapsto[Nv]$ terdefinisi dengan baik.
30. Buktikan pemetaan soal 29 injektif.
31. Mengapa pada algoritma filtrasi kita harus mempertahankan citra kelas dari tingkat lebih tinggi saat memilih basis kelas baru?
32. Jika semua blok ukuran satu, apa hubungan bentuk Jordan dengan diagonalisasi?
33. Jika matriks memiliki nilai eigen dua multiplicity tiga dengan satu blok panjang tiga dan nilai minus satu multiplicity dua dengan dua blok ukuran satu, tuliskan bentuk Jordan.
34. Untuk $N$ yang memetakan $e_4\mapsto2e_2$, $e_2\mapsto3e_1$, $e_1,e_3\mapsto0$, buat basis rantai lengkap dan bentuk Jordan $A=I+N$.
35. Dua matriks memiliki polinomial karakteristik $(t-3)^4$. Matriks pertama memiliki nullity $A-3I$ dua dan nullity kuadratnya empat; matriks kedua memiliki nullity pertama dua dan kuadratnya tiga. Apakah keduanya serupa?

### D — Pangkat dan limit

36. Hitung $J_2(3)^4$.
37. Hitung $J_3(-1)^4$.
38. Hitung $J_4(0)^2$ dan $J_4(0)^4$.
39. Tentukan $J_3(0)^0$ tanpa memakai bentuk $0^0$.
40. Hitung $J_3(2)^3$.
41. Jika rantai $w_1,w_2,w_3$ memiliki nilai eigen dua, hitung $A^4w_3$.
42. Untuk $J_2(5)$, hitung $f(J)$ dengan $f(t)=(t-5)^2$.
43. Untuk $J_3(5)$, apakah $f(J)=O$ bagi $f(t)=(t-5)^2$?
44. Apakah $J_3(1/2)^k$ menuju nol? Jelaskan.
45. Apakah $J_2(1)^k$ terbatas? Hitung pangkatnya.
46. Apakah $J_1(-1)^k$ terbatas? Apakah memiliki limit?
47. Jika $A$ memiliki blok Jordan ukuran dua dengan $\lambda=i$, apakah pangkatnya terbatas?
48. Jika $A=J_2(0)\oplus[1]\oplus[1/2]$, tentukan limit $A^k$.
49. Buktikan jika $A^k\to O$, semua nilai eigen bermodulus kurang dari satu.
50. Untuk $A=\begin{bmatrix}1/2&1\\0&1/2\end{bmatrix}$, hitung $\sum_{k=0}^\infty A^k$ dengan invers.
51. Untuk $A=[1/3]$, $b=2$, dan $x_0=0$, tentukan limit iterasi $x_{k+1}=Ax_k+b$.
52. Jika $A$ real memiliki rantai kompleks panjang dua untuk $2+i$, apa yang dapat disimpulkan untuk nilai $2-i$?
53. Tuliskan blok real ukuran empat untuk pasangan Jordan panjang dua dengan nilai $3\pm2i$ memakai blok $C=\begin{bmatrix}3&-2\\2&3\end{bmatrix}$.
54. Hitung bagian real dan imajiner $e^{(1+2i)t}(u+iv)$ untuk vektor real $u,v$.

## Evaluasi mandiri

E1. Untuk $A=\begin{bmatrix}4&2&0\\0&4&5\\0&0&4\end{bmatrix}$, bentuk rantai Jordan lengkap dan matriks $P$ yang memenuhi $AP=PJ$.

E2. Berikan contoh eksplisit yang membantah bahwa sembarang basis ruang eigen biasa dapat diperpanjang dengan rantai menjadi basis lengkap.

E3. Buktikan dekomposisi primer dengan identitas Bézout, termasuk proyektor $e_i(A)$, jumlah langsung, dan invariansi.

E4. Buktikan konstruksi basis rantai nilpoten melalui hasil bagi $K_j/K_{j-1}$, termasuk injektivitas pemetaan antar-lapisan.

E5. Untuk nilai eigen $\lambda$ dengan nullity pangkat $0,3,6,8,9,9$, tentukan ukuran semua blok dan multiplicity aljabarnya.

E6. Buktikan bahwa dua matriks dengan polinomial karakteristik terurai adalah serupa jika dan hanya jika data ukuran blok Jordan untuk tiap nilai sama.

E7. Hitung $J_3(3)^5$ dan jelaskan kasus $\lambda=0$ untuk pangkat nol, satu, dan tiga.

E8. Buktikan $A^k\to O$ jika dan hanya jika semua nilai eigen $|\lambda|\lt 1$, termasuk matriks defektif.

E9. Buktikan pangkat $A$ terbatas jika dan hanya jika seluruh nilai eigen bermodulus paling besar satu dan setiap blok pada modulus satu berukuran satu.

E10. Jika $A=\begin{bmatrix}1/4&1/2\\0&1/4\end{bmatrix}$, hitung $\sum_{k=0}^\infty A^k$ dan limit $x_{k+1}=Ax_k+(1,1)^T$.

## Pembahasan latihan

### A

1. $N=A-3I=J_2(0)$. $Ne_1=0$, maka tingkat satu. $Ne_2=e_1\ne0$ dan $N^2e_2=0$, maka tingkat dua.
2. Tidak, definisi mengharuskan $N^{s-1}w\ne0$, yang gagal bagi nol.
3. Berturut-turut $e_2,e_1,0$.
4. $N(e_2+e_3)=e_1+e_2$, $N^2(e_2+e_3)=e_1$, $N^3=0$, tingkat tiga.
5. $N^jw_j=N^sw_s=0$, sedangkan $N^{j-1}w_j=N^{s-1}w_s=w_1\ne0$.
6. Untuk hubungan $\sum_i c_iw_i=0$, kalikan dengan $N^{s-1}$ sehingga $c_sw_1=0$. Lanjutkan menurun untuk memaksa setiap koefisien nol.
7. $\operatorname{im}N=\operatorname{Span}\{e_1\}$ dan $\ker N=\operatorname{Span}\{e_1,e_3\}$.
8. Karena $e_3$ tidak berada dalam citra $N$, persamaan $Nw=e_3$ tidak konsisten.
9. $\{e_1+e_3,e_3\}$ merupakan basis ruang eigen, tetapi keduanya memiliki komponen $e_3$ tak nol, sehingga berada di luar citra $N$.
10. $N(e_2+e_4)=e_1$; namun citra $N$ span $\{e_1,e_2\}$, sehingga $e_2+e_4$ tidak memiliki preimage.
11. $w_3=e_3$, $w_2=2e_2$, $w_1=8e_1$. Relasi rantai dipenuhi.
12. Vektor eigen tergeneralisasi memenuhi $(A-\lambda I)^s w=0$ untuk suatu tingkat, sedangkan masalah eigen tergeneralisasi adalah hubungan dua matriks $Ax=\lambda Bx$.

### B

13. $N^jx=0$ memberi $N^{j+1}x=N0=0$.
14. Jika $x\in K_{j+2}$, maka $Nx\in K_{j+1}=K_j$, sehingga $N^{j+1}x=0$ dan $x\in K_{j+1}$. Ulangi argumen pada tingkat berikutnya.
15. $W_1=\operatorname{Span}\{e_1,e_2\}$, $W_4=\operatorname{Span}\{e_3\}$.
16. $(A-I)^2/9$ adalah proyektor tersebut. Pada blok satu, kuadrat nilpoten nol; pada blok empat, $(4-1)^2/9=1$.
17. $f_1=(t-2)^3$, $f_2=(t+1)^2$, $g_1=f_2$, $g_2=f_1$.
18. Tidak memiliki faktor linear yang sama karena nilai eigen berbeda. Karena $g_i$ merupakan produk faktor lain, tidak ada faktor bersama nonkonstan dengan $f_i$.
19. $e_i-1=-k_if_i$ kelipatan $f_i$, sedangkan $e_i=h_ig_i$ kelipatan setiap $f_j$ untuk $j\ne i$.
20. Jika $f_i(A)x=0$, maka $f_i(A)Ax=Af_i(A)x=0$ karena polinomial dalam $A$ komutatif dengan $A$.
21. Jika $\sum_iw_i=0$ dengan $w_i\in W_i$, terapkan $e_j(A)$. Semua suku hilang kecuali $w_j$, sehingga $w_j=0$.
22. Tidak atas medan real untuk faktor linear, karena akar $\pm i$ tidak real. Kita dapat beralih ke kompleks atau menggunakan representasi real dari pasangan blok kompleks.

### C

23. Kenaikan $(2,2,1,0)$, dua blok panjang setidaknya dua, satu panjang setidaknya tiga. Ukuran $(3,2)$.
24. Kenaikan $(4,2,1,0)$, dua blok tepat panjang satu, satu panjang dua, satu panjang tiga. Ukuran $(3,2,1,1)$.
25. Tidak. Kenaikan dari satu ke dua adalah $2$, lebih besar daripada kenaikan pertama $1$. Injektivitas lapisan mengharuskan kenaikan tidak meningkat.
26. Dengan dua blok dan total enam, kemungkinan $(5,1),(4,2),(3,3)$.
27. Setiap blok ukuran $s$ menyumbang $\min(s,j)$ pada $b_j$. Jadi $b_0=0,b_1=4,b_2=7,b_3=8,b_4=9,b_5=9$.
28. $N$ mempunyai rank $(3-1)+(2-1)=3$. $N^2$ rank satu dari blok panjang tiga, $N^3$ rank nol.
29. Jika $v,v'$ berbeda sebesar $z\in K_j$, maka $Nv-Nv'=Nz\in K_{j-1}$, sehingga kelas hasil sama. Selain itu $v\in K_{j+1}$ memastikan $Nv\in K_j$.
30. Jika $Nv\in K_{j-1}$, maka $N^jv=0$, sehingga $v\in K_j$. Kelas awal nol.
31. Citra kelas atas independen dari injektivitas. Mempertahankannya memastikan wakil bawah merupakan anggota rantai yang sama. Kelas tambahan baru memulai rantai, bukan mengganti wakil lama sembarang.
32. $J$ menjadi diagonal; semua anggota basis adalah vektor eigen biasa, sehingga matriks diagonalizable.
33. $J_3(2)\oplus[-1]\oplus[-1]$.
34. Rantai $(6e_1,2e_2,e_4)$ karena $Ne_4=2e_2$, $N(2e_2)=6e_1$. Rantai panjang satu $(e_3)$. Gabungan basis memberi $J_3(1)\oplus J_1(1)$.
35. Tidak. Matriks pertama memiliki kenaikan $(2,2,0)$, ukuran $(2,2)$. Matriks kedua memiliki kenaikan $(2,1,1,0)$ (dimensi stabil empat), ukuran $(3,1)$. Data kernel pangkat berbeda dan invariant terhadap keserupaan.

### D

36. $\begin{bmatrix}3^4&4\cdot3^3\\0&3^4\end{bmatrix}=\begin{bmatrix}81&108\\0&81\end{bmatrix}$.
37. Diagonal satu, superdiagonal $4(-1)^3=-4$, superdiagonal kedua $\binom42(-1)^2=6$. Hasil $\begin{bmatrix}1&-4&6\\0&1&-4\\0&0&1\end{bmatrix}$.
38. $J_4(0)^2$ memiliki satu pada posisi $(1,3),(2,4)$ dan nol lainnya. Pangkat empat matriks nol.
39. $I_3$ berdasarkan definisi pangkat nol.
40. Diagonal delapan, superdiagonal $3\cdot2^2=12$, superdiagonal kedua $\binom32 2=6$. Hasil $\begin{bmatrix}8&12&6\\0&8&12\\0&0&8\end{bmatrix}$.
41. $A^4w_3=2^4w_3+4\cdot2^3w_2+\binom42 2^2w_1=16w_3+32w_2+24w_1$.
42. $f(J)=(J-5I)^2=N^2=O$ pada blok ukuran dua.
43. Tidak. $N^2$ pada blok ukuran tiga mempunyai satu pada posisi $(1,3)$.
44. Ya, setiap suku polinomial dalam $k$ dikalikan $(1/2)^k$ (dengan faktor tetap) menuju nol.
45. Tidak, $J_2(1)^k=\begin{bmatrix}1&k\\0&1\end{bmatrix}$.
46. Terbatas karena semua suku $\pm1$, tetapi tidak konvergen.
47. Tidak. Entri superdiagonal $ki^{k-1}$ mempunyai modulus $k$.
48. $J_2(0)^k$ nol untuk $k\ge2$; blok satu tetap satu, blok setengah menuju nol. Limit $\operatorname{diag}(0,0,1,0)$.
49. Pilih vektor eigen tak nol $x$, sehingga $A^kx=\lambda^kx\to0$. Komponen $x_j\ne0$ memberi $|\lambda|^k|x_j|\to0$, memaksa $|\lambda|\lt 1$.
50. Semua nilai setengah, sehingga deret konvergen. $I-A=\begin{bmatrix}1/2&-1\\0&1/2\end{bmatrix}$, invers $\begin{bmatrix}2&4\\0&2\end{bmatrix}$.
51. $|\lambda|=1/3\lt 1$, limit $(1-1/3)^{-1}2=3$.
52. Konjugasi setiap anggota rantai memberi rantai panjang dua untuk $2-i$.
53. Matriks $\begin{bmatrix}C&I_2\\0&C\end{bmatrix}$, atau secara entri $\begin{bmatrix}3&-2&1&0\\2&3&0&1\\0&0&3&-2\\0&0&2&3\end{bmatrix}$.
54. Bagian real $e^t(u\cos2t-v\sin2t)$ dan bagian imajiner $e^t(u\sin2t+v\cos2t)$.

## Pembahasan evaluasi

E1. $N=A-4I$ memiliki $Ne_3=5e_2$, $N(5e_2)=10e_1$, dan $N(10e_1)=0$. Maka rantai $(10e_1,5e_2,e_3)$ merupakan basis. $P=\operatorname{diag}(10,5,1)$ dan $J=J_3(4)$. Relasi $Aw_1=4w_1$, $Aw_2=4w_2+w_1$, $Aw_3=4w_3+w_2$ membuktikan $AP=PJ$.

E2. Ambil $N=J_2(0)\oplus J_1(0)$ dengan basis kernel $u_1=e_1+e_3$ dan $u_2=e_3$. Citra $N$ hanya span $e_1$, sehingga tidak ada preimage untuk salah satu basis eigen yang dipilih. Kedua rantai berhenti pada panjang satu, totalnya dua, kurang dari dimensi tiga.

E3. Tulis $p_A=\prod_if_i$, dengan $f_i=(t-\lambda_i)^{m_i}$, dan $g_i=p_A/f_i$. Bézout memberi $e_i=h_ig_i\equiv1$ modulo $f_i$, serta $e_i\equiv0$ modulo setiap $f_j,j\ne i$. Maka $\sum_i e_i-1$ habis dibagi $p_A$. Cayley–Hamilton memberi $\sum_i e_i(A)=I$. Karena $f_ie_i$ kelipatan $p_A$, citra $e_i(A)$ berada dalam $W_i=\ker f_i(A)$. Maka setiap $x$ adalah jumlah anggota $W_i$. Pada $W_i$, $e_i(A)$ identitas, dan pada $W_j$ lain ia nol. Terapkan $e_i(A)$ pada hubungan jumlah nol untuk membuktikan setiap komponen nol. Invariansi $W_i$ mengikuti komutativitas $A$ dengan polinomialnya.

E4. Untuk $v\in K_{j+1}$, $Nv\in K_j$. Jika representasi $v$ berubah dengan anggota $K_j$, hasilnya berubah sebesar anggota $K_{j-1}$, sehingga $\phi_j$ sah. Jika $Nv\in K_{j-1}$, maka $N^jv=0$, jadi kelas awal nol; $\phi_j$ injektif. Pilih basis kelas tertinggi, buat rantai dari wakilnya. Turun lapisan demi lapisan, pertahankan citra independen dari basis lapisan atas dan perluas ke basis lapisan bawah. Wakil tambahan memulai rantai baru. Gabungan wakil hingga lapisan $j$ adalah basis $K_j$, karena kelas baru membentuk basis hasil bagi dan vektor lama basis $K_{j-1}$. Pada tingkat tertinggi, gabungan seluruh rantai menjadi basis ruang.

E5. Kenaikan dimensi adalah $(3,3,2,1,0)$. Maka tidak ada blok panjang satu, ada satu panjang dua, satu panjang tiga, dan satu panjang empat. Ukuran $(4,3,2)$, total sembilan, yaitu multiplicity aljabar.

E6. Jika matriks serupa, polinomial karakteristik sama dan dimensi kernel pangkat $A-\lambda I$ sama untuk semua $\lambda,j$, karena keserupaan menghubungkan pangkat dan kernel melalui pemetaan invertibel. Dari selisih nullity, jumlah blok tiap panjang sama. Sebaliknya, jika data blok sama, bentuk Jordan keduanya identik setelah pengurutan blok. Karena masing-masing serupa bentuk Jordannya, mereka serupa satu sama lain.

E7. $J_3(3)^5$ memiliki diagonal $3^5=243$, superdiagonal $5\cdot3^4=405$, dan superdiagonal kedua $10\cdot3^3=270$:

```math
\begin{bmatrix}243&405&270\\0&243&405\\0&0&243\end{bmatrix}.
```

Untuk $\lambda=0$, gunakan $N=J_3(0)$: pangkat nol $I_3$, pangkat satu $N$, pangkat tiga $O$.

E8. Jika semua $|\lambda|\lt 1$, setiap blok nilpoten nol setelah cukup banyak pangkat, sedangkan pada blok $\lambda\ne0$ suku $\binom{k}{j}\lambda^{k-j}$ menuju nol karena faktor geometrik mengalahkan polinomial berderajat tetap. Maka $J^k\to O$ dan $A^k=PJ^kP^{-1}\to O$. Arah balik: pada setiap vektor eigen kompleks tak nol, $\lambda^kx=A^kx\to0$, sehingga $|\lambda|\lt 1$.

E9. Jika ada $|\lambda|\gt 1$, pangkat pada vektor eigen tumbuh tak terbatas. Jika $|\lambda|=1$ dengan blok ukuran setidaknya dua, entri superdiagonal pangkat blok bermodulus $k$ dan tumbuh. Keserupaan invertibel tidak bisa mengubah urutan matriks tak terbatas menjadi terbatas. Sebaliknya jika semua modulus paling besar satu dan blok pada modulus satu hanya berukuran satu, pangkat blok lainnya menuju nol, sementara pangkat blok unit tetap bermodulus satu. Gabungan blok terbatas, dan keserupaan tetap mempertahankan keterbatasan.

E10. Karena kedua nilai eigen $1/4$, deret konvergen. $I-A=\begin{bmatrix}3/4&-1/2\\0&3/4\end{bmatrix}$, sehingga inversnya

```math
\sum_{k=0}^\infty A^k=\begin{bmatrix}4/3&8/9\\0&4/3\end{bmatrix}.
```

Limit iterasi adalah perkalian invers tersebut dengan $(1,1)^T$, yaitu $(20/9,4/3)^T$.

## Cek penguasaan

Pastikan Anda dapat menentukan ukuran blok hanya dari dimensi kernel pangkat, menjelaskan mengapa pilihan preimage sembarang dapat menghalangi rantai, dan membuktikan keberadaan basis kompatibel melalui hasil bagi.

Jika perbedaan antara basis eigen biasa dan basis Jordan masih samar, ulangi soal 34 dan E1. Jika terbiasa menyimpulkan stabilitas hanya dari modulus satu tanpa memeriksa ukuran blok, ulangi E8–E9. Aplikasi eksponensial matriks dan sistem dinamis menggunakan hasil Jordan ini sebagai fondasi.
