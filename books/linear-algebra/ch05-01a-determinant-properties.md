# Bab 5.1 A — Determinan dan sifat-sifatnya

Sebuah matriks persegi memuat banyak angka. Determinan merangkum sebagian sifat matriks dalam satu bilangan. Ia dapat menjawab apakah matriks dapat dibalik, tetapi tidak menyimpan seluruh informasi matriks.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §3.1 halaman cetak 77–82 dan §3.2 halaman 82–91 (PDF 83–97), termasuk seluruh latihan. Contoh, pembuktian tambahan, dan latihan di sini disusun mandiri. Invers, operasi baris, dan pivot merujuk pada LA02.

## LA05.01 — Definisi determinan, minor, dan tanda

### Dari satu bilangan ke matriks

Istilah **determinan** berasal dari bahasa Latin *determinare*, membatasi atau menentukan. Dalam aljabar linear, determinan sebuah matriks persegi $A$ adalah suatu bilangan yang ditulis $\det A$ atau $|A|$.

Garis vertikal dalam $|A|$ berarti determinan, bukan nilai mutlak matriks. Determinan bisa negatif. Dalam bab ini kita membatasi pembahasan pada entri real dan matriks persegi.

Untuk matriks satu baris dan satu kolom,

```math
\det[a]=a.
```

Untuk ukuran $2\times2$ kita sudah mengenal rumus

```math
\det\begin{bmatrix}a&b\\c&d\end{bmatrix}=ad-bc.
```

Sekarang kita akan membangun rumus ukuran umum sekaligus memastikan bahwa cara menghitungnya konsisten.

### Minor dan kofaktor

Jika $A$ berukuran $n\times n$ dengan $n\ge2$, hapus baris $i$ dan kolom $j$ dari $A$. Matriks tersisa berukuran $(n-1)\times(n-1)$. Namakan matriks tersisa $A_{ij}$.

Bilangan $M_{ij}=\det A_{ij}$ disebut **minor**, dari Latin *minor*, lebih kecil. Kofaktor (*cofactor*) didefinisikan sebagai

```math
C_{ij}=(-1)^{i+j}M_{ij}.
```

Tanda kofaktor membentuk pola papan catur, dengan tanda positif pada kiri atas. Untuk ukuran tiga,

```math
\begin{bmatrix}+&-&+\\-&+&-\\+&-&+\end{bmatrix}.
```

Minor adalah determinan matriks yang lebih kecil, sedangkan kofaktor telah memiliki tanda tambahan. Jangan mencampurkan keduanya.

Definisi rekursif determinan untuk $n\ge2$ dapat dibuat dengan memilih baris pertama:

```math
\det A=\sum_{j=1}^n a_{1j}(-1)^{1+j}\det A_{1j}.
```

Istilah **rekursif** berkaitan dengan kembali memakai aturan yang sama pada masalah lebih kecil. Ukuran menurun sampai kasus dasar $1\times1$. Dari definisi ini untuk ukuran dua langsung diperoleh $ad-bc$.

Kita dapat menggunakan konvensi determinan matriks kosong bernilai satu agar kofaktor pada ukuran satu juga bermakna. Konvensi itu adalah produk kosong; dalam bab ini pembuktian rekursif sudah cukup dengan kasus dasar ukuran satu.

### Mengapa bukan hanya aturan hafalan?

Definisi baris pertama memberikan satu bilangan secara unik. Namun kita ingin mengembangkan determinan dari baris atau kolom mana pun. Kita perlu membuktikan bahwa pilihan tersebut tidak mengubah hasil. Untuk itu kita memakai permutasi.

**Permutasi** dari $\{1,\ldots,n\}$ adalah penyusunan ulang semua indeks, tanpa pengulangan atau penghilangan. Kata ini berasal dari Latin *permutare*, menukar.

Tulis $\pi(i)$ sebagai kolom pilihan untuk baris $i$. Setiap suku

```math
\prod_{i=1}^n a_{i,\pi(i)}
```

mengambil tepat satu entri dari setiap baris dan setiap kolom.

Sebuah **inversi** dalam permutasi adalah pasangan posisi $i\lt j$ dengan $\pi(i)\gt \pi(j)$. Jika ada $N(\pi)$ inversi, definisikan tandanya

```math
\operatorname{sgn}(\pi)=(-1)^{N(\pi)}.
```

Contoh: daftar $(2,3,1)$ memiliki dua inversi, yaitu $2\gt 1$ dan $3\gt 1$. Tandanya positif.

Definisi melalui permutasi, juga disebut rumus Leibniz, adalah

```math
D(A)=\sum_{\pi}\operatorname{sgn}(\pi)\prod_{i=1}^n a_{i,\pi(i)}.
```

Penjumlahan mencakup seluruh $n!$ permutasi. Kita buktikan bahwa rumus ini sama dengan definisi rekursif, lalu memperoleh kebebasan ekspansi.

### Bukti konsistensi ekspansi baris

Pilih suatu baris $i$. Kelompokkan permutasi menurut $\pi(i)=j$.

Untuk setiap anggota kelompok, keluarkan pilihan pada baris $i$, kolom $j$. Sisa permutasi mengatur baris dan kolom yang tersisa, dengan urutan relatif masing-masing dipertahankan.

Misalkan terdapat $L$ nilai lebih kecil dari $j$ sebelum posisi $i$. Jumlah inversi yang melibatkan posisi $i$ terdiri dari

- nilai lebih besar dari $j$ sebelum posisi $i$: sebanyak $i-1-L$;
- nilai lebih kecil dari $j$ setelah posisi $i$: sebanyak $j-1-L$.

Totalnya $i+j-2-2L$. Bilangan ini mempunyai paritas sama dengan $i+j$. Inversi selain itu persis inversi dalam permutasi yang lebih kecil. Maka tanda permutasi asli sama dengan $(-1)^{i+j}$ dikalikan tanda permutasi sisa.

Setelah faktor $a_{ij}$ dikeluarkan dan semua permutasi sisa dijumlahkan, kelompok tersebut memberi $a_{ij}(-1)^{i+j}D(A_{ij})$. Jumlahkan terhadap semua $j$:

```math
D(A)=\sum_{j=1}^n a_{ij}(-1)^{i+j}D(A_{ij}).
```

Untuk $i=1$, rumus ini sama dengan definisi rekursif. Pada ukuran satu keduanya sama, sehingga induksi menunjukkan $D(A)=\det A$ untuk semua ukuran.

Karena $i$ dapat dipilih sembarang, ekspansi setiap baris menghasilkan determinan yang sama.

### Bukti konsistensi ekspansi kolom

Transpose menukar baris dan kolom. Rumus permutasi pada $A^T$ menghasilkan suku $\prod_i a_{\pi(i),i}$. Ganti indeks dengan $k=\pi(i)$, maka suku itu sama dengan $\prod_k a_{k,\pi^{-1}(k)}$.

