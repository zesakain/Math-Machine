# Bab PC 11.1 B — Induksi, ketaksamaan dan pembuktian ekstremum

> **Pertanyaan utama:** mengapa suatu pembuktian langkah demi langkah dapat berlaku untuk seluruh bilangan asli, dan bagaimana ketaksamaan dapat membuktikan adanya nilai ekstrem tanpa terlebih dahulu memakai kalkulus?

Pada PC 10 kita sudah memakai induksi dan rekurensi untuk membangun barisan, menemukan jumlah berhingga dan membuktikan konvergensi tertentu. Bab ini tidak mengulang semua perhitungan itu. Kita sekarang memeriksa alasan di balik metode tersebut: hubungan tiga prinsip bilangan asli, sahnya definisi rekursif, cara membangun pernyataan induktif yang cukup kuat, serta metode ketaksamaan yang dapat menentukan nilai terbaik dari suatu ekspresi.

Tujuan akhirnya adalah kebiasaan membuktikan klaim, memeriksa syarat, dan membedakan batas teoretis dari nilai yang sungguh dicapai.

## 1. Tiga bentuk prinsip bilangan asli

### 1.1 Induksi sebagai pernyataan tentang himpunan

Kita akan bekerja pada $\mathbb N=\{1,2,3,\ldots\}$, kecuali jika secara eksplisit indeks dimulai 0.

Kata induksi berasal dari Latin *inducere*, menuntun atau membawa masuk. Induksi matematis berbeda dari induksi empiris, yaitu menebak aturan dari banyak pengamatan. Dalam matematika, induksi merupakan prinsip yang memberi pembuktian pasti bagi setiap indeks bilangan asli, selama dua syarat logis terpenuhi.

Misalkan $P(n)$ sebuah proposisi yang dapat benar atau salah untuk setiap integer $n\ge1$. Definisikan

```math
A=\{n\in\mathbb N:P(n)\text{ benar}\}.
```

Prinsip induksi biasa mengatakan: jika $1\in A$ dan jika $k\in A$ selalu mengakibatkan $k+1\in A$, maka $A=\mathbb N$.

Disajikan dalam bahasa proposisi:

```math
P(1),\quad
\forall k\ge1\ (P(k)\Rightarrow P(k+1))
\quad\Longrightarrow\quad
\forall n\ge1\ P(n).
```

Pernyataan $P(k)\Rightarrow P(k+1)$ merupakan implikasi. Kita boleh **mengasumsikan** $P(k)$ dalam pembuktian langkah, tetapi harus menurunkan $P(k+1)$ dari asumsi tersebut dan aturan sah lainnya.

Kita tidak mengasumsikan $P(k)$ telah benar untuk semua $k$ sejak awal. Kebenarannya menyebar dari basis melalui implikasi yang dibuktikan.

### 1.2 Tiga pernyataan yang ekuivalen

Kita akan menghubungkan tiga prinsip.

**Prinsip I: induksi biasa.** Jika $P(1)$ benar dan setiap kebenaran $P(k)$ mengakibatkan $P(k+1)$, maka $P(n)$ benar untuk semua asli.

**Prinsip II: induksi kuat.** Jika $P(1)$ benar dan untuk setiap $k\ge1$ kebenaran seluruh $P(1),P(2),\dots,P(k)$ mengakibatkan $P(k+1)$, maka seluruh $P(n)$ benar.

**Prinsip III: prinsip urutan baik** (*well-ordering principle*). Setiap himpunan tak kosong yang terdiri dari bilangan asli memiliki anggota terkecil.

Kata *well-ordering* tidak menyatakan bahwa semua himpunan yang kita tulis otomatis sudah terurut secara fisik. Maksudnya, relasi urutan alami $\le$ pada bilangan asli menjamin adanya nilai paling kecil bagi setiap subhimpunan tak kosong.

Contoh: himpunan $\{n\in\mathbb N:n^2>10\}$ mempunyai elemen terkecil 4. Himpunan kosong tidak mempunyai elemen terkecil. Syarat tak kosong tidak boleh dihapus.

Ketiga prinsip tersebut ekuivalen. Artinya, jika salah satu diterima sebagai prinsip dasar, dua lainnya dapat diturunkan. Kita akan membuktikannya tanpa penalaran berputar.

### 1.3 Induksi biasa mengakibatkan induksi kuat

Andaikan prinsip I tersedia. Kita memiliki $P(1)$, dan implikasi kuat sebagaimana prinsip II.

Buat proposisi baru:

```math
Q(k):\quad P(m)\text{ benar untuk setiap }1\le m\le k.
```

Basis $Q(1)$ sama dengan $P(1)$, sehingga benar.

Andaikan $Q(k)$ benar. Ia memberi seluruh $P(1),\ldots,P(k)$. Implikasi kuat yang tersedia menghasilkan $P(k+1)$. Bersama kebenaran indeks sebelumnya, ini memberi $Q(k+1)$.

Dengan induksi biasa, $Q(k)$ benar untuk setiap asli $k$. Karena $Q(k)$ mencakup $P(k)$, maka seluruh $P(k)$ benar. Selesai.

Inti gagasannya ialah menguatkan pernyataan yang dibuktikan. Kita tidak memerlukan aksioma tambahan yang lebih hebat.

### 1.4 Induksi kuat mengakibatkan prinsip urutan baik

Andaikan prinsip II tersedia. Misalkan $A$ suatu subhimpunan asli yang tidak memiliki anggota terkecil. Kita akan menunjukkan bahwa $A$ harus kosong.

Definisikan $P(n)$ sebagai pernyataan $n\notin A$.

Basis: jika $1\in A$, maka 1 ialah anggota terkecil $A$, kontradiksi. Jadi $P(1)$ benar.

Asumsikan $1,\ldots,k$ seluruhnya tidak berada di $A$. Jika $k+1\in A$, tidak ada anggota $A$ yang lebih kecil daripada $k+1$. Dengan demikian $k+1$ adalah anggota terkecil, berlawanan dengan asumsi.

Maka $k+1\notin A$. Dengan induksi kuat, semua bilangan asli tidak berada di $A$, sehingga $A=\varnothing$.

Kontraposisi dari hasil ini mengatakan: jika $A$ tidak kosong, ia memiliki anggota terkecil. Itulah prinsip III.

### 1.5 Prinsip urutan baik mengakibatkan induksi biasa

Andaikan prinsip III tersedia. Misalkan $P(1)$ benar dan untuk semua $k$ berlaku $P(k)\Rightarrow P(k+1)$.

Jika tidak semua $P(n)$ benar, himpunan contoh tandingan

```math
B=\{n\in\mathbb N:P(n)\text{ salah}\}
```

tidak kosong. Prinsip urutan baik memberi anggota terkecil $m$.

Karena $P(1)$ benar, $m\ne1$ sehingga $m-1\in\mathbb N$. Minimalitas $m$ berarti $P(m-1)$ tidak salah. Jadi $P(m-1)$ benar.

Implikasi langkah memberi $P(m)$ benar. Ini kontradiksi dengan definisi $m\in B$.

Maka $B$ kosong; seluruh $P(n)$ benar. Kita telah menyelesaikan siklus pembuktian

```math
\text{I}\Longrightarrow\text{II}
\Longrightarrow\text{III}\Longrightarrow\text{I}.
```

Cara mencari contoh tandingan terkecil sering berguna ketika sebuah klaim berbunyi "tidak ada bilangan asli yang melanggar syarat".

### 1.6 Batas penerapan prinsip

Induksi pada $\mathbb N$ tidak otomatis membuktikan pernyataan untuk seluruh integer negatif, rasional, atau real.

Misalkan kita tahu $P(1)$ dan $P(x)\Rightarrow P(x+1)$ untuk setiap real $x\ge1$. Kesimpulan langsung hanya memberi $P(1),P(2),P(3),\ldots$. Tidak ada langkah yang membawa kita dari 1 menuju $3/2$.

Contoh konkret: $P(x)$ adalah "$x$ merupakan integer". Pernyataan benar pada 1 dan jika benar untuk $x$, juga benar untuk $x+1$. Tetapi tidak benar untuk $3/2$.

Untuk indeks mulai $n_0$, kita dapat menerapkan induksi pada variabel baru $m=n-n_0+1$ yang mulai 1. Jika ingin membuktikan untuk arah negatif, buat aturan langkah yang bergerak ke bawah atau lakukan transformasi indeks sesuai kebutuhan.

## 2. Definisi rekursif dan kesalahan induktif

### 2.1 Keberadaan dan keunikan aturan rekursif

Dalam PC 10, kita sudah membedakan bentuk eksplisit dengan rekursif. Sekarang kita akan memahami mengapa aturan rekursif dengan keadaan awal yang cukup benar-benar mendefinisikan satu urutan nilai.

Misalkan $S$ himpunan nilai, $a_1\in S$, dan untuk setiap $n\ge1$ tersedia sebuah pemetaan $F_n:S\to S$. Kita mendefinisikan

```math
a_{n+1}=F_n(a_n).
```

Karena $F_1$ menerima $a_1$, kita memperoleh $a_2$ yang sah. Lalu $F_2$ menerima $a_2$ dan menghasilkan $a_3$. Setiap tahap memberi satu nilai karena $F_n$ fungsi, bukan relasi yang boleh menghasilkan beberapa keluaran.

Prinsip rekursi bilangan asli menjamin bahwa prosedur tersebut menentukan barisan tak berhingga. Mengapa konsisten? Untuk setiap panjang berhingga $N$, kita dapat membentuk daftar nilai unik dengan menambahkan satu suku baru. Setiap dua daftar yang panjangnya berbeda memberi awalan yang sama, karena aturan dan nilai awal sama. Maka nilai pada posisi $n$ tidak bergantung pada seberapa panjang daftar yang sempat dibentuk, selama panjangnya sedikitnya $n$.

Keunikan dapat dibuktikan dengan induksi biasa. Jika $a_n$ dan $b_n$ memenuhi aturan serta nilai awal yang sama, maka $a_1=b_1$. Andaikan $a_n=b_n$. Karena $F_n$ fungsi,

```math
a_{n+1}=F_n(a_n)=F_n(b_n)=b_{n+1}.
```

Maka kedua barisan sama di setiap indeks.

Namun aturan yang tidak didefinisikan pada seluruh nilai yang mungkin dicapai dapat gagal. Contoh $a_1=1,a_{n+1}=1/(a_n-1)$ tidak menghasilkan suku kedua real. Kita memerlukan pemeriksaan domain, bukan sekadar bentuk simbolik rekurensi.

### 2.2 Rekurensi dengan dua keadaan awal

Misalkan $a_1,a_2$ diketahui dan $a_{n+2}=G_n(a_n,a_{n+1})$. Untuk membuktikan bahwa suatu bentuk eksplisit $b_n$ adalah solusi, kita harus memeriksa dua tahap awal:

```math
b_1=a_1,\qquad b_2=a_2.
```

Kemudian kita memeriksa bahwa aturan untuk suku berikutnya terpenuhi jika dua suku sebelumnya cocok. Induksi kuat atau induksi biasa pada proposisi gabungan "$a_k=b_k$ dan $a_{k+1}=b_{k+1}$" memberi keunikan.

Contoh:

```math
a_1=2,\quad a_2=5,\quad
a_{n+2}=3a_{n+1}-2a_n.
```

Kita menduga $a_n=3\cdot2^{n-1}-1$. Pemeriksaan dua basis memberi $2$ dan $5$. Selanjutnya:

```math
\begin{aligned}
3(3\cdot2^n-1)-2(3\cdot2^{n-1}-1)
&=9\cdot2^n-3\cdot2^n-1\\
&=3\cdot2^{n+1}-1.
\end{aligned}
```

Maka formula tersebut benar untuk setiap indeks. Menguji hanya $a_1$ tidak cukup untuk aturan yang memakai dua suku terdahulu.

### 2.3 Bilangan asli sebagai himpunan induktif

R4 Bab 2 juga membahas cara menyatakan bilangan asli secara rigor ketika bilangan real sudah dianggap tersedia.

Sebuah himpunan $S\subseteq\mathbb R$ disebut induktif jika $1\in S$ dan $x\in S\Rightarrow x+1\in S$.

Contoh: seluruh real adalah induktif; real positif juga induktif; bilangan asli adalah induktif. Himpunan real positif kecuali 5 bukan induktif karena 4 termasuk tetapi 5 tidak.

Definisikan $N_*$ sebagai irisan seluruh himpunan induktif dalam real, yaitu himpunan real yang termasuk **setiap** himpunan induktif. Himpunan ini mengandung 1. Jika $x\in N_*$, maka $x$ berada pada tiap himpunan induktif, sehingga $x+1$ juga berada pada tiap himpunan itu. Maka $N_*$ sendiri induktif.

Irisan apa pun dari himpunan induktif tetap induktif; penyatuan juga induktif, tetapi penyatuan umumnya menghasilkan himpunan yang lebih besar. Karena $N_*$ adalah yang terkecil di bawah pemuatan, kita memperoleh cara yang tepat untuk menamai sistem bilangan asli tanpa mengandalkan simbol "dan seterusnya" saja.

