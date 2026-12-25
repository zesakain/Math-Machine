# Bab 15.1 C — Konstruksi Cauchy, desimal, dan keunikan sistem real

Pada bagian sebelumnya kita membangun bilangan menggunakan potongan Dedekind. Sekarang kita akan membangun sistem yang sama melalui pendekatan yang berbeda: barisan rasional yang Cauchy, lalu representasi desimal.

Pertanyaan terakhir bahkan lebih penting. Jika ada dua konstruksi yang kelihatannya sama sekali berbeda, mengapa keduanya disebut bilangan real? Jawabannya tidak bergantung pada kesamaan bentuk objek, melainkan pada adanya isomorfisme medan terurut lengkap.

**Prasyarat:** medan terurut bilangan rasional, sifat Archimedean rasional, kelas ekuivalensi, barisan Cauchy, nilai absolut, supremum dan potongan Dedekind (bagian sebelumnya).

**Rujukan:** R4, Michael Spivak, *Calculus*, Bab 29 hlm. 588–600 (potongan Dedekind sebagai konstruksi utama; alternatif Cauchy dan desimal pada latihan 1–2 hlm. 598–600) dan Bab 30 hlm. 601–606 (keberadaan serta keunikan isomorfisme medan terurut lengkap). Contoh, perluasan pembuktian, dan latihan disusun sendiri.

Selama membangun objek baru, kita **tidak** mengasumsikan kelengkapan real atau keberadaan limit irasional di dalam $\mathbb Q$. Semua langkah menggunakan rasional, logika ekuivalensi, serta sifat bilangan asli. Baru setelah operasi dan kelengkapan terbukti, kita berhak menyebut objek yang dihasilkan sebagai suatu sistem real.

## CII15.06 — Penyelesaian Cauchy dari rasional

### Barisan rasional Cauchy tanpa mengasumsikan limit

Istilah *completion* atau penyelesaian dalam analisis berarti memperluas sistem jarak sehingga setiap barisan Cauchy memperoleh limit dalam sistem baru. Cauchy merujuk pada Augustin-Louis Cauchy.

Ambil himpunan semua barisan $(a_n)$ dengan $a_n\in\mathbb Q$, dan sebut barisan itu Cauchy rasional jika

```math
\forall\varepsilon\in\mathbb Q,\ \varepsilon\gt 0,\
\exists N\in\mathbb N,\
\forall m,n\ge N:\quad |a_n-a_m|\lt \varepsilon.
```

Toleransi di sini **rasional**. Tidak ada limit real yang diasumsikan. Barisan rasional menuju nol dalam pengertian berikut jika untuk setiap toleransi rasional positif $\varepsilon$, semua $n$ pada ekor memenuhi $|a_n|\lt \varepsilon$. Definisi ini bermakna di $\mathbb Q$ saja.

Setiap barisan rasional Cauchy terbatas oleh bilangan rasional. Ambil toleransi satu. Terdapat $N$ dengan $|a_n-a_N|\lt 1$ bagi semua $n\ge N$. Maka ekor dibatasi $|a_N|+1$ dan bagian awal berhingga. Pilih batas rasional $M\gt 0$ yang lebih besar daripada semua batas tersebut.

### Menyatukan barisan yang ekuivalen

Sebuah bilangan baru seharusnya tidak berubah hanya karena cara pendekatannya berbeda.

Dua barisan rasional Cauchy $(a_n),(b_n)$ disebut ekuivalen, ditulis $(a_n)\sim(b_n)$, jika $a_n-b_n$ menuju nol dalam pengertian rasional tadi.

Relasi ini memenuhi:

- Refleksif: $a_n-a_n=0$.
- Simetris: $|b_n-a_n|=|a_n-b_n|$.
- Transitif: jika $a-b\to0$ dan $b-c\to0$, toleransi $\varepsilon/2$ untuk masing-masing dan ketaksamaan segitiga memberi $|a_n-c_n|\lt \varepsilon$ pada ekor.

Untuk setiap barisan Cauchy $a=(a_n)$, kelas $[a]$ adalah himpunan seluruh barisan Cauchy yang ekuivalen dengannya. Jika dua kelas mempunyai anggota bersama, transitivitas menunjukkan kelas-kelas itu sama. Jadi kelas membentuk partisi: tidak mungkin tumpang tindih tanpa sama seluruhnya.

Definisikan sistem baru $\mathcal C$ sebagai himpunan semua kelas ekuivalensi ini.

Contoh: barisan $2+1/n$ dan $2-1/n$ ekuivalen, karena selisih $2/n\to0$ (toleransi rasional). Keduanya berada pada kelas barisan konstan 2. Kita belum perlu menyatakan bahwa suatu barisan menuju bilangan real; kelas itu sendiri adalah objek baru.

### Operasi medan

Definisikan penjumlahan, negasi, dan perkalian melalui wakil:

```math
[a]+[b]=[(a_n+b_n)],\qquad
-[a]=[(-a_n)],\qquad
[a][b]=[(a_nb_n)].
```

Ada dua hal yang harus diperiksa. Pertama, hasil operasi pada wakil tetap barisan rasional Cauchy. Kedua, mengganti wakil dengan wakil ekuivalen menghasilkan kelas yang sama.

Untuk jumlah, ambil toleransi separuh pada masing-masing barisan. Untuk negasi, jarak selisih tidak berubah.

Untuk perkalian, karena wakil Cauchy terbatas oleh $M_a,M_b\gt 0$ rasional,

```math
|a_nb_n-a_mb_m|
\le M_a|b_n-b_m|+M_b|a_n-a_m|.
```

Pilih kedua selisih kurang dari $\varepsilon/(M_a+M_b+1)$. Maka produk Cauchy.

Jika $a\sim a'$ dan $b\sim b'$, gunakan

```math
|a_nb_n-a_n'b_n'|
\le M_a|b_n-b_n'|+M_{b'}|a_n-a_n'|,
```

