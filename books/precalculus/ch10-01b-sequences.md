# Bab PC 10.1 B — Barisan, jumlah parsial dan konvergensi

> **Pertanyaan utama:** bagaimana suatu aturan indeks menghasilkan urutan bilangan, bagaimana kita menjumlahkan suku-sukunya secara eksak, dan apa makna matematis dari mengatakan bahwa urutan tersebut akhirnya mendekati suatu nilai?

Barisan merupakan salah satu tempat terbaik untuk belajar membedakan sebuah perhitungan berhingga dari klaim tentang proses tak berhingga. Kita dapat memperoleh suku ke-100 melalui rumus, tetapi untuk mengatakan bahwa semua suku yang cukup jauh mendekati suatu bilangan, kita membutuhkan definisi dan pembuktian yang berbeda.

Bab ini membangun teori barisan dan deret dasar sampai konvergensi monoton serta perilaku geometri. Kajian limit fungsi real kontinu, turunan, integral umum dan kriteria deret lanjutan akan dilakukan pada Calculus I dan II.

## 1. Barisan sebagai fungsi dari indeks bulat

### 1.1 Definisi dan indeks awal

Barisan (*sequence*, dari Latin *sequi*, mengikuti) adalah fungsi yang domainnya berupa indeks bilangan bulat berurutan. Dalam bab ini, barisan tak berhingga biasanya mempunyai domain $\mathbb N=\{1,2,3,\ldots\}$. Kita juga akan memakai $\mathbb N_0=\{0,1,2,\ldots\}$ jika menetapkan keadaan awal pada langkah nol.

Untuk fungsi $a:\mathbb N\to\mathbb R$, tulis $a_n=a(n)$ dan barisannya $(a_n)_{n\ge1}$.

Indeks (*index*, Latin *index*, penunjuk) adalah nomor posisi, bukan nilai suku. Misalnya barisan

```math
a_n=\frac{(-1)^n}{n+1},\qquad n\ge1
```

mempunyai suku $a_1=-1/2$, $a_2=1/3$, $a_3=-1/4$ dan seterusnya. Nilai dapat negatif, pecahan atau berulang; yang harus bulat adalah indeks.

Barisan juga dapat berhingga, misalnya fungsi dari $\{0,1,\ldots,5\}$ ke $\mathbb R$. Barisan kompleks memakai kodomain $\mathbb C$.

Barisan berbeda dari himpunan nilai. Urutan $(2,5,2,5,\ldots)$ menyimpan posisi serta pengulangan; himpunan nilainya hanya $\{2,5\}$.

### 1.2 Bentuk eksplisit dan rekursif

Bentuk eksplisit (*explicit*, Latin *explicare*, membentangkan atau menjelaskan) menentukan nilai langsung dari indeks. Misalnya:

```math
a_n=3n^2-1,\qquad n\ge0.
```

Kita dapat menghitung $a_{100}=29999$ tanpa terlebih dahulu menghitung $a_{99}$.

Bentuk rekursif atau rekurensi (*recursion*, Latin *recurrere*, kembali) menerangkan bagaimana suku baru diperoleh dari suku sebelumnya, disertai satu atau beberapa keadaan awal.

```math
b_0=2,\qquad b_{n+1}=3b_n+1,\quad n\ge0.
```

Urutannya $2,7,22,67,\ldots$. Jika hanya aturan $b_{n+1}=3b_n+1$ diberikan tanpa $b_0$, terdapat banyak kemungkinan barisan.

Untuk memperoleh bentuk eksplisit, cari suatu nilai tetap $c$ yang memenuhi $c=3c+1$, yaitu $c=-1/2$. Kurangi nilai tetap itu dari setiap suku:

```math
b_{n+1}+\frac12=3\left(b_n+\frac12\right).
```

Maka dari keadaan awal $b_0+1/2=5/2$ kita memperoleh kandidat

```math
b_n=\frac52\,3^n-\frac12.
```

Verifikasi $n=0$ memberi 2. Substitusi kandidat ke aturan rekurensi menghasilkan kandidat untuk $n+1$. Prinsip induksi menyatakan semua suku kandidat sama dengan suku barisan semula.

### 1.3 Keadaan awal sebanyak orde rekurensi

Fibonacci adalah keluarga barisan terkenal dengan aturan menggabungkan dua suku sebelumnya. Sebagai contoh orisinal, pilih

```math
c_0=2,\quad c_1=3,\quad
c_{n+2}=c_{n+1}+c_n.
```

Suku awal $2,3,5,8,13,21,\dots$. Kita perlu dua nilai awal sebab aturan memakai dua suku. Untuk $n\ge0$ aturan ini menentukan satu-satunya barisan: setiap suku diperoleh dari dua suku terdahulu yang sudah ditentukan.

Kita dapat juga bekerja dengan rekurensi bertingkat. Ambil

```math
a_0=1,\quad a_1=4,\quad a_{n+2}=2a_{n+1}-a_n.
```

Hitung beda:

```math
a_{n+2}-a_{n+1}=a_{n+1}-a_n.
```

Beda tetap 3, sehingga $a_n=1+3n$. Pendekatan sistematis seperti ini lebih kuat daripada mencari pola dari tiga atau empat bilangan.

Jika hanya diberikan $2,4,8$, kita mungkin menebak suku keempat 16, tetapi barisan lain dapat mempunyai tiga suku awal sama. Contoh $a_n=2^n+(n-1)(n-2)(n-3)$ untuk $n\ge1$ cocok dengan tiga suku pertama dan memberi 22 pada suku keempat. Aturan atau asumsi kelas barisan dibutuhkan untuk menentukan kelanjutan.

### 1.4 Induksi, induksi kuat dan prinsip urutan baik

Induksi matematika bukan sekadar mengamati pola lalu menebak. Kata induksi berasal dari Latin *inducere*, membawa masuk atau menuntun. Prinsip induksi pada bilangan asli menyatakan:

1. Buktikan pernyataan $P(n_0)$ pada indeks awal.
2. Untuk setiap $n\ge n_0$, **andaikan** $P(n)$ benar dan buktikan $P(n+1)$.

Keduanya bersama-sama menjamin $P(n)$ untuk semua integer $n\ge n_0$. Kita memakai prinsip ini sebagai sifat dasar bilangan asli.

Induksi kuat mengizinkan kita memakai semua pernyataan terdahulu $P(n_0),\ldots,P(n)$ untuk membuktikan $P(n+1)$. Bentuk kuat mengikuti dari induksi biasa dengan mendefinisikan pernyataan baru $Q(n)$ sebagai "seluruh $P(k)$ benar untuk $n_0\le k\le n$".

Principle *well-ordering* atau prinsip urutan baik menyatakan setiap himpunan tak kosong bilangan asli memiliki elemen terkecil. Ini ekuivalen dengan induksi. Misalnya, jika sebuah himpunan contoh tandingan terhadap $P$ tak kosong, pilih contoh tandingan terkecil $m$. Jika indeks awal benar, maka $m>n_0$; minimalitas membuat $P(m-1)$ benar. Langkah induksi lalu membuat $P(m)$ benar, kontradiksi.

Sebaliknya, prinsip induksi menunjukkan tidak mungkin ada himpunan tak kosong asli tanpa elemen terkecil. Jika himpunan $A$ tidak memiliki elemen terkecil, 1 tidak berada di $A$. Andaikan seluruh bilangan sampai $n$ tidak berada di $A$; $n+1$ pun tidak mungkin berada di $A$, karena akan menjadi elemen terkecil. Induksi memaksa tak ada bilangan asli dalam $A$, kontradiksi.

Kesalahan umum adalah membuktikan $P(n+1)$ dengan mengandaikannya benar, atau memakai langkah yang hanya berlaku untuk $n\ge2$ padahal awal pembuktian $n=1$.

Fungsi faktorial memberi contoh lain tentang definisi rekursif: $0!=1$ dan $(n+1)!=(n+1)n!$ untuk $n\ge0$. Produk kosong ditetapkan 1 agar aturan berlaku mulai dari 0. Jika kita menghitung banyak fungsi dari suatu himpunan dengan $n$ anggota menuju himpunan dengan $m$ anggota, jumlah pilihan memenuhi rekurensi $P_{n+1}=mP_n$, $P_0=1$, karena setiap elemen domain baru memiliki $m$ pilihan keluaran. Maka $P_n=m^n$ untuk $n\ge1$; untuk domain kosong selalu terdapat tepat satu fungsi kosong. Ini adalah contoh bahwa rekurensi juga menyatakan penghitungan kombinatorial, bukan hanya pola bilangan.

### 1.5 Contoh induksi untuk rumus rekursif

Definisikan secara rekursif $u_0=1,u_{n+1}=a u_n$ dengan $a$ real tetap. Maka $u_n=a^n$ untuk setiap $n\ge1$, serta $u_0=1$ menurut konvensi produk kosong. Untuk $a=0$, rumus pangkat positif tetap berlaku dan $u_0$ didefinisikan terpisah.

Buktikan hukum $u_{n+m}=u_nu_m$ untuk semua indeks taknegatif dengan induksi pada $m$ dengan $n$ tetap. Saat $m=0$, kedua ruas $u_n$. Jika benar untuk $m$, maka

```math
u_{n+m+1}=a u_{n+m}
=a u_nu_m=u_nu_{m+1}.
```

Perhatikan bahwa kita tidak melakukan induksi serentak pada dua indeks; satu indeks diperlakukan tetap, satu bergerak.

Sebagai contoh induksi kuat, setiap integer $n>1$ dapat dipecah menjadi hasil kali bilangan prima. Jika $n$ prima, selesai. Jika tidak, $n=ab$ dengan $1<a,b<n$. Asumsi induksi kuat memungkinkan kita menerapkan hasil pada $a,b$, lalu menggabungkan faktor prima keduanya. Ini membuktikan keberadaan faktorisasi; keunikan memerlukan argumen lain yang sudah dipelajari pada Basic Math.

## 2. Jumlah berhingga dan barisan aritmetika/geometri

### 2.1 Notasi sigma dan jumlah parsial

Simbol $\Sigma$ adalah huruf besar sigma dari alfabet Yunani, digunakan untuk menjumlahkan suku. Definisi yang tidak ambigu:

```math
S_0=0,\qquad S_n=\sum_{k=1}^n a_k
=S_{n-1}+a_n\quad(n\ge1).
```

$S_n$ disebut jumlah parsial (*partial sum*), jumlah dari suku pertama hingga indeks $n$.

Huruf $k$ merupakan indeks terikat di dalam tanda sigma. Kita boleh menggantinya dengan $j$ tanpa mengubah nilai. Namun huruf yang sudah berperan sebagai batas bebas sebaiknya tidak dipakai sebagai indeks terikat yang sama.

Untuk indeks $k=m,m+1,\ldots,n$ dengan $m\le n$, terdapat $n-m+1$ suku. Jika kita menetapkan jumlah kosong bernilai nol, $\sum_{k=m}^{m-1}a_k=0$.

Contoh:

```math
\sum_{k=3}^{6}(2k-1)=5+7+9+11=32.
```

Mereindeksasi dengan $j=k-3$ memberi

```math
\sum_{j=0}^{3}(2j+5)=32.
```

Batas dan rumus suku harus diubah bersama-sama.

### 2.2 Barisan aritmetika

Barisan aritmetika adalah barisan dengan beda tetap $d$. Untuk indeks mulai 0, definisi $a_0=A,a_{n+1}=a_n+d$ menghasilkan

```math
a_n=A+nd.
```

Bukti induksi: untuk 0 formula benar; jika $a_n=A+nd$, maka $a_{n+1}=A+(n+1)d$.

Jika indeks mulai 1 dan suku pertama $a_1=A$, rumusnya $a_n=A+(n-1)d$.

Untuk menjumlahkan $n$ suku pertama dari indeks 1, pasangkan jumlah dengan urutan yang dibalik. Setiap pasangan berjumlah $2A+(n-1)d$, dan ada $n$ pasangan pada dua salinan jumlah. Maka

```math
S_n=\frac n2[2A+(n-1)d]
=\frac n2(a_1+a_n).
```

Pemasangan ini masih berlaku untuk $n$ ganjil karena kita menjumlahkan dua salinan, bukan membagi suku menjadi pasangan terpisah hanya sekali.

Bukti induksi memberi pemeriksaan tambahan. Formula benar untuk $n=1$. Jika benar untuk $n$, tambahkan $A+nd$ dan peroleh