Permutasi invers $\pi^{-1}$ mempunyai jumlah inversi sama dengan $\pi$. Sebuah inversi posisi $i\lt j$, $\pi(i)\gt \pi(j)$ bersesuaian dengan inversi pada posisi $\pi(j)\lt \pi(i)$ di permutasi invers, karena $\pi^{-1}(\pi(j))=j\gt i=\pi^{-1}(\pi(i))$.

Pergantian ini memasangkan seluruh suku dengan tanda sama. Maka $\det(A^T)=\det A$.

Lakukan ekspansi baris pada $A^T$ dan gunakan fakta bahwa minor yang bersesuaian merupakan transpose satu sama lain. Kita memperoleh

```math
\det A=\sum_{i=1}^n a_{ij}C_{ij}.
```

Jadi ekspansi kolom mana pun juga konsisten. Inilah dasar epistemik aturan kofaktor: rumus yang tampak berbeda adalah pengelompokan berbeda dari jumlah suku yang sama.

### Ukuran tiga

Terdapat enam permutasi untuk ukuran tiga. Tiga tanda positif dan tiga negatif menghasilkan

```math
\begin{aligned}
\det A={}&a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}
+a_{13}a_{21}a_{32}\\
&-a_{11}a_{23}a_{32}-a_{12}a_{21}a_{33}
-a_{13}a_{22}a_{31}.
\end{aligned}
```

Rumus ini tidak perlu dihafal jika kita sudah dapat menghitung melalui ekspansi kofaktor. Pola diagonal yang kadang digunakan untuk ukuran tiga tidak dapat digeneralisasikan begitu saja ke ukuran empat.

## LA05.02 — Ekspansi yang efisien dan bentuk khusus

### Contoh ekspansi dua cara

Ambil

```math
A=\begin{bmatrix}2&0&-1\\3&1&4\\0&2&3\end{bmatrix}.
```

Ekspansi baris pertama:

```math
\det A
=2\begin{vmatrix}1&4\\2&3\end{vmatrix}
+(-1)\begin{vmatrix}3&1\\0&2\end{vmatrix}
=2(3-8)-6=-16.
```

Ekspansi kolom pertama:

```math
\det A
=2\begin{vmatrix}1&4\\2&3\end{vmatrix}
-3\begin{vmatrix}0&-1\\2&3\end{vmatrix}
=2(-5)-3(2)=-16.
```

Hasilnya sama seperti yang telah dibuktikan.

Untuk mencari minor $M_{23}$, hapus baris kedua dan kolom ketiga. Matriks tersisa adalah $\begin{bmatrix}2&0\\0&2\end{bmatrix}$, jadi $M_{23}=4$ dan $C_{23}=-4$.

### Zero dan matriks sparse

Matriks **sparse** atau jarang berarti banyak entrinya nol. Kita pilih baris atau kolom dengan banyak nol karena suku $a_{ij}C_{ij}$ langsung bernilai nol ketika $a_{ij}=0$; tidak perlu menghitung minornya.

Jika seluruh satu baris atau satu kolom nol, determinannya nol.

Contoh ukuran empat:

```math
A=\begin{bmatrix}0&0&0&2\\1&2&3&0\\0&1&4&1\\2&0&1&3\end{bmatrix}.
```

Ekspansi hanya satu suku pada baris pertama:

```math
\det A=-2\begin{vmatrix}1&2&3\\0&1&4\\2&0&1\end{vmatrix}.
```

Determinannya yang lebih kecil adalah $1+16-6=11$, sehingga $\det A=-22$.

### Matriks segitiga

Untuk matriks segitiga atas, entri di bawah diagonal nol. Ekspansi kolom pertama hanya memakai entri $a_{11}$. Matriks minor $A_{11}$ juga segitiga atas.

Dengan mengulangi proses dan memakai induksi, kita memperoleh

```math
\det A=a_{11}a_{22}\cdots a_{nn}.
```

Untuk segitiga bawah, ekspansi baris pertama memberi bukti serupa. Matriks diagonal merupakan kedua jenis sekaligus.

Contoh $\operatorname{diag}(2,-5,3,4)$ mempunyai determinan $-120$. Matriks identitas mempunyai determinan satu.

Untuk blok diagonal

```math
M=\begin{bmatrix}A&0\\0&B\end{bmatrix},
```

dengan blok persegi berukuran $p$ dan $q$, setiap suku permutasi tak nol harus memetakan $p$ baris pertama ke $p$ kolom pertama, dan sisanya ke blok kedua. Tidak terdapat inversi silang antara kedua blok. Faktor tanda serta hasil kali entri terpisah menjadi kontribusi masing-masing blok.

Maka $\det M=(\det A)(\det B)$. Jika ada beberapa blok, hasil yang sama berlaku berulang. Teorema determinan blok umum akan dipelajari kemudian, bukan dengan menganggap blok sebagai skalar.

### Biaya perhitungan

Rumus permutasi memuat $n!$ suku potensial. Ekspansi rekursif penuh pada matriks rapat juga mempunyai biaya berorde faktorial. Jika ukuran dua dihitung dengan dua perkalian, dan ukuran $n\ge3$ menghitung semua $n$ minor secara terpisah serta $n$ perkalian koefisien, maka

```math
T(2)=2,\qquad T(n)=nT(n-1)+n.
```

Contohnya $T(3)=9$, $T(4)=40$; bukan $4!+4=28$.

Jadi rumus tepat $n!+n$ dalam R5a p79 tidak berlaku untuk strategi rekursif ini. Kesimpulan praktis sumber tetap benar: untuk matriks rapat berukuran besar, eliminasi biasanya jauh lebih hemat. Matriks jarang dapat menjadi pengecualian. Pembahasan biaya aritmetika telah dimulai dalam bagian faktorisasi.

## LA05.03 — Permutasi khusus, rekurensi, dan bilangan bulat

### Matriks permutasi dan antidiagonal

Jika $P$ merupakan matriks permutasi, setiap baris memiliki satu entri satu dan setiap kolom juga satu. Hanya ada satu suku rumus permutasi yang tak nol. Determinannya sama dengan tanda permutasi tersebut, yaitu $+1$ atau $-1$.

Pertukaran dua posisi memiliki tanda negatif. Untuk membuktikannya, pertukaran posisi bersebelahan mengubah jumlah inversi sebanyak satu dalam nilai mutlak: hubungan semua posisi lainnya tetap, sedangkan urutan pasangan tersebut dibalik. Pertukaran posisi $i\lt j$ dapat dilakukan dengan $2(j-i)-1$ pertukaran bersebelahan, suatu bilangan ganjil.

Maka matriks yang menukar dua baris identitas memiliki determinan $-1$. Matriks pembalikan urutan seluruh $n$ baris memiliki $n(n-1)/2$ inversi, karena setiap pasangan terbalik.

Untuk matriks antidiagonal dengan entri $d_1,\ldots,d_n$ pada posisi $(i,n+1-i)$ dan semua entri lain nol,

```math
\det A=(-1)^{n(n-1)/2}\prod_{i=1}^n d_i.
```