dengan $M_{b'}$ batas rasional wakil $b'$. Ruas kanan menuju nol dalam pengertian rasional, sehingga produk tidak bergantung pada wakil. Penjumlahan memakai argumen yang lebih langsung dari ketaksamaan segitiga; negasi memakai kesamaan nilai absolut.

### Menanamkan bilangan rasional

Untuk setiap $q\in\mathbb Q$, definisikan $\iota(q)=[(q,q,q,\ldots)]$. Jika $q\ne r$, selisih konstan $q-r\ne0$ tidak menuju nol; misalnya ambil toleransi $|q-r|/2$. Jadi $\iota$ injektif.

Operasi kelas mempertahankan penjumlahan, negasi, dan perkalian rasional. Kita sebut $\iota(0)$ dan $\iota(1)$ sebagai elemen nol dan satu pada $\mathcal C$, dan keduanya berbeda karena injektivitas.

Sifat asosiatif, komutatif, distributif, identitas, serta invers penjumlahan sekarang berasal dari kesamaan suku demi suku di $\mathbb Q$. Misalnya $(a_nb_n)c_n=a_n(b_nc_n)$ untuk setiap indeks, maka kelas kedua hasil sama. Tidak ada penggunaan kelengkapan.

### Invers perkalian: penyebut harus menjauhi nol

Bagian yang tidak otomatis adalah keberadaan invers bagi kelas tak nol.

**Lemma.** Jika $(a_n)$ Cauchy tetapi tidak ekuivalen dengan barisan nol, maka ada rasional $\delta\gt 0$ dan indeks $N$ sehingga $|a_n|\ge\delta$ bagi semua $n\ge N$.

Bukti: negasi menuju nol memberi rasional $\varepsilon_0\gt 0$ dan, untuk setiap ambang, suatu indeks sesudahnya dengan $|a_n|\ge\varepsilon_0$. Ambil ambang Cauchy untuk toleransi $\varepsilon_0/2$. Pilih satu indeks $m$ pada ekor tersebut dengan $|a_m|\ge\varepsilon_0$. Bagi semua $n$ pada ekor yang sama,

```math
|a_n|\ge |a_m|-|a_n-a_m|\gt \varepsilon_0/2.
```

Ambil $\delta=\varepsilon_0/2$. Seluruh suku ekor menjauhi nol. Lebih jauh, semua suku ekor berada pada sisi tanda yang sama dengan $a_m$, sebab jarak ke $a_m$ kurang dari separuh besarnya.

Untuk $[a]\ne0$, definisikan wakil invers $b_n=1/a_n$ pada ekor yang bebas nol. Isi bagian awal dengan nilai rasional sembarang, misalnya nol. Karena

```math
|b_n-b_m|=\frac{|a_n-a_m|}{|a_na_m|}
\le\frac{|a_n-a_m|}{\delta^2},
```

barisan $b$ Cauchy. Pada seluruh ekor, $a_nb_n=1$; bagian awal berbeda bila ada, tetapi selisih dari barisan konstan satu akhirnya nol. Maka $[a][b]=1$.

Invers ini unik dari aksioma perkalian: jika $[a][b]=[a][c]=1$, kalikan persamaan yang sesuai untuk mendapatkan $[b]=[c]$. Jadi pilihan wakil atau pengisian awal tidak mengubah kelas invers. Secara langsung pun, jika $a\sim a'$ dan kedua ekornya menjauhi nol, selisih $1/a_n-1/a_n'$ menuju nol.

Dengan demikian $\mathcal C$ adalah medan.

### Menetapkan urutan

Definisikan kelas $[a]$ positif jika ada rasional $\delta\gt 0$ dan indeks $N$ dengan $a_n\ge\delta$ untuk semua $n\ge N$.

Definisi ini sengaja lebih kuat daripada "semua suku ekor positif". Misalnya $1/n$ selalu positif, tetapi berada pada kelas nol. Kita membutuhkan jarak positif tetap dari nol.

Jika $a\sim b$ dan $a_n\ge\delta$ pada ekor, maka $|a_n-b_n|\lt \delta/2$ pada ekor lebih jauh, sehingga $b_n\gt \delta/2$. Positivitas tidak bergantung pada wakil.

Lemma sebelumnya memastikan setiap kelas tak nol mempunyai wakil yang akhirnya positif jauh dari nol atau negatif jauh dari nol. Kedua kemungkinan tidak bisa terjadi sekaligus. Untuk kelas nol, syarat positif gagal. Ini trikotomi.

Jika $[a],[b]\gt 0$ dengan batas bawah rasional $\delta_a,\delta_b$, maka $a_n+b_n\ge\delta_a+\delta_b$ dan $a_nb_n\ge\delta_a\delta_b$ pada ekor bersama. Jadi jumlah dan produk kelas positif tetap positif.

Tetapkan $A\lt B$ jika $B-A$ positif. Trikotomi, transitivitas, dan kompatibilitas dengan penjumlahan serta perkalian oleh kelas positif mengikuti dari sifat kerucut positif tadi. Rasional positif tertanam menjadi kelas positif, sehingga $\iota$ mempertahankan urutan. Kini $\mathcal C$ medan terurut.

Sebagai fakta bantu, jika suatu wakil akhirnya nonnegatif, kelasnya $\ge0$: kelas negatif akan memaksa wakil akhirnya $\le-\delta$, kontradiksi.

### Archimedean dan kepadatan rasional dalam $\mathcal C$

Setiap kelas $A=[a]$ mempunyai batas rasional karena wakil terbatas. Misalnya $|a_n|\le M$, maka di medan baru $-\iota(M)\le A\le\iota(M)$, sebab perbedaan wakil dengan batas tersebut nonnegatif.

Untuk setiap rasional $\varepsilon\gt 0$, pilih $N$ dari sifat Cauchy dengan toleransi $\varepsilon/2$, dan $q=a_N$. Bagi semua $n$ pada ekor, $|a_n-q|\lt \varepsilon/2$. Maka

```math
|A-\iota(q)|\lt \iota(\varepsilon).
```

Mengapa tanda ketat sah pada kelas? Karena wakil untuk $\varepsilon\pm(a_n-q)$ memiliki batas bawah $\varepsilon/2\gt 0$.

Jika $A\gt 0$, definisi positif memberi rasional $\delta\gt 0$ dengan $A\ge\iota(\delta)$. Jadi toleransi positif pada medan baru selalu dapat dibatasi dari bawah oleh rasional positif yang lebih kecil.

Hasil ini memberi sifat Archimedean: setiap kelas dibatasi bilangan bulat dari atas. Ia juga memberi kepadatan: bila $A\lt B$, pilih rasional $\varepsilon\gt 0$ cukup kecil dibanding $B-A$ (dari batas positif tadi). Aproksimasi titik tengah $(A+B)/2$ oleh $\iota(q)$ dengan galat $\lt \iota(\varepsilon)$, sehingga $A\lt \iota(q)\lt B$. Tidak memakai supremum real di sini.

Selanjutnya kita sering menulis $q$ untuk $\iota(q)$ agar notasi ringan, tetapi harus diingat bahwa rasional telah ditanamkan sebagai kelas konstan.

### Kelengkapan Cauchy: pembuktian diagonal tanpa lingkaran

Kita akan menunjukkan bahwa setiap barisan Cauchy $(A_k)$ dalam $\mathcal C$ konvergen di $\mathcal C$, bukan mengasumsikannya.

Barisan tersebut disebut Cauchy jika bagi setiap $\eta\gt 0$ dalam $\mathcal C$, ada $K$ sehingga $|A_k-A_l|\lt \eta$ bagi semua $k,l\ge K$. Cukup memeriksa toleransi rasional positif, karena setiap $\eta\gt 0$ mengandung batas bawah rasional positif.

Untuk setiap $k$, pilih rasional $r_k$ dengan

```math
|A_k-\iota(r_k)|\lt \iota(1/k).
```

Ini dapat dilakukan dari aproksimasi rasional yang baru dibuktikan. Memilih elemen pertama yang memenuhi dari daftar rasional tetap juga memberikan prosedur pemilihan eksplisit.

Untuk setiap rasional $\varepsilon\gt 0$, ambil $K$ sehingga untuk $k,l\ge K$, jarak $|A_k-A_l|\lt \iota(\varepsilon/3)$, serta $1/k,1/l\lt \varepsilon/3$. Ketaksamaan segitiga medan memberi

```math
\iota(|r_k-r_l|)
\le|\iota(r_k)-A_k|+|A_k-A_l|+|A_l-\iota(r_l)|
\lt \iota(\varepsilon).
```

Karena penanaman rasional mempertahankan urutan, $|r_k-r_l|\lt \varepsilon$ di $\mathbb Q$. Jadi $(r_k)$ adalah barisan rasional Cauchy. Ia menentukan kelas $A=[(r_k)]$ di $\mathcal C$.

Kita perlu membuktikan bahwa $A_k\to A$. Dari sifat Cauchy rasional, bagi setiap $\varepsilon\gt 0$ rasional, jika $k$ cukup besar maka $|r_n-r_k|\lt \varepsilon/2$ untuk semua $n$ cukup besar. Seperti pembuktian aproksimasi di atas, ini memberi $|A-\iota(r_k)|\lt \iota(\varepsilon)$. Di sisi lain $|A_k-\iota(r_k)|\lt 1/k$. Kedua bagian menuju nol dalam $\mathcal C$, sehingga $A_k\to A$.

Diagonal dimaksudkan sebagai memilih ringkasan rasional dari tiap kelas, menjadikannya satu wakil Cauchy baru. Kita tidak mengambil limit dari barisan rasional di suatu medan real yang sebelumnya sudah lengkap. Kita membuat kelas **baru** dari barisan itu.

### Dari kelengkapan Cauchy ke supremum

Kita belum selesai jika tujuan akhir adalah medan terurut dengan sifat batas atas terkecil. Buktikan sifat LUB dari hasil yang sudah diperoleh.

Ambil himpunan tidak kosong $S\subset\mathcal C$ yang terbatas atas. Pilih rasional $l_0,u_0$ sedemikian sehingga $l_0$ bukan batas atas $S$, $u_0$ batas atas $S$, dan $l_0\lt u_0$. Ini mungkin karena setiap kelas dibatasi rasional dan $S$ memiliki setidaknya satu elemen serta satu batas atas.

Lakukan bisection: $m_k=(l_k+u_k)/2$. Jika $m_k$ batas atas $S$, ambil $l_{k+1}=l_k,u_{k+1}=m_k$. Jika bukan, ambil $l_{k+1}=m_k,u_{k+1}=u_k$. Setiap pasangan rasional memenuhi invarian yang sama dan

```math
u_k-l_k=\frac{u_0-l_0}{2^k}.
```

Karena interval bersarang, untuk $j,m\ge k$ kedua $l_j,l_m$ berada di $[l_k,u_k]$. Panjang rasional interval menuju nol, jadi $(l_k)$ Cauchy rasional. Kelas $L=[(l_k)]$ ada; $(u_k)$ ekuivalen dengan $(l_k)$ sebab selisih menuju nol. Maka $L$ berada di antara $l_k$ dan $u_k$ untuk setiap $k$: selisih wakil masing-masing pada ekor nonnegatif.

Jika ada $s\in S$ dengan $s\gt L$, pilih rasional $\varepsilon\gt 0$ lebih kecil dari jarak $s-L$. Untuk $k$ besar, $u_k-l_k\lt \varepsilon$, sehingga $u_k\lt s$ (sebab $L\ge l_k$). Ini kontradiksi karena $u_k$ batas atas.

Jika $z\lt L$, pilih rasional $\varepsilon\gt 0$ lebih kecil dari $L-z$. Untuk $k$ besar, $l_k\gt z$ karena $L\le u_k$ dan lebar interval kurang dari $\varepsilon$. Tetapi $l_k$ bukan batas atas, jadi ada $s\in S$ dengan $s\gt l_k\gt z$. Maka $z$ bukan batas atas.

Terbukti $L=\sup S$. Jadi konstruksi Cauchy menghasilkan medan terurut lengkap baik dalam arti Cauchy maupun dalam arti LUB.

## CII15.07 — Konstruksi desimal kanonis

### Apa objek baru yang ditetapkan?

R4 Bab 29 latihan 2 mengusulkan "bilangan desimal" sebagai pasangan

```math
D=(a,(d_1,d_2,\ldots)),
\qquad a\in\mathbb Z,\quad d_j\in\{0,1,\ldots,9\},
```

dengan syarat deret digit tidak akhirnya seluruhnya sembilan.

Intuisinya adalah $a+\sum_{j=1}^\infty d_j10^{-j}$. Namun sebelum kita memiliki operasi terhadap desimal, ekspresi itu hanyalah aturan pendekatan rasional, bukan jumlah tak hingga yang telah didefinisikan di real.

Bilangan bulat awal $a$ adalah bagian lantai, bukan tanda dari seluruh string. Contoh pasangan $a=-2$ dan digit $(5,0,0,\ldots)$ menggambarkan $-2+0.5=-1.5$, bukan $-2.5$. Konvensi ini memungkinkan urutan leksikografis yang seragam bagi bilangan positif maupun negatif.

Syarat tidak akhirnya 9 menghindari representasi ganda seperti $0.4999\ldots$ dan $0.5000\ldots$.

### Urutan leksikografis

Istilah *leksikografis* berkaitan dengan urutan seperti kamus. Untuk $D=(a,d)$ dan $E=(b,e)$, definisikan $D\lt E$ jika $a\lt b$, atau jika $a=b$ dan pada indeks pertama yang berbeda $d_k\lt e_k$.

Jika tidak ada indeks digit yang berbeda dan bagian bulat sama, pasangan identik. Karena indeks asli terurut baik, indeks pertama yang berbeda ada bagi dua barisan digit yang tidak sama.

Untuk memeriksa bahwa urutan ini konsisten dengan pendekatan rasional, definisikan pemotongan

```math
D_k=a+\sum_{j=1}^k d_j10^{-j}\in\mathbb Q.
```

Barisan pemotongan tak menurun dan bagi $m\gt k$,

```math
0\le D_m-D_k\le\sum_{j=k+1}^m9\cdot10^{-j}\lt 10^{-k}.
```

Jadi rasional Cauchy. Definisikan $\Phi(D)=[(D_k)]\in\mathcal C$ memakai konstruksi yang sudah dibuktikan sebelumnya. Tidak ada asumsi limit tambahan.

Jika bagian bulat $a\lt b$, maka $\Phi(D)\lt a+1\le b\le\Phi(E)$; tanda ketat pertama berasal dari larangan ekor akhirnya 9 (ada setidaknya satu digit kurang dari 9 sehingga terdapat celah rasional positif terhadap $a+1$).

Jika bagian bulat sama dan digit pertama berbeda pada $k$ dengan $d_k\lt e_k$, selisih awal $E_k-D_k\ge10^{-k}$. Ekor $D$ setelah $k$ kurang dari $10^{-k}$ dengan **celah tetap positif**: ada indeks $j\gt k$ dengan $d_j\lt 9$, sehingga ekor dibatasi $10^{-k}-10^{-j}$. Ekor $E$ nonnegatif. Maka untuk semua pemotongan cukup jauh,

```math
E_m-D_m\ge10^{-j}\gt 0.
```

Jadi $\Phi(E)-\Phi(D)$ adalah kelas positif. Dengan demikian $\Phi$ mempertahankan urutan dan injektif.

Ini alasan ketat mengapa desimal dengan ekor seluruh sembilan dilarang. Tanpa larangan itu, celah tetap bisa hilang dan dua string berbeda menjadi kelas yang sama.

### Semua kelas mempunyai representasi desimal

Ambil $A\in\mathcal C$. Karena sifat Archimedean yang sudah dibuktikan, terdapat bilangan bulat $a$ dengan $a\le A\lt a+1$. Contohnya, pilih dua bilangan bulat yang mengapit $A$, lalu pilih bilangan bulat terbesar di antara mereka yang masih $\le A$; pencarian ini hanya pada himpunan berhingga.

Tentukan digit secara serakah dari interval rasional:

- Pilih $d_1$ digit terbesar sehingga $D_1=a+d_1/10\le A$.
- Setelah memilih $D_k$, pilih $d_{k+1}$ terbesar sehingga $D_{k+1}=D_k+d_{k+1}10^{-(k+1)}\le A$.

Karena $D_k\le A\lt D_k+10^{-k}$, pilihan digit selalu ada dan terbesar maksimal sembilan. Maksimalitas memberi

```math
D_{k+1}\le A\lt D_{k+1}+10^{-(k+1)}.
```

Induksi memberi batas ini untuk semua $k$, sehingga $|A-D_k|\lt 10^{-k}$ dan kelas pemotongan sama dengan $A$.

Buktikan digit yang dihasilkan tidak akhirnya 9. Andaikan setelah posisi $k$ semua digit 9. Pemotongan lanjut menuju kelas rasional $D_k+10^{-k}$ dari rumus geometri; karena kita telah membuktikan $\Phi(D)$ secara kelas Cauchy sama dengan $A$, ini memaksa $A=D_k+10^{-k}$, bertentangan dengan ketaksamaan ketat dari konstruksi digit. Maka representasi kanonis.

Jadi $\Phi$ juga surjektif. Set desimal kanonis dan $\mathcal C$ terhubung melalui bijeksi urutan.

### Sifat LUB untuk urutan desimal

Karena $\Phi$ bijeksi yang mempertahankan urutan dan $\mathcal C$ sudah terbukti lengkap, ambil himpunan desimal tidak kosong $B$ yang terbatas atas. Himpunan citra $\Phi(B)$ di $\mathcal C$ tidak kosong dan terbatas atas, memiliki supremum $S$. Ada desimal tunggal $D$ dengan $\Phi(D)=S$.

Untuk setiap $b\in B$, $\Phi(b)\le S$ memberi $b\le D$. Jika $E$ batas atas desimal lain, maka $\Phi(E)$ batas atas citra, sehingga $S\le\Phi(E)$ dan $D\le E$. Jadi $D=\sup B$. Ini pembuktian LUB untuk urutan desimal melalui konstruksi Cauchy yang telah lengkap, bukan menggunakan kelengkapan desimal yang sedang ditetapkan.

R4 latihan 2(a) juga mendorong pembuktian langsung melalui digit. Gagasan langsung: pilih bagian bulat dan digit secara bertahap, masing-masing maksimal di antara awalan anggota $B$ yang cocok dengan pilihan sebelumnya; jika kandidat diikuti sembilan seluruhnya, gantikan dengan string kanonis yang menaikkan digit sebelumnya (penyimpanan angka ke posisi sebelumnya sebanyak berhingga langkah). Kandidat adalah batas atas terkecil karena setiap desimal yang lebih kecil memiliki perbedaan pertama pada digit atau bagian bulat dan prefix kandidat dapat didekati oleh anggota $B$. Argumen melalui $\Phi$ di atas mengatasi kasus carry dan seluruhnya membuktikan sifat yang diminta tanpa asumsi baru tentang limit real.

### Operasi desimal tanpa carry tak berhingga

Jika $D,E$ memiliki pemotongan $D_k,E_k$ rasional berdesimal hingga, maka $D_k+E_k$ juga rasional dengan desimal hingga (dibaca memakai bentuk kanonis). Definisikan jumlah desimal melalui supremum dari semua jumlah pemotongan:

```math
D+E=\sup_k (D_k+E_k)'.
```

Tanda aksen berarti representasi desimal kanonis dari rasional berdesimal hingga. Supremum ada karena jumlah pemotongan dibatasi atas oleh, misalnya, jumlah dua batas bulat yang lebih besar.

Di $\mathcal C$, kelas pemotongan $D_k+E_k$ tepat $\Phi(D)+\Phi(E)$ dari definisi operasi kelas. Jumlah pemotongan tak menurun, dan menuju nilai itu dalam $\mathcal C$. Jika barisan tak menurun konvergen, limit adalah supremumnya: limit adalah batas atas (jika ada suku lebih besar, ekornya tidak bisa menuju limit lebih kecil), dan setiap bilangan lebih kecil dari limit bukan batas atas (dari definisi limit). Maka operasi desimal di atas konsisten dengan penjumlahan kelas.

**Perkalian untuk bilangan nonnegatif** dapat didefinisikan serupa:

```math
DE=\sup_k(D_kE_k)',\qquad D,E\ge0.
```

Pemotongan nonnegatif tak menurun, sehingga produk juga tak menurun dan menuju hasil produk di $\mathcal C$ (perkalian kelas dan boundedness memastikan). Hasil supremum tepat.

Untuk bilangan bertanda, pernyataan sumber R4 hlm. 600 bahwa perkalian didefinisikan "serupa" membutuhkan pembatasan. Jika salah satu operand negatif, produk pemotongan dari bawah tidak selalu mendekati hasil perkalian dari bawah. Contoh $D=-1$ dan $E=1/3=0.333\ldots$. Produk pemotongan $-0.3,-0.33,\ldots$ tak meningkat menuju $-1/3$. Supremumnya adalah $-0.3$, **bukan** hasil kali yang diinginkan.

Jadi definisikan negasi dan tanda melalui bijeksi $\Phi$: $-D$ ialah desimal unik dengan citra $-\Phi(D)$. Lalu untuk produk umum, ambil produk magnitudo nonnegatif dan tanda sesuai tanda kedua operand. Nol kali bilangan apa pun adalah nol. Dengan demikian $\Phi$ mempertahankan semua operasi.

Invers perkalian juga dapat ditransfer dari $\mathcal C$ melalui bijeksi; invers untuk desimal tak nol adalah preimage dari invers kelas. Maka operasi desimal membentuk medan terurut lengkap, bukan hanya urutan string.

Pembuktian ini menjelaskan bagaimana desimal menyatakan bilangan tanpa harus menjumlahkan carry tak berhingga dari sisi kanan.

## CII15.08 — Keunikan medan terurut lengkap

### Apa arti "sama"?

Kita telah memperoleh setidaknya tiga bentuk konstruksi: potongan Dedekind, kelas Cauchy, dan desimal. Objek masing-masing berbeda secara set-teoretis. Sebuah kelas barisan rasional bukan string digit, dan keduanya bukan potongan rasional.

Yang sama adalah struktur aljabar, urutan, dan kelengkapan. Istilah *isomorphism* berasal dari Yunani *isos* (sama) dan *morphē* (bentuk): pemetaan yang mempertahankan bentuk struktur.

Untuk medan terurut $F,G$, sebuah isomorfisme terurut adalah bijeksi $T:F\to G$ dengan

```math
T(x+y)=T(x)+T(y),\qquad
T(xy)=T(x)T(y),\qquad
x\lt y\Longrightarrow T(x)\lt T(y).
```

Ia mempertahankan nol dan satu: $T(0)=T(0)+T(0)$ memberi $T(0)=0$. Untuk satu, $T(1)T(x)=T(x)$ bagi semua $x$, dan surjektivitas memungkinkan memilih $T(x)=1$, sehingga $T(1)=1$.

Dari operasi tersebut, $T(-x)=-T(x)$ dan $T(x^{-1})=T(x)^{-1}$ bagi $x\ne0$. Invers dari bijeksi isotone pada urutan total juga mempertahankan urutan; bila $y_1\lt y_2$ tetapi preimage-nya terbalik, monotonicitas $T$ memberi kontradiksi.

### Menanamkan rasional di setiap medan terurut

Di medan terurut sembarang $F$, definisikan $n_F$ sebagai penjumlahan $n$ kali elemen satu bagi bilangan asli positif, $0_F$ untuk nol, dan negasi untuk bilangan bulat negatif.

Karena $1_F\gt 0$, penjumlahan positif memastikan $n_F\gt 0$ untuk $n\gt 0$. Tidak ada bilangan asli positif yang menghasilkan nol; medan terurut memiliki karakteristik nol.

Pemetaan bilangan bulat mempertahankan penjumlahan, perkalian, dan urutan (induksi/aksioma medan). Untuk $p/q\in\mathbb Q$, $q\gt 0$, definisikan

```math
\iota_F(p/q)=p_F(q_F)^{-1}.
```

Jika $p/q=r/s$, maka $ps=rq$ di $\mathbb Z$, sehingga $p_Fs_F=r_Fq_F$ dan hasil pembagian dalam medan sama. Jadi pemetaan terdefinisi baik. Ia mempertahankan operasi dan urutan; jika $p/q-r/s\gt 0$, pembilang selisih $ps-rq$ positif, penyebut $qs$ positif, maka citranya positif. Jadi injektif.

Semua medan terurut mempunyai salinan rasional alami ini, yang disebut medan prima dalam karakteristik nol. Untuk menyederhanakan notasi, kita menyebut $q$ untuk $\iota_F(q)$ ketika medan sudah jelas.

### Kelengkapan menyiratkan Archimedean

Andaikan medan terurut $F$ lengkap, yaitu setiap himpunan tidak kosong terbatas atas mempunyai supremum.

Jika himpunan bilangan asli tertanam terbatas atas, ambil supremumnya $s$. Bilangan $s-1$ bukan batas atas, sehingga ada $n_F\gt s-1$. Maka $(n+1)_F\gt s$, bertentangan dengan $s$ batas atas. Jadi bilangan asli tertanam tidak terbatas atas.

Akibatnya, untuk setiap $x\in F$ ada bilangan bulat tertanam $n\gt x$. Ini sifat Archimedean.

Kemudian salinan rasional rapat. Jika $x\lt y$, pilih bilangan asli $n$ sehingga $n_F\gt 1/(y-x)$, maka $1/n_F\lt y-x$. Pilih bilangan bulat $m$ terkecil dengan $m_F\gt n_Fx$; ia ada karena Archimedean dan himpunannya terbatas bawah dalam bilangan bulat. Maka $(m-1)_F\le n_Fx\lt m_F$ dan

```math
x\lt \iota_F(m/n)\le x+\iota_F(1/n)\lt y.
```

Rasional di dalam $F$ rapat tanpa perlu mengasumsikan representasi desimal atau limit real terlebih dahulu.

### Membangun isomorfisme melalui supremum

Misalkan $F,G$ dua medan terurut lengkap. Keduanya memiliki penanaman rasional $\iota_F,\iota_G$ dan keduanya Archimedean serta rasional rapat.

Untuk setiap $x\in F$, definisikan

```math
T(x)=\sup_G\{\iota_G(q):q\in\mathbb Q,\ \iota_F(q)\lt x\}.
```

Himpunan dalam $G$ ini tidak kosong (ada rasional di bawah $x$) dan terbatas atas (pilih rasional $r$ di atas $x$, maka $\iota_G(r)$ batas atas). Jadi supremum ada dari kelengkapan $G$.

Prosedur ini memiliki inti yang sama dengan potongan Dedekind: titik ditentukan oleh rasional di bawahnya.

### Persetujuan pada rasional

Jika $x=\iota_F(r)$ untuk $r\in\mathbb Q$, himpunan yang didefinisikan tepat salinan di $G$ dari $\{q:q\lt r\}$. Supremumnya $\iota_G(r)$: ia batas atas, dan bila $u\lt \iota_G(r)$, kepadatan rasional memberi $q$ dengan $u\lt \iota_G(q)\lt \iota_G(r)$, sehingga $u$ bukan batas atas.

Jadi $T(\iota_F(r))=\iota_G(r)$.

### Urutan ketat dan injektivitas

Jika $x\lt y$, himpunan rasional di bawah $x$ termuat dalam himpunan di bawah $y$, maka $T(x)\le T(y)$.

Pilih dua rasional $r,s$ dengan $x\lt \iota_F(r)\lt \iota_F(s)\lt y$, mungkin dari kepadatan. Karena $\iota_G(r)$ adalah batas atas bagi rasional di bawah $x$, dan $\iota_G(s)$ anggota himpunan bagi $y$, kendali supremum memberi

```math
T(x)\le\iota_G(r)\lt \iota_G(s)\le T(y).
```

Jadi $T$ meningkat ketat dan injektif.

### Surjektivitas

Ambil sembarang $z\in G$. Bentuk himpunan

```math
B=\{\iota_F(q):q\in\mathbb Q,\ \iota_G(q)\lt z\}.
```

Ia tidak kosong dan terbatas atas di $F$ dari kepadatan/Archimedean $G$ dan urutan rasional. Ambil $x=\sup_F B$.

Jika $T(x)\lt z$, pilih rasional $q$ dengan $T(x)\lt \iota_G(q)\lt z$. Karena $T$ meningkat ketat dan mempertahankan rasional, keadaan pertama memaksa $x\lt \iota_F(q)$. Tetapi $\iota_F(q)\in B$, bertentangan dengan $x$ batas atas.

Jika $z\lt T(x)$, pilih rasional $q$ dengan $z\lt \iota_G(q)\lt T(x)$. Maka $\iota_F(q)\lt x$. Karena $x=\sup B$, ada $\iota_F(r)\in B$ dengan $\iota_F(q)\lt \iota_F(r)$. Akibatnya $\iota_G(q)\lt \iota_G(r)\lt z$, bertentangan dengan pilihan $q$.

Dua kemungkinan tak sama mustahil, jadi $T(x)=z$. Pemetaan surjektif.

### Mempertahankan penjumlahan

Untuk setiap rasional kecil $\varepsilon\gt 0$, pilih rasional $r,s,t,u$ dengan

```math
\iota_F(r)\lt x\lt \iota_F(s),\quad s-r\lt \varepsilon,
\qquad
\iota_F(t)\lt y\lt \iota_F(u),\quad u-t\lt \varepsilon.
```

Ini mungkin dari kepadatan rasional (pilih masing-masing titik di dalam jarak $\varepsilon/2$ dari objek). Maka

```math
\iota_F(r+t)\lt x+y\lt \iota_F(s+u).
```

Terapkan urutan ketat $T$ dan persetujuan pada rasional:

```math
\iota_G(r+t)\lt T(x+y)\lt \iota_G(s+u).
```

Sementara $T(x)+T(y)$ juga berada di interval yang sama karena $\iota_G(r)\lt T(x)\lt \iota_G(s)$ dan $\iota_G(t)\lt T(y)\lt \iota_G(u)$.

Lebar interval kurang dari $2\iota_G(\varepsilon)$. Jadi selisih absolut dua calon hasil kurang dari $2\varepsilon$ untuk setiap rasional positif $\varepsilon$. Bila selisih positif, dari kepadatan rasional kita dapat memilih $\varepsilon$ terlalu kecil untuk memenuhi batas itu. Maka selisih harus nol.

```math
T(x+y)=T(x)+T(y).
```

Dari penjumlahan dan $T(0)=0$, kita juga memperoleh $T(-x)=-T(x)$.

### Mempertahankan perkalian

Pertama ambil $x,y\gt 0$. Pilih rasional $M\gt 0$ yang lebih besar daripada $x,y$ dalam medan $F$. Gunakan rasional pengapit seperti sebelumnya, tetapi pilih semuanya positif dan di bawah $M$, dengan lebar masing-masing $\lt \varepsilon$.

Dari urutan medan,

```math
\iota_F(rt)\lt xy\lt \iota_F(su).
```

Maka $T(xy)$ berada di antara $\iota_G(rt)$ dan $\iota_G(su)$, dan $T(x)T(y)$ juga berada di selang itu karena semua pengapit positif.

Lebarnya dalam rasional:

```math
su-rt=s(u-t)+t(s-r)\lt 2M\varepsilon.
```

Jadi selisih absolut kedua hasil di $G$ yang dipetakan kurang dari $2M\varepsilon$ untuk setiap rasional positif $\varepsilon$ (pilihan $M$ tetap). Dari kepadatan, selisih nol.

Untuk tanda umum, jika salah satu nol maka hasil nol. Jika salah satu negatif, gunakan $T(-x)=-T(x)$ dan hasil untuk pasangan positif. Jika keduanya negatif, gunakan $xy=(-x)(-y)$ dengan kedua faktor positif. Maka $T$ mempertahankan perkalian pada seluruh medan.

Jadi $T$ isomorfisme medan terurut lengkap.

### Keunikan isomorfisme

Andaikan $U:F\to G$ isomorfisme terurut lain. Ia harus mempertahankan 0 dan 1, sehingga bilangan bulat semua dipetakan ke salinannya, serta bilangan rasional dipertahankan dari invers dan perkalian.

Untuk setiap $x\in F$ dan $q,r$ rasional dengan $\iota_F(q)\lt x\lt \iota_F(r)$, maka $U(x)$ terletak di antara $\iota_G(q)$ dan $\iota_G(r)$. Pemetaan $T(x)$ juga di interval yang sama. Jika berbeda, kepadatan rasional memberi rasional di antara dua hasil; atau kita dapat memilih pengapit $q,r$ dengan lebar sekecil mungkin dan memperoleh kontradiksi. Maka $U(x)=T(x)$.

Jadi ada tepat satu isomorfisme medan terurut antara dua medan terurut lengkap. Secara khusus, satu-satunya automorfisme **terurut** dari sistem real ke dirinya adalah identitas.

Untuk medan real, bahkan automorfisme medan tanpa syarat urutan ternyata mempertahankan urutan, karena setiap bilangan positif adalah kuadrat tak nol (akar kuadrat positif diperoleh dari kelengkapan, seperti dibuktikan sebelumnya). Isomorfisme mempertahankan kuadrat, sehingga tanda positif terjaga. Tetapi untuk medan lain jangan menggeneralisasi tanpa alasan; misalnya konjugasi pada kompleks adalah automorfisme medan yang berbeda dari identitas, dan kompleks tidak mempunyai urutan medan standar.

### Apa yang dipindahkan oleh isomorfisme?

Semua persamaan aljabar yang memakai operasi medan dipertahankan. Misalnya jika $x^2+1=0$ memiliki solusi dalam satu medan, citranya solusi di medan lain. Jika suatu medan memiliki sifat setiap polinom monik derajat tertentu memiliki akar, sifat yang sama berlaku pada medan isomorfik dengan memetakan koefisien melalui invers isomorfisme. Karakteristik juga dipertahankan karena $1$ dipertahankan.

Untuk isomorfisme terurut, sifat supremum terjaga: jika $x=\sup A$, maka $T(x)$ batas atas $T(A)$; setiap batas atas lain mempunyai preimage batas atas $A$ dari surjektivitas dan urutan invers, sehingga tidak lebih kecil dari $T(x)$. Maka $T(x)=\sup T(A)$.

Komposisi dua isomorfisme adalah isomorfisme karena setiap sifat dipertahankan secara berturut. Invers bijeksinya pun isomorfisme.

### Mengapa fondasi ini penting?

Kita boleh memilih konstruksi yang paling nyaman: potongan untuk supremum, Cauchy untuk pendekatan numerik, desimal untuk representasi sehari-hari. Teorema yang dibuktikan memakai aksioma medan terurut lengkap tidak bergantung pada pilihan itu.

Bilangan real bukan harus "benar-benar" potongan atau "benar-benar" desimal. Kita mempunyai satu struktur matematis, unik sampai perubahan representasi yang mempertahankan seluruh struktur relevan.

## Latihan bertahap

Pada soal konstruksi Cauchy, bukti hanya boleh memakai rasional dan sifat yang sudah dibuktikan bagi $\mathcal C$. Jangan mengidentifikasi kelas dengan limit real yang belum dibangun.

### A. Ekuivalensi dan medan Cauchy (1–17)

1. Buktikan barisan rasional $1/n$ Cauchy menggunakan toleransi rasional.
2. Buktikan barisan rasional $(-1)^n/n$ Cauchy.
3. Tunjukkan $2+1/n$ dan $2-1/(n+1)$ ekuivalen.
4. Apakah barisan konstan 3 dan 4 ekuivalen? Gunakan definisi.
5. Buktikan transitivitas $\sim$ secara eksplisit dengan toleransi.
6. Jika $[a]\cap[b]$ tidak kosong, buktikan kedua kelas sama.
7. Buktikan setiap wakil rasional Cauchy terbatas oleh suatu rasional positif.
8. Jika $a,b$ rasional Cauchy, buktikan $a_n+b_n$ Cauchy.
9. Jika $a\sim a',b\sim b'$, buktikan $a+b\sim a'+b'$.
10. Buktikan produk dua barisan rasional Cauchy tetap Cauchy.
11. Buktikan produk kelas tidak bergantung pada wakil ekuivalen.
12. Untuk $a_n=3+1/n$ dan $b_n=2-1/n$, tentukan kelas jumlah dan produk.
13. Buktikan $\iota(q)=[(q,q,\ldots)]$ injektif dan mempertahankan operasi.
14. Mengapa barisan rasional Cauchy yang tidak ekuivalen nol akhirnya menjauhi nol? Berikan pembuktian.
15. Ambil wakil $a_1=0$ dan $a_n=2+1/n$ bagi $n\ge2$. Apakah kelas memiliki invers? Berikan wakil invers yang sah.
16. Mengapa definisi invers tidak bergantung pada perubahan berhingga bagian awal?
17. Buktikan komutativitas dan distributivitas pada kelas dengan merujuk persamaan suku demi suku.

### B. Urutan dan kelengkapan Cauchy (18–29)

18. Buktikan $[(1/n)]$ bukan kelas positif meski semua sukunya positif.
19. Buktikan $[(1-1/n)]$ positif menurut definisi kelas.
20. Jika $[a]\gt 0$ dan $a\sim b$, buktikan wakil $b$ memenuhi syarat positif.
21. Buktikan jumlah dan produk kelas positif tetap positif.
22. Jika $A\ne0$, jelaskan mengapa tepat salah satu $A$ dan $-A$ positif.
23. Buktikan rasional tertanam positif tepat ketika rasional asal positif.
24. Jika $|a_n|\le5$ untuk setiap indeks, beri batas bagi $[a]$ dan jelaskan dari urutan kelas.
25. Buktikan untuk setiap $A=[a]$ dan setiap $\varepsilon\gt 0$ rasional terdapat rasional $q$ dengan $|A-\iota(q)|\lt \iota(\varepsilon)$.
26. Buktikan kepadatan rasional tertanam di $\mathcal C$ menggunakan titik tengah dan aproksimasi rasional.
27. Jika $(A_k)$ Cauchy di $\mathcal C$, pilih $r_k$ rasional berjarak kurang dari $1/k$ terhadap $A_k$. Buktikan $(r_k)$ Cauchy rasional.
28. Dengan $A=[(r_k)]$ dari soal 27, buktikan $A_k\to A$.
29. Dalam proses bisection konstruksi supremum dengan interval awal $[-2,6]$, berapa lebar interval setelah lima tahap? Mengapa ujung kiri dan kanan ekuivalen sebagai barisan rasional?

### C. Desimal kanonis (30–40)

30. Pasangan desimal $(-3,(2,5,0,0,\ldots))$ mempunyai pemotongan berhingga yang mana, dan nilai kelasnya?
31. Tulis $-0.3$ sebagai pasangan dengan bagian bulat lantai dan digit nonnegatif.
32. Buktikan pemotongan desimal adalah barisan rasional Cauchy.
33. Bandingkan pasangan $(1,(2,3,4,0,\ldots))$ dan $(1,(2,3,5,0,\ldots))$ melalui leksikografis dan selisih pemotongan.
34. Tunjukkan apa yang salah dengan injektivitas pemetaan ke kelas jika ekor sembilan diizinkan; gunakan $0.3999\ldots$ dan $0.4000\ldots$.
35. Untuk rasional $A=7/8$, lakukan prosedur digit serakah sampai tiga digit.
36. Untuk rasional $A=-7/8$, temukan bagian bulat lantai dan tiga digit pertama.
37. Buktikan digit serakah tidak akhirnya 9.
38. Jelaskan mengapa bijeksi urutan $\Phi$ membawa sifat LUB dari $\mathcal C$ ke desimal.
39. Untuk $D=0.25$, $E=0.125$, hitung supremum jumlah pemotongan dan produk pemotongan nonnegatif.
40. Tunjukkan dengan $D=-2$, $E=0.666\ldots$ mengapa supremum produk pemotongan naif bukan produk yang diinginkan. Bagaimana memperbaikinya?

### D. Medan terurut lengkap dan isomorfisme (41–50)

41. Buktikan dalam medan terurut bahwa penjumlahan $n$ kali satu tidak mungkin menghasilkan nol bila $n\gt 0$.
42. Buktikan definisi $\iota_F(p/q)$ tidak bergantung pada representasi pecahan.
43. Buktikan kelengkapan LUB menyiratkan sifat Archimedean.
44. Deduksi kepadatan rasional tertanam dari sifat Archimedean.
45. Mengapa himpunan dalam definisi $T(x)$ pada bab ini tidak kosong dan terbatas atas?
46. Buktikan bahwa $T$ setuju dengan penanaman rasional.
47. Buktikan bahwa $T$ meningkat ketat dan injektif.
48. Buktikan bahwa $T(0)=0,T(1)=1$ untuk setiap isomorfisme medan, serta bahwa ia mempertahankan negasi dan invers.
49. Buktikan bahwa isomorfisme terurut membawa supremum menjadi supremum.
50. Jelaskan mengapa setiap automorfisme terurut medan terurut lengkap adalah identitas.

## Solusi latihan

1. Jika $m,n\ge N$, $|1/n-1/m|\le1/N$. Untuk rasional $\varepsilon\gt 0$, pilih bilangan asli $N\gt 1/\varepsilon$ menggunakan Archimedean rasional.
2. $|(-1)^n/n-(-1)^m/m|\le1/n+1/m\le2/N$ pada ekor. Pilih $N\gt 2/\varepsilon$.
3. Selisih $1/n+1/(n+1)$ mempunyai besar paling banyak $2/n\to0$ lewat toleransi rasional. Maka keduanya ekuivalen.
4. Tidak. Selisih konstan satu; toleransi $1/2$ tidak pernah terpenuhi.
5. Jika $a\sim b$ dan $b\sim c$, untuk $\varepsilon\gt 0$ rasional pilih ekor bersama sehingga $|a_n-b_n|,|b_n-c_n|\lt \varepsilon/2$. Ketaksamaan segitiga menghasilkan $|a_n-c_n|\lt \varepsilon$.
6. Ada wakil $c$ ekuivalen dengan kedua $a,b$. Transitif dan simetris memberi $a\sim b$. Untuk setiap wakil $x\in[a]$, transitivitas memberi $x\sim b$, sehingga $x\in[b]$. Arah terbalik serupa.
7. Ambil toleransi satu. Pada ekor $|a_n|\le|a_N|+1$. Pilih maksimum rasional atas batas ini dan nilai absolut dari berhingga banyak suku awal, kemudian tambahkan satu agar positif.
8. Untuk $m,n$ pada ekor, $|a_n-a_m|,|b_n-b_m|\lt \varepsilon/2$. Gunakan $|(a_n+b_n)-(a_m+b_m)|\lt \varepsilon$.
9. Selisih jumlah adalah $(a_n-a_n')+(b_n-b_n')$. Kedua suku pada ekor masing-masing bernilai absolut kurang dari $\varepsilon/2$, jadi selisih total menuju nol.
10. Ambil batas rasional $M_a,M_b$ pada kedua barisan. $|a_nb_n-a_mb_m|\le M_a|b_n-b_m|+M_b|a_n-a_m|$. Pilih kedua jarak kurang dari $\varepsilon/(M_a+M_b+1)$.
11. $|a_nb_n-a_n'b_n'|\le M_a|b_n-b_n'|+M_{b'}|a_n-a_n'|$. Ekuivalensi membuat ruas kanan menuju nol. Maka kelas hasil sama.
12. Jumlah wakil konstan lima, jadi kelas 5. Produk $(3+1/n)(2-1/n)=6-1/n-1/n^2$ ekuivalen dengan barisan konstan 6, karena selisih absolut paling banyak $2/n$.
13. Jika $q\ne r$, selisih konstan $q-r$ tidak menuju nol dengan toleransi $|q-r|/2$. Jadi injektif. Penjumlahan dan perkalian wakil konstan memberikan wakil konstan $q+r$ dan $qr$.
14. Ketidakekuivalenan dengan nol memberi $\varepsilon_0\gt 0$ rasional dan indeks-indeks sebesar apa pun dengan $|a_m|\ge\varepsilon_0$. Pilih ambang Cauchy toleransi $\varepsilon_0/2$, lalu satu $m$ dalam ekor dengan sifat tersebut. Setiap $n$ pada ekor memenuhi $|a_n|\ge|a_m|-|a_n-a_m|\gt \varepsilon_0/2$. Ia juga bertanda sama dengan $a_m$.
15. Ya. Ekor $a_n\gt 2$ memberi kelas tak nol (bahkan sama dengan kelas 2). Ambil $b_1=0$, $b_n=1/(2+1/n)$ bagi $n\ge2$. Barisan $b$ Cauchy karena penyebut menjauhi nol; produk wakil akhirnya satu.
16. Mengubah berhingga suku awal tidak memengaruhi kondisi Cauchy atau ekuivalensi, karena keduanya hanya menyangkut ekor. Produk dengan wakil asal tetap akhirnya satu, maka kelas invers sama. Keunikan invers juga memastikan tidak bergantung pilihan.
17. Misalnya $a_nb_n=b_na_n$ bagi semua $n$, jadi kelas produk sama. Untuk distributivitas, $a_n(b_n+c_n)=a_nb_n+a_nc_n$ bagi semua $n$, sehingga kedua hasil kelas sama. Persamaan suku demi suku sah di medan rasional.
18. Ia ekuivalen dengan nol, sebab $1/n\to0$ dalam pengertian rasional. Tidak ada batas bawah rasional positif yang berlaku di seluruh ekor.
19. Bagi $n\ge2$, $1-1/n\ge1/2$. Jadi wakil akhirnya dibatasi bawah oleh rasional positif $1/2$.
20. Jika $a_n\ge\delta\gt 0$ pada ekor dan $a-b\to0$, pilih ekor lebih jauh dengan $|a_n-b_n|\lt \delta/2$. Maka $b_n\gt \delta/2$, sehingga positif.
21. Pada ekor bersama, $a_n\ge\delta_a\gt 0$, $b_n\ge\delta_b\gt 0$. Jumlah $\ge\delta_a+\delta_b$ dan produk $\ge\delta_a\delta_b$. Keduanya memenuhi syarat positif.
22. Lemma jarak menjauhi nol memberi satu suku ekor dengan besar minimal $\varepsilon_0$ dan semua suku ekor dekat dengannya kurang dari $\varepsilon_0/2$. Jika suku itu positif, kelas $A$ positif; jika negatif, $-A$ positif. Kedua kemungkinan sekaligus kontradiksi karena wakil $a,-a$ tidak dapat keduanya dibatasi bawah positif pada ekor bersama.
23. Untuk $q\gt 0$, wakil konstan $q$ memiliki batas bawah positif $q$. Sebaliknya, jika $[(q)]$ positif, terdapat $\delta\gt 0$ dengan $q\ge\delta$, sehingga $q\gt 0$.
24. $-5\le[a]\le5$. Perbedaan wakil $5-a_n$ dan $a_n+5$ selalu nonnegatif, sehingga kedua kelas selisih tidak negatif.
25. Pilih ambang Cauchy toleransi $\varepsilon/2$ dan ambil $q=a_N$. Pada ekor $|a_n-q|\lt \varepsilon/2$. Wakil dari $\varepsilon\pm(a_n-q)$ dibatasi bawah $\varepsilon/2$, maka $-\varepsilon\lt A-q\lt \varepsilon$ dalam urutan kelas.
26. Jika $A\lt B$, selisih positif memiliki batas bawah rasional $\delta\gt 0$. Ambil titik tengah $C=(A+B)/2$ dan rasional $q$ dengan $|C-q|\lt \delta/4$. Karena jarak $C$ ke kedua ujung setidaknya $\delta/2$, diperoleh $A\lt q\lt B$.
27. Untuk toleransi rasional $\varepsilon$, ambil $k,l$ cukup besar agar $1/k,1/l\lt \varepsilon/3$ dan $|A_k-A_l|\lt \iota(\varepsilon/3)$. Ketaksamaan segitiga kelas memberi $|\iota(r_k)-\iota(r_l)|\lt \iota(\varepsilon)$. Karena penanaman mempertahankan urutan, $|r_k-r_l|\lt \varepsilon$ dalam rasional.
28. Rasional Cauchy memberi $|r_n-r_k|\lt \varepsilon/4$ untuk $n,k$ cukup besar. Jadi $|A-\iota(r_k)|\lt \iota(\varepsilon/2)$ dari urutan kelas. Pilih $k$ juga cukup besar agar $1/k\lt \varepsilon/2$. Segitiga memberi $|A-A_k|\lt \iota(\varepsilon)$. Setiap toleransi kelas positif mempunyai batas rasional dari bawah, sehingga ini konvergensi di $\mathcal C$.
29. Lebar awal delapan, setelah lima tahap $8/32=1/4$. Secara umum lebar setelah $k$ tahap $8/2^k\to0$. Kedua ujung Cauchy karena interval bersarang, dan selisih menuju nol, maka ekuivalen.
30. Pemotongan dari tiga digit dan seterusnya konstan $-3+0.25=-11/4=-2.75$. Kelasnya adalah rasional $-11/4$ tertanam.
31. Bagian lantai $-1$, karena $-1\le-0.3\lt 0$. Tambahan fraksinya $0.7$, jadi pasangan $(-1,(7,0,0,\ldots))$.
32. Untuk $m\gt k$, $0\le D_m-D_k\le\sum_{j=k+1}^m9\cdot10^{-j}\lt 10^{-k}$. Pilih $k$ cukup besar untuk toleransi rasional apa pun.
33. Bagian bulat sama, digit pertama berbeda posisi tiga, $4\lt 5$, jadi pasangan pertama lebih kecil. Pemotongan sejak posisi tiga konstan $1.234$ dan $1.235$, selisih $1/1000\gt 0$.
34. Pemotongan $0.3999\ldots$ pada orde $k$ adalah $0.4-10^{-k}$ bagi $k\ge1$, sedangkan $0.4000\ldots$ konstan $0.4$. Selisih menuju nol sehingga memetakan dua string berbeda ke kelas sama. Larangan ekor semuanya sembilan mencegah masalah ini.
35. $7/8=0.875$. Bagian bulat nol. Digit terbesar per langkah 8,7,5: $8/10\le7/8\lt 9/10$, $87/100\le7/8\lt 88/100$, $875/1000=7/8$. Digit berikut semua nol.
36. $-7/8=-1+1/8=-1+0.125$. Bagian lantai $-1$, digit 1,2,5, kemudian nol.
37. Jika setelah posisi $k$ semua digit sembilan, pemotongan menuju kelas rasional $D_k+10^{-k}$ dari jumlah geometri. Karena kelas tersebut juga sama dengan $A$ menurut konstruksi, ini bertentangan dengan $A\lt D_k+10^{-k}$ yang ketat pada setiap tahap.
38. Untuk himpunan desimal nonkosong terbatas atas, citra di $\mathcal C$ memiliki supremum $S$ dari kelengkapan yang telah dibuktikan. Tarik kembali melalui bijeksi $\Phi$. Karena $\Phi$ dan invers mempertahankan urutan, preimage $S$ adalah batas atas terkecil desimal.
39. Jumlah pemotongan tak menurun dan sejak tiga digit konstan $0.375$. Produk nonnegatif juga sejak tiga digit konstan $0.03125$. Supremum adalah masing-masing nilai konstan akhir.
40. Pemotongan $D=-2$ tetap, $E_k=0.6,0.66,0.666,\ldots$ (kelas $2/3$). Produk $-1.2,-1.32,-1.332,\ldots$, supremum $-1.2$ bila $k$ mulai satu, berbeda dari $-4/3$. Perbaikan: gunakan supremum produk magnitudo positif $2E_k$ lalu beri tanda negatif, atau transfer operasi melalui $\Phi$.
41. Satu positif dalam medan terurut. Jumlah dua positif tetap positif; induksi $1+\cdots+1$ selalu positif untuk $n\gt 0$, sehingga tidak nol.
42. Jika $p/q=r/s$ dengan $q,s\gt 0$, maka $ps=rq$ di $\mathbb Z$. Citra bilangan bulat mempertahankan perkalian, sehingga $p_Fs_F=r_Fq_F$. Kedua penyebut nonnol, kalikan invers masing-masing untuk memperoleh pencitraan yang sama.
43. Andaikan bilangan asli tertanam mempunyai supremum $s$. Karena $s-1$ lebih kecil dari supremum, ada $n\gt s-1$. Maka $n+1\gt s$ padahal $n+1$ anggota himpunan bilangan asli, kontradiksi. Jadi tak terbatas atas.
44. Bagi $x\lt y$ pilih $n$ besar sehingga $1/n\lt y-x$, mungkin dari Archimedean dengan $1/(y-x)\gt 0$. Pilih bilangan bulat terkecil $m\gt nx$ (ada dan dibatasi bawah karena Archimedean). Maka $m-1\le nx\lt m$, jadi $x\lt m/n\le x+1/n\lt y$.
45. Karena rasional rapat, ada rasional $q$ di bawah $x$. Ada pula rasional $r$ di atas $x$. Pada $G$, $\iota_G(r)$ adalah batas atas semua $\iota_G(q)$ untuk $\iota_F(q)\lt x$, karena kedua penanaman mempertahankan urutan rasional.
46. Untuk $x=\iota_F(r)$, himpunan yang dipakai adalah semua $\iota_G(q)$ dengan $q\lt r$. $\iota_G(r)$ batas atas, dan setiap objek $u\lt \iota_G(r)$ mempunyai rasional di antaranya sehingga bukan batas atas. Maka supremum tepat $\iota_G(r)$.
47. Jika $x\lt y$, pilih rasional $r,s$ dengan $x\lt \iota_F(r)\lt \iota_F(s)\lt y$. Maka $T(x)\le\iota_G(r)\lt \iota_G(s)\le T(y)$, jadi ketat. Injektivitas mengikuti trikotomi.
48. $T(0)=T(0)+T(0)$ memberi nol. Untuk satu, karena surjektif pilih $z$ dengan $T(z)=1$, sehingga $T(1)=T(1)T(z)=T(z)=1$. $T(x)+T(-x)=T(0)=0$, maka $T(-x)=-T(x)$. Untuk $x\ne0$, $T(x)T(x^{-1})=T(1)=1$, sehingga invers dipertahankan.
49. Bila $L=\sup A$, untuk tiap $a\in A$, $T(a)\le T(L)$, jadi batas atas. Jika $y$ batas atas lain bagi $T(A)$, $T^{-1}(y)$ batas atas $A$ dari urutan invers. Maka $L\le T^{-1}(y)$ dan $T(L)\le y$. Jadi supremum terpelihara.
50. Automorfisme mempertahankan 0,1, operasi, dan urutan, maka menetapkan setiap rasional tertanam. Jika suatu $x$ dipetakan ke nilai berbeda, pilih rasional di antaranya. Automorfisme menetapkan rasional itu tetapi akan membalik hubungan urutannya dengan $x$, kontradiksi. Jadi semua elemen ditetapkan.