```math
\begin{aligned}
S_{n+1}
&=\frac n2[2A+(n-1)d]+A+nd\\
&=\frac{n+1}{2}(2A+nd).
\end{aligned}
```

Contoh: barisan $7,11,15,\ldots$ mempunyai $A=7,d=4$. Suku ke-20 bernilai $7+19(4)=83$. Jumlah 20 suku pertama $20(7+83)/2=900$.

### 2.3 Barisan geometri dan syarat rasio

Barisan geometri mempunyai rasio tetap $r$ dalam pengertian aturan perkalian $a_{n+1}=ra_n$. Definisi ini juga berlaku ketika ada suku nol, tidak seperti definisi rasio $a_{n+1}/a_n$ yang meminta penyebut bukan nol setiap saat.

Untuk suku pertama $A$,

```math
a_n=A r^{n-1},\qquad n\ge1,
```

dengan pangkat nol dibaca sebagai produk kosong (suku awal tetap $A$). Jika $A\ne0,r=0$, suku pertama $A$, semua berikutnya nol. Jika $A=0$, seluruh suku nol.

Untuk $r\ne1$, jumlah $n$ suku pertama adalah

```math
S_n=A\frac{1-r^n}{1-r}.
```

Ada dua cara pembuktian.

Pertama, tulis dua ekspresi berhingga:

```math
S_n=A+Ar+\cdots+Ar^{n-1},
```

```math
rS_n=Ar+Ar^2+\cdots+Ar^n.
```

Kurangi keduanya, suku tengah saling menghapus:

```math
(1-r)S_n=A-Ar^n.
```

Pembagian oleh $1-r$ sah tepat jika $r\ne1$.

Kedua, induksi. Untuk $n=1$ formula memberi $A(1-r)/(1-r)=A$. Jika benar untuk $n$, tambahkan $Ar^n$ dan satukan penyebut:

```math
S_{n+1}=
A\frac{1-r^n+r^n(1-r)}{1-r}
=A\frac{1-r^{n+1}}{1-r}.
```

Jika $r=1$, semua suku sama dengan $A$, sehingga $S_n=nA$. Jangan memasukkan $r=1$ ke formula hasil bagi sehingga menghasilkan $0/0$.

Dari indeks 0 sampai $n$ terdapat $n+1$ suku. Jadi

```math
\sum_{k=0}^n r^k=\frac{1-r^{n+1}}{1-r}\quad(r\ne1).
```

Pangkat $n+1$ bukan kesalahan; ia mengikuti jumlah suku yang dipilih.

Formula geometri juga muncul dari produk berlipat. Untuk bilangan $x$ dengan $x\ne1$,

```math
(1+x)(1+x^2)\cdots(1+x^{2^{n-1}})
=\frac{1-x^{2^n}}{1-x}\quad(n\ge1).
```

Bukti: kalikan kedua ruas dengan $1-x$. Identitas $(1-t)(1+t)=1-t^2$ membatalkan faktor secara berulang, menghasilkan $1-x^{2^n}$. Kita tidak membagi faktor-faktor tengah, sehingga formula tetap sah jika salah satu faktor itu nol. Untuk $x=1$ produk seluruhnya $2^n$ dan formula hasil bagi tidak dapat digunakan.

Keluarga produk ini konsisten dengan deret geometri: ruas kanan adalah jumlah $1+x+\cdots+x^{2^n-1}$. Secara kombinatorial setiap pilihan antara 1 atau $x^{2^j}$ pada faktor berkorespondensi dengan representasi biner eksponen dari 0 sampai $2^n-1$; ekspansi produk memperoleh setiap pangkat tepat sekali. Prinsip penghitungan serta koefisien binomial/Pascal telah dibuktikan dalam Basic Math, dan identitas di sini menunjukkan hubungan dengan jumlah berhingga.

### 2.4 Penjumlahan berbobot dan contoh rekurensi

Jika $S_n=\sum_{k=0}^{n-1}(p+kd)r^k$, susun jumlah dan versi dikali $r$. Ketika dikurangi, hasil beda koefisien pada pangkat tengah menjadi konstan. Identitas ini bermanfaat pada barisan yang mengandung pertumbuhan linear sekaligus faktor geometri.

Contoh untuk $\sum_{k=1}^n k r^{k-1}$. Tuliskan

```math
S_n=1+2r+3r^2+\cdots+nr^{n-1}.
```

Dikali $r$:

```math
rS_n=r+2r^2+\cdots+nr^n.
```

Kurangi dengan hati-hati:

```math
(1-r)S_n=1+r+\cdots+r^{n-1}-nr^n.
```

Dengan formula geometri, untuk $r\ne1$:

```math
S_n=\frac{1-r^n}{(1-r)^2}-\frac{nr^n}{1-r}.
```

Jika $r=1$, jumlahnya $n(n+1)/2$. Formula ini adalah identitas finite; sebelum menyatakan limit saat $n\to\infty$ kita harus terlebih dahulu membuktikan perilaku $nr^n$.

### 2.5 Rata-rata aritmetika dan rata-rata geometri

Istilah barisan aritmetika/geometri berbeda dari istilah rata-rata aritmetika/geometri. Untuk bilangan positif $a_1,\dots,a_n$, definisikan

```math
A_n=\frac{a_1+\cdots+a_n}{n},\qquad
G_n=(a_1\cdots a_n)^{1/n}.
```

Ketaksamaan rata-rata aritmetika-geometri menyatakan $A_n\ge G_n$ untuk bilangan taknegatif.

Kasus dua bilangan berasal dari $(\sqrt a-\sqrt b)^2\ge0$, sehingga $(a+b)/2\ge\sqrt{ab}$. Untuk banyak bilangan, kita dapat membuktikan kasus $n=2^k$ melalui induksi pada $k$: bagi bilangan menjadi dua kelompok sama besar, terapkan hasil pada setiap kelompok, lalu terapkan ketaksamaan dua bilangan terhadap kedua rata-rata.

Secara eksplisit, bila setiap kelompok berukuran $m$ dan rata-rata aritmetikanya $A_1,A_2$, maka

```math
\frac{A_1+A_2}{2}
\ge\sqrt{A_1A_2}\ge\sqrt{G_1G_2},
```

yang sama dengan rata-rata geometri seluruh $2m$ bilangan.

Untuk $n$ sembarang dan $A_n>0$, pilih pangkat dua $N>n$ dan tambahkan $N-n$ bilangan, masing-masing bernilai $A_n$. Rata-rata seluruhnya tetap $A_n$. Maka

```math
A_n^N\ge (a_1\cdots a_n)A_n^{N-n}.
```

Bagi dengan $A_n^{N-n}>0$, lalu ambil akar pangkat $n$. Hasil $A_n\ge G_n$. Jika $A_n=0$ untuk semua bilangan taknegatif, maka semua nol dan kesamaan berlaku.

Kesamaan pada kasus umum menuntut semua bilangan sama; ketaksamaan dua bilangan ketat bila berbeda, dan langkah pengelompokan mempertahankan syarat kesamaan. Teknik menambah elemen ini mengikat satu keluarga pembuktian induksi R4 Bab 2 dengan studi barisan.

## 3. Teleskopik, beda hingga, dan rekurensi kompleks/trigonometri

### 3.1 Jumlah teleskopik

Nama teleskopik berkaitan dengan bentuk teleskop yang dapat dipendekkan dengan memasukkan bagian-bagian ke dalam satu sama lain. Secara aljabar, jumlah ini memiliki suku bersesuaian yang saling membatalkan.

Misalkan $a_k=b_k-b_{k+1}$. Maka

```math
\sum_{k=1}^n a_k
=(b_1-b_2)+(b_2-b_3)+\cdots+(b_n-b_{n+1})
=b_1-b_{n+1}.
```

Contoh:

```math
\frac1{k(k+1)}=\frac1k-\frac1{k+1}.
```

Sehingga

```math
\sum_{k=1}^n\frac1{k(k+1)}=1-\frac1{n+1}.
```

Suku terakhir adalah $1/(n+1)$, bukan $1/n$, karena setiap suku ke-$n$ menyertakan nilai berikutnya.

Untuk contoh kedua, gunakan

```math
\frac{2k+1}{k^2(k+1)^2}
=\frac1{k^2}-\frac1{(k+1)^2}.
```

Maka jumlah $n$ suku pertama adalah $1-1/(n+1)^2$.

### 3.2 Beda hingga dan indeks bergeser

Beda hingga pertama (*finite difference*) pada barisan $a_n$ adalah

```math
\Delta a_n=a_{n+1}-a_n.
```

Beda kedua $\Delta^2a_n=\Delta a_{n+1}-\Delta a_n$. Kata "hingga" menunjukkan kita memakai perubahan terhingga satu langkah indeks, bukan turunan.

Jika $a_n=2n^2-3n+5$, maka

```math
\Delta a_n=2(2n+1)-3=4n-1,
```

dan $\Delta^2a_n=4$.

Untuk polinomial berderajat $p\ge1$ dalam $n$, beda pertama menurunkan derajat satu. Alasannya, dari binomial, $(n+1)^p-n^p$ memiliki suku utama $pn^{p-1}$; suku $n^p$ saling menghapus. Maka beda ke-$p$ suatu polinomial derajat $p$ dengan koefisien utama $a$ adalah konstanta $p!a$; beda berikutnya nol.

Sebaliknya, jika $\Delta^2 a_n=d$ tetap untuk seluruh indeks taknegatif, maka $\Delta a_n=\Delta a_0+nd$. Menjumlahkan beda dari 0 sampai $n-1$:

```math
a_n=a_0+n\Delta a_0+\frac{d n(n-1)}2.
```

Ini merupakan pembuktian bentuk kuadrat dari informasi beda yang berlaku untuk **seluruh** indeks, bukan hanya dari tabel kecil.

### 3.3 Menurunkan rumus jumlah pangkat

Untuk $k$ integer positif, identitas selisih kuadrat:

```math
(k+1)^2-k^2=2k+1.
```

Jumlahkan dari $k=1$ sampai $n$. Sisi kiri teleskopik:

```math
(n+1)^2-1=2\sum_{k=1}^n k+n.
```

Susun ulang menghasilkan $\sum_{k=1}^n k=n(n+1)/2$.

Untuk jumlah kuadrat, gunakan identitas kubik:

```math
(k+1)^3-k^3=3k^2+3k+1.
```

Jumlahkan:

```math
(n+1)^3-1=3\sum_{k=1}^n k^2+3\frac{n(n+1)}2+n.
```

Dari sini diperoleh

```math
\sum_{k=1}^n k^2=\frac{n(n+1)(2n+1)}6.
```

Untuk jumlah kubik, selisih pangkat empat:

```math
(k+1)^4-k^4=4k^3+6k^2+4k+1.
```

Setelah penjumlahan dan substitusi kedua hasil yang sudah diketahui,

```math
\sum_{k=1}^n k^3=\left(\frac{n(n+1)}2\right)^2.
```

Untuk pangkat empat, identitas yang sesuai adalah $(k+1)^5-k^5=5k^4+10k^3+10k^2+5k+1$. Perhitungan serupa memberikan

```math
\sum_{k=1}^n k^4=
\frac{n(n+1)(2n+1)(3n^2+3n-1)}{30}.
```

Rumus-rumus ini tidak perlu dihafal semuanya. Prinsip selisih pangkat memberi algoritma membangunnya.

Secara umum, jika $S_p(n)=\sum_{k=1}^n k^p$ dengan $p\ge1$, gunakan $(k+1)^{p+1}-k^{p+1}$, lalu jumlahkan. Suku pertama $ (p+1)\sum k^p$, sedangkan semua suku lain melibatkan pangkat lebih kecil. Dengan induksi pada $p$, $S_p(n)$ merupakan polinomial berderajat $p+1$ dengan koefisien utama $1/(p+1)$. Rumus pangkat tinggi dapat dihitung secara berulang dengan metode ini.

Sebagai contoh reindeksasi, jumlah kuadrat bilangan ganjil pertama:

```math
\sum_{k=1}^n(2k-1)^2
=4\sum_{k=1}^n k^2-4\sum_{k=1}^n k+n
=\frac{n(4n^2-1)}3.
```

Untuk jumlah yang mulai dari indeks $m$, kurangkan jumlah sampai $m-1$ dari jumlah sampai $n$.

### 3.4 Rekurensi Fibonacci dan beda antarsuku

Kembali ke Fibonacci standar $F_0=0,F_1=1,F_{n+2}=F_{n+1}+F_n$. Kita dapat menurunkan bentuk eksplisit tanpa menebak satu suku.