Untuk ukuran empat, pangkat tanda adalah enam sehingga positif; untuk ukuran tiga pangkatnya tiga sehingga negatif.

Jika entri tambahan hanya berada pada satu sisi antidiagonal, membalik kolom menjadikannya matriks segitiga. Rumus tetap dapat diterapkan dengan memperhitungkan tanda pembalikan kolom; sifat operasi kolom akan dibuktikan secara lengkap pada LA05.06.

### Determinan tridiagonal dan rekurensi

Matriks **tridiagonal** mempunyai kemungkinan entri tak nol hanya pada diagonal utama, satu diagonal tepat di atas, dan satu diagonal tepat di bawah.

Ambil keluarga ukuran $n$ dengan entri diagonal tiga, diagonal atas satu, diagonal bawah dua:

```math
A_n=\begin{bmatrix}
3&1&0&\cdots&0\\
2&3&1&\ddots&\vdots\\
0&2&3&\ddots&0\\
\vdots&\ddots&\ddots&\ddots&1\\
0&\cdots&0&2&3
\end{bmatrix}.
```

Namakan $D_n=\det A_n$. Ekspansi baris pertama memiliki dua suku: $3D_{n-1}$ dan minus determinan minor dari posisi $(1,2)$.

Dalam minor kedua, kolom pertama hanya memiliki satu entri tak nol, yaitu dua pada posisi pertama. Ekspansi kolom itu memberi $2D_{n-2}$. Jadi

```math
D_n=3D_{n-1}-2D_{n-2},\qquad n\ge2.
```

Kasus dasar $D_0=1$ (produk kosong) dan $D_1=3$. Maka $D_2=7$, $D_3=15$. Kita menduga $D_n=2^{n+1}-1$.

Uji induksi dengan memasukkan rumus untuk $n-1$ dan $n-2$:

```math
3(2^n-1)-2(2^{n-1}-1)=2^{n+1}-1.
```

Kasus dasar cocok, sehingga dugaan terbukti.

Jika diagonal dua serta kedua diagonal samping satu, proses serupa memberi $D_n=2D_{n-1}-D_{n-2}$. Dengan $D_0=1,D_1=2$, induksi memberi $D_n=n+1$. Ini adalah keluarga rekurensi yang diperiksa dalam R5a §3.1.

Lebih umum, untuk diagonal tetap $a$, diagonal atas $b$, dan bawah $c$, diperoleh

```math
D_n=aD_{n-1}-bcD_{n-2},\qquad D_0=1,\ D_1=a.
```

Perhitungan rekurensi memanfaatkan struktur matriks, sehingga tidak perlu mengulang seluruh ekspansi yang sama.

### Entri bulat dan konvers yang salah

Jika semua entri $A$ bilangan bulat, maka $\det A$ bilangan bulat. Rumus permutasi hanya menjumlahkan produk bilangan bulat dengan tanda positif atau negatif. Bukti melalui induksi kofaktor juga sah.

Kebalikannya salah. Matriks

```math
\begin{bmatrix}1/3&0\\0&6\end{bmatrix}
```

mempunyai determinan dua, meskipun terdapat entri bukan bulat. Determinan bulat tidak cukup untuk menyimpulkan setiap entri bulat.

## LA05.04 — Operasi baris dan perubahan determinan

### Sifat pertama: perkalian satu baris

Misalkan $B$ diperoleh dengan mengalikan baris ke-$i$ dari $A$ dengan skalar $c$. Pada ekspansi di baris tersebut, semua kofaktor tetap karena kita menghapus baris yang diubah.

```math
\det B=\sum_j ca_{ij}C_{ij}
=c\sum_j a_{ij}C_{ij}=c\det A.
```

Sifat ini berlaku juga untuk $c=0$, tetapi operasi baris elementer yang dapat dibalik hanya mengizinkan $c\ne0$.

Jika seluruh matriks $n\times n$ dikalikan $c$, setiap baris mengalami faktor $c$.

```math
\det(cA)=c^n\det A.
```

Ini berbeda dari mengalikan hanya satu baris.

### Sifat kedua: pertukaran dua baris

Jika $B$ diperoleh dari $A$ dengan pertukaran dua baris, maka $\det B=-\det A$.

Buktinya melalui permutasi: pertukaran dua baris memasangkan setiap suku produk dengan suku dari permutasi yang menukar dua posisi pilihan kolom tersebut. Pertukaran itu mengubah paritas inversi, sebagaimana terbukti pada LA05.03. Semua faktor produk sama setelah diatur ulang, tetapi tandanya berlawanan. Jadi seluruh jumlah berubah tanda.

Jika dua baris identik, menukar keduanya menghasilkan matriks yang sama. Maka $\det A=-\det A$ dan, karena entri real, $2\det A=0$ sehingga determinan nol.

Jika dua baris proporsional, keluarkan faktor skalar dari salah satu baris untuk membandingkan dengan matriks dua baris identik. Bila faktor nol, baris tersebut sudah nol. Dalam semua kasus determinan nol.

### Sifat ketiga: penambahan kelipatan baris

Ganti baris $R_j$ dengan $R_j+cR_i$, dengan $i\ne j$. Determinan tidak berubah.

Buktikan dengan ekspansi pada baris $j$. Kofaktor baris itu sama untuk matriks lama dan baru. Maka

```math
\det B=\sum_s(a_{js}+ca_{is})C_{js}
=\det A+c\sum_s a_{is}C_{js}.
```

Jumlah terakhir adalah determinan matriks yang baris $j$-nya diganti menjadi salinan baris $i$. Matriks tersebut mempunyai dua baris identik, sehingga determinannya nol.

Jadi $\det B=\det A$. Kita tidak pernah membutuhkan asumsi bahwa matriks awal invertibel.

Perhatikan bahwa determinan bersifat linear terhadap **satu baris saat semua baris lain tetap**. Sifat ini tidak berarti determinan linear terhadap penjumlahan seluruh matriks.

## LA05.05 — Kofaktor silang, dependensi, dan ledger eliminasi

### Identitas kofaktor silang

Gunakan kofaktor dari matriks $A$ yang sama. Dari ekspansi baris dan bukti tentang dua baris sama, kita memperoleh

```math
\sum_{s=1}^n a_{is}C_{js}=
\begin{cases}
\det A,&i=j,\\
0,&i\ne j.
\end{cases}
```

Jika $i=j$, ini adalah ekspansi biasa. Jika $i\ne j$, buat matriks dengan baris $j$ disalin dari baris $i$. Kofaktor pada baris $j$ tidak berubah karena baris tersebut dihapus ketika menghitung minor. Matriks baru memiliki dua baris identik dan determinan nol.

Identitas ini disebut ortogonalitas baris terhadap kofaktor silang dalam arti hasil kali titik sama dengan nol. Kita belum membutuhkan konsep sudut atau norm untuk membuktikannya. Identitas menjadi landasan adjugat pada bagian berikutnya.