## Evaluasi mandiri

1. Bangun relasi ekuivalensi barisan rasional Cauchy dan buktikan bahwa penjumlahan serta perkalian kelas terdefinisi baik. Jelaskan di mana boundedness digunakan.
2. Buktikan bahwa kelas tak nol memiliki invers dan bahwa definisi positif memberi kerucut positif serta trikotomi. Jangan memakai limit real yang belum dibangun.
3. Buktikan kelengkapan Cauchy $\mathcal C$ melalui pemilihan wakil rasional $r_k$ dengan jarak kurang dari $1/k$. Jelaskan mengapa argumentasi tidak melingkar.
4. Buktikan sifat LUB $\mathcal C$ melalui bisection rasional, dengan invarian ujung kiri bukan batas atas dan ujung kanan batas atas.
5. Buktikan pemetaan dari desimal kanonis ke kelas Cauchy injektif dan mempertahankan urutan. Jelaskan kasus digit pertama berbeda dan mengapa ekor 9 dilarang.
6. Buktikan setiap kelas Cauchy memiliki ekspansi desimal kanonis melalui pemilihan digit serakah. Deduksi sifat LUB urutan desimal.
7. Jelaskan mengapa definisi operasi desimal melalui supremum pemotongan benar untuk penjumlahan serta perkalian nonnegatif. Berikan kontra contoh untuk perkalian bertanda dan perbaikannya.
8. Untuk dua medan terurut lengkap, bangun isomorfisme melalui supremum salinan rasional. Buktikan persetujuan pada rasional, urutan ketat, dan surjektivitas.
9. Dalam konstruksi isomorfisme soal 8, buktikan preservasi penjumlahan dan perkalian (termasuk tanda umum) dengan pengapit rasional selebar $\varepsilon$.
10. Buktikan keunikan isomorfisme terurut dua medan lengkap, serta transfer sifat akar polinom dan supremum melalui isomorfisme. Berikan contoh isomorfisme medan kompleks nonidentitas tanpa menganggap kompleks sebagai medan terurut.