Cari solusi bentuk $r^n$ dengan $r\ne0$. Substitusi ke rekurensi:

```math
r^{n+2}=r^{n+1}+r^n
\quad\Longrightarrow\quad r^2-r-1=0.
```

Kedua akar $\varphi=(1+\sqrt5)/2$, $\psi=(1-\sqrt5)/2$. Karena rekurensi linear, setiap kombinasi $A\varphi^n+B\psi^n$ memenuhi aturan.

Pilih $A,B$ untuk memenuhi $F_0=0,F_1=1$. Dari $A+B=0$ dan $A(\varphi-\psi)=1$, diperoleh $A=1/\sqrt5,B=-1/\sqrt5$.

```math
F_n=\frac{\varphi^n-\psi^n}{\sqrt5}.
```

Verifikasi kedua keadaan awal dan rekurensi menjamin kesamaan untuk setiap indeks melalui induksi kuat. Ini bukan klaim bahwa setiap rekurensi dapat dipecahkan dengan pendekatan yang sama; ia bekerja di sini karena aturan linear dengan koefisien tetap dan dua akar berbeda.

### 3.5 Jumlah geometri kompleks

Pada PC 10.1 A kita mempelajari bilangan kompleks dan identitas rotasi, termasuk bentuk polar dan hukum pangkat kompleks. Definisikan $z=r(\cos\theta+i\sin\theta)$ dengan $r\ge0$ dan $i^2=-1$.

Untuk integer $n\ge0$, De Moivre memberi

```math
z^n=r^n(\cos n\theta+i\sin n\theta).
```

Hukum tersebut telah dibuktikan dari perkalian kompleks atau identitas penjumlahan trig; tidak kita asumsikan sebagai formula baru tanpa bukti.

Formula geometri berhingga tetap berlaku di kompleks karena distributivitas:

```math
1+z+\cdots+z^n=\frac{1-z^{n+1}}{1-z},\qquad z\ne1.
```

Ambil bagian real dan imajiner untuk memperoleh identitas jumlah bersama faktor $r^k$. Untuk $r=1$ dan $\theta$ bukan kelipatan $2\pi$, tulis $z=\cos\theta+i\sin\theta$ dan gunakan bentuk setengah sudut:

```math
1-z=-2i\sin(\theta/2)
\left(\cos(\theta/2)+i\sin(\theta/2)\right).
```

Rumus sejenis untuk $1-z^{n+1}$ memberikan

```math
\sum_{k=0}^n \cos(k\theta)
=\frac{\sin((n+1)\theta/2)\cos(n\theta/2)}
{\sin(\theta/2)},
```

```math
\sum_{k=0}^n \sin(k\theta)
=\frac{\sin((n+1)\theta/2)\sin(n\theta/2)}
{\sin(\theta/2)}.
```

Syarat $\sin(\theta/2)\ne0$ persis $\theta\notin2\pi\mathbb Z$. Jika $\theta$ kelipatan $2\pi$, jumlah kosinus $n+1$, jumlah sinus nol.

Kita dapat memeriksa hasil juga tanpa membagi kompleks. Identitas jumlah-ke-produk memberi

```math
2\sin(\theta/2)\cos(k\theta)
=\sin((k+1/2)\theta)-\sin((k-1/2)\theta).
```

Jumlahkan terhadap $k$, sisi kanan teleskopik dan diperoleh identitas kosinus di atas. Rumus sinus mengikuti dengan cara serupa dari selisih kosinus. Tidak perlu menambahkan teori kompleks untuk mendapatkan kedua formula tersebut, walaupun pendekatan kompleks sering lebih singkat.

Untuk contoh akar kesatuan, ambil $z=\cos(2\pi/m)+i\sin(2\pi/m)$ dengan integer $m\ge2$. De Moivre memberi $z^m=1$ dan $z\ne1$. Maka

```math
1+z+\cdots+z^{m-1}=\frac{1-z^m}{1-z}=0.
```

Artinya jumlah vektor yang merata di lingkaran satuan menghilang. Bagian real dan imajiner masing-masing nol. Hasil berlaku lebih umum bagi setiap $z\ne1$ dengan $z^m=1$. Untuk $m=1$, akar kesatuan satu-satunya adalah 1 dan jumlahnya 1, bukan 0.

### 3.6 Hubungan dengan rekurensi trigonometri

Untuk sudut tetap $\theta$, identitas penjumlahan memberikan rekurensi

```math
u_{n+2}=2\cos\theta\,u_{n+1}-u_n
```

bagi $u_n=\cos(n\theta)$ maupun $u_n=\sin(n\theta)$. Variabel indeks adalah integer, berbeda dari fungsi sudut real kontinu yang kita pelajari pada PC 7.

Contoh: bila $\theta=\pi/3$, koefisien $2\cos\theta=1$. Dari $u_0=1,u_1=1/2$ kita dapat menghasilkan barisan kosinus tanpa mengukur ulang sudut: $1,1/2,-1/2,-1,-1/2,1/2,1,\ldots$.

Untuk solusi kompleks $u_{n+1}=zu_n$ dengan $z=r(\cos\theta+i\sin\theta)$, besar setiap suku dikalikan $r$ dan sudutnya bertambah $\theta$. Ini menunjukkan mengapa rasio kompleks dapat menghasilkan perubahan besar dan rotasi sekaligus.

## 4. Konvergensi: definisi epsilon–N

### 4.1 Bukan sekadar tampak mendekati

Kata konvergen (*converge*, Latin *convergere*, mengarah bersama) menyatakan bahwa suku barisan akhirnya berada di dekat nilai tertentu dengan toleransi yang dapat dipilih sekecil apa pun.

Untuk $a_n=1/n$, kita menduga nilai yang didekati adalah nol. Tetapi pernyataan "sukunya makin kecil" saja tidak memberi ukuran kedekatan yang diinginkan.

Definisi **limit barisan** ($\lim$, Latin *limes*, batas):

```math
\lim_{n\to\infty}a_n=L
```

jika dan hanya jika

```math
\forall\varepsilon>0\quad
\exists N\in\mathbb N\quad
\forall n\ge N,\quad |a_n-L|<\varepsilon.
```

Epsilon ($\varepsilon$) merupakan huruf Yunani yang dipakai untuk menyatakan toleransi positif. Bilangan $N$ adalah ambang indeks yang boleh bergantung pada toleransi.

Bacalah urutannya dengan cermat:

1. Toleransi seberapa kecil pun boleh diminta.
2. Kita harus menemukan indeks $N$ yang cukup.
3. **Setiap** indeks setelah ambang tersebut harus memenuhi toleransi, bukan hanya beberapa indeks terpilih.

Tulisan $n\to\infty$ bukan berarti memasukkan bilangan bernama tak hingga ke rumus $a_n$. Ia merangkum pernyataan mengenai seluruh indeks cukup besar. Epsilon harus positif; kita tidak meminta error tepat nol.

### 4.2 Contoh pembuktian limit langsung

Untuk $a_n=5/(n+2)$, dugaan limitnya nol. Ambil sembarang $\varepsilon>0$. Pilih integer positif $N>5/\varepsilon$. Untuk setiap $n\ge N$,

```math
|a_n-0|=\frac5{n+2}<\frac5N<\varepsilon.
```

Maka limit nol terbukti.

Contoh kedua:

```math
b_n=\frac{3n-2}{n+5}.
```

Kita memprediksi limit 3 dengan membagi pembilang dan penyebut oleh $n$. Tetapi kita dapat membuktikan prediksi tanpa aturan limit:

```math
\left|\frac{3n-2}{n+5}-3\right|
=\frac{17}{n+5}.
```

Pilih $N>17/\varepsilon$. Maka untuk $n\ge N$, error kurang dari $\varepsilon$.

Kita tidak perlu memilih ambang terkecil. Setiap pilihan $N$ yang bekerja untuk semua indeks selanjutnya sudah cukup.

### 4.3 Konvergensi tidak berarti harus monoton

Contoh:

```math
a_n=2+\frac{(-1)^n}{n}.
```

Suku berganti sisi terhadap 2, jadi tidak monoton dan tidak pernah tepat mencapai 2. Tetapi selisih absolut $|a_n-2|=1/n$. Dengan memilih $N>1/\varepsilon$, barisan konvergen ke 2.

Barisan yang akhirnya konstan juga konvergen. Misalnya $b_n=5$ untuk setiap $n\ge10$, sementara sembilan suku awal sembarang. Pilih $N=10$ untuk setiap toleransi; error nol.

Contoh lain $c_n=1$ bila $n$ genap dan $c_n=1+1/n$ bila $n$ ganjil. Suku genap tepat di limit, suku ganjil tidak; limitnya 1 karena error selalu paling tinggi $1/n$.

Jadi konvergensi boleh terjadi dari atas, dari bawah, secara bolak-balik, atau dengan tepat mencapai nilai limit pada sebagian suku. Ia bukan perubahan satu arah.

### 4.4 Penyangkal: cara membuktikan barisan tidak konvergen

Negasi definisi limit $L$ adalah adanya $\varepsilon_0>0$ sehingga **untuk setiap** ambang $N$, tersedia suatu $n\ge N$ yang memenuhi $|a_n-L|\ge\varepsilon_0$.

Untuk membuktikan bahwa $a_n=(-1)^n$ tidak memiliki limit real, kita tidak cukup mengatakan "kelihatannya naik-turun". Andaikan ada limit $L$. Pilih $\varepsilon=1/2$. Setelah ambang sembarang $N$, ada satu indeks genap dan satu ganjil. Maka seharusnya

```math
|1-L|<1/2,\qquad |-1-L|<1/2.
```

Tetapi ketaksamaan segitiga memberi

```math
2=|1-(-1)|\le |1-L|+|-1-L|<1,
```

kontradiksi.

Barisan $a_n=n$ juga tidak mempunyai limit real. Untuk sembarang calon $L$, pilih $n>\max(N,L+1)$; maka $|n-L|>1$.

Keduanya divergen, tetapi dengan perilaku berbeda. Satu terbatas namun berosilasi tanpa mengecil; yang lain tidak terbatas. Menulis $a_n\to+\infty$ dapat merangkum bahwa $a_n$ akhirnya melampaui setiap ambang positif, bukan bahwa ia konvergen ke bilangan real bernama tak hingga.

### 4.5 Keunikan limit dan perubahan suku awal

Andaikan barisan mempunyai limit real $L$ dan $M$ dengan $L\ne M$. Pilih $\varepsilon=|L-M|/3$. Ada ambang $N_L,N_M$. Untuk $n\ge\max(N_L,N_M)$,

```math
|L-M|\le|L-a_n|+|a_n-M|
<2|L-M|/3,
```

kontradiksi. Jadi limit real, jika ada, unik.

Karena definisi mengizinkan memilih $N$ sesudah indeks tertentu, mengubah sejumlah berhingga suku awal tidak mengubah limit. Misalnya $a_1$ diganti nilai satu juta pada barisan $1/n$; limit tetap nol.

Namun mengubah tak berhingga banyak suku dapat memengaruhi konvergensi. Mengganti semua suku genap $1/n$ dengan 1 akan memberi contoh yang tidak konvergen.

### 4.6 Hukum limit sederhana

Misalkan $a_n\to A$ dan $b_n\to B$. Kita ingin memperoleh limit jumlah.

Untuk toleransi $\varepsilon>0$, pilih ambang masing-masing sehingga $|a_n-A|<\varepsilon/2$ dan $|b_n-B|<\varepsilon/2$. Untuk indeks yang melampaui keduanya,

```math
|(a_n+b_n)-(A+B)|
\le|a_n-A|+|b_n-B|<\varepsilon.
```

Untuk perkalian skalar $c\ne0$, pilih toleransi $\varepsilon/|c|$ pada barisan awal; jika $c=0$, hasil identik nol.

Untuk produk, konvergensi $b_n\to B$ mengakibatkan $|b_n|\le|B|+1$ pada semua indeks cukup besar (pilih toleransi 1). Identitas

```math
a_nb_n-AB=(a_n-A)b_n+A(b_n-B)
```

memungkinkan membatasi error oleh $(|B|+1)|a_n-A|+|A||b_n-B|$. Pilih masing-masing error cukup kecil, misalnya kurang dari $\varepsilon/[2(|B|+1)]$ dan $\varepsilon/[2(|A|+1)]$. Maka limit produk $AB$.

Untuk hasil bagi jika $B\ne0$, pilih ambang yang membuat $|b_n-B|<|B|/2$, sehingga $|b_n|\ge|B|/2>0$. Hasil bagi sah pada indeks cukup besar dan