Contoh untuk $A=\begin{bmatrix}2&3\\1&4\end{bmatrix}$, matriks kofaktornya adalah $\begin{bmatrix}4&-1\\-3&2\end{bmatrix}$. Baris pertama $A$ dengan baris kedua kofaktor memberi $2(-3)+3(2)=0$. Dengan kofaktornya sendiri memberi $2(4)+3(-1)=5=\det A$.

### Dependensi baris

Jika keluarga baris suatu matriks dependen, salah satu baris dapat dinyatakan sebagai kombinasi linear dari baris lainnya.

Kurangi baris itu dengan kombinasi yang sesuai melalui serangkaian operasi penambahan kelipatan baris lain. Hasilnya satu baris nol, dan setiap operasi mempertahankan determinan.

Maka determinan matriks awal nol.

Kita akan memperoleh kebalikannya melalui eliminasi. Syarat untuk kolom mengikuti transpose.

### Ledger atau catatan faktor eliminasi

Eliminasi Gaussian membawa matriks persegi menjadi bentuk eselon atas. **Ledger** dalam bahasa Inggris berarti catatan. Kita akan mencatat faktor perubahan determinan, agar tidak keliru antara determinan matriks awal dan matriks hasil eliminasi.

Misalkan kita melakukan $s$ pertukaran baris, beberapa penskalaan dengan faktor nonnol $c_1,\ldots,c_t$, serta penambahan kelipatan baris. Jika hasil akhir $U$ segitiga atas, maka

```math
\det U=(-1)^s(c_1\cdots c_t)\det A.
```

Jadi

```math
\det A=\frac{(-1)^s\prod_{i=1}^n u_{ii}}{c_1\cdots c_t}.
```

Jika tidak ada penskalaan, penyebut adalah produk kosong satu. Pertukaran baris ganjil membalik tanda; penambahan kelipatan tidak memerlukan faktor.

### Contoh dengan pertukaran dan penskalaan

Ambil

```math
A=\begin{bmatrix}0&1&2\\4&2&0\\2&3&1\end{bmatrix}.
```

Tukar baris pertama dan kedua. Kemudian bagi baris pertama baru dengan dua. Hasil sementara:

```math
\begin{bmatrix}2&1&0\\0&1&2\\2&3&1\end{bmatrix}.
```

Kurangi baris ketiga dengan baris pertama, lalu kurangi dua kali baris kedua dari baris ketiga.

```math
U=\begin{bmatrix}2&1&0\\0&1&2\\0&0&-3\end{bmatrix}.
```

Determinannya $-6$. Catat satu pertukaran dan satu faktor skala $1/2$. Maka

```math
\det A=\frac{-(-6)}{1/2}=12.
```

Pemeriksaan menggunakan ekspansi baris pertama: $-1(4\cdot1)+2(4\cdot3-2\cdot2)=-4+16=12$.

Perhatikan koreksi penting terhadap cara singkat membaca eselon: produk diagonal dengan tanda pertukaran hanya cukup jika baris tidak diskalakan. Normalisasi pivot mengubah determinan, sehingga faktornya perlu dicatat.

### Determinan dan invertibilitas

Eliminasi menghasilkan $U$ berbentuk segitiga atas melalui operasi elementer yang dapat dibalik. Karena semua faktor skala nonnol, $\det A=0$ jika dan hanya jika $\det U=0$.

Untuk eselon persegi, semua entri diagonal nonnol tepat ketika terdapat $n$ pivot. Jika pivot penuh, setiap diagonal merupakan pivot. Jika pivot kurang, eselon memiliki setidaknya satu baris nol, sehingga produk diagonal nol.

Dari LA02.09, $n$ pivot ekuivalen dengan invertibilitas. Akibatnya

```math
\det A\ne0\quad\Longleftrightarrow\quad
A\text{ invertibel}.
```

Jadi $\det A=0$ ekuivalen dengan singularitas, dependensi kolom, dan dependensi baris untuk matriks persegi. Determinan mendeteksi keberadaan invers, bukan menghitung seluruh invers secara otomatis.

## LA05.06 — Produk, transpose, invers, dan pangkat

### Determinan matriks elementer

Dari tiga sifat operasi baris, langsung diperoleh

- $\det D_i(c)=c$ untuk penskalaan baris;
- $\det P_{ij}=-1$ untuk pertukaran;
- $\det T_{ji}(c)=1$ untuk penambahan kelipatan.

Untuk setiap matriks elementer $E$ dan matriks persegi $A$ berukuran sama,

```math
\det(EA)=\det E\cdot\det A.
```

Ini adalah kasus khusus sifat produk, dibuktikan tanpa mengasumsikan sifat produk umum.

### Teorema produk

Untuk setiap dua matriks $A,B$ persegi berukuran sama,

```math
\det(AB)=\det A\,\det B.
```

**Kasus pertama:** $A$ invertibel. Kita sudah membuktikan bahwa $A=E_1\cdots E_k$ untuk beberapa matriks elementer.

Pakai sifat produk dengan faktor elementer berulang kali dari kiri. Maka $\det(AB)=\det E_1\cdots\det E_k\det B$. Dengan cara sama, $\det A=\det E_1\cdots\det E_k$. Jadi rumus terbukti.

**Kasus kedua:** $A$ singular. Andaikan $AB$ invertibel. Maka $A[B(AB)^{-1}]=I$. Suatu matriks persegi dengan invers satu sisi invertibel menurut LA02.09. Ini bertentangan dengan singularitas $A$.

Maka $AB$ singular dan $\det(AB)=0=\det A\det B$. Kedua kasus telah mencakup setiap $A$.

Tidak diperlukan $\det B\ne0$ pada kasus pertama. Bahkan jika $B$ singular, rumus tetap berlaku.

### Konsekuensi

Perkalian bilangan real komutatif. Karena itu $\det(AB)=\det(BA)$ untuk matriks persegi berukuran sama, walaupun $AB$ dan $BA$ tidak harus matriks yang sama.

Untuk bilangan bulat $k\ge1$, induksi memberi

```math
\det(A^k)=(\det A)^k.
```

Untuk $A^0=I_n$, determinannya satu. Jika $A$ singular, jangan menuliskan $0^0$ sebagai bukti; kasus pangkat nol langsung mengikuti definisi identitas.

Jika $A$ invertibel,

```math
1=\det I=\det(AA^{-1})=\det A\det(A^{-1}).
```

Maka $\det(A^{-1})=1/\det A$. Pangkat negatif mempunyai rumus analog jika invers ada.

Sifat transpose $\det A^T=\det A$ telah dibuktikan melalui permutasi. Setiap sifat operasi baris berlaku juga untuk kolom, karena operasi kolom pada $A$ adalah operasi baris yang bersesuaian pada $A^T$.

Jika setiap baris menjumlah nol, maka $A\mathbf1=0$, dengan $\mathbf1=(1,\ldots,1)^T$ yang bukan nol. Maka $A$ singular. Jika setiap kolom menjumlah nol, terapkan argumen pada $A^T$.