## Solusi evaluasi

1. Definisikan $a\sim b$ jika $a_n-b_n\to0$ dengan toleransi rasional. Refleksivitas karena selisih nol, simetris dari nilai absolut, transitivitas memakai dua toleransi $\varepsilon/2$. Untuk setiap wakil Cauchy, toleransi satu membatasi ekor dan bagian awal berhingga memberi batas rasional. Jumlah dua wakil Cauchy tetap Cauchy, dan mengganti wakil tidak mengubah kelas hasil sebab selisih jumlah dibatasi oleh jumlah dua selisih yang menuju nol. Untuk produk, jika $a,b$ dibatasi $M_a,M_b$, $|a_nb_n-a_mb_m|\le M_a|b_n-b_m|+M_b|a_n-a_m|$, sehingga Cauchy. Bila $a\sim a'$ dan $b\sim b'$, $|a_nb_n-a_n'b_n'|\le M_a|b_n-b_n'|+M_{b'}|a_n-a_n'|\to0$. Boundedness menjaga agar pengali yang berubah tidak memperbesar kesalahan kecil secara tak terkendali.
2. Negasi ekuivalensi nol memberi $\varepsilon_0\gt 0$ dan indeks pada setiap ekor dengan $|a_m|\ge\varepsilon_0$. Pilih ambang Cauchy toleransi $\varepsilon_0/2$, lalu satu indeks $m$ padanya. Bagi semua indeks pada ekor, $|a_n|\gt \varepsilon_0/2$ dan tanda $a_n$ tetap sama dengan $a_m$. Definisikan $b_n=1/a_n$ pada ekor dan sembarang nilai rasional di bagian awal; jarak $|b_n-b_m|\le|a_n-a_m|/\delta^2$ dengan $\delta=\varepsilon_0/2$, sehingga $b$ Cauchy. Produk akhirnya satu, jadi invers. Positif didefinisikan oleh batas bawah rasional tetap positif pada ekor; penggantian wakil ekuivalen mengubah batas paling banyak separuh pada ekor baru. Tanda tetap lemma memastikan setiap kelas tak nol tepat positif atau negatif. Nol tidak positif. Jumlah dan perkalian dua positif mempunyai batas bawah positif berupa jumlah dan produk dua batas rasional. Ini kerucut positif yang memberi urutan medan, tanpa mengambil limit di real.
3. Untuk tiap kelas $A_k$ pilih rasional $r_k$ dengan $|A_k-\iota(r_k)|\lt 1/k$ melalui kepadatan yang berasal dari wakil Cauchy. Karena $A_k$ Cauchy, untuk toleransi rasional $\varepsilon\gt 0$, pilih ekor sehingga jarak antarkelas dan masing-masing $1/k,1/l$ kurang dari $\varepsilon/3$. Maka $|r_k-r_l|\lt \varepsilon$ dari ketaksamaan segitiga dan injeksi urutan rasional. Barisan $(r_k)$ Cauchy rasional memberi objek baru $A=[r]$ **menurut definisi**. Pada ekor $|r_n-r_k|$ kecil seragam untuk $n,k$ besar, sehingga jarak kelas $|A-\iota(r_k)|$ kecil. Tambahkan jarak $|A_k-\iota(r_k)|\lt 1/k$. Maka $A_k\to A$ dalam medan baru. Tidak ada langkah yang menyimpulkan barisan rasional harus mempunyai limit rasional atau memanggil kelengkapan real luar; limit baru ialah kelas yang baru dibuat.
4. Untuk himpunan tidak kosong $S$ terbatas atas dalam $\mathcal C$, pilih rasional $l_0$ di bawah satu anggota, dan rasional $u_0$ di atas satu batas atas. Pada setiap langkah, titik tengah rasional bisa merupakan batas atas atau tidak. Jika ya, jadikan ujung kanan; jika tidak, ujung kiri. Interval bersarang berlebar $(u_0-l_0)/2^k$, ujung kiri Cauchy dan ujung kanan ekuivalen. Definisikan $L=[l_k]$. Untuk setiap $k$, $l_k\le L\le u_k$ karena perbedaan wakil ekor tidak negatif. Jika $s\gt L$ untuk anggota $s\in S$, pilih lebar lebih kecil dari $s-L$ melalui rasional positif; $u_k\lt s$ bagi $k$ besar, kontradiksi dengan batas atas. Jika $z\lt L$, pilih lebar lebih kecil dari $L-z$; $z\lt l_k$, dan $l_k$ bukan batas atas sehingga $z$ bukan batas atas. Jadi $L=\sup S$.
5. Pemotongan $D_k=a+\sum_{j=1}^k d_j10^{-j}$ Cauchy karena ekor beda dua pemotongan kurang dari $10^{-k}$. Definisikan $\Phi(D)=[D_k]$. Jika bagian bulat $a\lt b$, digit $D$ tidak semuanya sembilan sehingga ada celah rasional positif dari $a+1$, dan $\Phi(D)\lt a+1\le b\le\Phi(E)$. Jika bagian bulat sama, pada digit pertama berbeda ke-$k$ dengan $d_k\lt e_k$, selisih pemotongan awal setidaknya $10^{-k}$. Karena ekor $D$ tidak akhirnya 9, ada posisi $j\gt k$ dengan digit kurang dari sembilan, sehingga ekornya dibatasi $10^{-k}-10^{-j}$. Ekor $E$ nonnegatif. Jadi $E_m-D_m\ge10^{-j}$ pada ekor, memberi urutan kelas ketat. Ini sekaligus injektif (pasangan berbeda selalu terurut). Jika larangan ekor 9 ditiadakan, $0.999\ldots$ dan $1.000\ldots$ memetakan ke kelas satu, sehingga injektivitas gagal.
6. Pilih bilangan bulat lantai $a$ sehingga $a\le A\lt a+1$ dari Archimedean dan pencarian berhingga. Pada setiap tahap pilih digit terbesar dari 0 sampai 9 yang membuat pemotongan $D_k\le A$. Induksi $D_k\le A\lt D_k+10^{-k}$: digit berikut dapat dipilih karena bagian yang tersisa antara nol dan lebar interval. Maka kelas pemotongan sama dengan $A$. Jika digit akhirnya sembilan setelah posisi $k$, kelas pemotongan sama dengan $D_k+10^{-k}$, kontradiksi ketatnya batas atas tahap $k$. Jadi desimal kanonis dan $\Phi$ surjektif. Bijeksi urutan $\Phi$ membawa suatu himpunan desimal tak kosong terbatas atas ke himpunan demikian di $\mathcal C$; ambil supremum di sana lalu preimage-nya. Urutan kedua arah memastikan preimage menjadi batas atas terkecil, jadi LUB desimal terbukti.
7. Pemotongan $D_k,E_k$ tak menurun dan di $\mathcal C$ kelasnya tepat $D,E$. Jumlah pemotongan juga tak menurun, mewakili $D+E$, sehingga supremumnya sama dengan hasil itu (limit barisan monoton adalah supremum). Untuk $D,E\ge0$, produk pemotongan nonnegatif juga tak menurun; kelas produk sama dengan hasil medan dan supremum adalah limitnya. Namun $D=-1$, $E=1/3$ memberi produk $-0.3,-0.33,\ldots$ yang menuju $-1/3$ dari atas, sehingga supremumnya $-0.3$ (bila pemotongan mulai satu digit). Perbaikan: kalikan magnitudo nonnegatif lalu terapkan tanda, atau definisikan operasi melalui bijeksi ke $\mathcal C$.
8. Kelengkapan tiap medan memberi Archimedean: jika bilangan asli tertanam punya supremum $s$, ada $n\gt s-1$, sehingga $n+1\gt s$, kontradiksi. Archimedean memberi rasional rapat (pilih $n$ dengan $1/n\lt y-x$, dan $m$ bulat terkecil di atas $nx$). Setiap medan terurut memiliki penanaman rasional alami dari 0,1, operasi dan invers, yang terdefinisi baik dan menjaga urutan. Definisikan $T(x)=\sup_G\{\iota_G(q):\iota_F(q)\lt x\}$. Nonkosong dan bounded dari rasional bawah/atas. Untuk rasional $r$, supremum tepat $\iota_G(r)$ karena rasional rapat. Jika $x\lt y$, pilih rasional $r,s$ dengan $x\lt \iota_F(r)\lt \iota_F(s)\lt y$; maka $T(x)\le\iota_G(r)\lt \iota_G(s)\le T(y)$, memberi urutan ketat dan injeksi. Bagi $z\in G$, ambil $x=\sup_F\{\iota_F(q):\iota_G(q)\lt z\}$. Andaikan $T(x)\lt z$, pilih rasional antara keduanya; preimage rasional lebih dari $x$ tetapi anggota himpunan yang didefinisikan, kontradiksi. Jika $T(x)\gt z$, pilih rasional antara $z$ dan $T(x)$, preimage lebih kecil dari $x$ sehingga ada anggota himpunan yang lebih besar; citra anggota itu lebih besar dari $z$, kontradiksi. Maka $T(x)=z$.
9. Untuk setiap rasional $\varepsilon\gt 0$, pilih $r\lt x\lt s$ dan $t\lt y\lt u$ di salinan rasional medan $F$, lebar masing-masing kurang dari $\varepsilon$. Maka $r+t\lt x+y\lt s+u$. Karena $T$ menjaga urutan dan rasional, $T(x+y)$ serta $T(x)+T(y)$ berada di interval rasional yang sama di $G$ dengan lebar kurang dari $2\varepsilon$. Selisihnya nol karena dapat dibatasi sekecil mana pun oleh rasional positif. Untuk $x,y\gt 0$, pilih semua pengapit positif di bawah rasional tetap $M$; $rt\lt xy\lt su$. $T(xy)$ dan $T(x)T(y)$ di interval rasional yang sama di $G$. Lebarnya $su-rt=s(u-t)+t(s-r)\lt 2M\varepsilon$; selisih nol. Jika salah satu nol, preservasi produk langsung. Jika negatif, gunakan hasil positif bersama $T(-x)=-T(x)$ yang mengikuti preservasi jumlah. Jadi perkalian dijaga pada semua tanda.
10. Isomorfisme menetapkan rasional karena menetapkan 0,1 dan menjaga operasi serta invers. Jika dua isomorfisme terurut berbeda di $x$, kepadatan memberi rasional di antara kedua citra. Karena preimage rasional yang sama akan berada di dua sisi $x$ menurut kedua peta, urutan ketat memberi kontradiksi. Jadi unik. Untuk polinom, evaluasi dipertahankan oleh penjumlahan, perkalian, dan pemetaan koefisien; akar dapat dipindahkan ke citra, dan jika sifat berlaku untuk setiap polinom monik, tarik kembali koefisien melalui surjektivitas. Supremum dipertahankan karena citra batas atas adalah batas atas dan preimage setiap batas atas juga batas atas. Pada kompleks, konjugasi $a+bi\mapsto a-bi$ bijektif, menjaga jumlah dan produk, serta tidak identik karena $i$ dipetakan ke $-i$. Ia isomorfisme medan, tetapi bukan pernyataan isomorfisme medan terurut kompleks.