```math
\left|\frac{a_n}{b_n}-\frac AB\right|
\le
\frac{2|a_n-A|}{|B|}
+\frac{2|A||b_n-B|}{|B|^2}.
```

Kedua error dapat diperkecil, sehingga limit hasil bagi $A/B$. Bila $B=0$ tidak ada hukum pembagian langsung; misalnya $(1/n)/(1/n)=1$, tetapi $(1/n)/(1/n^2)=n$.

Teorema apit (*squeeze theorem*): bila $l_n\le a_n\le u_n$ untuk seluruh indeks cukup besar dan kedua batas menuju $L$, maka $a_n\to L$. Untuk setiap toleransi positif, kedua batas akhirnya berada di dalam $(L-\varepsilon,L+\varepsilon)$; maka suku diapit juga berada di sana.

Kita akan memperluas prinsip-prinsip ini ke limit fungsi pada Calculus I.

### 4.7 Deret bukan sekadar barisan suku

Deret (*series*, Latin *series*, rangkaian) ialah ekspresi penjumlahan suku barisan. Deret tak berhingga $\sum_{k=1}^\infty a_k$ didefinisikan mempunyai jumlah $S$ jika barisan jumlah parsial $S_n=\sum_{k=1}^n a_k$ konvergen ke $S$.

Syarat perlu agar deret konvergen adalah $a_n\to0$. Ini mengikuti dari

```math
a_n=S_n-S_{n-1},
```

karena bila kedua jumlah parsial menuju $S$, selisihnya menuju nol.

Namun kebalikannya tidak benar. Barisan suku $a_n=1/n$ konvergen ke nol, sedangkan deret harmonik $\sum_{n=1}^\infty1/n$ divergen. Kita akan membuktikannya dengan pengelompokan pada §5.5.

Jangan memakai aljabar deret tak berhingga sebelum mengetahui konvergensinya. Penjumlahan parsial yang berhingga selalu bermakna; manipulasinya dapat diteruskan ke limit hanya dengan pembenaran.

## 5. Barisan monoton terbatas dan kelengkapan

### 5.1 Terbatas, monoton dan supremum

Barisan disebut naik (secara takketat) jika $a_{n+1}\ge a_n$ untuk setiap indeks. Disebut turun jika $a_{n+1}\le a_n$. Kata monoton berasal dari Yunani *monotonos*, satu nada; secara matematika berarti arah urutan yang tidak berubah.

Barisan disebut terbatas atas jika ada real $M$ dengan $a_n\le M$ untuk semua indeks. Terbatas bawah jika ada $m$ dengan $a_n\ge m$. Jika kedua sifat berlaku, barisan disebut terbatas.

Batas atas tidak perlu menjadi anggota barisan. Untuk $a_n=1-1/n$, misalnya, 1 adalah batas atas meskipun setiap suku lebih kecil dari 1.

Supremum adalah batas atas terkecil dari suatu himpunan. Infimum adalah batas bawah terbesar, dari Latin *infimus*, paling bawah. Kita memakai **aksioma kelengkapan real**: setiap himpunan real tak kosong yang terbatas atas memiliki supremum dalam $\mathbb R$.

Infimum mengikuti dengan membalik tanda: jika $A$ terbatas bawah, maka $-A$ terbatas atas dan $\inf A=-\sup(-A)$.

### 5.2 Teorema konvergensi monoton

Misalkan barisan $a_n$ naik dan terbatas atas. Himpunan nilai $A=\{a_n:n\ge1\}$ tak kosong dan terbatas atas. Dengan kelengkapan, ada $L=\sup A$.

Ambil $\varepsilon>0$. Bilangan $L-\varepsilon$ bukan batas atas karena lebih kecil daripada supremum. Maka terdapat $N$ sehingga

```math
a_N>L-\varepsilon.
```

Untuk setiap indeks $n\ge N$, monotonisitas membuat $a_n\ge a_N$. Selain itu $a_n\le L$ karena $L$ adalah batas atas. Maka

```math
L-\varepsilon<a_n\le L.
```

Dari sini $|a_n-L|<\varepsilon$. Itu persis definisi konvergensi, jadi $a_n\to L$.

Untuk barisan turun dan terbatas bawah, terapkan teorema sebelumnya pada barisan $-a_n$, atau gunakan $L=\inf A$ dan alasan simetris.

Teorema tidak mengatakan bahwa setiap barisan terbatas akan konvergen. Contoh $(-1)^n$ terbatas tetapi bukan monoton dan tidak konvergen. Teorema juga tidak mengatakan bahwa setiap barisan monoton akan konvergen; $n$ naik tetapi tidak terbatas atas.

### 5.3 Selang bersarang, digit desimal, dan kelengkapan

Kelengkapan juga membenarkan pendekatan suatu bilangan melalui selang yang bersarang. Misalkan selang tertutup $[l_n,u_n]$ saling bersarang: $l_n$ naik, $u_n$ turun, dan $l_n\le u_n$ untuk seluruh $n$. Anggap juga $u_n-l_n\to0$.

Kedua barisan ujung terbatas dan monoton, sehingga mempunyai limit $L$ dan $U$. Selisih menuju nol, maka $L=U$. Setiap selang memuat limit bersama: untuk semua $m\ge n$, $l_n\le l_m\le u_m\le u_n$. Jika limit berada di luar salah satu batas, definisi konvergensi memberi kontradiksi. Jadi terdapat tepat satu titik dalam seluruh selang bersarang; jika ada dua titik berbeda, jaraknya positif dan pada akhirnya lebih besar daripada panjang selang.

Sebagai contoh, untuk suatu bilangan real $a\ge0$, pendekatan desimal terpotong

```math
l_n=\frac{\lfloor10^n a\rfloor}{10^n},
\qquad u_n=l_n+10^{-n}
```

memenuhi $l_n\le a<u_n$. Lebar selang $10^{-n}\to0$. Dengan demikian $a$ adalah limit potongan desimal tersebut. Digit desimal tak berhingga adalah representasi limit, bukan sebuah bilangan yang masih menunggu digit terakhir untuk selesai.

Perlu dicatat bahwa representasi desimal tertentu bisa tidak unik. Misalnya $0{,}999\ldots$ dan $1{,}000\ldots$ mempunyai limit sama: potongan desimal pertama $1-10^{-n}$ menuju 1. Perbedaan representasi simbol bukan perbedaan nilai real.

### 5.4 Menyelesaikan rekurensi dengan teorema monoton

Ambil $a_1=1$, dan

```math
a_{n+1}=\sqrt{2+a_n}.
```

Buktikan dulu bahwa $1\le a_n<2$. Basis benar. Jika $1\le a_n<2$, maka $3\le2+a_n<4$, sehingga $\sqrt3\le a_{n+1}<2$.

Karena $a_n<2$ dan $a_n\ge1$, kita dapat memeriksa

```math
a_{n+1}^2-a_n^2
=2+a_n-a_n^2=(2-a_n)(a_n+1)>0.
```

Kedua sisi suku positif, maka $a_{n+1}>a_n$. Jadi barisan naik dan terbatas atas oleh 2. Teorema monoton menjamin limit $L$ ada.

Kita tidak perlu memakai hukum limit akar yang belum dibuktikan. Dari rekurensi diperoleh $a_{n+1}^2=2+a_n$. Suku geser $a_{n+1}$ mempunyai limit sama (ambil ambang satu indeks lebih awal jika perlu). Hukum limit produk dan jumlah memberi

```math
L^2=2+L.
```

Solusinya $2$ atau $-1$. Karena $a_n\ge1$ untuk semua $n$, limit juga paling kecil 1; maka $L=2$.

Urutan alasan penting: **buktikan keberadaan limit terlebih dahulu**, baru selesaikan persamaan titik tetap. Persamaan $L^2=2+L$ sendirian tidak memastikan barisan konvergen.

Contoh lain, rekurensi $u_{n+1}=2-u_n, u_1=0$ menghasilkan $0,2,0,2,\dots$. Meskipun titik tetap memenuhi $L=2-L$ sehingga $L=1$, barisan tidak konvergen. Persamaan titik tetap hanya syarat perlu jika limit ada.

### 5.5 Deret harmonik dan deret kuadrat kebalikan

Jumlah parsial harmonik

```math
H_n=\sum_{k=1}^n\frac1k
```

naik karena setiap suku tambahan positif. Pertanyaannya ialah apakah ia terbatas atas.

Kelompokkan indeks dari $2^{j-1}+1$ sampai $2^j$. Ada $2^{j-1}$ suku, dan setiap suku paling kecil $1/2^j$. Maka keseluruhan kelompok paling kecil $1/2$.

Dari kelompok untuk $j=1,2,\dots,m$,

```math
H_{2^m}\ge1+\frac m2.
```

Ruas kanan dapat melebihi sembarang ambang. Jadi jumlah parsial tidak terbatas atas. Deret harmonik divergen, meskipun sukunya $1/n\to0$.

Sebagai pembanding,

```math
\sum_{k=1}^n\frac1{k^2}
```

memiliki jumlah parsial naik, tetapi terbatas atas. Untuk $k\ge2$,

```math
\frac1{k^2}<\frac1{k(k-1)}
=\frac1{k-1}-\frac1k.
```

Jadi jumlah parsial paling tinggi $1+(1-1/n)<2$ untuk $n\ge2$. Teorema monoton menjamin limit berhingga. Kita belum menentukan nilainya yang eksak (hasil lebih lanjut dibahas pada Calculus II).

Kedua contoh membedakan kriteria cukup dan perlu: suku mengarah nol adalah perlu untuk deret konvergen, tetapi tidak cukup.

### 5.6 Pembanding terkait sumber R3: harmonik ganjil dan digit

Menghapus semua penyebut genap dari deret harmonik tetap menghasilkan jumlah yang tidak terbatas. Suku ke-$k$ menjadi $1/(2k-1)>1/(2k)$. Maka jumlah parsialnya lebih besar daripada separuh jumlah parsial harmonik.

Namun menghapus semua penyebut yang memuat satu digit tertentu memberikan hasil berbeda. Kita buktikan keterbatasannya dengan penghitungan.

Kelompokkan integer yang tidak mengandung digit 7 berdasarkan panjang representasi desimal $j$. Setiap posisi mempunyai paling banyak 9 pilihan digit, sehingga banyaknya integer dengan $j$ digit yang diizinkan paling tinggi $9^j$. Setiap integer positif dengan $j$ digit sedikitnya $10^{j-1}$. Maka jumlah kebalikannya pada satu kelompok paling tinggi

```math
\frac{9^j}{10^{j-1}}=10(9/10)^j.
```

Jumlah atas seluruh kelompok dibatasi oleh deret geometri berasio $9/10$ dengan jumlah berhingga (dibuktikan di §6.2). Maka jumlah parsial deret yang disaring ini naik dan terbatas, sehingga konvergen.

Kita tidak menghitung nilai persisnya. Contoh ini menunjukkan bahwa perubahan pada himpunan indeks dapat mengubah konvergensi, dan pengelompokan perlu dipahami sebagai bukti batas yang sah, bukan mengubah urutan deret sesuka hati.

## 6. Perilaku geometri, Bernoulli dan akar ke-n

### 6.1 Ketaksamaan Bernoulli dan sifat Archimedes

Untuk $h\ge-1$ dan integer $n\ge1$, ketaksamaan Bernoulli:

```math
(1+h)^n\ge1+nh.
```

Bukti induksi. Untuk $n=1$, kedua ruas sama. Jika benar untuk $n$, karena $1+h\ge0$ kita boleh mengalikan tanpa membalik ketaksamaan:

```math
\begin{aligned}
(1+h)^{n+1}
&\ge(1+nh)(1+h)\\
&=1+(n+1)h+nh^2\\
&\ge1+(n+1)h.
\end{aligned}
```

Untuk $h>0$ ketaksamaan juga tampak langsung dari ekspansi binomial yang semua sukunya taknegatif. Bukti induksi di atas mencakup $-1\le h<0$.

Kita juga menggunakan sifat Archimedes dari bilangan real: untuk setiap real $M$ terdapat integer positif $n>M$. Sifat ini mengikuti dari kelengkapan real. Jika himpunan asli mempunyai batas atas dan $L$ supremumnya, $L-1$ bukan batas atas, sehingga ada asli $n>L-1$. Tetapi kemudian $n+1>L$, bertentangan.