### Contoh perhitungan gabungan

Misalkan $A,B$ berukuran $3\times3$, $\det A=2$, $\det B=-4$. Karena kedua determinan bukan nol, invers keduanya ada.

```math
\det(3A^2B^{-1})=3^3\cdot2^2\cdot(-1/4)=-27.
```

Jika $S$ invertibel, maka keserupaan mempertahankan determinan:

```math
\det(SAS^{-1})=\det S\det A(\det S)^{-1}=\det A.
```

### Determinan bukan fungsi aditif

Untuk $A=B=I_2$, $\det(A+B)=\det(2I_2)=4$. Tetapi $\det A+\det B=2$.

Jadi $\det(A+B)$ tidak sama secara umum dengan $\det A+\det B$. Contoh ini tidak bertentangan dengan linearitas terhadap satu baris saja, sebab kedua baris berubah saat kita menjumlahkan seluruh matriks.

## LA05.07 — Determinan terstruktur dan aplikasi geometri

### Vandermonde

Nama **Vandermonde** merujuk pada Alexandre-Théophile Vandermonde. Kita akan membuktikan pola determinan yang menghubungkan selisih titik-titik masukan dengan keterbalikan suatu matriks pangkat.

Ambil terlebih dahulu ukuran tiga,

```math
V=\begin{bmatrix}1&1&1\\a&b&c\\a^2&b^2&c^2\end{bmatrix}.
```

Kurangi kolom kedua dan ketiga dengan kolom pertama. Ekspansi baris pertama memberi

```math
\det V=
\begin{vmatrix}b-a&c-a\\b^2-a^2&c^2-a^2\end{vmatrix}.
```

Faktorkan $(b-a)$ dan $(c-a)$ dari kedua kolom, menggunakan identitas selisih kuadrat. Maka

```math
\det V=(b-a)(c-a)
\begin{vmatrix}1&1\\b+a&c+a\end{vmatrix}
=(b-a)(c-a)(c-b).
```

Hasil berlaku juga jika dua nilai sama, karena pemfaktoran tidak memerlukan pembagian.

Untuk ukuran umum, $V_{ij}=t_j^{i-1}$. Determinan adalah

```math
\det V=\prod_{1\le i\lt j\le n}(t_j-t_i).
```

Bukti induksi: untuk $i=n,n-1,\ldots,2$, lakukan $R_i\leftarrow R_i-t_1R_{i-1}$ dalam urutan menurun. Baris $i$ menjadi $t_j^{i-2}(t_j-t_1)$ untuk setiap kolom $j$. Kolom pertama kini hanya memiliki satu di posisi paling atas.

Ekspansi kolom pertama dan pemfaktoran $t_j-t_1$ dari tiap kolom tersisa menghasilkan

```math
\det V=\left(\prod_{j=2}^n(t_j-t_1)\right)
\det V(t_2,\ldots,t_n).
```

Kasus ukuran satu adalah satu. Induksi memberi rumus.

Matriks tersebut invertibel tepat ketika semua $t_j$ berbeda. Ini menjadi fondasi salah satu pendekatan interpolasi polinomial.

### Struktur dengan baris pertama tetap

Misalkan matriks ukuran $n\ge2$ memiliki baris pertama seluruhnya satu, dan untuk setiap baris $i\ge2$ semua entri dua kecuali diagonalnya bernilai $2+2(i-1)$.

Kurangi setiap baris selain pertama dengan dua kali baris pertama. Hasilnya segitiga atas, diagonal $1,2,4,\ldots,2(n-1)$. Determinannya

```math
2^{n-1}(n-1)!.
```

Bentuk sumber dengan selisih diagonal $1,2,\ldots,n-1$ memberi $(n-1)!$. Prinsipnya sama: buat baris dengan banyak nol melalui operasi yang mempertahankan determinan.

### Matriks minimum

Misalkan $M_{ij}=\min(i,j)$ untuk indeks $1,\ldots,n$. Kurangi kolom ke-$j$ dengan kolom ke-$(j-1)$, mulai $j=n$ dan turun sampai dua. Urutan menurun memastikan kolom yang dikurangkan masih asli.

Entri baru pada kolom $j\ge2$ adalah

```math
\min(i,j)-\min(i,j-1)=
\begin{cases}
0,&i\lt j,\\
1,&i\ge j.
\end{cases}
```

Kolom pertama seluruhnya satu. Hasilnya segitiga bawah dengan diagonal satu, sehingga $\det M=1$ untuk setiap $n\ge1$.

### Membalik urutan baris

Jika $B$ diperoleh dari $A$ dengan membalik urutan baris, setiap pasangan baris tertukar urutan relatifnya. Dari tanda permutasi pembalikan,

```math
\det B=(-1)^{n(n-1)/2}\det A.
```

Cara lain adalah melakukan pertukaran bersebelahan yang memindahkan baris terakhir ke awal, lalu baris sebelum terakhir dan seterusnya. Jumlah pertukaran adalah $(n-1)+(n-2)+\cdots+1$.

### Matriks antisimetri dan ukuran ganjil

Matriks **antisimetri** (*skew-symmetric*) memenuhi $A^T=-A$. Entri $a_{ij}=-a_{ji}$, sehingga setiap diagonal memenuhi $a_{ii}=-a_{ii}$ dan bernilai nol.

Jika $n$ ganjil,

```math
\det A=\det(A^T)=\det(-A)=(-1)^n\det A=-\det A.
```

Maka $\det A=0$. Jadi setiap matriks antisimetri real berukuran ganjil singular.

Ukuran genap tidak menjamin singular atau nonsingular. Sebagai contoh, $\begin{bmatrix}0&-2\\2&0\end{bmatrix}$ antisimetri dan determinannya empat, sedangkan matriks nol ukuran dua antisimetri dan singular.

Jika matriks real ukuran ganjil memenuhi $A^2=-I$, sifat produk memberi

```math
(\det A)^2=\det(-I)=(-1)^n=-1.
```

Kuadrat bilangan real tidak negatif. Jadi matriks seperti itu tidak ada. Untuk ukuran genap dua, $\begin{bmatrix}0&-1\\1&0\end{bmatrix}^2=-I_2$, sehingga pembatas ukuran ganjil diperlukan.

### Garis melalui dua titik berbeda

Misalkan $P=(a,b)$ dan $Q=(c,d)$ berbeda. Titik $(x,y)$ berada pada garis melalui kedua titik tepat ketika

```math
\begin{vmatrix}1&1&1\\x&a&c\\y&b&d\end{vmatrix}=0.
```

Kurangi kolom pertama dengan kedua, dan kolom ketiga dengan kedua. Baris paling atas menjadi $(0,1,0)$. Ekspansi menghasilkan minus determinan dua vektor perpindahan:

```math
-\begin{vmatrix}x-a&c-a\\y-b&d-b\end{vmatrix}=0.
```