## Ringkasan dan audit belajar

Rasional Cauchy dapat dipakai untuk membangun objek baru tanpa mengasumsikan real. Kelas ekuivalensi mengidentifikasi wakil yang selisihnya menuju nol dalam rasional. Operasi kelas terdefinisi baik dari boundedness dan ketaksamaan segitiga; kelas tak nol memungkinkan invers dari ekor yang menjauhi nol. Urutan harus memakai batas bawah rasional positif tetap, bukan hanya tanda suku.

Kelengkapan Cauchy dibuktikan melalui pemilihan rasional dari setiap kelas, dan LUB dibuktikan melalui bisection rasional yang menjaga invarian batas atas. Desimal kanonis memiliki urutan leksikografis yang berkorespondensi dengan kelas Cauchy; larangan ekor 9 memastikan keunikan representasi. Operasi produk supremum dari pemotongan bawah hanya aman untuk nonnegatif, lalu tanda ditangani terpisah atau melalui bijeksi medan.

Setiap medan terurut lengkap bersifat Archimedean dan memiliki salinan rasional rapat. Supremum himpunan rasional di bawah suatu elemen membangun isomorfisme antar dua medan lengkap; pengapit rasional membuktikan preservasi operasi, dan kepadatan memastikan keunikan. Karena itu berbagai konstruksi bilangan real memberikan struktur yang sama sampai isomorfisme.

**Catatan cakupan sumber:** R4 Bab 29 latihan 1–2 secara eksplisit meminta pembangunan alternatif Cauchy dan desimal; pembuktian di sini menutup kelengkapan/LUB kedua model dan memberi koreksi tanda perkalian terhadap petunjuk singkat hlm. 600. R4 Bab 30 hlm. 601–606 dituntaskan sebagai pembuktian isomorfisme serta keunikan dan transfer sifat, meliputi keluarga latihan karakteristik, akar, komposisi dan konjugasi kompleks (tanpa mengklaim kompleks terurut).