Dalam fondasi bilangan asli yang lain, kita dapat memulai dari Peano dan operasi suksesor (penerus). Bab ini tidak membangun keseluruhan real dari awal. Kedua pendekatan adalah pilihan fondasi yang berbeda dan harus digunakan secara konsisten.

### 2.4 Pembuktian yang tidak sah: mengenali celah langkah

Pertimbangkan klaim palsu: semua kartu dalam tumpukan berhingga mempunyai warna yang sama.

Untuk satu kartu, pernyataannya benar. Pembuktian palsu berargumen: andaikan setiap tumpukan $n$ kartu memiliki warna sama. Ambil $n+1$ kartu; $n$ kartu pertama satu warna, $n$ kartu terakhir juga satu warna. Karena kedua bagian berbagi kartu, seluruh tumpukan satu warna.

Celahnya muncul dari $n=1$ menuju 2. Satu kartu pertama dan satu kartu terakhir tidak memiliki anggota bersama. Jadi tidak ada alasan mengidentikkan warna keduanya. Langkah yang dibuktikan mungkin berlaku untuk $n\ge2$ jika asumsi benar, tetapi tidak untuk $n=1$.

Kesalahan lain: klaim $2^n>n^2$ untuk setiap $n\ge1$. Jika seseorang menunjukkan implikasi tersebut hanya mulai $n\ge5$ dan memeriksa basis 1, pembuktiannya tidak sah karena $n=2,3,4$ tidak dijangkau. Faktanya $2^2=4$ sama dengan $2^2$ pada ruas kuadrat, sehingga ketaksamaan ketat sudah gagal.

Pembuktian induktif perlu memeriksa indeks awal **dan** seluruh langkah dari indeks tersebut. Langkah tidak boleh memakai akibat yang justru sedang dibuktikan tanpa alasan.

Ada jebakan domain lain. Andaikan seseorang mengklaim, untuk setiap $n\ge1$, seluruh pasangan integer positif $a,b$ dengan $\max(a,b)=n$ harus sama. Basis $n=1$ benar. Langkah palsu mengurangi kedua bilangan dengan 1, sehingga $\max(a-1,b-1)=n$, lalu menerapkan hipotesis induksi. Namun jika salah satu bilangan semula 1, hasil pengurangan adalah 0, yang **bukan** bagian domain integer positif pada pernyataan. Contoh $a=1,b=2$ langsung menunjukkan kesalahannya. Rumus aljabar benar tetapi prasyarat penggunaan hipotesis tidak dipenuhi.

### 2.5 Contoh penguatan proposisi dan pembuktian minimal

Kita ingin membuktikan bahwa setiap integer $n\ge12$ dapat ditulis $4a+5b$ dengan integer taknegatif $a,b$.

Jika kita hanya mengasumsikan $n$ mempunyai representasi, menambah 1 tidak langsung menambah 4 atau 5. Gunakan dua gagasan:

- Periksa basis berurutan: $12=3\cdot4$, $13=2\cdot4+5$, $14=4+2\cdot5$, $15=3\cdot5$.
- Jika $n+1\ge16$, maka $n+1-4\ge12$ dan kurang dari $n+1$. Menurut induksi kuat, nilai tersebut memiliki representasi. Tambahkan 4 untuk mendapatkan $n+1$.

Bukti kuat membuat langkah lebih mudah karena kita dapat mundur empat posisi, bukan hanya satu.

Contoh lain: jika setiap integer lebih besar dari 1 mempunyai faktor prima, maka faktorisasi prima dapat diperoleh melalui induksi kuat. Secara minimal, andaikan ada integer $m>1$ yang tidak memiliki faktorisasi prima, pilih yang terkecil. Jika $m$ prima, $m$ sendiri adalah faktorisasi. Jika komposit, tulis $m=ab$ dengan $1<a,b<m$. Minimalitas membuat keduanya memiliki faktorisasi, lalu hasil kali kedua faktorisasi memberi faktorisasi $m$, kontradiksi.

Keberadaan faktorisasi berbeda dari keunikan; pembuktian ini tidak dengan sendirinya menunjukkan bahwa dua representasi prima harus sama. Keunikan sudah dipelajari pada Basic Math.

### 2.6 Induksi untuk objek geometri, bukan hanya bilangan

Suatu pernyataan induktif dapat berbicara mengenai keluarga objek yang diindeks oleh banyaknya bagian. Contoh: jumlah sudut dalam poligon cembung bersisi $m\ge3$ adalah $(m-2)\pi$ radian.

Basis $m=3$ adalah teorema jumlah sudut segitiga. Untuk poligon cembung bersisi $m+1$, potong satu segitiga melalui diagonal yang menghubungkan dua tetangga suatu titik sudut; bagian lainnya merupakan poligon cembung bersisi $m$. Jumlah sudut tidak berubah selain penjumlahan kedua bagian karena setiap sudut yang dipotong terbagi menjadi dua sudut dalam daerah. Maka hasil $(m-2)\pi+\pi=(m-1)\pi$, yakni rumus untuk $m+1$.

Contoh kedua: paling banyak berapa daerah yang dapat dibentuk oleh $n$ garis lurus pada bidang? Batas sederhana adalah $2^n$. Untuk $n=0$, ada satu daerah. Menambah satu garis membuat setiap daerah lama terbelah paling banyak menjadi dua karena daerah yang ditentukan oleh garis-garis sebelumnya cembung (merupakan irisan setengah bidang terbuka). Maka jumlah daerah baru paling banyak dua kali jumlah lama, yaitu $2^{n+1}$.

Kita tidak menyatakan $2^n$ selalu tercapai. Misalnya tiga garis tidak dapat menghasilkan delapan daerah. Batas yang lebih rapat ialah $1+n(n+1)/2$: ketika menambahkan garis ke-$n+1$ yang berbeda dari semua garis sebelumnya, ia dapat berpotongan dengan paling banyak $n$ titik berbeda pada garis lama, sehingga terbagi menjadi paling banyak $n+1$ ruas atau sinar. Setiap bagian itu dapat membelah paling banyak satu daerah; jika garis baru berimpit dengan garis lama, daerah tidak bertambah. Dari basis $R_0=1$ diperoleh $R_{n+1}\le R_n+n+1$.

Batas rapat tercapai bila tidak ada garis sejajar dan tidak ada tiga garis berpotongan di titik yang sama. Contoh keluarga dengan kondisi tersebut adalah garis $y=t x+t^2$ bagi parameter integer berbeda $t=1,\ldots,n$: perpotongan garis parameter $a,b$ mempunyai absis $-(a+b)$, sehingga untuk parameter ketiga berbeda tidak mungkin titik potongnya bersamaan. Ini memisahkan pembuktian batas atas dari pembuktian pencapaian.

## 3. Induksi untuk ketaksamaan, jumlah dan struktur bilangan

### 3.1 Ketaksamaan Bernoulli yang lebih teliti

Di PC 10 kita memakai Bernoulli untuk menunjukkan perilaku akar dan pangkat. Sekarang perhatikan makna tanda serta kesamaan.

Untuk $h\ge-1$ dan integer $n\ge1$,

```math
(1+h)^n\ge1+nh.
```

Basis $n=1$ berlaku dengan kesamaan. Dalam langkah induksi, faktor $1+h$ taknegatif. Jadi pengalian menjaga arah ketaksamaan:

```math
\begin{aligned}
(1+h)^{n+1}&\ge(1+nh)(1+h)\\
&=1+(n+1)h+nh^2\\
&\ge1+(n+1)h.
\end{aligned}
```

Untuk $n\ge2$ dan $h\ne0$, suku tambahan pada langkah terakhir positif. Maka Bernoulli ketat. Jika $h=0$ atau $n=1$, kesamaan berlaku.

Jika $h=-1$, ruas kiri 0 untuk $n\ge1$, ruas kanan $1-n\le0$; ketat untuk $n>1$. Kita tetap dapat mengalikan oleh 0 pada langkah induksi, karena ketaksamaan takketat memungkinkan kedua sisi menjadi nol.

Syarat $h\ge-1$ tidak boleh dibuang begitu saja. Untuk $h=-4,n=3$, ruas kiri $(-3)^3=-27$, ruas kanan $-11$, sehingga ketaksamaan gagal.

### 3.2 Menaksir pangkat tanpa kalkulator dan tanpa limit

Sekarang ambil $a>1$. Dengan $a=1+h$ dan $h>0$, Bernoulli memberikan $a^n\ge1+n(a-1)$.

Jika kita ingin memastikan $1{,}02^n>3$, cukup minta $1+0{,}02n>3$, yaitu $n>100$. Pilihan $n=101$ cukup; kita tidak mengklaim indeks ini minimum.

Bernoulli menghasilkan **batas aman** yang mudah dibuktikan, bukan selalu pendekatan numerik paling rapat. Dalam banyak pekerjaan pembuktian, menemukan ambang yang bekerja sudah cukup.

Untuk $0<r<1$, tulis $1/r=1+h$, $h>0$. Maka

```math
r^n\le\frac1{1+nh}.
```

Batas ini menghubungkan pertumbuhan pangkat dengan barisan kebalikan linear, dan menjelaskan mengapa deret geometri berasio kecil bisa memiliki limit. Detail epsilon–N telah dibuktikan pada PC 10.

### 3.3 Menguatkan ketaksamaan dalam langkah induksi

Buktikan $2^n\ge n^2$ untuk setiap integer $n\ge4$.

Basis $n=4$: kedua ruas 16. Untuk langkah, andaikan $2^n\ge n^2$ dengan $n\ge4$. Maka

```math
2^{n+1}=2(2^n)\ge2n^2.
```

Kita masih membutuhkan $2n^2\ge(n+1)^2$. Selisihnya

```math
2n^2-(n+1)^2=n^2-2n-1=(n-1)^2-2.
```

Untuk $n\ge4$, ruas ini positif. Maka $2^{n+1}>(n+1)^2$ dan pembuktian selesai.

Perhatikan bahwa asumsi induksi sendiri belum cukup: kita harus membuktikan ketaksamaan penghubung. Indeks awal $n=4$ dipilih karena ketaksamaan itu berlaku pada seluruh langkah yang digunakan.

Kita juga dapat menyimpulkan kesamaan hanya pada $n=4$ dalam domain $n\ge4$, sebab semua langkah setelahnya menghasilkan ketat.

### 3.4 Pola jumlah, bukan hafalan rumus

Kita sudah mengenal metode teleskopik untuk jumlah pangkat pada PC 10. Di sini kita melihat prinsip pembuktian rumus alternatif melalui beda dan keadaan awal. R7 hlm. 15 menekankan perbedaan antara menemukan formula dan memverifikasinya dengan induksi: pembuktian induksi membuktikan sebuah kandidat yang sudah dinyatakan, tetapi tidak harus menjelaskan bagaimana kandidat tersebut ditemukan. Percobaan, pola, atau intuisi boleh memandu penemuan; kebenaran akhir memerlukan pembuktian. Metode beda hingga memberi salah satu strategi sistematis untuk menemukan kandidat tertentu.

Andaikan $S(n)=\sum_{k=1}^n a_k$, dengan $S(0)=0$. Jika suatu formula kandidat $F(n)$ mempunyai

```math
F(0)=0,\qquad F(n)-F(n-1)=a_n\quad(n\ge1),
```

maka $F(n)=S(n)$ untuk seluruh $n$.

Buktinya langsung dari keunikan rekurensi atau jumlah teleskopik. Setiap formula jumlah yang ditemukan harus memenuhi syarat awal serta beda. Dua syarat ini merupakan cara cepat menguji jawaban tanpa menjumlahkan ratusan suku.

Contoh: kita ingin membuktikan

```math
\sum_{k=1}^n(4k-1)=n(2n+1).
```

Kandidat $F(n)=2n^2+n$ memenuhi $F(0)=0$. Selisih

```math
F(n)-F(n-1)=4n-1.
```

Maka formula terbukti untuk semua $n$.

Untuk penjumlahan pangkat yang lebih rumit, strategi ini dapat digunakan setelah memperoleh kandidat melalui selisih pangkat. Sebagai contoh,

```math
S_2(n)=\frac{n(n+1)(2n+1)}6
```

harus memenuhi $S_2(0)=0$ dan $S_2(n)-S_2(n-1)=n^2$. Pemeriksaan beda memang memberi $n^2$.

### 3.5 Induksi pada hasil kali dan koefisien binomial

Contoh identitas hasil kali:

```math
\prod_{j=1}^{n}\left(1+\frac1j\right)=n+1.
```

Karena setiap faktor $(j+1)/j$, hasil kali membatalkan penyebut dan pembilang berurutan. Ini juga mudah dibuktikan dengan induksi: untuk $n=1$ hasil 2, dan jika hasil sampai $n$ adalah $n+1$, mengalikan faktor berikutnya $(n+2)/(n+1)$ menghasilkan $n+2$.

Notasi $\prod$ memakai huruf Yunani pi besar untuk produk, analog dari $\sum$ untuk jumlah. Produk kosong didefinisikan 1, supaya identitas rekurensi mulai dari nol bekerja.

Untuk koefisien binomial, dari perluasan $(1+x)^n$ kita tahu koefisien $x^k$ adalah $\binom nk$. Kalikan dengan $1+x$ untuk memperoleh koefisien $x^k$ pada $(1+x)^{n+1}$:

```math
\binom{n+1}{k}=\binom nk+\binom n{k-1}.
```

Ini bentuk rekursif identitas Pascal. Dengan konvensi $\binom nk=0$ bila $k<0$ atau $k>n$, rumus juga bekerja pada kedua batas.

Bentuk rekursif tersebut menyediakan pembuktian induktif teorema binomial yang telah diaudit pada Basic Math. Ketaksamaan Bernoulli untuk $h\ge0$ juga terlihat dari ekspansi karena semua suku setelah $1+nh$ taknegatif; namun pembuktian induksi tetap diperlukan untuk menangani $-1\le h<0$ tanpa salah tanda.

### 3.6 Fibonacci: identitas, batas dan teknik dua basis

Barisan Fibonacci standar mempunyai $F_0=0,F_1=1$ dan $F_{n+2}=F_{n+1}+F_n$. Kita sudah menemukan formula eksplisitnya pada PC 10.

Sekarang kita membuktikan tiga fakta menggunakan rekurensi, tanpa bergantung pada akar persamaan karakteristik.

Pertama, jumlah sampai indeks $n$:

```math
\sum_{k=1}^n F_k=F_{n+2}-1.
```

Dari rekurensi $F_k=F_{k+2}-F_{k+1}$, jumlah teleskopik memberi formula. Pembuktian induksi juga mudah: saat $n=1$, $F_3-1=1$; ketika menambah $F_{n+1}$, formula berubah menjadi $F_{n+2}+F_{n+1}-1=F_{n+3}-1$.

Kedua, identitas Cassini:

```math
F_{n+1}F_{n-1}-F_n^2=(-1)^n,\qquad n\ge1.
```

Untuk $n=1$, ruas kiri $F_2F_0-F_1^2=-1$. Tetapkan $C_n=F_{n+1}F_{n-1}-F_n^2$. Dari rekurensi:

```math
\begin{aligned}
C_{n+1}
&=F_{n+2}F_n-F_{n+1}^2\\
&=(F_{n+1}+F_n)F_n-F_{n+1}^2\\
&=-\big[F_{n+1}(F_{n+1}-F_n)-F_n^2\big]\\
&=-C_n.
\end{aligned}
```

Karena $F_{n+1}-F_n=F_{n-1}$, tanda berganti setiap langkah. Dengan basis $C_1=-1$, hasil $C_n=(-1)^n$.

Ketiga, sebuah batas pertumbuhan kasar:

```math
F_n\le2^{n-1},\qquad n\ge1.
```

Basis $F_1=1$ dan $F_2=1$ memenuhi. Jika dua suku berturut-turut memenuhi, maka

```math
F_{n+2}=F_{n+1}+F_n\le2^n+2^{n-1}<2^{n+1}.
```

Jadi batas benar untuk semua $n$. Kita memakai dua basis karena rekurensi mempunyai dua suku sebelumnya. Batas ini tidak menyatakan bahwa Fibonacci tepat berperilaku seperti $2^{n-1}$; ia hanya memberikan batas atas yang sah.

### 3.7 Model menghitung langkah minimum

R4 Bab 2 memuat keluarga latihan yang menanyakan jumlah langkah minimal pada suatu proses rekursif. Kita terapkan gagasannya dengan model pemindahan tumpukan cakram pada tiga tiang.

Ada $n$ cakram berbeda ukuran, tersusun besar ke kecil. Aturan: pindahkan satu cakram teratas setiap langkah, dan jangan menempatkan cakram lebih besar di atas yang lebih kecil. Tujuan memindahkan tumpukan dari tiang asal ke tiang tujuan.

Tuliskan $T_n$ jumlah langkah minimum. Untuk memindahkan cakram terbesar, seluruh $n-1$ cakram kecil harus dikumpulkan di tiang ketiga terlebih dahulu. Setelah cakram terbesar dipindahkan, tumpukan kecil harus dipindahkan lagi ke atasnya.

Strategi ini menunjukkan adanya prosedur dengan $2T_{n-1}+1$ langkah. Untuk membuktikan batas bawah yang sama, perhatikan perpindahan terakhir cakram terbesar ke tiang tujuan. Tepat sebelumnya semua cakram kecil harus berada di tiang ketiga. Agar cakram terbesar dapat bergerak pertama kali, semua cakram kecil telah dipindahkan dari tiang awal, memerlukan sedikitnya $T_{n-1}$ langkah. Sesudah perpindahan terakhir cakram terbesar, memindahkan seluruh cakram kecil ke tujuan memerlukan sedikitnya $T_{n-1}$ langkah lagi.

Bagian awal dan akhir tidak tumpang tindih dan di antaranya terjadi sekurang-kurangnya satu perpindahan cakram terbesar. Maka setiap prosedur sah memerlukan minimal $2T_{n-1}+1$.

Jadi $T_0=0$ dan

```math
T_n=2T_{n-1}+1.
```

Dengan induksi $T_n=2^n-1$. Kita tidak hanya membangun sebuah strategi; kita juga membuktikan tidak ada strategi yang memakai langkah lebih sedikit. Perbedaan antara konstruksi batas atas dan pembuktian batas bawah adalah pokok pelajaran ini.

## 4. Rata-rata aritmetika–geometri dan syarat kesamaan

### 4.1 Ketaksamaan untuk dua bilangan

Untuk $a,b\ge0$, permintaan untuk menemukan nilai tengah melahirkan dua objek yang berbeda:

```math
A=\frac{a+b}{2},\qquad G=\sqrt{ab}.
```

Istilah *mean* berarti rata-rata. *Arithmetic mean* menggunakan penjumlahan dan pembagian dengan jumlah data. *Geometric mean* menggunakan hasil kali dan akar pangkat sesuai banyaknya data. Dalam masing-masing definisi kita menyatakan syarat real dan taknegatif.

Karena $(\sqrt a-\sqrt b)^2\ge0$,

```math
a+b-2\sqrt{ab}\ge0.
```

Bagi 2, maka

```math
\frac{a+b}{2}\ge\sqrt{ab}.
```

Kesamaan berlaku tepat jika akar kedua bilangan sama, yaitu $a=b$.

Ini disebut ketaksamaan AM–GM, singkatan dari *arithmetic mean–geometric mean inequality*. Jika salah satu bilangan nol, pembuktian masih sah. Jika keduanya nol, kesamaan berlaku. Kita tidak memperluas definisi rata-rata geometri real positif ke data negatif secara otomatis.

### 4.2 Bukti untuk pangkat dua banyak bilangan

Untuk $n$ bilangan taknegatif $a_1,\ldots,a_n$, definisikan

```math
A_n=\frac1n\sum_{j=1}^n a_j,\qquad
G_n=\sqrt[n]{\prod_{j=1}^n a_j}.
```

Kita hendak membuktikan $A_n\ge G_n$.

Mulailah dari kasus $n=2^k$. Untuk $k=0$, terdapat satu bilangan dan kesamaan jelas. Andaikan formula berlaku bagi $m=2^k$ bilangan. Bagi $2m$ bilangan menjadi dua kelompok berukuran $m$. Misalkan rata-rata aritmetika kelompok $A^{(1)},A^{(2)}$ dan rata-rata geometri $G^{(1)},G^{(2)}$.

Asumsi induksi memberi $A^{(1)}\ge G^{(1)}$ dan $A^{(2)}\ge G^{(2)}$. Dari kasus dua bilangan:

```math
A_{2m}=\frac{A^{(1)}+A^{(2)}}2
\ge\sqrt{A^{(1)}A^{(2)}}
\ge\sqrt{G^{(1)}G^{(2)}}=G_{2m}.
```

Perkalian takketat sah karena semua besaran taknegatif.

Kapan kesamaan berlaku? Jika semua bilangan nol, kesamaan jelas. Jika setidaknya satu positif tetapi ada bilangan nol, rata-rata aritmetika positif sedangkan rata-rata geometri nol, jadi ketat.

Jika semua bilangan positif, kesamaan pada seluruh rantai membutuhkan kesamaan dalam masing-masing kelompok dan kedua rata-rata kelompok sama. Dari induksi, setiap kelompok berisi bilangan yang sama dan kedua nilai kelompok sama satu sama lain. Maka semua bilangan sama. Sebaliknya, jika semua bilangan sama, kesamaan langsung berlaku.

### 4.3 Memperoleh AM–GM untuk sembarang $n$

Bukti pangkat dua memberi ketaksamaan untuk $N=2^k$. Ambil sembarang $n\ge1$. Pilih $N=2^k\ge n$.

Tambahkan $N-n$ bilangan yang masing-masing bernilai $A_n$. Rata-rata aritmetika daftar yang diperpanjang tetap $A_n$ karena jumlahnya $nA_n+(N-n)A_n=NA_n$.

Dengan ketaksamaan kasus pangkat dua:

```math
A_n^N\ge(a_1\cdots a_n)A_n^{N-n}.
```

Jika $A_n=0$, semua data taknegatif bernilai nol. Jika $A_n>0$, bagi kedua ruas dengan $A_n^{N-n}$ positif, lalu ambil akar pangkat $n$:

```math
A_n^n\ge a_1\cdots a_n
\quad\Longrightarrow\quad A_n\ge G_n.
```

Kesamaan pada daftar yang diperpanjang berlaku tepat ketika seluruh bilangan, termasuk tambahan $A_n$, sama. Maka untuk daftar awal kesamaan tepat ketika $a_1=\cdots=a_n$.

Ini sering disebut metode induksi mundur Cauchy: kita naik ke banyak elemen yang diketahui (pangkat dua), lalu kembali ke sembarang banyak elemen dengan menambahkan rata-rata. Kita tidak mengasumsikan bahwa maksimum sebuah fungsi pasti ada.

### 4.4 Pembuktian melalui pemerataan: mengapa proses berhenti

Ada bukti lain yang memperlihatkan perubahan hasil kali ketika jumlah tetap. Misalkan semua bilangan nonnegatif dan rata-ratanya $A>0$. Jika tidak semuanya sama, ada satu bilangan $a<A$ dan ada bilangan $b>A$.

Ganti pasangan tersebut dengan $A$ serta $a+b-A$. Jumlah tetap, dan bilangan kedua baru nonnegatif karena $b>A$ sehingga $a+b-A>a\ge0$.

Perbedaan produk pasangan lama dan baru:

```math
A(a+b-A)-ab=(A-a)(b-A)>0.
```

Jadi hasil kali pasangan meningkat. Jika seluruh bilangan lain positif, produk seluruh daftar meningkat; jika ada faktor nol yang tidak disentuh, produk seluruh daftar setidaknya tidak menurun.

Setiap langkah dapat dipilih dari dua bilangan yang belum sama dengan $A$. Sesudah perubahan, sedikitnya satu bilangan tambahan tepat $A$ dan tidak akan disentuh lagi. Karena banyak bilangan berhingga, setelah paling banyak $n-1$ langkah seluruhnya sama $A$; jika hanya satu belum sama, jumlah tetap memaksanya sama pula.

Maka produk awal tidak melebihi $A^n$, sehingga $G_n\le A_n$. Kasus kesamaan: jika $A=0$ semua nol; jika ada nol dan ada positif, awal memiliki produk nol dan $A^n>0$; jika semua positif dan tidak sama, langkah pertama sudah memperbesar produk secara ketat. Jadi kesamaan tepat bila semua sama.

Metode ini membuktikan ekstremum melalui transformasi berhingga, bukan asumsi bahwa proses "mendekati" sebuah maksimum yang belum diketahui keberadaannya.

### 4.5 Contoh penerapan dengan syarat

Untuk $x>0$, ambil dua bilangan $x$ dan $16/x$:

```math
\frac{x+16/x}{2}\ge\sqrt{16}=4.
```

Maka $x+16/x\ge8$, dan kesamaan tepat ketika $x=16/x$, yaitu $x=4$ (akar negatif dilarang oleh domain).

Jadi nilai minimum 8 benar-benar tercapai pada $x=4$. Jika domain diubah menjadi $0<x<3$, kesamaan tidak dapat dicapai. Ketaksamaan 8 masih benar sebagai batas bawah, tetapi tidak otomatis merupakan infimum domain itu.

Contoh berbeda: untuk $a,b,c>0$ dengan $abc=27$,

```math
\frac{a+b+c}{3}\ge\sqrt[3]{27}=3.
```

Maka $a+b+c\ge9$. Kesamaan tepat ketika ketiganya sama. Pilih $a=b=c=3$; memenuhi syarat produk. Minimum 9 tercapai.

### 4.6 Rata-rata tertimbang: batas dasar dan kehati-hatian

Jika bobot $w_j\ge0$ mempunyai jumlah 1, rata-rata tertimbang $\sum_j w_jx_j$ adalah kombinasi konveks. Untuk setiap nilai $x_j$ yang berada pada interval $[m,M]$,

```math
m=\sum_jw_jm\le\sum_jw_jx_j
\le\sum_jw_jM=M.
```

Ini tidak memerlukan AM–GM dan berlaku juga untuk data negatif.

Untuk bobot rasional taknegatif $w_j=p_j/N$ dengan $p_j$ integer dan jumlah $p_j=N$, AM–GM untuk daftar $N$ nilai (masing-masing $x_j$ diulang $p_j$ kali) memberi untuk data positif