Karena $Q-P$ tidak nol, determinan dua kolom nol tepat ketika $X-P$ merupakan kelipatan $Q-P$. Itulah definisi garis melalui kedua titik.

Jika $P=Q$, determinan selalu nol. Himpunan solusi menjadi seluruh bidang, bukan satu garis yang ditentukan secara unik.

Contoh $P=(1,2), Q=(3,1)$ menghasilkan

```math
-(x-1)-2(y-2)=0,\qquad x+2y=5.
```

### Bidang melalui tiga titik nonkollinear

Ambil tiga titik $P,Q,R$ di $\mathbb R^3$ yang nonkollinear, sehingga $Q-P$ dan $R-P$ independen. Sebuah titik $X=(x,y,z)$ berada pada bidang melalui $P,Q,R$ tepat ketika

```math
\begin{vmatrix}
1&1&1&1\\
x&p_1&q_1&r_1\\
y&p_2&q_2&r_2\\
z&p_3&q_3&r_3
\end{vmatrix}=0.
```

Kurangi kolom pertama, ketiga, dan keempat dengan kolom kedua. Ekspansi baris pertama menyisakan minus determinan tiga kolom $X-P,Q-P,R-P$.

Karena dua kolom terakhir independen, dependensi seluruh tiga kolom terjadi tepat jika kolom pertama berada dalam span dua kolom terakhir. Ini adalah syarat titik $X$ berada pada bidang afin $P+\operatorname{Span}\{Q-P,R-P\}$.

Jika $P,Q,R$ kollinear, dua vektor arah dependen dan determinan selalu nol untuk setiap $X$. Rumus tidak menentukan suatu bidang tunggal.

Contoh $P=(1,0,0)$, $Q=(2,1,0)$, $R=(1,1,2)$ memiliki vektor arah $(1,1,0)$ dan $(0,1,2)$ independen. Syaratnya

```math
\det\begin{bmatrix}x-1&1&0\\y&1&1\\z&0&2\end{bmatrix}
=2(x-1)-2y+z=0.
```

Persamaan bidang adalah $2x-2y+z=2$. Periksa ketiga titik awal memenuhi persamaan tersebut.

**Catatan sumber:** R5a pp77–91 mendefinisikan ekspansi kofaktor dan sifat-sifat determinan. Konsistensi antarbaris/kolom telah dibuktikan melalui permutasi, bukan diasumsikan. Koreksi biaya faktorial p79 dan catatan normalisasi pivot p85 telah diberikan. Soal garis dan bidang pada p90 membutuhkan titik berbeda atau nonkollinear; tanpa syarat tersebut, determinan nol identik. Sifat blok diagonal di sini tidak mengasumsikan aturan ad hoc untuk blok umum.

## Latihan bertingkat

### A — Minor dan bentuk khusus

1. Hitung $\det[-7]$.
2. Hitung $\det\begin{bmatrix}3&5\\2&4\end{bmatrix}$.
3. Tentukan $x$ jika $\det\begin{bmatrix}x&2\\1&3\end{bmatrix}=\det\begin{bmatrix}2&x\\0&4\end{bmatrix}$.
4. Untuk $A=\begin{bmatrix}2&1&0\\3&-1&2\\1&4&5\end{bmatrix}$, cari $M_{12}$ dan $C_{12}$.
5. Hitung determinan matriks latihan 4 melalui baris pertama.
6. Ulangi latihan 5 dengan kolom ketiga.
7. Hitung $\det\begin{bmatrix}1&3&2\\0&-2&4\\0&0&5\end{bmatrix}$.
8. Hitung determinan segitiga bawah $\begin{bmatrix}2&0&0\\4&3&0\\-1&2&0\end{bmatrix}$.
9. Apakah matriks diagonal $D=\operatorname{diag}(1,2,3,4,5)$ mempunyai determinan $5!$?
10. Hitung determinan $\begin{bmatrix}1&0&0&0\\0&2&1&0\\0&3&4&0\\0&0&0&-2\end{bmatrix}$.
11. Hitung $\det\begin{bmatrix}0&0&0&3\\2&1&0&0\\0&2&1&0\\0&0&4&1\end{bmatrix}$.
12. Tentukan tanda permutasi $(3,1,4,2)$ dengan menghitung inversi.
13. Hitung determinan antidiagonal ukuran tiga dengan entri $2,-3,4$.
14. Hitung determinan matriks permutasi identitas yang baris pertama dan kelima dipertukarkan.
15. Matriks ukuran lima memiliki $a_{ij}=(i-2)j$. Tentukan determinannya tanpa ekspansi.
16. Berikan matriks dengan entri bukan bulat tetapi determinan bulat.

### B — Rekurensi dan operasi

17. Hitung $D_4$ tridiagonal dengan diagonal dua dan diagonal samping satu melalui rekurensi.
18. Untuk tridiagonal diagonal empat dan kedua samping satu, hitung determinan ukuran tiga.
19. Jika $\det A=-3$, apa determinan setelah baris kedua dikali $-4$?
20. Jika $\det A=7$, apa determinan setelah menukar dua baris?
21. Jika $\det A=8$, apa determinan setelah menambah lima kali baris pertama ke baris ketiga?
22. Jika $A$ berukuran $4\times4$ dan $\det A=2$, hitung $\det(-3A)$.
23. Jika $\det A=-2$, tentukan determinan setelah baris pertama dikali tiga, baris kedua dikali empat, lalu baris pertama dan kedua ditukar.
24. Jika determinan awal $6$, tentukan determinan setelah baris kedua diganti $2R_2-3R_1$.
25. Buktikan jika dua baris identik, determinan nol.
26. Buktikan jika semua baris menjumlah nol, determinan nol.
27. Jika setiap kolom menjumlah nol, buktikan determinan nol.
28. Untuk $A=\begin{bmatrix}3&2\\1&5\end{bmatrix}$, cari kofaktor dan periksa identitas silang kedua baris.

### C — Eliminasi dan sifat produk

29. Hitung determinan $\begin{bmatrix}0&2&1\\3&1&0\\1&2&4\end{bmatrix}$ dengan pertukaran baris dan eliminasi.
30. Hitung determinan $\begin{bmatrix}2&1&3\\4&3&8\\0&2&5\end{bmatrix}$ dengan eliminasi.
31. Tentukan singularitas $\begin{bmatrix}1&2&3\\2&4&6\\3&1&2\end{bmatrix}$ tanpa menghitung semua minor.
32. Setelah dua pertukaran, skala baris dengan $1/2$ dan $3$, serta beberapa penambahan baris, diperoleh matriks segitiga dengan diagonal $(2,3,4)$. Berapa determinan awal?
33. Jika $A$ berukuran $4\times4$, $\det A=3,\det B=-2$, hitung $\det A^T$, $\det(2A)$, $\det B^2$, $\det(BA)$.
34. Pada latihan 33, hitung $\det(A^{-1}B)$ dan $\det(2AB^{-1})$.
35. Pada latihan 33, hitung $\det(A^2(-B)^T)$.
36. Jika $A$ ukuran tujuh memenuhi $\det(-A)=\det A$, buktikan $A$ singular.
37. Benar atau salah: jika $A^3$ invertibel, $A$ invertibel.
38. Berikan contoh $\det(A+B)\ne\det A+\det B$.
39. Jika $A^2$ invertibel, tentukan $\det((A^2)^{-1})$ dalam $\det A$.
40. Buktikan $\det(AB)=\det(BA)$ tanpa menyimpulkan $AB=BA$.
41. Jika satu baris merupakan kombinasi linear dari baris lainnya, buktikan determinan nol.
42. Matriks $A,B$ persegi dengan $\det B=0$. Hitung $\det(A^5B)$ tanpa mengetahui $A$.