Sifat tersebut memungkinkan memilih integer di atas bilangan besar seperti $5/\varepsilon$ dalam pembuktian limit.

### 6.2 Perilaku $r^n$ dan deret geometri tak berhingga

Jika $|r|<1$, kita ingin membuktikan $r^n\to0$ bahkan bila $r$ negatif. Untuk $r=0$ langsung benar bagi $n\ge1$. Untuk $0<|r|<1$, tulis $1/|r|=1+h$ dengan $h>0$. Bernoulli memberi

```math
|r|^n=\frac1{(1+h)^n}\le\frac1{1+nh}.
```

Untuk $\varepsilon>0$, pilih $N>1/(h\varepsilon)$. Maka untuk semua $n\ge N$, $|r|^n<\varepsilon$. Jadi $r^n\to0$.

Jika $r=1$, barisan pangkat konstan 1. Jika $r=-1$, barisan berganti 1 dan $-1$, tidak konvergen. Jika $r>1$, tulis $r=1+h$ dan Bernoulli memberi $r^n\ge1+nh$, sehingga $r^n\to+\infty$ dalam pengertian melampaui setiap ambang. Jika $r<-1$, besar suku tidak terbatas dan tanda berganti.

Maka untuk $A\ne0$, deret geometri $\sum_{k=0}^\infty Ar^k$ memiliki jumlah berhingga tepat ketika $|r|<1$. Dari formula jumlah parsial berhingga,

```math
\sum_{k=0}^n Ar^k=\frac{A(1-r^{n+1})}{1-r},
```

diperoleh

```math
\sum_{k=0}^\infty Ar^k=\frac A{1-r},
\qquad |r|<1.
```

Error jumlah setelah indeks $n$ eksak:

```math
\left|\frac A{1-r}-\sum_{k=0}^n Ar^k\right|
=\frac{|A||r|^{n+1}}{|1-r|}.
```

Untuk $|r|\ge1$ dan $A\ne0$, suku deret tidak menuju nol; sehingga deret divergen. Kasus $A=0$ merupakan deret nol dan selalu mempunyai jumlah nol.

Untuk $z$ kompleks, definisi konvergensi memakai modulus $|z_n-L|$ sebagai ukuran jarak. Jika $|z|<1$, maka $|z^n|=|z|^n\to0$, sehingga $\sum_{k=0}^\infty z^k=1/(1-z)$. Jika $|z|\ge1$, suku tidak menuju nol dan deret tersebut divergen.

Untuk $z=r(\cos\theta+i\sin\theta)$ dengan $0\le r<1$, kalikan $1/(1-z)$ dengan konjugat penyebut $1-r\cos\theta+ir\sin\theta$. Hasil:

```math
\begin{aligned}
\sum_{k=0}^{\infty}r^k\cos(k\theta)
&=\frac{1-r\cos\theta}{1-2r\cos\theta+r^2},\\
\sum_{k=0}^{\infty}r^k\sin(k\theta)
&=\frac{r\sin\theta}{1-2r\cos\theta+r^2}.
\end{aligned}
```

Penyebut adalah $|1-z|^2>0$ karena $|z|<1$ memastikan $z\ne1$. Kedua barisan jumlah parsial real dan imajiner konvergen karena besar selisih setiap komponen tidak melebihi modulus error kompleks. Dengan demikian perubahan arah fase tidak menghilangkan kewajiban besar suku mengecil.

### 6.3 Geometri berbobot: limit $nr^n$

Untuk $|r|<1$, kita juga mempunyai $n|r|^n\to0$. Ini penting untuk jumlah berbobot pada §2.4.

Jika $r=0$, langsung benar. Jika $0<|r|<1$, tulis $1/|r|=1+h$, $h>0$. Dari ekspansi binomial:

```math
(1+h)^n\ge\frac{n(n-1)}2 h^2,\qquad n\ge2.
```

Jadi

```math
n|r|^n\le\frac{2}{(n-1)h^2}.
```

Ruas kanan menuju nol melalui definisi epsilon–N yang telah dibuktikan.

Maka

```math
\sum_{k=1}^\infty k r^{k-1}=\frac1{(1-r)^2},
\qquad |r|<1.
```

Sebagai ilustrasi, $1+3/3+5/3^2+7/3^3+\cdots$ ialah deret dengan suku $(2k+1)(1/3)^k$ untuk $k\ge0$. Pecah menjadi $2\sum k r^k+\sum r^k$. Pada $r=1/3$,

```math
2\frac{r}{(1-r)^2}+\frac1{1-r}
=2\frac{1/3}{(2/3)^2}+\frac32=3.
```

Ini menggeneralisasi trik penggeseran deret berbobot di R3 tanpa melakukan penjumlahan tak berhingga yang belum dibenarkan.

### 6.4 Akar ke-n menuju satu

Untuk tetap $a>0$, kita akan membuktikan

```math
a^{1/n}\longrightarrow 1.
```

Jika $a>1$, tulis $a^{1/n}=1+h_n$ dengan $h_n>0$. Bernoulli memberi

```math
a=(1+h_n)^n\ge1+nh_n,
```

sehingga $0<h_n\le(a-1)/n$. Teorema apit memberikan $h_n\to0$ dan $a^{1/n}\to1$.

Untuk $0<a<1$, gunakan $a^{1/n}=1/(1/a)^{1/n}$. Basis $1/a>1$, sehingga penyebut menuju 1 dan kebalikannya menuju 1. Jika $a=1$, barisan sudah konstan 1.

Untuk $a=0$, akar ke-$n$ bernilai nol; teorema jelas mensyaratkan $a>0$. Basis negatif tidak mempunyai akar real ke-$n$ untuk setiap $n$, sehingga bukan barisan real lengkap yang dimaksud.

Fakta lain yang berguna adalah $n^{1/n}\to1$. Untuk $\varepsilon>0$, ekspansi binomial memberi

```math
(1+\varepsilon)^n\ge\frac{n(n-1)}2\varepsilon^2.
```

Untuk $n>1+2/\varepsilon^2$, ruas kanan melebihi $n$. Maka $1\le n^{1/n}<1+\varepsilon$. Dengan definisi epsilon–N, limitnya 1.

Ini membedakan besar pertumbuhan $n$ dari pertumbuhan eksponensial dengan basis di atas 1: eksponensial akhirnya melampaui $n$ untuk setiap basis tersebut.

### 6.5 Rasio dan perilaku asimtotik

Istilah asimtotik (*asymptotic*) merujuk pada perilaku ketika indeks membesar. Untuk barisan $a_n,b_n$ dengan $b_n\ne0$ akhirnya, notasi $a_n\sim b_n$ sering berarti

```math
\frac{a_n}{b_n}\longrightarrow1.
```

Contoh $a_n=5n^2-4n+1$ dan $b_n=5n^2$. Hasil bagi adalah $1-4/(5n)+1/(5n^2)$ yang menuju 1.

Notasi ini bukan kesamaan dan tidak menjamin $a_n-b_n\to0$. Pada contoh tersebut, selisih $-4n+1$ tidak menuju nol.

Jika sebuah barisan memenuhi $a_n\ne0$ pada semua indeks cukup besar dan

```math
\left|\frac{a_{n+1}}{a_n}\right|\le q<1
```

untuk suatu $q\ge0$ dan setiap indeks setelah ambang $N$, maka $|a_n|\le |a_N|q^{n-N}$, dibuktikan dengan induksi. Karena $q^{n-N}\to0$, barisan $a_n\to0$. Bertukar tanda tidak mengubah estimasi modulus ini.

Jika rasio $a_{n+1}/a_n$ mempunyai limit $r$ dengan $|r|<1$, pilih $q$ yang memenuhi $|r|<q<1$. Definisi limit rasio menjamin kendali di atas akhirnya. Jadi $a_n\to0$.

Untuk $|r|>1$, jika rasio terdefinisi akhirnya, pilih $q$ antara 1 dan $|r|$. Setelah indeks cukup besar, $|a_{n+1}|\ge q|a_n|$, sehingga besar suku tumbuh tak terbatas. Jika $r< -1$, tanda akhirnya berganti.

Untuk $|r|=1$, informasi rasio saja belum cukup. Barisan $1/n$, $n$, dan 1 semuanya mempunyai rasio menuju 1, tetapi masing-masing menuju nol, membesar tanpa batas, dan konstan 1. Barisan $(-1)^n$ memiliki rasio $-1$ dan divergen, sedangkan $(-1)^n/n$ juga memiliki rasio menuju $-1$ tetapi konvergen ke nol.

### 6.6 Desimal berulang dan model langkah/mantulan

Desimal berulang bisa dinyatakan melalui limit deret geometri. Contoh $0{,}272727\ldots$:

```math
\frac{27}{100}+\frac{27}{100^2}+
\frac{27}{100^3}+\cdots
=\frac{27/100}{1-1/100}
=\frac{27}{99}=\frac3{11}.
```

Kita menghitung jumlah limit dari jumlah parsial desimal, bukan menyatakan bahwa setelah sekian banyak digit terdapat digit terakhir.

Sebagai model langkah, sebuah titik bergerak dari 0 menuju 1 dengan setiap langkah menempuh setengah jarak tersisa. Setelah $n$ langkah, posisinya $1-2^{-n}$, yang menuju 1. Bila setiap langkah memerlukan tepat satu detik, seluruh jumlah waktu setelah $n$ langkah adalah $n$ detik; tanpa batas. Jika durasi langkah mengecil berasio $1/2$ dengan langkah pertama satu detik, total durasinya menuju 2 detik. Konvergensi jarak saja belum menentukan konvergensi waktu; diperlukan model waktu.

Jika keadaan lampu secara ideal bergantian antara "nyala" dan "mati" pada durasi yang mengecil dengan rasio $1/2$, total durasi dapat mendekati nilai real berhingga, tetapi urutan keadaan tidak memiliki limit. Maka aturan per langkah tidak menentukan keadaan akhir pada saat batas tersebut. Model memerlukan ketentuan tambahan bila ingin memaknai keadaan sesudah seluruh langkah.

Sekarang model pantulan ideal. Sebuah benda dilepas dari tinggi 5 meter. Setelah setiap kali menyentuh permukaan, tinggi naiknya $3/4$ dari tinggi sebelumnya. Sentuhan pertama terjadi setelah jatuh 5 meter. Jarak sampai sentuhan ke-$n$ adalah

```math
D_n=5+2\sum_{k=1}^{n-1}5(3/4)^k.
```

Faktor 2 menghitung gerak naik dan turun pada setiap pantulan setelah jatuh awal. Menggunakan jumlah geometri berhingga,

```math
D_n=35-30(3/4)^{n-1}.
```

Untuk $n=1$, hasilnya 5, sesuai awal penghitungan. Ketika $n\to\infty$, jarak model menuju 35 meter. Benda nyata tidak melakukan pantulan tak berhingga menurut model sempurna; yang terbukti ialah limit jarak model matematis.

## 7. Jembatan ke luas dan volume melalui jumlah berhingga

### 7.1 Luas di bawah kurva sebagai apitan jumlah persegi panjang

R1 §16.2 menggunakan jumlah pangkat untuk luas dan volume, yang mengantar konsep integral. Kita belum mendefinisikan integral umum, tetapi dapat mempelajari beberapa pendekatan geometri dengan batas eksak.

Ambil daerah $0\le x\le h$, $0\le y\le x^2$, dengan $h>0$. Bagi interval horizontal menjadi $n$ bagian sama panjang $h/n$. Karena $x^2$ naik pada interval tersebut, persegi panjang yang memakai tinggi ujung kiri berada di dalam daerah, sedangkan yang memakai tinggi ujung kanan menutupi daerah.

Jumlah bawah dan atas:

```math
L_n=\frac{h^3}{n^3}\sum_{k=0}^{n-1}k^2,
\qquad
U_n=\frac{h^3}{n^3}\sum_{k=1}^{n}k^2.
```

Formula jumlah kuadrat menunjukkan

```math
U_n=\frac{h^3(n+1)(2n+1)}{6n^2}\to\frac{h^3}{3}.
```

Selisih jumlah atas dan bawah hanya berasal dari suku batas:

```math
U_n-L_n=\frac{h^3}{n}.
```

Maka $L_n$ menuju nilai yang sama. Dengan anggapan ukuran luas geometris monoton terhadap pemuatan daerah (yang telah dipelajari pada geometri), luas daerah diapit di antara keduanya. Jadi luasnya $h^3/3$.