```math
\prod_j x_j^{w_j}\le\sum_jw_jx_j.
```

Bobot nol berarti nilai itu tidak berkontribusi. Untuk bobot real umum, pembuktian dapat dilanjutkan dengan pendekatan bobot rasional, hukum pangkat real dan kontinuitas yang telah dibangun pada PC 6; dalam bab ini kita hanya memakai bentuk tidak berbobot atau bobot rasional yang pembuktiannya jelas.

### 4.7 Luas dan keliling, serta tiga rata-rata produk simetris

Untuk persegi panjang dengan sisi positif $x,y$ dan keliling tetap $2p$, berlaku $x+y=p$. Dengan menulis $m=p/2$ dan $d=(x-y)/2$, luas adalah

```math
xy=(m+d)(m-d)=m^2-d^2\le m^2.
```

Kesamaan saat $d=0$, yaitu persegi. Sebaliknya, jika luas tetap $xy=A>0$, AM–GM memberi $2(x+y)\ge4\sqrt A$; lagi-lagi persegi mencapai batas keliling terendah. Satu ketaksamaan dapat dibaca sebagai dua masalah ekstremum dengan kendala berbeda.

Untuk tiga bilangan positif $a,b,c$, definisikan tiga besaran:

```math
M_1=\frac{a+b+c}{3},\quad
M_2=\sqrt{\frac{ab+bc+ca}{3}},\quad
M_3=\sqrt[3]{abc}.
```

AM–GM pada data $ab,bc,ca$ memberikan

```math
\frac{ab+bc+ca}{3}\ge (a^2b^2c^2)^{1/3}=M_3^2,
```

maka $M_2\ge M_3$. Sementara itu

```math
(a+b+c)^2-3(ab+bc+ca)
=\frac12[(a-b)^2+(b-c)^2+(c-a)^2]\ge0.
```

Maka $M_1^2\ge M_2^2$ dan $M_1\ge M_2$. Kesamaan pada tiap hubungan terjadi tepat jika $a=b=c$. Dengan menafsirkan $a,b,c$ sebagai rusuk balok, hubungan ini membuktikan bahwa untuk volume tetap, kubus meminimalkan luas permukaan serta jumlah rusuk; dan untuk luas permukaan tertentu, kubus memaksimalkan volume. Versi umum rata-rata simetris untuk lebih dari tiga data (R7 Appendix Problem 92) memerlukan bukti tambahan di luar ketaksamaan yang baru diturunkan; kita hanya membuktikan kasus tiga data di sini.

### 4.8 Iterasi rata-rata aritmetika–geometri

Sebagai hubungan antara ketaksamaan dan limit monoton, mulailah dengan $0<a_0\le b_0$. Bentuk pasangan baru:

```math
a_{n+1}=\sqrt{a_nb_n},\qquad b_{n+1}=(a_n+b_n)/2.
```

AM–GM memberi $a_{n+1}\le b_{n+1}$. Karena $a_n\le b_n$ dan keduanya positif,

```math
a_n\le\sqrt{a_nb_n}\le b_n,
\qquad a_n\le(a_n+b_n)/2\le b_n.
```

Dengan demikian interval $[a_n,b_n]$ bersarang; ujung bawah naik dan ujung atas turun. Selain itu

```math
b_{n+1}-a_{n+1}\le b_{n+1}-a_n
=\frac{b_n-a_n}{2}.
```

Maka $0\le b_n-a_n\le 2^{-n}(b_0-a_0)\to0$. Teorema selang bersarang dari PC 10 menjamin satu titik limit bersama, yang disebut rata-rata aritmetika–geometri (AGM) dari kedua bilangan awal. Kita tidak perlu menyatakan rumus eksplisit limit untuk membuktikan keberadaannya. Ini merupakan contoh bagaimana ketaksamaan menghasilkan algoritma pendekatan dengan kontrol error.

## 5. Ketaksamaan Cauchy–Schwarz dan kesamaan

### 5.1 Ketaksamaan bagi dua daftar bilangan

Ambil dua daftar panjang sama, $a_1,\ldots,a_n$ dan $b_1,\ldots,b_n$, dengan semua komponen real. Ketaksamaan Cauchy–Schwarz menyatakan:

```math
\left(\sum_{i=1}^n a_i b_i\right)^2
\le
\left(\sum_{i=1}^n a_i^2\right)
\left(\sum_{i=1}^n b_i^2\right).
```

Nama tersebut berasal dari pengembangan ketaksamaan dalam karya Cauchy dan Schwarz, dengan bentuk terkait juga dikembangkan oleh Bunyakovsky. Di sini kita membuktikan bentuk berhingga untuk bilangan real. Bentuk integral atau ruang hasil kali dalam yang abstrak membutuhkan fondasi tambahan pada Linear Algebra dan Calculus II.

### 5.2 Pembuktian langsung dengan kuadrat

Tuliskan

```math
A=\sum_i a_i^2,\quad
B=\sum_i b_i^2,\quad
C=\sum_i a_i b_i.
```

Jangan mencampurkan huruf ini dengan rata-rata aritmetika pada bagian sebelumnya.

Untuk setiap $t$ real, jumlah kuadrat

```math
\sum_i(ta_i-b_i)^2=At^2-2Ct+B
```

taknegatif.

Jika $A=0$, seluruh $a_i=0$, sehingga $C=0$ dan ketaksamaan berlaku dengan kesamaan.

Jika $A>0$, pilih $t=C/A$. Substitusikan:

```math
0\le A(C/A)^2-2C(C/A)+B
=B-\frac{C^2}{A}.
```

Kalikan dengan $A>0$, diperoleh $C^2\le AB$. Selesai.

Kapan kesamaan? Jika $A>0$, kesamaan pada ketaksamaan di atas berarti semua kuadrat $(ta_i-b_i)^2$ bernilai nol. Maka $b_i=(C/A)a_i$ untuk semua komponen. Jadi kedua daftar proporsional.

Jika salah satu daftar nol, kesamaan otomatis berlaku. Secara geometris, kondisi umum ialah kedua vektor bergantung linear, termasuk kasus vektor nol. Untuk dua vektor tak nol, mereka harus sejajar atau berlawanan arah.

### 5.3 Pembuktian kedua: identitas jumlah kuadrat silang

Ada formula yang memberikan pembuktian serta diagnosis error:

```math
\left(\sum_i a_i^2\right)\left(\sum_i b_i^2\right)
-\left(\sum_i a_ib_i\right)^2
=\sum_{i<j}(a_i b_j-a_j b_i)^2.
```

Identitas ini disebut bentuk Lagrange dari identitas jumlah kuadrat silang. Untuk membuktikannya, kembangkan ruas kiri menjadi jumlah atas semua pasangan indeks.

Suku dengan $i=j$ saling menghapus. Untuk setiap pasangan $i<j$, dua suku produk kuadrat memberikan $a_i^2 b_j^2+a_j^2 b_i^2$, sedangkan kuadrat jumlah produk menyumbang $2a_i b_i a_j b_j$. Selisihnya tepat

```math
(a_i b_j-a_j b_i)^2.
```

Jumlah semua pasangan memberi identitas yang dinyatakan.

Karena setiap kuadrat taknegatif, Cauchy–Schwarz mengikuti. Kesamaan berlaku jika seluruh minor pasangan nol. Jika salah satu $a_k$ bukan nol, untuk setiap $j$ kita mendapat $a_kb_j=a_jb_k$, maka $b_j=(b_k/a_k)a_j$. Jika seluruh $a_k$ nol, kesamaan berlaku; ini sama dengan kondisi dari pembuktian pertama.

### 5.4 Contoh perhitungan dan makna equality

Ambil $a=(1,2,3)$ dan $b=(2,-1,2)$. Nilai hasil kali titik $C=2-2+6=6$. Nilai $A=1+4+9=14$, $B=4+1+4=9$.

Maka

```math
C^2=36<126=AB.
```

Ketaksamaan ketat karena kedua daftar tidak proporsional. Ini juga dapat dicek dari minor pertama, $a_1b_2-a_2b_1=-1-4=-5\ne0$.

Jika $b=(-2,-4,-6)$, maka hasil kali titik negatif tetapi kuadratnya memenuhi kesamaan. Jadi kesamaan tidak hanya terjadi pada vektor yang searah; vektor berlawanan arah pun memenuhi.

Bentuk takkuadrat:

```math
\left|\sum_i a_i b_i\right|
\le\sqrt{\sum_i a_i^2}\sqrt{\sum_i b_i^2}.
```

Nilai mutlak diperlukan karena hasil kali titik dapat negatif. Mengambil akar dari kedua ruas kuadrat menghasilkan besar nilai, bukan otomatis nilai bertanda positif.

### 5.5 Konsekuensi untuk jumlah kuadrat dan rata-rata

Pilih $b_i=1$ untuk seluruh indeks. Cauchy–Schwarz memberi

```math
\left(\sum_{i=1}^n a_i\right)^2
\le n\sum_{i=1}^n a_i^2.
```

Jika $n>0$, bagi $n^2$ dan ambil akar untuk mendapatkan

```math
\left|\frac1n\sum_i a_i\right|
\le\sqrt{\frac1n\sum_i a_i^2}.
```

Ruas kanan disebut rata-rata kuadratik atau *root mean square* (RMS). Untuk data nonnegatif, ruas kiri adalah rata-rata aritmetika. Pada data real bertanda campuran, gunakan nilai mutlak rata-rata.

Kesamaan terjadi ketika seluruh $a_i$ sama, sebab daftar $(a_i)$ harus proporsional terhadap daftar semua satuan.

Ini berbeda dari AM–GM: Cauchy–Schwarz berlaku pada data real dengan tanda apa pun, sedangkan definisi rata-rata geometri real di atas memakai data taknegatif.

### 5.6 Ketaksamaan segitiga untuk norma Euclidean

Dari geometri, panjang vektor $u=(u_1,\ldots,u_n)$ adalah

```math
\|u\|=\sqrt{\sum_i u_i^2}.
```

Hasil kali titik $u\cdot v=\sum_i u_iv_i$. Cauchy–Schwarz memberi $u\cdot v\le\|u\|\|v\|$.

Maka

```math
\begin{aligned}
\|u+v\|^2
&=\|u\|^2+2u\cdot v+\|v\|^2\\
&\le(\|u\|+\|v\|)^2.
\end{aligned}
```

Kedua ruas adalah kuadrat dari besaran nonnegatif. Ambil akar:

```math
\|u+v\|\le\|u\|+\|v\|.
```

Ini generalisasi ketaksamaan segitiga ke vektor berdimensi berhingga. Kesamaan jika salah satu vektor nol, atau bila kedua vektor searah secara nonnegatif ($v=tu$ dengan $t\ge0$ jika $u\ne0$). Vektor berlawanan arah mungkin memenuhi kesamaan Cauchy–Schwarz, tetapi tidak memenuhi ketaksamaan segitiga dengan kesamaan kecuali salah satu nol, karena hasil kali titik negatif.

## 6. Ekstremum pada domain dengan asumsi yang jelas

### 6.1 Batas, maksimum dan supremum

Kata maksimum berasal dari Latin *maximus*, terbesar. Minimum dari *minimus*, terkecil. Ekstremum adalah istilah bersama untuk nilai terbesar atau terkecil.

Jika $f:D\to\mathbb R$, maka $M$ adalah maksimum global apabila:

- $f(x)\le M$ untuk semua $x\in D$.
- Ada setidaknya satu $x_0\in D$ sehingga $f(x_0)=M$.

Batas atas hanya membutuhkan syarat pertama. Supremum adalah batas atas terkecil; ia belum tentu dicapai.

Contoh $f(x)=x$ pada domain $(0,1)$. Nilai 1 adalah supremum, tetapi tidak ada maksimum. Pada $[0,1]$, maksimum 1 dicapai.

Jika kita membuktikan $x+16/x\ge8$ dengan AM–GM, kita sudah mempunyai batas bawah. Baru ketika menunjukkan $x=4$ sah dan memberikan 8, kita membuktikan minimum.

Pada domain $0<x<3$, nilai 8 tidak dicapai. Bahkan supremum dan infimum bisa berbeda dari batas yang semula diperkirakan. Karena itu selalu periksa domain saat menyatakan ekstremum.

### 6.2 Ekstremum yang dicapai melalui kesamaan AM–GM

Misalkan $a,b,c\ge0$ dan $a+b+c=12$. Kita ingin mencari produk maksimum.

Dari AM–GM,

```math
(abc)^{1/3}\le(a+b+c)/3=4,
```

sehingga $abc\le64$.

Kandidat $a=b=c=4$ memenuhi jumlah 12 dan memberi produk 64. Maka maksimum 64 sungguh dicapai dan kesamaan terjadi tepat pada kandidat tersebut.

Kita tidak menggunakan turunan, tidak pula mengasumsikan bahwa produk pasti mencapai maksimum sebelum memeriksanya. Bukti batas sekaligus bukti pencapaiannya sudah menyelesaikan persoalan.

Jika ditambahkan larangan $a\ne b$, kandidat kesamaan tidak lagi sah. Maka ketaksamaan menjadi ketat:

```math
abc<64.
```

Apakah 64 masih supremum? Kita bisa memilih $a=4+t,b=4-t,c=4$ untuk $0<|t|<4$. Produknya $64-4t^2$. Untuk setiap toleransi $\varepsilon>0$, pilih $0<|t|<\min(4,\sqrt{\varepsilon/4})$, sehingga produk lebih besar daripada $64-\varepsilon$.

Maka 64 tetap supremum, tetapi tidak ada maksimum. Perhatikan bagaimana satu larangan domain mengubah pencapaian tanpa mengubah batas terbaik.

### 6.3 Ekstremum linear di bawah kendala kuadrat

Untuk $3x-4y$ dengan kendala $x^2+y^2=25$, gunakan Cauchy–Schwarz:

```math
|3x-4y|\le\sqrt{3^2+(-4)^2}\sqrt{x^2+y^2}
=25.
```

Kesamaan mensyaratkan $(x,y)$ proporsional dengan $(3,-4)$. Karena kendala panjang 5, proporsionalitas memberi $(x,y)=(3,-4)$ atau $(-3,4)$.

Evaluasi kedua titik:

```math
3(3)-4(-4)=25,\qquad
3(-3)-4(4)=-25.
```

Jadi maksimum 25 dan minimum $-25$, keduanya dicapai.

Jika kendala diganti $x^2+y^2<25$, maka ketaksamaan memberi $|3x-4y|<25$. Titik $(3t,-4t)$ untuk $0<t<1$ menghasilkan $25t$ yang dapat mendekati 25. Maka supremum tetap 25, tetapi maksimum hilang.

### 6.4 Kendala yang membatasi kuadrat: matriks dan arah

Sebagai pengayaan, perhatikan masalah mencari nilai maksimum/minimum

```math
Q(x,y)=5x^2+4xy+2y^2
\quad\text{dengan}\quad x^2+y^2=1.
```

Dari PC 9, rotasi menghapus suku silang tanpa mengubah $x^2+y^2$. Di koordinat baru $u,v$, kita mempunyai $u^2+v^2=1$ serta

```math
Q=\lambda_1u^2+\lambda_2v^2.
```

Untuk $A=5,B=4,C=2$, $\sqrt{(A-C)^2+B^2}=5$, sehingga $\lambda_1=6,\lambda_2=1$.

Karena $u^2,v^2\ge0$ dan jumlahnya 1, $Q$ merupakan rata-rata tertimbang dari 6 dan 1:

```math
1\le Q\le6.
```

Kedua batas dicapai: pada $(u,v)=(0,\pm1)$ nilai 1, pada $(\pm1,0)$ nilai 6. Rotasi bijektif mengembalikan titik-titik tersebut ke lingkaran asli.

Ini contoh ekstremum pada bentuk kuadrat yang ditangani lewat diagonal dan rata-rata tertimbang, tanpa turunan multivariabel.

### 6.5 Metode kuadrat terkecil

Misalkan $x_1,\ldots,x_n$ adalah $n$ hasil pengukuran real, dengan $n\ge1$. Kita memilih suatu model nilai tetap $u$ yang meminimalkan jumlah kuadrat residual (selisih pengukuran dengan model). Fungsi tujuannya

```math
E(u)=\sum_{j=1}^n(u-x_j)^2.
```

Metode *least squares* atau kuadrat terkecil memilih ukuran error kuadrat sebagai tujuan model; ini tidak otomatis merupakan satu-satunya atau yang paling tepat untuk setiap eksperimen.

Tulis rata-rata sampel $m=(x_1+\cdots+x_n)/n$. Karena $\sum_j(m-x_j)=0$,

```math
\begin{aligned}
E(u)&=\sum_j[(m-x_j)+(u-m)]^2\\
&=\sum_j(m-x_j)^2+
2(u-m)\sum_j(m-x_j)+n(u-m)^2\\
&=E(m)+n(u-m)^2.
\end{aligned}
```

Maka $E(u)\ge E(m)$ dengan kesamaan hanya bila $u=m$. Jadi rata-rata aritmetika adalah minimizer unik untuk tujuan kuadrat tersebut pada domain real penuh.

Sebagai perluasan, kita dapat menyesuaikan garis $y=ax+b$ pada data $(x_j,y_j)$ dengan meminimalkan $\sum_j(y_j-ax_j-b)^2$. Untuk $a$ tetap, argumen rata-rata tadi memberi $b=\bar y-a\bar x$. Tuliskan $X_j=x_j-\bar x$ dan $Y_j=y_j-\bar y$. Objektif yang tersisa

```math
\sum_j(Y_j-aX_j)^2
=\sum_jY_j^2-2a\sum_jX_jY_j+a^2\sum_jX_j^2.
```

Jika $\sum_jX_j^2>0$, melengkapi kuadrat memberi kemiringan unik

```math
a=\frac{\sum_jX_jY_j}{\sum_jX_j^2},
\qquad b=\bar y-a\bar x.
```

Jika $\sum_jX_j^2=0$, semua absis pengukuran sama; kemiringan tidak teridentifikasi, karena setiap pasangan $a,b$ dengan $b=\bar y-a\bar x$ menghasilkan residual minimum yang sama. Metode ini menjelaskan nilai yang meminimalkan model tertentu. Pembenaran statistik bahwa model garis atau error kuadrat adalah representasi terbaik dari data dunia nyata membutuhkan asumsi tambahan.

### 6.6 Konveksitas berdasarkan ketaksamaan

Kata *convex* dari Latin *convexus*, melengkung ke luar. Dalam konteks fungsi $f:I\to\mathbb R$ pada interval $I$, definisi konveks adalah

```math
f((1-t)x+ty)\le(1-t)f(x)+t f(y)
```

untuk setiap $x,y\in I$ dan $0\le t\le1$.

Secara geometris, nilai grafik pada titik campuran berada pada atau di bawah ruas garis yang menghubungkan $(x,f(x))$ dan $(y,f(y))$.

Jika ketaksamaan ketat untuk setiap $x\ne y$ dan $0<t<1$, fungsi disebut konveks ketat. Pada $t=0$ atau $1$, tentu berlaku kesamaan; kasus itu tidak termasuk syarat ketat.

Contoh $f(x)=x^2$. Hitung selisih ruas kanan dan kiri:

```math
\begin{aligned}
&(1-t)x^2+ty^2-[(1-t)x+ty]^2\\
&=t(1-t)(x-y)^2\ge0.
\end{aligned}
```

Jika $x\ne y$ dan $0<t<1$, hasil positif. Maka $x^2$ konveks ketat di seluruh real.

Untuk fungsi linear $f(x)=ax+b$, selisih tersebut selalu nol, sehingga fungsi konveks tetapi tidak konveks ketat.

Jika ketaksamaan dibalik, kita memperoleh fungsi konkaf. Fungsi $-x^2$ konkaf ketat, karena mengalikan identitas di atas dengan $-1$ membalik tanda.

Dalam R7 Appendix hlm. 538, pembahasan bermula dari ketaksamaan titik tengah, yaitu $t=1/2$, kemudian dikembangkan ke bobot umum. Kita perlu menyatakan syarat tambahannya dengan teliti: ketaksamaan titik tengah saja tanpa keteraturan tambahan pada fungsi tidak otomatis menjamin definisi semua bobot real.

Jika $f$ kontinu pada interval dan memenuhi ketaksamaan titik tengah untuk semua $x,y$, kita dapat membuktikan ketaksamaan konveks untuk $t=k/2^m$ melalui induksi pada $m$. Untuk $m=1$, kasus $0,1$ trivial dan $1/2$ sudah diketahui. Pada tingkat berikutnya, bobot genap sudah termasuk tingkat terdahulu, sedangkan bobot ganjil adalah titik tengah dua bobot tetangga di tingkat terdahulu. Gabungkan ketaksamaan titik tengah dengan ketaksamaan dari kedua tetangga; koefisien linear pada ruas kanan tepat dirata-ratakan. Ini membuktikan seluruh bobot dyadik.

Untuk setiap $t\in[0,1]$, pilih $t_m=\lfloor2^m t\rfloor/2^m$. Maka $t_m\to t$. Kontinuitas $f$ serta hukum limit mengizinkan kita melewatkan ketaksamaan ke limit, sehingga diperoleh hubungan pada bobot real umum. Sebaliknya definisi konveks jelas mencakup bobot $1/2$. Kontinuitas adalah salah satu syarat yang cukup untuk perluasan ini; teori penuh kontinuitas akan dibangun pada Calculus I.

Sebagai contoh konveks lainnya, untuk $x,y>0$ dan $z=(1-t)x+ty$,

```math
\frac{1-t}{x}+\frac t y-\frac1z
=\frac{t(1-t)(x-y)^2}{xyz}\ge0.
```

Ini menunjukkan $f(x)=1/x$ konveks ketat pada $(0,\infty)$ tanpa turunan. Fungsi $f(x)=\sqrt{1+x^2}$ konveks karena ketaksamaan segitiga norma: vektor $(1,(1-t)x+ty)=(1-t)(1,x)+t(1,y)$. Mengambil norma memberi ketaksamaan konveks; untuk $x\ne y$ dan $0<t<1$, kedua vektor awal tidak proporsional, sehingga ketat.

Untuk $f(x)=e^x$ dengan $e>1$, AM–GM pada bobot $1/2$ memberi $\sqrt{e^xe^y}=e^{(x+y)/2}\le(e^x+e^y)/2$, dengan kesamaan tepat jika $x=y$. Kontinuitas eksponensial yang dibangun pada PC 6 memberi perluasan dari titik tengah ke bobot umum. Pada $x,y>0$, membalik identitas dengan log yang naik menghasilkan konkavitas titik tengah $\log((x+y)/2)\ge(\log x+\log y)/2$, yang juga diperluas dengan kontinuitas log. Sebagai contoh yang menghubungkan identitas trig dari PC 8, pada interval $(\pi,2\pi)$, $\sin((x+y)/2)<0$, sehingga

```math
\frac{\sin x+\sin y}{2}
=\sin\frac{x+y}{2}\cos\frac{x-y}{2}
\ge\sin\frac{x+y}{2}.
```

Ketika $x\ne y$ dalam interval tersebut, $\cos((x-y)/2)<1$ sehingga ketaksamaan ketat. Dengan kontinuitas, ini membuktikan konveksitas. Pada $(0,\pi)$ tanda sinus titik tengah positif dan arah ketaksamaan berbalik, sehingga sinus konkaf. Ketaksamaan konveks ketat untuk bobot umum dari kondisi titik tengah ketat dapat ditunjukkan sebagai berikut: jika fungsi sudah diketahui konveks dan untuk $x\ne y$ terdapat kesamaan pada satu titik interior, konveksitas memaksa seluruh ruas grafik di antara $(x,f(x))$ dan $(y,f(y))$ berimpit dengan garis penghubung. Secara langsung, jika pada titik tengah tidak ada kesamaan, satu titik kesamaan interior akan bertentangan dengan konveksitas pada subinterval yang memuat titik tengah. Untuk melihatnya, tulis titik kesamaan interior sebagai kombinasi konveks dari titik tengah dan salah satu ujung lain; ketaksamaan ketat di titik tengah akan membuat ketaksamaan ketat juga di titik interior tersebut.

Kita tidak menjustifikasi kelengkungan semua fungsi melalui satu diagram saja.

### 6.7 Konveksitas dan keunikan minimum bukan keberadaan

Jika fungsi konveks ketat pada interval memiliki dua titik minimum berbeda $x_1,x_2$ dengan nilai sama $m$, pilih $t=1/2$. Ketaksamaan ketat menyatakan

```math
f((x_1+x_2)/2)<\frac{f(x_1)+f(x_2)}2=m.
```

Ini bertentangan dengan $m$ sebagai nilai minimum. Maka jika minimum ada, ia unik.

Perhatikan syarat "jika minimum ada". Fungsi $f(x)=x^2$ pada domain $(0,1)$ konveks ketat, tetapi tidak mempunyai minimum karena pada setiap $x>0$ terdapat $x/2>0$ dengan nilai lebih kecil. Infimumnya nol bukan nilai yang dicapai.

Untuk fungsi yang tidak ketat, keunikan juga tidak dijamin: fungsi konstan konveks takketat dan semua titik adalah minimum sekaligus maksimum.

Contoh pemodelan: fungsi biaya $f(x)=(x-4)^2+2$ konveks ketat dan pada $\mathbb R$ mempunyai minimum unik 2 di $x=4$. Jika domain berubah menjadi $(4,6)$, titik minimum kontinu terlarang, sehingga fungsi tetap konveks ketat tetapi tidak mempunyai minimum pada domain tersebut.

### 6.8 Adanya ekstremum dan peran kontinuitas

Pernyataan umum bahwa fungsi kontinu pada interval tertutup dan terbatas $[a,b]$ mencapai maksimum dan minimum merupakan Teorema Nilai Ekstrem (*Extreme Value Theorem*). Teorema ini akan dibuktikan setelah konsep kontinuitas dibangun di Calculus I.

Di sini kita dapat memahami pentingnya setiap asumsi tanpa memakai pembuktian umum tersebut:

- Domain tidak tertutup: $f(x)=x$ pada $(0,1)$ kontinu dan terbatas, tetapi tidak mempunyai maksimum atau minimum.
- Domain tidak terbatas: $f(x)=x$ pada $\mathbb R$ tidak memperoleh maksimum maupun minimum.
- Kontinuitas tidak tersedia: definisikan $f(x)=x$ pada $[0,1)$ dan $f(1)=0$. Domain tertutup dan terbatas, tetapi supremum 1 tidak dicapai.
- Kontinu pada interval tertutup tidak menjamin ekstremum unik. Fungsi konstan adalah contoh.

Jadi tidak boleh menggunakan teorema maksimum hanya karena "fungsi ini tampaknya mempunyai puncak" atau "grafiknya terlihat terbatas". Pada bab ini, kita membuktikan ekstremum tertentu dengan batas aljabar dan menunjukkan kandidat yang mencapainya. Jika keberadaan ekstremum bergantung pada teorema umum tentang kontinuitas, kita menyatakan asumsi yang diperlukan dan menunda pembuktian umum.

### 6.9 Penghubung dengan metode kalkulus

Ketaksamaan memberi banyak jawaban tanpa turunan, tetapi tidak setiap persoalan optimasi dapat diubah menjadi AM–GM atau Cauchy–Schwarz. Sebagian memerlukan konsep perubahan lokal, turunan, dan analisis titik ekstrem.

Kemudian kita akan mempelajari hubungan konveksitas dengan grafik dan turunan. Pada saat ini cukup kita pahami bahwa ketaksamaan konveksitas mempunyai makna sendiri, tidak bergantung pada sudah mengetahui turunan kedua.

Jika seseorang mengatakan "fungsi konveks ketat selalu mempunyai minimum" atau "jika titik turunan nol maka pasti maksimum", kita sekarang memiliki alasan untuk mempertanyakan klaim itu: keberadaan, keunikan, sifat lokal dan global, serta domain merupakan persoalan berbeda.

**Kredit sumber.** R4 Michael Spivak, *Calculus*, edisi 4 (2008), Bab 2 hlm. 21–35: prinsip induksi, urutan baik, induksi kuat, definisi rekursif, jumlah pangkat, Bernoulli, Fibonacci, Cauchy–Schwarz, AM–GM, himpunan induktif, dan masalah jumlah langkah minimum. R1 Serge Lang, *Basic Mathematics* (1971), §16.1 hlm. 383–388: induksi, sigma, hasil kali, koefisien binomial, dan pemeriksaan pembuktian palsu. R7 Courant, Robbins, Stewart, *What Is Mathematics?*, edisi 2 (1996), I §2 hlm. 9–20: pembuktian induksi, perbedaan penalaran empiris dan matematis, poligon dan daerah bidang, jumlah aritmetika/geometri dan pangkat, Bernoulli, Pascal/binomial, prinsip bilangan terkecil, dan contoh pembuktian palsu. Batas seksi telah diperiksa: hlm. 8 masih §1 tentang sistem numerasi; §2 mulai di hlm. 9 dan berakhir hlm. 20; hlm. 21 mulai Supplement I tentang teori bilangan. R7 VII §6 hlm. 361–366: hubungan batas dan ekstremum, AM–GM dua/multi variabel, metode kuadrat terkecil. Sumber membuktikan AM–GM multi variabel dengan asumsi maksimum ada (dibahas kemudian pada §7); di sini kita memberi bukti tanpa asumsi keberadaan tersebut. R7 Appendix hlm. 538–540, terutama Problem 80–83 dan 87, 91–93: fungsi konveks, AGM, Cauchy–Schwarz dan rata-rata simetris. Seluruh halaman R7 yang disebut telah dibaca ulang dari OCR PDF pengguna. Kita memperjelas bahwa ketaksamaan titik tengah tidak otomatis memberikan konveksitas penuh tanpa syarat tambahan, serta bahwa konveks takketat tidak mensyaratkan kesamaan hanya pada argumen sama. Masalah ekstremum kurva/bidang, variasi dan jaringan pada Appendix bukan dianggap selesai pada unit ketaksamaan dasar ini; teori umum kelak membutuhkan kalkulus.