### D — Determinan terstruktur dan geometri

43. Hitung Vandermonde ukuran tiga dengan titik $-1,2,4$.
44. Apakah Vandermonde dengan titik $1,3,1$ invertibel?
45. Hitung Vandermonde ukuran empat dengan titik $0,1,2,3$.
46. Matriks ukuran lima memiliki baris pertama semua satu dan setiap baris berikut semua dua, kecuali diagonal baris $i$ bernilai $2+3(i-1)$. Hitung determinan.
47. Untuk matriks ukuran tiga dengan $m_{ij}=\min(i,j)$, tulis matriks dan periksa determinannya secara langsung.
48. Jika determinan matriks ukuran lima adalah $-4$, hitung determinan setelah urutan baris dibalik.
49. Buktikan ukuran ganjil membuat matriks antisimetri singular, dan beri contoh nonsingular ukuran genap.
50. Buktikan tidak ada matriks real $5\times5$ dengan $A^2=-I$.
51. Gunakan determinan untuk menentukan garis melalui $(0,3)$ dan $(2,1)$.
52. Gunakan determinan untuk menentukan bidang melalui $(0,1,0),(1,1,0),(0,1,2)$.
53. Mengapa determinan garis dengan dua titik awal sama tidak menentukan satu garis?
54. Mengapa determinan bidang dengan tiga titik kollinear tidak menentukan satu bidang?

## Evaluasi mandiri

E1. Tentukan minor dan kofaktor $C_{21}$ untuk $\begin{bmatrix}1&2&3\\0&1&4\\2&0&1\end{bmatrix}$.

E2. Buktikan dengan rumus permutasi bahwa determinan matriks segitiga atas adalah produk entri diagonal.

E3. Hitung determinan $\begin{bmatrix}2&0&0&0\\1&3&2&0\\0&1&1&0\\0&0&0&4\end{bmatrix}$.

E4. Untuk tridiagonal diagonal tiga dan kedua diagonal samping dua, hitung $D_1,D_2,D_3,D_4$.

E5. Hitung determinan $\begin{bmatrix}0&2&1\\2&1&3\\4&3&7\end{bmatrix}$ melalui eliminasi. Tentukan invertibilitas.

E6. Jika suatu proses eliminasi melakukan tiga pertukaran, skala baris dengan $2$ dan $1/4$, lalu memperoleh diagonal $(2,-3,4)$, hitung determinan awal.

E7. Buktikan sifat produk dengan memisahkan kasus $A$ invertibel dan $A$ singular.

E8. Misalkan $A,B$ berukuran $5\times5$, $\det A=-2,\det B=4$. Hitung $\det(-2A^{-1}B^2)$.

E9. Buktikan Vandermonde ukuran tiga melalui operasi kolom serta sebutkan syarat invertibilitasnya.

E10. Gunakan determinan untuk memperoleh bidang melalui $P=(1,1,0),Q=(2,1,0),R=(1,2,1)$. Jelaskan syarat nondegenerasi.

## Pembahasan latihan

### A

1. $-7$.
2. $12-10=2$.
3. Sisi kiri $3x-2$, sisi kanan $8$. Jadi $x=10/3$.
4. $M_{12}=\det\begin{bmatrix}3&2\\1&5\end{bmatrix}=15-2=13$. Kofaktor $-13$.
5. $2((-1)5-2\cdot4)-13=2(-13)-13=-39$.
6. Suku kolom ketiga berasal dari baris kedua dan ketiga: $-2\det\begin{bmatrix}2&1\\1&4\end{bmatrix}+5\det\begin{bmatrix}2&1\\3&-1\end{bmatrix}=-14-25=-39$.
7. $1(-2)5=-10$.
8. $2\cdot3\cdot0=0$.
9. Ya, $1\cdot2\cdot3\cdot4\cdot5=120=5!$.
10. $1(8-3)(-2)=-10$.
11. Ekspansi baris pertama memberi $-3$ kali determinan segitiga atas $\begin{bmatrix}2&1&0\\0&2&1\\0&0&4\end{bmatrix}$. Produknya $2\cdot2\cdot4=16$, jadi $-48$.
12. Inversi $(3,1),(3,2),(4,2)$, total tiga, tanda negatif.
13. $(-1)^3(2)(-3)(4)=24$.
14. $-1$, karena satu pertukaran.
15. Baris kedua nol, sehingga determinan nol.
16. $\operatorname{diag}(1/2,4)$ mempunyai determinan dua.

### B

17. $D_0=1,D_1=2,D_2=3,D_3=4,D_4=5$.
18. $D_0=1,D_1=4,D_2=4(4)-1=15,D_3=4(15)-4=56$.
19. $(-4)(-3)=12$.
20. $-7$.
21. Tetap $8$.
22. $(-3)^4(2)=162$.
23. $(-1)(3)(4)(-2)=24$.
24. Skala baris kedua dengan dua, lalu kurangi tiga kali baris pertama. Hasil determinan $2(6)=12$.
25. Pertukarkan kedua baris identik: matriks tidak berubah, tetapi determinan berbalik tanda. Bilangan real yang sama dengan negatifnya harus nol.
26. $A\mathbf1=0$ dengan $\mathbf1$ bukan nol, sehingga matriks singular dan determinan nol.
27. $A^T\mathbf1=0$. Maka $\det A^T=0$ dan $\det A=0$.
28. Kofaktor $\begin{bmatrix}5&-1\\-2&3\end{bmatrix}$. Baris pertama dikali kofaktor kedua memberi $3(-2)+2(3)=0$. Baris kedua dikali kofaktor pertama memberi $1(5)+5(-1)=0$. Pasangan sendiri memberi $13$.

### C