Jika tinggi kurva dikalikan konstanta $c>0$, kedua jumlah dikalikan $c$, sehingga luas $ch^3/3$. Untuk daerah di bawah $y=x^3$, metode serupa memakai jumlah kubik dan memberi luas $h^4/4$.

### 7.2 Volume kerucut dan benda putar

Ambil kerucut dengan tinggi $h>0$ dan jari-jari alas $R>0$. Gunakan koordinat tinggi $x$ diukur dari puncak. Penampang tegak lurus sumbu berjarak $x$ memiliki jari-jari $Rx/h$.

Bagi tinggi menjadi $n$ bagian sama panjang. Volume silinder atas:

```math
U_n=\frac hn\sum_{k=1}^n\pi
\left(R\frac{k}{n}\right)^2
=\frac{\pi R^2h}{n^3}\sum_{k=1}^n k^2.
```

Volume silinder bawah memakai indeks $0$ sampai $n-1$. Selisihnya $\pi R^2h/n\to0$, dan kedua volume pendekatan menuju

```math
V=\frac{\pi R^2h}{3}.
```

Kita memakai sifat monoton volume dan pembatasan silinder yang telah dikenal dari geometri. Ini mengulang pembuktian volume kerucut dengan pendekatan barisan jumlah.

Untuk benda hasil memutar kurva $y=\sqrt x$ sekitar sumbu horizontal pada $0\le x\le h$, luas penampang adalah $\pi x$. Jumlah atas

```math
U_n=\frac{\pi h^2}{n^2}\sum_{k=1}^n k
=\frac{\pi h^2(n+1)}{2n}
```

menuju $\pi h^2/2$. Jumlah bawah berbeda $\pi h^2/n$ dan menuju nilai sama.

Untuk setengah bola berjari-jari $R$, penampang pada $0\le x\le R$ mempunyai luas $\pi(R^2-x^2)$ yang menurun. Gunakan tinggi penampang ujung kanan untuk batas bawah dan ujung kiri untuk batas atas. Salah satu jumlahnya adalah

```math
L_n=\frac Rn
\sum_{k=1}^n\pi\left(R^2-\frac{R^2k^2}{n^2}\right)
=\pi R^3-\frac{\pi R^3}{n^3}\sum_{k=1}^n k^2.
```

Limit $L_n=2\pi R^3/3$. Selisih kedua pendekatan paling tinggi $\pi R^3/n$; maka volume setengah bola $2\pi R^3/3$ dan bola penuh $4\pi R^3/3$.

Konstruksi ini menerangkan **alasan** jumlah pangkat berguna bagi kalkulus. Definisi integral Riemann, syarat integrabilitas dan metode integrasi umum belum diklaim terselesaikan pada bab barisan.

### 7.3 Catatan penggunaan sumber dan batas klaim

**Kredit sumber.** R4 Michael Spivak, *Calculus* edisi 4 (2008), Bab 2 hlm. 21–35: induksi biasa/kuat, prinsip urutan baik, definisi rekursif, sigma, jumlah pangkat, Bernoulli, Fibonacci, dan rata-rata aritmetika/geometri. Bab 8 hlm. 133–143: batas atas/bawah, supremum, kelengkapan sebagai dasar analisis; limit fungsi dan materi lanjutan peta Calculus I tidak dinyatakan selesai di sini. R1 Serge Lang, *Basic Mathematics* (1971), §§16.1–16.3 hlm. 383–399: induksi, jumlah pangkat, aplikasi luas/volume dan deret geometri real/kompleks. R3 Silvanus P. Thompson, *Calculus Made Easy*, expanded edition by Martin Gardner, Preliminary Chapter 2 hlm. 18–29: deret dan limit, proses langkah, model waktu/lampu, desimal berulang, harmonik dan model pantulan, jumlah berbobot; diskusi infinitesimal di hlm. 21–24 diberikan sebagai sejarah/fondasi. R7 Courant, Robbins dan Stewart, *What Is Mathematics?* edisi 2, VI §2 hlm. 289–303 dan Supplement VI (sumber sebelumnya diaudit dari OCR tim): barisan, konsep batas, limit monoton, dan geometri/asimtotik.

Kita memakai pendekatan epsilon–N di dalam sistem bilangan real biasa. R3 mencatat perdebatan historis mengenai infinitesimal dan bahwa analisis nonstandar memberikan kerangka lain yang sah; kita tidak menganggap bilangan real positif dapat lebih kecil dari seluruh $1/n$ (ini akan melawan sifat Archimedes). Teori hiperreal berada di luar lingkup bab ini.