Asal istilah: [induction](https://www.etymonline.com/word/induction), [recursive](https://www.etymonline.com/word/recursive), [mean](https://www.etymonline.com/word/mean), [maximum](https://www.etymonline.com/word/maximum), [minimum](https://www.etymonline.com/word/minimum), [convex](https://www.etymonline.com/word/convex). Semua uraian, contoh dan latihan disusun ulang secara orisinal.

## 7. Latihan bertingkat

Tuliskan bagian pembuktian, bukan hanya hasil hitungan. Khusus untuk ekstremum, Anda harus membuktikan batas dan menunjukkan pencapaian bila ada. Jika tidak ada titik pencapai, bedakan antara supremum/infimum dan maksimum/minimum.

### A. Prinsip dasar, rekurensi dan penalaran logis

1. Nyatakan prinsip induksi biasa dalam bentuk himpunan, dan jelaskan mengapa syarat basis tidak boleh dibuang.
2. Gunakan proposisi gabungan $Q(n)$ untuk membuktikan bahwa induksi biasa mengakibatkan induksi kuat.
3. Dari prinsip urutan baik, buktikan bahwa jika suatu sifat memenuhi basis dan langkah induksi, ia tidak mempunyai contoh tandingan.
4. Jika pernyataan $P(5)$ benar dan untuk setiap $k\ge5$ berlaku $P(k)\Rightarrow P(k+1)$, apa kesimpulan yang dapat ditarik? Apakah $P(4)$ perlu benar?
5. Beri contoh himpunan real induktif yang bukan $\mathbb N$, dan himpunan real yang mengandung 1 tetapi tidak induktif.
6. Buktikan irisan dua himpunan induktif tetap induktif.
7. Jelaskan celah dalam penalaran: "Jika $P(n)$ benar untuk $n\ge2$, kita dapat membuktikan $P(n+1)$; $P(1)$ benar; maka semua $P(n)$ benar."
8. Dua barisan $a_n,b_n$ memenuhi $a_1=b_1=3$ dan aturan $u_{n+1}=u_n^2+1$. Buktikan bahwa keduanya sama pada setiap indeks.
9. Tentukan apakah aturan $a_1=1,a_{n+1}=1/(a_n-1)$ menghasilkan barisan real tak berhingga. Jika tidak, tunjukkan indeks kegagalannya.
10. Buktikan bahwa $a_n=3\cdot2^{n-1}-1$ merupakan satu-satunya solusi bagi $a_1=2,a_2=5,a_{n+2}=3a_{n+1}-2a_n$ dengan induksi kuat.
11. Buktikan bahwa setiap integer $n\ge24$ dapat ditulis sebagai $5a+7b$ untuk $a,b$ integer taknegatif. Gunakan basis berurutan dan induksi kuat.
12. Pada masalah tiga tiang dalam §3.7, jelaskan perbedaan pembuktian bahwa $2^n-1$ langkah **cukup** dan pembuktian bahwa itu adalah jumlah langkah **minimum**.

### B. Induksi untuk ketaksamaan, jumlah dan Fibonacci

13. Buktikan $(1+h)^n\ge1+nh$ untuk $h=-1/2$ melalui induksi. Jelaskan kapan kesamaan terjadi.
14. Berikan contoh $h<-1$ dan $n\ge1$ sehingga ketaksamaan Bernoulli gagal.
15. Gunakan Bernoulli untuk menentukan salah satu integer $n$ yang menjamin $1{,}04^n>2$.
16. Dengan Bernoulli, cari syarat integer $n$ agar $(4/5)^n<1/100$.
17. Buktikan dengan induksi $3^n\ge n^2$ untuk $n\ge1$.
18. Buktikan dengan induksi bahwa $n!>2^{n-1}$ untuk $n\ge3$ dan $(n+1)!= (n+1)n!$.
19. Verifikasi $F(n)=3n^2-2n$ sebagai jumlah $\sum_{k=1}^n(6k-5)$ menggunakan beda dan nilai awal.
20. Verifikasi $\sum_{k=1}^n (2k-1)^2=n(4n^2-1)/3$ dengan beda kandidat tanpa menghitung kembali semua jumlah pangkat.
21. Buktikan $\prod_{k=1}^n(1+2/k)=(n+1)(n+2)/2$ menggunakan induksi.
22. Gunakan prinsip Pascal untuk menghitung $\binom{7}{3}$ dari nilai $\binom63$ dan $\binom62$, lalu jelaskan mengapa kondisi batas $\binom n0=1$ konsisten.
23. Buktikan bahwa $F_n\ge1$ untuk setiap $n\ge1$ pada deret Fibonacci standar.
24. Buktikan bahwa $\sum_{k=0}^n F_k=F_{n+2}-1$ memakai induksi.
25. Periksa identitas Cassini pada $n=3$ dan $n=4$. Jelaskan mengapa mengecek dua indeks tidak membuktikan identitas untuk seluruh $n$.
26. Buktikan $F_n\le2^{n-1}$ untuk $n\ge1$ menggunakan dua basis dan induksi kuat.

### C. AM–GM, Cauchy–Schwarz dan syarat kesamaan

27. Buktikan dari kuadrat bahwa $(a+b)/2\ge\sqrt{ab}$ untuk $a,b\ge0$ dan nyatakan syarat kesamaan.
28. Untuk empat bilangan positif, turunkan AM–GM menggunakan dua kali pengelompokan pasangan.
29. Gunakan kasus AM–GM untuk empat bilangan untuk membuktikan kasus tiga bilangan dengan menambahkan rata-rata yang tepat.
30. Untuk rata-rata $A=6$ dan dua bilangan $a=2,b=9$, ganti pasangan dengan $A$ dan $a+b-A$. Hitung produk sebelum dan sesudah, serta jelaskan perubahan.
31. Tentukan nilai minimum $x+36/x$ untuk $x>0$ dan semua masukan yang mencapai minimum.
32. Jika $x,y,z>0$ dan $xyz=125$, tentukan minimum $x+y+z$ serta titik pencapaiannya.
33. Untuk $a,b,c\ge0$ dan $a+b+c=18$, tentukan maksimum $abc$. Apakah kesamaan tercapai jika diberikan $a>b$?
34. Buktikan Cauchy–Schwarz untuk dua daftar real dengan metode $\sum(ta_i-b_i)^2\ge0$, termasuk kasus $\sum a_i^2=0$.
35. Verifikasi identitas jumlah kuadrat silang untuk $a=(1,-3)$ dan $b=(4,2)$.
36. Periksa apakah kesamaan Cauchy–Schwarz tercapai untuk $a=(2,-1,3),b=(-4,2,-6)$ dan untuk $a=(1,0,2),b=(2,1,4)$.
37. Hitung rata-rata aritmetika dan RMS untuk data $1,-2,4$; periksa batas dari ketaksamaan Cauchy–Schwarz.
38. Tentukan kapan kesamaan terjadi dalam $\left(\sum_{i=1}^n a_i\right)^2\le n\sum_{i=1}^n a_i^2$.
39. Buktikan ketaksamaan segitiga untuk vektor Euclidean dari Cauchy–Schwarz dan nyatakan syarat kesamaan.

### D. Ekstremum, kendala dan konveksitas

40. Jika $x,y\ge0$ dan $x+y=14$, tentukan maksimum $xy$ dan titik pencapaian.
41. Tentukan maksimum dan minimum $5x+12y$ pada $x^2+y^2=16$.
42. Tentukan supremum dan infimum $5x+12y$ pada $x^2+y^2<16$. Apakah keduanya dicapai?
43. Untuk $Q(x,y)=4x^2+6xy+4y^2$ dengan $x^2+y^2=1$, gunakan rotasi kuadrat untuk memperoleh nilai minimum dan maksimum.
44. Buktikan bahwa $f(x)=3x^2-2x+1$ konveks ketat di seluruh real tanpa turunan.
45. Jelaskan mengapa fungsi $f(x)=ax+b$ adalah konveks serta konkaf, tetapi tidak ketat pada interval yang memuat dua titik berbeda.
46. Buktikan bahwa fungsi konveks ketat pada interval tidak dapat mempunyai dua minimum global berbeda.
47. Berikan contoh fungsi yang konveks ketat tetapi tidak mempunyai minimum karena domainnya terbuka.
48. Fungsi $f(x)=x$ pada $[0,1)$ dan $f(1)=0$ mempunyai domain tertutup. Tentukan supremum, infimum, dan nilai mana yang dicapai; jelaskan asumsi teorema nilai ekstrem yang gagal.
49. Jika $a,b>0$, $a+b=10$ dan $a\ne b$, buktikan bahwa 25 adalah supremum $ab$, tetapi tidak ada maksimum.
50. Fungsi biaya $C(t)=(t-3)^2+2$ memiliki domain $0\le t\le2$. Tentukan nilai paling rendah yang dicapai, dan jelaskan mengapa kandidat $t=3$ tidak boleh dipilih.

### E. Pengayaan dari sumber: metode geometris, rata-rata dan konveksitas

51. Gunakan induksi melalui pemotongan satu segitiga untuk membuktikan jumlah sudut dalam poligon cembung bersisi $m\ge3$. Lalu hitung jumlah sudut dalam poligon 11 sisi.
52. Mulai iterasi AGM dari $a_0=4,b_0=9$. Hitung pasangan pertama dan buktikan bahwa panjang selang setelah $n$ langkah paling tinggi $5/2^n$.
53. Untuk pengukuran $2,5,8$, tentukan bilangan yang meminimalkan jumlah kuadrat error dan nilai minimumnya; jelaskan mengapa ini tidak otomatis membuktikan nilai fisik yang benar.
54. Buktikan bahwa $f(x)=1/x$ pada $x>0$ konveks ketat dengan menghitung selisih ruas ketaksamaan konveks untuk bobot $t\in(0,1)$.
55. Gunakan AM–GM pada $ab,bc,ca$ untuk menentukan luas permukaan minimum dari balok dengan rusuk positif dan volume 64. Buktikan bahwa batas tercapai.

## 8. Pembahasan latihan

### A. Prinsip dasar, rekurensi dan penalaran logis

**1.** Jika $A\subseteq\mathbb N$ mengandung 1 dan setiap $k\in A$ mengakibatkan $k+1\in A$, maka $A=\mathbb N$. Tanpa basis, himpunan kosong memenuhi implikasi penerus secara hampa, tetapi tidak sama dengan seluruh asli.

**2.** Tetapkan $Q(n)$ berarti semua $P(j)$ benar untuk $1\le j\le n$. Basis $Q(1)$ benar. Jika $Q(n)$ benar, langkah induksi kuat memberi $P(n+1)$; bersama hasil terdahulu, $Q(n+1)$ benar. Induksi biasa terhadap $Q$ menyelesaikan pembuktian.

**3.** Jika terdapat contoh tandingan, pilih yang terkecil $m$ sesuai prinsip urutan baik. Basis benar sehingga $m>1$. Minimalitas memberi $P(m-1)$ benar, langkah memberi $P(m)$ benar, bertentangan dengan statusnya sebagai contoh tandingan.

**4.** Dengan induksi mulai 5, $P(n)$ benar untuk setiap integer $n\ge5$. Tidak ada kesimpulan tentang $P(4)$ karena domain pembuktian tidak mencakupnya.

**5.** $\mathbb R$ merupakan himpunan induktif, jelas bukan $\mathbb N$. Himpunan $\{1,2\}$ mengandung 1 tetapi tidak induktif karena 2 ada sedangkan 3 tidak ada.

**6.** Jika $S,T$ induktif, 1 berada pada keduanya, sehingga $1\in S\cap T$. Jika $k\in S\cap T$, masing-masing sifat induktif memberi $k+1\in S$ dan $k+1\in T$. Maka irisan induktif.

**7.** Implikasi langkah hanya diketahui bagi $n\ge2$. Kebenaran $P(1)$ tidak menghubungkan ke $P(2)$. Perlu membuktikan $P(2)$ langsung atau memperluas implikasi agar mencakup $n=1$.

**8.** Basis $a_1=b_1$. Jika $a_n=b_n$, maka $a_n^2+1=b_n^2+1$, sehingga $a_{n+1}=b_{n+1}$. Induksi membuktikan semua suku sama.

**9.** Tidak. Pada indeks pertama $a_1=1$, penyebut untuk menghitung $a_2$ nol. Maka suku kedua real tidak dapat ditentukan.

**10.** Kandidat $b_n=3\cdot2^{n-1}-1$ memenuhi $b_1=2,b_2=5$. Jika dua suku terdahulu cocok, $3b_{n+1}-2b_n=3\cdot2^{n+1}-1=b_{n+2}$. Induksi kuat menjamin seluruh suku cocok; bukti yang sama juga memberi keunikan dari dua basis.

**11.** Periksa lima basis untuk $n\ge24$:

```math
24=2\cdot5+2\cdot7,\quad
25=5\cdot5,\quad
26=5+3\cdot7,
```

```math
27=4\cdot5+7,\qquad
28=4\cdot7.
```

Untuk $n+1\ge29$, nilai $n+1-5\ge24$ memiliki representasi menurut induksi kuat. Tambah 5, maka semua integer mulai 24 dapat dinyatakan dengan cara itu.

**12.** Batas atas berasal dari prosedur konstruktif: pindahkan $n-1$ cakram, pindahkan terbesar, lalu pindahkan $n-1$ lagi. Batas bawah menuntut setiap prosedur sah setidaknya membutuhkan dua perpindahan tumpukan kecil (sebelum perpindahan terbesar pertama, dan setelah perpindahan terbesar terakhir) plus sedikitnya satu perpindahan terbesar. Jika kedua batas sama, minimum terbukti.

### B. Induksi untuk ketaksamaan, jumlah dan Fibonacci

**13.** Basis $n=1$: kesamaan. Jika $(1/2)^n\ge1-n/2$, kalikan $1/2>0$:

```math
(1/2)^{n+1}\ge1/2-n/4
=1-(n+1)/2+n/4.
```

Karena $n/4>0$ untuk $n\ge1$, ketaksamaan ketat pada indeks berikutnya. Kesamaan hanya pada $n=1$.

**14.** Ambil $h=-4,n=3$. Ruas kiri $(-3)^3=-27$, ruas kanan $1+3(-4)=-11$. Ketaksamaan yang diklaim gagal karena $-27<-11$.

**15.** Bernoulli memberi $1{,}04^n\ge1+0{,}04n$. Pilih $n>25$, misalnya 26, sehingga batas tersebut melebihi 2.

**16.** $5/4=1+1/4$. Bernoulli memberi

```math
(4/5)^n\le\frac1{1+n/4}.
```

Untuk membuat ruas kanan kurang dari $1/100$, perlu $1+n/4>100$, jadi $n>396$. Pilihan 397 cukup.

**17.** Basis $n=1$: $3\ge1$. Untuk langkah, jika $3^n\ge n^2$, maka $3^{n+1}\ge3n^2$. Kita perlu $3n^2\ge(n+1)^2$, atau $2n^2-2n-1\ge0$. Ini gagal di $n=1$, tetapi untuk setiap $n\ge2$ nilainya sekurang-kurangnya 3. Periksa basis tambahan $n=2$: $9\ge4$. Maka langkah berlaku dari 2 seterusnya; bersama basis 1, seluruh asli tercakup.

**18.** Basis $3!=6>4=2^2$. Andaikan $n!>2^{n-1}$ dengan $n\ge3$. Maka $(n+1)!=(n+1)n!>(n+1)2^{n-1}\ge2^n$ karena $n+1\ge2$. Induksi selesai.

**19.** $F(0)=0$. Selisih $3n^2-2n-[3(n-1)^2-2(n-1)]$ adalah $6n-5$. Jadi kandidat tepat menurut prinsip beda dan keadaan awal.

**20.** Kandidat $G(n)=(4n^3-n)/3$ dan $G(0)=0$. Selisih:

```math
G(n)-G(n-1)
=\frac{4(3n^2-3n+1)-1}{3}
=4n^2-4n+1=(2n-1)^2.
```

Maka rumus jumlah terbukti.

**21.** Untuk $n=1$, faktor 3 dan ruas kanan $2\cdot3/2=3$. Jika formula benar untuk $n$, kalikan faktor berikut:

```math
\frac{(n+1)(n+2)}2
\left(1+\frac2{n+1}\right)
=\frac{(n+2)(n+3)}2.
```

Formula untuk $n+1$ terbukti.

**22.** $\binom63=20,\binom62=15$, sehingga $\binom73=35$. Kondisi batas $\binom n0=1$ konsisten dengan rekurensi karena $\binom n{-1}=0$, jadi $\binom{n+1}{0}=\binom n0+0=1$.

**23.** $F_1=1,F_2=1$. Jika dua nilai terdahulu paling sedikit 1, suku berikutnya adalah jumlah keduanya dan paling sedikit 2, khususnya paling sedikit 1. Induksi kuat menyelesaikan bukti.

**24.** Untuk $n=0$, jumlah hanya $F_0=0=F_2-1$. Andaikan hasil sampai $n$ benar. Tambah $F_{n+1}$: hasil $F_{n+2}+F_{n+1}-1=F_{n+3}-1$. Ini adalah formula sampai $n+1$.

**25.** $F_2=1,F_3=2,F_4=3,F_5=5$. Pada 3, $F_4F_2-F_3^2=3-4=-1=(-1)^3$. Pada 4, $F_5F_3-F_4^2=10-9=1=(-1)^4$. Ini hanya pemeriksaan dua indeks; pembuktian umum memakai rekurensi tanda $C_{n+1}=-C_n$ dan satu basis.

**26.** Basis $F_1=1\le1$, $F_2=1\le2$. Jika $F_n\le2^{n-1}$ dan $F_{n+1}\le2^n$, maka

```math
F_{n+2}\le2^{n-1}+2^n<2^{n+1}.
```

Induksi kuat memberi batas untuk seluruh indeks.

### C. AM–GM, Cauchy–Schwarz dan kesamaan

**27.** Kuadrat $(\sqrt a-\sqrt b)^2\ge0$ berarti $a+b\ge2\sqrt{ab}$. Bagi dua. Kesamaan tepat ketika $\sqrt a=\sqrt b$, yaitu $a=b$.

**28.** Untuk pasangan pertama $A_1=(a+b)/2\ge\sqrt{ab}$, pasangan kedua $A_2=(c+d)/2\ge\sqrt{cd}$. Maka

```math
(a+b+c+d)/4=(A_1+A_2)/2
\ge\sqrt{A_1A_2}
\ge(abcd)^{1/4}.
```

Kesamaan memerlukan $a=b,c=d,$ dan $A_1=A_2$, sehingga semua sama.

**29.** Tetapkan $A=(a+b+c)/3>0$. Daftar $(a,b,c,A)$ mempunyai rata-rata $A$. Kasus empat memberi $A^4\ge abcA$. Bagi dengan $A>0$ dan ambil akar pangkat tiga: $A\ge(abc)^{1/3}$. Jika seluruh data nol, hasil benar secara langsung.

**30.** Produk awal $2\cdot9=18$. Pasangan baru $6,5$, produk 30. Selisih 12, sama dengan $(A-a)(b-A)=(6-2)(9-6)=12$. Jumlah pasangan tetap 11.

**31.** AM–GM memberi $x+36/x\ge2\sqrt{36}=12$. Kesamaan saat $x=36/x$, yang pada domain $x>0$ berarti $x=6$. Minimum 12 dicapai tepat pada 6.

**32.** $(x+y+z)/3\ge(125)^{1/3}=5$, sehingga jumlah paling kecil 15. Kesamaan saat $x=y=z=5$, yang memenuhi produk.

**33.** Rata-rata 6, sehingga $abc\le6^3=216$. Kesamaan tepat ketika $a=b=c=6$. Jika syarat $a>b$ diberikan, kesamaan mustahil; batas tetap sah dan ketat.

Untuk melihat supremum 216 tetap, pilih $a=6+t,b=6-t,c=6$ dengan $0<t<6$. Produknya $216-6t^2$ dapat mendekati 216 sesuka hati, tetapi tidak mencapainya.

**34.** Tulis $A=\sum a_i^2,B=\sum b_i^2,C=\sum a_ib_i$. Bila $A=0$, seluruh $a_i=0$, sehingga $C=0$. Untuk $A>0$, dari $At^2-2Ct+B\ge0$ pilih $t=C/A$. Maka $B-C^2/A\ge0$, atau $AB\ge C^2$.

**35.** $A=10,B=20,C=4-6=-2$. Selisih $AB-C^2=200-4=196$. Ruas kanan $(1\cdot2-(-3)\cdot4)^2=14^2=196$. Identitas terverifikasi.

**36.** Pada pasangan pertama $b=-2a$, jadi kesamaan terjadi. Pada pasangan kedua, komponen kedua $a_2=0$ tetapi $b_2=1$, sehingga tidak mungkin proporsional dan ketaksamaan ketat.

**37.** Rata-rata $(1-2+4)/3=1$. RMS $\sqrt{(1+4+16)/3}=\sqrt7$. Maka $|1|\le\sqrt7$, dengan ketaksamaan ketat karena ketiga data tidak sama.

**38.** Ini Cauchy–Schwarz dengan daftar kedua semua 1. Kesamaan terjadi tepat ketika daftar $(a_i)$ proporsional dengan daftar semua 1, yaitu semua $a_i$ sama; nilai bersama boleh negatif, positif, atau nol.

**39.** $\|u+v\|^2=\|u\|^2+2u\cdot v+\|v\|^2\le(\|u\|+\|v\|)^2$. Ambil akar. Bila kedua vektor bukan nol, kesamaan membutuhkan hasil kali titik positif maksimum, sehingga $v=tu$ dengan $t>0$. Kasus salah satu vektor nol juga memberi kesamaan.

### D. Ekstremum, kendala dan konveksitas

**40.** AM–GM memberi $\sqrt{xy}\le7$. Maka $xy\le49$. Kesamaan terjadi pada $x=y=7$, yang sah, jadi maksimum 49.

**41.** Cauchy–Schwarz memberi $|5x+12y|\le13\cdot4=52$. Vektor $(x,y)$ harus searah atau berlawanan arah dengan $(5,12)$ dan panjangnya 4. Titik maksimum $(20/13,48/13)$ dan titik minimum $(-20/13,-48/13)$. Nilai masing-masing 52 dan $-52$.

**42.** Untuk semua titik dengan panjang kurang dari 4, $|5x+12y|<52$. Pilih $(x,y)=t(20/13,48/13)$ bagi $0<t<1$, nilai $52t$ mendekati 52. Pilih arah berlawanan untuk mendekati $-52$. Supremum 52, infimum $-52$, keduanya tidak dicapai.

**43.** $A=C=4,B=6$. Rotasi $\pi/4$ menghasilkan koefisien utama 7 dan 1. Maka $Q=7u^2+v^2=1+6u^2$ pada $u^2+v^2=1$. Minimum 1 ketika $u=0$, maksimum 7 ketika $u=\pm1$. Dalam koordinat asli, maksimum pada $(\pm1/\sqrt2,\pm1/\sqrt2)$ dengan tanda searah; minimum pada pasangan tanda berlawanan.

**44.** Selisih kombinasi konveks untuk fungsi kuadrat sama dengan 3 kali selisih fungsi $x^2$, karena bagian linear dan konstan saling menghapus.

```math
(1-t)f(x)+tf(y)-f((1-t)x+ty)
=3t(1-t)(x-y)^2.
```

Untuk $x\ne y$ dan $0<t<1$, nilainya positif. Jadi $f$ konveks ketat.

**45.** Dari distributivitas, $f((1-t)x+ty)=(1-t)f(x)+tf(y)$. Jadi ketaksamaan konveks dan konkaf keduanya berlaku sebagai kesamaan. Jika ada dua titik berbeda dan $0<t<1$, tidak ada ketaksamaan ketat; maka fungsi bukan konveks atau konkaf ketat.

**46.** Andaikan $x\ne y$ keduanya minimum dengan nilai $m$. Karena domain interval, titik tengah berada pada domain. Ketaksamaan ketat memberi $f((x+y)/2)<(m+m)/2=m$, kontradiksi.

**47.** Contoh $f(x)=x^2$ pada $(0,1)$. Fungsi konveks ketat tetapi setiap $x$ sah mempunyai $x/2$ yang sah serta memberi nilai lebih kecil. Infimum 0 tidak dicapai.

**48.** Nilainya berada pada $[0,1)$, sehingga supremum 1 tidak dicapai; infimum 0 dicapai di $0$ dan $1$. Domain memang $[0,1]$ tertutup, tetapi fungsi tidak kontinu pada 1: nilai dari kiri mendekati 1, sedangkan nilai tepat di 1 adalah 0. Maka syarat kontinuitas teorema nilai ekstrem gagal.

**49.** AM–GM memberi $ab\le25$ dengan kesamaan tepat jika $a=b=5$, yang dilarang. Pilih $a=5+t,b=5-t$, $0<|t|<5$. Produk $25-t^2$ dapat lebih dekat daripada toleransi positif apa pun dengan memilih $t$ kecil. Jadi 25 adalah supremum, bukan maksimum.

**50.** Untuk $0\le t\le2$, jarak dari $t$ ke 3 adalah $3-t$, yang berkurang saat $t$ membesar. Maka kuadrat jaraknya paling kecil ketika $t=2$. Minimum $C(2)=1+2=3$ tercapai. Titik $t=3$ memberi nilai 2 secara aljabar tetapi berada di luar domain, sehingga bukan kandidat yang sah.

### E. Pengayaan sumber

**51.** Basis segitiga mempunyai jumlah sudut $\pi$. Poligon cembung bersisi $m+1$ dapat dipotong menjadi poligon $m$ sisi dan satu segitiga. Asumsi induksi memberi jumlah $(m-2)\pi+\pi=(m-1)\pi$, tepat rumus bagi $m+1$ sisi. Untuk 11 sisi, hasil $9\pi$ radian atau $1620^\circ$.

**52.** $a_1=\sqrt{4\cdot9}=6$, $b_1=(4+9)/2=13/2$. Selisih awal 5. Kita sudah tahu $a_{n+1}\ge a_n$ dan $b_{n+1}=(a_n+b_n)/2$, sehingga $b_{n+1}-a_{n+1}\le(b_n-a_n)/2$. Induksi memberi $b_n-a_n\le5/2^n$.

**53.** Rata-rata $m=(2+5+8)/3=5$. Untuk $E(u)=(u-2)^2+(u-5)^2+(u-8)^2$, identitas kuadrat terkecil memberi $E(u)=E(5)+3(u-5)^2$, sehingga minimum unik di $u=5$ dan nilainya $9+0+9=18$. Ini hanya menunjukkan optimalitas di bawah fungsi tujuan kuadrat, bukan bahwa pengukuran tanpa bias atau bahwa 5 adalah nilai fisik sebenarnya.

**54.** Untuk $x,y>0,0<t<1$, tulis $z=(1-t)x+ty>0$. Selisihnya

```math
\frac{1-t}{x}+\frac t y-\frac1z
=\frac{t(1-t)(x-y)^2}{xyz}.
```

Ruas kanan positif jika $x\ne y$. Jadi $f$ konveks ketat pada domain positif.

**55.** Luas permukaan balok $2(ab+bc+ca)$. AM–GM pada ketiga produk memberi

```math
\frac{ab+bc+ca}{3}\ge[(abc)^2]^{1/3}=16.
```

Maka luas paling kecil 96. Kesamaan ketika $ab=bc=ca$; karena rusuk positif, ini berarti $a=b=c$. Pilih ketiganya 4, volume 64 dan luas 96. Batas tercapai.

## 9. Evaluasi penguasaan

1. Dengan hanya mengasumsikan prinsip urutan baik, buktikan prinsip induksi kuat melalui contoh tandingan terkecil.
2. Jelaskan kelemahan mendefinisikan $a_{n+2}=a_n+a_{n+1}$ dengan hanya mencatat $a_1=1$. Berikan dua barisan berbeda yang cocok, lalu nyatakan mengapa dua nilai awal akan membuat solusi unik.
3. Untuk setiap integer $n\ge14$, buktikan bahwa $n$ dapat ditulis $3a+5b$ bagi integer $a,b\ge0$. Gunakan tiga basis dan induksi kuat.
4. Gunakan Bernoulli untuk memberi batas $3^{1/n}-1$; tentukan satu syarat integer $n$ yang menjamin batas kurang dari $1/200$.
5. Buktikan $\sum_{k=1}^n(2k+3)=n(n+4)$ dengan memeriksa beda kandidat dan nilai awal.
6. Gunakan metode penambahan rata-rata untuk membuktikan AM–GM kasus lima bilangan taknegatif dari kasus delapan. Jelaskan kasus semua data nol dan kondisi kesamaan.
7. Dari Cauchy–Schwarz, cari nilai maksimum $2x-y$ di bawah syarat $x^2+y^2=20$; tuliskan titik pencapaian.
8. Jika $a,b,c\ge0,a+b+c=9$ tetapi $a\ne b$, tentukan supremum $abc$. Apakah maksimum tercapai? Buktikan.
9. Buktikan $f(x)=x^2+5x-1$ konveks ketat. Apakah fungsi itu mempunyai minimum apabila domain $(-2{,}5,\infty)$? Jelaskan.
10. Beri satu contoh fungsi pada domain tertutup dan terbatas yang tidak mempunyai maksimum. Jelaskan syarat umum yang belum terpenuhi, tanpa menggunakan teorema nilai ekstrem sebagai pembenaran melingkar.

## 10. Solusi evaluasi

**1.** Andaikan $P(1)$ benar dan bila semua $P(1),\ldots,P(k)$ benar, maka $P(k+1)$ benar. Jika contoh tandingan ada, prinsip urutan baik memberi yang terkecil, $m$. Karena basis benar, $m>1$. Semua pernyataan sampai $m-1$ benar, sehingga langkah induksi kuat menghasilkan $P(m)$ benar. Kontradiksi. Maka tidak ada contoh tandingan.

**2.** Dengan $a_2=1$, barisan $1,1,2,3,5,\ldots$. Dengan $a_2=3$, barisan $1,3,4,7,11,\ldots$. Kedua pilihan cocok dengan $a_1=1$ tetapi berbeda pada indeks kedua. Jika dua nilai awal diketahui dan aturan menghasilkan satu nilai unik dari kedua suku sebelumnya, induksi kuat (atau induksi biasa pada pasangan suku) membuktikan semua solusi cocok.

**3.** Basis berurutan $14=3\cdot3+5$, $15=5\cdot3$, $16=2\cdot3+2\cdot5$. Untuk $n+1\ge17$, nilai $n+1-3\ge14$. Menurut induksi kuat, nilai tersebut mempunyai representasi $3a+5b$. Tambah 3 memberi representasi $3(a+1)+5b$ untuk $n+1$.

**4.** Tetapkan $3^{1/n}=1+h$, $h>0$. Bernoulli memberi $3=(1+h)^n\ge1+nh$, sehingga

```math
0<3^{1/n}-1=h\le\frac2n.
```

Agar kurang dari $1/200$, cukup $n>400$. Pilih 401.

**5.** Kandidat $F(n)=n^2+4n$ memuat $F(0)=0$. Selisih

```math
F(n)-F(n-1)=(n^2-(n-1)^2)+4=2n+3.
```

Maka kandidat sama dengan jumlah parsial yang diberikan, menurut keunikan definisi rekursif jumlah.

**6.** Misalkan rata-rata lima bilangan adalah $A$. Tambah tiga bilangan, masing-masing bernilai $A$, sehingga rata-rata delapan bilangan tetap $A$. AM–GM delapan bilangan memberi

```math
A^8\ge(a_1a_2a_3a_4a_5)A^3.
```

Jika $A=0$, semua data taknegatif bernilai nol dan hasil benar. Jika $A>0$, bagi dengan $A^3$ dan ambil akar pangkat kelima: $A\ge(a_1\cdots a_5)^{1/5}$. Kesamaan pada daftar delapan menuntut semua sama, sehingga pada daftar lima kesamaan tepat ketika kelimanya sama.

**7.** Norma koefisien $(2,-1)$ adalah $\sqrt5$, norma $(x,y)$ adalah $\sqrt{20}$, sehingga

```math
|2x-y|\le\sqrt5\sqrt{20}=10.
```

Titik maksimum harus searah dengan $(2,-1)$ dan panjang $\sqrt{20}=2\sqrt5$. Pilih $(4,-2)$, yang memenuhi kendala dan memberi $2(4)-(-2)=10$. Jadi maksimum 10.

**8.** AM–GM memberi $abc\le27$ dan kesamaan hanya saat ketiganya 3. Larangan $a\ne b$ mengecualikan titik itu. Pilih $a=3+t,b=3-t,c=3$ untuk $0<t<3$, produknya $27-3t^2$. Untuk toleransi $\varepsilon>0$, pilih $t<\min(3,\sqrt{\varepsilon/3})$. Maka produk lebih dari $27-\varepsilon$, sehingga supremum 27. Tidak ada maksimum karena nilai 27 tak tercapai dan setiap nilai kurang dari 27 dapat dilampaui oleh pilihan $t$ cukup kecil.

**9.** Selisih kombinasi konveks

```math
(1-t)f(x)+tf(y)-f((1-t)x+ty)=t(1-t)(x-y)^2.
```

Untuk $x\ne y,0<t<1$ selisih positif, jadi fungsi konveks ketat.

Bentuk kuadrat sempurna:

```math
f(x)=\left(x+\frac52\right)^2-\frac{29}{4}.
```

Puncak berada di $x=-5/2$, dilarang oleh domain yang terbuka pada batas itu. Untuk setiap $u=x+5/2>0$, kita dapat memilih $u/2$ yang memberikan kuadrat lebih kecil. Maka tidak ada minimum. Infimum $-29/4$.

**10.** Ambil fungsi $f(x)=x$ jika $0\le x<1$, dan $f(1)=-1$. Domain $[0,1]$ tertutup dan terbatas, tetapi supremum 1 tidak dicapai. Fungsi tidak kontinu pada 1 karena nilai dari kiri mendekati 1 sedangkan nilai titik $-1$. Karena itu salah satu syarat teorema nilai ekstrem tidak dipenuhi.

### Gerbang kesiapan

Anda siap melanjutkan ke limit fungsi dan kalkulus apabila dapat:

- Menerangkan ekuivalensi ketiga prinsip bilangan asli tanpa penalaran melingkar.
- Membedakan pembuktian induktif yang benar dari pola numerik dan langkah yang melompati indeks.
- Menyatakan dan memakai Bernoulli dengan syarat tanda yang benar.
- Memakai AM–GM dan Cauchy–Schwarz sekaligus menjelaskan kondisi kesamaan.
- Membuktikan batas dan menunjukkan pencapaian pada domain yang sah sebelum menyebutnya maksimum atau minimum.
- Membedakan konveksitas ketat, keunikan minimum bila ada, dan asumsi keberadaan ekstremum yang memerlukan kontinuitas.

Sebelum memasuki kalkulus, biasakan mencatat syarat definisi setiap teorema yang dipakai. Ketelitian pada bagian ini akan membuat pembuktian limit dan turunan lebih mudah dibaca dan lebih sulit disalahgunakan.