29. Tukar baris pertama dan ketiga: baris awal $(1,2,4)$. Kurangi tiga kali baris pertama dari baris kedua: $(0,-5,-12)$. Baris ketiga adalah $(0,2,1)$. Tambah $2/5$ kali baris kedua pada baris ketiga, memberi $(0,0,-19/5)$. Produk diagonal eselon $19$, karena satu pertukaran determinan awal $-19$.
30. $R_2\leftarrow R_2-2R_1$ menghasilkan $(0,1,2)$. $R_3\leftarrow R_3-2R_2$ menghasilkan $(0,0,1)$. Produk diagonal $2\cdot1\cdot1=2$.
31. Baris kedua dua kali pertama; determinan nol dan singular.
32. $\det U=24$, faktor skala total $3/2$, tanda positif. Maka $\det A=24/(3/2)=16$.
33. Berturut-turut $3$, $2^4\cdot3=48$, $4$, dan $-6$.
34. $(1/3)(-2)=-2/3$; $2^4\cdot3\cdot(-1/2)=-24$.
35. $3^2(-1)^4(-2)=-18$.
36. Ukuran tujuh memberi $\det(-A)=-\det A$. Jika sama, maka $\det A=0$.
37. Benar. $\det(A^3)=(\det A)^3\ne0$ memaksa $\det A\ne0$.
38. $A=I_2$, $B=2I_2$. Determinan jumlah adalah sembilan, jumlah determinan adalah lima.
39. $\det A\ne0$, dan $\det((A^2)^{-1})=1/(\det A)^2$.
40. Sifat produk memberi $\det A\det B=\det B\det A$. Komutativitas ini hanya berlaku pada hasil skalar.
41. Kurangi baris tersebut dengan kombinasi baris lainnya. Setiap penambahan kelipatan mempertahankan determinan; ketika baris menjadi nol, determinan nol.
42. $(\det A)^5\det B=0$.

### D

43. $(2+1)(4+1)(4-2)=30$.
44. Tidak. Selisih dua titik identik adalah nol, sehingga determinan nol.
45. Produk selisih $(1)(2)(3)(1)(2)(1)=12$.
46. Kurangi $2R_1$ dari setiap baris lain. Diagonal menjadi $1,3,6,9,12$, hasil $1944$.
47. $M=\begin{bmatrix}1&1&1\\1&2&2\\1&2&3\end{bmatrix}$. Kurangi kolom ketiga dengan kedua, lalu kolom kedua dengan pertama. Hasil segitiga bawah dengan diagonal satu, determinan satu.
48. Tanda $(-1)^{5\cdot4/2}=1$, jadi tetap $-4$.
49. $\det A=\det A^T=\det(-A)=-\det A$ untuk ukuran ganjil, jadi nol. Contoh genap $\begin{bmatrix}0&1\\-1&0\end{bmatrix}$ mempunyai determinan satu.
50. Jika demikian, $(\det A)^2=(-1)^5=-1$, mustahil untuk bilangan real.
51. Vektor perpindahan $(2,-2)$ dan $(x,y-3)$ harus dependen. Determinan $-2x-2(y-3)=0$, sehingga $x+y=3$.
52. Selisih kedua titik dari pertama adalah $(1,0,0)$ dan $(0,0,2)$, independen. Determinan kolom $X-P$ dan dua vektor ini nol berarti $y-1=0$. Bidangnya $y=1$.
53. Dua kolom titik tetap identik, sehingga determinan nol untuk setiap titik $(x,y)$. Seluruh bidang memenuhi, bukan satu garis.
54. Vektor arah $Q-P,R-P$ dependen. Determinan perpindahan selalu nol walaupun $X$ di luar suatu bidang tertentu.

## Pembahasan evaluasi

E1. Hapus baris dua dan kolom satu. Minor $\det\begin{bmatrix}2&3\\0&1\end{bmatrix}=2$. Kofaktor $C_{21}=(-1)^3(2)=-2$.

E2. Untuk segitiga atas, suatu suku permutasi tak nol harus memenuhi $\pi(i)\ge i$ bagi setiap $i$. Jumlah semua $\pi(i)$ sama dengan jumlah semua $i$. Maka semua ketidaksamaan harus menjadi kesamaan, sehingga hanya permutasi identitas dapat menghasilkan suku tak nol. Tanda identitas positif; hasilnya produk diagonal. Ini berlaku juga ketika sebagian diagonal nol.

E3. Matriks blok segitiga bawah dengan blok tengah $\begin{bmatrix}3&2\\1&1\end{bmatrix}$. Ekspansi baris pertama memberi faktor dua, lalu ekspansi kolom terakhir memberi faktor empat. Hasil $2(3-2)4=8$.

E4. $D_0=1,D_1=3$, rekurensi $D_n=3D_{n-1}-4D_{n-2}$. Jadi $D_2=9-4=5$, $D_3=15-12=3$, $D_4=9-20=-11$.

E5. Tukar baris pertama dan kedua. Kurangi dua kali baris pertama baru dari ketiga, memperoleh $(0,1,1)$. Baris kedua adalah $(0,2,1)$. Kurangi setengah baris kedua dari ketiga menjadi $(0,0,1/2)$. Produk diagonal eselon $2\cdot2\cdot1/2=2$. Satu pertukaran memberi determinan awal $-2$. Tidak nol, jadi invertibel.

E6. $\det U=2(-3)4=-24$. Faktor total $(-1)^3\cdot2\cdot1/4=-1/2$. Maka determinan awal $(-24)/(-1/2)=48$.

E7. Bila $A$ invertibel, tulis $A$ sebagai produk elementer. Sifat determinan terhadap setiap faktor elementer berulang kali memberi $\det(AB)=\det A\det B$. Bila $A$ singular dan $AB$ invertibel, maka $B(AB)^{-1}$ merupakan invers kanan $A$. Pada matriks persegi invers satu sisi cukup, kontradiksi. Jadi $\det(AB)=0=\det A\det B$.

E8. Faktor skalar $(-2)^5=-32$, invers memberi $-1/2$, dan kuadrat $B$ memberi $16$. Hasil $(-32)(-1/2)16=256$.

E9. Kurangi kolom kedua dan ketiga dengan kolom pertama, lalu ekspansi baris pertama. Determinan tersisa adalah $(b-a)(c^2-a^2)-(c-a)(b^2-a^2)$. Faktorkan selisih kuadrat sehingga menjadi $(b-a)(c-a)(c-b)$. Tidak nol tepat jika ketiga titik berbeda.

E10. $Q-P=(1,0,0)$ dan $R-P=(0,1,1)$ independen. Syarat perpindahan $X-P$ dependen bersama keduanya:

```math
\det\begin{bmatrix}x-1&1&0\\y-1&0&1\\z&0&1\end{bmatrix}=0.
```

Ekspansi memberi $-(y-1-z)=0$, jadi $y-z=1$. Ketiga titik nonkollinear menjamin dua arah independen dan dengan demikian bidang unik.

## Cek penguasaan

Pastikan Anda dapat membuktikan mengapa ekspansi dengan baris atau kolom berbeda memberikan bilangan sama, bukan hanya mengingat pola tanda. Untuk eliminasi, catat dengan jelas setiap faktor penskalaan dan tanda pertukaran.

Jika kesulitan membedakan matriks singular dari determinan negatif, ingat bahwa yang menentukan invertibilitas adalah nol atau tidak nol. Ulangi latihan 29–35 serta E5–E8 sebelum menggunakan determinan pada adjugat.