Asal istilah: [sequence](https://www.etymonline.com/word/sequence), [index](https://www.etymonline.com/word/index), [recursive](https://www.etymonline.com/word/recursive), [induction](https://www.etymonline.com/word/induction), [series](https://www.etymonline.com/word/series), [converge](https://www.etymonline.com/word/converge), [limit](https://www.etymonline.com/word/limit), [monotone](https://www.etymonline.com/word/monotone), [supreme](https://www.etymonline.com/word/supreme). Seluruh pembuktian, ilustrasi dan latihan berikut disusun orisinal.

## 8. Latihan bertingkat

Gunakan indeks awal yang diberikan. Jika diminta membuktikan limit, tunjukkan ambang $N$ sebagai fungsi toleransi atau berikan pembuktian dengan teorema yang telah terbukti. Jawaban numerik saja belum cukup.

### A. Indeks, rekurensi dan induksi

1. Untuk $a_n=(-2)^n/(n+1)$ dengan $n\ge0$, tulis enam suku pertama, lalu tulis rumus barisan yang sama dengan indeks mulai 1.
2. Tentukan empat suku awal (termasuk indeks 0) untuk $b_0=3,b_{n+1}=2b_n+4$. Cari bentuk eksplisit.
3. Barisan $c_1=2,c_2=7,c_n=2c_{n-1}-c_{n-2}$ untuk $n\ge3$. Cari bentuk eksplisit dan buktikan lewat beda.
4. Jelaskan mengapa $u_{n+2}=u_{n+1}+u_n$ tidak menentukan satu barisan jika hanya $u_0=2$ diketahui. Beri dua pilihan awal yang berbeda.
5. Buat dua barisan eksplisit dengan tiga suku awal $3,6,12$ tetapi suku keempat berbeda.
6. Buktikan dengan induksi $\sum_{k=1}^n(3k-2)=n(3n-1)/2$.
7. Buktikan bahwa $n(n+1)(n+2)$ habis dibagi 6 untuk $n\ge1$ dengan induksi.
8. Sebuah pembuktian mengklaim $P(n)$ benar untuk semua $n\ge1$ karena $P(1)$ benar dan $P(n)\Rightarrow P(n+1)$ bila $n\ge2$. Jelaskan masalahnya dan apa yang perlu ditambahkan.
9. Jika $f(x+y)=f(x)+f(y)$ untuk semua real, buktikan $f(nx)=nf(x)$ untuk integer positif $n$.
10. Buktikan dengan induksi pada $m$ bahwa $(a^n)^m=a^{nm}$ untuk integer positif $n,m$ dan basis real tetap $a$, memakai definisi rekursif pangkat bulat.

### B. Barisan aritmetika dan geometri

11. Barisan aritmetika mempunyai $a_1=9,d=-4$. Cari $a_{12}$ dan $S_{12}$.
12. Barisan aritmetika dengan $a_4=11, a_{10}=35$. Tentukan suku pertama, beda, dan jumlah sepuluh suku pertama.
13. Jumlahkan $8+13+18+\cdots+98$; tentukan jumlah suku tanpa menebak.
14. Ubah $\sum_{k=4}^{8}(3k+1)$ menjadi jumlah dengan indeks mulai 0, lalu hitung.
15. Hitung $S_6$ untuk barisan geometri $a_1=6,r=-2$.
16. Hitung $\sum_{k=0}^{8}(1/2)^k$.
17. Untuk $a_1=7,r=1$, hitung jumlah 25 suku. Jelaskan mengapa formula hasil bagi tidak dapat langsung dipakai.
18. Barisan geometri dimulai $A,-A/3,A/9,\ldots$. Tentukan $a_7$ dan jumlah empat suku pertama.
19. Buktikan $\sum_{k=0}^{n-1}r^k=(1-r^n)/(1-r)$ dengan mengalikan jumlah dan mengurangkan, untuk $r\ne1$.
20. Dengan $S_n=\sum_{k=1}^n kr^{k-1}$, turunkan $(1-r)S_n=\sum_{k=0}^{n-1}r^k-nr^n$. Hitung $S_4$ untuk $r=1/2$.

### C. Teleskopik, beda hingga, rekurensi trig dan kompleks

21. Hitung $\sum_{k=2}^{n}1/[k(k+1)]$ untuk $n\ge2$.
22. Hitung $\sum_{k=1}^{n}[1/(k+1)^2-1/(k+2)^2]$.
23. Gunakan identitas selisih kubik untuk mencari $\sum_{k=1}^{n}k^2$, dengan asumsi rumus jumlah $k$ sudah diketahui.
24. Hitung $\sum_{k=3}^{7} k^3$ menggunakan rumus jumlah pangkat.
25. Hitung jumlah kuadrat bilangan genap pertama dari 2 hingga $2n$.
26. Untuk $a_n=3n^3-2n$, hitung $\Delta a_n,\Delta^2 a_n,\Delta^3 a_n$.
27. Diketahui $a_0=4,\Delta a_0=5$, dan $\Delta^2a_n=6$ semua $n\ge0$. Temukan $a_n$ dalam bentuk eksplisit.
28. Gunakan identitas beda pangkat untuk menjelaskan mengapa jumlah pangkat ke-5 adalah polinomial berderajat 6 dengan koefisien utama $1/6$.
29. Untuk Fibonacci standar, hitung $F_7$ dan buktikan bahwa $F_{n+2}-F_{n+1}=F_n$. Gunakan untuk menghitung $\sum_{k=1}^{n}F_k$.
30. Hitung $\sum_{k=0}^3 z^k$ untuk $z=i$ dan untuk $z=2i$.
31. Tentukan $\sum_{k=0}^{4}\cos(k\,2\pi/5)$ dan $\sum_{k=0}^{4}\sin(k\,2\pi/5)$ dengan akar kesatuan.
32. Hitung $\sum_{k=0}^{2}\cos(k\pi/3)$ dan $\sum_{k=0}^{2}\sin(k\pi/3)$ menggunakan formula penjumlahan trig.
33. Untuk rekurensi $u_0=0,u_1=\sqrt3/2,u_{n+2}=u_{n+1}-u_n$, tentukan empat suku sesudah $u_1$ dan jelaskan hubungan dengan sinus.
34. Buktikan bahwa $\sum_{k=1}^n (2k-1)^2=n(4n^2-1)/3$ dengan mengembangkan kuadrat dan memakai jumlah pangkat.

### D. Epsilon–N, kelengkapan, dan monotonisitas

35. Buktikan $\lim_{n\to\infty}7/(2n+5)=0$ menggunakan epsilon–N.
36. Buktikan $\lim_{n\to\infty}(4n+3)/(n+2)=4$ dengan mengendalikan error.
37. Untuk $a_n=(-1)^n/(n+2)$, buktikan limit nol; apakah barisan monoton?
38. Tentukan limit $a_n$ jika $a_n=3$ untuk $n\ge15$ dan suku sebelumnya sembarang. Tulis argumen epsilon–N.
39. Buktikan $a_n=2$ untuk $n$ genap dan $a_n=-3$ untuk $n$ ganjil tidak memiliki limit real.
40. Buktikan bahwa $a_n=n^2$ tidak mempunyai limit real.
41. Buktikan dengan definisi bahwa jumlah barisan yang berlimit 2 dan $-3$ berlimit $-1$.
42. Untuk $a_n=n/(n+1)$, tentukan apakah naik atau turun, apakah terbatas, dan buktikan limitnya.
43. Buktikan bahwa jika barisan naik dan terbatas atas, supremum nilai sukunya adalah limitnya.
44. Jika $a_1=3$ dan $a_{n+1}=(a_n+5)/2$, buktikan monoton dan terbatas, lalu temukan limitnya.
45. Jika $b_1=1$ dan $b_{n+1}=4-b_n$, apakah titik tetap 2 merupakan limit barisan? Jelaskan.
46. Tentukan limit bersama selang $[1-10^{-n},1]$ untuk $n\ge1$; jelaskan mengapa hanya ada satu titik yang termasuk semua selang.
47. Gunakan pengelompokan pangkat dua untuk menunjukkan $H_{2^6}\ge4$; apakah deret harmonik ganjil $\sum_{k\ge1}1/(2k-1)$ konvergen?
48. Buktikan bahwa jumlah $\sum_{k=3}^n1/k^2$ dibatasi atas oleh $1/2$ lalu simpulkan konvergensi deretnya.

### E. Perilaku geometri, akar dan model

49. Buktikan Bernoulli untuk $h=-1/4$ melalui induksi, termasuk mengapa pengalian tidak membalik tanda.
50. Buktikan $(3/5)^n\to0$ menggunakan Bernoulli dan pilih syarat $N$ agar besar nilai kurang dari $0{,}01$.
51. Klasifikasikan konvergensi barisan pangkat $r^n$ untuk $r=-2,-1,-1/3,0,1,3/2$.
52. Hitung $\sum_{k=0}^\infty 4(-1/3)^k$, dan beri formula error setelah suku indeks $n$.
53. Untuk $a=7$, buktikan $7^{1/n}\to1$ dan beri syarat integer $n$ agar $7^{1/n}-1<10^{-3}$.
54. Tunjukkan bahwa $n^{1/n}\to1$ dengan batas suku binomial kuadrat.
55. Hitung $\sum_{k=0}^\infty (2k+1)(1/4)^k$ menggunakan identitas jumlah berbobot.
56. Tentukan limit $\sum_{k=0}^n (i/2)^k$ saat $n\to\infty$, dan hitung bagian real serta imajiner hasilnya.
57. Misalkan $a_n=(-1)^n/3^n$. Hitung rasio dan limitnya. Berikan dua contoh barisan dengan rasio menuju 1 tetapi limitnya berbeda atau tidak ada.
58. Ubah desimal berulang $0{,}181818\ldots$ menjadi pecahan menggunakan deret geometri.
59. Benda model dijatuhkan dari tinggi 12 meter dan setiap kali memantul mencapai $1/3$ tinggi sebelumnya. Berapa jarak yang ditempuh sampai sentuhan permukaan keempat? Berapa limit jarak total model?
60. Untuk daerah $0\le x\le3,0\le y\le x^2$, tulis formula jumlah persegi panjang atas dan bawah untuk $n$ partisi sama panjang, lalu tentukan luasnya melalui limit.

## 9. Solusi latihan

### A. Indeks, rekurensi dan induksi

**1.** Suku dari 0 sampai 5 adalah $1,-1,4/3,-2,16/5,-16/3$. Jika kita memakai indeks mulai 1, letakkan $b_n=a_{n-1}=(-2)^{n-1}/n$.

**2.** Suku awal $3,10,24,52$. Titik tetap rekurensi ialah $c=-4$ karena $c=2c+4$. Maka $b_{n+1}+4=2(b_n+4)$, sehingga $b_n=7\cdot2^n-4$. Formula memenuhi $b_0=3$ dan rekurensi, jadi benar menurut induksi.

**3.** $c_n-c_{n-1}=c_{n-1}-c_{n-2}$. Beda tetap $7-2=5$. Maka $c_n=2+5(n-1)=5n-3$, yang berlaku bagi seluruh indeks karena beda dipertahankan oleh rekurensi.

**4.** Kita dapat memilih $u_1=1$, memberi awal $2,1,3,4,7,\ldots$, atau $u_1=4$, memberi $2,4,6,10,16,\ldots$. Kedua pilihan memenuhi aturan, tetapi keluaran berbeda.

**5.** Contoh $a_n=3\cdot2^{n-1}$ dan $b_n=3\cdot2^{n-1}+(n-1)(n-2)(n-3)$. Pada $n=1,2,3$, tambahan nol. Pada $n=4$ hasilnya 24 dan 30.

**6.** Untuk $n=1$, kedua sisi 1. Andaikan formula benar untuk $n$. Tambahkan $3(n+1)-2=3n+1$:

```math
\frac{n(3n-1)}2+3n+1
=\frac{(n+1)(3n+2)}2
=\frac{(n+1)[3(n+1)-1]}2.
```

Induksi selesai.

**7.** Untuk 1 hasil kali 6. Jika $n(n+1)(n+2)$ habis dibagi 6, selisih terhadap suku berikutnya

```math
(n+1)(n+2)(n+3)-n(n+1)(n+2)=3(n+1)(n+2)
```

habis dibagi 6 karena dua integer berurutan mempunyai salah satunya genap. Maka suku berikutnya juga habis dibagi 6. Induksi selesai.

**8.** Langkah dari 1 menuju 2 hilang, sebab implikasi baru tersedia untuk $n\ge2$. Perlu membuktikan $P(2)$ secara langsung atau memperkuat langkah agar berlaku juga pada $n=1$.

**9.** Untuk $n=1$, benar. Andaikan $f(nx)=nf(x)$. Maka $f((n+1)x)=f(nx+x)=f(nx)+f(x)=(n+1)f(x)$.

**10.** Dengan $n$ tetap, basis $m=1$ memberi $a^n=a^n$. Jika $(a^n)^m=a^{nm}$, maka

```math
(a^n)^{m+1}=a^{nm}a^n=a^{nm+n}=a^{n(m+1)}.
```

Hukum penjumlahan pangkat bulat sebelumnya telah dibuktikan melalui induksi dari definisi produk berulang.

### B. Barisan aritmetika dan geometri

**11.** $a_{12}=9+11(-4)=-35$. $S_{12}=12(9-35)/2=-156$.

**12.** $a_{10}-a_4=6d=24$, jadi $d=4$. Dari $11=A+3(4)$ didapat $A=-1$. Jumlah $10(-1+35)/2=170$.

**13.** $98=8+(n-1)5$, sehingga $n=19$. Jumlah $19(8+98)/2=1007$.

**14.** Letakkan $j=k-4$, maka jumlah $\sum_{j=0}^{4}(3j+13)$. Nilainya $3(0+1+2+3+4)+5(13)=95$.

**15.** $S_6=6[1-(-2)^6]/[1-(-2)]=6(1-64)/3=-126$.

**16.** Ada sembilan suku, sehingga $(1-2^{-9})/(1-1/2)=2-1/256=511/256$.

**17.** Semua suku 7, sehingga jumlah $25\cdot7=175$. Formula hasil bagi untuk $r\ne1$ memiliki penyebut $1-r=0$ jika dipakai pada rasio 1.

**18.** $a_7=A(-1/3)^6=A/729$. Jumlah

```math
S_4=A\frac{1-(-1/3)^4}{1+1/3}
=\frac{20A}{27}.
```

**19.** Tuliskan $S=1+r+\cdots+r^{n-1}$ dan $rS=r+r^2+\cdots+r^n$. Selisihnya $S-rS=1-r^n$. Bagi dengan $1-r\ne0$. Untuk $r=1$ jumlahnya $n$ melalui definisi.

**20.** Dalam $S_n-rS_n$, suku tengah pada pangkat $r^j$ memiliki beda koefisien $(j+1)-j=1$, sementara suku terakhir $-nr^n$. Maka identitas berlaku. Untuk $n=4,r=1/2$:

```math
S_4=1+1+\frac34+\frac12=\frac{13}{4}.
```

### C. Teleskopik, beda hingga, rekurensi trig dan kompleks

**21.** Gunakan $1/[k(k+1)]=1/k-1/(k+1)$. Semua suku tengah hilang, tersisa $1/2-1/(n+1)$.

**22.** Teleskopik langsung: $1/2^2-1/(n+2)^2$.

**23.** Identitas $(k+1)^3-k^3=3k^2+3k+1$ dijumlahkan menjadi

```math
(n+1)^3-1=3\sum_{k=1}^n k^2+3n(n+1)/2+n.
```

Kurangi dua suku terakhir, bagi 3, lalu faktorkan hasil menjadi $n(n+1)(2n+1)/6$.

**24.** Rumus jumlah dari 1 sampai 7 memberi $(7\cdot8/2)^2=784$. Kurangi jumlah sampai 2, yaitu 9. Hasil 775.

**25.** $\sum_{k=1}^n(2k)^2=4\sum_{k=1}^n k^2=2n(n+1)(2n+1)/3$.

**26.** Beda pertama

```math
3[(n+1)^3-n^3]-2=9n^2+9n+1.
```

Beda kedua $18n+18$, beda ketiga 18.

**27.** Formula beda tetap kedua memberi

```math
a_n=4+5n+\frac{6n(n-1)}2=3n^2+2n+4.
```

Periksa $a_0=4,a_1=9$, beda pertama 5 pada 0 dan beda kedua konstan 6.

**28.** Dari selisih $(k+1)^6-k^6=6k^5+$ suku pangkat lebih kecil, penjumlahan sisi kiri menghasilkan $(n+1)^6-1$. Jumlah setiap suku pangkat lebih kecil berderajat maksimum 5 berdasarkan induksi pada pangkat. Maka setelah dipindah dan dibagi 6, suku utama $\sum k^5$ adalah $n^6/6$.

**29.** Fibonacci: $0,1,1,2,3,5,8,13$, jadi $F_7=13$. Rekurensi langsung memberi $F_{n+2}-F_{n+1}=F_n$. Jumlahkan $n$ suku dengan indeks $k$ dari 1:

```math
\sum_{k=1}^n F_k
=\sum_{k=1}^n(F_{k+2}-F_{k+1})
=F_{n+2}-F_2=F_{n+2}-1.
```

**30.** Untuk $z=i$, jumlah $1+i-1-i=0$. Untuk $z=2i$, pangkat dua $-4$, pangkat tiga $-8i$, sehingga jumlah $-3-6i$.

**31.** Tetapkan $z=\cos(2\pi/5)+i\sin(2\pi/5)$. Karena $z^5=1,z\ne1$, jumlah $1+z+\cdots+z^4=0$. Bagian real dan imajiner menunjukkan kedua jumlah trig nol.

**32.** Masukkan $n=2,\theta=\pi/3$. Formula kosinus:

```math
\frac{\sin(\pi/2)\cos(\pi/3)}{\sin(\pi/6)}=1.
```

Formula sinus:

```math
\frac{\sin(\pi/2)\sin(\pi/3)}{\sin(\pi/6)}=\sqrt3.
```

**33.** Suku $u_2=\sqrt3/2,u_3=0,u_4=-\sqrt3/2,u_5=-\sqrt3/2$. Ini adalah $u_n=\sin(n\pi/3)$ karena koefisien rekurensinya $2\cos(\pi/3)=1$ dan kedua nilai awal cocok.

**34.** Ekspansi memberi $(2k-1)^2=4k^2-4k+1$. Jumlah:

```math
4\frac{n(n+1)(2n+1)}6
-4\frac{n(n+1)}2+n
=\frac{n(4n^2-1)}3.
```

### D. Epsilon–N, kelengkapan dan monotonisitas

**35.** Ambil $\varepsilon>0$. Pilih integer positif $N>7/(2\varepsilon)$. Untuk $n\ge N$, $7/(2n+5)<7/(2N)<\varepsilon$.

**36.** Selisih dari 4 adalah

```math
\left|\frac{4n+3}{n+2}-4\right|=\frac5{n+2}.
```

Pilih $N>5/\varepsilon$. Untuk $n\ge N$, selisih kurang dari $\varepsilon$.

**37.** Besar suku $1/(n+2)$. Pilih $N>1/\varepsilon$. Limit nol. Karena tanda berganti pada seluruh indeks dan suku tidak pernah nol, barisan bukan monoton.

**38.** Untuk setiap $\varepsilon>0$, pilih $N=15$. Semua $n\ge15$ memberi $|a_n-3|=0<\varepsilon$, limit 3.

**39.** Andaikan limit $L$. Pilih $\varepsilon=1$. Setelah ambang, kita dapat memilih indeks genap dan ganjil sehingga $|2-L|<1$ dan $|-3-L|<1$. Ketaksamaan segitiga memberi $5<2$, kontradiksi.

**40.** Untuk calon limit $L$ dan ambang $N$, pilih integer $n>\max(N,|L|+2)$. Maka $|n^2-L|>1$. Dengan toleransi tetap 1, tidak ada ambang yang memenuhi definisi untuk seluruh indeks berikutnya.

**41.** Untuk $\varepsilon>0$ pilih ambang bagi kedua barisan sehingga masing-masing error dari 2 atau $-3$ kurang dari $\varepsilon/2$. Pilih maksimum ambang. Selisih jumlah dari $-1$ paling besar jumlah kedua error, jadi kurang dari $\varepsilon$.

**42.** $a_n=1-1/(n+1)$, sehingga naik ketika $n$ bertambah, dan terbatas atas oleh 1. Untuk $\varepsilon>0$ pilih $N>1/\varepsilon$; error dari 1 yaitu $1/(n+1)<\varepsilon$, maka limit 1.

**43.** Dengan kelengkapan, $L=\sup\{a_n\}$ ada. Untuk toleransi $\varepsilon>0$, karena $L-\varepsilon$ bukan batas atas, ada $a_N>L-\varepsilon$. Untuk $n\ge N$, monotonisitas dan batas atas memberi $L-\varepsilon<a_n\le L$. Maka $|a_n-L|<\varepsilon$.

**44.** Basis $3\le a_1<5$. Jika $3\le a_n<5$ maka $4\le(a_n+5)/2<5$. Selain itu $a_{n+1}-a_n=(5-a_n)/2>0$. Jadi naik dan terbatas atas oleh 5, mempunyai limit $L$. Ambil limit rekurensi menggunakan hukum jumlah dan skalar: $L=(L+5)/2$, maka $L=5$.

**45.** Barisannya $1,3,1,3,\ldots$, sehingga tidak konvergen. Jika limit ada ia harus memenuhi $L=4-L$, tetapi persamaan titik tetap hanya syarat perlu, bukan bukti keberadaan limit.

**46.** Ujung bawah menuju 1, ujung atas konstan 1. Panjang selang $10^{-n}$ menuju nol. Titik 1 berada di seluruh selang. Jika $x<1$, pilih $n$ sehingga $10^{-n}<1-x$; saat itu $x<1-10^{-n}$ dan berada di luar selang. Jika $x>1$ tidak memenuhi batas atas. Jadi 1 satu-satunya titik bersama.

**47.** Setiap kelompok antara indeks $2^{j-1}+1$ dan $2^j$ mempunyai jumlah paling kecil $1/2$. Dengan enam kelompok, $H_{64}\ge1+6/2=4$. Karena $1/(2k-1)>1/(2k)$ dan deret harmonik tak terbatas, deret harmonik ganjil juga divergen.

**48.** Untuk $k\ge3$,

```math
\frac1{k^2}<\frac1{k(k-1)}=\frac1{k-1}-\frac1k.
```

Maka jumlah dari 3 sampai $n$ kurang dari $1/2-1/n<1/2$. Jumlah parsial naik dan terbatas; teorema monoton menjamin konvergensi.

### E. Perilaku geometri, akar dan model

**49.** Basis $n=1$: $(3/4)^1=1-1/4$. Jika $(3/4)^n\ge1-n/4$, kita boleh mengalikan $3/4>0$ tanpa membalik tanda:

```math
(3/4)^{n+1}\ge(1-n/4)(1-1/4)
=1-(n+1)/4+n/16\ge1-(n+1)/4.
```

**50.** $5/3=1+2/3$. Bernoulli memberi $(3/5)^n\le1/(1+2n/3)$. Untuk toleransi $0{,}01$, pilih $N>150$ agar $2n/3>100$ dan hasil kurang dari $0{,}01$. Untuk toleransi umum $\varepsilon$, pilih $N>3/(2\varepsilon)$.

**51.** $(-2)^n$ tidak terbatas dan tanda berganti; $(-1)^n$ terbatas tetapi divergen; $(-1/3)^n\to0$; $0^n=0$ untuk $n\ge1$; $1^n=1$; $(3/2)^n$ membesar tanpa batas.

**52.** Jumlah $4/(1+1/3)=3$. Jika dijumlahkan dari indeks 0 sampai $n$, error absolut

```math
\frac{4(1/3)^{n+1}}{4/3}=\frac1{3^n}.
```

**53.** $7^{1/n}-1\le6/n$ oleh Bernoulli. Ini membuktikan limit 1 dengan memilih $N>6/\varepsilon$. Untuk toleransi $10^{-3}$ pilih $n>6000$.

**54.** Untuk $\varepsilon>0$, ekspansi $(1+\varepsilon)^n$ memiliki suku $n(n-1)\varepsilon^2/2$. Jika $n>1+2/\varepsilon^2$, suku tersebut lebih besar dari $n$. Maka $1\le n^{1/n}<1+\varepsilon$, membuktikan limit 1.

**55.** Dengan $r=1/4$, gunakan identitas $\sum r^k=1/(1-r)$ dan $\sum kr^k=r/(1-r)^2$. Hasil

```math
2\frac{1/4}{(3/4)^2}+\frac1{3/4}
=\frac89+\frac43=\frac{20}{9}.
```

**56.** Rasio $i/2$ bermodulus $1/2<1$, sehingga jumlah parsial menuju $1/(1-i/2)$. Kalikan dengan konjugat:

```math
\frac{1+i/2}{1+1/4}=\frac45+\frac25 i.
```

Bagian real $4/5$, imajiner $2/5$.

**57.** Rasio $-1/3$; karena modulusnya kurang dari 1, limit nol. Contoh rasio menuju 1: $1/n$ (limit nol) dan $n$ (membesar tanpa batas). Barisan konstan 2 juga memiliki rasio 1 tetapi limit 2.

**58.** $18/100+18/100^2+\cdots$ merupakan deret geometri dengan suku awal $18/100$, rasio $1/100$. Hasil $18/99=2/11$.

**59.** Jarak sampai sentuhan keempat meliputi jatuh awal dan tiga perjalanan naik–turun:

```math
D_4=12+24\left(\frac13+\frac19+\frac1{27}\right)
=12+\frac{104}{9}=\frac{212}{9}\text{ meter}.
```

Limit total $12+24[(1/3)/(1-1/3)]=24$ meter dalam model.

**60.** Lebar setiap partisi $3/n$. Jumlah atas dan bawah:

```math
U_n=\frac{27}{n^3}\sum_{k=1}^{n}k^2,\qquad
L_n=\frac{27}{n^3}\sum_{k=0}^{n-1}k^2.
```

Selisih $27/n$ menuju nol; $U_n=27(n+1)(2n+1)/(6n^2)$ menuju 9. Maka luas daerah 9 satuan persegi.

## 10. Evaluasi penguasaan

1. Barisan $a_0=2,a_{n+1}=4a_n-3$. Temukan bentuk eksplisit dan verifikasi induksi.
2. Buktikan $\sum_{k=1}^n(4k+1)=n(2n+3)$ dengan induksi. Tunjukkan bagaimana hasil juga diperoleh dari jumlah aritmetika.
3. Hitung $\sum_{k=0}^{7}(-2)^k$, kemudian jelaskan apakah deret tak berhingga dengan rasio sama konvergen.
4. Hitung $\sum_{k=1}^n [1/(2k-1)-1/(2k+1)]$ dan limitnya.
5. Untuk $a_n=n^3+2n^2$, tentukan beda pertama, kedua, ketiga, dan jelaskan mengapa beda keempat nol.
6. Buktikan $\lim_{n\to\infty}(5n+7)/(2n+1)=5/2$ melalui pilihan epsilon–N.
7. Tentukan apakah $a_n=(-1)^n$ memiliki limit, dan apakah $b_n=(-1)^n/n^2$ memiliki limit. Berikan pembuktian keduanya.
8. Barisan $a_1=2,a_{n+1}=\sqrt{6+a_n}$. Buktikan naik dan terbatas, lalu cari limit dengan mengendalikan akar kandidat.
9. Untuk $c_n=(2/3)^n$, buktikan limit nol melalui Bernoulli. Hitung $\sum_{k=0}^\infty c_k$ dan formula error setelah indeks $n$.
10. Model benda putar dihasilkan dari kurva $y=\sqrt x$ pada $0\le x\le4$ sekitar sumbu horizontal. Gunakan jumlah penampang silinder atas/bawah untuk menentukan volume limit tanpa formula integral umum.

## 11. Solusi evaluasi dan diagnosis

**1.** Titik tetap $c=4c-3$ memberi $c=1$. Maka $a_{n+1}-1=4(a_n-1)$ dan $a_0-1=1$. Kandidat $a_n=1+4^n$ memenuhi $a_0=2$. Substitusi kandidat pada rekurensi:

```math
4(1+4^n)-3=1+4^{n+1}.
```

Induksi menjamin formula di seluruh domain.

**2.** Basis $n=1$: 5. Jika jumlah sampai $n$ ialah $n(2n+3)$, tambahkan $4(n+1)+1=4n+5$:

```math
n(2n+3)+4n+5=(n+1)(2n+5).
```

Ini formula untuk $n+1$. Dari aritmetika, suku pertama 5, terakhir $4n+1$, sehingga jumlah $n(5+4n+1)/2=n(2n+3)$.

**3.** Ada delapan suku. Jumlah geometri $(1-(-2)^8)/(1+2)=-255/3=-85$. Deret tak berhingga divergen karena besar suku $2^k$ tidak menuju nol.

**4.** Suku $-1/(2k+1)$ saling menghapus dengan suku $1/(2(k+1)-1)$ berikutnya. Tersisa $1-1/(2n+1)$; limit 1.

**5.** Beda pertama $3n^2+7n+3$. Beda kedua $6n+10$, beda ketiga 6, beda keempat nol. Derajat polinomial awal 3 dan beda menurunkan derajat tiap kali sampai konstanta.

**6.**

```math
\left|\frac{5n+7}{2n+1}-\frac52\right|
=\frac{9}{4n+2}.
```

Pilih integer $N>9/(4\varepsilon)$. Maka untuk semua $n\ge N$ error kurang dari $\varepsilon$.

**7.** Jika $(-1)^n$ memiliki limit $L$, toleransi $1/2$ mengharuskan nilai 1 dan $-1$ sama-sama berjarak kurang dari $1/2$ dari $L$ pada indeks cukup besar, mustahil karena jarak keduanya 2. Jadi divergen.

Untuk barisan kedua, $|b_n|=1/n^2$. Pilih $N>1/\sqrt\varepsilon$. Untuk seluruh $n\ge N$, error kurang dari $\varepsilon$, sehingga limit nol.

**8.** Buktikan $2\le a_n<3$. Basis benar; jika $2\le a_n<3$, maka $8\le6+a_n<9$, sehingga $2<\sqrt{6+a_n}<3$. Selain itu

```math
a_{n+1}^2-a_n^2=6+a_n-a_n^2=(3-a_n)(a_n+2)>0.
```

Kedua suku positif, jadi barisan naik. Dengan teorema monoton, limit $L$ ada di $[2,3]$. Dari $a_{n+1}^2=6+a_n$, hukum limit memberi $L^2=6+L$, dengan akar 3 dan $-2$. Hanya 3 berada pada interval batas.

**9.** $3/2=1+1/2$, maka $(2/3)^n\le1/(1+n/2)$. Untuk setiap toleransi, pilih $N>2/\varepsilon$. Limit 0. Jumlah deret $1/(1-2/3)=3$. Jumlah dari indeks 0 sampai $n$ adalah $3[1-(2/3)^{n+1}]$, sehingga error $3(2/3)^{n+1}$.

**10.** Luas penampang $\pi x$ dan lebar partisi $4/n$. Volume atas

```math
U_n=\frac{16\pi}{n^2}\sum_{k=1}^n k
=\frac{8\pi(n+1)}{n}.
```

Volume bawah memakai indeks 0 sampai $n-1$, sehingga $L_n=8\pi(n-1)/n$. Keduanya menuju $8\pi$, maka volume benda putar $8\pi$ satuan kubik dengan asumsi volume diapit oleh kedua aproksimasi silinder.

### Gerbang kesiapan

Anda siap melanjutkan ketika:

- Mampu membedakan domain indeks, nilai suku dan jumlah parsial.
- Dapat memulai induksi dan rekurensi dengan indeks serta jumlah kondisi awal yang tepat.
- Dapat memperoleh jumlah aritmetika, geometri dan teleskopik secara aljabar berhingga terlebih dahulu.
- Mampu menulis dan memakai definisi epsilon–N termasuk penyangkalannya.
- Memahami mengapa barisan monoton terbatas memerlukan sifat kelengkapan real.
- Mampu membuktikan perilaku pangkat geometri, Bernoulli, akar ke-$n$, dan membedakan limit suku dari jumlah deret.
- Dapat menerangkan pendekatan luas/volume sebagai apitan dua jumlah, tanpa menyebutnya integral umum yang belum didefinisikan.

Jika menemui kesulitan, ulangi pembuktian untuk satu contoh kecil terlebih dahulu. Fokus pada syarat yang membuat setiap langkah sah; perhitungan numerik berikutnya akan jauh lebih mudah jika syarat tersebut sudah dipahami.
